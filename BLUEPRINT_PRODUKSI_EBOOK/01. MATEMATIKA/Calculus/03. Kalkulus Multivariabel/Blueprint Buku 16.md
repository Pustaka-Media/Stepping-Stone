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
  <p>Pertama tetapkan titik yang didekati, lalu periksa nilai fungsi pada beberapa jalur, kemudian simpulkan hanya bila seluruh jalur memberi nilai sama, misalnya jalur sumbu x dan sumbu y pada (x² − y²)/(x² + y²) memberi 1 dan −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x² − y²)/(x² + y²) menuju 1 sepanjang sumbu x dan −1 sepanjang sumbu y di titik asal, sehingga batasnya tidak ada. Latihan: periksa batas (x² − y²)/(x² + y²) sepanjang jalur y = x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai definisi epsilon-delta secara penuh; definisi itu hanya disebut sebagai dasar penerimaan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai domain Bab 4 Buku 15 dan batas fungsi satu peubah Buku 01 Bab 12. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.2 batas fungsi dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan batas dari satu jalur saja, padahal jalur lain dapat memberi nilai berbeda.</p>

  </details>

  <details>
  <summary><h3>B. Menolak klaim batas dengan dua jalur</h3></summary>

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
  <p>Pertama pilih dua jalur sederhana, lalu hitung nilai fungsi sepanjang masing-masing, kemudian bandingkan, misalnya xy/(x² + y²) memberi 1/2 sepanjang y = x dan 2/5 sepanjang y = 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) menuju 1/2 sepanjang y = x dan 2/5 sepanjang y = 2x, sehingga batasnya tidak ada. Latihan: tolak batas x²/(x² + y²) di titik asal dengan dua jalur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jalur spiral; jalur lurus dan parabola sudah cukup untuk seluruh contoh penolakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan substitusi Bab 2 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.2 jalur pendekatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua jalur yang sebenarnya sama, sehingga kedua nilai pasti sama dan penolakan gagal.</p>

  </details>

  <details>
  <summary><h3>C. Menerima batas dengan pembatas radial</h3></summary>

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
  <p>Pertama ubah ke koordinat kutub, lalu cari pembatas yang hanya bergantung pada r, kemudian tunjukkan pembatas itu menuju nol, misalnya x³/(x² + y²) dibatasi oleh r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³/(x² + y²) memenuhi |f| ≤ r karena |cos³θ| ≤ 1, sehingga batasnya di titik asal 0. Latihan: tunjukkan batas x²y/(x² + y²) di titik asal bernilai 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti epsilon-delta; pembatas radial dipakai sebagai bukti praktis yang berlaku seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan koordinat kutub Buku 07. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.2 batas melalui koordinat kutub.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima batas dari pembatas yang masih memuat θ, padahal pembatas itu belum tentu berlaku seragam.</p>

  </details>

  <details>
  <summary><h3>D. Kekontinuan fungsi dua peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kekontinuan fungsi dua peubah di satu titik, lalu menentukan jenis ketakkontinuan yang muncul.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kekontinuan: nilai, batas, dan kesamaannya</li>
    <li>Ketakkontinuan karena batas tidak ada</li>
    <li>Contoh f(x, y) = xy/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi dua peubah kontinu di satu titik bila nilainya terdefinisi, batasnya ada, dan keduanya sama. Bila salah satu syarat gagal, fungsi itu tak kontinu di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah nilainya terdefinisi, lalu periksa batasnya, kemudian bandingkan keduanya, misalnya xy/(x² + y²) tak terdefinisi di titik asal sehingga tak kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) tak kontinu di titik asal karena nilainya tak terdefinisi dan batasnya tidak ada. Latihan: periksa kekontinuan x³/(x² + y²) di titik asal bila nilainya ditetapkan 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekontinuan seragam; pembahasan dibatasi pada kekontinuan di satu titik dan pada daerah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan kekontinuan fungsi satu peubah Buku 01 Bab 12. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.2 kekontinuan fungsi dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa nilai fungsi saja lalu menyimpulkan kontinu, padahal batasnya belum diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kekontinuan pada daerah dan penutupan celah</h3></summary>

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
  <p>Pertama tentukan titik bermasalahnya, lalu hitung batas di titik itu, kemudian tetapkan nilainya sama dengan batas, misalnya x³/(x² + y²) ditetapkan 0 di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³/(x² + y²) kontinu pada bidang kecuali titik asal, dan celahnya tertutup bila nilainya ditetapkan 0 di titik asal. Latihan: tentukan daerah kekontinuan (x − y)/(x + y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perluasan kontinu pada kurva; seluruh celah yang ditutup berupa satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab D dan domain fungsi dua peubah Bab 4 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.2 perluasan kontinu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan nilai sembarang di titik celah tanpa menghitung batasnya lebih dahulu.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: batas bergantung arah dan batas tak hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan batas yang bergantung arah dari batas tak hingga, lalu menyatakan kesimpulan yang tepat untuk keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas bergantung arah sebagai batas yang tidak ada</li>
    <li>Batas tak hingga sebagai nilai yang membesar tanpa batas</li>
    <li>Contoh (x² + y²)/(x² + y²) dan 1/(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas yang nilainya berbeda menurut arah disebut tidak ada, sedangkan batas yang membesar tanpa batas disebut tak hingga. Keduanya bukan bilangan, sehingga tidak dapat dipakai menghitung kekontinuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa nilai sepanjang dua jalur, lalu periksa apakah nilainya membesar tanpa batas, kemudian simpulkan, misalnya 1/(x² + y²) menuju tak hingga di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 1/(x² + y²) menuju tak hingga di titik asal dan tak kontinu di sana, sedangkan y²/(x² + y²) bergantung arah. Latihan: tentukan batas x/(x² + y²) di titik asal sepanjang sumbu x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas tak hingga bernilai negatif; seluruh contoh memakai nilai positif.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian batas serta kekontinuan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.2 kasus batas tak hingga.</p>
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
  <p>Pertama kunci y, lalu susun hasil bagi selisih pada arah x, kemudian ambil batasnya, misalnya x² + 3y memberi 2x sehingga di (1, 2) bernilai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3y memiliki ∂f/∂x = 2x, sehingga di (1, 2) nilainya 2. Latihan: hitung ∂f/∂x dari f(x, y) = 3x² + y di (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai definisi epsilon-delta; batas hasil bagi dihitung dengan aturan aljabar biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai batas fungsi dua peubah Bab 1 dan laju sesaat Buku 01 Bab 13. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 definisi turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah kedua peubah sekaligus saat menyusun hasil bagi, sehingga hasilnya bukan turunan parsial.</p>

  </details>

  <details>
  <summary><h3>B. Turunan parsial terhadap y dan kesetaraan cara</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan parsial terhadap y dengan mengunci x, lalu membandingkan hasilnya dengan turunan terhadap x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah x dikunci selama perubahan</li>
    <li>Perbedaan hasil dengan turunan terhadap x</li>
    <li>Contoh f(x, y) = x² + 3y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial terhadap y memakai cara yang sama dengan x dikunci. Hasilnya umumnya berbeda dari turunan terhadap x, karena peran kedua peubah tidak simetris pada rumus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama kunci x, lalu susun hasil bagi selisih pada arah y, kemudian ambil batasnya, misalnya x² + 3y memberi 3 untuk setiap titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + 3y memiliki ∂f/∂y = 3, yang bernilai sama di semua titik. Latihan: hitung ∂f/∂y dari f(x, y) = x³y² di (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai lambang turunan total; seluruh lambang pada bab ini adalah parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan kesetaraan notasi turunan Buku 01 Bab 13. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan parsial terhadap y.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar peran x dan y tanpa memeriksa rumusnya, sehingga turunannya tertukar.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung turunan parsial dengan aturan pangkat</h3></summary>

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
  <p>Pertama tandai peubah yang bergerak, lalu turunkan suku demi suku, kemudian sederhanakan, misalnya 3x²y terhadap x memberi 6xy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 3x²y + 2y³ memberi ∂f/∂x = 6xy dan ∂f/∂y = 3x² + 6y². Latihan: hitung kedua turunan parsial dari f(x, y) = x³y² − 4xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan fungsi yang memuat akar dan pecahan; bentuk itu dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta aturan pangkat Buku 01 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 aturan pangkat parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan peubah yang seharusnya dikunci, sehingga muncul suku yang tidak seharusnya ada.</p>

  </details>

  <details>
  <summary><h3>D. Membaca turunan parsial sebagai laju sesaat</h3></summary>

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
  <p>Pertama tentukan peubah yang bergerak, lalu baca nilainya, kemudian tafsirkan tandanya, misalnya ∂C/∂x = 12 berarti biaya naik 12 satuan untuk tiap tambahan satu satuan x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila C(x, y) = 12x + 20y, maka ∂C/∂x = 12 berarti biaya naik 12 satuan untuk tiap tambahan satu satuan x dengan y tetap. Latihan: tafsirkan ∂C/∂y = 20 pada model yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju rata-rata pada selang lebar; laju sesaat dibaca pada satu titik saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan jembatan laju Bab 22 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 tafsir laju parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan turunan parsial sebagai perubahan total padahal peubah lain dikunci.</p>

  </details>

  <details>
  <summary><h3>E. Turunan parsial di titik tertentu dan pemeriksaannya</h3></summary>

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
  <p>Pertama turunkan fungsinya, lalu substitusikan titiknya, kemudian bandingkan dengan hasil bagi selisih, misalnya x²y terhadap x memberi 2xy sehingga di (2, 3) bernilai 12.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y memiliki ∂f/∂x = 2xy, sehingga di (2, 3) bernilai 12 dan hasil bagi selisih h = 0,01 mendekati 12,03. Latihan: hitung ∂f/∂y di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian hasil bagi selisih; pemeriksaan cukup dengan satu nilai h kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan pemeriksaan hasil Bab 17 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan parsial di satu titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik sebelum menurunkan, sehingga turunan yang diperoleh berupa bilangan tetap.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: turunan parsial yang tidak ada</h3></summary>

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
  <p>Pertama susun hasil bagi selisih pada arah yang diperiksa, lalu hitung batas dari kedua sisi h, kemudian bandingkan, misalnya |x| memberi 1 dan −1 di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = |x| tidak memiliki turunan parsial terhadap x di titik asal karena batas dari kiri −1 dan dari kanan 1. Latihan: periksa turunan parsial |y| di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan sepihak secara formal; pembahasan dibatasi pada perbandingan dua nilai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan nilai mutlak Buku 01 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial yang tidak ada.</p>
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
  <p>Pertama turunkan suku demi suku, lalu bawa keluar konstanta pengalinya, kemudian sederhanakan, misalnya 4x³ terhadap x memberi 12x².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = 4x³ + 5xy − 2y² memberi ∂f/∂x = 12x² + 5y dan ∂f/∂y = 5x − 4y. Latihan: hitung kedua turunan parsial dari 2x² − 3xy + y³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan fungsi sepotong; fungsi pada bab ini ditulis sebagai satu rumus tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai definisi turunan parsial Bab 2 dan aturan jumlah Buku 01 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 aturan jumlah parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan konstanta pengali menjadi nol, sehingga sukunya hilang.</p>

  </details>

  <details>
  <summary><h3>B. Aturan hasil kali pada turunan parsial</h3></summary>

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
  <p>Pertama tandai kedua faktornya, lalu turunkan satu per satu, kemudian jumlahkan hasilnya, misalnya x²y³ terhadap x memberi 2xy³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y³ memberi ∂f/∂x = 2xy³ dan ∂f/∂y = 3x²y². Latihan: hitung ∂f/∂x dari (x + y)(x − y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali tiga faktor sekaligus; bentuk itu dipecah menjadi dua hasil kali berurutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil kali Buku 01 Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 aturan hasil kali parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan kedua faktor sekaligus lalu mengalikannya, sehingga muncul suku yang tidak seharusnya.</p>

  </details>

  <details>
  <summary><h3>C. Aturan hasil bagi pada turunan parsial</h3></summary>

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
  <p>Pertama tandai pembilang dan penyebutnya, lalu terapkan aturan hasil bagi, kemudian sederhanakan, misalnya x/y terhadap x memberi 1/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x/y memberi ∂f/∂x = 1/y dan ∂f/∂y = −x/y². Latihan: hitung ∂f/∂y dari (x + y)/(x − y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan pemfaktoran rumit; hasil akhir cukup ditulis dalam bentuk pecahan sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil bagi Buku 01 Bab 14. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 aturan hasil bagi parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan suku pada pembilang, sehingga tandanya terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Turunan parsial fungsi akar dan pangkat negatif</h3></summary>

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
  <p>Pertama ubah akar menjadi pangkat setengah, lalu turunkan dengan aturan pangkat, kemudian sederhanakan, misalnya √(x² + y) terhadap y memberi 1/(2√(x² + y)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = √(x² + y) memberi ∂f/∂x = x/√(x² + y) dan ∂f/∂y = 1/(2√(x² + y)). Latihan: hitung ∂f/∂x dari √(x + y²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan rantai dalam bentuk umum; turunan fungsi dalam kurung dihitung dengan aturan pangkat langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan pangkat Buku 01 Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 pangkat pecahan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan isi akar tanpa mengalikannya dengan turunan pangkat luarnya.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun turunan parsial dari model verbal</h3></summary>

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
  <p>Pertama susun rumusnya, lalu turunkan terhadap peubah yang diminta, kemudian tafsirkan hasilnya, misalnya pendapatan 30x + 45y memberi laju 30 terhadap x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendapatan P(x, y) = 30x + 45y memiliki ∂P/∂x = 30 dan ∂P/∂y = 45. Latihan: susun turunan parsial pendapatan P(x, y) = 25x + 40y + 2xy.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan kendala; kendala menjadi bahan optimasi Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan tafsir laju Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 model laju parsial.</p>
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
  <p>Pertama periksa basis dan pangkatnya, lalu pastikan basisnya positif, kemudian siapkan bentuk logaritmanya, misalnya x^y memerlukan x > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x^y dan (x² + 1)^y keduanya berbentuk u pangkat v dengan basis positif untuk x > 0. Latihan: sebutkan syarat basis pada (2x − 1)^y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penurunan tanpa logaritma untuk basis negatif; bentuk itu ditandai di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan pangkat Bab 3 dan logaritma Buku 06. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 pangkat variabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan pangkat biasa pada pangkat variabel, sehingga hasilnya kehilangan suku logaritma.</p>

  </details>

  <details>
  <summary><h3>B. Logaritma sebagai jembatan penurunan</h3></summary>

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
  <p>Pertama ambil logaritma, lalu turunkan terhadap peubah yang diminta, kemudian kalikan dengan fungsi asalnya, misalnya x^y terhadap x memberi x^y · (y/x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x^y memberi ∂f/∂x = y x^(y−1) dan ∂f/∂y = x^y ln x. Latihan: hitung ∂f/∂y dari f(x, y) = (x² + 1)^y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai diferensial logaritma secara formal; langkahnya ditulis sebagai penurunan biasa setelah pengambilan logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil kali Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 penurunan dengan logaritma.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kembali dengan fungsi asalnya, sehingga hasilnya kehilangan faktor x^y.</p>

  </details>

  <details>
  <summary><h3>C. Turunan parsial terhadap pangkat dan terhadap basis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hasil penurunan terhadap basis dari hasil penurunan terhadap pangkat, lalu menjelaskan sebab perbedaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan terhadap basis memakai aturan pangkat</li>
    <li>Penurunan terhadap pangkat memakai logaritma</li>
    <li>Contoh x^y pada kedua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan terhadap basis memakai aturan pangkat biasa karena pangkatnya dianggap tetap. Penurunan terhadap pangkat memakai logaritma karena basisnya dianggap tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan peubah yang bergerak, lalu pilih aturannya, kemudian tulis hasilnya, misalnya x^y terhadap x memberi y x^(y−1) dan terhadap y memberi x^y ln x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada f(x, y) = x^y, turunan terhadap x adalah y x^(y−1) dan turunan terhadap y adalah x^y ln x. Latihan: tentukan kedua turunan parsial dari 2^y x.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi berpangkat variabel yang basisnya juga memuat pangkat; bentuk itu disusun bertahap dengan logaritma.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan pangkat Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 dua arah pangkat variabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan yang sama untuk kedua arah, sehingga salah satu hasilnya keliru.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil dengan nilai di satu titik</h3></summary>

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
  <p>Pertama substitusikan titiknya, lalu hitung hasil bagi selisih kecil, kemudian bandingkan keduanya, misalnya x^y terhadap y di (2, 3) bernilai 8 ln 2 ≈ 5,55.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x^y di (2, 3) memberi ∂f/∂y = 8 ln 2 ≈ 5,55, dan hasil bagi selisih dengan h = 0,01 mendekati nilai itu. Latihan: hitung ∂f/∂x di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketelitian pemeriksaan; satu titik dengan h kecil sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta pemeriksaan hasil Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 pemeriksaan turunan pangkat variabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai titik dengan basis nol atau negatif, sehingga nilai logaritmanya tidak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: pangkat variabel dengan basis satu</h3></summary>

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
  <p>Pertama periksa apakah basisnya bernilai satu, lalu simpulkan fungsinya tetap, kemudian tulis turunannya nol, misalnya 1^y bernilai tetap 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1^y bernilai 1 untuk setiap y sehingga turunannya nol, dan (cos²x + sin²x)^y juga bernilai 1. Latihan: tentukan turunan (2 − 1)^y terhadap y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas basis yang berubah tanda; seluruh contoh memakai basis positif atau bernilai satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pangkat variabel. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 kasus tepi pangkat variabel.</p>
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
  <p>Pertama turunkan terhadap peubah pertama, lalu turunkan hasilnya terhadap peubah kedua, kemudian tulis lambangnya, misalnya x²y³ memberi f_xy = 6xy².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y³ memberi f_xx = 2y³, f_yy = 6x²y, dan f_xy = 6xy². Latihan: tuliskan f_xx dan f_yy dari x³ + y³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi turunan orde tiga; seluruh pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial orde satu Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca f_xy sebagai turunan terhadap y lebih dahulu, padahal urutannya dari kiri ke kanan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung turunan campuran dari dua arah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan campuran dari dua urutan, lalu membandingkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan x lalu y sebagai f_xy</li>
    <li>Penurunan y lalu x sebagai f_yx</li>
    <li>Contoh f(x, y) = x²y³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan campuran dapat dihitung dengan dua urutan: x lebih dahulu atau y lebih dahulu. Perbandingan kedua hasil menunjukkan apakah urutannya berpengaruh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung f_xy dengan urutan x lalu y, lalu hitung f_yx dengan urutan sebaliknya, kemudian bandingkan, misalnya x²y³ memberi 6xy² pada kedua urutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y³ memberi f_xy = 6xy² dan f_yx = 6xy², sehingga kedua urutan memberi hasil sama. Latihan: hitung f_xy dan f_yx dari x³y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan turunan campuran yang berbeda nilainya; contoh seperti itu dibahas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil kali Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kedua urutan sebagai satu perhitungan yang sama, sehingga perbandingannya tidak bermakna.</p>

  </details>

  <details>
  <summary><h3>C. Kekomutan turunan campuran dan syaratnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kekomutan turunan campuran, lalu memeriksanya pada satu fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kekontinuan turunan campuran</li>
    <li>Kesamaan f_xy dan f_yx pada fungsi mulus</li>
    <li>Contoh f(x, y) = x²y³</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan campuran boleh ditukar urutannya bila keduanya kontinu di sekitar titik yang diperiksa. Syarat itu dipenuhi oleh fungsi polinomial dan fungsi elementer pada domainnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah fungsinya elementer dan domainnya tidak memuat titik bermasalah, lalu hitung kedua urutan, kemudian bandingkan, misalnya x²y³ kontinu sehingga f_xy = f_yx.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y³ kontinu di seluruh bidang sehingga f_xy = f_yx = 6xy² di setiap titik. Latihan: periksa kekomutan pada f(x, y) = x³y + xy².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan teorema kekomutan; syaratnya dipakai sebagai pemeriksa praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan kekontinuan Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 teorema Clairaut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kekomutan selalu berlaku, padahal fungsi tertentu memberi hasil berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Membaca turunan kedua sebagai bentuk permukaan</h3></summary>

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
  <p>Pertama hitung turunan keduanya pada arah yang diminta, lalu periksa tandanya, kemudian simpulkan kecekungannya, misalnya x² − y² memberi f_xx = 2 dan f_yy = −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² − y² memiliki f_xx = 2 dan f_yy = −2, sehingga cekung ke atas pada arah x dan cekung ke bawah pada arah y. Latihan: tentukan kecekungan x² + 4y² pada kedua arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji turunan kedua untuk menentukan jenis titik kritis; uji itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan bentuk permukaan Bab 5 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.3 turunan kedua dan kecekungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bentuk permukaan dari satu arah saja, padahal arah lain dapat memberi kecekungan berlawanan.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: turunan campuran yang tidak sama</h3></summary>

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
  <p>Pertama hitung kedua urutan di luar titik asal, lalu hitung nilainya di titik asal, kemudian bandingkan, misalnya xy(x² − y²)/(x² + y²) memberi 1 dan −1 di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy(x² − y²)/(x² + y²) memberi f_xy(0, 0) = 1 dan f_yx(0, 0) = −1, sehingga urutannya berpengaruh. Latihan: jelaskan mengapa fungsi itu tidak memenuhi syarat kekomutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menurunkan fungsi itu secara penuh; cukup dinyatakan hasil kedua urutannya di titik asal.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian orde tinggi. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 contoh turunan campuran berbeda.</p>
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

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan fungsi yang turunan parsialnya ada di satu titik meskipun fungsinya tak kontinu di titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial hanya membaca arah sumbu</li>
    <li>Ketakkontinuan pada arah lain</li>
    <li>Contoh f(x, y) = xy/(x² + y²) di titik asal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keberadaan turunan parsial hanya menyatakan perilaku fungsi pada arah sumbu x dan sumbu y. Fungsi dapat memiliki kedua turunan parsial itu tetapi tetap tak kontinu karena arah lain berperilaku berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsial di titik yang diperiksa, lalu periksa batas pada arah lain, kemudian bandingkan, misalnya xy/(x² + y²) memiliki kedua turunan parsial nol tetapi tak kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) memiliki f_x(0, 0) = 0 dan f_y(0, 0) = 0, tetapi tak kontinu di titik asal. Latihan: periksa kedua turunan parsial x²y/(x² + y²) di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tak terdefinisi di seluruh kurva; pembahasan dibatasi pada satu titik bermasalah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 2 dan kekontinuan Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 keterbatasan turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi kontinu karena kedua turunan parsialnya ada.</p>

  </details>

  <details>
  <summary><h3>B. Keterdiferensialan penuh dan selisih dua arah</h3></summary>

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
  <p>Pertama susun pendekatan linear di titik itu, lalu hitung selisihnya, kemudian bagi dengan jarak dan ambil batasnya, misalnya x² + y² memberi sisa yang menuju nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² terdiferensialkan penuh di titik asal karena sisanya menuju nol lebih cepat daripada jarak. Latihan: periksa keterdiferensialan x² − y² di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi epsilon-delta; pemeriksaan memakai perbandingan sisa terhadap jarak.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pendekatan linear Bab 7. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 keterdiferensialan penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keterdiferensialan penuh sama dengan keberadaan turunan parsial, padahal syaratnya lebih kuat.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi dengan satu turunan parsial tetapi tidak keduanya</h3></summary>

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
  <p>Pertama periksa arah x, lalu periksa arah y, kemudian simpulkan arah mana yang tidak memiliki turunan, misalnya |x| + y tidak memiliki turunan parsial terhadap x di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = |x| + y memiliki ∂f/∂y = 1 di setiap titik tetapi ∂f/∂x tidak ada di titik asal. Latihan: periksa kedua turunan parsial |y| + x² di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi dengan sudut pada arah miring; bentuk itu dibahas sebagai kasus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial yang tidak ada Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 satu turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan kedua turunan parsial ada karena salah satunya ada.</p>

  </details>

  <details>
  <summary><h3>D. Permukaan yang tampak mulus pada gambar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa gambar permukaan dapat menyembunyikan ketakterturunan, lalu memilih alat pemeriksa yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambar sebagai pendekatan tampilan</li>
    <li>Pemeriksaan dengan batas pada arah miring</li>
    <li>Contoh permukaan xy/(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gambar permukaan dapat tampak mulus meskipun fungsinya tidak kontinu di satu titik. Pemeriksaan yang tepat memakai batas pada arah miring, bukan penampakan gambar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pilih beberapa arah miring, lalu hitung batasnya, kemudian bandingkan hasilnya dengan gambar, misalnya xy/(x² + y²) memberi nilai berbeda pada dua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: permukaan xy/(x² + y²) tampak mulus pada gambar tetapi memberi nilai berbeda sepanjang y = x dan y = 2x. Latihan: sebutkan dua arah miring yang dapat memeriksa x²y/(x² + y²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keterbatasan resolusi gambar; pembacaan gambar selalu dibantu perhitungan batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pembacaan gambar Bab 17 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.1 gambar dan ketakterturunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi kontinu dari gambar yang tampak mulus.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: keterdiferensialan yang gagal hanya di satu titik</h3></summary>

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
  <p>Pertama periksa titik bermasalahnya, lalu periksa satu titik lain, kemudian simpulkan cakupan kegagalannya, misalnya x²y/(x² + y²) hanya bermasalah di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y/(x² + y²) tidak terdiferensialkan penuh di titik asal tetapi terdiferensialkan di titik lain, misalnya di (1, 1). Latihan: sebutkan titik bermasalah fungsi xy/(x² + y²).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kegagalan pada kurva; seluruh contoh gagal hanya di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian ketakterturunan. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 kegagalan di satu titik.</p>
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
  <p>Pertama hitung kedua turunan parsial, lalu kalikan dengan perubahan kecil masing-masing peubah, kemudian jumlahkan, misalnya x² + 3y memberi dz = 2x dx + 3 dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + 3y memiliki dz = 2x dx + 3 dy, sehingga di (1, 2) dengan dx = 0,1 dan dy = 0,2 memberi 0,8. Latihan: susun dz dari z = x²y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial pada fungsi tiga peubah; bentuk itu disinggung pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan pendekatan linear Buku 01 Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 diferensial total.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan turunan parsial tanpa mengalikannya dengan perubahan peubah, sehingga satuannya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan diferensial total untuk menaksir perubahan</h3></summary>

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
  <p>Pertama hitung diferensial totalnya, lalu bandingkan dengan selisih nilai sebenarnya, kemudian simpulkan ketelitiannya, misalnya x²y berubah 0,541 dan taksirannya 0,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x²y dari (1, 2) ke (1,1; 2,1) berubah sebenarnya 0,541 dan taksiran diferensialnya 0,5. Latihan: taksir perubahan z = x + y² dari (1, 2) ke (1,05; 2,1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batas galat taksiran secara formal; perbandingan dengan nilai sebenarnya sudah cukup.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pendekatan linear Buku 01 Bab 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 taksiran perubahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai perubahan peubah yang terlalu besar, sehingga taksiran menyimpang jauh dari nilai sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan diferensial total dari turunan parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan diferensial total dari turunan parsial, lalu memilih alat yang sesuai untuk satu pertanyaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan parsial untuk satu arah</li>
    <li>Diferensial total untuk perubahan gabungan</li>
    <li>Contoh z = x²y dengan satu dan dua peubah berubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan parsial menjawab perubahan pada satu arah dengan peubah lain dikunci. Diferensial total menjawab perubahan gabungan ketika beberapa peubah berubah bersamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa berapa peubah yang berubah, lalu pilih alatnya, kemudian hitung, misalnya hanya x berubah memakai f_x dx, sedangkan keduanya memakai f_x dx + f_y dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x²y berubah 0,4 bila hanya x berubah 0,1, tetapi 0,5 bila x dan y berubah bersama. Latihan: hitung perubahan z = xy bila hanya y berubah 0,2 dari (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial yang dinyatakan sebagai bentuk diferensial lanjutan; bentuk itu di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan turunan parsial Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 diferensial dan turunan parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial untuk soal dua peubah berubah, sehingga sumbangan peubah kedua hilang.</p>

  </details>

  <details>
  <summary><h3>D. Diferensial total untuk fungsi tiga peubah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun diferensial total fungsi tiga peubah, lalu menaksir perubahannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk dw = f_x dx + f_y dy + f_z dz</li>
    <li>Penaksiran dengan tiga sumbangan perubahan</li>
    <li>Contoh w = x + 2y + 3z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diferensial total fungsi tiga peubah menjumlahkan tiga suku, yaitu sumbangan perubahan x, y, dan z. Bentuknya merupakan perluasan langsung diferensial dua peubah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung ketiga turunan parsial, lalu kalikan dengan perubahan masing-masing, kemudian jumlahkan, misalnya x + 2y + 3z memberi dw = dx + 2 dy + 3 dz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: w = x + 2y + 3z dari (1, 1, 1) ke (1,1; 1,1; 1,1) berubah dengan taksiran 0,6. Latihan: susun dw dari w = xyz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial fungsi lebih dari tiga peubah; perluasannya hanya disebut sebagai pola yang sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi tiga peubah Bab 12 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 diferensial tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan salah satu suku sehingga perubahan satu peubah tidak terhitung.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: perubahan besar dan taksiran yang menyimpang</h3></summary>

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
  <p>Pertama periksa besar perubahannya, lalu bandingkan taksiran dengan nilai sebenarnya, kemudian simpulkan ketelitiannya, misalnya x² dari 1 ke 2 berubah 3 tetapi taksirannya 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² dari (1, 0) ke (2, 0) berubah sebenarnya 3, sedangkan taksiran diferensialnya 2. Latihan: bandingkan taksiran dan nilai sebenarnya untuk z = x³ dari 1 ke 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas suku koreksi orde kedua; koreksi itu hanya disebut sebagai penyebab penyimpangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian diferensial total. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 batas taksiran diferensial.</p>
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
  <p>Pertama tentukan galat mutlak tiap masukan, lalu hitung galat relatifnya bila perlu, kemudian tuliskan hasil beserta batasnya, misalnya 12,4 ± 0,1 cm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panjang 12,4 cm dengan batas galat 0,1 cm memiliki galat relatif sekitar 0,8 persen. Latihan: hitung galat relatif massa 25,0 g dengan batas 0,2 g.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat statistik seperti simpangan baku; seluruh galat dibaca sebagai batas terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan pembulatan Buku 01 Bab 1. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 galat dan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan galat relatif dengan satuan, padahal perbandingan itu tidak bersatuan.</p>

  </details>

  <details>
  <summary><h3>B. Propagasi galat pada penjumlahan dan perkalian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat hasil penjumlahan dan perkalian dari galat masukannya, lalu membandingkan keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan yang menjumlahkan galat mutlak</li>
    <li>Perkalian yang menjumlahkan galat relatif</li>
    <li>Contoh sisi 4 dan 5 dengan galat 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada penjumlahan, galat mutlak hasil adalah jumlah galat mutlak masukannya. Pada perkalian, galat relatif hasil adalah jumlah galat relatif masukannya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tentukan jenis operasinya, lalu jumlahkan galat yang sesuai, kemudian tuliskan batasnya, misalnya penjumlahan 4 ± 0,1 dan 5 ± 0,1 memberi 9 ± 0,2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perkalian 4 ± 0,1 dan 5 ± 0,1 memberi hasil 20 dengan galat relatif sekitar 0,045 sehingga batas mutlaknya 0,9. Latihan: tentukan batas galat penjumlahan 7 ± 0,2 dan 3 ± 0,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perambatan galat berarah; seluruh galat dijumlahkan sebagai batas terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan penjumlahan serta perkalian Buku 01 Bab 1. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 perambatan galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat mutlak pada perkalian, sehingga batasnya menjadi terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>C. Propagasi galat dengan diferensial total</h3></summary>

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
  <p>Pertama hitung kedua turunan parsial, lalu kalikan dengan batas galat masing-masing, kemudian jumlahkan nilai mutlaknya, misalnya luas p q memberi galat q Δp + p Δq.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas persegi panjang p = 4 ± 0,1 dan q = 5 ± 0,1 adalah 20 dengan batas galat 5 · 0,1 + 4 · 0,1 = 0,9. Latihan: taksir batas galat volume balok 2 × 3 × 4 dengan galat 0,1 pada tiap sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas gabungan galat yang saling bergantung; seluruh galat dianggap berdiri sendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta diferensial total Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 propagasi galat fungsi dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sumbangan galat tanpa nilai mutlak, sehingga tanda negatif mengurangi batas galat.</p>

  </details>

  <details>
  <summary><h3>D. Membaca galat relatif hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung galat relatif hasil dari galat relatif masukan, lalu menyatakan hasilnya dalam persen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif hasil bagi dan perkalian</li>
    <li>Pengubahan ke persen</li>
    <li>Contoh hasil bagi 20 ± 0,9 dibagi 4 ± 0,1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif hasil perkalian atau pembagian adalah jumlah galat relatif masukannya. Perkalian dengan seratus mengubahnya menjadi persen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung galat relatif tiap masukan, lalu jumlahkan, kemudian ubah ke persen, misalnya 4 ± 0,1 memiliki galat relatif 2,5 persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil bagi dua besaran dengan galat relatif 2,5 persen dan 2 persen memiliki galat relatif sekitar 4,5 persen. Latihan: hitung galat relatif hasil kali galat relatif 1 persen dan 3 persen.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat relatif pada pangkat; bentuk itu hanya disebut sebagai pengali pangkat.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta galat relatif Subbab A. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 galat relatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat relatif sebagai pecahan lalu lupa mengubahnya ke persen.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: galat sangat kecil dan galat yang membesar</h3></summary>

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
  <p>Pertama periksa turunan parsialnya, lalu bandingkan dengan galat masukan, kemudian simpulkan besar galat hasil, misalnya luas persegi sisi 10 dengan galat 0,01 memberi batas 0,2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas persegi sisi 10 ± 0,01 adalah 100 dengan batas galat 0,2, sedangkan volume kubus sisi 10 memberi batas 3. Latihan: bandingkan batas galat luas dan volume untuk sisi 5 ± 0,01.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat yang berubah tanda selama pengukuran; seluruh galat dibaca sebagai batas tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan menutup rangkaian propagasi galat. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 batas galat hasil.</p>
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
  <p>Pertama turunkan terhadap tiap peubah perantara, lalu kalikan dengan turunannya terhadap t, kemudian jumlahkan, misalnya x² + y² dengan x = t dan y = t² memberi 2t + 4t³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + y² dengan x = t dan y = t² memberi dz/dt = 2t + 4t³, yang sama dengan turunan 2t² + t⁴ secara langsung. Latihan: hitung dz/dt dari z = xy dengan x = t² dan y = t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas jalur ketergantungan yang bercabang; bentuk itu dibahas pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan aturan rantai Buku 01 Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 aturan rantai satu jalur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan z terhadap t secara langsung tanpa menyusun jalur perantara, sehingga satu suku terlewat.</p>

  </details>

  <details>
  <summary><h3>B. Aturan rantai dua jalur dan peubah terikat</h3></summary>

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
  <p>Pertama petakan jalur ketergantungannya, lalu susun suku tiap jalur, kemudian jumlahkan, misalnya z = x²y dengan x = s + t dan y = s − t memberi dua suku untuk tiap arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x²y dengan x = s + t dan y = s − t memberi ∂z/∂s = 2xy + x² dan ∂z/∂t = 2xy − x². Latihan: hitung ∂z/∂t dari z = xy dengan x = s t dan y = s + t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai diagram pohon secara formal; jalur ketergantungan ditulis sebagai daftar suku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan fungsi dua peubah Bab 4 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 aturan rantai dua jalur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan suku dari jalur yang sama dua kali, sehingga hasilnya berlipat.</p>

  </details>

  <details>
  <summary><h3>C. Aturan rantai melalui substitusi langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil aturan rantai dengan substitusi langsung, lalu membandingkan kedua hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi peubah perantara lebih dahulu</li>
    <li>Penurunan hasil substitusi terhadap peubah akhir</li>
    <li>Contoh z = x² + y² dengan x = t dan y = t²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi langsung mengganti peubah perantara sehingga fungsi menjadi fungsi satu peubah. Hasil turunannya harus sama dengan hasil aturan rantai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama substitusikan peubah perantaranya, lalu turunkan hasilnya, kemudian bandingkan dengan aturan rantai, misalnya z = 2t² + t⁴ menurun menjadi 2t + 4t³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = x² + y² dengan x = t dan y = t² menjadi 2t² + t⁴ yang turunannya 2t + 4t³, sama dengan hasil aturan rantai. Latihan: periksa hasil ∂z/∂t dari z = xy dengan x = s t dan y = s + t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi yang tidak dapat disubstitusi secara eksplisit; bentuk itu dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta substitusi Bab 4 Buku 15. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.5 pemeriksaan aturan rantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan hasil yang belum disederhanakan, sehingga kesamaan keduanya tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>D. Membaca laju gabungan dari aturan rantai</h3></summary>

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
  <p>Pertama tafsirkan tiap suku, lalu jumlahkan, kemudian baca tandanya, misalnya biaya naik karena kedua peubahnya naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya C(x, y) = 3x + 5y dengan x dan y naik terhadap waktu memberi laju 3x' + 5y' yang positif. Latihan: tafsirkan laju C(x, y) = 4x − 2y bila x naik dan y turun.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju orde kedua; seluruh tafsir dibatasi pada laju orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan tafsir laju Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 tafsir laju gabungan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan satu suku saja sebagai laju gabungan, sehingga sumbangan peubah lain hilang.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: peubah perantara yang berhenti berubah</h3></summary>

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
  <p>Pertama periksa turunan tiap peubah perantara, lalu buang suku yang bernilai nol, kemudian tulis hasilnya, misalnya y tetap memberi dz/dt = f_x x'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila y tetap terhadap t, maka dz/dt = f_x x' saja, seperti pada x² + y² dengan x = t dan y = 3 yang memberi 2t. Latihan: hitung dz/dt dari z = xy dengan x = t dan y = 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas peubah perantara yang berhenti berubah hanya di satu titik; kasus itu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan rantai. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 kasus tepi aturan rantai.</p>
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
  <p>Pertama tulis persamaannya dalam bentuk F = 0, lalu pilih peubah terikatnya, kemudian tentukan peubah bebasnya, misalnya x² + y² − 25 = 0 dengan y sebagai peubah terikat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: x² + y² = 25 dapat ditulis F(x, y) = x² + y² − 25 dengan y sebagai fungsi x. Latihan: tuliskan x² + xy = 4 dalam bentuk F = 0 dengan y sebagai peubah terikat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas persamaan yang tidak mendefinisikan fungsi di sekitar titik tertentu; syaratnya disebut pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan bentuk implisit Buku 01 Bab 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 turunan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih dua peubah terikat sekaligus, sehingga persamaannya tidak dapat diturunkan terhadap satu peubah saja.</p>

  </details>

  <details>
  <summary><h3>B. Rumus turunan implisit dy/dx</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dy/dx dengan rumus turunan implisit, lalu memeriksanya dengan penurunan langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus dy/dx = −F_x/F_y</li>
    <li>Syarat penyebut tak nol</li>
    <li>Contoh lingkaran x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan implisit dy/dx sama dengan −F_x dibagi F_y. Penyebutnya harus tak nol agar turunannya terdefinisi pada titik itu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama susun F, lalu hitung F_x dan F_y, kemudian bagi dan beri tanda negatif, misalnya lingkaran memberi −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 berlaku dy/dx = −x/y, sehingga di titik (3, 4) nilainya −3/4. Latihan: hitung dy/dx dari x² + xy = 4 di titik (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai diferensial total untuk menurunkan rumus; rumus diturunkan sekali dan dipakai berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan hasil bagi Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 turunan implisit dua peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda negatif pada hasil bagi, sehingga kemiringannya terbalik.</p>

  </details>

  <details>
  <summary><h3>C. Turunan implisit pada tiga peubah</h3></summary>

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
  <p>Pertama susun F, lalu hitung F_x dan F_z, kemudian bagi dengan tanda negatif, misalnya bola memberi −x/z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² + z² = 9 berlaku ∂z/∂x = −x/z, sehingga di titik (1, 2, 2) nilainya −1/2. Latihan: hitung ∂z/∂y di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas permukaan yang tidak dapat dinyatakan sebagai z = f(x, y); bentuk itu dibaca dengan turunan implisit terhadap peubah lain.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan persamaan bola Bab 2 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 implisit tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi dengan turunan terhadap peubah yang salah, sehingga hasilnya bukan ∂z/∂x.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan hasil implisit dengan penurunan langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil turunan implisit dengan memisahkan peubah terlebih dahulu, lalu membandingkan kedua hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan peubah bila mungkin</li>
    <li>Perbandingan dengan hasil implisit</li>
    <li>Contoh x² + y² = 25 dengan y = √(25 − x²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila peubah terikatnya dapat dipisahkan, hasil turunan implisit dapat diperiksa dengan menurunkan bentuk eksplisitnya. Kedua hasil harus sama pada titik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama pisahkan peubahnya, lalu turunkan bentuk eksplisit, kemudian bandingkan dengan hasil implisit, misalnya y = √(25 − x²) memberi −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25, bentuk eksplisit y = √(25 − x²) memberi turunan −x/y yang sama dengan hasil implisit. Latihan: periksa dy/dx dari x² + xy = 4 dengan pemisahan y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan pada titik yang tidak dapat dipisahkan; titik itu diperiksa dengan rumus implisit saja.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan rantai Bab 9. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 pemeriksaan turunan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih cabang eksplisit yang salah, sehingga tanda hasilnya berbeda dari hasil implisit.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: penyebut nol pada turunan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tempat turunan implisit tidak terdefinisi, lalu menjelaskan arti geometrinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebut nol sebagai tanda garis singgung tegak</li>
    <li>Titik tempat peubah terikat tidak dapat dipisahkan</li>
    <li>Contoh lingkaran di titik (5, 0)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan implisit tidak terdefinisi saat penyebutnya nol. Pada kurva, keadaan itu umumnya menandakan garis singgung tegak di titik tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama cari titik yang membuat penyebutnya nol, lalu periksa letaknya pada kurva, kemudian tafsirkan arah garis singgungnya, misalnya lingkaran x² + y² = 25 memberi titik (5, 0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x² + y² = 25 turunan implisitnya tidak terdefinisi di (5, 0) dan (−5, 0) karena penyebutnya nol. Latihan: tentukan titik bermasalah pada x² + 4y² = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas lengkungan dan garis normal; keduanya menjadi bahan Buku 22.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan menutup rangkaian turunan implisit. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 penyebut nol implisit.</p>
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
  <p>Pertama hitung jumlah peubahnya, lalu kurangi dengan jumlah batasan, kemudian tentukan peubah bebasnya, misalnya x + y = 10 menyisakan satu peubah bebas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem x + y = 10 dengan dua peubah memiliki satu peubah bebas, sehingga y = 10 − x. Latihan: tentukan jumlah peubah bebas sistem x + y + z = 6 dengan tiga peubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan batasan yang saling bergantung; seluruh batasan dianggap saling bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 9 dan sistem persamaan Buku 01 Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 laju pada sistem terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua peubah tetap bebas meskipun ada batasan, sehingga laju totalnya keliru.</p>

  </details>

  <details>
  <summary><h3>B. Laju total pada sistem satu batasan</h3></summary>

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
  <p>Pertama substitusikan batasannya, lalu turunkan terhadap peubah bebas, kemudian bandingkan dengan turunan parsial, misalnya xy dengan y = 10 − x memberi 10 − 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy dengan x + y = 10 menjadi 10x − x², sehingga laju totalnya 10 − 2x dan bukan y saja. Latihan: hitung laju total f(x, y) = x² + y² dengan x + y = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan batasan berbentuk kurva lengkung selain contoh sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan substitusi Bab 4 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 laju total terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial sebagai laju total, sehingga ketergantungan peubah kedua hilang.</p>

  </details>

  <details>
  <summary><h3>C. Rumus laju total dengan aturan rantai</h3></summary>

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
  <p>Pertama turunkan batasannya untuk memperoleh y'(x), lalu susun rumus laju totalnya, kemudian periksa dengan substitusi, misalnya x + y = 10 memberi y' = −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y dengan x + y = 10 memberi laju total 2xy − x², yang sama dengan hasil substitusi. Latihan: hitung laju total f(x, y) = xy² dengan x + y = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan lebih dari satu batasan; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan aturan rantai Bab 9. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 rumus laju terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku f_y y'(x), sehingga laju totalnya sama dengan turunan parsial.</p>

  </details>

  <details>
  <summary><h3>D. Membaca laju total pada model nyata</h3></summary>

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
  <p>Pertama tafsirkan batasannya, lalu hitung laju totalnya, kemudian baca tandanya, misalnya menambah satu barang mengurangi barang lain karena bahannya terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil P(x, y) = 4x + 3y dengan batasan x + y = 20 memberi laju total 1, sehingga menambah x satu satuan menaikkan hasil satu satuan. Latihan: hitung laju total P(x, y) = 5x + 2y dengan x + y = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas keputusan optimum; penentuan pilihan terbaik menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta model verbal Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.7 laju pada model terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan laju total sebagai turunan parsial, sehingga pengaruh batasan tidak terlihat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: batasan yang tidak dapat disubstitusi</h3></summary>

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
  <p>Pertama turunkan batasannya secara implisit, lalu masukkan hasilnya ke rumus laju total, kemudian sederhanakan, misalnya x² + y² = 25 memberi y' = −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x + y dengan batasan x² + y² = 25 memiliki laju total 1 − x/y. Latihan: hitung laju total f(x, y) = xy dengan batasan x² + y² = 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas batasan yang tidak terdiferensialkan di beberapa titik; titik itu diperiksa terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab C dan turunan implisit Bab 10. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 batasan implisit.</p>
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
  <p>Pertama pilih arah yang diturunkan, lalu kunci dua peubah lain, kemudian turunkan seperti biasa, misalnya x²y + yz² memberi f_x = 2xy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x²y + yz² memberi f_x = 2xy, f_y = x² + z², dan f_z = 2yz. Latihan: hitung ketiga turunan parsial dari xyz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan parsial fungsi bernilai vektor; medan vektor menjadi bahan Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan fungsi tiga peubah Bab 12 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 fungsi tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan dua peubah sekaligus, sehingga hasilnya bukan turunan parsial terhadap satu peubah.</p>

  </details>

  <details>
  <summary><h3>B. Aturan dasar pada fungsi tiga peubah</h3></summary>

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
  <p>Pertama tandai peubah yang bergerak, lalu terapkan aturan yang sesuai, kemudian sederhanakan, misalnya xyz terhadap x memberi yz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = xyz + x² memberi f_x = yz + 2x, f_y = xz, dan f_z = xy. Latihan: hitung f_y dan f_z dari x²yz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas hasil kali empat faktor sekaligus; bentuk itu dipecah menjadi beberapa hasil kali.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan dasar Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 aturan dasar tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan semua faktor pada hasil kali, sehingga muncul suku yang tidak seharusnya ada.</p>

  </details>

  <details>
  <summary><h3>C. Diferensial total fungsi tiga peubah</h3></summary>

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
  <p>Pertama hitung ketiga turunan parsial, lalu kalikan dengan perubahan kecil masing-masing, kemudian jumlahkan, misalnya x² + y² + z² memberi 2x dx + 2y dy + 2z dz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² di (1, 2, 2) dengan perubahan 0,01 pada tiap peubah memberi taksiran perubahan 0,1. Latihan: susun diferensial total dari xyz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial total pada fungsi lebih dari tiga peubah; polanya hanya disebut sama.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan diferensial total Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 diferensial tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan salah satu suku, sehingga sumbangan satu peubah hilang dari taksiran.</p>

  </details>

  <details>
  <summary><h3>D. Turunan orde dua pada tiga peubah</h3></summary>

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
  <p>Pertama turunkan sekali, lalu turunkan hasilnya sekali lagi, kemudian bandingkan urutannya, misalnya x²y memberi f_xy = 2x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x²y + z² memberi f_xx = 2y, f_xy = 2x, dan f_zz = 2. Latihan: hitung f_yz dari xyz.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan orde tiga; pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan orde dua Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 orde dua tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung hanya tiga turunan orde dua, padahal seluruhnya ada sembilan.</p>

  </details>

  <details>
  <summary><h3>E. Turunan parsial pada ruang peubah umum</h3></summary>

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
  <p>Pertama tentukan peubah yang bergerak, lalu kunci sisanya, kemudian turunkan seperti biasa, misalnya x₁x₂ + x₃x₄ memberi turunan x₂ terhadap peubah pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x₁, x₂, x₃, x₄) = x₁x₂ + x₃x₄ memberi f_x₁ = x₂, f_x₂ = x₁, f_x₃ = x₄, dan f_x₄ = x₃. Latihan: susun turunan parsial dari x₁² + x₂² + x₃².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi matriks Jacobi; notasi itu hanya disebut sebagai cara penulisan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pola turunan parsial Bab 3. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.3 ruang peubah umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan peubah yang tidak muncul pada suku, sehingga hasilnya bukan nol.</p>

  </details>

  <details>
  <summary><h3>F. Kasus batas: peubah yang tidak muncul dan turunan nol</h3></summary>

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
  <p>Pertama periksa apakah peubahnya muncul, lalu simpulkan turunannya nol, kemudian tafsirkan ketidakpekaannya, misalnya x + y tidak bergantung pada z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x + y memiliki f_z = 0, sehingga nilainya tidak berubah ketika z bergerak. Latihan: tentukan f_z dari x² + y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan nol pada seluruh titik versus nol pada satu titik; keduanya dibedakan lewat pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai E dan menutup rangkaian tiga peubah. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 peubah yang tidak muncul.</p>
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
  <p>Pertama periksa keterdiferensialannya, lalu simpulkan kekontinuannya, kemudian periksa contoh kebalikannya, misalnya |x| kontinu tetapi tidak terdiferensialkan di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² terdiferensialkan penuh sehingga kontinu, sedangkan f(x, y) = |x| kontinu tetapi tidak terdiferensialkan di titik asal. Latihan: tentukan mana yang terdiferensialkan antara xy dan |y| di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membuktikan implikasi itu secara formal; implikasi dipakai sebagai urutan pemeriksaan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai kekontinuan Bab 1 dan ketakterturunan Bab 6. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 keterdiferensialan dan kekontinuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi terdiferensialkan karena kontinu, padahal implikasinya tidak berlaku balik.</p>

  </details>

  <details>
  <summary><h3>B. Urutan pemeriksaan keterdiferensialan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan urutan pemeriksaan keterdiferensialan, lalu menyimpulkan pada langkah yang pertama gagal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah kontinuitas lebih dahulu</li>
    <li>Langkah keberadaan turunan parsial</li>
    <li>Langkah batas sisa terhadap jarak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan keterdiferensialan dijalankan berurutan: kontinuitas, keberadaan turunan parsial, lalu batas sisa terhadap jarak. Kegagalan pada satu langkah sudah cukup untuk menghentikan pemeriksaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa kontinuitasnya, lalu periksa turunan parsialnya, kemudian periksa batas sisanya, misalnya xy/(x² + y²) gagal pada langkah pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) gagal pada langkah kontinuitas, sehingga tidak perlu memeriksa dua langkah berikutnya. Latihan: jalankan urutan pemeriksaan pada x²/(x² + y²) di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemeriksaan pada daerah; pemeriksaan selalu dilakukan di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan ketakterturunan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 urutan pemeriksaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa batas sisa lebih dahulu, sehingga langkah yang lebih sederhana terlewat.</p>

  </details>

  <details>
  <summary><h3>C. Membedakan turunan parsial dari diferensial penuh</h3></summary>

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
  <p>Pertama periksa turunan parsialnya, lalu periksa pendekatan linearnya, kemudian bandingkan hasilnya, misalnya xy/(x² + y²) memiliki turunan parsial tetapi tidak memiliki pendekatan linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) memiliki kedua turunan parsial nol di titik asal tetapi tidak dapat didekati secara linear di sana. Latihan: jelaskan mengapa x² + y² dapat didekati secara linear di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pendekatan linear orde dua; bentuk itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan B serta pendekatan linear Bab 7. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 pendekatan linear.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial sebagai koefisien pendekatan linear tanpa memeriksa keterdiferensialan penuh.</p>

  </details>

  <details>
  <summary><h3>D. Keterdiferensialan pada fungsi tiga peubah</h3></summary>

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
  <p>Pertama periksa ketiga turunan parsialnya, lalu susun sisa terhadap pendekatan linear, kemudian bagi dengan jarak dan ambil batasnya, misalnya x² + y² + z² memberi sisa yang menuju nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y, z) = x² + y² + z² terdiferensialkan penuh di setiap titik karena sisanya menuju nol lebih cepat daripada jarak. Latihan: periksa keterdiferensialan xyz di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas fungsi tiga peubah yang gagal hanya di satu kurva; bentuk itu hanya disebut sebagai kasus lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai C dan fungsi tiga peubah Bab 12. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 keterdiferensialan tiga peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa dua turunan parsial saja pada fungsi tiga peubah, sehingga satu arah terlewat.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: keterdiferensialan yang bergantung pada titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan titik tempat keterdiferensialan gagal, lalu menyatakan akibatnya bagi pemakaian turunan di sekitar titik itu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan di beberapa titik berbeda</li>
    <li>Kegagalan yang hanya terjadi di satu titik</li>
    <li>Contoh f(x, y) = x²y/(x² + y²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterdiferensialan dapat bergantung pada titik yang diperiksa. Sebuah fungsi dapat terdiferensialkan di semua titik kecuali satu titik bermasalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa titik bermasalahnya, lalu periksa satu titik lain, kemudian bandingkan hasilnya, misalnya x²y/(x² + y²) gagal di titik asal tetapi berhasil di (1, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y/(x² + y²) tidak terdiferensialkan penuh di titik asal tetapi terdiferensialkan di titik lain. Latihan: periksa keterdiferensialan xy/(x² + y²) di titik (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas himpunan titik gagal yang membentuk kurva; seluruh contoh gagal di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan D serta menutup rangkaian keterdiferensialan. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.1 keterdiferensialan per titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang seluruh fungsi karena gagal di satu titik, padahal turunannya tetap sah di titik lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi Diferensial Total dalam Model Fisika dan Ekonomi</h2></summary>

<p><strong>Batas bab:</strong> Tanpa pembahasan model dinamik dan tanpa optimasi; perubahan model dibaca pada satu titik dengan perubahan kecil.</p>

<p><strong>Catatan:</strong> Bab ini memakai diferensial total untuk memperkirakan perubahan model yang dipengaruhi banyak peubah. Setiap model dibaca sebagai rumus, ditaksir perubahannya, lalu tafsirnya diperiksa dengan satuan.</p>

  <details>
  <summary><h3>A. Menaksir perubahan besaran fisika</h3></summary>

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
  <p>Pertama susun rumusnya, lalu hitung turunan parsialnya, kemudian jumlahkan sumbangan perubahan kecil, misalnya volume silinder memberi 2πrh dr + πr² dh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume silinder dengan r = 2, h = 5, dr = 0,1, dan dh = 0,2 berubah dengan taksiran 2π · 2 · 5 · 0,1 + π · 4 · 0,2 = 2,8π. Latihan: taksir perubahan volume balok p q t dengan perubahan 0,1 pada tiap sisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas ketidakpastian pengukuran secara statistik; seluruh perubahan dibaca sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan rumus volume Buku 01 Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 aplikasi fisika.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sumbangan perubahan tanpa memeriksa satuan tiap suku.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir perubahan besaran ekonomi</h3></summary>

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
  <p>Pertama susun fungsi ekonominya, lalu hitung turunan parsialnya, kemudian jumlahkan sumbangan perubahannya, misalnya pendapatan 30x + 45y + xy memberi (30 + y) dx + (45 + x) dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pendapatan P(x, y) = 30x + 45y + xy di (10, 20) dengan dx = 1 dan dy = 1 berubah dengan taksiran 105. Latihan: taksir perubahan biaya C(x, y) = 4x + 6y + 0,5xy di (20, 10) dengan dx = 2 dan dy = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas elastisitas permintaan; besaran itu hanya disebut sebagai perbandingan laju.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan model verbal Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 aplikasi ekonomi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan sumbangan perubahan pada titik yang salah, sehingga koefisiennya keliru.</p>

  </details>

  <details>
  <summary><h3>C. Membaca koefisien diferensial sebagai laju nyata</h3></summary>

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
  <p>Pertama hitung turunan parsialnya, lalu substitusikan titiknya, kemudian tafsirkan nilainya, misalnya biaya marginal 4 berarti biaya naik 4 satuan per satuan bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C(x, y) = 4x + 6y + 0,5xy di (20, 10), koefisien x adalah 9 dan koefisien y adalah 16. Latihan: tafsirkan kedua koefisien itu dalam kalimat biaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koefisien yang berubah tanda di sekitar titik lain; tafsir dibatasi pada satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir laju Bab 2. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 tafsir koefisien diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan koefisien hasil diferensial sebagai nilai fungsi, padahal koefisien itu laju.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa taksiran dengan hitungan langsung</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa taksiran diferensial dengan hitungan langsung, lalu menyimpulkan apakah taksirannya memadai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan taksiran dan nilai sebenarnya</li>
    <li>Penyimpangan relatif sebagai pemeriksa</li>
    <li>Contoh volume silinder dengan perubahan kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Taksiran diferensial diperiksa dengan menghitung perubahan sebenarnya. Penyimpangan relatif yang kecil menunjukkan taksiran memadai untuk perubahan kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung perubahan sebenarnya, lalu bandingkan dengan taksiran, kemudian hitung penyimpangan relatifnya, misalnya taksiran 2,8π dan perubahan sebenarnya 2,93π memberi penyimpangan sekitar 5 persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume silinder dengan r = 2, h = 5, dr = 0,1, dan dh = 0,2 berubah sebenarnya sekitar 2,93π, sedangkan taksirannya 2,8π. Latihan: periksa taksiran perubahan luas persegi panjang 4 × 5 dengan perubahan 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas koreksi orde kedua; koreksi itu hanya disebut sebagai sumber penyimpangan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan pemeriksaan hasil Bab 17 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 pemeriksaan taksiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap taksiran selalu tepat untuk perubahan besar, sehingga penyimpangannya tidak diperiksa.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: model dengan peubah yang saling bergantung</h3></summary>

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
  <p>Pertama periksa apakah ada hubungan antarbeubah, lalu pilih aturan rantai bila ada, kemudian bandingkan hasilnya, misalnya h = 2r membuat volume hanya bergantung pada r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume silinder dengan h = 2r menjadi 2πr³, sehingga perubahannya ditaksir 6πr² dr dan bukan dengan dua suku terpisah. Latihan: taksir perubahan volume silinder dengan h = 3r pada r = 2 dan dr = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas sistem dengan lebih dari satu batasan; bentuk itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan rantai Bab 9. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 model dengan peubah terikat.</p>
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
  <p>Pertama periksa lambangnya, lalu tentukan peubah yang bergerak, kemudian turunkan ulang suku demi suku, misalnya x²y terhadap x memberi 2xy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ∂/∂x dari x²y adalah 2xy, bukan 2xy², karena y dikunci sebagai pengali. Latihan: tentukan ∂/∂y dari x²y + y³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kekeliruan notasi turunan total; pembahasan dibatasi pada lambang parsial.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 2 dan aturan dasar Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 kekeliruan penguncian peubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan peubah yang dikunci, sehingga muncul pangkat yang tidak seharusnya.</p>

  </details>

  <details>
  <summary><h3>B. Mencampur notasi turunan parsial dan total</h3></summary>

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
  <p>Pertama periksa berapa peubah yang memengaruhi fungsi, lalu pilih lambangnya, kemudian tulis hasilnya, misalnya z = xy dengan x = x(t) memerlukan dz/dt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: z = xy dengan x bergantung t menuliskan dz/dt = y x'(t) dan bukan ∂z/∂t yang tidak bermakna. Latihan: tentukan lambang yang tepat untuk laju C terhadap waktu bila kedua peubahnya bergantung waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas notasi turunan tingkat tinggi secara rinci; notasi itu hanya disebut sebagai perluasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 9 dan notasi turunan Bab 5. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 kekeliruan notasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai lambang ∂ pada fungsi satu peubah, sehingga arti lambangnya menjadi kabur.</p>

  </details>

  <details>
  <summary><h3>C. Menjumlahkan galat tanpa nilai mutlak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan kekeliruan penjumlahan galat tanpa nilai mutlak, lalu memperbaikinya dengan batas terburuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbangan galat yang dapat saling meniadakan</li>
    <li>Nilai mutlak sebagai batas terburuk</li>
    <li>Contoh luas p q dengan galat berlawanan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat hasil harus dijumlahkan dengan nilai mutlak agar sumbangannya tidak saling meniadakan. Penjumlahan tanpa nilai mutlak memberi batas yang terlalu kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah nilai mutlak dipakai, lalu jumlahkan sumbangan tiap peubah, kemudian bandingkan dengan perubahan sebenarnya, misalnya luas p q memberi q Δp + p Δq.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas 4 × 5 dengan galat 0,1 pada tiap sisi memiliki batas galat 0,9, bukan 0,1 karena suku berlawanan tanda. Latihan: hitung batas galat volume 2 × 3 × 4 dengan galat 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas galat yang saling bergantung secara statistik; seluruh galat dibaca sebagai batas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai propagasi galat Bab 8 dan nilai mutlak Buku 01 Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 kekeliruan nilai mutlak galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat berlawanan tanda saling meniadakan, sehingga batas galat dilaporkan terlalu kecil.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan keterdiferensialan dari turunan parsial</h3></summary>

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
  <p>Pertama periksa turunan parsialnya, lalu periksa batas sisanya, kemudian simpulkan, misalnya xy/(x² + y²) gagal pada langkah kedua.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = xy/(x² + y²) memiliki kedua turunan parsial nol di titik asal tetapi tidak terdiferensialkan penuh di sana. Latihan: periksa keterdiferensialan x²y/(x² + y²) di titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bukti formal keterdiferensialan; pemeriksaan memakai batas sisa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai keterdiferensialan Bab 13 dan ketakterturunan Bab 6. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 kekeliruan keterdiferensialan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap turunan parsial yang ada sudah cukup, sehingga pendekatan linear dipakai pada fungsi yang tidak sah.</p>

  </details>

  <details>
  <summary><h3>E. Daftar periksa sebelum jawaban dikumpulkan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban turunan sudah layak dikumpulkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan arah, lambang, dan tanda</li>
    <li>Pemeriksaan dengan nilai di satu titik</li>
    <li>Contoh daftar periksa empat butir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa akhir memuat empat butir: arah turunan, lambang, tanda, dan satu nilai pembanding di titik uji. Keempatnya menangkap sebagian besar kekeliruan pada bab ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arahnya, lalu lambangnya, kemudian tandanya, dan terakhir nilai di satu titik, misalnya 2xy di (1, 2) bernilai 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil ∂/∂x dari x²y adalah 2xy yang di (1, 2) bernilai 4, sesuai hasil bagi selisih kecil. Latihan: jalankan daftar periksa pada ∂/∂y dari x²y + y³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian jawaban secara formal; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 daftar periksa turunan.</p>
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
  <p>Pertama baca pertanyaannya, lalu periksa apakah hanya satu peubah bergerak, kemudian pakai turunan parsial, misalnya laju biaya terhadap satu bahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan tentang perubahan biaya terhadap bahan pertama saja diselesaikan dengan ∂C/∂x. Latihan: tentukan alat untuk pertanyaan tentang perubahan hasil terhadap tenaga kerja saja.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai notasi operator; seluruh pemilihan alat dijelaskan lewat ciri masalah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 2 dan tafsir laju Bab 2. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 pemilihan alat.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai diferensial total untuk pertanyaan satu arah, sehingga jawabannya berlebih.</p>

  </details>

  <details>
  <summary><h3>B. Ciri masalah yang memerlukan diferensial total</h3></summary>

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
  <p>Pertama periksa berapa peubah yang berubah, lalu susun diferensial totalnya, kemudian hitung taksirannya, misalnya volume dengan tiga sisi berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksiran perubahan volume balok ketika ketiga sisinya berubah memerlukan diferensial total. Latihan: tentukan alat untuk taksiran perubahan pendapatan ketika dua harga berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas diferensial orde dua; taksiran dibatasi pada orde satu.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan aplikasi Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 pemilihan diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial pada masalah perubahan gabungan, sehingga sumbangan peubah lain hilang.</p>

  </details>

  <details>
  <summary><h3>C. Ciri masalah yang memerlukan turunan implisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali ciri masalah yang memerlukan turunan implisit, lalu menerapkannya pada satu contoh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan yang tidak dapat dipisahkan</li>
    <li>Pertanyaan tentang kemiringan kurva</li>
    <li>Contoh lingkaran x² + y² = 25</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan implisit dipilih bila peubah terikatnya tidak dapat atau tidak perlu dipisahkan. Alat ini juga dipakai saat yang ditanyakan hanya kemiringan di satu titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa apakah pemisahan peubah mudah, lalu pilih turunan implisit bila tidak, kemudian hitung di titik yang diminta, misalnya lingkaran memberi −x/y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kemiringan lingkaran x² + y² = 25 di titik (3, 4) adalah −3/4 yang diperoleh secara implisit. Latihan: tentukan kemiringan x² + xy = 4 di titik (2, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pemilihan cabang pada persamaan yang bercabang; pemilihan diserahkan pada titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan implisit Bab 10. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 pemilihan implisit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memisahkan peubah pada persamaan yang bercabang lalu memakai cabang yang salah.</p>

  </details>

  <details>
  <summary><h3>D. Ciri masalah yang memerlukan aturan rantai</h3></summary>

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
  <p>Pertama petakan jalur ketergantungannya, lalu susun suku tiap jalur, kemudian jumlahkan, misalnya biaya dengan dua bahan bergantung waktu memberi dua suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya C(x, y) dengan x dan y bergantung waktu diturunkan dengan aturan rantai menjadi C_x x' + C_y y'. Latihan: susun suku aturan rantai untuk hasil P(x, y) dengan x dan y bergantung waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas aturan rantai pada fungsi bernilai vektor; bentuk itu menjadi bahan Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan rantai Bab 9 dan laju terbatas Bab 11. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.5 pemilihan aturan rantai.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ketergantungan peubah perantara, sehingga satu suku hilang.</p>

  </details>

  <details>
  <summary><h3>E. Peta keputusan dan pemeriksaan silang</h3></summary>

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
  <p>Pertama tanyakan jumlah peubah yang berubah, lalu periksa ketergantungannya, kemudian pilih alat dan periksa dengan cara kedua, misalnya aturan rantai diperiksa dengan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju biaya dengan dua bahan bergantung waktu dihitung dengan aturan rantai dan diperiksa dengan substitusi langsung sebelum diturunkan. Latihan: pilih alat dan pemeriksa untuk laju volume dengan jari-jari bergantung tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang memerlukan lebih dari dua alat sekaligus; soal seperti itu dipecah menjadi dua bagian.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan pemeriksaan Bab 17 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 peta keputusan turunan.</p>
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
  <p>Pertama turunkan terhadap x, lalu terhadap y, kemudian substitusikan titiknya, misalnya x³y² − 2xy memberi f_x = 3x²y² − 2y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³y² − 2xy + 5 memberi f_x = 3x²y² − 2y dan f_y = 2x³y − 2x, sehingga di (1, 1) nilainya 1 dan 0. Latihan: hitung f_x dan f_y dari 2x²y³ + x di (1, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas polinomial berderajat lebih dari empat; derajat itu sudah cukup melatih seluruh aturan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan dasar Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 latihan orde satu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan konstanta 5 menjadi 5 lagi, padahal turunannya nol.</p>

  </details>

  <details>
  <summary><h3>B. Latihan orde satu pada hasil kali dan hasil bagi</h3></summary>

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
  <p>Pertama tandai pembilang dan penyebut atau kedua faktornya, lalu terapkan aturannya, kemudian sederhanakan, misalnya (x + 2y)(x − y) memberi 2x + y terhadap x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = (x + 2y)(x − y) memberi f_x = 2x + y dan f_y = x − 4y. Latihan: hitung f_x dari (x² + y)/(x − y).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyederhanaan dengan pemfaktoran tingkat lanjut; hasil cukup ditulis sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai aturan hasil kali dan hasil bagi Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 latihan aturan hasil kali.</p>
  <h4>Kesalahan umum</h4>
  <p>Menurunkan kedua faktor sekaligus, sehingga hasilnya kelebihan suku.</p>

  </details>

  <details>
  <summary><h3>C. Latihan orde dua dan turunan campuran</h3></summary>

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
  <p>Pertama hitung turunan orde satu, lalu turunkan sekali lagi, kemudian bandingkan kedua turunan campuran, misalnya x³y + xy² memberi f_xx = 6xy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x³y + xy² memberi f_xx = 6xy, f_yy = 2x, dan f_xy = 3x² + 2y. Latihan: hitung keempat turunan orde dua dari x²y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas turunan orde tiga; pembahasan dibatasi pada orde dua.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai orde dua Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 latihan orde dua.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan pada turunan campuran lalu menganggap hasilnya berbeda, padahal fungsinya mulus.</p>

  </details>

  <details>
  <summary><h3>D. Latihan campuran orde satu dan diferensial total</h3></summary>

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
  <p>Pertama hitung kedua turunan parsial, lalu susun diferensial totalnya, kemudian taksir perubahannya, misalnya x²y memberi 2xy dx + x² dy.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x²y di (2, 3) dengan dx = 0,1 dan dy = 0,1 berubah dengan taksiran 1,6. Latihan: taksir perubahan xy² di (1, 2) dengan dx = 0,2 dan dy = 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penyimpangan taksiran; penyimpangan itu dibahas pada Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai diferensial total Bab 7 dan Subbab A. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 latihan campuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial yang salah titik, sehingga koefisiennya tidak sesuai.</p>

  </details>

  <details>
  <summary><h3>E. Latihan berjenjang dengan pemeriksaan seragam</h3></summary>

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
  <p>Pertama kerjakan butir termudah, lalu naik ke butir yang lebih rumit, kemudian periksa semuanya di titik yang sama, misalnya titik (1, 1) untuk seluruh butir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: empat butir tentang x²y, xy², x²y², dan x³y diperiksa di titik (1, 1) yang memberi nilai turunan 2, 1, 2, dan 3. Latihan: periksa f_x dari xy³ di titik (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian otomatis; pemeriksaan dikerjakan sendiri dengan satu titik uji.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 latihan berjenjang.</p>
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
  <p>Pertama cari titik yang membuat kedua turunan parsial nol, lalu kumpulkan sebagai calon, kemudian periksa jenisnya dengan alat lain, misalnya x² + y² memberi calon di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki f_x = 2x dan f_y = 2y yang nol di titik asal, sehingga titik asal menjadi calon. Latihan: cari titik calon f(x, y) = x² + 4y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai istilah titik kritis secara formal; istilah titik calon dipakai agar jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai turunan parsial Bab 3 dan bentuk permukaan Bab 5 Buku 15. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 titik kritis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan titik calon sebagai titik terendah tanpa memeriksa bentuk permukaannya.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa turunan pertama saja tidak cukup</h3></summary>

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
  <p>Pertama cari titik calon kedua fungsi, lalu bandingkan bentuk permukaannya, kemudian simpulkan perbedaannya, misalnya x² + y² memberi lembah dan x² − y² memberi pelana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² dan g(x, y) = x² − y² sama-sama memiliki calon di titik asal, tetapi yang pertama lembah dan yang kedua pelana. Latihan: bandingkan jenis calon pada x² + 2y² dan −x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai uji turunan kedua secara penuh; uji itu menjadi bahan Subbab C dan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan permukaan pelana Bab 9 Buku 15. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 titik kritis dan jenisnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap titik calon sebagai titik terendah karena turunannya nol.</p>

  </details>

  <details>
  <summary><h3>C. Peran turunan kedua dalam menilai jenis titik</h3></summary>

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
  <p>Pertama hitung kedua turunan kedua, lalu periksa tandanya, kemudian simpulkan jenisnya, misalnya x² + y² memberi keduanya positif sehingga lembah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memiliki f_xx = 2 dan f_yy = 2 sehingga titik asal lembah, sedangkan x² − y² memiliki tanda berlawanan sehingga pelana. Latihan: nilai jenis calon pada −x² − y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas bentuk uji lengkap dengan suku campuran; suku itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan turunan orde dua Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 uji turunan kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Memeriksa tanda satu turunan kedua saja, padahal arah lain dapat memberi tanda berlawanan.</p>

  </details>

  <details>
  <summary><h3>D. Membaca jenis titik dari penampang potong</h3></summary>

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
  <p>Pertama potong permukaan melalui titik calon pada dua arah, lalu bandingkan bentuknya, kemudian simpulkan jenis titiknya, misalnya x² + y² memberi parabola terbuka ke atas pada kedua arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x, y) = x² + y² memberi parabola terbuka ke atas pada kedua penampang sehingga titik asal lembah, sedangkan x² − y² memberi satu terbuka ke atas dan satu ke bawah. Latihan: nilai jenis titik asal pada −x² − 4y².</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai penampang miring; penampang sejajar sumbu sudah cukup untuk membedakan tiga jenis titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan C serta penampang potong Bab 6 Buku 15. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.5 penampang dan jenis titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu penampang saja, sehingga permukaan pelana tampak sebagai lembah.</p>

  </details>

  <details>
  <summary><h3>E. Menyiapkan pertanyaan untuk Buku 18</h3></summary>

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
  <p>Pertama kumpulkan pertanyaan yang belum terjawab, lalu pasangkan dengan alat penjawabnya, kemudian catat urutan pembahasannya, misalnya uji turunan kedua lalu pengali Lagrange.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pertanyaan tentang jenis titik calon dijawab uji turunan kedua, sedangkan nilai terbesar pada kurva batas dijawab pengali Lagrange. Latihan: sebutkan alat untuk mencari nilai terbesar pada cakram tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menjawab pertanyaan itu di bab ini; seluruhnya dicatat sebagai persiapan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian pendahuluan optimasi. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 persiapan optimasi.</p>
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
  <p>Pertama kenali besaran P dan x, lalu tentukan satuannya, kemudian tafsirkan lambangnya, misalnya pendapatan per satuan barang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila P bersatuan juta rupiah dan x bersatuan unit, maka ∂P/∂x bersatuan juta rupiah per unit. Latihan: tentukan satuan ∂C/∂y bila C bersatuan ribu rupiah dan y bersatuan kilogram.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas konversi satuan; seluruh model memakai satuan yang sudah seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir laju Bab 2 dan notasi turunan Bab 5. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 tafsir satuan laju.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan satuan turunan sama dengan satuan fungsi, padahal turunan adalah perbandingan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung laju parsial pada titik model</h3></summary>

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
  <p>Pertama turunkan terhadap peubah yang diminta, lalu substitusikan titiknya, kemudian susun kalimat tafsirnya, misalnya P = 20x + 15y + 2xy memberi 20 + 2y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P(x, y) = 20x + 15y + 2xy di (10, 5) memberi ∂P/∂x = 30, artinya setiap tambahan satu unit x menaikkan produksi 30 satuan. Latihan: hitung dan tafsirkan ∂P/∂y di titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas laju rata-rata pada selang lebar; tafsir dibatasi pada laju sesaat di satu titik.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A dan aturan dasar Bab 3. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 laju parsial pada model.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun kalimat tafsir tanpa menyebut peubah yang dikunci, sehingga artinya kabur.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan dua laju parsial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua laju parsial pada titik yang sama, lalu menyimpulkan peubah mana yang lebih berpengaruh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan nilai kedua turunan parsial</li>
    <li>Kesimpulan pengaruh relatif</li>
    <li>Contoh produksi dengan dua masukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan dua laju parsial pada titik yang sama menunjukkan peubah mana yang lebih berpengaruh di titik itu. Perbandingan itu berlaku lokal, bukan untuk seluruh domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama hitung kedua turunan parsial di titik itu, lalu bandingkan nilainya, kemudian simpulkan pengaruh relatifnya, misalnya ∂P/∂x = 30 dan ∂P/∂y = 35.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada P(x, y) = 20x + 15y + 2xy di (10, 5), ∂P/∂y = 35 lebih besar daripada ∂P/∂x = 30 sehingga y lebih berpengaruh di titik itu. Latihan: bandingkan kedua laju pada C(x, y) = 4x + 6y + 0,5xy di (20, 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas perbandingan secara menyeluruh; kesimpulan hanya berlaku di titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan model ekonomi Bab 14. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 perbandingan laju parsial.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan pengaruh untuk seluruh domain dari perbandingan di satu titik.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa tafsir dengan satuan dan tanda</h3></summary>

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
  <p>Pertama periksa satuannya, lalu periksa tandanya, kemudian susun kalimat yang sesuai, misalnya ∂C/∂y = −3 berarti biaya turun 3 satuan per satuan y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ∂C/∂y = −3, maka setiap tambahan satu satuan y menurunkan biaya 3 satuan. Latihan: tafsirkan ∂P/∂x = −5 pada sebuah model pendapatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas tanda yang berubah di titik lain; tafsir dibatasi pada tanda di titik yang diperiksa.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab B dan tafsir tanda Bab 2. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.3 tafsir tanda laju.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan tanda negatif sebagai penurunan nilai mutlak, padahal artinya besaran turun.</p>

  </details>

  <details>
  <summary><h3>E. Kasus batas: laju nol dan laju yang tidak bermakna</h3></summary>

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
  <p>Pertama periksa nilainya, lalu periksa apakah titiknya masih di dalam batas model, kemudian simpulkan, misalnya laju nol berarti tidak peka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila ∂P/∂x = 0 di (5, 2), maka di titik itu perubahan x tidak mengubah pendapatan. Latihan: tafsirkan ∂C/∂y = 0 pada model biaya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas model dengan batas tak jelas; seluruh model memiliki batas yang dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir laju. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 laju nol pada model.</p>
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
  <p>Pertama kenali bentuk soalnya, lalu pilih alatnya, kemudian hitung, tafsirkan, dan periksa, misalnya soal laju gabungan memakai aturan rantai lalu diperiksa dengan substitusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal laju biaya dengan dua bahan bergantung waktu memakai aturan rantai pada langkah dua dan substitusi pada langkah lima. Latihan: jalankan kerangka lima langkah pada soal taksiran volume balok.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak menambah rumus baru; seluruh langkah memakai hasil bab sebelumnya.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum Bab 1 sampai Bab 19. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 tinjauan alat turunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati langkah tafsir, sehingga hasil hitung tidak pernah dihubungkan dengan besaran nyata.</p>

  </details>

  <details>
  <summary><h3>B. Satu soal dibaca dengan tiga alat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca satu soal dengan tiga alat berbeda, lalu membandingkan jawaban yang dihasilkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan dengan turunan parsial</li>
    <li>Pembacaan dengan diferensial total dan aturan rantai</li>
    <li>Contoh volume silinder</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu soal dapat dibaca dengan beberapa alat, dan hasilnya harus saling sesuai. Perbandingan itu memperkuat keyakinan pada jawaban sekaligus memeriksa pemilihan alat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama baca soal dengan turunan parsial, lalu dengan diferensial total, kemudian dengan aturan rantai bila ada ketergantungan, misalnya volume silinder dengan tinggi bergantung jari-jari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: volume silinder dengan h bergantung r dibaca dengan aturan rantai sebagai 6πr² dr, dan hasil yang sama diperoleh dari substitusi langsung. Latihan: baca soal luas persegi panjang dengan sisi bergantung waktu memakai dua alat.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas soal yang hanya dapat dibaca satu alat; seluruh contoh dapat diperiksa dua cara.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 9 dan Bab 14. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 beberapa alat untuk satu soal.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua alat yang sebenarnya memakai asumsi berbeda, sehingga selisihnya bukan kekeliruan.</p>

  </details>

  <details>
  <summary><h3>C. Menilai ketelitian taksiran</h3></summary>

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
  <p>Pertama hitung perubahan sebenarnya, lalu bandingkan dengan taksiran, kemudian hitung penyimpangan relatifnya, misalnya perubahan 0,1 memberi penyimpangan di bawah lima persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksiran perubahan luas persegi sisi 10 dengan perubahan 0,1 menyimpang sekitar 0,5 persen, sedangkan perubahan 0,5 menyimpang lebih dari dua persen. Latihan: nilai ketelitian taksiran volume kubus sisi 5 dengan perubahan 0,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kriteria penerimaan formal; ambang lima persen dipakai sebagai patokan praktis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 7 dan Bab 14. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 ketelitian taksiran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan taksiran selalu tepat karena rumusnya benar, tanpa menghitung penyimpangannya.</p>

  </details>

  <details>
  <summary><h3>D. Meninjau kembali hasil yang mencurigakan</h3></summary>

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
  <p>Pertama tandai cirinya, lalu periksa alat yang dipilih, kemudian periksa titik substitusinya, misalnya laju 250 pada model berskala puluhan menandakan salah titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laju ∂P/∂x = 250 pada model dengan koefisien 20 menandakan titik substitusi yang keliru. Latihan: telusuri penyebab laju negatif pada model pendapatan yang seharusnya naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak memakai perangkat lunak pemeriksa; penelusuran dikerjakan dengan tangan pada tiap langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 dan menutup rangkaian tinjauan bersama daftar pemeriksa akhir. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 penelusuran hasil mencurigakan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil mencurigakan karena angkanya bulat, tanpa menelusuri alat dan titiknya.</p>

  </details>

  <details>
  <summary><h3>E. Daftar pemeriksa akhir</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar pemeriksa akhir, lalu memutuskan apakah jawaban sudah lengkap dan layak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan arah dan lambang</li>
    <li>Pemeriksaan satuan, tafsir, dan titik uji</li>
    <li>Contoh daftar lima butir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar pemeriksa akhir memuat lima butir: arah turunan, lambang, satuan, tafsir, dan satu titik uji. Kelima butir itu menutup kekeliruan yang paling sering muncul.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama periksa arah dan lambangnya, lalu satuannya, kemudian tafsir dan titik ujinya, misalnya ∂P/∂x = 30 diperiksa pada titik (10, 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil ∂P/∂x = 30 dengan satuan juta rupiah per unit dan tafsir yang benar lolos seluruh butir daftar periksa. Latihan: jalankan daftar periksa pada hasil ∂C/∂y = 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas penilaian formal; daftar periksa dipakai sendiri oleh pembaca.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Bab 15 dan menutup rangkaian tinjauan. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.4 daftar pemeriksa akhir.</p>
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
  <p>Pertama susun rumus permintaannya, lalu hitung kedua turunan parsialnya, kemudian bandingkan kepekaannya, misalnya Q = 100 − 2p + q memberi −2 terhadap p dan 1 terhadap q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q(p, q) = 100 − 2p + q di (10, 12) bernilai 92, dengan ∂Q/∂p = −2 dan ∂Q/∂q = 1. Latihan: hitung kedua turunan parsial dari Q(p, q) = 120 − 3p + 2q.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas kesetimbangan pasar; kesetimbangan itu memerlukan sistem persamaan dan menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir laju Bab 19 dan aturan dasar Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 studi kasus permintaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan tanda positif pada ∂Q/∂q sebagai kenaikan permintaan barang pertama, padahal itu permintaan barang kedua.</p>

  </details>

  <details>
  <summary><h3>B. Kasus biaya produksi dengan dua masukan terikat</h3></summary>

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
  <p>Pertama substitusikan batasannya, lalu turunkan terhadap masukan yang bergerak, kemudian tafsirkan hasilnya, misalnya C = 3x + 5(40 − x) memberi laju −2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C(x, y) = 3x + 5y dengan x + y = 40 menjadi 200 − 2x, sehingga laju totalnya −2. Latihan: hitung laju total C(x, y) = 4x + 7y dengan x + y = 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas pilihan masukan yang optimum; pilihan itu menjadi bahan Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai laju terbatas Bab 11. Sumber: Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 studi kasus biaya terbatas.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai turunan parsial sebagai laju total, sehingga pengaruh batasan hilang.</p>

  </details>

  <details>
  <summary><h3>C. Kasus galat pengukuran pada hasil hitung</h3></summary>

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
  <p>Pertama kumpulkan batas galat tiap pengukuran, lalu rambatkan dengan diferensial total, kemudian nilai kelayakannya, misalnya luas 20 × 30 dengan galat 0,2 memberi batas 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: luas lahan 20 ± 0,2 kali 30 ± 0,2 adalah 600 dengan batas galat 30 · 0,2 + 20 · 0,2 = 10. Latihan: taksir batas galat volume 5 × 4 × 3 dengan galat 0,1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas selang kepercayaan; seluruh galat dibaca sebagai batas terburuk.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai propagasi galat Bab 8 dan pemeriksaan Bab 14. Sumber: Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 studi kasus galat.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan galat relatif pada luas, padahal jumlah galat relatif berlaku pada perkalian.</p>

  </details>

  <details>
  <summary><h3>D. Kasus suhu pada pelat dan laju pada satu arah</h3></summary>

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
  <p>Pertama susun rumus suhunya, lalu hitung kedua turunan parsial, kemudian bandingkan nilainya, misalnya T = 100 − 2x² − 5y² memberi −4x dan −10y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T(x, y) = 100 − 2x² − 5y² di (1, 2) memiliki ∂T/∂x = −4 dan ∂T/∂y = −20, sehingga suhu lebih cepat turun pada arah y. Latihan: tentukan laju pada arah x dan y di titik (2, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas arah perubahan tercepat secara umum; arah itu memerlukan gradien pada Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai tafsir laju Bab 19 dan turunan parsial Bab 3. Sumber: Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 studi kasus suhu.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan besar laju tanpa memperhatikan titiknya, sehingga kesimpulannya berlaku di tempat lain.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun laporan singkat hasil analisis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan singkat hasil analisis model, lalu memeriksa kelengkapan bagiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian model, perhitungan, tafsir, dan pemeriksaan</li>
    <li>Pemeriksaan kelengkapan laporan</li>
    <li>Contoh laporan analisis biaya terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan singkat memuat empat bagian: model, perhitungan, tafsir, dan pemeriksaan. Laporan yang lengkap dapat dibaca ulang tanpa membuka catatan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama tulis modelnya, lalu catat perhitungannya, kemudian susun tafsir dan pemeriksaannya, misalnya laporan biaya terbatas memuat laju total −2 beserta pemeriksaannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: laporan biaya C(x, y) = 3x + 5y dengan x + y = 40 mencatat laju total −2 dan pemeriksaan pada x = 10. Latihan: susun laporan singkat untuk kasus luas lahan 20 × 30.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan tidak membahas format laporan formal; empat bagian itu sudah cukup untuk keperluan belajar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai Subbab A sampai D dan menutup Buku 16. Sumber: Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.4 laporan analisis model.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan laporan tanpa bagian pemeriksaan, sehingga kekeliruan hitung tidak pernah tertangkap.</p>

  </details>

</details>
