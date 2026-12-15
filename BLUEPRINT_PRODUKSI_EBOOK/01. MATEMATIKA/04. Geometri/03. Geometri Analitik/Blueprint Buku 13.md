<h1>Irisan Kerucut</h1>

<h2>Daftar Bab Buku 13</h2>

<p><strong>Batas Cakupan:</strong> Buku "Irisan Kerucut" menguraikan rangkaian 18 bab secara berjenjang: (1) kerucut ganda dan irisan yang lahir beserta bola Dandelin; (2–6) parabola sebagai tempat kedudukan, bentuk baku berpuncak asal dan sembarang, unsur fokus-direktriks-latus rektum, serta penerapan antena dan reflektor; (7–11) elips sebagai tempat kedudukan dua fokus, bentuk baku berpusat asal dan bergeser, eksentrisitas, serta lintasan orbit benda langit; (12–14) hiperbola sebagai tempat kedudukan selisih jarak, persamaan baku, asimtot, dan hiperbola sekawan; serta (15–18) bentuk umum derajat dua dan rotasi sumbu, uji diskriminan, persamaan parametrik, dan kajian kasus rekayasa terpadu. Buku-buku lain dalam kelompok 03. Geometri Analitik yang sama — Buku 10 ("Titik dan Garis pada Bidang Koordinat"), Buku 11 ("Persamaan Garis Lurus"), dan Buku 12 ("Lingkaran pada Bidang Koordinat") — membahas pokoknya masing-masing dan tidak diulang di sini kecuali sebagai prasyarat atau kasus batas khusus lingkaran pada klasifikasi diskriminan.</p>

<details>
<summary><h2>Bab 1: Kerucut ganda dan irisan yang lahir</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan model spasial kerucut tegak ganda dalam ruang berdimensi tiga dan mengklasifikasikan kurva hasil perpotongannya dengan bidang datar berdasarkan sudut kemiringan bidang terhadap sumbu kerucut.</p>

  <details>
  <summary><h3>A. Kerucut ganda sebagai bidang</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada representasi aljabar dan geometris permukaan kerucut lingkaran tegak ganda di ruang Cartesius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan permukaan kerucut lingkaran tegak ganda dari sudut setengah puncak dan mengidentifikasi garis pelukis serta kedua selimutnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi kerucut ganda melalui rotasi garis pelukis terhadap sumbu simetri.</li>
    <li>Persamaan permukaan kerucut tegak x^2 + y^2 = (z tan alpha)^2 dengan 0 &lt; alpha &lt; pi/2.</li>
    <li>Peran puncak kerucut di titik asal (0,0,0) sebagai pemisah selimut atas dan selimut bawah (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerucut lingkaran tegak ganda (double right circular cone) adalah permukaan kuadrik yang dibentuk oleh garis pelukis (generator) berpotongan dengan sumbu kerucut pada sudut setengah puncak alpha (0 &lt; alpha &lt; pi/2). Variabel (x, y, z) menyatakan koordinat titik di ruang R^3, dengan selimut atas untuk z &gt; 0 dan selimut bawah untuk z &lt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari segitiga siku-siku pada penampang vertikal melalui sumbu-z, jari-jari penampang pada ketinggian z memenuhi r = |z| tan(alpha). Substitusi r^2 = x^2 + y^2 menghasilkan x^2 + y^2 - z^2 tan^2(alpha) = 0. Langkah identifikasi: (1) tentukan sudut alpha dari kemiringan garis pelukis, (2) hitung k = tan^2(alpha), (3) uji apakah titik (x_0, y_0, z_0) memenuhi x_0^2 + y_0^2 = k z_0^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah kerucut tegak ganda memiliki sudut setengah puncak alpha = 30 derajat, sehingga tan(30 derajat) = 1/sqrt(3) dan persamaannya x^2 + y^2 = z^2/3. Pada ketinggian z = 6, jari-jari penampangnya r = 6/sqrt(3) = 2*sqrt(3) satuan. Latihan: Tentukan persamaan kerucut jika titik (3, 4, 5) terletak pada selimut atasnya, lalu hitung alpha dalam derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada kerucut lingkaran tegak; kerucut miring (oblique cone) dan permukaan kuadrik lain seperti hiperboloida tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan sistem koordinat ruang dasar dan menjadi landasan spasial bagi Subbab 1.B hingga 1.E serta seluruh definisi irisan kerucut pada bab-bab selanjutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kerucut hanya terdiri atas satu selimut (z &gt;= 0) sehingga kehilangan cabang kedua hiperbola saat bidang pemotong miring tajam.</p>

  </details>

  <details>
  <summary><h3>B. Irisan mendatar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perpotongan kerucut ganda dengan bidang horizontal yang tegak lurus sumbu kerucut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa irisan bidang mendatar menghasilkan lingkaran untuk ketinggian tak nol dan titik tunggal tepat di puncak kerucut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi bidang horizontal z = z_0 ke dalam persamaan kerucut ganda.</li>
    <li>Penentuan jari-jari lingkaran hasil irisan sebagai fungsi jarak dari puncak.</li>
    <li>Kasus degenerasi titik tunggal saat bidang tepat melewati puncak z_0 = 0 (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bidang mendatar adalah bidang berpersamaan z = z_0 yang tegak lurus terhadap sumbu-z (sudut terhadap sumbu beta = pi/2). Hasil irisan tak-degenerasi berupa lingkaran berpusat di (0, 0, z_0) dengan jari-jari r = |z_0| tan(alpha).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan z = z_0 ke x^2 + y^2 = z^2 tan^2(alpha): diperoleh x^2 + y^2 = (z_0 tan alpha)^2. Prosedur analisis: (1) pastikan z_0 konstan, (2) jika z_0 != 0 maka jari-jari r = |z_0| tan(alpha) &gt; 0, (3) jika z_0 = 0 maka x^2 + y^2 = 0 hanya dipenuhi titik asal (0,0,0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kerucut x^2 + y^2 = z^2 (alpha = 45 derajat) dipotong bidang z = -4. Irisannya adalah lingkaran x^2 + y^2 = 16 pada bidang z = -4 dengan jari-jari 4 satuan dan keliling 8*pi. Latihan: Tentukan ketinggian z_0 agar irisan mendatar pada kerucut dengan tan(alpha) = 3/4 memiliki luas 36*pi satuan luas.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan umum lingkaran pada bidang koordinat xy beserta garis singgungnya sudah dituntaskan pada Buku 12 dan tidak diulang di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan model kerucut Subbab 1.A dan menjadi kasus batas (eksentrisitas e = 0) bagi irisan miring pada Subbab 1.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil nilai mutlak |z_0| saat menghitung jari-jari ketika bidang memotong selimut bawah (z_0 &lt; 0).</p>

  </details>

  <details>
  <summary><h3>C. Irisan miring</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada bidang pemotong miring yang hanya memotong satu selimut kerucut dan menghasilkan kurva tertutup elips.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan syarat sudut bidang untuk menghasilkan elips serta menjelaskan hubungan fokusnya melalui konstruksi dua bola Dandelin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat sudut kemiringan bidang: alpha &lt; theta &lt; pi/2 terhadap sumbu kerucut.</li>
    <li>Pembuktian geometri jumlah jarak ke dua fokus konstan dengan dua bola Dandelin (Apostol, 1967).</li>
    <li>Hubungan sudut bidang terhadap eksentrisitas elips e = cos(theta)/cos(alpha) &lt; 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan theta adalah sudut lancip antara bidang pemotong pi dan sumbu kerucut, sedangkan alpha adalah sudut setengah puncak. Bidang pi menghasilkan irisan elips apabila pi tidak melalui puncak dan alpha &lt; theta &lt; pi/2. Dua bola Dandelin (Dandelin spheres) adalah dua bola di dalam selimut yang menyinggung kerucut sepanjang lingkaran k_1, k_2 dan menyinggung bidang pi di fokus F_1, F_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada konstruksi Dandelin, untuk sembarang titik P pada elips, garis pelukis melalui P memotong k_1 di Q_1 dan k_2 di Q_2. Karena garis singgung dari titik luar ke bola sama panjang, PF_1 = PQ_1 dan PF_2 = PQ_2. Jadi PF_1 + PF_2 = PQ_1 + PQ_2 = Q_1Q_2, yaitu jarak miring konstan antara bidang sejajar k_1 dan k_2. Eksentrisitas memenuhi e = cos(theta)/cos(alpha).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kerucut dengan alpha = 30 derajat dipotong bidang miring bersudut theta = 60 derajat terhadap sumbu. Karena 30 &lt; 60 &lt; 90 derajat, irisannya adalah elips dengan eksentrisitas e = cos(60)/cos(30) = 0,5 / (sqrt(3)/2) = 1/sqrt(3) approx 0,577. Latihan: Tentukan rentang sudut theta agar bidang menghasilkan elips dengan e &lt;= 0,5 pada kerucut alpha = 25 derajat.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan persamaan aljabar elips di bidang koordinat dan perhitungan sumbu mayor-minor diserahkan ke Bab 7 dan Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani irisan mendatar (Subbab 1.B) menuju irisan sejajar garis pelukis (Subbab 1.D) dan mendasari definisi lokus elips pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar sudut theta (terhadap sumbu kerucut) dengan sudut kemiringan bidang terhadap bidang horizontal (90 - theta), sehingga rumus cos(theta)/cos(alpha) menjadi terbalik.</p>

  </details>

  <details>
  <summary><h3>D. Irisan sejajar garis pelukis</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada kondisi batas kritis ketika bidang pemotong sejajar tepat dengan satu garis pelukis kerucut sehingga melahirkan parabola.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat kesejajaran bidang dengan garis pelukis dan membuktikan kesamaan jarak ke fokus dan direktriks memakai satu bola Dandelin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi kritis theta = alpha sehingga bidang sejajar tepat satu generator kerucut.</li>
    <li>Konstruksi satu bola Dandelin yang menyinggung kerucut pada lingkaran k dan bidang pi di fokus F.</li>
    <li>Direktriks L sebagai garis potong antara bidang pi dan bidang lingkaran singgung k (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parabola lahir ketika bidang pi tidak melalui puncak kerucut dan membentuk sudut theta = alpha terhadap sumbu kerucut, sehingga pi sejajar dengan tepat satu garis pelukis. Eksentrisitasnya tepat e = cos(alpha)/cos(alpha) = 1. Direktriks L adalah garis potong bidang pi dengan bidang yang memuat lingkaran singgung k antara bola Dandelin dan kerucut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sembarang titik P pada parabola: (1) tarik ruas PF pada bidang pi ke titik singgung bola F, (2) tarik ruas PQ sepanjang garis pelukis ke lingkaran k, sehingga PF = PQ (dua garis singgung ke bola yang sama), (3) tarik garis tegak lurus dari P ke direktriks L di titik S. Karena sudut antara bidang pi dan sumbu sama dengan alpha, proyeksi menghasilkan PQ = PS, sehingga PF = PS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kerucut x^2 + y^2 = z^2 (alpha = 45 derajat) dipotong bidang z = x + 2. Vektor normal bidang n = (1, 0, -1) membentuk sudut 45 derajat terhadap sumbu-z dan sejajar generator x = z, y = 0. Substitusi z = x + 2 memberi y^2 = 4x + 4, suatu parabola terbuka ke arah x positif. Latihan: Tunjukkan bahwa bidang z = y - 3 juga memotong kerucut x^2 + y^2 = z^2 membentuk parabola.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk baku parabola pada bidang xy serta perhitungan latus rektum dibahas rinci pada Bab 2 sampai Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peralihan tepat antara kurva tertutup elips (Subbab 1.C) dan kurva terbuka bercabang dua hiperbola (Subbab 1.E).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira parabola muncul saat bidang tegak lurus sumbu atau mengabaikan syarat bahwa bidang tidak boleh melewati titik puncak (0,0,0).</p>

  </details>

  <details>
  <summary><h3>E. Sumbu kerucut dan puncaknya</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada irisan yang memotong kedua selimut kerucut (hiperbola) serta seluruh kasus degenerasi ketika bidang melewati titik puncak kerucut.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan syarat lahirnya hiperbola tak-degenerasi dan tiga bentuk irisan degenerasi yang muncul jika bidang melewati puncak kerucut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat lahirnya hiperbola: 0 &lt;= theta &lt; alpha dengan bidang tidak melewati puncak (memotong kedua selimut).</li>
    <li>Pembuktian |PF_1 - PF_2| konstan memakai dua bola Dandelin di selimut atas dan bawah (Apostol, 1967).</li>
    <li>Tiga kasus degenerasi melalui puncak: titik (theta &gt; alpha), satu garis (theta = alpha), dan dua garis berpotongan (theta &lt; alpha).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika bidang pi membentuk sudut 0 &lt;= theta &lt; alpha terhadap sumbu kerucut dan tidak melalui puncak, pi memotong kedua selimut kerucut membentuk hiperbola dua cabang dengan eksentrisitas e = cos(theta)/cos(alpha) &gt; 1. Apabila pi tepat melalui puncak (0,0,0), terbentuk irisan degenerasi (degenerate conics): titik tunggal, garis rangkap, atau sepasang garis berpotongan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada hiperbola, dua bola Dandelin ditempatkan masing-masing di selimut atas dan selimut bawah, menyinggung pi di F_1 dan F_2 serta kerucut di k_1 dan k_2. Garis pelukis melalui P memotong k_1 di Q_1 dan k_2 di Q_2 melalui puncak V, sehingga |PF_1 - PF_2| = |PQ_1 - PQ_2| = Q_1Q_2 = konstan. Untuk kasus melalui puncak pada x^2 + y^2 = z^2 tan^2(alpha), bidang theta = 0 (misal x = c) pada c = 0 menghasilkan y = +- z tan(alpha) (dua garis berpotongan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kerucut x^2 + y^2 = z^2 (alpha = 45 derajat) dipotong bidang x = 3 (theta = 0 &lt; 45 derajat). Substitusi memberi z^2 - y^2 = 9, suatu hiperbola dengan dua cabang pada z &gt;= 3 dan z &lt;= -3. Jika bidang digeser menjadi x = 0 melewati puncak, diperoleh z^2 - y^2 = 0 atau z = +-y (dua garis berpotongan). Latihan: Tentukan jenis irisan degenerasi dari bidang z = 2x pada kerucut x^2 + y^2 = z^2/3.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan hiperbola standar, asimtot, dan hiperbola sekawan dibahas terpisah pada Bab 12 hingga Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi klasifikasi geometris seluruh irisan kerucut dari Bab 1 dan menjadi rujukan saat membahas diskriminan degenerasi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap bidang vertikal yang melewati puncak tetap menghasilkan hiperbola, padahal ia merosot menjadi sepasang garis lurus yang berpotongan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parabola sebagai tempat kedudukan</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengalihkan sudut pandang dari ruang tiga dimensi ke bidang datar dengan mendefinisikan parabola sebagai tempat kedudukan titik dan menelaah simetri, puncak, latus rektum, serta sifat pantulannya.</p>

  <details>
  <summary><h3>A. Jarak ke fokus sama jarak ke direktriks</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada definisi analitik parabola sebagai himpunan titik berjarak sama terhadap titik fokus dan garis direktriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan syarat jarak PF = d(P, L) dalam bentuk aljabar dan menggunakannya untuk menurunkan persamaan parabola dari fokus dan direktriks sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi tempat kedudukan: himpunan titik P(x, y) dengan PF = d(P, L).</li>
    <li>Rumus jarak titik ke garis lurus Ax + By + C = 0 untuk direktriks miring maupun sejajar sumbu.</li>
    <li>Syarat non-degenerasi bahwa fokus F tidak boleh terletak pada garis direktriks L (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parabola adalah tempat kedudukan semua titik P(x, y) pada bidang yang berjarak sama dari suatu titik tetap F(x_F, y_F) yang disebut fokus (focus) dan suatu garis tetap L: Ax + By + C = 0 yang disebut direktriks (directrix), dengan F not in L.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kesamaan jarak kuadrat untuk menghindari akar: (x - x_F)^2 + (y - y_F)^2 = (Ax + By + C)^2 / (A^2 + B^2). Langkah: (1) verifikasi Ax_F + By_F + C != 0, (2) susun persamaan jarak kuadrat ke F dan ke L, (3) jabarkan dan sederhanakan suku sejenis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan persamaan parabola dengan fokus F(2, 3) dan direktriks y = -1. Persamaan jarak: (x - 2)^2 + (y - 3)^2 = (y + 1)^2, yang disederhanakan menjadi (x - 2)^2 = 8(y - 1). Latihan: Turunkan persamaan parabola dengan fokus F(0, 4) dan direktriks garis miring x + y = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Rumus jarak titik ke garis pada bidang koordinat sudah dipelajari di Buku 10 dan dipakai langsung di sini tanpa pembuktian ulang.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan konstruksi bola Dandelin (Subbab 1.D) ke persamaan bidang koordinat dan menjadi dasar langsung bagi Subbab 2.B serta Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat F not in L; jika F terletak pada L, tempat kedudukan menyusut menjadi garis lurus tegak lurus L melalui F.</p>

  </details>

  <details>
  <summary><h3>B. Sumbu simetri parabola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada garis simetri yang membagi parabola menjadi dua bagian kongruen dan melewati fokus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan persamaan sumbu simetri dari fokus dan direktriks serta membuktikan sifat refleksi pasangan titik pada parabola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu simetri sebagai garis melalui fokus F yang tegak lurus terhadap direktriks L.</li>
    <li>Persamaan sumbu simetri untuk kasus direktriks vertikal, horizontal, maupun miring.</li>
    <li>Uji simetri aljabar terhadap sumbu simetri (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu simetri parabola adalah garis lurus yang melewati fokus F dan tegak lurus terhadap direktriks L. Jika direktriks berbentuk x = c, sumbu simetrinya y = y_F; jika direktriks y = c, sumbu simetrinya x = x_F; jika direktriks Ax + By + C = 0, vektor arah sumbu simetri adalah (A, B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menentukan sumbu simetri: (1) identifikasi vektor normal direktriks n = (A, B), (2) susun garis melalui F(x_F, y_F) dengan gradien B/A (jika A != 0): B(x - x_F) - A(y - y_F) = 0. Titik P' adalah pencerminan P terhadap sumbu ini dan selalu ikut memenuhi persamaan parabola.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui parabola berfokus F(3, -2) dan direktriks 3x - 4y + 5 = 0. Vektor normal direktriks (3, -4), sehingga sumbu simetri melalui (3, -2) bergradien -4/3: 4x + 3y - 6 = 0. Latihan: Tentukan pasangan titik simetris dari titik (6, 4) pada parabola y^2 = 8x - 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan parabola dengan sumbu simetri miring secara aljabar penuh (rotasi sumbu) diserahkan ke Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Bergantung pada definisi fokus-direktriks (Subbab 2.A) dan diperlukan untuk menemukan letak titik puncak pada Subbab 2.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sumbu simetri sejajar dengan direktriks, padahal ia selalu tegak lurus terhadap direktriks.</p>

  </details>

  <details>
  <summary><h3>C. Titik puncak</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan titik puncak (vertex) sebagai titik ekstrem parabola yang terletak di tengah-tengah antara fokus dan direktriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat titik puncak dari fokus dan direktriks serta membuktikan bahwa puncak adalah titik parabola terdekat ke fokus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak V sebagai titik potong parabola dengan sumbu simetrinya.</li>
    <li>Rumus titik tengah antara fokus F dan proyeksi tegak lurusnya F' pada direktriks.</li>
    <li>Interpretasi jarak fokus-puncak |p| sebagai setengah jarak fokus-direktriks (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik puncak (vertex) V adalah titik pada parabola yang memotong sumbu simetri. Karena V berjarak sama ke F dan ke proyeksi tegak lurusnya F' pada direktriks L, maka V = (F + F') / 2 dan jarak VF = VF' = |p|, sedangkan jarak F ke L adalah 2|p|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) proyeksikan F(x_F, y_F) secara tegak lurus ke direktriks L untuk memperoleh F', (2) hitung V = ((x_F + x_{F'})/2, (y_F + y_{F'})/2), (3) hitung |p| = d(F, L)/2 = |Ax_F + By_F + C| / (2 sqrt(A^2 + B^2)). Untuk sembarang titik P pada parabola, PF = d(P, L) &gt;= d(V, L) = |p|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fokus F(5, 2) dan direktriks x = -3. Proyeksi tegak lurus F ke direktriks adalah F'(-3, 2). Puncaknya V = ((5 + (-3))/2, (2+2)/2) = (1, 2) dengan |p| = 4. Latihan: Tentukan puncak dan nilai |p| untuk parabola berfokus F(1, 5) dan direktriks 3x + 4y = 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan bentuk kuadrat sempurna untuk membaca puncak secara langsung dari persamaan aljabar dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan sumbu simetri dari Subbab 2.B dan menjadi titik acuan utama bagi latus rektum (Subbab 2.D) serta bentuk baku Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jarak fokus ke direktriks dengan |p|, padahal jarak fokus ke direktriks adalah 2|p|.</p>

  </details>

  <details>
  <summary><h3>D. Latus rektum</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada tali busur khusus yang melewati fokus dan tegak lurus sumbu simetri sebagai pengukur lebar bukaan parabola.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa panjang latus rektum parabola selalu bernilai 4|p| dan menentukan koordinat kedua titik ujungnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi latus rektum sebagai tali busur melalui fokus yang sejajar direktriks.</li>
    <li>Pembuktian panjang latus rektum = 4|p| langsung dari definisi lokus.</li>
    <li>Kegunaan dua titik ujung latus rektum untuk mengendalikan lebar kurva saat menggambar (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Latus rektum (latus rectum) adalah ruas garis yang menghubungkan dua titik Q_1, Q_2 pada parabola, melewati fokus F, dan tegak lurus terhadap sumbu simetri (sejajar direktriks). Setengah panjangnya disebut semi-latus rektum dan bernilai 2|p|, sehingga panjang totalnya 4|p|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian dari definisi: karena Q_1F sejajar direktriks, jarak Q_1 ke direktriks L sama dengan jarak fokus F ke direktriks L, yaitu 2|p|. Berdasarkan definisi parabola, Q_1F = d(Q_1, L) = 2|p|. Hal yang sama berlaku untuk Q_2F = 2|p|. Karena Q_1, F, Q_2 segaris, panjang Q_1Q_2 = Q_1F + FQ_2 = 4|p|.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada parabola dengan puncak V(0, 0), fokus F(0, 3), dan direktriks y = -3, nilai p = 3. Jarak fokus ke direktriks adalah 6, sehingga kedua ujung latus rektum berjarak 6 satuan di kiri dan kanan fokus: Q_1(-6, 3) dan Q_2(6, 3), dengan panjang total 12 = 4(3). Latihan: Jika panjang latus rektum sebuah parabola horizontal adalah 10 dan puncaknya (0,0), tentukan semua kemungkinan koordinat ujung latus rektumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan latus rektum pada elips (2b^2/a) dan hiperbola dibahas pada bab-bab terkait dan tidak dicampur di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter |p| dari Subbab 2.C dengan lebar bukaan kurva dan dipakai intensif pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap panjang latus rektum adalah 2|p| (tertukar dengan semi-latus rektum) atau menarik tali busurnya melalui puncak alih-alih melalui fokus.</p>

  </details>

  <details>
  <summary><h3>E. Sifat pantulan sinyal</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sifat optik-geometris garis singgung parabola yang memantulkan berkas sejajar sumbu simetri tepat ke titik fokus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat refleksi parabola menggunakan gradien garis singgung dan menghitung titik potong garis singgung pada sumbu simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan garis singgung pada parabola y^2 = 4px di titik (x_0, y_0).</li>
    <li>Pembuktian segitiga sama kaki yang dibentuk fokus, titik singgung, dan perpotongan sumbu simetri (Stewart et al., 2020).</li>
    <li>Kesamaan sudut datang terhadap sumbu simetri dan sudut pantul menuju fokus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sifat pantulan parabola (reflective property) menyatakan bahwa garis singgung di sembarang titik P(x_0, y_0) != V pada parabola membentuk sudut yang sama terhadap ruas fokus PF dan terhadap garis melalui P yang sejajar sumbu simetri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk y^2 = 4px di titik P(x_0, y_0) dengan y_0 != 0, turunan implisit memberi dy/dx = 2p/y_0. Garis singgung memotong sumbu-x di T(-x_0, 0). Jarak TF = x_0 + p (untuk p &gt; 0), sedangkan jarak PF = d(P, direktriks) = x_0 + p. Karena TF = PF, segitiga TPF sama kaki dengan sudut FTP = sudut TPF. Karena sinar datang sejajar sumbu-x, sudut datang sama dengan sudut FTP = sudut TPF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada parabola y^2 = 12x (p = 3, fokus F(3, 0)), titik P(3, 6) terletak pada kurva. Garis singgung di P bergradien m = 6/6 = 1, berpersamaan y - 6 = x - 3, dan memotong sumbu-x di T(-3, 0). Terlihat TF = 3 - (-3) = 6 dan PF = sqrt((3-3)^2 + 6^2) = 6, membuktikan segitiga TPF sama kaki. Latihan: Buktikan sifat yang sama untuk titik P(8, 8) pada parabola y^2 = 8x.</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan rekayasa sifat ini untuk merancang antena piringan dan lampu sorot dibahas lengkap pada Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup fondasi geometris Bab 2 sebelum masuk ke variasi aljabar Bab 3 serta menjadi prinsip fisika-matematika bagi Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinar pantul selalu tegak lurus terhadap permukaan parabola, padahal hukum pemantulan diukur terhadap garis normal (tegak lurus garis singgung).</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Persamaan parabola berpuncak asal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menganalisis persamaan standar parabola yang berpuncak di titik asal (0,0) beserta penentuan parameter p dan arah bukaan.</p>

  <details>
  <summary><h3>A. Bentuk y kuadrat sama empat p x</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan dan sifat persamaan baku parabola horizontal berpuncak di titik asal (0,0).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan y^2 = 4px dari definisi fokus F(p,0) serta direktriks x = -p dan menentukan domain serta rentangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi aljabar dari kesamaan jarak sqrt((x-p)^2 + y^2) = |x+p|.</li>
    <li>Penentuan domain x &gt;= 0 (jika p &gt; 0) atau x &lt;= 0 (jika p &lt; 0) dan rentang y in R.</li>
    <li>Pengaruh koefisien 4p terhadap kelengkungan kurva (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parabola berpuncak di (0,0) dengan sumbu simetri berimpit sumbu-x memiliki persamaan baku y^2 = 4px (p != 0), fokus F(p, 0), dan direktriks x = -p. Karena y^2 &gt;= 0, maka px &gt;= 0 selalu berlaku.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kuadratkan kedua ruas (x - p)^2 + y^2 = (x + p)^2: diperoleh x^2 - 2px + p^2 + y^2 = x^2 + 2px + p^2, sehingga y^2 = 4px. Jika diketahui persamaan ay^2 + bx = 0 (a, b != 0), ubah menjadi y^2 = (-b/a)x lalu samakan 4p = -b/a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah 2y^2 - 24x = 0 ke bentuk baku. Bagi dengan 2 diperoleh y^2 = 12x, sehingga 4p = 12 dan p = 3. Domainnya x &gt;= 0, fokus F(3, 0), dan direktriks x = -3. Latihan: Tentukan bentuk baku, domain, dan fokus dari persamaan 3y^2 + 15x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan parabola yang puncaknya digeser dari (0,0) ke (h,k) dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan terjemahan langsung definisi lokus Subbab 2.A ke koordinat asal dan berpasangan dengan bentuk vertikal pada Subbab 3.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan koefisien x langsung dengan p (misal menganggap p = 12 pada y^2 = 12x), padahal koefisien x adalah 4p.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk x kuadrat sama empat p y</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan dan sifat persamaan baku parabola vertikal berpuncak di titik asal (0,0).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan x^2 = 4py dari fokus F(0,p) serta direktriks y = -p dan membedakannya dari bentuk fungsi kuadrat y = ax^2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi aljabar dari kesamaan jarak ke F(0, p) dan garis y = -p.</li>
    <li>Hubungan koefisien fungsi kuadrat y = ax^2 dengan parameter fokus p = 1/(4a) (Thomas et al., 2018).</li>
    <li>Domain x in R dan rentang y &gt;= 0 (untuk p &gt; 0) atau y &lt;= 0 (untuk p &lt; 0).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parabola berpuncak di (0,0) dengan sumbu simetri berimpit sumbu-y memiliki persamaan baku x^2 = 4py (p != 0), fokus F(0, p), dan direktriks y = -p. Dalam bentuk fungsi kuadrat y = ax^2, berlaku hubungan a = 1/(4p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari sqrt(x^2 + (y - p)^2) = |y + p|, pengkuadratan menghasilkan x^2 + y^2 - 2py + p^2 = y^2 + 2py + p^2, yakni x^2 = 4py. Untuk mengonversi y = ax^2 ke bentuk baku, kalikan kedua ruas dengan 1/a sehingga x^2 = (1/a)y, lalu tetapkan p = 1/(4a).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui fungsi kuadrat y = (1/8)x^2. Kalikan 8 menghasilkan x^2 = 8y, sehingga 4p = 8 atau p = 2. Fokusnya di F(0, 2) dan direktriksnya y = -2. Latihan: Tentukan letak fokus dan direktriks parabola y = -2x^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis turunan, titik belok, atau integral di bawah kurva fungsi kuadrat termasuk materi kalkulus dan tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bentuk horizontal Subbab 3.A dan menjadi bekal menentukan orientasi bukaan pada Subbab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin besar |a| pada y = ax^2 maka semakin besar pula |p|; padahal |p| = 1/(4|a|) berbanding terbalik sehingga parabola yang sempit justru berfokus dekat puncak.</p>

  </details>

  <details>
  <summary><h3>C. Arah bukaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada klasifikasi empat arah bukaan parabola berpuncak asal berdasarkan variabel yang dikuadratkan dan tanda parameter p.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arah bukaan parabola (kanan, kiri, atas, atau bawah) hanya dengan memeriksa variabel kuadrat dan tanda p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel aturan arah bukaan: y^2 = 4px (p&gt;0 kanan, p&lt;0 kiri) dan x^2 = 4py (p&gt;0 atas, p&lt;0 bawah).</li>
    <li>Penentuan orientasi dari posisi relatif fokus terhadap puncak.</li>
    <li>Uji tanda koordinat titik sembarang pada parabola selain puncak (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arah bukaan parabola selalu menuju ke sisi tempat fokus berada relatif terhadap puncak. Pada y^2 = 4px, kurva terbuka ke kanan bila p &gt; 0 dan ke kiri bila p &lt; 0. Pada x^2 = 4py, kurva terbuka ke atas bila p &gt; 0 dan ke bawah bila p &lt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi cepat: (1) isolasi suku kuadrat di ruas kiri dan suku linear di ruas kanan, (2) periksa variabel berpangkat satu (x berarti horizontal, y berarti vertikal), (3) baca tanda koefisien suku linear (positif berarti arah sumbu positif, negatif berarti arah sumbu negatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan arah bukaan 5x^2 + 20y = 0. Isolasi suku kuadrat memberi x^2 = -4y. Variabel linearnya y dan koefisiennya negatif (-4), sehingga 4p = -4 (p = -1 &lt; 0) dan parabola terbuka ke bawah. Latihan: Klasifikasikan arah bukaan dari: (a) 4y^2 + 9x = 0, (b) -2x^2 + 7y = 0, dan (c) y^2 - 0,5x = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Parabola dengan sumbu simetri miring yang membutuhkan rotasi sudut bukan kelipatan 90 derajat dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 3.A dan 3.B menjadi aturan keputusan cepat untuk penentuan nilai p pada Subbab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara sumbu simetri dan arah bukaan—misalnya mengira y^2 = 4px terbuka ke atas karena melihat huruf y.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan nilai p</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan nilai bertanda p dari informasi geometris yang bervariasi seperti satu titik yang dilalui, panjang latus rektum, atau jarak fokus-direktriks.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai bertanda p secara aljabar dari koordinat satu titik yang dilalui parabola maupun dari data fokus dan direktriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi titik (x_0, y_0) ke y^2 = 4px atau x^2 = 4py saat arah sumbu simetri diketahui.</li>
    <li>Menghitung p dari panjang latus rektum yang disertai informasi arah bukaan.</li>
    <li>Kasus dua solusi parabola jika hanya satu titik pada kuadran diketahui tanpa arah sumbu simetri (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter bertanda p (p != 0) menentukan jarak |p| dan arah bukaan parabola. Jika parabola berpuncak di (0,0) melalui (x_0, y_0) != (0,0), maka p = y_0^2 / (4x_0) untuk sumbu simetri sumbu-x (x_0 != 0) dan p = x_0^2 / (4y_0) untuk sumbu simetri sumbu-y (y_0 != 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan sumbu simetri dari pernyataan soal, (2) pilih templat y^2 = 4px atau x^2 = 4py, (3) substitusikan (x_0, y_0) untuk memperoleh p, (4) jika sumbu simetri tidak disebutkan, hitung kedua kemungkinan apabila x_0 != 0 dan y_0 != 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah parabola berpuncak di (0,0), bersumbu simetri sumbu-y, dan melalui titik (-6, -3). Gunakan x^2 = 4py: (-6)^2 = 4p(-3) -&gt; 36 = -12p -&gt; p = -3. Persamaannya x^2 = -12y. Latihan: Tentukan dua persamaan parabola berpuncak (0,0) yang sama-sama melalui titik (4, -8).</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan p untuk puncak di (h, k) != (0,0) dibahas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan parameter p dari Subbab 3.C dan menyiapkan contoh kontras p positif-negatif pada Subbab 3.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil |p| dari panjang latus rektum tetapi lupa memberi tanda negatif saat parabola terbuka ke kiri atau ke bawah.</p>

  </details>

  <details>
  <summary><h3>E. Contoh p positif dan negatif</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perbandingan langsung dua parabola berpuncak asal dengan nilai |p| sama tetapi tanda berlawanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan persamaan, koordinat fokus, direktriks, dan sebaran titik antara kasus p positif dan p negatif secara sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan berpasangan y^2 = 12x (p = 3) dan y^2 = -12x (p = -3).</li>
    <li>Perbandingan berpasangan x^2 = 8y (p = 2) dan x^2 = -8y (p = -2).</li>
    <li>Pemilihan titik bantu simetris untuk memverifikasi pencerminan terhadap sumbu koordinat (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengganti tanda p menjadi -p pada parabola berpuncak (0,0) mencerminkan kurva terhadap sumbu yang tegak lurus sumbu simetrinya: y^2 = 4px dicerminkan terhadap sumbu-y menjadi y^2 = -4px, dan x^2 = 4py dicerminkan terhadap sumbu-x menjadi x^2 = -4py.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membandingkan dua kasus: (1) samakan nilai |p| agar panjang latus rektum 4|p| identik, (2) catat perubahan tanda pada koordinat fokus dan persamaan direktriks, (3) evaluasi dua pasang titik simetris pada jarak |p| dan 4|p| dari puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan x^2 = 8y (p = 2) dan x^2 = -8y (p = -2). Keduanya berpanjang latus rektum 8. Kasus p = 2 memiliki fokus (0,2), direktriks y = -2, dan melalui (+-4, 2). Kasus p = -2 memiliki fokus (0,-2), direktriks y = 2, dan melalui (+-4, -2). Latihan: Buat tabel perbandingan lengkap untuk y^2 = 16x dan y^2 = -16x mencakup fokus, direktriks, dan empat titik bantu.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pergeseran puncak maupun perbandingan dengan elips/hiperbola.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebagai sintesis seluruh bentuk berpuncak asal sebelum masuk ke pendalaman unsur grafis pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pencerminan terhadap sumbu simetri mengubah persamaan; sebenarnya pencerminan terhadap sumbu simetri membiarkan persamaan tak berubah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Unsur fokus direktriks latus rektum</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih keterampilan komputasi dan konstruksi grafis tiga unsur pembentuk parabola—fokus, direktriks, dan latus rektum—secara terpadu.</p>

  <details>
  <summary><h3>A. Menghitung letak fokus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada ekstraksi koordinat fokus secara akurat dari berbagai bentuk aljabar persamaan parabola berpuncak asal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat fokus parabola dari persamaan berbentuk baku maupun persamaan yang masih mengandung pecahan atau koefisien tak tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi persamaan ay^2 + bx = 0 atau ax^2 + by = 0 ke bentuk baku.</li>
    <li>Identifikasi komponen tak-nol fokus pada sumbu-x (p, 0) atau sumbu-y (0, p).</li>
    <li>Verifikasi bahwa jarak puncak ke fokus tepat sama dengan |p| (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada parabola berpuncak asal, fokus F terletak pada sumbu simetri berjarak |p| dari (0,0) ke arah bukaan. Untuk y^2 = kx, F = (k/4, 0); untuk x^2 = ky, F = (0, k/4).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung: (1) pastikan suku kuadrat berkoefisien +1 di ruas kiri, (2) baca koefisien k pada variabel linear di ruas kanan, (3) hitung p = k/4 dengan mempertahankan tanda k, (4) letakkan p pada absis jika variabel kuadrat adalah y, atau pada ordinat jika variabel kuadrat adalah x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan fokus dari 3x^2 - 10y = 0. Bagi 3 menjadi x^2 = (10/3)y, sehingga k = 10/3 dan p = 10/12 = 5/6. Fokusnya F(0, 5/6). Latihan: Hitung koordinat fokus untuk: (a) 4y^2 + 7x = 0, (b) y = -0,25x^2, dan (c) x = (1/12)y^2.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan fokus pada parabola berpuncak (h,k) dibahas khusus pada Subbab 5.C.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam penerapan Bab 3 dan menjadi input langsung bagi penentuan direktriks pada Subbab 4.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi koefisien suku kuadrat terlebih dahulu—misal pada 3x^2 = 12y langsung mengambil 4p = 12 padahal 4p = 4.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan direktriks</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan persamaan garis direktriks dan verifikasi jaraknya terhadap puncak maupun fokus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan garis direktriks yang tepat dari persamaan parabola serta memeriksa ketegaklurusannya terhadap sumbu simetri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan tanda direktriks yang berlawanan dengan tanda p: x = -p atau y = -p.</li>
    <li>Verifikasi jarak direktriks ke puncak (|p|) dan ke fokus (2|p|).</li>
    <li>Rekonstruksi persamaan parabola bila hanya direktriks dan puncak asal yang diberikan (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Direktriks parabola berpuncak asal adalah garis lurus yang berjarak |p| di belakang puncak: x = -p untuk y^2 = 4px dan y = -p untuk x^2 = 4py. Garis ini selalu sejajar dengan latus rektum dan tegak lurus sumbu simetri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan nilai bertanda p dari persamaan baku, (2) pilih variabel yang sama dengan variabel linear pada persamaan parabola, (3) tetapkan nilainya sama dengan -p. Untuk rekonstruksi balik, dari direktriks x = d dengan puncak (0,0) diperoleh p = -d.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui parabola y^2 + 14x = 0 -&gt; y^2 = -14x, sehingga 4p = -14 dan p = -7/2. Direktriksnya adalah x = -(-7/2) = 7/2. Terlihat fokus F(-7/2, 0) berada di kiri puncak, sedangkan direktriks x = 3,5 di kanan puncak. Latihan: Tentukan persamaan parabola berpuncak (0,0) yang memiliki direktriks y = 5/4.</p>

  <h4>Batas Cakupan</h4>
  <p>Direktriks miring untuk parabola berotasi tidak termasuk di sini dan dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi letak fokus (Subbab 4.A) untuk menghitung lebar latus rektum pada Subbab 4.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis x = p alih-alih x = -p sehingga garis direktriks justru melewati titik fokus.</p>

  </details>

  <details>
  <summary><h3>C. Panjang latus rektum</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perhitungan panjang latus rektum dan penentuan koordinat tepat kedua titik ujungnya di bidang koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang latus rektum serta koordinat kedua titik ujungnya dari persamaan baku parabola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus panjang latus rektum L_R = |4p| selalu bernilai positif.</li>
    <li>Koordinat ujung-ujung pada y^2 = 4px adalah (p, 2|p|) dan (p, -2|p|).</li>
    <li>Koordinat ujung-ujung pada x^2 = 4py adalah (-2|p|, p) dan (2|p|, p) (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang latus rektum adalah L_R = 4|p| &gt; 0. Kedua titik ujungnya diperoleh dengan mensubstitusikan koordinat fokus ke dalam persamaan parabola sehingga menghasilkan simpangan +-2|p| dari sumbu simetri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) ambil nilai mutlak koefisien suku linear |4p| sebagai panjang total L_R, (2) hitung semi-latus rektum 2|p|, (3) pada y^2 = 4px, ujung-ujungnya (p, +-2p); pada x^2 = 4py, ujung-ujungnya (+-2p, p), (4) verifikasi bahwa kedua titik ujung memenuhi persamaan parabola.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada parabola 2x^2 = -9y, diperoleh x^2 = -(9/2)y, sehingga 4p = -9/2 dan L_R = 4,5 satuan. Karena p = -9/8, semi-latus rektumnya 2|p| = 9/4 = 2,25. Ujung latus rektumnya adalah (-9/4, -9/8) dan (9/4, -9/8). Verifikasi: 2(-9/4)^2 = 81/8 dan -9(-9/8) = 81/8. Latihan: Tentukan panjang dan ujung latus rektum dari 5y^2 = 20x.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panjang tali busur fokal miring yang tidak tegak lurus sumbu simetri.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan hasil Subbab 4.A dan 4.B menjadi titik-titik kendali grafis untuk Subbab 4.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan panjang latus rektum bernilai negatif ketika p &lt; 0, padahal panjang ruas garis selalu tak negatif.</p>

  </details>

  <details>
  <summary><h3>D. Menggambar ketiga unsur</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemetaan terkoordinasi antara puncak, fokus, garis direktriks, dan ruas latus rektum pada kertas berpetak sebelum kurva digambar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun kerangka koordinat berisi puncak, fokus, garis putus-putus direktriks, dan segmen latus rektum dengan skala proporsional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan skala sumbu-x dan sumbu-y yang seragam (1:1) agar proporsi geometris terjaga.</li>
    <li>Penandaan simbolik: titik penuh untuk puncak dan fokus, garis putus-putus untuk direktriks dan sumbu simetri.</li>
    <li>Pemeriksaan geometris kotak bantu berukuran 4|p| x |p| (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerangka tiga unsur terdiri atas: titik puncak V(0,0), titik fokus F, garis direktriks L, serta segmen latus rektum Q_1Q_2 berpanjang 4|p| yang berpusat di F. Dalam skala 1:1, jarak V ke F sama dengan jarak V ke L (|p|), dan jarak F ke tiap ujung latus rektum tepat dua kalinya (2|p|).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar kerangka: (1) tentukan rentang sumbu minimal [-3|p|, 3|p|] pada kedua sumbu, (2) plot V(0,0) dan F, (3) gambar garis direktriks tegak lurus sumbu simetri pada jarak |p| di sisi berlawanan, (4) tarik segmen tegak lurus sumbu simetri melalui F sejauh 2|p| ke kedua sisi untuk memperoleh Q_1 dan Q_2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y^2 = 8x (p = 2), siapkan bidang [-4, 6] x [-6, 6]. Plot V(0,0) dan F(2,0); gambar garis vertikal putus-putus x = -2 sebagai direktriks; tandai Q_1(2, 4) dan Q_2(2, -4) sebagai ujung latus rektum. Perhatikan bahwa jarak Q_1 ke garis x = -2 adalah 2 - (-2) = 4, tepat sama dengan Q_1F = 4. Latihan: Susun kerangka tiga unsur untuk x^2 = -16y pada rentang [-10, 10] x [-8, 6].</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada penyiapan kerangka unsur dan skala; penarikan kurva parabola mulus dilakukan pada Subbab 4.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tahap persiapan grafis dari hitungan Subbab 4.A–4.C menuju sketsa utuh pada Subbab 4.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai skala sumbu-x dan sumbu-y yang berbeda sehingga parabola tampak terlalu pipih atau terlalu lebar dan sifat jarak Q_1F = d(Q_1, L) tidak terlihat secara visual.</p>

  </details>

  <details>
  <summary><h3>E. Menggambar parabola dengan fokus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyempurnaan sketsa kurva parabola menggunakan kerangka unsur fokus, direktriks, dan latus rektum beserta titik bantu tambahan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar kurva parabola yang mulus dan akurat melalui puncak, ujung latus rektum, serta minimal dua titik bantu simetris di luar latus rektum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penarikan lengkungan mulus di sekitar puncak (bukan sudut lancip huruf V).</li>
    <li>Penambahan titik bantu pada jarak 4|p| dari puncak agar ekor kurva akurat.</li>
    <li>Uji visual definisi lokus: membandingkan jarak penggaris dari titik kurva ke fokus dan ke direktriks (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sketsa parabola lengkap dibangun dengan menghubungkan puncak V, kedua ujung latus rektum Q_1, Q_2, dan sepasang titik bantu jauh R_1, R_2 (misal pada absis 4p untuk y^2 = 4px yang memberi ordinat +-4p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa: (1) gunakan kerangka dari Subbab 4.D, (2) hitung sepasang titik bantu tambahan pada koordinat kelipatan p yang menghasilkan bilangan bulat (pada y^2 = 4px pilih x = 4p sehingga y = +-4p), (3) hubungkan R_1 -&gt; Q_1 -&gt; V -&gt; Q_2 -&gt; R_2 dengan lengkungan kontinu yang menyinggung sumbu tegak lurus di V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan y^2 = 8x (p = 2) dari Subbab 4.D, pilih x = 4p = 8 sehingga y = +-sqrt(64) = +-8, menghasilkan titik bantu R_1(8, 8) dan R_2(8, -8). Gambar kurva mulus dari (8, -8) melewati (2, -4), menyinggung sumbu-y di (0,0), lalu melewati (2, 4) dan (8, 8). Latihan: Lengkapi sketsa x^2 = -16y dengan titik bantu pada y = -16.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggambaran parabola yang puncaknya bukan di titik asal dilanjutkan pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelesaikan siklus grafis Bab 4 dan menjadi bekal visual sebelum translasi puncak di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar puncak parabola sebagai sudut lancip atau menggambar cabang parabola seolah-olah mendekati garis lurus asimtot seperti pada hiperbola.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parabola berpuncak sembarang</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas persamaan parabola ke puncak sembarang V(h, k) melalui translasi sumbu koordinat dan teknik melengkapkan kuadrat.</p>

  <details>
  <summary><h3>A. Pergeseran puncak</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada mekanisme translasi koordinat dari puncak (0,0) menuju puncak sembarang V(h,k).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan aturan translasi (x', y') = (x - h, y - k) dan menerapkannya pada pergeseran titik serta garis pada parabola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi koordinat translasi: x' = x - h dan y' = y - k.</li>
    <li>Invariansi bentuk, nilai p, dan panjang latus rektum di bawah translasi murni.</li>
    <li>Pergeseran seluruh unsur: puncak, fokus, direktriks, dan sumbu simetri (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Translasi bidang sebesar vektor (h, k) memetakan setiap titik (x', y') pada sistem koordinat lokal berpuncak di (0,0) ke titik (x, y) = (x' + h, y' + k) pada sistem koordinat utama berpuncak di V(h, k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur translasi: (1) tetapkan sistem lokal berpusat di V(h,k) dengan x' = x - h dan y' = y - k, (2) substitusikan ke persamaan asal y'^2 = 4px' atau x'^2 = 4py', (3) tambahkan h ke semua absis unsur dan tambahkan k ke semua ordinat unsur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Parabola y'^2 = 8x' digeser sehingga puncaknya berpindah dari (0,0) ke V(4, -3). Substitusi x' = x - 4 dan y' = y + 3 menghasilkan (y + 3)^2 = 8(x - 4). Fokus bergeser dari (2,0) menjadi (2+4, 0-3) = (6, -3), dan direktriks bergeser dari x' = -2 menjadi x = 2. Latihan: Tentukan hasil translasi x'^2 = -12y' jika puncaknya digeser ke V(-5, 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi rotasi sumbu koordinat tidak dibahas di sini dan menjadi pokok Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan persamaan berpuncak asal (Bab 3–4) dengan bentuk kuadrat tergeser pada Subbab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat menggeser persamaan kurva—menulis (x + h) alih-alih (x - h) untuk pergeseran ke kanan sejauh h &gt; 0.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk kurung kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penyusunan bentuk standar kurung kuadrat dari persamaan umum kuadrat satu variabel yang terurai.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan parabola terurai Ax^2 + Dx + Ey + F = 0 atau Cy^2 + Dx + Ey + F = 0 menjadi bentuk kurung kuadrat melalui melengkapkan kuadrat sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar tergeser: (y - k)^2 = 4p(x - h) dan (x - h)^2 = 4p(y - k).</li>
    <li>Algoritma melengkapkan kuadrat sempurna (completing the square) ketika koefisien suku kuadrat bukan 1.</li>
    <li>Ekstraksi puncak V(h, k) dan parameter 4p dari hasil pemfaktoran (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan standar parabola berpuncak V(h, k) berbentuk (y - k)^2 = 4p(x - h) (sumbu simetri y = k) atau (x - h)^2 = 4p(y - k) (sumbu simetri x = h), dengan p != 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi dari bentuk umum (misal Ax^2 + Dx + Ey + F = 0 dengan A, E != 0): (1) bagi seluruh persamaan dengan A agar koefisien x^2 menjadi 1, (2) pindahkan suku y dan konstanta ke ruas kanan, (3) tambahkan (D/(2A))^2 ke kedua ruas, (4) faktorkan ruas kiri menjadi (x - h)^2 dan keluarkan faktor koefisien y di ruas kanan sehingga berbentuk 4p(y - k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah 2y^2 - 12y - 16x + 50 = 0 ke bentuk kurung kuadrat. Bagi 2: y^2 - 6y = 8x - 25. Tambah (-6/2)^2 = 9 ke kedua ruas: (y - 3)^2 = 8x - 16 = 8(x - 2). Jadi V(2, 3), 4p = 8 (p = 2), dan terbuka ke kanan. Latihan: Ubah 3x^2 + 12x + 24y - 12 = 0 ke bentuk standar dan tentukan puncaknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan kuadrat dua variabel yang memiliki suku xy atau dua suku kuadrat dibahas pada Bab 15 dan Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan hasil translasi Subbab 5.A dan menjadi dasar penentuan fokus baru pada Subbab 5.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan kuadrat setengah koefisien hanya di ruas kiri tanpa menambahkannya di ruas kanan, atau lupa memfaktorkan koefisien suku linear sehingga salah membaca h atau k.</p>

  </details>

  <details>
  <summary><h3>C. Menentukan fokus baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan koordinat fokus, persamaan direktriks, sumbu simetri, dan ujung latus rektum setelah puncak bergeser ke V(h,k).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fokus baru, direktriks, dan ujung latus rektum untuk parabola berpuncak sembarang tanpa tertukar sumbu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus unsur untuk (y - k)^2 = 4p(x - h): fokus F(h + p, k), direktriks x = h - p, sumbu simetri y = k.</li>
    <li>Rumus unsur untuk (x - h)^2 = 4p(y - k): fokus F(h, k + p), direktriks y = k - p, sumbu simetri x = h.</li>
    <li>Koordinat ujung latus rektum tergeser (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada parabola berpuncak V(h, k), fokus F berada sejauh p (bertanda) dari V sepanjang sumbu simetri: F(h + p, k) untuk parabola horizontal dan F(h, k + p) untuk parabola vertikal. Direktriks berada di x = h - p (horizontal) atau y = k - p (vertikal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) baca (h, k) dan p dengan cermat dari bentuk standar, (2) tambahkan p pada h jika variabel kuadrat adalah y, atau pada k jika variabel kuadrat adalah x, (3) kurangkan p pada komponen yang sama untuk direktriks, (4) tambahkan +-2|p| pada komponen pasangannya untuk memperoleh ujung latus rektum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (x + 1)^2 = -20(y - 4), puncak V(-1, 4) dan 4p = -20 -&gt; p = -5. Sumbu simetri x = -1. Fokus baru F(-1, 4 + (-5)) = (-1, -1); direktriks y = 4 - (-5) = 9; ujung latus rektum (-1 +- 10, -1) yaitu (-11, -1) dan (9, -1). Latihan: Tentukan fokus, direktriks, dan ujung latus rektum dari (y - 5)^2 = 10(x + 3).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penentuan persamaan parabola dari tiga titik sembarang dengan sistem persamaan linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan bentuk kurung kuadrat Subbab 5.B dan digunakan langsung dalam studi kasus kuadran pada Subbab 5.D dan 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan p ke koordinat yang salah—misal menambah p ke k alih-alih ke h pada parabola horizontal (y - k)^2 = 4p(x - h).</p>

  </details>

  <details>
  <summary><h3>D. Contoh puncak di kuadran dua</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus lengkap parabola dengan puncak di kuadran II (h &lt; 0, k &gt; 0) dan terbuka ke kanan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan seluruh analisis aljabar dan sketsa parabola berpuncak di kuadran II dari persamaan terurai hingga titik potong sumbu koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis persamaan terurai dengan puncak V(-2, 3) di kuadran II.</li>
    <li>Penentuan titik potong kurva dengan sumbu-x dan sumbu-y untuk memperhalus grafik.</li>
    <li>Verifikasi bahwa seluruh titik pada kurva berjarak sama ke fokus dan direktriks (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadran II didefinisikan oleh x &lt; 0 dan y &gt; 0, sehingga puncak V(h, k) memenuhi h &lt; 0 dan k &gt; 0. Titik potong sumbu-y diperoleh saat x = 0 dan titik potong sumbu-x saat y = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis lengkap: (1) ubah persamaan ke bentuk standar, (2) pastikan h &lt; 0 dan k &gt; 0, (3) hitung F, direktriks, dan ujung latus rektum, (4) cari titik potong sumbu-x (y = 0) dan sumbu-y (x = 0) jika ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis y^2 - 6y - 16x - 23 = 0. Melengkapkan kuadrat memberi (y - 3)^2 = 16(x + 2). Puncak V(-2, 3) berada di kuadran II; p = 4, fokus F(2, 3), direktriks x = -6, ujung latus rektum (2, 11) dan (2, -5). Saat y = 0, 9 = 16(x+2) -&gt; x = -23/16; saat x = 0, (y-3)^2 = 32 -&gt; y = 3 +- 4*sqrt(2). Latihan: Lakukan analisis serupa untuk (x + 4)^2 = 8(y - 1).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji kasus puncak di kuadran II tanpa variasi rotasi sumbu.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan prosedur Subbab 5.B dan 5.C serta berpasangan dengan kasus pergeseran ke bawah pada Subbab 5.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan kedua akar (+-) ketika mencari titik potong sumbu-y dari (y - 3)^2 = 32, sehingga kehilangan satu cabang kurva.</p>

  </details>

  <details>
  <summary><h3>E. Contoh puncak bergeser ke bawah</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus lengkap parabola dengan puncak bergeser ke bawah sumbu-x (k &lt; 0) dan terbuka ke bawah atau ke atas.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis parabola vertikal yang puncaknya di bawah sumbu-x (k &lt; 0), menentukan apakah kurva memotong sumbu-x, serta menggambarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis persamaan x^2 - 6x + 12y + 33 = 0 dengan puncak V(3, -2).</li>
    <li>Kriteria perpotongan sumbu-x berdasarkan tanda k dan tanda p.</li>
    <li>Konstruksi grafik terverifikasi dengan ujung latus rektum dan sumbu simetri (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parabola vertikal (x - h)^2 = 4p(y - k) berpuncak di bawah sumbu-x memiliki k &lt; 0. Kurva memotong sumbu-x di dua titik jika dan hanya jika p &gt; 0 (terbuka ke atas); bila p &lt; 0 (terbuka ke bawah), seluruh kurva berada di bawah sumbu-x dan tidak pernah memotongnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) lengkapi kuadrat pada x, (2) periksa tanda k dan tanda p, (3) jika p dan k berlawanan tanda, selesaikan (x - h)^2 = -4pk untuk titik potong sumbu-x; jika bertanda sama, nyatakan tidak ada titik potong sumbu-x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan x^2 - 6x + 12y + 33 = 0 -&gt; (x - 3)^2 = -12(y + 2). Puncak V(3, -2) berada di kuadran IV (bergeser 2 satuan ke bawah), dengan p = -3 &lt; 0. Karena k &lt; 0 dan p &lt; 0, parabola tidak memotong sumbu-x. Fokusnya F(3, -5), direktriks y = 1, dan ujung latus rektum (-3, -5) serta (9, -5). Latihan: Ulangi analisis untuk x^2 - 6x - 12y - 15 = 0 dan tentukan kedua titik potong sumbu-x-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi kuadrat atau aplikasi fisika parabola, yang disiapkan untuk Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan memantapkan analisis parabola tergeser sebelum masuk ke penerapan antena dan reflektor pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan mencari titik potong sumbu-x dengan rumus abc lalu bingung menghadapi diskriminan negatif, padahal orientasi bukaan sudah langsung menunjukkan kurva tidak menyentuh sumbu-x.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Penerapan parabola pada antena</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan geometri fokus-direktriks dan sifat pantulan parabola ke dalam perancangan teknik antena parabola, reflektor lampu sorot, dan lampu depan.</p>

  <details>
  <summary><h3>A. Penampang piringan antena</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemodelan penampang dua dimensi piringan antena parabola dari dimensi fisik diameter bukaan dan kedalaman piringan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan penampang parabola dari diameter D dan kedalaman d piringan antena serta menghitung parameter p.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penempatan puncak di (0,0) dan sumbu simetri sepanjang sumbu-y (x^2 = 4py).</li>
    <li>Titik tepi piringan pada (+-D/2, d) dan penurunan rumus p = D^2 / (16d).</li>
    <li>Sensitivitas kedalaman piringan terhadap nilai p dalam satuan sentimeter atau meter (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penampang melintang piringan antena parabola berdiameter bukaan D dan kedalaman d dimodelkan oleh x^2 = 4py pada domain -D/2 &lt;= x &lt;= D/2, dengan titik puncak di (0,0) dan tepi piringan di (+-D/2, d). Substitusi tepi menghasilkan (D/2)^2 = 4pd, sehingga p = D^2 / (16d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemodelan: (1) samakan satuan D dan d (misal ke meter atau cm), (2) pasang koordinat puncak di dasar piringan (0,0), (3) hitung p = D^2 / (16d), (4) tuliskan persamaan penampang x^2 = (D^2 / (4d)) y untuk |x| &lt;= D/2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah antena parabola berdiameter D = 2,4 m dan kedalaman d = 0,45 m. Maka p = (2,4)^2 / (16 * 0,45) = 5,76 / 7,2 = 0,8 m. Persamaan penampangnya adalah x^2 = 3,2y untuk -1,2 &lt;= x &lt;= 1,2. Latihan: Jika antena komunikasi berdiameter 3,6 m dirancang memiliki persamaan penampang x^2 = 5,4y, berapakah kedalaman piringannya?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis struktur mekanik, beban angin, serta pola radiasi gelombang elektromagnetik tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan persamaan Bab 3 pada geometri perangkat nyata dan menghasilkan nilai p yang dipakai untuk menentukan posisi penerima di Subbab 6.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan diameter penuh D ke dalam x alih-alih jari-jari D/2, sehingga nilai p yang dihasilkan menjadi empat kali lebih besar dari semestinya.</p>

  </details>

  <details>
  <summary><h3>B. Letak fokus penerima</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan posisi fisik perangkat penerima (feed horn / LNB) pada titik fokus parabola serta evaluasi rasio f/D.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ketinggian fokus penerima di atas dasar piringan dan membedakan piringan dalam (prime-focus) dengan piringan dangkal melalui rasio f/D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Koordinat feed horn di (0, p) di atas dasar piringan.</li>
    <li>Rasio fokus terhadap diameter f/D = D / (16d) sebagai parameter desain antena.</li>
    <li>Perbandingan letak fokus di dalam vs di luar bidang bukaan (p &lt; d vs p &gt; d) (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penerima sinyal (feed horn) ditempatkan tepat di titik fokus F(0, p) pada sumbu simetri piringan. Rasio f/D = p/D = D/(16d) menentukan apakah titik fokus berada di dalam kedalaman piringan (p &lt; d) atau di depan bidang bukaan piringan (p &gt; d).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung p = D^2 / (16d), (2) bandingkan p dengan d: jika p &lt; d maka fokus berada di dalam cekungan piringan; jika p &gt; d maka penyangga LNB menonjol keluar sejauh p - d di depan bidang tepi, (3) hitung rasio f/D = p/D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan antena D = 2,4 m dan d = 0,45 m dari Subbab 6.A, diperoleh p = 0,8 m. Karena p = 0,8 m &gt; d = 0,45 m, penerima berada 0,8 m di atas dasar piringan (0,35 m di depan bidang tepi) dengan rasio f/D = 0,8 / 2,4 = 1/3 approx 0,333. Latihan: Tentukan kedalaman d agar fokus tepat sejajar dengan bidang tepi bukaan (p = d) untuk antena berdiameter 1,8 m.</p>

  <h4>Batas Cakupan</h4>
  <p>Antena parabola offset (potongan asimetris dari paraboloida) hanya disinggung sebagai catatan dan tidak dihitung di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan model penampang Subbab 6.A dan menjelaskan alasan fisis peletakan penerima melalui lintasan sinyal pada Subbab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur posisi feed horn dari bidang bukaan tepi alih-alih dari titik puncak (dasar piringan), sehingga penerima meleset sejauh d dari fokus sebenarnya.</p>

  </details>

  <details>
  <summary><h3>C. Sinyal datang sejajar sumbu</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pembuktian aljabar bahwa panjang total lintasan sinyal dari bidang gelombang datar ke fokus adalah sama di setiap titik pantul piringan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang lintasan gelombang dari bidang acuan datang ke titik pantul lalu ke fokus, dan membuktikan kesamaan fasa (isochronism).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan muka gelombang datar y = y_0 (dengan y_0 &gt; p) tegak lurus sumbu simetri.</li>
    <li>Pembuktian panjang lintasan total L(x) = (y_0 - y) + d(P, F) = y_0 + p konstan.</li>
    <li>Implikasi kesamaan waktu tempuh agar sinyal tiba sefasa di fokus (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gelombang yang datang sejajar sumbu-y dari bidang acuan horizontal y = y_0 menempuh jarak (y_0 - y) ke titik pantul P(x, y) pada x^2 = 4py, lalu memantul menempuh jarak PF ke fokus F(0, p). Berdasarkan definisi direktriks y = -p, berlaku PF = y + p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kedua segmen lintasan: L(x) = (y_0 - y) + PF = (y_0 - y) + (y + p) = y_0 + p. Karena y_0 + p tidak bergantung pada x, setiap berkas sinar yang datang sejajar sumbu menempuh jarak persis sama dan tiba secara bersamaan (sefasa) di penerima.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada antena x^2 = 3,2y (p = 0,8 m), gelombang datar melewati bidang acuan y_0 = 2,0 m. Sinar pusat (x = 0, y = 0) menempuh (2,0 - 0) + 0,8 = 2,8 m. Sinar tepi (x = 1,2, y = 0,45) menempuh (2,0 - 0,45) + sqrt(1,2^2 + (0,45 - 0,8)^2) = 1,55 + sqrt(1,44 + 0,1225) = 1,55 + 1,25 = 2,8 m. Latihan: Verifikasi kesamaan panjang lintasan untuk x = 0,8 m pada antena yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Efek difraksi tepi dan panjang gelombang radio tertentu tidak dihitung dalam model geometri sinar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan sifat pantulan Subbab 2.E dengan koordinat fokus Subbab 6.B, dan menjadi prinsip kebalikan bagi lampu sorot pada Subbab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung panjang lintasan pantul hanya dengan komponen vertikal |p - y| tanpa memakai jarak Euclidean sqrt(x^2 + (y - p)^2).</p>

  </details>

  <details>
  <summary><h3>D. Contoh lampu sorot</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada prinsip kebalikan (pemancaran) pada reflektor lampu sorot: sumber cahaya titik di fokus dipantulkan menjadi berkas sejajar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi reflektor lampu sorot (kedalaman atau diameter) agar sumber cahaya terletak tepat di fokus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip reversibilitas lintasan cahaya dari fokus F ke permukaan parabola.</li>
    <li>Perhitungan kedalaman reflektor d = D^2 / (16p) dari diameter dan posisi bohlam.</li>
    <li>Pengaruh pergeseran bohlam keluar dari fokus terhadap penyebaran atau penyempitan berkas (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lampu sorot parabolik (searchlight), sumber cahaya ditempatkan di fokus F(0, p) pada reflektor x^2 = 4py. Sinar yang dipancarkan ke dinding reflektor memantul keluar sejajar sumbu simetri sehingga intensitas cahaya tidak cepat menyebar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain: (1) tetapkan jarak dudukan bohlam p dari dasar reflektor dan diameter bukaan D, (2) hitung kedalaman reflektor minimum d = D^2 / (16p) jika bukaan ingin rata, atau hitung D = 4*sqrt(pd) jika kedalaman dibatasi, (3) verifikasi bahwa seluruh sinar menuju dinding berpantul sejajar sumbu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reflektor lampu sorot berdiameter D = 40 cm dirancang dengan bohlam berada pada jarak p = 5 cm dari dasar cermin. Maka kedalaman reflektornya d = 40^2 / (16 * 5) = 1600 / 80 = 20 cm. Persamaan profilnya x^2 = 20y dengan fokus di (0, 5) cm. Latihan: Sebuah lampu sorot memiliki kedalaman 12 cm dan diameter bukaan 36 cm; di mana filamen lampu harus dipasang?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran fisik filamen non-titik (finite source aberration) atau intensitas fotometrik dalam lumen.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip reversibilitas lintasan dari Subbab 6.C dan dilanjutkan ke studi kasus desain kompak pada Subbab 6.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semakin dalam reflektor untuk diameter yang sama maka posisi fokus semakin jauh dari dasar, padahal p = D^2/(16d) berbanding terbalik dengan kedalaman d.</p>

  </details>

  <details>
  <summary><h3>E. Contoh parabola pada lampu depan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus perancangan reflektor lampu depan kendaraan berdiameter kecil dengan batasan ruang kap mesin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang persamaan reflektor lampu depan dari batas kedalaman dan jarak fokus serta memverifikasi sudut tangkap sinar dari filamen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan profil parabola horizontal y^2 = 4px untuk reflektor lampu depan.</li>
    <li>Penghitungan diameter bukaan dari batas kedalaman d dan jarak fokus p.</li>
    <li>Evaluasi cakupan sudut pantul sinar yang mengenai permukaan reflektor (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reflektor lampu depan sering dimodelkan secara horizontal dengan y^2 = 4px (0 &lt;= x &lt;= d), puncak di (0,0), fokus bohlam di F(p, 0), dan jari-jari bukaan r = D/2 = 2*sqrt(pd). Kedalaman x = p tepat memotong reflektor pada posisi fokus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan batas kedalaman d dan posisi soket bohlam p dari puncak, (2) hitung jari-jari bukaan r = 2*sqrt(pd) dan diameter D = 2r, (3) hitung sudut tangkap setengah bukaan dari F ke tepi (d, r) menggunakan tan(phi) = r / (d - p) bila d &gt; p.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lampu depan berdiameter D = 18 cm (r = 9 cm) memiliki bohlam berjarak p = 4,5 cm dari dasar reflektor. Dari r^2 = 4pd diperoleh 81 = 4(4,5)d -&gt; d = 81 / 18 = 4,5 cm. Di sini d = p, sehingga bohlam tepat sejajar bidang kaca depan dan sinar yang mengenai tepi (4,5, 9) dipantulkan horizontal ke depan. Latihan: Jika kedalaman reflektor diperbesar menjadi d = 6 cm dengan p = 4,5 cm tetap, berapakah diameter bukaan barunya?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan reflektor majemuk (multi-facet) atau lensa Fresnel pada lampu modern berada di luar cakupan irisan kerucut murni.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian materi parabola (Bab 2–6) dan memberi pijakan aplikasi reflektor sebelum beralih ke reflektor elips serta desain terpadu di Bab 7 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa dalam orientasi horizontal y^2 = 4px, jari-jari bukaan adalah ordinat y dan kedalaman reflektor adalah absis x.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Elips dan dua titik fokus</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun pengertian elips sebagai tempat kedudukan titik pada bidang datar dengan jumlah jarak konstan ke dua fokus, serta mengenalkan unsur sumbu mayor, sumbu minor, puncak, dan kelonjongannya.</p>

  <details>
  <summary><h3>A. Jumlah jarak ke dua fokus tetap</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada definisi tempat kedudukan elips dan syarat eksistensi agar kurva tidak merosot menjadi ruas garis atau himpunan kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan definisi lokus elips PF_1 + PF_2 = 2a dan menguji syarat ketaksamaan segitiga 2a &gt; d(F_1, F_2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi elips: himpunan titik P sehingga jumlah jarak ke F_1 dan F_2 bernilai konstan 2a.</li>
    <li>Syarat ketaksamaan segitiga: 2a &gt; 2c = d(F_1, F_2) agar kurva berbentuk oval terbuka-dalam.</li>
    <li>Kasus batas 2a = 2c (ruas garis F_1F_2) dan 2a &lt; 2c (himpunan kosong) (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elips adalah tempat kedudukan semua titik P(x, y) pada bidang yang memenuhi d(P, F_1) + d(P, F_2) = 2a, di mana F_1 dan F_2 adalah dua titik fokus tetap berjarak 2c &gt;= 0 dan 2a &gt; 2c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji lokus: (1) hitung jarak antar-fokus 2c = sqrt((x_2 - x_1)^2 + (y_2 - y_1)^2), (2) periksa apakah konstanta jumlah jarak k = 2a memenuhi k &gt; 2c, (3) jika k &gt; 2c, susun persamaan sqrt((x-x_1)^2+(y-y_1)^2) + sqrt((x-x_2)^2+(y-y_2)^2) = 2a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan fokus F_1(-3, 0) dan F_2(3, 0) (jarak 2c = 6) dengan jumlah jarak konstan 2a = 10. Karena 10 &gt; 6, lokus membentuk elips. Titik P(3, 16/5) memenuhi PF_1 = sqrt(6^2 + 3,2^2) = 6,8 dan PF_2 = 3,2, jumlahnya tepat 10. Latihan: Apa bentuk tempat kedudukan titik jika F_1(-4, 0), F_2(4, 0), dan PF_1 + PF_2 = 8?</p>

  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan bentuk akar menjadi persamaan baku kuadrat di titik asal dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan hasil dua bola Dandelin (Subbab 1.C) ke bidang datar dan menjadi dasar seluruh unsur elips pada Subbab 7.B–7.E (Abramson et al., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa syarat 2a &gt; 2c sehingga mengira PF_1 + PF_2 = 6 dengan jarak fokus 8 masih membentuk elips.</p>

  </details>

  <details>
  <summary><h3>B. Sumbu mayor dan minor</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada dua sumbu simetri ortogonal elips yang menentukan ukuran terpanjang dan terpendeknya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sumbu mayor (panjang 2a) dan sumbu minor (panjang 2b) serta menemukan titik potong keduanya sebagai pusat elips.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu mayor sebagai ruas garis terpanjang melalui kedua fokus dan pusat elips.</li>
    <li>Sumbu minor sebagai ruas garis tegak lurus sumbu mayor melalui pusat elips.</li>
    <li>Pusat elips sebagai titik tengah F_1F_2 sekaligus titik potong kedua sumbu simetri (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu mayor (major axis) adalah tali busur terpanjang elips yang memuat kedua fokus F_1, F_2 dan memiliki panjang 2a. Sumbu minor (minor axis) adalah tali busur yang tegak lurus sumbu mayor di titik pusat C (titik tengah F_1F_2) dan memiliki panjang 2b (0 &lt; b &lt;= a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penentuan dari definisi: (1) tentukan garis penghubung F_1 dan F_2 sebagai garis sumbu mayor, (2) tentukan pusat C = (F_1 + F_2)/2, (3) tentukan garis tegak lurus di C sebagai sumbu minor, (4) gunakan b = sqrt(a^2 - c^2) untuk memperoleh setengah panjang sumbu minor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips dengan fokus F_1(-4, 1) dan F_2(4, 1) serta 2a = 10 memiliki pusat C(0, 1), jarak fokus-pusat c = 4, semi-mayor a = 5, dan semi-minor b = sqrt(25 - 16) = 3. Jadi panjang sumbu mayor 10 (sepanjang garis y = 1) dan panjang sumbu minor 6 (sepanjang garis x = 0). Latihan: Tentukan koordinat ujung sumbu minor jika F_1(0, -5), F_2(0, 5), dan 2a = 26.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan numerik sumbu mayor-minor langsung dari persamaan aljabar dibahas pada Bab 8 dan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas definisi lokus Subbab 7.A dan menentukan koordinat puncak elips pada Subbab 7.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sumbu mayor selalu sejajar sumbu-x tanpa memeriksa letak kedua fokus.</p>

  </details>

  <details>
  <summary><h3>C. Titik puncak elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada keempat titik potong elips dengan sumbu mayor dan sumbu minor beserta jarak ekstremnya terhadap fokus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan koordinat puncak mayor dan ko-puncak minor serta membuktikan jarak terdekat dan terjauh dari fokus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak mayor V_1, V_2 berjarak a dari pusat pada garis sumbu mayor.</li>
    <li>Ko-puncak (co-vertices) B_1, B_2 berjarak b dari pusat pada garis sumbu minor.</li>
    <li>Jarak ekstrem dari fokus ke titik elips: minimum a - c dan maksimum a + c (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik puncak (vertices) elips V_1, V_2 adalah dua titik potong kurva dengan sumbu mayor (berjarak a dari pusat C). Ko-puncak B_1, B_2 adalah dua titik potong dengan sumbu minor (berjarak b dari pusat C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sumbu mayor horizontal berpusat di C(0,0): puncak V(+-a, 0) dan ko-puncak B(0, +-b). Jarak fokus F_2(c, 0) ke V_2(a, 0) adalah a - c (jarak terdekat), sedangkan jarak F_2(c, 0) ke V_1(-a, 0) adalah a + c (jarak terjauh). Jarak ko-puncak B_1(0, b) ke masing-masing fokus tepat sama dengan a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada elips dengan a = 13, c = 5, dan pusat (0,0) pada sumbu-x, diperoleh b = 12. Puncaknya V_1(-13, 0) dan V_2(13, 0); ko-puncaknya B_1(0, 12) dan B_2(0, -12). Jarak terdekat titik elips ke F_2(5, 0) adalah 13 - 5 = 8, dan terjauh 13 + 5 = 18. Latihan: Buktikan bahwa jarak B_1(0, 12) ke F_1(-5, 0) dan F_2(5, 0) masing-masing sama dengan a = 13.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat ekstrem ini diaplikasikan ke jarak perihelion dan aphelion benda langit pada Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan titik-titik ujung dari sumbu Subbab 7.B dan menjadi dasar penilaian kelonjongan pada Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jarak puncak ke fokus terdekat dengan c, padahal jarak puncak ke fokus terdekat adalah a - c.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk lonjong</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemahaman kualitatif dan kuantitatif tentang bagaimana jarak antar-fokus 2c relatif terhadap 2a mengatur kelonjongan elips.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi perubahan kelonjongan elips ketika jarak antar-fokus diperbesar atau diperkecil dengan panjang sumbu mayor tetap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh rasio c/a terhadap rasio sumbu b/a = sqrt(1 - (c/a)^2).</li>
    <li>Perbandingan tiga konfigurasi dengan 2a tetap tetapi c berbeda (c = 0, c = 0,6a, c = 0,9a).</li>
    <li>Batas kelonjongan menuju lingkaran vs menuju segmen garis (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelonjongan elips ditentukan oleh perbandingan c/a (atau b/a). Dengan panjang sumbu mayor 2a tetap, memperbesar jarak antar-fokus 2c akan memperkecil sumbu minor 2b = 2*sqrt(a^2 - c^2) sehingga elips tampak semakin pipih (lonjong).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) tetapkan a konstan, (2) hitung rasio aspek b/a = sqrt(a^2 - c^2)/a untuk setiap nilai c, (3) semakin kecil rasio b/a, semakin lonjong elips; saat c = 0 diperoleh b/a = 1 (lingkaran).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk tali berpanjang tetap 2a = 20 (a = 10): jika kedua paku fokus berjarak 2c = 0 (berimpit), b = 10 (lingkaran berjari-jari 10); jika 2c = 12 (c = 6), b = 8 (rasio b/a = 0,80); jika 2c = 19,6 (c = 9,8), b = sqrt(100 - 96,04) = 1,99 (rasio b/a = 0,199, sangat lonjong). Latihan: Hitung nilai c agar sumbu minor elips tepat setengah panjang sumbu mayornya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran formal kelonjongan melalui indeks eksentrisitas e dibahas khusus pada Subbab 9.C dan 9.D.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter a, b, c dari Subbab 7.B–7.C secara intuitif sebelum masuk ke contoh numerik Subbab 7.E dan persamaan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memperbesar c dengan b tetap membuat elips makin bulat; sebenarnya jika b tetap dan c membesar, a ikut membesar sehingga elips tetap makin lonjong.</p>

  </details>

  <details>
  <summary><h3>E. Titik pada elips dan jumlah jarak</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada verifikasi aljabar-numerik sifat PF_1 + PF_2 = 2a pada berbagai titik kuadran dan konstruksi mekanis tali-pin.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak individual PF_1 dan PF_2 untuk titik sembarang pada elips serta menyusun titik-titik melalui konstruksi tali.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi jarak Euclidean PF_1 dan PF_2 untuk titik di kuadran I–IV.</li>
    <li>Metode gambar tali-dan-dua-paku (pins-and-string) dengan panjang tali total 2a + 2c.</li>
    <li>Uji keanggotaan titik terhadap elips menggunakan jumlah jarak ke fokus (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap titik P(x, y) pada elips memenuhi PF_1 + PF_2 = 2a. Dalam konstruksi fisik memakai benang tertutup berlingkar di sekeliling dua paku di F_1 dan F_2, panjang benang tertutup totalnya adalah 2a + 2c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji titik P(x_0, y_0): (1) hitung d_1 = sqrt((x_0 - x_1)^2 + (y_0 - y_1)^2), (2) hitung d_2 = sqrt((x_0 - x_2)^2 + (y_0 - y_2)^2), (3) bandingkan d_1 + d_2 dengan 2a: jika sama maka P pada elips; jika &lt; 2a maka di dalam; jika &gt; 2a maka di luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips berfokus F_1(-4, 0) dan F_2(4, 0) dengan 2a = 10 memiliki titik P(3, 2,4). Hitung d_1 = sqrt((3+4)^2 + 2,4^2) = sqrt(49 + 5,76) = sqrt(54,76) = 7,4 dan d_2 = sqrt((3-4)^2 + 2,4^2) = sqrt(1 + 5,76) = sqrt(6,76) = 2,6. Jumlahnya d_1 + d_2 = 7,4 + 2,6 = 10 = 2a, terbukti P pada elips. Latihan: Tentukan apakah titik Q(2, 3) berada di dalam, pada, atau di luar elips yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kedudukan titik secara langsung memakai substitusi ke persamaan kuadrat dibahas pada Bab 8.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan verifikasi numerik sebelum menurunkan persamaan baku elips pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan akar terlalu dini saat menjumlahkan d_1 + d_2 sehingga keliru menyimpulkan titik di luar atau di dalam elips.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Persamaan elips berpusat asal</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan persamaan standar elips yang berpusat di titik asal (0,0) untuk orientasi horizontal dan vertikal, serta membuktikan relasi a^2 = b^2 + c^2.</p>

  <details>
  <summary><h3>A. Bentuk x kuadrat per a kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan persamaan baku elips horizontal berpusat di (0,0) dengan fokus pada sumbu-x.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan x^2/a^2 + y^2/b^2 = 1 dari definisi jarak dua fokus F_1(-c, 0) dan F_2(c, 0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi satu bentuk akar dan pengkuadratan bertahap dua kali.</li>
    <li>Substitusi b^2 = a^2 - c^2 untuk menyederhanakan persamaan.</li>
    <li>Penentuan domain [-a, a] dan rentang [-b, b] pada elips horizontal (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elips berpusat di (0,0) dengan sumbu mayor pada sumbu-x dan a &gt; b &gt; 0 memenuhi persamaan baku x^2/a^2 + y^2/b^2 = 1, fokus (+-c, 0) dengan c = sqrt(a^2 - b^2), puncak (+-a, 0), dan ko-puncak (0, +-b).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah derivasi: (1) tulis sqrt((x+c)^2 + y^2) = 2a - sqrt((x-c)^2 + y^2), (2) kuadratkan dan sederhanakan hingga a*sqrt((x-c)^2 + y^2) = a^2 - cx, (3) kuadratkan lagi menjadi (a^2 - c^2)x^2 + a^2 y^2 = a^2(a^2 - c^2), (4) substitusi b^2 = a^2 - c^2 lalu bagi dengan a^2 b^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turunkan persamaan elips berpusat (0,0) dengan fokus (+-3, 0) dan puncak (+-5, 0). Diperoleh c = 3 dan a = 5, sehingga b^2 = 25 - 9 = 16 (b = 4). Persamaan bakunya x^2/25 + y^2/16 = 1. Latihan: Ubah 4x^2 + 9y^2 = 144 ke bentuk baku dan tentukan domain serta rentangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan elips dengan sumbu mayor pada sumbu-y dibahas pada Subbab 8.B dan pusat bergeser pada Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mengubah definisi Bab 7 menjadi bentuk aljabar dan berpasangan langsung dengan elips vertikal pada Subbab 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi persamaan secara parsial saat menormalisasi ruas kanan ke 1 (misal pada 4x^2 + 9y^2 = 36 lupa membagi salah satu suku).</p>

  </details>

  <details>
  <summary><h3>B. Bentuk y kuadrat per b kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada persamaan baku elips vertikal x^2/b^2 + y^2/a^2 = 1 (sering ditulis dengan penyebut b^2 di bawah x^2 dan a^2 di bawah y^2 dengan a &gt; b) saat fokus terletak di sumbu-y.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali elips berorientasi vertikal dari penyebut terbesar di bawah y^2 dan menentukan koordinat fokus serta puncaknya pada sumbu-y.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi penamaan: a selalu semi-mayor dan b selalu semi-minor (a &gt; b &gt; 0).</li>
    <li>Persamaan x^2/b^2 + y^2/a^2 = 1 dengan fokus (0, +-c) dan puncak (0, +-a).</li>
    <li>Pembedaan cepat antara orientasi horizontal dan vertikal (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila fokus elips terletak pada sumbu-y di F(0, +-c) dengan sumbu mayor vertikal sepanjang 2a dan sumbu minor horizontal sepanjang 2b (a &gt; b &gt; 0), persamaannya adalah x^2/b^2 + y^2/a^2 = 1 (atau ditulis x^2/b^2 + y^2/a^2 = 1 dengan penyebut terbesar berada di bawah y^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi: (1) pastikan ruas kanan bernilai +1 dan kedua suku di ruas kiri bertanda +, (2) bandingkan dua penyebut: nilai yang lebih besar adalah a^2, yang lebih kecil adalah b^2, (3) jika penyebut terbesar berada di bawah y^2, sumbu mayor vertikal dengan puncak (0, +-a) dan fokus (0, +-c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 25x^2 + 4y^2 = 100, bagi 100 menghasilkan x^2/4 + y^2/25 = 1. Penyebut terbesar 25 ada di bawah y^2, sehingga elips vertikal dengan a = 5, b = 2, dan c = sqrt(25 - 4) = sqrt(21). Puncaknya (0, +-5), ko-puncak (+-2, 0), dan fokus (0, +-sqrt(21)). Latihan: Tentukan persamaan baku elips berpusat (0,0) dengan fokus (0, +-6) dan panjang sumbu minor 16.</p>

  <h4>Batas Cakupan</h4>
  <p>Catatan: beberapa buku memakai konvensi x^2/a^2 + y^2/b^2 = 1 dengan membiarkan b &gt; a; di buku ini a selalu &gt;= b agar konsisten dengan rumus eksentrisitas.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi bentuk horizontal Subbab 8.A dan menyiapkan analisis relasi a, b, c pada Subbab 8.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap penyebut di bawah x^2 selalu a^2 meskipun nilainya lebih kecil daripada penyebut di bawah y^2, sehingga menghasilkan c^2 bernilai negatif.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan a b dan c</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada identitas Pythagoras elips a^2 = b^2 + c^2 beserta perbedaan krusialnya dengan relasi hiperbola, dan kaitannya dengan latus rektum elips.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hubungan a^2 = b^2 + c^2 secara geometris serta menggunakannya untuk mencari salah satu parameter yang belum diketahui.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian a^2 = b^2 + c^2 dari segitiga siku-siku C-F_2-B_1.</li>
    <li>Perbedaan a sebagai sisi miring pada elips versus c sebagai sisi miring pada hiperbola.</li>
    <li>Panjang latus rektum elips 2b^2/a yang diturunkan dari persamaan baku (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap elips dengan semi-mayor a, semi-minor b, dan jarak pusat-fokus c berlaku a^2 = b^2 + c^2 (jadi a &gt; c dan a &gt; b). Tali busur fokal tegak lurus sumbu mayor (latus rektum elips) memiliki panjang L_R = 2b^2 / a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian: titik ko-puncak B_1(0, b) berjarak sama ke F_1(-c, 0) dan F_2(c, 0). Karena BF_1 + BF_2 = 2a, maka BF_2 = a. Pada segitiga siku-siku O-F_2-B_1 (siku-siku di O), sisi miringnya adalah a dengan kaki b dan c, sehingga a^2 = b^2 + c^2. Substitusi x = c ke x^2/a^2 + y^2/b^2 = 1 memberi y^2 = b^2(1 - c^2/a^2) = b^4/a^2, sehingga panjang latus rektum 2|y| = 2b^2/a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah elips berpusat (0,0) memiliki fokus (+-4, 0) dan panjang latus rektum 18/5. Dari 2b^2/a = 18/5 diperoleh b^2 = 9a/5. Substitusi ke a^2 - b^2 = c^2 = 16 memberi a^2 - (9/5)a - 16 = 0 -&gt; 5a^2 - 9a - 80 = 0 -&gt; (5a + 16)(a - 5) = 0 -&gt; a = 5 dan b = 3. Latihan: Tentukan panjang latus rektum elips x^2/49 + y^2/24 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Relasi c^2 = a^2 + b^2 untuk hiperbola dibahas terpisah pada Bab 12 dan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan aljabar antara Subbab 8.A–8.B dan teknik menggambar elips pada Subbab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan c^2 = a^2 + b^2 pada elips (tertukar dengan rumus hiperbola) sehingga c &gt; a dan fokus keluar dari elips.</p>

  </details>

  <details>
  <summary><h3>D. Menggambar elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada prosedur terstruktur menggambar elips berpusat asal menggunakan empat titik ekstrem, persegi panjang pembatas, fokus, dan ujung latus rektum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar elips secara akurat dan simetris dengan memanfaatkan kotak bantu 2a x 2b serta empat titik ujung latus rektum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstruksi persegi panjang pembatas (bounding box) berukuran 2a x 2b.</li>
    <li>Penempatan empat titik singgung puncak dan ko-puncak serta empat titik ujung latus rektum.</li>
    <li>Penarikan kurva oval mulus tanpa sudut lancip di ujung sumbu mayor (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik elips berpusat (0,0) dibatasi oleh persegi panjang [-a, a] x [-b, b] (horizontal) atau [-b, b] x [-a, a] (vertikal), menyinggung keempat sisi persegi panjang tersebut di puncak dan ko-puncak, serta melewati ujung latus rektum (+-c, +-b^2/a) atau (+-b^2/a, +-c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur menggambar: (1) tentukan orientasi dan nilai a, b, c, (2) gambar persegi panjang pembatas putus-putus, (3) tandai dua puncak, dua ko-puncak, dua fokus, dan empat ujung latus rektum, (4) hubungkan titik-titik kurva dengan lengkungan oval mulus yang tegak lurus sumbu di keempat titik puncak/ko-puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menggambar x^2/36 + y^2/16 = 1, diperoleh a = 6, b = 4, c = sqrt(20) approx 4,47, dan b^2/a = 16/6 approx 2,67. Gambar kotak [-6, 6] x [-4, 4]; tandai (+-6, 0), (0, +-4), fokus (+-4,47, 0), dan ujung latus rektum (+-4,47, +-2,67); lalu tarik kurva oval mulus. Latihan: Sketsa grafik x^2/9 + y^2/25 = 1 lengkap dengan kotak bantu dan keempat ujung latus rektumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Penggambaran elips dengan pusat bergeser (h, k) != (0,0) dilakukan pada Subbab 10.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan relasi Subbab 8.C secara visual dan disintesis lewat perbandingan dua kasus pada Subbab 8.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar ujung elips di (+-a, 0) berbentuk lancip seperti mata atau belah ketupat karena tidak memperhitungkan lengkungan menuju ujung latus rektum.</p>

  </details>

  <details>
  <summary><h3>E. Contoh a lebih besar dari b</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi perbandingan dua persamaan yang koefisiennya bertukar tempat untuk menegaskan peran penyebut terbesar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan seluruh unsur geometris antara elips horizontal 9x^2 + 25y^2 = 225 dan elips vertikal 25x^2 + 9y^2 = 225.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi kedua persamaan ke bentuk baku dengan membagi 225.</li>
    <li>Perbandingan letak puncak, ko-puncak, fokus, dan arah latus rektum.</li>
    <li>Verifikasi bahwa kedua elips kongruen namun terotasi 90 derajat satu sama lain (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua elips dengan pasangan penyebut {a^2, b^2} yang bertukar posisi (x^2/a^2 + y^2/b^2 = 1 dan x^2/b^2 + y^2/a^2 = 1, a &gt; b) memiliki nilai a, b, c, panjang latus rektum, dan luas pi*a*b yang identik, tetapi seluruh koordinat puncak dan fokusnya bertukar antara (x, y) dan (y, x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) tuliskan kedua persamaan dalam bentuk baku, (2) daftar nilai a, b, c bersama, (3) susun tabel dua kolom berisi puncak, ko-puncak, fokus, dan ujung latus rektum untuk masing-masing kurva.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan 9x^2 + 25y^2 = 225 (yakni x^2/25 + y^2/9 = 1) dan 25x^2 + 9y^2 = 225 (yakni x^2/9 + y^2/25 = 1). Keduanya memiliki a = 5, b = 3, c = 4, latus rektum 18/5 = 3,6. Elips pertama berpuncak (+-5, 0) dan berfokus (+-4, 0); elips kedua berpuncak (0, +-5) dan berfokus (0, +-4). Latihan: Tentukan titik-titik potong kedua elips tersebut secara aljabar dan jelaskan simetrinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan luas elips pi*a*b lewat integral tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 sebelum membahas indeks eksentrisitas secara formal pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien yang lebih besar (25 pada 25x^2 + 9y^2 = 225) menunjukkan sumbu mayor berada pada sumbu-x, padahal setelah dibagi 225 penyebut 25 berada di bawah y^2.</p>

  </details>

  <details>
  <summary><h3>F. Garis singgung elips berpusat asal</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan persamaan garis singgung di suatu titik pada elips berpusat (0,0) dan syarat gradiennya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan rumus bagi adil (x_0 x)/a^2 + (y_0 y)/b^2 = 1 untuk garis singgung elips di titik (x_0, y_0).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan implisit 2x/a^2 + 2y(dy/dx)/b^2 = 0 menghasilkan gradien m = -(b^2 x_0)/(a^2 y_0).</li>
    <li>Persamaan garis singgung di (x_0, y_0) pada elips: (x_0 x)/a^2 + (y_0 y)/b^2 = 1 (Thomas et al., 2018).</li>
    <li>Garis singgung bergradien m: y = mx +- sqrt(a^2 m^2 + b^2).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Garis singgung pada elips x^2/a^2 + y^2/b^2 = 1 di titik singgung (x_0, y_0) memenuhi (x_0 x)/a^2 + (y_0 y)/b^2 = 1. Jika diketahui gradien m, terdapat dua garis singgung sejajar berpersamaan y = mx +- sqrt(a^2 m^2 + b^2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan (x_0, y_0) memenuhi persamaan elips sebelum memakai rumus bagi adil, (2) substitusikan (x_0, y_0) ke (x_0 x)/a^2 + (y_0 y)/b^2 = 1, (3) untuk gradien m yang diketahui, hitung konstanta c_g = +-sqrt(a^2 m^2 + b^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan garis singgung pada x^2/25 + y^2/16 = 1 di titik (3, 16/5). Uji titik: 9/25 + (256/25)/16 = 9/25 + 16/25 = 1 (sah). Rumus bagi adil: 3x/25 + (16/5)y/16 = 1 -&gt; 3x/25 + y/5 = 1 -&gt; 3x + 5y = 25. Latihan: Tentukan dua garis singgung bergradien m = 2 pada elips x^2/9 + y^2/16 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Garis singgung dari titik di luar elips dan pembuktian sifat optik elips dibahas ringkas pada aplikasi Subbab 18.C.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis Bab 8 dengan sifat diferensial lokal dan memberi alat verifikasi kemiringan kurva.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan sembarang titik (x_0, y_0) ke rumus bagi adil tanpa mengecek apakah titik tersebut benar-benar terletak pada elips.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sumbu mayor minor dan eksentrisitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami pengukuran dimensi utama elips serta memperkenalkan eksentrisitas e sebagai ukuran baku kerampingan kurva elips.</p>

  <details>
  <summary><h3>A. Panjang sumbu mayor</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada ekstraksi panjang sumbu mayor 2a dari persamaan tak-baku, pecahan, maupun dari data jarak fokus dan titik kurva.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang sumbu mayor 2a secara tepat dari berbagai bentuk persamaan elips berpusat asal maupun data jarak ekstrem.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Normalisasi bentuk px^2 + qy^2 = r (p, q, r &gt; 0) untuk menemukan a = max(sqrt(r/p), sqrt(r/q)).</li>
    <li>Penentuan 2a dari jumlah jarak aphelion dan perihelion (r_min + r_max = 2a).</li>
    <li>Makna 2a sebagai jarak terjauh antara dua titik pada elips (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang sumbu mayor adalah 2a = 2 * max(sqrt(r/p), sqrt(r/q)) untuk elips px^2 + qy^2 = r (p, q, r &gt; 0). Apabila diketahui jarak terdekat r_min dan jarak terjauh r_max dari satu fokus ke kurva, maka 2a = r_min + r_max.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi seluruh persamaan dengan konstanta r di ruas kanan, (2) nyatakan koefisien menjadi pembagi di penyebut: x^2/(r/p) + y^2/(r/q) = 1, (3) ambil nilai maksimum di antara r/p dan r/q sebagai a^2, (4) hitung 2a = 2*sqrt(a^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui elips 3x^2 + 5y^2 = 45. Bagi 45: x^2/15 + y^2/9 = 1. Karena 15 &gt; 9, maka a^2 = 15, a = sqrt(15), dan panjang sumbu mayornya 2*sqrt(15) approx 7,746 satuan. Latihan: Sebuah lintasan elips memiliki jarak terdekat ke fokus 1,2 satuan dan jarak terjauh 4,8 satuan; hitunglah panjang sumbu mayornya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panjang keliling elips yang memerlukan integral eliptik lengkap jenis kedua.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam pengukuran sumbu dari Bab 8 dan berpasangan dengan panjang sumbu minor pada Subbab 9.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil a = r/p tanpa menarik akar kuadrat, atau lupa mengalikan 2 saat ditanya panjang sumbu mayor (bukan semi-mayor).</p>

  </details>

  <details>
  <summary><h3>B. Panjang sumbu minor</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perhitungan panjang sumbu minor 2b dan perannya dalam menentukan lebar maksimum tegak lurus sumbu mayor serta latus rektum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang sumbu minor 2b dari persamaan elips maupun dari kombinasi nilai a dan c atau eksentrisitas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi b = min(sqrt(r/p), sqrt(r/q)) dari px^2 + qy^2 = r.</li>
    <li>Penentuan b dari semi-mayor a dan eksentrisitas e: b = a*sqrt(1 - e^2).</li>
    <li>Perbandingan antara panjang sumbu minor 2b dan panjang latus rektum 2b^2/a (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang sumbu minor adalah 2b = 2 * min(sqrt(r/p), sqrt(r/q)) pada px^2 + qy^2 = r (p, q, r &gt; 0). Bila diketahui semi-mayor a dan eksentrisitas e, berlaku b = a * sqrt(1 - e^2). Karena 0 &lt; b &lt; a, selalu berlaku 2b^2/a &lt; 2b &lt; 2a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan b^2 sebagai penyebut terkecil dari bentuk baku, (2) hitung 2b = 2*sqrt(b^2), (3) jika b tidak diketahui langsung tetapi e dan a diketahui, hitung b = a*sqrt(1 - e^2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips memiliki panjang sumbu mayor 2a = 20 (a = 10) dan eksentrisitas e = 0,6. Maka b = 10 * sqrt(1 - 0,36) = 10 * 0,8 = 8, sehingga panjang sumbu minor 2b = 16. Panjang latus rektumnya 2(64)/10 = 12,8 &lt; 16 &lt; 20. Latihan: Hitung panjang sumbu minor dari elips 16x^2 + 7y^2 = 112.</p>

  <h4>Batas Cakupan</h4>
  <p>Kasus batas b = a (lingkaran) tidak dianggap elips lonjong sejati dan sudah dibahas pada Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.A dan bersama-sama menjadi pembilang dan penyebut rasio eksentrisitas pada Subbab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap panjang sumbu minor sama dengan panjang latus rektum, padahal latus rektum melalui fokus selalu lebih pendek daripada sumbu minor melalui pusat.</p>

  </details>

  <details>
  <summary><h3>C. Nilai eksentrisitas</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada definisi matematis eksentrisitas elips e = c/a, rentang nilainya 0 &lt;= e &lt; 1, serta rekonstruksi persamaan dari nilai e.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai eksentrisitas e dari persamaan elips dan menyusun persamaan elips bila diketahui e beserta satu unsur ukuran lainnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi eksentrisitas elips: e = c/a = sqrt(a^2 - b^2)/a = sqrt(1 - (b/a)^2).</li>
    <li>Rentang nilai eksentrisitas elips: 0 &lt; e &lt; 1 (dengan e = 0 untuk lingkaran).</li>
    <li>Rekonstruksi b^2 = a^2(1 - e^2) dari eksentrisitas dan fokus atau puncak (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eksentrisitas (eccentricity) elips adalah rasio tak bersatuan e = c/a = sqrt(1 - b^2/a^2), dengan 0 &lt; e &lt; 1 untuk elips non-lingkaran dan e = 0 untuk lingkaran. Semakin dekat e ke 0, semakin bulat elips; semakin dekat e ke 1, semakin pipih elips.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung e: (1) cari a^2 (penyebut terbesar) dan b^2 (penyebut terkecil), (2) hitung c = sqrt(a^2 - b^2), (3) hitung e = c/a. Untuk menyusun persamaan dari e dan fokus (+-c, 0): hitung a = c/e lalu b^2 = a^2 - c^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan persamaan elips berpusat (0,0) dengan fokus (0, +-6) dan eksentrisitas e = 3/5. Diperoleh c = 6, sehingga a = c/e = 6 / (3/5) = 10. Lalu b^2 = 10^2 - 6^2 = 64. Karena fokus di sumbu-y, persamaannya x^2/64 + y^2/100 = 1. Latihan: Hitung eksentrisitas elips 9x^2 + 16y^2 = 144.</p>

  <h4>Batas Cakupan</h4>
  <p>Eksentrisitas parabola (e = 1) dan hiperbola (e &gt; 1) dibahas pada bab-bab terkait serta dipersatukan di Bab 16–17.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan gagasan kelonjongan Subbab 7.D menggunakan dimensi Subbab 9.A–9.B dan ditafsirkan secara geometris pada Subbab 9.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik rumus menjadi e = a/c yang menghasilkan nilai &gt; 1 (yang sebenarnya milik hiperbola).</p>

  </details>

  <details>
  <summary><h3>D. Tafsir kerampingan elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada interpretasi geometris hubungan antara nilai eksentrisitas e, rasio aspek b/a, dan rasio jarak aphelion-perihelion (1+e)/(1-e).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan dampak perubahan nilai e terhadap perbandingan sumbu b/a dan ketidaksimetrian jarak fokus ke kedua puncak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan non-linear b/a = sqrt(1 - e^2): mengapa e = 0,5 masih tampak cukup bulat (b/a = 0,866).</li>
    <li>Rasio jarak terjauh terhadap terdekat dari fokus: r_max / r_min = (1 + e)/(1 - e).</li>
    <li>Tabel spektrum kerampingan untuk e = 0,1; 0,5; 0,8; 0,95 (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerampingan elips tidak berubah secara linear terhadap e, melainkan mengikuti b/a = sqrt(1 - e^2). Sementara itu, pergeseran fokus dari pusat tumbuh linear sebesar c/a = e, sehingga rasio jarak fokus ke dua puncak menjadi r_max/r_min = (a+c)/(a-c) = (1+e)/(1-e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tafsir: (1) hitung rasio aspek b/a = sqrt(1 - e^2) untuk menilai bentuk oval keseluruhan, (2) hitung (1+e)/(1-e) untuk menilai seberapa jauh fokus bergeser dari pusat, (3) bedakan elips tampak bulat namun berfokus bergeser (misal e = 0,5 memberi b/a approx 86,6% tetapi r_max = 3 r_min).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan e = 0,2 dan e = 0,8. Pada e = 0,2, b/a = sqrt(0,96) approx 0,980 (hampir lingkaran), tetapi r_max/r_min = 1,2/0,8 = 1,5. Pada e = 0,8, b/a = sqrt(0,36) = 0,60 (jelas lonjong), dan r_max/r_min = 1,8/0,2 = 9. Latihan: Tentukan nilai e tepat agar rasio jarak fokus r_max/r_min = 4, lalu hitung rasio aspek b/a-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks kelonjongan lain di luar eksentrisitas dan rasio sumbu b/a.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi makna fisik dan visual pada angka e dari Subbab 9.C dan menjadi dasar langsung analisis elips hampir bulat pada Subbab 9.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira e = 0,5 berarti sumbu minor hanya setengah panjang sumbu mayor (b/a = 0,5), padahal saat e = 0,5 rasio b/a masih 0,866.</p>

  </details>

  <details>
  <summary><h3>E. Elips yang hampir bulat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada karakteristik unik elips bereksentrisitas kecil (0 &lt; e &lt;= 0,2), termasuk pendekatan deret untuk b/a dan sensitivitas letak fokus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis elips hampir bulat seperti x^2/100 + y^2/99 = 1 dan menjelaskan mengapa kurva yang tampak seperti lingkaran tetap memiliki fokus terpisah cukup jauh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis elips x^2/100 + y^2/99 = 1 dengan a = 10, b = sqrt(99) approx 9,95, c = 1, e = 0,1.</li>
    <li>Aproksimasi b/a approx 1 - e^2/2 untuk e kecil.</li>
    <li>Pengamatan bahwa jarak antar-fokus 2c = 2e*a tetap signifikan secara orde-1 meski b hampir sama dengan a (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elips hampir bulat memiliki e &lt;&lt; 1 sehingga b/a = sqrt(1 - e^2) approx 1 - e^2/2 mendekati 1 hingga orde kuadratik e^2, sedangkan jarak antar-fokus 2c = 2ea hanya mengecil secara linear dalam e.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis e kecil: (1) hitung selisih a^2 - b^2 dengan tepat (hindari pembulatan dini b yang menghilangkan c^2), (2) hitung c = sqrt(a^2 - b^2) dan e = c/a, (3) bandingkan selisih relatif sumbu (a - b)/a approx e^2/2 dengan rasio jarak fokus c/a = e.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada x^2/100 + y^2/99 = 1, sumbu semi-mayor a = 10 dan semi-minor b = sqrt(99) approx 9,9499 (selisih hanya 0,5% dari a). Namun c = sqrt(100 - 99) = 1 dan e = 0,1, sehingga kedua fokus terpisah 2c = 2 satuan (10% dari diameter 20). Latihan: Hitung a, b, c, dan e untuk elips x^2/2500 + y^2/2491 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan numerik di sini hanya untuk tafsir orde besaran; perhitungan orbit Bumi dibahas rinci pada Subbab 11.E.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan menyiapkan intuisi penting untuk membaca lintasan orbit planet yang nyaris bulat pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan b = sqrt(99) menjadi 10 sebelum menghitung c, sehingga mendapat c = 0 dan keliru menyimpulkan kurva sebagai lingkaran sejati.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Elips yang pusatnya bergeser</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas persamaan baku elips ke pusat sembarang C(h, k) melalui translasi sumbu, teknik melengkapkan kuadrat dua variabel, dan verifikasi grafis.</p>

  <details>
  <summary><h3>A. Menggeser pusat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada translasi sistem koordinat dari (0,0) ke pusat baru C(h, k) sambil mempertahankan orientasi sumbu mayor dan ukuran elips.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan substitusi x' = x - h dan y' = y - k untuk memindahkan elips berpusat asal ke pusat C(h, k).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran seluruh unsur elips oleh vektor translasi (h, k).</li>
    <li>Invariansi parameter a, b, c, eksentrisitas e, dan panjang latus rektum di bawah translasi.</li>
    <li>Persamaan sumbu simetri baru: x = h dan y = k (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika elips berpusat asal ditranslasikan sebesar (h, k), pusat berpindah ke C(h, k), kedua sumbu simetrinya menjadi garis x = h dan y = k, sedangkan nilai a, b, c, dan e tidak berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur translasi: (1) tentukan pusat baru C(h, k), (2) ganti x dengan (x - h) dan y dengan (y - k) pada persamaan asal, (3) geser koordinat setiap puncak, ko-puncak, dan fokus dengan menambahkan (h, k).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Elips x'^2/25 + y'^2/9 = 1 digeser ke pusat C(4, -1). Persamaan barunya (x - 4)^2/25 + (y + 1)^2/9 = 1. Puncak bergeser dari (+-5, 0) menjadi (-1, -1) dan (9, -1); fokus bergeser dari (+-4, 0) menjadi (0, -1) dan (8, -1). Latihan: Tuliskan persamaan elips berpusat (-2, 5) dengan panjang sumbu mayor vertikal 14 dan sumbu minor 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Rotasi sumbu miring tidak dibahas dalam bab ini dan diserahkan ke Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep translasi dari Bab 5 ke kurva elips Bab 8 dan mendasari bentuk baku tergeser pada Subbab 10.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeser pusat ke C(h, k) tetapi lupa menggeser persamaan garis sumbu simetri dari x = 0, y = 0 menjadi x = h, y = k.</p>

  </details>

  <details>
  <summary><h3>B. Menuliskan persamaan baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada konversi persamaan elips umum Ax^2 + Cy^2 + Dx + Ey + F = 0 (dengan AC &gt; 0, A != C) ke bentuk baku tergeser.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan elips terurai menjadi bentuk standar (x-h)^2/a^2 + (y-k)^2/b^2 = 1 atau pasangannya serta menguji kasus degenerasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk standar elips tergeser horizontal dan vertikal.</li>
    <li>Melengkapkan kuadrat sempurna untuk x dan y secara bersamaan dengan faktorisasi koefisien A dan C.</li>
    <li>Uji konstanta ruas kanan K: K &gt; 0 (elips), K = 0 (titik tunggal), K &lt; 0 (himpunan kosong) (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Ax^2 + Cy^2 + Dx + Ey + F = 0 (A, C bertanda sama, A != C) setelah melengkapkan kuadrat menjadi A(x - h)^2 + C(y - k)^2 = K. Jika K bertanda sama dengan A dan C, pembagian oleh K menghasilkan bentuk baku elips; jika K = 0, hasilnya titik tunggal (h, k); jika K berlawanan tanda dengan A, hasilnya himpunan kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi: (1) kelompokkan suku-x dan suku-y, pindahkan F ke ruas kanan, (2) faktorkan A dari suku-x dan C dari suku-y, (3) lengkapi kuadrat dalam masing-masing kurung, (4) tambahkan A*(D/(2A))^2 + C*(E/(2C))^2 ke ruas kanan sehingga menjadi K, (5) bagi kedua ruas dengan K bila K != 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah 9x^2 + 4y^2 - 18x + 16y - 11 = 0. Kelompokkan: 9(x^2 - 2x) + 4(y^2 + 4y) = 11 -&gt; 9(x - 1)^2 + 4(y + 2)^2 = 11 + 9(1) + 4(4) = 36. Bagi 36: (x - 1)^2/4 + (y + 2)^2/9 = 1. Pusatnya (1, -2), vertikal dengan a = 3, b = 2. Latihan: Identifikasi apakah 2x^2 + 5y^2 - 8x + 30y + 53 = 0 membentuk elips, titik, atau himpunan kosong.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan dengan A = C (lingkaran) tidak dibahas karena sudah menjadi materi Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan teknik aljabar dari translasi Subbab 10.A dan menyediakan (h, k, a, b) untuk Subbab 10.C (Stewart et al., 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan konstanta pelengkap kuadrat dengan faktor luar A dan C saat menambahkannya ke ruas kanan (misal menambah +4 alih-alih +4*4 = +16).</p>

  </details>

  <details>
  <summary><h3>C. Menentukan fokus baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perhitungan koordinat fokus, puncak, ko-puncak, dan ujung latus rektum untuk elips berpusat C(h, k).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat seluruh titik kunci elips tergeser secara sistematis sesuai orientasi sumbu mayornya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Elips horizontal: fokus (h +- c, k), puncak (h +- a, k), ko-puncak (h, k +- b).</li>
    <li>Elips vertikal: fokus (h, k +- c), puncak (h, k +- a), ko-puncak (h +- b, k).</li>
    <li>Koordinat ujung latus rektum tergeser (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada elips berpusat C(h, k) dengan semi-mayor a, semi-minor b, dan c = sqrt(a^2 - b^2), penggeseran +-c dilakukan pada absis h jika sumbu mayor horizontal, atau pada ordinat k jika sumbu mayor vertikal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan (h, k) dan orientasi dari letak penyebut terbesar a^2, (2) hitung c = sqrt(a^2 - b^2), (3) tambahkan +-a dan +-c ke h (horizontal) atau ke k (vertikal), (4) tambahkan +-b ke komponen pasangannya untuk ko-puncak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (x - 1)^2/4 + (y + 2)^2/9 = 1 (vertikal, h = 1, k = -2, a = 3, b = 2), diperoleh c = sqrt(9 - 4) = sqrt(5). Fokus baru: (1, -2 +- sqrt(5)); puncak: (1, 1) dan (1, -5); ko-puncak: (-1, -2) dan (3, -2). Latihan: Tentukan fokus, puncak, dan ko-puncak dari (x + 5)^2/169 + (y - 3)^2/25 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup elips dengan sumbu miring.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan hasil bentuk standar Subbab 10.B untuk studi kasus kuadran III pada Subbab 10.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan c ke koordinat yang salah atau mengambil c = a - b alih-alih sqrt(a^2 - b^2).</p>

  </details>

  <details>
  <summary><h3>D. Contoh pusat di kuadran tiga</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus lengkap analisis elips terurai yang berpusat di kuadran III (h &lt; 0, k &lt; 0).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis persamaan terurai dengan pusat di kuadran III secara menyeluruh termasuk mencari titik potong sumbu koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis 4x^2 + 9y^2 + 24x + 36y + 36 = 0 menuju pusat C(-3, -2).</li>
    <li>Penghitungan fokus, puncak, eksentrisitas, dan latus rektum di kuadran III.</li>
    <li>Penentuan titik potong sumbu-x (y = 0) dan sumbu-y (x = 0) dengan tanda kuadran yang konsisten (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat di kuadran III memenuhi h &lt; 0 dan k &lt; 0. Untuk menentukan apakah kurva memotong sumbu koordinat, bandingkan jarak pusat ke sumbu (|k| dan |h|) terhadap setengah panjang sumbu elips pada arah vertikal dan horizontal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur lengkap: (1) ubah persamaan ke bentuk baku, (2) verifikasi h &lt; 0 dan k &lt; 0, (3) uji perpotongan sumbu-x (kurva memotong sumbu-x bila |k| &lt;= bentangan vertikal) dan sumbu-y (bila |h| &lt;= bentangan horizontal), (4) hitung koordinat perpotongan jika ada.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan 4x^2 + 9y^2 + 24x + 36y + 36 = 0. Melengkapkan kuadrat: 4(x+3)^2 + 9(y+2)^2 = -36 + 36 + 36 = 36 -&gt; (x+3)^2/9 + (y+2)^2/4 = 1. Pusat C(-3, -2) di kuadran III, horizontal dengan a = 3, b = 2, c = sqrt(5), e = sqrt(5)/3. Karena |k| = 2 = b, kurva menyinggung sumbu-x di (-3, 0); karena |h| = 3 = a, kurva menyinggung sumbu-y di (0, -2). Latihan: Analisis 16x^2 + 25y^2 + 128x + 150y + 81 = 0 dan tentukan titik potong sumbu-x dan sumbu-y-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus ini terbatas pada kuadran III untuk memperjelas penanganan tanda negatif pada h dan k.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh prosedur Subbab 10.B–10.C dan langsung dilanjutkan verifikasi visualnya pada Subbab 10.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Keliru membaca tanda h dan k dari (x + 3)^2 dan (y + 2)^2 sehingga menempatkan pusat di kuadran I (3, 2) alih-alih kuadran III (-3, -2).</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa hasil dengan gambar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada validasi silang antara hitungan aljabar elips tergeser dan sketsa grafiknya di bidang koordinat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kebenaran pusat, orientasi, batas kotak bantu, dan titik potong sumbu dari gambar elips tergeser.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menggambar kotak pembatas berpusat di C(h, k) berukuran [h-a, h+a] x [k-b, k+b] (atau sebaliknya).</li>
    <li>Uji silang titik singgung dan titik potong sumbu terhadap gambar.</li>
    <li>Deteksi cepat kesalahan tanda h, k atau tertukarnya a dan b lewat inspeksi grafik (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemeriksaan grafis membandingkan empat titik batas dari bentuk baku terhadap titik potong sumbu dan tanda kuadran. Jika gambar menyinggung atau memotong sumbu di titik yang tidak memenuhi persamaan awal Ax^2 + Cy^2 + Dx + Ey + F = 0, pasti terdapat galat hitung aljabar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi visual: (1) plot C(h, k) dan gambar kotak pembatas, (2) plot puncak, ko-puncak, dan fokus, (3) substitusikan minimal satu titik potong sumbu atau ujung latus rektum dari gambar kembali ke persamaan awal terurai untuk memastikan ruas kiri = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (x+3)^2/9 + (y+2)^2/4 = 1 dari Subbab 10.D, kotak pembatasnya [-6, 0] x [-4, 0]. Dari kotak ini langsung terlihat elips seluruhnya berada di kuadran III kecuali dua titik singgung di (-3, 0) dan (0, -2). Uji (-3, 0) ke persamaan awal: 4(-3)^2 + 9(0) + 24(-3) + 36(0) + 36 = 36 - 72 + 36 = 0 (cocok). Latihan: Periksa kesesuaian kotak pembatas dan titik uji untuk (x - 2)^2/16 + (y + 4)^2/9 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak plotting; pemeriksaan dilakukan dengan prinsip koordinat manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 tentang elips tergeser sebelum beralih ke aplikasi astronomi pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar grafik yang menembus ke kuadran lain padahal batas kotak [h-a, h+a] x [k-b, k+b] seluruhnya berada di satu kuadran.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Elips dan lintasan benda langit</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan geometri elips dengan mekanika benda langit: Hukum I dan II Kepler, perihelion dan aphelion, persamaan vis-viva, serta studi kasus komet dan orbit Bumi.</p>

  <details>
  <summary><h3>A. Orbit planet berbentuk elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perumusan Hukum I Kepler dan representasi orbit elips dalam koordinat polar serta Cartesius.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan persamaan lintasan elips orbit planet dalam parameter semi-mayor a dan eksentrisitas e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Hukum I Kepler (1609): orbit planet berupa elips dengan Matahari di salah satu fokus.</li>
    <li>Persamaan polar orbit dengan fokus di kutub: r(theta) = a(1 - e^2) / (1 + e cos theta) (Bate et al., 1971).</li>
    <li>Parameter semi-latus rektum orbit p_orb = a(1 - e^2) = b^2 / a.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam astrodinamika dua-benda (two-body problem), lintasan terikat (0 &lt;= e &lt; 1) berbentuk elips dengan persamaan polar r(theta) = p_orb / (1 + e cos theta) = a(1 - e^2) / (1 + e cos theta), di mana r adalah jarak planet ke pusat gravitasi (fokus), theta adalah anomali sejati (true anomaly) diukur dari periapsis, dan p_orb = b^2/a adalah semi-latus rektum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi parameter: (1) tentukan a dan e dari pengamatan orbit, (2) hitung semi-latus rektum p_orb = a(1 - e^2), (3) evaluasi jarak radial r pada sudut anomali theta tertentu, (4) hitung semi-minor b = a*sqrt(1 - e^2) untuk bentuk Cartesius.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Planet Mars mengorbit Matahari dengan a = 1,524 AU dan e = 0,0934. Maka p_orb = 1,524 * (1 - 0,0934^2) approx 1,511 AU. Pada theta = 90 derajat (kuadratur latus rektum), jarak Mars ke Matahari tepat r = 1,511 AU. Latihan: Hitung semi-latus rektum dan semi-minor orbit Merkurius jika a = 0,387 AU dan e = 0,2056.</p>

  <h4>Batas Cakupan</h4>
  <p>Perturbasi gravitasi antar-planet dan efek relativitas umum berada di luar model dua-benda Keplerian ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan geometri elips Bab 8–9 ke astronomi dan menyiapkan penempatan Matahari di fokus pada Subbab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan Matahari di titik pusat elips (0,0) alih-alih di salah satu fokus (+-c, 0).</p>

  </details>

  <details>
  <summary><h3>B. Matahari di salah satu fokus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perhitungan jarak perihelion, jarak aphelion, dan jarak fokus ke pusat elips c = ae.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak perihelion dan aphelion dari (a, e) maupun menentukan (a, e) dari data jarak terdekat dan terjauh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus jarak perihelion r_p = a(1 - e) dan jarak aphelion r_a = a(1 + e).</li>
    <li>Hubungan balik: a = (r_p + r_a)/2 dan e = (r_a - r_p)/(r_a + r_p).</li>
    <li>Pergeseran Matahari dari pusat elips sebesar c = ae (Curtis, 2014).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena Matahari berada di salah satu fokus berjarak c = ae dari pusat elips, jarak planet terdekat ke Matahari (perihelion, theta = 0) adalah r_p = a - c = a(1 - e), dan jarak terjauhnya (aphelion, theta = pi) adalah r_a = a + c = a(1 + e).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dua arah: (1) jika a dan e diketahui, hitung c = ae, r_p = a - c, dan r_a = a + c; (2) jika r_p dan r_a diketahui, hitung a = (r_p + r_a)/2, c = (r_a - r_p)/2, lalu e = c/a = (r_a - r_p)/(r_a + r_p).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu asteroid memiliki jarak perihelion r_p = 1,2 AU dan aphelion r_a = 3,8 AU. Maka a = (1,2 + 3,8)/2 = 2,5 AU, c = (3,8 - 1,2)/2 = 1,3 AU, dan eksentrisitasnya e = 1,3 / 2,5 = 0,52. Latihan: Jika planet katai Pluto memiliki a = 39,48 AU dan e = 0,2488, hitung jarak perihelion dan aphelionnya dalam AU.</p>

  <h4>Batas Cakupan</h4>
  <p>Istilah perihelion/aphelion khusus untuk Matahari; untuk benda pusat umum (misal Bumi) dipakai perigee/apogee pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan jarak ekstrem Subbab 7.C pada orbit Subbab 11.A dan menjadi dasar perbandingan kelajuan pada Subbab 11.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rata-rata jarak perihelion dan aphelion hanya berlaku sebagai perkiraan kasar, padahal (r_p + r_a)/2 persis sama dengan semi-mayor a.</p>

  </details>

  <details>
  <summary><h3>C. Kecepatan di perihelion</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perubahan kelajuan orbital akibat kekekalan momentum sudut (Hukum II Kepler) dan persamaan energi vis-viva.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbandingan kelajuan di perihelion terhadap aphelion serta menghitung laju orbital menggunakan persamaan vis-viva.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum II Kepler (hukum luas sama) dan kekekalan momentum sudut spesifik h_orb = r_p v_p = r_a v_a.</li>
    <li>Rasio kelajuan v_p / v_a = r_a / r_p = (1 + e)/(1 - e).</li>
    <li>Persamaan vis-viva v^2 = mu * (2/r - 1/a) dengan mu = G*M_matahari (Bate et al., 1971).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan kekekalan momentum sudut pada gerak sentral, di perihelion dan aphelion vektor kecepatan tegak lurus vektor posisi sehingga r_p v_p = r_a v_a. Kelajuan sesaat pada jarak r mengikuti persamaan vis-viva: v = sqrt(mu * (2/r - 1/a)), dengan mu_matahari approx 1,327 x 10^11 km^3/s^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) untuk rasio laju tanpa mu, gunakan v_p / v_a = (1 + e)/(1 - e), (2) untuk laju absolut dalam km/s, konversi r dan a ke km, lalu evaluasi v_p = sqrt((mu/a) * (1+e)/(1-e)) dan v_a = sqrt((mu/a) * (1-e)/(1+e)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk orbit dengan e = 0,5, rasio kelajuan perihelion terhadap aphelion adalah v_p / v_a = (1 + 0,5)/(1 - 0,5) = 3, artinya benda bergerak 3 kali lebih cepat di perihelion. Untuk Merkurius (e = 0,2056), v_p / v_a = 1,2056 / 0,7944 approx 1,518. Latihan: Jika kelajuan sebuah planet di aphelion adalah 24 km/s dan eksentrisitas orbitnya 0,25, berapakah kelajuannya di perihelion?</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan persamaan diferensial gerak dua-benda dari Hukum Newton tidak diturunkan di sini dan dirujuk dari literatur astrodinamika.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan dinamika gerak di titik ekstrem Subbab 11.B dan diterapkan pada komet ekstrem pada Subbab 11.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rasio kecepatan sama dengan eksentrisitas e, padahal rasio v_p/v_a adalah (1+e)/(1-e).</p>

  </details>

  <details>
  <summary><h3>D. Contoh orbit komet</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus orbit elips sangat lonjong milik komet periodik, khususnya Komet Halley.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dimensi sumbu, jarak perihelion, aphelion, dan perbandingan kelajuan Komet Halley dari data a dan e.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter orbit Komet Halley: a = 17,834 AU dan e = 0,9671.</li>
    <li>Perhitungan r_p approx 0,587 AU (di dalam orbit Venus) dan r_a approx 35,08 AU (melampaui orbit Neptunus).</li>
    <li>Kontras ekstrem kelajuan perihelion vs aphelion (~59,8 kali lipat) (Curtis, 2014).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komet periodik memiliki eksentrisitas mendekati 1 (0,8 &lt; e &lt; 0,999), menghasilkan elips sangat lonjong dengan fokus berada dekat sekali dengan salah satu ujung puncak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis komet: (1) hitung b = a*sqrt(1 - e^2) untuk melihat lebar maksimum lintasan relatif terhadap panjangnya, (2) hitung r_p = a(1 - e) dan r_a = a(1 + e), (3) hitung rasio laju v_p/v_a = (1+e)/(1-e) untuk menjelaskan mengapa komet hanya singkat melintas dekat Matahari.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komet Halley memiliki a = 17,834 AU dan e = 0,9671. Diperoleh r_p = 17,834(1 - 0,9671) approx 0,587 AU dan r_a = 17,834(1 + 0,9671) approx 35,08 AU. Semi-minornya b = 17,834 * sqrt(1 - 0,9671^2) approx 4,537 AU (rasio b/a approx 0,254). Rasio kelajuannya v_p/v_a = 1,9671 / 0,0329 approx 59,8 kali! Latihan: Sebuah komet baru memiliki r_p = 0,4 AU dan r_a = 19,6 AU; hitunglah a, b, e, dan rasio laju v_p/v_a-nya.</p>

  <h4>Batas Cakupan</h4>
  <p>Orbit komet non-periodik (parabolik e = 1 atau hiperbolik e &gt; 1) disinggung pada Bab 17–18, bukan di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan elips sangat lonjong (e mendekati 1) terhadap kasus nyaris bulat Bumi pada Subbab 11.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai e = 0,967 berarti lebar sumbu minor hampir nol secara visual, padahal b/a = sqrt(1 - 0,967^2) masih sekitar 25% dari panjang sumbu mayor.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk orbit bumi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus orbit Bumi dengan eksentrisitas sangat kecil (e = 0,0167), menegaskan perbedaan antara bentuk kurva dan pergeseran fokus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sumbu minor, pergeseran Matahari dari pusat, serta variasi jarak Matahari-Bumi sepanjang tahun.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameter orbit Bumi: a = 1,000 AU (approx 149,6 juta km) dan e = 0,0167.</li>
    <li>Rasio b/a approx 0,99986 sehingga orbit Bumi nyaris tak terbedakan dari lingkaran.</li>
    <li>Pergeseran fokus c = 0,0167 AU (approx 2,5 juta km) dan perbedaan jarak perihelion-aphelion 3,34% (Bate et al., 1971).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Orbit Bumi memiliki eksentrisitas e = 0,0167 dan semi-mayor a = 1 AU = 149,6 juta km. Nilai b = 1 * sqrt(1 - 0,0167^2) approx 0,99986 AU hanya berselisih 0,014% dari a, tetapi jarak perihelion (0,9833 AU) dan aphelion (1,0167 AU) tetap berbeda sekitar 5 juta km.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) hitung b = a*sqrt(1 - e^2) dengan ketelitian minimal 5 desimal agar selisih a - b terbaca, (2) hitung c = ae = 2,5 juta km, (3) hitung persentase variasi jarak (r_a - r_p)/a = 2e = 3,34%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan a = 149,6 juta km dan e = 0,0167, jarak perihelion Bumi (awal Januari) adalah 149,6(0,9833) approx 147,1 juta km, sedangkan aphelion (awal Juli) 149,6(1,0167) approx 152,1 juta km. Rasio kecepatannya v_p/v_a = 1,0167 / 0,9833 approx 1,034 (selisih hanya 3,4%). Latihan: Jika orbit Bumi digambar dengan a = 100 cm di lantai, berapakah panjang b dan jarak c dari pusat dalam cm?</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan iklim dan kemiringan sumbu rotasi Bumi (23,4 derajat) berada di luar kajian geometri elips ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan membumikan konsep elips hampir bulat Subbab 9.E sebelum melangkah ke kurva hiperbola pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira musim dingin/panas disebabkan oleh jarak perihelion dan aphelion, atau menggambar ilustrasi orbit Bumi secara sangat lonjong seperti komet.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Hiperbola dan selisih jarak</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan hiperbola sebagai tempat kedudukan titik dengan selisih jarak konstan ke dua fokus, menganalisis dua cabangnya, asimtotnya, serta menurunkan bentuk persamaan bakunya.</p>

  <details>
  <summary><h3>A. Selisih jarak ke dua fokus tetap</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada definisi lokus hiperbola |PF_1 - PF_2| = 2a dan syarat batas agar kurva dua cabang terbentuk.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan definisi tempat kedudukan hiperbola dan membedakan syarat 0 &lt; 2a &lt; 2c dari syarat elips.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi hiperbola: himpunan titik P sehingga |d(P, F_1) - d(P, F_2)| = 2a.</li>
    <li>Syarat ketaksamaan segitiga: 0 &lt; 2a &lt; 2c = d(F_1, F_2).</li>
    <li>Kasus batas 2a = 0 (sumbu bagi tegak lurus F_1F_2) dan 2a = 2c (dua sinar garis kolinear) (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hiperbola adalah tempat kedudukan semua titik P(x, y) pada bidang yang memenuhi |d(P, F_1) - d(P, F_2)| = 2a, dengan F_1 dan F_2 dua titik fokus tetap berjarak 2c dan 0 &lt; 2a &lt; 2c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji lokus: (1) hitung jarak antar-fokus 2c = d(F_1, F_2), (2) pastikan konstanta selisih k = 2a memenuhi 0 &lt; k &lt; 2c, (3) pecah nilai mutlak menjadi PF_1 - PF_2 = 2a atau PF_2 - PF_1 = 2a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan F_1(-5, 0) dan F_2(5, 0) sehingga 2c = 10, dan konstanta selisih jarak 2a = 6. Karena 0 &lt; 6 &lt; 10, lokus membentuk hiperbola. Titik P(5, 16/3) memiliki PF_1 = sqrt(10^2 + (16/3)^2) = 34/3 dan PF_2 = 16/3, sehingga |PF_1 - PF_2| = 18/3 = 6. Latihan: Apa bentuk lokus jika F_1(-5, 0), F_2(5, 0), dan |PF_1 - PF_2| = 10?</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan persamaan kuadrat standar dilakukan pada Subbab 12.D dan pembahasan asimtot lengkap pada Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan konstruksi hiperbola dua selimut kerucut (Subbab 1.E) ke bidang datar dan menjadi dasar bagi Subbab 12.B–12.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar syarat 2a dan 2c dengan elips—pada elips a &gt; c, sedangkan pada hiperbola c &gt; a.</p>

  </details>

  <details>
  <summary><h3>B. Dua cabang hiperbola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada struktur hiperbola yang terpisah menjadi dua cabang terbuka tak-terhingga dan kaitan tanda selisih jarak terhadap tiap cabang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan cabang mana yang ditempati suatu titik berdasarkan tanda (PF_1 - PF_2) serta membedakan puncak dari kedua cabang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang pertama memenuhi PF_1 - PF_2 = +2a (lebih dekat ke F_2); cabang kedua memenuhi PF_1 - PF_2 = -2a (lebih dekat ke F_1).</li>
    <li>Sumbu transversal (melintang) sepanjang 2a yang menghubungkan kedua puncak V_1 dan V_2.</li>
    <li>Garis sumbu sekawan sebagai pemisah kedua cabang di titik pusat C (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua cabang hiperbola merupakan dua kurva terpisah yang simetris terhadap pusat C (titik tengah F_1F_2) dan sumbu sekawan. Cabang yang memuat F_2 adalah himpunan titik dengan PF_1 - PF_2 = 2a (lebih dekat ke F_2), sedangkan cabang yang memuat F_1 memenuhi PF_2 - PF_1 = 2a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi cabang untuk hiperbola horizontal berpusat (0,0) dengan fokus F_1(-c, 0), F_2(c, 0): (1) puncak cabang kiri di V_1(-a, 0) dan cabang kanan di V_2(a, 0), (2) tidak ada titik kurva pada interval -a &lt; x &lt; a, (3) titik dengan x &gt;= a berada di cabang kanan (lebih dekat F_2), sedangkan x &lt;= -a di cabang kiri.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hiperbola berfokus F_1(-5, 0), F_2(5, 0) dan 2a = 6 (a = 3), tidak ada titik dengan -3 &lt; x &lt; 3. Titik P(5, 16/3) berabsis 5 &gt;= 3 berada di cabang kanan karena PF_1 - PF_2 = 34/3 - 16/3 = +6 &gt; 0. Titik Q(-5, -16/3) berada di cabang kiri. Latihan: Tentukan koordinat kedua puncak dan interval terlarang pada sumbu-y untuk hiperbola vertikal berfokus (0, +-10) dan 2a = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis hiperbola sekawan yang cabang-cabangnya bertukar arah dibahas pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memecah nilai mutlak dari Subbab 12.A secara geometris dan mengarah pada garis batas asimtot di Subbab 12.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar kedua cabang hiperbola saling bersentuhan di pusat (0,0) atau masuk ke daerah terlarang (-a, a).</p>

  </details>

  <details>
  <summary><h3>C. Asimtot sebagai arah</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada garis asimtot miring yang menjadi panduan arah perilaku cabang hiperbola saat menjauh tak hingga.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan asimtot hiperbola dari bentuk baku x^2/a^2 - y^2/b^2 = 1 dan membuktikan bahwa jarak kurva ke asimtot menuju nol.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan asimtot y = +-(b/a)x dengan memfaktorkan x^2/a^2 - y^2/b^2 = 0 atau limit y/x saat |x| -&gt; infinity.</li>
    <li>Kotak bantu pusat (central rectangle) berukuran 2a x 2b yang diagonalnya merupakan asimtot.</li>
    <li>Perbedaan mendasar parabola (tanpa asimtot) dan hiperbola (berasimtot dua garis) (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Asimtot hiperbola berpusat (0,0) adalah dua garis lurus melalui pusat yang merupakan perpanjangan diagonal persegi panjang bantu 2a x 2b: y = +-(b/a)x untuk hiperbola horizontal x^2/a^2 - y^2/b^2 = 1, dan y = +-(a/b)x untuk hiperbola vertikal y^2/a^2 - x^2/b^2 = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pembuktian konvergensi pada kuadran I: dari y = (b/a)*sqrt(x^2 - a^2), selisih vertikal terhadap asimtot y_as = (b/a)x adalah (b/a)(x - sqrt(x^2 - a^2)) = (b/a) * a^2 / (x + sqrt(x^2 - a^2)) = ab / (x + sqrt(x^2 - a^2)), yang menuju 0 saat x -&gt; +infinity.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hiperbola x^2/9 - y^2/16 = 1 memiliki a = 3, b = 4, dan asimtot y = +-(4/3)x. Pada x = 30, titik kurva di kuadran I memiliki y = (4/3)*sqrt(900 - 9) approx 39,799, sedangkan asimtotnya y_as = 40 (selisih hanya 0,201). Latihan: Tentukan persamaan kedua asimtot dari y^2/25 - x^2/144 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Variasi sudut asimtot (seperti 45 derajat pada hiperbola ekuilatera) dan pergeseran asimtot dibahas rinci pada Bab 13 dan 14.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi panduan arah bagi cabang Subbab 12.B sebelum merangkum persamaan baku pada Subbab 12.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu menulis asimtot sebagai y = +-(b/a)x bahkan ketika hiperbola berbentuk vertikal y^2/a^2 - x^2/b^2 = 1 (seharusnya +-(a/b)x).</p>

  </details>

  <details>
  <summary><h3>D. Bentuk persamaan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan persamaan baku hiperbola berpusat (0,0) dan pembuktian relasi c^2 = a^2 + b^2.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan baku hiperbola horizontal maupun vertikal dari definisi selisih jarak dan menentukan parameter b = sqrt(c^2 - a^2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan aljabar dari |sqrt((x+c)^2 + y^2) - sqrt((x-c)^2 + y^2)| = 2a.</li>
    <li>Definisi b^2 = c^2 - a^2 &gt; 0 karena c &gt; a pada hiperbola.</li>
    <li>Pembeda suku positif: suku bertanda (+) menentukan sumbu transversal (fokus & puncak) (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hiperbola berpusat (0,0) memiliki persamaan baku x^2/a^2 - y^2/b^2 = 1 (sumbu transversal sumbu-x, fokus (+-c, 0)) atau y^2/a^2 - x^2/b^2 = 1 (sumbu transversal sumbu-y, fokus (0, +-c)), dengan c^2 = a^2 + b^2 dan eksentrisitas e = c/a &gt; 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah derivasi: (1) isolasi satu akar dan kuadratkan dua kali hingga diperoleh (c^2 - a^2)x^2 - a^2 y^2 = a^2(c^2 - a^2), (2) karena c &gt; a maka c^2 - a^2 &gt; 0 sehingga boleh didefinisikan b^2 = c^2 - a^2, (3) bagi kedua ruas dengan a^2 b^2 untuk menghasilkan x^2/a^2 - y^2/b^2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turunkan persamaan hiperbola berpusat (0,0) dengan fokus (0, +-13) dan puncak (0, +-5). Karena fokus dan puncak di sumbu-y, sumbu transversalnya vertikal dengan c = 13, a = 5, sehingga b^2 = 13^2 - 5^2 = 169 - 25 = 144 (b = 12). Persamaan bakunya y^2/25 - x^2/144 = 1. Latihan: Ubah 9x^2 - 16y^2 = 144 ke bentuk baku dan tentukan nilai a, b, c, serta eksentrisitasnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pada hiperbola, a boleh lebih kecil, sama dengan, atau lebih besar daripada b; orientasi ditentukan oleh tanda positif/negatif suku, bukan oleh mana penyebut yang lebih besar.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 12.A–12.C ke bentuk aljabar formal dan menjadi dasar penentuan fokus-cabang pada Subbab 12.E serta Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan elips (memilih penyebut terbesar sebagai a^2) pada hiperbola—padahal pada hiperbola a^2 selalu penyebut dari suku yang bertanda POSITIF.</p>

  </details>

  <details>
  <summary><h3>E. Dua cabang dan kedua fokus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada keterkaitan posisi kedua fokus di dalam cekungan masing-masing cabang serta perhitungan latus rektum hiperbola.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung letak kedua fokus, panjang latus rektum 2b^2/a, dan memverifikasi bahwa kedua fokus selalu berada lebih jauh dari pusat daripada puncak (c &gt; a).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi fokus F_1, F_2 di sisi cekung masing-masing cabang dengan c = sqrt(a^2 + b^2) &gt; a.</li>
    <li>Panjang latus rektum hiperbola 2b^2/a yang memotong cabang tepat sejajar dengan fokus.</li>
    <li>Uji jarak titik pada masing-masing cabang ke kedua fokus (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap cabang hiperbola membungkus tepat satu fokus di bagian cekungnya karena c = sqrt(a^2 + b^2) &gt; a. Garis melalui fokus yang tegak lurus sumbu transversal memotong cabang tersebut pada jarak +-b^2/a dari sumbu, menghasilkan latus rektum sepanjang 2b^2/a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis lengkap: (1) identifikasi sumbu transversal dari suku bertanda positif, (2) hitung a, b, dan c = sqrt(a^2 + b^2), (3) plot puncak pada jarak a dan fokus pada jarak c di luar interval puncak, (4) hitung ujung latus rektum (+-c, +-b^2/a) untuk horizontal atau (+-b^2/a, +-c) untuk vertikal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada hiperbola x^2/16 - y^2/9 = 1, diperoleh a = 4, b = 3, sehingga c = sqrt(16 + 9) = 5. Puncak berada di (+-4, 0) dan fokus di (+-5, 0). Latus rektum memiliki panjang 2(9)/4 = 4,5, dengan ujung-ujungnya di (5, +-2,25) pada cabang kanan dan (-5, +-2,25) pada cabang kiri. Latihan: Tentukan koordinat puncak, fokus, dan keempat ujung latus rektum dari y^2/36 - x^2/64 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Hiperbola yang pusatnya bergeser ke (h, k) != (0,0) dibahas bersama klasifikasi bentuk umum pada Bab 14–15.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menyiapkan pendalaman teknik menggambar asimtot serta variasi bentuk hiperbola pada Bab 13 dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan fokus di antara pusat dan puncak (seperti elips), padahal pada hiperbola fokus berada di balik puncak menjauhi pusat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Persamaan hiperbola dan asimtot</h2></summary>

<p><strong>Catatan:</strong> Bab ini mendalami analisis persamaan baku hiperbola, teknik cepat mencari persamaan asimtot, posisi fokus melalui kotak bantu, metode sketsa dua cabang, dan kasus khusus asimtot tegak lurus.</p>

  <details>
  <summary><h3>A. Bentuk x kuadrat per a kuadrat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada analisis struktur aljabar bentuk baku x^2/a^2 - y^2/b^2 = 1 dan implikasinya terhadap domain serta simetri.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis domain, sumbu simetri, titik puncak, dan perilaku asimtotik dari persamaan x^2/a^2 - y^2/b^2 = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat eksistensi x^2 &gt;= a^2 sehingga domain terpecah menjadi (-infinity, -a] U [a, infinity).</li>
    <li>Simetri lipat ganda terhadap sumbu-x, sumbu-y, dan titik asal (0,0).</li>
    <li>Perubahan nilai y terhadap x saat x membesar jauh melebihi a (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan baku hiperbola horizontal berpusat (0,0) adalah x^2/a^2 - y^2/b^2 = 1 (a, b &gt; 0). Menyatakan y secara eksplisit memberi y = +-(b/a)*sqrt(x^2 - a^2), yang terdefinisi real hanya untuk |x| &gt;= a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis: (1) pastikan ruas kanan = 1 dan suku x^2 positif, (2) baca a dari akar penyebut x^2 dan b dari akar penyebut y^2, (3) tetapkan domain |x| &gt;= a dan rentang y in R, (4) periksa simetri terhadap kedua sumbu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 4x^2 - 25y^2 = 100, bagi 100 menghasilkan x^2/25 - y^2/4 = 1, sehingga a = 5 dan b = 2. Kurva terdefinisi untuk x &lt;= -5 atau x &gt;= 5, memotong sumbu-x di (+-5, 0), dan tidak pernah memotong sumbu-y karena substitusi x = 0 memberi y^2 = -4. Latihan: Tentukan domain, puncak, dan perpotongan sumbu dari x^2/49 - y^2/9 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Bentuk vertikal y^2/a^2 - x^2/b^2 = 1 serta hiperbola sekawan dibahas khusus pada Bab 14.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan persamaan umum Bab 12 dan menjadi dasar langsung penentuan asimtot pada Subbab 13.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari titik potong sumbu-y dengan memaksa x = 0 lalu menuliskan (0, +-b) sebagai titik yang dilalui kurva, padahal (0, +-b) hanyalah batas kotak bantu.</p>

  </details>

  <details>
  <summary><h3>B. Menentukan asimtot</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada cara aljabar menentukan kedua garis asimtot hiperbola baik yang berpusat di (0,0) maupun di (h,k).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan kedua asimtot hiperbola dengan mengganti konstanta ruas kanan 1 menjadi 0 dan memfaktorkannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode faktor nol: mengganti 1 dengan 0 pada x^2/a^2 - y^2/b^2 = 0 menjadi (x/a - y/b)(x/a + y/b) = 0.</li>
    <li>Perluasan ke pusat bergeser: (x-h)^2/a^2 - (y-k)^2/b^2 = 0 memberi y - k = +-(b/a)(x - h) (Stewart et al., 2020).</li>
    <li>Pengecekan titik potong kedua asimtot tepat di pusat hiperbola.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan gabungan kedua asimtot hiperbola standar diperoleh dengan mengganti konstanta 1 di ruas kanan menjadi 0. Untuk x^2/a^2 - y^2/b^2 = 1, asimtotnya y = +-(b/a)x; untuk y^2/a^2 - x^2/b^2 = 1, asimtotnya y = +-(a/b)x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur faktor nol: (1) tulis persamaan dalam bentuk baku kuadrat di ruas kiri = 1, (2) ganti 1 menjadi 0, (3) faktorkan selisih dua kuadrat u^2 - v^2 = (u - v)(u + v) = 0, (4) pecah menjadi dua persamaan garis lurus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tentukan asimtot 9(x - 2)^2 - 16(y + 1)^2 = 144. Bagi 144: (x - 2)^2/16 - (y + 1)^2/9 = 1. Ganti 1 dengan 0: ((x-2)/4 - (y+1)/3)((x-2)/4 + (y+1)/3) = 0, menghasilkan y + 1 = +-(3/4)(x - 2), yakni y = (3/4)x - 5/2 dan y = -(3/4)x + 1/2. Latihan: Gunakan metode faktor nol untuk mencari asimtot dari 25y^2 - 4x^2 = 100.</p>

  <h4>Batas Cakupan</h4>
  <p>Asimtot hiperbola dengan suku silang xy (seperti xy = k) dibahas pada Bab 14 dan Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memformalkan konsep asimtot Subbab 12.C secara aljabar dan dipakai untuk konstruksi kotak bantu pada Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar gradien b/a dan a/b saat sumbu transversal berada pada sumbu-y.</p>

  </details>

  <details>
  <summary><h3>C. Letak fokus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan koordinat fokus hiperbola dan interpretasi geometrisnya sebagai jari-jari lingkaran luar kotak bantu 2a x 2b.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat fokus dari persamaan hiperbola dan membuktikan bahwa jarak pusat ke sudut kotak bantu sama dengan c.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus c = sqrt(a^2 + b^2) dan penempatan fokus pada sumbu transversal (+-c, 0) atau (0, +-c).</li>
    <li>Konstruksi geometris: sudut kotak bantu (a, b) berjarak sqrt(a^2 + b^2) = c dari pusat (Thomas et al., 2018).</li>
    <li>Rekonstruksi persamaan hiperbola dari persamaan asimtot dan satu koordinat fokus.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada hiperbola berpusat (0,0), kedua fokus terletak pada sumbu transversal berjarak c = sqrt(a^2 + b^2) dari pusat. Secara geometris, c tepat sama dengan setengah panjang diagonal kotak bantu 2a x 2b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung & konstruksi: (1) identifikasi suku positif untuk menentukan apakah fokus di sumbu-x (+-c, 0) atau sumbu-y (0, +-c), (2) hitung c = sqrt(a^2 + b^2), (3) untuk rekonstruksi dari asimtot y = +-mx dan fokus (c, 0), gunakan b/a = m dan a^2 + b^2 = c^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suatu hiperbola berpusat (0,0) memiliki fokus (+-10, 0) dan asimtot y = +-(4/3)x. Dari b/a = 4/3 -&gt; b = (4/3)a. Substitusi ke a^2 + b^2 = 10^2 memberi a^2 + (16/9)a^2 = 100 -&gt; (25/9)a^2 = 100 -&gt; a^2 = 36 (a = 6), sehingga b = 8. Persamaannya x^2/36 - y^2/64 = 1. Latihan: Tentukan koordinat fokus dari 16y^2 - 9x^2 = 576.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas posisi fokus pada hiperbola dengan sumbu miring.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan parameter asimtot Subbab 13.B dengan jarak fokus untuk teknik menggambar terpadu di Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengurangi a^2 - b^2 alih-alih menjumlahkan a^2 + b^2 saat menghitung c, sehingga fokus jatuh di antara pusat dan puncak.</p>

  </details>

  <details>
  <summary><h3>D. Menggambar dua cabang</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada algoritma grafis langkah demi langkah menggambar kedua cabang hiperbola melalui kotak bantu, diagonal asimtot, puncak, fokus, dan ujung latus rektum.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar dua cabang hiperbola secara simetris, menyinggung kotak bantu di puncak, dan mendekati asimtot dengan benar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gambar kotak bantu berukuran 2a x 2b berpusat di (0,0) (atau (h,k)) dengan garis putus-putus.</li>
    <li>Perpanjangan dua diagonal kotak bantu sebagai garis asimtot.</li>
    <li>Penandaan puncak, fokus, dan empat titik ujung latus rektum (+-c, +-b^2/a) sebelum menarik cabang (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik hiperbola dibangun dari kerangka kotak bantu 2a x 2b: kedua diagonalnya yang diperpanjang adalah asimtot, kedua titik tengah sisi yang dipotong sumbu transversal adalah puncak, dan kelengkungan cabang dikendalikan oleh empat ujung latus rektum berjarak b^2/a dari sumbu transversal di posisi fokus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur sketsa 5 langkah: (1) gambar kotak bantu [-a, a] x [-b, b] putus-putus, (2) tarik kedua diagonal diperpanjang sebagai asimtot, (3) tandai puncak (+-a, 0) dan fokus (+-c, 0), (4) plot ujung latus rektum (+-c, +-b^2/a), (5) gambar dua cabang mulus yang menyinggung sisi kotak di puncak dan mendekati asimtot tanpa memotongnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sketsa x^2/9 - y^2/16 = 1. Kotak bantu [-3, 3] x [-4, 4]; diagonal diperpanjang menjadi asimtot y = +-(4/3)x; puncak (+-3, 0); fokus (+-5, 0); ujung latus rektum (+-5, +-16/3) approx (+-5, +-5,33). Cabang kanan melewati (5, -5,33) -&gt; (3, 0) -&gt; (5, 5,33) dan makin merapat ke y = +-4x/3. Latihan: Sketsa y^2/9 - x^2/16 = 1 dengan langkah yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas hiperbola dengan sumbu sejajar sumbu koordinat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Subbab 13.A–13.C menjadi keterampilan gambar utuh dan menyiapkan kasus khusus asimtot tegak lurus di Subbab 13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kurva memotong garis asimtot atau menggambar kurva melengkung menjauhi asimtot (seperti parabola) pada |x| besar.</p>

  </details>

  <details>
  <summary><h3>E. Contoh asimtot bersudut empat puluh lima derajat</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hiperbola sama sisi (rectangular/equilateral hyperbola) dengan a = b sehingga kedua asimtotnya membentuk sudut 45 derajat terhadap sumbu dan saling tegak lurus.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis hiperbola x^2 - y^2 = a^2, membuktikan ketegaklurusan asimtotnya, dan menghitung eksentrisitas universalnya e = sqrt(2).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi a = b menghasilkan persamaan x^2 - y^2 = a^2 atau y^2 - x^2 = a^2.</li>
    <li>Asimtot y = +-x membentuk sudut 45 derajat dengan sumbu-x (gradien m_1 * m_2 = 1 * (-1) = -1).</li>
    <li>Eksentrisitas konstan e = sqrt(a^2 + a^2)/a = sqrt(2) approx 1,414 (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hiperbola dengan a = b disebut hiperbola persegi atau sama sisi (equilateral/rectangular hyperbola) berpersamaan x^2 - y^2 = a^2 (atau y^2 - x^2 = a^2). Kedua asimtotnya y = x dan y = -x bersudut 45 derajat terhadap sumbu koordinat dan saling tegak lurus, dengan fokus c = a*sqrt(2) dan eksentrisitas selalu e = sqrt(2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis: (1) pastikan koefisien x^2 dan y^2 sama besar namun berlawanan tanda, (2) ubah ke x^2 - y^2 = a^2, (3) kotak bantu berupa persegi 2a x 2a, (4) hitung c = a*sqrt(2), latus rektum 2a^2/a = 2a, dan asimtot y = +-x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis x^2 - y^2 = 18. Diperoleh a^2 = b^2 = 18, sehingga a = b = 3*sqrt(2) approx 4,243. Kotak bantunya persegi, asimtotnya y = +-x (tegak lurus), fokus di (+-6, 0) karena c = 3*sqrt(2)*sqrt(2) = 6, dan panjang latus rektum 2a = 6*sqrt(2). Latihan: Tentukan persamaan hiperbola sama sisi berpusat (0,0) dengan fokus (0, +-8) dan hitung panjang latus rektumnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Rotasi hiperbola sama sisi sejauh 45 derajat menjadi bentuk xy = k dibahas pada Subbab 14.C.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan kasus simetri paling tinggi pada hiperbola dan menjadi jembatan ke hiperbola sekawan di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira e = sqrt(2) bergantung pada nilai a, padahal untuk setiap nilai a &gt; 0 eksentrisitas hiperbola sama sisi selalu konstan sqrt(2).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hiperbola sekawan dan variasi bentuk</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pasangan hiperbola sekawan (konjugasi), perbedaan sumbu nyata dan sumbu imajiner, hiperbola sama sisi terotasi xy = k, serta variasi bukaan dan pusat bergeser.</p>

  <details>
  <summary><h3>A. Hiperbola sekawan</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pasangan dua hiperbola yang berbagi kotak bantu dan asimtot yang sama tetapi bertukar arah cabang.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan pasangan hiperbola sekawan dari suatu hiperbola dan membuktikan bahwa kedua pasangan memiliki nilai c dan asimtot yang identik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi pasangan sekawan: x^2/a^2 - y^2/b^2 = 1 dan y^2/b^2 - x^2/a^2 = 1 (atau ruas kanan -1).</li>
    <li>Invariansi asimtot y = +-(b/a)x dan jarak fokus-pusat c = sqrt(a^2 + b^2).</li>
    <li>Hubungan eksentrisitas pasangan sekawan: 1/e_1^2 + 1/e_2^2 = 1 (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua hiperbola disebut saling sekawan (conjugate hyperbolas) apabila sumbu transversal yang satu menjadi sumbu sekawan yang lain, dan sebaliknya. Pasangan bakunya adalah x^2/a^2 - y^2/b^2 = 1 dan x^2/a^2 - y^2/b^2 = -1 (yaitu y^2/b^2 - x^2/a^2 = 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur membentuk hiperbola sekawan: (1) tuliskan hiperbola asal dalam bentuk baku dengan ruas kanan = +1, (2) kalikan seluruh persamaan dengan -1 sehingga ruas kanan menjadi -1 (atau balik tanda kedua suku di ruas kiri), (3) hitung eksentrisitas kedua: e_2 = c/b, lalu cek 1/e_1^2 + 1/e_2^2 = a^2/c^2 + b^2/c^2 = 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hiperbola asal x^2/9 - y^2/16 = 1 memiliki sekawan y^2/16 - x^2/9 = 1. Keduanya berasimtot y = +-(4/3)x dan memiliki c = 5. Hiperbola asal berpuncak (+-3, 0), berfokus (+-5, 0), dan e_1 = 5/3; sekawannya berpuncak (0, +-4), berfokus (0, +-5), dan e_2 = 5/4. Cek: (3/5)^2 + (4/5)^2 = 1. Latihan: Tentukan hiperbola sekawan, fokus, dan eksentrisitas dari y^2/25 - x^2/144 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada hiperbola yang berpusat sama dan sumbunya sejajar sumbu koordinat.</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan konsep asimtot Bab 13 dan menjadi dasar pembedaan sumbu nyata-imajiner pada Subbab 14.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira hiperbola sekawan cukup dibuat dengan menukar angka a^2 dan b^2 saja tanpa menukar tanda suku x^2 dan y^2 (yang justru merotasi kotak bantu dan mengubah asimtotnya).</p>

  </details>

  <details>
  <summary><h3>B. Sumbu nyata dan sumbu imajiner</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada terminologi sumbu transversal (sumbu nyata) dan sumbu konjugasi (sumbu imajiner) beserta makna aljabarnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan sumbu nyata dan sumbu imajiner dari persamaan hiperbola serta menentukan panjang masing-masing.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu nyata (transverse axis) sepanjang 2a yang memotong kurva di kedua puncak.</li>
    <li>Sumbu imajiner/sekawan (conjugate axis) sepanjang 2b yang tidak memotong kurva karena menghasilkan akar kuadrat bilangan negatif.</li>
    <li>Pertukaran peran sumbu nyata dan sumbu imajiner saat beralih ke hiperbola sekawan (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu nyata (sumbu transversal) adalah garis pembawa kedua fokus dan kedua puncak, dengan panjang ruas antar-puncak 2a. Sumbu imajiner (sumbu sekawan) adalah garis tegak lurus sumbu nyata melalui pusat dengan panjang ruas kotak bantu 2b; disebut imajiner karena perpotongannya dengan kurva menghasilkan kuadrat bernilai negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi: (1) lihat suku bertanda positif pada bentuk baku: variabel pada suku positif menunjukkan garis pembawa sumbu nyata (misal y = k untuk suku x positif), (2) panjang sumbu nyata = 2 * sqrt(penyebut suku positif), (3) panjang sumbu imajiner = 2 * sqrt(penyebut suku negatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y^2/36 - x^2/64 = 1, suku positif adalah y^2, sehingga sumbu nyatanya berada pada sumbu-y dengan panjang 2(6) = 12 (dari (0,-6) ke (0,6)). Substitusi y = 0 memberi x^2 = -64 (imajiner), sehingga sumbu imajinernya sepanjang sumbu-x dengan panjang 2(8) = 16. Latihan: Tentukan persamaan sumbu nyata, panjang sumbu nyata, dan panjang sumbu imajiner dari 4(x-1)^2 - 9(y+2)^2 = -36.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan kompleks secara mendalam di luar penjelasan asal-usul istilah sumbu imajiner.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas istilah Bab 12–13 dan Subbab 14.A sebelum masuk ke hiperbola sama sisi xy = k pada Subbab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sumbu nyata selalu lebih panjang daripada sumbu imajiner; pada hiperbola, panjang sumbu nyata 2a dapat lebih kecil, sama, atau lebih besar dari 2b.</p>

  </details>

  <details>
  <summary><h3>C. Hiperbola sama sisi dan bentuk xy = k</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada hubungan hiperbola persegi x^2 - y^2 = a^2 dengan persamaan fungsi resiprokal xy = k melalui rotasi 45 derajat.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali xy = k (k != 0) sebagai hiperbola sama sisi yang asimtotnya berimpit dengan sumbu-x dan sumbu-y.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi rotasi 45 derajat yang mengubah x'^2 - y'^2 = a^2 menjadi xy = a^2/2 = k.</li>
    <li>Penentuan letak cabang di kuadran I & III (k &gt; 0) atau kuadran II & IV (k &lt; 0) (Stewart et al., 2020).</li>
    <li>Koordinat puncak (+-sqrt(k), +-sqrt(k)) dan fokus (+-sqrt(2k), +-sqrt(2k)) untuk k &gt; 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan xy = k (k != 0) adalah hiperbola sama sisi yang asimtotnya berimpit dengan sumbu-x (y = 0) dan sumbu-y (x = 0). Untuk k &gt; 0, sumbu nyatanya adalah garis y = x, puncak di (sqrt(k), sqrt(k)) dan (-sqrt(k), -sqrt(k)), serta jarak pusat-puncak a = sqrt(2k) dan jarak pusat-fokus c = 2*sqrt(k).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis xy = k: (1) periksa tanda k: jika k &gt; 0 cabang di kuadran I & III dengan sumbu nyata y = x; jika k &lt; 0 cabang di kuadran II & IV dengan sumbu nyata y = -x, (2) hitung a = sqrt(2|k|) dan c = a*sqrt(2) = 2*sqrt(|k|), (3) tuliskan puncak di (+-sqrt(|k|), +-sqrt(|k|)) sesuai kuadran cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Analisis xy = 8. Karena k = 8 &gt; 0, cabang berada di kuadran I dan III dengan asimtot sumbu-x dan sumbu-y. Puncaknya (sqrt(8), sqrt(8)) = (2*sqrt(2), 2*sqrt(2)) dan (-2*sqrt(2), -2*sqrt(2)), sehingga a = sqrt(16) = 4, c = 4*sqrt(2), fokus di (+-4, +-4) (yakni (4,4) dan (-4,-4)), dan eksentrisitas e = sqrt(2). Latihan: Tentukan puncak, fokus, dan asimtot dari xy = -18.</p>

  <h4>Batas Cakupan</h4>
  <p>Penurunan matriks rotasi umum untuk sembarang sudut theta dibahas secara sistematis pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 13.E dengan bentuk grafik fungsi rasional aljabar serta menyiapkan pemahaman suku silang xy di Bab 15 (Stewart et al., 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira puncak xy = 8 adalah (8, 1) atau lupa bahwa dalam sistem terotasi 45 derajat nilai a = sqrt(2k), bukan sqrt(k).</p>

  </details>

  <details>
  <summary><h3>D. Variasi bukaan dan pusat bergeser</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada konversi persamaan hiperbola terurai Ax^2 + Cy^2 + Dx + Ey + F = 0 (dengan AC &lt; 0) ke bentuk baku tergeser berpusat C(h, k).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan umum hiperbola tanpa suku xy ke bentuk standar tergeser dan menentukan arah bukaan (horizontal vs vertikal) serta kasus degenerasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk baku tergeser: (x-h)^2/a^2 - (y-k)^2/b^2 = 1 dan (y-k)^2/a^2 - (x-h)^2/b^2 = 1.</li>
    <li>Teknik melengkapkan kuadrat dengan faktor negatif yang sangat rawan kesalahan tanda (Abramson et al., 2021).</li>
    <li>Uji konstanta K = 0 yang memerosotkan hiperbola menjadi sepasang garis berpotongan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Ax^2 + Cy^2 + Dx + Ey + F = 0 dengan AC &lt; 0 (A dan C berlawanan tanda) menghasilkan hiperbola berpusat C(h, k) bila hasil pelengkapan kuadrat A(x-h)^2 + C(y-k)^2 = K memenuhi K != 0. Tanda K menentukan sumbu mana yang akhirnya menjadi suku positif setelah pembagian oleh K.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi hati-hati: (1) kelompokkan suku-x dan suku-y, faktorkan A dan C (termasuk tanda minusnya), (2) lengkapi kuadrat dalam kurung dan tambahkan hasil kali faktor luar ke ruas kanan, (3) bagi kedua ruas dengan K: jika K = 0, persamaan merosot menjadi dua garis berpotongan; jika K != 0, periksa suku mana yang berkoefisien positif setelah dibagi K.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah 9x^2 - 4y^2 - 36x - 24y + 36 = 0. Kelompokkan: 9(x^2 - 4x) - 4(y^2 + 6y) = -36 -&gt; 9(x - 2)^2 - 4(y + 3)^2 = -36 + 9(4) - 4(9) = -36. Bagi -36: -(x - 2)^2/4 + (y + 3)^2/9 = 1, yaitu (y + 3)^2/9 - (x - 2)^2/4 = 1. Pusatnya (2, -3), terbuka vertikal (atas-bawah) dengan a = 3, b = 2! Latihan: Analisis 4x^2 - 9y^2 - 16x + 18y + 7 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan hiperbola tergeser yang memiliki suku silang Bxy dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas variasi bentuk dari Bab 13 dan Subbab 14.A–14.C sebelum studi kasus persamaan tertukar di Subbab 14.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan arah bukaan hanya dari tanda A dan C sebelum membagi dengan K—pada contoh di atas A &gt; 0 dan C &lt; 0, tetapi karena K = -36 negatif, bukaan akhirnya justru vertikal!</p>

  </details>

  <details>
  <summary><h3>E. Contoh persamaan tertukar</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perbandingan langsung tiga variasi persamaan hiperbola dengan angka 9 dan 16 yang tertukar tanda atau posisi penyebutnya.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara tepat unsur-unsur dari x^2/9 - y^2/16 = 1, y^2/16 - x^2/9 = 1, dan y^2/9 - x^2/16 = 1.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan (1) x^2/9 - y^2/16 = 1 vs (2) y^2/16 - x^2/9 = 1 (pasangan sekawan).</li>
    <li>Perbandingan (1) x^2/9 - y^2/16 = 1 vs (3) y^2/9 - x^2/16 = 1 (pencerminan y = x).</li>
    <li>Tabel ringkasan puncak, fokus, asimtot, dan eksentrisitas ketiga kurva (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menukar tanda ruas kiri menghasilkan hiperbola sekawan (asimtot dan c tetap, puncak bertukar), sedangkan menukar variabel x dan y menghasilkan pencerminan terhadap garis y = x (nilai a, b, c, e tetap, gradien asimtot membalik menjadi kebalikannya).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perbandingan: (1) tulis masing-masing dalam bentuk baku = +1, (2) catat a dari suku positif dan b dari suku negatif, (3) susun tabel 4 kolom berisi orientasi, puncak, fokus, dan asimtot untuk memverifikasi perbedaan tiap operasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bandingkan H1: x^2/9 - y^2/16 = 1, H2: y^2/16 - x^2/9 = 1, dan H3: y^2/9 - x^2/16 = 1. H1 memiliki a=3, b=4, c=5, puncak (+-3,0), asimtot y = +-(4/3)x, e = 5/3. H2 (sekawan H1) memiliki a=4, b=3, c=5, puncak (0,+-4), asimtot tetap y = +-(4/3)x, e = 5/4. H3 (pencerminan H1) memiliki a=3, b=4, c=5, puncak (0,+-3), asimtot y = +-(3/4)x, e = 5/3. Latihan: Gambarkan ketiga kurva dalam dua bidang koordinat terpisah untuk melihat perbedaan H2 dan H3.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perbandingan dengan elips yang memiliki penyebut 9 dan 16.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 tentang hiperbola sebelum masuk ke bentuk umum derajat dua seluruh irisan kerucut di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap H2 (sekawan) dan H3 (pencerminan) sebagai kurva yang sama hanya karena keduanya terbuka ke atas dan ke bawah.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Irisan kerucut dalam bentuk umum</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan parabola, elips, lingkaran, dan hiperbola dalam satu persamaan umum derajat dua, serta menguraikan teknik menghilangkan suku silang xy melalui rotasi sumbu.</p>

  <details>
  <summary><h3>A. Bentuk umum derajat dua</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada struktur persamaan polinomial derajat dua dalam dua variabel dan pengelompokan bagian kuadratik, linear, dan konstanta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan bentuk umum Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0 dan mengidentifikasi keenam koefisiennya dari persamaan sembarang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan umum: Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0 dengan (A, B, C) != (0, 0, 0).</li>
    <li>Pemisahan bentuk kuadratik (Ax^2 + Bxy + Cy^2), bagian linear (Dx + Ey), dan konstanta F.</li>
    <li>Representasi matriks simetris x^T M x + K^T x + F = 0 untuk bentuk kuadratik (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan umum derajat dua dua variabel berbentuk Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0, dengan koefisien real dan tidak semua A, B, C bernilai nol secara bersamaan (jika A = B = C = 0, persamaannya merosot menjadi garis lurus).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi: (1) pindahkan seluruh suku ke ruas kiri dan samakan ruas kanan dengan nol, (2) urutkan suku: x^2, xy, y^2, x, y, konstanta, (3) baca A, B, C, D, E, F beserta tandanya (gunakan 0 jika suatu suku tidak muncul).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan persamaan 3x^2 - 5y^2 = 4xy - 7x + 12. Pindahkan ke ruas kiri: 3x^2 - 4xy - 5y^2 + 7x + 0y - 12 = 0. Maka A = 3, B = -4, C = -5, D = 7, E = 0, F = -12. Matriks kuadratiknya [[3, -2], [-2, -5]]. Latihan: Identifikasi koefisien A sampai F dari y^2 + 6xy - 8x + 4y = 9.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis permukaan kuadrik tiga variabel (Ax^2 + By^2 + Cz^2 + ...) berada di luar cakupan irisan kerucut bidang ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh persamaan bab-bab sebelumnya ke satu bentuk induk dan menyiapkan penafsiran peran koefisien pada Subbab 15.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil koefisien B/2 sebagai B (karena terbiasa dengan matriks simetris) atau salah membaca tanda koefisien yang masih berada di ruas kanan.</p>

  </details>

  <details>
  <summary><h3>B. Mengenali koefisien kunci</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada peran geometris masing-masing kelompok koefisien: (A, C) untuk penskalaan, B untuk rotasi sumbu, (D, E) untuk translasi, dan F untuk ukuran/degenerasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi efek perubahan tiap koefisien (B, D, E, F) terhadap orientasi, posisi pusat/puncak, dan ukuran kurva.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran B != 0 sebagai indikator sumbu kurva miring (tidak sejajar sumbu koordinat).</li>
    <li>Peran D dan E sebagai penggeser pusat/puncak dari titik asal (0,0) saat B = 0.</li>
    <li>Peran F sebagai penentu skala kurva atau pemerosotan menjadi titik/garis/kosong (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0: koefisien A, B, C menentukan jenis dan orientasi kurva; B = 0 menandakan sumbu simetri sejajar sumbu koordinat; jika B = 0 dan D = E = 0, kurva berpusat di (0,0) (untuk elips/hiperbola); konstanta F mengatur ukuran atau degenerasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur inspeksi cepat sebelum menghitung: (1) cek apakah B = 0 atau B != 0 (perlu rotasi atau cukup translasi), (2) cek apakah salah satu A atau C bernilai nol (bila B = 0, mengarah ke parabola), (3) cek tanda A dan C (sama tanda -&gt; tipe elips; berlawanan -&gt; tipe hiperbola).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inspeksi 2x^2 + 5y^2 - 12x + 20y + 18 = 0 memberi B = 0 (tidak perlu rotasi), A = 2 dan C = 5 bertanda sama dan tak sama (tipe elips), serta D, E != 0 (pusat tidak di asal). Sebaliknya, x^2 - 4xy + y^2 - 6 = 0 memiliki B = -4 != 0 sehingga sumbunya miring dan wajib dirotasi. Latihan: Prediksi transformasi apa saja (rotasi dan/atau translasi) yang dibutuhkan untuk 4x^2 + 4xy + y^2 - 10x + 5 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Nilai eksak uji diskriminan B^2 - 4AC untuk seluruh kasus dibahas mendalam pada Bab 16.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi intuisi diagnostik dari Subbab 15.A dan memandu langkah penghapusan suku silang pada Subbab 15.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira D = E = 0 pada parabola selalu berarti puncak di (0,0); misal y^2 = 4x + 8 tetap memiliki E = 0 namun puncaknya di (-2, 0) karena D = -4 dan F = -8.</p>

  </details>

  <details>
  <summary><h3>C. Memindahkan suku silang</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penurunan dan penerapan rumus rotasi sumbu koordinat untuk mengeliminasi suku silang Bxy.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut rotasi theta melalui cot(2*theta) = (A - C)/B dan mentransformasikan persamaan ke sistem (X, Y) tanpa suku XY.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan rotasi sumbu: x = X cos(theta) - Y sin(theta) dan y = X sin(theta) + Y cos(theta).</li>
    <li>Penurunan syarat koefisien B' = (C - A) sin(2*theta) + B cos(2*theta) = 0 -&gt; cot(2*theta) = (A - C)/B.</li>
    <li>Pemilihan sudut lancip 0 &lt; theta &lt; pi/2 dan penggunaan identitas setengah sudut bila 2*theta tidak istimewa (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rotasi sumbu koordinat berlawanan arah jarum jam sebesar sudut theta (0 &lt; theta &lt; pi/2) didefinisikan oleh x = X cos(theta) - Y sin(theta) dan y = X sin(theta) + Y cos(theta). Suku silang XY hilang (B' = 0) apabila cot(2*theta) = (A - C) / B (untuk B != 0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eliminasi suku silang: (1) hitung cot(2*theta) = (A - C)/B, (2) tentukan cos(2*theta) dengan memperhatikan tanda (jika cot(2*theta) &lt; 0 maka pi/2 &lt; 2*theta &lt; pi sehingga cos(2*theta) &lt; 0), (3) gunakan sin(theta) = sqrt((1 - cos(2*theta))/2) dan cos(theta) = sqrt((1 + cos(2*theta))/2), (4) substitusikan x, y ke persamaan awal dan verifikasi koefisien XY lenyap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diberikan 5x^2 - 6xy + 5y^2 - 8 = 0. Diperoleh A = 5, B = -6, C = 5, sehingga cot(2*theta) = (5 - 5)/(-6) = 0 -&gt; 2*theta = 90 derajat -&gt; theta = 45 derajat. Dengan cos(45) = sin(45) = 1/sqrt(2), substitusi x = (X - Y)/sqrt(2) dan y = (X + Y)/sqrt(2) menghasilkan 2X^2 + 8Y^2 = 8 -&gt; X^2/4 + Y^2/1 = 1 (elips). Latihan: Tentukan sin(theta) dan cos(theta) untuk mengeliminasi suku xy pada 7x^2 - 6*sqrt(3)xy + 13y^2 - 16 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagonalisasi ortogonal menggunakan nilai eigen matriks simetris dicatat sebagai metode alternatif aljabar linear, namun di sini diutamakan rumus sudut rotasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti teknis Bab 15 dan langsung diterapkan pada contoh campuran Subbab 15.D serta contoh bersuku silang Subbab 15.E (Stewart et al., 2020).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada cos(2*theta) saat A - C dan B berlawanan tanda, atau salah tanda pada matriks rotasi (menukar -Y sin theta dengan +Y sin theta).</p>

  </details>

  <details>
  <summary><h3>D. Contoh persamaan campuran</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus lengkap penyederhanaan persamaan umum tanpa suku silang (B = 0) yang masih memuat campuran suku kuadrat, linear, dan konstanta.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi persamaan campuran tanpa suku xy menjadi bentuk baku dan mengidentifikasi seluruh unsurnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi 4x^2 - 9y^2 - 16x - 54y - 101 = 0 menjadi bentuk baku hiperbola tergeser.</li>
    <li>Reduksi x^2 + 4x + 8y - 20 = 0 menjadi bentuk baku parabola tergeser.</li>
    <li>Verifikasi bahwa seluruh unsur (pusat/puncak, fokus, direktriks/asimtot) konsisten pada koordinat asli (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika B = 0 dan suku linear D, E muncul bersama A, C, persamaan dapat direduksi langsung melalui melengkapkan kuadrat tanpa perlu rotasi sumbu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan B = 0, (2) kelompokkan variabel berkuadrat, (3) lengkapi kuadrat sempurna, (4) tentukan jenis kurva dari tanda koefisien dan konstanta ruas kanan, (5) hitung unsur-unsur kurva.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sederhanakan 4x^2 - 9y^2 - 16x - 54y - 101 = 0. Kelompokkan: 4(x^2 - 4x) - 9(y^2 + 6y) = 101 -&gt; 4(x - 2)^2 - 9(y + 3)^2 = 101 + 16 - 81 = 36. Bagi 36: (x - 2)^2/9 - (y + 3)^2/4 = 1. Ini hiperbola horizontal berpusat (2, -3) dengan a = 3, b = 2, c = sqrt(13), asimtot y + 3 = +-(2/3)(x - 2). Latihan: Reduksi 16x^2 + 9y^2 - 64x + 54y + 1 = 0 dan tentukan koordinat kedua fokusnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup persamaan dengan B != 0 yang ditangani secara khusus pada Subbab 15.E.</p>

  <h4>Keterkaitan</h4>
  <p>Memantapkan keterampilan reduksi B = 0 sebelum menangani contoh penuh dengan suku silang pada Subbab 15.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa tanda suku pelengkap kuadrat pada koefisien negatif (misal -9(y + 3)^2 menambah -81 ke ruas kanan, bukan +81).</p>

  </details>

  <details>
  <summary><h3>E. Contoh dengan suku silang</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada studi kasus lengkap reduksi persamaan dengan suku silang Bxy != 0 disertai suku linear, melalui rotasi lalu translasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merotasi sumbu untuk menghilangkan suku xy, kemudian melengkapkan kuadrat pada sumbu baru (X, Y) dan memetakan kembali pusat/puncak ke koordinat (x, y).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus sudut tak-istimewa dengan cot(2*theta) = 7/24 (tripel Pythagoras 7-24-25).</li>
    <li>Kasus sudut istimewa pada parabola miring: x^2 + 2xy + y^2 + 4*sqrt(2)x - 4*sqrt(2)y = 0.</li>
    <li>Pemetaan balik koordinat puncak/fokus dari sistem (X, Y) ke sistem asli (x, y) (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mereduksi Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0 saat B != 0 dan D, E != 0: lakukan rotasi dulu agar menjadi A'X^2 + C'Y^2 + D'X + E'Y + F = 0, lalu lakukan translasi (melengkapkan kuadrat) dalam X dan Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur rotasi-lalu-translasi: (1) hitung theta dari cot(2*theta) = (A-C)/B, (2) substitusikan x, y dalam X, Y ke seluruh suku (termasuk Dx + Ey), (3) kumpulkan suku X^2, Y^2, X, Y dan pastikan koefisien XY = 0, (4) lengkapi kuadrat dalam X dan/atau Y, (5) ubah titik kunci (X_0, Y_0) kembali ke (x_0, y_0) memakai rumus rotasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reduksi x^2 + 2xy + y^2 + 4*sqrt(2)x - 4*sqrt(2)y = 0. Di sini A = C = 1, B = 2 -&gt; cot(2*theta) = 0 -&gt; theta = 45 derajat. Substitusi x = (X - Y)/sqrt(2), y = (X + Y)/sqrt(2): bagian kuadratik (x + y)^2 menjadi 2X^2, bagian linear menjadi 4(X - Y) - 4(X + Y) = -8Y. Jadi 2X^2 - 8Y = 0 -&gt; X^2 = 4Y (parabola dengan puncak (X,Y)=(0,0) dan fokus (X,Y)=(0,1)). Dalam koordinat asli, fokusnya x = -1/sqrt(2), y = 1/sqrt(2). Latihan: Reduksi x^2 + 4xy + y^2 - 6 = 0 menjadi bentuk baku dan tentukan jenis irisannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gambar kurva miring berskala presisi tinggi secara manual di luar penentuan sumbu baru dan titik puncaknya.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi dasar pembuktian invariansi diskriminan pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan translasi sebelum rotasi tanpa memperbarui suku linear, atau lupa mensubstitusikan x dan y ke bagian linear Dx + Ey saat merotasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Mengenali jenis irisan dari persamaan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan uji aljabar cepat menggunakan diskriminan B^2 - 4AC untuk mengklasifikasikan persamaan derajat dua menjadi parabola, elips, hiperbola, lingkaran, atau kasus degenerasi.</p>

  <details>
  <summary><h3>A. Uji diskriminan bentuk umum</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada definisi diskriminan bentuk umum Delta = B^2 - 4AC dan pembuktian sifat invariansinya terhadap rotasi sumbu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung diskriminan B^2 - 4AC dan membuktikan bahwa nilainya tidak berubah di bawah rotasi koordinat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus diskriminan kuadratik: B^2 - 4AC dan hubungannya dengan determinan matriks bentuk kuadratik.</li>
    <li>Pembuktian invariansi: B'^2 - 4A'C' = B^2 - 4AC setelah rotasi sudut theta (Stewart et al., 2020).</li>
    <li>Tabel keputusan tiga cabang utama (&lt; 0, = 0, &gt; 0) beserta catatan adanya kasus degenerasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Diskriminan persamaan derajat dua Ax^2 + Bxy + Cy^2 + Dx + Ey + F = 0 adalah besaran B^2 - 4AC. Besaran ini invarian terhadap translasi maupun rotasi sumbu koordinat: B'^2 - 4A'C' = B^2 - 4AC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah rotasi sehingga B' = 0, nilai diskriminan menjadi -4A'C' = B^2 - 4AC. Jadi: (1) jika B^2 - 4AC &lt; 0 maka A'C' &gt; 0 (bertanda sama, tipe elips), (2) jika B^2 - 4AC = 0 maka A'C' = 0 (salah satu nol, tipe parabola), (3) jika B^2 - 4AC &gt; 0 maka A'C' &lt; 0 (berlawanan tanda, tipe hiperbola).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 3x^2 - 6xy + 3y^2 + 2x - 5y + 1 = 0. Hitung B^2 - 4AC = (-6)^2 - 4(3)(3) = 36 - 36 = 0 -&gt; tipe parabola. Pada 2x^2 + 3xy - 2y^2 + 5 = 0, B^2 - 4AC = 9 - 4(2)(-2) = 25 &gt; 0 -&gt; tipe hiperbola. Latihan: Buktikan secara aljabar bahwa untuk x^2 + 4xy + y^2 - 6 = 0 sebelum rotasi dan hasil rotasinya 3X^2 - Y^2 - 6 = 0, nilai B^2 - 4AC dan B'^2 - 4A'C' sama-sama bernilai +12.</p>

  <h4>Batas Cakupan</h4>
  <p>Diskriminan B^2 - 4AC tidak dapat membedakan irisan tak-degenerasi dari kasus degenerasi secara sendirian; diperlukan uji tambahan lewat pemfaktoran atau determinan 3x3.</p>

  <h4>Keterkaitan</h4>
  <p>Mengabstraksikan hasil rotasi Bab 15 dan menjadi kerangka uji bagi empat kasus khusus di Subbab 16.B–16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar antara diskriminan irisan kerucut (B^2 - 4AC) dan diskriminan persamaan kuadrat satu variabel (b^2 - 4ac), atau lupa memasukkan tanda negatif pada A atau C.</p>

  </details>

  <details>
  <summary><h3>B. Kasus parabola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada klasifikasi B^2 - 4AC = 0, yang mencakup parabola tak-degenerasi serta tiga bentuk degenerasi (dua garis sejajar, satu garis rangkap, atau himpunan kosong).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan parabola sejati dari kasus degenerasinya ketika B^2 - 4AC = 0 terpenuhi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kuadrat sempurna pada bagian kuadratik: Ax^2 + Bxy + Cy^2 = (px + qy)^2 (atau minusnya).</li>
    <li>Parabola sejati terjadi bila bagian linear tidak sejajar dengan (px + qy) setelah rotasi.</li>
    <li>Tiga degenerasi B^2 - 4AC = 0: dua garis sejajar, satu garis berimpit, atau himpunan kosong (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila B^2 - 4AC = 0 (dengan A, B, C tidak semua nol), persamaan termasuk keluarga parabola. Jika setelah rotasi (atau langsung bila B = 0) salah satu variabel hanya muncul secara linear dengan koefisien tak nol, kurvanya adalah parabola sejati; jika variabel tersebut tidak muncul sama sekali, terbentuk dua garis sejajar, satu garis, atau himpunan kosong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kasus B^2 - 4AC = 0: (1) faktorkan bagian kuadratik menjadi k(px + qy)^2, (2) periksa apakah Dx + Ey merupakan kelipatan (px + qy): jika YA, substitusi u = px + qy menghasilkan persamaan kuadrat 1-variabel ku^2 + mu + F = 0 yang dapat memberi 2 garis sejajar (diskriminan &gt; 0), 1 garis (= 0), atau kosong (&lt; 0); jika TIDAK, kurva adalah parabola sejati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) x^2 - 4xy + 4y^2 - 6x + 12y + 8 = 0 memiliki B^2 - 4AC = 16 - 16 = 0. Bagian kuadratik (x - 2y)^2 dan bagian linear -6(x - 2y). Misalkan u = x - 2y: u^2 - 6u + 8 = 0 -&gt; (u - 2)(u - 4) = 0 -&gt; dua garis sejajar x - 2y = 2 dan x - 2y = 4! (2) Pada x^2 - 4xy + 4y^2 - 6x + 5y + 8 = 0, bagian linear bukan kelipatan (x - 2y), sehingga membentuk parabola sejati. Latihan: Tentukan apakah 4x^2 + 12xy + 9y^2 + 4x + 6y + 5 = 0 merupakan parabola sejati atau degenerasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik menggambar parabola miring secara detail karena sudah dicakup di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Merinci cabang pertama dari Subbab 16.A dan berpasangan dengan kasus elips pada Subbab 16.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan kurva sebagai parabola begitu melihat B^2 - 4AC = 0 tanpa mengecek apakah persamaannya bisa difaktorkan menjadi dua garis sejajar.</p>

  </details>

  <details>
  <summary><h3>C. Kasus elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada klasifikasi B^2 - 4AC &lt; 0, yang mencakup elips tak-degenerasi (dan lingkaran), titik tunggal, serta himpunan kosong.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan elips sejati dari titik tunggal dan himpunan kosong ketika B^2 - 4AC &lt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi B^2 - 4AC &lt; 0 menjamin A' dan C' bertanda sama setelah rotasi.</li>
    <li>Uji konstanta hasil pelengkapan kuadrat A'(X-h')^2 + C'(Y-k')^2 = K: K se-tanda dengan A' (elips), K = 0 (titik tunggal), K berlawanan tanda (kosong) (Thomas et al., 2018).</li>
    <li>Identifikasi cepat himpunan kosong dari jumlah kuadrat tak-negatif ditambah bilangan positif = 0.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika B^2 - 4AC &lt; 0, persamaan bertipe elips. Setelah mereduksi ke bentuk A'(X - h')^2 + C'(Y - k')^2 = K (dengan A', C' &gt; 0), kurva berupa elips nyata (atau lingkaran bila A' = C') jika K &gt; 0, titik tunggal jika K = 0, dan himpunan kosong jika K &lt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji cepat: (1) pastikan B^2 - 4AC &lt; 0, (2) bila B = 0, lengkapi kuadrat langsung untuk membaca K, (3) bila B != 0, rotasi dulu lalu lengkapi kuadrat (atau gunakan determinan matriks penuh 3x3), (4) simpulkan dari tanda K relatif terhadap A'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji x^2 + 2y^2 - 4x + 8y + 12 = 0. Diskriminan: 0 - 4(1)(2) = -8 &lt; 0 (tipe elips). Melengkapkan kuadrat: (x - 2)^2 + 2(y + 2)^2 = -12 + 4 + 8 = 0. Karena K = 0, persamaan hanya dipenuhi oleh satu titik tunggal (2, -2). Jika konstantanya +15 (bukan +12), diperoleh (x-2)^2 + 2(y+2)^2 = -3 &lt; 0 (himpunan kosong). Latihan: Tentukan jenis kurva dari 3x^2 - 2xy + 3y^2 - 8 = 0 dan 2x^2 + 5y^2 + 4x - 10y + 10 = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Syarat khusus lingkaran dalam B^2 - 4AC &lt; 0 dipisahkan ke Subbab 16.E.</p>

  <h4>Keterkaitan</h4>
  <p>Merinci cabang kedua dari Subbab 16.A dan berpasangan dengan kasus hiperbola pada Subbab 16.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut x^2 + 2y^2 + 5 = 0 sebagai elips hanya karena B^2 - 4AC = -8 &lt; 0, padahal tidak ada satu pun titik real yang memenuhinya.</p>

  </details>

  <details>
  <summary><h3>D. Kasus hiperbola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada klasifikasi B^2 - 4AC &gt; 0, yang mencakup hiperbola sejati maupun degenerasi sepasang garis berpotongan.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan hiperbola sejati dari sepasang garis berpotongan ketika B^2 - 4AC &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi B^2 - 4AC &gt; 0 menjamin A' dan C' berlawanan tanda.</li>
    <li>Degenerasi terjadi jika dan hanya jika ruas kiri dapat difaktorkan menjadi dua faktor linear (px + qy + r)(sx + ty + u) = 0.</li>
    <li>Perlu dicatat bahwa B^2 - 4AC &gt; 0 tidak pernah menghasilkan himpunan kosong atau titik tunggal (Stewart et al., 2020).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila B^2 - 4AC &gt; 0, persamaan bertipe hiperbola. Setelah direduksi menjadi A'(X - h')^2 - |C'|(Y - k')^2 = K (dengan A' &gt; 0), kurva adalah hiperbola sejati jika K != 0, dan merosot menjadi dua garis lurus yang berpotongan di (h', k') jika K = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) pastikan B^2 - 4AC &gt; 0, (2) jika B = 0, lengkapi kuadrat untuk memeriksa apakah K = 0, (3) alternatif untuk B != 0: uji pemfaktoran atau hitung determinan matriks 3x3 [[A, B/2, D/2], [B/2, C, E/2], [D/2, E/2, F]]; jika determinan = 0, persamaan merosot menjadi dua garis berpotongan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji x^2 - 3xy + 2y^2 + x - y = 0. Diskriminan B^2 - 4AC = (-3)^2 - 4(1)(2) = 1 &gt; 0. Faktorkan bagian kuadratik: (x - y)(x - 2y) + (x - y) = 0 -&gt; (x - y)(x - 2y + 1) = 0. Ini adalah dua garis berpotongan x = y dan x - 2y + 1 = 0, bukan hiperbola sejati! Latihan: Tentukan apakah x^2 - 4y^2 - 6x + 16y - 7 = 0 membentuk hiperbola sejati atau dua garis berpotongan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sudut perpotongan dua garis degenerasi secara terpisah dari teori asimtot.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga kasus diskriminan utama dari Subbab 16.A sebelum menutup dengan lingkaran di Subbab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira K &lt; 0 pada kasus hiperbola menghasilkan himpunan kosong seperti pada elips; pada hiperbola, K &lt; 0 hanya menukar arah bukaan cabang.</p>

  </details>

  <details>
  <summary><h3>E. Lingkaran sebagai irisan khusus</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada syarat aljabar lengkap agar persamaan umum derajat dua merepresentasikan lingkaran nyata di dalam keluarga elips B^2 - 4AC &lt; 0.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan syarat B = 0, A = C != 0, serta D^2 + E^2 - 4AF &gt; 0 untuk mengidentifikasi lingkaran dan eksentrisitas nolnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat perlu: B = 0 dan A = C != 0 (sehingga B^2 - 4AC = -4A^2 &lt; 0).</li>
    <li>Syarat cukup ukuran nyata: D^2 + E^2 - 4AF &gt; 0 setelah dinormalisasi ke x^2 + y^2 + dx + ey + f = 0.</li>
    <li>Penafsiran lingkaran sebagai elips dengan a = b, c = 0, dan eksentrisitas e = 0 (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran adalah kasus khusus dari keluarga elips (B^2 - 4AC &lt; 0) yang memenuhi B = 0, A = C != 0, serta memiliki jari-jari kuadrat positif: r^2 = (D^2 + E^2 - 4AF) / (4A^2) &gt; 0. Eksentrisitas lingkaran bernilai e = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji lingkaran: (1) periksa B = 0 dan A = C != 0, (2) bagi seluruh persamaan dengan A agar menjadi x^2 + y^2 + (D/A)x + (E/A)y + F/A = 0, (3) hitung K_r = (D/2A)^2 + (E/2A)^2 - F/A, (4) lingkaran nyata jika K_r &gt; 0 (dengan jari-jari sqrt(K_r)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 3x^2 + 3y^2 - 12x + 18y + 15 = 0. Di sini B = 0 dan A = C = 3. Bagi 3: x^2 + y^2 - 4x + 6y + 5 = 0 -&gt; (x - 2)^2 + (y + 3)^2 = -5 + 4 + 9 = 8 &gt; 0. Terbukti ini lingkaran berpusat (2, -3) berjari-jari sqrt(8) = 2*sqrt(2). Latihan: Untuk nilai k berapa persamaan 2x^2 + 2y^2 - 8x + 12y + k = 0 merepresentasikan lingkaran nyata?</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat tali busur dan garis singgung lingkaran tidak diulang karena telah dituntaskan pada Buku 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menjembatani kembali ke kasus irisan mendatar Bab 1.B sebelum beralih ke representasi parametrik di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap persamaan berkoefisien A = C dan B = 0 pasti lingkaran nyata tanpa mengecek apakah jari-jari kuadratnya positif.</p>

  </details>

  <details>
  <summary><h3>F. Matriks determinan dan peta keputusan klasifikasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penggunaan determinan matriks simetris 3x3 untuk membedakan irisan tak-degenerasi dan degenerasi secara seragam tanpa harus merotasi sumbu terlebih dahulu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung determinan 3x3 Delta_3 dari bentuk umum dan memadukannya dengan B^2 - 4AC menjadi peta keputusan klasifikasi lengkap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Matriks simetris penuh Q = [[A, B/2, D/2], [B/2, C, E/2], [D/2, E/2, F]].</li>
    <li>Kaidah determinan: det(Q) = 0 menandakan irisan degenerasi; det(Q) != 0 menandakan irisan sejati (Stewart et al., 2020).</li>
    <li>Alur keputusan dua langkah: cek det(Q) lalu cek B^2 - 4AC.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks bentuk umum irisan kerucut adalah matriks simetris 3x3 Q dengan entri diagonal (A, C, F) dan entri luar diagonal (B/2, D/2, E/2). Determinan det(Q) = ACF + BDE/4 - (C D^2 + A E^2 + F B^2)/4 bersifat invarian terhadap rotasi dan translasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur peta keputusan: (1) hitung det(Q): bila det(Q) = 0 maka kurva degenerasi (garis berpotongan jika B^2-4AC &gt; 0; garis sejajar/rangkap/kosong jika = 0; titik jika &lt; 0), (2) bila det(Q) != 0 maka kurva sejati, dan cek (A+C)*det(Q) &lt; 0 untuk memastikan elips nyata (bukan himpunan kosong).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji 2x^2 + 4xy + 2y^2 - 6x - 6y + 4 = 0. Matriks Q = [[2, 2, -3], [2, 2, -3], [-3, -3, 4]]. Karena baris 1 dan baris 2 identik, det(Q) = 0! Dengan B^2 - 4AC = 16 - 16 = 0, langsung terdeteksi kasus degenerasi: 2(x+y)^2 - 6(x+y) + 4 = 0 -&gt; (x+y-1)(x+y-2) = 0 (dua garis sejajar). Latihan: Hitung det(Q) untuk x^2 + 2xy + y^2 - 8x + 8y = 0 dan simpulkan jenisnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap invariansi det(Q) menggunakan sifat determinan transformasi ortogonal dicatat sebagai rujukan aljabar linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan kriteria aljabar paling ringkas sebelum beralih ke persamaan parametrik pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira det(Q) != 0 pada B^2 - 4AC &lt; 0 sudah pasti elips nyata; tetap perlu memeriksa tanda (A+C)*det(Q) &lt; 0 agar bukan elips imajiner (himpunan kosong).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Persamaan parametrik irisan kerucut</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan representasi parametrik untuk elips, parabola, dan hiperbola, konversi balik ke persamaan Cartesius dengan pelestarian domain, serta evaluasi lintasan berbasis parameter.</p>

  <details>
  <summary><h3>A. Parameter sudut pada elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada parameterisasi trigonometrik elips x = h + a cos(t), y = k + b sin(t) dan makna geometris sudut eksentrik t.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan parametrik elips berpusat (h,k) dengan arah tempuh tertentu serta membedakan parameter t dari sudut polar theta.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi standar berlawanan arah jarum jam: x(t) = h + a cos(t), y(t) = k + b sin(t), 0 &lt;= t &lt; 2*pi.</li>
    <li>Perbedaan sudut eksentrik t dengan sudut polar theta di pusat (tan(theta) = (b/a) tan(t) saat pusat di asal) (Thomas et al., 2018).</li>
    <li>Pembalikan arah lintasan (searah jarum jam) atau pergeseran titik awal menggunakan cos/sin tertukar.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elips horizontal (x-h)^2/a^2 + (y-k)^2/b^2 = 1 diparameterisasi oleh x(t) = h + a cos(t), y(t) = k + b sin(t) untuk t in [0, 2*pi). Parameter t disebut sudut eksentrik (eccentric anomaly), yang hanya sama dengan sudut polar pusat theta apabila a = b (lingkaran).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur parameterisasi: (1) baca pusat (h, k), semi-sumbu mendatar r_x, dan semi-sumbu tegak r_y, (2) untuk gerak berlawanan jarum jam mulai dari puncak kanan (h + r_x, k), tetapkan x = h + r_x cos(t) dan y = k + r_y sin(t), (3) untuk gerak searah jarum jam, ganti tanda y menjadi y = k - r_y sin(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Parameterisasi elips (x - 1)^2/25 + (y + 2)^2/9 = 1 berlawanan jarum jam dimulai dari (6, -2): x(t) = 1 + 5 cos(t), y(t) = -2 + 3 sin(t), 0 &lt;= t &lt; 2*pi. Pada t = pi/3, titiknya (1 + 2,5, -2 + 1,5*sqrt(3)) = (3,5, -2 + 2,598). Perhatikan bahwa sudut garis dari pusat (1, -2) ke titik ini memiliki tan(theta) = 2,598 / 2,5 approx 1,039 (theta approx 46,1 derajat != 60 derajat). Latihan: Buat parameterisasi elips x^2/16 + y^2/36 = 1 yang bergerak searah jarum jam dimulai dari (0, 6) pada t = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan panjang busur elips dari bentuk parametrik memerlukan integral eliptik dan tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengawali Bab 17 dengan parameterisasi kurva tertutup dan berlanjut ke kurva terbuka parabola pada Subbab 17.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira parameter t adalah sudut antara jari-jari vektor pusat-ke-titik dengan sumbu-x positif (tertukar antara sudut eksentrik t dan sudut polar theta).</p>

  </details>

  <details>
  <summary><h3>B. Parameter pada parabola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada parameterisasi polinomial rasional parabola tanpa fungsi trigonometri serta penentuan orientasi gerak sepanjang kurva.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan parametrik parabola berpuncak asal maupun tergeser serta menentukan arah gerak titik saat parameter t bertambah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi bebas pecahan: x(t) = h + p t^2, y(t) = k + 2p t untuk (y-k)^2 = 4p(x-h).</li>
    <li>Parameterisasi grafik fungsi: x(t) = t, y(t) = k + (t - h)^2 / (4p) untuk (x-h)^2 = 4p(y-k) (Stewart et al., 2020).</li>
    <li>Arah lintasan saat t bergerak dari -infinity ke +infinity dan pembatasan segmen kurva dengan interval [t_1, t_2].</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parabola (y - k)^2 = 4p(x - h) dapat diparameterisasi secara polinomial sebagai x(t) = h + p t^2, y(t) = k + 2p t (t in R), sedangkan parabola vertikal (x - h)^2 = 4p(y - k) oleh x(t) = h + 2p t, y(t) = k + p t^2 (atau x = t, y = k + (t-h)^2/(4p)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) identifikasi puncak (h, k) dan parameter p, (2) pilih pasangan x(t), y(t) sehingga ruas kiri kuadrat (2pt)^2 tepat sama dengan 4p(pt^2), (3) uji dua nilai t berurutan (misal t = 0 dan t = 1) untuk menandai arah panah lintasan pada kurva.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk parabola (y - 3)^2 = 8(x + 1), diperoleh h = -1, k = 3, dan p = 2. Parameterisasinya x(t) = -1 + 2t^2, y(t) = 3 + 4t. Saat t = -1 titik berada di (1, -1); saat t = 0 di puncak (-1, 3); saat t = 1 di (1, 7) — lintasan bergerak dari kuadran IV naik menuju kuadran I. Latihan: Susun parameterisasi polinomial untuk x^2 = -12(y - 2) dan tentukan interval t agar kurva hanya mencakup busur dengan -6 &lt;= x &lt;= 6.</p>

  <h4>Batas Cakupan</h4>
  <p>Parameterisasi gerak proyektil fisika dengan waktu t dan percepatan gravitasi g merupakan kasus khusus parabola vertikal yang diserahkan ke konteks terapan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi parameterisasi elips (Subbab 17.A) dan menyiapkan perbandingan dengan parameterisasi hiperbola pada Subbab 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah panah orientasi ketika membalik tanda parameter (misal t diganti -t membalik arah tempuh pada kurva yang sama).</p>

  </details>

  <details>
  <summary><h3>C. Parameter pada hiperbola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada dua sistem parameterisasi hiperbola: fungsi trigonometri (sec t, tan t) dan fungsi hiperbolik (cosh u, sinh u).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan parameterisasi trigonometrik dan hiperbolik untuk hiperbola serta menjelaskan cakupan cabangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi trigonometrik: x = h + a sec(t), y = k + b tan(t) untuk t != pi/2, 3pi/2.</li>
    <li>Cakupan cabang: -pi/2 &lt; t &lt; pi/2 menghasilkan cabang kanan; pi/2 &lt; t &lt; 3pi/2 menghasilkan cabang kiri (Abramson et al., 2021).</li>
    <li>Parameterisasi hiperbolik: x = h +- a cosh(u), y = k + b sinh(u) (u in R) untuk memilih satu cabang secara bersih tanpa diskontinuitas.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hiperbola horizontal (x-h)^2/a^2 - (y-k)^2/b^2 = 1 dapat diparameterisasi oleh x(t) = h + a sec(t), y(t) = k + b tan(t) (dengan sec^2 t - tan^2 t = 1) yang mencakup kedua cabang pada t in [0, 2*pi) \ {pi/2, 3pi/2}, atau oleh x(u) = h + a cosh(u), y(u) = k + b sinh(u) (dengan cosh^2 u - sinh^2 u = 1) yang menggambarkan cabang kanan secara kontinu untuk u in R.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemilihan parameter: (1) letakkan suku sec(t) atau cosh(u) pada variabel yang bertanda positif dalam persamaan baku, (2) letakkan tan(t) atau sinh(u) pada variabel yang bertanda negatif, (3) jika hanya satu cabang yang dimodelkan (seperti lintasan terbang-lintas pesawat ruang angkasa), gunakan cosh(u) dan sinh(u) dengan tanda + atau -.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y^2/16 - x^2/9 = 1, suku positif adalah y, sehingga x(t) = 3 tan(t) dan y(t) = 4 sec(t). Pada -pi/2 &lt; t &lt; pi/2, sec(t) &gt;= 1 sehingga menghasilkan cabang atas (y &gt;= 4); pada pi/2 &lt; t &lt; 3pi/2, sec(t) &lt;= -1 menghasilkan cabang bawah (y &lt;= -4). Untuk cabang atas saja, pakai x(u) = 3 sinh(u), y(u) = 4 cosh(u). Latihan: Buat parameterisasi trigonometrik dan hiperbolik (cabang kiri) untuk (x - 2)^2/4 - (y + 1)^2/25 = 1.</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat kalkulus turunan/integral fungsi hiperbolik tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tiga jenis irisan kerucut parametrik (Subbab 17.A–17.C) dan menjadi bahan konversi balik pada Subbab 17.D (Abramson et al., 2021).</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan sec(t) pada variabel yang salah (misal x = a sec(t), y = b tan(t) untuk y^2/a^2 - x^2/b^2 = 1), atau lupa bahwa cosh(u) &gt;= 1 hanya menghasilkan satu cabang kecuali diberi tanda +-.</p>

  </details>

  <details>
  <summary><h3>D. Mengubah ke bentuk Cartesius</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada eliminasi parameter t (atau u) menggunakan identitas aljabar dan trigonometri sambil menjaga kendala domain dan rentang awal.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan parametrik menjadi persamaan Cartesius serta menuliskan batasan domain yang muncul dari interval parameter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi parameter trigonometrik melalui cos^2(t) + sin^2(t) = 1 dan sec^2(t) - tan^2(t) = 1.</li>
    <li>Eliminasi parameter polinomial lewat substitusi t langsung.</li>
    <li>Pelestarian batasan domain: misal x = cos^2(t), y = sin^2(t) hanya membentuk segmen garis, atau x = 3 cos(t), y = 2 sin(t) untuk 0 &lt;= t &lt;= pi hanya setengah elips (Thomas et al., 2018).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Eliminasi parameter mengubah pasangan (x(t), y(t)) menjadi F(x, y) = 0. Langkah wajibnya adalah menyertakan batasan domain dan rentang dari interval t agar himpunan titik persamaan Cartesius tepat sama dengan kurva parametriknya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur konversi balik: (1) isolasi cos(t) dan sin(t) (atau sec(t) dan tan(t)) lalu kuadratkan dan jumlahkan/kurangkan sesuai identitas, (2) untuk parameter polinomial, nyatakan t dari persamaan linear lalu substitusikan ke persamaan lainnya, (3) evaluasi rentang x(t) dan y(t) pada batas interval t yang diberikan dan cantumkan sebagai syarat pertidaksamaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Eliminasi parameter dari x = 2 + 4 cos(t), y = -1 + 3 sin(t) untuk pi/2 &lt;= t &lt;= 3pi/2. Diperoleh (x - 2)/4 = cos(t) dan (y + 1)/3 = sin(t). Kuadratkan dan jumlahkan: (x - 2)^2/16 + (y + 1)^2/9 = 1. Karena pi/2 &lt;= t &lt;= 3pi/2 berarti cos(t) &lt;= 0, maka x &lt;= 2 — kurva hanyalah setengah elips bagian kiri! Latihan: Ubah x = 1 + 2 sec(t), y = 3 + 5 tan(t) (0 &lt;= t &lt; pi/2) ke bentuk Cartesius lengkap dengan syarat domain dan rentangnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup eliminasi parameter untuk kurva transenden non-kerucut seperti sikloid atau spiral.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman dua arah dari Subbab 17.A–17.C dan menyiapkan perhitungan titik evaluasi pada Subbab 17.E (Thomas et al., 2018).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus batasan interval t saat menulis persamaan Cartesius, sehingga setengah elips atau satu kuadran parabola tergambar sebagai kurva penuh.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung titik dari parameter</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada evaluasi koordinat titik, jarak ke fokus, dan pelacakan perubahan posisi pada nilai parameter tertentu.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koordinat titik pada irisan kerucut dari nilai parameter t, menentukan jaraknya ke fokus, dan mengurutkan lintasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi tabel titik (t, x(t), y(t)) pada sudut-sudut istimewa dan nilai t rasional.</li>
    <li>Penghitungan nilai parameter t yang bersesuaian dengan suatu titik target (x_0, y_0) pada kurva.</li>
    <li>Pengecekan jarak ke fokus langsung dari koordinat hasil evaluasi parameter (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap nilai t dalam domain parameter, pasangan (x(t), y(t)) menghasilkan satu titik unik pada irisan kerucut. Sebaliknya, menentukan nilai t dari titik (x_0, y_0) harus memenuhi kedua persamaan x(t) = x_0 dan y(t) = y_0 secara simultan (memperhatikan kuadran pada fungsi trigonometri).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur dua arah: (1) maju: substitusikan t ke x(t) dan y(t), lalu cek apakah hasil memenuhi bentuk Cartesius; (2) mundur: cari kandidat t dari salah satu persamaan (misal arccos memberi dua sudut pada [0, 2*pi)), lalu pilih kandidat yang cocok dengan tanda y(t).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Diketahui elips parametrik x(t) = 5 cos(t), y(t) = 4 sin(t) dengan 0 &lt;= t &lt; 2*pi (fokus di (+-3, 0)). Pada t = 2pi/3: x = -2,5 dan y = 2*sqrt(3) approx 3,464. Sebaliknya, titik (-4, -2,4) memberi cos(t) = -0,8 dan sin(t) = -0,6, sehingga t berada di kuadran III (t = pi + arccos(0,8) approx 3,785 rad). Latihan: Untuk parabola x(t) = 3t^2, y(t) = 6t, hitung posisi pada t = -2, t = 0,5, dan tentukan nilai t saat kurva melewati (27, -18).</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan vektor kecepatan (dx/dt, dy/dt) dan percepatan hanya disinggung sebatas arah gerak; turunan vektor rinci menjadi materi kalkulus vektor.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menyiapkan alat komputasi titik yang dipakai pada simulasi kasus rekayasa Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memecahkan x(t) = x_0 dengan arccos tanpa mengecek tanda y(t), sehingga keliru memilih sudut di kuadran I/II padahal titiknya di kuadran III/IV.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus orbit dan reflektor</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengintegrasikan seluruh teori irisan kerucut (parabola, elips, hiperbola, koordinat polar, dan sifat pantulan) ke dalam lima kajian kasus rekayasa dan astrodinamika nyata.</p>

  <details>
  <summary><h3>A. Menaksir orbit satelit</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada pemodelan orbit transfer geostasioner (GTO) satelit komunikasi mengelilingi Bumi menggunakan parameter perigee, apogee, dan hukum Kepler.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung semi-mayor, semi-minor, eksentrisitas, jarak fokus, dan perbandingan kelajuan satelit pada orbit transfer geostasioner.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi ketinggian di atas permukaan Bumi (h_p, h_a) menjadi jarak radial dari pusat Bumi dengan R_E = 6.371 km.</li>
    <li>Perhitungan orbit GTO standar: h_p = 200 km, h_a = 35.786 km (orbit geostasioner) (Curtis, 2014).</li>
    <li>Evaluasi persamaan orbit elips Cartesius dan kecepatan di perigee vs apogee memakai mu_Bumi = 398.600 km^3/s^2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk satelit mengorbit Bumi (jari-jari rata-rata R_E = 6.371 km, mu = 398.600 km^3/s^2), jarak radial dihitung dari pusat massa Bumi (salah satu fokus): r_p = R_E + h_p dan r_a = R_E + h_a. Selanjutnya a = (r_p + r_a)/2 dan e = (r_a - r_p)/(r_a + r_p).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur analisis orbit satelit: (1) tambahkan R_E = 6.371 km ke h_p dan h_a untuk mendapat r_p dan r_a, (2) hitung a = (r_p + r_a)/2 dan c = (r_a - r_p)/2, (3) hitung e = c/a dan b = sqrt(a^2 - c^2), (4) hitung kelajuan perigee v_p = sqrt(mu*(2/r_p - 1/a)) dan apogee v_a = sqrt(mu*(2/r_a - 1/a)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Orbit transfer geostasioner memiliki h_p = 200 km dan h_a = 35.786 km. Maka r_p = 6.571 km dan r_a = 42.157 km. Diperoleh a = (6.571 + 42.157)/2 = 24.364 km, c = 17.793 km, e = 17.793 / 24.364 approx 0,7303, dan b = sqrt(a^2 - c^2) approx 16.642 km. Kelajuan di perigee v_p approx 10,25 km/s, jauh lebih cepat daripada di apogee v_a approx 1,60 km/s (rasio 6,42 kali). Latihan: Hitung a, e, dan rasio kelajuan untuk satelit cuaca berorbit h_p = 500 km dan h_a = 1.500 km.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan koreksi delta-v manuver pembakaran roket dan gangguan atmosfer (drag) berada di luar lingkup geometri dasar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan langsung konsep Bab 11 ke rekayasa satelit buatan dan bersinergi dengan penafsiran data orbit pada Subbab 18.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ketinggian permukaan h_p dan h_a langsung sebagai r_p dan r_a tanpa menambahkan jari-jari Bumi R_E = 6.371 km.</p>

  </details>

  <details>
  <summary><h3>B. Merancang reflektor parabola</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada perancangan teknik konsentrator surya parabolik (parabolic solar concentrator) mencakup dimensi bukaan, posisi penerima, serta verifikasi kesamaan panjang lintasan sinar.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun spesifikasi desain reflektor parabola untuk pemanas surya atau antena berdaya tinggi dari syarat diameter dan posisi fokus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Spesifikasi konsentrator surya berdiameter D = 4,0 m dengan jarak fokus desain p = 1,5 m.</li>
    <li>Penghitungan kedalaman piringan d = D^2/(16p), koordinat tepi, dan rasio f/D.</li>
    <li>Verifikasi sudut buka tepi terhadap fokus dan konsistensi panjang lintasan gelombang (Abramson et al., 2021).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada perancangan reflektor parabola x^2 = 4py berdiameter D dan jarak fokus p, kedalaman piringan memenuhi d = D^2 / (16p). Rasio f/D = p/D mengatur apakah titik fokus berada di dalam (f/D &lt; 0,25) atau di depan bidang tepi (f/D &gt; 0,25).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain: (1) tetapkan target D dan posisi fokus aman p (atau kedalaman maks d), (2) hitung parameter yang tersisa lewat D^2 = 16pd, (3) periksa posisi fokus terhadap bidang bukaan (p - d), (4) verifikasi sifat pantul dengan menghitung panjang lintasan acuan y_0 + p di pusat dan di tepi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah konsentrator surya berdiameter D = 4,0 m dirancang dengan penerima panas berada di p = 1,5 m di atas dasar cermin. Persamaannya x^2 = 6y (-2 &lt;= x &lt;= 2). Kedalaman cerminnya d = 16 / (16 * 1,5) = 2/3 approx 0,667 m. Rasio f/D = 1,5 / 4,0 = 0,375, sehingga penerima berada 0,833 m di depan bidang tepi. Dari bidang gelombang y_0 = 3 m, sinar di tepi (2, 2/3) menempuh (3 - 2/3) + sqrt(2^2 + (2/3 - 1,5)^2) = 2,333 + 2,167 = 4,5 m = y_0 + p. Latihan: Rancang ulang dimensi cermin jika kedalaman dibatasi maksimal d = 0,5 m dengan D = 4,0 m tetap.</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan termodinamika perpindahan panas, efisiensi reflektivitas cermin, dan sistem pelacak matahari tidak dibahas di sini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas studi kasus Bab 6 ke desain teknik penuh dengan verifikasi lintasan dan dibedakan dari reflektor elips pada Subbab 18.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira piringan yang lebih dalam selalu lebih baik; piringan terlalu dalam (f/D &lt; 0,25) memperbesar sudut datang di tepi dan memperlebar bayangan penerima.</p>

  </details>

  <details>
  <summary><h3>C. Memilih bentuk lensa elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sifat pantulan optik dan akustik elips—setiap berkas dari satu fokus dipantulkan tepat menuju fokus kedua—dalam aplikasi ruang bisik (whispering gallery) dan pemecah batu ginjal (litotripsi).</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan ruang/reflektor berbentuk elips dari dimensi panjang dan lebarnya, lalu menentukan posisi tepat kedua fokus untuk pemusatan gelombang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat pantulan elips: garis singgung di P membentuk sudut sama dengan PF_1 dan PF_2 (Stewart et al., 2020).</li>
    <li>Pemodelan ruang bisik setengah elips: panjang bentang 2a, tinggi puncak b, posisi pendengar dan pembisik di (+-c, 0).</li>
    <li>Aplikasi medis reflektor elipsoidal (litotripsi ESWL): sumber gelombang kejut di F_1 dan target batu ginjal di F_2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan sifat pantulan elips, setiap gelombang yang dipancarkan dari fokus F_1 dan memantul pada dinding elips menempuh jarak total konstan PF_1 + PF_2 = 2a sehingga tiba sefasa dan terpusat di fokus F_2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain ruang/reflektor elips: (1) tetapkan bentang penuh 2a dan tinggi/lebar tengah b (atau 2b), (2) susun persamaan x^2/a^2 + y^2/b^2 = 1, (3) hitung pergeseran fokus dari pusat c = sqrt(a^2 - b^2), (4) tempatkan sumber dan penerima pada jarak c di kiri-kanan pusat (atau berjarak a - c dari dinding ujung).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah galeri bisik berbentuk setengah elips memiliki panjang lantai 2a = 30 m (a = 15 m) dan tinggi langit-langit di tengah b = 9 m. Maka c = sqrt(15^2 - 9^2) = 12 m. Dua orang dapat berbisik dan saling mendengar jelas jika berdiri 12 m dari tengah ruangan (atau 15 - 12 = 3 m dari dinding ujung masing-masing), dan setiap suara menempuh jarak tepat 2a = 30 m. Latihan: Sebuah reflektor litotripsi berpenampang elips panjang sumbu mayor 24 cm dan sumbu minor 16 cm; berapa jarak antara elektroda sumber (F_1) dan target (F_2)?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks bias pembiasan lensa kaca optik (hukum Snellius pada lensa tipis); fokus di sini adalah sifat pantulan cermin/dinding elips.</p>

  <h4>Keterkaitan</h4>
  <p>Mengontraskan fungsi pemusatan dua-titik pada elips terhadap fungsi pemusatan berkas sejajar pada parabola (Subbab 18.B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan sumber dan penerima di titik puncak (+-a, 0) alih-alih di fokus (+-c, 0), atau menghitung tinggi ruangan penuh 2b saat hanya setengah elips di atas lantai yang dibangun.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan data orbit</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada penentuan jenis lintasan irisan kerucut (elips, parabola lepas, atau hiperbola terbang-lintas) dari data pengamatan polar (r, theta) atau kecepatan di periapsis.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merekonstruksi persamaan polar r = ep / (1 + e cos theta), menghitung eksentrisitas dari dua atau tiga titik pengamatan, dan mengklasifikasikan jenis orbitnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk polar seragam irisan kerucut: r = ep / (1 + e cos theta) dengan fokus di pusat gravitasi.</li>
    <li>Penentuan jenis lintasan dari eksentrisitas: 0 &lt;= e &lt; 1 (elips terikat), e = 1 (parabola lepas), e &gt; 1 (hiperbola terbang-lintas) (Bate et al., 1971).</li>
    <li>Klasifikasi cepat dari perbandingan laju periapsis v_p terhadap laju lepas v_esc = sqrt(2 mu / r_p).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam koordinat polar dengan satu fokus di kutub (0,0) dan direktriks x = p, seluruh irisan kerucut mengikuti persamaan tunggal r(theta) = ep / (1 + e cos theta). Dari dua data sudut (misal r_p pada theta = 0 dan r_90 pada theta = pi/2), diperoleh e = r_90 / r_p - 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tafsir data pengamatan: (1) catat jarak periapsis r_p = r(0) = ep/(1+e) dan jarak pada theta = pi/2 yaitu r_90 = ep, (2) hitung eksentrisitas e = (r_90 / r_p) - 1, (3) klasifikasikan: jika e &lt; 1 benda mengorbit periodik (elips); jika e = 1 benda tepat mencapai kecepatan lepas (parabola); jika e &gt; 1 benda hanya melintas satu kali (hiperbola).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Wahana pengamat mencatat objek antarbintang memiliki jarak terdekat ke Matahari r_p = 0,25 AU (pada theta = 0) dan jarak r_90 = 0,55 AU saat theta = 90 derajat. Maka e = (0,55 / 0,25) - 1 = 2,2 - 1 = 1,2 &gt; 1. Persamaan polarnya r = 0,55 / (1 + 1,2 cos theta). Karena e = 1,2 &gt; 1, objek ini berada pada lintasan hiperbola dan akan meninggalkan Tata Surya selamanya. Latihan: Tentukan jenis lintasan dan persamaan polarnya jika r(0) = 2 AU dan r(pi) = 6 AU.</p>

  <h4>Batas Cakupan</h4>
  <p>Penentuan elemen orbit 3D penuh seperti inklinasi dan bujur titik naik tidak dibahas karena fokus pada bidang orbit 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan persamaan polar dari Bab 11 dengan klasifikasi eksentrisitas seluruh irisan kerucut, sebelum membuat keputusan desain terpadu pada Subbab 18.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus e = (r_a - r_p)/(r_a + r_p) saat data kedua berada di theta = pi/2 (latus rektum) alih-alih di theta = pi (aphelion), atau mengira e &gt; 1 masih berupa orbit tertutup.</p>

  </details>

  <details>
  <summary><h3>E. Menyimpulkan bentuk terbaik</h3></summary>

  <p><strong>Catatan:</strong> Fokus pada sintesis kriteria pemilihan antara lingkaran, parabola, elips, dan hiperbola untuk memecahkan masalah desain rekayasa dan navigasi.</p>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis irisan kerucut yang paling tepat untuk suatu kebutuhan teknis (pemusatan sinar sejajar, transfer antar-titik, atau pelacakan selisih jarak/waktu) dan membenarkan pilihannya secara matematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria parabola (e = 1): mengubah berkas sejajar &lt;-&gt; satu titik fokus (antena satelit, lampu sorot, teleskop pemantul).</li>
    <li>Kriteria elips (0 &lt; e &lt; 1): memindahkan gelombang dari fokus F_1 ke fokus F_2 atau memodelkan orbit terikat tertutup (litotripsi, ruang bisik, satelit).</li>
    <li>Kriteria hiperbola (e &gt; 1): lokus selisih jarak/waktu tiba dua stasiun (sistem navigasi TDOA/LORAN, lintasan terbang-lintas gravitasi, cermin sekunder Cassegrain) (Curtis, 2014).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan irisan kerucut terbaik bergantung pada invarian geometris yang dibutuhkan masalah: parabola untuk kesejajaran terhadap satu fokus (e = 1), elips untuk jumlah jarak tetap antar dua fokus atau lintasan tertutup (0 &lt;= e &lt; 1), dan hiperbola untuk selisih jarak tetap atau lintasan terbuka dua cabang (e &gt; 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keputusan desain: (1) identifikasi sifat fisis/geometris yang harus konstan (sudut datang sejajar, jumlah jarak/waktu, atau selisih jarak/waktu), (2) petakan ke definisi lokus masing-masing kurva, (3) periksa syarat batas domain dan posisi fokus, (4) susun model persamaan baku beserta parameter ukurannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam sistem pelacakan darurat laut, dua menara penerima A dan B berjarak 100 km menerima sinyal kapal dengan selisih waktu tiba konstan setara jarak 60 km (kapal lebih dekat ke B). Karena yang konstan adalah selisih jarak |PA - PB| = 60 km &lt; 100 km, posisi kapal pasti terletak pada cabang hiperbola (a = 30 km, c = 50 km, b = 40 km) yang membungkus menara B: x^2/900 - y^2/1600 = 1 (x &gt;= 30). Latihan: Bandingkan dan tentukan kurva terbaik beserta persamaannya untuk: (a) menara pendingin berpenampang garis lurus-melengkung dengan leher menyempit, dan (b) kolektor surya garis memanjang.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini merangkum pilihan model geometris pada tingkat blueprint dan tidak masuk ke simulasi elemen hingga atau CAD.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab buku Irisan Kerucut dengan mengikat kembali Bab 1–17 ke dalam kerangka pengambilan keputusan terapan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan bentuk parabola pada kasus yang memiliki dua titik fokus berhingga (seperti litotripsi) atau memakai elips pada kasus selisih waktu tiba sinyal (TDOA).</p>

  </details>

</details>

<h2>Daftar Pustaka</h2>

<ul>
  <li>Abramson, J., Falduto, V., Gross, R., Lippman, D., Rasmussen, M., Norwood, R., Belloit, N., Whipple, H., Magnier, J.-M., &amp; Fernandez, C. (2021). <em>Precalculus 2e</em> (Chapter 10: Analytic Geometry). OpenStax, Rice University. ISBN 978-1-711494-00-5. <a href="https://openstax.org/books/precalculus-2e/pages/10-introduction-to-analytic-geometry">https://openstax.org/books/precalculus-2e/pages/10-introduction-to-analytic-geometry</a></li>
  <li>Apostol, T. M. (1967). <em>Calculus, Vol. 1: One-Variable Calculus, with an Introduction to Linear Algebra</em> (2nd ed., Sections 13.22–13.24: Conic Sections and Dandelin Spheres). John Wiley &amp; Sons.</li>
  <li>Bate, R. R., Mueller, D. D., &amp; White, J. E. (1971). <em>Fundamentals of Astrodynamics</em> (Chapter 1: Two-Body Orbital Mechanics). Dover Publications.</li>
  <li>Curtis, H. D. (2014). <em>Orbital Mechanics for Engineering Students</em> (3rd ed.). Butterworth-Heinemann.</li>
  <li>Stewart, J., Clegg, D. K., &amp; Watson, S. (2020). <em>Calculus: Early Transcendentals</em> (9th ed., Sections 10.5–10.6: Conic Sections and Conic Sections in Polar Coordinates). Cengage Learning. ISBN 978-1-337-61392-7.</li>
  <li>Thomas, G. B., Jr., Hass, J., Heil, C., &amp; Weir, M. D. (2018). <em>Thomas' Calculus</em> (14th ed., Sections 11.6–11.7: Conic Sections and Conics in Polar Coordinates). Pearson. ISBN 978-0-13-443898-6.</li>
</ul>
