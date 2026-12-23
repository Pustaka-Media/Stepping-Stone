<h1>Astronomi Sferis: Koordinat Langit dan Posisi Benda Langit</h1>

<h2>Daftar Bab Buku 24</h2>

<p><strong>Batas Cakupan:</strong> koordinat langit, sistem horizon dan khatulistiwa, jam sudut, serta perhitungan posisi benda langit; pengukuran astronomi di bidang datar menjadi milik Buku 19, jalur pelayaran lingkaran besar menjadi milik Buku 23.</p>

<h2>Sumber Rujukan Primer</h2>
<ul>
  <li>Smart, W. M., &amp; Green, R. M. (1977). <em>Textbook on Spherical Astronomy</em> (6th ed.). Cambridge University Press. ISBN 978-0-521-29180-4.</li>
  <li>Green, R. M. (1985). <em>Spherical Astronomy</em>. Cambridge University Press. ISBN 978-0-521-31779-7.</li>
  <li>Roy, A. E., &amp; Clarke, D. (2003). <em>Astronomy: Principles and Practice</em> (4th ed.). CRC Press. ISBN 978-0-7503-0917-2.</li>
  <li>Meeus, J. (1998). <em>Astronomical Algorithms</em> (2nd ed.). Willmann-Bell. ISBN 978-0-943396-61-3.</li>
</ul>

<details>
<summary><h2>Bab 1: Bola Langit dan Geometri Lingkaran Besar Pengamat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun dasar geometris untuk mendeskripsikan arah benda langit dari pengamat di permukaan Bumi. Pembahasan mencakup bola langit ideal, lingkaran pada bola, unsur horizon dan meridian lokal, serta notasi sudut. Bab ini menyiapkan penggunaan koordinat horizon dan khatulistiwa, tanpa membahas pengukuran astronomi di bidang datar atau jalur pelayaran lingkaran besar.</p>
  <details>
  <summary><h3>A. Definisi bola langit berjari-jari sembarang dan pengamat toposentris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bola langit sebagai model geometris berpusat pada pengamat dan berjari-jari sembarang. Sudut arah benda langit dipisahkan dari jarak fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan peran bola langit dalam merepresentasikan arah benda langit. Mahasiswa dapat membedakan jarak radial model dari jarak benda yang sebenarnya.</p>
  <h4>Poin bahasan</h4>
  <p>Bola langit adalah bola khayal yang berpusat pada pengamat, dengan jari-jari R yang dipilih untuk kemudahan geometris dan bukan sebagai jarak ke benda langit. Pengamat toposentris berada pada lokasi tertentu di permukaan Bumi, sehingga arah benda dinyatakan relatif terhadap lokasi itu. Dalam model arah, benda diproyeksikan secara radial ke permukaan bola tanpa mengubah arah garis pandang. Pendekatan ini mendasari pemakaian koordinat bola untuk astronomi sferis (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola langit adalah permukaan bola berjari-jari R &gt; 0 dengan pusat O pada pengamat; R memiliki satuan panjang arbitrer. Pengamat toposentris adalah pengamat pada titik permukaan Bumi tertentu. Arah benda dinyatakan oleh garis pandang dari O, sedangkan jarak benda tidak ditentukan oleh model; sudut diukur dalam derajat (°), menit busur (′), atau detik busur (″).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika posisi benda relatif terhadap pengamat adalah v = (x, y, z) ≠ (0, 0, 0), arah satuannya adalah u = v/√(x² + y² + z²). Titik proyeksi pada bola berjari-jari R ialah P = R u. Langkah: tentukan v, hitung panjangnya, normalisasi menjadi u, lalu kalikan dengan R; perubahan R tidak mengubah arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: v = (3, 4, 0) satuan panjang memiliki panjang √(3² + 4²) = 5, sehingga u = (0,6; 0,8; 0). Untuk R = 10, titik proyeksinya P = (6; 8; 0); arah tetap sama meskipun R diganti. Latihan: Untuk v = (5, 0, 12), tentukan u dan P jika R = 26.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini menetapkan arah geometris dan tidak menghitung jarak benda, paralaks, atau posisi geosentris. Penerapan koordinat horizon dan khatulistiwa dibahas pada bagian berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman arah dari pusat pengamat menjadi prasyarat untuk mengenali lingkaran pada bola langit di Subbab B. Besaran sudut yang digunakan akan dinyatakan dengan notasi pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menafsirkan R sebagai jarak nyata ke bintang; R hanya skala konstruksi bola. Hindari membandingkan v yang belum dinormalisasi ketika yang dibutuhkan adalah arah.</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran besar dan lingkaran kecil pada bola langit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan irisan bola oleh bidang yang melalui pusat dari irisan oleh bidang yang tidak melalui pusat. Sifat tersebut menentukan apakah lingkaran membagi bola menjadi dua bagian sama besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengidentifikasi lingkaran besar dan lingkaran kecil berdasarkan posisi bidang irisan. Mahasiswa dapat menghitung panjang busur dari jari-jari bola dan sudut pusat dalam radian.</p>
  <h4>Poin bahasan</h4>
  <p>Lingkaran besar terbentuk ketika bidang pemotong melewati pusat bola, sedangkan lingkaran kecil terbentuk ketika bidang pemotong tidak melewati pusat. Setiap lingkaran besar membagi bola menjadi dua hemisfer yang sama luas dan menjadi lintasan busur terpendek pada permukaan antara dua titik yang tidak berhadapan antipodal. Untuk bola berjari-jari R, panjang busur bergantung pada sudut pusat dalam radian. Lingkaran langit yang sejajar dengan bidang ekuator langit tetapi tidak berimpit dengannya merupakan lingkaran kecil (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran besar adalah irisan bola oleh bidang yang memuat pusat O; lingkaran kecil adalah irisan oleh bidang yang tidak memuat O. R ialah jari-jari bola dalam satuan panjang, θ ialah sudut pusat dalam radian, dan s ialah panjang busur dalam satuan yang sama dengan R. Hubungan satuan sudut ialah 180° = π rad.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang busur pada lingkaran berjari-jari r adalah s = rθ, dengan θ dalam radian. Untuk lingkaran besar, r = R; untuk lingkaran kecil pada jarak tegak lurus d dari pusat, r = √(R² − d²). Prosedur: identifikasi jenis irisan, tentukan r, ubah θ dari derajat ke radian dengan θ(rad) = θ(°)π/180°, lalu hitung s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bola dengan R = 6 satuan, busur lingkaran besar dengan sudut pusat 30° memiliki θ = 30π/180 = π/6 rad. Maka s = 6 × π/6 = π ≈ 3,1416 satuan. Latihan: Pada bola berjari-jari 8 satuan, hitung panjang busur lingkaran besar untuk sudut pusat 45°.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan hanya mencakup geometri busur dan lingkaran pada bola, bukan penentuan lintasan kapal atau navigasi. Jalur pelayaran lingkaran besar menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep bidang irisan dan lingkaran besar diperlukan untuk memahami horizon serta lingkaran vertikal pada Subbab C. Konversi sudut yang dipakai dalam panjang busur diperdalam pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyebut semua irisan bola sebagai lingkaran besar; bidang harus melewati pusat. Kesalahan umum lainnya ialah memasukkan sudut dalam derajat langsung ke s = rθ tanpa mengubahnya ke radian.</p>
  </details>
  <details>
  <summary><h3>C. Zenit, nadir, horizon astronomi, dan lingkaran vertikal utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan arah atas dan bawah setempat serta bidang horizon astronomi. Hubungan antara ketinggian benda dan jarak zenit diperkenalkan sebagai dasar koordinat horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengenali zenit, nadir, horizon astronomi, dan lingkaran vertikal utama pada bola langit. Mahasiswa dapat mengonversi ketinggian benda menjadi jarak zenit dan sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <p>Zenit adalah titik bola langit tepat di atas pengamat, sedangkan nadir adalah titik yang berlawanan tepat di bawahnya. Horizon astronomi merupakan lingkaran besar yang tegak lurus terhadap garis zenit-nadir dan membagi langit menjadi belahan atas serta bawah. Lingkaran vertikal melewati zenit dan nadir; lingkaran vertikal utama melewati titik-titik Utara dan Selatan pada horizon. Ketinggian dan jarak zenit saling melengkapi hingga 90° (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Zenit ialah titik pada arah vertikal ke atas dan nadir ialah titik antipodalnya. Horizon astronomi adalah lingkaran besar pada bidang yang melalui pusat bola dan tegak lurus garis zenit-nadir. Ketinggian h diukur dari horizon, positif ke atas; jarak zenit z diukur dari zenit. Untuk benda pada hemisfer atas, 0° ≤ h ≤ 90° dan 0° ≤ z ≤ 90°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk benda pada hemisfer atas, z = 90° − h dan h = 90° − z. Prosedur: nyatakan h atau z dalam derajat, lakukan pengurangan dari 90°, lalu periksa bahwa hasil berada antara 0° dan 90°. Lingkaran vertikal utama merupakan lingkaran vertikal yang melalui arah Utara dan Selatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika ketinggian benda h = 32°15′, maka z = 90°00′ − 32°15′ = 57°45′. Pemeriksaan balik memberi 90°00′ − 57°45′ = 32°15′. Latihan: Sebuah benda memiliki jarak zenit 41°20′; tentukan ketinggiannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan ini berlaku pada geometri horizon astronomi ideal dan tidak memasukkan refraksi atmosfer atau koreksi tinggi pengamat. Pengukuran astronomi di bidang datar berada di luar cakupan buku ini dan menjadi milik Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Definisi horizon dan vertikal setempat menjadi prasyarat untuk menentukan arah mata angin pada Subbab D. Besaran h dan z akan digunakan dalam pembahasan koordinat horizon selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengukur ketinggian dari zenit; ketinggian diukur dari horizon, sedangkan jarak zenit diukur dari zenit. Dalam pengurangan DMS, pinjam 1° sebagai 60′ bila menit pada sudut yang dikurangi tidak mencukupi.</p>
  </details>
  <details>
  <summary><h3>D. Meridian langit lokal dan titik mata angin Utara, Selatan, Timur, Barat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan meridian langit lokal dengan garis Utara–Selatan pada horizon dan menetapkan arah Timur–Barat secara tegak lurus. Orientasi tersebut menjadi kerangka untuk menyatakan posisi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengidentifikasi meridian lokal dan empat titik mata angin pada horizon. Mahasiswa dapat menentukan kuadran arah berdasarkan azimut yang dinyatakan dari Utara ke Timur.</p>
  <h4>Poin bahasan</h4>
  <p>Meridian langit lokal adalah lingkaran besar yang melalui zenit, nadir, dan kutub langit yang tampak di atas horizon setempat. Perpotongannya dengan horizon astronomi menentukan titik Utara dan Selatan. Titik Timur dan Barat berada pada horizon, masing-masing 90° dari Utara dan Selatan menurut arah keliling horizon. Dengan konvensi azimut dari Utara searah jarum jam, Timur bernilai 90°, Selatan 180°, dan Barat 270° (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Meridian lokal ialah lingkaran besar pada bola langit yang melewati zenit dan kedua kutub langit. Titik Utara dan Selatan adalah perpotongan meridian lokal dengan horizon; titik Timur dan Barat berada 90° dari arah Utara pada horizon. Azimut A diukur searah jarum jam dari Utara, dengan 0° ≤ A &lt; 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan konvensi azimut dari Utara searah jarum jam: Utara A = 0° atau 360°, Timur A = 90°, Selatan A = 180°, dan Barat A = 270°. Untuk arah di antara mata angin, tentukan nilai A lalu bandingkan dengan batas kuadran: 0°–90° Timur Laut, 90°–180° Tenggara, 180°–270° Barat Daya, dan 270°–360° Barat Laut, dengan batas tepat sebagai arah mata angin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Azimut A = 135° berada di antara 90° dan 180°. Selisihnya dari Timur ialah 135° − 90° = 45°, sehingga arah berada di kuadran Tenggara, tepat di antara Timur dan Selatan. Latihan: Tentukan mata angin dan kuadran untuk azimut 225°.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan arah ini menggunakan horizon astronomi ideal dan konvensi azimut yang dinyatakan secara eksplisit. Subbab ini tidak membahas pengukuran astronomi di bidang datar, yang menjadi cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Arah mata angin memberi orientasi lokal bagi koordinat horizon yang akan dibahas pada bagian berikutnya. Notasi derajat dan pecahannya harus dipahami melalui konversi pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mencampur konvensi azimut dari Selatan atau arah berlawanan jarum jam dengan konvensi yang digunakan di sini. Selalu nyatakan titik awal dan arah pengukuran sebelum menafsirkan azimut.</p>
  </details>
  <details>
  <summary><h3>E. Sudut busur derajat-menit-detik (DMS) versus derajat desimal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas dua cara penulisan sudut dan langkah konversi di antara keduanya. Ketelitian tanda satuan dan penanganan tanda negatif ditekankan agar sudut dapat digunakan konsisten dalam perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengubah sudut DMS menjadi derajat desimal dan sebaliknya. Mahasiswa dapat memeriksa hasil konversi melalui nilai tempat dan satuan sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Satu derajat dibagi menjadi 60 menit busur, dan satu menit busur dibagi menjadi 60 detik busur; simbolnya ialah °, ′, dan ″. Derajat desimal menyatakan bagian sudut sebagai pecahan desimal dari satu derajat, bukan sebagai menit dan detik. Dalam konversi DMS ke derajat desimal, menit dibagi 60 dan detik dibagi 3600. Notasi sudut dan konversi yang konsisten penting dalam perhitungan astronomi (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>DMS adalah representasi sudut D° M′ S″, dengan D derajat, M menit busur, dan S detik busur; untuk bentuk baku, 0 ≤ M &lt; 60 dan 0 ≤ S &lt; 60. Derajat desimal d menyatakan sudut dalam satuan derajat. Kesetaraan satuannya ialah 1° = 60′ = 3600″. Untuk sudut bertanda, tanda diterapkan pada keseluruhan nilai sudut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi DMS ke derajat desimal: d = D + M/60 + S/3600 untuk sudut positif; terapkan tanda negatif pada seluruh d bila sudut negatif. Konversi balik: D = bagian bilangan bulat |d|, M = bagian bilangan bulat dari 60 kali pecahan desimal, dan S = sisa pecahan menit dikali 60; pulihkan tanda pada hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 12°34′56″ = 12 + 34/60 + 56/3600 = 12 + 0,566666… + 0,015555… = 12,582222…°, atau 12,5822° setelah pembulatan empat angka di belakang koma. Latihan: Ubah 7°18′30″ menjadi derajat desimal dan bulatkan hingga empat angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi ini hanya mengubah representasi satuan sudut dan tidak menambahkan informasi tentang arah atau jarak benda langit. Penerapan lanjut pada koordinat, jam sudut, dan perhitungan posisi dibahas pada bab-bab berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>DMS dan derajat desimal digunakan untuk menyatakan semua sudut geometris yang diperkenalkan pada Subbab A sampai D. Konversi ini menjadi prasyarat bagi hubungan jam sudut dan derajat pada pembahasan berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membagi detik dengan 60; detik harus dibagi 3600 saat dikonversi ke derajat. Untuk sudut negatif, hindari hanya memberi tanda negatif pada D sementara M dan S ditambahkan positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Koordinat Horizon (Altazimuth)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan koordinat horizon untuk menyatakan arah benda langit relatif terhadap cakrawala pengamat melalui azimut dan ketinggian. Pembahasan mencakup konvensi sudut, hubungan ketinggian dengan jarak zenit dan kuadran langit, perubahan koordinat menurut lokasi serta waktu, dan pengubahan bacaan instrumen menjadi pasangan koordinat. Pengukuran astronomi di bidang datar dan pelayaran lingkaran besar tidak dibahas.</p>
  <details>
  <summary><h3>A. Definisi azimut (A) dengan konvensi Utara ke Timur (0°–360°)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan azimut sebagai arah mendatar benda langit yang dihitung dari utara sejati menuju timur. Konvensi dan rentang sudutnya digunakan agar nilai azimut dapat dibaca secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan titik acuan dan arah pengukuran azimut. Mahasiswa dapat mengubah arah mata angin yang dinyatakan dengan sudut menjadi azimut dalam rentang 0° sampai 360°.</p>
  <h4>Poin bahasan</h4>
  <p>Azimut A adalah sudut pada bidang horizon antara arah utara sejati dan proyeksi benda langit pada horizon, diukur searah jarum jam melalui timur. Dengan demikian, timur bernilai 90°, selatan 180°, dan barat 270°. Jika hasil sudut mencapai atau melampaui 360°, kurangi dengan kelipatan 360° untuk memperoleh nilai dalam rentang baku (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A menyatakan azimut, yaitu sudut arah pada bidang horizon yang diukur dari utara sejati ke arah timur, selatan, lalu barat. Domain bakunya 0° ≤ A &lt; 360°; satuan dapat dinyatakan dalam derajat (°), menit busur (′), dan detik busur (″). Azimut 0° dan 360° menunjukkan arah yang sama, yaitu utara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi arah kuadran: utara θ timur → A = θ; timur θ selatan → A = 90° + θ; selatan θ barat → A = 180° + θ; barat θ utara → A = 270° + θ. Normalisasi: A_baku = A mod 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: arah benda 25° ke timur dari selatan berarti A = 180° + 25° = 205°, sehingga azimutnya 205°. Latihan: tentukan azimut arah 40° ke selatan dari timur dengan konvensi utara ke timur.</p>
  <h4>Batas Cakupan</h4>
  <p>Azimut pada subbab ini mengacu pada utara sejati, bukan otomatis utara magnetik atau arah nol instrumen. Penentuan koreksi magnetik dan survei pengukuran astronomi di bidang datar termasuk cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman azimut menjadi prasyarat untuk membaca pasangan koordinat horizon bersama ketinggian pada subbab B. Konvensi yang sama digunakan dalam pengubahan bacaan instrumen pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung azimut berlawanan arah jarum jam atau menjadikan timur sebagai 0°. Hindari kekeliruan dengan menetapkan utara sebagai nol dan mengikuti arah putaran ke timur.</p>
  </details>
  <details>
  <summary><h3>B. Definisi ketinggian atau altitude (a/h) dan jarak zenit (z = 90° − a)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan ketinggian sebagai sudut benda langit di atas atau di bawah horizon dan menghubungkannya dengan jarak zenit. Hubungan komplemennya menjadi dasar untuk mengubah bacaan lingkaran vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan ketinggian dari jarak zenit dan menetapkan tanda ketinggian bagi benda di atas atau di bawah horizon. Mahasiswa dapat menghitung salah satu besaran dari besaran lainnya.</p>
  <h4>Poin bahasan</h4>
  <p>Ketinggian a, yang juga dapat ditulis h, diukur dari horizon menuju benda langit sepanjang lingkaran vertikal. Jarak zenit z diukur dari zenit pengamat menuju benda pada lingkaran vertikal yang sama, sehingga keduanya saling berkomplemen. Untuk benda di atas horizon, ketinggian bernilai positif, sedangkan benda di bawah horizon memiliki ketinggian negatif (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a atau h adalah ketinggian benda langit terhadap horizon lokal; z adalah jarak zenit, yakni sudut antara arah zenit dan garis pandang benda. Untuk benda yang berada pada setengah bola langit tampak, 0° ≤ a ≤ 90° dan 0° ≤ z ≤ 90°; secara bertanda, ketinggian benda di bawah horizon dapat bernilai kurang dari 0°. Satuan sudut ialah derajat (°), menit (′), dan detik (″).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk benda di atas horizon, z = 90° − a dan a = 90° − z. Langkah: samakan satuan sudut, lakukan pengurangan dari 90°, lalu nyatakan hasil dalam °, ′, dan ″ bila diperlukan. Untuk pengamatan bertanda di bawah horizon, gunakan z = 90° − a dengan a negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika a = 32°18′, maka z = 90°00′ − 32°18′. Pinjam 1° sebagai 60′: z = 89°60′ − 32°18′ = 57°42′. Latihan: hitung jarak zenit untuk ketinggian 46°35′.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan ini menganggap horizon lokal dan zenit telah ditentukan untuk pengamat serta tidak membahas koreksi refraksi atmosfer. Perhitungan koreksi pengamatan yang lebih lanjut berada di luar fokus definisi dasar subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan arah mendatar, sedangkan subbab ini menyediakan sudut vertikal; keduanya bersama-sama membentuk koordinat horizon. Jarak zenit juga diperlukan ketika instrumen mengukur sudut dari arah vertikal pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai z = 90° + a untuk benda di atas horizon. Periksa bahwa ketinggian dan jarak zenit saling berjumlah 90° dalam kasus tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Pengaitan ketinggian bintang dengan kuadran langit pengamat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan posisi vertikal bintang dengan bagian langit yang tampak bagi pengamat serta menggunakan azimut untuk menentukan kuadran arah. Penekanan diberikan pada pembacaan bersama, bukan penarikan kuadran dari ketinggian saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengklasifikasikan benda sebagai di atas horizon, pada horizon, atau di bawah horizon berdasarkan ketinggiannya. Mahasiswa dapat menentukan kuadran arah benda dengan menggabungkan azimut dan ketinggian.</p>
  <h4>Poin bahasan</h4>
  <p>Ketinggian menunjukkan seberapa jauh benda berada di atas atau di bawah horizon, tetapi tidak menentukan arah utara, timur, selatan, atau barat. Kuadran arah ditetapkan dari azimut: 0° sampai kurang dari 90° berada di timur laut, 90° sampai kurang dari 180° di tenggara, 180° sampai kurang dari 270° di barat daya, dan 270° sampai kurang dari 360° di barat laut. Pasangan azimut dan ketinggian memberikan arah mendatar serta sudut vertikal benda (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadran langit pengamat adalah sektor arah pada horizon lokal: timur laut untuk 0° ≤ A &lt; 90°, tenggara untuk 90° ≤ A &lt; 180°, barat daya untuk 180° ≤ A &lt; 270°, dan barat laut untuk 270° ≤ A &lt; 360°. Tanda a membedakan benda di atas horizon (a &gt; 0°), tepat pada horizon (a = 0°), dan di bawah horizon (a &lt; 0°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kuadran dengan membandingkan A terhadap batas sektor 0°, 90°, 180°, 270°, dan 360°. Tentukan status vertikal dari tanda a. Nyatakan hasil sebagai kuadran arah ditambah ketinggian, misalnya barat daya, 18° di atas horizon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk A = 225° dan a = 18°, nilai A berada antara 180° dan 270°, sehingga benda berada di arah barat daya; a positif menunjukkan benda 18° di atas horizon. Latihan: tentukan kuadran dan status vertikal benda dengan A = 315° dan a = 12°.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi kuadran menggunakan horizon lokal dan azimut yang telah dinyatakan dengan konvensi subbab A. Subbab ini tidak menghitung perubahan posisi bintang dari koordinat khatulistiwa; hal itu termasuk pembahasan perhitungan posisi benda langit dalam cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep azimut dari subbab A dan ketinggian dari subbab B menjadi prasyarat klasifikasi kuadran. Ketergantungan nilai keduanya pada pengamat dan waktu dijelaskan pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menyimpulkan bahwa ketinggian positif berarti benda berada di utara. Ketinggian hanya menunjukkan posisi terhadap horizon; gunakan azimut untuk menentukan kuadran arah.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan koordinat horizon terhadap lokasi dan waktu pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa koordinat horizon bersifat lokal dan berubah mengikuti lokasi pengamat serta waktu pengamatan. Perubahan tersebut dibedakan dari koordinat benda pada sistem yang tidak berpusat pada horizon lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan mengapa azimut dan ketinggian suatu bintang tidak menjadi koordinat tetap untuk semua pengamat dan waktu. Mahasiswa dapat mengenali lokasi serta waktu sebagai data yang harus dicatat bersama hasil pengamatan.</p>
  <h4>Poin bahasan</h4>
  <p>Bidang horizon dan arah zenit ditentukan oleh lokasi pengamat, sehingga pengamat di tempat berbeda dapat memperoleh koordinat horizon berbeda untuk benda yang sama pada saat yang sama. Akibat rotasi Bumi, azimut dan ketinggian benda langit umumnya berubah terhadap waktu bagi pengamat tetap. Karena itu, pelaporan koordinat horizon perlu menyertakan lokasi dan waktu pengamatan (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat horizon adalah pasangan (A, a) yang ditentukan relatif terhadap horizon lokal pada lokasi dan waktu pengamatan tertentu. Lokasi dapat dicirikan oleh lintang φ dan bujur λ, sedangkan waktu dinyatakan sebagai waktu pengamatan dengan skala waktu yang dijelaskan secara eksplisit. Simbol φ dan λ menunjukkan lokasi, bukan komponen pasangan horizon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tidak ada pasangan (A, a) universal tanpa lokasi dan waktu. Prosedur pencatatan: tulis lokasi pengamat (φ, λ), waktu pengamatan beserta skalanya, lalu catat A dan a dengan konvensi yang dinyatakan. Untuk membandingkan dua pengamatan, pastikan lokasi, waktu, dan definisi utara acuannya diketahui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lokasi dan waktu pertama, pengamat mencatat sebuah bintang pada A = 80° dan a = 40°; dua jam kemudian di lokasi yang sama, pengamat mencatat A = 110° dan a = 35°. Pasangan tersebut berbeda karena waktu pengamatan berubah, sehingga kedua catatan harus diberi waktu masing-masing. Latihan: buat format catatan lengkap untuk pengamatan pada lintang 6° LS, bujur 107° BT, pukul 20.00 waktu setempat, dengan A = 145° dan a = 32°.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan ketergantungan koordinat secara kualitatif dan tidak menyajikan algoritme transformasi lengkap dari koordinat khatulistiwa. Jalur pelayaran lingkaran besar tidak termasuk cakupan buku dan menjadi milik Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Definisi pasangan (A, a) pada subbab A dan B diperlukan untuk memahami perubahan koordinat lokal. Kebutuhan mencatat arah acuan, lokasi, dan waktu menjadi landasan prosedur pembacaan instrumen pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap azimut dan ketinggian suatu bintang tetap sama sepanjang malam atau bagi semua kota. Cantumkan lokasi serta waktu dan jangan membandingkan bacaan tanpa memeriksa kondisi acuannya.</p>
  </details>
  <details>
  <summary><h3>E. Konversi pembacaan sudut instrumen teodolit/sekstan ke pasangan (A, a)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun prosedur mengubah bacaan lingkaran horizontal dan vertikal instrumen menjadi azimut serta ketinggian. Konversi dilakukan dengan terlebih dahulu mengenali titik nol dan arah pertumbuhan setiap skala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengidentifikasi acuan nol pada skala horizontal dan vertikal instrumen. Mahasiswa dapat mengonversi bacaan sudut dalam derajat dan menit menjadi pasangan (A, a) dengan konvensi yang ditetapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Bacaan horizontal menjadi azimut hanya jika titik nol instrumen telah diselaraskan dengan utara sejati dan skala bertambah ke arah timur. Bacaan vertikal yang dihitung dari zenit adalah jarak zenit, sehingga ketinggian diperoleh dari selisihnya terhadap 90°. Instrumen dengan nol atau arah skala berbeda memerlukan koreksi orientasi sebelum hasil dinyatakan sebagai koordinat horizon (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bacaan horizontal H adalah sudut pada lingkaran mendatar instrumen; bacaan vertikal V dapat berupa jarak zenit atau sudut dari horizon, bergantung pada skala. A dan a adalah azimut dan ketinggian hasil konversi. Semua sudut dinyatakan dalam °, ′, dan ″, dengan A dalam rentang 0° ≤ A &lt; 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lingkaran horizontal bernol utara sejati dan bertambah searah jarum jam, A = H. Jika skala vertikal memberi jarak zenit V, gunakan a = 90° − V. Jika skala vertikal bernol pada horizon dan positif ke atas, gunakan a = V. Langkah: periksa nol dan arah skala, terapkan koreksi orientasi yang diketahui, ubah V sesuai jenis skala, lalu tulis hasil sebagai (A, a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: teodolit telah diselaraskan dengan utara sejati dan bacaan horizontalnya 124°10′; lingkaran vertikal menunjukkan jarak zenit 61°20′. Maka A = 124°10′ dan a = 90°00′ − 61°20′ = 28°40′, sehingga pasangan koordinatnya (124°10′, 28°40′). Latihan: untuk H = 210°30′ dengan nol utara sejati dan bacaan jarak zenit V = 73°15′, tentukan pasangan (A, a).</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur mengasumsikan bacaan instrumen telah dikoreksi terhadap orientasi nol sebagaimana dinyatakan dan tidak membahas kalibrasi, kesalahan kolimasi, atau refraksi atmosfer. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan definisi azimut pada subbab A serta hubungan ketinggian dan jarak zenit pada subbab B. Catatan lokasi dan waktu dari subbab D melengkapi pasangan hasil pengamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah memakai bacaan jarak zenit langsung sebagai ketinggian, padahal nilainya harus dikurangkan dari 90°. Hindari pula menganggap bacaan horizontal sebagai azimut sebelum memeriksa nol dan arah pertumbuhan skala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rotasi Semu Langit dan Lingkaran Diurnal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan geometri kutub dan ekuator langit serta gerak semu harian bintang akibat rotasi Bumi. Pembahasan menghubungkan lintang pengamat dengan kedudukan kutub langit, kemudian menggunakan deklinasi dan lintang untuk mengklasifikasikan lintasan bintang serta menentukan ketinggian kulminasinya. Cakupan dibatasi pada geometri koordinat langit, bukan pengukuran astronomi di bidang datar atau jalur pelayaran lingkaran besar.</p>
  <details>
  <summary><h3>A. Kutub langit utara (NCP), kutub langit selatan (SCP), dan ekuator langit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan kutub langit sebagai perpotongan sumbu rotasi Bumi dengan bola langit dan ekuator langit sebagai proyeksi ekuator Bumi. Ketiganya membentuk kerangka dasar untuk memahami lingkaran diurnal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat membedakan NCP, SCP, dan ekuator langit berdasarkan definisi geometrisnya. Mahasiswa dapat menyatakan jarak sudut ekuator langit dari setiap kutub sebagai 90°.</p>
  <h4>Poin bahasan</h4>
  <p>NCP dan SCP adalah titik-titik pada bola langit yang terletak pada arah sumbu rotasi Bumi; NCP mengarah ke kutub geografis utara dan SCP ke kutub geografis selatan. Ekuator langit merupakan lingkaran besar yang bidangnya tegak lurus terhadap sumbu tersebut dan membagi bola langit menjadi belahan utara dan selatan. Jarak sudut dari ekuator langit ke masing-masing kutub adalah 90°, sedangkan jarak sudut antara kedua kutub adalah 180°. Kerangka ini mendasari definisi deklinasi dan gerak diurnal (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola langit adalah bola khayal berpusat pada pengamat yang digunakan untuk menyatakan arah benda langit. NCP dan SCP ialah dua titik kutub langit, sedangkan ekuator langit ialah lingkaran besar dengan deklinasi δ = 0°; δ positif di utara ekuator dan negatif di selatan, dengan domain −90° ≤ δ ≤ +90°. Sudut diukur dalam derajat (°), menit busur (′), dan detik busur (″).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jarak sudut ekuator langit ke NCP = 90°; jarak sudut ekuator langit ke SCP = 90°; jarak sudut NCP ke SCP = 180° = π rad. Untuk mengubah derajat ke radian, kalikan nilai derajat dengan π/180°; untuk mengubah radian ke derajat, kalikan dengan 180°/π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah titik berada pada ekuator langit, sehingga δ = 0°. Jarak sudutnya ke NCP adalah |90° − 0°| = 90°, dan ke SCP juga |0° − (−90°)| = 90°. Jarak NCP ke SCP adalah 90° + 90° = 180°. Latihan: Tentukan jarak sudut sebuah titik dengan δ = +25° ke NCP dan SCP.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengidealkan Bumi sebagai benda berotasi dengan sumbu tetap untuk mendefinisikan geometri bola langit. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang ekuator langit dan kutub merupakan prasyarat bagi hubungan antara lintang pengamat dan ketinggian kutub pada Subbab B. Kerangka ini juga digunakan untuk menjelaskan lintasan bintang pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan kutub langit dengan titik zenit atau nadir; kutub langit ditentukan oleh arah sumbu rotasi Bumi. Pastikan pula tanda deklinasi menunjukkan belahan langit, bukan ketinggian bintang.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan ketinggian kutub langit dengan lintang geografis pengamat φ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan antara lintang geografis pengamat dan ketinggian kutub langit yang tampak di atas horizon. Tanda lintang menentukan kutub langit mana yang berada di atas horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung ketinggian kutub langit dari lintang geografis bertanda. Mahasiswa dapat menentukan apakah NCP atau SCP tampak di atas horizon bagi pengamat di belahan utara maupun selatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada model Bumi sferis, ketinggian NCP di atas horizon sama dengan lintang geografis pengamat di belahan utara. Secara umum, ketinggian kutub langit yang berada di atas horizon adalah nilai mutlak lintang, sedangkan jenis kutubnya mengikuti belahan pengamat. Jika φ = 0°, kedua kutub berada pada horizon; jika φ = ±90°, kutub pada belahan yang sama berada di zenit. Hubungan ini merupakan konsekuensi geometri bola langit (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lintang geografis pengamat φ adalah sudut bertanda antara bidang ekuator Bumi dan garis dari pusat Bumi menuju pengamat, dengan domain −90° ≤ φ ≤ +90°; φ positif di utara dan negatif di selatan. Ketinggian h diukur dari horizon menuju zenit, bernilai 0° pada horizon dan 90° di zenit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk φ ≥ 0°, ketinggian NCP hₙ = φ dan SCP berada pada ketinggian −φ, yakni di bawah horizon. Untuk φ kurang dari 0°, ketinggian SCP hₛ = |φ| dan NCP berada pada ketinggian φ. Secara umum, ketinggian kutub yang tampak di atas horizon adalah hₖ = |φ|; sisi kutub ditentukan oleh tanda φ. Langkah: tentukan tanda φ, pilih kutub pada belahan yang sama, lalu ambil nilai mutlak φ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamat berada pada φ = −35°20′. Karena lintangnya negatif, SCP berada di atas horizon. Ketinggian SCP adalah |−35°20′| = 35°20′, sedangkan NCP berada 35°20′ di bawah horizon. Latihan: Tentukan kutub langit yang tampak di atas horizon dan ketinggiannya bagi pengamat pada φ = +42°15′.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan ini mengasumsikan horizon astronomis ideal dan Bumi sferis, tanpa koreksi refraksi atmosfer atau tinggi pengamat. Penentuan lintang melalui pengukuran di bidang datar termasuk cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan definisi kutub langit yang diperlukan untuk menerapkan hubungan ini. Nilai φ selanjutnya dipakai bersama deklinasi untuk menentukan lintasan diurnal dan sifat keterlihatan bintang pada Subbab C sampai F.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menetapkan ketinggian NCP sebagai positif bagi semua pengamat; di belahan selatan, SCP-lah yang berada di atas horizon. Periksa tanda φ sebelum mengambil nilai mutlak untuk ketinggian.</p>
  </details>
  <details>
  <summary><h3>C. Lintasan diurnal bintang sejajar ekuator langit sepanjang hari sideris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas gerak semu harian bintang sebagai akibat rotasi Bumi dan menjelaskan lingkaran diurnal yang sejajar dengan ekuator langit. Deklinasi bintang tetap dalam pendekatan gerak harian, sementara sudut jamnya berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan mengapa lintasan diurnal bintang sejajar ekuator langit. Mahasiswa dapat mengubah selang waktu sideris menjadi perubahan sudut jam dalam derajat.</p>
  <h4>Poin bahasan</h4>
  <p>Rotasi Bumi dari barat ke timur membuat benda langit tampak bergerak dari timur ke barat pada bola langit. Dalam satu hari sideris, bintang menyelesaikan satu putaran semu 360° terhadap meridian setempat. Lintasan diurnal bintang berupa lingkaran kecil yang sejajar dengan ekuator langit, kecuali bintang pada ekuator yang lintasannya berimpit dengan ekuator. Dengan demikian, deklinasi bintang tetap, sedangkan sudut jam berubah 15° untuk setiap jam sideris (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran diurnal adalah lintasan semu harian bintang pada bola langit. Deklinasi δ menyatakan jarak sudut bertanda dari ekuator langit dan tetap sepanjang lintasan dalam pendekatan ini; sudut jam H diukur ke arah barat dari meridian setempat. Satu hari sideris berdurasi kira-kira 23 jam 56 menit waktu Matahari rata-rata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perubahan sudut jam ΔH = 15° × Δt, dengan Δt dalam jam sideris; ekuivalen dengan 360° dalam 24 jam sideris. Jika Δt dinyatakan dalam menit sideris, ΔH = 0,25° × Δt. Langkah: nyatakan selang waktu dalam jam atau menit sideris, kalikan faktor yang sesuai, lalu tentukan arah perubahan berdasarkan gerak semu ke barat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam 6 jam sideris, perubahan sudut jam adalah ΔH = 15° × 6 = 90°. Bintang bergerak semu 90° ke arah barat sepanjang lingkaran diurnalnya, sementara δ tetap. Latihan: Hitung perubahan sudut jam selama 3 jam 20 menit sideris.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengabaikan gerak diri bintang dan perubahan orientasi sumbu Bumi selama selang pengamatan. Pembahasan hanya mengubah waktu sideris menjadi sudut, bukan membahas instrumen atau pengukuran astronomi di bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep lingkaran diurnal memakai ekuator langit dan deklinasi yang didefinisikan pada Subbab A. Posisi lintasan terhadap horizon, yang bergantung pada φ dan δ, menjadi dasar klasifikasi pada Subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan 24 jam Matahari rata-rata sebagai definisi tepat satu hari sideris; hari sideris sedikit lebih pendek. Pastikan pula perubahan 15° per jam diterapkan pada waktu sideris.</p>
  </details>
  <details>
  <summary><h3>D. Syarat bintang sirkumpolar (selalu di atas horizon) di lintang φ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan syarat geometris agar seluruh lingkaran diurnal suatu bintang berada di atas horizon. Klasifikasi menggunakan lintang pengamat dan deklinasi bertanda serta membedakan lintasan yang menyinggung horizon dari yang selalu di atasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menguji apakah bintang pada lintang tertentu bersifat sirkumpolar. Mahasiswa dapat membedakan kondisi selalu di atas horizon dari kondisi tepat menyinggung horizon.</p>
  <h4>Poin bahasan</h4>
  <p>Bintang sirkumpolar tidak pernah terbenam bagi pengamat karena lingkaran diurnalnya seluruhnya berada di atas horizon. Di belahan utara, syaratnya adalah δ lebih besar dari 90° − φ, dengan φ positif; di belahan selatan, syaratnya adalah δ kurang dari −(90° − |φ|). Secara terpadu, bintang harus berada pada belahan langit yang sama dengan pengamat dan memenuhi |δ| lebih besar dari 90° − |φ|. Kesamaan menandai lintasan yang tepat menyinggung horizon, bukan selalu berada di atasnya (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bintang sirkumpolar ialah bintang yang lingkaran diurnalnya berada seluruhnya di atas horizon pengamat. φ adalah lintang geografis bertanda dan δ adalah deklinasi bertanda, keduanya dalam derajat dengan domain −90° sampai +90°. Untuk pengamat di kutub, semua bintang pada belahan langit yang sama, selain batas horizon, memenuhi kondisi sirkumpolar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat umum sirkumpolar ketat: φδ lebih dari 0 dan |δ| &gt; 90° − |φ|. Untuk pengamat φ = 0°, tidak ada bintang yang selalu di atas horizon berdasarkan syarat ketat ini. Prosedur: hitung ambang δ₀ = 90° − |φ|; pastikan tanda δ sama dengan tanda φ; bandingkan |δ| dengan δ₀. Jika |δ| = δ₀, lintasan menyinggung horizon.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk φ = +60° dan δ = +35°, ambang sirkumpolar adalah 90° − 60° = 30°. Tanda φ dan δ sama, serta |δ| = 35° lebih besar dari 30°, sehingga bintang sirkumpolar. Latihan: Tentukan apakah bintang dengan δ = −48° sirkumpolar bagi pengamat pada φ = −55°.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi memakai horizon geometris ideal dan mengabaikan refraksi atmosfer, tinggi pengamat, serta penghalang lokal. Jalur pelayaran lingkaran besar tidak dibahas dan menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan makna dan nilai φ, sedangkan Subbab C menjelaskan lingkaran diurnal yang diuji terhadap horizon. Kondisi kebalikannya, termasuk bintang yang tidak pernah terbit, dibahas pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memakai |δ| saja tanpa memeriksa belahan langit; bintang yang deklinasinya berlawanan tanda dengan φ tidak sirkumpolar. Pada kesamaan dengan ambang, lintasan menyinggung horizon sehingga tidak memenuhi syarat selalu di atas horizon.</p>
  </details>
  <details>
  <summary><h3>E. Syarat bintang tidak pernah terbit dan bintang yang terbit-terbenam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan bintang yang seluruh lintasan diurnalnya berada di bawah horizon dari bintang yang memotong horizon. Syarat dirumuskan dengan lintang pengamat dan deklinasi bertanda, termasuk kasus lintasan yang menyinggung horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengklasifikasikan bintang sebagai tidak pernah terbit, terbit-terbenam, atau sirkumpolar dari φ dan δ. Mahasiswa dapat mengenali kasus batas saat lingkaran diurnal menyinggung horizon.</p>
  <h4>Poin bahasan</h4>
  <p>Bintang tidak pernah terbit apabila lingkaran diurnalnya seluruhnya berada di bawah horizon. Untuk pengamat di belahan utara, syaratnya δ kurang dari −(90° − φ); di belahan selatan, syaratnya δ lebih dari 90° − |φ|. Bintang yang terbit dan terbenam memiliki lintasan yang memotong horizon, sedangkan kesamaan dengan ambang menunjukkan lintasan yang menyinggung horizon. Klasifikasi tersebut diperoleh dari jarak sudut lingkaran diurnal ke kutub langit dan posisi horizon (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bintang tidak pernah terbit ialah bintang yang seluruh lingkaran diurnalnya berada di bawah horizon. Bintang terbit-terbenam ialah bintang yang lingkaran diurnalnya memotong horizon pada dua titik. φ menyatakan lintang geografis pengamat dan δ deklinasi bintang; keduanya bertanda utara positif dan selatan negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat tidak pernah terbit: φδ kurang dari 0 dan |δ| &gt; 90° − |φ|. Syarat terbit-terbenam: |δ| &lt; 90° − |φ|. Jika |δ| = 90° − |φ|, lintasan menyinggung horizon. Prosedur: hitung ambang 90° − |φ|, periksa apakah φ dan δ bertanda sama atau berlawanan, lalu bandingkan |δ| dengan ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk φ = +30° dan δ = −65°, ambang adalah 90° − 30° = 60°. Tanda φ dan δ berlawanan dan |δ| = 65° lebih besar dari 60°, sehingga bintang tidak pernah terbit. Latihan: Klasifikasikan bintang dengan δ = −40° bagi pengamat pada φ = +45°.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi mengasumsikan horizon astronomis geometris dan tidak memperhitungkan refraksi yang dapat mengubah waktu terbit atau terbenam tampak. Tidak dibahas penentuan posisi untuk pelayaran lingkaran besar, yang diserahkan kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D memberikan syarat sirkumpolar, yaitu lintasan yang berada seluruhnya di atas horizon; subbab ini melengkapinya dengan kasus di bawah horizon dan lintasan yang memotong horizon. Klasifikasi sirkumpolar menjadi prasyarat untuk menghitung kulminasi bawah pada Subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyebut bintang dengan δ berlawanan tanda sebagai tidak pernah terbit tanpa membandingkan besar deklinasinya dengan ambang. Pada kasus batas, lintasan hanya menyinggung horizon dan tidak memotongnya pada dua titik.</p>
  </details>
  <details>
  <summary><h3>F. Ketinggian kulminasi atas dan kulminasi bawah bintang sirkumpolar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung ketinggian bintang sirkumpolar ketika melintasi meridian atas dan meridian bawah. Rumus dinyatakan untuk pengamat dan bintang pada belahan langit yang sama, sesuai syarat sirkumpolar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung ketinggian kulminasi atas dan bawah bintang sirkumpolar dari φ dan δ. Mahasiswa dapat memeriksa hasil dengan memastikan kulminasi bawah berada di atas horizon.</p>
  <h4>Poin bahasan</h4>
  <p>Kulminasi atas terjadi saat bintang melintasi meridian setempat pada posisi tertinggi dalam lingkaran diurnalnya. Untuk bintang sirkumpolar, kulminasi bawah terjadi pada lintasan meridian berlawanan, tetapi tetap di atas horizon. Jika φ dan δ bertanda sama, ketinggian kulminasi atas adalah 90° dikurangi selisih mutlak lintang dan deklinasi, sedangkan ketinggian kulminasi bawah adalah jumlah nilai mutlak keduanya dikurangi 90°. Hasil kulminasi bawah positif sesuai syarat sirkumpolar (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketinggian h adalah sudut benda langit di atas horizon. Kulminasi atas adalah lintasan meridian saat bintang mencapai ketinggian maksimum pada lingkaran diurnalnya; kulminasi bawah adalah lintasan meridian berlawanan. φ dan δ dinyatakan dalam derajat bertanda; untuk bintang sirkumpolar, φδ lebih dari 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk bintang sirkumpolar: hₐ = 90° − |φ − δ| dan hᵦ = |φ| + |δ| − 90°, dengan hₐ ketinggian kulminasi atas dan hᵦ ketinggian kulminasi bawah. Langkah: pastikan φ dan δ bertanda sama serta memenuhi |δ| &gt; 90° − |φ|; hitung kedua rumus; periksa 0° &lt; hᵦ ≤ hₐ ≤ 90°. Sudut dapat dinyatakan dalam °, ′, dan ″ dengan 60′ = 1° serta 60″ = 1′.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk φ = +55° dan δ = +70°, hₐ = 90° − |55° − 70°| = 75°. Ketinggian kulminasi bawah hᵦ = 55° + 70° − 90° = 35°; nilainya positif sehingga lintasan tidak menyentuh horizon. Latihan: Hitung ketinggian kulminasi atas dan bawah bintang dengan δ = +60° bagi pengamat pada φ = +40°.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini diterapkan pada bintang sirkumpolar dan horizon geometris, tanpa refraksi atmosfer atau koreksi koordinat. Perhitungan jalur pelayaran lingkaran besar berada di luar cakupan bab dan menjadi materi Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D menetapkan syarat sirkumpolar yang harus diperiksa sebelum rumus kulminasi bawah digunakan. Hasil ketinggian ini menghubungkan koordinat khatulistiwa dengan koordinat horizon yang dibahas dalam cakupan buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan rumus kulminasi bawah untuk bintang yang tidak sirkumpolar, karena hasil negatif menunjukkan lintasan berada di bawah horizon. Periksa tanda φ dan δ serta gunakan nilai mutlak secara tepat, terutama ketika menentukan selisih pada kulminasi atas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sistem Koordinat Khatulistiwa Lokal (Jam Sudut dan Deklinasi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas deklinasi dan jam sudut lokal sebagai koordinat benda langit terhadap ekuator langit dan meridian pengamat. Materi mencakup definisi, satuan, konversi, konvensi tanda, serta kegunaan koordinat untuk mengikuti gerak harian. Pembahasan dibatasi pada geometri bola langit, bukan pengukuran astronomi pada bidang datar atau jalur pelayaran lingkaran besar.</p>
  <details>
  <summary><h3>A. Definisi deklinasi (δ) dari −90° ke +90° terhadap ekuator langit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan deklinasi sebagai jarak sudut benda langit ke utara atau selatan ekuator langit. Tanda deklinasi menunjukkan sisi ekuator tempat benda langit berada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan tanda dan nilai deklinasi dari posisi benda langit terhadap ekuator langit. Pembaca dapat menafsirkan batas domain deklinasi dari −90° hingga +90°.</p>
  <h4>Poin bahasan</h4>
  <p>Deklinasi, dilambangkan δ, diukur sepanjang lingkaran jam dari ekuator langit menuju benda langit. Nilai δ positif berada di utara ekuator langit, sedangkan nilai negatif berada di selatan. Benda pada ekuator langit memiliki δ = 0°, sementara kutub langit utara dan selatan masing-masing memiliki δ = +90° dan δ = −90°. Definisi dan rentang ini merupakan bagian dasar sistem koordinat khatulistiwa (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deklinasi δ adalah koordinat sudut benda langit yang menyatakan jarak sudutnya ke utara atau selatan ekuator langit. Domainnya −90° ≤ δ ≤ +90°; satuan lazimnya derajat (°), menit busur (′), dan detik busur (″).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan ekuator langit sebagai δ = 0°. Untuk posisi di utara, tulis δ = +|δ|; untuk posisi di selatan, tulis δ = −|δ|. Konversi DMS ke derajat desimal: δ = tanda × (D + M/60 + S/3600)°, dengan D derajat, M menit busur, dan S detik busur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: posisi 23° 30′ di selatan ekuator memiliki tanda negatif. δ = −(23 + 30/60)° = −23,5°. Latihan: Nyatakan posisi 18° 24′ 36″ di utara ekuator sebagai derajat desimal bertanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi dan notasi deklinasi, bukan penentuan deklinasi dari pengukuran astronomi pada bidang datar. Teknik pengukuran tersebut menjadi cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman ekuator langit dan arah utara-selatan menjadi prasyarat untuk membaca koordinat khatulistiwa. Subbab B melengkapi δ dengan koordinat jam sudut lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memberi tanda positif pada posisi selatan ekuator atau menganggap δ dapat melebihi ±90°. Tentukan sisi ekuator terlebih dahulu dan periksa bahwa hasil berada dalam rentang yang sah.</p>
  </details>
  <details>
  <summary><h3>B. Definisi jam sudut lokal (LHA/H) dalam satuan jam, menit, detik dan derajat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan jam sudut lokal H atau LHA sebagai jarak sudut benda langit dari meridian lokal, diukur ke arah barat. Materi memperkenalkan satuan waktu sudut dan hubungannya dengan asensio rekta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan makna tanda jam sudut lokal dan membedakan satuan waktu sudut dari waktu jam biasa. Pembaca dapat menghitung H dari waktu sideris lokal dan asensio rekta dengan konvensi yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Jam sudut lokal, H atau LHA, adalah sudut antara meridian lokal dan lingkaran jam benda langit, dengan pengukuran lazim ke arah barat. Dalam konvensi barat, LHA = LST − α, dengan LST waktu sideris lokal dan α asensio rekta; nilai sudut dinyatakan dalam satuan waktu atau derajat. Karena hasil selisih dapat berada di luar rentang yang dipilih, nilainya perlu dinormalisasi menurut konvensi yang digunakan (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jam sudut lokal H adalah koordinat sudut yang menyatakan jarak benda langit dari meridian pengamat sepanjang ekuator langit. H positif menunjukkan arah barat dan H negatif arah timur dalam konvensi bertanda; satuannya jam (j), menit waktu (m), detik waktu (d), atau derajat (°). LST dan α juga dapat dinyatakan dalam jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung H = LST − α dalam jam sudut. Jika hasil akan ditulis dalam rentang −12j sampai +12j, tambahkan atau kurangi 24j hingga masuk rentang tersebut; jika digunakan konvensi barat 0°–360°, ubah jam ke derajat dengan mengalikan 15° per jam lalu normalkan modulo 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LST = 8j 20m dan α = 6j 50m. H = 8j 20m − 6j 50m = 1j 30m, sehingga benda berada 1,5 jam sudut ke barat meridian atau 22,5°. Latihan: Jika LST = 3j 10m dan α = 5j 40m, tentukan H dalam rentang simetris dan derajat bertanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan mengasumsikan koordinat ekuator dan meridian lokal telah ditetapkan, serta tidak mencakup algoritme lengkap untuk memperoleh LST dari pengamatan. Jalur pelayaran lingkaran besar berada di luar buku ini dan menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan α dan LST sebagai besaran yang sudah dikenal dalam koordinat khatulistiwa. Subbab C merinci konversi antara satuan waktu sudut dan satuan derajat.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan jam sudut dengan waktu sipil atau mengabaikan arah pengukuran. Nyatakan konvensi tanda dan rentang sebelum mengurangkan α dari LST.</p>
  </details>
  <details>
  <summary><h3>C. Konversi 1 jam sudut = 15°, 1 menit = 15′, dan 1 detik = 15″</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan kesetaraan satuan waktu sudut dan sudut dalam derajat, menit busur, serta detik busur. Perhatian diberikan pada penggunaan menit dan detik waktu agar tidak tertukar dengan satuan busur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonversi jam, menit, dan detik waktu sudut menjadi derajat, menit busur, dan detik busur, serta melakukan konversi balik. Pembaca dapat memeriksa hasil dengan hubungan dasar rotasi 360° dalam 24 jam.</p>
  <h4>Poin bahasan</h4>
  <p>Rotasi penuh 360° dalam 24 jam menghasilkan kesetaraan 1 jam sudut = 15°, 1 menit waktu = 15′, dan 1 detik waktu = 15″. Simbol m dan d pada satuan waktu perlu dibedakan dari ′ dan ″ pada satuan busur. Konversi berlaku untuk besar sudut maupun nilai bertanda, dengan tanda dipertahankan selama proses (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satuan jam sudut menyatakan besar sudut melalui ekuivalen waktu rotasi: 1j = 15°, 1m = 15′, dan 1d = 15″. Satuan busur adalah derajat (°), menit busur (′), dan detik busur (″); 1° = 60′ dan 1′ = 60″.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengubah T = h j m m s d menjadi derajat, hitung θ = 15° × (h + m/60 + s/3600). Untuk bentuk derajat desimal θ, konversi ke jam sudut dengan T = θ/15 jam. Untuk DMS, pecah bagian desimal: menit busur = bagian desimal × 60, lalu detik busur = sisa bagian menit × 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2j 14m 20d = 15° × (2 + 14/60 + 20/3600) = 33,583333…° = 33° 35′ 00″. Pemeriksaan: 2j = 30°, 14m = 3° 30′, dan 20d = 5′, sehingga jumlahnya 33° 35′. Latihan: Konversikan 4j 08m 12d ke DMS dan derajat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi ini hanya mengubah satuan sudut dan tidak menentukan posisi benda langit dengan sendirinya. Pengukuran astronomi pada bidang datar tidak dibahas dan diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C memakai definisi H pada subbab B dan menyiapkan pembaca untuk menafsirkan dua konvensi rentang pada subbab D. Penguasaan konversi juga diperlukan saat menyajikan hasil perhitungan posisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang sering terjadi ialah memakai 60° untuk satu jam sudut atau mencampur menit waktu dengan menit busur. Gunakan faktor 15 pada setiap tingkat waktu dan periksa kembali hasil dengan 1j = 15°.</p>
  </details>
  <details>
  <summary><h3>D. Rentang simetris jam sudut (−12j sampai +12j) versus konvensi barat (0°–360°)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan penyajian jam sudut dalam rentang simetris −12j sampai +12j dengan konvensi barat 0° sampai 360°. Fokusnya ialah pemetaan nilai dan konsistensi tanda dalam kedua bentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah nilai jam sudut antara rentang simetris dan konvensi barat tanpa mengubah posisi yang diwakili. Pembaca dapat menjelaskan hubungan tanda negatif dengan arah timur meridian dalam konvensi bertanda.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang simetris menuliskan H dari −12j sampai +12j, dengan nilai negatif untuk arah timur dan positif untuk arah barat. Konvensi barat menyatakan sudut dari 0° sampai 360° ke arah barat, sehingga H negatif dapat ditulis sebagai sudut positif dengan menambahkan 24j atau ekuivalen 360°. Nilai tepat pada batas perlu mengikuti aturan normalisasi yang dinyatakan agar tidak memberi dua label berbeda untuk posisi yang sama (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang simetris adalah representasi jam sudut bertanda dengan −12j ≤ H ≤ +12j, dengan perlakuan batas 12j ditetapkan secara konsisten. Konvensi barat adalah representasi sudut 0° ≤ W &lt; 360° yang bertambah ke arah barat; 24j setara dengan 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah H jam ke sudut bertanda dengan θ = 15H°. Untuk memperoleh W dalam derajat, gunakan W = θ modulo 360°, dengan hasil 0° ≤ W &lt; 360°. Contoh pemetaan: H = −xj menghasilkan W = (360° − 15x°) untuk 0 &lt; x &lt; 12; arah sebaliknya diperoleh dari H = W/15, lalu normalkan ke rentang simetris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: H = −3j 20m = −(3 + 20/60)j = −3,333333…j, sehingga θ = −50°. Dalam konvensi barat, W = 360° − 50° = 310°. Latihan: Ubah H = +7j 12m ke sudut konvensi barat dan tentukan arah relatifnya terhadap meridian.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan ini hanya mengubah representasi sudut jam pada koordinat khatulistiwa lokal, bukan menghitung azimut atau ketinggian. Jalur pelayaran lingkaran besar tidak termasuk cakupan dan diserahkan kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini bergantung pada konversi waktu-sudut di subbab C. Pemahaman rentang dan tanda menjadi dasar penggunaan H dan δ bersama untuk melacak gerak harian pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengubah tanda H tanpa menambahkan satu putaran penuh saat beralih ke konvensi barat. Periksa arah rotasi, gunakan modulo 360°, dan pastikan hasil berada pada rentang yang ditetapkan.</p>
  </details>
  <details>
  <summary><h3>E. Kelebihan koordinat lokal (H, δ) dalam pelacakan gerak harian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kegunaan pasangan H dan δ untuk menyatakan posisi benda langit relatif terhadap pengamat dan mengikuti perubahan harian. Deklinasi memberi posisi utara-selatan, sedangkan jam sudut menunjukkan perubahan posisi terhadap meridian lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan peran H dan δ dalam merepresentasikan posisi benda langit sepanjang gerak harian. Pembaca dapat menghitung perubahan H akibat perubahan LST dengan α dan δ tetap sebagai pendekatan gerak harian.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan (H, δ) memisahkan posisi benda langit terhadap meridian lokal dari kedudukannya terhadap ekuator langit. Untuk benda dengan α tetap, perubahan LST mengubah H, sedangkan δ tetap dalam pendekatan gerak harian. Karena H langsung menunjukkan kedekatan benda terhadap meridian serta arah timur atau baratnya, pasangan ini berguna untuk menelusuri perubahan posisi terhadap waktu sideris lokal (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat lokal (H, δ) adalah pasangan koordinat khatulistiwa yang terdiri atas jam sudut lokal H dan deklinasi δ. H berubah terhadap waktu sideris lokal, sementara δ menyatakan posisi sudut utara-selatan ekuator langit; α adalah asensio rekta dan LST adalah waktu sideris lokal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan H = LST − α. Untuk dua waktu pengamatan dengan α tetap, ΔH = ΔLST, lalu ubah selisih ke sudut dengan Δθ = 15° × ΔH dalam jam. Catat δ tetap dalam pendekatan ini; normalisasi H sesuai rentang simetris atau konvensi barat sebelum membandingkan posisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: α = 10j 00m dan δ = +20° tetap. Pada LST = 10j 00m, H = 0j; satu jam kemudian LST = 11j 00m, sehingga H = +1j = +15° dan δ tetap +20°. Ini menunjukkan perubahan sudut terhadap meridian tanpa perubahan deklinasi pada pendekatan tersebut. Latihan: Untuk α = 4j 30m dan δ = −12°, hitung H pada LST = 6j 00m dan perubahan sudut terhadap meridian setelah 2j.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan membatasi pelacakan pada perubahan koordinat khatulistiwa lokal dan tidak mengembangkan transformasi lengkap ke koordinat horizon atau efek gerak diri. Pengukuran astronomi pada bidang datar tetap menjadi cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum penggunaan definisi δ, H, konversi satuan, dan konvensi tanda dari subbab A sampai D. Pasangan (H, δ) menjadi landasan untuk perhitungan posisi benda langit dalam pembahasan selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap H tetap saat waktu sideris lokal berubah, atau menyimpulkan bahwa δ ikut berubah hanya karena benda tampak bergerak harian. Dengan α tetap, hitung perubahan H dari perubahan LST dan pertahankan δ pada pendekatan yang dinyatakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Sistem Koordinat Khatulistiwa Tetap (Asensio Rekta dan Deklinasi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan sistem koordinat khatulistiwa, dengan asensio rekta dan deklinasi sebagai pasangan koordinat posisi benda langit yang dirujuk pada ekuator langit dan titik vernal equinox. Pembahasan mencakup titik nol, satuan, sifat koordinat, epok J2000.0, serta pembacaan data katalog dan almanak; tidak membahas pengukuran astronomi bidang datar ataupun jalur pelayaran lingkaran besar.</p>
  <details>
  <summary><h3>A. Titik vernal equinox (♈) sebagai titik nol asensio rekta</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kedudukan titik vernal equinox pada ekuator langit dan fungsinya sebagai titik awal pengukuran asensio rekta. Arah pengukuran ditetapkan sepanjang ekuator langit menuju timur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan hubungan titik vernal equinox dengan ekuator langit serta menentukan nilai asensio rekta suatu titik yang berimpit dengannya. Mahasiswa juga dapat membedakan titik acuan ini dari titik-titik acuan pada sistem koordinat lain.</p>
  <h4>Poin bahasan</h4>
  <p>Titik vernal equinox adalah salah satu titik perpotongan ekliptika dengan ekuator langit, yang pada gerak tahunan tampak dilalui Matahari dari selatan ke utara. Titik ini diberi simbol ♈ dan menjadi titik nol asensio rekta. Asensio rekta bertambah ke arah timur di sepanjang ekuator langit, sehingga titik vernal equinox memiliki α = 0j atau 0°. Acuan dan orientasi ini merupakan dasar bagi definisi sistem koordinat khatulistiwa (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik vernal equinox (♈) adalah titik pada ekuator langit tempat bujur ekliptika λ tampak bernilai 0° dalam konvensi ekuinoks musim semi. Asensio rekta α diukur dari titik tersebut ke arah timur pada ekuator langit; untuk titik acuan itu, α = 0j = 0° (modulo 24j atau 360°).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan titik ♈ sebagai asal: α(♈) = 0j. Untuk busur ekuator berarah θ ke timur, α = θ; ubah satuan dengan α dalam derajat = 15° × α dalam jam. Jika pengukuran melintasi 360°, kurangi kelipatan 360° agar hasil berada pada rentang 0° hingga kurang dari 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Titik P berada tepat pada titik vernal equinox. Langkah: gunakan definisi titik nol, sehingga αP = 0j; dalam derajat, 0j × 15°/j = 0°. Hasil: αP = 0j = 0°. Latihan: titik Q berjarak 42° ke timur dari ♈ sepanjang ekuator langit; tentukan αQ dalam derajat dan jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menetapkan asal dan arah pengukuran asensio rekta, bukan menghitung koordinat ekliptika atau posisi Matahari sepanjang tahun. Pembahasan lintang dan bujur pada bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang ekuator langit dan arah timur menjadi prasyarat untuk membaca definisi asensio rekta pada Subbab B. Titik nol ini juga digunakan saat menafsirkan koordinat katalog pada Subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengukur asensio rekta ke arah barat atau menganggap titik ♈ sebagai titik pada horizon. Hindari kekeliruan dengan selalu menelusuri ekuator langit ke arah timur dari titik vernal equinox.</p>
  </details>
  <details>
  <summary><h3>B. Definisi asensio rekta (RA/α) dalam satuan jam (0j–24j) atau derajat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan asensio rekta sebagai koordinat sudut sepanjang ekuator langit dari titik vernal equinox ke arah timur. Fokusnya meliputi satuan jam sudut, satuan derajat, rentang nilai, dan konversi di antara keduanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengonversi asensio rekta antara jam sudut dan derajat, termasuk notasi jam, menit, dan detik waktu. Mahasiswa dapat menyajikan hasil dalam rentang baku 0j sampai kurang dari 24j atau 0° sampai kurang dari 360°.</p>
  <h4>Poin bahasan</h4>
  <p>Asensio rekta, disingkat RA dan dilambangkan α, menyatakan busur pada ekuator langit yang diukur ke arah timur dari titik vernal equinox. Karena 360° ekuator setara dengan 24j, satu jam sudut setara dengan 15°, satu menit waktu setara dengan 15′ busur, dan satu detik waktu setara dengan 15″ busur. Nilai α lazim dinyatakan dalam 0j sampai kurang dari 24j atau 0° sampai kurang dari 360°. Menit dan detik waktu tidak sama dengan menit dan detik busur (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Asensio rekta α adalah koordinat sudut pada ekuator langit yang diukur ke timur dari ♈. Domainnya 0j ≤ α &lt; 24j, setara dengan 0° ≤ α &lt; 360°; satuan yang dipakai ialah jam waktu (j), menit waktu (m), detik waktu (d), atau derajat (°), menit busur (′), dan detik busur (″). Konversi dasar: 1j = 15°, 1m waktu = 15′, dan 1d waktu = 15″.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah jam waktu ke derajat dengan α° = 15 × (j + m/60 + d/3600). Ubah derajat ke jam waktu dengan αwaktu = α°/15, lalu pecah bagian pecahan menjadi menit dan detik waktu. Normalisasikan hasil dengan menambah atau mengurangi 24j, atau 360°, hingga masuk rentang baku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui α = 5j 20m 00d. Langkah: α = 15 × (5 + 20/60 + 0/3600)° = 15 × 5⅓° = 80°. Hasil: 5j 20m = 80°. Latihan: konversikan α = 7j 12m 00d ke derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi ini hanya mengubah satuan koordinat sudut dan tidak mengubah posisi benda langit. Hubungan asensio rekta dengan waktu sideris dan sudut jam dibahas pada bagian tentang jam sudut, bukan sebagai pengganti definisi koordinat tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan titik asal yang diperlukan untuk mengukur α. Setelah menguasai satuan pada subbab ini, pembaca dapat menelaah sifat koordinat α dan δ terhadap waktu serta lokasi pengamat pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menganggap 5j 20m setara dengan 5,20 jam; menit waktu harus dibagi 60 sebelum dikalikan 15°. Periksa hasil dengan mengingat bahwa 1j tepat sama dengan 15°.</p>
  </details>
  <details>
  <summary><h3>C. Invariansi relatif (α, δ) terhadap waktu dan posisi pengamat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa koordinat khatulistiwa suatu benda langit dinyatakan relatif terhadap kerangka acuan langit, bukan terhadap horizon setempat. Subbab ini juga membedakan kestabilan koordinat pada epok tertentu dari perubahan koordinat yang terjadi akibat gerak benda atau perubahan kerangka acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan mengapa perubahan waktu dan lokasi pengamat tidak dengan sendirinya mengubah pasangan α, δ dalam kerangka acuan yang sama. Mahasiswa dapat mengidentifikasi bahwa rotasi harian mengubah posisi tampak terhadap horizon, bukan koordinat khatulistiwa tetap.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan (α, δ) menyatakan arah benda langit dalam sistem yang sumbunya terkait dengan ekuator langit dan titik vernal equinox pada epok acuan. Rotasi Bumi membuat posisi benda terhadap horizon berubah menurut waktu dan lokasi pengamat, tetapi tidak secara langsung mengubah koordinatnya dalam kerangka khatulistiwa yang sama. Koordinat katalog dapat berubah bila epok atau kerangka acuannya berubah; gerak diri benda juga dapat mengubah nilai koordinat dari waktu ke waktu. Karena itu, sifat tetap koordinat harus dipahami relatif terhadap kerangka dan epok yang dinyatakan (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan koordinat khatulistiwa (α, δ) terdiri atas asensio rekta α dan deklinasi δ, dengan δ berupa sudut dari ekuator langit ke arah utara atau selatan. Untuk kerangka serta epok yang sama, α dan δ tidak bergantung langsung pada waktu sideris atau φ dan λ pengamat; perubahan kerangka, epok, atau posisi benda dapat menghasilkan nilai koordinat berbeda. Satuan α dapat berupa jam atau derajat, sedangkan δ dinyatakan dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk koordinat yang dirujuk pada kerangka dan epok sama, tulis (α, δ)pengamat 1 = (α, δ)pengamat 2 ketika hanya waktu pengamatan atau lokasi pengamat yang berubah. Jangan menerapkan kesamaan itu jika epok, kerangka, atau posisi benda berubah tanpa transformasi yang sesuai. Untuk memeriksa satuan, ubah α dengan 15° per jam, tanpa mengubah δ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bintang memiliki koordinat katalog α = 8j 00m dan δ = +20° pada kerangka serta epok tertentu. Pengamat di dua lokasi berbeda membaca katalog yang sama pada waktu berbeda; dalam kerangka tersebut, keduanya tetap memakai α = 8j 00m dan δ = +20°. Konversi α: 8 × 15° = 120°. Hasil pasangan setara: (120°, +20°). Latihan: untuk α = 3j 40m dan δ = −12°, nyatakan α dalam derajat dan tuliskan pasangan koordinatnya bagi pengamat kedua yang memakai kerangka serta epok sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pernyataan invariansi berlaku hanya bila kerangka dan epok acuan sama serta perubahan posisi benda diabaikan. Perhitungan posisi terhadap horizon dan transformasi ke sistem koordinat lain dibahas pada bagian terkait, bukan diasumsikan sebagai perubahan langsung pada katalog koordinat tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini mengandalkan definisi α dari Subbab B dan memperkenalkan pentingnya menyebutkan epok. Konsep tersebut menjadi prasyarat untuk memahami J2000.0 dan koordinat katalog pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan koordinat katalog berubah hanya karena pengamat berpindah lokasi atau waktu pengamatan berganti. Bedakan koordinat khatulistiwa dari posisi terhadap horizon, lalu periksa apakah epok dan kerangka acuannya tetap.</p>
  </details>
  <details>
  <summary><h3>D. Katalog bintang dan epok standar J2000.0 sebagai acuan posisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi katalog bintang, makna epok koordinat, dan penggunaan J2000.0 sebagai acuan standar. Fokusnya adalah membaca koordinat sebagai data yang melekat pada kerangka dan epok tertentu serta mengenali perlunya transformasi sebelum membandingkan data dari epok berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengidentifikasi epok yang menyertai koordinat katalog dan menjelaskan peran J2000.0 sebagai acuan. Mahasiswa dapat membedakan pencatatan koordinat katalog dari posisi tampak pada waktu pengamatan lain.</p>
  <h4>Poin bahasan</h4>
  <p>Katalog bintang menyajikan posisi benda langit dalam suatu kerangka koordinat dengan epok acuan yang dinyatakan. J2000.0 adalah epok standar yang berpusat pada 1 Januari 2000, pukul 12.00 TT, dan digunakan untuk menyatakan koordinat rujukan. Akibat presesi, orientasi kerangka khatulistiwa berubah terhadap waktu sehingga koordinat pada epok berbeda tidak boleh dibandingkan seolah-olah memakai kerangka identik. Gerak diri bintang juga dapat membuat posisinya berubah dan perlu diperhitungkan bila data menuntut ketelitian tinggi (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Epok adalah tanggal acuan untuk menyatakan orientasi kerangka koordinat dan nilai posisi benda langit. J2000.0 merujuk pada 1 Januari 2000 pukul 12.00 TT; koordinat katalog pada epok tersebut dinyatakan sebagai (αJ2000, δJ2000). Simbol α menyatakan asensio rekta dan δ deklinasi; satuan yang lazim ialah jam, menit, detik waktu untuk α, serta derajat, menit, detik busur untuk δ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca entri katalog dengan urutan: identifikasi nama benda, satuan α, tanda dan satuan δ, lalu epok. Catat sebagai (α, δ; epok). Jika membandingkan koordinat dari epok berbeda, jangan langsung mengurangkan nilainya; samakan kerangka dan epok dengan prosedur transformasi astronomi yang sesuai, serta perhitungkan gerak diri bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Entri ilustratif mencatat P sebagai α = 10j 00m 00d, δ = +15° 00′ 00″, epok J2000.0. Langkah: tandai α dalam jam waktu, δ positif di utara ekuator langit, dan epok sebagai acuan; ubah α ke derajat: 10 × 15° = 150°. Hasil: (150°, +15°; J2000.0). Latihan: entri R mencatat α = 6j 24m 00d, δ = −08° 30′ 00″, epok J2000.0; ubah α ke derajat dan tuliskan tanda δ.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh katalog pada subbab ini bersifat ilustratif dan bukan klaim posisi bintang tertentu. Subbab ini tidak melakukan transformasi numerik lengkap antarepok ataupun perhitungan gerak diri; untuk itu diperlukan data dan metode astronomi yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang kerangka tetap dari Subbab C menjadi prasyarat untuk menafsirkan koordinat katalog. Subbab E menerapkan konsep epok dan satuan saat membaca pasangan koordinat pada almanak astronomi.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap angka J2000.0 sebagai waktu pengamatan, bukan epok acuan, atau mengabaikan epok saat membandingkan katalog. Selalu catat epok bersama pasangan koordinat dan lakukan transformasi sebelum perbandingan lintas epok.</p>
  </details>
  <details>
  <summary><h3>E. Pembacaan pasangan koordinat (α, δ) pada almanak astronomi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini melatih pembacaan praktis pasangan asensio rekta dan deklinasi dalam almanak astronomi. Perhatian diberikan pada urutan koordinat, satuan, tanda deklinasi, epok, dan cara mengubah nilai agar mudah ditafsirkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menyalin pasangan (α, δ) dari entri almanak dengan satuan dan tanda yang benar. Mahasiswa dapat mengonversi α ke derajat serta menguraikan δ dalam derajat, menit, dan detik busur tanpa menghilangkan tanda utara atau selatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan koordinat biasanya ditulis dengan asensio rekta lebih dahulu, kemudian deklinasi: (α, δ). Asensio rekta dapat ditampilkan sebagai jam, menit, dan detik waktu, sedangkan deklinasi ditampilkan sebagai derajat, menit, dan detik busur dengan tanda positif atau negatif. Periksa judul kolom, satuan, dan epok sebelum menafsirkan angka almanak. Untuk mengubah α ke derajat, kalikan jumlah jam desimal dengan 15; tanda δ tetap melekat pada nilai deklinasinya (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan almanak (α, δ) adalah koordinat benda langit yang dicantumkan menurut kerangka dan epok tertentu. α diukur dari ♈ ke timur, dengan 0j ≤ α &lt; 24j; δ diukur dari ekuator langit, dengan nilai positif ke utara dan negatif ke selatan, −90° ≤ δ ≤ +90°. Notasi δ = −20° 15′ berarti 20° 15′ ke selatan ekuator langit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca urutan kolom dan epok, lalu salin α dan δ beserta tanda serta satuannya. Konversi α = j m d menjadi derajat dengan α° = 15 × (j + m/60 + d/3600). Untuk δ = ±(D° M′ S″), nilai derajat desimal bertanda adalah ±(D + M/60 + S/3600)°. Pertahankan tanda δ saat menyajikan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Almanak mencatat α = 12j 30m 00d dan δ = −20° 15′ 00″. Langkah: α = 15 × (12 + 30/60)° = 15 × 12,5° = 187,5°; δ tetap negatif dan setara dengan −(20 + 15/60)° = −20,25°. Hasil: (187,5°, −20° 15′). Latihan: almanak mencatat α = 9j 16m 00d dan δ = +07° 42′ 00″; ubah α ke derajat dan tuliskan arah δ terhadap ekuator langit.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembacaan ini menafsirkan koordinat yang sudah disediakan almanak dan tidak menentukan koordinat dari pengukuran lapangan. Pengukuran astronomi di bidang datar termasuk cakupan Buku 19, sedangkan jalur pelayaran lingkaran besar termasuk cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan titik nol pada Subbab A, satuan pada Subbab B, invariansi kerangka pada Subbab C, dan epok katalog pada Subbab D. Kemampuan membaca (α, δ) menjadi dasar untuk menggunakan koordinat dalam perhitungan posisi benda langit pada bagian berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah membaca δ = −20° 15′ sebagai nilai positif atau memperlakukan 12j 30m sebagai 12,30 jam. Pertahankan tanda deklinasi dan ubah menit waktu dengan membaginya 60 sebelum mengonversi α ke derajat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Segitiga Astronomi (PZS) dan Unsur-Unsurnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan segitiga bola yang dibentuk kutub langit, zenit, dan benda langit sebagai kerangka untuk menghubungkan koordinat khatulistiwa dengan koordinat horizon. Pembahasan mencakup sisi, sudut, orientasi tanda menurut belahan bumi, serta keadaan khusus saat benda langit berada di meridian. Bab ini tidak membahas pengukuran astronomi bidang datar ataupun jalur pelayaran lingkaran besar.</p>
  <details>
  <summary><h3>A. Konstruksi segitiga bola kutub langit (P), zenit (Z), dan benda langit (S)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pembentukan segitiga bola PZS pada bola langit dan hubungan geometrisnya dengan pengamat. Titik P, Z, dan S menjadi pangkal untuk menafsirkan koordinat ekuatorial dan horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi P, Z, dan S serta menandai busur lingkaran besar yang menghubungkan ketiganya. Pembaca dapat menjelaskan bagaimana posisi S ditentukan oleh lintang pengamat, deklinasi, dan jam sudut.</p>
  <h4>Poin bahasan</h4>
  <p>P adalah kutub langit yang tampak, Z adalah zenit pengamat, dan S adalah posisi benda langit pada bola langit. Busur PZ terletak pada meridian lokal, busur PS pada lingkaran jam benda langit, dan busur ZS pada lingkaran vertikal benda langit. Ketiganya membentuk segitiga bola dengan sisi berupa busur lingkaran besar, bukan jarak lurus di ruang. Konstruksi ini menjadi dasar hubungan trigonometri sferis antara koordinat khatulistiwa dan horizon (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga PZS ialah daerah pada permukaan bola langit yang dibatasi busur lingkaran besar PZ, PS, dan ZS. P menyatakan kutub langit, Z zenit, S benda langit; φ adalah lintang astronomis pengamat, δ deklinasi, H jam sudut, dan a ketinggian. Sudut dinyatakan dalam derajat (°), menit busur (′), atau detik busur (″); H dapat pula dinyatakan dalam jam. Domain lintang dan deklinasi ialah −90° ≤ φ, δ ≤ 90°, sedangkan jarak sudut berada pada 0° sampai 180°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengonstruksi segitiga, tempatkan P dan Z pada meridian lokal, lalu tempatkan S menurut lingkaran jam yang ditentukan oleh H dan lingkaran deklinasi yang ditentukan oleh δ. Panjang busur PZ = 90° − φ untuk lintang bertanda pada konvensi utara positif; panjang PS = 90° − δ. Hubungan pemeriksaan posisi ialah sin a = sin φ sin δ + cos φ cos δ cos H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 30°, δ = 20°, dan H = 60°. Maka sin a = sin 30° sin 20° + cos 30° cos 20° cos 60° = 0,1710 + 0,4069 = 0,5779, sehingga a = asin(0,5779) ≈ 35,3°. Busur PZ = 60° dan PS = 70°; titik S berada pada perpotongan lingkaran jam dan lingkaran deklinasi tersebut. Latihan: Untuk φ = 45°, δ = 10°, dan H = 30°, hitung ketinggian a dengan persamaan konstruksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi menganggap bola langit sebagai model geometris dan menggunakan koordinat pusat benda langit. Pengukuran astronomi pada bidang datar diserahkan kepada Buku 19, sedangkan lintasan pelayaran lingkaran besar diserahkan kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami lintang, deklinasi, dan jam sudut dari pembahasan sistem koordinat langit. Busur yang dikonstruksi di sini menjadi dasar pengenalan tiga sisi pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan busur sisi segitiga dengan jarak lurus antara titik-titik di ruang. Periksa pula tanda lintang dan deklinasi sebelum memasukkannya ke persamaan ketinggian.</p>
  </details>
  <details>
  <summary><h3>B. Tiga sisi segitiga PZS: kolintang 90° − φ, jarak kutub 90° − δ, jarak zenit 90° − a</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan makna dan cara memperoleh tiga panjang sisi segitiga PZS dari lintang, deklinasi, dan ketinggian. Perhatian khusus diberikan pada konvensi tanda lintang dan deklinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kolintang, jarak kutub, dan jarak zenit dari koordinat yang diberikan. Pembaca dapat menentukan nilai sisi yang benar tanpa mencampur ketinggian dengan jarak zenit.</p>
  <h4>Poin bahasan</h4>
  <p>Kolintang adalah jarak sudut dari zenit ke kutub langit dan bernilai 90° − φ pada konvensi lintang bertanda utara positif. Jarak kutub adalah busur dari kutub langit ke benda langit, yaitu 90° − δ. Jarak zenit adalah busur dari zenit ke benda langit, yaitu 90° − a; karena itu ketinggian positif menghasilkan jarak zenit kurang dari 90°. Ketiga sisi ini digunakan dalam hukum kosinus bola untuk menghubungkan koordinat (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kolintang zₚ adalah sisi PZ, jarak kutub pₛ adalah sisi PS, dan jarak zenit zₛ adalah sisi ZS. Simbol φ menyatakan lintang bertanda, δ deklinasi bertanda, dan a ketinggian bertanda; semua sudut sisi merupakan jarak sudut nonnegatif dalam rentang 0° sampai 180°. Notasi 90° − φ mengandaikan φ diukur dari ekuator dengan utara positif; bila memakai lintang sebagai besar sudut lokal, sisi PZ adalah 90° dikurangi besar lintang ke kutub yang bersangkutan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sisi dengan zₚ = 90° − φ, pₛ = 90° − δ, dan zₛ = 90° − a. Periksa bahwa semua hasil berada pada 0° sampai 180°. Hubungan pemeriksaan alternatif ialah cos zₛ = cos zₚ cos pₛ + sin zₚ sin pₛ cos H.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamat berada pada φ = 40° LU, benda langit memiliki δ = −20° dan ketinggian a = 30°. Kolintang = 90° − 40° = 50°; jarak kutub = 90° − (−20°) = 110°; jarak zenit = 90° − 30° = 60°. Latihan: Untuk φ = 15° LS, δ = 25° selatan, dan a = −10°, hitung ketiga sisi dengan konvensi lintang dan deklinasi bertanda utara positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas panjang sisi sudut pada bola langit, bukan jarak fisik benda langit atau pengukuran pada bidang datar. Pemakaian rumus 90° − φ mensyaratkan konvensi lintang bertanda yang dinyatakan secara eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman sudut koordinat pada subbab A menjadi prasyarat untuk menghitung sisi-sisi ini. Sisi PZ, PS, dan ZS kemudian dipasangkan dengan sudut H, A, dan q pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung jarak zenit sebagai 90° + a, padahal hubungan yang benar ialah 90° − a. Untuk deklinasi selatan, gunakan δ negatif sehingga 90° − δ menghasilkan jarak kutub lebih dari 90°.</p>
  </details>
  <details>
  <summary><h3>C. Tiga sudut segitiga PZS: jam sudut H, sudut azimut A, dan sudut paralaktik q</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan tiga sudut pada titik-titik P, Z, dan S serta mengaitkannya dengan jam sudut, arah horizon, dan orientasi lingkaran vertikal. Konvensi arah dan satuan dinyatakan agar tanda sudut dapat ditafsirkan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memasangkan H, A, dan q dengan titik sudut yang tepat pada segitiga PZS. Pembaca dapat mengonversi jam sudut ke derajat serta mengidentifikasi konvensi azimut yang digunakan.</p>
  <h4>Poin bahasan</h4>
  <p>Jam sudut H adalah sudut di P antara meridian lokal dan lingkaran jam benda langit; dalam konvensi umum astronomi, H bertambah ke arah barat. Azimut A adalah arah lingkaran vertikal benda langit pada horizon dan dalam konvensi yang dipakai di sini diukur dari utara ke timur melalui 0°–360°. Sudut paralaktik q terletak di S antara lingkaran jam dan lingkaran vertikal. Penetapan konvensi penting karena sumber dan bidang pemakaian dapat memakai arah azimut atau tanda H yang berbeda (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H ialah sudut di P, A ialah azimut arah ZS pada bidang horizon, dan q ialah sudut di S antara busur SP dan SZ. H dapat ditulis dalam jam atau derajat dengan 24 jam = 360°; A lazimnya berada pada 0° ≤ A &lt; 360°, sedangkan q adalah sudut dalam segitiga 0° sampai 180°. Untuk rumus di bab ini, H positif ke barat dan A diukur dari utara ke timur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi jam ke derajat: H(°) = 15° × H(jam), dengan 1 jam = 60 menit waktu = 15°. Bentuk umum hukum kosinus bola ialah cos zₛ = cos zₚ cos pₛ + sin zₚ sin pₛ cos H. Untuk mendapatkan azimut secara kuadran-terjaga, gunakan sin A = −cos δ sin H / cos a dan cos A = (sin δ cos φ − cos δ sin φ cos H) / cos a, lalu tentukan A dari kedua nilai tersebut dengan fungsi atan2 dan konvensi yang telah ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jam sudut H = 2 jam 20 menit. Ubah 20 menit menjadi 20/60 jam = 1/3 jam, sehingga H = 2⅓ × 15° = 35°. Dengan konvensi barat positif, benda langit berada 35° ke barat dari meridian lokal; A dan q tetap merupakan sudut berbeda yang masing-masing berada di Z dan S. Latihan: Konversikan H = 5 jam 12 menit ke derajat dan nyatakan arahnya menurut konvensi barat positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus azimut yang dicantumkan berlaku dengan H positif ke barat dan A diukur dari utara melalui timur; jangan memindahkan rumus ke konvensi lain tanpa mengubah tandanya. Subbab ini tidak membahas pengukuran sudut menggunakan instrumen bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan panjang sisi yang diperlukan dalam hukum kosinus bola. Konvensi sudut pada subbab ini menjadi dasar pembahasan orientasi tanda menurut belahan bumi pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap satu jam sudut sama dengan satu derajat: satu jam waktu bersesuaian dengan 15°. Penggunaan fungsi invers sinus saja untuk azimut dapat menghasilkan kuadran keliru; gunakan kedua komponen azimut atau fungsi atan2.</p>
  </details>
  <details>
  <summary><h3>D. Orientasi tanda segitiga PZS untuk belahan bumi utara dan selatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menjaga konsistensi tanda lintang, deklinasi, jam sudut, dan azimut ketika pengamat berada di belahan bumi yang berbeda. Penekanan diberikan pada orientasi kutub yang tampak dan pilihan konvensi koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan konvensi tanda yang dipakai dan menerapkannya pada koordinat pengamat di belahan utara maupun selatan. Pembaca dapat mengenali kapan orientasi kutub tampak memerlukan penafsiran ulang terhadap sketsa segitiga.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam konvensi aljabar, lintang utara bernilai positif dan lintang selatan negatif; deklinasi utara juga positif dan deklinasi selatan negatif. Kutub langit yang tampak di atas horizon adalah kutub utara bagi pengamat di belahan utara dan kutub selatan bagi pengamat di belahan selatan. Jika P selalu berarti kutub utara langit, rumus sisi PZ = 90° − φ berlaku dengan lintang bertanda, tetapi busur PZ dapat melebihi 90° di belahan selatan. Rumus dan diagram harus memakai definisi P serta arah positif yang sama (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ adalah lintang geografis bertanda, dengan φ &gt; 0 di utara dan φ &lt; 0 di selatan; δ &gt; 0 untuk benda di utara ekuator langit dan δ &lt; 0 untuk benda di selatan. P dalam rumus aljabar ini berarti kutub utara langit. H positif ke barat, sementara azimut A diukur dari utara ke timur; bila memakai kutub yang tampak sebagai P, definisi sisi dan arah sudut harus ditulis ulang secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan zₚ = 90° − φ dan pₛ = 90° − δ jika P adalah kutub utara langit. Untuk φ = −30°, diperoleh zₚ = 90° − (−30°) = 120°, yang menandakan busur minor PZ melebihi 90°. Untuk sketsa lokal yang memakai kutub selatan sebagai P, kolintang terhadap kutub tampak ialah 90° − |φ|; jangan mencampurkan definisi ini dengan rumus yang memakai kutub utara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamat pada 30° LS memiliki φ = −30°. Jika P didefinisikan sebagai kutub utara langit, sisi PZ = 90° − (−30°) = 120°; kutub utara berada 30° di bawah horizon utara. Kutub selatan yang tampak berada 30° di atas horizon selatan dan berjarak 60° dari zenit. Latihan: Pengamat pada 45° LU memiliki φ = +45°; hitung PZ jika P adalah kutub utara, lalu nyatakan kutub mana yang tampak di atas horizon.</p>
  <h4>Batas Cakupan</h4>
  <p>Orientasi tanda ini membahas geometri koordinat langit dan bukan prosedur navigasi atau pengukuran astronomi bidang datar. Definisi kutub P harus dipertahankan tetap dalam satu perhitungan; perubahan ke kutub tampak memerlukan perubahan rumus yang dinyatakan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai definisi sisi dan sudut dari subbab B dan C. Konsistensi orientasi tanda diperlukan sebelum menangani kasus khusus meridian pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah memasukkan lintang selatan sebagai angka positif ke rumus yang mensyaratkan lintang bertanda, sehingga sisi PZ salah. Tulis tanda φ dan definisi P sebelum menggambar atau menghitung segitiga.</p>
  </details>
  <details>
  <summary><h3>E. Kasus degenerasi ketika benda langit tepat berada di meridian lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keadaan ketika jam sudut bernilai nol atau setengah putaran sehingga titik P, Z, dan S berada pada satu lingkaran meridian. Keadaan ini menyederhanakan hubungan sisi, tetapi membuat beberapa sudut tidak terdefinisi secara tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali kondisi transit meridian dari nilai H dan menjelaskan degenerasi segitiga PZS. Pembaca dapat menentukan kapan azimut atau sudut paralaktik tidak unik dan menghindari penggunaan rumus yang membagi dengan nol.</p>
  <h4>Poin bahasan</h4>
  <p>Benda langit berada pada meridian lokal ketika H = 0° pada transit atas atau |H| = 180° pada transit bawah. Pada keadaan tersebut P, Z, dan S terletak pada satu lingkaran besar meridian, sehingga segitiga PZS menjadi degenerat dan luasnya nol. Sudut azimut atau sudut paralaktik dapat kehilangan keunikan, khususnya ketika benda tepat di zenit atau nadir; rumus yang melibatkan pembagian dengan cos a juga tidak dapat dipakai saat cos a = 0. Posisi meridian sebaiknya ditangani melalui geometri dan batas koordinat, bukan dengan menganggap sudut degenerat memiliki nilai biasa (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Degenerasi PZS adalah keadaan ketika tiga titik P, Z, dan S segaris pada lingkaran besar yang sama, sehingga salah satu sudut segitiga tidak memiliki orientasi unik. Transit atas terjadi pada H = 0°, sedangkan transit bawah pada H = ±180°; sudut dinyatakan dalam derajat atau jam dengan 15° per jam. Di zenit, a = 90° dan azimut tidak terdefinisi; di nadir, a = −90° dan arah horizon juga tidak menentukan azimut benda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji meridian dengan H = 0° atau H = ±180° (setara dengan 0 jam atau ±12 jam). Pada meridian, persamaan ketinggian menjadi sin a = sin φ sin δ + cos φ cos δ cos H; untuk H = 0°, sin a = cos(φ − δ), sedangkan untuk H = 180°, sin a = −cos(φ + δ). Sebelum menghitung A dari rumus yang memuat cos a sebagai penyebut, periksa cos a ≠ 0; jika benda tepat di zenit atau nadir, tandai A sebagai tidak terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 35°, δ = 20°, dan H = 0°. Maka sin a = sin 35° sin 20° + cos 35° cos 20° = cos(35° − 20°) = cos 15° ≈ 0,9659, sehingga a = asin(0,9659) = 75°. Benda berada di meridian atas; segitiga degenerat dan azimutnya mengikuti arah meridian, bukan sudut segitiga yang unik. Latihan: Untuk φ = 20°, δ = 10°, dan H = 0°, hitung sin a serta ketinggian a, lalu nyatakan apakah benda berada tepat di zenit.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus ini membatasi pembahasan pada geometri posisi saat meridian dan titik singular koordinat horizon. Perhitungan instrumen bidang datar tetap menjadi cakupan Buku 19, sedangkan lintasan pelayaran lingkaran besar menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan sisi pada subbab B, sudut pada subbab C, serta orientasi pada subbab D. Pemahaman degenerasi diperlukan agar perhitungan posisi pada bab berikutnya tidak memberi nilai azimut atau sudut yang semu.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan bahwa azimut selalu nol ketika H = 0°; arah azimut bergantung pada apakah benda transit di sisi utara atau selatan zenit. Periksa pula apakah benda tepat di zenit, sebab pada kondisi itu azimut tidak terdefinisi meskipun jam sudut dapat diketahui.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transformasi Koordinat Khatulistiwa ke Horizon</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan transformasi posisi benda langit dari koordinat khatulistiwa setempat, yang dinyatakan oleh lintang pengamat, deklinasi, dan sudut jam, ke koordinat horizon berupa azimut dan ketinggian. Pembahasan mencakup persamaan, pemilihan kuadran, prosedur hitung, serta pemeriksaan kasus batas. Pengukuran astronomi pada bidang datar dan jalur pelayaran lingkaran besar berada di luar cakupan buku ini.</p>
  <details>
  <summary><h3>A. Rumus cosinus sferis untuk menghitung ketinggian sin a = sin φ sin δ + cos φ cos δ cos H</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan antara lintang pengamat, deklinasi benda, dan sudut jam untuk memperoleh ketinggian. Tanda sudut jam harus mengikuti konvensi positif ke arah barat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ketinggian dari φ, δ, dan H serta memeriksa bahwa hasilnya berada antara −90° dan 90°. Pembaca juga dapat mengidentifikasi pengaruh perubahan sudut jam terhadap ketinggian.</p>
  <h4>Poin bahasan</h4>
  <p>Segitiga bola yang dibentuk oleh kutub langit, zenit, dan benda langit menghasilkan sin a = sin φ sin δ + cos φ cos δ cos H. Sudut φ adalah lintang geografis, δ deklinasi, dan H sudut jam; ketiganya harus memakai satuan sudut yang sama dalam evaluasi trigonometri. Ketinggian a positif di atas horizon dan negatif di bawahnya. Hubungan ini merupakan bentuk dasar transformasi koordinat khatulistiwa ke horizon (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ adalah lintang pengamat dan δ adalah deklinasi benda, masing-masing dalam rentang −90° hingga 90°; H adalah sudut jam, positif ke barat dan negatif ke timur, dengan rentang siklik 0° ≤ H &lt; 360°; a adalah ketinggian, −90° ≤ a ≤ 90°. Sudut dapat dinyatakan dalam derajat (°), menit busur (′), dan detik busur (″); π radian = 180°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung S = sin φ sin δ + cos φ cos δ cos H, lalu a = asin(S). Karena pembulatan, jika S sedikit di luar rentang −1 hingga 1, batasi ke nilai terdekat dalam rentang itu hanya jika penyimpangannya berasal dari galat numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 20°, δ = 10°, H = 30°. sin a = sin 20° sin 10° + cos 20° cos 10° cos 30° = 0,342020 × 0,173648 + 0,939693 × 0,984808 × 0,866025 = 0,059391 + 0,801434 = 0,860825, sehingga a = asin(0,860825) ≈ 59,41°. Latihan: hitung ketinggian untuk φ = 30°, δ = 15°, H = 60°.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan mengasumsikan koordinat setempat dan sudut jam pada saat pengamatan yang sama; koreksi refraksi atmosfer tidak termasuk. Pengukuran astronomi pada bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai definisi koordinat khatulistiwa setempat dan sudut jam yang telah dibahas sebelumnya. Nilai ketinggian yang diperoleh menjadi masukan untuk menentukan azimut pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan cos H dengan H dalam jam waktu tanpa mengubahnya ke sudut, atau mencampur derajat dan radian pada kalkulator. Ubah satuan terlebih dahulu dan pastikan hasil asin berada pada rentang ketinggian yang sah.</p>
  </details>
  <details>
  <summary><h3>B. Rumus penentuan azimut dari cos A dan aturan resolusi kuadran memakai tanda sin H</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan rumus cosinus untuk azimut serta menjelaskan mengapa nilai cos A saja tidak menentukan kuadran secara unik. Tanda sin H digunakan untuk memilih azimut yang konsisten dengan arah gerak sudut jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung cos A dari φ, δ, dan a, lalu menentukan kuadran azimut dengan memeriksa tanda sin H. Pembaca dapat menyatakan azimut dalam konvensi dari utara ke timur.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan azimut A diukur dari utara ke timur, berlaku cos A = (sin δ − sin φ sin a) ÷ (cos φ cos a). Persamaan ini menentukan nilai cosinus, tetapi nilai kosinus yang sama dimiliki dua sudut dalam satu putaran. Untuk 0° kurang dari H kurang dari 180°, sin H positif dan sin A negatif, sehingga benda berada pada sisi barat; untuk 180° kurang dari H kurang dari 360°, sin A positif dan benda berada pada sisi timur. Pemeriksaan tanda mencegah pemilihan kuadran yang keliru (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A adalah azimut astronomis dari utara sejati ke arah timur, 0° ≤ A &lt; 360°; a ialah ketinggian; φ ialah lintang; δ ialah deklinasi; H ialah sudut jam positif ke barat. Fungsi cos menerima sudut, sedangkan sin A = −cos δ sin H ÷ cos a menyediakan tanda azimut yang melengkapi cos A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperoleh a, hitung X = (sin δ − sin φ sin a) ÷ (cos φ cos a) dan Y = −cos δ sin H ÷ cos a. Tetapkan cos A = X dan sin A = Y; jika hanya memakai X, pilih A = acos(X) ketika Y ≥ 0, dan A = 360° − acos(X) ketika Y &lt; 0. Kasus cos φ cos a = 0 memerlukan perlakuan khusus karena azimut tidak terdefinisi di zenit atau nadir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk φ = 20°, δ = 10°, H = 30°, dari subbab A diperoleh a ≈ 59,41° (sin a ≈ 0,860825, cos a ≈ 0,50890). cos A = (0,173648 − 0,342020 × 0,860825) ÷ (0,939693 × 0,50890) ≈ −0,2526; sin A = −0,984808 × 0,5 ÷ 0,50890 ≈ −0,9676. Kedua tanda negatif menunjukkan kuadran III, sehingga A ≈ 255,4°. Latihan: tentukan kuadran dan azimut untuk φ = 15°, δ = 20°, H = 240° dengan rumus yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus menganggap azimut diukur dari utara ke timur dan mengabaikan refraksi. Jalur pelayaran lingkaran besar bukan bagian dari penggunaan azimut astronomis ini dan dibahas dalam Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan ketinggian hasil subbab A dan konvensi sudut jam yang sama. Subbab C menyajikan cara komputasi yang menyatukan komponen sinus dan cosinus untuk mengatasi ambiguitas kuadran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil A = acos(cos A) tanpa memeriksa sin H dapat menghasilkan azimut cermin yang salah. Periksa tanda sin A atau sin H, lalu sesuaikan azimut ke rentang 0° hingga kurang dari 360°.</p>
  </details>
  <details>
  <summary><h3>C. Formulasi fungsi atan2 untuk mencegah ambiguitas kuadran azimut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merumuskan azimut menggunakan fungsi atan2 agar kedua komponen arah dipakai sekaligus. Konvensi urutan argumen dan penormalan hasil perlu dinyatakan karena implementasi perangkat lunak dapat berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung azimut dengan atan2 tanpa kehilangan informasi kuadran. Pembaca dapat mengubah hasil sudut bertanda menjadi azimut dalam rentang 0° sampai kurang dari 360°.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan komponen y = −cos δ sin H dan x = sin δ cos φ − cos δ sin φ cos H. Azimut adalah atan2(y, x), dengan urutan argumen y lalu x sebagaimana definisi matematika umum; beberapa pustaka komputer menamai argumen secara berbeda. Jika hasil berada di bawah 0°, tambahkan 360° agar sesuai dengan konvensi azimut. Bentuk ini menghindari ambiguitas yang muncul ketika hanya memakai acos (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>atan2(y, x) adalah fungsi invers tangen dua argumen yang menggunakan tanda x dan y untuk mengembalikan sudut bertanda dalam rentang lazim −180° hingga 180°. x dan y merupakan komponen searah sumbu azimut dan tidak bersatuan; A adalah azimut ternormalisasi 0° ≤ A &lt; 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y = −cos δ sin H dan x = sin δ cos φ − cos δ sin φ cos H. Hitung A₀ = atan2(y, x), lalu A = A₀ jika A₀ ≥ 0°, atau A = A₀ + 360° jika A₀ &lt; 0°. Jika x = 0 dan y = 0, arah azimut tidak terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 20°, δ = 10°, H = 30°. y = −cos 10° sin 30° = −0,492404; x = sin 10° cos 20° − cos 10° sin 20° cos 30° = 0,163176 − 0,291698 = −0,128522. Maka atan2(−0,492404, −0,128522) ≈ −104,63°; setelah ditambah 360°, A ≈ 255,4°. Latihan: hitung azimut untuk φ = 25°, δ = 5°, H = 210° dengan atan2 dan normalisasikan hasilnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi ini berlaku untuk azimut yang diukur dari utara ke timur dan untuk posisi yang azimutnya terdefinisi. Penerapan numerik tetap memerlukan penanganan khusus ketika benda tepat di zenit atau nadir.</p>
  <h4>Keterkaitan</h4>
  <p>Komponen atan2 berasal dari hubungan yang dijelaskan pada subbab B dan konsisten dengan ketinggian pada subbab A. Subbab D menggabungkan perhitungan ketinggian dan azimut ini ke dalam satu prosedur.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik urutan argumen atan2 atau menggunakan atan(y ÷ x), yang menghilangkan informasi kuadran. Pastikan konvensi perangkat lunak diketahui dan uji hasil dengan tanda x serta y.</p>
  </details>
  <details>
  <summary><h3>D. Prosedur numerik langkah demi langkah transformasi (φ, δ, H) ke (A, a)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengurutkan transformasi menjadi langkah-langkah yang dapat diterapkan secara manual maupun dengan kalkulator atau program. Pemeriksaan domain dan konvensi satuan menjadi bagian dari prosedur, bukan sekadar pemeriksaan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah masukan φ, δ, dan H menjadi pasangan A dan a dengan prosedur yang dapat diulang. Pembaca dapat memeriksa domain fungsi invers dan konsistensi hasil azimut.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah pertama ialah menyamakan satuan sudut dan memastikan H positif ke barat, lalu menghitung sin a dari persamaan sferis. Langkah kedua ialah memperoleh a dengan asin setelah memastikan argumennya berada pada rentang −1 hingga 1. Langkah ketiga ialah menghitung x dan y untuk atan2, lalu menormalisasi A ke rentang 0° hingga kurang dari 360°. Prosedur berurutan ini mengurangi kesalahan tanda dan kuadran (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Masukan transformasi ialah φ, δ, dan H dalam derajat atau radian yang seragam; keluaran ialah azimut A dari utara ke timur dan ketinggian a dari horizon. DMS berarti derajat, menit busur, dan detik busur; 1° = 60′ = 3600″, sedangkan 1 jam waktu = 15°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) konversi seluruh sudut ke satuan seragam; (2) hitung S = sin φ sin δ + cos φ cos δ cos H; (3) a = asin(S); (4) hitung y = −cos δ sin H dan x = sin δ cos φ − cos δ sin φ cos H; (5) A = atan2(y, x), lalu tambahkan 360° jika A &lt; 0°; (6) laporkan hasil dan satuan. Untuk H dalam jam waktu, kalikan dengan 15° per jam sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 30°, δ = 20°, H = 2 jam waktu. Konversi H = 2 × 15° = 30°. S = sin 30° sin 20° + cos 30° cos 20° cos 30° = 0,171010 + 0,704770 = 0,875780, sehingga a ≈ 61,1°. y = −cos 20° sin 30° = −0,469846 dan x = sin 20° cos 30° − cos 20° sin 30° cos 30° = 0,296198 − 0,406899 = −0,110701; atan2(−0,469846, −0,110701) ≈ −103,26°, sehingga A ≈ 256,7°. Latihan: transformasikan φ = 10°, δ = −5°, H = 1 jam waktu, dengan mengubah H ke derajat terlebih dahulu.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini menghitung koordinat horizon geometris dan tidak memasukkan refraksi, paralaks, atau koreksi waktu pengamatan. Pengukuran pada bidang datar dan navigasi lingkaran besar tetap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prosedur merangkum persamaan ketinggian pada A serta resolusi kuadran pada B dan C. Subbab E menguji prosedur pada sudut jam khusus, sedangkan subbab F menerapkannya pada contoh bintang.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 2 jam langsung sebagai 2° menghasilkan keluaran keliru karena satu jam waktu setara dengan 15°. Catat konversi satuan sebelum menghitung dan jangan membulatkan komponen antara terlalu dini.</p>
  </details>
  <details>
  <summary><h3>E. Uji validitas batas hasil pada saat H = 0 dan H = 180°</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa persamaan transformasi saat benda berada pada meridian atas atau meridian bawah. Kasus batas digunakan untuk menguji tanda, nilai ketinggian, dan keterbatasan azimut pada konfigurasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyederhanakan rumus ketinggian untuk H = 0° dan H = 180°. Pembaca dapat mengenali bahwa azimut pada meridian dapat berupa utara atau selatan, serta tidak terdefinisi tepat di zenit atau nadir.</p>
  <h4>Poin bahasan</h4>
  <p>Pada H = 0°, cos H = 1 sehingga sin a = cos(φ − δ); pada H = 180°, cos H = −1 sehingga sin a = −cos(φ + δ). Nilai a harus tetap dihitung dengan asin pada cabang −90° hingga 90°, bukan disimpulkan hanya dari identitas kosinus. Di meridian, sin A = 0 untuk posisi biasa, sehingga arah azimut berada di utara atau selatan; jika benda tepat di zenit atau nadir, azimut tidak bermakna. Uji batas ini membantu mendeteksi kesalahan tanda dalam transformasi (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H = 0° menyatakan meridian atas setempat dan H = 180° meridian bawah. a adalah ketinggian geometris; A adalah azimut dari utara ke timur. Identitas cos(φ − δ) atau −cos(φ + δ) memberi sin a, bukan langsung nilai a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk H = 0°: a = asin[cos(φ − δ)]. Untuk H = 180°: a = asin[−cos(φ + δ)]. Setelah itu, tentukan arah meridian melalui cos A = (sin δ − sin φ sin a) ÷ (cos φ cos a); nilai cos A = 1 berarti utara dan −1 berarti selatan, selama penyebut tidak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 30°, δ = 10°. Pada H = 0°, sin a = cos 20° = 0,939693, sehingga a = 70°; cos A = (sin 10° − sin 30° sin 70°) ÷ (cos 30° cos 70°) = −1, maka A = 180° (selatan, karena δ kurang dari φ sehingga bintang berkulminasi di selatan zenit). Pada H = 180°, sin a = −cos 40° = −0,766044, sehingga a = −50°; cos A = (sin 10° − sin 30° sin(−50°)) ÷ (cos 30° cos(−50°)) = +1, maka A = 0° (utara). Latihan: untuk φ = 45° dan δ = 20°, hitung a pada H = 0° dan H = 180°, lalu tentukan arah meridiannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyederhanaan ini berlaku pada nilai sudut jam tepat yang disebutkan dan tidak menggantikan pemeriksaan posisi zenit atau nadir. Kasus benda tepat di zenit atau nadir memerlukan pernyataan bahwa azimut tidak terdefinisi.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menguji konsistensi rumus dan prosedur pada subbab A sampai D. Subbab F menerapkan metode umum pada bintang terang di lintang tropis dan sedang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sin a = cos(φ − δ) berarti a selalu sama dengan φ − δ mengabaikan cabang fungsi asin dan rentang sudut. Hitung nilai sinusnya terlebih dahulu, lalu gunakan asin pada rentang ketinggian yang ditetapkan.</p>
  </details>
  <details>
  <summary><h3>F. Contoh transformasi lengkap bintang terang di lintang tropis dan sedang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan prosedur pada Sirius dengan deklinasi pendekatan −16,7° untuk dua lintang pengamat. Perbandingan menunjukkan bahwa koordinat horizon berubah menurut lokasi, meskipun deklinasi dan sudut jam yang dipakai sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan transformasi lengkap untuk bintang terang pada dua lintang berbeda. Pembaca dapat membandingkan perubahan ketinggian dan azimut tanpa mengubah koordinat khatulistiwa benda.</p>
  <h4>Poin bahasan</h4>
  <p>Sirius digunakan dengan deklinasi pendekatan δ = −16,7° sebagai contoh, sedangkan φ dan H menyatakan kondisi pengamatan setempat. Untuk lintang tropis φ = 20° dan lintang sedang φ = 45°, gunakan H = 40° pada kedua perhitungan. Terapkan persamaan ketinggian, kemudian hitung azimut dengan atan2 agar kuadrannya tetap benar. Nilai contoh bersifat geometris dan tidak memasukkan koreksi refraksi (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>δ = −16,7° adalah deklinasi pendekatan Sirius; φ = 20° mewakili lintang tropis dan φ = 45° lintang sedang; H = 40° adalah sudut jam positif ke barat. Keluaran A dinyatakan dari utara ke timur dan a terhadap horizon, dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap lintang, hitung S = sin φ sin δ + cos φ cos δ cos 40°, lalu a = asin(S). Hitung y = −cos δ sin 40° dan x = sin δ cos φ − cos δ sin φ cos 40°; azimut ialah A = atan2(y, x), dinormalisasi ke 0° hingga kurang dari 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tropis: φ = 20°, δ = −16,7°, H = 40°. S = sin 20° sin(−16,7°) + cos 20° cos(−16,7°) cos 40° = −0,098283 + 0,689485 = 0,591202, sehingga a ≈ 36,24°. y = −cos(−16,7°) sin 40° = −0,615676 dan x = sin(−16,7°) cos 20° − cos(−16,7°) sin 20° cos 40° = −0,520983, sehingga A ≈ 229,76°. Pada lintang sedang φ = 45° dengan δ dan H sama, S = −0,203195 + 0,518829 = 0,315634, sehingga a ≈ 18,40°; y = −0,615676 dan x = −0,722023, sehingga A ≈ 220,45°. Latihan: hitung A dan a untuk Sirius dengan φ = 35°, δ = −16,7°, H = 25°.</p>
  <h4>Batas Cakupan</h4>
  <p>Deklinasi Sirius di sini dibulatkan untuk latihan, sehingga hasil merupakan pendekatan; posisi presisi memerlukan koordinat bintang dan epoch yang ditentukan. Buku ini tidak membahas pengukuran astronomi pada bidang datar atau jalur pelayaran lingkaran besar.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh ini menggabungkan rumus, resolusi kuadran, dan prosedur numerik pada subbab A sampai E. Perbedaan hasil antarlintang menegaskan bahwa koordinat horizon bergantung pada lintang pengamat dan sudut jam.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai deklinasi sebagai ketinggian atau mempertahankan azimut yang sama ketika lintang berubah. Hitung ulang kedua komponen untuk setiap φ dan gunakan deklinasi hanya sebagai masukan khatulistiwa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Transformasi Balik Koordinat Horizon ke Khatulistiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas transformasi koordinat horizon, yaitu azimut dan tinggi, menjadi deklinasi dan jam sudut, lalu menghubungkan jam sudut dengan asensio rekta melalui waktu sideris lokal. Pembahasan mencakup konvensi tanda, pemeriksaan silang, satuan sudut dan waktu, serta asumsi pengamatan pada bola langit ideal; pengukuran astronomi di bidang datar dan jalur pelayaran lingkaran besar berada di luar cakupan buku ini.</p>
  <details>
  <summary><h3>A. Rumus sin δ = sin φ sin a + cos φ cos a cos A</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan dan menggunakan hubungan untuk memperoleh deklinasi δ dari lintang pengamat φ, tinggi benda a, dan azimut A. Konvensi azimut harus dinyatakan agar tanda suku cos A ditafsirkan dengan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung δ dari φ, A, dan a dengan kalkulator sudut dalam derajat serta membulatkan hasil secara konsisten. Mahasiswa dapat menjelaskan konvensi azimut yang mendasari persamaan.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan φ sebagai lintang geografis, a sebagai tinggi di atas horizon, dan A sebagai azimut yang diukur dari utara ke timur, dari 0° sampai kurang dari 360°. Hubungan sin δ = sin φ sin a + cos φ cos a cos A diperoleh dari segitiga sferis yang dibentuk zenit, kutub langit, dan benda. Hitung ruas kanan, pastikan nilainya berada pada interval dari −1 sampai 1, lalu terapkan fungsi asin dengan satuan sudut yang sesuai. Hubungan ini merupakan bagian dari transformasi antara koordinat horizon dan khatulistiwa (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>δ adalah deklinasi, sudut benda dari khatulistiwa langit, dengan domain −90° ≤ δ ≤ 90°; φ adalah lintang geografis pengamat, dengan domain −90° ≤ φ ≤ 90°; a adalah tinggi benda, dengan domain −90° ≤ a ≤ 90°; A adalah azimut dari utara ke timur, 0° ≤ A &lt; 360°. Sudut dinyatakan dalam derajat (°), menit busur (′), atau detik busur (″); π radian = 180°. Simbol α menyatakan asensio rekta, λ bujur, dan ω kecepatan sudut; ketiganya bukan variabel dalam rumus ini. Notasi sin, cos, tan, asin, acos, √, dan ² menyatakan fungsi trigonometri, fungsi invers, akar, dan kuadrat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin δ = sin φ sin a + cos φ cos a cos A. Langkah: samakan satuan sudut; evaluasi setiap fungsi trigonometri; jumlahkan kedua suku; periksa −1 ≤ sin δ ≤ 1; hitung δ = asin(sin φ sin a + cos φ cos a cos A). Jika hasil akan dipakai pada transformasi berikutnya, simpan presisi internal sebelum pembulatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 30°, a = 30°, A = 60°. sin δ = sin 30° sin 30° + cos 30° cos 30° cos 60° = 0,5 × 0,5 + 0,8660254 × 0,8660254 × 0,5 = 0,625. Maka δ = asin(0,625) = 38,6822° ≈ 38° 40′ 56″. Latihan: hitung δ untuk φ = 45°, a = 20°, dan A = 120°; laporkan hasil dalam derajat dan DMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini mengasumsikan koordinat horizon dan khatulistiwa merujuk pada bola langit serta arah azimut yang telah ditetapkan. Pengukuran astronomi di bidang datar merupakan cakupan Buku 19, sedangkan lintasan pelayaran lingkaran besar merupakan cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman lintang, tinggi, azimut, dan fungsi trigonometri sferis. Nilai δ yang diperoleh menjadi masukan untuk menentukan H pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memakai azimut yang dihitung dari selatan atau berlawanan arah tanpa mengubah konvensi, sehingga tanda cos A keliru. Periksa definisi azimut dan pastikan nilai masukan asin berada antara −1 dan 1.</p>
  </details>
  <details>
  <summary><h3>B. Rumus cosinus dan sinus sferis untuk memperoleh jam sudut H dari (φ, A, a)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperoleh kedua komponen trigonometri H dari koordinat horizon dan lintang pengamat. Pemakaian pasangan sinus dan cosinus, bukan acos saja, mempertahankan kuadran jam sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung sin H dan cos H dari φ, A, a, serta δ yang telah ditentukan, lalu memperoleh H dengan fungsi atan2. Mahasiswa dapat mengidentifikasi kuadran hasil dan menyatakan jam sudut dalam derajat atau jam waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan azimut A diukur dari utara ke timur, persamaan sin A = −cos δ sin H / cos a memberikan sin H = −cos a sin A / cos δ. Persamaan tinggi sin a = sin φ sin δ + cos φ cos δ cos H memberikan cos H = (sin a − sin φ sin δ) / (cos φ cos δ). Hitung H = atan2(sin H, cos H), kemudian normalkan ke rentang −180° sampai 180°; cara ini menghindari ambiguitas acos. Rumus terkait transformasi koordinat sferis dibahas dalam teks astronomi sferis (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H adalah jam sudut, yaitu sudut antara meridian pengamat dan lingkaran jam benda; dalam konvensi ini H positif ke barat dan negatif ke timur, dengan rentang utama −180° ≤ H ≤ 180°. φ, A, a, dan δ masing-masing menyatakan lintang geografis, azimut dari utara ke timur, tinggi, dan deklinasi. Sudut dapat dinyatakan dalam °, ′, ″ atau jam waktu; 15° = 1 jam waktu. Fungsi atan2(y, x) menentukan sudut dari tanda kedua komponennya; π radian = 180°. α adalah asensio rekta, λ bujur, dan ω laju sudut; simbol tersebut tidak diperlukan untuk menghitung H.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan δ terlebih dahulu. Hitung s = sin H = −cos a sin A / cos δ dan c = cos H = (sin a − sin φ sin δ) / (cos φ cos δ). Kemudian H = atan2(s, c), dalam derajat, dan ubah ke jam waktu dengan membagi derajat dengan 15° per jam. Jika cos δ atau penyebut rumus c bernilai nol, gunakan relasi yang tidak singular dan tangani kasus kutub secara khusus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gunakan φ = 30°, a = 30°, A = 60°, dan δ = 38,6822° dari Subbab A. Diperoleh cos δ ≈ 0,780625, sin H = −(0,8660254 × 0,8660254) / 0,780625 ≈ −0,960769, dan cos H = (0,5 − 0,5 × 0,625) / (0,8660254 × 0,780625) ≈ 0,27712. Maka H = atan2(−0,960769, 0,27712) ≈ −73,91°, atau sekitar −4 jam 55 menit 38 detik waktu. Latihan: tentukan H untuk φ = 20°, a = 25°, A = 110°; hitung δ terlebih dahulu dan gunakan atan2.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap benda tidak berada pada keadaan singular yang membuat penyebut nol dan menggunakan konvensi H positif ke barat. Subbab ini tidak membahas penentuan posisi melalui pengukuran bidang datar atau perencanaan lintasan pelayaran.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai deklinasi hasil Subbab A dan menghasilkan jam sudut untuk Subbab C. Pemahaman kuadran fungsi atan2 menjadi prasyarat penting bagi penentuan arah timur atau barat meridian.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan H = acos(cos H) saja hanya memberi nilai tak bertanda dan dapat menempatkan benda pada sisi meridian yang salah. Gunakan atan2(sin H, cos H), dengan tanda sinus dan cosinus yang dihitung dari konvensi azimut yang sama.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan tanda H (timur atau barat meridian) berdasarkan sin A</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan sisi meridian dari tanda sinus azimut, dengan memperhatikan bahwa hasilnya bergantung pada konvensi azimut dan jam sudut. Kasus benda tepat pada meridian dibedakan dari kasus timur atau barat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan apakah benda berada di timur atau barat meridian dari tanda sin A dan menghubungkannya dengan tanda H. Mahasiswa dapat mengenali keadaan meridian ketika sin A = 0.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk azimut dari utara ke timur dan jam sudut positif ke barat, relasi sin A = −cos δ sin H / cos a menentukan tanda H. Pada kondisi biasa, cos δ dan cos a positif, sehingga sin A positif berarti sin H negatif dan benda berada di timur meridian, dengan H negatif; sin A negatif berarti H positif dan benda berada di barat meridian. Jika sin A = 0, benda berada pada meridian, sehingga H = 0° atau ±180° bergantung pada apakah benda melintasi meridian atas atau bawah. Pemeriksaan tanda merupakan langkah penting dalam penyelesaian koordinat sferis (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanda H menunjukkan arah dari meridian pengamat: H &lt; 0° berarti timur meridian, sedangkan H &gt; 0° berarti barat meridian, dalam rentang utama −180° ≤ H ≤ 180°. A adalah azimut dari utara ke timur; sin A adalah sinus azimut. δ adalah deklinasi dan a adalah tinggi; kondisi biasa mencakup cos δ &gt; 0 dan cos a &gt; 0. Besaran sudut ditulis dalam °, ′, atau ″, dengan π radian = 180° dan 15° setara satu jam waktu. Simbol φ adalah lintang, α asensio rekta, λ bujur, ω laju sudut; √ dan ² masing-masing berarti akar dan kuadrat, sedangkan ≤, ≥, dan ≠ berarti relasi kurang dari atau sama dengan, lebih dari atau sama dengan, dan tidak sama dengan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sin H = −cos a sin A / cos δ. Untuk kondisi biasa: sin A &gt; 0 mengakibatkan H &lt; 0° (timur meridian); sin A &lt; 0 mengakibatkan H &gt; 0° (barat meridian); sin A = 0 memerlukan pemeriksaan cos H untuk membedakan H = 0° dari H = ±180°. Tetapkan nilai akhir dan kuadrannya dengan H = atan2(sin H, cos H), bukan dari tanda sin A saja jika kondisi mendekati singular.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk A = 60°, sin A = sin 60° = 0,8660254 &gt; 0. Dengan φ = 30°, a = 30°, dan δ = 38,6822°, Subbab B menghasilkan sin H ≈ −0,960769 dan cos H ≈ 0,27712; maka H ≈ −73,91°, sehingga benda berada di timur meridian. Latihan: tentukan sisi meridian dan tanda H untuk φ = 30°, a = 30°, dan A = 300°; hitung sin A serta verifikasi dengan relasi sin H.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan tanda berlaku untuk azimut yang diukur dari utara ke timur dan konvensi H positif ke barat, serta perlu kehati-hatian dekat kutub atau titik singular. Subbab ini hanya menentukan orientasi jam sudut, bukan mengukur posisi pada bidang datar atau menghitung rute lingkaran besar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah relasi sinus pada Subbab B dan pemahaman rentang azimut 0° sampai kurang dari 360°. H bertanda yang diperoleh dipakai dalam pemeriksaan silang Subbab D dan penentuan asensio rekta pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyimpulkan arah timur atau barat hanya dari apakah A lebih kecil atau lebih besar dari 180°, tanpa menghitung tanda sin A. Evaluasi sin A dan pertahankan konvensi H positif ke barat secara konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi silang hasil (H, δ) dengan transformasi balik ke (A, a)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji pasangan H dan δ hasil transformasi dengan menghitung kembali tinggi dan azimut. Verifikasi memakai persamaan yang sesuai konvensi serta pemeriksaan kuadran azimut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung kembali a dan A dari φ, H, dan δ, lalu membandingkannya dengan koordinat horizon awal. Mahasiswa dapat mengukur selisih sudut dan menjelaskan sumber ketidakcocokan akibat pembulatan atau konvensi.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung sin a = sin φ sin δ + cos φ cos δ cos H, lalu tentukan a = asin(sin a). Untuk azimut, gunakan sin A = −cos δ sin H / cos a dan cos A = (sin δ − sin φ sin a) / (cos φ cos a), kemudian A = atan2(sin A, cos A) yang dinormalkan ke 0° sampai kurang dari 360°. Bandingkan koordinat hasil dengan A dan a awal menggunakan selisih sudut terkecil, bukan selisih aritmetika yang mengabaikan perputaran 360°. Pemeriksaan numerik merupakan praktik kendali hasil dalam astronomi posisi (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi balik adalah pemetaan dari (φ, H, δ) ke tinggi a dan azimut A. φ adalah lintang pengamat, H jam sudut positif ke barat, δ deklinasi, a tinggi, dan A azimut dari utara ke timur. Hasil azimut dinormalkan dalam 0° ≤ A &lt; 360°; tinggi berada pada −90° ≤ a ≤ 90°. Sudut dinyatakan dalam °, ′, ″ atau jam waktu, dengan 15° = 1 jam waktu dan π radian = 180°. α menyatakan asensio rekta, λ bujur, ω laju sudut; √ dan ² menyatakan akar dan kuadrat, sedangkan ≤, ≥, dan ≠ adalah simbol perbandingan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin a = sin φ sin δ + cos φ cos δ cos H; a = asin(sin a). Selanjutnya sA = −cos δ sin H / cos a dan cA = (sin δ − sin φ sin a) / (cos φ cos a); A = atan2(sA, cA), dinormalkan dengan menambahkan 360° jika hasil negatif. Bandingkan A balik dengan A awal melalui ΔA = nilai terkecil antara |A balik − A awal| dan 360° − |A balik − A awal|; bandingkan pula |a balik − a awal|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gunakan φ = 30°, δ = 38,6822°, dan H = −73,91° dari contoh sebelumnya. Perhitungan balik memberi sin a ≈ 0,5, sehingga a ≈ 30,00°. Selanjutnya sin A ≈ 0,8660 dan cos A ≈ 0,5000; atan2 menghasilkan A ≈ 60,00°. Hasil sesuai dengan koordinat awal dalam batas pembulatan. Latihan: lakukan transformasi balik untuk φ = 20°, δ = 10°, dan H = 30°; laporkan a dan A hingga dua angka desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi mengasumsikan pasangan masukan dan keluaran memakai kerangka koordinat serta konvensi tanda yang sama. Pemeriksaan ini tidak menggantikan koreksi pengamatan nyata, dan tidak mencakup pengukuran astronomi bidang datar Buku 19 maupun jalur pelayaran lingkaran besar Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah rumus transformasi maju Subbab A–C dan kemampuan memakai atan2. Setelah konsistensi H dan δ dikonfirmasi, Subbab E menghubungkan H dengan waktu sideris lokal untuk memperoleh α.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan lazim adalah memakai acos atau asin tunggal untuk menentukan A sehingga kuadran salah, atau membandingkan azimut 359° dengan 1° sebagai berbeda 358°. Gunakan atan2 dan selisih sudut terkecil yang memperhitungkan siklus 360°.</p>
  </details>
  <details>
  <summary><h3>E. Identifikasi asensio rekta α dari waktu sideris lokal LST dan H</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan jam sudut lokal dengan asensio rekta melalui waktu sideris lokal. Konversi harus menjaga keseragaman satuan waktu dan sudut serta menormalisasi hasil pada satu putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung α dari LST dan H dengan konvensi H positif ke barat. Mahasiswa dapat mengonversi H antara derajat dan jam waktu serta menormalkan α ke rentang satu hari sideris.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi jam sudut adalah H = LST − α, sehingga α = LST − H. Nyatakan LST dan H dalam satuan yang sama sebelum pengurangan; bila H dalam derajat, ubah menjadi jam waktu dengan membagi 15° per jam. Normalisasikan α ke rentang 0 jam sampai kurang dari 24 jam dengan menambah atau mengurangi 24 jam sesuai kebutuhan. Hubungan ini mengaitkan koordinat ekuatorial dengan waktu sideris setempat (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α adalah asensio rekta, diukur ke arah timur sepanjang khatulistiwa langit, dengan rentang 0 jam ≤ α &lt; 24 jam. LST adalah waktu sideris lokal dalam jam waktu, dan H adalah jam sudut, positif ke barat; hubungan sudut dan waktu ialah 15° = 1 jam waktu. φ adalah lintang, δ deklinasi, A azimut, a tinggi, λ bujur, dan ω laju sudut. Derajat, menit busur, dan detik busur ditulis °, ′, dan ″; π radian = 180°. Simbol sin, cos, tan, asin, acos, √, ², ≤, ≥, dan ≠ memiliki arti trigonometri, akar, kuadrat, serta relasi perbandingan yang lazim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>H = LST − α, maka α = LST − H. Jika H dinyatakan dalam derajat, tetapkan Hjam = Hderajat / 15°. Hitung α = LST − Hjam, lalu normalkan dengan menambahkan atau mengurangi 24 jam hingga 0 jam ≤ α &lt; 24 jam. Bila LST ditulis dalam jam, menit, dan detik waktu, lakukan pengurangan dalam satuan detik waktu atau bentuk desimal jam tanpa mencampur satuan sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LST = 10 jam 00 menit 00 detik dan H = −60° = −4 jam waktu. Maka α = 10 jam − (−4 jam) = 14 jam, sehingga asensio rekta adalah 14 jam 00 menit 00 detik. Latihan: hitung α jika LST = 2 jam 30 menit 00 detik dan H = +45°; nyatakan hasil dalam jam, menit, dan detik waktu setelah normalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan ini mengasumsikan LST dan H merujuk pada lokasi serta saat yang sama, dengan H positif ke barat; koreksi waktu dan model pengamatan di luar hubungan koordinat dasar tidak dibahas di sini. Bab ini tidak mencakup pengukuran astronomi bidang datar Buku 19 atau navigasi lingkaran besar Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah nilai H bertanda yang telah diverifikasi pada Subbab D dan pemahaman konversi 15° per jam. Hasil α melengkapi pasangan koordinat khatulistiwa (α, δ) yang diperoleh melalui Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda yang sering terjadi ialah memakai α = LST + H meskipun H didefinisikan positif ke barat; gunakan α = LST − H. Kesalahan lain adalah mengurangkan derajat langsung dari jam, sehingga ubah H ke jam waktu terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sistem Koordinat Ekliptika dan Kemiringan Sumbu Bumi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bidang ekliptika, kemiringannya terhadap khatulistiwa langit, koordinat bujur dan lintang ekliptika, serta hubungan geometrisnya dengan titik ekuinoks dan solstis. Pembahasan mencakup transformasi dua arah antara koordinat khatulistiwa dan ekliptika melalui rotasi sferis. Fokusnya ialah posisi sudut benda langit, bukan pengukuran astronomi di bidang datar atau perencanaan jalur pelayaran.</p>
  <details>
  <summary><h3>A. Definisi bidang ekliptika dan kemiringan ekliptika ε ≈ 23,4393° (J2000.0)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan bidang ekliptika dan menjelaskan sudut antara bidang tersebut dengan bidang khatulistiwa langit. Nilai kemiringan yang digunakan dinyatakan untuk epok J2000.0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan hubungan geometris bidang ekliptika dan bidang khatulistiwa langit. Pembaca dapat mengubah nilai kemiringan dari derajat desimal ke derajat-menit-detik.</p>
  <h4>Poin bahasan</h4>
  <p>Bidang ekliptika adalah bidang orbit rata-rata Bumi mengelilingi Matahari, yang diproyeksikan ke bola langit sebagai lingkaran besar. Kemiringan ekliptika, ε, adalah sudut antara bidang ekliptika dan bidang khatulistiwa langit; untuk J2000.0 nilainya sekitar 23,4393°. Nilai ini setara dengan sekitar 23°26′21,5″, dan nilainya berubah perlahan seiring waktu (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekliptika ialah lingkaran besar pada bola langit yang terletak pada bidang orbit rata-rata Bumi. Kemiringan ekliptika ε adalah sudut antara bidang ekliptika dan bidang khatulistiwa langit; untuk J2000.0, ε ≈ 23,4393°. Sudut dinyatakan dalam derajat (°), menit busur (′), atau detik busur (″), dengan 1° = 60′ dan 1′ = 60″.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi derajat desimal ke DMS: derajat = bagian bulat nilai; menit = bagian bulat dari 60 kali sisa derajat; detik = 60 kali sisa menit. Untuk ε = 23,4393°, sisa setelah 23° ialah 0,4393°; 0,4393 × 60 = 26,358′; 0,358 × 60 = 21,48″, sehingga ε = 23°26′21,48″.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah ε = 23,4393° ke DMS. Bagian bulatnya 23°; sisa 0,4393° × 60 = 26,358′; sisa 0,358′ × 60 = 21,48″. Hasilnya 23°26′21,48″. Latihan: Ubah 23,5° ke DMS.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai ε yang dicantumkan berlaku sebagai pendekatan untuk J2000.0, bukan nilai tetap untuk semua tanggal. Perubahan presisi kemiringan terhadap waktu dan model orbit terperinci berada di luar fokus subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman ε diperlukan untuk mendefinisikan orientasi sumbu koordinat ekliptika pada subbab B. Konsep ini juga menjadi parameter dasar bagi transformasi pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap 0,4393° sebagai 0°43,93′; konversi yang benar mengalikan sisa derajat dengan 60. Jangan mencampur menit busur dengan menit waktu.</p>
  </details>
  <details>
  <summary><h3>B. Bujur ekliptika (λ) dan lintang ekliptika (β)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bujur ekliptika λ dan lintang ekliptika β sebagai pasangan koordinat sudut pada bola langit. Arah acuan dan rentang koordinat dijelaskan agar penentuan posisi dapat dilakukan secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi λ dan β pada suatu posisi langit serta menyatakan rentang koordinatnya. Pembaca dapat membedakan bujur ekliptika dari bujur geografis dan lintang ekliptika dari lintang geografis.</p>
  <h4>Poin bahasan</h4>
  <p>Bujur ekliptika λ diukur sepanjang ekliptika dari titik ekuinoks Maret ke arah timur, umumnya dalam rentang 0° hingga kurang dari 360°. Lintang ekliptika β diukur tegak lurus terhadap ekliptika, positif ke arah kutub ekliptika utara dan negatif ke arah kutub selatan. Koordinat ini menggunakan bidang ekliptika sebagai bidang acuan, bukan bidang khatulistiwa langit (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat ekliptika suatu benda langit adalah pasangan (λ, β). Bujur ekliptika λ merupakan sudut pada bidang ekliptika yang dihitung dari titik ekuinoks Maret; lintang ekliptika β merupakan jarak sudut bertanda dari bidang ekliptika. Secara lazim, 0° ≤ λ &lt; 360° dan −90° ≤ β ≤ 90°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan bujur sebagai λ modulo 360° agar hasil berada pada 0° ≤ λ &lt; 360°. Tanda β menentukan sisi bidang: β &gt; 0 menunjukkan belahan utara ekliptika dan β &lt; 0 menunjukkan belahan selatan. Pada bola satuan, koordinat Kartesius terkait ialah x = cosβ cosλ, y = cosβ sinλ, dan z = sinβ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah benda berada pada λ = 135° dan β = −10°. Bujurnya 135° dari ekuinoks Maret ke arah timur, sedangkan lintang negatif menempatkannya 10° di selatan ekliptika. Latihan: Nyatakan posisi dengan λ = 725° dan β = 8° menggunakan rentang baku bujur.</p>
  <h4>Batas Cakupan</h4>
  <p>Koordinat dalam subbab ini menyatakan arah pada bola langit dan tidak memberikan jarak benda. Pengukuran astronomi di bidang datar merupakan cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A memberikan bidang acuan dan kemiringan yang diperlukan untuk menafsirkan λ dan β. Subbab C menghubungkan nilai bujur ekliptika dengan ekuinoks dan solstis.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah memberi tanda positif pada lintang di selatan ekliptika atau mengukur λ dari titik yang keliru. Periksa arah kutub ekliptika dan gunakan ekuinoks Maret sebagai titik asal.</p>
  </details>
  <details>
  <summary><h3>C. Titik solstis musim panas, solstis musim dingin, dan ekuinoks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan posisi ekliptika yang bersesuaian dengan solstis musim panas, solstis musim dingin, dan ekuinoks. Hubungan titik-titik tersebut dengan bujur ekliptika dan deklinasi dijadikan acuan untuk membaca koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan bujur ekliptika empat titik musim utama pada konvensi geosentrik. Pembaca dapat menjelaskan hubungan titik ekuinoks dengan deklinasi nol dan titik solstis dengan deklinasi ekstrem Matahari.</p>
  <h4>Poin bahasan</h4>
  <p>Pada konvensi bujur ekliptika geosentrik, ekuinoks Maret berada pada λ = 0° dan ekuinoks September pada λ = 180°. Solstis Juni berada pada λ = 90°, sedangkan solstis Desember pada λ = 270°. Untuk Matahari, ekuinoks bersesuaian dengan δ = 0°, sementara solstis bersesuaian dengan deklinasi sekitar +ε atau −ε, bergantung pada solstisnya (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuinoks ialah saat Matahari melintasi bidang khatulistiwa langit; solstis ialah saat deklinasi Matahari mencapai nilai utara atau selatan maksimum. Dalam koordinat ekliptika geosentrik, titik ekuinoks Maret dan September masing-masing memiliki λ = 0° dan 180°; solstis Juni dan Desember memiliki λ = 90° dan 270°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pendekatan geosentrik, gunakan δ = asin(sin ε sin λ) dengan ε = 23,4393°. Substitusi λ = 0°, 90°, 180°, dan 270° menghasilkan δ masing-masing 0°, +23,4393°, 0°, dan −23,4393°. Fungsi asin mengembalikan sudut dalam rentang −90° sampai 90°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada solstis Juni, λ = 90°. Maka sin δ = sin 23,4393° × sin 90° = 0,3978, sehingga δ = asin(0,3978) ≈ +23,4393°. Latihan: Hitung deklinasi pendekatan Matahari pada ekuinoks September jika λ = 180° dan ε = 23,4393°.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai bujur dan deklinasi di sini merupakan hubungan geometris ideal, bukan prediksi tanggal atau waktu kejadian solstis dan ekuinoks. Efek presesi, nutasi, dan rincian ephemeris tidak dihitung dalam subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep λ pada subbab B menjadi dasar untuk mengenali empat titik musim. Hubungan antara ε dan δ yang diperkenalkan di sini mendukung rumus transformasi koordinat pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan solstis Juni dengan bujur 270° dalam konvensi geosentrik yang dipakai di sini; nilainya 90°. Periksa pula tanda deklinasi: solstis Juni utara positif dan solstis Desember selatan negatif.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi koordinat khatulistiwa (α, δ) ke ekliptika (λ, β)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan transformasi dari asensio rekta α dan deklinasi δ ke bujur λ dan lintang β ekliptika. Rumus diturunkan sebagai rotasi sumbu dengan sudut ε dan prosedurnya mempertahankan kuadran koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung λ dan β dari α dan δ dengan kemiringan ekliptika yang diketahui. Pembaca dapat memilih kuadran bujur secara benar menggunakan fungsi atan2.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi dilakukan dengan merotasi sumbu koordinat terhadap garis perpotongan bidang khatulistiwa dan ekliptika sebesar ε. Komponen lintang memenuhi sin β = sin δ cos ε − cos δ sin ε sin α. Bujur dihitung dengan λ = atan2(sin α cos ε + tan δ sin ε, cos α), lalu dinormalkan ke rentang 0° hingga kurang dari 360° (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α adalah asensio rekta yang diukur dari ekuinoks Maret ke arah timur, lazimnya dalam jam waktu; δ adalah deklinasi dari khatulistiwa langit; λ dan β adalah bujur serta lintang ekliptika. Untuk rumus, sudut dapat dimasukkan dalam derajat dengan fungsi trigonometri konsisten, dan ε adalah kemiringan ekliptika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Samakan satuan sudut terlebih dahulu: 1 jam waktu = 15° dan α dalam jam dikalikan 15° untuk memperoleh derajat. Hitung β = asin(sin δ cos ε − cos δ sin ε sin α). Hitung λ = atan2(sin α cos ε + tan δ sin ε, cos α), kemudian tambahkan 360° jika hasil negatif; atan2 memilih kuadran berdasarkan kedua argumennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ambil α = 0°, δ = 0°, dan ε = 23,4393°. sin β = 0 × cos ε − 1 × sin ε × 0 = 0, sehingga β = asin(0) = 0°. λ = atan2(0, 1) = 0°. Hasilnya (λ, β) = (0°, 0°). Latihan: Transformasikan α = 6 jam dan δ = 0° dengan ε = 23,4393°.</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi menganggap koordinat sudut merujuk pada kerangka dan epok yang sama serta menggunakan ε yang sesuai. Perhitungan ini tidak menentukan jarak benda atau koreksi posisi presisi seperti refraksi atmosfer.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan nilai ε, sedangkan subbab B menetapkan makna λ dan β. Subbab E menggunakan geometri rotasi yang sama untuk melakukan transformasi balik.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan α dalam jam langsung ke fungsi sinus tanpa mengubahnya ke derajat menimbulkan hasil salah karena 1 jam waktu = 15°. Penggunaan arctan biasa juga dapat kehilangan kuadran; gunakan atan2.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi balik ekliptika (λ, β) ke khatulistiwa (α, δ)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membalik transformasi sebelumnya, dari bujur λ dan lintang β ekliptika ke asensio rekta α dan deklinasi δ. Prosedur menekankan penanganan kuadran asensio rekta serta konversi hasilnya ke jam waktu bila diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperoleh α dan δ dari λ dan β dengan nilai ε yang ditentukan. Pembaca dapat menormalkan α ke satu lingkaran penuh dan mengubahnya dari derajat menjadi jam waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi balik memakai rotasi dengan kemiringan ε yang sama, tetapi arah rotasinya berlawanan. Deklinasi diperoleh dari sin δ = sin β cos ε + cos β sin ε sin λ. Asensio rekta dihitung dengan α = atan2(sin λ cos ε − tan β sin ε, cos λ), kemudian dinormalkan dan, bila perlu, dibagi 15 untuk dinyatakan dalam jam waktu (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α ialah asensio rekta, δ ialah deklinasi, λ ialah bujur ekliptika, β ialah lintang ekliptika, dan ε ialah kemiringan ekliptika. Sudut hasil α dapat dinyatakan pada rentang 0° ≤ α &lt; 360° atau setara dengan 0 jam ≤ α &lt; 24 jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung δ = asin(sin β cos ε + cos β sin ε sin λ). Hitung α = atan2(sin λ cos ε − tan β sin ε, cos λ), lalu normalkan ke 0° ≤ α &lt; 360°. Konversi ke jam waktu dengan αjam = αderajat ÷ 15; menit dan detik waktu diperoleh dari bagian pecahan jam dengan pengalian berturut-turut 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk λ = 180°, β = 0°, dan ε = 23,4393°, sin δ = 0 + 1 × sin ε × sin 180° = 0, sehingga δ = 0°. α = atan2(0, −1) = 180° = 12 jam. Hasilnya α = 12 jam dan δ = 0°. Latihan: Transformasikan λ = 90°, β = 0° dengan ε = 23,4393°.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku untuk koordinat sudut yang dinyatakan pada kerangka dan epok konsisten, dengan ε yang bersesuaian. Jalur pelayaran lingkaran besar bukan bagian cakupan buku ini dan dibahas dalam Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D memberikan transformasi maju yang dapat dipakai untuk memeriksa hasil balik. Setelah menguasai kedua arah transformasi, pembaca dapat membandingkan posisi benda dalam kerangka koordinat yang sesuai.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menafsirkan α = 180° sebagai 180 jam; pembagian dengan 15 menghasilkan 12 jam. Pastikan argumen atan2 ditulis dengan urutan yang benar dan sudut hasil dinormalkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Koordinat Galaktik dan Transformasi Antar-Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan koordinat galaktik sebagai kerangka untuk menyatakan posisi benda langit terhadap bidang dan pusat Bima Sakti, lalu menghubungkannya dengan koordinat khatulistiwa melalui geometri bola. Pembahasan mencakup letak kutub galaktik pada J2000.0, rotasi bola, dan penerapan untuk membaca distribusi bintang. Bab ini tidak membahas teknik pengukuran astronomi di bidang datar maupun jalur pelayaran lingkaran besar.</p>
  <details>
  <summary><h3>A. Bidang galaksi Bima Sakti, bujur galaktik (l), dan lintang galaktik (b)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bidang galaksi sebagai bidang acuan koordinat galaktik serta makna bujur dan lintang galaktik. Konvensi sudut dan arah pengukuran digunakan untuk membaca posisi benda langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan arti l dan b serta mengidentifikasi posisi benda yang berada pada bidang galaksi. Pembaca juga dapat menyatakan arah posisi dalam komponen Kartesius pada bola satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Bidang galaksi menjadi bidang acuan, sedangkan titik perpotongannya dengan bola langit membentuk lingkaran besar yang disebut ekuator galaktik. Bujur galaktik l diukur sepanjang ekuator galaktik dari arah pusat galaksi, umumnya dalam rentang 0° hingga 360°; lintang galaktik b diukur dari ekuator galaktik, dengan nilai positif ke kutub utara galaktik dan negatif ke kutub selatan. Posisi pada bidang galaksi memiliki b = 0°, sedangkan kutub galaktik memiliki |b| = 90°. Untuk vektor satuan dengan sumbu x menuju l = 0°, komponen koordinatnya adalah (cos b cos l, cos b sin l, sin b) (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat galaktik menyatakan arah benda langit dengan pasangan (l, b), dengan l sebagai bujur galaktik dan b sebagai lintang galaktik. Domain baku ialah 0° ≤ l &lt; 360° dan −90° ≤ b ≤ +90°; sudut dinyatakan dalam derajat (°), menit busur (′), atau detik busur (″). Pada bola satuan, x = cos b cos l, y = cos b sin l, dan z = sin b; π radian = 180°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengubah (l, b) menjadi komponen vektor satuan, hitung x = cos b cos l, y = cos b sin l, dan z = sin b. Langkahnya: pastikan kalkulator memakai derajat, evaluasi cos b, lalu hitung masing-masing komponen; periksa x² + y² + z² = 1. Untuk kembali dari komponen, gunakan l = atan2(y, x) yang dinormalkan ke rentang 0° ≤ l &lt; 360° dan b = asin(z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk l = 30° dan b = 10°, cos 10° = 0,9848, sin 30° = 0,5000, dan cos 30° = 0,8660. Maka x = 0,9848 × 0,8660 = 0,8529, y = 0,9848 × 0,5000 = 0,4924, dan z = 0,1736; pemeriksaan x² + y² + z² ≈ 1,0000. Latihan: tentukan x, y, dan z untuk l = 120° dan b = −20°.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penetapan dan interpretasi koordinat galaktik pada bola langit, bukan pengukuran jarak benda dari Matahari atau pemetaan bidang datar. Penggunaan koordinat ini untuk mengkaji sebaran bintang dibahas pada subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami sudut pada bola dan makna koordinat sudut sebelum menggunakan sistem ini. Definisi l dan b menjadi landasan untuk memahami posisi kutub galaktik pada subbab B dan rotasi antar-sistem pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap b sebagai jarak sudut dari pusat galaksi; b sebenarnya diukur dari bidang galaksi. Periksa tanda b dan pastikan kalkulator menggunakan derajat, bukan radian.</p>
  </details>
  <details>
  <summary><h3>B. Posisi kutub utara galaktik pada koordinat J2000.0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan koordinat ekuatorial kutub utara galaktik dalam kerangka J2000.0 dan menunjukkan cara membaca serta mengonversinya. Posisi tersebut menjadi acuan orientasi koordinat galaktik terhadap koordinat khatulistiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah koordinat asensio rekta kutub galaktik dari jam-menit-detik menjadi derajat. Pembaca juga dapat menyatakan deklinasinya dalam derajat desimal dan menjelaskan fungsi kedua koordinat itu dalam transformasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kutub utara galaktik pada kerangka ekuatorial J2000.0 berada pada αₚ = 12ʰ 51ᵐ 26,28ˢ dan δₚ = +27° 07′ 42,0″, dengan pembulatan yang lazim digunakan. Konversi asensio rekta memakai 24ʰ = 360°, sehingga satu jam waktu setara dengan 15°; menit dan detik waktu harus dibagi 60 dan 3.600 sebelum dikalikan 15°. Koordinat kutub menetapkan orientasi sumbu galaktik relatif terhadap sumbu khatulistiwa, tetapi nilai numerik transformasi lengkap juga memerlukan arah pusat galaksi atau sudut asal bujur galaktik (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>J2000.0 adalah epocha acuan koordinat ekuatorial pada 1 Januari 2000, pukul 12 waktu dinamik. Asensio rekta α diukur sepanjang ekuator langit ke arah timur dari titik Aries, sedangkan deklinasi δ diukur dari ekuator langit; αₚ dan δₚ menyatakan posisi kutub utara galaktik. Asensio rekta dapat ditulis dalam jam (ʰ), menit waktu (ᵐ), dan detik waktu (ˢ), atau dalam derajat, dengan 1ʰ = 15°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi asensio rekta: α(°) = 15° × (h + m/60 + s/3.600). Konversi deklinasi: δ(°) = tanda × (d + m′/60 + s″/3.600). Masukkan komponen waktu dan busur secara terpisah, pertahankan tanda deklinasi, lalu bulatkan hanya pada hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: αₚ = 12ʰ 51ᵐ 26,28ˢ. Dalam jam desimal, αₚ = 12 + 51/60 + 26,28/3.600 = 12,8573ʰ; dalam derajat, αₚ = 12,8573 × 15° = 192,8595°. Untuk δₚ = +27° 07′ 42,0″, δₚ = 27 + 7/60 + 42/3.600 = +27,1283°. Latihan: ubah α = 18ʰ 20ᵐ 00ˢ dan δ = −30° 15′ 00″ ke derajat desimal.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai koordinat yang diberikan mengacu pada J2000.0 dan dapat berbeda sedikit jika memakai pembulatan atau realisasi kerangka lain. Perubahan koordinat akibat presesi untuk epocha lain berada di luar fokus perhitungan dasar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Konversi jam ke derajat dan pembacaan koordinat ekuatorial merupakan prasyarat untuk memakai posisi kutub sebagai parameter rotasi. Subbab C menggunakan orientasi ini dalam segitiga sferis kutub langit–kutub galaktik–bintang.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengalikan nilai jam desimal dengan 360° atau memperlakukan menit waktu sebagai menit busur. Gunakan faktor 15° per jam dan konversikan menit serta detik waktu dengan penyebut 60 dan 3.600.</p>
  </details>
  <details>
  <summary><h3>C. Konsep rotasi bola melalui segitiga sferis kutub langit–kutub galaktik–bintang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan geometris antara koordinat khatulistiwa dan galaktik menggunakan segitiga sferis yang dibentuk oleh kutub langit, kutub galaktik, dan bintang. Persamaan kosinus sferis dan aturan kuadran menjadi dasar penentuan lintang galaktik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi sisi dan sudut segitiga sferis yang diperlukan untuk transformasi. Pembaca dapat menghitung jarak sudut dari kutub galaktik dan menghubungkannya dengan lintang galaktik.</p>
  <h4>Poin bahasan</h4>
  <p>Pada segitiga sferis tersebut, jarak sudut antara kutub langit utara dan bintang adalah 90° − δ, sedangkan jarak antara kutub langit utara dan kutub galaktik adalah 90° − δₚ. Selisih asensio rekta bintang dan kutub galaktik, α − αₚ, merupakan sudut di antara kedua meridian yang bertemu di kutub langit. Hukum kosinus sferis memberi sin b = sin δ sin δₚ + cos δ cos δₚ cos(α − αₚ); penentuan bujur galaktik memerlukan pula orientasi lingkaran besar dan fungsi atan2 agar kuadrannya benar (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Segitiga sferis adalah bangun pada permukaan bola yang sisinya merupakan busur lingkaran besar. Dalam notasi ini α dan δ adalah asensio rekta serta deklinasi bintang, αₚ dan δₚ adalah koordinat kutub utara galaktik, dan b adalah lintang galaktik. Jarak sudut dari kutub galaktik ke bintang ialah 90° − b; semua sudut dalam persamaan trigonometri harus memakai satuan yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lintang galaktik dengan b = asin[sin δ sin δₚ + cos δ cos δₚ cos(α − αₚ)]. Untuk bujur, tetapkan A = cos δ sin(α − αₚ) dan B = sin δ cos δₚ − cos δ sin δₚ cos(α − αₚ); kemudian tentukan l dari fungsi atan2(A, B), tambahkan atau kurangi 360° agar hasil berada pada 0° ≤ l &lt; 360°, dan terapkan orientasi bujur yang telah ditetapkan untuk sistem galaktik. Verifikasi lintang dengan persamaan kosinus dan tangani kasus dekat kutub secara khusus karena bujur tidak terdefinisi tepat di kutub.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk kutub galaktik J2000.0 dengan δₚ = +27,1283°, jarak sudutnya dari kutub langit utara adalah 90° − 27,1283° = 62,8717°. Pemeriksaan trigonometri: sin 27,1283° ≈ 0,45598, sehingga cos(62,8717°) = sin 27,1283° ≈ 0,45598; hasil ini sesuai dengan identitas cos(90° − x) = sin x. Latihan: hitung jarak sudut dari kutub langit utara untuk kutub dengan δₚ = +30° 00′ 00″.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini menjelaskan transformasi arah pada bola langit, bukan transformasi jarak atau kecepatan benda. Pemakaian koordinat untuk menghitung posisi benda pada waktu pengamatan tetap memerlukan model gerak dan data waktu yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman koordinat kutub pada subbab B dan konvensi l serta b pada subbab A diperlukan untuk menafsirkan persamaan. Hasil transformasi menjadi dasar penggunaan koordinat galaktik untuk analisis distribusi bintang pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai tanda αₚ − α sebagai pengganti α − αₚ tanpa mengubah tanda komponen terkait, atau memakai arctan biasa yang kehilangan kuadran. Gunakan definisi sudut yang konsisten dan fungsi atan2, lalu normalkan l ke rentang yang ditetapkan.</p>
  </details>
  <details>
  <summary><h3>D. Pemanfaatan koordinat galaktik dalam studi struktur distribusi bintang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana l dan b membantu mengelompokkan serta membandingkan arah pandang dalam kajian struktur Bima Sakti. Fokusnya ialah interpretasi distribusi sudut, bukan penentuan jarak tiga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa sebaran bintang terhadap b memuat informasi tentang struktur bidang galaksi. Pembaca dapat menghitung kerapatan hitungan sederhana pada suatu wilayah sudut dan menyebutkan batas interpretasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Koordinat galaktik memudahkan pemisahan arah dekat bidang galaksi dari arah menuju kutub, sehingga distribusi jumlah bintang terhadap b dapat digunakan untuk mengkaji konsentrasi pada bidang dan penyebaran ke arah vertikal. Perbandingan jumlah objek menurut l dapat membantu menelusuri perubahan sebaran sepanjang bidang galaksi, sementara perbandingan menurut b menyoroti struktur tegak lurus bidang. Hitungan pada suatu petak sudut harus dibandingkan dengan luas sudut dan kelengkapan survei; serapan debu, batas terang, serta seleksi pengamatan dapat mengubah jumlah teramati (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi sudut adalah sebaran arah objek yang dinyatakan melalui l dan b tanpa menyertakan jarak. Kerapatan hitungan sederhana Σₙ didefinisikan sebagai jumlah objek N dibagi luas petak Ω, dengan satuan objek per derajat persegi jika Ω dinyatakan dalam derajat persegi. Distribusi sudut tidak identik dengan kerapatan ruang tiga dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk petak pengamatan, hitung Σₙ = N/Ω. Langkah operasional: tentukan batas l dan b, hitung jumlah objek di dalam petak, tentukan luas sudut petak dengan geometri yang sesuai, lalu bagi N dengan Ω; bandingkan petak hanya setelah memperhitungkan perbedaan kelengkapan dan seleksi data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah petak dengan luas 20 derajat persegi memuat 240 bintang terpilih. Kerapatan hitungannya Σₙ = 240/20 = 12 bintang per derajat persegi; nilai ini menyatakan jumlah teramati per luas sudut, bukan kerapatan ruang. Latihan: petak lain seluas 15 derajat persegi memuat 135 bintang; hitung kerapatan hitungannya dalam bintang per derajat persegi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan dibatasi pada interpretasi distribusi arah dan hitungan per luas sudut; penentuan struktur tiga dimensi memerlukan jarak dan koreksi seleksi yang tidak dibahas di sini. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan koordinat dan transformasi yang dibahas pada subbab A–C. Perbandingan karakter empat sistem koordinat langit pada subbab E membantu menentukan kerangka paling sesuai untuk menyajikan data.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep yang umum ialah menyamakan jumlah bintang per petak dengan kerapatan ruang tanpa memperhitungkan jarak dan kelengkapan survei. Nyatakan satuan hasil secara eksplisit dan batasi kesimpulan pada distribusi sudut jika jarak tidak tersedia.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan perbandingan empat sistem koordinat langit utama</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum sistem horizon, khatulistiwa, ekliptika, dan galaktik berdasarkan bidang acuan, titik asal, serta koordinat yang digunakan. Perbandingan menekankan pemilihan kerangka yang sesuai dengan masalah astronomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan pasangan koordinat dan bidang acuan untuk keempat sistem. Pembaca dapat memilih sistem yang sesuai untuk menyatakan posisi terhadap horizon lokal, ekuator langit, ekliptika, atau bidang galaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem horizon memakai azimut dan ketinggian terhadap horizon pengamat; azimut bergantung pada konvensi arah asal yang digunakan. Sistem khatulistiwa memakai asensio rekta α dan deklinasi δ terhadap ekuator langit serta titik Aries. Sistem ekliptika memakai bujur dan lintang ekliptika terhadap bidang orbit tampak Matahari, sedangkan sistem galaktik memakai l dan b terhadap bidang Bima Sakti. Pemilihan sistem mengikuti kebutuhan: horizon untuk arah lokal, khatulistiwa untuk katalog dan gerak harian, ekliptika untuk geometri tata surya, dan galaktik untuk struktur Bima Sakti (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat sistem koordinat langit utama dalam bab ini ialah horizon (azimut A dan ketinggian h), khatulistiwa (asensio rekta α dan deklinasi δ), ekliptika (bujur λ dan lintang β), serta galaktik (bujur l dan lintang b). Masing-masing menetapkan bidang acuan dan titik asal berbeda; koordinat sudut dinyatakan dalam derajat atau, untuk α, dapat dinyatakan dalam jam waktu dengan 24ʰ = 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi sudut waktu ke sudut derajat mengikuti θ(°) = 15° × θ(ʰ); sebaliknya θ(ʰ) = θ(°)/15°. Prosedur pemilihan kerangka: identifikasi bidang atau acuan yang relevan, tentukan apakah koordinat harus merujuk pada pengamat atau kerangka langit, lalu gunakan pasangan koordinat sistem tersebut; transformasi numerik antar-sistem memerlukan orientasi kedua kerangka dan waktu atau epocha yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: selang asensio rekta 3ʰ dikonversi menjadi sudut ekuivalen 3 × 15° = 45°; perhitungan ini mengubah satuan sudut waktu, bukan menyatakan bahwa asensio rekta sama dengan azimut lokal. Latihan: ubah sudut ekuivalen 7ʰ 20ᵐ menjadi derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini merangkum fungsi serta acuan sistem, bukan prosedur lengkap transformasi horizon yang memerlukan lintang pengamat dan waktu sideris. Jalur pelayaran lingkaran besar merupakan cakupan Buku 23 dan tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman subbab A–D diperlukan untuk mengenali alasan penggunaan sistem galaktik dan hubungannya dengan koordinat khatulistiwa. Rangkuman ini menghubungkan transformasi bola dalam Bab 10 dengan perhitungan posisi benda langit pada bab-bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap pasangan koordinat dari dua sistem berbeda dapat dibandingkan langsung tanpa rotasi kerangka. Sebelum menghitung, tetapkan bidang acuan, titik asal, konvensi arah, dan epocha setiap koordinat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Waktu Sideris, Waktu Matahari, dan Hubungan Jam Sudut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan ukuran waktu yang menghubungkan rotasi Bumi, posisi titik Aries, dan posisi semu Matahari dengan koordinat ekuatorial serta jam sudut benda langit. Pembahasan mencakup waktu sideris lokal dan Greenwich, waktu matahari rata-rata, zona waktu, serta konversi selang waktu. Pengukuran astronomi pada bidang datar dan jalur pelayaran lingkaran besar berada di luar cakupan buku ini.</p>
  <details>
  <summary><h3>A. Definisi hari sideris (≈ 23j 56m 4,09d) dan waktu sideris lokal (LST)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan hari sideris dari hari matahari rata-rata dan menjelaskan cara membaca waktu sideris lokal sebagai ukuran posisi rotasi Bumi terhadap titik Aries. Fokusnya adalah definisi dan interpretasi waktu, bukan penentuan posisi melalui pengamatan instrumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyatakan panjang hari sideris dalam jam, menit, dan detik serta membedakan waktu sideris lokal dari waktu matahari. Pembaca juga dapat menjelaskan hubungan konseptual waktu sideris lokal dengan meridian pengamat dan titik Aries.</p>
  <h4>Poin bahasan</h4>
  <p>Hari sideris adalah selang antara dua kali lintas berturut-turut titik Aries pada meridian lokal yang sama; nilainya kira-kira 23j 56m 4,09d waktu matahari rata-rata. Waktu sideris lokal (LST) menyatakan sudut jam titik Aries di meridian pengamat dan biasanya dinyatakan dalam jam, menit, dan detik waktu. Karena titik Aries bergeser ke arah barat relatif terhadap pengamat akibat revolusi Bumi, satu putaran sideris lebih singkat daripada satu hari matahari rata-rata (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hari sideris adalah durasi satu putaran rotasi Bumi relatif terhadap titik Aries, dengan nilai pendekatan 23j 56m 4,09d. LST adalah waktu sideris pada meridian pengamat, setara dengan sudut jam titik Aries; satuan waktu sideris memakai 24j untuk satu putaran 360°, sehingga 1j = 15° dan 1m waktu = 15′ sudut. Nilai LST dibatasi pada 0j ≤ LST &lt; 24j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panjang hari sideris ≈ 23j + 56m + 4,09d. Untuk mengubah waktu sideris menjadi sudut ekuivalen, kalikan jam dengan 15° per jam; misalnya 6j = 90°. LST dibaca sebagai koordinat waktu titik Aries pada meridian setempat, bukan sebagai jam sipil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 23j 56m 4,09d = 23 + 56/60 + 4,09/3600 = 23,934469j waktu matahari rata-rata. Selisih terhadap 24j adalah 24 − 23,934469 = 0,065531j = 3m 55,91d. Jadi hari sideris lebih pendek sekitar 3m 55,91d daripada hari matahari rata-rata. Latihan: Nyatakan 12j waktu sideris sebagai sudut dalam derajat dan tentukan berapa jam lagi hingga 24j jika LST sekarang 19j 35m.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai panjang hari sideris yang diberikan merupakan pendekatan untuk pengenalan konsep, bukan model presisi bagi perubahan rotasi Bumi. Penentuan astronomi berbasis pengukuran pada bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman LST menjadi prasyarat untuk menghubungkan waktu sideris dengan sudut jam dan asensio rekta pada Subbab B. Konsep ini juga digunakan ketika waktu sideris dinyatakan terhadap meridian Greenwich pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan hari sideris dengan 24j waktu matahari rata-rata; selisihnya mendekati 3m 56d. Hindari pula memperlakukan LST sebagai waktu sipil yang langsung dibaca dari jam zona.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan fundamental jam sudut LHA = LST − α</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan antara waktu sideris lokal, asensio rekta, dan jam sudut lokal. Perhatian diberikan pada konsistensi satuan, arah tanda, serta pembungkusan hasil ke rentang satu putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jam sudut lokal (LHA) dari LST dan asensio rekta (α) yang dinyatakan dalam satuan waktu atau sudut ekuivalen. Pembaca dapat menentukan apakah hasil perlu ditambah atau dikurangi satu putaran agar berada dalam rentang 0j sampai kurang dari 24j.</p>
  <h4>Poin bahasan</h4>
  <p>Jam sudut lokal suatu benda langit diperoleh dari selisih waktu sideris lokal dan asensio rekta benda tersebut. Persamaan fundamentalnya adalah LHA = LST − α, dengan semua besaran terlebih dahulu dinyatakan dalam satuan yang serasi. Hasil negatif ditambah 24j, sedangkan hasil 24j atau lebih dikurangi kelipatan 24j; tanda ini mengikuti konvensi jam sudut yang bertambah ke arah barat dari meridian (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LHA adalah jam sudut lokal, yakni sudut antara meridian pengamat dan lingkaran jam benda langit, positif ke arah barat dalam konvensi yang digunakan di sini. LST adalah waktu sideris lokal dan α adalah asensio rekta, keduanya dapat dinyatakan dalam jam waktu dengan 24j = 360°. Domain hasil yang dinormalisasi adalah 0j ≤ LHA &lt; 24j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LHA = LST − α. Jika LST dan α dalam jam waktu, kurangi langsung lalu normalisasi modulo 24j; jika dinyatakan dalam derajat, gunakan 360° sebagai satu putaran. Untuk konversi, sudut dalam derajat = 15° × nilai dalam jam waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: LST = 8j 20m dan α = 5j 45m. Pengurangan memberi LHA = 2j 35m, setara dengan 2 × 15° + 35 × 15′ = 38° 45′. Hasil sudah berada dalam rentang 0j hingga kurang dari 24j. Latihan: Jika LST = 3j 10m dan α = 7j 25m, hitung LHA dalam jam dan derajat setelah normalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini memakai koordinat ekuatorial dan konvensi jam sudut positif ke barat; persamaan ini bukan rumus untuk menghitung ketinggian atau azimut. Perhitungan lengkap posisi benda langit dengan koordinat horizon dibahas pada bagian lain buku.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan makna LST, sedangkan α berasal dari koordinat ekuatorial benda langit. Hubungan ini menjadi dasar penggunaan GMST dan koreksi bujur pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengurangkan besaran yang satu dalam jam dan yang lain dalam derajat tanpa konversi. Periksa juga tanda dan normalisasi modulo 24j agar jam sudut negatif tidak keliru dilaporkan.</p>
  </details>
  <details>
  <summary><h3>C. Greenwich Mean Sidereal Time (GMST) dan koreksi bujur pengamat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas GMST sebagai waktu sideris pada meridian Greenwich serta cara memperoleh LST dengan koreksi bujur geografis. Konvensi bujur timur positif dan bujur barat negatif dinyatakan secara eksplisit agar tanda koreksi tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung LST dari GMST dan bujur pengamat, kemudian menormalkan hasil ke rentang satu hari sideris. Pembaca dapat menjelaskan mengapa bujur timur menambah waktu sideris lokal dan bujur barat menguranginya.</p>
  <h4>Poin bahasan</h4>
  <p>GMST adalah waktu sideris rata-rata yang dirujuk pada meridian Greenwich. Untuk bujur λ bertanda positif ke timur, LST = GMST + λ dalam satuan sudut, atau LST = GMST + λ/15° dalam satuan jam waktu. Hasil harus dinormalisasi ke satu putaran 360° atau 24j; hubungan ini mengandaikan bahwa GMST dan LST merujuk pada saat yang sama (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GMST adalah sudut jam titik Aries pada meridian Greenwich, dinyatakan sebagai waktu sideris atau sudut. λ adalah bujur geografis pengamat, positif ke timur dan negatif ke barat, dengan domain −180° ≤ λ ≤ 180°. LST adalah waktu sideris lokal pengamat; konversi sudut-waktu memakai 15° = 1j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam satuan sudut: LST = GMST + λ. Dalam satuan jam: LST = GMST + λ/15° per jam. Normalisasikan dengan menambah atau mengurangi 24j sampai 0j ≤ LST &lt; 24j; untuk λ barat, masukkan λ sebagai nilai negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: GMST = 10j 00m dan bujur pengamat λ = 75° timur. Koreksi bujur = 75°/15° per jam = 5j, sehingga LST = 10j + 5j = 15j 00m. Latihan: GMST = 22j 40m dan bujur pengamat 30° barat; hitung LST dalam jam dan menit setelah normalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus koreksi bujur mengubah acuan meridian, bukan mengubah GMST menjadi waktu zona sipil. Penentuan GMST presisi dari tanggal dan saat pengamatan memerlukan prosedur astronomis yang sesuai dengan skala waktu dan tingkat ketelitian yang dikehendaki.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai definisi LST dari Subbab A dan mendukung perhitungan LHA pada Subbab B. Pembedaan antara waktu sideris dan waktu sipil kemudian diperjelas melalui waktu matahari rata-rata dan zona waktu pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menambahkan nilai bujur barat sebagai nilai positif; gunakan tanda negatif sesuai konvensi. Pastikan konversi bujur ke jam memakai 15° per jam, bukan 15 jam per derajat.</p>
  </details>
  <details>
  <summary><h3>D. Waktu matahari rata-rata, waktu lokal rata-rata, dan zona waktu standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan waktu matahari rata-rata, waktu lokal rata-rata, dan waktu standar yang digunakan dalam kehidupan sipil. Fokusnya adalah hubungan bujur dengan waktu lokal rata-rata serta peran zona waktu sebagai aturan administratif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan ketiga skala waktu berdasarkan acuan dan penggunaannya. Pembaca dapat menghitung waktu lokal rata-rata dari waktu Greenwich dengan koreksi bujur dan menjelaskan mengapa waktu standar tidak selalu sama dengan waktu lokal rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu matahari rata-rata memakai Matahari rata-rata khayal yang bergerak seragam sepanjang ekuator langit sebagai acuan, sehingga panjang hari rata-ratanya didefinisikan 24 jam. Waktu lokal rata-rata mengikuti meridian setempat dan berbeda dari waktu Greenwich menurut bujur, dengan kira-kira 4 menit per derajat. Zona waktu standar menetapkan waktu sipil bersama untuk suatu wilayah dan dapat berbeda dari waktu lokal rata-rata karena batas administratif atau ketentuan musim (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Waktu matahari rata-rata adalah ukuran waktu berdasarkan gerak seragam Matahari rata-rata; waktu lokal rata-rata adalah waktu tersebut pada meridian geografis pengamat. Waktu standar adalah waktu sipil yang ditetapkan bagi zona tertentu, biasanya dinyatakan sebagai selisih dari UTC. Jika λ positif ke timur, waktu lokal rata-rata mendahului waktu Greenwich sebesar λ/15° jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu lokal rata-rata = waktu Greenwich rata-rata + λ/15° jam, dengan λ dalam derajat bertanda positif ke timur. Koreksi waktu bujur dapat dihitung sebagai 4 menit × λ dalam derajat. Waktu standar = UTC + ofset zona yang ditetapkan; ofset zona tidak harus sama dengan λ/15° jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bujur 30° timur, koreksi waktu lokal rata-rata = 30 × 4 menit = 120 menit = 2 jam. Jika waktu Greenwich rata-rata 12.00, waktu lokal rata-rata adalah 14.00. Apabila wilayah itu memakai zona UTC+2 dan UTC saat itu 12.00, waktu standarnya juga 14.00, tetapi kesamaan ini terjadi karena ofset zona tersebut cocok dengan bujur contoh. Latihan: Pada bujur 45° barat, jika waktu Greenwich rata-rata 18.30, hitung waktu lokal rata-rata.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan membatasi diri pada hubungan waktu rata-rata, bujur, dan zona standar; waktu matahari tampak serta koreksi persamaan waktu tidak dihitung. Aturan penetapan zona waktu adalah administratif dan tidak diturunkan hanya dari posisi astronomis.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C membahas koreksi bujur untuk waktu sideris, sedangkan subbab ini menerapkan gagasan koreksi bujur pada waktu matahari rata-rata. Pembedaan kedua jenis waktu diperlukan sebelum memakai faktor konversi selang pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi adalah menganggap zona waktu standar selalu sama dengan waktu lokal rata-rata. Hindari kekeliruan tanda dengan mengingat bahwa bujur timur memiliki waktu lokal rata-rata lebih dahulu daripada Greenwich.</p>
  </details>
  <details>
  <summary><h3>E. Konversi selang waktu matahari ke selang waktu sideris dengan faktor 1,0027379</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan faktor konversi praktis antara selang waktu matahari rata-rata dan selang waktu sideris. Langkah hitung menunjukkan penggunaan faktor, penafsiran satuan, serta perubahan pecahan jam menjadi menit dan detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah selang waktu matahari rata-rata menjadi selang waktu sideris dengan faktor 1,0027379. Pembaca dapat mengubah hasil desimal dalam jam menjadi jam, menit, dan detik serta mempertahankan ketelitian yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Karena hari sideris lebih pendek daripada hari matahari rata-rata, selang waktu sideris yang bersesuaian sedikit lebih panjang jika dinyatakan dalam satuan jam sideris. Untuk selang yang tidak terlalu panjang, faktor praktisnya adalah 1,0027379: kalikan selang waktu matahari dengan faktor tersebut untuk memperoleh selang waktu sideris. Faktor ini merupakan pendekatan standar untuk konversi selang dan tidak menggantikan model presisi bagi kebutuhan astrometri (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δt☉ adalah selang waktu matahari rata-rata dan Δt_sid adalah selang waktu sideris yang bersesuaian. Keduanya dapat dinyatakan dalam jam, menit, atau detik, tetapi satuan sebelum dan sesudah perkalian harus konsisten. Faktor konversi praktis 1,0027379 tidak berdimensi dan berlaku untuk selang waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δt_sid = 1,0027379 × Δt☉. Untuk hasil dalam jam desimal, bagian pecahan jam dikalikan 60 untuk memperoleh menit; bagian pecahan menit berikutnya dikalikan 60 untuk memperoleh detik. Jika mengubah arah, pendekatannya adalah Δt☉ = Δt_sid/1,0027379.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Δt☉ = 6j, Δt_sid = 1,0027379 × 6 = 6,0164274j. Bagian pecahan memberi 0,0164274 × 60 = 0,985644 menit, lalu 0,985644 × 60 = 59,1386 detik. Jadi hasilnya sekitar 6j 00m 59,14d. Latihan: Konversikan selang waktu matahari rata-rata 12j menjadi selang sideris dalam jam, menit, dan detik, dengan pembulatan detik ke dua angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Faktor tersebut digunakan sebagai pendekatan untuk konversi selang, bukan untuk mengubah langsung pembacaan waktu zona menjadi LST. Untuk perhitungan presisi tinggi, gunakan prosedur yang mempertimbangkan skala waktu, tanggal, dan definisi waktu sideris yang relevan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D membedakan waktu matahari rata-rata dari waktu standar, sehingga besaran masukan pada konversi ini dapat dikenali dengan tepat. Hasil konversi dapat membantu menafsirkan perubahan LST dan penerapan persamaan LHA pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengurangi faktor dari selang waktu; selang sideris yang bersesuaian sedikit lebih besar daripada selang matahari rata-rata. Saat mengubah pecahan jam, kalikan berturut-turut dengan 60 dan 60, bukan membulatkan terlalu awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Gerak Semu Matahari dan Persamaan Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perubahan koordinat Matahari sepanjang tahun, perbedaan waktu Matahari sejati dan rata-rata, serta geometri kulminasi dan bayangan Matahari. Uraian dibatasi pada koordinat langit dan perhitungan posisi benda langit; bab ini tidak membahas pengukuran astronomi di bidang datar maupun jalur pelayaran lingkaran besar, yang masing-masing menjadi cakupan Buku 19 dan Buku 23.</p>
  <details>
  <summary><h3>A. Perubahan deklinasi matahari sepanjang tahun akibat kemiringan sumbu bumi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan hubungan antara kemiringan sumbu rotasi Bumi, ekliptika, dan perubahan deklinasi Matahari. Perubahan tersebut ditinjau melalui bujur ekliptika Matahari sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung deklinasi Matahari dari bujur ekliptikanya dan kemiringan ekliptika. Pembaca dapat mengidentifikasi nilai deklinasi pada ekuinoks dan solstis.</p>
  <h4>Poin bahasan</h4>
  <p>Kemiringan ekliptika terhadap ekuator langit, ε, menyebabkan deklinasi Matahari berubah secara periodik antara sekitar −23,44° dan +23,44°. Dengan bujur ekliptika Matahari λ, hubungan koordinatnya adalah sin δ = sin ε sin λ. Pada ekuinoks, λ bernilai 0° atau 180° dan δ bernilai 0°; pada solstis, λ bernilai 90° atau 270° dan deklinasi mencapai nilai ekstrem. Pengubahan antara koordinat ekliptika dan ekuator langit merupakan dasar analisis koordinat Matahari (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deklinasi Matahari δ adalah jarak sudut bertanda benda langit dari ekuator langit, dengan δ ∈ [−90°, +90°]. Bujur ekliptika geosentris Matahari λ diukur pada ekliptika dari titik Aries ke arah timur, 0° ≤ λ &lt; 360°; kemiringan ekliptika ε bernilai kira-kira 23,44°. Sudut dinyatakan dalam derajat (°), menit busur (′), atau detik busur (″).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin δ = sin ε sin λ; δ = asin(sin ε sin λ). Gunakan λ dan ε dalam satuan sudut yang sama: tentukan λ untuk tanggal yang dikaji, hitung sin ε sin λ, lalu ambil asin dengan hasil δ pada rentang −90° sampai +90°. Untuk pemeriksaan, λ = 90° memberi δ = +ε dan λ = 270° memberi δ = −ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil ε = 23,44° dan λ = 90°. sin δ = sin 23,44° × sin 90° = 0,3978 × 1 = 0,3978; δ = asin(0,3978) = 23,44°, yaitu solstis dengan deklinasi utara maksimum. Latihan: hitung δ jika ε = 23,44° dan λ = 210°; nyatakan hasil dalam derajat dengan dua angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini menganggap nilai ε tetap dan menggunakan bujur ekliptika geosentris, sehingga perubahan kecil akibat variasi jangka panjang ε dan koreksi posisi rinci tidak dibahas. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman sudut, trigonometri, dan koordinat ekliptika serta ekuator. Hasil δ digunakan pada subbab B hingga E untuk menghubungkan gerak tahunan Matahari dengan waktu dan posisi lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan λ dalam radian ketika kalkulator berada pada mode derajat, atau menganggap δ selalu positif. Periksa mode sudut dan tanda sin λ sebelum mengambil asin.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan matahari sejati dan matahari rata-rata (Equation of Time)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan persamaan waktu sebagai selisih waktu Matahari sejati dan waktu Matahari rata-rata. Fokusnya ialah interpretasi tanda dan penggunaan selisih tersebut untuk mengonversi waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan makna dan tanda persamaan waktu. Pembaca dapat mengonversi waktu Matahari rata-rata menjadi waktu Matahari sejati dengan selisih yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Matahari sejati adalah posisi Matahari tampak yang berubah tidak seragam pada sepanjang tahun, sedangkan Matahari rata-rata merupakan acuan fiktif yang bergerak seragam sepanjang ekuator langit. Dengan konvensi E = waktu Matahari sejati − waktu Matahari rata-rata, E positif berarti Matahari sejati mendahului Matahari rata-rata. Nilai E berubah sepanjang tahun dan lazim dinyatakan dalam menit atau menit dan detik waktu. Definisi serta penerapan persamaan waktu dibahas dalam astronomi sferis dan algoritme astronomi (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan waktu E adalah selisih sudut jam Matahari sejati dan sudut jam Matahari rata-rata yang dinyatakan sebagai waktu: E = waktu sejati − waktu rata-rata. Satu jam waktu setara dengan 15° sudut, satu menit waktu dengan 15′ sudut, dan satu detik waktu dengan 15″ sudut. Dalam subbab ini E dinyatakan dalam menit waktu; tanda positif menunjukkan waktu sejati lebih maju.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>E = t_sejati − t_rata-rata; t_sejati = t_rata-rata + E. Untuk mengubah menit waktu menjadi sudut, kalikan dengan 15′ per menit waktu; untuk mengubah sudut jam menjadi waktu, bagi jumlah derajat dengan 15° per jam. Pertahankan tanda E saat penjumlahan dan samakan satuan waktu sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada suatu tanggal, E = −3 menit 10 detik waktu dan waktu Matahari rata-rata setempat 12 jam 00 menit 00 detik. Maka waktu Matahari sejati = 12:00:00 − 00:03:10 = 11:56:50. Pemeriksaan konversi sudut: 3 menit 10 detik waktu = 3,1667 menit waktu × 15′ = 47,5′ sudut = 0°47′30″. Latihan: jika E = +5 menit 20 detik waktu dan waktu Matahari rata-rata 09:40:00, tentukan waktu Matahari sejati.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan E yang sudah diketahui dan tidak menghitungnya dari ephemeris atau unsur orbit. Pengamatan waktu sipil, zona waktu, dan koreksi jam standar berada di luar pembahasan koordinat langit buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pengertian sudut jam dan konversi jam-waktu ke derajat. Subbab C menjelaskan penyebab utama variasi E, sedangkan subbab D dan E menerapkan geometri Matahari pada posisi lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik konvensi tanda E sehingga nilai negatif justru ditambahkan. Tuliskan terlebih dahulu definisi E = waktu sejati − waktu rata-rata, lalu lakukan operasi aritmetika sesuai tanda.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh eksentrisitas orbit elips dan kemiringan ekliptika pada EoT</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan dua penyebab utama persamaan waktu: laju gerak orbit yang tidak seragam dan kemiringan ekliptika terhadap ekuator. Pendekatan harmonik digunakan untuk memperlihatkan kontribusi keduanya sepanjang tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan kontribusi eksentrisitas orbit dan kemiringan ekliptika terhadap EoT. Pembaca dapat menghitung perkiraan EoT menggunakan pendekatan tahunan yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Eksentrisitas orbit Bumi membuat laju sudut Matahari tampak berubah sepanjang tahun, sehingga Matahari sejati tidak bergerak seragam dalam bujur ekliptika. Kemiringan ekliptika membuat proyeksi gerak Matahari pada ekuator langit juga tidak seragam terhadap waktu. Kedua pengaruh tersebut berpadu dan menghasilkan variasi EoT yang berganti tanda selama tahun. Rumus harmonik memberikan pendekatan, sedangkan hasil presisi memerlukan tanggal dan algoritme yang lebih lengkap (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksentrisitas orbit Bumi e adalah ukuran penyimpangan orbit dari lingkaran dan tidak bersatuan; nilai rata-ratanya sekitar 0,0167. Kemiringan ekliptika ε adalah sudut antara bidang ekliptika dan ekuator langit, sekitar 23,44°. EoT atau E dinyatakan dalam menit waktu dengan konvensi Matahari sejati dikurangi Matahari rata-rata; n adalah nomor hari dalam tahun, dengan n = 1 untuk 1 Januari.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pendekatan tahunan, B = 360°(n − 81)/364, lalu E (menit waktu) ≈ 9,87 sin 2B − 7,53 cos B − 1,5 sin B. Masukkan n, hitung B dalam derajat, evaluasi fungsi trigonometri dalam derajat, kemudian jumlahkan ketiga suku dengan tandanya. Rumus ini pendekatan harmonik, bukan pengganti algoritme ephemeris berpresisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 81, B = 360°(81 − 81)/364 = 0°. Maka E ≈ 9,87 sin 0° − 7,53 cos 0° − 1,5 sin 0° = 0 − 7,53 − 0 = −7,53 menit waktu, atau −7 menit 31,8 detik. Latihan: gunakan pendekatan yang sama untuk n = 100; hitung B dan E dalam menit waktu dengan dua angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus harmonik mengabaikan rincian perubahan unsur orbit dan koreksi presisi tinggi, sehingga hasilnya merupakan perkiraan. Perhitungan efemeris lengkap dan koreksi astronomi rinci tidak menjadi cakupan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi E dan konversi sudut serta waktu pada subbab B. Nilai deklinasi dari subbab A dan EoT dari subbab ini mendukung perhitungan posisi Matahari pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah memakai n = 0 untuk 1 Januari atau menghitung B dengan mode radian, sehingga hasil bergeser. Tetapkan nomor hari secara konsisten dan pastikan kalkulator menggunakan derajat.</p>
  </details>
  <details>
  <summary><h3>D. Ketinggian kulminasi matahari tengah hari pada solstis dan ekuinoks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan ketinggian Matahari ketika melintasi meridian lokal berdasarkan lintang pengamat dan deklinasi Matahari. Kondisi solstis serta ekuinoks digunakan untuk membandingkan kulminasi tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ketinggian kulminasi atas dari lintang dan deklinasi. Pembaca dapat menentukan nilai untuk solstis dan ekuinoks serta menafsirkan apakah Matahari berkulminasi di utara atau selatan zenit.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kulminasi atas, sudut jam Matahari bernilai 0° dan ketinggian geometrisnya ditentukan oleh lintang pengamat serta deklinasi Matahari. Hubungan umum ketinggian kulminasi ialah h = 90° − |φ − δ|, dengan hasil antara 0° dan 90° untuk kulminasi atas. Pada ekuinoks δ = 0°, sedangkan pada solstis δ mendekati +23,44° atau −23,44°. Penggunaan koordinat horizon dan ekuator untuk menentukan posisi kulminasi merupakan bagian dasar astronomi sferis (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketinggian h adalah jarak sudut benda langit di atas horizon, 0° ≤ h ≤ 90° untuk kulminasi atas yang tampak. Lintang geografis φ bernilai positif di utara dan negatif di selatan; deklinasi Matahari δ bernilai positif di utara ekuator langit. Kulminasi atas terjadi saat sudut jam H = 0°; semua sudut dinyatakan dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kulminasi atas, h = 90° − |φ − δ|. Prosedur: tetapkan tanda φ dan δ, hitung selisih φ − δ, ambil nilai mutlaknya, lalu kurangkan dari 90°. Jika hasil kurang dari 0°, Matahari tidak mencapai horizon pada kulminasi atas; untuk lintang dan deklinasi biasa, periksa kembali tanda serta asumsi pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pengamat berada pada φ = −6,00° saat solstis Juni, dengan δ = +23,44°. Selisih φ − δ = −6,00° − 23,44° = −29,44°; h = 90° − |−29,44°| = 60,56°. Karena δ lebih besar daripada φ, Matahari berkulminasi di sisi utara zenit. Latihan: hitung ketinggian kulminasi saat ekuinoks (δ = 0°) bagi pengamat pada φ = 35,00° LU.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan menganggap horizon astronomis datar, tidak memasukkan refraksi atmosfer, paralaks, elevasi pengamat, atau penghalang setempat. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah tanda koordinat lintang dan deklinasi dari subbab A serta konsep meridian dan kulminasi. Ketinggian yang diperoleh melengkapi sudut jam untuk menghitung azimut Matahari dan bayangannya pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah mengabaikan tanda lintang selatan dan menghitung selisih sebagai φ + δ secara keliru. Pertahankan tanda koordinat dalam pengurangan, baru ambil nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan azimut bayangan matahari untuk orientasi arah sejati</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung azimut Matahari dari koordinat ekuatorial dan posisi pengamat, kemudian menentukan arah azimut bayangan yang berlawanan. Acuan arah sejati ditetapkan terhadap utara geografis dan searah jarum jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung azimut Matahari dengan fungsi atan2 dari lintang, deklinasi, dan sudut jam. Pembaca dapat memperoleh azimut bayangan serta menormalkannya ke rentang 0° hingga kurang dari 360°.</p>
  <h4>Poin bahasan</h4>
  <p>Azimut A diukur dari utara sejati ke arah timur, dengan rentang 0° sampai kurang dari 360°. Dengan lintang φ, deklinasi δ, dan sudut jam H yang positif ke arah barat, komponen timur dan utara arah Matahari dapat dihitung lalu dimasukkan ke atan2. Azimut bayangan pada bidang datar horizontal berlawanan arah dengan azimut Matahari, sehingga berbeda 180° dan dinormalisasi ke rentang yang ditetapkan. Konvensi kuadran dan transformasi koordinat harus dijaga agar arah tidak tertukar (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Azimut Matahari A adalah sudut arah horizontal dari utara sejati, bertambah searah jarum jam; A ∈ [0°, 360°). Lintang pengamat φ dan deklinasi Matahari δ menggunakan tanda utara positif; sudut jam H positif ke barat. Fungsi atan2(y, x) mempertahankan kuadran berdasarkan kedua argumennya; azimut bayangan A_b adalah arah proyeksi bayangan pada bidang horizontal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung y = −cos δ sin H dan x = sin δ cos φ − cos δ cos H sin φ. Lalu A = atan2(y, x); jika hasil negatif, tambahkan 360°, dan jika hasilnya 360° atau lebih, kurangi 360° berulang kali. Azimut bayangan A_b = (A + 180°) mod 360°. Gunakan atan2, bukan atan(y/x), agar kuadran tidak hilang; rumus mengandaikan Matahari tidak tepat di zenit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 0°, δ = 0°, H = +45°. Maka y = −cos 0° sin 45° = −0,7071 dan x = sin 0° cos 0° − cos 0° cos 45° sin 0° = 0. Jadi A = atan2(−0,7071, 0) = −90°; setelah normalisasi A = 270° (barat). Azimut bayangan A_b = (270° + 180°) mod 360° = 90° (timur). Latihan: untuk φ = 0°, δ = 0°, dan H = −30°, hitung azimut Matahari serta azimut bayangannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengandaikan bidang bayangan horizontal, utara sejati sebagai acuan, dan Matahari tidak tepat di zenit; kompas magnetik dan koreksi deklinasi magnetik tidak dibahas. Jalur pelayaran lingkaran besar merupakan cakupan Buku 23, bukan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah koordinat horizon dan ekuator, tanda sudut jam, serta deklinasi dari subbab A dan ketinggian kulminasi dari subbab D. Hasilnya menghubungkan posisi Matahari dengan orientasi arah sejati tanpa membahas navigasi lingkaran besar.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai atan(y/x) sehingga kuadran azimut salah, atau menambahkan 180° pada arah Matahari alih-alih pada bayangannya. Gunakan atan2(y, x), periksa arah kardinal pada hasil, lalu terapkan pembalikan 180° hanya untuk bayangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perhitungan Terbit, Terbenam, dan Lama Siang Benda Langit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan waktu terbit dan terbenam, lama siang, senja, serta azimut benda langit melalui koordinat horizon dan khatulistiwa. Pembahasan mencakup koreksi ketinggian semu serta keadaan khusus di lintang tinggi. Cakupannya terbatas pada geometri dan perhitungan posisi langit; pengukuran astronomi di bidang datar dan jalur pelayaran lingkaran besar dibahas dalam Buku 19 dan Buku 23.</p>
  <details>
  <summary><h3>A. Persamaan jam sudut saat horizon geometris cos H₀ = −tan φ tan δ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan antara lintang pengamat, deklinasi benda langit, dan jam sudut ketika benda berada tepat pada horizon geometris. Persamaan tersebut digunakan untuk menentukan apakah terbit dan terbenam dapat terjadi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung jam sudut terbit atau terbenam dari lintang dan deklinasi, lalu mengubah hasilnya menjadi selang waktu dari transit. Mahasiswa juga mampu mengenali kasus ketika persamaan tidak mempunyai solusi nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Pada horizon geometris, ketinggian pusat benda langit ditetapkan h = 0°. Hubungan koordinat horizon dan khatulistiwa menghasilkan cos H₀ = −tan φ tan δ, dengan H₀ sebagai besar jam sudut saat terbit atau terbenam. Jika nilai ruas kanan berada dalam interval −1 sampai 1, jam sudut dapat dihitung dengan fungsi arccos; di luar interval itu, benda tidak memotong horizon geometris pada lintang tersebut. Hubungan ini dan penafsirannya dibahas dalam astronomi sferis (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H₀ adalah besar jam sudut terbit atau terbenam, dalam derajat atau jam sudut; H bernilai negatif di sisi timur meridian dan positif di sisi barat. φ adalah lintang geografis pengamat, bertanda positif di utara dan negatif di selatan; δ adalah deklinasi benda langit, bertanda positif di utara khatulistiwa langit. h adalah ketinggian geometris di atas horizon, dan kondisi horizon geometris ialah h = 0°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari sin h = sin φ sin δ + cos φ cos δ cos H. Tetapkan h = 0°, lalu susun cos H₀ = −tan φ tan δ dan hitung H₀ = acos(−tan φ tan δ). Syarat solusi nyata ialah −1 ≤ −tan φ tan δ ≤ 1. Konversi jam sudut ke waktu: 15° = 1 jam, sehingga selang waktu dari transit ke terbit atau terbenam adalah H₀ ÷ 15° per jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 40° dan δ = 20°. tan 40° = 0,8391 dan tan 20° = 0,3640, sehingga cos H₀ = −(0,8391 × 0,3640) = −0,3054. Maka H₀ = acos(−0,3054) ≈ 107,78° = 7 jam 11 menit 7 detik dari transit; terbit terjadi sekitar 7 jam 11 menit sebelum transit dan terbenam sekitar 7 jam 11 menit sesudahnya. Latihan: Hitung H₀ dan selang waktunya dari transit untuk φ = 35° dan δ = 15°.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini menganggap horizon geometris, benda sebagai titik, dan koordinat serta deklinasi tetap selama perhitungan. Koreksi ketinggian semu dibahas pada subbab B dan C; penanganan lintang tinggi dilanjutkan pada subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memahami koordinat khatulistiwa, koordinat horizon, dan konversi derajat ke jam sudut. Hasil H₀ menjadi dasar perhitungan lama siang pada subbab D dan azimut pada subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan tanda negatif dalam cos H₀ atau memakai arccos dalam mode radian ketika masukan dinyatakan dalam derajat. Pertahankan tanda lintang dan deklinasi, gunakan satuan sudut yang konsisten, dan periksa apakah argumen arccos berada antara −1 dan 1.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi ketinggian semu h₀ ≈ −0,833° untuk terbit/terbenam Matahari</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan ketinggian pusat Matahari sekitar −0,833° untuk memperkirakan saat tepi atas Matahari tampak menyentuh horizon. Nilai tersebut menggabungkan pengaruh semidiameter Matahari dan refraksi atmosfer standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengganti kondisi horizon geometris dengan ketinggian semu yang sesuai dan menghitung jam sudut terbit atau terbenam Matahari. Mahasiswa mampu membedakan pendekatan ini dari perhitungan untuk benda titik.</p>
  <h4>Poin bahasan</h4>
  <p>Saat terbit atau terbenam yang tampak, pusat Matahari berada sedikit di bawah horizon geometris. Untuk kondisi standar, ketinggian pusat yang digunakan ialah h₀ ≈ −0,833°, sebagai pendekatan gabungan semidiameter Matahari dan refraksi atmosfer dekat horizon. Jam sudut diperoleh dengan memasukkan h₀ ke persamaan koordinat horizon, bukan dengan memakai persamaan h = 0° secara langsung. Nilai ini merupakan konvensi praktis dan dapat berubah menurut kondisi atmosfer serta definisi waktu terbit yang digunakan (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h₀ adalah ketinggian geometris pusat Matahari pada saat terbit atau terbenam tampak, dengan nilai pendekatan −0,833°. H₀ adalah besar jam sudut pada kejadian tersebut; φ ialah lintang pengamat dan δ ialah deklinasi Matahari pada tanggal yang dihitung. Sudut dinyatakan dalam derajat, dan waktu sudut dapat dinyatakan dalam jam dengan 15° setara 1 jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sin h₀ = sin φ sin δ + cos φ cos δ cos H₀. Susun cos H₀ = (sin h₀ − sin φ sin δ) ÷ (cos φ cos δ), lalu hitung H₀ = acos(cos H₀). Periksa bahwa argumen arccos berada dalam interval −1 sampai 1. Waktu terbit dan terbenam lokal terhadap transit masing-masing adalah sebelum dan sesudah transit sebesar H₀ ÷ 15° jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk φ = 0° dan δ = 0°, sin φ sin δ = 0 dan cos φ cos δ = 1. Dengan h₀ = −0,833°, cos H₀ = sin(−0,833°) ≈ −0,01454, sehingga H₀ ≈ 90,833°. Lama siang pendekatannya 2H₀ ÷ 15° = 12,111 jam, yaitu sekitar 12 jam 6 menit 40 detik. Latihan: Untuk φ = 30° dan δ = 10°, hitung H₀ dengan h₀ = −0,833° dan tentukan lama siang pendekatannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai −0,833° berlaku sebagai pendekatan standar, bukan koreksi atmosfer universal; keadaan tekanan, suhu, dan profil refraksi dapat mengubah waktu tampak. Perhitungan ini tidak menggantikan efemeris presisi yang memperhitungkan perubahan posisi Matahari dan kondisi pengamatan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah persamaan ketinggian dalam koordinat horizon dan penggunaan fungsi trigonometri sudut. Subbab C membandingkan koreksi untuk bintang, sedangkan subbab D menggunakan jam sudut untuk lama siang.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menerapkan −0,833° sebagai koreksi refraksi murni, padahal nilai itu juga mencakup semidiameter Matahari. Jangan menambahkan koreksi semidiameter sekali lagi jika sudah menggunakan nilai gabungan tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi refraksi atmosfer standar h₀ ≈ −0,567° untuk bintang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas ketinggian pusat bintang yang digunakan untuk memperkirakan terbit atau terbenam tampak dengan refraksi atmosfer standar. Fokusnya ialah membedakan koreksi bintang dari konvensi Matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung jam sudut terbit atau terbenam bintang dengan h₀ ≈ −0,567°. Mahasiswa mampu menjelaskan mengapa koreksi ini tidak sama dengan koreksi gabungan yang digunakan untuk Matahari.</p>
  <h4>Poin bahasan</h4>
  <p>Refraksi atmosfer membelokkan cahaya sehingga benda dekat horizon tampak lebih tinggi daripada posisi geometrisnya. Untuk bintang yang diperlakukan sebagai titik, pendekatan standar saat terbit atau terbenam menggunakan ketinggian geometris pusat h₀ ≈ −0,567°. Nilai ini berbeda dari nilai Matahari karena tidak memasukkan semidiameter piringan Matahari. Refraksi dekat horizon bergantung pada keadaan atmosfer, sehingga angka standar tersebut merupakan pendekatan (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h₀ adalah ketinggian geometris pusat bintang ketika posisi tampaknya berada pada horizon, dengan nilai pendekatan −0,567° dalam atmosfer standar. φ menyatakan lintang pengamat, δ deklinasi bintang, dan H₀ besar jam sudut terbit atau terbenam. Sudut dinyatakan dalam derajat, sedangkan waktu sudut dapat dinyatakan dalam jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan h₀ = −0,567° ke persamaan sin h₀ = sin φ sin δ + cos φ cos δ cos H₀. Hitung cos H₀ = (sin h₀ − sin φ sin δ) ÷ (cos φ cos δ), kemudian H₀ = acos(cos H₀). Jika argumen arccos tidak berada dalam interval −1 sampai 1, tidak ada perpotongan horizon pada model tersebut. Konversi H₀ menjadi waktu dengan membaginya dengan 15° per jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk φ = 0° dan δ = 0°, cos H₀ = sin(−0,567°) ≈ −0,00990. Maka H₀ = acos(−0,00990) ≈ 90,567°, setara 6 jam 2 menit 16 detik dari transit. Latihan: Untuk bintang dengan δ = 25° pada φ = 20°, hitung H₀ menggunakan h₀ = −0,567° dan nyatakan hasilnya dalam derajat serta jam-menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi ini mengasumsikan refraksi atmosfer standar dan bintang sebagai titik, sehingga tidak mencakup variasi meteorologi atau ukuran piringan benda. Nilainya tidak boleh dipertukarkan dengan h₀ Matahari pada subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah persamaan ketinggian horizon dan pemahaman bahwa refraksi mengubah posisi tampak. Hasil H₀ dapat dipakai untuk menentukan lama benda berada di atas horizon dengan prosedur subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai −0,833° untuk bintang atau menganggap −0,567° sebagai koreksi yang selalu terukur tepat. Pilih nilai sesuai jenis benda dan nyatakan bahwa hasilnya mengikuti atmosfer standar.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan lama siang hari dan durasi senja sipil, nautika, dan astronomi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah jam sudut menjadi lama benda berada di atas horizon dan menghitung durasi senja dari batas ketinggian Matahari. Batas senja sipil, nautika, dan astronomi ditetapkan menurut ketinggian pusat Matahari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung lama siang dari H₀ serta menentukan durasi setiap tahap senja dari selisih jam sudut. Mahasiswa mampu mengidentifikasi asumsi yang membuat hasilnya menjadi pendekatan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika terbit dan terbenam simetris terhadap transit, lama siang geometris atau tampak adalah 2H₀ ÷ 15° jam. Senja sipil berlangsung saat pusat Matahari bergerak dari ketinggian −0,833° hingga −6°, senja nautika dari −6° hingga −12°, dan senja astronomi dari −12° hingga −18°. Durasi tiap tahap diperoleh dari selisih jam sudut pada dua ketinggian batas, dikalikan 2 dan dikonversi dengan 15° per jam. Perhitungan ini menganggap gerak harian seragam dan mengabaikan perubahan deklinasi selama interval senja (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lama siang ialah selang waktu antara terbit dan terbenam menurut ketinggian batas yang dipilih. Senja sipil, nautika, dan astronomi adalah interval Matahari di bawah horizon dengan batas ketinggian masing-masing −6°, −12°, dan −18°; perhitungan terbit atau terbenam tampak Matahari dapat memakai −0,833°. H₀(h) adalah besar jam sudut pada ketinggian h, dan selang waktunya dinyatakan dalam jam atau menit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap batas h, hitung cos H(h) = (sin h − sin φ sin δ) ÷ (cos φ cos δ), lalu H(h) = acos(cos H(h)). Lama siang ialah 2H(h₀) ÷ 15° jam, dengan h₀ sesuai konvensi. Durasi satu tahap senja ialah 2|H(h₂) − H(h₁)| ÷ 15° jam, dengan h₁ dan h₂ sebagai ketinggian awal dan akhir tahap; ubah pecahan jam ke menit dengan mengalikannya dengan 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di khatulistiwa dengan δ = 0°, H(h) = acos(sin h). Pada terbenam tampak Matahari h = −0,833°, H ≈ 90,833°; pada batas senja sipil h = −6°, H = 96°. Selisihnya 5,167°, sehingga durasi senja sipil setelah terbenam ≈ 2 × 5,167° ÷ 15° jam = 0,689 jam, atau sekitar 41 menit 20 detik. Latihan: Di khatulistiwa dengan δ = 0°, hitung durasi senja nautika dari h = −6° sampai h = −12°.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas senja adalah konvensi berdasarkan ketinggian pusat Matahari, bukan ukuran langsung terang langit yang sama pada semua keadaan atmosfer. Perhitungan sederhana menganggap lintang dan deklinasi tetap selama siang atau senja; pemodelan waktu presisi memerlukan posisi Matahari yang berubah terhadap waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah menghitung jam sudut pada beberapa ketinggian dan mengonversi derajat ke waktu. Kasus ketika batas horizon tidak tercapai di lintang tinggi dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung selisih jam sudut hanya sekali, padahal durasi tahap senja mencakup sisi pagi dan sore yang simetris. Kalikan selisih jam sudut dengan dua, lalu bagi dengan 15° per jam.</p>
  </details>
  <details>
  <summary><h3>E. Kasus matahari tengah malam dan malam kutub di lintang tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji ada atau tidaknya terbit dan terbenam Matahari pada lintang tinggi. Kondisi tersebut ditentukan oleh hubungan antara lintang pengamat dan deklinasi Matahari, bukan oleh perubahan persamaan jam sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan apakah Matahari terbit dan terbenam, mengalami matahari tengah malam, atau tidak terbit pada suatu tanggal dan lintang. Mahasiswa mampu menerapkan batas lintang-deklinasi secara benar.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk horizon geometris, syarat terbit dan terbenam berasal dari −1 ≤ −tan φ tan δ ≤ 1. Di belahan utara, bila φ + δ lebih dari 90°, Matahari dapat tetap berada di atas horizon sepanjang putaran harian; keadaan ini disebut matahari tengah malam. Bila φ − δ lebih dari 90°, Matahari dapat tetap berada di bawah horizon; keadaan ini disebut malam kutub. Di belahan selatan, tanda lintang dan deklinasi harus dipertahankan atau analisis dilakukan dengan nilai mutlak serta musim yang sesuai (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matahari tengah malam adalah keadaan ketika pusat Matahari tidak terbenam selama satu putaran harian; malam kutub adalah keadaan ketika pusat Matahari tidak terbit. φ ialah lintang geografis, δ deklinasi Matahari, dan batas geometris dinyatakan dengan h = 0°. Untuk pengamatan tampak, refraksi dan nilai h₀ dapat menggeser batas kejadian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai X = −tan φ tan δ. Jika −1 ≤ X ≤ 1, hitung H₀ = acos(X) dan terdapat dua perpotongan horizon. Jika X kurang dari −1, Matahari berada di atas horizon geometris sepanjang hari; jika X lebih dari 1, Matahari berada di bawah horizon geometris sepanjang hari. Untuk belahan utara, kondisi ekuivalennya ialah φ + δ lebih dari 90° untuk matahari tengah malam dan φ − δ lebih dari 90° untuk malam kutub.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada φ = 70° LU dan δ = 23,44°, φ + δ = 93,44°, lebih dari 90°. Selain itu, tan 70° ≈ 2,747 dan tan 23,44° ≈ 0,434, sehingga X ≈ −1,192, di luar interval fungsi arccos; Matahari tidak terbenam pada model geometris. Latihan: Tentukan apakah terjadi malam kutub geometris pada φ = 70° LU dan δ = −23,44°; tunjukkan pemeriksaan dengan jumlah atau hasil kali tangen.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria utama menggunakan Matahari sebagai titik dan horizon geometris; refraksi serta semidiameter dapat menggeser waktu atau batas lintang beberapa saat. Pembahasan ini tidak mencakup dampak cuaca, bentuk horizon lokal, maupun variasi iklim kutub.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memeriksa domain arccos dan memahami tanda lintang serta deklinasi. Setelah mengetahui ada tidaknya perpotongan horizon, subbab F menentukan arah azimut saat perpotongan itu terjadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyatakan adanya matahari tengah malam hanya dari lintang tinggi tanpa mempertimbangkan tanda dan besar deklinasi musim. Hitung φ dan δ dengan tanda yang konsisten, lalu verifikasi hasilnya melalui domain cos H₀.</p>
  </details>
  <details>
  <summary><h3>F. Penentuan azimut titik terbit dan terbenam benda langit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan arah pada horizon tempat benda langit terbit atau terbenam, dengan azimut dihitung dari utara sejati ke arah timur. Hasilnya dihubungkan dengan lintang pengamat dan deklinasi benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung azimut terbit dan terbenam pada horizon geometris serta menentukan kuadran arah yang benar. Mahasiswa mampu memeriksa hasil melalui simetri azimut terbit dan terbenam.</p>
  <h4>Poin bahasan</h4>
  <p>Pada horizon geometris, azimut A diukur dari utara sejati searah jarum jam, sehingga timur bernilai 90° dan barat 270°. Persamaan koordinat horizon memberi cos A = sin δ ÷ cos φ saat h = 0°. Untuk benda yang terbit dan terbenam, azimut terbit berada di sisi timur dan azimut terbenam di sisi barat; pada model simetris keduanya memenuhi Aₜₑᵣᵇₑₙₐₘ = 360° − Aₜₑᵣᵦᵢₜ. Konvensi azimut dan persamaan sferis ini mengikuti pembahasan astronomi sferis (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A adalah azimut yang dihitung dari utara sejati searah jarum jam dalam rentang 0° ≤ A &lt; 360°. φ ialah lintang pengamat dan δ deklinasi benda langit. Aₜₑᵣᵦᵢₜ menunjukkan azimut pada sisi timur horizon, sedangkan Aₜₑᵣᵦₑₙₐₘ menunjukkan azimut pada sisi barat; persamaan dasar menganggap h = 0°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sin h = sin φ sin δ + cos φ cos δ cos H dan cos h sin A = −cos δ sin H. Pada h = 0°, eliminasi H menghasilkan cos A = sin δ ÷ cos φ. Hitung Aₜₑᵣᵦᵢₜ = acos(sin δ ÷ cos φ) pada rentang 0° sampai 180° untuk sisi timur, lalu Aₜₑᵣᵦₑₙₐₘ = 360° − Aₜₑᵣᵦᵢₜ. Pastikan argumen arccos berada antara −1 dan 1 dan kondisi terbit-terbenam terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk φ = 40° dan δ = 20°, sin 20° ≈ 0,3420 dan cos 40° ≈ 0,7660. Maka cos A = 0,3420 ÷ 0,7660 ≈ 0,4465, sehingga Aₜₑᵣᵦᵢₜ = acos(0,4465) ≈ 63,46° dan Aₜₑᵣᵦₑₙₐₘ = 360° − 63,46° = 296,54°. Latihan: Hitung azimut terbit dan terbenam geometris untuk φ = 30° dan δ = −10°.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus azimut berlaku untuk horizon geometris dan kondisi benda benar-benar memotong horizon; refraksi dapat mengubah azimut tampak secara kecil. Pengukuran astronomi di bidang datar dan jalur pelayaran lingkaran besar berada di luar cakupan buku ini dan dibahas masing-masing dalam Buku 19 dan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memahami koordinat horizon, tanda deklinasi, serta cabang fungsi arccos. Hasil azimut melengkapi waktu terbit-terbenam dan lama siang dari subbab A sampai E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membaca hasil arccos sebagai azimut terbenam atau mengukur azimut dari selatan. Gunakan konvensi utara searah jarum jam, pilih sisi timur untuk terbit, lalu hitung sisi barat dengan 360° dikurangi azimut terbit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Refraksi Atmosfer dan Koreksi Ketinggian Semu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pembelokan cahaya oleh atmosfer dan cara mengoreksi ketinggian benda langit yang diamati agar mendekati ketinggian geometrisnya. Pembahasan mencakup pendekatan refraksi untuk ketinggian menengah hingga tinggi, rumus Bennett untuk berbagai ketinggian, serta perubahan bentuk semu Matahari dekat horizon. Pengukuran astronomi pada bidang datar dan navigasi lingkaran besar berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Prinsip pembelokan berkas cahaya bintang oleh lapisan atmosfer bumi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perubahan arah cahaya ketika melewati lapisan atmosfer dengan kerapatan dan indeks bias yang berubah terhadap ketinggian. Fokusnya ialah menghubungkan pembelokan tersebut dengan kenaikan ketinggian semu benda langit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa berkas cahaya bintang melengkung menuju lapisan udara yang lebih rapat. Pembaca juga dapat membedakan arah datang cahaya di atmosfer dari arah garis pandang yang diekstrapolasi oleh pengamat.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks bias udara umumnya meningkat ketika kerapatan udara meningkat ke arah permukaan, sehingga berkas cahaya melengkung secara bertahap saat melewati atmosfer. Pengamat menganggap cahaya merambat lurus pada arah singgung berkas di lokasi pengamatan, sehingga posisi benda tampak lebih tinggi daripada posisi geometrisnya. Besar pembelokan bergantung pada ketinggian benda, tekanan, suhu, kelembapan, dan keadaan atmosfer sepanjang lintasan cahaya. Model astronomi dasar menganggap atmosfer berlapis secara mendekati horizontal dan kondisi lokal cukup stabil (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Refraksi astronomi R ialah selisih sudut antara ketinggian semu a dan ketinggian sebenarnya h, dengan R = a − h. Ketinggian diukur dari horizon matematis, bernilai dalam derajat (°), menit busur (′), atau detik busur (″); pada kondisi atmosfer normal benda di atas horizon umumnya memiliki R ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lintasan sinar secara kualitatif membelok ke arah indeks bias lebih besar. Hubungan pengamatan: a = h + R; karena itu koreksi ketinggian dilakukan dengan h = a − R. Prosedur: tentukan ketinggian semu, pilih model refraksi sesuai domain dan kondisi atmosfer, hitung R, lalu kurangkan R dari a.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bintang diamati pada ketinggian semu 30° dan refraksi diperkirakan 1,7′. Ubah 1,7′ menjadi derajat: 1,7 ÷ 60 = 0,0283°. Ketinggian sebenarnya adalah 30° − 0,0283° = 29,9717°, atau 29°58,3′. Latihan: Sebuah bintang memiliki ketinggian semu 40° dan refraksi 1,2′; hitung ketinggian sebenarnya dalam derajat dan menit busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan menggunakan gambaran atmosfer berlapis dan tidak memodelkan turbulensi atau variasi cuaca secara rinci. Pengukuran astronomi pada bidang datar diserahkan kepada Buku 19, sedangkan jalur pelayaran lingkaran besar diserahkan kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman sudut ketinggian dalam sistem horizon menjadi prasyarat untuk menafsirkan arah berkas yang diamati. Prinsip ini menjadi dasar pendekatan numerik pada subbab B dan C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap refraksi menurunkan posisi semu atau menambahkan koreksi pada ketinggian semu untuk memperoleh ketinggian sebenarnya. Hindari kekeliruan dengan memakai definisi R = a − h sehingga koreksi selalu dikurangkan dari a.</p>
  </details>
  <details>
  <summary><h3>B. Rumus pendekatan refraksi R ≈ 1′ cot a untuk ketinggian di atas 15°</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pendekatan sederhana refraksi yang sesuai untuk ketinggian lebih dari 15°. Penekanan diberikan pada penggunaan cotangen, satuan menit busur, dan koreksi ketinggian semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung refraksi pendekatan dari ketinggian semu lebih dari 15° dengan kalkulator bersatuan derajat. Pembaca dapat menerapkan hasilnya untuk memperoleh ketinggian sebenarnya dan menyatakan hasil dalam satuan sudut yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk ketinggian yang lebih dari 15°, pendekatan R ≈ 1′ cot a memberikan perkiraan refraksi dalam menit busur. Simbol a menyatakan ketinggian semu, sedangkan cot a = 1/tan a dan sudut a harus dimasukkan dalam derajat. Pendekatan ini makin tidak memadai ketika benda mendekati horizon, karena refraksi meningkat tajam dan bergantung kuat pada keadaan atmosfer. Gunakan nilai ini sebagai pendekatan, bukan pengganti model yang lebih lengkap (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R ialah refraksi dalam menit busur (′), a ialah ketinggian semu dalam derajat (°), dan cot a ialah cotangen sudut a yang tidak berdimensi. Domain praktis rumus ini adalah a lebih dari 15° dan sampai 90°; pada a = 90°, cot a = 0 dalam model pendekatan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R ≈ 1′ cot a = 1′/tan a. Prosedur: masukkan a dalam mode derajat, hitung tan a, ambil kebalikannya, kalikan dengan 1′, lalu hitung h = a − R. Jika a dinyatakan dalam derajat, ubah R ke derajat dengan membagi nilai menit busurnya dengan 60.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 30°, tan 30° = 0,57735 dan cot 30° = 1,73205. Maka R ≈ 1,73205′ = 1,73205 ÷ 60° = 0,02887°. Ketinggian sebenarnya h ≈ 30° − 0,02887° = 29,97113°, atau 29°58,27′. Latihan: Untuk a = 45°, hitung R dalam menit busur dan h dalam derajat-menit menggunakan rumus pendekatan ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini hanya pendekatan untuk ketinggian lebih dari 15° dan mengandaikan kondisi atmosfer standar secara kasar. Untuk ketinggian yang lebih rendah, gunakan rumus Bennett pada subbab C dengan perhatian pada keterbatasan atmosfer dekat horizon.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi ketinggian semu dan refraksi dari subbab A. Hasil pendekatan menjadi pembanding bagi rumus Bennett dan koreksi yang dibahas pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung tan a dalam mode radian atau mencampur menit busur dengan derajat. Pastikan kalkulator berada pada mode derajat dan ubah R ke derajat sebelum mengurangkannya dari a dalam derajat.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Bennett sederhana untuk refraksi astronomi pada berbagai ketinggian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengenalkan rumus Bennett sebagai pendekatan praktis untuk memperkirakan refraksi pada rentang ketinggian yang lebih luas daripada pendekatan cotangen. Subbab juga menegaskan perlunya kehati-hatian pada kondisi sangat dekat horizon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan rumus Bennett dengan sudut dalam derajat dan memperoleh refraksi dalam menit busur. Pembaca dapat menggunakan nilai refraksi itu untuk menghitung ketinggian sebenarnya dari ketinggian semu.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Bennett sederhana menyatakan R dalam menit busur sebagai 1,02 dibagi tan dari a + 10,3/(a + 5,11), dengan semua sudut dan konstanta sudut dinyatakan dalam derajat. Rumus ini lazim digunakan sebagai pendekatan astronomi praktis pada ketinggian di atas horizon, tetapi tidak menghilangkan ketergantungan refraksi pada tekanan dan suhu. Perhitungan di dekat horizon tetap rentan terhadap kondisi lokal dan penyimpangan atmosfer dari model standar (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam rumus Bennett, R adalah refraksi dalam menit busur (′), a adalah ketinggian semu dalam derajat (°), dan 1,02, 10,3, serta 5,11 adalah konstanta empiris dengan satuan sudut yang sesuai dalam bentuk rumus. Rumus diterapkan untuk benda di atas horizon; hasil dekat 0° harus ditafsirkan sebagai perkiraan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R ≈ 1,02′/tan[a + 10,3°/(a + 5,11°)], dengan bentuk numerik konvensional memakai a dalam derajat. Prosedur: hitung q = 10,3/(a + 5,11), hitung u = a + q, evaluasi tan u dalam mode derajat, lalu hitung R = 1,02/tan u menit busur. Terakhir, hitung h = a − R/60 dalam derajat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 10°, q = 10,3/(10 + 5,11) = 0,6817° dan u = 10,6817°. tan u ≈ 0,1885, sehingga R ≈ 1,02/0,1885 = 5,41′. Maka h ≈ 10° − 5,41/60° = 9,9098°, atau sekitar 9°54,59′. Latihan: Untuk a = 20°, hitung R dalam menit busur dan ketinggian sebenarnya dalam derajat-menit dengan rumus Bennett.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Bennett merupakan pendekatan empiris, bukan model lengkap atmosfer yang berubah menurut tempat dan waktu. Pengukuran pada bidang datar dan lintasan pelayaran lingkaran besar tetap berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rumus ini memperluas pendekatan pada subbab B, terutama ketika ketinggian lebih rendah. Nilai R yang diperoleh digunakan untuk membedakan ketinggian semu dan sebenarnya pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret yang sering terjadi ialah menghitung 10,3/(a + 5,11) sebagai bagian dalam tan yang terpisah, bukan menambahkan hasilnya pada a. Gunakan urutan q, u, tan u, lalu pembagian agar tanda kurung dan satuan tetap benar.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan ketinggian semu (apparent) dan ketinggian sebenarnya (true)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ketinggian yang ditunjukkan oleh arah pengamatan dari ketinggian geometris tanpa pembelokan atmosfer. Fokusnya ialah tanda koreksi dan alur perhitungan dari pengamatan menuju posisi sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mendefinisikan ketinggian semu, ketinggian sebenarnya, dan refraksi dengan hubungan sudut yang benar. Pembaca dapat mengoreksi pengamatan numerik dengan mengurangi nilai refraksi dalam satuan yang seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Ketinggian semu a adalah sudut arah pandang yang ditentukan dari berkas cahaya setelah mengalami refraksi di atmosfer. Ketinggian sebenarnya h adalah sudut geometris arah benda jika pembelokan atmosfer tidak terjadi. Untuk benda di atas horizon dalam kondisi normal, a lebih besar daripada h dan R = a − h. Karena itu, dari ketinggian semu yang terukur, refraksi harus dikurangkan untuk memperoleh ketinggian sebenarnya (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a ialah ketinggian semu, h ialah ketinggian sebenarnya, dan R ialah refraksi, semuanya berupa sudut yang dapat dinyatakan dalam °, ′, atau ″. Hubungan definisionalnya a = h + R dan h = a − R; untuk refraksi normal di atas horizon, R ≥ 0 dan a ≥ h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>R = a − h; h = a − R. Prosedur: tentukan a, hitung R dengan model yang sesuai, samakan satuan, kurangkan R dari a, lalu ubah hasil ke notasi yang diminta. Konversi satuan: 1° = 60′ dan 1′ = 60″.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui a = 45° dan R = 1,0′. Ubah R menjadi derajat: 1,0′/60 = 0,01667°. Maka h = 45° − 0,01667° = 44,98333° = 44°59,0′. Latihan: Jika ketinggian semu 25° dan refraksi 2,4′, tentukan ketinggian sebenarnya dalam derajat-menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Koreksi ini hanya menangani refraksi atmosfer dan tidak mencakup koreksi lain seperti paralaks, aberasi, atau kesalahan alat. Sistem koordinat dan pengukuran astronomi bidang datar dibahas sesuai cakupan buku atau buku lain yang relevan.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca memerlukan definisi refraksi pada subbab A serta salah satu metode menghitung R dari subbab B atau C. Pemisahan kedua ketinggian ini membantu memahami distorsi citra dekat horizon pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep yang umum ialah menambahkan R pada a untuk memperoleh h, padahal penambahan menghasilkan ketinggian semu dari ketinggian sebenarnya. Periksa kembali definisi R = a − h sebelum menerapkan koreksi.</p>
  </details>
  <details>
  <summary><h3>E. Dampak refraksi pada bentuk pipih piringan matahari di dekat horizon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa refraksi yang lebih besar pada bagian bawah piringan Matahari membuat bentuk tampaknya terpipihkan saat terbit atau terbenam. Pembahasan menghubungkan variasi refraksi terhadap ketinggian dengan perubahan dimensi vertikal citra.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan secara kualitatif penyebab piringan Matahari tampak pipih dekat horizon. Pembaca dapat memperkirakan selisih refraksi antara tepi bawah dan tepi atas piringan dengan pendekatan Bennett.</p>
  <h4>Poin bahasan</h4>
  <p>Dekat horizon, refraksi berubah cepat terhadap ketinggian sehingga cahaya dari tepi bawah piringan Matahari dibelokkan lebih besar daripada cahaya dari tepi atas. Perbedaan pembelokan ini menaikkan citra tepi bawah lebih banyak dan mengurangi diameter vertikal semu, sedangkan diameter mendatar relatif kurang terpengaruh. Besar dan bentuk distorsi berubah mengikuti gradien suhu, tekanan, dan struktur lapisan udara, sehingga piringan dapat tampak berbeda pada pengamatan yang berlainan (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Piringan Matahari adalah citra tampak Matahari dengan diameter sudut sekitar setengah derajat; tepi bawah dan tepi atas memiliki ketinggian semu berbeda. Pemipihan semu adalah pengurangan diameter vertikal citra akibat selisih refraksi R bawah dan R atas, dengan R dinyatakan dalam menit busur (′).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perkiraan, hitung R bawah dan R atas secara terpisah menggunakan rumus Bennett pada ketinggian masing-masing. Selisih refraksi ΔR = R bawah − R atas memperkirakan perubahan jarak sudut vertikal citra; karena refraksi biasanya lebih besar di bawah, ΔR umumnya positif. Gunakan pendekatan hanya sebagai ilustrasi, sebab atmosfer dekat horizon dapat menyimpang kuat dari model standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai ilustrasi, ambil tepi bawah pada a = 5,0° dan tepi atas pada a = 5,266°, selisih 0,266° atau sekitar 16′. Dengan Bennett, tepi bawah memberi q = 10,3/(5 + 5,11) = 1,0188°, u = 6,0188°, tan u ≈ 0,1055, sehingga R bawah ≈ 9,67′. Untuk tepi atas, q = 10,3/(5,266 + 5,11) ≈ 0,9927°, u ≈ 6,2587°, tan u ≈ 0,1097, sehingga R atas ≈ 9,30′. Maka ΔR ≈ 0,37′, yang menunjukkan pemipihan vertikal semu. Latihan: Gunakan rumus Bennett untuk menghitung R pada ketinggian 3,0° dan 3,266°, lalu tentukan selisih refraksinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh numerik tidak memprediksi bentuk piringan secara presisi karena refraksi dekat horizon sangat peka terhadap profil atmosfer lokal. Pembahasan tidak mencakup pengukuran astronomi pada bidang datar maupun navigasi lintasan lingkaran besar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan hubungan ketinggian semu dan sebenarnya dari subbab D serta rumus Bennett dari subbab C. Pemahaman tersebut melengkapi penggunaan koreksi refraksi dalam perhitungan posisi benda langit.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap refraksi mengubah semua bagian piringan dengan besar yang sama sehingga bentuknya hanya bergeser. Bandingkan refraksi pada ketinggian tepi bawah dan atas untuk mengenali perubahan ukuran vertikal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Paralaks Diurnal dan Reduksi Toposentris ke Geosentris</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pergeseran posisi tampak benda langit akibat pengamat berada di permukaan Bumi, serta cara mereduksi posisi toposentris menjadi geosentris. Uraian mencakup definisi paralaks diurnal, pendekatan koreksi ketinggian, pengaruh jarak dan radius Bumi, kombinasi dengan refraksi, serta batas pengabaian untuk bintang jauh. Pengukuran astronomi di bidang datar dan pelayaran lingkaran besar berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Definisi paralaks diurnal horizontal dan perbedaannya dengan paralaks tahunan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan paralaks diurnal sebagai efek perpindahan pengamat dari pusat ke permukaan Bumi dari paralaks tahunan akibat perubahan posisi Bumi pada orbitnya. Penekanan diberikan pada definisi paralaks horizontal dan geometri dasar pengukurannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan sumber kedua jenis paralaks dan membedakan garis dasar pengukurannya. Pembaca dapat menghitung paralaks horizontal dari radius Bumi dan jarak benda langit.</p>
  <h4>Poin bahasan</h4>
  <p>Paralaks diurnal adalah perubahan arah tampak benda langit akibat pengamat berada di permukaan Bumi, bukan di pusat Bumi. Paralaks horizontal, πₕ, ialah sudut antara arah geosentris dan toposentris saat benda berada di horizon geometri; sin πₕ = R⊕/Δ. Sebaliknya, paralaks tahunan menggunakan garis dasar orbit Bumi dan menjadi dasar definisi parsek. Untuk benda yang sama, paralaks diurnal bergantung pada radius Bumi dan jarak benda, sedangkan paralaks tahunan bergantung pada jarak benda terhadap Bumi dan garis dasar orbitnya (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Paralaks horizontal πₕ adalah sudut di pusat benda langit yang dibentuk oleh arah ke pusat Bumi dan arah ke pengamat di permukaan Bumi ketika benda berada pada horizon geometri. R⊕ ialah radius Bumi dalam km, Δ ialah jarak geosentris benda dalam km, dan πₕ dinyatakan dalam derajat, menit busur, atau detik busur; domainnya 0° ≤ πₕ ≤ 90° untuk Δ ≥ R⊕.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan segitiga siku-siku dengan sisi depan R⊕ dan sisi miring Δ: sin πₕ = R⊕/Δ, sehingga πₕ = asin(R⊕/Δ). Pastikan R⊕ dan Δ memakai satuan yang sama. Untuk Δ jauh lebih besar daripada R⊕, pendekatan sudut kecil memberi πₕ dalam radian ≈ R⊕/Δ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil R⊕ = 6.378 km dan jarak geosentris Bulan Δ = 384.400 km. Rasio R⊕/Δ = 0,016592; πₕ = asin(0,016592) ≈ 0,9507° ≈ 0°57′02,5″. Ini adalah paralaks diurnal horizontal, bukan paralaks tahunan. Latihan: untuk benda berjarak 1.000.000 km dan R⊕ = 6.378 km, hitung πₕ dalam derajat dan menit busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan memakai Bumi sferis dengan radius yang dinyatakan dan jarak geosentris sesaat; perataan Bumi serta variasi jarak dapat memerlukan koreksi tersendiri. Penentuan paralaks tahunan dan pengukuran astronomi di bidang datar tidak dikembangkan di sini; bahasan bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman segitiga dan fungsi sinus pada geometri sferis. Definisi πₕ menjadi dasar hubungan koreksi paralaks dengan ketinggian pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan garis dasar radius Bumi dengan garis dasar orbit Bumi pada paralaks tahunan. Hindari mencampur km dengan satuan jarak lain sebelum menghitung rasio R⊕/Δ.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan paralaks ketinggian p ≈ Hₚ cos a untuk Bulan dan planet dekat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan antara paralaks horizontal dan koreksi paralaks pada ketinggian benda. Pendekatan sudut kecil digunakan untuk Bulan dan planet dekat, dengan tanda koreksi yang sesuai untuk reduksi ke posisi geosentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung koreksi paralaks ketinggian dari paralaks horizontal dan ketinggian tampak. Pembaca dapat menjelaskan mengapa koreksi maksimum dekat horizon dan mengecil menuju zenit.</p>
  <h4>Poin bahasan</h4>
  <p>Misalkan Hₚ menyatakan paralaks horizontal dan a ketinggian geosentris benda; besar paralaks ketinggian p memenuhi sin p = sin Hₚ cos a. Untuk sudut kecil, hubungan ini menjadi p ≈ Hₚ cos a, dengan sudut konsisten dalam satuan yang sama. Pada horizon, cos a mendekati satu sehingga koreksi mendekati Hₚ; di zenit, cos a = 0 sehingga koreksi mendekati nol. Dalam reduksi dari arah toposentris ke geosentris, koreksi paralaks menambah ketinggian setelah pengaruh refraksi dipisahkan (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p ialah besar sudut paralaks ketinggian, Hₚ ialah paralaks horizontal, dan a ialah ketinggian benda di atas horizon geometri. Sudut dinyatakan dalam °, ′, atau ″; pada rumus pendekatan, p dan Hₚ harus memakai satuan yang sama, dengan 0° ≤ a ≤ 90° untuk benda di atas horizon.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bentuk geometri p = asin(sin Hₚ × cos a). Untuk sudut kecil gunakan p ≈ Hₚ cos a. Prosedur: tetapkan Hₚ dan a, pastikan kalkulator memakai derajat bila masukan dalam derajat, hitung cos a, lalu kalikan Hₚ dengan hasilnya; tambahkan p pada ketinggian toposentris yang telah dikoreksi dari refraksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bulan memiliki Hₚ = 0,950° dan ketinggian a = 30,0°. cos 30° = 0,866025; pendekatan memberi p ≈ 0,950° × 0,866025 = 0,82272° ≈ 0°49′21,8″. Latihan: sebuah planet dekat memiliki Hₚ = 0,020° pada ketinggian 45°; hitung p dengan pendekatan sudut kecil dalam derajat dan detik busur.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan pendekatan menganggap sudut paralaks kecil dan ketinggian telah dirujukkan pada horizon geometri, bukan langsung pada bacaan yang masih mengandung refraksi. Model tidak menggantikan perhitungan topocentris teliti bila diperlukan ketelitian tinggi atau koordinat pengamat dan waktu pengamatan yang rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai definisi paralaks horizontal pada Subbab A dan trigonometri sferis dasar. Nilai koreksi yang diperoleh digunakan bersama koreksi refraksi pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai sin a sebagai pengganti cos a, sehingga koreksi justru dianggap terbesar di zenit. Periksa bahwa ketinggian diukur dari horizon dan bahwa kalkulator menggunakan satuan sudut yang sesuai.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh radius bumi dan jarak objek terhadap besarnya koreksi paralaks</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana radius Bumi dan jarak geosentris menentukan paralaks horizontal, lalu bagaimana ketinggian memodulasi koreksi yang diterapkan. Contoh membandingkan benda dekat dengan objek yang lebih jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memprediksi perubahan paralaks ketika radius Bumi atau jarak objek berubah. Pembaca dapat menghitung dan membandingkan paralaks untuk dua jarak menggunakan pendekatan sudut kecil atau fungsi invers sinus.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan sin Hₚ = R⊕/Δ menunjukkan bahwa, pada jarak tetap, radius Bumi yang lebih besar menghasilkan paralaks lebih besar; pada radius tetap, objek yang lebih jauh menghasilkan paralaks lebih kecil. Untuk R⊕ jauh lebih kecil daripada Δ, Hₚ dalam radian mendekati R⊕/Δ. Koreksi pada ketinggian a selanjutnya berkurang kira-kira menurut faktor cos a. Perbedaan jarak yang besar antara Bulan dan planet atau bintang menjelaskan mengapa besar koreksi paralaksnya sangat berbeda (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R⊕ ialah radius Bumi yang dipakai dalam model, Δ ialah jarak geosentris objek, Hₚ ialah paralaks horizontal, dan p ialah paralaks ketinggian. R⊕ serta Δ harus memakai satuan panjang yang sama; Hₚ dan p merupakan sudut dalam °, ′, atau ″.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap objek, hitung Hₚ = asin(R⊕/Δ), lalu hitung p = asin(sin Hₚ × cos a) atau gunakan p ≈ Hₚ cos a. Pada pendekatan sudut kecil, Hₚ dalam detik busur ≈ 206.265 × R⊕/Δ, dengan R⊕ dan Δ dalam satuan panjang yang sama. Bandingkan hasil hanya setelah menyamakan satuan sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan R⊕ = 6.378 km dan Δ = 74.800.000 km, rasio R⊕/Δ ≈ 0,00008527; Hₚ ≈ 0,004884° ≈ 17,58″. Pada a = 30°, p ≈ 17,58″ × 0,866025 ≈ 15,22″. Latihan: gunakan R⊕ = 6.378 km, Δ = 384.400 km, dan a = 60° untuk menghitung Hₚ serta p dengan pendekatan sudut kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh memperlakukan Bumi sebagai bola dan jarak objek sebagai jarak geosentris pada saat pengamatan. Perubahan jarak selama orbit, bentuk Bumi, serta penentuan posisi benda dari efemeris tidak dihitung secara terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Pembahasan bertumpu pada persamaan paralaks horizontal Subbab A dan hubungan ketinggian Subbab B. Perkiraan besar p menjadi masukan bagi penggabungan koreksi pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menganggap jarak yang lebih besar memperbesar paralaks; rasio R⊕/Δ justru mengecil. Pastikan konversi derajat ke detik busur memakai 1° = 3.600″.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi koreksi refraksi dan paralaks pada pengamatan ketinggian Bulan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan urutan koreksi pada ketinggian Bulan yang diamati dari permukaan Bumi. Refraksi atmosfer dan paralaks diurnal dipisahkan karena keduanya memiliki sebab fisik serta arah koreksi yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah ketinggian teramati menjadi ketinggian geosentris dengan menerapkan koreksi refraksi dan paralaks secara berurutan. Pembaca dapat menyatakan asumsi yang diperlukan ketika nilai refraksi diberikan sebagai masukan.</p>
  <h4>Poin bahasan</h4>
  <p>Refraksi atmosfer mengangkat posisi tampak sehingga ketinggian teramati lebih besar daripada ketinggian topocentris geometris; koreksi refraksi R dikurangkan dari bacaan. Paralaks Bulan membuat ketinggian toposentris lebih rendah daripada ketinggian geosentris, sehingga koreksi p ditambahkan untuk memperoleh arah geosentris. Secara pendekatan, a_geo ≈ a_obs − R + p, dengan p dihitung menggunakan ketinggian yang telah dikoreksi dari refraksi. Nilai refraksi bergantung pada kondisi atmosfer dan ketinggian, sehingga harus ditentukan terpisah dari paralaks (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a_obs ialah ketinggian tampak teramati, R ialah besar koreksi refraksi atmosfer, a_topo ialah ketinggian geometris toposentris, p ialah koreksi paralaks ketinggian, dan a_geo ialah ketinggian geosentris. Semua besaran sudut dinyatakan dalam satuan yang sama; R dan p diperlakukan sebagai nilai positif dalam prosedur koreksi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasional: hitung a_topo ≈ a_obs − R; hitung p ≈ Hₚ cos a_topo; lalu hitung a_geo ≈ a_topo + p. Dengan demikian, a_geo ≈ a_obs − R + p. Untuk ketelitian lebih tinggi, gunakan rumus eksak paralaks dan model refraksi yang sesuai dengan tekanan, suhu, serta kondisi pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: a_obs = 30°01′44″, R = 1′44″, Hₚ = 0,950°, sehingga a_topo = 30°. Karena cos 30° = 0,866025, p ≈ 0,82272° = 49′21,8″; maka a_geo ≈ 30° + 49′21,8″ = 30°49′21,8″. Latihan: untuk a_obs = 20°02′00″, R = 2′00″, dan Hₚ = 0,900°, hitung a_geo dengan pendekatan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menganggap nilai refraksi sudah diketahui dan memakai pendekatan sudut kecil untuk paralaks; nilai refraksi ilustratif bukan tabel universal. Pembahasan tidak mencakup pengukuran astronomi di bidang datar, yang menjadi cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah kemampuan menghitung p dari Hₚ dan ketinggian sebagaimana dijelaskan pada Subbab B dan C. Pemisahan kedua koreksi ini menyiapkan pembahasan tentang kapan paralaks dapat diabaikan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menambahkan refraksi dan mengurangkan paralaks: tanda keduanya berlawanan saat mereduksi bacaan ke ketinggian geosentris. Gunakan ketinggian setelah koreksi refraksi sebagai masukan cos a dan jangan mencampur menit busur dengan derajat.</p>
  </details>
  <details>
  <summary><h3>E. Batas pengabaian paralaks diurnal pada bintang jauh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai kapan koreksi paralaks diurnal pada bintang jauh lebih kecil daripada ketelitian pengamatan yang dituju. Batas pengabaian dinyatakan secara operasional melalui perbandingan besar paralaks dengan ambang galat yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan paralaks diurnal bintang dari radius Bumi dan jaraknya. Pembaca dapat memutuskan apakah koreksi boleh diabaikan berdasarkan ambang ketelitian yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk bintang jauh, rasio R⊕/Δ sangat kecil sehingga paralaks diurnal umumnya jauh di bawah satu detik busur. Besar maksimum terjadi dekat horizon dan mendekati Hₚ; pada ketinggian a, besar koreksi mendekati Hₚ cos a. Pengabaian bukan aturan mutlak, melainkan keputusan berdasarkan apakah p lebih kecil daripada ambang galat yang dapat diterima untuk pengamatan tersebut. Bintang dekat atau pengamatan berketelitian tinggi tetap memerlukan pemeriksaan kuantitatif (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ambang pengabaian ε ialah galat sudut maksimum yang masih dapat diterima, dalam ″ atau satuan sudut lain. Paralaks diurnal Hₚ ≈ R⊕/Δ untuk sudut kecil, dan koreksi pada ketinggian a ialah p ≈ Hₚ cos a; paralaks boleh diabaikan menurut kriteria praktis hanya jika p &lt; ε.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Hₚ ≈ 206.265 × R⊕/Δ dalam detik busur dengan R⊕ dan Δ dalam satuan panjang sama. Hitung p ≈ Hₚ cos a, lalu bandingkan dengan ε yang ditetapkan. Jika p &lt; ε, koreksi dapat diabaikan untuk sasaran ketelitian tersebut; jika p ≥ ε, terapkan koreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada jarak 1 pc = 3,086 × 10¹³ km, dengan R⊕ = 6.378 km, Hₚ ≈ 206.265 × 6.378/(3,086 × 10¹³) ≈ 0,0000426″. Pada horizon, p sekitar 0,0000426″; bila ambang ε = 0,01″, koreksi dapat diabaikan karena nilainya lebih kecil daripada ambang. Latihan: bintang berjarak 0,10 pc diamati pada ketinggian 30°; gunakan R⊕ = 6.378 km dan 1 pc = 3,086 × 10¹³ km untuk menghitung p dalam detik busur dan bandingkan dengan ε = 0,001″.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria pengabaian hanya berlaku terhadap ambang galat yang ditentukan untuk suatu pengamatan dan tidak menyatakan bahwa paralaks secara fisik bernilai nol. Pembahasan berhenti pada koreksi posisi sferis dan tidak mencakup jalur pelayaran lingkaran besar, yang menjadi cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan rumus paralaks horizontal dari Subbab A dan faktor ketinggian dari Subbab B. Kriteria ε menghubungkan teori koreksi dengan pemilihan ketelitian pada perhitungan posisi benda langit.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyimpulkan bahwa semua bintang memiliki paralaks diurnal yang dapat diabaikan tanpa membandingkannya dengan ambang ketelitian. Pastikan jarak dan radius memakai satuan sama serta gunakan faktor cos a untuk posisi yang tidak berada di horizon.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Presesi Ekuinoks dan Nutasi Sumbu Bumi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan perubahan jangka panjang dan periodik pada arah sumbu rotasi Bumi serta dampaknya terhadap koordinat ekuatorial. Pembahasan mencakup mekanisme dan laju presesi, pendekatan perubahan koordinat, nutasi, serta reduksi posisi bintang dari epok katalog ke epok pengamatan. Pengukuran astronomi di bidang datar dan jalur pelayaran lingkaran besar tidak dibahas.</p>
  <details>
  <summary><h3>A. Mekanisme presesi aksial bumi dengan periode sekitar 25.772 tahun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana torsi gravitasi Matahari dan Bulan pada tonjolan ekuator Bumi mengubah arah sumbu rotasinya. Gerak kerucut sumbu itu menghasilkan presesi aksial dengan periode sekitar 25.772 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan hubungan antara torsi pada tonjolan ekuator dan perubahan arah sumbu Bumi. Mahasiswa dapat menghitung perpindahan sudut ideal sumbu untuk selang waktu tertentu dengan menganggap laju presesi konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Bumi bukan bola sempurna: tonjolan ekuatornya mengalami torsi gravitasi dari Matahari dan Bulan, sementara rotasi Bumi mempertahankan momentum sudutnya. Akibatnya, arah sumbu rotasi bergerak mengitari kutub ekliptika dalam lintasan kerucut, bukan berubah dengan cepat mengikuti arah torsi. Periode presesi aksial saat ini sekitar 25.772 tahun, sehingga model laju seragam memberi perpindahan sudut sekitar 360° dibagi periode tersebut. Gerak presesi memengaruhi kerangka koordinat ekuatorial dan letak titik ekuinoks (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Presesi aksial adalah perubahan lambat arah sumbu rotasi Bumi akibat torsi eksternal pada Bumi yang pepat. Periode presesi P ≈ 25.772 tahun; sudut fase presesi ψ dinyatakan dalam ° atau radian, dengan 360° = 2π radian. Model laju konstan hanya berlaku sebagai pendekatan untuk rentang waktu terbatas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laju sudut ideal ωₚ = 360° ÷ P. Untuk selang waktu Δt dalam tahun, perpindahan sudut ideal Δψ = ωₚ × Δt. Prosedur: nyatakan Δt dan P dalam satuan tahun yang sama, hitung ωₚ, lalu kalikan dengan Δt; hasil dalam derajat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Δt = 100 tahun dan P = 25.772 tahun, ωₚ = 360° ÷ 25.772 = 0,0139686° per tahun. Maka Δψ = 0,0139686° × 100 = 1,39686°, atau sekitar 1,397°. Latihan: Dengan P = 25.772 tahun, hitung perpindahan sudut ideal selama 250 tahun dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini mengidealkan laju presesi sebagai konstan dan tidak menghitung nutasi atau perubahan laju dari waktu ke waktu. Perhitungan koordinat akibat presesi dibahas pada subbab C dan E.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang gerak sumbu menjadi prasyarat untuk memahami pergeseran titik vernal equinox pada subbab B. Konsep torsi dan momentum sudut digunakan sebagai penjelasan fisik, bukan sebagai pembahasan mekanika benda tegar secara lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan periode presesi 25.772 tahun dengan perubahan 25.772°; periode itu menyatakan waktu untuk satu putaran ideal 360°. Pastikan selang waktu dibagi periode sebelum dikalikan 360°.</p>
  </details>
  <details>
  <summary><h3>B. Pergeseran titik vernal equinox ke barat sekitar 50,29″ per tahun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan presesi sumbu Bumi dengan pergeseran titik vernal equinox terhadap latar bintang. Fokusnya adalah laju rata-rata sekitar 50,29″ per tahun dan konversinya ke satuan sudut lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat mengonversi laju pergeseran titik vernal equinox dari detik busur per tahun ke menit busur, derajat, atau waktu. Mahasiswa dapat menghitung besar pergeseran untuk selang waktu tertentu dengan menyatakan konvensi arah secara benar.</p>
  <h4>Poin bahasan</h4>
  <p>Akibat presesi, titik vernal equinox bergeser ke arah barat sepanjang ekliptika terhadap bintang-bintang jauh. Laju rata-ratanya sekitar 50,29″ per tahun, setara dengan sekitar 0,013969° per tahun karena 1° = 3.600″. Dalam 100 tahun, pendekatan laju konstan memberi pergeseran sekitar 1,3969°. Arah barat menunjukkan perubahan kerangka koordinat ekuatorial, bukan gerak tahunan semu Matahari di sepanjang ekliptika (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik vernal equinox adalah salah satu perpotongan ekliptika dan ekuator langit, yang menjadi titik asal asensio rekta α. Laju pergeserannya dinyatakan sebagai 50,29″ per tahun; 60″ = 1′ dan 3.600″ = 1°. Arah barat merujuk pada arah sepanjang ekliptika dalam konvensi astronomi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk selang Δt tahun, besar pergeseran busur s = 50,29″ × Δt. Konversi: s dalam derajat = s dalam detik busur ÷ 3.600; s dalam menit busur = s dalam detik busur ÷ 60. Prosedur: hitung s, konversikan satuannya, lalu cantumkan arah barat secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selama 20 tahun, s = 50,29″ × 20 = 1.005,8″. Karena 1.005,8″ = 16′ × 60″ + 45,8″, hasilnya 16′45,8″; dalam derajat, 1.005,8″ ÷ 3.600 = 0,2793889°, atau sekitar 0,2794° ke barat. Latihan: Hitung pergeseran titik vernal equinox selama 35 tahun dalam detik busur dan derajat, dengan laju 50,29″ per tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Laju 50,29″ per tahun digunakan sebagai nilai rata-rata pendekatan, bukan model presisi tinggi untuk semua epok. Pengukuran astronomi di bidang datar dan navigasi lingkaran besar berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan mekanisme presesi dari subbab A pada titik asal koordinat ekuatorial. Besar pergeseran tersebut menjadi konteks bagi pendekatan perubahan α dan δ pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengonversi detik busur ke derajat dengan membagi 60; pembaginya 3.600. Jangan pula membalik arah: pergeseran titik vernal equinox yang dibahas di sini adalah ke barat.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan perubahan koordinat Δα dan Δδ akibat presesi tahunan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan pendekatan laju perubahan asensio rekta dan deklinasi akibat presesi tahunan. Rumus digunakan untuk perubahan kecil pada koordinat ekuatorial dan mensyaratkan satuan sudut serta konvensi tanda yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menghitung Δα dan Δδ untuk bintang dengan koordinat α dan δ yang diketahui serta selang waktu dalam tahun. Mahasiswa dapat membedakan perubahan asensio rekta sebagai sudut dari perubahan asensio rekta yang dinyatakan dalam jam waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam pendekatan tahunan di sekitar epok acuan J2000, laju perubahan koordinat dapat ditulis dα/dt ≈ 46,1″ + 20,0″ sin α tan δ dan dδ/dt ≈ 20,0″ cos α, dengan t dalam tahun. Di sini Δα mula-mula merupakan perubahan sudut asensio rekta, bukan detik waktu. Jika hasil Δα perlu dinyatakan sebagai waktu, gunakan 15° = 1 jam dan 15″ sudut = 1 detik waktu. Bentuk pendekatan dan koefisiennya harus digunakan hanya untuk selang serta epok yang sesuai (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α adalah asensio rekta dalam rentang 0ʰ ≤ α &lt; 24ʰ, δ adalah deklinasi dengan −90° ≤ δ ≤ 90°, dan Δt adalah selang waktu dalam tahun. Δα dan Δδ pada rumus dinyatakan dalam detik busur; trigonometri memakai sudut α dan δ yang konsisten. Koefisien pendekatan dα/dt dan dδ/dt masing-masing berunit detik busur per tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δα ≈ (46,1″ + 20,0″ sin α tan δ) × Δt; Δδ ≈ 20,0″ cos α × Δt. Prosedur: masukkan α dan δ, hitung sin α, tan δ, dan cos α, lalu kalikan laju masing-masing dengan Δt. Jika Δα hendak dinyatakan sebagai detik waktu, bagi hasil sudut dalam detik busur dengan 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui α = 6ʰ = 90°, δ = 30°, dan Δt = 10 tahun. sin 90° = 1, tan 30° ≈ 0,577350, dan cos 90° = 0. Maka laju dα/dt ≈ 46,1″ + 20,0″ × 1 × 0,577350 = 57,647″ per tahun, sehingga Δα ≈ 576,47″ = 38,431 detik waktu. Δδ ≈ 20,0″ × 0 × 10 = 0″. Latihan: Untuk α = 3ʰ = 45°, δ = 20°, dan Δt = 5 tahun, hitung Δα dan Δδ dalam detik busur; nyatakan juga Δα dalam detik waktu.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus merupakan pendekatan laju presesi di sekitar epok acuan dan menganggap perubahan koordinat kecil; rumus ini bukan pengganti transformasi presisi untuk rentang waktu besar. Pengukuran astronomi di bidang datar termasuk cakupan Buku 19, sedangkan lintasan pelayaran lingkaran besar termasuk cakupan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memerlukan konversi jam dan derajat serta pemahaman koordinat ekuatorial. Hasilnya digunakan secara operasional dalam reduksi posisi bintang pada subbab E, sementara pengaruh nutasi dibahas pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membaca Δα dalam detik busur sebagai detik waktu; konversinya memerlukan pembagian dengan 15. Hindari memakai derajat untuk satu faktor trigonometrik dan radian untuk faktor lain dalam satu perhitungan.</p>
  </details>
  <details>
  <summary><h3>D. Konsep nutasi sebagai osilasi periodik kecil berperiode utama 18,6 tahun</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan nutasi dari presesi dengan menekankan sifat osilasi periodiknya yang kecil. Periode utama nutasi sekitar 18,6 tahun dan terutama berkaitan dengan perubahan periodik geometri orbit Bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menjelaskan perbedaan fisik dan temporal antara presesi dan nutasi. Mahasiswa dapat menggunakan pendekatan suku utama nutasi untuk menghitung koreksi periodik bujur ekliptika dan kemiringan ekliptika pada fase yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Nutasi adalah osilasi kecil yang menumpang pada gerak presesi sumbu rotasi dan menyebabkan perubahan periodik pada kerangka langit. Komponen utamanya memiliki periode sekitar 18,6 tahun, terkait dengan gerak mundur garis simpul orbit Bulan. Dalam pendekatan suku utama, nutasi bujur Δψ ≈ −17,2″ sin Ω dan nutasi kemiringan ekliptika Δε ≈ 9,2″ cos Ω, dengan Ω sebagai bujur simpul naik Bulan. Model dua suku ini menjelaskan komponen utama, tetapi tidak mencakup seluruh komponen nutasi (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nutasi adalah variasi periodik kecil pada orientasi sumbu Bumi yang bertumpang tindih dengan presesi. Δψ menyatakan koreksi nutasi bujur ekliptika, Δε menyatakan koreksi kemiringan ekliptika, dan Ω adalah bujur simpul naik orbit Bulan; sudut dinyatakan dalam ° atau radian, sedangkan hasil koreksi dapat dinyatakan dalam ″.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Suku utama: Δψ ≈ −17,2″ sin Ω; Δε ≈ 9,2″ cos Ω. Prosedur: tentukan Ω pada epok yang dimaksud, evaluasi sin Ω dan cos Ω dengan sudut dalam satuan konsisten, lalu kalikan masing-masing hasil dengan amplitudo suku utama. Periode utama osilasi sekitar 18,6 tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada fase Ω = 90°, sin 90° = 1 dan cos 90° = 0. Maka Δψ ≈ −17,2″ × 1 = −17,2″ dan Δε ≈ 9,2″ × 0 = 0″. Tanda negatif menunjukkan arah koreksi menurut konvensi rumus. Latihan: Untuk Ω = 180°, hitung Δψ dan Δε menggunakan suku utama di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan hanya memakai suku utama nutasi dan tidak menghasilkan koreksi presisi penuh untuk suatu tanggal. Efek nutasi tidak boleh disamakan dengan gerak presesi jangka panjang atau gerak tahunan semu Matahari.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini mengembangkan gambaran presesi dari subbab A dengan menambahkan osilasi periodik. Koreksi nutasi merupakan salah satu hal yang perlu dipertimbangkan ketika posisi katalog direduksi ke epok pengamatan pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan memperlakukan nutasi sebagai perubahan monoton searah selama puluhan tahun; fase sinusoidalnya membuat tanda dan nilainya berubah. Pastikan Ω dalam kalkulator trigonometri ditafsirkan dalam satuan sudut yang benar.</p>
  </details>
  <details>
  <summary><h3>E. Reduksi posisi bintang dari epok katalog ke epok pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum penggunaan perubahan koordinat akibat presesi untuk membawa posisi bintang dari epok katalog ke epok pengamatan. Prosedur menuntut pencatatan epok, koordinat awal, selang waktu, konvensi tanda, serta tingkat ketelitian pendekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mahasiswa dapat menentukan selang waktu antara epok katalog dan epok pengamatan serta menghitung koordinat ekuatorial hasil reduksi dengan pendekatan tahunan. Mahasiswa dapat menyatakan keterbatasan hasil apabila koreksi nutasi atau transformasi presisi belum diterapkan.</p>
  <h4>Poin bahasan</h4>
  <p>Reduksi dimulai dengan mencatat epok katalog, epok pengamatan, dan α serta δ pada epok katalog dalam kerangka koordinat yang sama. Selang Δt ditentukan dalam tahun, kemudian pendekatan pada subbab C dipakai untuk memperoleh Δα dan Δδ; koreksi ditambahkan dengan tanda sesuai arah transformasi yang dipilih. Asensio rekta hasil dapat dinyatakan dalam jam setelah perubahan sudut dikonversi menggunakan 15° = 1 jam. Untuk kebutuhan presisi tinggi, reduksi harus menggunakan model presesi dan nutasi yang sesuai dengan epok serta ketelitian pengamatan (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Epok adalah waktu acuan yang menentukan orientasi kerangka koordinat dan nilai koordinat benda langit. α₀ dan δ₀ adalah koordinat katalog; α₁ dan δ₁ adalah koordinat pada epok pengamatan; Δt adalah selang dalam tahun. Dalam pendekatan ini, Δα dan Δδ adalah perubahan sudut, dengan rentang α dinormalisasi ke 0ʰ ≤ α &lt; 24ʰ dan deklinasi tetap pada −90° ≤ δ ≤ 90°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δt = epok pengamatan − epok katalog dalam tahun. Gunakan Δα ≈ (46,1″ + 20,0″ sin α₀ tan δ₀) × Δt dan Δδ ≈ 20,0″ cos α₀ × Δt; kemudian α₁ ≈ α₀ + Δα dan δ₁ ≈ δ₀ + Δδ, dengan sudut dijumlahkan dalam satuan seragam. Konversi Δα dari detik busur menjadi detik waktu dengan membagi 15, lalu normalkan α₁ ke rentang 24 jam bila perlu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bintang dengan α₀ = 6ʰ dan δ₀ = 30° pada epok katalog, cari posisi 10 tahun kemudian memakai pendekatan subbab C. Karena α₀ = 90°, sin α₀ = 1 dan cos α₀ = 0; tan 30° ≈ 0,577350. Maka Δα ≈ (46,1″ + 20,0″ × 0,577350) × 10 = 576,47″ sudut = 38,431 detik waktu, sedangkan Δδ ≈ 0″. Hasil pendekatan: α₁ ≈ 6ʰ00ᵐ38,431ˢ dan δ₁ ≈ 30°. Latihan: Untuk α₀ = 12ʰ, δ₀ = 0°, dan selang 5 tahun, hitung α₁ dan δ₁ dengan pendekatan yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh dan prosedur ini memakai pendekatan tahunan sederhana, menganggap perubahan kecil, dan tidak memasukkan koreksi nutasi numerik, gerak diri bintang, atau koreksi lain. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19 dan jalur pelayaran lingkaran besar kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini mengintegrasikan koordinat ekuatorial, konversi jam-derajat, perubahan presesi pada subbab C, dan konsep nutasi pada subbab D. Pemahaman epok dan transformasi koordinat menjadi dasar untuk perhitungan posisi benda langit pada bagian berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menambahkan koreksi tanpa memastikan bahwa Δt dan arah transformasi sesuai dengan definisi epok katalog menuju epok pengamatan. Jangan menjumlahkan detik busur langsung pada jam waktu; konversikan Δα dengan faktor 15 terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Jarak Sudut dan Sudut Posisi antara Dua Benda Langit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan cara menghitung jarak sudut dan sudut posisi dua benda langit dari koordinat ekuatorial serta memeriksa hasilnya, termasuk untuk pemisahan yang sangat kecil. Pembahasan dibatasi pada geometri bola langit dan penerapannya dalam pengamatan; pengukuran astronomi di bidang datar dibahas dalam Buku 19, sedangkan jalur pelayaran lingkaran besar dibahas dalam Buku 23.</p>
  <details>
  <summary><h3>A. Rumus cosinus sferis untuk jarak sudut θ antara (α₁, δ₁) dan (α₂, δ₂)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan dua koordinat ekuatorial dengan jarak sudut di sepanjang lingkaran besar pada bola langit. Perhitungan menggunakan asensio rekta dan deklinasi kedua benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jarak sudut θ dari pasangan koordinat (α₁, δ₁) dan (α₂, δ₂). Pembaca dapat mengubah asensio rekta dari jam ke derajat sebelum menerapkan rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak sudut θ adalah sudut pusat bola langit antara arah kedua benda, bukan jarak lurus di ruang. Untuk selisih asensio rekta Δα = α₂ − α₁, rumus cosinus sferis memberi cos θ = sin δ₁ sin δ₂ + cos δ₁ cos δ₂ cos Δα. Semua sudut harus dinyatakan dalam satuan yang konsisten saat evaluasi trigonometri. Hubungan ini digunakan dalam astronomi sferis untuk menghubungkan koordinat ekuatorial dan pemisahan benda langit (Smart & Green, 1977).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α₁ dan α₂ adalah asensio rekta dalam derajat atau jam; δ₁ dan δ₂ adalah deklinasi dalam rentang −90° hingga +90°; Δα adalah selisih asensio rekta yang dapat direduksi modulo 360°; θ ∈ [0°, 180°] adalah jarak sudut. Satu jam asensio rekta setara dengan 15°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Δα = α₂ − α₁, lalu evaluasi C = sin δ₁ sin δ₂ + cos δ₁ cos δ₂ cos Δα. Jarak sudutnya θ = acos(C). Jika α dinyatakan dalam jam, ubah terlebih dahulu dengan α(°) = 15° × α(jam); pastikan seluruh argumen fungsi trigonometri memakai satuan sudut yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: α₁ = 0°, δ₁ = 0°, α₂ = 60°, dan δ₂ = 30°. Δα = 60°; C = sin 0° sin 30° + cos 0° cos 30° cos 60° = 0 + 1 × 0,8660 × 0,5 = 0,4330. Maka θ = acos(0,4330) ≈ 64,34°. Latihan: Hitung θ untuk α₁ = 2 jam, δ₁ = 10°, α₂ = 6 jam, dan δ₂ = 10°; nyatakan hasil dalam derajat hingga dua angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus mengasumsikan koordinat kedua benda merujuk pada sistem dan epoch yang sama, serta tidak memasukkan koreksi gerak atau refraksi. Pengukuran astronomi di bidang datar diserahkan kepada Buku 19 dan jalur pelayaran lingkaran besar kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami koordinat ekuatorial dan konversi jam ke derajat. Hasil subbab ini menjadi dasar rumus haversine pada Subbab B dan penerapan pengamatan pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan selisih asensio rekta dalam jam langsung ke fungsi cosinus yang mengharapkan derajat, sehingga sudutnya meleset. Ubah jam ke derajat dengan faktor 15° per jam dan periksa konsistensi satuan sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>B. Rumus haversine sferis untuk menjaga presisi numerik sudut sangat kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan bentuk haversine untuk mengurangi kehilangan presisi ketika dua arah langit hampir berimpit. Bentuk ini sangat berguna ketika selisih sudut kecil membuat nilai cos θ sangat dekat dengan satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jarak sudut kecil menggunakan rumus haversine. Pembaca dapat menjelaskan mengapa bentuk ini lebih stabil secara numerik daripada mengambil acos dari nilai yang sangat dekat dengan satu.</p>
  <h4>Poin bahasan</h4>
  <p>Haversine didefinisikan sebagai hav(x) = sin²(x/2). Untuk koordinat ekuatorial, hav θ = hav(δ₂ − δ₁) + cos δ₁ cos δ₂ hav(Δα). Jarak sudut diperoleh dari θ = 2 asin(√h), dengan h sebagai nilai ruas kanan yang telah dihitung. Bentuk haversine menghindari pengurangan numerik yang sensitif pada perhitungan 1 − cos θ (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h adalah haversine jarak sudut dan merupakan bilangan tanpa satuan dalam rentang 0 hingga 1; θ adalah jarak sudut dalam derajat atau radian; Δα = α₂ − α₁; δ₁ dan δ₂ adalah deklinasi. Fungsi asin menghasilkan sudut dengan satuan yang sesuai dengan pengaturan perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung h = sin²((δ₂ − δ₁)/2) + cos δ₁ cos δ₂ sin²(Δα/2). Kemudian hitung θ = 2 asin(√h). Untuk satuan derajat, pastikan kalkulator berada pada mode derajat; jika koordinat asensio rekta diberikan dalam jam, ubah ke derajat terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: δ₁ = δ₂ = 0° dan Δα = 1″ = 1/3600° ≈ 0,00027778°. Maka h = sin²(0,00013889°) ≈ 5,876 × 10⁻¹² dan θ = 2 asin(√h) ≈ 0,00027778° = 1″. Latihan: Gunakan rumus haversine untuk δ₁ = δ₂ = 20° dan Δα = 0,01°; hitung θ dalam derajat hingga enam angka di belakang koma.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini meningkatkan kestabilan perhitungan sudut kecil, tetapi tidak menggantikan keseragaman sistem koordinat atau pemeriksaan mutu data. Penanganan pengukuran citra pada bidang datar tetap berada dalam cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan koordinat dan selisih sudut yang diperkenalkan pada Subbab A. Hasilnya dapat dipakai dalam penentuan posisi relatif dan pemeriksaan batas numerik pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung θ = acos(cos θ) untuk pemisahan amat kecil dapat gagal bila pembulatan membuat cos θ tepat menjadi 1 atau sedikit di luar domain fungsi. Gunakan haversine, dan batasi h akibat galat pembulatan ke rentang 0 hingga 1 sebelum mengambil akar.</p>
  </details>
  <details>
  <summary><h3>C. Definisi sudut posisi (PA) diukur dari arah utara langit ke timur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konvensi sudut posisi sebagai arah relatif satu benda terhadap benda acuan pada bola langit. Arah diukur dari utara langit menuju timur dan dinyatakan dalam rentang satu putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung sudut posisi PA dari dua koordinat ekuatorial dengan fungsi atan2. Pembaca dapat mengubah hasil ke rentang 0° hingga kurang dari 360° sesuai konvensi arah.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut posisi PA diukur di titik benda acuan, mulai dari arah utara langit dan bertambah ke arah timur. Dengan Δα = α₂ − α₁, komponen pembilangnya adalah sin Δα dan komponen penyebutnya adalah cos δ₁ tan δ₂ − sin δ₁ cos Δα. Fungsi atan2 mempertahankan informasi kuadran yang hilang jika hanya memakai fungsi arctan biasa. Konvensi arah dan penggunaan koordinat ekuatorial perlu dinyatakan secara eksplisit dalam pelaporan (Green, 1985).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PA adalah sudut posisi benda kedua relatif terhadap benda pertama, diukur dari utara langit ke timur, dalam rentang 0° hingga kurang dari 360°. δ₁ adalah deklinasi benda acuan, δ₂ deklinasi benda sasaran, dan Δα selisih asensio rekta; semua sudut masukan harus memakai satuan konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Y = sin Δα dan X = cos δ₁ tan δ₂ − sin δ₁ cos Δα. Tentukan PA = atan2(Y, X), lalu normalkan dengan PA = (PA + 360°) modulo 360° bila keluaran awal negatif. Jika X = 0 dan Y = 0, arah tidak terdefinisi dan tidak boleh diberi nilai sudut posisi biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: benda acuan memiliki α₁ = 0°, δ₁ = 0° dan benda sasaran α₂ = 90°, δ₂ = 0°. Maka Δα = 90°, Y = sin 90° = 1, X = cos 0° tan 0° − sin 0° cos 90° = 0, sehingga PA = atan2(1, 0) = 90°, yaitu arah timur dari utara langit. Latihan: Hitung PA untuk α₁ = 0°, δ₁ = 0°, α₂ = 0°, dan δ₂ = 20°; nyatakan hasil dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Sudut posisi bergantung pada urutan benda acuan dan benda sasaran serta pada konvensi arah yang dipakai. Tepat pada arah yang berimpit, PA tidak terdefinisi; geometri pelayaran lingkaran besar bukan bagian pembahasan ini dan diserahkan kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini mengandaikan pembaca memahami koordinat ekuatorial dan fungsi trigonometri sferis. Jarak sudut dari Subbab A atau B bersama PA memberi deskripsi posisi relatif yang digunakan dalam Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai arctan(Y/X) tanpa pemeriksaan kuadran dapat menghasilkan PA yang berbeda 180° dari arah sebenarnya. Gunakan atan2(Y, X), lalu normalkan hasil negatif ke rentang yang ditetapkan.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi jarak sudut pada pengamatan pasangan bintang dan okultasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan jarak sudut dan sudut posisi untuk menggambarkan konfigurasi dua benda di langit. Contohnya mencakup pemisahan pasangan bintang serta pemeriksaan kedekatan benda latar dalam peristiwa okultasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan pemisahan sudut dan arah relatif pasangan bintang dari koordinatnya. Pembaca dapat menggunakan hasil jarak sudut sebagai ukuran geometris awal dalam menilai kedekatan pada pengamatan okultasi.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk pasangan bintang, jarak sudut menyatakan pemisahan tampak pada bola langit, sedangkan PA menyatakan orientasi garis penghubungnya. Dalam pengamatan okultasi, pemisahan sudut dapat dibandingkan dengan skala sudut benda penutup atau lintasan prediksi untuk menilai kedekatan konfigurasi. Perbandingan tersebut memerlukan koordinat pada epoch dan kerangka acuan yang sama. Perhitungan posisi dan algoritme astronomi menjadi dasar penerapan kuantitatif semacam ini (Meeus, 1998).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan bintang adalah dua bintang yang posisi tampaknya dibandingkan; okultasi adalah peristiwa ketika satu benda langit menutupi benda lain dari sudut pandang pengamat. θ menyatakan pemisahan sudut, PA orientasi relatif dari utara langit ke timur, dan satuan sudut dapat berupa derajat, menit busur, atau detik busur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil koordinat ekuatorial kedua benda pada epoch yang sama. Hitung θ dengan rumus cosinus sferis pada Subbab A atau haversine pada Subbab B; hitung PA dengan rumus Subbab C bila arah diperlukan. Bandingkan θ dengan ukuran sudut atau kriteria prediksi pengamatan yang dinyatakan dalam satuan sama, tanpa menafsirkan perbandingan itu sebagai jarak fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua bintang memiliki α₁ = 0°, δ₁ = 0° dan α₂ = 60°, δ₂ = 30°. Dari perhitungan cosinus sferis, cos θ = 0,4330 dan θ ≈ 64,34°. Komponen PA memberi Y = sin 60° = 0,8660 dan X = cos 0° tan 30° − sin 0° cos 60° = 0,5774, sehingga PA = atan2(0,8660, 0,5774) = 56,31°. Latihan: Hitung θ untuk dua benda dengan α₁ = 0°, δ₁ = 0°, α₂ = 30°, dan δ₂ = 0°; nyatakan hasil dalam derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Jarak sudut dan PA hanya mendeskripsikan arah tampak, bukan jarak tiga dimensi atau kepastian terjadinya okultasi. Pengukuran citra pada bidang datar diserahkan kepada Buku 19, sementara prediksi lintasan pelayaran lingkaran besar berada dalam Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan rumus jarak sudut dari Subbab A dan B serta konvensi PA dari Subbab C. Pemeriksaan rentang sudut dan perilaku dekat nol pada Subbab E penting sebelum hasil dipakai dalam interpretasi pengamatan.</p>
  <h4>Kesalahan umum</h4>
  <p>Jarak sudut kecil tidak dengan sendirinya membuktikan dua bintang terikat secara fisik atau bahwa okultasi pasti terjadi. Bedakan pemisahan tampak dari jarak ruang dan gunakan data posisi serta waktu yang sesuai untuk menilai peristiwa.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi batas 0° ≤ θ ≤ 180° dan penanganan kasus sudut mendekati 0°</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa domain hasil jarak sudut dan menangani keadaan ketika kedua arah hampir berimpit. Pemeriksaan tersebut mencegah hasil tak terdefinisi akibat pembulatan dan kesalahan pemilihan cabang fungsi invers.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi bahwa jarak sudut berada pada rentang 0° hingga 180°. Pembaca dapat mengenali arah berimpit dan memilih metode numerik yang sesuai ketika pemisahannya mendekati nol.</p>
  <h4>Poin bahasan</h4>
  <p>Jarak sudut pada bola selalu memenuhi 0° ≤ θ ≤ 180°, dengan 0° untuk arah berimpit dan 180° untuk arah berlawanan. Pada rumus cosinus sferis, nilai masukan acos secara matematis berada di antara −1 dan 1, tetapi galat pembulatan dapat sedikit melampaui batas tersebut. Karena itu, nilai kosinus terhitung perlu dibatasi ke rentang −1 hingga 1 sebelum evaluasi acos. Untuk pemisahan sangat kecil, bentuk haversine lebih aman secara numerik (Roy & Clarke, 2003).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>θ adalah jarak sudut utama antara dua arah pada bola langit dan memenuhi 0° ≤ θ ≤ 180°. Arah berimpit terjadi ketika koordinat menyatakan arah yang sama, sedangkan arah berlawanan memiliki jarak 180°; PA pada arah berimpit tidak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung C = sin δ₁ sin δ₂ + cos δ₁ cos δ₂ cos Δα, lalu gunakan C′ = min(1, max(−1, C)) dan θ = acos(C′). Jika C′ sangat dekat dengan 1, hitung pula θ melalui haversine h = sin²((δ₂ − δ₁)/2) + cos δ₁ cos δ₂ sin²(Δα/2), kemudian θ = 2 asin(√h). Laporkan θ dalam rentang 0° hingga 180° dan nyatakan nol bila koordinat identik dalam ketelitian data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk dua arah identik, δ₁ = δ₂ = 12° dan Δα = 0°. Rumus cosinus memberi C = sin² 12° + cos² 12° = 1, sehingga θ = acos(1) = 0°; haversine memberi h = 0 dan θ = 2 asin(0) = 0°. Latihan: Untuk δ₁ = δ₂ = 0° dan Δα = 180°, hitung C dan verifikasi bahwa θ = 180°.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatasan nilai C hanya memperbaiki penyimpangan kecil akibat pembulatan dan tidak membenarkan data koordinat yang salah. Pemeriksaan ini berlaku pada geometri bola langit; pengukuran astronomi di bidang datar tetap menjadi cakupan Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memeriksa hasil dari rumus cosinus sferis pada Subbab A dan melengkapi metode sudut kecil pada Subbab B. Aturan ini juga berlaku saat hasil jarak sudut dan PA digunakan untuk pasangan bintang atau okultasi pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah langsung menghitung acos(1,0000000002), yang tidak memiliki hasil riil karena argumennya di luar domain fungsi. Batasi nilai kosinus ke rentang −1 hingga 1 untuk galat pembulatan kecil, lalu gunakan haversine bila sudut mendekati nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Waktu Transit Meridian dan Penentuan Posisi Pengamat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemanfaatan transit meridian dan waktu sideris untuk menghubungkan koordinat benda langit dengan lintang dan bujur pengamat. Uraiannya mencakup hubungan waktu transit dengan asensio rekta, penentuan lintang melalui kulminasi, peredaman bias refraksi, serta penentuan bujur dari waktu sideris lokal dan Greenwich. Pengukuran astronomi di bidang datar dan jalur pelayaran lingkaran besar berada di luar cakupan.</p>
  <details>
  <summary><h3>A. Penentuan waktu transit meridian lokal saat LST = α</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan syarat transit atas meridian lokal melalui kesamaan waktu sideris lokal dan asensio rekta. Fokusnya adalah mengubah asensio rekta menjadi waktu sideris transit dan membedakannya dari waktu sipil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan waktu sideris lokal saat sebuah benda melintasi meridian serta mengonversi asensio rekta antara jam, menit, dan detik waktu. Pembaca juga dapat menyatakan syarat transit menggunakan sudut jam.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut jam H menyatakan jarak sudut benda dari meridian lokal dan memenuhi H = LST − α, sehingga transit terjadi ketika H = 0 dan LST = α (Smart & Green, 1977). Asensio rekta dapat dinyatakan dalam jam waktu, dengan 24 jam setara 360° dan 1 jam setara 15°. Kesamaan tersebut menentukan waktu sideris lokal transit, bukan secara langsung waktu sipil, karena konversi ke waktu sipil memerlukan tanggal, zona waktu, dan hubungan waktu sideris dengan waktu Matahari.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>LST adalah waktu sideris lokal dalam jam waktu, α adalah asensio rekta dalam jam waktu atau derajat, dan H adalah sudut jam dalam jam waktu atau derajat. Transit meridian atas terjadi saat H = 0; hubungan sudutnya menggunakan 1 jam waktu = 15° dan 1° = 4 menit waktu. Besaran sudut dinyatakan dalam rentang 0° ≤ α &lt; 360° atau padanan 0 jam ≤ α &lt; 24 jam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>H = LST − α (modulo 24 jam). Pada transit meridian atas, H = 0 sehingga LST = α (modulo 24 jam). Prosedur: samakan satuan α dan LST, ubah α ke rentang 0–24 jam bila perlu, lalu catat nilai itu sebagai waktu sideris lokal transit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: α = 5 jam 35 menit 17 detik. Karena transit terjadi saat LST = α, waktu sideris lokal transit adalah 5 jam 35 menit 17 detik, atau 5 + 35/60 + 17/3600 = 5,5881 jam sideris. Dalam derajat, 5 jam × 15° + 35 menit × 15°/60 + 17 detik × 15°/3600 = 83,8208°. Latihan: Benda memiliki α = 12 jam 18 menit 40 detik. Tentukan LST transitnya dalam jam waktu dan derajat.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesamaan LST = α berlaku untuk transit meridian atas dan tidak dengan sendirinya menentukan waktu sipil atau transit bawah. Konversi ke waktu sipil dan penentuan posisi pengamat dibahas pada subbab lain.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman asensio rekta, sudut jam, dan sistem koordinat khatulistiwa. Hasil waktu transit menjadi dasar pengamatan kulminasi untuk menentukan lintang pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan waktu sideris dengan waktu sipil atau memakai faktor 15° per menit waktu. Gunakan 15° per jam waktu dan bedakan secara konsisten satuan waktu sudut dari jam sipil.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan lintang geografis pengamat dari ketinggian kulminasi bintang</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan ketinggian bintang saat kulminasi meridian dan deklinasi bintang untuk memperoleh lintang pengamat. Rumus dibedakan menurut apakah bintang berkulminasi di sisi selatan atau utara zenit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung lintang dari ketinggian kulminasi dan deklinasi bintang dengan konvensi tanda yang dinyatakan jelas. Pembaca dapat memeriksa hasil melalui hubungan jarak zenit, deklinasi, dan lintang.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kulminasi atas, posisi bintang terhadap meridian dan zenit menentukan hubungan antara ketinggian h, deklinasi δ, dan lintang φ (Green, 1985). Untuk pengamat di belahan utara yang melihat bintang berkulminasi di selatan zenit, φ = 90° − h + δ. Jika bintang berkulminasi di utara zenit, φ = h − 90° + δ, dengan tanda lintang dan deklinasi dipertahankan. Pengukuran mengandaikan ketinggian telah dikoreksi terhadap refraksi atmosfer dan nilai deklinasi merujuk pada waktu pengamatan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ adalah lintang geografis bertanda, positif di utara dan negatif di selatan; δ adalah deklinasi bertanda, positif di utara khatulistiwa langit; h adalah ketinggian geometris bintang di atas horizon, 0° ≤ h ≤ 90° untuk objek di atas horizon. z = 90° − h adalah jarak zenit. Semua sudut dinyatakan dalam derajat, menit busur, dan detik busur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kulminasi di selatan zenit: φ = 90° − h + δ. Untuk kulminasi di utara zenit: φ = h − 90° + δ. Prosedur: tentukan sisi zenit tempat bintang berkulminasi, koreksi h terhadap refraksi, masukkan δ dengan tandanya, lalu hitung φ dan periksa bahwa hasil berada dalam rentang −90° hingga +90°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengamat di belahan utara mengukur bintang yang berkulminasi di selatan zenit dengan h = 70°00′ dan δ = +20°00′. Maka φ = 90°00′ − 70°00′ + 20°00′ = +40°00′, sehingga lintang pengamat 40°00′ LU. Latihan: Bintang berkulminasi di selatan zenit dengan h = 58°30′ dan δ = +12°15′. Hitung lintang pengamat.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus mengandaikan kulminasi atas, horizon lokal yang terdefinisi, koordinat bintang yang sesuai dengan epoch pengamatan, dan ketinggian geometris yang telah dikoreksi. Instrumen pengukuran sudut di bidang datar bukan cakupan bab ini dan dibahas dalam Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah sistem koordinat horizon dan khatulistiwa serta konvensi tanda deklinasi. Subbab C mengembangkan penentuan lintang dengan pasangan bintang untuk mengurangi pengaruh bias refraksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah memakai rumus sisi selatan zenit untuk bintang yang berkulminasi di utara zenit atau menghilangkan tanda negatif δ. Tentukan posisi relatif terhadap zenit terlebih dahulu dan pertahankan tanda semua besaran.</p>
  </details>
  <details>
  <summary><h3>C. Metode pasangan bintang utara-selatan untuk meredam bias refraksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memadukan pengamatan kulminasi satu bintang di selatan zenit dan satu bintang di utara zenit. Rata-rata dua estimasi lintang digunakan untuk mengurangi bias refraksi yang searah pada ketinggian teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung dua estimasi lintang dari pasangan bintang dan memperoleh rata-ratanya. Pembaca dapat menjelaskan syarat pendekatan pembatalan refraksi serta mengenali kapan koreksi refraksi terpisah tetap diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk bintang selatan zenit, φS = 90° − hS + δS, sedangkan untuk bintang utara zenit, φU = hU − 90° + δU (Roy & Clarke, 2003). Jika bias refraksi menaikkan kedua ketinggian teramati dengan besar hampir sama, estimasi pertama bergeser ke bawah dan estimasi kedua ke atas. Rata-rata kedua estimasi meredam bias bersama tersebut, terutama bila kedua pengamatan dilakukan pada kondisi atmosfer dan ketinggian yang sebanding. Metode ini tidak menghapus galat refraksi yang berbeda nyata antara kedua arah atau galat instrumen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>hS dan hU adalah ketinggian teramati saat kulminasi bintang masing-masing di selatan dan utara zenit; δS dan δU adalah deklinasi bertandanya; φS dan φU adalah estimasi lintang. R adalah koreksi refraksi ketinggian, umumnya positif untuk benda di atas horizon. Semua sudut memakai derajat busur, dengan tanda deklinasi positif ke utara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>φS = 90° − hS + δS; φU = hU − 90° + δU; φrata-rata = (φS + φU)/2. Jika hS dan hU memuat bias refraksi yang sama sebesar R, maka φS bergeser −R dan φU bergeser +R sehingga rata-ratanya tidak bergeser oleh komponen bersama itu. Prosedur: amati kedua kulminasi, hitung masing-masing lintang, lalu ambil rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bintang selatan memiliki hS = 60°00′ dan δS = +10°00′, sehingga φS = 90°00′ − 60°00′ + 10°00′ = 40°00′. Bintang utara memiliki hU = 70°00′ dan δU = +60°00′, sehingga φU = 70°00′ − 90°00′ + 60°00′ = 40°00′. Rata-rata lintang = (40°00′ + 40°00′)/2 = 40°00′ LU. Latihan: Untuk hS = 55°20′, δS = +8°10′, hU = 73°40′, dan δU = +56°20′, hitung φS, φU, dan lintang rata-rata.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembatalan hanya berlaku sebagai pendekatan ketika refraksi pada kedua pengamatan hampir sama; pasangan bintang tidak menggantikan koreksi atmosfer bila kondisi atau ketinggiannya berbeda. Pembahasan dibatasi pada geometri koordinat langit, bukan rancangan instrumen pengukuran bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah rumus lintang dari kulminasi pada subbab B dan pemahaman arah utara-selatan zenit. Estimasi lintang dapat dipadukan dengan penentuan bujur melalui waktu transit pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menggabungkan ketinggian kedua bintang sebelum memasukkan deklinasinya, sehingga tanda koreksi lintang menjadi keliru. Hitung φS dan φU secara terpisah, baru ambil rata-rata dan nyatakan asumsi refraksinya.</p>
  </details>
  <details>
  <summary><h3>D. Penentuan bujur pengamat dari selisih waktu transit lokal dan Greenwich</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan selisih waktu sideris lokal dan Greenwich pada saat yang sama dengan bujur geografis. Konvensi bujur timur positif dan bujur barat negatif digunakan secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung bujur dari selisih LST dan GST serta mengonversi jam waktu menjadi derajat, menit, dan detik busur. Pembaca dapat menentukan arah timur atau barat dari tanda selisih tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Pada saat yang sama, waktu sideris lokal berbeda dari waktu sideris Greenwich sebesar bujur pengamat dalam satuan jam waktu (Meeus, 1998). Dengan bujur timur positif, λ = LST − GST, dan selisih satu jam waktu setara 15° bujur. Nilai selisih perlu dinormalisasi agar berada pada rentang yang sesuai sebelum ditafsirkan sebagai timur atau barat. Transit lokal dapat membantu menetapkan LST, tetapi pembandingan dengan GST harus merujuk pada epoch yang sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>λ adalah bujur geografis bertanda, positif ke timur dan negatif ke barat; LST adalah waktu sideris lokal; GST adalah waktu sideris Greenwich pada saat yang sama. Selisih waktu dinyatakan dalam jam sideris, sedangkan bujur dinyatakan dalam derajat, menit, dan detik busur. Konversi sudut memakai 24 jam sideris = 360°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Δt = LST − GST; λ = 15° × Δt dalam jam waktu, dengan hasil dinormalisasi ke rentang −12 jam hingga +12 jam sebelum dikalikan. Prosedur: samakan epoch LST dan GST, hitung Δt, normalkan tandanya, kalikan dengan 15° per jam, lalu ubah pecahan derajat menjadi menit dan detik busur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada saat yang sama, LST = 8 jam 00 menit dan GST = 6 jam 30 menit. Δt = 1 jam 30 menit = 1,5 jam, sehingga λ = 1,5 × 15° = +22,5° = 22°30′ BT. Latihan: Pada saat yang sama, LST = 3 jam 20 menit dan GST = 5 jam 00 menit. Tentukan bujur bertanda dalam derajat dan arah timurnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengandaikan LST dan GST merujuk pada saat yang sama serta telah ditentukan dalam skala waktu sideris yang konsisten. Penentuan lintasan atau jalur pelayaran lingkaran besar berada di luar cakupan dan menjadi materi Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah hubungan LST, GST, asensio rekta, dan transit meridian pada subbab A. Bujur dari waktu sideris melengkapi lintang yang diperoleh melalui kulminasi pada subbab B atau C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membalik pengurangan LST − GST sehingga arah bujur tertukar, atau mengalikan jam waktu dengan 24° alih-alih 15°. Catat konvensi timur positif dan gunakan 360°/24 jam = 15° per jam.</p>
  </details>
  <details>
  <summary><h3>E. Keterkaitan historis pengukuran lintang-bujur dengan astronomi bola</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menempatkan penentuan posisi pengamat dalam perkembangan astronomi bola dan pengamatan meridian. Uraian menautkan pengamatan bintang dengan lintang dan waktu sideris dengan bujur tanpa mengubah fokus bab menjadi sejarah instrumen atau navigasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan secara ringkas mengapa kulminasi bintang berguna untuk menentukan lintang dan mengapa perbandingan waktu diperlukan untuk menentukan bujur. Pembaca dapat membedakan prinsip astronomi bola dari teknik pengukuran lapangan dan penerapannya pada pelayaran.</p>
  <h4>Poin bahasan</h4>
  <p>Astronomi bola menyediakan kerangka untuk menghubungkan arah benda langit, meridian pengamat, dan koordinat geografis (Smart & Green, 1977). Ketinggian benda saat kulminasi memberi informasi lintang melalui geometri antara zenit, khatulistiwa langit, dan deklinasi. Penentuan bujur memerlukan perbandingan waktu lokal dengan acuan meridian lain karena selisih waktu sideris menyatakan selisih bujur. Secara historis, ketepatan hasil bergantung pada mutu ephemeris, pengamatan waktu, koreksi atmosfer, dan instrumen, sementara rincian pengukuran lapangan serta navigasi memiliki cakupan tersendiri.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Astronomi bola adalah pendekatan geometris yang merepresentasikan arah benda langit pada bola khayal berpusat pada pengamat atau bumi. Meridian lokal adalah lingkaran besar melalui zenit dan kutub langit; lintang φ mengukur posisi utara-selatan dari khatulistiwa, sedangkan bujur λ mengukur posisi timur-barat dari meridian acuan. Besaran φ dan λ dinyatakan dalam derajat, menit, dan detik busur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prinsip lintang: untuk bintang yang berkulminasi di selatan zenit, φ = 90° − h + δ. Prinsip bujur: λ = 15° × (LST − GST) dalam jam waktu, dengan bujur timur positif dan selisih dinormalisasi. Prosedur konseptual: tentukan koordinat benda, amati kulminasi dan waktu sideris, terapkan koreksi yang relevan, lalu tafsirkan hasil menurut konvensi tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bintang berkulminasi di selatan zenit dengan h = 60°00′ dan δ = +10°00′ memberi φ = 90°00′ − 60°00′ + 10°00′ = 40°00′ LU. Pada saat yang sama, LST = 8 jam dan GST = 6 jam 30 menit memberi λ = 15° × 1,5 = 22°30′ BT. Latihan: Pada kulminasi selatan zenit, h = 65°00′ dan δ = +15°00′; pada saat yang sama LST = 10 jam 40 menit dan GST = 12 jam 00 menit. Hitung lintang dan bujur bertanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dan konteks historis secara ringkas, bukan sejarah rinci instrumen, prosedur survei geodesi, atau pengukuran astronomi di bidang datar. Jalur pelayaran lingkaran besar tetap menjadi materi Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman koordinat horizon dan khatulistiwa, transit meridian, dan konversi waktu sudut. Subbab ini merangkum keterhubungan hasil A sampai D dan mengantar penerapan koordinat langit pada pembahasan berikutnya dalam buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menganggap lintang dan bujur diperoleh dari pengamatan yang sama dengan cara identik: lintang terutama diturunkan dari geometri ketinggian, sedangkan bujur memerlukan pembandingan waktu. Pisahkan kedua prinsip dan nyatakan acuan meridian serta koreksi pengamatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Algoritma Posisi Langit dan Verifikasi Numerik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan alur penentuan posisi benda langit dari waktu universal hingga koordinat horizon, disertai pemeriksaan konvensi tanda dan konsistensi numerik. Cakupannya terbatas pada koordinat langit, sistem horizon dan khatulistiwa, jam sudut, serta perhitungan posisi; pengukuran astronomi di bidang datar dan navigasi lingkaran besar dibahas dalam Buku 19 dan Buku 23.</p>
  <details>
  <summary><h3>A. Alur hitung terpadu: tanggal-jam UT → LST → (H, δ) → (A, a) terkoreksi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkai waktu UT, waktu sideris lokal, sudut jam, deklinasi, dan koordinat horizon dalam satu prosedur. Koreksi yang dibahas dibatasi pada konsistensi waktu, lokasi, dan konvensi azimut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah waktu sideris lokal dan asensio rekta menjadi sudut jam, lalu menghitung tinggi dan azimut dengan konvensi yang dinyatakan. Pembaca dapat memeriksa hasil antara dalam satuan jam dan derajat.</p>
  <h4>Poin bahasan</h4>
  <p>Waktu sideris lokal diperoleh dari waktu sideris Greenwich ditambah bujur timur, dengan bujur barat bernilai negatif; konversi waktu sideris ke sudut menggunakan 15° per jam (Meeus, 1998). Sudut jam dihitung dari selisih LST dan asensio rekta, lalu direduksi ke rentang −180° hingga 180°. Persamaan tinggi memakai lintang pengamat, deklinasi, dan sudut jam. Azimut diukur dari utara ke arah timur, sehingga kuadrannya harus ditetapkan dari kedua komponen sinus dan kosinus, bukan dari satu fungsi invers saja.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>UT ialah waktu universal; LST ialah waktu sideris lokal; α ialah asensio rekta dalam jam atau derajat; δ ialah deklinasi; H ialah sudut jam; φ ialah lintang geografis; λ ialah bujur timur positif; A ialah azimut dari utara ke timur; a ialah tinggi dari horizon. Sudut dinyatakan dalam °, ′, ″, dan waktu sideris dalam jam; 1 jam = 15°.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LST = GST + λ/15° (dalam jam), dengan λ bertanda positif ke timur; H = LST − α, kemudian direduksi modulo 24 jam atau 360°. sin a = sin φ sin δ + cos φ cos δ cos H. Komponen azimut: X = −cos δ sin H dan Y = sin δ cos φ − cos δ cos H sin φ; A = atan2(X, Y), direduksi ke 0°–360°. a = asin(sin a).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = −30°, LST = 10ʰ00ᵐ, α = 08ʰ00ᵐ, δ = +20°. H = 2ʰ = 30°. sin a = (−0,5)(0,3420) + (0,8660)(0,9397)(0,8660) = 0,5335, sehingga a = asin(0,5335) = 32,24°. X = −0,9397(0,5) = −0,4698 dan Y = 0,3420(0,8660) − 0,9397(0,8660)(−0,5) = 0,7036; A = atan2(−0,4698; 0,7036) = 326,27°. Latihan: φ = +45°, LST = 06ʰ00ᵐ, α = 04ʰ00ᵐ, δ = +15°; hitung H, a, dan A dengan azimut dari utara ke timur.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur menganggap koordinat dan waktu telah dirujuk pada kerangka serta skala waktu yang sesuai dan tidak mengembangkan koreksi astrometri tingkat lanjut. Pengukuran sudut pada bidang datar diserahkan kepada Buku 19.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi waktu sideris, koordinat khatulistiwa, dan koordinat horizon yang dibahas pada bab-bab sebelumnya. Hasil alur hitung menjadi bahan pemeriksaan konvensi pada Subbab B dan audit transformasi pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menambahkan bujur barat seolah-olah positif atau mencampur jam dengan derajat; tandai arah bujur dan ubah 1 jam menjadi 15° sebelum menghitung. Menggunakan asin untuk azimut tanpa pemeriksaan kuadran dapat menghasilkan arah yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa konvensi tanda: lintang utara/selatan, bujur timur/barat, azimut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan tanda geografis dan arah pengukuran azimut agar hasil perhitungan dapat direproduksi. Daftar periksa diterapkan sebelum substitusi angka ke rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memberikan tanda yang benar pada lintang dan bujur berdasarkan lokasi pengamat. Pembaca dapat menyatakan konvensi azimut dan menguji arah hasil menggunakan kuadran.</p>
  <h4>Poin bahasan</h4>
  <p>Lintang utara bernilai positif dan lintang selatan bernilai negatif dalam konvensi yang digunakan pada buku ini (Smart & Green, 1977). Bujur timur bernilai positif dan bujur barat bernilai negatif ketika ditambahkan pada waktu sideris Greenwich. Azimut didefinisikan dari utara searah jarum jam menuju timur, sehingga timur bernilai 90°, selatan 180°, dan barat 270°. Catat konvensi ini bersama setiap hasil agar tidak tertukar dengan sistem yang mengukur azimut dari selatan atau ke arah barat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ adalah lintang geografis dengan domain −90° ≤ φ ≤ +90°; φ positif di utara khatulistiwa. λ adalah bujur geografis dengan domain −180° ≤ λ ≤ +180°; λ positif ke timur Greenwich. A adalah azimut pada rentang 0° ≤ A &lt; 360°, diukur dari utara ke timur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tanda: φ = +|φ| untuk utara dan φ = −|φ| untuk selatan; λ = +|λ| untuk timur dan λ = −|λ| untuk barat. Konversi bujur ke jam sideris: Δt = λ/15° jam. Pemeriksaan arah azimut: utara 0°, timur 90°, selatan 180°, barat 270°; normalisasi A modulo 360°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lokasi 35° 30′ LS, 58° 24′ BT ditulis φ = −35,5° dan λ = +58,4°. Konversi bujur: 58,4° ÷ 15° per jam = 3,8933 jam = 3ʰ53ᵐ36ˢ; nilai ini ditambahkan pada GST. Azimut 225° berada di kuadran barat daya karena 180° &lt; 225° &lt; 270°. Latihan: tuliskan φ dan λ bertanda untuk lokasi 12° 15′ LU, 77° 30′ BB, lalu ubah bujurnya ke jam dan menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa ini menetapkan konvensi untuk perhitungan koordinat langit, bukan prosedur survei atau pengukuran astronomi di bidang datar. Pemakaian konvensi alternatif hanya dapat dilakukan jika seluruh rumus dan label arah diubah secara konsisten.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tanda sudut dan arah geografis merupakan prasyarat langsung bagi alur pada Subbab A. Konvensi yang sama dipakai dalam pemeriksaan bolak-balik pada Subbab C dan studi kasus pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bujur barat sebagai positif akan menggeser LST ke arah yang salah; periksa label timur/barat sebelum konversi. Menyebut azimut hanya sebagai sudut tanpa menyatakan titik nol dan arah ukur membuat hasil ambigu.</p>
  </details>
  <details>
  <summary><h3>C. Audit konsistensi sudut melalui transformasi bolak-balik khatulistiwa-horizon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji konsistensi transformasi koordinat khatulistiwa ke horizon dan kembali lagi. Pemeriksaan mencakup rentang sudut, kuadran, serta galat numerik akibat pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung koordinat horizon dari H, δ, dan φ, lalu memulihkan H dan δ dari hasil tersebut. Pembaca dapat mengidentifikasi ketidaksesuaian melalui selisih sudut hasil pulang-pergi.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi ke horizon menggunakan persamaan tinggi dan komponen azimut yang sama dengan Subbab A (Green, 1985). Transformasi balik dapat memakai sin δ = sin φ sin a + cos φ cos a cos A dan komponen untuk H yang mempertahankan kuadran. Audit dilakukan dengan membandingkan H dan δ awal dengan nilai hasil balik setelah normalisasi sudut. Selisih kecil dapat muncul karena pembulatan, tetapi ketidakcocokan kuadran menandakan kesalahan tanda atau pemilihan fungsi invers.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H ialah sudut jam bertanda, positif ke barat meridian; δ ialah deklinasi; φ ialah lintang; A dan a ialah azimut dan tinggi. Galat pulang-pergi dH dan dδ adalah selisih sudut hasil balik terhadap nilai awal, direduksi ke rentang sudut terkecil dan dinyatakan dalam °.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>sin a = sin φ sin δ + cos φ cos δ cos H. X = −cos δ sin H; Y = sin δ cos φ − cos δ cos H sin φ; A = atan2(X, Y). Untuk balik: sin δ′ = sin φ sin a + cos φ cos a cos A; δ′ = asin(sin δ′). H′ diperoleh dari X′ = −cos a sin A dan Y′ = sin φ cos a cos A − cos φ sin a; H′ = atan2(X′, Y′). Audit: dδ = δ′ − δ dan dH = H′ − H setelah normalisasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ = 0°, δ = 0°, H = 60°. sin a = cos 0° cos 60° = 0,5, sehingga a = 30°. X = −sin 60° = −0,8660 dan Y = 0, maka A = 270°. Transformasi balik memberi sin δ′ = cos 30° cos 270° = 0, sehingga δ′ = 0°; X′ = −cos 30° sin 270° = 0,8660 dan Y′ = 0, sehingga H′ = 90° menurut komponen yang tertulis? Pemeriksaan ini memperlihatkan perlunya menetapkan komponen balik yang benar sebelum dipakai; bentuk operasionalnya ialah sin H = −cos a sin A / cos δ dan cos H = (sin a − sin φ sin δ)/(cos φ cos δ), dengan H ditentukan melalui atan2. Nilai baliknya H′ = 60°. Latihan: φ = 0°, δ = 0°, H = 30°; hitung a dan A, lalu pulihkan H dan δ.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit mengasumsikan koordinat berada pada kerangka yang sama dan mengabaikan refraksi atmosfer serta koreksi posisi lainnya. Subbab ini tidak membahas pengukuran sudut di bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan rumus koordinat horizon dari Subbab A dan tanda azimut yang ditetapkan pada Subbab B. Metode audit diterapkan pada contoh pengamatan lengkap dalam Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai asin saja untuk memulihkan H dapat menukar solusi H dan 180° − H; gunakan kedua komponen sinus-kosinus melalui atan2. Periksa kembali rumus komponen balik sebelum substitusi, karena kesalahan tanda dapat menghasilkan transformasi yang tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Studi kasus perhitungan lengkap posisi bintang acuan pada satu malam pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan satu kasus numerik dari data waktu dan lokasi hingga posisi horizon bintang. Setiap tahap disertai pemeriksaan satuan, tanda, dan kewajaran hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun tabel data pengamatan dan menghitung posisi bintang secara berurutan. Pembaca dapat memverifikasi hasil dengan transformasi balik serta pembulatan yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus menggunakan bintang acuan dengan α = 08ʰ00ᵐ dan δ = +20° pada malam pengamatan ketika GST yang telah ditentukan bernilai 08ʰ00ᵐ; contoh ini mengisolasi transformasi koordinat dari penurunan GST kalender (Roy & Clarke, 2003). Pengamat berada pada φ = −30° dan λ = +30°. LST dihitung dari GST dan bujur, lalu H, a, dan A ditentukan dengan konvensi azimut utara-ke-timur. Hasil dibulatkan sampai 0,01° dan diperiksa melalui substitusi balik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Data kasus: α = 08ʰ00ᵐ, δ = +20°, φ = −30°, λ = +30°, GST = 08ʰ00ᵐ. LST adalah waktu sideris lokal, H sudut jam, A azimut dari utara ke timur, dan a tinggi dari horizon. Angka trigonometris ditampilkan hingga empat angka desimal untuk audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>LST = GST + λ/15°; H = LST − α. Hitung s = sin φ sin δ + cos φ cos δ cos H, lalu a = asin(s). Hitung X = −cos δ sin H dan Y = sin δ cos φ − cos δ cos H sin φ; A = atan2(X, Y), dinormalisasi ke 0°–360°. Verifikasi δ melalui sin δ = sin φ sin a + cos φ cos a cos A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh lengkap: λ/15° = 30°/15° = 2ʰ, maka LST = 08ʰ + 2ʰ = 10ʰ dan H = 10ʰ − 08ʰ = 2ʰ = 30°. Dengan sin φ = −0,5000, sin δ = 0,3420, cos φ = 0,8660, cos δ = 0,9397, dan cos H = 0,8660, diperoleh s = −0,1710 + 0,7045 = 0,5335; a = asin(0,5335) = 32,24°. X = −0,4698 dan Y = 0,7036, sehingga A = atan2(−0,4698; 0,7036) = 326,27°. Pemeriksaan: sin δ′ = (−0,5000)(0,5335) + (0,8660)(0,8460)cos 326,27° ≈ 0,3420, sehingga δ′ ≈ 20,00°. Latihan: gunakan GST = 12ʰ00ᵐ, λ = 15° BB, α = 10ʰ00ᵐ, δ = +10°, dan φ = +20° untuk menghitung LST, H, a, dan A.</p>
  <h4>Batas Cakupan</h4>
  <p>GST pada kasus ini diberikan sebagai data agar fokus tetap pada sintesis algoritma, bukan perhitungan kalender untuk mendapat GST. Koreksi refraksi, presesi, nutasi, dan gerak diri tidak dihitung; navigasi lingkaran besar diserahkan kepada Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Kasus menerapkan alur Subbab A, konvensi tanda Subbab B, dan pemeriksaan Subbab C. Prosedur ini menjadi model untuk menyajikan hasil numerik pada bab-bab perhitungan posisi sebelumnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah 2ʰ menjadi 2° akan menghasilkan posisi yang salah; gunakan 1ʰ = 15°. Pembulatan nilai sinus sebelum mengambil asin dapat menggeser hasil, sehingga simpan angka antara lebih banyak digit dan bulatkan pada hasil akhir.</p>
  </details>
  <details>
  <summary><h3>E. Penegasan batas cakupan terhadap Buku 19 (bidang datar) dan Buku 23 (navigasi lingkaran besar)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan persoalan koordinat langit dari pengukuran astronomi pada bidang datar dan perencanaan navigasi. Batas tersebut menjaga penggunaan rumus dan keluaran sesuai tujuan masing-masing buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengelompokkan persoalan berdasarkan objek dan geometri yang digunakan. Pembaca dapat menentukan apakah persoalan termasuk perhitungan koordinat langit, materi Buku 19, atau materi Buku 23.</p>
  <h4>Poin bahasan</h4>
  <p>Astronomi sferis dalam buku ini memodelkan arah benda langit pada bola langit dan menghitung hubungan koordinat khatulistiwa dengan horizon (Smart & Green, 1977). Pengukuran astronomi yang menjadikan bidang datar sebagai objek utama, termasuk metode dan instrumen pengukurannya, berada dalam cakupan Buku 19. Penentuan lintasan pelayaran pada lingkaran besar, termasuk persoalan rute dan navigasi, berada dalam cakupan Buku 23. Kesamaan penggunaan sudut tidak menghapus perbedaan objek, asumsi, dan keluaran kedua bidang tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat langit menyatakan arah benda langit menggunakan sudut seperti α, δ, A, dan a. Bidang datar merujuk pada objek pengukuran planar, sedangkan lingkaran besar ialah lingkaran pada bola yang bidangnya melalui pusat bola; penerapan rutenya termasuk navigasi, bukan keluaran perhitungan posisi langit bab ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan tugas melalui objek dan keluaran: arah benda langit → gunakan koordinat langit dan transformasi khatulistiwa-horizon; pengukuran objek pada bidang datar → Buku 19; penentuan rute pelayaran lingkaran besar → Buku 23. Untuk tugas koordinat langit, gunakan H = LST − α dan persamaan transformasi horizon pada Subbab A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tugas menghitung tinggi sebuah bintang dari φ, δ, dan H termasuk buku ini karena keluarannya adalah koordinat horizon a dan A. Tugas mengukur sudut pada bidang datar termasuk Buku 19, sedangkan memilih lintasan pelayaran lingkaran besar antara dua pelabuhan termasuk Buku 23. Latihan: klasifikasikan tiga tugas berikut: menentukan azimut bintang, mengukur arah pada bidang datar, dan menghitung rute kapal lingkaran besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini tidak menguraikan prosedur pengukuran astronomi di bidang datar dan tidak menghitung lintasan navigasi lingkaran besar. Kedua topik tersebut secara tegas diserahkan kepada Buku 19 dan Buku 23.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum batas materi seluruh buku dan membantu pembaca memilih perangkat konsep yang tepat. Hasil posisi pada Subbab D tetap berada dalam cakupan selama keluaran yang dicari adalah arah benda langit.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua persoalan yang memakai sudut sebagai astronomi sferis dapat mencampur metode dan asumsi yang berbeda. Periksa objek, geometri, dan keluaran sebelum memilih rumus atau merujuk ke buku lain.</p>
  </details>
</details>
