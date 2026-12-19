<h1>Pemodelan Eksperimen dan Interpolasi</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 01. Fondasi dan Kerangka Pemodelan | <strong>Berkas:</strong> Blueprint Buku 05.md</p>

<p><strong>Batas Cakupan:</strong> Buku 05 membahas pemodelan eksperimen sederhana, penyusunan tabel data, perataan ulangan, serta interpolasi polinomial derajat rendah (linear, kuadratik, beda terbagi Newton, dan Lagrange) beserta analisis galat praktis; kriteria pencocokan galat (<em>least squares</em>) menjadi milik Buku 06, sedangkan inferensi regresi beserta uji statistiknya menjadi milik cabang Statistika Buku 19–23 [S1][S2].</p>

<details>
<summary><h2>Bab 1: Gagasan Percobaan dalam Pemodelan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka meletakkan peran data pengamatan dan eksperimen terkendali sebelum memasuki interpolasi polinomial rendah [S1].</p>
  <details>
  <summary><h3>A. Hubungan eksperimen fisik dan model matematis</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana data ukur menjembatani teori abstrak dan nilai lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan data pengamatan, model interpolasi, dan model fisis [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Siklus perumusan-ukur-interpolasi-uji</li>
    <li>Data diskret $(x_i, y_i)$</li>
    <li>Perbedaan interpolasi tepat vs aproksimasi</li>
    <li>Batas peran Buku 05 terhadap Buku 06</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data eksperimen terdiri atas pasangan terurut $(x_i, y_i)$ untuk $i=0,1,\dots,n$ dengan simpul $x_i$ berbeda [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi variabel bebas $x$ (diatur) dan variabel terikat $y$ (diukur) sebelum menyusun tabel data [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji peregangan pegas menghasilkan $(0\,\text{N}, 0\,\text{cm}), (5\,\text{N}, 2{,}1\,\text{cm}), (10\,\text{N}, 4{,}0\,\text{cm})$. Latihan: tentukan apakah tujuan lebih cocok interpolasi atau pencocokan galat Buku 06 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria pencocokan galat kuadrat terkecil menjadi milik Buku 06 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi penyusunan tabel Bab 2 dan interpolasi Bab 5–8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai interpolasi derajat tinggi pada data yang sarat derau acak [S2].</p>
  </details>
  <details>
  <summary><h3>B. Variabel bebas, terikat, dan kontrol</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan faktor yang diubah, yang diukur, dan yang dijaga konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan ketiga jenis variabel dalam satu lembar eksperimen [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variabel bebas ($x$)</li>
    <li>Variabel terikat ($y$)</li>
    <li>Variabel kontrol (suhu, tekanan, alat)</li>
    <li>Pencegahan faktor perancu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksperimen satu faktor mengubah $x$, mencatat $y(x)$, dan menahan seluruh parameter pengganggu tetap [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu daftar kecil berisi nilai variabel kontrol tepat di atas tabel pengamatan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengkalibrasi sensor tekanan ($x$) terhadap tegangan keluaran ($y$), suhu ruang dijaga pada $25^\circ$C sebagai variabel kontrol. Latihan: identifikasi ketiga variabel pada uji laju alir pipa [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Rancangan eksperimen faktorial multi-arah lanjut dibahas di Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perancangan Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah suhu ruang di tengah seri pengukuran tanpa mencatatnya [S3].</p>
  </details>
  <details>
  <summary><h3>C. Konsep interpolasi vs ekstrapolasi</h3></summary>
  <p><strong>Catatan:</strong> Garis batas tegas antara menaksir di dalam $[x_0, x_n]$ dan di luarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan keamanan interpolasi dari risiko ekstrapolasi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpolasi: $x_0 \le x \le x_n$</li>
    <li>Ekstrapolasi: $x < x_0$ atau $x > x_n$</li>
    <li>Pertumbuhan galat cepat di luar rentang</li>
    <li>Peringatan pelaporan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi menaksir $f(x)$ untuk $x \in [x_0, x_n]$, sedangkan ekstrapolasi menaksir di luar $[x_0, x_n]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek posisi titik target $x$ terhadap batas $x_{\min}$ dan $x_{\max}$ data sebelum memakai polinomial [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari data suhu pukul 08.00–16.00, menaksir suhu pukul 11.00 adalah interpolasi; menaksir pukul 23.00 adalah ekstrapolasi berisiko tinggi. Latihan: beri dua contoh dari tabel kalibrasi [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Peramalan deret waktu berada pada cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Rambu utama Bab 9 (galat) dan Bab 15 (menaksir nilai antara) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hasil ekstrapolasi jauh dengan tingkat keyakinan sama seperti interpolasi [S2].</p>
  </details>
  <details>
  <summary><h3>D. Galat sistematik dan galat acak pengukuran</h3></summary>
  <p><strong>Catatan:</strong> Memahami sumber selisih antara nilai ukur $y_i$ dan nilai sejati $f(x_i)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan bias alat ukur dari fluktuasi acak pembacaan [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat sistematik (nol bergeser/kalibrasi)</li>
    <li>Galat acak (berubah tiap ulangan)</li>
    <li>Cara mendeteksi masing-masing</li>
    <li>Dampak pada polinomial interpolasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ukur memenuhi $y_i = f(x_i) + b + \varepsilon_i$ dengan $b$ bias sistematik dan $\varepsilon_i$ galat acak [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji titik nol alat untuk mendeteksi bias $b$, lalu lakukan pengulangan untuk melihat besar sebaran $\varepsilon_i$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Timbangan yang selalu membaca $+0{,}2$ g saat kosong mengandung bias sistematik; bacaan $10{,}1; 9{,}9; 10{,}0$ g menggambarkan galat acak. Latihan: jelaskan efek bias pada interpolasi linear [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis uji hipotesis dan ANOVA berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menopang Bab 4 (pengulangan dan sebaran data) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pengulangan pengukuran menghilangkan galat sistematik kalibrasi [S3].</p>
  </details>
  <details>
  <summary><h3>E. Kapan polinomial derajat rendah lebih aman</h3></summary>
  <p><strong>Catatan:</strong> Alasan memilih derajat 1 atau 2 dibanding derajat tinggi untuk data lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya osilasi Runge dan penguatan derau pada derajat tinggi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial linear ($d=1$) stabil dan monoton</li>
    <li>Polinomial kuadratik ($d=2$) menangkap kelengkungan</li>
    <li>Osilasi berlebihan derajat tinggi</li>
    <li>Prinsip parsimoni</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi polinomial berderajat rendah ($d \le 2$ atau $3$) membatasi lonjakan galat lokal pada data berjarak seragam [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari derajat 1, naikkan ke derajat 2 hanya bila selisih beda kedua signifikan dan konsisten [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tiga titik data kalibrasi $(1, 2{,}0), (2, 4{,}1), (3, 6{,}0)$, garis linear sudah memadai; memaksa kurva derajat tinggi pada 10 titik berderau memicu gelombang palsu di tepi rentang. Latihan: bandingkan jumlah parameter $d=1$ vs $d=5$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Spline kubik lanjut dibahas singkat sebagai catatan pembanding, bukan inti Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Kompas desain bagi Bab 5–8 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semakin tinggi derajat polinomial selalu semakin akurat untuk semua data [S2].</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan Buku 05 terhadap Buku 06 dan Statistika</h3></summary>
  <p><strong>Catatan:</strong> Peta pemisahan agar tidak tumpang tindih dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk pertanyaan yang tepat ke buku yang sesuai [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 05: eksperimen &amp; interpolasi derajat rendah</li>
    <li>Buku 06: kriteria pencocokan galat (least squares)</li>
    <li>Statistika Buku 19–23: regresi dan uji inferensi</li>
    <li>Konsistensi istilah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial interpolasi <em>wajib melewati</em> setiap titik $(x_i, y_i)$, berbeda dari kurva pencocokan Buku 06 yang meminimalkan galat total [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah soal menuntut $P(x_i) = y_i$ tepat (Buku 05) atau meminimalkan $\sum [y_i - f(x_i)]^2$ (Buku 06) [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tabel debit sungai eksak gunakan interpolasi Buku 05; untuk ribuan titik sensor berderau gunakan pencocokan Buku 06. Latihan: klasifikasikan dua kasus pengukuran lab [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Inferensi selang kepercayaan regresi sepenuhnya milik cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga batas cakupan Rumpun 01 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung uji-$t$ koefisien regresi pada data yang hanya berisi tiga titik interpolasi [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menyusun Tabel Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan cara mencatat, mengurutkan, membersihkan, dan mendokumentasikan tabel data eksperimen [S3].</p>
  <details>
  <summary><h3>A. Kolom wajib dan satuan pada tabel pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Struktur tabel rapi dengan header berlabel satuan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang tabel pengamatan yang mudah diolah ulang tanpa ambiguitas [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nomor urut dan waktu ukur</li>
    <li>Kolom $x$ dan $y$ beserta satuan SI</li>
    <li>Catatan kondisi lingkungan</li>
    <li>Kolom tanda anomali</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kolom numerik wajib memuat nama peubah dan satuan baku dalam tanda kurung, misalnya <code>Suhu (°C)</code> [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan satu kali di header agar tiap sel hanya berisi angka murni siap hitung [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Header benar: <code>Debit Q (m^3/s)</code> dengan sel <code>1,42</code>. Hindari menulis <code>1,42 m3/s</code> di dalam tiap sel karena menghambat pengolahan. Latihan: perbaiki satu contoh tabel acak [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Basis data relasional besar di luar Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi tabel beda terbagi Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka tanpa satuan di kolom maupun judul tabel [S3].</p>
  </details>
  <details>
  <summary><h3>B. Pengurutan simpul $x_i$ menaik dan penanganan simpul ganda</h3></summary>
  <p><strong>Catatan:</strong> Syarat agar tabel siap diinterpolasi secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan $x_0 < x_1 < \dots < x_n$ dan menggabungkan pengukuran kembar [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan ketat $x_0 < x_1 < \dots < x_n$</li>
    <li>Larangan $x_i = x_j$ pada interpolasi fungsi</li>
    <li>Perataan ulangan pada $x$ identik</li>
    <li>Pemisahan kolom ulangan mentah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial interpolasi unik mensyaratkan seluruh simpul $x_i$ saling berbeda ($x_i \ne x_j$ untuk $i \ne j$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan baris berdasarkan $x_i$ menaik, lalu rata-ratakan nilai $y$ pada $x_i$ yang sama sebelum interpolasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika terdapat $(2; 4{,}1)$ dan $(2; 4{,}3)$, gabungkan menjadi simpul tunggal $(2; 4{,}2)$ agar penyebut $x_j - x_i$ tidak bernilai nol. Latihan: rapikan 5 baris data tak terurut [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Data multi-nilai (<em>hysteresis</em> kurva naik-turun) dipisahkan ke dua tabel [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak Bab 5–8 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung interpolasi Lagrange dengan dua baris memiliki $x_i$ identik sehingga pembagian nol muncul [S2].</p>
  </details>
  <details>
  <summary><h3>C. Angka penting dan aturan pembulatan saat pencatatan</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian asli alat ukur tanpa menambah digit semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat hasil ukur sesuai resolusi instrumen [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Resolusi alat ukur (misal $0{,}1$ mm)</li>
    <li>Perbedaan angka pasti vs taksiran</li>
    <li>Simpan digit ekstra saat menghitung</li>
    <li>Pembulatan hanya di laporan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Angka hasil ukur ditulis sampai digit resolusi alat ditambah paling banyak satu digit taksiran [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat seluruh digit yang sah dari alat, lalu pertahankan minimal 6 desimal di perhitungan antara interpolasi [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penggaris berskala $1$ mm dilaporkan sebagai $12{,}4$ cm (bukan $12{,}4000$ cm). Saat menghitung beda terbagi, simpan penuh semua desimal. Latihan: bulatkan hasil interpolasi ke 2 desimal sesuai data [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Standar ketidakpastian GUM ISO dibahas terpisah [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah galat pembulatan Bab 11 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan tabel beda terbagi terlalu awal hingga merusak koefisien derajat dua [S2].</p>
  </details>
  <details>
  <summary><h3>D. Deteksi data hilang (<em>missing values</em>) dan nilai ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Cara menandai baris kosong atau <em>outlier</em> tanpa menghapus jejak mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan data mentah dari data terverifikasi siap hitung [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penandaan baris kosong tanpa diisi nol</li>
    <li>Deteksi lonjakan ganjil via beda pertama</li>
    <li>Pencatatan alasan eksklusi data</li>
    <li>Penyimpanan cadangan data mentah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kosong bukan angka nol; data pencilan hanya dikeluarkan setelah diperiksa penyebab fisiknya [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $\Delta y_i / \Delta x_i$ cepat; lonjakan tanda berlawanan tajam menandakan potensi salah catat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada deret $(1, 10), (2, 20), (3, 300), (4, 40)$, nilai $300$ hampir pasti salah ketik koma dari $30$. Tandai di kolom catatan sebelum verifikasi log lab. Latihan: periksa 5 baris data debit [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji statistik pencilan Grubbs berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga mutu masukan Bab 14 (kalibrasi alat) [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti baris sensor gagal dengan angka <code>0</code> sehingga kurva anjlok tajam [S3].</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan rentang dan jarak antarsimpul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $h_i = x_{i+1} - x_i$ untuk memilih metode interpolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tabel berspasi seragam vs tidak seragam [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $h_i = x_{i+1} - x_i$</li>
    <li>Rentang $[x_{\min}, x_{\max}]$</li>
    <li>Identifikasi celah terlalu lebar</li>
    <li>Pemilihan metode sesuai spasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel dikatakan seragam apabila $h_i = h$ konstan untuk seluruh $i = 0, \dots, n-1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom $h_i = x_{i+1}-x_i$ di samping $x_i$ untuk memeriksa keseragaman serta celah terbesar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada simpul $x = [0, 2, 4, 7, 10]$, jaraknya $h = [2, 2, 3, 3]$ (tidak seragam), sehingga gunakan beda terbagi Newton atau Lagrange. Latihan: cek seragam tidaknya $[1{,}5; 2{,}0; 2{,}5; 3{,}0]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas transformasi koordinat Chebyshev di luar catatan singkat [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 menuju rancangan eksperimen Bab 3 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus beda maju seragam pada simpul yang jaraknya tidak sama [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Perancangan Percobaan Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu penentuan rentang, jumlah titik, dan jarak simpul sebelum pengambilan data dilakukan [S1].</p>
  <details>
  <summary><h3>A. Menentukan rentang ukur $[x_{\min}, x_{\max}]$</h3></summary>
  <p><strong>Catatan:</strong> Memastikan seluruh titik yang akan diinterpolasi jatuh di dalam rentang uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas bawah dan atas pengujian agar terhindar dari ekstrapolasi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tambahan margin di kedua ujung</li>
    <li>Batas aman instrumen ukur</li>
    <li>Keselarasan dengan kondisi operasi nyata</li>
    <li>Daftar titik sasaran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang eksperimen ideal memenuhi $x_{\min} < x_{\text{target}} < x_{\max}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan lebih dulu kisaran penggunaan alat di lapangan lalu tambahkan sedikit margin di kiri dan kanan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika alat akan dipakai pada suhu $20$–$80^\circ$C, uji kalibrasi minimal dari $10$–$90^\circ$C. Latihan: tentukan rentang uji sensor jarak yang dipakai pada $0{,}5$–$3$ m [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengujian destruktif batas patah material berada di Teknik Mesin [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjalankan prinsip Bab 1C sejak tahap rencana [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengkalibrasi alat di $30$–$60^\circ$C lalu memakainya pada $85^\circ$C [S1].</p>
  </details>
  <details>
  <summary><h3>B. Menentukan jarak simpul ($h$) dan jumlah titik ($n+1$)</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketelitian interpolasi terhadap biaya/waktu pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jumlah simpul yang cukup untuk menangkap kelengkungan kurva [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Minimum 2 titik untuk linear, 3 untuk kuadratik</li>
    <li>Rapatkan simpul di area melengkung tajam</li>
    <li>Biaya tiap kali pengukuran</li>
    <li>Batas pengurangan galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memperkecil jarak simpul $h$ menjadi $h/2$ menurunkan galat linear hingga sekitar $1/4$ ($O(h^2)$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi rentang dengan jumlah titik terencana, lalu rapat-kan sampel di sub-rentang yang gradiennya berubah cepat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kurva melengkung di $[0, 10]$, menempatkan 6 titik dengan $h=2$ memberi galat jauh lebih kecil dibanding 3 titik ($h=5$). Latihan: bandingkan faktor $(h/2)^2$ vs $(h/2)^3$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi desain D-optimal berada di Statistika Lanjut [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori galat Bab 9 ke rencana kerja [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil titik terlalu jarang di area belokan tajam sehingga kurva terpotong lurus [S2].</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan posisi simpul di tepi rentang</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi galat batas saat memilih titik pada polinomial derajat 2–3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan manfaat merapatkan titik dekat batas $x_{\min}$ dan $x_{\max}$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat galat lebih besar di ujung selang</li>
    <li>Ide simpul Chebyshev (pengantar kualitatif)</li>
    <li>Pencegahan osilasi tepi</li>
    <li>Penempatan praktis di laboratorium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interpolasi polinomial, memadatkan simpul dekat ujung $[a,b]$ menekan nilai maksimum $\max |\prod (x-x_i)|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan satu titik dekat batas bawah dan atas bila kelengkungan tepi signifikan [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4 titik pada $[0, 10]$, menempatkan di $0, 2, 8, 10$ lebih menekan galat tepi dibandingkan hanya menumpuk di $3, 4, 5, 6$. Latihan: cek posisi target $x=1$ pada kedua pilihan [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan formal polinomial Chebyshev dibahas di Analisis Numerik lanjut [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga ketelitian Bab 9C [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengelompokkan seluruh titik uji di tengah rentang saja [S2].</p>
  </details>
  <details>
  <summary><h3>D. Urutan pengambilan data acak untuk mencegah bias drift</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi pengaruh perubahan suhu/baterai bertahap selama percobaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun urutan pengukuran acak sederhana sebelum mencatat ke tabel urut [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah <em>drift</em> waktu pada alat ukur</li>
    <li>Urutan acak saat pengukuran</li>
    <li>Pengurutan ulang ke $x_i$ menaik saat analisis</li>
    <li>Pemeriksaan ulang titik awal di akhir sesi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengacakan urutan ukur memisahkan perubahan akibat $x$ dari perubahan lambat akibat waktu $t$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengukuran dalam urutan acak, lalu urutkan kembali berdasarkan $x_i$ menaik saat menyusun tabel Bab 2B [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alih-alih mengukur $10, 20, 30, 40$ kg secara berurutan, ukur $30, 10, 40, 20$ lalu ulangi $10$ kg di akhir untuk cek <em>drift</em>. Latihan: susun urutan acak untuk 6 beban uji [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis blok acak lengkap (RCBD) milik Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah bias sistematik Bab 1D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur berurutan dari kecil ke besar sehingga <em>drift</em> baterai tampak seperti kelengkungan fisik [S3].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa kesiapan eksperimen sebelum mulai</h3></summary>
  <p><strong>Catatan:</strong> Lima verifikasi cepat sebelum mengambil data pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol ringkas satu halaman untuk uji kalibrasi [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kalibrasi nol alat ukur</li>
    <li>Rentang $[x_{\min}, x_{\max}]$ tertulis</li>
    <li>Jumlah ulangan per titik ($r \ge 3$)</li>
    <li>Format tabel Bab 2A siap pakai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Protokol sah mencantumkan tujuan, rentang, daftar titik $x_i$, jumlah ulangan, dan kondisi kontrol [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satu titik percobaan (<em>pilot point</em>) untuk memastikan instrumen membaca stabil sebelum seluruh seri diambil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kalibrasi termometer, cek titik es ($0^\circ$C) sebagai uji awal sebelum melangkah ke seri $20, 40, 60, 80^\circ$C. Latihan: buat checklist uji kalibrasi pengukur debit [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Standar akreditasi lab ISO/IEC 17025 di luar lingkup Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju pengolahan ulangan Bab 4 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil seluruh data tanpa uji nol alat terlebih dahulu [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pengulangan dan Sebaran Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara merangkum pengulangan ukur pada setiap simpul $x_i$ menjadi nilai representatif siap interpolasi [S3].</p>
  <details>
  <summary><h3>A. Nilai rata-rata per simpul sebagai input interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum $r$ kali pengulangan menjadi satu nilai $\bar{y}_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata aritmetika per titik simpul [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\bar{y}_i = \frac{1}{r}\sum_{j=1}^r y_{ij}$</li>
    <li>Manfaat perataan menekan galat acak</li>
    <li>Konsistensi jumlah ulangan $r$</li>
    <li>Penghindaran simpul ganda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi nilai di simpul $x_i$ dari $r$ ulangan independen adalah rata-rata $\bar{y}_i = \frac{1}{r}\sum_{j=1}^r y_{ij}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\bar{y}_i$ setiap baris simpul, lalu gunakan pasangan $(x_i, \bar{y}_i)$ sebagai masukan Bab 5–8 [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga ulangan pada $x=4$: $12{,}1; 11{,}9; 12{,}0$ memberi $\bar{y} = 12{,}0$. Latihan: hitung rata-rata dari $5{,}2; 5{,}4; 5{,}1; 5{,}3$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Estimator robust seperti <em>trimmed mean</em> dibahas di Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Mengatasi aturan simpul berbeda Bab 2B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu ulangan terakhir saja dan membuang hasil ulangan lainnya [S3].</p>
  </details>
  <details>
  <summary><h3>B. Rentang sebaran (<em>range</em>) dan simpangan baku sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kestabilan bacaan pada setiap titik simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rentang $R_i = y_{\max}-y_{\min}$ dan $s_i$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang $R_i = y_{\max}-y_{\min}$</li>
    <li>Simpangan baku sampel $s_i$</li>
    <li>Makna $s_i$ kecil vs besar</li>
    <li>Pembandingan kestabilan antar-simpul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku sampel $s_i = \sqrt{\frac{1}{r-1}\sum_{j=1}^r (y_{ij} - \bar{y}_i)^2}$ mengukur sebaran acak di simpul $x_i$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih tiap bacaan terhadap $\bar{y}_i$, kuadratkan, bagi $r-1$, lalu tarik akar [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bacaan $12{,}1; 11{,}9; 12{,}0$: $R = 0{,}2$, $s = \sqrt{(0{,}01+0{,}01)/2} = 0{,}10$. Latihan: hitung $R$ dan $s$ bagi $5{,}2; 5{,}4; 5{,}1; 5{,}3$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori distribusi-$t$ untuk selang kepercayaan dibahas di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar deteksi ketidakstabilan alat ukur [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah kuadrat dengan $r$ bukan $r-1$ pada simpangan baku sampel kecil [S3].</p>
  </details>
  <details>
  <summary><h3>C. Ketidakpastian rata-rata (<em>standard error</em> sederhana)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa mengulang $r$ kali mengecilkan galat acak sebesar $1/\sqrt{r}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $SE_i = s_i / \sqrt{r}$ secara cepat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $SE = s / \sqrt{r}$</li>
    <li>Mengapa $4\times$ ulangan membagi galat menjadi $1/2$</li>
    <li>Perbandingan $SE$ dengan resolusi alat</li>
    <li>Batas efektivitas ulangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian rata-rata sampel memenuhi $SE_i = s_i / \sqrt{r}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi simpangan baku $s_i$ dengan akar jumlah ulangan $\sqrt{r}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $s=0{,}10$ dan $r=4$, $SE = 0{,}05$. Untuk menurunkannya menjadi $0{,}025$, diperlukan $r=16$ ulangan. Latihan: hitung $SE$ untuk $s=0{,}12$ dan $r=9$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Propagasi ketidakpastian lanjutan ada di Fisika/Statistika [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panduan memilih $r$ pada Bab 3E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan ulangan dari 2 ke 4 menghilangkan seluruh galat acak [S3].</p>
  </details>
  <details>
  <summary><h3>D. Menandai data ulangan yang menyimpang jauh</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi satu ulangan cacat akibat gangguan sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan kapan mengulang kembali pengukuran satu simpul [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri lonjakan akibat getaran/salah baca</li>
    <li>Pengecekan ulang log eksperimen</li>
    <li>Penggantian titik dengan pengukuran ulang penuh</li>
    <li>Transparansi pencatatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu bacaan berbeda tajam melebihi $3$ kali rentang bacaan lain tanpa sebab fisik wajar, lakukan verifikasi ulang di simpul tersebut [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan bacaan asli di kolom catatan sebelum menggantinya dengan seri ulangan terverifikasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bacaan $(10{,}0;\, 10{,}1;\, 14{,}8)$ menunjukkan potensi salah baca angka puluhan/desimal pada bacaan ketiga. Latihan: sebutkan langkah verifikasi sebelum membuang $14{,}8$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Uji Dixon Q formal berada di cabang Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus data yang tak disukai tanpa mencatat alasannya di log [S3].</p>
  </details>
  <details>
  <summary><h3>E. Tabel ringkas $(x_i, \bar{y}_i, s_i)$ siap interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Format standar penghubung tahap eksperimen ke tahap interpolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi tabel data mentah berulangan ke tabel simpul bersih [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom $x_i$, $\bar{y}_i$, $s_i$, $r$</li>
    <li>Urutan $x_i$ menaik</li>
    <li>Indikator apakah $s_i$ cukup kecil untuk interpolasi</li>
    <li>Peralihan ke Buku 06 bila $s_i$ besar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ringkas $(x_i, \bar{y}_i)$ siap diinterpolasi bila seluruh $x_i$ berbeda dan $s_i$ kecil relatif terhadap beda antar-simpul $|\bar{y}_{i+1}-\bar{y}_i|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $s_i$ terhadap selisih tetangga $|\Delta y|$; jika $s_i \ll |\Delta y|$, interpolasi aman [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\bar{y}_1 = 10{,}0$ ($s=0{,}1$) dan $\bar{y}_2 = 15{,}0$ ($s=0{,}1$), maka $s \ll 5{,}0$ sehingga interpolasi linear/kuadratik sangat aman. Latihan: nilai kelayakan bila $s=2{,}0$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan regresi berbobot berada di Buku 06 / Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok eksperimen Bab 1–4 menuju interpolasi Bab 5 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan interpolasi tepat melewati $\bar{y}_i$ meski sebaran $s_i$ lebih besar dari selisih antar-titik [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Interpolasi Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan melatih metode paling dasar dan paling stabil: menghubungkan dua titik berdekatan dengan garis lurus [S2].</p>
  <details>
  <summary><h3>A. Penurunan rumus interpolasi linear $P_1(x)$</h3></summary>
  <p><strong>Catatan:</strong> Persamaan garis lurus melalui $(x_0, y_0)$ dan $(x_1, y_1)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memakai bentuk Newton maupun rasio sebanding [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan $m = (y_1 - y_0)/(x_1 - x_0)$</li>
    <li>Bentuk $P_1(x) = y_0 + m(x - x_0)$</li>
    <li>Bentuk rata-rata tertimbang $(1-t)y_0 + t y_1$</li>
    <li>Syarat $x_0 \le x \le x_1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $x_0 < x_1$, polinomial interpolasi linear adalah $P_1(x) = y_0 + \frac{y_1 - y_0}{x_1 - x_0}(x - x_0)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari pasangan titik pengapit $x_0 \le x \le x_1$, hitung kemiringan $m$, lalu evaluasi $y_0 + m(x - x_0)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antara $(2, 10)$ dan $(6, 22)$, di $x=3$: $m = 12/4 = 3$, maka $P_1(3) = 10 + 3(3-2) = 13$. Latihan: hitung $P_1(5)$ dan cek nilai antara $10$ dan $22$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi galat orde $h^2$ dibahas khusus di Bab 9A [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Landasan bagi interpolasi kuadratik Bab 6 dan piecewise linear Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik yang tidak mengapit $x$ sehingga berubah menjadi ekstrapolasi [S2].</p>
  </details>
  <details>
  <summary><h3>B. Bentuk parameter $t = (x - x_0)/(x_1 - x_0)$</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan interpolasi menjadi bobot antara $0$ dan $1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P_1(x) = (1-t)y_0 + t y_1$ secara mental [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi relatif $t \in [0, 1]$</li>
    <li>Arti $t=0$ ($y_0$), $t=0{,}5$ (tengah), $t=1$ ($y_1$)</li>
    <li>Uji cepat kewajaran hasil</li>
    <li>Penggunaan di tabel referensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $t = \frac{x - x_0}{x_1 - x_0} \in [0,1]$, berlaku $P_1(x) = (1-t)y_0 + t y_1$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fraksi jarak $t$, lalu ambil campuran bobot $y_0$ dan $y_1$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antara $(10, 40)$ dan $(14, 60)$, titik $x=11$ berada di $t=1/4 = 0{,}25$, sehingga $P_1(11) = 0{,}75(40) + 0{,}25(60) = 45$. Latihan: hitung di $t=0{,}75$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Interpolasi bilinear 2D hanya disebut sebagai perluasan singkat [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan perhitungan tabel cepat Bab 12 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar bobot menjadi $t y_0 + (1-t) y_1$ sehingga hasil condong ke sisi berlawanan [S3].</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi linear sepotong-sepotong (<em>piecewise linear</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan banyak simpul menjadi garis patah berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih segmen pengapit tepat $[x_i, x_{i+1}]$ pada tabel panjang [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi per segmen $[x_i, x_{i+1}]$</li>
    <li>Kontinuitas di tiap simpul</li>
    <li>Kemiringan bisa berubah tajam di simpul</li>
    <li>Stabil terhadap osilasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi <em>piecewise linear</em> memakai garis lurus berbeda pada tiap interval $[x_i, x_{i+1}]$ sehingga tetap kontinu di seluruh $[x_0, x_n]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari indeks $i$ sehingga $x_i \le x \le x_{i+1}$, lalu terapkan rumus Bab 5A hanya pada pasangan itu [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel $(0,0), (2,4), (5,16)$: untuk $x=1$ pakai $[0,2]$ memberi $2$; untuk $x=3$ pakai $[2,5]$ memberi $4 + 4(1) = 8$. Latihan: hitung $x=4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Turunan di simpul tidak kontinu (untuk mulus diperlukan spline kubik) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi gabungan linear-kuadratik Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kemiringan dari ujung awal $(x_0, y_0)$ dan akhir $(x_n, y_n)$ saja [S2].</p>
  </details>
  <details>
  <summary><h3>D. Interpolasi balik (<em>inverse linear interpolation</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mencari nilai $x$ ketika nilai target $y^*$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik rumus linear pada segmen monoton [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat $y_0 \ne y_1$ dan $y^*$ di antara $y_0, y_1$</li>
    <li>Rumus $x = x_0 + \frac{y^* - y_0}{y_1 - y_0}(x_1 - x_0)$</li>
    <li>Aplikasi mencari waktu mencapai suhu/debit target</li>
    <li>Uji substitusi balik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada interval monoton dengan $y_0 \ne y_1$, taksiran balik ialah $x = x_0 + \frac{y^* - y_0}{y_1 - y_0}(x_1 - x_0)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tukar peran $x$ dan $y$ pada segmen yang mengapit $y^*$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(2, 10)$ dan $(6, 22)$, target $y^* = 16$ memberi $x = 2 + (6/12)(4) = 4$. Latihan: cari $x$ untuk $y^* = 19$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Bila tabel tidak monoton, dapat muncul lebih dari satu solusi $x$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Berguna pada pembacaan terbalik tabel kalibrasi Bab 14 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan nilai $y_1 - y_0$ ke nol pada segmen mendatar [S3].</p>
  </details>
  <details>
  <summary><h3>E. Sifat invariansi terhadap pergeseran dan ketelitian</h3></summary>
  <p><strong>Catatan:</strong> Menguji hasil linear tidak melebihi batas $[\min(y_0,y_1), \max(y_0,y_1)]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek cepat kelayakan output interpolasi linear [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat konveks terjaga di antara $y_0$ dan $y_1$</li>
    <li>Kapan interpolasi linear bernilai eksak (fungsi linear)</li>
    <li>Batas galat nol pada garis lurus</li>
    <li>Cek konsistensi urutan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap $x \in [x_0, x_1]$, selalu berlaku $\min(y_0, y_1) \le P_1(x) \le \max(y_0, y_1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan angka hasil selalu berada di dalam rentang kedua nilai $y$ pengapit [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $(x_0,y_0)=(4, 15)$ dan $(x_1,y_1)=(8, 25)$, hasil $P_1(5) = 17{,}5$ berada wajar di dalam $[15, 25]$. Latihan: cek mengapa $P_1(x)$ tidak mungkin menghasilkan $28$ untuk $x\in[4,8]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjamin akurasi tinggi pada kurva melengkung tajam (lihat Bab 6) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju interpolasi kuadratik Bab 6 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima jawaban di luar rentang $[y_0, y_1]$ akibat salah tanda $x - x_0$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Interpolasi Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menaikkan ketelitian ke polinomial derajat dua melalui tiga titik data yang tidak segaris [S2].</p>
  <details>
  <summary><h3>A. Syarat tiga titik unik dan bentuk standar $ax^2+bx+c$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan koefisien parabola lewat sistem linear $3\times 3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menyelesaikan persamaan parabola melalui tiga simpul [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik $(x_0,y_0),(x_1,y_1),(x_2,y_2)$ berbeda</li>
    <li>Sistem linear $a x_i^2 + b x_i + c = y_i$</li>
    <li>Kapan $a=0$ (berubah menjadi garis lurus)</li>
    <li>Bandingkan efisiensi vs Newton/Lagrange</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat tepat satu polinomial berderajat paling tinggi dua yang melewati tiga simpul berbeda $(x_i, y_i)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ketiga titik ke $ax^2+bx+c=y$, eliminasi $c$ terlebih dulu, lalu selesaikan $a$ dan $b$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melalui $(0,1), (1,2), (2,5)$: $c=1$, $a+b=1$, $4a+2b=4$ memberi $a=1, b=0, c=1$, yaitu $P_2(x)=x^2+1$. Latihan: evaluasi $P_2(1{,}5)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk $n > 3$ titik, gunakan bentuk Newton (Bab 7) atau Lagrange (Bab 8) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke Bab 7–8 dan latihan Bab 13 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membentuk parabola dari dua titik saja atau tiga titik dengan dua $x$ identik [S2].</p>
  </details>
  <details>
  <summary><h3>B. Bentuk Newton untuk polinomial kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan satu suku koreksi kelengkungan ke interpolasi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis $P_2(x) = b_0 + b_1(x-x_0) + b_2(x-x_0)(x-x_1)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koefisien $b_0 = y_0$</li>
    <li>$b_1 = (y_1-y_0)/(x_1-x_0)$</li>
    <li>$b_2 = \frac{y_2-y_1}{x_2-x_1} - b_1$ dibagi $(x_2-x_0)$</li>
    <li>Keunggulan bisa dipakai bertahap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk Newton derajat dua menambahkan koreksi $b_2(x-x_0)(x-x_1)$ tepat di atas hasil linear $P_1(x)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_1(x)$ dari dua titik pertama, hitung $b_2$ memakai titik ketiga, lalu tambahkan koreksinya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(0,1),(1,2),(2,5)$: $b_0=1, b_1=1, b_2=(3-1)/(2-0)=1$, memberi $P_2(x)=1+(x)+x(x-1)=x^2+1$. Latihan: hitung koreksi pada $x=1{,}5$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke derajat $n$ ada di Bab 7 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan transisi ke tabel beda terbagi Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih kemiringan dengan $(x_2-x_1)$ bukan $(x_2-x_0)$ saat menghitung $b_2$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Memilih tiga simpul terbaik untuk satu titik target</h3></summary>
  <p><strong>Catatan:</strong> Mana tiga titik dari tabel besar yang memberi galat paling kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih tiga titik pengapit terdekat bagi $x$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih 2 titik kiri + 1 kanan atau 1 kiri + 2 kanan</li>
    <li>Prioritaskan jarak terjauh $|x - x_k|$ paling kecil</li>
    <li>Mengapit $x$ di tengah rentang 3 titik</li>
    <li>Efek mengurangi galat Bab 9B</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga simpul terbaik adalah tiga simpul berurutan yang paling dekat dan mengapit $x$ sedekat mungkin di pusatnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua kandidat jendela 3-titik (misal $[x_1,x_2,x_3]$ vs $[x_2,x_3,x_4]$) lalu pilih yang meminimalkan $|(x-x_a)(x-x_b)(x-x_c)|$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x=2{,}2$ pada simpul $0, 1, 2, 3, 4$, pilih $(1, 2, 3)$ karena $|(2{,}2-1)(2{,}2-2)(2{,}2-3)| = 0{,}192$, jauh lebih kecil dibanding $(0,1,2)$. Latihan: uji untuk $x=2{,}8$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi jarak simpul penuh di luar cakupan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung di Bab 13 dan Bab 18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu mengambil tiga titik paling awal tabel $(x_0, x_1, x_2)$ meski target di ujung kanan [S2].</p>
  </details>
  <details>
  <summary><h3>D. Keunggulan akurasi kuadratik dibanding linear</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua hasil taksiran pada fungsi lengkung (misal $\sin x$ atau $\sqrt{x}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penyusutan galat dari $P_1(x)$ ke $P_2(x)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji pada fungsi diketahui</li>
    <li>Selisih $|P_2(x)-P_1(x)|$ sebagai indikator kelengkungan</li>
    <li>Kapan $P_2$ hampir tidak berbeda dari $P_1$</li>
    <li>Evaluasi biaya hitung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|P_2(x) - P_1(x)|$ kecil terhadap toleransi soal, interpolasi linear sudah cukup [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_1(x)$ dan $P_2(x)$ berdampingan lalu catat besar koreksi kelengkungannya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menaksir $\sqrt{2}$ dari $(1,1)$ dan $(4,2)$ memberi $P_1(2)=1{,}333$ (galat $0{,}081$); menambah $(9,3)$ memberi $b_2 = (1/5 - 1/3)/8 = -1/60$ sehingga $P_2(2) = 1 + 1/3 + 1/30 \approx 1{,}367$ (galat $|1{,}414 - 1{,}367| = 0{,}047$, turun hampir separuh). Latihan: taksir $\sqrt{5}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis orde konvergensi formal berada di Bab 9 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari Bab 17 (gabungan linear-kuadratik) [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung koreksi $b_2$ tetapi lupa menambahkannya ke $P_1(x)$ [S2].</p>
  </details>
  <details>
  <summary><h3>E. Kewaspadaan <em>overshoot</em> pada parabola dekat titik puncak</h3></summary>
  <p><strong>Catatan:</strong> Ketika interpolasi kuadratik melampaui nilai batas fisik data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi lonjakan tak wajar $P_2(x)$ di dekat perubahan curam [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena <em>overshoot</em> di luar $[y_{\min}, y_{\max}]$</li>
    <li>Contoh kurva tangga/monoton</li>
    <li>Mengapa $P_1$ tidak pernah <em>overshoot</em></li>
    <li>Tindakan: kembali ke linear atau tambah titik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari linear, parabola dapat menghasilkan nilai di luar rentang data lokal ($P_2(x) > \max y_i$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan hasil $P_2(x)$ dengan sifat monoton/batas fisik besaran yang dimodelkan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data konsentrasi yang selalu $\ge 0$, bila $P_2$ menghasilkan nilai negatif di celah data landai, turunkan ke interpolasi linear pada segmen itu. Latihan: beri contoh data $(0,0),(1,10),(2,10)$ di $x=1{,}5$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Interpolasi monoton Hermite/PCHIP tidak dibahas mendalam di Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju metode umum Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan prediksi konsentrasi negatif dari parabola tanpa koreksi fisik [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Interpolasi Beda Terbagi Newton</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan bentuk Newton ke derajat sebarang menggunakan rumus rekursif beda terbagi [S2].</p>
  <details>
  <summary><h3>A. Definisi beda terbagi orde ke-$k$</h3></summary>
  <p><strong>Catatan:</strong> Notasi $f[x_i, \dots, x_{i+k}]$ sebagai generalisasi kemiringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beda terbagi orde 0, 1, 2, dan 3 secara rekursif [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde 0: $f[x_i] = y_i$</li>
    <li>Orde 1: $f[x_i,x_{i+1}] = (y_{i+1}-y_i)/(x_{i+1}-x_i)$</li>
    <li>Orde $k$: selisih orde $k-1$ dibagi rentang ujung $x_{i+k}-x_i$</li>
    <li>Simetri terhadap urutan simpul</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda terbagi orde ke-$k$ didefinisikan rekursif sebagai $f[x_i,\dots,x_{i+k}] = \frac{f[x_{i+1},\dots,x_{i+k}] - f[x_i,\dots,x_{i+k-1}]}{x_{i+k} - x_i}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu perhatikan indeks ujung penyebut ($x_{i+k} - x_i$) yang makin melebar tiap kolom orde naik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(1,2),(2,5),(4,17)$: $f[1,2]=3$, $f[2,4]=6$, sehingga $f[1,2,4]=(6-3)/(4-1)=1$. Latihan: tambahkan $(5,26)$ dan hitung $f[1,2,4,5]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Beda terbagi simpul berimpit (Hermite) di luar lingkup Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Landasan langsung tabel Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih orde dua dengan jarak tetangga $(x_{i+1}-x_i)$ alih-alih jarak ujung $(x_{i+k}-x_i)$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Rumus umum polinomial Newton $P_n(x)$</h3></summary>
  <p><strong>Catatan:</strong> Merangkai diagonal teratas tabel beda terbagi menjadi satu polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun $P_n(x)$ dari koefisien diagonal $f[x_0,\dots,x_k]$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $P_n(x) = \sum_{k=0}^n f[x_0,\dots,x_k]\prod_{j=0}^{k-1}(x-x_j)$</li>
    <li>Sifat bertahap (<em>incremental</em>)</li>
    <li>Mudah menambah satu titik baru</li>
    <li>Evaluasi efisien bersarang (Horner)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien polinomial Newton tepat merupakan elemen teratas setiap kolom tabel beda terbagi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis suku derajat 0, lalu tambahkan berturut-turut setiap produk $(x-x_0)\cdots(x-x_{k-1})$ dikali koefisien diagonalnya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 7A: $P_2(x) = 2 + 3(x-1) + 1(x-1)(x-2) = x^2+1$. Di $x=3$, $P_2(3) = 2 + 6 + 2 = 10$. Latihan: cek nilai pada ketiga simpul awal [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis stabilitas floating point orde tinggi dibahas pada Analisis Numerik lanjut [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6B ke derajat $n$ umum [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil elemen baris paling bawah tetapi masih mengalikannya dengan $(x-x_0)$ bukan $(x-x_n)$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menambah simpul baru tanpa menghitung ulang dari awal</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan utama metode Newton dibanding bentuk Lagrange.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaikkan $P_2(x)$ menjadi $P_3(x)$ dengan menambah satu suku saja [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>$P_{k+1}(x) = P_k(x) + f[x_0,\dots,x_{k+1}]\prod_{j=0}^k(x-x_j)$</li>
    <li>Hemat waktu saat data baru masuk</li>
    <li>Cek besarnya suku tambahan</li>
    <li>Penentuan kapan berhenti menambah derajat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan titik baru $(x_{n+1}, y_{n+1})$ hanya menambah satu diagonal bawah di tabel tanpa mengubah koefisien lama [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung satu diagonal beda terbagi baru, tambahkan suku derajat $n+1$ ke $P_n(x)$ sebelumnya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan $(5,26)$ pada Bab 7B: $f[2,4,5]=(9-6)/(5-2)=1$, maka $f[1,2,4,5]=(1-1)/(5-1)=0$, artinya $P_3(x)=P_2(x)=x^2+1$ sudah eksak! Latihan: uji bila $y(5)=30$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode Neville rekursif penuh [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Keunggulan praktis untuk eksperimen bertahap [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh sistem linear dari nol setiap kali ada satu titik tambahan [S2].</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi cepat menggunakan bentuk bersarang (Horner)</h3></summary>
  <p><strong>Catatan:</strong> Mengurangi jumlah perkalian saat menghitung $P_n(x)$ secara manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ulang $P_3(x)$ dalam bentuk kurung bersarang [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $b_0 + (x-x_0)[b_1 + (x-x_1)(b_2 + b_3(x-x_2))]$</li>
    <li>Mulai dari kurung paling dalam</li>
    <li>Minimalisasi operasi kali</li>
    <li>Pencegahan salah urutan tanda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk bersarang mengevaluasi $P_n(x)$ hanya dengan $n$ perkalian dan $2n$ penjumlahan/pengurangan [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Inisialisasi $p = b_n$, lalu ulangi $p \leftarrow p(x - x_k) + b_k$ mundur dari $k=n-1$ sampai $0$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P_2(x) = 2 + (x-1)[3 + 1(x-2)]$ di $x=3$: kurung dalam $3+1(1)=4$, lalu $2+2(4)=10$. Latihan: terapkan untuk $P_3(x)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi kompilator kode berada di Ilmu Komputer [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan efisiensi latihan Bab 13–14 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memasangkan simpul $(x-x_k)$ dengan koefisien $b_k$ saat menyusun kurung [S2].</p>
  </details>
  <details>
  <summary><h3>E. Hubungan beda terbagi dengan turunan ke-$k$</h3></summary>
  <p><strong>Catatan:</strong> Mengapa $f[x_0,\dots,x_k] = f^{(k)}(\xi)/k!$ menghubungkan data dan kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan koefisien beda terbagi kecil sebagai indikasi kurva mulus [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teorema Nilai Rata-Rata untuk beda terbagi</li>
    <li>Orde 1 mendekati $f'$, orde 2 mendekati $f''/2$</li>
    <li>Kriteria berhenti praktis</li>
    <li>Jembatan ke rumus galat Bab 9</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f \in C^k[a,b]$, maka terdapat $\xi \in (a,b)$ sehingga $f[x_0,\dots,x_k] = f^{(k)}(\xi)/k!$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati kolom beda terbagi tertinggi; jika nilainya mendekati nol, polinomial derajat sebelumnya sudah memadai [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $f(x)=x^2+1$, $f''(x)/2 = 1$ sehingga seluruh beda terbagi orde dua tepat $1$ dan orde tiga tepat $0$. Latihan: prediksi nilai kolom orde dua untuk $f(x)=3x^2-2x+7$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal Rolle berulang dirujuk ke buku sumber [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengantar langsung bagi Bab 9 (galat interpolasi) [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pembagi $k!$ saat membandingkan beda terbagi orde dua dengan turunan kedua $f''$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Interpolasi Lagrange</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan formulasi basis simetris Lagrange serta membuktikan keunikannya setara dengan polinomial Newton [S2].</p>
  <details>
  <summary><h3>A. Fungsi basis Lagrange $L_{n,k}(x)$</h3></summary>
  <p><strong>Catatan:</strong> Merancang polinomial bernilai $1$ di simpul $x_k$ dan $0$ di semua simpul lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan mengevaluasi $L_{n,k}(x)$ untuk $n=1$ dan $n=2$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi produk $L_{n,k}(x) = \prod_{j\ne k} \frac{x-x_j}{x_k-x_j}$</li>
    <li>Sifat Kronecker $L_{n,k}(x_i) = \delta_{ik}$</li>
    <li>Derajat setiap basis sama dengan $n$</li>
    <li>Jumlah semua basis $\sum L_{n,k}(x) = 1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis Lagrange ke-$k$ didefinisikan $L_{n,k}(x) = \prod_{j=0, j\ne k}^{n} \frac{x - x_j}{x_k - x_j}$ sehingga bernilai $1$ di $x_k$ dan $0$ di $x_j$ ($j\ne k$) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis pembilang dengan semua $(x-x_j)$ kecuali $j=k$, lalu penyebutnya dengan mengganti $x$ menjadi $x_k$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk simpul $x = [1, 2, 4]$ di $x=3$: $L_0(3)=\frac{(3-2)(3-4)}{(1-2)(1-4)}=-\frac{1}{3}$, $L_1(3)=\frac{(3-1)(3-4)}{(2-1)(2-4)}=1$, $L_2(3)=\frac{(3-1)(3-2)}{(4-1)(4-2)}=\frac{1}{3}$. Cek jumlah: $-1/3+1+1/3=1$. Latihan: evaluasi di $x=2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Formula barysentrik Lagrange dibahas pada Analisis Numerik lanjut [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi Bab 8B–E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Ikut memasukkan faktor $(x-x_k)/(x_k-x_k)$ sehingga terjadi pembagian nol [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menyusun polinomial Lagrange $P_n(x) = \sum y_k L_{n,k}(x)$</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan tiap basis dengan nilai $y_k$ pasangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P_2(x)$ langsung tanpa tabel beda terbagi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan berbobot $y_k L_{n,k}(x)$</li>
    <li>Tidak perlu mengurutkan $x_k$</li>
    <li>Keterbacaan langsung peran tiap $y_k$</li>
    <li>Uji balik di simpul awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial interpolasi Lagrange adalah $P_n(x) = \sum_{k=0}^{n} y_k L_{n,k}(x)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung semua basis $L_k(x)$ pada titik target $x$, cek jumlahnya sama dengan $1$, lalu jumlahkan $y_k L_k(x)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 8A dengan $y = [2, 5, 17]$ di $x=3$: $P_2(3) = 2(-1/3) + 5(1) + 17(1/3) = 5 + 15/3 = 10$ (identik dengan Newton Bab 7B!). Latihan: hitung $P_2(2{,}5)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kurang efisien saat titik baru sering ditambah (gunakan Newton Bab 7C) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pasangan sejajar dari Bab 7B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek $\sum L_k(x) = 1$ sebelum mengalikan dengan $y_k$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Teorema keunikan polinomial interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa bentuk Newton, Lagrange, dan SPL selalu menghasilkan kurva identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa dua metode berbeda wajib memberi angka akhir sama [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti selisih $Q(x) = P(x) - R(x)$ memiliki $n+1$ akar</li>
    <li>Polinomial derajat $\le n$ dengan $n+1$ akar wajib nol identik</li>
    <li>Penggunaan praktis untuk verifikasi silang</li>
    <li>Konfirmasi $P_{\text{Newton}}(x) \equiv P_{\text{Lagrange}}(x)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $n+1$ simpul berbeda, terdapat <em>tepat satu</em> polinomial berderajat $\le n$ yang melewati seluruh titik $(x_k, y_k)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Newton untuk menghitung dan Lagrange pada satu titik sebagai uji silang independen [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bab 7B dan Bab 8B sama-sama menghasilkan $P_2(3) = 10$ dari $(1,2),(2,5),(4,17)$ karena keunikan polinomial. Latihan: buktikan $P_1$ Lagrange identik dengan $P_1$ Bab 5A [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema keunikan tidak berlaku bila dua simpul berimpit [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Jaminan konsistensi Bab 6, 7, dan 8 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perbedaan angka antara Newton dan Lagrange disebabkan sifat kedua metode berbeda [S2].</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan efisiensi Newton vs Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Kapan memilih satu metode dibanding lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode paling tepat sesuai konteks pemakaian [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Newton: unggul saat titik sering bertambah</li>
    <li>Lagrange: unggul saat banyak dataset berbagi simpul $x$ sama</li>
    <li>Uji jumlah operasi aritmetika</li>
    <li>Kepraktisan hitungan tangan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila simpul $x_k$ tetap tetapi $y_k$ berganti-ganti, basis Lagrange $L_k(x)$ cukup dihitung sekali [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih Newton untuk eksplorasi derajat bertahap; pilih Lagrange untuk tabel tetap dengan banyak seri $y$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika lima sensor berbeda diuji pada beban $x=[1,2,4]$ yang sama, cukup hitung $L_k(3)$ satu kali lalu kalikan dengan tiap seri $y$. Latihan: pilih metode terbaik untuk eksperimen yang terus menambah titik [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi vektor GPU berada di Ilmu Komputer [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Membantu keputusan praktis Bab 14–18 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang basis Lagrange dari nol setiap kali derajat dinaikkan [S2].</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi numerik sifat bobot $\sum L_{n,k}(x) = 1$</h3></summary>
  <p><strong>Catatan:</strong> Alat cek cepat paling ampuh saat mengerjakan soal Lagrange.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi salah hitung tanda minus pada basis Lagrange secara instan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji jumlah basis $\sum L_k(x) = 1$</li>
    <li>Gejala bobot melebihi batas wajar saat ekstrapolasi</li>
    <li>Contoh deteksi salah tanda penyebut</li>
    <li>Integrasi ke kebiasaan audit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas $\sum_{k=0}^n L_{n,k}(x) = 1$ berlaku untuk setiap bilangan riil $x$ karena $f(x)=1$ direproduksi eksak [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jumlahkan semua $L_k(x)$ sebelum mengalikan dengan $y_k$; jika jumlah $\ne 1$, segera periksa tanda faktor penyebut [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika basis terbaca $(-1/3, +1, -1/3)$, jumlahnya $+1/3 \ne 1$, langsung mengungkap salah tanda di suku ketiga. Latihan: cek jumlah basis pada $x=1{,}5$ untuk $[1,2,4]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendeteksi tertukarnya dua nilai $y_k$ [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju analisis galat Bab 9 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan $y_k$ tanpa memverifikasi $\sum L_k(x)=1$ [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Galat Interpolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus sisa galat polinomial dan batas atas praktis untuk memperkirakan ketelitian hasil [S2].</p>
  <details>
  <summary><h3>A. Rumus galat interpolasi $E_n(x)$ dan faktor nodal</h3></summary>
  <p><strong>Catatan:</strong> Bentuk sisa $f(x) - P_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\prod (x-x_k)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menafsirkan dua komponen utama galat interpolasi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor turunan $f^{(n+1)}(\xi)/(n+1)!$</li>
    <li>Faktor nodal $\omega(x) = \prod_{k=0}^n (x-x_k)$</li>
    <li>Galat nol tepat di setiap simpul $x_k$</li>
    <li>Peran selang $\xi \in (x_0, x_n)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $f \in C^{n+1}[a,b]$, maka $f(x) - P_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!} \prod_{k=0}^{n}(x - x_k)$ untuk suatu $\xi \in (a,b)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan taksiran batas atas $M = \max |f^{(n+1)}|$ dari evaluasi eksak $|\omega(x)|$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk interpolasi linear ($n=1$) pada $[0, h]$ dengan $M = \max |f''|$, batas galat maksimum di titik tengah $h/2$ ialah $\frac{M}{2}(h/2)^2 = \frac{Mh^2}{8}$. Latihan: hitung batas galat linear $\sin x$ pada $[0, 0{,}2]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti teorema via fungsi bantu Rolle dirujuk penuh ke Burden dkk. [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Landasan bagi Bab 9B–E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus tanda faktorial $(n+1)!$ dari penyebut rumus galat [S2].</p>
  </details>
  <details>
  <summary><h3>B. Batas atas galat linear dan kuadratik berspasi seragam</h3></summary>
  <p><strong>Catatan:</strong> Rumus ringkas $Mh^2/8$ dan $Mh^3/(9\sqrt{3})$ untuk spasi tetap $h$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran langkah $h$ maksimum agar galat memenuhi toleransi $\varepsilon$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Linear: $|E_1(x)| \le M_2 h^2 / 8$</li>
    <li>Kuadratik: $|E_2(x)| \le \frac{M_3 h^3}{9\sqrt{3}}$</li>
    <li>Pencarian $h$ dari toleransi $\varepsilon$</li>
    <li>Pengurangan drastis saat $h$ diperkecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada spasi seragam $h$, memperkecil $h \to h/2$ menurunkan batas galat linear $4\times$ dan kuadratik $8\times$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan pertidaksamaan $M_2 h^2 / 8 \le \varepsilon$ terhadap $h$ untuk merencanakan tabel [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $e^x$ di $[0,1]$ ($M_2 = e \approx 2{,}7183$) dan target $\varepsilon = 0{,}001$: $h \le \sqrt{8(0{,}001)/e} \approx 0{,}054$. Latihan: hitung $h$ jika memakai kuadratik [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku hanya bila fungsi cukup mulus ($C^{n+1}$) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan jarak simpul Bab 3B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membagi $h$ dengan 2 hanya menurunkan galat linear menjadi setengahnya [S2].</p>
  </details>
  <details>
  <summary><h3>C. Mengapa galat membesar tajam saat ekstrapolasi</h3></summary>
  <p><strong>Catatan:</strong> Pertumbuhan cepat faktor nodal $|\prod (x-x_k)|$ di luar $[x_0, x_n]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan ukuran faktor nodal di dalam vs di luar rentang data [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua faktor $(x-x_k)$ searah tanda di luar rentang</li>
    <li>Lonjakan pangkat $|x - x_c|^{n+1}$</li>
    <li>Contoh numerik di $x$ sedikit di luar batas</li>
    <li>Alasan melarang ekstrapolasi jauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $x > x_n$, seluruh suku $(x-x_k)$ bernilai positif sekaligus sehingga $|\omega(x)|$ tumbuh seperti $x^{n+1}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $|\omega(x)|$ di satu titik tengah dan satu titik di luar batas untuk melihat lompatan galat [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada simpul $x=[0, 1, 2]$: di tengah $x=0{,}5$, $|\omega(0{,}5)| = 0{,}375$; di luar $x=3$, $|\omega(3)| = 6$ ($16\times$ lebih besar!). Latihan: cek pada $x=4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis asimptotik fungsi Runge penuh di buku referensi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Bukti kuantitatif dari peringatan Bab 1C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka jarak $1$ satuan di luar $x_n$ seaman jarak $1$ satuan di dalam rentang [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menaksir galat praktis bila rumus $f(x)$ tidak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Memakai selisih $|P_{n+1}(x) - P_n(x)|$ sebagai estimasi praktis galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai ketelitian interpolasi pada data eksperimen murni [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda antara $P_1(x)$ dan $P_2(x)$</li>
    <li>Kaitan dengan beda terbagi orde $n+1$</li>
    <li>Kewaspadaan bila data berderau</li>
    <li>Pelaporan estimasi galat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada data eksperimen mulus tanpa rumus tertutup, $|E_n(x)| \approx |f[x_0,\dots,x_{n+1}] \prod_{k=0}^n (x-x_k)|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung satu tingkat derajat lebih tinggi di titik $x$ yang sama dan pakai selisihnya sebagai taksiran galat [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 6D ($\sqrt{2}$), selisih $|P_2(2) - P_1(2)| = |1{,}367 - 1{,}333| = 0{,}034$ (dengan galat linear aktual $0{,}081$ dan galat kuadratik $0{,}047$). Latihan: terapkan pada $\sqrt{5}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi selisih tidak menjamin batas atas mutlak bila fungsi berosilasi [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7C dan Bab 15 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan galat tepat nol karena rumus $f(x)$ tidak diketahui [S2].</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan galat interpolasi terhadap galat data ukur</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan ketelitian metode terhadap derau sensor $s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari pemborosan menaikkan derajat bila galat alat sudah lebih besar [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat total = galat pemotongan + galat data</li>
    <li>Kapan $s > E_n$ membuat derajat tinggi sia-sia</li>
    <li>Toleransi praktis laboratorium</li>
    <li>Keputusan berhenti di linear/kuadratik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada manfaat menaikkan derajat polinomial apabila batas galat pemotongan $E_n$ sudah jauh di bawah simpangan baku alat $s$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $|P_2 - P_1|$ terhadap ketidakpastian $SE$ alat ukur Bab 4C [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor berderau $s=0{,}1$ dan $|P_2 - P_1| = 0{,}005$, menaikkan ke derajat 3 hanya memperbesar penguatan derau. Latihan: putuskan derajat tepat saat $s=0{,}002$ dan $|P_2 - P_1| = 0{,}05$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Teori <em>smoothing spline</em> dibahas pada Buku 06 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju tabel beda terbagi Bab 10 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan derajat polinomial menjadi 6 untuk mengejar 4 desimal pada data berderau 1 desimal [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Beda Terbagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan penyusunan, pembacaan diagonal, dan audit kesalahan pada tabel beda terbagi Newton [S2].</p>
  <details>
  <summary><h3>A. Tata letak kolom bertingkat tabel beda terbagi</h3></summary>
  <p><strong>Catatan:</strong> Format standar kolom $x_i$, $f[x_i]$, orde 1, orde 2, dan orde 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel beda terbagi rapi tanpa bergeser baris [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan di antara dua baris sebelumnya</li>
    <li>Label penyebut tiap kolom</li>
    <li>Pemberian kotak pada diagonal atas</li>
    <li>Penggunaan kertas berpetak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolom orde ke-$k$ mempunyai $n+1-k$ entri yang dihitung dari dua entri bersebelahan di kolom orde $k-1$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis setiap nilai baru di tengah vertikal antara kedua nilai induknya lalu cantumkan pasangan indeks ujungnya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 4 titik diperlukan kolom orde 0 (4 angka), orde 1 (3 angka), orde 2 (2 angka), dan orde 3 (1 angka). Latihan: buat kerangka kosong untuk 5 titik [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel beda maju/mundur seragam Gregory-Newton secara terpisah [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Alat bantu visual langsung Bab 7 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser baris ke atas secara tidak konsisten sehingga salah memasangkan penyebut $x_j - x_i$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Membaca koefisien diagonal atas dan diagonal bawah</h3></summary>
  <p><strong>Catatan:</strong> Dua cara membaca tabel yang sama untuk titik target di kiri atau kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun polinomial maju (diagonal atas) maupun mundur (diagonal bawah) [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagonal atas: mulai dari $x_0$ (target dekat kiri)</li>
    <li>Diagonal bawah: mulai dari $x_n$ (target dekat kanan)</li>
    <li>Kesesuaian urutan $(x-x_j)$</li>
    <li>Hasil identik keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagonal atas membangun Newton maju $f[x_0]+f[x_0,x_1](x-x_0)+\dots$, sedangkan diagonal bawah membangun Newton mundur [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih diagonal atas bila $x$ dekat $x_0$, atau diagonal bawah bila $x$ dekat $x_n$, agar suku koreksi cepat mengecil [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada simpul $[1,2,4]$ dengan $y=[2,5,17]$, diagonal bawah memberi $17 + 6(x-4) + 1(x-4)(x-2)$, di $x=3$ menghasilkan $17 - 6 - 1 = 10$. Latihan: cek di $x=1$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk pusat Stirling/Bessel berada di Analisis Numerik klasik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka diagonal bawah tetapi tetap mengalikannya dengan $(x-x_0)$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Mendeteksi satu salah catat data dari pola osilasi tabel</h3></summary>
  <p><strong>Catatan:</strong> Trik klasik mendeteksi galat ketik lewat penyebaran tanda selang-seling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak baris yang mengandung salah ketik dari kolom orde dua/tiga [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek galat $\varepsilon$ menyebar menjadi $+\varepsilon, -2\varepsilon, +\varepsilon$</li>
    <li>Pola segitiga penyebaran galat</li>
    <li>Penunjukan baris sumber</li>
    <li>Verifikasi ulang data mentah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu galat $\varepsilon$ pada satu nilai $y_i$ berlipat koefisien binomial dengan tanda berganti-ganti pada kolom beda berikutnya [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari nilai paling ekstrem yang berganti tanda ($+ - +$) di kolom orde 2–3 lalu tarik garis diagonal mundur ke baris $y_i$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data $y=[1,4,9,17,25]$ (satu angka $16$ salah jadi $17$): beda pertama $[3,5,8,8]$, beda kedua $[2,3,0]$ (mencurigakan di baris tengah $x=3$). Latihan: cari salah ketik di $[0,1,8,26,64]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya efektif pada data spasi cukup teratur dan mulus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Alat audit bagi Bab 2D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai kolom orde tiga yang berosilasi tajam tanpa memeriksa baris data sumbernya [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menghitung selisih ketelitian saat menambah satu kolom</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan tabel sampai kolom mana sebelum dihentikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghentikan pembuatan tabel saat kolom baru mendekati derau ukur [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan orde $k$ terhadap nol/derau</li>
    <li>Hindari membuang waktu pada kolom $0{,}000$</li>
    <li>Menyimpan versi ringkas</li>
    <li>Dokumentasi keputusan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh entri kolom orde $k$ bernilai sangat kecil dibanding skala data atau derau ukur, derajat $k-1$ sudah mencukupi [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa magnitudo maksimum tiap kolom baru sebelum memutuskan membuat kolom berikutnya [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila kolom orde 2 bernilai <code>[0.001, -0.001]</code> pada data bernilai ribuan, interpolasi linear sudah sangat presisi. Latihan: tentukan kapan berhenti pada tabel debit [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan derajat berbasis AIC/BIC berada di Statistika [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9E dan Bab 10 [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat tabel sampai kolom ke-6 padahal kolom ke-3 sudah berisi fluktuasi derau acak [S3].</p>
  </details>
  <details>
  <summary><h3>E. Checklist audit akhir tabel beda terbagi</h3></summary>
  <p><strong>Catatan:</strong> Empat uji cepat agar tabel bebas galat aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tabelnya sendiri dengan substitusi satu simpul akhir [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek semua penyebut ($x_{i+k}-x_i$)</li>
    <li>Cek satu simpul $x_n$ pada $P_n$</li>
    <li>Cek konsistensi tanda negatif</li>
    <li>Cek jumlah desimal tersimpan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel terverifikasi apabila $P_n(x_n) = y_n$ tepat (hingga batas pembulatan) memakai koefisien diagonal atas [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan titik paling bawah $x_n$ ke polinomial Newton diagonal atas; bila hasilnya sama dengan $y_n$, hampir pasti seluruh tabel benar [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $P_2(x)=2+3(x-1)+1(x-1)(x-2)$, cek $x_2=4$: $2+3(3)+1(3)(2)=17=y_2$ (lulus!). Latihan: cek tabel 4 titik Anda sendiri [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi perangkat lunak otomatis di luar Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju daftar jebakan Bab 11 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Tidak pernah menguji satu titik ujung ke polinomial hasil tabel [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum Interpolasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum lima kesalahan paling sering terjadi dalam interpolasi polinomial beserta cara mencegahnya [S2].</p>
  <details>
  <summary><h3>A. Salah memakai simpul di luar titik target (ekstrapolasi terselubung)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung menggunakan tiga titik awal padahal $x$ di ujung akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jendela simpul yang mengapit titik target [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala $x$ tidak berada di $[x_a, x_b]$</li>
    <li>Dampak galat membengkak</li>
    <li>Trik cek $x_{\min}^{\text{jendela}} \le x \le x_{\max}^{\text{jendela}}$</li>
    <li>Koreksi cepat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu wajib memenuhi $x_{\min}^{\text{jendela}} \le x \le x_{\max}^{\text{jendela}}$ sebelum mengevaluasi $P_n(x)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan tabel dan lingkari dulu simpul pengapit terdekat sebelum menulis rumus [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada simpul $[10, 20, 30, 40]$, untuk $x=35$ pakai $[20,30,40]$, bukan $[10,20,30]$. Latihan: cek jendela terbaik untuk $x=12$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pembahasan peramalan deret waktu [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Peringatan langsung dari Bab 6C dan Bab 9C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin tiga baris teratas tabel secara mekanis tanpa melihat letak $x$ [S2].</p>
  </details>
  <details>
  <summary><h3>B. Simpul ganda ($x_i = x_j$) menyebabkan pembagian nol</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan dua hasil ulangan di $x$ sama ke rumus Lagrange/Newton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membersihkan simpul kembar memakai perataan Bab 4A [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Munculnya $0$ di penyebut $x_k - x_j$</li>
    <li>Kegagalan keunikan polinomial</li>
    <li>Solusi perataan $\bar{y}_i$</li>
    <li>Kasus nilai $y$ sama vs beda</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Interpolasi fungsi mengharuskan seluruh simpul berbeda; dua nilai $y$ berbeda di satu $x$ bukan sebuah fungsi [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan baris ber-$x$ sama menjadi satu baris rata-rata sebelum memulai interpolasi [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data $(5, 10)$ dan $(5, 12)$ digabung menjadi $(5, 11)$ sebelum dimasukkan ke tabel beda terbagi. Latihan: bersihkan tabel 6 baris dengan dua duplikat [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Interpolasi Hermite (memakai $f'(x)$ saat titik berimpit) di luar Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengingat Bab 2B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus salah satu baris secara acak alih-alih merata-ratakannya [S2].</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan derau data dan memaksa kurva melewati semua titik</h3></summary>
  <p><strong>Catatan:</strong> Gejala <em>overfitting</em> pada interpolasi derajat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan harus beralih ke pencocokan Buku 06 [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva bergetar naik-turun di antara simpul</li>
    <li>Sensitivitas tinggi terhadap 0,1% perubahan $y$</li>
    <li>Alternatif derajat rendah atau <em>least squares</em></li>
    <li>Kriteria pemilih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada data berderau signifikan, interpolasi tepat meneruskan seluruh derau ke dalam prediksi di antara simpul [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah kurva berubah ekstrem di antara dua titik mulus; jika ya, alihkan ke Buku 06 [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menarik polinomial derajat 8 melewati 9 titik bacaan suhu yang berfluktuasi $\pm 0{,}5^\circ$C menciptakan puncak palsu di antara jam ukur. Latihan: sebutkan dua solusi lebih aman [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma <em>least squares</em> lengkap ada di Buku 06 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pengingat Bab 1E dan Bab 9E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira melewati seluruh titik data otomatis berarti model terbaik [S1].</p>
  </details>
  <details>
  <summary><h3>D. Salah tanda pada selisih $(x_k - x_j)$ dan $(x - x_j)$</h3></summary>
  <p><strong>Catatan:</strong> Kekeliruan aljabar paling umum pada perhitungan manual Lagrange/Newton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan dua uji cepat untuk menangkap salah tanda seketika [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji $\sum L_k(x) = 1$</li>
    <li>Uji $P_n(x_n) = y_n$</li>
    <li>Tanda negatif ganda</li>
    <li>Kebiasaan menulis tanda kurung penuh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan satu tanda minus di faktor $(x_k - x_j)$ membalik kontribusi seluruh suku terkait [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji jumlah basis pada Lagrange dan uji titik akhir pada Newton [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menulis $(2-4) = 2$ alih-alih $-2$ merusak nilai $P_2(x)$ sepenuhnya. Latihan: temukan salah tanda pada satu perhitungan contoh Lagrange [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kesalahan kode pemrograman [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum uji Bab 8E dan Bab 10E [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyerahkan jawaban interpolasi tanpa menguji satu simpul pun [S2].</p>
  </details>
  <details>
  <summary><h3>E. Pembulatan dini pada kemiringan dan beda terbagi</h3></summary>
  <p><strong>Catatan:</strong> Memotong $f[x_i, x_{i+1}]$ ke dua desimal sebelum menghitung kolom berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga presisi antara agar beda terbagi orde tinggi tetap sah [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbesaran galat saat dibagi $x_{i+k}-x_i$ kecil</li>
    <li>Aturan simpan $\ge 6$ desimal</li>
    <li>Dampak <em>catastrophic cancellation</em></li>
    <li>Pembulatan hanya di output akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengurangan dua beda terbagi hampir sama yang sudah dibulatkan kehilangan angka penting (<em>cancellation</em>) [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan seluruh desimal di kalkulator/spreadsheet selama menyusun tabel, lalu bulatkan hanya $P_n(x)$ akhir [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $f[1,2]=1{,}2345$ dan $f[2,3]=1{,}2398$ dibulatkan menjadi $1{,}23$ dan $1{,}24$, selisihnya menjadi $0{,}01$ bukan $0{,}0053$ (galat hampir $100\%$!). Latihan: hitung efeknya pada $f[1,2,3]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis galat aritmetika mesin lengkap berada di Analisis Numerik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju latihan Bab 12–13 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan tiap kolom tabel ke 2 angka di belakang koma secara berantai [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Interpolasi Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi lima paket latihan berjenjang untuk mengasah kecepatan interpolasi linear maju dan balik [S3].</p>
  <details>
  <summary><h3>A. Latihan dasar dua titik berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $P_1(x)$ untuk lima pasangan data berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan interpolasi linear secara cepat dan tepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data suhu, tegangan, dan jarak</li>
    <li>Bentuk Newton vs bobot $t$</li>
    <li>Cek berada di $[y_0,y_1]$</li>
    <li>Ketelitian 2–3 desimal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus baku $P_1(x) = y_0 + \frac{y_1-y_0}{x_1-x_0}(x-x_0)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t=(x-x_0)/(x_1-x_0)$ lalu evaluasi $(1-t)y_0+ty_1$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antara $(10, 120)$ dan $(20, 160)$, di $x=13$ ($t=0{,}3$) diperoleh $P_1(13)=132$. Latihan: hitung di $x=17{,}5$ dan $x=11$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku dalam segmen $[x_0, x_1]$ [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 5A–B [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $x_0$ sehingga mengalikan kemiringan dengan $x$ langsung [S2].</p>
  </details>
  <details>
  <summary><h3>B. Latihan pemilihan segmen pada tabel panjang</h3></summary>
  <p><strong>Catatan:</strong> Menemukan interval pengapit $[x_i, x_{i+1}]$ yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengerjakan <em>piecewise linear</em> tanpa salah baris [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel 6–8 baris</li>
    <li>Empat titik target berbeda</li>
    <li>Uji kontinuitas di simpul</li>
    <li>Verifikasi batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan tepat pasangan $x_i \le x \le x_{i+1}$ untuk setiap target $x$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lingkari dua baris pengapit sebelum menulis perhitungan tiap target [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel $(0,0),(2,6),(5,18),(10,48)$: target $x=7$ memakai $[5,10]$, memberi $18 + 6(2) = 30$. Latihan: hitung untuk $x=1$ dan $x=4$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan interpolasi spline [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 5C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memilih $[2,5]$ untuk target $x=7$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Latihan interpolasi balik (<em>inverse</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mencari $x$ dari nilai target $y^*$ pada data monoton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik persamaan linear dengan akurat [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cari waktu atau suhu dari bacaan sensor</li>
    <li>Uji $y^*$ di antara $y_0, y_1$</li>
    <li>Uji substitusi balik</li>
    <li>Catatan satuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus balik $x = x_0 + \frac{y^*-y_0}{y_1-y_0}(x_1-x_0)$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung fraksi di sumbu $y$ lalu proyeksikan ke sumbu $x$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(20^\circ\text{C}, 100\,\Omega)$ dan $(30^\circ\text{C}, 140\,\Omega)$, hambatan $116\,\Omega$ setara suhu $20 + (16/40)(10) = 24^\circ$C. Latihan: cari suhu untuk $130\,\Omega$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk segmen monoton ($y_1 \ne y_0$) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 5D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar pembilang $y^*-y_0$ dengan $y_1-y^*$ [S3].</p>
  </details>
  <details>
  <summary><h3>D. Latihan tabel standar (misal uap atau densitas air)</h3></summary>
  <p><strong>Catatan:</strong> Membaca dan menginterpolasi angka desimal pada tabel fisika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menginterpolasi nilai densitas air pada suhu tak tercantum [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data densitas pada $20, 25, 30^\circ$C</li>
    <li>Presisi 4–5 angka desimal</li>
    <li>Pengecekan tren turun</li>
    <li>Pelaporan satuan $\text{kg/m}^3$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpan seluruh desimal tabel selama pengurangan dan pembagian [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t$ tepat lalu terapkan pada nilai tabel tanpa pembulatan antara [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Densitas air $998{,}2$ ($20^\circ$C) dan $997{,}0$ ($25^\circ$C); di $22^\circ$C ($t=0{,}4$) diperoleh $998{,}2 - 0{,}4(1{,}2) = 997{,}72\,\text{kg/m}^3$. Latihan: hitung untuk $24^\circ$C [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas interpolasi dua variabel tabel uap penuh [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan fisika nyata Bab 5 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat nilai $y$ menurun ketika $x$ meningkat [S1].</p>
  </details>
  <details>
  <summary><h3>E. Latihan verifikasi batas galat linear $Mh^2/8$</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan galat aktual dengan batas atas teoritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan $|E_1(x)| \le M_2 h^2/8$ selalu dipenuhi [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi uji $f(x)=x^2$ dan $\sin x$</li>
    <li>Hitung $M_2 = \max |f''|$</li>
    <li>Bandingkan galat aktual vs batas</li>
    <li>Uji dampak $h/2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk fungsi mulus, galat aktual tidak pernah melampaui $M_2 h^2 / 8$ pada selang $[x_0, x_0+h]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_1$ di titik tengah, kurangi nilai sejati, lalu bandingkan dengan $M_2 h^2/8$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $f(x)=x^2$ di $[1,3]$ ($h=2, M_2=2$), $P_1(2)=5$ vs $f(2)=4$, galat $=1$ tepat sama dengan batas $2(4)/8=1$. Latihan: cek pada $[1, 2]$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila $f''$ diketahui atau ditaksir [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju latihan kuadratik Bab 13 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa faktor $1/8$ sehingga batas terlalu longgar [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Interpolasi Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyusunan $P_2(x)$ menggunakan bentuk SPL, Newton, dan Lagrange secara berdampingan [S2].</p>
  <details>
  <summary><h3>A. Latihan menyelesaikan $P_2(x)$ dengan metode SPL</h3></summary>
  <p><strong>Catatan:</strong> Menemukan koefisien $a, b, c$ dari tiga titik bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan memecahkan parabola baku [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga titik bulat</li>
    <li>Eliminasi $c$ terlebih dulu</li>
    <li>Uji ketiga titik</li>
    <li>Evaluasi titik antara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Parabola $ax^2+bx+c$ unik untuk tiga simpul berbeda [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan ketiga pasangan $(x_i,y_i)$, eliminasi variabel berurutan, lalu uji balik [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melalui $(1, 3), (2, 8), (3, 17)$: diperoleh $P_2(x) = 2x^2 - x + 2$. Latihan: evaluasi $P_2(2{,}5)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak dianjurkan untuk $n \ge 4$ titik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Salah substitusi tanda pada koordinat $x$ negatif [S2].</p>
  </details>
  <details>
  <summary><h3>B. Latihan bentuk Newton dan beda terbagi orde dua</h3></summary>
  <p><strong>Catatan:</strong> Menyusun $P_2(x)$ dari tabel mini tiga baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $b_0, b_1, b_2$ secara cepat [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data spasi tak seragam</li>
    <li>Rumus $b_2$ dengan penyebut $(x_2-x_0)$</li>
    <li>Suku koreksi atas $P_1$</li>
    <li>Uji titik ketiga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $P_2(x)$ sama persis dengan $P_1(x) + b_2(x-x_0)(x-x_1)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tabel mini 3 baris, ambil diagonal atas, lalu evaluasi [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $(0, 2), (1, 5), (3, 17)$: $b_0=2, b_1=3, b_2=(6-3)/(3-0)=1$, sehingga $P_2(x)=2+3x+x(x-1)=x^2+2x+2$. Latihan: hitung $P_2(2)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Perluasan orde 3 ada di Bab 7 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6B dan Bab 7A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $b_2$ dengan $x_2 - x_1 = 2$ bukan $x_2 - x_0 = 3$ [S2].</p>
  </details>
  <details>
  <summary><h3>C. Latihan bentuk Lagrange tiga titik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi $P_2(x)$ langsung pada satu titik $x$ tanpa menyederhanakan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tiga basis $L_0, L_1, L_2$ dan mengecek jumlahnya $=1$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul tak seragam</li>
    <li>Uji $\sum L_k = 1$</li>
    <li>Perkalian bobot $y_k$</li>
    <li>Uji cocok dengan Newton</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $\sum L_k(x) = 1$, $P_2(x) = y_0 L_0(x) + y_1 L_1(x) + y_2 L_2(x)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung langsung ketiga pecahan numerik di titik $x$ target [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Bab 13B di $x=2$: $L_0=-1/3, L_1=1, L_2=1/3$; $P_2(2)=2(-1/3)+5(1)+17(1/3)=10$ (cocok dengan $2^2+2(2)+2=10$). Latihan: hitung di $x=1{,}5$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Basis orde tinggi tidak dibahas rinci [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 8A–B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek jumlah ketiga basis sebelum mengalikan $y_k$ [S2].</p>
  </details>
  <details>
  <summary><h3>D. Latihan memilih tiga titik terbaik dari tabel enam baris</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jendela 3-titik yang meminimalkan faktor nodal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua kandidat jendela sebelum menghitung [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel 6 baris</li>
    <li>Bandingkan $|\omega(x)|$ dua jendela</li>
    <li>Pilih jendela pengapit terbaik</li>
    <li>Bandingkan hasil keduanya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jendela terbaik meminimalkan $|(x-x_a)(x-x_b)(x-x_c)|$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji jendela $[i-1,i,i+1]$ vs $[i,i+1,i+2]$ saat target di antara $x_i$ dan $x_{i+1}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpul $[0, 1, 2, 3, 4, 5]$, target $x=3{,}2$: jendela $(2,3,4)$ memberi $|\omega| = 0{,}192$; jendela $(3,4,5)$ memberi $0{,}288$. Maka pilih $(2,3,4)$. Latihan: uji target $x=3{,}7$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai <em>cubic spline</em> [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Latihan Bab 6C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jendela paling tepi saat target dekat pusat [S2].</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan hasil linear vs kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menilai besarnya koreksi kelengkungan dan bahaya <em>overshoot</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memutuskan apakah $P_2$ lebih baik daripada $P_1$ pada tiga data uji [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $P_1(x)$ dan $P_2(x)$ berdampingan</li>
    <li>Catat selisih $|P_2-P_1|$</li>
    <li>Periksa apakah terjadi <em>overshoot</em></li>
    <li>Kesimpulan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan model akhir mempertimbangkan baik pengurangan galat maupun kewajaran fisik kurva [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan $P_1$, $P_2$, dan satu kalimat penilaian fisik [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(0,0),(1,1),(2,4)$ di $x=1{,}5$: $P_1=2{,}5$, $P_2=2{,}25$ (koreksi $-0{,}25$, tepat menyamai $1{,}5^2$). Latihan: uji pada data mendatar $(0,0),(1,5),(2,5)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 13 menuju kalibrasi alat Bab 14 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 5–8 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan peringatan <em>overshoot</em> saat memilih parabola [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal Cerita Kalibrasi Alat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh alur eksperimen dan interpolasi pada kalibrasi sensor termistor/tekanan [S3].</p>
  <details>
  <summary><h3>A. Merancang titik uji kalibrasi terhadap standar acuan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan 5 titik acuan pada rentang kerja alat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun protokol kalibrasi berulangan ($r=3$) [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Standar acuan terkalibrasi</li>
    <li>Rentang $[x_{\min}, x_{\max}]$</li>
    <li>Minimal 3 ulangan tiap titik</li>
    <li>Pencegahan <em>drift</em> suhu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kalibrasi memetakan pembacaan mentah sensor ($x$) ke nilai fisik benar ($y$) [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rencanakan titik uji merata ditambah satu titik uji cek di tengah yang tidak dipakai membuat kurva [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor tekanan 0–100 kPa diuji pada $0, 25, 50, 75, 100$ kPa dengan 3 ulangan acak, ditambah satu titik cek di $40$ kPa. Latihan: rancang untuk sensor suhu $0$–$120^\circ$C [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Sertifikasi metrologi resmi di luar Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 3 dan Bab 4 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan seluruh titik untuk interpolasi tanpa menyisakan satu titik uji cek [S3].</p>
  </details>
  <details>
  <summary><h3>B. Mengolah ulangan dan memeriksa bias titik nol</h3></summary>
  <p><strong>Catatan:</strong> Merata-ratakan bacaan serta memisahkan <em>zero offset</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\bar{y}_i, s_i$ dan mengoreksi geseran nol [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata tiap simpul</li>
    <li>Uji bacaan saat masukan nol</li>
    <li>Pengurangan bias konstan</li>
    <li>Verifikasi stabilitas $s_i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koreksi <em>offset</em> menggeser seluruh bacaan sebesar $-b_0$ agar titik nol sesuai acuan [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa titik $0$ terlebih dulu sebelum menyusun tabel beda terbagi kalibrasi [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika saat $0$ kPa sensor konsisten membaca $1{,}2$ mV, maka nilai terkalibrasi dikurangi <em>offset</em> $1{,}2$ mV sebelum interpolasi. Latihan: hitung ulang 3 titik setelah koreksi <em>offset</em> [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Kompensasi suhu otomatis mikrokontroler di luar Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 1D dan Bab 4A–B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan <em>offset</em> nol sehingga seluruh hasil bacaan bias tetap [S3].</p>
  </details>
  <details>
  <summary><h3>C. Membangun kurva kalibrasi linear vs kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Menaksir nilai benar di antara dua titik kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan akurasi $P_1$ dan $P_2$ pada titik uji cek [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $P_1(40)$ dan $P_2(40)$</li>
    <li>Bandingkan dengan nilai standar</li>
    <li>Pilih derajat paling efisien</li>
    <li>Catat galat maksimum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva kalibrasi dipilih dari metode berderajat terendah yang galatnya di bawah toleransi instrumen [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji prediksi di titik cek independen ($x_{\text{cek}}$) untuk menilai performa nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kalibrasi $(0,0),(50,2{,}4),(100,5{,}0)$ V: di $x=40$, $P_1$ memberi $1{,}92$ V; $P_2$ memberi $1{,}904$ V. Bandingkan keduanya terhadap standar terukur $1{,}905$ V ($P_2$ menang jelas). Latihan: uji di $x=75$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pencocokan kurva global polinomial ada di Buku 06 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5–6 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode semata dari teori tanpa mengujinya pada satu titik cek independen [S2].</p>
  </details>
  <details>
  <summary><h3>D. Pembacaan balik (<em>inverse</em>) saat sensor dipakai di lapangan</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi tegangan terbaca di lapangan kembali menjadi tekanan kPa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan interpolasi balik linear atau kuadratik pada tabel kalibrasi [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tukar peran $(V \to \text{kPa})$</li>
    <li>Pastikan kurva monoton</li>
    <li>Cek rentang sah</li>
    <li>Pelaporan satu angka + toleransi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sensor monoton, tabel balik $(y_i, x_i)$ memungkinkan konversi langsung dari sinyal listrik ke besaran fisik [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan interpolasi balik pada segmen yang mengapit sinyal lapangan $y^*$ [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $(25, 1{,}20)$ dan $(50, 2{,}40)$ (kPa, V), maka sinyal lapangan $1{,}68$ V setara $25 + (0{,}48/1{,}20)(25) = 35$ kPa. Latihan: cari tekanan untuk $2{,}10$ V [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pemecahan akar kuadratik numerik lanjutan [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan sinyal lapangan $6{,}0$ V (di luar rentang uji $0$–$5{,}0$ V) tanpa peringatan [S3].</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi laporan kalibrasi ringkas</h3></summary>
  <p><strong>Catatan:</strong> Satu lembar bukti hasil kalibrasi siap dipakai di lab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun laporan berisi tabel data, rumus interpolasi, batas rentang, dan galat uji [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang kalibrasi sah</li>
    <li>Metode interpolasi terpilih</li>
    <li>Galat pada titik cek</li>
    <li>Tanggal dan kondisi uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan kalibrasi lengkap menyatakan rentang valid $[x_{\min}, x_{\max}]$, metode, serta taksiran ketidakpastian [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ringkas semua hasil dalam satu tabel standar disertai catatan larangan ekstrapolasi [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan mencantumkan: 'Rentang 0–100 kPa, kuadratik Newton, galat titik cek $0{,}001$ V ($\approx 0{,}02$ kPa), dilarang ekstrapolasi.' Latihan: buat ringkasan untuk sensor suhu [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 14 menuju menaksir nilai antara Bab 15 [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan menyeluruh Bab 1–13 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengedarkan tabel kalibrasi tanpa mencantumkan batas maksimum rentang ujinya [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir Nilai Antara</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan estimasi cepat dan verifikasi kewajaran ketika membaca tabel di antara dua baris [S2].</p>
  <details>
  <summary><h3>A. Estimasi mental cepat memakai proporsi titik tengah</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan $y$ di seperempat, setengah, atau tiga perempat segmen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir nilai antara dalam hitungan detik tanpa kalkulator [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Titik tengah $(y_0+y_1)/2$</li>
    <li>Seperempat dan tiga perempat</li>
    <li>Koreksi kelengkungan kasar</li>
    <li>Uji batas wajar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik tengah linear ialah $\frac{y_0+y_1}{2}$, sedangkan koreksi parabola pada tengah $[x_0,x_2]$ mendekati $-\frac{1}{8}\Delta^2 y$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan posisi relatif $t$ secara kasar lalu bulatkan ke $0{,}25, 0{,}5$, atau $0{,}75$ untuk uji kewajaran awal [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antara $(10, 80)$ dan $(20, 120)$, nilai $x=15$ tepat di $100$ dan $x=12{,}5$ di $90$. Latihan: taksir mental di $x=18$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan hitungan presisi laporan akhir [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Pendamping mental Bab 5B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak angka melampaui salah satu nilai pengapit [S3].</p>
  </details>
  <details>
  <summary><h3>B. Menilai kelengkungan dari beda pertama dan kedua</h3></summary>
  <p><strong>Catatan:</strong> Membaca apakah kurva cekung ke atas, ke bawah, atau hampir lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah hasil linear akan lebih besar atau lebih kecil dari nilai asli [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda kedua positif (cekung atas): linear terlalu tinggi</li>
    <li>Beda kedua negatif (cekung bawah): linear terlalu rendah</li>
    <li>Beda kedua nol: linear eksak</li>
    <li>Penggunaan praktis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada fungsi cekung atas ($f'' > 0$), garis tali busur $P_1(x)$ selalu berada di <em>atas</em> kurva sejati $f(x)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat tanda beda kedua di sekitar segmen untuk segera tahu arah bias interpolasi linear [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena $f(x)=x^2$ cekung ke atas, interpolasi linear di antara $(2,4)$ dan $(4,16)$ memberi $P_1(3)=10 > 9$ (terlalu tinggi). Latihan: cek arah bias untuk $\sqrt{x}$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis infleksi kalkulus dibahas di Calculus [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Intuisi visual Bab 9A [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira interpolasi linear selalu memberi nilai terlalu rendah pada semua kurva [S2].</p>
  </details>
  <details>
  <summary><h3>C. Mengapit nilai antara menggunakan dua metode berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memakai $P_1$ dan $P_2$ untuk membentuk rentang perkiraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan taksiran sekaligus indikator ketelitian dari selisih keduanya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $P_1$ dan $P_2$</li>
    <li>Catat rentang perubahan</li>
    <li>Taksiran galat $\approx |P_2-P_1|$</li>
    <li>Kapan menambah $P_3$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $|P_2(x) - P_1(x)|$ berfungsi sebagai indikator perubahan orde lokal di titik $x$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika selisih $|P_2 - P_1|$ kecil terhadap toleransi soal, berhenti; jika besar, periksa apakah perlu merapatkan data [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Antara $P_1=10{,}0$ dan $P_2=9{,}1$ (selisih $0{,}9$ cukup besar), ada kelengkungan kuat sehingga perlu memverifikasi $P_2$ atau menambah simpul tengah. Latihan: tafsirkan jika $P_1=10{,}0$ dan $P_2=9{,}98$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan interval kepercayaan probabilistik [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 9D [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih besar antara $P_1$ dan $P_2$ sebagai hal normal tanpa diselidiki [S2].</p>
  </details>
  <details>
  <summary><h3>D. Menaksir laju perubahan lokal (kemiringan) di antara simpul</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pendekatan $f'(x)$ dari beda pertama dan polinomial kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir kecepatan/kemiringan di titik antara dua data [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda maju/mundur/pusat</li>
    <li>Kemiringan dari turunan $P_2'(x)$</li>
    <li>Perbedaan akurasi beda pusat</li>
    <li>Satuan turunan $y/x$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Turunan interpolasi linear $P_1'$ konstan di segmen, sedangkan $P_2'(x) = b_1 + b_2(2x - x_0 - x_1)$ berubah linear [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan turunan $P_2'(x)$ di titik antara agar mendapat laju perubahan yang jauh lebih halus daripada beda maju [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari $(1,1),(2,4),(3,9)$ ($b_1=3, b_2=1$), $P_2'(x) = 3 + (2x-3) = 2x$; di $x=2$, laju tepat $4$. Latihan: hitung $P_2'(1{,}5)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Diferensiasi numerik tingkat tinggi (ekstrapolasi Richardson) di Analisis Numerik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan ke cabang Calculus [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan satuan turunan ($\text{unit } y / \text{unit } x$) saat melaporkannya [S2].</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi kewajaran terhadap batas fisik masalah</h3></summary>
  <p><strong>Catatan:</strong> Validasi terakhir sebelum angka masuk ke keputusan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring hasil interpolasi yang melanggar hukum kekekalan/batas positif [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek tanda positif (massa, debit, konsentrasi)</li>
    <li>Cek batas atas (efisiensi $\le 100\%$)</li>
    <li>Cek monotonisitas fisik</li>
    <li>Tindakan koreksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil interpolasi sah secara fisik bila mematuhi batas domain alami besaran target [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan output numerik dengan kendala fisik; bila melanggar, turunkan derajat atau periksa simpul [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika efisiensi mesin pada tiga titik $[0{,}90; 0{,}98; 0{,}95]$ menghasilkan prediksi kuadratik $1{,}02$ ($102\%$), itu melanggar batas fisik $100\%$. Latihan: saran perbaikan terbaik untuk kasus ini [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 15 menuju keputusan teknis Bab 16 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6E [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan prediksi efisiensi $102\%$ ke dokumen desain [S3].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Interpolasi dan Keputusan Teknis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan bagaimana ketelitian interpolasi memengaruhi pilihan desain, ambang keselamatan, dan biaya [S1].</p>
  <details>
  <summary><h3>A. Membandingkan risiko kurang taksir vs lebih taksir</h3></summary>
  <p><strong>Catatan:</strong> Dampak asimetris galat interpolasi pada keputusan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan margin aman berdasarkan batas galat $E_n$ [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Margin keselamatan berbasis $E_n$</li>
    <li>Efek kurang taksir kapasitas pompa</li>
    <li>Efek lebih taksir biaya</li>
    <li>Pelaporan nilai nominal + batas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai desain konservatif ditetapkan sebagai $y_{\text{desain}} = P_n(x) \pm E_{\max}$ sesuai arah risiko [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah risiko lebih bahaya bila nilai asli lebih tinggi atau lebih rendah dari taksiran, lalu terapkan margin [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika hasil interpolasi debit banjir $42\,\text{m}^3/\text{s}$ dengan taksiran galat $\pm 2\,\text{m}^3/\text{s}$, gunakan $44\,\text{m}^3/\text{s}$ untuk desain tanggul. Latihan: tentukan nilai aman bila mengestimasi daya tahan kabel [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis keandalan probabilistik di luar Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 9 ke keputusan nyata [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai angka interpolasi pas-pasan sebagai batas desain tanpa margin galat [S1].</p>
  </details>
  <details>
  <summary><h3>B. Menentukan nilai ambang (<em>threshold</em>) via interpolasi balik</h3></summary>
  <p><strong>Catatan:</strong> Mencari titik operasi maksimum sebelum parameter melampaui batas izin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas masukan $x_{\text{batas}}$ dari $y_{\text{izin}}$ [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas suhu/tekanan izin</li>
    <li>Interpolasi balik linear aman</li>
    <li>Pengecekan sisi konservatif</li>
    <li>Peringatan saat dekat ujung rentang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ambang $x_{\text{batas}}$ memenuhi $P_n(x_{\text{batas}}) = y_{\text{izin}}$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan interpolasi balik pada segmen yang mengapit $y_{\text{izin}}$ lalu uji substitusi kembali [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika batas tegangan izin tercapai di antara beban $40$ kN ($180$ MPa) dan $50$ kN ($230$ MPa) dengan batas $200$ MPa, diperoleh beban aman $44$ kN. Latihan: cek nilai tegangan di $44$ kN [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti uji beban destruktif standar [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5D dan Bab 12C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan beban aman $44{,}8$ kN ke atas menjadi $45$ kN hingga melewati batas izin [S3].</p>
  </details>
  <details>
  <summary><h3>C. Keputusan menambah pengukuran baru vs memakai data ada</h3></summary>
  <p><strong>Catatan:</strong> Kapan biaya uji lab tambahan sepadan dengan pengurangan galat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $|P_2-P_1|$ terhadap sensitivitas biaya proyek [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tambahan satu titik ukur</li>
    <li>Penghematan dari berkurangnya margin galat</li>
    <li>Identifikasi celah data terlebar</li>
    <li>Prioritas titik baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengukuran tambahan di titik tengah $x_m = (x_i+x_{i+1})/2$ dibenarkan bila nilai pengurangan risiko melampaui biaya uji [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tempatkan satu titik baru di selang ber-selisih $|P_2 - P_1|$ paling besar untuk hasil paling efisien [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika ketidakpastian $2\,\text{m}^3/\text{s}$ memaksa pembesaran beton senilai Rp50 juta sementara satu uji debit hanya Rp3 juta, penambahan titik ukur jelas menguntungkan. Latihan: pilih lokasi titik baru terbaik pada tabel 4 baris [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis nilai informasi Bayesian berada di Statistika Lanjut [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Terkait Bab 3B [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah titik uji di area yang sudah rapat alih-alih di celah paling lebar [S1].</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi asumsi agar keputusan dapat diaudit ulang</h3></summary>
  <p><strong>Catatan:</strong> Menyimpan tabel asal, pilihan metode, dan batas berlaku di laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun jejak audit perhitungan interpolasi dalam lima baris [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Versi tabel dan tanggal ambil</li>
    <li>Simpul yang dipakai</li>
    <li>Metode dan derajat polinomial</li>
    <li>Taksiran galat dan batas berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil interpolasi dapat direproduksi bila $(x_k, y_k)$, metode, dan target $x$ dicatat lengkap [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lampirkan daftar simpul yang benar-benar dipakai di samping setiap angka hasil akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Catatan ringkas: 'Taksiran $x=35$: linear pada $(30; 12{,}4)$ dan $(40; 18{,}0)$ memberi $15{,}2$ (tabel v2).' Latihan: lengkapi format audit untuk satu nilai kuadratik [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Sistem manajemen dokumen mutu eksternal di luar buku [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan Bab 18 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka hasil interpolasi tanpa menyebutkan baris tabel sumbernya [S3].</p>
  </details>
  <details>
  <summary><h3>E. Kriteria transisi ke Buku 06 (pencocokan galat)</h3></summary>
  <p><strong>Catatan:</strong> Kapan masalah sudah melewati wilayah interpolasi Buku 05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali tiga sinyal untuk berpindah ke pencocokan kurva [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derau data besar ($s$ tinggi)</li>
    <li>Jumlah titik sangat banyak ($n > 15$)</li>
    <li>Butuh rumus global sederhana sepanjang rentang</li>
    <li>Kebutuhan uji statistik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan Buku 06 apabila data mengandung derau berarti atau dibutuhkan satu model sederhana berparameter sedikit untuk banyak titik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa rasio $s/|\Delta y|$ dan jumlah titik $n$ sebelum memaksakan interpolasi [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 50 titik sensor harian yang berfluktuasi acak, pencocokan <em>least squares</em> Buku 06 jauh lebih berguna dibanding polinomial derajat 49. Latihan: putuskan Buku 05 vs 06 untuk dua kasus baru [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Detail metode <em>least squares</em> menjadi isi Buku 06 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju gabungan Bab 17 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyusun interpolasi tunggal derajat tinggi untuk puluhan data sensor berderau [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gabungan Linear dan Kuadratik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih strategi hibrida: memakai linear di zona lurus/aman dan kuadratik di zona melengkung tajam [S2].</p>
  <details>
  <summary><h3>A. Pemetaan segmen lurus vs segmen melengkung</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kolom beda kedua untuk membagi tabel menjadi zona linear dan kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan sub-rentang berdasarkan besar $|\Delta^2 y|$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung beda kedua sepanjang tabel</li>
    <li>Zona $|\Delta^2 y|$ kecil: linear cukup</li>
    <li>Zona $|\Delta^2 y|$ besar: naikkan ke kuadratik</li>
    <li>Peta warna/label tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang $|P_2 - P_1| \le \varepsilon$ memisahkan zona linear dari zona yang memerlukan koreksi kuadratik [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap segmen <code>[L]</code> (linear) atau <code>[K]</code> (kuadratik) sebelum memproses banyak titik target [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada kurva kalibrasi yang lurus di $0$–$60$ namun melengkung di $60$–$100$, cukup gunakan linear di bawah $60$ dan kuadratik di atas $60$. Latihan: tandai zona pada 6 titik contoh [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Metode adaptif otomatis penuh (spline kubik) dirujuk ke buku numerik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5C dan Bab 6D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus kuadratik di zona yang jelas sudah lurus sempurna tanpa manfaat tambahan [S2].</p>
  </details>
  <details>
  <summary><h3>B. Menjaga kontinuitas di titik sambung antar-segmen</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kedua segmen bertemu persis di simpul bersama $x_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai kiri dan kanan sama di titik peralihan [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai batas kiri $P_1(x_s) = y_s$</li>
    <li>Nilai batas kanan $P_2(x_s) = y_s$</li>
    <li>Mengapa lonjakan nilai tidak terjadi</li>
    <li>Peringatan kemiringan bisa sedikit patah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kedua polinomial interpolasi melewati $(x_s, y_s)$, fungsi gabungan otomatis kontinu di $x_s$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kedua potongan tepat di $x_s$ untuk memastikan nilai sama persis $y_s$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika segmen $[0,2]$ linear dan $[2,4,6]$ kuadratik sama-sama memakai $(2, 5)$, keduanya bertemu tepat di $5$. Latihan: bandingkan kemiringan kiri dan kanan di $x=2$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kontinuitas turunan pertama ($C^1$) membutuhkan spline kubik/Hermite [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5C [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai dua titik tidak bersebelahan sehingga muncul lompatan di titik sambung [S2].</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan selisih $|P_2-P_1|$ sebagai sakelar otomatis</h3></summary>
  <p><strong>Catatan:</strong> Aturan sederhana menentukan metode pada tiap titik target $x$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur keputusan 2 langkah secara konsisten [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung $P_1(x)$ lebih dulu</li>
    <li>Hitung koreksi $b_2(x-x_0)(x-x_1)$</li>
    <li>Jika kecil, cukup $P_1$; jika besar, terima $P_2$</li>
    <li>Uji <em>overshoot</em></li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $|b_2(x-x_0)(x-x_1)| \le \varepsilon$, koreksi kuadratik tidak signifikan sehingga $P_1$ sudah memadai [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung suku koreksi terlebih dahulu sebelum mengevaluasi apakah perlu beralih ke kuadratik [S2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila toleransi $\varepsilon = 0{,}05$ dan koreksi kuadratik di $x$ hanya $0{,}01$, hasil linear diterima. Jika koreksi $0{,}28$ dan bebas <em>overshoot</em>, terima $P_2$. Latihan: terapkan pada dua titik uji [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas toleransi adaptif integrasi numerik [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6B dan Bab 9D [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji <em>overshoot</em> ketika menerima $P_2$ [S3].</p>
  </details>
  <details>
  <summary><h3>D. Menghindari <em>overshoot</em> dengan kembali ke linear (<em>fallback</em>)</h3></summary>
  <p><strong>Catatan:</strong> Pengaman praktis ketika parabola melampaui batas fisik lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan <em>fallback</em> ke $P_1(x)$ secara konsisten [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Deteksi keluar dari $[y_{\min}, y_{\max}]$ lokal</li>
    <li>Cek pelanggaran sifat monoton</li>
    <li>Ganti kembali ke $P_1(x)$</li>
    <li>Catat alasan di log</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan <em>fallback</em> mengembalikan taksiran ke $P_1(x)$ setiap kali $P_2(x)$ melanggar batas fisik atau monotonisitas tegas [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan satu cek <code>if P2 di luar batas: pakai P1</code> pada lembar kerja Anda [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada data konsentrasi monoton $(0,0), (1,8), (2,8)$, $P_2(1{,}5)=9$ (melampaui batas 8); aturan <em>fallback</em> mengembalikannya ke $P_1(1{,}5)=8$. Latihan: terapkan pada $(0,0),(1,1),(2,1)$ [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Filter monotonisasi PCHIP berada di luar lingkup Buku 05 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Mengokohkan Bab 6E [S2].</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan nilai melampaui batas fisik hanya demi mempertahankan derajat dua [S3].</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan tabel panduan pemilihan linear vs kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Satu tabel keputusan cepat untuk seluruh jenis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi hibrida tepat dalam satu lirikan [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Baris data lurus ($\Delta^2 y \approx 0$)</li>
    <li>Baris data melengkung mulus</li>
    <li>Baris dekat batas fisik/berderau</li>
    <li>Baris banyak titik ($n>15$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode merangkum tiga kriteria: kelengkungan, tingkat derau, dan batas fisik [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini sebagai panduan awal sebelum mengerjakan kajian kasus Bab 18 [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Data debit sungai yang naik tajam di muka air tinggi ditangani kuadratik di bagian atas dan linear di bagian rendah. Latihan: klasifikasikan tiga profil tabel fisika [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Bab 17 menuju kasus akhir Bab 18 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis Bab 5–16 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu aturan kaku untuk semua bentuk data tanpa memeriksa profil kelengkungannya [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Tabel Debit Sungai</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyatukan penyusunan tabel, interpolasi linear, kuadratik Newton, Lagrange, dan analisis galat pada kurva debit sungai (<em>rating curve</em>) [S2].</p>
  <details>
  <summary><h3>A. Penyusunan tabel tinggi muka air ($h$) vs debit ($Q$)</h3></summary>
  <p><strong>Catatan:</strong> Merapikan data hasil pengukuran lapangan menjadi tabel simpul bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merata-ratakan ulangan dan mengecek urutan $h_i$ menaik [S3].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data $h$ (m) dan $Q$ ($\text{m}^3/\text{s}$)</li>
    <li>Uji simpul unik dan urut</li>
    <li>Periksa kerapatan jarak $\Delta h$</li>
    <li>Kesiapan tabel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva debit (<em>stage-discharge</em>) memetakan tinggi muka air $h$ ke debit sungai $Q(h)$ yang monoton naik [S3].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan $h_i$ menaik, gabungkan ulangan di $h$ sama, dan catat jarak $\Delta h_i$ antar-simpul [S1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel bersih: $(0{,}5;\, 4{,}0)$, $(1{,}0;\, 11{,}0)$, $(1{,}5;\, 22{,}0)$, $(2{,}5;\, 56{,}0)$, $(3{,}5;\, 108{,}0)$ (m, $\text{m}^3/\text{s}$). Spasi tidak seragam ($0{,}5; 0{,}5; 1{,}0; 1{,}0$). Latihan: cek sifat monoton naik [S3].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan hidraulika penampang saluran penuh berada di Teknik Sipil [S3].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan penuh Bab 2 dan Bab 4 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus spasi seragam pada tabel yang jaraknya berubah dari $0{,}5$ ke $1{,}0$ m [S2].</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi linear untuk membaca debit di $h = 2{,}0$ m</h3></summary>
  <p><strong>Catatan:</strong> Estimasi cepat tahap pertama pada segmen $[1{,}5;\, 2{,}5]$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P_1(2{,}0)$ dan mengenali arah biasnya [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih segmen $[1{,}5;\, 2{,}5]$</li>
    <li>Titik tengah $t = 0{,}5$</li>
    <li>Hitung $P_1(2{,}0)$</li>
    <li>Arah bias cekung ke atas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena kurva debit sungai umumnya cekung ke atas ($Q \propto h^p, p>1$), interpolasi linear cenderung sedikit <em>terlalu tinggi</em> [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata pada titik tengah $[1{,}5; 2{,}5]$ lalu catat arah biasnya [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada segmen $(1{,}5; 22)$ dan $(2{,}5; 56)$, nilai $h=2{,}0$ memberi $P_1(2{,}0) = (22+56)/2 = 39{,}0\,\text{m}^3/\text{s}$. Latihan: hitung $P_1(1{,}25)$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mengoreksi kelengkungan parabola (lihat subbab C) [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 5A–B dan Bab 15B [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menjadikan $39{,}0\,\text{m}^3/\text{s}$ sebagai angka pasti tanpa cek kelengkungan [S2].</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi kuadratik Newton pada $h = 2{,}0$ m</h3></summary>
  <p><strong>Catatan:</strong> Meningkatkan ketelitian memakai tiga simpul terbaik $(1{,}0; 1{,}5; 2{,}5)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel beda terbagi mini dan menghitung $P_2(2{,}0)$ [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih tiga titik $(1{,}0;11), (1{,}5;22), (2{,}5;56)$</li>
    <li>Hitung $f[1{,}0;1{,}5]=22, f[1{,}5;2{,}5]=34$</li>
    <li>Hitung $b_2 = (34-22)/(2{,}5-1{,}0)=8$</li>
    <li>Evaluasi $P_2(2{,}0)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Polinomial Newton adalah $P_2(h) = 11 + 22(h-1{,}0) + 8(h-1{,}0)(h-1{,}5)$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $P_2$ di $h=2{,}0$ dan bandingkan koreksinya terhadap $P_1(2{,}0)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di $h=2{,}0$: $P_2(2{,}0) = 11 + 22(1{,}0) + 8(1{,}0)(0{,}5) = 37{,}0\,\text{m}^3/\text{s}$ (koreksi $-2{,}0$ dari $P_1=39{,}0$, sesuai prediksi bias cekung atas!). Latihan: cek $P_2(2{,}5)=56$ [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum daya empiris $Q=ah^b$ via regresi log-log ada di Buku 06 [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 7A–B dan Bab 10 [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $b_2$ dengan $1{,}0$ bukan $1{,}5$ ($2{,}5 - 1{,}0$) [S2].</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang dengan Lagrange dan evaluasi batas risiko</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan $P_{\text{Lagrange}}(2{,}0) = 37{,}0$ serta menilai bahaya ekstrapolasi $h=4{,}5$ m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil dan memperingatkan larangan ekstrapolasi banjir [S2].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung tiga basis $L_k(2{,}0)$</li>
    <li>Cek $\sum L_k = 1$</li>
    <li>Cocokkan $P_2(2{,}0) = 37{,}0$</li>
    <li>Peringatan ekstrapolasi di $h=4{,}5$ m</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunikan polinomial menjamin $P_{\text{Lagrange}}(2{,}0) = P_{\text{Newton}}(2{,}0) = 37{,}0\,\text{m}^3/\text{s}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung basis Lagrange pada $h=2{,}0$ sebagai uji silang lalu cantumkan margin aman pada laporan [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $(1{,}0; 1{,}5; 2{,}5)$ di $h=2{,}0$: $L_0 = \frac{(0{,}5)(-0{,}5)}{(-0{,}5)(-1{,}5)} = -\frac{1}{3}$, $L_1 = \frac{(1{,}0)(-0{,}5)}{(0{,}5)(-1{,}0)} = 1$, $L_2 = \frac{(1{,}0)(0{,}5)}{(1{,}5)(1{,}0)} = \frac{1}{3}$; $P_2 = 11(-\frac{1}{3}) + 22(1) + 56(\frac{1}{3}) = 22 + 15 = 37{,}0$. Ekstrapolasi ke $h=4{,}5$ m dilarang karena di luar rentang $[0{,}5; 3{,}5]$. Latihan: cek jumlah basis [S2].</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan banjir ekstrem masuk ke Hidrologi/Statistika Ekstrem [S1].</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 8B–E dan Bab 9C [S3].</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi tabel debit hingga banjir $h=4{,}5$ m tanpa pengukuran lapangan baru [S2].</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir pemodelan eksperimen dan interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Tujuh uji mutu penutup Buku 05 sebelum beralih ke Buku 06.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit seluruh alur eksperimen-tabel-interpolasi secara mandiri [S1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1–2: variabel kontrol, satuan SI, dan simpul unik urut</li>
    <li>Cek 3–4: perataan ulangan dan larangan ekstrapolasi</li>
    <li>Cek 5–6: presisi $\ge 6$ desimal dan uji $\sum L_k = 1$</li>
    <li>Cek 7: kewajaran fisik, koreksi kelengkungan, dan batas Buku 06</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Laporan lulus audit apabila seluruh simpul bersih, metode bebas <em>overshoot</em>, dan uji silang dua bentuk polinomial cocok [S1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang ketujuh cek berurutan sebelum menyerahkan tabel interpolasi atau kurva kalibrasi [S3].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus debit sungai memenuhi: (1) satuan SI; (2) $h$ urut & unik; (3) $h=2{,}0$ di dalam $[0{,}5;3{,}5]$; (4) Newton & Lagrange keduanya $37{,}0\,\text{m}^3/\text{s}$; (5) koreksi $-2{,}0$ masuk akal; (6) $\sum L_k=1$; (7) larangan ekstrapolasi $4{,}5$ m tertulis jelas. Latihan: audit Bab 14 [S1].</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup Buku 05; tahap selanjutnya adalah kriteria pencocokan galat pada Buku 06 [S2].</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis seluruh Bab 1–18 Buku 05 [S1].</p>
  <h4>Kesalahan umum</h4>
  <p>Menerbitkan angka debit hasil interpolasi tanpa menyertakan rentang sah tabel maupun hasil uji silang [S3].</p>
  </details>
</details>

<h2>Daftar Pustaka Terverifikasi</h2>

<ul>
  <li><strong>[S1]</strong> Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (ed. ke-5). Brooks/Cole, Cengage Learning. ISBN: 978-1-285-05090-4. (Perancangan model berbasis data, validasi eksperimen, dan pemilihan model.)</li>
  <li><strong>[S2]</strong> Burden, R. L., Faires, J. D., &amp; Burden, A. M. (2016). <em>Numerical Analysis</em> (ed. ke-10). Cengage Learning. ISBN: 978-1-305-25366-7. (Bab 3: interpolasi Lagrange, beda terbagi Newton, keunikan polinomial, dan batas galat interpolasi.)</li>
  <li><strong>[S3]</strong> Meerschaert, M. M. (2013). <em>Mathematical Modeling</em> (ed. ke-4). Academic Press. ISBN: 978-0-12-386912-8. (Pengolahan tabel data eksperimen, pengulangan pengukuran, sebaran galat acak, dan kalibrasi.)</li>
</ul>
