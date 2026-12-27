<h1>Weibull di Dunia Nyata: Dari Data Garansi ke Prediksi Umur</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Buku ini mencakup jembatan dari teori ke data lapangan, probability plotting pada kertas Weibull, dekomposisi multi-modal dan mixed Weibull vs competing risks, pengolahan data garansi dengan Nevada Chart, peramalan klaim garansi dan cadangan biaya, analisis Weibayes (data sedikit/nol gagal), proyeksi sisa umur armada (bow wave & suku cadang), NHPP/Crow-AMSAA untuk sistem dapat diperbaiki, pemodelan degradasi dan ALT Weibull, audit kebersihan data, studi kasus otomotif/bantalan/selang/katup, jebakan interpretasi, integrasi RCM/FMEA, automasi laporan, pengantar Bayesian Weibull, serta studi kasus terpadu. Konsep dasar dibahas di Buku 01; teori distribusi dan MLE/RR dibahas di Buku 02; Bab 10 hanya membahas pembacaan dan ekstrapolasi parameter Weibull dari data uji percepatan yang tersedia, sedangkan perancangan eksperimen, fisika stres, dan pengujian laboratorium ALT dibahas pada Buku 06.</p>

<p><strong>Rujukan Utama:</strong> Ebeling, C. E. (2019) An Introduction to Reliability and Maintainability Engineering (3rd ed., Waveland Press); O'Connor, P. D. T. & Kleyner, A. (2012) Practical Reliability Engineering (5th ed., Wiley); Rausand, M. & Hoyland, A. (2004) System Reliability Theory (2nd ed., Wiley); ISO 14224 & IEC 61508.</p>

<details>
<summary><h2>Bab 1: Dari teori distribusi ke data lapangan nyata</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dari teori distribusi ke data lapangan nyata melalui rangkaian materi: Perbedaan data uji laboratorium vs data klaim garansi, Mengidentifikasi populasi tak homogen di lapangan, Menentukan definisi gagal fungsional untuk klaim garansi, Peran sumbu eksposur nyata: kilometer, siklus, atau jam operasi, Alur kerja 6 langkah analisis Weibull terapan.</p>

  <details>
  <summary><h3>A. Perbedaan data uji laboratorium vs data klaim garansi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mengapa data lapangan jauh lebih berisik dan tersensor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa data lapangan jauh lebih berisik dan tersensor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan data uji laboratorium vs data klaim garansi: memastikan pembaca mampu memahami mengapa data lapangan jauh lebih berisik dan tersensor.</li><li>Fokus prosedur (3 langkah): Audit kualitas catatan kode gagal dan tanggal instalasi.</li><li>Batasan pembahasan: Teori dasar PDF/CDF Weibull tidak diulang dari Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data uji laboratorium memiliki beban terkontrol dan waktu gagal eksak, sedangkan data garansi diwarnai variasi pengguna, tunda pelaporan, kesalahan diagnosis bengkel, dan rasio sensor kanan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan dataset uji pabrik dari klaim lapangan; 2. Audit kualitas catatan kode gagal dan tanggal instalasi; 3. Pilih metode MLE atau adjusted rank sesuai tingkat sensor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $2000$ unit terjual, $40$ klaim garansi masuk dalam 12 bulan. Berapa persen rasio data tersensor? <em>Kunci singkat:</em> $(1960 / 2000)\times 100\% = 98{,}0\%$ tersensor kanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori dasar PDF/CDF Weibull tidak diulang dari Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan pijakan teknis langsung menuju <em>Mengidentifikasi populasi tak homogen di lapangan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus data lengkap sederhana langsung ke laporan klaim garansi tanpa menyertakan unit sehat.</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi populasi tak homogen di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendeteksi campuran batch produksi, lokasi iklim, atau pola pakai berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi campuran batch produksi, lokasi iklim, atau pola pakai berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengidentifikasi populasi tak homogen di lapangan: memastikan pembaca mampu mendeteksi campuran batch produksi, lokasi iklim, atau pola pakai berbeda.</li><li>Fokus prosedur (3 langkah): Plot terpisah tiap strata.</li><li>Batasan pembahasan: Tidak membahas pemodelan spasial geostatistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila satu batch pemasok cacat atau armada di iklim panas rusak lebih cepat, penggabungan seluruh data ke satu garis Weibull menyamarkan akar masalah sebenarnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Stratifikasi data berdasarkan tanggal produksi, pabrik, atau wilayah iklim; 2. Plot terpisah tiap strata; 3. Fokuskan perbaikan pada strata dengan umur terendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Wilayah panas mencatat $30$ gagal per $1000$ unit dibanding wilayah sejuk $6$ gagal per $1000$ unit. Berapa rasio risikonya? <em>Kunci singkat:</em> $30 / 6 = 5{,}0$ kali lebih rentan di iklim panas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan spasial geostatistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan data uji laboratorium vs data klaim garansi</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan definisi gagal fungsional untuk klaim garansi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan seluruh wilayah sehingga lonjakan kerusakan di iklim ekstrem tampak seperti gangguan kecil.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan definisi gagal fungsional untuk klaim garansi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan kerusakan teknis murni dari pengembalian salah pakai.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kerusakan teknis murni dari pengembalian salah pakai.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan definisi gagal fungsional untuk klaim garansi: memastikan pembaca mampu memisahkan kerusakan teknis murni dari pengembalian salah pakai.</li><li>Fokus prosedur (3 langkah): Beri label terpisah untuk NTF, salah pakai, dan gagal desain.</li><li>Batasan pembahasan: Tidak membahas kebijakan hukum layanan pelanggan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kategori klaim NTF (No Trouble Found) atau salah pasang pelanggan tidak mencerminkan kegagalan desain produk sehingga wajib diberi kode terpisah agar analisis umur tidak terdistorsi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit sampel unit kembali (teardown analysis); 2. Beri label terpisah untuk NTF, salah pakai, dan gagal desain; 3. Hitung kurva Weibull murni khusus gagal desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $50$ klaim garansi, $10$ ternyata NTF dan $5$ akibat jatuh. Berapa persen gagal teknis murni? <em>Kunci singkat:</em> $((50 - 15)/50)\times 100\% = 70\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan hukum layanan pelanggan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengidentifikasi populasi tak homogen di lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Peran sumbu eksposur nyata: kilometer, siklus, atau jam operasi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan seluruh unit retur NTF sebagai kegagalan desain dalam kurva Weibull produk.</p>

  </details>

  <details>
  <summary><h3>D. Peran sumbu eksposur nyata: kilometer, siklus, atau jam operasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih ukuran pemakaian paling akurat dibanding tanggal beli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih ukuran pemakaian paling akurat dibanding tanggal beli.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran sumbu eksposur nyata: kilometer, siklus, atau jam operasi: memastikan pembaca mampu memilih ukuran pemakaian paling akurat dibanding tanggal beli.</li><li>Fokus prosedur (3 langkah): Konversi populasi sehat memakai profil pemakaian rata-rata (usage rate).</li><li>Batasan pembahasan: Tidak membahas telematika IoT secara teknis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk produk seperti pompa, motor kendaraan, atau engsel pintu, umur kalender sering menipu karena intensitas pemakaian antar pelanggan berbeda jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan data odometer atau jam meteran saat perbaikan; 2. Konversi populasi sehat memakai profil pemakaian rata-rata (usage rate); 3. Plot Weibull pada sumbu eksposur fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata pemakaian mobil adalah $15.000\text{ km/tahun}$ dengan standar deviasi $5000\text{ km/tahun}$. Dalam $3\text{ tahun}$, berapa rata-rata eksposur kilometer? <em>Kunci singkat:</em> $3 \times 15.000 = 45.000\text{ km}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas telematika IoT secara teknis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan definisi gagal fungsional untuk klaim garansi</em>, subbab ini menjadi fondasi langsung untuk <em>Alur kerja 6 langkah analisis Weibull terapan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memprediksi kegagalan ban kendaraan armada hanya berdasarkan bulan pembelian tanpa mencatat jarak tempuh.</p>

  </details>

  <details>
  <summary><h3>E. Alur kerja 6 langkah analisis Weibull terapan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun peta jalan terstruktur dari data mentah hingga keputusan bisnis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun peta jalan terstruktur dari data mentah hingga keputusan bisnis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Alur kerja 6 langkah analisis Weibull terapan: memastikan pembaca mampu menyusun peta jalan terstruktur dari data mentah hingga keputusan bisnis.</li><li>Fokus prosedur (3 langkah): Jalankan plot Weibull per kode gagal.</li><li>Batasan pembahasan: Tidak membahas pelaporan keuangan korporat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur terapan meliputi: pembersihan data, pemisahan mode gagal, pembuatan plot probabilitas, uji model tunggal vs campuran, validasi fisika gagal, dan peramalan risiko ke depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi data penjualan dan klaim; 2. Jalankan plot Weibull per kode gagal; 3. Terjemahkan parameter $(\beta, \eta)$ ke proyeksi klaim dan rencana stok suku cadang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $120$ klaim terbagi dalam 3 kode gagal utama ($60, 40, 20$). Urutkan prioritas analisisnya. <em>Kunci singkat:</em> Kode 1 ($50\%$), lalu Kode 2 ($33{,}3\%$), lalu Kode 3 ($16{,}7\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelaporan keuangan korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran sumbu eksposur nyata: kilometer, siklus, atau jam operasi</em>, subbab ini menjadi fondasi langsung untuk <em>Membaca sumbu logaritmik ganda pada kertas Weibull</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menekan tombol proyeksi garansi di perangkat lunak sebelum membersihkan data ganda dan NTF.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Probability plotting pada kertas Weibull</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Probability plotting pada kertas Weibull melalui rangkaian materi: Membaca sumbu logaritmik ganda pada kertas Weibull, Mengukur kemiringan $\beta$ secara grafis dari dua titik garis, Mengenali lima pola visual utama pada plot Weibull, Mengatasi efek pembulatan data (grouping/binning) di plot, Menentukan batas visual $B_1$ dan $B_{10}$ dari plot kertas.</p>

  <details>
  <summary><h3>A. Membaca sumbu logaritmik ganda pada kertas Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami posisi nilai $\eta$ dan kemiringan $\beta$ secara visual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami posisi nilai $\eta$ dan kemiringan $\beta$ secara visual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membaca sumbu logaritmik ganda pada kertas Weibull: memastikan pembaca mampu memahami posisi nilai $\eta$ dan kemiringan $\beta$ secara visual.</li><li>Fokus prosedur (3 langkah): Tarik garis lurus terbaik melalui sebaran titik.</li><li>Batasan pembahasan: Persamaan linearisasi matematis tidak diulang dari Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu horizontal kertas Weibull berskala $\ln(t)$, sedangkan sumbu vertikal berskala $\ln[-\ln(1-F(t))]$ sehingga kurva Weibull 2P selalu tampil sebagai garis lurus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap titik $(t_i, F_i)$ dari median rank Benard; 2. Tarik garis lurus terbaik melalui sebaran titik; 3. Baca nilai $\eta$ tepat di perpotongan garis dengan horizontal $63{,}2\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada plot kertas Weibull, garis lurus memotong garis horizontal $F = 63{,}2\%$ tepat pada sumbu waktu $t = 4500\text{ jam}$. Berapa nilai $\eta$? <em>Kunci singkat:</em> $\eta = 4500\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan linearisasi matematis tidak diulang dari Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Alur kerja 6 langkah analisis Weibull terapan</em>, subbab ini menjadi fondasi langsung untuk <em>Mengukur kemiringan $\beta$ secara grafis dari dua titik garis</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca nilai $\eta$ pada garis tengah $50\%$ alih-alih garis $63{,}2\%$.</p>

  </details>

  <details>
  <summary><h3>B. Mengukur kemiringan $\beta$ secara grafis dari dua titik garis</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung cepat nilai $\beta$ langsung dari garis regresi plot.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung cepat nilai $\beta$ langsung dari garis regresi plot.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengukur kemiringan $\beta$ secara grafis dari dua titik garis: memastikan pembaca mampu menghitung cepat nilai $\beta$ langsung dari garis regresi plot.</li><li>Fokus prosedur (3 langkah): Hitung $y_1, y_2$ dan $x_1, x_2$.</li><li>Batasan pembahasan: Tidak membahas plotting dengan perangkat lunak CAD.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan $\beta$ adalah rasio perubahan skala vertikal $\ln[-\ln(1-F)]$ terhadap perubahan skala horizontal $\ln(t)$ di antara dua titik jauh pada garis lurus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih dua titik berjauhan $(t_1, F_1)$ dan $(t_2, F_2)$ tepat pada garis; 2. Hitung $y_1, y_2$ dan $x_1, x_2$; 3. Evaluasi $\beta = \frac{y_2 - y_1}{x_2 - x_1}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Titik 1 memberi $(x_1=6{,}0, y_1=-2{,}0)$ dan titik 2 memberi $(x_2=7{,}5, y_2=1{,}0)$. Berapa kemiringan $\beta$? <em>Kunci singkat:</em> $(1{,}0 - (-2{,}0))/(7{,}5 - 6{,}0) = 3{,}0 / 1{,}5 = 2{,}0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas plotting dengan perangkat lunak CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membaca sumbu logaritmik ganda pada kertas Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Mengenali lima pola visual utama pada plot Weibull</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur sudut garis dengan busur derajat tanpa memperhatikan perbedaan skala sumbu X dan Y.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali lima pola visual utama pada plot Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mendiagnosis masalah data langsung dari bentuk titik sebaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis masalah data langsung dari bentuk titik sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengenali lima pola visual utama pada plot Weibull: memastikan pembaca mampu mendiagnosis masalah data langsung dari bentuk titik sebaran.</li><li>Fokus prosedur (3 langkah): Cari titik patah mendadak pada kurva.</li><li>Batasan pembahasan: Tidak membahas analisis tren waktu Laplace.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis lurus menandakan satu populasi homogen; patahan tekuk (dogleg) menandakan mixed mode; lengkung cekung kiri menandakan $\gamma > 0$; pola tangga menandakan pembulatan waktu; titik lepas di kiri menandakan outlier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kelurusan keseluruhan titik; 2. Cari titik patah mendadak pada kurva; 3. Cocokkan bentuk visual dengan catatan kerusakan fisik bengkel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plot memperlihatkan garis landai ($\beta \approx 0{,}6$) di bawah $200\text{ jam}$ lalu patah tajam naik ($\beta \approx 3{,}2$) di atas $2000\text{ jam}$. Pola apakah ini? <em>Kunci singkat:</em> Dogleg kurva bathtub (campuran infant mortality dan wear-out).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tren waktu Laplace.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengukur kemiringan $\beta$ secara grafis dari dua titik garis</em>, subbab ini menjadi fondasi langsung untuk <em>Mengatasi efek pembulatan data (grouping/binning) di plot</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu garis lurus tunggal melewati titik berbentuk huruf S atau patahan tajam.</p>

  </details>

  <details>
  <summary><h3>D. Mengatasi efek pembulatan data (grouping/binning) di plot</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah garis patah semu akibat pencatatan bulanan kasar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah garis patah semu akibat pencatatan bulanan kasar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengatasi efek pembulatan data (grouping/binning) di plot: memastikan pembaca mampu mencegah garis patah semu akibat pencatatan bulanan kasar.</li><li>Fokus prosedur (3 langkah): Gunakan metode MLE interval-censored bila data memang terkelompok bulanan.</li><li>Batasan pembahasan: Tidak mencakup regresi kuadrat terkecil terbobot.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila puluhan kegagalan dicatat semuanya tepat pada angka $1\text{ bulan}$, $2\text{ bulan}$, atau $3\text{ bulan}$, plot membentuk tangga vertikal yang dapat mendistorsi kemiringan $\beta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan satuan jam atau hari aktual bila tersedia; 2. Gunakan metode MLE interval-censored bila data memang terkelompok bulanan; 3. Jangan menganggap tangga vertikal sebagai mode gagal berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $15$ unit semuanya dicatat rusak di bulan ke-3 ($90\text{ hari}$), padahal tersebar antara hari ke-61 hingga ke-90. Metode apa yang lebih tepat? <em>Kunci singkat:</em> Interval-censored MLE $[60, 90]\text{ hari}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi kuadrat terkecil terbobot.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengenali lima pola visual utama pada plot Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan batas visual $B_1$ dan $B_{10}$ dari plot kertas</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganalisis data klaim yang dibulatkan per kuartal seolah-olah waktu gagal eksak.</p>

  </details>

  <details>
  <summary><h3>E. Menentukan batas visual $B_1$ dan $B_{10}$ dari plot kertas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membaca langsung persentase kegagalan awal untuk evaluasi garansi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca langsung persentase kegagalan awal untuk evaluasi garansi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan batas visual $B_1$ dan $B_{10}$ dari plot kertas: memastikan pembaca mampu membaca langsung persentase kegagalan awal untuk evaluasi garansi.</li><li>Fokus prosedur (3 langkah): Turun vertikal ke sumbu waktu X untuk membaca $B_{10}$.</li><li>Batasan pembahasan: Tidak membahas perhitungan numerik $\Gamma$ untuk MTTF.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dari garis lurus plot Weibull, perpotongan garis horizontal $1\%$ memberi umur $B_1$ dan horizontal $10\%$ memberi umur $B_{10}$; pita kepercayaan kiri menunjukkan batas terburuknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tarik garis horizontal dari angka $10\%$ pada sumbu Y menuju garis regresi; 2. Turun vertikal ke sumbu waktu X untuk membaca $B_{10}$; 3. Periksa juga perpotongan dengan batas kepercayaan kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Garis titik memotong $10\%$ di $3000\text{ jam}$, sedangkan batas bawah $90\%$ memotong $10\%$ di $2100\text{ jam}$. Berapa selisih konservatifnya? <em>Kunci singkat:</em> $900\text{ jam}$ lebih awal pada batas bawah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan numerik $\Gamma$ untuk MTTF.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengatasi efek pembulatan data (grouping/binning) di plot</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa garis Weibull patah (dogleg) saat dua mode gagal bercampur</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi garis lurus ke bawah hingga $B_{0{,}01}$ pada sampel hanya 5 unit.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Multi-modal failure dan dekomposisi mixed Weibull</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Multi-modal failure dan dekomposisi mixed Weibull melalui rangkaian materi: Mengapa garis Weibull patah (dogleg) saat dua mode gagal bercampur, Membedakan mixed sub-population vs competing risks, Langkah dekomposisi batch menggunakan data fisika gagal, Mengkuantifikasi manfaat menghilangkan satu mode gagal, Evaluasi visual konfirmasi setelah pemisahan mode.</p>

  <details>
  <summary><h3>A. Mengapa garis Weibull patah (dogleg) saat dua mode gagal bercampur</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami mekanisme statistik di balik kurva berbentuk S atau tekuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mekanisme statistik di balik kurva berbentuk S atau tekuk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa garis Weibull patah (dogleg) saat dua mode gagal bercampur: memastikan pembaca mampu memahami mekanisme statistik di balik kurva berbentuk S atau tekuk.</li><li>Fokus prosedur (3 langkah): Gunakan model campuran (sub-population) bila unit gagal terbagi dua fraksi.</li><li>Batasan pembahasan: Tidak mencakup algoritma Expectation-Maximization penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebagian populasi ($p$) gagal akibat cacat perakitan dini ($\beta_1 < 1$) dan sisanya ($1-p$) gagal akibat keausan akhir ($\beta_2 > 1$), CDF gabungannya berupa campuran $F(t) = p F_1(t) + (1-p) F_2(t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada dua kelompok akar penyebab fisik berbeda; 2. Gunakan model campuran (sub-population) bila unit gagal terbagi dua fraksi; 3. Hindari model tunggal pada kurva patah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $15\%$ batch memiliki cacat las ($\eta_1=500, \beta_1=0{,}8$) dan $85\%$ normal ($\eta_2=8000, \beta_2=3{,}0$). Berapa proporsi populasi sehatnya? <em>Kunci singkat:</em> $1 - 0{,}15 = 0{,}85$ ($85\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup algoritma Expectation-Maximization penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan batas visual $B_1$ dan $B_{10}$ dari plot kertas</em>, subbab ini menjadi fondasi langsung untuk <em>Membedakan mixed sub-population vs competing risks</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu parameter $\beta = 1{,}0$ acak padahal sebenarnya campuran cacat awal dan keausan akhir.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan mixed sub-population vs competing risks</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengetahui kapan memakai penjumlahan $F(t)$ vs perkalian $R(t)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui kapan memakai penjumlahan $F(t)$ vs perkalian $R(t)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membedakan mixed sub-population vs competing risks: memastikan pembaca mampu mengetahui kapan memakai penjumlahan $F(t)$ vs perkalian $R(t)$.</li><li>Fokus prosedur (3 langkah): Pakai competing risks ($R_1 \cdot R_2$) bila semua unit terpapar kedua mode.</li><li>Batasan pembahasan: Tidak membahas korelasi antar mode gagal (copula).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mixed sub-population berarti hanya sebagian fraksi ($p$) unit yang cacat (CDF dijumlah berbobot); competing risks berarti seluruh unit rentan terhadap kedua mode gagal sekaligus (keandalan dikalikan secara seri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tanyakan apakah seluruh produk punya risiko kedua mode atau hanya batch cacat tertentu; 2. Pakai competing risks ($R_1 \cdot R_2$) bila semua unit terpapar kedua mode; 3. Pakai mixed Weibull bila hanya fraksi $p$ terdampak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh pompa berisiko bocor segel ($R_1=0{,}90$) dan aus bantalan ($R_2=0{,}80$). Model mana yang dipakai? <em>Kunci singkat:</em> Competing risks: $R = 0{,}90 \times 0{,}80 = 0{,}72$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi antar mode gagal (copula).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa garis Weibull patah (dogleg) saat dua mode gagal bercampur</em>, subbab ini menjadi fondasi langsung untuk <em>Langkah dekomposisi batch menggunakan data fisika gagal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus competing risks untuk batch cacat terlokalisasi sehingga keandalan akhir terlalu pesimistis.</p>

  </details>

  <details>
  <summary><h3>C. Langkah dekomposisi batch menggunakan data fisika gagal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan bukti bongkar-pasang bengkel untuk memisahkan kurva dengan bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan bukti bongkar-pasang bengkel untuk memisahkan kurva dengan bersih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Langkah dekomposisi batch menggunakan data fisika gagal: memastikan pembaca mampu menggunakan bukti bongkar-pasang bengkel untuk memisahkan kurva dengan bersih.</li><li>Fokus prosedur (3 langkah): Pisahkan data ke tab berbeda berdasarkan kode mekanisme gagal.</li><li>Batasan pembahasan: Tidak membahas teknik metalografi analisis kegagalan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan statistik buta (curve fitting 5 parameter) sering tidak stabil; cara terbaik adalah melabeli tiap kegagalan berdasarkan hasil inspeksi fisik terlebih dahulu, lalu melakukan fitting terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan teardown pada sampel tiap kelompok umur; 2. Pisahkan data ke tab berbeda berdasarkan kode mekanisme gagal; 3. Fit Weibull 2P terpisah pada masing-masing tab.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $30$ gagal, hasil teardown menemukan $8$ gagal korosi dan $22$ gagal lelah. Berapa minimal parameter yang harus diestimasi per model 2P terpisah? <em>Kunci singkat:</em> $2$ parameter untuk korosi dan $2$ parameter untuk lelah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik metalografi analisis kegagalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membedakan mixed sub-population vs competing risks</em>, subbab ini menjadi fondasi langsung untuk <em>Mengkuantifikasi manfaat menghilangkan satu mode gagal</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengekstrak 5 parameter mixed Weibull dari hanya 10 titik data tanpa bukti fisik.</p>

  </details>

  <details>
  <summary><h3>D. Mengkuantifikasi manfaat menghilangkan satu mode gagal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung kenaikan $R(t)$ sistem jika akar masalah cacat berhasil dituntaskan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan $R(t)$ sistem jika akar masalah cacat berhasil dituntaskan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengkuantifikasi manfaat menghilangkan satu mode gagal: memastikan pembaca mampu menghitung kenaikan $R(t)$ sistem jika akar masalah cacat berhasil dituntaskan.</li><li>Fokus prosedur (3 langkah): Setel $R_i(t) = 1$ untuk mode yang akan diperbaiki.</li><li>Batasan pembahasan: Tidak membahas biaya proyek perancangan ulang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada competing risks seri, jika mode gagal terburuk berhasil dihilangkan ($R_1 \to 1$), kurva keandalan sistem langsung melompat mengikuti komponen terlemah berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R(t)$ saat ini dengan seluruh mode aktif; 2. Setel $R_i(t) = 1$ untuk mode yang akan diperbaiki; 3. Hitung selisih kenaikan keandalan dan penurunan biaya klaim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat ini $R_{\text{segel}}=0{,}85$ dan $R_{\text{bantalan}}=0{,}95$ ($R=0{,}8075$). Jika masalah segel dibereskan ($R_{\text{segel}}=0{,}99$), berapa $R$ baru? <em>Kunci singkat:</em> $0{,}99 \times 0{,}95 = 0{,}9405$ (naik $13{,}3$ poin persen).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya proyek perancangan ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Langkah dekomposisi batch menggunakan data fisika gagal</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi visual konfirmasi setelah pemisahan mode</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki mode gagal kecil bernilai $R=0{,}99$ sambil membiarkan mode dominan $R=0{,}85$ tidak tersentuh.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi visual konfirmasi setelah pemisahan mode</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memverifikasi bahwa tiap sub-kurva kembali lurus di kertas Weibull.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa tiap sub-kurva kembali lurus di kertas Weibull.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi visual konfirmasi setelah pemisahan mode: memastikan pembaca mampu memverifikasi bahwa tiap sub-kurva kembali lurus di kertas Weibull.</li><li>Fokus prosedur (3 langkah): Verifikasi apakah kelengkungan dogleg menghilang.</li><li>Batasan pembahasan: Tidak mencakup uji rasio likelihood campuran kompleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda keberhasilan dekomposisi adalah masing-masing mode gagal membentuk garis lurus bersih dengan rentang $\beta$ yang masuk akal secara fisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot ulang tiap mode secara terpisah; 2. Verifikasi apakah kelengkungan dogleg menghilang; 3. Hitung ulang proyeksi armada dengan menggabungkan kembali kedua model tervalidasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah dipisah, kurva awal memiliki $\beta=0{,}7$ ($R^2=0{,}98$) dan kurva akhir $\beta=3{,}4$ ($R^2=0{,}99$). Apakah dekomposisi berhasil? <em>Kunci singkat:</em> Ya, karena keduanya lurus dan mencerminkan mekanisme fisik berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji rasio likelihood campuran kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengkuantifikasi manfaat menghilangkan satu mode gagal</em>, subbab ini menjadi fondasi langsung untuk <em>Struktur matriks Nevada Chart (penjualan vs umur klaim)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemisahan meski sub-kurva hasil pisahan masih berbentuk patahan tajam.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pengolahan data garansi dengan Nevada Chart</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pengolahan data garansi dengan Nevada Chart melalui rangkaian materi: Struktur matriks Nevada Chart (penjualan vs umur klaim), Menghitung populasi berisiko dan tingkat klaim kumulatif, Menangani tunda pengiriman (shipment-to-sale lag), Mendeteksi pergeseran mutu antar batch produksi, Konversi Nevada Chart menjadi input MLE Weibull.</p>

  <details>
  <summary><h3>A. Struktur matriks Nevada Chart (penjualan vs umur klaim)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengubah data penjualan dan klaim bulanan menjadi tabel umur siap olah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah data penjualan dan klaim bulanan menjadi tabel umur siap olah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Struktur matriks Nevada Chart (penjualan vs umur klaim): memastikan pembaca mampu mengubah data penjualan dan klaim bulanan menjadi tabel umur siap olah.</li><li>Fokus prosedur (3 langkah): Tempatkan jumlah klaim pada sel perpotongan kohort dan umur layanan.</li><li>Batasan pembahasan: Format dasar Nevada Chart tidak diulang detail dari Buku 02.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Baris Nevada Chart menyatakan bulan penjualan (kohort) beserta jumlah unit terjual, sedangkan kolom menyatakan bulan umur layanan (1, 2, 3, ...) yang mencatat jumlah klaim gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan volume penjualan bulanan pada kolom jumlah unit; 2. Tempatkan jumlah klaim pada sel perpotongan kohort dan umur layanan; 3. Hitung jumlah unit sehat (tersensor) per umur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kohort Januari menjual $500$ unit; pada bulan 1 rusak $2$ unit, bulan 2 rusak $3$ unit, dan pengamatan berakhir di bulan 2. Berapa unit tersensor kanan di umur 2 bulan? <em>Kunci singkat:</em> $500 - 2 - 3 = 495$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Format dasar Nevada Chart tidak diulang detail dari Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi visual konfirmasi setelah pemisahan mode</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung populasi berisiko dan tingkat klaim kumulatif</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan jumlah klaim tanpa menyertakan kolom total penjualan tiap kohort.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung populasi berisiko dan tingkat klaim kumulatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menemukan tren kerusakan dini lebih cepat dibanding menunggu garansi berakhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan tren kerusakan dini lebih cepat dibanding menunggu garansi berakhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung populasi berisiko dan tingkat klaim kumulatif: memastikan pembaca mampu menemukan tren kerusakan dini lebih cepat dibanding menunggu garansi berakhir.</li><li>Fokus prosedur (3 langkah): Bagi dengan ukuran kohort awal.</li><li>Batasan pembahasan: Tidak membahas penyesuaian inflasi biaya klaim.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menjumlahkan klaim diagonal Nevada Chart terhadap populasi yang sudah melampaui umur tersebut, tingkat gagal kumulatif $F(t)$ terlihat jernih setiap bulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan klaim kumulatif kohort pada umur yang dievaluasi; 2. Bagi dengan ukuran kohort awal; 3. Bandingkan kurva antar kohort untuk mendeteksi penurunan mutu batch baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kohort A menjual $1000$ unit ($20$ gagal pada umur 6 bulan); Kohort B menjual $2000$ unit ($50$ gagal pada umur 6 bulan). Mana lebih buruk? <em>Kunci singkat:</em> Kohort A $= 2{,}0\%$; Kohort B $= 2{,}5\%$ (B lebih tinggi $25\%$ relatif).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian inflasi biaya klaim.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Struktur matriks Nevada Chart (penjualan vs umur klaim)</em>, subbab ini menjadi fondasi langsung untuk <em>Menangani tunda pengiriman (shipment-to-sale lag)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah klaim mentah ($20$ vs $50$) tanpa membagi dengan volume penjualan masing-masing kohort.</p>

  </details>

  <details>
  <summary><h3>C. Menangani tunda pengiriman (shipment-to-sale lag)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah bias umur terlalu muda akibat waktu simpan di gudang distributor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah bias umur terlalu muda akibat waktu simpan di gudang distributor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menangani tunda pengiriman (shipment-to-sale lag): memastikan pembaca mampu mencegah bias umur terlalu muda akibat waktu simpan di gudang distributor.</li><li>Fokus prosedur (3 langkah): Kurangkan jeda rata-rata atau gunakan tanggal aktivasi produk.</li><li>Batasan pembahasan: Tidak membahas sistem manajemen rantai pasok distributor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila data dicatat dari tanggal keluar pabrik alih-alih tanggal dibeli pelanggan, jeda penyimpanan gudang menggeser awal umur gagal sehingga laju gagal awal tampak sedikit lebih rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rata-rata jeda antara tanggal kirim pabrik dan registrasi garansi pelanggan; 2. Kurangkan jeda rata-rata atau gunakan tanggal aktivasi produk; 3. Catat asumsi jeda di laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata jeda gudang adalah $45\text{ hari}$ dan produk tercatat rusak $120\text{ hari}$ setelah dikirim pabrik. Berapa perkiraan umur pakai sebenarnya di pelanggan? <em>Kunci singkat:</em> $120 - 45 = 75\text{ hari}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem manajemen rantai pasok distributor.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung populasi berisiko dan tingkat klaim kumulatif</em>, subbab ini menjadi fondasi langsung untuk <em>Mendeteksi pergeseran mutu antar batch produksi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jeda gudang 6 bulan pada produk musiman sehingga estimasi keandalan tampak meleset jauh.</p>

  </details>

  <details>
  <summary><h3>D. Mendeteksi pergeseran mutu antar batch produksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memanfaatkan diagonal Nevada Chart sebagai sistem peringatan dini pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan diagonal Nevada Chart sebagai sistem peringatan dini pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mendeteksi pergeseran mutu antar batch produksi: memastikan pembaca mampu memanfaatkan diagonal Nevada Chart sebagai sistem peringatan dini pabrik.</li><li>Fokus prosedur (3 langkah): Tandai baris yang melompat $> 2\times$ rata-rata historis.</li><li>Batasan pembahasan: Tidak membahas bagan kendali mutu SPC pabrik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan tajam tingkat gagal di kolom bulan ke-1 dan ke-2 pada satu baris kohort tertentu langsung menuding adanya masalah material atau perakitan pada bulan produksi terkait.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan angka tingkat gagal umur 1 bulan lintas semua baris kohort; 2. Tandai baris yang melompat $> 2\times$ rata-rata historis; 3. Telusuri log pergantian pemasok pada bulan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata gagal bulan ke-1 historis adalah $0{,}2\%$, namun kohort Oktober melonjak ke $1{,}0\%$. Berapa kali lipat lonjakannya? <em>Kunci singkat:</em> $1{,}0 / 0{,}2 = 5{,}0$ kali lipat (alarm merah investigasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bagan kendali mutu SPC pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menangani tunda pengiriman (shipment-to-sale lag)</em>, subbab ini menjadi fondasi langsung untuk <em>Konversi Nevada Chart menjadi input MLE Weibull</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu akhir masa garansi 2 tahun untuk menyadari adanya masalah pada batch bulan Oktober.</p>

  </details>

  <details>
  <summary><h3>E. Konversi Nevada Chart menjadi input MLE Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyiapkan pasangan (umur, jumlah gagal/sensor) untuk estimasi presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan pasangan (umur, jumlah gagal/sensor) untuk estimasi presisi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konversi Nevada Chart menjadi input MLE Weibull: memastikan pembaca mampu menyiapkan pasangan (umur, jumlah gagal/sensor) untuk estimasi presisi.</li><li>Fokus prosedur (3 langkah): Pastikan jumlah total unit sama dengan total penjualan.</li><li>Batasan pembahasan: Tidak membahas detail impor file perangkat lunak komersial.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel berisi klaim di Nevada Chart dikonversi menjadi data interval gagal (mis. $2$ gagal di interval $[0, 1]$ bulan) dan unit tersisa di ujung kanan baris menjadi data tersensor kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel tiga kolom: waktu, status (F/S), dan jumlah unit (quantity); 2. Pastikan jumlah total unit sama dengan total penjualan; 3. Jalankan MLE untuk memperoleh $(\hat{\beta}, \hat{\eta})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Total penjualan $3$ kohort masing-masing $1000$ unit ($3000$ total). Jika total baris F sebanyak $45$ unit, berapa total unit pada baris S? <em>Kunci singkat:</em> $3000 - 45 = 2955$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail impor file perangkat lunak komersial.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mendeteksi pergeseran mutu antar batch produksi</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung ekspektasi klaim masa depan per kohort berjalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi kesamaan jumlah total (F + S) dengan total penjualan aktual sebelum menjalankan MLE.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Peramalan klaim garansi dan cadangan biaya (warranty forecasting)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peramalan klaim garansi dan cadangan biaya (warranty forecasting) melalui rangkaian materi: Menghitung ekspektasi klaim masa depan per kohort berjalan, Memproyeksikan total klaim termasuk rencana penjualan baru, Rentang ketidakpastian proyeksi (skenario batas atas $90\%$), Evaluasi dampak perpanjangan masa garansi (mis. 1 ke 3 tahun), Analisis sensitivitas terhadap parameter $\beta$ dan biaya perbaikan.</p>

  <details>
  <summary><h3>A. Menghitung ekspektasi klaim masa depan per kohort berjalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memprediksi jumlah unit yang masih akan rusak sebelum masa garansi habis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi jumlah unit yang masih akan rusak sebelum masa garansi habis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung ekspektasi klaim masa depan per kohort berjalan: memastikan pembaca mampu memprediksi jumlah unit yang masih akan rusak sebelum masa garansi habis.</li><li>Fokus prosedur (3 langkah): Hitung peluang gagal bersyarat pada sisa masa garansi.</li><li>Batasan pembahasan: Tidak membahas aspek perpajakan cadangan garansi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk unit sehat berumur sekarang $t_0$ dengan sisa garansi hingga $T_w$, peluang gagalnya selama sisa garansi adalah $P_{\text{gagal}} = \frac{R(t_0) - R(T_w)}{R(t_0)} = 1 - \frac{R(T_w)}{R(t_0)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R(t_0)$ dan $R(T_w)$ memakai model Weibull tervalidasi; 2. Hitung peluang gagal bersyarat pada sisa masa garansi; 3. Kalikan dengan jumlah unit sehat aktif di kohort.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $1000$ unit sehat berumur $t_0 = 1\text{ thn}$ ($R(1)=0{,}95$) dengan garansi hingga $T_w = 2\text{ thn}$ ($R(2)=0{,}855$). Berapa perkiraan klaim tahun ke-2? <em>Kunci singkat:</em> $1000 \times (1 - 0{,}855/0{,}95) = 100$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek perpajakan cadangan garansi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konversi Nevada Chart menjadi input MLE Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Memproyeksikan total klaim termasuk rencana penjualan baru</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan peluang tak bersyarat $F(T_w) - F(t_0)$ tanpa membagi dengan populasi bertahan $R(t_0)$.</p>

  </details>

  <details>
  <summary><h3>B. Memproyeksikan total klaim termasuk rencana penjualan baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyusun anggaran cadangan garansi tahunan perusahaan secara utuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun anggaran cadangan garansi tahunan perusahaan secara utuh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Memproyeksikan total klaim termasuk rencana penjualan baru: memastikan pembaca mampu menyusun anggaran cadangan garansi tahunan perusahaan secara utuh.</li><li>Fokus prosedur (3 langkah): Tambahkan ekspektasi klaim kohort rencana penjualan baru.</li><li>Batasan pembahasan: Tidak mencakup pemodelan makro ekonomi permintaan pasar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proyeksi total tahun depan menjumlahkan ekspektasi klaim dari armada lama yang masih bergaransi ditambah ekspektasi klaim dari unit baru yang akan terjual tahun depan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ekspektasi klaim sisa untuk seluruh kohort lama; 2. Tambahkan ekspektasi klaim kohort rencana penjualan baru; 3. Kalikan total unit gagal dengan biaya rata-rata perbaikan per klaim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Armada lama diprediksi menghasilkan $100$ klaim dan penjualan baru $60$ klaim dengan biaya USD 150/klaim. Berapa total cadangan anggaran? <em>Kunci singkat:</em> $(100 + 60) \times 150 =$ USD $24.000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan makro ekonomi permintaan pasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung ekspektasi klaim masa depan per kohort berjalan</em>, subbab ini menjadi fondasi langsung untuk <em>Rentang ketidakpastian proyeksi (skenario batas atas $90\%$)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung cadangan garansi dari target penjualan baru sambil melupakan armada lama yang masih bergaransi.</p>

  </details>

  <details>
  <summary><h3>C. Rentang ketidakpastian proyeksi (skenario batas atas $90\%$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyiapkan cadangan risiko finansial agar tidak terjadi defisit kas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyiapkan cadangan risiko finansial agar tidak terjadi defisit kas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Rentang ketidakpastian proyeksi (skenario batas atas $90\%$): memastikan pembaca mampu menyiapkan cadangan risiko finansial agar tidak terjadi defisit kas.</li><li>Fokus prosedur (3 langkah): Hitung proyeksi batas atas $90\%$ sebagai cadangan risiko.</li><li>Batasan pembahasan: Tidak membahas simulasi finansial Monte Carlo penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan batas bawah keandalan $R_L(t)$ (atau batas atas $F_U(t)$) pada model Weibull memberikan skenario terburuk proyeksi klaim untuk evaluasi ketahanan kas perusahaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung proyeksi estimasi titik sebagai anggaran dasar; 2. Hitung proyeksi batas atas $90\%$ sebagai cadangan risiko; 3. Laporkan selisih keduanya kepada manajemen keuangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Estimasi titik memprediksi $160$ klaim (USD 24.000), sedangkan batas atas $90\%$ memprediksi $210$ klaim. Berapa tambahan cadangan risiko? <em>Kunci singkat:</em> $(210 - 160) \times 150 =$ USD $7.500$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi finansial Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Memproyeksikan total klaim termasuk rencana penjualan baru</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi dampak perpanjangan masa garansi (mis. 1 ke 3 tahun)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan satu angka pasti tunggal tanpa rentang kepercayaan saat merencanakan dana cadangan.</p>

  </details>

  <details>
  <summary><h3>D. Evaluasi dampak perpanjangan masa garansi (mis. 1 ke 3 tahun)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan tambahan biaya klaim terhadap daya tarik pemasaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tambahan biaya klaim terhadap daya tarik pemasaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi dampak perpanjangan masa garansi (mis. 1 ke 3 tahun): memastikan pembaca mampu membandingkan tambahan biaya klaim terhadap daya tarik pemasaran.</li><li>Fokus prosedur (3 langkah): Hitung rasio kenaikan klaim $F(T_{w2})/F(T_{w1})$.</li><li>Batasan pembahasan: Tidak membahas elastisitas harga pemasaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila komponen memiliki $\beta > 1$ (keausan), memperpanjang masa garansi dua kali lipat dapat melambungkan biaya klaim jauh lebih besar daripada dua kali lipat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $F(T_w)$ pada masa garansi lama dan baru memakai Weibull; 2. Hitung rasio kenaikan klaim $F(T_{w2})/F(T_{w1})$; 3. Pastikan kenaikan harga jual menutup risiko tambahan tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\eta = 5\text{ thn}$ dan $\beta = 2$, bandingkan $F(1\text{ thn})$ vs $F(3\text{ thn})$. <em>Kunci singkat:</em> $F(1) = 1 - e^{-0{,}04} \approx 3{,}92\%$; $F(3) = 1 - e^{-0{,}36} \approx 30{,}23\%$ (melonjak $7{,}7$ kali lipat).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elastisitas harga pemasaran.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Rentang ketidakpastian proyeksi (skenario batas atas $90\%$)</em>, subbab ini menjadi fondasi langsung untuk <em>Analisis sensitivitas terhadap parameter $\beta$ dan biaya perbaikan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perpanjangan garansi dari 1 ke 3 tahun selalu menaikkan biaya klaim persis 3 kali lipat.</p>

  </details>

  <details>
  <summary><h3>E. Analisis sensitivitas terhadap parameter $\beta$ dan biaya perbaikan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengetahui asumsi mana yang paling mengguncang akurasi anggaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengetahui asumsi mana yang paling mengguncang akurasi anggaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Analisis sensitivitas terhadap parameter $\beta$ dan biaya perbaikan: memastikan pembaca mampu mengetahui asumsi mana yang paling mengguncang akurasi anggaran.</li><li>Fokus prosedur (3 langkah): Evaluasi kenaikan biaya per klaim akibat inflasi suku cadang.</li><li>Batasan pembahasan: Tidak membahas pemodelan risiko asuransi pihak ketiga.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat data awal masih terbatas, kesalahan kecil pada estimasi $\beta$ bisa menggeser prediksi tahun ke-3 secara drastis; uji sensitivitas mengungkap rentang kerentanan anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi ulang proyeksi bila $\beta$ bergeser $\pm 0{,}3$; 2. Evaluasi kenaikan biaya per klaim akibat inflasi suku cadang; 3. Tandai asumsi paling kritis untuk dipantau tiap kuartal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\eta = 5\text{ thn}$, bandingkan $F(2\text{ thn})$ pada $\beta=1{,}5$ vs $\beta=2{,}5$. <em>Kunci singkat:</em> $\beta=1{,}5 \implies 22{,}3\%$; $\beta=2{,}5 \implies 9{,}6\%$ (selisih lebih dari dua kali lipat).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan risiko asuransi pihak ketiga.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi dampak perpanjangan masa garansi (mis. 1 ke 3 tahun)</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep Weibayes (Weibull 1-parameter) dengan $\beta$ asumsi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunci anggaran garansi 3 tahun tanpa meninjau ulang parameter Weibull saat data baru masuk.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Analisis Weibayes untuk data sangat sedikit atau nol gagal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Analisis Weibayes untuk data sangat sedikit atau nol gagal melalui rangkaian materi: Konsep Weibayes (Weibull 1-parameter) dengan $\beta$ asumsi, Menghitung ukuran sampel uji nol gagal pada komponen wear-out, Menangani kasus 1 atau 2 kegagalan di lapangan, Sensitivitas hasil Weibayes terhadap pilihan nilai $\beta$, Kapan Weibayes dilarang dipakai.</p>

  <details>
  <summary><h3>A. Konsep Weibayes (Weibull 1-parameter) dengan $\beta$ asumsi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengestimasi umur karakteristik $\eta$ saat kegagalan belum muncul atau terlalu sedikit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi umur karakteristik $\eta$ saat kegagalan belum muncul atau terlalu sedikit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep Weibayes (Weibull 1-parameter) dengan $\beta$ asumsi: memastikan pembaca mampu mengestimasi umur karakteristik $\eta$ saat kegagalan belum muncul atau terlalu sedikit.</li><li>Fokus prosedur (3 langkah): Hitung jumlah $\sum t_i^\beta$ seluruh unit uji.</li><li>Batasan pembahasan: Tidak membahas distribusi prior Bayesian penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weibayes mengunci nilai $\beta$ berdasarkan pengalaman historis mekanisme gagal serupa (atau literatur), lalu menghitung batas bawah $\eta$ dari total eksposur uji: $\eta = \left[\frac{\sum t_i^\beta}{-\ln(1-C)}\right]^{1/\beta}$ (untuk $r=0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih nilai $\beta$ konservatif dari riwayat keluarga produk serupa; 2. Hitung jumlah $\sum t_i^\beta$ seluruh unit uji; 3. Evaluasi $\eta$ pada tingkat kepercayaan $C$ yang diminta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $10$ unit diuji $1000\text{ jam}$ tanpa gagal ($r=0$) dengan asumsi $\beta=2$ dan $C=90\%$ ($-\ln(0{,}10)\approx 2{,}303$). Berapa $\eta_L$? <em>Kunci singkat:</em> $[10 \times 1000^2 / 2{,}303]^{0{,}5} \approx 2084\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi prior Bayesian penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Analisis sensitivitas terhadap parameter $\beta$ dan biaya perbaikan</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung ukuran sampel uji nol gagal pada komponen wear-out</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nilai $\beta$ terlalu tinggi tanpa bukti riwayat sehingga estimasi $\eta$ menjadi terlalu optimistis.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ukuran sampel uji nol gagal pada komponen wear-out</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memangkas jumlah sampel atau durasi uji secara sah saat $\beta > 1$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas jumlah sampel atau durasi uji secara sah saat $\beta > 1$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung ukuran sampel uji nol gagal pada komponen wear-out: memastikan pembaca mampu memangkas jumlah sampel atau durasi uji secara sah saat $\beta > 1$.</li><li>Fokus prosedur (3 langkah): Hitung kebutuhan jumlah unit $n$ untuk durasi uji $t_{\text{uji}}$ yang tersedia.</li><li>Batasan pembahasan: Tidak membahas risiko salah asumsi $\beta$ pada uji dipercepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada komponen wear-out ($\beta > 1$), pengujian lebih lama terhadap lebih sedikit unit jauh lebih efisien untuk membuktikan umur $B_{10}$ dibanding uji singkat banyak unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan target $B_{10}$, kepercayaan $C$, dan nilai $\beta$; 2. Hitung kebutuhan jumlah unit $n$ untuk durasi uji $t_{\text{uji}}$ yang tersedia; 3. Verifikasi tidak ada mode gagal baru yang terlewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan rumus eksposur $n \cdot (t/\eta)^\beta = -\ln(1-C)$, jika durasi uji digandakan ($2t$) pada $\beta=2$, berapa kali lebih sedikit jumlah unit $n$ yang dibutuhkan? <em>Kunci singkat:</em> $2^2 = 4$ kali lebih sedikit unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko salah asumsi $\beta$ pada uji dipercepat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep Weibayes (Weibull 1-parameter) dengan $\beta$ asumsi</em>, subbab ini menjadi fondasi langsung untuk <em>Menangani kasus 1 atau 2 kegagalan di lapangan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus binomial nol gagal tanpa memanfaatkan informasi $\beta > 1$ sehingga biaya uji membengkak.</p>

  </details>

  <details>
  <summary><h3>C. Menangani kasus 1 atau 2 kegagalan di lapangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan Weibayes dibanding memaksakan garis lurus dari dua titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan Weibayes dibanding memaksakan garis lurus dari dua titik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menangani kasus 1 atau 2 kegagalan di lapangan: memastikan pembaca mampu menggunakan Weibayes dibanding memaksakan garis lurus dari dua titik.</li><li>Fokus prosedur (3 langkah): Hitung $\hat{\eta} = \left(\frac{\sum t_i^\beta}{r}\right)^{1/\beta}$.</li><li>Batasan pembahasan: Tidak mencakup regresi Bayesian MCMC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua titik kegagalan menghasilkan kemiringan $\beta$ yang nyaris acak; Weibayes memberi estimasi batas bawah umur jauh lebih stabil dan dapat dipertanggungjawabkan secara teknis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan nilai $\beta$ dari mekanisme gagal sejenis (mis. $\beta=1{,}5$–$3$ untuk lelah); 2. Hitung $\hat{\eta} = \left(\frac{\sum t_i^\beta}{r}\right)^{1/\beta}$; 3. Evaluasi batas bawah kepercayaannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\beta=2$, total $\sum t_i^2 = 8\times 10^6\text{ jam}^2$ dan $r = 2$ gagal. Berapa $\hat{\eta}$ Weibayes? <em>Kunci singkat:</em> $(8\times 10^6 / 2)^{0{,}5} = 2000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi Bayesian MCMC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung ukuran sampel uji nol gagal pada komponen wear-out</em>, subbab ini menjadi fondasi langsung untuk <em>Sensitivitas hasil Weibayes terhadap pilihan nilai $\beta$</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik garis Weibull 2P langsung dari 2 titik kegagalan hingga muncul angka $\beta = 12$ yang tak masuk akal.</p>

  </details>

  <details>
  <summary><h3>D. Sensitivitas hasil Weibayes terhadap pilihan nilai $\beta$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memeriksa seberapa besar prediksi berubah saat $\beta$ digeser.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa seberapa besar prediksi berubah saat $\beta$ digeser.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Sensitivitas hasil Weibayes terhadap pilihan nilai $\beta$: memastikan pembaca mampu memeriksa seberapa besar prediksi berubah saat $\beta$ digeser.</li><li>Fokus prosedur (3 langkah): Bandingkan apakah keduanya tetap lolos batas target.</li><li>Batasan pembahasan: Tidak membahas elicitation opini ahli statistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena seluruh kesimpulan Weibayes bertumpu pada $\beta$ asumsi, insinyur wajib menyajikan rentang hasil untuk sedikitnya dua nilai $\beta$ (konservatif dan nominal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $R(t_{\text{misi}})$ memakai $\beta$ rendah (konservatif) dan $\beta$ nominal; 2. Bandingkan apakah keduanya tetap lolos batas target; 3. Pilih angka konservatif untuk keputusan keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $t=500\text{ jam}$ dan $\eta=2000\text{ jam}$ ($t/\eta = 0{,}25$), bandingkan $R(500)$ pada $\beta=1{,}5$ vs $\beta=2{,}5$. <em>Kunci singkat:</em> $\beta=1{,}5 \implies 88{,}2\%$; $\beta=2{,}5 \implies 96{,}9\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elicitation opini ahli statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menangani kasus 1 atau 2 kegagalan di lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Kapan Weibayes dilarang dipakai</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan asumsi nilai $\beta$ sehingga pembaca mengira hasil Weibayes murni berasal dari data.</p>

  </details>

  <details>
  <summary><h3>E. Kapan Weibayes dilarang dipakai</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengenali situasi di mana asumsi satu parameter justru berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi di mana asumsi satu parameter justru berbahaya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kapan Weibayes dilarang dipakai: memastikan pembaca mampu mengenali situasi di mana asumsi satu parameter justru berbahaya.</li><li>Fokus prosedur (3 langkah): Hentikan Weibayes bila data menunjukkan indikasi infant mortality tak terduga.</li><li>Batasan pembahasan: Tidak membahas pengujian sertifikasi regulasi spesifik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Weibayes tidak boleh dipakai bila mekanisme kegagalan benar-benar baru tanpa sejarah pembanding, atau bila dicurigai adanya campuran dua mode gagal berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah mode gagal sudah terbukti pada keluarga produk lama; 2. Hentikan Weibayes bila data menunjukkan indikasi infant mortality tak terduga; 3. Perpanjang pengujian untuk mengumpulkan gagal aktual.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah desain baterai baru belum punya riwayat $\beta$ sama sekali. Apakah Weibayes tepat untuk klaim keselamatan 10 tahun? <em>Kunci singkat:</em> Tidak, karena tidak ada dasar historis sah untuk mengunci nilai $\beta$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian sertifikasi regulasi spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Sensitivitas hasil Weibayes terhadap pilihan nilai $\beta$</em>, subbab ini menjadi fondasi langsung untuk <em>Konsep keandalan bersyarat untuk proyeksi sisa umur</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Weibayes pada teknologi baru demi memotong anggaran validasi pengujian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Memprediksi sisa umur armada (fleet remaining life)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Memprediksi sisa umur armada (fleet remaining life) melalui rangkaian materi: Konsep keandalan bersyarat untuk proyeksi sisa umur, Mengidentifikasi lonjakan kegagalan serentak (bow wave), Menentukan prioritas inspeksi dan overhaul armada, Peramalan kebutuhan suku cadang tahunan (spares provisioning), Evaluasi keputusan perpanjang umur vs ganti armada baru.</p>

  <details>
  <summary><h3>A. Konsep keandalan bersyarat untuk proyeksi sisa umur</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memperkirakan kapan komponen yang sedang berjalan harus diganti.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan kapan komponen yang sedang berjalan harus diganti.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Konsep keandalan bersyarat untuk proyeksi sisa umur: memastikan pembaca mampu memperkirakan kapan komponen yang sedang berjalan harus diganti.</li><li>Fokus prosedur (3 langkah): Hitung peluang gagal tiap unit dalam $\Delta t$ mendatang.</li><li>Batasan pembahasan: Tidak mencakup analisis rantai pasok multi-lokasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk unit aktif berumur $t_0$, peluang gagal dalam horizon $\Delta t$ ke depan adalah $F(\Delta t|t_0) = 1 - \frac{R(t_0 + \Delta t)}{R(t_0)}$; jumlah ekspektasi gagal armada adalah penjumlahan seluruh unit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar umur operasi aktual $t_{0,i}$ setiap unit di armada; 2. Hitung peluang gagal tiap unit dalam $\Delta t$ mendatang; 3. Jumlahkan seluruh peluang untuk memprediksi kebutuhan perbaikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit berumur $t_0 = 4000\text{ jam}$ ($\beta=2, \eta=5000\text{ jam}$). Berapa rasio $R(5000)/R(4000)$ untuk peluang tahan $1000\text{ jam}$ lagi? <em>Kunci singkat:</em> $e^{-1} / e^{-0{,}64} = e^{-0{,}36} \approx 0{,}6977$ ($69{,}8\%$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis rantai pasok multi-lokasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kapan Weibayes dilarang dipakai</em>, subbab ini menjadi fondasi langsung untuk <em>Mengidentifikasi lonjakan kegagalan serentak (bow wave)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sisa umur armada memakai peluang gagal unit baru tanpa kondisi umur berjalan $t_0$.</p>

  </details>

  <details>
  <summary><h3>B. Mengidentifikasi lonjakan kegagalan serentak (bow wave)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi gelombang penggantian massal akibat pembelian serentak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi gelombang penggantian massal akibat pembelian serentak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengidentifikasi lonjakan kegagalan serentak (bow wave): memastikan pembaca mampu mengantisipasi gelombang penggantian massal akibat pembelian serentak.</li><li>Fokus prosedur (3 langkah): Proyeksi jumlah gagal tahunan untuk 3–5 tahun ke depan.</li><li>Batasan pembahasan: Tidak membahas perencanaan anggaran modal CAPEX jangka panjang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila pabrik membeli ratusan mesin pada tahun yang sama dan komponen memiliki $\beta > 1$ tinggi, kegagalan akan meledak bersamaan beberapa tahun kemudian (bow wave).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot distribusi umur seluruh aset aktif armada; 2. Proyeksi jumlah gagal tahunan untuk 3–5 tahun ke depan; 3. Jadwalkan penggantian bertahap (staggered) untuk meratakan beban anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $50$ unit berumur sama punya peluang gagal $40\%$ dalam tahun ke-5. Berapa unit yang diperkirakan gagal serentak? <em>Kunci singkat:</em> $50 \times 0{,}40 = 20$ unit (lonjakan beban bengkel).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan anggaran modal CAPEX jangka panjang.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Konsep keandalan bersyarat untuk proyeksi sisa umur</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan prioritas inspeksi dan overhaul armada</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyiapkan stok suku cadang hanya berdasarkan rata-rata gagal tahun lalu saat armada masih muda.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan prioritas inspeksi dan overhaul armada</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengalokasikan teknisi ke unit dengan risiko gagal tertinggi lebih dulu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalokasikan teknisi ke unit dengan risiko gagal tertinggi lebih dulu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan prioritas inspeksi dan overhaul armada: memastikan pembaca mampu mengalokasikan teknisi ke unit dengan risiko gagal tertinggi lebih dulu.</li><li>Fokus prosedur (3 langkah): Pilih 10–20% unit berisiko tertinggi.</li><li>Batasan pembahasan: Tidak membahas algoritma penjadwalan kru harian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengurutkan aset berdasarkan nilai peluang gagal bersyarat dalam 3 bulan ke depan memaksimalkan dampak pencegahan downtime pada keterbatasan jumlah teknisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung skor risiko gagal 90 hari untuk tiap unit; 2. Pilih 10–20% unit berisiko tertinggi; 3. Jadwalkan inspeksi atau penggantian lebih awal pada unit prioritas tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Unit X ($t_0 = 8000\text{ jam}$) memiliki peluang gagal $30\%$ dalam 90 hari, sedangkan Unit Y ($t_0 = 2000\text{ jam}$) hanya $2\%$. Mana yang diinspeksi dulu? <em>Kunci singkat:</em> Unit X karena risikonya $15$ kali lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma penjadwalan kru harian.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengidentifikasi lonjakan kegagalan serentak (bow wave)</em>, subbab ini menjadi fondasi langsung untuk <em>Peramalan kebutuhan suku cadang tahunan (spares provisioning)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menginspeksi seluruh mesin berdasarkan nomor urut ruangan alih-alih urutan umur dan risiko gagal.</p>

  </details>

  <details>
  <summary><h3>D. Peramalan kebutuhan suku cadang tahunan (spares provisioning)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyeimbangkan biaya simpan gudang terhadap risiko kehabisan stok.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeimbangkan biaya simpan gudang terhadap risiko kehabisan stok.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peramalan kebutuhan suku cadang tahunan (spares provisioning): memastikan pembaca mampu menyeimbangkan biaya simpan gudang terhadap risiko kehabisan stok.</li><li>Fokus prosedur (3 langkah): Evaluasi kumulatif Poisson untuk berbagai tingkat stok.</li><li>Batasan pembahasan: Tidak mencakup sistem inventori multi-echelon kompleks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menjumlahkan peluang gagal armada ($\mu$) selama waktu tunggu pengiriman pemasok, distribusi Poisson menghitung jumlah cadangan minimum agar peluang siap pakai mencapai $95\%$–$99\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total ekspektasi gagal selama lead time pemasok; 2. Evaluasi kumulatif Poisson untuk berbagai tingkat stok; 3. Tetapkan titik pemesanan ulang (reorder point).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ekspektasi gagal armada selama lead time adalah $\mu = 3$ unit. Berapa stok minimum agar $P(X \le s) \ge 0{,}90$? <em>Kunci singkat:</em> Cek Poisson $\mu=3$: $P(X \le 5) \approx 0{,}916$ sehingga minimal $5$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem inventori multi-echelon kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan prioritas inspeksi dan overhaul armada</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi keputusan perpanjang umur vs ganti armada baru</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan stok tepat $3$ unit untuk ekspektasi $3$ gagal sehingga risiko kehabisan stok mencapai $\approx 35\%$.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi keputusan perpanjang umur vs ganti armada baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan kurva Weibull untuk menentukan titik ekonomis pensiun aset.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan kurva Weibull untuk menentukan titik ekonomis pensiun aset.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi keputusan perpanjang umur vs ganti armada baru: memastikan pembaca mampu menggunakan kurva Weibull untuk menentukan titik ekonomis pensiun aset.</li><li>Fokus prosedur (3 langkah): Bandingkan dengan biaya penyusutan dan perawatan unit baru.</li><li>Batasan pembahasan: Tidak mencakup aspek pajak penjualan aset bekas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat biaya perawatan tahunan armada tua melampaui biaya kepemilikan tahunan aset baru, pensiun bertahap berbasis data keandalan menjadi langkah bisnis rasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung proyeksi gagal dan biaya perbaikan 2 tahun ke depan; 2. Bandingkan dengan biaya penyusutan dan perawatan unit baru; 3. Rencanakan jadwal peremajaan bertahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Biaya perbaikan tahunan armada tua naik ke USD 120.000 dibanding biaya tahunan unit baru USD 90.000. Berapa penghematan per tahun jika diremajakan? <em>Kunci singkat:</em> USD $30.000$/tahun.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aspek pajak penjualan aset bekas.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peramalan kebutuhan suku cadang tahunan (spares provisioning)</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa Weibull biasa tak tepat untuk urutan gagal sistem berulang</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus memperbaiki aset tua karena sudah lunas meski biaya downtime dan suku cadangnya melebihi aset baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Weibull untuk sistem dapat diperbaiki (NHPP & Crow-AMSAA)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Weibull untuk sistem dapat diperbaiki (NHPP & Crow-AMSAA) melalui rangkaian materi: Mengapa Weibull biasa tak tepat untuk urutan gagal sistem berulang, Model Crow-AMSAA (Power Law NHPP) untuk tren perbaikan/memburuk, Menghitung MTBF sesaat (instantaneous MTBF) sistem berjalan, Mengukur keberhasilan proyek perbaikan keandalan di pabrik, Kapan harus mereset jam sistem setelah overhaul total.</p>

  <details>
  <summary><h3>A. Mengapa Weibull biasa tak tepat untuk urutan gagal sistem berulang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami perbedaan data waktu antar-gagal (TBF) dan waktu kumulatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami perbedaan data waktu antar-gagal (TBF) dan waktu kumulatif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa Weibull biasa tak tepat untuk urutan gagal sistem berulang: memastikan pembaca mampu memahami perbedaan data waktu antar-gagal (TBF) dan waktu kumulatif.</li><li>Fokus prosedur (3 langkah): Cek apakah laju gagal sistem naik, datar, atau turun.</li><li>Batasan pembahasan: Tidak menurunkan derivasi proses titik stokastik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika pompa diperbaiki seadanya (minimal repair) tanpa mengganti seluruh bagian, urutan waktu antar-gagal cenderung memendek atau memanjang; data semacam ini dianalisis dengan model proses NHPP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot jumlah kegagalan kumulatif $N(t)$ terhadap waktu operasi kumulatif $t$; 2. Cek apakah laju gagal sistem naik, datar, atau turun; 3. Pilih Crow-AMSAA bila terjadi tren jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah gagal kumulatif pompa adalah $1$ di $1000\text{ jam}$, $2$ di $1800\text{ jam}$, $3$ di $2300\text{ jam}$, dan $4$ di $2600\text{ jam}$. Apa trennya? <em>Kunci singkat:</em> Selang antar-gagal memendek ($1000, 800, 500, 300\text{ jam}$), tanda memburuk (wear-out sistem).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan derivasi proses titik stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi keputusan perpanjang umur vs ganti armada baru</em>, subbab ini menjadi fondasi langsung untuk <em>Model Crow-AMSAA (Power Law NHPP) untuk tren perbaikan/memburuk</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengacak urutan TBF pompa berulang lalu memasukkannya ke plot Weibull biasa seolah saling independen.</p>

  </details>

  <details>
  <summary><h3>B. Model Crow-AMSAA (Power Law NHPP) untuk tren perbaikan/memburuk</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menafsirkan parameter $\beta$ Crow-AMSAA terhadap kinerja armada.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan parameter $\beta$ Crow-AMSAA terhadap kinerja armada.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Model Crow-AMSAA (Power Law NHPP) untuk tren perbaikan/memburuk: memastikan pembaca mampu menafsirkan parameter $\beta$ Crow-AMSAA terhadap kinerja armada.</li><li>Fokus prosedur (3 langkah): Hitung $\hat{\beta} = \frac{n}{\sum_{i=1}^n \ln(T/t_i)}$.</li><li>Batasan pembahasan: Tidak membahas uji goodness-of-fit Cramér-von Mises.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model Crow-AMSAA menyatakan ekspektasi gagal kumulatif $N(t) = \lambda t^{\beta}$, dengan $\beta < 1$ berarti keandalan membaik (growth), $\beta = 1$ stabil, dan $\beta > 1$ memburuk (deteriorating).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu gagal kumulatif $t_1, \dots, t_n$ hingga waktu henti $T$; 2. Hitung $\hat{\beta} = \frac{n}{\sum_{i=1}^n \ln(T/t_i)}$; 3. Tafsirkan arah tren sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua kegagalan terjadi di $t_1 = 200$ dan $t_2 = 800$ dengan $T = 1000$. Hitung $\hat{\beta}$ Crow-AMSAA. <em>Kunci singkat:</em> $2 / (\ln 5 + \ln 1{,}25) = 2 / (1{,}609 + 0{,}223) \approx 1{,}09$ (sedikit memburuk).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji goodness-of-fit Cramér-von Mises.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa Weibull biasa tak tepat untuk urutan gagal sistem berulang</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung MTBF sesaat (instantaneous MTBF) sistem berjalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai $\beta$ Crow-AMSAA langsung dengan parameter bentuk Weibull populasi tunggal.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung MTBF sesaat (instantaneous MTBF) sistem berjalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menilai tingkat kesehatan terkini saat sistem mengalami tren berubah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai tingkat kesehatan terkini saat sistem mengalami tren berubah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung MTBF sesaat (instantaneous MTBF) sistem berjalan: memastikan pembaca mampu menilai tingkat kesehatan terkini saat sistem mengalami tren berubah.</li><li>Fokus prosedur (3 langkah): Evaluasi $\rho(t)$ di umur kumulatif terkini.</li><li>Batasan pembahasan: Tidak membahas transisi perbaikan overhaul besar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju intensitas gagal sesaat Crow-AMSAA adalah $\rho(t) = \lambda \beta t^{\beta-1}$, sehingga MTBF sesaat pada waktu $t$ adalah $1/\rho(t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung parameter $\hat{\lambda} = n / T^{\hat{\beta}}$ dan $\hat{\beta}$; 2. Evaluasi $\rho(t)$ di umur kumulatif terkini; 3. Ambil kebalikannya untuk MTBF sesaat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\rho(1000) = 0{,}004/\text{jam}$, berapa MTBF sesaat sistem pada $1000\text{ jam}$? <em>Kunci singkat:</em> $1 / 0{,}004 = 250\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transisi perbaikan overhaul besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Model Crow-AMSAA (Power Law NHPP) untuk tren perbaikan/memburuk</em>, subbab ini menjadi fondasi langsung untuk <em>Mengukur keberhasilan proyek perbaikan keandalan di pabrik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan rata-rata MTBF historis total saat kinerja mesin sebenarnya baru saja merosot tajam.</p>

  </details>

  <details>
  <summary><h3>D. Mengukur keberhasilan proyek perbaikan keandalan di pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membuktikan penurunan laju gagal setelah modifikasi desain diterapkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan penurunan laju gagal setelah modifikasi desain diterapkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengukur keberhasilan proyek perbaikan keandalan di pabrik: memastikan pembaca mampu membuktikan penurunan laju gagal setelah modifikasi desain diterapkan.</li><li>Fokus prosedur (3 langkah): Tandai garis vertikal tanggal implementasi perbaikan.</li><li>Batasan pembahasan: Tidak membahas evaluasi finansial bonus tim.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membandingkan kemiringan kurva Crow-AMSAA sebelum dan sesudah modifikasi (uji perubahan tren), tim dapat membuktikan apakah perbaikan benar-benar memperlambat kerusakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar garis $N(t)$ kumulatif sebelum modifikasi; 2. Tandai garis vertikal tanggal implementasi perbaikan; 3. Bandingkan laju gagal setelah tanggal tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebelum perbaikan terjadi $12$ gagal dalam $6\text{ bulan}$ ($2$/bulan); sesudah perbaikan $3$ gagal dalam $6\text{ bulan}$ ($0{,}5$/bulan). Berapa persen penurunannya? <em>Kunci singkat:</em> $((2 - 0{,}5)/2)\times 100\% = 75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi finansial bonus tim.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung MTBF sesaat (instantaneous MTBF) sistem berjalan</em>, subbab ini menjadi fondasi langsung untuk <em>Kapan harus mereset jam sistem setelah overhaul total</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pemantauan tren sebulan setelah modifikasi karena menganggap masalah sudah selesai.</p>

  </details>

  <details>
  <summary><h3>E. Kapan harus mereset jam sistem setelah overhaul total</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan siklus pembaruan besar dari riwayat kerusakan lama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan siklus pembaruan besar dari riwayat kerusakan lama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kapan harus mereset jam sistem setelah overhaul total: memastikan pembaca mampu memisahkan siklus pembaruan besar dari riwayat kerusakan lama.</li><li>Fokus prosedur (3 langkah): Tandai titik reset jam hanya untuk aset yang benar-benar diperbarui.</li><li>Batasan pembahasan: Tidak mencakup model Virtual Age Kijima.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika overhaul total mengganti seluruh komponen aus hingga kondisi mendekati baru, mulailah pengamatan Crow-AMSAA baru dari titik overhaul tersebut agar data lama tidak mencemari tren baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dokumentasikan ruang lingkup suku cadang yang diganti saat overhaul; 2. Tandai titik reset jam hanya untuk aset yang benar-benar diperbarui; 3. Bandingkan kurva siklus baru vs siklus lama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin menjalani overhaul penuh pada $20.000\text{ jam}$ dan rusak lagi di $25.000\text{ jam}$. Berapa jam operasi siklus barunya? <em>Kunci singkat:</em> $25.000 - 20.000 = 5000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model Virtual Age Kijima.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengukur keberhasilan proyek perbaikan keandalan di pabrik</em>, subbab ini menjadi fondasi langsung untuk <em>Mengapa memantau degradasi menghemat waktu dibanding menunggu gagal</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur riwayat kerusakan 10 tahun lalu dengan data pasca-overhaul total tanpa pemisahan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Analisis Weibull dari data degradasi (degradation modeling)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Analisis Weibull dari data degradasi (degradation modeling) melalui rangkaian materi: Mengapa memantau degradasi menghemat waktu dibanding menunggu gagal, Mengonversi waktu gagal semu ke distribusi Weibull, Menangani tren degradasi non-linier (mis. pertumbuhan retak), Menetapkan ambang peringatan dini sebelum batas gagal $D_f$, Validasi silang model degradasi dengan kegagalan aktual lapangan.</p>

  <details>
  <summary><h3>A. Mengapa memantau degradasi menghemat waktu dibanding menunggu gagal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengekstrak informasi umur bahkan dari unit yang belum rusak sama sekali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak informasi umur bahkan dari unit yang belum rusak sama sekali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengapa memantau degradasi menghemat waktu dibanding menunggu gagal: memastikan pembaca mampu mengekstrak informasi umur bahkan dari unit yang belum rusak sama sekali.</li><li>Fokus prosedur (3 langkah): Ukur nilai degradasi pada beberapa titik waktu per unit.</li><li>Batasan pembahasan: Tidak mencakup model proses Wiener stokastik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak komponen gagal perlahan (aus rem, penipisan pipa, penurunan kapasitas baterai); mengukur laju degradasi memungkinkan estimasi waktu mencapai ambang gagal ($D_f$) jauh sebelum patah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan parameter degradasi fisik terukur dan ambang batas gagal $D_f$; 2. Ukur nilai degradasi pada beberapa titik waktu per unit; 3. Ekstrapolasi waktu gagal semu (pseudo-failure time).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dinding pipa tebal awal $10\text{ mm}$ dengan batas minimum aman $6\text{ mm}$ menipis rata-rata $0{,}5\text{ mm/tahun}$. Berapa estimasi umur hingga batas aman? <em>Kunci singkat:</em> $(10 - 6) / 0{,}5 = 8\text{ tahun}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model proses Wiener stokastik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kapan harus mereset jam sistem setelah overhaul total</em>, subbab ini menjadi fondasi langsung untuk <em>Mengonversi waktu gagal semu ke distribusi Weibull</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengaplikasikan model degradasi linier pada kegagalan kejut listrik mendadak.</p>

  </details>

  <details>
  <summary><h3>B. Mengonversi waktu gagal semu ke distribusi Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membangun kurva $R(t)$ dari variasi laju degradasi antar unit sampel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun kurva $R(t)$ dari variasi laju degradasi antar unit sampel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengonversi waktu gagal semu ke distribusi Weibull: memastikan pembaca mampu membangun kurva $R(t)$ dari variasi laju degradasi antar unit sampel.</li><li>Fokus prosedur (3 langkah): Hitung waktu potong terhadap garis batas $D_f$.</li><li>Batasan pembahasan: Tidak membahas propagasi ketidakpastian regresi ganda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah setiap unit uji menghasilkan satu nilai estimasi waktu tembus ambang $D_f$ (pseudo-failure time), seluruh nilai tersebut dianalisis dengan Weibull standar untuk menghitung $B_{10}$ dan $R(t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fit garis tren degradasi pada tiap sampel unit; 2. Hitung waktu potong terhadap garis batas $D_f$; 3. Masukkan kumpulan waktu tersebut ke plot Weibull.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Lima pipa mencatat laju korosi berbeda sehingga waktu mencapai batas $6\text{ mm}$ adalah $6, 7, 8, 9, 10\text{ tahun}$. Berapa median umur semunya? <em>Kunci singkat:</em> $8{,}0\text{ tahun}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas propagasi ketidakpastian regresi ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengapa memantau degradasi menghemat waktu dibanding menunggu gagal</em>, subbab ini menjadi fondasi langsung untuk <em>Menangani tren degradasi non-linier (mis. pertumbuhan retak)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu laju degradasi rata-rata tunggal sehingga variasi antar unit tersembunyi.</p>

  </details>

  <details>
  <summary><h3>C. Menangani tren degradasi non-linier (mis. pertumbuhan retak)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih transformasi kurva yang sesuai mekanisme fisik degradasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih transformasi kurva yang sesuai mekanisme fisik degradasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menangani tren degradasi non-linier (mis. pertumbuhan retak): memastikan pembaca mampu memilih transformasi kurva yang sesuai mekanisme fisik degradasi.</li><li>Fokus prosedur (3 langkah): Pilih bentuk fungsi yang selaras dengan fisika mekanismenya.</li><li>Batasan pembahasan: Tidak membahas persamaan Paris-Erdogan lengkap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Degradasi tidak selalu linier; keausan gesek bisa melaju cepat lalu melandai, sedangkan korosi sumuran dan retak lelah sering meningkat secara eksponensial atau pangkat waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot data degradasi vs waktu pada beberapa skala (linier, log, akar); 2. Pilih bentuk fungsi yang selaras dengan fisika mekanismenya; 3. Waspadai ekstrapolasi terlalu jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laju retak berlipat ganda setiap $1000\text{ siklus}$. Jika awal $0{,}1\text{ mm}$ di siklus $0$, berapa panjangnya di siklus $3000$? <em>Kunci singkat:</em> $0{,}1 \times 2^3 = 0{,}8\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persamaan Paris-Erdogan lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengonversi waktu gagal semu ke distribusi Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Menetapkan ambang peringatan dini sebelum batas gagal $D_f$</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik garis lurus ekstrapolasi pada data degradasi baterai yang melengkung tajam mendekati akhir umur.</p>

  </details>

  <details>
  <summary><h3>D. Menetapkan ambang peringatan dini sebelum batas gagal $D_f$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyisakan margin waktu aman untuk perencanaan perbaikan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyisakan margin waktu aman untuk perencanaan perbaikan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menetapkan ambang peringatan dini sebelum batas gagal $D_f$: memastikan pembaca mampu menyisakan margin waktu aman untuk perencanaan perbaikan.</li><li>Fokus prosedur (3 langkah): Tetapkan ambang peringatan dini di $D_0 + 0{,}75(D_f - D_0)$.</li><li>Batasan pembahasan: Tidak mencakup penentuan ambang berbasis AI.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menempatkan batas alarm pada $70$–$80\%$ dari jarak degradasi menuju batas $D_f$ memastikan tim punya waktu memesan suku cadang dan menjadwalkan perbaikan sebelum aset benar-benar gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan nilai awal $D_0$ dan batas gagal $D_f$; 2. Tetapkan ambang peringatan dini di $D_0 + 0{,}75(D_f - D_0)$; 3. Siapkan prosedur respon saat alarm tercapai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketebalan kampas rem awal $12\text{ mm}$ dan batas gagal $2\text{ mm}$ (rentang aus $10\text{ mm}$). Pada tebal berapa alarm $75\%$ aus berbunyi? <em>Kunci singkat:</em> $12 - 0{,}75(10) = 4{,}5\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penentuan ambang berbasis AI.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menangani tren degradasi non-linier (mis. pertumbuhan retak)</em>, subbab ini menjadi fondasi langsung untuk <em>Validasi silang model degradasi dengan kegagalan aktual lapangan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan alarm tepat pada batas gagal $2\text{ mm}$ sehingga tak ada jeda waktu persiapan perbaikan.</p>

  </details>

  <details>
  <summary><h3>E. Validasi silang model degradasi dengan kegagalan aktual lapangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan prediksi pseudo-failure selaras dengan kenyataan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan prediksi pseudo-failure selaras dengan kenyataan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Validasi silang model degradasi dengan kegagalan aktual lapangan: memastikan pembaca mampu memastikan prediksi pseudo-failure selaras dengan kenyataan.</li><li>Fokus prosedur (3 langkah): Bandingkan dengan posisi $B_{10}$ prediksi degradasi.</li><li>Batasan pembahasan: Tidak membahas kalibrasi Bayesian dinamis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Begitu beberapa unit akhirnya benar-benar gagal di lapangan, bandingkan waktu gagal aktualnya dengan kurva Weibull degradasi guna mengkalibrasi ulang asumsi ambang $D_f$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu gagal aktual pertama di lapangan; 2. Bandingkan dengan posisi $B_{10}$ prediksi degradasi; 3. Sesuaikan ambang atau model kurva bila terjadi selisih sistematis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Model degradasi memprediksi $B_{10}=8\text{ thn}$ namun $10\%$ armada mulai gagal di $6\text{ thn}$. Berapa persen galat optimisme model? <em>Kunci singkat:</em> $((8 - 6)/6)\times 100\% \approx 33{,}3\%$ terlalu optimistis.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalibrasi Bayesian dinamis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menetapkan ambang peringatan dini sebelum batas gagal $D_f$</em>, subbab ini menjadi fondasi langsung untuk <em>Asumsi utama ALT: parameter bentuk $\beta$ tetap sama antar stres</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan model degradasi lama tanpa pernah mencocokkannya dengan laporan gagal aktual.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pemodelan percepatan umur (ALT) dengan Weibull</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Pemodelan percepatan umur (ALT) dengan Weibull melalui rangkaian materi: Asumsi utama ALT: parameter bentuk $\beta$ tetap sama antar stres, Model Arrhenius-Weibull untuk percepatan suhu, Model Inverse Power Law (IPL) untuk percepatan beban dan tegangan, Menghitung umur $B_{10}$ lapangan dari uji percepatan, Evaluasi risiko ekstrapolasi berlebih pada ALT.</p>

  <details>
  <summary><h3>A. Asumsi utama ALT: parameter bentuk $\beta$ tetap sama antar stres</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan mekanisme kegagalan di uji dipercepat sama dengan lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan mekanisme kegagalan di uji dipercepat sama dengan lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Asumsi utama ALT: parameter bentuk $\beta$ tetap sama antar stres: memastikan pembaca mampu memastikan mekanisme kegagalan di uji dipercepat sama dengan lapangan.</li><li>Fokus prosedur (3 langkah): Periksa apakah kemiringan garis ($\beta$) saling sejajar.</li><li>Batasan pembahasan: Tidak mengulas rumus maksimum likelihood multivariat ALT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada model Accelerated Life Testing (ALT) sah, kenaikan tingkat stres (suhu, beban, tegangan) hanya menggeser skala umur $\eta$, sementara nilai $\beta$ tetap konstan paralel di kertas Weibull.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot garis Weibull untuk tiap tingkat stres pada satu grafik; 2. Periksa apakah kemiringan garis ($\beta$) saling sejajar; 3. Hentikan ekstrapolasi bila satu garis miring berbeda drastis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji di $85^\circ\text{C}$ memberi $\beta=2{,}4$ dan di $105^\circ\text{C}$ memberi $\beta=2{,}5$, tetapi di $125^\circ\text{C}$ jatuh ke $\beta=0{,}9$. Apa maknanya? <em>Kunci singkat:</em> Suhu $125^\circ\text{C}$ memicu mode gagal baru sehingga datanya tak boleh dipakai untuk ekstrapolasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas rumus maksimum likelihood multivariat ALT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Validasi silang model degradasi dengan kegagalan aktual lapangan</em>, subbab ini menjadi fondasi langsung untuk <em>Model Arrhenius-Weibull untuk percepatan suhu</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan data suhu ekstrem yang sudah merusak material ke dalam satu model percepatan tunggal.</p>

  </details>

  <details>
  <summary><h3>B. Model Arrhenius-Weibull untuk percepatan suhu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung umur karakteristik $\eta$ pada suhu operasi normal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung umur karakteristik $\eta$ pada suhu operasi normal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Model Arrhenius-Weibull untuk percepatan suhu: memastikan pembaca mampu menghitung umur karakteristik $\eta$ pada suhu operasi normal.</li><li>Fokus prosedur (3 langkah): Hitung faktor percepatan $AF$ antar suhu uji dan suhu operasi.</li><li>Batasan pembahasan: Tidak membahas penentuan $E_a$ dari literatur kimia spesifik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggabungkan hukum Arrhenius dengan Weibull, nilai $\eta$ pada suhu operasi $T_u$ dihitung dari suhu uji $T_t$ menggunakan $\eta_u = \eta_t \cdot AF$, dengan $AF = \exp\left[\frac{E_a}{k_B}\left(\frac{1}{T_u} - \frac{1}{T_t}\right)\right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi seluruh suhu ke Kelvin; 2. Hitung faktor percepatan $AF$ antar suhu uji dan suhu operasi; 3. Kalikan $\eta_t \times AF$ untuk memperoleh $\eta_u$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil uji suhu tinggi memberi $\eta_t = 500\text{ jam}$ dengan faktor percepatan terukur $AF = 20$, berapa $\eta$ pada suhu normal? <em>Kunci singkat:</em> $500 \times 20 = 10.000\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan $E_a$ dari literatur kimia spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Asumsi utama ALT: parameter bentuk $\beta$ tetap sama antar stres</em>, subbab ini menjadi fondasi langsung untuk <em>Model Inverse Power Law (IPL) untuk percepatan beban dan tegangan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor percepatan suhu tinggi yang diestimasi tanpa selang kepercayaan pada kontrak garansi.</p>

  </details>

  <details>
  <summary><h3>C. Model Inverse Power Law (IPL) untuk percepatan beban dan tegangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan kenaikan beban mekanik atau listrik dengan pemendekan umur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kenaikan beban mekanik atau listrik dengan pemendekan umur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Model Inverse Power Law (IPL) untuk percepatan beban dan tegangan: memastikan pembaca mampu menghubungkan kenaikan beban mekanik atau listrik dengan pemendekan umur.</li><li>Fokus prosedur (3 langkah): Estimasi eksponen stres $n$ dari minimal dua tingkat uji.</li><li>Batasan pembahasan: Tidak membahas model gabungan Eyring suhu-kelembapan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model IPL menyatakan $\eta(V) = A \cdot V^{-n}$, sehingga rasio umur antara beban rendah $V_u$ dan tinggi $V_t$ adalah $AF = (V_t / V_u)^n$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tingkat beban operasi $V_u$ dan beban uji $V_t$; 2. Estimasi eksponen stres $n$ dari minimal dua tingkat uji; 3. Evaluasi $AF = (V_t / V_u)^n$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen diuji pada beban $V_t = 2 V_u$ dengan eksponen $n = 3$ (seperti bantalan bola). Berapa faktor percepatan $AF$? <em>Kunci singkat:</em> $2^3 = 8$ kali lebih cepat gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model gabungan Eyring suhu-kelembapan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Model Arrhenius-Weibull untuk percepatan suhu</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung umur $B_{10}$ lapangan dari uji percepatan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan beban $2\times$ hanya mempercepat gagal $2\times$ pada sistem kelelahan.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung umur $B_{10}$ lapangan dari uji percepatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan hasil uji beberapa minggu ke estimasi garansi tahunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan hasil uji beberapa minggu ke estimasi garansi tahunan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung umur $B_{10}$ lapangan dari uji percepatan: memastikan pembaca mampu menerjemahkan hasil uji beberapa minggu ke estimasi garansi tahunan.</li><li>Fokus prosedur (3 langkah): Kalikan dengan faktor percepatan $AF$.</li><li>Batasan pembahasan: Tidak membahas desain uji step-stress ALT.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $\eta_u = AF \cdot \eta_t$ dan $\beta$ sama, umur $B_{10}$ di kondisi normal langsung diperoleh sebagai $B_{10,u} = AF \cdot B_{10,t}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $B_{10,t}$ pada kondisi uji dipercepat; 2. Kalikan dengan faktor percepatan $AF$; 3. Sertakan analisis batas bawah kepercayaan untuk keamanan keputusan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji dipercepat menghasilkan $B_{10,t} = 300\text{ jam}$ dengan $AF = 12$. Berapa proyeksi $B_{10}$ kondisi normal? <em>Kunci singkat:</em> $300 \times 12 = 3600\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain uji step-stress ALT.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Model Inverse Power Law (IPL) untuk percepatan beban dan tegangan</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi risiko ekstrapolasi berlebih pada ALT</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\beta$ dengan $AF$ alih-alih hanya mengalikan parameter skala waktu ($\eta$ atau $B_{10}$).</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi risiko ekstrapolasi berlebih pada ALT</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membatasi faktor percepatan agar prediksi tetap realistis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membatasi faktor percepatan agar prediksi tetap realistis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi risiko ekstrapolasi berlebih pada ALT: memastikan pembaca mampu membatasi faktor percepatan agar prediksi tetap realistis.</li><li>Fokus prosedur (3 langkah): Jaga sedikitnya satu tingkat stres cukup dekat dengan kondisi operasi.</li><li>Batasan pembahasan: Tidak mencakup desain eksperimen ALT multi-faktor penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semakin tinggi faktor percepatan $AF$ (mis. $> 50$–$100\times$), semakin besar potensi penyimpangan model dan perubahan mekanisme fisik yang tak terlihat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi mode gagal fisik tiap sampel ALT dengan pembongkaran; 2. Jaga sedikitnya satu tingkat stres cukup dekat dengan kondisi operasi; 3. Laporkan asumsi model secara transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji memberi $AF = 200\times$ hanya dalam $20\text{ jam}$. Mengapa hasilnya sangat berisiko? <em>Kunci singkat:</em> Karena ekstrapolasi terlalu jauh rentan menyembunyikan degradasi lambat seperti korosi atau rayapan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup desain eksperimen ALT multi-faktor penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung umur $B_{10}$ lapangan dari uji percepatan</em>, subbab ini menjadi fondasi langsung untuk <em>Mendeteksi dan menguji outlier secara teknis dan statistik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ekstrapolasi faktor percepatan di atas 100 kali tetap aman tanpa memeriksa mekanisme kegagalan fisik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Audit kualitas dan pembersihan data Weibull</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Audit kualitas dan pembersihan data Weibull melalui rangkaian materi: Mendeteksi dan menguji outlier secara teknis dan statistik, Mengatasi data waktu gagal nol ($t = 0$) atau negatif, Menangani data duplikat dan kesalahan entri tanggal, Perbedaan kegagalan teramati vs penggantian preventif, Menyusun log audit kebersihan data untuk ulasan sejawat.</p>

  <details>
  <summary><h3>A. Mendeteksi dan menguji outlier secara teknis dan statistik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memutuskan apakah titik gagal ekstrem harus disimpan atau dipisahkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan apakah titik gagal ekstrem harus disimpan atau dipisahkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mendeteksi dan menguji outlier secara teknis dan statistik: memastikan pembaca mampu memutuskan apakah titik gagal ekstrem harus disimpan atau dipisahkan.</li><li>Fokus prosedur (3 langkah): Periksa riwayat fisik dan laporan bengkel unit tersebut.</li><li>Batasan pembahasan: Tidak membahas uji Grubb atau Dixon.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Outlier statistik belum tentu salah catat; ia bisa menjadi petunjuk berharga mengenai cacat material tersembunyi atau lonjakan beban langka di lapangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai titik yang menyimpang jauh dari garis lurus; 2. Periksa riwayat fisik dan laporan bengkel unit tersebut; 3. Pisahkan hanya bila terbukti akibat kesalahan pencatatan atau kecelakaan eksternal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $25$ data gagal, $1$ unit tercatat rusak akibat tersambar petir. Apakah boleh dikecualikan dari analisis keausan mekanik? <em>Kunci singkat:</em> Ya, tandai sebagai tersensor/eksternal dan catat alasannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji Grubb atau Dixon.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Evaluasi risiko ekstrapolasi berlebih pada ALT</em>, subbab ini menjadi fondasi langsung untuk <em>Mengatasi data waktu gagal nol ($t = 0$) atau negatif</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik terendah hanya karena merusak nilai $R^2$ tanpa bukti investigasi fisik.</p>

  </details>

  <details>
  <summary><h3>B. Mengatasi data waktu gagal nol ($t = 0$) atau negatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan cacat dead-on-arrival (DOA) dari distribusi umur operasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan cacat dead-on-arrival (DOA) dari distribusi umur operasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengatasi data waktu gagal nol ($t = 0$) atau negatif: memastikan pembaca mampu memisahkan cacat dead-on-arrival (DOA) dari distribusi umur operasi.</li><li>Fokus prosedur (3 langkah): Catat jumlah gagal DOA sebagai persentase yield awal.</li><li>Batasan pembahasan: Tidak membahas model Weibull campuran dengan point mass di nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi Weibull 2P hanya terdefinisi untuk $t > 0$ karena $\ln(0)$ tak terdefinisi; unit gagal saat penyalaan pertama adalah cacat kualitas awal (DOA) yang dihitung sebagai fraksi terpisah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Saring seluruh baris dengan nilai $t \le 0$; 2. Catat jumlah gagal DOA sebagai persentase yield awal; 3. Jalankan fitting Weibull khusus pada unit yang berhasil menyala ($t > 0$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $500$ unit dikirim, $5$ mati saat pertama kali dinyalakan ($t=0$). Berapa fraksi DOA? <em>Kunci singkat:</em> $(5 / 500)\times 100\% = 1{,}0\%$ cacat kualitas awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Weibull campuran dengan point mass di nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mendeteksi dan menguji outlier secara teknis dan statistik</em>, subbab ini menjadi fondasi langsung untuk <em>Menangani data duplikat dan kesalahan entri tanggal</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti nilai $t = 0$ secara asal menjadi $t = 1$ atau $t = 0{,}001$ yang langsung merusak kemiringan $\beta$.</p>

  </details>

  <details>
  <summary><h3>C. Menangani data duplikat dan kesalahan entri tanggal</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah penggandaan klaim palsu yang menekan estimasi umur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah penggandaan klaim palsu yang menekan estimasi umur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menangani data duplikat dan kesalahan entri tanggal: memastikan pembaca mampu mencegah penggandaan klaim palsu yang menekan estimasi umur.</li><li>Fokus prosedur (3 langkah): Cek logika tanggal: tanggal pasang $\le$ tanggal rusak $\le$ tanggal laporan.</li><li>Batasan pembahasan: Tidak mencakup pengembangan skrip ETL database.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu perbaikan yang dibuka dua tiket atau tanggal rusak lebih awal daripada tanggal beli akan merusak akurasi parameter Weibull bila tidak disaring di awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa duplikat berdasarkan nomor seri dan tanggal gagal berdekatan; 2. Cek logika tanggal: tanggal pasang $\le$ tanggal rusak $\le$ tanggal laporan; 3. Dokumentasikan setiap baris yang dibersihkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemeriksaan otomatis menemukan $6$ tiket ganda dari $150$ catatan klaim. Berapa persen inflasi klaim yang berhasil dicegah? <em>Kunci singkat:</em> $(6 / 144)\times 100\% \approx 4{,}2\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengembangan skrip ETL database.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengatasi data waktu gagal nol ($t = 0$) atau negatif</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan kegagalan teramati vs penggantian preventif</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memproses langsung file ekspor mentah CMMS tanpa pemeriksaan logika tanggal dan duplikat.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan kegagalan teramati vs penggantian preventif</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan komponen yang diganti sehat tidak dihitung sebagai rusak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan komponen yang diganti sehat tidak dihitung sebagai rusak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan kegagalan teramati vs penggantian preventif: memastikan pembaca mampu memastikan komponen yang diganti sehat tidak dihitung sebagai rusak.</li><li>Fokus prosedur (3 langkah): Tandai seluruh PM sehat sebagai sensor kanan.</li><li>Batasan pembahasan: Tidak membahas klasifikasi kode kerja ISO 14224 lengkap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika teknisi mengganti bantalan saat jadwal PM dalam kondisi masih bagus, unit tersebut berstatus tersensor kanan (S), bukan kegagalan (F).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan kode tiket PM (penggantian terencana) dari CM (kerusakan tak terencana); 2. Tandai seluruh PM sehat sebagai sensor kanan; 3. Hanya beri label F pada aset yang benar-benar gagal atau mencapai batas keausan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $40$ penggantian bantalan, $15$ karena bising rusak (F) dan $25$ karena jadwal PM rutin saat masih sehat (S). Berapa rasio F aktualnya? <em>Kunci singkat:</em> $(15 / 40)\times 100\% = 37{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi kode kerja ISO 14224 lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menangani data duplikat dan kesalahan entri tanggal</em>, subbab ini menjadi fondasi langsung untuk <em>Menyusun log audit kebersihan data untuk ulasan sejawat</em>. <em>Sumber:</em> ISO 14224 (<em>Petroleum, petrochemical and natural gas industries: Collection and exchange of reliability and maintenance data for equipment</em>).</p>

  <h4>Kesalahan umum</h4>
  <p>Menandai seluruh transaksi penggantian suku cadang gudang sebagai kegagalan mesin.</p>

  </details>

  <details>
  <summary><h3>E. Menyusun log audit kebersihan data untuk ulasan sejawat</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjamin transparansi dan keterlacakan penuh hasil analisis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjamin transparansi dan keterlacakan penuh hasil analisis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyusun log audit kebersihan data untuk ulasan sejawat: memastikan pembaca mampu menjamin transparansi dan keterlacakan penuh hasil analisis.</li><li>Fokus prosedur (3 langkah): Simpan berkas data mentah tanpa diubah.</li><li>Batasan pembahasan: Tidak membahas aturan retensi arsip korporat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap laporan Weibull profesional mencantumkan jumlah baris awal, jumlah baris dibuang/diubah beserta alasannya, serta perbandingan singkat hasil sebelum vs sesudah pembersihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel ringkas rekonsiliasi jumlah unit (awal vs bersih); 2. Simpan berkas data mentah tanpa diubah; 3. Catat dampak pembersihan terhadap nilai $\beta$ dan $\eta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset awal berisi $1000$ unit; $10$ DOA dipisah, $5$ duplikat dihapus, sisanya $985$ unit ($65$ F, $920$ S). Cek jumlah rekonsiliasi. <em>Kunci singkat:</em> $10 + 5 + 65 + 920 = 1000$ unit (seimbang).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan retensi arsip korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan kegagalan teramati vs penggantian preventif</em>, subbab ini menjadi fondasi langsung untuk <em>Kasus pompa air otomotif: infant mortality vs wear-out</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim hasil grafik Weibull tanpa menyertakan berapa banyak data yang dihapus selama persiapan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus garansi otomotif dan komponen putar</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi kasus garansi otomotif dan komponen putar melalui rangkaian materi: Kasus pompa air otomotif: infant mortality vs wear-out, Kasus bantalan motor listrik: memilih interval PM dari $B_{10}$, Kasus selang karet hidrolik: umur kalender vs jam operasi, Kasus perbandingan dua pemasok katup solenoid, Kasus armada truk: merencanakan stok suku cadang musiman.</p>

  <details>
  <summary><h3>A. Kasus pompa air otomotif: infant mortality vs wear-out</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memisahkan gagal bocor segel awal dari keausan bantalan akhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan gagal bocor segel awal dari keausan bantalan akhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kasus pompa air otomotif: infant mortality vs wear-out: memastikan pembaca mampu memisahkan gagal bocor segel awal dari keausan bantalan akhir.</li><li>Fokus prosedur (3 langkah): Pisahkan data berdasarkan kode gagal segel vs bantalan.</li><li>Batasan pembahasan: Tidak membahas desain hidrolik impeler pompa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis Nevada Chart pompa air memperlihatkan garis patah dogleg; investigasi fisik membuktikan gagal dini dipicu kontaminasi pabrik sedangkan gagal akhir dipicu kelelahan bantalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot keseluruhan klaim dan identifikasi titik patah; 2. Pisahkan data berdasarkan kode gagal segel vs bantalan; 3. Hitung proyeksi garansi terpisah untuk tiap mode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Segel menyumbang $18$ klaim di bawah $10.000\text{ km}$ dan bantalan $42$ klaim di atas $50.000\text{ km}$. Mana yang butuh audit perakitan pabrik? <em>Kunci singkat:</em> Segel karena gagal terjadi sangat dini (infant mortality).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain hidrolik impeler pompa.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyusun log audit kebersihan data untuk ulasan sejawat</em>, subbab ini menjadi fondasi langsung untuk <em>Kasus bantalan motor listrik: memilih interval PM dari $B_{10}$</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan mutu baja bantalan atas tingginya klaim kebocoran segel di bawah $10.000\text{ km}$.</p>

  </details>

  <details>
  <summary><h3>B. Kasus bantalan motor listrik: memilih interval PM dari $B_{10}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan batas bawah $B_{10,L}$ untuk menjadwalkan penggantian aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas bawah $B_{10,L}$ untuk menjadwalkan penggantian aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kasus bantalan motor listrik: memilih interval PM dari $B_{10}$: memastikan pembaca mampu menggunakan batas bawah $B_{10,L}$ untuk menjadwalkan penggantian aman.</li><li>Fokus prosedur (3 langkah): Hitung $B_{10}$ beserta batas bawah kepercayaan $90\%$.</li><li>Batasan pembahasan: Tidak mencakup pemantauan spektrum getaran bantalan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada motor industri kritis dengan biaya downtime mahal, interval penggantian bantalan ditentukan dari umur $B_5$ atau $B_{10}$ batas bawah agar risiko gagal mendadak tetap sangat kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Estimasi $\beta$ dan $\eta$ dari data kegagalan bantalan historis; 2. Hitung $B_{10}$ beserta batas bawah kepercayaan $90\%$; 3. Tetapkan jadwal PM selaras shutdown tahunan terdekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\eta=40.000\text{ jam}$ dan $\beta=2{,}5$, berapa umur $B_5$ ($p=0{,}05$)? <em>Kunci singkat:</em> $[-\ln(0{,}95)]^{0{,}4} \times 40.000 \approx 0{,}305 \times 40.000 \approx 12.200\text{ jam}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemantauan spektrum getaran bantalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kasus pompa air otomotif: infant mortality vs wear-out</em>, subbab ini menjadi fondasi langsung untuk <em>Kasus selang karet hidrolik: umur kalender vs jam operasi</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu hingga mencapai umur rata-rata MTTF sehingga separuh motor pabrik sudah mogok di tengah jalan.</p>

  </details>

  <details>
  <summary><h3>C. Kasus selang karet hidrolik: umur kalender vs jam operasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengevaluasi degradasi penuaan termal dan ozon pada elastomer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi degradasi penuaan termal dan ozon pada elastomer.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kasus selang karet hidrolik: umur kalender vs jam operasi: memastikan pembaca mampu mengevaluasi degradasi penuaan termal dan ozon pada elastomer.</li><li>Fokus prosedur (3 langkah): Bandingkan kecocokan $R^2$ dan nilai $\beta$.</li><li>Batasan pembahasan: Tidak membahas kimia karet sintetis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selang karet dapat mengeras dan retak akibat panas serta ozon meski mesin jarang dioperasikan; membandingkan plot Weibull kalender vs jam jalan mengungkap pemicu dominannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat dua plot Weibull: satu berbasis bulan kalender dan satu berbasis jam operasi; 2. Bandingkan kecocokan $R^2$ dan nilai $\beta$; 3. Tetapkan batas ganti sesuai sumbu paling dominan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Plot kalender menghasilkan $R^2 = 0{,}98$ sedangkan plot jam jalan $R^2 = 0{,}74$. Sumbu mana yang mengatur penuaan selang? <em>Kunci singkat:</em> Umur kalender (penuaan kimia/ozon mendominasi).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kimia karet sintetis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kasus bantalan motor listrik: memilih interval PM dari $B_{10}$</em>, subbab ini menjadi fondasi langsung untuk <em>Kasus perbandingan dua pemasok katup solenoid</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan selang hidrolik berusia 10 tahun tetap terpasang hanya karena jam jalan mesin masih sedikit.</p>

  </details>

  <details>
  <summary><h3>D. Kasus perbandingan dua pemasok katup solenoid</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan kontur Weibull untuk mengambil keputusan pengadaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan kontur Weibull untuk mengambil keputusan pengadaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kasus perbandingan dua pemasok katup solenoid: memastikan pembaca mampu menggunakan kontur Weibull untuk mengambil keputusan pengadaan.</li><li>Fokus prosedur (3 langkah): Evaluasi perbandingan $B_{10}$ dan kontur kepercayaan.</li><li>Batasan pembahasan: Tidak membahas klausul penalti kontrak pemasok.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemasok murah sering memiliki $\eta$ lebih rendah atau $\beta$ lebih landai (variasi mutu lebar); menghitung total biaya kepemilikan mengungkap pemasok mana yang benar-benar hemat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot data uji kedua pemasok pada satu grafik Weibull; 2. Evaluasi perbandingan $B_{10}$ dan kontur kepercayaan; 3. Hitung biaya total (harga beli + ekspektasi klaim gagal).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemasok A: harga USD 80, gagal garansi $5\%$ (biaya klaim USD 300). Pemasok B: harga USD 90, gagal $1\%$. Mana lebih hemat? <em>Kunci singkat:</em> A: $80+15=$ USD $95$; B: $90+3=$ USD $93$ (B lebih hemat USD 2/unit).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausul penalti kontrak pemasok.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kasus selang karet hidrolik: umur kalender vs jam operasi</em>, subbab ini menjadi fondasi langsung untuk <em>Kasus armada truk: merencanakan stok suku cadang musiman</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memilih penawaran harga satuan terendah tanpa memperhitungkan tingkat klaim garansi.</p>

  </details>

  <details>
  <summary><h3>E. Kasus armada truk: merencanakan stok suku cadang musiman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan proyeksi sisa umur dengan waktu tunggu impor komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan proyeksi sisa umur dengan waktu tunggu impor komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kasus armada truk: merencanakan stok suku cadang musiman: memastikan pembaca mampu menggabungkan proyeksi sisa umur dengan waktu tunggu impor komponen.</li><li>Fokus prosedur (3 langkah): Tambahkan margin waktu tunggu pengiriman pemasok.</li><li>Batasan pembahasan: Tidak mencakup logistik armada multi-pulau.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat truk beroperasi lebih padat pada musim panen atau puncak distribusi, laju akumulasi kilometer melonjak sehingga kebutuhan suku cadang bergeser maju.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi proyeksi kilometer puncak bulanan ke peluang gagal bersyarat; 2. Tambahkan margin waktu tunggu pengiriman pemasok; 3. Lakukan pemesanan sebelum puncak beban tiba.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selama puncak musim, jarak tempuh armada naik $50\%$ dari rata-rata. Jika ekspektasi gagal normal $4$ unit/bulan, berapa target stok minimumnya? <em>Kunci singkat:</em> Minimal $\approx 6$ unit/bulan ditambah stok pengaman Poisson.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup logistik armada multi-pulau.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kasus perbandingan dua pemasok katup solenoid</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan harga jual opsi perpanjangan garansi (extended warranty)</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai data pemakaian musim sepi untuk menganggarkan suku cadang musim puncak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Weibull dalam alokasi garansi dan manajemen risiko biaya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Weibull dalam alokasi garansi dan manajemen risiko biaya melalui rangkaian materi: Menentukan harga jual opsi perpanjangan garansi (extended warranty), Mengukur penghematan biaya garansi dari investasi perbaikan mutu, Menilai dampak perubahan pola pakai pelanggan, Peran audit klaim berkala untuk memvalidasi cadangan akuntansi, Menyampaikan ketidakpastian garansi secara jernih ke direksi.</p>

  <details>
  <summary><h3>A. Menentukan harga jual opsi perpanjangan garansi (extended warranty)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghitung biaya risiko murni dari selisih $F(t)$ periode garansi tambahan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya risiko murni dari selisih $F(t)$ periode garansi tambahan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan harga jual opsi perpanjangan garansi (extended warranty): memastikan pembaca mampu menghitung biaya risiko murni dari selisih $F(t)$ periode garansi tambahan.</li><li>Fokus prosedur (3 langkah): Kalikan dengan biaya perbaikan rata-rata.</li><li>Batasan pembahasan: Tidak membahas regulasi asuransi konsumen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Biaya risiko dasar opsi perpanjangan garansi dari $T_1$ ke $T_2$ ditentukan oleh peluang gagal bersyarat di jendela tersebut dikali biaya rata-rata perbaikan plus margin administrasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung peluang gagal pada interval $[T_1, T_2]$ memakai model Weibull; 2. Kalikan dengan biaya perbaikan rata-rata; 3. Tambahkan margin operasional dan cadangan risiko batas atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peluang gagal tahun ke-2 hingga ke-3 adalah $8\%$ dengan biaya perbaikan USD 250, berapa biaya risiko murni perpanjangan garansi? <em>Kunci singkat:</em> $0{,}08 \times 250 =$ USD $20$/unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi asuransi konsumen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kasus armada truk: merencanakan stok suku cadang musiman</em>, subbab ini menjadi fondasi langsung untuk <em>Mengukur penghematan biaya garansi dari investasi perbaikan mutu</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan harga perpanjangan garansi berdasarkan tebakan kompetitor tanpa menghitung kurva Weibull.</p>

  </details>

  <details>
  <summary><h3>B. Mengukur penghematan biaya garansi dari investasi perbaikan mutu</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan kenaikan $\eta$ atau penurunan cacat awal dengan kas bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kenaikan $\eta$ atau penurunan cacat awal dengan kas bersih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengukur penghematan biaya garansi dari investasi perbaikan mutu: memastikan pembaca mampu menghubungkan kenaikan $\eta$ atau penurunan cacat awal dengan kas bersih.</li><li>Fokus prosedur (3 langkah): Hitung ulang total klaim pada kurva baru.</li><li>Batasan pembahasan: Tidak mencakup analisis arus kas diskon multi-tahun.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika perbaikan desain menaikkan $\eta$ dari $5000$ ke $8000\text{ jam}$, penghematan klaim garansi pada ribuan unit terjual sering kali menutup biaya proyek dalam beberapa bulan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total klaim pada kurva Weibull lama; 2. Hitung ulang total klaim pada kurva baru; 3. Bandingkan penghematan kumulatif terhadap biaya investasi desain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbaikan menurunkan gagal tahun pertama dari $4\%$ ke $1\%$ pada $10.000$ unit (biaya USD 100/klaim). Berapa penghematannya? <em>Kunci singkat:</em> $0{,}03 \times 10.000 \times 100 =$ USD $30.000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis arus kas diskon multi-tahun.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan harga jual opsi perpanjangan garansi (extended warranty)</em>, subbab ini menjadi fondasi langsung untuk <em>Menilai dampak perubahan pola pakai pelanggan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menolak perbaikan mutu kecil yang bernilai tambah besar hanya karena melihat biaya alat cetak awal.</p>

  </details>

  <details>
  <summary><h3>C. Menilai dampak perubahan pola pakai pelanggan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengantisipasi lonjakan klaim saat produk dipakai di luar profil desain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengantisipasi lonjakan klaim saat produk dipakai di luar profil desain.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menilai dampak perubahan pola pakai pelanggan: memastikan pembaca mampu mengantisipasi lonjakan klaim saat produk dipakai di luar profil desain.</li><li>Fokus prosedur (3 langkah): Bandingkan laju pemakaian keduanya.</li><li>Batasan pembahasan: Tidak membahas perancangan klausul hukum garansi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Produk rumah tangga yang dipakai untuk keperluan komersial berat mengakumulasi jam operasi jauh lebih cepat sehingga melewati umur $B_{10}$ sebelum masa garansi kalender berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan klaim pelanggan komersial vs rumahan; 2. Bandingkan laju pemakaian keduanya; 3. Pertimbangkan syarat batas jam operasi dalam dokumen garansi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pelanggan komersial memakai mesin $8\text{ jam/hari}$ dibanding rumahan $1\text{ jam/hari}$. Berapa kali lebih cepat mereka melewati batas umur? <em>Kunci singkat:</em> $8$ kali lebih cepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perancangan klausul hukum garansi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengukur penghematan biaya garansi dari investasi perbaikan mutu</em>, subbab ini menjadi fondasi langsung untuk <em>Peran audit klaim berkala untuk memvalidasi cadangan akuntansi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lonjakan klaim berasal dari cacat pabrik padahal dipicu lonjakan penggunaan komersial.</p>

  </details>

  <details>
  <summary><h3>D. Peran audit klaim berkala untuk memvalidasi cadangan akuntansi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membandingkan proyeksi tahun lalu dengan klaim aktual yang masuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan proyeksi tahun lalu dengan klaim aktual yang masuk.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Peran audit klaim berkala untuk memvalidasi cadangan akuntansi: memastikan pembaca mampu membandingkan proyeksi tahun lalu dengan klaim aktual yang masuk.</li><li>Fokus prosedur (3 langkah): Selidiki segera bila aktual keluar di atas pita $90\%$.</li><li>Batasan pembahasan: Tidak membahas standar pelaporan keuangan IFRS.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membandingkan angka ramalan vs aktual (forecast vs actual) setiap kuartal menjaga model Weibull tetap tajam dan mencegah kejutan kerugian finansial akhir tahun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot garis klaim aktual bulanan tepat di atas pita proyeksi Weibull; 2. Selidiki segera bila aktual keluar di atas pita $90\%$; 3. Kalibrasi ulang parameter jika tren berubah permanen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyeksi kuartal ini adalah $100$ klaim (batas atas $120$), namun klaim aktual mencapai $135$. Apa artinya? <em>Kunci singkat:</em> Terjadi deviasi signifikan di atas batas atas sehingga wajib dilakukan investigasi dan kalibrasi ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pelaporan keuangan IFRS.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menilai dampak perubahan pola pakai pelanggan</em>, subbab ini menjadi fondasi langsung untuk <em>Menyampaikan ketidakpastian garansi secara jernih ke direksi</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat model proyeksi sekali saat peluncuran produk lalu tak pernah memverifikasinya kembali.</p>

  </details>

  <details>
  <summary><h3>E. Menyampaikan ketidakpastian garansi secara jernih ke direksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menerjemahkan bahasa $\beta$, $\eta$, dan batas bawah menjadi opsi keputusan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan bahasa $\beta$, $\eta$, dan batas bawah menjadi opsi keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyampaikan ketidakpastian garansi secara jernih ke direksi: memastikan pembaca mampu menerjemahkan bahasa $\beta$, $\eta$, dan batas bawah menjadi opsi keputusan.</li><li>Fokus prosedur (3 langkah): Hindari jargon statistik tanpa penjelasan bisnis.</li><li>Batasan pembahasan: Tidak membahas tata letak presentasi korporat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Direksi membutuhkan tiga angka kunci: skenario dasar (estimasi titik), skenario terburuk (batas atas $90\%$), serta biaya dan dampak satu tindakan perbaikan prioritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ringkas hasil analisis dalam satu tabel eksekutif; 2. Hindari jargon statistik tanpa penjelasan bisnis; 3. Sertakan rekomendasi anggaran yang jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari skenario dasar USD 200k dan terburuk USD 280k, mana yang sebaiknya dijadikan batas peringatan kas? <em>Kunci singkat:</em> USD 280k (cadangan risiko) sementara USD 200k menjadi target anggaran operasional.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tata letak presentasi korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Peran audit klaim berkala untuk memvalidasi cadangan akuntansi</em>, subbab ini menjadi fondasi langsung untuk <em>Menyamakan nilai $R^2$ tinggi dengan akurasi prediksi masa depan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan 15 slide persamaan integral Weibull dalam rapat keputusan anggaran direksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Kesalahan interpretasi umum dalam analisis Weibull terapan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kesalahan interpretasi umum dalam analisis Weibull terapan melalui rangkaian materi: Menyamakan nilai $R^2$ tinggi dengan akurasi prediksi masa depan, Mengira $\beta < 1$ selalu berarti kualitas pabrik buruk, Menggunakan satu parameter $\beta$ lintas produk berbeda, Mengabaikan efek kegagalan yang belum dilaporkan pelanggan, Menyimpulkan keberhasilan perbaikan sebelum data cukup matang.</p>

  <details>
  <summary><h3>A. Menyamakan nilai $R^2$ tinggi dengan akurasi prediksi masa depan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengingat bahwa ekstrapolasi jauh selalu membawa risiko model salah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengingat bahwa ekstrapolasi jauh selalu membawa risiko model salah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyamakan nilai $R^2$ tinggi dengan akurasi prediksi masa depan: memastikan pembaca mampu mengingat bahwa ekstrapolasi jauh selalu membawa risiko model salah.</li><li>Fokus prosedur (3 langkah): Waspadai prediksi di atas $2$–$3\times$ rentang data aktual.</li><li>Batasan pembahasan: Tidak mencakup pengujian kurva residu statistik lanjut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun data antara $100$ dan $1000\text{ jam}$ sangat lurus ($R^2=0{,}99$), mekanisme gagal baru bisa muncul pada $3000\text{ jam}$ dan membuat prediksi jangka panjang meleset jauh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa rasio antara waktu prediksi dan waktu pengamatan terpanjang; 2. Waspadai prediksi di atas $2$–$3\times$ rentang data aktual; 3. Sertakan batas kepercayaan yang melebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data gagal berhenti di $1000\text{ jam}$. Mengapa memprediksi $R(10.000)$ berisiko tinggi? <em>Kunci singkat:</em> Rasio ekstrapolasi $10\times$ sangat rentan terhadap munculnya mekanisme wear-out baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengujian kurva residu statistik lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyampaikan ketidakpastian garansi secara jernih ke direksi</em>, subbab ini menjadi fondasi langsung untuk <em>Mengira $\beta < 1$ selalu berarti kualitas pabrik buruk</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Meyakini $R^2 = 0{,}99$ menjamin garansi 10 tahun bebas kejutan gagal.</p>

  </details>

  <details>
  <summary><h3>B. Mengira $\beta < 1$ selalu berarti kualitas pabrik buruk</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu membedakan cacat perakitan dari proses seleksi alami komponen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan cacat perakitan dari proses seleksi alami komponen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengira $\beta < 1$ selalu berarti kualitas pabrik buruk: memastikan pembaca mampu membedakan cacat perakitan dari proses seleksi alami komponen.</li><li>Fokus prosedur (3 langkah): Pastikan bukan akibat kesalahan pemakaian atau prosedur start-up.</li><li>Batasan pembahasan: Tidak membahas program pelatihan operator.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa sistem perangkat lunak, segel yang sedang menyesuaikan posisi (bedding-in), atau proses perbaikan awal secara alami dapat memperlihatkan laju gagal menurun ($\beta < 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Telusuri akar fisik tiap gagal awal; 2. Pastikan bukan akibat kesalahan pemakaian atau prosedur start-up; 3. Terapkan run-in hanya bila ekonomis dan efektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laju gagal awal turun drastis dari $5\%$ bulan 1 menjadi $0{,}2\%$ bulan 3. Apa fokus perbaikan utama? <em>Kunci singkat:</em> Kendali perakitan dan commissioning awal untuk memotong ekor bulan pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas program pelatihan operator.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyamakan nilai $R^2$ tinggi dengan akurasi prediksi masa depan</em>, subbab ini menjadi fondasi langsung untuk <em>Menggunakan satu parameter $\beta$ lintas produk berbeda</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti pemasok material padahal $\beta < 1$ berasal dari kesalahan pemasangan internal.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan satu parameter $\beta$ lintas produk berbeda</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghindari asumsi keliru bahwa seluruh pompa atau motor punya $\beta$ sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari asumsi keliru bahwa seluruh pompa atau motor punya $\beta$ sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menggunakan satu parameter $\beta$ lintas produk berbeda: memastikan pembaca mampu menghindari asumsi keliru bahwa seluruh pompa atau motor punya $\beta$ sama.</li><li>Fokus prosedur (3 langkah): Perbarui nilai $\beta$ begitu data gagal aktual mulai cukup ($r \ge 10$–$15$).</li><li>Batasan pembahasan: Tidak membahas meta-analisis literatur keandalan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\beta$ bergantung pada mekanisme fisik dominan; satu tipe pompa yang gagal karena kavitasi punya $\beta$ berbeda jauh dengan pompa serupa yang gagal karena aus segel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kembali kesamaan mode gagal fisik sebelum meminjam $\beta$; 2. Perbarui nilai $\beta$ begitu data gagal aktual mulai cukup ($r \ge 10$–$15$); 3. Jangan meminjam $\beta$ secara membabi buta.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pompa A aus segel ($\beta=2{,}8$) sedangkan Pompa B gagal acak lonjakan listrik ($\beta=1{,}0$). Bolehkah memakai $\beta=2{,}8$ untuk Pompa B? <em>Kunci singkat:</em> Tidak, karena mekanisme kegagalannya berbeda sama sekali.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas meta-analisis literatur keandalan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengira $\beta < 1$ selalu berarti kualitas pabrik buruk</em>, subbab ini menjadi fondasi langsung untuk <em>Mengabaikan efek kegagalan yang belum dilaporkan pelanggan</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat daftar tabel $\beta$ tetap per jenis mesin tanpa membedakan mode gagalnya.</p>

  </details>

  <details>
  <summary><h3>D. Mengabaikan efek kegagalan yang belum dilaporkan pelanggan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bahwa data garansi sering meremehkan tingkat gagal sebenarnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahwa data garansi sering meremehkan tingkat gagal sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengabaikan efek kegagalan yang belum dilaporkan pelanggan: memastikan pembaca mampu memahami bahwa data garansi sering meremehkan tingkat gagal sebenarnya.</li><li>Fokus prosedur (3 langkah): Gunakan faktor koreksi bila nilainya signifikan.</li><li>Batasan pembahasan: Tidak membahas survei riset pasar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggan tidak selalu mengklaim barang murah yang rusak (unreported failures), atau mengganti komponen sendiri di bengkel luar sehingga kurva garansi tampak sedikit lebih optimistis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan survei lapangan berkala untuk mengukur rasio klaim tidak dilaporkan; 2. Gunakan faktor koreksi bila nilainya signifikan; 3. Sadari perbedaan antara tingkat klaim vs tingkat gagal fisik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila diperkirakan $20\%$ gagal tak diklaim dan tercatat $80$ klaim, berapa perkiraan gagal fisik sebenarnya? <em>Kunci singkat:</em> $80 / (1 - 0{,}20) = 100$ unit gagal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas survei riset pasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menggunakan satu parameter $\beta$ lintas produk berbeda</em>, subbab ini menjadi fondasi langsung untuk <em>Menyimpulkan keberhasilan perbaikan sebelum data cukup matang</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan angka klaim garansi administrasi $100\%$ dengan angka kegagalan fisik aktual.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan keberhasilan perbaikan sebelum data cukup matang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah perayaan dini akibat jeda waktu kemunculan wear-out.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah perayaan dini akibat jeda waktu kemunculan wear-out.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyimpulkan keberhasilan perbaikan sebelum data cukup matang: memastikan pembaca mampu mencegah perayaan dini akibat jeda waktu kemunculan wear-out.</li><li>Fokus prosedur (3 langkah): Gunakan ALT atau Weibayes bila perlu bukti cepat.</li><li>Batasan pembahasan: Tidak mencakup pelaporan komunikasi krisis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika produk baru dimodifikasi untuk mencegah aus pada tahun ke-2, nihilnya klaim pada 3 bulan pertama belum membuktikan keberhasilan perbaikan tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan umur uji minimum yang sepadan dengan mode gagal yang diperbaiki; 2. Gunakan ALT atau Weibayes bila perlu bukti cepat; 3. Tunggu hingga kohort baru melampaui umur kritisnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Masalah lama muncul di $2000\text{ jam}$, sementara kohort baru rata-rata baru jalan $400\text{ jam}$. Sudah cukupkah untuk klaim tuntas? <em>Kunci singkat:</em> Belum, karena eksposurnya baru $20\%$ dari umur munculnya masalah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pelaporan komunikasi krisis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengabaikan efek kegagalan yang belum dilaporkan pelanggan</em>, subbab ini menjadi fondasi langsung untuk <em>Menggunakan nilai $\beta$ untuk menentukan strategi perawatan RCM</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menutup proyek perbaikan permanen hanya berdasarkan nihil klaim selama beberapa minggu pertama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Integrasi Weibull dengan RCM dan FMEA</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Integrasi Weibull dengan RCM dan FMEA melalui rangkaian materi: Menggunakan nilai $\beta$ untuk menentukan strategi perawatan RCM, Memperbarui skor Occurrence (O) pada FMEA dari kurva Weibull, Menentukan interval inspeksi CBM berbasis umur $B_1$–$B_{10}$, Menghitung dampak perubahan desain pada keandalan sistem (RBD), Membangun siklus perbaikan berkelanjutan berbasis data.</p>

  <details>
  <summary><h3>A. Menggunakan nilai $\beta$ untuk menentukan strategi perawatan RCM</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghubungkan langsung analisis statistik ke keputusan perawatan pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan langsung analisis statistik ke keputusan perawatan pabrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menggunakan nilai $\beta$ untuk menentukan strategi perawatan RCM: memastikan pembaca mampu menghubungkan langsung analisis statistik ke keputusan perawatan pabrik.</li><li>Fokus prosedur (3 langkah): Cocokkan dengan pohon keputusan RCM.</li><li>Batasan pembahasan: Tidak mengulas standar SAE JA1011 RCM secara penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kerangka RCM: jika $\beta < 1$, hindari overhaul terjadwal dan perbaiki mutu awal; jika $\beta \approx 1$, pakai CBM atau redundansi; jika $\beta > 1$ dan gagal mahal, terapkan penggantian preventif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\beta$ dan selang kepercayaannya untuk mode gagal kritis; 2. Cocokkan dengan pohon keputusan RCM; 3. Pastikan biaya PM lebih rendah dari biaya gagal mendadak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah mode gagal punya $\beta = 3{,}2$ dengan $C_f = 8 C_p$ tanpa peringatan dini. Strategi RCM mana yang paling cocok? <em>Kunci singkat:</em> Penggantian preventif berbasis umur (time-based PM).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas standar SAE JA1011 RCM secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyimpulkan keberhasilan perbaikan sebelum data cukup matang</em>, subbab ini menjadi fondasi langsung untuk <em>Memperbarui skor Occurrence (O) pada FMEA dari kurva Weibull</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan jadwal overhaul tetap pada semua mode gagal tanpa mengecek nilai $\beta$ terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Memperbarui skor Occurrence (O) pada FMEA dari kurva Weibull</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengganti tebakan subjektif FMEA dengan data peluang gagal aktual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti tebakan subjektif FMEA dengan data peluang gagal aktual.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Memperbarui skor Occurrence (O) pada FMEA dari kurva Weibull: memastikan pembaca mampu mengganti tebakan subjektif FMEA dengan data peluang gagal aktual.</li><li>Fokus prosedur (3 langkah): Cocokkan ke tabel skala Occurrence (1–10) FMEA.</li><li>Batasan pembahasan: Tidak membahas skala Severity/Detection FMEA.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada FMEA desain baru, skor O sering ditebak; begitu data Weibull lapangan tersedia, nilai $F(t_{\text{misi}})$ langsung memetakan skor O secara objektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung peluang gagal kumulatif $F(t)$ selama masa pakai target dari Weibull; 2. Cocokkan ke tabel skala Occurrence (1–10) FMEA; 3. Perbarui prioritas tindakan mitigasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika nilai $F(t_{\text{misi}}) = 0{,}01$ ($10.000\text{ ppm}$), apakah skor Occurrence rendah atau tinggi? <em>Kunci singkat:</em> Tergolong tinggi pada skala FMEA standar sehingga butuh tindakan perbaikan desain.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skala Severity/Detection FMEA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menggunakan nilai $\beta$ untuk menentukan strategi perawatan RCM</em>, subbab ini menjadi fondasi langsung untuk <em>Menentukan interval inspeksi CBM berbasis umur $B_1$–$B_{10}$</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan skor O pada dokumen FMEA tetap rendah meski data klaim Weibull menunjukkan gagal $>1\%$.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan interval inspeksi CBM berbasis umur $B_1$–$B_{10}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menghemat biaya pemantauan dengan mulai inspeksi saat risiko mulai naik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghemat biaya pemantauan dengan mulai inspeksi saat risiko mulai naik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menentukan interval inspeksi CBM berbasis umur $B_1$–$B_{10}$: memastikan pembaca mampu menghemat biaya pemantauan dengan mulai inspeksi saat risiko mulai naik.</li><li>Fokus prosedur (3 langkah): Rancang jadwal inspeksi ringan di awal lalu perketat mendekati $B_5$.</li><li>Batasan pembahasan: Tidak mencakup optimasi inspeksi berbasis risiko API 581.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila komponen memiliki $\beta > 1$ tinggi dan jarang gagal di awal, inspeksi intensif dapat dimulai mendekati umur $B_1$–$B_5$ alih-alih sejak hari pertama operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung umur $B_1$ dan $B_5$ mode gagal dari Weibull; 2. Rancang jadwal inspeksi ringan di awal lalu perketat mendekati $B_5$; 3. Sesuaikan interval dengan panjang P-F.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Komponen memiliki $B_1 = 8000\text{ jam}$ dan $B_{10} = 15.000\text{ jam}$ ($\beta=3$). Kapan sebaiknya pemantauan ketat dimulai? <em>Kunci singkat:</em> Sekitar $8000\text{ jam}$ ($B_1$) agar tak membuang tenaga inspeksi di awal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi inspeksi berbasis risiko API 581.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Memperbarui skor Occurrence (O) pada FMEA dari kurva Weibull</em>, subbab ini menjadi fondasi langsung untuk <em>Menghitung dampak perubahan desain pada keandalan sistem (RBD)</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan inspeksi mahal tiap minggu sejak hari pertama pada aset wear-out berumur panjang.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung dampak perubahan desain pada keandalan sistem (RBD)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memasukkan kurva Weibull baru ke dalam blok diagram sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan kurva Weibull baru ke dalam blok diagram sistem.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menghitung dampak perubahan desain pada keandalan sistem (RBD): memastikan pembaca mampu memasukkan kurva Weibull baru ke dalam blok diagram sistem.</li><li>Fokus prosedur (3 langkah): Evaluasi ulang $R_s(t_{\text{misi}})$ keseluruhan.</li><li>Batasan pembahasan: Tidak membahas optimasi biaya sistem multi-tahap.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perbaikan komponen yang mengubah $(\beta, \eta)$ wajib diintegrasikan kembali ke diagram RBD sistem guna melihat kenaikan keandalan total produk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti parameter blok komponen yang diperbaiki pada RBD; 2. Evaluasi ulang $R_s(t_{\text{misi}})$ keseluruhan; 3. Periksa titik lemah baru yang bergeser ke komponen lain.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setelah $R_1$ naik dari $0{,}85$ ke $0{,}98$ sementara $R_2$ tetap $0{,}90$, komponen mana yang kini jadi penekan utama sistem seri? <em>Kunci singkat:</em> Komponen $2$ ($R_2 = 0{,}90$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi biaya sistem multi-tahap.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menentukan interval inspeksi CBM berbasis umur $B_1$–$B_{10}$</em>, subbab ini menjadi fondasi langsung untuk <em>Membangun siklus perbaikan berkelanjutan berbasis data</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau kenaikan umur satu komponen tanpa menghitung ulang keandalan sistem keseluruhan.</p>

  </details>

  <details>
  <summary><h3>E. Membangun siklus perbaikan berkelanjutan berbasis data</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjadikan Weibull sebagai kompas rutin tim rekayasa dan perawatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjadikan Weibull sebagai kompas rutin tim rekayasa dan perawatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Membangun siklus perbaikan berkelanjutan berbasis data: memastikan pembaca mampu menjadikan Weibull sebagai kompas rutin tim rekayasa dan perawatan.</li><li>Fokus prosedur (3 langkah): Tinjau perubahan $(\beta, \eta)$ bersama tim desain dan perawatan.</li><li>Batasan pembahasan: Tidak membahas struktur organisasi korporasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklus sehat berjalan terus: kumpulkan data gagal bersih, perbarui plot Weibull per triwulan, sesuaikan skor FMEA/RCM, jalankan aksi perbaikan, dan pantau penurunannya di Nevada Chart.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jadwal pembaruan data bulanan atau triwulanan; 2. Tinjau perubahan $(\beta, \eta)$ bersama tim desain dan perawatan; 3. Dokumentasikan pelajaran teknis bagi produk generasi berikut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika siklus review dilakukan 4 kali setahun dan tiap siklus memperbaiki 2 mode gagal teratas, berapa mode gagal yang tertangani dalam setahun? <em>Kunci singkat:</em> $8$ mode gagal teratas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur organisasi korporasi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menghitung dampak perubahan desain pada keandalan sistem (RBD)</em>, subbab ini menjadi fondasi langsung untuk <em>Merancang template alur kerja analisis Weibull yang dapat diulang</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan analisis Weibull hanya saat terjadi krisis klaim besar lalu melupakannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Automasi laporan Weibull dan pengendalian versi data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Automasi laporan Weibull dan pengendalian versi data melalui rangkaian materi: Merancang template alur kerja analisis Weibull yang dapat diulang, Memeriksa konsistensi hasil antar alat (Excel vs Python vs perangkat komersial), Menjaga keterlacakan versi data (data versioning), Menyajikan ringkasan eksekutif satu halaman, Menyimpan arsip pembelajaran untuk desain produk generasi baru.</p>

  <details>
  <summary><h3>A. Merancang template alur kerja analisis Weibull yang dapat diulang</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan hasil konsisten antar anggota tim keandalan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hasil konsisten antar anggota tim keandalan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Merancang template alur kerja analisis Weibull yang dapat diulang: memastikan pembaca mampu memastikan hasil konsisten antar anggota tim keandalan.</li><li>Fokus prosedur (3 langkah): Sertakan validasi otomatis untuk nilai $t \le 0$ dan duplikat.</li><li>Batasan pembahasan: Tidak membahas arsitektur database SQL korporat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Template baku memisahkan lembar input penjualan, lembar input klaim, lembar hasil pembersihan, lembar perhitungan parameter $(\beta, \eta)$, dan lembar grafik proyeksi garansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kunci struktur kolom wajib agar tidak berubah-ubah; 2. Sertakan validasi otomatis untuk nilai $t \le 0$ dan duplikat; 3. Simpan panduan singkat cara pemakaian template.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pembuatan laporan manual butuh $8\text{ jam}$ dan template otomatis memangkasnya ke $2\text{ jam}$, berapa persen penghematan waktu? <em>Kunci singkat:</em> $((8 - 2)/8)\times 100\% = 75\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas arsitektur database SQL korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Membangun siklus perbaikan berkelanjutan berbasis data</em>, subbab ini menjadi fondasi langsung untuk <em>Memeriksa konsistensi hasil antar alat (Excel vs Python vs perangkat komersial)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Setiap insinyur membuat spreadsheet sendiri dengan rumus berbeda sehingga hasil saling bertentangan.</p>

  </details>

  <details>
  <summary><h3>B. Memeriksa konsistensi hasil antar alat (Excel vs Python vs perangkat komersial)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mencegah salah konfigurasi metode estimasi (RRX vs MLE).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah salah konfigurasi metode estimasi (RRX vs MLE).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Memeriksa konsistensi hasil antar alat (Excel vs Python vs perangkat komersial): memastikan pembaca mampu mencegah salah konfigurasi metode estimasi (RRX vs MLE).</li><li>Fokus prosedur (3 langkah): Jalankan pada alat yang dipakai dan catat selisihnya.</li><li>Batasan pembahasan: Tidak membahas pengujian unit perangkat lunak statistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan kecil hasil antar perangkat lunak biasanya disebabkan perbedaan konvensi default (Benard vs exact rank, RRX vs MLE, FM vs LR bounds).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Siapkan satu dataset acuan baku (benchmark dataset); 2. Jalankan pada alat yang dipakai dan catat selisihnya; 3. Standarkan opsi metode (mis. MLE + LR) dalam SOP tim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu alat memberi $\beta=2{,}12$ (RRX) dan alat lain $\beta=2{,}35$ (MLE) pada $12$ gagal. Apa langkah terbaik? <em>Kunci singkat:</em> Catat metode yang dipakai secara eksplisit di laporan dan bandingkan selang kepercayaannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian unit perangkat lunak statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Merancang template alur kerja analisis Weibull yang dapat diulang</em>, subbab ini menjadi fondasi langsung untuk <em>Menjaga keterlacakan versi data (data versioning)</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua laporan berbeda metode tanpa menyebutkan apakah memakai RRX atau MLE.</p>

  </details>

  <details>
  <summary><h3>C. Menjaga keterlacakan versi data (data versioning)</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjelaskan mengapa angka proyeksi bulan ini berubah dari bulan lalu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa angka proyeksi bulan ini berubah dari bulan lalu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menjaga keterlacakan versi data (data versioning): memastikan pembaca mampu menjelaskan mengapa angka proyeksi bulan ini berubah dari bulan lalu.</li><li>Fokus prosedur (3 langkah): Simpan arsip dataset sebelumnya tanpa menimpanya.</li><li>Batasan pembahasan: Tidak mencakup konfigurasi Git LFS.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seiring masuknya klaim baru dan revisi koreksi data, penamaan berkas berurutan (tanggal tarik data) mencegah kebingungan saat rapat manajemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri stempel tanggal potong (cutoff date) pada tiap dataset; 2. Simpan arsip dataset sebelumnya tanpa menimpanya; 3. Catat selisih jumlah F dan S antar versi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bulan lalu $F=40$, bulan ini $F=45$ (tambah $5$ klaim baru). Berapa persen kenaikan data gagal? <em>Kunci singkat:</em> $(5 / 40)\times 100\% = 12{,}5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi Git LFS.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Memeriksa konsistensi hasil antar alat (Excel vs Python vs perangkat komersial)</em>, subbab ini menjadi fondasi langsung untuk <em>Menyajikan ringkasan eksekutif satu halaman</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menimpa satu file bernama data_final.xlsx berulang kali sehingga riwayat perubahan hilang.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan ringkasan eksekutif satu halaman</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menyampaikan temuan kunci Weibull agar cepat dipahami pimpinan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyampaikan temuan kunci Weibull agar cepat dipahami pimpinan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyajikan ringkasan eksekutif satu halaman: memastikan pembaca mampu menyampaikan temuan kunci Weibull agar cepat dipahami pimpinan.</li><li>Fokus prosedur (3 langkah): Gunakan warna konsisten untuk estimasi titik vs batas risiko.</li><li>Batasan pembahasan: Tidak membahas pelatihan komunikasi bisnis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan satu halaman memuat 4 elemen: grafik Weibull utama berbatas kepercayaan, tabel $B_1/B_{10}/B_{50}$, proyeksi klaim garansi 12 bulan, serta 2 rekomendasi aksi prioritas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tampilkan pesan utama di judul slide atau paragraf pembuka; 2. Gunakan warna konsisten untuk estimasi titik vs batas risiko; 3. Pindahkan lampiran data mentah ke halaman belakang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Manajemen memiliki waktu 5 menit meninjau laporan. Elemen apa yang paling penting ditonjolkan? <em>Kunci singkat:</em> Proyeksi risiko klaim garansi beserta rekomendasi aksi dan biayanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pelatihan komunikasi bisnis.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menjaga keterlacakan versi data (data versioning)</em>, subbab ini menjadi fondasi langsung untuk <em>Menyimpan arsip pembelajaran untuk desain produk generasi baru</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kesimpulan utama di halaman ke-25 setelah belasan tabel statistik mentah.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpan arsip pembelajaran untuk desain produk generasi baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan data $\beta$ dan $\eta$ nyata menjadi masukan berharga bagi R&D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan data $\beta$ dan $\eta$ nyata menjadi masukan berharga bagi R&D.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyimpan arsip pembelajaran untuk desain produk generasi baru: memastikan pembaca mampu memastikan data $\beta$ dan $\eta$ nyata menjadi masukan berharga bagi R&D.</li><li>Fokus prosedur (3 langkah): Kelompokkan berdasarkan keluarga komponen (pompa, segel, katup, PCB).</li><li>Batasan pembahasan: Tidak membahas sistem manajemen pengetahuan korporat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katalog internal parameter Weibull produk lama menjadi aset emas perusahaan karena memungkinkan analisis Weibayes akurat dan penetapan target keandalan realistis pada produk baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat nilai $(\beta, \eta)$ tervalidasi beserta kondisi operasi dan mode gagalnya; 2. Kelompokkan berdasarkan keluarga komponen (pompa, segel, katup, PCB); 3. Wajibkan tim R&D meninjaunya di awal proyek baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Katalog internal menyimpan $20$ kurva segel pompa tervalidasi. Manfaat terbesarnya saat merancang pompa baru adalah? <em>Kunci singkat:</em> Tersedianya nilai $\beta$ historis sah untuk Weibayes dan target uji validasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem manajemen pengetahuan korporat.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyajikan ringkasan eksekutif satu halaman</em>, subbab ini menjadi fondasi langsung untuk <em>Intuisi dasar pembaruan Bayesian dalam teknik keandalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan hasil analisis Weibull mengendap di folder laptop pribadi insinyur yang kemudian pindah kerja.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Strategi lanjutan: Bayesian Weibull dan pembaruan dinamis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Strategi lanjutan: Bayesian Weibull dan pembaruan dinamis melalui rangkaian materi: Intuisi dasar pembaruan Bayesian dalam teknik keandalan, Menggabungkan uji prototipe dan data klaim awal dengan cerdas, Menyesuaikan target garansi saat data posterior terkumpul, Perbedaan hasil Bayesian vs MLE klasik pada sampel besar, Transparansi pelaporan prior agar dapat diaudit.</p>

  <details>
  <summary><h3>A. Intuisi dasar pembaruan Bayesian dalam teknik keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggabungkan informasi desain awal dengan data lapangan baru secara bertahap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan informasi desain awal dengan data lapangan baru secara bertahap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Intuisi dasar pembaruan Bayesian dalam teknik keandalan: memastikan pembaca mampu menggabungkan informasi desain awal dengan data lapangan baru secara bertahap.</li><li>Fokus prosedur (3 langkah): Masukkan data gagal dan sensor terbaru.</li><li>Batasan pembahasan: Tidak membahas sampling rantai Markov MCMC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan Bayesian memulai dengan keyakinan awal (prior) dari pengujian prototipe atau katalog, lalu memperbaruinya memakai data lapangan nyata (likelihood) untuk menghasilkan estimasi akhir (posterior).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan distribusi prior realistis dari riwayat komponen serupa; 2. Masukkan data gagal dan sensor terbaru; 3. Perbarui estimasi keandalan seiring bertambahnya data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Prior memprediksi $R = 0{,}90$, namun uji lapangan $100$ unit mencatat $98$ lolos. Ke arah mana posterior bergeser? <em>Kunci singkat:</em> Bergeser naik mendekati $0{,}98$ seiring bobot bukti data baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sampling rantai Markov MCMC.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyimpan arsip pembelajaran untuk desain produk generasi baru</em>, subbab ini menjadi fondasi langsung untuk <em>Menggabungkan uji prototipe dan data klaim awal dengan cerdas</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan prior terlalu sempit (terlalu yakin) sehingga bukti kegagalan baru di lapangan diabaikan.</p>

  </details>

  <details>
  <summary><h3>B. Menggabungkan uji prototipe dan data klaim awal dengan cerdas</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengurangi lebar ketidakpastian saat produk baru mulai dipasarkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurangi lebar ketidakpastian saat produk baru mulai dipasarkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menggabungkan uji prototipe dan data klaim awal dengan cerdas: memastikan pembaca mampu mengurangi lebar ketidakpastian saat produk baru mulai dipasarkan.</li><li>Fokus prosedur (3 langkah): Beri bobot lebih besar pada data lapangan seiring bertambahnya jumlah gagal.</li><li>Batasan pembahasan: Tidak mencakup pemrograman PyMC atau Stan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada bulan-bulan pertama peluncuran, klaim masih sangat sedikit; memadukannya secara terukur dengan data uji laboratorium memberikan estimasi risiko jauh lebih stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan kondisi gagal laboratorium sepadan dengan lapangan; 2. Beri bobot lebih besar pada data lapangan seiring bertambahnya jumlah gagal; 3. Pantau bila terjadi perbedaan tajam antara lab dan lapangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika uji lab punya $20$ gagal relevan dan lapangan baru $2$ gagal, mengapa penggabungan terukur berguna? <em>Kunci singkat:</em> Karena mempersempit selang kepercayaan tanpa kehilangan sinyal lapangan baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman PyMC atau Stan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Intuisi dasar pembaruan Bayesian dalam teknik keandalan</em>, subbab ini menjadi fondasi langsung untuk <em>Menyesuaikan target garansi saat data posterior terkumpul</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan data lab dan lapangan yang mekanisme gagalnya berbeda sama sekali.</p>

  </details>

  <details>
  <summary><h3>C. Menyesuaikan target garansi saat data posterior terkumpul</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengambil keputusan revisi anggaran yang lincah tiap kuartal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil keputusan revisi anggaran yang lincah tiap kuartal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyesuaikan target garansi saat data posterior terkumpul: memastikan pembaca mampu mengambil keputusan revisi anggaran yang lincah tiap kuartal.</li><li>Fokus prosedur (3 langkah): Bandingkan dengan cadangan garansi yang sedang berjalan.</li><li>Batasan pembahasan: Tidak mencakup kebijakan akuntansi pencadangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan pembaruan berkala, tim keuangan dapat menurunkan cadangan berlebih saat produk terbukti lebih tangguh atau segera menaikkannya bila gejala cacat muncul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Perbarui proyeksi klaim memakai parameter posterior terbaru; 2. Bandingkan dengan cadangan garansi yang sedang berjalan; 3. Laporkan penyesuaian yang diperlukan secara transparan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cadangan awal USD 100k, namun posterior terbaru setelah 6 bulan menurunkan ekspektasi klaim ke USD 65k. Berapa potensi pelepasan dana cadangan? <em>Kunci singkat:</em> USD $35.000$.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kebijakan akuntansi pencadangan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menggabungkan uji prototipe dan data klaim awal dengan cerdas</em>, subbab ini menjadi fondasi langsung untuk <em>Perbedaan hasil Bayesian vs MLE klasik pada sampel besar</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan cadangan konservatif ekstrem selama bertahun-tahun tanpa evaluasi ulang data.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan hasil Bayesian vs MLE klasik pada sampel besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memahami bahwa keduanya akan bertemu saat data lapangan sudah melimpah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahwa keduanya akan bertemu saat data lapangan sudah melimpah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Perbedaan hasil Bayesian vs MLE klasik pada sampel besar: memastikan pembaca mampu memahami bahwa keduanya akan bertemu saat data lapangan sudah melimpah.</li><li>Fokus prosedur (3 langkah): Bila keduanya sudah hampir sama, gunakan MLE yang lebih sederhana untuk pelaporan eksternal.</li><li>Batasan pembahasan: Tidak membahas pembuktian teorema Bernstein-von Mises.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat jumlah kegagalan sudah besar ($r > 30$–$50$), pengaruh prior memudar sehingga estimasi posterior Bayesian praktis berimpit dengan hasil MLE klasik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan estimasi Bayesian dan MLE; 2. Bila keduanya sudah hampir sama, gunakan MLE yang lebih sederhana untuk pelaporan eksternal; 3. Simpan Bayesian khusus fase awal minim data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $r = 100$ gagal, MLE memberi $\eta=5000$ dan Bayesian $\eta=5020$. Berapa selisih relatifnya? <em>Kunci singkat:</em> $0{,}4\%$ (praktis identik).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian teorema Bernstein-von Mises.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyesuaikan target garansi saat data posterior terkumpul</em>, subbab ini menjadi fondasi langsung untuk <em>Transparansi pelaporan prior agar dapat diaudit</em>. <em>Sumber:</em> Rausand, M., &amp; Høyland, A. (2004). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (2nd ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperumit laporan sederhana saat data ratusan kegagalan sebenarnya sudah sangat kuat dianalisis MLE.</p>

  </details>

  <details>
  <summary><h3>E. Transparansi pelaporan prior agar dapat diaudit</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjaga objektivitas rekayasa ketika memanfaatkan informasi awal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga objektivitas rekayasa ketika memanfaatkan informasi awal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Transparansi pelaporan prior agar dapat diaudit: memastikan pembaca mampu menjaga objektivitas rekayasa ketika memanfaatkan informasi awal.</li><li>Fokus prosedur (3 langkah): Tampilkan pula hasil murni tanpa prior (MLE/KM) sebagai pembanding.</li><li>Batasan pembahasan: Tidak membahas regulasi audit eksternal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap laporan yang menggunakan Weibayes atau Bayesian wajib mendokumentasikan sumber dan alasan pemilihan prior secara tertulis agar bebas tuduhan manipulasi angka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lampirkan sumber historis prior (nomor laporan atau buku rujukan); 2. Tampilkan pula hasil murni tanpa prior (MLE/KM) sebagai pembanding; 3. Minta persetujuan tim independen bila prior kritis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil murni (tanpa prior) dan hasil Bayesian berbeda tajam, apa tindakan wajib? <em>Kunci singkat:</em> Investigasi mengapa pengalaman lama tak cocok dengan produk baru.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi audit eksternal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Perbedaan hasil Bayesian vs MLE klasik pada sampel besar</em>, subbab ini menjadi fondasi langsung untuk <em>Kasus lengkap: mengolah 12 bulan Nevada Chart menjadi proyeksi 36 bulan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan prior subjektif tanpa catatan dasar hanya agar angka target kontrak tampak tercapai.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Studi kasus terpadu dari data garansi hingga keputusan akhir</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi kasus terpadu dari data garansi hingga keputusan akhir melalui rangkaian materi: Kasus lengkap: mengolah 12 bulan Nevada Chart menjadi proyeksi 36 bulan, Mengintegrasikan temuan multi-modal ke rencana aksi pabrik, Menyiapkan paket bukti untuk perpanjangan kontrak layanan, Daftar periksa akhir verifikasi analisis Weibull terapan, Evaluasi mandiri seri Buku 01–03 Teknik Keandalan, Langkah selanjutnya menuju pemeliharaan prediktif dan keandalan sistem.</p>

  <details>
  <summary><h3>A. Kasus lengkap: mengolah 12 bulan Nevada Chart menjadi proyeksi 36 bulan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menjalankan seluruh rantai kerja analisis Weibull terapan ujung ke ujung.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan seluruh rantai kerja analisis Weibull terapan ujung ke ujung.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Kasus lengkap: mengolah 12 bulan Nevada Chart menjadi proyeksi 36 bulan: memastikan pembaca mampu menjalankan seluruh rantai kerja analisis Weibull terapan ujung ke ujung.</li><li>Fokus prosedur (3 langkah): Fit Weibull 2P dengan MLE dan cek plot probabilitas.</li><li>Batasan pembahasan: Tidak mencakup penyusunan dokumen garansi konsumen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mulai dari rekap penjualan-klaim, pembersihan data, identifikasi kode gagal, fitting MLE, hingga proyeksi sisa garansi dan batas risiko $90\%$ menghasilkan satu paket keputusan siap pakai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bersihkan tabel Nevada Chart dari NTF dan duplikat; 2. Fit Weibull 2P dengan MLE dan cek plot probabilitas; 3. Proyeksi total klaim hingga bulan ke-36 beserta batas atasnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebanyak $4000$ unit terjual setahun; $B_{10}$ terestimasi $24\text{ bulan}$ dan $F(36\text{ bln}) = 20\%$. Berapa proyeksi total klaim kumulatif hingga 36 bulan? <em>Kunci singkat:</em> $4000 \times 0{,}20 = 800$ unit.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyusunan dokumen garansi konsumen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Transparansi pelaporan prior agar dapat diaudit</em>, subbab ini menjadi fondasi langsung untuk <em>Mengintegrasikan temuan multi-modal ke rencana aksi pabrik</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompat dari data mentah ke proyeksi tahun ke-3 tanpa langkah pembersihan dan cek plot visual.</p>

  </details>

  <details>
  <summary><h3>B. Mengintegrasikan temuan multi-modal ke rencana aksi pabrik</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memilih urutan perbaikan yang memangkas biaya garansi tercepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan perbaikan yang memangkas biaya garansi tercepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Mengintegrasikan temuan multi-modal ke rencana aksi pabrik: memastikan pembaca mampu memilih urutan perbaikan yang memangkas biaya garansi tercepat.</li><li>Fokus prosedur (3 langkah): Urutkan dari dampak finansial terbesar per biaya perbaikan.</li><li>Batasan pembahasan: Tidak membahas manajemen proyek implementasi lini perakitan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah mode gagal dipisahkan, simulasi competing risks menunjukkan berapa besar penurunan biaya garansi jika mode ke-1 vs mode ke-2 dibereskan lebih dulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kontribusi biaya tiap mode gagal; 2. Urutkan dari dampak finansial terbesar per biaya perbaikan; 3. Tetapkan tenggat verifikasi melalui kohort produksi baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mode 1 menyumbang USD 120k (biaya perbaikan USD 20k) dan Mode 2 USD 40k (biaya USD 30k). Mana yang dikerjakan duluan? <em>Kunci singkat:</em> Mode 1 (rasio manfaat/biaya $6{,}0$ dibanding $1{,}33$).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen proyek implementasi lini perakitan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Kasus lengkap: mengolah 12 bulan Nevada Chart menjadi proyeksi 36 bulan</em>, subbab ini menjadi fondasi langsung untuk <em>Menyiapkan paket bukti untuk perpanjangan kontrak layanan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperbaiki mode gagal kecil hanya karena paling mudah secara teknis sambil membiarkan mode terbesar.</p>

  </details>

  <details>
  <summary><h3>C. Menyiapkan paket bukti untuk perpanjangan kontrak layanan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu menggunakan batas bawah kepercayaan Weibull untuk negosiasi sehat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan batas bawah kepercayaan Weibull untuk negosiasi sehat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Menyiapkan paket bukti untuk perpanjangan kontrak layanan: memastikan pembaca mampu menggunakan batas bawah kepercayaan Weibull untuk negosiasi sehat.</li><li>Fokus prosedur (3 langkah): Tunjukkan asumsi profil pemakaian pelanggan.</li><li>Batasan pembahasan: Tidak membahas strategi hukum arbitrase kontrak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam negosiasi kontrak layanan purna jual, data Weibull yang bersih beserta selang kepercayaan melindungi kedua pihak dari penetapan harga terlalu rendah maupun terlalu tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lampirkan kurva $R(t)$ tervalidasi beserta pita kepercayaan; 2. Tunjukkan asumsi profil pemakaian pelanggan; 3. Sepakati klausul tinjauan ulang tahunan bila pemakaian melonjak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Harga kontrak disusun pada profil $2000\text{ jam/tahun}$. Bila aktual naik menjadi $3000\text{ jam/tahun}$, berapa persen kenaikan eksposur? <em>Kunci singkat:</em> $50\%$ lebih tinggi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi hukum arbitrase kontrak.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Mengintegrasikan temuan multi-modal ke rencana aksi pabrik</em>, subbab ini menjadi fondasi langsung untuk <em>Daftar periksa akhir verifikasi analisis Weibull terapan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menandatangani kontrak pemeliharaan jangka panjang harga tetap tanpa batasan jam operasi.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa akhir verifikasi analisis Weibull terapan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan tidak ada jebakan terlewat sebelum laporan diserahkan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada jebakan terlewat sebelum laporan diserahkan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Daftar periksa akhir verifikasi analisis Weibull terapan: memastikan pembaca mampu memastikan tidak ada jebakan terlewat sebelum laporan diserahkan.</li><li>Fokus prosedur (3 langkah): Cek apakah terdapat patahan dogleg yang belum dipisah.</li><li>Batasan pembahasan: Tidak menggantikan tinjauan sejawat (peer review) independen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Periksa pemisahan NTF/DOA, kelengkapan unit tersensor kanan, verifikasi sumbu eksposur fisik, keselarasan plot visual vs fisika gagal, serta ketersediaan rentang kepercayaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Audit rekonsiliasi jumlah unit ($F + S + \text{DOA} = \text{total}$); 2. Cek apakah terdapat patahan dogleg yang belum dipisah; 3. Pastikan proyeksi mencantumkan tanggal potong data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ditemukan $1$ unit berumur $10\text{ jam}$ akibat jatuh saat pengiriman yang masih tercampur di data F, apa koreksinya? <em>Kunci singkat:</em> Pisahkan dari analisis keandalan desain dan catat pada log audit data.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan tinjauan sejawat (peer review) independen.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Menyiapkan paket bukti untuk perpanjangan kontrak layanan</em>, subbab ini menjadi fondasi langsung untuk <em>Evaluasi mandiri seri Buku 01–03 Teknik Keandalan</em>. <em>Sumber:</em> O'Connor, P. D. T., &amp; Kleyner, A. (2012). <em>Practical Reliability Engineering</em> (5th ed.). John Wiley &amp; Sons.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerbitkan rekomendasi investasi jutaan dolar tanpa melewati daftar periksa kualitas data dasar.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi mandiri seri Buku 01–03 Teknik Keandalan</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu memastikan penguasaan penuh dari konsep dasar hingga peramalan lapangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan penguasaan penuh dari konsep dasar hingga peramalan lapangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Evaluasi mandiri seri Buku 01–03 Teknik Keandalan: memastikan pembaca mampu memastikan penguasaan penuh dari konsep dasar hingga peramalan lapangan.</li><li>Fokus prosedur (3 langkah): Latih pengolahan Nevada Chart kecil di spreadsheet.</li><li>Batasan pembahasan: Tidak mencakup topik spesialisasi lanjutan seperti HRA atau PHM berbasis AI.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga buku membentuk satu fondasi utuh: Buku 01 (konsep $R(t)$, bathtub, MTBF, seri-paralel), Buku 02 (teori distribusi Weibull/eksponensial/lognormal & MLE/RR), dan Buku 03 (plotting garansi, mixed Weibull, dan prediksi armada).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji kemampuan memilih distribusi sesuai fisika gagal; 2. Latih pengolahan Nevada Chart kecil di spreadsheet; 3. Terapkan satu proyek mini di tempat kerja atau studi Anda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tuntasnya Buku 01, 02, dan 03 (masing-masing 18 bab, 91 subbab), berapa total bab dan subbab fondasi keandalan yang telah terkuasai? <em>Kunci singkat:</em> $54$ bab dan $273$ subbab terstruktur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup topik spesialisasi lanjutan seperti HRA atau PHM berbasis AI.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pembahasan <em>Daftar periksa akhir verifikasi analisis Weibull terapan</em>, subbab ini menjadi fondasi langsung untuk <em>Langkah selanjutnya menuju pemeliharaan prediktif dan keandalan sistem</em>. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan pembelajaran hanya pada rumus tanpa menerapkannya pada dataset nyata.</p>

  </details>

  <details>
  <summary><h3>F. Langkah selanjutnya menuju pemeliharaan prediktif dan keandalan sistem</h3></summary>

  <p><strong>Catatan:</strong> Fokus teknis subbab ini memastikan pembaca mampu mengarahkan pembaca ke cabang FMEA, perawatan prediktif, dan optimasi lanjut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengarahkan pembaca ke cabang FMEA, perawatan prediktif, dan optimasi lanjut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Sasaran teknis Langkah selanjutnya menuju pemeliharaan prediktif dan keandalan sistem: memastikan pembaca mampu mengarahkan pembaca ke cabang FMEA, perawatan prediktif, dan optimasi lanjut.</li><li>Fokus prosedur (3 langkah): Padukan pemantauan kondisi sensor dengan pemodelan umur.</li><li>Batasan pembahasan: Tidak membahas kurikulum sertifikasi internasional tertentu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan fondasi Weibull terapan yang kokoh, pembaca siap melangkah ke buku-buku lanjutan Teknik Keandalan (uji ALT kompleks, keandalan sistem diperbaiki, RCM, dan perawatan prediktif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pertahankan arsip parameter $(\beta, \eta)$ dari proyek nyata; 2. Padukan pemantauan kondisi sensor dengan pemodelan umur; 3. Perluas kompetensi ke analisis FMEA/FTA tingkat sistem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah aset kritis memiliki $\beta = 2{,}8$ dan sinyal getaran P-F $4\text{ minggu}$, kombinasi apa yang optimal? <em>Kunci singkat:</em> Pemantauan getaran tiap $2\text{ minggu}$ disertai rencana penggantian terukur sebelum umur keausan puncak.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurikulum sertifikasi internasional tertentu.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini merangkum alur sejak <em>Evaluasi mandiri seri Buku 01–03 Teknik Keandalan</em> sebagai panduan aplikasi rekayasa. <em>Sumber:</em> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed.). Waveland Press.</p>

  <h4>Kesalahan umum</h4>
  <p>Bekerja secara terkotak-kotak tanpa menghubungkan analisis data Weibull ke tim perawatan lapangan.</p>

  </details>

</details>
