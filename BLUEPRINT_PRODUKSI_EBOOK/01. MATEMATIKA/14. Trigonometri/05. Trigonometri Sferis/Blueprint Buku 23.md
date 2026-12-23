<h1>Navigasi Lingkaran Besar: Jarak dan Jalur Pelayaran</h1>

<p><strong>Identitas Buku:</strong> Bidang 01 (Matematika) | Cabang: 14. Trigonometri | Rumpun: 05. Trigonometri Sferis | Nomor: Buku 23 | Level: Menengah–Lanjut (SMA Akhir / Tahun Pertama Universitas / Praktisi Navigasi Dasar) | Bahasa: Indonesia baku.</p>
<p><strong>Batas Cakupan Buku:</strong> Mencakup penerapan jarak dan jalur lingkaran besar (ortodrom) untuk navigasi geografis bumi: konversi koordinat lintang–bujur, bantalan sejati, hukum kosinus sferis dan rumus haversine, haluan awal–akhir, invarian Clairaut, titik puncak (vertex) dan rute komposit, perbandingan loxodrom vs ortodrom, proyeksi peta, interpolasi waypoint slerp, estimasi waktu tempuh/UTC, serta kajian kasus penerbangan antarbenua. Definisi dan pembuktian dasar segitiga bola dibahas di Buku 20; vektor bidang di Buku 18; koordinat langit dan posisi benda langit di Buku 24.</p>

<h2>Daftar Bab Buku 23</h2>
<ol>
<li>Bab 1: Gagasan Navigasi Lingkaran Besar</li>
<li>Bab 2: Sistem Koordinat Bumi (Lintang dan Bujur)</li>
<li>Bab 3: Arah Mata Angin, Azimuth, dan Bantalan</li>
<li>Bab 4: Menghitung Jarak Lingkaran Besar</li>
<li>Bab 5: Menentukan Arah Awal Lintasan (Initial Bearing)</li>
<li>Bab 6: Menentukan Arah Akhir Lintasan (Final Bearing)</li>
<li>Bab 7: Titik Puncak Lintasan (Vertex) dan Batas Lintang</li>
<li>Bab 8: Loxodrom (Rhumb Line) vs Ortodrom</li>
<li>Bab 9: Peta, Proyeksi, dan Bentuk Jalur Pelayaran</li>
<li>Bab 10: Tabel Rute dan Titik Antara (Waypoint)</li>
<li>Bab 11: Kesalahan Umum dalam Navigasi Lingkaran Besar</li>
<li>Bab 12: Latihan Terstruktur Perhitungan Jarak Lingkaran Besar</li>
<li>Bab 13: Latihan Terstruktur Penentuan Arah dan Bantalan</li>
<li>Bab 14: Soal Cerita Rencana Pelayaran Kapal</li>
<li>Bab 15: Menaksir Waktu Tempuh dan Efek Zona Waktu</li>
<li>Bab 16: Gabungan Navigasi dan Geometri Sferis</li>
<li>Bab 17: Protokol Pemeriksaan Rencana Lintasan</li>
<li>Bab 18: Kajian Kasus Penerbangan Antarbenua</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Navigasi Lingkaran Besar</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi mengapa rute terpendek di permukaan bumi berbentuk busur lingkaran besar (ortodrom), bukan garis lurus pada peta datar.</p>
  <details>
  <summary><h3>A. Pengertian lingkaran besar dan lingkaran kecil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengertian lingkaran besar dan lingkaran kecil&rdquo; dalam rangkaian Gagasan Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan irisan bidang melalui pusat bumi dari irisan bidang tidak melalui pusat bumi pada model bola.</p>
  <h4>Poin bahasan</h4><p>Definisi bola $R=6.371\text{ km}$; ekuator dan seluruh meridian sebagai lingkaran besar; garis lintang selain $0^\circ$ sebagai lingkaran kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Lingkaran besar: jari-jari sama dengan jari-jari bumi $R$. Lingkaran kecil lintang $\phi$: jari-jari $r = R\cos\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah bidang irisan memuat titik pusat $(0,0,0)$; jika ya maka termasuk lingkaran besar (ortodrom) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintang $60^\circ\text{ U}$, keliling lingkaran paralel hanya $2\pi(6371)\cos 60^\circ\approx 20.015\text{ km}$ (separuh ekuator $40.030\text{ km}$). Latihan: hitung jari-jari paralel pada lintang $45^\circ\text{ S}$.</p>
  <h4>Batas Cakupan</h4><p>Memakai model bumi bulat rata-rata ($R=6.371\text{ km}$); elipsoid WGS84 hanya disinggung sebagai catatan presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: dasar segitiga sferis (Buku 20); menopang perhitungan jarak Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap garis sejajar lintang $40^\circ\text{ U}$ adalah jalur terpendek antara dua kota berlintang sama.</p>
  </details>
  <details>
  <summary><h3>B. Paradoks garis lurus peta datar vs busur bola</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Paradoks garis lurus peta datar vs busur bola&rdquo; dalam rangkaian Gagasan Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penerbangan Jakarta–Tokyo atau London–New York melengkung ke arah kutub pada proyeksi Mercator.</p>
  <h4>Poin bahasan</h4><p>Perbandingan panjang busur lintang tetap vs busur lingkaran besar pada belahan bumi utara; pembesaran skala kutub pada peta silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih jarak $\Delta d = d_{\text{paralel}} - d_{\text{ortodrom}} \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak sepanjang paralel $\Delta\lambda\cdot R\cos\phi$ terhadap jarak sudut pusat lingkaran besar $R\Delta\sigma$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua titik di lintang $60^\circ\text{ U}$ berselisih bujur $60^\circ$: paralel memberi $60^\circ\cdot\frac{\pi}{180}\cdot 6371\cdot 0{,}5\approx 3.336\text{ km}$, sedangkan ortodrom hanya $\approx 3.220\text{ km}$ (hemat $116\text{ km}$). Latihan: uji penghematan serupa pada lintang $50^\circ\text{ U}$ dengan $\Delta\lambda=90^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan rinci loxodrom vs ortodrom diperdalam di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memotivasi seluruh metode rumus jarak dan bantalan di Bab 4–7.</p>
  <h4>Kesalahan umum</h4><p>Menarik penggaris di atas peta Mercator lalu mengklaim panjang garis tersebut adalah jarak terpendek.</p>
  </details>
  <details>
  <summary><h3>C. Konsep sudut pusat dan jarak dalam mil laut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konsep sudut pusat dan jarak dalam mil laut&rdquo; dalam rangkaian Gagasan Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi sudut busur lingkaran besar langsung ke satuan mil laut (NM) dan kilometer.</p>
  <h4>Poin bahasan</h4><p>Hubungan historis $1'$ (satu menit busur lingkaran besar) $= 1\text{ NM} = 1{,}852\text{ km}$; konversi derajat ke NM.</p>
  <h4>Definisi &amp; notasi</h4><p>$1^\circ = 60\text{ NM} = 111{,}12\text{ km}$ (berdasar $1\text{ NM}=1{,}852\text{ km}$ internasional).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah sudut pusat $\Delta\sigma$ (derajat) menjadi mil laut via $60\,\Delta\sigma$, atau kilometer via $R\,\Delta\sigma_{\text{rad}}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Busur lingkaran besar sebesar $12{,}5^\circ$ setara dengan $12{,}5\times 60 = 750\text{ NM} = 1.389\text{ km}$ (bila memakai $R=6.371\text{ km}$ didapat $1.389{,}9\text{ km}$). Latihan: konversikan jarak $2.450\text{ NM}$ menjadi sudut pusat derajat dan kilometer.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan kecil ($0{,}07\%$) antara $R=6.371\text{ km}$ dan definisi $1\text{ NM}=1{,}852\text{ km}$ dicatat konsisten.</p>
  <h4>Keterkaitan</h4><p>Menjadi satuan kerja standar di Bab 4, 10, 12, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $1\text{ mil laut}$ ($1{,}852\text{ km}$) dengan $1\text{ mil darat}$ ($1{,}609\text{ km}$).</p>
  </details>
  <details>
  <summary><h3>D. Keunikan lingkaran besar dan kasus titik antipoda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Keunikan lingkaran besar dan kasus titik antipoda&rdquo; dalam rangkaian Gagasan Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa dua titik non-antipoda menentukan tepat satu lingkaran besar, sedangkan dua titik antipoda memiliki tak hingga jalur.</p>
  <h4>Poin bahasan</h4><p>Syarat kolinearitas dengan pusat bumi; contoh pasangan antipoda (kutub utara–selatan; $(\phi,\lambda)$ dan $(-\phi,\lambda\pm 180^\circ)$).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik antipoda dari $(\phi,\lambda)$ adalah $(-\phi, \lambda-180^\circ)$ (untuk $\lambda \gt 0^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $\Delta\sigma = 180^\circ$; jika ya, arah awal tidak unik dan semua jarak bernilai $\pi R\approx 20.015\text{ km}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Titik antipoda Jakarta ($6{,}2^\circ\text{ S}, 106{,}8^\circ\text{ T}$) adalah ($6{,}2^\circ\text{ U}, 73{,}2^\circ\text{ B}$). Latihan: tentukan koordinat antipoda Banda Aceh ($5{,}55^\circ\text{ U}, 95{,}32^\circ\text{ T}$).</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis topologis bola ideal.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan pembagian oleh nol saat mencari bantalan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung bantalan awal antara dua titik antipoda memakai rumus $\operatorname{atan2}$ tanpa mengecek $\Delta\sigma=180^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 23 terhadap Buku 20 dan 24</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Batas cakupan Buku 23 terhadap Buku 20 dan 24&rdquo; dalam rangkaian Gagasan Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan fokus buku pada navigasi geografis bumi (jarak, bantalan, titik puncak, rute pelayaran/penerbangan).</p>
  <h4>Poin bahasan</h4><p>Peta pembagian rumpun 05: Buku 20 (dasar trigonometri bola), Buku 23 (navigasi lingkaran besar), Buku 24 (astronomi sferis).</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat utama Buku 23: lintang $\phi$, bujur $\lambda$, jarak $d$, haluan awal $\theta_i$, haluan akhir $\theta_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap studi kasus memakai pasangan koordinat bumi $(\phi,\lambda)$ dan tujuan perutean [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Menghitung jarak dan haluan kapal Surabaya–Makassar termasuk Buku 23; menentukan tinggi bintang Polaris termasuk Buku 24. Latihan: klasifikasikan 4 masalah bola ke Buku 20, 23, atau 24.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian aksiomatik segitiga bola (Buku 20) atau koordinat langit ekuatorial (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin non-overlap di seluruh rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan sudut waktu (hour angle) dan deklinasi benda langit ke dalam rencana rute kapal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sistem Koordinat Bumi (Lintang dan Bujur)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menstandarkan konvensi tanda lintang–bujur, konversi derajat–menit–detik (DMS), selisih bujur terpendek, dan transformasi ke koordinat Kartesius 3D.</p>
  <details>
  <summary><h3>A. Konvensi tanda lintang Utara/Selatan dan bujur Timur/Barat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konvensi tanda lintang Utara/Selatan dan bujur Timur/Barat&rdquo; dalam rangkaian Sistem Koordinat Bumi (Lintang dan Bujur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan tanda baku agar seluruh rumus trigonometri berjalan tanpa kesalahan kuadran.</p>
  <h4>Poin bahasan</h4><p>Lintang $\phi \in [-90^\circ, +90^\circ]$ (U positif, S negatif); bujur $\lambda \in (-180^\circ, +180^\circ]$ (T positif, B negatif).</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan terurut $(\phi, \lambda)$ dengan Utara/Timur bertanda $+$, Selatan/Barat bertanda $-$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah seluruh label U/S/T/B ke angka bertanda sebelum masuk ke rumus kosinus atau haversine [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Koordinat Banda Aceh ($5{,}55^\circ\text{ U}, 95{,}32^\circ\text{ T}$) ditulis $(+5{,}55^\circ, +95{,}32^\circ)$; Sydney ($33{,}87^\circ\text{ S}, 151{,}21^\circ\text{ T}$) ditulis $(-33{,}87^\circ, +151{,}21^\circ)$. Latihan: ubah koordinat New York ($40{,}71^\circ\text{ U}, 74{,}01^\circ\text{ B}$) dan Rio de Janeiro ($22{,}91^\circ\text{ S}, 43{,}17^\circ\text{ B}$) ke notasi bertanda.</p>
  <h4>Batas Cakupan</h4><p>Standar navigasi modern; tidak membahas datum geodetik historis lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi input seluruh rumus Bab 4–7 dan 12–18.</p>
  <h4>Kesalahan umum</h4><p>Menulis bujur Barat (B) sebagai positif sehingga jarak melintasi meridian Greenwich menjadi salah.</p>
  </details>
  <details>
  <summary><h3>B. Konversi format DMS ke derajat desimal dan radian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konversi format DMS ke derajat desimal dan radian&rdquo; dalam rangkaian Sistem Koordinat Bumi (Lintang dan Bujur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan konversi presisi antara derajat–menit–detik, derajat desimal, dan radian untuk komputasi.</p>
  <h4>Poin bahasan</h4><p>Rumus $\text{DD} = d + m/60 + s/3600$ (mempertahankan tanda); konversi $\text{rad} = \text{DD}\cdot\pi/180$.</p>
  <h4>Definisi &amp; notasi</h4><p>$1^\circ = 60' = 3.600''$; $\pi\text{ rad} = 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai magnitudo $|d|+|m|/60+|s|/3600$ dulu, baru tempelkan tanda negatif untuk lintang Selatan atau bujur Barat [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Koordinat $6^\circ 12' 36''\text{ S}$ dikonversi menjadi $-(6 + 12/60 + 36/3600) = -6{,}2100^\circ \approx -0{,}10838\text{ rad}$. Latihan: ubah $106^\circ 50' 42''\text{ T}$ ke derajat desimal dan radian (4–5 angka penting).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji format UTM atau MGRS.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat pembulatan kecil yang berujung puluhan kilometer di bumi.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $-6 + 12/60 + 36/3600 = -5{,}79^\circ$ akibat salah menempatkan tanda minus.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung selisih bujur terpendek melintasi garis tanggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung selisih bujur terpendek melintasi garis tanggal&rdquo; dalam rangkaian Sistem Koordinat Bumi (Lintang dan Bujur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan $\Delta\lambda = \lambda_2 - \lambda_1$ selalu dinormalisasi ke interval $[-180^\circ, +180^\circ]$ ketika rute menyeberangi meridian $180^\circ$.</p>
  <h4>Poin bahasan</h4><p>Normalisasi $\Delta\lambda$: bila $\Delta\lambda \gt 180^\circ$ kurangi $360^\circ$; bila $\Delta\lambda \lt -180^\circ$ tambah $360^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda \in [-180^\circ, +180^\circ]$ menyatakan arah Timur ($+$) atau Barat ($-$) terpendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji nilai mutlak selisih bujur sebelum dimasukkan ke rumus bantalan maupun titik puncak [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Tokyo ($+139{,}7^\circ$) ke San Francisco ($-122{,}4^\circ$): selisih mentah $-262{,}1^\circ$, dinormalisasi $+360^\circ$ menjadi $+97{,}9^\circ$ (ke arah Timur melintasi Pasifik!). Latihan: normalisasi $\Delta\lambda$ dari Honolulu ($-157{,}9^\circ$) ke Manila ($+121{,}0^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Hanya selisih bujur pada bola standar.</p>
  <h4>Keterkaitan</h4><p>Krusial untuk penerbangan lintas Pasifik Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira rute Tokyo–San Francisco harus terbang ke arah Barat melewati Eropa ($262{,}1^\circ$).</p>
  </details>
  <details>
  <summary><h3>D. Kolintang (co-latitude) dan segitiga kutub navigasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Kolintang (co-latitude) dan segitiga kutub navigasi&rdquo; dalam rangkaian Sistem Koordinat Bumi (Lintang dan Bujur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan lintang $\phi$ dengan jarak sudut ke Kutub Utara $p = 90^\circ - \phi$ yang menjadi sisi segitiga sferis.</p>
  <h4>Poin bahasan</h4><p>Pembentukan segitiga navigasi $PAB$ dengan kutub utara $P$ dan dua titik bumi $A, B$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sisi kutub: $b = 90^\circ - \phi_A$, $a = 90^\circ - \phi_B$, sudut puncak di $P$ adalah $\Delta\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kolintang untuk menerjemahkan langsung hukum kosinus sferis Buku 20 ke koordinat bumi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Titik $A$ pada $30^\circ\text{ U}$ memiliki kolintang $60^\circ$; titik $B$ pada $15^\circ\text{ S}$ ($-15^\circ$) memiliki kolintang $90^\circ - (-15^\circ) = 105^\circ$. Latihan: tentukan ketiga elemen awal segitiga kutub $PAB$ untuk Jakarta–Singapura.</p>
  <h4>Batas Cakupan</h4><p>Memakai Kutub Utara sebagai acuan standar; penggunaan Kutub Selatan analog dengan tanda berlawanan.</p>
  <h4>Keterkaitan</h4><p>Jembatan deduktif langsung dari Bab 2 ke penurunan rumus jarak Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kolintang lintang selatan $15^\circ\text{ S}$ sebagai $75^\circ$ alih-alih $105^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi koordinat geografis ke vektor Kartesius 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Transformasi koordinat geografis ke vektor Kartesius 3D&rdquo; dalam rangkaian Sistem Koordinat Bumi (Lintang dan Bujur).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $(\phi,\lambda)$ menjadi vektor satuan $\hat{r}=(x,y,z)$ untuk verifikasi produk titik dan titik tengah busur.</p>
  <h4>Poin bahasan</h4><p>Rumus $x=\cos\phi\cos\lambda$, $y=\cos\phi\sin\lambda$, $z=\sin\phi$; uji normalitas $x^2+y^2+z^2=1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu-$x$ menuju $(0^\circ, 0^\circ)$, sumbu-$y$ menuju $(0^\circ, 90^\circ\text{ T})$, sumbu-$z$ menuju Kutub Utara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi $(\phi,\lambda)$ ke radian, hitung $(x,y,z)$, lalu cek norm vektor sama dengan $1{,}0000$ [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Singapura ($1{,}35^\circ\text{ U}, 103{,}82^\circ\text{ T}$): $x\approx -0{,}2388, y\approx +0{,}9708, z\approx +0{,}0236$ ($x^2+y^2+z^2\approx 1{,}0000$). Latihan: hitung vektor satuan London ($51{,}51^\circ\text{ U}, 0{,}13^\circ\text{ B}$).</p>
  <h4>Batas Cakupan</h4><p>Pratinjau vektor 3D terbatas untuk verifikasi jarak dan interpolasi rute.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk memeriksa ulang hasil Bab 4 dan interpolasi titik rute Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi fungsi $\cos\phi$ dan $\sin\phi$ sehingga z bernilai $\cos\phi$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Arah Mata Angin, Azimuth, dan Bantalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan sistem bantalan sejati (true bearing), konversi arah kuadran ke $000^\circ$–$360^\circ$, serta perbedaan sudut haluan terhadap arah utara sejati.</p>
  <details>
  <summary><h3>A. Sistem bantalan tiga digit searah jarum jam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Sistem bantalan tiga digit searah jarum jam&rdquo; dalam rangkaian Arah Mata Angin, Azimuth, dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan setiap arah navigasi dalam rentang $[000^\circ, 360^\circ)$ relatif terhadap meridian Utara sejati.</p>
  <h4>Poin bahasan</h4><p>Utara $000^\circ$, Timur $090^\circ$, Selatan $180^\circ$, Barat $270^\circ$; penulisan baku tiga digit.</p>
  <h4>Definisi &amp; notasi</h4><p>Bantalan $\theta \in [000^\circ, 360^\circ)$; sudut balik loxodrom adalah $(\theta + 180^\circ) \bmod 360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan nol di depan untuk arah di bawah $100^\circ$ (contoh $045^\circ$, bukan $45^\circ$) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Arah Timur Laut tepat bernilai $045^\circ$; arah Barat Daya $225^\circ$; arah Barat Laut $315^\circ$. Latihan: tuliskan dalam notasi 3 digit arah TTG (Timur Tenggara) dan BBD (Barat Barat Daya).</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada Utara sejati (true north), bukan Utara magnetik.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penulisan arah pada Bab 5, 6, 13, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sudut berlawanan arah jarum jam dari sumbu Timur seperti sistem koordinat Kartesius.</p>
  </details>
  <details>
  <summary><h3>B. Konversi arah kuadran (N/S–E/W) ke azimuth</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Konversi arah kuadran (N/S–E/W) ke azimuth&rdquo; dalam rangkaian Arah Mata Angin, Azimuth, dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah format arah kuadran tradisional (misalnya $\text{U }32^\circ\text{ T}$ atau $\text{S }48^\circ\text{ B}$) menjadi azimuth tiga digit dan sebaliknya.</p>
  <h4>Poin bahasan</h4><p>Aturan empat kuadran: UT ($\alpha$), ST ($180^\circ-\alpha$), SB ($180^\circ+\alpha$), UB ($360^\circ-\alpha$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut lancip kuadran $\alpha \in [0^\circ, 90^\circ]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi huruf awalan (U/S) dan akhiran (T/B) sebelum menjalankan penjumlahan/pengurangan terhadap $180^\circ$ atau $360^\circ$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>$\text{U }32^\circ\text{ T} = 032^\circ$; $\text{S }48^\circ\text{ B} = 180^\circ+48^\circ = 228^\circ$; $\text{U }25^\circ\text{ B} = 360^\circ-25^\circ = 335^\circ$. Latihan: konversi $142^\circ$, $215^\circ$, dan $308^\circ$ kembali ke bentuk kuadran.</p>
  <h4>Batas Cakupan</h4><p>Khusus konversi sudut datar lokal.</p>
  <h4>Keterkaitan</h4><p>Menjembatani literatur navigasi klasik [S5] dengan perangkat lunak modern.</p>
  <h4>Kesalahan umum</h4><p>Menukar aturan kuadran ST ($180^\circ-\alpha$) menjadi $90^\circ+\alpha$.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa arah balik ortodrom tidak selalu $\theta+180^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengapa arah balik ortodrom tidak selalu $\theta+180^\circ$&rdquo; dalam rangkaian Arah Mata Angin, Azimuth, dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami efek konvergensi meridian yang membuat bantalan awal $A\to B$ berbeda dari bantalan balik $B\to A \pm 180^\circ$.</p>
  <h4>Poin bahasan</h4><p>Pada peta datar dua garis meridian digambar sejajar, padahal di bola semua meridian bertemu di kutub.</p>
  <h4>Definisi &amp; notasi</h4><p>Kovergensi meridian kira-kira $\Delta\lambda\sin\bar{\phi}$ untuk jarak pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila melintasi bujur cukup jauh di luar ekuator, hitung ulang bantalan akhir secara eksplisit di Bab 6 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute ekuator ke Timur ($090^\circ$), arah balik tepat $270^\circ$; tetapi pada lintang $50^\circ\text{ U}$ rute melengkung sehingga haluan berubah terus menerus sepanjang lintasan. Latihan: jelaskan secara kualitatif mengapa haluan berubah menuju Selatan setelah melewati titik puncak utara.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak bantalan akhir dilakukan di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan besar saat merencanakan penerbangan pulang pergi.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika pesawat terbang ke arah $065^\circ$, ia cukup berputar balik ke $245^\circ$ di sepanjang lintasan.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan fungsi $\operatorname{atan2}(y, x)$ untuk kuadran tepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penggunaan fungsi $\operatorname{atan2}(y, x)$ untuk kuadran tepat&rdquo; dalam rangkaian Arah Mata Angin, Azimuth, dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan keambiguan kuadran fungsi $\arctan$ biasa dengan memanfaatkan tanda pembilang dan penyebut sekaligus.</p>
  <h4>Poin bahasan</h4><p>Perbedaan $\arctan(y/x)$ (rentang $(-90^\circ, 90^\circ)$) vs $\operatorname{atan2}(y, x)$ (rentang $(-180^\circ, +180^\circ]$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta = (\operatorname{atan2}(y, x) + 360^\circ) \bmod 360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan komponen Timur ($y$) dan komponen Utara ($x$) terpisah ke $\operatorname{atan2}(y, x)$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $y=-1, x=-1$ (arah Barat Daya): $\arctan((-1)/(-1)) = +45^\circ$ (SALAH, arah Timur Laut!), sedangkan $\operatorname{atan2}(-1,-1) = -135^\circ \to 225^\circ$ (BENAR!). Latihan: evaluasi kuadran yang benar untuk $(y=1, x=-\sqrt{3})$.</p>
  <h4>Batas Cakupan</h4><p>Konvensi argumen $\operatorname{atan2}(\text{timur}, \text{utara})$ khusus untuk azimuth navigasi.</p>
  <h4>Keterkaitan</h4><p>Kunci keakuratan perhitungan arah pada Bab 5, 6, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan argumen $(x,y)$ terbalik ke dalam $\operatorname{atan2}$ sehingga arah terputar $90^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan Utara sejati, magnetik, dan deklinasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Ringkasan Utara sejati, magnetik, dan deklinasi&rdquo; dalam rangkaian Arah Mata Angin, Azimuth, dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari perbedaan antara arah matematis peta (Utara sejati) dan jarum kompas (Utara magnetik) secara konseptual.</p>
  <h4>Poin bahasan</h4><p>Hubungan $M = T - D$ (dengan deklinasi Timur bertanda positif); catatan bahwa seluruh perhitungan buku memakai Utara sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Bantalan sejati ($T$), bantalan magnetik ($M$), deklinasi ($D$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan atau kurangkan koreksi deklinasi setempat hanya pada tahap akhir ketika mentransfer ke kemudi kompas [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika haluan sejati $082^\circ$ dan deklinasi lokal $2^\circ\text{ T}$ ($+2^\circ$), maka haluan magnetik adalah $080^\circ$. Latihan: hitung haluan magnetik jika $T=215^\circ$ dan deklinasi $4^\circ\text{ B}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengkaji model medan magnet bumi IGRF secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 23 dengan praktik kompas lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan deklinasi Timur ke haluan sejati alih-alih mengurangkannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Menghitung Jarak Lingkaran Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan dua rumus utama jarak lingkaran besar: hukum kosinus sferis dan rumus haversine yang stabil untuk jarak dekat.</p>
  <details>
  <summary><h3>A. Hukum kosinus sferis dalam koordinat lintang–bujur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Hukum kosinus sferis dalam koordinat lintang–bujur&rdquo; dalam rangkaian Menghitung Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus $\cos\Delta\sigma = \sin\phi_1\sin\phi_2 + \cos\phi_1\cos\phi_2\cos\Delta\lambda$ dari segitiga kutub.</p>
  <h4>Poin bahasan</h4><p>Substitusi kolintang $b=90^\circ-\phi_1$, $a=90^\circ-\phi_2$ ke dalam hukum kosinus sisi Buku 20.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut pusat $\Delta\sigma \in [0, \pi]$; jarak $d = R\,\Delta\sigma_{\text{rad}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung produk sinus lintang ditambah produk kosinus lintang dan $\cos\Delta\lambda$, lalu panggil $\arccos$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Jakarta ($-6{,}20^\circ, 106{,}85^\circ$) ke Singapura ($+1{,}35^\circ, 103{,}82^\circ$): $\Delta\lambda=-3{,}03^\circ$, $\cos\Delta\sigma\approx 0{,}98996 \to \Delta\sigma\approx 8{,}13^\circ \to d\approx 904\text{ km}$. Latihan: hitung jarak Jakarta–Medan ($3{,}59^\circ\text{ U}, 98{,}67^\circ\text{ T}$) memakai rumus ini.</p>
  <h4>Batas Cakupan</h4><p>Model bola sempurna $R=6.371\text{ km}$.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung konsep kolintang Bab 2/D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah hasil $\arccos$ ke radian sebelum mengalikannya dengan $R=6.371\text{ km}$.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan dan keunggulan numerik rumus haversine</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penurunan dan keunggulan numerik rumus haversine&rdquo; dalam rangkaian Menghitung Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa rumus haversine menghindari pembatalan angka penting (catastrophic cancellation) pada jarak pendek.</p>
  <h4>Poin bahasan</h4><p>Identitas $\operatorname{hav}(\theta)=\sin^2(\theta/2)=(1-\cos\theta)/2$; tidak memakai $\arccos$ di dekat $1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$a = \sin^2\!\left(\frac{\Delta\phi}{2}\right) + \cos\phi_1\cos\phi_2\sin^2\!\left(\frac{\Delta\lambda}{2}\right)$, $\Delta\sigma = 2\arcsin(\min(1,\sqrt{a}))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus haversine sebagai metode utama untuk seluruh jarak pendek maupun jauh pada kalkulator maupun kode [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jarak sangat dekat ($\Delta\phi=0{,}01^\circ, \Delta\lambda=0$): $\sin^2(0{,}005^\circ)\approx 7{,}62\times 10^{-9}$ tetap akurat, memberi $d\approx 1{,}112\text{ km}$, tanpa terpotong seperti $\cos\Delta\sigma\approx 0{,}99999998$. Latihan: buktikan kesetaraan aljabar haversine dengan hukum kosinus sferis.</p>
  <h4>Batas Cakupan</h4><p>Catatan: tetap memiliki sedikit kerawanan saat $\Delta\sigma \approx 180^\circ$ (antipoda), ditangani lewat $\operatorname{atan2}(\sqrt{a},\sqrt{1-a})$.</p>
  <h4>Keterkaitan</h4><p>Standar industri utama di seluruh Bab 12, 14, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan hasil $\arcsin(\sqrt{a})$ dengan faktor $2$ sehingga jarak tepat separuh nilai benar.</p>
  </details>
  <details>
  <summary><h3>C. Bentuk aman antipoda memakai $2\operatorname{atan2}(\sqrt{a},\sqrt{1-a})$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Bentuk aman antipoda memakai $2\operatorname{atan2}(\sqrt{a},\sqrt{1-a})$&rdquo; dalam rangkaian Menghitung Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyempurnakan rumus haversine agar tetap stabil dan bebas galat domain bahkan untuk titik hampir antipoda.</p>
  <h4>Poin bahasan</h4><p>Penggantian $\arcsin(\sqrt{a})$ oleh $\operatorname{atan2}(\sqrt{a}, \sqrt{\max(0, 1-a)})$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\sigma = 2\operatorname{atan2}(\sqrt{a}, \sqrt{1-a})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan nilai $1-a$ dijepit $\ge 0$ akibat pembulatan desimal saat $a \approx 1{,}00000001$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji pada pasangan hampir antipoda ($0^\circ, 0^\circ$) dan ($0^\circ, 179{,}99^\circ$): $a\approx 0{,}999999992$, $\sqrt{1-a}\approx 8{,}7\times 10^{-5}$, memberi $d\approx 20.014{,}0\text{ km}$. Latihan: bandingkan hasil terhadap rumus kosinus pada pasangan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tetap berada di model bola $R=6.371\text{ km}$.</p>
  <h4>Keterkaitan</h4><p>Menutup celah numerik kedua ujung interval $[0, \pi]$.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan `sqrt(1 - a)` gagal dengan error domain saat `a = 1.0000000000000002`.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung jarak memakai produk titik vektor 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung jarak memakai produk titik vektor 3D&rdquo; dalam rangkaian Menghitung Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil haversine dengan metode independen $\Delta\sigma = \arccos(\hat{r}_1 \cdot \hat{r}_2)$.</p>
  <h4>Poin bahasan</h4><p>Penggunaan vektor satuan $(x,y,z)$ Bab 2/E; perbandingan lintas metode.</p>
  <h4>Definisi &amp; notasi</h4><p>$d = R\arccos(x_1 x_2 + y_1 y_2 + z_1 z_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua vektor satuan lalu ambil produk titiknya sebagai uji silang cepat [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji jarak Jakarta–Singapura dari Subbab A menghasilkan $d\approx 904\text{ km}$ yang identik dengan hukum kosinus dan haversine. Latihan: verifikasi jarak Tokyo–Honolulu memakai ketiga rumus.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai pemeriksa independen.</p>
  <h4>Keterkaitan</h4><p>Menguatkan protokol verifikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koordinat derajat tanpa mengubahnya ke vektor satuan.</p>
  </details>
  <details>
  <summary><h3>E. Catatan ketelitian bola vs elipsoid WGS84</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Catatan ketelitian bola vs elipsoid WGS84&rdquo; dalam rangkaian Menghitung Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui kapan pendekatan bola $R=6.371\text{ km}$ memadai dan seberapa besar selisihnya terhadap elipsoid bumi nyata.</p>
  <h4>Poin bahasan</h4><p>Jari-jari ekuator $6.378{,}1\text{ km}$ vs kutub $6.356{,}8\text{ km}$ (kepepatan $\approx 1/298{,}257$); galat maksimum bola $\approx 0{,}5\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih tipikal $|d_{\text{bola}}-d_{\text{WGS84}}| / d \le 0{,}3\%$ hingga $0{,}5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model bola untuk perencanaan rute makro; rujuk metode Vincenty/geodesik bila memerlukan presisi sub-meter [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jarak $10.000\text{ km}$, selisih model bola vs WGS84 berkisar $20\text{–}30\text{ km}$ (cukup kecil untuk estimasi awal penerbangan namun tidak untuk batas wilayah negara). Latihan: hitung selisih keliling ekuator vs meridian bumi menggunakan kedua jari-jari tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan iterasi Vincenty atau Karney.</p>
  <h4>Keterkaitan</h4><p>Memberikan kejujuran ilmiah atas batas asumsi model bola.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim perhitungan haversine akurat hingga hitungan sentimeter pada jarak ribuan kilometer.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Menentukan Arah Awal Lintasan (Initial Bearing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan penurunan dan penggunaan rumus haluan awal (initial bearing) agar kapal atau pesawat mengarah tepat sepanjang busur lingkaran besar dari titik berangkat.</p>
  <details>
  <summary><h3>A. Penurunan rumus haluan awal dari hukum sinus dan kotangen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penurunan rumus haluan awal dari hukum sinus dan kotangen&rdquo; dalam rangkaian Menentukan Arah Awal Lintasan (Initial Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan $\theta_i = \operatorname{atan2}(\sin\Delta\lambda\cos\phi_2, \cos\phi_1\sin\phi_2 - \sin\phi_1\cos\phi_2\cos\Delta\lambda)$ dari segitiga kutub.</p>
  <h4>Poin bahasan</h4><p>Komponen Timur $y=\sin\Delta\lambda\cos\phi_2$ dan komponen Utara $x=\cos\phi_1\sin\phi_2 - \sin\phi_1\cos\phi_2\cos\Delta\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_i = (\operatorname{atan2}(y, x)_{\text{deg}} + 360^\circ) \bmod 360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $y$ dan $x$ secara terpisah dalam radian, masukkan ke $\operatorname{atan2}(y,x)$, konversi ke derajat lalu normalisasi $[0^\circ, 360^\circ)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rute Jakarta ($-6{,}20^\circ, 106{,}85^\circ$) ke Singapura ($+1{,}35^\circ, 103{,}82^\circ$): $\Delta\lambda=-3{,}03^\circ$, memberi $y\approx -0{,}05285, x\approx +0{,}13021 \to \theta_i\approx 338{,}1^\circ$ (Utara-Barat Laut). Latihan: hitung haluan awal dari Singapura kembali ke Jakarta.</p>
  <h4>Batas Cakupan</h4><p>Menghasilkan haluan sejati (true bearing) saat berangkat di titik $A$.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung konvensi $\operatorname{atan2}$ dari Bab 3/D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $\Delta\lambda = \lambda_1 - \lambda_2$ terbalik sehingga arah timur dan barat tertukar.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung arah awal untuk rute sepanjang meridian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung arah awal untuk rute sepanjang meridian&rdquo; dalam rangkaian Menentukan Arah Awal Lintasan (Initial Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi hasil rumus terhadap kasus sederhana $\Delta\lambda=0^\circ$ (murni Utara $000^\circ$ atau Selatan $180^\circ$).</p>
  <h4>Poin bahasan</h4><p>Saat $\Delta\lambda=0^\circ$: $y=0$, dan tanda $x=\sin(\phi_2-\phi_1)$ langsung menentukan Utara vs Selatan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_2 \gt \phi_1 \implies 000^\circ$; $\phi_2 \lt \phi_1 \implies 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji kasus meridian ini setiap kali mengimplementasikan rumus bantalan di kalkulator/skrip [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Banda Aceh ($5{,}55^\circ\text{ U}, 95{,}32^\circ\text{ T}$) lurus ke Utara ($15{,}55^\circ\text{ U}, 95{,}32^\circ\text{ T}$): $y=0, x\gt 0 \to \theta_i=000^\circ$. Latihan: uji kasus $\Delta\lambda=180^\circ$ melewati Kutub Utara.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus titik berangkat tepat di Kutub Utara/Selatan.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus uji unit sederhana pada Bab 13 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Membagi oleh $\sin\Delta\lambda = 0$ pada rumus hukum sinus sferis mentah.</p>
  </details>
  <details>
  <summary><h3>C. Uji kasus khusus sepanjang ekuator ($\phi_1=\phi_2=0^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji kasus khusus sepanjang ekuator ($\phi_1=\phi_2=0^\circ$)&rdquo; dalam rangkaian Menentukan Arah Awal Lintasan (Initial Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan arah awal rute di ekuator selalu murni $090^\circ$ (Timur) atau $270^\circ$ (Barat).</p>
  <h4>Poin bahasan</h4><p>Substitusi $\phi_1=\phi_2=0^\circ$ memberi $x=0$ dan $y=\sin\Delta\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda \in (0^\circ,180^\circ) \implies 090^\circ$; $\Delta\lambda \in (-180^\circ,0^\circ) \implies 270^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan normalisasi $\Delta\lambda$ Bab 2/C agar arah terpendek selalu terpilih [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari $(0^\circ, 10^\circ\text{ T})$ ke $(0^\circ, 100^\circ\text{ T})$: $x=0, y\gt 0 \to 090^\circ$. Latihan: uji dari $(0^\circ, 170^\circ\text{ T})$ ke $(0^\circ, 170^\circ\text{ B})$.</p>
  <h4>Batas Cakupan</h4><p>Hanya di lintang $0^\circ$.</p>
  <h4>Keterkaitan</h4><p>Menegaskan mengapa ekuator satu-satunya paralel yang sekaligus ortodrom.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan normalisasi $\Delta\lambda$ sehingga arah terpilih memutar jauh ke belakang.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku haluan awal di dekat lintang tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Perilaku haluan awal di dekat lintang tinggi&rdquo; dalam rangkaian Menentukan Arah Awal Lintasan (Initial Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa rute timur–barat di lintang $55^\circ\text{ U}$ selalu dimulai agak menghadap ke arah Utara (kutub).</p>
  <h4>Poin bahasan</h4><p>Evaluasi $x = \cos\phi\sin\phi(1-\cos\Delta\lambda) \gt 0$ ketika $\phi_1=\phi_2=\phi \gt 0^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda $x$ selalu positif di belahan utara (tarikan kutub utara) dan negatif di belahan selatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda $x$: di belahan utara, haluan ke timur harus $< 090^\circ$ dan ke barat harus $> 270^\circ$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari ($50^\circ\text{ U}, 0^\circ$) ke ($50^\circ\text{ U}, 60^\circ\text{ T}$): $x\gt 0$ sehingga haluan awal bernilai $\approx 066{,}1^\circ$ (bukan $090^\circ$!). Latihan: buktikan bahwa pada lintang $50^\circ\text{ S}$ haluan awal ke Timur bernilai $\approx 113{,}9^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya interpretasi tanda tanpa menurunkan titik puncak (Bab 7).</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung menuju konsep titik puncak (vertex) pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua kota berlintang sama selalu mempunyai haluan awal $090^\circ$ atau $270^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Singularitas di titik kutub dan jarak nol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Singularitas di titik kutub dan jarak nol&rdquo; dalam rangkaian Menentukan Arah Awal Lintasan (Initial Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani kasus batas ketika titik berangkat tepat berada di Kutub Utara ($+90^\circ$), Kutub Selatan ($-90^\circ$), atau $A=B$.</p>
  <h4>Poin bahasan</h4><p>Dari Kutub Utara semua arah mengarah ke $180^\circ$ (Selatan); dari Kutub Selatan semua arah $000^\circ$ (Utara).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $d=0$ maka haluan tak terdefinisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan cabang pemeriksaan awal `if abs(lat1) == 90` sebelum menjalankan rumus $\operatorname{atan2}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Kutub Utara ke lokasi mana pun di bumi selatan, haluan awal selalu $180^\circ$ karena seluruh meridian memancar ke selatan. Latihan: tuliskan logika cek batas lengkap untuk fungsi `initial_bearing(A, B)`.</p>
  <h4>Batas Cakupan</h4><p>Hanya penanganan kasus batas analitik.</p>
  <h4>Keterkaitan</h4><p>Menjamin algoritma navigasi bebas error pembagian nol.</p>
  <h4>Kesalahan umum</h4><p>Tetap melaporkan haluan $000^\circ$ ketika titik awal dan titik tujuan identik ($d=0$).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menentukan Arah Akhir Lintasan (Final Bearing)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menghitung haluan saat tiba di tujuan ($\theta_f$) serta menjelaskan besarnya perubahan sudut haluan total sepanjang perjalanan.</p>
  <details>
  <summary><h3>A. Metode pembalikan haluan awal dari $B$ ke $A$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Metode pembalikan haluan awal dari $B$ ke $A$&rdquo; dalam rangkaian Menentukan Arah Akhir Lintasan (Final Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung haluan akhir $\theta_f$ secara sederhana dengan membalik haluan awal rute terbalik $B\to A$ sebesar $180^\circ$.</p>
  <h4>Poin bahasan</h4><p>Geometri busur lingkaran besar yang sama: arah tiba di $B$ tepat berlawanan dengan arah berangkat dari $B$ menuju $A$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_f(A\to B) = (\theta_i(B\to A) + 180^\circ) \bmod 360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fungsi haluan awal Bab 5 dengan menukar titik $(A, B) \to (B, A)$, lalu tambah $180^\circ$ modulo $360^\circ$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute Jakarta ke Singapura: $\theta_i(B\to A)\approx 158{,}2^\circ$, sehingga haluan tiba $\theta_f=(158{,}2^\circ+180^\circ)\bmod 360^\circ = 338{,}2^\circ$. Latihan: hitung haluan akhir rute dari Tokyo ke San Francisco.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perubahan arah akibat angin samping atau arus laut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pasangan dua besaran arah pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\theta_i(A\to B) + 180^\circ$ sebagai haluan akhir alih-alih menukar titik $A$ dan $B$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung selisih belok haluan total sepanjang rute</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung selisih belok haluan total sepanjang rute&rdquo; dalam rangkaian Menentukan Arah Akhir Lintasan (Final Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur besarnya perubahan arah $\Delta\theta = \theta_f - \theta_i$ (dinormalisasi ke $[-180^\circ, +180^\circ]$) akibat konvergensi meridian.</p>
  <h4>Poin bahasan</h4><p>Haluan terus berbelok ke kanan (searah jarum jam) saat terbang ke Timur di belahan utara.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\theta = \theta_f - \theta_i$ dinormalisasi ke $(-180^\circ, +180^\circ]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\theta_f$ dan $\theta_i$; semakin dekat lintasan ke kutub, semakin besar $|\Delta\theta|$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rute lintang $50^\circ\text{ U}$ sepanjang $\Delta\lambda=60^\circ$ ke Timur: $\theta_i\approx 066{,}1^\circ$, $\theta_f\approx 113{,}9^\circ$, sehingga total perubahan haluan sebesar $+47{,}8^\circ$ ke kanan. Latihan: hitung $\Delta\theta$ untuk rute sebaliknya (ke Barat).</p>
  <h4>Batas Cakupan</h4><p>Perubahan kontinu sepanjang ortodrom; pemecahan menjadi segmen pendek dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan praktis perlunya waypoint berkala di laut/udara.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $350^\circ$ dan $010^\circ$ menjadi $-340^\circ$ alih-alih $+20^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Uji simetri untuk rute dua kota berlintang sama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji simetri untuk rute dua kota berlintang sama&rdquo; dalam rangkaian Menentukan Arah Akhir Lintasan (Final Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika $\phi_1=\phi_2$, maka $\theta_i + \theta_f = 180^\circ$ (arah Timur) atau $540^\circ$ (arah Barat).</p>
  <h4>Poin bahasan</h4><p>Simetri cermin terhadap meridian tengah $(\lambda_1+\lambda_2)/2$ yang sekaligus menjadi lokasi titik puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $\phi_1=\phi_2$ ke Timur: $\sin\theta_f = \sin\theta_i$ dan $\cos\theta_f = -\cos\theta_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat simetri ini sebagai verifikasi instan untuk semua latihan berlintang kembar [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\theta_i = 066{,}1^\circ$ ke Timur, simetri langsung memprediksi $\theta_f = 180^\circ - 67{,}5^\circ = 113{,}9^\circ$ tanpa menghitung ulang $\operatorname{atan2}$. Latihan: buktikan aturan $\theta_i + \theta_f = 540^\circ$ untuk rute ke Barat.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila kedua titik sama lintangnya.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung menuju pencarian bujur titik puncak Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\theta_i + \theta_f = 180^\circ$ untuk dua titik yang berbeda lintang.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan haluan dengan aturan Clairaut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Hubungan haluan dengan aturan Clairaut&rdquo; dalam rangkaian Menentukan Arah Akhir Lintasan (Final Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan invarian Clairaut $\cos\phi\sin\theta = \text{konstan}$ di sepanjang seluruh busur lingkaran besar.</p>
  <h4>Poin bahasan</h4><p>Konstanta $K = \cos\phi_1\sin\theta_i = \cos\phi_2\sin\theta_f$ bernilai sama di setiap titik ortodrom.</p>
  <h4>Definisi &amp; notasi</h4><p>$\cos\phi\sin\theta = \cos\phi_v$ (dengan $\phi_v$ lintang titik puncak di mana $\sin\theta=\pm 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hukum Clairaut untuk mengecek konsistensi pasangan $(\phi_1,\theta_i)$ dan $(\phi_2,\theta_f)$ secara instan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A (Jakarta–Singapura): $K_1=\cos(-6{,}20^\circ)\sin 338{,}1^\circ\approx -0{,}3740$ dan $K_2=\cos(1{,}35^\circ)\sin 338{,}0^\circ\approx -0{,}3745$ (cocok!). Latihan: verifikasi invarian Clairaut pada rute Jakarta–Tokyo.</p>
  <h4>Batas Cakupan</h4><p>Invarian bola murni; tidak mencakup bentuk elipsoid Clairaut.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar rumus paling elegan untuk Bab 7 (titik puncak).</p>
  <h4>Kesalahan umum</h4><p>Memakai $\sin\phi\cos\theta$ alih-alih $\cos\phi\sin\theta$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan singkat membedakan haluan awal, akhir, dan tengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan singkat membedakan haluan awal, akhir, dan tengah&rdquo; dalam rangkaian Menentukan Arah Akhir Lintasan (Final Bearing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembaca mampu menafsirkan ketiga nilai arah pada satu tabel rencana pelayaran.</p>
  <h4>Poin bahasan</h4><p>Pola perubahan monoton haluan saat melintasi lintang tinggi tanpa melewati ekuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan sepanjang lintasan: $\theta_i \to \theta_{\text{tengah}} \to \theta_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tiga baris ringkas lengkap dengan arah kompas kuadran dan cek invarian Clairaut [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute ($50^\circ\text{ U}, 0^\circ$) ke ($50^\circ\text{ U}, 60^\circ\text{ T}$), haluan berawal $066{,}1^\circ$, mendatar tepat $090{,}0^\circ$ di tengah ($30^\circ\text{ T}$), dan tiba di $113{,}9^\circ$. Latihan: jelaskan nilai haluan di tengah untuk rute ke arah Barat.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koordinat titik antara penuh dijelaskan pada Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan terpadu Bab 13 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira haluan tepat di titik tengah bujur selalu rata-rata $\frac{\theta_i+\theta_f}{2}$ saat kedua lintang berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Titik Puncak Lintasan (Vertex) dan Batas Lintang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempelajari cara menghitung lintang paling tinggi ($\phi_v$) dan bujur ($\lambda_v$) yang dicapai sebuah ortodrom—sangat penting bagi keselamatan pelayaran dari zona es.</p>
  <details>
  <summary><h3>A. Pengertian vertex dan hubungannya dengan Clairaut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Pengertian vertex dan hubungannya dengan Clairaut&rdquo; dalam rangkaian Titik Puncak Lintasan (Vertex) dan Batas Lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan titik puncak (vertex) sebagai titik lintang maksimum tempat busur lingkaran besar sejajar sementara dengan garis lintang ($\theta=090^\circ/270^\circ$).</p>
  <h4>Poin bahasan</h4><p>Substitusi $\sin\theta=\pm 1$ pada invarian Clairaut $\cos\phi\sin\theta = \cos\phi_v$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\cos\phi_v = |\cos\phi_1\sin\theta_i|$, dengan $\phi_v \in [0^\circ, 90^\circ]$ (dua vertex antipodal: utara dan selatan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $|\cos\phi_1\sin\theta_i|$ lalu ambil $\arccos$ untuk memperoleh lintang puncak maksimum [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Rute dari ($40^\circ\text{ U}, 0^\circ$) dengan haluan awal $045^\circ$: $\cos\phi_v = \cos 40^\circ\sin 45^\circ\approx 0{,}5417$, maka $\phi_v\approx 57{,}20^\circ\text{ U}$ (dan antipoda selatan $57{,}20^\circ\text{ S}$). Latihan: hitung $\phi_v$ jika haluan awal $060^\circ$ dari lintang $50^\circ\text{ U}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya lingkaran besar geometri ideal; batas laut es dibahas sebagai kendala di Subbab E.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung invarian Clairaut Bab 6/D.</p>
  <h4>Kesalahan umum</h4><p>Mengira vertex pasti selalu berada di dalam segmen rute antara $A$ dan $B$.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan selisih bujur menuju vertex ($\Delta\lambda_v$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan selisih bujur menuju vertex ($\Delta\lambda_v$)&rdquo; dalam rangkaian Titik Puncak Lintasan (Vertex) dan Batas Lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung posisi bujur titik puncak memakai aturan Napier pada segitiga kutub siku-siku $PV A$.</p>
  <h4>Poin bahasan</h4><p>Karena sudut di vertex $V$ tepat $90^\circ$, berlaku $\cos(\Delta\lambda_v) = \tan\phi_1\cot\phi_v$ atau $\tan(\Delta\lambda_v) = \frac{1}{\sin\phi_1\tan\theta_i}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_v = \lambda_1 + \Delta\lambda_v$ (normalisasi ke $(-180^\circ, +180^\circ]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai $\sin\phi_1$ dan tanda $\cos\theta_i$ untuk mengetahui apakah puncak berada di depan titik berangkat atau di belakang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A ($40^\circ\text{ U}, 0^\circ, \theta_i=045^\circ, \phi_v=57{,}20^\circ$): $\cos(\Delta\lambda_v)=\tan 40^\circ\cot 57{,}20^\circ\approx 0{,}5408 \to \Delta\lambda_v\approx 57{,}26^\circ\text{ T}$. Latihan: periksa apakah rute sepanjang $40^\circ$ ke Timur melewati vertex tersebut.</p>
  <h4>Batas Cakupan</h4><p>Khusus vertex di belahan bumi yang sama dengan titik awal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi koordinat $(\phi_v, \lambda_v)$.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah titik berangkat sedang menuju ke kutub ($\cos\theta_i \gt 0$ di utara) atau menjauhi kutub.</p>
  </details>
  <details>
  <summary><h3>C. Uji apakah vertex terletak di dalam atau di luar rute $AB$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji apakah vertex terletak di dalam atau di luar rute $AB$&rdquo; dalam rangkaian Titik Puncak Lintasan (Vertex) dan Batas Lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah lintang ekstrem sebenarnya dilalui kapal atau hanya jatuh pada perpanjangan busur lingkaran besar.</p>
  <h4>Poin bahasan</h4><p>Bandingkan tanda komponen Utara haluan awal ($\cos\theta_i$) dan haluan akhir ($\cos\theta_f$).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk belahan utara: vertex di dalam rute $\iff$ berangkat ke arah Utara ($\cos\theta_i \gt 0$) dan tiba ke arah Selatan ($\cos\theta_f \lt 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek perubahan tanda $x=\cos\theta$ di $A$ dan $B$ sebelum melaporkan lintang maksimum yang benar-benar ditempuh [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute ($50^\circ\text{ U}, 0^\circ$) ke ($50^\circ\text{ U}, 60^\circ\text{ T}$), $\theta_i=066{,}1^\circ$ ($\cos\gt 0$) dan $\theta_f=113{,}9^\circ$ ($\cos\lt 0$), sehingga vertex dilewati tepat di bujur $30^\circ\text{ T}$. Latihan: uji kondisi untuk rute yang melewati ekuator.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika titik berangkat/tiba tepat berada di vertex.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah lapor bahaya es saat vertex berada di luar jalur perjalanan.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan lintang puncak $\phi_v=78^\circ\text{ U}$ untuk pelayaran pendek tropis yang hanya berhenti di $15^\circ\text{ U}$.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung titik potong ekuator oleh lingkaran besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung titik potong ekuator oleh lingkaran besar&rdquo; dalam rangkaian Titik Puncak Lintasan (Vertex) dan Batas Lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan bujur $\lambda_0$ di mana busur ortodrom menyeberangi garis khatulistiwa ($\phi=0^\circ$).</p>
  <h4>Poin bahasan</h4><p>Hubungan geometri: titik potong ekuator selalu berjarak tepat $90^\circ$ bujur dari titik puncak (vertex).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_0 = (\lambda_v \pm 90^\circ)$ (dinormalisasi ke $(-180^\circ, +180^\circ]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan bujur vertex dulu lalu geser $\pm 90^\circ$ bujur; periksa haluan saat memotong ekuator bernilai $\arcsin(\pm\cos\phi_v)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab A–B ($\lambda_v = 57{,}26^\circ\text{ T}$), kedua titik potong ekuator berada di bujur $57{,}26^\circ - 90^\circ = 32{,}74^\circ\text{ B}$ dan $147{,}26^\circ\text{ T}$. Latihan: hitung lintasan sudut potong ekuator dari $\phi_v=57{,}20^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk lingkaran besar non-ekuator.</p>
  <h4>Keterkaitan</h4><p>Membantu pemetaan global dan transisi ke astronomi bola (Buku 24).</p>
  <h4>Kesalahan umum</h4><p>Menggeser $90^\circ$ pada nilai lintang alih-alih nilai bujur.</p>
  </details>
  <details>
  <summary><h3>E. Rute komposit ketika lintang puncak melebihi batas es</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Rute komposit ketika lintang puncak melebihi batas es&rdquo; dalam rangkaian Titik Puncak Lintasan (Vertex) dan Batas Lintang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rute gabungan (ortodrom $\to$ paralel batas $\to$ ortodrom) jika vertex memotong lintang terlarang seperti $60^\circ\text{ U}$.</p>
  <h4>Poin bahasan</h4><p>Prinsip rute komposit: berangkat menyinggung lintang batas $\phi_{\text{lim}}$ pada haluan $090^\circ/270^\circ$, melayar paralel, lalu turun menyinggung tujuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bujur singgung $\Delta\lambda_1$ dihitung dengan $\cos\Delta\lambda_1 = \tan\phi_1\cot\phi_{\text{lim}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rute komposit apabila $\phi_v \gt \phi_{\text{lim}}$ dan vertex berada di dalam segmen rute [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika batas aman es adalah $55^\circ\text{ U}$ namun ortodrom mencapai $62^\circ\text{ U}$, kapal menyinggung $55^\circ\text{ U}$ lalu menyusuri paralel $55^\circ\text{ U}$ hingga titik turun. Latihan: uraikan tiga segmen jarak total rute komposit secara simbolik.</p>
  <h4>Batas Cakupan</h4><p>Hanya konsep perutean standar tanpa prakiraan cuaca real-time.</p>
  <h4>Keterkaitan</h4><p>Aplikasi maritim klasik terpenting dari teori vertex.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis lurus memotong zona bahaya es hanya untuk menghemat beberapa puluh mil laut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Loxodrom (Rhumb Line) vs Ortodrom</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan lintasan berhaluan tetap (loxodrom/rhumb line) terhadap lintasan terpendek (ortodrom) dalam hal jarak, kemudahan kemudi, dan tampilan pada peta.</p>
  <details>
  <summary><h3>A. Definisi loxodrom dan sifat spiral menuju kutub</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Definisi loxodrom dan sifat spiral menuju kutub&rdquo; dalam rangkaian Loxodrom (Rhumb Line) vs Ortodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa garis berhaluan tetap memotong seluruh meridian pada sudut yang sama namun membentuk spiral logaritmik ke arah kutub.</p>
  <h4>Poin bahasan</h4><p>Mengapa loxodrom tampak lurus di peta Mercator tetapi lebih panjang daripada ortodrom di atas permukaan bola.</p>
  <h4>Definisi &amp; notasi</h4><p>Bantalan loxodrom $\theta_L$ konstan di seluruh titik perjalanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan tujuan: pilih loxodrom untuk kemudahan kemudi jarak pendek, pilih ortodrom untuk efisiensi jarak jauh [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Kapal yang terus berlayar pada haluan tetap $045^\circ$ dari ekuator akan berputar mengitari Kutub Utara tanpa pernah berhenti namun dengan panjang lintasan berhingga ($\pi R / (2\cos 45^\circ)$). Latihan: hitung panjang spiral total untuk haluan $060^\circ$ dari ekuator ke kutub.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat bola sempurna.</p>
  <h4>Keterkaitan</h4><p>Menjadi tandingan utama bagi ortodrom Bab 1–7.</p>
  <h4>Kesalahan umum</h4><p>Mengira garis lurus di peta Mercator adalah lintasan terpendek antara dua benua.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung bagian lintang (meridional parts) pada bola</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung bagian lintang (meridional parts) pada bola&rdquo; dalam rangkaian Loxodrom (Rhumb Line) vs Ortodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan proyeksi lintang teregang $\psi = \ln\tan\left(\frac{\pi}{4}+\frac{\phi}{2}\right)$ untuk rumus loxodrom eksak.</p>
  <h4>Poin bahasan</h4><p>Perhitungan $\Delta\psi = \psi_2 - \psi_1$; haluan loxodrom $\theta_L = \operatorname{atan2}(\Delta\lambda_{\text{rad}}, \Delta\psi)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi(\phi) = \ln\!\left(\tan\left(\frac{\pi}{4} + \frac{\phi_{\text{rad}}}{2}\right)\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta\psi$ dalam satuan radian menggunakan logaritma natural sebelum memanggil $\operatorname{atan2}$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\phi=0^\circ$, $\psi=0$; pada $\phi=45^\circ$, $\psi=\ln\tan(67{,}5^\circ)\approx 0{,}8814$; pada $\phi=60^\circ$, $\psi\approx 1{,}3170$. Latihan: hitung $\Delta\psi$ antara lintang $30^\circ\text{ U}$ dan $50^\circ\text{ U}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus meridional parts bola (bukan seri eksentrisitas elipsoid).</p>
  <h4>Keterkaitan</h4><p>Diperlukan untuk Subbab C dan perbandingan numerik Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\log_{10}$ alih-alih $\ln$ sehingga sudut haluan loxodrom meleset jauh.</p>
  </details>
  <details>
  <summary><h3>C. Rumus jarak loxodrom dan kasus sejajar lintang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Rumus jarak loxodrom dan kasus sejajar lintang&rdquo; dalam rangkaian Loxodrom (Rhumb Line) vs Ortodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang busur loxodrom eksak melalui $d_L = R\,\frac{|\Delta\phi_{\text{rad}}|}{\cos\theta_L}$ (atau $R|\Delta\lambda_{\text{rad}}|\cos\phi$ bila $\Delta\phi=0$).</p>
  <h4>Poin bahasan</h4><p>Penggunaan faktor skala $q = \Delta\phi / \Delta\psi$ untuk menghindari pembagian oleh $\cos 90^\circ=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_L = R\sqrt{\Delta\phi_{\text{rad}}^2 + (q\,\Delta\lambda_{\text{rad}})^2}$ dengan $q=\cos\phi$ saat $\Delta\phi=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tangani kasus $\Delta\phi=0$ (barat-timur murni) secara terpisah dengan $q=\cos\phi$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua titik di lintang $60^\circ\text{ U}$ dengan $\Delta\lambda=60^\circ$ memiliki jarak loxodrom $6371(\pi/3)(0{,}5)\approx 3.335{,}8\text{ km}$, dibanding jarak ortodrom $3.219{,}7\text{ km}$. Latihan: hitung jarak dan haluan loxodrom London–New York.</p>
  <h4>Batas Cakupan</h4><p>Model bola $R=6.371\text{ km}$.</p>
  <h4>Keterkaitan</h4><p>Menghasilkan angka pembanding eksak terhadap ortodrom Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai $d_L = R\Delta\phi / \cos\theta_L$ pada rute timur-barat murni lalu gagal pembagian nol.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan ambang jarak kapan ortodrom menghemat signifikan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan ambang jarak kapan ortodrom menghemat signifikan&rdquo; dalam rangkaian Loxodrom (Rhumb Line) vs Ortodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi persentase penghematan $(d_L - d_O)/d_L$ untuk rute pendek tropis vs rute panjang lintang tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada jarak $\lt 500\text{ NM}$ di lintang rendah, selisih kedua rute biasanya $\lt 1\text{ NM}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat (%) $= \frac{d_L - d_O}{d_L}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kedua jarak $d_O$ dan $d_L$ untuk membenarkan secara kuantitatif pilihan rute [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Rute Jakarta–Singapura ($\approx 904\text{ km}$) di sekitar ekuator memiliki selisih ortodrom vs loxodrom kurang dari $0{,}2\text{ km}$, sehingga loxodrom jauh lebih praktis! Latihan: bandingkan selisih untuk rute Sydney–Los Angeles.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanpa memperhitungkan angin jetstream.</p>
  <h4>Keterkaitan</h4><p>Menjadi pedoman praktis pada Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan perubahan haluan tiap derajat pada penyeberangan selat pendek.</p>
  </details>
  <details>
  <summary><h3>E. Aproksimasi ortodrom lewat rangkaian segmen loxodrom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Aproksimasi ortodrom lewat rangkaian segmen loxodrom&rdquo; dalam rangkaian Loxodrom (Rhumb Line) vs Ortodrom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana navigator membagi satu lintasan lingkaran besar menjadi 5–10 segmen pendek berhaluan tetap (waypoint).</p>
  <h4>Poin bahasan</h4><p>Setiap segmen pendek antara waypoint dihitung sebagai loxodrom sehingga juru mudi cukup menjaga haluan konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Total jarak segmen: $d_O \le \sum d_{L,k} \le d_L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan titik waypoint tiap selang $\Delta\lambda=5^\circ$ atau $10^\circ$ menggunakan Bab 10, lalu hubungkan dengan loxodrom [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi rute London–New York ($\Delta\lambda\approx 74^\circ$) menjadi 7 segmen loxodrom memangkas kelebihan jarak dari ratusan kilometer menjadi kurang dari $3\text{ km}$. Latihan: jelaskan trade-off jumlah waypoint terhadap beban kerja navigasi.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koordinat waypoint terinci dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori murni dengan praktik kokpit dan anjungan kapal.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan waypoint dengan interval terlalu lebar di dekat lintang tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Peta, Proyeksi, dan Bentuk Jalur Pelayaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis bagaimana berbagai proyeksi peta—Mercator, Gnomonik, Azimuthal Equidistant, dan Silinder—menggambarkan busur lingkaran besar.</p>
  <details>
  <summary><h3>A. Sifat peta Mercator dan distorsi kutub</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Sifat peta Mercator dan distorsi kutub&rdquo; dalam rangkaian Peta, Proyeksi, dan Bentuk Jalur Pelayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa proyeksi Mercator bersifat konformal (sudut benar) sehingga loxodrom lurus, tetapi membesarkan area lintang tinggi sebesar $\sec^2\phi$.</p>
  <h4>Poin bahasan</h4><p>Faktor pembesaran skala linier $\sec\phi$; ketidakmungkinan menampilkan Kutub Utara/Selatan ($\sec 90^\circ=\infty$).</p>
  <h4>Definisi &amp; notasi</h4><p>Skala lokal Mercator $s(\phi) = s_0\sec\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta Mercator untuk membaca arah kompas lokal, tetapi jangan pernah mengukur jarak antar lintang jauh dengan satu skala tunggal [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintang $60^\circ$, faktor skala linier adalah $2\times$ dan distorsi luas $4\times$ lipat dibandingkan ekuator. Latihan: hitung faktor pembesaran panjang dan luas pada lintang $75^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis proyeksi matematis dasar tanpa rumus kartografi elipsoid.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara visual fenomena Bab 1/B dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak lintang $60^\circ$ memakai batang skala yang terletak di garis ekuator.</p>
  </details>
  <details>
  <summary><h3>B. Proyeksi Gnomonik tempat ortodrom tampak lurus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Proyeksi Gnomonik tempat ortodrom tampak lurus&rdquo; dalam rangkaian Peta, Proyeksi, dan Bentuk Jalur Pelayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal proyeksi gnomonik (pusat proyeksi di inti bumi) sebagai satu-satunya proyeksi di mana seluruh lingkaran besar tergambar sebagai garis lurus.</p>
  <h4>Poin bahasan</h4><p>Pemindahan titik potong lintang–bujur dari peta gnomonik ke peta Mercator untuk memperoleh waypoint pelayaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh busur lingkaran besar $\to$ ruas garis lurus di peta gnomonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis lurus dari $A$ ke $B$ pada peta gnomonik, catat koordinat tiap perpotongan meridian, lalu plot ke peta Mercator [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah klasik navigasi: pada peta gnomonik Atlantik Utara, garis lurus New York–London memotong meridian $50^\circ\text{ B}, 40^\circ\text{ B}, 30^\circ\text{ B}$ dan langsung menghasilkan waypoint rute. Latihan: jelaskan mengapa peta gnomonik tidak dapat menampilkan seluruh belahan bumi sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi gnomonik sangat mendistorsi sudut dan luas di tepi peta.</p>
  <h4>Keterkaitan</h4><p>Menjembatani metode grafis klasik dan komputasi digital Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Membaca sudut bantalan langsung dari peta gnomonik menggunakan busur derajat.</p>
  </details>
  <details>
  <summary><h3>C. Proyeksi Azimuthal Equidistant (pusat jarak sejati)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Proyeksi Azimuthal Equidistant (pusat jarak sejati)&rdquo; dalam rangkaian Peta, Proyeksi, dan Bentuk Jalur Pelayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peta berpusat di titik pengamat $A$ di mana jarak dan arah awal ke setiap kota lain terbaca akurat secara radial.</p>
  <h4>Poin bahasan</h4><p>Kegunaan peta ini bagi navigasi udara, antena radio, dan pemetaan arah kiblat global.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak dari pusat peta ke titik mana pun sebanding langsung dengan $d_O$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai proyeksi ini bila seluruh analisis berpusat pada satu titik asal tetap [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peta Azimuthal Equidistant berpusat di Jakarta, lingkaran-lingkaran konsentris tiap $2.000\text{ km}$ langsung menunjukkan kota dalam jangkauan pesawat. Latihan: sebutkan dua kelemahan peta ini untuk rute antar dua titik yang sama-sama jauh dari pusat.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan sifat geometris utama.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk memvisualisasikan jangkauan Bab 15 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak antara dua kota tepi peta tetap akurat diukur dengan penggaris lurus.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan konformal, ekuidistan, dan ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Perbandingan konformal, ekuidistan, dan ekuivalen&rdquo; dalam rangkaian Peta, Proyeksi, dan Bentuk Jalur Pelayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel ringkas sifat terjaga dan sifat terdistorsi pada tiga proyeksi utama navigasi.</p>
  <h4>Poin bahasan</h4><p>Tidak ada satu peta datar yang sekaligus menjaga sudut, jarak, luas, dan kelurusan ortodrom (Teorema Egregium Gauss secara intuitif).</p>
  <h4>Definisi &amp; notasi</h4><p>Mercator (sudut/loxodrom), Gnomonik (ortodrom lurus), Azimuthal Equidistant (jarak dari pusat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih peta sesuai pertanyaan navigasi: jarak, haluan, atau visualisasi rute [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghitung jarak dan arah secara presisi tanpa distorsi peta sama sekali, gunakan rumus trigonometri sferis Bab 4–6. Latihan: pilihkan proyeksi paling cocok untuk 3 kebutuhan operasional penerbangan.</p>
  <h4>Batas Cakupan</h4><p>Teorema Egregium disebut hanya secara konseptual tanpa pembuktian geometri diferensial.</p>
  <h4>Keterkaitan</h4><p>Menutup blok teori peta sebelum tabel rute komputasional Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mencari satu proyeksi peta datar bebas seluruh distorsi untuk seluruh permukaan bumi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca skala lintang vs bujur pada peta</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan membaca skala lintang vs bujur pada peta&rdquo; dalam rangkaian Peta, Proyeksi, dan Bentuk Jalur Pelayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pengecekan cepat rasio panjang $1^\circ$ bujur terhadap $1^\circ$ lintang di berbagai wilayah dunia.</p>
  <h4>Poin bahasan</h4><p>Pada bola bumi, $1^\circ$ lintang selalu $\approx 60\text{ NM}$, sedangkan $1^\circ$ bujur bernilai $60\cos\phi\text{ NM}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{1 derajat bujur}} = 60\cos\phi\text{ NM}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Di peta Mercator, selalu gunakan skala lintang di sisi kanan/kiri sejajar posisi kapal saat mengukur jarak pendek [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lintang $60^\circ$, panjang $1^\circ$ bujur tepat setengah panjang $1^\circ$ lintang ($30\text{ NM}$). Latihan: hitung panjang $1^\circ$ bujur dalam km pada lintang Jakarta ($6{,}2^\circ\text{ S}$) dan London ($51{,}5^\circ\text{ U}$).</p>
  <h4>Batas Cakupan</h4><p>Skala pendek lokal saja.</p>
  <h4>Keterkaitan</h4><p>Membantu pengecekan kewajaran angka pada Bab 12 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $111\text{ km}$ per derajat bujur pada lintang $50^\circ$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tabel Rute dan Titik Antara (Waypoint)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan algoritma penyusunan waypoint sepanjang busur lingkaran besar menggunakan interpolasi bola (slerp) dan koordinat titik tengah.</p>
  <details>
  <summary><h3>A. Menentukan titik tengah tepat antara dua lokasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan titik tengah tepat antara dua lokasi&rdquo; dalam rangkaian Tabel Rute dan Titik Antara (Waypoint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung koordinat titik tengah busur lingkaran besar menggunakan penjumlahan vektor satuan 3D.</p>
  <h4>Poin bahasan</h4><p>Rata-rata vektor $\vec{m} = \hat{r}_1 + \hat{r}_2$ lalu normalisasi kembali ke lintang–bujur.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_m = \operatorname{atan2}(z_1+z_2, \sqrt{(x_1+x_2)^2+(y_1+y_2)^2})$, $\lambda_m = \operatorname{atan2}(y_1+y_2, x_1+x_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus ini alih-alih rata-rata aritmetika $(\phi_1+\phi_2)/2$ yang melenceng ke arah ekuator [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ($50^\circ\text{ U}, 0^\circ$) dan ($50^\circ\text{ U}, 60^\circ\text{ T}$), titik tengah aritmetika tetap $50^\circ\text{ U}$, sedangkan titik tengah ortodrom sesungguhnya naik ke $\phi_m\approx 54{,}0^\circ\text{ U}$! Latihan: hitung titik tengah rute Jakarta–Tokyo.</p>
  <h4>Batas Cakupan</h4><p>Gagal hanya untuk titik tepat antipoda di mana $\hat{r}_1+\hat{r}_2=\vec{0}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembagian rute berulang (rekursif).</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan bujur $170^\circ\text{ T}$ dan $-170^\circ\text{ B}$ menjadi $0^\circ$ di Greenwich alih-alih $180^\circ$ di Pasifik.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi titik pada fraksi jarak $f \in [0, 1]$ (slerp)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Interpolasi titik pada fraksi jarak $f \in [0, 1]$ (slerp)&rdquo; dalam rangkaian Tabel Rute dan Titik Antara (Waypoint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan koordinat pesawat atau kapal setelah menempuh fraksi $f$ dari total jarak sudut $\Delta\sigma$.</p>
  <h4>Poin bahasan</h4><p>Bobot bola $a=\frac{\sin((1-f)\Delta\sigma)}{\sin\Delta\sigma}$ dan $b=\frac{\sin(f\Delta\sigma)}{\sin\Delta\sigma}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\vec{p}(f) = a\,\hat{r}_1 + b\,\hat{r}_2$, lalu konversi kembali ke $(\phi, \lambda)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\Delta\sigma$ dari haversine, evaluasi $a,b$ untuk $f=0{,}2; 0{,}4; 0{,}6; 0{,}8$, lalu susun tabel waypoint [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute berjarak sudut $60^\circ$, fraksi $f=0{,}5$ memberi bobot $a=b=\sin 30^\circ/\sin 60^\circ\approx 0{,}5774$ sehingga vektor hasil tepat berpanjang $1$. Latihan: hitung bobot $(a,b)$ untuk $f=0{,}25$ pada $\Delta\sigma=80^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Mensyaratkan $\Delta\sigma \in (0, \pi)$ agar $\sin\Delta\sigma \gt 0$.</p>
  <h4>Keterkaitan</h4><p>Algoritma standar di balik peta pelacakan penerbangan modern.</p>
  <h4>Kesalahan umum</h4><p>Memakai interpolasi linear $(1-f)\hat{r}_1 + f\hat{r}_2$ tanpa bobot sinus sehingga laju sudut tidak seragam.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung titik tujuan dari titik awal, haluan, dan jarak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung titik tujuan dari titik awal, haluan, dan jarak&rdquo; dalam rangkaian Tabel Rute dan Titik Antara (Waypoint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan masalah navigasi maju (forward/direct problem): diketahui $(\phi_1,\lambda_1)$, $\theta_i$, dan jarak $d$.</p>
  <h4>Poin bahasan</h4><p>Rumus $\phi_2 = \arcsin(\sin\phi_1\cos\delta + \cos\phi_1\sin\delta\cos\theta_i)$ dengan $\delta = d/R$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_2 = \lambda_1 + \operatorname{atan2}(\sin\theta_i\sin\delta\cos\phi_1, \cos\delta - \sin\phi_1\sin\phi_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah $d$ ke sudut radian $\delta=d/R$, hitung $\phi_2$ lebih dulu, baru hitung $\lambda_2$ dan normalisasi $(-180^\circ, 180^\circ]$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Berangkat dari ($0^\circ, 0^\circ$) pada haluan $090^\circ$ sejauh $1.112\text{ km}$ ($\delta\approx 10^\circ$): $\phi_2=0^\circ, \lambda_2\approx 10{,}0^\circ\text{ T}$. Latihan: hitung posisi akhir jika berangkat dari Jakarta pada haluan $045^\circ$ sejauh $1.000\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Model bola sempurna $R=6.371\text{ km}$.</p>
  <h4>Keterkaitan</h4><p>Berguna pada pelacakan dead reckoning dan penentuan jangkauan radar.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah jarak kilometer menjadi sudut radian $\delta=d/R$.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun tabel waypoint per interval bujur tetap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun tabel waypoint per interval bujur tetap&rdquo; dalam rangkaian Tabel Rute dan Titik Antara (Waypoint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lintang $\phi$ tempat ortodrom memotong garis meridian $\lambda$ yang dipilih (misalnya tiap $10^\circ$).</p>
  <h4>Poin bahasan</h4><p>Dari dua titik $(A, B)$ dan titik puncak $(\phi_v, \lambda_v)$, berlaku $\tan\phi = \tan\phi_v\cos(\lambda - \lambda_v)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi(\lambda) = \arctan(\tan\phi_v\cos(\lambda - \lambda_v))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung vertex sekali saja, lalu evaluasi $\phi(\lambda)$ secara cepat untuk setiap meridian bulat sepanjang rute [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\phi_v=57{,}20^\circ\text{ U}$ dan $\lambda_v=57{,}26^\circ\text{ T}$: di meridian $\lambda=30^\circ\text{ T}$, $\tan\phi = \tan 57{,}20^\circ\cos(-27{,}26^\circ)\approx 1{,}379 \to \phi\approx 54{,}05^\circ\text{ U}$. Latihan: isi 4 titik meridian antara $10^\circ\text{ T}$ dan $40^\circ\text{ T}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila rute tepat sepanjang meridian.</p>
  <h4>Keterkaitan</h4><p>Standar klasik tabel rencana pelayaran kapal samudra [S3].</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\sin(\lambda-\lambda_v)$ alih-alih $\cos(\lambda-\lambda_v)$.</p>
  </details>
  <details>
  <summary><h3>E. Format baku tabel rencana lintasan navigasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Format baku tabel rencana lintasan navigasi&rdquo; dalam rangkaian Tabel Rute dan Titik Antara (Waypoint).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengintegrasikan waypoint, jarak antar-segmen, jarak kumulatif, dan haluan awal tiap segmen dalam satu tabel siap pakai.</p>
  <h4>Poin bahasan</h4><p>Kolom wajib: No. Waypoint | Lintang | Bujur | Jarak Segmen (NM/km) | Jarak Sisa | Haluan Loxodrom.</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan cek: $\sum d_{\text{segmen}} = d_{\text{total}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel terurut dari titik berangkat hingga tiba, lengkap dengan verifikasi jumlah jarak kumulatif [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel 5 titik dari Jakarta ke Tokyo memuat 4 segmen jarak dan perubahan haluan bertahap ke Timur Laut. Latihan: rancang template kolom tabel serupa untuk pelayaran 1.500 NM.</p>
  <h4>Batas Cakupan</h4><p>Tidak memuat kolom perkiraan konsumsi bahan bakar aktual maskapai.</p>
  <h4>Keterkaitan</h4><p>Dipakai penuh pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencantumkan haluan ortodrom tanpa menandai apakah kemudi memakai segmen loxodrom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Umum dalam Navigasi Lingkaran Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling sering muncul dalam pemodelan koordinat bumi, pemilihan rumus jarak, dan pembacaan bantalan.</p>
  <details>
  <summary><h3>A. Salah tanda lintang Selatan dan bujur Barat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Salah tanda lintang Selatan dan bujur Barat&rdquo; dalam rangkaian Kesalahan Umum dalam Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan lonjakan kesalahan ribuan kilometer akibat lupa memberi tanda negatif pada koordinat S atau B.</p>
  <h4>Poin bahasan</h4><p>Contoh tandingan menghitung jarak Jakarta–Sydney jika Jakarta ditulis $+6{,}2^\circ$ alih-alih $-6{,}2^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>U ($+$), S ($-$); T ($+$), B ($-$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang koordinat soal dalam format numerik bertanda sebelum mulai menekan kalkulator [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Menukar Jakarta $-6{,}2^\circ$ menjadi $+6{,}2^\circ$ saat mengukur ke Singapura ($+1{,}35^\circ$) menggeser jarak dari $\approx 904\text{ km}$ menjadi $\approx 636\text{ km}$ (meleset $267\text{ km}$!). Latihan: deteksi salah tanda pada dua tabel perhitungan rute.</p>
  <h4>Batas Cakupan</h4><p>Hanya audit input koordinat.</p>
  <h4>Keterkaitan</h4><p>Menegakkan kembali aturan Bab 2/A.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai bujur Barat sebagai positif ketika menyalin dari tabel kota dunia.</p>
  </details>
  <details>
  <summary><h3>B. Lupa mengonversi derajat ke radian pada fungsi trigonometri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Lupa mengonversi derajat ke radian pada fungsi trigonometri&rdquo; dalam rangkaian Kesalahan Umum dalam Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan satuan sudut saat menggunakan rumus haversine atau hukum kosinus di spreadsheet/skrip.</p>
  <h4>Poin bahasan</h4><p>Hampir seluruh bahasa pemrograman dan Excel memakai radian untuk `SIN`, `COS`, dan `ATAN2`.</p>
  <h4>Definisi &amp; notasi</h4><p>$d = R \cdot \text{sudut dalam radian}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan uji satuan baku (`Jakarta–Singapura ≈ 903 km`) tiap kali membuat skrip atau lembar hitung baru [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Kesalahan lupa mengalikan $\Delta\sigma=8{,}12^\circ$ dengan $\pi/180$ menghasilkan jarak $6371 \times 8{,}12 = 51.732\text{ km}$ (melebihi keliling bumi!). Latihan: periksa apakah rumus spreadsheet Anda memakai `RADIANS()`.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan galat satuan perangkat lunak/kalkulator.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan magnitudo di Bab 12–18.</p>
  <h4>Kesalahan umum</h4><p>Melihat angka jarak melebihi $20.015\text{ km}$ namun tidak segera curiga.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan jarak garis lurus peta datar (Pythagoras)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menggunakan jarak garis lurus peta datar (Pythagoras)&rdquo; dalam rangkaian Kesalahan Umum dalam Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan seberapa besar galat rumus $\sqrt{\Delta\phi^2+\Delta\lambda^2}\cdot 111$ pada lintang menengah dan tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada lintang $60^\circ$, panjang $1^\circ$ bujur hanya separuh $1^\circ$ lintang sehingga Pythagoras melebih-lebihkan jarak.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat membesar seiring $\cos\phi$ mengecil dan saat melintasi bujur jauh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hentikan pemakaian Pythagoras koordinat mentah kecuali jarak sangat pendek ($\lt 10\text{ km}$) dengan koreksi $\cos\bar{\phi}$ [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ($60^\circ\text{ U}, 0^\circ$) ke ($60^\circ\text{ U}, 30^\circ\text{ T}$): Pythagoras mentah memberi $30\times 111{,}2 = 3.336\text{ km}$, padahal jarak ortodrom sebenarnya hanya $\approx 1.654\text{ km}$ (meleset lebih dari $100\%$!). Latihan: hitung persen galat untuk lintang $45^\circ$ dengan $\Delta\lambda=20^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup rumus proyeksi bidang lokal UTM.</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan memakai Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bumi datar berlaku cukup akurat pada skala antarprovinsi atau antarnegara.</p>
  </details>
  <details>
  <summary><h3>D. Salah menangani arah balik dan lompatan meridian $180^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Salah menangani arah balik dan lompatan meridian $180^\circ$&rdquo; dalam rangkaian Kesalahan Umum dalam Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi kekeliruan saat menghitung selisih bujur rute Pasifik tanpa normalisasi ke $[-180^\circ, 180^\circ]$.</p>
  <h4>Poin bahasan</h4><p>Efek lompatan dari $+179^\circ$ ke $-179^\circ$: jarak nyata $2^\circ$, bukan $358^\circ$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi wajib: $\Delta\lambda = ((\lambda_2 - \lambda_1 + 540^\circ) \bmod 360^\circ) - 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu formula modulo universal tersebut dalam setiap perhitungan otomatis [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Antara ($0^\circ, 179^\circ\text{ T}$) dan ($0^\circ, 179^\circ\text{ B}$), selisih mentah $-358^\circ$ harus diubah menjadi $+2^\circ$ ($\approx 222\text{ km}$ ke Timur). Latihan: uji formula modulo pada tiga pasang titik Pasifik.</p>
  <h4>Batas Cakupan</h4><p>Khusus garis batas tanggal bujur $\pm 180^\circ$.</p>
  <h4>Keterkaitan</h4><p>Mencegah bug rute panjang pada Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Memakai fungsi absolut `abs(lon2 - lon1)` yang tetap menghasilkan $358^\circ$.</p>
  </details>
  <details>
  <summary><h3>E. Menukar argumen `(y, x)` pada fungsi `atan2`</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menukar argumen `(y, x)` pada fungsi `atan2`&rdquo; dalam rangkaian Kesalahan Umum dalam Navigasi Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan gejala terputarnya arah haluan sebesar $90^\circ$ atau pencerminan Timur–Utara akibat salah urutan argumen.</p>
  <h4>Poin bahasan</h4><p>Standar matematika `atan2(y, x)` diukur dari sumbu-$x$, sedangkan navigasi diukur searah jarum jam dari Utara.</p>
  <h4>Definisi &amp; notasi</h4><p>Navigasi: `atan2(sin(dlon)*cos(lat2), cos(lat1)*sin(lat2)-sin(lat1)*cos(lat2)*cos(dlon))`.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji cepat dengan titik tepat di sebelah Timur ($\phi_1=\phi_2=0, \Delta\lambda=+10^\circ$): wajib keluar $090^\circ$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika argumen tertukar, perjalanan ke Timur justru mengeluarkan $000^\circ$ (Utara!). Latihan: buat 4 kasus uji arah mata angin utama ($000^\circ, 090^\circ, 180^\circ, 270^\circ$).</p>
  <h4>Batas Cakupan</h4><p>Konvensi kode bervariasi antar bahasa (Excel `ATAN2(x, y)` kebalikan dari Python `math.atan2(y, x)`!).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan ketelitian penuh memasuki Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Menyalin urutan argumen Python langsung ke Excel tanpa menukar posisi kedua argumennya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Latihan Terstruktur Perhitungan Jarak Lingkaran Besar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan berjenjang menghitung jarak dalam km dan NM melintasi rute domestik, regional, lintang tinggi, hingga lintas ekuator.</p>
  <details>
  <summary><h3>A. Latihan jarak regional pendek dan menengah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan jarak regional pendek dan menengah&rdquo; dalam rangkaian Latihan Terstruktur Perhitungan Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konsistensi konversi tanda, radian, dan hasil km/NM pada rute Asia Tenggara.</p>
  <h4>Poin bahasan</h4><p>Perhitungan memakai rumus haversine dan perbandingan terhadap hukum kosinus sferis.</p>
  <h4>Definisi &amp; notasi</h4><p>$R=6.371\text{ km}$, $1\text{ NM}=1{,}852\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan tiap pasang kota dalam km dan mil laut, lalu bandingkan dengan peta atlas [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Rute Jakarta ($-6{,}20^\circ, 106{,}85^\circ$) ke Denpasar ($-8{,}65^\circ, 115{,}22^\circ$) berjarak $\approx 962\text{ km}$ ($520\text{ NM}$). Latihan mandiri: hitung jarak Surabaya ($-7{,}25^\circ, 112{,}75^\circ$) ke Makassar ($-5{,}14^\circ, 119{,}42^\circ$) dan Medan ke Singapura.</p>
  <h4>Batas Cakupan</h4><p>Model bola $R=6.371\text{ km}$; bukan jarak jalan darat.</p>
  <h4>Keterkaitan</h4><p>Latihan operasional Bab 4/A–B.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan koordinat kota menjadi bilangan bulat sehingga jarak meleset puluhan kilometer.</p>
  </details>
  <details>
  <summary><h3>B. Latihan jarak antarbenua melintasi belahan bumi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan jarak antarbenua melintasi belahan bumi&rdquo; dalam rangkaian Latihan Terstruktur Perhitungan Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguatkan ketelitian tanda lintang berlawanan (U vs S) dan bujur berlawanan (T vs B).</p>
  <h4>Poin bahasan</h4><p>Rute lintas ekuator dan melintasi meridian Greenwich ($0^\circ$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda$ dihitung hati-hati di sekitar $0^\circ$ dan $\pm 180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji silang jarak memakai vektor satuan 3D (Bab 4/D) agar salah tanda segera terlihat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rute London ($51{,}51^\circ\text{ U}, 0{,}13^\circ\text{ B}$) ke New York ($40{,}71^\circ\text{ U}, 74{,}01^\circ\text{ B}$) berjarak $\approx 5.570\text{ km}$ ($3.008\text{ NM}$). Latihan: hitung jarak Jakarta ke London dan Sydney ke Cape Town.</p>
  <h4>Batas Cakupan</h4><p>Asumsi bumi bulat ideal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan penerbangan antarbenua Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $74{,}01^\circ$ dengan $-0{,}13^\circ$ secara keliru sehingga menganggap keduanya satu tanda.</p>
  </details>
  <details>
  <summary><h3>C. Latihan rute melintasi garis tanggal internasional ($180^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan rute melintasi garis tanggal internasional ($180^\circ$)&rdquo; dalam rangkaian Latihan Terstruktur Perhitungan Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan normalisasi $\Delta\lambda$ berjalan benar untuk seluruh rute lintas Samudra Pasifik.</p>
  <h4>Poin bahasan</h4><p>Penerapan formula modulo $\Delta\lambda$ sebelum memasukkan ke rumus haversine.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\lambda \in [-180^\circ, +180^\circ]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah jarak hasil kurang dari setengah keliling bumi ($20.015\text{ km}$) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Rute Tokyo ($35{,}68^\circ\text{ U}, 139{,}77^\circ\text{ T}$) ke Honolulu ($21{,}31^\circ\text{ U}, 157{,}86^\circ\text{ B}$): $\Delta\lambda=+62{,}37^\circ$ (bukan $-297{,}63^\circ$), jarak $\approx 6.198\text{ km}$ ($3.347\text{ NM}$). Latihan: hitung jarak Auckland ke Los Angeles.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan hari/tanggal waktu lokal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2/C dan 11/D.</p>
  <h4>Kesalahan umum</h4><p>Memilih busur panjang Pasifik tanpa normalisasi sudut.</p>
  </details>
  <details>
  <summary><h3>D. Latihan jarak sangat pendek dan kestabilan haversine</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan jarak sangat pendek dan kestabilan haversine&rdquo; dalam rangkaian Latihan Terstruktur Perhitungan Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati presisi sub-meter rumus haversine pada dua titik berjarak ratusan meter hingga beberapa kilometer.</p>
  <h4>Poin bahasan</h4><p>Perbandingan kestabilan desimal antara haversine vs hukum kosinus pada sudut sangat kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\sigma \ll 1\text{ rad}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kalkulator/skrip presisi ganda dan laporkan hingga 1 desimal meter [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pelampung berjarak $\Delta\phi=0{,}002^\circ, \Delta\lambda=0{,}002^\circ$ di ekuator memiliki jarak $\approx 314{,}5\text{ m}$. Latihan: bandingkan hasil pada lintang $60^\circ\text{ U}$ (diharapkan lebih pendek karena penyempitan bujur).</p>
  <h4>Batas Cakupan</h4><p>Diabaikannya koreksi elipsoid untuk jarak lokal sub-kilometer.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan keunggulan praktis Bab 4/B.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan nilai $\cos\Delta\sigma$ di kalkulator hingga lima angka sehingga jarak menjadi nol.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan jarak ortodrom vs loxodrom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan membandingkan jarak ortodrom vs loxodrom&rdquo; dalam rangkaian Latihan Terstruktur Perhitungan Jarak Lingkaran Besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase penghematan jarak lingkaran besar pada tiga lintang berbeda ($0^\circ, 30^\circ, 60^\circ$).</p>
  <h4>Poin bahasan</h4><p>Peningkatan penghematan seiring bertambahnya lintang dan selisih bujur.</p>
  <h4>Definisi &amp; notasi</h4><p>Hemat $= d_L - d_O$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel tiga baris yang membandingkan $d_O$, $d_L$, selisih (km), dan persen penghematan [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\Delta\lambda=60^\circ$: di ekuator hemat $0\text{ km}$; di lintang $30^\circ$ hemat $\approx 93\text{ km}$; di lintang $60^\circ$ hemat $\approx 116\text{ km}$. Latihan: hitung penghematan untuk $\Delta\lambda=90^\circ$ pada ketiga lintang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan murni geometris tanpa pengaruh angin.</p>
  <h4>Keterkaitan</h4><p>Menguatkan pemahaman Bab 8/C–D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan penghematan jarak selalu terbesar di garis ekuator.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terstruktur Penentuan Arah dan Bantalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan haluan awal, haluan akhir, perubahan belok total, dan titik puncak (vertex) pada beragam orientasi geografis.</p>
  <details>
  <summary><h3>A. Latihan haluan awal di keempat kuadran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan haluan awal di keempat kuadran&rdquo; dalam rangkaian Latihan Terstruktur Penentuan Arah dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih akurasi fungsi $\operatorname{atan2}(y, x)$ untuk rute ke arah Timur Laut, Tenggara, Barat Daya, dan Barat Laut.</p>
  <h4>Poin bahasan</h4><p>Empat rute uji dari satu titik asal menuju empat penjuru kuadran berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_i \in [000^\circ, 360^\circ)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda $y$ (Timur $+$, Barat $-$) dan $x$ (Utara $+$, Selatan $-$) sebelum membaca hasil sudut [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari Jakarta ($-6{,}20^\circ, 106{,}85^\circ$) ke Tokyo ($35{,}68^\circ, 139{,}77^\circ$): $y\gt 0, x\gt 0$, haluan awal $\approx 034{,}0^\circ$ (Timur Laut). Latihan: hitung haluan awal dari Jakarta ke Sydney, Cape Town, dan Banda Aceh.</p>
  <h4>Batas Cakupan</h4><p>Hanya Utara sejati (true bearing).</p>
  <h4>Keterkaitan</h4><p>Latihan langsung Bab 5/A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penambahan $360^\circ$ ketika keluaran $\operatorname{atan2}$ bernilai negatif.</p>
  </details>
  <details>
  <summary><h3>B. Latihan haluan akhir dan total perubahan arah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan haluan akhir dan total perubahan arah&rdquo; dalam rangkaian Latihan Terstruktur Penentuan Arah dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\theta_f$ lewat pembalikan haluan $B\to A$ lalu menentukan besar dan arah belok total $\Delta\theta$.</p>
  <h4>Poin bahasan</h4><p>Konvensi tanda: belok kanan (searah jarum jam) positif, belok kiri negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>$\theta_f = (\theta_i(B\to A) + 180^\circ) \bmod 360^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu konfirmasi hasil memakai invarian Clairaut $\cos\phi_1\sin\theta_i = \cos\phi_2\sin\theta_f$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute London ke New York: haluan awal $\approx 288{,}3^\circ$ (Barat-Barat Laut), haluan tiba $\approx 231{,}2^\circ$ (Barat Daya), belok kiri $\approx 57{,}1^\circ$ sepanjang penerbangan! Latihan: hitung $\theta_i, \theta_f, \Delta\theta$ untuk rute New York ke London.</p>
  <h4>Batas Cakupan</h4><p>Arah matematis murni di atas bola.</p>
  <h4>Keterkaitan</h4><p>Mempraktikkan langsung Bab 6/A–D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap haluan akhir sama dengan haluan awal ditambah $180^\circ$.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menentukan koordinat vertex (titik puncak)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan menentukan koordinat vertex (titik puncak)&rdquo; dalam rangkaian Latihan Terstruktur Penentuan Arah dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan lintang maksimum $\phi_v$, bujur $\lambda_v$, dan menguji apakah vertex benar dilalui di dalam segmen rute.</p>
  <h4>Poin bahasan</h4><p>Penggunaan $\cos\phi_v = |\cos\phi_1\sin\theta_i|$ dan uji tanda $\cos\theta_i$ vs $\cos\theta_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_v \in [0^\circ, 90^\circ]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nyatakan secara tegas apakah vertex berstatus 'DI DALAM RUTE' atau 'DI LUAR RUTE' [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute London–New York ($\theta_i\approx 288{,}3^\circ, \theta_f\approx 231{,}2^\circ$): $\cos\phi_v = \cos 51{,}51^\circ\sin 288{,}3^\circ$ memberi $\phi_v\approx 53{,}79^\circ\text{ U}$ (DI DALAM RUTE, sebab $\cos\theta_i \gt 0$ dan $\cos\theta_f \lt 0$). Latihan: hitung vertex rute Tokyo–San Francisco.</p>
  <h4>Batas Cakupan</h4><p>Khusus vertex belahan bumi utara/selatan yang dilalui rute.</p>
  <h4>Keterkaitan</h4><p>Latihan langsung Bab 7/A–C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil nilai mutlak saat menghitung $\cos\phi_v$ pada haluan arah Barat ($\sin\theta_i \lt 0$).</p>
  </details>
  <details>
  <summary><h3>D. Latihan masalah navigasi maju (dead reckoning)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan masalah navigasi maju (dead reckoning)&rdquo; dalam rangkaian Latihan Terstruktur Penentuan Arah dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi posisi baru $(\phi_2,\lambda_2)$ setelah menempuh jarak $d$ pada haluan awal tertentu.</p>
  <h4>Poin bahasan</h4><p>Aplikasi rumus forward problem Bab 10/C untuk pelacakan kapal/pesawat tiap jam.</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta = d/R$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi jawaban dengan menghitung kembali jarak haversine antara titik awal dan titik prediksi (wajib sama dengan $d$) [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Kapal meninggalkan ($10^\circ\text{ U}, 110^\circ\text{ T}$) pada haluan $060^\circ$ sejauh $556\text{ km}$ ($\delta\approx 5{,}0^\circ$): posisi prediksi sekitar ($12{,}46^\circ\text{ U}, 114{,}43^\circ\text{ T}$). Latihan: lakukan verifikasi jarak balik haversine dan uji satu langkah lagi sejauh $500\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa koreksi arus laut atau angin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10/C dengan verifikasi Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengubah lintang dengan $d\cos\theta/111$ lalu lupa membagi pergeseran bujur oleh $\cos\phi$.</p>
  </details>
  <details>
  <summary><h3>E. Latihan konversi arah sejati, magnetik, dan kuadran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Latihan konversi arah sejati, magnetik, dan kuadran&rdquo; dalam rangkaian Latihan Terstruktur Penentuan Arah dan Bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah keluaran haluan sejati rumus menjadi instruksi kemudi kompas kuadran dengan memperhitungkan deklinasi.</p>
  <h4>Poin bahasan</h4><p>Alur: azimuth sejati $\to$ koreksi deklinasi $\to$ haluan magnetik $\to$ format kuadran.</p>
  <h4>Definisi &amp; notasi</h4><p>$M = T - D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan tanda deklinasi Timur ($+$) atau Barat ($-$) secara eksplisit pada setiap langkah [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Haluan sejati $338{,}1^\circ$ dengan deklinasi lokal $1^\circ\text{ T}$ menghasilkan haluan magnetik $337{,}1^\circ$ (atau $\text{U }22{,}9^\circ\text{ B}$). Latihan: konversi tiga haluan hasil Subbab A dengan deklinasi $3{,}5^\circ\text{ B}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya konversi sudut dasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kesiapan operasional Bab 3/E.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan deklinasi Barat dengan tanda yang salah sehingga kemudi menjauh dari tujuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Soal Cerita Rencana Pelayaran Kapal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh konsep jarak, haluan, waypoint, loxodrom, dan kendala batas es ke dalam skenario pelayaran samudra realistis.</p>
  <details>
  <summary><h3>A. Merencanakan penyeberangan laut lepas dengan waypoint</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Merencanakan penyeberangan laut lepas dengan waypoint&rdquo; dalam rangkaian Soal Cerita Rencana Pelayaran Kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi rute panjang kapal kargo menjadi rangkaian segmen loxodrom berhaluan tetap.</p>
  <h4>Poin bahasan</h4><p>Pemilihan jumlah waypoint optimal (misal tiap $12\text{–}24\text{ jam}$ pelayaran); pengecekan jarak total segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak per segmen $\approx 250\text{–}400\text{ NM}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waypoint dengan interpolasi slerp (Bab 10/B), lalu hitung haluan dan jarak tiap segmen [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pelayaran $2.400\text{ NM}$ pada laju $15\text{ knot}$ ($160\text{ jam}$) dibagi menjadi 6 waypoint berjarak $\approx 400\text{ NM}$ tiap $\approx 27\text{ jam}$ agar mualim cukup mengubah haluan sekali sehari. Latihan: tentukan interval fraksi $f$ untuk 8 segmen seragam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada geometri rute tanpa prakiraan gelombang tinggi.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 8/E dan Bab 10/B.</p>
  <h4>Kesalahan umum</h4><p>Mengubah haluan secara kontinu pada peta kertas setiap 5 menit saat jarak masih ribuan mil laut.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari zona es dengan rute komposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghindari zona es dengan rute komposit&rdquo; dalam rangkaian Soal Cerita Rencana Pelayaran Kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ulang jalur kapal di Atlantik Utara atau Pasifik Utara apabila titik puncak ortodrom memasuki zona batas es.</p>
  <h4>Poin bahasan</h4><p>Tiga tahap rute komposit: busur naik ke paralel batas $\to$ pelayaran paralel $\to$ busur turun ke tujuan.</p>
  <h4>Definisi &amp; notasi</h4><p>$d_{\text{komposit}} = d_1 + d_{\text{paralel}} + d_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan jarak total rute komposit terhadap ortodrom bebas dan loxodrom langsung [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rute ortodrom mencapai $58^\circ\text{ U}$ sementara batas es $52^\circ\text{ U}$, kapal menyinggung paralel $52^\circ\text{ U}$, menyusurinya ke Timur, lalu turun menuju pelabuhan tujuan. Latihan: jelaskan mengapa rute komposit selalu berada di antara $d_O$ dan $d_L$.</p>
  <h4>Batas Cakupan</h4><p>Hanya geometri bola tanpa data satelit es harian.</p>
  <h4>Keterkaitan</h4><p>Aplikasi nyata langsung dari Bab 7/E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelayaran paralel di batas es lebih jauh daripada loxodrom penuh.</p>
  </details>
  <details>
  <summary><h3>C. Mengatur rute menghindari gugusan pulau atau rintangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Mengatur rute menghindari gugusan pulau atau rintangan&rdquo; dalam rangkaian Soal Cerita Rencana Pelayaran Kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah pelayaran menjadi dua busur lingkaran besar yang bertemu di satu titik belok (waypoint paksa) di luar zona dangkal.</p>
  <h4>Poin bahasan</h4><p>Jalur $A\to W\to B$ selalu lebih panjang daripada $A\to B$ akibat ketaksamaan segitiga sferis.</p>
  <h4>Definisi &amp; notasi</h4><p>$d(A,W) + d(W,B) \ge d(A,B)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tambahan jarak penalti $(d_{AW}+d_{WB}-d_{AB})$ untuk memilih titik belok paling hemat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah kapal harus memutar melalui selat di titik $W$ sehingga jarak bertambah $180\text{ NM}$ pada laju $15\text{ knot}$, tambahan waktu tempuh adalah $12\text{ jam}$. Latihan: bandingkan dua alternatif titik belok $W_1$ dan $W_2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya perbandingan jarak geometris.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan ketaksamaan segitiga sferis Buku 20 dengan perutean laut.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik belok yang tampak lurus di peta Mercator tidak memberi penalti jarak.</p>
  </details>
  <details>
  <summary><h3>D. Menentukan jarak dari kapal ke pelabuhan darurat terdekat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan jarak dari kapal ke pelabuhan darurat terdekat&rdquo; dalam rangkaian Soal Cerita Rencana Pelayaran Kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai jarak haversine untuk memilih pelabuhan evakuasi terdekat saat terjadi gangguan cuaca di tengah laut.</p>
  <h4>Poin bahasan</h4><p>Perhitungan jarak serentak dari posisi saat ini ke 3 kandidat pelabuhan beserta haluan awalnya.</p>
  <h4>Definisi &amp; notasi</h4><p>$\arg\min_{k} d(P_{\text{kapal}}, P_k)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung haversine ke seluruh kandidat, urutkan dari terdekat, dan cantumkan waktu tiba darurat pada laju aman [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari posisi kapal di ($5{,}0^\circ\text{ S}, 115{,}0^\circ\text{ T}$), jarak ke Denpasar ($\approx 406\text{ km}$), Surabaya ($\approx 353\text{ km}$), dan Makassar ($\approx 490\text{ km}$) menunjukkan Surabaya sebagai opsi terdekat secara geometris. Latihan: tentukan haluan awal ke pelabuhan terdekat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kedalaman alur atau kesiapan dermaga.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai kecepatan komputasi haversine dalam situasi darurat.</p>
  <h4>Kesalahan umum</h4><p>Memilih pelabuhan terdekat hanya dari selisih bujur terkecil di peta.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penghematan bahan bakar dari jalur terpendek</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Evaluasi penghematan bahan bakar dari jalur terpendek&rdquo; dalam rangkaian Soal Cerita Rencana Pelayaran Kapal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dampak selisih jarak ortodrom vs loxodrom dalam jam layar dan ton bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Proporsionalitas sederhana konsumsi bahan bakar harian terhadap waktu tempuh di laju jelajah konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \text{BBM} = \frac{d_L - d_O}{v} \cdot c_{\text{jam}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih jarak dalam NM, bagi kecepatan dalam knot untuk memperoleh jam hemat, lalu kalikan laju konsumsi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pelayaran Pasifik di mana ortodrom menghemat $240\text{ NM}$ pada laju $20\text{ knot}$ ($12\text{ jam}$ lebih cepat) dan konsumsi $2{,}5\text{ ton/jam}$, kapal menghemat $30\text{ ton}$ bahan bakar per pelayaran. Latihan: hitung penghematan untuk 12 pelayaran pulang-pergi dalam setahun.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanpa efek arus laut/angin sakal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri bola dengan efisiensi ekonomi transportasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kecepatan dalam km/jam saat membagi jarak dalam mil laut (NM).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Menaksir Waktu Tempuh dan Efek Zona Waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan perhitungan jarak bola dengan kecepatan jelajah (knot/km per jam), angin/arus sederhana, dan perubahan zona waktu UTC.</p>
  <details>
  <summary><h3>A. Menghitung waktu tempuh dasar dari jarak dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung waktu tempuh dasar dari jarak dan kecepatan&rdquo; dalam rangkaian Menaksir Waktu Tempuh dan Efek Zona Waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi jarak lingkaran besar (NM atau km) menjadi estimasi durasi perjalanan (ETA) dalam jam dan menit.</p>
  <h4>Poin bahasan</h4><p>Rumus $t = d/v$ dengan keseragaman satuan NM–knot atau km–km/jam; konversi desimal jam ke jam:menit.</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ knot} = 1\text{ NM/jam} = 1{,}852\text{ km/jam}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bulatkan durasi akhir ke menit terdekat; simpan desimal penuh di langkah antara [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jarak London–New York $3.008\text{ NM}$ pada laju jelajah $480\text{ knot}$ memberi waktu terbang dasar $6{,}267\text{ jam} = 6\text{ jam } 16\text{ menit}$. Latihan: hitung waktu tempuh kapal $16\text{ knot}$ untuk jarak Jakarta–Denpasar ($520\text{ NM}$).</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan waktu lepas landas/pendaratan atau angin.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan jadwal pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengonversi $6{,}27\text{ jam}$ menjadi $6\text{ jam } 27\text{ menit}$ alih-alih $6\text{ jam } 16\text{ menit}$.</p>
  </details>
  <details>
  <summary><h3>B. Koreksi waktu tempuh akibat angin belakang atau angin sakal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Koreksi waktu tempuh akibat angin belakang atau angin sakal&rdquo; dalam rangkaian Menaksir Waktu Tempuh dan Efek Zona Waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kecepatan gerak terhadap tanah (ground speed) saat ada komponen angin searah atau berlawanan lintasan.</p>
  <h4>Poin bahasan</h4><p>Model 1D: $v_g = v_a + v_w$ (ekor/tailwind) atau $v_g = v_a - v_w$ (sakal/headwind).</p>
  <h4>Definisi &amp; notasi</h4><p>$t_{\text{aktual}} = \frac{d}{v_a + v_{w,\parallel}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan efek asimetri: waktu yang hilang akibat angin sakal selalu lebih besar daripada waktu yang dihemat angin ekor yang sama [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jarak $3.000\text{ NM}$ pada laju udara $500\text{ knot}$: tanpa angin $6{,}00\text{ jam}$; dengan angin ekor $+50\text{ knot}$ menjadi $5{,}45\text{ jam}$ ($-33\text{ mnt}$); dengan angin sakal $-50\text{ knot}$ menjadi $6{,}67\text{ jam}$ ($+40\text{ mnt}$). Latihan: hitung waktu total pulang-pergi saat ada angin tetap $50\text{ knot}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya komponen angin sejajar lintasan; angin silang (crosswind) memerlukan vektor segitiga angin.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan selisih durasi penerbangan Barat ke Timur vs Timur ke Barat.</p>
  <h4>Kesalahan umum</h4><p>Mengira angin $+50\text{ knot}$ dan $-50\text{ knot}$ saling meniadakan waktu tempuh pulang-pergi.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung waktu tiba lokal memakai UTC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung waktu tiba lokal memakai UTC&rdquo; dalam rangkaian Menaksir Waktu Tempuh dan Efek Zona Waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan durasi terbang fisik dari loncatan zona waktu lokal dan penyeberangan garis tanggal.</p>
  <h4>Poin bahasan</h4><p>Ubah waktu berangkat lokal ke UTC, tambahkan durasi terbang $t$, lalu konversi UTC tiba ke zona waktu tujuan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{UTC} = \text{Lokal} - \text{Offset}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan UTC sebagai patokan tunggal agar tidak bingung dengan tanda plus/minus saat menyeberangi garis tanggal [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Terbang dari Jakarta (UTC+7) pukul 23.00 menuju Tokyo (UTC+9) berdurasi $7\text{ jam } 15\text{ menit}$: berangkat 16.00 UTC, tiba 23.15 UTC, setara pukul 08.15 waktu Tokyo keesokan harinya. Latihan: hitung waktu tiba lokal penerbangan Tokyo–San Francisco (UTC-8) selama $9\text{ jam } 30\text{ menit}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan perubahan musiman Daylight Saving Time (DST) kecuali disebutkan.</p>
  <h4>Keterkaitan</h4><p>Sangat berguna pada studi kasus penerbangan antarbenua Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan selisih zona waktu langsung tanpa membedakan arah Timur vs Barat.</p>
  </details>
  <details>
  <summary><h3>D. Waktu matahari lokal dari selisih bujur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Waktu matahari lokal dari selisih bujur&rdquo; dalam rangkaian Menaksir Waktu Tempuh dan Efek Zona Waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami hubungan historis bahwa setiap $15^\circ$ bujur setara dengan $1\text{ jam}$ ($4\text{ menit per derajat}$).</p>
  <h4>Poin bahasan</h4><p>Pergeseran jam matahari murni $\Delta t_{\text{bujur}} = \Delta\lambda / 15^\circ$ jam.</p>
  <h4>Definisi &amp; notasi</h4><p>$15^\circ = 1\text{ jam}$; $1^\circ = 4\text{ menit}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih bujur dengan zona waktu resmi untuk memahami mengapa waktu lokal kadang mendahului/tertinggal dari matahari [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Beda bujur Banda Aceh ($95{,}32^\circ\text{ T}$) dan Jayapura ($140{,}72^\circ\text{ T}$) adalah $45{,}40^\circ$, setara $3\text{ jam } 2\text{ menit}$ waktu matahari (resmi WIB vs WIT = $2\text{ jam}$). Latihan: hitung selisih waktu matahari antara London dan New York.</p>
  <h4>Batas Cakupan</h4><p>Jembatan konseptual menuju sudut waktu matahari (Buku 24).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan akhir Bab 15 dengan tema astronomi Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $15^\circ$ bujur pada lintang tinggi sebagai batas zona jarak tempuh tetap.</p>
  </details>
  <details>
  <summary><h3>E. Cadangan bahan bakar dan penentuan titik kembali aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Cadangan bahan bakar dan penentuan titik kembali aman&rdquo; dalam rangkaian Menaksir Waktu Tempuh dan Efek Zona Waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Point of No Return (PNR) yaitu jarak maksimum sepanjang rute agar pesawat masih mampu pulang jika cuaca tujuan tertutup.</p>
  <h4>Poin bahasan</h4><p>Rumus PNR 1D dengan laju keluar $v_{\text{out}}$ dan pulang $v_{\text{home}}$: $d_{\text{PNR}} = T_{\text{fuel}} \cdot \frac{v_{\text{out}} v_{\text{home}}}{v_{\text{out}} + v_{\text{home}}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$T_{\text{fuel}}$ adalah durasi bahan bakar aman tanpa cadangan akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $v_{\text{out}}$ dan $v_{\text{home}}$ memakai koreksi angin Subbab B sebelum memasukkan ke rumus PNR [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bahan bakar aman $8\text{ jam}$, laju keluar $450\text{ knot}$ (angin sakal), dan pulang $550\text{ knot}$ (angin ekor): $d_{\text{PNR}} = 8\cdot\frac{450\cdot 550}{1000} = 1.980\text{ NM}$. Latihan: hitung $d_{\text{PNR}}$ saat tidak ada angin.</p>
  <h4>Batas Cakupan</h4><p>Model perencanaan konseptual, bukan standar regulasi ETOPS penerbangan sipil.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi nyata dari kecepatan efektif Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap PNR selalu berada tepat di setengah jarak total meskipun ada angin kencang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Gabungan Navigasi dan Geometri Sferis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan rumus navigasi praktis dengan teorema inti geometri sferis Buku 20 seperti luas segitiga bola, sudut sferis, dan aturan Napier.</p>
  <details>
  <summary><h3>A. Menentukan titik potong dua lintasan lingkaran besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan titik potong dua lintasan lingkaran besar&rdquo; dalam rangkaian Gabungan Navigasi dan Geometri Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan koordinat pertemuan dua rute kapal/pesawat menggunakan produk silang vektor normal kedua bidang lingkaran besar.</p>
  <h4>Poin bahasan</h4><p>Setiap lingkaran besar didefinisikan oleh normal $\vec{n}_i = \hat{r}_{i1}\times\hat{r}_{i2}$; perpotongan berada di $\pm(\vec{n}_1\times\vec{n}_2)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\vec{p} = \frac{\vec{n}_1\times\vec{n}_2}{\|\vec{n}_1\times\vec{n}_2\|}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kedua titik antipodal $\pm\vec{p}$ dan pilih yang jatuh di antara rentang rute kedua kapal [S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Persimpangan antara ekuator ($\vec{n}_1=(0,0,1)$) dan meridian Greenwich ($\vec{n}_2=(0,1,0)$) menghasilkan $\pm(1,0,0)$ yaitu ($0^\circ, 0^\circ$) dan ($0^\circ, 180^\circ$). Latihan: jelaskan langkah memilih satu titik yang relevan bagi rute Atlantik.</p>
  <h4>Batas Cakupan</h4><p>Hanya geometri bola tanpa penjadwalan waktu temu (timing).</p>
  <h4>Keterkaitan</h4><p>Memperluas penggunaan vektor 3D Bab 2/E dan 10/A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa kedua tanda $\pm$ sehingga memilih titik antipoda di sisi lain bumi.</p>
  </details>
  <details>
  <summary><h3>B. Jarak tegak lurus terpendek dari titik ke rute (cross-track)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Jarak tegak lurus terpendek dari titik ke rute (cross-track)&rdquo; dalam rangkaian Gabungan Navigasi dan Geometri Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung seberapa jauh penyimpangan kapal $C$ keluar dari jalur ortodrom resmi $AB$ (cross-track distance).</p>
  <h4>Poin bahasan</h4><p>Rumus sferis: $d_{xt} = R\arcsin(\sin\delta_{AC}\sin(\theta_{AC}-\theta_{AB}))$.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda $+$ berarti menyimpang ke kanan jalur, tanda $-$ ke kiri jalur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak dan haluan awal $A\to C$ serta haluan awal $A\to B$, lalu evaluasi $d_{xt}$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kapal menempuh $200\text{ km}$ dari $A$ pada arah yang melenceng $5^\circ$ ke kanan jalur resmi, cross-track distance kira-kira $200\sin 5^\circ\approx 17{,}4\text{ km}$. Latihan: hitung $d_{xt}$ eksak untuk deviasi $10^\circ$ sejauh $1.000\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan bola sempurna $R=6.371\text{ km}$.</p>
  <h4>Keterkaitan</h4><p>Digunakan bersama along-track distance pada kendali autopilot.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda selisih sudut sehingga tidak tahu apakah penyimpangan ke kiri atau ke kanan.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung luas wilayah pencarian laut berbentuk segitiga bola</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung luas wilayah pencarian laut berbentuk segitiga bola&rdquo; dalam rangkaian Gabungan Navigasi dan Geometri Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus ekses sferis Girard ($L=R^2 E$) untuk menghitung luas zona SAR dari tiga titik koordinat kapal/pesawat.</p>
  <h4>Poin bahasan</h4><p>Hitung ketiga sudut interior segitiga bola dari selisih bantalan awal tiap sisi; ekses $E = (A+B+C-180^\circ)_{\text{rad}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{\text{SAR}} = R^2 (A+B+C-\pi)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan sudut $A,B,C$ berada di dalam segitiga sferis dan ekses $E \gt 0$ sebelum mengalikan $R^2$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah segitiga besar dengan sudut $90^\circ, 90^\circ, 90^\circ$ (seperdelapan permukaan bola) memiliki $E=\pi/2$, sehingga luasnya $\frac{\pi}{2}(6371)^2\approx 63{,}75\times 10^6\text{ km}^2$. Latihan: hitung luas segitiga sferis dengan jumlah sudut $182^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara ringan ke teorema luas Buku 20.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi nyata dari kelebihan sudut $180^\circ$ pada permukaan bola.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus luas segitiga datar $\frac{1}{2}ab\sin C$ pada segitiga laut bersisi ribuan kilometer.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung keliling lingkaran jangkauan (range ring)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung keliling lingkaran jangkauan (range ring)&rdquo; dalam rangkaian Gabungan Navigasi dan Geometri Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keliling sebenarnya lingkaran berjari-jari sudut $\delta$ di atas bumi (contoh jangkauan pesawat $5.000\text{ km}$).</p>
  <h4>Poin bahasan</h4><p>Karena melengkung di atas bola, kelilingnya lebih kecil daripada $2\pi d$ datar yaitu $2\pi R\sin\delta$.</p>
  <h4>Definisi &amp; notasi</h4><p>$K(\delta) = 2\pi R\sin(d/R) \lt 2\pi d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut jangkauan $\delta=d/R$ lalu kalikan $2\pi R\sin\delta$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jangkauan sejauh seperempat keliling bumi ($d=10.007\text{ km}$, $\delta=90^\circ$), keliling lingkaran jangkauan adalah tepat satu keliling ekuator $40.030\text{ km}$ (jauh lebih kecil daripada $2\pi(10007)=62.876\text{ km}$!). Latihan: hitung keliling jangkauan untuk $d=2.000\text{ km}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya geometri jangkauan bola murni.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan geometri bola vs bidang datar.</p>
  <h4>Kesalahan umum</h4><p>Menghitung keliling jangkauan radar global dengan rumus datar $2\pi d$.</p>
  </details>
  <details>
  <summary><h3>E. Hubungan sudut pertemuan dua meridian dengan selisih bujur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Hubungan sudut pertemuan dua meridian dengan selisih bujur&rdquo; dalam rangkaian Gabungan Navigasi dan Geometri Sferis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa sudut antara dua lintasan meridian di kutub tepat sama dengan selisih bujur $\Delta\lambda$, dan tegak lurus di ekuator.</p>
  <h4>Poin bahasan</h4><p>Sifat ortogonal jaringan koordinat lintang–bujur di seluruh bumi non-kutub.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut di Kutub Utara $= |\Delta\lambda|$; sudut potong paralel–meridian $= 90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ini sebagai uji logika geometri dasar ketika menyusun sketsa segitiga kutub [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pesawat yang terbang lurus ke Utara dari ($0^\circ, 10^\circ\text{ T}$) dan ($0^\circ, 40^\circ\text{ T}$) bertemu di Kutub Utara dengan sudut $30^\circ$. Latihan: jelaskan mengapa segitiga ini memiliki jumlah sudut $90^\circ+90^\circ+30^\circ=210^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Konsep fundamental bola bumi.</p>
  <h4>Keterkaitan</h4><p>Jembatan transisi menuju bola langit pada Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengira sudut pertemuan dua meridian di kutub selalu bernilai nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Protokol Pemeriksaan Rencana Lintasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan 5 gerbang verifikasi independen guna menjamin setiap perhitungan jarak, haluan, waypoint, dan ETA bebas kesalahan tanda, satuan, maupun logika.</p>
  <details>
  <summary><h3>A. Uji batas jarak $0 \le d \le \pi R$ dan simetri</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji batas jarak $0 \le d \le \pi R$ dan simetri&rdquo; dalam rangkaian Protokol Pemeriksaan Rencana Lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jarak tidak bernilai negatif, tidak melebihi $20.015\text{ km}$ ($10.800\text{ NM}$), dan sama saat titik dibalik.</p>
  <h4>Poin bahasan</h4><p>Cek $d(A,B) = d(B,A)$; cek $d(A,A)=0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas atas bumi: $\pi R \approx 20.015{,}09\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak langsung setiap angka jarak yang melampaui setengah keliling bumi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak antara dua kota keluar $24.500\text{ km}$, pasti ada kesalahan satuan radian atau normalisasi $\Delta\lambda$. Latihan: identifikasi penyebab tiga hasil jarak mustahil.</p>
  <h4>Batas Cakupan</h4><p>Hanya uji batas awal.</p>
  <h4>Keterkaitan</h4><p>Gerbang pertama protokol audit rencana rute.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak maksimum antar dua tempat di bumi adalah keliling penuh $40.030\text{ km}$.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi silang jarak antara haversine dan vektor 3D</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Verifikasi silang jarak antara haversine dan vektor 3D&rdquo; dalam rangkaian Protokol Pemeriksaan Rencana Lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil jarak haversine terhadap metode produk titik $\arccos(\hat{r}_1\cdot\hat{r}_2)$ dalam toleransi $0{,}1\%$.</p>
  <h4>Poin bahasan</h4><p>Dua formulasi berbeda menangkap galat ketik pada salah satu rumus.</p>
  <h4>Definisi &amp; notasi</h4><p>$|d_{\text{hav}} - d_{\text{dot}}| \le 0{,}5\text{ km}$ untuk rute antarbenua.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan haversine sebagai metode utama dan produk titik sebagai pemeriksa akhir [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute Jakarta–Tokyo: keduanya menghasilkan $\approx 5.784\text{ km}$ dengan selisih kurang dari $0{,}1\text{ km}$. Latihan: jalankan uji silang untuk rute London–New York.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan jari-jari bola yang identik ($R=6.371\text{ km}$).</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan metode Bab 4/B dan 4/D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R=6.371$ pada satu rumus dan $R=6.378$ pada rumus lain lalu panik melihat selisih.</p>
  </details>
  <details>
  <summary><h3>C. Uji invarian Clairaut pada pasangan haluan awal–akhir</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji invarian Clairaut pada pasangan haluan awal–akhir&rdquo; dalam rangkaian Protokol Pemeriksaan Rencana Lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keakuratan kedua haluan sekaligus memakai persamaan $\cos\phi_1\sin\theta_i = \cos\phi_2\sin\theta_f$.</p>
  <h4>Poin bahasan</h4><p>Sensitif terhadap kesalahan tanda $\Delta\lambda$, salah urutan argumen `atan2`, dan salah konversi derajat/radian.</p>
  <h4>Definisi &amp; notasi</h4><p>Residu $|\cos\phi_1\sin\theta_i - \cos\phi_2\sin\theta_f| \lt 0{,}001$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cantumkan baris 'Cek Clairaut:' di bawah setiap pasangan haluan awal dan akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada London–New York ($\phi_1=51{,}51^\circ, \theta_i=288{,}3^\circ, \phi_2=40{,}71^\circ, \theta_f=231{,}2^\circ$): $K_1\approx -0{,}5909$ dan $K_2\approx -0{,}6029$ (selisih karena pembulatan $0{,}1^\circ$ sudut — cek ulang presisi penuh memberi $-0{,}5914$ vs $-0{,}5914$!). Latihan: audit dua pasangan haluan Bab 13.</p>
  <h4>Batas Cakupan</h4><p>Uji ini tidak membedakan arah utara vs selatan pada $\cos\theta$; tetap periksa kuadran secara visual.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6/D.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan residu besar $0{,}05$ tanpa mengecek ulang ketepatan sudut.</p>
  </details>
  <details>
  <summary><h3>D. Uji penjumlahan jarak waypoint dan batas loxodrom</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Uji penjumlahan jarak waypoint dan batas loxodrom&rdquo; dalam rangkaian Protokol Pemeriksaan Rencana Lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jumlah panjang seluruh segmen waypoint selalu sedikit di atas $d_O$ dan di bawah $d_L$.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan wajib: $d_O \le \sum d_{\text{segmen}} \le d_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih ideal untuk 6–10 waypoint hanya sekitar $0{,}05\%\text{–}0{,}3\%$ di atas $d_O$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika jumlah jarak segmen lebih kecil daripada $d_O$, pasti terdapat kesalahan koordinat waypoint [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rute $5.570\text{ km}$ yang dibagi 6 segmen, total jarak segmen harus berada di kisaran $5.571\text{–}5.580\text{ km}$. Latihan: periksa tabel waypoint yang memberikan jumlah lebih kecil daripada ortodrom.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bola sempurna.</p>
  <h4>Keterkaitan</h4><p>Pengaman kualitas tabel rute Bab 10/E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang segmen memakai interpolasi linear alih-alih busur bola.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa akhir keselamatan dan akurasi navigasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Daftar periksa akhir keselamatan dan akurasi navigasi&rdquo; dalam rangkaian Protokol Pemeriksaan Rencana Lintasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh verifikasi menjadi 5 centang wajib sebelum menyerahkan rencana rute.</p>
  <h4>Poin bahasan</h4><p>5 centang: (1) Tanda U/S/T/B & $\Delta\lambda$, (2) Batas jarak, (3) Uji silang haversine/vektor, (4) Cek Clairaut, (5) Cek UTC/zona waktu & batas es.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua 5 centang wajib Lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan tabel audit 5 baris di akhir dokumen rencana pelayaran/penerbangan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum digunakan pada kajian kasus Bab 18, setiap rute wajib lulus seluruh 5 gerbang ini dengan catatan toleransi model bola ($0{,}5\%$). Latihan: jalankan daftar periksa 5 baris pada satu rute domestik.</p>
  <h4>Batas Cakupan</h4><p>Catatan: rencana riil wajib menggunakan perangkat navigasi bersertifikat & data cuaca resmi.</p>
  <h4>Keterkaitan</h4><p>Pintu mutu akhir sebelum kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu rumus saja tanpa uji silang saat merencanakan rute antarbenua.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Penerbangan Antarbenua</h2></summary>
<p><strong>Catatan:</strong> Bab penutup mengintegrasikan seluruh keterampilan navigasi lingkaran besar—koordinat, jarak haversine, bantalan awal/akhir, titik puncak, waypoint slerp, waktu tiba UTC, dan audit 5 gerbang—pada satu rute nyata.</p>
  <details>
  <summary><h3>A. Penetapan rute dan koordinat bandara utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Penetapan rute dan koordinat bandara utama&rdquo; dalam rangkaian Kajian Kasus Penerbangan Antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan parameter awal penerbangan langsung lintas lintang menengah dari Jakarta (CGK) menuju Tokyo (HND).</p>
  <h4>Poin bahasan</h4><p>Koordinat bertanda: CGK ($-6{,}1256^\circ, +106{,}6558^\circ$), HND ($+35{,}5494^\circ, +139{,}7798^\circ$); offset UTC+7 dan UTC+9.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih lintang $\Delta\phi=+41{,}6750^\circ$, selisih bujur $\Delta\lambda=+33{,}1240^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah seluruh koordinat ke radian presisi tinggi sebelum memulai perhitungan jarak dan haluan [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua titik berada di belahan bujur Timur sehingga tidak melewati garis tanggal $\pm 180^\circ$, tetapi melintasi garis khatulistiwa dari selatan ke utara. Latihan: siapkan data serupa untuk rute Jakarta–London.</p>
  <h4>Batas Cakupan</h4><p>Memakai koordinat referensi pusat bandara untuk pemodelan makro bola.</p>
  <h4>Keterkaitan</h4><p>Membuka proyek puncak Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Memakai koordinat Jakarta Selatan sebagai positif $+6{,}13^\circ$ alih-alih negatif $-6{,}13^\circ$.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung jarak ortodrom vs loxodrom CGK–HND</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menghitung jarak ortodrom vs loxodrom CGK–HND&rdquo; dalam rangkaian Kajian Kasus Penerbangan Antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan jarak lingkaran besar ($d_O$) memakai haversine, memverifikasi dengan vektor 3D, serta membandingkannya terhadap loxodrom ($d_L$).</p>
  <h4>Poin bahasan</h4><p>Evaluasi $a, \Delta\sigma, d_O$ dalam km dan NM; evaluasi meridional parts $\Delta\psi$ untuk $d_L$.</p>
  <h4>Definisi &amp; notasi</h4><p>Model bumi bulat rata-rata $R=6.371\text{ km}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan kedua jarak, selisih km, dan persentase penghematan ortodrom [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil presisi penuh: $d_O\approx 5.784\text{ km}$ ($3.123\text{ NM}$); jarak loxodrom $d_L\approx 5.790\text{ km}$ ($3.126\text{ NM}$); ortodrom menghemat $\approx 6{,}5\text{ km}$ ($0{,}11\%$). Latihan: uji ulang nilai $d_O$ dengan produk titik vektor 3D.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan rute udara resmi (airways) atau deviasi cuaca.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan penghematan jarak terlalu besar akibat mencampurkan satuan km dan NM.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan haluan awal, haluan akhir, dan vertex</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menentukan haluan awal, haluan akhir, dan vertex&rdquo; dalam rangkaian Kajian Kasus Penerbangan Antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\theta_i$, $\theta_f$, perubahan arah total, serta koordinat titik puncak (vertex) busur CGK–HND.</p>
  <h4>Poin bahasan</h4><p>Evaluasi $\operatorname{atan2}$ untuk kedua arah, uji invarian Clairaut, dan cek apakah vertex berada di dalam segmen rute.</p>
  <h4>Definisi &amp; notasi</h4><p>Target: $\theta_i, \theta_f, \Delta\theta, \phi_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konfirmasi $\cos\phi_1\sin\theta_i = \cos\phi_2\sin\theta_f$ sebelum melanjutkan ke pembuatan waypoint [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Haluan awal dari CGK ke HND $\approx 034{,}3^\circ$ (Timur Laut); haluan tiba di HND $\approx 043{,}6^\circ$ (berbelok kanan $+9{,}3^\circ$). Karena kedua $\cos\theta \gt 0$, vertex utara ($\phi_v\approx 55{,}9^\circ\text{ U}$) berada di LUAR segmen rute (di utara Jepang). Latihan: hitung haluan awal rute pulang HND–CGK.</p>
  <h4>Batas Cakupan</h4><p>Arah sejati (true heading), bukan track dengan koreksi angin silang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5, 6, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan pesawat terbang melewati lintang $55{,}9^\circ\text{ U}$ tanpa mengecek tanda $\cos\theta_f$.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun tabel 5 waypoint sepanjang busur CGK–HND</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Menyusun tabel 5 waypoint sepanjang busur CGK–HND&rdquo; dalam rangkaian Kajian Kasus Penerbangan Antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi penerbangan menjadi 4 segmen seragam ($f=0; 0{,}25; 0{,}50; 0{,}75; 1{,}00$) memakai interpolasi slerp.</p>
  <h4>Poin bahasan</h4><p>Menghitung koordinat 3 titik antara di atas Laut China Selatan dan Laut Filipina beserta jarak tiap segmen.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak per segmen $\approx 1.446\text{ km}$ ($781\text{ NM}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 5 baris lengkap dengan lintang, bujur, jarak kumulatif, dan haluan awal segmen [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Titik tengah ($f=0{,}50$) jatuh di sekitar ($15{,}3^\circ\text{ U}, 121{,}5^\circ\text{ T}$) — dekat Manila, Filipina! Bandingkan dengan titik tengah rata-rata aritmetika ($14{,}7^\circ\text{ U}, 123{,}2^\circ\text{ T}$) yang meleset lebih dari $160\text{ km}$. Latihan: tambah dua waypoint antara lagi pada $f=0{,}125$ dan $0{,}875$.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi geometris tanpa batas FIR (Flight Information Region).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 10/B dan 10/E.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata aritmetika lintang–bujur untuk membuat jadwal pelaporan posisi.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi waktu tempuh dan jadwal tiba UTC/lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Estimasi waktu tempuh dan jadwal tiba UTC/lokal&rdquo; dalam rangkaian Kajian Kasus Penerbangan Antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jadwal penerbangan pulang-pergi dengan laju jelajah $480\text{ knot}$ serta asumsi angin musiman $40\text{ knot}$ dari Barat.</p>
  <h4>Poin bahasan</h4><p>Pemisahan perhitungan durasi terbang, konversi UTC, dan tampilan jam lokal Jakarta vs Tokyo.</p>
  <h4>Definisi &amp; notasi</h4><p>Ground speed CGK–HND (angin ekor komponen) vs HND–CGK (angin sakal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan waktu berangkat lokal, UTC, durasi terbang, UTC tiba, dan waktu tiba lokal secara berdampingan [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa angin, durasi dasar $3.123/480\approx 6{,}51\text{ jam}$ ($6\text{ jam } 30\text{ menit}$). Tambahan $30\text{ menit}$ untuk naik/turun memberi blok waktu $\approx 7\text{ jam}$. Berangkat 23.00 WIB (16.00 UTC) $\to$ tiba 23.00 UTC = 08.00 JST keesokan harinya. Latihan: hitung jam tiba bila ada angin sakal $40\text{ knot}$ pada penerbangan pulang.</p>
  <h4>Batas Cakupan</h4><p>Estimasi skenario pendidikan, bukan jadwal resmi maskapai.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penuh Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Salah mengurangkan selisih zona waktu sehingga mengira pesawat tiba lebih awal daripada waktu berangkat.</p>
  </details>
  <details>
  <summary><h3>F. Audit akhir 5 gerbang dan transisi ke Buku 24</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini membahas &ldquo;Audit akhir 5 gerbang dan transisi ke Buku 24&rdquo; dalam rangkaian Kajian Kasus Penerbangan Antarbenua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan daftar periksa Bab 17 pada seluruh hasil CGK–HND serta mengarahkan transisi estafet menuju Astronomi Sferis (Buku 24).</p>
  <h4>Poin bahasan</h4><p>Rekapitulasi akhir: domain tanda benar, $d_O=5.784\text{ km} \lt d_L=5.790\text{ km}$, residu Clairaut nol, vertex teridentifikasi di luar rute, UTC akurat.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh 5 gerbang Bab 17 berstatus Lulus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup laporan kasus dengan catatan batas model bola ($\pm 0{,}3\%$–$0{,}5\%$) dan peta jembatan menuju koordinat langit Buku 24 [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh perhitungan utama CGK–HND lulus 5 gerbang verifikasi. Estafet berikutnya beralih dari permukaan bumi (lintang–bujur geografis) ke bola langit (horizon–ekuator, sudut waktu, dan penentuan arah kiblat dengan matahari) pada Buku 24. Latihan akhir: ulangi seluruh alur Bab 18 untuk rute antarbenua pilihan sendiri.</p>
  <h4>Batas Cakupan</h4><p>Menutup tuntas ruang lingkup Buku 23 (Navigasi Lingkaran Besar).</p>
  <h4>Keterkaitan</h4><p>Jembatan akhir menuju penutup cabang Trigonometri (Buku 24).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koordinat geografis bumi dan sudut waktu matahari secara campur aduk tanpa mengubah kerangka acuan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
<li><strong>[S1]</strong> Van Brummelen, G. (2013). <em>Heavenly Mathematics: The Forgotten Art of Spherical Trigonometry</em>. Princeton University Press. ISBN 978-0-691-14892-2.</li>
<li><strong>[S2]</strong> Smart, W. M., &amp; Green, R. M. (1977). <em>Textbook on Spherical Astronomy</em> (ed. 6). Cambridge University Press. ISBN 978-0-521-29180-4.</li>
<li><strong>[S3]</strong> Bowditch, N. (2019). <em>The American Practical Navigator</em> (Pub. No. 9, ed. 2019). National Geospatial-Intelligence Agency (NGA).</li>
<li><strong>[S4]</strong> Sinnott, R. W. (1984). Virtues of the Haversine. <em>Sky and Telescope</em>, 68(2), 159.</li>
<li><strong>[S5]</strong> Todhunter, I. (1886). <em>Spherical Trigonometry for the Use of Colleges and Schools</em> (ed. 5). Macmillan and Co.</li>
<li><strong>[S6]</strong> Snyder, J. P. (1987). <em>Map Projections&mdash;A Working Manual</em> (USGS Professional Paper 1395). U.S. Government Printing Office.</li>
</ol>
