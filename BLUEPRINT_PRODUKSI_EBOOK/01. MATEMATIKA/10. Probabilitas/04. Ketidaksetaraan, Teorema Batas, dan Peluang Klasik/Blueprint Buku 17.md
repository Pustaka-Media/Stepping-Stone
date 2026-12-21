<h1>Ketidaksetaraan Peluang: Markov, Chebyshev, dan Jensen</h1>

<p><strong>Batas Cakupan:</strong> Buku ini membahas ketaksamaan peluang klasik dan penerapannya: gagasan batas bebas-sebaran, Ketidaksetaraan Markov (termasuk orde pangkat dan Markov terbalik), Ketidaksetaraan Chebyshev dua sisi dan Cantelli satu sisi, analisis titik potong dan ketatnya batas, Ketidaksetaraan Jensen (cembung, cekung, bersyarat, dan kesenjangan Taylor), aplikasi Jensen pada varians, Ketidaksetaraan Cauchy-Schwarz (korelasi dan Paley-Zygmund), batas untuk jumlah peubah (union bound, Chernoff, dan Hoeffding), batas unimodal Vysochanskij-Petunin, serta aplikasi jaminan mutu, rancangan ukuran sampel, dan studi kasus kalibrasi alat ukur. Fungsi pembangkit momen (MGF) secara lengkap dibahas di Buku 16; teorema batas penuh (WLLN, SLLN, dan CLT) menjadi fokus buku-buku berikutnya di Rumpun 04; sedangkan teori ruang Hilbert dan martingal lanjut berada di luar cakupan buku ini.</p>

<p><strong>Prasyarat Pembaca:</strong> Pemahaman ekspektasi, varians, kovariansi, korelasi, dan distribusi dasar (Buku 07–13), ditambah pengetahuan MGF dasar (Buku 16) serta kalkulus satu peubah (turunan kedua dan integral sederhana).</p>

<h2>Daftar Bab Buku 17</h2>
<ol>
  <li>Bab 1: Gagasan membatasi peluang (5 subbab)</li>
  <li>Bab 2: Ketidaksetaraan Markov (5 subbab)</li>
  <li>Bab 3: Contoh penerapan Markov (5 subbab)</li>
  <li>Bab 4: Ketidaksetaraan Chebyshev (5 subbab)</li>
  <li>Bab 5: Contoh penerapan Chebyshev (5 subbab)</li>
  <li>Bab 6: Membandingkan Markov dan Chebyshev (5 subbab)</li>
  <li>Bab 7: Ketidaksetaraan Jensen (5 subbab)</li>
  <li>Bab 8: Jensen pada varian (5 subbab)</li>
  <li>Bab 9: Ketidaksetaraan Cauchy-Schwarz sederhana (5 subbab)</li>
  <li>Bab 10: Batas untuk jumlah peubah (5 subbab)</li>
  <li>Bab 11: Tabel ketidaksetaraan (5 subbab)</li>
  <li>Bab 12: Kesalahan umum ketidaksetaraan (5 subbab)</li>
  <li>Bab 13: Latihan Markov (5 subbab)</li>
  <li>Bab 14: Latihan Chebyshev (5 subbab)</li>
  <li>Bab 15: Soal cerita jaminan mutu produk (5 subbab)</li>
  <li>Bab 16: Menaksir ketatnya batas (5 subbab)</li>
  <li>Bab 17: Ketidaksetaraan dan rancangan (5 subbab)</li>
  <li>Bab 18: Kajian kasus batas penyimpangan pengukuran (6 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan membatasi peluang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun motivasi mengapa batas peluang bebas-sebaran (distribution-free bounds) sangat berguna ketika kita hanya mengetahui mean atau varians tanpa mengetahui PDF/PMF lengkap.</p>
  <details>
  <summary><h3>A. Mengapa kita perlu batas peluang tanpa mengetahui sebaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan saat hanya ringkasan data (rata-rata, simpangan baku) yang tersedia di dunia nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga situasi praktis di mana batas peluang bebas-sebaran lebih aman daripada mengasumsikan sebaran Normal.</p>
  <h4>Poin bahasan</h4><p>Ketidakpastian model sebaran; perbedaan peluang eksak vs batas atas konservatif; nilai jaminan risiko kasus terburuk; peran batas bebas-sebaran pada teknik dan mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas peluang bebas-sebaran adalah ketaksamaan seperti P(A) ≤ U yang berlaku bagi seluruh peubah acak dalam suatu kelas (misal X ≥ 0 dengan mean mu), tanpa mengasumsikan bentuk PDF/PMF spesifik [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola berpikir: (1) identifikasi informasi apa yang diketahui (dukungan X ≥ 0, mean mu, varians sigma^2, atau MGF); (2) pilih ketaksamaan yang memanfaatkan seluruh informasi tersebut; (3) tafsirkan batas sebagai jaminan terburuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu server diketahui memiliki rata-rata waktu respons 50 ms tanpa diketahui apakah bersebaran Eksponensial, Gamma, atau campuran bimodal. Tanpa asumsi sebaran, kita tidak dapat menghitung P(X ≥ 200 ms) secara eksak, tetapi kita tetap dapat menjamin P(X ≥ 200 ms) ≤ 50/200 = 0,25 lewat Markov. Latihan: sebutkan satu alasan mengapa mengasumsikan Normal pada data waktu respons bisa berbahaya (ekor kanan miring sering lebih tebal dari Normal).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketaksamaan klasik dasar; batas berbasis fungsi karakteristik berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Membuka Rumpun 04 dengan jembatan dari ekspektasi dan MGF (Rumpun 03, Buku 12–16) ke jaminan batas peluang. [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Mengira batas atas P(A) ≤ 0,25 berarti peluang eksaknya pasti mendekati 0,25.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip informasi dan ketatnya batas (bound tightness)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan hubungan langsung antara banyaknya informasi momen yang dipakai dan seberapa tajam batas yang diperoleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengurutkan ketajaman batas berdasarkan informasi yang diketahui: hanya mean, mean plus varians, hingga seluruh MGF.</p>
  <h4>Poin bahasan</h4><p>Semakin banyak informasi, semakin ketat batas; urutan Markov (mean) -&gt; Chebyshev (mean + varians) -&gt; Cantelli -&gt; Chernoff (MGF); kompromi kesederhanaan vs ketajaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua batas valid P(A) ≤ U_1 dan P(A) ≤ U_2 pada kejadian yang sama, batas U_1 dikatakan lebih ketat (tighter) jika U_1 ≤ U_2 [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hierarki informasi: hanya mu (X ≥ 0) -&gt; Markov; mu dan sigma^2 -&gt; Chebyshev / Cantelli; seluruh MGF -&gt; Chernoff; PDF/PMF lengkap -&gt; peluang eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(1) (mu = 1, sigma = 1), peluang eksak P(X ≥ 4) = e^{-4} ≈ 0,0183. Markov memberi ≤ 1/4 = 0,25; Chebyshev dua sisi memberi P(|X-1| ≥ 3) ≤ 1/9 ≈ 0,1111; Cantelli satu sisi memberi ≤ 1/10 = 0,10; Chernoff memberi ≤ 4 e^{-3} ≈ 0,1991. Latihan: mana yang paling ketat di antara keempat batas itu? (Cantelli 0,10).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan perbandingan kuantitatif mendalam disajikan kembali pada Bab 6 dan Bab 16.</p>
  <h4>Keterkaitan</h4><p>Memberi peta kompas bagi seluruh isi Buku 17 dari Bab 2 sampai Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas yang lebih rumit padahal informasi momen yang dibutuhkan tidak diketahui atau tak berhingga.</p>
  </details>
  <details>
  <summary><h3>C. Indikator kejadian dan cara menurunkan ketaksamaan ekspektasi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan teknik indikator I_A untuk mengubah peluang P(A) menjadi ekspektasi E[I_A] sehingga mudah dibandingkan dengan fungsi tak-negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan ketaksamaan ekor sederhana dengan membandingkan titik-demi-titik antara I_A dan g(X).</p>
  <h4>Poin bahasan</h4><p>Definisi indikator I_A (1 jika A terjadi, 0 jika tidak); identitas P(A) = E[I_A]; sifat monotonisitas ekspektasi (U ≤ V -&gt; E[U] ≤ E[V]); langkah umum bukti Markov dan Chebyshev.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika U dan V peubah acak dengan U ≤ V hampir pasti dan ekspektasinya ada, maka E[U] ≤ E[V]. Khusus untuk I_A ≤ g(X), diperoleh P(A) = E[I_A] ≤ E[g(X)] [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiga langkah pembuktian universal: (1) definisikan indikator I_A; (2) cari fungsi tak-negatif g(X) yang selalu ≥ 1 saat A terjadi; (3) ambil ekspektasi kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ≥ 0 dan a &gt; 0, definisikan A = {X ≥ a}. Bila A terjadi maka X/a ≥ 1 = I_A; bila A tidak terjadi maka X/a ≥ 0 = I_A. Jadi I_A ≤ X/a selalu benar! Ambil ekspektasi: P(X ≥ a) ≤ E[X]/a. Latihan: fungsi g(X) apa yang selalu ≥ I_{|X-mu| ≥ k}? (hasil: (X - mu)^2 / k^2).</p>
  <h4>Batas Cakupan</h4><p>Penurunan memakai teori ukuran Lebesgue tidak dibahas; cukup penalaran kasus demi kasus.</p>
  <h4>Keterkaitan</h4><p>Menjadi mesin bukti utama bagi Bab 2 (Markov), Bab 4 (Chebyshev), dan Bab 10 (Chernoff).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa g(X) wajib ≥ 0 di luar kejadian A saat membandingkan I_A ≤ g(X).</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan batas atas, batas bawah, dan jaminan rentang pusat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengubah batas atas peluang ekor P(ekor) ≤ U menjadi batas bawah peluang pusat P(pusat) ≥ 1 - U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi antara bentuk peluang penyimpangan P(|X - mu| ≥ c) dan bentuk jaminan rentang P(|X - mu| &lt; c).</p>
  <h4>Poin bahasan</h4><p>Hukum komplemen P(A^c) = 1 - P(A); kehati-hatian tanda ≤ vs &lt; pada peubah diskrit; makna praktis batas bawah jaminan mutu.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P(X ≥ a) ≤ U, maka P(X &lt; a) ≥ 1 - U. Demikian pula bila P(|X - mu| ≥ c) ≤ U, maka P(|X - mu| &lt; c) ≥ 1 - U [S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatian titik batas: pada peubah diskrit P(X ≥ a) berbeda dari P(X &gt; a), tetapi hubungan komplemen eksak selalu {X ≥ a}^c = {X &lt; a}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika Markov menjamin P(X ≥ 100) ≤ 0,20, maka kita dapat menjamin setidaknya 80% nilai berada di bawah 100: P(X &lt; 100) ≥ 0,80. Jika Chebyshev memberi P(|X - 50| ≥ 10) ≤ 0,25, maka P(40 &lt; X &lt; 60) ≥ 0,75. Latihan: jika P(X ≤ 20) ≥ 0,90, berapa batas atas P(X &gt; 20)? (hasil: ≤ 0,10).</p>
  <h4>Batas Cakupan</h4><p>Ketaksamaan sisi berlawanan (ekor kiri) dibahas pada contoh penerapan Bab 3 dan 5.</p>
  <h4>Keterkaitan</h4><p>Dipakai berulang dalam soal cerita jaminan mutu (Bab 15) dan kajian kasus (Bab 18) [S3, Sec. 5.1].</p>
  <h4>Kesalahan umum</h4><p>Membalik arah tanda sehingga keliru menulis P(|X - mu| &lt; c) ≤ 1 - U.</p>
  </details>
  <details>
  <summary><h3>E. Posisi Buku 17 dalam peta Rumpun 04</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan ketaksamaan peluang sebagai fondasi pembuktian Hukum Bilangan Besar (WLLN) dan analisis galat pada buku-buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana Markov, Chebyshev, Jensen, dan Cauchy-Schwarz terhubung ke teorema batas dan pemodelan mutu.</p>
  <h4>Poin bahasan</h4><p>Peran Chebyshev dalam bukti WLLN; peran Jensen dalam teori ekspektasi dan entropi; peran Cauchy-Schwarz dalam batas korelasi |rho| ≤ 1; alur ke Buku 18–20.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketaksamaan Chebyshev langsung membuktikan Hukum Bilangan Besar Lemah (WLLN): untuk X_i i.i.d. bervarians sigma^2, P(|X-bar_n - mu| ≥ eps) ≤ sigma^2 / (n eps^2) -&gt; 0 [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta jalan belajar: kuasai Markov (Bab 2–3), Chebyshev (Bab 4–6), Jensen (Bab 7–8), Cauchy-Schwarz (Bab 9), jumlah peubah &amp; Chernoff (Bab 10), lalu praktik lengkap (Bab 13–18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh cepat WLLN: bila mu = 100, sigma = 10, dan kita ingin peluang meleset ≥ 2 satuan di bawah 0,05, Chebyshev cukup meminta 100 / (n * 4) ≤ 0,05 -&gt; n ≥ 500 sampel. Latihan: berapa n minimum bila toleransi meleset diperketat menjadi ≥ 1 satuan? (hasil: n ≥ 2000, naik 4 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap teorema batas tingkat lanjut (CLT Lindeberg-Levy, SLLN) menjadi fokus Buku berikutnya di Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar dan mengantarkan pembaca langsung ke Bab 2 (Ketidaksetaraan Markov). [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Mengira ukuran sampel cukup digandakan dua kali untuk memotong toleransi galat menjadi setengahnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Ketidaksetaraan Markov</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teorema dasar Markov secara utuh: syarat tak-negatif X ≥ 0, pembuktian, bentuk ekuivalen k*mu, serta contoh yang mencapai kesamaan (tightness).</p>
  <details>
  <summary><h3>A. Pernyataan dan syarat wajib Ketidaksetaraan Markov</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ketaksamaan Markov P(X ≥ a) ≤ E[X]/a beserta syarat mutlak X ≥ 0 dan a &gt; 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan Ketidaksetaraan Markov secara presisi dan menolak penggunaannya bila X dapat bernilai negatif.</p>
  <h4>Poin bahasan</h4><p>Syarat X ≥ 0 (hampir pasti); syarat a &gt; 0; syarat E[X] berhingga; dua bentuk ekuivalen: P(X ≥ a) ≤ E[X]/a dan P(X ≥ k mu) ≤ 1/k.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ≥ 0 hampir pasti dan a &gt; 0, maka P(X ≥ a) ≤ E[X] / a. Dengan memilih a = k mu (k &gt; 0, mu &gt; 0), diperoleh P(X ≥ k mu) ≤ 1 / k [S1, Sec. 8.2; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemakaian Markov: (1) pastikan X tidak pernah negatif; (2) pastikan a positif; (3) pastikan E[X] ada; (4) cek apakah batas E[X]/a ≥ 1 (jika ya, batas tidak informatif atau trivial).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila nilai tukar biaya harian X ≥ 0 memiliki rata-rata E[X] = 4 juta rupiah, maka P(X ≥ 10 juta) ≤ 4/10 = 0,40. Untuk a = 3 juta, Markov memberi 4/3 ≈ 1,33 yang trivial karena peluang tidak pernah melebihi 1. Latihan: bila X ≥ 0 dan E[X] = 12, hitung batas Markov untuk P(X ≥ 36) (hasil: 1/3 ≈ 0,3333).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk ekor kanan peubah tak-negatif; untuk peubah terbatas atas b, gunakan Markov pada b - X.</p>
  <h4>Keterkaitan</h4><p>Menjadi batu bata pertama yang dipakai untuk menurunkan Chebyshev di Bab 4. [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Markov langsung pada peubah acak yang bisa bernilai negatif (misal suhu Celsius atau keuntungan/kerugian).</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian aljabar Markov (diskrit dan kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Markov memakai pemisahan integral (atau sigma) menjadi bagian x &lt; a dan x ≥ a tanpa melompati langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang bukti Markov dengan memisahkan domain integrasi atau penjumlahan serta lewat indikator.</p>
  <h4>Poin bahasan</h4><p>Bukti kontinu: integral_0^{inf} x f(x) dx ≥ integral_a^{inf} x f(x) dx ≥ a integral_a^{inf} f(x) dx; bukti diskrit serupa; kesimpulan pembagian dengan a &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti kontinu: E[X] = integral_0^{inf} x f_X(x) dx ≥ integral_a^{inf} x f_X(x) dx ≥ a integral_a^{inf} f_X(x) dx = a P(X ≥ a), lalu bagi dengan a &gt; 0 [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur 3 ketaksamaan: (1) buang bagian x &lt; a (aman karena x f(x) ≥ 0); (2) ganti x dengan batas bawah a pada selang x ≥ a; (3) keluarkan konstanta a lalu kenali integral sisa sebagai P(X ≥ a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk peubah diskrit X dalam {0, 1, 2, ...}, E[X] = sum_{x=0}^{inf} x p(x) ≥ sum_{x=a}^{inf} x p(x) ≥ a sum_{x=a}^{inf} p(x) = a P(X ≥ a). Membaca kembali tiap tanda ≥ memperjelas tepat kapan tanda = terjadi. Latihan: di langkah mana syarat X ≥ 0 mutlak dipakai? (Saat membuang suku x &lt; a).</p>
  <h4>Batas Cakupan</h4><p>Bukti versi teori ukuran Lebesgue setara dengan langkah indikator pada Bab 1C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan secara transparan kapan batas Markov mencapai kesamaan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Membagi kedua sisi dengan a tanpa memastikan a &gt; 0 (bila a &lt; 0 arah pertidaksamaan harus berbalik).</p>
  </details>
  <details>
  <summary><h3>C. Bentuk Markov yang diperumum untuk fungsi naik tak-negatif</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Markov ke peubah g(X) ≥ 0 (seperti X^2, |X|^r, atau e^{tX}) untuk memperoleh batas ekor yang jauh lebih tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan P(X ≥ a) ≤ E[g(X)] / g(a) untuk sebarang fungsi tak-negatif dan tak-turun g.</p>
  <h4>Poin bahasan</h4><p>Substitusi Y = g(X) ≥ 0; g(x) ≥ g(a) saat x ≥ a; kasus khusus g(x) = x^p (batas momen orde p); kasus khusus g(x) = e^{tx} (batas Chernoff).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak X (boleh negatif!) dan fungsi g tak-negatif yang tak-turun pada daerah dukungan, serta a dengan g(a) &gt; 0, berlaku P(X ≥ a) ≤ E[g(X)] / g(a) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pilih g(x) yang tak-negatif dan meningkat pada [a, inf); (2) hitung E[g(X)]; (3) bagi dengan g(a).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ≥ 0 dengan E[X] = 1 dan E[X^2] = 2 (seperti Eksponensial(1)), batas Markov biasa P(X ≥ 4) ≤ 1/4 = 0,25. Dengan g(x) = x^2: P(X ≥ 4) ≤ E[X^2]/16 = 2/16 = 0,125 (2 kali lebih tajam!). Latihan: jika E[X^3] = 6 untuk X ≥ 0, hitung batas P(X ≥ 4) memakai g(x) = x^3 (hasil: 6/64 = 0,09375).</p>
  <h4>Batas Cakupan</h4><p>Penerapan khusus g(x) = e^{tx} dibahas lebih rinci pada Bab 10C.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Markov biasa ke Chebyshev (Bab 4) dan Chernoff (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Memakai g(x) = x^2 untuk P(X ≥ a) pada peubah yang bisa negatif dengan a &gt; 0 tanpa menyadari |X| ≥ a juga termasuk kejadian X ≤ -a.</p>
  </details>
  <details>
  <summary><h3>D. Kapan Ketidaksetaraan Markov mencapai kesamaan (tightness)</h3></summary>
  <p><strong>Catatan:</strong> Membangun distribusi dua titik ekstrem yang membuktikan batas Markov tidak dapat diperbaiki lagi tanpa informasi tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun distribusi diskrit dua titik {0, a} di mana P(X ≥ a) persis sama dengan E[X]/a.</p>
  <h4>Poin bahasan</h4><p>Analisis syarat kesamaan dari bukti Bab 2B: nol massa di (0, a) dan nol massa di (a, inf); distribusi P(X = a) = mu/a, P(X = 0) = 1 - mu/a; bukti optimalitas Markov.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ≥ mu &gt; 0, kesamaan P(X ≥ a) = mu/a tercapai jika dan hanya jika X hanya mengambil nilai 0 dan a, dengan P(X = a) = mu/a dan P(X = 0) = 1 - mu/a [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesamaan: agar semua tanda ≥ di bukti menjadi =, seluruh massa di (0, a) harus 0 dan seluruh massa di x &gt; a juga harus 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal mu = 2 dan a = 10. Pilih X dengan P(X = 0) = 0,8 dan P(X = 10) = 0,2. Maka X ≥ 0, E[X] = 0(0,8) + 10(0,2) = 2, dan P(X ≥ 10) = 0,20 = 2/10 (persis sama dengan batas Markov!). Latihan: konstruksikan peubah acak X ≥ 0 dengan E[X] = 3 sehingga P(X ≥ 5) = 0,60 (hasil: P(X=5)=0,6; P(X=0)=0,4).</p>
  <h4>Batas Cakupan</h4><p>Ini membuktikan Markov adalah batas terbaik (sharp) bila hanya X ≥ 0 dan E[X] yang diketahui.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis ketatnya batas secara komparatif pada Bab 6 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyangka batas Markov selalu longgar karena tidak pernah melihat distribusi dua titik ekstremnya.</p>
  </details>
  <details>
  <summary><h3>E. Markov terbalik untuk peubah terbatas atas X ≤ M</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan trik transformasi Y = M - X ≥ 0 agar Markov dapat dipakai untuk membatasi peluang nilai yang terlalu kecil (ekor kiri).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan P(X ≤ c) ≤ (M - E[X]) / (M - c) untuk peubah yang terbatas di atas oleh M.</p>
  <h4>Poin bahasan</h4><p>Transformasi Y = M - X ≥ 0; E[Y] = M - mu; konversi kejadian X ≤ c menjadi Y ≥ M - c; aplikasi pada nilai ujian (M = 100) atau efisiensi mesin (M = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ≤ M hampir pasti dan c &lt; M, maka dengan menerapkan Markov pada Y = M - X ≥ 0 diperoleh P(X ≤ c) ≤ (M - E[X]) / (M - c) [S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan batas atas eksak M diketahui; (2) ubah {X ≤ c} menjadi {M - X ≥ M - c}; (3) terapkan Markov dengan E[M - X] = M - mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nilai ujian X dalam [0, 100] memiliki rata-rata kelas E[X] = 78. Berapa batas atas peluang mahasiswa mendapat nilai ≤ 40? Dengan M = 100 dan c = 40: P(X ≤ 40) ≤ (100 - 78)/(100 - 40) = 22/60 ≈ 0,3667. Artinya minimal 63,3% kelas mendapat nilai di atas 40. Latihan: bila efisiensi mesin X ≤ 1 memiliki E[X] = 0,92, hitung batas atas P(X ≤ 0,80) (hasil: 0,08/0,20 = 0,40).</p>
  <h4>Batas Cakupan</h4><p>Syarat c &lt; M wajib agar penyebut positif.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk soal cerita jaminan mutu batas bawah pada Bab 15 [S3, Sec. 5.1].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Markov langsung pada X untuk membatasi P(X ≤ c) padahal Markov hanya membatasi ekor kanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh penerapan Markov</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan Markov pada beragam konteks nyata: waktu antrean, penghasilan, distribusi diskrit/kontinu baku, serta variasi dua sisi dengan nilai mutlak.</p>
  <details>
  <summary><h3>A. Markov pada data pendapatan, biaya, dan waktu tunggu</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Markov pada besaran ekonomi dan operasional yang secara alami tak-negatif untuk mendapatkan plafon risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kalimat masalah dunia nyata menjadi batas Markov yang informatif dan mengecek apakah batasnya trivial.</p>
  <h4>Poin bahasan</h4><p>Pendapatan harian, lama antrean, konsumsi listrik; konversi ke kelipatan mean k*mu; interpretasi fraksi populasi yang mungkin melampaui ambang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang besaran tak-negatif dengan rata-rata mu &gt; 0, proporsi populasi yang nilainya mencapai minimal k kali rata-rata tidak pernah melebihi 1/k [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi X ≥ 0 -&gt; catat mu -&gt; hitung k = a/mu -&gt; laporkan P(X ≥ a) ≤ 1/k dan komplemennya P(X &lt; a) ≥ 1 - 1/k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rata-rata waktu tunggu di klinik adalah 15 menit. Paling banyak berapa persen pasien menunggu ≥ 60 menit? k = 60/15 = 4, sehingga P(X ≥ 60) ≤ 1/4 = 25%. Sebaliknya, minimal 75% pasien menunggu kurang dari 60 menit. Latihan: jika rata-rata tagihan listrik Rp300.000, berapa batas atas peluang tagihan ≥ Rp900.000? (hasil: ≤ 1/3 ≈ 33,3%).</p>
  <h4>Batas Cakupan</h4><p>Catatan: Markov tidak memberi tahu rata-rata di antara mereka yang melewati ambang.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi praktis sebelum dibandingkan dengan Chebyshev di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus 1/k pada nilai k &lt; 1 sehingga menyatakan peluang lebih dari 100%.</p>
  </details>
  <details>
  <summary><h3>B. Markov pada sebaran Binomial dan Poisson</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan batas Markov terhadap peluang eksak pada peubah cacah klasik Binomial(n, p) dan Poisson(lambda).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio batas Markov dibanding peluang eksak untuk melihat kapan Markov cukup baik dan kapan terlalu longgar.</p>
  <h4>Poin bahasan</h4><p>Binomial(n, p): P(X ≥ a) ≤ np/a; Poisson(lambda): P(X ≥ a) ≤ lambda/a; perbandingan numerik eksak vs batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Binomial(n, p), P(X ≥ a) ≤ np/a; untuk X ~ Poisson(lambda), P(X ≥ a) ≤ lambda/a (untuk a &gt; 0) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas Markov dulu secara cepat, lalu bandingkan dengan tabel atau jumlah PMF eksak untuk mengevaluasi faktor kelonggaran (batas / eksak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Poisson(3), hitung P(X ≥ 6). Batas Markov: 3/6 = 0,50. Nilai eksak: 1 - sum_{k=0}^5 e^{-3} 3^k / k! ≈ 1 - 0,9161 = 0,0839. Batas Markov valid namun sekitar 5,96 kali lebih besar dari nilai eksak. Latihan: untuk X ~ Binomial(10; 0,2), hitung batas Markov P(X ≥ 5) (hasil: 2/5 = 0,40; eksak ≈ 0,0328).</p>
  <h4>Batas Cakupan</h4><p>Batas Poisson lebih tajam dapat diperoleh lewat Chernoff pada Bab 10C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kebutuhan informasi varians pada Bab 4 (Chebyshev).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan a = 5 alih-alih nilai batas eksak saat menghitung P(X &gt; 4) (pada peubah bulat, X &gt; 4 sama dengan X ≥ 5!).</p>
  </details>
  <details>
  <summary><h3>C. Markov pada sebaran Eksponensial dan Uniform</h3></summary>
  <p><strong>Catatan:</strong> Menguji batas Markov pada dua distribusi kontinu sederhana yang peluang eksaknya dapat dihitung dengan rumus satu baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan kelonggaran Markov sebagai fungsi dari k = a/mu pada Eksponensial dan Uniform.</p>
  <h4>Poin bahasan</h4><p>Eksponensial(lambda): eksak e^{-k} vs Markov 1/k; Uniform(0, b): eksak 1 - k/2 vs Markov 1/k (k ≤ 2); titik k = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Eksponensial(lambda) dengan a = k/lambda (k &gt; 0), peluang eksak adalah e^{-k} sedangkan batas Markov adalah 1/k [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel k = 1, 2, 3, 4, 5 untuk melihat peluruhan eksponensial e^{-k} jauh mengalahkan peluruhan harmonik 1/k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(lambda), pada k = 1 eksak e^{-1} ≈ 0,368 vs Markov 1,00; pada k = 2 eksak e^{-2} ≈ 0,135 vs Markov 0,50; pada k = 3 eksak e^{-3} ≈ 0,050 vs Markov 0,333; pada k = 5 eksak e^{-5} ≈ 0,0067 vs Markov 0,20. Untuk X ~ U(0, 2) (mu = 1), pada k = 1,5 eksak 0,25 vs Markov 0,667; pada k = 2,5 eksak 0 vs Markov 0,40. Latihan: pada k berapa Markov mulai memberi informasi (&lt; 1)? (hasil: k &gt; 1).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk Uniform dengan ujung kiri ≥ 0.</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan perbandingan visual langsung dengan Chebyshev di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Markov pada U(-1, 1) (melanggar syarat X ≥ 0).</p>
  </details>
  <details>
  <summary><h3>D. Markov pada nilai mutlak |X| untuk peubah bertanda</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara sah menggunakan Markov pada peubah acak bertanda X (bisa negatif) dengan membungkusnya menjadi |X| ≥ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan P(|X| ≥ a) ≤ E[|X|] / a serta memakainya ketika varians tidak eksis (hanya mean mutlak ada).</p>
  <h4>Poin bahasan</h4><p>Transformasi Y = |X| ≥ 0; E[|X|] berhingga; kasus ketika E[X^2] = inf sehingga Chebyshev gagal tetapi Markov pada |X| tetap berhasil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak X (boleh bernilai negatif) dengan E[|X|] &lt; inf dan a &gt; 0, berlaku P(|X| ≥ a) ≤ E[|X|] / a [S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika soal memberi E[|X - mu|] (mean absolute deviation, MAD), langsung peroleh P(|X - mu| ≥ c) ≤ MAD / c tanpa perlu mengetahui varians.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu kesalahan pengukuran X memiliki rata-rata simpangan mutlak E[|X|] = 0,4 mm tanpa diketahui variansnya. Dengan Markov pada |X|: P(|X| ≥ 2 mm) ≤ 0,4/2 = 0,20. Artinya minimal 80% pengukuran meleset kurang dari 2 mm. Latihan: jika E[|X - 10|] = 1,5, hitung batas atas P(|X - 10| ≥ 6) (hasil: 1,5/6 = 0,25).</p>
  <h4>Batas Cakupan</h4><p>Jika E[X^2] tersedia, Chebyshev biasanya jauh lebih ketat untuk ambang besar.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif ampuh ketika distribusi berekor agak tebal memiliki MAD berhingga tetapi varians tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Mengganti E[|X|] dengan |E[X]| (padahal |E[X]| ≤ E[|X|] karena pembatalan tanda!).</p>
  </details>
  <details>
  <summary><h3>E. Markov pada ekspektasi fungsi biaya dan risiko batas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Markov pada peubah turunan positif seperti kerugian finansial L = max(X - d, 0) atau beban puncak daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memodelkan batas peluang melebihi ambang kerugian dari informasi rata-rata kerugian berlebih.</p>
  <h4>Poin bahasan</h4><p>Variabel kerugian berlebih L = max(X - d, 0) ≥ 0; P(X ≥ d + c) = P(L ≥ c) ≤ E[L]/c; contoh asuransi dan kapasitas jaringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah X dan ambang deduktibel d, L = max(X - d, 0) selalu ≥ 0 sehingga P(X ≥ d + c) ≤ E[max(X - d, 0)] / c untuk c &gt; 0 [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Trik pergeseran: bila X bisa negatif tetapi diketahui rata-rata kelebihan di atas ambang d, terapkan Markov pada max(X - d, 0) alih-alih X.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu sistem listrik kadang mengalami lonjakan beban di atas kapasitas normal d = 100 MW. Rata-rata kelebihan beban E[max(X - 100, 0)] = 2 MW. Berapa batas atas peluang beban mencapai ≥ 120 MW (kelebihan ≥ 20 MW)? P(X ≥ 120) ≤ 2/20 = 0,10 (10%). Latihan: jika E[max(X - 50, 0)] = 1, berapa batas atas P(X ≥ 55)? (hasil: 0,20).</p>
  <h4>Batas Cakupan</h4><p>Pemodelan premi excess-of-loss asuransi lengkap berada di ilmu aktuaria.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk aplikasi rekayasa dan mutu pada Bab 15 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan E[max(X - d, 0)] dengan max(E[X] - d, 0) (keliru menurut Jensen di Bab 7!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ketidaksetaraan Chebyshev</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Ketidaksetaraan Chebyshev yang memanfaatkan mean mu dan varians sigma^2 untuk membatasi penyimpangan dua sisi |X - mu| pada sebarang peubah acak.</p>
  <details>
  <summary><h3>A. Pernyataan, syarat, dan dua bentuk ekuivalen Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan Chebyshev dalam bentuk jarak mutlak c dan dalam bentuk kelipatan simpangan baku k*sigma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan Chebyshev secara lengkap dan menyebutkan bahwa ia tidak menuntut syarat X ≥ 0.</p>
  <h4>Poin bahasan</h4><p>Syarat E[X^2] &lt; inf (mean mu dan varians sigma^2 ada); tidak butuh X ≥ 0; bentuk c: P(|X - mu| ≥ c) ≤ sigma^2/c^2; bentuk k: P(|X - mu| ≥ k sigma) ≤ 1/k^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak X dengan mean mu dan varians sigma^2 &lt; inf, serta setiap c &gt; 0 dan k &gt; 0: P(|X - mu| ≥ c) ≤ sigma^2 / c^2 dan P(|X - mu| ≥ k sigma) ≤ 1 / k^2 [S1, Sec. 8.2; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi dua langkah: (1) pastikan mu dan sigma diketahui; (2) bila soal memberi batas rentang [mu - c, mu + c], hitung k = c/sigma lalu laporkan P(|X - mu| ≥ k sigma) ≤ 1/k^2 atau P(|X - mu| &lt; k sigma) ≥ 1 - 1/k^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk k = 2, paling banyak 1/4 = 25% nilai berjarak ≥ 2 sigma dari mu (jadi minimal 75% di dalam mu ± 2 sigma). Untuk k = 3, minimal 8/9 ≈ 88,89% di dalam mu ± 3 sigma. Untuk k = 4, minimal 15/16 = 93,75% di dalam mu ± 4 sigma. Latihan: jika mu = 50 dan sigma = 4, tentukan batas bawah P(42 &lt; X &lt; 58) (hasil: k = 2, ≥ 75%).</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk distribusi tanpa varians berhingga seperti Cauchy.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung dari seluruh perhitungan rentang toleransi pada Bab 5, 14, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan k atau sigma sehingga menulis sigma / c^2 atau 1 / k.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian Chebyshev dari Ketidaksetaraan Markov</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Chebyshev dalam dua baris bersih dengan menerapkan Markov pada peubah tak-negatif Y = (X - mu)^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan Chebyshev langsung dari Markov tanpa menghafal rumus terpisah.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi kejadian {|X - mu| ≥ c} = {(X - mu)^2 ≥ c^2}; sifat (X - mu)^2 ≥ 0; E[(X - mu)^2] = Var(X) = sigma^2; aplikasi Markov.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena (X - mu)^2 ≥ 0 dan E[(X - mu)^2] = sigma^2, maka P(|X - mu| ≥ c) = P((X - mu)^2 ≥ c^2) ≤ E[(X - mu)^2] / c^2 = sigma^2 / c^2 [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan mengapa syarat X ≥ 0 hilang: karena kita mengkuadratkan (X - mu), hasilnya selalu tak-negatif untuk semua X real.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ N(0, 1) (mu = 0, sigma = 1), terapkan Markov pada Z^2 ~ chi^2(1) dengan E[Z^2] = 1: P(|Z| ≥ 3) = P(Z^2 ≥ 9) ≤ 1/9 ≈ 0,1111 (bandingkan eksak 0,0027). Latihan: jika kita memakai Markov pada Z^4 (E[Z^4] = 3), berapa batas P(|Z| ≥ 3)? (hasil: 3/81 = 1/27 ≈ 0,0370, jauh lebih tajam!).</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke momen pusat ke-4 ini sering disebut Chebyshev orde keempat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara erat Bab 2A (Markov) dengan seluruh isi Bab 4. [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Menulis E[(X - mu)^2] = mu^2 alih-alih sigma^2.</p>
  </details>
  <details>
  <summary><h3>C. Kapan Ketidaksetaraan Chebyshev mencapai kesamaan (tightness)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun distribusi tiga titik simetris {-k sigma, 0, +k sigma} yang mencapai batas Chebyshev persis sama dengan 1/k^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa Chebyshev adalah batas terbaik (sharp) bagi kelas peubah yang hanya diketahui mean dan variansnya.</p>
  <h4>Poin bahasan</h4><p>Distribusi ekstrem P(X = mu + k sigma) = P(X = mu - k sigma) = 1/(2 k^2) dan P(X = mu) = 1 - 1/k^2; verifikasi mean = mu dan varians = sigma^2; sifat k ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk k ≥ 1, kesamaan P(|X - mu| ≥ k sigma) = 1/k^2 tercapai oleh peubah diskrit dengan P(X = mu ± k sigma) = 1/(2 k^2) dan P(X = mu) = 1 - 1/k^2 [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: E[X - mu] = 0 oleh simetri; Var(X) = 2 * (k^2 sigma^2) * 1/(2 k^2) = sigma^2; P(|X - mu| ≥ k sigma) = 2 * 1/(2 k^2) = 1/k^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mu = 0, sigma = 1, dan k = 2, pilih P(X = -2) = 1/8; P(X = 0) = 3/4; P(X = 2) = 1/8. Cek: E[X] = 0; E[X^2] = 4(1/8) + 4(1/8) = 1; P(|X| ≥ 2) = 1/4 = 1/2^2 (persis sama!). Latihan: konstruksikan distribusi ekstrem untuk mu = 10, sigma = 2, k = 3 (hasil: nilai 4, 10, 16 dengan peluang 1/18, 16/18, 1/18).</p>
  <h4>Batas Cakupan</h4><p>Untuk distribusi yang diketahui unimodal, batas dapat diperketat oleh Gauss-Vysochanskij-Petunin (disebut singkat di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa tanpa informasi bentuk kurva, 1/k^2 tidak bisa diturunkan lagi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Chebyshev keliru hanya karena nilainya 0,25 jauh di atas nilai Normal 0,0455 pada k = 2.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaksetaraan Cantelli (Chebyshev satu sisi)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan versi satu sisi Chebyshev yang selalu lebih ketat dari Chebyshev dua sisi untuk batas ekor kanan maupun kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas P(X - mu ≥ c) ≤ sigma^2 / (sigma^2 + c^2) atau 1 / (1 + k^2) dengan tepat.</p>
  <h4>Poin bahasan</h4><p>Rumus Cantelli: P(X - mu ≥ c) ≤ sigma^2 / (sigma^2 + c^2); bentuk k: 1/(1 + k^2); bukti singkat mengoptimalkan parameter u &gt; 0 pada Markov (X - mu + u)^2; ekor kiri serupa.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak X dengan mean mu dan varians sigma^2 &lt; inf serta c &gt; 0 (k = c/sigma), berlaku Ketidaksetaraan Cantelli: P(X - mu ≥ c) ≤ sigma^2 / (sigma^2 + c^2) = 1 / (1 + k^2) [S2, Sec. 10.1; S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila soal hanya menanyakan SATU sisi (misal P(X ≥ mu + c) saja atau P(X ≤ mu - c) saja), pakai Cantelli karena 1/(1+k^2) selalu lebih kecil dari 1/k^2!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk k = 1, Chebyshev dua sisi memberi 1/1 = 1 (trivial!), sedangkan Cantelli satu sisi memberi 1/(1 + 1) = 0,50 (langsung informatif!). Untuk k = 2, Cantelli memberi 1/5 = 0,20 vs Chebyshev 0,25. Untuk k = 3, Cantelli memberi 1/10 = 0,10 vs Chebyshev 0,1111. Latihan: bila mu = 100, sigma = 10, hitung batas Cantelli untuk P(X ≥ 115) (hasil: k = 1,5 -&gt; 1/3,25 ≈ 0,3077).</p>
  <h4>Batas Cakupan</h4><p>Bukan 1/(2 k^2)! Pembagian dua hanya sah bila sebaran diketahui simetris di sekitar mu.</p>
  <h4>Keterkaitan</h4><p>Sangat tajam pada kajian kasus pengukuran satu sisi Bab 18 dan perbandingan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi batas Chebyshev 1/k^2 dengan 2 untuk mendapat batas satu sisi tanpa asumsi simetri!</p>
  </details>
  <details>
  <summary><h3>E. Chebyshev pada rata-rata sampel dan bukti WLLN</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Chebyshev pada X-bar_n = (X_1 + ... + X_n)/n untuk memperoleh hukum bilangan besar lemah dan rumus ukuran sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran sampel n minimum agar P(|X-bar_n - mu| ≥ eps) ≤ alpha terpenuhi tanpa mengetahui sebaran asal.</p>
  <h4>Poin bahasan</h4><p>Var(X-bar_n) = sigma^2 / n; substitusi ke Chebyshev memberi P(|X-bar_n - mu| ≥ eps) ≤ sigma^2 / (n eps^2); penyelesaian n ≥ sigma^2 / (alpha eps^2).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X_1, ..., X_n i.i.d. dengan mean mu dan varians sigma^2 &lt; inf, berlaku P(|X-bar_n - mu| ≥ eps) ≤ sigma^2 / (n eps^2) [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus ukuran sampel aman: n ≥ ceil(sigma^2 / (alpha * eps^2)). Untuk proporsi Bernoulli p dengan varians p(1-p) ≤ 1/4, gunakan batas aman n ≥ ceil(1 / (4 * alpha * eps^2)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk mengestimasi proporsi pemilih p dengan galat eps = 0,05 dan tingkat kepercayaan 95% (alpha = 0,05), Chebyshev memakai varians terburuk 0,25: n ≥ 0,25 / (0,05 * 0,0025) = 2000 responden. (Dengan hampiran Normal CLT cukup ~ 385 responden.) Latihan: berapa n minimum untuk mean dengan sigma = 6, eps = 2, alpha = 0,10? (hasil: 36 / 0,4 = 90).</p>
  <h4>Batas Cakupan</h4><p>Batas Chebyshev untuk n bersifat konservatif (lebih besar dari yang disyaratkan CLT).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan rancangan ukuran sampel pada Bab 17 [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sigma (bukan sigma^2) pada pembilang rumus n ≥ sigma^2 / (alpha eps^2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Contoh penerapan Chebyshev</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji Ketidaksetaraan Chebyshev dan Cantelli pada skenario klasik: data tak-simetris, sebaran Normal (aturan empiris), Binomial, dan rentang nilai ujian.</p>
  <details>
  <summary><h3>A. Aturan empiris 68-95-99,7 (Normal) versus jaminan Chebyshev</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara langsung persentase rentang k*sigma dari sebaran Normal baku terhadap jaminan universal Chebyshev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan fundamental antara aturan empiris Normal dan batas universal Chebyshev.</p>
  <h4>Poin bahasan</h4><p>Tabel k = 1, 1,5, 2, 2,5, 3, 4; Chebyshev (0%, 55,6%, 75%, 84%, 88,9%, 93,8%) vs Normal (68,3%, 86,6%, 95,4%, 98,8%, 99,7%, 99,99%).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ N(mu, sigma^2), peluang eksak berada dalam mu ± k sigma jauh melebihi batas bawah Chebyshev 1 - 1/k^2 [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aturan praktis: bila Anda yakin data berbentuk lonceng simetris Normal, gunakan 68-95-99,7; bila distribusi tidak diketahui atau miring, gunakan jaminan Chebyshev 0-75-89.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada k = 2, Normal menjamin 95,45% data di dalam mu ± 2 sigma, sedangkan Chebyshev hanya dapat menjamin minimal 75% untuk sebarang sebaran. Pada k = 3, Normal menjamin 99,73% sedangkan Chebyshev menjamin 88,89%. Latihan: pada nilai k berapa Chebyshev pertama kali menjamin minimal 90% data di dalam rentang pusat? (hasil: 1/k^2 ≤ 0,10 -&gt; k ≥ akar(10) ≈ 3,162).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup uji normalitas statistik.</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan utama saat merancang toleransi mutu di Bab 15 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Mengutip angka 95% pada rentang ±2 sigma tanpa mengecek apakah datanya benar-benar berdistribusi Normal.</p>
  </details>
  <details>
  <summary><h3>B. Chebyshev pada sebaran yang sangat miring (Eksponensial)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa Chebyshev tetap akurat bahkan pada distribusi yang sama sekali tidak simetris dan meleset jauh dari lonceng Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan peluang eksak P(|X - mu| ≥ k sigma) untuk Eksponensial(1) melawan batas Chebyshev dan Cantelli.</p>
  <h4>Poin bahasan</h4><p>Eksponensial(1): mu = 1, sigma = 1; rentang [1-k, 1+k]; untuk k ≥ 1 sisi kiri 1 - k ≤ 0 sehingga peluang eksak murni dari ekor kanan e^{-(1+k)}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Eksponensial(1) dan k ≥ 1, karena X ≥ 0 maka P(|X - 1| ≥ k) = P(X ≥ 1 + k) = e^{-(1+k)} ≤ 1/k^2 [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi k = 1, 2, 3, 4 dan bandingkan kolom eksak vs Chebyshev vs Cantelli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada k = 1: eksak e^{-2} ≈ 0,1353 vs Chebyshev 1,00 vs Cantelli 0,50. Pada k = 2: eksak e^{-3} ≈ 0,0498 vs Chebyshev 0,25 vs Cantelli 0,20. Pada k = 3: eksak e^{-4} ≈ 0,0183 vs Chebyshev 0,1111 vs Cantelli 0,10. Pada k = 4: eksak e^{-5} ≈ 0,0067 vs Chebyshev 0,0625 vs Cantelli 0,0588. Latihan: mengapa sisi kiri tidak menyumbang peluang pada k = 2? (Karena 1 - 2 = -1 &lt; 0).</p>
  <h4>Batas Cakupan</h4><p>Pola yang sama berlaku untuk distribusi Gamma miring kanan lainnya.</p>
  <h4>Keterkaitan</h4><p>Membuktikan kekuatan Cantelli pada ekor kanan sebaran miring.</p>
  <h4>Kesalahan umum</h4><p>Menghitung peluang eksak dua sisi Eksponensial sebagai 2 * P(X ≥ 1 + k).</p>
  </details>
  <details>
  <summary><h3>C. Chebyshev pada sebaran seragam Uniform(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Menguji Chebyshev pada distribusi berekor sangat tipis (dukungan terbatas) agar terlihat bagaimana peluang eksak langsung menyentuh nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas Chebyshev dan peluang eksak pada Uniform(0, 1) untuk k = 1, akar(3), dan 2.</p>
  <h4>Poin bahasan</h4><p>U(0, 1): mu = 0,5, sigma = 1/akar(12) ≈ 0,2887; batas maksimum |X - mu| adalah 0,5 = akar(3) sigma ≈ 1,732 sigma.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ U(a, b), seluruh nilai pasti terletak dalam mu ± akar(3) sigma, sehingga P(|X - mu| ≥ k sigma) = 0 untuk semua k &gt; akar(3) ≈ 1,732 [S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk k ≤ akar(3), peluang eksak adalah 1 - k / akar(3), dibandingkan batas Chebyshev 1/k^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk U(0, 1), pada k = 1,5, eksak = 1 - 1,5/1,7321 ≈ 0,1340 vs Chebyshev = 1/2,25 ≈ 0,4444. Pada k = 1,732 (akar(3)), eksak = 0 vs Chebyshev = 1/3 ≈ 0,3333. Pada k = 2, eksak = 0 vs Chebyshev = 0,25. Latihan: hitung batas bawah Chebyshev untuk P(|X - 0,5| &lt; 0,4) pada U(0, 1) (hasil: k = 0,4/0,2887 = 1,386 -&gt; 1 - 1/1,92 ≈ 47,9%).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan contoh ekstrem di mana batas Chebyshev terasa sangat longgar akibat dukungan yang sangat sempit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum pengujian tiga bentuk ekor (tebal, sedang/Normal, tipis/Uniform).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sigma = 1/12 (lupa mengambil akar kuadrat dari varians Uniform!).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung rentang nilai yang pasti memuat minimal 75% atau 90% data</h3></summary>
  <p><strong>Catatan:</strong> Membalik soal Chebyshev: diketahui peluang minimum p, carilah rentang toleransi [mu - c, mu + c] yang menjaminnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lebar setengah rentang c = sigma / akar(1 - p) dari target probabilitas p.</p>
  <h4>Poin bahasan</h4><p>Target p = 1 - 1/k^2 -&gt; k = 1/akar(1 - p); substitusi c = k sigma; contoh p = 0,75 (k=2), p = 0,80 (k=2,236), p = 0,90 (k=3,162), p = 0,95 (k=4,472).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menjamin P(|X - mu| &lt; c) ≥ p dengan 0 &lt; p &lt; 1 tanpa asumsi sebaran, cukup memilih c = sigma / akar(1 - p) [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hafalkan pengali Chebyshev kunci: 75% -&gt; 2 sigma; 80% -&gt; 2,24 sigma; 89% -&gt; 3 sigma; 90% -&gt; 3,16 sigma; 95% -&gt; 4,47 sigma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu proses pengemasan memiliki rata-rata mu = 500 g dan sigma = 2 g. Agar minimal 95% kemasan terjamin berada dalam rentang [500 - c, 500 + c] tanpa asumsi sebaran, dibutuhkan c = 2 / akar(0,05) = 2 * 4,472 = 8,94 g (rentang 491,06 g hingga 508,94 g). Bandingkan bila Normal: cukup 1,96 * 2 = 3,92 g! Latihan: tentukan rentang jaminan minimal 80% (hasil: 500 ± 4,47 g).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan biaya manufaktur dari kedua rentang ini dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada studi kasus spesifikasi mutu Bab 15 [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 1 - 1/k^2 = p tetapi lupa mengambil akar kuadrat sehingga menulis c = sigma / (1 - p).</p>
  </details>
  <details>
  <summary><h3>E. Chebyshev pada jumlah pelemparan koin (Binomial)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa banyak lemparan koin adil yang diperlukan agar frekuensi relatif H_n/n berada dalam 0,5 ± 0,01 dengan peluang ≥ 0,99.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Chebyshev pada proporsi sukses Binomial(n, p)/n untuk kasus terbaik dan kasus terburuk p(1-p) ≤ 0,25.</p>
  <h4>Poin bahasan</h4><p>Proporsi P-hat = X/n; E[P-hat] = p; Var(P-hat) = p(1-p)/n ≤ 1/(4n); batas P(|P-hat - p| ≥ eps) ≤ 1/(4 n eps^2).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ~ Binomial(n, p) dan eps &gt; 0, berlaku P(|X/n - p| ≥ eps) ≤ p(1 - p) / (n eps^2) ≤ 1 / (4 n eps^2) [S1, Sec. 8.2; S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan nilai p jika diketahui; jika p tidak diketahui, pakai nilai maksimum p(1-p) = 0,25 (saat p = 0,5).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk menjamin P(|X/n - 0,5| &lt; 0,01) ≥ 0,99 (alpha = 0,01), substitusi eps = 0,01 dan alpha = 0,01: n ≥ 1 / (4 * 0,01 * 0,0001) = 250.000 lemparan! Jika toleransi dilonggarkan menjadi eps = 0,05, n turun 25 kali lipat menjadi 10.000 lemparan. Latihan: berapa n untuk eps = 0,05 dan alpha = 0,05? (hasil: 2000).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan sifat konservatif Chebyshev yang memberi jaminan pasti meski tidak paling hemat sampel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan secara konkret Bab 4E ke contoh klasik buku teks Ross &amp; Bertsekas.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 1/4 saat menggunakan p(1-p) ≤ 0,25 sehingga menghasilkan n empat kali terlalu besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Membandingkan Markov dan Chebyshev</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan analisis berdampingan antara Markov dan Chebyshev untuk menentukan secara tepat ambang batas kapan salah satu mengungguli yang lain.</p>
  <details>
  <summary><h3>A. Titik potong ketajaman: kapan Chebyshev mengalahkan Markov</h3></summary>
  <p><strong>Catatan:</strong> Menentukan secara aljabar ambang nilai a di mana batas Chebyshev sigma^2/(a - mu)^2 menjadi lebih kecil daripada batas Markov mu/a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung titik potong a* sehingga tidak salah memilih batas yang lebih longgar.</p>
  <h4>Poin bahasan</h4><p>Pertidaksamaan sigma^2/(a - mu)^2 &lt; mu/a; kasus khusus Eksponensial (sigma = mu); analisis untuk koefisien variasi CV = sigma/mu.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ≥ 0 dengan mean mu, varians sigma^2, dan ambang a &gt; mu, Chebyshev lebih ketat dari Markov jika dan hanya jika sigma^2 / (a - mu)^2 &lt; mu / a [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan CV = sigma/mu dan k = a/mu (k &gt; 1): Chebyshev menang saat k * CV^2 &lt; (k - 1)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk CV = 1 (seperti Eksponensial, sigma = mu), pertidaksamaannya k &lt; k^2 - 2k + 1 -&gt; k^2 - 3k + 1 &gt; 0 -&gt; k &gt; (3 + akar(5))/2 ≈ 2,618. Jadi untuk a = 2 mu, MARKOV (1/2 = 0,50) justru lebih ketat dari Chebyshev dua sisi (1/1 = 1,00)! Namun untuk a = 3 mu, Chebyshev (1/4 = 0,25) mengalahkan Markov (1/3 = 0,333). Latihan: untuk CV = 0,5, cek mana yang lebih ketat di k = 2 (Chebyshev: 0,25/1 = 0,25 vs Markov: 0,50 -&gt; Chebyshev menang).</p>
  <h4>Batas Cakupan</h4><p>Untuk satu sisi ekor kanan, Cantelli hampir selalu mengalahkan Chebyshev dua sisi dan sering mengalahkan Markov lebih awal.</p>
  <h4>Keterkaitan</h4><p>Menjadi senjata evaluasi strategis pada Bab 16 (Menaksir ketatnya batas) [S2, Sec. 10.1].</p>
  <h4>Kesalahan umum</h4><p>Mengira Chebyshev selalu lebih ketat dari Markov pada setiap ambang a &gt; mu!</p>
  </details>
  <details>
  <summary><h3>B. Peran koefisien variasi (CV = sigma / mu)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana CV yang kecil membuat Chebyshev sangat tajam, sedangkan CV yang besar membuat Markov lebih berguna pada ambang sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi pemenang antara Markov dan Chebyshev hanya dengan melihat nilai CV = sigma/mu.</p>
  <h4>Poin bahasan</h4><p>CV rendah (0,1–0,3): Chebyshev jauh unggul; CV sedang (1): titik potong di 2,618 mu; CV tinggi (≥ 3): Markov sering lebih baik hingga ambang sangat ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada a = k mu (k &gt; 1), batas Markov adalah 1/k sedangkan batas Chebyshev adalah CV^2 / (k - 1)^2 [S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan cepat: jika CV ≤ 0,5, Chebyshev menang untuk semua k ≥ 1,8; jika CV ≥ 2, selalu hitung keduanya dan ambil min(Markov, Cantelli)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu klaim dengan mu = 10 dan sigma = 30 memiliki CV = 3. Pada ambang a = 40 (k = 4): Markov memberi 1/4 = 0,25; Chebyshev memberi 9/9 = 1,00 (gagal total!); Cantelli memberi 9/18 = 0,50. Markov menang telak di sini! Baru saat k &gt; 11 (a &gt; 110), Chebyshev mulai menyusul. Latihan: pada CV = 2 dan k = 3, hitung Markov vs Cantelli (hasil: Markov 0,333 vs Cantelli 4/8 = 0,50; Markov menang).</p>
  <h4>Batas Cakupan</h4><p>CV hanya terdefinisi dengan baik bila mu &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Membantu pengambilan keputusan praktis pada studi kasus distribusi biaya berat di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan nilai CV dan membuang informasi Markov begitu mengetahui varians.</p>
  </details>
  <details>
  <summary><h3>C. Menggabungkan Markov dan Chebyshev lewat batas minimum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan praktik terbaik: ketika X ≥ 0 serta mu dan sigma^2 diketahui, batas terbaik adalah min(Markov, Cantelli, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun kurva amplop batas gabungan U(a) = min(1, mu/a, sigma^2/(sigma^2 + (a-mu)^2)).</p>
  <h4>Poin bahasan</h4><p>Validitas mengambil nilai minimum dari beberapa batas atas yang valid; kurva amplop piecewise; perbandingan terhadap batas dua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika P(A) ≤ U_1 dan P(A) ≤ U_2 keduanya benar, maka P(A) ≤ min(U_1, U_2) selalu benar [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada setiap soal ekor kanan X ≥ 0 dengan mu dan sigma diketahui: hitung (1) Markov mu/a dan (2) Cantelli sigma^2/(sigma^2 + (a-mu)^2), lalu ambil nilai terkecilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ≥ 0 dengan mu = 10 dan sigma = 10 (CV = 1), kita cek a = 20: Markov = 0,50 dan Cantelli = 100/(100+100) = 0,50 (seri!). Untuk a = 15: Markov = 0,667 vs Cantelli = 100/125 = 0,80 -&gt; ambil 0,667. Untuk a = 30: Markov = 0,333 vs Cantelli = 100/500 = 0,20 -&gt; ambil 0,20. Latihan: mana nilai terkecil untuk a = 25? (hasil: Markov 0,40 vs Cantelli 100/325 = 0,3077 -&gt; ambil 0,3077).</p>
  <h4>Batas Cakupan</h4><p>Untuk batas terbaik mutlak dengan mu dan sigma pada X ≥ 0, tersedia batas Markov-Stieltjes yang berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur baku evaluasi batas pada Bab 16 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan atau merata-ratakan dua batas atas alih-alih mengambil nilai minimumnya.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan domain dukungan dan sensitivitas pencilan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan persyaratan dukungan (X ≥ 0 vs R) serta bagaimana satu pencilan ekstrem memengaruhi E[X] dan Var(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa pencilan ekstrem menghancurkan ketajaman Chebyshev lebih cepat dari Markov.</p>
  <h4>Poin bahasan</h4><p>Dukungan Markov X ≥ 0 vs Chebyshev semua real; sensitivitas kuadrat pada Var(X); kasus data berekor sangat panjang (heavy-tailed).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena varians membobot simpangan dengan kuadrat (x - mu)^2, penambahan satu massa peluang kecil eps di titik M menaikkan E[X] sebesar eps*M tetapi menaikkan Var(X) sebesar eps*M^2 [S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Diagnosis: bila satu atau dua kejadian ekstrem mendongkrak simpangan baku sampel hingga melebihi rata-rata, periksa kembali penggunaan Cantelli vs Markov.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal 99% klaim bernilai 1 juta dan 1% klaim bernilai 100 juta. Mean = 1,99 juta, tetapi E[X^2] = 0,99 + 100 = 100,99 sehingga Var(X) ≈ 97,03 (SD ≈ 9,85 juta, CV ≈ 4,95!). Untuk P(X ≥ 10), Markov memberi 1,99/10 = 0,199 sedangkan Chebyshev memberi &gt; 1. Latihan: berapa peluang eksak P(X ≥ 10) pada contoh itu? (hasil: 0,01).</p>
  <h4>Batas Cakupan</h4><p>Batas tahan pencilan berbasis kuantil berada di cabang Statistika Nonparametrik.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ketatnya batas ke pemahaman struktur ekor sebaran.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Chebyshev gagal karena galat hitung padahal penyebabnya adalah CV ekstrem dari pencilan.</p>
  </details>
  <details>
  <summary><h3>E. Tabel panduan pemilihan: Markov vs Chebyshev vs Cantelli</h3></summary>
  <p><strong>Catatan:</strong> Merangkum matriks keputusan ringkas untuk memilih ketaksamaan paling tepat dalam berbagai kombinasi data yang diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat dengan cepat memilih alat batas optimal hanya dalam lima detik berdasarkan data soal.</p>
  <h4>Poin bahasan</h4><p>Skenario A (hanya X ≥ 0, mu); B (hanya X ≤ M, mu); C (X real, mu, sigma); D (X ≥ 0, mu, sigma, satu sisi); E (X real, MAD); F (MGF diketahui).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan batas optimal memaksimalkan pemanfaatan informasi tersedia: makin banyak asumsi valid makin tajam batasnya [S1, Sec. 8.2; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur cepat: MGF ada -&gt; Chernoff; dua sisi mu &amp; sigma -&gt; Chebyshev; satu sisi mu &amp; sigma -&gt; Cantelli (+ Markov bila X ≥ 0); hanya X ≥ 0 &amp; mu -&gt; Markov; hanya MAD -&gt; Markov pada |X - mu|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: soal memberi 'X ≥ 0, mu = 8, ingin batas P(X ≥ 24)' -&gt; tidak ada sigma, wajib Markov (8/24 = 1/3). Soal memberi 'X sembarang, mu = 8, sigma = 2, ingin P(X ≥ 14)' -&gt; satu sisi, wajib Cantelli (4/(4+36) = 0,10). Soal memberi 'X sembarang, mu = 8, sigma = 2, ingin P(|X-8| ≥ 6)' -&gt; dua sisi, wajib Chebyshev (4/36 = 1/9). Latihan: alat apa untuk 'X ≤ 100, mu = 80, ingin P(X ≤ 40)'? (hasil: Markov terbalik pada 100 - X, ≤ 20/60 = 1/3).</p>
  <h4>Batas Cakupan</h4><p>Matriks lengkap termasuk Jensen dan Cauchy-Schwarz dirangkum di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Markov-Chebyshev dan membuka jembatan ke blok Jensen (Bab 7–8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Chebyshev dua sisi ketika soal secara tegas hanya menanyakan satu ekor kanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Ketidaksetaraan Jensen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi cembung dan cekung serta Ketidaksetaraan Jensen g(E[X]) ≤ E[g(X)] yang sangat luas penggunaannya dalam peluang dan statistika.</p>
  <details>
  <summary><h3>A. Fungsi cembung (convex) dan cekung (concave) serta uji turunan kedua</h3></summary>
  <p><strong>Catatan:</strong> Mengulas definisi geometris garis sekan di atas/bawah kurva dan kriteria praktis g''(x) ≥ 0 atau g''(x) ≤ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji kecembungan atau kecekungan fungsi elementer seperti x^2, 1/x, e^x, ln(x), dan akar(x).</p>
  <h4>Poin bahasan</h4><p>Definisi cembung: garis sekan di atas grafik; cekung: garis sekan di bawah grafik; uji cepat g''(x) ≥ 0 (cembung) dan g''(x) ≤ 0 (cekung); kasus garis singgung penyangga.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi g pada selang I bersifat cembung jika g(w x + (1-w) y) ≤ w g(x) + (1-w) g(y) untuk semua x, y dalam I dan w dalam [0, 1]. Bila g terdiferensialkan dua kali, g cembung jika dan hanya jika g''(x) ≥ 0 pada I [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar hafal cepat: cembung -&gt; x^2, |x|, e^x, x^4, 1/x (pada x &gt; 0), x ln x (pada x &gt; 0); cekung -&gt; ln x (pada x &gt; 0), akar(x) (pada x ≥ 0), -x^2; linier -&gt; ax + b (keduanya).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji g(x) = 1/x pada (0, inf). Turunan pertama g'(x) = -x^{-2}; turunan kedua g''(x) = 2 x^{-3} &gt; 0 untuk semua x &gt; 0 -&gt; cembung ketat! Uji g(x) = ln x: g'(x) = 1/x; g''(x) = -1/x^2 &lt; 0 -&gt; cekung ketat! Latihan: apakah g(x) = e^{-2x} cembung atau cekung? (hasil: g''(x) = 4 e^{-2x} &gt; 0 -&gt; cembung ketat).</p>
  <h4>Batas Cakupan</h4><p>Fungsi cembung tak terdiferensialkan (seperti |x| dan max(x, 0)) tetap cembung lewat definisi garis sekan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk menerapkan teorema Jensen pada subbab B–E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan g(x) = 1/x cembung di seluruh R padahal ia hanya cembung pada (0, inf) dan cekung pada (-inf, 0).</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan dan bukti garis singgung Ketidaksetaraan Jensen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan g(E[X]) ≤ E[g(X)] untuk fungsi cembung dengan meletakkan satu garis singgung penyangga di titik x_0 = E[X].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan kedua arah Jensen (cembung vs cekung) dan membuktikannya memakai garis singgung.</p>
  <h4>Poin bahasan</h4><p>Garis singgung L(x) = g(mu) + m(x - mu); sifat g(x) ≥ L(x) untuk fungsi cembung; pengambilan ekspektasi E[g(X)] ≥ g(mu) + m E[X - mu] = g(mu); pembalikan arah untuk fungsi cekung.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g cembung dan ekspektasi X serta g(X) ada, maka E[g(X)] ≥ g(E[X]). Jika g cekung, maka E[g(X)] ≤ g(E[X]). Kesamaan pada cembung/cekung ketat terjadi hanya jika X konstan [S1, Sec. 8.5; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat bentuk mangkuk U (cembung, seperti x^2): rata-rata nilai fungsi ≥ fungsi dari rata-rata, persis seperti E[X^2] ≥ (E[X])^2 (karena varians ≥ 0!).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh bukti untuk g(x) = e^x: garis singgung di mu adalah L(x) = e^{mu} (1 + x - mu). Karena e^u ≥ 1 + u untuk semua u, didapat e^X ≥ e^{mu} (1 + X - mu). Ambil ekspektasi: E[e^X] ≥ e^{mu} (1 + 0) = e^{E[X]}. Latihan: dengan g(x) = ln x (cekung), apakah E[ln X] ≤ ln E[X] atau ≥? (hasil: ≤).</p>
  <h4>Batas Cakupan</h4><p>Syarat X berada dalam domain selang tempat g cembung/cekung mutlak wajib diperiksa.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan E[1/X] ≥ 1/E[X] dan sifat varians di Bab 8. [S1, Sec. 8.5].</p>
  <h4>Kesalahan umum</h4><p>Membalik arah ketaksamaan Jensen antara fungsi cembung dan cekung.</p>
  </details>
  <details>
  <summary><h3>C. Ketaksamaan klasik dari Jensen: E[1/X], E[e^{tX}], dan E[ln X]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tiga ketaksamaan terkenal sebagai akibat langsung dari Jensen: AM-GM, AM-HM, dan batas bawah MGF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan ketaksamaan rata-rata harmonik, geometrik, dan aritmetik dalam ruang ekspektasi.</p>
  <h4>Poin bahasan</h4><p>g(x) = 1/x -&gt; E[1/X] ≥ 1/E[X] (AM ≥ HM); g(x) = ln x -&gt; exp(E[ln X]) ≤ E[X] (GM ≤ AM); g(x) = e^{tx} -&gt; M_X(t) ≥ e^{t mu}.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X &gt; 0 dengan ekspektasi berhingga: (1) E[1/X] ≥ 1 / E[X]; (2) E[ln X] ≤ ln E[X]; dan untuk semua X dengan MGF ada: (3) M_X(t) ≥ e^{t E[X]} [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hafalkan dengan contoh X dalam {1, 4} peluang sama 0,5: mu = 2,5; HM = 1 / (0,5*(1 + 0,25)) = 1,6; GM = akar(4) = 2,0. Urutan jelas: HM (1,6) ≤ GM (2,0) ≤ AM (2,5)!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kecepatan pergi 40 km/jam dan pulang 60 km/jam masing-masing 1 jam (rata-rata aritmetik = 50), atau menempuh jarak sama 120 km pergi-pulang memakan waktu 3 + 2 = 5 jam sehingga rata-rata harmonik = 240/5 = 48 km/jam (lebih kecil dari 50!). Dari Jensen: E[1/V] ≥ 1/E[V] -&gt; 1/E[1/V] ≤ E[V]. Latihan: untuk X ~ U(1, 3), bandingkan E[1/X] = 0,5 ln 3 ≈ 0,5493 dengan 1/E[X] = 0,50 (cocok: 0,5493 &gt; 0,50).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan ketaksamaan AM-GM multi-variabel umum cukup dari peubah diskrit seragam.</p>
  <h4>Keterkaitan</h4><p>Memperkuat validasi MGF (Buku 16) yang wajib memenuhi M_X(t) ≥ e^{t mu}.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan E[1/X] = 1/E[X] untuk kecepatan atau laju acak.</p>
  </details>
  <details>
  <summary><h3>D. Ketaksamaan Jensen bersyarat (conditional Jensen)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Jensen ke ekspektasi bersyarat E[g(X)|Y] untuk menjelaskan mengapa pemrosesan data rata-rata tidak melampaui informasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan dan menerapkan g(E[X|Y]) ≤ E[g(X)|Y] untuk fungsi cembung.</p>
  <h4>Poin bahasan</h4><p>Penggantian E[.] menjadi E[.|Y]; konsekuensi pada penurunan kuadrat galat taksiran; aplikasi singkat ke martingal sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika g cembung dan ekspektasi bersyarat ada, maka g(E[X | Y]) ≤ E[g(X) | Y] hampir pasti [S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ekspektasi luar kedua sisi untuk melihat hubungan E[g(E[X|Y])] ≤ E[g(X)] (contohnya bila g(u) = u^2, E[(E[X|Y])^2] ≤ E[X^2]).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk g(u) = u^2 (cembung), Jensen bersyarat memberi (E[X|Y])^2 ≤ E[X^2|Y]. Mengambil ekspektasi total: E[(E[X|Y])^2] ≤ E[X^2], yang ekuivalen dengan Var(E[X|Y]) ≤ Var(X) (bagian tak-negatif dari hukum varians total!). Latihan: bila g(u) = |u| (cembung), bandingkan |E[X|Y]| dengan E[|X||Y] (hasil: |E[X|Y]| ≤ E[|X||Y]).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal teori ukuran untuk ekspektasi bersyarat berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke sifat varians bersyarat di Buku 13 dan bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira E[g(X)|Y] selalu sama dengan g(E[X|Y]).</p>
  </details>
  <details>
  <summary><h3>E. Kesenjangan Jensen (Jensen gap) dan aproksimasi Taylor orde 2</h3></summary>
  <p><strong>Catatan:</strong> Menaksir seberapa besar selisih E[g(X)] - g(mu) memakai turunan kedua g''(mu) dan varians sigma^2 (metode delta).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung hampiran cepat E[g(X)] ≈ g(mu) + 0,5 g''(mu) sigma^2 untuk varians kecil.</p>
  <h4>Poin bahasan</h4><p>Ekspansi Taylor g(X) di sekitar mu; pengambilan ekspektasi membatalkan suku g'(mu)(X - mu); kesenjangan Jensen ≈ 0,5 g''(mu) sigma^2; kecocokan tanda dengan kecembungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk varians kecil dan g cukup mulus di sekitar mu, kesenjangan Jensen dihampiri oleh E[g(X)] - g(mu) ≈ (1/2) g''(mu) Var(X) [S5, Sec. 5.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) hitung mu dan sigma^2; (2) evaluasi g(mu) dan g''(mu); (3) tambahkan koreksi 0,5 g''(mu) sigma^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ U(0, 2) (mu = 1, Var = 1/3) dan g(x) = ln x (g''(1) = -1), hampiran Taylor memberi E[ln X] ≈ ln(1) + 0,5*(-1)*(1/3) = -1/6 ≈ -0,1667. Nilai eksak: (1/2) integral_0^2 ln x dx = ln(2) - 1 ≈ -0,3069 (sama-sama negatif, namun varians cukup besar sehingga suku orde 4 ikut berperan). Untuk X ~ U(0,8; 1,2) (Var = 0,0133), hampiran -0,00667 sangat dekat dengan eksak -0,00675! Latihan: berapa hampiran E[1/X] jika mu = 2, sigma^2 = 0,04? (g''(2) = 2/8 = 0,25 -&gt; 0,5 + 0,005 = 0,505).</p>
  <h4>Batas Cakupan</h4><p>Analisis konvergensi asimtotik metode delta dibahas penuh di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan kuantitatif menuju Bab 8 (Jensen pada varians).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hampiran orde dua pada data dengan varians sangat besar atau dekat titik singularitas x = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Jensen pada varian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkhususkan aplikasi Jensen pada momen kedua, varians, ketaksamaan E[X^2] ≥ (E[X])^2, ketaksamaan akar varians E[|X-mu|] ≤ sigma, dan bias estimator.</p>
  <details>
  <summary><h3>A. Membuktikan non-negativitas varians dan E[X^2] ≥ (E[X])^2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa fakta dasar Var(X) ≥ 0 merupakan kasus istimewa paling terkenal dari Ketidaksetaraan Jensen untuk g(x) = x^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan E[X^2] ≥ (E[X])^2 serta memahami syarat kesamaan X konstan.</p>
  <h4>Poin bahasan</h4><p>Fungsi cembung ketat g(x) = x^2; selisih E[X^2] - (E[X])^2 = Var(X) adalah kesenjangan Jensen eksak; kesamaan hanya bila P(X = mu) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan g(x) = x^2 (g''(x) = 2 &gt; 0), Jensen memberi E[X^2] ≥ (E[X])^2, sehingga Var(X) = E[X^2] - (E[X])^2 ≥ 0 [S1, Sec. 8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa untuk g(x) = x^2, hampiran Taylor Bab 7E menjadi EKSAK karena semua turunan orde ≥ 3 nol!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal seorang siswa menghitung E[X] = 5 dan E[X^2] = 20 pada sebuah soal. Menurut Jensen, E[X^2] ≥ 5^2 = 25. Karena 20 &lt; 25, hasil perhitungan tersebut pasti salah! Latihan: kapan E[X^2] = (E[X])^2? (hasil: ketika X konstan hampir pasti, Var(X) = 0).</p>
  <h4>Batas Cakupan</h4><p>Merupakan uji sanitasi paling cepat pada setiap soal momen.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembandingan momen orde dua pada Bab 9 (Cauchy-Schwarz).</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan sehingga keliru mengira (E[X])^2 ≥ E[X^2].</p>
  </details>
  <details>
  <summary><h3>B. Hubungan simpangan mutlak rata-rata (MAD) dan simpangan baku (SD)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lewat Jensen bahwa E[|X - mu|] ≤ akar(E[(X - mu)^2]) = SD(X) untuk semua peubah acak bervarians berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan MAD ≤ SD menggunakan fungsi cekung g(u) = akar(u) atau cembung g(u) = u^2.</p>
  <h4>Poin bahasan</h4><p>g(u) = u^2 pada U = |X - mu|; E[U]^2 ≤ E[U^2] = Var(X); ambil akar kedua sisi; perbandingan numerik pada Normal (0,7979 sigma), Uniform (0,8660 sigma), dan Laplace (0,7071 sigma).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak X dengan mean mu dan varians sigma^2 &lt; inf, berlaku E[|X - mu|] ≤ sigma = SD(X) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio MAD/SD: rasio ini mencapai maksimum 1 untuk distribusi simetris dua titik {mu - c, mu + c} dan mengecil bila ekor semakin tebal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Z ~ N(0, 1), SD = 1 dan MAD = akar(2/pi) ≈ 0,7979 ≤ 1. Untuk U(0, 1), SD = 1/akar(12) ≈ 0,2887 dan MAD = 0,25 (rasio 0,8660). Untuk Laplace(0, 1), SD = akar(2) ≈ 1,4142 dan MAD = 1 (rasio 0,7071). Latihan: uji apakah E[|X - mu|] = 3 dan SD = 2 mungkin terjadi? (Tidak mungkin karena melanggar MAD ≤ SD).</p>
  <h4>Batas Cakupan</h4><p>Rasio MAD/SD sering dipakai sebagai indeks sederhana ketebalan ekor.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali batas Markov pada |X - mu| (Bab 3D) dengan Chebyshev (Bab 4A) [S2, Sec. 10.1].</p>
  <h4>Kesalahan umum</h4><p>Mengira MAD dan SD selalu sama untuk distribusi simetris.</p>
  </details>
  <details>
  <summary><h3>C. Ketaksamaan momen pangkat (Lyapunov): E[|X|^r]^{1/r} monoton naik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas MAD ≤ SD menjadi rantai umum E[|X|] ≤ E[X^2]^{1/2} ≤ E[|X|^3]^{1/3} ≤ E[|X|^4]^{1/4}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan Jensen pada g(u) = u^{s/r} (cembung bila s &gt; r &gt; 0) untuk mengurutkan norma-L_p.</p>
  <h4>Poin bahasan</h4><p>Definisi norm ||X||_r = (E[|X|^r])^{1/r}; pemilihan fungsi cembung g(u) = u^{s/r} dengan u = |X|^r; uji untuk r=1, s=2 dan r=2, s=4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 0 &lt; r &lt; s dan E[|X|^s] &lt; inf, maka (E[|X|^r])^{1/r} ≤ (E[|X|^s])^{1/s} [S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: tetapkan U = |X|^r ≥ 0 dan g(u) = u^{s/r}. Karena s/r &gt; 1, g cembung sehingga (E[|X|^r])^{s/r} ≤ E[|X|^s]; pangkatkan kedua sisi dengan 1/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk Z ~ N(0, 1), E[|Z|] = 0,7979; E[Z^2]^{1/2} = 1,0000; E[|Z|^3]^{1/3} = (2 akar(2/pi))^{1/3} ≈ 1,1686; E[Z^4]^{1/4} = 3^{1/4} ≈ 1,3161. Terlihat urutan naik tegas! Latihan: untuk X ~ Eksponensial(1), bandingkan E[X^2]^{1/2} dengan E[X^4]^{1/4} (hasil: akar(2) ≈ 1,414 vs 24^{1/4} ≈ 2,213).</p>
  <h4>Batas Cakupan</h4><p>Akibat penting: jika E[|X|^s] berhingga, semua momen orde lebih rendah r &lt; s pasti juga berhingga.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterkaitan dengan ruang L_p dan Cauchy-Schwarz (Bab 9) [S4, Sec. 7.3].</p>
  <h4>Kesalahan umum</h4><p>Melupakan akar pangkat 1/r sehingga membandingkan E[|X|] langsung dengan E[X^2] (hanya berlaku bila |X| ≥ 1).</p>
  </details>
  <details>
  <summary><h3>D. Bias sistematis simpangan baku sampel S = akar(S^2) lewat Jensen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fakta statistika klasik: meskipun E[S^2] = sigma^2 (tak bias), akar kuadratnya E[S] ≤ sigma (cenderung meremehkan sigma).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penaksir simpangan baku sampel S selalu sedikit bias ke bawah pada sampel berhingga.</p>
  <h4>Poin bahasan</h4><p>Fungsi cekung ketat g(u) = akar(u) pada u ≥ 0; E[S^2] = sigma^2; Jensen ketat memberi E[akar(S^2)] &lt; akar(E[S^2]) = sigma; contoh kasus kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena g(u) = akar(u) cekung ketat pada u lebih dari 0 dan S^2 tak konstan, maka E[S] = E[akar(S^2)] kurang dari akar(E[S^2]) = sigma [S2, Sec. 10.1; S5, Sec. 5.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan koreksi mental: pada sampel kecil (n ≤ 10), rata-rata nilai S akan lebih kecil dari simpangan baku populasi sigma yang sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal S^2 bernilai 1 atau 9 dengan peluang sama 0,5. Maka E[S^2] = 5 sehingga akar(E[S^2]) = akar(5) ≈ 2,2361. Namun E[S] = 0,5*(1 + 3) = 2,0000 kurang dari 2,2361 (bias ke bawah sebesar -0,2361 atau sekitar -10,6%!). Latihan: mengapa bias ini mengecil saat ukuran sampel n membesar? (Karena Var(S^2) menyusut menuju nol).</p>
  <h4>Batas Cakupan</h4><p>Faktor koreksi c_4 untuk Normal tidak dibahas mendalam karena berada di ranah Statistika.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan nyata paling memikat dari Jensen pada varians dan statistik.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila estimator T tak bias untuk theta maka g(T) otomatis tak bias untuk g(theta) [S^2].</p>
  </details>
  <details>
  <summary><h3>E. Batas bawah varians fungsi nonlinier melalui transformasi Jensen</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan contoh perbandingan Var(X^2) dan E[X]^2 atau batas pada entropi/log-likelihood untuk melihat Jensen bekerja pada varians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan ketidakmungkinan nilai varians di bawah ambang tertentu dari informasi kurtosis dan momen.</p>
  <h4>Poin bahasan</h4><p>Hubungan E[X^4] ≥ (E[X^2])^2 -&gt; kurtosis = E[(X-mu)^4]/sigma^4 ≥ 1; syarat kesamaan pada distribusi dua titik simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak dengan momen keempat berhingga dan sigma &gt; 0, kurtosis murni memenuhi E[(X - mu)^4] / sigma^4 ≥ 1, yaitu excess kurtosis ≥ -2 [S5, Sec. 2.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan U = (X - mu)^2 ≥ 0 lalu terapkan Jensen g(u) = u^2: E[U^2] ≥ (E[U])^2, artinya mu_4 ≥ sigma^4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurtosis Uniform adalah 1,8 (excess -1,2), Normal adalah 3 (excess 0), dan Laplace adalah 6 (excess +3). Nilai minimum mutlak kurtosis = 1 (excess -2) dicapai oleh peubah Bernoulli simetris {0, 1} (peluang 0,5) di mana (X - 0,5)^2 konstan = 0,25 sehingga mu_4 = 0,0625 = (0,25)^2! Latihan: mungkin sebuah sebaran punya kurtosis 0,8? (Tidak mungkin, melanggar Jensen!).</p>
  <h4>Batas Cakupan</h4><p>Batas tajam kurtosis-skewness (kurtosis ≥ skewness^2 + 1) dapat disebut sebagai catatan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan Jensen pada varians dan mengantar ke Bab 9 (Cauchy-Schwarz).</p>
  <h4>Kesalahan umum</h4><p>Mengira kurtosis selalu bernilai ≥ 3 (nilai 3 milik Normal, bukan batas bawah mutlak).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Ketidaksetaraan Cauchy-Schwarz sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Ketidaksetaraan Cauchy-Schwarz E[|XY|] ≤ akar(E[X^2] E[Y^2]) beserta akibatnya pada kovariansi, korelasi, dan batas momen.</p>
  <details>
  <summary><h3>A. Pernyataan dan bukti kuadratik Cauchy-Schwarz</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan (E[XY])^2 ≤ E[X^2] E[Y^2] dengan menggunakan diskriminan fungsi kuadrat tak-negatif E[(X - tY)^2] ≥ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang bukti Cauchy-Schwarz dalam empat baris aljabar bersih beserta syarat kesamaannya.</p>
  <h4>Poin bahasan</h4><p>Fungsi kuadrat q(t) = E[(X - tY)^2] = E[X^2] - 2t E[XY] + t^2 E[Y^2] ≥ 0; diskriminan D ≤ 0; akibat E[|XY|] ≤ akar(E[X^2] E[Y^2]); syarat kesamaan Y = cX.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak X dan Y dengan E[X^2] &lt; inf dan E[Y^2] &lt; inf, berlaku |E[XY]| ≤ E[|XY|] ≤ akar(E[X^2] E[Y^2]) [S1, Sec. 8.5; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) tulis q(t) = E[(X - tY)^2] ≥ 0 untuk semua t real; (2) bila E[Y^2] = 0 maka Y = 0 hampir pasti dan kesamaan berlaku; (3) bila E[Y^2] &gt; 0, substitusikan t = E[XY]/E[Y^2] dan rapikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal X mengambil nilai 1, 2 dan Y mengambil nilai 3, 1 dengan peluang sama 0,5. Maka E[X^2] = 2,5; E[Y^2] = 5; E[XY] = 0,5*(3 + 2) = 2,5. Cek: (E[XY])^2 = 6,25 ≤ 2,5 * 5 = 12,5 (terpenuhi!). Latihan: kapan (E[XY])^2 = E[X^2] E[Y^2]? (hasil: ketika ada konstanta a, b tidak keduanya nol sehingga aX + bY = 0 hampir pasti).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian versi ruang Hilbert abstrak berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembuktian batas korelasi pada subbab B. [S1, Sec. 8.5].</p>
  <h4>Kesalahan umum</h4><p>Menghapus nilai mutlak sehingga hanya mengecek E[XY] ≤ akar(E[X^2] E[Y^2]) tanpa batas bawah negatif.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan batas kovariansi dan korelasi |rho| ≤ 1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Cauchy-Schwarz pada peubah terpusat (X - mu_X) dan (Y - mu_Y) untuk membuktikan -1 ≤ rho(X, Y) ≤ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan |Cov(X, Y)| ≤ SD(X) SD(Y) dan memahami arti geometris rho = ±1.</p>
  <h4>Poin bahasan</h4><p>Substitusi U = X - mu_X dan V = Y - mu_Y; E[UV] = Cov(X, Y); E[U^2] = Var(X), E[V^2] = Var(Y); syarat kesamaan hubungan linier Y = aX + b.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X dan Y dengan varians positif berhingga: |Cov(X, Y)| ≤ SD(X) SD(Y), sehingga koefisien korelasi rho(X, Y) = Cov(X, Y) / (SD(X) SD(Y)) selalu memenuhi -1 ≤ rho ≤ 1 [S1, Sec. 8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsir nilai ekstrem: rho = +1 berarti Y = aX + b dengan a &gt; 0; rho = -1 berarti Y = aX + b dengan a &lt; 0 (keduanya hubungan linier tepat hampir pasti).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diketahui Var(X) = 9 (SD = 3) dan Var(Y) = 16 (SD = 4). Batas maksimum yang mungkin bagi Cov(X, Y) adalah 3 * 4 = 12, dan batas minimumnya -12. Jika ada laporan Cov(X, Y) = 15, laporan tersebut pasti salah (karena memberi rho = 1,25 &gt; 1!). Latihan: jika Cov(X, Y) = -6, Var(X) = 4, Var(Y) = 9, hitung rho dan interpretasikan (hasil: rho = -1, hubungan linier negatif tepat).</p>
  <h4>Batas Cakupan</h4><p>Korelasi nol tetap tidak menjamin kebebasan (dibahas di Buku 13).</p>
  <h4>Keterkaitan</h4><p>Mengikat kembali konsep kovariansi dari Rumpun 03 ke kerangka ketaksamaan Rumpun 04.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai hasil korelasi &gt; 1 atau &lt; -1 akibat kesalahan pembulatan atau salah rumus pembagi varians.</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi Cauchy-Schwarz pada momen dan pembuktian E[X^2]^2 ≤ E[X] E[X^3]</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pemfaktoran kreatif seperti X^2 = X^{1/2} * X^{3/2} untuk menurunkan hubungan antar momen berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan beberapa ketaksamaan momen dan batas fungsi pembangkit memakai Cauchy-Schwarz.</p>
  <h4>Poin bahasan</h4><p>Pemilihan U = X^{1/2} dan V = X^{3/2} (X ≥ 0); ketaksamaan [M_X(t)]^2 ≤ M_X(2t); batas bawah E[X^2] dari E[X] dan E[X^3].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ≥ 0, memilih U = X^{1/2} dan V = X^{3/2} menghasilkan (E[X^2])^2 ≤ E[X] E[X^3]. Memilih U = e^{tX} dan V = 1 memberi [M_X(t)]^2 ≤ M_X(2t) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: pecah pangkat besaran yang ingin dibatasi menjadi dua faktor tak-negatif, lalu terapkan Cauchy-Schwarz.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(1), E[X] = 1, E[X^2] = 2, E[X^3] = 6. Cek: (E[X^2])^2 = 4 ≤ 1 * 6 = 6 (benar!). Untuk MGF: M_X(t) = 1/(1-t) pada t &lt; 0,5. Cek di t = 0,2: [M(0,2)]^2 = 1/0,64 = 1,5625 vs M(0,4) = 1/0,6 = 1,6667 (benar!). Latihan: buktikan bahwa (E[X])^2 ≤ E[X^2] juga merupakan kasus khusus Cauchy-Schwarz (hasil: pilih Y = 1).</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke Holder's inequality cukup disebutkan singkat sebagai catatan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Memberi alat verifikasi tambahan untuk rumus MGF pada Buku 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai U = X^{1/2} pada peubah X yang dapat bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>D. Batas peluang Cauchy-Schwarz (Paley-Zygmund sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan batas bawah peluang ekor kanan P(X ≥ theta E[X]) ≥ (1 - theta)^2 [E[X]]^2 / E[X^2] untuk X ≥ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menggunakan ketaksamaan Paley-Zygmund untuk menjamin peluang minimal X bernilai cukup besar.</p>
  <h4>Poin bahasan</h4><p>Pemisahan E[X] = E[X I_{X &lt; t}] + E[X I_{X ≥ t}]; penerapan Cauchy-Schwarz pada suku kedua; substitusi t = theta E[X] (0 &lt; theta &lt; 1); batas bawah P(X &gt; 0) ≥ [E[X]]^2 / E[X^2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ≥ 0 dengan 0 &lt; E[X^2] &lt; inf dan 0 ≤ theta ≤ 1, maka P(X &gt; theta E[X]) ≥ (1 - theta)^2 [E[X]]^2 / E[X^2] [S2, Sec. 10.1; S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Khusus saat theta = 0, rumus menyederhana menjadi batas bawah yang sangat berguna: P(X &gt; 0) ≥ [E[X]]^2 / E[X^2] (second moment method).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk X ~ Eksponensial(1) (E[X] = 1, E[X^2] = 2) dan theta = 0,5, Paley-Zygmund menjamin P(X &gt; 0,5) ≥ (0,5)^2 * 1/2 = 0,125 (eksak e^{-0,5} ≈ 0,6065). Untuk X ~ Poisson(2) (E[X] = 2, E[X^2] = 6), P(X &gt; 0) ≥ 4/6 = 0,6667 (eksak 1 - e^{-2} ≈ 0,8647). Latihan: berapa batas bawah P(X &gt; 0) jika E[X] = 3 dan Var(X) = 3? (hasil: E[X^2]=12 -&gt; 9/12 = 0,75).</p>
  <h4>Batas Cakupan</h4><p>Menjadi penyeimbang bagi Markov/Chebyshev yang biasanya hanya memberi batas atas ekor.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam metode momen kedua pada kombinatorika probabilistik dan estimasi risiko.</p>
  <h4>Kesalahan umum</h4><p>Mengira Paley-Zygmund berlaku untuk peubah acak yang boleh bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan Jensen versus Cauchy-Schwarz</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas kapan suatu ketaksamaan cukup dibuktikan dengan Jensen dan kapan memerlukan Cauchy-Schwarz (dua peubah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih antara Jensen (satu peubah, fungsi cembung) dan Cauchy-Schwarz (dua peubah, hasil kali).</p>
  <h4>Poin bahasan</h4><p>Satu peubah nonlinier -&gt; Jensen; dua peubah produk/kovariansi -&gt; Cauchy-Schwarz; titik temu pada E[X]^2 ≤ E[X^2]; kaitan ke batas varians jumlah.</p>
  <h4>Definisi &amp; notasi</h4><p>Jensen bekerja pada satu peubah X lewat kecembungan g, sedangkan Cauchy-Schwarz bekerja pada pasangan (X, Y) lewat hasil kali dalam E[XY] [S1, Sec. 8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pilih: bila ada dua peubah acak berbeda dikalikan (XY), gunakan Cauchy-Schwarz; bila hanya ada satu peubah di dalam fungsi melengkung g(X), gunakan Jensen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk membuktikan Var(X + Y) ≤ [SD(X) + SD(Y)]^2, kita butuh batas atas Cov(X, Y) ≤ SD(X) SD(Y) -&gt; wajib Cauchy-Schwarz. Untuk membuktikan E[1/X] ≥ 1/E[X] -&gt; wajib Jensen. Latihan: buktikan SD(X + Y) ≤ SD(X) + SD(Y) memakai Cauchy-Schwarz (hasil: Var(X+Y) = Var(X) + Var(Y) + 2Cov ≤ (SD(X)+SD(Y))^2).</p>
  <h4>Batas Cakupan</h4><p>Perluasan ke n peubah dibahas pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca masuk ke Bab 10 (Batas untuk jumlah peubah).</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuktikan batas |Cov(X, Y)| hanya dengan Jensen satu peubah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Batas untuk jumlah peubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan batas tunggal ke kasus jumlah S = X_1 + ... + X_n: batas serikat (union bound), Chebyshev untuk jumlah, batas Chernoff, dan Hoeffding.</p>
  <details>
  <summary><h3>A. Batas serikat (Boole / union bound) tanpa asumsi kebebasan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan P(U A_i) ≤ sum P(A_i) untuk membatasi peluang minimal satu kegagalan pada sistem dengan banyak komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan union bound pada jumlah kegagalan sistem meski antar komponen saling bergantung.</p>
  <h4>Poin bahasan</h4><p>P(A_1 atau ... atau A_n) ≤ sum_{i=1}^n P(A_i); kasus khusus S = sum I_{A_i}: P(S ≥ 1) ≤ E[S] (ekuivalen Markov!); valid tanpa asumsi kebebasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang n kejadian A_1, ..., A_n (bebas maupun bergantung), berlaku P(gabungan A_i) ≤ jumlah_{i=1}^n P(A_i) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan union bound ketika tiap P(A_i) sangat kecil sehingga jumlahnya masih jauh di bawah 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah sistem memiliki n = 20 komponen; masing-masing memiliki peluang gagal ≤ 0,005 dalam setahun. Tanpa asumsi kebebasan, peluang minimal satu komponen gagal ≤ 20 * 0,005 = 0,10 (10%), sehingga keandalan seluruh sistem minimal 90%. Latihan: jika n = 500 komponen masing-masing gagal 0,004, mengapa union bound menjadi kurang berguna? (hasil: jumlah = 2 &gt; 1, trivial).</p>
  <h4>Batas Cakupan</h4><p>Batas inklusi-eksklusi Bonferroni (batas bawah) disinggung sebagai catatan pengayaan.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kesetaraan union bound dengan Markov P(S ≥ 1) ≤ E[S] pada indikator.</p>
  <h4>Kesalahan umum</h4><p>Menolak memakai union bound karena komponen tidak saling bebas (padahal union bound TIDAK butuh kebebasan!).</p>
  </details>
  <details>
  <summary><h3>B. Chebyshev untuk jumlah peubah bebas maupun berkorelasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung Var(S) = sum Var(X_i) + 2 sum_{i&lt;j} Cov(X_i, X_j) lalu memasukkannya ke Chebyshev untuk membatasi penyimpangan total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan laju penyempitan batas untuk jumlah bebas versus jumlah berkorelasi positif.</p>
  <h4>Poin bahasan</h4><p>Kasus bebas: Var(S) = sum Var(X_i); kasus berkorelasi: gunakan batas Cauchy-Schwarz Cov ≤ SD_i SD_j; aplikasi ke total biaya atau total galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk S = sum_{i=1}^n X_i dengan mean mu_S = sum mu_i dan varians total sigma_S^2 = sum Var(X_i) + 2 sum_{i&lt;j} Cov(X_i, X_j), Chebyshev memberi P(|S - mu_S| ≥ c) ≤ sigma_S^2 / c^2 [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan apakah suku X_i bebas atau berkorelasi; (2) hitung sigma_S^2 dengan benar; (3) substitusikan ke sigma_S^2 / c^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 100 komponen memiliki galat masing-masing mu = 0, SD = 1. Bila bebas: Var(S) = 100 (SD = 10), sehingga P(|S| ≥ 30) ≤ 100/900 = 0,1111. Bila berkorelasi positif penuh (rho = 1): Var(S) = 100^2 = 10.000 (SD = 100), sehingga batas Chebyshev melompat naik 100 kali lipat menjadi &gt; 1! Latihan: hitung batas Chebyshev P(|S| ≥ 30) bila semua pasang memiliki korelasi rho = 0,05 (hasil: Var = 100 + 2*4950*0,05 = 595 -&gt; 595/900 ≈ 0,6611).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan bahaya fatal mengabaikan kovariansi positif pada perhitungan risiko portofolio atau mutu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 (Chebyshev) dan Bab 9B (Cauchy-Schwarz) [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Var(S) = sum Var(X_i) pada komponen yang saling berkorelasi.</p>
  </details>
  <details>
  <summary><h3>C. Batas eksponensial Chernoff untuk jumlah peubah bebas</h3></summary>
  <p><strong>Catatan:</strong> Mengulang dan mempertajam batas Chernoff (dari Buku 16) untuk jumlah n peubah acak bebas S = X_1 + ... + X_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan batas P(S ≥ a) ≤ e^{-ta} prod M_{X_i}(t) dan melihat peluruhan eksponensial terhadap n.</p>
  <h4>Poin bahasan</h4><p>Substitusi M_S(t) = prod M_{X_i}(t) ke P(S ≥ a) ≤ e^{-ta} M_S(t); optimasi t &gt; 0; keunggulan dramatis dibandingkan 1/k^2 milik Chebyshev.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk jumlah bebas S = sum_{i=1}^n X_i dengan MGF eksis dan t &gt; 0: P(S ≥ a) ≤ inf_{t &gt; 0} e^{-ta} produk_{i=1}^n M_{X_i}(t) [S2, Sec. 10.1; S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk peubah Bernoulli i.i.d. dengan mu = n p dan delta &gt; 0, bentuk sederhana yang sering dipakai adalah P(S ≥ (1 + delta) mu) ≤ exp(-delta^2 mu / (2 + delta)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misal S ~ Binomial(100; 0,5) (mu = 50, sigma = 5). Ingin batas P(S ≥ 70) (delta = 0,4). Cantelli memberi 25/(25+400) = 25/425 ≈ 0,0588 (5,88%). Batas Chernoff sederhana memberi exp(-0,16*50 / 2,4) = exp(-3,333) ≈ 0,0357 (3,57%)! Nilai eksak Binomial ≈ 0,000039. Latihan: mengapa batas Chernoff membaik jauh lebih cepat saat n naik ke 1000? (Karena meluruh eksponensial terhadap n).</p>
  <h4>Batas Cakupan</h4><p>Untuk versi paling tajam pada Binomial, optimalkan t* = ln((1+delta)q / (1 - (1+delta)p)).</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengetahuan MGF dari Buku 16 dengan hierarki ketaksamaan Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan bentuk perkalian M_S(t) = prod M_{X_i}(t) pada peubah yang tidak saling bebas.</p>
  </details>
  <details>
  <summary><h3>D. Ketaksamaan Hoeffding untuk peubah bebas terbatas [a_i, b_i]</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan batas eksponensial Hoeffding yang tidak menuntut pengetahuan bentuk MGF selama peubah bebas terbatas pada selang [a_i, b_i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas ekor jumlah peubah bebas terbatas dan menentukan ukuran sampel n yang jauh lebih hemat dari Chebyshev.</p>
  <h4>Poin bahasan</h4><p>Syarat X_i bebas dengan a_i ≤ X_i ≤ b_i; batas satu sisi exp(-2 c^2 / sum (b_i - a_i)^2); batas dua sisi dengan faktor 2 di depan; kasus proporsi [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X_1, ..., X_n saling bebas dengan a_i ≤ X_i ≤ b_i hampir pasti dan S = sum X_i, maka untuk setiap c &gt; 0: P(S - E[S] ≥ c) ≤ exp(-2 c^2 / sum (b_i - a_i)^2) dan P(|S - E[S]| ≥ c) ≤ 2 exp(-2 c^2 / sum (b_i - a_i)^2) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rata-rata sampel X-bar_n dari [0, 1] dengan toleransi eps, didapat P(|X-bar_n - mu| ≥ eps) ≤ 2 exp(-2 n eps^2), sehingga n ≥ ln(2/alpha) / (2 eps^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan ukuran sampel untuk proporsi [0, 1] dengan eps = 0,05 dan alpha = 0,05 (kepercayaan 95%). Chebyshev meminta n ≥ 2.000 sampel (Bab 4E). Hoeffding meminta n ≥ ln(40) / (2 * 0,0025) = 3,6889 / 0,005 ≈ 738 sampel (hampir 3 kali lebih hemat daripada Chebyshev, padahal tetap 100% bebas-sebaran!). Latihan: berapa n Hoeffding bila eps = 0,02 dan alpha = 0,05? (hasil: 3,6889 / 0,0008 ≈ 4.612 sampel).</p>
  <h4>Batas Cakupan</h4><p>Lema Hoeffding (batas MGF peubah terbatas) cukup disebutkan sebagai sumber bukti tanpa penurunan panjang.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyeimbang modern yang sangat praktis pada pembelajaran mesin dan desain uji A/B.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 di depan exp(...) untuk batas dua sisi atau salah memakai (b_i - a_i) tanpa kuadrat.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas untuk jumlah: kapan memakai Union, Chebyshev, Chernoff, atau Hoeffding</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan empat senjata batas jumlah berdasarkan asumsi kebebasan dan batas dukungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih alat batas jumlah paling tepat untuk setiap kasus sistem atau statistik.</p>
  <h4>Poin bahasan</h4><p>Tak bebas + peluang kecil -&gt; Union bound; tak bebas + kovariansi ada -&gt; Chebyshev dengan Cov; bebas + terbatas [a, b] -&gt; Hoeffding; bebas + MGF ada -&gt; Chernoff.</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan Hoeffding dan Chernoff adalah peluruhan eksponensial exp(-C n eps^2), mengalahkan peluruhan polinomial 1/(n eps^2) milik Chebyshev [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek asumsi secara berurutan: (1) apakah komponen saling bebas? Jika tidak, pakai Union Bound atau Chebyshev (dengan Cov). (2) Jika bebas dan terbatas di [a, b], pakai Hoeffding. (3) Jika bebas dan MGF diketahui, pakai Chernoff.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sensor n = 100 mengukur nilai terbatas [0, 10] secara bebas; ingin batas P(|X-bar - mu| ≥ 1) dengan jaminan eksak -&gt; pada n = 100 dan eps = 1, Chebyshev (maks sigma = 5 -&gt; 25/100 = 0,25) sedikit lebih ketat daripada Hoeffding (2 exp(-2*100*1/100) = 2 e^{-2} ≈ 0,2707) akibat faktor 2 di depan eksponensial. Namun pada n = 500 dan eps = 0,5, Hoeffding berbalik unggul dengan 2 e^{-2,5} ≈ 0,1642 dibanding Chebyshev 25/(500*0,25) = 0,2000. Latihan: mengapa kedua batas dibandingkan di beberapa n? (Karena faktor 2 di depan Hoeffding baru kalah saat eksponen cukup besar).</p>
  <h4>Batas Cakupan</h4><p>Batas Bernstein dan McDiarmid berada di tingkat lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup materi teoretis utama sebelum merangkum semuanya dalam Tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Hoeffding pada peubah yang tidak memiliki batas atas/bawah pasti (misal Eksponensial atau Normal).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel ketidaksetaraan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan rangkuman referensi terpadu seluruh ketidaksetaraan Buku 17 beserta syarat wajib, arah tanda, dan kondisi kesamaannya.</p>
  <details>
  <summary><h3>A. Tabel utama Markov, Chebyshev, dan Cantelli</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus, syarat eksistensi, bentuk k, dan syarat kesamaan dari tiga ketaksamaan ekor terpenting.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan ketiganya dalam satu pandangan cepat sebelum mengerjakan Bab 13–18.</p>
  <h4>Poin bahasan</h4><p>Markov (X ≥ 0, mu); Markov terbalik (X ≤ M, mu); Chebyshev dua sisi (mu, sigma^2); Cantelli satu sisi (mu, sigma^2); Markov pada |X|.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh rumus dirangkum dari Bab 2 dan Bab 4 serta sesuai dengan referensi buku teks standar [S1, Sec. 8.2; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ini sebagai daftar periksa cepat syarat wajib sebelum memasukkan angka ke dalam rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: Markov | X ≥ 0, a &gt; 0 | P(X ≥ a) ≤ E[X]/a | ketat pada {0, a}. Chebyshev | mu, sigma^2 &lt; inf | P(|X-mu| ≥ k sigma) ≤ 1/k^2 | ketat pada {mu-k sigma, mu, mu+k sigma}. Cantelli | mu, sigma^2 &lt; inf | P(X-mu ≥ k sigma) ≤ 1/(1+k^2) | satu sisi. Latihan: cek kolom syarat sebelum memakai Markov terbalik (hasil: X ≤ M dan c &lt; M).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup batas ekor berbasis distribusi unimodal (masuk ke Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi latihan Bab 13–15.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rumus Chebyshev dua sisi saat soal menanyakan batas satu sisi.</p>
  </details>
  <details>
  <summary><h3>B. Tabel Jensen dan ketaksamaan turunan kecembungan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arah ketaksamaan Jensen untuk fungsi cembung/cekung beserta 6 contoh populer turunannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa apakah suatu ekspresi memakai tanda ≤ atau ≥ secara instan.</p>
  <h4>Poin bahasan</h4><p>g cembung: g(E[X]) ≤ E[g(X)]; g cekung: E[g(X)] ≤ g(E[X]); x^2, |x|, e^{tx}, 1/x (x&gt;0), ln x (x&gt;0), akar(x) (x≥0).</p>
  <h4>Definisi &amp; notasi</h4><p>Rangkuman Jensen mengikuti ketentuan kecembungan dan selang domain dari Bab 7–8 [S1, Sec. 8.5; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika ragu arah tanda, uji dengan distribusi dua titik sederhana {1, 4} peluang masing-masing 0,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: x^2 (cembung) -&gt; (E[X])^2 ≤ E[X^2]; 1/x pada x &gt; 0 (cembung) -&gt; 1/E[X] ≤ E[1/X]; ln x pada x &gt; 0 (cekung) -&gt; E[ln X] ≤ ln E[X]; akar(x) pada x ≥ 0 (cekung) -&gt; E[akar(X)] ≤ akar(E[X]). Latihan: cek arah untuk g(x) = -ln x pada x &gt; 0 (hasil: cembung -&gt; -ln E[X] ≤ E[-ln X]).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup fungsi univariat; kecembungan multivariat di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pegangan cepat untuk pemecahan masalah Bab 7–8.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat dukungan x &gt; 0 pada 1/x dan ln x.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Cauchy-Schwarz dan ketaksamaan momen</h3></summary>
  <p><strong>Catatan:</strong> Merangkum Cauchy-Schwarz, batas korelasi, MAD vs SD, Lyapunov, dan Paley-Zygmund.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melihat seluruh rantai perbandingan momen dalam satu lembar terstruktur.</p>
  <h4>Poin bahasan</h4><p>|E[XY]| ≤ akar(E[X^2] E[Y^2]); |Cov| ≤ SD(X) SD(Y); MAD ≤ SD; (E[|X|^r])^{1/r} ≤ (E[|X|^s])^{1/s}; Paley-Zygmund.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh entri tabel dirangkum dari Bab 8 dan Bab 9 [S1, Sec. 8.5; S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan pangkat eksak 1/r dan 1/s pada perbandingan norma momen.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris: Korelasi | Var(X), Var(Y) dalam (0, inf) | -1 ≤ rho ≤ 1 | kesamaan jika Y = aX + b. Paley-Zygmund | X ≥ 0, 0 ≤ theta ≤ 1 | P(X &gt; theta mu) ≥ (1-theta)^2 mu^2/E[X^2]. Latihan: cek batas atas |Cov(X, Y)| bila SD(X) = 3 dan SD(Y) = 5 (hasil: 15).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ketaksamaan Minkowski umum untuk p ≠ 2.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi notasi pada pengerjaan latihan.</p>
  <h4>Kesalahan umum</h4><p>Menulis Paley-Zygmund memakai Var(X) pada penyebut alih-alih E[X^2].</p>
  </details>
  <details>
  <summary><h3>D. Tabel batas jumlah peubah bebas dan bergantung</h3></summary>
  <p><strong>Catatan:</strong> Merangkum Union Bound, Chebyshev jumlah, Chernoff, dan Hoeffding beserta rumus ukuran sampel n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung memilih rumus ukuran sampel n terbaik berdasarkan sifat peubah.</p>
  <h4>Poin bahasan</h4><p>Union Bound (tanpa bebas); Chebyshev jumlah (dengan/tanpa Cov); Hoeffding (bebas terbatas [a, b]); Chernoff (bebas, MGF).</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus ukuran sampel untuk P(|X-bar_n - mu| ≥ eps) ≤ alpha: Chebyshev n ≥ sigma^2/(alpha eps^2); Hoeffding pada [0, 1] n ≥ ln(2/alpha)/(2 eps^2) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai n dari kedua rumus pada target (eps, alpha) yang sama untuk merencanakan efisiensi biaya pengambilan data.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada eps = 0,05, alpha = 0,02, [0, 1]: Chebyshev n ≥ 5.000; Hoeffding n ≥ 922; CLT Normal (aproksimasi, bukan jaminan eksak) n ≈ 542. Latihan: jika alpha diperketat dari 0,02 ke 0,002 (10 kali lebih ketat), bagaimana n Chebyshev vs Hoeffding berubah? (Chebyshev naik 10x menjadi 50.000; Hoeffding hanya naik ~1,5x menjadi 1.382!).</p>
  <h4>Batas Cakupan</h4><p>Terlihat jelas mengapa batas eksponensial sangat unggul pada target tingkat kepercayaan tinggi.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 17 (Ketidaksetaraan dan rancangan).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Hoeffding untuk peubah yang tidak terbatas di [a, b].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi ketaksamaan sebelum digunakan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun 5 langkah audit cepat agar pembaca tidak melanggar satu pun syarat tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghindari seluruh kesalahan teknis yang diuraikan secara rinci pada Bab 12.</p>
  <h4>Poin bahasan</h4><p>Cek dukungan (X ≥ 0 / terbatas); cek eksistensi momen (mu / sigma^2 / MGF); cek asumsi kebebasan; cek satu vs dua sisi; cek batas trivial (≥ 1 atau ≤ 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah batas hanya valid jika seluruh hipotesis teoremanya terpenuhi oleh peubah acak yang bersangkutan [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit wajib: (1) apakah X boleh negatif? (2) apakah momen yang dipakai eksis? (3) apakah bebas atau berkorelasi? (4) apakah satu sisi atau dua sisi? (5) apakah hasilnya masuk akal dalam [0, 1]?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila Markov menghasilkan P(X ≥ a) ≤ 1,40, jangan tulis 1,40 sebagai peluang; tulis 'batas trivial (≤ 1), tidak informatif'. Bila Chebyshev menghasilkan batas bawah P(|X-mu| &lt; c) ≥ -0,25, tulis 'trivial (≥ 0)'. Latihan: sebutkan syarat yang harus dicek sebelum memakai g(x) = ln x pada Jensen (hasil: X &gt; 0 hampir pasti).</p>
  <h4>Batas Cakupan</h4><p>Penutup operasional bagian referensi.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke diagnosis galat di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil batas di luar interval [0, 1] tanpa menandainya sebagai batas trivial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ketidaksetaraan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah 5 kelompok kekeliruan tersering saat memakai Markov, Chebyshev, Jensen, Cauchy-Schwarz, dan batas jumlah.</p>
  <details>
  <summary><h3>A. Memakai Markov pada peubah negatif atau ambang non-positif</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh kegagalan fatal ketika X dapat bernilai negatif (seperti keuntungan/kerugian atau suhu) dimasukkan ke rumus E[X]/a.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki penyelesaian salah dengan beralih ke |X|, X - min, atau Chebyshev.</p>
  <h4>Poin bahasan</h4><p>Contoh salah: E[X] = 2 pada suhu [-10, 10] -&gt; P(X ≥ 4) ≤ 0,5 (salah!); contoh tandingan P(X = 10) = 0,6, P(X = -10) = 0,4 memberi E[X] = 2 namun P(X ≥ 4) = 0,6 &gt; 0,5!</p>
  <h4>Definisi &amp; notasi</h4><p>Ketaksamaan Markov P(X ≥ a) ≤ E[X]/a gagal ketika P(X &lt; 0) &gt; 0 karena nilai negatif dapat membatalkan massa positif besar di ekor kanan [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaikan: jika X memiliki batas bawah m (X ≥ m), geser menjadi Y = X - m ≥ 0 lalu terapkan P(X ≥ a) ≤ (E[X] - m) / (a - m). Jika tak terbatas bawah, pakai Chebyshev/Cantelli.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: suatu saham berpotensi rugi -10% (peluang 0,4) atau untung +10% (peluang 0,6), sehingga E[X] = +2%. Siswa menghitung P(X ≥ 4%) ≤ 2/4 = 0,50. Salah! Kenyataannya P(X ≥ 4%) = 0,60 &gt; 0,50! Perbaikan (m = -10%): P(X ≥ 4%) ≤ (2 - (-10))/(4 - (-10)) = 12/14 ≈ 0,857 (benar!). Latihan: buktikan mengapa E[X] = -5 dengan a = 10 pada Markov memberi batas negatif -0,5 yang mustahil.</p>
  <h4>Batas Cakupan</h4><p>Menjadi pelanggaran paling sering dalam soal ujian.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali syarat Bab 2A dan 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil E[X] &gt; 0 sudah cukup untuk memakai Markov padahal X boleh negatif.</p>
  </details>
  <details>
  <summary><h3>B. Lupa kuadrat atau membagi dua Chebyshev untuk satu sisi tanpa simetri</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis tiga galat hitung Chebyshev tersering: sigma vs sigma^2, k vs k^2, dan klaim palsu P(X ≥ mu + k sigma) ≤ 1/(2 k^2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki ketiga galat tersebut dan mengganti batas satu sisi dengan Cantelli 1/(1 + k^2).</p>
  <h4>Poin bahasan</h4><p>Salah 1: menulis sigma/c^2; salah 2: menulis 1/k; salah 3: menulis 1/(2 k^2) untuk satu sisi tanpa bukti simetri (contoh tandingan asimetris!).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk distribusi tak simetris, batas satu sisi tajam adalah Cantelli 1/(1 + k^2), bukan 1/(2 k^2). Pembagian 2 hanya valid bila X simetris terhadap mu [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti tandingan: ambil distribusi dua titik P(X = 1) = 0,2 dan P(X = -0,25) = 0,8. Maka E[X] = 0 dan Var(X) = 0,25 (SD = 0,5). Untuk k = 2 (mu + 2 sigma = 1), P(X ≥ 1) = 0,20! Itu tepat sama dengan Cantelli 1/5 = 0,20, tetapi jauh MELAMPAUI angka palsu 1/(2*4) = 0,125!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbaikan: bila mu = 20, sigma = 4, dan diminta P(X ≥ 28) (k = 2): jangan tulis 0,125! Tulis Cantelli 1/(1+4) = 0,20 atau Chebyshev dua sisi 1/4 = 0,25. Latihan: cek apakah contoh tandingan tadi memenuhi E[X] = 0 dan Var(X) = 0,25 (hasil: 0,2 - 0,2 = 0; 0,2*1 + 0,8*0,0625 = 0,25, tepat!).</p>
  <h4>Batas Cakupan</h4><p>Distribusi ekstrem Cantelli sangat baik diingat untuk membantah mitos 1/(2 k^2).</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali pelajaran Bab 4A dan 4D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap sebaran selalu membagi rata peluang ekor kanan dan kiri.</p>
  </details>
  <details>
  <summary><h3>C. Mengira batas atas adalah peluang eksak atau membalik arah Jensen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesalahan logika antara ketaksamaan 'kurang dari atau sama dengan' (≤) dan persamaan (=), serta tertukar arah cembung/cekung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan interpretasi 'paling banyak 25%' dari 'sekitar 25%' serta menguji arah Jensen dalam 3 detik.</p>
  <h4>Poin bahasan</h4><p>Salah interpretasi: 'peluang gagal sebesar 25%' padahal Chebyshev hanya memberi 'paling banyak 25%'; salah arah Jensen E[ln X] ≥ ln E[X].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketaksamaan P(A) ≤ U hanya menjamin batas atas; peluang sebenarnya bisa berapa pun di antara 0 dan U [S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali menulis hasil dari Jensen, uji dengan dua angka {1, 9} peluang 0,5 (rata-rata = 5): untuk akar, E[akar(X)] = 0,5(1+3) = 2 &lt; akar(5) ≈ 2,24, jadi E[akar] ≤ akar(E).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: manajemen membaca batas Chebyshev P(cacat di luar toleransi) ≤ 0,25 lalu memprediksi '1 dari 4 produk akan rusak'. Perbaikan: angka sebenarnya bisa 0,1% (bila Normal) atau 25% (bila ekstrem). Latihan: uji arah Jensen untuk g(x) = e^x dengan {-1, 1} peluang 0,5 (hasil: cosh(1) ≈ 1,543 &gt; e^0 = 1 -&gt; E[e^X] ≥ e^{E[X]}).</p>
  <h4>Batas Cakupan</h4><p>Penting untuk komunikasi risiko yang jujur kepada pemangku kepentingan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1D, 7B, dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan batas atas konservatif kepada klien seolah itu adalah tingkat kegagalan nyata.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan tanda batas diskrit (≥ vs &gt;) saat mengambil komplemen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan halus antara P(X ≥ a) dan P(X &gt; a) pada peubah cacah ketika menggunakan Markov atau Chebyshev.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menulis komplemen eksak untuk peubah diskrit tanpa meleset 1 satuan.</p>
  <h4>Poin bahasan</h4><p>Diskrit: P(X &gt; 4) = P(X ≥ 5), bukan P(X ≥ 4); komplemen P(X &lt; 4) = P(X ≤ 3); Chebyshev P(|X - mu| &lt; c) ≥ 1 - sigma^2/c^2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada peubah diskrit bulat, P(X ≥ a) ≤ E[X]/a dapat dipertajam menjadi P(X &gt; a) = P(X ≥ a + 1) ≤ E[X] / (a + 1) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu ubah ketaksamaan tegas '&gt;' pada peubah bulat menjadi '≥' dengan menaikkan ambang sebesar 1 sebelum memakai Markov.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk jumlah cacat harian X ≥ 0 dengan rata-rata E[X] = 2, diminta batas atas P(X &gt; 4). Jika ceroboh memakai a = 4 didapat 2/4 = 0,50. Karena X bulat, X &gt; 4 sama persis dengan X ≥ 5, sehingga batas Markov yang lebih tajam adalah 2/5 = 0,40! Latihan: untuk X bulat tak-negatif dengan E[X] = 3, hitung batas tajam P(X &gt; 9) (hasil: 3/10 = 0,30).</p>
  <h4>Batas Cakupan</h4><p>Pada peubah kontinu, P(X ≥ a) = P(X &gt; a) sehingga selisih ini tidak muncul.</p>
  <h4>Keterkaitan</h4><p>Menajamkan penyelesaian latihan diskrit Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai a = 4 saat menghitung P(X &gt; 4) pada peubah bulat dan kehilangan ketajaman gratis.</p>
  </details>
  <details>
  <summary><h3>E. Mengabaikan eksistensi varians pada sebaran ekor berat</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan pembaca agar tidak memaksakan Chebyshev pada distribusi seperti Cauchy atau Pareto(alpha ≤ 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah varians benar-benar berhingga sebelum memakai Chebyshev atau WLLN.</p>
  <h4>Poin bahasan</h4><p>Cauchy(0, 1): mean dan varians tidak ada; Pareto(alpha = 1,5): mean ada tetapi E[X^2] = inf; Student-t(df = 2): mean 0 tetapi varians tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Chebyshev dan WLLN varian-berhingga tidak berlaku bila E[X^2] = +inf; hasil pembagian tak hingga hanya menghasilkan batas trivial [S4, Sec. 7.3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek parameter ekor: pada Student-t(df), varians hanya ada jika df &gt; 2; pada Pareto(alpha), varians hanya ada jika alpha &gt; 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh salah: menerapkan Chebyshev pada rata-rata sampel X-bar_n dari Cauchy(0, 1) dan menyimpulkan X-bar_n -&gt; 0. Perbaikan: X-bar_n dari Cauchy tetap bersebaran Cauchy(0, 1) untuk berapa pun n! Varians tidak ada sehingga Chebyshev tidak berlaku. Latihan: apakah Chebyshev berlaku untuk Student-t(df = 3)? (Ya, karena df = 3 &gt; 2 sehingga varians = 3 berhingga).</p>
  <h4>Batas Cakupan</h4><p>Batas untuk ekor berat memerlukan teori stabil Levy (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4><p>Melengkapi peringatan ekor berat dari Buku 16 Bab 3E dan 17E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua distribusi mirip lonceng memiliki varians berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Markov</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan 5 paket latihan terhitung bertahap untuk menguasai penerapan Ketidaksetaraan Markov, variasi pangkat, Markov terbalik, dan nilai ekstrem.</p>
  <details>
  <summary><h3>A. Latihan Markov dasar dan variasi batas diskrit</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan langsung P(X ≥ a) ≤ E[X]/a termasuk penajaman X &gt; a menjadi X ≥ a + 1 pada peubah cacah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas dan batas bawah komplemen secara cepat tanpa galat batas titik.</p>
  <h4>Poin bahasan</h4><p>Empat soal variasi: waktu layanan, jumlah keluhan (bulat), konsumsi bahan bakar, dan batas komplemen P(X &lt; a).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk peubah bulat X ≥ 0, P(X &gt; a) = P(X ≥ a + 1) ≤ E[X] / (a + 1) selalu sah dan lebih tajam dari E[X]/a [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan langkah: (1) pastikan X ≥ 0; (2) ubah '&gt;' ke '≥' bila X bulat; (3) hitung E[X]/a; (4) laporkan komplemen bila diminta.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: (1) Rata-rata jumlah kerusakan server per bulan E[X] = 1,5 (bilangan bulat). Batas atas P(X &gt; 4) = P(X ≥ 5) ≤ 1,5/5 = 0,30. (2) Rata-rata lama panggilan telepon E[T] = 4 menit. Batas bawah P(T &lt; 12) ≥ 1 - 4/12 = 2/3 ≈ 66,7%. Latihan: jika E[X] = 6 untuk X bulat tak-negatif, berapa batas atas P(X &gt; 19)? (hasil: 6/20 = 0,30).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi praktis setiap hasil.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2A dan Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah P(X &gt; 4) menjadi P(X ≥ 5).</p>
  </details>
  <details>
  <summary><h3>B. Latihan Markov terbalik pada peubah terbatas atas</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan Y = M - X ≥ 0 untuk membatasi peluang ekor kiri pada nilai ujian, efisiensi, dan tingkat kehadiran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan dan menghitung P(X ≤ c) ≤ (M - E[X])/(M - c) dengan benar.</p>
  <h4>Poin bahasan</h4><p>Skor ujian [0, 100]; persentase kehadiran [0, 100%]; umur maksimum komponen bersertifikat M = 5000 jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X ≤ M dan c &lt; M, maka P(X ≤ c) ≤ (M - E[X]) / (M - c) [S3, Sec. 5.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cek c &lt; M dan E[X] ≤ M sebelum memasukkan angka.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: rata-rata nilai ujian nasional (skala 0–100) di sebuah sekolah adalah 82. Berapa batas atas proporsi siswa yang mendapat nilai ≤ 50? P(X ≤ 50) ≤ (100 - 82)/(100 - 50) = 18/50 = 0,36 (36%). Jadi minimal 64% siswa mendapat nilai &gt; 50! Latihan: jika rata-rata tingkat kehadiran karyawan adalah 94%, berapa batas atas proporsi karyawan dengan kehadiran ≤ 80%? (hasil: 6/20 = 0,30).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pula bila batas bawah lebih besar dari 0 (misal skor dalam [20, 100]).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2E secara penuh [S3, Sec. 5.1].</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan terbalik menjadi (E[X] - c)/(M - c).</p>
  </details>
  <details>
  <summary><h3>C. Latihan Markov orde pangkat (g(x) = x^2 dan x^3)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peningkatan ketajaman ketika informasi momen orde kedua atau ketiga tersedia untuk peubah tak-negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih pangkat p terbaik di antara p = 1, 2, 3 untuk meminimalkan batas P(X ≥ a).</p>
  <h4>Poin bahasan</h4><p>E[X] = 2, E[X^2] = 6, E[X^3] = 24 pada X ≥ 0; evaluasi P(X ≥ 5) untuk ketiga orde; pengamatan orde optimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk X ≥ 0 dan p &gt; 0, P(X ≥ a) ≤ E[X^p] / a^p [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh batas dari momen yang diberikan, lalu laporkan nilai minimumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: diketahui X ≥ 0 dengan E[X] = 2, E[X^2] = 6, dan E[X^3] = 24. Untuk P(X ≥ 5): (p=1) 2/5 = 0,40; (p=2) 6/25 = 0,24; (p=3) 24/125 = 0,192. Batas terbaik adalah 0,192 (lebih dari 2 kali lebih tajam dibanding Markov biasa!). Latihan: cek untuk P(X ≥ 3) pada data yang sama (hasil: p=1 -&gt; 0,667; p=2 -&gt; 0,667; p=3 -&gt; 24/27 = 0,889; terbaik 0,667!).</p>
  <h4>Batas Cakupan</h4><p>Terlihat jelas bahwa pangkat tinggi tidak selalu menang pada ambang a dekat mean!</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2C ke ide optimasi Chernoff di Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pangkat lebih tinggi selalu memberi batas lebih kecil di setiap nilai a.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menyusun distribusi ekstrem yang menjenuhkan Markov</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan konstruksi contoh tandingan dua titik {0, a} guna membuktikan batas Markov tidak dapat dipertajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merancang peubah diskrit X ≥ 0 dengan E[X] tertentu yang mencapai P(X ≥ a) = E[X]/a.</p>
  <h4>Poin bahasan</h4><p>Diberikan mu = 5, a = 20; susun tabel PMF dua titik; verifikasi E[X] = 5, P(X ≥ 20) = 0,25, dan hitung variansnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi ekstrem dua titik X dalam {0, a} dengan P(X = a) = mu/a memiliki varians Var(X) = mu (a - mu) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih dua titik saja: 0 dan a. Tetapkan P(X = a) = mu/a dan sisanya di 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: untuk mu = 5 dan a = 20, tetapkan P(X = 20) = 5/20 = 0,25 dan P(X = 0) = 0,75. Verifikasi: E[X] = 5, P(X ≥ 20) = 0,25 (tepat sama dengan batas Markov!), dan Var(X) = 5*(20 - 5) = 75 (SD ≈ 8,66, CV ≈ 1,73). Latihan: rancang distribusi ekstrem untuk mu = 8 dan a = 10 beserta variansnya (hasil: P(10)=0,8, P(0)=0,2, Var = 16).</p>
  <h4>Batas Cakupan</h4><p>Bila kita juga membatasi varians kurang dari mu(a - mu), barulah batas dapat diturunkan lagi lewat Cantelli.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2D secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan massa peluang di titik lain seperti x = 1 atau x = 25 sehingga gagal mencapai kesamaan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Markov pada |X| dan kerugian berlebih max(X - d, 0)</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan Markov pada dua transformasi tak-negatif paling berguna ketika peubah asal boleh bernilai negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Markov pada |X - mu| dengan MAD dan pada fungsi kelebihan max(X - d, 0).</p>
  <h4>Poin bahasan</h4><p>Data galat dengan MAD = 0,8 cm; data banjir dengan E[max(X - 10, 0)] = 0,5 m; evaluasi batas ekor.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang X real dan d konstan, berlaku P(|X - mu| ≥ c) ≤ E[|X - mu|]/c dan P(X ≥ d + c) ≤ E[max(X - d, 0)]/c [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembilang benar-benar E[|X - mu|] atau E[max(X - d, 0)], bukan |E[X - mu]|.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: tinggi air sungai harian X memiliki rata-rata kelebihan di atas level siaga 10 m sebesar E[max(X - 10, 0)] = 0,5 m. Batas atas peluang air mencapai ≥ 12 m (kelebihan ≥ 2 m) adalah P(X ≥ 12) ≤ 0,5/2 = 0,25 (25%). Latihan: jika E[|X - 50|] = 4, tentukan batas bawah P(40 &lt; X &lt; 60) (hasil: 1 - 4/10 = 0,60).</p>
  <h4>Batas Cakupan</h4><p>Menutup blok latihan Markov sebelum beralih ke blok latihan Chebyshev.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3D dan 3E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai d = 10 ke penyebut alih-alih selisih c = 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Chebyshev</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi 5 kelompok latihan terhitung bertahap untuk menguasai Chebyshev dua sisi, Cantelli satu sisi, rentang toleransi terbalik, dan ukuran sampel.</p>
  <details>
  <summary><h3>A. Latihan Chebyshev dua sisi untuk berbagai nilai k dan c</h3></summary>
  <p><strong>Catatan:</strong> Melatih konversi antara jarak mutlak c dan kelipatan simpangan baku k = c/sigma pada soal berparameter nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas atas ekor dua sisi dan batas bawah rentang pusat tanpa galat aritmetika.</p>
  <h4>Poin bahasan</h4><p>mu = 120, sigma = 8; evaluasi rentang [104, 136], [100, 140], dan [96, 144]; konversi ke persentase.</p>
  <h4>Definisi &amp; notasi</h4><p>Chebyshev dua sisi: P(|X - mu| ≥ c) ≤ sigma^2 / c^2 dan P(|X - mu| &lt; c) ≥ 1 - sigma^2 / c^2 [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah batas bawah dan atas menjadi selisih simetris c = (b - a)/2; pastikan titik tengah (a + b)/2 = mu.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: tekanan darah sistolik memiliki mu = 120 mmHg dan sigma = 8 mmHg. (1) Rentang [104, 136]: c = 16, k = 2 -&gt; P(104 &lt; X &lt; 136) ≥ 1 - 1/4 = 75%. (2) Rentang [100, 140]: c = 20, k = 2,5 -&gt; ≥ 1 - 1/6,25 = 84%. (3) Rentang [96, 144]: c = 24, k = 3 -&gt; ≥ 1 - 1/9 = 88,89%. Latihan: hitung batas atas P(X ≤ 104 atau X ≥ 136) (hasil: ≤ 25%).</p>
  <h4>Batas Cakupan</h4><p>Jika selang tidak simetris di sekitar mu, perbesar ke selang simetris terbesar atau pecah menjadi dua Cantelli.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4A dan Bab 5A [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Menghitung k memakai varians 64 alih-alih simpangan baku 8.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Cantelli satu sisi versus Chebyshev dua sisi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keduanya pada batas ekor kanan dan ekor kiri guna membiasakan pemilihan Cantelli untuk satu ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan menghitung P(X ≥ mu + c) ≤ sigma^2 / (sigma^2 + c^2) dengan cepat.</p>
  <h4>Poin bahasan</h4><p>mu = 50, sigma = 10; evaluasi P(X ≥ 60), P(X ≥ 70), P(X ≤ 20); perbandingan dengan Chebyshev dua sisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk satu sisi ekor kanan atau kiri, Cantelli 1/(1 + k^2) selalu lebih ketat daripada Chebyshev 1/k^2 [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k = |a - mu| / sigma, lalu evaluasi 1/(1 + k^2) untuk satu sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: waktu penyelesaian tugas memiliki mu = 50 menit dan sigma = 10 menit. (1) P(X ≥ 60) -&gt; k = 1: Chebyshev 1,00 (trivial) vs Cantelli 1/2 = 0,50! (2) P(X ≥ 70) -&gt; k = 2: Chebyshev 0,25 vs Cantelli 1/5 = 0,20! (3) P(X ≤ 20) -&gt; k = 3: Chebyshev 0,1111 vs Cantelli 1/10 = 0,10! Latihan: hitung batas bawah P(X &lt; 75) memakai Cantelli (hasil: k = 2,5 -&gt; 1 - 1/7,25 ≈ 86,21%).</p>
  <h4>Batas Cakupan</h4><p>Cantelli juga berlaku simetris untuk ekor kiri P(X ≤ mu - c).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4D secara tuntas.</p>
  <h4>Kesalahan umum</h4><p>Menulis batas satu sisi sebagai 0,5 * 1/k^2 tanpa asumsi simetri.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menentukan rentang toleransi dari target probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian soal terbalik: diketahui target peluang minimum p, tentukan rentang [mu - c, mu + c].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung nilai c = sigma / akar(1 - p) untuk sebarang target 0 &lt; p &lt; 1.</p>
  <h4>Poin bahasan</h4><p>Target p = 0,75; 0,84; 0,90; 0,96; perbandingan lebar rentang Chebyshev dengan lebar Normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari 1 - 1/k^2 = p diperoleh k = 1 / akar(1 - p) sehingga c = sigma / akar(1 - p) [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung alpha = 1 - p, ambil akar kuadratnya, lalu bagi sigma dengan akar(alpha).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: mesin mengisi botol dengan mu = 600 ml dan sigma = 5 ml. Untuk menjamin minimal p = 96% botol dalam rentang [600 - c, 600 + c] tanpa asumsi sebaran: alpha = 0,04 -&gt; akar(0,04) = 0,20 -&gt; k = 5 -&gt; c = 5 * 5 = 25 ml (rentang 575 ml hingga 625 ml). Latihan: tentukan rentang untuk target minimal p = 84% (hasil: alpha=0,16 -&gt; k=2,5 -&gt; 600 ± 12,5 ml).</p>
  <h4>Batas Cakupan</h4><p>Hasil bisa diperketat bila kita hanya butuh batas atas satu sisi (memakai Cantelli k = akar((1-p)/p)).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 5D langsung ke soal rancangan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai k = 2 untuk 95% alih-alih k = 4,47.</p>
  </details>
  <details>
  <summary><h3>D. Latihan ukuran sampel Chebyshev dan perbandingan dengan Hoeffding</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan n minimum untuk estimasi rata-rata sampel X-bar_n maupun proporsi p-hat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung n dari rumus Chebyshev dan membandingkannya dengan Hoeffding bila peubah terbatas di [0, 1].</p>
  <h4>Poin bahasan</h4><p>Target eps = 0,04, alpha = 0,05 pada proporsi [0, 1]; target eps = 2, alpha = 0,05 pada mean dengan sigma = 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Chebyshev: n ≥ sigma^2 / (alpha eps^2). Hoeffding pada [0, 1]: n ≥ ln(2/alpha) / (2 eps^2) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bulatkan ukuran sampel ke ATAS (fungsi ceil) agar jaminan risiko tidak dilanggar.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: ingin mengestimasi proporsi cacat p dalam [0, 1] dengan galat eps = 0,04 dan risiko alpha = 0,05. (1) Chebyshev (sigma^2 ≤ 0,25): n ≥ 0,25 / (0,05 * 0,0016) = 3.125 sampel. (2) Hoeffding: n ≥ ln(40) / (2 * 0,0016) = 3,6889 / 0,0032 = 1.152,8 -&gt; 1.153 sampel (hemat 63% sampel!). Latihan: hitung n Chebyshev jika sigma = 10, eps = 2, alpha = 0,05 (hasil: 100 / 0,2 = 500 sampel).</p>
  <h4>Batas Cakupan</h4><p>Keduanya memberi jaminan eksak bebas-sebaran (berbeda dengan CLT yang hanya asimtotik).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4E dan Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah (misal 1.152) sehingga sedikit melanggar batas alpha.</p>
  </details>
  <details>
  <summary><h3>E. Latihan selang tidak simetris dan gabungan batas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan soal yang menanyakan P(a &lt; X &lt; b) ketika a dan b tidak berjarak sama dari mean mu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih strategi pemecahan paling ketat: dua Cantelli terpisah atau satu Chebyshev simetris.</p>
  <h4>Poin bahasan</h4><p>mu = 100, sigma = 10; diminta batas bawah P(85 &lt; X &lt; 130); perbandingan Chebyshev (c = min(15, 30) = 15) vs dua Cantelli.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan union bound pada dua ekor: P(X ≤ a atau X ≥ b) ≤ P(X ≤ a) + P(X ≥ b), masing-masing dibatasi oleh Cantelli [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua cara dan ambil batas bawah yang paling besar (paling ketat!).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal terhitung: mu = 100, sigma = 10; cari batas bawah P(85 &lt; X &lt; 130). Jarak kiri k_1 = 15/10 = 1,5; jarak kanan k_2 = 30/10 = 3. (1) Chebyshev simetris (pakai k kecil = 1,5): 1 - 1/2,25 = 55,56%. (2) Union bound dua Cantelli: P(ekor) ≤ 1/(1+2,25) + 1/(1+9) = 0,3077 + 0,10 = 0,4077 -&gt; batas bawah = 59,23% (lebih tajam 3,67%!). Latihan: hitung batas bawah P(80 &lt; X &lt; 140) dengan kedua cara (hasil: Chebyshev 75% vs Cantelli 1 - (0,20 + 0,0588) = 74,12%; di sini Chebyshev menang tipis!).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan pentingnya menghitung kedua pendekatan pada selang tidak simetris.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi soal industri nyata pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata jarak (15 + 30)/2 = 22,5 untuk Chebyshev padahal melanggar sisi kiri!</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita jaminan mutu produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membawa Markov, Chebyshev, Cantelli, dan union bound ke lini produksi nyata: pengisian kemasan, dimensi komponen, dan klaim garansi.</p>
  <details>
  <summary><h3>A. Pengendalian berat bersih kemasan tanpa asumsi sebaran</h3></summary>
  <p><strong>Catatan:</strong> Menjamin proporsi minimal kemasan memenuhi label berat minimum dengan Chebyshev/Cantelli saat distribusi mesin belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung setelan rata-rata target mu_target agar tingkat kekurangan berat (underfill) ≤ alpha.</p>
  <h4>Poin bahasan</h4><p>Label berat L = 500 g; sigma mesin = 4 g; target risiko P(X &lt; 500) ≤ 0,05 (5%); penentuan setelan mu_target dengan Cantelli vs Normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menjamin P(X &lt; L) ≤ alpha satu sisi memakai Cantelli, setelan rata-rata target memenuhi mu_target = L + sigma * akar((1 - alpha) / alpha) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan 1/(1 + k^2) = alpha -&gt; k = akar((1 - alpha)/alpha), lalu setel mu_target = L + k sigma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: label L = 500 g, sigma = 4 g, target risiko gagal ≤ 5% (alpha = 0,05). Cantelli: k = akar(0,95/0,05) = akar(19) ≈ 4,359, sehingga mu_target = 500 + 4*4,359 = 517,44 g (aman total!). Bila distribusi diketahui Normal: k = 1,645, sehingga cukup mu_target = 500 + 4*1,645 = 506,58 g (hemat 10,86 g bahan per kemasan!). Latihan: hitung mu_target Cantelli jika alpha = 0,10 (hasil: k = 3 -&gt; 512 g).</p>
  <h4>Batas Cakupan</h4><p>Selisih 10,86 g menunjukkan nilai ekonomis dari mengetahui atau memvalidasi distribusi mesin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke analisis trade-off biaya di Bab 17 [S2, Sec. 10.1].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan setelan Normal 506,58 g tanpa memverifikasi apakah data benar-benar Normal.</p>
  </details>
  <details>
  <summary><h3>B. Jaminan tingkat cacat dimensi komponen pada rentang [LSL, USL]</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Chebyshev dua sisi untuk memverifikasi apakah kemampuan mesin (mu, sigma) memenuhi batas spesifikasi teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas bawah tingkat lolos uji (yield) dari nilai C_p dan spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Batas bawah LSL dan atas USL; pusat tepat mu = (LSL + USL)/2; hubungan k dengan indeks kemampuan proses C_p = (USL - LSL)/(6 sigma) -&gt; k = 3 C_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika proses terpusat di tengah spesifikasi [LSL, USL], maka k = 3 C_p sehingga jaminan hasil lolos Chebyshev adalah Yield ≥ 1 - 1 / (9 C_p^2) [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung C_p = (USL - LSL)/(6 sigma); substitusikan k = 3 C_p ke rumus 1 - 1/k^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toleransi baut adalah 10,00 ± 0,12 mm (lebar 0,24 mm) dengan mu = 10,00 dan sigma = 0,02 mm. Diperoleh C_p = 0,24 / (6*0,02) = 2,00 (kapabilitas enam sigma!), jadi k = 6. Chebyshev menjamin minimal 1 - 1/36 = 97,22% baut lolos tanpa asumsi sebaran apa pun! Untuk C_p = 1,00 (k = 3), jaminan bebas-sebaran adalah 88,89%. Latihan: berapa C_p minimum agar Chebyshev menjamin yield ≥ 99%? (hasil: 9 C_p^2 ≥ 100 -&gt; C_p ≥ 10/3 ≈ 3,33).</p>
  <h4>Batas Cakupan</h4><p>Untuk proses tak terpusat (C_pk &lt; C_p), gunakan strategi selang tak simetris Bab 14E.</p>
  <h4>Keterkaitan</h4><p>Menjembatani statistika industri (SQC) dengan ketaksamaan klasik.</p>
  <h4>Kesalahan umum</h4><p>Menyebut nilai C_p = 1,00 menjamin 99,73% lolos padahal angka itu hanya berlaku untuk Normal!</p>
  </details>
  <details>
  <summary><h3>C. Batas atas klaim garansi produk memakai Markov</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas atas persentase unit yang gagal di masa garansi ketika hanya rata-rata umur atau rata-rata biaya perbaikan yang tercatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan Markov pada biaya klaim tahunan dan Markov terbalik pada batas umur.</p>
  <h4>Poin bahasan</h4><p>Rata-rata biaya klaim per unit E[C] = Rp50.000; ambang klaim tinggi Rp250.000; estimasi plafon anggaran cadangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika biaya klaim C ≥ 0 memiliki rata-rata mu, maka fraksi unit dengan klaim ≥ a tidak pernah melebihi mu / a [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan batas fraksi beserta plafon maksimum cadangan kas = N * P_batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari N = 10.000 unit terjual, rata-rata biaya perbaikan garansi per unit tercatat Rp50.000. Paling banyak berapa unit yang mungkin menelan biaya perbaikan ≥ Rp250.000? Markov memberi P(C ≥ 250.000) ≤ 50.000/250.000 = 0,20, yaitu paling banyak 2.000 unit. Latihan: jika rata-rata jumlah keluhan per 100 produk adalah 4 (bulat), batas atas peluang &gt; 10 keluhan per 100 produk? (hasil: 4/11 ≈ 36,36%).</p>
  <h4>Batas Cakupan</h4><p>Untuk jaminan eksak total biaya 10.000 unit, gunakan Chebyshev jumlah atau Hoeffding.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2A dan 3A ke konteks bisnis KDP/manufaktur.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Markov pada selisih rugi-laba (bisa negatif) tanpa menggeser batas bawah.</p>
  </details>
  <details>
  <summary><h3>D. Keandalan sistem multi-komponen dengan Union Bound</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas bawah keandalan suatu paket produk yang terdiri dari beberapa sub-komponen bebas maupun berkorelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan union bound untuk mengalokasikan anggaran tingkat kegagalan tiap sub-komponen.</p>
  <h4>Poin bahasan</h4><p>Sistem m = 10 komponen; target keandalan sistem ≥ 95% (risiko gagal ≤ 5%); alokasi risiko per komponen ≤ 0,5%.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah sistem gagal bila salah satu dari m komponen gagal, maka P(Sistem Gagal) ≤ jumlah_{i=1}^m P(Komponen i gagal) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk target risiko total alpha dengan m komponen setara, tetapkan target kegagalan tiap komponen ≤ alpha / m.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah perangkat elektronik terdiri dari m = 8 modul. Manajemen menuntut paling banyak 4% unit gagal uji akhir. Dengan union bound, cukup memastikan tiap modul memiliki tingkat gagal ≤ 4%/8 = 0,5%, tanpa perlu menguji korelasi antar-modul. Latihan: jika m = 10 modul dan tiap modul diketahui gagal ≤ 0,002, berapa jaminan keandalan minimum sistem? (hasil: ≥ 1 - 0,02 = 98%).</p>
  <h4>Batas Cakupan</h4><p>Untuk komponen bebas penuh, keandalan eksak (1 - p)^m biasanya sedikit lebih tinggi dari 1 - m p.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 10A langsung ke perancangan spesifikasi mutu.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan tingkat gagal alih-alih menjumlahkannya.</p>
  </details>
  <details>
  <summary><h3>E. Audit jaminan mutu lot kiriman dengan Hoeffding</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran sampel inspeksi acak n agar rata-rata cacat lot berada dalam toleransi eps dari populasi tanpa asumsi Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih antara ukuran sampel Chebyshev dan Hoeffding untuk inspeksi lot produk terbatas.</p>
  <h4>Poin bahasan</h4><p>Skor mutu produk X_i dalam [0, 1]; toleransi eps = 0,03; kepercayaan 95% (alpha = 0,05); perbandingan biaya inspeksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan inspeksi bebas pada skor terbatas [0, 1], Hoeffding menjamin P(|X-bar_n - mu| ≥ eps) ≤ 2 exp(-2 n eps^2) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya sampel Chebyshev (5.556 unit) vs Hoeffding (2.050 unit) saat merencanakan protokol inspeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah lot 100.000 unit diinspeksi untuk memastikan rata-rata skor cacat dalam [0, 1] meleset paling banyak eps = 0,03 dengan risiko salah ≤ 5%. Protokol Hoeffding membutuhkan n = 2.050 sampel (menghemat 3.506 uji destruktif dibanding Chebyshev 5.556 sampel!). Latihan: bila risiko diperketat menjadi alpha = 0,01 (kepercayaan 99%), hitung n Hoeffding (hasil: ln(200)/0,0018 = 2.944 sampel).</p>
  <h4>Batas Cakupan</h4><p>Untuk lot kecil tanpa pengembalian, koreksi faktor populasi hingga memberi hasil lebih tajam lagi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10D ke keputusan penghematan biaya nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Normal 385 unit lalu mengklaim itu adalah jaminan eksak bebas-sebaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir ketatnya batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengukur kualitas suatu batas (rasio kelonggaran batas / eksak), batas khusus sebaran unimodal (Vysochanskij-Petunin), dan batas tail perbandingan.</p>
  <details>
  <summary><h3>A. Mengukur rasio kelonggaran (slack ratio = batas / eksak)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan rasio R = U / P_eksak untuk menilai apakah suatu batas cukup dekat untuk keputusan praktis atau terlalu pesimistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menafsirkan rasio kelonggaran pada beberapa nilai k di berbagai sebaran.</p>
  <h4>Poin bahasan</h4><p>R = U / P_eksak ≥ 1; R = 1 berarti batas tajam sempurna; perbandingan R untuk Markov, Chebyshev, Cantelli, dan Chernoff.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kelonggaran didefinisikan sebagai R = U / P(A) (untuk P(A) &gt; 0). Makin dekat R ke 1, makin tajam batas tersebut [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung U dan P(A) pada nilai k yang sama, lalu hitung R = U / P(A) untuk membandingkan efisiensi tiap metode.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada X ~ Eksponensial(1) dan k = 3 (a = 4, P(X ≥ 4) = e^{-4} ≈ 0,01832): (1) Markov = 1/4 = 0,25 -&gt; R = 13,65; (2) Chebyshev dua sisi = 1/9 = 0,1111 -&gt; R = 6,07; (3) Cantelli satu sisi = 1/10 = 0,10 -&gt; R = 5,46. Terlihat Cantelli 2,5 kali lebih tajam dari Markov pada ambang ini! Latihan: hitung rasio kelonggaran Chebyshev untuk Z ~ N(0, 1) pada k = 3 (P_eksak = 0,0027) (hasil: 0,1111 / 0,0027 ≈ 41,15).</p>
  <h4>Batas Cakupan</h4><p>Rasio besar tidak berarti batas salah, hanya berarti kelas distribusi yang dicakupnya sangat luas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik utama untuk Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas U = 0,10 dengan rasio R = 5 berarti peluang sebenarnya 0,50 (terbalik!).</p>
  </details>
  <details>
  <summary><h3>B. Memperketat Chebyshev untuk sebaran unimodal (Vysochanskij-Petunin)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penyempurnaan luar biasa: bila sebaran diketahui memiliki satu puncak (unimodal), batas Chebyshev langsung menyusut dengan faktor 4/9!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan batas Vysochanskij-Petunin P(|X - mu| ≥ k sigma) ≤ 4 / (9 k^2) untuk k ≥ akar(8/3) ≈ 1,633.</p>
  <h4>Poin bahasan</h4><p>Syarat tambahan unimodal (tidak dua puncak); faktor pengali 4/9 ≈ 0,4444 (memotong batas lebih dari setengah!); kasus khusus k = 3 (4,94% vs 11,11%).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang peubah acak unimodal dengan mean mu dan varians sigma^2 &lt; inf, serta k ≥ akar(8/3) ≈ 1,633, berlaku P(|X - mu| ≥ k sigma) ≤ 4 / (9 k^2) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah data secara fisik hanya memiliki satu modus (bukan campuran dua populasi). Jika ya dan k ≥ 1,633, kalikan batas Chebyshev dengan 4/9.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada k = 2, Chebyshev memberi ≤ 25% (minimal 75% di dalam). Dengan asumsi unimodal saja (tanpa perlu Normal!), Vysochanskij-Petunin memberi ≤ 4/36 = 11,11% (minimal 88,89% di dalam!). Pada k = 3, batas turun dari 11,11% menjadi 4/81 = 4,94% (minimal 95,06% di dalam , sangat dekat dengan 95%!). Latihan: hitung batas bawah P(|X - mu| &lt; 2,5 sigma) untuk sebaran unimodal (hasil: 1 - 4/(9*6,25) ≈ 92,89%).</p>
  <h4>Batas Cakupan</h4><p>Untuk sebaran simetris unimodal terhadap mu, batas Gauss berlaku untuk semua k &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Memberikan jalan tengah emas antara Chebyshev terlalu longgar dan asumsi Normal terlalu ketat [S2, Sec. 10.1].</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor 4/9 pada sebaran campuran bimodal (misal campuran tinggi badan dua kelompok jauh berbeda).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa batas 4/9 unimodal sangat dekat dengan aturan praktis 95%</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan misteri praktis mengapa aturan 3 sigma pada sebaran unimodal saja sudah menjamin &gt; 95% data tanpa mengasumsikan kurva lonceng Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan secara adil jaminan Chebyshev (88,9%), Vysochanskij-Petunin (95,1%), dan Normal (99,7%).</p>
  <h4>Poin bahasan</h4><p>Tiga tingkat asumsi pada k = 3: bebas (88,89%); unimodal (95,06%); Normal (99,73%); dampak pada rancangan toleransi.</p>
  <h4>Definisi &amp; notasi</h4><p>Asumsi unimodalitas menyingkirkan distribusi ekstrem tiga titik (Bab 4C) yang menempatkan massa terpisah di ±k sigma [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam laporan teknik, bila histogram sampel menunjukkan satu puncak jelas namun agak miring, laporkan jaminan Vysochanskij-Petunin 95% pada ±3 sigma.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada k = 3, rasio kelonggaran terhadap Normal turun dari 41,15 (Chebyshev) menjadi 18,30 (VP). Pada k = 2, VP menjamin 88,9% vs Normal 95,4% (selisih hanya 6,5 poin persen!). Latihan: pada k berapa VP menjamin minimal 98% data di dalam mu ± k sigma? (hasil: 4/(9 k^2) ≤ 0,02 -&gt; k ≥ akar(200/9) ≈ 4,714).</p>
  <h4>Batas Cakupan</h4><p>Catatan sejarah: ini dikenal juga sebagai aturan 3 sigma versi Pukelsheim (1994).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke pemilihan standar mutu di Bab 15 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan syarat k ≥ 1,633 secara keliru untuk k = 1.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir ketatnya batas dengan eksperimen simulasi mental (kasus tiga sebaran)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan menyeluruh pada k = 2 dan k = 3 melintasi Uniform, Normal, Eksponensial, dan Laplace.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih tingkat asumsi paling efisien berdasarkan karakteristik visual data.</p>
  <h4>Poin bahasan</h4><p>Perbandingan P(|X - mu| ≥ k sigma) untuk Uniform, Normal, Eksponensial, dan Laplace vs Chebyshev, VP, dan Chernoff.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel lintas-sebaran memvalidasi secara empiris bahwa batas bebas-sebaran selalu berada di atas seluruh peluang eksak [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks 4 distribusi x 3 batas pada k = 3 untuk melihat performa masing-masing secara visual.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada k = 3: Uniform eksak = 0%; Normal eksak = 0,27%; Eksponensial eksak = 1,83%; Laplace eksak = 1,44% (karena exp(-3 akar(2))). Bandingkan batas atas: VP = 4,94%; Cantelli = 10,00%; Chebyshev = 11,11%. Seluruh nilai eksak berada rapi di bawah 4,94%! Latihan: cek Laplace(0, 1) pada k = 2 (eksak e^{-2 akar(2)} ≈ 5,91%, masih di bawah VP 11,11%!).</p>
  <h4>Batas Cakupan</h4><p>Untuk distribusi bimodal ekstrem seperti {mu - 3 sigma, mu, mu + 3 sigma}, VP gagal dan hanya Chebyshev (11,11%) yang bertahan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis verifikasi akhir pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan batas VP tanpa terlebih dahulu memeriksa apakah ada dua puncak berbeda pada data.</p>
  </details>
  <details>
  <summary><h3>E. Kapan harus berhenti memakai batas dan beralih ke pemodelan penuh</h3></summary>
  <p><strong>Catatan:</strong> Memberi pedoman dewasa tentang kapan batas bebas-sebaran terlalu mahal (terlalu konservatif) sehingga pengumpulan data untuk pemodelan distribusi penuh layak dibiayai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai trade-off antara biaya analisis statistik versus biaya over-design dari batas yang terlalu longgar.</p>
  <h4>Poin bahasan</h4><p>Indikator: batas menghasilkan keputusan tidak layak secara ekonomi (misal n = 50.000 sampel atau overfill 15 g per kemasan); manfaat memverifikasi asumsi distribusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan beralih dari batas ke model parametrik ditentukan oleh perbandingan nilai informasi distribusi penuh terhadap biaya over-engineering [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika selisih antara keputusan Chebyshev/Cantelli dan Normal cukup besar untuk membiayai studi sampel/uji goodness-of-fit, lakukan pemodelan distribusi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada Bab 15A, Cantelli meminta overfill 17,44 g sedangkan Normal meminta 6,58 g (selisih 10,86 g per kemasan). Untuk produksi 1.000.000 kemasan per tahun dengan harga bahan Rp100/g, selisih biaya mencapai Rp1,086 miliar/tahun! Jelas sangat layak menginvestasikan waktu memvalidasi distribusi mesin atau memakai VP unimodal (k = akar(4/(9*0,05)) ≈ 2,98 -&gt; overfill 11,92 g). Latihan: hitung penghematan per kemasan bila memakai batas Cantelli vs Chebyshev dua sisi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis keputusan Bayesian formal.</p>
  <h4>Keterkaitan</h4><p>Menghantar langsung ke Bab 17 (Ketidaksetaraan dan rancangan).</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai batas terlonggar secara dogmatis meski selisih biayanya jauh melampaui biaya riset data.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ketidaksetaraan dan rancangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memakai ketaksamaan sebagai alat perancangan proaktif: menentukan anggaran varians, ukuran sampel, dan margin keamanan sistem.</p>
  <details>
  <summary><h3>A. Merancang batas toleransi varians (error budgeting)</h3></summary>
  <p><strong>Catatan:</strong> Membalik Chebyshev untuk menjawab: berapa simpangan baku maksimum sigma_max yang boleh dimiliki proses agar spesifikasi terpenuhi?</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sigma_max = c * akar(alpha) untuk target toleransi c dan tingkat cacat maksimum alpha.</p>
  <h4>Poin bahasan</h4><p>Dari sigma^2 / c^2 ≤ alpha diperoleh sigma_max = c * akar(alpha); contoh perancangan mesin presisi dan anggaran varians beberapa tahap.</p>
  <h4>Definisi &amp; notasi</h4><p>Agar Chebyshev menjamin P(|X - mu| ≥ c) ≤ alpha, varians proses wajib memenuhi sigma^2 ≤ alpha c^2, yaitu sigma ≤ c akar(alpha) [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) tetapkan toleransi c; (2) tetapkan batas cacat alpha; (3) hitung sigma_max = c akar(alpha); (4) bagi varians total ke beberapa sub-tahap bebas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: toleransi diameter poros adalah c = 0,10 mm dengan tingkat cacat maksimal alpha = 0,04 (4%). Berdasarkan Chebyshev, simpangan baku maksimum mesin yang diizinkan adalah sigma_max = 0,10 * akar(0,04) = 0,02 mm (Var ≤ 0,0004 mm^2). Bila proses terdiri dari 2 tahap bebas setara, varians masing-masing tahap harus ≤ 0,0002 mm^2 (SD ≤ 0,0141 mm). Latihan: hitung sigma_max bila memakai VP unimodal (hasil: c * akar(9 alpha / 4) = 0,03 mm!).</p>
  <h4>Batas Cakupan</h4><p>Peningkatan asumsi unimodal melonggarkan tuntutan mesin sebesar 50% (dari 0,02 mm ke 0,03 mm)!</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep Bab 4A, 10B, dan 16B untuk insinyur rancangan.</p>
  <h4>Kesalahan umum</h4><p>Membagi SD maksimum dengan 2 alih-alih akar(2) saat merancang dua tahap bebas setara.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan cadangan kapasitas dan buffer antrean dengan Cantelli</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Cantelli untuk merancang kapasitas cadangan (buffer) ruang, baterai, atau dana darurat tanpa mengasumsikan distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung buffer B = k sigma agar peluang kehabisan kapasitas ≤ alpha.</p>
  <h4>Poin bahasan</h4><p>Kapasitas total K = mu + B; syarat P(X &gt; mu + B) ≤ alpha; Cantelli memberi B = sigma * akar((1 - alpha)/alpha).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk menjamin peluang kapasitas terlampaui ≤ alpha secara bebas-sebaran, cadangan di atas rata-rata memenuhi B ≥ sigma akar((1 - alpha) / alpha) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan B_Cantelli terhadap B_Normal (z_alpha * sigma) untuk mengevaluasi margin pengaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: permintaan daya listrik rata-rata mu = 500 kW dengan SD = 40 kW. Untuk jaminan bebas-sebaran peluang mati lampu ≤ 10% (alpha = 0,10), Cantelli meminta B = 40 * akar(0,9/0,1) = 40 * 3 = 120 kW (kapasitas total 620 kW). Untuk alpha = 5%, k naik ke 4,359 sehingga kapasitas 674 kW. Latihan: berapa kapasitas total yang dibutuhkan bila alpha = 20% (k = 2)? (hasil: 580 kW).</p>
  <h4>Batas Cakupan</h4><p>Bila permintaan diketahui terbatas atau berdistribusi Poisson/Gamma, Chernoff memberi kapasitas lebih hemat.</p>
  <h4>Keterkaitan</h4><p>Memperkuat hubungan ke studi kasus cadangan biaya pada Buku 16 Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai k = 1,645 (Normal) untuk alpha = 5% pada sistem yang rentan lonjakan ekstrem.</p>
  </details>
  <details>
  <summary><h3>C. Merancang ukuran sampel eksperimen sebelum pengambilan data</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan praktis kurva ukuran sampel n(eps, alpha) untuk Chebyshev, Hoeffding, dan pendekatan CLT Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rumus n yang paling tepat sesuai risiko dan ketersediaan anggaran sampel.</p>
  <h4>Poin bahasan</h4><p>Ketergantungan kuadratik 1/eps^2 pada semua metode; ketergantungan 1/alpha (Chebyshev) vs ln(2/alpha) (Hoeffding); tabel n untuk beberapa kombinasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memangkas toleransi galat eps menjadi setengahnya, seluruh metode (Chebyshev, Hoeffding, CLT) menuntut ukuran sampel n meningkat 4 kali lipat [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dua rasio penting: (1) eps dibagi 2 -&gt; n kali 4; (2) alpha dibagi 10 -&gt; n Chebyshev kali 10, sedangkan n Hoeffding hanya bertambah ln(10)/(2 eps^2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan pada eps = 0,05 untuk proporsi [0, 1]: pada alpha = 0,10: Chebyshev 1000 | Hoeffding 600 | Normal 271. Pada alpha = 0,05: Chebyshev 2000 | Hoeffding 738 | Normal 385. Pada alpha = 0,01: Chebyshev 10000 | Hoeffding 1060 | Normal 664. Terlihat semakin ketat alpha, Hoeffding semakin mendekati Normal dan jauh meninggalkan Chebyshev! Latihan: hitung n Hoeffding pada eps = 0,05, alpha = 0,001 (hasil: ln(2000)/0,005 ≈ 1.521).</p>
  <h4>Batas Cakupan</h4><p>Batas Hoeffding hanya berlaku untuk peubah terbatas [a, b].</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman langsung untuk eksperimen lapangan atau riset pasar.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan ukuran sampel 2 kali akan memotong margin galat menjadi setengahnya.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga stabilitas dengan batas korelasi Cauchy-Schwarz</h3></summary>
  <p><strong>Catatan:</strong> Merancang portofolio atau sistem sensor gabungan dengan membatasi korelasi terburuk antar unit memakai Cauchy-Schwarz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung batas atas varians total ketika korelasi antar unit tidak diketahui persis (hanya diketahui ≤ rho_max).</p>
  <h4>Poin bahasan</h4><p>Var(sum X_i) ≤ n sigma^2 [1 + (n - 1) rho_max]; pengaruh kecil rho_max = 0,1 pada n besar (menghentikan manfaat diversifikasi!).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n peubah bervarians sama sigma^2 dengan korelasi maksimum antar pasang rho_max, berlaku Var(S_n) ≤ n sigma^2 [1 + (n - 1) rho_max] [S1, Sec. 8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan suku pertama n sigma^2 (diversifikasi) terhadap suku kedua n(n-1) sigma^2 rho_max (risiko sistemik).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: n = 100 sensor masing-masing SD = 1. Bila bebas (rho_max = 0): SD rata-rata = 1/akar(100) = 0,10. Bila ada gangguan bersama kecil rho_max = 0,09: Var(X-bar) ≤ (1 + 99*0,09)/100 = 0,0991 -&gt; SD rata-rata ≈ 0,315 (lebih dari 3 kali lebih buruk dari bebas!). Berapa pun n ditambah, SD rata-rata tidak pernah turun di bawah akar(0,09) = 0,30! Latihan: tentukan batas bawah SD rata-rata bila rho_max = 0,04 dan sigma = 2 (hasil: 2*0,2 = 0,40).</p>
  <h4>Batas Cakupan</h4><p>Pelajaran emas desain: menghilangkan sumber korelasi bersama jauh lebih efektif daripada menambah jumlah sensor.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9B dan 10B ke rekayasa nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyangka SD rata-rata selalu menuju 0 saat n menuju tak hingga meski terdapat korelasi positif tetap.</p>
  </details>
  <details>
  <summary><h3>E. Merancang transformasi penstabil varians menggunakan Jensen</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan hampiran delta dari Bab 7E untuk memahami efek transformasi nonlinier terhadap ukuran penyebaran risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan dampak fungsi cembung vs cekung terhadap mean dan kestabilan rancangan.</p>
  <h4>Poin bahasan</h4><p>Risiko cembung (penalti kuadratik membesarkan ekspektasi kerugian); risiko cekung (utilitas logaritmik menghukum volatilitas); prinsip diversifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena E[g(X)] ≥ g(E[X]) untuk g cembung dan sebaliknya untuk g cekung, memperkecil varians X selalu memperbaiki ekspektasi bagi fungsi utilitas cekung (risk-averse) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tanda g''(mu): bila g'' &gt; 0 (biaya cembung), volatilitas menaikkan rata-rata biaya; bila g'' &lt; 0 (utilitas cekung), volatilitas menurunkan rata-rata kepuasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penalti keterlambatan pengiriman adalah g(X) = 10 X^2 (dalam ribu rupiah, cembung). Pemasok A selalu terlambat tepat 2 hari -&gt; biaya = 40 ribu. Pemasok B terlambat 0 hari (50%) atau 4 hari (50%), sama-sama rata-rata 2 hari -&gt; rata-rata biaya = 0,5*(0 + 160) = 80 ribu (DUA KALI LEBIH MAHAL karena volatilitas!). Latihan: jika utilitas U(W) = ln W, mengapa hadiah pasti 50 juta lebih disukai dari undian {10 juta, 90 juta} peluang 0,5? (hasil: ln 50 = 3,912 &gt; 0,5(ln 10 + ln 90) = 3,401).</p>
  <h4>Batas Cakupan</h4><p>Teori utilitas von Neumann-Morgenstern berada di cabang Ekonomi Matematika.</p>
  <h4>Keterkaitan</h4><p>Menutup blok perancangan dan mengantar ke kajian kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih pemasok atau mesin hanya berdasarkan rata-rata tanpa memperhatikan penalti varians pada fungsi biaya cembung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus batas penyimpangan pengukuran</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh ketidaksetaraan Buku 17 dalam satu kajian kasus presisi: mengaudit dan merancang batas penyimpangan alat ukur laboratorium.</p>
  <details>
  <summary><h3>A. Merumuskan kasus dan ringkasan statistik galat pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Menyusun data operasional alat ukur timbangan analitik beserta spesifikasi toleransi dan ketidakpastian bentuk distribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan seluruh informasi yang tersedia (dukungan, mean, SD, MAD, dan batas toleransi) ke perangkat ketaksamaan yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Skenario kalibrasi timbangan: galat E = X - x_sejati memiliki mu = 0 mg, sigma = 2,0 mg, MAD = 1,5 mg; toleransi spesifikasi adalah ±6,0 mg (c = 6, k = 3); asumsi unimodal diuji terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi kasus: E = X - x_sejati dengan E[E] = 0 mg, SD(E) = 2,0 mg (Var = 4,0 mg^2), E[|E|] = 1,5 mg, serta rentang lolos kalibrasi |E| &lt; 6,0 mg [S1, Sec. 8.2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pertama: cek konsistensi momen terlebih dahulu memakai Jensen! Wajib terpenuhi MAD (1,5) ≤ SD (2,0) , lolos!</p>
  <h4>Contoh &amp; latihan</h4><p>Data tambahan kasus: pada uji ketangguhan satu sisi, timbangan juga dipantau agar tidak kelebihan baca ≥ 5,0 mg (E ≥ 5,0 mg, k = 2,5). Selain itu, hasil penimbangan total adalah rata-rata dari n kali pengukuran ulang bebas. Tujuan utama: menetapkan jaminan peluang lolos paling ketat secara jujur pada tiga skenario asumsi (bebas, unimodal, Normal). Latihan: hitung rasio MAD/SD pada data kasus (hasil: 1,5/2,0 = 0,75, sedikit lebih kecil dari rasio Normal 0,7979 -&gt; indikasi ekor agak tipis atau sedang).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi sampel kecil untuk sigma itu sendiri; fokus pada analisis batas dari parameter terkalibrasi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konteks seluruh buku ke satu kasus laboratorium konkret [S1, Sec. 8.2].</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai angka 99,73% milik Normal tanpa memeriksa asumsi distribusi galat.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung batas penyimpangan dua sisi (Markov |E|, Chebyshev, VP, Normal)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat metode batas untuk peluang gagal kalibrasi P(|E| ≥ 6,0 mg) pada data yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun tabel perbandingan kuantitatif keempat metode dan mengecek rasio kelonggarannya.</p>
  <h4>Poin bahasan</h4><p>Markov pada |E|: 1,5/6 = 0,25; Chebyshev (k=3): 1/9 = 0,1111; Vysochanskij-Petunin (k=3): 4/81 = 0,0494; Normal (k=3): 0,0027.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ambang dua sisi c = 6,0 mg (k = 3,0), seluruh batas yang valid memenuhi P(|E| ≥ 6,0) ≤ min(MAD/6, 1/9) [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiap rumus dari yang paling sedikit asumsinya (Markov |E|) hingga yang paling kuat (Normal).</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil eksak pada P(|E| ≥ 6,0 mg): (1) Markov pada |E| (hanya butuh MAD = 1,5): ≤ 1,5/6 = 0,2500 (jaminan lolos ≥ 75,00%); (2) Chebyshev dua sisi (butuh SD = 2,0): ≤ 1/9 ≈ 0,1111 (jaminan lolos ≥ 88,89%); (3) Vysochanskij-Petunin (asumsi unimodal): ≤ 4/81 ≈ 0,0494 (jaminan lolos ≥ 95,06%); (4) Normal baku (asumsi Gaussian): = 0,0027 (lolos 99,73%). Rasio kelonggaran Chebyshev terhadap Normal = 41,15; VP terhadap Normal = 18,30. Latihan: berapa jaminan VP bila toleransi diperketat ke ±4,0 mg (k = 2)? (hasil: 1 - 4/36 = 88,89%).</p>
  <h4>Batas Cakupan</h4><p>Angka VP 95,06% hanya boleh dikutip setelah histogram kalibrasi mengonfirmasi satu puncak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 3D, 4A, 16A, dan 16B secara terintegrasi.</p>
  <h4>Kesalahan umum</h4><p>Memakai Markov pada E langsung (bukan |E|) yang akan menghasilkan 0/6 = 0 (keliru besar!).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung batas satu sisi kelebihan baca P(E ≥ 5,0 mg)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Cantelli satu sisi pada ambang E ≥ 5,0 mg (k = 2,5) dan membandingkannya dengan Chebyshev dua sisi serta batas Normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih Cantelli untuk menguji batas atas positif E ≥ 5,0 mg tanpa salah membagi 2.</p>
  <h4>Poin bahasan</h4><p>Ambang c = 5,0 mg, sigma = 2,0 mg -&gt; k = 2,5; Chebyshev dua sisi 1/6,25 = 0,1600; Cantelli 1/(1 + 6,25) = 0,1379; Normal satu sisi P(Z ≥ 2,5) = 0,0062.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk batas satu sisi E ≥ 5,0 mg (k = 2,5), Cantelli memberikan P(E ≥ 5,0) ≤ 4 / (4 + 25) = 4/29 ≈ 0,1379 [S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membandingkan Cantelli dengan Chebyshev dua sisi dan menolak angka palsu 0,5 * 0,16 = 0,08.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan: (1) Chebyshev dua sisi: 1/(2,5)^2 = 1/6,25 = 0,1600 (16,00%); (2) Cantelli satu sisi: 1/(1 + 6,25) = 4/29 ≈ 0,1379 (13,79% , hemat 2,21 poin persen tanpa asumsi tambahan!); (3) Normal satu sisi: P(Z ≥ 2,5) ≈ 0,0062 (0,62%). Latihan: hitung batas Cantelli untuk kelebihan baca E ≥ 4,0 mg (k = 2) (hasil: 1/5 = 0,20).</p>
  <h4>Batas Cakupan</h4><p>Jika diketahui E juga terbatas atas oleh M = 10 mg, periksa pula Markov terbalik atau Hoeffding.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4D dan Bab 12B secara tepat.</p>
  <h4>Kesalahan umum</h4><p>Membagi batas Chebyshev 0,16 menjadi 0,08 untuk satu sisi padahal distribusi belum terbukti simetris.</p>
  </details>
  <details>
  <summary><h3>D. Efek pengulangan n pengukuran bebas (menekan galat dengan WLLN)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa kali penimbangan ulang n harus dilakukan agar rata-rata E-bar_n terjamin berada dalam ±1,0 mg dengan peluang ≥ 95%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ukuran ulangan n memakai Chebyshev dan membandingkannya dengan Hoeffding (jika galat terbatas).</p>
  <h4>Poin bahasan</h4><p>Target toleransi eps = 1,0 mg; risiko alpha = 0,05 (95%); sigma = 2,0 mg; perhitungan n Chebyshev; simulasi jika galat terbatas di [-6, 6] memakai Hoeffding.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan Chebyshev pada rata-rata E-bar_n: n ≥ sigma^2 / (alpha eps^2). Jika galat terbatas di [-6, 6] (rentang 12 mg), Hoeffding memberi n ≥ (b - a)^2 ln(2/alpha) / (2 eps^2) [S1, Sec. 8.2; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua nilai n dan amati mengapa pada rentang lebar [-6, 6] Chebyshev terkadang lebih hemat dari Hoeffding!</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan: (1) Chebyshev: n ≥ 4 / (0,05 * 1) = 80 ulangan! (2) Hoeffding dengan rentang b - a = 12 mg: n ≥ 144 * ln(40) / 2 = 72 * 3,6889 = 265,6 -&gt; 266 ulangan! (Menarik: di sini Chebyshev menang 3,3x lebih hemat karena SD = 2 sangat kecil dibanding rentang lebar 12!). (3) Bila batas Normal sah: n ≥ (1,96 * 2 / 1)^2 ≈ 16 ulangan. Latihan: jika toleransi dilonggarkan menjadi eps = 2,0 mg, berapa n Chebyshev? (hasil: 4/(0,05*4) = 20 ulangan).</p>
  <h4>Batas Cakupan</h4><p>Pelajaran penting: Hoeffding unggul bila SD mendekati rentang maksimum (b-a)/2, bukan bila rentang jauh lebih lebar dari SD!</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 4E, 10D, dan 17C dalam temuan mengejutkan yang mendidik.</p>
  <h4>Kesalahan umum</h4><p>Mengira Hoeffding selalu menghasilkan n lebih kecil dari Chebyshev tanpa melihat rasio sigma / (b - a).</p>
  </details>
  <details>
  <summary><h3>E. Dampak korelasi drift suhu (Cauchy-Schwarz) pada pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi apa yang terjadi pada batas galat bila n = 80 pengukuran ulangan ternyata memiliki korelasi bersama kecil rho = 0,04 akibat drift suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menunjukkan bagaimana asumsi kebebasan yang dilanggar menggagalkan target 95% secara diam-diam.</p>
  <h4>Poin bahasan</h4><p>Var(E-bar_80) ≤ 4 [1 + 79*0,04] / 80 = 4 * 4,16 / 80 = 0,208 mg^2 (SD ≈ 0,456 mg); perbandingan dengan kasus bebas 0,05 mg^2 (SD = 0,224 mg).</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan korelasi bersama rho &gt; 0, varians rata-rata sampel dibatasi oleh Var(E-bar_n) ≤ (sigma^2 / n) [1 + (n - 1) rho] [S1, Sec. 8.5].</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan hasil Var(E-bar_80) kembali ke Chebyshev P(|E-bar_80| ≥ 1,0) ≤ Var / 1,0^2 dan periksa apakah masih ≤ 0,05.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhitungan: bila bebas (rho = 0), Var(E-bar_80) = 4/80 = 0,05 -&gt; P(|E-bar_80| ≥ 1) ≤ 0,05 (target 95% terpenuhi!). Namun bila ada drift suhu kecil rho = 0,04, Var(E-bar_80) melonjak 4,16 kali lipat menjadi 0,208 -&gt; batas Chebyshev melompat menjadi 20,8% (jaminan turun ke 79,2%!). Bahkan untuk n = 1000 sekalipun, varians tak akan pernah turun di bawah 4 * 0,04 = 0,16! Solusi nyata: kendalikan suhu ruangan, bukan sekadar menambah ulangan. Latihan: berapa rho maksimum agar n = 80 tetap memenuhi batas risiko ≤ 0,10? (hasil: 4(1+79*rho)/80 ≤ 0,10 -&gt; 1+79*rho ≤ 2 -&gt; rho ≤ 1/79 ≈ 0,0127).</p>
  <h4>Batas Cakupan</h4><p>Contoh nyata paling kuat mengapa korelasi sistemik lebih berbahaya dari derau acak.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9B, 10B, dan 17D ke satu kesimpulan teknik yang tajam.</p>
  <h4>Kesalahan umum</h4><p>Menambah jumlah pengulangan terus-menerus tanpa menyadari sumber galat bersama (drift suhu).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan audit kasus dan rekomendasi operasional</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan audit silang seluruh angka kajian kasus beserta rekomendasi praktis kalibrasi dan jembatan menuju Buku 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi seluruh perhitungan Bab 18 dan memilih kombinasi kebijakan pengukuran yang efisien.</p>
  <h4>Poin bahasan</h4><p>Audit konsistensi MAD ≤ SD; tabel ringkas 4 batas; cek syarat unimodal; rekomendasi kontrol suhu + 16–20 ulangan; jembatan ke Buku 18 (Teorema Batas / WLLN &amp; CLT).</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh kesimpulan kajian kasus telah terverifikasi secara aljabar terhadap hipotesis masing-masing ketaksamaan [S1, Sec. 8.2, 8.5; S2, Sec. 10.1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist akhir: (1) pastikan MAD ≤ SD; (2) pastikan ambang dua sisi memakai Chebyshev/VP dan satu sisi memakai Cantelli; (3) periksa efek korelasi drift; (4) dokumentasikan asumsi yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan terverifikasi: galat mu = 0, SD = 2,0 mg, MAD = 1,5 mg (rasio 0,75 ≤ 1 lolos Jensen). Peluang gagal ±6 mg: Markov |E| ≤ 25,00%; Chebyshev ≤ 11,11%; VP unimodal ≤ 4,94%; Normal = 0,27%. Satu sisi ≥ 5 mg: Cantelli ≤ 13,79% (lebih ketat dari Chebyshev 16,00%). Ulangan untuk ±1 mg (risiko ≤ 5%): Chebyshev 80 vs Hoeffding 266 vs Normal 16. Korelasi drift rho = 0,04 menghancurkan jaminan dari 95% ke 79,2%. Pembahasan lanjutan tentang hukum bilangan besar dan teorema limit pusat menanti pembaca di Buku 18. Latihan penutup: cek konsistensi E[E^2] = 4,0 mg^2 terhadap MAD^2 = 2,25 mg^2 (hasil: 4,0 ≥ 2,25, lolos!).</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 17 sebagai pembuka kokoh bagi Rumpun 04.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi mulus ke Buku 18 (Hukum Bilangan Besar dan Teorema Batas).</p>
  <h4>Kesalahan umum</h4><p>Lupa melakukan audit akhir konsistensi antara momen (MAD vs SD) dan asumsi kebebasan antar pengukuran.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>[S1] Ross, S. M. (2020). <em>A First Course in Probability</em> (10th ed., Global Edition). Pearson Education Limited. Chapter 8 (Sec. 8.2, 8.5). ISBN 978-1-292-26920-7; eBook ISBN 978-1-292-26923-8.</li>
  <li>[S2] Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman &amp; Hall/CRC. Chapter 10 (Sec. 10.1). ISBN 978-1-138-36991-7.</li>
  <li>[S3] Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific. Chapter 5 (Sec. 5.1). ISBN 978-1-886529-23-6.</li>
  <li>[S4] Grimmett, G. R., &amp; Stirzaker, D. R. (2020). <em>Probability and Random Processes</em> (4th ed.). Oxford University Press. Chapter 7 (Sec. 7.3). ISBN 978-0-19-884759-5 (pbk); 978-0-19-884760-1 (hbk).</li>
  <li>[S5] Casella, G., &amp; Berger, R. L. (2002). <em>Statistical Inference</em> (2nd ed.). Duxbury. Chapter 2 (Sec. 2.3), Chapter 5 (Sec. 5.3, 5.5). ISBN 0-534-24312-6.</li>
</ol>
