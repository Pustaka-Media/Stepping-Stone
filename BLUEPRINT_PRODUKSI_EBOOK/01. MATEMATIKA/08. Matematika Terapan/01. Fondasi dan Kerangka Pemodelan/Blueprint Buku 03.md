<h1>Proporsionalitas dan Kesamaan Bentuk</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 01. Fondasi dan Kerangka Pemodelan | <strong>Berkas:</strong> Blueprint Buku 03.md</p>

<p><strong>Batas Cakupan:</strong> Buku 03 membahas proporsionalitas (senilai, berbalik nilai, dan gabungan), skala peta serta model tiga dimensi, kesamaan bentuk bangun datar dan ruang, campuran, hingga perhitungan galat skala dasar; analisis dimensi, konsistensi satuan, dan peubah tanpa-dimensi menjadi milik Buku 04, pemodelan eksperimen dan interpolasi menjadi milik Buku 05, sedangkan laju pertumbuhan dan peluruhan menjadi milik Buku 09 [S1][S2].</p>

<details>
<summary><h2>Bab 1: Gagasan Perbandingan Senilai</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun model perbandingan senilai $y = kx$ dari pengamatan langsung sebelum memperluasnya ke kesebangunan geometri dan skala tiga dimensi [S1].</p>
  <details>
  <summary><h3>A. Arti matematis perbandingan senilai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan hubungan dua besaran yang rasio nilainya selalu konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan merumuskan hubungan $y \propto x$ beserta konstanta $k = y/x$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kesebandingan langsung</li>
    <li>Konstanta proporsionalitas $k > 0$</li>
    <li>Makna fisik kemiringan garis melewati titik asal</li>
    <li>Perbedaan proporsionalitas vs fungsi linear berintersep</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran $y$ berbanding senilai dengan $x$ (ditulis $y \propto x$) jika terdapat konstanta tetap $k \ne 0$ sehingga $y = kx$ untuk seluruh pasangan data [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji rasio $k_i = y_i / x_i$ pada setiap pasang data; model sah apabila seluruh $k_i$ identik dalam batas ketelitian ukur [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 kg beras berharga Rp56.000 dan 7 kg berharga Rp98.000, rasionya konstan $k = 14.000$ rupiah/kg sehingga untuk 10 kg diperoleh $y = 140.000$. Latihan: uji apakah pasangan $(2, 11), (4, 17)$ berbanding senilai [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis dimensi besaran dan satuan dasar SI (ranah Buku 04) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan Bab 2 (berbalik nilai) dan Bab 4 (skala peta) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi $y = 2x + 5$ sebagai perbandingan senilai padahal tidak melewati $(0,0)$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Menentukan konstanta proporsionalitas dari data</h3></summary>
  <p><strong>Catatan:</strong> Prosedur mencari nilai $k$ dari satu pasangan tepat atau beberapa pasangan pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k$ dan memprediksi nilai baru secara akurat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Estimasi $k$ dari pasangan tunggal acuan</li>
    <li>Pengecekan konsistensi pada titik kedua dan ketiga</li>
    <li>Arti fisik satuan tersirat pada $k$</li>
    <li>Pemakaian $k$ untuk interpolasi sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta proporsionalitas dihitung via $k = y_0 / x_0$ dengan $x_0 \ne 0$, lalu dipakai pada $y = kx$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih pasangan pengamatan paling presisi, bagi $y_0/x_0$, kemudian uji prediksi terhadap sisa pasangan data [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pegas ideal dengan gaya $F=12$ N memanjang $x=0{,}04$ m, maka $k=12/0{,}04=300$ N/m; gaya $21$ N memberi perpanjangan $x=21/300=0{,}07$ m. Latihan: cari gaya untuk $x=0{,}055$ m [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi kuadrat terkecil untuk data berderau statistik berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode pemeriksaan tabel pada Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik rasio menjadi $x_0/y_0$ lalu tetap mengalikannya dengan $x$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Grafik perbandingan senilai melalui titik asal</h3></summary>
  <p><strong>Catatan:</strong> Representasi visual garis lurus $y = kx$ pada bidang Kartesius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca konstanta $k$ langsung sebagai gradien garis melalui $(0,0)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib melalui $(0,0)$</li>
    <li>Kemiringan positif vs negatif</li>
    <li>Perbandingan dua garis berbeda nilai $k$</li>
    <li>Deteksi kelengkungan penyimpangan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $y = kx$ adalah garis lurus dengan intersep nol dan gradien $m = \Delta y / \Delta x = k$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot pasangan $(x_i, y_i)$, tarik garis dari $(0,0)$ ke titik acuan, dan amati apakah seluruh titik terletak sejajar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Garis melalui $(0,0)$ dan $(5, 40)$ memiliki gradien $k = 8$, sehingga titik $(8, y)$ tepat berada di $y = 64$. Latihan: bandingkan kemiringan $k=8$ dengan $k=5$ pada sumbu sama [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji statistik residu linearitas tidak dibahas di Buku 03 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman visual sebelum masuk ke perbandingan berbalik nilai Bab 2 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap garis lurus mana pun otomatis merupakan perbandingan senilai tanpa memeriksa titik asal [S1].</p>
  </details>
  <details>
  <summary><h3>D. Aturan perkalian silang pada proporsi</h3></summary>
  <p><strong>Catatan:</strong> Teknik aljabar cepat menyelesaikan $\frac{a}{b} = \frac{c}{d}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu besaran tak diketahui dengan perkalian silang secara benar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan proporsi $a/b = c/d$</li>
    <li>Syarat penyebut $b \ne 0, d \ne 0$</li>
    <li>Bentuk setara $ad = bc$</li>
    <li>Uji satuan kedua sisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $b, d \ne 0$, berlaku $\frac{a}{b} = \frac{c}{d} \iff ad = bc$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembilang pada kedua sisi mewakili jenis besaran yang sama (atau berpola konsisten), kalikan silang, lalu isolasi variabel [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $\frac{3}{75} = \frac{5}{x}$, perkalian silang memberi $3x = 375$ sehingga $x = 125$. Latihan: selesaikan $\frac{x}{18} = \frac{7}{12}$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk hubungan senilai, tidak berlaku pada hubungan berbalik nilai [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat hitung inti bagi Bab 4 sampai Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pembilang dan penyebut pada salah satu ruas sehingga hasil menjadi terbalik [S1].</p>
  </details>
  <details>
  <summary><h3>E. Sifat penskalaan linier ketika masukan digandakan</h3></summary>
  <p><strong>Catatan:</strong> Memahami efek $x \mapsto \alpha x$ terhadap keluaran $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perubahan persen $y$ seketika dari perubahan persen $x$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat homogenitas $f(\alpha x) = \alpha f(x)$</li>
    <li>Kenaikan 25% pada $x$ menaikkan $y$ tepat 25%</li>
    <li>Rasio keluaran $y_2/y_1 = x_2/x_1$</li>
    <li>Kapan sifat ini gagal (misal luas $A \propto r^2$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model senilai $y=kx$, mengalikan $x$ dengan faktor $\alpha > 0$ menghasilkan $y' = k(\alpha x) = \alpha y$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan nilai awal $y_1$ langsung dengan rasio pengali $\alpha = x_2/x_1$ tanpa perlu mencari $k$ lebih dulu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika biaya cetak $y_1 = Rp240.000$ untuk $x_1 = 80$ eksemplar, maka untuk $x_2 = 120$ eksemplar ($\alpha = 1{,}5$) diperoleh $y_2 = 1{,}5 \times 240.000 = Rp360.000$. Latihan: hitung untuk $x_2 = 60$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pertumbuhan eksponensial $y=ab^x$ berada pada Buku 09 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung bagi skala bangun datar Bab 6 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh biaya produksi selalu proporsional murni tanpa adanya biaya tetap [S1].</p>
  </details>
  <details>
  <summary><h3>F. Uji penyimpangan proporsi akibat nilai tetap awal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan model $y = kx$ dari model linear berintersep $y = kx + c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi keberadaan biaya/nilai tetap $c$ lewat uji rasio $y_i/x_i$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala rasio $y_i/x_i$ menurun saat $x$ membesar</li>
    <li>Bentuk $y = kx + c$ dengan $c > 0$</li>
    <li>Cara menguji selisih konstan $\Delta y / \Delta x$</li>
    <li>Keputusan mempertahankan atau memodifikasi model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model $y = kx + c$ ($c \ne 0$), rasio $y/x = k + c/x$ berubah terhadap $x$, sedangkan gradien $\Delta y / \Delta x = k$ tetap [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio $y_i/x_i$ dan selisih $\Delta y/\Delta x$; bila rasio berubah tetapi gradien konstan, gunakan model linear berintersep [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tarif ojek: $2$ km Rp14.000 ($y/x=7.000$), $5$ km Rp29.000 ($y/x=5.800$). Gradien $\Delta y/\Delta x = 15.000/3 = 5.000$/km, sehingga $y = 5.000x + 4.000$. Latihan: hitung tarif untuk $8$ km [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis regresi linear lanjutan berada pada cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi filter kewaspadaan bagi Bab 11 (kesalahan umum) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu pasangan $(2, 14.000)$ untuk meramal $10$ km sebagai Rp70.000 padahal sebenarnya Rp54.000 [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Perbandingan Berbalik Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan besaran yang hasil kalinya selalu konstan ($xy = k$), lengkap dengan batas domain $x > 0$ [S1].</p>
  <details>
  <summary><h3>A. Pengertian perbandingan berbalik nilai $xy = k$</h3></summary>
  <p><strong>Catatan:</strong> Dua besaran yang bergerak berlawanan arah secara hiperbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dan menuliskan model $y = k/x$ dari kondisi nyata [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi hasil kali tetap $x \cdot y = k$</li>
    <li>Contoh kecepatan-waktu dan pekerja-hari</li>
    <li>Syarat mutlak $x > 0$</li>
    <li>Perbedaan dari hubungan linear turun $y = a - bx$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran $y$ berbanding berbalik nilai dengan $x$ apabila terdapat konstanta $k \ne 0$ sehingga $xy = k$ atau $y = k/x$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil kali $k_i = x_i y_i$ pada tiap pasangan; bila konstan, gunakan $y_2 = x_1 y_1 / x_2$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak tempuh tetap $k = 180$ km: pada $60$ km/jam perlu $3$ jam; pada $90$ km/jam perlu $180/90 = 2$ jam. Latihan: cari kecepatan agar tiba dalam $2{,}5$ jam [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kendala waktu jeda atau kapasitas ruang kerja [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan langsung dengan model Bab 1 dan bergabung pada Bab 3 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jika $x$ naik 50% maka $y$ turun 50% padahal $y$ menjadi $1/1{,}5 = 66{,}67\%$ (turun 33,33%) [S1].</p>
  </details>
  <details>
  <summary><h3>B. Konstanta hasil kali dan prediksi pasangan baru</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $k$ satuannya dan menghitung skenario baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menafsirkan satuan gabungan dari $k = xy$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi satuan $k$ (misal orang-hari atau km)</li>
    <li>Rumus praktis $x_1 y_1 = x_2 y_2$</li>
    <li>Uji kewajaran fisik jawaban</li>
    <li>Pembulatan bilangan bulat pekerja</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $k = x_1 y_1$, besaran baru dihitung lewat $y_2 = k/x_2$ atau $x_2 = k/y_2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan pasangan lengkap pertama untuk memperoleh beban total $k$, lalu bagi dengan parameter baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pengecatan butuh $6$ pekerja selama $10$ hari ($k = 60$ orang-hari). Dengan $8$ pekerja, waktu menjadi $60/8 = 7{,}5$ hari. Latihan: berapa pekerja untuk target $5$ hari [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Efek hukum hasil yang semakin berkurang (*diminishing returns*) dibahas di luar model ideal [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada Bab 13 (latihan berbalik nilai) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan selisih hari secara linear alih-alih membagi beban total $60$ orang-hari [S1].</p>
  </details>
  <details>
  <summary><h3>C. Kurva hiperbola $y = k/x$ pada kuadran pertama</h3></summary>
  <p><strong>Catatan:</strong> Ciri visual hubungan berbalik nilai pada grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kurva $y = k/x$ dari garis lurus menurun [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimtot sumbu-$x$ dan sumbu-$y$</li>
    <li>Penurunan curam di $x$ kecil dan landai di $x$ besar</li>
    <li>Titik simetri $(x, y)$ dan $(y, x)$</li>
    <li>Uji linearisasi terhadap $1/x$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik $y = k/x$ ($k > 0, x > 0$) berupa cabang hiperbola monoton turun tanpa menyentuh sumbu koordinat [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot $(x_i, y_i)$ atau transformasi $(1/x_i, y_i)$ untuk menguji kelurusan terhadap titik asal [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $xy = 24$, titik-titiknya $(2,12), (4,6), (6,4), (12,2)$; jika diplot terhadap $u=1/x$, semua titik terletak lurus dengan gradien $24$. Latihan: cek titik saat $x=8$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis kalkulus asimtot dibahas pada cabang Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi model Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik garis lurus di antara $(2,12)$ dan $(6,4)$ untuk menaksir $x=4$ (memberi $8$ alih-alih $6$) [S1].</p>
  </details>
  <details>
  <summary><h3>D. Perubahan persentase asimetris pada hubungan terbalik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efek kenaikan $p\%$ terhadap penurunan $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus faktor $1/(1+p/100)$ tanpa terjebak simetri palsu [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan $x$ sebesar $\alpha$ menurunkan $y$ menjadi $y/\alpha$</li>
    <li>Contoh +25% pada $x$ memberi -20% pada $y$</li>
    <li>Contoh -20% pada $x$ memberi +25% pada $y$</li>
    <li>Aplikasi pada efisiensi waktu tempuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $x' = (1+r)x$ dengan $r > -1$, maka $y' = y/(1+r)$ sehingga perubahan relatif $y$ adalah $-r/(1+r)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah persentase menjadi faktor pengali $1+r$, ambil kebalikannya $1/(1+r)$, lalu kurangkan $1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan naik $25\%$ ($r=0{,}25$), waktu menjadi $1/1{,}25 = 0{,}80$ kali semula (turun $20\%$). Jika kecepatan turun $20\%$, waktu naik menjadi $1/0{,}80 = 1{,}25$ (naik $25\%$). Latihan: hitung perubahan waktu saat kecepatan naik $50\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup gaya hambat udara yang bergantung pada $v^2$ (lihat Buku 04) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman Bab 1E untuk kasus terbalik [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan kecepatan 50% hanya menambah waktu perjalanan 50% (sebenarnya berlipat ganda) [S3].</p>
  </details>
  <details>
  <summary><h3>E. Batas keberlakuan fisik dan domain aman</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi saat model $xy=k$ berhenti realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan rentang $x_{\min} \le x \le x_{\max}$ yang sah secara praktis [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimtot $x \to 0$ memberi waktu tak terhingga</li>
    <li>Batas kapasitas ruang atau jumlah mesin</li>
    <li>Titik jenuh komunikasi tim proyek</li>
    <li>Penyampaian catatan keterbatasan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Domain fisik model adalah interval tertutup $[x_{\min}, x_{\max}]$ di dalam $(0, \infty)$ sesuai kendala sumber daya [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi prediksi model di kedua ujung batas fisik sebelum melaporkannya kepada pengambil keputusan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambah pekerja dari 6 ke 600 orang untuk mengecat satu kamar tidak menghasilkan waktu 0,1 hari karena ruang tidak muat. Latihan: tentukan batas masuk akal untuk mengecat ruang kelas $8\times 9$ m [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Model antrean atau manajemen proyek CPM di luar Buku 03 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 sebelum masuk ke proporsi gabungan Bab 3 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi $y=k/x$ hingga mendekati $x=0$ atau $x$ ekstrem tak realistis [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perbandingan Bergabung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan ketergantungan simultan pada dua atau lebih variabel ($y = k x^a z^b / w^c$) [S1].</p>
  <details>
  <summary><h3>A. Bentuk umum proporsi gabungan $y = k x z$</h3></summary>
  <p><strong>Catatan:</strong> Variabel bergantung sebanding dengan hasil kali dua masukan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan $k$ dari satu keadaan referensi dan memprediksi keadaan baru [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi $y \propto x z$</li>
    <li>Arti menahan satu variabel tetap (*ceteris paribus*)</li>
    <li>Rasio perbandingan $y_2/y_1 = (x_2/x_1)(z_2/z_1)$</li>
    <li>Contoh luas persegi panjang dan upah borongan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran $y$ berbanding gabungan dengan $x$ dan $z$ bila $y = kxz$ untuk suatu konstanta $k \ne 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio tanpa menghitung $k$: $y_2 = y_1 \cdot (x_2/x_1) \cdot (z_2/z_1)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 5 mesin selama 4 jam menghasilkan 600 unit, maka 8 mesin selama 6 jam menghasilkan $600 \times (8/5) \times (6/4) = 1.440$ unit. Latihan: hitung keluaran 6 mesin selama 5 jam [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas perpangkatan pecahan atau dimensi besaran (Buku 04) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan gagasan Bab 1 menuju Bab 3B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan rasio $(8/5 + 6/4)$ alih-alih mengalikannya [S1].</p>
  </details>
  <details>
  <summary><h3>B. Kombinasi senilai dan berbalik nilai sekaligus</h3></summary>
  <p><strong>Catatan:</strong> Menangani rumus $y = k x / w$ dengan satu faktor di pembilang dan satu di penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rasio $y_2/y_1 = (x_2/x_1)(w_1/w_2)$ tanpa tertukar posisi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan faktor pengali dan pembagi</li>
    <li>Pola $P \propto T / V$ sederhana</li>
    <li>Pengujian arah perubahan tiap variabel</li>
    <li>Eliminasi konstanta $k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $y$ senilai dengan $x$ dan berbalik nilai dengan $w$, maka $y = kx/w$ sehingga $y_2 = y_1 (x_2/x_1)(w_1/w_2)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tanda panah naik/turun pada tiap variabel lalu susun rasio pembilang di atas dan penyebut dibalik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 pekerja selesai 12 hari untuk 200 m pagar, maka 6 pekerja untuk 300 m pagar butuh $12 \times (300/200) \times (4/6) = 12$ hari. Latihan: hitung waktu 8 pekerja untuk 400 m [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis hukum termodinamika penuh berada di bidang Fisika [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung bagi Bab 17 (gabungan senilai dan berbalik nilai) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh rasio pekerja $6/4$ di pembilang sehingga lebih banyak pekerja malah memakan waktu lebih lama [S3].</p>
  </details>
  <details>
  <summary><h3>C. Proporsi berpangkat $y = k x^p$</h3></summary>
  <p><strong>Catatan:</strong> Hubungan sebanding terhadap kuadrat atau pangkat tiga suatu masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek penskalaan $x \mapsto \alpha x$ terhadap $y \mapsto \alpha^p y$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y = kx^2$ dan $y = kx^3$</li>
    <li>Penggandaan $x$ menghasilkan $4\times$ pada kuadrat dan $8\times$ pada kubik</li>
    <li>Menemukan pangkat $p$ dari rasio data</li>
    <li>Contoh jarak pengereman dan volume tangki</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada model pangkat $y = k x^p$, rasio dua keadaan memenuhi $y_2 / y_1 = (x_2 / x_1)^p$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rasio $\alpha = x_2/x_1$, pangkatkan dengan $p$, lalu kalikan pada $y_1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak pengereman mobil $d \propto v^2$: pada $60$ km/jam perlu $18$ m, maka pada $90$ km/jam ($\alpha=1{,}5$) perlu $18 \times 1{,}5^2 = 40{,}5$ m. Latihan: hitung jarak pada $120$ km/jam [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan eksponen empiris lewat log-log regresi ada di Buku 06 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 6 (luas $\propto r^2$) dan Bab 7 (volume $\propto r^3$) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kecepatan naik $1{,}5\times$ hanya memperpanjang jarak rem $1{,}5\times$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menahan variabel bebas (*ceteris paribus*) dalam analisis</h3></summary>
  <p><strong>Catatan:</strong> Mengisolasi pengaruh satu peubah dengan menjaga peubah lain konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji kepekaan masing-masing faktor pada model multi-peubah [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi *ceteris paribus*</li>
    <li>Perbandingan rasio satu peubah per langkah</li>
    <li>Deteksi faktor dominan dari besar eksponen</li>
    <li>Ringkasan tabel dampak perubahan +10%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengunci $z = z_0$ pada $y = k x^p z^q$, perubahan relatif $y$ murni ditentukan oleh $(x_2/x_1)^p$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah satu masukan sebesar $+10\%$ sementara yang lain dikunci, catat perubahan persen keluaran, lalu ulangi untuk masukan berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y = k x z^2$, menaikkan $x$ sebesar $+10\%$ menaikkan $y$ sebesar $+10\%$; menaikkan $z$ sebesar $+10\%$ menaikkan $y$ sebesar $1{,}1^2 - 1 = +21\%$. Latihan: ulangi bila $y = k x^2 / z$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Derivatif parsial formal kalkulus ada di cabang Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis kesalahan taksiran Bab 15 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah dua variabel sekaligus lalu menyalahkan seluruh perubahan pada satu variabel saja [S1].</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi konsistensi hasil pada perbandingan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan dua arah untuk mencegah tertukarnya faktor pembilang dan penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi melalui substitusi balik konstanta $k$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji hitung $k_1$ dan $k_2$ harus sama</li>
    <li>Cek arah fisis (masuk akal membesar/mengecil)</li>
    <li>Cek kasus khusus saat satu rasio bernilai 1</li>
    <li>Penyajian langkah rapi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model gabungan sah apabila nilai konstanta $k_1 = y_1 / (x_1 z_1 / w_1)$ sama persis dengan $k_2 = y_2 / (x_2 z_2 / w_2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $k$ dari pasangan awal dan pasangan akhir secara independen; pastikan selisihnya nol [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 3B: $k_1 = 12 \times 4 / 200 = 0{,}24$ dan $k_2 = 12 \times 6 / 300 = 0{,}24$ (identik). Latihan: uji hasil Bab 3A [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian statistik *goodness-of-fit* [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori proporsi Bab 1–3 menuju aplikasi skala Bab 4 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban akhir tanpa menghitung kembali $k_2$ dan tanpa menguji arah fisisnya [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Skala Peta dan Gambar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan perbandingan senilai pada rasio jarak, luas, serta konversi satuan peta dan denah [S1].</p>
  <details>
  <summary><h3>A. Pengertian skala $1 : n$ dan satuan seragam</h3></summary>
  <p><strong>Catatan:</strong> Arti rasio jarak gambar terhadap jarak sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi jarak peta (cm) ke jarak lapangan (m atau km) [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $S = d_{\text{peta}} / d_{\text{asli}} = 1/n$</li>
    <li>Penyetaraan 1 km = 100.000 cm</li>
    <li>Peta skala besar vs skala kecil</li>
    <li>Pengukuran penggaris ke lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala $1:n$ berarti setiap $1$ satuan panjang pada peta mewakili $n$ satuan panjang yang sama di lapangan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan panjang peta dengan $n$, lalu bagi $100.000$ untuk mengubah cm menjadi km [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada peta $1:25.000$, jarak $8$ cm berarti $8 \times 25.000 = 200.000$ cm $= 2$ km. Latihan: cari jarak pada peta $1:50.000$ untuk $7{,}5$ km [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Distorsi proyeksi kartografi permukaan bumi (Mercator/UTM) di luar lingkup buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan Bab 5 (skala 3D) dan Bab 18 (peta rawan banjir) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $1:25.000$ lebih kecil skalanya daripada $1:100.000$ karena angkanya lebih kecil [S1].</p>
  </details>
  <details>
  <summary><h3>B. Konversi skala luas dengan faktor kuadrat $n^2$</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan paling sering: memakai faktor $n$ untuk luas alih-alih $n^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi luas peta ($\text{cm}^2$) ke luas sebenarnya ($\text{m}^2$ atau ha) [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor luas $A_{\text{asli}} = A_{\text{peta}} \cdot n^2$</li>
    <li>Konversi $1\,\text{m}^2 = 10.000\,\text{cm}^2$</li>
    <li>Konversi $1\,\text{ha} = 10.000\,\text{m}^2$</li>
    <li>Uji menggunakan persegi contoh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika skala panjang adalah $1:n$, maka skala luas adalah $1:n^2$, sehingga $A_{\text{asli}} = n^2 A_{\text{peta}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah luas ke $\text{cm}^2$, kalikan $n^2$, lalu bagi $10^8$ untuk hektar atau $10^{10}$ untuk $\text{km}^2$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lahan pada peta $1:10.000$ seluas $4\,\text{cm}^2$ memiliki luas sebenarnya $4 \times 10^8\,\text{cm}^2 = 40.000\,\text{m}^2 = 4$ ha. Latihan: hitung untuk $1:5.000$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran luas poligon menggunakan GPS/GIS berada di luar buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Diteruskan langsung pada Bab 6 (kesamaan bangun datar) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $4\,\text{cm}^2$ dengan $10.000$ saja sehingga meleset sepuluh ribu kali lipat [S1].</p>
  </details>
  <details>
  <summary><h3>C. Skala batang (grafis) saat peta diperbesar atau diperkecil</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan skala batang dibanding skala angka saat pencetakan ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala baru peta sesudah difotokopi diperbesar/diperkecil [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus skala baru $S' = k \cdot S$</li>
    <li>Skala penyebut baru $n' = n/k$</li>
    <li>Keawetan akurasi skala batang</li>
    <li>Contoh fotokopi 125% atau 80%</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika peta berskala $1:n$ diperbesar secara linear dengan faktor $k > 0$, skala barunya adalah $1:(n/k)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi penyebut $n$ dengan faktor perbesaran linear $k$; bila diperbesar, penyebut mengecil [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peta $1:50.000$ diperbesar $200\%$ ($k=2$) menghasilkan skala $1:25.000$. Jika diperkecil ke $50\%$ ($k=0{,}5$), menjadi $1:100.000$. Latihan: hitung skala baru bila dicetak $80\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Distorsi printer non-seragam pada sumbu $x$ dan $y$ diabaikan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai pada Bab 8 (perbesaran dan pengecilan) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan penyebut $50.000$ dengan $2$ saat peta diperbesar $2\times$ [S3].</p>
  </details>
  <details>
  <summary><h3>D. Menentukan skala terbaik untuk ukuran kertas tertentu</h3></summary>
  <p><strong>Catatan:</strong> Memilih skala standar agar objek pas di atas lembar A4 atau A3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih penyebut skala baku ($1:100, 1:200, 1:500$) berdasarkan margin kertas [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung rasio panjang asli / panjang ruang gambar</li>
    <li>Pembulatan ke skala baku lebih besar penyebutnya</li>
    <li>Cek sumbu panjang dan sumbu lebar sekaligus</li>
    <li>Pemilihan rasio pengikat (*binding constraint*)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penyebut minimum $n_{\min} = \max(L_{\text{asli}}/L_{\text{kertas}},\, W_{\text{asli}}/W_{\text{kertas}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kebutuhan penyebut untuk kedua arah (panjang dan lebar), ambil nilai terbesar, lalu bulatkan ke atas ke skala standar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bangunan $32\,\text{m} \times 18\,\text{m}$ digambar pada ruang $25\,\text{cm} \times 16\,\text{cm}$: arah panjang perlu $3200/25 = 128$, lebar perlu $1800/16 = 112{,}5$; maka pilih skala baku $1:150$ atau $1:200$. Latihan: cek ukuran gambar akhir pada $1:200$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tata letak CAD dan standar etiket ISO penuh ada di gambar teknik Buku 16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung ke Bab 16 (proporsi dan gambar teknik) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $1:100$ dari lebar tanpa mengecek apakah panjang $32$ cm muat di ruang $25$ cm [S1].</p>
  </details>
  <details>
  <summary><h3>E. Estimasi jarak tak langsung menggunakan dua peta berskala beda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan panjang garis yang sama pada dua peta berbeda skala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan skala peta kedua dari perbandingan satu ruas referensi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesamaan $d_1 n_1 = d_2 n_2$</li>
    <li>Rumus $n_2 = n_1 (d_1/d_2)$</li>
    <li>Pemeriksaan arah besar-kecil penyebut</li>
    <li>Aplikasi membaca arsip peta lama tanpa legenda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satu jarak lapangan tetap $D$, berlaku $d_1 n_1 = d_2 n_2$ sehingga $n_2 = n_1 (d_1 / d_2)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur satu ruas jalan yang sama pada kedua peta ($d_1$ dan $d_2$), lalu hitung $n_2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak dua jembatan adalah $6$ cm pada peta $1:50.000$ dan $10$ cm pada peta tak berskala; maka $n_2 = 50.000 \times (6/10) = 30.000$ (skala $1:30.000$). Latihan: hitung jika jarak di peta kedua $4$ cm [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidakpastian pembacaan penggaris dibahas di Buku 05 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 sebelum skala model 3D Bab 5 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio $d_2/d_1$ sehingga menghasilkan skala peta terbalik [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Skala Model Tiga Dimensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas hukum kuadrat-kubik saat objek tiga dimensi diperbesar atau diperkecil secara geometris [S2].</p>
  <details>
  <summary><h3>A. Hukum skala panjang, luas permukaan, dan volume</h3></summary>
  <p><strong>Catatan:</strong> Tiga pangkat berbeda ($k$, $k^2$, $k^3$) saat dimensi linear diubah faktor $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas dan volume prototipe langsung dari ukuran maket [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala panjang $k$</li>
    <li>Skala luas permukaan $k^2$</li>
    <li>Skala volume dan massa (kerapatan sama) $k^3$</li>
    <li>Hukum kuadrat-kubik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua bangun sebangun dengan rasio linear $k = L_2/L_1$, berlaku $A_2/A_1 = k^2$ dan $V_2/V_1 = k^3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $k$ dari satu pasang rusuk seletak, kuadratkan untuk luas, dan pangkat tigakan untuk volume/massa homogen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Maket gedung berskala $1:50$ ($k=50$): tinggi $0{,}8$ m berarti asli $40$ m; luas kaca $0{,}2\,\text{m}^2$ berarti asli $0{,}2 \times 2500 = 500\,\text{m}^2$; volume beton model $0{,}01\,\text{m}^3$ berarti asli $0{,}01 \times 125.000 = 1.250\,\text{m}^3$. Latihan: ulangi untuk skala $1:20$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian gaya hidrodinamika/aerodinamika dengan bilangan Reynolds dibahas pada Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4B ke ruang tiga dimensi [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan volume maket dengan $50$ atau $50^2$ alih-alih $50^3$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Massa model dan perbandingan kerapatan material</h3></summary>
  <p><strong>Catatan:</strong> Menghitung massa benda asli bila bahan maket berbeda dari bahan sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan faktor volume $k^3$ dengan rasio massa jenis $\rho_2/\rho_1$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $m = \rho V$</li>
    <li>Rasio massa $m_2/m_1 = (\rho_2/\rho_1) k^3$</li>
    <li>Contoh maket kayu vs patung perunggu</li>
    <li>Estimasi beban angkut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua benda sebangun berkerapatan $\rho_1$ dan $\rho_2$, berlaku $m_2 = m_1 (\rho_2/\rho_1) k^3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan massa model dengan rasio kerapatan material lalu dengan $k^3$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Model patung skala $1:10$ dari gips ($\rho=1.200\,\text{kg/m}^3$) bermassa $2$ kg; jika dicor perunggu ($\rho=8.400\,\text{kg/m}^3$), massa asli $= 2 \times (8400/1200) \times 10^3 = 14.000$ kg. Latihan: hitung jika memakai aluminium ($2.700\,\text{kg/m}^3$) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur berongga tidak memakai $k^3$ penuh melainkan tebal dinding terpisah [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan kasus maket jembatan Bab 14 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan rasio massa jenis saat bahan model berbeda dengan bahan asli [S2].</p>
  </details>
  <details>
  <summary><h3>C. Rasio luas permukaan terhadap volume ($A/V$)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa objek kecil memiliki rasio permukaan terhadap isi jauh lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan rasio $A/V \propto 1/L$ pada penskalaan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $(A_2/V_2)/(A_1/V_1) = 1/k$</li>
    <li>Implikasi pendinginan dan laju penguapan</li>
    <li>Aplikasi kemasan dan pendingin</li>
    <li>Batas ukuran struktur biologis sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas permukaan terhadap volume berskala terbalik terhadap panjang: $(A/V) \propto L^{-1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi rasio $A/V$ benda awal dengan faktor perbesaran linear $k$ untuk mendapatkan rasio baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kubus rusuk $2$ cm memiliki $A=24$, $V=8$, $A/V=3\,\text{cm}^{-1}$. Diperbesar $k=5$ menjadi rusuk $10$ cm, $A/V$ turun menjadi $3/5 = 0{,}6\,\text{cm}^{-1}$. Latihan: cek langsung dari $600/1000$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Perpindahan panas konvektif terperinci berada di bidang Teknik Mesin/Fisika [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Contoh menarik gabungan Bab 2 dan Bab 5 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar ukuran selalu memperbesar rasio luas permukaan per satuan isi [S2].</p>
  </details>
  <details>
  <summary><h3>D. Kebutuhan cat dan pelapis untuk model berskala</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume cat (sebanding luas $k^2$) bukan volume benda ($k^3$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan besaran berbasis luas dari besaran berbasis volume [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cat pelapis tipis mengikuti luas $k^2$</li>
    <li>Pengecoran padat mengikuti volume $k^3$</li>
    <li>Perhitungan jumlah kaleng cat asli</li>
    <li>Batas tebal lapisan konstan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume cat tipis dengan tebal konstan $t$ memenuhi $V_{\text{cat}} = t \cdot A \propto k^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor $k^2$ (bukan $k^3$) ketika menghitung kebutuhan cat, plester, atau kaca pembungkus tipis [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Maket tangki skala $1:10$ butuh $0{,}15$ liter cat; tangki asli dengan tebal cat sama butuh $0{,}15 \times 10^2 = 15$ liter (bukan $150$ liter). Latihan: hitung isi cairan tangki bila model berisi $2$ liter [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penyusutan cat atau faktor tumpah saat penyemprotan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 5A menuju Bab 14 (maket jembatan) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $k^3$ untuk menghitung kebutuhan cat lapisan tipis [S1].</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan skala geometris murni pada kekuatan struktur</h3></summary>
  <p><strong>Catatan:</strong> Mengapa jembatan yang diperbesar $10\times$ tidak otomatis $10\times$ lebih kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan skala beban berat sendiri ($k^3$) terhadap kekuatan penampang ($k^2$) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Berat sendiri $\propto k^3$</li>
    <li>Luas penampang penahan beban $\propto k^2$</li>
    <li>Tegangan akibat berat sendiri $\propto k$</li>
    <li>Alasan desain struktur nyata wajib diubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan tekan/tarik akibat berat sendiri memenuhi $\sigma = W/A \propto k^3/k^2 = k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan rasio kenaikan berat vs kekuatan penampang saat ukuran dilipatgandakan $k$ kali [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika model jembatan kayu diperbesar $k=10$ secara identik, beratnya melonjak $1.000\times$ sementara luas penampang tiang hanya naik $100\times$, sehingga tegangan bertambah $10\times$. Latihan: cek dampak $k=4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis lentur balok dan faktor keamanan teknik sipil berada pada Bidang 10 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung langsung menuju analisis dimensi penuh di Buku 04 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira model maket yang kokoh otomatis tetap kokoh saat seluruh ukurannya dikalikan sepuluh [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kesamaan Bentuk Bangun Datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini merinci syarat kesebangunan dua dimensi beserta perbandingan keliling, diagonal, dan luas [S1].</p>
  <details>
  <summary><h3>A. Syarat kesebangunan dua bangun datar</h3></summary>
  <p><strong>Catatan:</strong> Sudut bersesuaian sama besar dan rasio sisi bersesuaian tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji dua poligon datar sebangun lewat sudut dan rasio sisi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut seletak kongruen</li>
    <li>Rasio sisi $s_2/s_1=k$ seragam</li>
    <li>Pengecekan non-sebangun pada persegi panjang</li>
    <li>Notasi $\sim$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua poligon sebangun bila seluruh sudut seletak sama dan $s_{i,2}/s_{i,1} = k$ untuk setiap sisi [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio tiap pasangan sisi seletak lalu verifikasi semua rasio identik dan sudut sama [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persegi panjang $4\times 6$ dan $6\times 9$ sebangun ($k=1{,}5$); $4\times 6$ dan $6\times 8$ tidak sebangun ($1{,}5 \ne 1{,}33$). Latihan: uji $5\times 12$ vs $7{,}5\times 18$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema kongruensi penuh dibahas di cabang Geometri [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar Bab 6B–E dan Bab 7 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kesebangunan hanya dari salah satu pasangan sisi atau hanya kesamaan sudut pada segi empat [S1].</p>
  </details>
  <details>
  <summary><h3>B. Rasio keliling dan unsur garis seletak</h3></summary>
  <p><strong>Catatan:</strong> Semua panjang garis (keliling, tinggi, diagonal) berskala $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keliling dan tinggi bangun sebangun dengan rasio linear $k$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keliling $K_2 = k K_1$</li>
    <li>Tinggi dan garis berat</li>
    <li>Diagonal persegi panjang</li>
    <li>Jari-jari lingkaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap panjang satu dimensi $L$ memenuhi $L_2 / L_1 = k$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan keliling atau diagonal awal langsung dengan faktor $k$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Segitiga berskala $k=2{,}5$ dengan keliling $18$ cm memiliki keliling baru $45$ cm. Latihan: cari tinggi segitiga awal jika tinggi baru $20$ cm [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup keliling elips umum [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengkuadratkan $k$ saat menghitung keliling [S1].</p>
  </details>
  <details>
  <summary><h3>C. Rasio luas bangun datar sebangun</h3></summary>
  <p><strong>Catatan:</strong> Luas berskala $k^2$ untuk segitiga, segi empat, maupun lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $A_2 = k^2 A_1$ secara tepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti pada segitiga $\frac{1}{2}(ka)(kt)$</li>
    <li>Lingkaran $A \propto r^2$</li>
    <li>Mencari $k = \sqrt{A_2/A_1}$</li>
    <li>Aplikasi penampang pipa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bangun datar sebangun dengan faktor linear $k$, berlaku $A_2 / A_1 = k^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $k$ dari sisi, kuadratkan, lalu kalikan ke luas awal (atau akarkan rasio luas untuk mencari $k$) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lingkaran berjari-jari $3$ cm dan $9$ cm ($k=3$) berasio luas $9:1$. Latihan: jika luas baru $4\times$ luas awal, berapa rasio kelilingnya [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi luas lengkung non-sebangun ada di Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio $k$ bukan $k^2$ untuk membandingkan dua luas lingkaran [S1].</p>
  </details>
  <details>
  <summary><h3>D. Kesebangunan segitiga siku-siku dan garis tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tinggi atau jarak tak langsung memakai dua segitiga sebangun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rasio sisi segitiga sebangun pada pengukuran bayangan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji AA (dua sudut sama)</li>
    <li>Perbandingan sisi tegak dan alas</li>
    <li>Pengukuran tinggi tiang dari bayangan</li>
    <li>Penempatan garis sejajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\triangle ABC \sim \triangle DEF$, maka $AB/DE = BC/EF = AC/DF$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan sisi di hadapan sudut sama lalu selesaikan dengan perkalian silang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tongkat $2$ m memberi bayangan $1{,}5$ m; tiang berbayangan $9$ m memiliki tinggi $2 \times (9/1{,}5) = 12$ m. Latihan: hitung bayangan menara $20$ m [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Trigonometri sudut elevasi berada di cabang Trigonometri [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi lapangan Bab 6A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasangkan sisi miring dengan sisi tegak saat membentuk rasio [S3].</p>
  </details>
  <details>
  <summary><h3>E. Menaksir rasio skala dari luas foto udara</h3></summary>
  <p><strong>Catatan:</strong> Menarik kembali faktor panjang $k$ dari perbandingan luas dua bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k = \sqrt{A_2/A_1}$ tanpa kehilangan satuan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $k = \sqrt{A_2/A_1}$</li>
    <li>Penyetaraan satuan luas dulu</li>
    <li>Validasi dengan satu panjang referensi</li>
    <li>Aplikasi citra satelit sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio panjang linear sama dengan akar kuadrat rasio luas: $k = \sqrt{A_2/A_1}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan satuan kedua luas, bagi, lalu tarik akar kuadratnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kolam $200\,\text{m}^2$ tampak $2\,\text{cm}^2$ pada citra: $A_2/A_1 = 2/(200\times 10^4) = 10^{-6}$, sehingga $k = 10^{-3}$ (skala $1:1.000$). Latihan: uji bila luas tampak $8\,\text{cm}^2$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Ortorektifikasi kemiringan foto udara di luar buku ini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju Bab 7 (bangun ruang) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyetarakan $\text{m}^2$ ke $\text{cm}^2$ sebelum menarik akar [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kesamaan Bentuk Bangun Ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan faktor $k$, $k^2$, dan $k^3$ pada prisma, silinder, kerucut, dan bola sebangun [S2].</p>
  <details>
  <summary><h3>A. Syarat kesebangunan bangun ruang</h3></summary>
  <p><strong>Catatan:</strong> Seluruh ukuran panjang seletak harus memiliki rasio $k$ sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi apakah dua silinder atau balok sebangun [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio panjang-lebar-tinggi sama</li>
    <li>Rasio jari-jari dan tinggi silinder sama</li>
    <li>Silinder tidak sebangun bila hanya $r$ berubah</li>
    <li>Hubungan sudut bidang seletak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua bangun ruang sebangun bila seluruh pasangan panjang seletak berasio konstan $k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan seluruh dimensi linear (misal $r_2/r_1$ dan $h_2/h_1$); jika sama maka sebangun [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Silinder $(r=2, h=5)$ dan $(r=6, h=15)$ sebangun ($k=3$); $(r=6, h=10)$ tidak sebangun. Latihan: uji balok $2\times 3\times 4$ vs $5\times 7{,}5\times 10$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri analitik 3D tidak diulas di sini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung Bab 6A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua silinder otomatis sebangun seperti dua bola [S2].</p>
  </details>
  <details>
  <summary><h3>B. Rasio luas permukaan bangun ruang sebangun</h3></summary>
  <p><strong>Catatan:</strong> Luas selimut dan luas total ikut berskala $k^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung luas permukaan baru dari faktor $k^2$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas bola $4\pi r^2$</li>
    <li>Luas total balok/silinder</li>
    <li>Rasio $A_2/A_1 = k^2$</li>
    <li>Perhitungan bahan pembungkus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bangun ruang sebangun, rasio luas permukaan ialah $A_2/A_1 = k^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadratkan rasio linear $k$ lalu kalikan pada luas permukaan awal [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua bola berjari-jari $4$ cm dan $10$ cm ($k=2{,}5$) memiliki rasio luas permukaan $2{,}5^2 = 6{,}25$. Latihan: hitung luas bola kedua jika bola pertama $200\,\text{cm}^2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi luas minimum untuk volume tetap [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan kemasan Bab 9 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $k^3$ untuk menghitung luas selimut silinder [S1].</p>
  </details>
  <details>
  <summary><h3>C. Rasio volume bangun ruang sebangun</h3></summary>
  <p><strong>Catatan:</strong> Volume dan kapasitas isi ikut berskala $k^3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $V_2 = k^3 V_1$ untuk berbagai wadah sebangun [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume bola $\frac{4}{3}\pi r^3$</li>
    <li>Volume kerucut/silinder</li>
    <li>Mencari $k = \sqrt[3]{V_2/V_1}$</li>
    <li>Aplikasi tangki dan botol</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bangun ruang sebangun, rasio volume memenuhi $V_2/V_1 = k^3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $k^3$ dari rasio linear atau tarik akar pangkat tiga dari rasio volume [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Botol sebangun dengan tinggi $1{,}5\times$ lebih besar memiliki volume $1{,}5^3 = 3{,}375\times$ (dari $400$ ml menjadi $1.350$ ml). Latihan: cari rasio tinggi jika volume menjadi $8\times$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran fluida dalam wadah ada pada Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar kasus tangki dan skala Bab 14 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira botol dua kali lebih tinggi hanya menampung dua kali lebih banyak air [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menarik rasio panjang dari perbandingan volume</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan akar pangkat tiga $\sqrt[3]{V_2/V_1}$ untuk desain ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tinggi baru wadah saat kapasitas target ditetapkan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $k = \sqrt[3]{V_2/V_1}$</li>
    <li>Hitung dimensi baru $L_2 = k L_1$</li>
    <li>Perubahan luas bahan $k^2 = (V_2/V_1)^{2/3}$</li>
    <li>Contoh kemasan minuman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio linear ditentukan sebagai $k = (V_2/V_1)^{1/3}$ dan rasio luas sebagai $(V_2/V_1)^{2/3}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi volume target dengan volume awal, ambil akar pangkat tiga, lalu kalikan ke tiap dimensi awal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menaikkan volume kotak sebangun dari $1$ L ke $8$ L, maka $k=\sqrt[3]{8}=2$ sehingga tiap sisi cukup dikalikan $2$, sementara luas bahan menjadi $4\times$. Latihan: hitung untuk kenaikan volume $27\times$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ketebalan karton lipat/lem [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 6E ke tiga dimensi [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil akar kuadrat dari rasio volume alih-alih akar pangkat tiga [S3].</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan 1D, 2D, dan 3D</h3></summary>
  <p><strong>Catatan:</strong> Satu tabel acuan $k^1, k^2, k^3$ untuk seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih pangkat tepat secara otomatis berdasarkan dimensi besaran [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panjang/jarak/keliling: $k^1$</li>
    <li>Luas/cat/kaca: $k^2$</li>
    <li>Volume/isi/massa homogen: $k^3$</li>
    <li>Pengingat periksa satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Besaran berdimensi panjang $d$ ($d\in\{1,2,3\}$) berskala sebesar $k^d$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dimensi besaran yang ditanyakan sebelum menaikkan $k$ ke pangkatnya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $k=2$: panjang $2\times$, luas $4\times$, volume $8\times$. Untuk $k=0{,}5$: panjang $0{,}5\times$, luas $0{,}25\times$, volume $0{,}125\times$. Latihan: buat baris untuk $k=3$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Besaran tak berdimensi dan grup $\Pi$ dibahas pada Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 5–7 sebelum masuk ke Bab 8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pangkat $k^2$ dan $k^3$ saat menghitung dua besaran sekaligus [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perbesaran dan Pengecilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi dilatasi dengan faktor skala $k > 1$ dan $0 < k < 1$ serta perubahan persentasenya [S1].</p>
  <details>
  <summary><h3>A. Faktor perbesaran ($k>1$) dan pengecilan ($0<k<1$)</h3></summary>
  <p><strong>Catatan:</strong> Notasi pengali dan kebalikan pengembalian ke ukuran awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perbesaran dari pengecilan beserta faktor kebalikannya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbesaran $k>1$</li>
    <li>Pengecilan $0<k<1$</li>
    <li>Faktor pembalik $1/k$</li>
    <li>Skala nol tidak sah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dilatasi dengan faktor $k>0$ memetakan panjang $L$ menjadi $kL$; pembaliknya memakai faktor $1/k$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kembali dari ukuran hasil ke ukuran semula, bagi dengan $k$ (kalikan $1/k$) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diperbesar $125\%$ ($k=1{,}25$), untuk kembali ke awal kalikan $1/1{,}25 = 0{,}80$ ($80\%$), bukan $75\%$. Latihan: cari faktor pembalik untuk pengecilan $40\%$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Dilatasi negatif/rotasi dibahas di Geometri Transformasi [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membalik +25% cukup dengan -25% [S1].</p>
  </details>
  <details>
  <summary><h3>B. Komposisi dua tahap perbesaran berturutan</h3></summary>
  <p><strong>Catatan:</strong> Perkalian faktor $k_{\text{total}} = k_1 k_2$ pada dua proses berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala gabungan dari dua kali perbesaran/pengecilan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komposisi $k_{\text{total}} = k_1 \cdot k_2$</li>
    <li>Sifat komutatif $k_1 k_2 = k_2 k_1$</li>
    <li>Perbedaan dari penjumlahan persen</li>
    <li>Contoh cetak ulang dua tahap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua dilatasi berturutan berfaktor $k_1$ dan $k_2$ setara satu dilatasi berfaktor $k = k_1 k_2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah setiap persentase tahap menjadi faktor desimal, lalu kalikan seluruhnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diperbesar $120\%$ ($1{,}2$) lalu diperkecil $80\%$ ($0{,}8$) memberi $k = 0{,}96$ ($96\%$ dari awal). Latihan: uji bila diperbesar $150\%$ lalu $120\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup transformasi non-seragam (anisotropik) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan Bab 1E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $+20\%$ dan $-20\%$ sebagai kembali tepat $100\%$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Perubahan persentase luas akibat perubahan panjang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persen kenaikan luas dari persen kenaikan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $(1+p)^2 - 1$ untuk menghitung perubahan luas [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $(1+p)^2 - 1 = 2p + p^2$</li>
    <li>Contoh kenaikan panjang 10% memberi luas +21%</li>
    <li>Contoh penurunan panjang 10% memberi luas -19%</li>
    <li>Perbandingan terhadap pendekatan $2p$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika panjang berubah relatif $p$, perubahan relatif luas ialah $(1+p)^2 - 1 = 2p + p^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $(1+p)^2$, kurangi $1$, lalu kalikan $100\%$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Panjang foto naik $20\%$ ($p=0{,}2$), luas foto naik $(1{,}2)^2 - 1 = 44\%$. Latihan: hitung penurunan luas jika sisi turun $30\%$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi diferensial untuk $p \ll 1$ ditinjau di Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6C ke persentase bisnis [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sisi naik $20\%$ menaikkan luas hanya $40\%$ [S1].</p>
  </details>
  <details>
  <summary><h3>D. Perubahan persentase volume akibat perubahan panjang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efek $(1+p)^3 - 1$ saat ukuran 3D diubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan volume akibat perubahan kecil panjang [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $(1+p)^3 - 1$</li>
    <li>Kenaikan panjang 10% memberi volume +33,1%</li>
    <li>Penurunan panjang 10% memberi volume -27,1%</li>
    <li>Aplikasi ukuran kemasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika panjang berubah relatif $p$, perubahan relatif volume adalah $(1+p)^3 - 1$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan $1$ ke $p$, pangkat tigakan, kurangkan $1$, lalu ubah ke persen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jari-jari tangki naik $10\%$ secara sebangun menaikkan isi $1{,}1^3 - 1 = 33{,}1\%$. Latihan: hitung penurunan volume jika jari-jari turun $20\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan perubahan rasio tinggi-diameter [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 8C ke 3D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sisi naik $10\%$ hanya menambah volume $30\%$ [S3].</p>
  </details>
  <details>
  <summary><h3>E. Pembagian layar dan pencetakan proporsional (*aspect ratio*)</h3></summary>
  <p><strong>Catatan:</strong> Menjaga proporsi lebar:tinggi gambar agar tidak gepeng.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi baru dengan rasio aspek terkunci [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio aspek $W/H = W'/H'$</li>
    <li>Pencegahan distorsi gambar</li>
    <li>Pencocokan foto $16:9$ ke frame $4:3$</li>
    <li>Perhitungan ruang potong (*crop*)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar tidak terdistorsi, dimensi baru harus memenuhi $W'/H' = W/H$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan salah satu sisi target ($W'$ atau $H'$), lalu hitung sisi pasangannya via perkalian silang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambar $1920 \times 1080$ ($16:9$) diubah lebarnya menjadi $1280$ piksel; tinggi wajib $1280 \times 9/16 = 720$ piksel. Latihan: cari lebar bila tinggi menjadi $540$ piksel [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma interpolasi piksel gambar di luar buku ini [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju campuran Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah lebar ke $1280$ tetapi membiarkan tinggi $1080$ sehingga gambar terlihat kurus [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Proporsi pada Resep dan Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan rasio bagian dan perbandingan senilai pada penyesuaian resep, larutan, dan paduan [S1].</p>
  <details>
  <summary><h3>A. Penyesuaian skala resep dari porsi awal ke porsi target</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan setiap bahan dengan faktor $k = N_{\text{target}} / N_{\text{awal}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan seluruh takaran bahan secara seragam [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor skala $k = N_2/N_1$</li>
    <li>Konsistensi seluruh bahan padat dan cair</li>
    <li>Pembulatan takaran praktis</li>
    <li>Uji total berat adonan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap bahan $m_i$, takaran baru adalah $m_i' = (N_2/N_1) m_i$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor $k$ sekali di awal lalu kalikan ke semua baris daftar bahan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Resep 4 porsi memakai $300$ g tepung dan $180$ ml susu; untuk 10 porsi ($k=2{,}5$), perlu $750$ g tepung dan $450$ ml susu. Latihan: hitung untuk 6 porsi [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Waktu panggang tidak berskala linear dengan jumlah porsi [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 1E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan jumlah tepung tetapi lupa menyesuaikan garam atau cairan [S1].</p>
  </details>
  <details>
  <summary><h3>B. Pembagian jumlah total menurut rasio $a:b:c$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung bagian masing-masing dari total tetap $T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membagi besaran total secara adil menurut rasio [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Total bagian $S = a+b+c$</li>
    <li>Nilai bagian ke-$i$: $(a_i/S) T$</li>
    <li>Pemeriksaan jumlah kembali tepat $T$</li>
    <li>Aplikasi adukan semen-pasir-kerikil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $T$ dibagi dengan rasio $a:b:c$, masing-masing porsi adalah $\frac{a}{S}T, \frac{b}{S}T, \frac{c}{S}T$ dengan $S=a+b+c$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan angka rasio, hitung satu satuan bagian $T/S$, lalu kalikan ke tiap komponen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Adukan beton $1:2:3$ total $120$ kg ($S=6$, satu bagian $20$ kg): semen $20$ kg, pasir $40$ kg, kerikil $60$ kg. Latihan: bagi $150$ kg dengan rasio $1:2:2$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Reaksi kimia stoikiometri dibahas pada Bidang Kimia [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi campuran Bab 9C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi total $120$ kg langsung dengan masing-masing angka rasio bukan dengan jumlahnya $6$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Mencampur dua larutan berbeda konsentrasi</h3></summary>
  <p><strong>Catatan:</strong> Keseimbangan zat terlarut $C_1 V_1 + C_2 V_2 = C_f (V_1 + V_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konsentrasi akhir campuran dua larutan homogen [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kekekalan volume (pendekatan encer)</li>
    <li>Kekekalan massa zat terlarut</li>
    <li>Konsentrasi akhir sebagai rata-rata tertimbang</li>
    <li>Batas $C_1 \le C_f \le C_2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsentrasi akhir memenuhi $C_f = \frac{C_1 V_1 + C_2 V_2}{V_1 + V_2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan konsentrasi dengan volume tiap komponen, jumlahkan, lalu bagi total volume [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Campur $2$ L larutan $10\%$ dengan $3$ L larutan $25\%$: $C_f = (20+75)/5 = 19\%$. Latihan: cari $C_f$ bila volume pertama $4$ L [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kontraksi volume campuran pekat (misal alkohol-air) diabaikan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan rumus pengenceran Bab 9D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan $(10\%+25\%)/2 = 17{,}5\%$ tanpa bobot volume [S1].</p>
  </details>
  <details>
  <summary><h3>D. Pengenceran larutan dengan air murni</h3></summary>
  <p><strong>Catatan:</strong> Kasus khusus $C_2 = 0$ menghasilkan hubungan berbalik nilai $C_1 V_1 = C_2 V_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung volume air tambahan $V_{\text{air}} = V_2 - V_1$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $C_1 V_1 = C_2 V_2$</li>
    <li>Volume akhir $V_2 = C_1 V_1 / C_2$</li>
    <li>Air ditambahkan $= V_2 - V_1$</li>
    <li>Pemeriksaan satuan mL/L</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat menambah pelarut murni ($0\%$), jumlah zat terlarut tetap: $C_1 V_1 = C_2 V_2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung volume akhir $V_2$, lalu kurangkan dengan volume awal $V_1$ untuk mengetahui air yang ditambah [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mengencerkan $500$ mL larutan $40\%$ menjadi $10\%$: $V_2 = 40\times 500/10 = 2.000$ mL, sehingga air ditambah $1.500$ mL. Latihan: cari air tambahan untuk target $20\%$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Keselamatan pengenceran asam kuat dibahas pada Bidang Kimia [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Koneksi Bab 2 (berbalik nilai) dengan Bab 9C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan $2.000$ mL air alih-alih $1.500$ mL sehingga konsentrasi menjadi $8\%$ [S3].</p>
  </details>
  <details>
  <summary><h3>E. Menyelesaikan proporsi bahan saat satu bahan terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah produk maksimum yang dibatasi stok paling sedikit (*limiting ingredient*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari faktor skala maksimum $k_{\max} = \min_i (S_i / r_i)$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio ketersediaan stok terhadap resep</li>
    <li>Pemilihan rasio terkecil</li>
    <li>Perhitungan sisa bahan lain</li>
    <li>Kewaspadaan terhadap stok habis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas maksimum ditetapkan oleh $k_{\max} = \min_i (S_i / r_i)$ dengan $S_i$ stok dan $r_i$ takaran resep [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi stok tiap bahan dengan takarannya, pilih nilai paling kecil, lalu kalikan ke semua bahan lain [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Resep butuh $2$ telur dan $300$ g tepung; stok ada $10$ telur (faktor $5$) dan $1.200$ g tepung (faktor $4$). Faktor pengikat ialah $k_{\max}=4$, menyisakan $2$ telur. Latihan: tambahkan bahan gula $100$ g (stok $350$ g) [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi multi-produk menggunakan program linear berada di Buku 15 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum masuk ke tabel perbandingan Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor rata-rata atau maksimum sehingga salah satu bahan habis sebelum selesai [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Perbandingan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan format tabel uji rasio dan hasil kali untuk membedakan model senilai, berbalik nilai, dan bukan keduanya [S3].</p>
  <details>
  <summary><h3>A. Format tabel uji rasio $y/x$ untuk senilai</h3></summary>
  <p><strong>Catatan:</strong> Menambah kolom kontrol $y_i/x_i$ di samping data pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji proporsi senilai secara cepat lewat satu kolom [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom $x, y, y/x$</li>
    <li>Toleransi selisih ukur kecil</li>
    <li>Identifikasi baris pencilan</li>
    <li>Kesimpulan tegas terima/tolak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model senilai diterima bila seluruh entri kolom $k_i = y_i/x_i$ konstan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $y_i/x_i$ tiap baris; bila berubah sistematis, pindah ke uji berbalik nilai atau linear [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan $(2,10), (5,25), (8,40)$ menghasilkan rasio $5, 5, 5$ (sah senilai). Latihan: uji $(3,12), (6,24), (9,39)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji varians statistik berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan Bab 1A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung dua baris pertama tanpa mengecek baris akhir [S3].</p>
  </details>
  <details>
  <summary><h3>B. Format tabel uji hasil kali $x \cdot y$ untuk berbalik nilai</h3></summary>
  <p><strong>Catatan:</strong> Kolom kontrol $x_i y_i$ untuk mengonfirmasi hubungan hiperbolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi proporsi berbalik nilai dalam tabel acak [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom $x, y, xy$</li>
    <li>Konsistensi satuan konstanta $k$</li>
    <li>Deteksi penyimpangan pada $x$ besar</li>
    <li>Prediksi baris baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model berbalik nilai diterima bila seluruh entri $k_i = x_i y_i$ konstan [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan tiap baris $x_i$ dengan $y_i$; periksa apakah angkanya stabil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan $(3,20), (4,15), (6,10)$ menghasilkan hasil kali $60, 60, 60$ (sah berbalik nilai). Latihan: prediksi $y$ saat $x=12$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas fisik domain tetap merujuk Bab 2E [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan langsung Bab 10A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan hubungan berbalik nilai hanya karena $y$ turun saat $x$ naik [S1].</p>
  </details>
  <details>
  <summary><h3>C. Uji pangkat $y/x^2$ dan $y/x^3$ pada tabel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hubungan kuadratik dan kubik dari senilai biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan kolom uji $y/x^2$ atau $y/x^3$ saat rasio $y/x$ meningkat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala $y/x$ naik linear: uji $y/x^2$</li>
    <li>Gejala $y/x$ naik kuadratik: uji $y/x^3$</li>
    <li>Pemilihan kolom paling stabil</li>
    <li>Hubungan dengan Bab 3C</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model $y=kx^p$ terkonfirmasi bila kolom $y_i/x_i^p$ bernilai konstan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat $y/x$ tidak konstan namun tumbuh teratur, uji $y/x^2$ lalu $y/x^3$ [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data $(1,5), (2,20), (3,45)$ memberi $y/x = 5, 10, 15$ tetapi $y/x^2 = 5, 5, 5$, sehingga $y=5x^2$. Latihan: uji $(1,3), (2,24), (3,81)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode pencocokan eksponen umum dengan log-log dibahas pada Buku 06 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3C dan Bab 7E [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan garis lurus pada data yang jelas tumbuh kuadratik [S3].</p>
  </details>
  <details>
  <summary><h3>D. Tabel perbandingan tiga skenario skala</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan side-by-side skala 1:10, 1:20, dan 1:50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel keputusan ukuran, luas, dan volume untuk rapat desain [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris dimensi 1D, 2D, 3D</li>
    <li>Kolom variasi skala</li>
    <li>Satuan eksplisit tiap baris</li>
    <li>Perhitungan selisih relatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kolom skala $1:n_j$ menghitung ulang $(L/n_j,\, A/n_j^2,\, V/n_j^3)$ secara simetris [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu kolom untuk objek asli lalu isi tiap kolom skala menurut pangkat dimensinya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang $20\,\text{m}\times 10\,\text{m}$ ($200\,\text{m}^2$): pada $1:50$ berukuran $40\times 20$ cm ($800\,\text{cm}^2$); pada $1:100$ berukuran $20\times 10$ cm ($200\,\text{cm}^2$). Latihan: tambahkan kolom $1:200$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Penggambaran etiket teknis standar dibahas di Bab 16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 7E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah panjang tanpa memperbarui satuan luas di baris kedua [S1].</p>
  </details>
  <details>
  <summary><h3>E. Mengidentifikasi data yang bukan proporsi murni</h3></summary>
  <p><strong>Catatan:</strong> Menolak model proporsi bila kolom uji gagal konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan intersep tetap $c$ atau derau besar dari proporsi murni [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji selisih $\Delta y/\Delta x$</li>
    <li>Deteksi $y=kx+c$</li>
    <li>Toleransi galat ukur 1–2%</li>
    <li>Rekomendasi alih ke Buku 05–06</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika rasio $y/x$, hasil kali $xy$, dan rasio pangkat tidak konstan, model proporsi murni ditolak [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selisih pertama $\Delta y/\Delta x$; bila stabil, gunakan linear berintersep; bila acak, catat perlunya pemodelan data Buku 05–06 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data $(1,8), (2,11), (3,14)$ memiliki $y/x = 8; 5{,}5; 4{,}67$ namun $\Delta y/\Delta x = 3$ konstan, jadi $y=3x+5$. Latihan: klasifikasikan $(2,10), (4,18), (6,30)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji korelasi Pearson berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju daftar jebakan Bab 11 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai rata-rata $y/x$ meski nilainya turun drastis dari $8$ ke $4{,}67$ [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Proporsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lima kesalahan paling sering terjadi dalam soal proporsi dan skala beserta contoh koreksinya [S1].</p>
  <details>
  <summary><h3>A. Menukar perbandingan senilai dan berbalik nilai</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan memakai perkalian silang pada soal pekerja-waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan uji logika arah sebelum menulis persamaan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kalimat: 'jika $x$ naik, apakah $y$ naik atau turun?'</li>
    <li>Dampak terbalik pada waktu pengerjaan</li>
    <li>Perbandingan $x_1 y_1 = x_2 y_2$ vs $y_1/x_1 = y_2/x_2$</li>
    <li>Koreksi cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $y_2 = y_1(x_2/x_1)$ untuk senilai dan $y_2 = y_1(x_1/x_2)$ untuk berbalik nilai [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji kewajaran kalimat sebelum mengalikan angka [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>3 pekerja butuh 8 jam; 6 pekerja butuh $8\times(3/6)=4$ jam, bukan $8\times(6/3)=16$ jam. Latihan: periksa soal kecepatan-waktu [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Batas kapasitas kerja sama seperti Bab 2E [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 1 dan Bab 2 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai perkalian silang tanpa membaca konteks fisik [S1].</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan penjumlahan konstan pada proporsi</h3></summary>
  <p><strong>Catatan:</strong> Menambah $+c$ ke kedua sisi rasio alih-alih mengalikan $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan $(a+c)/(b+c) \ne a/b$ saat $a \ne b$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti aljabar ketidaksetaraan</li>
    <li>Contoh nyata pada resep</li>
    <li>Kapan hanya perkalian yang menjaga rasio</li>
    <li>Koreksi rasio</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $a \ne b$ dan $c \ne 0$, selalu berlaku $\frac{a+c}{b+c} \ne \frac{a}{b}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan rasio hanya dengan mengalikan pembilang dan penyebut oleh faktor yang sama [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rasio $2:5$ jika masing-masing ditambah $3$ menjadi $5:8 \ne 2:5$ ($0{,}625$ vs $0{,}4$). Latihan: uji dengan $c=10$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas rasio pecahan biasa [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Terkait dengan Bab 9A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah 100 g tepung dan 100 ml air ke resep yang tidak berasio 1:1 [S3].</p>
  </details>
  <details>
  <summary><h3>C. Melupakan kuadrat pada luas dan kubik pada volume</h3></summary>
  <p><strong>Catatan:</strong> Memakai faktor skala linear $k$ untuk semua dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membetulkan kesalahan dimensi pangkat pada soal peta/maket [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat $k$ vs $k^2$ di peta</li>
    <li>Galat $k$ vs $k^3$ di maket</li>
    <li>Trik cek satuan $\text{cm}^2$ dan $\text{cm}^3$</li>
    <li>Besaran dampak kesalahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio salah $\frac{k}{k^2} = \frac{1}{k}$ pada luas dan $\frac{1}{k^2}$ pada volume [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan pangkat dimensi tepat di samping setiap satuan sebelum mengalikan $k$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala $1:100$, luas $1\,\text{cm}^2$ bernilai $10.000\,\text{cm}^2 = 1\,\text{m}^2$, bukan $100\,\text{cm}^2$ (meleset $100\times$). Latihan: hitung galat volume $1\,\text{cm}^3$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis dimensi lengkap dibahas pada Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman kritis Bab 4–7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $1\,\text{m} = 100\,\text{cm}$ lalu menganggap $1\,\text{m}^2 = 100\,\text{cm}^2$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Ketidakkonsistenan satuan di kedua ruas proporsi</h3></summary>
  <p><strong>Catatan:</strong> Mencampur gram dan kilogram atau cm dan meter tanpa konversi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi kedua suku ke satuan sama sebelum menyilang [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pasangan satuan pembilang-penyebut</li>
    <li>Konversi dulu baru hitung</li>
    <li>Deteksi jawaban meleset $10^3$ kali</li>
    <li>Label satuan di setiap angka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi $\frac{a}{b} = \frac{c}{d}$ hanya sah bila satuan $(a, c)$ identik dan $(b, d)$ identik [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan di setiap bilangan; bila berbeda awalan (cm vs m), ubah dahulu sebelum perkalian silang [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $2$ m / $500$ cm jangan ditulis $2/500$; ubah menjadi $200/500 = 2/5$. Latihan: sederhanakan rasio $750$ g terhadap $3$ kg [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi satuan gabungan kompleks dibahas pada Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 1–3 Buku 04 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio $3$ jam dibanding $45$ menit sebagai $3:45 = 1:15$ (seharusnya $180:45 = 4:1$) [S3].</p>
  </details>
  <details>
  <summary><h3>E. Ekstrapolasi jauh melampaui data pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Memaksakan model proporsi di luar domain fisik sahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali risiko kesalahan saat menaksir terlalu jauh [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda interpolasi vs ekstrapolasi</li>
    <li>Contoh biaya cetak ribuan vs satuan</li>
    <li>Contoh kapasitas ruang terbatas</li>
    <li>Pencantuman batas validitas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prediksi sah pada rentang pengamatan $[x_{\min}, x_{\max}]$; di luar itu perlu verifikasi ulang [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan titik prediksi terhadap batas data referensi sebelum menyimpulkan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 orang mengecat pintu dalam 2 jam, maka 120 orang tidak mengecat 1 pintu dalam 1 menit. Latihan: beri contoh ekstrapolasi tidak realistis dari peta atau resep [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Validasi eksperimental mendalam dibahas pada Buku 05 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori-jebakan Bab 1–11 menuju latihan Bab 12–18 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil ekstrapolasi ekstrem sebagai fakta pasti tanpa catatan asumsi [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Perbandingan Senilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan lima kelompok latihan berjenjang untuk mengasah kefasihan perbandingan senilai [S1].</p>
  <details>
  <summary><h3>A. Latihan penentuan konstanta $k$ dan prediksi</h3></summary>
  <p><strong>Catatan:</strong> Lima kasus penentuan $k$ dari pasangan data bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k$ dan dua prediksi baru dengan tepat [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data biaya, jarak, dan massa</li>
    <li>Cek satuan $k$</li>
    <li>Dua titik prediksi</li>
    <li>Uji balik rasio</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap soal menggunakan $y = kx$ dengan $k = y_0/x_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $k$ lengkap dengan satuannya lalu evaluasi kedua nilai target [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kabel $12$ m bermassa $4{,}8$ kg memberi $k=0{,}4$ kg/m; maka $25$ m bermassa $10$ kg dan $7{,}2$ kg setara $18$ m. Latihan: selesaikan empat variasi dengan satuan berbeda [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya kasus senilai murni tanpa intersep [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan langsung dari Bab 1A–B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar posisi $x$ dan $y$ saat menghitung kedua prediksi [S1].</p>
  </details>
  <details>
  <summary><h3>B. Latihan membaca proporsi dari grafik</h3></summary>
  <p><strong>Catatan:</strong> Menarik nilai $k$ dan titik baru dari dua titik grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gradien dari $(0,0)$ dan memverifikasi titik ketiga [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek melewati titik asal</li>
    <li>Hitung $k = \Delta y/\Delta x$</li>
    <li>Uji titik segaris</li>
    <li>Identifikasi penyimpangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik $(x,y)$ berada di garis proporsi jika $y/x = k$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $k$ dari titik paling jelas lalu uji titik lainnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Grafik melalui $(0,0)$ dan $(4, 30)$ memberi $k=7{,}5$; titik $(6, 45)$ cocok sedangkan $(8, 55)$ tidak cocok ($55 \ne 60$). Latihan: uji tiga titik pada garis melalui $(0,0)$ dan $(5, 18)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pencocokan garis untuk data berderau ada di Buku 06 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 1C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik $(8, 55)$ cocok hanya karena mendekati $60$ tanpa menghitung [S3].</p>
  </details>
  <details>
  <summary><h3>C. Latihan aturan perkalian silang bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan proporsi dengan pecahan dan desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisolasi variabel tak diketahui tanpa galat hitung [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $a/b = c/d$</li>
    <li>Pecahan dan desimal</li>
    <li>Penyederhanaan sebelum perkalian</li>
    <li>Uji balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $x$ pada $a/b = x/d$ ialah $ad/b$ ($b \ne 0$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sederhanakan rasio lebih dulu agar angka perkalian tetap kecil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $18/45 = x/25$, sederhanakan $18/45 = 2/5$, sehingga $x = 2 \times 25/5 = 10$. Latihan: selesaikan $0{,}75/1{,}2 = 5/x$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan persamaan kuadratik [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan bagi Bab 1D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $2/5$ secara keliru atau salah menggeser koma desimal [S1].</p>
  </details>
  <details>
  <summary><h3>D. Latihan konversi satuan mata uang dan ukuran</h3></summary>
  <p><strong>Catatan:</strong> Penerapan perbandingan senilai pada kurs dan ukuran panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan majemuk dua tahap berurutan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurs tetap dua arah</li>
    <li>Konversi inci-cm-m</li>
    <li>Cek kebalikan kurs</li>
    <li>Pembulatan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi $y = kx$ dengan kebalikan $x = y/k$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis faktor konversi lengkap dengan satuan pencoret (*unit cancellation*) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika 1 inci $= 2{,}54$ cm, maka $15$ inci $= 38{,}1$ cm dan $63{,}5$ cm $= 25$ inci. Latihan: konversi $120$ mil/jam ke km/jam ($1$ mil $= 1{,}609$ km) [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Kurs mata uang mengambang aktual berada di luar buku ini [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar analisis dimensi Bab 3 Buku 04 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua kali dengan faktor yang sama alih-alih membagi saat berbalik arah [S3].</p>
  </details>
  <details>
  <summary><h3>E. Latihan pemisahan senilai murni vs linear berintersep</h3></summary>
  <p><strong>Catatan:</strong> Memilah lima tabel agar tidak salah memakai rumus $y=kx$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan menolak model senilai murni [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $y/x$ vs $\Delta y/\Delta x$</li>
    <li>Identifikasi biaya tetap</li>
    <li>Menulis $y=kx+c$</li>
    <li>Prediksi akurat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $\Delta y/\Delta x = k$ tetapi $y/x$ berubah, modelnya adalah $y=kx+c$ ($c \ne 0$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua kolom uji untuk seluruh baris sebelum memilih rumus [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Paket internet: $1$ GB Rp15.000, $3$ GB Rp35.000, $5$ GB Rp55.000. Selisih $\Delta y/\Delta x = 10.000$/GB, sehingga $y = 10.000x + 5.000$. Latihan: prediksi tarif $8$ GB [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi statistik R-kuadrat berada di Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 1F dan Bab 10E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rasio $15.000$/GB untuk meramal $5$ GB sebagai Rp75.000 [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Perbandingan Berbalik Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan $xy = k$ pada kecepatan, beban kerja, pengisian tangki, dan roda gigi [S3].</p>
  <details>
  <summary><h3>A. Latihan kecepatan, jarak, dan waktu tempuh</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan waktu pada jarak tetap $d = vt$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan skenario waktu tempuh untuk kecepatan bervariasi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta jarak $d = v_1 t_1$</li>
    <li>Perbandingan $t_2 = t_1(v_1/v_2)$</li>
    <li>Konversi jam-menit</li>
    <li>Cek arah fisis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jarak tetap $d$, $v_1 t_1 = v_2 t_2$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak $d$ lalu bagi dengan kecepatan baru (atau gunakan rasio $v_1/v_2$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $48$ km/jam perlu $2{,}5$ jam ($d=120$ km); pada $60$ km/jam perlu $2$ jam. Latihan: cari kecepatan agar tiba dalam $1$ jam $30$ menit [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan kemacetan atau kecepatan berubah [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 2A–B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah $1$ jam $30$ menit menjadi $1{,}5$ jam sebelum membagi [S3].</p>
  </details>
  <details>
  <summary><h3>B. Latihan jumlah pekerja dan lama penyelesaian</h3></summary>
  <p><strong>Catatan:</strong> Model beban total orang-hari konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu selesai saat jumlah pekerja berubah di awal maupun tengah proyek [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban $k = P_1 T_1$ orang-hari</li>
    <li>Perubahan pekerja di tengah jalan</li>
    <li>Sisa pekerjaan sebelum perubahan</li>
    <li>Pembulatan pekerja utuh ke atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa beban setelah $t_0$ hari adalah $S = P_1(T_1 - t_0)$ orang-hari [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangi beban yang sudah selesai terlebih dahulu sebelum membagi dengan jumlah pekerja baru [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Proyek $10$ pekerja selama $18$ hari ($180$ orang-hari). Setelah $6$ hari (sisa $120$ orang-hari), pekerja ditambah menjadi $12$: sisa waktu $120/12 = 10$ hari (total $16$ hari). Latihan: uji jika pekerja berkurang menjadi $8$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum produktivitas marginal menurun tidak dimodelkan [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 2B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi seluruh $180$ orang-hari dengan $12$ tanpa mengurangkan $6$ hari yang sudah berjalan [S1].</p>
  </details>
  <details>
  <summary><h3>C. Latihan kapasitas pengisian oleh banyak pompa</h3></summary>
  <p><strong>Catatan:</strong> Laju pengisian sebanding jumlah pompa, waktu berbalik nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lama pengisian untuk pompa identik maupun beda laju [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju total $R = \sum r_i$</li>
    <li>Waktu $T = V / R$</li>
    <li>Kasus pompa identik $n \cdot r$</li>
    <li>Uji lebih cepat saat pompa bertambah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n$ pompa identik, $T_n = T_1 / n$; untuk pompa berbeda, $1/T = 1/T_A + 1/T_B$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah waktu masing-masing pompa menjadi laju (tangki/jam), jumlahkan, lalu balikkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pompa A mengisi dalam $6$ jam ($1/6$/jam) dan B dalam $3$ jam ($1/3$/jam); bersama-sama laju $= 1/2$/jam sehingga selesai dalam $2$ jam. Latihan: tambah pompa C yang mengisi dalam $6$ jam [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Kerugian gesekan pipa tidak dihitung [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rasio terbalik ke laju gabungan [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $6 + 3 = 9$ jam atau merata-ratakan $4{,}5$ jam untuk dua pompa bersama [S3].</p>
  </details>
  <details>
  <summary><h3>D. Latihan perbandingan jumlah gigi dan putaran roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Jumlah putaran per menit (RPM) berbalik nilai dengan jumlah gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan sudut keluaran sistem dua roda gigi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum $N_1 Z_1 = N_2 Z_2$</li>
    <li>Rasio reduksi $Z_2/Z_1$</li>
    <li>Arah putaran berlawanan</li>
    <li>Contoh transmisi sederhana</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua roda gigi bertautan berlaku $N_1 Z_1 = N_2 Z_2$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung hasil kali gigi dan RPM roda penggerak lalu bagi dengan jumlah gigi roda digerakkan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roda A ($20$ gigi, $600$ RPM) memutar roda B ($50$ gigi); kecepatan B adalah $600 \times 20 / 50 = 240$ RPM. Latihan: hitung jika ditambah roda C ($40$ gigi) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Torsi dan efisiensi gesekan gigi dibahas di Bidang Teknik Mesin [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Contoh mekanis nyata Bab 2A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat roda lebih besar berputar lebih cepat dari roda kecil [S2].</p>
  </details>
  <details>
  <summary><h3>E. Latihan verifikasi persentase asimetris dan batas fisik</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan hitungan persen terbalik dengan uji domain wajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi salah kaprah persen terbalik secara numerik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji +25% vs -20%</li>
    <li>Uji +100% vs -50%</li>
    <li>Identifikasi batas fisik</li>
    <li>Ringkasan jawaban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan relatif $x$ sebesar $r$ menghasilkan perubahan relatif $y$ sebesar $-r/(1+r)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $r$ desimal ke faktor $1/(1+r)$ lalu beri komentar batas keberlakuan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika produktivitas tiap pekerja naik $25\%$, lama kerja turun menjadi $1/1{,}25 = 80\%$ (turun $20\%$). Latihan: uji bila arus dana naik $60\%$ untuk beban tetap [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk model ideal $xy=k$ [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 menuju kasus maket Bab 14 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kenaikan $+60\%$ menurunkan waktu sebesar $-60\%$ [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal Cerita Maket Jembatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan satu rangkaian kasus utuh pemodelan maket jembatan berskala $1:40$ [S2].</p>
  <details>
  <summary><h3>A. Konversi dimensi bentang, lebar, dan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan skala panjang $1:40$ ke seluruh bagian struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran lapangan seluruh elemen rangka [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentang utama, lebar jalan, tinggi pilon</li>
    <li>Konversi cm model ke m asli</li>
    <li>Uji kesebangunan tiga arah</li>
    <li>Tabel ukuran ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap panjang asli ialah $L_{\text{asli}} = 40 \cdot L_{\text{model}}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan seluruh panjang model dalam cm dengan $40$ lalu bagi $100$ menjadi meter [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bentang model $150$ cm berarti $60$ m; lebar $25$ cm berarti $10$ m; tinggi pilon $45$ cm berarti $18$ m. Latihan: hitung panjang kabel miring model bila di lapangan $30$ m [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung lendutan elastis kabel [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5A pada satu studi kasus [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah cm ke meter setelah mengalikan $40$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menghitung luas permukaan lantai jembatan untuk pelapisan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktor $k^2 = 1.600$ untuk aspal/cat jembatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan luas bidang jalan dan kebutuhan cat pelindung [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas model $\text{cm}^2$ ke $\text{m}^2$</li>
    <li>Faktor $k^2 = 40^2 = 1.600$</li>
    <li>Volume cat dari daya sebar $\text{m}^2/\text{L}$</li>
    <li>Uji silang lewat $L_{\text{asli}} \times W_{\text{asli}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas asli adalah $A_{\text{asli}} = k^2 A_{\text{model}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan luas model dengan $1.600$ lalu bagi dengan daya sebar cat (misal $8\,\text{m}^2$/L) [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lantai model $150\times 25 = 3.750\,\text{cm}^2 = 0{,}375\,\text{m}^2$; luas asli $= 0{,}375 \times 1.600 = 600\,\text{m}^2$ (sama dengan $60\times 10$). Cat (daya sebar $8\,\text{m}^2$/L) perlu $75$ L. Latihan: hitung ulang jika model berskala $1:50$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor kehilangan cat akibat angin di luar bab ini [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5D ke studi kasus [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan luas lantai model dengan $40$ bukan $1.600$ [S1].</p>
  </details>
  <details>
  <summary><h3>C. Menghitung volume beton pilon dan massa struktur</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan faktor $k^3 = 64.000$ beserta rasio massa jenis material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengestimasi volume beton dan massa asli dari maket [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume beton pilon $k^3 = 64.000$</li>
    <li>Konversi $\text{cm}^3$ ke $\text{m}^3$</li>
    <li>Koreksi kerapatan beton/balsa</li>
    <li>Evaluasi total berat sendiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa asli memenuhi $m_{\text{asli}} = m_{\text{model}}(\rho_{\text{beton}}/\rho_{\text{model}}) k^3$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah volume model ke $\text{m}^3$, kalikan $64.000$, lalu kalikan massa jenis beton ($2.400\,\text{kg/m}^3$) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu pilon model bervolume $500\,\text{cm}^3 = 5\times 10^{-4}\,\text{m}^3$ setara $5\times 10^{-4} \times 64.000 = 32\,\text{m}^3$ beton ($76{,}8$ ton). Latihan: hitung massa dua pilon [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tulangan baja tidak dimodelkan terpisah di sini [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penuh Bab 5B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira volume beton hanya $1.600\times$ volume model [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menilai perbandingan berat sendiri terhadap luas penampang kaki</h3></summary>
  <p><strong>Catatan:</strong> Demonstrasi mengapa beban meningkat lebih cepat dari penampang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lonjakan tegangan relatif sebesar $k = 40\times$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio berat $40^3 = 64.000$</li>
    <li>Rasio luas penampang $40^2 = 1.600$</li>
    <li>Rasio tegangan $64.000/1.600 = 40$</li>
    <li>Kesimpulan rekayasa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan berat sendiri memenuhi $\sigma_{\text{asli}} / \sigma_{\text{model}} = (\rho_2/\rho_1) k$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan faktor beban terhadap faktor penampang dan nyatakan hasilnya sebagai faktor penguatan material yang diperlukan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meski bahan sama, tegangan di kaki pilon asli menjadi $40\times$ tegangan maket. Latihan: hitung tambahan rasio tegangan akibat beda kerapatan beton vs kayu balsa ($\rho=160\,\text{kg/m}^3$) [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Desain struktur beton bertulang berada di Bidang Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung Bab 5E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan jembatan asli aman semata karena maket kayu balsa tidak patah saat diuji [S2].</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan laporan teknis maket jembatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh hasil perhitungan skala ke satu tabel audit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar ringkasan bersatuan lengkap untuk presentasi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel 1D, 2D, 3D terintegrasi</li>
    <li>Catatan asumsi homogenitas</li>
    <li>Peringatan keterbatasan skala geometris</li>
    <li>Rekomendasi uji fisik lanjut</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan mencakup identitas skala $1:n$, tabel faktor $(n, n^2, n^3)$, dan batasan model [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga kelompok baris (Panjang, Luas, Volume/Massa) lalu sertakan uji silang volume dari dimensi asli [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rangkuman skala $1:40$: bentang $60$ m, luas lantai $600\,\text{m}^2$, volume satu pilon $32\,\text{m}^3$ ($76{,}8$ ton), dan faktor tegangan berat $40\times$. Latihan: lengkapi tabel bila skala diubah ke $1:25$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian pengujian terowongan angin masuk ke Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kasus maket menuju penaksiran galat Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan tabel angka tanpa mencantumkan satuan maupun peringatan keterbatasan skala [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir Hasil Skala</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan estimasi cepat (*order-of-magnitude*) dan perhitungan batas galat pada skala [S3].</p>
  <details>
  <summary><h3>A. Taksiran kasar orde besar sebelum menghitung rinci</h3></summary>
  <p><strong>Catatan:</strong> Membulatkan $k$ ke bilangan mudah ($10, 20, 50, 100$) untuk cek kewajaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kesalahan desimal dengan taksiran mental [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan $k$ ke angka ramah</li>
    <li>Cek jumlah digit nol di $k^2$ dan $k^3$</li>
    <li>Pagar cepat hasil</li>
    <li>Pencegahan salah orde $10\times$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $k \a\approx 10^m$, maka $k^2 \a\approx 10^{2m}$ dan $k^3 \a\approx 10^{3m}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan taksiran mental lebih dulu sebelum menyentuh kalkulator agar salah pencet segera terlihat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala $1:48$, bulatkan $k \a\approx 50$: $k^2 \a\approx 2.500$, $k^3 \a\approx 125.000$. Nilai eksak $48^3 = 110.592$ masih dekat dengan $125.000$. Latihan: taksir $21^3$ dan $19^2$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan hitungan presisi untuk dokumen kontrak [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Kebiasaan kendali mutu seluruh buku [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka $11.059$ untuk $48^3$ tanpa menyadari kurang satu digit nol [S3].</p>
  </details>
  <details>
  <summary><h3>B. Menghitung perambatan galat ukur pada luas</h3></summary>
  <p><strong>Catatan:</strong> Dampak kesalahan kecil $\delta$ saat mengukur panjang model terhadap luas asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir galat relatif luas $\a\approx 2(\delta/L)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat relatif panjang $\varepsilon_L = \delta/L$</li>
    <li>Aproksimasi galat luas $\varepsilon_A \a\approx 2\varepsilon_L$</li>
    <li>Contoh selisih 1 mm pada panjang 5 cm</li>
    <li>Alasan alat ukur presisi diperlukan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika panjang terukur dengan galat relatif kecil $\varepsilon_L$, maka galat relatif luas mendekati $2\varepsilon_L$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\delta/L$, kalikan $2$ untuk estimasi persen galat luas, lalu bandingkan dengan batas eksak $(1+\varepsilon_L)^2-1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan $1$ mm pada ruas $50$ mm ($\varepsilon_L = 2\%$) menghasilkan galat luas sekitar $4\%$ (eksak $4{,}04\%$). Latihan: hitung untuk galat $0{,}5$ mm pada ruas $25$ mm [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Perambatan ketidakpastian statistik kuadratik berada di cabang Fisika/Statistika [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis galat volume Bab 15C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira salah ukur $2\%$ pada peta hanya menggeser luas sebesar $2\%$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menghitung perambatan galat ukur pada volume</h3></summary>
  <p><strong>Catatan:</strong> Galat relatif volume berlipat tiga kali ($\a\approx 3\varepsilon_L$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan seberapa peka estimasi volume maket terhadap salah ukur [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aproksimasi $\varepsilon_V \a\approx 3\varepsilon_L$</li>
    <li>Uji eksak $(1+\varepsilon_L)^3 - 1$</li>
    <li>Dampak pada biaya bahan beton</li>
    <li>Kebutuhan toleransi gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk galat kecil $\varepsilon_L$, galat relatif volume memenuhi $\varepsilon_V \a\approx 3\varepsilon_L$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan galat persen panjang dengan $3$ untuk estimasi kasar, atau hitung $(1+\varepsilon_L)^3-1$ untuk batas tepat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Salah ukur $+3\%$ pada maket menaikkan estimasi volume sekitar $+9\%$ (eksak $+9{,}27\%$). Pada beton $100\,\text{m}^3$, itu setara selisih $9{,}27\,\text{m}^3$. Latihan: cek galat untuk $-2\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas toleransi geometris GD&T manufaktur [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 15B ke ruang tiga dimensi [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembesaran galat tiga kali lipat saat menghitung anggaran beton dari maket [S2].</p>
  </details>
  <details>
  <summary><h3>D. Batas bawah dan batas atas taksiran dari pembulatan skala</h3></summary>
  <p><strong>Catatan:</strong> Mengapit nilai asli memakai skala bulatan bawah dan atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat rentang kepercayaan sederhana bagi hasil skala [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembulatan $n_{\text{bawah}} \le n \le n_{\text{atas}}$</li>
    <li>Rentang jarak, luas, dan volume</li>
    <li>Pencatatan lebar rentang</li>
    <li>Pengambilan keputusan aman</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $k_1 \le k \le k_2$, maka $k_1^d L_0 \le L_{\text{asli}} \le k_2^d L_0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi hasil pada batas bawah dan atas untuk memastikan keamanan keputusan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika skala foto diperkirakan antara $1:45$ dan $1:55$, maka ruas $4$ cm berada di antara $1{,}8$ m dan $2{,}2$ m. Latihan: buat rentang luas untuk $10\,\text{cm}^2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Interval kepercayaan statistik berbasis sampel dibahas di Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung taksiran keputusan lapangan [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan satu angka pasti padahal skala awal merupakan perkiraan kasar [S1].</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa kewajaran hasil menggunakan patokan dunia nyata</h3></summary>
  <p><strong>Catatan:</strong> Validasi akhir lewat perbandingan dengan objek familiar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap galat besar memakai patokan ukuran fisik umum [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi pintu standar $\a\approx 2$ m</li>
    <li>Lebar lajur jalan $\a\approx 3{,}5$ m</li>
    <li>Berat mobil sedang $\a\approx 1{,}5$ ton</li>
    <li>Refleks berhenti saat angka ganjil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kewajaran membandingkan output hitung dengan rentang fisik umum $\left[M_{\min}, M_{\max}\right]$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tiap angka akhir dengan patokan nyata; jika tinggi pintu keluar $20$ m atau $0{,}2$ m, cek ulang skala [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika lebar jalan pada gambar rumah keluar $35$ m, jelas ada galat satu digit nol (seharusnya $3{,}5$ m). Latihan: sebutkan patokan untuk memvalidasi luas kamar tidur [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti perhitungan verifikasi formal [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penjaga mutu akhir sebelum masuk ke Bab 16 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima angka mustahil semata karena keluar dari kalkulator [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Proporsi dan Gambar Teknik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan rasio matematika dengan konvensi skala gambar teknik arsitektur dan mesin [S2].</p>
  <details>
  <summary><h3>A. Skala pembesaran dan pengecilan baku ISO</h3></summary>
  <p><strong>Catatan:</strong> Mengenal seri skala standar (1:2, 1:5, 1:10, 2:1, 5:1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skala gambar teknik baku sesuai ukuran komponen [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala pengecilan bangunan (1:50, 1:100)</li>
    <li>Skala komponen kecil (2:1, 5:1, 10:1)</li>
    <li>Makna $2:1$ (gambar $2\times$ lebih besar)</li>
    <li>Pemilihan skala bebas kesalahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi gambar teknik $p:q$ berarti $p$ unit pada gambar mewakili $q$ unit benda asli [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan skala $1:n$ untuk benda besar dan $m:1$ untuk komponen mikro agar ukuran di kertas terbaca jelas [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Baut panjang $12$ mm digambar $5:1$ menjadi $60$ mm di kertas. Latihan: tentukan panjang gambar pada skala $2:1$ dan $1:2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Standar ISO 5455 lengkap serta garis arsiran ada di Teknik Mesin/Sipil [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca $5:1$ sama dengan $1:5$ sehingga ukuran komponen justru diperkecil [S2].</p>
  </details>
  <details>
  <summary><h3>B. Penulisan ukuran (dimensi) asli pada gambar berskala</h3></summary>
  <p><strong>Catatan:</strong> Aturan wajib bahwa angka dimensi selalu memuat ukuran sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca dan memberi label dimensi asli tanpa terjebak panjang kertas [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Angka dimensi = ukuran asli</li>
    <li>Panjang garis = ukuran kertas $\times$ skala</li>
    <li>Konsistensi seluruh tampilan ortogonal</li>
    <li>Bahaya mengukur langsung dari PDF terkompresi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada gambar teknik baku, nilai dimensi tertulis $D_{\text{tulis}} = D_{\text{asli}}$ terlepas dari skala cetak [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu ikuti angka dimensi tertulis; gunakan skala hanya untuk bagian yang tidak diberi angka ukuran [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pipa berlabel $500$ mm pada gambar $1:10$ memiliki panjang garis $50$ mm di kertas, namun ukuran pabrikasinya tetap $500$ mm. Latihan: tentukan panjang garis untuk dimensi $1.200$ mm pada skala $1:20$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Toleransi manufaktur dan kekasaran permukaan di luar Buku 03 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan praktis Bab 4A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi angka dimensi tertulis dengan penyebut skala saat memotong bahan [S1].</p>
  </details>
  <details>
  <summary><h3>C. Proporsi ketebalan garis dan ukuran huruf saat skala diubah</h3></summary>
  <p><strong>Catatan:</strong> Menjaga keterbacaan gambar ketika diperkecil ke ukuran presentasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tinggi huruf minimum setelah pengecilan cetak [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tinggi huruf hasil $= k \cdot h_{\text{awal}}$</li>
    <li>Batas keterbacaan cetak $1{,}8$–$2{,}5$ mm</li>
    <li>Kompensasi ukuran huruf di file awal</li>
    <li>Kewaspadaan garis terlalu tipis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gambar dicetak ulang dengan skala $k$, tinggi huruf fisik menjadi $h' = k \cdot h_0$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi batas tinggi huruf minimum cetak ($2$ mm) dengan faktor pengecilan $k$ untuk menentukan tinggi huruf di file asli [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gambar A1 diperkecil ke A3 ($k=0{,}5$); agar huruf tetap minimal $2$ mm, file asli wajib memakai huruf minimal $4$ mm. Latihan: hitung untuk A1 ke A4 ($k=0{,}35$) [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan CSS/plot CAD otomatis tidak dibahas [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Bab 8A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencetak langsung file A1 ke A4 hingga seluruh label dimensi tak terbaca [S3].</p>
  </details>
  <details>
  <summary><h3>D. Kemiringan atap, tanjakan jalan, dan rasio 1:m</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan gradien kemiringan sebagai perbandingan tinggi terhadap alas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi rasio kemiringan $1:m$ ke persentase kelandaian [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tinggi:alas = $v:h$</li>
    <li>Persentase kelandaian $(v/h)\times 100\%$</li>
    <li>Penggunaan pada ramp aksesibilitas ($1:12$)</li>
    <li>Panjang miring via Pythagoras</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan $1:m$ berarti kenaikan vertikal $1$ satuan tiap jarak horizontal $m$ satuan, setara $(100/m)\%$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah rasio $v:h$ ke pecahan $v/h$ lalu kalikan $100\%$ untuk memperoleh persen kemiringan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ramp $1:12$ setara kemiringan $8{,}33\%$; untuk naik $0{,}6$ m dibutuhkan panjang horizontal $0{,}6 \times 12 = 7{,}2$ m. Latihan: hitung panjang horizontal untuk kenaikan $0{,}9$ m pada $1:10$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Sudut dalam derajat memakai fungsi invers tangen (Cabang Trigonometri) [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung Bab 6D dengan gambar teknik [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai panjang sisi miring sebagai jarak horizontal pada rumus rasio [S1].</p>
  </details>
  <details>
  <summary><h3>E. Rekonsiliasi antar-pandangan gambar (denah, tampak, potongan)</h3></summary>
  <p><strong>Catatan:</strong> Memastikan satu komponen memiliki ukuran konsisten di tiga tampilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji rasio konsistensi ukuran antar-skala berbeda pada satu lembar [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Denah $1:100$ vs detail $1:20$</li>
    <li>Rasio panjang kertas $= 5:1$</li>
    <li>Cek tinggi jendela dan kolom</li>
    <li>Deteksi salah gambar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika detail memakai skala $1:n_2$ dan denah $1:n_1$, maka panjang di detail harus $n_1/n_2$ kali panjang di denah [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur komponen yang sama di dua gambar lalu cek kesamaan ukuran aslinya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kolom $40$ cm tampak $4$ mm di denah $1:100$ dan wajib tampak $20$ mm di detail $1:20$ ($4\times 5$). Latihan: cek jendela $120$ cm pada $1:50$ dan $1:25$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *Building Information Modeling* (BIM) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju gabungan Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah ukuran satu komponen di gambar detail tanpa memperbarui denah [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan Senilai dan Berbalik Nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menuntaskan masalah multi-peubah kompleks yang mencampur ketergantungan lurus dan terbalik sekaligus [S1].</p>
  <details>
  <summary><h3>A. Pemodelan tabel empat variabel bersamaan</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus pekerja, jam/hari, hari selesai, dan volume kerja sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rasio gabungan tiga sampai empat peubah tanpa tertukar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi variabel target</li>
    <li>Klasifikasi tiap faktor: senilai vs berbalik</li>
    <li>Rasio berantai tanpa $k$</li>
    <li>Uji arah perubahan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $y$ senilai dengan $x_1$ dan berbalik dengan $x_2, x_3$, maka $y_2 = y_1 (x_{1,2}/x_{1,1})(x_{2,1}/x_{2,2})(x_{3,1}/x_{3,2})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan tiap variabel satu per satu terhadap target (tahan lainnya konstan) untuk menentukan rasio lurus atau terbalik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>6 pekerja bekerja 8 jam/hari menyelesaikan 120 m dalam 5 hari. Untuk 240 m dengan 8 pekerja selama 6 jam/hari perlu $5 \times (240/120) \times (6/8) \times (8/6) = 10$ hari. Latihan: uji bila jam/hari naik ke 10 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Model optimasi penjadwalan dibahas di Riset Operasi [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Pengembangan penuh Bab 3B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rasio jam/hari searah dengan hari selesai padahal keduanya berbalik nilai [S1].</p>
  </details>
  <details>
  <summary><h3>B. Menghitung efisiensi bahan bakar pada jarak dan beban berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan konsumsi bahan bakar dengan jarak tempuh dan efisiensi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi kebutuhan BBM pada perubahan rute dan efisiensi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>BBM senilai jarak</li>
    <li>BBM berbalik efisiensi (km/L)</li>
    <li>Rasio biaya total</li>
    <li>Perbandingan dua kendaraan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebutuhan BBM memenuhi $B = d / E$ (senilai $d$, berbalik $E$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio jarak baru/lama dikali rasio efisiensi lama/baru [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mobil menempuh $240$ km dengan efisiensi $12$ km/L butuh $20$ L. Jika jarak naik $30\%$ ($312$ km) dan efisiensi turun ke $10$ km/L, butuh $31{,}2$ L. Latihan: hitung penghematan bila efisiensi naik ke $15$ km/L [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaruh kecepatan aerodinamis $v^2$ masuk ke Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi harian Bab 3B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan efisiensi baru/lama saat efisiensi naik sehingga kebutuhan BBM ikut naik [S3].</p>
  </details>
  <details>
  <summary><h3>C. Masalah pergantian jadwal kerja bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan proyek ketika pekerja dan jam kerja berubah di tengah kontrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sisa beban dalam satuan orang-jam lalu menyelesaikannya [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi total beban ke orang-jam</li>
    <li>Pengurangan tahap pertama</li>
    <li>Pembagian sisa ke konfigurasi tahap kedua</li>
    <li>Uji jumlah total orang-jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban total $W = P_1 h_1 t_1 + P_2 h_2 t_2$ orang-jam wajib sama dengan target awal [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh kondisi awal ke satuan orang-jam, kurangkan hasil tahap 1, lalu bagi dengan laju orang-jam tahap 2 [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target $400$ orang-jam. Tahap 1: $5$ orang $\times 8$ jam $\times 4$ hari $= 160$ orang-jam (sisa $240$). Tahap 2: $6$ orang $\times 10$ jam/hari $= 60$/hari, selesai dalam $4$ hari lagi. Latihan: uji bila tahap 2 hanya $4$ orang [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Lembur dan upah berlipat tidak dimodelkan di sini [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Perluasan langsung Bab 13B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan orang-hari dengan orang-jam tanpa konversi [S1].</p>
  </details>
  <details>
  <summary><h3>D. Gabungan proporsi skala dengan laju biaya</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya material/pengecatan setelah skala berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasangkan biaya dengan pangkat tepat ($k, k^2, k^3$) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya pagar mengikuti $k$</li>
    <li>Biaya cat/ubin mengikuti $k^2$</li>
    <li>Biaya cor beton mengikuti $k^3$</li>
    <li>Penggabungan dengan perubahan harga satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total biaya tiap komponen memenuhi $C_2 = C_1 (p_2/p_1) k^d$ dengan $p$ harga satuan dan $d \in \{1,2,3\}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan biaya menurut dimensinya lalu kalikan masing-masing dengan rasio harga dan $k^d$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kolam diperbesar $k=1{,}5$ dan harga keramik naik $10\%$, biaya keramik berubah $1{,}1 \times 1{,}5^2 = 2{,}475\times$. Latihan: hitung perubahan biaya air pengisi jika tarif air naik $20\%$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis bunga dan diskonto biaya ada di Matematika Keuangan [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 7E dan Bab 3A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan biaya keramik dengan $1{,}5^3$ atau hanya $1{,}5$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Uji kepekaan arah dan besaran pada model gabungan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa kontribusi dominan antar-variabel pada output.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek apakah hasil gabungan konsisten terhadap tiap faktor [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji silang satu faktor naik</li>
    <li>Hitung ulang nilai konstanta $k$</li>
    <li>Ranking dampak perubahan +10%</li>
    <li>Ringkasan untuk laporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta $k$ pada keadaan awal dan akhir wajib identik saat semua rasio dimasukkan benar [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hitung $k_1$ dan $k_2$ secara terpisah, lalu urutkan variabel dari pangkat absolut terbesar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $B = d/E$, kenaikan $d$ sebesar $+10\%$ menaikkan $B$ $+10\%$, sedangkan kenaikan $E$ sebesar $+10\%$ menurunkan $B$ $-9{,}09\%$. Latihan: cek untuk contoh Bab 17D [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Sensitivitas kalkulus formal berada di Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju studi kasus akhir Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan jawaban multi-peubah tanpa memverifikasi $k_1 = k_2$ [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Perbesaran Peta Rawan Banjir</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh keterampilan proporsi dan skala pada perbesaran peta rawan banjir skala lapangan [S1].</p>
  <details>
  <summary><h3>A. Pemetaan skala awal dan target perbesaran</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan peta $1:25.000$ menjadi peta kerja kelurahan $1:5.000$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor perbesaran $k=5$ dan konsekuensi ukuran kertas [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor linear $k = 25.000/5.000 = 5$</li>
    <li>Ukuran kertas tumbuh $5\times$ panjang dan $25\times$ luas</li>
    <li>Pembagian lembar (grid) menjadi petak kerja</li>
    <li>Kebutuhan legenda dan skala batang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan skala $1:n_1$ ke $1:n_2$ ($n_2 < n_1$) memberi faktor linear $k = n_1/n_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $k$, tentukan ukuran total peta baru, lalu bagi menjadi lembar A3/A4 yang mudah dicetak [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peta $20\times 30$ cm ($1:25.000$) diperbesar $k=5$ ke $1:5.000$ menjadi $100\times 150$ cm, dapat dipecah menjadi grid petak cetak. Latihan: hitung ukuran bila target $1:10.000$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengolahan lapisan vektor GIS berada di luar Buku 03 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4C dan Bab 8A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perbesaran ke $1:5.000$ hanya memperluas kertas $5\times$ bukan $25\times$ [S1].</p>
  </details>
  <details>
  <summary><h3>B. Konversi jarak jalur evakuasi pada peta kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengukur panjang rute penyelamatan dan estimasi waktu tempuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan skala peta $1:5.000$ dengan kecepatan jalan kaki [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak peta cm ke meter lapangan</li>
    <li>Gabungan beberapa segmen rute</li>
    <li>Waktu tempuh $t = d/v$ (berbalik nilai)</li>
    <li>Buffer waktu keamanan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak sebenarnya $d = n_2 d_{\text{peta}}$ dan waktu tempuh $t = d / v$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh segmen cm ke meter, jumlahkan, lalu bagi dengan kecepatan jalan rata-rata [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jalur evakuasi $18$ cm pada peta $1:5.000$ sepanjang $900$ m; pada kecepatan jalan $4{,}5$ km/jam ($75$ m/mnt), waktu tempuh $12$ menit. Latihan: hitung waktu bila kecepatan turun menjadi $60$ m/mnt [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan hidrodinamika banjir dan simulasi kerumunan di luar lingkup buku [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memadukan Bab 4A dan Bab 13A [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan skala lama $1:25.000$ untuk membaca peta yang sudah diperbesar ke $1:5.000$ [S3].</p>
  </details>
  <details>
  <summary><h3>C. Konversi luas zona genangan dengan faktor kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menghitung luas wilayah terdampak dalam hektar dan estimasi populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai $k^2$ untuk mengonversi $\text{cm}^2$ peta ke hektar [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Luas zona $\text{cm}^2$ pada peta $1:5.000$</li>
    <li>Faktor $5.000^2 = 25\times 10^6$</li>
    <li>Konversi ke hektar</li>
    <li>Estimasi populasi $\rho \cdot A$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada skala $1:5.000$, $1\,\text{cm}^2$ peta setara $2.500\,\text{m}^2 = 0{,}25$ ha [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan luas terukur ($\text{cm}^2$) dengan $0{,}25$ ha/$\text{cm}^2$ lalu kalikan kepadatan penduduk [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Zona rawan seluas $48\,\text{cm}^2$ di peta $1:5.000$ setara $12$ ha. Dengan kepadatan $150$ jiwa/ha, estimasi penduduk terdampak $1.800$ jiwa. Latihan: hitung ulang jika zona $32\,\text{cm}^2$ [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Sebaran kepadatan spasial per blok bangunan dibahas pada Statistika/GIS [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 4B dan Bab 6C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $5.000$ bukan $5.000^2$ saat menghitung hektar [S1].</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi batas galat ukur dan keterbacaan cetak</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa perambatan salah ukur $1$ mm dan batas tinggi huruf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang galat luas zona banjir dan ukuran label minimum [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat $1$ mm di $1:5.000$ setara $5$ m</li>
    <li>Perambatan galat luas $\a\approx 2\varepsilon_L$</li>
    <li>Tinggi huruf cetak minimum</li>
    <li>Kebutuhan cek lapangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan $d_{\text{ukur}}$ mm pada skala $1:n$ berarti galat lapangan $n \cdot d_{\text{ukur}}/1.000$ meter [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung galat jarak dan luas lalu pastikan peta mencantumkan peringatan ketidakpastian batas zona [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada skala $1:5.000$, selisih goresan $1$ mm setara $5$ m di lapangan; pada zona lebar $100$ m ($5\%$), galat luas mendekati $10\%$. Latihan: hitung galat $1$ mm pada peta lama $1:25.000$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan drone/LiDAR presisi cm berada di Teknik Geodesi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 15B dan Bab 16C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan batas zona hasil perbesaran peta kasar sebagai patokan patok tanah akurat [S2].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir pemodelan proporsi dan skala</h3></summary>
  <p><strong>Catatan:</strong> Tujuh uji mutu sebelum laporan atau peta kerja disahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh alur proporsi, kesebangunan, dan skala secara mandiri [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1–2: jenis hubungan dan keseragaman satuan</li>
    <li>Cek 3–4: pangkat dimensi $k, k^2, k^3$ dan skala baru</li>
    <li>Cek 5–6: batas domain fisik dan uji galat ukur</li>
    <li>Cek 7: validasi konstanta $k$ dan patokan nyata</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan skala dinyatakan lulus apabila seluruh satuan seragam, pangkat sesuai dimensi, dan konstanta $k$ konsisten di tiap uji balik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang ketujuh butir secara berurutan sebelum menyerahkan hasil ke pemangku kepentingan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus Bab 18: (1) senilai/terbalik jelas; (2) satuan cm-m-ha; (3) $k=5, k^2=25$; (4) skala batang diperbarui; (5) batas galat $5$ m dicatat; (6) kepadatan wajar; (7) uji balik $12$ ha $= 48\times 0{,}25$ ha lolos. Latihan: terapkan pada kasus Bab 14 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 03; materi selanjutnya mengenai dimensi, satuan, dan peubah tanpa-dimensi berada pada Buku 04 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh Bab 1–18 Buku 03 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan peta kerja perbesaran tanpa skala batang maupun catatan keterbatasan ketelitian peta asal [S3].</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>

<ul>
  <li><strong>[S1]</strong> Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (ed. ke-5). Brooks/Cole, Cengage Learning. ISBN: 978-1-285-05090-4. (Pemodelan proporsionalitas, kesebangunan geometris, hukum skala, dan siklus verifikasi model.)</li>
  <li><strong>[S2]</strong> Logan, J. D. (2013). <em>Applied Mathematics</em> (ed. ke-4). John Wiley &amp; Sons. ISBN: 978-1-118-47580-5. (Hukum penskalaan kuadrat-kubik, struktur fisik model, dan pengantar batas menuju analisis dimensi.)</li>
  <li><strong>[S3]</strong> Meerschaert, M. M. (2013). <em>Mathematical Modeling</em> (ed. ke-4). Academic Press. ISBN: 978-0-12-386912-8. (Prosedur sistematis perumusan masalah cerita proporsi, uji sensitivitas sederhana, dan keterbatasan domain model.)</li>
</ul>
