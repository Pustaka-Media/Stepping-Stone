<h1>Grafik Sinus dan Cosinus: Amplitudo, Periode, dan Pergeseran</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> grafik fungsi sinus dan kosinus beserta transformasi amplitudo, periode, refleksi, pergeseran fase, pergeseran tegak, metode lima titik kunci, rekonstruksi persamaan dari grafik, ketidaksamaan grafis dasar, serta pengantar kontekstual pasang surut, suhu harian, dan superposisi bunyi sederhana. Definisi awal enam fungsi trigonometri dan sifat dasar domain-rentangnya menjadi milik Buku 05; grafik tangen, kotangen, sekan, dan kosekan beserta perilaku asimptotnya menjadi milik Buku 07; sedangkan pemodelan periodik terapan lanjutan (multi-komponen, layangan, redaman, dan arus bolak-balik) menjadi milik Buku 08.</p>

<p><strong>Daftar Pustaka Utama:</strong></p>
<ol>
  <li>Lial, M. L., Hornsby, J., Schneider, D. I., &amp; Daniels, C. J. (2021). <em>Trigonometry</em> (ed. ke-12). Pearson. ISBN 978-0-13-592418-1. (Bab 4: <em>Graphs of the Circular Functions</em>, khususnya §4.1, §4.2, dan pengantar §4.5.)</li>
  <li>Stewart, J., Redlin, L., &amp; Watson, S. (2016). <em>Precalculus: Mathematics for Calculus</em> (ed. ke-7). Cengage Learning. ISBN 978-1-305-07175-9. (Bagian grafik sinus dan kosinus, transformasi, serta pemodelan harmonik dasar.)</li>
  <li>Larson, R. (2022). <em>Algebra and Trigonometry</em> (ed. ke-11). Cengage Learning. ISBN 978-0-357-64589-5. (Bagian grafik fungsi sinus dan kosinus, amplitudo, periode, dan pergeseran fase.)</li>
  <li>Gelfand, I. M., &amp; Saul, M. (2001). <em>Trigonometry</em>. Birkhäuser. ISBN 0-8176-3914-4. (Pendekatan geometris lingkaran satuan dan sifat dasar gelombang sinus-kosinus.)</li>
</ol>

<details>
<summary><h2>Bab 1: Dari Lingkaran Satuan ke Grafik Sinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani definisi fungsi sinus pada lingkaran satuan (yang menjadi fokus Buku 05) ke representasi kurva gelombang pada bidang Kartesius.</p>

  <details>
  <summary><h3>A. Pemetaan ordinat lingkaran satuan ke sumbu vertikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mentransfer tinggi titik pada lingkaran satuan menjadi nilai y = sin x pada bidang Kartesius. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonstruksi kurva awal y = sin x pada [0, 2π] dengan memproyeksikan ordinat titik (cos θ, sin θ) dari lingkaran satuan.</p>
  <h4>Poin bahasan</h4><p>Lingkaran satuan berpusat di (0, 0) berjari-jari 1; hubungan koordinat vertikal titik ujung busur θ dengan tinggi kurva; pasangan (x, sin x) untuk x = θ ∈ [0, 2π]; sifat kontinu dan mulus kurva sinus.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran satuan: x² + y² = 1; sudut dalam radian θ = s/r dengan r = 1 sehingga θ = s; fungsi sinus f(x) = sin x memetakan sudut x ke ordinat titik terminal pada lingkaran satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah proyeksi: (1) bagi busur [0, 2π] menjadi 8 hingga 12 titik sudut merata; (2) tandai tinggi vertikal y_k = sin x_k untuk setiap titik pada lingkaran satuan; (3) geser tinggi y_k sejajar sumbu-x ke posisi absis x_k pada bidang Kartesius; (4) hubungkan titik-titik secara mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x = π/6 ≈ 0,524, tinggi titik pada lingkaran satuan adalah sin(π/6) = 0,500 sehingga titik pada grafik adalah (π/6, 0,5). Pada x = π/2 ≈ 1,571, titiknya (π/2, 1). Latihan: proyeksikan ordinat untuk x = 5π/6, 7π/6, dan 11π/6 lalu tuliskan pasangan (x, y) eksaknya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada y = sin x dasar tanpa transformasi amplitudo atau periode. Bukti analitis kekontinuan berbasis limit ε-δ menjadi ranah kalkulus.</p>
  <h4>Keterkaitan</h4><p>Prasyarat dari Buku 05 (definisi enam fungsi trigonometri pada lingkaran satuan); menjadi fondasi untuk Subbab 1B dan Bab 2 (lima titik kunci satu periode). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan nilai x pada lingkaran satuan sebagai panjang tali busur lurus, bukan panjang busur lengkung, sehingga skala horizontal menyimpang.</p>
  </details>

  <details>
  <summary><h3>B. Satuan radian dan derajat pada sumbu horizontal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah konsistensi skala horizontal antara radian dan derajat saat menggambar grafik sinus. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan label sumbu horizontal secara akurat dalam radian maupun derajat serta mengonversi titik grafik di antara keduanya.</p>
  <h4>Poin bahasan</h4><p>Radian sebagai bilangan real tak berdimensi untuk skala alami grafik; konversi θ_rad = θ_deg · (π/180); panjang satu siklus penuh 2π ≈ 6,283 dibanding 360°; rasio visual tinggi terhadap lebar pada sumbu berskala sama.</p>
  <h4>Definisi &amp; notasi</h4><p>1 radian = 180°/π ≈ 57,296°; π rad = 180°; 2π rad = 360°. Notasi sumbu-x radian memakai kelipatan pecahan π (seperti π/2, π, 3π/2, 2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>x_rad = x_deg · (π/180) dan x_deg = x_rad · (180/π). Pada sistem koordinat dengan satuan sumbu-x dan sumbu-y seragam, satu siklus y = sin x memiliki panjang horizontal ≈ 6,283 satuan dan tinggi total 2 satuan (dari -1 ke 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik puncak pertama terjadi di x = π/2 ≈ 1,571 rad (setara 90°). Untuk x = 225°, x_rad = 225 · π/180 = 5π/4 ≈ 3,927 rad dan y = sin(5π/4) = -√2/2 ≈ -0,707. Latihan: konversikan x = 150°, 300°, dan 420° ke radian serta hitung nilai sin x.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas satuan gradian atau mil sudut. Untuk transformasi gelombang dan kalkulus lanjutan pada bab selanjutnya, radian dipakai sebagai satuan utama.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A; menyiapkan konsistensi skala pada Bab 5 (periode dan frekuensi sudut) serta Bab 12 (kesalahan satuan). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan angka derajat dengan nilai periode 2π pada satu persamaan, misalnya menulis sin(90) seolah sama dengan sin(π/2).</p>
  </details>

  <details>
  <summary><h3>C. Sifat periodik 2π dan pengulangan siklus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa kurva sinus berulang identik setiap selang panjang 2π. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai sin(x + 2kπ) untuk sembarang bilangan bulat k serta mengidentifikasi satu siklus lengkap pada sembarang interval panjang 2π.</p>
  <h4>Poin bahasan</h4><p>Satu putaran penuh lingkaran satuan mengembalikan titik terminal ke posisi semula; definisi formal periode fundamental; pengulangan ke kiri (x &lt; 0) dan ke kanan (x &gt; 2π); penyalinan pola satu siklus dasar.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f disebut periodik jika ada konstanta p &gt; 0 sehingga f(x + p) = f(x) untuk semua x dalam domain. Periode fundamental T adalah nilai positif terkecil yang memenuhi sifat tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y = sin x: sin(x + 2kπ) = sin x untuk semua k ∈ ℤ; periode fundamental T = 2π (atau 360°). Titik berlabel sama dipetakan lewat x' = x + 2kπ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sin(13π/6) = sin(2π + π/6) = sin(π/6) = 0,5. Begitu pula sin(-11π/6) = sin(-2π + π/6) = 0,5. Latihan: sederhanakan sin(19π/4), sin(-7π/3), dan tentukan satu nilai x ∈ [0, 2π) yang satu fase dengan x = 11π/2.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas perubahan periode akibat koefisien b ≠ 1, yang dibahas khusus pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan definisi Subbab 1A–1B; menjadi dasar penyambungan multi-siklus pada Bab 2E dan Bab 8E. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap π sebagai periode sinus karena sin(0) = sin(π) = 0, padahal sin(π/2) = 1 ≠ -1 = sin(3π/2).</p>
  </details>

  <details>
  <summary><h3>D. Simetri ganjil terhadap titik asal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali simetri titik asal pada grafik sinus dan memanfaatkannya untuk menggambar sumbu-x negatif. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara visual dan numerik bahwa grafik y = sin x simetris terhadap titik asal (0, 0).</p>
  <h4>Poin bahasan</h4><p>Pencerminan sudut θ ke -θ pada lingkaran satuan mempertahankan absis dan membalik ordinat; makna geometris fungsi ganjil f(-x) = -f(x); efisiensi menggambar domain [-2π, 0] dari [0, 2π].</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi ganjil: untuk setiap x dalam domain, -x juga dalam domain dan f(-x) = -f(x). Grafik fungsi ganjil invarian di bawah rotasi 180° terhadap titik asal (0, 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas paritas sinus: sin(-x) = -sin x. Jika (x₀, y₀) berada pada grafik y = sin x, maka (-x₀, -y₀) pasti berada pada grafik yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena (π/3, √3/2) ≈ (1,047; 0,866) terletak pada grafik, maka (-π/3, -√3/2) ≈ (-1,047; -0,866) juga terletak pada grafik. Latihan: tentukan pasangan simetri titik asal untuk (π/2, 1), (3π/4, √2/2), dan (5π/6, 1/2).</p>
  <h4>Batas Cakupan</h4><p>Simetri ganjil hanya diuji untuk y = sin x murni. Pengujian paritas setelah pergeseran fase atau garis tengah dibahas pada Bab 9E.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan simetri genap kosinus pada Bab 3C dan efek refleksi horizontal untuk parameter b negatif pada Bab 5C. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan sin(-x) = sin x sehingga menggambar grafik sinus yang memantul naik di sebelah kiri sumbu-y.</p>
  </details>

  <details>
  <summary><h3>E. Domain, rentang, dan keterbatasan nilai sinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan lebar horizontal tak terbatas dan batas vertikal tertutup [-1, 1] pada grafik y = sin x. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan domain, rentang, nilai maksimum, nilai minimum, dan garis tengah grafik dasar y = sin x secara tepat.</p>
  <h4>Poin bahasan</h4><p>Domain ℝ (seluruh bilangan real) karena sudut putaran tidak dibatasi; rentang tertutup [-1, 1] akibat ketaksamaan x² + y² = 1 ⇒ |y| ≤ 1; tidak adanya asimptot tegak maupun datar; posisi sumbu-x sebagai garis tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain D_f = (-∞, ∞) = ℝ; rentang R_f = [-1, 1]; nilai maksimum global M = 1; nilai minimum global m = -1; garis tengah y = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>-1 ≤ sin x ≤ 1 untuk semua x ∈ ℝ. Maksimum tercapai di x = π/2 + 2kπ dan minimum di x = 3π/2 + 2kπ (k ∈ ℤ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: persamaan sin x = 1,2 tidak memiliki solusi real karena 1,2 berada di luar rentang [-1, 1]. Sebaliknya, sin x = -0,6 memiliki tepat dua solusi pada [0, 2π). Latihan: uji mana yang memiliki solusi real dari sin x = -1, sin x = 3/2, sin x = -√2/2, dan sin x = 1,001.</p>
  <h4>Batas Cakupan</h4><p>Rentang yang dimodifikasi oleh amplitudo dan pergeseran tegak dibahas secara rinci pada Bab 4 dan Bab 7. Buku 07 membahas fungsi dengan asimptot seperti tangen.</p>
  <h4>Keterkaitan</h4><p>Melengkapi profil dasar Bab 1; menjadi acuan langsung saat mendefinisikan amplitudo (Bab 4) dan pergeseran tegak (Bab 7). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis rentang sebagai selang terbuka (-1, 1) sehingga menghilangkan titik puncak y = 1 dan lembah y = -1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Titik Kunci Satu Periode Sinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima titik kuadrantal, perubahan kemonotonan, serta pola kecekungan satu siklus dasar y = sin x pada [0, 2π].</p>

  <details>
  <summary><h3>A. Lima titik kuadrantal pada interval [0, 2π]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali lima titik jangkar utama yang membagi satu periode sinus menjadi empat bagian sama besar. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan koordinat eksak kelima titik kunci y = sin x dan memosisikannya secara proporsional pada bidang Kartesius.</p>
  <h4>Poin bahasan</h4><p>Pembagian periode [0, 2π] menjadi empat kuadran berjarak π/2; pola ketinggian 0 → 1 → 0 → -1 → 0; peran titik nol sebagai titik potong sumbu-x; peran titik puncak dan lembah.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik kunci satu periode adalah lima titik berjarak horizontal tetap Δx = T/4 yang memuat titik awal, puncak, titik tengah, lembah, dan titik akhir satu siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelima titik kunci y = sin x pada [0, 2π]: (0, 0), (π/2, 1), (π, 0), (3π/2, -1), (2π, 0). Dalam derajat: (0°, 0), (90°, 1), (180°, 0), (270°, -1), (360°, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jarak antara titik nol pertama (0, 0) dan puncak (π/2, 1) adalah π/2 ≈ 1,571 satuan, sama dengan jarak dari puncak ke titik nol kedua (π, 0). Latihan: tuliskan kelima titik kunci untuk satu periode berikutnya pada [2π, 4π] dan satu periode sebelumnya pada [-2π, 0].</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk y = sin x baku. Penerapan lima titik kunci pada bentuk tertransformasi dijelaskan lengkap pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menggunakan hasil Bab 1; menjadi templat langsung bagi metode lima titik kunci pada Bab 8. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis lima titik tanpa mengulang titik awal pada x = 2π atau memberi jarak yang tidak seragam antar-titik kuadrantal.</p>
  </details>

  <details>
  <summary><h3>B. Interval naik dan turun per kuadran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan perilaku kemonotonan kurva sinus di setiap kuadran pada [0, 2π]. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah kurva y = sin x sedang naik atau turun pada sembarang subinterval dalam [0, 2π].</p>
  <h4>Poin bahasan</h4><p>Kuadran I [0, π/2]: naik dari 0 ke 1; Kuadran II [π/2, π]: turun dari 1 ke 0; Kuadran III [π, 3π/2]: turun dari 0 ke -1; Kuadran IV [3π/2, 2π]: naik dari -1 ke 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi f naik pada interval I jika x₁ &lt; x₂ ⇒ f(x₁) &lt; f(x₂); turun jika x₁ &lt; x₂ ⇒ f(x₁) &gt; f(x₂).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada [0, 2π], y = sin x naik pada [0, π/2] ∪ [3π/2, 2π] dan turun pada [π/2, 3π/2]. Secara umum pada seluruh ℝ, naik pada [-π/2 + 2kπ, π/2 + 2kπ] dan turun pada [π/2 + 2kπ, 3π/2 + 2kπ].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan sin(0,4π) dan sin(0,3π). Karena keduanya di [0, π/2] tempat sinus naik, maka sin(0,4π) &gt; sin(0,3π). Sebaliknya, pada [π/2, 3π/2], sin(1,1π) &lt; sin(0,9π). Latihan: urutkan dari terkecil ke terbesar tanpa kalkulator: sin(π/7), sin(3π/7), sin(5π/7), dan sin(11π/7).</p>
  <h4>Batas Cakupan</h4><p>Analisis dilakukan tanpa turunan pertama (kalkulus) sehingga berfokus pada geometri lingkaran satuan dan pembacaan grafik.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pemahaman kemonotonan dari Subbab 2A dan membantu membedakan puncak vs lembah pada Bab 10. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinus naik di seluruh setengah atas [0, π], padahal setelah melewati π/2 kurva sudah bergerak turun menuju 0.</p>
  </details>

  <details>
  <summary><h3>C. Kecekungan kualitatif dan titik belok di sumbu horizontal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami mengapa kurva sinus melengkung halus, bukan membentuk segitiga atau sudut lancip di puncak. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan bagian cekung ke bawah dan cekung ke atas pada grafik y = sin x serta mengidentifikasi lokasi titik beloknya.</p>
  <h4>Poin bahasan</h4><p>Laju kenaikan melambat saat mendekati puncak (cekung ke bawah pada (0, π)); laju penurunan melambat saat mendekati lembah (cekung ke atas pada (π, 2π)); pergantian kelengkungan di x = kπ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kurva cekung ke bawah bila busur berada di bawah garis singgungnya (membentuk kubah); cekung ke atas bila berada di atas garis singgungnya (membentuk mangkuk). Titik belok adalah titik pergantian arah kecekungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y = sin x: cekung ke bawah pada (2kπ, (2k+1)π); cekung ke atas pada ((2k+1)π, (2k+2)π); titik belok pada (kπ, 0) untuk k ∈ ℤ. Kemiringan lintasan paling curam terjadi di titik-titik (kπ, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari x = 0 ke π/6 (lebar π/6), sin x naik 0,500; dari π/6 ke π/3 (lebar sama π/6), naik hanya √3/2 - 0,5 ≈ 0,366; dari π/3 ke π/2, naik hanya 1 - √3/2 ≈ 0,134. Pertambahan yang mengecil ini menunjukkan cekung ke bawah. Latihan: hitung pertambahan Δy pada tiga selang berlebar π/6 di [π, 3π/2] untuk menunjukkan cekung ke atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus turunan kedua y'' = -sin x secara formal; bukti komputasional cukup menggunakan selisih nilai fungsi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis bentuk halus kurva yang digunakan pada Bab 8D dan mencegah kesalahan garis patah di Bab 12D. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva sinus sebagai segmen garis lurus zig-zag dari (0, 0) ke (π/2, 1) lalu ke (π, 0).</p>
  </details>

  <details>
  <summary><h3>D. Titik bantu sudut istimewa pada [0, 2π]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperhalus sketsa satu periode dengan memasukkan nilai eksak sudut kelipatan π/6 dan π/4. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melengkapi tabel 13 titik istimewa y = sin x pada [0, 2π] untuk meningkatkan presisi lengkungan sketsa.</p>
  <h4>Poin bahasan</h4><p>Pasangan nilai eksak dan pendekatan desimal: 0, 1/2 = 0,5, √2/2 ≈ 0,707, √3/2 ≈ 0,866, dan 1; simetri terhadap garis vertikal x = π/2 pada paruh atas dan x = 3π/2 pada paruh bawah.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik bantu istimewa adalah titik tambahan selain lima titik kuadrantal yang berasal dari sudut referensi π/6, π/4, dan π/3 di keempat kuadran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan simetri cermin terhadap sumbu puncak: sin(π - x) = sin x. Aturan refleksi terhadap (π, 0): sin(π + x) = -sin x. Pada [0, π/2]: sin(π/6) = 0,5; sin(π/4) ≈ 0,707; sin(π/3) ≈ 0,866.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan mengetahui sin(π/3) ≈ 0,866, kita langsung memperoleh sin(2π/3) ≈ 0,866, sin(4π/3) ≈ -0,866, dan sin(5π/3) ≈ -0,866. Latihan: susun tabel lengkap 9 titik untuk x = kπ/4 (k = 0, 1, …, 8) beserta pendekatan dua desimalnya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ulang pembuktian segitiga siku-siku untuk nilai sudut istimewa (telah dibahas di Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan pengetahuan sudut istimewa ke ketepatan sketsa sebelum masuk ke grafik kosinus di Bab 3. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai sin(π/4) ≈ 0,707 pada tengah-tengah tinggi 0,5, padahal 0,707 jauh lebih dekat ke 1 daripada ke 0.</p>
  </details>

  <details>
  <summary><h3>E. Perpanjangan kurva ke domain negatif dan multi-periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merentangkan pola satu periode sinus ke kiri dan kanan untuk membentuk gelombang penuh. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperluas grafik y = sin x pada [-2π, 4π] dengan konsistensi lokasi puncak, lembah, dan titik potong sumbu-x.</p>
  <h4>Poin bahasan</h4><p>Penyalinan blok [0, 2π] ke [2π, 4π] dan [-2π, 0]; pemeriksaan pola semua titik nol x = kπ; pemeriksaan semua puncak x = π/2 + 2kπ dan lembah x = 3π/2 + 2kπ.</p>
  <h4>Definisi &amp; notasi</h4><p>Multi-periode berarti menampilkan k siklus penuh berturut-turut (k ≥ 2) tanpa mengubah skala horizontal maupun vertikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akar: x = kπ; puncak: x = π/2 + 2kπ (y = 1); lembah: x = 3π/2 + 2kπ (y = -1), dengan k ∈ ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada interval [-2π, 4π] terdapat 3 periode penuh, 7 titik potong sumbu-x (-2π, -π, 0, π, 2π, 3π, 4π), 3 puncak (-3π/2, π/2, 5π/2), dan 3 lembah (-π/2, 3π/2, 7π/2). Latihan: hitung jumlah puncak, lembah, dan akar y = sin x pada [-3π, 3π] serta daftarkan seluruh koordinatnya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kelipatan domain baku tanpa pemotongan asimetris yang rumit.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan inti satu siklus sinus sebelum beralih ke grafik kosinus pada Bab 3. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 3 siklus hanya memiliki 6 akar, lupa bahwa kedua ujung tertutup [-2π, 4π] sama-sama menyentuh sumbu-x.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Grafik Kosinus dan Hubungan Fase dengan Sinus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun grafik y = cos x dari proyeksi absis lingkaran satuan serta mengaitkannya langsung dengan grafik y = sin x melalui pergeseran fase.</p>

  <details>
  <summary><h3>A. Pemetaan absis lingkaran satuan ke grafik kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengubah koordinat horizontal lingkaran satuan menjadi tinggi vertikal pada grafik y = cos x. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun grafik y = cos x pada [0, 2π] dari nilai absis titik pada lingkaran satuan.</p>
  <h4>Poin bahasan</h4><p>Pada lingkaran satuan, koordinat titik adalah (cos θ, sin θ); absis berawal di 1 saat θ = 0, turun ke 0 di π/2, mencapai -1 di π, kembali ke 0 di 3π/2, dan pulih ke 1 di 2π.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi kosinus f(x) = cos x memetakan sudut x (radian) ke koordinat horizontal titik terminal pada lingkaran satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Domain D_f = ℝ, rentang R_f = [-1, 1], periode fundamental T = 2π. Pada x = 0, nilai awal adalah cos 0 = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada x = π/3 ≈ 1,047, cos(π/3) = 0,5 sehingga titik grafik adalah (π/3, 0,5). Pada x = π, cos(π) = -1. Latihan: tentukan nilai eksak dan koordinat grafik kosinus untuk x = π/6, 2π/3, 7π/6, dan 11π/6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang panjang pembahasan satuan radian dari Bab 1B; cukup merujuk langsung ke konvensi radian yang sama.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Subbab 1A; menjadi dasar lima titik kunci kosinus di Subbab 3B. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Memulai grafik kosinus dari titik asal (0, 0) seperti grafik sinus.</p>
  </details>

  <details>
  <summary><h3>B. Lima titik kunci dan kemonotonan kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi pola ketinggian 1 → 0 → -1 → 0 → 1 serta interval naik/turun y = cos x pada [0, 2π]. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kelima titik kunci y = cos x serta menentukan interval naik, turun, cekung atas, dan cekung bawahnya.</p>
  <h4>Poin bahasan</h4><p>Titik kunci kosinus pada [0, 2π]: puncak awal, akar pertama, lembah tengah, akar kedua, dan puncak akhir; kemonotonan turun pada [0, π] dan naik pada [π, 2π]; titik belok pada x = π/2 + kπ.</p>
  <h4>Definisi &amp; notasi</h4><p>Puncak berada di x = 2kπ (y = 1), lembah di x = (2k+1)π (y = -1), dan titik potong sumbu-x (serta titik belok) di x = π/2 + kπ (k ∈ ℤ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lima titik kunci y = cos x pada [0, 2π]: (0, 1), (π/2, 0), (π, -1), (3π/2, 0), (2π, 1). Cekung ke bawah pada (-π/2 + 2kπ, π/2 + 2kπ); cekung ke atas pada (π/2 + 2kπ, 3π/2 + 2kπ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: karena kosinus turun pada [0, π], maka cos(π/6) ≈ 0,866 &gt; cos(π/3) = 0,5 &gt; cos(3π/4) ≈ -0,707. Latihan: tuliskan interval naik dan turun y = cos x pada [-2π, 2π] serta lokasi seluruh titik beloknya.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kosinus baku tanpa transformasi parameter.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Subbab 3A dengan teknik menggambar kosinus tertransformasi di Bab 8. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menyebut x = π sebagai titik potong sumbu-x bagi kosinus.</p>
  </details>

  <details>
  <summary><h3>C. Simetri genap terhadap sumbu vertikal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan simetri sumbu-y pada kosinus dari simetri titik asal pada sinus. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan sifat cos(-x) = cos x untuk mencerminkan grafik kosinus dari domain [0, 2π] ke [-2π, 0].</p>
  <h4>Poin bahasan</h4><p>Dua sudut berlawanan θ dan -θ memiliki koordinat absis sama pada lingkaran satuan; pencerminan kiri-kanan terhadap sumbu-y; perbandingan visual fungsi genap (kosinus) vs ganjil (sinus).</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi genap: f(-x) = f(x) untuk semua x ∈ ℝ. Grafik fungsi genap simetris terhadap garis vertikal x = 0 (sumbu-y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identitas paritas kosinus: cos(-x) = cos x. Setiap titik (x₀, y₀) pada grafik berpasangan dengan (-x₀, y₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: titik (π/3, 0,5) berpasangan dengan (-π/3, 0,5), dan (π, -1) berpasangan dengan (-π, -1). Latihan: uji secara grafis apakah y = cos x - 2 dan y = sin(x - π/2) termasuk fungsi genap, lalu jelaskan alasannya.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian identitas aljabar lanjutan (misalnya jumlah sudut) berada di Buku 10 (Rumpun 03).</p>
  <h4>Keterkaitan</h4><p>Berkontras dengan Subbab 1D (simetri ganjil sinus); dipakai kembali pada Bab 5C (kasus parameter b negatif). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis cos(-x) = -cos x karena terpengaruh aturan sinus.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan pergeseran fase antara sinus dan kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperlihatkan bahwa grafik kosinus sebenarnya adalah grafik sinus yang digeser ke kiri sejauh π/2. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi grafik sinus menjadi grafik kosinus dan sebaliknya melalui pergeseran horizontal π/2.</p>
  <h4>Poin bahasan</h4><p>Puncak sinus di x = π/2 bergeser menjadi puncak kosinus di x = 0; identitas co-function pada konteks pergeseran; ekuivalensi dua rumus untuk satu kurva gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fase π/2 (90° atau T/4) menghubungkan bentuk dasar sinus dan kosinus secara identik di seluruh ℝ.</p>
  <h4>Rumus &amp; prosedur</h4><p>cos x = sin(x + π/2) dan sin x = cos(x - π/2). Karena periodik 2π, cos x juga sama dengan sin(x - 3π/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: uji di x = 0: sin(0 + π/2) = sin(π/2) = 1 = cos(0). Uji di x = π/2: cos(π/2 - π/2) = cos(0) = 1 = sin(π/2). Latihan: nyatakan y = cos(x) sebagai fungsi sinus dengan pergeseran kanan (c &gt; 0) terkecil.</p>
  <h4>Batas Cakupan</h4><p>Penggunaan identitas selisih sudut untuk pembuktian aljabar umum bukan fokus bab ini; pembuktian visual titik kunci sudah cukup.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2 dan Bab 3; mendasari konversi sinus-kosinus di Bab 6F dan Bab 9D. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggeser sinus ke kanan sejauh π/2 untuk mendapatkan kosinus, yang sebenarnya menghasilkan -cos x.</p>
  </details>

  <details>
  <summary><h3>E. Titik potong grafik sinus dan kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca di mana kurva y = sin x dan y = cos x berpotongan serta mana yang berada di atas pada tiap selang. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan semua absis perpotongan sin x = cos x pada [-2π, 2π] serta membandingkan posisi relatif kedua kurva.</p>
  <h4>Poin bahasan</h4><p>Perpotongan di kuadran I (x = π/4, y = √2/2) dan kuadran III (x = 5π/4, y = -√2/2); selang tempat cos x &gt; sin x dan sin x &gt; cos x; periodisitas titik potong setiap π.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik potong dua grafik memenuhi f(x) = g(x) pada nilai absis yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>sin x = cos x ⇔ x = π/4 + kπ (k ∈ ℤ), dengan nilai ordinat y = (-1)^k · √2/2 ≈ ±0,707.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 2π], titik potongnya adalah (π/4, √2/2) dan (5π/4, -√2/2). Nilai cos x &gt; sin x pada [0, π/4) ∪ (5π/4, 2π], dan sin x &gt; cos x pada (π/4, 5π/4). Latihan: tentukan semua interval di [-π, π] tempat sin x ≥ cos x.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk kurva dasar tanpa skala atau pergeseran berbeda; kasus dua gelombang tergeser dibahas pada Bab 11E.</p>
  <h4>Keterkaitan</h4><p>Memperkuat perbandingan kedua grafik dasar sebelum memasuki transformasi parameter di Bab 4. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan titik potong kuadran III di x = 5π/4 karena hanya melihat sudut lancip π/4.</p>
  </details>

  <details>
  <summary><h3>F. Tabel perbandingan sifat dasar sinus dan kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum persamaan dan perbedaan struktural antara y = sin x dan y = cos x. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan profil penuh kedua grafik dasar secara cepat tanpa tertukar saat memasuki bab transformasi.</p>
  <h4>Poin bahasan</h4><p>Ringkasan domain, rentang, periode, paritas, nilai di x = 0, lokasi puncak, lembah, akar, dan titik belok.</p>
  <h4>Definisi &amp; notasi</h4><p>Profil dasar adalah sekumpulan invarian struktural yang berlaku sebelum parameter a, b, c, d ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Invarian sama: D = ℝ, R = [-1, 1], T = 2π. Invarian berbeda: (1) f(0): sin = 0, cos = 1; (2) paritas: sin ganjil, cos genap; (3) akar: sin di kπ, cos di π/2 + kπ; (4) puncak: sin di π/2 + 2kπ, cos di 2kπ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh identifikasi cepat: jika kurva dasar melewati (0, 1) dan (-π, -1), maka kurva tersebut adalah y = cos x, bukan y = sin x. Latihan: buat peta identifikasi cepat untuk empat kurva dasar y = sin x, y = -sin x, y = cos x, dan y = -cos x berdasarkan nilai di x = 0 dan arah gerak menuju x = π/2.</p>
  <h4>Batas Cakupan</h4><p>Tabel hanya memuat sinus dan kosinus; perbandingan dengan tangen, kotangen, sekan, dan kosekan ada pada Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup fondasi kurva induk (parent functions) sebelum masuk ke Bab 4 (Amplitudo). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pola puncak-akar milik sinus untuk menyimpulkan paritas grafik kosinus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Amplitudo dan Refleksi terhadap Sumbu Horizontal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji efek pengali vertikal a pada y = a sin x dan y = a cos x, termasuk perubahan rentang serta pembalikan arah gelombang.</p>

  <details>
  <summary><h3>A. Makna amplitudo |a| sebagai simpangan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami amplitudo sebagai besaran non-negatif yang mengukur jarak vertikal dari garis tengah ke puncak. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan amplitudo |a| dari persamaan y = a sin x atau y = a cos x dan menafsirkannya secara geometris.</p>
  <h4>Poin bahasan</h4><p>Pengertian amplitudo selalu positif; perbedaan antara nilai koefisien a dan amplitudo |a|; pengaruh |a| pada ketinggian puncak dan kedalaman lembah; tidak berubahnya lokasi akar di sumbu-x.</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo A = |a| = (y_maks - y_min)/2 adalah setengah dari total rentang vertikal gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y = a sin x atau y = a cos x (a ≠ 0): amplitudo A = |a|, nilai maksimum = |a|, nilai minimum = -|a|, dan rentang = [-|a|, |a|].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = -3,5 sin x memiliki koefisien a = -3,5, amplitudo A = |-3,5| = 3,5, puncak y = 3,5, dan lembah y = -3,5. Latihan: tentukan amplitudo dan rentang dari y = 4 cos x, y = -0,25 sin x, y = (5/2) cos x, dan y = -π sin x.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas amplitudo berubah terhadap waktu (gelombang teredam), yang berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Membangun langsung dari Bab 1E dan Bab 3F; menjadi parameter pertama dari bentuk umum Bab 9. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis amplitudo sebagai bilangan negatif, misalnya menyebut amplitudo y = -3 sin x sama dengan -3.</p>
  </details>

  <details>
  <summary><h3>B. Peregangan dan pemampatan tegak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan grafik dengan |a| &gt; 1 terhadap 0 &lt; |a| &lt; 1 pada sumbu koordinat yang sama. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan tinggi dan kecuraman relatif grafik ketika |a| diperbesar atau diperkecil.</p>
  <h4>Poin bahasan</h4><p>Peregangan tegak untuk |a| &gt; 1 menjauhkan puncak dari sumbu-x; pemampatan tegak untuk 0 &lt; |a| &lt; 1 mendekatkan puncak ke sumbu-x; absis titik kunci tidak berubah; titik nol tetap menempel di sumbu-x.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi skala vertikal: (x, y) ↦ (x, a·y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika lima titik kunci y = sin x adalah (x_k, y_k), maka lima titik kunci y = a sin x adalah (x_k, a·y_k) dengan y_k ∈ {0, 1, 0, -1, 0}.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di x = π/2, y = 0,5 sin x bernilai 0,5, y = sin x bernilai 1, dan y = 3 sin x bernilai 3. Semua ketiga kurva sama-sama memotong sumbu-x di (0, 0), (π, 0), dan (2π, 0). Latihan: susun tabel lima titik kunci untuk y = 2,5 cos x dan y = (1/3) cos x pada [0, 2π].</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada a &gt; 0; kasus a &lt; 0 diisolasi pada Subbab 4C agar efek peregangan dan refleksi tidak rancu.</p>
  <h4>Keterkaitan</h4><p>Memakai lima titik kunci Bab 2A dan 3B; digabungkan dengan pergeseran tegak pada Bab 7. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai |a| yang besar juga memperlebar periode gelombang secara horizontal.</p>
  </details>

  <details>
  <summary><h3>C. Refleksi terhadap sumbu-x untuk a &lt; 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana tanda negatif di depan fungsi membalik puncak menjadi lembah. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar y = a sin x dan y = a cos x untuk a &lt; 0 dengan membalik ordinat terhadap sumbu horizontal.</p>
  <h4>Poin bahasan</h4><p>Perbandingan y = sin x vs y = -sin x (0 → -1 → 0 → 1 → 0); perbandingan y = cos x vs y = -cos x (-1 → 0 → 1 → 0 → -1); titik potong sumbu-x tetap invarian di bawah refleksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Refleksi terhadap sumbu-x adalah pemetaan (x, y) ↦ (x, -y). Bila digabung dengan skala vertikal, menjadi (x, y) ↦ (x, -|a|·y).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk a = -A dengan A &gt; 0: lima titik kunci y = -A sin x pada [0, 2π] adalah (0, 0), (π/2, -A), (π, 0), (3π/2, A), (2π, 0). Untuk y = -A cos x: (0, -A), (π/2, 0), (π, A), (3π/2, 0), (2π, -A).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = -2 cos x memiliki titik awal di (0, -2), naik ke (π/2, 0), puncak di (π, 2), turun ke (3π/2, 0), dan berakhir di (2π, -2). Latihan: tentukan interval naik dan turun y = -4 sin x pada [0, 2π].</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas ekuivalensi refleksi dengan pergeseran fase π sebelum Bab 6 selesai dipelajari (dirujuk sekilas di Bab 9D).</p>
  <h4>Keterkaitan</h4><p>Melengkapi efek koefisien a; dipakai pada rekonstruksi persamaan dari grafik yang dimulai dari lembah (Bab 10C). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Tetap memulai grafik y = -2 sin x dengan bergerak naik di atas sumbu-x pada kuadran I.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung amplitudo dari ekstremum data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membalik proses: memperoleh amplitudo ketika hanya nilai puncak dan lembah yang diketahui. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung amplitudo gelombang dari nilai maksimum dan minimum, termasuk ketika kurva tidak berpusat di y = 0.</p>
  <h4>Poin bahasan</h4><p>Selisih total puncak-ke-lembah adalah 2A; ketidakbergantungan rumus (y_maks - y_min)/2 terhadap pergeseran tegak; kasus khusus ketika y_maks = -y_min.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak puncak-ke-lembah (peak-to-peak height): H = y_maks - y_min = 2A.</p>
  <h4>Rumus &amp; prosedur</h4><p>A = (y_maks - y_min) / 2. Untuk kurva berpusat di sumbu-x, y_maks = A dan y_min = -A sehingga H = 2A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah gelombang memiliki puncak y_maks = 7 dan lembah y_min = -3. Maka total tinggi puncak-ke-lembah H = 7 - (-3) = 10, dan amplitudo A = 10/2 = 5. Latihan: hitung amplitudo bila (a) y_maks = 12 dan y_min = 4; (b) y_maks = -1 dan y_min = -9; (c) y_maks = 2,4 dan y_min = -0,6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghalusan data berderau; data diasumsikan mewakili ekstremum gelombang sinus/kosinus ideal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan rumus pasangan garis tengah d = (y_maks + y_min)/2 di Bab 7B dan prosedur rekonstruksi Bab 10A. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Membagi nilai maksimum langsung dengan 1 atau mengurangkan tanpa memperhatikan tanda negatif pada y_min (misalnya 7 - 3 = 4 alih-alih 7 - (-3) = 10).</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan dua grafik berbeda amplitudo</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis kurva y = a₁ sin x dan y = a₂ sin x (serta kasus kosinus) dalam satu sistem sumbu. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan semua titik potong dua grafik berbeda amplitudo serta membaca perbandingan tingginya per kuadran.</p>
  <h4>Poin bahasan</h4><p>Dua gelombang y = a₁ sin x dan y = a₂ sin x (a₁ ≠ a₂) selalu berpotongan tepat di akar sumbu-x; rasio tinggi tetap a₁/a₂ di semua titik bukan akar.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik bersama (common node) adalah titik di mana beberapa gelombang dengan fase dan periode sama bernilai nol secara serempak.</p>
  <h4>Rumus &amp; prosedur</h4><p>a₁ sin x = a₂ sin x ⇔ (a₁ - a₂) sin x = 0 ⇔ sin x = 0 (untuk a₁ ≠ a₂), sehingga x = kπ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada [0, 2π], kurva y = 3 sin x berada di atas y = sin x pada (0, π), tetapi berada di bawah y = sin x pada (π, 2π). Keduanya bertemu di (0, 0), (π, 0), dan (2π, 0). Latihan: bandingkan posisi relatif y = -2 cos x dan y = cos x pada [0, 2π] serta tentukan titik potongnya.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada dua kurva berperiode dan berfase sama.</p>
  <h4>Keterkaitan</h4><p>Mengakhiri bahasan amplitudo dan menjadi pengantar perbandingan periode pada Bab 5E. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira y = 3 sin x selalu berada di atas y = sin x di seluruh domain, termasuk di kuadran III dan IV tempat nilainya negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Periode, Frekuensi, dan Koefisien Skala Horizontal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan pengaruh koefisien b pada y = sin(bx) dan y = cos(bx), termasuk hubungan periode dengan frekuensi serta kasus b negatif.</p>

  <details>
  <summary><h3>A. Rumus periode fundamental T = 2π/|b|</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan dan menerapkan rumus panjang satu siklus untuk fungsi sinus dan kosinus berskala horizontal. Rujukan utama: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung periode T dari koefisien b dan sebaliknya mencari |b| dari periode yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Satu siklus selesai ketika argumen bx menempuh jarak 2π; penurunan bx_akhir - bx_awal = 2π ⇒ T = 2π/|b|; versi derajat T = 360°/|b|; alasan memakai nilai mutlak |b|.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien b adalah faktor skala horizontal (juga disebut kecepatan sudut ω pada pemodelan waktu). Periode T selalu positif (T &gt; 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>T = 2π/|b| (radian) atau T = 360°/|b| (derajat). Hubungan balik: |b| = 2π/T (radian) atau |b| = 360°/T (derajat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = sin(3x) memiliki b = 3 sehingga T = 2π/3 (120°). Jika diinginkan periode T = 8, maka |b| = 2π/8 = π/4 sehingga persamaannya y = sin((π/4)x). Latihan: tentukan periode dari y = cos(4x), y = sin(x/3), y = cos(2πx), dan y = sin((π/6)x).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk b ≠ 0; kasus b = 0 menghasilkan fungsi konstan yang tidak berosilasi.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan sifat periodik 2π pada Bab 1C; menyiapkan penentuan langkah Δx = T/4 di Bab 8A. Sumber: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan 2π dengan b alih-alih membaginya, misalnya menulis periode y = sin(2x) sama dengan 4π.</p>
  </details>

  <details>
  <summary><h3>B. Pemampatan (|b| &gt; 1) dan peregangan (0 &lt; |b| &lt; 1) horizontal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memvisualisasikan mengapa nilai |b| besar justru membuat gelombang lebih rapat. Rujukan utama: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan secara intuitif dan terhitung efek |b| &gt; 1 versus 0 &lt; |b| &lt; 1 terhadap jumlah siklus pada [0, 2π].</p>
  <h4>Poin bahasan</h4><p>Pemampatan horizontal untuk |b| &gt; 1 memperbanyak siklus dalam [0, 2π]; peregangan untuk 0 &lt; |b| &lt; 1 membuat kurang dari satu siklus dalam [0, 2π]; absis titik kunci terbagi |b|.</p>
  <h4>Definisi &amp; notasi</h4><p>Transformasi skala horizontal: (x, y) ↦ (x/b, y). Nilai |b| menyatakan banyaknya siklus penuh yang muat dalam interval sepanjang 2π.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlah siklus pada [0, 2π] = |b|. Untuk y = cos(bx), titik kunci pada [0, T] adalah (0, 1), (T/4, 0), (T/2, -1), (3T/4, 0), (T, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = sin(2x) menyelesaikan 2 siklus penuh di [0, 2π] (setiap siklus selebar π). Sebaliknya, y = sin(0,5x) hanya menyelesaikan setengah siklus di [0, 2π] dan memerlukan [0, 4π] untuk satu siklus penuh. Latihan: tentukan jumlah siklus pada [0, 2π] untuk y = sin(3x), y = cos(x/4), dan y = sin(5x/2).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah amplitudo atau garis tengah kurva.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan Bab 4B (membedakan perubahan vertikal vs horizontal). Sumber: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan y = sin(2x) sebagai grafik yang dua kali lebih lebar, seperti analogi skala vertikal y = 2 sin x.</p>
  </details>

  <details>
  <summary><h3>C. Kasus b negatif dan sifat paritas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyederhanakan y = sin(bx) dan y = cos(bx) ketika b &lt; 0 memakai identitas fungsi ganjil/genap. Rujukan utama: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah fungsi dengan koefisien b negatif menjadi bentuk baku dengan koefisien horizontal positif.</p>
  <h4>Poin bahasan</h4><p>Refleksi horizontal (x, y) ↦ (-x, y); sifat ganjil sin(-kx) = -sin(kx); sifat genap cos(-kx) = cos(kx); dampak praktis terhadap penentuan tanda amplitudo efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk baku koefisien horizontal positif mensyaratkan b &gt; 0 pada argumen trigonometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk k &gt; 0: sin(-kx) = -sin(kx) dan cos(-kx) = cos(kx). Keduanya tetap memiliki periode T = 2π/k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 3 sin(-2x) = -3 sin(2x) (periode π, mulai turun dari titik asal). Sementara y = 3 cos(-2x) = 3 cos(2x) (periode π, tetap mulai dari puncak (0, 3)). Latihan: sederhanakan y = -4 sin(-πx), y = 2 cos(-3x), dan y = -cos(-x/2) ke bentuk b &gt; 0 lalu sebutkan periodenya.</p>
  <h4>Batas Cakupan</h4><p>Kasus gabungan dengan pergeseran fase seperti sin(-2x + π/3) = sin(-(2x - π/3)) = -sin(2x - π/3) dibahas penuh pada Bab 6B.</p>
  <h4>Keterkaitan</h4><p>Menggunakan paritas Bab 1D (sinus) dan Bab 3C (kosinus) bersama refleksi Bab 4C. Sumber: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan tanda negatif di dalam sin(-kx) begitu saja sehingga keliru menulis sin(-kx) = sin(kx).</p>
  </details>

  <details>
  <summary><h3>D. Hubungan periode, frekuensi, dan frekuensi sudut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan besaran grafis periode T dengan besaran waktu frekuensi f dan kecepatan sudut ω. Rujukan utama: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu saling mengonversi periode T, frekuensi f, dan koefisien b = ω pada grafik yang menggunakan variabel waktu t.</p>
  <h4>Poin bahasan</h4><p>Frekuensi f = 1/T menyatakan jumlah siklus per satuan waktu (Hz bila t dalam detik); hubungan ω = 2πf; contoh sinyal berperiode rasional vs π.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode T (satuan: s atau jam); frekuensi f = 1/T (satuan: siklus/s = Hz); frekuensi sudut ω = 2πf = 2π/T (satuan: rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>f = 1/T = |b|/(2π) dan |b| = ω = 2πf. Model gelombang terhadap waktu: y(t) = sin(2πf t) atau cos(2πf t).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gelombang memiliki f = 5 Hz, maka T = 1/5 = 0,2 s dan b = ω = 2π(5) = 10π rad/s, sehingga y(t) = sin(10πt). Latihan: tentukan f dan T untuk y(t) = cos(120πt) dan susun persamaan sinus berfrekuensi f = 0,25 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengulas hubungan dasar tiga besaran; analisis gelombang bunyi kompleks dan harmonik dibahas pada Bab 17 serta Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan notasi variabel waktu t pada studi kasus pasang surut (Bab 15), suhu harian (Bab 16), dan bunyi (Bab 17). Sumber: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi f dengan koefisien b tanpa faktor 2π.</p>
  </details>

  <details>
  <summary><h3>E. Penyesuaian skala sumbu horizontal untuk b kelipatan π</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggambar grafik saat b memuat faktor π sehingga titik kuncinya menjadi bilangan rasional atau bulat bersih. Rujukan utama: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengatur skala sumbu-x bilangan bulat (seperti 0, 1, 2, 3, 4) untuk grafik dengan koefisien b berbentuk kπ atau π/m.</p>
  <h4>Poin bahasan</h4><p>Menghilangnya π pada nilai periode saat b mengandung π; pemilihan label sumbu yang praktis; penggunaan umum pada data waktu (jam, hari, bulan, detik).</p>
  <h4>Definisi &amp; notasi</h4><p>Periode rasional terjadi ketika b = pπ/q dengan p, q bilangan bulat tak nol sehingga T = 2q/p ∈ ℚ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika y = sin((π/m) x), maka T = 2π / (π/m) = 2m, dan jarak antar-titik kunci Δx = T/4 = m/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = cos((π/6) t), T = 12 dan Δt = 3. Lima titik kuncinya adalah (0, 1), (3, 0), (6, -1), (9, 0), dan (12, 1), sangat rapi untuk sumbu jam. Latihan: tentukan periode, Δx, dan lima titik kunci untuk y = sin(2πx) dan y = cos((π/12)t).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada kasus tanpa pergeseran fase.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pemodelan jam pada Bab 15 (pasang surut) dan Bab 16 (suhu harian). Sumber: Lial dkk. (2021) §4.1; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Tetap melabeli sumbu-x dalam kelipatan π untuk fungsi sin(πx), padahal nilai π sudah saling meniadakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pergeseran Fase (Translasi Horizontal)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah pergeseran horizontal y = sin(b(x - c)) dan cara aman memisahkan koefisien b dari fase φ agar arah dan besar pergeseran tepat.</p>

  <details>
  <summary><h3>A. Pergeseran kanan dan kiri pada y = sin(x - c)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami mengapa tanda kurang pada (x - c) justru menggeser grafik ke arah kanan. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah dan jarak pergeseran grafik y = sin(x - c) dan y = cos(x - c) secara tepat.</p>
  <h4>Poin bahasan</h4><p>Penyelesaian argumen x - c = 0 ⇒ x = c sebagai titik awal baru; c &gt; 0 menggeser ke kanan; c &lt; 0 (bentuk x + |c|) menggeser ke kiri; sifat invarian amplitudo, periode, dan rentang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran fase (phase shift) c adalah jarak dan arah translasi horizontal kurva induk sepanjang sumbu-x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi: (x, y) ↦ (x + c, y). Siklus utama berpindah dari [0, 2π] menjadi [c, c + 2π].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = sin(x - π/3) menggeser kurva sinus ke kanan sejauh π/3 sehingga titik nol awal berpindah dari (0, 0) ke (π/3, 0) dan puncak di (5π/6, 1). Untuk y = cos(x + π/4) = cos(x - (-π/4)), kurva bergeser ke kiri sejauh π/4. Latihan: tentukan titik awal, puncak, dan akhir satu siklus untuk y = sin(x + π/6) dan y = cos(x - 2π/3).</p>
  <h4>Batas Cakupan</h4><p>Belum melibatkan koefisien b ≠ 1; kasus bx - φ ditangani pada Subbab 6B.</p>
  <h4>Keterkaitan</h4><p>Menggunakan dasar pergeseran dari Subbab 3D; melangkah ke bentuk terfaktor pada Subbab 6B. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Membaca sin(x - π/3) sebagai geseran ke kiri karena melihat tanda minus.</p>
  </details>

  <details>
  <summary><h3>B. Memfaktorkan koefisien b dari bentuk bx - φ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan sudut fase φ terhadap pergeseran fase horizontal sesungguhnya c = φ/b. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ulang sin(bx - φ) menjadi sin(b(x - φ/b)) dan menghitung pergeseran fase c secara akurat.</p>
  <h4>Poin bahasan</h4><p>Bentuk terurai bx - φ vs bentuk terfaktor b(x - c); penyelesaian pertidaksamaan 0 ≤ bx - φ ≤ 2π; perbedaan nilai numerik φ dan c ketika b ≠ 1; penanganan kasus b &lt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut fase (phase angle) adalah φ (radian atau derajat); pergeseran fase (phase shift) adalah c = φ/b (satuan sumbu-x).</p>
  <h4>Rumus &amp; prosedur</h4><p>bx - φ = b(x - φ/b) sehingga c = φ/b. Untuk b &gt; 0, siklus utama berada pada [φ/b, φ/b + 2π/b].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada y = sin(2x - π/3), faktorkan 2 menjadi sin(2(x - π/6)). Periode T = π dan pergeseran fase c = π/6 ke kanan, bukan π/3! Verifikasi: di x = π/6, argumen 2(π/6) - π/3 = 0. Latihan: faktorkan b lalu tentukan T dan c untuk (a) y = cos(3x + π), (b) y = sin((1/2)x - π/4), dan (c) y = sin(-2x + π/2).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interpretasi beda fase antara dua arus listrik AC (ranah teknik elektro dan Buku 08).</p>
  <h4>Keterkaitan</h4><p>Salah satu konsep paling krusial di seluruh Buku 06; mencegah jebakan nomor satu pada Bab 12A. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan pergeseran fase y = sin(2x - π/3) sama dengan π/3 karena lupa membagi dengan koefisien b = 2.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan interval siklus baru [c, c + T]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memanfaatkan pertidaksamaan 0 ≤ b(x - c) ≤ 2π untuk langsung mengunci lokasi satu periode. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menemukan titik awal x₀, titik akhir x₄, dan seluruh titik kunci pada siklus tergeser tanpa kesalahan aljabar.</p>
  <h4>Poin bahasan</h4><p>Penyusunan pertidaksamaan 0 ≤ bx - φ ≤ 2π; pembagian seluruh ruas dengan b &gt; 0; pemeriksaan selisih x₄ - x₀ = T; perhitungan titik tengah x₂ = (x₀ + x₄)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval siklus utama adalah selang tertutup [x₀, x₄] yang panjangnya tepat satu periode T = 2π/b.</p>
  <h4>Rumus &amp; prosedur</h4><p>0 ≤ bx - φ ≤ 2π ⇒ φ/b ≤ x ≤ (φ + 2π)/b. Panjang langkah antar-titik kunci: Δx = (x₄ - x₀)/4 = T/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = cos(4x + π), tulis 0 ≤ 4x + π ≤ 2π ⇒ -π ≤ 4x ≤ π ⇒ -π/4 ≤ x ≤ π/4. Panjang interval = π/4 - (-π/4) = π/2 = T, langkah Δx = π/8. Lima absis kunci: -π/4, -π/8, 0, π/8, π/4. Latihan: cari interval siklus utama dan langkah Δx untuk y = sin(2x - π/2) dan y = cos((π/2)x - π/4).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk b &gt; 0; untuk b &lt; 0, gunakan sifat paritas Bab 5C terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input langsung bagi prosedur lima titik kunci lengkap pada Bab 8. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Membagi hanya salah satu batas pertidaksamaan dengan b, atau mengubah tanda arah secara salah saat b &gt; 0.</p>
  </details>

  <details>
  <summary><h3>D. Pergeseran fase ekuivalen modulo periode T</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa tak hingga banyaknya nilai c berbeda menghasilkan grafik yang persis sama. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengganti pergeseran fase besar dengan pergeseran fase terkecil (|c| ≤ T/2) yang menghasilkan kurva identik.</p>
  <h4>Poin bahasan</h4><p>Penambahan atau pengurangan kelipatan bulat periode T pada c tidak mengubah grafik; penyederhanaan c besar agar dekat ke sumbu-y; pemilihan representasi paling ringkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua pergeseran fase c₁ dan c₂ disebut ekuivalen untuk periode T jika c₁ - c₂ = kT untuk suatu k ∈ ℤ.</p>
  <h4>Rumus &amp; prosedur</h4><p>sin(b(x - (c + kT))) = sin(b(x - c) - 2kπ) = sin(b(x - c)) untuk semua k ∈ ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = sin(2(x - 5π/4)) berperiode T = π. Karena 5π/4 - π = π/4, grafik tersebut identik dengan y = sin(2(x - π/4)). Latihan: cari nilai c terkecil (dengan |c| ≤ T/2) yang ekuivalen dengan (a) y = cos(x - 7π/3), (b) y = sin(3(x + 5π/6)).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah fungsi induk dari sinus ke kosinus; perubahan jenis fungsi dibahas di Subbab 6F.</p>
  <h4>Keterkaitan</h4><p>Membantu mengevaluasi jawaban alternatif saat merekonstruksi persamaan di Bab 10E dan Bab 14D. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan 2π ke nilai c ketika periode T ≠ 2π, seharusnya yang ditambahkan adalah kelipatan T = 2π/b.</p>
  </details>

  <details>
  <summary><h3>E. Dampak pergeseran fase pada titik potong sumbu-y</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung tinggi kurva tepat di x = 0 setelah mengalami pergeseran horizontal. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung intersep-y f(0) secara tepat dan memanfaatkannya untuk memverifikasi arah pergeseran.</p>
  <h4>Poin bahasan</h4><p>Substitusi x = 0 ke y = a sin(b(x - c)) + d; fakta bahwa pergeseran fase memindahkan intersep-y sinus dari 0 menjadi -a sin(bc); pemeriksaan cepat tanda arah kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik potong sumbu-y adalah koordinat (0, f(0)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y = a sin(bx - φ): f(0) = a sin(-φ) = -a sin φ. Untuk y = a cos(bx - φ): f(0) = a cos(-φ) = a cos φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 2 sin(3x - π/6) memiliki f(0) = 2 sin(-π/6) = 2(-0,5) = -1, sehingga memotong sumbu-y di (0, -1). Sementara y = 2 cos(3x - π/6) memotong di (0, 2 cos(π/6)) = (0, √3) ≈ (0, 1,732). Latihan: hitung intersep-y dari y = -3 sin(2x + π/3) dan y = 4 cos(x - π/4).</p>
  <h4>Batas Cakupan</h4><p>Belum memasukkan pergeseran tegak d (ditambahkan pada Bab 7D).</p>
  <h4>Keterkaitan</h4><p>Berguna sebagai pemeriksaan cepat saat menggambar (Bab 8) dan rekonstruksi (Bab 10D). Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menghapus tanda minus pada sin(-φ) ketika menghitung f(0), misalnya menulis 2 sin(-π/6) = +1.</p>
  </details>

  <details>
  <summary><h3>F. Konversi antara bentuk sinus dan kosinus lewat fase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperluas identitas Subbab 3D untuk fungsi dengan koefisien a dan b sembarang. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ulang fungsi sinus tertransformasi menjadi kosinus dan sebaliknya tanpa mengubah grafik.</p>
  <h4>Poin bahasan</h4><p>Penggunaan cos(u) = sin(u + π/2) dan sin(u) = cos(u - π/2) dengan u = bx - φ; pemeriksaan kesetaraan di titik puncak dan nol; pemilihan fungsi induk yang membuat |c| sekecil mungkin.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi ganda (dual representation) adalah dua persamaan berbeda (satu sinus, satu kosinus) yang menghasilkan himpunan titik grafik identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>a cos(bx - φ) = a sin(bx - φ + π/2) = a sin(b(x - (φ - π/2)/b)); a sin(bx - φ) = a cos(bx - φ - π/2) = a cos(b(x - (φ + π/2)/b)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ubah y = 3 cos(2x - π/3) ke sinus. Substitusi u = 2x - π/3: y = 3 sin(2x - π/3 + π/2) = 3 sin(2x + π/6) = 3 sin(2(x + π/12)). Verifikasi di x = π/6: cos(0) = 1 dan sin(π/2) = 1. Latihan: ubah y = 2 sin(3x - π/4) ke bentuk kosinus dengan a &gt; 0, dan ubah y = -5 cos(x + π/6) ke bentuk sinus dengan a &gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bentuk a, b &gt; 0 atau perubahan tanda standar; kombinasi penjumlahan dua gelombang dibahas pada Bab 17C.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan konversi bentuk umum untuk Bab 9D dan Bab 14D. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan π/2 langsung ke nilai c (bukan ke sudut fase φ = bc) saat b ≠ 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pergeseran Tegak dan Garis Tengah Gelombang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji efek konstanta aditif d pada grafik sinus dan kosinus, menentukan rentang baru, serta menguji keberadaan titik potong sumbu-x.</p>

  <details>
  <summary><h3>A. Translasi vertikal naik dan turun sebesar d</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memahami pergeseran seluruh kurva ke atas (d &gt; 0) atau ke bawah (d &lt; 0) tanpa mengubah bentuk gelombang. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan posisi vertikal kurva y = a sin(b(x-c)) + d dan menetapkan garis tengahnya.</p>
  <h4>Poin bahasan</h4><p>Sumbu-x tidak lagi menjadi poros simetri gelombang; seluruh titik (x, y) bergerak ke (x, y + d); bentuk, amplitudo, dan periode tetap utuh; penulisan garis tengah putus-putus y = d sebagai panduan sketsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran tegak (vertical shift) d menggeser grafik ke atas sejauh d satuan bila d &gt; 0 dan ke bawah sejauh |d| satuan bila d &lt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi: (x, y) ↦ (x, y + d). Persamaan garis tengah (midline): y = d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = sin x + 3 menggeser grafik sinus ke atas 3 satuan sehingga seluruh gelombang berayun di antara y = 2 dan y = 4 dengan garis tengah y = 3. Latihan: tuliskan garis tengah serta gambar panduan garis putus-putus untuk y = cos x - 2, y = 3 sin x + 5, dan y = -2 cos x - 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengubah parameter horizontal x; hanya menggeser ordinat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi transformasi keempat bersama a (Bab 4), b (Bab 5), dan c (Bab 6). Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan tanda pada +d secara terbalik seperti tanda pada (x - c), yakni mengira +3 menggeser kurva ke bawah.</p>
  </details>

  <details>
  <summary><h3>B. Rumus garis tengah dan rentang tertutup [d - |a|, d + |a|]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan ekstremum atas dan bawah dengan pasangan parameter (d, |a|). Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang fungsi dari (a, d) serta membalik proses untuk menentukan d dan |a| dari y_maks dan y_min.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan puncak dan lembah terhadap garis tengah; sistem dua persamaan d + |a| = y_maks dan d - |a| = y_min; interpretasi fisis nilai rata-rata siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis tengah y = d merupakan rata-rata aritmetika antara nilai maksimum dan nilai minimum gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>y_maks = d + |a|; y_min = d - |a|; rentang R_f = [d - |a|, d + |a|]; rumus balik d = (y_maks + y_min)/2 dan |a| = (y_maks - y_min)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika gelombang berosilasi antara y_min = 12 dan y_maks = 28, maka garis tengah d = (28 + 12)/2 = 20 dan amplitudo |a| = (28 - 12)/2 = 8. Untuk y = -3 sin x + 1, rentangnya [1 - 3, 1 + 3] = [-2, 4]. Latihan: tentukan rentang untuk y = 5 cos(2x) - 3, lalu cari (d, |a|) untuk gelombang dengan y_min = -14 dan y_maks = -2.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada domain penuh (minimal satu periode lengkap) sehingga kedua ekstremum tercapai.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Subbab 4D; menjadi langkah pertama pada rekonstruksi persamaan di Bab 10A. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai d selalu sama dengan titik potong sumbu-y, padahal kesamaan itu hanya terjadi jika nilai fungsi sinus/kosinus di x = 0 adalah 0.</p>
  </details>

  <details>
  <summary><h3>C. Titik potong garis tengah vs titik potong sumbu-x</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan lokasi kurva melewati sumbu simetri y = d dari lokasi kurva benar-benar memotong sumbu-x (y = 0). Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan koordinat titik potong garis tengah dan menjelaskan kapan gelombang tidak memiliki akar real.</p>
  <h4>Poin bahasan</h4><p>Nilai f(x) = d terjadi saat fungsi sinus/kosinus bernilai 0; nilai f(x) = 0 terjadi saat sin/cos bernilai -d/a; syarat keberadaan akar real |-d/a| ≤ 1 ⇔ |d| ≤ |a|.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik potong garis tengah (midline intercept) adalah solusi f(x) = d; akar real (x-intercept) adalah solusi f(x) = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Akar real ada ⇔ |d| ≤ |a|. Tepat menyinggung sumbu-x (1 akar per periode) bila |d| = |a|; 2 akar per periode bila |d| &lt; |a|; 0 akar bila |d| &gt; |a|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 2 sin x + 3 memiliki |d| = 3 &gt; 2 = |a| sehingga berada seluruhnya di atas sumbu-x (rentang [1, 5], 0 akar). Sebaliknya, y = 2 sin x - 2 memiliki |d| = |a| = 2 sehingga menyinggung sumbu-x tepat di puncak x = π/2 + 2kπ. Latihan: klasifikasikan jumlah akar per periode (0, 1, atau 2) untuk y = 4 cos x + 1, y = -3 sin x + 3, dan y = 2 cos x - 5.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian eksak nilai x akar untuk |d| &lt; |a| menggunakan fungsi invers dibahas secukupnya di Bab 11A.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 7 dengan analisis akar dan ketidaksamaan pada Bab 11. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Tetap melabeli titik (x_k, d) sebagai titik potong sumbu-x pada tabel lima titik kunci.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung titik potong sumbu-y dengan d ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperbarui rumus intersep-y Bab 6E ketika konstanta pergeseran tegak d disertakan. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan koordinat (0, f(0)) secara eksak untuk bentuk lengkap y = a sin(bx - φ) + d dan kosinus.</p>
  <h4>Poin bahasan</h4><p>Substitusi langsung x = 0; pengaruh gabungan a, φ, dan d; uji kewajaran posisi (0, f(0)) terhadap rentang [d - |a|, d + |a|].</p>
  <h4>Definisi &amp; notasi</h4><p>Intersep-y adalah titik (0, f(0)) tempat grafik memotong sumbu vertikal x = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>y_sin(0) = -a sin φ + d; y_cos(0) = a cos φ + d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada y = 3 cos(2x - π/3) + 4, diperoleh f(0) = 3 cos(-π/3) + 4 = 3(0,5) + 4 = 5,5, sehingga titik potong sumbu-y adalah (0, 5,5). Nilai ini valid karena berada dalam rentang [1, 7]. Latihan: hitung intersep-y untuk y = -4 sin(x + π/6) + 2 dan y = 2 cos(3x - π) - 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk domain yang mencakup x = 0.</p>
  <h4>Keterkaitan</h4><p>Digunakan sebagai titik uji verifikasi utama pada Bab 8 dan Bab 10D. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan konstanta d setelah menghitung nilai bagian trigonometrinya.</p>
  </details>

  <details>
  <summary><h3>E. Membandingkan dua grafik berbeda garis tengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melihat pengaruh perbedaan d pada jarak vertikal konstan antara dua gelombang yang sefase. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis jarak tegak tetap |d₁ - d₂| antara dua gelombang kongruen serta menentukan kapan keduanya tidak pernah berpotongan.</p>
  <h4>Poin bahasan</h4><p>Dua kurva y₁ = f(x) + d₁ dan y₂ = f(x) + d₂ dengan d₁ ≠ d₂ selalu sejajar secara vertikal dengan jarak tetap |d₁ - d₂|; keduanya tidak memiliki titik potong.</p>
  <h4>Definisi &amp; notasi</h4><p>Gelombang sejajar vertikal: dua fungsi periodik identik dalam (a, b, c) tetapi berbeda garis tengah d.</p>
  <h4>Rumus &amp; prosedur</h4><p>|y₁(x) - y₂(x)| = |d₁ - d₂| untuk seluruh x ∈ ℝ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y₁ = 2 sin(x) + 1 (rentang [-1, 3]) dan y₂ = 2 sin(x) + 4 (rentang [2, 6]) meskipun rentangnya saling bertumpuk di [2, 3], keduanya tidak pernah berpotongan karena y₂ selalu tepat 3 satuan di atas y₁. Latihan: tentukan jarak vertikal dan buktikan ketiadaan perpotongan antara y₁ = -cos(2x) + 3 dan y₂ = -cos(2x) - 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas perbedaan d; kasus perbedaan amplitudo atau fase dibahas pada Bab 11E dan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup kajian empat parameter individual sebelum menyusun prosedur terpadu menggambar pada Bab 8. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengira dua gelombang pasti berpotongan hanya karena interval rentangnya saling tumpang tindih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Prosedur Menggambar dengan Metode Lima Titik Kunci</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengemas seluruh parameter (a, b, c, d) menjadi satu algoritma menggambar yang sistematis, terukur, dan mudah diperiksa ulang.</p>

  <details>
  <summary><h3>A. Menetapkan x₀, x₄, dan panjang langkah Δx = T/4</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun kisi-kisi absis seragam untuk satu periode penuh. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan lima absis kunci x₀, x₁, x₂, x₃, x₄ dengan pecahan berpenyebut sama.</p>
  <h4>Poin bahasan</h4><p>Menentukan awal x₀ = c dan akhir x₄ = c + T; membagi periode dengan 4 untuk Δx = T/4; menyamakan penyebut pecahan c dan Δx agar penjumlahan rapi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kisi lima titik: x_k = x₀ + k·Δx untuk k = 0, 1, 2, 3, 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = 2π/b (b &gt; 0); Δx = T/4 = π/(2b); x₀ = c, x₁ = c + Δx, x₂ = c + 2Δx, x₃ = c + 3Δx, x₄ = c + 4Δx.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = 2 sin(3x - π/2) + 1, diperoleh b = 3, T = 2π/3, Δx = π/6, dan c = π/6. Lima absis kunci: π/6, 2π/6 (π/3), 3π/6 (π/2), 4π/6 (2π/3), dan 5π/6. Latihan: susun lima absis kunci dengan penyebut sama untuk y = -cos(2x + π/3) - 2 dan y = 4 sin((π/4)x - π/2).</p>
  <h4>Batas Cakupan</h4><p>Algoritma mengasumsikan b &gt; 0; bila b &lt; 0 ubah dahulu menggunakan paritas Bab 5C.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 5A dan Bab 6C ke dalam langkah operasional pertama. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menambah x₀ dengan 2π/4 alih-alih T/4 ketika b ≠ 1.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung ordinat y_k lewat substitusi argumen u</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel pasangan (x_k, u_k, f(u_k), y_k) untuk memastikan perhitungan bebas salah tanda. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi tabel lima titik kunci lengkap menggunakan kolom perantara u = b(x - c) ∈ {0, π/2, π, 3π/2, 2π}.</p>
  <h4>Poin bahasan</h4><p>Pengecekan balik u_k = bx_k - φ harus tepat menghasilkan kuadrantal 0, π/2, π, 3π/2, 2π; penghitungan y_k = a·sin(u_k) + d atau a·cos(u_k) + d; verifikasi cepat y₀ = y₄.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel bantu u = b(x - c) = bx - φ berfungsi sebagai pemeriksa mandiri atas ketepatan kisi absis x_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sinus: pola (u, sin u) = (0,0), (π/2,1), (π,0), (3π/2,-1), (2π,0), sehingga y_k berturut-turut: d, d+a, d, d-a, d. Untuk kosinus: d+a, d, d-a, d, d+a.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lanjutan y = 2 sin(3x - π/2) + 1: x = (π/6, π/3, π/2, 2π/3, 5π/6) ⇒ u = (0, π/2, π, 3π/2, 2π) ⇒ sin u = (0, 1, 0, -1, 0) ⇒ y = (1, 3, 1, -1, 1). Cek: y₀ = y₄ = 1. Latihan: lengkapi tabel empat kolom untuk y = -3 cos(2x + π) + 2.</p>
  <h4>Batas Cakupan</h4><p>Lima titik cukup untuk sketsa akurat dasar; bila dibutuhkan presisi lebih tinggi tambahkan sudut kelipatan π/4 pada u.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan amplitudo/refleksi (Bab 4) dan garis tengah (Bab 7) secara terstruktur. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Salah menerapkan tanda negatif a pada rumus d + a dan d - a sehingga puncak dan lembah tertukar.</p>
  </details>

  <details>
  <summary><h3>C. Menyiapkan sumbu, garis tengah, dan garis batas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggambar kerangka bantu (box/envelope) sebelum menempatkan satu pun titik kurva. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyiapkan bidang koordinat dengan tiga garis panduan horizontal y = d + |a|, y = d, dan y = d - |a| serta garis batas vertikal x = c dan x = c + T.</p>
  <h4>Poin bahasan</h4><p>Pemilihan skala sumbu-x dan sumbu-y yang proporsional; penggambaran kotak pembatas satu periode; penandaan empat sub-kolom berlebar Δx.</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak panduan (bounding box) satu periode adalah persegi panjang [c, c + T] × [d - |a|, d + |a|].</p>
  <h4>Rumus &amp; prosedur</h4><p>Lebar kotak = T; tinggi kotak = 2|a|; garis tengah membelah kotak menjadi dua pita horizontal masing-masing setinggi |a|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = 2 sin(3x - π/2) + 1, kotak panduannya adalah [π/6, 5π/6] × [-1, 3] dengan garis tengah di y = 1. Titik-titik kunci pasti jatuh pada tepi atas, tepi bawah, atau garis tengah kotak. Latihan: tentukan batas kotak panduan untuk y = -4 cos((1/2)x + π/4) - 3.</p>
  <h4>Batas Cakupan</h4><p>Sumbu-x (y = 0) dan sumbu-y (x = 0) tetap harus diberi label jelas meskipun berada di luar kotak panduan.</p>
  <h4>Keterkaitan</h4><p>Menjembatani tabel numerik Subbab 8B ke penggambaran kurva fisik pada Subbab 8D. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggambar kurva keluar melewati batas atas d + |a| atau di bawah d - |a|.</p>
  </details>

  <details>
  <summary><h3>D. Penyambungan kurva halus antar-lima titik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membentuk lengkungan sinusoid yang tepat secara kecekungan melalui kelima titik kunci. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar kurva kontinu yang cekung ke bawah di puncak, cekung ke atas di lembah, dan paling curam di garis tengah.</p>
  <h4>Poin bahasan</h4><p>Tanda arah kemiringan datar (tangent horizontal) di setiap puncak dan lembah; titik belok tepat di garis tengah y = d; pemeriksaan tidak adanya sudut runcing (cusp) di ujung kiri dan kanan siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinusoid adalah kurva berbentuk gelombang halus hasil transformasi afin atas y = sin x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tiap selang Δx: antara garis tengah ke puncak kurva selalu cekung ke bawah; antara garis tengah ke lembah selalu cekung ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada y = -2 cos(x), saat melewati (0, -2) kurva mendatar di dasar mangkuk sebelum naik; saat melewati (π, 2) kurva mendatar di puncak kubah sebelum turun. Latihan: periksa apakah sketsa dengan titik (0,0), (π/2,1), (π,0) yang ditarik dengan penggaris memenuhi syarat kemiringan datar di puncak, lalu perbaiki kelengkungannya.</p>
  <h4>Batas Cakupan</h4><p>Menggambar menggunakan prinsip geometris halus tanpa menurunkan rumus kelengkungan (curvature) kalkulus.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pemahaman kecekungan Bab 2C ke seluruh bentuk tertransformasi. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggambar gelombang seperti deretan setengah lingkaran atau parabola tajam yang memotong garis tengah tegak lurus.</p>
  </details>

  <details>
  <summary><h3>E. Perpanjangan multi-siklus dan verifikasi satu titik uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperluas sketsa ke domain yang diminta soal serta menguji keakuratan dengan substitusi satu titik bebas. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperpanjang sketsa ke dua siklus atau lebih dan memverifikasi kebenarannya dengan minimal satu titik uji di luar lima titik kunci.</p>
  <h4>Poin bahasan</h4><p>Penyalinan urutan titik kunci ke kiri (x₀ - kΔx) dan ke kanan (x₄ + kΔx); pengecekan intersep-y; pemilihan titik uji mudah seperti x = 0 atau x = x₀ + T/8.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik uji independen adalah titik (x*, f(x*)) yang tidak dipakai pada tabel konstruksi awal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kurva hasil gambar pada x = x* memiliki ketinggian yang cocok dengan perhitungan langsung a sin(bx* - φ) + d, maka pergeseran dan skalanya terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada y = 2 sin(3x - π/2) + 1: pilih titik uji x* = 0. Perhitungan langsung memberi y(0) = 2 sin(-π/2) + 1 = -1. Saat kurva diperpanjang ke kiri satu langkah Δx = π/6 dari x₀ = π/6, tepat tiba di x = 0 dengan posisi lembah y = -1! Cocok sempurna. Latihan: perpanjang sketsa y = 3 cos(2x - π) - 2 ke [-π, 2π] dan uji dengan x* = π/4.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi grafis manual cukup sampai ketelitian estimasi visual ±5% amplitudo bila memakai titik sembarang.</p>
  <h4>Keterkaitan</h4><p>Menutup prosedur gambar Bab 8 dan menyiapkan landasan analisis bentuk umum Bab 9. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Berhenti setelah menggambar tepat satu periode ketika soal meminta grafik pada interval tertentu seperti [-2π, 2π] atau [0, 4π].</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bentuk Umum a sin b(x - c) + d dan a cos b(x - c) + d</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan keempat parameter ke dalam bentuk kanonik lengkap, menguraikan urutan transformasi, serta mengonfirmasi kesetaraan bentuk sinus dan kosinus.</p>

  <details>
  <summary><h3>A. Dekomposisi empat parameter (a, b, c, d)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca peran unik masing-masing parameter dalam satu ekspresi lengkap. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak seluruh sifat geometris grafik (amplitudo, refleksi, periode, pergeseran fase, garis tengah, rentang) langsung dari persamaan bentuk kanonik.</p>
  <h4>Poin bahasan</h4><p>Pemetaan a → amplitudo/refleksi vertikal; b → periode/refleksi horizontal; c → pergeseran fase; d → garis tengah; tabel ringkas dampak tiap parameter terhadap D_f, R_f, T, dan simetri.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik: y = a sin(b(x - c)) + d atau y = a cos(b(x - c)) + d, dengan a ≠ 0 dan b &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>A = |a|; T = 2π/b; pergeseran fase = c; garis tengah y = d; rentang = [d - |a|, d + |a|]; domain = ℝ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = -5 cos(4(x + π/8)) + 2 memiliki a = -5 (A = 5, terbalik), b = 4 (T = π/2), c = -π/8 (geser kiri π/8), d = 2 (garis tengah y = 2, rentang [-3, 7]). Latihan: ekstrak ketujuh properti tersebut dari y = 3,2 sin(0,5(x - 2π)) - 1,4.</p>
  <h4>Batas Cakupan</h4><p>Mewajibkan b &gt; 0 pada bentuk kanonik; kasus b &lt; 0 dikonversi terlebih dahulu melalui Subbab 5C.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 4 hingga Bab 8 dalam satu kerangka utuh. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menulis c = +π/8 untuk ekspresi (x + π/8).</p>
  </details>

  <details>
  <summary><h3>B. Urutan transformasi yang benar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa urutan operasi menentukan apakah grafik yang dihasilkan benar atau meleset. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan urutan transformasi horizontal-vertikal yang tepat dari kurva induk menuju bentuk kanonik.</p>
  <h4>Poin bahasan</h4><p>Urutan vertikal: skala/refleksi a lalu geser d; urutan horizontal: skala b lalu geser c (pada bentuk terfaktor b(x - c)); atau geser φ lalu skala 1/b (pada bentuk terurai bx - φ).</p>
  <h4>Definisi &amp; notasi</h4><p>Komposisi transformasi bersifat tidak komutatif ketika skala dan translasi digabung pada sumbu yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y = a sin(b(x - c)) + d: (x, y) ↦ (x/b + c, a·y + d). Jika memakai bentuk bx - φ: (x, y) ↦ ((x + φ)/b, a·y + d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada titik (π/2, 1) dari y = sin x menuju y = 2 sin(3(x - π/6)) + 4: skala horizontal x' = (π/2)/3 = π/6, geser kanan x'' = π/6 + π/6 = π/3; skala vertikal y' = 2(1) = 2, geser atas y'' = 2 + 4 = 6. Cek: 2 sin(3(π/3 - π/6)) + 4 = 2 sin(π/2) + 4 = 6. Latihan: lacak posisi titik (π, -1) dari y = cos x menuju y = -3 cos(2x - π) + 1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas representasi matriks transformasi afin 3×3 (ranah aljabar linear).</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi secara analitis mengapa prosedur Bab 6B dan Bab 8 bekerja. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggeser vertikal +d sebelum mengalikan dengan a, sehingga menghasilkan a(sin x + d) = a sin x + ad, bukan a sin x + d.</p>
  </details>

  <details>
  <summary><h3>C. Bentuk terfaktor vs bentuk terurai a sin(bx - φ) + d</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjaga kelancaran konversi dua arah antara bentuk terfaktor dan bentuk terurai. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah bentuk a sin(bx - φ) + d ke bentuk a sin(b(x - c)) + d dan sebaliknya tanpa mengubah makna kurva.</p>
  <h4>Poin bahasan</h4><p>Identifikasi φ = b·c dan c = φ/b; kapan bentuk terurai lebih mudah untuk evaluasi cepat; kapan bentuk terfaktor wajib dipakai untuk membaca grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk terfaktor: a sin(b(x - c)) + d; bentuk terurai: a sin(bx - φ) + d.</p>
  <h4>Rumus &amp; prosedur</h4><p>b(x - c) = bx - bc ⇒ φ = bc. Arah balik: bx - φ = b(x - φ/b) ⇒ c = φ/b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 4 cos((π/2)x + π) - 3 diubah ke bentuk terfaktor: (π/2)x + π = (π/2)(x + 2), sehingga c = -2 (geser kiri 2 satuan) dan T = 2π/(π/2) = 4. Latihan: konversikan y = 2 sin(3(x - π/9)) + 5 ke bentuk terurai, dan y = -cos((π/6)x - π/3) + 2 ke bentuk terfaktor.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk b ≠ 0; tidak membahas ekspansi sudut majemuk a sin(bx) cos φ - a cos(bx) sin φ (materi Buku 10).</p>
  <h4>Keterkaitan</h4><p>Memperdalam keterampilan Bab 6B dan menyiapkan format standar untuk aplikasi Bab 15–17. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan d dengan b saat memfaktorkan koefisien b di dalam tanda kurung.</p>
  </details>

  <details>
  <summary><h3>D. Ekuivalensi sinus, kosinus, dan refleksi pada satu kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa satu gelombang sinusoid dapat dinyatakan dalam setidaknya empat bentuk kanonik sederhana. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan ulang suatu grafik dalam bentuk +sin, -sin, +cos, dan -cos dengan memilih pergeseran fase c yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Pergeseran setengah periode T/2 membalik tanda amplitudo (-a); pergeseran seperempat periode T/4 menukar sinus dan kosinus; peta empat sudut pandang satu gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat bentuk ekuivalen: +A sin(b(x - c₁)) + d, -A sin(b(x - c₂)) + d, +A cos(b(x - c₃)) + d, dan -A cos(b(x - c₄)) + d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan T = 2π/b: -sin(u) = sin(u ± π) (geser c sebesar ±T/2); -cos(u) = cos(u ± π) (geser c sebesar ±T/2); sin(u) = cos(u - π/2) (geser c sebesar +T/4).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 3 sin(x) (T = 2π) identik dengan y = -3 sin(x - π), y = 3 cos(x - π/2), dan y = -3 cos(x + π/2). Uji di x = π/2: keempatnya menghasilkan 3. Latihan: tuliskan tiga bentuk ekuivalen lain (-sin, +cos, -cos) untuk y = 2 cos(2x) + 1.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tetap pada koefisien b &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Sangat vital bagi Bab 10 (memilih persamaan paling rapi dari grafik) dan Bab 14D (uji ekuivalensi). Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggeser fase sebesar π/2 saat ingin membalik tanda +A menjadi -A (seharusnya digeser π atau T/2).</p>
  </details>

  <details>
  <summary><h3>E. Pemeriksaan paritas dan simetri pasca-transformasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji kapan suatu sinusoid tertransformasi masih mempertahankan sifat fungsi genap atau ganjil. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah y = a sin(b(x-c)) + d atau bentuk kosinusnya genap, ganjil, atau bukan keduanya.</p>
  <h4>Poin bahasan</h4><p>Pergeseran tegak d ≠ 0 merusak simetri ganjil (karena f(0) harus 0 untuk fungsi ganjil kontinu) tetapi mempertahankan simetri genap; pergeseran fase c tertentu dapat mengubah sinus menjadi genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi genap memenuhi f(-x) = f(x); fungsi ganjil memenuhi f(-x) = -f(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>y = a cos(bx) + d selalu genap untuk semua d ∈ ℝ. y = a sin(bx) + d ganjil hanya bila d = 0. y = a sin(b(x - c)) menjadi genap bila bc = π/2 + kπ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 3 sin(x - π/2) + 2 = -3 cos x + 2 bersifat genap karena f(-x) = -3 cos(-x) + 2 = f(x). Sementara y = 2 sin(x) + 1 bukan genap dan bukan ganjil karena f(0) = 1 ≠ 0. Latihan: tentukan paritas dari y = -4 cos(3x) - 5, y = 2 sin(4x), y = 2 sin(x + π/2), dan y = cos(x - π/4).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simetri terhadap garis vertikal sembarang x = k (meski secara geometris setiap puncak/lembah menjadi sumbu simetri lokal).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi sifat paritas dasar Bab 1D dan Bab 3C. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua fungsi yang mengandung kata sin pasti ganjil tanpa memeriksa nilai c dan d.</p>
  </details>

  <details>
  <summary><h3>F. Membatasi domain efektif pada grafik tertransformasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggambar dan menentukan rentang efektif ketika soal hanya menyediakan selang domain terbatas [p, q]. Rujukan utama: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang aktual fungsi pada domain terbatas [p, q], membedakan kasus [p, q] memuat puncak/lembah vs tidak memuat ekstremum.</p>
  <h4>Poin bahasan</h4><p>Pengecekan apakah q - p ≥ T (jika ya, rentang penuh pasti tercapai); jika q - p &lt; T, evaluasi kedua ujung f(p), f(q) serta setiap titik puncak atau lembah yang jatuh di dalam (p, q).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang terbatas f([p, q]) = {f(x) : p ≤ x ≤ q}.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_min = min({f(p), f(q)} ∪ nilai lembah di (p, q)); f_maks = max({f(p), f(q)} ∪ nilai puncak di (p, q)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = 3 sin(x) + 1 pada [0, π/3], panjang selang π/3 &lt; 2π dan tidak ada puncak (π/2 ∉ (0, π/3)). Jadi f(0) = 1 dan f(π/3) = 3(√3/2) + 1 ≈ 3,598, sehingga rentang efektifnya [1, 3,598], bukan [-2, 4]. Latihan: cari rentang efektif y = -2 cos(2x) + 5 pada [0, 3π/4] dan pada [π/6, π/3].</p>
  <h4>Batas Cakupan</h4><p>Tidak menggunakan uji turunan formal; pemeriksaan dilakukan langsung dari daftar lokasi puncak dan lembah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan menyiapkan keterampilan pembacaan grafik terpotong pada Bab 10 hingga Bab 16. Sumber: Lial dkk. (2021) §4.2; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjawab rentang [d - |a|, d + |a|] padahal domain terbatas [p, q] belum mencakup satu puncak atau lembah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Rekonstruksi Persamaan dari Grafik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membalik alur kerja Bab 8: membaca parameter d, |a|, b, dan c secara sistematis dari sebuah kurva sinusoid yang sudah tergambar.</p>

  <details>
  <summary><h3>A. Membaca garis tengah d dan amplitudo |a|</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengekstrak dua parameter vertikal pertama dengan ketelitian tinggi dari puncak dan lembah grafik. Rujukan utama: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai d dan |a| secara eksak dari pembacaan koordinat titik maksimum dan minimum pada grafik.</p>
  <h4>Poin bahasan</h4><p>Identifikasi y_maks dari puncak tertinggi dan y_min dari lembah terendah; perhitungan d = (y_maks + y_min)/2; perhitungan |a| = (y_maks - y_min)/2; menggambar garis tengah putus-putus langsung di atas sketsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan parameter vertikal (d, A) ditentukan unik oleh ekstremum gelombang (y_maks, y_min).</p>
  <h4>Rumus &amp; prosedur</h4><p>d = (y_maks + y_min)/2; A = |a| = (y_maks - y_min)/2. Pengecekan: d + A = y_maks dan d - A = y_min.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: grafik memiliki puncak di y = 9 dan lembah di y = -1. Maka d = (9 + (-1))/2 = 4 dan A = (9 - (-1))/2 = 5. Cek: 4 + 5 = 9 dan 4 - 5 = -1. Latihan: tentukan (d, A) untuk grafik dengan pasangan (y_maks, y_min) berikut: (6, 2), (0, -8), dan (3,5; -1,5).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk grafik yang menampilkan minimal satu puncak dan satu lembah penuh.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus balik Bab 4D dan Bab 7B sebagai langkah pembuka rekonstruksi. Sumber: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai y_maks langsung sebagai amplitudo saat garis tengah bukan di y = 0.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan periode T dan koefisien b</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca panjang satu siklus penuh dari berbagai pasangan titik khas yang tersedia di grafik. Rujukan utama: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung periode T dan nilai b = 2π/T dari dua puncak berurutan, dua lembah berurutan, maupun jarak puncak ke lembah.</p>
  <h4>Poin bahasan</h4><p>T = x_puncak2 - x_puncak1; T = x_lembah2 - x_lembah1; T = 2(x_lembah - x_puncak) untuk titik berdekatan; T = 4(x_tengah - x_puncak) saat berdekatan; kehati-hatian pada titik potong garis tengah.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu periode penuh adalah jarak horizontal terkecil antara dua titik sefase yang juga memiliki arah kemiringan sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = |x_p2 - x_p1| = 2|x_l - x_p|; b = 2π/T (radian) atau b = 360°/T (derajat).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak berada di x = 1 dan lembah berikutnya di x = 5. Maka setengah periode adalah 5 - 1 = 4, sehingga T = 2 × 4 = 8 dan b = 2π/8 = π/4. Latihan: tentukan T dan b jika (a) puncak berurutan di x = π/6 dan x = 7π/6; (b) lembah di x = 2 dan puncak berikutnya di x = 5.</p>
  <h4>Batas Cakupan</h4><p>Mewajibkan b &gt; 0 dalam hasil akhir rekonstruksi baku.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan rumus Bab 5A; hasilnya diteruskan ke pemilihan model dan fase pada Subbab 10C. Sumber: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengambil jarak antar dua titik potong garis tengah berdekatan sebagai satu periode penuh, padahal itu hanya setengah periode T/2.</p>
  </details>

  <details>
  <summary><h3>C. Memilih model sinus/kosinus dan tanda a paling hemat fase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memilih bentuk persamaan yang menghasilkan |c| sekecil mungkin (bahkan c = 0 bila memungkinkan). Rujukan utama: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih di antara +cos, -cos, +sin, dan -sin berdasarkan perilaku kurva tepat di x = 0 atau titik jangkar paling dekat ke sumbu-y.</p>
  <h4>Poin bahasan</h4><p>Jika puncak tepat di x = 0 gunakan +A cos(bx) + d; jika lembah di x = 0 gunakan -A cos(bx) + d; jika garis tengah naik di x = 0 gunakan +A sin(bx) + d; jika garis tengah turun di x = 0 gunakan -A sin(bx) + d.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan hemat fase adalah strategi menentukan model induk dan tanda a agar nilai |c| minimum (ideal c = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tidak ada titik jangkar di x = 0, pilih titik terdekat x* ke 0: gunakan c = x* dengan +cos (bila x* puncak), -cos (bila x* lembah), +sin (bila x* naik lewat y = d), atau -sin (bila x* turun lewat y = d).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva dengan A = 3, d = 1, T = 4π (b = 1/2) melewati lembah di (0, -2). Pilihan paling hemat adalah y = -3 cos((1/2)x) + 1 (c = 0). Jika puncak terdekat ada di x = π/2, maka y = 3 cos((1/2)(x - π/2)) + 1. Latihan: tentukan model paling hemat fase untuk kurva yang memotong garis tengah y = 2 di x = 0 sambil bergerak turun, dengan A = 4 dan T = 6.</p>
  <h4>Batas Cakupan</h4><p>Jika soal secara khusus meminta fungsi sinus atau kosinus dengan a &gt; 0, ikuti permintaan soal dan konversikan menggunakan Subbab 9D.</p>
  <h4>Keterkaitan</h4><p>Menggunakan empat bentuk ekuivalen Bab 9D. Sumber: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Memilih +sin saat grafik di x = x* memotong garis tengah sambil bergerak turun (seharusnya -sin).</p>
  </details>

  <details>
  <summary><h3>D. Validasi persamaan dengan tiga titik uji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan rumus hasil rekonstruksi benar-benar cocok di puncak, lembah, dan titik garis tengah. Rujukan utama: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji dan mengoreksi persamaan hasil rekonstruksi dengan mensubstitusikan minimal tiga titik koordinat berbeda dari grafik.</p>
  <h4>Poin bahasan</h4><p>Pemilihan tiga titik tidak segaris vertikal (1 puncak, 1 lembah, 1 titik garis tengah atau intersep-y); pemeriksaan kesamaan nilai eksak; identifikasi cepat sumber salah bila ada selisih.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji silang tiga titik (three-point verification) memeriksa kecocokan f(x_i) = y_i untuk tiga titik khas pada satu siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria lolos: |f(x_i) - y_i| = 0 untuk pembacaan eksak, atau dalam batas toleransi baca grafik bila berbasis grid.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dari grafik terbaca puncak (2, 7), titik tengah (4, 3), dan lembah (6, -1). Diperoleh d = 3, A = 4, T = 8, b = π/4, dan model y = 4 cos((π/4)(x - 2)) + 3. Uji: f(2) = 4 cos(0) + 3 = 7 (cocok); f(4) = 4 cos(π/2) + 3 = 3 (cocok); f(6) = 4 cos(π) + 3 = -1 (cocok). Latihan: uji apakah y = 3 sin((π/3)(x - 1)) + 2 melewati (1, 2), (2,5; 5), dan (4, 2).</p>
  <h4>Batas Cakupan</h4><p>Untuk tiga titik yang tidak membentuk kuartal periode tepat, validasi analitis tetap dapat dilakukan lewat substitusi langsung.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan tanda a dan salah hitung b/c sebelum melanjutkan ke soal terapan. Sumber: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji titik puncak (di mana cos(0) = 1), sehingga kesalahan periode b dan salah arah pergeseran fase tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>E. Membuktikan dua persamaan rekonstruksi ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memastikan dua jawaban berbeda dari dua pembaca tetap mewakili grafik identik. Rujukan utama: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi apakah persamaan sinus hasil satu siswa identik dengan persamaan kosinus hasil siswa lain.</p>
  <h4>Poin bahasan</h4><p>Syarat wajib ekuivalensi: A dan d sama, b sama, dan selisih sudut fase sesuai identitas ±π/2 (beda jenis fungsi) atau kelipatan 2π (jenis fungsi sama dan tanda a sama).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua persamaan f(x) dan g(x) ekuivalen secara grafis bila f(x) = g(x) untuk setiap x ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f(x) = A sin(bx - φ₁) + d dan g(x) = A cos(bx - φ₂) + d: f ≡ g ⇔ φ₂ - φ₁ ≡ -π/2 (mod 2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan f(x) = 2 sin(2x - π/2) + 1 dan g(x) = -2 cos(2x) + 1. Uji kesetaraan: sin(u - π/2) = -cos(u), sehingga 2 sin(2x - π/2) + 1 = -2 cos(2x) + 1. Keduanya identik! Latihan: tentukan apakah y₁ = 5 cos(3(x - π/6)) - 2 dan y₂ = 5 sin(3x) - 2 merupakan kurva yang sama.</p>
  <h4>Batas Cakupan</h4><p>Pengujian dilakukan untuk b &gt; 0; ubah b &lt; 0 terlebih dahulu bila muncul.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan dipakai penuh pada latihan ekuivalensi Bab 14D. Sumber: Stewart dkk. (2016) §5.3; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan dua rumus berbeda salah hanya karena satu memakai sin dan satunya memakai cos.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Titik Potong Sumbu dan Ketidaksamaan Grafik Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan grafik sinus dan kosinus untuk menemukan akar, membaca interval di atas atau di bawah ambang k, serta menyelesaikan ketidaksamaan dasar.</p>

  <details>
  <summary><h3>A. Menentukan seluruh akar f(x) = 0 pada satu periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggabungkan pembacaan grafik dengan penyelesaian sudut dasar saat |d| ≤ |a|. Rujukan utama: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jumlah dan nilai seluruh solusi a sin(b(x - c)) + d = 0 pada satu siklus [c, c + T].</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan menjadi sin(u) = -d/a atau cos(u) = -d/a; pemeriksaan syarat |-d/a| ≤ 1; dua sudut dasar dalam [0, 2π) ketika |-d/a| &lt; 1; konversi kembali u ke x.</p>
  <h4>Definisi &amp; notasi</h4><p>Akar grafik (x-intercept) adalah absis x tempat kurva memotong sumbu horizontal y = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>u = b(x - c) ⇒ x = c + u/b. Jika sin u = r dengan |r| &lt; 1, dua solusi per siklus: u₁ = arcsin(r) dan u₂ = π - arcsin(r) (disesuaikan ke [0, 2π)). Jika cos u = r: u₁ = arccos(r) dan u₂ = 2π - arccos(r).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: cari akar y = 2 sin(2x) - 1 pada [0, π]. Diperoleh sin(2x) = 1/2 ⇒ 2x = π/6 atau 5π/6 ⇒ x = π/12 atau 5π/12. Cek: keduanya berada dalam [0, π]. Latihan: tentukan semua akar y = 4 cos(x - π/3) + 2 pada [π/3, 7π/3].</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian persamaan trigonometri umum berderajat lanjut dan rumus sudut rangkap menjadi fokus Rumpun 03 (Buku 10–12).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan syarat keberadaan akar pada Bab 7C. Sumber: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <h4>Kesalahan umum</h4><p>Hanya menuliskan satu akar utama dari kalkulator (arcsin atau arccos) dan melupakan akar kedua dalam satu periode.</p>
  </details>

  <details>
  <summary><h3>B. Membaca jumlah akar dari rentang dan domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkirakan banyaknya titik potong sumbu-x tanpa harus menghitung nilai desimal setiap akar. Rujukan utama: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara cepat banyaknya solusi f(x) = 0 pada interval [p, q] menggunakan sketsa garis horizontal.</p>
  <h4>Poin bahasan</h4><p>Hubungan panjang interval dibanding periode T; kasus garis y = 0 memotong tepat di garis tengah, di antara ekstremum, atau menyinggung puncak/lembah; pemeriksaan titik ujung p dan q.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung silang horizontal adalah metode menentukan jumlah akar dengan mencacah titik temu kurva dan garis y = k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tepat satu periode [x₀, x₀ + T) bila |d| &lt; |a|: tepat 2 akar; bila |d| = |a|: tepat 1 akar; bila |d| &gt; |a|: 0 akar. Pada n periode penuh setengah terbuka [x₀, x₀ + nT), jumlahnya dikali n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 3 cos(4x) - 1 memiliki T = π/2 dan |d| = 1 &lt; 3 = |a|. Pada interval [0, 2π) terdapat tepat 4 periode penuh, sehingga pasti ada 4 × 2 = 8 akar real. Latihan: tanpa mencari nilai x, tentukan jumlah akar real pada [0, 2π] untuk y = 2 sin(3x) + 2 dan y = 5 cos(2x) - 6.</p>
  <h4>Batas Cakupan</h4><p>Untuk interval yang tidak berupa kelipatan bulat T, wajib memeriksa posisi ujung p dan q pada sketsa.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat periodik Bab 1C dan rentang Bab 7B dengan analisis solusi. Sumber: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <h4>Kesalahan umum</h4><p>Menghitung ujung kiri dan ujung kanan tertutup secara ganda ketika kurva tepat bernilai nol di kedua ujung.</p>
  </details>

  <details>
  <summary><h3>C. Interval di atas dan di bawah garis tengah y = d</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan porsi siklus tempat gelombang berada di atas rata-rata vs di bawah rata-rata. Rujukan utama: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan himpunan penyelesaian f(x) &gt; d dan f(x) &lt; d secara eksak dalam notasi selang.</p>
  <h4>Poin bahasan</h4><p>Simetri waktu di atas dan di bawah garis tengah selalu tepat setengah periode (T/2) masing-masing; untuk sinus pada [c, c + T], bagian atas di (c, c + T/2) bila a &gt; 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Setengah siklus positif (di atas garis tengah) memenuhi f(x) &gt; d; setengah siklus negatif memenuhi f(x) &lt; d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y = a sin(b(x - c)) + d dengan a &gt; 0, b &gt; 0: y &gt; d pada (c + kT, c + T/2 + kT) dan y &lt; d pada (c + T/2 + kT, c + (k+1)T).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = 4 sin(2x) + 3 (T = π, d = 3), kurva berada di atas garis tengah pada (0, π/2) dan di bawah pada (π/2, π) dalam satu siklus [0, π]. Latihan: tentukan interval y &lt; d pada [0, 4] untuk y = -3 cos((π/2)x) + 5.</p>
  <h4>Batas Cakupan</h4><p>Jika tanda a negatif, peran setengah siklus di atas dan di bawah langsung bertukar.</p>
  <h4>Keterkaitan</h4><p>Membuka jalan menuju ketidaksamaan ambang umum y ≥ k pada Subbab 11D. Sumber: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <h4>Kesalahan umum</h4><p>Tidak membalik interval ketika koefisien a bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>D. Menyelesaikan ketidaksamaan grafis y ≥ k</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan durasi atau rentang x ketika tinggi gelombang melebihi ambang tertentu k. Rujukan utama: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan a sin(b(x-c)) + d ≥ k pada satu siklus dengan menggambar garis potong horizontal y = k.</p>
  <h4>Poin bahasan</h4><p>Kasus trivial k &gt; d + |a| (∅) dan k &lt; d - |a| (seluruh domain); mencari dua titik potong x₁, x₂ pada satu periode; memilih segmen kurva yang berada di atas garis y = k; menghitung durasi/lebar selang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang batas horizontal k adalah konstanta real yang diuji terhadap tinggi gelombang y(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan f(x) = k untuk mendapatkan x₁ &lt; x₂ berdekatan yang mengapit puncak (bila mencari y ≥ k) atau lembah (bila mencari y ≤ k). Lebar interval di atas k dalam satu periode = x₂ - x₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: selesaikan 2 sin(x) + 1 ≥ 2 pada [0, 2π]. Sederhanakan ke sin x ≥ 1/2. Titik potong: x₁ = π/6 dan x₂ = 5π/6. Karena puncak π/2 berada di antaranya, himpunan penyelesaiannya adalah [π/6, 5π/6] dengan lebar 2π/3. Latihan: tentukan himpunan penyelesaian 4 cos(2x) ≤ 2 pada [0, π].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ketidaksamaan rasional trigonometri dengan tangen atau sekan (ranah Buku 07 dan Rumpun 03).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk menghitung lama waktu pasang tinggi (Bab 15D) dan durasi suhu panas (Bab 16D). Sumber: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <h4>Kesalahan umum</h4><p>Mengambil komplemen interval yang salah sehingga justru menjawab y ≤ k.</p>
  </details>

  <details>
  <summary><h3>E. Titik potong dua kurva sinusoid tergeser</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan dua gelombang berperiode sama namun berbeda fase atau amplitudo secara grafis. Rujukan utama: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan perpotongan dua kurva sederhana seperti a sin(x) = a cos(x) atau sin(x) = sin(x - π/3) pada satu periode.</p>
  <h4>Poin bahasan</h4><p>Membaca perpotongan dari sketsa akurat kedua kurva; memverifikasi titik temu dengan substitusi ke kedua persamaan; mengenali simetri titik potong terhadap sumbu puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik temu dua gelombang memenuhi f(x) = g(x) pada domain irisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sin(x) = sin(x - φ) (φ ≠ 2kπ): dua kurva berpotongan tepat di tengah jarak fase mereka, yakni x = (π + φ)/2 + kπ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk sin(x) = sin(x - π/3), perpotongannya pada [0, 2π] terjadi di x = (π + π/3)/2 = 2π/3 (y = √3/2) dan x = 2π/3 + π = 5π/3 (y = -√3/2). Verifikasi: sin(2π/3 - π/3) = sin(π/3) = √3/2 = sin(2π/3). Latihan: tentukan titik potong y = cos(x) dan y = sin(x - π/6) secara grafis lalu periksa dengan substitusi.</p>
  <h4>Batas Cakupan</h4><p>Untuk penjumlahan dan penguraian umum dua gelombang berfrekuensi berbeda, pembahasannya berada di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan perbandingan Subbab 3E dan 4E menuju analisis interferensi sederhana di Bab 17. Sumber: Lial dkk. (2021) §4.2; Gelfand &amp; Saul (2001).</p>
  <h4>Kesalahan umum</h4><p>Hanya menaksir posisi perpotongan dari gambar kasar tanpa memvalidasinya dengan substitusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Transformasi Bersyarat dan Kesalahan Umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit lima jebakan paling sering muncul saat menggambar maupun membaca grafik sinus dan kosinus beserta protokol perbaikannya.</p>

  <details>
  <summary><h3>A. Jebakan lupa memfaktorkan b pada sin(bx - φ)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mendiagnosis dan mencegah kesalahan paling fatal pada pergeseran fase. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali perbedaan grafik antara sin(bx - φ) dan sin(b(x - φ)) serta memperbaiki kesalahan fase dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Membandingkan dua grafik sin(2x - π/2) vs sin(2(x - π/2)); uji substitusi titik awal x = φ vs x = φ/b; daftar periksa pemfaktoran wajib sebelum menggambar.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat fase terjadi ketika nilai sudut fase φ disamakan langsung dengan pergeseran horizontal c = φ/b.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih pergeseran akibat lupa memfaktorkan b adalah |φ - φ/b| = |φ| · |b - 1|/b.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: siswa menggambar y = cos(2x - π) mulai dari puncak x = π. Substitusi uji: cos(2π - π) = cos(π) = -1 (lembah, bukan puncak!). Setelah difaktorkan menjadi cos(2(x - π/2)), puncak yang benar adalah x = π/2. Latihan: periksa apakah sketsa y = sin(3x + π/2) yang dimulai di x = -π/2 benar atau salah, lalu koreksi pergeseran fasenya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesalahan aljabar argumen linear bx - φ.</p>
  <h4>Keterkaitan</h4><p>Meninjau ulang secara diagnostik materi Bab 6B dan Bab 9C. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menggeser grafik sin(bx - φ) langsung sejauh φ tanpa membagi dengan koefisien b.</p>
  </details>

  <details>
  <summary><h3>B. Kekeliruan tanda negatif pada a dan b</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan efek cermin vertikal (a &lt; 0) dan cermin horizontal (b &lt; 0) pada grafik. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperbaiki sketsa yang terbalik akibat salah menangani tanda negatif di luar maupun di dalam fungsi.</p>
  <h4>Poin bahasan</h4><p>Membedakan -sin(x) vs sin(-x) (kebetulan sama karena ganjil); membedakan -cos(x) vs cos(-x) (berbeda total karena genap!); kasus kombinasi -a sin(-bx + φ).</p>
  <h4>Definisi &amp; notasi</h4><p>Refleksi ganda pada sinus saling meniadakan untuk c = 0, tetapi pada kosinus tanda negatif di dalam argumen menghilang tanpa membalik puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>-cos(x) ≠ cos(-x) = cos(x); sedangkan -sin(x) = sin(-x). Untuk fase tak nol: sin(-bx + φ) = -sin(bx - φ) dan cos(-bx + φ) = cos(bx - φ).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 3 cos(-2x) sering keliru digambar mulai dari lembah (0, -3). Karena kosinus fungsi genap, y = 3 cos(-2x) = 3 cos(2x), tetap mulai dari puncak (0, 3). Latihan: uji di x = 0 dan x = π/4 untuk membedakan y = -2 cos(2x), y = 2 cos(-2x), dan y = -2 cos(-2x).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas refleksi terhadap garis miring y = x (topik fungsi invers pada Buku 09).</p>
  <h4>Keterkaitan</h4><p>Mengaudit pemahaman dari Bab 4C dan Bab 5C. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan tanda minus dari cos(-kx) ke depan menjadi -cos(kx).</p>
  </details>

  <details>
  <summary><h3>C. Salah membaca setengah periode sebagai periode penuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah galat faktor 2 saat membaca periode dari titik potong garis tengah atau puncak ke lembah. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memastikan jarak yang diukur pada grafik adalah satu siklus penuh, bukan setengah siklus.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan arah kemiringan di dua titik potong garis tengah berturut-turut; perbedaan puncak-ke-puncak (T) vs puncak-ke-lembah (T/2); dampak galat T/2 yang menggandakan nilai b.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat setengah periode terjadi saat b dihitung sebagai 2π/(T/2) = 4π/T, dua kali lebih besar dari nilai sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = x_n2 - x_n0 (melompati satu titik potong garis tengah tengahnya) = 2(x_n1 - x_n0).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gelombang memotong garis tengah y = 0 di x = 0 (naik), x = 3 (turun), dan x = 6 (naik). Periode benarnya T = 6 - 0 = 6 (b = π/3), bukan 3 (b = 2π/3). Latihan: diagnosis kesalahan pada siswa yang membaca puncak di x = 1 dan lembah di x = 4 lalu menulis y = sin((2π/3)(x - 1)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kurva periodik seragam.</p>
  <h4>Keterkaitan</h4><p>Memperkuat verifikasi Subbab 10B. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak dua titik nol berurutan lalu langsung menetapkannya sebagai nilai T.</p>
  </details>

  <details>
  <summary><h3>D. Bentuk kurva runcing dan skala sumbu tak proporsional</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperbaiki kualitas visual sketsa yang menyerupai gelombang segitiga atau kehilangan proporsi. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi sketsa agar puncak/lembah melengkung mulus dan label sumbu horizontal merata.</p>
  <h4>Poin bahasan</h4><p>Mengapa gelombang segitiga menyalahi sifat sinusoid; pentingnya jarak grid seragam antar-kuartal periode Δx; efek buruk memampatkan label sumbu-x secara tidak linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala seragam (uniform scale) berarti setiap satuan panjang fisik pada kertas mewakili selisih nilai koordinat yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika jarak fisik x₀ ke x₁ adalah L cm, maka x₁ ke x₂, x₂ ke x₃, dan x₃ ke x₄ wajib masing-masing L cm.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menempatkan titik x = 0, π/2, π, 3π/2 pada jarak masing-masing 2 cm lalu melompat ke 2π hanya berjarak 1 cm merusak simetri gelombang. Latihan: tinjau daftar periksa 4 butir visual (mulus di puncak, titik belok di garis tengah, skala x seragam, rentang tepat) untuk memperbaiki sketsa kasar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan sketsa tangan dan diagram ajar.</p>
  <h4>Keterkaitan</h4><p>Menyambung Bab 2C dan Bab 8C–8D. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menggambar ujung atas dan bawah kurva seperti puncak huruf V terbalik atau busur setengah lingkaran kaku.</p>
  </details>

  <details>
  <summary><h3>E. Kesalahan pencampuran satuan derajat dan radian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mencegah ketidakkonsistenan mode sudut saat menggambar manual maupun menggunakan kalkulator grafik. Rujukan utama: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi grafik datar atau terpotong aneh akibat salah mode radian/derajat serta menyelaraskan persamaan dengan sumbu.</p>
  <h4>Poin bahasan</h4><p>Gejala salah mode di kalkulator grafik: y = sin(x) pada [0, 2π] dalam mode derajat terlihat seperti garis hampir lurus (karena sin(6,28°) ≈ 0,109); penyesuaian koefisien b saat beralih dari 2π/T ke 360°/T.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi dimensi sudut menuntut satuan argumen bx - φ seragam dengan satuan sumbu-x dan mode alat hitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika sumbu-x dalam derajat: sin((360/T) · x°); jika sumbu-x dalam radian: sin((2π/T) · x).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang siswa memplot y = sin(πx/6) dengan kalkulator dalam mode derajat. Di x = 3, argumennya π/2 ≈ 1,571° sehingga kalkulator memberi sin(1,571°) ≈ 0,027 alih-alih sin(π/2 rad) = 1. Latihan: identifikasi penyebab keluaran aneh dan tulis ulang model dengan periode 12 jam agar tepat di mode derajat maupun mode radian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antarmuka spesifik merek kalkulator tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus audit kesalahan dengan mengacu kembali ke Subbab 1B. Sumber: Lial dkk. (2021) §4.1 dan §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rumus 2π/T ke kalkulator yang masih berada pada pengaturan DEG.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan Terarah Amplitudo, Periode, dan Garis Tengah</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan soal berjenjang tanpa pergeseran fase (c = 0) untuk memantapkan kepekaan terhadap parameter a, b, dan d.</p>

  <details>
  <summary><h3>A. Set latihan satu parameter (a saja, b saja, d saja)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengisolasi pengaruh masing-masing parameter sebelum digabungkan. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar dan mendeskripsikan sembilan fungsi dasar berparameter tunggal tanpa keraguan.</p>
  <h4>Poin bahasan</h4><p>Tiga soal amplitudo/refleksi (y = 3 sin x, y = -0,5 cos x, y = -4 sin x); tiga soal periode (y = sin(2x), y = cos(x/3), y = sin(πx)); tiga soal garis tengah (y = sin x + 2, y = cos x - 3, y = sin x + 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan isolasi parameter mempertahankan dua parameter lain pada nilai netral (a = 1, b = 1, d = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek cepat tiap kelompok: (1) hanya a berubah ⇒ T = 2π, d = 0; (2) hanya b berubah ⇒ A = 1, d = 0; (3) hanya d berubah ⇒ A = 1, T = 2π.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penyelesaian y = cos(x/3): A = 1, d = 0, T = 2π/(1/3) = 6π, Δx = 3π/2. Lima titik kunci: (0, 1), (3π/2, 0), (3π, -1), (9π/2, 0), (6π, 1). Latihan: selesaikan kelima titik kunci dan rentang untuk delapan soal tersisa pada daftar di atas.</p>
  <h4>Batas Cakupan</h4><p>Seluruh soal pada subbab ini menggunakan c = 0.</p>
  <h4>Keterkaitan</h4><p>Melatih ulang konsep Bab 4, Bab 5, dan Bab 7 secara terpisah. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggeser titik potong sumbu-x secara tidak perlu saat hanya parameter a yang diubah.</p>
  </details>

  <details>
  <summary><h3>B. Set latihan kombinasi dua parameter (a dan b)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengasah ketepatan menggambar gelombang dengan rentang dan periode yang sama-sama berubah. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel lima titik kunci untuk fungsi y = a sin(bx) dan y = a cos(bx) termasuk variasi pecahan dan π.</p>
  <h4>Poin bahasan</h4><p>Kombinasi amplitudo pecahan/bulat dengan periode cepat/lambat; pemanfaatan penyesuaian skala sumbu untuk b kelipatan π.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bentuk y = a sin(bx) atau y = a cos(bx), garis tengah selalu berada di sumbu-x (y = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>A = |a|, rentang [-|a|, |a|], T = 2π/|b|, Δx = T/4.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = 2,5 sin(4x) memiliki A = 2,5, T = π/2, Δx = π/8, titik kunci (0, 0), (π/8, 2,5), (π/4, 0), (3π/8, -2,5), (π/2, 0). Latihan: buat tabel lima titik kunci dan rentang untuk (1) y = -3 cos(2x), (2) y = (1/2) sin((π/4)x), (3) y = 4 cos(x/2), dan (4) y = -1,5 sin(2πx).</p>
  <h4>Batas Cakupan</h4><p>Belum menyertakan pergeseran fase maupun pergeseran tegak.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4 dan Bab 5 menuju latihan tiga parameter pada Subbab 13C. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang langkah tetap π/2 untuk semua soal tanpa menyesuaikan dengan nilai b.</p>
  </details>

  <details>
  <summary><h3>C. Set latihan kombinasi tiga parameter (a, b, dan d)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengintegrasikan garis tengah y = d ke dalam sketsa gelombang berskala. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar y = a sin(bx) + d dan y = a cos(bx) + d beserta kotak panduan, intersep-y, dan jumlah akar per periode.</p>
  <h4>Poin bahasan</h4><p>Penentuan kotak panduan [0, T] × [d - |a|, d + |a|]; pemisahan titik potong garis tengah vs akar sumbu-x; evaluasi f(0).</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi posisi terhadap sumbu-x ditentukan oleh perbandingan |d| dan |a| (Subbab 7C).</p>
  <h4>Rumus &amp; prosedur</h4><p>f(0) = d (sinus) atau f(0) = a + d (kosinus); jumlah akar per siklus: 2 jika |d| &lt; |a|, 1 jika |d| = |a|, 0 jika |d| &gt; |a|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = -2 cos(πx) + 3 memiliki A = 2, T = 2, d = 3, rentang [1, 5] (0 akar), f(0) = -2 + 3 = 1. Lima titik kunci: (0, 1), (0,5; 3), (1, 5), (1,5; 3), (2, 1). Latihan: kerjakan analisis lengkap yang sama untuk (1) y = 3 sin(2x) - 1, (2) y = -4 cos(x/2) + 4, dan (3) y = 2 sin((π/3)x) - 5.</p>
  <h4>Batas Cakupan</h4><p>Seluruh soal tetap dengan c = 0.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 4, 5, 7, dan 8 sebelum memasukkan pergeseran fase pada Bab 14. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Mengira intersep-y untuk y = -2 cos(πx) + 3 adalah (0, 3) alih-alih (0, 1).</p>
  </details>

  <details>
  <summary><h3>D. Variasi soal tanda negatif (a &lt; 0, b &lt; 0, atau keduanya)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih ketenangan pembaca saat berhadapan dengan koefisien negatif ganda. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyederhanakan ekspresi bertanda negatif ganda ke bentuk baku b &gt; 0 lalu menggambar lima titik kuncinya secara akurat.</p>
  <h4>Poin bahasan</h4><p>Penerapan paritas sin(-kx) = -sin(kx) dan cos(-kx) = cos(kx); identifikasi hasil akhir apakah berupa +sin, -sin, +cos, atau -cos.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi tanda adalah langkah mengubah persamaan agar b &gt; 0 sebelum membaca lima titik kunci.</p>
  <h4>Rumus &amp; prosedur</h4><p>-A sin(-kx) + d = A sin(kx) + d; -A cos(-kx) + d = -A cos(kx) + d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = -3 sin(-2x) + 1 disederhanakan menjadi y = 3 sin(2x) + 1 (mulai naik dari garis tengah y = 1, puncak di π/4 dengan y = 4). Latihan: normalisasi lalu tentukan nilai di x = 0 dan x = T/4 untuk (1) y = 4 sin(-πx) - 2, (2) y = -2 cos(-3x) + 5, dan (3) y = -5 sin(-x/2).</p>
  <h4>Batas Cakupan</h4><p>Tanpa pergeseran fase φ; kasus dengan fase dibahas pada Bab 14A.</p>
  <h4>Keterkaitan</h4><p>Menguji ulang materi Bab 5C dan Bab 12B. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua tanda negatif pada -2 cos(-3x) saling menghilangkan menjadi +2 cos(3x).</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan dua grafik dalam satu bidang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengasah kemampuan analisis komparatif antara dua kurva tanpa pergeseran fase. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar pasangan kurva dalam satu sumbu, membandingkan periode serta amplitudonya, dan mencatat titik potong utamanya.</p>
  <h4>Poin bahasan</h4><p>Perbandingan dua kurva berbeda amplitudo; perbandingan dua kurva berbeda periode (misalnya sin x vs sin 2x); perbandingan sin(bx) vs cos(bx).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi b₂/b₁ menunjukkan berapa kali kurva kedua menyelesaikan siklus ketika kurva pertama menyelesaikan satu siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y₁ = sin(x) dan y₂ = sin(2x): T₁ = 2π, T₂ = π; keduanya bertemu di x = 0, π/3, π, 5π/3, 2π pada [0, 2π].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bandingkan y₁ = 2 cos(x) dan y₂ = cos(2x) pada [0, 2π]. Di x = 0, y₁ = 2 &gt; 1 = y₂; di x = π/2, y₁ = 0 &gt; -1 = y₂; di x = π, y₁ = -2 &lt; 1 = y₂. Latihan: gambar pada satu bidang y₁ = sin(x) dan y₂ = 2 sin(2x) pada [0, 2π], lalu identifikasi di x mana keduanya sama-sama bernilai 0.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan aljabar semua akar perpotongan kurva berfrekuensi berbeda menggunakan rumus sudut rangkap ditunda ke Buku 10.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 4E dan menjadi pengantar Bab 17 (superposisi dua gelombang). Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan dua skala sumbu-x berbeda saat menggambar dua kurva pada bidang yang sama.</p>
  </details>

  <details>
  <summary><h3>F. Soal diagnostik cepat: membaca sifat dari sketsa tanpa fase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah melatih kecepatan mencocokkan deskripsi verbal/sketsa dengan rumus kanonik. Rujukan utama: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan rumus bentuk y = a sin(bx) + d atau y = a cos(bx) + d secara cepat dari sekumpulan ciri puncak-lembah.</p>
  <h4>Poin bahasan</h4><p>Identifikasi fungsi induk dari posisi x = 0; pembacaan d dan A dari pasangan ekstremum; pembacaan b dari periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik cepat adalah latihan inferensi satu menit untuk mengenali sidik jari tiga parameter (a, b, d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kilat: x = 0 di y_maks ⇒ +cos; x = 0 di y_min ⇒ -cos; x = 0 di d (naik) ⇒ +sin; x = 0 di d (turun) ⇒ -sin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gelombang mulai di (0, 5), turun ke garis tengah y = 2 di x = 1, dan lembah y = -1 di x = 2. Sidik jari: +cos, d = 2, A = 3, T/4 = 1 ⇒ T = 4 ⇒ b = π/2. Hasil: y = 3 cos((π/2)x) + 2. Latihan: tuliskan rumus untuk (1) mulai (0, -3) naik ke garis tengah 0 di x = π/4; (2) mulai (0, 4) naik ke puncak 10 di x = 3.</p>
  <h4>Batas Cakupan</h4><p>Khusus kurva yang titik kuncinya jatuh tepat di x = 0.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kelancaran refleks sebelum memasuki latihan pergeseran fase Bab 14. Sumber: Lial dkk. (2021) §4.1; Stewart dkk. (2016) §5.3.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih fungsi sinus meskipun x = 0 berada di puncak atau lembah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Terarah Pergeseran Fase dan Rekonstruksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini berisi latihan tingkat lanjut dengan pergeseran fase penuh (c ≠ 0), rekonstruksi persamaan dari berbagai petunjuk, dan pembuktian ekuivalensi.</p>

  <details>
  <summary><h3>A. Menggambar kurva lengkap dengan pergeseran fase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan prosedur lima titik kunci lengkap ketika keempat parameter (a, b, c, d) aktif. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memfaktorkan koefisien b, menyusun lima titik kunci, dan menggambar satu siklus utuh beserta titik potong sumbu-y.</p>
  <h4>Poin bahasan</h4><p>Empat soal bervariasi mencakup pecahan π pada fase, koefisien b kelipatan π, amplitudo negatif, dan pergeseran tegak.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan penuh menuntut penyajian terstruktur: parameter (A, T, Δx, c, d, rentang), tabel lima titik, intersep-y, dan sketsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>y = a sin(b(x - c)) + d atau a cos(b(x - c)) + d; kotak panduan [c, c + T] × [d - |a|, d + |a|].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = -2 sin(2x + π/2) + 3 = -2 sin(2(x + π/4)) + 3. Diperoleh A = 2, T = π, Δx = π/4, c = -π/4, d = 3, rentang [1, 5]. Titik kunci: (-π/4, 3), (0, 1), (π/4, 3), (π/2, 5), (3π/4, 3). Latihan: kerjakan prosedur lengkap untuk (1) y = 3 cos(2x - π/3) - 1, (2) y = -4 sin((π/2)x - π/2) + 2, dan (3) y = 2 cos(-3x + π) + 4.</p>
  <h4>Batas Cakupan</h4><p>Tidak memerlukan kalkulator untuk nilai sudut kuadrantal dan istimewa.</p>
  <h4>Keterkaitan</h4><p>Puncak latihan teknis menggambar dari Bab 6 sampai Bab 9. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyederhanakan penyebut pecahan saat menambahkan Δx ke c.</p>
  </details>

  <details>
  <summary><h3>B. Rekonstruksi dari pasangan titik puncak dan lembah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun persamaan lengkap ketika informasi yang diberikan hanya dua koordinat ekstremum berdekatan. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan seluruh parameter (a, b, c, d) hanya dari koordinat satu puncak (x_p, y_maks) dan satu lembah terdekat (x_l, y_min).</p>
  <h4>Poin bahasan</h4><p>Menghitung T = 2|x_l - x_p|, b = 2π/T, d = (y_maks + y_min)/2, A = (y_maks - y_min)/2; menyusun bentuk kosinus dengan c = x_p dan bentuk sinus dengan c = x_p - T/4.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan ekstremum berdekatan secara unik menentukan sebuah sinusoid tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk kosinus langsung: y = A cos((2π/T)(x - x_p)) + d. Bentuk sinus ekuivalen: y = A sin((2π/T)(x - (x_p - T/4))) + d.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: puncak di (3, 10) dan lembah terdekat di (9, 2). Maka d = 6, A = 4, T = 2(9 - 3) = 12, b = π/6. Persamaan kosinus: y = 4 cos((π/6)(x - 3)) + 6. Bentuk sinus (c = 3 - 3 = 0): y = 4 sin((π/6)x) + 6! Uji di x = 9: 4 sin(3π/2) + 6 = 2 (cocok). Latihan: susun bentuk kosinus dan sinus untuk pasangan (puncak, lembah): (a) (π/4, 5) dan (3π/4, -1); (b) (2, 14) dan (8, 4).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan puncak dan lembah benar-benar berdekatan (bukan terpisah lebih dari setengah periode).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur Bab 10A–10D pada format data ringkas. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak |x_l - x_p| langsung sebagai T tanpa mengalikannya dengan 2.</p>
  </details>

  <details>
  <summary><h3>C. Mengonversi tabel nilai periodik ke persamaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membaca pola naik-turun dari data tabel berjarak tetap tanpa diberikan gambar terlebih dahulu. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak d, A, T, dan c dari tabel 5 hingga 9 baris nilai (x, y) berjarak seragam.</p>
  <h4>Poin bahasan</h4><p>Identifikasi nilai terbesar dan terkecil pada tabel; pengecekan simetri nilai sebelum dan sesudah puncak; pemetaan tabel ke kelima titik kunci; pengujian sisa baris tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel kuartal-periode adalah tabel dengan jarak antar-baris Δx = T/4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek wajib: selisih nilai y antara titik ekstremum dan titik tengah di kiri/kanannya harus sama besar dengan amplitudo A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: diberikan tabel (x, y) = (0, 1), (2, 4), (4, 1), (6, -2), (8, 1). Terbaca d = 1, A = 3, T = 8, b = π/4, mulai dari garis tengah naik di x = 0 ⇒ y = 3 sin((π/4)x) + 1. Latihan: tentukan persamaan paling hemat fase untuk tabel (x, y) = (1, 7), (2,5; 3), (4, -1), (5,5; 3), (7, 7) serta verifikasi pada x = 4.</p>
  <h4>Batas Cakupan</h4><p>Data diasumsikan ideal (bebas derau pengukuran); data nyata dibahas batasnya pada Bab 15–16.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pemodelan data tabel pada Bab 15, 16, dan 18. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa seluruh baris tabel ketika menentukan apakah ekstremumnya puncak atau lembah.</p>
  </details>

  <details>
  <summary><h3>D. Mencari dua atau empat rumus ekuivalen untuk satu kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguji kefasihan menggeser fase dan menukar tanda/fungsi tanpa mengubah grafik. Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan satu kurva dalam empat format berbeda (+sin, -sin, +cos, -cos) dengan pergeseran fase positif terkecil.</p>
  <h4>Poin bahasan</h4><p>Penetapan satu titik jangkar untuk masing-masing format: x_puncak (+cos), x_lembah (-cos), x_tengah_naik (+sin), x_tengah_turun (-sin).</p>
  <h4>Definisi &amp; notasi</h4><p>Kanonik fase positif terkecil mensyaratkan 0 ≤ c &lt; T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari satu titik puncak x_p dengan periode T: c_{+cos} = x_p; c_{-cos} = x_p + T/2; c_{+sin} = x_p - T/4; c_{-sin} = x_p + T/4 (masing-masing direduksi modulo T ke [0, T)).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva A = 5, d = 2, T = 8, puncak di x = 3. Empat rumus (0 ≤ c &lt; 8): (1) 5 cos((π/4)(x - 3)) + 2; (2) -5 cos((π/4)(x - 7)) + 2; (3) 5 sin((π/4)(x - 1)) + 2; (4) -5 sin((π/4)(x - 5)) + 2. Uji di x = 0 pada keempatnya: semua menghasilkan 2 - 5√2/2 ≈ -1,536. Latihan: tuliskan keempat rumus serupa untuk kurva A = 2, d = -1, T = 2π, lembah di x = π/3.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada bentuk kanonik b &gt; 0.</p>
  <h4>Keterkaitan</h4><p>Memantapkan keterampilan Bab 9D dan Bab 10E. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Salah menukar arah +T/4 dan -T/4 antara +sin dan -sin.</p>
  </details>

  <details>
  <summary><h3>E. Uji ketepatan numerik balik pada titik non-kuadrantal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memverifikasi persamaan hasil rekonstruksi di titik tengah kuadran (u = π/4, 3π/4, dsb.). Rujukan utama: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan nilai sin(π/4) = cos(π/4) = √2/2 ≈ 0,707 untuk memastikan bentuk lengkungan antara garis tengah dan puncak tepat.</p>
  <h4>Poin bahasan</h4><p>Evaluasi titik antara x = c + T/8, c + 3T/8, c + 5T/8, c + 7T/8; nilai harapan d ± A√2/2; pembedaan jelas antara kurva sinusoid sejati dan busur parabola.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik uji okta-periode adalah titik berjarak T/8 dari titik kunci terdekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di jarak T/8 dari garis tengah: y = d ± A(√2/2) ≈ d ± 0,707A.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada y = 4 sin((π/4)x) + 6 (T = 8, T/8 = 1), di x = 1 diperoleh y = 6 + 4(0,707) ≈ 8,828 (bukan tengah-tengah 8,0!). Nilai inilah yang membuktikan kurva melengkung cembung ke atas di atas garis lurus penghubung (0, 6) dan (2, 10). Latihan: hitung ketinggian tepat di x = T/8, 3T/8, 5T/8, dan 7T/8 untuk y = 6 cos((π/6)x) - 2.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan desimal cukup tiga angka di belakang koma (0,707).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengujian tiga titik Bab 10D dan mengakhiri seri latihan murni sebelum masuk aplikasi Bab 15–17. Sumber: Lial dkk. (2021) §4.2; Larson (2022).</p>
  <h4>Kesalahan umum</h4><p>Menduga tinggi di tengah-tengah antara x = 0 dan x = T/4 tepat sama dengan d + 0,5A.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar Model Pasang Surut Air Laut</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengilustrasikan penggunaan grafik kosinus/sinus sederhana untuk membaca ketinggian pasang surut air laut. Pemodelan harmonik multi-komponen lanjutan menjadi cakupan Buku 08.</p>

  <details>
  <summary><h3>A. Memetakan tinggi air rata-rata (d) dan amplitudo pasang (A)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan data pasang tertinggi (high tide) dan surut terendah (low tide) ke parameter vertikal. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menafsirkan makna fisis garis tengah d, amplitudo A, dan rentang [d - A, d + A] pada grafik pasang surut.</p>
  <h4>Poin bahasan</h4><p>Tinggi air rata-rata (mean sea level / datum lokal) sebagai garis tengah y = d; selisih pasang-surut total (tidal range) = 2A; satuan meter (m) pada sumbu vertikal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasang tertinggi H_maks = d + A; surut terendah H_min = d - A; tunggang pasang (tidal range) = H_maks - H_min = 2A.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = (H_maks + H_min)/2; A = (H_maks - H_min)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di sebuah dermaga, pasang tertinggi 3,4 m dan surut terendah 0,6 m. Maka tinggi rata-rata d = (3,4 + 0,6)/2 = 2,0 m dan amplitudo A = (3,4 - 0,6)/2 = 1,4 m (tunggang pasang 2,8 m). Latihan: tentukan d, A, dan tunggang pasang jika H_maks = 4,8 m dan H_min = 1,2 m.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai model satu gelombang sinusoid ideal; pengaruh angin, tekanan udara, dan bentuk teluk tidak dimodelkan di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 4D dan Bab 7B pada konteks nyata. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menyebut tunggang pasang 2,8 m sebagai amplitudo model.</p>
  </details>

  <details>
  <summary><h3>B. Periode semidiurnal dan penentuan koefisien b</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan selang waktu antar-pasang tertinggi untuk menghitung koefisien waktu b. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien b untuk periode semidiurnal eksak (≈ 12,4 jam) maupun penyederhanaan kelas (12 jam).</p>
  <h4>Poin bahasan</h4><p>Dua kali pasang dan dua kali surut per hari lunar (~24 jam 50 menit) menghasilkan periode ≈ 12,42 jam; penyederhanaan umum T = 12 jam ⇒ b = π/6 rad/jam; perbandingan pergeseran waktu pasang tiap hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasang semidiurnal adalah pola pasang surut dengan dua puncak dan dua lembah per hari lunar.</p>
  <h4>Rumus &amp; prosedur</h4><p>b = 2π/T. Untuk T = 12 jam: b = π/6 ≈ 0,524 rad/jam. Untuk T = 12,4 jam: b = 2π/12,4 ≈ 0,507 rad/jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika pasang tertinggi terjadi pukul 02.00 dan berikutnya pukul 14.24 (selang 12,4 jam), maka b = 2π/12,4 ≈ 0,5067 rad/jam. Dengan pendekatan T = 12 jam, puncak berikutnya terjadi pukul 14.00. Latihan: hitung nilai b untuk tipe pasang diurnal tunggal dengan T = 24,8 jam dan T = 24 jam.</p>
  <h4>Batas Cakupan</h4><p>Penguraian komponen harmonik astronomis (M2, S2, K1, O1) menjadi ranah oseanografi dan Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5A dan Bab 5E dengan sumbu horizontal t dalam jam. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan T = 24 jam untuk data yang jelas menampilkan dua puncak dalam sehari.</p>
  </details>

  <details>
  <summary><h3>C. Menentukan fase dari jam pasang tertinggi pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memosisikan fungsi kosinus tepat pada jam terjadinya pasang maksimum. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan H(t) = A cos(b(t - c)) + d dari jam pasang tertinggi pertama t_p.</p>
  <h4>Poin bahasan</h4><p>Pemilihan model +cos karena jam puncak t_p langsung berperan sebagai c; penggunaan jam dalam format desimal (misalnya 04.30 = 4,5); verifikasi jam surut terendah di t_p + T/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu acuan t = 0 umumnya ditetapkan pada pukul 00.00 (tengah malam).</p>
  <h4>Rumus &amp; prosedur</h4><p>H(t) = A cos((2π/T)(t - t_p)) + d. Surut terendah berikutnya terjadi di t = t_p + T/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: H_maks = 3,4 m di pukul 04.30 (t_p = 4,5), H_min = 0,6 m, T = 12 jam. Model: H(t) = 1,4 cos((π/6)(t - 4,5)) + 2,0. Cek surut terendah: t = 4,5 + 6 = 10,5 (pukul 10.30), H(10,5) = 1,4 cos(π) + 2,0 = 0,6 m. Latihan: susun model H(t) bila pasang tertinggi 4,2 m pukul 03.00 dan surut terendah 1,0 m pukul 09.15.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada satu siklus dasar 24 jam.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rekonstruksi kosinus Bab 10C dan Bab 14B. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan pukul 04.30 sebagai 4,30 jam alih-alih 4,5 jam.</p>
  </details>

  <details>
  <summary><h3>D. Membaca jendela waktu aman berlabuh (H(t) ≥ k)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memakai ketidaksamaan grafis untuk menentukan kapan kedalaman air mencukupi bagi kapal. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang waktu dalam satu siklus ketika kedalaman air memenuhi H(t) ≥ k.</p>
  <h4>Poin bahasan</h4><p>Menggambar garis batas aman kedalaman y = k di atas grafik H(t); menyelesaikan persamaan cos(b(t - c)) = (k - d)/A; mengonversi hasil jam desimal kembali ke format jam:menit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela aman (operational window) adalah interval waktu [t₁, t₂] saat H(t) ≥ k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt_setengah = (1/b) · arccos((k - d)/A); jendela aman di sekitar puncak t_p adalah [t_p - Δt_setengah, t_p + Δt_setengah].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memakai H(t) = 1,4 cos((π/6)(t - 4,5)) + 2,0, kapal butuh air ≥ 2,7 m. Hitung (2,7 - 2,0)/1,4 = 0,5. Karena arccos(0,5) = π/3, diperoleh Δt_setengah = (π/3)/(π/6) = 2 jam. Jadi jendela aman di sekitar pukul 04.30 adalah [2,5; 6,5], yaitu pukul 02.30 sampai 06.30 (durasi 4 jam). Latihan: hitung jendela waktu aman untuk ambang k = 2,0 m.</p>
  <h4>Batas Cakupan</h4><p>Hasil berlaku selama kondisi cuaca tenang dan model sinusoid tunggal valid.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung metode ketidaksamaan Bab 11D. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan Δt_setengah dengan 2 untuk memperoleh durasi total di kiri dan kanan puncak.</p>
  </details>

  <details>
  <summary><h3>E. Batas akurasi model sinus tunggal pasang surut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menumbuhkan sikap kritis terhadap penyederhanaan gelombang tunggal pada fenomena alam. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan minimal tiga alasan mengapa data pasang surut aktual menyimpang dari satu kurva sinusoid murni.</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan tinggi dua pasang dalam satu hari (diurnal inequality); perbedaan pasang purnama (spring tide) vs pasang perbani (neap tide); pengaruh meteorologis lokal; rujukan lanjutan ke model multi-gelombang.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu model adalah selisih e(t) = H_aktual(t) - H_model(t).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus perbaikan tunggal di sini; pemeriksaan sederhana dilakukan dengan membandingkan selisih tinggi kedua puncak dalam 24 jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pasang pagi mencapai 3,4 m tetapi pasang sore hanya 2,8 m, model tunggal dengan satu nilai A tidak dapat memuat keduanya sekaligus (residu puncak minimal 0,3 m). Latihan: berikan dua kondisi cuaca atau geografis yang membuat tabel pasang surut pelabuhan berbeda dari prediksi model sederhana.</p>
  <h4>Batas Cakupan</h4><p>Penggabungan beberapa komponen sinusoid untuk memodelkan spring/neap tide menjadi cakupan Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menjaga kejujuran batas cakupan Buku 06 terhadap Buku 08. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan pasang surut satu hari untuk meramal sepanjang bulan tanpa penyesuaian amplitudo.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pengantar Grafik Suhu Harian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggunakan siklus suhu udara 24 jam untuk mempraktikkan penentuan garis tengah, amplitudo, pergeseran fase siang hari, dan durasi suhu ambang.</p>

  <details>
  <summary><h3>A. Menaksir d dan A dari suhu maksimum-minimum harian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan prakiraan suhu harian (misalnya 24°C–32°C) menjadi parameter vertikal. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan suhu rata-rata harian d dan amplitudo ayunan suhu A beserta satuannya (°C).</p>
  <h4>Poin bahasan</h4><p>Suhu rata-rata model d = (S_maks + S_min)/2; amplitudo ayunan A = (S_maks - S_min)/2; interpretasi cuaca tropis (amplitudo kecil) vs gurun (amplitudo besar).</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu harian (diurnal temperature range) = S_maks - S_min = 2A.</p>
  <h4>Rumus &amp; prosedur</h4><p>d = (S_maks + S_min)/2; A = (S_maks - S_min)/2 (dalam °C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: prakiraan suhu kota pantai adalah minimum 24°C dan maksimum 32°C. Maka d = (32 + 24)/2 = 28°C dan A = (32 - 24)/2 = 4°C. Bandingkan dengan kota gurun (10°C hingga 38°C) yang memiliki d = 24°C dan A = 14°C. Latihan: hitung (d, A) untuk tiga kota dengan data (21°C, 29°C), (16°C, 28°C), dan (-4°C, 6°C).</p>
  <h4>Batas Cakupan</h4><p>Suhu diasumsikan mengikuti profil hari cerah tanpa hujan mendadak atau front cuaca dingin.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 15A; memperluas konteks penerapan Bab 7B. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai d selalu sama dengan suhu pukul 00.00.</p>
  </details>

  <details>
  <summary><h3>B. Periode 24 jam dan pergeseran fase siang hari</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa puncak suhu harian terjadi sekitar pukul 14.00–15.00, bukan tepat pukul 12.00. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan S(t) dengan periode T = 24 jam (b = π/12) dan fase puncak c sesuai jam terpanas.</p>
  <h4>Poin bahasan</h4><p>Penentuan b = 2π/24 = π/12 rad/jam; efek jeda pemanasan permukaan bumi (thermal lag) sehingga puncak di t ≈ 14 hingga 15; simetri model memprediksi titik terdingin di t = c - 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Jeda termal (thermal lag) menggeser puncak grafik suhu dari tengah hari matahari (12.00) ke sore hari (14.00–15.00).</p>
  <h4>Rumus &amp; prosedur</h4><p>S(t) = A cos((π/12)(t - t_maks)) + d, dengan t dalam jam (0 ≤ t ≤ 24).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila S_min = 24°C, S_maks = 32°C, dan puncak pukul 14.00, maka S(t) = 4 cos((π/12)(t - 14)) + 28. Uji titik terdingin: t = 14 - 12 = 2 (pukul 02.00), S(2) = 4 cos(-π) + 28 = 24°C. Latihan: susun persamaan untuk suhu maksimum 30°C pukul 15.00 dan minimum 20°C.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan simetri sempurna 12 jam naik dan 12 jam turun.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali metode Bab 5E dan Bab 10C. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menulis S(t) = 4 cos((π/12)(t + 14)) + 28 dengan tanda tambah sehingga puncak justru bergeser ke t = -14 (pukul 10.00).</p>
  </details>

  <details>
  <summary><h3>C. Membaca nilai suhu di jam tertentu dan titik rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memprediksi suhu pada jam pagi, malam, dan tengah malam dari persamaan yang telah dibuat. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung S(t) untuk jam acak seperti 06.00, 08.00, 12.00, dan 20.00 serta menentukan dua jam saat suhu tepat sama dengan rata-rata d.</p>
  <h4>Poin bahasan</h4><p>Evaluasi titik istimewa ketika (t - t_maks) kelipatan 2, 3, 4, atau 6 jam; dua waktu perpotongan garis tengah di t_maks - 6 dan t_maks + 6.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik netral harian adalah dua waktu saat S(t) = d.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena T = 24 jam, Δt = T/4 = 6 jam. Waktu S(t) = d terjadi di t = t_maks - 6 (menuju panas) dan t = t_maks + 6 (menuju sejuk).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada S(t) = 4 cos((π/12)(t - 14)) + 28: suhu rata-rata 28°C tercapai pukul 08.00 dan 20.00. Pukul 10.00: S(10) = 4 cos(-π/3) + 28 = 4(0,5) + 28 = 30°C. Latihan: hitung suhu pukul 00.00, 06.00, 12.00, dan 18.00 dari persamaan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mempertimbangkan kelembapan udara atau indeks panas (heat index).</p>
  <h4>Keterkaitan</h4><p>Menggunakan pemetaan sudut istimewa Bab 2D dan Bab 8B. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung selisih jam melewati tengah malam, misalnya dari t = 14 ke t = 0.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung durasi suhu di atas ambang tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan berapa jam dalam sehari suhu melebihi ambang kenyamanan atau batas kerja. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan jam mulai, jam berakhir, dan total durasi S(t) ≥ S_ambang.</p>
  <h4>Poin bahasan</h4><p>Penggunaan garis batas horizontal y = S_ambang; simetri durasi di sekitar t_maks; interpretasi hasil untuk perencanaan energi pendingin atau aktivitas luar ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi ambang D adalah total jam per hari saat S(t) ≥ S_ambang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt = (12/π) · arccos((S_ambang - d)/A); durasi total D = 2Δt, berlangsung pada [t_maks - Δt, t_maks + Δt].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada S(t) = 4 cos((π/12)(t - 14)) + 28, cari durasi suhu ≥ 30°C. Hitung (30 - 28)/4 = 0,5 ⇒ arccos(0,5) = π/3 ⇒ Δt = (12/π)(π/3) = 4 jam. Jadi suhu ≥ 30°C berlangsung pukul 10.00 hingga 18.00 (total 8 jam). Latihan: tentukan jam mulai dan berakhir suhu ≤ 26°C pada model yang sama.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hanya valid selama d - A ≤ S_ambang ≤ d + A.</p>
  <h4>Keterkaitan</h4><p>Menggunakan teknik Bab 11D pada konteks iklim harian. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus invers untuk suhu ≥ 33°C yang berada di luar rentang [24, 32].</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi penyimpangan suhu nyata terhadap sinusoid</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan prediksi kurva simetris terhadap kenyataan bahwa pemanasan pagi lebih cepat daripada pendinginan malam. Rujukan utama: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali asimetri alami suhu harian dan menyatakan kapan model sinusoid tunggal tidak lagi akurat.</p>
  <h4>Poin bahasan</h4><p>Waktu naik dari minimum ke maksimum sering lebih singkat (~8–9 jam) daripada waktu turun (~15–16 jam); efek hujan sore atau awan tebal yang meratakan puncak; interpretasi residu.</p>
  <h4>Definisi &amp; notasi</h4><p>Asimetri diurnal terjadi ketika t_maks - t_min ≠ 12 jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika data mencatat t_min pukul 05.30 dan t_maks pukul 14.00, selang naik hanya 8,5 jam dan selang turun 15,5 jam (tidak sama dengan T/2 = 12 jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah laporan mencatat suhu 23°C pukul 05.00 dan 31°C pukul 14.00. Model sinus simetris memaksa minimum di pukul 02.00 sehingga suhu pukul 05.00 diprediksi 24,2°C (residu 1,2°C). Latihan: diskusikan faktor lokal apa yang menyebabkan penurunan suhu malam melambat dibanding prediksi kurva kosinus.</p>
  <h4>Batas Cakupan</h4><p>Model fungsi terpotong (piecewise) atau deret Fourier untuk asimetri suhu berada di luar cakupan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 15E dalam menanamkan disiplin batas model. Sumber: Stewart dkk. (2016) §5.6; Lial dkk. (2021) §4.5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model kosinus selalu akurat untuk seluruh hari tanpa memeriksa apakah jam minimum dan maksimum terpaut sekitar 12 jam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pengantar Gelombang Bunyi dan Superposisi Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan amplitudo dan frekuensi sinusoid dengan tinggi dan kuat nada murni, serta menunjukkan penjumlahan dua gelombang berfrekuensi sama. Analisis spektrum kompleks dibahas di Buku 08.</p>

  <details>
  <summary><h3>A. Amplitudo sebagai kenyaringan relatif dan frekuensi sebagai tinggi nada</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan dua parameter grafik gelombang bunyi murni ke persepsi pendengaran dasar. Rujukan utama: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan grafik nada keras vs pelan (amplitudo) dan nada tinggi vs rendah (frekuensi/periode).</p>
  <h4>Poin bahasan</h4><p>Grafik y(t) = A sin(2πft); semakin besar A semakin tinggi puncak dan semakin keras nada relatif; semakin besar f semakin rapat gelombang dan semakin tinggi nada; contoh nada standar A4 = 440 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Nada murni (pure tone) adalah gelombang sinus tunggal dengan amplitudo A dan frekuensi f konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>y(t) = A sin(2πft), dengan T = 1/f. Untuk nada A4: f = 440 Hz, T = 1/440 ≈ 0,00227 s = 2,27 ms.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: nada A5 (satu oktaf di atas A4) memiliki f = 880 Hz sehingga dalam waktu 2,27 ms (1 siklus A4), grafik A5 menyelesaikan tepat 2 siklus penuh. Jika amplitudo nada A5 setengah amplitudo A4, puncaknya separuh lebih rendah. Latihan: hitung periode dalam milidetik (ms) untuk nada C4 (261,6 Hz) dan E4 (329,6 Hz).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skala logaritmik desibel (dB) atau kurva kepekaan telinga manusia.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung hubungan periode-frekuensi dari Bab 5D. Sumber: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <h4>Kesalahan umum</h4><p>Menggambar nada lebih tinggi sebagai gelombang yang lebih tinggi secara vertikal (seharusnya lebih rapat secara horizontal).</p>
  </details>

  <details>
  <summary><h3>B. Penjumlahan ordinat dua gelombang sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan gagasan superposisi melalui penjumlahan langsung nilai y₁(t) + y₂(t) di titik-titik kunci. Rujukan utama: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuat sketsa grafik jumlah y = y₁ + y₂ dengan menambahkan ordinat kedua gelombang pada kisi absis yang sama.</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi linear pada gelombang; penyusunan tabel empat baris (t, y₁, y₂, y₁ + y₂); efek ketika kedua kurva sama tanda (saling menguatkan) vs beda tanda (saling melemahkan).</p>
  <h4>Definisi &amp; notasi</h4><p>Superposisi (penjumlahan ordinat) membentuk fungsi baru S(t) = y₁(t) + y₂(t) pada setiap t dalam domain bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>S(t_k) = y₁(t_k) + y₂(t_k) untuk setiap titik kisi t_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada y₁ = sin x dan y₂ = cos x di x = 0, π/4, π/2, 3π/4, π: diperoleh S = (1, √2 ≈ 1,414, 1, 0, -1). Puncak baru berada di x = π/4 setinggi √2, bukan 2! Latihan: susun tabel penjumlahan ordinat untuk y = 2 sin x + sin(2x) pada x = kπ/4 (k = 0, 1, …, 8).</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan dua gelombang berfrekuensi berbeda yang menghasilkan pola layangan (beats) kompleks dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kelancaran membaca tabel titik kunci dari Bab 8B. Sumber: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan amplitudo secara mentah (1 + 1 = 2) padahal puncak kedua gelombang tidak terjadi pada x yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan A₁ sin(ωt) + A₂ cos(ωt) menjadi satu sinusoid</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan fakta penting bahwa penjumlahan sinus dan kosinus berfrekuensi sama tetap menghasilkan satu gelombang sinusoid murni. Rujukan utama: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung amplitudo gabungan R = √(A₁² + A₂²) dan memahami bahwa periode T tidak berubah.</p>
  <h4>Poin bahasan</h4><p>Kesamaan frekuensi menjaga periodisitas tunggal T = 2π/ω; rumus amplitudo resultan dengan Pythagoras; pencarian sudut pergeseran α dari tan α = A₂/A₁ (dengan memperhatikan kuadran).</p>
  <h4>Definisi &amp; notasi</h4><p>Amplitudo resultan R dari kombinasi linear A₁ sin(ωt) + A₂ cos(ωt) memenuhi R = √(A₁² + A₂²).</p>
  <h4>Rumus &amp; prosedur</h4><p>A₁ sin(ωt) + A₂ cos(ωt) = R sin(ωt + α), dengan R = √(A₁² + A₂²), cos α = A₁/R, dan sin α = A₂/R.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk y = 3 sin(2x) + 4 cos(2x), diperoleh R = √(3² + 4²) = 5, periode tetap T = π, cos α = 3/5 = 0,6 dan sin α = 4/5 = 0,8 (α ≈ 0,927 rad di kuadran I). Jadi y = 5 sin(2x + 0,927) dengan rentang [-5, 5]. Latihan: hitung amplitudo resultan R, periode, dan rentang dari y = sin x + cos x serta y = 5 sin(3x) - 12 cos(3x).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila kedua gelombang memiliki koefisien frekuensi ω yang persis sama.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan contoh numerik Subbab 17B sekaligus mengaitkan bentuk umum Bab 9. Sumber: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <h4>Kesalahan umum</h4><p>Menulis amplitudo y = 3 sin(2x) + 4 cos(2x) sama dengan 3 + 4 = 7.</p>
  </details>

  <details>
  <summary><h3>D. Interferensi konstruktif dan destruktif sefrekuensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenali dua kasus ekstrem penjumlahan gelombang berdasarkan beda fase Δφ. Rujukan utama: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi apakah dua gelombang sefrekuensi saling memperkuat maksimum atau saling meniadakan total dari beda fasenya.</p>
  <h4>Poin bahasan</h4><p>Kasus sefase (Δφ = 2kπ): amplitudo maksimum A₁ + A₂ (konstruktif penuh); kasus berlawanan fase (Δφ = (2k+1)π): amplitudo minimum |A₁ - A₂| (destruktif penuh; tepat nol bila A₁ = A₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Beda fase Δφ = |φ₁ - φ₂| mengukur jarak relatif posisi puncak dua gelombang berfrekuensi sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk y₁ = A₁ sin(ωt - φ₁) dan y₂ = A₂ sin(ωt - φ₂): Δφ = 2kπ ⇒ R = A₁ + A₂; Δφ = (2k+1)π ⇒ R = |A₁ - A₂|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y₁ = 2 sin(x) dan y₂ = 2 sin(x - π) = -2 sin(x) memiliki beda fase π, sehingga jumlahnya identik y₁ + y₂ = 0 (destruktif sempurna, prinsip dasar peredam bising). Sebaliknya, y₁ = 2 sin(x) dan y₂ = 3 sin(x - 2π) menghasilkan 5 sin(x). Latihan: tentukan apakah pasangan berikut mengalami interferensi konstruktif penuh, destruktif penuh, atau parsial: (a) 4 cos(2x) dan 4 cos(2x - π); (b) 3 sin(x) dan 2 cos(x).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interferensi spasial dua sumber di bidang 2D/3D (ranah fisika gelombang).</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat refleksi Bab 9D dengan aplikasi fisis sederhana. Sumber: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua gelombang berbeda amplitudo (misalnya 3 dan 2) yang berlawanan fase akan menghasilkan garis nol.</p>
  </details>

  <details>
  <summary><h3>E. Batas pengantar bunyi dan transisi ke Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menegaskan batas materi superposisi dasar pada Buku 06 agar tidak tumpang tindih dengan pemodelan periodik terapan Buku 08. Rujukan utama: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan mana penjumlahan gelombang yang masih tergolong sinusoid tunggal dan mana yang memerlukan analisis lanjut pada Buku 08.</p>
  <h4>Poin bahasan</h4><p>Gelombang berfrekuensi berbeda (misalnya sin(x) + sin(2x) atau sin(440·2πt) + sin(442·2πt)) bukan lagi sinusoid murni; rujukan ke harmonik, layangan (beats), dan gelombang teredam pada Buku 08.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinusoid tunggal dapat dinyatakan dalam satu suku A sin(b(x - c)) + d; gabungan multi-frekuensi memerlukan beberapa suku trigonometri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk f₁ ≠ f₂, periode gabungan (bila rasional) adalah KPK dari T₁ dan T₂, dan bentuk gelombangnya tidak lagi memiliki satu amplitudo tetap yang konstan terhadap garis tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: y = sin(x) + sin(2x) masih periodik 2π (KPK dari 2π dan π), tetapi tidak lagi simetris sederhana seperti sinusoid tunggal. Bandingkan dengan y = sin(x) + cos(x) = √2 sin(x + π/4) yang tetap sinusoid murni. Latihan: klasifikasikan mana yang dapat ditulis sebagai satu sinusoid tunggal dari: 3 sin(2x) - cos(2x), sin(x) + sin(3x), dan 2 cos(x) + 2 sin(x - π/2).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus jumlah-ke-produk atau deret Fourier di sini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan Buku 06 terhadap Buku 08 (*Model Periodik Terapan*). Sumber: Lial dkk. (2021) §4.5; Stewart dkk. (2016) §5.6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan rumus R = √(A₁² + A₂²) pada penjumlahan dua gelombang dengan frekuensi berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Terpadu: Analisis dan Validasi Kurva Periodik</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh kompetensi Buku 06 dalam satu alur kerja end-to-end mulai dari pembacaan data hingga audit ketepatan kurva dan daftar periksa mandiri.</p>

  <details>
  <summary><h3>A. Alur kerja enam langkah dari data menuju persamaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyajikan protokol standar yang dapat dipakai pada setiap soal maupun kasus data periodik sederhana. Rujukan utama: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan urutan kerja lengkap enam langkah tanpa melewatkan tahap verifikasi.</p>
  <h4>Poin bahasan</h4><p>(1) Tentukan satuan sumbu &amp; konteks; (2) baca y_maks dan y_min untuk menghitung d dan A; (3) tentukan periode T dan b = 2π/T; (4) pilih model hemat fase dan tentukan c; (5) susun rentang, intersep-y, dan sketsa kotak panduan; (6) verifikasi di minimal tiga titik termasuk satu titik non-kuadrantal.</p>
  <h4>Definisi &amp; notasi</h4><p>Protokol enam langkah adalah daftar urut kerja baku yang menjamin keterlacakan setiap parameter (a, b, c, d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan hitung: d = (M+m)/2 → A = (M-m)/2 → b = 2π/T → c dari titik jangkar → y(x) = ±A trig(b(x-c)) + d → uji residu r_i = y_data(x_i) - y(x_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh terpadu: data suhu harian menunjukkan puncak 31°C pukul 15.00 dan minimum 21°C pukul 03.00. Mengikuti 6 langkah: (1) t dalam jam, S dalam °C; (2) d = 26°C, A = 5°C; (3) T = 2(15 - 3) = 24 jam, b = π/12; (4) model kosinus c = 15: S(t) = 5 cos((π/12)(t - 15)) + 26; (5) rentang [21, 31], S(0) = 5 cos(-5π/4) + 26 ≈ 22,46°C; (6) uji t = 9 → 26°C, t = 21 → 26°C, t = 3 → 21°C. Latihan: terapkan enam langkah serupa pada data ketinggian kabin bianglala berdiameter 40 m (dasar 2 m di atas tanah, 1 putaran = 60 detik, penumpang naik di titik terendah pada t = 0).</p>
  <h4>Batas Cakupan</h4><p>Dikhususkan bagi sistem satu frekuensi yang mendekati sinusoid ideal.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh materi Bab 1 hingga Bab 17. Sumber: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menebak nilai c sebelum memastikan nilai periode T dan garis tengah d benar.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan residu pada titik tengah antar-puncak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan titik data di luar ekstremum untuk menilai seberapa baik model mewakili fenomena sebenarnya. Rujukan utama: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung residu r_i = y_aktual - y_model dan residu maksimum |r|_maks pada sekumpulan titik data.</p>
  <h4>Poin bahasan</h4><p>Mengapa titik puncak dan lembah tidak cukup menguji bentuk lengkungan; evaluasi di titik kuartal periode dan okta-periode; penafsiran residu kecil vs besar relatif terhadap amplitudo A.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu relatif adalah |r_i| / A × 100%, mengukur seberapa besar simpangan dibandingkan tinggi ayunan gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_i = y_i - y_model(x_i); galat relatif puncak-tengah = max|r_i| / A × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suatu dataset dengan A = 5, nilai aktual di kuartal periode adalah 27°C sedangkan prediksi model adalah 26°C. Residu r = +1°C atau residu relatif 1/5 × 100% = 20%, menandakan adanya asimetri pemanasan yang perlu dicatat. Latihan: hitung residu dan residu relatif pada t = 0, 3, 6, 9, 12 jika data mencatat (22, 21, 23, 27, 30) untuk model S(t) = 5 cos((π/12)(t - 15)) + 26.</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai regresi kuadrat terkecil (least squares) atau uji statistik formal (ranah Statistika dan Buku 08).</p>
  <h4>Keterkaitan</h4><p>Memperdalam evaluasi batas model dari Bab 15E dan Bab 16E. Sumber: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model sangat akurat hanya karena cocok di puncak dan lembah tempat nilai tersebut memang diambil.</p>
  </details>

  <details>
  <summary><h3>C. Uji sensitivitas terhadap pergeseran fase kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memeriksa seberapa besar kesalahan prediksi waktu/posisi apabila c bergeser tipis. Rujukan utama: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melihat dampak pergeseran kecil Δc terhadap nilai f(x) paling besar di sekitar garis tengah.</p>
  <h4>Poin bahasan</h4><p>Gelombang paling curam tepat di garis tengah dan paling datar di puncak/lembah; konsekuensi praktis bahwa salah geser fase 0,5 jam berdampak terbesar saat suhu naik cepat di pagi hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas fase adalah besar perubahan nilai fungsi |f(x; c + Δc) - f(x; c)| pada x tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan terbesar terjadi di sekitar garis tengah (mendekati |A · b · Δc| untuk Δc kecil), sedangkan di sekitar puncak perubahannya kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pada S(t) = 5 cos((π/12)(t - 15)) + 26: bila puncak keliru ditaruh di 14.00 (Δc = 1 jam), di sekitar puncak t = 15 nilainya hanya bergeser 5 - 5 cos(π/12) ≈ 0,17°C. Namun di sekitar garis tengah t = 9, nilainya meleset 5 sin(π/12) ≈ 1,29°C! Latihan: bandingkan dampak galat fase Δc = 1 jam pada t = 3 dan t = 21 untuk model yang sama.</p>
  <h4>Batas Cakupan</h4><p>Disajikan lewat evaluasi numerik langsung tanpa turunan parsial formal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kemiringan terbesar di garis tengah (Bab 2C) dengan keandalan model. Sumber: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat pergeseran fase selalu menghasilkan selisih ketinggian yang sama di setiap titik grafik.</p>
  </details>

  <details>
  <summary><h3>D. Memilih antara representasi sinus dan kosinus pada laporan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menstandarkan cara menuliskan model terbaik yang paling mudah dibaca orang lain. Rujukan utama: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan alasan yang jelas ketika memilih bentuk kosinus (berbasis puncak/lembah) vs bentuk sinus (berbasis titik rata-rata).</p>
  <h4>Poin bahasan</h4><p>Kosinus unggul bila data menonjolkan jam maksimum/minimum (suhu, pasang surut); sinus unggul bila data dimulai tepat di garis tengah bergerak naik (ayunan dari titik setimbang, bianglala dari sumbu tengah); kesetaraan matematis penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Representasi kanonik terbaik adalah persamaan ekuivalen yang menghasilkan nilai |c| paling dekat ke 0 atau paling mudah diinterpretasi secara konteks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih +A cos(b(t - t_maks)) + d bila t_maks menjadi acuan utama; pilih +A sin(b(t - t_netral_naik)) + d bila t_netral menjadi acuan utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laporan cuaca harian dengan S_maks di pukul 15.00, bentuk 5 cos((π/12)(t - 15)) + 26 langsung memperlihatkan jam terpanas (15) di dalam rumus, jauh lebih informatif daripada 5 sin((π/12)(t - 9)) + 26 meski keduanya sama persis. Latihan: pilih dan tuliskan representasi paling komunikatif untuk (a) posisi penumpang bianglala yang mulai dari tengah bergerak naik di t = 0; (b) pasang surut yang surut terendahnya di pukul 04.00.</p>
  <h4>Batas Cakupan</h4><p>Penilaian kepraktisan tidak mengubah nilai kebenaran ekuivalensi matematis.</p>
  <h4>Keterkaitan</h4><p>Mengikat keputusan Bab 10C dan Bab 14D ke standar penulisan laporan rapi. Sumber: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu jenis fungsi secara matematis lebih benar daripada fungsi lainnya padahal keduanya ekuivalen.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa verifikasi mandiri grafik sinus dan kosinus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyediakan lembar audit ringkas akhir sebelum pembaca menutup buku dan melanjutkan ke Buku 07. Rujukan utama: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaudit sendiri sketsa maupun persamaan rekonstruksinya dengan daftar periksa sembilan butir.</p>
  <h4>Poin bahasan</h4><p>Audit parameter (a, b, c, d), audit tanda negatif dan pemfaktoran b, audit skala/satuan sumbu, audit lima titik kunci, audit bentuk mulus, audit intersep-y, dan audit titik uji bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa akhir adalah kriteria kelayakan minimum sebuah grafik atau persamaan sinusoid sebelum dinyatakan selesai.</p>
  <h4>Rumus &amp; prosedur</h4><p>9 cek wajib: (1) b &gt; 0 sudah terfaktor? (2) A = |a| &gt; 0? (3) T = 2π/b? (4) Δx = T/4 seragam? (5) Garis tengah y = d &amp; rentang [d-A, d+A] benar? (6) Arah gerak di x = c cocok (+sin naik, -sin turun, +cos puncak, -cos lembah)? (7) Kurva mulus &amp; mendatar di puncak/lembah? (8) Satuan radian/derajat konsisten? (9) Minimal 1 titik uji independen cocok?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh audit singkat pada y = -3 cos(2x - π) + 1: (1) terfaktor jadi 2(x - π/2); (2) A = 3; (3) T = π; (4) Δx = π/4; (5) d = 1, rentang [-2, 4]; (6) lembah di x = π/2 dengan y = -2; (7) lengkungan halus; (8) radian; (9) uji x = 0 ⇒ y = -3 cos(-π) + 1 = +4 (puncak). Semua lolos! Latihan: audit sendiri satu grafik dan satu persamaan rekonstruksi dari Bab 13 dan Bab 14 menggunakan sembilan butir tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup asimptot tegak maupun periode π milik fungsi tangen/kotangen (silakan lanjut ke Buku 07).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 06 (*Grafik Sinus dan Cosinus*) dan mengarahkan pembaca menuju Buku 07 (*Grafik Tangen dan Fungsi Trigonometri Lainnya*) serta Buku 08 (*Model Periodik Terapan*). Sumber: Lial dkk. (2021) §4.1, §4.2, dan §4.5; Stewart dkk. (2016) §5.3 dan §5.6.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan butir ke-1 (pemfaktoran b) dan butir ke-9 (titik uji independen) saat memeriksa pekerjaan sendiri.</p>
  </details>

</details>
