<h1>Optimasi Multivariabel dan Pengali Lagrange</h1>

<p><strong>Catatan:</strong> Batas: optimasi fungsi peubah banyak termasuk pengali Lagrange; optimasi satu peubah menjadi milik Buku 05, pemrograman linier serta optimasi diskret menjadi milik cabang Matematika Terapan.</p>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menyusun optimasi multivariabel dari ekstrem lokal dan global, kurva tingkat, kondisi kritis, Hessian, klasifikasi serta kasus tak pasti, domain tertutup, substitusi, sampai pengali Lagrange satu dan dua kendala beserta tafsir geometris dan ekonominya; rangkaiannya ditutup dengan optimasi tiga peubah, pengantar penelusuran numerik, kesalahan umum, peta keputusan, latihan terpadu, tinjauan, dan studi kasus sistem berkendala.</p>

<details>
<summary><h2>Bab 1: Ekstrem Fungsi Dua Peubah: Konsep Lokal dan Global</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan kedua dan tanpa pengali Lagrange; kedua alat itu dibangun pada Bab 4 dan Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini membedakan ekstrem lokal dan global pada permukaan beserta tantangan pembuktiannya.</p>

  <details>
  <summary><h3>A. Ekstrem lokal pada permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ekstrem lokal sebuah permukaan, lalu membedakannya dari nilai ekstrem pada satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan dengan titik di sekitar pada bidang</li>
    <li>Ekstrem lokal sebagai titik terendah atau tertinggi setempat</li>
    <li>Contoh f(x, y) = x² + y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstrem lokal adalah nilai terendah atau tertinggi dibandingkan titik-titik di sekitarnya pada bidang domain, bukan hanya pada satu arah. Karena itu pembandingnya mencakup segala arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan titik yang diperiksa, lalu bandingkan nilainya dengan titik di sekitarnya pada beberapa arah, kemudian simpulkan, misalnya x² + y² memberi nilai terendah di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki ekstrem lokal berupa nilai terendah 0 di titik asal. Latihan: periksa apakah titik (1, 1) merupakan ekstrem lokal f(x, y) = x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstrem pada fungsi tiga peubah; bentuk itu disinggung pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai permukaan grafik Bab 5 Buku 15 dan gradien Bab 1 Buku 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 ekstrem lokal dan global.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan nilai hanya pada satu arah, sehingga titik pelana disalahartikan sebagai ekstrem.</p>

  </details>

  <details>
  <summary><h3>B. Ekstrem global pada daerah tertentu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ekstrem global pada daerah tertentu, lalu menyebutkan cakupan pembandingnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan dengan seluruh titik daerah</li>
    <li>Kemungkinan ekstrem di batas daerah</li>
    <li>Contoh f(x, y) = x + y pada cakram x² + y² ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstrem global adalah nilai terendah atau tertinggi dibandingkan seluruh titik pada daerah yang ditetapkan. Pembandingnya mencakup titik dalam maupun titik batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan daerahnya, lalu periksa titik dalam dan batasnya, kemudian bandingkan nilainya, misalnya x + y pada cakram mencapai nilai terbesar di batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 memiliki nilai terkecil −√2 dan terbesar √2, keduanya di batas. Latihan: tentukan nilai terbesar f(x, y) = x² + y² pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah tak terbatas; seluruh contoh memakai daerah tertutup dan terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan nilai ekstrem pada domain terbatas Bab 5 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 ekstrem multivariabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik dalam saja lalu menyimpulkan ekstrem global, padahal nilainya dapat muncul di batas.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan lokal dan global pada satu contoh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan ekstrem lokal dari global pada satu contoh, lalu menjelaskan sebab perbedaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik lokal yang bukan global</li>
    <li>Ekstrem global yang muncul di batas</li>
    <li>Contoh f(x, y) = x² + y² pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah titik dapat menjadi ekstrem lokal tetapi bukan ekstrem global pada daerah yang lebih luas. Sebaliknya, ekstrem global dapat muncul di batas tanpa menjadi ekstrem lokal di dalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari ekstrem lokalnya, lalu bandingkan dengan nilai di seluruh daerah, kemudian simpulkan, misalnya x² + y² lokal di titik asal dan global di titik yang sama pada cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki ekstrem lokal di titik asal, dan pada cakram x² + y² ≤ 4 titik itu juga menjadi global terendah. Latihan: periksa kedudukan titik (2, 0) pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan beberapa cekungan; seluruh contoh memiliki satu cekungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta perbandingan nilai pada beberapa arah. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 ekstrem lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan ekstrem lokal pasti global, padahal nilai di tempat lain dapat lebih rendah.</p>

  </details>

  <details>
  <summary><h3>D. Tantangan pembuktian ekstrem global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan tantangan pembuktian ekstrem global, lalu menyebutkan cara mempersempit pemeriksaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembandingan dengan seluruh titik daerah</li>
    <li>Penyaringan dengan titik kritis dan batas</li>
    <li>Contoh f(x, y) = x² − y² pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Membuktikan ekstrem global menuntut pembandingan dengan seluruh titik, yang tak terhingga banyaknya. Pemeriksaan dipersempit dengan menyaring titik kritis di dalam dan titik mencurigakan di batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan titik kritis, lalu periksa batas, kemudian bandingkan nilainya, misalnya x² − y² pada cakram memberi nilai terbesar di batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² pada cakram x² + y² ≤ 1 memiliki titik kritis di titik asal, tetapi nilai terbesarnya muncul di batas. Latihan: sebutkan dua tempat yang harus diperiksa pada cakram untuk fungsi apa pun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti formal dengan kekompakan daerah; sifat daerah tertutup terbatas hanya disebut sebagai jaminan keberadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta titik kritis Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 ekstrem lokal dan global.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik kritis saja tanpa memeriksa batas, sehingga nilai terbesar terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: daerah terbuka tanpa ekstrem global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan daerah terbuka yang tidak memiliki ekstrem global, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah terbuka yang tidak memuat batasnya</li>
    <li>Nilai yang didekati tetapi tidak dicapai</li>
    <li>Contoh f(x, y) = x pada 0 < x < 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah terbuka, nilai terbesar atau terkecil dapat didekati tanpa pernah dicapai. Dalam keadaan itu fungsi tidak memiliki ekstrem global pada daerah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah batasnya termasuk, lalu periksa apakah nilai ekstremnya dicapai, kemudian simpulkan, misalnya x pada 0 < x < 1 tidak mencapai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x pada daerah 0 < x < 1 tidak memiliki nilai terbesar, karena nilai 1 hanya didekati. Latihan: periksa keberadaan nilai terkecil f(x, y) = x² + y² pada 0 < x² + y² < 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian daerah terbuka dengan penutupnya; gagasan itu hanya disebut sebagai cara praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sampai D dan menutup rangkaian konsep ekstrem. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 ekstrem multivariabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut nilai batas sebagai nilai ekstrem yang dicapai, padahal batasnya tidak termasuk daerah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kurva Tingkat dan Interpretasinya</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan gradien sebagai vektor tegak lurus secara formal; sifat itu hanya dipakai sebagai pemeriksa gambar.</p>

<p><strong>Catatan:</strong> Bab ini membaca himpunan nilai setara seperti kurva tingkat berbentuk elips sebagai peta ketinggian permukaan.</p>

  <details>
  <summary><h3>A. Menyusun kurva tingkat dari rumus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan kurva tingkat sebuah fungsi, lalu menggambarnya untuk beberapa nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tingkat f(x, y) = k</li>
    <li>Beberapa nilai k berurutan</li>
    <li>Contoh f(x, y) = x² + 4y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat adalah himpunan titik bidang tempat fungsi bernilai tetap k. Persamaannya diperoleh dengan menetapkan nilai fungsi itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan nilai k, lalu susun persamaannya, kemudian gambar untuk beberapa k, misalnya x² + 4y² = k memberi elips.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² memiliki kurva tingkat berupa elips dengan setengah sumbu √k dan √k/2. Latihan: gambar kurva tingkat x² + 4y² = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tingkat untuk nilai k negatif bila tidak terdefinisi; bentuk itu ditandai sebagai himpunan kosong.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva level Bab 4 Buku 15 dan permukaan grafik Bab 5 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 kurva tingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai x sebagai ganti nilai fungsi, sehingga kurvanya bukan kurva tingkat.</p>

  </details>

  <details>
  <summary><h3>B. Membaca ketinggian dari kerapatan kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca ketinggian permukaan dari kerapatan kurva tingkat, lalu menentukan arah pendakiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva rapat sebagai pendakian curam</li>
    <li>Kurva renggang sebagai pendakian landai</li>
    <li>Contoh f(x, y) = x² + y² di sekitar titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat yang rapat menandakan pendakian curam, sedangkan yang renggang menandakan pendakian landai. Arah pendakian selalu menuju kurva dengan nilai lebih besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar beberapa kurva tingkat, lalu periksa jaraknya, kemudian tentukan arah pendakiannya, misalnya x² + y² makin rapat di dekat tepi luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva tingkat x² + y² = 1, 4, dan 9 berjarak 1, 1, dan 1 sepanjang sumbu x, tetapi makin rapat di dekat titik asal pada arah lain. Latihan: bandingkan kerapatan kurva tingkat x² + y² = 1 dan 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas skala gambar; kerapatan hanya dibandingkan pada gambar dengan skala seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva level Bab 4 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 peta ketinggian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan arah pendakian dari satu kurva saja, padahal arahnya dibaca dari perbandingan dua kurva.</p>

  </details>

  <details>
  <summary><h3>C. Kurva tingkat elips dan letak ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan letak ekstrem dari bentuk kurva tingkat elips, lalu menjelaskannya secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elips yang mengecil menuju puncak</li>
    <li>Elips yang membesar menuju lembah</li>
    <li>Contoh f(x, y) = 9 − x² − 4y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat berbentuk elips yang mengecil ke satu titik menandakan puncak, sedangkan yang membesar dari satu titik menandakan lembah. Titik penyusutan atau asal pembesaran itu adalah calon ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar beberapa kurva tingkat, lalu periksa arah penyusutannya, kemudian tentukan calon ekstremnya, misalnya 9 − x² − 4y² mengecil menuju titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 9 − x² − 4y² memiliki kurva tingkat elips yang mengecil menuju titik asal, sehingga titik asal menjadi calon puncak. Latihan: tentukan calon ekstrem f(x, y) = x² + 4y² − 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa calon itu benar-benar ekstrem; pembuktian dilakukan dengan uji turunan kedua pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan elips Buku 01 Bab 9. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 kurva tingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik penyusutan sebagai puncak tanpa memeriksa kurva tingkat di sekitarnya.</p>

  </details>

  <details>
  <summary><h3>D. Peta ketinggian dan bentuk permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta ketinggian sederhana, lalu menebak bentuk permukaannya dalam kalimat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peta ketinggian dari beberapa kurva</li>
    <li>Tebakan bentuk: lembah, puncak, atau pelana</li>
    <li>Contoh f(x, y) = x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta ketinggian memuat beberapa kurva tingkat sekaligus, dan polanya menunjukkan bentuk permukaan. Pola elips terpusat menandakan lembah atau puncak, sedangkan pola hiperbola menandakan pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar beberapa kurva tingkat, lalu periksa polanya, kemudian tebak bentuk permukaannya, misalnya x² − y² memberi hiperbola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memiliki kurva tingkat berupa hiperbola, sehingga permukaannya berbentuk pelana di titik asal. Latihan: tebak bentuk permukaan dari kurva tingkat x² + y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembacaan peta ketinggian dengan garis kontinu rapat; seluruh contoh memakai beberapa kurva terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan permukaan pelana Bab 9 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 kurva tingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bentuk permukaan dari satu kurva tingkat saja, padahal polanya yang menentukan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kurva tingkat kosong dan satu titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kurva tingkat yang kosong atau hanya satu titik, lalu menjelaskan artinya bagi nilai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva kosong di luar jangkauan nilai</li>
    <li>Kurva satu titik pada nilai ekstrem</li>
    <li>Contoh f(x, y) = x² + y² pada k = −1 dan k = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat kosong berarti nilai k berada di luar jangkauan fungsi, sedangkan kurva satu titik menandakan k tepat pada nilai ekstrem. Keduanya dipakai memeriksa jangkauan nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jangkauan nilainya, lalu bandingkan k dengan jangkauan itu, kemudian simpulkan bentuk kurvanya, misalnya x² + y² ≥ 0 sehingga k = −1 kosong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memberi kurva tingkat kosong pada k = −1 dan kurva satu titik pada k = 0. Latihan: tentukan kurva tingkat x² + 4y² pada k = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tingkat pada fungsi tak kontinu; seluruh fungsi pada bab ini kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kurva tingkat. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 peta ketinggian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar kurva tingkat kosong sebagai titik asal, padahal himpunannya tidak berisi titik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Kondisi Kritis dan Uji Gradien Nol</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan kedua secara penuh; uji itu dibangun pada Bab 4, sedangkan bab ini memakai pemeriksaan geometris sederhana.</p>

<p><strong>Catatan:</strong> Bab ini mencari titik kritis melalui turunan parsial nol lalu memeriksanya secara geometris.</p>

  <details>
  <summary><h3>A. Mencari titik kritis dengan gradien nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik kritis sebuah fungsi dua peubah, lalu menyusun daftar kandidatnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian f_x = 0 dan f_y = 0 sekaligus</li>
    <li>Daftar kandidat dari sistem dua persamaan</li>
    <li>Contoh f(x, y) = x² + y² − 4x + 2y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis adalah titik yang membuat kedua turunan parsial orde satu bernilai nol. Pencariannya berarti menyelesaikan sistem dua persamaan secara bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kedua persamaan turunan parsialnya, lalu selesaikan sistemnya, kemudian tuliskan titik kandidatnya, misalnya x² + y² − 4x + 2y memberi (2, −1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x + 2y memiliki titik kritis (2, −1) yang diperoleh dari 2x − 4 = 0 dan 2y + 2 = 0. Latihan: cari titik kritis f(x, y) = x² + 4y² − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis di tepi domain; titik tepi dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 Buku 17 dan kondisi stasioner Bab 4 Buku 17. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan kedua persamaan secara terpisah tanpa memeriksa kesesuaiannya, sehingga titiknya bukan kandidat.</p>

  </details>

  <details>
  <summary><h3>B. Titik kritis pada fungsi dengan suku hasil kali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari titik kritis fungsi yang memuat suku hasil kali, lalu menangani sistemnya dengan substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem yang memuat suku xy</li>
    <li>Penyelesaian dengan substitusi</li>
    <li>Contoh f(x, y) = x² + y² + xy − 3x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dengan suku hasil kali memberi sistem yang saling terkait, sehingga penyelesaiannya memerlukan substitusi. Hasilnya dapat berupa satu titik atau beberapa titik kandidat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kedua persamaannya, lalu nyatakan satu peubah dari persamaan pertama, kemudian substitusikan ke persamaan kedua, misalnya x² + y² + xy − 3x memberi (2, −1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² + xy − 3x memiliki titik kritis (2, −1) dari sistem 2x + y = 3 dan 2y + x = 0. Latihan: cari titik kritis f(x, y) = x² + y² − xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang menghasilkan lebih dari tiga titik kandidat; seluruh contoh dibatasi pada satu atau dua titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sistem persamaan linear Buku 01 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 syarat kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku hasil kali saat menurunkan, sehingga sistemnya menjadi tidak lengkap.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan geometris titik kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa titik kritis secara geometris, lalu menyimpulkan bentuk permukaan di sekitarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan dengan penampang pada dua arah</li>
    <li>Bentuk lembah, puncak, atau pelana</li>
    <li>Contoh f(x, y) = x² + y² dan x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan geometris dilakukan dengan memotong permukaan pada dua arah melalui titik kritis. Bentuk potongannya menunjukkan apakah titik itu lembah, puncak, atau pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama potong pada arah x, lalu pada arah y, kemudian simpulkan jenisnya, misalnya x² + y² memberi dua parabola terbuka ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di titik kritis asal memberi dua penampang terbuka ke atas sehingga lembah, sedangkan x² − y² memberi satu terbuka ke atas dan satu ke bawah. Latihan: periksa titik kritis f(x, y) = −x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis dengan penampang yang berubah bentuk; uji penuh dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penampang potong Bab 6 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 uji gradien nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu penampang saja, sehingga pelana tampak sebagai lembah.</p>

  </details>

  <details>
  <summary><h3>D. Titik kritis yang bukan ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan titik kritis yang bukan ekstrem, lalu menjelaskan sebabnya dari bentuk permukaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik pelana sebagai lawan contoh</li>
    <li>Nilai yang naik dan turun di sekitar titik</li>
    <li>Contoh f(x, y) = x y di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis dapat berupa titik pelana, yaitu titik yang nilainya naik pada satu arah dan turun pada arah lain. Titik seperti itu bukan ekstrem lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa nilai fungsi pada dua arah, lalu bandingkan tandanya, kemudian simpulkan bahwa titik itu pelana, misalnya xy memberi 0,25 dan −0,25.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x y memiliki titik kritis di titik asal, tetapi f(0,5; 0,5) = 0,25 dan f(0,5; −0,5) = −0,25 sehingga titik asal berupa pelana. Latihan: periksa titik asal pada f(x, y) = x² − 4y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis dengan garis pelana; seluruh contoh memiliki satu titik pelana terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan permukaan pelana Bab 9 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik kritis sebagai ekstrem karena kedua turunannya nol.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: titik kritis di sepanjang garis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali titik kritis di sepanjang garis, lalu menjelaskan akibatnya bagi kesimpulan ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol pada seluruh garis</li>
    <li>Kesimpulan ekstrem yang tidak tunggal</li>
    <li>Contoh f(x, y) = y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian fungsi memiliki titik kritis di sepanjang garis, bukan hanya di satu titik. Dalam keadaan itu kesimpulan ekstremnya tidak tunggal dan perlu diperiksa sebagai daerah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari himpunan gradien nol, lalu periksa bentuk himpunannya, kemudian simpulkan, misalnya y² memberi garis y = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = y² memiliki titik kritis di sepanjang garis y = 0, dan setiap titik pada garis itu menjadi nilai terendah pada arah y. Latihan: cari himpunan titik kritis f(x, y) = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengklasifikasikan himpunan kritis yang lebih rumit; pembahasan dibatasi pada titik dan garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kondisi kritis. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 syarat kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan titik kritis selalu satu titik, sehingga garis kritis terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Matriks Hessian dan Uji Turunan Kedua</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan aljabar linear nilai eigen secara rinci; sifat tanda matriks hanya dipakai lewat pemeriksaan langsung pada kasus dua dan tiga peubah.</p>

<p><strong>Catatan:</strong> Bab ini membentuk matriks turunan kedua dan memakai determinannya untuk mengklasifikasikan titik kritis. Uji dua kali dua memakai D dan fxx; untuk dimensi umum klasifikasikan lewat definiteness matriks, bukan determinan saja.</p>

  <details>
  <summary><h3>A. Menyusun matriks Hessian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks Hessian sebuah fungsi dua peubah, lalu menghitungnya di satu titik kritis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat turunan orde dua sebagai entri matriks</li>
    <li>Kesamaan turunan campuran pada fungsi mulus</li>
    <li>Contoh f(x, y) = x² + 4y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks Hessian memuat turunan parsial orde dua tersusun dalam bentuk dua kali dua. Pada fungsi mulus, kedua entri campurannya sama sehingga matriksnya simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung keempat turunan orde duanya, lalu susun matriksnya, kemudian substitusikan titik kritisnya, misalnya x² + 4y² memberi matriks diagonal (2, 8).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² memiliki Hessian dengan entri 2, 0, 0, dan 8 di setiap titik. Latihan: susun Hessian f(x, y) = x² + y² + xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Hessian untuk fungsi lebih dari tiga peubah; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan orde dua Buku 16 Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan turunan campuran pada posisi yang salah, sehingga matriksnya tidak simetris.</p>

  </details>

  <details>
  <summary><h3>B. Determinan Hessian dan perannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung determinan Hessian, lalu menjelaskan perannya pada uji turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Determinan sebagai selisih hasil kali silang</li>
    <li>Nilai determinan positif, negatif, atau nol</li>
    <li>Contoh f(x, y) = x² + 4y² dan x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Hessian adalah f_xx f_yy dikurangi kuadrat f_xy. Nilai positif atau negatifnya menjadi penanda pertama jenis titik kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung keempat entri Hessian, lalu susun determinannya, kemudian periksa tandanya, misalnya x² + 4y² memberi 16.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² memiliki determinan 16 yang positif, sedangkan x² − y² memiliki determinan −4 yang negatif. Latihan: hitung determinan Hessian f(x, y) = x² + y² + xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas determinan untuk matriks tiga kali tiga secara rinci; kasus itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan campuran Buku 16 Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 matriks Hessian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan entri diagonal sebagai determinan, sehingga tandanya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Uji turunan kedua dengan determinan dan f_xx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan titik kritis dengan uji turunan kedua, lalu menuliskan kesimpulan tiap kasus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Determinan positif dan f_xx positif sebagai lembah</li>
    <li>Determinan positif dan f_xx negatif sebagai puncak</li>
    <li>Determinan negatif sebagai pelana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila determinan positif, jenis titik ditentukan tanda f_xx: positif memberi lembah, negatif memberi puncak. Bila determinan negatif, titiknya berupa pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung determinan dan f_xx, lalu cocokkan dengan tiga kasus, kemudian simpulkan, misalnya x² + 4y² memberi lembah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² memiliki determinan 16 dan f_xx = 2 sehingga titik asal lembah, sedangkan x² − y² memiliki determinan −4 sehingga titik asal pelana. Latihan: klasifikasikan titik kritis f(x, y) = −x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus determinan nol; keadaan itu dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan titik kritis Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 uji determinan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tanda determinan saja tanpa memeriksa tanda f_xx, sehingga puncak disalahartikan sebagai lembah.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil uji dengan nilai di sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil uji turunan kedua dengan nilai fungsi di sekitar titik, lalu memastikan kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fungsi pada beberapa titik di sekitar</li>
    <li>Perbandingan dengan nilai di titik kritis</li>
    <li>Contoh f(x, y) = x² + 4y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil uji turunan kedua diperiksa dengan menghitung nilai fungsi pada beberapa titik di sekitar titik kritis. Kesimpulan uji harus sesuai dengan pola nilai tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai di titik kritis, lalu hitung nilai di beberapa titik sekitar, kemudian bandingkan, misalnya x² + 4y² selalu lebih besar daripada nilai di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² bernilai 0 di titik asal dan positif di semua titik lain, sesuai kesimpulan lembah. Latihan: periksa kesimpulan pelana pada f(x, y) = x y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan kurva tingkat; pemeriksaan memakai nilai pada beberapa titik saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan pemeriksaan geometris Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik pemeriksa yang kebetulan bernilai sama, sehingga kesimpulannya tidak meyakinkan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: determinan nol dan uji yang gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali determinan nol, lalu menjelaskan mengapa uji turunan kedua tidak memberi kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Determinan nol sebagai kasus tak pasti</li>
    <li>Kebutuhan uji alternatif</li>
    <li>Contoh f(x, y) = x⁴ + y⁴ dan x y di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Hessian nol membuat uji turunan kedua tidak memberi kesimpulan. Jenis titik kritis harus ditentukan dengan pemeriksaan lain di sekitar titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung determinannya, lalu periksa apakah nilainya nol, kemudian pilih pemeriksaan alternatif, misalnya x⁴ + y⁴ memberi determinan nol di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x⁴ + y⁴ memiliki determinan Hessian nol di titik asal, sehingga jenis titiknya ditentukan dengan pemeriksaan nilai di sekitarnya. Latihan: periksa determinan Hessian x y di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lanjutan dengan turunan orde lebih tinggi; kasus tak pasti hanya diserahkan ke Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian uji turunan kedua. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 matriks Hessian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik kritis sebagai pelana hanya karena determinannya nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Klasifikasi Titik Kritis dan Kasus Tak Pasti</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan uji turunan orde tiga dan keempat secara formal; pemeriksaan alternatif dibatasi pada nilai di sekitar titik dan bentuk penampang.</p>

<p><strong>Catatan:</strong> Bab ini menangani determinan nol yang hasilnya belum pasti dengan uji alternatif di sekitar titik.</p>

  <details>
  <summary><h3>A. Mengapa determinan nol belum memberi kesimpulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa determinan nol belum memberi kesimpulan, lalu menyebutkan langkah lanjutan yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga kemungkinan pada determinan nol</li>
    <li>Lembah, puncak, pelana, atau datar</li>
    <li>Contoh x⁴ + y⁴, −x⁴ − y⁴, dan x y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan nol dapat terjadi pada lembah, puncak, pelana, bahkan bagian permukaan yang datar. Karena itu hasil uji belum menentukan apa pun sebelum pemeriksaan lanjutan dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama catat bahwa determinannya nol, lalu pilih pemeriksaan lanjutan, kemudian simpulkan setelah pemeriksaan itu, misalnya x⁴ + y⁴ memberi lembah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x⁴ + y⁴ memiliki determinan nol di titik asal dan berupa lembah, sedangkan −x⁴ − y⁴ juga determinan nol tetapi berupa puncak. Latihan: periksa determinan Hessian x³ di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret Taylor untuk memutuskan kasus tak pasti; pemeriksaan dilakukan dengan nilai dan penampang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji turunan kedua Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 kasus tak pasti.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jenis titik dari determinan nol, padahal tandanya tidak memberi informasi apa pun.</p>

  </details>

  <details>
  <summary><h3>B. Uji alternatif dengan nilai di sekitar titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai uji nilai di sekitar titik, lalu mengklasifikasikan titik kritis yang tak pasti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai pada beberapa arah di sekitar titik</li>
    <li>Pola naik atau turun ke segala arah</li>
    <li>Contoh f(x, y) = x⁴ + y⁴ di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji alternatif membandingkan nilai fungsi di titik kritis dengan nilai pada beberapa titik di sekitarnya. Pola naik ke segala arah menandakan lembah, dan pola turun menandakan puncak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai di titik kritis, lalu hitung nilai pada beberapa arah, kemudian simpulkan polanya, misalnya x⁴ + y⁴ selalu positif di luar titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x⁴ + y⁴ bernilai 0 di titik asal dan positif di delapan arah pemeriksaan, sehingga titik asal berupa lembah. Latihan: periksa jenis titik asal pada f(x, y) = −x⁴ − y⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah arah yang memadai; delapan arah dipakai sebagai pemeriksaan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan nilai Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 kasus determinan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa satu arah saja lalu menyimpulkan, sehingga pelana tampak sebagai lembah.</p>

  </details>

  <details>
  <summary><h3>C. Uji alternatif dengan penampang potong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai penampang potong sebagai uji alternatif, lalu menyimpulkan jenis titik dari bentuk potongannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampang pada dua arah utama</li>
    <li>Bentuk potongan yang berbeda-beda</li>
    <li>Contoh f(x, y) = x² y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang potong melalui titik kritis memperlihatkan bentuk permukaan pada arah yang dipotong. Bila dua arah memberi bentuk berbeda, titik itu bukan ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama potong pada arah x, lalu pada arah y, kemudian bandingkan bentuknya, misalnya x² y² memberi nol di sepanjang kedua sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² y² memiliki penampang yang nol di sepanjang kedua sumbu, sehingga di titik asal permukaannya datar pada dua arah. Latihan: potong f(x, y) = x⁴ + y⁴ pada arah x = y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang miring yang rumit; penampang diambil pada arah sumbu dan diagonal utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penampang potong Bab 6 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 uji alternatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil penampang yang tidak melalui titik kritis, sehingga bentuknya tidak berkaitan.</p>

  </details>

  <details>
  <summary><h3>D. Klasifikasi lengkap sebuah fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan seluruh titik kritis sebuah fungsi, lalu menyusun kesimpulan lengkapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar titik kritis beserta jenisnya</li>
    <li>Pemeriksaan bertahap: determinan lalu uji alternatif</li>
    <li>Contoh f(x, y) = x⁴ + y⁴ − 2x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi lengkap memuat seluruh titik kritis beserta jenisnya. Pemeriksaannya bertahap: uji turunan kedua lebih dahulu, lalu uji alternatif untuk kasus tak pasti.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari seluruh titik kritis, lalu terapkan uji turunan kedua, kemudian pakai uji alternatif bila perlu, misalnya x⁴ + y⁴ − 2x² memberi tiga titik kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x⁴ + y⁴ − 2x² memiliki titik kritis di (0, 0), (1, 0), dan (−1, 0) dengan jenis yang berbeda. Latihan: kumpulkan titik kritis f(x, y) = x² + y² − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi pada fungsi tiga peubah; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan titik kritis Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 kasus tak pasti.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada satu titik kritis, sehingga titik lain yang mungkin lebih penting terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: permukaan datar di sekitar titik kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali permukaan yang datar di sekitar titik kritis, lalu menjelaskan akibatnya bagi kesimpulan ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai yang sama di seluruh arah</li>
    <li>Titik kritis yang tidak tergolong ekstrem tegas</li>
    <li>Contoh f(x, y) = x² y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian permukaan datar di sekitar titik kritis sehingga titik itu tidak tergolong lembah, puncak, maupun pelana secara tegas. Kesimpulannya harus dinyatakan sebagai kasus datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa nilai pada beberapa arah, lalu periksa apakah semuanya sama, kemudian simpulkan, misalnya x² y² memberi nol di sepanjang kedua sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² y² bernilai nol di sepanjang kedua sumbu, tetapi positif di titik lain, sehingga titik asal bukan pelana maupun lembah tegas. Latihan: periksa titik asal pada f(x, y) = x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi formal untuk kasus datar; kesimpulan dinyatakan secara deskriptif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus tak pasti. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 kasus determinan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa salah satu dari tiga jenis titik pada kasus datar, padahal tidak satu pun berlaku tegas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Ekstrem pada Domain Tertutup dan Terbatas</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pengali Lagrange untuk batas lengkung yang rumit; batas pada bab ini ditangani dengan substitusi atau parameterisasi sederhana.</p>

<p><strong>Catatan:</strong> Bab ini memeriksa interior dan seluruh batas wilayah tertutup agar ekstrem global benar-benar ditemukan.</p>

  <details>
  <summary><h3>A. Pemeriksaan titik kritis di interior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa titik kritis di interior domain tertutup, lalu mencatat nilainya untuk perbandingan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kritis yang terletak di dalam domain</li>
    <li>Nilai fungsi di titik kritis sebagai pembanding</li>
    <li>Contoh f(x, y) = x² + y² pada cakram x² + y² ≤ 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis di interior domain diperiksa lebih dahulu, dan nilainya dicatat sebagai pembanding. Titik kritis di luar domain diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik kritisnya, lalu periksa apakah terletak di dalam domain, kemudian catat nilainya, misalnya x² + y² memberi titik asal dengan nilai 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² pada cakram x² + y² ≤ 4 memiliki titik kritis di titik asal dengan nilai 0. Latihan: periksa titik kritis f(x, y) = x² + y² − 2x pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis pada tepi domain; titik tepi dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai titik kritis Bab 3 dan uji turunan kedua Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 ekstrem pada himpunan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik kritis di luar domain, sehingga perbandingan nilainya tidak sah.</p>

  </details>

  <details>
  <summary><h3>B. Pemeriksaan batas dengan substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas domain dengan substitusi, lalu menentukan nilai ekstrem pada batas itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi persamaan batas ke fungsi</li>
    <li>Fungsi satu peubah pada batas</li>
    <li>Contoh f(x, y) = x² + y² pada lingkaran x² + y² = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas domain, fungsi dua peubah berubah menjadi fungsi satu peubah setelah persamaan batas disubstitusikan. Nilai ekstremnya dicari dengan alat satu peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis persamaan batasnya, lalu substitusikan ke fungsinya, kemudian cari nilai ekstrem fungsi satu peubah itu, misalnya x² + y² pada lingkaran berjari-jari 2 selalu bernilai 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² pada lingkaran x² + y² = 4 bernilai tetap 4 di seluruh batas. Latihan: periksa batas f(x, y) = x + y pada lingkaran x² + y² = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi batas yang rumit; batas selalu berbentuk lingkaran atau garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi satu peubah Buku 05. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pemeriksaan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa batas dengan memasukkan satu titik saja, sehingga nilai terbesar di batas terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan nilai interior dan batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan nilai interior dengan nilai batas, lalu menyimpulkan ekstrem globalnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar nilai dari interior dan batas</li>
    <li>Pemilihan nilai terbesar dan terkecil</li>
    <li>Contoh f(x, y) = x + y pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstrem global ditentukan dengan membandingkan seluruh nilai yang tercatat dari interior dan batas. Nilai terbesar dan terkecil pada daftar itu menjadi jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun daftar nilainya, lalu pilih yang terbesar dan terkecil, kemudian nyatakan letaknya, misalnya x + y pada cakram memberi √2 dan −√2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 bernilai 0 di titik asal, sedangkan nilai terbesarnya √2 dan terkecilnya −√2 di batas. Latihan: tentukan ekstrem global f(x, y) = x² + y² pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan beberapa komponen batas; pemeriksaan tetap memakai daftar nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta nilai ekstrem Bab 1. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 domain tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hanya nilai interior, sehingga ekstrem di batas terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Domain berbentuk persegi dan segitiga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa domain berbentuk persegi dan segitiga, lalu menangani tiap sisi batasnya secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat sisi persegi sebagai empat batas</li>
    <li>Tiga sisi segitiga dan titik sudutnya</li>
    <li>Contoh f(x, y) = x y pada persegi 0 ≤ x, y ≤ 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain berbentuk persegi memiliki empat sisi batas, dan segitiga memiliki tiga sisi beserta titik sudutnya. Setiap sisi diperiksa terpisah sebagai fungsi satu peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar domainnya, lalu periksa tiap sisinya, kemudian periksa titik sudutnya, misalnya xy pada persegi satuan mencapai 1 di (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x y pada persegi 0 ≤ x ≤ 1 dan 0 ≤ y ≤ 1 bernilai 0 di dua sisi dan mencapai 1 di titik (1, 1). Latihan: periksa f(x, y) = x + y pada persegi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain dengan sisi miring lengkung; bentuk itu diserahkan ke pengali Lagrange Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan garis pada bidang Buku 01 Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 ekstrem pada himpunan tertutup.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa dua sisi saja, sehingga nilai di sisi lain terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: domain tanpa titik kritis interior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani domain yang tidak memiliki titik kritis interior, lalu menyimpulkan letak ekstremnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi linear tanpa titik kritis</li>
    <li>Ekstrem yang seluruhnya berada di batas</li>
    <li>Contoh f(x, y) = 2x + 3y pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi linear tidak memiliki titik kritis, sehingga seluruh nilai ekstremnya berada di batas domain. Pemeriksaan karena itu dipusatkan pada batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah ada titik kritis interior, lalu periksa batasnya bila tidak ada, kemudian simpulkan, misalnya 2x + 3y mencapai ekstrem di batas cakram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2x + 3y pada cakram x² + y² ≤ 1 tidak memiliki titik kritis interior, dan nilai terbesarnya √13 muncul di batas. Latihan: tentukan letak ekstrem f(x, y) = x − y pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi linear pada domain tidak terbatas; bentuk itu tidak memiliki ekstrem global.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian domain tertutup. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pemeriksaan batas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi tidak memiliki ekstrem karena tidak ada titik kritis, padahal ekstremnya di batas.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metode Substitusi untuk Optimasi Terbatas Sederhana</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pengali Lagrange dan tanpa kendala berbentuk kurva tertutup; keduanya dibahas pada Bab 8 sampai Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini mengurangi peubah melalui kendala sederhana sebelum optimasi dikerjakan.</p>

  <details>
  <summary><h3>A. Menyatakan satu peubah dari kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan satu peubah dari persamaan kendala, lalu memeriksa hasilnya dengan substitusi balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan peubah yang paling mudah dipisahkan</li>
    <li>Pemeriksaan dengan substitusi balik</li>
    <li>Contoh kendala x + y = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode substitusi dimulai dengan menyatakan satu peubah dari persamaan kendala. Pemilihan peubah didasarkan pada kemudahan aljabarnya, dan hasilnya diperiksa dengan substitusi balik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih peubah yang mudah dipisahkan, lalu nyatakan dalam peubah lain, kemudian periksa dengan substitusi balik, misalnya x + y = 10 memberi y = 10 − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendala x + y = 10 diperoleh y = 10 − x, yang dapat diperiksa dengan x = 3 memberi y = 7. Latihan: nyatakan y dari kendala 2x + y = 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang tidak dapat dipisahkan; bentuk itu menjadi bahan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai laju terbatas Buku 16 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 optimasi dengan substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan peubah dengan tanda yang salah, sehingga kendalanya tidak lagi dipenuhi.</p>

  </details>

  <details>
  <summary><h3>B. Mengubah masalah menjadi satu peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah masalah terbatas menjadi masalah satu peubah, lalu menyebutkan daerah berlakunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi kendala ke fungsi sasaran</li>
    <li>Daerah berlaku peubah yang tersisa</li>
    <li>Contoh luas persegi panjang dengan keliling 20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah satu peubah dinyatakan, fungsi sasaran berubah menjadi fungsi satu peubah. Daerah berlakunya dibaca dari syarat panjang sisi yang tidak boleh negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan kendalanya, lalu tentukan daerah berlakunya, kemudian optimalkan fungsi satu peubah itu, misalnya luas dengan keliling 20 memberi 10x − x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas persegi panjang dengan keliling 20 adalah x(10 − x), dengan 0 ≤ x ≤ 10. Latihan: susun fungsi satu peubah untuk luas dengan keliling 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang menghasilkan fungsi satu peubah berderajat tinggi; derajat tetap rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi satu peubah Buku 05. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang syarat panjang sisi positif, sehingga muncul jawaban yang tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Mengoptimalkan fungsi satu peubah hasil substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoptimalkan fungsi satu peubah hasil substitusi, lalu menafsirkan jawabannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan pertama sama dengan nol</li>
    <li>Pemeriksaan titik ujung daerah</li>
    <li>Contoh luas 10x − x² pada 0 ≤ x ≤ 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi satu peubah hasil substitusi dioptimalkan dengan turunan pertama yang nol. Titik ujung daerah juga diperiksa karena nilai ekstrem dapat muncul di sana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama turunkan fungsinya, lalu cari titik dengan turunan nol, kemudian periksa titik ujungnya, misalnya 10 − 2x memberi x = 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas 10x − x² memiliki turunan 10 − 2x yang nol di x = 5, sehingga luas terbesarnya 25 pada persegi 5 kali 5. Latihan: cari luas terbesar dengan keliling 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji turunan kedua satu peubah secara rinci; pemeriksaan cukup dengan nilai di sekitar titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan optimasi satu peubah Buku 05. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 substitusi kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik dengan turunan nol saja tanpa memeriksa titik ujung daerahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan jawaban dalam konteks kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan jawaban optimasi terbatas dalam konteks kendalanya, lalu memeriksa kesesuaiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan jawaban terhadap persamaan kendala</li>
    <li>Tafsir ukuran atau biaya yang diperoleh</li>
    <li>Contoh persegi 5 kali 5 dengan keliling 20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban optimasi terbatas ditafsirkan sebagai ukuran atau besaran yang memenuhi kendala. Pemeriksaannya dilakukan dengan memasukkan jawaban itu ke persamaan kendalanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa jawabannya pada kendala, lalu tafsirkan besarannya, kemudian simpulkan, misalnya 5 kali 5 memenuhi keliling 20.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi 5 kali 5 dengan keliling 20 memiliki luas terbesar 25 di antara seluruh persegi panjang berkeliling 20. Latihan: tafsirkan jawaban luas terbesar dengan keliling 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala dengan satuan campuran; seluruh besaran memakai satuan yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan tafsir hasil Buku 16 Bab 21. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 optimasi dengan substitusi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan jawaban tanpa memeriksa kendalanya, sehingga jawaban yang melanggar kendala tetap dilaporkan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kendala yang memotong daerah kosong</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kendala yang tidak berpotongan dengan daerah berlaku, lalu menjelaskan akibatnya bagi masalah optimasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala di luar jangkauan daerah</li>
    <li>Ketiadaan jawaban yang sah</li>
    <li>Contoh keliling 20 dengan sisi minimal 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala dapat tidak berpotongan dengan daerah berlaku sehingga masalahnya tidak memiliki jawaban sah. Keadaan itu dikenali dari syarat yang bertentangan sebelum perhitungan dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa syarat daerahnya, lalu bandingkan dengan kendalanya, kemudian simpulkan, misalnya sisi minimal 6 tidak mungkin dengan keliling 20.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi panjang dengan keliling 20 dan sisi minimal 6 tidak memiliki jawaban sah, karena keliling minimumnya 24. Latihan: periksa kendala luas 100 dengan sisi maksimal 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang hanya bersentuhan di satu titik; bentuk itu diperiksa sebagai kasus tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian metode substitusi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala sederhana.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan jawaban aljabar pada kendala yang bertentangan, sehingga muncul panjang sisi negatif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengali Lagrange: Satu Kendala</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kendala ganda; bentuk itu dibahas pada Bab 9, dan kegagalan syarat kendala dibahas pada Bab 11.</p>

<p><strong>Catatan:</strong> Bab ini membangun persamaan gradien f = pengali kali gradien g dan menyelesaikan sistemnya. Bab ini pemilik lengkap metode Lagrange beserta sistem gradien kendalanya. Lagrange menghasilkan kandidat ketika gradien kendala independen, sementara optimasi akhir tetap menuntut pemeriksaan nilai, orde dua, dan batas.</p>

  <details>
  <summary><h3>A. Persamaan gradien dan pengali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan gradien bersamaan untuk satu kendala, lalu menyebutkan arti pengalinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ∇f = λ ∇g</li>
    <li>Tiga persamaan dengan tiga bilangan tak diketahui</li>
    <li>Contoh f(x, y) = x² + y² dengan x + y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode pengali Lagrange menyatakan bahwa gradien fungsi sasaran sejajar gradien kendala di titik kandidat. Persamaannya ditulis ∇f = λ ∇g dengan λ sebagai pengali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kedua gradiennya, lalu tuliskan persamaan komponennya beserta kendalanya, kemudian selesaikan sistemnya, misalnya x² + y² dengan x + y = 4 memberi (2, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala x + y = 4 memiliki kandidat (2, 2) dengan λ = 4. Latihan: cari kandidat f(x, y) = x² + y² dengan x + y = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat independensi gradien kendala; syarat itu dinyatakan pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Buku 17 Bab 1 dan kendala Buku 16 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan pengali lebih awal sehingga sistemnya kehilangan satu persamaan.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan sistem tiga persamaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem tiga persamaan metode Lagrange, lalu memeriksa jawabannya pada kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua persamaan gradien dan satu persamaan kendala</li>
    <li>Eliminasi pengali dengan pembagian</li>
    <li>Contoh f(x, y) = x y dengan x + y = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem metode Lagrange terdiri atas dua persamaan gradien dan satu persamaan kendala. Pengali dieliminasi dengan membagi kedua persamaan gradien, lalu kendalanya dipakai menyelesaikan peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bagi kedua persamaan gradien untuk mengeliminasi pengali, lalu gunakan kendalanya, kemudian periksa jawabannya, misalnya xy dengan x + y = 10 memberi (5, 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x y dengan kendala x + y = 10 memiliki kandidat (5, 5) dengan λ = 5. Latihan: cari kandidat f(x, y) = x y dengan 2x + y = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang menghasilkan lebih dari dua kandidat; seluruh contoh dibatasi pada satu kandidat positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sistem persamaan Buku 01 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 metode Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi tanpa memeriksa kemungkinan komponen nol, sehingga satu kandidat terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan nilai pengali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai pengali, lalu menjelaskan artinya bagi perubahan kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali sebagai laju nilai optimum terhadap kendala</li>
    <li>Tafsir tanda dan besar pengali</li>
    <li>Contoh f(x, y) = x y dengan x + y = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pengali menyatakan laju perubahan nilai optimum terhadap perubahan konstanta kendala. Besarnya menunjukkan seberapa peka nilai optimum pada kendala itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai pengalinya, lalu tafsirkan besar dan tandanya, kemudian hubungkan dengan perubahan kendala, misalnya λ = 5 berarti menambah satu satuan kendala menaikkan nilai optimum sekitar 5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x y dengan x + y = 10, λ = 5 berarti menaikkan kendala menjadi 11 menaikkan hasil optimum sekitar 5. Latihan: tafsirkan λ = 3 pada sebuah masalah terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir ekonomi secara formal; tafsir dibatasi pada perubahan nilai optimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir laju Buku 16 Bab 19. Sumber: Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §10.8 pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pengali sebagai nilai optimum itu sendiri, padahal pengali adalah laju perubahannya.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kandidat dengan nilai fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kandidat Lagrange dengan nilai fungsi, lalu memilih kandidat terbaik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fungsi di setiap kandidat</li>
    <li>Perbandingan untuk memilih optimum</li>
    <li>Contoh dua kandidat pada kendala lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Lagrange hanya memberi kandidat, sehingga pemilihan optimum dilakukan dengan membandingkan nilai fungsinya. Kandidat dengan nilai terbesar atau terkecil menjadi jawabannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsi di tiap kandidat, lalu bandingkan, kemudian pilih yang sesuai, misalnya dua kandidat pada lingkaran memberi nilai 1 dan −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x y pada kendala x² + y² = 2 memiliki kandidat (1, 1) dan (−1, −1) dengan nilai 1, serta (1, −1) dan (−1, 1) dengan nilai −1. Latihan: bandingkan nilai kedua kandidat f(x, y) = x + y pada x² + y² = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji orde kedua berkendala; pemilihan dilakukan dengan perbandingan nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan nilai ekstrem Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 pengali Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kandidat pertama yang ditemukan tanpa membandingkan nilainya.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kendala dengan gradien nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kendala yang gradiennya nol di satu titik, lalu menjelaskan akibatnya bagi metode Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien kendala nol di titik kandidat</li>
    <li>Syarat independensi yang gagal</li>
    <li>Contoh kendala x² + y² = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode Lagrange memerlukan gradien kendala yang tidak nol di titik kandidat. Bila gradiennya nol, persamaan ∇f = λ ∇g tidak memberi informasi dan kandidat harus diperiksa terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien kendalanya, lalu periksa apakah nol di titik itu, kemudian periksa titiknya secara terpisah, misalnya x² + y² = 0 hanya berisi titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x² + y² = 0 hanya berisi titik asal sehingga gradiennya nol, dan masalahnya diselesaikan dengan memeriksa titik itu langsung. Latihan: periksa kendala x² = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori kendala singular secara penuh; kasus itu hanya ditandai dan diperiksa langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian satu kendala. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 metode Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan gradien pada kendala dengan gradien nol, sehingga diperoleh persamaan yang tidak bermakna.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pengali Lagrange: Dua atau Lebih Kendala</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan aljabar linear kebebasan linear secara formal; independensi gradien kendala hanya diperiksa dengan membandingkan vektornya.</p>

<p><strong>Catatan:</strong> Bab ini memperluas metode pengali ke sistem dengan beberapa persamaan kendala sekaligus. Sistem majemuk juga menghasilkan kandidat dengan prasyarat gradien kendala independen.</p>

  <details>
  <summary><h3>A. Bentuk persamaan dengan dua pengali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan gradien bersamaan untuk dua kendala, lalu menyebutkan banyaknya persamaan sistemnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk ∇f = λ ∇g + μ ∇h</li>
    <li>Lima persamaan dengan lima bilangan tak diketahui pada tiga peubah</li>
    <li>Contoh f(x, y, z) = x y z dengan x + y = 2 dan z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua kendala, persamaan gradiennya memuat dua pengali, yaitu ∇f = λ ∇g + μ ∇h. Sistemnya berisi persamaan komponen ditambah kedua persamaan kendala, sehingga banyaknya persamaan sama dengan banyaknya bilangan tak diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun ketiga gradiennya, lalu tuliskan persamaan komponen dan kedua kendalanya, kemudian selesaikan sistemnya, misalnya x y z dengan x + y = 2 dan z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x y z dengan kendala x + y = 2 dan z = 1 memberi persamaan y = λ, x = λ, dan x y = μ, sehingga kandidatnya (1, 1, 1). Latihan: susun sistem untuk f = x + y z dengan x + y = 2 dan z = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga kendala sekaligus secara rinci; polanya hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai satu kendala Bab 8 dan gradien ruang Buku 17 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 dua kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu pengali untuk dua kendala, sehingga sistemnya kehilangan satu persamaan.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan sistem dua kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dua kendala, lalu memeriksa kedua kendalanya terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi dua pengali</li>
    <li>Pemeriksaan pada kedua persamaan kendala</li>
    <li>Contoh f(x, y, z) = x² + y² + z² dengan dua kendala</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dua kendala diselesaikan dengan mengeliminasi kedua pengalinya lebih dahulu. Hasilnya diperiksa pada kedua persamaan kendala sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama eliminasi pengali pertama, lalu pengali kedua, kemudian selesaikan sisa peubahnya, misalnya x² + y² + z² dengan x + y = 1 dan y + z = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1 memiliki kandidat (1/3, 2/3, 1/3) dengan nilai 2/3. Latihan: periksa kandidat itu pada kedua kendalanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang memiliki banyak kandidat; seluruh contoh memiliki satu kandidat simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan eliminasi Buku 01 Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala ganda.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya satu kendala, sehingga kandidat yang melanggar kendala lain tetap dilaporkan.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan independensi gradien kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa independensi gradien kendala, lalu menjelaskan akibatnya bila syarat itu gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan dua vektor gradien kendala</li>
    <li>Kegagalan syarat pada kendala yang sejajar</li>
    <li>Contoh x + y = 1 dan 2x + 2y = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode dua kendala mensyaratkan gradien kedua kendala tidak sejajar. Bila gradiennya sejajar, kendalanya saling bergantung dan sistemnya tidak memberi informasi baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua gradien kendalanya, lalu periksa apakah sejajar, kemudian simpulkan, misalnya x + y = 1 dan 2x + 2y = 2 memiliki gradien sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan 2x + 2y = 2 memiliki gradien sejajar sehingga syarat independensinya gagal. Latihan: periksa independensi kendala x + y = 1 dan x − y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas independensi untuk tiga kendala; pemeriksaan dibatasi pada dua kendala.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan vektor sejajar Buku 17 Bab 1. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 Lagrange dua kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan metode dua kendala pada kendala yang sebenarnya sama, sehingga sistemnya tidak dapat diselesaikan.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan dua pengali pada satu masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan dua pengali sekaligus, lalu membandingkan kepekaan nilai optimum pada kedua kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tafsir tiap pengali terhadap kendalanya</li>
    <li>Perbandingan kepekaan dua kendala</li>
    <li>Contoh dua pengali 3 dan 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap pengali menyatakan kepekaan nilai optimum terhadap kendala yang bersangkutan. Perbandingan keduanya menunjukkan kendala mana yang lebih membatasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca nilai tiap pengali, lalu bandingkan besarnya, kemudian simpulkan kendala yang lebih membatasi, misalnya pengali 5 lebih membatasi daripada 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila pengali kendala pertama 3 dan kendala kedua 5, maka kendala kedua lebih membatasi nilai optimum. Latihan: tafsirkan pengali 2 dan 8 pada sebuah masalah dua kendala.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir ekonomi dua kendala secara rinci; tafsir dibatasi pada kepekaan nilai optimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir pengali Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 dua kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kedua pengali sebagai satu angka, sehingga tafsirnya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kendala yang tidak berpotongan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bahwa dua kendala tidak berpotongan, lalu menjelaskan akibatnya bagi metode Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kendala tanpa titik bersama</li>
    <li>Ketiadaan kandidat yang sah</li>
    <li>Contoh x + y = 1 dan x + y = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kendala yang tidak berpotongan tidak memiliki titik bersama, sehingga metode Lagrange tidak menghasilkan kandidat. Keadaan itu dikenali dari persamaan kendalanya sebelum sistem diselesaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan kedua kendalanya, lalu periksa apakah ada titik bersama, kemudian simpulkan, misalnya x + y = 1 dan x + y = 3 sejajar tanpa titik bersama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan x + y = 3 tidak berpotongan, sehingga masalahnya tidak memiliki kandidat. Latihan: periksa kendala x + y = 2 dan 2x + 2y = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang bersentuhan di satu titik; bentuk itu tetap diperiksa sebagai kandidat tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian dua kendala. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala ganda.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan sistem yang tidak memiliki penyelesaian lalu melaporkan kandidat palsu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Interpretasi Geometris Pengali Lagrange</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan bidang singgung berkendala dan tanpa bentuk orde dua berkendala; keduanya di luar cakupan bab ini.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan gradien f dan g sejajar di solusi sebagai makna balik pengali Lagrange.</p>

  <details>
  <summary><h3>A. Gradien sejajar sebagai syarat singgungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan syarat gradien sejajar sebagai singgungan kurva tingkat dengan kendala, lalu memeriksanya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tingkat yang bersinggungan dengan kendala</li>
    <li>Gradien sejajar di titik singgung</li>
    <li>Contoh f(x, y) = x² + y² dengan x + y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik kandidat, kurva tingkat fungsi sasaran bersinggungan dengan kurva kendala. Pada singgungan itu, gradien keduanya sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar kurva tingkat dan kendalanya, lalu periksa titik singgungnya, kemudian periksa kesejajaran gradiennya, misalnya lingkaran dan garis bersinggungan di (2, 2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala x + y = 4 memiliki kurva tingkat x² + y² = 8 yang bersinggungan dengan garis di (2, 2). Latihan: periksa singgungan untuk f = x y dengan x + y = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singgungan pada kendala lengkung yang rumit; kendala dibatasi pada garis dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva tingkat Bab 2 dan pengali Lagrange Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 tafsir geometris.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan singgungan dari satu gambar tanpa memeriksa kesejajaran gradiennya.</p>

  </details>

  <details>
  <summary><h3>B. Membaca pengali dari perbandingan gradien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca nilai pengali dari perbandingan gradien, lalu memeriksa hasilnya dengan perhitungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali sebagai perbandingan komponen gradien</li>
    <li>Pemeriksaan pada kedua komponen</li>
    <li>Contoh f(x, y) = x² + y² dengan x + y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pengali sama dengan perbandingan komponen gradien fungsi sasaran terhadap komponen gradien kendala, dan perbandingan itu harus sama pada semua komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua gradiennya di titik kandidat, lalu bagi komponennya, kemudian periksa kesamaannya, misalnya (4, 4) dibagi (1, 1) memberi 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di titik (2, 2), ∇f = (4, 4) dan ∇g = (1, 1) sehingga λ = 4 pada kedua komponen. Latihan: baca λ dari ∇f = (5, 5) dan ∇g = (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembagian komponen yang bernilai nol; kasus itu diperiksa dengan komponen lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pengali Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 gradien sejajar.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi komponen yang tertukar, sehingga nilai pengalinya tidak konsisten.</p>

  </details>

  <details>
  <summary><h3>C. Interpretasi pada kendala lingkaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan kandidat Lagrange pada kendala lingkaran, lalu menjelaskan letaknya secara geometris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala sebagai lingkaran berjari-jari tetap</li>
    <li>Kandidat di titik terjauh dan terdekat dari pusat</li>
    <li>Contoh f(x, y) = x + y dengan x² + y² = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kendala lingkaran, kandidat Lagrange terletak di titik terjauh atau terdekat dari pusat menurut arah fungsi sasaran. Kedua titik itu berseberangan pada diameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan arah fungsi sasarannya, lalu cari titik pada lingkaran searah arah itu, kemudian tentukan titik berlawanannya, misalnya x + y memberi (1, 1) dan (−1, −1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y dengan kendala x² + y² = 2 memiliki kandidat di (1, 1) dan (−1, −1) dengan nilai 2 dan −2. Latihan: tentukan kedua kandidat f(x, y) = x − y pada kendala yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala elips; bentuk itu tetap diselesaikan dengan metode yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta kendala Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 singgungan kurva tingkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan satu kandidat saja, sehingga nilai terkecilnya terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kandidat dengan gambar kurva tingkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kandidat dengan gambar kurva tingkat, lalu menyimpulkan kandidat mana yang optimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tingkat yang memotong kendala</li>
    <li>Kurva tingkat yang bersinggungan sebagai kandidat</li>
    <li>Contoh f(x, y) = x² + y² dengan x + y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat yang memotong kendala masih dapat dinaikkan atau diturunkan nilainya, sedangkan yang bersinggungan sudah tidak. Karena itu singgungan menandai kandidat optimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama gambar beberapa kurva tingkat, lalu cari yang bersinggungan, kemudian simpulkan kandidatnya, misalnya lingkaran jari-jari 2√2 bersinggungan dengan garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² dengan x + y = 4, kurva tingkat jari-jari kecil memotong garis, sedangkan jari-jari 2√2 bersinggungan di (2, 2). Latihan: periksa singgungan untuk f = x y dengan x + y = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; pembacaan dibantu perhitungan singgungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan kurva tingkat Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 tafsir geometris.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kurva tingkat yang memotong kendala sebagai kandidat optimum, padahal nilainya masih dapat berubah.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: singgungan di ujung kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali singgungan di ujung kendala, lalu menjelaskan mengapa kandidatnya tidak selalu tertangkap metode Lagrange.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala dengan ujung berupa titik</li>
    <li>Kandidat di ujung yang tidak memenuhi gradien sejajar</li>
    <li>Contoh kendala berupa ruas garis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala yang memiliki ujung dapat mencapai optimum di ujung itu tanpa gradien sejajar. Karena itu pemeriksaan ujung kendala tetap diperlukan pada setiap masalah terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah kendalanya memiliki ujung, lalu hitung nilai di ujung itu, kemudian bandingkan dengan kandidat Lagrange, misalnya ruas garis memiliki dua ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala berupa ruas garis x + y = 4 dengan 0 ≤ x ≤ 4 dapat mencapai optimum di titik (0, 4) yang tidak tertangkap syarat gradien sejajar. Latihan: sebutkan ujung kendala ruas 0 ≤ y ≤ 3 pada x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala dengan ujung yang saling bergantung; pemeriksaan ujung dilakukan satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir geometris. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 gradien sejajar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan metode Lagrange saja pada kendala berujung, sehingga nilai di ujung terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kegagalan Syarat dan Kasus Khusus Pengali Lagrange</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan teori kendala singular tingkat lanjut; kasus khusus dibatasi pada kendala sejajar, kendala berujung, dan gradien kendala yang nol.</p>

<p><strong>Catatan:</strong> Bab ini menganalisis situasi ketika syarat kecukupan gagal atau kendala tidak memotong secara bersih. Keputusan akhir memeriksa nilai pada kandidat, uji orde dua, serta nilai pada batas.</p>

  <details>
  <summary><h3>A. Kendala sejajar yang membuat sistem gagal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kendala sejajar, lalu menjelaskan mengapa sistemnya tidak memberi kandidat yang sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kendala dengan gradien sejajar</li>
    <li>Tidak ada titik yang memenuhi keduanya</li>
    <li>Contoh x + y = 1 dan 2x + 2y = 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala sejajar dengan konstanta berbeda tidak berpotongan, sehingga tidak ada kandidat yang sah. Metode Lagrange tidak dapat dipakai sebelum keadaan itu dikenali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama bandingkan gradien kedua kendalanya, lalu bandingkan konstantanya, kemudian simpulkan, misalnya x + y = 1 dan 2x + 2y = 6 sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan 2x + 2y = 6 memiliki gradien sejajar dan konstanta tidak sebanding sehingga tidak berpotongan. Latihan: periksa kendala x − y = 1 dan 3x − 3y = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala sejajar yang berimpit; bentuk itu hanya berisi satu kendala saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai dua kendala Bab 9 dan bidang sejajar Bab 13 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 kasus khusus Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penyelesaian pada kendala sejajar, sehingga muncul jawaban palsu.</p>

  </details>

  <details>
  <summary><h3>B. Kendala berujung dan optimum di ujung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kendala berujung, lalu memastikan optimum di ujungnya tidak terlewat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung kendala sebagai kandidat tambahan</li>
    <li>Pemeriksaan nilai di setiap ujung</li>
    <li>Contoh ruas garis x + y = 4 dengan 0 ≤ x ≤ 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala berbentuk ruas garis memiliki ujung yang dapat menjadi tempat optimum. Ujung itu diperiksa terpisah karena tidak selalu memenuhi syarat gradien sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tandai ujung kendalanya, lalu hitung nilai fungsi di setiap ujung, kemudian bandingkan dengan kandidat Lagrange, misalnya (0, 4) dan (4, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x pada kendala x + y = 4 dengan 0 ≤ x ≤ 4 mencapai nilai terbesar di ujung (4, 0). Latihan: periksa ujung kendala 0 ≤ y ≤ 3 pada x = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala dengan ujung lengkung; seluruh contoh memakai ruas garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir geometris Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kegagalan syarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ujung kendala karena menganggap semua kandidat berasal dari gradien sejajar.</p>

  </details>

  <details>
  <summary><h3>C. Gradien kendala nol di titik kandidat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gradien kendala yang nol di titik kandidat, lalu memilih pemeriksaan pengganti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ∇g tidak nol yang gagal</li>
    <li>Pemeriksaan langsung pada titik itu</li>
    <li>Contoh kendala x² + y² = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan ∇f = λ ∇g tidak bermakna bila ∇g nol di titik yang diperiksa. Pemeriksaan dilakukan langsung pada titiknya, bukan melalui pengali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung ∇g di titik itu, lalu periksa apakah nol, kemudian periksa titiknya langsung, misalnya kendala x² + y² = 0 hanya berisi titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x² + y² = 0 memiliki gradien nol di titik asal, sehingga nilai fungsinya diperiksa langsung di titik itu. Latihan: periksa kendala (x − 1)² + y² = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala singular yang membentuk kurva; pembahasan dibatasi pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kasus gradien nol Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 kasus tepi Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan pengali pada kendala dengan gradien nol, sehingga sistemnya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>D. Keputusan akhir: nilai, orde dua, dan batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil keputusan akhir optimasi terbatas dengan tiga pemeriksaan, lalu menuliskan kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan nilai pada kandidat</li>
    <li>Uji orde dua untuk kandidat dalam</li>
    <li>Pemeriksaan nilai pada batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan akhir memerlukan tiga pemeriksaan: perbandingan nilai pada semua kandidat, uji orde dua untuk kandidat di dalam, dan pemeriksaan nilai pada batas daerah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan seluruh kandidat, lalu bandingkan nilainya, kemudian periksa batasnya, misalnya nilai terbesar muncul pada kandidat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada masalah dengan satu kandidat dalam dan dua ujung batas, keputusan diambil setelah ketiga nilai dibandingkan. Latihan: susun urutan tiga pemeriksaan untuk masalah terbatas sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk orde dua berkendala secara penuh; uji orde dua dipakai pada arah bebas saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan uji turunan kedua Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 kasus khusus Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan dari satu kandidat saja, sehingga optimum globalnya belum tentu benar.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kandidat yang berimpit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kandidat yang berimpit, lalu menjelaskan akibatnya bagi perbandingan nilai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua kandidat pada titik yang sama</li>
    <li>Perbandingan nilai yang menjadi sia-sia</li>
    <li>Contoh kendala lingkaran dengan kandidat simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian kandidat dapat berimpit karena simetri kendala, sehingga perbandingan nilainya tidak menambah informasi. Kandidat berimpit cukup dihitung satu kali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kumpulkan kandidatnya, lalu periksa apakah ada yang berimpit, kemudian hitung nilai tiap titik unik, misalnya kandidat simetris dapat berimpit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kandidat (1, 1) dan (1, 1) dari dua persamaan berbeda cukup dihitung sekali dengan nilai yang sama. Latihan: periksa kandidat pada kendala lingkaran simetris.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri kendala secara formal; pemeriksaan dilakukan dengan membandingkan koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus khusus. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kegagalan syarat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kandidat berimpit dua kali lalu menyimpulkan ada dua nilai berbeda.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Aplikasi Pengali Lagrange dalam Ekonomi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan permintaan pasar dan kesetimbangan; seluruh kasus dibatasi pada satu kendala anggaran linear.</p>

<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah biaya minimum dan utilitas maksimum dengan satu kendala anggaran.</p>

  <details>
  <summary><h3>A. Kendala anggaran dan fungsi sasaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kendala anggaran beserta fungsi sasarannya, lalu menyebutkan besaran yang dioptimalkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala anggaran berbentuk linear</li>
    <li>Fungsi sasaran berupa biaya atau manfaat</li>
    <li>Contoh anggaran 4x + 6y = 120</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala anggaran menyatakan batas pengeluaran sebagai persamaan linear dua peubah. Fungsi sasaran menyatakan besaran yang hendak diminimumkan atau dimaksimumkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kendala anggarannya, lalu tentukan fungsi sasarannya, kemudian tuliskan masalahnya, misalnya 4x + 6y = 120 dengan manfaat x y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran 4x + 6y = 120 dengan manfaat U(x, y) = x y menjadi masalah optimasi terbatas. Latihan: susun kendala anggaran 5x + 10y = 100 dengan manfaat x²y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas anggaran berbentuk pertidaksamaan; bentuk itu diselesaikan dengan memeriksa batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 8 dan model ekonomi Buku 16 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 aplikasi ekonomi Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan harga sebagai peubah, padahal harga pada kendala anggaran sudah tetap.</p>

  </details>

  <details>
  <summary><h3>B. Manfaat maksimum dengan anggaran linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kombinasi masukan yang memaksimumkan manfaat, lalu memeriksanya pada kendala anggaran.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem Lagrange dengan kendala linear</li>
    <li>Kandidat dengan perbandingan manfaat dan harga</li>
    <li>Contoh U(x, y) = x y dengan 4x + 6y = 120</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat maksimum dicari dengan menyamakan gradien manfaat dan gradien anggaran. Kandidatnya memenuhi perbandingan manfaat marginal terhadap harga masing-masing masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun sistem Lagrange, lalu selesaikan dengan kendala anggarannya, kemudian periksa hasilnya, misalnya x y dengan 4x + 6y = 120 memberi (15, 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U(x, y) = x y dengan anggaran 4x + 6y = 120 memiliki kandidat (15, 10) dengan manfaat 150. Latihan: cari kandidat U(x, y) = x y dengan 5x + 5y = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas maksimum tiap masukan; kendala dibatasi pada anggaran linear saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sistem Lagrange Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala anggaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perbandingan manfaat tanpa memperhatikan harga, sehingga kandidatnya tidak memenuhi anggaran.</p>

  </details>

  <details>
  <summary><h3>C. Biaya minimum dengan target keluaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kombinasi masukan berbiaya minimum untuk target keluaran tertentu, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi biaya sebagai sasaran</li>
    <li>Target keluaran sebagai kendala</li>
    <li>Contoh C(x, y) = 4x + 6y dengan x y = 150</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya minimum untuk target keluaran tertentu dicari dengan meminimumkan fungsi biaya pada kendala keluaran. Kandidatnya memenuhi perbandingan harga terhadap keluaran marginal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun fungsi biayanya, lalu susun kendala keluarannya, kemudian selesaikan sistem Lagrangenya, misalnya 4x + 6y dengan x y = 150 memberi (15, 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(x, y) = 4x + 6y dengan kendala x y = 150 memiliki kandidat (15, 10) dengan biaya 120. Latihan: cari kandidat C(x, y) = 2x + 8y dengan x y = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas target keluaran yang berubah; target dianggap tetap sepanjang perhitungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kendala Bab 8. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 aplikasi ekonomi.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminimumkan biaya tanpa memenuhi kendala keluaran, sehingga hasilnya tidak sah.</p>

  </details>

  <details>
  <summary><h3>D. Tafsir pengali sebagai nilai bayangan anggaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pengali sebagai nilai bayangan anggaran, lalu menjelaskan artinya bagi keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengali sebagai tambahan manfaat per tambahan anggaran</li>
    <li>Tafsir tanda dan besar pengali</li>
    <li>Contoh λ = 2,5 pada anggaran tertentu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada masalah anggaran, pengali menyatakan tambahan manfaat yang diperoleh dari satu satuan tambahan anggaran. Nilainya karena itu disebut nilai bayangan anggaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan nilai pengalinya, lalu tafsirkan besarannya, kemudian hubungkan dengan keputusan, misalnya λ = 2,5 berarti tambahan satu satuan anggaran menaikkan manfaat 2,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U(x, y) = x y dengan anggaran 4x + 6y = 120, pengali bernilai 2,5 sehingga tambahan satu satuan anggaran menaikkan manfaat sekitar 2,5. Latihan: tafsirkan pengali 1,5 pada masalah anggaran lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir nilai bayangan dalam pasar nyata; tafsir dibatasi pada perubahan manfaat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir pengali Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 aplikasi ekonomi Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pengali sebagai total manfaat, padahal pengali adalah tambahan manfaat per satuan anggaran.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: anggaran tidak cukup untuk target</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bahwa anggaran tidak cukup untuk mencapai target, lalu menyatakan kesimpulan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target yang tidak dapat dicapai</li>
    <li>Ketiadaan kandidat yang sah</li>
    <li>Contoh anggaran 100 dengan target x y = 900</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian target tidak dapat dicapai dengan anggaran yang tersedia, sehingga masalahnya tidak memiliki jawaban sah. Keadaan itu dikenali dari perbandingan target dengan kemampuan anggaran.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kemampuan maksimum anggaran, lalu bandingkan dengan target, kemudian simpulkan, misalnya anggaran 100 tidak mencapai keluaran 900.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran 2x + 2y = 100 dengan target x y = 900 tidak tercapai, karena keluaran maksimumnya hanya 625. Latihan: periksa target x y = 400 pada anggaran 2x + 2y = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas anggaran berlebih; seluruh kasus dibatasi pada anggaran yang terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi ekonomi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala anggaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kandidat dari sistem yang tidak berpenyelesaian, padahal targetnya tidak tercapai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Aplikasi Pengali Lagrange dalam Geometri dan Fisika</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan momen inersia dan tegangan bahan; aplikasi fisika dibatasi pada jarak dan volume.</p>

<p><strong>Catatan:</strong> Bab ini menerapkan metode pada jarak terdekat, volume terbesar, dan sistem fisika berbatasan.</p>

  <details>
  <summary><h3>A. Jarak terdekat dari titik ke kurva</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jarak terdekat dari sebuah titik ke kurva, lalu menyatakan hasilnya sebagai jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat jarak sebagai fungsi sasaran</li>
    <li>Kurva sebagai kendala</li>
    <li>Contoh titik (0, 0) ke garis x + y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak terdekat dicari dengan meminimumkan kuadrat jarak ke titik itu pada kendala kurvanya. Kuadrat dipakai agar turunannya lebih sederhana tanpa mengubah titik optimumnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kuadrat jaraknya, lalu susun kendalanya, kemudian selesaikan sistem Lagrangenya, misalnya titik (0, 0) ke garis x + y = 4 memberi jarak 2√2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak titik (0, 0) ke garis x + y = 4 adalah 2√2 ≈ 2,83, dicapai di titik (2, 2). Latihan: tentukan jarak titik (1, 1) ke garis yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jarak ke kurva yang memiliki beberapa cabang; seluruh contoh memakai garis dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 8 dan jarak titik ke bidang Bab 14 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 aplikasi geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminimumkan jarak tanpa dikuadratkan pada rumus akar, sehingga turunannya lebih rumit dan rawan keliru.</p>

  </details>

  <details>
  <summary><h3>B. Volume terbesar pada kendala luas permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan volume terbesar balok pada luas permukaan tetap, lalu memeriksa keseimbangan sisinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume sebagai fungsi sasaran tiga peubah</li>
    <li>Luas permukaan sebagai kendala</li>
    <li>Contoh balok dengan luas permukaan 24</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume terbesar balok dengan luas permukaan tetap dicapai ketika ketiga sisinya sama, yaitu bentuk kubus. Hasil itu diperoleh dari sistem Lagrange tiga peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun volume dan luas permukaannya, lalu selesaikan sistemnya, kemudian periksa kesamaannya, misalnya luas 24 memberi sisi 2 dan volume 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok dengan luas permukaan 24 memiliki volume terbesar 8 pada kubus bersisi 2. Latihan: tentukan volume terbesar balok dengan luas permukaan 54.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas balok terbuka tanpa tutup; bentuk itu hanya disinggung sebagai variasi kendala.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pengali dua kendala Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 aplikasi fisika Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu sisi bebas ditetapkan lebih dahulu, sehingga kesimpulan kubusnya hilang.</p>

  </details>

  <details>
  <summary><h3>C. Jarak terdekat ke permukaan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jarak terdekat dari sebuah titik ke permukaan bola, lalu memeriksanya dengan jari-jari.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuadrat jarak sebagai sasaran</li>
    <li>Persamaan bola sebagai kendala</li>
    <li>Contoh titik (0, 0, 4) ke bola berjari-jari 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak terdekat dari titik di luar bola ke permukaannya sama dengan jarak titik ke pusat dikurangi jari-jari. Hasil itu dapat diperoleh dengan metode Lagrange dan sekaligus sebagai pemeriksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jarak ke pusat, lalu kurangkan jari-jarinya, kemudian periksa dengan sistem Lagrangenya, misalnya titik berjarak 4 dengan jari-jari 2 memberi jarak 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak titik (0, 0, 4) ke bola x² + y² + z² = 4 adalah 2, dicapai di titik (0, 0, 2). Latihan: tentukan jarak titik (0, 0, 5) ke bola yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jarak titik di dalam bola; jarak itu bernilai jari-jari dikurangi jarak ke pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bola Bab 2 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 aplikasi geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jari-jari bola, sehingga jaraknya dianggap sama dengan jarak ke pusat.</p>

  </details>

  <details>
  <summary><h3>D. Keseimbangan sistem berbatasan sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik keseimbangan sederhana pada sistem berbatasan, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi sebagai fungsi sasaran</li>
    <li>Batas geometri sebagai kendala</li>
    <li>Contoh dua pegas dengan panjang total tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem berbatasan sederhana dioptimalkan dengan meminimumkan energi pada kendala geometrinya. Titik keseimbangannya memberi pembagian yang seimbang antara kedua bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun energi totalnya, lalu susun kendala panjangnya, kemudian selesaikan sistemnya, misalnya dua pegas serupa membagi panjang sama besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pegas serupa dengan panjang total 10 mencapai energi minimum saat masing-masing 5 satuan. Latihan: tentukan pembagian panjang total 12 untuk dua pegas serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pegas dengan tetapan berbeda; bentuk itu hanya disinggung sebagai variasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan laju terbatas Buku 16 Bab 11. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 aplikasi geometri.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembagian selalu sama meskipun tetapan pegasnya berbeda.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kendala yang tidak membatasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kendala yang tidak membatasi, lalu menjelaskan akibatnya bagi nilai pengali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Optimum bebas yang sudah memenuhi kendala</li>
    <li>Pengali yang bernilai nol</li>
    <li>Contoh f(x, y) = x² + y² dengan x + y = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala tidak membatasi bila optimum bebasnya sudah memenuhi kendala itu. Dalam keadaan tersebut pengali bernilai nol dan hasilnya sama dengan optimum bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari optimum bebasnya, lalu periksa apakah memenuhi kendala, kemudian hitung pengalinya, misalnya x² + y² dengan x + y = 0 memberi pengali nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala x + y = 0 mencapai optimum di titik asal dengan nilai 0 dan pengali 0. Latihan: periksa pengali f(x, y) = x² + y² pada kendala x = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala pertidaksamaan secara penuh; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi geometri. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 aplikasi fisika Lagrange.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kendala tidak membatasi tanpa memeriksa apakah optimum bebasnya memenuhi kendala.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Optimasi Fungsi Tiga Peubah dan Sistem Kendala</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan optimasi berdimensi umum; fungsi tiga peubah dibahas dengan matriks Hessian 3×3 dan uji principal minor.</p>

<p><strong>Catatan:</strong> Bab ini memperluas seluruh alat ke fungsi ruang dan sistem kendala yang lebih besar.</p>

  <details>
  <summary><h3>A. Titik kritis fungsi tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik kritis fungsi tiga peubah, lalu memeriksa gradiennya nol pada ketiga komponen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien tiga komponen yang harus nol</li>
    <li>Sistem tiga persamaan linear</li>
    <li>Contoh f(x, y, z) = x² + y² + z² − 2x − 4y − 6z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis fungsi tiga peubah adalah titik yang gradiennya nol pada ketiga komponennya. Ketiga persamaan itu diselesaikan sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung ketiga turunan parsialnya, lalu nolkan ketiganya, kemudian selesaikan sistemnya, misalnya 2x − 2 = 0, 2y − 4 = 0, dan 2z − 6 = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² − 2x − 4y − 6z memiliki titik kritis (1, 2, 3) dengan nilai −14. Latihan: tentukan titik kritis f = x² + y² + z² − 4x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis yang membentuk kurva; seluruh contoh memiliki titik kritis tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan turunan parsial Buku 16 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan titik kritis dari dua komponen saja, sehingga komponen ketiganya terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Hessian 3×3 dan principal minor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun matriks Hessian 3×3, lalu menentukan jenis titik kritisnya dengan principal minor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan turunan kedua 3×3</li>
    <li>Tiga principal minor berurutan</li>
    <li>Contoh f(x, y, z) = x² + y² + z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jenis titik kritis fungsi tiga peubah ditentukan dari tanda principal minor matriks Hessiannya. Bila ketiganya positif, titiknya minimum; bila polanya berganti tanda, titiknya bukan ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun matriks Hessiannya, lalu hitung ketiga principal minornya, kemudian simpulkan jenisnya, misalnya Hessian 2I memberi minor 2, 4, dan 8.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² memiliki Hessian 2I dengan principal minor 2, 4, dan 8 sehingga titik asalnya minimum. Latihan: periksa f = x² + y² − z² dengan cara yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai eigen; pemeriksaan dibatasi pada principal minor berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Hessian Bab 4 dan determinan Buku 01 Bab 8. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa hanya minor pertama, sehingga arah negatif pada sumbu ketiga terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Kasus pelana pada fungsi tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali titik pelana pada fungsi tiga peubah, lalu menjelaskan mengapa titik itu bukan ekstrem.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda principal minor yang berganti</li>
    <li>Arah naik dan arah turun di sekitar titik</li>
    <li>Contoh f(x, y, z) = x² + y² − z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik pelana fungsi tiga peubah memiliki arah naik dan arah turun sekaligus, sehingga bukan ekstrem. Tanda principal minor yang berganti menunjukkan keadaan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa tanda principal minornya, lalu cari arah naik dan turunnya, kemudian simpulkan, misalnya x² + y² − z² turun searah sumbu z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² − z² memiliki titik kritis di asal yang merupakan pelana, karena nilainya naik searah x dan turun searah z. Latihan: periksa f = x² + y² − 4z².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelana dengan arah miring; contoh dibatasi pada arah sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta kasus tak pasti Bab 5. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 optimasi tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut titik pelana sebagai minimum karena dua komponennya positif.</p>

  </details>

  <details>
  <summary><h3>D. Sistem dua kendala pada fungsi tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan sistem dua kendala pada fungsi tiga peubah, lalu memeriksa hasilnya pada kedua kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua pengali untuk tiga peubah</li>
    <li>Lima persamaan yang diselesaikan bersama</li>
    <li>Contoh f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dua kendala pada fungsi tiga peubah diselesaikan dengan dua pengali. Banyaknya persamaan selalu sama dengan banyaknya bilangan tak diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis ∇f = λ ∇g + μ ∇h, lalu tambahkan kedua kendalanya, kemudian selesaikan sistemnya, misalnya x² + y² + z² dengan x + y = 1 dan y + z = 1 memberi (1/3, 2/3, 1/3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² dengan kendala x + y = 1 dan y + z = 1 memiliki kandidat (1/3, 2/3, 1/3) dengan nilai 2/3. Latihan: periksa kandidat itu pada kedua kendalanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga kendala; pola dua kendala dianggap cukup sebagai gambaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali dua kendala Bab 9 dan gradien ruang Buku 17 Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satu pengali saja, sehingga sistemnya kekurangan satu persamaan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan penyelesaian substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan penyelesaian Lagrange dengan substitusi, lalu memilih cara yang lebih ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi kendala linear ke fungsi sasaran</li>
    <li>Penyelesaian Lagrange sebagai pembanding</li>
    <li>Contoh f(x, y, z) = x² + y² + z² dengan dua kendala linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala linear pada fungsi tiga peubah dapat disubstitusikan sehingga masalahnya turun menjadi satu peubah. Penyelesaian Lagrange memberi hasil yang sama dengan langkah lebih panjang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan dua peubah dari kendalanya, lalu substitusikan ke fungsi sasarannya, kemudian bandingkan dengan hasil Lagrange, misalnya x = 1 − y dan z = 1 − y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1, substitusi memberi 3y² − 4y + 2 dengan minimum di y = 2/3. Latihan: periksa hasil substitusi itu dengan metode Lagrange.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala tak linear yang sulit disubstitusi; kasus itu tetap memakai Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai metode substitusi Bab 7 dan Subbab D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan hanya satu kendala, sehingga fungsi sasarannya masih memuat tiga peubah.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: kandidat pada perpotongan kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kandidat pada perpotongan kendala, lalu memastikan pengali keduanya bermakna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik potong dua permukaan kendala</li>
    <li>Pemeriksaan gradien kendala yang sejajar</li>
    <li>Contoh kendala x + y = 1 dan 2x + 2y = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kendala yang berpotongan pada satu titik memberi kandidat tunggal tanpa perlu menyelesaikan sistem panjang. Bila gradiennya sejajar, perpotongannya bukan titik melainkan kosong atau seluruh bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa gradien kedua kendalanya, lalu tentukan bentuk perpotongannya, kemudian nilai fungsinya, misalnya kendala sejajar tidak berpotongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan 2x + 2y = 2 berimpit, sehingga perpotongannya berupa garis dan kandidatnya harus dicari dengan satu kendala saja. Latihan: periksa kendala x + y = 1 dan x − y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga permukaan yang berpotongan di satu titik; bentuk itu disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian tiga peubah. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 optimasi tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan sistem dua pengali pada kendala sejajar, sehingga penyelesaiannya tidak ada.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Penelusuran Titik Kritis secara Numerik (Pendahuluan)</h2></summary>

<p><strong>Batas bab:</strong> Bab ini hanya pengantar; rincian algoritme, laju konvergensi, dan analisis galat dibahas di Buku 33 Bab 19. Kedua sisi harus disinkronkan sebelum naskah ditulis agar tidak ada tumpang tindih.</p>

<p><strong>Catatan:</strong> Bab ini memperkenalkan penelusuran gradien numerik sebagai pengantar, dengan metode rincinya di Buku 33. Batas: penelusuran hanya pengantar; rincian metode gradien beserta konvergensinya menjadi milik Buku 33 Bab 19, dan delegasi itu disinkronkan pada kedua sisi sebelum naskah.</p>

  <details>
  <summary><h3>A. Kapan penyelesaian eksak tidak tersedia</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali keadaan ketika sistem gradien nol tidak dapat diselesaikan secara eksak, lalu memilih pendekatan numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem tak linear yang bercampur fungsi transenden</li>
    <li>Tanda bahwa penyelesaian eksak tidak tersedia</li>
    <li>Contoh gradien yang memuat sinus dan suku kuadrat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem gradien nol yang memuat fungsi transenden dan suku kuadrat umumnya tidak dapat diselesaikan secara eksak. Pada keadaan itu kandidat dicari dengan pendekatan numerik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis sistem gradien nolnya, lalu periksa apakah bentuknya dapat diselesaikan eksak, kemudian pilih cara numerik bila tidak, misalnya 2x + sin y = 0 dan 2y + sin x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem 2x + sin y = 0 dan 2y + sin x = 0 tidak dapat diselesaikan eksak, sehingga kandidatnya dicari secara numerik. Latihan: periksa apakah sistem 2x + y = 0 dan x + 2y = 0 dapat diselesaikan eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti ketiadaan penyelesaian eksak; keadaan itu dikenali dari bentuk fungsinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan persamaan transenden Buku 05 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 penelusuran numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan penyelesaian eksak pada sistem transenden lalu membulatkan hasil antara.</p>

  </details>

  <details>
  <summary><h3>B. Gagasan iterasi dari tebakan awal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan satu langkah iterasi dari tebakan awal, lalu menilai perbaikannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tebakan awal yang wajar</li>
    <li>Satu langkah perbaikan dengan gradien</li>
    <li>Contoh f(x, y) = x² + y² + sin(x y) dari (0,4; 0,4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penelusuran numerik berawal dari tebakan awal yang wajar, lalu diperbaiki berulang memakai nilai gradien di titik itu. Setiap langkah diharapkan mendekati titik gradien nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih tebakan awal, lalu hitung gradiennya, kemudian perbaiki titiknya, misalnya dari (0,4; 0,4) menuju titik yang gradiennya lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² + sin(x y) dengan tebakan awal (0,4; 0,4), gradiennya (0,8 + 0,4 cos 0,16; 0,8 + 0,4 cos 0,16) ≈ (1,19; 1,19) sehingga titiknya perlu digeser ke arah berlawanan. Latihan: hitung gradien di (0,2; 0,2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tebakan awal yang sistematis; tebakan diambil dari gambaran kurva tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.7 pendahuluan metode numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai tebakan awal yang jauh dari kandidat, sehingga iterasinya tidak menuju titik yang dicari.</p>

  </details>

  <details>
  <summary><h3>C. Pemeriksaan hasil numerik dengan nilai fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil numerik dengan nilai fungsi, lalu memastikan hasilnya bukan galat pembulatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan nilai fungsi di sekitar hasil</li>
    <li>Pemeriksaan gradien yang mendekati nol</li>
    <li>Contoh hasil (0,45; 0,45) pada f = x² + y² + sin(x y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil numerik diperiksa dengan menghitung nilai fungsi di sekitar titik itu. Bila nilainya berubah naik pada semua arah, titik itu memang minimum, bukan galat pembulatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsinya, lalu hitung nilai di beberapa titik tetangga, kemudian bandingkan, misalnya nilai di (0,45; 0,45) lebih kecil daripada di (0,5; 0,5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² + sin(x y), titik (0,45; 0,45) memberi nilai ≈ 0,203 + 0,203 + 0,200 = 0,606. Latihan: bandingkan dengan nilai di (0,5; 0,5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang dijamin; pemeriksaan dibatasi pada perbandingan nilai di sekitar titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan nilai fungsi Bab 1. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 penelusuran kandidat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil iterasi tanpa memeriksa nilai fungsinya, sehingga galat pembulatan lolos.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun tabel penelusuran sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel penelusuran sederhana, lalu membaca arah pergerakan titiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom titik, gradien, dan nilai fungsi</li>
    <li>Pembacaan arah pergerakan dari tabel</li>
    <li>Contoh dua langkah penelusuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel penelusuran memuat titik, komponen gradien, dan nilai fungsi pada setiap langkah. Arah pergerakan titik terbaca dari perubahan tandanya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun kolom tabelnya, lalu isi hasil setiap langkah, kemudian baca arah pergerakannya, misalnya gradien yang mengecil menunjukkan langkah menuju kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tabel dua langkah pada f(x, y) = x² + y² + sin(x y) menunjukkan gradien menurun dari 1,19 di (0,4; 0,4) menjadi 0,75 di (0,25; 0,25). Latihan: susun tabel tiga langkah untuk fungsi yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah langkah minimum; tabel hanya dipakai sebagai gambaran proses.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta tabel Buku 01 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 penelusuran numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun tabel tanpa kolom nilai fungsi, sehingga arah perbaikannya tidak terbaca.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penelusuran yang berputar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penelusuran yang berputar, lalu menjelaskan perlunya pemeriksaan tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik yang bergerak bolak-balik</li>
    <li>Perlunya pemeriksaan nilai dan batas</li>
    <li>Contoh langkah yang melompati kandidat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian penelusuran bergerak bolak-balik tanpa mendekati kandidat, biasanya karena langkahnya terlalu besar. Keadaan itu dikenali dari nilai fungsi yang tidak menurun setelah beberapa langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama perhatikan nilai fungsi tiap langkah, lalu periksa apakah nilainya menurun, kemudian perbaiki langkahnya, misalnya langkah diperkecil bila titiknya berbalik arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penelusuran dengan langkah besar pada f(x, y) = x² + y² dapat berbalik dari (1; 1) ke (−1; −1) tanpa mendekati asal. Latihan: periksa nilai fungsi pada dua langkah itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat konvergensi; rinciannya diserahkan ke Buku 33 Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar numerik bab ini. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.7 pendahuluan metode numerik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil penelusuran yang berputar sebagai kandidat, padahal gradiennya belum mendekati nol.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum Optimasi Multivariabel</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kesalahan pembulatan dan galat numerik; bab ini dibatasi pada kesalahan penalaran dan aljabar.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kesalahan seperti mengabaikan batas domain dan lupa memeriksa kasus determinan nol.</p>

  <details>
  <summary><h3>A. Menyamakan titik kritis dengan titik optimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa titik kritis belum tentu optimum, lalu memeriksa jenisnya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kritis sebagai kandidat saja</li>
    <li>Pemeriksaan jenis dengan uji turunan kedua</li>
    <li>Contoh (0, 0) pada f(x, y) = x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis hanyalah kandidat, karena dapat berupa minimum, maksimum, atau pelana. Jenisnya harus diperiksa dengan uji turunan kedua atau perbandingan nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik kritisnya, lalu uji jenisnya, kemudian simpulkan, misalnya (0, 0) pada x² − y² adalah pelana bukan optimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memiliki titik kritis (0, 0) yang berupa pelana dengan determinan Hessian −4. Latihan: uji titik kritis f(x, y) = x² + y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang titik kritisnya membentuk kurva; seluruh contoh memiliki titik kritis terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan uji turunan kedua Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 kesalahan umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan setiap titik kritis sebagai minimum karena gradiennya nol.</p>

  </details>

  <details>
  <summary><h3>B. Menukar tanda determinan Hessian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung determinan Hessian dengan tanda yang benar, lalu memakai hasilnya untuk menentukan jenis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan turunan silang dalam determinan</li>
    <li>Tanda determinan sebagai penentu jenis</li>
    <li>Contoh f(x, y) = x² + y² + x y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Hessian dihitung sebagai fxx fyy − (fxy)², dengan turunan silang dikuadratkan. Kekeliruan tanda pada suku itu membalik kesimpulan jenis titik kritisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung ketiga turunan keduanya, lalu susun determinannya, kemudian tentukan tandanya, misalnya x² + y² + x y memberi 2·2 − 1 = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² + x y memiliki determinan Hessian 3 sehingga titik kritisnya minimum. Latihan: hitung determinan f(x, y) = x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas matriks Hessian dengan suku silang yang berbeda; determinan tetap dihitung dengan rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Hessian Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku silang, sehingga determinannya terlalu besar dan jenis titiknya salah.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan batas daerah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa batas daerah, lalu memastikan optimumnya tidak hanya dicari dari titik dalam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat dalam dan kandidat batas</li>
    <li>Perbandingan nilai pada keduanya</li>
    <li>Contoh f(x, y) = x + y pada cakram satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimum pada daerah tertutup dapat terletak di batasnya, sehingga pemeriksaan batas tidak boleh dilewati. Perbandingan nilai pada kandidat dalam dan batas menentukan hasil akhir.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari kandidat dalamnya, lalu periksa batasnya, kemudian bandingkan nilainya, misalnya x + y pada cakram satuan tidak memiliki kandidat dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada cakram satuan mencapai nilai terbesar √2 di batas, bukan di titik dalam. Latihan: periksa f(x, y) = x² + y² pada cakram yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang terdiri atas beberapa ruas; pemeriksaan batas dilakukan satu ruas demi satu ruas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai domain tertutup Bab 6 dan ekstrem global Bab 1. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 pemeriksaan kandidat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan optimum dari kandidat dalam saja, sehingga nilai di batasnya terlewat.</p>

  </details>

  <details>
  <summary><h3>D. Memakai pengali tanpa memeriksa gradien kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa gradien kendala sebelum memakai pengali, lalu menjelaskan akibat kelalaian itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat gradien kendala tidak nol</li>
    <li>Kandidat yang muncul dari kendala singular</li>
    <li>Contoh kendala x² = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode pengali mensyaratkan gradien kendala tidak nol di titik kandidat. Bila syarat itu dilanggar, titiknya diperiksa langsung dan hasilnya tidak boleh dilaporkan sebagai kandidat Lagrange.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung gradien kendalanya, lalu periksa apakah nol, kemudian periksa titiknya langsung, misalnya kendala x² = 0 hanya berisi titik dengan x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x² = 0 memiliki gradien nol di setiap titiknya, sehingga kandidat diperiksa langsung tanpa pengali. Latihan: periksa kendala (x − 2)² = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala singular berbentuk kurva; contoh dibatasi pada kendala yang menyusut menjadi titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kasus khusus Bab 11 dan pengali Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 kesalahan umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi persamaan pengali dengan nol pada kendala yang gradiennya nol, sehingga penyelesaiannya hilang.</p>

  </details>

  <details>
  <summary><h3>E. Lupa memeriksa kendala pada hasil substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kendala setelah substitusi, lalu membuang hasil yang tidak memenuhinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hasil substitusi yang melanggar kendala</li>
    <li>Pemeriksaan akhir pada persamaan kendala</li>
    <li>Contoh substitusi pada x + y = 4 dengan 0 ≤ x ≤ 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi dapat menghasilkan titik yang memenuhi fungsi sasaran tetapi melanggar kendala aslinya. Karena itu setiap hasil substitusi diperiksa kembali pada kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan kendalanya, lalu selesaikan fungsi satu peubahnya, kemudian periksa hasilnya pada kendala, misalnya x = 5 pada kendala 0 ≤ x ≤ 4 ditolak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: substitusi pada kendala x + y = 4 dengan 0 ≤ x ≤ 4 menolak hasil x = 5 karena di luar batas kendalanya. Latihan: periksa hasil x = −1 pada kendala yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala berlapis; pemeriksaan dibatasi pada satu kendala dan batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai substitusi Bab 7 dan batas Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 pemeriksaan hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil substitusi di luar batas kendala karena fungsinya sudah satu peubah.</p>

  </details>

  <details>
  <summary><h3>F. Menafsirkan pengali sebagai nilai fungsi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengali dari nilai fungsi, lalu menafsirkan keduanya dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai fungsi pada kandidat</li>
    <li>Pengali sebagai kepekaan kendala</li>
    <li>Contoh pengali 4 dengan nilai fungsi 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali menyatakan kepekaan nilai optimum terhadap kendalanya, bukan nilai fungsi pada kandidat. Kedua besaran itu memiliki satuan dan tafsir yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung nilai fungsinya, lalu hitung pengalinya, kemudian tafsirkan masing-masing, misalnya nilai 8 dan pengali 4 pada masalah yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² dengan kendala x + y = 4, nilai fungsinya 8 sedangkan pengalinya 4. Latihan: tafsirkan kedua angka itu pada masalah tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir satuan pengali pada masalah terapan; tafsir dibatasi pada kepekaan nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir pengali Bab 8 dan Bab 10. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 pemeriksaan kandidat.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan pengali sebagai nilai maksimum fungsi, sehingga hasil akhirnya keliru.</p>

  </details>

  <details>
  <summary><h3>G. Menyimpulkan minimum dari satu arah saja</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa beberapa arah sebelum menyimpulkan minimum, lalu menjelaskan kekeliruan satu arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan pada dua arah berbeda</li>
    <li>Contoh fungsi pelana yang tampak minimum</li>
    <li>Peran uji turunan kedua</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesimpulan minimum memerlukan pemeriksaan pada semua arah, bukan hanya satu arah yang dipilih. Fungsi pelana dapat tampak minimum bila hanya satu arah diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah sumbu x, lalu periksa arah sumbu y, kemudian bandingkan, misalnya x² − y² naik searah x dan turun searah y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² tampak minimum bila hanya diperiksa searah sumbu x, padahal titik asalnya pelana. Latihan: periksa f(x, y) = x² − 4y² dengan dua arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah miring selain arah sumbu; pemeriksaan dibatasi pada dua arah sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai F dan menutup rangkaian kesalahan umum. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 kesalahan umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan minimum dari satu arah pemeriksaan, sehingga pelana dilaporkan sebagai minimum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Peta Keputusan: Substitusi, Lagrange, atau Penelusuran Langsung</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan pemilihan algoritme numerik; penelusuran langsung dibatasi pada pemeriksaan gradien nol dan batas.</p>

<p><strong>Catatan:</strong> Bab ini menyusun urutan pemilihan metode berdasarkan bentuk kendala dan sifat fungsi.</p>

  <details>
  <summary><h3>A. Penelusuran langsung: kapan dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih penelusuran langsung, lalu menjelaskan alasan pemilihannya pada masalah tanpa kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah tanpa kendala</li>
    <li>Pemeriksaan titik kritis dan batas</li>
    <li>Contoh f(x, y) = x² + y² − 4x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penelusuran langsung dipakai bila masalah tidak memiliki kendala persamaan. Caranya mencari titik gradien nol, lalu memeriksa batas bila daerahnya terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah ada kendala persamaan, lalu cari titik kritisnya, kemudian periksa batasnya, misalnya x² + y² − 4x memberi titik kritis (2, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x tanpa kendala memiliki titik kritis (2, 0) sebagai minimum dengan nilai −4. Latihan: tentukan titik kritis f(x, y) = x² + y² + 6y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah tanpa kendala dengan banyak titik kritis; contoh dibatasi pada satu titik kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan ekstrem global Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 pemilihan metode.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai pengali Lagrange pada masalah tanpa kendala, sehingga tidak ada persamaan tambahan yang dapat dipakai.</p>

  </details>

  <details>
  <summary><h3>B. Substitusi: kapan dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih substitusi, lalu menjelaskan syarat kendala yang membuatnya ringkas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala linear atau sederhana</li>
    <li>Satu peubah dapat dinyatakan dari kendala</li>
    <li>Contoh kendala y = 4 − x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi dipakai bila kendala memungkinkan satu peubah dinyatakan dengan peubah lain tanpa akar atau pecahan rumit. Cara itu menurunkan masalah menjadi optimasi satu peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah kendalanya dapat diselesaikan untuk satu peubah, lalu substitusikan, kemudian optimalkan, misalnya y = 4 − x pada fungsi dua peubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala y = 4 − x dapat disubstitusikan sehingga f(x, y) = x y menjadi 4x − x² dengan maksimum di x = 2. Latihan: substitusikan kendala y = 10 − 2x pada f = x y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang menghasilkan dua cabang; kasus itu diselesaikan dengan Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai metode substitusi Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 pemilihan cara.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan substitusi pada kendala berakar, sehingga muncul dua cabang yang tidak diperiksa.</p>

  </details>

  <details>
  <summary><h3>C. Lagrange: kapan dipakai</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pengali Lagrange, lalu menjelaskan keadaan yang membuatnya lebih tepat daripada substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala yang sulit diselesaikan untuk satu peubah</li>
    <li>Dua kendala sekaligus</li>
    <li>Contoh kendala x² + y² = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali Lagrange dipakai bila kendala sulit dinyatakan sebagai satu peubah atau bila ada dua kendala sekaligus. Cara itu mempertahankan bentuk kendalanya tanpa substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa bentuk kendalanya, lalu pilih pengali bila substitusi merepotkan, kemudian susun sistemnya, misalnya x² + y² = 8 dengan fungsi x + y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x² + y² = 8 dengan f(x, y) = x + y diselesaikan dengan pengali dan memberi kandidat (2, 2). Latihan: pilih cara untuk kendala x² + y² = 25 dengan f = x y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada bentuk kendalanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 8 dan Bab 9. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 strategi optimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai substitusi pada kendala lingkaran, sehingga muncul akar dan dua cabang tanda.</p>

  </details>

  <details>
  <summary><h3>D. Peta keputusan dalam bentuk bagan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta keputusan, lalu menerapkannya pada tiga masalah berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan berurutan tentang kendala</li>
    <li>Pilihan metode pada setiap jawaban</li>
    <li>Contoh tiga masalah dengan cara berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan berisi pertanyaan berurutan: apakah ada kendala, berapa banyak, dan apakah kendalanya mudah disubstitusi. Jawaban pertanyaan itu menentukan metode yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tanyakan ada tidaknya kendala, lalu tanyakan banyaknya kendala, kemudian pilih metodenya, misalnya tanpa kendala memakai penelusuran langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah tanpa kendala memakai penelusuran langsung, satu kendala linear memakai substitusi, dan dua kendala memakai Lagrange. Latihan: susun peta untuk masalah dengan satu kendala lingkaran.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah dengan kendala pertidaksamaan; bentuk itu diperiksa dengan batas daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan peta keputusan Buku 01 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 pemilihan metode.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode sebelum memeriksa bentuk kendalanya, sehingga cara yang dipakai tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: masalah yang dapat diselesaikan dua cara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu masalah dengan dua cara, lalu membandingkan hasil dan panjang langkahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian substitusi dan Lagrange pada masalah yang sama</li>
    <li>Pemeriksaan kesamaan hasil</li>
    <li>Contoh f(x, y) = x² + y² dengan x + y = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian masalah dapat diselesaikan dengan substitusi maupun Lagrange, dan kedua cara memberi kandidat yang sama. Perbandingan itu dipakai sebagai pemeriksa hasil, bukan sebagai keharusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih satu cara, lalu selesaikan dengan cara lain, kemudian bandingkan hasilnya, misalnya x² + y² dengan x + y = 4 memberi (2, 2) pada kedua cara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala x + y = 4 memberi (2, 2) baik lewat substitusi maupun Lagrange. Latihan: bandingkan kedua cara untuk f = x y dengan x + y = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah yang hanya dapat diselesaikan satu cara; contoh dibatasi pada masalah sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta menutup peta keputusan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 pemilihan cara.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kesamaan hasil membuktikan kebenaran metode, padahal keduanya dapat salah pada kendala yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Terpadu Optimasi Dua Peubah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan masalah tiga peubah; seluruh latihan dibatasi pada dua peubah agar pemeriksaannya ringkas.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan optimasi bebas dan terkendala dalam satu kumpulan soal berjenjang.</p>

  <details>
  <summary><h3>A. Latihan ekstrem tanpa kendala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan ekstrem tanpa kendala, lalu memeriksa jenis titik kritisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik kritis dari gradien nol</li>
    <li>Uji turunan kedua untuk jenisnya</li>
    <li>Contoh f(x, y) = x² + y² − 6x + 4y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan tanpa kendala diselesaikan dengan mencari titik gradien nol, lalu menentukan jenisnya dengan uji turunan kedua. Kedua langkah itu wajib ditulis lengkap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik kritisnya, lalu hitung determinan Hessiannya, kemudian simpulkan jenisnya, misalnya x² + y² − 6x + 4y memberi titik (3, −2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 6x + 4y memiliki titik kritis (3, −2) yang merupakan minimum dengan nilai −13. Latihan: tentukan jenis titik kritis f(x, y) = x² + 4y² − 2x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan titik kritis berderet; latihan dibatasi pada titik kritis terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan uji Hessian Bab 4. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 latihan terjadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan titik kritis tanpa uji turunan kedua, sehingga jenisnya tidak dapat dipastikan.</p>

  </details>

  <details>
  <summary><h3>B. Latihan ekstrem pada daerah tertutup</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan pada daerah tertutup, lalu membandingkan nilai kandidat dalam dan batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kandidat dalam daerah</li>
    <li>Kandidat pada sisi batas</li>
    <li>Contoh f(x, y) = x y pada 0 ≤ x ≤ 2, 0 ≤ y ≤ 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan pada daerah tertutup memerlukan kandidat dalam dan kandidat batas. Nilai terbesar dan terkecil dipilih dengan membandingkan seluruh nilai kandidat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari kandidat dalamnya, lalu periksa setiap sisi batas, kemudian bandingkan nilainya, misalnya x y pada persegi 0 ≤ x, y ≤ 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x y pada 0 ≤ x ≤ 2 dan 0 ≤ y ≤ 2 memiliki nilai terbesar 4 di (2, 2) dan terkecil 0 di tepi. Latihan: kerjakan fungsi yang sama pada 0 ≤ x ≤ 3 dan 0 ≤ y ≤ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan batas lengkung; latihan dibatasi pada persegi dan segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai domain tertutup Bab 6 dan Subbab A. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa titik dalam saja, sehingga nilai di sudut batasnya terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Latihan optimasi dengan substitusi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan optimasi dengan substitusi, lalu memeriksa hasilnya pada kendala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala linear yang disubstitusikan</li>
    <li>Optimasi satu peubah setelah substitusi</li>
    <li>Contoh f(x, y) = x y dengan x + y = 12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan substitusi diawali dengan menyatakan satu peubah dari kendalanya. Setelah itu fungsinya menjadi satu peubah, dan hasilnya diperiksa kembali pada kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama nyatakan y dari kendalanya, lalu substitusikan, kemudian optimalkan, misalnya x y dengan x + y = 12 memberi x = 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x y dengan kendala x + y = 12 memiliki nilai terbesar 36 di (6, 6). Latihan: kerjakan f = 2x y dengan kendala x + y = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala berbentuk akar; latihan dibatasi pada kendala linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai metode substitusi Bab 7. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mensubstitusikan nilai kendala sebagai bilangan, sehingga fungsi sasarannya kehilangan satu peubah secara keliru.</p>

  </details>

  <details>
  <summary><h3>D. Latihan optimasi dengan pengali Lagrange</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan latihan dengan pengali Lagrange, lalu memeriksa gradien yang sejajar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem Lagrange dengan satu kendala</li>
    <li>Pemeriksaan kesejajaran gradien</li>
    <li>Contoh f(x, y) = x² + y² dengan x y = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan Lagrange diselesaikan dengan menyamakan gradien fungsi sasaran dan gradien kendala. Pemeriksaan akhirnya adalah kesejajaran gradien di titik kandidat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun sistem Lagrangenya, lalu selesaikan bersama kendalanya, kemudian periksa kesejajaran gradiennya, misalnya x² + y² dengan x y = 8 memberi (2√2, 2√2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala x y = 8 memiliki kandidat (2√2, 2√2) dengan nilai 16. Latihan: kerjakan f = x + y dengan kendala x y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kandidat dengan koordinat negatif secara rinci; pemeriksaan tanda diserahkan pada latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali satu kendala Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 latihan terjadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai pengali tanpa memeriksa kedua komponen gradiennya, sehingga kandidat yang salah lolos.</p>

  </details>

  <details>
  <summary><h3>E. Latihan campuran dan pemilihan metode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode untuk latihan campuran, lalu menuliskan alasan pilihannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengenalan bentuk kendala lebih dahulu</li>
    <li>Alasan pemilihan metode</li>
    <li>Contoh tiga masalah dengan cara berbeda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Latihan campuran menuntut pemilihan metode sebelum perhitungan dimulai. Alasannya ditulis singkat, misalnya kendala linear memilih substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kenali bentuk kendalanya, lalu pilih metodenya, kemudian selesaikan dan periksa, misalnya kendala linear memilih substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f = x y pada x + y = 10 diselesaikan dengan substitusi, sedangkan f = x² + y² pada x y = 9 memakai Lagrange. Latihan: pilih metode untuk f = x + 2y pada x² + y² = 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah yang lebih baik diselesaikan secara numerik; seluruh latihan dapat diselesaikan eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai peta keputusan Bab 17 dan Subbab B sampai D. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode tanpa menuliskan alasannya, sehingga kekeliruan pilihan tidak terlihat saat diperiksa.</p>

  </details>

  <details>
  <summary><h3>F. Latihan pemeriksaan hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil latihannya sendiri, lalu memperbaiki jawaban yang tidak lolos pemeriksaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan pada kendala aslinya</li>
    <li>Pemeriksaan jenis dengan determinan</li>
    <li>Contoh pemeriksaan pada tiga jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap hasil latihan diperiksa pada kendala aslinya, lalu jenisnya diperiksa dengan determinan Hessian. Jawaban yang tidak lolos salah satu pemeriksaan diperbaiki, bukan dipertahankan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama masukkan jawaban ke kendalanya, lalu periksa jenisnya, kemudian perbaiki bila perlu, misalnya jawaban (3, 3) memenuhi x + y = 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban (3, 3) untuk f = x y pada x + y = 6 memenuhi kendala dan memberi nilai 9. Latihan: periksa jawaban (1, 4) pada kendala yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat lunak; pemeriksaan dilakukan secara manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan terjadi. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban yang tidak memenuhi kendala karena perhitungan turunannya sudah benar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Tinjauan: Dari Gradien Nol sampai Kendala</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan materi baru; setiap subbab hanya merangkum gagasan yang sudah dibahas pada Bab 1 sampai Bab 18.</p>

<p><strong>Catatan:</strong> Bab ini merangkum alur optimasi multivariabel dari kondisi kritis sampai pengali Lagrange.</p>

  <details>
  <summary><h3>A. Rangkaian gagasan dari ekstrem lokal ke global</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan rangkaian gagasan dari ekstrem lokal ke ekstrem global, lalu menempatkannya pada contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstrem lokal sebagai pembanding di sekitar titik</li>
    <li>Ekstrem global sebagai pembanding di seluruh daerah</li>
    <li>Contoh f(x, y) = x² + y² pada cakram</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekstrem lokal membandingkan nilai fungsi di sekitar titik, sedangkan ekstrem global membandingkannya di seluruh daerah. Pada daerah tertutup, ekstrem global dapat muncul di batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan kandidat lokalnya, lalu periksa batasnya, kemudian bandingkan nilainya, misalnya x² + y² pada cakram satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² pada cakram x² + y² ≤ 1 memiliki minimum global 0 di pusat dan maksimum global 1 di batas. Latihan: tentukan kedua nilai itu untuk f = x² + y² pada cakram berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti keberadaan ekstrem; tinjauan dibatasi pada penggunaan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau ekstrem global Bab 1 dan domain tertutup Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ekstrem lokal selalu menjadi ekstrem global pada daerah tertutup.</p>

  </details>

  <details>
  <summary><h3>B. Peran gradien dan Hessian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran gradien dan Hessian, lalu memakainya berurutan pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gradien nol sebagai syarat kandidat</li>
    <li>Hessian sebagai penentu jenis</li>
    <li>Contoh f(x, y) = x² + 4y² − 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien nol hanya menghasilkan kandidat, sedangkan jenisnya ditentukan matriks Hessian. Kedua alat itu dipakai berurutan dan tidak dapat saling menggantikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik gradien nolnya, lalu hitung Hessiannya, kemudian simpulkan jenisnya, misalnya x² + 4y² − 2x memberi titik (1, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² − 2x memiliki titik kritis (1, 0) dengan determinan Hessian 16 sehingga minimum dengan nilai −1. Latihan: kerjakan f = x² + y² − 4y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Hessian untuk fungsi tiga peubah; tinjauan dibatasi pada dua peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau kondisi kritis Bab 3 dan matriks Hessian Bab 4. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 ringkasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jenis titik kritis dari tanda turunan parsial saja tanpa Hessian.</p>

  </details>

  <details>
  <summary><h3>C. Peran kendala dan pengali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran kendala dan pengali, lalu membedakan kandidat berkendala dari kandidat bebas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala yang mengurangi kebebasan gerak</li>
    <li>Pengali sebagai penyeimbang gradien</li>
    <li>Contoh f(x, y) = x + y dengan x² + y² = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala mengurangi arah gerak yang tersedia, sehingga syarat optimum berubah dari gradien nol menjadi gradien yang sejajar dengan gradien kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa ada tidaknya kendala, lalu susun sistem pengalinya, kemudian periksa kandidatnya, misalnya x + y pada lingkaran jari-jari √2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y dengan kendala x² + y² = 2 memiliki kandidat (1, 1) dan (−1, −1) dengan nilai 2 dan −2. Latihan: tentukan kandidat f = x − y pada kendala yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penurunan metode pengali; tinjauan dibatasi pada penempatan gagasannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau pengali satu kendala Bab 8 dan tafsir geometrisnya Bab 10. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 ringkasan strategi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai syarat gradien nol pada masalah berkendala, sehingga kandidat yang dilaporkan tidak memenuhi kendala.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan pemeriksa sebelum menutup jawaban</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan pertanyaan pemeriksa sebelum menutup jawaban, lalu memperbaiki jawaban yang gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan kendala dan jenis titik</li>
    <li>Pemeriksaan batas daerah</li>
    <li>Pemeriksaan tafsir hasil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum jawaban ditutup, tiga pertanyaan diperiksa: apakah kandidat memenuhi kendala, apakah jenisnya sudah diuji, dan apakah batas daerah sudah diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kendalanya, lalu periksa jenisnya, kemudian periksa batasnya, misalnya jawaban (2, 2) diperiksa pada x + y = 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban (2, 2) pada f = x² + y² dengan kendala x + y = 4 lolos ketiga pemeriksaan dengan nilai 8. Latihan: periksa jawaban (1, 3) pada kendala yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun daftar periksa baku untuk semua jenis masalah; pertanyaannya disesuaikan dengan bentuk kendalanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau kesalahan umum Bab 16 dan latihan terpadu Bab 18. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 dan §14.8 tinjauan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup jawaban setelah satu pemeriksaan, sehingga kekeliruan pada pemeriksaan lain tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>E. Peta ringkas seluruh buku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta ringkas seluruh buku, lalu menunjukkan hubungan antarbabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur dari ekstrem tanpa kendala ke ekstrem berkendala</li>
    <li>Tempat tiap alat dalam alur itu</li>
    <li>Contoh penempatan tiga masalah pada peta</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta ringkas buku ini bergerak dari ekstrem tanpa kendala, ke ekstrem pada daerah tertutup, lalu ke ekstrem berkendala, dan berakhir pada penerapan serta kesalahan umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama letakkan masalahnya pada alur itu, lalu pilih alat yang sesuai, kemudian periksa hasilnya, misalnya masalah berkendala dua persamaan berada di ujung alur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah tanpa kendala berada di awal alur, masalah daerah tertutup di tengah, dan masalah dua kendala di ujung. Latihan: letakkan masalah anggaran Bab 12 pada peta itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kaitan dengan buku lain selain penunjukan batasnya; peta dibatasi pada isi buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau Bab 17 dan menutup rangkaian tinjauan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 dan §6.4 ringkasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan masalah berkendala di awal alur, sehingga alat yang dipilih tidak sesuai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi Kasus: Optimasi Sistem dengan Kendala</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan model ekonometrika dan optimasi dinamis; studi kasus dibatasi pada sistem dua peubah dengan satu atau dua kendala linear.</p>

<p><strong>Catatan:</strong> Bab ini menuntun satu masalah nyata yang menuntut seluruh alur optimasi terkendala sampai simpulan. Spesifikasi kasus: optimasi kendala anggaran pada dua peubah beserta kandidat dan hasil pemeriksaan yang diserahkan.</p>

  <details>
  <summary><h3>A. Perumusan kasus anggaran dua komoditas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan kasus anggaran dua komoditas, lalu menuliskan sasaran dan kendalanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua komoditas dengan harga tetap</li>
    <li>Manfaat sebagai fungsi sasaran</li>
    <li>Contoh anggaran 3x + 5y = 60</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus anggaran dua komoditas dirumuskan dengan kendala pengeluaran linear dan fungsi manfaat dua peubah. Seluruh harga dianggap tetap sepanjang analisis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tetapkan harga dan anggarannya, lalu susun fungsi manfaatnya, kemudian tulis kendalanya, misalnya 3x + 5y = 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran 3x + 5y = 60 dengan manfaat U(x, y) = x y menjadi kasus optimasi terbatas. Latihan: rumuskan kasus anggaran 2x + 4y = 40 dengan manfaat x²y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan harga; seluruh kasus memakai harga tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aplikasi ekonomi Bab 12 dan kendala Bab 8. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan anggaran sebagai pertidaksamaan tanpa menyebut batasnya, sehingga kendalanya tidak jelas.</p>

  </details>

  <details>
  <summary><h3>B. Penyelesaian dan pemeriksaan kandidat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus anggaran, lalu memeriksa kandidatnya pada kendala dan syarat gradien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem Lagrange untuk kasus anggaran</li>
    <li>Pemeriksaan kandidat pada kendala</li>
    <li>Contoh U(x, y) = x y dengan 3x + 5y = 60</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat kasus anggaran dicari dengan menyamakan gradien manfaat dan gradien anggaran. Kandidat itu lalu diperiksa pada persamaan anggarannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun sistem Lagrangenya, lalu selesaikan bersama anggarannya, kemudian periksa kandidatnya, misalnya x y dengan 3x + 5y = 60 memberi (10, 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U(x, y) = x y dengan anggaran 3x + 5y = 60 memiliki kandidat (10, 6) dengan manfaat 60. Latihan: selesaikan U(x, y) = x y dengan anggaran 2x + 2y = 40.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kandidat di batas anggaran berupa titik sudut; bentuk itu hanya disinggung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penyelesaian Lagrange Bab 12. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 studi kasus kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyelesaikan sistem gradien tanpa memasukkan persamaan anggaran, sehingga kandidatnya tidak memenuhi kendala.</p>

  </details>

  <details>
  <summary><h3>C. Tafsir pengali pada kasus anggaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan pengali kasus anggaran, lalu menjelaskan artinya bagi keputusan pembelian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai bayangan satu satuan anggaran</li>
    <li>Perbandingan pengali dengan harga</li>
    <li>Contoh λ = 2 pada anggaran 3x + 5y = 60</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali pada kasus anggaran menyatakan tambahan manfaat dari satu satuan tambahan anggaran. Nilainya dipakai menilai apakah penambahan anggaran masih bermanfaat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung pengalinya, lalu tafsirkan besarannya, kemudian hubungkan dengan keputusan, misalnya λ = 2 berarti satu satuan anggaran menambah manfaat 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U(x, y) = x y dengan anggaran 3x + 5y = 60, pengalinya 2 sehingga tambahan satu satuan anggaran menaikkan manfaat sekitar 2. Latihan: tafsirkan pengali 1,5 pada kasus anggaran lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan selera konsumen; tafsir dibatasi pada kepekaan terhadap anggaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir pengali Bab 12 dan tinjauan Bab 19. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan pengali sebagai harga satuan komoditas, padahal pengali menyatakan kepekaan terhadap anggaran.</p>

  </details>

  <details>
  <summary><h3>D. Kasus dua kendala: anggaran dan kuota</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan kasus dengan anggaran dan kuota, lalu memeriksa kedua kendalanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala anggaran dan kendala kuota</li>
    <li>Dua pengali pada satu kasus</li>
    <li>Contoh 3x + 5y = 60 dengan x + y = 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus dua kendala memerlukan dua pengali, satu untuk anggaran dan satu untuk kuota. Kandidatnya harus memenuhi kedua persamaan kendala sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun sistem dua pengalinya, lalu selesaikan bersama kedua kendalanya, kemudian periksa keduanya, misalnya 3x + 5y = 60 dengan x + y = 16 memberi (10, 6).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala 3x + 5y = 60 dan x + y = 16 berpotongan di (10, 6), sehingga kandidatnya tunggal. Latihan: periksa kandidat kendala 2x + 4y = 40 dan x + y = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kuota yang berupa pertidaksamaan; bentuk itu diperiksa dengan membandingkan batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai dua kendala Bab 9 dan Subbab B. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu pengali untuk dua kendala, sehingga kandidatnya tidak memenuhi salah satu kendala.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: kuota yang tidak membatasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kuota yang tidak membatasi, lalu menjelaskan akibatnya bagi hasil optimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuota yang lebih longgar daripada kebutuhan</li>
    <li>Pengali kuota yang bernilai nol</li>
    <li>Contoh kuota x + y = 30 pada anggaran 3x + 5y = 60</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuota yang lebih longgar daripada kebutuhan optimum tidak mengubah hasil, sehingga pengalinya bernilai nol. Kasus itu diselesaikan seperti masalah satu kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama selesaikan kasus anggaran tanpa kuota, lalu periksa apakah hasilnya memenuhi kuota, kemudian simpulkan, misalnya (10, 6) memenuhi x + y = 30.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U(x, y) = x y dengan anggaran 3x + 5y = 60 dan kuota x + y = 30, kandidat (10, 6) sudah memenuhi kuota sehingga pengali kuotanya nol. Latihan: periksa kuota x + y = 12 pada kasus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kuota yang berubah sepanjang waktu; kuota dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menutup rangkaian studi kasus. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 studi kasus kendala.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan dua pengali pada kuota yang tidak membatasi, sehingga sistemnya tidak berpenyelesaian.</p>

  </details>

  <details>
  <summary><h3>F. Laporan hasil dan pemeriksaan akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan hasil studi kasus, lalu menjalankan pemeriksaan akhir atas laporannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan laporan: model, kandidat, nilai, tafsir</li>
    <li>Pemeriksaan kendala dan jenis titik</li>
    <li>Contoh laporan kasus anggaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan hasil memuat model, kandidat, nilai optimum, dan tafsirnya. Pemeriksaan akhir memastikan kandidat memenuhi kendala, jenisnya teruji, dan tafsirnya masuk akal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis modelnya, lalu cantumkan kandidat dan nilainya, kemudian tambahkan tafsir dan pemeriksaan, misalnya kasus anggaran dengan manfaat 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan kasus U(x, y) = x y dengan 3x + 5y = 60 memuat kandidat (10, 6), nilai 60, dan pengali 2. Latihan: susun laporan untuk kasus pada Subbab D.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunan laporan dibatasi pada empat bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tinjauan Bab 19 dan seluruh bab sebelumnya. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 studi kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai optimum tanpa tafsir, sehingga hasilnya tidak dapat dipakai mengambil keputusan.</p>

  </details>

</details>
