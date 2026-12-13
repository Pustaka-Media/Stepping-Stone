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
  <p>Titik (x₀, y₀) adalah minimum lokal jika f(x, y) ≥ f(x₀, y₀) dan maksimum lokal jika f(x, y) ≤ f(x₀, y₀) pada cakram terbuka berpusat di (x₀, y₀): (1) hitung f(x₀, y₀); (2) uji selisih f(x₀ + h, y₀ + k) − f(x₀, y₀) untuk h, k kecil pada beberapa arah; (3) jika tandanya berganti-ganti, titik itu bukan ekstrem lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki minimum lokal 0 di (0, 0) karena f(x, y) ≥ 0 di semua arah. Latihan: periksa apakah titik (1, 1) merupakan ekstrem lokal f(x, y) = x + y. Kunci: bukan ekstrem lokal, karena f(1, 1) = 2 sedangkan f(1,1; 1) = 2,1 &gt; 2 dan f(0,9; 1) = 1,9 &lt; 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ekstrem pada fungsi tiga peubah; bentuk itu disinggung pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai permukaan grafik Bab 5 Buku 15 dan gradien Bab 1 Buku 17. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Nilai M adalah maksimum global dan m minimum global pada daerah D jika m ≤ f(x, y) ≤ M untuk semua (x, y) ∈ D: (1) pastikan D tertutup dan terbatas (Teorema Nilai Ekstrem); (2) kumpulkan nilai di titik kritis interior dan di batas ∂D; (3) pilih nilai terbesar dan terkecilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 mencapai maksimum global √2 di (1/√2, 1/√2) dan minimum global −√2 di (−1/√2, −1/√2), keduanya di batas. Latihan: tentukan nilai terbesar dan terkecil f(x, y) = x² + y² pada cakram x² + y² ≤ 1. Kunci: maksimum global 1 di seluruh lingkaran batas x² + y² = 1 dan minimum global 0 di titik asal (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah tak terbatas; seluruh contoh memakai daerah tertutup dan terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan nilai ekstrem pada domain terbatas Bab 5 Buku 15. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Bandingkan sifat lokal dan global pada domain D: (1) cari ekstrem lokal pada interior D; (2) evaluasi f pada seluruh batas ∂D; (3) ekstrem lokal belum tentu global jika terdapat nilai batas yang lebih besar atau lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki minimum lokal 0 di (0, 0) yang sekaligus menjadi minimum global pada cakram x² + y² ≤ 4. Latihan: periksa kedudukan titik (2, 0) untuk f(x, y) = x² + y² pada cakram x² + y² ≤ 4. Kunci: f(2, 0) = 4 berada di batas lingkaran berjari-jari 2 dan menjadi maksimum global pada cakram tersebut (bukan ekstrem lokal interior).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan beberapa cekungan; seluruh contoh memiliki satu cekungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta perbandingan nilai pada beberapa arah. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Pembuktian ekstrem global pada domain tertutup dan terbatas D memerlukan pemeriksaan menyeluruh: (1) temukan seluruh titik kritis di interior D dengan ∇f = (0, 0) atau takterdiferensialkan; (2) parametrisasi atau reduksi fungsi sepanjang seluruh batas ∂D; (3) bandingkan semua nilai kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² pada cakram x² + y² ≤ 1 memiliki titik kritis (0, 0) dengan nilai 0 (pelana), sedangkan batas memberi maksimum global 1 di (±1, 0) dan minimum global −1 di (0, ±1). Latihan: tentukan nilai maksimum dan minimum global f(x, y) = x² − y² pada cakram x² + y² ≤ 4. Kunci: nilai di (0, 0) adalah 0; pada batas x² + y² = 4 diperoleh f = 2x² − 4 dengan maksimum global 4 di (±2, 0) dan minimum global −4 di (0, ±2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti formal dengan kekompakan daerah; sifat daerah tertutup terbatas hanya disebut sebagai jaminan keberadaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta titik kritis Bab 3. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
    <li>Contoh f(x, y) = x pada 0 &lt; x &lt; 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah terbuka, nilai terbesar atau terkecil dapat didekati tanpa pernah dicapai. Dalam keadaan itu fungsi tidak memiliki ekstrem global pada daerah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika daerah D tidak tertutup atau tidak terbatas, Teorema Nilai Ekstrem tidak menjamin keberadaan ekstrem global: (1) periksa apakah batas ∂D termasuk dalam D; (2) uji barisan titik di D yang mendekati batas atau takterhingga; (3) jika supremum atau infimum tidak dicapai di D, ekstrem global tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x pada jalur terbuka 0 &lt; x &lt; 1 mendekati 1 dan 0 tetapi tidak pernah mencapainya, sehingga tidak memiliki maksimum maupun minimum global. Latihan: periksa keberadaan nilai minimum global f(x, y) = x² + y² pada cakram berlubang 0 &lt; x² + y² &lt; 1. Kunci: tidak memiliki minimum global maupun maksimum global, karena infimum 0 di (0, 0) dan supremum 1 di lingkaran x² + y² = 1 keduanya berada di luar domain terbuka tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penggantian daerah terbuka dengan penutupnya; gagasan itu hanya disebut sebagai cara praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B sampai D dan menutup rangkaian konsep ekstrem. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Kurva tingkat ke-k didefinisikan oleh himpunan {(x, y) | f(x, y) = k}: (1) tetapkan beberapa nilai konstanta k; (2) sederhanakan persamaan f(x, y) = k ke bentuk kurva baku; (3) sketsakan pada bidang-xy beserta label ketinggian k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² menghasilkan kurva tingkat x²/k + y²/(k/4) = 1 berupa elips dengan setengah sumbu √k pada arah x dan √k/2 pada arah y (untuk k &gt; 0). Latihan: tentukan bentuk dan setengah sumbu kurva tingkat x² + 4y² = 16. Kunci: elips x²/16 + y²/4 = 1 dengan setengah sumbu mendatar a = 4 dan setengah sumbu tegak b = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tingkat untuk nilai k negatif bila tidak terdefinisi; bentuk itu ditandai sebagai himpunan kosong.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva level Bab 4 Buku 15 dan permukaan grafik Bab 5 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.1; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.1.</p>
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
  <p>Kerapatan kurva tingkat untuk selisih nilai k yang sama (Δk tetap) mencerminkan besar kemiringan ‖∇f‖ ≈ Δk / Δs: (1) pilih dua kurva tingkat berurutan k₁ dan k₂; (2) ukur jarak tegak lurus Δs antarkurva; (3) jarak yang makin rapat menandakan permukaan makin curam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y², kurva tingkat k = 1, 4, dan 9 berjari-jari 1, 2, dan 3, sedangkan untuk Δk tetap (k = 1, 2, 3) jari-jarinya 1; 1,41; dan 1,73 sehingga kurva makin rapat menjauhi titik asal. Latihan: hitung selisih jari-jari antara kurva tingkat x² + y² = 1 dan x² + y² = 4 serta antara x² + y² = 4 dan x² + y² = 9. Kunci: selisih jari-jari masing-masing 2 − 1 = 1 dan 3 − 2 = 1, sedangkan kenaikan ketinggian meningkat dari Δk = 3 menjadi Δk = 5 sehingga lereng di luar lebih curam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas skala gambar; kerapatan hanya dibandingkan pada gambar dengan skala seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kurva level Bab 4 Buku 15. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.1; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.1.</p>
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
  <p>Kurva tingkat tertutup yang menyusut konsentris menuju satu titik (x₀, y₀) menandakan calon ekstrem lokal: (1) periksa perubahan nilai k saat elips menyusut ke pusat; (2) jika k meningkat ke pusat, pusatnya adalah puncak (maksimum lokal); (3) jika k menurun ke pusat, pusatnya adalah lembah (minimum lokal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 9 − x² − 4y² memiliki kurva tingkat x² + 4y² = 9 − k yang menyusut ke (0, 0) saat k naik menuju 9, sehingga (0, 0) adalah maksimum lokal dengan nilai 9. Latihan: tentukan calon ekstrem dan nilainya untuk f(x, y) = x² + 4y² − 4 dari peta kurva tingkatnya. Kunci: elips x² + 4y² = k + 4 menyusut menuju (0, 0) saat k turun ke −4, sehingga (0, 0) adalah minimum lokal dengan nilai −4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan bahwa calon itu benar-benar ekstrem; pembuktian dilakukan dengan uji turunan kedua pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan elips Buku 01 Bab 9. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §9.1; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.1.</p>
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
  <p>Pola keluarga kurva tingkat mengidentifikasi bentuk permukaan di sekitar titik kritis: (1) kurva tertutup konsentris (lingkaran/elips) menunjukkan puncak atau lembah; (2) hiperbola dengan dua cabang berlawanan arah menunjukkan titik pelana; (3) garis sejajar menunjukkan bidang miring atau palung datar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² menghasilkan kurva tingkat hiperbola x² − y² = k dengan garis asimtot y = ±x pada k = 0, menandakan titik pelana di (0, 0). Latihan: tentukan bentuk permukaan f(x, y) = 2x² + 2y² di sekitar titik asal berdasarkan peta kurva tingkatnya. Kunci: kurva tingkat berupa lingkaran konsentris 2x² + 2y² = k yang menyusut ke (0, 0) saat k → 0⁺, sehingga permukaannya berbentuk lembah (paraboloid terbuka ke atas) dengan minimum 0 di (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembacaan peta ketinggian dengan garis kontinu rapat; seluruh contoh memakai beberapa kurva terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan permukaan pelana Bab 9 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.1; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §9.1.</p>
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
  <p>Kesesuaian nilai k terhadap jangkauan (range) f menentukan apakah kurva tingkat berwujud: (1) tentukan nilai minimum dan maksimum jangkauan f; (2) jika k di luar jangkauan, himpunan f(x, y) = k kosong; (3) jika k tepat sama dengan nilai ekstrem tunggal, kurva tingkat merosot menjadi satu titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² ≥ 0 memiliki jangkauan [0, ∞), sehingga k = −1 menghasilkan kurva tingkat kosong dan k = 0 menghasilkan titik tunggal (0, 0). Latihan: tentukan kurva tingkat f(x, y) = x² + 4y² pada k = 0 dan k = −3. Kunci: pada k = 0 berupa titik tunggal (0, 0) karena x² ≥ 0 dan 4y² ≥ 0 memaksa x = y = 0; pada k = −3 himpunannya kosong karena tidak ada bilangan real dengan x² + 4y² = −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kurva tingkat pada fungsi tak kontinu; seluruh fungsi pada bab ini kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kurva tingkat. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.1; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.1.</p>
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
  <p>Titik kritis stasioner memenuhi ∇f(x₀, y₀) = (f_x(x₀, y₀), f_y(x₀, y₀)) = (0, 0): (1) hitung turunan parsial f_x dan f_y; (2) bentuk sistem dua persamaan f_x = 0 dan f_y = 0; (3) selesaikan untuk memperoleh semua pasangan kandidat (x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x + 2y memberi 2x − 4 = 0 dan 2y + 2 = 0, sehingga titik kritis tunggalnya (2, −1) dengan nilai −5. Latihan: cari titik kritis f(x, y) = x² + 4y² − 2x. Kunci: f_x = 2x − 2 = 0 → x = 1 dan f_y = 8y = 0 → y = 0, sehingga titik kritisnya (1, 0) dengan nilai f(1, 0) = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis di tepi domain; titik tepi dibahas pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Bab 1 Buku 17 dan kondisi stasioner Bab 4 Buku 17. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Jika f memuat suku silang xy, persamaan f_x = 0 dan f_y = 0 saling terkopel: (1) susun sistem f_x = 0 dan f_y = 0; (2) eliminasi atau substitusikan satu peubah dari persamaan pertama ke kedua; (3) periksa kembali kedua persamaan di setiap kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² + xy − 3x memberi sistem 2x + y = 3 dan x + 2y = 0; substitusi y = −x/2 menghasilkan 3x/2 = 3 atau x = 2, y = −1. Latihan: cari titik kritis f(x, y) = x² + y² − xy − 6y. Kunci: f_x = 2x − y = 0 → y = 2x dan f_y = 2y − x − 6 = 0 → 4x − x = 6 → x = 2, y = 4; uji balik: 2(2) − 4 = 0 dan 2(4) − 2 − 6 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang menghasilkan lebih dari tiga titik kandidat; seluruh contoh dibatasi pada satu atau dua titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sistem persamaan linear Buku 01 Bab 6. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Penampang potong melalui titik kritis (x₀, y₀) memeriksa kecekungan di dua arah sumbu: (1) tetapkan y = y₀ untuk mengamati g(x) = f(x, y₀); (2) tetapkan x = x₀ untuk mengamati h(y) = f(x₀, y); (3) jika kedua parabola membuka ke atas, indikasi lembah; jika berlawanan, pasti pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (0, 0) memiliki penampang z = x² dan z = y² yang keduanya terbuka ke atas (lembah), sedangkan f(x, y) = x² − y² memiliki z = x² (ke atas) dan z = −y² (ke bawah), yaitu pelana. Latihan: periksa penampang titik kritis f(x, y) = −x² − 3y² di (0, 0). Kunci: penampang y = 0 adalah z = −x² (terbuka ke bawah) dan penampang x = 0 adalah z = −3y² (terbuka ke bawah), sehingga (0, 0) merupakan puncak lokal dengan nilai 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis dengan penampang yang berubah bentuk; uji penuh dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penampang potong Bab 6 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Titik pelana memenuhi ∇f(x₀, y₀) = (0, 0), tetapi f(x, y) − f(x₀, y₀) berganti tanda di sembarang lingkungan titik itu: (1) tunjukkan ∇f(x₀, y₀) = (0, 0); (2) uji nilai sepanjang garis y − y₀ = m(x − x₀) dengan dua gradien m berbeda; (3) bila satu arah naik dan arah lain turun, titik itu bukan ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy memiliki ∇f(0, 0) = (0, 0), tetapi f(0,5; 0,5) = 0,25 &gt; 0 dan f(0,5; −0,5) = −0,25 &lt; 0, sehingga (0, 0) adalah titik pelana. Latihan: periksa titik asal pada f(x, y) = x² − 4y². Kunci: ∇f(0, 0) = (0, 0) dengan f(0, 0) = 0, namun f(1, 0) = 1 &gt; 0 dan f(0, 1) = −4 &lt; 0, sehingga titik asal merupakan titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis dengan garis pelana; seluruh contoh memiliki satu titik pelana terisolasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan permukaan pelana Bab 9 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
  <p>Jika f hanya bergantung pada satu peubah atau kombinasi linear tertentu, gradien nol dapat membentuk garis atau kurva titik kritis: (1) selesaikan f_x = 0 dan f_y = 0 secara serempak; (2) nyatakan himpunan solusi sebagai garis atau kurva; (3) uji apakah nilainya konstan di sepanjang himpunan itu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = y² memiliki f_x = 0 dan f_y = 2y = 0, sehingga seluruh garis y = 0 merupakan titik kritis dengan minimum taktegas f(x, 0) = 0. Latihan: tentukan himpunan titik kritis dan jenisnya untuk f(x, y) = (x − 2)². Kunci: f_x = 2(x − 2) = 0 dan f_y = 0 dipenuhi oleh seluruh garis vertikal x = 2, dan karena f(x, y) ≥ 0 dengan f(2, y) = 0, garis x = 2 adalah lembah taktegas (minimum global 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengklasifikasikan himpunan kritis yang lebih rumit; pembahasan dibatasi pada titik dan garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kondisi kritis. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Matriks Hessian 2×2 di (x, y) disusun dari turunan parsial orde dua: H(x, y) = [[f_xx, f_xy], [f_yx, f_yy]]: (1) hitung f_xx, f_yy, dan f_xy (dengan f_yx = f_xy bila kontinu); (2) susun matriks simetris 2×2; (3) evaluasi keempat entrinya di titik kritis (x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² memiliki f_xx = 2, f_xy = f_yx = 0, f_yy = 8, sehingga Hessiannya [[2, 0], [0, 8]] di setiap titik. Latihan: susun matriks Hessian f(x, y) = x² + y² + xy di sembarang titik. Kunci: f_xx = 2, f_xy = f_yx = 1, dan f_yy = 2, sehingga H(x, y) = [[2, 1], [1, 2]].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Hessian untuk fungsi lebih dari tiga peubah; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan orde dua Buku 16 Bab 5. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Determinan Hessian D(x₀, y₀) = f_xx f_yy − (f_xy)² mengukur perkalian kelengkungan utama: (1) hitung D di titik kritis; (2) D &gt; 0 berarti kedua arah utama melengkung searah; (3) D &lt; 0 berarti kedua arah melengkung berlawanan arah (pelana).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² memiliki D = 2(8) − 0² = 16 &gt; 0, sedangkan f(x, y) = x² − y² memiliki D = 2(−2) − 0² = −4 &lt; 0. Latihan: hitung determinan Hessian f(x, y) = x² + y² + xy. Kunci: D = f_xx f_yy − (f_xy)² = 2(2) − 1² = 3 &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas determinan untuk matriks tiga kali tiga secara rinci; kasus itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan campuran Buku 16 Bab 5. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Uji Turunan Kedua pada titik kritis (x₀, y₀) dengan D = f_xx f_yy − (f_xy)²: (1) jika D &gt; 0 dan f_xx &gt; 0, maka minimum lokal; (2) jika D &gt; 0 dan f_xx &lt; 0, maka maksimum lokal; (3) jika D &lt; 0, maka titik pelana; (4) jika D = 0, uji tidak memberi kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² di (0, 0) memiliki D = 16 &gt; 0 dan f_xx = 2 &gt; 0 (minimum lokal), sedangkan x² − y² memiliki D = −4 &lt; 0 (pelana). Latihan: klasifikasikan titik kritis f(x, y) = −x² − 2y² + 4x di (2, 0). Kunci: f_xx = −2, f_xy = 0, f_yy = −4 sehingga D = (−2)(−4) − 0 = 8 &gt; 0 dan f_xx = −2 &lt; 0, jadi (2, 0) adalah maksimum lokal dengan nilai 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kasus determinan nol; keadaan itu dibahas pada Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan titik kritis Bab 3. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Verifikasi silang hasil uji Hessian dengan nilai fungsi di sekitar titik kritis (x₀, y₀): (1) hitung f(x₀, y₀); (2) evaluasi f pada titik sekitar (x₀ ± δ, y₀) dan (x₀, y₀ ± δ) untuk δ kecil; (3) pastikan semua nilai sekitar konsisten dengan kesimpulan lembah, puncak, atau pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² bernilai 0 di (0, 0) dan positif di titik sekitar seperti f(0,1; 0) = 0,01 dan f(0; 0,1) = 0,04, membenarkan kesimpulan minimum lokal. Latihan: periksa kesimpulan pelana pada f(x, y) = x² + 3xy + y² di (0, 0) (D = 4 − 9 = −5 &lt; 0) memakai nilai di sekitar. Kunci: f(0, 0) = 0, sedangkan f(0,1; 0) = 0,01 &gt; 0 dan f(0,1; −0,1) = 0,01 − 0,03 + 0,01 = −0,01 &lt; 0, mengonfirmasi titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan kurva tingkat; pemeriksaan memakai nilai pada beberapa titik saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan pemeriksaan geometris Bab 3. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
    <li>Contoh f(x, y) = x⁴ + y⁴ dan x³ + y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan Hessian nol membuat uji turunan kedua tidak memberi kesimpulan. Jenis titik kritis harus ditentukan dengan pemeriksaan lain di sekitar titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ketika D(x₀, y₀) = 0, pendekatan kuadratik gagal membedakan ekstrem dan pelana: (1) pastikan ∇f(x₀, y₀) = (0, 0) dan hitung D = 0; (2) nyatakan uji turunan kedua tidak konklusif; (3) beralih ke analisis suku berderajat lebih tinggi atau penampang potong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x⁴ + y⁴ di (0, 0) memiliki f_xx = f_xy = f_yy = 0 sehingga D = 0, padahal f(x, y) ≥ 0 menunjukkan minimum lokal. Latihan: periksa determinan Hessian f(x, y) = x³ + y² di titik kritis (0, 0). Kunci: f_xx(0, 0) = 0, f_xy(0, 0) = 0, f_yy(0, 0) = 2 sehingga D = 0(2) − 0² = 0 (uji gagal); penampang y = 0 memberi x³ yang berganti tanda sehingga (0, 0) sebenarnya pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji lanjutan dengan turunan orde lebih tinggi; kasus tak pasti hanya diserahkan ke Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian uji turunan kedua. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
    <li>Contoh x⁴ + y⁴, −x⁴ − y⁴, dan x³ − y⁴</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan nol dapat terjadi pada lembah, puncak, pelana, bahkan bagian permukaan yang datar. Karena itu hasil uji belum menentukan apa pun sebelum pemeriksaan lanjutan dilakukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Determinan Hessian D = 0 hanya menandakan kelengkungan kuadratik lenyap pada sekurang-kurangnya satu arah: (1) jangan menyimpulkan titik pelana atau ekstrem dari D = 0 saja; (2) periksa tanda Δf = f(x, y) − f(x₀, y₀) untuk suku orde tiga atau empat; (3) simpulkan hanya setelah uji lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x⁴ + y⁴ dan −x⁴ − y⁴ sama-sama memiliki D = 0 di (0, 0), tetapi yang pertama minimum lokal (nilai ≥ 0) dan yang kedua maksimum lokal (nilai ≤ 0). Latihan: periksa determinan Hessian f(x, y) = x³ − y⁴ di titik asal dan tentukan apakah D = 0 memberi kesimpulan. Kunci: f_xx(0, 0) = 0, f_xy = 0, f_yy(0, 0) = 0 sehingga D = 0 (belum memberi kesimpulan); karena f(0,1; 0) = 0,001 &gt; 0 dan f(−0,1; 0) = −0,001 &lt; 0, titik asal adalah pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai deret Taylor untuk memutuskan kasus tak pasti; pemeriksaan dilakukan dengan nilai dan penampang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai uji turunan kedua Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Uji alternatif numerik memeriksa tanda Δf = f(x₀ + h, y₀ + k) − f(x₀, y₀) pada lingkungan kecil: (1) evaluasi f di beberapa titik pada jari-jari kecil r (sumbu dan diagonal); (2) jika Δf berganti tanda, titik itu pasti pelana; (3) jika Δf bertanda sama di semua uji, buktikan secara aljabar untuk seluruh arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x⁴ + y⁴ bernilai 0 di (0, 0) dan positif di delapan arah berjari-jari 0,1 (0,0001 pada sumbu dan 0,00005 pada diagonal), lalu terbukti x⁴ + y⁴ &gt; 0 untuk semua (x, y) ≠ (0, 0), jadi minimum lokal. Latihan: periksa jenis titik asal pada f(x, y) = −x⁴ − y⁴. Kunci: f(0, 0) = 0, sedangkan f(±0,1; 0) = −0,0001 &lt; 0 dan f(±0,1; ±0,1) = −0,0002 &lt; 0; secara aljabar −(x⁴ + y⁴) ≤ 0 untuk semua (x, y), sehingga (0, 0) adalah maksimum lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah arah yang memadai; delapan arah dipakai sebagai pemeriksaan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan nilai Bab 4. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Uji penampang sepanjang kurva y = mx atau y = cx² sering membongkar sifat tersembunyi kasus D = 0: (1) uji penampang sumbu x = 0 dan y = 0; (2) uji penampang diagonal y = ±x serta kurva lengkung y = x² bila perlu; (3) jika semua penampang taknegatif dan terbukti secara global di lingkungan titik, titik itu minimum lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² y² bernilai 0 sepanjang sumbu x dan y, tetapi pada garis y = x memberi f(x, x) = x⁴ &gt; 0; karena x² y² ≥ 0 untuk semua (x, y), titik asal adalah minimum lokal taktegas. Latihan: potong f(x, y) = x⁴ + y⁴ pada garis y = x dan hitung nilainya di x = 0,5. Kunci: penampangnya g(x) = 2x⁴ ≥ 0, dengan g(0,5) = 2(0,0625) = 0,125 &gt; 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penampang miring yang rumit; penampang diambil pada arah sumbu dan diagonal utama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penampang potong Bab 6 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Klasifikasi lengkap seluruh titik kritis f(x, y): (1) selesaikan ∇f = (0, 0) hingga semua kandidat ditemukan; (2) hitung H(x, y) dan D pada setiap kandidat; (3) terapkan Uji Turunan Kedua untuk D ≠ 0 dan uji aljabar/penampang untuk D = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x⁴ + y⁴ − 2x² memiliki tiga titik kritis: (0, 0) dengan D = 0 (pelana karena f(x, 0) &lt; 0 untuk 0 &lt; |x| &lt; √2 dan f(0, y) &gt; 0), serta (±1, 0) dengan D = 0 namun f(±1 + h, k) ≥ −1 (keduanya minimum lokal bernilai −1). Latihan: cari dan klasifikasikan titik kritis f(x, y) = x² + y² − 2x. Kunci: ∇f = (2x − 2, 2y) = (0, 0) memberi (1, 0); f_xx = 2, f_yy = 2, f_xy = 0 sehingga D = 4 &gt; 0 dan f_xx &gt; 0, maka (1, 0) adalah minimum lokal bernilai −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi pada fungsi tiga peubah; bentuk itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan titik kritis Bab 3. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
    <li>Contoh f(x, y) = (y − x²)² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian permukaan datar di sekitar titik kritis sehingga titik itu tidak tergolong lembah, puncak, maupun pelana secara tegas. Kesimpulannya harus dinyatakan sebagai kasus datar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Permukaan dapat memiliki lembah datar sepanjang kurva tempat f bernilai konstan: (1) identifikasi garis atau kurva tempat Δf = 0; (2) periksa tanda Δf di luar kurva tersebut; (3) bedakan minimum lokal taktegas (Δf ≥ 0) dari titik pelana (Δf berganti tanda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (y − x²)² bernilai 0 di sepanjang parabola y = x² dan positif di luar parabola itu, sehingga titik asal merupakan minimum lokal taktegas (bukan pelana). Latihan: periksa titik asal pada f(x, y) = x³ − 3xy². Kunci: D(0, 0) = 0; pada sumbu y (x = 0) nilainya 0, sedangkan f(0,1; 0) = 0,001 &gt; 0 dan f(−0,1; 0) = −0,001 &lt; 0, sehingga titik asal adalah pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas klasifikasi formal untuk kasus datar; kesimpulan dinyatakan secara deskriptif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus tak pasti. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
    <li>Contoh f(x, y) = x² + y² − 2x pada cakram x² + y² ≤ 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kritis di interior domain diperiksa lebih dahulu, dan nilainya dicatat sebagai pembanding. Titik kritis di luar domain diabaikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pertama optimasi pada domain tertutup dan terbatas D adalah menyaring titik kritis interior: (1) cari titik di dalam D dengan ∇f = (0, 0) atau gradien tak ada; (2) buang titik yang berada di luar D; (3) catat nilai f hanya untuk titik kritis yang benar-benar berada di interior D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 2x pada cakram x² + y² ≤ 4 memiliki titik kritis (1, 0) yang memenuhi 1² + 0² = 1 &lt; 4 (di dalam interior) dengan nilai f(1, 0) = −1. Latihan: cari titik kritis f(x, y) = x² + y² − 6x yang berada di dalam cakram x² + y² ≤ 4. Kunci: ∇f = (2x − 6, 2y) = (0, 0) memberi (3, 0); karena 3² + 0² = 9 &gt; 4, tidak ada titik kritis di dalam cakram.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis pada tepi domain; titik tepi dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai titik kritis Bab 3 dan uji turunan kedua Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
    <li>Contoh f(x, y) = x² − y² pada lingkaran x² + y² = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada batas domain, fungsi dua peubah berubah menjadi fungsi satu peubah setelah persamaan batas disubstitusikan. Nilai ekstremnya dicari dengan alat satu peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap ruas atau kurva batas ∂D direduksi menjadi fungsi satu peubah: (1) parametrisasi batas atau substitusikan persamaan batas ke f(x, y); (2) cari titik kritis fungsi satu peubah di sepanjang batas; (3) sertakan titik-titik sudut (ujung) setiap segmen batas sebagai kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² pada batas lingkaran x² + y² = 4 (y² = 4 − x², −2 ≤ x ≤ 2) menjadi g(x) = 2x² − 4 dengan g'(x) = 4x = 0 di x = 0 (titik (0, ±2), nilai −4) dan titik ujung x = ±2 (titik (±2, 0), nilai 4). Latihan: tentukan nilai maksimum dan minimum f(x, y) = 2x + y pada segmen batas y = 2 − x untuk 0 ≤ x ≤ 2. Kunci: substitusi memberi g(x) = 2x + (2 − x) = x + 2 pada [0, 2], sehingga minimum 2 di (0, 2) dan maksimum 4 di (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas parameterisasi batas yang rumit; batas selalu berbentuk lingkaran atau garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi satu peubah Buku 05. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Setelah daftar nilai kandidat interior dan batas terkumpul, penentuan ekstrem global bersifat langsung: (1) himpun seluruh f(P_i) dari interior dan batas; (2) nilai terbesar adalah maksimum global; (3) nilai terkecil adalah minimum global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 tidak memiliki titik kritis interior, sedangkan di batas cos θ + sin θ mencapai √2 di (1/√2, 1/√2) dan −√2 di (−1/√2, −1/√2). Latihan: tentukan ekstrem global f(x, y) = x² + y² − 2x pada cakram x² + y² ≤ 4. Kunci: interior (1, 0) memberi −1; pada batas x² + y² = 4 diperoleh g(x) = 4 − 2x untuk −2 ≤ x ≤ 2 dengan nilai 0 di (2, 0) dan 8 di (−2, 0); maka minimum global −1 di (1, 0) dan maksimum global 8 di (−2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan beberapa komponen batas; pemeriksaan tetap memakai daftar nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta nilai ekstrem Bab 1. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Domain poligonal (persegi atau segitiga) memiliki sisi-sisi lurus dan titik sudut: (1) uji titik kritis interior; (2) uji tiap sisi secara terpisah dengan satu peubah tetap atau hubungan linear; (3) uji semua titik sudut poligon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy pada persegi 0 ≤ x ≤ 1, 0 ≤ y ≤ 1 tidak punya titik kritis interior, bernilai 0 pada x = 0 dan y = 0, dan mencapai maksimum global 1 di sudut (1, 1). Latihan: tentukan nilai terbesar dan terkecil f(x, y) = x + 2y pada segitiga dengan sudut (0, 0), (2, 0), dan (0, 2). Kunci: karena ∇f = (1, 2) ≠ (0, 0), ekstrem berada di sudut segitiga: f(0, 0) = 0 (minimum global), f(2, 0) = 2, dan f(0, 2) = 4 (maksimum global).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas domain dengan sisi miring lengkung; bentuk itu diserahkan ke pengali Lagrange Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan garis pada bidang Buku 01 Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
  <p>Jika ∇f ≠ (0, 0) di seluruh interior D (misalnya fungsi linear), tidak ada titik kritis interior: (1) verifikasi ∇f ≠ (0, 0) di interior D; (2) fokuskan seluruh pencarian kandidat pada batas ∂D; (3) tentukan maksimum dan minimum global dari batas saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2x + 3y pada cakram x² + y² ≤ 1 memiliki ∇f = (2, 3) ≠ (0, 0), sehingga ekstrem global hanya ada di batas: √13 di (2/√13, 3/√13) dan −√13 di (−2/√13, −3/√13). Latihan: tentukan ekstrem global f(x, y) = 3x + 4y pada cakram x² + y² ≤ 1. Kunci: tidak ada titik kritis interior; dengan parametrisasi (cos θ, sin θ), maksimum global adalah √(3² + 4²) = 5 di (3/5, 4/5) dan minimum global −5 di (−3/5, −4/5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi linear pada domain tidak terbatas; bentuk itu tidak memiliki ekstrem global.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian domain tertutup. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Reduksi dengan substitusi dimulai dengan mengisolasi satu peubah dari kendala g(x, y) = c: (1) pilih peubah yang muncul secara linear atau pangkat satu; (2) tuliskan sebagai fungsi peubah lain beserta syarat domainnya; (3) uji pasangan bilangan untuk memastikan kebenaran aljabarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 10 diselesaikan menjadi y = 10 − x (uji: x = 3 memberi y = 7 dan 3 + 7 = 10). Latihan: nyatakan y sebagai fungsi x dari kendala 2x + 3y = 12 dan uji pada x = 3. Kunci: y = 4 − (2/3)x; pada x = 3 diperoleh y = 2, dan 2(3) + 3(2) = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang tidak dapat dipisahkan; bentuk itu menjadi bahan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai laju terbatas Buku 16 Bab 11. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Substitusi mengubah masalah dua peubah menjadi optimasi satu peubah h(x) = f(x, φ(x)): (1) ganti y dengan φ(x) pada fungsi sasaran; (2) turunkan batas interval [a, b] bagi x dari syarat non-negatif atau domain kendala; (3) sederhanakan h(x) sebelum diturunkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas persegi panjang berkeliling 20 (2x + 2y = 20 → y = 10 − x) menjadi L(x) = x(10 − x) = 10x − x² pada 0 ≤ x ≤ 10. Latihan: susun fungsi satu peubah dan domainnya untuk f(x, y) = x² + y² dengan kendala x + y = 6 dan x, y ≥ 0. Kunci: y = 6 − x memberi h(x) = x² + (6 − x)² = 2x² − 12x + 36 pada domain 0 ≤ x ≤ 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang menghasilkan fungsi satu peubah berderajat tinggi; derajat tetap rendah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi satu peubah Buku 05. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Optimasi satu peubah h(x) pada [a, b] diselesaikan dengan kalkulus satu peubah: (1) hitung h'(x) dan cari x₀ dengan h'(x₀) = 0 di (a, b); (2) uji jenisnya dengan h''(x₀) atau uji titik ujung a dan b; (3) hitung kembali peubah kedua y₀ = φ(x₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L(x) = 10x − x² memiliki L'(x) = 10 − 2x = 0 di x = 5, dan L''(5) = −2 &lt; 0, sehingga luas maksimum 25 dicapai pada persegi 5 × 5. Latihan: tentukan nilai minimum h(x) = 2x² − 12x + 36 pada 0 ≤ x ≤ 6 beserta pasangan (x, y) untuk x + y = 6. Kunci: h'(x) = 4x − 12 = 0 → x = 3 dengan h''(3) = 4 &gt; 0; nilai minimum h(3) = 18 di titik (3, 3) (ujung memberi h(0) = h(6) = 36).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas uji turunan kedua satu peubah secara rinci; pemeriksaan cukup dengan nilai di sekitar titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan optimasi satu peubah Buku 05. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Setiap jawaban numerik harus diterjemahkan kembali ke konteks kendala awal: (1) periksa apakah (x₀, y₀) memenuhi kendala dan syarat fisik/domain; (2) nyatakan satuan dan arti praktis ukuran optimum; (3) bandingkan dengan satu titik layak lain sebagai cek kewajaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ukuran 5 × 5 dengan keliling 20 memberi luas maksimum 25, lebih besar daripada persegi panjang 4 × 6 yang luasnya 24. Latihan: tafsirkan solusi minimum (3, 3) dengan nilai 18 untuk meminimalkan jumlah kuadrat x² + y² dua bilangan berjumlah 6. Kunci: dua bilangan taknegatif berjumlah 6 memiliki jumlah kuadrat terkecil 18 tepat saat keduanya sama besar yaitu 3 dan 3 (lebih kecil daripada 2² + 4² = 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala dengan satuan campuran; seluruh besaran memakai satuan yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan tafsir hasil Buku 16 Bab 21. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Sebelum mengoptimalkan, pastikan himpunan layak (feasible set) tidak kosong: (1) gabungkan seluruh pertidaksamaan batas ke dalam satu interval bagi x; (2) jika batas bawah melebihi batas atas (a &gt; b), daerah layak kosong; (3) hentikan optimasi dan simpulkan tidak ada solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi panjang berkeliling 20 (x + y = 10) dengan syarat x ≥ 6 dan y ≥ 6 menuntut 6 ≤ x ≤ 4, himpunan kosong sehingga tidak ada solusi. Latihan: periksa kelayakan x + y = 8 dengan syarat x ≥ 5 dan y ≥ 5. Kunci: y = 8 − x ≥ 5 menuntut x ≤ 3, bertentangan dengan x ≥ 5; daerah layak kosong dan tidak ada nilai optimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang hanya bersentuhan di satu titik; bentuk itu diperiksa sebagai kasus tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian metode substitusi. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
    <li>Contoh f(x, y) = x² + 4y² dengan 2x + 8y = 20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode pengali Lagrange menyatakan bahwa gradien fungsi sasaran sejajar gradien kendala di titik kandidat. Persamaannya ditulis ∇f = λ ∇g dengan λ sebagai pengali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode Pengali Lagrange untuk mengoptimalkan f(x, y) dengan kendala g(x, y) = c: (1) syarat perlu adalah ∇f(x, y) = λ ∇g(x, y) dengan ∇g(x, y) ≠ (0, 0); (2) tuliskan komponennya f_x = λ g_x dan f_y = λ g_y; (3) gabungkan dengan persamaan kendala g(x, y) = c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimalkan f(x, y) = x² + 4y² dengan kendala 2x + 8y = 20 memberi 2x = 2λ (x = λ), 8y = 8λ (y = λ), dan 2λ + 8λ = 20, sehingga λ = 2 serta kandidat (2, 2) dengan nilai 20. Latihan: susun persamaan Lagrange dan cari kandidat untuk f(x, y) = x² + y² dengan kendala 2x + y = 5. Kunci: sistem 2x = 2λ, 2y = λ, 2x + y = 5 memberi x = λ, y = λ/2, sehingga 2λ + λ/2 = 5 → λ = 2, kandidat (2, 1) dengan nilai 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat independensi gradien kendala; syarat itu dinyatakan pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai gradien Buku 17 Bab 1 dan kendala Buku 16 Bab 11. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Sistem tiga persamaan f_x = λ g_x, f_y = λ g_y, g(x, y) = c diselesaikan secara sistematis: (1) eliminasi λ dari dua persamaan pertama (waspadai pembagian oleh nol); (2) substitusikan hubungan antara x dan y ke kendala g(x, y) = c; (3) tentukan semua kandidat (x, y) dan nilai λ terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksimumkan f(x, y) = xy dengan kendala x + y = 10 memberi y = λ dan x = λ, sehingga x = y = 5 dan λ = 5 (nilai 25). Latihan: cari kandidat untuk f(x, y) = xy dengan kendala x + 2y = 12. Kunci: y = λ dan x = 2λ memberi x = 2y; substitusi ke 2y + 2y = 12 menghasilkan y = 3, x = 6, λ = 3, dan f(6, 3) = 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang menghasilkan lebih dari dua kandidat; seluruh contoh dibatasi pada satu kandidat positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sistem persamaan Buku 01 Bab 6. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Pengali λ menyatakan laju perubahan nilai optimum f* terhadap konstanta kendala c (df*/dc ≈ λ): (1) hitung nilai λ pada titik optimum; (2) kenaikan c sebesar Δc mengubah nilai optimum sekitar λ Δc; (3) tafsir ini berlaku lokal di sekitar c yang diberikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = xy dengan kendala x + y = 10 (f* = 25, λ = 5), menaikkan kendala menjadi 11 (Δc = 1) diperkirakan menaikkan optimum menjadi ≈ 25 + 5(1) = 30 (nilai eksaknya 5,5² = 30,25). Latihan: taksir perubahan nilai optimum f(x, y) = xy dengan x + y = 10 jika kendala berubah menjadi 10,2. Kunci: Δf* ≈ λ Δc = 5(0,2) = 1, sehingga nilai optimum baru ditaksir 25 + 1 = 26 (eksak: 5,1² = 26,01).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir ekonomi secara formal; tafsir dibatasi pada perubahan nilai optimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir laju Buku 16 Bab 19. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Karena ∇f = λ ∇g adalah syarat perlu (bukan cukup), setiap kandidat wajib dievaluasi: (1) pastikan tiap kandidat memenuhi g(x, y) = c; (2) hitung f(x, y) di semua kandidat; (3) bandingkan untuk membedakan maksimum dan minimum (atau uji satu titik layak lain jika kandidat tunggal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy pada lingkaran x² + y² = 2 memberi kandidat (1, 1) dan (−1, −1) bernilai 1 (maksimum) serta (1, −1) dan (−1, 1) bernilai −1 (minimum). Latihan: tentukan nilai maksimum dan minimum f(x, y) = 3x + 4y pada kendala x² + y² = 25. Kunci: sistem 3 = 2λx dan 4 = 2λy memberi y = (4/3)x; substitusi ke x² + 16x²/9 = 25 menghasilkan x = ±3, y = ±4, sehingga maksimum 25 di (3, 4) dan minimum −25 di (−3, −4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji orde kedua berkendala; pemilihan dilakukan dengan perbandingan nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan nilai ekstrem Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Syarat metode Lagrange menuntut ∇g(x, y) ≠ (0, 0) di titik optimum: (1) selesaikan ∇g(x, y) = (0, 0) bersamaan dengan g(x, y) = c; (2) titik semacam itu dapat lolos dari persamaan ∇f = λ ∇g; (3) masukkan titik tersebut ke daftar kandidat dan uji nilainya secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala g(x, y) = x² + y² = 0 hanya memuat titik (0, 0) dengan ∇g(0, 0) = (0, 0); masalah diselesaikan langsung dengan mengevaluasi f(0, 0). Latihan: selesaikan optimasi f(x, y) = x + 2y + 5 pada kendala (x − 1)² + (y − 2)² = 0. Kunci: kendala hanya dipenuhi oleh satu titik (1, 2) dengan ∇g(1, 2) = (0, 0), sehingga nilai optimum tunggalnya f(1, 2) = 1 + 4 + 5 = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas teori kendala singular secara penuh; kasus itu hanya ditandai dan diperiksa langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian satu kendala. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Optimasi f(x, y, z) dengan dua kendala g(x, y, z) = c₁ dan h(x, y, z) = c₂ memakai dua pengali λ dan μ: (1) susun ∇f = λ ∇g + μ ∇h; (2) tuliskan tiga persamaan turunan parsial ditambah dua persamaan kendala (total 5 persamaan untuk 5 peubah x, y, z, λ, μ); (3) pastikan ∇g dan ∇h tidak sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = xyz dengan g = x + y = 2 dan h = z = 1 menghasilkan sistem yz = λ, xz = λ, xy = μ bersama x + y = 2 dan z = 1, memberi kandidat (1, 1, 1) dengan λ = 1, μ = 1. Latihan: tuliskan sistem lima persamaan Lagrange untuk f(x, y, z) = x² + y² + z² dengan kendala x + y = 4 dan z = 2. Kunci: 2x = λ, 2y = λ, 2z = μ, x + y = 4, dan z = 2, yang menghasilkan kandidat (2, 2, 2) dengan λ = 4 dan μ = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga kendala sekaligus secara rinci; polanya hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai satu kendala Bab 8 dan gradien ruang Buku 17 Bab 9. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Penyelesaian sistem lima persamaan untuk dua kendala: (1) eliminasi λ dan μ dari persamaan gradien untuk memperoleh hubungan antar-x, y, z; (2) substitusikan ke g = c₁ dan h = c₂; (3) hitung semua kandidat dan evaluasi nilai f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimalkan f(x, y, z) = x² + y² + z² dengan x + y = 1 dan y + z = 1 memberi 2x = λ, 2y = λ + μ, 2z = μ sehingga y = x + z; substitusi x = 1 − y dan z = 1 − y memberi 3y = 2 → (1/3, 2/3, 1/3) dengan nilai 2/3. Latihan: tentukan nilai minimum f(x, y, z) = x² + y² + z² dengan kendala x + y = 3 dan y + z = 3. Kunci: y = x + z = (3 − y) + (3 − y) → 3y = 6 → y = 2, x = 1, z = 1, dengan nilai minimum 1² + 2² + 1² = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem yang memiliki banyak kandidat; seluruh contoh memiliki satu kandidat simetris.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan eliminasi Buku 01 Bab 6. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Syarat keteraturan dua kendala menuntut ∇g dan ∇h bebas linear (tidak sejajar): (1) hitung ∇g dan ∇h; (2) uji hasil kali silang ∇g × ∇h ≠ (0, 0, 0); (3) jika sejajar, sistem pengali tidak valid dan irisan kendala harus diperiksa langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan 2x + 2y = 2 memiliki ∇g = (1, 1, 0) dan ∇h = (2, 2, 0) = 2∇g (sejajar), sehingga keduanya sebenarnya satu kendala yang sama. Latihan: periksa independensi gradien kendala x + y − z = 2 dan 2x + 2y − 2z = 4. Kunci: ∇g = (1, 1, −1) dan ∇h = (2, 2, −2) = 2∇g, sehingga ∇g × ∇h = (0, 0, 0); kedua gradien tidak bebas linear karena kendala kedua kelipatan kendala pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas independensi untuk tiga kendala; pemeriksaan dibatasi pada dua kendala.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan vektor sejajar Buku 17 Bab 1. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Pada masalah dua kendala, masing-masing pengali λ dan μ mengukur kepekaan nilai optimum terhadap kendala terkait: (1) λ ≈ ∂f*/∂c₁ dan μ ≈ ∂f*/∂c₂; (2) bandingkan |λ| dan |μ|; (3) kendala dengan |pengali| lebih besar memberi pengaruh marjinal lebih kuat per satuan pelonggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada sistem dengan λ = 3 dan μ = 5, melonggarkan kendala pertama 1 satuan menaikkan optimum ≈ 3, sedangkan melonggarkan kendala kedua 1 satuan menaikkan optimum ≈ 5, sehingga kendala kedua lebih sensitif. Latihan: pada f(x, y, z) = x² + y² + z² dengan x + y = 3 dan y + z = 3 (λ = 2, μ = 2 di (1, 2, 1)), taksir perubahan nilai minimum jika ruas kanan kendala pertama naik dari 3 menjadi 3,1. Kunci: Δf* ≈ λ Δc₁ = 2(0,1) = 0,2, sehingga nilai minimum baru sekitar 6 + 0,2 = 6,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir ekonomi dua kendala secara rinci; tafsir dibatasi pada kepekaan nilai optimum.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir pengali Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Dua kendala yang tidak berpotongan menghasilkan himpunan layak kosong: (1) uji konsistensi sistem g(x, y, z) = c₁ dan h(x, y, z) = c₂ terlebih dahulu; (2) jika kontradiktif (misalnya dua bidang sejajar berbeda), irisan kendala kosong; (3) simpulkan tidak ada kandidat maupun solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan x + y = 3 saling bertentangan (1 ≠ 3), sehingga himpunan layaknya kosong dan tidak ada solusi. Latihan: periksa kelayakan sistem kendala x + 2y + z = 4 dan 2x + 4y + 2z = 10. Kunci: mengalikan kendala pertama dengan 2 memberi 2x + 4y + 2z = 8 ≠ 10; dua bidang sejajar tanpa perpotongan, sehingga himpunan layak kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang bersentuhan di satu titik; bentuk itu tetap diperiksa sebagai kandidat tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian dua kendala. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
    <li>Contoh f(x, y) = x² + 2y² pada kendala x + y = 6</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik kandidat, kurva tingkat fungsi sasaran bersinggungan dengan kurva kendala. Pada singgungan itu, gradien keduanya sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Secara geometris, ekstrem pada kendala g(x, y) = c terjadi ketika kurva tingkat f(x, y) = k bersinggungan dengan kurva kendala: (1) garis singgung kedua kurva berimpit di titik optimum; (2) karena gradien tegak lurus kurva tingkat, vektor ∇f dan ∇g harus sejajar; (3) sejajar berarti ∇f = λ ∇g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 2y² pada kendala x + y = 6 memberi 2x = λ dan 4y = λ (x = 2y), sehingga elips tingkat x² + 2y² = 24 menyinggung garis x + y = 6 di (4, 2) dengan ∇f(4, 2) = (8, 4) = 4(1, 1) = 4∇g(4, 2). Latihan: tentukan nilai k agar kurva tingkat f(x, y) = x² + y² menyinggung garis 3x + 4y = 25 dan sebutkan titik singgungnya. Kunci: jarak titik asal ke 3x + 4y = 25 adalah 25/5 = 5, sehingga lingkaran menyinggung pada k = 25 di titik (3, 4) di mana ∇f = (6, 8) = 2(3, 4) = 2∇g.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas singgungan pada kendala lengkung yang rumit; kendala dibatasi pada garis dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kurva tingkat Bab 2 dan pengali Lagrange Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
    <li>Contoh f(x, y) = 2x² + 3y² dengan 4x + 6y = 20</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pengali sama dengan perbandingan komponen gradien fungsi sasaran terhadap komponen gradien kendala, dan perbandingan itu harus sama pada semua komponen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengali λ adalah faktor skala yang menyamakan ∇f dengan ∇g di titik singgung: (1) hitung vektor ∇f(x₀, y₀) dan ∇g(x₀, y₀); (2) bagi setiap komponen ∇f oleh komponen seletak ∇g (jika ≠ 0); (3) kesamaan rasio pada semua komponen memastikan kesejajaran dengan nilai λ tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (2, 2) untuk f(x, y) = 2x² + 3y² dan kendala 4x + 6y = 20, ∇f(2, 2) = (8, 12) dan ∇g(2, 2) = (4, 6), sehingga λ = 8/4 = 12/6 = 2 pada kedua komponen. Latihan: tentukan nilai λ dari perbandingan gradien di titik (3, 4) untuk f(x, y) = x² + y² dan g(x, y) = 3x + 4y. Kunci: ∇f(3, 4) = (6, 8) dan ∇g(3, 4) = (3, 4), sehingga rasio kedua komponen 6/3 = 8/4 = 2 memberi λ = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pembagian komponen yang bernilai nol; kasus itu diperiksa dengan komponen lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pengali Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
    <li>Contoh f(x, y) = x + y pada lingkaran x² + y² = 2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kendala lingkaran, kandidat Lagrange terletak di titik terjauh atau terdekat dari pusat menurut arah fungsi sasaran. Kedua titik itu berseberangan pada diameter.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kendala lingkaran x² + y² = r², vektor normal ∇g = (2x, 2y) berarah radial: (1) hitung ∇f di titik kandidat; (2) sejajarkan arah ∇f dengan vektor posisi (x, y); (3) dua titik berlawanan arah pada lingkaran umumnya menghasilkan satu maksimum dan satu minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y pada x² + y² = 2 memiliki ∇f = (1, 1) sejajar vektor posisi di (1, 1) (maksimum 2) dan berlawanan arah di (−1, −1) (minimum −2). Latihan: tentukan kedua titik singgung dan nilai ekstrem f(x, y) = 5x − 12y pada lingkaran x² + y² = 169. Kunci: ∇f = (5, −12) sejajar (x, y) pada jari-jari r = 13, memberi kandidat (5, −12) dengan maksimum 25 + 144 = 169 dan (−5, 12) dengan minimum −169.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala elips; bentuk itu tetap diselesaikan dengan metode yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta kendala Bab 8. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
    <li>Contoh f(x, y) = xy pada elips x² + 4y² = 8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva tingkat yang memotong kendala masih dapat dinaikkan atau diturunkan nilainya, sedangkan yang bersinggungan sudah tidak. Karena itu singgungan menandai kandidat optimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peta kurva tingkat memverifikasi secara visual apakah kandidat Lagrange merupakan maksimum, minimum, atau titik pelana kendala: (1) gambar kurva kendala g = c; (2) gambar kurva tingkat f = k di bawah, tepat pada, dan di atas nilai kandidat; (3) jika kendala hanya menyentuh kurva f = k* dari satu sisi, kandidat itu ekstrem sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = xy dengan kendala x² + 4y² = 8, hiperbola xy = k dengan |k| &gt; 2 tidak memotong elips, |k| &lt; 2 memotong di empat titik, dan k = 2 menyinggung di (2, 1) serta (−2, −1) sehingga 2 adalah maksimum global dan −2 minimum global di (2, −1) serta (−2, 1). Latihan: gunakan argumen kurva tingkat untuk memastikan sifat ekstrem f(x, y) = 4x − 3y pada lingkaran x² + y² = 100. Kunci: jarak garis 4x − 3y = k dari asal adalah |k|/5; untuk |k| &gt; 50 garis tidak memotong lingkaran berjari-jari 10, untuk k = 50 menyinggung di (8, −6) sebagai maksimum global 50, untuk k = −50 menyinggung di (−8, 6) sebagai minimum global −50, dan untuk −50 &lt; k &lt; 50 memotong di dua titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gambar berskala; pembacaan dibantu perhitungan singgungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan kurva tingkat Bab 2. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Jika kurva kendala berupa penggal terbatas dengan titik ujung, optimum dapat terjadi di ujung tanpa persinggungan gradien: (1) selesaikan ∇f = λ ∇g di bagian dalam kurva kendala; (2) evaluasi pula f di kedua titik ujung kendala; (3) bandingkan nilai bagian dalam dan titik ujung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2x + y pada ruas garis x + y = 4 dengan 0 ≤ x ≤ 4 tidak memiliki titik singgung dalam karena ∇f = (2, 1) tidak sejajar ∇g = (1, 1), sehingga maksimum 8 dicapai di ujung (4, 0) dan minimum 4 di ujung (0, 4). Latihan: tentukan nilai maksimum f(x, y) = x + 3y pada ruas garis x + y = 4 dengan 0 ≤ x ≤ 4. Kunci: karena ∇f = (1, 3) tidak sejajar (1, 1), periksa ujung: f(0, 4) = 12 dan f(4, 0) = 4, sehingga maksimum global 12 dicapai di ujung (0, 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala dengan ujung yang saling bergantung; pemeriksaan ujung dilakukan satu per satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir geometris. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Dua kendala g = c₁ dan h = c₂ gagal membentuk sistem Lagrange sah jika ∇g dan ∇h sejajar: (1) uji apakah ∇g = k ∇h; (2) periksa rasio konstanta c₁/c₂; (3) jika tidak sebanding, irisan kosong; jika sebanding, kedua kendala berimpit sehingga cukup satu pengali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x + y = 1 dan 2x + 2y = 6 memiliki ∇g = (1, 1) dan ∇h = (2, 2) = 2∇g, tetapi 2(1) ≠ 6 sehingga sistem takkonsisten. Latihan: periksa kendala x − y = 1 dan 3x − 3y = 6. Kunci: ∇h = (3, −3) = 3∇g (sejajar), sedangkan 3(1) = 3 ≠ 6, sehingga kedua garis sejajar tanpa perpotongan dan himpunan layak kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala sejajar yang berimpit; bentuk itu hanya berisi satu kendala saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai dua kendala Bab 9 dan bidang sejajar Bab 13 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
    <li>Contoh ruas garis 2x + y = 6 dengan 0 ≤ x ≤ 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala berbentuk ruas garis memiliki ujung yang dapat menjadi tempat optimum. Ujung itu diperiksa terpisah karena tidak selalu memenuhi syarat gradien sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kendala terbatas berujung (interval tertutup), syarat ∇f = λ ∇g hanya berlaku di titik interior kurva kendala: (1) cari kandidat Lagrange di interior kurva; (2) evaluasi f secara terpisah di semua titik ujung kendala; (3) pilih nilai maksimum dan minimum dari gabungan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x pada segmen 2x + y = 6 dengan 0 ≤ x ≤ 3 memiliki ∇f = (1, 0) ≠ λ(2, 1), sehingga nilai terbesar 3 dicapai di ujung (3, 0) dan terkecil 0 di ujung (0, 6). Latihan: tentukan nilai maksimum dan minimum f(x, y) = 2x + 5y pada segmen x = 1 dengan 0 ≤ y ≤ 3. Kunci: tidak ada titik dalam yang stasioner terhadap y (f(1, y) = 2 + 5y); ujung y = 0 memberi minimum 2 di (1, 0) dan ujung y = 3 memberi maksimum 17 di (1, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala dengan ujung lengkung; seluruh contoh memakai ruas garis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir geometris Bab 10. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
    <li>Contoh kurva lancip y² − x³ = 0 di (0, 0) pada f(x, y) = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan ∇f = λ ∇g tidak bermakna bila ∇g nol di titik yang diperiksa. Pemeriksaan dilakukan langsung pada titiknya, bukan melalui pengali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Titik kandidat dengan ∇g(P₀) = (0, 0) melanggar syarat keteraturan sehingga dapat terlewat oleh ∇f = λ ∇g: (1) selesaikan sistem ∇g = (0, 0) dan g = c secara terpisah; (2) masukkan titik singular kendala itu ke daftar kandidat; (3) evaluasi f(P₀) langsung dan bandingkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimumkan f(x, y) = x pada kurva lancip g(x, y) = y² − x³ = 0 memberi ∇f = (1, 0) dan ∇g(0, 0) = (0, 0), sehingga ∇f = λ ∇g tidak punya solusi di (0, 0), padahal y² = x³ ≥ 0 membuktikan x = 0 di (0, 0) adalah minimum global. Latihan: selesaikan optimasi f(x, y) = 3x − y² pada kendala (x − 1)² + y² = 0. Kunci: kendala hanya dipenuhi di titik tunggal (1, 0) dengan ∇g(1, 0) = (0, 0), sehingga nilai optimum tunggalnya f(1, 0) = 3(1) − 0 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala singular yang membentuk kurva; pembahasan dibatasi pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kasus gradien nol Bab 8. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Keputusan akhir optimasi berkendala menggabungkan tiga sumber kandidat: (1) semua solusi sah sistem ∇f = λ ∇g dengan ∇g ≠ 0; (2) semua titik singular kendala dengan ∇g = 0; (3) semua titik ujung/sudut batas kendala, lalu dibandingkan nilainya (dan uji titik sekitar jika hanya ada satu kandidat).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimumkan f(x, y) = x² + y² pada segmen berujung x + y = 4 (0 ≤ x ≤ 4) menghasilkan kandidat interior (2, 2) bernilai 8, yang dibandingkan terhadap titik ujung (0, 4) bernilai 16 dan (4, 0) bernilai 16 sebelum menetapkan 8 sebagai minimum global. Latihan: susun urutan tiga pemeriksaan untuk memaksimumkan f(x, y) = x² + y pada segmen x + y = 2 dengan 0 ≤ x ≤ 2. Kunci: (1) interior Lagrange/substitusi g(x) = x² + 2 − x → g'(x) = 2x − 1 = 0 di x = 1/2 (titik (1/2, 3/2), nilai 7/4); (2) cek titik singular kendala: tidak ada karena ∇g = (1, 1) ≠ 0; (3) cek ujung (0, 2) bernilai 2 dan (2, 0) bernilai 4, sehingga maksimum 4 di (2, 0) dan minimum 7/4 di (1/2, 3/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk orde dua berkendala secara penuh; uji orde dua dipakai pada arah bebas saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan uji turunan kedua Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Aljabar sistem Lagrange sering memunculkan akar ganda atau cabang simetris yang mengarah ke titik sama: (1) kumpulkan seluruh pasangan (x, y) dari semua cabang kasus; (2) gabungkan titik yang koordinatnya berimpit menjadi satu entri; (3) evaluasi f tepat sekali per titik unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua cabang solusi aljabar yang sama-sama menghasilkan (1, 1) cukup dicatat sekali dalam daftar kandidat dengan nilai f(1, 1). Latihan: sederhanakan daftar kandidat untuk meminimumkan dan memaksimumkan f(x, y) = x⁴ + y⁴ pada kendala x² + y² = 2. Kunci: cabang x = ±y memberi 4 titik unik (±1, ±1) bernilai 2, sedangkan cabang x = 0 atau y = 0 memberi 4 titik unik (0, ±√2) dan (±√2, 0) bernilai 4; seluruh 8 titik unik dievaluasi tanpa duplikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas simetri kendala secara formal; pemeriksaan dilakukan dengan membandingkan koordinat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus khusus. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Pemodelan ekonomi memisahkan fungsi sasaran (utilitas U atau biaya C) dan persamaan kendala (anggaran p_x x + p_y y = B atau kuota Q(x, y) = Q₀): (1) identifikasi besaran yang dioptimumkan; (2) tuliskan kendala linear anggaran beserta syarat x, y ≥ 0; (3) susun sistem Lagrange ∇U = λ ∇g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran 4x + 6y = 120 dengan utilitas U(x, y) = xy membentuk masalah maksimum U(x, y) berkendala 4x + 6y = 120, x, y ≥ 0. Latihan: susun sistem persamaan Lagrange untuk memaksimumkan U(x, y) = x²y dengan kendala anggaran 5x + 10y = 100. Kunci: U_x = 2xy = 5λ, U_y = x² = 10λ, dan 5x + 10y = 100 (diperoleh x = 4y, sehingga 20y + 10y = 100 → y = 10/3, x = 40/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas anggaran berbentuk pertidaksamaan; bentuk itu diselesaikan dengan memeriksa batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 8 dan model ekonomi Buku 16 Bab 14. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Maksimisasi utilitas U(x, y) pada anggaran p_x x + p_y y = B menyamakan rasio utilitas marjinal terhadap harga (U_x/p_x = U_y/p_y = λ): (1) hitung U_x/p_x = U_y/p_y; (2) nyatakan y dalam x lalu masukkan ke anggaran; (3) pastikan x, y ≥ 0 dan hitung U maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U(x, y) = xy dengan 4x + 6y = 120 memberi y/4 = x/6 → 4x = 6y; substitusi ke anggaran menghasilkan 6y + 6y = 120 → (15, 10) dengan U = 150. Latihan: cari kombinasi optimum dan nilai maksimum U(x, y) = xy dengan anggaran 5x + 5y = 100. Kunci: y/5 = x/5 → x = y; substitusi ke 5x + 5x = 100 memberi (10, 10) dengan utilitas maksimum U(10, 10) = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas maksimum tiap masukan; kendala dibatasi pada anggaran linear saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan sistem Lagrange Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Minimisasi biaya C(x, y) = p_x x + p_y y untuk target keluaran f(x, y) = Q₀ adalah masalah dual dari maksimisasi keluaran: (1) susun p_x = λ f_x dan p_y = λ f_y; (2) eliminasi λ untuk memperoleh hubungan proporsional antara x dan y; (3) substitusikan ke f(x, y) = Q₀ dan hitung biaya minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(x, y) = 4x + 6y dengan target xy = 150 memberi 4 = λy dan 6 = λx → 4x = 6y → x = 1,5y; substitusi ke 1,5y² = 150 memberi (15, 10) dengan biaya minimum 120. Latihan: tentukan (x, y) dan biaya minimum C(x, y) = 2x + 8y untuk target keluaran xy = 100 (x, y &gt; 0). Kunci: 2 = λy dan 8 = λx → 8y = 2x → x = 4y; substitusi ke 4y² = 100 memberi y = 5, x = 20, dengan biaya minimum C(20, 5) = 40 + 40 = 80.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas target keluaran yang berubah; target dianggap tetap sepanjang perhitungan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kendala Bab 8. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Dalam ekonomi, pengali λ adalah nilai bayangan (shadow price) anggaran yaitu tambahan utilitas (atau biaya) per satu satuan tambahan kendala: (1) hitung λ = U_x/p_x di titik optimum; (2) taksir ΔU* ≈ λ ΔB; (3) evaluasi ΔB kecil agar hampiran linear tetap akurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U(x, y) = xy dengan 4x + 6y = 120 di (15, 10), λ = y/4 = 10/4 = 2,5, sehingga tambahan anggaran ΔB = 1 menaikkan utilitas ≈ 2,5. Latihan: pada masalah U(x, y) = xy dengan 5x + 5y = 100 di (10, 10), hitung λ dan taksir kenaikan utilitas bila anggaran naik menjadi 104. Kunci: λ = U_x/5 = 10/5 = 2; untuk ΔB = 4, taksiran kenaikan utilitas adalah ΔU* ≈ 2(4) = 8 (dari 100 menjadi ≈ 108).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir nilai bayangan dalam pasar nyata; tafsir dibatasi pada perubahan manfaat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir pengali Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Target keluaran Q₀ melampaui batas jika nilai maksimum f(x, y) pada anggaran B masih kurang dari Q₀: (1) selesaikan masalah maksimisasi f(x, y) pada anggaran B; (2) bandingkan f_maks dengan Q₀; (3) jika f_maks &lt; Q₀, target taktercapai pada anggaran tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran 2x + 2y = 100 (x + y = 50) memberi keluaran maksimum xy = 25(25) = 625, sehingga target xy = 900 tidak tercapai. Latihan: periksa apakah target xy = 400 tercapai pada anggaran 2x + 2y = 100 dan tentukan titik layaknya jika ada. Kunci: karena 400 ≤ 625, target tercapai; bahkan pada anggaran penuh x + y = 50, x(50 − x) = 400 memberi x = 10, y = 40 atau x = 40, y = 10 (anggaran minimum untuk xy = 400 adalah 2(20) + 2(20) = 80 ≤ 100).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas anggaran berlebih; seluruh kasus dibatasi pada anggaran yang terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi ekonomi. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Jarak terdekat dari titik tetap P₀(a, b) ke kurva g(x, y) = c dicari dengan meminimalkan kuadrat jarak D(x, y) = (x − a)² + (y − b)² (menghindari akar): (1) susun ∇D = λ ∇g → 2(x − a) = λ g_x, 2(y − b) = λ g_y; (2) selesaikan bersama g(x, y) = c; (3) hitung jarak d = √D_min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kuadrat jarak dari (0, 0) ke garis x + y = 4 memberi 2x = λ, 2y = λ → x = y = 2, sehingga jarak terdekat √(2² + 2²) = 2√2 ≈ 2,83. Latihan: tentukan jarak terdekat titik (1, 1) ke garis x + y = 4. Kunci: 2(x − 1) = λ dan 2(y − 1) = λ memberi x = y; substitusi ke x + y = 4 menghasilkan (2, 2) dengan jarak √((2 − 1)² + (2 − 1)²) = √2 ≈ 1,41.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jarak ke kurva yang memiliki beberapa cabang; seluruh contoh memakai garis dan lingkaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 8 dan jarak titik ke bidang Bab 14 Buku 15. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Memaksimumkan volume V(x, y, z) = xyz dengan kendala luas permukaan S(x, y, z) = 2(xy + yz + xz) = S₀: (1) susun yz = 2λ(y + z), xz = 2λ(x + z), xy = 2λ(x + y) untuk x, y, z &gt; 0; (2) eliminasi λ untuk menunjukkan x = y = z; (3) hitung rusuk kubus s = √(S₀/6) dan volume V = s³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas permukaan 24 memberi 6s² = 24 → s = 2 dan volume terbesar 2³ = 8. Latihan: tentukan ukuran dan volume terbesar balok tertutup dengan luas permukaan 54. Kunci: simetri Lagrange memberi x = y = z = s, sehingga 6s² = 54 → s² = 9 → s = 3, dan volume terbesarnya V = 3³ = 27.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas balok terbuka tanpa tutup; bentuk itu hanya disinggung sebagai variasi kendala.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pengali dua kendala Bab 9. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Jarak terdekat (dan terjauh) dari titik P₀(a, b, c) ke permukaan g(x, y, z) = k meminimalkan D = (x − a)² + (y − b)² + (z − c)²: (1) sejajarkan vektor (x − a, y − b, z − c) dengan ∇g; (2) substitusikan ke persamaan permukaan; (3) evaluasi jarak d = √D di kedua titik kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak titik (0, 0, 4) ke bola x² + y² + z² = 4 memberi (x, y, z − 4) sejajar (x, y, z), menghasilkan (0, 0, 2) berjarak 2 dan (0, 0, −2) berjarak 6. Latihan: tentukan jarak terdekat titik (0, 0, 5) ke bola x² + y² + z² = 4. Kunci: titik pada bola yang searah dengan (0, 0, 5) adalah (0, 0, 2), sehingga jarak terdekatnya √(0² + 0² + (5 − 2)²) = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jarak titik di dalam bola; jarak itu bernilai jari-jari dikurangi jarak ke pusat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bola Bab 2 Buku 15. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Keseimbangan sistem mekanis statis meminimalkan energi potensial total E(x, y) terhadap kendala geometri g(x, y) = L: (1) tuliskan E(x, y) (misalnya ½ k₁ x² + ½ k₂ y²); (2) terapkan ∇E = λ ∇g bersama g(x, y) = L; (3) tafsirkan λ sebagai gaya/tegangan pengikat pada kesetimbangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua pegas identik dengan E = ½ k(x² + y²) dan x + y = 10 memberi kx = λ, ky = λ → x = y = 5 satuan. Latihan: tentukan pembagian panjang x dan y jika total panjang x + y = 12 untuk dua pegas identik dengan E(x, y) = ½ k(x² + y²). Kunci: kx = λ dan ky = λ memberi x = y; dari x + y = 12 diperoleh x = 6 dan y = 6 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pegas dengan tetapan berbeda; bentuk itu hanya disinggung sebagai variasi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan laju terbatas Buku 16 Bab 11. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Jika titik optimum bebas tanpa kendala sudah kebetulan terletak pada kurva kendala g(x, y) = c, kendala tersebut tidak mengikat dan menghasilkan λ = 0: (1) periksa apakah ∇f(P*) = (0, 0); (2) dari ∇f = λ ∇g dan ∇g ≠ 0 diperoleh λ = 0; (3) simpulkan melonggarkan kendala tidak mengubah nilai optimum pada orde pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala x + y = 0 mencapai minimum 0 di (0, 0) dengan ∇f(0, 0) = (0, 0) dan λ = 0. Latihan: tentukan titik optimum dan nilai pengali λ untuk f(x, y) = x² + y² pada kendala x = 0. Kunci: 2x = λ, 2y = 0, dan x = 0 memberi y = 0, x = 0, serta λ = 2(0) = 0 (minimum global 0 di (0, 0) tidak berubah meski kendala x = 0 diberlakukan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala pertidaksamaan secara penuh; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aplikasi geometri. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Titik kritis stasioner fungsi tiga peubah f(x, y, z) memenuhi ∇f = (f_x, f_y, f_z) = (0, 0, 0): (1) hitung ketiga turunan parsial pertama; (2) selesaikan sistem tiga persamaan f_x = 0, f_y = 0, f_z = 0; (3) evaluasi f di setiap kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² − 2x − 4y − 6z memberi 2x − 2 = 0, 2y − 4 = 0, 2z − 6 = 0, yaitu titik kritis (1, 2, 3) dengan nilai −14. Latihan: tentukan titik kritis dan nilainya untuk f(x, y, z) = x² + y² + z² − 4x + 2z. Kunci: 2x − 4 = 0, 2y = 0, 2z + 2 = 0 memberi titik kritis (2, 0, −1) dengan nilai f(2, 0, −1) = 4 + 0 + 1 − 8 − 2 = −5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas titik kritis yang membentuk kurva; seluruh contoh memiliki titik kritis tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan turunan parsial Buku 16 Bab 2. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Uji definit matriks Hessian 3×3 di titik kritis memakai minor utama terdepan Δ₁ = f_xx, Δ₂ = det(H₂ₓ₂), Δ₃ = det(H₃ₓ₃): (1) jika Δ₁ &gt; 0, Δ₂ &gt; 0, Δ₃ &gt; 0, maka minimum lokal; (2) jika Δ₁ &lt; 0, Δ₂ &gt; 0, Δ₃ &lt; 0, maka maksimum lokal; (3) jika tandanya tidak mengikuti kedua pola itu dan Δ₃ ≠ 0, titik itu pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² memiliki H = 2I₃ dengan Δ₁ = 2 &gt; 0, Δ₂ = 4 &gt; 0, Δ₃ = 8 &gt; 0, sehingga (0, 0, 0) minimum lokal. Latihan: periksa jenis titik asal pada f(x, y, z) = x² + y² − z² memakai minor utama Hessian. Kunci: H = diag(2, 2, −2) menghasilkan Δ₁ = 2 &gt; 0, Δ₂ = 4 &gt; 0, dan Δ₃ = −8 &lt; 0; karena pola (+, +, −) tidak memenuhi syarat minimum maupun maksimum, (0, 0, 0) adalah titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas nilai eigen; pemeriksaan dibatasi pada principal minor berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Hessian Bab 4 dan determinan Buku 01 Bab 8. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Kasus pelana pada fungsi tiga peubah terjadi jika nilai f naik pada satu sumbu dan turun pada sumbu lain: (1) uji penampang sepanjang masing-masing sumbu koordinat; (2) bila tanda Δf berlawanan pada dua arah, titik kritis pasti pelana; (3) tidak perlu menghitung seluruh minor jika dua sumbu sudah bertanda lawan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² − z² di (0, 0, 0) naik sepanjang sumbu x (f(1, 0, 0) = 1 &gt; 0) dan turun sepanjang sumbu z (f(0, 0, 1) = −1 &lt; 0), sehingga pelana. Latihan: buktikan bahwa (0, 0, 0) adalah titik pelana untuk f(x, y, z) = x² + y² − 4z². Kunci: ∇f(0, 0, 0) = (0, 0, 0) dan f(0, 0, 0) = 0; di arah x, f(0,1; 0; 0) = 0,01 &gt; 0, sedangkan di arah z, f(0; 0; 0,1) = −0,04 &lt; 0, sehingga (0, 0, 0) titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pelana dengan arah miring; contoh dibatasi pada arah sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta kasus tak pasti Bab 5. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
    <li>Contoh f(x, y, z) = x² + y² + z² dengan x + y + z = 6 dan x − y = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dua kendala pada fungsi tiga peubah diselesaikan dengan dua pengali. Banyaknya persamaan selalu sama dengan banyaknya bilangan tak diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sistem dua kendala dalam ruang ℝ³ memiliki ∇f = λ ∇g + μ ∇h dan dua persamaan kendala: (1) periksa ∇g × ∇h ≠ (0, 0, 0); (2) eliminasi λ dan μ dari tiga persamaan gradien; (3) selesaikan dengan dua kendala untuk memperoleh kandidat pada garis/kurva perpotongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meminimalkan f(x, y, z) = x² + y² + z² dengan kendala x + y + z = 6 dan x − y = 0 memberi 2x = λ + μ, 2y = λ − μ, 2z = λ; karena x = y → μ = 0 → x = y = z, sehingga 3x = 6 memberi (2, 2, 2) dengan nilai minimum 12. Latihan: periksa bahwa (2, 2, 2) memenuhi kedua kendala dan hitung nilai f pada titik layak lain (1, 1, 4). Kunci: 2 + 2 + 2 = 6 dan 2 − 2 = 0 (memenuhi kedua kendala), sedangkan f(1, 1, 4) = 1 + 1 + 16 = 18 &gt; 12, mengonfirmasi 12 sebagai minimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga kendala; pola dua kendala dianggap cukup sebagai gambaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali dua kendala Bab 9 dan gradien ruang Buku 17 Bab 9. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Dua kendala linear di ℝ³ membentuk satu garis lurus yang dapat diparametrisasi menjadi satu peubah untuk pengecekan silang terhadap Lagrange: (1) nyatakan x dan z dalam satu parameter y (atau t); (2) substitusikan ke f(x, y, z); (3) cocokkan nilai optimumnya dengan hasil Lagrange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari x + y + z = 6 dan x − y = 0 diperoleh x = y dan z = 6 − 2y, sehingga f = y² + y² + (6 − 2y)² = 6y² − 24y + 36; turunan 12y − 24 = 0 memberi y = 2 → (2, 2, 2) bernilai 12, cocok dengan Lagrange. Latihan: gunakan substitusi untuk meminimalkan f(x, y, z) = x² + y² + z² dengan kendala x + y = 4 dan z = 3, lalu cocokkan dengan titik tengah simetris. Kunci: y = 4 − x dan z = 3 memberi h(x) = x² + (4 − x)² + 9 = 2x² − 8x + 25; h'(x) = 4x − 8 = 0 → x = 2, y = 2, z = 3 dengan nilai minimum 2² + 2² + 3² = 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala tak linear yang sulit disubstitusi; kasus itu tetap memakai Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai metode substitusi Bab 7 dan Subbab D. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
    <li>Contoh bidang berimpit x + y + z = 2 dan 2x + 2y + 2z = 4</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kendala yang berpotongan pada satu titik memberi kandidat tunggal tanpa perlu menyelesaikan sistem panjang. Bila gradiennya sejajar, perpotongannya bukan titik melainkan kosong atau seluruh bidang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kandidat sistem dua kendala wajib berada tepat di perpotongan kedua permukaan kendala: (1) periksa peringkat/kesejajaran ∇g dan ∇h; (2) jika berimpit (∇g = k ∇h dan c₁ = kc₂), kurangi menjadi satu kendala; (3) jika berpotongan melintang, pastikan kandidat memenuhi kedua kendala sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala ruang x + y + z = 2 dan 2x + 2y + 2z = 4 berimpit menjadi satu bidang di ℝ³ karena ∇h = (2, 2, 2) = 2∇g, sehingga cukup diselesaikan dengan satu pengali. Latihan: tentukan himpunan irisan kendala x + y + z = 3 dan x − y = 1 lalu cari titiknya pada z = 0. Kunci: kendala berpotongan melintang karena ∇g = (1, 1, 1) tidak sejajar ∇h = (1, −1, 0); substitusi z = 0 memberi x + y = 3 dan x − y = 1 → x = 2, y = 1, sehingga titik irisannya (2, 1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tiga permukaan yang berpotongan di satu titik; bentuk itu disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian tiga peubah. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Sistem ∇f = (0, 0) sering berupa persamaan transenden yang tidak memiliki rumus tertutup: (1) uji apakah x dan y dapat diisolasi secara aljabar; (2) jika muncul campuran suku polinomial dan trigonometri/eksponensial (misalnya 2x + sin y = 0), beralih ke penelusuran numerik; (3) tetapkan toleransi henti ‖∇f‖ &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem 2x + sin y = 0 dan 2y + sin x = 0 tidak dapat diselesaikan secara tertutup dengan aljabar elementer, sehingga titik kritisnya dicari secara numerik (atau diuji di (0, 0)). Latihan: periksa apakah sistem 2x + y = 0 dan x + 2y = 0 memerlukan metode numerik. Kunci: tidak, karena merupakan sistem linear homogen dengan determinan 2(2) − 1(1) = 3 ≠ 0 yang langsung memberi solusi eksak tunggal (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti ketiadaan penyelesaian eksak; keadaan itu dikenali dari bentuk fungsinya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan persamaan transenden Buku 05 Bab 6. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Penelusuran penurunan gradien (gradient descent) memindahkan titik berlawanan arah gradien: P_{k+1} = P_k − α ∇f(P_k): (1) pilih tebakan awal P₀ dan ukuran langkah kecil α &gt; 0; (2) hitung ∇f(P_k); (3) perbarui koordinat ke P_{k+1} untuk menurunkan nilai f.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² + sin(xy) di P₀ = (0,4; 0,4), ∇f(0,4; 0,4) = (0,8 + 0,4 cos 0,16; 0,8 + 0,4 cos 0,16) ≈ (1,19; 1,19), sehingga langkah α = 0,1 menggeser ke (0,281; 0,281). Latihan: hitung ∇f(0,2; 0,2) untuk f(x, y) = x² + y² + sin(xy) (gunakan cos 0,04 ≈ 0,9992). Kunci: f_x = 2x + y cos(xy) = 0,4 + 0,2(0,9992) ≈ 0,600 dan f_y ≈ 0,600, sehingga ∇f(0,2; 0,2) ≈ (0,60; 0,60).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan tebakan awal yang sistematis; tebakan diambil dari gambaran kurva tingkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan gradien Bab 3. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Setiap langkah numerik harus diverifikasi dengan memantau penurunan nilai fungsi f(P_{k+1}) &lt; f(P_k): (1) hitung f(P_k) sebelum dan sesudah langkah; (2) pastikan nilai fungsi benar-benar turun (untuk masalah minimisasi); (3) periksa pula apakah ‖∇f(P_{k+1})‖ mengecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² + sin(xy), f(0,45; 0,45) ≈ 0,2025 + 0,2025 + sin(0,2025) ≈ 0,606. Latihan: hitung nilai f(0,5; 0,5) untuk f(x, y) = x² + y² + sin(xy) (gunakan sin 0,25 ≈ 0,2474) dan bandingkan dengan titik (0,45; 0,45). Kunci: f(0,5; 0,5) ≈ 0,25 + 0,25 + 0,2474 = 0,7474 &gt; 0,606, yang mengonfirmasi bahwa bergerak dari (0,5; 0,5) ke (0,45; 0,45) memang menurunkan nilai fungsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat yang dijamin; pemeriksaan dibatasi pada perbandingan nilai di sekitar titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan nilai fungsi Bab 1. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Tabel penelusuran mencatat secara rapi kolom k, (x_k, y_k), f(x_k, y_k), ∇f(x_k, y_k), dan ‖∇f‖: (1) mulai dari baris k = 0; (2) hitung P_{k+1} = P_k − α ∇f(P_k) pada tiap baris; (3) hentikan saat ‖∇f‖ di bawah ambang toleransi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua langkah pada f(x, y) = x² + y² + sin(xy) dari (0,4; 0,4) menunjukkan ‖∇f‖ turun dari √(1,19² + 1,19²) ≈ 1,68 menuju titik lebih dekat ke (0, 0). Latihan: jalankan satu langkah penurunan gradien pada g(x, y) = x² + y² dari P₀ = (1, 1) dengan α = 0,25 dan catat nilai g sebelum serta sesudah langkah. Kunci: ∇g(1, 1) = (2, 2), sehingga P₁ = (1, 1) − 0,25(2, 2) = (0,5; 0,5); nilai g turun dari g(1, 1) = 2 menjadi g(0,5; 0,5) = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jumlah langkah minimum; tabel hanya dipakai sebagai gambaran proses.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta tabel Buku 01 Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
  <p>Ukuran langkah α yang terlalu besar membuat iterasi melampaui lembah dan berosilasi atau divergen: (1) amati urutan P_k; (2) jika f(P_{k+1}) ≥ f(P_k) atau koordinat memantul bolak-balik tanpa mengecil, α terlalu besar; (3) perkecil α (misalnya dibagi dua) agar iterasi konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x² + y² dengan α = 1, titik P₀ = (1, 1) memiliki ∇f = (2, 2), sehingga P₁ = (1, 1) − 1(2, 2) = (−1, −1) lalu P₂ = (1, 1), berputar terus tanpa mendekati (0, 0). Latihan: hitung nilai f pada P₀ = (1, 1) dan P₁ = (−1, −1) serta tentukan nilai f jika α diperkecil menjadi 0,5. Kunci: f(1, 1) = 2 dan f(−1, −1) = 2 (tidak turun); dengan α = 0,5, P₁ = (1, 1) − 0,5(2, 2) = (0, 0) langsung memberi minimum f(0, 0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas syarat konvergensi; rinciannya diserahkan ke Buku 33 Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup pengantar numerik bab ini. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Titik kritis (∇f = 0) hanyalah kandidat ekstrem, belum tentu minimum atau maksimum: (1) selalu lanjutkan dari ∇f = 0 ke Uji Turunan Kedua (D dan f_xx) atau uji tanda Δf; (2) tolak kesimpulan ekstrem jika D &lt; 0; (3) lakukan uji lanjutan jika D = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memiliki ∇f(0, 0) = (0, 0), tetapi D = −4 &lt; 0 membuktikan (0, 0) adalah titik pelana, bukan ekstrem. Latihan: uji titik kritis f(x, y) = x² + 3y² − 6x di (3, 0) untuk memastikan apakah benar ekstrem. Kunci: f_xx = 2, f_xy = 0, f_yy = 6 memberi D = 12 &gt; 0 dan f_xx = 2 &gt; 0, sehingga (3, 0) benar minimum lokal bernilai −9.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang titik kritisnya membentuk kurva; seluruh contoh memiliki titik kritis terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan uji turunan kedua Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Kesalahan tanda D = f_xx f_yy − (f_xy)² atau menukar syarat D &gt; 0 dan D &lt; 0 membalikkan kesimpulan pelana dan ekstrem: (1) ingat rumus baku D = f_xx f_yy − (f_xy)² (tanda kurang di suku campuran); (2) D &lt; 0 selalu berarti pelana; (3) untuk D &gt; 0, f_xx &gt; 0 berarti minimum dan f_xx &lt; 0 berarti maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² + xy di (0, 0) memiliki f_xx = 2, f_yy = 2, f_xy = 1 sehingga D = 2(2) − 1² = 3 &gt; 0 dan f_xx = 2 &gt; 0 (minimum lokal). Latihan: hitung determinan Hessian f(x, y) = 2x² + 5xy + 2y² di (0, 0) dan tentukan jenisnya. Kunci: f_xx = 4, f_xy = 5, f_yy = 4, sehingga D = 4(4) − 5² = 16 − 25 = −9 &lt; 0, yang berarti (0, 0) adalah titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas matriks Hessian dengan suku silang yang berbeda; determinan tetap dihitung dengan rumus yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan Hessian Bab 4. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Mengabaikan batas daerah tertutup membuat ekstrem global yang terletak di tepi domain terlewatkan: (1) selalu pisahkan pencarian menjadi titik kritis interior dan batas ∂D; (2) meskipun tidak ada titik kritis interior, ekstrem global tetap ada pada domain tertutup-terbatas; (3) bandingkan seluruh kandidat batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 3x + y pada cakram x² + y² ≤ 10 tidak memiliki titik kritis interior, namun mencapai maksimum global 10 di (3, 1) dan minimum global −10 di (−3, −1) pada batas. Latihan: tentukan nilai maksimum global f(x, y) = x + 2y pada persegi 0 ≤ x ≤ 3, 0 ≤ y ≤ 2. Kunci: karena ∇f = (1, 2) ≠ (0, 0), tidak ada titik kritis interior; evaluasi sudut batas memberi f(3, 2) = 7 sebagai maksimum global (bukan tidak ada).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas yang terdiri atas beberapa ruas; pemeriksaan batas dilakukan satu ruas demi satu ruas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai domain tertutup Bab 6 dan ekstrem global Bab 1. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7.</p>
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
  <p>Menerapkan ∇f = λ ∇g tanpa mengecek ∇g ≠ (0, 0) dapat melewatkan titik optimum sejati di titik singular kendala: (1) sebelum membagi atau menyamakan gradien, selesaikan ∇g = (0, 0) bersama g = c; (2) uji nilai f pada titik singular kendala; (3) gabungkan hasilnya dengan kandidat Lagrange biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala g(x, y) = x² = 0 memiliki ∇g = (2x, 0) = (0, 0) di seluruh garis x = 0, sehingga optimasi pada kendala itu diselesaikan langsung dengan substitusi x = 0 tanpa pengali λ. Latihan: periksa kendala g(x, y) = (x − 2)² + (y + 1)² = 0 untuk f(x, y) = 4x − 3y. Kunci: ∇g = (2(x − 2), 2(y + 1)) = (0, 0) tepat di satu-satunya titik layak (2, −1), sehingga optimumnya langsung f(2, −1) = 4(2) − 3(−1) = 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala singular berbentuk kurva; contoh dibatasi pada kendala yang menyusut menjadi titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kasus khusus Bab 11 dan pengali Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Hasil kalkulus satu peubah dari metode substitusi harus selalu disaring terhadap batas domain kendala: (1) turunkan interval sah peubah bebas dari syarat kendala (seperti x, y ≥ 0); (2) tolak titik stasioner yang jatuh di luar interval sah; (3) periksa titik ujung interval sebagai pengganti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kendala x + y = 4 dengan 0 ≤ x ≤ 4, kandidat x = 5 ditolak karena menghasilkan y = −1 di luar batas domain. Latihan: pada fungsi h(x) = x³ − 12x yang berasal dari substitusi kendala 0 ≤ x ≤ 3, tentukan titik kritis mana yang sah dan mana yang ditolak. Kunci: h'(x) = 3x² − 12 = 0 memberi x = 2 dan x = −2; x = −2 ditolak karena di luar [0, 3], sehingga hanya x = 2 bersama ujung x = 0 dan x = 3 yang diperiksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala berlapis; pemeriksaan dibatasi pada satu kendala dan batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai substitusi Bab 7 dan batas Bab 6. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
    <li>Contoh pengali 4 dengan nilai fungsi 12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengali menyatakan kepekaan nilai optimum terhadap kendalanya, bukan nilai fungsi pada kandidat. Kedua besaran itu memiliki satuan dan tafsir yang berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pengali λ bukan nilai optimum fungsi f*, melainkan laju perubahan nilai optimum terhadap konstanta kendala c (df*/dc): (1) pisahkan nilai f(x*, y*) dari λ; (2) periksa satuan keduanya agar tidak tertukar; (3) gunakan λ hanya untuk menaksir sensitivitas Δf* ≈ λ Δc.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = 2x² + y² dengan kendala 2x + y = 6 (kandidat (2, 2), nilai f = 12, pengali λ = 4), nilai optimumnya 12 sedangkan laju kepekaan kendalanya 4. Latihan: tafsirkan kedua angka (nilai 12 dan λ = 4) jika ruas kanan kendala naik dari 6 menjadi 6,2. Kunci: nilai fungsi tetap 12 pada kendala lama, sedangkan λ = 4 menaksir bahwa kenaikan kendala Δc = 0,2 akan menaikkan nilai optimum sekitar 4(0,2) = 0,8 menjadi ≈ 12,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tafsir satuan pengali pada masalah terapan; tafsir dibatasi pada kepekaan nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir pengali Bab 8 dan Bab 10. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Memeriksa kelengkungan pada satu arah saja (misalnya hanya sumbu x) dapat mengaburkan titik pelana sebagai minimum: (1) selalu uji dua arah atau determinan Hessian D; (2) jika penampang x membuka ke atas, periksa juga penampang y atau arah diagonal; (3) titik minimum sejati harus naik di semua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² tampak cekung ke atas pada sumbu x (z = x²), padahal turun pada sumbu y (z = −y²) sehingga berupa pelana. Latihan: periksa f(x, y) = x² − 4y² pada arah (1, 0) dan (0, 1) di sekitar (0, 0). Kunci: f(0, 0) = 0; pada arah x, f(0,5; 0) = 0,25 &gt; 0 (naik), tetapi pada arah y, f(0; 0,5) = −1 &lt; 0 (turun), sehingga (0, 0) adalah titik pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah miring selain arah sumbu; pemeriksaan dibatasi pada dua arah sumbu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai F dan menutup rangkaian kesalahan umum. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
  <p>Penelusuran langsung (∇f = 0 dan Hessian) dipakai jika masalah tidak memiliki kendala atau berada di interior domain terbuka: (1) pastikan tidak ada persamaan kendala g = c; (2) selesaikan ∇f = (0, 0); (3) klasifikasikan dengan Uji Turunan Kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 4x tidak berkendala memiliki ∇f = (2x − 4, 2y) = (0, 0) → (2, 0) dengan D = 4 &gt; 0, f_xx = 2 &gt; 0 (minimum global −4). Latihan: tentukan metode dan titik optimum f(x, y) = x² + y² + 6y − 1 tanpa kendala. Kunci: gunakan penelusuran langsung: ∇f = (2x, 2y + 6) = (0, 0) memberi (0, −3); D = 4 &gt; 0 dan f_xx = 2 &gt; 0 menghasilkan minimum global f(0, −3) = −10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah tanpa kendala dengan banyak titik kritis; contoh dibatasi pada satu titik kritis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan ekstrem global Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Substitusi dipilih jika satu peubah mudah diisolasi secara eksplisit dari kendala tunggal (terutama kendala linear): (1) nyatakan y = φ(x) tanpa akar bercabang; (2) substitusikan ke f untuk memperoleh fungsi satu peubah h(x); (3) optimalkan h(x) pada interval domain yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = xy dengan kendala y = 6 − x, substitusi memberi h(x) = 6x − x² dengan h'(x) = 6 − 2x = 0 di x = 3 → maksimum 9 di (3, 3). Latihan: substitusikan kendala y = 10 − 2x pada f(x, y) = xy (x, y ≥ 0) dan tentukan maksimumnya. Kunci: h(x) = x(10 − 2x) = 10x − 2x² pada 0 ≤ x ≤ 5; h'(x) = 10 − 4x = 0 memberi x = 2,5, y = 5, dengan nilai maksimum h(2,5) = 12,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala yang menghasilkan dua cabang; kasus itu diselesaikan dengan Lagrange.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai metode substitusi Bab 7. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Pengali Lagrange dipilih jika kendala berbentuk persamaan implisit taklinear, simetris, atau berjumlah dua/lebih: (1) periksa apakah isolasi peubah menghasilkan akar kuadrat atau pecahan rumit; (2) jika ya, susun ∇f = λ ∇g; (3) manfaatkan simetri gradien untuk mengeliminasi λ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala x² + y² = 8 untuk f(x, y) = x + y diselesaikan mulus oleh Lagrange: 1 = 2λx dan 1 = 2λy → x = y → 2x² = 8 → (±2, ±2) dengan maksimum 4 dan minimum −4. Latihan: pilih metode dan selesaikan optimasi f(x, y) = xy pada kendala x² + y² = 50. Kunci: pilih metode Pengali Lagrange karena kendala lingkaran implisit; y = 2λx dan x = 2λy memberi x² = y² → 2x² = 50 → x = ±5, y = ±5, sehingga maksimum 25 di (5, 5), (−5, −5) dan minimum −25 di (5, −5), (−5, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada bentuk kendalanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali Lagrange Bab 8 dan Bab 9. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Peta keputusan menentukan alur pemilihan metode dalam tiga cabang: (1) tanpa kendala (domain terbuka) → ∇f = 0 + Hessian; (2) domain tertutup-terbatas → interior (∇f = 0) + batas (substitusi/Lagrange) + sudut; (3) kendala persamaan: linear sederhana → substitusi, implisit/simetris/majemuk → Pengali Lagrange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanpa kendala masuk cabang 1; satu kendala linear masuk cabang substitusi; dua kendala di ℝ³ masuk cabang Pengali Lagrange dua pengali. Latihan: tentukan cabang peta keputusan dan titik kandidat untuk f(x, y) = 2x + y pada kendala lingkaran x² + y² = 20. Kunci: satu kendala implisit lingkaran → pilih cabang Pengali Lagrange; sistem 2 = 2λx dan 1 = 2λy memberi x = 2y → 5y² = 20 → y = ±2, x = ±4, sehingga maksimum 10 di (4, 2) dan minimum −10 di (−4, −2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah dengan kendala pertidaksamaan; bentuk itu diperiksa dengan batas daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan peta keputusan Buku 01 Bab 1. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7–14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7–4.8.</p>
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
    <li>Contoh f(x, y) = 2x² + y² pada kendala x + y = 3</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagian masalah dapat diselesaikan dengan substitusi maupun Lagrange, dan kedua cara memberi kandidat yang sama. Perbandingan itu dipakai sebagai pemeriksa hasil, bukan sebagai keharusan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Banyak masalah dengan satu kendala linear dapat diselesaikan dengan substitusi maupun Lagrange dan wajib memberi titik optimum sama: (1) selesaikan lewat substitusi y = φ(x); (2) selesaikan ulang lewat ∇f = λ ∇g; (3) gunakan kesamaan hasil sebagai verifikasi silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2x² + y² pada kendala x + y = 3 memberi (1, 2) bernilai 6 lewat substitusi h(x) = 2x² + (3 − x)² (h'(x) = 6x − 6 = 0) maupun Lagrange (4x = λ, 2y = λ → y = 2x). Latihan: bandingkan cara substitusi dan Lagrange untuk memaksimumkan f(x, y) = xy pada kendala x + y = 14. Kunci: substitusi h(x) = x(14 − x) memberi h'(x) = 14 − 2x = 0 → (7, 7); Lagrange y = λ, x = λ memberi x = y → (7, 7); keduanya menghasilkan maksimum sama yaitu 49.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah yang hanya dapat diselesaikan satu cara; contoh dibatasi pada masalah sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta menutup peta keputusan. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Protokol latihan optimasi tanpa kendala: (1) hitung f_x = 0 dan f_y = 0; (2) hitung f_xx, f_xy, f_yy dan determinan D; (3) klasifikasikan setiap titik kritis dan hitung nilai f(x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² − 6x + 4y memberi titik kritis (3, −2) dengan D = 4 &gt; 0, f_xx = 2 &gt; 0 (minimum lokal −13). Latihan: tentukan titik kritis, determinan Hessian, dan jenisnya untuk f(x, y) = x² + 4y² − 2x − 8y. Kunci: ∇f = (2x − 2, 8y − 8) = (0, 0) memberi (1, 1); H = [[2, 0], [0, 8]] dengan D = 16 &gt; 0 dan f_xx = 2 &gt; 0, jadi (1, 1) adalah minimum lokal dengan nilai f(1, 1) = 1 + 4 − 2 − 8 = −5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan titik kritis berderet; latihan dibatasi pada titik kritis terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kondisi kritis Bab 3 dan uji Hessian Bab 4. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
  <p>Protokol latihan ekstrem pada daerah tertutup persegi panjang a ≤ x ≤ b, c ≤ y ≤ d: (1) uji interior dengan ∇f = 0; (2) uji keempat sisi batas dengan substitusi konstan; (3) uji keempat titik sudut lalu pilih maksimum dan minimum global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy pada persegi 0 ≤ x ≤ 2, 0 ≤ y ≤ 2 mencapai maksimum 4 di sudut (2, 2) dan minimum 0 pada kedua sisi x = 0 dan y = 0. Latihan: tentukan maksimum dan minimum global f(x, y) = xy − 2x pada persegi panjang 0 ≤ x ≤ 3 dan 0 ≤ y ≤ 3. Kunci: ∇f = (y − 2, x) = (0, 0) memberi titik batas (0, 2) bernilai 0 (tidak ada titik kritis interior ketat); evaluasi keempat sudut: f(0, 0) = 0, f(3, 0) = −6, f(0, 3) = 0, f(3, 3) = 3; pada tepi x = 3 nilainya 3y − 6 monoton; maka maksimum global 3 di (3, 3) dan minimum global −6 di (3, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas daerah dengan batas lengkung; latihan dibatasi pada persegi dan segitiga.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai domain tertutup Bab 6 dan Subbab A. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
  <p>Protokol latihan optimasi dengan substitusi: (1) nyatakan peubah terikat dari kendala linear; (2) bentuk fungsi satu peubah h(x) dan domainnya; (3) cari h'(x) = 0, uji h''(x), dan hitung nilai optimumnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy dengan kendala x + y = 12 menjadi h(x) = 12x − x² dengan maksimum 36 di (6, 6). Latihan: tentukan nilai maksimum f(x, y) = 3xy dengan kendala x + y = 12 (x, y ≥ 0). Kunci: y = 12 − x memberi h(x) = 3x(12 − x) = 36x − 3x² pada [0, 12]; h'(x) = 36 − 6x = 0 → x = 6, y = 6, dengan nilai maksimum 3(6)(6) = 108.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kendala berbentuk akar; latihan dibatasi pada kendala linear.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai metode substitusi Bab 7. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Protokol latihan optimasi dengan Pengali Lagrange: (1) susun ∇f = λ ∇g bersama g = c; (2) eliminasi λ dan selesaikan semua kandidat (termasuk tanda ± bila ada); (3) evaluasi f di setiap kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dengan kendala xy = 8 memberi 2x = λy dan 2y = λx → x² = y² → x = y = ±2√2 dengan minimum 16. Latihan: tentukan nilai minimum f(x, y) = x + y untuk x, y &gt; 0 dengan kendala xy = 4. Kunci: 1 = λy dan 1 = λx memberi x = y; substitusi ke x² = 4 (x &gt; 0) menghasilkan x = 2, y = 2, dengan nilai minimum f(2, 2) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kandidat dengan koordinat negatif secara rinci; pemeriksaan tanda diserahkan pada latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai pengali satu kendala Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Protokol latihan campuran memilih metode paling ringkas sebelum menghitung: (1) identifikasi jenis kendala; (2) gunakan substitusi untuk kendala linear eksplisit dan Lagrange untuk kendala implisit/kuadratik; (3) selesaikan dan periksa kecocokan dengan kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy pada x + y = 16 diselesaikan cepat dengan substitusi (maksimum 64 di (8, 8)), sedangkan f(x, y) = x² + y² pada xy = 9 memakai Lagrange (minimum 18 di (±3, ±3)). Latihan: pilih metode yang tepat dan selesaikan maksimisasi f(x, y) = x + 2y pada kendala lingkaran x² + y² = 5. Kunci: pilih Pengali Lagrange karena kendala lingkaran implisit; 1 = 2λx dan 2 = 2λy memberi y = 2x → x² + 4x² = 5 → x = ±1, y = ±2, sehingga maksimum global 5 di (1, 2) dan minimum global −5 di (−1, −2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas masalah yang lebih baik diselesaikan secara numerik; seluruh latihan dapat diselesaikan eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai peta keputusan Bab 17 dan Subbab B sampai D. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Protokol pemeriksaan hasil akhir optimasi berkendala: (1) uji apakah titik jawaban memenuhi g(x₀, y₀) = c; (2) uji apakah gradien sejajar (∇f(P₀) = λ ∇g(P₀)); (3) bandingkan f(P₀) dengan satu titik layak lain pada kendala yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jawaban (3, 3) untuk memaksimumkan f(x, y) = xy pada x + y = 6 memenuhi 3 + 3 = 6, memiliki ∇f(3, 3) = (3, 3) = 3(1, 1), dan bernilai 9 &gt; f(2, 4) = 8. Latihan: periksa apakah titik (1, 4) merupakan kandidat maksimum untuk f(x, y) = xy pada kendala x + y = 6. Kunci: gagal pada pemeriksaan pertama karena 1 + 4 = 5 ≠ 6, dan meskipun diubah ke (2, 4) agar memenuhi kendala, ∇f(2, 4) = (4, 2) tidak sejajar ∇g = (1, 1) sehingga bukan kandidat optimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan dengan bantuan perangkat lunak; pemeriksaan dilakukan secara manual.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian latihan terpadu. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Alur terpadu gagasan optimasi: (1) mulai dari sifat ekstrem lokal pada lingkungan terbuka; (2) perluas ke ekstrem global dengan Teorema Nilai Ekstrem pada domain tertutup dan terbatas; (3) lengkapi dengan optimasi berkendala ketika domain berupa kurva atau permukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 4y² pada cakram tertutup x² + 4y² ≤ 16 memiliki minimum lokal sekaligus global 0 di (0, 0) dan maksimum global 16 di seluruh elips batas. Latihan: tentukan minimum dan maksimum global f(x, y) = 2x² + 2y² pada cakram x² + y² ≤ 9. Kunci: titik kritis interior (0, 0) memberi minimum global 0; pada batas lingkaran x² + y² = 9 nilainya konstan 2(9) = 18 sebagai maksimum global.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang bukti keberadaan ekstrem; tinjauan dibatasi pada penggunaan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau ekstrem global Bab 1 dan domain tertutup Bab 6. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7.</p>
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
    <li>Contoh f(x, y) = x² + 9y² − 6x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gradien nol hanya menghasilkan kandidat, sedangkan jenisnya ditentukan matriks Hessian. Kedua alat itu dipakai berurutan dan tidak dapat saling menggantikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peran berpasangan gradien dan Hessian dalam optimasi bebas: (1) ∇f = (0, 0) menyaring calon titik stasioner; (2) Hessian H dan determinan D = f_xx f_yy − (f_xy)² mengklasifikasikan calon menjadi minimum, maksimum, atau pelana; (3) bila D = 0, uji tanda Δf di sekitar titik mengambil alih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 9y² − 6x memiliki ∇f = (2x − 6, 18y) = (0, 0) → (3, 0) dengan D = 2(18) = 36 &gt; 0 dan f_xx = 2 &gt; 0, sehingga minimum lokal bernilai −9. Latihan: tentukan titik kritis, D, dan nilai minimum f(x, y) = x² + y² − 4y + 7. Kunci: ∇f = (2x, 2y − 4) = (0, 0) memberi (0, 2); D = 2(2) − 0 = 4 &gt; 0 dan f_xx = 2 &gt; 0, sehingga (0, 2) minimum global dengan nilai 0 + 4 − 8 + 7 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas Hessian untuk fungsi tiga peubah; tinjauan dibatasi pada dua peubah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau kondisi kritis Bab 3 dan matriks Hessian Bab 4. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7.</p>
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
    <li>Contoh f(x, y) = 2x + 3y pada elips 2x² + 3y² = 15</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala mengurangi arah gerak yang tersedia, sehingga syarat optimum berubah dari gradien nol menjadi gradien yang sejajar dengan gradien kendala.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Peran berpasangan kendala dan pengali Lagrange: (1) persamaan kendala g = c (dan h = c₂) membatasi ruang pencarian ke himpunan layak; (2) kondisi ∇f = λ ∇g mencari titik singgung kurva tingkat f dengan kendala; (3) pengali λ menakar kepekaan nilai optimum terhadap pelonggaran kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksimumkan f(x, y) = 2x + 3y pada elips 2x² + 3y² = 15 memberi 2 = 4λx dan 3 = 6λy → x = y; substitusi ke 5x² = 15 memberi (±√3, ±√3) dengan maksimum 5√3 dan minimum −5√3. Latihan: tentukan kandidat dan nilai ekstrem f(x, y) = x − y pada lingkaran x² + y² = 8. Kunci: 1 = 2λx dan −1 = 2λy memberi y = −x; substitusi ke 2x² = 8 menghasilkan (2, −2) dengan nilai maksimum 4 dan (−2, 2) dengan nilai minimum −4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak mengulang penurunan metode pengali; tinjauan dibatasi pada penempatan gagasannya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau pengali satu kendala Bab 8 dan tafsir geometrisnya Bab 10. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Tiga pertanyaan pemeriksa wajib sebelum menutup jawaban optimasi: (1) apakah kandidat memenuhi kendala dan syarat domain; (2) apakah syarat stasioner (∇f = 0 atau ∇f = λ ∇g) dan syarat tepi/singular sudah diperiksa; (3) apakah nilai optimum sudah diuji terhadap minimal satu titik layak pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi (1, 2) untuk meminimalkan f(x, y) = x² + y² pada kendala x + 2y = 5 lolos ketiga uji: memenuhi 1 + 4 = 5, ∇f(1, 2) = (2, 4) = 2(1, 2) = 2∇g, dan nilai 5 &lt; f(5, 0) = 25. Latihan: periksa apakah titik (1, 3) pada kendala x + y = 4 memenuhi syarat sebagai minimum f(x, y) = x² + y². Kunci: memenuhi kendala 1 + 3 = 4, namun gagal uji gradien karena ∇f(1, 3) = (2, 6) tidak sejajar ∇g = (1, 1) dan f(1, 3) = 10 &gt; f(2, 2) = 8, sehingga (1, 3) bukan titik minimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menyusun daftar periksa baku untuk semua jenis masalah; pertanyaannya disesuaikan dengan bentuk kendalanya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau kesalahan umum Bab 16 dan latihan terpadu Bab 18. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.7–14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7–4.8.</p>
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
  <p>Peta ringkas seluruh buku menghubungkan 4 tipe masalah utama: (1) tanpa kendala → Bab 1–5; (2) domain tertutup → Bab 6; (3) satu kendala → Bab 7–8 &amp; 10–13; (4) dua kendala, tiga peubah, serta pengantar numerik → Bab 9, 14–15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: masalah tanpa kendala berada di awal alur (Bab 3–4), masalah domain tertutup di tengah (Bab 6), dan masalah dua kendala tiga peubah di bagian lanjut (Bab 9 &amp; 14). Latihan: petakan masalah maksimisasi utilitas U(x, y) = xy dengan anggaran 4x + 6y = 120 (Bab 12) ke dalam alur peta buku beserta metodenya. Kunci: termasuk tipe masalah satu kendala linear (jalur Bab 7 substitusi atau Bab 8 &amp; 12 Pengali Lagrange), diselesaikan dengan ∇U = λ ∇g untuk memperoleh (15, 10) bernilai 150 dan λ = 2,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kaitan dengan buku lain selain penunjukan batasnya; peta dibatasi pada isi buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini meninjau Bab 17 dan menutup rangkaian tinjauan. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.7–4.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.7–10.8.</p>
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
  <p>Perumusan studi kasus anggaran dua komoditas x, y ≥ 0: (1) tetapkan fungsi sasaran U(x, y); (2) nyatakan kendala anggaran p_x x + p_y y = B; (3) pastikan himpunan layak takkosong dan gradien kendala (p_x, p_y) ≠ (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: anggaran 3x + 5y = 60 dengan manfaat U(x, y) = xy dirumuskan sebagai maksimisasi xy berkendala 3x + 5y = 60 pada x, y ≥ 0. Latihan: rumuskan masalah maksimisasi manfaat U(x, y) = x²y dengan kendala anggaran 2x + 4y = 40 (x, y ≥ 0) beserta tiga persamaan Lagrangenya. Kunci: maksimalkan U(x, y) = x²y dengan kendala 2x + 4y = 40; sistem Lagrange-nya adalah 2xy = 2λ, x² = 4λ, dan 2x + 4y = 40 (memberi x = 4y → 12y = 40 → y = 10/3, x = 40/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan harga; seluruh kasus memakai harga tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aplikasi ekonomi Bab 12 dan kendala Bab 8. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8.</p>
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
  <p>Penyelesaian dan verifikasi kandidat studi kasus anggaran: (1) eliminasi λ dari U_x/p_x = U_y/p_y; (2) substitusikan ke kendala anggaran untuk memperoleh (x*, y*); (3) uji titik ujung anggaran (B/p_x, 0) dan (0, B/p_y) serta satu titik dalam pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U(x, y) = xy dengan 3x + 5y = 60 memberi y/3 = x/5 → 3x = 5y; substitusi ke 5y + 5y = 60 menghasilkan (10, 6) dengan U = 60 (dibandingkan ujung bernilai 0). Latihan: selesaikan dan periksa kandidat untuk U(x, y) = xy dengan anggaran 2x + 2y = 40 (x, y ≥ 0). Kunci: y/2 = x/2 → x = y; substitusi ke 2x + 2x = 40 memberi (10, 10) dengan U(10, 10) = 100, lebih besar daripada ujung (20, 0) dan (0, 20) yang bernilai 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kandidat di batas anggaran berupa titik sudut; bentuk itu hanya disinggung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penyelesaian Lagrange Bab 12. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Tafsir pengali λ pada studi kasus anggaran: (1) hitung λ = U_x/p_x di (x*, y*); (2) nyatakan bahwa setiap tambahan 1 satuan anggaran menaikkan manfaat optimum sekitar λ; (3) verifikasi taksiran dengan menghitung perubahan eksak pada kenaikan anggaran kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U(x, y) = xy dengan 3x + 5y = 60 di (10, 6), λ = 6/3 = 2, sehingga tambahan 1 satuan anggaran menaikkan manfaat sekitar 2. Latihan: pada kasus dengan λ = 1,5, taksir kenaikan manfaat jika anggaran ditambah sebesar 4 satuan. Kunci: ΔU* ≈ λ ΔB = 1,5(4) = 6 satuan manfaat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perubahan selera konsumen; tafsir dibatasi pada kepekaan terhadap anggaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir pengali Bab 12 dan tinjauan Bab 19. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Penambahan kendala kuota x + y = Q pada masalah dua peubah mempersempit himpunan layak: (1) periksa perpotongan garis anggaran dan garis kuota; (2) jika kedua garis berpotongan di satu titik unik (∇g dan ∇h taksejajar), titik potong itu langsung menjadi kandidat tunggal; (3) periksa apakah kandidat memenuhi x, y ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kendala 3x + 5y = 60 dan kuota x + y = 16 berpotongan tunggal di (10, 6) dengan U = 60. Latihan: tentukan titik potong kendala anggaran 2x + 4y = 40 dan kuota x + y = 12 serta hitung nilai U(x, y) = xy di titik tersebut. Kunci: kurangi 2x + 4y = 40 dengan 2(x + y = 12) memberi 2y = 16 → y = 8 dan x = 4; titik potong tunggal (4, 8) memenuhi x, y ≥ 0 dan memberi U(4, 8) = 32.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kuota yang berupa pertidaksamaan; bentuk itu diperiksa dengan membandingkan batasnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai dua kendala Bab 9 dan Subbab B. Sumber: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8; Pembanding: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8.</p>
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
  <p>Jika kendala kuota berbentuk pertidaksamaan x + y ≤ Q_max sudah dipenuhi secara longgar oleh solusi optimum anggaran (x* + y* &lt; Q_max), kuota tidak mengikat: (1) cek apakah kandidat optimum anggaran memenuhi x* + y* &lt; Q_max; (2) jika ya, pengali kuota μ = 0; (3) jika tidak (x* + y* &gt; Q_max), kuota aktif dan harus ikut diselesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada U(x, y) = xy dengan 3x + 5y = 60, solusi (10, 6) memiliki 10 + 6 = 16 &lt; 30, sehingga kuota x + y ≤ 30 tidak membatasi dan pengali kuotanya 0. Latihan: periksa apakah kuota x + y ≤ 12 membatasi kasus anggaran 3x + 5y = 60 (kandidat anggaran (10, 6)). Kunci: karena 10 + 6 = 16 &gt; 12, kandidat (10, 6) melanggar kuota; kuota x + y ≤ 12 bersifat membatasi (aktif), sehingga titik optimum bergeser ke batas x + y = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kuota yang berubah sepanjang waktu; kuota dianggap tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan menutup rangkaian studi kasus. Sumber: Strang &amp; Herman, <em>Calculus Volume 3</em>, OpenStax (2016), §4.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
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
  <p>Laporan akhir studi kasus menyajikan ringkasan terstruktur dan pemeriksaan silang: (1) tuliskan kandidat (x*, y*), nilai sasaran optimum f*, dan pengali λ (serta μ bila ada); (2) verifikasi substitusi ke semua kendala; (3) konfirmasi nilai optimum mengungguli minimal satu titik layak pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan kasus U(x, y) = xy dengan 3x + 5y = 60 memuat kandidat (10, 6), manfaat maksimum 60, pengali λ = 2, cek 3(10) + 5(6) = 60, serta pembanding U(5, 9) = 45 &lt; 60. Latihan: susun poin laporan untuk kasus Subbab D (U(x, y) = xy dengan 2x + 4y = 40 dan x + y = 12). Kunci: kandidat tunggal (4, 8), nilai manfaat U(4, 8) = 32, cek kendala 2(4) + 4(8) = 40 dan 4 + 8 = 12 (keduanya terpenuhi).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan teknis; susunan laporan dibatasi pada empat bagian itu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tinjauan Bab 19 dan seluruh bab sebelumnya. Sumber: Boelkins, Austin, &amp; Schlicker, <em>Active Calculus: Multivariable</em> (2018), §10.8; Pembanding: Stewart, Clegg, &amp; Watson, <em>Calculus: Early Transcendentals</em> 9e, Cengage (2021), §14.8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan nilai optimum tanpa tafsir, sehingga hasilnya tidak dapat dipakai mengambil keputusan.</p>

  </details>

</details>
