<h1>Bunga Majemuk dan Konversi Tingkat Bunga</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> bunga majemuk - rumus dasar, manipulasi, dan konversi antara tingkat nominal, efektif, serta konversibel m-kali per tahun; bunga sederhana dan diskonto tunggal rinci menjadi milik Buku 02, tingkat diskon majemuk serta daya bunga variabel (force of interest) menjadi milik Buku 04, inflasi serta suku bunga real menjadi milik Buku 05, anuitas beserta turunan deret geometri finansialnya menjadi milik Buku 06-08, konvergensi deret dan bukti limit formal menjadi milik cabang Calculus Buku 29-31.</p>

<details>
<summary><h2>Bab 1: Gagasan bunga majemuk dan reinvestasi bunga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan mekanisme dasar bunga majemuk sebagai pertumbuhan eksponensial akibat reinvestasi bunga pada akhir setiap periode. Perbandingan konseptual terhadap akumulasi linier diberikan sebagai konteks prasyarat tanpa mengulang hitungan bunga sederhana rinci Buku 02.</p>
  <details>
  <summary><h3>A. Mekanisme bunga majemuk dan efek bunga berbunga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana bunga yang diperoleh pada satu periode ditambahkan ke pokok untuk menghasilkan bunga pada periode berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pokok awal, bunga periode berjalan, dan saldo terakumulasi dalam skema bunga majemuk, serta menjelaskan mengapa pertumbuhan bersifat multiplikatif.</p>
  <h4>Poin bahasan</h4><p>Konsep kapitalisasi bunga pada akhir periode; evolusi saldo A(0), A(1), A(2), ..., A(n); perbedaan struktur bunga tunggal vs reinvestasi otomatis; pengaruh reinvestasi terhadap total imbal hasil jangka menengah dan panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>A(t): fungsi jumlah (amount function) pada waktu t; K = A(0): pokok awal; i: tingkat bunga efektif per periode; I_t = A(t) - A(t-1): bunga pada periode ke-t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung secara rekursif: A(t) = A(t-1)·(1 + i) untuk t = 1, 2, ..., n, dengan bunga periode ke-t sebesar I_t = i·A(t-1). Rujukan: Broverman (2017) §1.1.2; Kellison (2009) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Modal Rp10.000.000 diinvestasikan pada i = 10% per tahun majemuk: A(1) = Rp11.000.000 (bunga Rp1.000.000), A(2) = Rp12.100.000 (bunga Rp1.100.000), A(3) = Rp13.310.000 (bunga Rp1.210.000). Komponen bunga atas bunga pada tahun ke-3 adalah Rp210.000. Latihan: susun tabel saldo dan bunga tahunan hingga t = 5 untuk K = Rp5.000.000 dan i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi diskrit t bulat positif; bunga sederhana rinci dan konvensi hari menjadi milik Buku 02.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengantar fungsi jumlah dari Buku 01 menuju penurunan rumus tertutup pada subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bunga setiap periode selalu dihitung dari pokok awal K sehingga menghasilkan kenaikan rupiah yang konstan.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi akumulasi eksponensial a(t) = (1 + i)^t untuk waktu bulat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk tertutup fungsi akumulasi bunga majemuk dari relasi rekursif melalui induksi matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menggunakan rumus a(t) = (1 + i)^t untuk t ∈ {0, 1, 2, ...} dan memverifikasi aksioma dasar fungsi akumulasi.</p>
  <h4>Poin bahasan</h4><p>Penurunan rekursif menjadi bentuk pangkat; bukti induksi sederhana; pemeriksaan tiga sifat fungsi akumulasi (a(0) = 1, monoton naik untuk i &gt; 0, kontinu kanan); interpretasi faktor (1 + i)^t.</p>
  <h4>Definisi &amp; notasi</h4><p>a(t) = A(t)/A(0) = (1 + i)^t untuk t ∈ ℤ_{\ge 0}; faktor akumulasi satu periode (1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tetapkan a(0) = 1; (2) Asumsikan a(k) = (1 + i)^k; (3) Hitung a(k+1) = a(k)(1 + i) = (1 + i)^{k+1}; (4) Kalikan pokok K dengan a(n) untuk memperoleh A(n) = K(1 + i)^n. Rujukan: Kellison (2009) §1.5; Vaaler &amp; Daniel (2009) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk K = Rp25.000.000, i = 6% per tahun, n = 4 tahun: a(4) = (1,06)^4 = 1,262477, sehingga A(4) = Rp31.561.924. Jika dihitung rekursif empat kali hasilnya identik. Latihan: buktikan a(m + n) = a(m)·a(n) untuk m, n ∈ ℤ_{\ge 0} dan hitung a(7) pada i = 5%.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian pada subbab ini terbatas pada t bilangan bulat nonnegatif; perluasan ke t pecahan dibahas di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi seluruh rumus nilai akhir dan nilai sekarang di Buku 03 serta konversi tingkat di Bab 4-7.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan tingkat bunga dengan waktu menjadi 1 + n·i alih-alih memangkatkan (1 + i)^n.</p>
  </details>
  <details>
  <summary><h3>C. Sifat memori-hilang (konsistensi antarinterval) bunga majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa akumulasi bunga majemuk tidak bergantung pada kapan rekening dihitung ulang atau dipindahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan dan menerapkan sifat a(s + t) = a(s)·a(t) untuk menilai implikasi reinvestasi berulang.</p>
  <h4>Poin bahasan</h4><p>Definisi sifat multiplikatif (semigrup) pada bunga majemuk; perbandingan terhadap ketiadaan sifat ini pada bunga sederhana; konsekuensi penarikan dan penyetoran ulang langsung pada tingkat bunga yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>a(t_1, t_2) = a(t_2)/a(t_1) = (1 + i)^{t_2 - t_1}; i_n = [a(n) - a(n-1)]/a(n-1) = i (konstan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi konsistensi, bandingkan hasil menahan dana 0→(s+t) dengan menahan 0→s lalu menginvestasikan ulang seluruh saldo s→(s+t): K(1+i)^s(1+i)^t = K(1+i)^{s+t}. Rujukan: Broverman (2017) §1.1.4; Vaaler &amp; Daniel (2009) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana Rp10.000.000 disimpan 6 tahun pada i = 8%: langsung 6 tahun menghasilkan Rp10.000.000 × 1,08^6 = Rp15.868.743. Jika dicairkan di akhir tahun ke-2 (Rp11.664.000) lalu disimpan 4 tahun lagi pada 8%, hasilnya Rp11.664.000 × 1,08^4 = Rp15.868.743. Latihan: tunjukkan bahwa pada bunga sederhana 8%, pencairan di tahun ke-2 justru menaikkan saldo akhir tahun ke-6 dari Rp14.800.000 menjadi Rp15.312.000.</p>
  <h4>Batas Cakupan</h4><p>Asumsi krusial: tingkat bunga i tetap konstan dan tidak ada biaya transaksi atau pajak saat reinvestasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual persamaan nilai (Bab 10) karena tanggal fokus dapat dipilih bebas pada bunga majemuk.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa menginvestasikan ulang dana tiap tahun selalu memberi hasil lebih besar bahkan pada bunga majemuk tanpa biaya.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kurva akumulasi majemuk dan sederhana pada t &lt; 1, t = 1, dan t &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis titik potong kedua fungsi akumulasi pada t = 0 dan t = 1 serta besarnya selisih pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan secara analitis dan numerik interval waktu di mana bunga sederhana melampaui bunga majemuk dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Persamaan (1 + i)^t vs 1 + it; analisis ketaksamaan Bernoulli dan kekonveksan fungsi eksponensial; titik potong di t = 0 dan t = 1; selisih absolut dan relatif untuk horizon 0 &lt; t &lt; 1 serta t &gt; 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ(t) = (1 + i)^t - (1 + it); f''(t) = (1 + i)^t [ln(1 + i)]^2 &gt; 0 (fungsi cembung tegas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Evaluasi Δ(0) = 0 dan Δ(1) = 0; (2) Karena f(t) = (1+i)^t cembung tegas dan g(t) = 1+it linear, maka Δ(t) &lt; 0 untuk 0 &lt; t &lt; 1 dan Δ(t) &gt; 0 untuk t &gt; 1; (3) Hitung Δ(t) secara numerik untuk t uji. Rujukan: Broverman (2017) §1.1.4; Kellison (2009) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 12% per tahun: di t = 0,5, bunga sederhana memberi 1 + 0,06 = 1,060000 sedangkan majemuk memberi 1,12^{0,5} = 1,058301 (sederhana lebih tinggi 0,001699). Di t = 5, majemuk memberi 1,12^5 = 1,762342 vs sederhana 1,600000 (majemuk lebih tinggi 0,162342). Latihan: hitung selisih Δ(0,25) dan Δ(10) untuk i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya membandingkan pada tingkat bunga numerik i yang sama; konvensi bunga sederhana hari-nyata tetap milik Buku 02.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 2 mengenai konvensi teoretis vs praktis untuk periode pecahan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bunga majemuk selalu lebih besar dari bunga sederhana untuk semua nilai t &gt; 0, termasuk t &lt; 1.</p>
  </details>
  <details>
  <summary><h3>E. Tingkat bunga efektif periode ke-n dan verifikasi kekonstanan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan definisi umum tingkat bunga efektif i_n dengan fungsi akumulasi bunga majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung i_n dari data deret saldo A(t) dan menguji apakah suatu rekening mengikuti hukum bunga majemuk.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio i_n = [A(n) - A(n-1)]/A(n-1); uji kekonstanan rasio antarperiode; perbandingan i_n pada bunga sederhana (menurun sebagai i/[1 + (n-1)i]) vs majemuk (konstan = i).</p>
  <h4>Definisi &amp; notasi</h4><p>i_n = I_n / A(n-1) = [a(n) - a(n-1)] / a(n-1); untuk majemuk i_n = [(1+i)^n - (1+i)^{n-1}]/(1+i)^{n-1} = i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan saldo A(0), A(1), ..., A(n), hitung i_k = A(k)/A(k-1) - 1 untuk setiap k = 1, ..., n. Jika seluruh i_k identik (dalam batas pembulatan), pertumbuhan bersifat majemuk konstan. Rujukan: Kellison (2009) §1.3 &amp; §1.5; Vaaler &amp; Daniel (2009) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Saldo berturut-turut: Rp20.000.000, Rp21.400.000, Rp22.898.000, Rp24.500.860. Rasio periode 1 = 21,4/20 - 1 = 7%; periode 2 = 22,898/21,4 - 1 = 7%; periode 3 = 24,50086/22,898 - 1 = 7%. Kesimpulan: bunga majemuk 7%. Latihan: uji apakah deret 100, 110, 120, 130 mengikuti bunga majemuk atau sederhana.</p>
  <h4>Batas Cakupan</h4><p>Jika tingkat bunga berubah antarperiode (majemuk variabel), pembahasan pindah ke Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan definisi formal tingkat bunga efektif i yang dipakai pada konversi nominal-efektif di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung i_n dengan membagi bunga I_n terhadap pokok awal A(0) alih-alih saldo awal periode A(n-1).</p>
  </details>
  <details>
  <summary><h3>F. Visualisasi pertumbuhan linier vs eksponensial dan sensitivitas terhadap i</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan kurva pertumbuhan majemuk dan perbedaan kemiringan akibat variasi tingkat bunga i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan menginterpretasikan rasio pertumbuhan jangka panjang untuk variasi tingkat bunga kecil sekalipun.</p>
  <h4>Poin bahasan</h4><p>Membaca skala linier dan skala semilogaritmik (ln A(t) = ln K + t ln(1+i)); sensitivitas nilai akhir terhadap perubahan +1% pada i; konsep efek jangka panjang dalam perencanaan dana.</p>
  <h4>Definisi &amp; notasi</h4><p>ln A(t) = ln K + t·ln(1 + i); rasio sensitivitas A(t; i+Δi)/A(t; i) = [(1 + i + Δi)/(1 + i)]^t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung A(t) untuk minimal dua tingkat bunga berbeda pada t = 5, 10, 20, 30; (2) Ubah ke skala ln A(t) untuk memverifikasi kelinieran; (3) Hitung selisih persentase akibat perubahan Δi. Rujukan: Broverman (2017) §1.1.2; Vaaler &amp; Daniel (2009) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk K = Rp10.000.000 selama t = 30 tahun: pada i = 6%, A(30) = Rp57.434.912; pada i = 7%, A(30) = Rp76.122.550 (naik 32,54% hanya dari selisih 1 poin persentase per tahun). Pada skala ln, kemiringan berubah dari 0,058269 ke 0,067659. Latihan: bandingkan A(20) untuk i = 5% dan i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Inflasi dan daya beli riil tidak diperhitungkan di sini; materi tersebut menjadi milik Buku 05.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri fondasi konseptual Bab 1 sebelum masuk ke perluasan domain waktu pecahan di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memperkirakan dampak tambahan 1% selama 30 tahun hanya sekitar 30% padahal majemuk memberi [(1,07/1,06)^{30} - 1] = 32,54% atau lebih besar lagi pada i awal rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perluasan ke periode pecahan dan konvensi waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas fungsi akumulasi bunga majemuk dari bilangan bulat n ke bilangan real positif t = n + f (0 &lt; f &lt; 1), lalu membandingkan metode eksak (teoretis) terhadap pendekatan praktis.</p>
  <details>
  <summary><h3>A. Definisi bunga majemuk eksak (metode teoretis) untuk t pecahan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perluasan alamiah a(t) = (1 + i)^t ke seluruh t ≥ 0 termasuk pecahan tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor akumulasi dan nilai akhir menggunakan pangkat pecahan eksak serta membuktikan konsistensinya.</p>
  <h4>Poin bahasan</h4><p>Perpanjangan kontinu dari domain bulat ke real positif; definisi eksponensial (1 + i)^t = exp(t ln(1 + i)); pemenuhan sifat a(s + t) = a(s)a(t) untuk semua s, t ≥ 0; aplikasi untuk bulan, triwulan, dan hari.</p>
  <h4>Definisi &amp; notasi</h4><p>a(n + f) = (1 + i)^{n + f} = (1 + i)^n · (1 + i)^f, dengan n ∈ ℤ_{\ge 0} dan 0 ≤ f &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis t = n + f (mis. 3 tahun 6 bulan = 3,5), lalu evaluasi A(t) = K·(1 + i)^{n + f} dengan menjaga minimal 6 desimal pada tahap antara sebelum membulatkan hasil rupiah akhir. Rujukan: Kellison (2009) §1.5 &amp; §2.3; Broverman (2017) §1.1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>K = Rp12.000.000, i = 8% efektif tahunan, t = 2,5 tahun: (1,08)^{2,5} = 1,212158, sehingga A(2,5) = Rp14.545.901. Bandingkan dengan hasil tahun ke-2 Rp13.996.800 dikali (1,08)^{0,5} = 1,03923048: identik Rp14.545.901. Latihan: hitung A(4,25) untuk K = Rp8.000.000 dan i = 10%.</p>
  <h4>Batas Cakupan</h4><p>Penurunan resmi daya bunga δ = ln(1 + i) dibahas lengkap di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk membandingkan metode praktis di Subbab 2B.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan faktor pangkat (1 + i)^t terlalu dini (mis. ke 2 desimal) sehingga menghasilkan galat ribuan hingga jutaan rupiah.</p>
  </details>
  <details>
  <summary><h3>B. Aturan praktis: majemuk pada tahun bulat dan bunga sederhana pada sisa pecahan</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan praktik perbankan dan kontrak komersial yang menerapkan bunga sederhana pada sisa periode f &lt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai akhir dengan metode praktis serta menjelaskan alasan operasional penggunaannya.</p>
  <h4>Poin bahasan</h4><p>Pemisahan t = n + f; akumulasi majemuk selama n tahun penuh lalu faktor linier (1 + f·i) pada f; konteks historis dan hukum kontrak yang mencampurkan majemuk-sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>A_{praktis}(n + f) = K·(1 + i)^n · (1 + f·i), dengan 0 &lt; f &lt; 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Pecah waktu menjadi bagian bulat n dan pecahan f; (2) Hitung saldo akhir tahun ke-n: B = K(1+i)^n; (3) Terapkan bunga sederhana sisa pecahan: A = B(1 + f·i). Rujukan: Kellison (2009) §1.5; Vaaler &amp; Daniel (2009) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggunakan data Subbab 2A (K = Rp12.000.000, i = 8%, t = 2,5): B = 12.000.000 × 1,08^2 = Rp13.996.800. Sisa 0,5 tahun dengan bunga sederhana: 13.996.800 × (1 + 0,5×0,08) = 13.996.800 × 1,04 = Rp14.556.672. Latihan: hitung metode praktis untuk t = 3,75 tahun, K = Rp15.000.000, i = 12%.</p>
  <h4>Batas Cakupan</h4><p>Rincian variasi penghitungan hari bunga sederhana (actual/365, 30/360) berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding langsung metode teoretis pada Subbab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus (1 + (n+f)i) untuk seluruh waktu n + f tanpa memajemukkan bagian bulat n.</p>
  </details>
  <details>
  <summary><h3>C. Analisis perbandingan metode teoretis vs praktis dan letak selisih maksimum</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa metode praktis selalu menghasilkan nilai lebih besar dari metode teoretis untuk 0 &lt; f &lt; 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar selisih relatif maupun nominal serta menentukan kapan selisih keduanya paling besar.</p>
  <h4>Poin bahasan</h4><p>Bukti ketaksamaan 1 + f·i &gt; (1 + i)^f untuk 0 &lt; f &lt; 1 dan i &gt; 0; sifat konveksitas; turunan pertama terhadap f untuk menemukan f* yang memaksimumkan selisih; dampak praktis terhadap nilai kontrak besar.</p>
  <h4>Definisi &amp; notasi</h4><p>g(f) = (1 + f·i) - (1 + i)^f; titik maksimum di f* = [ln(i/ln(1+i))]/ln(1+i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Faktor keluar K(1+i)^n; (2) Bandingkan (1 + f·i) dengan (1 + i)^f; (3) Untuk mencari puncak selisih, selesaikan g'(f) = i - (1+i)^f ln(1+i) = 0. Rujukan: Kellison (2009) §1.5; Broverman (2017) §1.1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 8%, selisih relatif (1+0,5·0,08) - 1,08^{0,5} = 1,04 - 1,03923048 = 0,00076952 (Rp10.771 lebih tinggi pada pokok Rp12.000.000 di t = 2,5). Nilai f* maksimum selisih terjadi sekitar f* ≈ 0,495 tahun. Latihan: hitung selisih nominal kedua metode pada pokok Rp1 miliar, i = 10%, t = 1,5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Analisis fokus pada nilai akhir (akumulasi); efek pada diskonto/nilai sekarang mengikuti arah kebalikan (praktis lebih kecil PV-nya).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya mencantumkan konvensi teoretis vs praktis secara eksplisit dalam soal dan kontrak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua metode memberikan angka sama persis atau menduga metode teoretis lebih besar pada 0 &lt; f &lt; 1.</p>
  </details>
  <details>
  <summary><h3>D. Konvensi hitung hari (day-count) pada bunga majemuk</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan fraksi tahun f berbasis kalender nyata untuk perhitungan bunga majemuk antar dua tanggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi tahun f dengan konvensi Actual/365, Actual/360, Actual/Actual, dan 30/360 pada rumus majemuk.</p>
  <h4>Poin bahasan</h4><p>Perhitungan jumlah hari di antara dua tanggal (tidak termasuk kedua ujung sekaligus); perbedaan tahun biasa 365 vs tahun kabisat 366; standar 30/360 untuk obligasi korporasi; dampak pemilihan pembagi terhadap hasil akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>f = d / D, di mana d = selisih hari, D ∈ {360, 365, 366, actual year length}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung d exact antar dua tanggal; (2) Tentukan D sesuai konvensi kontrak; (3) Substitusikan f = d/D ke A = K(1 + i)^f atau A = K(1 + i)^{n + f}. Rujukan: Broverman (2017) §1.1.2; Vaaler &amp; Daniel (2009) §1.14.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara 1 Maret 2025 dan 1 September 2025 terdapat d = 184 hari. Pada Actual/365, f = 184/365 = 0,504110; pada Actual/360, f = 184/360 = 0,511111; pada 30/360, f = 180/360 = 0,500000. Untuk K = Rp100.000.000 dan i = 6%, A_{Act/365} = Rp102.980.958 vs A_{30/360} = Rp102.956.301. Latihan: hitung nilai akhir 15 Januari 2024-15 Juli 2024 (tahun kabisat) dengan Actual/366.</p>
  <h4>Batas Cakupan</h4><p>Penerapan day-count khusus instrumen diskonto Treasury Bills berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Diperlukan saat mengevaluasi imbal hasil historis dan konversi efektif tahunan pada Bab 16-18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tanggal awal dan akhir keduanya inklusif sehingga kelebihan 1 hari (off-by-one error).</p>
  </details>
  <details>
  <summary><h3>E. Pembulatan operasional dan akurasi presisi floating-point</h3></summary>
  <p><strong>Catatan:</strong> Mengelola kesalahan pembulatan antara dan menjelaskan standar pelaporan nilai mata uang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan aturan penyimpanan minimal 6-8 angka bermakna pada tahap antara dan membandingkan selisih galat pembulatan.</p>
  <h4>Poin bahasan</h4><p>Pengaruh pembulatan faktor akumulasi pada nilai pokok besar; perbedaan pembulatan per periode vs pembulatan akhir; praktik audit kalkulator finansial dan spreadsheet.</p>
  <h4>Definisi &amp; notasi</h4><p>|E_{bulat}| ≈ K·|a_{bulat}(t) - a_{eksak}(t)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan nilai penuh di memori kalkulator atau sel spreadsheet selama semua operasi pangkat dan kali; bulatkan hanya angka rupiah/dolar akhir ke 0 atau 2 desimal sesuai kebijakan akuntansi. Rujukan: Kellison (2009) §2.2; Vaaler &amp; Daniel (2009) §0.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada K = Rp500.000.000, i = 7,5%, n = 10 tahun: faktor eksak (1,075)^{10} = 2,061031562... memberi Rp1.030.515.781. Jika dibulatkan ke 2 desimal (2,06), hasilnya Rp1.030.000.000 - selisih Rp515.781! Latihan: hitung galat absolut untuk K = Rp250.000.000, i = 5,25%, n = 12 jika faktor dibulatkan ke 3 desimal.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan bukan tentang arsitektur IEEE 754 komputer (milik cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan disiplin komputasi yang dipakai di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan tingkat bunga periodik (mis. i^{(12)}/12 = 7%/12 = 0,005833... menjadi 0,0058) sebelum memangkatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nilai sekarang dan nilai akhir pada bunga majemuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan operasi maju (akumulasi/compounding) dan operasi mundur (pendiskontoan/discounting) menggunakan faktor v = (1 + i)^{-1}, serta memvalidasi garis waktu.</p>
  <details>
  <summary><h3>A. Nilai akhir FV = PV(1 + i)^n dan interpretasi garis waktu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan nilai masa depan arus kas tunggal dengan pemetaan posisi waktu yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan arus kas tunggal pada garis waktu dan menghitung nilai akhirnya untuk berbagai n dan i.</p>
  <h4>Poin bahasan</h4><p>Konvensi t = 0 sebagai masa kini dan t = n sebagai masa depan; pembacaan parameter FV, PV, i, n; kesetaraan antara maju n periode penuh dan langkah berurutan; penggunaan diagram garis waktu.</p>
  <h4>Definisi &amp; notasi</h4><p>FV = PV·(1 + i)^n; PV: present value; FV: future value.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Gambar garis waktu 0 sampai n; (2) Letakkan PV di t = 0; (3) Pastikan satuan waktu n selaras dengan periode i; (4) Hitung FV = PV(1 + i)^n. Rujukan: Kellison (2009) §1.5; Broverman (2017) §1.1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabungan PV = Rp40.000.000 dengan i = 5% per tahun selama 8 tahun menghasilkan FV = 40.000.000 × (1,05)^8 = Rp59.098.218. Jika i dikutip 0,5% per bulan selama 8 tahun, gunakan n = 96 bulan: FV = 40.000.000 × (1,005)^{96} = Rp64.565.708. Latihan: hitung FV dari Rp18.000.000 pada 1,5% per triwulan selama 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup serangkaian setoran periodik (anuitas), yang merupakan cakupan Buku 06-08.</p>
  <h4>Keterkaitan</h4><p>Pasangan simetris bagi perhitungan nilai sekarang pada Subbab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan waktu, misalnya i per bulan dengan n dalam tahun.</p>
  </details>
  <details>
  <summary><h3>B. Faktor diskonto v = (1 + i)^{-1} dan nilai sekarang PV = FV·v^n</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan notasi standar aktuaria v dan menafsirkan makna ekonomi nilai sekarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai sekarang arus kas masa depan menggunakan v^n serta membuktikan sifat balikan FV ↔ PV.</p>
  <h4>Poin bahasan</h4><p>Definisi v = 1/(1 + i); identitas v·(1 + i) = 1; sifat 0 &lt; v &lt; 1 untuk i &gt; 0; makna PV sebagai jumlah yang harus disetorkan hari ini agar tumbuh menjadi FV di t = n.</p>
  <h4>Definisi &amp; notasi</h4><p>v = (1 + i)^{-1}; PV = FV·v^n = FV/(1 + i)^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tentukan nilai jatuh tempo FV di t = n; (2) Hitung faktor diskonto v = (1+i)^{-1}; (3) Kalikan FV dengan v^n untuk menarik dana mundur n periode ke t = 0. Rujukan: Kellison (2009) §1.6; Vaaler &amp; Daniel (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai FV = Rp100.000.000 dalam 5 tahun pada i = 7% per tahun: v = 1/1,07 = 0,934579; v^5 = 0,712986; PV = Rp71.298.618. Verifikasi: 71.298.618 × 1,07^5 = Rp100.000.000. Latihan: hitung dana hari ini untuk target Rp75.000.000 dalam 10 tahun pada i = 6,5%.</p>
  <h4>Batas Cakupan</h4><p>Konsep tingkat diskonto majemuk d = 1 - v dan diskonto bank d = Sdt dibahas lengkap di Buku 04 dan Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemindahan arus kas mundur pada persamaan nilai (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengurangi FV dengan n·i·FV (diskonto linear/bunga sederhana) saat kontrak menetapkan bunga majemuk.</p>
  </details>
  <details>
  <summary><h3>C. Pergeseran arus kas ke tanggal sembarang (maju dan mundur)</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi rumus akumulasi dan diskonto untuk memindahkan uang dari waktu s ke waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memindahkan arus kas tunggal dari tanggal s ke tanggal t baik saat t &gt; s (akumulasi) maupun t &lt; s (diskonto).</p>
  <h4>Poin bahasan</h4><p>Penyatuan FV dan PV dalam satu rumus pangkat bertanda; hubungan (1 + i)^{t-s} = v^{s-t}; sifat transitivitas pergeseran s → u → t.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai di t dari arus kas C di s = C·(1 + i)^{t - s}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika t lebih besar dari s, kalikan C dengan (1 + i)^{t-s}. Jika t lebih kecil dari s, kalikan C dengan v^{s-t} = (1 + i)^{t-s}. Jika t = s, pengalinya 1. Rujukan: Vaaler &amp; Daniel (2009) §1.7; Broverman (2017) §1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kewajiban Rp50.000.000 jatuh tempo di t = 6 pada i = 8% per tahun. Nilainya di t = 2 adalah 50.000.000 × (1,08)^{2-6} = 50.000.000 × v^4 = Rp36.751.493. Nilainya di t = 9 adalah 50.000.000 × (1,08)^{9-6} = 50.000.000 × 1,08^3 = Rp62.985.600. Latihan: geser arus kas Rp20.000.000 dari t = 4 ke t = 1 dan t = 7 pada i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila i konstan di seluruh rentang waktu antara s dan t.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menyusun persamaan nilai multi-arus kas di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada eksponen (menggunakan t - s positif padahal menarik uang mundur ke masa lalu).</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas PV dan FV terhadap perubahan tingkat bunga i dan waktu n</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana durasi panjang memperbesar kepekaan nilai sekarang dan nilai akhir terhadap perubahan i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan persentase PV dan FV akibat kenaikan/penurunan tingkat bunga Δi.</p>
  <h4>Poin bahasan</h4><p>Hubungan invers PV dengan i; bentuk kurva cembung PV(i); interpretasi elastisitas sederhana terhadap i; dampak perpanjangan n pada risiko perubahan tingkat bunga.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔPV/PV = [(1 + i)/(1 + i + Δi)]^n - 1; ΔFV/FV = [(1 + i + Δi)/(1 + i)]^n - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi PV (atau FV) pada tingkat dasar i dan tingkat tergeser i ± Δi, lalu hitung selisih relatifnya dalam persen. Rujukan: Broverman (2017) §1.2; Kellison (2009) §1.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk arus kas Rp100.000.000 pada t = 10 tahun: di i = 6%, PV = Rp55.839.478; di i = 7%, PV = Rp50.834.929. Kenaikan i sebesar 1% menurunkan PV sebesar Rp5.004.549 (-8,96%). Untuk t = 2 tahun, penurunan hanya -1,86%. Latihan: hitung perubahan persentase PV untuk Rp50.000.000 pada t = 20 tahun jika i naik dari 5% ke 6%.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran durasi dan konveksitas formal untuk obligasi menjadi milik Buku 16-18 (cabang Matematika Keuangan).</p>
  <h4>Keterkaitan</h4><p>Menjadi konteks intuitif sebelum pembahasan persamaan tak diketahui i di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan i sebesar +1% dan -1% menghasilkan perubahan rupiah PV yang simetris persis.</p>
  </details>
  <details>
  <summary><h3>E. Validasi kalkulasi dengan kalkulator finansial dan spreadsheet (PV, FV)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan formula analitis dengan konvensi tanda arus kas pada perangkat hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan variabel (N, I/Y, PV, PMT, FV) di kalkulator finansial maupun Excel/Sheets dengan benar.</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda keluar (-) dan masuk (+) arus kas; parameter PMT = 0 untuk arus kas tunggal; perbedaan input I/Y dalam persen (kalkulator) vs desimal (spreadsheet).</p>
  <h4>Definisi &amp; notasi</h4><p>Excel/Sheets: =FV(rate, nper, 0, -pv) dan =PV(rate, nper, 0, -fv).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tetapkan arus kas keluar bertanda negatif; (2) Setel PMT = 0; (3) Pastikan rate dan nper memakai basis periode identik; (4) Verifikasi hasil dengan rumus pangkat manual. Rujukan: Vaaler &amp; Daniel (2009) §0.3; Broverman (2017) Preface.</p>
  <h4>Contoh &amp; latihan</h4><p>Input FV = 100.000.000, N = 5, I/Y = 7, PMT = 0 menghasilkan PV = -71.298.617,97 (tanda minus menandakan setoran awal keluar). Pada spreadsheet: =PV(0.07, 5, 0, -100000000) menghasilkan 71.298.617,97. Latihan: tuliskan rumus spreadsheet untuk menghitung FV dari setoran Rp15.000.000 pada 0,6% per bulan selama 4 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman skrip atau macro otomatis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan kesiapan komputasi sebelum memasuki tema inti konversi tingkat bunga di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan PV dan FV keduanya positif pada kalkulator finansial sehingga menghasilkan pesan Error 5.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Tingkat bunga nominal dan konversibel m-kali per tahun</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan notasi resmi i^{(m)}, perbedaan antara tingkat yang dikutip (nominal) dan tingkat periodik i^{(m)}/m, serta alasan mengapa bunga majemuk lebih sering menghasilkan nilai akhir lebih tinggi.</p>
  <details>
  <summary><h3>A. Definisi dan notasi tingkat nominal i^{(m)} serta tingkat periodik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara tegas tingkat bunga nominal tahunan yang dikutip dari tingkat bunga yang benar-benar dibebankan per subperiode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi kutipan i^{(m)} menjadi tingkat bunga per subperiode j = i^{(m)}/m dan mengidentifikasi frekuensi m.</p>
  <h4>Poin bahasan</h4><p>Makna 'konversibel m-kali per tahun' (compounded m-thly); daftar nilai standar m (tahunan = 1, semesteran = 2, triwulanan = 4, bulanan = 12, mingguan = 52, harian = 365); terminologi APR vs tingkat periodik.</p>
  <h4>Definisi &amp; notasi</h4><p>i^{(m)}: tingkat nominal tahunan konversibel m-kali per tahun; j = i^{(m)} / m: tingkat bunga efektif per 1/m tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Baca frekuensi pemajemukan dari kalimat kontrak untuk menetapkan m; (2) Bagi tingkat nominal dengan m untuk memperoleh j; (3) Hitung jumlah total subperiode N = m·t. Rujukan: Kellison (2009) §1.8; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Kutipan '12% konversibel bulanan' berarti i^{(12)} = 0,12, sehingga tingkat efektif bulanan adalah j = 0,12/12 = 0,01 (1% per bulan). Kutipan '8% konversibel triwulanan' berarti i^{(4)} = 0,08, sehingga j = 0,02 (2% per triwulan). Latihan: tentukan m, j, dan N untuk 9% konversibel mingguan selama 3 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tingkat diskonto nominal d^{(m)} bukan fokus bab ini dan menjadi milik Buku 04.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak untuk memahami rumus akumulasi i^{(m)} di Subbab 4B dan kesetaraan efektif di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kutipan '12% konversibel bulanan' berarti bunga setahun penuh benar-benar 12% (padahal 12,6825%).</p>
  </details>
  <details>
  <summary><h3>B. Rumus akumulasi dan nilai sekarang dengan i^{(m)}</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tingkat periodik i^{(m)}/m selama m·t subperiode untuk menghitung FV dan PV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FV dan PV secara tepat untuk periode t bulat maupun pecahan dengan pemajemukan m-kali setahun.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari bunga majemuk dasar dengan mengganti i → i^{(m)}/m dan n → m·t; interpretasi faktor (1 + i^{(m)}/m)^{mt}; penanganan kasus di mana m·t tidak bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>FV = PV·(1 + i^{(m)}/m)^{m·t}; PV = FV·(1 + i^{(m)}/m)^{-m·t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tetapkan m dan t dalam tahun; (2) Hitung N = m·t dan j = i^{(m)}/m; (3) Evaluasi (1 + j)^N untuk akumulasi atau (1 + j)^{-N} untuk diskonto. Rujukan: Broverman (2017) §1.3; Kellison (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>K = Rp20.000.000 pada i^{(4)} = 8% selama t = 5 tahun: m = 4, j = 0,02, N = 20. FV = 20.000.000 × (1,02)^{20} = Rp29.718.948. Bandingkan dengan i = 8% efektif tahunan: 20.000.000 × (1,08)^5 = Rp29.386.562 (selisih Rp332.386 lebih tinggi). Latihan: hitung PV dari Rp50.000.000 yang jatuh tempo 4 tahun lagi pada i^{(12)} = 9%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arus kas periodik berulang (anuitas dengan frekuensi berbeda).</p>
  <h4>Keterkaitan</h4><p>Dasar bagi perbandingan nilai efektif di Subbab 4C-4F.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan eksponen t tahun langsung tanpa dikalikan m, sehingga hanya memajemukkan sebagian kecil periode.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan antara tingkat nominal i^{(m)} dan tingkat efektif tahunan i</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kesetaraan satu tahun untuk membuktikan hubungan resmi antara i^{(m)} dan i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah i^{(m)} ke i dan sebaliknya i ke i^{(m)} secara langsung dari prinsip kesetaraan nilai satu tahun.</p>
  <h4>Poin bahasan</h4><p>Definisi kesetaraan dua tingkat bunga (menghasilkan saldo sama setelah 1 tahun); penurunan rumus i = (1 + i^{(m)}/m)^m - 1; penurunan rumus balikan i^{(m)} = m[(1 + i)^{1/m} - 1].</p>
  <h4>Definisi &amp; notasi</h4><p>1 + i = (1 + i^{(m)}/m)^m; i = (1 + i^{(m)}/m)^m - 1; i^{(m)} = m[(1 + i)^{1/m} - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah i^{(m)} → i: hitung (1 + i^{(m)}/m)^m lalu kurangi 1. Langkah i → i^{(m)}: ambil akar ke-m dari (1 + i), kurangi 1, lalu kalikan m. Rujukan: Kellison (2009) §1.8; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika i^{(12)} = 12%, maka i = (1 + 0,12/12)^{12} - 1 = (1,01)^{12} - 1 = 0,126825 (12,6825%). Sebaliknya, jika diinginkan i = 10% efektif tahunan, maka i^{(4)} = 4[(1,10)^{1/4} - 1] = 4(0,02411369) = 0,096455 (9,6455%). Latihan: konversikan i^{(2)} = 7,5% ke i, dan i = 8% ke i^{(12)}.</p>
  <h4>Batas Cakupan</h4><p>Formula rinci konversi antar dua frekuensi nominal berbeda i^{(m)} ↔ i^{(p)} dibahas mendalam di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kutipan nominal pasar ke standar pembanding tahunan efektif (APY/EAR).</p>
  <h4>Kesalahan umum</h4><p>Menganggap i = i^{(m)}/m atau membagi (1 + i) dengan m alih-alih menarik akar ke-m.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kenaikan frekuensi pemajemukan m terhadap nilai akhir</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat monoton naik fungsi f(m) = (1 + r/m)^m untuk nominal r tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel dan menjelaskan mengapa semakin sering bunga dimajemukkan, semakin tinggi tingkat efektif tahunan dengan laju kenaikan yang melambat.</p>
  <h4>Poin bahasan</h4><p>Perbandingan m = 1, 2, 4, 12, 52, 365 pada r tetap; bukti ketidaksamaan bahwa kenaikan dari tahunan ke semesteran lebih besar daripada dari bulanan ke harian; fenomena konvergensi menuju e^r.</p>
  <h4>Definisi &amp; notasi</h4><p>i(m) = (1 + r/m)^m - 1; i(1) &lt; i(2) &lt; i(4) &lt; i(12) &lt; i(52) &lt; i(365) &lt; e^r - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan satu angka nominal r, lalu evaluasi (1 + r/m)^m - 1 untuk m yang meningkat; amati selisih antarbaris yang semakin mengecil. Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 12%: m=1 → 12,0000%; m=2 → 12,3600%; m=4 → 12,5509%; m=12 → 12,6825%; m=52 → 12,7341%; m=365 → 12,7475%; batas kontinu e^{0,12}-1 → 12,7497%. Lonjakan 1→2 sebesar +0,3600%, sedangkan 12→365 hanya +0,0650%. Latihan: buat tabel serupa untuk r = 8%.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan batas limit lim_{m→∞} (1 + r/m)^m = e^r secara formal menjadi milik cabang Calculus dan Buku 04.</p>
  <h4>Keterkaitan</h4><p>Mengantarkan pembaca pada pemahaman intuitif batas atas pemajemukan kontinu di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menduga menaikkan frekuensi pemajemukan dari bulanan ke harian akan membuat bunga efektif melonjak drastis tanpa batas.</p>
  </details>
  <details>
  <summary><h3>E. Urutan besar i^{(m)} untuk tingkat efektif tahunan i yang tetap</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan arah berlawanan ketika yang dijaga konstan adalah imbal hasil efektif tahunan i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan dan memverifikasi bahwa i = i^{(1)} &gt; i^{(2)} &gt; i^{(4)} &gt; i^{(12)} &gt; ... &gt; δ ketika seluruhnya ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Alasan ekonomi: bila bunga dibayarkan lebih awal dan sering, laju nominal tahunan yang dibutuhkan untuk menghasilkan akhir tahun yang sama lebih kecil; tabel numerik ekuivalensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i &gt; 0 tetap: i^{(1)} &gt; i^{(2)} &gt; i^{(4)} &gt; i^{(12)} &gt; i^{(365)} &gt; ln(1 + i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu nilai efektif i, hitung i^{(m)} = m[(1 + i)^{1/m} - 1] untuk berbagai m, dan bandingkan urutan nilainya terhadap ln(1 + i). Rujukan: Kellison (2009) §1.8 &amp; §1.9; Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk i = 10% efektif tahunan: i^{(1)} = 10,0000%, i^{(2)} = 9,7618%, i^{(4)} = 9,6455%, i^{(12)} = 9,5690%, i^{(365)} = 9,5323%, batas ln(1,10) = 9,5310%. Latihan: urutkan dan hitung i^{(1)}, i^{(2)}, i^{(4)}, i^{(12)} yang setara dengan i = 6% efektif tahunan.</p>
  <h4>Batas Cakupan</h4><p>Rantai ketaksamaan penuh yang menyertakan tingkat diskonto d^{(m)} dibahas di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi cek kewajaran (sanity check) cepat saat melakukan konversi tingkat di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Terbalik menyusun urutan sehingga menulis i^{(12)} &gt; i^{(4)} &gt; i untuk tingkat yang ekuivalen.</p>
  </details>
  <details>
  <summary><h3>F. Contoh praktis pembacaan kutipan produk bank, kartu kredit, dan obligasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan notasi i^{(m)} pada dokumen keuangan riil seperti APR kartu kredit, deposito, dan obligasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan kutipan suku bunga produk ritel dan institusi menjadi i^{(m)} dan nilai efektif tahunan i.</p>
  <h4>Poin bahasan</h4><p>Deposito berjangka (umumnya i^{(12)} atau harian), kartu kredit (APR bulanan/harian), obligasi kupon semesteran (bond equivalent yield, i^{(2)}), dan transparansi APY/EAR.</p>
  <h4>Definisi &amp; notasi</h4><p>EAR = APY = (1 + APR/m)^m - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi periode tagihan/kapitalisasi bunga dalam brosur produk untuk menetapkan m, lalu hitung EAR = (1 + APR/m)^m - 1 agar perbandingan antarproduk adil. Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §1.16.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu kredit mengutip APR 24% dengan pemajemukan bulanan (i^{(12)} = 24%). Bunga per bulan 2%, tetapi biaya efektif tahunan EAR = (1,02)^{12} - 1 = 26,8242%. Obligasi mengutip yield 7% konversibel semesteran (i^{(2)} = 7%), menghasilkan EAR = (1,035)^2 - 1 = 7,1225%. Latihan: hitung EAR dari pinjaman KPR dengan bunga nominal 10,8% bulanan.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup biaya admin, provisi, atau denda keterlambatan (bukan bagian dari definisi murni i^{(m)}).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebagai jembatan ke teknik konversi silang i^{(m)} ↔ i^{(p)} di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung APR bulanan 11,8% dengan bunga efektif tahunan 12,0% tanpa menyamakan basis waktunya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Konversi tingkat bunga nominal dan efektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun prosedur umum konversi dua arah antara sembarang dua tingkat bunga efektif maupun nominal dengan frekuensi berbeda (m ↔ p) menggunakan prinsip kesetaraan nilai.</p>
  <details>
  <summary><h3>A. Prinsip kesetaraan dua tingkat bunga pada horizon satu tahun</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat matematis agar dua skema bunga dikatakan ekuivalen tanpa terikat besar pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis persamaan kesetaraan dasar dan membuktikan bahwa ekuivalensi bersifat refleksif, simetris, dan transitif.</p>
  <h4>Poin bahasan</h4><p>Definisi kesetaraan a_1(1) = a_2(1) untuk bunga majemuk konstan; independensi terhadap pokok K; pembuktian jika sama di t = 1 maka sama di seluruh t &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>(1 + i_A) = (1 + i_B) ⇔ (1 + i^{(m)}/m)^m = (1 + i^{(p)}/p)^p.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan faktor akumulasi 1 tahun masing-masing skema, samakan keduanya, lalu selesaikan untuk parameter yang dicari. Rujukan: Kellison (2009) §1.8; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Skema A menawarkan 6% per semester dan Skema B menawarkan i^{(12)}. Kesetaraan 1 tahun: (1 + 0,06)^2 = (1 + i^{(12)}/12)^{12}. Akar pangkat 12 kedua ruas memberi 1 + i^{(12)}/12 = 1,06^{1/6} = 1,009759, sehingga i^{(12)} = 11,7105%. Latihan: cari i^{(4)} yang ekuivalen dengan 1% per bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila salah satu skema mengikuti bunga sederhana (karena kesetaraan bergantung pada pilihan t).</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan induk bagi seluruh subbab konversi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi kesetaraan hanya untuk satu subperiode pendek alih-alih menyamakan jangka waktu yang sama (mis. 1 tahun penuh).</p>
  </details>
  <details>
  <summary><h3>B. Konversi langsung tingkat nominal ke nominal berbeda (i^{(m)} ↔ i^{(p)})</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan mempraktikkan rumus satu langkah dari frekuensi m ke frekuensi p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi langsung i^{(m)} ke i^{(p)} tanpa kehilangan presisi akibat pembulatan tengah.</p>
  <h4>Poin bahasan</h4><p>Penurunan bentuk tertutup i^{(p)} = p[(1 + i^{(m)}/m)^{m/p} - 1]; penanganan kasus rasio m/p bulat (mis. 12/4 = 3) dan tak bulat (mis. 365/12); pencegahan galat pembulatan.</p>
  <h4>Definisi &amp; notasi</h4><p>i^{(p)} = p · [(1 + i^{(m)}/m)^{m/p} - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung rasio eksponen m/p; (2) Hitung basis 1 + i^{(m)}/m; (3) Pangkatkan basis dengan m/p, kurangi 1, lalu kalikan p. Rujukan: Broverman (2017) §1.3; Kellison (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Ubah i^{(4)} = 10% menjadi i^{(12)}: m/p = 4/12 = 1/3; basis = 1,025; (1,025)^{1/3} = 1,00826484; i^{(12)} = 12 × 0,00826484 = 9,9178%. Cek balik: (1 + 0,099178/12)^{12} = 1,103813 = (1,025)^4. Latihan: ubah i^{(12)} = 9% ke i^{(2)} dan i^{(365)}.</p>
  <h4>Batas Cakupan</h4><p>Konversi yang melibatkan tingkat diskonto d^{(m)} berada di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Digunakan luas pada Bab 6 (perbandingan penawaran) dan Bab 14 (penyelarasan tingkat untuk arus kas campuran).</p>
  <h4>Kesalahan umum</h4><p>Membulatkan tingkat periodik hasil akar sebelum dikalikan p sehingga membuat hasil cek balik meleset.</p>
  </details>
  <details>
  <summary><h3>C. Konversi antara tingkat efektif subperiode j dan efektif tahunan i</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan tingkat efektif bulanan, triwulanan, atau semesteran dengan tingkat efektif tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung i dari j_k (k periode per tahun) dan sebaliknya tanpa terkeliru oleh notasi nominal.</p>
  <h4>Poin bahasan</h4><p>Pembedaan j = tingkat efektif per subperiode vs i^{(k)} = k·j = nominal tahunan; hubungan (1 + j)^k = 1 + i; kesalahan umum saat membandingkan '1% per bulan' vs '12% per tahun'.</p>
  <h4>Definisi &amp; notasi</h4><p>1 + i = (1 + j_k)^k ⇔ j_k = (1 + i)^{1/k} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika bunga dikutip efektif per subperiode (tanpa kata 'tahunan' atau 'nominal'), langsung pangkatkan (1 + j_k)^k - 1 untuk ke tahunan; tidak perlu dibagi k terlebih dahulu. Rujukan: Vaaler &amp; Daniel (2009) §1.10; Broverman (2017) §1.1.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Koperasi mengutip bunga '1,5% per bulan efektif'. Ini bukan i^{(12)} = 1,5%, melainkan j_{12} = 0,015. Maka i^{(12)} = 18%, dan tingkat efektif tahunan i = (1,015)^{12} - 1 = 19,5618%. Latihan: hitung tingkat efektif per triwulan dan per bulan yang setara dengan i = 15% efektif tahunan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema bunga flat (sering dipakai kredit mikro), yang dibahas di Buku 02 / Buku 10.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah baca istilah sebelum mengerjakan soal perbandingan produk di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membagi tingkat efektif bulanan 1,5% dengan 12 lagi karena salah menganggapnya sebagai APR tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Konversi tingkat efektif multi-tahun (per 2 tahun, per 3 tahun) ke tahunan</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus konversi ketika periode pemajemukan lebih panjang dari satu tahun (m &lt; 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi tingkat pertumbuhan kumulatif 2 tahun, 5 tahun, atau periode k tahun menjadi tingkat efektif tahunan (CAGR).</p>
  <h4>Poin bahasan</h4><p>Kasus m = 1/k (mis. kupon/imbal hasil per 2 tahun atau pertumbuhan total 5 tahun); rumus (1 + i_k) = (1 + i)^k; kaitan langsung dengan Compound Annual Growth Rate (CAGR).</p>
  <h4>Definisi &amp; notasi</h4><p>i = (1 + i_k)^{1/k} - 1; i_k = (1 + i)^k - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tentukan total faktor pertumbuhan (1 + i_k) selama k tahun; (2) Ambil akar ke-k; (3) Kurangi 1 untuk memperoleh i tahunan efektif. Rujukan: Broverman (2017) §1.1.1; Kellison (2009) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Suatu reksa dana tumbuh total 40% selama 5 tahun (bukan 8% per tahun). Faktor pertumbuhan = 1,40. Maka tingkat efektif tahunan i = (1,40)^{1/5} - 1 = 0,069610 (6,9610% per tahun). Latihan: hitung tingkat efektif per 2 tahun yang ekuivalen dengan i = 9% per tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas volatilitas atau rata-rata aritmatika vs geometrik portofolio secara statistik.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke masalah pencarian tingkat bunga tak diketahui pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membagi imbal hasil kumulatif 40% langsung dengan 5 tahun menjadi 8% (mengabaikan efek majemuk).</p>
  </details>
  <details>
  <summary><h3>E. Pembangunan matriks konversi cepat dan protokol verifikasi dua arah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ekuivalensi lintas frekuensi standar dan menguji akurasinya lewat konversi bolak-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat matriks konversi untuk satu tingkat acuan dan melakukan cek konsistensi A → B → A.</p>
  <h4>Poin bahasan</h4><p>Pemilihan frekuensi jangkar m = 1, 2, 4, 12, 365; pengisian tabel j (periodik), i^{(m)} (nominal), dan verifikasi i efektif identik; fungsi Excel =EFFECT() dan =NOMINAL().</p>
  <h4>Definisi &amp; notasi</h4><p>Excel/Sheets: =EFFECT(nominal_rate, npery) dan =NOMINAL(effect_rate, npery).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tentukan jangkar efektif i; (2) Hitung setiap baris m; (3) Uji bolak-balik dengan mengubah nilai tiap baris kembali ke i; (4) Pastikan galat kurang dari 10^{-6}. Rujukan: Vaaler &amp; Daniel (2009) §1.10; Broverman (2017) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk i = 8,243216% (dari i^{(4)} = 8%): =NOMINAL(0.08243216, 12) = 7,94725%; =EFFECT(0.0794725, 12) = 8,243216%. Cek lolos. Latihan: susun tabel konversi lengkap (m = 1, 2, 4, 12) untuk i^{(2)} = 10%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan fungsi pemrograman VBA atau Python lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dengan alat kerja praktis untuk perbandingan penawaran di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom =EFFECT() dengan tingkat periodik j alih-alih tingkat nominal tahunan i^{(m)}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Aplikasi konversi untuk perbandingan penawaran finansial</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teknik konversi Bab 4-5 untuk menilai deposito, pinjaman, dan tawaran investasi yang dikutip dengan frekuensi pemajemukan berbeda secara objektif.</p>
  <details>
  <summary><h3>A. Metodologi apel-ke-apel dengan menyamakan ke EAR / APY</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar pembanding tunggal sebelum mengambil keputusan antara dua atau lebih tawaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel evaluasi produk keuangan dengan mengubah seluruh kutipan ke tingkat efektif tahunan.</p>
  <h4>Poin bahasan</h4><p>Langkah baku normalisasi tingkat; kriteria memilih maksimum EAR untuk produk simpanan/investasi dan minimum EAR untuk pinjaman; pencatatan tanggal berlaku dan syarat saldo.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria simpanan: pilih max_k EAR_k; kriteria pinjaman: pilih min_k EAR_k, dengan EAR_k = (1 + i_k^{(m_k)}/m_k)^{m_k} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Ekstrak angka bunga dan m setiap tawaran; (2) Konversi semua ke EAR; (3) Urutkan dari terbaik ke terburuk; (4) Hitung selisih nilai rupiah di akhir horizon. Rujukan: Vaaler &amp; Daniel (2009) §1.16; Broverman (2017) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Tawaran Deposito: Bank A memberi i^{(1)} = 6,15%, Bank B memberi i^{(4)} = 6,05%, Bank C memberi i^{(12)} = 6,00%. EAR: A = 6,1500%, B = 6,1886%, C = 6,1678%. Pemenangnya Bank B meski angka nominalnya lebih kecil dari Bank A! Latihan: bandingkan pinjaman X (i^{(12)} = 11,5%) vs pinjaman Y (i^{(2)} = 11,8%) vs pinjaman Z (i^{(1)} = 12,0%).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan faktor risiko gagal bayar, likuiditas, atau pajak penghasilan bunga.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi langsung dari matriks konversi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memilih produk hanya berdasarkan angka nominal tertinggi yang tertera di iklan brosur.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus perbandingan tabungan, deposito, dan obligasi ritel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konvensi pemajemukan dan memperkirakan dampak pajak final sederhana atas bunga simpanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung EAR setelah pajak pada skenario deposito dan membandingkannya terhadap instrumen lain.</p>
  <h4>Poin bahasan</h4><p>Perhitungan bunga kotor vs bunga bersih setelah tarif pajak final p (sebagai faktor pengali 1 - p pada tingkat periodik); perbedaan waktu pemotongan pajak (bulanan vs saat jatuh tempo).</p>
  <h4>Definisi &amp; notasi</h4><p>EAR_{bersih} = [1 + (1 - p)·(i^{(m)}/m)]^m - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung tingkat periodik bersih j_{net} = (1 - p)·(i^{(m)}/m); (2) Pangkatkan (1 + j_{net})^m - 1; (3) Bandingkan antarproduk dengan tarif pajak masing-masing. Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Deposito menawarkan i^{(12)} = 6% dengan pajak bunga 20% dipotong tiap bulan: j_{net} = 0,8 × (0,06/12) = 0,004 (0,4%/bulan). EAR_{bersih} = (1,004)^{12} - 1 = 4,9070%. Jika dibandingkan dengan tabungan bebas pajak 4,95% efektif tahunan, tabungan lebih unggul. Latihan: hitung EAR bersih untuk i^{(4)} = 8% dengan pajak 15% per triwulan.</p>
  <h4>Batas Cakupan</h4><p>Regulasi perpajakan Indonesia bersifat ilustratif; aturan fiskal spesifik bukan fokus buku matematika ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas kesadaran pembaca bahwa konversi nominal-efektif dapat berinteraksi dengan waktu pemotongan pajak.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan EAR kotor dengan (1 - p) langsung saat pajak dipotong setiap bulan pada tiap periode kapitalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur selisih nominal rupiah akibat perbedaan frekuensi pada horizon panjang</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan perbedaan kecil EAR dalam basis poin menjadi angka rupiah nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dampak jangka panjang dari selisih beberapa basis poin (bps) pada portofolio bernilai besar.</p>
  <h4>Poin bahasan</h4><p>Definisi 1 basis poin (bps) = 0,01% = 0,0001; perbandingan hasil t = 1, 5, 10, 20 tahun; konsep biaya peluang dari ketidaktelitian membaca frekuensi pemajemukan.</p>
  <h4>Definisi &amp; notasi</h4><p>ΔFV(t) = K·[(1 + EAR_1)^t - (1 + EAR_2)^t].</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah selisih EAR ke basis poin, lalu hitung selisih FV untuk modal K dan horizon t guna mengukur materialitas keputusan. Rujukan: Kellison (2009) §1.8; Broverman (2017) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus Subbab 6A (Bank B EAR 6,1886% vs Bank C EAR 6,1678%, selisih hanya 2,09 bps): untuk dana Rp1.000.000.000 selama 10 tahun, Bank B menghasilkan Rp1.822.975.953 sedangkan Bank C Rp1.819.396.734 (selisih Rp3.579.219). Latihan: hitung selisih 10 bps pada dana Rp500.000.000 selama 15 tahun.</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan inflasi dan daya beli (dibahas di Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai praktis presisi desimal tinggi pada konversi tingkat bunga.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan 2-5 bps karena terlihat kecil di satu tahun tanpa mengalikan dengan durasi dan skala dana.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi tawaran promosi dengan tingkat bunga bertingkat atau periode awal</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus tawaran promo yang membagi tahun menjadi periode promo dan periode reguler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tingkat efektif tahunan gabungan ketika satu tahun memuat dua tingkat bunga berbeda.</p>
  <h4>Poin bahasan</h4><p>Konstruksi faktor pertumbuhan satu tahun gabungan (1 + i_1)^{t_1}·(1 + i_2)^{t_2}; ilusi angka promo tinggi yang hanya berlaku singkat; perhitungan EAR rata-rata tahun pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>EAR_{tahun 1} = (1 + j_1)^{n_1}·(1 + j_2)^{n_2} - 1, dengan n_1/m_1 + n_2/m_2 = 1 tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung faktor pertumbuhan selama masa promo; (2) Kalikan dengan faktor pertumbuhan sisa tahun pada suku reguler; (3) Kurangi 1 untuk memperoleh EAR tahun pertama. Rujukan: Kellison (2009) §1.10; Vaaler &amp; Daniel (2009) §1.16.</p>
  <h4>Contoh &amp; latihan</h4><p>Bank menawarkan promo i^{(12)} = 12% untuk 3 bulan pertama, lalu turun ke i^{(12)} = 4% untuk 9 bulan berikutnya. EAR tahun 1 = (1,01)^3 × (1 + 0,04/12)^9 - 1 = 1,030301 × 1,030402 - 1 = 6,1625%. Promo tersebut kalah dari bunga tetap 6,2% efektif. Latihan: hitung EAR tahun pertama untuk promo 6 bulan 9% bulanan diikuti 6 bulan 3% bulanan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan majemuk variabel multi-tahun secara umum ditempatkan di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Melatih kewaspadaan membaca syarat dan ketentuan produk keuangan nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmatika sederhana (12% + 4%)/2 = 8% atau (3·12 + 9·4)/12 = 6% tanpa memajemukkan.</p>
  </details>
  <details>
  <summary><h3>E. Audit checklist keputusan perbandingan penawaran bunga</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa sistematis sebelum menyetujui kontrak simpanan atau pinjaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan informasi suku bunga pada kontrak dan menghindari jebakan perbandingan semu.</p>
  <h4>Poin bahasan</h4><p>Verifikasi: (1) nominal vs efektif, (2) frekuensi m, (3) konvensi hari, (4) periode promo vs tetap, (5) pajak dan biaya administrasi, (6) EAR pembanding final.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist biner 6 poin untuk setiap alternatif penawaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dan isi keenam parameter untuk setiap alternatif sebelum menghitung ΔFV; jangan menandatangani atau memutuskan jika salah satu parameter (terutama m) belum jelas. Rujukan: Vaaler &amp; Daniel (2009) §1.16; Broverman (2017) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit pada dua brosur KTA: Brosur 1 menulis 'bunga 0,99% per bulan efektif' (EAR = 12,55%); Brosur 2 menulis 'bunga 11,5% per tahun konversibel harian' (EAR = 12,19%). Berdasarkan EAR murni, Brosur 2 lebih murah 36 bps. Latihan: buat tabel audit 6 poin untuk dua produk kartu kredit atau deposito yang pernah Anda temui.</p>
  <h4>Batas Cakupan</h4><p>Tidak memberikan rekomendasi merek atau produk investasi tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok bab konversi diskrit (Bab 4-6) sebelum beralih ke pemajemukan kontinu di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu tawaran terbaik hanya dari EAR tanpa menanyakan apakah ada biaya penalti pencairan dini.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemajemukan kontinu dan pengenalan daya bunga konstan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan batas pemajemukan kontinu m → ∞ untuk menghubungkan tingkat nominal i^{(m)} dan tingkat efektif i dengan bentuk eksponensial e^{δt}. Penurunan kalkulus formal daya bunga variabel δ_t tetap menjadi milik Buku 04.</p>
  <details>
  <summary><h3>A. Intuisi pemajemukan kontinu sebagai batas m menuju tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif bagaimana penambahan frekuensi m menghasilkan fungsi eksponensial murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung dan membandingkan (1 + r/m)^m untuk m besar terhadap nilai e^r serta menjelaskan makna finansialnya.</p>
  <h4>Poin bahasan</h4><p>Konsep pemajemukan setiap detik/instan; tabel pendekatan (1 + r/m)^m menuju e^r; peran bilangan Euler e ≈ 2,7182818; alasan mengapa pertumbuhan tetap berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>e^r = lim_{m→∞} (1 + r/m)^m; FV = PV·e^{r·t} untuk laju kontinu konstan r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi (1 + r/m)^m untuk m = 12, 365, 8.760 (per jam), dan 525.600 (per menit), lalu bandingkan dengan fungsi eksponensial e^r. Rujukan: Kellison (2009) §1.9; Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 10% dan t = 1: m = 365 memberi (1 + 0,10/365)^{365} = 1,105156; m = 8.760 memberi 1,105170; nilai e^{0,10} = 1,105171. Selisih harian terhadap kontinu hanya 0,000015 (0,15 bps). Latihan: bandingkan hasil Rp100.000.000 pada r = 8% selama 5 tahun dengan pemajemukan harian vs kontinu.</p>
  <h4>Batas Cakupan</h4><p>Bukti limit formal epsilon-delta menjadi milik cabang Calculus; teori umum daya bunga variabel δ_t menjadi milik Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menyambung tren kenaikan frekuensi pada Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Menduga pemajemukan kontinu membuat uang tumbuh menuju tak terhingga dalam 1 tahun.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan dua arah antara i efektif tahunan dan laju kontinu konstan δ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan e^δ = 1 + i dan δ = ln(1 + i) untuk konversi langsung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi tingkat efektif tahunan i ke laju kontinu konstan δ dan sebaliknya secara akurat.</p>
  <h4>Poin bahasan</h4><p>Penurunan dari kesetaraan satu tahun e^δ = 1 + i; sifat logaritma natural; verifikasi δ &lt; i untuk semua i &gt; 0; penggunaan konstanta δ pada rumus majemuk.</p>
  <h4>Definisi &amp; notasi</h4><p>e^δ = 1 + i ⇔ δ = ln(1 + i); i = e^δ - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk i → δ, hitung logaritma natural ln(1 + i). Untuk δ → i, hitung eksponensial e^δ lalu kurangi 1. Rujukan: Kellison (2009) §1.9; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk i = 8% efektif tahunan: δ = ln(1,08) = 0,076961 (7,6961% kontinu). Sebaliknya, laju kontinu δ = 6% ekuivalen dengan i = e^{0,06} - 1 = 0,061837 (6,1837% efektif tahunan). Latihan: konversikan i = 12% ke δ, dan δ = 9,5% ke i.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan khusus δ_t sebagai fungsi waktu dan integral ∫_0^t δ_s ds merupakan cakupan utama Buku 04.</p>
  <h4>Keterkaitan</h4><p>Melengkapi rantai konversi Bab 5 dengan elemen kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 (log_{10}) alih-alih logaritma natural (ln) saat menghitung δ.</p>
  </details>
  <details>
  <summary><h3>C. Konversi antara tingkat nominal i^{(m)} dan laju kontinu konstan δ</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rumus konversi langsung antara i^{(m)} dan δ tanpa harus singgah di i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah i^{(m)} ↔ δ melalui identitas (1 + i^{(m)}/m)^m = e^δ.</p>
  <h4>Poin bahasan</h4><p>Identitas kesetaraan satu tahun; bentuk tertutup δ = m·ln(1 + i^{(m)}/m) dan i^{(m)} = m(e^{δ/m} - 1); konsistensi dengan konversi via i.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = m·ln(1 + i^{(m)}/m); i^{(m)} = m·(e^{δ/m} - 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah i^{(m)} → δ: hitung 1 + i^{(m)}/m, ambil ln, kalikan m. Langkah δ → i^{(m)}: bagi δ dengan m, ambil e^{δ/m}, kurangi 1, kalikan m. Rujukan: Vaaler &amp; Daniel (2009) §1.11; Kellison (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk i^{(12)} = 9%: δ = 12·ln(1 + 0,09/12) = 12·ln(1,0075) = 0,089664 (8,9664%). Cek balik: i^{(12)} = 12(e^{0,089664/12} - 1) = 0,090000. Latihan: ubah i^{(4)} = 10% ke δ dan ubah δ = 5% ke i^{(2)}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tingkat diskonto nominal d^{(m)} (milik Buku 04).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menjembatani model keuangan diskrit dan model derivatif kontinu (Buku 25-30).</p>
  <h4>Kesalahan umum</h4><p>Menulis δ = ln(1 + i^{(m)}) tanpa membagi i^{(m)} dengan m dan mengalikan hasilnya dengan m.</p>
  </details>
  <details>
  <summary><h3>D. Akumulasi dan diskonto dengan faktor e^{δt} dan e^{-δt}</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus eksponensial kontinu untuk memindahkan arus kas maju dan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai akhir FV = PV·e^{δt} dan nilai sekarang PV = FV·e^{-δt} secara langsung.</p>
  <h4>Poin bahasan</h4><p>Bentuk fungsi akumulasi a(t) = e^{δt} dan fungsi diskonto v^t = e^{-δt}; kemudahan aljabar dalam pemecahan waktu t = ln(FV/PV)/δ; simetri tanda eksponen.</p>
  <h4>Definisi &amp; notasi</h4><p>FV = PV·e^{δt}; PV = FV·e^{-δt}; v = e^{-δ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan δ dan t dalam satuan waktu yang selaras (umumnya tahun), lalu hitung perkalian dengan e^{δt} atau e^{-δt}. Rujukan: Broverman (2017) §1.4; Vaaler &amp; Daniel (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Modal Rp50.000.000 disimpan pada δ = 6% selama 7 tahun: FV = 50.000.000 × e^{0,42} = 50.000.000 × 1,521962 = Rp76.098.078. Nilai sekarang dari Rp100.000.000 jatuh tempo 4 tahun lagi pada δ = 7%: PV = 100.000.000 × e^{-0,28} = Rp75.578.374. Latihan: hitung FV dan PV untuk t = 3,5 tahun dan δ = 8%.</p>
  <h4>Batas Cakupan</h4><p>Anuitas kontinu dan integrasi arus kas kontinu berada di Buku 06-08.</p>
  <h4>Keterkaitan</h4><p>Menyediakan dasar untuk penghitungan waktu penggandaan instan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung (1 + δ)^t saat soal jelas menyatakan pemajemukan kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan cepat δ ≈ i^{(m)} untuk frekuensi besar dan evaluasi galat</h3></summary>
  <p><strong>Catatan:</strong> Menilai kapan selisih antara i^{(365)} dan δ dapat diabaikan dalam perhitungan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung galat relatif antara i^{(m)} dan δ menggunakan deret Taylor orde dua untuk i kecil.</p>
  <h4>Poin bahasan</h4><p>Aproksimasi ln(1 + x) ≈ x - x^2/2; aplikasi pada i^{(m)}/m kecil; evaluasi materialitas selisih untuk tingkat bunga rendah vs tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>δ = ln(1 + i) ≈ i - i^2/2; galat ≈ i^2/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan aproksimasi cepat hanya untuk estimasi mental; pada perhitungan akhir dan kontrak tetap gunakan rumus eksak ln(1 + i) atau m·ln(1 + i^{(m)}/m). Rujukan: Kellison (2009) §1.9; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 4%: i - i^2/2 = 0,04 - 0,0008 = 0,039200; nilai eksak ln(1,04) = 0,039221 (galat hanya 0,21 bps). Pada i = 20%: estimasi 0,20 - 0,02 = 0,180000 vs eksak 0,182322 (galat 23,2 bps, cukup besar). Latihan: uji akurasi aproksimasi δ ≈ i - i^2/2 untuk i = 6% dan i = 15%.</p>
  <h4>Batas Cakupan</h4><p>Penurunan deret Taylor lengkap menjadi milik cabang Calculus.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum masuk ke konstruksi diagram dan alat bantu konversi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai aproksimasi δ ≈ i pada suku bunga tinggi (&gt;10%) sehingga menimbulkan kesalahan beberapa puluh basis poin.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Identitas aljabar dan verifikasi lintas notasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh relasi aljabar antara a(t), v, i, i^{(m)}, dan δ dalam satu peta ekuivalensi yang ringkas dan melatih verifikasi silang antar-notasi.</p>
  <details>
  <summary><h3>A. Faktor akumulasi dan faktor diskonto dalam berbagai notasi</h3></summary>
  <p><strong>Catatan:</strong> Menulis ulang faktor (1 + i)^t dan v^t menggunakan i^{(m)} maupun δ secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih representasi faktor yang paling efisien sesuai informasi awal yang diberikan soal.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan 1 + i = (1 + i^{(m)}/m)^m = e^δ; bentuk umum untuk t tahun; penyederhanaan perhitungan ketika pangkat dan akar saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>(1 + i)^t = (1 + i^{(m)}/m)^{mt} = e^{δt}; v^t = (1 + i)^{-t} = (1 + i^{(m)}/m)^{-mt} = e^{-δt}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi notasi yang paling dekat dengan data soal agar tidak perlu membulatkan nilai tengah sebelum memangkatkan dengan t. Rujukan: Kellison (2009) §1.11; Vaaler &amp; Daniel (2009) §1.10-1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk t = 3 tahun pada i^{(12)} = 6%, langsung hitung v^3 = (1,005)^{-36} = 0,835645 alih-alih mencari i = 6,16778% lalu memangkatkan -3. Kedua cara menghasilkan 0,835645, namun cara pertama bebas pembulatan tengah. Latihan: tuliskan faktor v^5 dalam tiga notasi untuk i^{(4)} = 8%.</p>
  <h4>Batas Cakupan</h4><p>Simbol tingkat diskonto d dan d^{(m)} dalam tabel identitas lengkap berada di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Mempermudah manipulasi aljabar pada Bab 9-12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan konversi berantai ke i dengan pembulatan 2 desimal sebelum menghitung v^t.</p>
  </details>
  <details>
  <summary><h3>B. Manipulasi selisih dan rasio bunga majemuk antar periode</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap identitas pertumbuhan bunga dari satu periode ke periode berikutnya I_n / I_{n-1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan rasio bunga antarperiode untuk menemukan tingkat bunga i dan saldo awal tanpa informasi eksplisit K.</p>
  <h4>Poin bahasan</h4><p>Bukti I_n = I_1(1 + i)^{n-1}; identifikasi bunga tahunan membentuk deret geometri dengan rasio (1 + i); aplikasi saat hanya dua angka bunga tahunan yang diketahui.</p>
  <h4>Definisi &amp; notasi</h4><p>I_n / I_{n-1} = 1 + i; I_k = K·i·(1 + i)^{k-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika diberikan bunga tahun ke-p dan tahun ke-q (q &gt; p), hitung (1 + i)^{q-p} = I_q / I_p untuk mendapatkan i, lalu cari K = I_p / [i(1 + i)^{p-1}]. Rujukan: Kellison (2009) §1.5; Broverman (2017) §1.1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Bunga yang diperoleh pada tahun ke-2 adalah Rp2.200.000 dan pada tahun ke-4 adalah Rp2.662.000. Maka (1 + i)^2 = 2.662.000/2.200.000 = 1,21 → 1 + i = 1,10 → i = 10%. Pokok awal K = 2.200.000 / (0,10 × 1,10) = Rp20.000.000. Latihan: cari i dan K jika I_3 = Rp3.528.000 dan I_5 = Rp3.889.620.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk bunga majemuk konstan (bukan variabel).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna dalam soal-soal pemecahan masalah aktuaria dan ujian profesi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih bunga I_4 - I_2 sama dengan bunga pokok untuk dua tahun penuh.</p>
  </details>
  <details>
  <summary><h3>C. Aturan substitusi pangkat dalam persoalan kesetaraan dua arus kas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan teknik substitusi variabel u = (1 + i)^k untuk menyelesaikan persamaan polinomial rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan persamaan yang melibatkan (1 + i)^t dan (1 + i)^{2t} menjadi persamaan kuadrat.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kelipatan eksponen (t, 2t); substitusi u = (1 + i)^t (dengan syarat u &gt; 0); seleksi akar positif yang masuk akal secara finansial.</p>
  <h4>Definisi &amp; notasi</h4><p>A·u^2 + B·u + C = 0, dengan u = (1 + i)^t &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Susun ulang persamaan nilai agar eksponen berpola t dan 2t; (2) Misalkan u = (1+i)^t; (3) Selesaikan dengan rumus kuadrat; (4) Tolak akar negatif; (5) Hitung i = u^{1/t} - 1. Rujukan: Kellison (2009) §2.7; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Setoran Rp100 di t = 0 dan Rp100 di t = 2 tumbuh menjadi Rp231 di t = 4. Persamaan: 100u^2 + 100u - 231 = 0 (u = (1+i)^2). Akar positif u = [-100 + √(10.000 + 92.400)] / 200 = [-100 + 320]/200 = 1,10. Jadi (1+i)^2 = 1,10 → i = 4,8809%. Latihan: selesaikan 50(1+i)^6 + 50(1+i)^3 = 121.</p>
  <h4>Batas Cakupan</h4><p>Untuk polinomial derajat ≥ 3 tanpa substitusi sederhana, gunakan metode numerik di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan aljabar antara identitas Bab 8 dan persamaan nilai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan akar kuadrat negatif u &lt; 0 ke dalam solusi finansial.</p>
  </details>
  <details>
  <summary><h3>D. Peta ketaksamaan konversi sebagai alat cek kewajaran jawaban</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh ketaksamaan perbandingan antar-notasi agar kesalahan hitung segera terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa apakah nilai i, i^{(2)}, i^{(4)}, i^{(12)}, dan δ yang dihitung memenuhi urutan logis.</p>
  <h4>Poin bahasan</h4><p>Pengecekan batas bawah dan batas atas; deteksi cepat kesalahan terbalik (mengali vs membagi m); verifikasi tanda selisih.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk i &gt; 0: δ &lt; i^{(365)} &lt; i^{(12)} &lt; i^{(4)} &lt; i^{(2)} &lt; i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap selesai mengonversi, bandingkan nilai keluaran terhadap nilai masukan dengan membaca urutan ketaksamaan ini sebelum melanjutkan ke langkah berikutnya. Rujukan: Vaaler &amp; Daniel (2009) §1.11; Kellison (2009) §1.9.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang mahasiswa menghitung i^{(12)} yang setara dengan i = 8% dan memperoleh 8,30%. Karena seharusnya i^{(12)} &lt; i (nilai benar 7,7208%), cek ketaksamaan langsung menangkap kekeliruan pemakaian rumus (ia menghitung i dari i^{(12)} = 8%, bukan sebaliknya). Latihan: temukan kesalahan pada daftar ekuivalen: i = 6%, i^{(2)} = 6,09%, δ = 5,83%.</p>
  <h4>Batas Cakupan</h4><p>Ketaksamaan lengkap dengan d dan d^{(m)} berada di Buku 04.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan kontrol mutu untuk seluruh perhitungan di Bab 9-18.</p>
  <h4>Kesalahan umum</h4><p>Melupakan arah perubahan ketika m bertambah pada tingkat efektif konstan versus nominal konstan.</p>
  </details>
  <details>
  <summary><h3>E. Latihan integratif verifikasi dua arah lintas frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan penuh identitas melalui rantai konversi melingkar i → i^{(2)} → i^{(12)} → δ → i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan siklus konversi lengkap tanpa akumulasi galat melebihi 10^{-5}.</p>
  <h4>Poin bahasan</h4><p>Protokol pemeliharaan presisi sepanjang 4-5 konversi berurutan; penggunaan penyimpanan memori; audit selisih akhir terhadap titik awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Δ = |i_{akhir} - i_{awal}| &lt; 10^{-5}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari i_0, hitung berturut-turut i^{(2)}, i^{(12)}, δ, lalu kembalikan ke i_1 menggunakan rumus masing-masing tanpa membulatkan antara. Rujukan: Broverman (2017) §1.3; Kellison (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Mulai dari i_0 = 0,095000: i^{(2)} = 0,092845; i^{(12)} = 0,091119; δ = 0,090754; kembali ke i_1 = e^{0,090754} - 1 = 0,095000 (galat 0,000000). Latihan: jalankan siklus i = 7,25% → i^{(4)} → i^{(365)} → δ → i dan catat nilai tiap tahap.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konversi ke bunga sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi teknis konversi sebelum masuk ke pemodelan masalah praktis di Bab 9-12.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan setiap langkah ke 2 desimal persen sehingga di akhir siklus nilai awal bergeser cukup jauh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Masalah dasar nilai masa depan dan nilai sekarang multi-skenario</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan rumus bunga majemuk dan konversi tingkat pada soal-soal terpadu yang menggabungkan FV, PV, dan perubahan frekuensi pemajemukan di tengah horizon.</p>
  <details>
  <summary><h3>A. Perhitungan FV dengan perubahan tingkat bunga di tengah periode</h3></summary>
  <p><strong>Catatan:</strong> Menghitung akumulasi ketika tingkat bunga tetap selama beberapa segmen waktu berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan dua atau lebih segmen pemajemukan berbeda menjadi satu nilai akhir yang tepat.</p>
  <h4>Poin bahasan</h4><p>Konstruksi produk faktor akumulasi FV = PV · Π (1 + j_k)^{n_k}; penyusunan garis waktu bersegmen; pencatatan tanggal transisi tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>FV = PV·(1 + j_1)^{n_1}·(1 + j_2)^{n_2}·...·(1 + j_r)^{n_r}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Bagi horizon ke segmen dengan tingkat dan frekuensi konstan; (2) Hitung faktor tiap segmen; (3) Kalikan seluruh faktor dengan PV. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dana Rp30.000.000 disimpan 2 tahun pada i^{(4)} = 6%, lalu 3 tahun pada i^{(12)} = 8%, lalu 1 tahun pada δ = 7%. FV = 30.000.000 × (1,015)^8 × (1 + 0,08/12)^{36} × e^{0,07} = 30.000.000 × 1,126493 × 1,270237 × 1,072508 = Rp46.039.965. Latihan: hitung FV untuk Rp10.000.000 pada i^{(2)} = 5% selama 3 tahun diikuti i^{(12)} = 7,2% selama 2 tahun.</p>
  <h4>Batas Cakupan</h4><p>Variasi tingkat bunga sebagai fungsi kontinu t dianalisis pada Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bagi analisis tingkat rata-rata efektif (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan persentase bunga antarsegmen alih-alih mengalikan faktor pertumbuhannya.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan PV dengan jadwal diskonto multi-segmen</h3></summary>
  <p><strong>Catatan:</strong> Menarik nilai masa depan mundur melewati beberapa rezim tingkat bunga yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dana yang dibutuhkan hari ini untuk menjamin kewajiban masa depan di bawah rezim bertahap.</p>
  <h4>Poin bahasan</h4><p>Pembalikan urutan pergeseran dari belakang ke depan (t = T menuju t = 0); produk faktor diskonto v_1^{n_1}·v_2^{n_2}; verifikasi maju ke depan.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = FV · Π (1 + j_k)^{-n_k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik FV mundur melewati segmen terakhir terlebih dahulu, lalu segmen sebelumnya, hingga mencapai t = 0. Rujukan: Kellison (2009) §1.10; Vaaler &amp; Daniel (2009) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Target dana Rp100.000.000 di t = 5 tahun. Tahun 1-2 berlaku i^{(1)} = 5%, tahun 3-5 berlaku i^{(4)} = 6%. PV = 100.000.000 × (1,015)^{-12} × (1,05)^{-2} = 100.000.000 × 0,836387 × 0,907029 = Rp75.862.805. Latihan: verifikasi hasil dengan memajukan Rp75.862.801 ke t = 5 dan hitung PV untuk target Rp50.000.000 dengan tiga segmen berbeda.</p>
  <h4>Batas Cakupan</h4><p>Struktur forward/spot rate obligasi pasar dibahas rinci di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung bagi akumulasi multi-segmen di Subbab 9A.</p>
  <h4>Kesalahan umum</h4><p>Menukar urutan durasi dengan tingkat bunga saat mengalikan faktor diskonto.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan setoran tunggal untuk target dana pendidikan atau pensiun sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan perhitungan PV dan FV pada tujuan keuangan personal satu kali setor (lump-sum).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung modal awal yang diperlukan atau kekurangan dana terhadap target jangka panjang.</p>
  <h4>Poin bahasan</h4><p>Pemetaan target nominal, waktu tersisa, asumsi tingkat imbal hasil konservatif; perhitungan selisih dana (funding gap); uji skenario optimis-dasar-pesimis.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekurangan hari ini = Target·(1 + i)^{-n} - Saldo_{saat ini}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung PV dari target dana; (2) Kurangkan saldo yang sudah dimiliki; (3) Evaluasi kepekaan terhadap ±1% tingkat bunga. Rujukan: Broverman (2017) §1.2; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Target dana Rp200.000.000 dalam 12 tahun, sudah ada Rp40.000.000 di rekening dengan i^{(12)} = 6%. PV target = 200.000.000 × (1,005)^{-144} = Rp97.525.257. Kekurangan hari ini = Rp57.525.257. Latihan: hitung kekurangan dana jika tingkat bunga naik menjadi i^{(12)} = 7,5%.</p>
  <h4>Batas Cakupan</h4><p>Belum melibatkan setoran rutin bulanan (anuitas dibahas di Buku 06-08) maupun inflasi (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori bunga majemuk dengan perencanaan finansial sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan saldo saat ini langsung dari target masa depan tanpa mendiskontokan atau mengakumulasikan ke tanggal yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Penjadwalan ulang tanggal jatuh tempo satu kewajiban</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai pembayaran pengganti apabila satu utang dibayar lebih cepat atau lebih lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar pembayaran pengganti yang adil pada tanggal baru menggunakan tanggal fokus.</p>
  <h4>Poin bahasan</h4><p>Konsep kesetaraan utang lama dan pembayaran baru pada bunga majemuk; perhitungan nilai pada tanggal dipercepat (t &lt; t_0) maupun diperpanjang (t &gt; t_0).</p>
  <h4>Definisi &amp; notasi</h4><p>X_{baru} = X_{lama}·(1 + i)^{t_{baru} - t_{lama}}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan kesepakatan tingkat bunga ekuivalen i, lalu geser kewajiban X_{lama} dari tanggal semula ke tanggal pembayaran baru. Rujukan: Kellison (2009) §2.5; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang Rp25.000.000 jatuh tempo di bulan ke-12. Debitur ingin melunasinya di bulan ke-6 dengan kesepakatan i^{(12)} = 9% (0,75%/bulan). Pembayaran di bulan ke-6 = 25.000.000 × (1,0075)^{-6} = Rp23.903.950. Jika ditunda ke bulan ke-18 = 25.000.000 × (1,0075)^6 = Rp26.146.306. Latihan: hitung pelunasan di bulan ke-9 untuk utang Rp40.000.000 jatuh tempo bulan ke-24 pada i^{(4)} = 8%.</p>
  <h4>Batas Cakupan</h4><p>Konsolidasi beberapa utang menjadi beberapa pembayaran dibahas sistematis di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung ke konsep persamaan nilai di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membayar Rp25.000.000 tanpa diskon saat pelunasan lebih cepat atau memotong bunga secara linier.</p>
  </details>
  <details>
  <summary><h3>E. Uji kewajaran skenario dengan batas bunga sederhana vs kontinu</h3></summary>
  <p><strong>Catatan:</strong> Membuat rentang batas cepat untuk memeriksa hasil FV dan PV multi-skenario.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan komputasi fatal menggunakan perbandingan batas atas dan batas bawah.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan nilai FV kontinu sebagai batas atas untuk nominal tetap r; pemeriksaan orde besaran; verifikasi konsistensi arah pergerakan uang.</p>
  <h4>Definisi &amp; notasi</h4><p>PV(i) &lt; PV(0) = FV &lt; FV(i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa FV &gt; PV untuk i &gt; 0 dan t &gt; 0, serta bandingkan jawaban nominal i^{(m)} berada di antara i tahunan dan pemajemukan kontinu e^{rt}. Rujukan: Broverman (2017) §1.1.4; Kellison (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kalkulator menampilkan FV lebih kecil dari PV pada i = 6% positif, kemungkinan besar tanda eksponen tertukar atau I/Y diisi negatif. Pada r = 8% selama 5 tahun, hasil FV dengan i^{(4)} wajib berada di antara Rp146.932.808 (m=1) dan Rp149.182.470 (kontinu). Latihan: tentukan batas bawah dan batas atas untuk K = Rp25.000.000, r = 6%, t = 10 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan perhitungan eksak akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum beralih ke persamaan nilai multi-arus kas di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka hasil spreadsheet tanpa melakukan pemeriksaan arah logika finansial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Persamaan nilai untuk beberapa arus kas majemuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode fundamental matematika keuangan: menyamakan nilai sekumpulan kewajiban dan sekumpulan pembayaran pada satu tanggal fokus yang dipilih secara bebas.</p>
  <details>
  <summary><h3>A. Prinsip tanggal fokus dan independensi pilihan tanggal pada bunga majemuk</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa pemilihan tanggal fokus t_f tidak mengubah jawaban akhir pada bunga majemuk konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara aljabar independensi tanggal fokus dan memilih t_f yang meminimalkan hitungan.</p>
  <h4>Poin bahasan</h4><p>Definisi persamaan nilai Σ K_j(1+i)^{t_f - s_j} = Σ P_k(1+i)^{t_f - r_k}; pembuktian faktor (1+i)^{t_f} dapat dibagi keluar; perbedaan tajam terhadap bunga sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>Σ K_j(1 + i)^{-s_j} = Σ P_k(1 + i)^{-r_k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Gambar garis waktu semua kewajiban (atas) dan pembayaran (bawah); (2) Pilih satu tanggal fokus t_f (sering t = 0 atau tanggal pembayaran terakhir); (3) Geser seluruh arus kas ke t_f dan samakan. Rujukan: Kellison (2009) §2.5; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang Rp10.000.000 di t = 2 dan Rp15.000.000 di t = 5 dilunasi dengan satu pembayaran X di t = 4 pada i = 6%. Fokus t = 4: X = 10.000.000(1,06)^2 + 15.000.000(1,06)^{-1} = 11.236.000 + 14.150.943 = Rp25.386.943. Fokus t = 0 memberi hasil identik setelah dibagi (1,06)^{-4}. Latihan: verifikasi hasil X di atas dengan memilih tanggal fokus t = 5.</p>
  <h4>Batas Cakupan</h4><p>Pada bunga sederhana, hasil bergantung pada tanggal fokus (dibahas di Buku 02).</p>
  <h4>Keterkaitan</h4><p>Meneruskan sifat memori-hilang dari Bab 1C ke masalah multi-arus kas.</p>
  <h4>Kesalahan umum</h4><p>Menggeser sebagian arus kas ke t = 0 dan sebagian lainnya ke t = 4 dalam satu persamaan.</p>
  </details>
  <details>
  <summary><h3>B. Konsolidasi beberapa utang menjadi satu pembayaran tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan nilai untuk menggabungkan banyak tagihan jatuh tempo berbeda menjadi satu pelunasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan besar pelunasan tunggal X pada tanggal yang disepakati, atau mencari tanggal ekuivalen t* untuk nominal X tertentu.</p>
  <h4>Poin bahasan</h4><p>Formulasi X pada tanggal fokus t_f = t_X; perhitungan nilai sekarang gabungan lalu pemajuan ke t_X; aplikasi pada restrukturisasi pinjaman sederhana.</p>
  <h4>Definisi &amp; notasi</h4><p>X = [Σ K_j(1 + i)^{-s_j}] · (1 + i)^{t_X}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung total PV semua kewajiban di t = 0 terlebih dahulu, lalu akumulasikan ke tanggal pembayaran tunggal t_X. Rujukan: Broverman (2017) §1.2.2; Kellison (2009) §2.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kewajiban: Rp5.000.000 (t=1), Rp8.000.000 (t=3), Rp12.000.000 (t=4), i = 8%. Total PV di t=0 = 4.629.630 + 6.350.658 + 8.820.358 = Rp19.800.646. Pembayaran tunggal di t = 2 adalah X = 19.800.646 × 1,08^2 = Rp23.095.473. Latihan: hitung besar pembayaran tunggal di t = 5.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas bunga denda keterlambatan atau penjadwalan kredit berbasis anuitas (Buku 10-13).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung persamaan nilai Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai nominal Rp5 juta + Rp8 juta + Rp12 juta = Rp25 juta dan langsung memindahkannya tanpa memperhitungkan tanggal jatuh tempo masing-masing.</p>
  </details>
  <details>
  <summary><h3>C. Pelunasan dengan dua atau lebih pembayaran sama besar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan nilai saat variabel tak diketahui X muncul di beberapa tanggal pembayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan X keluar dari persamaan nilai untuk menyelesaikan besar tiap pembayaran.</p>
  <h4>Poin bahasan</h4><p>Representasi X·[v^{r_1} + v^{r_2} + ... + v^{r_k}] = PV_{utang}; perhitungan koefisien penjumlahan faktor diskonto; variasi rasio pembayaran (mis. X dan 2X).</p>
  <h4>Definisi &amp; notasi</h4><p>X = PV_{utang} / Σ v^{r_k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung PV total kewajiban di t = 0; (2) Tuliskan faktor koefisien dari X untuk tiap tanggal bayar; (3) Bagi PV dengan jumlah koefisien tersebut. Rujukan: Kellison (2009) §2.5; Vaaler &amp; Daniel (2009) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjaman Rp20.000.000 di t = 0 dilunasi dengan dua pembayaran sama besar X di akhir tahun ke-1 dan akhir tahun ke-3 pada i = 10%. Persamaan: X(1,10^{-1} + 1,10^{-3}) = 20.000.000 → X(0,909091 + 0,751315) = 20.000.000 → X = Rp12.045.249. Latihan: ulangi jika pembayaran kedua sebesar 2X di akhir tahun ke-3.</p>
  <h4>Batas Cakupan</h4><p>Serangkaian pembayaran seragam berkala dengan banyak periode memakai rumus anuitas (Buku 06-08).</p>
  <h4>Keterkaitan</h4><p>Melatih aljabar pemfaktoran variabel X sebelum masuk ke perhitungan waktu dan tingkat bunga.</p>
  <h4>Kesalahan umum</h4><p>Membagi Rp20.000.000 menjadi dua (Rp10.000.000) lalu memajukan masing-masing secara terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan waktu rata-rata ekuivalen (equated time)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tanggal pembayaran tunggal t* ketika jumlah yang dibayarkan sama dengan jumlah nominal semua kewajiban (X = Σ K_j).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu ekuivalen eksak menggunakan logaritma dan membandingkannya dengan pendekatan rata-rata tertimbang.</p>
  <h4>Poin bahasan</h4><p>Persamaan Σ K_j = (Σ K_j v^{s_j})(1 + i)^{t*}; penyelesaian logaritmik untuk t*; pembuktian bahwa pendekatan rata-rata tertimbang t_{apr} = Σ(K_j s_j)/Σ K_j selalu melebihi t* eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>t* = [ln(Σ K_j / Σ K_j v^{s_j})] / ln(1 + i) &lt; Σ(K_j s_j) / Σ K_j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung S = Σ K_j dan P = Σ K_j v^{s_j}; (2) Hitung t* = ln(S/P)/ln(1+i); (3) Bandingkan dengan t_{apr} = Σ(K_j s_j)/S. Rujukan: Kellison (2009) §2.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang Rp10.000.000 di t=1 dan Rp20.000.000 di t=4, i = 8%. S = 30.000.000, P = 10/1,08 + 20/1,08^4 = 9.259.259 + 14.700.597 = 23.959.856. Maka t* = ln(30/23,959856)/ln(1,08) = 2,9212 tahun. Pendekatan t_{apr} = (10·1 + 20·4)/30 = 3,0000 tahun (lebih besar 0,0788 tahun). Latihan: hitung t* dan t_{apr} untuk Rp15 jt (t=2) dan Rp25 jt (t=6) pada i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan rata-rata tertimbang hanya berlaku sebagai estimasi kasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 dengan teknik penyelesaian waktu t pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tanggal pembayaran ekuivalen eksak tepat sama dengan rata-rata tertimbang nominal.</p>
  </details>
  <details>
  <summary><h3>E. Persamaan nilai pada perubahan tingkat bunga di tengah garis waktu</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan nilai ketika tingkat bunga berganti pada tanggal tertentu (t = c).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih titik transisi t = c atau t = 0 sebagai tanggal fokus untuk mengurangi kompleksitas hitung.</p>
  <h4>Poin bahasan</h4><p>Segmentasi faktor akumulasi/diskonto melewati titik perubahan c; pemeriksaan konsistensi arus kas sebelum dan sesudah c.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai di t = 0 dari arus kas C di s &gt; c adalah C·(1+i_2)^{-(s-c)}·(1+i_1)^{-c}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tandai titik perubahan tingkat bunga c pada garis waktu; (2) Gunakan tanggal fokus t = c agar arus kas kiri cukup maju dengan i_1 dan kanan cukup mundur dengan i_2; (3) Selesaikan X. Rujukan: Vaaler &amp; Daniel (2009) §2.3; Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang Rp30.000.000 di t = 0; tahun 1-2 berlaku i = 6%, tahun 3-4 berlaku i = 8%. Dilunasi dengan X di t = 1 dan X di t = 4. Pilih fokus t = 2: 30.000.000(1,06)^2 = X(1,06)^1 + X(1,08)^{-2}. Hasil: 33.708.000 = X(1,06 + 0,857339) → X = Rp17.580.617. Latihan: verifikasi hasil X di atas dengan fokus t = 0.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva spot rate pasar obligasi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebagai puncak pemodelan arus kas majemuk diskrit.</p>
  <h4>Kesalahan umum</h4><p>Mendiskontokan arus kas di t = 4 langsung ke t = 0 memakai i_2 = 8% sepanjang 4 tahun penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Menentukan waktu tak diketahui pada bunga majemuk</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan aljabar logaritma untuk mencari berapa lama waktu yang dibutuhkan agar suatu modal tumbuh menjadi target tertentu, termasuk aturan praktis 72 dan 69,3.</p>
  <details>
  <summary><h3>A. Penyelesaian eksak t dengan logaritma natural untuk FV = PV(1 + i)^t</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup waktu t menggunakan logaritma natural dan logaritma basis sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pertumbuhan eksak dalam tahun, bulan, maupun subperiode m secara presisi.</p>
  <h4>Poin bahasan</h4><p>Langkah isolasi (1 + i)^t = FV/PV; pengambilan ln kedua ruas; sifat independensi basis logaritma (ln vs log_{10}); konversi t desimal ke tahun-bulan-hari.</p>
  <h4>Definisi &amp; notasi</h4><p>t = ln(FV / PV) / ln(1 + i); untuk i^{(m)}: N = ln(FV / PV) / ln(1 + i^{(m)}/m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung rasio k = FV/PV; (2) Evaluasi ln(k); (3) Bagi dengan ln(1 + j) untuk mendapat jumlah periode N; (4) Bagi N dengan m untuk mengonversi ke tahun. Rujukan: Kellison (2009) §2.6; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Agar Rp15.000.000 tumbuh menjadi Rp25.000.000 pada i = 7% per tahun: t = ln(25/15)/ln(1,07) = 0,510826 / 0,067659 = 7,5500 tahun (sekitar 7 tahun 6,6 bulan). Pada i^{(12)} = 7%: N = ln(25/15)/ln(1 + 0,07/12) = 87,83 bulan (7,319 tahun). Latihan: hitung lama waktu agar Rp10.000.000 menjadi Rp18.000.000 pada i^{(4)} = 8%.</p>
  <h4>Batas Cakupan</h4><p>Untuk pemajemukan kontinu gunakan t = ln(FV/PV)/δ (dibahas di Subbab 11C).</p>
  <h4>Keterkaitan</h4><p>Pasangan dari pencarian tingkat bunga tak diketahui pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membagi ln(FV/PV) dengan i langsung alih-alih ln(1 + i), yang menyebabkan waktu tampak terlalu pendek.</p>
  </details>
  <details>
  <summary><h3>B. Waktu penggandaan modal, Aturan 72, dan batas akurasinya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal-usul heuristik Aturan 72 serta mengevaluasi kapan aproksimasi tersebut cukup akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu penggandaan eksak dan memperkirakan secara cepat memakai Aturan 72 lengkap dengan besar galatnya.</p>
  <h4>Poin bahasan</h4><p>Substitusi FV/PV = 2 ke rumus waktu; nilai ln(2) ≈ 0,693147; mengapa angka 72 dipilih (banyak pembagi dan mengompensasi beda i vs ln(1+i) di sekitar i = 8%); tabel galat i = 2%-20%.</p>
  <h4>Definisi &amp; notasi</h4><p>t_{2×, eksak} = ln(2) / ln(1 + i); t_{2×, 72} ≈ 72 / (100·i).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan 72 / r% terhadap ln(2)/ln(1 + r%/100). Untuk akurasi tinggi pada laporan resmi selalu pakai rumus eksak. Rujukan: Broverman (2017) §1.1.2; Kellison (2009) §2.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 8%: eksak = ln(2)/ln(1,08) = 9,0065 tahun; Aturan 72 = 72/8 = 9,0000 tahun (hampir tepat!). Pada i = 20%: eksak = 3,8018 tahun; Aturan 72 = 3,6000 tahun (meleset 0,20 tahun). Pada i = 2%: eksak = 35,0028 tahun; Aturan 72 = 36,0000 tahun (meleset 1 tahun). Latihan: uji akurasi Aturan 72 pada i = 6%, 10%, dan 12%.</p>
  <h4>Batas Cakupan</h4><p>Aturan 72 bukan hukum eksak dan tidak menggantikan perhitungan kontrak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman intuitif Subbab 11A.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Aturan 72 pada bunga sederhana (padahal untuk bunga sederhana waktu ganda eksak adalah 100/r%).</p>
  </details>
  <details>
  <summary><h3>C. Waktu penggandaan kontinu (Aturan 69,3) dan waktu kelipatan k-kali</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi perhitungan waktu untuk kelipatan 3×, 4×, atau k× pada pemajemukan kontinu maupun diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pertumbuhan k-kali lipat secara eksak dan memahami asal angka 69,3.</p>
  <h4>Poin bahasan</h4><p>Rumus t = ln(k)/δ pada pemajemukan kontinu; nilai 100·ln(2) ≈ 69,31; sifat aditif waktu penggandaan (waktu 4× = 2 × waktu 2×, waktu 8× = 3 × waktu 2×).</p>
  <h4>Definisi &amp; notasi</h4><p>t_{k×, kontinu} = ln(k) / δ; t_{2×, kontinu} = 69,315 / (100·δ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kelipatan k, substitusikan langsung FV/PV = k ke rumus logaritma. Manfaatkan sifat ln(2^p) = p·ln(2) untuk kelipatan perpangkatan dua. Rujukan: Vaaler &amp; Daniel (2009) §1.11; Broverman (2017) §1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada laju kontinu δ = 6%: waktu 2× = ln(2)/0,06 = 11,5525 tahun; waktu 4× = 2 × 11,5525 = 23,1049 tahun; waktu 3× = ln(3)/0,06 = 18,3102 tahun. Latihan: hitung waktu agar uang berlipat 5× pada i = 9% efektif tahunan dan pada δ = 9% kontinu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas waktu berhenti stokastik (stochastic hitting time).</p>
  <h4>Keterkaitan</h4><p>Memperkaya aplikasi faktor kontinu dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu agar uang menjadi 3× adalah 1,5 kali waktu agar menjadi 2× (salah karena ln(3)/ln(2) ≈ 1,585).</p>
  </details>
  <details>
  <summary><h3>D. Penanganan waktu pecahan yang tidak jatuh pada akhir periode</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan hasil N tak bulat pada praktik perbankan (pembulatan ke atas vs penyesuaian bunga pecahan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sisa kekurangan atau saldo berlebih pada pembulatan periode N ke bawah/atas.</p>
  <h4>Poin bahasan</h4><p>Interpretasi operasional bila N = 14,3 bulan: saldo di akhir bulan ke-14 masih kurang, saldo di akhir bulan ke-15 melebihi target; metode teoretis vs praktis untuk sisa 0,3 bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>N_{bawah} = ⌊N⌋; N_{atas} = ⌈N⌉; kelebihan = PV(1+j)^{N_{atas}} - FV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung N eksak; (2) Evaluasi saldo pada N_{bawah} dan N_{atas}; (3) Jika perlu tanggal tepat, terapkan metode teoretis atau praktis pada fraksi sisa f = N - ⌊N⌋. Rujukan: Kellison (2009) §2.6; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Target Rp50.000.000 dari Rp40.000.000 pada 1% per bulan: N = ln(1,25)/ln(1,01) = 22,426 bulan. Di bulan ke-22 saldo = Rp49.788.634 (kurang Rp211.366). Di bulan ke-23 saldo = Rp50.286.521 (lebih Rp286.521). Latihan: hitung selisih di bulan bulat terdekat untuk target Rp30.000.000 dari Rp20.000.000 pada 0,8%/bulan.</p>
  <h4>Batas Cakupan</h4><p>Bunga keterlambatan atau penalti tidak dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11 kembali ke diskusi periode pecahan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan N ke bawah secara otomatis padahal target dana belum tercapai.</p>
  </details>
  <details>
  <summary><h3>E. Penyelesaian waktu pada spreadsheet dengan fungsi =NPER()</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi hasil logaritma manual menggunakan fungsi bawaan spreadsheet dan kalkulator finansial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai =NPER(rate, 0, -pv, fv) dan menghindari error tanda.</p>
  <h4>Poin bahasan</h4><p>Pemetaan argumen fungsi NPER untuk arus kas tunggal (pmt = 0); konversi keluaran periode ke tahun; penanganan pesan #NUM!.</p>
  <h4>Definisi &amp; notasi</h4><p>Excel/Sheets: =NPER(rate, 0, -pv, fv).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pv dan fv memiliki tanda berlawanan (satu negatif, satu positif) dan pmt = 0. Rujukan: Vaaler &amp; Daniel (2009) §0.3; Broverman (2017) Preface.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk PV = Rp15.000.000, FV = Rp25.000.000, i = 7%: =NPER(0.07, 0, -15000000, 25000000) menghasilkan 7,550026 tahun. Latihan: tuliskan rumus =NPER untuk kasus i^{(12)} = 9% dari Rp10 juta ke Rp20 juta lalu konversi output ke tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi jadwal arus kas tak teratur.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum beralih ke pencarian tingkat bunga i di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tingkat tahunan ke =NPER lalu menginterpretasikan output bulan sebagai tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Menentukan tingkat bunga tak diketahui</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih cara menghitung tingkat bunga majemuk i (maupun i^{(m)} dan δ) dari data PV, FV, dan waktu t, baik secara analitis tertutup untuk arus kas tunggal maupun secara numerik untuk multi-arus kas.</p>
  <details>
  <summary><h3>A. Rumus analitis i = (FV/PV)^{1/n} - 1 dan imbal hasil tahunan (CAGR)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan menghitung tingkat pertumbuhan tahunan majemuk dari satu modal awal dan satu nilai akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung i efektif tahunan, i^{(m)} nominal, dan δ kontinu dari data (PV, FV, t).</p>
  <h4>Poin bahasan</h4><p>Isolasi (1 + i)^n = FV/PV; pengambilan akar ke-n; hubungan erat dengan CAGR di industri keuangan; perbedaan CAGR vs rata-rata aritmatika.</p>
  <h4>Definisi &amp; notasi</h4><p>i = (FV / PV)^{1/n} - 1; δ = ln(FV / PV) / t; i^{(m)} = m[(FV/PV)^{1/(mt)} - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung rasio FV/PV; (2) Pangkatkan dengan 1/t (untuk i efektif) atau ambil ln lalu bagi t (untuk δ); (3) Kurangi 1 pada i. Rujukan: Kellison (2009) §2.7; Broverman (2017) §1.1.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Investasi Rp50.000.000 tumbuh menjadi Rp80.000.000 dalam 6 tahun. Maka i = (80/50)^{1/6} - 1 = (1,6)^{1/6} - 1 = 0,081484 (8,1484% efektif tahunan). Laju kontinu δ = ln(1,6)/6 = 7,8334%. Nominal bulanan i^{(12)} = 12[(1,6)^{1/72} - 1] = 7,8590%. Latihan: hitung i, i^{(4)}, dan δ jika Rp25.000.000 menjadi Rp45.000.000 dalam 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas portofolio dengan banyak setoran/penarikan (IRR dianalisis di Subbab 12C-12D).</p>
  <h4>Keterkaitan</h4><p>Melengkapi segitiga pemecahan variabel (FV/PV, n, i).</p>
  <h4>Kesalahan umum</h4><p>Mengambil (FV/PV - 1)/n (rumus bunga sederhana) untuk menghitung laju pertumbuhan majemuk tahunan.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan CAGR terhadap rata-rata imbal hasil aritmatika</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena penurunan geometrik (volatility drag) saat imbal hasil berfluktuasi antar tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan mengapa rata-rata aritmatika selalu ≥ rata-rata geometrik (CAGR) untuk rangkaian imbal hasil tak konstan.</p>
  <h4>Poin bahasan</h4><p>Definisi r_A = (r_1 + ... + r_n)/n vs r_G = [Π(1 + r_k)]^{1/n} - 1; ketaksamaan AM-GM; contoh drastis naik +50% lalu turun -50%.</p>
  <h4>Definisi &amp; notasi</h4><p>r_G = [Π_{k=1}^n (1 + r_k)]^{1/n} - 1 ≤ (1/n) Σ_{k=1}^n r_k = r_A.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk serangkaian imbal hasil tahunan r_1, ..., r_n, kalikan semua faktor (1 + r_k), tarik akar ke-n, lalu kurangi 1 untuk memperoleh CAGR sebenarnya. Rujukan: Broverman (2017) §1.1.1; Vaaler &amp; Daniel (2009) §2.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Investasi Rp100 naik +50% di tahun 1 (menjadi Rp150) lalu turun -50% di tahun 2 (menjadi Rp75). Rata-rata aritmatika = (+50% - 50%)/2 = 0%. Namun CAGR = (75/100)^{1/2} - 1 = -13,40% per tahun! Latihan: hitung r_A dan CAGR untuk imbal hasil 3 tahun: +20%, -10%, +15%.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran varians dan standar deviasi statistik menjadi milik cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman makna i efektif majemuk dibandingkan rata-rata sederhana.</p>
  <h4>Kesalahan umum</h4><p>Mengira imbal hasil rata-rata aritmatika 0% menjamin modal akhir kembali utuh ke nilai awal.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan i pada arus kas ganda melalui interpolasi linear</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan interpolasi linear ketika persamaan nilai menghasilkan polinomial yang tidak dapat diselesaikan secara tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengapit akar i antara dua tebakan i_1 dan i_2 lalu menghitung pendekatan interpolasi linear secara akurat.</p>
  <h4>Poin bahasan</h4><p>Definisi fungsi galat f(i) = PV_{masuk}(i) - PV_{keluar}(i); pemilihan dua tebakan berlawanan tanda; rumus interpolasi; pengurangan lebar interval.</p>
  <h4>Definisi &amp; notasi</h4><p>i ≈ i_1 + (i_2 - i_1) · [0 - f(i_1)] / [f(i_2) - f(i_1)].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Susun f(i) = 0; (2) Uji i_1 dan i_2 hingga f(i_1) dan f(i_2) berbeda tanda; (3) Terapkan rumus interpolasi; (4) Verifikasi f(i_{hasil}) mendekati 0. Rujukan: Kellison (2009) §2.7; Vaaler &amp; Daniel (2009) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Setor Rp100 di t=0 dan Rp100 di t=1, diterima Rp224 di t=3. f(i) = 100(1+i)^3 + 100(1+i)^2 - 224. Pada i_1 = 4%: f(0,04) = 112,486 + 108,160 - 224 = -3,354. Pada i_2 = 5%: f(0,05) = 115,763 + 110,250 - 224 = +2,013. Interpolasi: i ≈ 0,04 + 0,01 × (3,354 / 5,367) = 4,625%. Latihan: cek f(0,04625) dan persempit interval ke [4,6%, 4,7%].</p>
  <h4>Batas Cakupan</h4><p>Teori umum konvergensi metode numerik menjadi milik cabang Matematika Terapan.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi sebelum memahami fungsi =RATE() dan =IRR() di spreadsheet.</p>
  <h4>Kesalahan umum</h4><p>Melakukan ekstrapolasi di luar interval tanda berlawanan dengan tebakan yang terlalu jauh.</p>
  </details>
  <details>
  <summary><h3>D. Metode Newton-Raphson sederhana untuk akar persamaan bunga</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat konvergensi pencarian i dengan menggunakan turunan pertama f'(i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan 2-3 iterasi Newton-Raphson untuk memperoleh i dengan ketelitian 6 desimal.</p>
  <h4>Poin bahasan</h4><p>Rumus iterasi i_{k+1} = i_k - f(i_k)/f'(i_k); turunan suku pangkat (1+i)^n; pemantauan selisih |i_{k+1} - i_k|.</p>
  <h4>Definisi &amp; notasi</h4><p>i_{k+1} = i_k - f(i_k) / f'(i_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tentukan f(i) dan turunannya f'(i); (2) Pilih tebakan awal i_0 yang wajar (mis. 5%); (3) Hitung iterasi sampai |i_{k+1} - i_k| kurang dari 10^{-6}. Rujukan: Kellison (2009) §2.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan kasus Subbab 12C: f(i) = 100(1+i)^3 + 100(1+i)^2 - 224; f'(i) = 300(1+i)^2 + 200(1+i). Tebakan i_0 = 0,05: f(0,05) = 2,0125, f'(0,05) = 540,75 → i_1 = 0,05 - 2,0125/540,75 = 0,046278. Iterasi kedua menghasilkan i_2 = 0,046266 (sudah akurat 6 desimal!). Latihan: jalankan 2 iterasi Newton-Raphson untuk 50(1+i)^4 + 50(1+i)^2 = 120.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan analisis stabilitas dan multiple IRR dipelajari lebih mendalam di Buku 19-22.</p>
  <h4>Keterkaitan</h4><p>Mengupgrade akurasi metode interpolasi pada Subbab 12C.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung turunan (mis. melupakan pangkat turun ke depan atau menguranginya salah satu).</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan =RATE() dan =IRR() untuk verifikasi i tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan perhitungan manual dengan alat komputasi spreadsheet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung i untuk arus kas tunggal (=RATE) maupun arus kas multi-periode (=IRR) dan memeriksa konsistensi tanda.</p>
  <h4>Poin bahasan</h4><p>Sintaks =RATE(nper, 0, -pv, fv) untuk arus kas tunggal; =IRR(range) untuk arus kas berurutan tahunan; =XIRR(values, dates) untuk tanggal tak beraturan.</p>
  <h4>Definisi &amp; notasi</h4><p>Excel/Sheets: =RATE(n, 0, -PV, FV) dan =IRR(CF_0:CF_n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar arus kas lengkap termasuk angka 0 untuk periode tanpa aliran kas saat menggunakan =IRR; periksa jawaban terhadap hasil interpolasi/Newton-Raphson. Rujukan: Vaaler &amp; Daniel (2009) §0.3 &amp; §2.6.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus Subbab 12C (CF_0 = -100, CF_1 = -100, CF_2 = 0, CF_3 = +224): rumus =IRR({-100,-100,0,224}) menghasilkan 4,6266%. Untuk Subbab 12A: =RATE(6, 0, -50000000, 80000000) menghasilkan 8,1484%. Latihan: tuliskan vektor arus kas untuk =IRR apabila t = 2 tidak ada pembayaran.</p>
  <h4>Batas Cakupan</h4><p>Analisis kelayakan proyek NPV/IRR lanjutan berada di Buku 19-21.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum masuk ke topik bunga variabel (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Melewatkan angka 0 pada periode kosong (t = 2) di =IRR sehingga spreadsheet menggeser arus kas t = 3 menjadi t = 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Bunga majemuk variabel dan tingkat bunga rata-rata efektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kasus ketika tingkat bunga majemuk berubah dari satu periode ke periode lainnya, termasuk cara menghitung tingkat efektif rata-rata geometrik yang ekuivalen.</p>
  <details>
  <summary><h3>A. Akumulasi dan diskonto pada barisan tingkat bunga variabel i_1, i_2, ..., i_n</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan faktor pertumbuhan multi-periode ketika setiap tahun memiliki tingkat bunga efektif berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung FV dan PV dari barisan tingkat bunga variabel serta menjelaskan mengapa urutan tingkat tidak mengubah hasil akhir.</p>
  <h4>Poin bahasan</h4><p>Produk faktor (1 + i_1)(1 + i_2)...(1 + i_n); sifat komutatif perkalian; pembalikan faktor untuk nilai sekarang.</p>
  <h4>Definisi &amp; notasi</h4><p>a(n) = Π_{k=1}^n (1 + i_k); FV = PV·a(n); PV = FV / a(n).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Susun barisan tingkat efektif i_k per periode; (2) Ubah tiap i_k menjadi faktor (1 + i_k); (3) Kalikan seluruh faktor untuk akumulasi atau bagi untuk diskonto. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Modal Rp20.000.000 mengalami bunga tahunan 5%, 8%, 4%, dan 7%. FV = 20.000.000 × 1,05 × 1,08 × 1,04 × 1,07 = 20.000.000 × 1,261915 = Rp25.238.304. Urutan terbalik (7%, 4%, 8%, 5%) memberi angka identik. Latihan: hitung FV dan PV dari Rp100.000.000 untuk barisan 6%, 9%, 3%, 5%, 7%.</p>
  <h4>Batas Cakupan</h4><p>Model stokastik acak tingkat bunga (mis. Vasicek/CIR) bukan bagian buku ini.</p>
  <h4>Keterkaitan</h4><p>Meneruskan segmen diskrit pada Bab 9A ke bentuk umum per periode.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan (i_1 + i_2 + i_3 + i_4) lalu menghitung 1 + Σ i_k alih-alih mengalikan Π(1 + i_k).</p>
  </details>
  <details>
  <summary><h3>B. Menentukan tingkat bunga efektif tunggal ekuivalen (i_eq)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung satu tingkat bunga tetap yang menghasilkan saldo akhir sama dengan barisan tingkat variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan (1 + i_eq)^n = Π(1 + i_k) untuk mendapatkan rata-rata geometrik.</p>
  <h4>Poin bahasan</h4><p>Definisi kesetaraan ujung ke ujung (t = 0 ke t = n); makna i_eq sebagai tingkat efektif tahunan rata-rata; perbedaan dengan rata-rata aritmatika.</p>
  <h4>Definisi &amp; notasi</h4><p>i_{eq} = [Π_{k=1}^n (1 + i_k)]^{1/n} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan seluruh faktor (1 + i_k), ambil akar ke-n, lalu kurangi 1. Rujukan: Broverman (2017) §1.1.1; Vaaler &amp; Daniel (2009) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari kasus Subbab 13A (5%, 8%, 4%, 7%): produk faktor = 1,261915; i_eq = (1,261915)^{1/4} - 1 = 5,9882% (bandingkan rata-rata aritmatika 6,0000%). Latihan: hitung i_eq untuk barisan 10%, -5%, 8%, 12%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk arus kas tunggal di t = 0 tanpa setoran tambahan di tengah.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembahasan CAGR pada Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rata-rata aritmatika tingkat tahunan selalu menghasilkan FV yang tepat sama.</p>
  </details>
  <details>
  <summary><h3>C. Bunga variabel dengan frekuensi pemajemukan berbeda antar periode</h3></summary>
  <p><strong>Catatan:</strong> Menangani jadwal tingkat suku bunga yang berubah baik angka nominal maupun frekuensinya (m_k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatukan segmen berfrekuensi berbeda ke dalam satu persamaan akumulasi.</p>
  <h4>Poin bahasan</h4><p>Konversi tiap segmen ke faktor tahunan (1 + i_k^{(m_k)}/m_k)^{m_k t_k}; kasus campuran diskrit dan kontinu e^{δ_k t_k}.</p>
  <h4>Definisi &amp; notasi</h4><p>a(T) = Π_{k=1}^r (1 + i_k^{(m_k)}/m_k)^{m_k t_k}, dengan Σ t_k = T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung faktor pertumbuhan khusus untuk masing-masing segmen sesuai m_k dan durasi t_k; (2) Kalikan seluruh faktor segmen. Rujukan: Kellison (2009) §1.10; Vaaler &amp; Daniel (2009) §1.12.</p>
  <h4>Contoh &amp; latihan</h4><p>Investasi 1 tahun pada i^{(2)} = 6%, dilanjutkan 2 tahun pada i^{(12)} = 9%, dan 1 tahun pada δ = 8%: a(4) = (1,03)^2 × (1,0075)^{24} × e^{0,08} = 1,060900 × 1,196414 × 1,083287 = 1,374989. Tingkat efektif tahunan rata-rata = (1,374989)^{1/4} - 1 = 8,2866%. Latihan: hitung faktor akumulasi dan i_eq untuk 3 segmen berbeda pilihan Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas daya bunga kontinu berbentuk fungsi polinomial atau rasional (milik Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 4, 7, dan 13A.</p>
  <h4>Kesalahan umum</h4><p>Memakai frekuensi m_1 untuk seluruh durasi T padahal frekuensi telah berubah di segmen berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan tingkat bunga forward tersirat satu periode (f_k)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tingkat bunga implisit pada tahun ke-k dari rasio faktor akumulasi kumulatif a(k)/a(k-1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak jadwal tingkat satu tahunan tersirat dari data tingkat kumulatif spot.</p>
  <h4>Poin bahasan</h4><p>Definisi rasio pertumbuhan tahun ke-k: 1 + f_k = (1 + s_k)^k / (1 + s_{k-1})^{k-1}; interpretasi sebagai tingkat impas (breakeven) antarhorizon.</p>
  <h4>Definisi &amp; notasi</h4><p>f_k = [(1 + s_k)^k / (1 + s_{k-1})^{k-1}] - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung a(k) = (1 + s_k)^k dan a(k-1) = (1 + s_{k-1})^{k-1}; (2) Bagi a(k) dengan a(k-1); (3) Kurangi 1 untuk memperoleh f_k. Rujukan: Kellison (2009) §1.10; Broverman (2017) §1.1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tingkat efektif rata-rata 1 tahun s_1 = 5% dan 2 tahun s_2 = 6%: a(1) = 1,05; a(2) = 1,06^2 = 1,1236. Tingkat forward tahun ke-2 adalah f_2 = 1,1236/1,05 - 1 = 7,0095%. Latihan: hitung f_3 bila s_3 = 6,5% dan s_2 = 6,0%.</p>
  <h4>Batas Cakupan</h4><p>Analisis kurva imbal hasil obligasi pasar dan teori ekspektasi lengkap berada di Buku 05 dan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rasio akumulasi dengan konsep pasar suku bunga modern.</p>
  <h4>Kesalahan umum</h4><p>Menghitung f_2 sebagai s_2 - s_1 = 1% atau 2s_2 - s_1 = 7% (aproksimasi kasar, bukan nilai eksak 7,0095%).</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi skema tabungan berjenjang (step-up rate)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan produk tabungan atau deposito berjangka dengan bunga yang naik setiap tahunnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung i_eq dan FV dari produk tabungan/obligasi ritel berjenjang.</p>
  <h4>Poin bahasan</h4><p>Identifikasi kupon/bunga tahun 1, 2, ..., n yang naik bertahap; uji daya tarik terhadap deposito tetap; perhitungan saldo tahun demi tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>A(n) = K·Π_{k=1}^n (1 + r_k); i_{eq} = [A(n)/K]^{1/n} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tahunan dari t = 0 sampai t = n, kalikan saldo tiap tahun dengan (1 + r_k), lalu hitung i_eq untuk membandingkan dengan produk bunga tetap. Rujukan: Broverman (2017) §1.1.5; Vaaler &amp; Daniel (2009) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk step-up 4 tahun: tahun 1 = 4%, tahun 2 = 5%, tahun 3 = 6%, tahun 4 = 8%. Faktor akhir = 1,04 × 1,05 × 1,06 × 1,08 = 1,250122; i_eq = 5,7397%. Bila produk bunga tetap menawarkan 5,80%, produk bunga tetap lebih menguntungkan. Latihan: bandingkan produk step-up 5 tahun (3%, 4%, 5%, 6%, 9%) terhadap bunga tetap 5,3%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup opsi pelunasan dipercepat (callable step-up notes).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dengan aplikasi ritel yang mudah dikenali pembaca.</p>
  <h4>Kesalahan umum</h4><p>Terpikat angka tahun terakhir (mis. 8% atau 9%) dan mengira itulah rata-rata imbal hasil sepanjang masa simpan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Konversi tingkat bunga pada arus kas berfrekuensi berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyelarasan frekuensi tingkat bunga (mis. bunga nominal semesteran) dengan frekuensi arus kas (mis. bulanan atau triwulanan) sebagai persiapan memasuki anuitas di Buku 06-08.</p>
  <details>
  <summary><h3>A. Prinsip keselarasan frekuensi antara i dan periode arus kas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan aturan emas: periode tingkat bunga wajib tepat sama dengan periode jarak antararus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali ketidaksesuaian frekuensi dan memilih apakah mengonversi tingkat ke periode arus kas atau sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Diagnosis ketidakcocokan (mis. arus kas triwulanan dengan i^{(2)}, arus kas bulanan dengan i^{(1)}); pilihan konversi yang paling efisien; pencegahan galat faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>j_{kas} = (1 + i^{(m)}/m)^{m/p} - 1, dengan p = frekuensi arus kas per tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Tentukan p (banyaknya arus kas per tahun); (2) Tentukan m dari kutipan tingkat bunga; (3) Hitung tingkat efektif per periode arus kas j_{kas} = (1 + i^{(m)}/m)^{m/p} - 1. Rujukan: Vaaler &amp; Daniel (2009) §4.2-4.3; Kellison (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga arus kas terjadi setiap 3 bulan (p = 4) sementara bunga dikutip i^{(2)} = 8% (m = 2). Tingkat efektif per triwulan: j_{kas} = (1 + 0,04)^{2/4} - 1 = (1,04)^{0,5} - 1 = 1,9804%. Kini tiap pergeseran 3 bulan cukup dikali (1,019804). Latihan: hitung j_{kas} bulanan (p = 12) dari i^{(2)} = 9%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus tertutup anuitas umum a_{\overline{n}|}^{(p)} (milik Buku 06-08).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung rumus konversi Bab 5 untuk persiapan arus kas majemuk multipel.</p>
  <h4>Kesalahan umum</h4><p>Membagi i^{(2)} = 8% langsung dengan 4 menjadi 2% per triwulan (padahal harusnya 1,9804%).</p>
  </details>
  <details>
  <summary><h3>B. Menyelaraskan arus kas tahunan dengan bunga bulanan/harian</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus arus kas berjarak 1 tahun penuh sementara bunga dimajemukkan bulanan atau harian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menghitung i efektif tahunan untuk digunakan pada tiap loncatan satu tahun.</p>
  <h4>Poin bahasan</h4><p>Konversi i^{(12)} atau i^{(365)} menjadi i efektif tahunan; pemindahan arus kas t = 0, 1, 2, 3 menggunakan faktor (1 + i)^t.</p>
  <h4>Definisi &amp; notasi</h4><p>i = (1 + i^{(m)}/m)^m - 1; PV = Σ CF_t·(1 + i)^{-t}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi satu kali ke i tahunan tanpa membulatkan antara, lalu diskontokan semua arus kas tahunan dengan (1 + i)^{-t}. Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Arus kas Rp10.000.000 di t=1 dan Rp15.000.000 di t=2 dengan i^{(12)} = 12% → i = (1,01)^{12} - 1 = 12,6825%. PV = 10.000.000/1,126825 + 15.000.000/1,126825^2 = 8.874.492 + 11.813.492 = Rp20.687.984. Latihan: hitung PV untuk arus kas Rp5 jt (t=1), Rp8 jt (t=3) pada i^{(365)} = 6%.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk arus kas diskrit terbatas (bukan seri anuitas panjang).</p>
  <h4>Keterkaitan</h4><p>Meneruskan metode Subbab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mendiskontokan arus kas t = 2 dengan (1 + 0,12)^{-2} tanpa memperhitungkan pemajemukan bulanan.</p>
  </details>
  <details>
  <summary><h3>C. Menyelaraskan arus kas bulanan dengan bunga semesteran atau tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tingkat efektif bulanan j_{12} untuk menilai serangkaian pembayaran setiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi i^{(1)} atau i^{(2)} menjadi j_{12} dengan ketelitian 6 desimal.</p>
  <h4>Poin bahasan</h4><p>Kasus KPR dan obligasi: obligasi kupon semesteran (i^{(2)}) dikonversi ke biaya bulanan (j_{12}); kasus deposito tahunan dikonversi ke bunga bulanan.</p>
  <h4>Definisi &amp; notasi</h4><p>j_{12} = (1 + i^{(2)}/2)^{1/6} - 1; j_{12} = (1 + i)^{1/12} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Hitung faktor pertumbuhan 1 tahun atau 6 bulan; (2) Ambil akar ke-12 (atau ke-6); (3) Kurangi 1 dan simpan minimal 6 angka di belakang koma. Rujukan: Kellison (2009) §4.3; Broverman (2017) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah cicilan bulanan mengacu pada bunga efektif tahunan i = 10%. Maka j_{12} = (1,10)^{1/12} - 1 = 0,007974 (0,7974% per bulan). Jika mengacu pada i^{(2)} = 10%, maka j_{12} = (1,05)^{1/6} - 1 = 0,008165 (0,8165% per bulan). Latihan: hitung j_{12} dari i = 12% dan bandingkan terhadap 1% per bulan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun tabel amortisasi KPR penuh (milik Buku 10-13).</p>
  <h4>Keterkaitan</h4><p>Contoh paling sering muncul dalam pembiayaan konsumen dan hipotek.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 12% efektif tahunan sama dengan 1% per bulan (padahal 1% per bulan memberi EAR 12,6825%).</p>
  </details>
  <details>
  <summary><h3>D. Arus kas dengan jarak tidak seragam (per bulan ke-2, ke-5, ke-11)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan laju per bulan atau per hari sebagai satuan dasar untuk menggeser arus kas yang tidak teratur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung PV/FV dari himpunan arus kas tak beraturan menggunakan pangkat eksak sesuai jarak waktu.</p>
  <h4>Poin bahasan</h4><p>Pemilihan satuan waktu terkecil (bulan atau hari) sebagai basis eksponen; pemakaian fungsi =XNPV() pada spreadsheet sebagai pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>PV = Σ CF_k · (1 + j_{dasar})^{-t_k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah seluruh tanggal ke offset waktu t_k dalam satuan dasar yang sama dengan j_{dasar}, lalu jumlahkan seluruh CF_k(1 + j_{dasar})^{-t_k}. Rujukan: Vaaler &amp; Daniel (2009) §2.3; Broverman (2017) §1.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i^{(4)} = 8% (j_4 = 2%/triwulan): arus kas Rp10 jt di bulan ke-2 (t = 2/3 triwulan) dan Rp15 jt di bulan ke-7 (t = 7/3 triwulan). PV = 10.000.000(1,02)^{-2/3} + 15.000.000(1,02)^{-7/3} = 9.868.867 + 14.324.496 = Rp24.191.527. Latihan: hitung PV dengan satuan dasar bulan menggunakan j_{12} = (1,02)^{1/3} - 1 dan pastikan hasilnya sama.</p>
  <h4>Batas Cakupan</h4><p>Penilaian proyek modal penuh dengan IRR/NPV berada di Buku 19-21.</p>
  <h4>Keterkaitan</h4><p>Menguji ketepatan konversi pangkat pecahan pada kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan offset waktu 2/3 triwulan menjadi 0,67 atau 1 triwulan penuh.</p>
  </details>
  <details>
  <summary><h3>E. Tabel referensi cepat keselarasan m vs p</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan satu halaman untuk memilih eksponen m/p pada kombinasi frekuensi paling lazim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melihat rasio m/p dan memilih rumus konversi yang tepat dalam hitungan detik.</p>
  <h4>Poin bahasan</h4><p>Matriks m ∈ {1, 2, 4, 12, 365} terhadap p ∈ {1, 2, 4, 12, 52}; verifikasi nilai numerik sampel untuk i^{(1)} = 10%.</p>
  <h4>Definisi &amp; notasi</h4><p>j_p = (1 + i^{(m)}/m)^{m/p} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca baris frekuensi bunga m, tarik ke kolom frekuensi kas p, gunakan eksponen m/p. Rujukan: Kellison (2009) §1.8; Vaaler &amp; Daniel (2009) §4.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 2 (semesteran) ke p = 4 (triwulanan): eksponen m/p = 1/2. Untuk m = 12 (bulanan) ke p = 4 (triwulanan): eksponen m/p = 3. Pada i^{(12)} = 12% (j_{12} = 1%), j_4 = (1,01)^3 - 1 = 3,0301%. Latihan: lengkapi baris m = 4 untuk p = 1, 2, 4, 12 pada i^{(4)} = 8%.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup konversi d^{(m)} (Buku 04).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum masuk ke aplikasi industri perbankan &amp; regulasi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Terbalik menulis eksponen menjadi p/m alih-alih m/p.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Standar kutipan suku bunga pasar: APR, EAR, APY, dan BEY</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas terminologi kutipan suku bunga resmi yang dipakai bank, penerbit kartu kredit, dan pasar obligasi agar pembaca mampu menerjemahkannya ke dalam rumus buku.</p>
  <details>
  <summary><h3>A. APR (Annual Percentage Rate) vs EAR (Effective Annual Rate)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua lembaga dapat mengutip APR yang berbeda namun memiliki biaya riil sama, atau sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi APR menjadi EAR dan menjelaskan perbedaan definisi APR di kontrak ritel vs biaya efektif.</p>
  <h4>Poin bahasan</h4><p>Definisi APR sebagai tingkat nominal tahunan (= i^{(m)}) tanpa efek pemajemukan intratahun; definisi EAR sebagai bunga majemuk setahun penuh (= i); perbedaan regulasi transparansi antar yurisdiksi.</p>
  <h4>Definisi &amp; notasi</h4><p>EAR = (1 + APR/m)^m - 1; APR = m[(1 + EAR)^{1/m} - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi frekuensi m (umumnya bulanan atau harian untuk pinjaman ritel), lalu gunakan rumus EAR untuk menilai biaya bunga sebenarnya. Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §1.16.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu kredit A mengutip APR 18% bulanan → EAR = (1,015)^{12} - 1 = 19,5618%. Kartu kredit B mengutip APR 17,9% harian → EAR = (1 + 0,179/365)^{365} - 1 = 19,5968%. Meskipun APR B lebih rendah 10 bps, EAR B sedikit lebih mahal! Latihan: bandingkan APR 12% bulanan vs APR 11,95% harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan APR yang memasukkan biaya administrasi atau provisi secara hukum negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi brosur produk pada Bab 4F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap APR dan EAR identik sehingga langsung membandingkan APR antar produk berfrekuensi berbeda.</p>
  </details>
  <details>
  <summary><h3>B. APY (Annual Percentage Yield) pada produk simpanan</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti APY sebagai imbal hasil efektif tahunan yang telah memperhitungkan pemajemukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah angka APY yang diiklankan konsisten dengan bunga nominal dan frekuensi yang tertulis.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan APY ≡ EAR pada produk deposito dan tabungan; konversi balik dari APY ke suku bunga nominal harian/bulanan; alasan regulator mewajibkan pengungkapan APY.</p>
  <h4>Definisi &amp; notasi</h4><p>APY = (1 + r/m)^m - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) Baca r (nominal) dan m (frekuensi kapitalisasi); (2) Hitung APY = (1 + r/m)^m - 1; (3) Cocokkan dengan klaim promosi bank. Rujukan: Vaaler &amp; Daniel (2009) §1.16; Broverman (2017) §1.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Bank digital mengiklankan deposito 'bunga 5% p.a. dibayarkan dan dimajemukkan harian'. APY = (1 + 0,05/365)^{365} - 1 = 5,1267%. Bila bank hanya membayar bunga saat jatuh tempo 1 tahun tanpa kapitalisasi harian, imbal hasil sebenarnya hanya 5,0000%. Latihan: cari suku bunga nominal bulanan yang menghasilkan APY 6,00%.</p>
  <h4>Batas Cakupan</h4><p>APY tidak memperhitungkan pajak penghasilan bunga atau biaya penutupan rekening.</p>
  <h4>Keterkaitan</h4><p>Pasangan dari konsep APR pada Subbab 15A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan bunga dibayar bulanan (ditransfer ke rekening lain tanpa bunga) dengan bunga dimajemukkan bulanan.</p>
  </details>
  <details>
  <summary><h3>C. Bond Equivalent Yield (BEY) dan konvensi semesteran i^{(2)}</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi kuotasi imbal hasil obligasi semesteran ke tingkat efektif tahunan maupun bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah BEY menjadi EAR dan sebaliknya untuk membandingkan obligasi terhadap deposito.</p>
  <h4>Poin bahasan</h4><p>Definisi BEY sebagai tingkat nominal konversibel semesteran (i^{(2)} = 2·y_{semi}); hubungan EAR = (1 + BEY/2)^2 - 1; alasan historis kupon obligasi dibayar dua kali setahun.</p>
  <h4>Definisi &amp; notasi</h4><p>EAR = (1 + BEY/2)^2 - 1; BEY = 2[(1 + EAR)^{1/2} - 1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi BEY dengan 2 untuk memperoleh imbal hasil efektif semesteran, lalu kuadratkan (1 + BEY/2)^2 - 1 untuk ke EAR. Rujukan: Broverman (2017) §1.3; Kellison (2009) §1.8.</p>
  <h4>Contoh &amp; latihan</h4><p>Obligasi negara memiliki imbal hasil (BEY) 7,00%. Imbal hasil efektif tahunannya EAR = (1 + 0,035)^2 - 1 = 7,1225%. Agar deposito bulanan kompetitif, bunga nominalnya harus i^{(12)} = 12[(1,071225)^{1/12} - 1] = 6,9000%. Latihan: ubah BEY 6,40% menjadi EAR dan i^{(12)}.</p>
  <h4>Batas Cakupan</h4><p>Penilaian harga bersih/kotor obligasi dan accrued interest dibahas lengkap di Buku 14-18.</p>
  <h4>Keterkaitan</h4><p>Menjembatani dasar konversi Buku 03 ke rumpun instrumen pendapatan tetap.</p>
  <h4>Kesalahan umum</h4><p>Mengira yield obligasi 7,00% semesteran tepat sama dengan deposito 7,00% efektif tahunan.</p>
  </details>
  <details>
  <summary><h3>D. Bunga efektif vs bunga flat pada kredit konsumsi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan selisih drastis antara bunga flat (basis pokok awal) dan bunga majemuk/efektif tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan kutipan bunga flat vs efektif dan memahami mengapa bunga efektif jauh lebih tinggi dari bunga flat.</p>
  <h4>Poin bahasan</h4><p>Mekanisme bunga flat yang tidak mengurangi dasar hitung saat pokok menyusut; rasio aproksimasi i_{efektif} ≈ 2·i_{flat} untuk pinjaman cicilan tetap (konteks konseptual); kehati-hatian konsumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Bunga flat bulanan f = I_{total} / (n·K); perkiraan kasar i_{eff} ≈ [2n/(n+1)]·f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membandingkan langsung bunga flat 1%/bulan dengan bunga efektif 1%/bulan. Identifikasi apakah bunga dihitung dari pokok awal (flat) atau sisa pokok (efektif/anuitas). Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §1.16.</p>
  <h4>Contoh &amp; latihan</h4><p>Pinjaman Rp12.000.000 dicicil 12 bulan dengan 'bunga flat 1% per bulan' → bunga per bulan Rp120.000, cicilan total Rp1.120.000/bulan. Tingkat efektif bulanan aktual (IRR dari {-12 jt, +1,12 jt×12}) adalah 1,788%/bulan atau EAR = 23,70%! Latihan: gunakan aturan aproksimasi [2n/(n+1)]·f untuk n = 12 dan f = 1% lalu bandingkan dengan 1,788%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tabel angsuran dan amortisasi rinci menjadi milik Buku 10-13.</p>
  <h4>Keterkaitan</h4><p>Penerapan penting literasi finansial agar tidak tertipu kutipan nominal.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan bunga flat 1%/bulan dengan 12 dan menyimpulkan biaya pinjaman hanya 12% per tahun.</p>
  </details>
  <details>
  <summary><h3>E. Membangun kamus terjemahan istilah kutipan bunga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum berbagai istilah pasar (p.a., nominal, efektif, APR, APY, EAR, BEY, kontinu) ke notasi buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan istilah pemasaran maupun teknis keuangan ke satu notasi standar {i, i^{(m)}, j_m, δ}.</p>
  <h4>Poin bahasan</h4><p>Tabel pemetaan 4 kolom (Istilah pasar, Notasi matematis, Frekuensi standar m, Contoh interpretasi); catatan verifikasi dokumen kontrak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan: EAR/APY ↔ i; APR/BEY ↔ i^{(m)}; monthly effective ↔ j_{12}; continuously compounded ↔ δ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap menemui istilah suku bunga baru, tanyakan tiga hal: (1) jangka waktu kutipan, (2) frekuensi kapitalisasi, (3) dasar perhitungan pokok. Rujukan: Kellison (2009) §1.8; Vaaler &amp; Daniel (2009) §1.16.</p>
  <h4>Contoh &amp; latihan</h4><p>Istilah '6% p.a. compounded semi-annually' dipetakan ke i^{(2)} = 0,06 (j_2 = 0,03, EAR = 6,09%). Istilah '5,5% continuously compounded' dipetakan ke δ = 0,055 (EAR = 5,6541%). Latihan: petakan 5 brosur/kutipan suku bunga yang umum Anda temui ke notasi standar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas terminologi pasar derivatif atau swap (Buku 25-30).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum memasuki pembahasan presisi numerik &amp; studi kasus terpadu di Bab 16-18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan istilah 'p.a.' selalu berarti efektif tahunan padahal sering kali hanya nominal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Studi kasus terpadu: perencanaan dana dan restrukturisasi tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh teknik bunga majemuk, konversi tingkat, waktu pecahan, dan persamaan nilai dalam satu rangkaian studi kasus komprehensif.</p>
  <details>
  <summary><h3>A. Studi kasus 1: pemilihan instrumen deposito lintas frekuensi dan pajak</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan audit lengkap atas tiga tawaran deposito berbeda dengan durasi 18 bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel komparasi FV kotor, pajak, FV bersih, dan EAR bersih untuk menentukan pilihan optimal.</p>
  <h4>Poin bahasan</h4><p>Konversi nominal ke periodik; aplikasi pajak final saat kapitalisasi; pembandingan saldo akhir 18 bulan pada pokok Rp500.000.000.</p>
  <h4>Definisi &amp; notasi</h4><p>FV_{net} = K·[1 + (1 - p)·i^{(m)}/m]^{m·1,5}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tingkat bersih per subperiode tiap tawaran, akumulasikan selama 1,5 tahun, lalu pilih saldo akhir tertinggi. Rujukan: Broverman (2017) §1.3; Vaaler &amp; Daniel (2009) §1.16.</p>
  <h4>Contoh &amp; latihan</h4><p>K = Rp500.000.000, t = 1,5 tahun, pajak p = 20%. Bank A: i^{(12)} = 6,0% → j_{net} = 0,4%/bln, N = 18 → FV_{net} = Rp537.250.508. Bank B: i^{(4)} = 6,1% → j_{net} = 1,22%/triwulan, N = 6 → FV_{net} = Rp537.734.625. Bank C: i^{(2)} = 6,2% → j_{net} = 2,48%/semester, N = 3 → FV_{net} = Rp538.130.186. Pemenang: Bank C. Latihan: ulangi jika pajak p = 10%.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan risiko penjaminan simpanan (LPS) atau biaya penalti pencairan.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 4, 5, dan 6 dalam satu kasus terhitung penuh.</p>
  <h4>Kesalahan umum</h4><p>Menghitung FV kotor terlebih dahulu lalu memotong 20% dari total bunga di akhir untuk deposito yang memotong pajak tiap bulan.</p>
  </details>
  <details>
  <summary><h3>B. Studi kasus 2: konsolidasi tiga kewajiban ke dua tanggal bayar</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan nilai untuk merestrukturisasi utang usaha menjadi jadwal pembayaran yang disepakati bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan besar dua pembayaran sama besar maupun proporsional pada kesepakatan bunga i^{(4)}.</p>
  <h4>Poin bahasan</h4><p>Pemetaan tiga tanggal jatuh tempo berbeda; penyelarasan frekuensi i^{(4)} ke triwulan; verifikasi hasil memakai dua tanggal fokus berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Σ K_j·(1 + j_4)^{-t_j} = X·[(1 + j_4)^{-r_1} + (1 + j_4)^{-r_2}].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung PV seluruh kewajiban di t = 0 dengan basis triwulan, lalu bagi dengan jumlah faktor diskonto pembayaran pengganti. Rujukan: Kellison (2009) §2.5; Vaaler &amp; Daniel (2009) §2.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Utang: Rp40 jt (bln 6), Rp60 jt (bln 12), Rp80 jt (bln 24), bunga i^{(4)} = 8% (j_4 = 2%/triwulan). PV di t=0: 40(1,02)^{-2} + 60(1,02)^{-4} + 80(1,02)^{-8} = 38.446.751 + 55.430.725 + 68.279.230 = Rp162.156.707. Dilunasi dengan X di bln 9 (q=3) dan X di bln 18 (q=6): koef = 1,02^{-3} + 1,02^{-6} = 0,942322 + 0,887971 = 1,830294 → X = Rp88.596.002. Latihan: cek ulang memakai tanggal fokus bulan ke-18.</p>
  <h4>Batas Cakupan</h4><p>Restrukturisasi dengan cicilan bulanan panjang (amortisasi) menjadi milik Buku 10-13.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 5, 10, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan eksponen bulan (6, 12, 24) langsung ke faktor triwulanan 1,02.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus 3: perbandingan target dana dengan setoran bertahap vs tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kebutuhan modal awal apabila dana diinvestasikan pada tiga skenario tingkat bunga berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu pencapaian target (Bab 11) dan tingkat bunga minimal yang diperlukan (Bab 12).</p>
  <h4>Poin bahasan</h4><p>Skenario konservatif (i=5%), moderat (i=7%), agresif (i=9%); perhitungan t untuk mencapai Rp1 miliar dari Rp400 juta; perhitungan i minimum untuk horizon 8 tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>t = ln(FV/PV)/ln(1+i); i_{min} = (FV/PV)^{1/8} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat matriks 2 arah yang memperlihatkan hubungan trade-off antara waktu tunggu dan tingkat imbal hasil yang ditargetkan. Rujukan: Broverman (2017) §1.2; Kellison (2009) §2.6-2.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Rp400 jt ke Rp1 miliar (rasio 2,5×): pada i = 5% perlu 18,78 tahun; i = 7% perlu 13,55 tahun; i = 9% perlu 10,63 tahun. Jika harus tercapai dalam tepat 8 tahun, tingkat efektif minimal yang diperlukan adalah i_{min} = (2,5)^{1/8} - 1 = 12,135% per tahun. Latihan: hitung i_{min} bila modal awal ditingkatkan menjadi Rp500 jt.</p>
  <h4>Batas Cakupan</h4><p>Belum mempertimbangkan risiko volatilitas atau inflasi (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 3, 11, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika tingkat bunga naik dua kali lipat dari 5% ke 10%, waktu pencapaian target tepat berkurang setengahnya.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus 4: analisis efek periode pecahan teoretis vs praktis pada kontrak besar</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih rupiah antara dua klausul kontrak yang berbeda pada transaksi korporasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir risiko sengketa nilai kontrak akibat ambiguitas metode periode pecahan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan eksak vs praktis pada pokok Rp10 miliar untuk durasi 3 tahun 184 hari (Actual/365); usulan klausul kontrak yang tegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih = K(1+i)^n·[(1 + f·i) - (1 + i)^f].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung keduanya hingga rupiah penuh dan cantumkan selisih nominal sebagai alasan pentingnya spesifikasi metode di perjanjian. Rujukan: Kellison (2009) §1.5; Broverman (2017) §1.1.4.</p>
  <h4>Contoh &amp; latihan</h4><p>K = Rp10.000.000.000, i = 9% efektif tahunan, t = 3 + 184/365 = 3,504110 tahun. Metode teoretis = 10.000.000.000 × (1,09)^{3,504110} = Rp13.525.288.897. Metode praktis = 10.000.000.000 × (1,09)^3 × (1 + 0,504110 × 0,09) = Rp13.537.842.883. Selisih = Rp12.553.986! Latihan: hitung selisih pada i = 6%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek hukum litigasi kontrak.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 2 ke dalam skala transaksi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan metode teoretis vs praktis hanya sepele dan dapat diabaikan pada pokok miliaran rupiah.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus 5: audit portofolio bertingkat dengan bunga variabel dan forward rate</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan data imbal hasil tahunan historis untuk mencari CAGR dan tingkat forward tersirat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai kinerja historis 4 tahun dan mengevaluasi klaim pemasaran berbasis rata-rata aritmatika.</p>
  <h4>Poin bahasan</h4><p>Analisis data return +12%, -4%, +9%, +6%; perhitungan CAGR sebenarnya; perbandingan terhadap deposito tetap 5,5%.</p>
  <h4>Definisi &amp; notasi</h4><p>CAGR = [Π(1 + r_k)]^{1/4} - 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai akhir indeks 100 setelah 4 tahun, tarik akar ke-4 untuk CAGR, lalu bandingkan dengan tolok ukur tetap. Rujukan: Broverman (2017) §1.1.1; Vaaler &amp; Daniel (2009) §2.4.</p>
  <h4>Contoh &amp; latihan</h4><p>Indeks 100 × 1,12 × 0,96 × 1,09 × 1,06 = 124,2286. CAGR = (124,2286/100)^{1/4} - 1 = 5,5736%. Rata-rata aritmatika = (12 - 4 + 9 + 6)/4 = 5,7500% (tampak lebih tinggi 17,67 bps dari realitas). Dibanding deposito 5,5%, keunggulan riil hanya 7,33 bps/tahun. Latihan: ulangi jika tahun ke-2 turun -10%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas risiko Sharpe ratio atau kovarians.</p>
  <h4>Keterkaitan</h4><p>Integrasi Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan rata-rata aritmatika 5,75% langsung terhadap APY deposito 5,50%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kesalahan umum, jebakan soal, dan daftar periksa validasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola kekeliruan paling sering terjadi pada perhitungan bunga majemuk dan konversi tingkat bunga beserta metode audit mandiri.</p>
  <details>
  <summary><h3>A. Jebakan frekuensi pemajemukan dan satuan waktu</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi dan mengoreksi kesalahan pencampuran tahun, bulan, triwulan, dan hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi ketidakcocokan satuan waktu sebelum mulai menekan tombol kalkulator.</p>
  <h4>Poin bahasan</h4><p>Audit keselarasan pasangan (rate, nper); contoh salah klasik (i^{(12)} dipangkatkan t tahun, atau j_{12} dibagi 12 lagi).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan uji: unit(rate) ≡ unit(nper)^{-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan satuan eksplisit di sebelah setiap angka sebelum menghitung (mis. '0,01 / bulan' dan '36 bulan'). Rujukan: Kellison (2009) §2.3; Vaaler &amp; Daniel (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal menyebut '8% konversibel triwulanan selama 5 tahun'. Salah: 1,08^5 atau 1,02^5. Benar: j = 0,08/4 = 0,02 per triwulan dan N = 5×4 = 20 triwulan → (1,02)^{20}. Latihan: perbaiki tiga ekspresi rumus salah yang mencampur basis tahun dan bulan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan kesalahan teknis Buku 03.</p>
  <h4>Keterkaitan</h4><p>Merangkum peringatan kesalahan umum dari Bab 1-14.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hafalan tombol tanpa mengecek satuan waktu masing-masing variabel.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan rata-rata aritmatika vs geometrik pada tingkat bunga</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kebiasaan menjumlahkan atau merata-ratakan tingkat bunga secara linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki perhitungan tingkat gabungan multi-periode atau multi-promo menggunakan perkalian faktor.</p>
  <h4>Poin bahasan</h4><p>Contoh kegagalan rata-rata aritmatika pada skema promo, step-up rate, dan volatilitas return; bukti AM-GM.</p>
  <h4>Definisi &amp; notasi</h4><p>Benar: (1+r_1)(1+r_2); Salah: 1 + r_1 + r_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali menggabungkan dua tingkat pertumbuhan berurutan, selalu konversikan ke faktor pertumbuhan (1 + r) terlebih dahulu. Rujukan: Broverman (2017) §1.1.1; Kellison (2009) §1.10.</p>
  <h4>Contoh &amp; latihan</h4><p>Naik 10% di tahun 1 lalu turun 10% di tahun 2 tidak kembali ke 100%, melainkan 100 × 1,10 × 0,90 = 99 (rugi bersih 1%). Latihan: tunjukkan kesalahan bila pertumbuhan 4% selama 2 tahun dilanjutkan 6% selama 2 tahun dirata-ratakan langsung menjadi 5%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas indeks harga konsumen (Buku 05).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6D, 12B, dan 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengira efek naik-turun persentase yang sama besar selalu saling meniadakan.</p>
  </details>
  <details>
  <summary><h3>C. Jebakan pembulatan antara dan ketaksamaan sanity-check</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas minimal angka bermakna selama perhitungan berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kapan selisih jawaban disebabkan oleh pembulatan dini vs kesalahan rumus.</p>
  <h4>Poin bahasan</h4><p>Perbandingan pembulatan 2, 4, 6, dan penuh (unrounded); pemeriksaan urutan ketaksamaan δ &lt; i^{(12)} &lt; i^{(4)} &lt; i^{(2)} &lt; i.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar antara: ≥ 6 angka desimal pada faktor maupun tingkat periodik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan variabel antara di memori atau sel spreadsheet; lakukan pengecekan arah ketaksamaan setelah setiap konversi. Rujukan: Kellison (2009) §2.2; Vaaler &amp; Daniel (2009) §0.3.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung (1 + 0,07/12)^{120} - 1: memakai 0,005833333 memberi 2,009661 (FV Rp100 jt = Rp200.966.138); membulatkan ke 0,0058 memberi 2,001685 (FV Rp100 jt = Rp200.168.509, meleset Rp797.629!). Latihan: ukur galat serupa untuk i^{(12)} = 11% selama 15 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis galat floating-point tingkat perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin presisi Bab 2E dan Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menulis ulang angka perantara yang telah dibulatkan ke dalam baris rumus berikutnya.</p>
  </details>
  <details>
  <summary><h3>D. Jebakan persamaan nilai: salah tanda eksponen dan tanggal fokus campuran</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kesalahan pergeseran arus kas mundur/maju pada garis waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit persamaan nilai untuk memastikan seluruh suku sudah tepat berada pada satu tanggal fokus t_f.</p>
  <h4>Poin bahasan</h4><p>Cek tanda eksponen (t_f - s_j); cek arah logika (nilai mundur harus lebih kecil, nilai maju harus lebih besar); verifikasi dengan dua tanggal fokus.</p>
  <h4>Definisi &amp; notasi</h4><p>Maju: (t_f - s_j) &gt; 0; Mundur: (t_f - s_j) &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label t_f secara mencolok di atas garis waktu, lalu tandai tiap panah dengan '+' (maju) atau '-' (mundur) beserta selisih periodenya. Rujukan: Kellison (2009) §2.5; Vaaler &amp; Daniel (2009) §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Kewajiban di t = 5 digeser ke tanggal fokus t = 2: eksponen harus 2 - 5 = -3 (bukan +3). Pada i = 8%, nilainya mengecil menjadi 0,7938× nominal, bukan membesar menjadi 1,2597×. Latihan: audit sebuah persamaan nilai berempat suku dan temukan dua kesalahan tanda eksponen.</p>
  <h4>Batas Cakupan</h4><p>Persamaan nilai khusus bunga sederhana berada di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Memastikan keandalan teknik Bab 10 sebelum beralih ke Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memindahkan salah satu arus kas (mis. pembayaran di t = 0) ketika tanggal fokus dipilih bukan di t = 0.</p>
  </details>
  <details>
  <summary><h3>E. Protokol audit 7 langkah sebelum memfinalkan jawaban</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa final untuk ujian, laporan analisis, maupun verifikasi kontrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan audit mandiri lengkap dalam kurang dari 2 menit per kasus.</p>
  <h4>Poin bahasan</h4><p>7 langkah: (1) garis waktu, (2) identifikasi tipe bunga, (3) keselarasan satuan &amp; frekuensi, (4) konvensi pecahan, (5) ketiadaan pembulatan dini, (6) cek ketaksamaan/batas, (7) cek balik ke nilai awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist biner 7 poin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib dijalankan berurutan pada setiap studi kasus dan soal evaluasi akhir buku. Rujukan: Broverman (2017) §1.1-1.4; Kellison (2009) §1.11 &amp; §2.2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perhitungan i dari PV = 10 jt ke FV = 15 jt dalam 5 tahun: cek balik 10 jt × (1 + 0,084472)^5 = Rp15.000.000. Lolos. Latihan: terapkan 7 langkah audit pada salah satu hasil latihan Anda dari Bab 9 atau 10.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti audit hukum atau akuntansi profesional.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum rangkuman sintesis dan transisi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin hasil akhir tanpa pernah melakukan langkah cek balik (reverse check).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Ringkasan formula, evaluasi akhir, dan transisi ke Buku 04-08</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menghimpun seluruh rumus inti Buku 03 ke dalam satu lembar rujukan cepat, menyajikan evaluasi komprehensif lintas bab, serta memetakan jembatan menuju buku berikutnya.</p>
  <details>
  <summary><h3>A. Lembar rujukan cepat seluruh rumus bunga majemuk dan konversi</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua identitas pokok Buku 03 dalam satu daftar terstruktur dan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan dan memilih rumus yang tepat secara cepat berdasarkan variabel diketahui dan ditanyakan.</p>
  <h4>Poin bahasan</h4><p>Kelompok rumus: (1) FV/PV/v, (2) waktu pecahan teoretis &amp; praktis, (3) nominal-efektif-kontinu (i, i^{(m)}, δ), (4) waktu t &amp; Aturan 72/69,3, (5) CAGR &amp; forward rate, (6) persamaan nilai.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel referensi 6 kategori formula tanpa simbol asing yang belum didefinisikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lembar ini sebagai indeks pendamping saat menyelesaikan soal evaluasi akhir di Subbab 18B-18C. Rujukan: Kellison (2009) §1.11; Broverman (2017) §1.5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kategori 3: 1 + i = (1 + i^{(m)}/m)^m = e^δ; i^{(p)} = p[(1 + i^{(m)}/m)^{m/p} - 1]. Latihan: tutupi kolom rumus dan tuliskan ulang keenam kategori dari ingatan, lalu periksa akurasinya.</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan simbol tingkat diskonto d dan d^{(m)} (diperkenalkan di Buku 04).</p>
  <h4>Keterkaitan</h4><p>Sintesis menyeluruh Bab 1-17.</p>
  <h4>Kesalahan umum</h4><p>Menghafal rumus tanpa memahami domain waktu t dan frekuensi m yang mendasarinya.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi komprehensif bagian 1: konversi tingkat dan perbandingan produk</h3></summary>
  <p><strong>Catatan:</strong> Menguji penguasaan konversi silang i ↔ i^{(m)} ↔ δ serta pengambilan keputusan EAR/APY/BEY.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan paket soal analitis konversi lintas frekuensi dengan galat &lt; 10^{-5}.</p>
  <h4>Poin bahasan</h4><p>5 soal berjenjang dari konversi dasar, perbandingan deposito berpajak, hingga evaluasi promo bertingkat dan kupon obligasi BEY.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci verifikasi: cek balik bolak-balik dan cek ketaksamaan urutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerjakan seluruh soal secara mandiri tanpa melihat catatan antara, lalu validasi dengan =EFFECT() dan =NOMINAL(). Rujukan: Vaaler &amp; Daniel (2009) §1.17; Kellison (2009) §1.11.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal evaluasi: urutkan dari imbal hasil tertinggi ke terendah: (a) i = 8,20%, (b) i^{(2)} = 8,05%, (c) i^{(4)} = 7,95%, (d) i^{(12)} = 7,90%, (e) δ = 7,85%. Jawaban EAR: (a) 8,2000%, (b) 8,2120%, (c) 8,1902%, (d) 8,1924%, (e) 8,1663%. Pemenang: (b). Latihan: selesaikan 4 soal perbandingan tambahan dengan menambahkan pajak 15%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup bunga majemuk murni (bukan diskonto bank).</p>
  <h4>Keterkaitan</h4><p>Mengukur kesiapan pembaca sebelum lanjut ke evaluasi bagian 2.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan angka nominal mentah tanpa mengonversi semua pilihan ke EAR.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi komprehensif bagian 2: persamaan nilai, waktu, dan CAGR</h3></summary>
  <p><strong>Catatan:</strong> Menguji integrasi logaritma, akar ke-n, Newton-Raphson, dan persamaan nilai multi-arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal terpadu bertipe ujian aktuaria dasar secara lengkap dan terstruktur.</p>
  <h4>Poin bahasan</h4><p>Perhitungan konsolidasi utang, waktu ekuivalen, waktu kelipatan, bunga variabel, dan pencarian i numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Target ketelitian: rupiah penuh untuk nilai uang, 4 desimal persen untuk tingkat bunga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar garis waktu terlebih dahulu, nyatakan tanggal fokus, selesaikan persamaan, lalu lakukan uji balik. Rujukan: Kellison (2009) §2.5-2.7; Broverman (2017) §1.7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh soal: modal Rp100 jt disimpan 3 tahun pada i^{(4)} = 6% lalu diperpanjang dengan bunga tetap i sehingga di akhir tahun ke-8 menjadi Rp175 jt. Cari nilai i untuk 5 tahun terakhir: FV_3 = 100(1,015)^{12} = Rp119.561.817; i = (175/119,561817)^{1/5} - 1 = 7,9168%. Latihan: hitung i_eq selama 8 tahun penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup deret anuitas seragam (Buku 06-08).</p>
  <h4>Keterkaitan</h4><p>Melengkapi asesmen kompetensi seluruh Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan durasi segmen pertama (3 tahun) dan segmen kedua (5 tahun).</p>
  </details>
  <details>
  <summary><h3>D. Peta transisi ke Buku 04 (Tingkat Diskon dan Force of Interest)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep baru apa yang akan segera dipelajari sebagai pasangan simetris bunga majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana d, d^{(m)}, dan daya bunga variabel δ_t melengkapi tabel identitas Buku 03.</p>
  <h4>Poin bahasan</h4><p>Pengantar singkat konsep bunga dibayar di muka (d = i/(1+i) = 1 - v); generalisasi δ konstan menjadi δ_t = a'(t)/a(t); keterkaitan a(t) = exp(∫_0^t δ_s ds).</p>
  <h4>Definisi &amp; notasi</h4><p>d = i / (1 + i) = 1 - v; δ_t = a'(t) / a(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penguasaan i, v, dan δ konstan dari Buku 03 sebagai fondasi untuk mempelajari versi diskonto dan kalkulusnya di Buku 04. Rujukan: Kellison (2009) §1.7 &amp; §1.9; Vaaler &amp; Daniel (2009) §1.6 &amp; §1.12.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada i = 10%, tingkat diskonto efektif setahun yang setara adalah d = 0,10/1,10 = 9,0909%, yang menghasilkan v = 1 - d = 0,909091 = 1/1,10. Pembahasan penuh konversi d^{(m)} dan daya bunga variabel dilakukan di Buku 04. Latihan: hitung d untuk i = 5% dan i = 8%.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan bukti atau latihan lengkap tingkat diskonto di buku ini.</p>
  <h4>Keterkaitan</h4><p>Penghubung resmi menuju Buku 04 dalam rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tingkat diskonto d tepat sama dengan tingkat bunga efektif i.</p>
  </details>
  <details>
  <summary><h3>E. Peta transisi ke Buku 05 (Inflasi) dan Buku 06-08 (Anuitas)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana bunga majemuk dan konversi tingkat menjadi fondasi bagi daya beli riil serta arus kas periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami jalur belajar berikutnya di cabang Matematika Keuangan.</p>
  <h4>Poin bahasan</h4><p>Peran i nominal vs inflasi dalam persamaan Fisher (Buku 05); peran faktor (1+i)^n, v^n, dan j_p dalam penurunan rumus deret geometri anuitas biasa, anuitas di muka, dan perpetuitas (Buku 06-08).</p>
  <h4>Definisi &amp; notasi</h4><p>Fisher: 1 + i_{nominal} = (1 + r_{real})(1 + π) (diperkenalkan sebagai pratinjau Buku 05).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan pemahaman konversi m ↔ p (Bab 5 dan Bab 14) karena anuitas dengan frekuensi bayar berbeda dari frekuensi bunga sangat bergantung pada keterampilan tersebut. Rujukan: Broverman (2017) §2.1; Vaaler &amp; Daniel (2009) §1.15 &amp; §3.1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dana tumbuh pada i_{nominal} = 8% dan inflasi π = 3%, daya beli riil tumbuh sekitar r = 1,08/1,03 - 1 = 4,8544% (bukan 5%). Pembahasan lengkap akan dibuka di Buku 05. Latihan: identifikasi satu kasus cicilan rutin di hidup Anda yang akan memerlukan rumus anuitas Buku 06.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai peta jalan; seluruh rumus dan bukti inflasi serta anuitas berada di Buku 05-08.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh Blueprint Buku 03 secara runtut.</p>
  <h4>Kesalahan umum</h4><p>Melewati penguasaan konversi tingkat sebelum memulai bab anuitas di Buku 06.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li><strong>Broverman, Samuel A. (2017).</strong> <em>Mathematics of Investment and Credit</em> (Ed. 7). New Hartford, CT: ACTEX Learning. ISBN 978-1-63588-221-6. (Bab 1: <em>Interest Rate Measurement</em>; Bab 2: <em>Level Payment Annuities</em> sebagai rujukan transisi).</li>
<li><strong>Kellison, Stephen G. (2009).</strong> <em>The Theory of Interest</em> (Ed. 3). Boston: McGraw-Hill/Irwin. (Bab 1: <em>The Measurement of Interest</em>; Bab 2: <em>Solution of Problems in Interest</em>; Bab 4: <em>More General Annuities</em> sebagai rujukan transisi).</li>
<li><strong>Vaaler, Leslie Jane Federer, &amp; Daniel, James W. (2009).</strong> <em>Mathematical Interest Theory</em> (Ed. 2). Washington, DC: Mathematical Association of America (edisi 3, 2019). (Bab 0: pengenalan kalkulator finansial; Bab 1: <em>The Growth of Money</em>; Bab 2: <em>Equations of Value and Yield Rates</em>; Bab 4: <em>Annuities with Different Payment and Conversion Periods</em>).</li>
</ul>
