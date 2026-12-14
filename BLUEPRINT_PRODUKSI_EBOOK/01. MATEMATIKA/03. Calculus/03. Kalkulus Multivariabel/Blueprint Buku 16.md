<h1>Turunan Parsial dan Diferensial Total</h1>

<p><strong>Catatan:</strong> Batas: turunan parsial, diferensial total, dan rantai multivariabel; gradien serta turunan berarah menjadi milik Buku 17, optimasi menjadi milik Buku 18, integral lipat menjadi milik Buku 19.</p>

<h2>Daftar Bab Buku 16</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membangun turunan peubah majemuk dari batas dan kekontinuan fungsi dua peubah sampai studi kasus perubahan sistem: batas serta kekontinuan, definisi turunan parsial sebagai laju sesaat, aturan dasar, pangkat variabel, turunan orde dua dan kekomutannya, contoh ketakterturunan, diferensial total, propagasi galat, aturan rantai, turunan implisit, laju pada sistem terbatas, perluasan ke tiga peubah, keterdiferensialan penuh, aplikasi model, kesalahan umum, peta alat, latihan terpadu, persiapan optimasi, pembacaan laju pada model, tinjauan terpadu, serta studi kasus perubahan sistem.</p>

<details>
<summary><h2>Bab 1: Batas, Kekontinuan, dan Keteraturan Fungsi Dua Peubah</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti epsilon-delta secara formal dan tanpa turunan parsial; pembuktian keberadaan batas memakai pembatas radial yang berlaku seragam terhadap sudut.</p>

<p><strong>Catatan:</strong> Bab ini menguji batas dan kekontinuan fungsi dua peubah. Pendekatan dua jalur dipakai untuk menolak klaim batas, sedangkan penerimaan batas memerlukan estimasi yang berlaku pada seluruh jalur pendekatan.</p>

  <details>
  <summary><h3>A. Batas fungsi dua peubah dan arti pendekatan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsep limit dua peubah sebagai pendekatan dari segala arah sekaligus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti batas fungsi dua peubah di satu titik, lalu membedakannya dari batas fungsi satu peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendekatan dari segala arah pada bidang</li>
    <li>Nilai batas tidak bergantung pada jalur</li>
    <li>Contoh batas (x² − y²)/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas fungsi dua peubah di satu titik adalah nilai yang didekati fungsi itu ketika titik masukannya mendekati titik tersebut dari segala arah. Nilai batas harus sama untuk seluruh jalur pendekatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>lim_{(x,y)-&gt;(a,b)} f(x, y) = L berarti untuk setiap ε &gt; 0 ada δ &gt; 0 sehingga 0 &lt; √((x−a)² + (y−b)²) &lt; δ menjamin |f(x, y) − L| &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x² − y²)/(x² + y²) menuju 1 sepanjang y = 0 dan −1 sepanjang x = 0 di (0, 0), sehingga limit tidak ada. Latihan: uji f(x, y) = (2x² − y²)/(x² + y²) di (0, 0) lewat y = 0 dan x = 0. Kunci: sepanjang y = 0 nilai 2, sepanjang x = 0 nilai −1, jadi limit tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai definisi epsilon-delta secara penuh; definisi itu hanya disebut sebagai dasar penerimaan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai domain Bab 4 Buku 15 dan batas fungsi satu peubah Buku 01 Bab 12. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan batas dari satu jalur saja, padahal jalur lain dapat memberi nilai berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Menolak klaim batas dengan dua jalur</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penolakan limit dua peubah melalui dua jalur berbeda yang memberi nilai berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim batas dengan menyusun dua jalur yang memberi nilai berbeda, lalu menuliskan kesimpulannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dua jalur sederhana</li>
    <li>Dua nilai berbeda sebagai penolakan</li>
    <li>Contoh xy/(x² + y²) sepanjang y = x dan y = 2x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim bahwa batas bernilai tertentu ditolak dengan menemukan dua jalur yang memberi nilai berbeda. Dua jalur sudah cukup, karena satu jalur menyimpang membatalkan nilai batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji jalur: pilih dua kurva y = mx atau y = kx² menuju (a, b); jika lim f sepanjang dua jalur menghasilkan L₁ ≠ L₂, maka limit tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) menuju ½ sepanjang y = x dan ⅖ sepanjang y = 2x di (0, 0), jadi limit tidak ada. Latihan: tolak limit g(x, y) = x²/(x² + y²) di (0, 0) lewat y = 0 dan x = 0. Kunci: sepanjang y = 0 nilai 1, sepanjang x = 0 nilai 0 (1 ≠ 0), limit tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jalur spiral; jalur lurus dan parabola sudah cukup untuk seluruh contoh penolakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan substitusi Bab 2 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua jalur yang sebenarnya sama, sehingga kedua nilai pasti sama dan penolakan gagal.</p>

  </details>

  <details>
  <summary><h3>C. Menerima batas dengan pembatas radial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pembuktian limit dua peubah menggunakan batas radial r = √(x² + y²) → 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerima batas dengan pembatas radial yang berlaku seragam terhadap sudut, lalu menuliskan alasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan koordinat kutub x = r cos θ dan y = r sin θ</li>
    <li>Pembatas yang tidak bergantung pada θ</li>
    <li>Contoh batas x³/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas diterima bila fungsi dapat dibatasi oleh besaran yang menuju nol dan batas itu berlaku untuk semua sudut. Pembatas yang masih memuat θ belum cukup, karena nilainya dapat berbeda menurut arah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi polar x = r cos θ, y = r sin θ atau pertidaksamaan |x| ≤ r, |y| ≤ r; jika |f(x, y) − L| ≤ C·rⁿ (n ≥ 1), maka lim_{(x,y)-&gt;(0,0)} f(x, y) = L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³/(x² + y²) memenuhi |f| = r|cos³θ| ≤ r → 0 saat r → 0, jadi limitnya 0. Latihan: tunjukkan limit g(x, y) = x²y/(x² + y²) di (0, 0). Kunci: |g| = r|cos²θ sin θ| ≤ r → 0, sehingga limitnya 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti epsilon-delta; pembatas radial dipakai sebagai bukti praktis yang berlaku seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan koordinat kutub Buku 07. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima batas dari pembatas yang masih memuat θ, padahal pembatas itu belum tentu berlaku seragam.</p>

  </details>

  <details>
  <summary><h3>D. Kekontinuan fungsi dua peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa tiga syarat kekontinuan fungsi dua peubah di titik (a, b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekontinuan fungsi dua peubah di satu titik, lalu menentukan jenis ketakkontinuan yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga syarat kekontinuan di titik (a, b)</li>
    <li>Pemeriksaan penyebut nol dan ketiadaan limit</li>
    <li>Contoh (x² − 2y²)/(x² + y²) yang tak kontinu di (0, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dua peubah kontinu di satu titik bila nilainya terdefinisi, batasnya ada, dan keduanya sama. Bila salah satu syarat gagal, fungsi itu tak kontinu di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat kontinu di (a, b): (1) f(a, b) terdefinisi, (2) lim_{(x,y)-&gt;(a,b)} f(x, y) ada, (3) lim_{(x,y)-&gt;(a,b)} f(x, y) = f(a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x² − 2y²)/(x² + y²) tak kontinu di (0, 0) karena tak terdefinisi dan limit lewat y = 0 (1) ≠ x = 0 (−2). Latihan: periksa kekontinuan h(x, y) = (x² + y²)/(x − y) di (1, 1). Kunci: penyebut nol di (1, 1) sehingga tak terdefinisi dan tak kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan seragam; pembahasan dibatasi pada kekontinuan di satu titik dan pada daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan kekontinuan fungsi satu peubah Buku 01 Bab 12. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa nilai fungsi saja lalu menyimpulkan kontinu, padahal batasnya belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kekontinuan pada daerah dan penutupan celah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perluasan kontinu fungsi dua peubah dengan menutup celah titik tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan daerah kekontinuan sebuah fungsi dua peubah, lalu menjelaskan cara menutup celah ketakkontinuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daerah kekontinuan sebagai domain tanpa titik bermasalah</li>
    <li>Penetapan nilai di titik celah agar kontinu</li>
    <li>Contoh penutupan celah x³/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dua peubah umumnya kontinu pada seluruh domainnya kecuali titik atau kurva bermasalah. Celah ketakkontinuan dapat ditutup dengan menetapkan nilai di titik itu sebesar batasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lim_{(x,y)-&gt;(a,b)} f(x, y) = L ada tetapi f(a, b) belum terdefinisi, definisikan F(a, b) = L agar F kontinu di (a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³/(x² + y²) kontinu di R² \ {(0, 0)} dan limitnya 0 di (0, 0), sehingga f(0, 0) = 0 menutup celah. Latihan: tentukan nilai penutup celah g(x, y) = (x²y + y³)/(x² + y²) di (0, 0). Kunci: g(x, y) = y sehingga lim = 0; tetapkan g(0, 0) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan kontinu pada kurva; seluruh celah yang ditutup berupa satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan domain fungsi dua peubah Bab 4 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai sembarang di titik celah tanpa menghitung batasnya lebih dahulu.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: batas bergantung arah dan batas tak hingga</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pembedaan limit tak hingga dari limit yang bergantung arah di titik asal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas yang bergantung arah dari batas tak hingga, lalu menyatakan kesimpulan yang tepat untuk keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas yang nilainya bergantung pada arah pendekatan</li>
    <li>Batas tak hingga ketika fungsi membesar tanpa batas</li>
    <li>Contoh y²/(x² + y²) dan 1/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas yang nilainya berbeda menurut arah disebut tidak ada, sedangkan batas yang membesar tanpa batas disebut tak hingga. Keduanya bukan bilangan, sehingga tidak dapat dipakai menghitung kekontinuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(x, y) → +∞ di segala arah, tulis lim f = +∞ (tak ada sebagai bilangan real); jika nilai bergantung sudut θ, limit tidak ada karena osilasi arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1/(x² + y²) = 1/r² → +∞ di (0, 0), sedangkan y²/(x² + y²) = sin²θ bergantung arah (0 di y=0, 1 di x=0). Latihan: bedakan perilaku (x² + y²)⁻¹/² dan x²/(x² + y²) di (0, 0). Kunci: (x² + y²)⁻¹/² → +∞; x²/(x² + y²) = cos²θ bergantung arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas tak hingga bernilai negatif; seluruh contoh memakai nilai positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian batas serta kekontinuan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.2. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan batas tak hingga sebagai bilangan besar tertentu, padahal nilainya tidak berhingga.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Definisi Turunan Parsial dan Pembacaan Laju Sesaat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa aturan turunan lanjutan dan tanpa turunan kedua; aturan pangkat, hasil kali, dan hasil bagi dibahas pada Bab 3, sedangkan turunan kedua pada Bab 5.</p>

<p><strong>Catatan:</strong> Bab ini mendefinisikan turunan parsial sebagai laju perubahan terhadap satu peubah sambil peubah lain dikunci. Pembaca berlatih membacanya sebagai laju sesaat, bukan sebagai hasil bagi selisih yang masih kasar.</p>

  <details>
  <summary><h3>A. Definisi turunan parsial terhadap x</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa definisi limit turunan parsial ∂f/∂x dengan mengunci y tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi turunan parsial terhadap x, lalu menerapkannya pada fungsi sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah y dikunci selama perubahan</li>
    <li>Batas hasil bagi selisih terhadap h</li>
    <li>Contoh f(x, y) = x² + 3y di titik (1, 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial terhadap x adalah batas hasil bagi selisih f(x + h, y) − f(x, y) dibagi h ketika h menuju nol, dengan y dianggap tetap. Lambangnya ∂f/∂x atau f_x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂f/∂x(a, b) = lim_{h-&gt;0} [f(a + h, b) − f(a, b)] / h; hitung dengan memperlakukan y sebagai konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3y memberi ∂f/∂x = 2x, sehingga di (1, 2) nilainya 2(1) = 2. Latihan: hitung ∂f/∂x dari f(x, y) = 3x² + y di (2, 1). Kunci: ∂f/∂x = 6x, di (2, 1) bernilai 6(2) = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai definisi epsilon-delta; batas hasil bagi dihitung dengan aturan aljabar biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas fungsi dua peubah Bab 1 dan laju sesaat Buku 01 Bab 13. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kedua peubah sekaligus saat menyusun hasil bagi, sehingga hasilnya bukan turunan parsial.</p>

  </details>

  <details>
  <summary><h3>B. Turunan parsial terhadap y dan kesetaraan cara</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa definisi limit turunan parsial ∂f/∂y dengan mengunci x tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial terhadap y dengan mengunci x, lalu membandingkan hasilnya dengan turunan terhadap x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi limit ∂f/∂y dengan x dikunci tetap</li>
    <li>Kesetaraan hasil limit dan aturan turunan terhadap y</li>
    <li>Contoh f(x, y) = 4x²y + 5y² dengan ∂f/∂y = 4x² + 10y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial terhadap y memakai cara yang sama dengan x dikunci. Hasilnya umumnya berbeda dari turunan terhadap x, karena peran kedua peubah tidak simetris pada rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂f/∂y(a, b) = lim_{k-&gt;0} [f(a, b + k) − f(a, b)] / k; turunkan terhadap y dengan memperlakukan x sebagai konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 4x²y + 5y² memberi ∂f/∂y = 4x² + 10y, sehingga di (1, 2) bernilai 4 + 20 = 24. Latihan: hitung ∂f/∂y dari g(x, y) = x³y² di (1, 2). Kunci: ∂g/∂y = 2x³y, di (1, 2) bernilai 2(1)(2) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai lambang turunan total; seluruh lambang pada bab ini adalah parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kesetaraan notasi turunan Buku 01 Bab 13. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran x dan y tanpa memeriksa rumusnya, sehingga turunannya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung turunan parsial dengan aturan pangkat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penggunaan aturan pangkat pada tiap suku untuk ∂f/∂x dan ∂f/∂y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial fungsi polinomial dua peubah dengan aturan pangkat, lalu memeriksanya dengan definisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pangkat pada peubah yang bergerak</li>
    <li>Peubah yang dikunci diperlakukan sebagai konstanta</li>
    <li>Contoh f(x, y) = 3x²y + 2y³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial fungsi polinomial dihitung dengan aturan pangkat pada peubah yang bergerak, sedangkan peubah lain diperlakukan sebagai konstanta pengali.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk suku c·xᵐyⁿ, ∂/∂x(c·xᵐyⁿ) = c·m·xᵐ⁻¹yⁿ (y pengali tetap) dan ∂/∂y(c·xᵐyⁿ) = c·n·xᵐyⁿ⁻¹ (x pengali tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 3x²y + 2y³ memberi ∂f/∂x = 6xy dan ∂f/∂y = 3x² + 6y². Latihan: hitung kedua turunan parsial dari f(x, y) = x³y² − 4xy. Kunci: ∂f/∂x = 3x²y² − 4y dan ∂f/∂y = 2x³y − 4x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan fungsi yang memuat akar dan pecahan; bentuk itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta aturan pangkat Buku 01 Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan peubah yang seharusnya dikunci, sehingga muncul suku yang tidak seharusnya ada.</p>

  </details>

  <details>
  <summary><h3>D. Membaca turunan parsial sebagai laju sesaat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penafsiran fisis/ekonomi turunan parsial sebagai laju perubahan sesaat satu peubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca nilai turunan parsial sebagai laju sesaat pada satu arah, lalu menafsirkannya dalam kalimat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan laju sebagai satuan keluaran per satuan masukan</li>
    <li>Tafsir tanda positif dan negatif</li>
    <li>Contoh biaya C(x, y) dengan ∂C/∂x = 12</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial menyatakan laju sesaat perubahan nilai fungsi terhadap satu peubah. Tandanya menunjukkan arah perubahan, dan satuannya adalah satuan keluaran per satuan masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂Q/∂x(a, b) ≈ [Q(a + 1, b) − Q(a, b)] menyatakan perkiraan perubahan Q per satu satuan tambahan x saat y tetap di b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila C(x, y) = 12x + 20y, maka ∂C/∂x = 12 berarti biaya naik 12 satuan per tambahan 1 unit x dengan y tetap. Latihan: tafsirkan ∂P/∂y = 15 pada fungsi produksi P(x, y) di (10, 8). Kunci: tiap tambahan 1 unit y (x tetap di 10) menaikkan P sekitar 15 satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju rata-rata pada selang lebar; laju sesaat dibaca pada satu titik saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan jembatan laju Bab 22 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan turunan parsial sebagai perubahan total padahal peubah lain dikunci.</p>

  </details>

  <details>
  <summary><h3>E. Turunan parsial di titik tertentu dan pemeriksaannya</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa evaluasi nilai turunan parsial di titik tertentu dan verifikasi dengan hasil bagi selisih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial di satu titik, lalu memeriksanya dengan hasil bagi selisih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik setelah penurunan</li>
    <li>Pemeriksaan dengan hasil bagi selisih h kecil</li>
    <li>Contoh f(x, y) = x²y di titik (2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial di satu titik dihitung dengan menurunkan lebih dahulu, lalu memasukkan koordinat titiknya. Pemeriksaannya memakai hasil bagi selisih dengan h kecil yang nilainya mendekati hasil turunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rumus ∂f/∂x, substitusi (a, b), lalu bandingkan dengan [f(a + h, b) − f(a, b)] / h untuk h kecil (mis. h = 0,01).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y memberi ∂f/∂x = 2xy = 12 di (2, 3); uji h = 0,01 memberi (2,01²·3 − 12)/0,01 = 12,03 ≈ 12. Latihan: hitung ∂f/∂y(2, 3) dan uji h = 0,01 untuk f(x, y) = x²y. Kunci: ∂f/∂y(2, 3) = 4; (4·3,01 − 12)/0,01 = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian hasil bagi selisih; pemeriksaan cukup dengan satu nilai h kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan pemeriksaan hasil Bab 17 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik sebelum menurunkan, sehingga turunan yang diperoleh berupa bilangan tetap.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: turunan parsial yang tidak ada</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas di mana limit kiri dan kanan turunan parsial berbeda sehingga tak ada.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan turunan parsial yang tidak ada di satu titik, lalu menjelaskan sebabnya dari batas hasil bagi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas hasil bagi yang bergantung arah tanda h</li>
    <li>Turunan parsial ada meski fungsi tak kontinu</li>
    <li>Contoh f(x, y) = |x| di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial tidak ada bila batas hasil bagi selisihnya berbeda untuk h positif dan h negatif. Keberadaan turunan parsial juga tidak menjamin kekontinuan fungsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lim_{h-&gt;0⁻} [f(a+h,b)−f(a,b)]/h ≠ lim_{h-&gt;0⁺} [f(a+h,b)−f(a,b)]/h, maka ∂f/∂x(a, b) tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = |x| memberi hasil bagi selisih −1 untuk h &lt; 0 dan +1 untuk h &gt; 0 di (0, 0), sehingga ∂f/∂x(0, 0) tidak ada. Latihan: periksa ∂g/∂y(0, 0) untuk g(x, y) = x + |y|. Kunci: dari kiri −1, dari kanan +1, jadi ∂g/∂y(0, 0) tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan sepihak secara formal; pembahasan dibatasi pada perbandingan dua nilai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan nilai mutlak Buku 01 Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan turunan parsial ada karena fungsi kontinu, padahal keduanya tidak saling menjamin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Aturan Dasar dan Turunan Parsial Orde Satu</h2></summary>

<p><strong>Batas bab:</strong> Tanpa aturan rantai multivariabel dan tanpa turunan implisit; kedua alat itu dibahas pada Bab 9 dan Bab 10.</p>

<p><strong>Catatan:</strong> Bab ini menerapkan aturan pangkat, hasil kali, dan hasil bagi pada tiap peubah secara terpisah. Setiap aturan dipakai dengan mengunci satu peubah, sehingga turunan sebagian tetap dihitung sebagai turunan biasa.</p>

  <details>
  <summary><h3>A. Aturan jumlah dan kelipatan konstanta</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa aturan kelinieran turunan parsial pada kombinasi jumlah dan selisih suku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan jumlah dan kelipatan konstanta pada turunan parsial, lalu memeriksanya suku demi suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan jumlah sebagai jumlah turunan</li>
    <li>Kelipatan konstanta tetap di depan</li>
    <li>Contoh f(x, y) = 4x³ + 5xy − 2y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial jumlah fungsi adalah jumlah turunan parsial masing-masing sukunya, dan kelipatan konstanta tetap berada di depan. Kedua aturan itu berlaku per peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂/∂x(af + bg) = a·∂f/∂x + b·∂g/∂x dan ∂/∂y(af + bg) = a·∂f/∂y + b·∂g/∂y dengan a, b konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 4x³ + 5xy − 2y² memberi ∂f/∂x = 12x² + 5y dan ∂f/∂y = 5x − 4y. Latihan: hitung ∂g/∂x dan ∂g/∂y dari g(x, y) = 2x² − 3xy + y³. Kunci: ∂g/∂x = 4x − 3y dan ∂g/∂y = −3x + 3y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan fungsi sepotong; fungsi pada bab ini ditulis sebagai satu rumus tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai definisi turunan parsial Bab 2 dan aturan jumlah Buku 01 Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan konstanta pengali menjadi nol, sehingga sukunya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Aturan hasil kali pada turunan parsial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penerapan aturan hasil kali ∂/∂x(u·v) = u_x·v + u·v_x pada dua faktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan hasil kali pada turunan parsial, lalu memeriksanya dengan menurunkan ulang secara langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk u v dengan kedua faktor bergantung peubah</li>
    <li>Penurunan satu faktor sambil faktor lain dikunci</li>
    <li>Contoh f(x, y) = x²y³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hasil kali menyatakan turunan uv adalah u'v + uv'. Pada turunan parsial, satu faktor diturunkan sedangkan faktor lainnya dianggap tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂/∂x(u·v) = (∂u/∂x)v + u(∂v/∂x) dan ∂/∂y(u·v) = (∂u/∂y)v + u(∂v/∂y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y³ memberi ∂f/∂x = 2xy³ dan ∂f/∂y = 3x²y². Latihan: hitung ∂g/∂x dari g(x, y) = (x + 2y)(x − y) dengan aturan hasil kali. Kunci: 1·(x − y) + (x + 2y)·1 = 2x + y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali tiga faktor sekaligus; bentuk itu dipecah menjadi dua hasil kali berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil kali Buku 01 Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan kedua faktor sekaligus lalu mengalikannya, sehingga muncul suku yang tidak seharusnya.</p>

  </details>

  <details>
  <summary><h3>C. Aturan hasil bagi pada turunan parsial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penerapan aturan hasil bagi pada turunan parsial dengan syarat penyebut tak nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan hasil bagi pada turunan parsial, lalu menyederhanakan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk u/v dengan penyebut tak nol</li>
    <li>Penyederhanaan pembilang setelah aturan hasil bagi</li>
    <li>Contoh f(x, y) = x/y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hasil bagi menyatakan turunan u/v adalah (u'v − uv')/v². Pada turunan parsial, peubah yang dikunci diperlakukan sebagai konstanta pada kedua bagian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂/∂x(u/v) = [v(∂u/∂x) − u(∂v/∂x)] / v² untuk v(x, y) ≠ 0; analog untuk ∂/∂y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x/y (y ≠ 0) memberi ∂f/∂x = 1/y dan ∂f/∂y = −x/y². Latihan: hitung ∂g/∂y dari g(x, y) = (x + y)/(x − y) untuk x ≠ y. Kunci: [(x − y)(1) − (x + y)(−1)]/(x − y)² = 2x/(x − y)².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan pemfaktoran rumit; hasil akhir cukup ditulis dalam bentuk pecahan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil bagi Buku 01 Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan suku pada pembilang, sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Turunan parsial fungsi akar dan pangkat negatif</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penurunan parsial bentuk akar dan pangkat pecahan dengan aturan rantai 1-peubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi yang memuat akar dan pangkat negatif, lalu menuliskan hasilnya dalam bentuk pangkat pecahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan akar sebagai pangkat pecahan</li>
    <li>Aturan pangkat tetap berlaku</li>
    <li>Contoh f(x, y) = √(x² + y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi akar dan pangkat negatif diturunkan dengan mengubahnya menjadi pangkat pecahan lebih dahulu. Aturan pangkat tetap berlaku seperti pada fungsi satu peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂/∂x(√u) = (∂u/∂x) / (2√u) untuk u &gt; 0; ∂/∂x(u⁻ⁿ) = −n·u⁻ⁿ⁻¹(∂u/∂x) untuk u ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = √(x² + y) memberi ∂f/∂x = x/√(x² + y) dan ∂f/∂y = 1/(2√(x² + y)). Latihan: hitung ∂g/∂x dari g(x, y) = √(x + y²). Kunci: ∂g/∂x = 1/(2√(x + y²)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan rantai dalam bentuk umum; turunan fungsi dalam kurung dihitung dengan aturan pangkat langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan pangkat Buku 01 Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan isi akar tanpa mengalikannya dengan turunan pangkat luarnya.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun turunan parsial dari model verbal</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penyusunan fungsi dua peubah dari kalimat verbal lalu penurunan parsialnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun turunan parsial dari model verbal, lalu menafsirkan hasilnya sebagai laju.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyusunan rumus dari uraian model</li>
    <li>Penurunan terhadap peubah yang diminta</li>
    <li>Contoh pendapatan dari dua jenis barang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model verbal disusun lebih dahulu menjadi rumus dua peubah, lalu diturunkan terhadap peubah yang diminta. Hasilnya ditafsirkan sebagai laju pada arah peubah itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun fungsi model Q(x, y) = p₁x + p₂y + ... dari harga/koefisien satuan, lalu hitung ∂Q/∂x dan ∂Q/∂y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendapatan P(x, y) = 30x + 45y memberi ∂P/∂x = 30 dan ∂P/∂y = 45. Latihan: susun turunan parsial P(x, y) = 25x + 40y + 2xy di (3, 4). Kunci: ∂P/∂x = 25 + 2y = 33 dan ∂P/∂y = 40 + 2x = 46.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan kendala; kendala menjadi bahan optimasi Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan tafsir laju Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan rumus yang belum disusun lengkap, sehingga suku model ada yang terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Turunan Parsial Fungsi Berpangkat Variabel</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan fungsi berpangkat variabel yang bernilai negatif pada basisnya; seluruh contoh memakai basis positif agar logaritma terdefinisi.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan fungsi yang berbentuk u pangkat v, yaitu pangkat yang bergantung pada peubah. Logaritma dipakai sebagai jembatan agar aturan pangkat dan aturan hasil kali dapat dipakai bersama.</p>

  <details>
  <summary><h3>A. Bentuk u pangkat v dan syarat basis positif</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa syarat basis positif u(x, y) &gt; 0 sebelum menurunkan fungsi berpangkat variabel u^v.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bentuk u pangkat v, lalu menyebutkan syarat yang membuatnya dapat diturunkan dengan logaritma.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis dan pangkat yang keduanya bergantung peubah</li>
    <li>Syarat basis positif</li>
    <li>Contoh x^y dan (x² + 1)^y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi berpangkat variabel berbentuk u^v dengan u dan v keduanya bergantung pada peubah. Penurunan dengan logaritma mensyaratkan basis u bernilai positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk u(x, y)^{v(x, y)} = exp(v(x, y) ln u(x, y)) mensyaratkan basis u(x, y) &gt; 0 agar ln u terdefinisi real.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x^y butuh x &gt; 0, sedangkan (x² + 1)^y selalu memiliki basis x² + 1 ≥ 1 &gt; 0 untuk semua (x, y) ∈ R². Latihan: tentukan syarat basis pada (2x − 1)^y. Kunci: 2x − 1 &gt; 0, yaitu x &gt; ½.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan tanpa logaritma untuk basis negatif; bentuk itu ditandai di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan pangkat Bab 3 dan logaritma Buku 06. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan pangkat biasa pada pangkat variabel, sehingga hasilnya kehilangan suku logaritma.</p>

  </details>

  <details>
  <summary><h3>B. Logaritma sebagai jembatan penurunan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa teknik penurunan logaritmik ln f = v ln u untuk menurunkan fungsi berpangkat variabel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan u pangkat v dengan mengambil logaritma lebih dahulu, lalu menyusun hasil akhirnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengambilan logaritma pada kedua ruas</li>
    <li>Penurunan implisit setelah logaritma</li>
    <li>Contoh f(x, y) = x^y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengambil logaritma mengubah pangkat menjadi hasil kali, sehingga aturan hasil kali dapat dipakai. Setelah diturunkan, hasilnya dikalikan kembali dengan fungsi asalnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil ln f = v ln u, turunkan kedua ruas: (1/f)(∂f/∂x) = (∂v/∂x) ln u + v(∂u/∂x)/u, lalu kalikan dengan f = u^v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x^y (x &gt; 0) memberi ∂f/∂x = y·x^{y−1} dan ∂f/∂y = x^y ln x. Latihan: hitung ∂g/∂y dari g(x, y) = (x² + 1)^y. Kunci: ∂g/∂y = (x² + 1)^y ln(x² + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai diferensial logaritma secara formal; langkahnya ditulis sebagai penurunan biasa setelah pengambilan logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil kali Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali dengan fungsi asalnya, sehingga hasilnya kehilangan faktor x^y.</p>

  </details>

  <details>
  <summary><h3>C. Turunan parsial terhadap pangkat dan terhadap basis</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perbedaan aturan pangkat (terhadap basis) dan aturan eksponensial (terhadap pangkat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hasil penurunan terhadap basis dari hasil penurunan terhadap pangkat, lalu menjelaskan sebab perbedaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan terhadap basis memakai aturan pangkat</li>
    <li>Turunan terhadap pangkat memakai aturan eksponensial</li>
    <li>Contoh f(x, y) = (2x + 1)^y dengan kedua turunan berbeda bentuk</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan terhadap basis memakai aturan pangkat biasa karena pangkatnya dianggap tetap. Penurunan terhadap pangkat memakai logaritma karena basisnya dianggap tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f(x, y) = u(x)^y: ∂f/∂x = y·u(x)^{y−1}·u'(x) (aturan pangkat), sedangkan ∂f/∂y = u(x)^y ln u(x) (aturan eksponensial).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = (2x + 1)^y (x &gt; −½), ∂f/∂x = 2y(2x + 1)^{y−1} dan ∂f/∂y = (2x + 1)^y ln(2x + 1). Latihan: hitung ∂g/∂x dan ∂g/∂y dari g(x, y) = (3x)^y (x &gt; 0). Kunci: ∂g/∂x = 3y(3x)^{y−1} dan ∂g/∂y = (3x)^y ln(3x).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi berpangkat variabel yang basisnya juga memuat pangkat; bentuk itu disusun bertahap dengan logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan pangkat Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan yang sama untuk kedua arah, sehingga salah satu hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil dengan nilai di satu titik</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ketepatan rumus turunan u^v lewat evaluasi numerik dan uji selisih kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil turunan pangkat variabel dengan menghitung nilai di satu titik, lalu membandingkan dengan hasil bagi selisih.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik setelah penurunan</li>
    <li>Perbandingan dengan hasil bagi selisih kecil</li>
    <li>Contoh x^y di titik (2, 3)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil turunan pangkat variabel diperiksa dengan memasukkan satu titik yang mudah dihitung. Nilainya harus dekat dengan hasil bagi selisih yang dihitung pada titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rumus ∂f/∂x(a, b) dan ∂f/∂y(a, b), lalu cocokkan dengan [f(a, b + h) − f(a, b)] / h untuk h = 0,01.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x^y di (2, 3) memberi ∂f/∂x = 3·2² = 12 dan ∂f/∂y = 8 ln 2 ≈ 5,55; uji h = 0,01 memberi (2^{3,01} − 8)/0,01 ≈ 5,56. Latihan: hitung ∂f/∂x dan ∂f/∂y dari x^y di (1, 5). Kunci: ∂f/∂x = 5·1⁴ = 5 dan ∂f/∂y = 1⁵ ln 1 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian pemeriksaan; satu titik dengan h kecil sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta pemeriksaan hasil Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik dengan basis nol atau negatif, sehingga nilai logaritmanya tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pangkat variabel dengan basis satu</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas basis bernilai tetap 1 yang menghasilkan fungsi konstan 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani pangkat variabel yang basisnya bernilai satu, lalu menjelaskan hasil turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis satu yang membuat fungsi bernilai tetap</li>
    <li>Turunan fungsi tetap sebagai nol</li>
    <li>Contoh 1^y dan (cos²x + sin²x)^y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis yang bernilai satu membuat fungsi berpangkat variabel bernilai tetap, sehingga turunannya nol terhadap setiap peubah. Bentuk itu perlu dikenali sebelum logaritma dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika u(x, y) ≡ 1, maka u^v = 1^v ≡ 1 untuk setiap v real sehingga ∂/∂x(1^v) = 0 dan ∂/∂y(1^v) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 1^y = 1 dan g(x, y) = (cos²x + sin²x)^y = 1 memiliki turunan parsial nol terhadap x maupun y. Latihan: hitung ∂h/∂y dari h(x, y) = (3 − 2)^{y² + 1}. Kunci: basis = 1 sehingga h(x, y) = 1 dan ∂h/∂y = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas basis yang berubah tanda; seluruh contoh memakai basis positif atau bernilai satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pangkat variabel. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus logaritma pada basis satu, sehingga muncul hasil yang tidak nol padahal fungsinya tetap.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Turunan Parsial Orde Tinggi dan Kekomutan Turunan Campuran</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan turunan orde tiga dan tanpa uji turunan kedua untuk optimasi; uji itu menjadi bahan Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini menghitung turunan parsial orde dua dan menunjukkan kapan urutan turunan campuran boleh ditukar. Kekomutan itu tidak berlaku untuk semua fungsi, sehingga pemeriksaan syaratnya penting.</p>

  <details>
  <summary><h3>A. Notasi turunan parsial orde dua</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa notasi dan makna empat turunan parsial orde dua: f_xx, f_yy, f_xy, dan f_yx.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan membaca notasi turunan parsial orde dua, lalu menyebutkan arti setiap lambangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lambang f_xx, f_yy, dan f_xy</li>
    <li>Arti urutan penurunan pada f_xy</li>
    <li>Contoh f(x, y) = x²y³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan orde dua diperoleh dengan menurunkan turunan orde satu sekali lagi. Lambang f_xy berarti turunan terhadap x lebih dahulu, lalu terhadap y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f_xx = ∂/∂x(∂f/∂x), f_yy = ∂/∂y(∂f/∂y), f_xy = ∂/∂y(∂f/∂x) (turunkan x dulu lalu y), f_yx = ∂/∂x(∂f/∂y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y³ memberi f_x = 2xy³, f_y = 3x²y², sehingga f_xx = 2y³, f_yy = 6x²y, dan f_xy = 6xy². Latihan: tulis f_xx dan f_yy dari g(x, y) = x³ + y³. Kunci: f_xx = 6x dan f_yy = 6y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi turunan orde tiga; seluruh pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial orde satu Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca f_xy sebagai turunan terhadap y lebih dahulu, padahal urutannya dari kiri ke kanan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung turunan campuran dari dua arah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kesamaan nilai f_xy dan f_yx dengan menurunkan dari dua urutan berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan campuran dari dua urutan, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung (f_x)_y dari arah x terlebih dahulu</li>
    <li>Menghitung (f_y)_x dari arah y terlebih dahulu</li>
    <li>Contoh f(x, y) = x³y² + 2xy yang menghasilkan 6x²y + 2 pada kedua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan campuran dapat dihitung dengan dua urutan: x lebih dahulu atau y lebih dahulu. Perbandingan kedua hasil menunjukkan apakah urutannya berpengaruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f_xy = (f_x)_y dan f_yx = (f_y)_x secara terpisah, lalu periksa kesamaan bentuk aljabarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³y² + 2xy memberi f_x = 3x²y² + 2y → f_xy = 6x²y + 2, dan f_y = 2x³y + 2x → f_yx = 6x²y + 2 (sama). Latihan: hitung f_xy dan f_yx dari g(x, y) = x⁴y + 3y². Kunci: f_xy = f_yx = 4x³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan turunan campuran yang berbeda nilainya; contoh seperti itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil kali Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kedua urutan sebagai satu perhitungan yang sama, sehingga perbandingannya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Kekomutan turunan campuran dan syaratnya</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa syarat Teorema Clairaut yang menjamin kekomutan turunan campuran f_xy = f_yx.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kekomutan turunan campuran, lalu memeriksanya pada satu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan syarat kontinuitas turunan campuran (Clairaut)</li>
    <li>Pemeriksaan syarat pada fungsi polinomial dan eksponensial</li>
    <li>Contoh f(x, y) = x²e^y + y³ yang memenuhi f_xy = f_yx = 2xe^y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan campuran boleh ditukar urutannya bila keduanya kontinu di sekitar titik yang diperiksa. Syarat itu dipenuhi oleh fungsi polinomial dan fungsi elementer pada domainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Teorema Clairaut: jika f_xy dan f_yx terdefinisi dan kontinu pada cakram terbuka sekitar (a, b), maka f_xy(a, b) = f_yx(a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²e^y + y³ polinomial-eksponensial sehingga f_xy = 2xe^y dan f_yx = 2xe^y kontinu di R² (pasti sama). Latihan: periksa syarat Clairaut pada g(x, y) = x³y − xy² di (1, 2). Kunci: polinomial kontinu di mana-mana, f_xy = f_yx = 3x² − 2y = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema kekomutan; syaratnya dipakai sebagai pemeriksa praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kekontinuan Bab 1. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Boelkins dkk., <em>Active Calculus: Multivariable</em> (2018), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kekomutan selalu berlaku, padahal fungsi tertentu memberi hasil berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Membaca turunan kedua sebagai bentuk permukaan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pembacaan tanda f_xx dan f_yy sebagai kecekungan permukaan pada dua arah sumbu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan tanda turunan kedua pada satu arah, lalu menghubungkannya dengan bentuk permukaan di sekitar titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kedua positif sebagai cekung ke atas</li>
    <li>Turunan kedua negatif sebagai cekung ke bawah</li>
    <li>Contoh f(x, y) = x² − y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua terhadap satu peubah menyatakan kecekungan permukaan pada arah peubah itu. Nilai positif berarti cekung ke atas, dan nilai negatif berarti cekung ke bawah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f_xx &gt; 0 cekung ke atas pada arah x; f_xx &lt; 0 cekung ke bawah pada arah x; analog untuk f_yy pada arah y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memberi f_xx = 2 &gt; 0 (cekung atas arah x) dan f_yy = −2 &lt; 0 (cekung bawah arah y). Latihan: tentukan kecekungan g(x, y) = −x² − 3y² pada arah x dan y. Kunci: g_xx = −2 &lt; 0 dan g_yy = −6 &lt; 0 (cekung ke bawah di kedua arah).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji turunan kedua untuk menentukan jenis titik kritis; uji itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bentuk permukaan Bab 5 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Boelkins dkk., <em>Active Calculus: Multivariable</em> (2018), §10.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bentuk permukaan dari satu arah saja, padahal arah lain dapat memberi kecekungan berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan campuran yang tidak sama</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa contoh batas di mana f_xy dan f_yx tidak kontinu sehingga f_xy(0, 0) ≠ f_yx(0, 0).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang turunan campurannya berbeda menurut urutan, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi yang tidak kontinu turunan campurannya di titik asal</li>
    <li>Perbandingan nilai f_xy dan f_yx di titik itu</li>
    <li>Contoh xy(x² − y²)/(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan campuran dapat berbeda bila turunannya tidak kontinu di titik yang diperiksa. Fungsi seperti itu menunjukkan bahwa syarat kekomutan memang diperlukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika syarat kontinuitas Clairaut dilanggar di (a, b), hitung f_xy(a, b) dan f_yx(a, b) langsung lewat definisi limit turunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy(x² − y²)/(x² + y²) (f(0, 0) = 0) memberi f_x(0, y) = −y → f_xy(0, 0) = −1, sedangkan f_y(x, 0) = x → f_yx(0, 0) = 1. Latihan: mengapa hasil keduanya berbeda di (0, 0)? Kunci: f_xy dan f_yx tidak kontinu di (0, 0) sehingga syarat Clairaut gagal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan fungsi itu secara penuh; cukup dinyatakan hasil kedua urutannya di titik asal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian orde tinggi. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kekomutan gagal hanya karena hasilnya berbeda, tanpa memeriksa kekontinuan turunannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh Ketakterturunan dan Keterbatasan Turunan Parsial</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti epsilon-delta dan tanpa gradien; keterdiferensialan penuh dibaca dari batas selisih dua arah, sedangkan gradien menjadi bahan Buku 17.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan fungsi yang turunan parsialnya ada tetapi tidak menjamin keterdiferensialan penuh. Keberadaan turunan parsial hanya menjamin perilaku pada arah sumbu, bukan pada segala arah.</p>

  <details>
  <summary><h3>A. Turunan parsial ada tetapi fungsi tak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa contoh fungsi yang memiliki kedua turunan parsial di (0, 0) namun tak kontinu di sana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang turunan parsialnya ada di satu titik meskipun fungsinya tak kontinu di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keberadaan turunan parsial hanya menguji dua arah sumbu</li>
    <li>Kekontinuan menuntut limit sama dari semua jalur</li>
    <li>Contoh f(x, y) = x²y/(x⁴ + y²) yang punya f_x = f_y = 0 namun tak kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan turunan parsial hanya menyatakan perilaku fungsi pada arah sumbu x dan sumbu y. Fungsi dapat memiliki kedua turunan parsial itu tetapi tetap tak kontinu karena arah lain berperilaku berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f_x(0, 0) = lim_{h-&gt;0} [f(h,0)−f(0,0)]/h dan f_y(0, 0) sepanjang sumbu, lalu uji limit di jalur miring y = mx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y/(x⁴ + y²) (f(0,0)=0) memberi f(h,0) = 0 → f_x(0,0) = 0 dan f_y(0,0) = 0, tetapi sepanjang y = x² bernilai ½ ≠ 0 (tak kontinu). Latihan: cek f_x(0,0) dan f_y(0,0) untuk g(x, y) = xy/(x² + y²) (g(0,0)=0). Kunci: f_x(0,0) = f_y(0,0) = 0, tetapi tak kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tak terdefinisi di seluruh kurva; pembahasan dibatasi pada satu titik bermasalah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 2 dan kekontinuan Bab 1. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi kontinu karena kedua turunan parsialnya ada.</p>

  </details>

  <details>
  <summary><h3>B. Keterdiferensialan penuh dan selisih dua arah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa definisi keterdiferensialan penuh lewat pendekatan linear dan galat kecil o(r).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keterdiferensialan penuh dengan batas selisih, lalu membedakannya dari keberadaan turunan parsial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih fungsi dikurangi pendekatan linear</li>
    <li>Batas selisih dibagi jarak menuju nol</li>
    <li>Contoh f(x, y) = x² + y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dua peubah terdiferensialkan penuh bila selisihnya terhadap pendekatan linear menuju nol lebih cepat daripada jaraknya. Syarat itu lebih kuat daripada keberadaan kedua turunan parsial.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>f terdiferensialkan penuh di (a, b) jika Δf = f_x(a, b)Δx + f_y(a, b)Δy + ε₁Δx + ε₂Δy dengan ε₁, ε₂ → 0 saat (Δx, Δy) → (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (0, 0) memiliki Δf = h² + k² = 0·h + 0·k + r², sehingga Δf/r = r → 0 (terdiferensialkan penuh). Latihan: uji keterdiferensialan g(x, y) = 2x + 3y di (0, 0). Kunci: Δg = 2h + 3k (sisa = 0), jadi terdiferensialkan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi epsilon-delta; pemeriksaan memakai perbandingan sisa terhadap jarak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pendekatan linear Bab 7. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keterdiferensialan penuh sama dengan keberadaan turunan parsial, padahal syaratnya lebih kuat.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi dengan satu turunan parsial tetapi tidak keduanya</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus asimetris saat salah satu turunan parsial ada tetapi yang lain tidak ada.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang hanya memiliki satu turunan parsial di satu titik, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk fungsi yang memuat akar atau nilai mutlak satu peubah</li>
    <li>Pemeriksaan kedua arah secara terpisah</li>
    <li>Contoh f(x, y) = |x| + y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dapat memiliki turunan parsial pada satu arah saja. Arah yang memuat bentuk nilai mutlak atau sudut tajam umumnya tidak memiliki turunan parsial di titik sudutnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keberadaan limit hasil bagi selisih masing-masing sumbu x dan y secara terpisah di titik (a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = |x| + y memiliki ∂f/∂y = 1 di mana-mana, namun ∂f/∂x(0, 0) gagal karena batas kiri −1 ≠ batas kanan +1. Latihan: periksa kedua turunan parsial g(x, y) = 2x − |y| di (0, 0). Kunci: ∂g/∂x(0, 0) = 2 ada, tetapi ∂g/∂y(0, 0) tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan sudut pada arah miring; bentuk itu dibahas sebagai kasus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial yang tidak ada Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kedua turunan parsial ada karena salah satunya ada.</p>

  </details>

  <details>
  <summary><h3>D. Permukaan yang tampak mulus pada gambar</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa jebakan visual grafik 3D yang tampak mulus padahal gagal limit di satu titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa gambar permukaan dapat menyembunyikan ketakterturunan, lalu memilih alat pemeriksa yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan resolusi plot 3D di sekitar titik tunggal</li>
    <li>Pengujian aljabar dua jalur sebagai bukti pasti</li>
    <li>Contoh g(x, y) = 2x²y²/(x⁴ + y⁴) dengan nilai 0 di sumbu dan 1 di y = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar permukaan dapat tampak mulus meskipun fungsinya tidak kontinu di satu titik. Pemeriksaan yang tepat memakai batas pada arah miring, bukan penampakan gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan simpulkan kekontinuan dari plot permukaan; uji langsung nilai sepanjang dua kurva menuju titik yang dicurigai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada g(x, y) = 2x²y²/(x⁴ + y⁴), plot 3D tampak rapat di sekitar (0, 0), padahal sepanjang y = 0 nilainya 0 sedangkan sepanjang y = x nilainya 1. Latihan: sebutkan dua jalur uji pada h(x, y) = xy³/(x² + y⁶) di (0, 0). Kunci: sepanjang y = 0 nilainya 0, sedangkan sepanjang x = y³ nilainya ½.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keterbatasan resolusi gambar; pembacaan gambar selalu dibantu perhitungan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pembacaan gambar Bab 17 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi kontinu dari gambar yang tampak mulus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: keterdiferensialan yang gagal hanya di satu titik</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa sifat lokal keterdiferensialan yang bisa gagal di (0, 0) namun sah di titik lain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan bahwa keterdiferensialan penuh gagal hanya di satu titik, lalu menyatakan dampaknya bagi penggunaan turunan di sekitar titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan terbatas pada satu titik</li>
    <li>Turunan tetap dapat dipakai di titik lain</li>
    <li>Contoh f(x, y) = x²y/(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan keterdiferensialan dapat terbatas pada satu titik saja. Di titik lain, turunan parsial tetap dapat dipakai selama syaratnya dipenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika penyebut ≠ 0 di (a, b) dan pembilang-penyebut polinomial, f terdiferensialkan penuh di sekitar (a, b) walau bermasalah di (0, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y/(x² + y²) (f(0,0)=0) gagal diferensial penuh di (0, 0), tetapi di (1, 1) penyebut 2 ≠ 0 sehingga f_x, f_y kontinu dan terdiferensialkan. Latihan: periksa keterdiferensialan f di (2, 0). Kunci: penyebut 4 ≠ 0 dan f_x, f_y kontinu, jadi terdiferensialkan di (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kegagalan pada kurva; seluruh contoh gagal hanya di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian ketakterturunan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh fungsi karena gagal di satu titik, padahal di titik lain turunannya tetap sah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Diferensial Total dan Pendekatan Perubahan Kecil</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan diferensial orde dua dan tanpa analisis galat terperinci; galat dibahas pada Bab 8.</p>

<p><strong>Catatan:</strong> Bab ini menyusun diferensial total sebagai perkiraan perubahan nilai ketika kedua peubah ikut berubah. Pendekatan ini memakai turunan parsial sebagai koefisien perubahan tiap peubah.</p>

  <details>
  <summary><h3>A. Diferensial total sebagai jumlah dua suku</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa rumus diferensial total dz sebagai kombinasi linear perubahan dx dan dy.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun diferensial total sebuah fungsi dua peubah, lalu menjelaskan arti tiap sukunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk dz = f_x dx + f_y dy</li>
    <li>Arti dx dan dy sebagai perubahan kecil</li>
    <li>Contoh z = x² + 3y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial total dz adalah jumlah f_x dx dan f_y dy. Suku pertama menyatakan sumbangan perubahan x, dan suku kedua menyatakan sumbangan perubahan y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dz = (∂z/∂x) dx + (∂z/∂y) dy; hitung kedua turunan parsial di titik awal lalu substitusi dx = Δx dan dy = Δy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + 3y memberi dz = 2x dx + 3 dy; di (1, 2) dengan dx = 0,1, dy = 0,2 bernilai 2(1)(0,1) + 3(0,2) = 0,8. Latihan: susun dz untuk z = x²y di (2, 1) dengan dx = 0,1 dan dy = −0,2. Kunci: dz = 2xy dx + x² dy = 4(0,1) + 4(−0,2) = −0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial pada fungsi tiga peubah; bentuk itu disinggung pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan pendekatan linear Buku 01 Bab 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan turunan parsial tanpa mengalikannya dengan perubahan peubah, sehingga satuannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan diferensial total untuk menaksir perubahan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penggunaan diferensial total untuk menaksir Δz dan membandingkannya dengan nilai sejati.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir perubahan nilai fungsi dengan diferensial total, lalu membandingkannya dengan perubahan sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penaksiran perubahan dari perubahan kecil peubah</li>
    <li>Perbandingan dengan nilai sebenarnya</li>
    <li>Contoh z = x²y dari (1, 2) ke (1,1; 2,1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial total menaksir perubahan nilai fungsi akibat perubahan kecil peubahnya. Taksiran itu dekat dengan perubahan sebenarnya bila perubahannya cukup kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δz ≈ dz = f_x(a, b)Δx + f_y(a, b)Δy, sehingga f(a + Δx, b + Δy) ≈ f(a, b) + dz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x²y dari (1, 2) ke (1,1; 2,1) memberi dz = 4(0,1) + 1(0,1) = 0,5, sedangkan Δz sejati = 1,1²(2,1) − 2 = 0,541. Latihan: taksir Δz untuk z = x + y² dari (2, 3) ke (2,2; 3,1). Kunci: dz = 1(0,2) + 6(0,1) = 0,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat taksiran secara formal; perbandingan dengan nilai sebenarnya sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pendekatan linear Buku 01 Bab 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Boelkins dkk., <em>Active Calculus: Multivariable</em> (2018), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perubahan peubah yang terlalu besar, sehingga taksiran menyimpang jauh dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan diferensial total dari turunan parsial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perbedaan perubahan parsial (satu peubah bergerak) dengan diferensial total (keduanya bergerak).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan diferensial total dari turunan parsial, lalu memilih alat yang sesuai untuk satu pertanyaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan parsial saat satu peubah dikunci (dy = 0)</li>
    <li>Diferensial total saat dx dan dy sama-sama tak nol</li>
    <li>Contoh z = x³ + 2xy di (1, 3) dengan hasil 0,9 vs 1,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial menjawab perubahan pada satu arah dengan peubah lain dikunci. Diferensial total menjawab perubahan gabungan ketika beberapa peubah berubah bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan parsial terhadap x saja ialah f_x Δx (dy = 0), sedangkan diferensial total menjumlahkan f_x Δx + f_y Δy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada z = x³ + 2xy di (1, 3), jika hanya x berubah 0,1 perubahan ditaksir 9(0,1) = 0,9, tetapi jika y ikut berubah 0,1 menjadi 0,9 + 2(0,1) = 1,1. Latihan: hitung perubahan z = xy di (2, 5) bila hanya y naik 0,2 vs bila x dan y sama-sama naik 0,2. Kunci: parsial y saja = 0,4; total = 1,0 + 0,4 = 1,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial yang dinyatakan sebagai bentuk diferensial lanjutan; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial untuk soal dua peubah berubah, sehingga sumbangan peubah kedua hilang.</p>

  </details>

  <details>
  <summary><h3>D. Taksiran diferensial pada fungsi akar dan rasional dua peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penaksiran perubahan nilai fungsi akar dan rasional dua peubah memakai diferensial total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mampu menaksir perubahan nilai fungsi akar dan rasional dua peubah menggunakan diferensial total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung turunan parsial fungsi akar √(x² + y²) dan rasional x/(x + y)</li>
    <li>Menyusun dz = f_x dx + f_y dy pada titik awal yang mudah dihitung</li>
    <li>Contoh taksiran √(3,06² + 3,92²) di sekitar (3, 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk z = f(x, y) berbentuk akar atau pecahan, diferensial total dz = f_x(a, b) dx + f_y(a, b) dy menaksir nilai di sekitar titik bulat (a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih titik bulat (a, b) terdekat, hitung f(a, b), f_x(a, b), dan f_y(a, b), lalu taksir f(a + dx, b + dy) ≈ f(a, b) + f_x(a, b) dx + f_y(a, b) dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk z = √(x² + y²) di (3, 4) (z = 5), f_x = 3/5 = 0,6 dan f_y = 4/5 = 0,8; pada (3,06; 3,92) (dx = 0,06, dy = −0,08) diperoleh dz = 0,6(0,06) + 0,8(−0,08) = −0,028, jadi taksiran 4,972. Latihan: taksir z = x/(x + y) di (2,1; 1,9) dari (2, 2). Kunci: z(2,2) = 0,5, f_x = 1/8, f_y = −1/8 → dz = 0,125(0,1) − 0,125(−0,1) = 0,025, taksiran 0,525.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada fungsi dua peubah; diferensial total fungsi tiga peubah dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A serta turunan parsial fungsi akar dan hasil bagi pada Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik acuan (a, b) yang tidak menghasilkan nilai akar atau pecahan bulat sehingga taksiran justru sulit dihitung.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perubahan besar dan taksiran yang menyimpang</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa keterbatasan taksiran linear saat perubahan Δx atau Δy terlalu besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan taksiran diferensial menyimpang jauh, lalu menjelaskan sebabnya dari bentuk fungsinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan besar yang melanggar anggapan kecil</li>
    <li>Fungsi yang melengkung kuat</li>
    <li>Contoh z = x² dengan perubahan 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran diferensial menyimpang jauh bila perubahan peubahnya tidak lagi kecil atau fungsinya melengkung kuat. Dalam keadaan itu selisih nilai sebenarnya lebih besar daripada taksirannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat taksiran |Δz − dz| membesar sebanding kuadrat langkah (Δx² + Δy²) pada fungsi lengkung; dz hanya akurat untuk langkah kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² dari (1, 0) ke (2, 0) (Δx = 1 besar) memberi Δz sejati = 4 − 1 = 3, sedangkan dz = 2(1)(1) = 2 (meleset 1). Latihan: bandingkan Δz sejati dan dz untuk z = x² + y² dari (1, 1) ke (2, 2). Kunci: Δz sejati = 8 − 2 = 6, sedangkan dz = 2(1) + 2(1) = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas suku koreksi orde kedua; koreksi itu hanya disebut sebagai penyebab penyimpangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian diferensial total. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai taksiran diferensial untuk perubahan besar tanpa memeriksa penyimpangannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Propagasi Galat melalui Diferensial Total</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan peluang dan sebaran galat; seluruh galat diperlakukan sebagai batas terburuk, bukan sebagai nilai acak.</p>

<p><strong>Catatan:</strong> Bab ini menaksir galat hasil perhitungan dari galat masing-masing masukan. Diferensial total dipakai sebagai alat utama, dengan nilai mutlak agar sumbangan galat tidak saling meniadakan.</p>

  <details>
  <summary><h3>A. Batas galat dan penulisannya</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penulisan x ± Δx dan perhitungan galat relatif Δx / |x|.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan batas galat sebuah hasil, lalu membedakannya dari galat sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan galat sebagai ± batas</li>
    <li>Galat relatif dan galat mutlak</li>
    <li>Contoh panjang 12,4 cm dengan galat 0,1 cm</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas galat menyatakan besar penyimpangan terburuk yang mungkin, bukan penyimpangan yang pasti terjadi. Galat mutlak bersatuan sama dengan hasilnya, sedangkan galat relatif berupa perbandingan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Galat mutlak |Δx| adalah batas penyimpangan dari x₀; galat relatif = |Δx| / |x₀| (atau × 100% dalam persen).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang 12,4 ± 0,1 cm memiliki galat relatif 0,1/12,4 ≈ 0,0081 = 0,81%. Latihan: hitung galat relatif massa 25,0 ± 0,5 g. Kunci: 0,5/25,0 = 0,02 = 2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat statistik seperti simpangan baku; seluruh galat dibaca sebagai batas terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan pembulatan Buku 01 Bab 1. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan galat relatif dengan satuan, padahal perbandingan itu tidak bersatuan.</p>

  </details>

  <details>
  <summary><h3>B. Propagasi galat pada penjumlahan dan perkalian</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa batas galat penjumlahan (jumlah galat mutlak) dan perkalian (jumlah galat relatif).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat hasil penjumlahan dan perkalian dari galat masukannya, lalu membandingkan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat jumlah adalah jumlah galat mutlak</li>
    <li>Batas galat hasil kali memakai jumlah galat relatif</li>
    <li>Contoh (3 ± 0,1) dan (6 ± 0,2) dengan batas galat kali 1,2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penjumlahan, galat mutlak hasil adalah jumlah galat mutlak masukannya. Pada perkalian, galat relatif hasil adalah jumlah galat relatif masukannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk z = x + y: Δz_maks = |Δx| + |Δy|; untuk z = x·y: Δz/|z| ≤ |Δx|/|x| + |Δy|/|y|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perkalian (3 ± 0,1)·(6 ± 0,2) = 18 memberi galat relatif 0,1/3 + 0,2/6 = 0,067 (6,7%) dan Δz_maks = 18·0,067 = 1,2. Latihan: tentukan batas galat mutlak penjumlahan (3 ± 0,1) + (6 ± 0,2). Kunci: 0,1 + 0,2 = 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perambatan galat berarah; seluruh galat dijumlahkan sebagai batas terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan serta perkalian Buku 01 Bab 1. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat mutlak pada perkalian, sehingga batasnya menjadi terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Propagasi galat dengan diferensial total</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penaksiran batas galat terburuk memakai diferensial total bernilai mutlak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat hasil fungsi dua peubah dengan diferensial total, lalu menuliskan batasnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan nilai mutlak turunan parsial</li>
    <li>Penjumlahan sumbangan galat tiap peubah</li>
    <li>Contoh luas persegi panjang 4 × 5 dengan galat 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hasil fungsi dua peubah ditaksir dengan menjumlahkan nilai mutlak sumbangan galat tiap peubah. Nilai mutlak dipakai agar sumbangan galat tidak saling meniadakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δf_maks ≈ |∂f/∂x|·|Δx| + |∂f/∂y|·|Δy|; gunakan nilai mutlak tiap suku agar galat berlawanan tanda tidak saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas L = p·q untuk p = 4 ± 0,1, q = 5 ± 0,1 adalah 20 dengan ΔL_maks ≈ 5(0,1) + 4(0,1) = 0,9. Latihan: taksir ΔV_maks balok V = xyz pada (2, 3, 4) dengan galat tiap sisi 0,05. Kunci: 12(0,05) + 8(0,05) + 6(0,05) = 1,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gabungan galat yang saling bergantung; seluruh galat dianggap berdiri sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta diferensial total Bab 7. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sumbangan galat tanpa nilai mutlak, sehingga tanda negatif mengurangi batas galat.</p>

  </details>

  <details>
  <summary><h3>D. Membaca galat relatif hasil</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa batas galat relatif pada hasil kali, hasil bagi, dan pangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat relatif hasil dari galat relatif masukan, lalu menyatakan hasilnya dalam persen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif hasil bagi sebagai jumlah galat relatif pembilang dan penyebut</li>
    <li>Galat relatif bentuk pangkat xᵐ sebesar |m| kali galat relatif x</li>
    <li>Contoh galat relatif z = x/y (2,5% + 2% = 4,5%) dan luas lingkaran πr²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif hasil perkalian atau pembagian adalah jumlah galat relatif masukannya. Perkalian dengan seratus mengubahnya menjadi persen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f = c·xᵐyⁿ (atau xᵐ/yⁿ), batas galat relatifnya Δf/|f| ≈ |m|(Δx/|x|) + |n|(Δy/|y|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil bagi z = x/y dengan galat relatif x = 2,5% dan y = 2% memiliki galat relatif maks 2,5% + 2% = 4,5%. Latihan: hitung batas galat relatif luas lingkaran L = πr² bila r punya galat 1,5%. Kunci: 2 × 1,5% = 3%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada bentuk perkalian, pembagian, dan pangkat tetap (c·xᵐyⁿ); galat relatif untuk fungsi berpangkat variabel atau fungsi transenden di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta galat relatif Subbab A. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat relatif sebagai pecahan lalu lupa mengubahnya ke persen.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: galat sangat kecil dan galat yang membesar</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pembesaran galat akibat pangkat tinggi atau pembagian dengan selisih hampir nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan galat hasil dapat diabaikan dan kapan galat justru membesar, lalu menjelaskan sebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat kecil pada fungsi yang landai</li>
    <li>Galat membesar pada fungsi yang curam</li>
    <li>Contoh kuadrat sisi 10 dengan galat 0,01</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hasil kecil bila turunan parsialnya kecil, dan membesar bila turunannya besar. Fungsi berpangkat tinggi memperbesar galat masukan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan Δf/|f| untuk eksponen berbeda: pangkat k mengalikan galat relatif input sebesar k kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisi 10 ± 0,01 (galat relatif 0,1%) memberi luas 100 ± 0,2 (0,2%) tetapi volume 1000 ± 3 (0,3%, tiga kali lipat). Latihan: bandingkan batas galat relatif x² dan x⁴ saat x memiliki galat 0,5%. Kunci: x² bergalat 1%, sedangkan x⁴ bergalat 2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat yang berubah tanda selama pengukuran; seluruh galat dibaca sebagai batas tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian propagasi galat. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat hasil selalu sama besar dengan galat masukan, padahal fungsi dapat memperbesar atau memperkecilnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aturan Rantai Multivariabel dan Peubah Terikat</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan turunan berarah dan gradien; kedua alat itu menjadi bahan Buku 17.</p>

<p><strong>Catatan:</strong> Bab ini menurunkan rantai komposisi fungsi yang peubahnya sendiri bergantung pada peubah lain. Setiap jalur ketergantungan disumbangkan satu suku, sehingga jumlah suku mengikuti jumlah jalur.</p>

  <details>
  <summary><h3>A. Aturan rantai satu jalur</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa aturan rantai satu jalur t → (x, y) → z untuk mencari dz/dt.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan rantai satu jalur pada fungsi dua peubah, lalu memeriksanya dengan substitusi langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk z = f(x(t), y(t))</li>
    <li>Sumbangan dua suku turunan parsial</li>
    <li>Contoh z = x² + y² dengan x = t dan y = t²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila x dan y keduanya bergantung pada t, turunan z terhadap t adalah jumlah f_x x'(t) dan f_y y'(t). Setiap peubah perantara menyumbang satu suku.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dz/dt = (∂z/∂x)(dx/dt) + (∂z/∂y)(dy/dt); nyatakan hasil akhir dalam t dengan mensubstitusikan x(t) dan y(t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + y² dengan x = t, y = t² memberi dz/dt = 2x(1) + 2y(2t) = 2t + 4t³. Latihan: hitung dz/dt untuk z = x²y dengan x = 2t dan y = t³. Kunci: 2xy(2) + x²(3t²) = 4(2t)(t³) + 4t²(3t²) = 20t⁴.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jalur ketergantungan yang bercabang; bentuk itu dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan aturan rantai Buku 01 Bab 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan z terhadap t secara langsung tanpa menyusun jalur perantara, sehingga satu suku terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Aturan rantai dua jalur dan peubah terikat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa aturan rantai dua parameter (s, t) → (x, y) → z untuk ∂z/∂s dan ∂z/∂t.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi dengan dua peubah perantara, lalu menyebutkan jumlah suku yang dihasilkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk z = f(x(s, t), y(s, t))</li>
    <li>Turunan terhadap s dan terhadap t</li>
    <li>Contoh z = x²y dengan x = s + t dan y = s − t</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila peubah perantaranya bergantung pada dua peubah, turunan z terhadap setiap peubah itu memuat dua suku. Jumlah suku mengikuti jumlah jalur ketergantungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂z/∂s = (∂z/∂x)(∂x/∂s) + (∂z/∂y)(∂y/∂s) dan ∂z/∂t = (∂z/∂x)(∂x/∂t) + (∂z/∂y)(∂y/∂t).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x²y dengan x = s + t, y = s − t memberi ∂z/∂s = 2xy(1) + x²(1) = 2xy + x² dan ∂z/∂t = 2xy − x². Latihan: hitung ∂z/∂t untuk z = xy dengan x = s + 2t dan y = s − t. Kunci: y(2) + x(−1) = 2(s − t) − (s + 2t) = s − 4t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai diagram pohon secara formal; jalur ketergantungan ditulis sebagai daftar suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi dua peubah Bab 4 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Boelkins dkk., <em>Active Calculus: Multivariable</em> (2018), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku dari jalur yang sama dua kali, sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>C. Aturan rantai melalui substitusi langsung</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kesetaraan hasil aturan rantai dengan penurunan langsung setelah substitusi x(t), y(t).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil aturan rantai dengan substitusi langsung, lalu membandingkan kedua hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung dz/dt dengan aturan rantai</li>
    <li>Substitusi langsung x(t) dan y(t) sebelum menurunkan</li>
    <li>Contoh z = x³y dengan x = 2t, y = t + 1 yang memberi 32t³ + 24t² pada kedua cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi langsung mengganti peubah perantara sehingga fungsi menjadi fungsi satu peubah. Hasil turunannya harus sama dengan hasil aturan rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cara 1: hitung (∂z/∂x)x' + (∂z/∂y)y'; Cara 2: substitusi x(t), y(t) ke z lalu turunkan terhadap t; cocokkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x³y dengan x = 2t, y = t + 1; aturan rantai memberi 3x²y(2) + x³(1) = 24t²(t + 1) + 8t³ = 32t³ + 24t², sama dengan turunan langsung dari z(t) = 8t³(t + 1) = 8t⁴ + 8t³, yaitu dz/dt = 32t³ + 24t². Latihan: uji z = xy untuk x = t², y = 3t dengan kedua cara. Kunci: keduanya memberi 9t².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak dapat disubstitusi secara eksplisit; bentuk itu dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta substitusi Bab 4 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil yang belum disederhanakan, sehingga kesamaan keduanya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>D. Membaca laju gabungan dari aturan rantai</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penafsiran laju gabungan dz/dt sebagai jumlah sumbangan laju tiap peubah perantara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca laju gabungan dari hasil aturan rantai, lalu menafsirkannya dalam kalimat model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbangan laju tiap peubah perantara</li>
    <li>Tafsir tanda hasil gabungan</li>
    <li>Contoh biaya C(x, y) dengan x dan y bergantung waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil aturan rantai menyatakan laju gabungan sebagai jumlah sumbangan tiap peubah perantara. Tanda hasilnya menunjukkan arah perubahan keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dz/dt = (∂z/∂x)x'(t) + (∂z/∂y)y'(t); tanda tiap suku menunjukkan arah kontribusi perubahan x dan y terhadap z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya C(x, y) = 3x + 5y dengan x'(t) = 2 dan y'(t) = 1 memberi dC/dt = 3(2) + 5(1) = 11 (naik 11 per satuan waktu). Latihan: tafsirkan dC/dt untuk C = 4x + 6y bila x' = 3 dan y' = −2. Kunci: dC/dt = 4(3) + 6(−2) = 0 (laju bersih saling meniadakan).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju orde kedua; seluruh tafsir dibatasi pada laju orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir laju Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan satu suku saja sebagai laju gabungan, sehingga sumbangan peubah lain hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: peubah perantara yang berhenti berubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas saat satu peubah perantara konstan sehingga sukunya lenyap dari aturan rantai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani kasus peubah perantara yang tidak berubah, lalu menjelaskan mengapa sukunya hilang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan peubah perantara yang bernilai nol</li>
    <li>Hilangnya satu suku pada aturan rantai</li>
    <li>Contoh y tetap terhadap t</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila salah satu peubah perantara tidak berubah terhadap peubah akhirnya, turunannya nol sehingga sukunya hilang. Hasil aturan rantai kembali menjadi turunan parsial biasa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika y(t) = c (konstan), maka dy/dt = 0 sehingga dz/dt = (∂z/∂x)(dx/dt) saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + y² dengan x = t dan y = 3 memberi y' = 0, sehingga dz/dt = 2x(1) + 2y(0) = 2t. Latihan: hitung dz/dt untuk z = x³y dengan x = 2t dan y = 5 (konstan). Kunci: 3x²y(2) + 0 = 3(4t²)(5)(2) = 120t².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peubah perantara yang berhenti berubah hanya di satu titik; kasus itu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan rantai. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan suku yang seharusnya hilang karena lupa memeriksa turunan peubah perantaranya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Turunan Parsial Melalui Persamaan Implisit</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan teorema fungsi implisit secara formal dan tanpa gradien; syarat keberadaan fungsi implisit hanya disebut sebagai syarat penyebut tak nol.</p>

<p><strong>Catatan:</strong> Bab ini memperoleh turunan parsial dari persamaan F(x, y, z) = 0 tanpa memisahkan peubah utamanya. Rumusnya memakai turunan parsial F terhadap peubah yang dicari dan terhadap peubah yang menjadi pembagi.</p>

  <details>
  <summary><h3>A. Bentuk implisit dan peubah yang dipilih</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penulisan ulang persamaan F(x, y) = 0 dan pemilihan peubah tak bebas terhadap peubah bebas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali persamaan implisit, lalu menentukan peubah mana yang akan dinyatakan sebagai fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk F(x, y) = 0 dan F(x, y, z) = 0</li>
    <li>Pemilihan peubah terikat</li>
    <li>Contoh x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan implisit menyatakan hubungan antarbeubah tanpa memisahkan salah satunya. Peubah yang dipilih sebagai fungsi disebut peubah terikat, sedangkan sisanya menjadi peubah bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan seluruh suku ke satu ruas menjadi F(x, y) = 0 (atau F(x, y, z) = 0), lalu tetapkan peubah mana yang dianggap fungsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² = 25 ditulis F(x, y) = x² + y² − 25 = 0 dengan y = y(x) sebagai peubah terikat. Latihan: tulis x² + xy = 4 dalam bentuk F(x, y) = 0 dengan y bergantung x. Kunci: F(x, y) = x² + xy − 4 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tidak mendefinisikan fungsi di sekitar titik tertentu; syaratnya disebut pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan bentuk implisit Buku 01 Bab 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua peubah terikat sekaligus, sehingga persamaannya tidak dapat diturunkan terhadap satu peubah saja.</p>

  </details>

  <details>
  <summary><h3>B. Rumus turunan implisit dy/dx</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa rumus turunan implisit dy/dx = −F_x / F_y untuk kurva F(x, y) = 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dy/dx dengan rumus turunan implisit, lalu memeriksanya dengan penurunan langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan rumus dy/dx = −F_x / F_y dari aturan rantai</li>
    <li>Syarat penyebut F_y ≠ 0 pada titik evaluasi</li>
    <li>Contoh x² + 4y² = 20 di (2, 2) yang memberi dy/dx = −¼</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan implisit dy/dx sama dengan −F_x dibagi F_y. Penyebutnya harus tak nol agar turunannya terdefinisi pada titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari dF = F_x dx + F_y dy = 0 diperoleh dy/dx = −F_x / F_y selama F_y(x, y) ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + 4y² = 20 (F = x² + 4y² − 20) memberi dy/dx = −2x / (8y) = −x/(4y); di (2, 2) bernilai −2/8 = −¼. Latihan: hitung dy/dx dari x² + xy = 4 di titik (2, 0). Kunci: F_x = 2x + y = 4, F_y = x = 2, sehingga dy/dx = −4/2 = −2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai diferensial total untuk menurunkan rumus; rumus diturunkan sekali dan dipakai berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil bagi Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Boelkins dkk., <em>Active Calculus: Multivariable</em> (2018), §10.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda negatif pada hasil bagi, sehingga kemiringannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Turunan implisit pada tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perluasan turunan implisit ke permukaan F(x, y, z) = 0 untuk ∂z/∂x dan ∂z/∂y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ∂z/∂x dari persamaan tiga peubah, lalu memeriksanya dengan satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ∂z/∂x = −F_x/F_z</li>
    <li>Peubah ketiga dianggap tetap</li>
    <li>Contoh x² + y² + z² = 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada persamaan tiga peubah, ∂z/∂x sama dengan −F_x dibagi F_z. Peubah y dianggap tetap selama penurunan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada F(x, y, z) = 0 dengan z = z(x, y) dan F_z ≠ 0: ∂z/∂x = −F_x / F_z dan ∂z/∂y = −F_y / F_z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² + z² = 9 memberi ∂z/∂x = −x/z; di (1, 2, 2) nilainya −½. Latihan: hitung ∂z/∂y di (1, 2, 2) pada permukaan yang sama. Kunci: ∂z/∂y = −y/z = −2/2 = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat dinyatakan sebagai z = f(x, y); bentuk itu dibaca dengan turunan implisit terhadap peubah lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan persamaan bola Bab 2 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan turunan terhadap peubah yang salah, sehingga hasilnya bukan ∂z/∂x.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil implisit dengan penurunan langsung</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa verifikasi hasil turunan implisit dengan menyelesaikan bentuk eksplisit y = f(x) lebih dulu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil turunan implisit dengan memisahkan peubah terlebih dahulu, lalu membandingkan kedua hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung turunan implisit −F_x / F_y</li>
    <li>Membandingkan dengan turunan bentuk eksplisit y(x)</li>
    <li>Contoh x²y + y = 5 yang memberi −10x/(x² + 1)² pada kedua cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila peubah terikatnya dapat dipisahkan, hasil turunan implisit dapat diperiksa dengan menurunkan bentuk eksplisitnya. Kedua hasil harus sama pada titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dy/dx dengan −F_x / F_y, lalu selesaikan y(x) secara eksplisit dan turunkan biasa; cocokkan kedua hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x²y + y = 5, implisit memberi dy/dx = −2xy/(x² + 1); eksplisit y = 5/(x² + 1) memberi −10x/(x² + 1)² = −2xy/(x² + 1) (identik). Latihan: periksa dy/dx dari xy = 6 di (2, 3) secara implisit dan eksplisit. Kunci: implisit −y/x = −3/2; eksplisit (6/x)' = −6/4 = −3/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan pada titik yang tidak dapat dipisahkan; titik itu diperiksa dengan rumus implisit saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan rantai Bab 9. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cabang eksplisit yang salah, sehingga tanda hasilnya berbeda dari hasil implisit.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penyebut nol pada turunan implisit</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas di mana F_y = 0 (garis singgung tegak) sehingga dy/dx implisit gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tempat turunan implisit tidak terdefinisi, lalu menjelaskan arti geometrinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mencari titik pada kurva yang memenuhi F_y = 0</li>
    <li>Makna geometris: garis singgung tegak sejajar sumbu y</li>
    <li>Contoh x² + y² = 16 dengan penyebut nol di (4, 0) dan (−4, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan implisit tidak terdefinisi saat penyebutnya nol. Pada kurva, keadaan itu umumnya menandakan garis singgung tegak di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari titik pada kurva F(x, y) = 0 yang sekaligus memenuhi F_y(x, y) = 0 (atau F_z = 0 pada permukaan 3D).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 16, F_y = 2y = 0 terjadi di (4, 0) dan (−4, 0) sehingga dy/dx tak terdefinisi (singgung tegak). Latihan: cari titik bermasalah dy/dx pada x³ + y² = 8. Kunci: F_y = 2y = 0 → y = 0, x³ = 8 → titik (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lengkungan dan garis normal; keduanya menjadi bahan Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian turunan implisit. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kurva tidak memiliki garis singgung di titik itu, padahal garis singgungnya tegak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Turunan Peubah pada Sistem dengan Batasan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pengali Lagrange dan tanpa optimasi berkendala; kedua alat itu menjadi bahan Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini membedakan turunan parsial biasa dari laju perubahan menyeluruh pada sistem yang terikat persamaan. Batasan membuat peubah tidak bebas, sehingga laju total harus memperhitungkan ketergantungan itu.</p>

  <details>
  <summary><h3>A. Batasan sebagai pengikat peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pengurangan derajat kebebasan saat persamaan batasan g(x, y) = c mengikat dua peubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan pengaruh batasan terhadap kebebasan peubah, lalu menyebutkan jumlah peubah bebas sistemnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu batasan mengurangi satu peubah bebas</li>
    <li>Peubah yang dapat dipilih sebagai peubah bebas</li>
    <li>Contoh x + y = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu persamaan batasan mengurangi satu peubah bebas sistem. Sistem dua peubah dengan satu batasan hanya memiliki satu peubah bebas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan n peubah dan m batasan bebas, tersisa n − m peubah bebas; nyatakan peubah terikat dalam peubah bebas bila memungkinkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua peubah (x, y) dengan satu batasan x + y = 10 menyisakan 2 − 1 = 1 peubah bebas (y = 10 − x). Latihan: tentukan jumlah peubah bebas untuk (x, y, z) dengan batasan x + y + z = 6. Kunci: 3 − 1 = 2 peubah bebas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan batasan yang saling bergantung; seluruh batasan dianggap saling bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 9 dan sistem persamaan Buku 01 Bab 6. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua peubah tetap bebas meskipun ada batasan, sehingga laju totalnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Laju total pada sistem satu batasan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa laju total df/dx saat y terikat oleh batasan, berbeda dari laju parsial ∂f/∂x.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju total fungsi pada sistem satu batasan, lalu membandingkannya dengan turunan parsial biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi batasan sebelum penurunan</li>
    <li>Perbedaan laju total dari turunan parsial</li>
    <li>Contoh f(x, y) = x y dengan x + y = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju total fungsi pada sistem terbatas dihitung setelah batasan disubstitusikan. Hasilnya berbeda dari turunan parsial biasa karena peubah kedua ikut berubah bersama peubah pertama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan y = h(x) dari batasan ke f(x, y) untuk memperoleh F(x) = f(x, h(x)), lalu hitung dF/dx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy dengan x + y = 10 menjadi F(x) = x(10 − x) = 10x − x², sehingga laju total dF/dx = 10 − 2x (bukan ∂f/∂x = y). Latihan: hitung laju total df/dx untuk f(x, y) = x² + y dengan 2x + y = 8. Kunci: F(x) = x² + 8 − 2x → dF/dx = 2x − 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan batasan berbentuk kurva lengkung selain contoh sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan substitusi Bab 4 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial sebagai laju total, sehingga ketergantungan peubah kedua hilang.</p>

  </details>

  <details>
  <summary><h3>C. Rumus laju total dengan aturan rantai</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa rumus aturan rantai untuk laju total df/dx = f_x + f_y(dy/dx) tanpa substitusi awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rumus laju total pada sistem terbatas dengan aturan rantai, lalu memeriksanya dengan substitusi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku f_x dan f_y y'(x)</li>
    <li>Turunan peubah terikat dari batasan</li>
    <li>Contoh f(x, y) = x²y dengan x + y = 10</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju total terhadap x sama dengan f_x ditambah f_y dikali turunan y terhadap x. Turunan y itu diperoleh dari batasan yang menghubungkan kedua peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dy/dx dari batasan g(x, y) = c, lalu df/dx = ∂f/∂x + (∂f/∂y)(dy/dx).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y dengan x + y = 10 (dy/dx = −1) memberi df/dx = 2xy + x²(−1) = 2xy − x². Latihan: hitung df/dx untuk f(x, y) = 3x + 2y² dengan x + y = 5. Kunci: 3 + 4y(−1) = 3 − 4y = 4x − 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan lebih dari satu batasan; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan rantai Bab 9. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku f_y y'(x), sehingga laju totalnya sama dengan turunan parsial.</p>

  </details>

  <details>
  <summary><h3>D. Membaca laju total pada model nyata</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penafsiran laju total sebagai efek bersih pergeseran anggaran atau batasan kapasitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan laju total pada model nyata yang terikat batasan, lalu menjelaskan artinya bagi keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batasan anggaran atau bahan sebagai pengikat</li>
    <li>Tafsir tanda laju total</li>
    <li>Contoh produksi dua barang dengan bahan terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model nyata, batasan biasanya berupa anggaran, bahan, atau waktu. Laju total menunjukkan perubahan hasil ketika satu pilihan diubah sambil batasan tetap dipenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>df/dx = f_x + f_y(dy/dx) mengukur perubahan bersih f per tambahan 1 unit x setelah y wajib berkurang sesuai batasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: produksi P(x, y) = 4x + 3y dengan anggaran x + y = 20 memberi dP/dx = 4 + 3(−1) = 1 (menambah 1 x sambil mengurangi 1 y menaikkan P sebesar 1). Latihan: tafsirkan dC/dx jika C = 5x + 8y dan x + y = 15. Kunci: dC/dx = 5 − 8 = −3 (tiap geser 1 unit ke x menurunkan biaya 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keputusan optimum; penentuan pilihan terbaik menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta model verbal Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan laju total sebagai turunan parsial, sehingga pengaruh batasan tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: batasan yang tidak dapat disubstitusi</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas saat batasan g(x, y) = c sukar dipecah eksplisit sehingga memakai turunan implisit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangani batasan yang tidak dapat disubstitusi secara eksplisit, lalu memakai aturan rantai implisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batasan berbentuk implisit</li>
    <li>Turunan peubah terikat dari aturan implisit</li>
    <li>Contoh x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batasan yang tidak dapat disubstitusi ditangani dengan menurunkan peubah terikatnya secara implisit. Setelah itu laju total dihitung dengan rumus aturan rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dy/dx = −g_x / g_y secara implisit, lalu masukkan ke df/dx = f_x + f_y(−g_x / g_y) untuk g_y ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y dengan x² + y² = 25 (dy/dx = −x/y) memberi df/dx = 1 − x/y; di (3, 4) bernilai 1 − ¾ = ¼. Latihan: hitung df/dx untuk f(x, y) = xy dengan x² + y² = 25 di (3, 4). Kunci: y + x(−x/y) = 4 + 3(−¾) = 7/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batasan yang tidak terdiferensialkan di beberapa titik; titik itu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan turunan implisit Bab 10. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap batasan implisit dapat diabaikan karena tidak dapat disubstitusi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Turunan Parsial pada Fungsi Tiga Peubah dan Ruang Peubah Umum</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan operator diferensial dan tanpa turunan berarah; kedua alat itu menjadi bahan Buku 17.</p>

<p><strong>Catatan:</strong> Bab ini memperluas definisi dan aturan dasar ke fungsi dengan tiga peubah atau lebih. Setiap turunan parsial hanya melibatkan satu peubah bergerak, sedangkan peubah lainnya dikunci.</p>

  <details>
  <summary><h3>A. Turunan parsial fungsi tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perhitungan tiga turunan parsial orde satu f_x, f_y, f_z pada fungsi tiga peubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga turunan parsial fungsi tiga peubah, lalu menafsirkan tiap arahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah bergerak satu per satu</li>
    <li>Lambang f_x, f_y, dan f_z</li>
    <li>Contoh f(x, y, z) = x²y + yz²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tiga peubah memiliki tiga turunan parsial orde satu. Setiap turunannya dihitung dengan mengunci dua peubah lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk f(x, y, z): hitung f_x (kunci y, z tetap), f_y (kunci x, z tetap), dan f_z (kunci x, y tetap).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x²y + yz² memberi f_x = 2xy, f_y = x² + z², dan f_z = 2yz. Latihan: hitung f_x, f_y, f_z dari g(x, y, z) = xyz + z³. Kunci: g_x = yz, g_y = xz, g_z = xy + 3z².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan parsial fungsi bernilai vektor; medan vektor menjadi bahan Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan fungsi tiga peubah Bab 12 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan dua peubah sekaligus, sehingga hasilnya bukan turunan parsial terhadap satu peubah.</p>

  </details>

  <details>
  <summary><h3>B. Aturan dasar pada fungsi tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penerapan aturan jumlah, kali, dan bagi pada fungsi tiga peubah w = f(x, y, z).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan jumlah, hasil kali, dan hasil bagi pada fungsi tiga peubah, lalu memeriksa hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan yang sama berlaku per peubah</li>
    <li>Hasil kali tiga faktor</li>
    <li>Contoh f(x, y, z) = x y z + x²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan jumlah, hasil kali, dan hasil bagi berlaku sama pada fungsi tiga peubah. Setiap aturan diterapkan dengan mengunci dua peubah lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Semua aturan turunan satu peubah berlaku identik untuk tiap peubah dengan dua peubah lainnya diperlakukan sebagai konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = xyz + x² memberi f_x = yz + 2x, f_y = xz, dan f_z = xy. Latihan: hitung f_y dan f_z dari g(x, y, z) = x²yz / (y + 1). Kunci: g_y = x²z / (y + 1)² dan g_z = x²y / (y + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali empat faktor sekaligus; bentuk itu dipecah menjadi beberapa hasil kali.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan dasar Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan semua faktor pada hasil kali, sehingga muncul suku yang tidak seharusnya ada.</p>

  </details>

  <details>
  <summary><h3>C. Diferensial total fungsi tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa diferensial total tiga peubah df = f_x dx + f_y dy + f_z dz untuk taksiran perubahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun diferensial total fungsi tiga peubah, lalu menaksir perubahannya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga suku sumbangan perubahan</li>
    <li>Penaksiran perubahan kecil gabungan</li>
    <li>Contoh f(x, y, z) = x² + y² + z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial total fungsi tiga peubah menjumlahkan tiga suku, masing-masing berupa turunan parsial dikali perubahan kecil peubahnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi (f_x, f_y, f_z) di titik (x₀, y₀, z₀) lalu hitung df = f_x dx + f_y dy + f_z dz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² di (1, 2, 2) dengan dx = dy = dz = 0,01 memberi df = 2(0,01) + 4(0,01) + 4(0,01) = 0,10. Latihan: susun df dari g(x, y, z) = xy + 2z di (2, 3, 1) dengan dx = 0,1, dy = −0,1, dz = 0,2. Kunci: 3(0,1) + 2(−0,1) + 2(0,2) = 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial total pada fungsi lebih dari tiga peubah; polanya hanya disebut sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial total Bab 7. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan salah satu suku, sehingga sumbangan satu peubah hilang dari taksiran.</p>

  </details>

  <details>
  <summary><h3>D. Turunan orde dua pada tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa sembilan turunan parsial orde dua fungsi tiga peubah dan kekomutan turunan campuran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan orde dua fungsi tiga peubah, lalu menyebutkan banyaknya turunan yang mungkin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sembilan turunan orde dua</li>
    <li>Kekomutan pada fungsi mulus</li>
    <li>Contoh f(x, y, z) = x²y + z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi tiga peubah memiliki sembilan turunan parsial orde dua. Pada fungsi mulus, turunan campuran dengan urutan berbeda memberi hasil sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terdapat 3 turunan murni (f_xx, f_yy, f_zz) dan 6 campuran; jika kontinu, f_xy = f_yx, f_xz = f_zx, dan f_yz = f_zy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x²y + z² memberi f_xx = 2y, f_xy = f_yx = 2x, dan f_zz = 2. Latihan: hitung f_yz dan f_zy dari g(x, y, z) = x²yz + y³. Kunci: g_yz = g_zy = x².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan orde tiga; pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orde dua Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya tiga turunan orde dua, padahal seluruhnya ada sembilan.</p>

  </details>

  <details>
  <summary><h3>E. Turunan parsial pada ruang peubah umum</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perluasan notasi turunan parsial ke fungsi n peubah f(x₁, x₂, ..., xₙ).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun turunan parsial fungsi n peubah, lalu menjelaskan pola yang berlaku umum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lambang f_xi untuk peubah ke-i</li>
    <li>Penguncian n − 1 peubah lainnya</li>
    <li>Contoh f(x₁, x₂, x₃, x₄) = x₁x₂ + x₃x₄</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi n peubah memiliki n turunan parsial orde satu. Setiap turunannya dihitung dengan mengunci n − 1 peubah lainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>∂f/∂xᵢ dihitung dengan mengunci seluruh n − 1 peubah xⱼ (j ≠ i) sebagai konstanta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x₁, x₂, x₃, x₄) = x₁x₂ + x₃x₄ memberi f_x₁ = x₂, f_x₂ = x₁, f_x₃ = x₄, dan f_x₄ = x₃. Latihan: hitung ∂g/∂x₂ dan ∂g/∂x₃ dari g(x₁, x₂, x₃) = x₁² + 3x₂x₃ − x₃². Kunci: ∂g/∂x₂ = 3x₃ dan ∂g/∂x₃ = 3x₂ − 2x₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi matriks Jacobi; notasi itu hanya disebut sebagai cara penulisan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola turunan parsial Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan peubah yang tidak muncul pada suku, sehingga hasilnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: peubah yang tidak muncul dan turunan nol</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas di mana suatu peubah tidak muncul dalam rumus sehingga turunan parsialnya nol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan turunan parsial yang bernilai nol karena peubahnya tidak muncul, lalu menjelaskan artinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan nol pada peubah yang tidak muncul</li>
    <li>Tafsir nol sebagai tidak peka terhadap peubah itu</li>
    <li>Contoh f(x, y, z) = x + y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial terhadap peubah yang tidak muncul pada rumus bernilai nol. Artinya, nilai fungsi tidak berubah ketika peubah itu bergerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f(x, y, z) tidak memuat z, maka seluruh f bergantung konstan terhadap z sehingga ∂f/∂z ≡ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x + y memberi ∂f/∂z = 0 di seluruh R³. Latihan: tentukan ∂g/∂y dan ∂g/∂z dari g(x, y, z) = x² + y². Kunci: ∂g/∂y = 2y dan ∂g/∂z = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan nol pada seluruh titik versus nol pada satu titik; keduanya dibedakan lewat pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian tiga peubah. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap turunan terhadap peubah yang tidak muncul sebagai satu, sehingga tafsirnya terbalik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pemeriksaan Keterdiferensialan dan Hubungannya dengan Kekontinuan</h2></summary>

<p><strong>Batas bab:</strong> Tanpa bukti epsilon-delta formal dan tanpa gradien; pemeriksaan memakai batas sisa terhadap jarak seperti pada Bab 6.</p>

<p><strong>Catatan:</strong> Bab ini menilai kapan sebuah fungsi dijamin dapat didiferensialkan dan bagaimana hubungannya dengan kekontinuan. Urutan pemeriksaannya tetap: kontinuitas, keberadaan turunan parsial, lalu batas sisa terhadap jarak.</p>

  <details>
  <summary><h3>A. Keterdiferensialan penuh menjamin kekontinuan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa implikasi bahwa keterdiferensialan penuh selalu menjamin kekontinuan, namun tidak sebaliknya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa keterdiferensialan penuh menjamin kekontinuan, lalu menyebutkan arah implikasi yang tidak berlaku balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterdiferensialan sebagai syarat lebih kuat</li>
    <li>Kekontinuan tidak menjamin keterdiferensialan</li>
    <li>Contoh f(x, y) = |x| di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi yang terdiferensialkan penuh di satu titik pasti kontinu di titik itu. Sebaliknya, fungsi yang kontinu belum tentu terdiferensialkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terdiferensialkan penuh ⇒ kontinu (teorema); kontinu ⇏ terdiferensialkan (mis. sudut tajam |x|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² terdiferensialkan penuh sehingga kontinu di (0, 0), sedangkan g(x, y) = |x| kontinu di (0, 0) tetapi tidak terdiferensialkan karena g_x(0, 0) tak ada. Latihan: uji h(x, y) = √(x² + y²) di (0, 0). Kunci: kontinu di (0, 0) (lim = 0), tetapi tak terdiferensialkan (ujung kerucut tajam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan implikasi itu secara formal; implikasi dipakai sebagai urutan pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kekontinuan Bab 1 dan ketakterturunan Bab 6. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi terdiferensialkan karena kontinu, padahal implikasinya tidak berlaku balik.</p>

  </details>

  <details>
  <summary><h3>B. Urutan pemeriksaan keterdiferensialan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa prosedur tiga langkah untuk menguji keterdiferensialan penuh di titik (a, b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan urutan pemeriksaan keterdiferensialan, lalu menyimpulkan pada langkah yang pertama gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga langkah berurutan: kontinuitas, parsial ada, galat linear/r menuju nol</li>
    <li>Syarat cukup cepat: kontinuitas f_x dan f_y</li>
    <li>Contoh (x² − y²)/(x² + y²) yang langsung gugur di langkah pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan keterdiferensialan dijalankan berurutan: kontinuitas, keberadaan turunan parsial, lalu batas sisa terhadap jarak. Kegagalan pada satu langkah sudah cukup untuk menghentikan pemeriksaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: cek kontinu; Langkah 2: cek f_x, f_y ada; Langkah 3: cek f_x, f_y kontinu (syarat cukup) atau lim_{(h,k)-&gt;(0,0)} [Δf − f_x h − f_y k]/√(h²+k²) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x² − y²)/(x² + y²) (f(0,0)=0) gagal di Langkah 1 karena tak kontinu di (0, 0), sehingga langsung tidak terdiferensialkan. Latihan: uji langkah 1–3 pada g(x, y) = 3x² + 2xy di (1, 1). Kunci: g_x = 6x + 2y dan g_y = 2x kontinu di (1, 1), jadi terdiferensialkan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan pada daerah; pemeriksaan selalu dilakukan di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan ketakterturunan Bab 6. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa batas sisa lebih dahulu, sehingga langkah yang lebih sederhana terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan turunan parsial dari diferensial penuh</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa jebakan bahwa keberadaan f_x dan f_y saja belum cukup menjamin keterdiferensialan penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keberadaan turunan parsial dari keterdiferensialan penuh, lalu menjelaskan akibatnya bagi pendekatan linear.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial sebagai syarat lemah</li>
    <li>Diferensial penuh sebagai syarat pendekatan linear</li>
    <li>Contoh xy/(x² + y²) dan x² + y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan turunan parsial hanya menyatakan perilaku pada arah sumbu. Pendekatan linear yang sah memerlukan keterdiferensialan penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keberadaan f_x(a, b) dan f_y(a, b) hanyalah syarat perlu; perlu pula Δf − (f_x h + f_y k) = o(√(h² + k²)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) (f(0,0)=0) punya f_x(0,0) = 0 dan f_y(0,0) = 0, namun sepanjang y = x nilainya ½ ≠ 0 sehingga tak kontinu dan tak terdiferensialkan. Latihan: cek g(x, y) = ³√(xy) di (0, 0). Kunci: g_x(0,0) = g_y(0,0) = 0, tetapi sepanjang y = x memberi |x|^{2/3}/(√2|x|) → ∞ (gagal diferensial penuh).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pendekatan linear orde dua; bentuk itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta pendekatan linear Bab 7. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial sebagai koefisien pendekatan linear tanpa memeriksa keterdiferensialan penuh.</p>

  </details>

  <details>
  <summary><h3>D. Keterdiferensialan pada fungsi tiga peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa syarat cukup keterdiferensialan pada fungsi tiga peubah w = f(x, y, z).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa keterdiferensialan penuh fungsi tiga peubah, lalu menyebutkan tambahan syarat dibandingkan fungsi dua peubah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga turunan parsial yang harus ada</li>
    <li>Sisa terhadap jarak ruang</li>
    <li>Contoh f(x, y, z) = x² + y² + z²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterdiferensialan penuh fungsi tiga peubah memerlukan ketiga turunan parsial dan batas sisa terhadap jarak ruang. Struktur pemeriksaannya sama dengan dua peubah, hanya jumlah sukunya bertambah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika f_x, f_y, dan f_z ada serta kontinu pada bola terbuka sekitar (a, b, c), maka f terdiferensialkan penuh di (a, b, c).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² memiliki f_x = 2x, f_y = 2y, f_z = 2z yang kontinu di seluruh R³, sehingga terdiferensialkan penuh di mana-mana. Latihan: periksa keterdiferensialan g(x, y, z) = xy / (z − 1) di (1, 2, 3). Kunci: di (1, 2, 3) penyebut z − 1 = 2 ≠ 0 sehingga semua parsial kontinu; terdiferensialkan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi tiga peubah yang gagal hanya di satu kurva; bentuk itu hanya disebut sebagai kasus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan fungsi tiga peubah Bab 12. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa dua turunan parsial saja pada fungsi tiga peubah, sehingga satu arah terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: keterdiferensialan yang bergantung pada titik</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perubahan status keterdiferensialan antara titik singular (0, 0) dan titik reguler (a, b) ≠ (0, 0).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tempat keterdiferensialan gagal, lalu menyatakan akibatnya bagi pemakaian turunan di sekitar titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengujian titik singular lewat arah pendekatan</li>
    <li>Pengujian titik reguler lewat kontinuitas turunan parsial</li>
    <li>Contoh x³/(x² + y²) yang gagal di (0, 0) tetapi mulus di (1, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterdiferensialan dapat bergantung pada titik yang diperiksa. Sebuah fungsi dapat terdiferensialkan di semua titik kecuali satu titik bermasalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f_x(0, 0) dan f_y(0, 0) terlebih dulu, lalu uji lim_{(h,k)-&gt;(0,0)} [Δf − f_x(0,0)h − f_y(0,0)k] / √(h² + k²) = 0; untuk titik reguler (a, b) ≠ (0, 0), periksa kontinuitas f_x dan f_y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³/(x² + y²) (f(0,0)=0) memiliki f_x(0,0) = 1 dan f_y(0,0) = 0, namun [Δf − 1·h − 0·k]/r = cos³θ − cos θ = −cos θ sin²θ yang bergantung θ (gagal di (0, 0)); sebaliknya di (1, 1) penyebut 2 ≠ 0 dan f_x, f_y kontinu sehingga terdiferensialkan. Latihan: uji keterdiferensialan f di (0, 2). Kunci: di (0, 2) penyebut 4 ≠ 0 dan f_x, f_y kontinu, sehingga terdiferensialkan penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas himpunan titik gagal yang membentuk kurva; seluruh contoh gagal di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan D serta menutup rangkaian keterdiferensialan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio sisa cukup dihitung sebagai Δf/r tanpa mengurangkan suku linear f_x(0,0)h + f_y(0,0)k terlebih dahulu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Diferensial Total dalam Model Fisika dan Ekonomi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan model dinamik dan tanpa optimasi; perubahan model dibaca pada satu titik dengan perubahan kecil.</p>

<p><strong>Catatan:</strong> Bab ini memakai diferensial total untuk memperkirakan perubahan model yang dipengaruhi banyak peubah. Setiap model dibaca sebagai rumus, ditaksir perubahannya, lalu tafsirnya diperiksa dengan satuan.</p>

  <details>
  <summary><h3>A. Menaksir perubahan besaran fisika</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penggunaan diferensial total untuk menaksir perubahan besaran fisika (volume, energi, hambatan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir perubahan besaran fisika dari perubahan kecil peubahnya, lalu memeriksa satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus fisika sebagai fungsi beberapa peubah</li>
    <li>Penaksiran dengan diferensial total</li>
    <li>Contoh volume silinder πr²h</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran fisika yang bergantung beberapa peubah ditaksir perubahannya dengan diferensial total. Satuannya diperiksa agar tafsirnya tetap sah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus fisika Q(x, y), hitung ∂Q/∂x dan ∂Q/∂y, lalu dQ = (∂Q/∂x) dx + (∂Q/∂y) dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume silinder V = πr²h dengan r = 2, h = 5, dr = 0,1, dh = 0,2 memberi dV = 2πrh dr + πr² dh = 2π(2)(5)(0,1) + π(4)(0,2) = 2,8π. Latihan: taksir perubahan luas selimut silinder A = 2πrh untuk r = 3, h = 4, dr = 0,05, dh = −0,1. Kunci: dA = 2π(4)(0,05) + 2π(3)(−0,1) = −0,2π.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian pengukuran secara statistik; seluruh perubahan dibaca sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan rumus volume Buku 01 Bab 10. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sumbangan perubahan tanpa memeriksa satuan tiap suku.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir perubahan besaran ekonomi</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa aplikasi diferensial total pada fungsi pendapatan dan biaya dalam ekonomi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir perubahan besaran ekonomi dengan diferensial total, lalu menafsirkannya sebagai laju pendapatan atau biaya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pendapatan dua barang</li>
    <li>Sumbangan perubahan tiap barang</li>
    <li>Contoh pendapatan P(x, y) = 30x + 45y + xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran ekonomi seperti pendapatan dan biaya dibaca sebagai fungsi beberapa peubah. Diferensial total menaksir perubahannya ketika beberapa peubah bergerak bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>dP = (∂P/∂x) dx + (∂P/∂y) dy mengukur taksiran perubahan pendapatan atau biaya saat dua masukan berubah serentak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(x, y) = 30x + 45y + xy di (10, 20) dengan dx = 1, dy = 1 memberi dP = (30 + 20)(1) + (45 + 10)(1) = 105. Latihan: taksir perubahan biaya C(x, y) = 10x + 15y + 0,5xy dari (10, 10) saat dx = 2 dan dy = −1. Kunci: dC = 15(2) + 20(−1) = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas elastisitas permintaan; besaran itu hanya disebut sebagai perbandingan laju.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan model verbal Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Boelkins dkk., <em>Active Calculus: Multivariable</em> (2018), §10.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sumbangan perubahan pada titik yang salah, sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Membaca koefisien diferensial sebagai laju nyata</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penafsiran koefisien dx dan dy pada diferensial total sebagai laju marjinal di titik kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca koefisien diferensial total sebagai laju nyata, lalu menjelaskan artinya bagi model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien tiap peubah sebagai laju parsial</li>
    <li>Tafsir koefisien pada titik tertentu</li>
    <li>Contoh biaya marginal dua bahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien tiap peubah pada diferensial total adalah turunan parsial di titik itu. Nilainya dibaca sebagai laju nyata perubahan model terhadap peubah tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dC = a dx + b dy di (x₀, y₀), koefisien a = ∂C/∂x dan b = ∂C/∂y adalah tambahan biaya per 1 unit tambahan masukan terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C(x, y) = 4x + 6y + 0,5xy di (20, 10), dC = 9 dx + 16 dy; angka 9 berarti biaya naik 9 per unit x dan 16 per unit y. Latihan: tafsirkan dP = 25 dx + 18 dy pada fungsi laba P(x, y). Kunci: laba naik ~25 per tambahan 1 unit x dan ~18 per tambahan 1 unit y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koefisien yang berubah tanda di sekitar titik lain; tafsir dibatasi pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir laju Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan koefisien hasil diferensial sebagai nilai fungsi, padahal koefisien itu laju.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa taksiran dengan hitungan langsung</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa akurasi taksiran diferensial total dengan menghitung selisih sejati ΔQ = Q_baru − Q_lama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa taksiran diferensial dengan hitungan langsung, lalu menyimpulkan apakah taksirannya memadai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung taksiran diferensial dQ</li>
    <li>Menghitung selisih nilai sejati ΔQ</li>
    <li>Contoh K = ½mv² dengan dK = 30 dan ΔK sejati = 31,525</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran diferensial diperiksa dengan menghitung perubahan sebenarnya. Penyimpangan relatif yang kecil menunjukkan taksiran memadai untuk perubahan kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dQ dan ΔQ = Q(x₀ + dx, y₀ + dy) − Q(x₀, y₀), lalu ukur galat selisih |ΔQ − dQ|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: energi kinetik K = ½mv² untuk m = 4, v = 10, dm = 0,2, dv = 0,5 memberi dK = ½(100)(0,2) + 4(10)(0,5) = 30, sedangkan ΔK sejati = ½(4,2)(10,5²) − 200 = 31,525 (selisih 1,525). Latihan: bandingkan dL dan ΔL luas L = xy dari (10, 5) ke (10,2; 5,1). Kunci: dL = 5(0,2) + 10(0,1) = 2; ΔL = 52,02 − 50 = 2,02.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koreksi orde kedua; koreksi itu hanya disebut sebagai sumber penyimpangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan hasil Bab 17 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran selalu tepat untuk perubahan besar, sehingga penyimpangannya tidak diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: model dengan peubah yang saling bergantung</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas di mana dua peubah terikat satu sama lain sehingga tidak boleh divariasikan bebas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali model dengan peubah saling bergantung, lalu memilih alat yang tepat untuk menaksir perubahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan peubah sebagai batasan</li>
    <li>Pemakaian aturan rantai sebagai ganti diferensial total</li>
    <li>Contoh volume dengan tinggi bergantung jari-jari</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila peubah model saling bergantung, diferensial total yang menganggapnya bebas memberi taksiran terlalu besar. Aturan rantai dipakai untuk memperhitungkan ketergantungan itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika y = φ(x), substitusi dulu atau pakai dy = φ'(x) dx sebelum menghitung perubahan total dQ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada silinder V = πr²h dengan syarat tetap h = 2r, V(r) = 2πr³ sehingga dV = 6πr² dr (bukan dr dan dh terpisah). Latihan: taksir dL persegi panjang L = xy dengan syarat y = 3x saat x = 4 dan dx = 0,1. Kunci: L = 3x² → dL = 6x dx = 24(0,1) = 2,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan lebih dari satu batasan; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan rantai Bab 9. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai diferensial total pada peubah yang sebenarnya terikat, sehingga taksirannya berlebih.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum Turunan Parsial dan Diferensial Total</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan kekeliruan pada integral lipat dan medan vektor; kekeliruan itu dibahas pada Buku 19 sampai Buku 21.</p>

<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan yang paling sering muncul pada turunan parsial dan diferensial total. Setiap kekeliruan disertai pemeriksa sederhana agar dapat ditemukan sebelum jawaban dikumpulkan.</p>

  <details>
  <summary><h3>A. Mengunci peubah yang seharusnya bergerak</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kesalahan umum mengikutsertakan turunan peubah yang seharusnya dikunci sebagai konstanta.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan penguncian peubah, lalu memperbaikinya dengan menyebut arah turunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah turunan yang tidak sesuai lambang</li>
    <li>Peubah yang dikunci berubah tanpa disadari</li>
    <li>Contoh ∂/∂x dari x²y yang ditulis 2xy²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekeliruan penguncian muncul bila peubah yang seharusnya bergerak justru dikunci, atau sebaliknya. Lambang turunan menunjukkan peubah mana yang bergerak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menurunkan terhadap x, tandai y sebagai konstanta c; periksa ulang apakah ada turunan y yang keliru muncul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∂/∂x(x²y) = 2xy (y tetap), bukan 2xy + x²(dy/dx) atau 2xy². Latihan: tentukan ∂/∂y(x²y + y³) dan jelaskan perlakuan terhadap x. Kunci: x² + 3y²; x² diperlakukan sebagai koefisien konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekeliruan notasi turunan total; pembahasan dibatasi pada lambang parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 2 dan aturan dasar Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan peubah yang dikunci, sehingga muncul pangkat yang tidak seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Mencampur notasi turunan parsial dan total</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ketepatan pemakaian lambang ∂ (parsial, fungsi banyak peubah) versus d (total, satu parameter t).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan notasi turunan parsial dari turunan total, lalu memilih notasi yang sesuai dengan pertanyaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lambang ∂ untuk satu arah</li>
    <li>Lambang d untuk satu peubah saja</li>
    <li>Contoh dz/dt pada z = x(t)y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lambang ∂ dipakai untuk turunan terhadap satu peubah dengan peubah lain dikunci. Lambang d dipakai bila fungsi hanya bergantung pada satu peubah, termasuk setelah substitusi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ∂z/∂x bila z masih bergantung pada lebih dari satu peubah bebas; gunakan dz/dt bila semua peubah akhirnya bergantung pada satu parameter t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = xy dengan x = x(t), y tetap = 2 menulis dz/dt = 2x'(t), bukan ∂z/∂t. Latihan: tentukan lambang turunan w = x² + y² dengan x = cos t, y = sin t terhadap t. Kunci: dw/dt (turunan total, bukan ∂w/∂t).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi turunan tingkat tinggi secara rinci; notasi itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 9 dan notasi turunan Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lambang ∂ pada fungsi satu peubah, sehingga arti lambangnya menjadi kabur.</p>

  </details>

  <details>
  <summary><h3>C. Menjumlahkan galat tanpa nilai mutlak</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kesalahan membiarkan tanda negatif pada penaksiran batas galat terburuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan penjumlahan galat tanpa nilai mutlak, lalu memperbaikinya dengan batas terburuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanda mutlak wajib dipasang pada setiap suku galat</li>
    <li>Galat berlawanan tanda tetap dijumlahkan untuk skenario terburuk</li>
    <li>Contoh luas 5 × 8 dengan galat 0,1 dan 0,2 yang memberi batas 1,8</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hasil harus dijumlahkan dengan nilai mutlak agar sumbangannya tidak saling meniadakan. Penjumlahan tanpa nilai mutlak memberi batas yang terlalu kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas galat terburuk selalu menjumlahkan nilai mutlak: Δf_maks = |∂f/∂x|·|Δx| + |∂f/∂y|·|Δy|, tidak boleh saling mengurangi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas L = xy pada (5 ± 0,1, 8 ± 0,2) punya ΔL_maks = 8(0,1) + 5(0,2) = 1,8 (bukan |0,8 − 1,0| = 0,2). Latihan: hitung Δf_maks untuk f = x − y dengan |Δx| = 0,3 dan |Δy| = 0,4. Kunci: |1|(0,3) + |−1|(0,4) = 0,7.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat yang saling bergantung secara statistik; seluruh galat dibaca sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai propagasi galat Bab 8 dan nilai mutlak Buku 01 Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat berlawanan tanda saling meniadakan, sehingga batas galat dilaporkan terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan keterdiferensialan dari turunan parsial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kekeliruan menyimpulkan fungsi terdiferensialkan penuh hanya karena f_x dan f_y ada.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan penyimpulan keterdiferensialan, lalu memperbaikinya dengan pemeriksaan sisa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial sebagai syarat lemah</li>
    <li>Pemeriksaan sisa terhadap jarak</li>
    <li>Contoh xy/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan turunan parsial tidak menjamin keterdiferensialan penuh. Pemeriksaan tambahan berupa batas sisa terhadap jarak diperlukan sebelum menyimpulkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan berhenti setelah menemukan f_x(a, b) dan f_y(a, b); selalu periksa kekontinuan f serta kekontinuan f_x, f_y di sekitar (a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 2xy/(x² + y²) (f(0,0)=0) memiliki f_x(0,0) = f_y(0,0) = 0, namun nilai sepanjang y = x adalah 1 ≠ 0 sehingga tidak terdiferensialkan. Latihan: apakah g(x, y) = |x| + |y| terdiferensialkan di (0, 0)? Kunci: tidak, bahkan g_x(0,0) dan g_y(0,0) tidak ada.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti formal keterdiferensialan; pemeriksaan memakai batas sisa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai keterdiferensialan Bab 13 dan ketakterturunan Bab 6. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap turunan parsial yang ada sudah cukup, sehingga pendekatan linear dipakai pada fungsi yang tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum jawaban dikumpulkan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa daftar periksa empat butir untuk mendeteksi dan memperbaiki galat hitung atau notasi jawaban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban turunan sudah layak dikumpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat butir audit kesalahan: peubah kunci, lambang ∂ vs d, tanda mutlak galat, dan syarat domain</li>
    <li>Mendeteksi kekeliruan pada jawaban yang sudah jadi</li>
    <li>Contoh audit koreksi ∂/∂x(x²y) = 2xy² menjadi 2xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum jawaban disahkan, empat sumber kesalahan diperiksa ulang: ketepatan peubah kunci, lambang ∂ vs d, tanda mutlak galat, dan syarat penyebut/domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa empat butir: (1) pastikan peubah kunci tidak ikut diturunkan, (2) bedakan ∂ (banyak peubah) dari d (satu parameter), (3) pasang nilai mutlak pada tiap suku galat, (4) cek penyebut ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim ∂/∂x(x²y) = 2xy² gagal di butir 1 karena y dikunci seharusnya tetap pangkat 1, sehingga perbaikan yang benar adalah 2xy. Latihan: audit klaim batas galat luas 5 × 8 (galat sisi 0,1 dan 0,2) sebesar |0,8 − 1,0| = 0,2. Kunci: gagal butir 3 (tanda mutlak); seharusnya 8(0,1) + 5(0,2) = 1,8.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian jawaban secara formal; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melampaui daftar periksa karena jawaban tampak wajar, sehingga kekeliruan tanda tetap lolos.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Peta Alat: Parsial, Total, Implisit, dan Rantai</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rumus baru pada bab ini; seluruh perhitungan memakai alat yang sudah dibangun pada Bab 2 sampai Bab 14.</p>

<p><strong>Catatan:</strong> Bab ini menyusun keputusan pemilihan alat turunan berdasarkan bentuk masalahnya. Empat alat utama dipetakan: turunan parsial, diferensial total, turunan implisit, dan aturan rantai.</p>

  <details>
  <summary><h3>A. Ciri masalah yang memerlukan turunan parsial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ciri soal yang diselesaikan dengan turunan parsial: hanya satu masukan berubah, lainnya tetap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri masalah yang cukup diselesaikan dengan turunan parsial, lalu memilihnya sebagai alat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan tentang satu arah saja</li>
    <li>Peubah lain benar-benar dikunci</li>
    <li>Contoh laju biaya terhadap satu bahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial dipilih bila pertanyaannya hanya menyangkut satu arah dan peubah lainnya memang tetap. Alat ini paling sederhana sehingga dipilih lebih dahulu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika soal menanyakan laju perubahan saat satu peubah digeser dan semua peubah lain dikunci konstan, pilih ∂f/∂xᵢ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tambahan biaya C(x, y) per 1 unit bahan x sementara bahan y tetap diselesaikan dengan ∂C/∂x. Latihan: tentukan alat untuk mencari laju perubahan suhu T(x, y) ke arah timur (x berubah, y tetap). Kunci: turunan parsial ∂T/∂x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi operator; seluruh pemilihan alat dijelaskan lewat ciri masalah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 2 dan tafsir laju Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai diferensial total untuk pertanyaan satu arah, sehingga jawabannya berlebih.</p>

  </details>

  <details>
  <summary><h3>B. Ciri masalah yang memerlukan diferensial total</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ciri soal yang diselesaikan dengan diferensial total: banyak masukan berubah kecil serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri masalah yang memerlukan diferensial total, lalu menyusun perhitungannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beberapa peubah berubah bersamaan</li>
    <li>Pertanyaan tentang perubahan gabungan</li>
    <li>Contoh taksiran perubahan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial total dipilih bila beberapa peubah berubah bersamaan dan yang ditanyakan perubahan gabungannya. Alat ini menjumlahkan sumbangan tiap peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika soal meminta taksiran perubahan Δf atau batas galat saat beberapa peubah berubah kecil bersamaan, pilih df = Σ (∂f/∂xᵢ) dxᵢ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menaksir perubahan volume balok V = pℓt saat p, ℓ, t sama-sama menyusut sedikit memakai dV = ℓt dp + pt dℓ + pℓ dt. Latihan: tentukan alat untuk menaksir perubahan luas selimut silinder A = 2πrh saat r dan h berubah 0,05. Kunci: diferensial total dA = 2πh dr + 2πr dh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial orde dua; taksiran dibatasi pada orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan aplikasi Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial pada masalah perubahan gabungan, sehingga sumbangan peubah lain hilang.</p>

  </details>

  <details>
  <summary><h3>C. Ciri masalah yang memerlukan turunan implisit</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ciri soal yang memakai turunan implisit: peubah terikat dalam persamaan F(x, y) = 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri masalah yang memerlukan turunan implisit, lalu menerapkannya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan berbaur F(x, y) = 0 tanpa bentuk eksplisit</li>
    <li>Penggunaan langsung rumus −F_x / F_y</li>
    <li>Contoh 2x² + y² = 18 di (1, 4) dengan kemiringan −½</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan implisit dipilih bila peubah terikatnya tidak dapat atau tidak perlu dipisahkan. Alat ini juga dipakai saat yang ditanyakan hanya kemiringan di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika peubah terikat tidak mudah diisolasi dari persamaan F(x, y) = 0 atau F(x, y, z) = 0, gunakan −F_x / F_y (atau −F_x / F_z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kemiringan kurva 2x² + y² = 18 di (1, 4) dihitung implisit: dy/dx = −4x/(2y) = −2x/y = −2(1)/4 = −½. Latihan: hitung dy/dx dari x³ + xy + y² = 7 di (1, 2). Kunci: F_x = 3x² + y = 5, F_y = x + 2y = 5, jadi dy/dx = −5/5 = −1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan cabang pada persamaan yang bercabang; pemilihan diserahkan pada titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan implisit Bab 10. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan peubah pada persamaan yang bercabang lalu memakai cabang yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Ciri masalah yang memerlukan aturan rantai</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa ciri soal yang memakai aturan rantai: peubah masukan bergantung pada parameter waktu atau koordinat baru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri masalah yang memerlukan aturan rantai, lalu menyusun suku tiap jalur.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah perantara yang bergantung peubah lain</li>
    <li>Jumlah suku mengikuti jumlah jalur</li>
    <li>Contoh biaya dengan dua bahan bergantung waktu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan rantai dipilih bila peubah fungsi sendiri bergantung pada peubah lain. Jumlah sukunya mengikuti jumlah jalur ketergantungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika z = f(x, y) sedangkan x dan y bergantung pada t (atau s, t), gunakan dz/dt = f_x x' + f_y y'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya C(x, y) dengan x(t) dan y(t) berubah terhadap waktu t memakai dC/dt = C_x x'(t) + C_y y'(t). Latihan: susun dP/dt jika P(x, y) = 2x + 3y² dengan x = t² dan y = 2t. Kunci: dP/dt = 2(2t) + 6y(2) = 4t + 12(2t) = 28t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan rantai pada fungsi bernilai vektor; bentuk itu menjadi bahan Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 9 dan laju terbatas Bab 11. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketergantungan peubah perantara, sehingga satu suku hilang.</p>

  </details>

  <details>
  <summary><h3>E. Peta keputusan dan pemeriksaan silang</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa strategi pemilihan alat serta verifikasi silang antara dua metode yang setara.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai peta keputusan pemilihan alat, lalu memeriksa hasilnya dengan alat kedua bila mungkin.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan pertanyaan pemilihan alat</li>
    <li>Pemeriksaan silang dengan substitusi langsung</li>
    <li>Contoh soal gabungan dua alat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peta keputusan memilih alat lewat tiga pertanyaan berurutan: berapa peubah berubah, apakah peubah terikat, dan apakah ada peubah perantara. Pemeriksaan silang memakai alat kedua bila hasilnya dapat dihitung dua cara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah soal meminta laju satu peubah (parsial), perubahan kecil bersama (diferensial), persamaan tercampur (implisit), atau berparameter (rantai); cek silang bila dua jalur tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + y dengan x = 3t, y = t² memberi aturan rantai 2x(3) + 1(2t) = 20t, cocok dengan turunan langsung (9t² + t²)' = 20t. Latihan: pilih alat dan cek silang laju z = xy untuk x = t, y = 4t. Kunci: aturan rantai memberi y(1) + x(4) = 8t; substitusi (4t²)' = 8t (cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan lebih dari dua alat sekaligus; soal seperti itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan pemeriksaan Bab 17 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alat tanpa memeriksa silang, sehingga kekeliruan pemilihan alat tidak terdeteksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Latihan Terpadu Turunan Parsial Orde Satu dan Orde Dua</h2></summary>

<p><strong>Batas bab:</strong> Tanpa soal optimasi dan tanpa turunan berarah; kedua jenis soal itu menjadi bahan Buku 17 dan Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini menggabungkan turunan orde satu dan orde dua dalam satu kumpulan soal berjenjang. Setiap butir meminta beberapa turunan sekaligus, dan pemeriksaannya dilakukan pada satu titik yang sama.</p>

  <details>
  <summary><h3>A. Latihan orde satu pada polinomial dua peubah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kelancaran menghitung f_x dan f_y pada polinomial dua peubah di suatu titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua turunan parsial orde satu polinomial dua peubah, lalu memeriksanya di satu titik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan suku demi suku</li>
    <li>Substitusi titik setelah penurunan</li>
    <li>Contoh f(x, y) = x³y² − 2xy + 5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial dua peubah diturunkan suku demi suku dengan mengunci peubah lain. Pemeriksaan dilakukan dengan memasukkan satu titik yang mudah dihitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turunkan tiap suku xᵐyⁿ terhadap x lalu terhadap y secara terpisah, kemudian substitusi titik (x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³y² − 2xy + 5 memberi f_x = 3x²y² − 2y dan f_y = 2x³y − 2x; di (1, 1) bernilai 1 dan 0. Latihan: hitung f_x(2, 1) dan f_y(2, 1) untuk g(x, y) = x²y³ − 3x + 4y. Kunci: g_x = 2xy³ − 3 = 1; g_y = 3x²y² + 4 = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas polinomial berderajat lebih dari empat; derajat itu sudah cukup melatih seluruh aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan dasar Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan konstanta 5 menjadi 5 lagi, padahal turunannya nol.</p>

  </details>

  <details>
  <summary><h3>B. Latihan orde satu pada hasil kali dan hasil bagi</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa latihan turunan parsial orde satu yang melibatkan aturan hasil kali dan hasil bagi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial fungsi hasil kali dan hasil bagi, lalu menyederhanakan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan hasil kali pada dua faktor</li>
    <li>Aturan hasil bagi dengan penyebut tak nol</li>
    <li>Contoh f(x, y) = (x + 2y)(x − y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal hasil kali dan hasil bagi memerlukan aturan khusus sebelum penyederhanaan. Penyederhanaan akhir dipakai memeriksa apakah bentuknya sudah paling ringkas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan aturan hasil kali (u_x v + u v_x) atau hasil bagi (v u_x − u v_x)/v² dengan menjaga peubah lain tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x + 2y)(x − y) memberi f_x = (x − y) + (x + 2y) = 2x + y dan f_y = 2(x − y) − (x + 2y) = x − 4y. Latihan: hitung g_x dari g(x, y) = (x² + y)/(x − y). Kunci: [(x − y)(2x) − (x² + y)(1)]/(x − y)² = (x² − 2xy − y)/(x − y)².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan pemfaktoran tingkat lanjut; hasil cukup ditulis sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali dan hasil bagi Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan kedua faktor sekaligus, sehingga hasilnya kelebihan suku.</p>

  </details>

  <details>
  <summary><h3>C. Latihan orde dua dan turunan campuran</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perhitungan lengkap keempat turunan orde dua f_xx, f_yy, f_xy, dan f_yx.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan orde dua termasuk turunan campuran, lalu memeriksa kekomutannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat turunan orde dua</li>
    <li>Pemeriksaan kesamaan f_xy dan f_yx</li>
    <li>Contoh f(x, y) = x³y + xy²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dua peubah yang mulus memiliki empat turunan orde dua, dengan dua di antaranya turunan campuran yang seharusnya sama. Pemeriksaan kekomutan menjadi bagian dari latihan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f_x dan f_y lebih dulu, lalu turunkan masing-masing terhadap x dan y serta pastikan f_xy = f_yx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³y + xy² memberi f_xx = 6xy, f_yy = 2x, dan f_xy = f_yx = 3x² + 2y. Latihan: hitung keempat turunan orde dua dari g(x, y) = x²y². Kunci: g_xx = 2y², g_yy = 2x², g_xy = g_yx = 4xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan orde tiga; pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orde dua Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pada turunan campuran lalu menganggap hasilnya berbeda, padahal fungsinya mulus.</p>

  </details>

  <details>
  <summary><h3>D. Latihan campuran orde satu dan diferensial total</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa latihan terpadu dari turunan orde satu hingga penaksiran diferensial total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan turunan orde satu dengan diferensial total dalam satu butir, lalu menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial sebagai koefisien diferensial</li>
    <li>Penaksiran perubahan pada satu titik</li>
    <li>Contoh f(x, y) = x²y dengan perubahan kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Butir campuran meminta turunan parsial lebih dahulu, lalu memakainya sebagai koefisien diferensial total. Hasil akhir ditafsirkan sebagai taksiran perubahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f_x(a, b) dan f_y(a, b) terlebih dahulu, lalu masukkan ke df = f_x(a, b) dx + f_y(a, b) dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y di (2, 3) memberi f_x = 12, f_y = 4; dengan dx = 0,1, dy = 0,1 diperoleh df = 12(0,1) + 4(0,1) = 1,6. Latihan: taksir perubahan g(x, y) = xy² di (1, 2) dengan dx = 0,2 dan dy = −0,1. Kunci: g_x = 4, g_y = 4 → dg = 4(0,2) + 4(−0,1) = 0,4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyimpangan taksiran; penyimpangan itu dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan Subbab A. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial yang salah titik, sehingga koefisiennya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Latihan berjenjang dengan pemeriksaan seragam</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa evaluasi beberapa fungsi pada satu titik uji seragam (1, 1) untuk latihan berjenjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan satu set soal berjenjang dengan pemeriksaan seragam, lalu mencatat jenis kekeliruan yang paling sering muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jenjang soal dari mudah ke sulit</li>
    <li>Pemeriksaan seragam di satu titik</li>
    <li>Contoh empat soal dengan titik uji sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal berjenjang disusun dari yang paling sederhana ke yang paling rumit, dengan satu titik uji yang sama untuk seluruh butir. Pemeriksaan seragam memudahkan pembandingan hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rumus turunan parsial untuk tiap bentuk monomial, lalu evaluasi seluruhnya di titik uji yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f_x di (1, 1), fungsi x²y, xy², x²y², dan x³y berturut-turut memberi 2, 1, 2, dan 3. Latihan: hitung f_y di (1, 1) untuk keempat fungsi yang sama. Kunci: berturut-turut 1, 2, 2, dan 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian otomatis; pemeriksaan dikerjakan sendiri dengan satu titik uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik uji berbeda pada tiap butir, sehingga hasilnya tidak dapat dibandingkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendahuluan Kebutuhan Turunan Kedua untuk Optimasi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa uji turunan kedua secara penuh dan tanpa optimasi berkendala; kedua alat itu dibangun pada Buku 18.</p>

<p><strong>Catatan:</strong> Bab ini menunjukkan mengapa turunan kedua dibutuhkan untuk menilai bentuk permukaan, sebagai persiapan Buku 18. Turunan orde satu hanya menemukan titik calon, sedangkan turunan orde dua menentukan jenisnya.</p>

  <details>
  <summary><h3>A. Titik calon dari turunan pertama yang nol</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penentuan titik kritis dengan menyelesaikan sistem f_x(x, y) = 0 dan f_y(x, y) = 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik calon ekstrem dari turunan parsial yang bernilai nol, lalu menyebutkan bahwa jenisnya belum diketahui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f_x = 0 dan f_y = 0</li>
    <li>Titik calon belum tentu ekstrem</li>
    <li>Contoh f(x, y) = x² + y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik calon ekstrem adalah titik tempat kedua turunan parsial orde satu bernilai nol. Titik itu baru calon, sehingga jenisnya belum dapat disimpulkan tanpa alat tambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setel f_x(x, y) = 0 dan f_y(x, y) = 0 secara bersamaan; solusi (a, b) adalah titik stasioner calon ekstrem.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memberi f_x = 2x = 0 dan f_y = 2y = 0, sehingga titik calonnya (0, 0). Latihan: cari titik calon dari g(x, y) = x² + y² − 4x + 6y. Kunci: 2x − 4 = 0 → x = 2 dan 2y + 6 = 0 → y = −3, titik (2, −3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai istilah titik kritis secara formal; istilah titik calon dipakai agar jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan bentuk permukaan Bab 5 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.7. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik calon sebagai titik terendah tanpa memeriksa bentuk permukaannya.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa turunan pertama saja tidak cukup</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa alasan titik stasioner (f_x = f_y = 0) belum menentukan jenis lembah, puncak, atau pelana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan dua permukaan berbeda yang memiliki titik calon sama, lalu menjelaskan bahwa jenisnya berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua permukaan dengan calon di titik asal</li>
    <li>Jenis berbeda: lembah dan pelana</li>
    <li>Contoh x² + y² dan x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua fungsi berbeda dapat memiliki titik calon yang sama tetapi jenisnya berbeda. Karena itu turunan pertama saja tidak cukup untuk menentukan jenis titik ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai f di sekitar titik calon (a, b) pada beberapa arah untuk menunjukkan perbedaan bentuk lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dan g(x, y) = x² − y² sama-sama memiliki f_x(0,0) = f_y(0,0) = 0, tetapi f(x, y) ≥ 0 (lembah) sedangkan g(1,0) = 1 &gt; 0 dan g(0,1) = −1 &lt; 0 (pelana). Latihan: selidiki h(x, y) = −x² − y² di (0, 0). Kunci: h_x = h_y = 0 dan h ≤ 0 di sekitar (0, 0), sehingga berupa puncak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji turunan kedua secara penuh; uji itu menjadi bahan Subbab C dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan permukaan pelana Bab 9 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.7. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik calon sebagai titik terendah karena turunannya nol.</p>

  </details>

  <details>
  <summary><h3>C. Peran turunan kedua dalam menilai jenis titik</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pengamatan awal tanda f_xx dan f_yy untuk mengenali arah kelengkungan sebelum uji penuh di Buku 18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran turunan kedua dalam menilai jenis titik calon, lalu memakainya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kedua positif sebagai lembah</li>
    <li>Turunan kedua berlawanan tanda sebagai pelana</li>
    <li>Contoh f(x, y) = x² + y² dan x² − y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan kedua terhadap satu arah menyatakan kecekungan permukaan pada arah itu. Kombinasi tanda turunan kedua pada dua arah menentukan apakah titik calon berupa lembah, bukit, atau pelana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati tanda f_xx dan f_yy di titik stasioner (a, b): bila keduanya positif titik cenderung lembah, keduanya negatif cenderung puncak, dan berlawanan tanda menandakan pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki f_xx = 2 &gt; 0 dan f_yy = 2 &gt; 0 (cenderung lembah), sedangkan g(x, y) = x² − y² memiliki f_xx = 2 &gt; 0 dan f_yy = −2 &lt; 0 (pelana). Latihan: amati tanda h_xx dan h_yy di (0, 0) untuk h(x, y) = −2x² − 3y². Kunci: h_xx = −4 &lt; 0 dan h_yy = −6 &lt; 0 (keduanya negatif, cenderung puncak).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengamati tanda f_xx dan f_yy; rumus diskriminan uji turunan kedua lengkap beserta suku f_xy dibahas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan turunan orde dua Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.7. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa tanda satu turunan kedua saja, padahal arah lain dapat memberi tanda berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Membaca jenis titik dari penampang potong</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pembacaan jenis titik kritis lewat dua irisan tegak lurus y = b dan x = a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai jenis titik calon dari bentuk penampang potong, lalu menyimpulkan tanpa menghitung turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penampang sejajar sumbu koordinat</li>
    <li>Bentuk potongan sebagai penanda lembah atau pelana</li>
    <li>Contoh x² + y² dan x² − y² di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penampang potong permukaan melalui titik calon memperlihatkan bentuk lembah, bukit, atau pelana. Pembacaan itu menjadi pemeriksa hasil sebelum uji turunan kedua dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati kurva potong z = f(x, b) dan z = f(a, y): keduanya cekung atas → lembah; keduanya cekung bawah → puncak; berlawanan → pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² di (0, 0) memberi parabola cekung atas z = x² dan z = y² (lembah), sedangkan x² − y² memberi z = x² (atas) dan z = −y² (bawah) → pelana. Latihan: baca penampang sumbu g(x, y) = −x² + y² di (0, 0). Kunci: z = −x² (bawah) dan z = y² (atas), sehingga pelana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai penampang miring; penampang sejajar sumbu sudah cukup untuk membedakan tiga jenis titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta penampang potong Bab 6 Buku 15. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.7. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu penampang saja, sehingga permukaan pelana tampak sebagai lembah.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan pertanyaan untuk Buku 18</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa peta estafet pertanyaan optimasi tanpa kendala dan berkendala menuju Buku 18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun pertanyaan yang belum terjawab bab ini, lalu menyebutkan alat penjawabnya di Buku 18.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertanyaan tentang jenis titik calon</li>
    <li>Pertanyaan tentang nilai terbesar pada daerah terbatas</li>
    <li>Alat penjawab: uji turunan kedua dan pengali Lagrange</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bab ini meninggalkan dua pertanyaan: bagaimana menilai jenis titik calon secara sistematis, dan bagaimana mencari nilai terbesar pada daerah terbatas. Keduanya dijawab pada Buku 18.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan alat lanjutan: uji turunan kedua D = f_xx f_yy − (f_xy)² untuk optimasi bebas, dan pengali Lagrange ∇f = λ∇g untuk optimasi berkendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menentukan jenis titik kritis x³ − 3xy + y³ memakai uji turunan kedua (Buku 18), sedangkan memaksimumkan xy pada x + y = 10 secara umum memakai pengali Lagrange. Latihan: bedakan alat Buku 18 untuk f(x, y) bebas vs f(x, y) pada g(x, y) = c. Kunci: bebas → uji turunan kedua; berkendala → pengali Lagrange.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjawab pertanyaan itu di bab ini; seluruhnya dicatat sebagai persiapan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pendahuluan optimasi. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.7. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pertanyaan jenis titik sudah terjawab oleh tanda turunan pertama, sehingga persiapan Buku 18 terlewat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Membaca Laju Parsial dari Persamaan Model</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan model dinamik dan tanpa peramalan; tafsir dibatasi pada laju sesaat di satu titik model.</p>

<p><strong>Catatan:</strong> Bab ini melatih menafsirkan besaran turunan parsial sebagai laju nyata dalam model yang diberikan. Setiap model dibaca sebagai rumus, diturunkan pada arah yang diminta, lalu tafsirnya diperiksa dengan satuannya.</p>

  <details>
  <summary><h3>A. Membaca lambang turunan pada model</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pembacaan satuan dan makna fisis lambang ∂Q/∂x dari satuan pembilang per satuan penyebut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca lambang turunan parsial pada model, lalu menyebutkan besaran dan satuannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lambang ∂P/∂x pada model pendapatan</li>
    <li>Satuan sebagai perbandingan satuan keluaran dan masukan</li>
    <li>Contoh pendapatan per satuan barang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lambang ∂P/∂x pada model menyatakan laju perubahan P terhadap x dengan peubah lain tetap. Satuannya adalah satuan P per satuan x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Satuan ∂Q/∂x = (satuan Q) / (satuan x) dengan peubah lain dianggap konstan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila P dalam juta rupiah dan x dalam unit barang, maka ∂P/∂x bersatuan juta rupiah per unit barang. Latihan: tentukan satuan ∂C/∂y bila C dalam ribu rupiah dan y dalam kilogram bahan. Kunci: ribu rupiah per kilogram bahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan; seluruh model memakai satuan yang sudah seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir laju Bab 2 dan notasi turunan Bab 5. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan turunan sama dengan satuan fungsi, padahal turunan adalah perbandingan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung laju parsial pada titik model</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perhitungan nilai laju parsial pada model aljabar di titik kerja (x₀, y₀) beserta tafsirnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju parsial pada satu titik model, lalu menyatakannya dalam kalimat model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik setelah penurunan</li>
    <li>Kalimat tafsir dengan besaran nyata</li>
    <li>Contoh produksi P(x, y) = 20x + 15y + 2xy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju parsial pada satu titik dihitung dengan menurunkan lalu memasukkan titik model. Hasilnya dinyatakan dalam kalimat yang menyebut besaran nyata dan satuannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ∂P/∂x dan ∂P/∂y, substitusi (x₀, y₀), lalu nyatakan perubahan P per 1 unit tambahan masukan terkait.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(x, y) = 20x + 15y + 2xy di (10, 5) memberi ∂P/∂x = 20 + 2(5) = 30 (tambahan 1 unit x menaikkan P sebesar 30 satuan). Latihan: hitung ∂P/∂y pada model dan titik yang sama. Kunci: ∂P/∂y = 15 + 2(10) = 35.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju rata-rata pada selang lebar; tafsir dibatasi pada laju sesaat di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan dasar Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun kalimat tafsir tanpa menyebut peubah yang dikunci, sehingga artinya kabur.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan dua laju parsial</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perbandingan dua laju parsial di satu titik untuk memilih masukan yang paling berdampak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua laju parsial pada titik yang sama, lalu menyimpulkan peubah mana yang lebih berpengaruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Menghitung nilai ∂P/∂x dan ∂P/∂y di titik kerja</li>
    <li>Membandingkan besar kedua laju pada satuan yang sama</li>
    <li>Contoh P(x, y) = 12x + 18y + 3xy di (8, 2) dengan ∂P/∂y = 42 &gt; ∂P/∂x = 18</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dua laju parsial pada titik yang sama menunjukkan peubah mana yang lebih berpengaruh di titik itu. Perbandingan itu berlaku lokal, bukan untuk seluruh domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi |∂P/∂x| dan |∂P/∂y| di (x₀, y₀) dengan satuan sebanding; peubah dengan laju lebih besar memberi dampak lebih kuat per unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P(x, y) = 12x + 18y + 3xy di (4, 6), ∂P/∂x = 12 + 18 = 30 dan ∂P/∂y = 18 + 12 = 30 (dampak sama besar di (4, 6)); di (8, 2), ∂P/∂x = 18 &lt; ∂P/∂y = 42. Latihan: bandingkan ∂Q/∂x dan ∂Q/∂y untuk Q(x, y) = 10x + 25y − xy di (5, 4). Kunci: ∂Q/∂x = 6 dan ∂Q/∂y = 20, jadi y lebih berpengaruh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan secara menyeluruh; kesimpulan hanya berlaku di titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan model ekonomi Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pengaruh untuk seluruh domain dari perbandingan di satu titik.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa tafsir dengan satuan dan tanda</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsistensi tanda positif/negatif dan satuan saat menafsirkan laju parsial model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa tafsir laju parsial dengan satuan dan tandanya, lalu memperbaiki kalimat yang keliru.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan satuan hasil</li>
    <li>Tafsir tanda positif dan negatif</li>
    <li>Contoh biaya yang turun terhadap satu bahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tafsir laju diperiksa dengan mencocokkan satuannya dan menjelaskan tandanya. Tanda positif berarti besaran naik, dan tanda negatif berarti besaran turun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanda + berarti besaran naik saat masukan bertambah; tanda − berarti besaran turun; satuan wajib sesuai rasio output/input.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ∂C/∂y = −3 (ribu rupiah/kg), tiap tambahan 1 kg y menurunkan biaya 3 ribu rupiah (x tetap). Latihan: tafsirkan ∂P/∂x = −5 (juta/unit) pada model pendapatan P(x, y). Kunci: tiap tambahan 1 unit x (y tetap) menurunkan pendapatan 5 juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tanda yang berubah di titik lain; tafsir dibatasi pada tanda di titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir tanda Bab 2. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda negatif sebagai penurunan nilai mutlak, padahal artinya besaran turun.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: laju nol dan laju yang tidak bermakna</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus batas laju parsial nol (titik mendatar pada arah itu) atau di luar domain model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan arti laju parsial nol dan mengenali laju yang tidak bermakna pada model, lalu menyatakan kesimpulan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju nol sebagai ketidakpekaan pada titik itu</li>
    <li>Laju yang melampaui batas model</li>
    <li>Contoh pendapatan yang tidak berubah terhadap satu barang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju parsial nol berarti besaran tidak berubah di titik itu ketika peubahnya bergerak. Laju yang dihitung di luar batas model tidak bermakna dan tidak boleh ditafsirkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∂Q/∂x(a, b) = 0, keluaran sesaat tak sensitif terhadap perubahan kecil x di (a, b); pastikan (a, b) masuk domain sah (mis. x, y ≥ 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika ∂P/∂x = 0 di (5, 2), menggeser x sedikit di sekitar 5 tidak mengubah P pada orde pertama. Latihan: tafsirkan ∂C/∂y = 0 dan x = −3 pada model biaya produksi C(x, y). Kunci: ∂C/∂y = 0 berarti biaya mendatar arah y; x = −3 tak bermakna karena jumlah barang tak negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan batas tak jelas; seluruh model memiliki batas yang dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir laju. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan laju nol sebagai kekeliruan hitung, padahal nilainya sah dan memberi informasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Tinjauan Terpadu Turunan Parsial dan Diferensial Total</h2></summary>

<p><strong>Batas bab:</strong> Tanpa rumus baru dan tanpa optimasi; seluruh perhitungan memakai hasil Bab 1 sampai Bab 19.</p>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh alat turunan peubah majemuk dalam satu kerangka penggunaan. Urutan kerjanya tetap: kenali bentuk masalah, pilih alat, hitung, lalu periksa hasil pada satu titik.</p>

  <details>
  <summary><h3>A. Kerangka kerja lima langkah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kerangka kerja lima langkah untuk menyelesaikan soal turunan parsial dan diferensial terpadu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan kerangka kerja lima langkah untuk soal turunan peubah majemuk, lalu menyebutkan keluaran tiap langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah mengenali bentuk soal</li>
    <li>Langkah memilih alat dan memeriksa hasil</li>
    <li>Contoh soal laju gabungan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka kerja lima langkah terdiri atas pengenalan bentuk soal, pemilihan alat, perhitungan, tafsir, dan pemeriksaan. Setiap langkah menghasilkan keluaran yang dapat diperiksa sendiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lima langkah: (1) identifikasi peubah bebas/terikat, (2) pilih alat (parsial/diferensial/rantai/implisit), (3) hitung turunan simbolik, (4) substitusi titik, (5) cek satuan & nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal laju biaya C(x, y) dengan x(t), y(t) memilih aturan rantai di langkah 2 dan menyubstitusi nilai t di langkah 4. Latihan: tentukan langkah 2 dan 3 untuk menaksir perubahan V = s²h saat s, h berubah kecil. Kunci: langkah 2 diferensial total; langkah 3 dV = 2sh ds + s² dh.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah rumus baru; seluruh langkah memakai hasil bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 19. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah tafsir, sehingga hasil hitung tidak pernah dihubungkan dengan besaran nyata.</p>

  </details>

  <details>
  <summary><h3>B. Satu soal dibaca dengan tiga alat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penyelesaian satu soal memakai tiga pendekatan (rantai, diferensial, dan substitusi langsung).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca satu soal dengan tiga alat berbeda, lalu membandingkan jawaban yang dihasilkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyelesaian lewat aturan rantai</li>
    <li>Penyelesaian lewat diferensial dan substitusi langsung</li>
    <li>Contoh V = s²h dengan h = 3s yang memberi laju 9s² pada ketiga cara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu soal dapat dibaca dengan beberapa alat, dan hasilnya harus saling sesuai. Perbandingan itu memperkuat keyakinan pada jawaban sekaligus memeriksa pemilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan soal yang sama lewat: (1) aturan rantai, (2) diferensial berantai, dan (3) substitusi ke satu peubah; pastikan ketiga hasil identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: balok alas persegi V = s²h dengan h = 3s memberi dV/ds = 2sh + s²(3) = 9s² (rantai), dV = 9s² ds (diferensial), dan (3s³)' = 9s² (substitusi). Latihan: uji L = xy dengan y = 2x memakai aturan rantai dan substitusi langsung. Kunci: rantai y + x(2) = 4x; substitusi (2x²)' = 4x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang hanya dapat dibaca satu alat; seluruh contoh dapat diperiksa dua cara.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 dan Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua alat yang sebenarnya memakai asumsi berbeda, sehingga selisihnya bukan kekeliruan.</p>

  </details>

  <details>
  <summary><h3>C. Menilai ketelitian taksiran</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa batas langkah Δx agar galat relatif taksiran diferensial tetap dapat diterima.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai ketelitian taksiran diferensial, lalu memutuskan apakah taksiran itu memadai untuk keperluan soal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyimpangan relatif sebagai ukuran</li>
    <li>Pengaruh besar perubahan peubah</li>
    <li>Contoh taksiran volume dengan perubahan 0,1 dan 0,5</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian taksiran dinilai dari penyimpangan relatif terhadap perubahan sebenarnya. Perubahan kecil memberi penyimpangan kecil, sedangkan perubahan besar memperbesar penyimpangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung galat relatif taksiran |Δf − df| / |Δf| untuk langkah kecil vs langkah besar guna melihat kapan pendekatan linear mulai menyimpang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas persegi L = s² dari s = 10: untuk ds = 0,1, dL = 2,0 vs ΔL = 2,01 (galat ~0,5%); untuk ds = 2, dL = 40 vs ΔL = 44 (galat ~9,1%). Latihan: bandingkan dV dan ΔV kubus V = s³ dari s = 10 untuk ds = 0,1 dan ds = 1. Kunci: ds = 0,1 → dV = 30 vs ΔV = 30,301; ds = 1 → dV = 300 vs ΔV = 331.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kriteria penerimaan formal; ambang lima persen dipakai sebagai patokan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 dan Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan taksiran selalu tepat karena rumusnya benar, tanpa menghitung penyimpangannya.</p>

  </details>

  <details>
  <summary><h3>D. Meninjau kembali hasil yang mencurigakan</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa pelacakan penyebab hasil aneh (tanda terbalik, satuan salah, atau lonjakan angka).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai hasil yang mencurigakan pada turunan peubah majemuk, lalu menelusuri penyebabnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri hasil mencurigakan: satuan, tanda, atau besar</li>
    <li>Penelusuran dari hasil kembali ke langkah alat</li>
    <li>Contoh laju parsial yang berlebihan besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil yang mencurigakan pada turunan peubah majemuk memiliki ciri satuan yang tidak sesuai, tanda yang berlawanan dengan tafsir, atau besar yang jauh dari taksiran. Penelusuran dimulai dari langkah pemilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit kembali: (1) apakah peubah terikat lupa diikat, (2) apakah titik substitusi tertukar (x, y), (3) apakah koefisien suku keliru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju ∂P/∂x = 250 pada model P = 20x + 15y + 2xy di (10, 5) langsung mencurigakan karena 20 + 2(5) = 30 (terjadi salah substitusi). Latihan: temukan kesalahan bila luas 6 × 7 bersisi ±0,1 dilaporkan punya batas galat 0,1. Kunci: penjumlahan 0,7 − 0,6 salah tanda (seharusnya 0,7 + 0,6 = 1,3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak pemeriksa; penelusuran dikerjakan dengan tangan pada tiap langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 dan menutup rangkaian tinjauan bersama daftar pemeriksa akhir. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil mencurigakan karena angkanya bulat, tanpa menelusuri alat dan titiknya.</p>

  </details>

  <details>
  <summary><h3>E. Daftar pemeriksa akhir</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa verifikasi akhir menyeluruh pada hasil soal terpadu sebelum diserahkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar pemeriksa akhir, lalu memutuskan apakah jawaban sudah lengkap dan layak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi simbol, rumus, dan titik substitusi</li>
    <li>Pemeriksaan satuan dan kewajaran nilai</li>
    <li>Contoh model C(x, y) = 8x + 10y + xy di (5, 4) yang lolos seluruh daftar periksa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pemeriksa akhir memuat lima butir: arah turunan, lambang, satuan, tafsir, dan satu titik uji. Kelima butir itu menutup kekeliruan yang paling sering muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek lima hal: lambang ∂ vs d benar, rumus turunan tepat, substitusi titik akurat, satuan konsisten, dan taksiran sesuai batas wajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: model biaya C(x, y) = 8x + 10y + xy di (5, 4) memberi ∂C/∂x = 8 + 4 = 12 (ribu rupiah/unit), lulus uji selisih kecil h = 0,01. Latihan: jalankan pemeriksaan akhir pada ∂C/∂y = 10 + 5 = 15 di (5, 4). Kunci: y bergerak dan x = 5 dikunci, satuan ribu rupiah/unit, uji k = 0,01 memberi 15 (lolos).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian formal; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 dan menutup rangkaian tinjauan. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melampaui butir tafsir karena hasil hitung sudah benar, sehingga kalimat tafsirnya tetap keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi Kasus: Menghitung Perubahan Sistem dari Data Model</h2></summary>

<p><strong>Batas bab:</strong> Tanpa peramalan jangka panjang dan tanpa optimasi; seluruh kasus dibatasi pada perubahan kecil di satu titik model.</p>

<p><strong>Catatan:</strong> Bab ini menuntun analisis perubahan sistem dari persamaan model sampai kesimpulan berbasis turunan. Setiap kasus dikerjakan dengan urutan yang sama: baca model, pilih alat, hitung, tafsirkan, lalu periksa.</p>

  <details>
  <summary><h3>A. Kasus permintaan dua barang yang saling memengaruhi</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa analisis permintaan dua barang substitusi atau komplementer lewat tanda ∂Q/∂p dan ∂Q/∂q.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis perubahan permintaan dua barang yang saling memengaruhi, lalu menyimpulkan barang mana yang lebih peka.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus permintaan bersama sebagai fungsi dua harga</li>
    <li>Perbandingan laju permintaan terhadap dua harga</li>
    <li>Contoh permintaan Q(p, q) = 100 − 2p + q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permintaan dua barang yang saling memengaruhi ditulis sebagai fungsi dua harga. Turunan parsial terhadap tiap harga menunjukkan kepekaan permintaan pada harga itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ∂Q/∂q &gt; 0 (harga barang lain naik → permintaan barang ini naik), kedua barang substitusi; jika ∂Q/∂q &lt; 0, keduanya komplementer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q(p, q) = 100 − 2p + q di (10, 12) bernilai 92, dengan ∂Q/∂p = −2 dan ∂Q/∂q = 1 (barang substitusi). Latihan: hitung ∂Q/∂p dan ∂Q/∂q untuk Q(p, q) = 80 − 3p − 2q di (5, 4). Kunci: ∂Q/∂p = −3 dan ∂Q/∂q = −2 (barang komplementer).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesetimbangan pasar; kesetimbangan itu memerlukan sistem persamaan dan menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir laju Bab 19 dan aturan dasar Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tafsir ∂Q/∂q sebagai pengaruh harga barang pertama atau mengira q adalah kuantitas barang kedua, padahal q adalah harga barang kedua yang memengaruhi permintaan Q barang pertama.</p>

  </details>

  <details>
  <summary><h3>B. Kasus biaya produksi dengan dua masukan terikat</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perhitungan laju total biaya produksi dengan dua masukan yang terikat oleh satu kuota.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis perubahan biaya pada sistem dengan dua masukan terikat, lalu memakai laju total sebagai kesimpulan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batasan bahan sebagai pengikat masukan</li>
    <li>Laju total biaya terhadap satu masukan</li>
    <li>Contoh C(x, y) = 3x + 5y dengan x + y = 40</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya dua masukan terikat dihitung laju totalnya setelah batasan disubstitusikan. Laju total menunjukkan perubahan biaya ketika satu masukan digeser sambil batasan tetap dipenuhi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi batasan ax + by = K ke C(x, y) atau gunakan dC/dx = C_x + C_y(dy/dx) untuk membaca efek bersih pergeseran masukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(x, y) = 3x + 5y dengan kuota x + y = 40 memberi C(x) = 200 − 2x, sehingga laju total dC/dx = −2 (geser 1 unit ke x hemat 2). Latihan: hitung laju total dC/dx untuk C(x, y) = 4x + 7y dengan x + y = 30. Kunci: dC/dx = 4 − 7 = −3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pilihan masukan yang optimum; pilihan itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai laju terbatas Bab 11. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.5. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial sebagai laju total, sehingga pengaruh batasan hilang.</p>

  </details>

  <details>
  <summary><h3>C. Kasus galat pengukuran pada hasil hitung</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa perhitungan batas galat mutlak dan relatif pada kasus pengukuran berdimensi banyak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis galat hasil hitung dari galat pengukuran, lalu menyimpulkan apakah hasilnya masih layak dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas galat tiap pengukuran</li>
    <li>Perambatan galat ke hasil akhir</li>
    <li>Contoh luas lahan 20 × 30 dengan galat 0,2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat pengukuran merambat ke hasil hitung melalui turunan parsial. Batas galat hasil dipakai memutuskan apakah ketelitiannya memadai untuk keperluan yang diminta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun rumus pengukuran Q, hitung tiap turunan parsial di nilai ukur, lalu ΔQ_maks = Σ |∂Q/∂xᵢ|·|Δxᵢ|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas lahan L = p·q untuk p = 20 ± 0,2 dan q = 30 ± 0,2 adalah 600 dengan ΔL_maks = 30(0,2) + 20(0,2) = 10 (1,67%). Latihan: taksir ΔV_maks balok 5 × 4 × 3 dengan batas galat tiap rusuk 0,1. Kunci: 12(0,1) + 15(0,1) + 20(0,1) = 4,7.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selang kepercayaan; seluruh galat dibaca sebagai batas terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai propagasi galat Bab 8 dan pemeriksaan Bab 14. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat mutlak secara langsung pada rumus luas (|Δp| + |Δq|), padahal penjumlahan galat mutlak hanya berlaku pada operasi penjumlahan, sedangkan pada perkalian L = p·q berlaku penjumlahan galat relatif atau diferensial total bernilai mutlak.</p>

  </details>

  <details>
  <summary><h3>D. Kasus suhu pada pelat dan laju pada satu arah</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa analisis laju perubahan suhu pada pelat datar sepanjang arah sumbu x dan y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis laju perubahan suhu pada pelat, lalu menyimpulkan arah dengan perubahan lebih cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suhu sebagai fungsi dua posisi</li>
    <li>Perbandingan laju pada dua arah</li>
    <li>Contoh T(x, y) = 100 − 2x² − 5y²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu pada pelat ditulis sebagai fungsi dua posisi. Turunan parsialnya menunjukkan laju perubahan suhu pada arah masing-masing, dan perbandingannya menunjukkan arah yang lebih cepat berubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi ∂T/∂x(x₀, y₀) dan ∂T/∂y(x₀, y₀); nilai negatif berarti suhu turun ke arah sumbu positif, dan besar absolutnya menunjukkan kecuraman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y) = 100 − 2x² − 5y² di (1, 2) memiliki ∂T/∂x = −4 dan ∂T/∂y = −20, sehingga suhu turun 5× lebih cepat di arah y. Latihan: tentukan ∂T/∂x dan ∂T/∂y dari T(x, y) = 50 − x² − 3y² di (2, 1). Kunci: ∂T/∂x = −4 dan ∂T/∂y = −6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah perubahan tercepat secara umum; arah itu memerlukan gradien pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir laju Bab 19 dan turunan parsial Bab 3. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan besar laju tanpa memperhatikan titiknya, sehingga kesimpulannya berlaku di tempat lain.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan singkat hasil analisis</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa penyusunan ringkasan analisis kasus multivariabel yang memuat nilai, laju, satuan, dan verifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat hasil analisis model, lalu memeriksa kelengkapan bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat unsur laporan: nilai, laju bersatuan, tafsir, verifikasi</li>
    <li>Pemisahan jelas antara laju parsial dan laju total</li>
    <li>Contoh laporan biaya C(x, y) = 6x + 4y dengan kuota x + 2y = 50</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan singkat memuat empat bagian: model, perhitungan, tafsir, dan pemeriksaan. Laporan yang lengkap dapat dibaca ulang tanpa membuka catatan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan empat unsur: (1) nilai model di titik uji, (2) laju parsial/total beserta satuan, (3) arah keputusan/rekomendasi, (4) cek numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan biaya C(x, y) = 6x + 4y dengan kuota x + 2y = 50 mencatat y = 25 − 0,5x, C(x) = 100 + 4x, laju total dC/dx = +4 (menggeser ke x menaikkan biaya), dan uji x = 10 → C = 140. Latihan: susun ringkasan laju total R(x, y) = 12x + 9y dengan x + y = 30. Kunci: R(x) = 270 + 3x, laju total dR/dx = +3, di x = 10 bernilai 300.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan formal; empat bagian itu sudah cukup untuk keperluan belajar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup Buku 16. Sumber: Stewart dkk., <em>Calculus: Early Transcendentals</em> 9e (2021), §14.3 &amp; §14.4. Pembanding: Strang &amp; Herman, <em>Calculus Vol. 3</em> (2016), §4.3 &amp; §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laporan tanpa bagian pemeriksaan, sehingga kekeliruan hitung tidak pernah tertangkap.</p>

  </details>

</details>
