<h1>Statistik Umur: Distribusi Weibull, Eksponensial, dan Lognormal</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Buku ini mencakup peran distribusi peluang dalam analisis umur aset, Weibull dua dan tiga parameter, distribusi eksponensial dan batas chi-square, lognormal dan normal untuk keausan serta waktu perbaikan, distribusi gamma dan cold standby, estimasi Rank Regression (RRX/RRY) dan adjusted rank, Maximum Likelihood Estimation (MLE) dan sensor interval, selang kepercayaan Fisher Matrix dan Likelihood Ratio, penyensoran dan format Nevada Chart, uji kebaikan suai (KS/AD/chi-square), sistem seri/paralel/competing risks Weibull, optimasi jadwal penggantian preventif, pemodelan maintainability, uji perbandingan dua desain, metode non-parametrik Kaplan-Meier/Nelson-Aalen, implementasi spreadsheet/kode, dan studi kasus terpadu. Dasar R(t)/bathtub dibahas di Buku 01; plotting garansi dan mixed Weibull dibahas di Buku 03.</p>

<p><strong>Rujukan Utama:</strong> Ebeling, C. E. (2019) An Introduction to Reliability and Maintainability Engineering (3rd ed., Waveland Press); O'Connor, P. D. T. & Kleyner, A. (2012) Practical Reliability Engineering (5th ed., Wiley); Rausand, M. & Hoyland, A. (2004) System Reliability Theory (2nd ed., Wiley); ISO 14224 & IEC 61508.</p>

<details>
<summary><h2>Bab 1: Peran distribusi peluang dalam analisis umur aset</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peran distribusi peluang dalam analisis umur aset melalui rangkaian materi: Dari data waktu gagal mentah ke model distribusi kontinu, Klasifikasi distribusi berdasarkan bentuk laju gagal $h(t)$, Ukuran lokasi, skala, dan bentuk (location, scale, shape), Perbedaan distribusi simetris vs miring kanan (positively skewed), Ringkasan panduan cepat pemilihan keluarga distribusi.</p>

  <details>
  <summary><h3>A. Dari data waktu gagal mentah ke model distribusi kontinu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa data sampel perlu dipadankan ke distribusi teoretis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa data sampel perlu dipadankan ke distribusi teoretis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Dari data waktu gagal mentah ke model distribusi kontinu: memastikan pembaca mampu memahami mengapa data sampel perlu dipadankan ke distribusi teoretis.</li><li>Fokus prosedur (3 langkah): Tentukan apakah ada data tersensor kanan.</li><li>Batasan pembahasan: Konsep dasar $R(t)$ dan $h(t)$ tidak diulang dari Buku 01.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model distribusi mengubah himpunan terbatas waktu gagal ($t_1, \dots, t_n$) menjadi fungsi kontinu $f(t)$, $F(t)$, $R(t)$, dan $h(t)$ yang dapat diekstrapolasi ke umur misi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan waktu gagal aktual dari kecil ke besar; 2. Tentukan apakah ada data tersensor kanan; 3. Pilih kandidat distribusi yang sesuai mekanisme fisik degradasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima motor gagal pada $1200, 1500, 1800, 2100, 2400\text{ jam}$. Berapa nilai tengah sampelnya? <em>Kunci singkat:</em> Rata-rata $= 9000/5 = 1800\text{ jam}$ (median juga $1800\text{ jam}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep dasar $R(t)$ dan $h(t)$ tidak diulang dari Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Klasifikasi distribusi berdasarkan bentuk laju gagal $h(t)$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan histogram kecil dari 5 sampel langsung sebagai prediksi peluang masa depan tanpa model distribusi.</p>

  </details>

  <details>
  <summary><h3>B. Klasifikasi distribusi berdasarkan bentuk laju gagal $h(t)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih kandidat distribusi sesuai tren naik, turun, atau datar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kandidat distribusi sesuai tren naik, turun, atau datar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Klasifikasi distribusi berdasarkan bentuk laju gagal $h(t)$: memastikan pembaca mampu memilih kandidat distribusi sesuai tren naik, turun, atau datar.</li><li>Fokus prosedur (3 langkah): Cocokkan dengan bentuk fungsi bahaya kandidat.</li><li>Batasan pembahasan: Tidak membahas plotting kertas Weibull garansi yang dibahas Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi eksponensial memiliki $h(t)$ datar; Weibull mampu mewakili turun ($\beta<1$), datar ($\beta=1$), dan naik ($\beta>1$); lognormal cocok untuk pertumbuhan retak multiplikatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi mekanisme fisik (cacat awal, acak, lelah, korosi); 2. Cocokkan dengan bentuk fungsi bahaya kandidat; 3. Validasi secara grafis maupun statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bantalan menunjukkan kenaikan tajam laju gagal di atas $10.000\text{ jam}$. Distribusi mana yang paling cocok dibanding eksponensial? <em>Kunci singkat:</em> Weibull ($\beta > 1$) atau normal/lognormal karena memodelkan keausan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plotting kertas Weibull garansi yang dibahas Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dari data waktu gagal mentah ke model distribusi kontinu</em>, subbab ini menjadi fondasi langsung untuk <em>Ukuran lokasi, skala, dan bentuk (location, scale, shape)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih distribusi hanya karena paling mudah dihitung di spreadsheet meski bertentangan dengan fisika gagal.</p>

  </details>

  <details>
  <summary><h3>C. Ukuran lokasi, skala, dan bentuk (location, scale, shape)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan arti fisik ketiga tipe parameter distribusi umur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arti fisik ketiga tipe parameter distribusi umur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Ukuran lokasi, skala, dan bentuk (location, scale, shape): memastikan pembaca mampu membedakan arti fisik ketiga tipe parameter distribusi umur.</li><li>Fokus prosedur (3 langkah): Identifikasi parameter skala ber-satuan waktu.</li><li>Batasan pembahasan: Tidak mencakup transformasi non-linier Box-Cox.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter lokasi ($\gamma$ atau $t_0$) menggeser awal kurva di sumbu waktu, skala ($\eta$ atau $\mu$) merentangkan satuan waktu, dan bentuk ($\beta$ atau $\sigma$) mengatur kelengkungan laju gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah kegagalan tidak mungkin terjadi sebelum waktu tertentu ($\gamma > 0$); 2. Identifikasi parameter skala ber-satuan waktu; 3. Gunakan parameter bentuk untuk mengenali rezim gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada distribusi Weibull dua parameter ($\eta = 5000\text{ jam}, \beta = 2{,}5$), parameter mana yang memiliki satuan jam? <em>Kunci singkat:</em> Parameter skala $\eta = 5000\text{ jam}$, sedangkan $\beta$ tak bersatuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup transformasi non-linier Box-Cox.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Klasifikasi distribusi berdasarkan bentuk laju gagal $h(t)$</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan distribusi simetris vs miring kanan (positively skewed)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira parameter bentuk $\beta$ memiliki satuan jam atau persen.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan distribusi simetris vs miring kanan (positively skewed)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali mengapa rata-rata dan median umur berbeda jauh pada data lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa rata-rata dan median umur berbeda jauh pada data lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan distribusi simetris vs miring kanan (positively skewed): memastikan pembaca mampu mengenali mengapa rata-rata dan median umur berbeda jauh pada data lapangan.</li><li>Fokus prosedur (3 langkah): Gunakan median ($B_{50}$) atau $B_{10}$ saat merencanakan garansi.</li><li>Batasan pembahasan: Tidak mengulas uji kemencengan Pearson tingkat lanjut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data umur mekanik dan waktu perbaikan umumnya miring kanan sehingga nilai rata-rata (MTTF) lebih besar daripada nilai median ($B_{50}$) dan modus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata dan median sampel untuk melihat arah kemiringan; 2. Gunakan median ($B_{50}$) atau $B_{10}$ saat merencanakan garansi; 3. Hindari asumsi simetris tanpa uji normalitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu perbaikan (jam) adalah $1, 2, 2, 3, 12$. Bandingkan rata-rata dan mediannya. <em>Kunci singkat:</em> Rata-rata $= 20/5 = 4{,}0\text{ jam}$; median $= 2{,}0\text{ jam}$ (miring kanan kuat).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas uji kemencengan Pearson tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ukuran lokasi, skala, dan bentuk (location, scale, shape)</em>, subbab ini menjadi fondasi langsung untuk <em>Ringkasan panduan cepat pemilihan keluarga distribusi</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan rata-rata $4{,}0\text{ jam}$ tanpa mencatat bahwa separuh perbaikan selesai dalam $2{,}0\text{ jam}$.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan panduan cepat pemilihan keluarga distribusi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun alur keputusan dari mekanisme fisik ke model statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun alur keputusan dari mekanisme fisik ke model statistik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Ringkasan panduan cepat pemilihan keluarga distribusi: memastikan pembaca mampu menyusun alur keputusan dari mekanisme fisik ke model statistik.</li><li>Fokus prosedur (3 langkah): Uji sedikitnya dua kandidat distribusi pada data sama.</li><li>Batasan pembahasan: Tidak membahas perbandingan vendor perangkat lunak Weibull.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan eksponensial untuk gagal acak elektronik; Weibull 2P untuk mayoritas lelah/aus; lognormal untuk pertumbuhan retak dan waktu perbaikan; gamma untuk akumulasi guncangan bertahap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai dari fisika kegagalan; 2. Uji sedikitnya dua kandidat distribusi pada data sama; 3. Pilih model paling sederhana yang lolos uji kebaikan suai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Weibull ($\text{AIC}=120$) dan eksponensial ($\text{AIC}=145$) dibandingkan pada data keausan, mana yang lebih sesuai? <em>Kunci singkat:</em> Weibull karena memiliki nilai AIC jauh lebih kecil (selisih $25$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan vendor perangkat lunak Weibull.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan distribusi simetris vs miring kanan (positively skewed)</em>, subbab ini menjadi fondasi langsung untuk <em>Fungsi PDF, CDF, keandalan, dan laju gagal Weibull</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memaksakan model 3-parameter rumit pada sampel sangat kecil ($n < 10$) hingga terjadi overfitting.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Distribusi Weibull dua parameter ($\beta, \eta$)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Distribusi Weibull dua parameter ($\beta, \eta$) melalui rangkaian materi: Fungsi PDF, CDF, keandalan, dan laju gagal Weibull, Arti fisik umur karakteristik $\eta$ ($B_{63{,}2}$), Menafsirkan nilai parameter bentuk $\beta$ ($<1, =1, >1$), Menghitung umur $B_x$ (seperti $B_1$, $B_{10}$, dan $B_{50}$), Menghitung MTTF, varians, dan modus Weibull.</p>

  <details>
  <summary><h3>A. Fungsi PDF, CDF, keandalan, dan laju gagal Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung seluruh fungsi kunci Weibull dari $\beta$ dan $\eta$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh fungsi kunci Weibull dari $\beta$ dan $\eta$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Fungsi PDF, CDF, keandalan, dan laju gagal Weibull: memastikan pembaca mampu menghitung seluruh fungsi kunci Weibull dari $\beta$ dan $\eta$.</li><li>Fokus prosedur (3 langkah): Hitung $F(t) = 1 - R(t)$.</li><li>Batasan pembahasan: Tidak membahas teknik plotting kertas Weibull manual pada Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weibull dua parameter ($\beta>0, \eta>0$) memiliki $R(t)=e^{-(t/\eta)^\beta}$, $F(t)=1-e^{-(t/\eta)^\beta}$, $f(t)=\frac{\beta}{\eta}(t/\eta)^{\beta-1}e^{-(t/\eta)^\beta}$, dan $h(t)=\frac{\beta}{\eta}(t/\eta)^{\beta-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan nilai $t$, $\eta$, dan $\beta$ ke $R(t) = \exp[-(t/\eta)^\beta]$; 2. Hitung $F(t) = 1 - R(t)$; 3. Periksa tren $h(t)$ terhadap waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui $\eta = 1000\text{ jam}$ dan $\beta = 2$. Berapa $R(500)$? <em>Kunci singkat:</em> $R(500) = e^{-(500/1000)^2} = e^{-0{,}25} \approx 0{,}7788$ ($77{,}88\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik plotting kertas Weibull manual pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Ringkasan panduan cepat pemilihan keluarga distribusi</em>, subbab ini menjadi fondasi langsung untuk <em>Arti fisik umur karakteristik $\eta$ ($B_{63{,}2}$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $(t/\eta)\beta$ secara perkalian alih-alih perpangkatan $(t/\eta)^\beta$.</p>

  </details>

  <details>
  <summary><h3>B. Arti fisik umur karakteristik $\eta$ ($B_{63{,}2}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami sifat unik $\eta$ yang bebas dari nilai parameter $\beta$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami sifat unik $\eta$ yang bebas dari nilai parameter $\beta$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Arti fisik umur karakteristik $\eta$ ($B_{63{,}2}$): memastikan pembaca mampu memahami sifat unik $\eta$ yang bebas dari nilai parameter $\beta$.</li><li>Fokus prosedur (3 langkah): Jangan menyamakannya dengan MTTF kecuali $\beta = 1$.</li><li>Batasan pembahasan: Tidak mencakup konversi $\eta$ antar suhu uji ALT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $t = \eta$, rasio $(t/\eta)^\beta = 1^\beta = 1$ untuk semua nilai $\beta$, sehingga $F(\eta) = 1 - e^{-1} \approx 63{,}2\%$ dan $R(\eta) = 36{,}8\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca nilai $\eta$ sebagai umur karakteristik kegagalan $63{,}2\%$; 2. Jangan menyamakannya dengan MTTF kecuali $\beta = 1$; 3. Gunakan $\eta$ untuk membandingkan skala umur dua desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua desain pompa memiliki $\beta = 2{,}0$ dengan $\eta_A = 4000\text{ jam}$ dan $\eta_B = 6000\text{ jam}$. Pada $t = \eta$, berapa persen populasi yang sudah gagal pada keduanya? <em>Kunci singkat:</em> Sama-sama $63{,}2\%$ pada umur karakteristik masing-masing.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konversi $\eta$ antar suhu uji ALT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Fungsi PDF, CDF, keandalan, dan laju gagal Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Menafsirkan nilai parameter bentuk $\beta$ ($<1, =1, >1$)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut umur karakteristik $\eta$ sebagai umur rata-rata kegagalan pada semua nilai $\beta$.</p>

  </details>

  <details>
  <summary><h3>C. Menafsirkan nilai parameter bentuk $\beta$ ($<1, =1, >1$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan nilai $\beta$ langsung menjadi keputusan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan nilai $\beta$ langsung menjadi keputusan pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menafsirkan nilai parameter bentuk $\beta$ ($<1, =1, >1$): memastikan pembaca mampu menerjemahkan nilai $\beta$ langsung menjadi keputusan pemeliharaan.</li><li>Fokus prosedur (3 langkah): Bila selang memuat angka $1$, pertimbangkan eksponensial.</li><li>Batasan pembahasan: Tidak membahas dekomposisi mixed Weibull pada Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\beta < 1$ menandakan infant mortality; $\beta \approx 1$ gagal acak (eksponensial); $1 < \beta < 3$ keausan bertahap/lelah dini; $\beta \ge 3$ keausan tajam akhir umur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa estimasi $\beta$ beserta selang kepercayaannya; 2. Bila selang memuat angka $1$, pertimbangkan eksponensial; 3. Pilih PM hanya saat $\beta > 1$ secara meyakinkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah katup memiliki $\beta = 0{,}65$ dengan selang kepercayaan $[0{,}45; 0{,}85]$. Rezim mana yang dialami? <em>Kunci singkat:</em> Infant mortality karena seluruh selang di bawah $1{,}0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi mixed Weibull pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Arti fisik umur karakteristik $\eta$ ($B_{63{,}2}$)</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung umur $B_x$ (seperti $B_1$, $B_{10}$, dan $B_{50}$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan overhaul terjadwal pada populasi yang memiliki $\beta = 0{,}7$.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung umur $B_x$ (seperti $B_1$, $B_{10}$, dan $B_{50}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan target persen kegagalan menjadi umur jam atau siklus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan target persen kegagalan menjadi umur jam atau siklus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung umur $B_x$ (seperti $B_1$, $B_{10}$, dan $B_{50}$): memastikan pembaca mampu menerjemahkan target persen kegagalan menjadi umur jam atau siklus.</li><li>Fokus prosedur (3 langkah): Hitung $y = -\ln(1 - p)$.</li><li>Batasan pembahasan: Tidak membahas kalkulasi cadangan garansi finansial Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membalik $F(t)$, umur saat $p = x/100$ populasi gagal adalah $B_x = \eta [-\ln(1 - p)]^{1/\beta}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah persentase $x\%$ menjadi proporsi $p = x/100$; 2. Hitung $y = -\ln(1 - p)$; 3. Kalikan $\eta \cdot y^{1/\beta}$ untuk memperoleh $B_x$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\eta = 10.000\text{ jam}$ dan $\beta = 2$, berapa umur $B_{10}$ ($p = 0{,}10$)? <em>Kunci singkat:</em> $[-\ln(0{,}90)]^{0{,}5} \times 10.000 \approx \sqrt{0{,}1054} \times 10.000 \approx 3246\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulasi cadangan garansi finansial Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menafsirkan nilai parameter bentuk $\beta$ ($<1, =1, >1$)</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung MTTF, varians, dan modus Weibull</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $1/\beta$ sebagai pengali biasa alih-alih eksponen pangkat.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung MTTF, varians, dan modus Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan fungsi Gamma untuk memperoleh rata-rata umur teoretis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan fungsi Gamma untuk memperoleh rata-rata umur teoretis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung MTTF, varians, dan modus Weibull: memastikan pembaca mampu menggunakan fungsi Gamma untuk memperoleh rata-rata umur teoretis.</li><li>Fokus prosedur (3 langkah): Cari nilai fungsi Gamma dari tabel atau perangkat lunak.</li><li>Batasan pembahasan: Tidak membahas penurunan integral fungsi Gamma penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata umur Weibull adalah $\text{MTTF} = \eta\,\Gamma\left(1 + \frac{1}{\beta}\right)$; untuk $\beta = 1$, $\Gamma(2)=1$ sehingga $\text{MTTF}=\eta$; untuk $\beta = 2$, $\Gamma(1{,}5) \approx 0{,}8862$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $1 + 1/\beta$; 2. Cari nilai fungsi Gamma dari tabel atau perangkat lunak; 3. Kalikan dengan $\eta$ untuk memperoleh MTTF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\eta = 5000\text{ jam}$ dan $\beta = 2$ ($\Gamma(1{,}5) \approx 0{,}8862$), berapa MTTF? <em>Kunci singkat:</em> $5000 \times 0{,}8862 = 4431\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan integral fungsi Gamma penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung umur $B_x$ (seperti $B_1$, $B_{10}$, dan $B_{50}$)</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep failure-free time ($\gamma$ atau $t_0$)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira MTTF Weibull selalu lebih besar dari $\eta$ padahal untuk $\beta > 1$ justru sedikit lebih kecil dari $\eta$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Distribusi Weibull tiga parameter dan batas bebas gagal ($\gamma$)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Distribusi Weibull tiga parameter dan batas bebas gagal ($\gamma$) melalui rangkaian materi: Konsep failure-free time ($\gamma$ atau $t_0$), Efek lengkungan cekung pada plot Weibull sebagai gejala $\gamma > 0$, Risiko overfitting saat mengestimasi $\gamma$ pada sampel kecil, Perbedaan $\gamma > 0$ dan periode jeda penyimpanan, Konversi MTTF pada Weibull tiga parameter.</p>

  <details>
  <summary><h3>A. Konsep failure-free time ($\gamma$ atau $t_0$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memodelkan komponen mekanik yang secara fisik tak mungkin gagal sebelum $t = \gamma$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan komponen mekanik yang secara fisik tak mungkin gagal sebelum $t = \gamma$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep failure-free time ($\gamma$ atau $t_0$): memastikan pembaca mampu memodelkan komponen mekanik yang secara fisik tak mungkin gagal sebelum $t = \gamma$.</li><li>Fokus prosedur (3 langkah): Verifikasi $\gamma < t_{\text{min}}$ data gagal.</li><li>Batasan pembahasan: Tidak membahas estimasi $\gamma$ negatif akibat cacat pra-pengiriman.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weibull tiga parameter menggeser waktu sebesar $\gamma$: $R(t) = e^{-((t-\gamma)/\eta)^\beta}$ untuk $t \ge \gamma$, dan $R(t) = 1$ untuk $t < \gamma$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan adanya alasan fisik jeda bebas gagal (mis. waktu inisiasi retak); 2. Verifikasi $\gamma < t_{\text{min}}$ data gagal; 3. Hitung $R(t)$ hanya untuk $t \ge \gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\gamma = 200\text{ jam}$, $\eta = 800\text{ jam}$, dan $\beta = 2$, berapa $R(1000)$? <em>Kunci singkat:</em> $R(1000) = e^{-((1000-200)/800)^2} = e^{-1} \approx 0{,}3679$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi $\gamma$ negatif akibat cacat pra-pengiriman.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung MTTF, varians, dan modus Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Efek lengkungan cekung pada plot Weibull sebagai gejala $\gamma > 0$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Weibull 3P pada data kecil tanpa justifikasi fisik sehingga parameter $\gamma$ menjadi tak stabil.</p>

  </details>

  <details>
  <summary><h3>B. Efek lengkungan cekung pada plot Weibull sebagai gejala $\gamma > 0$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali tanda visual perlunya parameter lokasi ketiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tanda visual perlunya parameter lokasi ketiga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Efek lengkungan cekung pada plot Weibull sebagai gejala $\gamma > 0$: memastikan pembaca mampu mengenali tanda visual perlunya parameter lokasi ketiga.</li><li>Fokus prosedur (3 langkah): Cek apakah pengurangan konstanta $\gamma$ meluruskan plot.</li><li>Batasan pembahasan: Tidak membahas plot probabilitas garansi lapangan Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila data sebenarnya mengikuti Weibull 3P ($\gamma > 0$) namun dipaksa masuk ke plot 2P, titik data akan membentuk kurva melengkung ke bawah di sisi kiri umur awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati kelengkungan titik di bagian awal umur pada kertas Weibull; 2. Cek apakah pengurangan konstanta $\gamma$ meluruskan plot; 3. Bandingkan nilai korelasi $R^2$ sebelum dan sesudah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plot 2P awal menghasilkan $R^2 = 0{,}91$ dengan lengkungan kiri; setelah dikurangi $\gamma = 150\text{ jam}$, $R^2$ naik menjadi $0{,}99$. Apa kesimpulannya? <em>Kunci singkat:</em> Ada indikasi kuat masa bebas gagal sekitar $150\text{ jam}$ yang perlu divalidasi secara fisik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plot probabilitas garansi lapangan Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep failure-free time ($\gamma$ atau $t_0$)</em>, subbab ini menjadi fondasi langsung untuk <em>Risiko overfitting saat mengestimasi $\gamma$ pada sampel kecil</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kelengkungan grafik Weibull pasti disebabkan $\gamma > 0$ padahal bisa jadi mixed failure mode.</p>

  </details>

  <details>
  <summary><h3>C. Risiko overfitting saat mengestimasi $\gamma$ pada sampel kecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah parameter lokasi palsu akibat noise data.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah parameter lokasi palsu akibat noise data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Risiko overfitting saat mengestimasi $\gamma$ pada sampel kecil: memastikan pembaca mampu mencegah parameter lokasi palsu akibat noise data.</li><li>Fokus prosedur (3 langkah): Bandingkan nilai $\text{BIC}$ antara model 2P dan 3P.</li><li>Batasan pembahasan: Tidak membahas metode bootstrap non-parametrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menambah parameter ketiga selalu meningkatkan kecocokan matematis semu; pada sampel kecil ($n < 20$), estimasi $\gamma$ memiliki ketidakpastian besar dan bisa menghasilkan prediksi terlalu optimistis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan uji likelihood ratio untuk menilai apakah $\gamma > 0$ signifikan; 2. Bandingkan nilai $\text{BIC}$ antara model 2P dan 3P; 3. Pilih 2P bila bukti fisik maupun statistik lemah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel hanya $n = 6$ dengan gagal tercepat $t_1 = 500\text{ jam}$, perangkat lunak menebak $\gamma = 480\text{ jam}$. Mengapa berbahaya? <em>Kunci singkat:</em> Mengklaim produk mustahil gagal di bawah $480\text{ jam}$ padahal sampel terlalu sedikit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode bootstrap non-parametrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Efek lengkungan cekung pada plot Weibull sebagai gejala $\gamma > 0$</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan $\gamma > 0$ dan periode jeda penyimpanan</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $\gamma$ mendekati $t_1$ tanpa selang kepercayaan pada keputusan keselamatan.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan $\gamma > 0$ dan periode jeda penyimpanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan waktu tidak aktif di gudang dari waktu bebas gagal fisik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan waktu tidak aktif di gudang dari waktu bebas gagal fisik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan $\gamma > 0$ dan periode jeda penyimpanan: memastikan pembaca mampu memisahkan waktu tidak aktif di gudang dari waktu bebas gagal fisik.</li><li>Fokus prosedur (3 langkah): Catat tanggal instalasi bukan hanya tanggal kirim pabrik.</li><li>Batasan pembahasan: Tidak membahas penuaan kalender baterai atau karet selama penyimpanan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Barang yang lama tersimpan sebelum dihidupkan dapat terlihat memiliki jeda waktu kalender sebelum gagal, padahal jam operasi aktifnya langsung dimulai dari nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan jam operasi aktif sebagai sumbu waktu bila degradasi hanya terjadi saat mesin menyala; 2. Catat tanggal instalasi bukan hanya tanggal kirim pabrik; 3. Hindari memakai $\gamma$ untuk menutupi bias pencatatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dikirim bulan Januari, dipasang bulan April, dan rusak bulan Juli. Berapa umur operasi aktifnya? <em>Kunci singkat:</em> $3\text{ bulan}$ (April–Juli), bukan $6\text{ bulan}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penuaan kalender baterai atau karet selama penyimpanan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Risiko overfitting saat mengestimasi $\gamma$ pada sampel kecil</em>, subbab ini menjadi fondasi langsung untuk <em>Konversi MTTF pada Weibull tiga parameter</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung masa tunggu di gudang pelanggan sebagai failure-free time desain mesin.</p>

  </details>

  <details>
  <summary><h3>E. Konversi MTTF pada Weibull tiga parameter</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung rata-rata umur total dengan menambahkan offset $\gamma$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata umur total dengan menambahkan offset $\gamma$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konversi MTTF pada Weibull tiga parameter: memastikan pembaca mampu menghitung rata-rata umur total dengan menambahkan offset $\gamma$.</li><li>Fokus prosedur (3 langkah): Tambahkan konstanta lokasi $\gamma$.</li><li>Batasan pembahasan: Tidak membahas integrasi numerik kasus $\beta < 1$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada Weibull 3P, parameter $\gamma$ menggeser seluruh kurva ke kanan sehingga $\text{MTTF}_{3P} = \gamma + \eta\,\Gamma(1 + 1/\beta)$ sementara variansnya tetap sama dengan model 2P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung MTTF bagian 2P terlebih dahulu; 2. Tambahkan konstanta lokasi $\gamma$; 3. Pastikan standar deviasi tidak diubah oleh $\gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\gamma = 500\text{ jam}$, $\eta = 2000\text{ jam}$, dan $\beta = 2$ ($\Gamma(1{,}5) \approx 0{,}8862$), berapa $\text{MTTF}_{3P}$? <em>Kunci singkat:</em> $500 + 2000(0{,}8862) = 2272{,}4\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrasi numerik kasus $\beta < 1$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan $\gamma > 0$ dan periode jeda penyimpanan</em>, subbab ini menjadi fondasi langsung untuk <em>Kesetaraan matematis eksponensial dan Weibull ($\beta = 1$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\gamma$ dengan $\Gamma(1 + 1/\beta)$ alih-alih menjumlahkannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Distribusi eksponensial sebagai kasus khusus Weibull</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Distribusi eksponensial sebagai kasus khusus Weibull melalui rangkaian materi: Kesetaraan matematis eksponensial dan Weibull ($\beta = 1$), Estimasi parameter $\lambda$ dengan batas kepercayaan chi-square, Uji kebaikan suai (goodness-of-fit) eksponensial, Perbandingan lebar selang kepercayaan $r=1$ vs $r=10$, Kapan eksponensial boleh dipakai untuk sistem kompleks.</p>

  <details>
  <summary><h3>A. Kesetaraan matematis eksponensial dan Weibull ($\beta = 1$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan mengapa eksponensial cukup memakai satu parameter $\lambda = 1/\eta$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan mengapa eksponensial cukup memakai satu parameter $\lambda = 1/\eta$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kesetaraan matematis eksponensial dan Weibull ($\beta = 1$): memastikan pembaca mampu membuktikan mengapa eksponensial cukup memakai satu parameter $\lambda = 1/\eta$.</li><li>Fokus prosedur (3 langkah): Sederhanakan model ke eksponensial jika tak ada bukti keausan.</li><li>Batasan pembahasan: Tidak mengulang penjelasan dasar memoryless Buku 01.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $\beta = 1$, rumus Weibull $R(t) = e^{-(t/\eta)^1}$ langsung tereduksi menjadi $R(t) = e^{-t/\eta} = e^{-\lambda t}$ dengan $\lambda = 1/\eta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi apakah nilai $\beta$ dari data mencakup angka $1$ dalam selang kepercayaannya; 2. Sederhanakan model ke eksponensial jika tak ada bukti keausan; 3. Hitung $\lambda = 1/\eta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil fitting Weibull memberi $\beta = 1{,}0$ dan $\eta = 2500\text{ jam}$, berapa $\lambda$ ekuivalennya? <em>Kunci singkat:</em> $\lambda = 1/2500 = 0{,}0004/\text{jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang penjelasan dasar memoryless Buku 01.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konversi MTTF pada Weibull tiga parameter</em>, subbab ini menjadi fondasi langsung untuk <em>Estimasi parameter $\lambda$ dengan batas kepercayaan chi-square</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan rumus Weibull rumit dengan $\beta = 0{,}98$ padahal selang kepercayaannya sangat lebar melingkupi $1$.</p>

  </details>

  <details>
  <summary><h3>B. Estimasi parameter $\lambda$ dengan batas kepercayaan chi-square</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung batas bawah MTBF yang akurat pada sampel kecil eksponensial.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas bawah MTBF yang akurat pada sampel kecil eksponensial.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Estimasi parameter $\lambda$ dengan batas kepercayaan chi-square: memastikan pembaca mampu menghitung batas bawah MTBF yang akurat pada sampel kecil eksponensial.</li><li>Fokus prosedur (3 langkah): Ambil nilai tabel $\chi^2_{\alpha, 2r+2}$.</li><li>Batasan pembahasan: Tidak membahas perbedaan rumus type-II censoring (berhenti tepat di gagal ke-$r$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk uji berbatas waktu (type-I censoring) dengan total eksposur $T$ dan $r$ kegagalan, batas atas $\lambda$ satu-sisi kepercayaan $1-\alpha$ adalah $\lambda_U = \frac{\chi^2_{\alpha, 2r+2}}{2T}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total jam eksposur $T$ dan jumlah gagal $r$; 2. Ambil nilai tabel $\chi^2_{\alpha, 2r+2}$; 3. Hitung batas bawah $\text{MTBF}_L = 1/\lambda_U = \frac{2T}{\chi^2_{\alpha, 2r+2}}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji menghasilkan $T = 10.000\text{ jam}$ dan $r = 0$ gagal. Untuk kepercayaan $90\%$ ($\chi^2_{0{,}10, 2} \approx 4{,}605$), berapa $\text{MTBF}_L$? <em>Kunci singkat:</em> $20.000 / 4{,}605 \approx 4343\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan rumus type-II censoring (berhenti tepat di gagal ke-$r$).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kesetaraan matematis eksponensial dan Weibull ($\beta = 1$)</em>, subbab ini menjadi fondasi langsung untuk <em>Uji kebaikan suai (goodness-of-fit) eksponensial</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan $\text{MTBF} = \infty$ hanya karena tidak ada kegagalan selama pengujian.</p>

  </details>

  <details>
  <summary><h3>C. Uji kebaikan suai (goodness-of-fit) eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi secara statistik apakah asumsi laju gagal konstan sah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi secara statistik apakah asumsi laju gagal konstan sah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji kebaikan suai (goodness-of-fit) eksponensial: memastikan pembaca mampu memverifikasi secara statistik apakah asumsi laju gagal konstan sah.</li><li>Fokus prosedur (3 langkah): Hitung statistik uji atau p-value dari perangkat lunak.</li><li>Batasan pembahasan: Tidak membahas derivasi matematis statistik Anderson-Darling.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji seperti Kolmogorov-Smirnov (KS) atau uji rasio likelihood antara Weibull dan eksponensial memeriksa apakah tren laju gagal benar-benar datar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ajukan hipotesis nol $H_0: \beta = 1$; 2. Hitung statistik uji atau p-value dari perangkat lunak; 3. Tolak asumsi eksponensial jika $p < 0{,}05$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji hipotesis memberi $p = 0{,}01$ untuk $H_0: \beta = 1$ dengan $\hat{\beta} = 2{,}4$. Apakah eksponensial sah? <em>Kunci singkat:</em> Tidak, karena $p < 0{,}05$ membuktikan laju gagal meningkat signifikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi matematis statistik Anderson-Darling.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Estimasi parameter $\lambda$ dengan batas kepercayaan chi-square</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan lebar selang kepercayaan $r=1$ vs $r=10$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan p-value kecil karena telanjur terbiasa menghitung dengan rumus eksponensial sederhana.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan lebar selang kepercayaan $r=1$ vs $r=10$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami peran jumlah kegagalan terhadap ketepatan estimasi MTBF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran jumlah kegagalan terhadap ketepatan estimasi MTBF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbandingan lebar selang kepercayaan $r=1$ vs $r=10$: memastikan pembaca mampu memahami peran jumlah kegagalan terhadap ketepatan estimasi MTBF.</li><li>Fokus prosedur (3 langkah): Hitung tambahan eksposur atau jumlah unit uji.</li><li>Batasan pembahasan: Tidak mencakup perencanaan jumlah sampel sequential testing.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada distribusi eksponensial, lebar selang kepercayaan ditentukan terutama oleh jumlah kegagalan teramati ($r$), bukan semata total jam uji tanpa kegagalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah estimasi masih terlalu lebar untuk keputusan kontrak; 2. Hitung tambahan eksposur atau jumlah unit uji; 3. Pilih uji percepatan bila kegagalan terlalu lama muncul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua uji sama-sama mencatat $\widehat{\text{MTBF}} = 1000\text{ jam}$: Uji A ($T=2000, r=2$) dan Uji B ($T=10.000, r=10$). Mana yang memiliki batas bawah lebih tinggi dan sempit? <em>Kunci singkat:</em> Uji B karena jumlah gagal $r=10$ jauh lebih informatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perencanaan jumlah sampel sequential testing.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji kebaikan suai (goodness-of-fit) eksponensial</em>, subbab ini menjadi fondasi langsung untuk <em>Kapan eksponensial boleh dipakai untuk sistem kompleks</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi $1$ mesin uji $1000\text{ jam}$ dengan $1000$ mesin uji $1\text{ jam}$ pada kasus wear-out.</p>

  </details>

  <details>
  <summary><h3>E. Kapan eksponensial boleh dipakai untuk sistem kompleks</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami teorema Drenick untuk sistem seri besar yang sudah stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami teorema Drenick untuk sistem seri besar yang sudah stabil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kapan eksponensial boleh dipakai untuk sistem kompleks: memastikan pembaca mampu memahami teorema Drenick untuk sistem seri besar yang sudah stabil.</li><li>Fokus prosedur (3 langkah): Pantau kestabilan laju gagal bulanan sistem.</li><li>Batasan pembahasan: Tidak membahas pembuktian matematis teorema Drenick.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem kompleks dengan banyak komponen berbeda yang diganti saat gagal cenderung memiliki laju gagal gabungan mendekati konstan dalam jangka panjang meski tiap komponennya sendiri tidak eksponensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan sistem memiliki banyak komponen saling bebas tanpa satu komponen wear-out dominan; 2. Pantau kestabilan laju gagal bulanan sistem; 3. Gunakan NHPP bila tren sistem masih berubah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah armada bus menampilkan rata-rata $3{,}0$ panggilan mogok/minggu sepanjang 52 minggu tanpa tren naik. Model apa yang cocok untuk tingkat armada? <em>Kunci singkat:</em> Proses Poisson homogen (laju gagal efektif konstan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian matematis teorema Drenick.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan lebar selang kepercayaan $r=1$ vs $r=10$</em>, subbab ini menjadi fondasi langsung untuk <em>Definisi distribusi lognormal dan kaitannya dengan normal</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema sistem kompleks untuk membenarkan asumsi eksponensial pada satu bantalan roda tunggal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Distribusi lognormal dan normal untuk keausan serta perbaikan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Distribusi lognormal dan normal untuk keausan serta perbaikan melalui rangkaian materi: Definisi distribusi lognormal dan kaitannya dengan normal, Mengapa lognormal unggul untuk kelelahan retak dan waktu perbaikan, Perilaku unik laju gagal $h(t)$ lognormal (naik lalu turun), Distribusi normal untuk keausan sangat teratur (mis. bola lampu), Konversi parameter rata-rata aritmetika vs $\mu$ lognormal.</p>

  <details>
  <summary><h3>A. Definisi distribusi lognormal dan kaitannya dengan normal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa logaritma waktu gagal sering membentuk kurva lonceng.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa logaritma waktu gagal sering membentuk kurva lonceng.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Definisi distribusi lognormal dan kaitannya dengan normal: memastikan pembaca mampu memahami mengapa logaritma waktu gagal sering membentuk kurva lonceng.</li><li>Fokus prosedur (3 langkah): Hitung rata-rata $\mu$ dan simpangan baku $s$ dari $y_i$.</li><li>Batasan pembahasan: Tidak mengulas transformasi inversi Box-Muller.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel $T$ berdistribusi lognormal jika $Y = \ln(T)$ berdistribusi normal dengan rata-rata $\mu$ dan simpangan baku $s$; distribusi ini hanya bernilai positif ($T > 0$) dan miring ke kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transformasikan seluruh data waktu gagal menjadi $y_i = \ln(t_i)$; 2. Hitung rata-rata $\mu$ dan simpangan baku $s$ dari $y_i$; 3. Evaluasi peluang menggunakan fungsi normal standar $\Phi\left(\frac{\ln t - \mu}{s}\right)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui parameter lognormal $\mu = 6{,}0$ dan $s = 0{,}5$. Berapa umur median $B_{50} = e^{\mu}$? <em>Kunci singkat:</em> $e^{6{,}0} \approx 403{,}4\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas transformasi inversi Box-Muller.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kapan eksponensial boleh dipakai untuk sistem kompleks</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa lognormal unggul untuk kelelahan retak dan waktu perbaikan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai waktu gagal dalam jam langsung ke fungsi $\Phi$ tanpa mengambil $\ln(t)$ lebih dulu.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa lognormal unggul untuk kelelahan retak dan waktu perbaikan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan mekanisme degradasi multiplikatif dengan model statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan mekanisme degradasi multiplikatif dengan model statistik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa lognormal unggul untuk kelelahan retak dan waktu perbaikan: memastikan pembaca mampu menghubungkan mekanisme degradasi multiplikatif dengan model statistik.</li><li>Fokus prosedur (3 langkah): Bandingkan suai lognormal vs Weibull pada kertas probabilitas.</li><li>Batasan pembahasan: Tidak mencakup estimasi selang kepercayaan lognormal untuk MTTR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan teorema limit pusat pada perkalian acak (hukum pertumbuhan retak Paris), lognormal sangat akurat untuk umur lelah logam, elektromigrasi elektronik, dan durasi perbaikan MTTR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi proses yang tumbuh secara proporsional terhadap ukuran sebelumnya; 2. Bandingkan suai lognormal vs Weibull pada kertas probabilitas; 3. Pilih lognormal untuk durasi perbaikan yang punya ekor panjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima perbaikan memakan waktu $1, 2, 2, 4, 8\text{ jam}$. Ambil $\ln(t)$ lalu cek apakah nilai rata-ratanya lebih dekat ke median. <em>Kunci singkat:</em> $\ln(t) = 0, 0{,}69, 0{,}69, 1{,}39, 2{,}08$; rata-rata $\approx 0{,}97 \implies e^{0{,}97} \approx 2{,}64\text{ jam}$ (jauh lebih dekat ke median $2$ dibanding rata-rata aritmetika $3{,}4$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup estimasi selang kepercayaan lognormal untuk MTTR.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Definisi distribusi lognormal dan kaitannya dengan normal</em>, subbab ini menjadi fondasi langsung untuk <em>Perilaku unik laju gagal $h(t)$ lognormal (naik lalu turun)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai distribusi normal simetris untuk MTTR yang memprediksi peluang waktu perbaikan negatif.</p>

  </details>

  <details>
  <summary><h3>C. Perilaku unik laju gagal $h(t)$ lognormal (naik lalu turun)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa kurva bahaya lognormal memiliki puncak lalu melandai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa kurva bahaya lognormal memiliki puncak lalu melandai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perilaku unik laju gagal $h(t)$ lognormal (naik lalu turun): memastikan pembaca mampu memahami mengapa kurva bahaya lognormal memiliki puncak lalu melandai.</li><li>Fokus prosedur (3 langkah): Periksa apakah puncak $h(t)$ berada di dalam atau di luar umur misi.</li><li>Batasan pembahasan: Tidak membahas perbandingan rasio hazard log-logistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak seperti Weibull yang monoton, $h(t)$ distribusi lognormal naik dari nol menuju satu nilai puncak lalu perlahan turun menuju nol saat $t \to \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot $h(t)$ setelah fitting parameter $\mu$ dan $s$; 2. Periksa apakah puncak $h(t)$ berada di dalam atau di luar umur misi; 3. Gunakan kehati-hatian ekstra saat mengekstrapolasi ekor kanan jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai $s = 0{,}8$ dan $\mu = 7{,}0$, kapan nilai $h(t)$ mulai menunjukkan penurunan? <em>Kunci singkat:</em> Setelah melampaui puncak di sekitar umur sedang-panjang, akibat variabilitas besar populasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan rasio hazard log-logistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa lognormal unggul untuk kelelahan retak dan waktu perbaikan</em>, subbab ini menjadi fondasi langsung untuk <em>Distribusi normal untuk keausan sangat teratur (mis. bola lampu)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira setiap model keausan selalu memiliki laju gagal naik tanpa batas hingga tak hingga.</p>

  </details>

  <details>
  <summary><h3>D. Distribusi normal untuk keausan sangat teratur (mis. bola lampu)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengetahui syarat ketat sebelum memakai distribusi normal ($T > 0$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui syarat ketat sebelum memakai distribusi normal ($T > 0$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Distribusi normal untuk keausan sangat teratur (mis. bola lampu): memastikan pembaca mampu mengetahui syarat ketat sebelum memakai distribusi normal ($T > 0$).</li><li>Fokus prosedur (3 langkah): Pastikan $\mu > 3\sigma$ agar ekor kiri negatif dapat diabaikan.</li><li>Batasan pembahasan: Tidak mencakup normal terpotong (truncated normal).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi normal $(\mu, \sigma)$ tepat digunakan untuk keausan seragam saat koefisien variasi kecil ($\sigma/\mu < 0{,}25$) sehingga peluang teoritis $T < 0$ mendekati nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio $\sigma/\mu$ dari data; 2. Pastikan $\mu > 3\sigma$ agar ekor kiri negatif dapat diabaikan; 3. Hitung $R(t) = 1 - \Phi\left(\frac{t - \mu}{\sigma}\right)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah alat memiliki umur rata-rata $\mu = 1000\text{ jam}$ dan $\sigma = 100\text{ jam}$. Berapa $\sigma/\mu$ dan $R(900)$? <em>Kunci singkat:</em> $\sigma/\mu = 0{,}10$ (valid normal); $z = -1 \implies R(900) \approx 0{,}8413$ ($84{,}13\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup normal terpotong (truncated normal).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perilaku unik laju gagal $h(t)$ lognormal (naik lalu turun)</em>, subbab ini menjadi fondasi langsung untuk <em>Konversi parameter rata-rata aritmetika vs $\mu$ lognormal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai distribusi normal ketika $\sigma = 500$ dan $\mu = 600$ sehingga memunculkan peluang gagal sebelum mesin dinyalakan.</p>

  </details>

  <details>
  <summary><h3>E. Konversi parameter rata-rata aritmetika vs $\mu$ lognormal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari salah hitung MTTF pada distribusi lognormal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari salah hitung MTTF pada distribusi lognormal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konversi parameter rata-rata aritmetika vs $\mu$ lognormal: memastikan pembaca mampu menghindari salah hitung MTTF pada distribusi lognormal.</li><li>Fokus prosedur (3 langkah): Jumlahkan dengan $\mu$ lalu eksponensialkan untuk MTTF.</li><li>Batasan pembahasan: Tidak membahas fungsi momen pembangkit lognormal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lognormal, MTTF bukan $e^\mu$ (itu adalah median), melainkan $\text{MTTF} = \exp\left(\mu + \frac{s^2}{2}\right)$ dan varians bergantung pada $\exp(2\mu + s^2)(\exp(s^2)-1)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai $s^2/2$; 2. Jumlahkan dengan $\mu$ lalu eksponensialkan untuk MTTF; 3. Bandingkan dengan median $e^\mu$ untuk melihat efek kemiringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\mu = 6{,}0$ dan $s = 0{,}6$ ($s^2/2 = 0{,}18$), berapa MTTF dan mediannya? <em>Kunci singkat:</em> Median $e^{6{,}0} \approx 403{,}4\text{ jam}$; MTTF $e^{6{,}18} \approx 483{,}0\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi momen pembangkit lognormal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Distribusi normal untuk keausan sangat teratur (mis. bola lampu)</em>, subbab ini menjadi fondasi langsung untuk <em>Fungsi distribusi gamma dan makna fisik parameter $(k, \lambda)$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan $e^\mu$ sebagai rata-rata (MTTF) pada data waktu perbaikan lognormal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Distribusi gamma dan model akumulasi kerusakan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Distribusi gamma dan model akumulasi kerusakan melalui rangkaian materi: Fungsi distribusi gamma dan makna fisik parameter $(k, \lambda)$, Kaitan distribusi gamma dengan eksponensial dan chi-square, Perilaku laju gagal gamma terhadap nilai $k$, Perbandingan visual dan numerik gamma vs Weibull vs lognormal, Aplikasi distribusi gamma pada sistem cold standby.</p>

  <details>
  <summary><h3>A. Fungsi distribusi gamma dan makna fisik parameter $(k, \lambda)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memodelkan komponen yang gagal tepat setelah menerima $k$ kejutan beban.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan komponen yang gagal tepat setelah menerima $k$ kejutan beban.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Fungsi distribusi gamma dan makna fisik parameter $(k, \lambda)$: memastikan pembaca mampu memodelkan komponen yang gagal tepat setelah menerima $k$ kejutan beban.</li><li>Fokus prosedur (3 langkah): Estimasi parameter bentuk $k$ dan laju $\lambda$.</li><li>Batasan pembahasan: Tidak membahas integral fungsi Gamma tak lengkap secara analitik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi gamma (atau Erlang saat $k$ bulat) menggambarkan waktu hingga kejadian guncangan ke-$k$ pada laju kejadian konstan $\lambda$, dengan $\text{MTTF} = k/\lambda$ dan varians $k/\lambda^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah kegagalan terjadi akibat akumulasi $k$ beban bertahap; 2. Estimasi parameter bentuk $k$ dan laju $\lambda$; 3. Hitung $\text{MTTF} = k/\lambda$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pengaman patah setelah menerima $k = 4$ guncangan berat dengan laju $\lambda = 0{,}01\text{ guncangan/jam}$. Berapa MTTF-nya? <em>Kunci singkat:</em> $4 / 0{,}01 = 400\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integral fungsi Gamma tak lengkap secara analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konversi parameter rata-rata aritmetika vs $\mu$ lognormal</em>, subbab ini menjadi fondasi langsung untuk <em>Kaitan distribusi gamma dengan eksponensial dan chi-square</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira parameter $k$ pada gamma memiliki arti matematis persis sama dengan $\beta$ pada Weibull.</p>

  </details>

  <details>
  <summary><h3>B. Kaitan distribusi gamma dengan eksponensial dan chi-square</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali kasus khusus penting untuk perhitungan statistik keandalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kasus khusus penting untuk perhitungan statistik keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kaitan distribusi gamma dengan eksponensial dan chi-square: memastikan pembaca mampu mengenali kasus khusus penting untuk perhitungan statistik keandalan.</li><li>Fokus prosedur (3 langkah): Gunakan sifat chi-square saat menghitung batas kepercayaan MTBF.</li><li>Batasan pembahasan: Tidak mencakup konvolusi komponen dingin berbeda laju gagal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $k = 1$, distribusi gamma berubah menjadi eksponensial; saat $\lambda = 1/2$ dan $k = \nu/2$, distribusi gamma menjadi distribusi chi-square berderajat bebas $\nu$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan $k = 1$ untuk memeriksa reduksi eksponensial; 2. Gunakan sifat chi-square saat menghitung batas kepercayaan MTBF; 3. Manfaatkan sifat aditif gamma untuk penjumlahan waktu eksponensial identik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga komponen cadangan dingin (cold standby) identik eksponensial ($\lambda = 0{,}001/\text{jam}$) bekerja bergantian. Berapa MTTF total sistem? <em>Kunci singkat:</em> Distribusi Erlang $k=3 \implies 3/0{,}001 = 3000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konvolusi komponen dingin berbeda laju gagal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Fungsi distribusi gamma dan makna fisik parameter $(k, \lambda)$</em>, subbab ini menjadi fondasi langsung untuk <em>Perilaku laju gagal gamma terhadap nilai $k$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus paralel aktif alih-alih distribusi Erlang untuk sistem standby dingin.</p>

  </details>

  <details>
  <summary><h3>C. Perilaku laju gagal gamma terhadap nilai $k$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan tren $h(t)$ gamma terhadap Weibull.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tren $h(t)$ gamma terhadap Weibull.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perilaku laju gagal gamma terhadap nilai $k$: memastikan pembaca mampu membandingkan tren $h(t)$ gamma terhadap Weibull.</li><li>Fokus prosedur (3 langkah): Evaluasi kecocokan gamma vs Weibull pada ekor kanan.</li><li>Batasan pembahasan: Tidak membahas proses renewal gamma untuk degradasi kontinu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k < 1$, laju gagal gamma menurun; untuk $k = 1$, datar; untuk $k > 1$, meningkat menuju asimtot konstan $\lambda$ (tidak naik tanpa batas seperti Weibull).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan apakah laju gagal fisik benar-benar melandai ke nilai maksimum tertentu; 2. Evaluasi kecocokan gamma vs Weibull pada ekor kanan; 3. Pilih model paling konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu sistem memiliki $k = 3$ dan $\lambda = 0{,}002/\text{jam}$. Berapa batas asimtot atas laju gagalnya saat $t \to \infty$? <em>Kunci singkat:</em> Mendekati $\lambda = 0{,}002/\text{jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses renewal gamma untuk degradasi kontinu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kaitan distribusi gamma dengan eksponensial dan chi-square</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan visual dan numerik gamma vs Weibull vs lognormal</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gamma untuk memodelkan korosi yang percepatan gagalnya meledak drastis di akhir umur.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan visual dan numerik gamma vs Weibull vs lognormal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih satu distribusi terbaik saat ketiga kurva tampak mirip di tengah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih satu distribusi terbaik saat ketiga kurva tampak mirip di tengah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbandingan visual dan numerik gamma vs Weibull vs lognormal: memastikan pembaca mampu memilih satu distribusi terbaik saat ketiga kurva tampak mirip di tengah.</li><li>Fokus prosedur (3 langkah): Bandingkan prediksi $B_5$ dan $B_{10}$ dari masing-masing model.</li><li>Batasan pembahasan: Tidak mengulas pengujian perbandingan Cox non-nested.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga distribusi sering berimpit di rentang $B_{20}$–$B_{80}$, namun berbeda tajam di ekor kiri ($B_1$–$B_5$) yang justru krusial untuk desain keselamatan dan klaim garansi dini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot ketiga distribusi bersamaan pada satu grafik probabilitas; 2. Bandingkan prediksi $B_5$ dan $B_{10}$ dari masing-masing model; 3. Gunakan log-likelihood dan fisika gagal sebagai penentu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prediksi $B_5$ dari Weibull memberi $1200\text{ jam}$ sedangkan lognormal memberi $1800\text{ jam}$. Mengapa ekor kiri wajib diperiksa ketat? <em>Kunci singkat:</em> Karena selisih $600\text{ jam}$ berdampak langsung pada risiko kegagalan garansi dini.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pengujian perbandingan Cox non-nested.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perilaku laju gagal gamma terhadap nilai $k$</em>, subbab ini menjadi fondasi langsung untuk <em>Aplikasi distribusi gamma pada sistem cold standby</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan nilai MTTF ketiga model tanpa memeriksa ekor bawah $B_1$–$B_{10}$.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi distribusi gamma pada sistem cold standby</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung keandalan dua atau lebih unit identik yang aktif bergantian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keandalan dua atau lebih unit identik yang aktif bergantian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Aplikasi distribusi gamma pada sistem cold standby: memastikan pembaca mampu menghitung keandalan dua atau lebih unit identik yang aktif bergantian.</li><li>Fokus prosedur (3 langkah): Hitung $\lambda t$.</li><li>Batasan pembahasan: Tidak mencakup keandalan sakelar changeover tidak sempurna.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua unit identik eksponensial ($\lambda$) dalam cold standby sempurna (sakelar $100\%$ andal), $R(t) = e^{-\lambda t}(1 + \lambda t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan unit cadangan benar-benar tidak mengalami degradasi selama standby; 2. Hitung $\lambda t$; 3. Evaluasi $R(t) = e^{-\lambda t}(1 + \lambda t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua pompa identik ($\lambda = 0{,}001/\text{jam}$) dalam cold standby diuji $1000\text{ jam}$ ($\lambda t = 1$). Berapa keandalannya? <em>Kunci singkat:</em> $e^{-1}(1 + 1) = 2 \times 0{,}3679 \approx 0{,}7358$ ($73{,}58\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup keandalan sakelar changeover tidak sempurna.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan visual dan numerik gamma vs Weibull vs lognormal</em>, subbab ini menjadi fondasi langsung untuk <em>Prinsip linearisasi persamaan Weibull pada skala ln-ln</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira cold standby dua unit sama persis keandalannya dengan paralel aktif ($0{,}6004$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metode estimasi parameter: Rank Regression (RRX/RRY)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Metode estimasi parameter: Rank Regression (RRX/RRY) melalui rangkaian materi: Prinsip linearisasi persamaan Weibull pada skala ln-ln, Perhitungan posisi plotting median rank (aproksimasi Benard), Perbedaan regresi RRX (X on Y) vs RRY (Y on X), Menyesuaikan peringkat (adjusted rank) saat ada sensor kanan, Mengukur kualitas suai dengan koefisien korelasi $R^2$.</p>

  <details>
  <summary><h3>A. Prinsip linearisasi persamaan Weibull pada skala ln-ln</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah kurva Weibull melengkung menjadi garis lurus $y = mx + c$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kurva Weibull melengkung menjadi garis lurus $y = mx + c$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Prinsip linearisasi persamaan Weibull pada skala ln-ln: memastikan pembaca mampu mengubah kurva Weibull melengkung menjadi garis lurus $y = mx + c$.</li><li>Fokus prosedur (3 langkah): Hitung $y_i = \ln[-\ln(1 - F(t_i))]$ memakai median rank.</li><li>Batasan pembahasan: Tidak membahas plotting kertas cetak manual pada Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari $F(t)=1-e^{-(t/\eta)^\beta}$, dua kali logaritma menghasilkan $\ln[-\ln(1-F(t))] = \beta \ln(t) - \beta \ln(\eta)$, dengan kemiringan $m = \beta$ dan $\eta = e^{-c/\beta}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $x_i = \ln(t_i)$ untuk tiap waktu gagal; 2. Hitung $y_i = \ln[-\ln(1 - F(t_i))]$ memakai median rank; 3. Lakukan regresi linier untuk mendapatkan $\beta$ dan $\eta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika regresi linier menghasilkan kemiringan $m = 2{,}0$ dan intersep $c = -16{,}0$, berapa $\eta$? <em>Kunci singkat:</em> $\eta = e^{-(-16{,}0)/2{,}0} = e^{8{,}0} \approx 2981\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plotting kertas cetak manual pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Aplikasi distribusi gamma pada sistem cold standby</em>, subbab ini menjadi fondasi langsung untuk <em>Perhitungan posisi plotting median rank (aproksimasi Benard)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda negatif ganda saat menghitung $y = \ln[-\ln(1 - F(t))]$.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan posisi plotting median rank (aproksimasi Benard)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memetakan peringkat kegagalan ke taksiran probabilitas kumulatif tak bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan peringkat kegagalan ke taksiran probabilitas kumulatif tak bias.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perhitungan posisi plotting median rank (aproksimasi Benard): memastikan pembaca mampu memetakan peringkat kegagalan ke taksiran probabilitas kumulatif tak bias.</li><li>Fokus prosedur (3 langkah): Beri nomor peringkat $i = 1, \dots, n$.</li><li>Batasan pembahasan: Tidak membahas tabel exact median rank beta invers.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi Benard yang paling populer adalah $F_i = \frac{i - 0{,}3}{n + 0{,}4}$ untuk peringkat ke-$i$ dari total $n$ unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh data dari terkecil ke terbesar; 2. Beri nomor peringkat $i = 1, \dots, n$; 3. Hitung $F_i = (i - 0{,}3)/(n + 0{,}4)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel $n = 5$ unit lengkap, berapa posisi median rank kegagalan pertama ($i=1$) dan terakhir ($i=5$)? <em>Kunci singkat:</em> $F_1 = 0{,}7/5{,}4 \approx 0{,}1296$; $F_5 = 4{,}7/5{,}4 \approx 0{,}8704$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel exact median rank beta invers.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Prinsip linearisasi persamaan Weibull pada skala ln-ln</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan regresi RRX (X on Y) vs RRY (Y on X)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $i/n$ sederhana yang membuat titik terakhir bernilai $100\%$ sehingga $\ln(1-F)$ tak terdefinisi.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan regresi RRX (X on Y) vs RRY (Y on X)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih arah sumbu galat yang tepat sesuai kebiasaan industri keandalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arah sumbu galat yang tepat sesuai kebiasaan industri keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan regresi RRX (X on Y) vs RRY (Y on X): memastikan pembaca mampu memilih arah sumbu galat yang tepat sesuai kebiasaan industri keandalan.</li><li>Fokus prosedur (3 langkah): Bandingkan hasil RRX vs RRY saat koefisien korelasi rendah.</li><li>Batasan pembahasan: Tidak membahas algoritma optimasi non-linier.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RRX meminimalkan jarak kuadrat horizontal (waktu gagal) dan umumnya direkomendasikan saat terdapat ketidakpastian pada waktu gagal, sedangkan RRY meminimalkan jarak vertikal (peringkat peluang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan RRX sebagai standar umum data gagal lengkap berjumlah kecil; 2. Bandingkan hasil RRX vs RRY saat koefisien korelasi rendah; 3. Evaluasi apakah data mengandung banyak sensor kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika korelasi data sangat tinggi ($R^2 = 0{,}995$), apakah selisih RRX dan RRY besar? <em>Kunci singkat:</em> Sangat kecil; selisih baru membesar saat titik data terpencar ($R^2 < 0{,}90$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimasi non-linier.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perhitungan posisi plotting median rank (aproksimasi Benard)</em>, subbab ini menjadi fondasi langsung untuk <em>Menyesuaikan peringkat (adjusted rank) saat ada sensor kanan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan regresi RRY pada sampel kecil tersensor berat yang berisiko meremehkan nilai $\beta$.</p>

  </details>

  <details>
  <summary><h3>D. Menyesuaikan peringkat (adjusted rank) saat ada sensor kanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperbaiki posisi gagal ketika unit sehat berhenti di tengah pengujian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki posisi gagal ketika unit sehat berhenti di tengah pengujian.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyesuaikan peringkat (adjusted rank) saat ada sensor kanan: memastikan pembaca mampu memperbaiki posisi gagal ketika unit sehat berhenti di tengah pengujian.</li><li>Fokus prosedur (3 langkah): Hitung increment $\Delta_j = \frac{(n+1) - j_{\text{lama}}}{1 + N_{\text{sisa}}}$.</li><li>Batasan pembahasan: Tidak mengulas metode Kaplan-Meier non-parametrik rinci.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat data mengandung unit tersensor kanan (suspended), peringkat gagal ke-$j$ diperbarui memakai kenaikan peringkat rata-rata (mean order number increment) agar peluang gagal tidak bias.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan seluruh kejadian F dan S bersama-sama; 2. Hitung increment $\Delta_j = \frac{(n+1) - j_{\text{lama}}}{1 + N_{\text{sisa}}}$; 3. Perbarui peringkat lalu masukkan ke rumus Benard.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total $n = 6$; gagal 1 di urutan 1 ($j=1$), 1 unit disensor di urutan 2 ($N_{\text{sisa}}=4$ termasuk gagal berikutnya). Berapa increment untuk gagal berikutnya? <em>Kunci singkat:</em> $(7 - 1)/(1 + 4) = 1{,}2$ sehingga $j = 2{,}2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode Kaplan-Meier non-parametrik rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan regresi RRX (X on Y) vs RRY (Y on X)</em>, subbab ini menjadi fondasi langsung untuk <em>Mengukur kualitas suai dengan koefisien korelasi $R^2$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung median rank hanya dari jumlah unit yang gagal dengan mengabaikan posisi unit tersensor.</p>

  </details>

  <details>
  <summary><h3>E. Mengukur kualitas suai dengan koefisien korelasi $R^2$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami batas kemampuan $R^2$ dalam mendeteksi model salah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas kemampuan $R^2$ dalam mendeteksi model salah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengukur kualitas suai dengan koefisien korelasi $R^2$: memastikan pembaca mampu memahami batas kemampuan $R^2$ dalam mendeteksi model salah.</li><li>Fokus prosedur (3 langkah): Bandingkan $R^2$ lintas kandidat distribusi.</li><li>Batasan pembahasan: Tidak mencakup uji kritik korelasi Weibull khusus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien korelasi mendekati $1$ menandakan titik lurus di plot linier; namun karena nilai $F_i$ sudah diurutkan naik, $R^2$ alami hampir selalu tinggi sehingga wajib diperkuat inspeksi visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah titik tersebar acak di sekitar garis lurus (tanpa pola lengkung S atau U); 2. Bandingkan $R^2$ lintas kandidat distribusi; 3. Hindari mengandalkan $R^2$ semata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model A memberi $R^2 = 0{,}96$ dengan titik membentuk huruf S jelas, sementara model B memberi $R^2 = 0{,}97$ acak merata. Mana yang lebih sah? <em>Kunci singkat:</em> Model B karena bebas pola penyimpangan sistematis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji kritik korelasi Weibull khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyesuaikan peringkat (adjusted rank) saat ada sensor kanan</em>, subbab ini menjadi fondasi langsung untuk <em>Intuisi dasar fungsi likelihood untuk data gagal dan sensor</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim model sempurna hanya karena melihat $R^2 = 0{,}92$ tanpa mengecek pola kelengkungan plot.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Metode estimasi Maximum Likelihood (MLE)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Metode estimasi Maximum Likelihood (MLE) melalui rangkaian materi: Intuisi dasar fungsi likelihood untuk data gagal dan sensor, Mengapa MLE unggul untuk sampel besar dan sensor berat, Bias ukuran sampel kecil pada MLE Weibull, Penggunaan nilai log-likelihood ($\ell$) untuk membandingkan model, Penanganan data tersensor interval (inspeksi berkala).</p>

  <details>
  <summary><h3>A. Intuisi dasar fungsi likelihood untuk data gagal dan sensor</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencari parameter yang memaksimalkan peluang teramatinya seluruh data.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari parameter yang memaksimalkan peluang teramatinya seluruh data.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Intuisi dasar fungsi likelihood untuk data gagal dan sensor: memastikan pembaca mampu mencari parameter yang memaksimalkan peluang teramatinya seluruh data.</li><li>Fokus prosedur (3 langkah): Ambil logaritma alami ($\ell = \ln L$) agar perkalian berubah menjadi penjumlahan.</li><li>Batasan pembahasan: Tidak membahas algoritma iteratif Newton-Raphson.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MLE memaksimalkan perkalian kepadatan peluang unit gagal dan keandalan unit tersensor: $L(\theta) = \prod_{i \in F} f(t_i; \theta) \prod_{j \in S} R(t_j; \theta)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis suku $f(t_i)$ untuk setiap gagal dan $R(t_j)$ untuk setiap tersensor; 2. Ambil logaritma alami ($\ell = \ln L$) agar perkalian berubah menjadi penjumlahan; 3. Maksimalkan $\ell$ secara numerik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu unit gagal ($f = 0{,}2$) dan dua unit tersensor ($R = 0{,}8$). Berapa nilai fungsi likelihood $L$? <em>Kunci singkat:</em> $0{,}2 \times 0{,}8 \times 0{,}8 = 0{,}128$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma iteratif Newton-Raphson.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengukur kualitas suai dengan koefisien korelasi $R^2$</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa MLE unggul untuk sampel besar dan sensor berat</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku $R(t_j)$ untuk unit tersensor kanan ke dalam persamaan likelihood.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa MLE unggul untuk sampel besar dan sensor berat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengetahui kapan beralih dari Rank Regression ke MLE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui kapan beralih dari Rank Regression ke MLE.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa MLE unggul untuk sampel besar dan sensor berat: memastikan pembaca mampu mengetahui kapan beralih dari Rank Regression ke MLE.</li><li>Fokus prosedur (3 langkah): Gunakan RR bila sampel sangat kecil ($r < 10$).</li><li>Batasan pembahasan: Tidak membahas Bayesian MLE dengan distribusi prior.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MLE bersifat asimtotik tak bias, efisien secara varians, mampu menangani sensor kanan/kiri/interval secara alami, dan memberikan matriks Fisher untuk selang kepercayaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan MLE bila jumlah gagal $r \ge 15$–$20$ atau persentase sensor tinggi; 2. Gunakan RR bila sampel sangat kecil ($r < 10$); 3. Bandingkan kedua hasil untuk memeriksa kestabilan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah armada memiliki $500$ unit aktif dengan $40$ gagal dan $460$ tersensor ($92\%$ sensor). Metode mana yang paling tepat? <em>Kunci singkat:</em> MLE karena menangani rasio sensor tinggi secara matematis langsung.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Bayesian MLE dengan distribusi prior.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Intuisi dasar fungsi likelihood untuk data gagal dan sensor</em>, subbab ini menjadi fondasi langsung untuk <em>Bias ukuran sampel kecil pada MLE Weibull</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hasil MLE dan RR harus selalu identik persis pada sampel 5 unit.</p>

  </details>

  <details>
  <summary><h3>C. Bias ukuran sampel kecil pada MLE Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa $\hat{\beta}$ MLE cenderung terlalu tinggi saat $n$ kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa $\hat{\beta}$ MLE cenderung terlalu tinggi saat $n$ kecil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Bias ukuran sampel kecil pada MLE Weibull: memastikan pembaca mampu memahami mengapa $\hat{\beta}$ MLE cenderung terlalu tinggi saat $n$ kecil.</li><li>Fokus prosedur (3 langkah): Terapkan koreksi bias (bias-reduced MLE) bila tersedia di perangkat lunak.</li><li>Batasan pembahasan: Tidak menurunkan faktor koreksi Abernethy.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada jumlah kegagalan sedikit ($r < 15$), estimasi $\beta$ oleh MLE diketahui bias ke atas sehingga sering tampak lebih optimistis dalam prediksi $B_{10}$ dibanding data sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa jumlah gagal aktual sebelum memilih MLE; 2. Terapkan koreksi bias (bias-reduced MLE) bila tersedia di perangkat lunak; 3. Bandingkan dengan RRX untuk validasi konservatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sampel $n = 6$ menghasilkan $\beta_{MLE} = 2{,}8$ dan $\beta_{RRX} = 2{,}1$. Mengapa perbedaan ini muncul? <em>Kunci singkat:</em> Efek bias ke atas MLE pada sampel kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan faktor koreksi Abernethy.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa MLE unggul untuk sampel besar dan sensor berat</em>, subbab ini menjadi fondasi langsung untuk <em>Penggunaan nilai log-likelihood ($\ell$) untuk membandingkan model</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan $\beta_{MLE}$ mentah dari 3 kegagalan untuk memprediksi umur aman komponen kritis.</p>

  </details>

  <details>
  <summary><h3>D. Penggunaan nilai log-likelihood ($\ell$) untuk membandingkan model</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung AIC dan BIC untuk memilih distribusi secara objektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung AIC dan BIC untuk memilih distribusi secara objektif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Penggunaan nilai log-likelihood ($\ell$) untuk membandingkan model: memastikan pembaca mampu menghitung AIC dan BIC untuk memilih distribusi secara objektif.</li><li>Fokus prosedur (3 langkah): Evaluasi AIC atau BIC masing-masing.</li><li>Batasan pembahasan: Tidak membahas validasi silang statistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model terbaik menyeimbangkan kecocokan data (log-likelihood tinggi) dan kesederhanaan parameter: $\text{AIC} = 2k - 2\ell$ dan $\text{BIC} = k\ln(n) - 2\ell$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\ell$ dan jumlah parameter $k$ tiap kandidat distribusi; 2. Evaluasi AIC atau BIC masing-masing; 3. Pilih model dengan nilai AIC/BIC terkecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model 2P ($k=2, \ell=-50$) vs Model 3P ($k=3, \ell=-49{,}5$). Hitung AIC keduanya. <em>Kunci singkat:</em> 2P: $4 + 100 = 104$; 3P: $6 + 99 = 105$ (2P lebih baik karena lebih sederhana).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi silang statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Bias ukuran sampel kecil pada MLE Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Penanganan data tersensor interval (inspeksi berkala)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memilih model dengan nilai $\ell$ terbesar tanpa penalti jumlah parameter tambahan.</p>

  </details>

  <details>
  <summary><h3>E. Penanganan data tersensor interval (inspeksi berkala)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memodelkan kerusakan yang hanya ketahuan terjadi di antara dua inspeksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan kerusakan yang hanya ketahuan terjadi di antara dua inspeksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Penanganan data tersensor interval (inspeksi berkala): memastikan pembaca mampu memodelkan kerusakan yang hanya ketahuan terjadi di antara dua inspeksi.</li><li>Fokus prosedur (3 langkah): Jangan memakai $t_2$ seolah waktu gagal eksak.</li><li>Batasan pembahasan: Tidak membahas penjadwalan inspeksi optimal berbasis biaya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila unit masih sehat di $t_1$ namun ditemukan rusak di $t_2$, kontribusi likelihood-nya adalah $F(t_2) - F(t_1) = R(t_1) - R(t_2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu inspeksi sehat terakhir ($t_1$) dan inspeksi gagal ($t_2$); 2. Jangan memakai $t_2$ seolah waktu gagal eksak; 3. Gunakan fungsi interval-censored MLE.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Retak terdeteksi pada inspeksi $t_2 = 1000\text{ jam}$ (sehat di $t_1 = 500\text{ jam}$). Jika $R(500)=0{,}90$ dan $R(1000)=0{,}75$, berapa kontribusi likelihood-nya? <em>Kunci singkat:</em> $0{,}90 - 0{,}75 = 0{,}15$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penjadwalan inspeksi optimal berbasis biaya.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penggunaan nilai log-likelihood ($\ell$) untuk membandingkan model</em>, subbab ini menjadi fondasi langsung untuk <em>Makna praktis selang kepercayaan dua-sisi vs satu-sisi</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi tanggal temuan inspeksi sebagai waktu gagal pasti pada interval inspeksi tahunan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Selang kepercayaan (confidence bounds) parameter dan umur</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Selang kepercayaan (confidence bounds) parameter dan umur melalui rangkaian materi: Makna praktis selang kepercayaan dua-sisi vs satu-sisi, Metode Fisher Matrix (FM) untuk selang kepercayaan MLE, Metode Likelihood Ratio (LR) yang lebih akurat pada sampel kecil, Menentukan tambahan sampel untuk mempersempit ketidakpastian, Visualisasi pita kepercayaan (confidence band) pada grafik $R(t)$.</p>

  <details>
  <summary><h3>A. Makna praktis selang kepercayaan dua-sisi vs satu-sisi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih batas bawah keandalan yang relevan untuk keputusan teknik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih batas bawah keandalan yang relevan untuk keputusan teknik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Makna praktis selang kepercayaan dua-sisi vs satu-sisi: memastikan pembaca mampu memilih batas bawah keandalan yang relevan untuk keputusan teknik.</li><li>Fokus prosedur (3 langkah): Gunakan batas bawah $R_L(t)$ atau $B_{10,L}$ untuk desain kritis.</li><li>Batasan pembahasan: Tidak membahas perhitungan bootstrap BCa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam teknik keandalan, insinyur lebih sering memakai batas kepercayaan bawah satu-sisi (mis. 90% lower confidence bound) untuk menjamin peluang terburuk tetap memenuhi target.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tingkat kepercayaan keputusan (tipikal $90\%$ atau $95\%$); 2. Gunakan batas bawah $R_L(t)$ atau $B_{10,L}$ untuk desain kritis; 3. Laporkan estimasi titik bersama batas bawahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai titik $B_{10} = 4000\text{ jam}$ dengan $90\%$ lower bound $B_{10,L} = 2800\text{ jam}$. Angka mana yang aman dipakai untuk garansi? <em>Kunci singkat:</em> $2800\text{ jam}$ agar risiko klaim terkendali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan bootstrap BCa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penanganan data tersensor interval (inspeksi berkala)</em>, subbab ini menjadi fondasi langsung untuk <em>Metode Fisher Matrix (FM) untuk selang kepercayaan MLE</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selang kepercayaan 90% berarti 90% unit akan hidup di dalam rentang tersebut.</p>

  </details>

  <details>
  <summary><h3>B. Metode Fisher Matrix (FM) untuk selang kepercayaan MLE</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami pendekatan varians asimtotik dari turunan kedua log-likelihood.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pendekatan varians asimtotik dari turunan kedua log-likelihood.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Metode Fisher Matrix (FM) untuk selang kepercayaan MLE: memastikan pembaca mampu memahami pendekatan varians asimtotik dari turunan kedua log-likelihood.</li><li>Fokus prosedur (3 langkah): Hitung standar galat parameter.</li><li>Batasan pembahasan: Tidak mencakup derivasi parsial matriks Hessian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fisher Matrix mengestimasi varians parameter ($\hat{\beta}, \hat{\eta}$) memakai invers matriks informasi Fisher sehingga selang kepercayaan cepat dihitung pada sampel sedang hingga besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan jumlah gagal cukup ($r \ge 15$–$20$) agar pendekatan normal valid; 2. Hitung standar galat parameter; 3. Bentuk batas bawah dan atas sesuai nilai kritis $z_\alpha$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\hat{\eta} = 1000\text{ jam}$ dan standar galat $SE = 100\text{ jam}$, berapa batas bawah satu-sisi $95\%$ ($z=1{,}645$)? <em>Kunci singkat:</em> $1000 - 1{,}645(100) = 835{,}5\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup derivasi parsial matriks Hessian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Makna praktis selang kepercayaan dua-sisi vs satu-sisi</em>, subbab ini menjadi fondasi langsung untuk <em>Metode Likelihood Ratio (LR) yang lebih akurat pada sampel kecil</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Fisher Matrix linier langsung pada sampel sangat kecil hingga memunculkan batas bawah negatif.</p>

  </details>

  <details>
  <summary><h3>C. Metode Likelihood Ratio (LR) yang lebih akurat pada sampel kecil</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengetahui keunggulan batas tidak simetris berbasis profil likelihood.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui keunggulan batas tidak simetris berbasis profil likelihood.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Metode Likelihood Ratio (LR) yang lebih akurat pada sampel kecil: memastikan pembaca mampu mengetahui keunggulan batas tidak simetris berbasis profil likelihood.</li><li>Fokus prosedur (3 langkah): Bandingkan simetri kurva LR terhadap FM.</li><li>Batasan pembahasan: Tidak mengulas metode kontur profil dua dimensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Likelihood Ratio tidak memaksa selang simetris seperti Fisher Matrix, sehingga jauh lebih akurat dan selalu menjaga parameter tetap positif meski jumlah kegagalan sedikit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan LR bounds sebagai pilihan utama pada sampel kecil-sedang; 2. Bandingkan simetri kurva LR terhadap FM; 3. Gunakan batas LR pada laporan sertifikasi kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji $r = 5$ gagal, mengapa LR lebih disukai dibanding FM? <em>Kunci singkat:</em> Karena distribusi parameter sampel kecil miring tidak simetris dan LR mencegah batas bawah negatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode kontur profil dua dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Metode Fisher Matrix (FM) untuk selang kepercayaan MLE</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan tambahan sampel untuk mempersempit ketidakpastian</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan perbedaan antara batas LR dan FM saat $r < 10$.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan tambahan sampel untuk mempersempit ketidakpastian</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan lebar selang kepercayaan untuk merencanakan durasi uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan lebar selang kepercayaan untuk merencanakan durasi uji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan tambahan sampel untuk mempersempit ketidakpastian: memastikan pembaca mampu menggunakan lebar selang kepercayaan untuk merencanakan durasi uji.</li><li>Fokus prosedur (3 langkah): Hitung faktor penambahan kegagalan yang diperlukan.</li><li>Batasan pembahasan: Tidak membahas desain eksperimen optimal D-optimality.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standar galat estimasi berkurang mendekati sebanding dengan $1/\sqrt{r}$, artinya mempersempit lebar selang kepercayaan menjadi setengahnya membutuhkan sekitar empat kali lipat jumlah kegagalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi lebar selang kepercayaan saat ini terhadap toleransi risiko; 2. Hitung faktor penambahan kegagalan yang diperlukan; 3. Timbang biaya uji tambahan terhadap nilai kepastian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Agar selang kepercayaan menyempit menjadi separuhnya, berapa kali lipat jumlah kegagalan $r$ yang diperlukan? <em>Kunci singkat:</em> $2^2 = 4$ kali lipat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain eksperimen optimal D-optimality.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Metode Likelihood Ratio (LR) yang lebih akurat pada sampel kecil</em>, subbab ini menjadi fondasi langsung untuk <em>Visualisasi pita kepercayaan (confidence band) pada grafik $R(t)$</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambah hanya 10% sampel dengan harapan lebar ketidakpastian langsung turun setengah.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi pita kepercayaan (confidence band) pada grafik $R(t)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca area aman operasional langsung dari kurva keandalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca area aman operasional langsung dari kurva keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Visualisasi pita kepercayaan (confidence band) pada grafik $R(t)$: memastikan pembaca mampu membaca area aman operasional langsung dari kurva keandalan.</li><li>Fokus prosedur (3 langkah): Tandai rentang waktu tempat data gagal aktual berada.</li><li>Batasan pembahasan: Tidak membahas penyusunan grafik memakai skrip Matplotlib.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pita kepercayaan melebar tajam di ujung kiri dan kanan (ekstrapolasi di luar rentang data gagal aktual) sebagai peringatan visual akan tingginya ketidakpastian prediksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar garis estimasi titik di tengah pita kepercayaan atas-bawah; 2. Tandai rentang waktu tempat data gagal aktual berada; 3. Waspadai ekstrapolasi jauh di luar pita.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rentang gagal aktual ada di $500$–$2500\text{ jam}$, tetapi manajemen meminta prediksi di $10.000\text{ jam}$. Apa peringatan visualnya? <em>Kunci singkat:</em> Pita kepercayaan sangat lebar sehingga prediksi titik tidak dapat diandalkan sendirian.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan grafik memakai skrip Matplotlib.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan tambahan sampel untuk mempersempit ketidakpastian</em>, subbab ini menjadi fondasi langsung untuk <em>Empat jenis penyensoran: kanan, kiri, interval, dan truncation</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus pita kepercayaan dari slide presentasi sehingga keputusan terlihat lebih pasti dari kenyataan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Analisis data tersensor dan data garansi dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Analisis data tersensor dan data garansi dasar melalui rangkaian materi: Empat jenis penyensoran: kanan, kiri, interval, dan truncation, Perbedaan type-I (time) dan type-II (failure) censoring, Menangani data suspensi ganda (multiple right-censoring), Dampak penundaan pelaporan (reporting lag) pada analisis data, Pengantar format tabel Nevada Chart untuk data penjualan-klaim.</p>

  <details>
  <summary><h3>A. Empat jenis penyensoran: kanan, kiri, interval, dan truncation</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengklasifikasikan struktur data lapangan agar model tak bias.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan struktur data lapangan agar model tak bias.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Empat jenis penyensoran: kanan, kiri, interval, dan truncation: memastikan pembaca mampu mengklasifikasikan struktur data lapangan agar model tak bias.</li><li>Fokus prosedur (3 langkah): Beri kode jelas (F, R, L, I).</li><li>Batasan pembahasan: Tidak membahas analisis klaim garansi multi-kohort mendalam Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor kanan berarti gagal belum terjadi; sensor kiri berarti sudah gagal sebelum pertama diamati; sensor interval terjadi di antara dua inspeksi; truncation berarti unit yang tak memenuhi syarat sama sekali tak tercatat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa setiap baris log data untuk status pengamatannya; 2. Beri kode jelas (F, R, L, I); 3. Pastikan alat analisis menerima jenis sensor yang sesuai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $100$ unit, $10$ gagal tercatat waktu eksak, $5$ ditemukan rusak di inspeksi pertama (sensor kiri), dan $85$ masih hidup (sensor kanan). Berapa total unit? <em>Kunci singkat:</em> $10 + 5 + 85 = 100$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis klaim garansi multi-kohort mendalam Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Visualisasi pita kepercayaan (confidence band) pada grafik $R(t)$</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan type-I (time) dan type-II (failure) censoring</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan data sensor kiri seolah gagal tepat pada waktu inspeksi pertama.</p>

  </details>

  <details>
  <summary><h3>B. Perbedaan type-I (time) dan type-II (failure) censoring</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami konsekuensi rancangan penghentian uji laboratorium.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami konsekuensi rancangan penghentian uji laboratorium.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan type-I (time) dan type-II (failure) censoring: memastikan pembaca mampu memahami konsekuensi rancangan penghentian uji laboratorium.</li><li>Fokus prosedur (3 langkah): Pilih type-II bila jumlah kegagalan minimum wajib dijamin.</li><li>Batasan pembahasan: Tidak membahas uji berurutan SPRT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Type-I menghentikan pengujian pada waktu tetap $T_0$ (jumlah gagal acak), sedangkan type-II menghentikan pengujian tepat saat kegagalan ke-$r$ tercapai (total waktu acak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih type-I bila jadwal proyek kaku; 2. Pilih type-II bila jumlah kegagalan minimum wajib dijamin; 3. Gunakan rumus batas kepercayaan yang sesuai jenis uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji 20 pompa direncanakan berhenti tepat setelah pompa ke-5 rusak. Jenis sensor apakah ini? <em>Kunci singkat:</em> Type-II (failure censoring).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji berurutan SPRT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Empat jenis penyensoran: kanan, kiri, interval, dan truncation</em>, subbab ini menjadi fondasi langsung untuk <em>Menangani data suspensi ganda (multiple right-censoring)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus selang kepercayaan type-II untuk data lapangan type-I dengan nol kegagalan.</p>

  </details>

  <details>
  <summary><h3>C. Menangani data suspensi ganda (multiple right-censoring)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menganalisis armada yang mulai beroperasi pada tanggal berbeda-beda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis armada yang mulai beroperasi pada tanggal berbeda-beda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menangani data suspensi ganda (multiple right-censoring): memastikan pembaca mampu menganalisis armada yang mulai beroperasi pada tanggal berbeda-beda.</li><li>Fokus prosedur (3 langkah): Urutkan bersama tanpa membedakan kohort.</li><li>Batasan pembahasan: Tidak membahas tren kualitas antar batch tahun produksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di industri nyata, mesin dibeli bertahap sehingga tiap unit memiliki umur jalan berbeda pada tanggal penutupan laporan (staggered entry); ini menghasilkan suspensi di berbagai posisi waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung umur operasi masing-masing unit hingga tanggal gagal atau tanggal potong laporan; 2. Urutkan bersama tanpa membedakan kohort; 3. Gunakan MLE atau adjusted rank.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit A dipasang bulan 1 (umur $12\text{ bln}$, hidup), Unit B dipasang bulan 7 (umur $6\text{ bln}$, hidup), Unit C rusak di $8\text{ bln}$. Total eksposur jam-bulan? <em>Kunci singkat:</em> $12 + 6 + 8 = 26\text{ unit-bulan}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tren kualitas antar batch tahun produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan type-I (time) dan type-II (failure) censoring</em>, subbab ini menjadi fondasi langsung untuk <em>Dampak penundaan pelaporan (reporting lag) pada analisis data</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu umur tunggal $12\text{ bulan}$ untuk seluruh unit meski sebagian baru dipasang 6 bulan lalu.</p>

  </details>

  <details>
  <summary><h3>D. Dampak penundaan pelaporan (reporting lag) pada analisis data</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari kesan palsu bahwa produk terbaru sangat andal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari kesan palsu bahwa produk terbaru sangat andal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Dampak penundaan pelaporan (reporting lag) pada analisis data: memastikan pembaca mampu menghindari kesan palsu bahwa produk terbaru sangat andal.</li><li>Fokus prosedur (3 langkah): Potong jendela analisis untuk kohort yang terlalu segar.</li><li>Batasan pembahasan: Tidak membahas metode chain-ladder aktuaria.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Klaim garansi membutuhkan waktu perjalanan dan administrasi sebelum masuk database; unit terbaru yang belum dilaporkan rusak bisa menimbulkan bias keandalan terlalu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata jeda antara tanggal rusak dan tanggal entri sistem; 2. Potong jendela analisis untuk kohort yang terlalu segar; 3. Pantau revisi klaim di bulan berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata reporting lag adalah $2\text{ bulan}$. Jika data ditarik akhir Desember, kohort penjualan mana yang datanya sudah cukup matang? <em>Kunci singkat:</em> Penjualan hingga Oktober ($2\text{ bulan}$ sebelumnya).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode chain-ladder aktuaria.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menangani data suspensi ganda (multiple right-censoring)</em>, subbab ini menjadi fondasi langsung untuk <em>Pengantar format tabel Nevada Chart untuk data penjualan-klaim</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan bahwa produksi bulan lalu nol cacat tanpa menunggu waktu tunda pelaporan klaim.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar format tabel Nevada Chart untuk data penjualan-klaim</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menata data garansi mentah ke format standar siap olah Weibull.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menata data garansi mentah ke format standar siap olah Weibull.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pengantar format tabel Nevada Chart untuk data penjualan-klaim: memastikan pembaca mampu menata data garansi mentah ke format standar siap olah Weibull.</li><li>Fokus prosedur (3 langkah): Kelompokkan klaim berdasarkan selisih bulan jual dan bulan klaim.</li><li>Batasan pembahasan: Pembahasan peramalan garansi penuh dilanjutkan di Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nevada Chart memetakan jumlah unit terjual per bulan (kohort) di kolom kiri dan jumlah klaim gagal per bulan umur layanan di matriks diagonal kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekap volume penjualan bulanan; 2. Kelompokkan klaim berdasarkan selisih bulan jual dan bulan klaim; 3. Ekspor ke matriks untuk dihitung unit tersensor per umur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $1000$ unit terjual bulan Januari dan $12$ rusak di bulan Maret (umur 2 bulan). Berapa yang berstatus bertahan melewati umur 2 bulan? <em>Kunci singkat:</em> $1000 - 12 = 988$ unit (dikurangi klaim bulan sebelumnya bila ada).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan peramalan garansi penuh dilanjutkan di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Dampak penundaan pelaporan (reporting lag) pada analisis data</em>, subbab ini menjadi fondasi langsung untuk <em>Uji Kolmogorov-Smirnov (KS) untuk memeriksa deviasi maksimum</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh klaim tanpa melacak dari bulan penjualan mana unit tersebut berasal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Uji kebaikan suai (goodness-of-fit) dan pemilihan distribusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Uji kebaikan suai (goodness-of-fit) dan pemilihan distribusi melalui rangkaian materi: Uji Kolmogorov-Smirnov (KS) untuk memeriksa deviasi maksimum, Uji Anderson-Darling (AD) yang sensitif terhadap ekor distribusi, Uji chi-square untuk data terkelompok dalam interval, Peran plot probabilitas dan QQ-plot dalam validasi visual, Mengapa fisika kegagalan tetap mengalahkan angka skor statistik.</p>

  <details>
  <summary><h3>A. Uji Kolmogorov-Smirnov (KS) untuk memeriksa deviasi maksimum</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengukur jarak vertikal terbesar antara kurva empiris dan teoretis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur jarak vertikal terbesar antara kurva empiris dan teoretis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji Kolmogorov-Smirnov (KS) untuk memeriksa deviasi maksimum: memastikan pembaca mampu mengukur jarak vertikal terbesar antara kurva empiris dan teoretis.</li><li>Fokus prosedur (3 langkah): Cari selisih absolut terbesar $D$.</li><li>Batasan pembahasan: Tidak mencakup tabel koreksi Lilliefors untuk parameter terestimasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik KS $D = \max_t |F_n(t) - F(t)|$ menguji kesesuaian distribusi secara non-parametrik terhadap data lengkap tanpa pengelompokan kelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung CDF empiris $F_n(t)$ dan teoretis $F(t)$ di setiap titik gagal; 2. Cari selisih absolut terbesar $D$; 3. Bandingkan dengan nilai kritis $D_{\alpha}$ (tolak jika $D > D_{\alpha}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di seluruh titik, selisih maksimum terukur $D = 0{,}18$ sementara nilai kritis ($n=20, \alpha=0{,}05$) adalah $D_{crit} = 0{,}294$. Apa keputusannya? <em>Kunci singkat:</em> Gagal menolak distribusi ($0{,}18 \le 0{,}294$, cocok).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel koreksi Lilliefors untuk parameter terestimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengantar format tabel Nevada Chart untuk data penjualan-klaim</em>, subbab ini menjadi fondasi langsung untuk <em>Uji Anderson-Darling (AD) yang sensitif terhadap ekor distribusi</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira uji KS selalu paling peka terhadap ketidaksesuaian di ekor kiri bawah $B_1$–$B_5$.</p>

  </details>

  <details>
  <summary><h3>B. Uji Anderson-Darling (AD) yang sensitif terhadap ekor distribusi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengutamakan akurasi model di area kegagalan dini dan akhir umur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengutamakan akurasi model di area kegagalan dini dan akhir umur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji Anderson-Darling (AD) yang sensitif terhadap ekor distribusi: memastikan pembaca mampu mengutamakan akurasi model di area kegagalan dini dan akhir umur.</li><li>Fokus prosedur (3 langkah): Bandingkan statistik AD (semakin kecil semakin baik).</li><li>Batasan pembahasan: Tidak menurunkan rumus bobot integral Anderson-Darling.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari KS yang memberi bobot sama di seluruh rentang, Anderson-Darling memberi bobot besar pada ekor distribusi sehingga sangat tepat untuk analisis keandalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jalankan uji AD pada semua kandidat distribusi (Weibull, lognormal, eksponensial, normal); 2. Bandingkan statistik AD (semakin kecil semakin baik); 3. Pastikan tak ada pola visual menyimpang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai AD terhitung: Weibull $= 0{,}42$, Lognormal $= 0{,}85$, Eksponensial $= 2{,}10$. Model mana yang paling unggul? <em>Kunci singkat:</em> Weibull ($0{,}42$ paling kecil).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus bobot integral Anderson-Darling.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji Kolmogorov-Smirnov (KS) untuk memeriksa deviasi maksimum</em>, subbab ini menjadi fondasi langsung untuk <em>Uji chi-square untuk data terkelompok dalam interval</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan statistik AD mentah lintas jumlah parameter berbeda tanpa memperhatikan AIC/BIC.</p>

  </details>

  <details>
  <summary><h3>C. Uji chi-square untuk data terkelompok dalam interval</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan frekuensi gagal aktual dan teoretis pada histogram besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan frekuensi gagal aktual dan teoretis pada histogram besar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji chi-square untuk data terkelompok dalam interval: memastikan pembaca mampu membandingkan frekuensi gagal aktual dan teoretis pada histogram besar.</li><li>Fokus prosedur (3 langkah): Hitung $(O_i - E_i)^2 / E_i$ tiap kelas dan jumlahkan.</li><li>Batasan pembahasan: Tidak cocok untuk sampel sangat kecil ($n < 30$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik $\chi^2 = \sum \frac{(O_i - E_i)^2}{E_i}$ membandingkan jumlah observasi aktual ($O_i$) dan harapan teoretis ($E_i$) dengan syarat umum $E_i \ge 5$ per kelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi sumbu waktu ke beberapa interval kelas (pastikan $E_i \ge 5$); 2. Hitung $(O_i - E_i)^2 / E_i$ tiap kelas dan jumlahkan; 3. Bandingkan dengan tabel $\chi^2_{\alpha, df}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu kelas memiliki $O = 12$ dan $E = 10$, berapa kontribusinya ke $\chi^2$? <em>Kunci singkat:</em> $(12 - 10)^2 / 10 = 0{,}40$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak cocok untuk sampel sangat kecil ($n < 30$).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji Anderson-Darling (AD) yang sensitif terhadap ekor distribusi</em>, subbab ini menjadi fondasi langsung untuk <em>Peran plot probabilitas dan QQ-plot dalam validasi visual</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi uji chi-square dengan banyak sel kosong atau bernilai harapan $E_i < 2$.</p>

  </details>

  <details>
  <summary><h3>D. Peran plot probabilitas dan QQ-plot dalam validasi visual</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menangkap cacat model yang sering tersembunyi di balik angka uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap cacat model yang sering tersembunyi di balik angka uji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran plot probabilitas dan QQ-plot dalam validasi visual: memastikan pembaca mampu menangkap cacat model yang sering tersembunyi di balik angka uji.</li><li>Fokus prosedur (3 langkah): Periksa setiap titik terpencil (outlier) kembali ke laporan fisik.</li><li>Batasan pembahasan: Tidak mencakup regresi robust Huber.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plot probabilitas langsung memperlihatkan kelengkungan (tanda $\gamma$ atau multi-modal), outlier titik tunggal, maupun pola tangga akibat pembulatan data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati kelurusan titik dari ekor kiri hingga kanan; 2. Periksa setiap titik terpencil (outlier) kembali ke laporan fisik; 3. Jangan membuang outlier tanpa alasan teknis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga belas titik sejajar lurus di plot Weibull namun 1 titik jatuh jauh di awal ($t=10\text{ jam}$). Apa tindakan pertama? <em>Kunci singkat:</em> Periksa laporan fisik apakah unit tersebut cacat rakit/transportasi (infant mortality).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi robust Huber.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji chi-square untuk data terkelompok dalam interval</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa fisika kegagalan tetap mengalahkan angka skor statistik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik outlier secara sepihak agar garis statistik tampak rapi.</p>

  </details>

  <details>
  <summary><h3>E. Mengapa fisika kegagalan tetap mengalahkan angka skor statistik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memadukan bukti kuantitatif dengan pemahaman rekayasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memadukan bukti kuantitatif dengan pemahaman rekayasa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa fisika kegagalan tetap mengalahkan angka skor statistik: memastikan pembaca mampu memadukan bukti kuantitatif dengan pemahaman rekayasa.</li><li>Fokus prosedur (3 langkah): Gunakan uji statistik untuk membedakan kandidat yang tersisa.</li><li>Batasan pembahasan: Tidak membahas pendekatan multimodel averaging.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sampel kecil, distribusi yang salah bisa saja meraih skor p-value tinggi secara kebetulan; model akhir wajib masuk akal secara fisik untuk ekstrapolasi masa depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saring kandidat distribusi berdasarkan mekanisme degradasi; 2. Gunakan uji statistik untuk membedakan kandidat yang tersisa; 3. Dokumentasikan alasan pemilihan model.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Distribusi normal mendapat AD sedikit lebih baik daripada Weibull pada 12 bantalan aus, tetapi memprediksi peluang gagal $t<0$ sebesar $3\%$. Mana yang dipilih? <em>Kunci singkat:</em> Weibull karena domain fisiknya strictly positive ($t > 0$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pendekatan multimodel averaging.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran plot probabilitas dan QQ-plot dalam validasi visual</em>, subbab ini menjadi fondasi langsung untuk <em>Keandalan sistem seri dari dua komponen Weibull berbeda</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih distribusi secara buta hanya berdasarkan peringkat otomatis tombol best-fit di perangkat lunak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Pemodelan sistem seri dan paralel dengan distribusi Weibull</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemodelan sistem seri dan paralel dengan distribusi Weibull melalui rangkaian materi: Keandalan sistem seri dari dua komponen Weibull berbeda, Mengidentifikasi laju gagal sistem seri dengan competing risks, Keandalan sistem paralel aktif Weibull, Perbandingan umur $B_{10}$ sistem seri vs paralel, Pengantar simulasi Monte Carlo untuk sistem kompleks.</p>

  <details>
  <summary><h3>A. Keandalan sistem seri dari dua komponen Weibull berbeda</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kurva gagal total ketika $\beta$ dan $\eta$ tiap komponen tak sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kurva gagal total ketika $\beta$ dan $\eta$ tiap komponen tak sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Keandalan sistem seri dari dua komponen Weibull berbeda: memastikan pembaca mampu menghitung kurva gagal total ketika $\beta$ dan $\eta$ tiap komponen tak sama.</li><li>Fokus prosedur (3 langkah): Kalikan keduanya untuk memperoleh $R_s(t)$.</li><li>Batasan pembahasan: Tidak membahas mode gagal bersaing saling bergantung.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk komponen seri saling bebas, $R_s(t) = \exp\left[-\left(\frac{t}{\eta_1}\right)^{\beta_1} - \left(\frac{t}{\eta_2}\right)^{\beta_2}\right]$; bila $\beta_1 = \beta_2 = \beta$, maka $\eta_s = (\eta_1^{-\beta} + \eta_2^{-\beta})^{-1/\beta}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi $R_1(t)$ dan $R_2(t)$ pada tiap titik waktu misi; 2. Kalikan keduanya untuk memperoleh $R_s(t)$; 3. Cek komponen mana yang paling cepat menekan $R_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua komponen identik Weibull ($\beta=2, \eta=1000\text{ jam}$) dipasang seri. Berapa $\eta_s$ sistemnya? <em>Kunci singkat:</em> $(2 \times 1000^{-2})^{-1/2} = 1000/\sqrt{2} \approx 707{,}1\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode gagal bersaing saling bergantung.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa fisika kegagalan tetap mengalahkan angka skor statistik</em>, subbab ini menjadi fondasi langsung untuk <em>Mengidentifikasi laju gagal sistem seri dengan competing risks</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi $\eta$ dengan jumlah komponen pada $\beta 
e 1$ (membagi $n$ hanya sah bila $\beta = 1$).</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi laju gagal sistem seri dengan competing risks</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan dampak setiap mode gagal berbeda pada satu komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan dampak setiap mode gagal berbeda pada satu komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengidentifikasi laju gagal sistem seri dengan competing risks: memastikan pembaca mampu memisahkan dampak setiap mode gagal berbeda pada satu komponen.</li><li>Fokus prosedur (3 langkah): Hitung $R_{\text{segel}}(t)$ dan $R_{\text{bantalan}}(t)$.</li><li>Batasan pembahasan: Tidak membahas analisis multi-modal lanjutan Buku 03.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu pompa bisa gagal karena bocor segel (mode 1) atau aus bantalan (mode 2) secara independen, keandalan keseluruhan adalah perkalian keduanya (seri secara fungsional).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fit parameter Weibull tiap mode secara terpisah (mode lain ditandai sensor kanan); 2. Hitung $R_{\text{segel}}(t)$ dan $R_{\text{bantalan}}(t)$; 3. Kalikan untuk $R_{\text{pompa}}(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $t=5000\text{ jam}$, $R_{\text{segel}} = 0{,}90$ dan $R_{\text{bantalan}} = 0{,}80$. Berapa keandalan pompa dan mode mana yang dominan menekan? <em>Kunci singkat:</em> $R = 0{,}72$; bantalan lebih dominan ($F=20\%$ vs $10\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis multi-modal lanjutan Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Keandalan sistem seri dari dua komponen Weibull berbeda</em>, subbab ini menjadi fondasi langsung untuk <em>Keandalan sistem paralel aktif Weibull</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan seluruh kegagalan berbeda ke satu kurva tunggal sehingga tak terlihat mode mana yang harus diperbaiki.</p>

  </details>

  <details>
  <summary><h3>C. Keandalan sistem paralel aktif Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung peningkatan umur akibat redundansi saat laju gagal naik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan umur akibat redundansi saat laju gagal naik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Keandalan sistem paralel aktif Weibull: memastikan pembaca mampu menghitung peningkatan umur akibat redundansi saat laju gagal naik.</li><li>Fokus prosedur (3 langkah): Kalikan semua $F_i(t)$.</li><li>Batasan pembahasan: Tidak mencakup sistem pembagian beban (load sharing).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua cabang paralel independen Weibull, $R_p(t) = 1 - [1 - R_1(t)][1 - R_2(t)]$; berbeda dari eksponensial, laju gagal efektif sistem paralel wear-out juga meningkat terhadap waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi $F_i(t) = 1 - e^{-(t/\eta_i)^{\beta_i}}$ tiap cabang; 2. Kalikan semua $F_i(t)$; 3. Kurangkan dari $1$ untuk mendapatkan $R_p(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua unit identik ($\beta=2, \eta=1000\text{ jam}$) paralel diuji pada $t = 500\text{ jam}$ ($R = e^{-0{,}25} \approx 0{,}7788$). Berapa $R_p(500)$? <em>Kunci singkat:</em> $1 - (1 - 0{,}7788)^2 \approx 0{,}9511$ ($95{,}11\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem pembagian beban (load sharing).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengidentifikasi laju gagal sistem seri dengan competing risks</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan umur $B_{10}$ sistem seri vs paralel</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira $\text{MTTF}$ sistem paralel Weibull dapat dihitung memakai rumus eksponensial $1{,}5/\lambda$.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan umur $B_{10}$ sistem seri vs paralel</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu melihat dampak langsung konfigurasi pada batas garansi produk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat dampak langsung konfigurasi pada batas garansi produk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbandingan umur $B_{10}$ sistem seri vs paralel: memastikan pembaca mampu melihat dampak langsung konfigurasi pada batas garansi produk.</li><li>Fokus prosedur (3 langkah): Evaluasi nilai $R(t)$ seri dan paralel pada waktu tersebut.</li><li>Batasan pembahasan: Tidak membahas optimasi biaya redundansi multi-tahap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyusun dua komponen seri menurunkan umur $B_{10}$ cukup tajam, sedangkan paralel aktif mendorong $B_{10}$ naik drastis terutama saat $\beta$ tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $B_{10}$ satu komponen dasar; 2. Evaluasi nilai $R(t)$ seri dan paralel pada waktu tersebut; 3. Cari umur di mana $R_s$ dan $R_p$ sama dengan $0{,}90$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $R(500) = 0{,}90$ untuk 1 unit, berapa $R(500)$ untuk 2 unit seri vs 2 unit paralel? <em>Kunci singkat:</em> Seri $0{,}81$ ($81\%$); paralel $0{,}99$ ($99\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi biaya redundansi multi-tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Keandalan sistem paralel aktif Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Pengantar simulasi Monte Carlo untuk sistem kompleks</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim garansi sistem paralel sama dengan 2 kali garansi satu unit tunggal.</p>

  </details>

  <details>
  <summary><h3>E. Pengantar simulasi Monte Carlo untuk sistem kompleks</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengatasi sistem yang tak memiliki rumus analitik tertutup sederhana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengatasi sistem yang tak memiliki rumus analitik tertutup sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pengantar simulasi Monte Carlo untuk sistem kompleks: memastikan pembaca mampu mengatasi sistem yang tak memiliki rumus analitik tertutup sederhana.</li><li>Fokus prosedur (3 langkah): Evaluasi waktu gagal sistem berdasarkan logika RBD.</li><li>Batasan pembahasan: Tidak mencakup kode Python simulasi kompleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat sistem menggabungkan berbagai distribusi (Weibull, lognormal, gamma) serta perawatan dan standby, simulasi Monte Carlo membangkitkan ribuan riwayat acak untuk mengestimasi $R(t)$ dan MTBF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangkitkan sampel acak waktu gagal tiap komponen sesuai distribusinya; 2. Evaluasi waktu gagal sistem berdasarkan logika RBD; 3. Ulangi ribuan kali lalu hitung distribusi hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $10.000$ simulasi misi $1000\text{ jam}$, sistem berhasil bertahan pada $9650$ iterasi. Berapa estimasi $R(1000)$? <em>Kunci singkat:</em> $9650 / 10.000 = 0{,}965$ ($96{,}5\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kode Python simulasi kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan umur $B_{10}$ sistem seri vs paralel</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep age-based replacement pada distribusi wear-out ($\beta > 1$)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan hanya 10 iterasi Monte Carlo sehingga hasilnya berfluktuasi liar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Optimasi jadwal penggantian preventif berbasis distribusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Optimasi jadwal penggantian preventif berbasis distribusi melalui rangkaian materi: Konsep age-based replacement pada distribusi wear-out ($\beta > 1$), Penggantian blok (block replacement) untuk komponen massal, Menentukan umur ganti optimal menggunakan kurva biaya, Sensitivitas rasio biaya $C_f / C_p$ terhadap interval optimal, Evaluasi dampak perawatan tidak sempurna (imperfect PM).</p>

  <details>
  <summary><h3>A. Konsep age-based replacement pada distribusi wear-out ($\beta > 1$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan biaya ganti preventif ($C_p$) dan biaya gagal ($C_f$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan biaya ganti preventif ($C_p$) dan biaya gagal ($C_f$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep age-based replacement pada distribusi wear-out ($\beta > 1$): memastikan pembaca mampu menyeimbangkan biaya ganti preventif ($C_p$) dan biaya gagal ($C_f$).</li><li>Fokus prosedur (3 langkah): Evaluasi fungsi biaya rata-rata per jam $c(T) = \frac{C_p R(T) + C_f F(T)}{\int_0^T R(t)\,dt}$.</li><li>Batasan pembahasan: Tidak membahas optimasi interval inspeksi CBM.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada penggantian berbasis umur $T$, biaya rata-rata per unit waktu diminimalkan dengan menyeimbangkan risiko gagal mendadak mahal ($C_f$) terhadap penggantian dini unit masih sehat ($C_p < C_f$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan komponen memiliki $\beta > 1$ dan $C_f > C_p$; 2. Evaluasi fungsi biaya rata-rata per jam $c(T) = \frac{C_p R(T) + C_f F(T)}{\int_0^T R(t)\,dt}$; 3. Cari nilai $T^*$ terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya gagal $C_f =$ USD $5000$ dan ganti preventif $C_p =$ USD $1000$. Jika $\beta = 1{,}0$ (konstan), apakah ada $T^*$ optimal berhingga? <em>Kunci singkat:</em> Tidak, karena laju gagal tak pernah meningkat ($T^* \to \infty$, run-to-failure lebih murah).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi interval inspeksi CBM.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengantar simulasi Monte Carlo untuk sistem kompleks</em>, subbab ini menjadi fondasi langsung untuk <em>Penggantian blok (block replacement) untuk komponen massal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan age-based replacement meski $C_p \ge C_f$ atau $\beta \le 1$.</p>

  </details>

  <details>
  <summary><h3>B. Penggantian blok (block replacement) untuk komponen massal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengganti seluruh populasi pada jadwal kalender sama demi efisiensi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti seluruh populasi pada jadwal kalender sama demi efisiensi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Penggantian blok (block replacement) untuk komponen massal: memastikan pembaca mampu mengganti seluruh populasi pada jadwal kalender sama demi efisiensi.</li><li>Fokus prosedur (3 langkah): Hitung ekspektasi jumlah gagal selama interval $T$.</li><li>Batasan pembahasan: Tidak mencakup fungsi pembaruan renewal equation analitik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Block replacement mengganti seluruh komponen (mis. lampu pabrik atau sabuk mesin) bersamaan pada interval tetap $T$ agar menghemat biaya mobilisasi kru meski beberapa unit baru diganti saat gagal dini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan biaya mobilisasi satu per satu vs penggantian massal; 2. Hitung ekspektasi jumlah gagal selama interval $T$; 3. Evaluasi total biaya per unit waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti $100$ lampu sekaligus berbiaya USD 15/unit dibanding USD 60/unit bila darurat satu per satu. Berapa persen hemat biaya pengerjaan? <em>Kunci singkat:</em> $((60 - 15)/60)\times 100\% = 75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fungsi pembaruan renewal equation analitik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep age-based replacement pada distribusi wear-out ($\beta > 1$)</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan umur ganti optimal menggunakan kurva biaya</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai block replacement untuk aset mahal yang umurnya sangat bervariasi.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan umur ganti optimal menggunakan kurva biaya</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca titik minimum biaya per jam dan zona toleransi praktis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca titik minimum biaya per jam dan zona toleransi praktis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan umur ganti optimal menggunakan kurva biaya: memastikan pembaca mampu membaca titik minimum biaya per jam dan zona toleransi praktis.</li><li>Fokus prosedur (3 langkah): Identifikasi nilai $T^*$ terendah.</li><li>Batasan pembahasan: Tidak membahas optimasi multivariat persediaan suku cadang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva biaya per jam $c(T)$ biasanya cukup datar di sekitar titik minimum $T^*$, memberi fleksibilitas bagi tim produksi untuk menyelaraskan jadwal PM dengan henti pabrik terencana.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $c(T)$ untuk beberapa kandidat umur $T$; 2. Identifikasi nilai $T^*$ terendah; 3. Geser sedikit ke jadwal shutdown pabrik terdekat tanpa lonjakan biaya berarti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai $c(T)$ pada $T=4000\text{ jam}$ adalah USD $1{,}02$/jam, $T=5000$ USD $1{,}00$/jam, dan $T=6000$ USD $1{,}03$/jam. Jadwal mana dipilih bila shutdown tiap $4000\text{ jam}$? <em>Kunci singkat:</em> $4000\text{ jam}$ karena hanya berselisih $2\%$ dari minimum.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi multivariat persediaan suku cadang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Penggantian blok (block replacement) untuk komponen massal</em>, subbab ini menjadi fondasi langsung untuk <em>Sensitivitas rasio biaya $C_f / C_p$ terhadap interval optimal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan jalur produksi khusus di luar jadwal shutdown hanya demi mengejar perbedaan biaya $1\%$.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas rasio biaya $C_f / C_p$ terhadap interval optimal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa downtime mahal menuntut interval PM lebih pendek.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa downtime mahal menuntut interval PM lebih pendek.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Sensitivitas rasio biaya $C_f / C_p$ terhadap interval optimal: memastikan pembaca mampu memahami mengapa downtime mahal menuntut interval PM lebih pendek.</li><li>Fokus prosedur (3 langkah): Ulangi perhitungan bila tarif downtime berubah.</li><li>Batasan pembahasan: Tidak membahas derivasi tabel faktor Glasser.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi rasio $C_f / C_p$ (akibat dampak downtime atau keselamatan besar), semakin dini umur ganti optimal $T^*$ bergeser ke kiri untuk menekan peluang gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio $C_f / C_p$ secara realistis (termasuk rugi produksi); 2. Ulangi perhitungan bila tarif downtime berubah; 3. Perbarui jadwal PM saat dampak bisnis meningkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rasio $C_f/C_p$ naik dari $3$ menjadi $10$, bagaimana perubahan $T^*$ optimal? <em>Kunci singkat:</em> $T^*$ bergeser lebih pendek (lebih konservatif) untuk menghindari risiko gagal mahal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derivasi tabel faktor Glasser.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan umur ganti optimal menggunakan kurva biaya</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi dampak perawatan tidak sempurna (imperfect PM)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memasukkan harga beli suku cadang ke $C_f$ tanpa memasukkan rugi produksi saat berhenti.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi dampak perawatan tidak sempurna (imperfect PM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bahwa perbaikan tidak selalu mengembalikan aset ke kondisi baru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahwa perbaikan tidak selalu mengembalikan aset ke kondisi baru.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi dampak perawatan tidak sempurna (imperfect PM): memastikan pembaca mampu memahami bahwa perbaikan tidak selalu mengembalikan aset ke kondisi baru.</li><li>Fokus prosedur (3 langkah): Audit kualitas prosedur perbaikan dan torsi perakitan.</li><li>Batasan pembahasan: Tidak mencakup model Kijima virtual age rinci.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbaikan lapangan sering hanya memulihkan aset sebagian (minimal repair atau virtual age), bukan as-good-as-new sempurna, sehingga jadwal PM terlalu agresif justru meningkatkan risiko.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau apakah MTBF memendek setelah tiap overhaul; 2. Audit kualitas prosedur perbaikan dan torsi perakitan; 3. Sesuaikan model ke perbaikan tak sempurna bila data membuktikan penurunan umur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Interval antar-gagal berturut-turut tercatat $5000, 4200, 3500, 2800\text{ jam}$. Apa indikasinya? <em>Kunci singkat:</em> Degradasi kumulatif / perbaikan tidak sempurna sehingga asumsi as-good-as-new tidak berlaku.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model Kijima virtual age rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sensitivitas rasio biaya $C_f / C_p$ terhadap interval optimal</em>, subbab ini menjadi fondasi langsung untuk <em>Fungsi probabilitas perbaikan $M(t)$ dan waktu median MTTR</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap mengasumsikan setiap overhaul mengembalikan keandalan mesin ke $100\%$ seperti keluar pabrik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Distribusi waktu perbaikan (maintainability) dan lognormal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Distribusi waktu perbaikan (maintainability) dan lognormal melalui rangkaian materi: Fungsi probabilitas perbaikan $M(t)$ dan waktu median MTTR, Menghitung waktu perbaikan maksimum $M_{ct}$ ($90\%$ atau $95\%$), Memisahkan waktu perbaikan aktif dari waktu tunda logistik, Perbandingan maintainability antara desain modular dan monolitik, Pengaruh ketersediaan stok suku cadang pada ketersediaan operasional.</p>

  <details>
  <summary><h3>A. Fungsi probabilitas perbaikan $M(t)$ dan waktu median MTTR</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung peluang perbaikan selesai dalam batas waktu tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang perbaikan selesai dalam batas waktu tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Fungsi probabilitas perbaikan $M(t)$ dan waktu median MTTR: memastikan pembaca mampu menghitung peluang perbaikan selesai dalam batas waktu tertentu.</li><li>Fokus prosedur (3 langkah): Estimasi $\mu$ dan $s$.</li><li>Batasan pembahasan: Tidak membahas alokasi waktu perbaikan antar teknisi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Maintainability $M(t)$ adalah peluang item dapat dipulihkan dalam waktu $\le t$ pada kondisi perawatan standar; distribusi lognormal paling umum dipakai karena waktu perbaikan miring kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transformasikan data durasi perbaikan ke $\ln(t)$; 2. Estimasi $\mu$ dan $s$; 3. Hitung $M(t) = \Phi\left(\frac{\ln t - \mu}{s}\right)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan memiliki parameter lognormal $\mu = 1{,}0$ dan $s = 0{,}5$. Berapa peluang perbaikan selesai dalam $t = e^{1{,}5} \approx 4{,}48\text{ jam}$? <em>Kunci singkat:</em> $z = (1{,}5 - 1{,}0)/0{,}5 = 1{,}0 \implies M \approx 84{,}13\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas alokasi waktu perbaikan antar teknisi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi dampak perawatan tidak sempurna (imperfect PM)</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung waktu perbaikan maksimum $M_{ct}$ ($90\%$ atau $95\%$)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata aritmetika tanpa memeriksa ekor panjang kasus tunggu suku cadang langka.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung waktu perbaikan maksimum $M_{ct}$ ($90\%$ atau $95\%$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menetapkan batas SLA pemulihan yang realistis bagi pelanggan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas SLA pemulihan yang realistis bagi pelanggan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung waktu perbaikan maksimum $M_{ct}$ ($90\%$ atau $95\%$): memastikan pembaca mampu menetapkan batas SLA pemulihan yang realistis bagi pelanggan.</li><li>Fokus prosedur (3 langkah): Substitusikan ke $\exp(\mu + z_p s)$.</li><li>Batasan pembahasan: Tidak mencakup pemodelan antrean kru perbaikan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu perbaikan persentil ke-$p$ ($M_{ct}$) adalah $t_p = \exp(\mu + z_p s)$, menunjukkan durasi di mana $90\%$ atau $95\%$ gangguan pasti selesai ditangani.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan persentil target SLA (mis. $95\% \implies z = 1{,}645$); 2. Substitusikan ke $\exp(\mu + z_p s)$; 3. Bandingkan dengan komitmen waktu kontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\mu = 1{,}0$ dan $s = 0{,}5$, berapa waktu perbaikan $95\%$ ($M_{ct,95}$)? <em>Kunci singkat:</em> $e^{1{,}0 + 1{,}645(0{,}5)} = e^{1{,}8225} \approx 6{,}19\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan antrean kru perbaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Fungsi probabilitas perbaikan $M(t)$ dan waktu median MTTR</em>, subbab ini menjadi fondasi langsung untuk <em>Memisahkan waktu perbaikan aktif dari waktu tunda logistik</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan batas pemulihan SLA sama dengan median MTTR ($2{,}72\text{ jam}$) sehingga separuh kasus melanggar kontrak.</p>

  </details>

  <details>
  <summary><h3>C. Memisahkan waktu perbaikan aktif dari waktu tunda logistik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan apakah hambatan ada pada keterampilan teknisi atau rantai pasok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan apakah hambatan ada pada keterampilan teknisi atau rantai pasok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Memisahkan waktu perbaikan aktif dari waktu tunda logistik: memastikan pembaca mampu menemukan apakah hambatan ada pada keterampilan teknisi atau rantai pasok.</li><li>Fokus prosedur (3 langkah): Hitung rata-rata tiap segmen waktu.</li><li>Batasan pembahasan: Tidak membahas optimasi lokasi gudang suku cadang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Waktu henti total (MDT) terdiri dari waktu deteksi, tunggu suku cadang, tunggu teknisi, dan waktu perbaikan aktif; memisahkannya menunjukkan di mana investasi memberi hasil terbesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekam timestamp setiap transisi status tiket kerja; 2. Hitung rata-rata tiap segmen waktu; 3. Atasi segmen penyumbang durasi terbesar terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari rata-rata MDT $10\text{ jam}$: deteksi $1\text{ jam}$, tunggu suku cadang $6\text{ jam}$, perbaikan aktif $3\text{ jam}$. Berapa persen waktu yang habis untuk logistik? <em>Kunci singkat:</em> $(6 / 10)\times 100\% = 60\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi lokasi gudang suku cadang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung waktu perbaikan maksimum $M_{ct}$ ($90\%$ atau $95\%$)</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan maintainability antara desain modular dan monolitik</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Melatih teknisi mempercepat perbaikan aktif padahal $60\%$ downtime habis menunggu pengiriman suku cadang.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan maintainability antara desain modular dan monolitik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengkuantifikasi manfaat desain cepat ganti (plug-and-play).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi manfaat desain cepat ganti (plug-and-play).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbandingan maintainability antara desain modular dan monolitik: memastikan pembaca mampu mengkuantifikasi manfaat desain cepat ganti (plug-and-play).</li><li>Fokus prosedur (3 langkah): Hitung dampak penurunan MTTR terhadap ketersediaan $A_i$.</li><li>Batasan pembahasan: Tidak membahas detail rancangan konektor mekanik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Desain modular memangkas MTTR drastis dan mengurangi risiko human error karena teknisi cukup mengganti satu modul utuh (LRU) lalu memperbaikinya di bengkel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan waktu bongkar-pasang modul vs perbaikan komponen di lokasi; 2. Hitung dampak penurunan MTTR terhadap ketersediaan $A_i$; 3. Evaluasi tambahan biaya stok modul cadangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti modul memangkas MTTR dari $8\text{ jam}$ ke $1\text{ jam}$ pada $\text{MTBF}=199\text{ jam}$. Bandingkan $A_i$ keduanya. <em>Kunci singkat:</em> $199/207 \approx 96{,}1\%$ naik menjadi $199/200 = 99{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail rancangan konektor mekanik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Memisahkan waktu perbaikan aktif dari waktu tunda logistik</em>, subbab ini menjadi fondasi langsung untuk <em>Pengaruh ketersediaan stok suku cadang pada ketersediaan operasional</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi desain modular hanya dari kenaikan harga modul tanpa menghitung kenaikan ketersediaan sistem.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh ketersediaan stok suku cadang pada ketersediaan operasional</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan teori distribusi gagal dengan jumlah cadangan di gudang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan teori distribusi gagal dengan jumlah cadangan di gudang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Pengaruh ketersediaan stok suku cadang pada ketersediaan operasional: memastikan pembaca mampu menghubungkan teori distribusi gagal dengan jumlah cadangan di gudang.</li><li>Fokus prosedur (3 langkah): Evaluasi peluang kumulatif Poisson.</li><li>Batasan pembahasan: Tidak mencakup model optimasi inventori multi-echelon METRIC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk laju gagal konstan dan waktu tunggu pengisian $L$, distribusi Poisson menentukan peluang stok habis (stockout) sehingga jumlah cadangan minimum dapat dihitung terukur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata pemakaian suku cadang selama lead time ($\mu = \lambda L$); 2. Evaluasi peluang kumulatif Poisson; 3. Pilih jumlah stok $s$ yang mencapai tingkat layanan target (mis. $95\%$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rata-rata kebutuhan selama lead time adalah $\mu = 1$ unit dan disimpan stok $s = 2$ unit, berapa peluang tidak kehabisan stok? <em>Kunci singkat:</em> $P(X \le 2) = e^{-1}(1 + 1 + 0{,}5) \approx 0{,}9197$ ($91{,}97\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model optimasi inventori multi-echelon METRIC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan maintainability antara desain modular dan monolitik</em>, subbab ini menjadi fondasi langsung untuk <em>Membandingkan dua rata-rata waktu gagal (uji rasio F eksponensial)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan stok cadangan hanya berdasarkan tebakan intuitif tanpa menghitung lead time pengiriman.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Uji hipotesis dan perbandingan keandalan dua desain</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Uji hipotesis dan perbandingan keandalan dua desain melalui rangkaian materi: Membandingkan dua rata-rata waktu gagal (uji rasio F eksponensial), Uji tumpang tindih kontur kepercayaan Weibull (contour plot), Uji non-parametrik Mann-Whitney saat distribusi tak diketahui, Perbedaan signifikansi statistik dan signifikansi rekayasa, Menentukan ukuran sampel uji perbandingan (power analysis).</p>

  <details>
  <summary><h3>A. Membandingkan dua rata-rata waktu gagal (uji rasio F eksponensial)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan apakah desain baru benar-benar lebih andal secara statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan apakah desain baru benar-benar lebih andal secara statistik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membandingkan dua rata-rata waktu gagal (uji rasio F eksponensial): memastikan pembaca mampu membuktikan apakah desain baru benar-benar lebih andal secara statistik.</li><li>Fokus prosedur (3 langkah): Hitung rasio $F$.</li><li>Batasan pembahasan: Tidak mencakup penurunan rumus distribusi rasio F.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada dua distribusi eksponensial independen dengan estimasi $\widehat{\text{MTBF}}_1$ dan $\widehat{\text{MTBF}}_2$, rasio $F = \widehat{\text{MTBF}}_2 / \widehat{\text{MTBF}}_1$ dibandingkan dengan nilai kritis distribusi $F_{2r_1, 2r_2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ajukan hipotesis nol $H_0: \text{MTBF}_1 = \text{MTBF}_2$; 2. Hitung rasio $F$; 3. Simpulkan peningkatan signifikan hanya bila $F$ melampaui nilai kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Desain lama punya $\widehat{\text{MTBF}}_1 = 1000\text{ jam}$ ($r=5$) dan desain baru $\widehat{\text{MTBF}}_2 = 1200\text{ jam}$ ($r=5$). Mengapa selisih $20\%$ belum tentu signifikan? <em>Kunci singkat:</em> Karena sampel $r=5$ memiliki selang kepercayaan lebar yang tumpang tindih.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penurunan rumus distribusi rasio F.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Pengaruh ketersediaan stok suku cadang pada ketersediaan operasional</em>, subbab ini menjadi fondasi langsung untuk <em>Uji tumpang tindih kontur kepercayaan Weibull (contour plot)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengklaim desain baru 20% lebih unggul dari perbandingan titik rata-rata 5 kegagalan saja.</p>

  </details>

  <details>
  <summary><h3>B. Uji tumpang tindih kontur kepercayaan Weibull (contour plot)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan $(\beta, \eta)$ dua desain secara visual dan simultan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $(\beta, \eta)$ dua desain secara visual dan simultan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji tumpang tindih kontur kepercayaan Weibull (contour plot): memastikan pembaca mampu membandingkan $(\beta, \eta)$ dua desain secara visual dan simultan.</li><li>Fokus prosedur (3 langkah): Periksa apakah kedua elips terpisah atau bertumpuk.</li><li>Batasan pembahasan: Tidak membahas perbandingan tiga atau lebih grup sekaligus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua populasi Weibull dinyatakan berbeda secara statistik pada tingkat kepercayaan tertentu jika kontur elips gabungan $(\beta, \eta)$ keduanya tidak saling berpotongan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun kontur LR 90% atau 95% untuk kedua populasi; 2. Periksa apakah kedua elips terpisah atau bertumpuk; 3. Evaluasi apakah perbedaan terjadi di $\beta$, $\eta$, atau keduanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kontur desain A dan B terpisah jauh di sumbu $\eta$ namun sejajar di sumbu $\beta$. Apa maknanya? <em>Kunci singkat:</em> Mekanisme gagal sama ($\beta$ serupa), tetapi umur desain B lebih panjang ($\eta$ naik signifikan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan tiga atau lebih grup sekaligus.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membandingkan dua rata-rata waktu gagal (uji rasio F eksponensial)</em>, subbab ini menjadi fondasi langsung untuk <em>Uji non-parametrik Mann-Whitney saat distribusi tak diketahui</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua nilai $\eta$ tanpa melihat bahwa nilai $\beta$ keduanya berbeda drastis.</p>

  </details>

  <details>
  <summary><h3>C. Uji non-parametrik Mann-Whitney saat distribusi tak diketahui</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan umur dua grup tanpa memaksa asumsi distribusi parametrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan umur dua grup tanpa memaksa asumsi distribusi parametrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Uji non-parametrik Mann-Whitney saat distribusi tak diketahui: memastikan pembaca mampu membandingkan umur dua grup tanpa memaksa asumsi distribusi parametrik.</li><li>Fokus prosedur (3 langkah): Hitung statistik jumlah peringkat $U$.</li><li>Batasan pembahasan: Tidak membahas uji log-rank untuk data tersensor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data lengkap tanpa sensor yang menyimpang jauh dari normal maupun Weibull, uji peringkat Mann-Whitney memeriksa apakah satu grup cenderung memiliki umur lebih panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gabungkan kedua kelompok data dan beri peringkat; 2. Hitung statistik jumlah peringkat $U$; 3. Evaluasi p-value untuk memutuskan perbedaan signifikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada dua grup masing-masing $n = 4$ unit, seluruh $4$ unit desain baru hidup lebih lama dari $4$ unit lama. Berapa peluang kebetulan hal itu? <em>Kunci singkat:</em> $1 / \binom{8}{4} = 1 / 70 \approx 0{,}0143$ ($1{,}43\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji log-rank untuk data tersensor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji tumpang tindih kontur kepercayaan Weibull (contour plot)</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan signifikansi statistik dan signifikansi rekayasa</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai uji-t parametrik standar pada data umur gagal kecil yang sangat miring ke kanan.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan signifikansi statistik dan signifikansi rekayasa</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan kenaikan kecil yang signifikan statistik tetap layak secara bisnis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan kenaikan kecil yang signifikan statistik tetap layak secara bisnis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan signifikansi statistik dan signifikansi rekayasa: memastikan pembaca mampu memastikan kenaikan kecil yang signifikan statistik tetap layak secara bisnis.</li><li>Fokus prosedur (3 langkah): Bandingkan manfaat dengan biaya implementasi.</li><li>Batasan pembahasan: Tidak membahas analisis nilai pelanggan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sampel sangat besar mampu membuat kenaikan kecil ($+1\%$) tampak signifikan secara statistik ($p < 0{,}05$) padahal tidak sebanding dengan biaya penggantian mesin atau desain ulang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa p-value sekaligus besar efek praktisnya (selisih jam umur atau penghematan biaya); 2. Bandingkan manfaat dengan biaya implementasi; 3. Tolak perubahan mahal yang efeknya terlalu kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perubahan material menaikkan MTTF dari $10.000$ ke $10.200\text{ jam}$ ($+2\%$, $p=0{,}01$) tetapi menaikkan biaya $40\%$. Apakah layak diterapkan? <em>Kunci singkat:</em> Tidak layak secara ekonomi karena kenaikan umur jauh di bawah kenaikan biaya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis nilai pelanggan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Uji non-parametrik Mann-Whitney saat distribusi tak diketahui</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan ukuran sampel uji perbandingan (power analysis)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melihat angka $p < 0{,}05$ lalu langsung menyetujui perubahan desain berbiaya tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan ukuran sampel uji perbandingan (power analysis)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu merencanakan pengujian agar mampu mendeteksi perbedaan yang ditargetkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merencanakan pengujian agar mampu mendeteksi perbedaan yang ditargetkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan ukuran sampel uji perbandingan (power analysis): memastikan pembaca mampu merencanakan pengujian agar mampu mendeteksi perbedaan yang ditargetkan.</li><li>Fokus prosedur (3 langkah): Tetapkan $\alpha = 0{,}05$ dan power $80\%$.</li><li>Batasan pembahasan: Tidak mencakup tabel ukuran sampel Weibull spesifik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji perbandingan dengan sampel terlalu kecil berisiko tinggi gagal mendeteksi desain yang sebenarnya lebih unggul (galat tipe II / $\beta_{\text{error}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rasio peningkatan minimum yang ingin dideteksi (mis. $1{,}5\times$); 2. Tetapkan $\alpha = 0{,}05$ dan power $80\%$; 3. Hitung jumlah kegagalan minimum sebelum uji dimulai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peningkatan target diperkecil dari $2{,}0\times$ menjadi $1{,}2\times$, bagaimana pengaruhnya ke jumlah sampel? <em>Kunci singkat:</em> Kebutuhan sampel uji melonjak drastis karena perbedaan makin halus.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel ukuran sampel Weibull spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan signifikansi statistik dan signifikansi rekayasa</em>, subbab ini menjadi fondasi langsung untuk <em>Estimasi keandalan empiris tanpa asumsi distribusi (Kaplan-Meier)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pengujian mahal tanpa analisis power sehingga hasilnya tidak konklusif.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Analisis non-parametrik: Kaplan-Meier dan Nelson-Aalen</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Analisis non-parametrik: Kaplan-Meier dan Nelson-Aalen melalui rangkaian materi: Estimasi keandalan empiris tanpa asumsi distribusi (Kaplan-Meier), Estimasi bahaya kumulatif dengan metode Nelson-Aalen, Keunggulan dan keterbatasan metode non-parametrik, Perbandingan dua kurva bertahan hidup dengan uji log-rank, Menggabungkan non-parametrik dan parametrik dalam satu laporan.</p>

  <details>
  <summary><h3>A. Estimasi keandalan empiris tanpa asumsi distribusi (Kaplan-Meier)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membangun kurva tangga $R(t)$ langsung dari data tersensor kanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kurva tangga $R(t)$ langsung dari data tersensor kanan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Estimasi keandalan empiris tanpa asumsi distribusi (Kaplan-Meier): memastikan pembaca mampu membangun kurva tangga $R(t)$ langsung dari data tersensor kanan.</li><li>Fokus prosedur (3 langkah): Catat jumlah berisiko hidup $n_i$ tepat sebelum $t_i$ dan jumlah gagal $d_i$.</li><li>Batasan pembahasan: Tidak membahas estimasi Greenwood untuk varians Kaplan-Meier.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimator Kaplan-Meier menghitung peluang bertahan sebagai perkalian bersyarat di tiap waktu gagal: $\hat{R}(t) = \prod_{t_i \le t} \left(1 - \frac{d_i}{n_i}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan waktu gagal unik $t_i$; 2. Catat jumlah berisiko hidup $n_i$ tepat sebelum $t_i$ dan jumlah gagal $d_i$; 3. Kalikan faktor $(1 - d_i/n_i)$ secara kumulatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga waktu gagal: $t_1$ ($n=10, d=1$), $t_2$ ($n=8, d=1$), $t_3$ ($n=5, d=1$). Hitung $\hat{R}(t_3)$. <em>Kunci singkat:</em> $(9/10) \times (7/8) \times (4/5) = 0{,}63$ ($63{,}0\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi Greenwood untuk varians Kaplan-Meier.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan ukuran sampel uji perbandingan (power analysis)</em>, subbab ini menjadi fondasi langsung untuk <em>Estimasi bahaya kumulatif dengan metode Nelson-Aalen</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi $n_i$ dengan unit tersensor sebelum waktu gagal terakhir yang dilewati unit tersebut.</p>

  </details>

  <details>
  <summary><h3>B. Estimasi bahaya kumulatif dengan metode Nelson-Aalen</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendeteksi tren naik/turun laju gagal tanpa memilih model parametrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi tren naik/turun laju gagal tanpa memilih model parametrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Estimasi bahaya kumulatif dengan metode Nelson-Aalen: memastikan pembaca mampu mendeteksi tren naik/turun laju gagal tanpa memilih model parametrik.</li><li>Fokus prosedur (3 langkah): Jumlahkan kumulatif untuk mendapatkan $\hat{H}(t)$.</li><li>Batasan pembahasan: Tidak membahas penghalusan kernel untuk $h(t)$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Estimator Nelson-Aalen menghitung bahaya kumulatif sebagai $\hat{H}(t) = \sum_{t_i \le t} \frac{d_i}{n_i}$, lalu kurva keandalan dapat didekati lewat $\hat{R}(t) = e^{-\hat{H}(t)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio $d_i/n_i$ pada tiap waktu gagal; 2. Jumlahkan kumulatif untuk mendapatkan $\hat{H}(t)$; 3. Plot $\hat{H}(t)$ terhadap $t$ (garis cekung = turun, lurus = konstan, cembung = naik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan data sama ($n_1=10, d_1=1$; $n_2=8, d_2=1$), berapa $\hat{H}(t_2)$? <em>Kunci singkat:</em> $0{,}10 + 0{,}125 = 0{,}225$; $\hat{R} = e^{-0{,}225} \approx 0{,}7985$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penghalusan kernel untuk $h(t)$.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Estimasi keandalan empiris tanpa asumsi distribusi (Kaplan-Meier)</em>, subbab ini menjadi fondasi langsung untuk <em>Keunggulan dan keterbatasan metode non-parametrik</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca kemiringan $\hat{H}(t)$ terbalik sehingga salah menafsirkan fase wear-out sebagai infant mortality.</p>

  </details>

  <details>
  <summary><h3>C. Keunggulan dan keterbatasan metode non-parametrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menentukan kapan memakai Kaplan-Meier vs model parametrik Weibull.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan memakai Kaplan-Meier vs model parametrik Weibull.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Keunggulan dan keterbatasan metode non-parametrik: memastikan pembaca mampu menentukan kapan memakai Kaplan-Meier vs model parametrik Weibull.</li><li>Fokus prosedur (3 langkah): Gunakan hasilnya untuk mengecek kesesuaian kandidat model Weibull/lognormal.</li><li>Batasan pembahasan: Tidak membahas spline fleksibel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode non-parametrik bebas risiko salah asumsi distribusi sehingga ideal untuk eksplorasi awal, namun tidak dapat mengekstrapolasi melewati waktu pengamatan terbesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai setiap analisis data lapangan dengan kurva Kaplan-Meier; 2. Gunakan hasilnya untuk mengecek kesesuaian kandidat model Weibull/lognormal; 3. Beralih ke parametrik bila perlu prediksi ke masa depan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data operasi terlama adalah $3000\text{ jam}$. Bisakah Kaplan-Meier memprediksi $R(5000)$? <em>Kunci singkat:</em> Tidak bisa; ekstrapolasi ke $5000\text{ jam}$ membutuhkan model parametrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas spline fleksibel.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Estimasi bahaya kumulatif dengan metode Nelson-Aalen</em>, subbab ini menjadi fondasi langsung untuk <em>Perbandingan dua kurva bertahan hidup dengan uji log-rank</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai datar terakhir kurva Kaplan-Meier untuk mengklaim produk abadi melewati waktu uji.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dua kurva bertahan hidup dengan uji log-rank</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menguji signifikansi perbedaan dua grup data tersensor secara adil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji signifikansi perbedaan dua grup data tersensor secara adil.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbandingan dua kurva bertahan hidup dengan uji log-rank: memastikan pembaca mampu menguji signifikansi perbedaan dua grup data tersensor secara adil.</li><li>Fokus prosedur (3 langkah): Hitung statistik chi-square log-rank.</li><li>Batasan pembahasan: Tidak membahas uji Gehan-Wilcoxon.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji log-rank membandingkan jumlah gagal aktual dan harapan pada setiap waktu gagal gabungan di kedua kelompok, termasuk saat ada banyak data tersensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel jumlah berisiko dan gagal untuk kedua grup di tiap $t_i$; 2. Hitung statistik chi-square log-rank; 3. Periksa p-value ($<0{,}05$ menandakan berbeda signifikan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua grup pompa memiliki banyak unit tersensor berbeda umur. Mengapa uji log-rank lebih tepat dibanding rata-rata sederhana? <em>Kunci singkat:</em> Karena log-rank memperhitungkan eksposur unit tersensor di tiap titik waktu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Gehan-Wilcoxon.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Keunggulan dan keterbatasan metode non-parametrik</em>, subbab ini menjadi fondasi langsung untuk <em>Menggabungkan non-parametrik dan parametrik dalam satu laporan</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan uji log-rank pada dua kurva yang saling bersilangan tajam di tengah waktu pengamatan.</p>

  </details>

  <details>
  <summary><h3>E. Menggabungkan non-parametrik dan parametrik dalam satu laporan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyajikan transparansi penuh agar pembaca dapat memverifikasi kecocokan model.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan transparansi penuh agar pembaca dapat memverifikasi kecocokan model.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menggabungkan non-parametrik dan parametrik dalam satu laporan: memastikan pembaca mampu menyajikan transparansi penuh agar pembaca dapat memverifikasi kecocokan model.</li><li>Fokus prosedur (3 langkah): Gambar kurva model Weibull di atas grafik yang sama.</li><li>Batasan pembahasan: Tidak membahas penyusunan tema visual publikasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menumpangkan garis model Weibull halus tepat di atas kurva tangga Kaplan-Meier memberikan bukti visual paling kuat bahwa distribusi pilihan tidak menyimpang dari data nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot tangga Kaplan-Meier terlebih dahulu; 2. Gambar kurva model Weibull di atas grafik yang sama; 3. Sertakan selang kepercayaan agar terlihat ketidakpastiannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kurva Weibull keluar dari pita kepercayaan Kaplan-Meier di umur awal, apa artinya? <em>Kunci singkat:</em> Model Weibull kurang cocok di fase awal (perlu cek mixed mode atau distribusi lain).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusunan tema visual publikasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbandingan dua kurva bertahan hidup dengan uji log-rank</em>, subbab ini menjadi fondasi langsung untuk <em>Fungsi bawaan spreadsheet untuk Weibull, eksponensial, dan lognormal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menyajikan garis halus Weibull tanpa menunjukkan titik data empiris maupun kurva Kaplan-Meier.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Implementasi perhitungan statistik umur dengan spreadsheet & kode</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Implementasi perhitungan statistik umur dengan spreadsheet & kode melalui rangkaian materi: Fungsi bawaan spreadsheet untuk Weibull, eksponensial, dan lognormal, Verifikasi ulang hasil perangkat lunak terhadap hitungan manual, Otomatisasi Rank Regression dan cek residu dengan tabel rapi, Menyusun tabel ringkasan keputusan: $B_1$, $B_{10}$, $B_{50}$, dan MTTF, Menyimpan dokumentasi asumsi dan jejak audit analisis.</p>

  <details>
  <summary><h3>A. Fungsi bawaan spreadsheet untuk Weibull, eksponensial, dan lognormal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung $R(t)$ dan $B_x$ cepat tanpa membeli perangkat lunak mahal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R(t)$ dan $B_x$ cepat tanpa membeli perangkat lunak mahal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Fungsi bawaan spreadsheet untuk Weibull, eksponensial, dan lognormal: memastikan pembaca mampu menghitung $R(t)$ dan $B_x$ cepat tanpa membeli perangkat lunak mahal.</li><li>Fokus prosedur (3 langkah): Hitung CDF kumulatif dan kurangkan dari $1$ untuk $R(t)$.</li><li>Batasan pembahasan: Tidak membahas pembuatan makro VBA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spreadsheet modern menyediakan fungsi <em>WEIBULL.DIST</em>, <em>EXPON.DIST</em>, dan <em>LOGNORM.DIST</em> sehingga insinyur dapat membangun kalkulator keandalan interaktif dalam hitungan menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun sel input untuk parameter ($\beta, \eta, t$); 2. Hitung CDF kumulatif dan kurangkan dari $1$ untuk $R(t)$; 3. Kunci referensi sel agar siap dihitung untuk rentang waktu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\beta=2, \eta=1000$, rumus $R(500)$ memakai komplemen CDF Weibull adalah? <em>Kunci singkat:</em> $1 - F(500) = 1 - (1 - e^{-0{,}25}) = e^{-0{,}25} \approx 0{,}7788$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan makro VBA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menggabungkan non-parametrik dan parametrik dalam satu laporan</em>, subbab ini menjadi fondasi langsung untuk <em>Verifikasi ulang hasil perangkat lunak terhadap hitungan manual</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan argumen kumulatif (TRUE untuk CDF, FALSE untuk PDF) di fungsi spreadsheet.</p>

  </details>

  <details>
  <summary><h3>B. Verifikasi ulang hasil perangkat lunak terhadap hitungan manual</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah kesalahan definisi parameter antar alat statistik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kesalahan definisi parameter antar alat statistik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Verifikasi ulang hasil perangkat lunak terhadap hitungan manual: memastikan pembaca mampu mencegah kesalahan definisi parameter antar alat statistik.</li><li>Fokus prosedur (3 langkah): Jalankan pada alat yang dipakai.</li><li>Batasan pembahasan: Tidak membahas dokumentasi API perangkat lunak tertentu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbagai perangkat lunak dan pustaka kode memakai konvensi parameter berbeda (mis. <em>scale</em> = $\eta$ vs <em>rate</em> = $1/\eta$); satu uji hitung tangan menyelamatkan dari kesalahan faktor skala besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan satu kasus uji sederhana yang jawabannya diketahui (mis. $t = \eta \implies R = 0{,}3679$); 2. Jalankan pada alat yang dipakai; 3. Pastikan hasilnya cocok hingga empat desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat memasukkan $\beta=2$ dan $\eta=1000$, perangkat lunak menampilkan $R(1000) = 0{,}3679$. Apakah definisi parameter cocok? <em>Kunci singkat:</em> Ya, karena tepat di $t=\eta$, nilai $R(\eta)$ wajib $e^{-1} \approx 0{,}3679$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dokumentasi API perangkat lunak tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Fungsi bawaan spreadsheet untuk Weibull, eksponensial, dan lognormal</em>, subbab ini menjadi fondasi langsung untuk <em>Otomatisasi Rank Regression dan cek residu dengan tabel rapi</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai output perangkat lunak tanpa mengecek konvensi <em>scale</em> vs <em>rate</em>.</p>

  </details>

  <details>
  <summary><h3>C. Otomatisasi Rank Regression dan cek residu dengan tabel rapi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuat lembar kerja analisis data lapangan yang dapat dipakai ulang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat lembar kerja analisis data lapangan yang dapat dipakai ulang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Otomatisasi Rank Regression dan cek residu dengan tabel rapi: memastikan pembaca mampu membuat lembar kerja analisis data lapangan yang dapat dipakai ulang.</li><li>Fokus prosedur (3 langkah): Tambahkan peringatan otomatis bila data bernilai $\le 0$.</li><li>Batasan pembahasan: Tidak membahas tata kelola versi file di cloud.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memisahkan kolom data mentah, kolom peringkat/sensor, kolom transformasi logaritma, dan kotak hasil parameter, audit ulang oleh rekan tim menjadi cepat dan minim salah ketik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan area input data mentah dari formula perhitungan; 2. Tambahkan peringatan otomatis bila data bernilai $\le 0$; 3. Lindungi sel rumus dari perubahan tak sengaja.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu baris data mengandung nilai $t = 0\text{ jam}$ (gagal saat penyalaan). Apa akibatnya pada $\ln(t)$? <em>Kunci singkat:</em> Error tak terdefinisi karena $\ln(0) = -\infty$; harus dipisah sebagai cacat awal $t=0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata kelola versi file di cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Verifikasi ulang hasil perangkat lunak terhadap hitungan manual</em>, subbab ini menjadi fondasi langsung untuk <em>Menyusun tabel ringkasan keputusan: $B_1$, $B_{10}$, $B_{50}$, dan MTTF</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa data mentah langsung di dalam kolom rumus sehingga riwayat analisis hilang.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun tabel ringkasan keputusan: $B_1$, $B_{10}$, $B_{50}$, dan MTTF</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyajikan output statistik dalam metrik yang langsung dapat dipakai bisnis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan output statistik dalam metrik yang langsung dapat dipakai bisnis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyusun tabel ringkasan keputusan: $B_1$, $B_{10}$, $B_{50}$, dan MTTF: memastikan pembaca mampu menyajikan output statistik dalam metrik yang langsung dapat dipakai bisnis.</li><li>Fokus prosedur (3 langkah): Sertakan batas kepercayaan bawah $90\%$.</li><li>Batasan pembahasan: Tidak membahas format pelaporan dashboard eksekutif.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Manajer dan perancang jarang membutuhkan angka $\beta$ atau $\mu$ mentah; mereka membutuhkan umur $B_{10}$ untuk garansi, $B_{50}$ untuk ekspektasi umum, dan $R(t_{\text{misi}})$ untuk kontrak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversikan parameter hasil fitting ke $B_1, B_{10}, B_{50}$, dan MTTF; 2. Sertakan batas kepercayaan bawah $90\%$; 3. Tambahkan satu kalimat rekomendasi operasional jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\eta=10.000$ dan $\beta=2$, urutkan $B_1$, $B_{10}$, $B_{50}$, dan MTTF dari terkecil ke terbesar. <em>Kunci singkat:</em> $B_1 \approx 1003 < B_{10} \approx 3246 < B_{50} \approx 8326 < \text{MTTF} \approx 8862\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format pelaporan dashboard eksekutif.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Otomatisasi Rank Regression dan cek residu dengan tabel rapi</em>, subbab ini menjadi fondasi langsung untuk <em>Menyimpan dokumentasi asumsi dan jejak audit analisis</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim tabel 20 parameter statistik mentah tanpa menerjemahkannya ke keputusan umur produk.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpan dokumentasi asumsi dan jejak audit analisis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan hasil perhitungan dapat direproduksi kembali tahun depan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hasil perhitungan dapat direproduksi kembali tahun depan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyimpan dokumentasi asumsi dan jejak audit analisis: memastikan pembaca mampu memastikan hasil perhitungan dapat direproduksi kembali tahun depan.</li><li>Fokus prosedur (3 langkah): Simpan alasan pengecualian outlier bila ada.</li><li>Batasan pembahasan: Tidak membahas sistem arsip dokumen ISO 9001.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap laporan analisis umur wajib mencatat tanggal potong data, kriteria sensor, alasan pemilihan distribusi, metode estimasi (RRX/MLE), serta versi alat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat identitas berkas sumber data mentah; 2. Simpan alasan pengecualian outlier bila ada; 3. Lampirkan tabel data yang telah dibersihkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $100$ baris awal, $3$ baris dibuang karena duplikat dan $2$ karena salah ketik tanggal. Berapa baris akhir yang dianalisis? <em>Kunci singkat:</em> $95$ baris (wajib didokumentasikan alasannya).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem arsip dokumen ISO 9001.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyusun tabel ringkasan keputusan: $B_1$, $B_{10}$, $B_{50}$, dan MTTF</em>, subbab ini menjadi fondasi langsung untuk <em>Studi kasus bantalan pompa: membandingkan eksponensial, Weibull, dan lognormal</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus baris data bermasalah tanpa mencatat alasannya dalam laporan analisis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus terpadu pemilihan dan interpretasi distribusi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi kasus terpadu pemilihan dan interpretasi distribusi melalui rangkaian materi: Studi kasus bantalan pompa: membandingkan eksponensial, Weibull, dan lognormal, Studi kasus waktu perbaikan kompresor untuk target SLA $95\%$, Studi kasus uji singkat tanpa gagal untuk persetujuan komponen baru, Daftar periksa kendali mutu sebelum merilis hasil analisis umur, Ringkasan cepat memilih RR, MLE, atau non-parametrik, Jembatan menuju Buku 03: Weibull di Dunia Nyata.</p>

  <details>
  <summary><h3>A. Studi kasus bantalan pompa: membandingkan eksponensial, Weibull, dan lognormal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjalankan alur lengkap analisis dari data mentah hingga jadwal PM.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan alur lengkap analisis dari data mentah hingga jadwal PM.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Studi kasus bantalan pompa: membandingkan eksponensial, Weibull, dan lognormal: memastikan pembaca mampu menjalankan alur lengkap analisis dari data mentah hingga jadwal PM.</li><li>Fokus prosedur (3 langkah): Estimasi parameter ketiga distribusi memakai MLE.</li><li>Batasan pembahasan: Tidak membahas diagnosis getaran bantalan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan ketiga kandidat pada data bantalan industri membuktikan mengapa memilih model wear-out yang tepat mencegah kegagalan dini sekaligus pemborosan penggantian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot data menggunakan Kaplan-Meier; 2. Estimasi parameter ketiga distribusi memakai MLE; 3. Bandingkan AD/AIC dan fisika gagal sebelum memilih jadwal PM.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hasil AIC: Eksponensial $= 240$, Lognormal $= 210$, Weibull $= 202$ ($\beta=2{,}8$). Model mana yang terbaik? <em>Kunci singkat:</em> Weibull ($\text{AIC}=202$ terendah dan $\beta=2{,}8$ konsisten dengan lelah/aus bantalan).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagnosis getaran bantalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyimpan dokumentasi asumsi dan jejak audit analisis</em>, subbab ini menjadi fondasi langsung untuk <em>Studi kasus waktu perbaikan kompresor untuk target SLA $95\%$</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih eksponensial karena paling sederhana padahal nilai AIC terpaut 38 poin lebih buruk.</p>

  </details>

  <details>
  <summary><h3>B. Studi kasus waktu perbaikan kompresor untuk target SLA $95\%$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerapkan distribusi lognormal untuk menetapkan batas kontrak pemulihan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan distribusi lognormal untuk menetapkan batas kontrak pemulihan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Studi kasus waktu perbaikan kompresor untuk target SLA $95\%$: memastikan pembaca mampu menerapkan distribusi lognormal untuk menetapkan batas kontrak pemulihan.</li><li>Fokus prosedur (3 langkah): Hitung MTTR median dan persentil $95\%$.</li><li>Batasan pembahasan: Tidak mencakup penyusunan klausul hukum kontrak SLA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memodelkan durasi perbaikan aktif dan waktu logistik secara terpisah, insinyur dapat mengestimasi $M_{ct,95}$ dan mengidentifikasi penghematan terbesar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fit lognormal pada durasi perbaikan historis; 2. Hitung MTTR median dan persentil $95\%$; 3. Evaluasi penurunan SLA bila suku cadang kritis disimpan di lokasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu perbaikan lognormal punya $\mu = 1{,}2$ dan $s = 0{,}4$. Berapa median dan $M_{ct,95}$? <em>Kunci singkat:</em> Median $e^{1{,}2} \approx 3{,}32\text{ jam}$; $M_{ct,95} = e^{1{,}2 + 1{,}645(0{,}4)} \approx 6{,}41\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyusunan klausul hukum kontrak SLA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Studi kasus bantalan pompa: membandingkan eksponensial, Weibull, dan lognormal</em>, subbab ini menjadi fondasi langsung untuk <em>Studi kasus uji singkat tanpa gagal untuk persetujuan komponen baru</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai median $3{,}32\text{ jam}$ sebagai batas jaminan denda SLA $95\%$.</p>

  </details>

  <details>
  <summary><h3>C. Studi kasus uji singkat tanpa gagal untuk persetujuan komponen baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung batas kepercayaan bawah MTBF dari uji type-I nol kegagalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas kepercayaan bawah MTBF dari uji type-I nol kegagalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Studi kasus uji singkat tanpa gagal untuk persetujuan komponen baru: memastikan pembaca mampu menghitung batas kepercayaan bawah MTBF dari uji type-I nol kegagalan.</li><li>Fokus prosedur (3 langkah): Hitung $\text{MTBF}_L = \frac{2T}{\chi^2_{\alpha, 2}}$.</li><li>Batasan pembahasan: Tidak membahas uji percepatan multi-stres ALT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan hubungan eksponensial chi-square, tim kualitas dapat menilai apakah uji prototipe bebas gagal sudah cukup kuat memenuhi spesifikasi kontrak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total jam eksposur seluruh unit uji ($T = n \times t_{\text{uji}}$); 2. Hitung $\text{MTBF}_L = \frac{2T}{\chi^2_{\alpha, 2}}$; 3. Bandingkan dengan target kontrak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $15$ unit diuji $400\text{ jam}$ tanpa gagal ($T=6000\text{ jam}$). Untuk kepercayaan $90\%$ ($\chi^2_{0{,}10, 2} \approx 4{,}605$), berapa $\text{MTBF}_L$? <em>Kunci singkat:</em> $12.000 / 4{,}605 \approx 2606\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji percepatan multi-stres ALT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Studi kasus waktu perbaikan kompresor untuk target SLA $95\%$</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar periksa kendali mutu sebelum merilis hasil analisis umur</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengklaim produk terbukti mencapai MTBF $10.000\text{ jam}$ dari eksposur uji hanya $6000\text{ jam}$.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa kendali mutu sebelum merilis hasil analisis umur</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah kesalahan fatal dalam pelaporan keandalan ke manajemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kesalahan fatal dalam pelaporan keandalan ke manajemen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Daftar periksa kendali mutu sebelum merilis hasil analisis umur: memastikan pembaca mampu mencegah kesalahan fatal dalam pelaporan keandalan ke manajemen.</li><li>Fokus prosedur (3 langkah): Konfirmasi seluruh unit sehat sudah dihitung tersensor.</li><li>Batasan pembahasan: Tidak menggantikan tinjauan sejawat (peer review) formal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periksa validitas satuan waktu eksposur, kelengkapan status sensor kanan, keselarasan uji statistik dengan fisika gagal, serta ketersediaan batas kepercayaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan tidak ada data bernilai nol atau negatif yang masuk fungsi $\ln(t)$; 2. Konfirmasi seluruh unit sehat sudah dihitung tersensor; 3. Verifikasi kesesuaian plot visual dan angka tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ditemukan $1$ unit berumur $50\text{ jam}$ akibat kesalahan kabel uji, apa langkah yang tepat? <em>Kunci singkat:</em> Dokumentasikan akar masalahnya dan tandai sebagai data bukan gagal desain (atau analisis terpisah).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan sejawat (peer review) formal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Studi kasus uji singkat tanpa gagal untuk persetujuan komponen baru</em>, subbab ini menjadi fondasi langsung untuk <em>Ringkasan cepat memilih RR, MLE, atau non-parametrik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Merilis prediksi garansi tanpa pernah mengecek grafik plot probabilitasnya.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan cepat memilih RR, MLE, atau non-parametrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjadikan panduan satu halaman untuk menentukan metode estimasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadikan panduan satu halaman untuk menentukan metode estimasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Ringkasan cepat memilih RR, MLE, atau non-parametrik: memastikan pembaca mampu menjadikan panduan satu halaman untuk menentukan metode estimasi.</li><li>Fokus prosedur (3 langkah): Pilih metode estimasi utama sesuai panduan.</li><li>Batasan pembahasan: Tidak mencakup metode estimasi Bayesian MCMC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan Kaplan-Meier untuk eksplorasi awal bebas asumsi; RRX untuk sampel kecil ($r < 10$–$15$) dengan sedikit sensor; MLE untuk sampel besar atau sensor berat/interval.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek jumlah gagal aktual ($r$) dan persen sensor; 2. Pilih metode estimasi utama sesuai panduan; 3. Jalankan metode kedua sebagai pemeriksaan silang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kasus memiliki $r = 35$ gagal dan $70\%$ data tersensor kanan. Metode estimasi mana yang direkomendasikan? <em>Kunci singkat:</em> MLE dengan batas kepercayaan Likelihood Ratio.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode estimasi Bayesian MCMC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar periksa kendali mutu sebelum merilis hasil analisis umur</em>, subbab ini menjadi fondasi langsung untuk <em>Jembatan menuju Buku 03: Weibull di Dunia Nyata</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan RRX mentah sebagai satu-satunya metode pada data dengan sensor interval berat.</p>

  </details>

  <details>
  <summary><h3>F. Jembatan menuju Buku 03: Weibull di Dunia Nyata</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan teori distribusi dengan data garansi dan multi-modal lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan teori distribusi dengan data garansi dan multi-modal lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Jembatan menuju Buku 03: Weibull di Dunia Nyata: memastikan pembaca mampu menghubungkan teori distribusi dengan data garansi dan multi-modal lapangan.</li><li>Fokus prosedur (3 langkah): Pahami perbedaan sensor kanan dan interval.</li><li>Batasan pembahasan: Tidak membahas pemodelan degradasi berbasis AI.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah menguasai teori Weibull, eksponensial, lognormal, gamma, estimasi RR/MLE, dan selang kepercayaan pada Buku 02, Buku 03 memfokuskan penerapan penuh pada plotting kertas Weibull, mixed Weibull, serta peramalan klaim garansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan mampu menghitung $R(t)$, $B_x$, dan $\text{MTBF}_L$ secara mandiri; 2. Pahami perbedaan sensor kanan dan interval; 3. Lanjutkan ke studi data garansi nyata di Buku 03.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Buku 02 selesai dengan 18 bab (91 subbab), apa topik kunci pertama yang akan diperdalam di Buku 03? <em>Kunci singkat:</em> Probability plotting terapan, pemisahan multi-modal failure, dan peramalan klaim garansi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan degradasi berbasis AI.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Ringkasan cepat memilih RR, MLE, atau non-parametrik</em> sebagai panduan aplikasi rekayasa. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasuki analisis mixed Weibull tanpa terlebih dahulu memahami perilaku satu populasi Weibull dasar.</p>

  </details>

</details>
