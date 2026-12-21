<h1>Transformasi Variabel Acak Kontinu</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas transformasi variabel acak kontinu satu dan dua peubah: metode fungsi distribusi kumulatif (CDF), metode substitusi densitas (perubahan peubah), transformasi monoton naik dan turun, pemetaan dua dimensi dan peubah bantu, determinan Jacobian, transformasi linier dan Normal baku, konvolusi jumlah dan selisih, transformasi hasil kali dan nisbah, serta validasi simulasi dasar. Sebaran kontinu dasar dan distribusi bersama menjadi milik Buku 12–13; statistik urutan menjadi milik Buku 14; fungsi pembangkit momen (MGF) menjadi milik Buku 16; ketidaksetaraan dan teorema batas menjadi milik Rumpun 04; sedangkan teori matriks sebagai struktur menjadi milik cabang Aljabar.</p>

<p><strong>Prasyarat Pembaca:</strong> Pemahaman PDF, CDF, ekspektasi, dan ragam kontinu (Buku 12–13) serta kalkulus multivariat dasar (turunan parsial, determinan 2x2, dan integral lipat dua).</p>

<h2>Daftar Bab Buku 15</h2>
<ol>
  <li>Bab 1: Gagasan transformasi peubah (5 subbab)</li>
  <li>Bab 2: Metode fungsi kumulatif (5 subbab)</li>
  <li>Bab 3: Metode substitusi densitas (5 subbab)</li>
  <li>Bab 4: Transformasi naik dan turun (5 subbab)</li>
  <li>Bab 5: Transformasi dua peubah (5 subbab)</li>
  <li>Bab 6: Jacobian determinan (5 subbab)</li>
  <li>Bab 7: Transformasi linear (5 subbab)</li>
  <li>Bab 8: Transformasi ke bentuk normal baku (5 subbab)</li>
  <li>Bab 9: Transformasi hasil jumlah (5 subbab)</li>
  <li>Bab 10: Transformasi hasil kali dan nisbah (5 subbab)</li>
  <li>Bab 11: Tabel transformasi umum (5 subbab)</li>
  <li>Bab 12: Kesalahan umum transformasi (5 subbab)</li>
  <li>Bab 13: Latihan satu peubah (5 subbab)</li>
  <li>Bab 14: Latihan dua peubah (5 subbab)</li>
  <li>Bab 15: Soal cerita skala pengukuran alat (5 subbab)</li>
  <li>Bab 16: Menaksir densitas hasil (5 subbab)</li>
  <li>Bab 17: Transformasi dan simulasi (5 subbab)</li>
  <li>Bab 18: Kajian kasus konversi satuan pengukuran (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan transformasi peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep variabel acak turunan Y = g(X), perbedaan mendasar transformasi diskrit dan kontinu, serta pentingnya memetakan daerah dukungan (support) secara tepat sebelum menghitung densitas.</p>
  <details>
  <summary><h3>A. Motivasi mengubah variabel acak melalui fungsi terukur</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa besaran turunan seperti energi kinetik, logaritma, atau selisih waktu memerlukan sebaran baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi fungsi Y = g(X) dan menjelaskan mengapa densitas Y tidak cukup diperoleh dengan substitusi langsung f_X(g^{-1}(y)).</p>
  <h4>Poin bahasan</h4><p>Contoh fisis perubahan skala dan fungsi nonlinier; efek peregangan/penyempitan interval oleh g; perbedaan peluang titik (nol) versus kepadatan peluang; pentingnya kekekalan peluang total.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X adalah variabel acak kontinu pada R dengan PDF f_X dan g: R ke R terukur Borel, maka Y = g(X) adalah variabel acak baru yang sebarannya ditentukan oleh P(Y dalam A) = P(X dalam g^{-1}(A)) [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi: (1) tuliskan peubah asal X beserta PDF dan dukungannya; (2) nyatakan rumus Y = g(X); (3) periksa apakah g satu-ke-satu atau banyak-ke-satu pada dukungan X; (4) pilih metode CDF atau substitusi densitas [S1, Sec. 5.7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila X ~ U(0, 2) menyatakan sisi persegi, maka luas Y = X^2 tidak seragam pada (0, 4) karena interval kecil dekat 0 meregang lebih lambat dari dekat 2. Diperoleh P(Y ≤ 1) = P(X ≤ 1) = 1/2, sedangkan P(1 &lt; Y ≤ 4) = 1/2 meski panjang selang 3 kali lebih besar. Latihan: bila X ~ U(0, 1) dan Y = 3X, tentukan P(Y ≤ 1,5) (hasil: 0,5).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi transformasi kontinu satu peubah. Sebaran dasar X (Uniform, Normal, Eksponensial, Gamma) merujuk Buku 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep PDF dan CDF variabel acak kontinu dari Buku 12 menuju metode formal CDF di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira PDF dari Y = 2X adalah f_X(y/2) tanpa memperhitungkan faktor peregangan 1/2.</p>
  </details>
  <details>
  <summary><h3>B. Pemetaan daerah dukungan (support) dari X ke Y</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas nilai baru yang mungkin bagi Y = g(X) agar PDF yang diturunkan tidak memiliki domain keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan himpunan dukungan S_X ke S_Y = g(S_X) untuk fungsi monoton, kuadratik, dan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Definisi dukungan S_X = {x: f_X(x) &gt; 0}; citra interval oleh fungsi monoton naik/turun; penanganan nilai ekstrem dalam interval terbuka/tertutup; akibat salah batas dukungan pada integral normalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dukungan variabel acak Y adalah S_Y = {y: ada x dalam S_X dengan g(x) = y} sehingga f_Y(y) = 0 untuk y di luar S_Y [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan: (1) uji kemonotonan g pada S_X; (2) bila monoton, cukup evaluasi nilai g di kedua ujung S_X (atau limit); (3) bila tidak monoton, pecah S_X di titik stasioner lalu gabungkan citra tiap subselang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X ~ N(0, 1) dengan S_X = (-tak hingga, tak hingga) dan Y = e^X, maka S_Y = (0, tak hingga). Jika X ~ U(-1, 2) dan Y = X^2, titik stasioner x = 0 membagi S_X menjadi (-1, 0] dan [0, 2], sehingga S_Y = [0, 4] (bukan [1, 4]). Latihan: tentukan S_Y untuk X ~ U(0, pi) dan Y = sin(X) (hasil: [0, 1]).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk fungsi kontinu sepotong-sepotong pada R; transformasi dua dimensi dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Prasyarat wajib sebelum menerapkan metode CDF (Bab 2) dan Jacobian satu dimensi (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Hanya memasukkan ujung interval X = -1 dan X = 2 ke Y = X^2 sehingga kehilangan rentang [0, 1).</p>
  </details>
  <details>
  <summary><h3>C. Kekekalan massa peluang pada peregangan dan kompresi interval</h3></summary>
  <p><strong>Catatan:</strong> Memahami makna geometris faktor skala |dx/dy| sebagai koreksi panjang interval agar luas di bawah kurva tetap sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara geometris mengapa pelebaran interval menurunkan tinggi PDF dan penyempitan menaikkannya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan luas P(a ≤ X ≤ a+dx) dan P(g(a) ≤ Y ≤ g(a)+dy); hubungan dy ≈ |g'(x)| dx; ilustrasi persegi panjang tipis; kasus nilai turunan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk interval sangat kecil dx di sekitar x, kekekalan peluang menuntut f_Y(y) |dy| ≈ f_X(x) |dx|, sehingga f_Y(y) = f_X(x) |dx/dy| [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat: jika g(x) membuat selang dua kali lebih lebar (|g'(x)| = 2), maka tinggi kepadatan peluang harus dibagi dua (|dx/dy| = 1/2) agar luas total tetap 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(0, 1) memiliki tinggi f_X(x) = 1. Jika Y = 5X, dukungan melebar menjadi (0, 5), sehingga tinggi PDF turun menjadi 1/5 = 0,20. Jika Z = 0,25X, dukungan menyempit menjadi (0, 0,25), sehingga tinggi PDF naik menjadi 4. Latihan: bila X ~ U(0, 1) dan Y = 2X + 3, tentukan dukungan dan tinggi PDF Y ((3, 5), tinggi 0,5).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rigorus dengan teorema nilai rata-rata dan aturan rantai kalkulus diberikan di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju rumus substitusi densitas (Bab 3A) dan determinan Jacobian (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menuliskan faktor skala sebagai |dy/dx| alih-alih |dx/dy|, sehingga integral PDF tidak sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan transformasi variabel diskrit versus kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan aturan penjumlahan PMF berlaku dan kapan faktor Jacobian wajib digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prosedur transformasi PMF (tanpa Jacobian) dari prosedur transformasi PDF (dengan Jacobian).</p>
  <h4>Poin bahasan</h4><p>Kasus diskrit: p_Y(y) = jumlah_{x: g(x)=y} p_X(x); kasus kontinu: menyertakan |dx/dy|; kasus campuran saat g berupa fungsi tangga (misalnya floor atau indikator).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada peubah diskrit tidak ada faktor turunan karena massa peluang terletak pada titik tunggal, sedangkan pada peubah kontinu massa tersebar sebagai kepadatan per satuan panjang [S3, Sec. 4.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pilih: (1) jika X diskrit, jumlahkan seluruh p_X(x) yang memetakan ke y; (2) jika X kontinu dan g terdiferensialkan sepotong-sepotong, gunakan CDF atau Jacobian; (3) jika g konstan pada suatu selang, Y memiliki massa atomik pada nilai tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh campuran: X ~ Eksponensial(1) dan Y = max(X - 1, 0). Pada y = 0 terdapat massa titik P(Y = 0) = P(X ≤ 1) = 1 - e^{-1} ≈ 0,6321, sedangkan untuk y &gt; 0 berlaku f_Y(y) = e^{-(y+1)}. Latihan: hitung P(Y &gt; 0) (hasil: e^{-1} ≈ 0,3679).</p>
  <h4>Batas Cakupan</h4><p>Transformasi diskrit murni tidak dibahas mendalam karena berada di cakupan Rumpun 02 (Buku 07).</p>
  <h4>Keterkaitan</h4><p>Mencegah salah penerapan rumus kalkulus Bab 3 pada variabel diskrit atau transformasi terpotong.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan p_X(g^{-1}(y)) dengan |dx/dy| pada variabel acak diskrit.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria pemilihan metode: CDF, Jacobian, atau konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta keputusan untuk memilih teknik paling singkat dan bebas galat pada setiap soal transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih metode yang tepat berdasarkan dimensi peubah, kemonotonan g, dan ada tidaknya pemotongan (censoring).</p>
  <h4>Poin bahasan</h4><p>Metode CDF (paling umum, aman untuk non-monoton dan batas terpotong); metode substitusi densitas (cepat untuk g monoton mulus); Jacobian 2D (transformasi bersama); konvolusi (khusus jumlah bebas).</p>
  <h4>Definisi &amp; notasi</h4><p>Metode CDF bekerja pada semua transformasi terukur, sedangkan metode substitusi densitas mensyaratkan g monoton sepotong-sepotong dan terdiferensialkan kontinu (C^1) [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan 4 aturan: (1) g non-monoton atau terpotong -&gt; CDF; (2) g monoton 1D mulus -&gt; substitusi densitas; (3) (X,Y) -&gt; (U,V) -&gt; Jacobian 2D; (4) X+Y bebas -&gt; konvolusi (atau MGF di Buku 16).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Y = X^2 dengan X ~ N(0, 1), CDF langsung memberi F_Y(y) = P(-akar(y) ≤ X ≤ akar(y)). Untuk Y = 3X + 4, substitusi linier selesai satu baris. Untuk U = X/Y dengan X, Y kontinu positif, Jacobian 2D atau CDF dua variabel digunakan. Latihan: tentukan metode tercepat untuk Y = min(X, 2) (metode CDF).</p>
  <h4>Batas Cakupan</h4><p>Metode fungsi pembangkit momen (MGF) untuk jumlah bebas hanya dirujuk sebagai jembatan ke Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan keseluruhan isi Bab 2 sampai Bab 10 buku ini.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus Jacobian satu-ke-satu pada fungsi kuadratik atau fungsi terpotong tanpa memecah domain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Metode fungsi kumulatif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode paling universal untuk mencari sebaran Y = g(X) melalui penurunan CDF F_Y(y) = P(g(X) ≤ y) lalu mendiferensialkannya menjadi PDF f_Y(y).</p>
  <details>
  <summary><h3>A. Empat langkah baku metode fungsi distribusi kumulatif</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur sistematis dari pertidaksamaan peristiwa hingga turunan CDF menjadi PDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan keempat langkah metode CDF secara berurutan dan rapi.</p>
  <h4>Poin bahasan</h4><p>Langkah 1: tentukan dukungan S_Y; Langkah 2: tulis F_Y(y) = P(g(X) ≤ y) untuk y dalam S_Y; Langkah 3: selesaikan pertidaksamaan ke dalam X lalu hitung memakai F_X; Langkah 4: turunkan f_Y(y) = dF_Y(y)/dy.</p>
  <h4>Definisi &amp; notasi</h4><p>CDF dari Y didefinisikan sebagai F_Y(y) = P(Y ≤ y) = P(g(X) ≤ y). Bila F_Y terdiferensialkan sepotong-sepotong, PDF-nya adalah f_Y(y) = F_Y'(y) [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Template tulis: selalu lengkapi F_Y(y) = 0 di kiri S_Y dan F_Y(y) = 1 di kanan S_Y sebelum menurunkan f_Y(y).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(0, 1) dan Y = X^3. S_Y = (0, 1). F_Y(y) = P(X^3 ≤ y) = P(X ≤ y^{1/3}) = y^{1/3}. Turunan: f_Y(y) = (1/3) y^{-2/3} untuk 0 &lt; y &lt; 1. Cek integral: [y^{1/3}]_0^1 = 1. Latihan: turunkan PDF Y = X^{1/2} untuk X ~ U(0, 1) (hasil: f_Y(y) = 2y pada (0, 1)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup integrasi fungsi distribusi diskrit murni.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan kerangka Bab 1E sebagai metode induk sebelum metode pintas Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa mendiferensialkan F_Y(y) sehingga menuliskan CDF sebagai jawaban PDF.</p>
  </details>
  <details>
  <summary><h3>B. Kasus transformasi pangkat dan kuadratik non-monoton</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF Y = X^2 dan Y = |X| ketika dukungan X mencakup bilangan negatif dan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan pertidaksamaan g(X) ≤ y yang memiliki dua akar dan menggabungkan kedua cabang CDF.</p>
  <h4>Poin bahasan</h4><p>Dekomposisi {X^2 ≤ y} menjadi {-akar(y) ≤ X ≤ akar(y)}; penerapan F_X(akar(y)) - F_X(-akar(y)); penyederhanaan saat f_X simetris di sekitar 0; contoh khusus X ~ N(0,1) menuju chi-kuadrat(1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk y &gt; 0, P(X^2 ≤ y) = F_X(akar(y)) - F_X(-akar(y)), sehingga diferensiasi aturan rantai memberi f_Y(y) = [f_X(akar(y)) + f_X(-akar(y))] / (2 akar(y)) [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pastikan hati-hati pada tanda minus saat menurunkan -F_X(-akar(y)): hasilnya positif +f_X(-akar(y))/(2 akar(y)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(-1, 2) dan Y = X^2. Pada 0 &lt; y &lt; 1: F_Y(y) = P(-akar(y) ≤ X ≤ akar(y)) = 2 akar(y) / 3, maka f_Y(y) = 1 / (3 akar(y)). Pada 1 ≤ y &lt; 4: F_Y(y) = (akar(y) + 1)/3, maka f_Y(y) = 1 / (6 akar(y)). Cek integral: 2/3 + (2-1)/3 = 1. Latihan: turunkan f_Y(y) untuk X ~ N(0, 1) dan Y = X^2 (distribusi chi-kuadrat derajat bebas 1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh keluarga chi-kuadrat umum dan Gamma berada di Buku 12 dan Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh unggulan mengapa metode CDF lebih aman daripada Jacobian satu-ke-satu.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan cabang negatif -akar(y) saat X memiliki dukungan di kedua sisi nol.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi nilai mutlak dan fungsi trigonometri sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menangani fungsi periodik atau terlipat seperti Y = |X - c| dan Y = sin(X) pada interval terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memecah himpunan pra-citra dari fungsi terlipat menggunakan metode CDF.</p>
  <h4>Poin bahasan</h4><p>Pelipatan domain pada |X - c|; cabang invers ganda arcsin pada (0, pi); penjumlahan peluang interval saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi banyak-ke-satu, peristiwa {g(X) ≤ y} berupa gabungan beberapa interval saling lepas pada S_X [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: sketsa grafik y = g(x) pada S_X, tarik garis mendatar pada tinggi y, baca semua selang x yang berada di bawah garis, lalu jumlahkan F_X di selang-selang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(0, pi) dan Y = sin(X). Untuk 0 &lt; y &lt; 1, sin(x) ≤ y terjadi pada [0, arcsin y] gabung [pi - arcsin y, pi]. Maka F_Y(y) = (2/pi) arcsin(y). Turunan: f_Y(y) = 2 / (pi akar(1 - y^2)) untuk 0 &lt; y &lt; 1 (sebaran arcsine). Cek: (2/pi)(pi/2) = 1. Latihan: cari PDF Y = |X| untuk X ~ U(-2, 2) (hasil: U(0, 2)).</p>
  <h4>Batas Cakupan</h4><p>Hanya dibatasi pada satu periode trigonometri; penjumlahan tak hingga interval periodik dibahas di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Memperluas strategi Bab 2B pada fungsi selain polinomial.</p>
  <h4>Kesalahan umum</h4><p>Menulis F_Y(y) = arcsin(y)/pi saja tanpa memperhitungkan simetri cabang kedua [pi - arcsin y, pi].</p>
  </details>
  <details>
  <summary><h3>D. Transformasi integral peluang (Probability Integral Transform)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema fundamental bahwa U = F_X(X) bersebaran Uniform(0, 1) untuk sebaran kontinu ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan memanfaatkan PIT serta inversnya X = F_X^{-1}(U) untuk membangkitkan sampel sebaran kontinu.</p>
  <h4>Poin bahasan</h4><p>Bukti P(F_X(X) ≤ u) = u untuk 0 &lt; u &lt; 1; teorema invers (universality of the Uniform); aplikasi pada Eksponensial dan Weibull; kaitan dengan simulasi Bab 17.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X kontinu dengan CDF F_X naik ketat, maka U = F_X(X) ~ U(0, 1). Sebaliknya jika U ~ U(0, 1), maka F_X^{-1}(U) memiliki CDF F_X [S2, Sec. 5.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus pembangkitan invers: selesaikan F_X(x) = u terhadap x untuk memperoleh x = F_X^{-1}(u).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Eksponensial(lambda) memiliki F_X(x) = 1 - e^{-lambda x}. Menyamakan dengan u memberi 1 - e^{-lambda x} = u sehingga X = -(1/lambda) ln(1 - u). Karena 1 - U juga ~ U(0, 1), cukup pakai X = -(1/lambda) ln(U). Latihan: turunkan transformasi invers untuk f_X(x) = 2x pada (0, 1) (hasil: X = akar(U)).</p>
  <h4>Batas Cakupan</h4><p>Penerapan algoritma komputasi dan uji keacakan PRNG dibahas di cabang Ilmu Komputer dan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Salah satu hasil terpenting Bab 2 yang menjadi fondasi pembangkitan data acak di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 (log) alih-alih logaritma natural (ln) pada invers distribusi eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan transformasi terpotong dan fungsi sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan CDF ketika Y = g(X) menghasilkan massa titik (atom) di batas pemotongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memisahkan bagian diskrit (lompatan CDF) dan bagian kontinu (turunan CDF) dengan benar.</p>
  <h4>Poin bahasan</h4><p>Contoh Y = min(X, c) dan Y = max(X, c); deteksi lompatan CDF pada titik batas c; verifikasi total massa atom + integral bagian kontinu = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika F_Y memiliki lompatan sebesar p = F_Y(c) - F_Y(c^-) di titik c, maka P(Y = c) = p [S3, Sec. 4.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tulis F_Y(y) secara terpisah untuk y &lt; c, y = c, dan y &gt; c. Hanya diferensialkan pada daerah terbuka tempat F_Y mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Eksponensial(0,5) dan Y = min(X, 2). Untuk y &lt; 0: F_Y(y)=0. Untuk 0 ≤ y &lt; 2: F_Y(y) = 1 - e^{-0,5y} sehingga f_Y(y) = 0,5 e^{-0,5y}. Untuk y ≥ 2: F_Y(y) = 1, sehingga ada massa atom P(Y = 2) = 1 - (1 - e^{-1}) = e^{-1} ≈ 0,3679. Cek total: (1 - e^{-1}) + e^{-1} = 1. Latihan: tentukan CDF dari Y = max(X, 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis data tersensor statistika (survival analysis lanjut).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kasus Bab 1D dengan perhitungan formal CDF penuh.</p>
  <h4>Kesalahan umum</h4><p>Mendiferensialkan seluruh F_Y(y) lalu mengabaikan massa atom P(Y = 2) = e^{-1} sehingga luas total kurang dari 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Metode substitusi densitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode substitusi densitas (change of variables) satu dimensi untuk fungsi monoton mulus serta perluasannya ke fungsi banyak-ke-satu yang terpecah menjadi cabang-cabang monoton.</p>
  <details>
  <summary><h3>A. Teorema perubahan peubah satu dimensi (monoton mulus)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus f_Y(y) = f_X(g^{-1}(y)) |d/dy g^{-1}(y)| langsung dari aturan rantai pada CDF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan teorema substitusi densitas secara cepat untuk fungsi satu-ke-satu terdiferensialkan kontinu.</p>
  <h4>Poin bahasan</h4><p>Syarat kemonotonan ketat dan keterdiferensialkan C^1; bukti memakai diferensiasi F_X(g^{-1}(y)) untuk naik dan 1 - F_X(g^{-1}(y)) untuk turun; peran tanda mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X kontinu pada dukungan S_X dan g: S_X ke S_Y monoton ketat serta g^{-1} terdiferensialkan kontinu, maka f_Y(y) = f_X(g^{-1}(y)) |dg^{-1}(y)/dy| untuk y dalam S_Y [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 4 tahap: (1) tentukan S_Y; (2) balik fungsi y = g(x) menjadi x = h(y); (3) hitung |h'(y)|; (4) substitusikan ke f_X(h(y)) |h'(y)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Eksponensial(2) (f_X(x) = 2e^{-2x}, x &gt; 0) dan Y = akar(X). Dukungan S_Y = (0, tak hingga). Invers x = y^2, sehingga |dx/dy| = 2y. Maka f_Y(y) = 2e^{-2y^2} (2y) = 4y e^{-2y^2} untuk y &gt; 0 (sebaran Rayleigh). Cek integral: [-e^{-2y^2}]_0^{tak hingga} = 1. Latihan: cari PDF Y = 1/X jika X ~ U(1, 2) (hasil: 1/y^2 pada (1/2, 1)).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci perbedaan tanda positif/negatif antara naik dan turun didalami di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Merupakan bentuk ringkas dari metode CDF Bab 2A dan pendahuluan bagi Jacobian multivariat Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil nilai mutlak dari turunan dx/dy pada fungsi monoton turun sehingga menghasilkan PDF negatif.</p>
  </details>
  <details>
  <summary><h3>B. Substitusi untuk fungsi banyak-ke-satu (penjumlahan cabang)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus perubahan peubah menjadi penjumlahan atas seluruh pra-citra g^{-1}(y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempartisi domain X menjadi cabang-cabang monoton dan menjumlahkan kontribusi densitas tiap cabang.</p>
  <h4>Poin bahasan</h4><p>Partisi S_X = gabungan A_i di mana g pada tiap A_i monoton ketat; penulisan rumus jumlah f_Y(y) = jumlah f_X(h_i(y)) |h_i'(y)|; syarat tiap cabang memiliki dukungan S_{Y,i} masing-masing.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk g yang dapat dipecah menjadi k cabang monoton ketat g_i: A_i ke S_{Y,i}, PDF dari Y adalah jumlah_{i=1}^k f_X(g_i^{-1}(y)) |dg_i^{-1}(y)/dy| I_{S_{Y,i}}(y) [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) cari titik ekstrem g; (2) pecah S_X menjadi interval monoton A_1, ..., A_k; (3) cari citra S_{Y,i} dan invers h_i(y) tiap cabang; (4) jumlahkan hanya cabang yang memuat y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(-2, 1) dan Y = X^2. Pecah A_1 = (-2, 0] (citra [0, 4), h_1 = -akar(y)) dan A_2 = [0, 1) (citra [0, 1), h_2 = +akar(y)). Keduanya memiliki |h_i'(y)| = 1/(2 akar(y)). Untuk 0 &lt; y &lt; 1 (2 cabang aktif): f_Y(y) = 2 x (1/3) x 1/(2 akar(y)) = 1/(3 akar(y)). Untuk 1 ≤ y &lt; 4 (1 cabang aktif): f_Y(y) = 1/(6 akar(y)). Latihan: cocokkan hasil dengan integral total (2/3 + 1/3 = 1).</p>
  <h4>Batas Cakupan</h4><p>Menghindari titik ekstrem tunggal dengan Jacobian 0 karena titik tunggal berpeluang nol.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 2B dengan efisiensi rumus Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan kedua cabang di seluruh domain [0, 4) padahal cabang positif tidak mencapai (1, 4).</p>
  </details>
  <details>
  <summary><h3>C. Transformasi eksponensial dan sebaran Lognormal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF sebaran Lognormal dari transformasi Y = e^X dengan X ~ N(mu, sigma^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bentuk PDF Lognormal dan menjelaskan hubungan parameternya dengan Normal asal.</p>
  <h4>Poin bahasan</h4><p>Pemetaan (-tak hingga, tak hingga) ke (0, tak hingga); invers x = ln y dan |dx/dy| = 1/y; interpretasi parameter mu dan sigma sebagai skala log; verifikasi batas nilai saat y menuju 0+.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ~ N(mu, sigma^2) maka Y = e^X mengikuti sebaran Lognormal(mu, sigma^2) dengan PDF f_Y(y) = [1 / (y sigma akar(2 pi))] exp(-(ln y - mu)^2 / (2 sigma^2)) untuk y &gt; 0 [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) S_Y = (0, tak hingga); (2) x = ln y; (3) |dx/dy| = 1/y; (4) substitusikan ke f_X(ln y) / y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila X ~ N(0, 1), maka Y = e^X memiliki median e^0 = 1 (bukan rataan e^{0,5} ≈ 1,6487). Pada y = 1, f_Y(1) = 1 / akar(2 pi) ≈ 0,3989. Latihan: cari PDF Z = ln(W) bila W ~ Pareto(x_m=1, alpha=2) (hasil: Eksponensial(2)).</p>
  <h4>Batas Cakupan</h4><p>Momen tingkat tinggi Lognormal dibahas lewat MGF Normal di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 3A pada dua sebaran kontinu terpenting dari Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira rataan Lognormal adalah e^{mu}; nilai benarnya adalah e^{mu + sigma^2/2}.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi logaritmik dan hubungan Eksponensial-Beta</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sebaran peubah Y = -ln(X) dari Uniform dan Y = e^{-X} dari Eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan keterkaitan antara keluarga Uniform, Eksponensial, dan Beta melalui transformasi log/eksponensial.</p>
  <h4>Poin bahasan</h4><p>Y = -ln(U) untuk U ~ U(0,1) menghasilkan Eksponensial(1); Z = e^{-X} untuk X ~ Eksponensial(lambda) menghasilkan Beta(lambda, 1); penggunaan tanda mutlak pada invers monoton turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi logaritmik mengubah perkalian menjadi penjumlahan, sedangkan eksponensial memetakan (0, tak hingga) ke (0, 1) [S2, Sec. 8.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk U ~ U(0, 1) dan Y = -ln(U)/lambda: invers u = e^{-lambda y}, |du/dy| = lambda e^{-lambda y}, sehingga f_Y(y) = lambda e^{-lambda y} untuk y &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X ~ Eksponensial(3) dan Z = e^{-X}, maka S_Z = (0, 1), invers x = -ln z, |dx/dz| = 1/z. Diperoleh f_Z(z) = 3 e^{3 ln z} (1/z) = 3 z^2 untuk 0 &lt; z &lt; 1 (Beta(3, 1)). Cek integral: [z^3]_0^1 = 1. Latihan: tentukan PDF Z = e^{-X} jika X ~ Eksponensial(1) (hasil: U(0, 1)).</p>
  <h4>Batas Cakupan</h4><p>Hubungan penuh Beta-Gamma dua peubah dibahas di Buku 12 dan Buku 15 Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan transformasi monoton turun Bab 3A dengan sebaran Beta.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghilangkan tanda minus pada hasil turunan du/dy = -lambda e^{-lambda y}.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi daya Box-Cox dan stabilisasi skala positif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan substitusi densitas pada transformasi daya Y = (X^lambda - 1)/lambda untuk data positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor Jacobian transformasi Box-Cox dan memeriksa limitnya saat lambda menuju 0.</p>
  <h4>Poin bahasan</h4><p>Rumus g_lambda(x) untuk lambda ≠ 0; limit menuju ln(x) saat lambda -&gt; 0; invers x = (lambda y + 1)^{1/lambda}; Jacobian |dx/dy| = (lambda y + 1)^{1/lambda - 1} = x^{1-lambda}.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi Box-Cox adalah keluarga transformasi daya monoton naik kontinu pada (0, tak hingga) yang berparameter tunggal lambda [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung |dy/dx| = x^{lambda - 1}, sehingga |dx/dy| = x^{1 - lambda}. Nyatakan kembali dalam y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(0, 1) dan lambda = 1/2 sehingga Y = 2(akar(X) - 1) pada (-2, 0). Invers x = (y/2 + 1)^2, |dx/dy| = y/2 + 1. Maka f_Y(y) = y/2 + 1 untuk -2 &lt; y &lt; 0. Cek integral: 1/2 x 2 x 1 = 1. Latihan: periksa Jacobian untuk lambda = 1 (konstan 1) dan lambda -&gt; 0 (1/x).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan lambda optimum berbasis likelihood data lapangan merupakan cakupan cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan fungsi daya Bab 2A dan logaritma Bab 3D dalam satu keluarga parametrik.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalisasi dukungan baru S_Y sehingga salah menetapkan batas bawah y &gt; -1/lambda untuk lambda &gt; 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Transformasi naik dan turun</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami dampak tanda turunan g'(x) terhadap urutan ujung interval dukungan, bentuk CDF, dan rumus densitas untuk fungsi monoton naik maupun monoton turun.</p>
  <details>
  <summary><h3>A. Pembuktian rumus densitas untuk fungsi monoton naik ketat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan F_Y(y) = F_X(g^{-1}(y)) ketika g'(x) &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan aturan perubahan peubah tanpa kehilangan arah ketaksamaan.</p>
  <h4>Poin bahasan</h4><p>Sifat pelestarian urutan a &lt; b menyiratkan g(a) &lt; g(b); ujung bawah S_X menjadi ujung bawah S_Y; turunan positif tanpa tanda minus.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g naik ketat pada (a, b), maka citranya adalah (g(a), g(b)) dan {g(X) ≤ y} setara dengan {X ≤ g^{-1}(y)} [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>F_Y(y) = F_X(h(y)) sehingga f_Y(y) = f_X(h(y)) h'(y), dengan h'(y) &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(1, 3) dan Y = 2X + 5 (naik ketat). Ujung dukungan menjadi (7, 11). h(y) = (y-5)/2, h'(y) = 1/2. f_Y(y) = (1/2)(1/2) = 1/4 pada (7, 11). Latihan: lakukan hal serupa untuk Y = e^{2X} dengan X ~ U(0, 1) (f_Y(y) = 1/(2y) pada (1, e^2)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus fungsi datar (konstan) pada subselang.</p>
  <h4>Keterkaitan</h4><p>Mengkhususkan pembuktian Bab 3A untuk kasus g' &gt; 0.</p>
  <h4>Kesalahan umum</h4><p>Menulis g(a) dan g(b) tetap benar tetapi lupa menerapkan faktor h'(y) pada densitas.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian rumus densitas untuk fungsi monoton turun ketat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan F_Y(y) = 1 - F_X(g^{-1}(y)) ketika g'(x) &lt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membalik arah ketaksamaan dan ujung interval secara tepat saat g monoton turun.</p>
  <h4>Poin bahasan</h4><p>Pembalikan urutan a &lt; b menyiratkan g(a) &gt; g(b); ujung atas S_X menjadi ujung bawah S_Y; turunan -f_X(h(y)) h'(y) bernilai positif karena h'(y) &lt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g turun ketat pada (a, b), maka citranya adalah (g(b), g(a)) dan {g(X) ≤ y} setara dengan {X ≥ g^{-1}(y)} [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>F_Y(y) = 1 - F_X(h(y)) sehingga f_Y(y) = -f_X(h(y)) h'(y) = f_X(h(y)) |h'(y)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(2, 5) dan Y = 10 - 2X (turun ketat). Ujung baru: g(5)=0 sampai g(2)=6, jadi S_Y = (0, 6). h(y) = (10-y)/2, h'(y) = -1/2. f_Y(y) = -(1/3)(-1/2) = 1/6 pada (0, 6). Latihan: untuk X ~ U(1, 4) dan Y = 1/X, tentukan S_Y dan f_Y(y) ((1/4, 1), f_Y(y) = 1/(3y^2)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi non-monoton pada bab ini.</p>
  <h4>Keterkaitan</h4><p>Pasangan komplementer dari Bab 4A untuk memastikan tanda positif PDF.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas dukungan sebagai (6, 0) atau membiarkan tanda minus -1/6 sebagai nilai PDF.</p>
  </details>
  <details>
  <summary><h3>C. Uji kemonotonan menggunakan turunan pertama g'(x)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi titik kritis sebelum memilih rumus satu cabang atau banyak cabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memecah domain S_X dengan benar berdasarkan tanda g'(x).</p>
  <h4>Poin bahasan</h4><p>Penyelesaian g'(x) = 0; pemeriksaan tanda g' di kiri dan kanan titik kritis; contoh fungsi kubik monoton (x^3) versus non-monoton (x^3 - 3x).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kontinu g naik ketat pada interval tempat g'(x) &gt; 0 dan turun ketat pada interval tempat g'(x) &lt; 0 [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah [S5, Sec. 2.1]: (1) hitung g'(x); (2) cari akar g'(x) = 0 dalam S_X; (3) uji tanda di tiap subselang; (4) pisahkan menjadi subselang monoton.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: g(x) = x^3 memiliki g'(x) = 3x^2 ≥ 0 sehingga tetap naik ketat di seluruh R meski g'(0) = 0. Sebaliknya g(x) = x^3 - 3x memiliki g'(x) = 3(x^2 - 1) sehingga titik kritis x = -1 dan x = 1 memecah R menjadi tiga interval monoton. Latihan: uji kemonotonan g(x) = x + 1/x pada S_X = (0, tak hingga) (titik minimum di x = 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas titik belok fungsi orde tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat keamanan wajib sebelum menerapkan Bab 3A vs Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai rumus satu cabang pada g(x) = x^2 - 4x pada S_X = (0, 5) karena lupa mengecek titik minimum x = 2.</p>
  </details>
  <details>
  <summary><h3>D. Singularitas kepadatan di titik dengan turunan g'(x) = 0</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa PDF f_Y(y) bisa menuju tak hingga di suatu titik namun integralnya tetap konvergen ke 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahwa PDF boleh melebihi 1 bahkan tak terbatas di titik tunggal selama integralnya berhingga.</p>
  <h4>Poin bahasan</h4><p>Contoh Y = X^2 dari U(-1, 1) yang menghasilkan f_Y(y) = 1/(2 akar(y)) -&gt; tak hingga saat y -&gt; 0+; contoh Y = X^3 dari U(-1, 1); verifikasi konvergensi integral tak wajar.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan peluang f_Y(y) hanya disyaratkan nonnegatif dan berintegral 1; f_Y(y) tidak dibatasi di atas oleh angka 1 [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji integral tak wajar: hitung limit_{eps -&gt; 0+} integral_{eps}^b f_Y(y) dy. Bila limit = 1, PDF sah sepenuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(-1, 1) dan Y = X^2. f_Y(y) = 1/(2 akar(y)) untuk 0 &lt; y &lt; 1. Pada y = 0,01, nilai PDF = 5 (&gt; 1). Pada y -&gt; 0+, f_Y -&gt; tak hingga. Namun integral_{eps}^1 1/(2 akar(y)) dy = 1 - akar(eps) -&gt; 1. Latihan: cek integral f_Y(y) = (1/3)y^{-2/3} pada (0, 1) untuk Y = X^3 dari U(0, 1) (hasil: 1).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis fungsi terukur Lebesgue umum.</p>
  <h4>Keterkaitan</h4><p>Menghapus miskonsepsi umum bahwa PDF harus selalu kurang dari 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil PDF salah hanya karena nilai f_Y(0,01) = 5 melebihi 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan komparatif pasangan fungsi naik dan turun</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil PDF dari transformasi berlawanan arah pada peubah asal yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi secara langsung kesamaan pola dan perbedaan dukungan antara transformasi naik dan turun.</p>
  <h4>Poin bahasan</h4><p>Contoh X ~ Eksponensial(1) dengan Y = 2X + 1 (naik) vs Z = e^{-2X} (turun); perbandingan ujung batas, tanda invers, dan integral.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap transformasi satu-ke-satu mulus menjaga P(g(a) ≤ Y ≤ g(b)) = P(a ≤ X ≤ b) dengan urutan batas disesuaikan arah kemonotonan [S4, Sec. 4.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi numerik: pilih satu titik tengah m di S_X, lalu bandingkan P(X ≤ m) dengan P(Y ≤ g(m)) (naik) atau P(Y ≥ g(m)) (turun).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Eksponensial(1), m = ln 2 (F_X(m) = 0,5). Untuk Y = 2X + 1 (naik), g(m) = 1 + 2 ln 2 dan F_Y(y) = 1 - e^{-(y-1)/2}, memberi F_Y(g(m)) = 0,5. Untuk Z = e^{-2X} (turun), g(m) = 1/4 dan f_Z(z) = 0,5 z^{-1/2} pada (0,1), memberi F_Z(1/4) = akar(1/4) = 0,5 = P(Z ≤ 1/4) = P(X ≥ ln 2). Latihan: uji kesamaan titik m = 1 untuk Z = 1/(1+X).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk peubah satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan 1D monoton sebelum naik ke dua peubah di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menguji titik median dengan P(Z ≤ g(m)) = F_X(m) pada fungsi turun padahal seharusnya 1 - F_X(m).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Transformasi dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengangkat konsep transformasi dari satu peubah ke pasangan (X, Y) menuju (U, V), menekankan pentingnya pemetaan daerah dukungan dua dimensi dan penggunaan peubah bantu.</p>
  <details>
  <summary><h3>A. Konsep pemetaan daerah dua dimensi dari (x,y) ke (u,v)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana fungsi vektor T(x, y) = (g_1(x,y), g_2(x,y)) memetakan daerah D_{XY} ke D_{UV}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan dan menentukan batas pertidaksamaan daerah dukungan baru D_{UV}.</p>
  <h4>Poin bahasan</h4><p>Pemetaan garis batas kuadran dan segitiga; penulisan invers x = h_1(u, v), y = h_2(u, v); pemeriksaan bijeksi (satu-ke-satu dan pada) antara D_{XY} dan D_{UV}.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi bivariat T: D_{XY} ke D_{UV} memetakan setiap pasangan (x, y) menjadi pasangan (u, v) dengan fungsi invers h(u, v) = (h_1(u,v), h_2(u,v)) [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemetaan batas: ubah tiap pertidaksamaan batas dalam (x, y) menjadi pertidaksamaan dalam (u, v) memakai substitusi x = h_1(u,v) dan y = h_2(u,v).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika x &gt; 0, y &gt; 0, serta U = X + Y dan V = X / (X + Y), maka inversnya x = uv dan y = u(1 - v). Syarat x &gt; 0 dan y &gt; 0 menjadi uv &gt; 0 dan u(1 - v) &gt; 0, sehingga dukungan baru adalah u &gt; 0 dan 0 &lt; v &lt; 1 (daerah persegi panjang tak terbatas). Latihan: petakan 0 &lt; x &lt; 1, 0 &lt; y &lt; 1 oleh U = X + Y, V = X - Y.</p>
  <h4>Batas Cakupan</h4><p>Hanya menangani transformasi dua dimensi; perluasan ke n dimensi berada pada teori statistika lanjut.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan distribusi bersama kontinu dari Buku 13 menuju alat determinan Jacobian di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan batas u dan v seolah terpisah persegi panjang padahal batas v bergantung pada u (misalnya 0 &lt; v &lt; u).</p>
  </details>
  <details>
  <summary><h3>B. Teknik peubah bantu (auxiliary variable) untuk satu target</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan peubah pendamping V (sering V = X atau V = Y) ketika hanya PDF dari satu fungsi U = g_1(X, Y) yang dicari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih peubah bantu V yang sederhana lalu memarjinalkan V untuk memperoleh f_U(u).</p>
  <h4>Poin bahasan</h4><p>Pilihan standar V = X atau V = Y; pencarian joint PDF f_{U,V}(u, v); pengintegralan v pada irisan daerah D_{UV} untuk nilai u tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika hanya U = g_1(X, Y) yang diminta, kita memilih V = g_2(X, Y) sehingga T = (g_1, g_2) bijektif, menghitung f_{U,V}, lalu f_U(u) = integral f_{U,V}(u, v) dv [S1, Sec. 6.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih V sederhana agar invers mudah; (2) hitung Jacobian dan f_{U,V}(u, v); (3) tentukan batas v sebagai fungsi dari u; (4) integralkan terhadap v.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mencari U = X/Y dari dua peubah positif, pilih V = Y sehingga x = uv, y = v. Syarat x &gt; 0, y &gt; 0 memberi u &gt; 0, v &gt; 0. Setelah Jacobian diperoleh (Bab 6), integralkan v dari 0 sampai tak hingga. Latihan: pilih peubah bantu terbaik untuk U = X + Y (V = X atau V = Y) dan U = XY (V = Y).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail Jacobian dan contoh penuh nisbah/produk diselesaikan pada Bab 6 dan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Strategi jembatan antara transformasi 2D dan penentuan PDF marginal dari Buku 13.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan v pada batas tetap (0, tak hingga) tanpa memeriksa batas irisan terhadap u.</p>
  </details>
  <details>
  <summary><h3>C. Koordinat polar untuk pasangan variabel Normal standar</h3></summary>
  <p><strong>Catatan:</strong> Mendemonstrasikan transformasi (X, Y) ke (R, Theta) sebagai fondasi pembangkitan Normal Box-Muller.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan sebaran jari-jari kuadrat R^2 ~ Eksponensial(1/2) dan sudut Theta ~ U(0, 2 pi) dari dua Normal standar bebas.</p>
  <h4>Poin bahasan</h4><p>Invers x = r cos theta, y = r sin theta; determinan Jacobian r; pemfaktoran f_{R,Theta}(r, theta); pembuktian independensi R dan Theta.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X, Y i.i.d. N(0, 1), maka dalam koordinat polar R = akar(X^2 + Y^2) dan Theta = sudut dalam [0, 2 pi), keduanya saling bebas [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi: f_{R,Theta}(r, theta) = (1/(2 pi)) e^{-r^2/2} r = [1/(2 pi)] x [r e^{-r^2/2}] untuk r &gt; 0, 0 ≤ theta &lt; 2 pi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Theta ~ U(0, 2 pi) dan R bersebaran Rayleigh(1). Transformasi lanjut S = R^2 memberi f_S(s) = (1/2) e^{-s/2} (chi-kuadrat derajat bebas 2). Latihan: hitung P(X^2 + Y^2 ≤ 2 ln 2) = 1 - e^{-ln 2} = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi algoritma pembangkitan acak Box-Muller dituntaskan pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik paling terkenal dalam transformasi dua dimensi kontinu.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor Jacobian r saat berpindah dari koordinat Kartesius ke polar.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi banyak-ke-satu pada dua peubah</h3></summary>
  <p><strong>Catatan:</strong> Menangani pemetaan 2D yang melipat dua atau lebih titik (x, y) ke satu titik (u, v) yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memecah D_{XY} menjadi wilayah-wilayah bijektif lalu menjumlahkan kontribusi tiap invers.</p>
  <h4>Poin bahasan</h4><p>Contoh pemetaan (X, Y) ke (X^2, Y) dan (X + Y, XY); pemeriksaan banyaknya akar invers; penjumlahan mutlak Jacobian tiap cabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika T memiliki m cabang invers bijektif h^{(1)}, ..., h^{(m)}, maka f_{U,V}(u, v) = jumlah_{k=1}^m f_{X,Y}(h^{(k)}(u,v)) |J_k(u,v)| [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: (1) pecah domain asal D_{XY} menjadi k bagian tanpa tumpang tindih; (2) pastikan T satu-ke-satu pada tiap bagian; (3) hitung |J_k| per bagian dan jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk U = X^2, V = Y dari X, Y i.i.d. N(0, 1), terdapat dua cabang invers (+akar(u), v) dan (-akar(u), v), masing-masing dengan |J| = 1/(2 akar(u)). Penjumlahan dua cabang identik memberi faktor 2, sehingga f_{U,V}(u, v) = [1/(akar(2 pi u)) e^{-u/2}] x [1/akar(2 pi) e^{-v^2/2}]. Latihan: sebutkan dua invers untuk U = X + Y dan V = XY (akar-akar kuadrat t^2 - ut + v = 0).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi non-terdiferensialkan pada kurva berdimensi 1.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung dari Bab 3B ke dua dimensi.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil satu cabang invers saat mencari (X+Y, XY) sehingga hasil integral PDF menjadi setengah dari 1.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan integrabilitas dan marginalisasi balik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan PDF bersama f_{U,V}(u, v) yang diturunkan sah dan cocok dengan uji peluang titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi f_{U,V}(u, v) lewat uji nonnegatif dan integral ganda sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Uji integral lipat dua pada D_{UV}; pemeriksaan batas f_U dan f_V; uji numerik satu daerah kotak sederhana terhadap (X, Y).</p>
  <h4>Definisi &amp; notasi</h4><p>PDF bersama hasil transformasi sah apabila f_{U,V}(u,v) ≥ 0 di seluruh R^2 dan integral ganda atas D_{UV} tepat 1 [S3, Sec. 4.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit: integralkan f_{U,V} terhadap v lalu terhadap u. Bila sulit, uji sekurang-kurangnya independensi faktor dan jumlah masing-masing faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (dari Bab 5A): bila X ~ Gamma(2, 1) dan Y ~ Gamma(3, 1) bebas, maka U = X+Y ~ Gamma(5, 1) dan V = X/(X+Y) ~ Beta(2, 3) bebas. Cek total: integral Gamma = 1 dan integral Beta = 1 sehingga integral gabungan = 1. Latihan: pastikan nilai f_{U,V} selalu ≥ 0 untuk semua u &gt; 0, 0 &lt; v &lt; 1.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap teorema Beta-Gamma diberikan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Disiplin audit sebelum masuk ke perhitungan determinan Jacobian formal di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melakukan integrasi ganda tanpa mengganti urutan batas ketika batas v bergantung pada u.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Jacobian determinan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi, perhitungan, sifat aljabar, serta arti geometris determinan Jacobian untuk transformasi dua peubah kontinu.</p>
  <details>
  <summary><h3>A. Definisi matriks Jacobian dan determinan invers</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks turunan parsial 2x2 dan menghitung determinannya untuk dipakai dalam rumus densitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung determinan Jacobian J = det[d(x,y)/d(u,v)] dengan urutan indeks yang benar.</p>
  <h4>Poin bahasan</h4><p>Susunan baris (x, y) dan kolom (u, v); rumus determinan ad - bc; penggunaan tanda mutlak |J|; perbedaan J invers vs J maju.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks Jacobian transformasi invers x = h_1(u,v), y = h_2(u,v) adalah [[dx/du, dx/dv], [dy/du, dy/dv]], dengan determinan J = (dx/du)(dy/dv) - (dx/dv)(dy/du) [S1, Sec. 6.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus densitas bersama: f_{U,V}(u, v) = f_{X,Y}(h_1(u,v), h_2(u,v)) |det[d(x,y)/d(u,v)]|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk U = X + Y, V = X - Y, inversnya adalah x = (u+v)/2 dan y = (u-v)/2. Matriks Jacobian = [[1/2, 1/2], [1/2, -1/2]], sehingga J = -1/4 - 1/4 = -1/2 dan |J| = 1/2. Latihan: hitung |J| untuk invers x = uv, y = u(1 - v) (hasil: |J| = u untuk u &gt; 0).</p>
  <h4>Batas Cakupan</h4><p>Teori umum determinan matriks n x n merujuk cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Alat hitung inti bagi seluruh Bab 5, 7, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara mengalikan dengan |det d(x,y)/d(u,v)| dan |det d(u,v)/d(x,y)|.</p>
  </details>
  <details>
  <summary><h3>B. Identitas kebalikan Jacobian maju versus Jacobian invers</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan hubungan |d(x,y)/d(u,v)| = 1 / |d(u,v)/d(x,y)| ketika fungsi invers sulit diturunkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Jacobian dari turunan maju g_1, g_2 lalu membaliknya menjadi 1/|det J_maju|.</p>
  <h4>Poin bahasan</h4><p>Teorema fungsi invers kalkulus peubah banyak; pembuktian det(A^{-1}) = 1/det(A); syarat det J_maju ≠ 0; efisiensi pada transformasi nonlinier.</p>
  <h4>Definisi &amp; notasi</h4><p>Apabila matriks Jacobian maju J_maju = d(u,v)/d(x,y) tak singular, maka determinan Jacobian invers tepat sama dengan 1 / det(J_maju) [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: hitung det[[du/dx, du/dy], [dv/dx, dv/dy]], ambil kebalikan dan nilai mutlak, lalu nyatakan hasilnya dalam variabel (u, v).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk U = X/Y, V = X + Y, J_maju = [[1/y, -x/y^2], [1, 1]], sehingga det J_maju = (x+y)/y^2 = v/y^2. Karena y = v/(u+1), det J_maju = (u+1)^2/v, maka |J_invers| = v/(u+1)^2 (untuk v &gt; 0). Latihan: cek rumus tersebut terhadap perhitungan invers langsung x = uv/(u+1), y = v/(u+1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku di titik tempat determinan maju tak nol.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan perhitungan pada transformasi rasional di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah ekspresi (x, y) pada 1/|det J_maju| kembali ke variabel (u, v).</p>
  </details>
  <details>
  <summary><h3>C. Arti geometris determinan Jacobian sebagai rasio luas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan nilai |J| sebagai faktor perubahan luas elemen persegi panjang kecil du dv menjadi luas dx dy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan |J| sebagai perbandingan luas jajar genjang lokal terhadap kotak satuan.</p>
  <h4>Poin bahasan</h4><p>Pendekatan linier lokal; luas jajar genjang dari dua vektor kolom Jacobian; perbandingan dengan faktor peregangan panjang 1D Bab 1C; ilustrasi pada koordinat polar.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara geometris, luas elemen kecil di ruang (x, y) didekati oleh dA_{xy} = |det[d(x,y)/d(u,v)]| du dv [S4, Sec. 4.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kekekalan peluang lokal: f_{U,V}(u,v) du dv ≈ f_{X,Y}(x,y) dA_{xy} = f_{X,Y}(x,y) |J| du dv.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada koordinat polar, perubahan kecil dr dan dtheta membentuk elemen persegi panjang melengkung berpanjang sisi dr dan r dtheta, sehingga dA = r dr dtheta dan |J| = r. Pada transformasi linier T(x,y) = (2x, 3y), luas daerah membesar 6 kali sehingga |J_invers| = 1/6. Latihan: tafsirkan mengapa |J| = 0 menandakan pemetaan mengempis menjadi garis atau titik.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman aljabar linier geometris merujuk cabang Aljabar.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi Bab 1C dalam dimensi dua.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tanda negatif pada determinan berarti luas negatif; tanda negatif hanya berarti pembalikan orientasi.</p>
  </details>
  <details>
  <summary><h3>D. Kasus Jacobian segitiga untuk peubah bantu V = X atau V = Y</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan bentuk matriks segitiga yang membuat determinan cukup berupa hasil kali diagonal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Jacobian dalam satu langkah ketika menggunakan peubah bantu V = X atau V = Y.</p>
  <h4>Poin bahasan</h4><p>Bentuk matriks [[1, 0], [dy/du, dy/dv]] saat U = X; bentuk [[dx/du, dx/dv], [0, 1]] saat V = Y; contoh cepat untuk U = X+Y, U = XY, dan U = X/Y.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika salah satu peubah baru disalin langsung dari peubah lama (misalnya V = Y), matriks Jacobian menjadi segitiga sehingga |J| = |dx/du| [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga kasus hafalan praktis (dengan V = Y): (1) U = X+Y -&gt; |J| = 1; (2) U = XY -&gt; |J| = 1/|v|; (3) U = X/Y -&gt; |J| = |v|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk U = XY dan V = Y, x = u/v, y = v. Matriks = [[1/v, -u/v^2], [0, 1]], determinan = 1/v, sehingga |J| = 1/|v|. Latihan: verifikasi |J| = |v| untuk U = X/Y dengan V = Y.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk pilihan peubah bantu identitas.</p>
  <h4>Keterkaitan</h4><p>Menjadi jalan pintas utama bagi Bab 9 (jumlah) dan Bab 10 (kali dan nisbah).</p>
  <h4>Kesalahan umum</h4><p>Menulis |J| = 1/v tanpa tanda mutlak saat v dapat bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Jacobian pada transformasi linier multivariat umum</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi |J| untuk transformasi vektor u = A x + b dengan matriks bujur sangkar A tak singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan rumus f_U(u) = f_X(A^{-1}(u - b)) / |det(A)| untuk dimensi dua dan tiga.</p>
  <h4>Poin bahasan</h4><p>Invers x = A^{-1}(u - b); determinan konstan 1/|det(A)|; aplikasi pada pasangan variabel Normal berkorelasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk transformasi afin U = A X + b dengan matriks n x n tak singular A, berlaku f_U(u) = f_X(A^{-1}(u - b)) |det(A)|^{-1} [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) periksa det(A) ≠ 0; (2) hitung A^{-1}; (3) bagi f_X(A^{-1}(u-b)) dengan |det(A)|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika A = [[1, 1], [1, -1]] dan b = (0, 0), maka det(A) = -2 sehingga |det(A)|^{-1} = 1/2, cocok dengan Bab 6A. Jika A = [[2, 1], [1, 3]], det(A) = 5 sehingga faktornya 1/5. Latihan: cari faktor Jacobian untuk transformasi U = 3X - Y, V = X + 2Y (det = 7, faktor 1/7).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan distribusi Normal multivariat lengkap dibahas pada Buku 13 dan Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menyatukan transformasi linier 1D (Bab 7) dan 2D (Bab 6A).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan densitas dengan |det(A)| alih-alih membaginya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transformasi linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan diri pada transformasi afin Y = aX + b satu peubah, efeknya pada lokasi dan skala, serta sifat ketertutupan keluarga sebaran lokasi-skala.</p>
  <details>
  <summary><h3>A. Rumus PDF dan CDF untuk transformasi afin Y = aX + b</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan f_Y(y) = (1/|a|) f_X((y - b)/a) untuk konstanta a ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memeriksa PDF hasil geseran dan penskalaan linier untuk nilai a positif maupun negatif.</p>
  <h4>Poin bahasan</h4><p>Kasus a &gt; 0 (F_Y(y) = F_X((y-b)/a)); kasus a &lt; 0 (F_Y(y) = 1 - F_X((y-b)/a)); penyatuan dengan nilai mutlak |a|; dukungan baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ≠ 0 dan b real, Y = aX + b memiliki PDF f_Y(y) = (1/|a|) f_X((y - b)/a) [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan a ≠ 0; (2) geser dan skalakan batas dukungan; (3) ganti x dengan (y-b)/a; (4) bagi dengan |a|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(0, 1) dan Y = -3X + 4. Dukungan baru: dari -3(1)+4 = 1 sampai -3(0)+4 = 4, yaitu (1, 4). PDF: f_Y(y) = (1/|-3|) x 1 = 1/3 pada (1, 4). Latihan: jika X ~ Eksponensial(2) dan Y = 5X + 1, tentukan S_Y dan f_Y(y) (y &gt; 1, f_Y(y) = (2/5) e^{-2(y-1)/5}).</p>
  <h4>Batas Cakupan</h4><p>Kasus degenerat a = 0 menghasilkan variabel konstan Y = b (tidak memiliki PDF kontinu).</p>
  <h4>Keterkaitan</h4><p>Kasus khusus paling sering digunakan dari Bab 3A dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan a negatif sehingga menghasilkan PDF bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Efek perubahan lokasi b dan skala a pada rataan dan ragam</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan transformasi afin dengan pergeseran pusat dan peregangan sebaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung E[Y], Var(Y), dan SD(Y) langsung dari E[X] dan Var(X) tanpa mengintegralkan ulang.</p>
  <h4>Poin bahasan</h4><p>Sifat E[aX + b] = a E[X] + b; sifat Var(aX + b) = a^2 Var(X); simpangan baku SD(Y) = |a| SD(X); invariansi kemencengan saat a &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter b disebut parameter lokasi (menggeser grafik ke kanan/kiri), sedangkan |a| disebut parameter skala (melebarkan/menyempitkan grafik) [S3, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>E[Y] = a E[X] + b; Var(Y) = a^2 Var(X); SD(Y) = |a| SD(X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suhu dalam Celsius X memiliki rataan 25 dan simpangan baku 4. Konversi ke Fahrenheit Y = 1,8X + 32 memberi E[Y] = 1,8(25) + 32 = 77 dan SD(Y) = 1,8(4) = 7,2 (Var = 51,84). Latihan: jika Z = -2X + 10, tentukan E[Z] dan SD(Z) (-40 dan 8).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian linieritas ekspektasi dari Buku 12.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan standarisasi ke Normal baku pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan konstanta b ke dalam ragam atau lupa mengkuadratkan a saat menghitung Var(aX + b).</p>
  </details>
  <details>
  <summary><h3>C. Ketertutupan keluarga Uniform, Eksponensial, dan Gamma terhadap skala</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa keluarga sebaran mana yang tetap berada dalam keluarga yang sama setelah transformasi afin atau skala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan parameter baru pada Uniform(c, d), Eksponensial(lambda), dan Gamma(alpha, beta).</p>
  <h4>Poin bahasan</h4><p>Uniform tetap tertutup terhadap aX+b; Eksponensial dan Gamma tertutup terhadap skala positif cX namun tidak terhadap geseran b ≠ 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Suatu keluarga sebaran tertutup terhadap skala positif jika X dalam keluarga menyiratkan cX (c &gt; 0) tetap berada di keluarga yang sama [S2, Sec. 8.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan parameter: (1) X ~ U(p, q) -&gt; aX+b ~ U(min, max); (2) X ~ Exp(lambda) -&gt; cX ~ Exp(lambda/c) (c &gt; 0); (3) X ~ Gamma(alpha, beta) -&gt; cX ~ Gamma(alpha, beta/c) (rate).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Exp(0,5) (rataan 2 jam). Jika waktu diubah ke menit Y = 60X, maka Y ~ Exp(0,5/60) = Exp(1/120) (rataan 120 menit). Latihan: bila X ~ Gamma(3, 2) (rate 2) dan Y = 4X, tentukan parameter Y (Gamma(3, 0,5)).</p>
  <h4>Batas Cakupan</h4><p>Ketertutupan keluarga Normal dikhususkan di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis konversi satuan di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan laju lambda dengan c (menulis Exp(c lambda)) alih-alih membaginya dengan c.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi afin pada kuantil dan median sebaran</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana persentil ke-p berubah saat peubah mengalami transformasi linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung median dan kuantil baru langsung dari kuantil asal dengan memperhatikan tanda a.</p>
  <h4>Poin bahasan</h4><p>Kasus a &gt; 0: Q_Y(p) = a Q_X(p) + b; kasus a &lt; 0: Q_Y(p) = a Q_X(1-p) + b; contoh pada rentang antarkuartil IQR(Y) = |a| IQR(X).</p>
  <h4>Definisi &amp; notasi</h4><p>Kuantil ke-p adalah nilai q_p sehingga F(q_p) = p [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a &gt; 0, Q_Y(p) = a Q_X(p) + b. Untuk a &lt; 0, urutan persentil terbalik menjadi Q_Y(p) = a Q_X(1 - p) + b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X memiliki Q1 = 10, Median = 15, Q3 = 22 (IQR = 12). Untuk Y = -2X + 100, Q1_Y = -2(22)+100 = 56, Median_Y = -2(15)+100 = 70, Q3_Y = -2(10)+100 = 80 (IQR = 24). Latihan: cek bahwa IQR(Y) = |-2| x 12 = 24.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi kuantil sampel dari data.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7B dengan metrik posisi dan sebaran tahan pencilan.</p>
  <h4>Kesalahan umum</h4><p>Mengira Q1(Y) = a Q1(X) + b tetap benar meski a negatif.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi umum Z = (X - mu) / sigma untuk sembarang sebaran</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa transformasi afin menghasilkan rataan 0 dan ragam 1 pada sebaran apa pun, bukan hanya Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan standarisasi pada peubah Uniform atau Eksponensial serta menafsirkan bentuk PDF-nya.</p>
  <h4>Poin bahasan</h4><p>Invers x = mu + sigma z; |dx/dz| = sigma; bukti E[Z] = 0 dan Var(Z) = 1; pentingnya mencatat bahwa bentuk sebaran tidak berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Standarisasi adalah transformasi afin dengan a = 1/sigma dan b = -mu/sigma yang selalu menghasilkan E[Z] = 0 dan Var(Z) = 1 [S3, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_Z(z) = sigma f_X(mu + sigma z) pada dukungan yang telah digeser dan diskalakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Exp(1) memiliki mu = 1, sigma = 1. Maka Z = X - 1 memiliki PDF f_Z(z) = e^{-(z+1)} untuk z &gt; -1 (tetap miring kanan, bukan Normal). Latihan: standarisasi X ~ U(2, 6) (mu=4, sigma=2/akar(3)) dan tentukan batas dukungan Z (-akar(3) sampai +akar(3)).</p>
  <h4>Batas Cakupan</h4><p>Kekhususan Normal baku dibahas penuh di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung konseptual langsung ke Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap standarisasi Z = (X - mu)/sigma otomatis mengubah sebaran apa pun menjadi Normal baku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Transformasi ke bentuk normal baku</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat invariansi keluarga Normal terhadap transformasi afin dan menggunakan Z = (X - mu)/sigma untuk menghitung peluang dan kuantil.</p>
  <details>
  <summary><h3>A. Bukti ketertutupan Normal terhadap transformasi afin Y = aX + b</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara langsung dengan substitusi densitas bahwa Normal tetap Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa X ~ N(mu, sigma^2) menyiratkan aX + b ~ N(a mu + b, a^2 sigma^2).</p>
  <h4>Poin bahasan</h4><p>Substitusi x = (y-b)/a ke dalam eksponen; penyederhanaan (x-mu)/sigma = (y - (a mu + b))/(a sigma); penggabungan faktor 1/|a| dengan 1/sigma menjadi 1/(|a| sigma).</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga Normal bersifat tertutup terhadap seluruh transformasi afin tak degenerat (a ≠ 0) [S1, Sec. 5.7][S2, Sec. 5.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_Y(y) = [1 / (|a| sigma akar(2 pi))] exp(-[y - (a mu + b)]^2 / (2 a^2 sigma^2)), tepat sama dengan PDF N(a mu + b, a^2 sigma^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ N(10, 4) (sigma = 2) dan Y = -3X + 5. Maka Y ~ N(-25, 36) (rataan -25, simpangan baku 6). Latihan: cari parameter Z = 0,5X - 2 (N(3, 1)).</p>
  <h4>Batas Cakupan</h4><p>Jumlah dua Normal bebas dibahas di Bab 9 dan MGF di Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7A langsung pada PDF Normal dari Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis ragam Y sebagai (-3) x 4 = -12 atau 3 x 4 = 12 alih-alih (-3)^2 x 4 = 36.</p>
  </details>
  <details>
  <summary><h3>B. Standarisasi Z = (X - mu)/sigma dan pembacaan CDF Phi(z)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah perhitungan peluang sembarang N(mu, sigma^2) menjadi evaluasi Phi(z) pada N(0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi selang [c, d] pada X ke selang z-score dan menghitung peluangnya memakai tabel/nilai Phi.</p>
  <h4>Poin bahasan</h4><p>Z = (X - mu)/sigma ~ N(0, 1); sifat simetri Phi(-z) = 1 - Phi(z); konversi dua batas; aturan empiris 68-95-99,7.</p>
  <h4>Definisi &amp; notasi</h4><p>Phi(z) = P(Z ≤ z) adalah CDF Normal baku N(0, 1) [S2, Sec. 5.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>P(c ≤ X ≤ d) = Phi((d - mu)/sigma) - Phi((c - mu)/sigma).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ N(50, 16) (sigma = 4). P(42 ≤ X ≤ 58) = Phi(2) - Phi(-2) = 0,9772 - 0,0228 = 0,9544 (≈ 95,4%). Latihan: hitung P(X &gt; 54) (1 - Phi(1) ≈ 0,1587).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup tabel lengkap Normal baku atau uji kenormalan data.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 8A pada komputasi peluang sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Membagi selisih (x - mu) dengan ragam sigma^2 = 16 alih-alih simpangan baku sigma = 4.</p>
  </details>
  <details>
  <summary><h3>C. Invers transformasi X = mu + sigma Z untuk mencari kuantil</h3></summary>
  <p><strong>Catatan:</strong> Mengembalikan skor baku z_p ke skala asli X untuk menetapkan ambang batas dan toleransi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai batas x_p yang memenuhi P(X ≤ x_p) = p.</p>
  <h4>Poin bahasan</h4><p>Pemakaian kuantil z_{0,90} ≈ 1,2816, z_{0,95} ≈ 1,6449, z_{0,975} ≈ 1,9600; pencarian batas atas dan batas bawah simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Phi(z_p) = p, maka kuantil ke-p dari N(mu, sigma^2) adalah x_p = mu + sigma z_p [S3, Sec. 4.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan z_p dari peluang kumulatif p; (2) kalikan dengan sigma; (3) tambahkan mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panjang baut X ~ N(100, 0,25) mm (sigma = 0,5 mm). Batas atas untuk 95% baut adalah 100 + 0,5(1,6449) ≈ 100,82 mm. Latihan: tentukan batas bawah untuk 5% baut terpendek (≈ 99,18 mm).</p>
  <h4>Batas Cakupan</h4><p>Penerapan pada selang kepercayaan sampel dipelajari di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Kebalikan langsung dari Bab 8B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai z_{0,975} = 1,96 untuk pertanyaan satu sisi 95% yang seharusnya memakai z_{0,95} = 1,6449.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi Normal baku menjadi sebaran chi-kuadrat(1)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF chi-kuadrat dengan 1 derajat bebas dari Y = Z^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghubungkan nilai kuadrat deviasi standar dengan fungsi densitas Gamma(1/2, 1/2).</p>
  <h4>Poin bahasan</h4><p>Penurunan lewat Bab 2B dengan dua cabang +-akar(y); pengenalan konstanta Gamma(1/2) = akar(pi); hubungan P(chi^2_1 ≤ c^2) = 2 Phi(c) - 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika Z ~ N(0, 1), maka Y = Z^2 mengikuti distribusi chi-kuadrat dengan 1 derajat bebas, PDF f_Y(y) = [1 / akar(2 pi y)] e^{-y/2} untuk y &gt; 0 [S1, Sec. 6.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_Y(y) = [f_Z(akar(y)) + f_Z(-akar(y))] / (2 akar(y)) = [2 f_Z(akar(y))] / (2 akar(y)) = [1/akar(2 pi y)] e^{-y/2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang Z^2 ≤ 3,8416 (= 1,96^2) tepat sama dengan P(-1,96 ≤ Z ≤ 1,96) = 0,95. Latihan: hitung P(Z^2 &gt; 1) = 2(1 - Phi(1)) ≈ 0,3173.</p>
  <h4>Batas Cakupan</h4><p>Jumlah n chi-kuadrat independen menjadi chi-kuadrat(n) dirujuk ke Bab 9 dan Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2B dan Bab 8B menjadi distribusi penting dalam statistika.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 dari simetri sehingga menulis f_Y(y) setengah dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan transformasi Normal ke skala setengah-normal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sebaran terlipat W = |Z| (half-normal) serta membandingkannya dengan Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung PDF, rataan, dan ragam sebaran setengah-normal dari W = |Z|.</p>
  <h4>Poin bahasan</h4><p>Penurunan W = |Z| lewat CDF F_W(w) = 2 Phi(w) - 1; PDF f_W(w) = akar(2/pi) e^{-w^2/2} (w ≥ 0); rataan E[W] = akar(2/pi) ≈ 0,7979; ragam Var(W) = 1 - 2/pi ≈ 0,3634.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran setengah-normal (half-normal) adalah sebaran nilai mutlak dari Normal baku [S2, Sec. 5.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_W(w) = 2 f_Z(w) = akar(2/pi) e^{-w^2/2} untuk w ≥ 0; E[W] = integral_0^{tak hingga} w f_W(w) dw = akar(2/pi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila galat pengukuran E ~ N(0, 4) (sigma = 2), maka rata-rata galat absolut E[|E|] = 2 akar(2/pi) ≈ 1,5958 dan P(|E| ≤ 2) = 2 Phi(1) - 1 ≈ 0,6827. Latihan: hitung Var(|E|) = 4(1 - 2/pi) ≈ 1,4535.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi Normal terpotong sepihak umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8D dengan kasus nilai mutlak yang sering dipakai pada analisis galat Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis E[|Z|] = 0 karena mengira rataan nilai mutlak sama dengan rataan Z.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Transformasi hasil jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penjumlahan dua variabel acak kontinu S = X + Y melalui metode konvolusi, termasuk penentuan batas integral irisan yang ketat.</p>
  <details>
  <summary><h3>A. Rumus konvolusi dua peubah kontinu independen</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan f_S(s) = integral f_X(x) f_Y(s - x) dx dari Jacobian transformasi S = X + Y, V = X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan memakai integral konvolusi beserta sifat komutatifnya (f_X * f_Y = f_Y * f_X).</p>
  <h4>Poin bahasan</h4><p>Pemilihan peubah bantu V = X; determinan |J| = 1; marjinalisasi f_{S,V}(s, v); sifat simetri x &lt;-&gt; s - x.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua peubah kontinu independen X dan Y, PDF jumlah S = X + Y diberikan oleh konvolusi f_S(s) = integral_{-tak hingga}^{tak hingga} f_X(x) f_Y(s - x) dx [S1, Sec. 6.3][S2, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tulis syarat dukungan X dan Y dalam x dan s-x; (2) gabungkan menjadi batas integral x yang bergantung pada s; (3) integralkan f_X(x) f_Y(s - x) terhadap x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X, Y i.i.d. Eksponensial(lambda). Syarat x &gt; 0 dan s - x &gt; 0 memberi batas 0 &lt; x &lt; s. Maka f_S(s) = integral_0^s lambda e^{-lambda x} lambda e^{-lambda(s-x)} dx = lambda^2 s e^{-lambda s} untuk s &gt; 0 (Gamma(2, lambda)). Latihan: hitung f_S(1) untuk lambda = 1 (e^{-1} ≈ 0,3679).</p>
  <h4>Batas Cakupan</h4><p>Untuk jumlah peubah tidak bebas, wajib menggunakan f_{X,Y}(x, s-x) bukan perkalian marginal.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung teknik peubah bantu Bab 5B dan Jacobian segitiga Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan dari 0 sampai tak hingga alih-alih 0 sampai s untuk konvolusi dua Eksponensial.</p>
  </details>
  <details>
  <summary><h3>B. Konvolusi dua Uniform (sebaran segitiga dan trapesium)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas integral sepotong-sepotong pada penjumlahan dua sebaran berselang terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PDF jumlah dua Uniform identik maupun tidak identik tanpa salah batas integrasi.</p>
  <h4>Poin bahasan</h4><p>Dua kasus pada S = U1 + U2 dengan U_i ~ U(0, 1): 0 &lt; s ≤ 1 dan 1 &lt; s &lt; 2; pembentukan sebaran segitiga; kasus lebar berbeda menghasilkan trapesium.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah dua peubah U(0, 1) independen mengikuti sebaran segitiga (Irwin-Hall n=2) dengan puncak di s = 1 [S2, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat 0 &lt; x &lt; 1 dan 0 &lt; s - x &lt; 1 menghasilkan max(0, s-1) &lt; x &lt; min(1, s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk 0 &lt; s ≤ 1, batas x adalah (0, s) sehingga f_S(s) = s. Untuk 1 &lt; s &lt; 2, batas x adalah (s-1, 1) sehingga f_S(s) = 2 - s. Cek luas: (1/2) x 2 x 1 = 1. Latihan: cari PDF jumlah U(0, 1) + U(0, 2) (berbentuk trapesium pada (0, 3) dengan tinggi puncak 1/2 pada [1, 2]).</p>
  <h4>Batas Cakupan</h4><p>Jumlah n ≥ 3 Uniform hanya dibahas sebagai rujukan ke Buku 16 dan teorema batas pusat (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Latihan terbaik menguasai irisan batas pada integral konvolusi.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan dari 0 sampai s untuk semua s dalam (0, 2) sehingga menghasilkan f_S(s) = s yang melampaui luas 1.</p>
  </details>
  <details>
  <summary><h3>C. Konvolusi untuk selisih D = X - Y</h3></summary>
  <p><strong>Catatan:</strong> Mengubah masalah selisih menjadi konvolusi silang X + (-Y) dengan batas baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan PDF selisih dua peubah bebas seperti dua Uniform atau dua Eksponensial (Laplace).</p>
  <h4>Poin bahasan</h4><p>Rumus f_D(d) = integral f_X(x) f_Y(x - d) dx; perubahan tanda batas; munculnya sebaran Laplace dari selisih dua Eksponensial identik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua peubah bebas X dan Y, PDF selisih D = X - Y adalah f_D(d) = integral_{-tak hingga}^{tak hingga} f_X(x) f_Y(x - d) dx [S4, Sec. 4.8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: substitusi y = x - d, terapkan syarat x dalam S_X dan x - d dalam S_Y untuk batas integral x.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X, Y i.i.d. Eksponensial(lambda). Syarat x &gt; 0 dan x - d &gt; 0 memberi x &gt; max(0, d). Untuk d ≥ 0: f_D(d) = integral_d^{tak hingga} lambda^2 e^{-lambda(2x-d)} dx = (lambda/2) e^{-lambda d}. Dengan simetri untuk d &lt; 0 diperoleh f_D(d) = (lambda/2) e^{-lambda |d|} (sebaran Laplace). Latihan: hitung P(|X - Y| ≤ 1) untuk lambda = 1 (1 - e^{-1} ≈ 0,6321).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua peubah; selisih sampel rataan berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyatukan transformasi turun -Y (Bab 7A) dan konvolusi (Bab 9A).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda (x + d) alih-alih (x - d) dalam argumen f_Y.</p>
  </details>
  <details>
  <summary><h3>D. Sifat reproduksi jumlah pada Gamma dan Normal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jumlah dua peubah Gamma berlaju sama dan jumlah dua Normal bebas tetap berada pada keluarga yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan sifat aditif parameter untuk Gamma(alpha, lambda) dan Normal(mu, sigma^2).</p>
  <h4>Poin bahasan</h4><p>X ~ Gamma(a1, lambda) + Y ~ Gamma(a2, lambda) = Gamma(a1+a2, lambda); X ~ N(m1, s1^2) + Y ~ N(m2, s2^2) = N(m1+m2, s1^2+s2^2); syarat laju beta sama pada Gamma.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga Gamma (dengan laju lambda sama) dan keluarga Normal bersifat tertutup terhadap penjumlahan peubah independen [S1, Sec. 6.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Gamma(a1, lambda) + Gamma(a2, lambda), integral konvolusi memuat fungsi Beta B(a1, a2) sehingga menghasilkan konstanta normalisasi Gamma(a1+a2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: waktu layanan dua loket seri bebas X ~ Gamma(2, 1) dan Y ~ Gamma(3, 1) memiliki total T = X + Y ~ Gamma(5, 1) dengan E[T] = 5 dan Var(T) = 5. Untuk Normal: X ~ N(10, 9) dan Y ~ N(15, 16) bebas memberi X+Y ~ N(25, 25) (SD = 5). Latihan: cari sebaran X - Y dari pasangan Normal tersebut (N(-5, 25)).</p>
  <h4>Batas Cakupan</h4><p>Bukti jauh lebih ringkas memakai MGF diberikan pada Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar teori bagi soal klaim dan pengukuran Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan simpangan baku 3 + 4 = 7 alih-alih menjumlahkan ragam 9 + 16 = 25 lalu mengakarkannya menjadi 5.</p>
  </details>
  <details>
  <summary><h3>E. Konvolusi ketika X dan Y tidak saling bebas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus jumlah umum menggunakan integral densitas bersama f_{X,Y}(x, s-x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa rumus perkalian marginal f_X f_Y gagal ketika terdapat ketergantungan dan mampu beralih ke rumus umum.</p>
  <h4>Poin bahasan</h4><p>Rumus umum f_S(s) = integral f_{X,Y}(x, s-x) dx; contoh pada daerah segitiga x &gt; 0, y &gt; 0, x+y &lt; 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pasangan kontinu umum (X, Y) tidak bebas, PDF jumlah adalah f_S(s) = integral f_{X,Y}(x, s - x) dx [S3, Sec. 4.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: substitusikan y = s - x ke dalam f_{X,Y}(x, y), sesuaikan batas x agar (x, s-x) tetap di dalam dukungan D_{XY}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: f_{X,Y}(x, y) = 2 untuk 0 &lt; x, 0 &lt; y, x + y &lt; 1 (segitiga). Dukungan S = X + Y adalah (0, 1). Untuk s tetap, batas x adalah (0, s). Maka f_S(s) = integral_0^s 2 dx = 2s untuk 0 &lt; s &lt; 1. Cek integral: [s^2]_0^1 = 1. Latihan: cari PDF jumlah bila f_{X,Y}(x, y) = 2 untuk 0 &lt; x &lt; y &lt; 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya kasus dua dimensi; jumlah peubah berkorelasi multivariat dibahas lanjut di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dengan peringatan kritis terhadap asumsi independensi.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan konvolusi marginal f_X * f_Y pada pasangan yang dukungannya terikat x + y &lt; 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transformasi hasil kali dan nisbah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penurunan PDF hasil kali P = XY dan nisbah R = X/Y menggunakan Jacobian 2D serta aplikasi penting seperti sebaran F dan Cauchy.</p>
  <details>
  <summary><h3>A. Rumus umum PDF hasil kali P = XY</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan f_P(p) = integral f_{X,Y}(x, p/x) (1/|x|) dx dengan peubah bantu V = X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PDF hasil kali dua peubah kontinu positif dan memeriksa batas dukungan barunya.</p>
  <h4>Poin bahasan</h4><p>Substitusi y = p/x dan |J| = 1/|x|; pemisahan kasus x &gt; 0 dan x &lt; 0 bila domain memuat nol; contoh dua Uniform(0, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk peubah (X, Y) dengan X ≠ 0 hampir pasti, PDF hasil kali P = XY adalah f_P(p) = integral f_{X,Y}(x, p/x) (1/|x|) dx [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tuliskan syarat x dalam S_X dan p/x dalam S_Y; (2) gabungkan menjadi batas integral x; (3) integralkan f_{X,Y}(x, p/x)/|x|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X, Y i.i.d. U(0, 1). Dukungan P = XY adalah (0, 1). Syarat 0 &lt; x &lt; 1 dan 0 &lt; p/x &lt; 1 memberi batas p &lt; x &lt; 1. Maka f_P(p) = integral_p^1 (1/x) dx = -ln(p) untuk 0 &lt; p &lt; 1. Cek integral: [p - p ln p]_0^1 = 1. Latihan: hitung P(XY ≤ 0,5) (0,5 - 0,5 ln 0,5 ≈ 0,8466).</p>
  <h4>Batas Cakupan</h4><p>Hasil kali lebih dari dua peubah dianalisis dengan transformasi logaritmik (Y = jumlah ln X_i).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Jacobian segitiga Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan |x| atau salah menetapkan batas bawah x = 0 alih-alih x = p.</p>
  </details>
  <details>
  <summary><h3>B. Rumus umum PDF nisbah R = X / Y</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan f_R(r) = integral |y| f_{X,Y}(ry, y) dy dengan peubah bantu V = Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PDF nisbah dua peubah kontinu bebas dengan batas integral yang tepat.</p>
  <h4>Poin bahasan</h4><p>Substitusi x = ry dan |J| = |y|; penanganan domain positif saja versus seluruh garis real; contoh dua Uniform(0, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk peubah (X, Y) dengan Y ≠ 0 hampir pasti, PDF nisbah R = X/Y adalah f_R(r) = integral |y| f_{X,Y}(ry, y) dy [S1, Sec. 6.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tentukan S_R; (2) gunakan syarat ry dalam S_X dan y dalam S_Y untuk batas y; (3) integralkan |y| f_{X,Y}(ry, y) terhadap y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X, Y i.i.d. U(0, 1). Dukungan R = X/Y adalah (0, tak hingga). Untuk 0 &lt; r ≤ 1: batas 0 &lt; y &lt; 1, f_R(r) = integral_0^1 y dy = 1/2. Untuk r &gt; 1: syarat ry &lt; 1 memberi 0 &lt; y &lt; 1/r, f_R(r) = integral_0^{1/r} y dy = 1/(2 r^2). Cek integral: 1/2 + 1/2 = 1. Latihan: hitung P(X/Y ≤ 2) (0,5 + 0,25 = 0,75).</p>
  <h4>Batas Cakupan</h4><p>Penggunaan nilai mutlak |y| wajib diperhatikan saat Y dapat bernilai negatif.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung Bab 10A untuk kasus pembagian peubah.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 1/|y| (rumus produk) alih-alih |y| (rumus nisbah).</p>
  </details>
  <details>
  <summary><h3>C. Nisbah dua Normal standar dan sebaran Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika X, Y i.i.d. N(0, 1), maka R = X/Y mengikuti distribusi Cauchy standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PDF f_R(r) = 1 / [pi (1 + r^2)] dan mengenali ketiadaan rataannya.</p>
  <h4>Poin bahasan</h4><p>Pemecahan integral |y| pada (-tak hingga, 0) dan (0, tak hingga); substitusi u = y^2(1+r^2)/2; pengenalan ekor berat (heavy tail).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaran Cauchy standar memiliki PDF f_R(r) = 1 / [pi (1 + r^2)] untuk seluruh r real, dengan rataan dan ragam tidak terdefinisi [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_R(r) = 2 integral_0^{tak hingga} y [1/(2 pi)] e^{-y^2(1+r^2)/2} dy = 1 / [pi (1 + r^2)].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: peluang |R| ≤ 1 adalah (2/pi) arctan(1) = 1/2. Kuantil 75% adalah 1 dan 25% adalah -1. Namun integral |r| f_R(r) divergen sehingga E[|R|] = tak hingga. Latihan: hitung P(R &gt; akar(3)) (1/2 - (1/pi)(pi/3) = 1/6).</p>
  <h4>Batas Cakupan</h4><p>Teorema jumlah Cauchy dibahas lanjut menggunakan fungsi karakteristik.</p>
  <h4>Keterkaitan</h4><p>Aplikasi paling terkenal dari rumus nisbah Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap karena PDF Cauchy simetris di sekitar 0, maka nilai harapannya E[R] = 0; E[R] tidak ada.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Gamma-Beta melalui jumlah dan rasio</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema klasik bahwa U = X + Y dan V = X/(X + Y) saling bebas untuk Gamma berlaju sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan sebaran Beta(a, b) dari nisbah X/(X+Y) dua peubah Gamma independen.</p>
  <h4>Poin bahasan</h4><p>Invers x = uv, y = u(1-v); Jacobian |J| = u; pemfaktoran PDF bersama menjadi fungsi Gamma(a+b, lambda) dan Beta(a, b); identitas fungsi Beta B(a, b) = Gamma(a)Gamma(b)/Gamma(a+b).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ~ Gamma(a, lambda) dan Y ~ Gamma(b, lambda) independen, maka U = X+Y ~ Gamma(a+b, lambda) dan V = X/(X+Y) ~ Beta(a, b) saling bebas [S2, Sec. 8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi langsung memberi f_{U,V}(u,v) = [lambda^{a+b}/(Gamma(a)Gamma(b))] u^{a+b-1} e^{-lambda u} v^{a-1} (1-v)^{b-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Exp(1) = Gamma(1, 1) dan Y ~ Exp(1) = Gamma(1, 1) bebas. Maka V = X/(X+Y) ~ Beta(1, 1) = U(0, 1) dan U = X+Y ~ Gamma(2, 1), keduanya saling bebas. Latihan: tentukan distribusi V jika X ~ Gamma(2, 3) dan Y ~ Gamma(4, 3) (Beta(2, 4)).</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke distribusi Dirichlet multivariat berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 5A, Bab 6A, dan Bab 9D dalam satu teorema elegan.</p>
  <h4>Kesalahan umum</h4><p>Mengira independensi tetap berlaku meski parameter laju lambda_X ≠ lambda_Y.</p>
  </details>
  <details>
  <summary><h3>E. Nisbah dua chi-kuadrat independen dan pengantar sebaran F</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk fungsional sebaran F dari nisbah dua peubah Gamma/chi-kuadrat ternormalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan X/Y dengan sebaran F(d1, d2) melalui penskalaan derajat bebas.</p>
  <h4>Poin bahasan</h4><p>Transformasi W = X/Y = V/(1-V) dari rasio Beta; penskalaan F = (X/d1)/(Y/d2); contoh sederhana d1 = d2 = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ~ chi^2(d1) dan Y ~ chi^2(d2) independen, maka F = (X/d1)/(Y/d2) mengikuti sebaran F dengan derajat bebas (d1, d2) [S5, Sec. 5.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kasus d1 = d2 = 2: X, Y i.i.d. Exp(1/2), sehingga R = X/Y memiliki f_R(r) = 1 / (1 + r)^2 untuk r &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika X, Y i.i.d. Exp(1), maka F = X/Y memenuhi P(F ≤ 1) = 1/2 dan P(F ≤ 3) = 3/4. Latihan: verifikasi integral_0^{tak hingga} 1/(1+r)^2 dr = 1.</p>
  <h4>Batas Cakupan</h4><p>Penerapan uji ANOVA dan rasio variansi dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 10B dan Bab 10D menuju teori inferensi statistik.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi masing-masing chi-kuadrat dengan derajat bebas d1 dan d2 sebelum membentuk nisbah F.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel transformasi umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola transformasi kontinu yang paling sering dijumpai ke dalam tabel rujukan sistematis beserta dukungan, metode tercepat, dan uji cek cepatnya.</p>
  <details>
  <summary><h3>A. Tabel transformasi satu peubah dasar (linier, pangkat, log, exp)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta ringkas rumus invers, faktor |dx/dy|, dan dukungan baru untuk 6 transformasi 1D utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan tabel referensi cepat untuk memilih dan memverifikasi hasil transformasi satu peubah.</p>
  <h4>Poin bahasan</h4><p>Ringkasan: aX+b, X^2, |X|, e^X, ln(X), dan 1/X; pemetaan dukungan positif vs real; kondisi kemonotonan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel transformasi memadukan peubah asal, dukungan asal, dukungan hasil, serta faktor Jacobian |dx/dy| [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek setiap baris tabel dengan rumus |dx/dy| dan pastikan nilai integrasi PDF di atas dukungan baru tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: Y = 1/X pada X &gt; 0 memberi S_Y = (0, tak hingga), h(y) = 1/y, |dx/dy| = 1/y^2. Jika X ~ U(1, 3), f_Y(y) = 1/(2 y^2) pada (1/3, 1). Cek: [-1/(2y)]_{1/3}^1 = -1/2 + 3/2 = 1. Latihan: susun baris lengkap untuk Y = ln(X) pada X &gt; 0 (h(y) = e^y, |dx/dy| = e^y, S_Y = R).</p>
  <h4>Batas Cakupan</h4><p>Hanya rujukan praktis; penurunan lengkap masing-masing ada di Bab 2 sampai Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjadi ringkasan siap pakai bagi soal latihan Bab 13 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus satu cabang dari tabel ke dukungan yang memuat titik balik 0.</p>
  </details>
  <details>
  <summary><h3>B. Tabel keterkaitan keluarga sebaran kontinu lewat transformasi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana satu sebaran kontinu berpindah ke keluarga lain (Uniform -&gt; Exp -&gt; Gamma -&gt; Beta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali transformasi jembatan di antara enam keluarga sebaran kontinu baku.</p>
  <h4>Poin bahasan</h4><p>U -&gt; -ln(U) ~ Exp(1); Exp -&gt; sum ~ Gamma; Normal -&gt; Z^2 ~ chi^2(1); Normal -&gt; e^X ~ Lognormal; Normal/Normal -&gt; Cauchy; Gamma/(Gamma+Gamma) -&gt; Beta.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta keluarga sebaran memperlihatkan relasi generatif yang menghemat waktu penurunan dari awal [S2, Sec. 8.3–8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: kenali pasangan asal dan fungsi g; cek kesamaan dengan peta keluarga; verifikasi parameter baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila U1, U2 i.i.d. U(0, 1), maka Y = -ln(U1) - ln(U2) = -ln(U1 U2) ~ Gamma(2, 1) (Erlang orde 2). Cek: P(Y &gt; 1) = P(U1 U2 &lt; e^{-1}) = 2 e^{-1}. Latihan: identifikasi sebaran dari Y = e^{2X + 1} bila X ~ N(0, 1) (Lognormal(1, 4)).</p>
  <h4>Batas Cakupan</h4><p>Relasi limit asimtotik (misalnya Gamma mendekati Normal) berada di Rumpun 04 (Buku 20).</p>
  <h4>Keterkaitan</h4><p>Merangkum keterkaitan dari Bab 2D, 3C, 3D, 8D, 9D, 10C, dan 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah dua Eksponensial berlaju berbeda menghasilkan Gamma (tidak demikian).</p>
  </details>
  <details>
  <summary><h3>C. Tabel transformasi dua peubah baku dan determinan Jacobian-nya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nilai |J| untuk pasangan transformasi (U, V) paling umum agar bebas salah hitung determinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengacu nilai Jacobian 2D beserta syarat dukungannya dengan akurat.</p>
  <h4>Poin bahasan</h4><p>Pasangan: (X+Y, Y) -&gt; 1; (X+Y, X-Y) -&gt; 1/2; (XY, Y) -&gt; 1/|v|; (X/Y, Y) -&gt; |v|; (X+Y, X/(X+Y)) -&gt; |u|; polar (R, Theta) -&gt; r.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel Jacobian menyajikan determinan invers |det d(x,y)/d(u,v)| yang langsung dikalikan dengan f_{X,Y}(x(u,v), y(u,v)) [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji satu entri matriks dengan menghitung turunan parsial bila lupa tanda atau faktor konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penggunaan: untuk U = X+Y, V = X-Y dengan X, Y i.i.d. N(0, 1), x = (u+v)/2, y = (u-v)/2, x^2+y^2 = (u^2+v^2)/2, |J| = 1/2. Diperoleh f_{U,V} = [1/(4 pi)] e^{-(u^2+v^2)/4}, menunjukkan U, V i.i.d. N(0, 2). Latihan: cek ragam U = Var(X)+Var(Y) = 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dimensi 2; kasus umum n x n merujuk Bab 6E.</p>
  <h4>Keterkaitan</h4><p>Ringkasan operasional dari Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai |J| tanpa memeriksa apakah definisi U dan V persis sama dengan baris tabel.</p>
  </details>
  <details>
  <summary><h3>D. Tabel uji cepat validitas PDF hasil transformasi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan 5 pemeriksaan baku untuk mengaudit hasil transformasi sebelum dipakai lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan cacat dukungan, faktor skala, atau normalisasi secara cepat.</p>
  <h4>Poin bahasan</h4><p>Uji 1: nonnegatif; Uji 2: luas integral = 1; Uji 3: satuan/dimensi f_Y [1/satuan Y]; Uji 4: cek 1 titik peluang CDF; Uji 5: cek rataan bila linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis dimensi pada PDF menuntut satuan f_Y(y) sama dengan kebalikan dari satuan y agar f_Y(y) dy tak berdimensi [S3, Sec. 4.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika Y = X^2 dan X dalam meter (m), maka Y dalam m^2 dan f_Y(y) harus bersatuan m^{-2}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit: pada Y = X^2 dari X ~ U(0, 2 m), f_X(x) = 1/2 m^{-1}. Hasil f_Y(y) = 1/(4 akar(y)) memiliki satuan 1/akar(m^2) = m^{-1}? Perhatikan konstanta 1/2 membawa satuan m^{-1}, sehingga (1/2) x 1/(2 akar(y)) bersatuan m^{-1} x m^{-1} = m^{-2}! Konsisten. Latihan: cek dimensi f_Y(y) untuk Y = 100X (m ke cm).</p>
  <h4>Batas Cakupan</h4><p>Analisis dimensi lengkap diterapkan kembali pada kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan audit sebelum memasuki Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek integral = 1 tanpa memeriksa kesesuaian nilai peluang pada titik tengah.</p>
  </details>
  <details>
  <summary><h3>E. Panduan menyusun lembar catatan transformasi pribadi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca mengorganisasi pola transformasi berdasarkan tipe fungsi g dan syaratnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih baris paling relevan di tabel tanpa menghafal rumus buta.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan 3 blok: 1D monoton, 1D banyak-ke-satu, dan 2D; pencatatan satu contoh kecil terhitung per rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kerja pribadi menggabungkan syarat berlakunya rumus, langkah invers, dan satu uji batas [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi tiap baris dengan 4 kolom: transformasi | syarat | rumus jadi | titik uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh entri: Y = cX (c &gt; 0) | X kontinu | f_Y(y) = (1/c)f_X(y/c) | jika X ~ U(0,1), c=2 -&gt; f_Y(1)=0,5. Latihan: lengkapi entri untuk Y = c - X (c real) dengan contoh X ~ U(0, 2) dan c = 5.</p>
  <h4>Batas Cakupan</h4><p>Catatan bersifat alat bantu belajar, bukan pengganti pembuktian Bab 2–6.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian referensi Bab 11 menuju analisis galat di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus di catatan pribadi tanpa menyertakan dukungan S_Y dan syarat tanda parameter.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum transformasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kekeliruan yang paling sering terjadi saat menurunkan densitas transformasi 1D dan 2D beserta cara mendeteksi dan memperbaikinya.</p>
  <details>
  <summary><h3>A. Lupa faktor Jacobian atau salah menulis |dy/dx|</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan substitusi naif f_Y(y) = f_X(g^{-1}(y)) dan pembalikan faktor turunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung mengenali apakah faktor Jacobian hilang atau terbalik dari uji integral dan uji dimensi.</p>
  <h4>Poin bahasan</h4><p>Contoh substitusi naif pada Y = 3X; contoh terbalik |dy/dx| pada Y = X^2; cara cek cepat dengan luas total.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi naif selalu menghasilkan integral tak sama dengan 1 kecuali |g'(x)| = 1 hampir di mana-mana [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika integral hasil transformasi bernilai K ≠ 1, periksa kembali apakah faktor |dx/dy| tertinggal atau terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ U(0, 2) (f_X = 0,5) dan Y = 4X pada (0, 8). Substitusi naif memberi f_Y = 0,5 (integral = 4 ≠ 1). Memakai |dy/dx| = 4 memberi f_Y = 2 (integral = 16 ≠ 1). Memakai |dx/dy| = 1/4 memberi f_Y = 0,125 (integral = 1, benar). Latihan: temukan galat pada jawaban f_Y(y) = 2y e^{-y^2} untuk X ~ Exp(1), Y = X^2 (seharusnya (1/(2 akar(y))) e^{-akar(y)}).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kesalahan numerik komputasi integral.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1C dan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memperbaiki hasil integral K ≠ 1 dengan sekadar membagi K tanpa mengecek rumus Jacobian.</p>
  </details>
  <details>
  <summary><h3>B. Salah memetakan dukungan S_Y dan melupakan cabang negatif</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi PDF yang bernilai positif di luar dukungan sah atau memotong separuh dukungan non-monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki kesalahan domain pada fungsi kuadratik, nilai mutlak, dan fungsi turun.</p>
  <h4>Poin bahasan</h4><p>Kasus X ~ U(-2, 3), Y = X^2; kesalahan hanya memakai ujung interval [4, 9]; kesalahan mempertahankan batas dukungan asal (0, 1) setelah skala.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap perubahan variabel wajib disertai pembaruan fungsi indikator I_{S_Y}(y) [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit: cari titik minimum dan maksimum global g(x) pada penutup S_X untuk menetapkan batas S_Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ U(-2, 3) dan Y = X^2, nilai ujung g(-2) = 4 dan g(3) = 9, tetapi minimum global adalah g(0) = 0 sehingga S_Y = [0, 9] (bukan [4, 9]). Latihan: tentukan batas dukungan tepat untuk Y = 1 - X^2 pada X ~ U(-1, 2) (hasil: [-3, 1]).</p>
  <h4>Batas Cakupan</h4><p>Hanya pada transformasi fungsi kontinu.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang disiplin Bab 1B dan Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan rumus PDF tertulis berlaku untuk semua y &gt; 0 padahal dukungan sebenarnya hanya (0, 1).</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan tanda mutlak pada Jacobian saat g monoton turun</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki PDF atau Jacobian yang bernilai negatif akibat turunan g' &lt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa tanda minus dalam turunan invers selalu dihilangkan oleh nilai mutlak.</p>
  <h4>Poin bahasan</h4><p>Contoh Y = 1/X dan Y = -2X + 3; contoh 2D U = X+Y, V = X-Y dengan det = -1/2; makna orientasi vs kepadatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai PDF harus selalu tak negatif; oleh karena itu rumus selalu menggunakan |dx/dy| dan |det J| [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila ditemukan f_Y(y) &lt; 0 di dalam S_Y, periksa tanda mutlak pada determinan atau urutan batas CDF.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada U = X+Y, V = X-Y, det J = -1/2. Jika lupa tanda mutlak, PDF menjadi negatif di seluruh bidang. Dengan |-1/2| = 1/2, PDF selalu positif. Latihan: cek tanda Jacobian untuk Y = 5 - 3X (|dx/dy| = 1/3).</p>
  <h4>Batas Cakupan</h4><p>Orientasi diferensial vektor dipelajari di kalkulus vektor, bukan peluang.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 4B dan Bab 6A.</p>
  <h4>Kesalahan umum</h4><p>Menulis -1/2 sebagai konstanta skala densitas tanpa tanda mutlak.</p>
  </details>
  <details>
  <summary><h3>D. Salah menentukan batas integral irisan pada konvolusi dan nisbah</h3></summary>
  <p><strong>Catatan:</strong> Menemukan kesalahan batas integral yang tidak bergantung pada s atau p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis dua pertidaksamaan dukungan sekaligus dan mengambil irisannya secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Kesalahan memakai batas (-tak hingga, tak hingga) pada variabel positif; lupa memecah kasus 0 &lt; s ≤ 1 vs 1 &lt; s &lt; 2 pada Uniform.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas integral konvolusi selalu merupakan irisan {x: x dalam S_X} irisan {x: s - x dalam S_Y} [S4, Sec. 4.8].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kedua pertidaksamaan dalam bentuk a ≤ x ≤ b dan c ≤ x ≤ d, lalu gunakan max(a, c) ≤ x ≤ min(b, d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ U(0, 2) dan Y ~ U(0, 3), syarat 0 &lt; x &lt; 2 dan s - 3 &lt; x &lt; s memberi max(0, s-3) &lt; x &lt; min(2, s). Ini membagi s menjadi tiga selang: (0, 2], (2, 3], dan (3, 5). Latihan: hitung nilai f_S(2,5) = (2 - 0)/6 = 1/3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua peubah bebas.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan teknis Bab 9B dan Bab 10A–10B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan batas atas tetap 2 ketika s = 1 sehingga mengintegralkan nilai negatif atau nol dari f_Y.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa lima titik pencegahan galat transformasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur kontrol mutu sebelum menulis hasil akhir transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan checklist 5 langkah pada setiap soal ujian atau pemodelan.</p>
  <h4>Poin bahasan</h4><p>1. Cek kontinu/diskrit; 2. Cek dukungan S_Y; 3. Cek kemonotonan/cabang; 4. Cek |J| dan tanda positif; 5. Cek integral total = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist lima titik menyatukan seluruh syarat teorema transformasi 1D dan 2D dalam satu prosedur ringkas [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan berurutan untuk mengaudit setiap jawaban Bab 13 dan Bab 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang siswa memperoleh f_Y(y) = -1/(2y^2) pada (1, 2). Cek titik 2 gagal (untuk Y = 1/X dari U(1,2), dukungan (1/2, 1)) dan titik 4 gagal (tanda negatif). Perbaikan: f_Y(y) = 1/y^2 pada (1/2, 1). Latihan: terapkan checklist pada kasus Y = X^2, X ~ U(-1, 1).</p>
  <h4>Batas Cakupan</h4><p>Checklist hanya memeriksa validitas matematika, bukan kecocokan model terhadap data nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian teori dan rujukan (Bab 1–12) sebelum masuk ke latihan Bab 13–18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung integral rumit sebelum memastikan dukungan S_Y benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan satu peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima rangkaian latihan satu peubah (metode CDF, substitusi monoton, banyak-ke-satu, fungsi khusus, dan evaluasi diri) dengan penyelesaian eksak.</p>
  <details>
  <summary><h3>A. Latihan metode CDF untuk transformasi pangkat dan akar</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan keempat langkah CDF pada fungsi daya sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PDF Y = X^k dan Y = X^{1/k} serta mengonfirmasi integralnya sama dengan 1.</p>
  <h4>Poin bahasan</h4><p>Contoh Y = X^2 pada U(0, 1); contoh Y = akar(X) pada f_X(x) = 2x (0 &lt; x &lt; 1); evaluasi kuantil dan peluang.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh latihan memakai prosedur CDF baku F_Y(y) = P(g(X) ≤ y) [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis S_Y, turunkan F_Y(y), diferensialkan menjadi f_Y(y), lalu integralkan f_Y(y) di atas S_Y.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: X memiliki PDF f_X(x) = 3x^2 untuk 0 &lt; x &lt; 1 (Beta(3, 1)), dan Y = X^3. Maka F_Y(y) = P(X ≤ y^{1/3}) = (y^{1/3})^3 = y, sehingga f_Y(y) = 1 pada (0, 1) (sebaran Uniform!). Latihan: cari PDF Y = akar(X) dari X ~ U(0, 4) (hasil: f_Y(y) = y/2 pada (0, 2)).</p>
  <h4>Batas Cakupan</h4><p>Hanya peubah positif satu cabang.</p>
  <h4>Keterkaitan</h4><p>Menguji keterampilan Bab 2A dan Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menulis F_Y(y) = y^{1/3} pada soal contoh karena lupa memangkatkan tiga CDF F_X(x) = x^3.</p>
  </details>
  <details>
  <summary><h3>B. Latihan substitusi densitas pada transformasi monoton turun</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan pembalikan batas dukungan dan tanda mutlak Jacobian pada fungsi menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan transformasi 1/X, -ln(X), dan 1/(1+X) dengan benar.</p>
  <h4>Poin bahasan</h4><p>Tiga soal turun klasik; pengecekan titik median untuk memastikan tidak ada salah arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi monoton turun selalu membalik urutan ujung dukungan dan memakai |dx/dy| [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f_Y(y) = f_X(h(y)) |h'(y)| dan cek F_Y(g(median X)) = 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: X ~ U(0, 1) dan Y = 1 / (1 + X). Ujung baru: (1/2, 1). Invers x = 1/y - 1, |dx/dy| = 1/y^2. Maka f_Y(y) = 1/y^2 untuk 1/2 &lt; y &lt; 1. Cek integral: [-1/y]_{1/2}^1 = -1 + 2 = 1. Latihan: cari median Y (g(0,5) = 2/3; cek integral_{1/2}^{2/3} 1/y^2 dy = 0,5).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi non-monoton.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3A dan Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan dukungan tetap (0, 1) padahal x = 1 memberi batas bawah y = 1/2.</p>
  </details>
  <details>
  <summary><h3>C. Latihan transformasi kuadratik dan nilai mutlak tak simetris</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan cabang pada domain asimetris di sekitar nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memisahkan daerah berdua-cabang dan daerah bersatu-cabang secara akurat.</p>
  <h4>Poin bahasan</h4><p>Kasus X ~ U(-1, 3) dan Y = X^2; kasus Y = |X - 1| pada X ~ U(0, 3); uji jumlah peluang kedua segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika batas kiri dan kanan memiliki jarak berbeda dari titik stasioner, PDF hasil menjadi fungsi sepotong-sepotong [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah S_Y di kuadrat nilai absolut batas yang lebih dekat ke nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: X ~ U(-1, 3) dan Y = X^2. Untuk 0 &lt; y &lt; 1 (dua cabang): f_Y(y) = 2 x (1/4) x 1/(2 akar(y)) = 1/(4 akar(y)) (luas = 1/2). Untuk 1 ≤ y &lt; 9 (satu cabang): f_Y(y) = 1/(8 akar(y)) (luas = (3-1)/4 = 1/2). Total = 1. Latihan: cari PDF Y = |X - 1| untuk X ~ U(0, 3) (f_Y = 2/3 pada (0,1), 1/3 pada [1,2)).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua cabang monoton.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan langsung Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 1/(4 akar(y)) di seluruh rentang (0, 9) sehingga luas menjadi 3/2.</p>
  </details>
  <details>
  <summary><h3>D. Latihan transformasi eksponensial, logaritma, dan normal baku</h3></summary>
  <p><strong>Catatan:</strong> Memadukan sifat ketertutupan Normal dan Lognormal pada soal kuantitatif singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan peluang pada Y = e^X dan kuantil pada Y = aX + b dengan X Normal.</p>
  <h4>Poin bahasan</h4><p>Hitung P(Y ≤ e^2) untuk X ~ N(1, 4); konversi N(mu, sigma^2) ke skor z; transformasi X = -ln(U)/lambda.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi monoton naik melestarikan peluang kuantil: P(e^X ≤ c) = P(X ≤ ln c) [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: ubah peristiwa pada Y ke dalam X memakai fungsi invers sebelum memakai Phi(z).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: X ~ N(1, 4) (sigma = 2) dan Y = e^X. Hitung P(1 ≤ Y ≤ e^3) = P(0 ≤ X ≤ 3) = Phi(1) - Phi(-0,5) ≈ 0,8413 - 0,3085 = 0,5328. Latihan: cari median dari Y (e^1 ≈ 2,7183).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung momen Lognormal (dibahas di Buku 16).</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan Bab 3C, Bab 3D, dan Bab 8B–8C.</p>
  <h4>Kesalahan umum</h4><p>Memakai ln(Y) ~ N(0, 1) secara otomatis tanpa mempertahankan mu = 1 dan sigma = 2.</p>
  </details>
  <details>
  <summary><h3>E. Kunci diagnostik dan pemeriksaan mandiri latihan 1D</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan patokan audit cepat untuk memeriksa seluruh hasil Bab 13A–13D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi hasil latihan satu peubahnya dengan minimal dua uji independen.</p>
  <h4>Poin bahasan</h4><p>Pengecekan integral, satu titik median, dan nilai ekstrem batas; identifikasi galat Bab 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jawaban transformasi 1D wajib lolos uji nonnegatif, uji normalisasi integral = 1, dan uji kesesuaian CDF pada satu titik interior [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit 3 titik untuk tiap soal yang telah dikerjakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada soal 13C (X ~ U(-1, 3), Y = X^2), uji titik y = 1: P(Y ≤ 1) = P(-1 ≤ X ≤ 1) = 2/4 = 0,5, cocok dengan integral_0^1 1/(4 akar(y)) dy = 0,5. Latihan: lakukan uji serupa pada y = 4 (hasil: 0,75).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi diri internal Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan checklist Bab 12E pada latihan satu peubah.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek akhir integral tanpa memverifikasi fungsi CDF pada satu titik dalam domain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan dua peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan Jacobian 2D, konvolusi jumlah dan selisih, serta perhitungan produk dan nisbah dari pasangan kontinu independen.</p>
  <details>
  <summary><h3>A. Latihan transformasi linier dua peubah dengan Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF bersama (U, V) dari transformasi linier (X, Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung determinan invers, memetakan batas segitiga/persegi, dan menentukan marginal U dan V.</p>
  <h4>Poin bahasan</h4><p>U = X + Y, V = X - Y pada X, Y i.i.d. Exp(1); pemetaan dukungan ke u &gt; 0, -u &lt; v &lt; u; integrasi marginal.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi linier dengan konstanta Jacobian tetap menjaga bentuk sederhana PDF bersama [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung invers, |det J|, dukungan baru, lalu integralkan terhadap masing-masing variabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: X, Y i.i.d. Exp(1). U = X+Y, V = X-Y memberi x = (u+v)/2, y = (u-v)/2, |J| = 1/2. f_{U,V}(u,v) = (1/2) e^{-u} pada u &gt; 0, -u &lt; v &lt; u. Marginal U: integral_{-u}^u (1/2) e^{-u} dv = u e^{-u} (Gamma(2,1)). Marginal V: integral_{|v|}^{tak hingga} (1/2) e^{-u} du = (1/2) e^{-|v|} (Laplace). Latihan: cek integral marginal V = 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke tiga variabel.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 5A, Bab 6A, dan Bab 9A–9C secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menulis batas integral v untuk mencari f_U sebagai (-tak hingga, tak hingga) alih-alih (-u, u).</p>
  </details>
  <details>
  <summary><h3>B. Latihan konvolusi dua peubah berbeda dukungan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian memecah kasus batas pada konvolusi U(0, 1) dengan Exp(1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan batas integral max(0, s-1) dan min(s, 1) pada konvolusi campuran keluarga.</p>
  <h4>Poin bahasan</h4><p>X ~ U(0, 1) dan Y ~ Exp(1) bebas; dua segmen 0 &lt; s &lt; 1 dan s ≥ 1; evaluasi nilai kontinu di sambungan s = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvolusi dari sebaran berbatas dan sebaran setengah-garis selalu menghasilkan PDF sepotong-sepotong [S2, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f_S(s) = integral_0^{min(s, 1)} e^{-(s-x)} dx.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: untuk 0 &lt; s &lt; 1: f_S(s) = integral_0^s e^{-(s-x)} dx = 1 - e^{-s}. Untuk s ≥ 1: f_S(s) = integral_0^1 e^{-(s-x)} dx = e^{-s}(e - 1). Cek di s = 1: kiri = 1 - e^{-1}, kanan = 1 - e^{-1} (kontinu!). Cek integral: (1 + e^{-1} - 1) + (e^{-1}(e - 1)) = 1. Latihan: hitung f_S(2) (e^{-2}(e-1) ≈ 0,2325).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konvolusi numerik diskrit FFT.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 9B ke pasangan dua keluarga berbeda.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa kekontinuan di titik sambung s = 1 sebagai uji cepat kesalahan batas.</p>
  </details>
  <details>
  <summary><h3>C. Latihan perhitungan produk XY dan nisbah X/Y positif</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemakaian rumus Bab 10A dan Bab 10B pada peubah Eksponensial dan Uniform.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan PDF X/Y untuk dua Eksponensial berlaju berbeda.</p>
  <h4>Poin bahasan</h4><p>X ~ Exp(lambda_1), Y ~ Exp(lambda_2) bebas; penurunan R = X/Y; pengecekan kasus lambda_1 = lambda_2.</p>
  <h4>Definisi &amp; notasi</h4><p>Nisbah dua Eksponensial independen menghasilkan sebaran Lomax / Pareto Tipe II [S1, Sec. 6.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_R(r) = integral_0^{tak hingga} y lambda_1 lambda_2 e^{-(lambda_1 r + lambda_2) y} dy = lambda_1 lambda_2 / (lambda_1 r + lambda_2)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: lambda_1 = 2, lambda_2 = 1. f_R(r) = 2 / (2r + 1)^2 untuk r &gt; 0. Cek integral: [-1/(2r+1)]_0^{tak hingga} = 1. Cek peluang P(X &lt; Y) = P(R &lt; 1) = 1 - 1/3 = 2/3, cocok dengan rumus kompetisi eksponensial lambda_1/(lambda_1+lambda_2) = 2/3! Latihan: cari median R (0,5).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk domain positif (x &gt; 0, y &gt; 0).</p>
  <h4>Keterkaitan</h4><p>Menguji langsung Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Mengira P(X &lt; Y) = 1/2 padahal laju lambda_1 = 2 lebih cepat dari lambda_2 = 1.</p>
  </details>
  <details>
  <summary><h3>D. Latihan transformasi polar dan uji independensi hasil</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemeriksaan apakah dua variabel hasil transformasi saling bebas dari pemfaktoran PDF bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan independensi atau ketergantungan dari ekspresi f_{U,V}(u, v) dan bentuk dukungan D_{UV}.</p>
  <h4>Poin bahasan</h4><p>Dua syarat independensi: bentuk perkalian f_U(u)f_V(v) DAN dukungan persegi panjang; contoh terbalik saat dukungan segitiga menggagalkan independensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah U dan V saling bebas jika dan hanya jika f_{U,V}(u, v) dapat difaktorkan menjadi g(u)h(v) di seluruh R^2, termasuk indikator dukungannya [S3, Sec. 4.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dua langkah: (1) apakah batas v bergantung pada u? Jika ya, tidak bebas; (2) apakah rumus PDF terpisah menjadi faktor u kali faktor v?</p>
  <h4>Contoh &amp; latihan</h4><p>Soal contoh: pada Bab 14A, U = X+Y dan V = X-Y memiliki PDF (1/2) e^{-u} yang tampak terpisah sebagai fungsi u saja, namun batas -u &lt; v &lt; u bergantung pada u sehingga U dan V tidak saling bebas. Sebaliknya, pada Bab 5C (polar Normal), dukungan r &gt; 0, 0 ≤ theta &lt; 2 pi persegi panjang dan PDF terfaktor sehingga R dan Theta bebas. Latihan: uji apakah U = X+Y dan V = X/(X+Y) bebas untuk X, Y i.i.d. Exp(1) (ya, bebas!).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang definisi kovarians dari Buku 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat dukungan Bab 5A dengan independensi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan U dan V bebas semata karena rumus f_{U,V}(u,v) tidak memuat suku campuran uv.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan uji konsistensi untuk soal bivariat</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan uji silang probabilitas langsung pada (X, Y) dengan hasil pada (U, V).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonfirmasi kebenaran PDF hasil transformasi 2D lewat perhitungan satu daerah uji.</p>
  <h4>Poin bahasan</h4><p>Pemilihan satu wilayah sederhana seperti P(U ≤ 1) atau P(R ≤ 1); pembandingan hasil 2D asli vs 1D turunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji silang P(U dalam A) = P((X, Y) dalam T^{-1}(A)) memastikan ketepatan sekaligus Jacobian dan dukungan [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu nilai ambang c, hitung luas/integral pada ruang asal (x, y), lalu bandingkan dengan integral f_U(u) du.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Bab 14C (R = X/Y, lambda_1=2, lambda_2=1), cek P(R ≤ 1) = P(X ≤ Y) = 2/3 lewat integral ganda maupun integral 1D f_R(r). Latihan: uji P(U ≤ 1) untuk Bab 14A (1 - 2e^{-1} ≈ 0,2642) melalui luas segitiga x+y ≤ 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk uji aritmatika internal Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menutup latihan 2D sebelum masuk ke soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek batas integral tanpa menghitung satu nilai peluang uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita skala pengukuran alat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan transformasi 1D dan 2D pada studi kasus kalibrasi dan perubahan skala sensor (suhu, tegangan-daya, dan galat rasio).</p>
  <details>
  <summary><h3>A. Pemodelan pembacaan suhu Celsius ke Fahrenheit dan Kelvin</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan transformasi afin untuk menghitung PDF, rataan, dan peluang melampaui ambang pada satuan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi distribusi suhu antar skala dan mengecek konsistensi peluang ambang.</p>
  <h4>Poin bahasan</h4><p>T_C ~ N(20, 4) C; konversi ke T_F = 1,8 T_C + 32 dan T_K = T_C + 273,15; perhitungan peluang alarm suhu tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi skala linier mempertahankan bentuk Normal dan menjaga nilai peluang ambang yang setara [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>T_F ~ N(1,8 mu + 32, 3,24 sigma^2); T_K ~ N(mu + 273,15, sigma^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: T_C ~ N(20, 4) (SD = 2 C). Diperoleh T_F ~ N(68, 12,96) (SD = 3,6 F) dan T_K ~ N(293,15, 4) (SD = 2 K). Peluang T_C &gt; 24 C = 1 - Phi(2) ≈ 0,0228. Cek pada Fahrenheit: 24 C = 75,2 F, skor z = (75,2 - 68)/3,6 = 2 -&gt; peluang sama persis 0,0228! Latihan: cari ambang 90% teratas dalam Fahrenheit (68 + 3,6(1,2816) ≈ 72,61 F).</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan konversi ideal tanpa derau kuantisasi ADC.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 7A dan Bab 8A–8C.</p>
  <h4>Kesalahan umum</h4><p>Mengubah rataan ke Fahrenheit tetapi tetap memakai simpangan baku Celsius 2.</p>
  </details>
  <details>
  <summary><h3>B. Transformasi tegangan acak V menjadi daya listrik P = V^2 / R</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF daya disipasi pada resistor tetap R dari tegangan Gaussian bernilai rataan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan transformasi kuadratik untuk menentukan peluang beban daya berlebih.</p>
  <h4>Poin bahasan</h4><p>V ~ N(0, sigma_V^2); P = V^2 / R dengan R tetap; pengenalan sebaran Gamma(1/2, R/(2 sigma_V^2)); rataan E[P] = sigma_V^2 / R.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya sesaat P = V^2/R proporsional terhadap kuadrat tegangan, sehingga mengubah sebaran Normal nol menjadi chi-kuadrat terskala [S3, Sec. 4.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena Z = V/sigma_V ~ N(0, 1), berlaku P = (sigma_V^2 / R) Z^2. Gunakan Bab 8D dan Bab 7C.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: V ~ N(0, 100) volt (sigma_V = 10 V) melewati resistor R = 50 ohm. Maka (sigma_V^2/R) = 100/50 = 2 watt, sehingga P = 2 Z^2. Diperoleh E[P] = 2 W dan P(P &gt; 8 W) = P(Z^2 &gt; 4) = P(|Z| &gt; 2) ≈ 0,0455. Latihan: tentukan batas daya maksimum yang tidak dilampaui 95% waktu (2 x 1,96^2 ≈ 7,68 W).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan tegangan DC berrataan tak nol (chi-kuadrat tak terpusat).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8D dan Bab 7C ke aplikasi teknik elektro dasar.</p>
  <h4>Kesalahan umum</h4><p>Menghitung E[P] sebagai (E[V])^2 / R = 0 alih-alih E[V^2] / R = 2 W.</p>
  </details>
  <details>
  <summary><h3>C. Skala logaritmik desibel (dB) pada intensitas sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan transformasi Y = 10 log_10(X) pada rasio daya sinyal positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan PDF nilai dB dari sinyal bersebaran Eksponensial.</p>
  <h4>Poin bahasan</h4><p>Y = 10 log_10(X) = (10/ln 10) ln(X); invers x = 10^{y/10}; |dx/dy| = (ln 10 / 10) 10^{y/10}; identifikasi kurva Gumbel-terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala desibel adalah transformasi monoton naik logaritmik yang memadatkan rentang dinamik sinyal positif menjadi seluruh garis real [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f_Y(y) = f_X(10^{y/10}) x (ln 10 / 10) 10^{y/10}.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: rasio daya X ~ Exp(1). PDF nilai dB Y = 10 log_10(X) adalah f_Y(y) = (ln 10 / 10) 10^{y/10} exp(-10^{y/10}) untuk seluruh y real. Cek median: X = ln 2 ≈ 0,6931 memberi Y = 10 log_10(0,6931) ≈ -1,59 dB. Latihan: tentukan P(Y &gt; 0 dB) = P(X &gt; 1) = e^{-1} ≈ 0,3679.</p>
  <h4>Batas Cakupan</h4><p>Analisis penguatan antena lanjutan dan fading Rayleigh berada di cabang Kelistrikan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 3D pada skala rekayasa umum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan turunan ln(x) tanpa faktor pengali 10 / ln 10 saat menurunkan log_10(x).</p>
  </details>
  <details>
  <summary><h3>D. Galat gabungan dari dua sensor bebas yang dijumlahkan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sebaran galat total dari dua komponen pengukuran bersebaran Uniform atau Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih konvolusi tepat untuk membandingkan peluang melampaui toleransi.</p>
  <h4>Poin bahasan</h4><p>E1, E2 i.i.d. U(-a, a) menghasilkan segitiga pada (-2a, 2a); dibandingkan dengan Normal berragam sama; evaluasi peluang |E1+E2| &gt; toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan dua galat independen meningkatkan simpangan baku sebesar faktor akar(2), bukan faktor 2 [S1, Sec. 6.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ragam total: Var(E1 + E2) = Var(E1) + Var(E2) = 2 sigma^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: dua sensor panjang memiliki galat E1, E2 i.i.d. U(-1, 1) mm. Galat total E = E1 + E2 bersebaran segitiga pada (-2, 2) mm dengan f_E(e) = (2 - |e|)/4. Peluang |E| &gt; 1 mm adalah 2 x (1/2) x 1 x (1/4) = 0,25. Latihan: cek peluang |E| ≤ 0,5 mm (1 - (3/4)^2 = 7/16 = 0,4375).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup korelasi suhu antar sensor (lihat Bab 9E).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 9B pada kontrol kualitas alat ukur.</p>
  <h4>Kesalahan umum</h4><p>Mengira peluang |E1 + E2| &gt; 1 sama dengan peluang 0 karena rataan kedua galat nol.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan laporan ketidakpastian skala alat ukur</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dampak perubahan skala dan rumus nonlinier pada ketidakpastian pembacaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merangkum PDF, rataan, ragam, dan peluang ambang dalam laporan teknis singkat.</p>
  <h4>Poin bahasan</h4><p>Tabel perbandingan tiga skala (asli, linier, nonlinier); catatan satuan f_Y; pengingat batas model asumsi independensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelaporan ketidakpastian wajib mencantumkan baik lokasi (rataan/median), sebaran (SD/IQR), maupun peluang ekor di luar toleransi [S3, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Format 3 baris: besaran asal | transformasi &amp; satuan baru | peluang melampaui batas toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk daya listrik Bab 15B, rataan naik dari 0 (tegangan) menjadi 2 W (daya), dan peluang melampaui 8 W adalah 4,55%. Latihan: buat perbandingan 3 baris untuk T_C, T_F, dan T_K dari Bab 15A.</p>
  <h4>Batas Cakupan</h4><p>Prosedur resmi GUM metrologi dibahas di bidang Fisika/Teknik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan format pelaporan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan SD tanpa menyebut satuan barunya setelah transformasi skala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir densitas hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menaksir karakteristik kurva PDF hasil transformasi (puncak, kemencengan, ekor, dan nilai lokal) secara analitis cepat sebelum melakukan integrasi penuh.</p>
  <details>
  <summary><h3>A. Menemukan modus dan lokasi puncak PDF hasil transformasi</h3></summary>
  <p><strong>Catatan:</strong> Mencari titik maksimum f_Y(y) dengan menyelesaikan f_Y'(y) = 0 dan memeriksa batas dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung modus distribusi hasil transformasi dan membandingkannya dengan median serta rataan.</p>
  <h4>Poin bahasan</h4><p>Turunan f_Y'(y) = 0; pemeriksaan titik ujung bila PDF monoton; contoh pergeseran modus pada Lognormal dan Rayleigh.</p>
  <h4>Definisi &amp; notasi</h4><p>Modus variabel acak kontinu Y adalah titik y* di dalam S_Y yang memaksimumkan kepadatan f_Y(y) [S5, Sec. 2.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk Lognormal(mu, sigma^2), modus selalu berada di exp(mu - sigma^2) &lt; median exp(mu) &lt; rataan exp(mu + sigma^2/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Rayleigh Bab 3A f_Y(y) = 4y e^{-2y^2} (y &gt; 0), turunan f_Y'(y) = 4 e^{-2y^2}(1 - 4y^2) = 0 memberi modus y* = 1/2 = 0,5. Untuk Lognormal(0, 1), modus = e^{-1} ≈ 0,3679, median = 1, rataan = e^{0,5} ≈ 1,6487. Latihan: cari modus untuk Beta(3, 2) (f(y)=12y^2(1-y), hasil: y* = 2/3).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi modus nonparametrik (KDE) berbasis sampel.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan hasil PDF Bab 3A dan Bab 3C untuk pembacaan bentuk kurva.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan modus sama dengan g(modus X) padahal faktor Jacobian |dx/dy| menggeser lokasi puncak.</p>
  </details>
  <details>
  <summary><h3>B. Membaca perubahan kemencengan akibat fungsi cekung dan cembung</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana fungsi cembung (e^X, X^2) menarik ekor kanan dan fungsi cekung (ln X, akar(X)) meratakan ekor kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah kemencengan Y = g(X) secara kualitatif dari kelengkungan g.</p>
  <h4>Poin bahasan</h4><p>Gaya peregangan tak merata: g''(x) &gt; 0 memperpanjang interval nilai besar sehingga menceng kanan; g''(x) &lt; 0 memperpanjang nilai kecil sehingga menceng kiri/lebih simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada transformasi naik ketat, kelengkungan positif (g'' &gt; 0) mendorong kemencengan ke kanan (right-skew), sedangkan kelengkungan negatif (g'' &lt; 0) mendorong ke kiri [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji arah [S2, Sec. 8.1] dengan membandingkan E[Y] terhadap median g(median X) menggunakan tanda g''.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X ~ Exp(1) sangat menceng kanan. Transformasi cekung Y = akar(X) memampatkan ekor besar sehingga lebih simetris, sedangkan transformasi cembung Z = X^2 makin menarik ekor kanan. Latihan: prediksi arah kemencengan Y = e^X untuk X ~ N(0, 1) (menceng kanan).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal pertidaksamaan E[g(X)] ≥ g(E[X]) dibahas pada Buku 17 (Jensen).</p>
  <h4>Keterkaitan</h4><p>Jembatan intuitif ke ketidaksetaraan Jensen di Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformasi monoton selalu mempertahankan simetri kurva Normal.</p>
  </details>
  <details>
  <summary><h3>C. Analisis perilaku ekor PDF saat y menuju 0+ atau tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan laju peluruhan ekor menjadi ekor cepat (eksponensial/kuadratik) versus ekor berat (polinomial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketebalan ekor hasil transformasi seperti Rayleigh, Lognormal, dan Cauchy.</p>
  <h4>Poin bahasan</h4><p>Laju e^{-y^2} (Gaussian/Rayleigh) vs e^{-y} (Eksponensial) vs y^{-2} (Cauchy/Pareto); konsekuensi terhadap keberadaan rataan dan ragam.</p>
  <h4>Definisi &amp; notasi</h4><p>PDF berekor berat meluruh lebih lambat dari fungsi eksponensial mana pun sehingga momen tinggi dapat divergen [S4, Sec. 4.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa limit y^k f_Y(y) saat y -&gt; tak hingga untuk melihat ada tidaknya momen ke-(k-1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Cauchy f_R(r) = 1/[pi(1+r^2)], r f_R(r) ~ 1/(pi r) yang integralnya divergen (E[|R|] = tak hingga). Pada nisbah dua Uniform Bab 10B, f_R(r) = 1/(2 r^2) untuk r &gt; 1 sehingga E[R] juga tak hingga. Latihan: periksa apakah E[Y] berhingga untuk Y = 1/X dengan X ~ U(0, 1) (f_Y = 1/y^2 pada y &gt; 1, E[Y] = tak hingga).</p>
  <h4>Batas Cakupan</h4><p>Teori nilai ekstrem (GEV/GPD) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara analitis fenomena ekor berat dari Bab 10B–10C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap karena P(Y &gt; 100) sangat kecil (misalnya 0,003), maka E[Y] pasti kecil dan berhingga.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan linier lokal (metode delta tingkat pertama)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir rataan dan ragam Y = g(X) ketika ragam X sangat kecil dibanding skalanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan deret Taylor orde 1 untuk menaksir E[g(X)] dan Var(g(X)).</p>
  <h4>Poin bahasan</h4><p>Ekspansi g(X) ≈ g(mu) + g'(mu)(X - mu); taksiran E[Y] ≈ g(mu); taksiran Var(Y) ≈ [g'(mu)]^2 Var(X); syarat koefisien variasi kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode delta orde pertama mengaproksimasi transformasi nonlinier dengan garis singgung di sekitar rataan mu = E[X] [S5, Sec. 5.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>E[g(X)] ≈ g(mu); SD(g(X)) ≈ |g'(mu)| SD(X).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sisi persegi X memiliki mu = 10 cm dan SD = 0,1 cm (CV = 1%). Luas Y = X^2 ditaksir memiliki E[Y] ≈ 100 cm^2 dan SD(Y) ≈ |2(10)| x 0,1 = 2 cm^2. Nilai eksak E[Y] = 100 + 0,01 = 100,01 cm^2 (sangat akurat!). Latihan: taksir SD(1/X) jika mu = 10, SD = 0,1 (|-1/100| x 0,1 = 0,001).</p>
  <h4>Batas Cakupan</h4><p>Asimtotik metode delta untuk penduga statistika dibahas lanjut di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Alat taksiran praktis sebelum melakukan integrasi eksak.</p>
  <h4>Kesalahan umum</h4><p>Memakai metode delta pada fungsi melengkung tajam saat SD(X) sama besarnya dengan mu.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir peluang pada selang kecil memakai f_Y(y0) kali lebar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan taksiran persegi panjang P(y0 - h ≤ Y ≤ y0 + h) ≈ 2h f_Y(y0) untuk cek kewajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menaksir peluang selang sempit tanpa melakukan integrasi rumit.</p>
  <h4>Poin bahasan</h4><p>Taksiran titik tengah; batas galat saat lebar 2h cukup kecil; aplikasi untuk memeriksa integrasi numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada selang [y0 - h, y0 + h] tempat f_Y kontinu, peluang didekati oleh luas persegi panjang 2h f_Y(y0) [S2, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>P(y0 - h ≤ Y ≤ y0 + h) ≈ 2h f_Y(y0) untuk h kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Rayleigh f_Y(y) = 4y e^{-2y^2}, di y0 = 0,5 nilai f_Y(0,5) = 2 e^{-0,5} ≈ 1,2131. Taksiran P(0,45 ≤ Y ≤ 0,55) ≈ 0,10 x 1,2131 = 0,1213 (nilai eksak: e^{-0,405} - e^{-0,605} ≈ 0,1209, galat hanya 0,0004!). Latihan: taksir P(0,95 ≤ Y ≤ 1,05) pada Uniform(0, 2) (eksak 0,05).</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan integrasi eksak pada selang lebar atau dekat singularitas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali intuisi kepadatan Bab 1C sebagai alat cek cepat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap f_Y(0,5) = 1,2131 adalah peluang titik P(Y = 0,5).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Transformasi dan simulasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan teori transformasi kontinu dengan metode simulasi Monte Carlo dasar: metode transformasi invers, Box-Muller, dan validasi empiris histogram terhadap PDF teoretis.</p>
  <details>
  <summary><h3>A. Algoritma pembangkitan sampel dengan metode invers CDF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun langkah komputasi untuk membangkitkan sampel X dari U ~ U(0, 1) lewat X = F_X^{-1}(U).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan generator acak untuk sebaran Eksponensial, Weibull, dan Pareto.</p>
  <h4>Poin bahasan</h4><p>Pembangkitan U ~ U(0, 1); evaluasi x_i = F_X^{-1}(u_i); sifat invariansi U dan 1 - U; pseudokode ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode transformasi invers menghasilkan sampel bersebaran F_X secara eksak selama invers CDF memiliki bentuk tertutup [S1, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bangkitkan u ~ U(0, 1); (2) hitung x = F_X^{-1}(u); (3) ulangi N kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Weibull dengan F(x) = 1 - e^{-(x/lambda)^k}, inversnya x = lambda [-ln(1 - u)]^{1/k}. Pada k=2, lambda=1, jika u = 0,5 maka x = akar(ln 2) ≈ 0,8326. Latihan: hitung sampel untuk u = 0,75 pada Exp(2) (-(1/2) ln 0,25 ≈ 0,6931).</p>
  <h4>Batas Cakupan</h4><p>Metode penolakan (rejection sampling) dan MCMC dipelajari di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Implementasi komputasional langsung dari teorema Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memakai 1 - u (atau u) pada domain (0, 1) sehingga memasukkan nilai u = 0 ke ln(u).</p>
  </details>
  <details>
  <summary><h3>B. Transformasi Box-Muller untuk membangkitkan Normal standar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan transformasi polar Bab 5C untuk menghasilkan dua Normal standar bebas dari dua Uniform bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dan menjalankan rumus Box-Muller secara eksak.</p>
  <h4>Poin bahasan</h4><p>Dua masukan bebas U1, U2 ~ U(0, 1); R = akar(-2 ln U1); Theta = 2 pi U2; keluaran Z1 = R cos Theta dan Z2 = R sin Theta.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi Box-Muller adalah penerapan bijeksi polar dari sebaran Uniform pada persegi satuan menjadi pasangan Normal standar independen [S2, Sec. 5.4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Z1 = akar(-2 ln U1) cos(2 pi U2); Z2 = akar(-2 ln U1) sin(2 pi U2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh numerik: jika U1 = e^{-1/2} ≈ 0,6065 dan U2 = 1/6, maka R = akar(1) = 1 dan Theta = pi/3, sehingga Z1 = cos(pi/3) = 0,5 dan Z2 = sin(pi/3) ≈ 0,8660. Latihan: hitung (Z1, Z2) jika U1 = e^{-2} dan U2 = 0,25 (hasil: Z1 = 0, Z2 = 2).</p>
  <h4>Batas Cakupan</h4><p>Varian polar Marsaglia untuk menghindari fungsi trigonometri hanya disinggung sekilas.</p>
  <h4>Keterkaitan</h4><p>Aplikasi komputasional langsung Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan derajat (360 U2) alih-alih radian (2 pi U2) pada fungsi cos dan sin.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi transformasi langsung Y = g(X) untuk memverifikasi rumus</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan prinsip plug-in: bangkitkan x_i dari X, hitung y_i = g(x_i), lalu bandingkan dengan PDF hasil teori.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang eksperimen simulasi sederhana untuk memvalidasi penurunan PDF transformasi.</p>
  <h4>Poin bahasan</h4><p>Tahap bangkitkan sampel asal -&gt; terapkan fungsi g -&gt; buat histogram densitas -&gt; tumpangkan kurva f_Y(y) analitis.</p>
  <h4>Definisi &amp; notasi</h4><p>Histogram densitas (luas total batang = 1) mendekati kurva f_Y(y) seiring membesarnya ukuran simulasi N [S4, Sec. 2.6].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinggi batang histogram ke-j = (frekuensi selang j) / (N x lebar selang).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk memvalidasi Y = X/Y' (Cauchy), bangkitkan N = 10.000 pasang (Z1, Z2) Normal standar, hitung r_i = z1_i/z2_i, lalu periksa bahwa proporsi |r_i| ≤ 1 mendekati 0,50 (dan tidak terjadi kesalahan faktor 2 atau pi). Latihan: rancang uji simulasi untuk Y = X^2 dari U(-1, 2) pada selang (0, 1) (proporsi ≈ 2/3).</p>
  <h4>Batas Cakupan</h4><p>Uji formal kebaikan suai Kolmogorov-Smirnov berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi independen bagi setiap penurunan Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membuat histogram frekuensi (bukan densitas) sehingga tingginya tidak sebanding dengan kurva PDF f_Y(y).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung peluang berselang dari sampel simulasi (Monte Carlo)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir P(a ≤ Y ≤ b) menggunakan proporsi sampel yang jatuh di dalam selang beserta galat bakunya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung taksiran Monte Carlo dan ukuran ketelitian 1/(2 akar(N)).</p>
  <h4>Poin bahasan</h4><p>Indikator keberhasilan I(a ≤ y_i ≤ b); rataan proporsi p_hat; galat baku SE = akar(p(1-p)/N) ≤ 1/(2 akar(N)).</p>
  <h4>Definisi &amp; notasi</h4><p>Taksiran Monte Carlo p_hat memiliki galat baku maksimum 0,5 / akar(N) yang tidak bergantung pada dimensi transformasi [S1, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memperkecil galat baku menjadi sepersepuluhnya, ukuran sampel N harus diperbesar 100 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan N = 10.000 sampel simulasi, galat baku maksimum p_hat adalah 0,5 / 100 = 0,005 (0,5 poin persentase). Untuk N = 1.000.000, galat baku turun menjadi 0,0005. Latihan: berapa minimum N agar SE maksimum ≤ 0,01 (hasil: 2.500 sampel).</p>
  <h4>Batas Cakupan</h4><p>Teknik reduksi ragam (antithetic variates, control variates) berada di luar buku ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 17C dengan ukuran ketelitian statistik dasar.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan N dua kali lipat akan memangkas galat baku menjadi setengahnya (hanya 1/akar(2)).</p>
  </details>
  <details>
  <summary><h3>E. Peringatan simulasi untuk sebaran berekor berat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa rataan sampel simulasi Cauchy gagal konvergen walau N sangat besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kestabilan simulasi proporsi kuantil dari ketidakstabilan rataan sampel pada ekor berat.</p>
  <h4>Poin bahasan</h4><p>Perilaku lonjakan nilai ekstrem pada Cauchy; stabilitas median sampel (konvergen ke 0); bahaya menggunakan rataan sampel untuk uji validasi ekor berat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika E[|Y|] = tak hingga, maka rataan sampel tidak memenuhi hukum bilangan besar sehingga terus melompat saat N bertambah [S2, Sec. 10.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk distribusi berekor berat, gunakan perbandingan kuantil (Q1, median, Q3) atau proporsi dalam selang terbatas sebagai uji validasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada 10.000 sampel Cauchy, satu nilai ekstrem bernilai 5.000 sudah mampu menggeser rataan sampel sebesar 0,5, namun median sampel tetap stabil di sekitar 0,00 +- 0,02. Latihan: jelaskan mengapa rataan sampel pada nisbah dua Uniform U(0,1) juga tidak stabil.</p>
  <h4>Batas Cakupan</h4><p>Hukum bilangan besar formal dibahas di Rumpun 04 (Buku 18–19).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat ekor berat Bab 16C dengan praktik simulasi Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ada bug di kode simulasi hanya karena rataan sampel Cauchy berubah-ubah tiap dijalankan ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus konversi satuan pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh metode Buku 15 dalam kajian kasus konversi satuan dan model fisik pengukuran (kecepatan, energi kinetik, densitas massa, dan laporan validasi).</p>
  <details>
  <summary><h3>A. Deskripsi kasus dan spesifikasi model asal pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memetakan peubah asal massa m, kecepatan v, serta rentang ketidakpastian masing-masing dalam satuan SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan distribusi, dukungan, dan satuan awal bagi seluruh besaran pengukuran kasus.</p>
  <h4>Poin bahasan</h4><p>Massa m ~ U(1,9; 2,1) kg (dianggap tetap m = 2,0 kg pada tahap 1, lalu acak pada tahap 2); kecepatan v ~ N(10, 0,25) m/s (SD = 0,5 m/s).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukuran besaran fisis gabungan merupakan transformasi 1D dan 2D dari peubah asal bersatuan SI [S3, Sec. 4.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar peubah: v dalam m/s, v_{km/jam} = 3,6 v, energi kinetik E_k = (1/2) m v^2 dalam joule (J).</p>
  <h4>Contoh &amp; latihan</h4><p>Tahap awal: catat mu_v = 10 m/s, sigma_v = 0,5 m/s. Pastikan dimensi E_k = kg (m/s)^2 = joule (J). Latihan: tentukan nilai nominal energi kinetik pada m = 2 kg dan v = 10 m/s (100 J).</p>
  <h4>Batas Cakupan</h4><p>Efek korelasi kalibrasi antara sensor massa dan kecepatan tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan definisi peubah Bab 1A dan satuan dimensi Bab 11D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kecepatan dalam km/jam langsung ke dalam rumus E_k = (1/2) m v^2 tanpa konversi ke m/s.</p>
  </details>
  <details>
  <summary><h3>B. Konversi linier kecepatan dari m/s ke km/jam dan batas toleransi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan transformasi afin untuk memperoleh PDF kecepatan dalam km/jam beserta peluang melebihi ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan distribusi baru, memetakan batas toleransi, dan menguji kesamaan skor baku z.</p>
  <h4>Poin bahasan</h4><p>Transformasi V_k = 3,6 V; parameter baru mu = 36 km/jam, SD = 1,8 km/jam, Var = 3,24 (km/jam)^2; uji ambang 39,6 km/jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi satuan adalah transformasi linier monoton naik murni dengan faktor skala a = 3,6 dan geseran b = 0 [S1, Sec. 5.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_{V_k}(y) = (1/3,6) f_V(y/3,6), menghasilkan V_k ~ N(36, 3,24).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: batas 39,6 km/jam setara dengan 11 m/s. Skor z = (39,6 - 36)/1,8 = 2,00, sama dengan (11 - 10)/0,5 = 2,00. Peluang melampaui batas = 1 - Phi(2) ≈ 0,0228. Latihan: tentukan rentang 95% kecepatan dalam km/jam (36 +- 1,96(1,8) ≈ [32,47; 39,53] km/jam).</p>
  <h4>Batas Cakupan</h4><p>Hanya kasus konversi linier ideal tanpa galat pembulatan tampilan alat.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan langsung Bab 7A dan Bab 8A–8B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ragam dengan 3,6 alih-alih 3,6^2 = 12,96.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi nonlinier kecepatan menjadi energi kinetik E_k</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PDF energi kinetik E_k = (1/2)(2)V^2 = V^2 saat massa dianggap konstan m = 2 kg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan metode CDF/substitusi pada kuadrat Normal berrataan tak nol dan menghitung peluang batas.</p>
  <h4>Poin bahasan</h4><p>E_k = V^2 (joule); peluang P(E_k ≤ e) = P(-akar(e) ≤ V ≤ akar(e)); pengabaian cabang negatif yang berpeluang ~ 0 (z = -20); penurunan PDF eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena P(V ≤ 0) = Phi(-20) ≈ 0, fungsi g(v) = v^2 efektif monoton naik pada dukungan praktis V [S2, Sec. 8.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>f_{E_k}(e) = [f_V(akar(e)) + f_V(-akar(e))] / (2 akar(e)) untuk e &gt; 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: rataan eksak E[E_k] = E[V^2] = mu_v^2 + sigma_v^2 = 100 + 0,25 = 100,25 J. Nilai P(E_k &gt; 121 J) = P(V &gt; 11) + P(V &lt; -11) ≈ 0,0228. Cek metode delta Bab 16D: SD(E_k) ≈ 2(10)(0,5) = 10 J. Latihan: cek P(E_k ≤ 81 J) ≈ Phi(-2) ≈ 0,0228.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperluas ke fungsi chi-kuadrat tak terpusat umum secara teoretis.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 2B, Bab 3B, dan Bab 16D dalam satu masalah fisis.</p>
  <h4>Kesalahan umum</h4><p>Menulis E[E_k] = (E[V])^2 = 100 J sehingga kehilangan tambahan 0,25 J akibat ragam kecepatan.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan dua peubah saat massa M juga bersifat acak</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus hasil kali (Bab 10A) untuk E_k = (1/2) M E_v dengan M ~ U(1,9; 2,1) kg bebas dari V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung E[E_k], Var(E_k), dan menuliskan integral PDF gabungan untuk ketidakpastian dua sensor.</p>
  <h4>Poin bahasan</h4><p>Independensi M dan V; perkalian rataan E[E_k] = 0,5 E[M] E[V^2]; ragam produk eksak; rumusan integral f_{E_k}(w).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua peubah independen M dan Q = V^2, berlaku E[MQ] = E[M]E[Q] dan Var(MQ) = E[M^2]E[Q^2] - (E[M]E[Q])^2 [S5, Sec. 4.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan M ~ U(1,9; 2,1): E[M] = 2,0 kg, Var(M) = (0,2)^2 / 12 ≈ 0,003333 kg^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: E[E_k] = 0,5(2,0)(100,25) = 100,25 J. Karena Var(V^2) = Var(100 + 20(V-10) + (V-10)^2) ≈ 400(0,25) + 2(0,0625) = 100,125 J^2, maka E[Q^2] = 100,125 + 100,25^2 ≈ 10150,19. Dengan E[M^2] = 4,003333, Var(E_k) = 0,25[4,003333(10150,19) - 4(100,25)^2] ≈ 108,58 J^2 (SD ≈ 10,42 J). Latihan: bandingkan SD 10,42 J (dua sensor acak) vs 10,00 J (massa konstan).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung integral tak tertutup produk Normal-kuadrat dan Uniform secara analitis.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10A untuk propagasi ketidakpastian dua dimensi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontribusi Var(M) karena dianggap 'hanya 0,1 kg' tanpa mengecek hasil kuadrat kecepatannya.</p>
  </details>
  <details>
  <summary><h3>E. Validasi analitis dengan cek dimensi dan uji batas simulasi</h3></summary>
  <p><strong>Catatan:</strong> Merancang verifikasi silang antara hasil delta, rumus eksak, dan eksperimen simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun protokol audit numerik untuk memverifikasi model propagasi ketidakpastian.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan satuan (m/s, km/jam, J, J^{-1}); cek selisih delta vs eksak (&lt; 0,03%); desain simulasi Monte Carlo N = 10.000.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit propagasi mencakup konsistensi dimensi, stabilitas orde 1, dan konvergensi simulasi dalam batas galat baku SE [S1, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan: nilai delta E_k (100 J, SD 10 J) vs nilai eksak massa konstan (100,25 J, SD 10,01 J) vs massa acak (100,25 J, SD 10,42 J).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji simulasi: bangkitkan 10.000 pasang (m_i, v_i) dengan m_i ~ U(1,9; 2,1) dan v_i ~ N(10, 0,25). Hitung e_i = 0,5 m_i v_i^2. Harapan: rataan sampel berada di sekitar 100,25 +- 0,21 J dan proporsi e_i &gt; 121 J mendekati 0,023 +- 0,003. Latihan: cek dimensi f_{E_k}(e) harus J^{-1}.</p>
  <h4>Batas Cakupan</h4><p>Hanya validasi model teoretis tanpa pengukuran ulang laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 11D, Bab 16D, dan Bab 17C–17D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan simulasi salah hanya karena rataan sampel 100,32 J tidak tepat sama dengan 100,25 J.</p>
  </details>
  <details>
  <summary><h3>F. Laporan akhir kasus dan jembatan ke Buku 16 (MGF)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan teknis kasus dan membuka jalan menuju pendekatan fungsi pembangkit momen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kesimpulan utuh kasus sekaligus mengenali situasi ketika MGF lebih efisien dari transformasi.</p>
  <h4>Poin bahasan</h4><p>Tabel ringkasan hasil V, V_k, E_k (massa tetap &amp; acak); rekomendasi toleransi alat; keterbatasan Jacobian untuk jumlah banyak peubah; jembatan ke Buku 16.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketika model melibatkan penjumlahan banyak peubah kontinu independen (n ≥ 3), metode konvolusi menjadi sangat panjang sehingga MGF digunakan pada Buku 16 [S1, Sec. 7.7].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkas seluruh parameter lokasi, skala, ragam, dan peluang di luar batas toleransi dalam satu tabel perbandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkuman kasus: konversi m/s ke km/jam hanya mengalikan skala 3,6 tanpa mengubah peluang ambang (2,28%). Sebaliknya, transformasi nonlinier ke energi kinetik menggeser rataan dari 100 J ke 100,25 J dan meningkatkan SD menjadi 10,42 J saat ketidakpastian massa disertakan. Latihan: sebutkan mengapa mencari PDF jumlah 10 energi kinetik bebas jauh lebih praktis memakai MGF di Buku 16.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh cakupan Buku 15 (Transformasi Variabel Acak Kontinu).</p>
  <h4>Keterkaitan</h4><p>Menjadi simpul akhir Buku 15 dan gerbang langsung ke Buku 16 (Fungsi Pembangkit Momen).</p>
  <h4>Kesalahan umum</h4><p>Melakukan konvolusi berulang 9 kali padahal alat MGF pada Buku 16 menyelesaikannya secara aljabar.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>[S1] Ross, S. M. (2020). <em>A First Course in Probability</em> (10th ed., Global Edition). Pearson Education Limited. Chapter 5 (Sec. 5.7), Chapter 6 (Sec. 6.3, 6.7), Chapter 10 (Sec. 10.1–10.2). ISBN 978-1-292-26920-7; eBook ISBN 978-1-292-26923-8.</li>
  <li>[S2] Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC. Chapter 5 (Sec. 5.1, 5.3, 5.4), Chapter 8 (Sec. 8.1–8.5), Chapter 10 (Sec. 10.2). ISBN 978-1-138-36991-7.</li>
  <li>[S3] Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific. Chapter 4 (Sec. 4.1–4.5). ISBN 978-1-886529-23-6.</li>
  <li>[S4] Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press. Chapter 2 (Sec. 2.6), Chapter 4 (Sec. 4.4, 4.7, 4.8). ISBN 978-0-19-884759-5 (pbk); 978-0-19-884760-1 (hbk).</li>
  <li>[S5] Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed.). Duxbury. Chapter 2 (Sec. 2.1), Chapter 4 (Sec. 4.3), Chapter 5 (Sec. 5.3, 5.5). ISBN 0-534-24312-6.</li>
</ol>
