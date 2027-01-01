<h1>Ekspansi Termal dan Keberadaan Anharmonisitas</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ekspansi termal dan anharmonisitas pada zat padat: koefisien alpha/beta, potensial antaratom asimetris, parameter Grüneisen dan persamaan Mie-Grüneisen, ekspansi suhu rendah/tinggi, ekspansi termal negatif (NTE), anisotropi, hubungan modulus Bulk dan titik leleh, efek Invar, pergeseran frekuensi fonon, kaitan hamburan Umklapp, dilatometri/VT-XRD, pendekatan kuasiharmonik (QHA), serta aplikasi desain material. Retak termal dibahas pada bidang Teknik Mesin.</p>

<details>
<summary><h2>Bab 1: Pengantar Ekspansi Termal pada Zat Padat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan definisi, skala, dan asal mikroskopis ekspansi termal zat padat serta menetapkan batas pembahasan terhadap analisis retak termal Teknik Mesin.</p>
  <details>
  <summary><h3>A. Definisi koefisien ekspansi termal linear alpha dan volumetrik beta</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan perubahan panjang dan volume relatif terhadap perubahan suhu pada kondisi tekanan yang dinyatakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang dan volume dari koefisien ekspansi serta perubahan suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Koefisien linear alpha didefinisikan sebagai perubahan panjang relatif per perubahan suhu, sedangkan beta adalah perubahan volume relatif per perubahan suhu pada kondisi mekanis yang ditetapkan. Keduanya umumnya bergantung pada suhu dan dinyatakan dalam K⁻¹, dengan panjang dan volume masing-masing dalam m dan m³. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah koefisien ekspansi linear dalam K⁻¹; beta adalah koefisien ekspansi volumetrik dalam K⁻¹; L adalah panjang dalam m; V adalah volume dalam m³; delta T adalah perubahan suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha = (1/L)(dL/dT) dan beta = (1/V)(dV/dT). Langkah 1: tentukan alpha atau beta yang sesuai dengan besaran yang diukur. Langkah 2: untuk koefisien konstan pada rentang suhu tersebut, hitung delta L = alpha L0 delta T atau delta V = beta V0 delta T.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang baja panjang 2,00 m dengan alpha = 12,0 × 10⁻⁶ K⁻¹ dipanaskan 50,0 K; delta L = 12,0 × 10⁻⁶ × 2,00 × 50,0 = 0,00120 m = 1,20 mm. Latihan: batang 1,00 m dengan alpha sama dipanaskan 20,0 K; (Jawaban: delta L = 0,000240 m = 0,240 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas definisi dan perhitungan ekspansi bebas sederhana, bukan tegangan termal atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyiapkan hubungan khusus antara alpha dan beta pada subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap alpha dan beta memiliki satuan berbeda, padahal keduanya berdimensi K⁻¹.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan beta = 3 alpha pada kristal kubik isotropik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan koefisien volumetrik dan linear untuk kristal kubik dengan respons ekspansi isotropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh beta dari alpha dan mengenali syarat simetri yang membuat hubungan tersebut berlaku.</p>
  <h4>Poin bahasan</h4><p>Untuk kristal kubik, simetri membuat koefisien ekspansi linear sama pada tiga arah kristalografi, sehingga perubahan volume relatif pada perubahan kecil suhu merupakan jumlah kontribusi ketiga arah. Dengan mengabaikan suku orde lebih tinggi dalam regangan, diperoleh beta = 3 alpha; kesimpulan ini tidak otomatis berlaku untuk kristal anisotropik nonkubik. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah koefisien ekspansi linear dalam K⁻¹; beta adalah koefisien ekspansi volumetrik dalam K⁻¹; kristal kubik memiliki tiga sumbu kisi yang setara dalam simetri; isotropik berarti respons ekspansi sama ke segala arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>beta = 3 alpha untuk ekspansi isotropik kecil. Langkah 1: masukkan nilai alpha dalam K⁻¹ dan pastikan asumsi kristal kubik isotropik berlaku. Langkah 2: kalikan alpha dengan 3 untuk memperoleh beta dalam K⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Kristal kubik dengan alpha = 2,50 × 10⁻⁶ K⁻¹ memiliki beta = 3 × 2,50 × 10⁻⁶ = 7,50 × 10⁻⁶ K⁻¹. Latihan: jika alpha = 4,00 × 10⁻⁶ K⁻¹, tentukan beta; (Jawaban: beta = 1,20 × 10⁻⁵ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi hubungan pada ekspansi isotropik kecil kristal kubik dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 1A memperkenalkan kedua koefisien, sedangkan subbab 1C membandingkan skala nilainya pada bahan berbeda.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menerapkan beta = 3 alpha pada kuarsa anisotropik tanpa membedakan arah kristalnya.</p>
  </details>
  <details>
  <summary><h3>C. Rentang nilai alpha khas: kuarsa, silikon, baja, aluminium, polimer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan orde besaran koefisien ekspansi linear pada suhu ruang dan menegaskan pengaruh arah serta jenis bahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan bahan berdasarkan nilai alpha perkiraan dan menggunakan angka yang sesuai dengan bahan serta kondisi yang disebutkan.</p>
  <h4>Poin bahasan</h4><p>Di sekitar suhu ruang, silikon memiliki alpha sekitar 2,6 × 10⁻⁶ K⁻¹, baja karbon sekitar 11-13 × 10⁻⁶ K⁻¹, dan aluminium sekitar 23 × 10⁻⁶ K⁻¹; angka bahan nyata dapat berubah menurut komposisi dan suhu. Kuarsa kristalin bersifat anisotropik, dengan nilai kira-kira 7,5 × 10⁻⁶ K⁻¹ sejajar sumbu c dan 13,7 × 10⁻⁶ K⁻¹ tegak lurus sumbu c, sedangkan polimer seperti polietilena dapat berada pada orde 100-200 × 10⁻⁶ K⁻¹. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah koefisien ekspansi linear dalam K⁻¹; suhu ruang di sini berarti sekitar 20-25 °C; nilai polimer dan kuarsa harus dikaitkan dengan jenis, orientasi, serta keadaan bahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk taksiran perubahan panjang, delta L = alpha L0 delta T. Langkah 1: pilih alpha yang sesuai dengan bahan, orientasi, dan rentang suhu. Langkah 2: kalikan alpha dengan panjang awal L0 dalam m dan perubahan suhu delta T dalam K.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang aluminium 1,00 m dengan alpha taksiran 23 × 10⁻⁶ K⁻¹ dipanaskan 40 K, sehingga delta L = 23 × 10⁻⁶ × 1,00 × 40 = 0,000920 m = 0,920 mm. Latihan: batang silikon 1,00 m dengan alpha 2,6 × 10⁻⁶ K⁻¹ dipanaskan 40 K; (Jawaban: delta L = 0,000104 m = 0,104 mm).</p>
  <h4>Batas Cakupan</h4><p>Angka pada subbab ini merupakan nilai perkiraan sekitar suhu ruang dan tidak mencakup karakterisasi lengkap atau analisis retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B memberi konteks hubungan ekspansi linear dan volumetrik, sedangkan subbab 1D menjelaskan asal mikroskopis ekspansi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah memakai satu nilai alpha kuarsa untuk semua arah kristal tanpa memperhitungkan anisotropi.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa pendekatan kisi harmonik sempurna gagal menghasilkan ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa osilasi atom pada potensial harmonik simetris tidak menggeser jarak rata-rata antaratom saat suhu berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan secara matematis mengapa model harmonik murni tidak menghasilkan ekspansi termal kisi.</p>
  <h4>Poin bahasan</h4><p>Dalam potensial harmonik U(x) = kx²/2, distribusi kesetimbangan terhadap simpangan x simetris terhadap x = 0 pada setiap suhu. Karena itu nilai rata-rata simpangan tetap nol, sehingga model harmonik murni tidak memprediksi perubahan jarak rata-rata kisi akibat pemanasan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>U adalah energi potensial dalam J; x adalah simpangan atom dari posisi setimbang dalam m; k adalah konstanta gaya dalam N m⁻¹; kB adalah konstanta Boltzmann dalam J K⁻¹; T adalah suhu termodinamik dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(x) sebanding dengan exp[−U(x)/(kB T)] dan untuk U(x) = kx²/2 berlaku nilai rata-rata x = 0. Langkah 1: masukkan potensial harmonik ke distribusi kesetimbangan dan amati bahwa P(x) simetris. Langkah 2: hitung nilai rata-rata x, yang nol karena kontribusi simpangan positif dan negatif saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk potensial harmonik U(x) = kx²/2 pada suhu 300 K, kesimetrian distribusi memberi nilai rata-rata simpangan x = 0 m, berapa pun nilai positif k; model ini karenanya memprediksi tidak ada pergeseran rata-rata posisi atom. Latihan: berapa nilai rata-rata x pada suhu 500 K dalam model yang sama? (Jawaban: 0 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas keterbatasan model harmonik untuk ekspansi kisi, bukan mekanika retak termal Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C menyajikan nilai ekspansi bahan, sedangkan subbab 1E memperkenalkan penyebab mikroskopis yang hilang pada model harmonik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menyamakan kenaikan amplitudo getaran harmonik dengan pergeseran posisi rata-rata atom.</p>
  </details>
  <details>
  <summary><h3>E. Peran potensial antaratom asimetris (anharmonisitas)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana ketidaksimetrian potensial antaratom membuat jarak rata-rata tetangga bertambah saat suhu naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan bentuk potensial asimetris dengan pergeseran jarak rata-rata dan ekspansi makroskopis.</p>
  <h4>Poin bahasan</h4><p>Pada potensial antaratom anharmonik, sisi energi yang menahan atom saat jarak memendek biasanya lebih curam daripada sisi yang mengizinkan jarak memanjang, sehingga kenaikan energi termal menggeser jarak rata-rata ke arah yang lebih besar. Pergeseran mikroskopis ini terakumulasi sebagai ekspansi termal, sedangkan pendekatan harmonik hanya menggambarkan bagian kuadratik potensial di sekitar minimum. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>Anharmonisitas adalah penyimpangan potensial dari bentuk kuadratik murni; jarak antaratom dinyatakan dalam m; energi potensial dalam J; ekspansi termal makroskopis dinyatakan melalui alpha dalam K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koefisien alpha konstan, delta L = alpha L0 delta T. Langkah 1: tetapkan panjang awal L0 dan perubahan suhu delta T. Langkah 2: gunakan alpha positif untuk menghitung pertambahan panjang yang mewakili akibat kolektif anharmonisitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kristal sepanjang 0,500 m dengan alpha = 10,0 × 10⁻⁶ K⁻¹ dipanaskan 100 K; delta L = 10,0 × 10⁻⁶ × 0,500 × 100 = 0,000500 m = 0,500 mm. Latihan: untuk kristal yang sama, berapa delta L jika delta T = 20 K? (Jawaban: 0,000100 m = 0,100 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kaitan potensial antaratom dan ekspansi, bukan perhitungan tegangan atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D menunjukkan kegagalan potensial simetris, sedangkan subbab 1F menetapkan cakupan buku terhadap topik lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menganggap semua anharmonisitas selalu menghasilkan ekspansi positif pada setiap bahan dan suhu.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 13 terhadap retak termal Teknik Mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bahwa pembahasan Buku 13 berfokus pada ekspansi termal dan anharmonisitas, bukan pada prediksi retak komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan besaran dan model yang termasuk cakupan buku ini dari analisis kegagalan termomekanis.</p>
  <h4>Poin bahasan</h4><p>Cakupan bab ini adalah koefisien ekspansi, nilai khas bahan, serta penjelasan mikroskopis tentang anharmonisitas pada zat padat. Analisis retak termal memerlukan pembahasan tegangan, geometri komponen, kondisi batas, dan mekanika retak yang berada di luar cakupan Buku 13 ini. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 13 adalah bagian pembelajaran yang berfokus pada ekspansi termal dan anharmonisitas; retak termal adalah kerusakan yang memerlukan analisis mekanika padat; alpha dan beta masing-masing menyatakan koefisien ekspansi linear dan volumetrik dalam K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan pengantar yang dicakup adalah delta L = alpha L0 delta T, bukan kriteria kegagalan retak. Langkah 1: gunakan persamaan tersebut untuk menghitung perubahan panjang bebas dari data yang diberikan. Langkah 2: hentikan analisis pada perubahan panjang dan rujuk kerangka mekanika padat terpisah jika pertanyaannya menyangkut retak.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang bebas sepanjang 1,00 m dengan alpha = 12 × 10⁻⁶ K⁻¹ mengalami kenaikan suhu 50 K, sehingga delta L = 12 × 10⁻⁶ × 1,00 × 50 = 0,000600 m = 0,600 mm; hasil ini hanya menyatakan ekspansi bebas, bukan risiko retak. Latihan: jika panjang awal 2,00 m dan delta T tetap 50 K, berapa ekspansi bebasnya? (Jawaban: 0,00120 m = 1,20 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini secara khusus tidak membahas retak termal mekanika padat Teknik Mesin, tegangan termal terkekang, atau kriteria perambatan retak.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E menutup penjelasan fisika anharmonisitas, dan subbab 1A sampai 1E bersama-sama menetapkan materi yang dicakup Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya ialah menyimpulkan batang akan retak hanya dari perubahan panjang bebas tanpa mengetahui kekangan, tegangan, geometri, dan ketangguhan material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Potensial Antaratom Anharmonik dan Pergeseran Posisi Rata-Rata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas potensial satu dimensi di sekitar jarak kesetimbangan, makna koefisien anharmonik, dan hubungan pergeseran termal rata-rata dengan asimetri ikatan tanpa membahas respons makroskopik atau kerusakan material.</p>
  <details>
  <summary><h3>A. Ekspansi Taylor energi potensial U(x) hingga suku kubik dan kuartik</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan x sebagai simpangan dari minimum potensial dan tuliskan ekspansi dengan konvensi tanda yang konsisten untuk koefisien kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi koefisien hingga orde empat beserta satuan SI-nya dan memeriksa bahwa turunan pertama potensial nol di x = 0.</p>
  <h4>Poin bahasan</h4><p>Untuk simpangan kecil, potensial di sekitar minimum dapat ditulis U(x) = U0 + c x² - g x³ + f x⁴, dengan suku sisa berorde lebih tinggi diabaikan pada rentang yang dinyatakan. Tanda minus pada suku kubik adalah konvensi bab ini dan menentukan tanda pergeseran rata-rata; ekspansi Taylor umum diturunkan dari turunan U di titik minimum (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>U adalah energi potensial dalam joule (J), x adalah simpangan dalam meter (m), U0 adalah energi potensial di minimum dalam J, c adalah koefisien kuadrat dalam J m⁻², g adalah koefisien kubik dalam J m⁻³, dan f adalah koefisien kuartik dalam J m⁻⁴.</p>
  <h4>Rumus &amp; prosedur</h4><p>U(x) = U0 + U&#x27;&#x27;(0)x²/2 + U&#x27;&#x27;&#x27;(0)x³/6 + U&#x27;&#x27;&#x27;&#x27;(0)x⁴/24 + ... = U0 + c x² - g x³ + f x⁴ + ...; c = U&#x27;&#x27;(0)/2, g = -U&#x27;&#x27;&#x27;(0)/6, f = U&#x27;&#x27;&#x27;&#x27;(0)/24. Langkah 1: hitung turunan U pada minimum x = 0. Langkah 2: cocokkan koefisien turunan dengan c, g, dan f sesuai faktor faktorial serta konvensi tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk U(x) = 2,00 × 10⁻¹⁸ x² - 1,00 × 10⁻⁹ x³ + 1,00 × 10⁻¹ x⁴ J, dengan x dalam m, koefisiennya adalah c = 2,00 × 10⁻¹⁸ J m⁻², g = 1,00 × 10⁻⁹ J m⁻³, dan f = 1,00 × 10⁻¹ J m⁻⁴. Latihan: jika U&#x27;&#x27;&#x27;(0) = 6,00 × 10⁻⁹ J m⁻³, berapa g menurut konvensi bab ini? (Jawaban: g = -1,00 × 10⁻⁹ J m⁻³.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada ekspansi lokal potensial satu dimensi dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 2A menetapkan notasi dan konvensi tanda yang dipakai dalam 2B untuk menafsirkan setiap koefisien.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan c dengan U&#x27;&#x27;(0), bukan U&#x27;&#x27;(0)/2, menghilangkan faktor dua dari suku kuadrat.</p>
  </details>
  <details>
  <summary><h3>B. Makna fisis parameter harmonik c, kubik g, dan kuartik f</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan bagaimana koefisien kuadrat menentukan kekakuan lokal, sedangkan koefisien kubik dan kuartik mengukur asimetri dan koreksi bentuk sumur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan satuan koefisien dan menafsirkan pengaruh tanda g serta tanda f pada bentuk potensial di sekitar minimum.</p>
  <h4>Poin bahasan</h4><p>Dalam konvensi U = U0 + c x² - g x³ + f x⁴, kekakuan lokal adalah U&#x27;&#x27;(0) = 2c sehingga c harus positif untuk minimum yang stabil secara lokal. Koefisien g membedakan kedua sisi sumur, sedangkan f mengubah kelengkungan pada simpangan lebih besar dan tidak dengan sendirinya menjamin kestabilan global tanpa pemeriksaan seluruh potensial (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan lokal U&#x27;&#x27;(0) bersatuan J m⁻² atau N m⁻¹; c bersatuan J m⁻²; g bersatuan J m⁻³; f bersatuan J m⁻⁴; x bersatuan m.</p>
  <h4>Rumus &amp; prosedur</h4><p>U&#x27;&#x27;(0) = 2c dan F(x) = -dU/dx = -2cx + 3gx² - 4fx³. Langkah 1: gunakan tanda c  lebih besar dari  0 agar titik asal menjadi minimum lokal. Langkah 2: evaluasi suku 3gx² dan -4fx³ untuk melihat bagaimana gaya menyimpang dari gaya harmonik -2cx.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil c = 2,00 J m⁻², g = 1,00 J m⁻³, f = 0,500 J m⁻⁴, dan x = 0,100 m. Kekakuan lokal ialah 2c = 4,00 N m⁻¹, sedangkan gaya anharmonik ialah 3gx² - 4fx³ = 0,0300 - 0,00200 = 0,0280 N, sehingga F = -0,400 + 0,0280 = -0,372 N. Latihan: berapa U&#x27;&#x27;(0) bila c = 3,00 J m⁻²? (Jawaban: 6,00 N m⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menafsirkan koefisien lokal potensial dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 2B menggunakan ekspansi dan tanda dari 2A, lalu menyediakan parameter yang diperlukan untuk penurunan pergeseran pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f  lebih besar dari  0 saja cukup menjamin kestabilan seluruh potensial, padahal kestabilan global bergantung pada bentuk U di semua simpangan yang relevan.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan pergeseran posisi setimbang rata-rata  kurang dari x lebih besar dari  ≈ (3g/4c²) k_B T</h3></summary>
  <p><strong>Catatan:</strong> Turunkan pergeseran rata-rata klasik orde pertama dalam g menggunakan distribusi Boltzmann dan potensial kuadratik-kubik pada konvensi tanda bab ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung  kurang dari x lebih besar dari  pada pendekatan perturbatif serta menyatakan syarat kecilnya koreksi kubik.</p>
  <h4>Poin bahasan</h4><p>Untuk U(x) = U0 + c x² - g x³ dan c  lebih besar dari  0, distribusi harmonik dasar memiliki varians k_B T/(2c), sedangkan suku kubik memberi koreksi linear terhadap g. Ekspansi Boltzmann menghasilkan  kurang dari x lebih besar dari  ≈ 3g k_B T/(4c²); tanda positif berlaku karena koefisien suku kubik dalam U ditulis -g (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p> kurang dari x lebih besar dari  adalah simpangan rata-rata dalam m; k_B = 1,380649 × 10⁻²³ J K⁻¹ adalah konstanta Boltzmann; T adalah suhu dalam K; c dalam J m⁻²; g dalam J m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p> kurang dari x lebih besar dari  ≈ βg kurang dari x⁴ lebih besar dari ₀/3 = βg[3(k_B T/(2c))²]/3 = 3g k_B T/(4c²), dengan β = 1/(k_B T) dan  kurang dari x⁴ lebih besar dari ₀ = 3(k_B T/(2c))². Langkah 1: hitung varians harmonik σ² = k_B T/(2c). Langkah 2: masukkan  kurang dari x⁴ lebih besar dari ₀ = 3σ⁴ ke koreksi Boltzmann orde pertama dalam g.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c = 2,00 J m⁻², g = 1,00 J m⁻³, dan T = 300 K,  kurang dari x lebih besar dari  ≈ 3(1,00)(1,380649 × 10⁻²³)(300)/[4(2,00)²] = 7,77 × 10⁻²² m. Latihan: berapa hasilnya bila g digandakan dengan c dan T tetap? (Jawaban: 1,55 × 10⁻²¹ m.)</p>
  <h4>Batas Cakupan</h4><p>Rumus ini adalah pendekatan klasik orde pertama untuk sumur yang hampir harmonik dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 2C memakai parameter yang didefinisikan di 2B dan hasilnya menjadi dasar hubungan potensial ikatan pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan potensial U = c x² + g x³ tetapi tetap melaporkan tanda pergeseran positif, padahal tanda koefisien kubik telah berubah.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan parameter anharmonik terhadap energi ikatan (Morse/Lennard-Jones)</h3></summary>
  <p><strong>Catatan:</strong> Hubungkan koefisien ekspansi lokal dengan bentuk potensial Morse dan Lennard-Jones di sekitar jarak kesetimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh koefisien lokal dari parameter potensial Morse dan menjelaskan secara kualitatif asimetri potensial ikatan.</p>
  <h4>Poin bahasan</h4><p>Untuk potensial Morse U(r) = D[1 - exp(-a(r-r0))]², dengan x = r-r0, ekspansi lokal memberi c = Da², g = Da³, dan f = 7Da⁴/12 menurut konvensi U = U0 + c x² - g x³ + f x⁴. Potensial Lennard-Jones 12-6 juga memiliki sumur dengan dinding repulsif curam dan sisi tarik yang lebih landai, sehingga ekspansi lokalnya memuat suku ganjil dan genap di sekitar minimum (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah kedalaman sumur energi dalam J; a adalah parameter invers panjang dalam m⁻¹; r dan r0 adalah jarak antaratom dalam m; x = r-r0 dalam m; c, g, dan f memiliki satuan seperti pada 2A.</p>
  <h4>Rumus &amp; prosedur</h4><p>U_Morse(x) = D[1-exp(-ax)]² = Da²x² - Da³x³ + (7/12)Da⁴x⁴ + ... . Langkah 1: kembangkan exp(-ax) hingga orde empat, yaitu 1-ax+(ax)²/2-(ax)³/6+(ax)⁴/24. Langkah 2: kuadratkan 1-exp(-ax) dan kalikan dengan D untuk membaca c, g, dan f.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 1,00 eV = 1,602176634 × 10⁻¹⁹ J dan a = 2,00 Å⁻¹ = 2,00 × 10¹⁰ m⁻¹, diperoleh c = 6,41 × 10¹ J m⁻², g = 1,28 × 10¹² J m⁻³, dan f = 3,74 × 10²² J m⁻⁴. Latihan: jika a menjadi 3,00 Å⁻¹ dan D tetap, berapa c? (Jawaban: 1,44 × 10² J m⁻².)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pencocokan ekspansi lokal energi ikatan Morse dan Lennard-Jones, tanpa menghitung dinamika banyak atom atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 2D menerapkan koefisien dari 2A dan 2B, lalu memberi gambaran fisik yang dipakai untuk menjelaskan tren alpha pada 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor 7/12 pada koefisien kuartik hasil ekspansi Morse hingga orde empat.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa semakin asimetris sumur potensial, semakin besar nilai alpha</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan kaitan asimetri sumur ikatan dengan pertumbuhan jarak rata-rata saat suhu naik dan batas penggunaan penjelasan satu dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan tanda koefisien kubik dengan pergeseran rata-rata dan menghitung koefisien muai panjang dalam model sederhana.</p>
  <h4>Poin bahasan</h4><p>Pada sumur yang lebih landai ke arah jarak besar daripada ke arah jarak kecil, peningkatan suhu memberi bobot lebih besar pada simpangan positif sehingga jarak rata-rata meningkat. Dalam model klasik satu dimensi dengan c dan g tetap,  kurang dari x lebih besar dari  ≈ 3g k_B T/(4c²) memberi kemiringan d kurang dari x lebih besar dari /dT = 3g k_B/(4c²), tetapi alpha makroskopik juga bergantung pada geometri kisi dan kontribusi mode vibrasi (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_L adalah koefisien muai panjang dalam K⁻¹; L adalah panjang dalam m; T adalah suhu dalam K;  kurang dari x lebih besar dari  adalah pergeseran rata-rata dalam m; g dan c mengikuti definisi 2A.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha_L ≈ (1/L)(d kurang dari x lebih besar dari /dT) = 3g k_B/(4L c²) untuk model ikatan tunggal dengan panjang acuan L. Langkah 1: hitung d kurang dari x lebih besar dari /dT dari rumus pergeseran rata-rata pada 2C. Langkah 2: bagi laju perubahan panjang tersebut dengan L untuk memperoleh alpha_L.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 2,00 × 10⁻¹⁰ m, c = 2,00 J m⁻², dan g = 1,00 J m⁻³, alpha_L ≈ 3(1,00)(1,380649 × 10⁻²³)/[4(2,00 × 10⁻¹⁰)(2,00)²] = 1,29 × 10⁻¹⁴ K⁻¹. Latihan: berapa alpha_L bila g menjadi dua kali lipat dengan parameter lain tetap? (Jawaban: 2,59 × 10⁻¹⁴ K⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Hubungan ini hanya ilustrasi ikatan tunggal klasik dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 2E menggabungkan pergeseran yang diturunkan pada 2C dengan gambaran bentuk ikatan dari 2D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa alpha selalu positif dari asimetri saja, meskipun tanda g dan kontribusi kolektif kisi dapat mengubah tanda muai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Parameter Grüneisen dan Persamaan Mie-Grüneisen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi parameter Grüneisen, perataannya secara termal, dan kaitannya dengan ekspansi termal dalam pendekatan kuasiharmonik, tanpa mengembangkan persamaan Mie-Grüneisen penuh untuk tekanan.</p>
  <details>
  <summary><h3>A. Definisi parameter Grüneisen mode gamma_i = -d(ln omega_i)/d(ln V)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan gamma_i sebagai ukuran kepekaan frekuensi mode vibrasi ke-i terhadap perubahan volume pada suhu tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung gamma_i dari hubungan frekuensi-volume atau dari dua nilai frekuensi dan volume yang berdekatan.</p>
  <h4>Poin bahasan</h4><p>Turunan logaritmik membuat gamma_i tidak berdimensi dan bernilai positif bila frekuensi mode menurun saat volume bertambah. Untuk perubahan kecil, gamma_i dapat diperkirakan dengan negatif rasio perubahan relatif frekuensi terhadap perubahan relatif volume (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>omega_i adalah frekuensi sudut mode ke-i dalam rad s^-1, V adalah volume dalam m^3, dan gamma_i tidak berdimensi; turunan diambil pada mode dan keadaan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>gamma_i = -d(ln omega_i)/d(ln V). Langkah 1: hitung perubahan logaritmik volume, Delta ln V = ln(V2/V1). Langkah 2: hitung gamma_i = -ln(omega_i2/omega_i1)/Delta ln V.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika omega berbanding V^(-1/3), maka untuk V1 = 1,000 m^3 dan V2 = 1,010 m^3, omega2/omega1 = (1,010/1,000)^(-1/3) dan gamma_i = 0,333. Latihan: bila omega berbanding V^(-1/2), tentukan gamma_i. (Jawaban: 0,5)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas perubahan frekuensi akibat cacat kristal atau kopling elektron-fonon.</p>
  <h4>Keterkaitan</h4><p>Besaran mode ini menjadi masukan untuk rata-rata termal pada subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif akan menghasilkan gamma_i negatif untuk mode yang frekuensinya turun saat volume meningkat.</p>
  </details>
  <details>
  <summary><h3>B. Rata-rata termal parameter Grüneisen gamma sebagai ukuran anharmonisitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pembobotan kontribusi mode oleh kapasitas panasnya untuk memperoleh parameter Grüneisen termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung gamma termal dari gamma_i dan kapasitas panas mode pada suhu tertentu.</p>
  <h4>Poin bahasan</h4><p>Rata-rata termal menimbang setiap gamma_i dengan kapasitas panas mode terkait, sehingga mode yang belum tereksitasi secara termal memberi kontribusi kecil. Nilai gamma termal yang tidak nol menghubungkan respons vibrasi terhadap volume dengan respons termal, tetapi bukan ukuran lengkap seluruh bentuk anharmonisitas (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>gamma adalah parameter Grüneisen termal tanpa satuan; C_vi adalah kapasitas panas mode i dalam J K^-1 untuk sistem yang ditinjau, dan C_v = jumlah C_vi dalam J K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>gamma = (jumlah_i gamma_i C_vi)/C_v, dengan C_v = jumlah_i C_vi. Langkah 1: kalikan setiap gamma_i dengan C_vi. Langkah 2: jumlahkan hasil kali itu lalu bagi dengan jumlah seluruh C_vi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kelompok mode memiliki gamma_1 = 1,0 dan C_v1 = 2,0 J K^-1, serta gamma_2 = 2,0 dan C_v2 = 6,0 J K^-1. Maka C_v = 8,0 J K^-1 dan gamma = (1,0 x 2,0 + 2,0 x 6,0)/8,0 = 1,75. Latihan: jika bobot kapasitas panas masing-masing 3 dan 1 J K^-1 dengan gamma 1 dan 2, tentukan gamma. (Jawaban: 1,25)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menghitung kontribusi elektronik atau magnetik secara terpisah dalam kapasitas panas total.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan gamma_i dari 3A dan menyiapkan besaran gamma untuk penurunan pada 3C.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika gamma_i tanpa bobot C_vi umumnya tidak sama dengan rata-rata termal.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan hukum Grüneisen: alpha = (gamma C_v) / (3 B V)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan ekspansi termal linear isotropik dengan parameter Grüneisen, kapasitas panas, modulus bulk, dan volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan koefisien ekspansi linear dari koefisien volumetrik serta menghitung alpha linear dengan satuan K^-1.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan kuasiharmonik, tekanan termal memenuhi hubungan turunan tekanan terhadap suhu yang melibatkan gamma C_v/V. Dengan modulus bulk B dan isotropi, koefisien ekspansi volumetrik adalah gamma C_v/(B V), sedangkan koefisien linear adalah sepertiganya (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah koefisien ekspansi linear isotropik dalam K^-1; gamma tidak berdimensi, C_v dalam J K^-1, B dalam Pa, dan V dalam m^3 untuk sistem yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha = gamma C_v/(3 B V), dengan alpha_V = 3 alpha. Langkah 1: hitung gamma C_v. Langkah 2: bagi hasilnya dengan 3 B V; gunakan C_v dan V untuk jumlah zat yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gamma = 1,8, C_v = 24 J K^-1 mol^-1, B = 120 GPa = 120 x 10^9 Pa, dan V = 7,0 x 10^-6 m^3 mol^-1, alpha = (1,8 x 24)/(3 x 120 x 10^9 x 7,0 x 10^-6) = 1,714 x 10^-5 K^-1. Latihan: dengan parameter sama tetapi C_v = 12 J K^-1 mol^-1, tentukan alpha. (Jawaban: 8,571 x 10^-6 K^-1)</p>
  <h4>Batas Cakupan</h4><p>Penurunan ini mengasumsikan respons isotropik dan tidak membahas ekspansi anisotropik kristal.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai gamma termal dari 3B dan menjadi dasar perbandingan kurva pada 3D.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus untuk alpha linear sebagai koefisien volumetrik menimbulkan faktor tiga yang keliru.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa kurva alpha(T) sejajar dengan kurva kapasitas panas C_v(T)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kondisi ketika perubahan suhu pada alpha mengikuti perubahan C_v karena faktor lainnya hampir tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan syarat proporsionalitas alpha terhadap C_v dan menghitung rasio alpha pada dua suhu.</p>
  <h4>Poin bahasan</h4><p>Dari hukum Grüneisen, alpha(T)/C_v(T) = gamma(T)/(3 B(T) V(T)); kurva hanya sebanding bila gamma, B, dan V berubah sedikit pada rentang suhu yang diamati. Karena itu, kesebandingan dapat menyimpang ketika parameter tersebut berubah nyata atau ketika kontribusi nonfononik penting (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu dalam K; alpha(T) dinyatakan dalam K^-1 dan C_v(T) dalam J K^-1 untuk jumlah zat yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha(T) = [gamma(T)/(3 B(T) V(T))] C_v(T). Jika gamma, B, dan V konstan, alpha(T2)/alpha(T1) = C_v(T2)/C_v(T1). Langkah 1: tentukan rasio kapasitas panas. Langkah 2: kalikan alpha(T1) dengan rasio tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika alpha(T1) = 8,571 x 10^-6 K^-1 pada C_v(T1) = 12 J K^-1 mol^-1 dan C_v(T2) = 24 J K^-1 mol^-1, dengan gamma, B, dan V tetap, maka alpha(T2) = 8,571 x 10^-6 x 24/12 = 1,714 x 10^-5 K^-1. Latihan: jika C_v turun menjadi 6 J K^-1 mol^-1 dari 12 pada T1, tentukan alpha. (Jawaban: 4,286 x 10^-6 K^-1)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengklaim kesebandingan tepat pada seluruh rentang suhu atau untuk semua bahan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan persamaan dari 3C dan mengantar pada kisaran nilai gamma di 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva alpha dan C_v selalu sejajar tanpa memeriksa perubahan gamma, B, dan V.</p>
  </details>
  <details>
  <summary><h3>E. Nilai khas gamma ≈ 1,5-2,5 pada sebagian besar logam dan keramik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi kisaran orientatif gamma untuk banyak logam dan keramik serta menegaskan bahwa nilai bahan tertentu perlu diukur atau ditentukan dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan gamma dalam kisaran 1,5-2,5 sebagai kisaran lazim, bukan batas universal.</p>
  <h4>Poin bahasan</h4><p>Banyak logam dan keramik memiliki gamma termal berorde satu, dengan kisaran sekitar 1,5-2,5 sebagai panduan kasar, tetapi nilai aktual bergantung pada bahan, suhu, dan mode yang berkontribusi. Kisaran tersebut tidak boleh menggantikan penentuan gamma dari data ekspansi termal, kapasitas panas, modulus bulk, dan volume (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>gamma adalah parameter Grüneisen tanpa satuan; B dalam Pa, V dalam m^3, C_v dalam J K^-1, dan alpha linear dalam K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>gamma = 3 B V alpha/C_v untuk ekspansi linear isotropik. Langkah 1: samakan jumlah zat pada B V, alpha, dan C_v. Langkah 2: substitusikan nilai SI ke persamaan dan bandingkan hasilnya dengan kisaran orientatif 1,5-2,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk B = 100 GPa, V = 1,0 x 10^-5 m^3 mol^-1, alpha = 2,0 x 10^-5 K^-1, dan C_v = 24 J K^-1 mol^-1, gamma = (3 x 100 x 10^9 x 1,0 x 10^-5 x 2,0 x 10^-5)/24 = 2,50, tepat di batas atas kisaran orientatif. Latihan: jika alpha menjadi 1,6 x 10^-5 K^-1 dengan nilai lain tetap, tentukan gamma. (Jawaban: 2,00)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyusun daftar nilai gamma untuk setiap unsur atau senyawa tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian 3A sampai 3D dengan memberi konteks kisaran untuk parameter yang telah diturunkan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kisaran 1,5-2,5 berlaku universal dan tetap untuk semua suhu serta semua logam dan keramik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ekspansi Termal pada Suhu Rendah (T^3) dan Suhu Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada asal termal koefisien muai dalam model Debye dan kuasiharmonik serta perbandingan material, tanpa membahas respons terhadap tegangan atau kerusakan mekanis.</p>
  <details>
  <summary><h3>A. Perilaku alpha(T) sebanding T^3 di bawah suhu Debye Theta_D</h3></summary>
  <p><strong>Catatan:</strong> Pada suhu jauh di bawah Theta_D, populasi fonon berfrekuensi rendah membuat kapasitas panas kisi dan, dengan parameter elastik serta Gruneisen dianggap tetap, koefisien muai volumetrik mengikuti pangkat tiga suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung alpha pada suhu rendah dari hukum Debye dengan galat pembulatan kurang dari 1 persen.</p>
  <h4>Poin bahasan</h4><p>Dalam batas Debye T jauh lebih kecil daripada Theta_D, kapasitas panas molar kisi adalah Cv = (12 pi^4/5) R (T/Theta_D)^3, sehingga alpha = gamma Cv/(B Vm) juga sebanding T^3 jika gamma, modulus bulk B, dan volume molar Vm hampir tetap. Untuk tembaga dengan Theta_D = 343 K, gamma = 2, B = 140 GPa, dan Vm = 7,11 cm^3/mol, model tersebut memberi alpha(10 K) sekitar 9,7 × 10^-8 K^-1. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha ialah koefisien muai volumetrik dalam K^-1; T dan Theta_D ialah suhu dan suhu Debye dalam K; Cv ialah kapasitas panas molar pada volume tetap dalam J mol^-1 K^-1; R ialah tetapan gas molar dalam J mol^-1 K^-1; gamma ialah parameter Gruneisen tanpa satuan; B ialah modulus bulk dalam Pa; Vm ialah volume molar dalam m^3 mol^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cv = (12 pi^4/5) R (T/Theta_D)^3 dan alpha = gamma Cv/(B Vm). Langkah 1: hitung Cv dengan memasukkan T dan Theta_D dalam rasio tak berdimensi. Langkah 2: kalikan Cv dengan gamma lalu bagi dengan B Vm untuk memperoleh alpha dalam K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tembaga pada T = 10 K, Theta_D = 343 K, gamma = 2, B = 140 × 10^9 Pa, dan Vm = 7,11 × 10^-6 m^3/mol, Cv = (12 pi^4/5)(8,314)(10/343)^3 = 0,0482 J mol^-1 K^-1; alpha = 2(0,0482)/[(140 × 10^9)(7,11 × 10^-6)] = 9,68 × 10^-8 K^-1. Latihan: jika T dinaikkan menjadi 20 K dan parameter tetap, berapa alpha menurut hukum pangkat tiga? (Jawaban: 7,74 × 10^-7 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat tiga ini hanya berlaku pada batas suhu rendah T jauh di bawah Theta_D dan tidak mencakup kontribusi elektronik atau perubahan parameter material terhadap suhu.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar kisi bagi 4B, yang menambahkan kontribusi elektron pada suhu sangat rendah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap alpha selalu sebanding T^3 mengabaikan bahwa pada logam kontribusi elektronik sebanding T dapat menjadi dominan ketika suhu cukup rendah.</p>
  </details>
  <details>
  <summary><h3>B. Kontribusi elektron bebas alpha_e sebanding T pada logam suhu sangat rendah</h3></summary>
  <p><strong>Catatan:</strong> Pada logam, kapasitas panas elektronik linear terhadap T menambahkan suku muai yang linear terhadap T apabila parameter elektronik dan elastik dianggap tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontribusi elektronik alpha_e dari koefisien kapasitas panas elektronik dan membedakannya dari suku fonon T^3.</p>
  <h4>Poin bahasan</h4><p>Jika kapasitas panas elektronik molar ditulis Ce = gamma_e T, kontribusi muainya dalam pendekatan kuasiharmonik ialah alpha_e = eta_e Ce/(B Vm) = eta_e gamma_e T/(B Vm), dengan eta_e parameter Gruneisen elektronik. Karena suku fonon turun sebagai T^3 sedangkan suku elektronik turun sebagai T, suku elektronik dapat menguasai muai logam pada suhu yang cukup rendah, walaupun besar relatifnya bergantung pada material. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_e ialah kontribusi elektronik pada koefisien muai volumetrik dalam K^-1; Ce ialah kapasitas panas elektronik molar dalam J mol^-1 K^-1; gamma_e ialah koefisien kapasitas panas elektronik dalam J mol^-1 K^-2; eta_e ialah parameter Gruneisen elektronik tanpa satuan; B dalam Pa; Vm dalam m^3 mol^-1; T dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ce = gamma_e T dan alpha_e = eta_e Ce/(B Vm). Langkah 1: hitung Ce dengan mengalikan gamma_e dan T. Langkah 2: kalikan Ce dengan eta_e dan bagi hasilnya dengan B Vm.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai estimasi model untuk tembaga pada 1,00 K, gunakan gamma_e = 0,695 mJ mol^-1 K^-2, eta_e = 2, B = 140 × 10^9 Pa, dan Vm = 7,11 × 10^-6 m^3/mol; Ce = 0,695 × 10^-3 J mol^-1 K^-1 dan alpha_e = 2(0,695 × 10^-3)/[(140 × 10^9)(7,11 × 10^-6)] = 1,40 × 10^-9 K^-1. Latihan: berapa alpha_e pada 2,00 K jika parameter tetap? (Jawaban: 2,80 × 10^-9 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Rumus ini mengisolasi kontribusi elektronik dalam logam dan tidak menganggapnya sebagai koefisien muai total karena kontribusi fonon tetap ada.</p>
  <h4>Keterkaitan</h4><p>Subbab 4A menjelaskan suku fonon T^3 yang dibandingkan dengan suku elektronik ini.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan gamma_e, yang berdimensi J mol^-1 K^-2, dengan parameter Gruneisen elektronik eta_e yang tidak berdimensi menghasilkan persamaan dan satuan yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Mendatarnya nilai alpha mendekati hukum Dulong-Petit di suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Dalam model kisi klasik, kapasitas panas mendekati 3R per mol atom sehingga alpha dapat mendekati nilai konstan jika parameter Gruneisen, modulus bulk, dan volume molar tidak banyak berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh nilai batas klasik alpha dari hukum Dulong-Petit serta menyebutkan asumsi yang diperlukan untuk mendatarnya nilai tersebut.</p>
  <h4>Poin bahasan</h4><p>Pada suhu tinggi relatif terhadap Theta_D, kapasitas panas kisi mendekati Cv = 3R per mol atom, sehingga alpha mendekati 3 gamma R/(B Vm) dalam pendekatan kuasiharmonik. Batas ini tidak menjamin alpha nyata selalu konstan karena B, Vm, gamma, dan kontribusi eksitasi lain dapat berubah terhadap suhu. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha ialah koefisien muai volumetrik dalam K^-1; Cv ialah kapasitas panas molar dalam J mol^-1 K^-1; R = 8,314 J mol^-1 K^-1; gamma ialah parameter Gruneisen tanpa satuan; B ialah modulus bulk dalam Pa; Vm ialah volume molar dalam m^3/mol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cv mendekati 3R dan alpha mendekati gamma Cv/(B Vm) = 3 gamma R/(B Vm). Langkah 1: masukkan Cv = 3R. Langkah 2: hitung 3 gamma R/(B Vm) dengan satuan SI untuk memperoleh alpha dalam K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk estimasi batas klasik tembaga, gunakan gamma = 2, B = 140 × 10^9 Pa, Vm = 7,11 × 10^-6 m^3/mol, dan Cv = 3R = 24,94 J mol^-1 K^-1; alpha = 2(24,94)/[(140 × 10^9)(7,11 × 10^-6)] = 5,01 × 10^-5 K^-1. Latihan: jika gamma yang dipakai 1,5 dan parameter lain tetap, berapa batas modelnya? (Jawaban: 3,76 × 10^-5 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Nilai konstan tersebut adalah batas model klasik dengan parameter dianggap tetap, bukan klaim bahwa semua padatan mencapai plateau eksperimen yang sama.</p>
  <h4>Keterkaitan</h4><p>Setelah batas kisi suhu tinggi pada 4C, subbab 4D membandingkan respons termal dua jenis material.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Cv = 3R per mol molekul untuk kristal dengan lebih dari satu atom per satuan rumus tanpa mengonversi ke jumlah mol atom akan memberi kapasitas panas yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan perilaku kuarsa lebur vs logam murni</h3></summary>
  <p><strong>Catatan:</strong> Kuarsa lebur dan logam murni memperlihatkan skala muai yang berbeda karena struktur jaringan kovalen amorf dan respons kisi logam terhadap suhu tidak identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan koefisien muai linear kedua bahan melalui rasio tak berdimensi pada suhu acuan yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Sebagai perbandingan pada suhu sekitar 20 hingga 25 °C, kuarsa lebur memiliki koefisien muai linear tipikal sekitar 0,5 × 10^-6 K^-1, sedangkan tembaga murni sekitar 16,5 × 10^-6 K^-1. Rasio kedua nilai tipikal itu sekitar 33, tetapi nilai aktual bergantung pada komposisi, riwayat termal, dan suhu pengukuran. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_L ialah koefisien muai linear dalam K^-1; kuarsa lebur ialah silika amorf; tembaga murni ialah logam kristalin; rasio alpha_L,Cu/alpha_L,kuarsa tidak berdimensi; suhu acuan dinyatakan dalam °C atau K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio muai linear adalah r = alpha_L,Cu/alpha_L,kuarsa. Langkah 1: masukkan kedua nilai dalam satuan K^-1 yang sama. Langkah 2: bagi nilai tembaga dengan nilai kuarsa untuk memperoleh rasio tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan alpha_L kuarsa lebur = 0,5 × 10^-6 K^-1 dan alpha_L tembaga = 16,5 × 10^-6 K^-1, r = (16,5 × 10^-6)/(0,5 × 10^-6) = 33,0. Jadi, pada rentang acuan tersebut muai linear tembaga tipikal sekitar 33 kali nilai kuarsa lebur. Latihan: berapa r jika nilai kuarsa lebur yang dipakai 0,6 × 10^-6 K^-1 dan nilai tembaga tetap? (Jawaban: 27,5.)</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini hanya memakai nilai tipikal koefisien muai linear dan tidak menguraikan pengaruh komposisi kaca, orientasi kristal logam, atau rentang suhu luas.</p>
  <h4>Keterkaitan</h4><p>Subbab 4C membahas batas klasik kisi, sedangkan 4E menilai kapan pendekatan kuasiharmonik untuk menjelaskan data dapat gagal.</p>
  <h4>Kesalahan umum</h4><p>Mencampur koefisien muai linear kuarsa lebur dengan koefisien volumetrik tembaga tanpa konversi faktor tiga membuat rasio tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>E. Batas validitas pendekatan kuasiharmonik (QHA)</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan kuasiharmonik memperhitungkan perubahan frekuensi fonon terhadap volume, tetapi tidak menangkap seluruh interaksi anharmonik eksplisit pada volume tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi asumsi inti QHA dan menjelaskan satu keadaan fisik yang dapat merusak keandalannya.</p>
  <h4>Poin bahasan</h4><p>Dalam QHA, energi bebas vibrasi dihitung dari fonon harmonik pada beragam volume, lalu minimisasi terhadap volume memberi pemuaian termal; efek anharmonik masuk terutama melalui ketergantungan frekuensi pada volume. QHA dapat tidak memadai ketika interaksi fonon eksplisit kuat, misalnya dekat transisi struktural atau pada suhu tinggi dengan pemuaian besar, karena pelebaran dan pergeseran frekuensi pada volume tetap tidak terwakili dengan baik. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>QHA ialah pendekatan kuasiharmonik; F(V,T) ialah energi bebas Helmholtz dalam J; V ialah volume dalam m^3; T ialah suhu dalam K; omega_i ialah frekuensi mode fonon ke-i dalam s^-1; alpha ialah koefisien muai volumetrik dalam K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tekanan luar P, volume setimbang memenuhi P = - (dF/dV)_T, dengan F(V,T) = U(V) + F_vib(V,T); alpha = (1/V)(dV/dT)_P. Langkah 1: hitung F pada beberapa volume dengan frekuensi fonon yang sesuai untuk tiap volume. Langkah 2: minimalkan F + PV terhadap V pada tiap T, lalu hitung perubahan volume terhadap T untuk memperoleh alpha.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi numerik, jika volume setimbang berubah dari 1,0000 × 10^-5 m^3 menjadi 1,0003 × 10^-5 m^3 saat suhu naik dari 300 K ke 310 K, estimasi beda hingga alpha = [(1/V)(delta V/delta T)] dengan V = 1,0000 × 10^-5 m^3 adalah 3,0 × 10^-5 K^-1. Latihan: jika delta V = 1,0 × 10^-9 m^3 pada rentang 10 K dengan volume awal sama, berapa alpha? (Jawaban: 1,0 × 10^-5 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi penilaian pada validitas QHA untuk muai termal dan tidak membahas retak termal atau mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 4D menunjukkan perbedaan skala muai antarbahan, sedangkan 4E menjelaskan keterbatasan model yang dapat dipakai untuk menafsirkannya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap QHA memasukkan seluruh anharmonisitas karena frekuensi fonon bergantung pada volume keliru, sebab pendekatan ini tetap memakai fonon harmonik pada setiap volume.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Ekspansi Termal Negatif (NTE) dan Material Eksotis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas asal mikroskopik, contoh, parameter fonon, rancangan komposit, dan batas kestabilan fasa pada material berekspansi termal negatif tanpa membahas desain struktur penahan beban.</p>
  <details>
  <summary><h3>A. Mekanisme Mode Vibrasi Transversal (Tension Effect) Penarik Ikatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana simpangan transversal atom dapat mengurangi jarak proyeksi sepanjang ikatan meskipun panjang ikatan sesaat hampir tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang proyeksi relatif dari amplitudo simpangan transversal dan membedakannya dari pemanjangan anharmonik ikatan.</p>
  <h4>Poin bahasan</h4><p>Untuk segmen ikatan dengan panjang tetap l dan simpangan transversal kecil u, jarak proyeksi sepanjang sumbu ikatan mendekati l dikurangi u kuadrat dibagi 2l, sehingga kenaikan amplitudo termal dapat menghasilkan kontraksi. Efek ini dapat menghasilkan ekspansi termal negatif bila kontribusinya mengatasi pemanjangan rata-rata akibat anharmonisitas ikatan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>l adalah panjang ikatan dalam meter (m), u adalah simpangan transversal dalam meter (m), dan epsilon adalah perubahan panjang relatif tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon ≈ -u_rms^2/(2l^2). Langkah 1: hitung rasio u_rms/l; Langkah 2: kuadratkan rasio itu dan kalikan dengan -1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model segmen dengan l = 0,200 nm dan u_rms = 0,010 nm, epsilon ≈ -(0,010/0,200)^2/2 = -0,00125, atau -0,125%. Latihan: jika u_rms = 0,020 nm dengan l tetap, berapakah epsilon? (Jawaban: -0,005, atau -0,5%.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada geometri vibrasi dan perubahan jarak proyeksi, bukan perhitungan retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Mekanisme pada 5A menjadi dasar mikroskopik untuk contoh material pada 5B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyamakan simpangan transversal dengan perubahan panjang ikatan, padahal efek penarik ikatan berasal dari berkurangnya proyeksi jarak.</p>
  </details>
  <details>
  <summary><h3>B. Contoh Klasik: Air di Bawah 4 °C, ZrW2O8, dan Silikon Suhu Rendah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan anomali volume air dekat titik beku dengan ekspansi negatif kristal ZrW2O8 dan silikon pada suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan volume air dari data densitas dan menjelaskan perbedaan asal NTE pada cairan dan padatan kristalin.</p>
  <h4>Poin bahasan</h4><p>Densitas air cair mencapai maksimum sekitar 3,98 °C pada tekanan atmosfer, sehingga pemanasan dari 0 °C menuju 4 °C mengurangi volumenya. ZrW2O8 kubik menunjukkan NTE pada rentang suhu luas, sedangkan silikon menunjukkan kontribusi NTE pada suhu rendah yang terkait dengan mode fonon transversal (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>rho adalah densitas dalam kilogram per meter kubik (kg/m3), m adalah massa dalam kilogram (kg), V adalah volume dalam meter kubik (m3), dan NTE berarti koefisien ekspansi termal bernilai negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>V = m/rho. Langkah 1: hitung volume pada tiap suhu dengan membagi massa oleh densitas; Langkah 2: hitung perubahan volume sebagai V_akhir - V_awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 1,000 kg air, gunakan rho = 999,84 kg/m3 pada 0 °C dan rho = 999,97 kg/m3 pada 4 °C: V_awal ≈ 0,00100016 m3 dan V_akhir ≈ 0,00100003 m3, sehingga perubahan volume ≈ -1,30 × 10^-7 m3 atau -0,130 mL. Latihan: untuk massa 2,000 kg dengan densitas yang sama, berapakah perubahan volume? (Jawaban: sekitar -0,260 mL.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya membandingkan perilaku termal dan contoh material, bukan diagram fasa lengkap air atau silikon.</p>
  <h4>Keterkaitan</h4><p>Subbab 5B menerapkan gambaran mekanistik 5A dan menyiapkan pembahasan parameter fonon pada 5C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menganggap air menyusut terus saat didinginkan, padahal di bawah sekitar 3,98 °C volumenya meningkat ketika suhu diturunkan.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Grüneisen Negatif pada Mode Fonon Akustik Transversal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan perubahan frekuensi fonon terhadap volume dengan tanda kontribusi mode tersebut pada ekspansi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan tanda parameter Grüneisen suatu mode dari respons frekuensinya terhadap volume dan menghitung kontribusi ekspansi dalam model isotropik.</p>
  <h4>Poin bahasan</h4><p>Parameter Grüneisen mode didefinisikan sebagai gamma_i = -d ln(omega_i)/d ln(V), sehingga mode dengan frekuensi yang meningkat ketika volume bertambah memiliki gamma_i negatif. Kontribusi mode transversal akustik berparameter negatif dapat menurunkan koefisien ekspansi total, tetapi hasil bersih ditentukan oleh penjumlahan kontribusi seluruh mode (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>omega_i adalah frekuensi sudut mode fonon dalam radian per detik (rad/s), V adalah volume dalam meter kubik (m3), gamma_i adalah parameter Grüneisen tanpa satuan, C_V adalah kapasitas panas volumetrik dalam joule per meter kubik kelvin (J/(m3 K)), dan B adalah modulus bulk dalam pascal (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha_V = gamma_bar C_V/B. Langkah 1: kalikan gamma_bar dengan C_V; Langkah 2: bagi hasilnya dengan B untuk memperoleh alpha_V dalam K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam model isotropik, ambil gamma_bar = -0,50, C_V = 1,00 × 10^6 J/(m3 K), dan B = 1,00 × 10^11 Pa; maka alpha_V = -5,00 × 10^-6 K^-1. Latihan: jika gamma_bar = -0,20 dan nilai C_V serta B tetap, berapakah alpha_V? (Jawaban: -2,00 × 10^-6 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan membahas definisi mode dan hubungan termodinamika rata-rata, bukan perhitungan spektrum fonon dari prinsip pertama.</p>
  <h4>Keterkaitan</h4><p>Subbab 5C menjelaskan kuantitas mikroskopik yang mendasari 5B dan memasok parameter untuk rancangan komposit pada 5D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari adalah menyimpulkan gamma_bar negatif hanya dari satu mode negatif tanpa memperhitungkan kapasitas panas dan kontribusi mode lain.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan Komposit NTE + PTE untuk Membuat Bahan Nol-Ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan cara menyeimbangkan komponen berekspansi negatif dan positif dengan pendekatan pencampuran linier berbasis fraksi volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan fraksi volume NTE yang menghasilkan koefisien ekspansi efektif nol pada pendekatan komposit sederhana.</p>
  <h4>Poin bahasan</h4><p>Untuk komposit isotropik dengan ikatan antarmuka baik dan perubahan suhu kecil, koefisien ekspansi efektif dapat diperkirakan sebagai rata-rata berbobot fraksi volume. Perkiraan ini merupakan model awal; kecocokan termal aktual juga bergantung pada elastisitas, geometri, dan batas kestabilan tiap fasa (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_eff, alpha_NTE, dan alpha_PTE adalah koefisien ekspansi linear dalam K^-1; f_NTE dan f_PTE adalah fraksi volume tanpa satuan dengan jumlah satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha_eff = f_NTE alpha_NTE + (1 - f_NTE) alpha_PTE. Langkah 1: tetapkan alpha_eff = 0 dan isolasi f_NTE; Langkah 2: substitusikan nilai koefisien kedua komponen.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil alpha_NTE = -9,0 × 10^-6 K^-1 dan alpha_PTE = 3,0 × 10^-6 K^-1; fraksi nol-ekspansi adalah f_NTE = alpha_PTE/(alpha_PTE - alpha_NTE) = 3/12 = 0,25, sehingga f_PTE = 0,75. Latihan: jika alpha_NTE = -6,0 × 10^-6 K^-1 dan alpha_PTE = 2,0 × 10^-6 K^-1, berapakah f_NTE? (Jawaban: 0,25.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pencampuran koefisien secara linier, bukan optimasi bentuk, tegangan sisa, atau analisis retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 5D menggunakan parameter material dari 5C dan harus dinilai bersama kestabilan fasa pada 5E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mencampur koefisien berdasarkan fraksi massa padahal rumus yang digunakan mengasumsikan fraksi volume.</p>
  </details>
  <details>
  <summary><h3>E. Kestabilan Fasa Kristal Material NTE pada Rentang Suhu Lebar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa koefisien NTE berguna hanya selama struktur kristal dan komposisi material tetap stabil pada rentang suhu pemakaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan perubahan panjang dalam rentang suhu yang dinyatakan dan mengidentifikasi mengapa batas fasa membatasi penggunaan pendekatan tersebut.</p>
  <h4>Poin bahasan</h4><p>ZrW2O8 kubik dikenal menunjukkan NTE pada rentang suhu luas, tetapi batas kestabilan fasa dan kemungkinan dekomposisi perlu diperiksa untuk kondisi sampel serta atmosfer tertentu. Perkiraan perubahan panjang dengan koefisien tetap hanya berlaku pada rentang saat fasa, komposisi, dan respons termal material tidak berubah secara bermakna (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_L adalah koefisien ekspansi linear dalam K^-1, L adalah panjang dalam meter (m), delta_T adalah perubahan suhu dalam kelvin (K), dan delta_L adalah perubahan panjang dalam meter (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>delta_L/L = alpha_L delta_T. Langkah 1: hitung selisih suhu dalam kelvin; Langkah 2: kalikan dengan alpha_L untuk memperoleh perubahan panjang relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai estimasi model untuk material yang tetap pada satu fasa, gunakan alpha_L = -9,0 × 10^-6 K^-1, L = 0,100 m, dan kenaikan suhu 300 K; delta_L/L = -0,00270 dan delta_L = -0,000270 m, yaitu -0,270 mm. Latihan: untuk L = 0,200 m dan kenaikan suhu 100 K dengan alpha_L yang sama, berapakah delta_L? (Jawaban: -0,000180 m, atau -0,180 mm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan membahas batas kestabilan struktur kristal dan penggunaan koefisien termal, bukan retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 5E menguji kelayakan komposit yang dirancang pada 5D dan menutup rangkaian dari mekanisme awal 5A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah mengekstrapolasi satu nilai koefisien ekspansi melewati transisi fasa atau perubahan komposisi tanpa memeriksa ulang struktur kristal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ekspansi Termal Anisotropik pada Kristal Non-Kubik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koefisien ekspansi termal anisotropik kristal nonkubik, perubahan panjang menurut arah kristalografi, serta implikasi ketidakseragaman regangan tanpa membahas mekanika retak.</p>
  <details>
  <summary><h3>A. Tensor ekspansi termal orde kedua alpha_ij</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan definisi tensor ekspansi termal dan cara menghubungkannya dengan regangan pada sumbu kristal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan regangan normal dari komponen tensor alpha_ij dan perubahan suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada keadaan tegangan luar nol, koefisien ekspansi termal didefinisikan sebagai alpha_ij = ∂epsilon_ij/∂T dan memiliki satuan SI K^-1. Dalam sumbu utama kristal dengan simetri yang sesuai, tensor dapat berbentuk diagonal sehingga regangan termal normal pada setiap sumbu dihitung dari komponen diagonalnya (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_ij adalah komponen tensor ekspansi termal, epsilon_ij adalah komponen regangan tak berdimensi, T adalah suhu dalam K, dan i,j menandai arah koordinat kristalografi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta epsilon_ij = alpha_ij Delta T. Langkah 1: pilih komponen i,j dan nilai alpha_ij dalam K^-1; langkah 2: kalikan dengan Delta T dalam K untuk memperoleh Delta epsilon_ij.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk alpha_aa = 5,0 × 10^-6 K^-1 dan kenaikan suhu 100 K, Delta epsilon_aa = 5,0 × 10^-6 × 100 = 5,0 × 10^-4. Latihan: hitung Delta epsilon_aa untuk kenaikan 40 K pada alpha_aa yang sama (Jawaban: 2,0 × 10^-4).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pengukuran tensor dengan difraksi atau pemodelan mikroskopis fonon.</p>
  <h4>Keterkaitan</h4><p>Subbab 6A menjadi dasar pembandingan komponen alpha_a dan alpha_c pada subbab 6B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan alpha_ij, yang bersatuan K^-1, dengan regangan epsilon_ij yang tak berdimensi.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan nilai alpha_a dan alpha_c pada grafit, safir, dan ZnO</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan ekspansi sepanjang sumbu basal a dan sumbu c untuk tiga kristal berstruktur nonkubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perbedaan koefisien arah a dan c serta mengaitkannya dengan perubahan panjang relatif.</p>
  <h4>Poin bahasan</h4><p>Sebagai nilai representatif dekat suhu ruang, grafit memiliki alpha_a sekitar -1,0 × 10^-6 K^-1 dan alpha_c sekitar 27 × 10^-6 K^-1, sedangkan safir memiliki nilai positif sekitar 5,0 × 10^-6 K^-1 pada a dan 5,3 × 10^-6 K^-1 pada c. ZnO juga anisotropik, dengan nilai representatif sekitar 4,75 × 10^-6 K^-1 pada a dan 2,9 × 10^-6 K^-1 pada c; nilai aktual bergantung pada suhu dan kemurnian sampel (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_a dan alpha_c adalah koefisien ekspansi linear sejajar arah kristalografi a dan c, masing-masing bersatuan SI K^-1; Delta L adalah perubahan panjang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta L_a/L_a = alpha_a Delta T dan Delta L_c/L_c = alpha_c Delta T. Langkah 1: ambil koefisien untuk arah yang ditinjau; langkah 2: kalikan koefisien itu dengan Delta T untuk memperoleh perubahan panjang relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ZnO dengan alpha_a = 4,75 × 10^-6 K^-1, kenaikan suhu 100 K memberi Delta L_a/L_a = 4,75 × 10^-4, atau 0,0475%. Latihan: dengan alpha_c = 2,9 × 10^-6 K^-1 dan kenaikan 100 K, hitung perubahan panjang relatif arah c (Jawaban: 2,9 × 10^-4, atau 0,029%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas variasi koefisien terhadap suhu secara terperinci atau perubahan fasa material.</p>
  <h4>Keterkaitan</h4><p>Subbab 6B menerapkan definisi tensor pada 6A dan mengantar penjelasan perilaku grafit pada 6C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata adalah menyebut nilai alpha_c grafit yang positif sebagai bukti bahwa grafit memuai pada semua arah, padahal alpha_a dapat bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa grafit menyusut dalam bidang (alpha_a negatif) sambil memuai tegak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan tanda berlawanan koefisien ekspansi grafit sejajar bidang basal dan tegak lurus bidang tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan tanda dan besar perubahan panjang grafit pada arah a dan c untuk perubahan suhu tertentu.</p>
  <h4>Poin bahasan</h4><p>Pada rentang suhu dekat suhu ruang, grafit dapat memiliki alpha_a negatif dan alpha_c positif, sehingga pemanasan menghasilkan penyusutan sejajar bidang basal tetapi pemuaian sejajar sumbu c. Perilaku ini berkaitan dengan respons kisi berlapis dan mode getaran anisotropik, bukan dengan satu koefisien ekspansi skalar untuk seluruh kristal (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_a adalah koefisien ekspansi linear dalam bidang basal, alpha_c adalah koefisien sejajar sumbu c, Delta L adalah perubahan panjang dalam m, dan Delta T adalah perubahan suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta L_a = L_a alpha_a Delta T dan Delta L_c = L_c alpha_c Delta T. Langkah 1: substitusikan panjang awal, koefisien arah, dan perubahan suhu; langkah 2: tafsirkan tanda hasil, negatif sebagai penyusutan dan positif sebagai pemuaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk panjang awal 1,00 mm pada kedua arah, alpha_a = -1,0 × 10^-6 K^-1, alpha_c = 27 × 10^-6 K^-1, dan Delta T = 100 K, diperoleh Delta L_a = -0,10 mikrometer dan Delta L_c = 2,70 mikrometer. Latihan: berapa Delta L_a untuk panjang awal 2,00 mm dan kenaikan 50 K? (Jawaban: -0,10 mikrometer).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan model fonon kuantitatif atau perubahan struktur grafit pada suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Subbab 6C menggunakan perbedaan koefisien yang diperkenalkan pada 6B dan menjadi konteks ketidakcocokan regangan pada 6D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis spesifik adalah menghilangkan tanda negatif alpha_a saat menghitung perubahan panjang sejajar bidang basal.</p>
  </details>
  <details>
  <summary><h3>D. Tegangan mikro internal akibat anisotropi saat pemanasan berulang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti ketidakcocokan regangan termal antararah atau ant butir sebagai sumber tegangan internal lokal selama siklus suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung beda regangan bebas dua arah dari koefisien ekspansi dan perubahan suhu.</p>
  <h4>Poin bahasan</h4><p>Jika dua arah kristal atau dua butir saling terikat, perbedaan regangan bebas Delta epsilon_mismatch = (alpha_1 - alpha_2) Delta T dapat menimbulkan tegangan mikro karena deformasi aktual tidak dapat mengikuti kedua regangan bebas sekaligus. Pemanasan berulang dapat membalik atau mengulang ketidakcocokan tersebut, tetapi besar tegangan tidak dapat ditentukan dari koefisien ekspansi saja tanpa data elastisitas dan kondisi batas (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_1 dan alpha_2 adalah koefisien ekspansi linear dalam K^-1, Delta T adalah perubahan suhu dalam K, dan Delta epsilon_mismatch adalah beda regangan bebas tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta epsilon_mismatch = (alpha_1 - alpha_2) Delta T. Langkah 1: hitung selisih koefisien dalam K^-1; langkah 2: kalikan selisih itu dengan Delta T dalam K untuk memperoleh beda regangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk arah c dan a grafit dengan alpha_c = 27 × 10^-6 K^-1, alpha_a = -1,0 × 10^-6 K^-1, serta Delta T = 100 K, beda regangan bebasnya adalah [27 - (-1,0)] × 10^-6 × 100 = 2,8 × 10^-3. Latihan: hitung beda regangan untuk Delta T = 50 K dengan koefisien yang sama (Jawaban: 1,4 × 10^-3).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menghitung distribusi tegangan, kerusakan, atau retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 6D menerapkan anisotropi pada ketidakcocokan regangan dan menyiapkan analisis arah khusus pada 6E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis adalah menganggap beda regangan bebas dapat langsung dinyatakan sebagai tegangan tanpa modulus elastisitas dan kondisi pengekangan.</p>
  </details>
  <details>
  <summary><h3>E. Arah kristalografi nol-ekspansi pada material khusus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan arah ketika kontribusi ekspansi sepanjang sumbu utama yang berbeda saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung arah nol-ekspansi dari dua koefisien utama yang bertanda berlawanan.</p>
  <h4>Poin bahasan</h4><p>Untuk kristal dengan dua koefisien utama alpha_a dan alpha_c, koefisien arah pada sudut theta terhadap sumbu c adalah alpha(theta) = alpha_a sin^2(theta) + alpha_c cos^2(theta). Arah nol-ekspansi hanya mungkin pada model ini jika kedua koefisien memiliki tanda berlawanan, dan sudut hasil berlaku untuk nilai koefisien pada suhu yang ditinjau (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha(theta) adalah koefisien ekspansi linear arah yang membentuk sudut theta terhadap sumbu c, alpha_a dan alpha_c bersatuan SI K^-1, dan theta dinyatakan dalam radian atau derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha(theta) = alpha_a sin^2(theta) + alpha_c cos^2(theta); untuk alpha(theta)=0, tan^2(theta) = -alpha_c/alpha_a. Langkah 1: substitusikan alpha_a dan alpha_c yang bertanda berlawanan; langkah 2: hitung theta dari arctan akar positif rasio tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan nilai representatif grafit alpha_a = -1,0 × 10^-6 K^-1 dan alpha_c = 27 × 10^-6 K^-1, tan^2(theta) = 27 sehingga theta = arctan(sqrt(27)) sekitar 79,1 derajat dari sumbu c. Latihan: jika alpha_a = -2,0 × 10^-6 K^-1 dan alpha_c = 18 × 10^-6 K^-1, hitung sudutnya (Jawaban: sekitar 71,6 derajat dari sumbu c).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas orientasi komposit multikristal atau optimasi desain perangkat nol-ekspansi.</p>
  <h4>Keterkaitan</h4><p>Subbab 6E menutup Bab 6 dengan menggunakan tensor pada 6A serta perbedaan arah yang dibahas pada 6B dan 6C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah mengukur theta dari bidang basal padahal rumus yang digunakan mendefinisikannya dari sumbu c.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Hubungan Ekspansi Termal, Modulus Bulk, dan Titik Leleh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan empiris dan fisik antara koefisien ekspansi termal, kekakuan kisi, amplitudo getaran atom, dan titik leleh, tanpa menyamakan korelasi perkiraan dengan hukum universal.</p>
  <details>
  <summary><h3>A. Korelasi empiris alpha T_m ≈ konstan (aturan Carnelley/Lindemann)</h3></summary>
  <p><strong>Catatan:</strong> Korelasi alpha T_m digunakan sebagai aturan perkiraan untuk menilai skala titik leleh dari ekspansi termal, terutama pada perbandingan terbatas ant logam padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung alpha T_m dan memakai nilai kalibrasi untuk memperkirakan T_m, sekaligus menyebutkan bahwa konstanta empirisnya bergantung pada kelompok bahan.</p>
  <h4>Poin bahasan</h4><p>Untuk sejumlah logam, hasil kali koefisien ekspansi linear alpha dan suhu leleh absolut T_m dapat berada pada skala sekitar 10 pangkat minus 2, tetapi nilainya tidak universal. Perbandingan hanya bermakna jika alpha dinyatakan dalam K pangkat minus 1, T_m dalam K, dan bahan pembanding berada dalam kelas yang sesuai (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha adalah koefisien ekspansi linear dalam K pangkat minus 1; T_m adalah suhu leleh absolut dalam K; alpha T_m adalah besaran tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha T_m ≈ C; T_m ≈ C/alpha. Langkah 1: gunakan C hasil kalibrasi untuk kelas bahan yang relevan; Langkah 2: bagi C dengan alpha dalam K pangkat minus 1 untuk memperoleh T_m dalam K.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk estimasi nikel, ambil alpha = 13,4 × 10 pangkat minus 6 K pangkat minus 1 dan C = 0,0224, sehingga T_m ≈ 0,0224/(13,4 × 10 pangkat minus 6) = 1672 K; nilai eksperimen sekitar 1728 K, jadi estimasi ini lebih rendah sekitar 3,2%. Latihan: jika alpha = 20,0 × 10 pangkat minus 6 K pangkat minus 1 dengan C sama, hitung T_m. (Jawaban: 1120 K)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada korelasi skalar perkiraan dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 7B, yang membahas kriteria getaran Lindemann secara mikroskopis.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai suhu Celsius pada alpha T_m, padahal T_m harus dinyatakan dalam kelvin.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria peleburan Lindemann saat amplitudo getaran ~10% jarak kisi</h3></summary>
  <p><strong>Catatan:</strong> Kriteria Lindemann menghubungkan peleburan dengan membesarnya amplitudo getaran atom relatif terhadap jarak antaratom, bukan dengan ambang universal yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung amplitudo ambang sekitar sepersepuluh jarak kisi dan menjelaskan bahwa kriteria ini merupakan pendekatan.</p>
  <h4>Poin bahasan</h4><p>Dalam bentuk heuristik, peleburan diperkirakan terjadi ketika amplitudo getaran kuadrat-rata-rata akar u_rms mencapai kira-kira 0,1 kali jarak antaratom a. Nilai ambang dapat berubah menurut struktur kristal dan definisi amplitudo yang dipakai, sehingga kriteria ini bukan persamaan keadaan universal (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>u_rms adalah amplitudo perpindahan atom kuadrat-rata-rata akar dalam m; a adalah jarak antaratom karakteristik dalam m; rasio u_rms/a tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>u_rms/a ≈ 0,1, sehingga u_rms ≈ 0,1a. Langkah 1: tentukan jarak antaratom a dalam m; Langkah 2: kalikan a dengan 0,1 untuk memperoleh amplitudo ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak antaratom karakteristik a = 0,250 nm = 2,50 × 10 pangkat minus 10 m, amplitudo ambangnya adalah u_rms ≈ 0,1a = 0,0250 nm = 2,50 × 10 pangkat minus 11 m. Latihan: hitung ambang untuk a = 0,300 nm. (Jawaban: 0,0300 nm)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada kriteria getaran Lindemann dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 7A memberi korelasi empiris, sedangkan 7C mengaitkan skala ekspansi dengan modulus bulk.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyebut 10% sebagai batas pasti untuk semua kristal, bukan sebagai aturan perkiraan.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kekakuan ikatan (modulus Bulk B) terhadap nilai alpha</h3></summary>
  <p><strong>Catatan:</strong> Modulus bulk yang besar menekan ekspansi termal pada kondisi kapasitas panas, volume molar, dan parameter Gruneisen yang sebanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memakai hubungan Gruneisen untuk menghitung koefisien ekspansi volumetrik dan mengubahnya menjadi koefisien linear bagi bahan isotropik.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan termodinamika kisi, koefisien ekspansi volumetrik memenuhi alpha_V = gamma C_V,m/(B V_m), dengan gamma parameter Gruneisen dan C_V,m kapasitas panas molar pada volume tetap. Untuk bahan isotropik, alpha linear kira-kira alpha_V/3, sehingga kenaikan B menurunkan alpha jika besaran lain tetap (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_V adalah koefisien ekspansi volumetrik dalam K pangkat minus 1; alpha adalah koefisien linear dalam K pangkat minus 1; gamma tak berdimensi; C_V,m dalam J mol pangkat minus 1 K pangkat minus 1; B dalam Pa; V_m dalam m pangkat 3 mol pangkat minus 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha_V = gamma C_V,m/(B V_m); alpha ≈ alpha_V/3 untuk bahan isotropik. Langkah 1: hitung B V_m dalam J mol pangkat minus 1; Langkah 2: hitung alpha_V dari rasio gamma C_V,m terhadap B V_m, lalu bagi tiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan gamma = 1,5, C_V,m = 24,94 J mol pangkat minus 1 K pangkat minus 1, B = 100 GPa = 1,00 × 10 pangkat 11 Pa, dan V_m = 1,00 × 10 pangkat minus 5 m pangkat 3 mol pangkat minus 1, diperoleh B V_m = 1,00 × 10 pangkat 6 J mol pangkat minus 1, alpha_V = 3,741 × 10 pangkat minus 5 K pangkat minus 1, dan alpha ≈ 1,247 × 10 pangkat minus 5 K pangkat minus 1. Latihan: jika B menjadi 200 GPa dan besaran lain tetap, hitung alpha. (Jawaban: 6,235 × 10 pangkat minus 6 K pangkat minus 1)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada hubungan termodinamika kisi isotropik dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 7B menjelaskan getaran atom, sedangkan 7D menerapkan gagasan kekakuan pada intan dan tungsten.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai alpha linear langsung pada rumus volumetrik tanpa faktor tiga untuk bahan isotropik.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa intan dan tungsten memiliki alpha kecil dan T_m sangat tinggi</h3></summary>
  <p><strong>Catatan:</strong> Intan dan tungsten memperlihatkan bagaimana ikatan kuat dan kekakuan kisi berkaitan dengan ekspansi kecil serta kestabilan termal tinggi, dengan perbedaan penting pada perilaku fase intan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan kekakuan ikatan dengan alpha kecil dan membedakan titik leleh tungsten dari perilaku fase intan pada tekanan ambien.</p>
  <h4>Poin bahasan</h4><p>Ikatan kovalen kuat pada intan menghasilkan modulus bulk sangat besar dan ekspansi linear kecil, sedangkan ikatan logam kuat pada tungsten mendukung titik leleh sekitar 3695 K serta ekspansi linear suhu kamar sekitar 4,5 × 10 pangkat minus 6 K pangkat minus 1. Pada tekanan ambien intan bukan fase karbon yang stabil dan tidak tepat diperlakukan sebagai bahan dengan titik leleh kesetimbangan biasa, sehingga pembandingan titik lelehnya memerlukan keterangan tekanan dan fase (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>B adalah modulus bulk dalam Pa; alpha adalah koefisien ekspansi linear dalam K pangkat minus 1; T_m adalah suhu leleh dalam K; fase stabil adalah keadaan termodinamika dengan energi bebas terendah pada kondisi yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Produk pembanding untuk tungsten adalah alpha T_m. Langkah 1: masukkan alpha = 4,5 × 10 pangkat minus 6 K pangkat minus 1 dan T_m = 3695 K; Langkah 2: kalikan untuk memperoleh besaran tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tungsten, alpha T_m = (4,5 × 10 pangkat minus 6)(3695) = 0,0166275, atau sekitar 1,66 × 10 pangkat minus 2. Latihan: gunakan alpha = 5,0 × 10 pangkat minus 6 K pangkat minus 1 dan T_m = 1800 K untuk bahan pembanding. (Jawaban: 0,00900)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada hubungan ikatan, ekspansi, dan kestabilan fase, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 7C memberi dasar pengaruh kekakuan, sedangkan 7E menggunakan alpha untuk estimasi orde magnitudo titik leleh.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyebut intan memiliki titik leleh kesetimbangan pada tekanan ambien tanpa memperhitungkan kestabilan grafit.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi cepat orde magnitudo titik leleh dari data alpha</h3></summary>
  <p><strong>Catatan:</strong> Estimasi cepat menggunakan nilai kalibrasi alpha T_m untuk menghasilkan skala titik leleh, bukan pengganti pengukuran atau model bahan yang teruji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi T_m dari alpha dan menilai apakah hasilnya berada pada orde magnitudo yang masuk akal untuk kelas bahan acuan.</p>
  <h4>Poin bahasan</h4><p>Jika data terbatas pada alpha, estimasi dapat dibuat dengan T_m ≈ C/alpha, dengan C dipilih dari kumpulan bahan sejenis dan bukan dianggap konstan universal. Hasilnya sebaiknya dilaporkan sebagai perkiraan orde magnitudo serta diperiksa terhadap struktur, anisotropi, dan rentang suhu pengukuran alpha (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>T_m adalah estimasi suhu leleh dalam K; alpha adalah koefisien ekspansi linear dalam K pangkat minus 1; C adalah konstanta empiris tak berdimensi untuk kalibrasi kelas bahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_m ≈ C/alpha. Langkah 1: pilih C yang sesuai dengan bahan acuan; Langkah 2: bagi C dengan alpha dalam K pangkat minus 1 dan laporkan hasil dalam K.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk estimasi nikel dengan alpha = 13,4 × 10 pangkat minus 6 K pangkat minus 1 dan C = 0,0224, diperoleh T_m ≈ 1672 K, yaitu sekitar 1,7 × 10 pangkat 3 K; titik leleh aktual nikel sekitar 1728 K. Latihan: gunakan C = 0,0224 dan alpha = 8,0 × 10 pangkat minus 6 K pangkat minus 1. (Jawaban: 2800 K)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada estimasi cepat berbasis kalibrasi empiris dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 7D menyediakan pembanding tungsten, sementara 7A menjelaskan dasar korelasi yang dipakai di sini.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menerapkan satu nilai C pada semua bahan, termasuk bahan anisotropik atau nonlogam, tanpa validasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kontribusi Magnetik dan Efek Invar (Fe-Ni)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas asal magnetik, perubahan terhadap suhu, nilai ekspansi rendah, dan pemanfaatan Invar Fe-36% Ni, tanpa mengulas paduan rendah ekspansi lain secara rinci.</p>
  <details>
  <summary><h3>A. Penemuan Guillaume (1897) pada paduan Invar Fe-64% Ni-36%</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penemuan Charles-Édouard Guillaume pada 1897 atas paduan besi-nikel yang menunjukkan perubahan panjang sangat kecil terhadap suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan komposisi nominal Invar dalam persen massa dan menghitung massa tiap unsur untuk sampel 100 g.</p>
  <h4>Poin bahasan</h4><p>Guillaume mengidentifikasi perilaku ekspansi rendah pada paduan besi-nikel sekitar 36% Ni berdasarkan massa, yang kemudian dikenal sebagai Invar. Komposisi nominal Fe-64% Ni-36% berarti 64 g Fe dan 36 g Ni dalam setiap 100 g paduan, bukan persentase atom (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Invar adalah paduan besi-nikel dengan ekspansi termal rendah; Fe dan Ni adalah unsur besi dan nikel; % massa menyatakan gram unsur per 100 g paduan.</p>
  <h4>Rumus &amp; prosedur</h4><p>m unsur = (% massa / 100) × m total. Langkah 1: masukkan persentase massa Fe atau Ni dan massa total. Langkah 2: kalikan untuk memperoleh massa unsur dalam gram.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 250 g Invar nominal, mFe = 0,64 × 250 g = 160 g dan mNi = 0,36 × 250 g = 90 g; jumlahnya 250 g. Latihan: berapa massa Ni dalam 500 g paduan yang sama? (Jawaban: 180 g).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada sejarah penemuan dan komposisi nominal, bukan metalurgi proses pembuatan atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar komposisi material bagi subbab B tentang mekanisme kompensasi magnetovolume.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 36% Ni sebagai persen atom tanpa konversi dari komposisi berdasarkan massa adalah kesalahan komposisi yang nyata.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi ekspansi kisi positif oleh kontraksi magnetovolume</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana kontribusi magnetovolume negatif dapat mengimbangi ekspansi kisi positif pada Invar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjumlahkan koefisien ekspansi kisi dan magnetovolume untuk memperoleh koefisien ekspansi total dalam K^-1.</p>
  <h4>Poin bahasan</h4><p>Ekspansi terukur Invar dapat dipahami sebagai hasil gabungan kontribusi kisi yang cenderung memuai dan kontribusi magnetovolume yang dapat berkontraksi saat keadaan magnetiknya berubah terhadap suhu. Penjumlahan kontribusi tersebut merupakan model konseptual; nilai tiap kontribusi bergantung pada komposisi dan suhu (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>αtotal adalah koefisien ekspansi linear total, αkisi adalah kontribusi kisi, dan αmag adalah kontribusi magnetovolume; semuanya bersatuan K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>αtotal = αkisi + αmag. Langkah 1: nyatakan kedua kontribusi dalam satuan K^-1 yang sama. Langkah 2: jumlahkan secara aljabar, dengan kontribusi kontraksi bernilai negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai ilustrasi aritmetika, jika αkisi = 11,5 × 10^-6 K^-1 dan αmag = -10,3 × 10^-6 K^-1, maka αtotal = 1,2 × 10^-6 K^-1. Nilai kontribusi individual ini hanya contoh model, bukan data ukur khusus. Latihan: hitung αtotal bila αkisi = 9,0 × 10^-6 K^-1 dan αmag = -8,4 × 10^-6 K^-1. (Jawaban: 0,6 × 10^-6 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penjumlahan kontribusi ekspansi, bukan pengembangan model mikroskopik kuantitatif atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab B menjelaskan kompensasi yang mendasari perilaku pada subbab C tentang transisi feromagnetik ke paramagnetik.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan besar kontribusi magnetovolume sebagai nilai positif, padahal kontribusi kontraksi harus diberi tanda negatif, menghasilkan koefisien total yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Peran transisi feromagnetik ke paramagnetik di dekat suhu Curie</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menautkan perubahan keteraturan magnetik di sekitar suhu Curie dengan perubahan kontribusi magnetovolume terhadap ekspansi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi rata-rata dari dua pengukuran panjang dan menjelaskan bahwa nilai itu bergantung pada rentang suhu pengukuran.</p>
  <h4>Poin bahasan</h4><p>Di bawah suhu Curie, keteraturan feromagnetik berkontribusi pada keadaan volume material; ketika suhu mendekati dan melampaui suhu Curie, perubahan magnetisasi mengubah kontribusi magnetovolume. Karena perubahan sifat magnetik kuat di kawasan transisi, koefisien ekspansi dapat berubah terhadap suhu dan tidak tepat dianggap konstan di seluruh rentang (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Tc adalah suhu Curie dalam kelvin; L adalah panjang dalam meter; ΔL adalah perubahan panjang dalam meter; ΔT adalah perubahan suhu dalam kelvin; αrata-rata bersatuan K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>αrata-rata = ΔL / (L0 × ΔT). Langkah 1: hitung ΔL = Lakhir - Lawal dan ΔT = Takhir - Tawal. Langkah 2: bagi ΔL dengan hasil kali Lawal dan ΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sampel dengan Lawal = 0,500000 m pada 500 K dan Lakhir = 0,500050 m pada 510 K, ΔL = 0,000050 m dan αrata-rata = 0,000050 / (0,500000 × 10) = 1,0 × 10^-5 K^-1. Ini contoh data ilustratif pada rentang suhu yang melintasi kawasan Curie, bukan nilai baku Invar. Latihan: jika ΔL = 0,000020 m, Lawal = 0,400000 m, dan ΔT = 10 K, berapa αrata-rata? (Jawaban: 5,0 × 10^-6 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kaitan suhu Curie dan ekspansi secara kualitatif serta melalui koefisien rata-rata, bukan pengukuran magnetisasi terperinci atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab C menerangkan ketergantungan suhu yang membantu menafsirkan nilai koefisien pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien ekspansi Invar tetap sama saat melintasi suhu Curie mengabaikan perubahan kontribusi magnetovolume.</p>
  </details>
  <details>
  <summary><h3>D. Nilai alpha ultra-rendah (~1,2 × 10^-6 /K) pada suhu ruang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan nilai koefisien ekspansi linear Invar yang sangat rendah di sekitar suhu ruang untuk menghitung perubahan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang batang Invar dari panjang awal, koefisien ekspansi, dan perubahan suhu yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Di sekitar suhu ruang, Invar Fe-36% Ni dikenal memiliki koefisien ekspansi linear yang sangat rendah, dengan nilai acuan sekitar 1,2 × 10^-6 K^-1 pada kondisi tertentu. Nilai tersebut merupakan pendekatan untuk rentang suhu terbatas; komposisi, perlakuan bahan, dan suhu dapat mengubah hasil pengukuran (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah koefisien ekspansi linear dalam K^-1; L0 adalah panjang awal dalam meter; ΔT adalah perubahan suhu dalam kelvin; ΔL adalah perubahan panjang dalam meter.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = α × L0 × ΔT. Langkah 1: hitung ΔT = Takhir - Tawal dalam kelvin atau selisih derajat Celsius. Langkah 2: kalikan α, L0, dan ΔT untuk memperoleh ΔL.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang Invar sepanjang 2,00 m mengalami kenaikan suhu 50 K; dengan α = 1,2 × 10^-6 K^-1, ΔL = 1,2 × 10^-6 × 2,00 × 50 = 1,2 × 10^-4 m = 0,12 mm. Latihan: berapa ΔL untuk batang 1,50 m dengan kenaikan 40 K dan α sama? (Jawaban: 0,072 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi hitungan pada ekspansi linear dengan koefisien pendekatan konstan, bukan variasi α terukur sepanjang rentang suhu atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab D menerapkan mekanisme pada subbab B dan menjadi landasan kuantitatif bagi aplikasi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai numerik α dalam K^-1 tanpa mengalikan panjang awal dan perubahan suhu menghasilkan perubahan panjang dengan satuan yang salah.</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi Invar pada jam presisi, interferometer, dan tangki LNG</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan ekspansi rendah Invar dengan kestabilan dimensi komponen instrumen dan penggunaan membran penyimpanan LNG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan perubahan panjang Invar pada perubahan suhu tertentu dan mengaitkan hasilnya dengan kebutuhan kestabilan dimensi aplikasi.</p>
  <h4>Poin bahasan</h4><p>Ekspansi rendah Invar berguna untuk komponen jam presisi dan interferometer karena perubahan panjang akibat suhu dapat dikurangi, sehingga kestabilan dimensi lebih mudah dipertahankan. Paduan Invar juga digunakan pada membran tertentu dalam sistem penahanan LNG, tetapi desain tangki tetap harus memperhitungkan kondisi operasi kriogenik dan sifat material terhadap suhu (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>L0 adalah panjang awal dalam meter; α adalah koefisien ekspansi linear dalam K^-1; ΔT adalah perubahan suhu dalam kelvin; ΔL adalah perubahan panjang dalam meter; LNG adalah gas alam cair.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = α × L0 × ΔT. Langkah 1: tentukan panjang awal dan perubahan suhu operasi. Langkah 2: kalikan keduanya dengan α untuk memperkirakan perubahan panjang, dengan asumsi α konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai perkiraan sederhana, membran Invar sepanjang 1,00 m mengalami perubahan suhu dari -162 °C ke 20 °C, sehingga ΔT = 182 K; memakai α = 1,2 × 10^-6 K^-1 yang diasumsikan konstan, ΔL = 1,2 × 10^-6 × 1,00 × 182 = 2,184 × 10^-4 m = 0,2184 mm. Asumsi α konstan menjadikan hasil ini estimasi, bukan perhitungan desain tangki LNG. Latihan: berapa perubahan panjang untuk komponen 0,50 m pada kenaikan 100 K dengan α sama? (Jawaban: 0,060 mm).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas alasan pemilihan material dan estimasi ekspansi sederhana pada aplikasi, bukan desain struktur tangki, standar keselamatan LNG, atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab E menutup Bab 8 dengan penerapan nilai ekspansi pada subbab D dan mekanisme magnetik pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan estimasi dengan α suhu ruang yang konstan sebagai prediksi desain akurat untuk seluruh rentang kriogenik dapat memberi hasil yang menyesatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Anharmonisitas dan Pergeseran Frekuensi Fonon</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perubahan frekuensi dan lebar garis fonon serta penggunaan Raman untuk mengukur suhu, dengan membedakan kontribusi perubahan volume dari anharmonisitas pada volume tetap.</p>
  <details>
  <summary><h3>A. Menurunnya frekuensi mode fonon saat suhu naik akibat pemuaian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan frekuensi fonon yang timbul ketika pemuaian termal mengubah volume kristal dan parameter Grüneisen menghubungkan kedua perubahan itu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi akhir suatu mode dari koefisien muai volume, parameter Grüneisen, dan perubahan suhu dengan pendekatan perubahan kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk parameter Grüneisen mode yang positif, pemuaian volume umumnya menurunkan frekuensi mode tersebut karena frekuensi berkurang saat volume bertambah. Dalam pendekatan perubahan kecil, perubahan frekuensi relatif akibat pemuaian saja adalah delta omega dibagi omega sama dengan minus gamma dikali alpha_V dikali delta T. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>omega adalah frekuensi sudut fonon dalam radian per detik; gamma adalah parameter Grüneisen mode tanpa satuan; alpha_V adalah koefisien muai volume dalam K pangkat minus satu; T adalah suhu dalam kelvin; delta menyatakan perubahan antara keadaan awal dan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>gamma = minus turunan ln omega terhadap ln V; alpha_V = turunan ln V terhadap T; sehingga delta ln omega = minus gamma alpha_V delta T. Langkah 1: hitung x = gamma alpha_V delta T. Langkah 2: gunakan omega_2 = omega_1 exp(minus x), atau omega_2 kira-kira omega_1(1 minus x) jika x kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mode 10,00 THz memiliki gamma = 1,50 dan alpha_V = 3,00 x 10 pangkat minus 5 K pangkat minus satu; suhu naik 100 K. Nilai x = 1,50 x 3,00 x 10 pangkat minus 5 x 100 = 0,00450, sehingga omega_2 = 10,00 exp(minus 0,00450) = 9,955 THz, turun 0,045 THz. Latihan: hitung frekuensi akhir jika suhu naik 50 K dengan parameter sama (Jawaban: 9,978 THz).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pergeseran frekuensi akibat pemuaian kristal dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 9B yang membahas pelebaran garis, sedangkan pemisahan sumber pergeseran dibahas lebih lanjut pada 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien muai panjang isotropik sebagai alpha_V tanpa mengalikannya tiga akan membuat perkiraan pergeseran frekuensi terlalu kecil dengan faktor sekitar tiga.</p>
  </details>
  <details>
  <summary><h3>B. Pelebaran garis spektrum Raman/IR akibat peluruhan fonon</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara waktu hidup fonon yang terbatas akibat peluruhan dan lebar garis spektrum Raman atau inframerah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah waktu hidup fonon menjadi lebar garis Lorentzian dalam hertz dan sentimeter pangkat minus satu.</p>
  <h4>Poin bahasan</h4><p>Peluruhan fonon mengurangi waktu hidup keadaan tereksitasi, sehingga garis spektrum melebar; untuk garis Lorentzian yang dibatasi waktu hidup, lebar penuh pada setengah maksimum dalam frekuensi biasa adalah 1 dibagi 2 pi tau. Peluruhan tiga fonon juga dapat bergantung pada populasi Bose dari fonon hasil peluruhan, sehingga pelebaran dapat meningkat saat suhu naik. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>tau adalah waktu hidup populasi fonon dalam sekon; delta nu adalah lebar penuh pada setengah maksimum dalam hertz; c adalah laju cahaya dalam meter per sekon; bilangan gelombang Raman dinyatakan dalam sentimeter pangkat minus satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta nu = 1 dibagi 2 pi tau; delta tilde nu = delta nu dibagi c_cm, dengan c_cm = 2,99792458 x 10 pangkat 10 cm per sekon. Langkah 1: masukkan tau dalam sekon untuk memperoleh delta nu dalam hertz. Langkah 2: bagi delta nu dengan c_cm untuk memperoleh lebar dalam sentimeter pangkat minus satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tau = 2,00 ps = 2,00 x 10 pangkat minus 12 s, maka delta nu = 1 dibagi (2 pi x 2,00 x 10 pangkat minus 12) = 7,958 x 10 pangkat 10 Hz = 79,58 GHz. Lebar bilangan gelombangnya adalah 7,958 x 10 pangkat 10 dibagi 2,99792458 x 10 pangkat 10 = 2,654 cm pangkat minus satu. Latihan: tentukan lebar dalam GHz untuk tau = 4,00 ps (Jawaban: 39,79 GHz).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan garis Lorentzian yang pelebarannya dibatasi waktu hidup dan tidak menguraikan pelebaran instrumen atau distribusi tegangan lokal.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 9A tentang pergeseran frekuensi dan mendukung penafsiran efek suhu pada pengukuran Raman di 9E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lebar penuh Lorentzian dalam hertz dengan 1 dibagi tau mengabaikan faktor 2 pi yang diperlukan untuk frekuensi biasa.</p>
  </details>
  <details>
  <summary><h3>C. Memisahkan efek ekspansi volume (quasiharmonic) dari anharmonisitas intrinsik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemisahan perubahan frekuensi akibat volume termal dari perubahan akibat interaksi anharmonik pada volume tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sisa pergeseran intrinsik setelah mengurangkan kontribusi quasiharmonic dari pergeseran total yang terukur.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan quasiharmonic, frekuensi mode bergantung pada volume, sedangkan energi fonon tetap diperlakukan harmonik pada setiap volume tertentu. Kontribusi intrinsik mencakup pergeseran pada volume tetap akibat interaksi anharmonik, seperti pergeseran energi sendiri fonon, dan dapat diperkirakan sebagai sisa setelah kontribusi perubahan volume dikurangkan dari pergeseran total. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>delta ln omega_total adalah perubahan logaritmik frekuensi terukur tanpa satuan; delta ln omega_QH adalah kontribusi quasiharmonic tanpa satuan; delta ln omega_intr adalah kontribusi intrinsik tanpa satuan; gamma adalah parameter Grüneisen tanpa satuan; alpha_V adalah koefisien muai volume dalam K pangkat minus satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>delta ln omega_total = delta ln omega_QH + delta ln omega_intr; delta ln omega_QH = minus gamma alpha_V delta T; maka delta ln omega_intr = delta ln omega_total + gamma alpha_V delta T. Langkah 1: hitung kontribusi quasiharmonic dari gamma, alpha_V, dan delta T. Langkah 2: tambahkan kontribusi itu pada perubahan logaritmik total untuk memperoleh sisa intrinsik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gamma = 1,50, alpha_V = 3,00 x 10 pangkat minus 5 K pangkat minus satu, dan delta T = 100 K, kontribusi quasiharmonic adalah minus 0,00450. Jika pengukuran memberi delta ln omega_total = minus 0,00600, maka delta ln omega_intr = minus 0,00600 + 0,00450 = minus 0,00150, atau sekitar minus 0,150 persen. Latihan: jika delta ln omega_total = minus 0,00300 pada kondisi sama, tentukan sisa intrinsiknya (Jawaban: +0,00150, atau sekitar +0,150 persen).</p>
  <h4>Batas Cakupan</h4><p>Pemisahan ini mengasumsikan gamma dan alpha_V diketahui serta kontribusi total dapat dinyatakan sebagai jumlah perubahan logaritmik, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil 9A untuk menghitung kontribusi volume dan menjadi landasan penafsiran gradien suhu pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh pergeseran frekuensi terukur sebagai efek quasiharmonic akan mengabaikan pergeseran intrinsik pada volume tetap.</p>
  </details>
  <details>
  <summary><h3>D. Kaitan parameter Grüneisen dengan gradien d(ln omega)/dT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada cara menafsirkan gradien suhu frekuensi sebagai gabungan kontribusi pemuaian dan kontribusi intrinsik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan parameter Grüneisen efektif dari gradien frekuensi terukur jika kontribusi intrinsik dapat diabaikan.</p>
  <h4>Poin bahasan</h4><p>Untuk kontribusi quasiharmonic, turunan ln omega terhadap T adalah minus gamma alpha_V jika gamma dan alpha_V dianggap hampir konstan pada rentang suhu yang ditinjau. Jika ada anharmonisitas intrinsik, gradien terukur juga memuat turunan pergeseran intrinsik terhadap suhu, sehingga tidak dapat langsung dipakai untuk menentukan gamma tanpa pemisahan kontribusi. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>omega adalah frekuensi sudut fonon dalam radian per sekon; T adalah suhu dalam kelvin; d(ln omega)/dT adalah gradien suhu dalam K pangkat minus satu; gamma adalah parameter Grüneisen tanpa satuan; alpha_V adalah koefisien muai volume dalam K pangkat minus satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>d(ln omega)/dT = minus gamma alpha_V + d(ln omega_intr)/dT. Jika kontribusi intrinsik dapat diabaikan, gamma = minus [d(ln omega)/dT] dibagi alpha_V. Langkah 1: tentukan gradien ln omega terhadap T dari data frekuensi. Langkah 2: bagi negatif gradien tersebut dengan alpha_V untuk memperoleh gamma efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rentang suhu tertentu, gradien terukur adalah minus 5,00 x 10 pangkat minus 5 K pangkat minus satu dan alpha_V = 3,00 x 10 pangkat minus 5 K pangkat minus satu; jika kontribusi intrinsik diabaikan, gamma efektif = 5,00 dibagi 3,00 = 1,67. Latihan: hitung gamma jika gradiennya minus 6,00 x 10 pangkat minus 5 K pangkat minus satu dengan alpha_V sama (Jawaban: 2,00).</p>
  <h4>Batas Cakupan</h4><p>Inferensi gamma dari gradien hanya berlaku sebagai nilai efektif bila koefisien muai cukup konstan dan kontribusi intrinsik kecil atau telah dipisahkan.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan pemisahan pada 9C dan menyediakan dasar kuantitatif untuk kalibrasi suhu Raman pada 9E.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai mutlak gradien tanpa memeriksa tandanya dapat menghasilkan kesimpulan keliru bahwa mode dengan frekuensi menurun memiliki gamma negatif.</p>
  </details>
  <details>
  <summary><h3>E. Pemanfaatan spektroskopi Raman untuk memetakan suhu lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggunaan rasio intensitas anti-Stokes terhadap Stokes yang telah dikoreksi untuk memperoleh suhu lokal dari populasi fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung suhu lokal dari rasio intensitas Raman terkoreksi untuk satu mode dengan bilangan gelombang diketahui.</p>
  <h4>Poin bahasan</h4><p>Intensitas anti-Stokes bergantung pada populasi fonon, yang mengikuti distribusi Bose dan menurun saat suhu turun; rasio anti-Stokes terhadap Stokes karena itu dapat digunakan sebagai termometer lokal. Pemetaan suhu memerlukan koreksi respons instrumen, faktor frekuensi optik, dan kalibrasi terhadap konfigurasi pengukuran, terutama bila sinyal anti-Stokes lemah. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah rasio anti-Stokes terhadap Stokes setelah koreksi faktor respons instrumen dan faktor frekuensi optik; tilde nu_m adalah bilangan gelombang mode dalam cm pangkat minus satu; h adalah konstanta Planck dalam joule sekon; c adalah laju cahaya dalam meter per sekon; k_B adalah konstanta Boltzmann dalam joule per kelvin; T adalah suhu lokal dalam kelvin.</p>
  <h4>Rumus &amp; prosedur</h4><p>R = exp[minus (hc tilde nu_m)/(k_B T)]; maka T = (hc/k_B) tilde nu_m dibagi ln(1/R), dengan hc/k_B = 1,4387769 cm K. Langkah 1: koreksi rasio intensitas terukur untuk respons instrumen dan faktor frekuensi optik. Langkah 2: masukkan rasio terkoreksi dan bilangan gelombang mode ke persamaan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mode 500 cm pangkat minus satu, rasio terkoreksi R = 0,2372 memberi T = (1,4387769 x 500) dibagi ln(1/0,2372) = sekitar 500 K. Latihan: hitung suhu untuk mode 500 cm pangkat minus satu dan rasio terkoreksi R = 0,1000 (Jawaban: 312,4 K).</p>
  <h4>Batas Cakupan</h4><p>Contoh mengasumsikan kesetimbangan termal lokal, satu mode teridentifikasi, dan rasio telah dikoreksi; pemetaan ini tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai konsep pelebaran garis dari 9B dan interpretasi gradien suhu dari 9D untuk melengkapi pemetaan termal berbasis Raman.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio anti-Stokes terhadap Stokes mentah tanpa mengoreksi respons spektral dan faktor frekuensi optik dapat membiaskan suhu hasil hitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Hamburan Umklapp dan Kaitan dengan Konduktivitas Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada bagaimana anharmonisitas memengaruhi hamburan fonon, konduktivitas termal kisi, dan hubungan termodinamiknya dengan ekspansi termal, tanpa mengulas retak termal dalam mekanika padat Teknik Mesin.</p>
  <details>
  <summary><h3>A. Bagaimana anharmonisitas memungkinkan interaksi tiga dan empat fonon</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bagaimana suku kubik dan kuartik pada energi potensial kisi menghasilkan interaksi yang melibatkan tiga dan empat fonon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi suku potensial yang memicu interaksi tiga atau empat fonon dan menghitung kontribusi energinya untuk simpangan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Ekspansi energi potensial di sekitar posisi setimbang memuat suku kuadratik harmonik serta suku kubik dan kuartik yang memungkinkan proses hamburan tiga dan empat fonon. Besarnya koefisien potensial saja tidak menentukan laju hamburan, karena konservasi energi, momentum kristal, dan kerapatan keadaan fonon juga berperan (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>U adalah energi potensial dalam joule (J), x adalah simpangan dalam meter (m), K adalah konstanta gaya dalam newton per meter (N/m), A adalah koefisien kubik dalam N/m², dan B adalah koefisien kuartik dalam N/m³; anharmonisitas berarti penyimpangan energi potensial dari bentuk kuadratik.</p>
  <h4>Rumus &amp; prosedur</h4><p>U(x) = Kx²/2 + Ax³/3 + Bx⁴/4. Langkah 1: hitung U3 = Ax³/3 dan U4 = Bx⁴/4. Langkah 2: jumlahkan U2 = Kx²/2, U3, dan U4 untuk memperoleh U total.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk K = 10 N/m, A = 1,0 × 10¹² N/m², B = 1,0 × 10²³ N/m³, dan x = 1,0 × 10⁻¹¹ m, diperoleh U2 = 5,0 × 10⁻²² J, U3 = 3,33 × 10⁻²² J, U4 = 2,50 × 10⁻²³ J, sehingga U total = 8,58 × 10⁻²² J. Latihan: jika x menjadi 2,0 × 10⁻¹¹ m dengan parameter lain tetap, berapa U3? (Jawaban: 2,67 × 10⁻²¹ J.)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini hanya membahas suku potensial dan kanal interaksi fonon, bukan retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menyiapkan dasar mikroskopik bagi hubungan hamburan yang dibahas pada 10B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap adanya suku kubik atau kuartik saja sudah menjamin laju hamburan besar, padahal aturan seleksi dan ruang fase juga menentukan.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan langsung antara besarnya gamma^2 dan hamburan Umklapp</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan hubungan bersyarat antara parameter Grüneisen, kekuatan anharmonisitas, dan peluang hamburan Umklapp.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan relatif perkiraan laju hamburan akibat perubahan gamma ketika faktor lain dinyatakan tetap, serta menyebutkan batas perkiraan tersebut.</p>
  <h4>Poin bahasan</h4><p>Parameter Grüneisen gamma mengukur sensitivitas frekuensi fonon terhadap perubahan volume dan kerap kali digunakan sebagai ukuran anharmonisitas efektif. Dalam pendekatan tertentu laju hamburan anharmonik berskala dengan gamma², tetapi hamburan Umklapp juga bergantung pada suhu, dispersi, dan ruang fase sehingga gamma² bukan prediktor tunggal (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>gamma adalah parameter Grüneisen tak berdimensi, gamma² adalah kuadratnya yang juga tak berdimensi, dan laju hamburan Γ dinyatakan dalam s⁻¹; U-process atau proses Umklapp adalah proses fonon yang melibatkan vektor kisi resiprokal dalam konservasi momentum kristal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perbandingan terbatas pada faktor anharmonik, Γ₂/Γ₁ ≈ gamma₂²/gamma₁². Langkah 1: kuadratkan nilai gamma pada masing-masing keadaan. Langkah 2: bagi kuadrat kedua dengan kuadrat pertama untuk memperoleh rasio laju perkiraan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gamma berubah dari 0,75 menjadi 1,50 sementara suhu, dispersi, dan ruang fase dianggap sama, rasio laju perkiraan adalah (1,50²)/(0,75²) = 2,25/0,5625 = 4,00. Latihan: berapa rasio perkiraan jika gamma berubah dari 1,00 menjadi 1,20 dengan asumsi sama? (Jawaban: 1,44.)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membandingkan skala relatif pada asumsi faktor lain tetap dan tidak menghitung laju Umklapp absolut atau membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai dasar interaksi fonon pada 10A dan menyiapkan penerapan skala gamma² pada 10C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan gamma² menentukan laju Umklapp secara universal tanpa memperhitungkan aturan konservasi dan ruang fase fonon.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Slack untuk konduktivitas termal kisi sebanding 1 / gamma^2</h3></summary>
  <p><strong>Catatan:</strong> Sajikan bentuk penskalaan rumus Slack dan tunjukkan konsekuensi kuadrat parameter Grüneisen pada kondisi pembanding yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memakai rasio penskalaan Slack untuk menghitung perubahan konduktivitas termal kisi saat gamma berubah dengan parameter lain tetap.</p>
  <h4>Poin bahasan</h4><p>Dalam bentuk penskalaan Slack, konduktivitas termal kisi menurun sebanding dengan 1/gamma² apabila parameter lain, termasuk skala suhu Debye dan massa atom rata-rata, dipertahankan. Hubungan ini merupakan pendekatan untuk kristal dengan hamburan fonon dominan, bukan hukum universal bagi semua struktur dan rentang suhu (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa_L adalah konduktivitas termal kisi dalam W/(m·K), gamma adalah parameter Grüneisen tak berdimensi, M adalah massa atom rata-rata dalam kg, theta_D adalah suhu Debye dalam K, delta adalah volume per atom dalam m³, n adalah jumlah atom per sel satuan, dan T adalah suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk penskalaan Slack: kappa_L sebanding dengan M theta_D³ delta/(gamma² n^(2/3) T), dengan konstanta prefaktor bergantung konvensi satuan dan model. Untuk parameter lain tetap, kappa_L,2/kappa_L,1 = gamma₁²/gamma₂². Langkah 1: kuadratkan gamma₁ dan gamma₂. Langkah 2: bagi gamma₁² dengan gamma₂² untuk memperoleh rasio konduktivitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dua kondisi pembanding dengan parameter lain sama, jika gamma berubah dari 1,20 menjadi 2,40, rasio konduktivitasnya adalah 1,20²/2,40² = 1,44/5,76 = 0,25; konduktivitas kondisi kedua seperempat kondisi pertama. Latihan: jika gamma naik dari 1,00 menjadi 2,00, berapa kappa_L,2/kappa_L,1? (Jawaban: 0,25.)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini menggunakan rasio bentuk Slack untuk kondisi pembanding dan tidak mengulas koreksi material khusus atau retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan gagasan skala hamburan dari 10B dan menyediakan dasar bagi interpretasi material pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan faktor 1/gamma² sambil mengabaikan perubahan suhu Debye, massa, kerapatan atom, atau mekanisme hamburan lain.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa material anharmonik kuat cenderung menjadi isolator termal baik</h3></summary>
  <p><strong>Catatan:</strong> Hubungkan hamburan fonon yang meningkat pada banyak material anharmonik dengan penurunan konduktivitas termal kisi, sambil membatasi klaimnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio konduktivitas dalam pendekatan Slack dan menjelaskan mengapa hasil tersebut tidak cukup untuk memeringkat semua material.</p>
  <h4>Poin bahasan</h4><p>Anharmonisitas kuat dapat memperpendek waktu hidup fonon pembawa panas melalui peningkatan hamburan, sehingga konduktivitas termal kisi sering menurun. Namun, struktur pita fonon, kecepatan grup, cacat, dan kontribusi pembawa muatan juga dapat mengubah hasil sehingga kecenderungan ini tidak berlaku sebagai aturan tunggal (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>kappa_L adalah konduktivitas termal kisi dalam W/(m·K), gamma adalah parameter Grüneisen tak berdimensi, tau adalah waktu hidup fonon dalam sekon (s), dan v_g adalah kecepatan grup fonon dalam m/s; isolator termal di sini berarti material dengan kappa total rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan Slack dengan parameter lain tetap, kappa_L sebanding dengan 1/gamma². Langkah 1: tentukan rasio gamma₂/gamma₁. Langkah 2: hitung kappa_L,2/kappa_L,1 = (gamma₁/gamma₂)².</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu material pembanding memiliki gamma = 1,00 dan material anharmonik memiliki gamma = 2,00, maka pendekatan Slack memberi kappa_L material kedua sebesar (1,00/2,00)² = 0,25 kali nilai pembanding. Latihan: jika gamma berubah dari 1,00 menjadi 1,50, berapa rasionya? (Jawaban: 0,444, atau sekitar 44,4 persen.)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini menjelaskan kecenderungan konduktivitas kisi dan tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menafsirkan skala Slack dari 10C dan menjadi jembatan menuju hubungan ekspansi termal pada 10E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap material dengan gamma besar pasti memiliki konduktivitas total rendah tanpa memeriksa konduksi elektronik atau struktur fononnya.</p>
  </details>
  <details>
  <summary><h3>E. Benang merah Buku 11 (konduktivitas) dengan Buku 13 (ekspansi)</h3></summary>
  <p><strong>Catatan:</strong> Tunjukkan bahwa parameter Grüneisen menghubungkan perubahan frekuensi fonon akibat volume dengan respons ekspansi dan, melalui hamburan, konduktivitas kisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi volumetrik dari bentuk termodinamik yang diberikan dan menjelaskan peran gamma dalam dua fenomena tersebut.</p>
  <h4>Poin bahasan</h4><p>Parameter Grüneisen menghubungkan perubahan frekuensi fonon terhadap volume dengan respons termal kisi, sehingga muncul dalam pembahasan ekspansi dan hamburan fonon. Untuk padatan isotropik pada pendekatan kuasiharmonik, koefisien ekspansi volumetrik terkait dengan gamma termodinamik, kapasitas panas, modulus bulk, dan volume (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_V adalah koefisien ekspansi volumetrik dalam K⁻¹, gamma adalah parameter Grüneisen rata-rata tak berdimensi, C_V adalah kapasitas panas total pada volume tetap dalam J/K, K_T adalah modulus bulk isotermal dalam Pa, dan V adalah volume dalam m³.</p>
  <h4>Rumus &amp; prosedur</h4><p>alpha_V = gamma C_V/(K_T V). Langkah 1: hitung hasil kali gamma C_V. Langkah 2: bagi hasil tersebut dengan K_T V untuk memperoleh alpha_V dalam K⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gamma = 1,50, C_V = 3,0 × 10⁻²³ J/K, K_T = 1,0 × 10¹¹ Pa, dan V = 1,0 × 10⁻²⁸ m³, diperoleh K_T V = 1,0 × 10⁻¹⁷ J dan alpha_V = 4,5 × 10⁻²³/1,0 × 10⁻¹⁷ = 4,5 × 10⁻⁶ K⁻¹. Latihan: jika gamma turun menjadi 1,00 dengan besaran lain tetap, berapa alpha_V? (Jawaban: 3,0 × 10⁻⁶ K⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membatasi kaitan pada respons termal kisi dalam pendekatan kuasiharmonik dan tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum hubungan hamburan yang dibangun pada 10B hingga 10D dengan ekspansi termal melalui gamma.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan koefisien ekspansi volumetrik dengan koefisien ekspansi linear tanpa memperhitungkan simetri material.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pengukuran Ekspansi Termal: Dilatometri dan Difraksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pengukuran perubahan panjang makroskopik dan parameter kisi terhadap suhu, termasuk kalibrasi serta perbedaan yang dapat timbul akibat cacat material.</p>
  <details>
  <summary><h3>A. Dilatometer batang dorong (push-rod) untuk sampel bulk</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengukuran perubahan panjang sampel bulk melalui perpindahan batang dorong dan koreksi terhadap pemuaian komponen alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi termal rata-rata dari panjang awal, perubahan panjang, dan rentang suhu yang terukur.</p>
  <h4>Poin bahasan</h4><p>Dilatometer push-rod mengubah perubahan panjang sampel menjadi perpindahan batang yang direkam sensor, sementara pemuaian batang dan dudukan perlu ditentukan melalui pengukuran blanko atau standar. Untuk rentang suhu terbatas, koefisien rata-rata dihitung dari perubahan panjang terkoreksi dibagi panjang awal dan perubahan suhu (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>L0 adalah panjang awal sampel dalam meter (m), ΔL adalah perubahan panjang terkoreksi dalam meter (m), ΔT adalah perubahan suhu dalam kelvin (K), dan αrata-rata adalah koefisien ekspansi termal rata-rata dalam K−1.</p>
  <h4>Rumus &amp; prosedur</h4><p>αrata-rata = ΔL/(L0 ΔT). Langkah 1: tentukan ΔL setelah mengoreksi kontribusi alat. Langkah 2: bagi ΔL dengan hasil kali L0 dan ΔT.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel bulk sepanjang 10,0 mm bertambah panjang 12,0 μm saat suhu naik 300 K; αrata-rata = 12,0 × 10−6 m/(0,0100 m × 300 K) = 4,00 × 10−6 K−1. Latihan: jika L0 = 15,0 mm, ΔL = 18,0 μm, dan ΔT = 300 K, berapakah αrata-rata? Jawaban: 4,00 × 10−6 K−1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas tegangan, retak termal, atau analisis mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 11A memperkenalkan pengukuran panjang bulk dan menjadi landasan bagi interferometri presisi pada 11B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perpindahan batang mentah tanpa mengurangi pemuaian batang dorong dapat membuat perubahan panjang sampel tampak terlalu besar.</p>
  </details>
  <details>
  <summary><h3>B. Interferometri optik presisi tinggi untuk material nol-ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan perubahan fase atau jumlah pita interferensi untuk mengukur perubahan panjang yang sangat kecil pada material ber-ekspansi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah jumlah pita interferensi menjadi perubahan panjang dan menghitung koefisien ekspansi rata-rata sampel.</p>
  <h4>Poin bahasan</h4><p>Pada interferometer refleksi, perubahan panjang permukaan sebesar setengah panjang gelombang menghasilkan satu siklus pita karena lintasan optik berubah dua kali perubahan panjang. Pengukuran material nol-ekspansi memerlukan kestabilan suhu dan pengendalian drift alat agar sinyal perpindahan nanometer dapat dibedakan dari perubahan lingkungan (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah siklus pita interferensi tanpa satuan, λ adalah panjang gelombang cahaya dalam meter (m), ΔL adalah perubahan panjang sampel dalam meter (m), L0 adalah panjang awal dalam meter (m), dan αrata-rata memiliki satuan K−1.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = Nλ/2 dan αrata-rata = ΔL/(L0 ΔT). Langkah 1: hitung ΔL dari N dan λ. Langkah 2: bagi ΔL dengan L0 ΔT untuk memperoleh αrata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan λ = 632,8 nm, perpindahan ΔL = 2,50 nm pada sampel sepanjang 10,0 mm selama kenaikan 100 K setara dengan N = 2ΔL/λ = 0,00790 siklus dan αrata-rata = 2,50 × 10−9 m/(0,0100 m × 100 K) = 2,50 × 10−9 K−1. Latihan: jika ΔL = 5,00 nm untuk L0 = 20,0 mm dan ΔT = 100 K, tentukan αrata-rata. Jawaban: 2,50 × 10−9 K−1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi interferometri pada pengukuran perubahan panjang dan tidak membahas rancangan rongga optik atau stabilisasi laser secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Subbab 11B menerapkan pengukuran panjang presisi yang melengkapi dilatometri bulk pada 11A dan berbeda dari pengukuran kisi pada 11C.</p>
  <h4>Kesalahan umum</h4><p>Pada geometri refleksi, memakai ΔL = Nλ alih-alih ΔL = Nλ/2 menghasilkan perpindahan yang dua kali terlalu besar.</p>
  </details>
  <details>
  <summary><h3>C. Difraksi sinar-X suhu variabel (VT-XRD) mengukur parameter kisi a(T)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan penentuan parameter kisi dari posisi puncak difraksi pada beberapa suhu untuk memperoleh perubahan kisi terhadap suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter kisi kubik dari sudut difraksi dan menentukan koefisien ekspansi kisi dari dua pengukuran suhu.</p>
  <h4>Poin bahasan</h4><p>Pada difraksi sinar-X, jarak antarbidang d ditentukan dari hukum Bragg dan posisi puncak yang diukur pada setiap suhu. Untuk kisi kubik, parameter kisi a diperoleh dari d dan indeks Miller, lalu kemiringan relatif a terhadap suhu memberikan koefisien ekspansi kisi (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah orde difraksi tanpa satuan, λ adalah panjang gelombang sinar-X dalam meter (m), d adalah jarak antarbidang dalam meter (m), θ adalah sudut Bragg, h, k, l adalah indeks Miller, a adalah parameter kisi dalam meter (m), dan αkisi adalah koefisien ekspansi kisi dalam K−1.</p>
  <h4>Rumus &amp; prosedur</h4><p>2d sinθ = nλ; a = d√(h² + k² + l²); αkisi rata-rata = (a2 − a1)/(a1(T2 − T1)). Langkah 1: hitung d dari hukum Bragg lalu a dari indeks Miller. Langkah 2: gunakan a pada dua suhu dalam persamaan αkisi rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk refleksi kubik (111), λ = 0,15406 nm dan 2θ = 28,44°, sehingga θ = 14,22°, d = 0,15406 nm/(2 sin 14,22°) ≈ 0,3136 nm dan a = d√3 ≈ 0,5432 nm. Jika a1 = 0,54310 nm pada T1 = 300 K dan a2 = 0,54325 nm pada T2 = 400 K, αkisi rata-rata = 0,00015/(0,54310 × 100) ≈ 2,76 × 10−6 K−1. Latihan: jika a bertambah dari 0,40000 nm menjadi 0,40008 nm selama 100 K, tentukan αkisi rata-rata. Jawaban: 2,00 × 10−6 K−1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada penentuan parameter kisi dari puncak difraksi dan tidak membahas pemodelan struktur kristal lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab 11C mengukur ekspansi kisi dan menyediakan besaran pembanding bagi ekspansi makroskopik pada 11D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut 2θ langsung sebagai θ dalam hukum Bragg menyebabkan jarak antarbidang yang dihitung keliru.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan ekspansi makroskopik (dengan cacat) vs ekspansi kisi XRD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan perubahan panjang bulk yang mencakup kontribusi cacat dengan perubahan parameter kisi kristalin yang ditentukan oleh difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih koefisien ekspansi makroskopik dan kisi serta menafsirkan selisih itu sebagai kontribusi efektif di luar perubahan kisi terukur.</p>
  <h4>Poin bahasan</h4><p>Difraksi sinar-X mengukur perubahan jarak kisi pada bagian kristalin yang menghasilkan puncak, sedangkan pengukuran makroskopik juga mencakup pori, batas butir, fase lain, dan perubahan regangan terkait cacat. Dalam perbandingan terdefinisi, selisih koefisien dapat dinyatakan sebagai turunan regangan tambahan terhadap suhu, tetapi bukan sebagai hukum universal yang memisahkan semua kontribusi cacat (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>αmakro adalah koefisien ekspansi panjang makroskopik dalam K−1, αkisi adalah koefisien ekspansi parameter kisi dalam K−1, εtambahan adalah regangan relatif tambahan tanpa satuan, dan T adalah suhu dalam kelvin (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>αmakro = αkisi + dεtambahan/dT. Langkah 1: hitung selisih αmakro − αkisi dari data pada rentang suhu yang sama. Langkah 2: tafsirkan selisih tersebut sebagai perubahan εtambahan per kelvin dalam model perbandingan ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika αmakro = 5,6 × 10−6 K−1 dan αkisi = 5,0 × 10−6 K−1 pada rentang suhu yang sama, maka dεtambahan/dT = 0,6 × 10−6 K−1. Untuk kenaikan 100 K, perubahan regangan tambahan yang tersirat adalah 0,6 × 10−6 K−1 × 100 K = 6,0 × 10−5. Latihan: jika αmakro = 4,2 × 10−6 K−1 dan αkisi = 3,7 × 10−6 K−1, tentukan selisihnya. Jawaban: 0,5 × 10−6 K−1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perbandingan pada ekspansi termal terukur dan tidak membahas retak termal atau mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 11D menafsirkan perbedaan hasil dari metode 11A dan 11C, sedangkan validitas perbandingan bergantung pada kalibrasi di 11E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan koefisien kisi dari satu fase kristalin dengan koefisien bulk tanpa memeriksa porositas, fase lain, dan regangan tambahan dapat menghasilkan interpretasi yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Kalibrasi sampel standar safir/platinum dan laju pemanasan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan standar bersertifikat untuk mengoreksi respons alat serta pengaruh laju pemanasan terhadap keterbandingan data ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengoreksi perubahan panjang terukur terhadap kontribusi standar atau komponen alat dan menghitung koefisien sampel dari hasil koreksi.</p>
  <h4>Poin bahasan</h4><p>Standar safir atau platinum dengan dimensi dan sifat termal yang diketahui dapat digunakan untuk memeriksa skala perpindahan serta respons instrumen terhadap suhu. Laju pemanasan yang dicatat dan dikendalikan penting untuk membandingkan pengukuran karena gradien suhu atau keterlambatan respons dapat membuat suhu sampel berbeda dari suhu sensor (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ΔLukur adalah perpindahan terukur dalam meter (m), ΔLstandar adalah kontribusi pemuaian standar atau komponen alat dalam meter (m), ΔLkoreksi adalah perubahan panjang sampel terkoreksi dalam meter (m), L0 adalah panjang awal dalam meter (m), αstandar adalah koefisien standar dalam K−1, ΔT adalah perubahan suhu dalam kelvin (K), dan laju pemanasan q adalah perubahan suhu per waktu dalam K min−1.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔLkoreksi = ΔLukur − αstandar L0 ΔT; αsampel = ΔLkoreksi/(L0 ΔT). Langkah 1: hitung kontribusi standar dari αstandar L0 ΔT dan kurangkan dari ΔLukur. Langkah 2: bagi ΔLkoreksi dengan L0 ΔT untuk memperoleh αsampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada uji koreksi, standar sepanjang 10,0 mm dengan αstandar = 7,5 × 10−6 K−1 mengalami kenaikan suhu 200 K, sehingga kontribusi panjang standar adalah 7,5 × 10−6 K−1 × 0,0100 m × 200 K = 15,0 μm. Jika perpindahan terukur 25,0 μm, maka ΔLkoreksi = 10,0 μm dan αsampel = 10,0 × 10−6 m/(0,0100 m × 200 K) = 5,00 × 10−6 K−1. Latihan: jika ΔLukur = 20,0 μm dengan kontribusi standar 12,0 μm, L0 = 10,0 mm, dan ΔT = 200 K, hitung αsampel. Jawaban: 4,00 × 10−6 K−1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi kalibrasi pada koreksi ekspansi linier dan pencatatan laju pemanasan, bukan prosedur sertifikasi standar laboratorium.</p>
  <h4>Keterkaitan</h4><p>Subbab 11E memastikan hasil dilatometri 11A dan perbandingan makroskopik-kisi 11D menggunakan skala dan kondisi suhu yang dapat dibandingkan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien standar konstan di rentang suhu yang lebar tanpa memeriksa ketergantungannya pada suhu dapat memberi koreksi pemuaian yang tidak akurat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Perhitungan Ab Initio Pendekatan Kuasiharmonik (QHA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada energi bebas fonon dalam pendekatan kuasiharmonik, penentuan respons termal dari persamaan keadaan, serta kegagalan pendekatan saat anharmonitas kuat.</p>
  <details>
  <summary><h3>A. Menghitung energi bebas Helmholtz F(V, T) dari spektrum fonon DFT</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini merumuskan energi bebas Helmholtz pada volume tetap dari frekuensi fonon hasil DFT, termasuk energi titik nol dan kontribusi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontribusi energi bebas satu mode fonon pada suhu dan frekuensi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada volume V, spektrum fonon DFT menyediakan frekuensi sudut ω(q,j) untuk setiap vektor gelombang q dan cabang j, yang harus dijumlahkan dengan pembobotan kisi-q. Energi bebas harmonik memuat energi titik nol dan suku okupansi Bose-Einstein, dengan asumsi frekuensi tidak berubah akibat amplitudo getaran pada volume tetap (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah energi bebas Helmholtz (J per sel atau J per mol sesuai normalisasi), V volume (m³), T suhu (K), q vektor gelombang, j indeks cabang, ω frekuensi sudut (rad s⁻¹), ħ konstanta Planck tereduksi (J s), dan kB konstanta Boltzmann (J K⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>F(V,T) = E_DFT(V) + Σ_qj w_q [ħω_qj(V)/2 + kB T ln(1 − exp(−ħω_qj(V)/(kB T)))]. Langkah 1: hitung x = ħω/(kB T) untuk setiap mode. Langkah 2: jumlahkan energi titik nol dan suku logaritmik semua mode dengan bobot w_q, lalu tambahkan E_DFT(V).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu mode dengan frekuensi f = 1,00 THz pada T = 300 K, x = hf/(kB T) = 0,15998 dan kontribusinya F_mode = kB T[x/2 + ln(1 − exp(−x))] = −7,59 × 10⁻²¹ J. Latihan: hitung x untuk f = 2,00 THz pada 300 K (Jawaban: 0,31996).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ini tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Hasil F(V,T) pada 12A menjadi masukan minimisasi volume pada 12B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku ħω/2 mengabaikan energi titik nol dan menghasilkan energi bebas yang keliru, terutama pada suhu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan volume setimbang V(T) dengan meminimalkan F terhadap V</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menjelaskan pencarian volume setimbang pada setiap suhu dengan membandingkan energi bebas pada beberapa volume.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan volume setimbang dari fungsi energi bebas kuasiharmonik melalui syarat turunan pertama terhadap volume.</p>
  <h4>Poin bahasan</h4><p>Dalam QHA, frekuensi fonon berubah terhadap volume, sehingga F(V,T) dihitung pada serangkaian volume dan diminimalkan secara terpisah untuk setiap suhu. Volume setimbang memenuhi tekanan internal −(∂F/∂V)T yang sama dengan tekanan luar, dan pada tekanan nol turunan pertama F terhadap V bernilai nol (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>V(T) adalah volume setimbang pada suhu T (m³), F energi bebas Helmholtz (J), P tekanan luar (Pa), dan turunan ∂F/∂V memiliki satuan Pa.</p>
  <h4>Rumus &amp; prosedur</h4><p>V(T) = argmin_V [F(V,T) + P_ext V], dengan syarat ∂F/∂V + P_ext = 0. Langkah 1: hitung F(V,T) pada setiap volume untuk T tetap. Langkah 2: pasang kurva interpolasi EOS dan cari titik minimum fungsi F + P_ext V.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan pada 300 K energi bebas di sekitar minimum mengikuti F(V) = F0 + 5,0 × 10³⁸ (V − 1,00 × 10⁻²⁸)² J, dengan V dalam m³; minimum berada pada V = 1,00 × 10⁻²⁸ m³ karena turunan F nol di sana. Latihan: jika pusat parabola bergeser ke 1,02 × 10⁻²⁸ m³, tentukan volume setimbangnya (Jawaban: 1,02 × 10⁻²⁸ m³).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Minimisasi pada 12B menyediakan V(T) untuk ekstraksi modulus bulk dan koefisien muai pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Meminimalkan E_DFT(V) saja, bukan F(V,T), mengabaikan kontribusi entropi fonon dan tidak memberikan volume setimbang pada suhu hingga.</p>
  </details>
  <details>
  <summary><h3>C. Mengekstrak modulus Bulk B(T) dan koefisien alpha(T) dari kurva EOS</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menghubungkan kelengkungan kurva energi bebas terhadap volume dan perubahan volume setimbang terhadap suhu dengan respons termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh modulus bulk isotermal dari kurva F(V,T) dan koefisien muai volumetrik dari data V(T).</p>
  <h4>Poin bahasan</h4><p>Modulus bulk isotermal ditentukan oleh kelengkungan energi bebas pada volume setimbang, sedangkan koefisien muai volumetrik diperoleh dari kemiringan logaritmik volume terhadap suhu. Untuk data diskret, turunan suhu dapat dihampiri dengan beda hingga terpusat jika tersedia titik suhu di kedua sisi (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>B_T adalah modulus bulk isotermal (Pa), α_V koefisien muai volumetrik (K⁻¹), V volume (m³), T suhu (K), dan F energi bebas (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>B_T = V(∂²F/∂V²)_T pada V = V(T), dan α_V = (1/V)(∂V/∂T)_P. Langkah 1: pasang EOS pada F(V,T), lalu evaluasi kelengkungan di volume minimum untuk memperoleh B_T. Langkah 2: hitung kemiringan V(T), bagi dengan V, dan nyatakan hasil dalam K⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika V = 1,00 × 10⁻²⁸ m³ dan kelengkungan F terhadap V adalah 1,00 × 10³⁹ J m⁻⁶, maka B_T = 1,00 × 10¹¹ Pa = 100 GPa. Jika V bertambah dari 1,000 × 10⁻²⁸ m³ pada 300 K menjadi 1,003 × 10⁻²⁸ m³ pada 310 K, beda hingga memberi α_V ≈ 3,00 × 10⁻⁴ K⁻¹. Latihan: untuk kelengkungan 8,00 × 10³⁸ J m⁻⁶ pada volume yang sama, tentukan B_T (Jawaban: 80,0 GPa).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Besaran termal yang diekstrak pada 12C digunakan untuk menilai keunggulan QHA pada 12D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan B_T = (∂²F/∂V²)_T tanpa faktor V menghasilkan satuan yang bukan Pa.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan QHA pada suhu menengah dibanding klasik molekuler</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini membandingkan perlakuan kuantum fonon dalam QHA dengan limit klasik yang lazim muncul pada simulasi molekuler klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa QHA dapat memperkirakan pengaruh kuantum vibrasi pada suhu menengah ketika simulasi klasik tidak memuat kuantisasi fonon.</p>
  <h4>Poin bahasan</h4><p>QHA memasukkan energi titik nol dan okupansi Bose-Einstein, sehingga dapat menangkap pengaruh kuantum pada kapasitas panas dan ekspansi termal saat kB T belum jauh lebih besar daripada ħω. Simulasi molekuler klasik menerapkan distribusi energi klasik dan tidak memuat energi titik nol, sehingga perbedaan dapat nyata untuk mode berfrekuensi tinggi (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>QHA adalah pendekatan kuasiharmonik; ħω adalah energi kuantum fonon (J), kB T skala energi termal (J), dan f frekuensi fonon (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi rata-rata satu osilator kuantum adalah U = ħω[1/2 + 1/(exp(ħω/(kB T)) − 1)], sedangkan limit klasiknya U_cl = kB T. Langkah 1: hitung x = hf/(kB T). Langkah 2: masukkan x ke rumus kuantum dan bandingkan hasilnya dengan kB T.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = 10,0 THz dan T = 300 K, x = hf/(kB T) = 1,600; energi rata-rata kuantum adalah U = kB T × 1,600[0,5 + 1/(exp(1,600) − 1)] ≈ 1,27 kB T, sedangkan limit klasik adalah 1,00 kB T. Latihan: pada x = 1,600, hitung energi titik nol dalam satuan kB T (Jawaban: 0,800 kB T).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Keunggulan QHA pada 12D berlaku selama fonon masih dapat diperlakukan sebagai mode harmonik pada volume tertentu, yang dibatasi pada 12E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi rata-rata osilator klasik dengan energi kuantum mengabaikan energi titik nol dan faktor okupansi Bose-Einstein.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan QHA mendekati suhu leleh akibat efek anharmonik kuat</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menetapkan alasan fisik QHA kehilangan keandalan ketika getaran besar dan interaksi antarf onon menjadi dominan mendekati suhu leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi bahwa perubahan frekuensi yang hanya bergantung pada volume tidak cukup untuk mendeskripsikan anharmonitas kuat.</p>
  <h4>Poin bahasan</h4><p>QHA mengizinkan frekuensi berubah terhadap volume, tetapi tetap menggunakan spektrum harmonik pada setiap volume dan tidak secara penuh menangkap interaksi fonon eksplisit. Mendekati suhu leleh, pelebaran garis fonon, pelunakan mode, atau ketidakstabilan struktur dapat menandakan perlunya metode anharmonik yang lebih lengkap (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Anharmonitas adalah penyimpangan potensial getaran dari bentuk kuadratik; ω frekuensi sudut (rad s⁻¹), T_m suhu leleh (K), dan QHA pendekatan kuasiharmonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Parameter termal x = ħω/(kB T) menilai skala kuantum, tetapi tidak sendirian mengukur kekuatan anharmonitas; ukuran pergeseran frekuensi dapat ditulis Δω/ω₀ = [ω(T) − ω₀]/ω₀. Langkah 1: hitung pergeseran frekuensi relatif dari data atau simulasi pada beberapa suhu. Langkah 2: periksa pelebaran garis dan kestabilan struktur untuk memutuskan apakah asumsi QHA masih layak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mode bergeser dari 2,00 THz menjadi 1,60 THz saat suhu dinaikkan mendekati T_m, maka Δω/ω₀ = (1,60 − 2,00)/2,00 = −0,20, yaitu pelunakan 20 persen yang memperingatkan bahwa QHA dapat gagal. Latihan: jika frekuensi bergeser dari 5,00 THz menjadi 4,75 THz, hitung Δω/ω₀ (Jawaban: −0,050 atau −5,0 persen).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini tidak membahas retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Keterbatasan yang dibahas pada 12E menjadi kriteria untuk menafsirkan hasil QHA dari 12A sampai 12D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap QHA otomatis akurat hingga suhu leleh hanya karena frekuensi dihitung ulang pada banyak volume mengabaikan interaksi anharmonik eksplisit dan ketidakstabilan fonon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Desain Material: Keramik, Elektronik, dan Optik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemanfaatan koefisien muai termal dan respons anharmonik untuk merancang kesesuaian dimensi serta kestabilan fungsi pada material keramik, elektronik, optik, sambungan logam, dan pelapis turbin.</p>
  <details>
  <summary><h3>A. Kesesuaian CTE chip silikon terhadap substrat keramik dan PCB</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada regangan termal diferensial antara chip silikon dan substrat selama perubahan suhu, serta kaitannya dengan pemilihan material dan panjang lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung regangan mismatch dan perubahan panjang relatif untuk pasangan silikon-alumina pada rentang suhu yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Koefisien muai silikon sekitar 2,6 × 10⁻⁶ K⁻¹, sedangkan alumina sekitar 7,0 × 10⁻⁶ K⁻¹, sehingga keduanya mengalami perubahan panjang berbeda saat suhu berubah. Untuk lintasan 10 mm dan perubahan suhu 100 K, mismatch panjang bebasnya sekitar 4,4 μm; nilai aktual rakitan juga dipengaruhi geometri dan kendala sambungan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>CTE atau koefisien muai panjang α bersatuan K⁻¹; L adalah panjang awal dalam m; ΔT adalah perubahan suhu dalam K; Δε adalah regangan diferensial tanpa satuan; ΔL_mismatch adalah selisih perubahan panjang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δε = (α_substrat − α_chip)ΔT dan ΔL_mismatch = LΔε. Langkah 1: hitung selisih CTE, yaitu 7,0 × 10⁻⁶ − 2,6 × 10⁻⁶ = 4,4 × 10⁻⁶ K⁻¹. Langkah 2: kalikan dengan ΔT = 100 K untuk memperoleh Δε = 4,4 × 10⁻⁴, lalu kalikan L = 0,010 m untuk memperoleh ΔL_mismatch = 4,4 × 10⁻⁶ m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk chip silikon dan substrat alumina sepanjang 10,0 mm dengan α_chip = 2,6 × 10⁻⁶ K⁻¹, α_substrat = 7,0 × 10⁻⁶ K⁻¹, dan kenaikan suhu 100 K, hasilnya Δε = 4,4 × 10⁻⁴ dan ΔL_mismatch = 4,4 μm. Latihan: berapa mismatch panjang untuk lintasan 5,0 mm pada ΔT = 50 K dengan pasangan material yang sama? (Jawaban: 1,1 μm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pemilihan CTE dan estimasi mismatch bebas, tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 13A menjadi dasar pembahasan stabilitas dimensi instrumen pada 13D, sedangkan 13B menerapkan pengendalian CTE pada optik presisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang sering terjadi adalah menyamakan CTE silikon dengan CTE substrat alumina sehingga mismatch panjang dihitung nol.</p>
  </details>
  <details>
  <summary><h3>B. Kaca ultra-rendah ekspansi Zerodur dan ULE untuk cermin teleskop raksasa</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perubahan dimensi kaca optik ultra-rendah ekspansi akibat variasi suhu dan implikasinya bagi kestabilan bentuk cermin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang cermin dari CTE rata-rata dan perubahan suhu, lalu menilai besarnya terhadap skala mikrometer.</p>
  <h4>Poin bahasan</h4><p>Kaca ultra-rendah ekspansi dipilih untuk menekan perubahan dimensi akibat suhu; nilai CTE harus dinyatakan bersama rentang suhu dan kelas materialnya. Sebagai ilustrasi, CTE sebesar 0,02 × 10⁻⁶ K⁻¹ pada panjang 1,0 m dan perubahan suhu 10 K menghasilkan perubahan panjang 0,20 μm. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah CTE rata-rata dalam K⁻¹; L adalah panjang acuan dalam m; ΔT adalah perubahan suhu dalam K; ΔL adalah perubahan panjang dalam m; ppb/K berarti 10⁻⁹ K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = αLΔT. Langkah 1: masukkan α = 0,02 × 10⁻⁶ K⁻¹, L = 1,0 m, dan ΔT = 10 K. Langkah 2: hitung ΔL = 0,02 × 10⁻⁶ × 1,0 × 10 = 2,0 × 10⁻⁷ m = 0,20 μm.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cermin kaca ultra-rendah ekspansi sepanjang 1,0 m memiliki CTE rata-rata 0,02 × 10⁻⁶ K⁻¹ pada rentang suhu yang dipertimbangkan. Jika suhu naik 10 K, perubahan panjangnya adalah 0,20 μm. Latihan: berapa perubahan panjang untuk L = 2,0 m dan ΔT = 5 K dengan CTE sama? (Jawaban: 0,20 μm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perubahan dimensi termal kaca optik, tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 13B menerapkan prinsip CTE rendah dari 13A pada cermin optik, sedangkan 13C membandingkannya dengan mismatch pada sambungan logam.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata adalah menyebut CTE nominal tanpa menyertakan kelas material dan rentang suhu pengukuran.</p>
  </details>
  <details>
  <summary><h3>C. Desain sambungan las logam berbeda dan bimetal termostat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada beda pemuaian bebas dua logam sebagai masukan desain sambungan dan elemen bimetal termostat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih pemuaian bebas dua logam pada suhu tertentu dan menjelaskan arah respons termostat berdasarkan tanda selisih CTE.</p>
  <h4>Poin bahasan</h4><p>Beda CTE pada logam tersambung menimbulkan mismatch pemuaian, sehingga pemilihan pasangan material perlu mempertimbangkan rentang suhu operasi dan konfigurasi sambungan. Pada bimetal tembaga-baja dengan selisih CTE sekitar 4,4 × 10⁻⁶ K⁻¹, panjang 0,10 m, dan kenaikan suhu 100 K, selisih pemuaian bebasnya 44 μm. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>α₁ dan α₂ adalah CTE masing-masing logam dalam K⁻¹; L adalah panjang awal dalam m; ΔT adalah perubahan suhu dalam K; ΔL_rel adalah selisih pemuaian bebas dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL_rel = L(α₁ − α₂)ΔT. Langkah 1: hitung selisih CTE tembaga dan baja, yaitu (16,5 − 12,1) × 10⁻⁶ = 4,4 × 10⁻⁶ K⁻¹. Langkah 2: kalikan dengan L = 0,10 m dan ΔT = 100 K untuk memperoleh ΔL_rel = 44 × 10⁻⁶ m = 44 μm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bilah bimetal tembaga-baja sepanjang 0,10 m, gunakan α_tembaga = 16,5 × 10⁻⁶ K⁻¹, α_baja = 12,1 × 10⁻⁶ K⁻¹, dan ΔT = 100 K. Selisih pemuaian bebasnya 44 μm, dengan sisi tembaga memuai lebih besar. Latihan: berapa selisihnya jika ΔT = 50 K? (Jawaban: 22 μm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada mismatch pemuaian bebas dan prinsip respons bimetal, tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 13C memakai konsep mismatch dari 13A, sedangkan 13D menerapkan kendali perubahan dimensi pada instrumen presisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata adalah memakai nilai CTE tembaga untuk kedua lapisan bimetal sehingga arah dan besar respons termostat keliru.</p>
  </details>
  <details>
  <summary><h3>D. Stabilitas dimensi komponen satelit dan instrumen metrologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada anggaran perubahan panjang akibat suhu untuk komponen acuan, struktur satelit, dan instrumen metrologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang komponen presisi dan menentukan apakah hasilnya berada di bawah batas toleransi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Stabilitas dimensi dapat dinilai dari perubahan panjang termal yang dihitung memakai CTE efektif material dan perubahan suhu komponen. Batang Invar dengan α = 1,2 × 10⁻⁶ K⁻¹, panjang 0,50 m, dan perubahan suhu 2 K berubah panjang sekitar 1,2 μm. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>α_eff adalah CTE efektif dalam K⁻¹; L adalah panjang acuan dalam m; ΔT adalah perubahan suhu dalam K; ΔL adalah perubahan panjang dalam m; toleransi dimensi dinyatakan dalam m atau μm.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = α_eff LΔT. Langkah 1: masukkan α_eff = 1,2 × 10⁻⁶ K⁻¹, L = 0,50 m, dan ΔT = 2 K. Langkah 2: hitung ΔL = 1,2 × 10⁻⁶ × 0,50 × 2 = 1,2 × 10⁻⁶ m = 1,2 μm.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang Invar sepanjang 0,50 m dengan CTE 1,2 × 10⁻⁶ K⁻¹ mengalami perubahan suhu 2 K. Perubahan panjangnya 1,2 μm, sehingga memenuhi toleransi 2,0 μm. Latihan: berapa perubahan panjang untuk L = 0,25 m pada ΔT = 4 K? (Jawaban: 1,2 μm.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada estimasi perubahan dimensi termal komponen, tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 13D menerapkan pendekatan CTE dari 13A dan 13B pada komponen presisi, sedangkan 13E membahas fungsi termal lapisan pelindung.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata adalah mengabaikan perubahan suhu komponen dan hanya memakai suhu lingkungan sebagai ΔT.</p>
  </details>
  <details>
  <summary><h3>E. Peran lapisan pelindung termal pada sudu turbin</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hambatan konduksi lapisan pelindung termal dan penurunan fluks panas menuju substrat sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tahanan termal per satuan luas dan fluks panas konduksi melalui lapisan datar dari data ketebalan, konduktivitas, dan beda suhu.</p>
  <h4>Poin bahasan</h4><p>Lapisan pelindung termal berbahan keramik berkonduktivitas rendah menambah tahanan konduksi antara gas panas dan substrat sudu. Dalam pendekatan lapisan datar tunak, lapisan setebal 0,30 mm dengan konduktivitas 1,5 W m⁻¹ K⁻¹ dan beda suhu 800 K memberi fluks panas sekitar 4,0 MW m⁻². (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>t adalah ketebalan lapisan dalam m; k adalah konduktivitas termal dalam W m⁻¹ K⁻¹; R&#x27;&#x27; adalah tahanan termal per satuan luas dalam m² K W⁻¹; ΔT adalah beda suhu dalam K; q&#x27;&#x27; adalah fluks panas dalam W m⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>R&#x27;&#x27; = t/k dan q&#x27;&#x27; = ΔT/R&#x27;&#x27; = kΔT/t. Langkah 1: hitung R&#x27;&#x27; = 0,00030 m ÷ 1,5 W m⁻¹ K⁻¹ = 2,0 × 10⁻⁴ m² K W⁻¹. Langkah 2: hitung q&#x27;&#x27; = 800 K ÷ 2,0 × 10⁻⁴ m² K W⁻¹ = 4,0 × 10⁶ W m⁻².</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan keramik pada sudu turbin memiliki ketebalan 0,30 mm, konduktivitas 1,5 W m⁻¹ K⁻¹, dan beda suhu 800 K. Dengan model konduksi satu dimensi tunak, tahanan termalnya 2,0 × 10⁻⁴ m² K W⁻¹ dan fluks panasnya 4,0 MW m⁻². Latihan: berapa fluks panas jika ketebalan menjadi 0,60 mm dan data lain tetap? (Jawaban: 2,0 MW m⁻².)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada tahanan konduksi lapisan pelindung termal, tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 13E menggunakan prinsip respons termal material yang diperkenalkan pada 13A dan melengkapi aplikasi desain komponen pada 13D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata adalah memasukkan ketebalan 0,30 mm sebagai 0,30 m sehingga hasil tahanan termal salah seribu kali.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus Terhitung: Pemuaian Batang Silikon dan Aluminium</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pemuaian termal Al dan Si serta dampaknya pada kisi kristal, antarmuka, dan kestabilan optik dengan model regangan kecil dan data yang dinyatakan eksplisit.</p>
  <details>
  <summary><h3>A. Menghitung pertambahan panjang batang Al vs Si untuk Delta T = 100 K</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan memakai koefisien muai panjang representatif dekat suhu kamar yang dianggap konstan sepanjang kenaikan suhu 100 K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dan membandingkan pertambahan panjang batang Al dan Si sepanjang 1,00 m dengan ketelitian hingga tiga angka penting.</p>
  <h4>Poin bahasan</h4><p>Untuk perubahan suhu yang tidak terlalu besar, pertambahan panjang dapat diperkirakan dengan koefisien muai panjang rata-rata, tetapi nilai aktual bergantung pada suhu dan kemurnian bahan. Dengan alpha Al = 23,1 × 10^-6 K^-1 dan alpha Si = 2,6 × 10^-6 K^-1, batang Al memuai lebih besar daripada batang Si pada panjang awal dan perubahan suhu yang sama (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>L0 adalah panjang awal dalam m, ΔL adalah pertambahan panjang dalam m, ΔT adalah perubahan suhu dalam K, dan alpha adalah koefisien muai panjang dalam K^-1; Al berarti aluminium dan Si berarti silikon kristalin.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = alpha L0 ΔT. Langkah 1: masukkan L0 dan ΔT dalam satuan SI. Langkah 2: kalikan dengan alpha untuk memperoleh ΔL dalam m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L0 = 1,00 m dan ΔT = 100 K, Al memberi ΔL = 23,1 × 10^-6 × 1,00 × 100 = 0,00231 m = 2,31 mm, sedangkan Si memberi ΔL = 2,6 × 10^-6 × 1,00 × 100 = 0,000260 m = 0,260 mm. Latihan: hitung pertambahan panjang batang Si sepanjang 0,500 m untuk ΔT = 100 K. (Jawaban: 0,130 mm.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini tidak membahas gradien suhu, tegangan terkekang, atau retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Hasil perbandingan pemuaian ini menjadi masukan bagi perbandingan parameter Grüneisen pada subbab 14B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memasukkan koefisien muai volumetrik ke rumus pertambahan panjang tanpa membaginya dengan tiga untuk bahan isotropik.</p>
  </details>
  <details>
  <summary><h3>B. Membandingkan parameter Grüneisen dari data C_v, B, dan alpha</h3></summary>
  <p><strong>Catatan:</strong> Estimasi menggunakan hubungan termodinamika untuk padatan isotropik dan data representatif dekat suhu kamar, dengan alpha sebagai koefisien muai volumetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter Grüneisen tak berdimensi untuk Al dan Si dari alpha, modulus bulk, volume molar, dan kapasitas panas molar.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan kuasiharmonik, parameter Grüneisen rata-rata berhubungan dengan pemuaian volumetrik dan kapasitas panas pada volume konstan. Perbandingan hanya bermakna jika alpha, B, dan C_v merujuk pada rentang suhu dan konvensi molar yang konsisten (Ashcroft &amp; Mermin, 1976, Ch. 25).</p>
  <h4>Definisi &amp; notasi</h4><p>gamma adalah parameter Grüneisen tak berdimensi, alpha_v adalah koefisien muai volumetrik dalam K^-1, B adalah modulus bulk dalam Pa, V_m adalah volume molar dalam m^3 mol^-1, dan C_v adalah kapasitas panas molar pada volume konstan dalam J mol^-1 K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>gamma = alpha_v B V_m / C_v. Langkah 1: pastikan alpha_v, B, V_m, dan C_v memiliki satuan yang dinyatakan. Langkah 2: substitusikan nilainya; satuan saling menghapus sehingga gamma tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Al, ambil alpha_v = 69 × 10^-6 K^-1, B = 76 × 10^9 Pa, V_m = 10,0 × 10^-6 m^3 mol^-1, dan C_v = 24,2 J mol^-1 K^-1; gamma = (69 × 10^-6)(76 × 10^9)(10,0 × 10^-6)/24,2 = 2,17. Untuk Si, gunakan alpha_v = 7,8 × 10^-6 K^-1, B = 98 × 10^9 Pa, V_m = 12,06 × 10^-6 m^3 mol^-1, dan C_v = 19,9 J mol^-1 K^-1; gamma = 0,463. Latihan: hitung gamma Al jika C_v = 24,0 J mol^-1 K^-1 dengan data lainnya tetap. (Jawaban: 2,19.)</p>
  <h4>Batas Cakupan</h4><p>Estimasi ini tidak memisahkan kontribusi fonon menurut cabang atau arah kristal dan tidak membahas koreksi anharmonisitas orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Parameter termal yang dibandingkan di sini membantu menafsirkan perubahan kisi yang diukur pada subbab 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memakai koefisien muai panjang langsung pada rumus gamma tanpa mengubahnya menjadi koefisien muai volumetrik.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi pergeseran parameter kisi a(T) dari difraksi XRD</h3></summary>
  <p><strong>Catatan:</strong> Estimasi menghubungkan pemuaian kisi silikon dengan perubahan sudut puncak difraksi (400) menggunakan panjang gelombang Cu Kα.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan parameter kisi Si pada 373 K dari nilai pada 273 K dan memperkirakan pergeseran sudut difraksi yang bersesuaian.</p>
  <h4>Poin bahasan</h4><p>Untuk kristal kubik, jarak bidang d_hkl ditentukan oleh parameter kisi dan indeks Miller, lalu posisi puncak mengikuti hukum Bragg. Pergeseran sudut akibat suhu harus ditafsirkan dengan mempertimbangkan kalibrasi instrumen, panjang gelombang, dan kemungkinan regangan sampel (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>a(T) adalah parameter kisi dalam m atau Å, alpha_l adalah koefisien muai panjang dalam K^-1, d_hkl adalah jarak antarbidang dalam m, lambda adalah panjang gelombang sinar-X dalam m, dan theta_B adalah sudut Bragg dalam rad atau derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>a(T) = a(T0)[1 + alpha_l(T - T0)] dan 2d_hkl sin(theta_B) = lambda, dengan d_hkl = a/sqrt(h^2 + k^2 + l^2). Langkah 1: hitung a(T) dari pemuaian linear. Langkah 2: hitung d_hkl lalu gunakan hukum Bragg untuk menentukan sudut puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil Si dengan a(273 K) = 5,431 Å, alpha_l = 2,6 × 10^-6 K^-1, dan T = 373 K. Maka a(373 K) = 5,431[1 + (2,6 × 10^-6)(100)] = 5,43241 Å. Untuk puncak (400), d = a/4 = 1,35810 Å; dengan lambda = 1,5406 Å, hukum Bragg memberi 2theta sekitar 69,09°, dibanding sekitar 69,11° sebelum pemanasan, sehingga pergeseran sekitar -0,02°. Latihan: tentukan perubahan a untuk kenaikan suhu 50 K dengan koefisien yang sama. (Jawaban: sekitar 0,000706 Å.)</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini tidak membahas pemodelan lengkap profil puncak, tegangan residual, atau koreksi instrumen XRD.</p>
  <h4>Keterkaitan</h4><p>Pergeseran kisi Si yang dihitung di sini menyediakan skala perubahan dimensi untuk analisis mismatch antarmuka pada subbab 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan pergeseran sudut 2theta dengan perubahan relatif parameter kisi tanpa menggunakan hukum Bragg.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung mismatch regangan termal pada antarmuka Al/Si</h3></summary>
  <p><strong>Catatan:</strong> Mismatch dihitung sebagai selisih regangan bebas isotropik Al dan Si akibat perubahan suhu yang sama, tanpa mengasumsikan bahwa antarmuka benar-benar bebas tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung besar dan tanda mismatch regangan bebas Al/Si untuk kenaikan suhu 100 K.</p>
  <h4>Poin bahasan</h4><p>Jika Al dan Si mengalami perubahan suhu yang sama, regangan termal bebas masing-masing dapat dibandingkan melalui selisih koefisien muai panjang. Pada antarmuka yang melekat, ketidakcocokan regangan bebas tersebut menjadi sumber kompatibilitas deformasi, tetapi tegangan aktual memerlukan kondisi batas dan sifat elastik (Simon, 2013, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>epsilon_th adalah regangan termal tak berdimensi, Δalpha adalah selisih koefisien muai panjang dalam K^-1, dan ΔT adalah perubahan suhu dalam K; tanda positif di sini berarti Al ingin memuai lebih besar daripada Si.</p>
  <h4>Rumus &amp; prosedur</h4><p>epsilon_mismatch = (alpha_Al - alpha_Si)ΔT. Langkah 1: hitung Δalpha dengan urutan Al dikurangi Si. Langkah 2: kalikan dengan ΔT untuk memperoleh mismatch regangan tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan alpha_Al = 23,1 × 10^-6 K^-1, alpha_Si = 2,6 × 10^-6 K^-1, dan ΔT = 100 K, epsilon_mismatch = (20,5 × 10^-6)(100) = 0,00205 = 0,205%. Artinya, regangan bebas Al lebih besar 0,205 poin persen daripada Si. Latihan: hitung mismatch untuk ΔT = 50 K. (Jawaban: 0,001025 atau 0,1025%.)</p>
  <h4>Batas Cakupan</h4><p>Analisis ini berhenti pada mismatch regangan bebas dan tidak menghitung tegangan, delaminasi, atau retak termal dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Besarnya mismatch dari subbab ini menjadi salah satu pertimbangan pemilihan substrat optik pada subbab 14E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah melaporkan 0,00205 sebagai 0,00205% padahal nilainya setara dengan 0,205%.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi pemilihan material substrat untuk kestabilan optik</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi membandingkan kestabilan dimensi termal Al dan Si sebagai substrat optik melalui perubahan panjang bebas untuk kondisi suhu yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih kandidat yang memiliki perubahan panjang lebih kecil untuk batas perubahan suhu dan panjang optik yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Perubahan dimensi substrat dapat menggeser jarak antarkomponen optik dan mengubah keselarasan sistem, sehingga koefisien muai dan panjang komponen perlu dinilai bersama. Pemilihan akhir juga bergantung pada sifat optik, proses fabrikasi, dan kondisi pemasangan yang tidak diringkas oleh koefisien muai saja (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>DeltaL_max adalah batas perubahan panjang yang diizinkan dalam m, L0 adalah panjang substrat dalam m, ΔT adalah perubahan suhu dalam K, alpha_l adalah koefisien muai panjang dalam K^-1, dan kestabilan optik berarti perubahan dimensi cukup kecil untuk memenuhi toleransi sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>DeltaL = alpha_l L0 ΔT dan syarat kestabilan dimensi adalah DeltaL ≤ DeltaL_max. Langkah 1: hitung DeltaL tiap kandidat dengan panjang dan perubahan suhu yang sama. Langkah 2: pilih kandidat yang memenuhi toleransi, lalu verifikasi sifat optik dan kondisi pemasangannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk substrat sepanjang 0,200 m dengan ΔT = 100 K dan batas perubahan panjang 0,100 mm, Al memberi DeltaL = 23,1 × 10^-6 × 0,200 × 100 = 0,462 mm, sedangkan Si memberi DeltaL = 2,6 × 10^-6 × 0,200 × 100 = 0,0520 mm. Si memenuhi batas dimensi tersebut, sedangkan Al tidak. Latihan: apakah Si memenuhi batas 0,040 mm pada kondisi yang sama? (Jawaban: tidak, karena perubahan panjangnya 0,0520 mm.)</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini terbatas pada kestabilan dimensi termal dan tidak membahas desain optik lengkap, konduksi panas, biaya, atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 14E merangkum hasil perbandingan 14A hingga 14D untuk membuat keputusan material berbasis toleransi dimensi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah memilih substrat hanya dari nilai alpha tanpa membandingkan perubahan panjang aktual terhadap toleransi sistem.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Ekspansi Termal dan Anharmonisitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada lima kekeliruan dalam menghubungkan anharmonisitas kisi, koefisien ekspansi, struktur kristal, porositas, dan perubahan fasa, tanpa membahas perancangan mitigasi kerusakan termal.</p>
  <details>
  <summary><h3>A. Mengira atom hanya berosilasi makin lebar dalam sumur parabola simetris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kenaikan amplitudo osilasi dalam potensial harmonik simetris dari pergeseran posisi rata-rata yang dapat timbul akibat anharmonisitas asimetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung simpangan akar-rata-rata-kuadrat harmonik dan menjelaskan mengapa nilainya tidak dengan sendirinya menunjukkan ekspansi kisi.</p>
  <h4>Poin bahasan</h4><p>Dalam potensial harmonik simetris, kenaikan suhu memperbesar simpangan termal, tetapi posisi rata-rata tetap di titik minimum potensial. Komponen anharmonik asimetris dapat menggeser posisi rata-rata, sehingga ekspansi tidak dapat disimpulkan hanya dari pelebaran osilasi (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>x adalah simpangan atom dari titik kesetimbangan, dalam m; k adalah konstanta gaya harmonik, dalam N m⁻¹; T adalah suhu, dalam K; kB adalah konstanta Boltzmann, dalam J K⁻¹; x_rms adalah simpangan akar-rata-rata-kuadrat, dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk osilator harmonik klasik, x_rms = √(kB T/k) dan ⟨x⟩ = 0. Langkah 1: masukkan T = 300 K, k = 100 N m⁻¹, dan kB = 1,380649 × 10⁻²³ J K⁻¹. Langkah 2: hitung x_rms = √(4,141947 × 10⁻²¹ J / 100 N m⁻¹) = 2,04 × 10⁻¹¹ m; hasil ini tidak mengubah ⟨x⟩ = 0 dalam model simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk osilator dengan k = 100 N m⁻¹ pada 300 K, simpangan rms klasiknya 2,04 × 10⁻¹¹ m, sedangkan pergeseran rata-ratanya nol pada potensial simetris. Latihan: hitung x_rms pada 600 K dengan k yang sama (Jawaban: 2,88 × 10⁻¹¹ m).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada makna osilasi harmonik dan pergeseran rata-rata, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan 15A, yang dilanjutkan oleh 15B tentang koefisien ekspansi kristal anisotropik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menyebut kenaikan x_rms dalam sumur parabola simetris sebagai pergeseran posisi rata-rata atom.</p>
  </details>
  <details>
  <summary><h3>B. Menggunakan rumus isotropik beta = 3 alpha pada kristal heksagonal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa ekspansi volume kristal heksagonal ditentukan oleh dua arah basal dan satu arah sumbu c, bukan oleh tiga koefisien linear yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi volume kristal heksagonal dari koefisien linear basal dan sumbu c.</p>
  <h4>Poin bahasan</h4><p>Untuk kristal heksagonal, dua arah basal memiliki koefisien linear yang sama, sedangkan arah sumbu c dapat berbeda. Dalam pendekatan perubahan kecil, koefisien ekspansi volume adalah β = 2αa + αc, sehingga β = 3α hanya berlaku jika αa = αc (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>αa adalah koefisien ekspansi linear arah basal, αc adalah koefisien ekspansi linear arah sumbu c, keduanya dalam K⁻¹; β adalah koefisien ekspansi volume, dalam K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>β = 2αa + αc. Langkah 1: gunakan αa = 5,0 × 10⁻⁶ K⁻¹ dan αc = 8,0 × 10⁻⁶ K⁻¹. Langkah 2: hitung β = 2(5,0 × 10⁻⁶) + 8,0 × 10⁻⁶ = 1,8 × 10⁻⁵ K⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Kristal heksagonal dengan αa = 5,0 × 10⁻⁶ K⁻¹ dan αc = 8,0 × 10⁻⁶ K⁻¹ memiliki β = 1,8 × 10⁻⁵ K⁻¹; penggunaan 3αa akan menghasilkan 1,5 × 10⁻⁵ K⁻¹ dan keliru. Latihan: hitung β jika αa = 4,0 × 10⁻⁶ K⁻¹ dan αc = 7,0 × 10⁻⁶ K⁻¹ (Jawaban: 1,5 × 10⁻⁵ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada hubungan koefisien linear dan volume kristal heksagonal, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 15B mengikuti 15A dan dilanjutkan oleh 15C tentang perubahan koefisien ekspansi terhadap suhu.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menetapkan β = 3αa pada kristal heksagonal tanpa memeriksa apakah αc sama dengan αa.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan ketergantungan suhu alpha pada rentang kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menegaskan bahwa koefisien ekspansi dapat berubah tajam terhadap suhu pada rentang kriogenik, sehingga perubahan panjang harus dihitung dengan integrasi suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang dari koefisien ekspansi yang bergantung pada suhu dan membedakannya dari pendekatan memakai satu nilai konstan.</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi linear didefinisikan secara lokal sebagai α(T) = (1/L)(dL/dT), sehingga perubahan panjang relatif diperoleh dengan mengintegrasikannya terhadap suhu. Pada rentang kriogenik, penggunaan satu nilai α konstan dapat memberi galat karena α umumnya berubah terhadap T dan dapat mendekati nol saat T mendekati nol (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>α(T) adalah koefisien ekspansi linear pada suhu T, dalam K⁻¹; L adalah panjang, dalam m; T adalah suhu, dalam K; a adalah konstanta model, dalam K⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika α(T) = aT², maka ΔL/L₀ = ∫ dari T₁ ke T₂ α(T)dT = a(T₂³ − T₁³)/3. Langkah 1: ambil a = 2,0 × 10⁻⁹ K⁻³, T₁ = 0 K, dan T₂ = 10 K. Langkah 2: hitung ΔL/L₀ = (2,0 × 10⁻⁹)(10³)/3 = 6,67 × 10⁻⁷.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang dengan L₀ = 0,100 m dan α(T) = (2,0 × 10⁻⁹ K⁻³)T² memuai sebesar ΔL = 0,100 × 6,67 × 10⁻⁷ m = 6,67 × 10⁻⁸ m, atau 66,7 nm, dari 0 K ke 10 K menurut model tersebut. Latihan: hitung ΔL/L₀ dari 0 K ke 5 K untuk model yang sama (Jawaban: 8,33 × 10⁻⁸).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada integrasi koefisien ekspansi yang bergantung suhu, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 15C mengikuti 15B dan dilanjutkan oleh 15D tentang perbedaan ekspansi makroskopik dan ekspansi kisi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah mengalikan perubahan suhu kriogenik dengan satu nilai α tetap tanpa memeriksa variasi α(T).</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan ekspansi termal makroskopik dengan nilai kisi tanpa pori</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pengukuran perubahan dimensi benda berpori dari ekspansi kisi kristal yang ditentukan pada skala sel satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien ekspansi makroskopik dari data panjang dan menyatakan mengapa nilai itu tidak otomatis sama dengan koefisien kisi.</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi kisi merujuk pada perubahan parameter kisi kristal, sedangkan pengukuran makroskopik mencakup respons geometri keseluruhan spesimen. Pada bahan berpori, perubahan pori, kontak antarbutir, dan struktur mikro dapat membuat nilai terukur berbeda, sehingga keduanya perlu dilaporkan sebagai besaran yang berbeda (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>αmakro adalah koefisien ekspansi linear makroskopik, dalam K⁻¹; ΔL adalah perubahan panjang, dalam m; L₀ adalah panjang awal, dalam m; ΔT adalah perubahan suhu, dalam K; αkisi adalah koefisien linear yang diturunkan dari parameter kisi, dalam K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rentang suhu dengan koefisien rata-rata, αmakro = ΔL/(L₀ΔT). Langkah 1: masukkan L₀ = 10,000 mm, ΔL = 12 μm = 0,012 mm, dan ΔT = 100 K. Langkah 2: hitung αmakro = 0,012/(10,000 × 100) = 1,2 × 10⁻⁵ K⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Spesimen berpori sepanjang 10,000 mm yang bertambah panjang 12 μm saat dipanaskan 100 K memiliki αmakro = 1,2 × 10⁻⁵ K⁻¹. Jika pengukuran difraksi pada kisi memberi αkisi = 1,0 × 10⁻⁵ K⁻¹, kedua angka tetap harus dilaporkan terpisah; selisihnya tidak membuktikan satu pengukuran salah. Latihan: hitung αmakro untuk ΔL = 8 μm, L₀ = 10 mm, dan ΔT = 100 K (Jawaban: 8,0 × 10⁻⁶ K⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada pembedaan skala pengukuran dan pengaruh struktur berpori, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 15D mengikuti 15C dan dilanjutkan oleh 15E tentang anomali ekspansi di sekitar transisi fasa.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah menafsirkan koefisien panjang spesimen berpori sebagai koefisien kisi intrinsik tanpa menguji struktur mikro atau metode pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Melupakan pengaruh fasa transisi magnetik atau struktural</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas anomali ekspansi di sekitar suhu transisi magnetik atau struktural yang dapat membuat pendekatan koefisien konstan tidak memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang total dengan menggabungkan kontribusi ekspansi biasa dan loncatan regangan pada transisi.</p>
  <h4>Poin bahasan</h4><p>Transisi magnetik atau struktural dapat mengubah parameter kisi dan menghasilkan anomali pada panjang, sehingga kurva ekspansi dapat memiliki perubahan kemiringan atau loncatan. Perhitungan perubahan panjang yang melintasi transisi harus memasukkan kontribusi kontinu dan perubahan dimensi pada transisi, bukan hanya satu koefisien rata-rata (Kittel, 2005, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>εtr adalah loncatan regangan relatif pada transisi, tak berdimensi; α1 dan α2 adalah koefisien linear di bawah dan di atas transisi, dalam K⁻¹; ΔT1 dan ΔT2 adalah rentang suhu pada masing-masing fasa, dalam K; ΔL/L₀ adalah perubahan panjang relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk satu transisi dengan loncatan regangan εtr, ΔL/L₀ ≈ α1ΔT1 + εtr + α2ΔT2. Langkah 1: gunakan α1 = 1,0 × 10⁻⁵ K⁻¹, ΔT1 = 50 K, εtr = 2,0 × 10⁻⁴, α2 = 2,0 × 10⁻⁵ K⁻¹, dan ΔT2 = 50 K. Langkah 2: jumlahkan 5,0 × 10⁻⁴ + 2,0 × 10⁻⁴ + 1,0 × 10⁻³ = 1,7 × 10⁻³.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L₀ = 10,0 mm dengan parameter pada rumus, ΔL/L₀ = 1,7 × 10⁻³ dan ΔL = 10,0 mm × 1,7 × 10⁻³ = 0,017 mm, atau 17 μm. Latihan: jika εtr = 0 dan parameter lain tetap, hitung ΔL (Jawaban: 15 μm).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada dampak transisi terhadap ekspansi dimensi, tanpa membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 15E menutup urutan setelah 15D dan merangkum pemeriksaan terhadap perubahan fasa yang dapat memengaruhi hasil ekspansi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknisnya adalah mengekstrapolasi koefisien ekspansi satu fasa melewati suhu transisi tanpa memasukkan anomali atau loncatan regangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Ringkasan Persamaan Kunci Ekspansi dan Anharmonisitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan, nilai acuan, pilihan pengukuran, konversi satuan, dan istilah anharmonisitas untuk interpretasi ekspansi termal dalam rentang suhu dan fase yang dinyatakan.</p>
  <details>
  <summary><h3>A. Kumpulan rumus: alpha, beta,  kurang dari x lebih besar dari , Grüneisen, Mie-Grüneisen, Lindemann, Slack</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan ekspansi panjang dan volume dengan respons kisi, tekanan termal, dan skala suhu lebur melalui persamaan yang memakai asumsi berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali definisi tiap besaran dan menghitung koefisien ekspansi panjang serta volume dari perubahan dimensi kecil.</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi volume untuk benda isotropik memenuhi β ≈ 3α, sedangkan nilai rata-rata perpindahan kuadrat  kurang dari x² lebih besar dari  pada osilator harmonik kuantum adalah ℏ/(2mω) coth(ℏω/(2kBT)). Parameter Grüneisen mode didefinisikan γᵢ = −∂lnωᵢ/∂lnV, dan relasi Mie-Grüneisen memberi tekanan termal P_th = γE_th/V; bentuk Lindemann dan Slack adalah pendekatan empiris untuk tren suhu lebur dan konduktivitas kisi, bukan hukum universal. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah koefisien ekspansi panjang dalam K⁻¹; β adalah koefisien ekspansi volume dalam K⁻¹;  kurang dari x² lebih besar dari  adalah simpangan kuadrat rata-rata dalam m²; γ adalah parameter Grüneisen tanpa satuan; B adalah modulus bulk dalam Pa; V adalah volume dalam m³; E_th adalah energi termal dalam J; kB adalah konstanta Boltzmann dalam J/K; ℏ adalah konstanta Planck tereduksi dalam J·s; m adalah massa osilator dalam kg; ω adalah frekuensi sudut dalam rad/s; Tm adalah suhu lebur dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>α = (1/L)(∂L/∂T); β = (1/V)(∂V/∂T) ≈ 3α untuk padatan isotropik;  kurang dari x² lebih besar dari  = [ℏ/(2mω)] coth[ℏω/(2kBT)]; γ = −∂lnω/∂lnV; P_th = γE_th/V; γ̄ = αVB/CV; Tm ∝ MθD²V^(2/3)/(kB); κL ≈ A M θD³ δ/(γ² T n^(2/3)). Langkah 1: tentukan apakah data berupa perubahan panjang atau volume dan pilih α atau β. Langkah 2: hitung kemiringan relatif terhadap suhu, lalu gunakan relasi lain hanya jika asumsi isotropi, kesetimbangan, dan modelnya sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang isotropik sepanjang 0,500 m memanjang 0,345 mm saat suhu naik 30 K, sehingga α = (0,000345 m/0,500 m)/30 K = 2,30 × 10⁻⁵ K⁻¹ dan β ≈ 6,90 × 10⁻⁵ K⁻¹. Jawaban: α = 23,0 × 10⁻⁶ K⁻¹ dan β ≈ 69,0 × 10⁻⁶ K⁻¹. Latihan: jika α = 12,0 × 10⁻⁶ K⁻¹, berapa β isotropik? (Jawaban: 36,0 × 10⁻⁶ K⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menurunkan model mikroskopik penuh untuk kristal anisotropik atau membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 16A menjadi landasan untuk membaca nilai material pada 16B dan memilih besaran ukur pada 16C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan β = 3α tanpa memastikan material isotropik dapat menghasilkan koefisien volume yang keliru pada kristal berarah.</p>
  </details>
  <details>
  <summary><h3>B. Tabel alpha, gamma, B, T_m untuk Si, Al, Cu, W, Invar, SiO2, ZrW2O8</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan nilai acuan sekitar suhu ruang dan menandai nilai yang sangat bergantung pada fase, komposisi, atau rentang suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan orde besaran ekspansi, parameter Grüneisen, modulus bulk, dan suhu lebur atau batas termal yang relevan.</p>
  <h4>Poin bahasan</h4><p>Nilai α pada tabel merupakan nilai representatif dekat 300 K, bukan konstanta bebas suhu, dan Invar serta ZrW2O8 memperlihatkan perilaku yang sangat bergantung komposisi atau rentang suhu. γ yang dicantumkan adalah nilai rata-rata atau efektif perkiraan, sedangkan SiO2 berarti kuarsa α kecuali baris menyebut lain; untuk ZrW2O8, suhu yang dicantumkan adalah suhu dekomposisi perkiraan, bukan titik lebur setimbang. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>α adalah ekspansi panjang dalam 10⁻⁶ K⁻¹; γ adalah parameter Grüneisen rata-rata tanpa satuan; B adalah modulus bulk dalam GPa; Tm adalah suhu lebur dalam K, kecuali bila diberi label suhu dekomposisi; Si adalah silikon kristalin, Al aluminium, Cu tembaga, W tungsten, Invar paduan Fe-Ni rendah ekspansi, SiO2 kuarsa α, dan ZrW2O8 zirkonium tungstat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel acuan: material | α (10⁻⁶ K⁻¹) | γ efektif | B (GPa) | Tm atau batas termal (K): Si | 2,6 | 0,56 | 98 | 1687; Al | 23,1 | 2,2 | 76 | 933; Cu | 16,5 | 2,0 | 140 | 1358; W | 4,5 | 1,67 | 310 | 3695; Invar Fe-36%Ni | 1,2 | sekitar 1,0 | 140 | sekitar 1723; kuarsa α-SiO2 | αa sekitar 13,7 dan αc sekitar 7,5 | sekitar 0,7 | 37 | 1986; ZrW2O8 | sekitar −9 | efektif negatif, sekitar −4 | sekitar 70 | sekitar 1050 K, dekomposisi. Langkah 1: cocokkan komposisi, fase, orientasi, dan suhu sampel dengan keterangan tabel. Langkah 2: gunakan nilai hanya sebagai estimasi awal dan ganti dengan data terukur atau sumber material yang sesuai untuk perhitungan presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk batang Cu sepanjang 0,200 m dengan kenaikan suhu 50 K, tabel memberi α = 16,5 × 10⁻⁶ K⁻¹, sehingga ΔL ≈ αLΔT = (16,5 × 10⁻⁶)(0,200)(50) m = 1,65 × 10⁻⁴ m = 0,165 mm. Jawaban: pertambahan panjang perkiraan 0,165 mm. Latihan: gunakan α Si = 2,6 × 10⁻⁶ K⁻¹ untuk batang 0,500 m dan ΔT = 100 K. (Jawaban: 0,130 mm.)</p>
  <h4>Batas Cakupan</h4><p>Tabel ini tidak menggantikan pengukuran spesifik sampel dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 16B menerapkan definisi pada 16A dan memberi parameter pembanding bagi checklist ukur pada 16C.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan α kuarsa sebagai satu angka isotropik mengabaikan perbedaan nyata antara arah kristal a dan c.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa pemilihan metode ukur dilatometri vs XRD vs interferometri</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memilih metode berdasarkan besaran yang dicari, geometri sampel, rentang suhu, resolusi, dan kebutuhan informasi kristalografi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan metode utama dan pemeriksaan silang berdasarkan sedikitnya empat kebutuhan eksperimen yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Dilatasi mengukur perubahan dimensi makroskopik secara langsung dan sesuai untuk memperoleh α bulk, sedangkan XRD memperoleh perubahan parameter kisi dan dapat memisahkan kontribusi arah kristal. Interferometri memberi sensitivitas tinggi pada perubahan panjang permukaan atau sampel yang sesuai optik, tetapi memerlukan kontrol kestabilan optik dan kondisi permukaan. (Simon, 2013, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Dilatometri adalah pengukuran ΔL terhadap suhu; XRD adalah difraksi sinar-X untuk memperoleh parameter kisi; interferometri adalah pengukuran perubahan panjang melalui perubahan fase optik; α adalah kemiringan relatif panjang terhadap suhu dalam K⁻¹; ΔL adalah perubahan panjang dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>α = (1/L₀)(ΔL/ΔT) untuk rentang kecil dan respons hampir linear. Langkah 1: pilih dilatometri bila sasaran utama α bulk dan sampel cukup besar, XRD bila sasaran parameter kisi atau anisotropi kristal, dan interferometri bila sasaran perubahan panjang kecil dengan permukaan serta jalur optik terkendali. Langkah 2: periksa kalibrasi suhu, blanko atau standar, gaya kontak, atmosfer, orientasi sampel, dan rentang linear sebelum menghitung α dari kemiringan ΔL/L₀ terhadap T.</p>
  <h4>Contoh &amp; latihan</h4><p>Sampel panjang 10,00 mm berubah 12,0 μm pada kenaikan 100 K; α = (12,0 × 10⁻⁶ m/10,00 × 10⁻³ m)/100 K = 12,0 × 10⁻⁶ K⁻¹. Untuk tujuan ekspansi bulk, dilatometri tepat sebagai metode utama; XRD dipilih sebagai pemeriksaan kisi bila perlu mengetahui anisotropi. Jawaban: α = 12,0 ppm/K. Latihan: perubahan 5,0 μm pada panjang 25,0 mm selama 20 K memberi α berapa? (Jawaban: 10,0 × 10⁻⁶ K⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Checklist ini membatasi pembahasan pada pemilihan dan interpretasi metode ukur ekspansi, bukan desain instrumen rinci atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 16C menggunakan parameter material 16B dan hasil koefisiennya dapat dikonversi dengan 16D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perubahan parameter kisi dari XRD dengan perubahan panjang bulk tanpa memperhitungkan porositas, tekstur, dan ekspansi antarbutir dapat memberi hasil bias.</p>
  </details>
  <details>
  <summary><h3>D. Konversi cepat ppm/K, 10^-6 /K, dan % regangan termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konversi satuan koefisien ekspansi dan regangan agar hasil ukur dapat dibandingkan tanpa salah faktor sepuluh atau sejuta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah nilai ppm/K menjadi K⁻¹ dan menghitung regangan persen untuk kenaikan suhu yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Satu ppm/K untuk koefisien ekspansi sama dengan 10⁻⁶ K⁻¹, sebab ppm menyatakan satu bagian per sejuta pada perubahan relatif per kelvin. Regangan termal kecil adalah ε_th ≈ αΔT dan persen regangan diperoleh dengan mengalikan ε_th tanpa satuan dengan 100%. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>ppm/K adalah bagian per sejuta per kelvin; K⁻¹ adalah satuan SI koefisien ekspansi; ε_th adalah regangan termal tanpa satuan; ΔT adalah perubahan suhu dalam K; α adalah koefisien ekspansi panjang dalam K⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>1 ppm/K = 1 × 10⁻⁶ K⁻¹; ε_th ≈ αΔT; regangan (%) = 100αΔT. Langkah 1: ubah α dalam ppm/K menjadi α × 10⁻⁶ K⁻¹. Langkah 2: kalikan α dengan ΔT untuk memperoleh regangan, lalu kalikan 100 untuk menyatakannya dalam persen.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 12 ppm/K dan ΔT = 80 K, α = 12 × 10⁻⁶ K⁻¹ dan ε_th = 12 × 10⁻⁶ × 80 = 0,00096, sehingga regangan = 0,096%. Jawaban: 12 ppm/K = 12 × 10⁻⁶ K⁻¹ dan regangan termalnya 0,096%. Latihan: α = 20 ppm/K dan ΔT = 50 K. (Jawaban: 0,100%.)</p>
  <h4>Batas Cakupan</h4><p>Konversi ini mengasumsikan α konstan pada rentang suhu dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 16D mengubah hasil pengukuran pada 16C menjadi satuan konsisten dan menyiapkan istilah yang dirangkum di 16E.</p>
  <h4>Kesalahan umum</h4><p>Mengubah ppm/K menjadi persen dengan mengalikan 100 sebelum mengalikan ΔT menghasilkan regangan yang salah faktor sejuta.</p>
  </details>
  <details>
  <summary><h3>E. Glosarium istilah penting anharmonisitas kisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan istilah yang diperlukan untuk membedakan osilasi harmonik, koreksi anharmonik, dan konsekuensi termalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan lima istilah kunci dan menghubungkannya dengan perubahan frekuensi fonon atau ekspansi termal.</p>
  <h4>Poin bahasan</h4><p>Dalam potensial harmonik, gaya pemulih sebanding dengan simpangan dan frekuensi tidak berubah terhadap amplitudo, sehingga model itu sendiri tidak menghasilkan ekspansi termal kisi. Suku anharmonik membuat frekuensi fonon bergantung pada volume atau amplitudo dan memungkinkan ekspansi termal, tekanan termal, serta hamburan fonon yang membatasi konduktivitas. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>Anharmonisitas adalah penyimpangan energi kisi dari bentuk kuadratik terhadap simpangan; fonon adalah kuanta getaran kisi; parameter Grüneisen γ mengukur sensitivitas frekuensi fonon terhadap volume tanpa satuan; ekspansi termal adalah perubahan dimensi akibat perubahan suhu dengan α dalam K⁻¹; potensial harmonik adalah pendekatan energi kuadratik; hamburan fonon adalah interaksi yang mengubah momentum atau energi fonon.</p>
  <h4>Rumus &amp; prosedur</h4><p>U(x) = (1/2)kx² + (1/3)a x³ + (1/4)b x⁴ + ...; anharmonisitas berkaitan dengan a dan b yang tidak nol, sedangkan γᵢ = −∂lnωᵢ/∂lnV. Langkah 1: identifikasi suku nonkuadratik pada potensial atau perubahan frekuensi mode terhadap volume. Langkah 2: hubungkan nilai γ dan populasi fonon dengan respons termal, tanpa menyimpulkan ekspansi hanya dari osilasi harmonik ideal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika frekuensi suatu mode turun 1,0% ketika volume naik 2,0%, pendekatan diferensial memberi γ ≈ −(Δω/ω)/(ΔV/V) = −(−0,010)/(0,020) = 0,50. Jawaban: parameter Grüneisen mode kira-kira 0,50. Latihan: jika frekuensi naik 0,6% saat volume naik 1,5%, tentukan γ. (Jawaban: sekitar −0,40.)</p>
  <h4>Batas Cakupan</h4><p>Glosarium ini tidak mencakup penurunan teori fonon lengkap atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 16E merangkum konsep yang dipakai dalam persamaan 16A, nilai bahan 16B, dan interpretasi pengukuran 16C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap perubahan frekuensi terhadap suhu sebagai anharmonisitas tanpa memisahkan perubahan akibat ekspansi volume mencampur efek intrinsik dan kuasieharmonik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Integrasi Sifat Termal dalam Rekayasa Material Modern</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan konduktivitas termal, densitas, ekspansi termal, rekayasa fonon, dan pengukuran difraksi pada tingkat model material, tanpa memasuki analisis kegagalan mekanis.</p>
  <details>
  <summary><h3>A. Sintesis kappa, rho, dan alpha untuk membaca respons termal material</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkai konduktivitas termal kappa, densitas rho, kapasitas panas, dan koefisien ekspansi alpha melalui neraca energi dan relasi Grüneisen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung difusivitas termal dari kappa, rho, dan kapasitas panas spesifik serta membedakan ekspansi linear dari ekspansi volume.</p>
  <h4>Poin bahasan</h4><p>Difusivitas termal mengukur laju perataan perubahan suhu dan bergantung pada kappa, rho, serta kapasitas panas spesifik pada tekanan konstan. Dalam pendekatan Grüneisen isotropik, koefisien ekspansi volume berhubungan dengan kapasitas panas molar, parameter Grüneisen, modulus bulk, dan volume molar. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>kappa adalah konduktivitas termal dalam W m^-1 K^-1; rho adalah densitas massa dalam kg m^-3; cp adalah kapasitas panas spesifik dalam J kg^-1 K^-1; D adalah difusivitas termal dalam m^2 s^-1; alpha_L adalah koefisien ekspansi linear dalam K^-1; alpha_V adalah koefisien ekspansi volume dalam K^-1; gamma adalah parameter Grüneisen tanpa satuan; K_T adalah modulus bulk isotermal dalam Pa; Vm adalah volume molar dalam m^3 mol^-1; Cv,m adalah kapasitas panas molar volume-konstan dalam J mol^-1 K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>D = kappa/(rho cp); untuk padatan isotropik alpha_V = 3 alpha_L dan alpha_V = gamma Cv,m/(K_T Vm). Langkah 1: hitung rho cp dalam J m^-3 K^-1. Langkah 2: bagi kappa dengan rho cp untuk memperoleh D, lalu gunakan relasi Grüneisen hanya jika gamma, Cv,m, K_T, dan Vm diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kappa = 2,0 W m^-1 K^-1, rho = 8000 kg m^-3, dan cp = 500 J kg^-1 K^-1, D = 2,0/(8000 × 500) = 5,0 × 10^-7 m^2 s^-1. Latihan: jika kappa = 1,5 W m^-1 K^-1 dengan rho dan cp yang sama, tentukan D (Jawaban: 3,75 × 10^-7 m^2 s^-1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada relasi sifat termal bulk dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 17A menjadi landasan kuantitatif bagi optimasi fonon pada 17B dan penggunaan parameter ekspansi pada 17C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyamakan alpha_L dengan alpha_V pada padatan isotropik, padahal alpha_V mendekati 3 alpha_L.</p>
  </details>
  <details>
  <summary><h3>B. Desain material termoelektrik dan kriogenik berbasis optimasi fonon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengaturan hamburan fonon untuk menekan konduktivitas kisi tanpa menganggap bahwa penurunan konduktivitas total selalu meningkatkan kinerja termoelektrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ZT dari koefisien Seebeck, konduktivitas listrik, suhu, dan konduktivitas termal total.</p>
  <h4>Poin bahasan</h4><p>Angka merit termoelektrik ZT ditentukan oleh daya termoelektrik S^2 sigma, suhu absolut T, dan jumlah konduktivitas elektronik serta kisi. Hamburan batas butir, cacat, dan antarmuka dapat mengubah transport fonon, tetapi optimasi perlu menjaga transport pembawa muatan dan stabilitas material. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah koefisien Seebeck dalam V K^-1; sigma adalah konduktivitas listrik dalam S m^-1; T adalah suhu dalam K; kappa_e dan kappa_l adalah konduktivitas termal elektronik dan kisi dalam W m^-1 K^-1; ZT adalah angka merit tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ZT = S^2 sigma T/(kappa_e + kappa_l). Langkah 1: hitung S^2 sigma sebagai daya termoelektrik dalam W m^-1 K^-2. Langkah 2: kalikan dengan T dan bagi dengan kappa_e + kappa_l.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S = 200 mikroV K^-1 = 2,00 × 10^-4 V K^-1, sigma = 1,00 × 10^5 S m^-1, T = 300 K, dan kappa_e + kappa_l = 1,50 W m^-1 K^-1, diperoleh S^2 sigma = 0,0040 W m^-1 K^-2 dan ZT = 0,0040 × 300/1,50 = 0,80. Latihan: jika jumlah konduktivitas termal menjadi 1,20 W m^-1 K^-1 sementara parameter lain tetap, hitung ZT (Jawaban: 1,00).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berfokus pada metrik transport dan desain fonon, bukan pada fabrikasi perangkat atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 17B menerapkan parameter transport dari 17A dan menyiapkan pembahasan rekayasa respons ekspansi pada 17C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menggunakan hanya kappa_l sebagai penyebut ZT ketika kontribusi kappa_e tidak dapat diabaikan.</p>
  </details>
  <details>
  <summary><h3>C. Tren riset material meta-ekspansi termal yang dapat diprogram</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana geometri dan pemilihan komponen dengan ekspansi berbeda dapat menghasilkan respons ekspansi efektif yang dirancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan model batang komposit sejajar untuk menghitung koefisien ekspansi efektif dalam kondisi kompatibilitas regangan dan resultan gaya nol.</p>
  <h4>Poin bahasan</h4><p>Pada model satu dimensi dua komponen yang terikat sejajar, regangan aksial bersama ditentukan oleh keseimbangan gaya dan regangan bebas termal masing-masing komponen. Struktur bergeometri terprogram dapat memperluas rancangan respons efektif, tetapi nilainya bergantung pada kondisi batas serta asumsi homogenisasi yang digunakan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>alpha_eff adalah koefisien ekspansi aksial efektif dalam K^-1; Ei adalah modulus Young komponen i dalam Pa; Ai adalah luas penampang dalam m^2; alpha_i adalah koefisien ekspansi linear komponen i dalam K^-1; deltaT adalah perubahan suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua batang terikat sejajar dengan regangan bersama dan gaya aksial total nol, alpha_eff = (E1 A1 alpha_1 + E2 A2 alpha_2)/(E1 A1 + E2 A2). Langkah 1: hitung bobot kekakuan E1A1 dan E2A2. Langkah 2: kalikan tiap bobot dengan alpha komponennya, jumlahkan, lalu bagi dengan jumlah bobot.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E1A1 = E2A2, alpha_1 = 10 × 10^-6 K^-1, dan alpha_2 = -2 × 10^-6 K^-1, alpha_eff = (10 - 2)/2 × 10^-6 = 4 × 10^-6 K^-1. Latihan: bila kedua bobot kekakuan tetap sama dan alpha_2 = -6 × 10^-6 K^-1, tentukan alpha_eff (Jawaban: 2 × 10^-6 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Model dibatasi pada komposit aksial dua komponen dalam asumsi elastis linear dan tidak membahas retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 17C menggunakan pemahaman alpha dari 17A dan menjadi konteks aplikasi untuk evaluasi integral pada 17D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah merata-ratakan alpha_1 dan alpha_2 secara aritmetika ketika E1A1 dan E2A2 tidak sama.</p>
  </details>
  <details>
  <summary><h3>D. Proyek komputasi sederhana evaluasi integral Debye-Grüneisen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun evaluasi numerik kapasitas panas Debye dengan aturan Simpson sederhana, lalu mengubahnya menjadi estimasi ekspansi volume melalui relasi Grüneisen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pendekatan Cv,m pada T = Theta_D memakai satu panel Simpson dan memperoleh estimasi alpha_V dari parameter material yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Model Debye menyatakan kapasitas panas molar melalui integral berdimensi nol dengan batas atas Theta_D/T, sehingga evaluasi numerik harus mempertahankan faktor prefaktor dan batas integral secara konsisten. Relasi Grüneisen menghubungkan kapasitas panas tersebut dengan ekspansi volume dalam pendekatan harmonik-termodinamik yang ditentukan oleh gamma dan modulus bulk. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Cv,m adalah kapasitas panas molar dalam J mol^-1 K^-1; R = 8,314462618 J mol^-1 K^-1 adalah konstanta gas; T adalah suhu dalam K; Theta_D adalah suhu Debye dalam K; x adalah variabel integrasi tanpa satuan; gamma tanpa satuan; K_T dalam Pa; Vm dalam m^3 mol^-1; alpha_V dalam K^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cv,m = 9R(T/Theta_D)^3 integral dari 0 sampai Theta_D/T atas x^4 exp(x)/[exp(x) - 1]^2 dx; alpha_V = gamma Cv,m/(K_T Vm). Langkah 1: pada T = Theta_D, hitung integral 0 sampai 1 dengan Simpson satu panel, I ≈ [f(0) + 4f(0,5) + f(1)]/6. Langkah 2: hitung Cv,m = 9RI, lalu substitusikan ke relasi alpha_V.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada T = Theta_D, f(0) = 0 sebagai limit, f(0,5) ≈ 0,2449, dan f(1) ≈ 0,9207, sehingga I ≈ 0,3160 dan Cv,m ≈ 9 × 8,314462618 × 0,3160 = 23,63 J mol^-1 K^-1. Untuk gamma = 1,5, K_T = 1,00 × 10^11 Pa, dan Vm = 1,00 × 10^-5 m^3 mol^-1, alpha_V ≈ 3,54 × 10^-5 K^-1. Latihan: jika gamma dinaikkan menjadi 2,0 dan parameter lain tetap, hitung alpha_V (Jawaban: sekitar 4,73 × 10^-5 K^-1).</p>
  <h4>Batas Cakupan</h4><p>Proyek hanya menggunakan satu panel Simpson sebagai ilustrasi numerik dan tidak mengklaim akurasi konvergen untuk semua suhu atau seluruh spektrum fonon.</p>
  <h4>Keterkaitan</h4><p>Subbab 17D mengoperasionalkan relasi yang dirangkum di 17A dan menyediakan parameter termal yang dapat dibandingkan dengan pengukuran pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan numerik spesifik ialah menetapkan f(0) = 0 tanpa menjelaskan bahwa nilai itu berasal dari limit fungsi saat x mendekati nol.</p>
  </details>
  <details>
  <summary><h3>E. Peta studi lanjutan menuju Kristalografi dan Difraksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengarahkan studi lanjutan dari parameter termal bulk menuju jarak bidang kristal yang dapat diperoleh dari posisi puncak difraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jarak antarbidang dari panjang gelombang sinar-X, sudut Bragg, dan orde difraksi menggunakan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Hukum Bragg menghubungkan panjang gelombang, jarak antarbidang, sudut datang terhadap bidang, dan orde difraksi untuk kondisi interferensi konstruktif. Data posisi puncak dapat menjadi pintu masuk untuk studi struktur kristal lanjutan, tetapi penentuan fase dan parameter kisi memerlukan analisis pola yang lebih lengkap. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>d adalah jarak antarbidang dalam m; lambda adalah panjang gelombang sinar-X dalam m; theta adalah sudut Bragg terhadap bidang dalam derajat atau radian; n adalah orde difraksi tanpa satuan; 2theta adalah posisi sudut puncak dalam geometri pemindaian umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>n lambda = 2d sin(theta). Langkah 1: susun ulang menjadi theta = arcsin(n lambda/(2d)) setelah menyamakan satuan panjang. Langkah 2: hitung posisi puncak 2theta dengan menggandakan theta.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk lambda = 0,15406 nm, d = 0,20000 nm, dan n = 1, sin(theta) = 0,15406/(2 × 0,20000) = 0,38515, sehingga theta ≈ 22,65° dan 2theta ≈ 45,30°. Latihan: untuk lambda yang sama dan d = 0,30000 nm pada orde pertama, tentukan theta (Jawaban: sekitar 14,89°).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada penggunaan hukum Bragg untuk satu jarak antarbidang dan tidak membahas pemodelan penuh pola difraksi atau retak termal mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 17E menutup rangkaian setelah 17D dan menjadi jembatan dari sifat termal menuju studi struktur kristal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan geometris yang sering terjadi ialah memasukkan sudut puncak 2theta langsung sebagai theta dalam hukum Bragg.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Penutup Rumpun Fonon dan Sifat Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kisi getar, fonon, sifat termal, dan anharmonisitas serta menyiapkan pembaca untuk menghubungkan konsep tersebut dengan riset zat padat tanpa membahas rancangan eksperimen atau simulasi secara mendalam.</p>
  <details>
  <summary><h3>A. Evaluasi menyeluruh penguasaan konsep kisi getar dan sifat termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji hubungan antara gerak kisi harmonik, frekuensi fonon, dan kapasitas panas pada batas suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kapasitas panas molar kisi dalam pendekatan klasik dan menyebutkan batas validitas hasilnya.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan klasik, tiga derajat kebebasan vibrasi per atom memberi kapasitas panas molar kisi mendekati 3R pada suhu tinggi. Pendekatan ini tidak menangkap pembekuan kuantum kapasitas panas pada suhu rendah. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>R adalah konstanta gas molar, 8,314462618 J mol^-1 K^-1; C_V,m adalah kapasitas panas molar pada volume tetap, dalam J mol^-1 K^-1; kisi harmonik adalah model getaran dengan energi potensial kuadratik terhadap simpangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_V,m = 3R pada batas suhu tinggi. Langkah 1: tetapkan jumlah derajat kebebasan vibrasi menjadi tiga per atom. Langkah 2: kalikan jumlah itu dengan R untuk memperoleh kapasitas panas molar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu mol padatan monoatomik pada batas suhu tinggi, C_V,m = 3 × 8,314462618 = 24,943387854 J mol^-1 K^-1, atau sekitar 24,94 J mol^-1 K^-1. Latihan: berapa kapasitas panas pada batas yang sama untuk dua mol? (Jawaban: 49,89 J K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas retak termal atau analisis tegangan dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka rangkaian Bab 18 dan menjadi dasar bagi pembahasan hubungan fonon pada 18B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap C_V,m = 3R berlaku tepat pada semua suhu mengabaikan efek kuantum yang menurunkan kapasitas panas pada suhu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan fonon terhadap cabang Semikonduktor dan Superkonduktivitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan peran fonon dalam hamburan pembawa muatan semikonduktor dan dalam interaksi elektron-fonon pada superkonduktor konvensional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan suhu transisi dari bentuk sederhana persamaan BCS lemah dan menjelaskan peran parameter fonon dalam hasilnya.</p>
  <h4>Poin bahasan</h4><p>Dalam semikonduktor, hamburan elektron oleh fonon dapat mengubah mobilitas pembawa muatan dan bergantung pada suhu. Pada superkonduktor konvensional, interaksi elektron-fonon berkontribusi pada pembentukan pasangan Cooper, sedangkan rumus BCS berikut merupakan pendekatan yang disederhanakan. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>T_c adalah suhu transisi superkonduktor dalam K; Θ_D adalah suhu Debye dalam K; λ adalah konstanta kopling elektron-fonon tanpa satuan; μ* adalah pseudopotensial Coulomb efektif tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>T_c ≈ 1,14Θ_D exp[-1,04(1+λ)/(λ-μ*(1+0,62λ))]. Langkah 1: hitung penyebut λ-μ*(1+0,62λ) dan pembilang 1,04(1+λ). Langkah 2: hitung eksponensial rasio negatif tersebut, lalu kalikan hasilnya dengan 1,14Θ_D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Θ_D = 300 K, λ = 0,50, dan μ* = 0,10, penyebutnya 0,50 - 0,10(1,31) = 0,369 dan eksponennya -1,56/0,369 = -4,2276; maka T_c ≈ 342 exp(-4,2276) ≈ 5,0 K. Latihan: jika semua parameter sama tetapi Θ_D = 200 K, berapa T_c? (Jawaban: sekitar 3,3 K.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas perhitungan struktur pita semikonduktor atau teori superkonduktivitas di luar pendekatan BCS lemah yang dinyatakan.</p>
  <h4>Keterkaitan</h4><p>Subbab 18B menerapkan dasar konsep dari 18A dan mengantar pembaca ke kesiapan riset pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kenaikan Θ_D saja selalu menaikkan T_c tanpa mempertimbangkan perubahan λ dan μ* merupakan kekeliruan karena ketiga parameter masuk dalam model.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa kesiapan menuju riset eksperimen/simulasi zat padat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun pemeriksaan minimum atas besaran, satuan, asumsi, dan keterbandingan data transport fonon sebelum riset dimulai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan hubungan kinetik sederhana untuk memeriksa konsistensi satuan dan memperkirakan konduktivitas termal kisi.</p>
  <h4>Poin bahasan</h4><p>Model kinetik isotropik menaksir konduktivitas termal kisi dari kapasitas panas per volume, kecepatan fonon rata-rata, dan lintasan bebas rata-rata. Sebelum membandingkan hasil eksperimen dan simulasi, pembaca perlu memastikan bahwa ketiga besaran itu merujuk pada suhu dan kondisi sampel yang sama. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>κ adalah konduktivitas termal dalam W m^-1 K^-1; C_V,vol adalah kapasitas panas per volume dalam J m^-3 K^-1; v adalah kecepatan fonon rata-rata dalam m s^-1; l adalah lintasan bebas rata-rata dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>κ = (1/3)C_V,vol v l. Langkah 1: kalikan C_V,vol dengan v dan l dalam satuan SI. Langkah 2: bagi hasil perkalian itu dengan tiga dan periksa bahwa satuannya W m^-1 K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika C_V,vol = 2,0 × 10^6 J m^-3 K^-1, v = 5,0 × 10^3 m s^-1, dan l = 1,0 × 10^-8 m, maka κ = (1/3)(2,0 × 10^6)(5,0 × 10^3)(1,0 × 10^-8) = 33,3 W m^-1 K^-1. Latihan: berapa κ jika l menjadi 2,0 × 10^-8 m dan besaran lain tetap? (Jawaban: 66,7 W m^-1 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas prosedur operasi instrumen, protokol fabrikasi sampel, atau pemrograman simulasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Subbab 18C menggunakan konsep 18A dan 18B sebagai prasyarat, lalu menyiapkan perbandingan material pada 18D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitas panas molar langsung sebagai C_V,vol tanpa membaginya dengan volume molar membuat satuan dan nilai κ tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Latihan sintesis membandingkan dua material untuk misi antariksa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan perubahan panjang bebas silikon dan tembaga akibat rentang suhu misi sebagai latihan sintesis koefisien muai termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan panjang dua material pada rentang suhu yang sama dan mengidentifikasi material dengan perubahan panjang lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk perubahan suhu yang tidak terlalu besar, pemuaian linear dapat diperkirakan dengan koefisien muai linear yang dianggap konstan. Perbandingan ini hanya membahas perubahan panjang bebas dan tidak menentukan kelayakan komponen antariksa secara keseluruhan. (Kittel, 2005, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>ΔL adalah perubahan panjang dalam m; α adalah koefisien muai linear dalam K^-1; L_0 adalah panjang awal dalam m; ΔT adalah perubahan suhu dalam K.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔL = αL_0ΔT. Langkah 1: hitung ΔT dari suhu akhir dikurangi suhu awal. Langkah 2: kalikan α, L_0, dan ΔT untuk memperoleh ΔL.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L_0 = 0,100 m dan ΔT = 200 K, silikon dengan α = 2,6 × 10^-6 K^-1 berubah panjang sebesar 2,6 × 10^-6 × 0,100 × 200 = 5,2 × 10^-5 m atau 52 μm; tembaga dengan α = 16,5 × 10^-6 K^-1 berubah sebesar 3,30 × 10^-4 m atau 330 μm. Jadi, dalam asumsi ini silikon mengalami perubahan panjang lebih kecil. Latihan: berapa perubahan panjang silikon jika L_0 = 0,200 m pada ΔT yang sama? (Jawaban: 104 μm.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas retak termal, tegangan termal, atau desain sambungan dalam mekanika padat Teknik Mesin.</p>
  <h4>Keterkaitan</h4><p>Subbab 18D menerapkan konsep 18A sampai 18C dan menyediakan hasil perbandingan untuk refleksi pada 18E.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan perubahan panjang dua material tanpa menyamakan panjang awal dan rentang suhu menghasilkan kesimpulan yang tidak terkontrol.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi cakupan Buku 11 sampai Buku 13</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum hubungan antara fonon, kapasitas panas, muai termal, dan anharmonisitas sebagai refleksi penutup rangkaian Buku 11 sampai Buku 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien muai volumetrik dari parameter Grüneisen dalam pendekatan isotropik dan menyatakan asumsi modelnya.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan Grüneisen, anharmonisitas menghubungkan perubahan energi vibrasi terhadap volume dengan respons muai termal. Bentuk hubungan sederhana ini bergantung pada penggunaan kapasitas panas per volume dan modulus bulk isotermal pada keadaan yang sama. (Ashcroft &amp; Mermin, 1976, Ch. 25)</p>
  <h4>Definisi &amp; notasi</h4><p>α_V adalah koefisien muai volumetrik dalam K^-1; γ adalah parameter Grüneisen tanpa satuan; C_V,vol adalah kapasitas panas per volume dalam J m^-3 K^-1; K_T adalah modulus bulk isotermal dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4><p>α_V = γC_V,vol/K_T. Langkah 1: kalikan γ dengan C_V,vol. Langkah 2: bagi hasilnya dengan K_T dan pastikan satuannya K^-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan γ = 1,2, C_V,vol = 2,0 × 10^6 J m^-3 K^-1, dan K_T = 1,0 × 10^11 Pa, diperoleh α_V = (1,2 × 2,0 × 10^6)/(1,0 × 10^11) = 2,4 × 10^-5 K^-1. Latihan: jika γ naik menjadi 1,5 dan besaran lain tetap, berapa α_V? (Jawaban: 3,0 × 10^-5 K^-1.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas perhitungan lengkap persamaan keadaan atau pemodelan anharmonisitas tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Subbab 18E menutup rangkaian setelah 18A sampai 18D dengan menghubungkan kembali fonon, sifat termal, dan pemuaian.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kapasitas panas molar dalam J mol^-1 K^-1 ke persamaan tanpa konversi menjadi kapasitas panas per volume menyebabkan ketidakcocokan satuan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Kittel, C. (2005). Introduction to Solid State Physics (8th ed.). John Wiley &amp; Sons. ISBN 978-0-471-41526-8.</li>
<li>Ashcroft, N. W., &amp; Mermin, N. D. (1976). Solid State Physics. Saunders College Publishing. ISBN 0-03-083993-9.</li>
<li>Simon, S. H. (2013). The Oxford Solid State Basics. Oxford University Press. ISBN 978-0-19-968077-1.</li>
</ul>