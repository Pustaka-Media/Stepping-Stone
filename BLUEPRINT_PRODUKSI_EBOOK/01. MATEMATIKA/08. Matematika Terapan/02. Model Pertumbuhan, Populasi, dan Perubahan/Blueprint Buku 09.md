<h1>Blueprint Produksi Buku 09: Model Pertumbuhan, Peluruhan, dan Laju Perubahan</h1>

<p><strong>Identitas Buku</strong></p>
<ul>
<li><strong>Bidang:</strong> 01. Matematika</li>
<li><strong>Cabang:</strong> 08. Matematika Terapan</li>
<li><strong>Rumpun:</strong> 02. Model Pertumbuhan, Populasi, dan Perubahan</li>
<li><strong>Nomor &amp; Judul Buku:</strong> Buku 09 - Model Pertumbuhan, Peluruhan, dan Laju Perubahan</li>
<li><strong>Struktur:</strong> 19 Bab, 98 Subbab (variasi 5-6 subbab per bab)</li>
<li><strong>Level &amp; Sasaran Pembaca:</strong> Mahasiswa sarjana awal (matematika terapan, sains, teknik, farmasi, ekologi) dan analis kuantitatif pemula yang telah menguasai kalkulus satu variabel dan logaritma dasar.</li>
<li><strong>Bahasa &amp; Standar Notasi:</strong> Bahasa Indonesia baku; notasi matematis konsisten dengan satuan eksplisit pada setiap model terapan.</li>
</ul>

<p><strong>Tujuan Umum &amp; Batas Cakupan Buku</strong></p>
<p>Buku ini membekali pembaca dengan kemampuan merumuskan, membaca, memvalidasi, dan membandingkan model pertumbuhan, peluruhan, relaksasi asimtotik, dan kurva S satu variabel terhadap data nyata serta ketidakpastian parameter [S1][S2][S3][S4]. Cakupan sengaja dibatasi pada pembacaan keluaran model skalar 1D tanpa menyinggung interaksi multi-spesies atau analisis bidang fasa planar (Blueprint Buku 10 dan 11), persamaan beda murni multi-suku (Blueprint Buku 12), maupun keandalan komponen dan sistem (Blueprint Buku 13 dan 14).</p>

<p><strong>Peta Keterkaitan Rumpun 02</strong></p>
<ul>
<li><strong>Buku 09 (buku ini):</strong> Model Pertumbuhan, Peluruhan, dan Laju Perubahan (model skalar 1D, kurva S, alometri, estimasi parameter, sensitivitas).</li>
<li><strong>Buku 10:</strong> Model Populasi, Interaksi, dan Keseimbangan (multi-spesies, kompetisi, predator-mangsa).</li>
<li><strong>Buku 11:</strong> Model Dinamik Planar: Medan Arah dan Isoklin (sistem 2D, kestabilan potret fasa).</li>
<li><strong>Buku 12:</strong> Model Diskret: Persamaan Beda dan Perubahan Bersuku (iterasi diskret dan bifurkasi peta).</li>
<li><strong>Buku 13:</strong> Model Keandalan Komponen (fungsi survival, laju kegagalan, distribusi umur pakai).</li>
<li><strong>Buku 14:</strong> Model Keandalan Sistem dan Ketahanan (seri, paralel, redundansi, ketersediaan sistem).</li>
</ul>

<h2>Daftar Bab Buku 09</h2>
<ol>
<li><strong>Bab 1:</strong> Gagasan Model Pertumbuhan, Peluruhan, dan Laju Perubahan (5 subbab)</li>
<li><strong>Bab 2:</strong> Pertumbuhan Eksponensial sebagai Keluaran Model (5 subbab)</li>
<li><strong>Bab 3:</strong> Peluruhan Eksponensial dan Waktu Paruh (6 subbab)</li>
<li><strong>Bab 4:</strong> Relaksasi Menuju Nilai Asimtotik (Pendinginan Newton dan Konvergensi) (5 subbab)</li>
<li><strong>Bab 5:</strong> Model Pertumbuhan Terbatas (Concave Exponential / von Bertalanffy) (5 subbab)</li>
<li><strong>Bab 6:</strong> Model Logistik Satu Spesies (Pertumbuhan Kurva S) (5 subbab)</li>
<li><strong>Bab 7:</strong> Variasi Kurva S: Gompertz, Richards, dan Daya Dukung Berubah (5 subbab)</li>
<li><strong>Bab 8:</strong> Efek Ambang, Pemanenan, dan Perubahan Perilaku Populasi (6 subbab)</li>
<li><strong>Bab 9:</strong> Pertumbuhan dengan Waktu Tunda (Delay) dan Efek Siklus Sederhana (5 subbab)</li>
<li><strong>Bab 10:</strong> Pertumbuhan Relatif, Alometri, dan Hukum Pangkat (5 subbab)</li>
<li><strong>Bab 11:</strong> Perbandingan Keluaran Diskret vs. Kontinu dan Aproksimasi (5 subbab)</li>
<li><strong>Bab 12:</strong> Estimasi Parameter dari Data Nyata dan Diagnostik Residu (5 subbab)</li>
<li><strong>Bab 13:</strong> Aplikasi Lintas Bidang: Fisika, Biologi, dan Kimia (5 subbab)</li>
<li><strong>Bab 14:</strong> Pertumbuhan dan Peluruhan pada Sistem Sosial, Teknologi, dan Informasi (5 subbab)</li>
<li><strong>Bab 15:</strong> Analisis Sensitivitas Parameter dan Elastisitas Keluaran (6 subbab)</li>
<li><strong>Bab 16:</strong> Diagnostik Kesalahan Model dan Anti-Pola Umum (5 subbab)</li>
<li><strong>Bab 17:</strong> Studi Kasus 1: Analisis Peluruhan Zat dan Estimasi Waktu Aman (5 subbab)</li>
<li><strong>Bab 18:</strong> Studi Kasus 2: Pemodelan Pertumbuhan Populasi Menuju Daya Dukung (5 subbab)</li>
<li><strong>Bab 19:</strong> Sintesis Buku 09 dan Jembatan ke Buku 10-14 (Rumpun 02) (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan Model Pertumbuhan, Peluruhan, dan Laju Perubahan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara membaca besar perubahan suatu besaran terhadap waktu sebagai keluaran model terapan tanpa mendalami teknik penyelesaian ODE umum.</p>
  <details>
  <summary><h3>A. Laju perubahan absolut dan laju perubahan relatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membedakan antara kecepatan perubahan dalam satuan asli ($\Delta y/\Delta t$) dan kecepatan relatif per unit populasi ($(\Delta y/\Delta t)/y$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan antara kecepatan perubahan dalam satuan asli ($\Delta y/\Delta t$) dan kecepatan relatif per unit populasi ($(\Delta y/\Delta t)/y$).</p>
  <h4>Poin bahasan</h4><ul><li>Selisih absolut $\Delta y = y(t_2) - y(t_1)$.</li><li>Laju rata-rata $\frac{\Delta y}{\Delta t}$.</li><li>Laju pertumbuhan relatif $\frac{1}{y}\frac{dy}{dt}$.</li><li>Pentingnya skala dan satuan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$r_{\text{rel}}(t) = \frac{1}{y(t)} \frac{dy}{dt}$, dengan satuan $\text{waktu}^{-1}$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu perubahan absolut $\Delta y / \Delta t$, lalu bagi dengan nilai awal atau nilai sesaat $y(t)$ untuk membandingkan dua sistem berbeda ukuran. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koloni A bertambah dari 100 menjadi 120 sel/jam (+20 sel/jam; relatif 20%/jam). Koloni B bertambah dari 1.000 menjadi 1.050 sel/jam (+50 sel/jam; relatif 5%/jam). Latihan: Bandingkan kedua koloni setelah 3 jam dengan asumsi laju relatif konstan.</p>
  <h4>Batas Cakupan</h4><p>Derivasi eksistensi dan ketunggalan solusi ODE menjadi cakupan cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Menjadi pijakan seluruh Bab 2-19 pada Blueprint Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan Koloni B tumbuh lebih cepat secara biologis hanya dari tambahan absolut +50 sel/jam.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi proporsionalitas dan makna parameter laju</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan kapan laju perubahan sebanding dengan ukuran keadaan saat ini dan menafsirkan arti fisik tanda parameter $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan laju perubahan sebanding dengan ukuran keadaan saat ini dan menafsirkan arti fisik tanda parameter $k$.</p>
  <h4>Poin bahasan</h4><ul><li>Proporsionalitas $dy/dt = k y$.</li><li>Tanda $k > 0$ (pertumbuhan).</li><li>Tanda $k \lt 0$ (peluruhan).</li><li>Tanda $k = 0$ (keadaan tunak / ekuilibrium).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hukum proporsionalitas: $\frac{dy}{dt} = k y$ dengan nilai awal $y(0) = y_0 > 0$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa homogenitas dimensi: jika $y$ bersatuan [jumlah] dan $t$ bersatuan [jam], maka $k$ wajib bersatuan [$\text{jam}^{-1}$]. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kultur bakteri menggandakan jumlahnya dalam kondisi nutrisi tak terbatas, $k$ bernilai positif konstan (misalnya $0,35\,\text{jam}^{-1}$). Latihan: Tentukan tanda dan satuan $k$ pada peluruhan radioaktif karbon-14.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kasus bunga majemuk finansial (milik Matematika Keuangan Buku 03).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasa fenomena nyata dengan model eksponensial Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $k$ tanpa mencantumkan satuan waktu yang menyertainya.</p>
  </details>
  <details>
  <summary><h3>C. Peran kondisi awal dan efek skala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan bagaimana nilai awal $y_0 = y(0)$ menggeser kurva keluaran secara multiplikatif tanpa mengubah bentuk laju relatifnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana nilai awal $y_0 = y(0)$ menggeser kurva keluaran secara multiplikatif tanpa mengubah bentuk laju relatifnya.</p>
  <h4>Poin bahasan</h4><ul><li>Kondisi awal $y_0$.</li><li>Skala vertikal kurva.</li><li>Invarians rasio $y(t)/y_0$.</li><li>Sensitivitas terhadap salah ukur $y_0$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y(t) = y_0 e^{kt}$, rasio relatif $\frac{y(t)}{y_0} = e^{kt}$ bebas dari $y_0$. [S1] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi data pengamatan terhadap nilai awal $y(t)/y_0$ sebelum membandingkan dua eksperimen dengan ukuran sampel berbeda. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kesalahan pengukuran awal $y_0$ sebesar +5%, maka seluruh proyeksi eksponensial $y(t)$ pada waktu mana pun akan ikut meleset tepat +5%. Latihan: Hitung selisih proyeksi pada $t=10$ jika $y_0=100$ salah dicatat menjadi $y_0=105$ dengan $k=0,1$.</p>
  <h4>Batas Cakupan</h4><p>Pada model non-linear seperti logistik (Bab 6), invarians rasio $y(t)/y_0$ tidak lagi berlaku.</p>
  <h4>Keterkaitan</h4><p>Menjadi aturan cek awal sebelum pembandingan kurva data.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kesalahan kecil pada $y_0$ tidak memengaruhi nilai absolut di masa depan.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi visual grafik pertumbuhan dan peluruhan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengenali ciri kelengkungan (cekung atas vs. cekung bawah) dan perilaku asimtotik dari empat pola dasar keluaran model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri kelengkungan (cekung atas vs. cekung bawah) dan perilaku asimtotik dari empat pola dasar keluaran model.</p>
  <h4>Poin bahasan</h4><ul><li>Eksponensial naik: naik, cekung atas, tak terbatas.</li><li>Peluruhan eksponensial: turun, cekung atas, asimtot 0.</li><li>Pertumbuhan terbatas (jenuh): naik, cekung bawah, asimtot $L$.</li><li>Kurva S (logistik): titik belok di tengah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Cek tanda turunan pertama ($y'$) untuk arah dan turunan kedua ($y''$) untuk kelengkungan kurva. [S1] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar sketsa kasar data $(t, y)$ terlebih dahulu untuk memilih keluarga model yang masuk akal sebelum mencocokkan parameter. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data tinggi tanaman muda yang awalnya melaju cepat lalu melambat mendekati 120 cm jelas lebih cocok dengan model kurva S atau pertumbuhan terbatas daripada eksponensial murni. Latihan: Tentukan tanda $y'$ dan $y''$ pada setiap kuadran waktu model logistik.</p>
  <h4>Batas Cakupan</h4><p>Analisis bidang fase dua variabel berada pada Blueprint Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menyediakan intuisi visual sebelum rumus eksplisit tiap model.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan garis lurus atau eksponensial pada data yang sudah mulai mendatar (jenuh).</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja pemodelan terapan: merumuskan, membaca, dan menguji</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menetapkan siklus empat langkah Giordano dkk. dalam menginterpretasikan model pertumbuhan dan peluruhan secara bertanggung jawab.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan siklus empat langkah Giordano dkk. dalam menginterpretasikan model pertumbuhan dan peluruhan secara bertanggung jawab.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi fenomena dan asumsi penyederhanaan.</li><li>Pemilihan struktur model yang cocok.</li><li>Estimasi parameter dan pembacaan keluaran.</li><li>Validasi terhadap data di luar sampel dan batas validitas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Siklus: <code>Observasi -> Asumsi -> Model -> Kalibrasi -> Uji Residu -> Batas Validitas</code>. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu catat minimal satu asumsi utama yang mungkin dilanggar di lapangan ketika menyajikan angka ramalan model. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Prediksi populasi bakteri dengan model eksponensial sah untuk fase log (beberapa jam awal), tetapi pasti gagal ketika nutrisi habis atau racun menumpuk. Latihan: Sebutkan 2 asumsi tersembunyi di balik model peluruhan zat dalam ruangan.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemodelan satu peubah waktu; sistem multivariabel dibahas di Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja pengikat bagi seluruh bab Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada perhitungan angka akhir tanpa mengecek apakah nilainya masuk akal secara fisik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pertumbuhan Eksponensial sebagai Keluaran Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas interpretasi, karakteristik numerik, dan batas penggunaan keluaran model pertumbuhan eksponensial $y(t) = y_0 e^{kt}$.</p>
  <details>
  <summary><h3>A. Bentuk baku keluaran dan transformasi basis $a^t$ ke $e^{kt}$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengonversi secara tepat antara representasi pertumbuhan periodik diskret $y_0 a^t$ dan bentuk eksponensial alami $y_0 e^{kt}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara tepat antara representasi pertumbuhan periodik diskret $y_0 a^t$ dan bentuk eksponensial alami $y_0 e^{kt}$.</p>
  <h4>Poin bahasan</h4><ul><li>Faktor pertumbuhan per satuan waktu $a = 1 + g$.</li><li>Konstanta laju kontinu $k = \ln a$.</li><li>Kesetaraan $y_0 a^t = y_0 e^{(\ln a)t}$.</li><li>Perbedaan laju nominal $g$ dan kontinu $k$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$k = \ln(1 + g) \iff g = e^k - 1$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah faktor pertumbuhan persentase tahunan ke laju kontinu dengan mengambil logaritma natural dari $(1 + g)$. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pertumbuhan 20% per jam ($a=1,20$) setara dengan $k = \ln(1,20) = 0,18232\,\text{jam}^{-1}$, bukan $0,20$. Latihan: Konversi $k = 0,08\,\text{tahun}^{-1}$ menjadi persentase pertumbuhan tahunan $g$.</p>
  <h4>Batas Cakupan</h4><p>Kaidah bunga majemuk perbankan dibahas terpisah pada cabang Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan bahasa laju persentase populer dengan model kontinu.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pertumbuhan 20%/jam sama persis dengan $y_0 e^{0,20 t}$.</p>
  </details>
  <details>
  <summary><h3>B. Sifat kelipatan konstan pada selang waktu seragam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memanfaatkan sifat khas bahwa rasio $y(t + h)/y(t)$ selalu bernilai tetap $e^{kh}$ untuk mengenali perilaku eksponensial dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat khas bahwa rasio $y(t + h)/y(t)$ selalu bernilai tetap $e^{kh}$ untuk mengenali perilaku eksponensial dari data.</p>
  <h4>Poin bahasan</h4><ul><li>Selang waktu sama $h$.</li><li>Rasio tetap $y(t+h)/y(t) = e^{kh}$.</li><li>Uji tabel data cepat tanpa regresi.</li><li>Kontras dengan pertumbuhan linear (selisih tetap).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\frac{y(t + h)}{y(t)} = e^{kh} = \text{konstan}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio dua pengamatan berjarak waktu tetap di sepanjang tabel data untuk mengecek apakah pertumbuhannya benar-benar eksponensial. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Barisan populasi $[100, 150, 225, 337,5]$ pada $t=0,1,2,3$ memiliki rasio konstan $1,50$, menandakan pertumbuhan eksponensial murni. Latihan: Periksa apakah barisan $[100, 140, 190, 250]$ bersifat eksponensial atau bukan.</p>
  <h4>Batas Cakupan</h4><p>Derau pengukuran nyata membuat rasio sedikit berfluktuasi di sekitar nilai konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat skrining awal sebelum uji semi-log pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa dua titik pertama data untuk menyimpulkan perilaku eksponensial.</p>
  </details>
  <details>
  <summary><h3>C. Waktu penggandaan (doubling time) dan aturan praktis 70/72</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menurunkan rumus eksak waktu penggandaan $T_d$ serta menguji ketelitian aproksimasi populer aturan 70 untuk laju kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus eksak waktu penggandaan $T_d$ serta menguji ketelitian aproksimasi populer aturan 70 untuk laju kecil.</p>
  <h4>Poin bahasan</h4><ul><li>Waktu penggandaan $T_d = \frac{\ln 2}{k}$.</li><li>Sifat bebas dari nilai awal $y_0$.</li><li>Aproksimasi $T_d \approx \frac{69,3}{100 k}$ atau $\frac{70}{100 g}$.</li><li>Galat aproksimasi saat $g$ besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$T_d = \frac{\ln 2}{k} \approx \frac{0,69315}{k}$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus eksak $\ln 2 / k$ untuk perhitungan formal; gunakan aturan 70 hanya untuk taksiran cepat mental saat $g \le 10\%$. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $k = 0,05\,\text{tahun}^{-1}$, maka $T_d = 13,86$ tahun. Bila pertumbuhan diskret $g=5\%$, $T_d = \ln 2 / \ln 1,05 = 14,21$ tahun (bandingkan aturan 70: 14,0 th). Latihan: Hitung galat aturan 70 saat $g = 30\%$.</p>
  <h4>Batas Cakupan</h4><p>Konsep waktu penggandaan hanya valid selama laju relatif $k$ tetap konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi ukuran komunikasi utama laju pertumbuhan di biologi, demografi, dan ekonomi.</p>
  <h4>Kesalahan umum</h4><p>Menghitung aturan 70 dengan nilai desimal ($0,05$) alih-alih persen ($5$).</p>
  </details>
  <details>
  <summary><h3>D. Contoh terapan: kultur bakteri dan pertumbuhan penduduk awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerapkan model eksponensial untuk memproyeksikan populasi jangka pendek serta menentukan saat laju pertumbuhan mulai tidak realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan model eksponensial untuk memproyeksikan populasi jangka pendek serta menentukan saat laju pertumbuhan mulai tidak realistis.</p>
  <h4>Poin bahasan</h4><ul><li>Kultur bakteri fase eksponensial (log phase).</li><li>Populasi awal kota atau spesies introduksi.</li><li>Kecepatan waktu generasi.</li><li>Identifikasi ambang kapasitas sumber daya.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$N(t) = N_0 \cdot 2^{t / T_d} = N_0 e^{(\ln 2 / T_d) t}$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu waktu generasi atau penggandaan dari dua data observasi, lalu lakukan proyeksi jangka pendek disertai catatan batas sumber daya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bakteri dengan waktu generasi 20 menit dimulai dari 500 sel mencapai $500 \times 2^6 = 32.000$ sel dalam 2 jam, dan secara teoretis $500 \times 2^{36} \approx 3,4 \times 10^{13}$ sel dalam 12 jam jika tanpa hambatan. Latihan: Tentukan waktu saat populasi mencapai 100.000 sel.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kematian sel akibat penumpukan limbah atau habisnya media.</p>
  <h4>Keterkaitan</h4><p>Memberi ilustrasi nyata mengapa model logistik Bab 6 wajib diperkenalkan.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi proyeksi bakteri selama beberapa hari penuh memakai rumus eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Bahaya ekstrapolasi dan kegagalan fisik eksponensial tak terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan secara kuantitatif mengapa setiap proses pertumbuhan eksponensial nyata pasti melambat sebelum mencapai tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara kuantitatif mengapa setiap proses pertumbuhan eksponensial nyata pasti melambat sebelum mencapai tak hingga.</p>
  <h4>Poin bahasan</h4><ul><li>Ledakan skala numerik.</li><li>Batas massa, energi, dan ruang fisik.</li><li>Beda interpolasi vs. ekstrapolasi.</li><li>Penentuan horizon ramalan aman.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap batas kapasitas $M > y_0$, waktu tumbukan $t^* = \frac{1}{k}\ln(M/y_0)$ selalu berhingga. [S1] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu tumbukan $t^*$ terhadap batas fisik paling longgar (misal kapasitas wadah atau luas lahan) untuk memeriksa keabsahan jangka panjang model. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pertumbuhan kontinu $k = 7\%$/tahun ($T_d \approx 9,90$ th) dalam 100 tahun menghasilkan kelipatan $e^{7} \approx 1.096,6$ kali lipat (lebih dari $2^{10} = 1.024$); sebagai pembanding, pertumbuhan diskret tahunan $g = 7\%$/tahun ($T_d \approx 10,24$ th) menghasilkan $1,07^{100} \approx 867,7$ kali lipat. Latihan: Hitung kapan populasi dengan laju 2%/tahun meningkat 100 kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi batas matematis murni tanpa hambatan fisik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi konseptual menuju model pertumbuhan terbatas Bab 5 dan 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka proyeksi eksponensial 50 tahun ke depan sebagai rencana kapasitas pasti.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Peluruhan Eksponensial dan Waktu Paruh</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji keluaran model peluruhan eksponensial $y(t) = y_0 e^{-\lambda t}$ beserta aplikasinya pada radioaktivitas, farmakokinetika, dan pelemahan sinyal.</p>
  <details>
  <summary><h3>A. Parameter peluruhan $\lambda$, waktu paruh, dan umur rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menghubungkan konstanta peluruhan $\lambda > 0$ dengan waktu paruh ($t_{1/2}$) dan konstanta waktu / umur rata-rata ($\tau = 1/\lambda$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan konstanta peluruhan $\lambda > 0$ dengan waktu paruh ($t_{1/2}$) dan konstanta waktu / umur rata-rata ($\tau = 1/\lambda$).</p>
  <h4>Poin bahasan</h4><ul><li>Konstanta peluruhan $\lambda > 0$.</li><li>Waktu paruh $t_{1/2} = \frac{\ln 2}{\lambda}$.</li><li>Konstanta waktu $\tau = \frac{1}{\lambda}$ (sisa $e^{-1} \approx 36,79\%$).</li><li>Hubungan $t_{1/2} = \tau \ln 2$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = y_0 e^{-\lambda t} = y_0 \left(\frac{1}{2}\right)^{t / t_{1/2}}$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih parameterisasi paling komunikatif bagi bidang pembaca: $t_{1/2}$ untuk kimia/kedokteran, $\tau$ untuk fisika/rekayasa. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zat dengan waktu paruh 6 jam memiliki $\lambda = 0,11552\,\text{jam}^{-1}$ dan $\tau = 8,656$ jam. Setelah 18 jam (3 waktu paruh), tersisa tepat $12,5\%$ dari dosis awal. Latihan: Berapa persen yang tersisa setelah $5\tau$?</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk peluruhan orde pertama (laju proporsional langsung terhadap sisa zat).</p>
  <h4>Keterkaitan</h4><p>Melengkapi versi pertumbuhan Bab 2 dengan perilaku menuju asimtot nol.</p>
  <h4>Kesalahan umum</h4><p>Mengira setelah 2 kali waktu paruh ($2 t_{1/2}$) seluruh zat habis (0%) padahal masih tersisa 25%.</p>
  </details>
  <details>
  <summary><h3>B. Peluruhan radioaktif dan prinsip penanggalan radiokarbon</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengaplikasikan rumus waktu paruh isotop karbon-14 ($t_{1/2} \approx 5.730$ tahun) untuk mengestimasi umur sampel organik kuno.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaplikasikan rumus waktu paruh isotop karbon-14 ($t_{1/2} \approx 5.730$ tahun) untuk mengestimasi umur sampel organik kuno.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio isotop $^{14}\text{C}/^{12}\text{C}$ awal atmosfer.</li><li>Penghentian asupan karbon saat organisme mati.</li><li>Rumus invers penentuan umur $t = -\frac{t_{1/2}}{\ln 2}\ln(y/y_0)$.</li><li>Sensitivitas ketidakpastian umur terhadap salah ukur rasio.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$t = \frac{t_{1/2}}{\ln 2} \ln\left(\frac{y_0}{y}\right)$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur fraksi aktivitas sisa $y/y_0$, ambil logaritma naturalnya, lalu kalikan dengan $\tau = 5.730 / \ln 2 \approx 8.267$ tahun. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sampel kayu purba yang mempertahankan 30% kadar karbon-14 awal diperkirakan berumur $t = (5730/\ln 2)\ln(1/0,30) \approx 9953$ tahun. Latihan: Hitung umur sampel bila tersisa 65% kadar awal.</p>
  <h4>Batas Cakupan</h4><p>Penanggalan arkeologi nyata memerlukan kurva kalibrasi variasi $^{14}\text{C}$ atmosfer historis.</p>
  <h4>Keterkaitan</h4><p>Contoh klasik inversi eksponensial untuk estimasi waktu mundur.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penanggalan karbon-14 untuk sampel batuan berumur jutaan tahun yang melampaui batas deteksi.</p>
  </details>
  <details>
  <summary><h3>C. Eliminasi obat satu kompartemen dalam farmakokinetika</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menafsirkan penurunan konsentrasi plasma obat setelah dosis tunggal intravena bolus melalui laju eliminasi orde pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan penurunan konsentrasi plasma obat setelah dosis tunggal intravena bolus melalui laju eliminasi orde pertama.</p>
  <h4>Poin bahasan</h4><ul><li>Konsentrasi awal $C_0 = D / V_d$.</li><li>Tetapan eliminasi $k_e$ dan waktu paruh plasma.</li><li>Aturan praktis 5 waktu paruh untuk pembersihan (~97%).</li><li>Kaitan dengan interval pemberian dosis.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$C(t) = C_0 e^{-k_e t}$, dengan fraksi tereliminasi setelah $n$ waktu paruh sebesar $1 - 2^{-n}$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu yang dibutuhkan agar konsentrasi turun dari $C_0$ hingga ambang minimum efektif terapeutik (MEC). [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obat dengan $C_0 = 20$ mg/L dan $t_{1/2} = 4$ jam turun ke ambang efektif 5 mg/L tepat dalam 8 jam (2 waktu paruh), sehingga interval dosis wajar adalah tiap 8 jam. Latihan: Hitung sisa konsentrasi setelah 20 jam (5 waktu paruh).</p>
  <h4>Batas Cakupan</h4><p>Model edukasi satu kompartemen sederhana; tidak mencakup metabolisme jenuh (Michaelis-Menten) atau dosis ganda klinis.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi lintas bidang model peluruhan matematika.</p>
  <h4>Kesalahan umum</h4><p>Memakai model eksponensial untuk menentukan dosis pasien nyata tanpa pengawasan medis.</p>
  </details>
  <details>
  <summary><h3>D. Pelemahan intensitas (atenuasi) cahaya dan sinyal terhadap jarak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerapkan hukum Beer-Lambert sebagai analogi spasial dari peluruhan eksponensial (variabel bebas jarak $x$, bukan waktu $t$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum Beer-Lambert sebagai analogi spasial dari peluruhan eksponensial (variabel bebas jarak $x$, bukan waktu $t$).</p>
  <h4>Poin bahasan</h4><ul><li>Intensitas awal $I_0$.</li><li>Koefisien atenuasi $\mu$ (satuan $\text{panjang}^{-1}$).</li><li>Ketebalan setengah nilai (half-value layer, HVL).</li><li>Sifat aditif absorbansi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$I(x) = I_0 e^{-\mu x}$, dengan $\text{HVL} = \frac{\ln 2}{\mu}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti sumbu waktu $t$ menjadi jarak tempuh $x$ untuk mengukur pengurangan intensitas radiasi atau cahaya menembus lapisan medium homogen. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lapisan air dengan HVL 10 meter menurunkan intensitas cahaya hingga 6,25% ($1/16$) pada kedalaman 40 meter. Latihan: Berapa tebal pelindung yang diperlukan untuk menahan 99% intensitas awal?</p>
  <h4>Batas Cakupan</h4><p>Hukum Beer-Lambert berlaku ketat pada berkas monokromatik dan medium tidak menyerap non-linear.</p>
  <h4>Keterkaitan</h4><p>Memperluas pemahaman peluruhan dari domain waktu ke domain ruang.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan koefisien atenuasi tanpa memperhatikan kesesuaian satuan cm vs. meter.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran waktu tunggu menuju ambang batas tertentu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup merumuskan prosedur umum untuk mencari waktu $t^*$ ketika besaran yang meluruh menyentuh nilai ambang aman $y_{\text{aman}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan prosedur umum untuk mencari waktu $t^*$ ketika besaran yang meluruh menyentuh nilai ambang aman $y_{\text{aman}}$.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan target $y_0 e^{-\lambda t^*} = y_{\text{aman}}$.</li><li>Solusi logaritmik $t^* = \frac{1}{\lambda}\ln(y_0 / y_{\text{aman}})$.</li><li>Dampak peningkatan $\lambda$ terhadap pemendekan $t^*$.</li><li>Pengaruh tingkat awal $y_0$ yang logaritmik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$t^* = \frac{1}{\lambda} \ln\left(\frac{y_0}{y_{\text{aman}}}\right)$ untuk $0 \lt y_{\text{aman}} \lt y_0$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa menggandakan dosis awal $y_0$ hanya menambah waktu tunggu sebesar tepat satu waktu paruh ($t_{1/2}$). [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila kontaminan meluruh dengan $\lambda = 0,2\,\text{hari}^{-1}$ dari 100 ppm menuju batas aman 5 ppm, waktu tunggu adalah $(1/0,2)\ln(20) \approx 14,98$ hari. Latihan: Hitung waktu tunggu bila kadar awal naik menjadi 200 ppm.</p>
  <h4>Batas Cakupan</h4><p>Tidak valid jika $y_{\text{aman}} \ge y_0$ atau $y_{\text{aman}} \le 0$.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola penyelesaian invers yang dipakai ulang di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengambil logaritma natural saat memindahkan eksponen ke ruas sebelah.</p>
  </details>
  <details>
  <summary><h3>F. Peluruhan multi-eksponensial dan kombinasi dua komponen laju</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengidentifikasi kapan data peluruhan tidak cukup dijelaskan oleh satu nilai $\lambda$ melainkan oleh superposisi dua komponen dengan waktu paruh berbeda (fraksi cepat dan fraksi lambat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan data peluruhan tidak cukup dijelaskan oleh satu nilai $\lambda$ melainkan oleh superposisi dua komponen dengan waktu paruh berbeda (fraksi cepat dan fraksi lambat).</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk jumlah dua eksponensial $y(t) = A_1 e^{-\lambda_1 t} + A_2 e^{-\lambda_2 t}$ dengan $\lambda_1 > \lambda_2 > 0$.</li><li>Perilaku domain awal (didominasi komponen cepat $\lambda_1$) vs. domain ekor panjang (didominasi komponen lambat $\lambda_2$).</li><li>Teknik pemisahan kurva (curve peeling / metode feathering) pada plot semilog.</li><li>Bahaya salah mengira kurva cekung pada plot semilog sebagai peluruhan satu parameter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$A_1, A_2 > 0$ adalah kontribusi awal komponen cepat dan lambat; $\lambda_1 > \lambda_2 > 0$ adalah konstanta peluruhan masing-masing dalam satuan $\text{waktu}^{-1}$; total awal $y(0) = A_1 + A_2$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Model: $y(t) = A_1 e^{-\lambda_1 t} + A_2 e^{-\lambda_2 t}$. Langkah feathering: (1) Buat plot $\ln y(t)$ terhadap $t$ dan ambil bagian ekor saat $t$ besar untuk mengestimasi garis lurus $\ln A_2 - \lambda_2 t$. (2) Hitung selisih residual $r(t) = y(t) - \hat{A}_2 e^{-\hat{\lambda}_2 t}$ pada $t$ kecil. (3) Buat plot $\ln r(t)$ terhadap $t$ untuk memperoleh estimasi $\hat{A}_1$ dan $\hat{\lambda}_1$. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Isotop campuran atau pelepasan obat dua fase memiliki $A_1 = 80$, $\lambda_1 = 0,50\,\text{jam}^{-1}$ (fase cepat) dan $A_2 = 20$, $\lambda_2 = 0,05\,\text{jam}^{-1}$ (fase lambat). Pada $t = 0$, $y(0) = 100$. Pada $t = 10$ jam, komponen cepat tersisa $80 e^{-5} \approx 0,54$ sementara komponen lambat tersisa $20 e^{-0,5} \approx 12,13$ sehingga ekor kurva sepenuhnya dikendalikan komponen lambat. Latihan: Jika $y(15) = 9,49$ dan $y(20) = 7,36$, estimasikan $\lambda_2$ dari kemiringan semilog lalu cari waktu hingga $y(t)$ turun di bawah $2,0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada identifikasi empiris dua komponen terpisah untuk model 1D; pemodelan kompartemen kopel berbasis matriks nilai eigen dibahas di cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 tentang peluruhan satu parameter dan menyiapkan kepekaan diagnostik residu pada Bab 12 serta Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan satu regresi linear pada plot semilog untuk data dua komponen sehingga mengestimasi waktu aman terlalu cepat dan meleset di ekor kurva.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Relaksasi Menuju Nilai Asimtotik (Pendinginan Newton dan Konvergensi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model perubahan yang menuju nilai keseimbangan bukan nol $y_{\text{eq}} \neq 0$, seperti pendinginan benda dan penyesuaian suhu ruangan.</p>
  <details>
  <summary><h3>A. Formulasi pergeseran variabel dan hukum pendinginan Newton</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerangkan bagaimana selisih keadaan terhadap lingkungan $u(t) = y(t) - T_{\text{env}}$ meluruh secara eksponensial menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan bagaimana selisih keadaan terhadap lingkungan $u(t) = y(t) - T_{\text{env}}$ meluruh secara eksponensial menuju nol.</p>
  <h4>Poin bahasan</h4><ul><li>Suhu lingkungan konstan $T_{\text{env}}$.</li><li>Selisih suhu $u(t) = T(t) - T_{\text{env}}$.</li><li>Solusi keluaran $T(t) = T_{\text{env}} + (T_0 - T_{\text{env}})e^{-kt}$.</li><li>Sifat simetri pemanasan ($T_0 \lt T_{\text{env}}$) dan pendinginan ($T_0 > T_{\text{env}}$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$T(t) = T_{\text{env}} + (T_0 - T_{\text{env}}) e^{-kt}$, dengan $k > 0$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan $T_{\text{env}}$ dari seluruh data pengamatan suhu terlebih dahulu sehingga masalah kembali tepat menjadi peluruhan eksponensial Bab 3. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kopi $90^\circ\text{C}$ di ruangan $25^\circ\text{C}$ dengan $k=0,08\,\text{menit}^{-1}$ bersuhu $T(10) = 25 + 65 e^{-0,8} = 54,21^\circ\text{C}$. Latihan: Hitung waktu saat suhu kopi mencapai $50^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi suhu lingkungan $T_{\text{env}}$ tetap konstan dan tidak ada perubahan fasa (misal membeku).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi peluruhan eksponensial menuju asimtot nol menjadi asimtot sembarang.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu awal $90^\circ\text{C}$ langsung ke rumus $90 e^{-kt}$ tanpa mengurangkan suhu ruangan.</p>
  </details>
  <details>
  <summary><h3>B. Analogi waktu paruh selisih terhadap lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan bahwa bukan suhu absolut yang terbagi dua setiap $t_{1/2}$, melainkan selisih suhu terhadap lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa bukan suhu absolut yang terbagi dua setiap $t_{1/2}$, melainkan selisih suhu terhadap lingkungan.</p>
  <h4>Poin bahasan</h4><ul><li>Selisih awal $\Delta_0 = T_0 - T_{\text{env}}$.</li><li>Waktu paruh selisih $t_{1/2} = \ln 2 / k$.</li><li>Pengurangan 50%, 75%, 87,5% dari jarak ke lingkungan.</li><li>Pengukuran cepat $k$ dari dua observasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$T(t + t_{1/2}) - T_{\text{env}} = \frac{1}{2}\left(T(t) - T_{\text{env}}\right)$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selisih $T(t) - T_{\text{env}}$ untuk menaksir kapan benda mencapai 90% atau 95% penyesuaian menuju suhu kamar. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika benda $85^\circ\text{C}$ mendingin menjadi $55^\circ\text{C}$ (selisih turun dari $60^\circ\text{C}$ ke $30^\circ\text{C}$) dalam 12 menit di ruang $25^\circ\text{C}$, maka $t_{1/2} = 12$ menit dan 12 menit kemudian suhunya menjadi $40^\circ\text{C}$. Latihan: Tentukan suhu setelah 36 menit.</p>
  <h4>Batas Cakupan</h4><p>Bila suhu lingkungan berfluktuasi musiman, asimtot berubah menjadi fungsi waktu $T_{\text{env}}(t)$.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan estimasi parameter tanpa perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Membagi dua suhu absolut Celsius atau Fahrenheit tanpa memperhitungkan titik acuan lingkungan.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi waktu mundur dalam kasus penentuan waktu kejadian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengaplikasikan rumus invers pendinginan Newton untuk memperkirakan berapa lama waktu berlalu sejak benda berada pada suhu awal $T_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaplikasikan rumus invers pendinginan Newton untuk memperkirakan berapa lama waktu berlalu sejak benda berada pada suhu awal $T_0$.</p>
  <h4>Poin bahasan</h4><ul><li>Suhu awal diketahui $T_0$ (misal suhu normal $37^\circ\text{C}$).</li><li>Dua pengukuran suhu berurutan $T_1, T_2$ untuk mencari $k$.</li><li>Pencarian waktu lalu $\Delta t_0$.</li><li>Ketidakpastian akibat perubahan suhu ruang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$k = \frac{1}{\Delta t}\ln\left(\frac{T_1 - T_{\text{env}}}{T_2 - T_{\text{env}}}\right)$ dan $t_{\text{lalu}} = \frac{1}{k}\ln\left(\frac{T_0 - T_{\text{env}}}{T_1 - T_{\text{env}}}\right)$. [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sepasang pembacaan suhu pada selang waktu diketahui guna menghitung $k$ terlebih dahulu, baru hitung mundur menuju $T_0$. [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kasus benda yang mulai mendingin dari $T_0=37^\circ\text{C}$ di ruang $20^\circ\text{C}$, terukur $32^\circ\text{C}$ lalu 1 jam kemudian $29^\circ\text{C}$: $k = \ln(12/9) = 0,2877\,\text{jam}^{-1}$ sehingga sudah berlalu $\approx 1,21$ jam. Latihan: Evaluasi sensitivitas hasil jika suhu ruang ternyata $22^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Dalam konteks nyata, kehilangan panas dipengaruhi radiasi dan aliran udara yang menyimpang dari Newton sederhana.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan daya guna praktis dua titik pengukuran untuk menghilangkan ketidaktahuan parameter $k$.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selisih linear sederhana (derajat per jam) untuk memperkirakan waktu mundur.</p>
  </details>
  <details>
  <summary><h3>D. Aplikasi lain: pengisian kapasitor dan adaptasi belajar menuju jenuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memperlihatkan kesamaan bentuk matematis kurva konvergensi $y(t) = L - (L - y_0)e^{-kt}$ di berbagai disiplin terapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan kesamaan bentuk matematis kurva konvergensi $y(t) = L - (L - y_0)e^{-kt}$ di berbagai disiplin terapan.</p>
  <h4>Poin bahasan</h4><ul><li>Tegangan pengisian kapasitor RC menuju $V_{\text{sumber}}$.</li><li>Adaptasi suhu benda dingin yang dihangatkan.</li><li>Kurva penguasaan keterampilan sederhana menuju plafon $L$.</li><li>Konsentrasi gas dalam ruang berventilasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = L(1 - e^{-t/\tau})$ bila $y_0 = 0$, mencapai $63,2\%$ di $t=\tau$ dan $95\%$ di $t=3\tau$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup kenali tiga parameter: titik awal $y_0$, nilai plafon $L$, dan konstanta waktu $\tau = 1/k$. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ventilasi ruangan dengan laju pertukaran udara 4 kali/jam ($\tau=15$ menit), 95% udara lama tergantikan dalam sekitar $3\tau = 45$ menit. Latihan: Hitung waktu mencapai 99% dari nilai plafon $L$ dalam kelipatan $\tau$.</p>
  <h4>Batas Cakupan</h4><p>Analogi kurva belajar bersifat deskriptif sederhana dan mengabaikan faktor lupa/kelelahan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan keseragaman pola matematika lintas fenomena alam dan teknik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju kenaikan awal $y'(0)$ akan bertahan konstan hingga menyentuh nilai plafon $L$.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh kesalahan asumsi nilai asimtot $L$ terhadap estimasi $k$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menganalisis mengapa kesalahan kecil dalam menentukan $T_{\text{env}}$ atau plafon $L$ menimbulkan distorsi besar pada plot semi-log.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa kesalahan kecil dalam menentukan $T_{\text{env}}$ atau plafon $L$ menimbulkan distorsi besar pada plot semi-log.</p>
  <h4>Poin bahasan</h4><ul><li>Bias kelengkungan pada $\ln|y(t) - L|$.</li><li>Nilai $L$ terlalu tinggi vs. terlalu rendah.</li><li>Uji sensitivitas dengan menggeser $L$.</li><li>Pengenalan regresi non-linear.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $L$ sejati berbeda dari $\hat{L}$ yang diasumsikan, grafik $\ln|y(t) - \hat{L}|$ terhadap $t$ akan tampak melengkung, bukan garis lurus. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelurusan grafik semi-log; apabila melengkung sistematis pada data bersih, koreksi kembali estimasi asimtot $L$. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pendinginan benda di ruang yang diam-diam memanas dari $25^\circ\text{C}$ ke $28^\circ\text{C}$, memakai $T_{\text{env}}=25^\circ\text{C}$ menghasilkan taksiran $k$ yang terlalu rendah pada ekor waktu panjang. Latihan: Jelaskan arah lengkungan bila nilai $\hat{L}$ dipilih terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>Untuk estimasi simultan $(L, y_0, k)$, gunakan regresi non-linear (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menjadi peringatan penting bagi pembaca yang memproses data eksperimen nyata.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan nilai asimtot $L$ secara sembarang tanpa uji residu kelurusan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Model Pertumbuhan Terbatas (Concave Exponential / von Bertalanffy)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model pertumbuhan cekung ke bawah yang langsung melaju paling cepat di awal lalu melambat asimtotik menuju kapasitas maksimum $L$.</p>
  <details>
  <summary><h3>A. Struktur keluaran model pertumbuhan terbatas dan perbedaannya dengan logistik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membedakan bentuk pertumbuhan terbatas murni ($y' \propto L - y$, tanpa titik belok) dari kurva S logistik ($y' \propto y(L-y)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bentuk pertumbuhan terbatas murni ($y' \propto L - y$, tanpa titik belok) dari kurva S logistik ($y' \propto y(L-y)$).</p>
  <h4>Poin bahasan</h4><ul><li>Laju sebanding sisa ruang $L - y$.</li><li>Laju pertumbuhan maksimum terjadi di $t = 0$.</li><li>Tidak ada titik belok ($y'' \lt 0$ selalu).</li><li>Kesesuaian pada fenomena difusi, penjualan adopsi pasca-puncak, dan panjang ikan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = L - (L - y_0)e^{-kt}$ untuk $0 \le y_0 \lt L$ dan $k > 0$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa laju tambahan $\Delta y / \Delta t$ pada data: bila selalu menurun monoton sejak awal waktu, pilih model pertumbuhan terbatas ini daripada logistik. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila seekor ikan memiliki panjang awal 5 cm dan panjang asimtotik 50 cm dengan $k=0,4\,\text{tahun}^{-1}$, panjang pada tahun ke-2 adalah $50 - 45 e^{-0,8} = 29,78$ cm. Latihan: Buktikan bahwa laju pertumbuhan $y'(t)$ mengecil eksponensial terhadap waktu.</p>
  <h4>Batas Cakupan</h4><p>Tidak cocok untuk populasi biologis yang dimulai sangat kecil lalu mengalami percepatan dulu.</p>
  <h4>Keterkaitan</h4><p>Mengontraskan langsung dua model ber-asimtot sebelum masuk ke Bab 6 (logistik).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan model kurva S logistik untuk data yang sudah langsung melambat dari titik awal.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi jarak ke plafon dan waktu mencapai 90% kapasitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menurunkan waktu yang dibutuhkan sistem untuk menutup fraksi $p$ dari jarak awal $(L - y_0)$ menuju kapasitas maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan waktu yang dibutuhkan sistem untuk menutup fraksi $p$ dari jarak awal $(L - y_0)$ menuju kapasitas maksimum.</p>
  <h4>Poin bahasan</h4><ul><li>Jarak tersisa $d(t) = L - y(t)$.</li><li>Fraksi penutupan celah $p \in (0, 1)$.</li><li>Waktu pencapaian $t_p = -\frac{1}{k}\ln(1 - p)$.</li><li>Independensi dari nilai awal $y_0$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$t_{90\%} = \frac{\ln 10}{k} \approx \frac{2,3026}{k}$, dan $t_{95\%} = \frac{\ln 20}{k} \approx \frac{2,9957}{k}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $t_{50\%}, t_{90\%}, t_{99\%}$ sebagai patokan jadwal kejenuhan praktis sistem. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem yang menutup 50% celah ke plafon dalam 1 tahun memerlukan sekitar 3,32 tahun untuk mencapai 90% penutupan dan 6,64 tahun untuk 99%. Latihan: Hitung waktu mencapai 80% bila $k = 0,25\,\text{bulan}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Secara matematis sistem tidak pernah tepat menyentuh $L$ dalam waktu berhingga.</p>
  <h4>Keterkaitan</h4><p>Memberi ukuran jadwal pencapaian target yang mudah dipahami manajer proyek.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu mencapai 100% plafon dengan rumus logaritma (menghasilkan tak hingga).</p>
  </details>
  <details>
  <summary><h3>C. Aplikasi pada kejenuhan pasar dan difusi informasi terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggunakan model pertumbuhan terbatas untuk menggambarkan tingkat penetrasi informasi ketika seluruh populasi terpapar media massa seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan model pertumbuhan terbatas untuk menggambarkan tingkat penetrasi informasi ketika seluruh populasi terpapar media massa seragam.</p>
  <h4>Poin bahasan</h4><ul><li>Total populasi sasaran $L$.</li><li>Pengaruh tunggal sumber eksternal (iklan/berita).</li><li>Pengabaian efek mulut-ke-mulut (word-of-mouth).</li><li>Estimasi jangkauan kampanye.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$N(t) = L(1 - e^{-kt})$ bila $N(0) = 0$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan fraksi populasi yang telah mengetahui informasi pada dua titik waktu awal untuk menaksir kecepatan penyebaran $k$. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila 40% dari 100.000 warga mendengar pengumuman dalam 2 hari pertama dari siaran serentak, nilai $k = -\frac{1}{2}\ln(0,6) = 0,2554\,\text{hari}^{-1}$. Latihan: Proyeksi persentase warga yang tahu pada hari ke-5.</p>
  <h4>Batas Cakupan</h4><p>Jika penyebaran didorong interaksi antar-individu, model logistik (Bab 6) jauh lebih tepat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemodelan sosial sederhana dengan diferensiasi bentuk kurva.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh target pasar potensial $L$ bersifat statis dan tak pernah jenuh.</p>
  </details>
  <details>
  <summary><h3>D. Model von Bertalanffy dalam pertumbuhan panjang dan bobot organisme</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memperkenalkan perluasan alometrik $W(t) = W_\infty (1 - b e^{-kt})^3$ sebagai aplikasi klasik biologi perikanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan perluasan alometrik $W(t) = W_\infty (1 - b e^{-kt})^3$ sebagai aplikasi klasik biologi perikanan.</p>
  <h4>Poin bahasan</h4><ul><li>Panjang asimtotik $L_\infty$.</li><li>Koefisien pertumbuhan $k$.</li><li>Hubungan bobot-panjang $W \propto L^3$.</li><li>Perbedaan kurva panjang (cekung) vs. bobot (kurva S).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$L(t) = L_\infty(1 - e^{-k(t - t_0)})$ dan $W(t) = W_\infty(1 - e^{-k(t - t_0)})^3$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bentuk linear untuk panjang tubuh dan bentuk pangkat tiga untuk biomassa guna menggambarkan fase percepatan bobot awal. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika panjang ikan telah mencapai 50% dari $L_\infty$, bobotnya baru mencapai $0,5^3 = 12,5\%$ dari bobot maksimum $W_\infty$. Latihan: Hitung persentase bobot ketika panjang mencapai 80% dari $L_\infty$.</p>
  <h4>Batas Cakupan</h4><p>Parameter $(L_\infty, k, t_0)$ bergantung pada suhu air dan ketersediaan pakan ekosistem.</p>
  <h4>Keterkaitan</h4><p>Memperkaya cakupan contoh lintas disiplin biologi terapan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus panjang linear langsung untuk memprediksi biomassa/bobot panen.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memilih pertumbuhan terbatas dibanding regresi linear sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyusun uji diagnostik praktis untuk membedakan data pertumbuhan melambat dari garis lurus biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun uji diagnostik praktis untuk membedakan data pertumbuhan melambat dari garis lurus biasa.</p>
  <h4>Poin bahasan</h4><ul><li>Selisih berurutan $\Delta y_t$ yang menurun.</li><li>Pola residu berbentuk kurva U terbalik pada regresi linear.</li><li>Stabilitas ekstrapolasi.</li><li>Interpretasi batas fisik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika regresi linear menghasilkan residu positif di tengah dan negatif di kedua ujung waktu, pertimbangkan bentuk cekung $L - Ce^{-kt}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $R^2$ dan terutama pola residu antara model linear dan pertumbuhan terbatas sebelum menarik kesimpulan. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data pertumbuhan 10 bulan pertama bisa tampak lurus dengan $R^2 = 0,97$, namun residu yang melengkung memperingatkan bahwa model linear akan terlalu optimistis di bulan ke-18. Latihan: Identifikasi dua bahaya ekstrapolasi linear pada data jenuh.</p>
  <h4>Batas Cakupan</h4><p>Uji formal pemilihan model (AIC/BIC) dibahas ringkas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian pemilihan bentuk fungsional sebelum masuk ke model logistik.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat angka $R^2$ tinggi pada model linear tanpa memplot grafik residu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Model Logistik Satu Spesies (Pertumbuhan Kurva S)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji karakteristik lengkap keluaran model logistik Verhulst: percepatan awal, titik belok kapasitas separuh, dan stabilitas menuju daya dukung $K$.</p>
  <details>
  <summary><h3>A. Bentuk baku kurva logistik dan makna tiga parameter $(y_0, r, K)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan peran laju intrinsik $r$, daya dukung lingkungan $K$, dan ukuran awal $y_0$ dalam membentuk kurva sigmoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran laju intrinsik $r$, daya dukung lingkungan $K$, dan ukuran awal $y_0$ dalam membentuk kurva sigmoid.</p>
  <h4>Poin bahasan</h4><ul><li>Laju intrinsik $r > 0$.</li><li>Daya dukung (carrying capacity) $K > 0$.</li><li>Bentuk keluaran $y(t) = \frac{K}{1 + A e^{-rt}}$ dengan $A = \frac{K - y_0}{y_0}$.</li><li>Perilaku batas $t \to \infty \implies y(t) \to K$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = \frac{K}{1 + \left(\frac{K - y_0}{y_0}\right) e^{-rt}}$. [S1] [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu konstanta rasio $A = (K - y_0)/y_0$, lalu evaluasi $y(t)$ untuk serangkaian waktu guna memplot kurva sigmoid simetris. [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $K=1.000$, $y_0=50$ ($A=19$), dan $r=0,5$, maka pada $t=6$: $y(6) = 1000/(1 + 19 e^{-3}) = 513,89$. Latihan: Hitung $y(0)$, $y(4)$, dan $y(12)$ untuk memverifikasi bentuk kurva S.</p>
  <h4>Batas Cakupan</h4><p>Kapasitas $K$ diasumsikan konstan sepanjang waktu; kasus $K(t)$ berubah disinggung pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjadi model paling ikonik dalam pertumbuhan populasi dan difusi terbatas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju pertumbuhan aktual sama dengan $r$ di sepanjang kurva padahal menurun linear menuju 0 saat $y \to K$.</p>
  </details>
  <details>
  <summary><h3>B. Titik belok simetris di $y = K/2$ dan laju pertumbuhan maksimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membuktikan bahwa kecepatan pertumbuhan absolut maksimum (MSY alami) terjadi tepat ketika populasi mencapai separuh daya dukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kecepatan pertumbuhan absolut maksimum (MSY alami) terjadi tepat ketika populasi mencapai separuh daya dukung.</p>
  <h4>Poin bahasan</h4><ul><li>Laju sesaat $y' = r y(1 - y/K)$.</li><li>Maksimum parabola di $y^* = K/2$.</li><li>Nilai laju maksimum $\max y' = \frac{r K}{4}$.</li><li>Waktu titik belok $t^* = \frac{\ln A}{r}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t^*) = \frac{K}{2}$, $t^* = \frac{1}{r}\ln\left(\frac{K - y_0}{y_0}\right)$, dan $y'(t^*) = \frac{rK}{4}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan lokasi puncak laju pertumbuhan tahunan pada data historis untuk menaksir nilai separuh daya dukung $K/2$ secara cepat. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada contoh $K=1.000, y_0=50, r=0,5$, puncak pertumbuhan terjadi pada $t^* = \ln(19)/0,5 = 5,89$ dengan laju maksimum $0,5 \times 1000 / 4 = 125$ unit/waktu. Latihan: Tentukan nilai $t^*$ bila $y_0=100$ (sisanya tetap).</p>
  <h4>Batas Cakupan</h4><p>Untuk kurva S tidak simetris seperti Gompertz (Bab 7), titik belok tidak terletak di $K/2$.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi konsep pemanenan berkelanjutan maksimum pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira perlambatan pertumbuhan pasca-$K/2$ menandakan bencana, padahal merupakan sifat alami logistik.</p>
  </details>
  <details>
  <summary><h3>C. Perilaku fase awal mirip eksponensial dan fase akhir mirip jenuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan bagaimana kurva logistik menyambungkan pertumbuhan eksponensial (saat $y \ll K$) dengan pertumbuhan terbatas (saat $y \approx K$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana kurva logistik menyambungkan pertumbuhan eksponensial (saat $y \ll K$) dengan pertumbuhan terbatas (saat $y \approx K$).</p>
  <h4>Poin bahasan</h4><ul><li>Aproksimasi awal $y \ll K \implies y(t) \approx y_0 e^{rt}$.</li><li>Aproksimasi akhir $K - y \ll K \implies K - y(t) \propto e^{-rt}$.</li><li>Simetri rotasional $180^\circ$ di sekitar $(t^*, K/2)$.</li><li>Batas waktu transisi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu dari 10% menuju 90% kapasitas: $\Delta t_{10\to 90} = \frac{2 \ln 9}{r} \approx \frac{4,3944}{r}$. [S1] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemiringan awal pada data saat masih di bawah $0,1 K$ dengan kemiringan akhir saat di atas $0,9 K$ untuk menguji simetri logistik. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah teknologi baru dengan $r=0,8\,\text{tahun}^{-1}$ membutuhkan sekitar $4,3944 / 0,8 = 5,49$ tahun untuk melompat dari adopsi 10% ke adopsi 90%. Latihan: Hitung waktu dari 5% ke 95% kapasitas.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan data hanya di fase awal (di bawah 20% $K$) hampir mustahil membedakan eksponensial dari logistik secara akurat.</p>
  <h4>Keterkaitan</h4><p>Menegaskan hubungan struktural antara Bab 2, Bab 5, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengestimasi $K$ secara presisi hanya dari 3 titik data fase awal.</p>
  </details>
  <details>
  <summary><h3>D. Linearisasi logit untuk mengenali dan menaksir parameter logistik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengubah kurva logistik menjadi garis lurus $\ln\left(\frac{y}{K - y}\right) = \ln\left(\frac{y_0}{K - y_0}\right) + rt$ bila nilai $K$ diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah kurva logistik menjadi garis lurus $\ln\left(\frac{y}{K - y}\right) = \ln\left(\frac{y_0}{K - y_0}\right) + rt$ bila nilai $K$ diketahui.</p>
  <h4>Poin bahasan</h4><ul><li>Transformasi odds/logit $\ln\left(\frac{y}{K - y}\right)$.</li><li>Kemiringan garis = laju intrinsik $r$.</li><li>Titik potong sumbu vertikal = $\ln(y_0/(K-y_0))$.</li><li>Keterbatasan saat $y \ge K$ akibat derau.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\ln\left(\frac{y(t)}{K - y(t)}\right) = rt - \ln A$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan nilai kandidat $K$ di atas seluruh data pengamatan, plot transformasi logit terhadap waktu, dan periksa kelurusannya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data $[50, 120, 270, 500, 730, 880]$ dengan $K=1.000$, nilai logit berturut-turut $[-2,94; -1,99; -0,99; 0; +0,99; +1,99]$ membentuk garis lurus nyaris sempurna bergradien $r \approx 0,99$. Latihan: Apa yang terjadi pada rumus logit jika satu titik data kebetulan bernilai $1.010$ akibat derau?</p>
  <h4>Batas Cakupan</h4><p>Metode logit tidak dapat diterapkan langsung jika $K$ belum diketahui; gunakan nonlinear least squares (Bab 12).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat uji diagnostik cepat bagi kurva sigmoid.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma biasa $\ln y$ alih-alih $\ln(y/(K-y))$ untuk menguji kelurusan logistik.</p>
  </details>
  <details>
  <summary><h3>E. Kasus khusus kondisi awal di atas daya dukung ($y_0 > K$)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerangkan perilaku keluaran logistik saat ukuran populasi awal melampaui daya dukung lingkungan (overshoot awal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan perilaku keluaran logistik saat ukuran populasi awal melampaui daya dukung lingkungan (overshoot awal).</p>
  <h4>Poin bahasan</h4><ul><li>Nilai $A = (K - y_0)/y_0$ bernilai negatif ($-1 \lt A \lt 0$).</li><li>Populasi turun monoton menuju $K$.</li><li>Tidak pernah jatuh di bawah $K$.</li><li>Bentuk cekung ke atas sepanjang waktu.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y_0 > K$: $y(t) = \frac{K}{1 - |A| e^{-rt}}$ menurun asimtotik dari $y_0$ menuju $K$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa untuk seluruh $t > 0$, penyebut tetap berada dalam rentang $(0, 1)$ sehingga $y(t) > K$ selalu. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila 1.500 rusa dimasukkan ke pulau berdaya dukung $K=1.000$ dengan $r=0,4$, populasi perlahan menyusut menjadi $1000/(1 - (1/3)e^{-0,4t})$ menuju 1.000. Latihan: Hitung populasi pada $t=3$ tahun.</p>
  <h4>Batas Cakupan</h4><p>Dalam ekosistem nyata, overshoot ekstrem dapat merusak daya dukung $K$ secara permanen.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh spektrum kondisi awal model logistik satu spesies.</p>
  <h4>Kesalahan umum</h4><p>Mengira rumus logistik tidak sah atau selalu menghasilkan pembagian nol bila $y_0 > K$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Variasi Kurva S: Gompertz, Richards, dan Daya Dukung Berubah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model logistik simetris menjadi kurva pertumbuhan asimetris untuk fenomena tumor, adopsi pasar, dan populasi dengan lingkungan berubah.</p>
  <details>
  <summary><h3>A. Model pertumbuhan Gompertz dan titik belok di $K/e$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan struktur kurva S asimetris Gompertz yang melaju lebih awal dan melambat lebih panjang dibanding logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur kurva S asimetris Gompertz yang melaju lebih awal dan melambat lebih panjang dibanding logistik.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk keluaran $y(t) = K \exp(-b e^{-rt})$.</li><li>Titik belok di $y^* = K/e \approx 0,3679 K$.</li><li>Aplikasi klasik pada pertumbuhan tumor dan mortalitas.</li><li>Perbandingan asimetri vs. logistik ($0,5 K$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = K e^{-b e^{-rt}}$, dengan $b = \ln(K / y_0) > 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi puncak laju pertumbuhan terhadap estimasi plafon $K$: jika puncak terjadi sekitar 35%-40% dari $K$, uji model Gompertz. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $K=1.000, y_0=50$, maka $b = \ln(20) = 2,9957$ dan puncak laju pertumbuhan terjadi saat $y^* = 1000/e = 367,9$, lebih awal daripada logistik ($500$). Latihan: Hitung waktu $t^*$ saat $y(t^*) = K/e$ untuk $r=0,5$.</p>
  <h4>Batas Cakupan</h4><p>Memiliki perlambatan ekor panjang menuju $K$ yang kadang kurang akurat bila ada batas tegas.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif utama pertama ketika simetri logistik gagal menjelaskan data.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh kurva S otomatis memiliki titik belok tepat di separuh kapasitas.</p>
  </details>
  <details>
  <summary><h3>B. Kurva logistik tergeneralisasi (Model Richards) dengan parameter bentuk $\nu$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memperkenalkan satu parameter bentuk $\nu > 0$ yang menyatukan logistik, Gompertz, dan von Bertalanffy dalam satu keluarga kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan satu parameter bentuk $\nu > 0$ yang menyatukan logistik, Gompertz, dan von Bertalanffy dalam satu keluarga kurva.</p>
  <h4>Poin bahasan</h4><ul><li>Parameter bentuk $\nu > 0$.</li><li>Titik belok pada fraksi $K (1 + \nu)^{-1/\nu}$.</li><li>Kasus khusus $\nu = 1$: logistik simetris.</li><li>Kasus limit $\nu \to 0^+$: Gompertz.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y(t) = K \left[1 + A e^{-rt}\right]^{-1/\nu}$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model Richards hanya jika tersedia titik data cukup banyak di sepanjang fase awal, puncak, dan pelandaian. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika $\nu = 1$, titik belok jatuh di $K \cdot 2^{-1} = 0,5 K$; ketika $\nu = 2$, titik belok bergeser ke $K \cdot 3^{-1/2} \approx 0,577 K$. Latihan: Periksa bentuk rumus saat $\nu = 1$ dan cocokkan dengan Bab 6A.</p>
  <h4>Batas Cakupan</h4><p>Penambahan parameter $\nu$ memperbesar risiko over-fitting dan kolinearitas dengan $(r, K)$ pada data sedikit.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jembatan fleksibel antara model klasik dan pemodelan empiris.</p>
  <h4>Kesalahan umum</h4><p>Mengestimasi 4 parameter Richards dari hanya 5-6 titik data pengamatan.</p>
  </details>
  <details>
  <summary><h3>C. Daya dukung berubah terhadap waktu $K(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengulas secara kualitatif bagaimana perubahan teknologi, lahan, atau musim membuat kapasitas lingkungan tidak lagi tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas secara kualitatif bagaimana perubahan teknologi, lahan, atau musim membuat kapasitas lingkungan tidak lagi tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Kapasitas musiman $K(t) = K_0 + K_1 \sin(\omega t)$.</li><li>Kapasitas tumbuh bertahap (lompatan teknologi).</li><li>Efek keterlambatan (lag) populasi mengikuti $K(t)$.</li><li>Bahaya menganggap puncak lokal sebagai $K$ permanen.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pola tren logistik bertingkat (bi-logistic): dua gelombang kurva S berurutan seiring lonjakan kapasitas baru. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah lonjakan kedua pada data historis disebabkan oleh perubahan teknologi/regulasi yang memperbesar daya dukung $K$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Populasi manusia global dan kapasitas komputasi kerap tampak mengikuti serangkaian kurva S bertingkat saat muncul inovasi pertanian atau semikonduktor baru. Latihan: Sketsa perilaku populasi bila $K$ turun mendadak 30% di tengah jalan.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian analitik tertutup untuk $K(t)$ sembarang umumnya tidak ada sehingga perlu evaluasi numerik.</p>
  <h4>Keterkaitan</h4><p>Menghindari interpretasi kaku bahwa $K$ bersifat abadi dalam ilmu sosial dan ekonomi.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan pelandaian sementara populasi sebagai batas akhir sebelum memeriksa kemungkinan pergeseran $K$.</p>
  </details>
  <details>
  <summary><h3>D. Model difusi Bass (inovasi eksternal + imitasi internal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggabungkan model pertumbuhan terbatas (iklan $p$) dan model logistik (mulut-ke-mulut $q$) untuk menggambarkan adopsi produk baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan model pertumbuhan terbatas (iklan $p$) dan model logistik (mulut-ke-mulut $q$) untuk menggambarkan adopsi produk baru.</p>
  <h4>Poin bahasan</h4><ul><li>Koefisien inovasi eksternal $p > 0$.</li><li>Koefisien imitasi internal $q > 0$.</li><li>Laju adopsi baru $f(t) = (p + q F(t))(1 - F(t))$.</li><li>Kasus khusus $p=0$ (logistik murni) dan $q=0$ (eksponensial terbatas).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$F(t) = \frac{1 - e^{-(p+q)t}}{1 + (q/p) e^{-(p+q)t}}$, dengan jumlah pengadopsi $N(t) = M \cdot F(t)$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati apakah adopsi awal bermula lambat (didominasi $q$) atau langsung melesat curam dari nol (didominasi $p$). [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Produk elektronik konsumen dengan kampanye media massa moderat ($p=0,03$) dan rekomendasi teman kuat ($q=0,38$) menunjukkan puncak penjualan tahunan setelah beberapa tahun lalu melandai. Latihan: Tunjukkan bahwa jika $q=0$, $F(t)$ menyusut tepat ke model Bab 5C.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan pengaruh harga dinamis atau persaingan antar-merek.</p>
  <h4>Keterkaitan</h4><p>Menjadi penerapan paling populer kurva S dalam riset pemasaran dan ekonomi terapan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan puncak penjualan tahunan (turunan $F'$) dengan titik jenuh kumulatif ($F \approx 1$).</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan visual dan numerik: Logistik vs. Gompertz vs. Bass</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyusun panduan seleksi praktis ketiga kurva S berdasarkan bentuk ekor awal, lokasi puncak laju, dan jumlah parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan seleksi praktis ketiga kurva S berdasarkan bentuk ekor awal, lokasi puncak laju, dan jumlah parameter.</p>
  <h4>Poin bahasan</h4><ul><li>Posisi titik belok relatif terhadap $K$.</li><li>Jumlah parameter bebas.</li><li>Ketersediaan data di sekitar puncak.</li><li>Kemudahan interpretasi substantif.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio titik belok: Gompertz ($0,368$), Logistik ($0,500$), Bass (bergantung $p/q$). [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai laju diskret $\Delta y_t$ dari data dan amati simetri naik-turunnya sebelum memilih salah satu dari ketiga model. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kenaikan menuju puncak laju berlangsung dalam 2 bulan tetapi pelandaian sesudah puncak memakan waktu 5 bulan, model asimetris Gompertz lebih tepat daripada logistik simetris. Latihan: Tentukan model paling hemat parameter untuk data berderau sedikit.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kuantitatif akhir wajib memakai uji residu dan kriteria informasi Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dengan ketajaman memilih keluarga kurva S.</p>
  <h4>Kesalahan umum</h4><p>Memilih model hanya karena nama paling populer tanpa melihat simetri data.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Efek Ambang, Pemanenan, dan Perubahan Perilaku Populasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana satu suku tambahan (seperti pemanenan konstan atau batas kepunahan minimum Allee) dapat mengubah total nasib keluaran populasi.</p>
  <details>
  <summary><h3>A. Efek Allee sederhana dan batas populasi minimum (threshold)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan fenomena ketika kepadatan populasi terlalu rendah sehingga laju pertumbuhan justru menjadi negatif menuju kepunahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena ketika kepadatan populasi terlalu rendah sehingga laju pertumbuhan justru menjadi negatif menuju kepunahan.</p>
  <h4>Poin bahasan</h4><ul><li>Ambang batas minimum $A$ ($0 \lt A \lt K$).</li><li>Tiga titik ekuilibrium: $0$ (stabil), $A$ (tak stabil), $K$ (stabil).</li><li>Bila $y_0 \lt A$: punah menuju $0$.</li><li>Bila $y_0 > A$: tumbuh menuju $K$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y' = r y \left(1 - \frac{y}{K}\right)\left(\frac{y}{A} - 1\right)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan diagram garis fasa 1D (tanda $y'$ di tiap interval $[0, A], [A, K], (K, \infty)$) untuk membaca langsung arah nasib populasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika spesies langka memiliki $A=200$ dan $K=2.000$, penurunan populasi akibat bencana dari 250 ke 180 individu dapat memicu kepunahan alami meski lingkungan masih mampu menampung 2.000 individu. Latihan: Tentukan nasib populasi untuk $y_0 = 150, 200, 350, 2.500$.</p>
  <h4>Batas Cakupan</h4><p>Bentuk polinomial kubik di atas bersifat kualitatif untuk mempelajari ambang kritis.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan fenomena ambang batas (tipping point) dalam satu variabel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap populasi kecil yang masih positif ($y_0 > 0$) pasti mampu pulih kembali seperti pada logistik biasa.</p>
  </details>
  <details>
  <summary><h3>B. Pemanenan dengan laju konstan (constant-rate harvesting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menganalisis dampak pengambilan sejumlah tetap $H$ individu per satuan waktu dari populasi logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak pengambilan sejumlah tetap $H$ individu per satuan waktu dari populasi logistik.</p>
  <h4>Poin bahasan</h4><ul><li>Laju bersih $y' = r y(1 - y/K) - H$.</li><li>Batas pemanenan berkelanjutan maksimum $H_{\max} = \frac{rK}{4}$.</li><li>Dua ekuilibrium baru saat $H \lt H_{\max}$.</li><li>Bahaya keruntuhan mendadak bila $H > H_{\max}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekuilibrium diperoleh dari $r y(1 - y/K) = H$, dengan syarat riil diskriminan $\Delta \ge 0 \iff H \le \frac{rK}{4}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $H$ dengan puncak parabola $\frac{rK}{4}$ untuk mengetahui apakah tingkat panen berada dalam zona aman atau zona keruntuhan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $r=0,4$ dan $K=1.000$, panen maksimum berkelanjutan adalah $H_{\max} = 100$ unit/tahun. Memanen 105 unit/tahun akan membuat populasi runtuh menuju nol meski populasi awal masih 900. Latihan: Tentukan dua titik ekuilibrium saat $H = 75$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi panen tetap mengabaikan perubahan biaya tangkapan saat populasi menipis.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh paling jernih mengenai bifurkasi pelana-simpul (saddle-node) terapan.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan kuota panen tetap tepat di angka $rK/4$ tanpa bantalan pengaman terhadap guncangan cuaca.</p>
  </details>
  <details>
  <summary><h3>C. Pemanenan proporsional terhadap usaha (constant-effort harvesting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membandingkan keamanan strategi panen proporsional $H(y) = q E y$ terhadap panen jumlah konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keamanan strategi panen proporsional $H(y) = q E y$ terhadap panen jumlah konstan.</p>
  <h4>Poin bahasan</h4><ul><li>Koefisien daya tangkap $q$ dan usaha $E$.</li><li>Laju bersih $y' = (r - qE)y - \frac{r}{K}y^2$.</li><li>Ekuilibrium stabil baru $y^* = K\left(1 - \frac{qE}{r}\right)$.</li><li>Stabilitas lebih tinggi dibanding kuota konstan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hasil panen ekuilibrium: $Y(E) = qE K\left(1 - \frac{qE}{r}\right)$, mencapai maksimum di $E_{\text{MSY}} = \frac{r}{2q}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan respons populasi terhadap guncangan penurunan sesaat: pada panen proporsional, jumlah tangkapan otomatis turun sehingga memberi waktu pulih. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $r=0,4$ dan $K=1.000$, jika usaha diatur tepat pada $qE = 0,2$, populasi stabil di $y^* = 500$ dan tetap menghasilkan panen optimal 100 unit/tahun secara lebih aman terhadap fluktuasi kecil. Latihan: Apa yang terjadi jika $qE > r$?</p>
  <h4>Batas Cakupan</h4><p>Masih berupa model agregat satu spesies tanpa struktur umur ikan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya memilih mekanisme kendali dalam manajemen sumber daya.</p>
  <h4>Kesalahan umum</h4><p>Mengira kuota konstan dan usaha konstan memiliki tingkat ketahanan risiko yang identik.</p>
  </details>
  <details>
  <summary><h3>D. Pembacaan kualitatif garis fasa 1D tanpa menyelesaikan rumus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggunakan tanda fungsi laju $f(y)$ pada sumbu vertikal untuk memprediksi sifat monoton dan tujuan akhir keluaran $y(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tanda fungsi laju $f(y)$ pada sumbu vertikal untuk memprediksi sifat monoton dan tujuan akhir keluaran $y(t)$.</p>
  <h4>Poin bahasan</h4><ul><li>Titik tetap $f(y^*) = 0$.</li><li>Stabil (panah menuju $y^*$) vs. tak stabil (panah menjauh).</li><li>Kemustahilan osilasi murni pada model otonom 1D.</li><li>Efisiensi analisis cepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $f'(y^*) \lt 0$ maka $y^*$ stabil lokal; jika $f'(y^*) > 0$ maka $y^*$ tak stabil lokal. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar kurva $f(y)$ terhadap $y$, tandai perpotongannya dengan sumbu datar, lalu beri panah kanan di area $f(y)>0$ dan panah kiri di area $f(y)\lt 0$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model $f(y) = y(2 - y)$, titik tetap berada di $y^* = 0$ ($f'(0) = 2 > 0$, tak stabil) dan $y^* = 2$ ($f'(2) = -2 \lt 0$, stabil), sehingga tanpa mencari rumus solusi eksplisit seluruh kondisi awal $y_0 > 0$ diketahui bergerak menuju $y^* = 2$. Latihan: Tentukan kestabilan seluruh titik tetap dari $f(y) = y(4-y)(y-1)$.</p>
  <h4>Batas Cakupan</h4><p>Model otonom 1D kontinu tidak dapat menghasilkan osilasi periodik; osilasi membutuhkan dua variabel (Buku 10-11) atau waktu tunda (Bab 9).</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi geometris khas Strogatz [S2].</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan integral rumit padahal pertanyaan hanya menanyakan batas akhir $t \to \infty$.</p>
  </details>
  <details>
  <summary><h3>E. Batas validitas asumsi deterministik di dekat titik kritis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan mengapa fluktuasi acak kecil menjadi sangat berbahaya saat populasi berada dekat ambang Allee atau panen maksimum $H_{\max}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa fluktuasi acak kecil menjadi sangat berbahaya saat populasi berada dekat ambang Allee atau panen maksimum $H_{\max}$.</p>
  <h4>Poin bahasan</h4><ul><li>Hilangnya ketahanan (resilience).</li><li>Perlambatan pemulihan (critical slowing down).</li><li>Risiko kepunahan stokastik.</li><li>Pentingnya prinsip kehati-hatian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Margin aman ekologi: $\Delta H = H_{\max} - H_{\text{aktual}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari mengoperasikan sistem sumber daya tepat di batas titik kritis deterministik; sisakan cadangan pengaman minimal 20%-30%. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua tahun kekeringan beruntun dapat mendorong populasi yang dikelola tepat di $H_{\max}$ jatuh melewati titik kritis tak stabil dan runtuh menuju kepunahan. Latihan: Diskusikan alasan biologis menjaga kuota tangkap di bawah MSY.</p>
  <h4>Batas Cakupan</h4><p>Simulasi stokastik demografis penuh berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dengan kesadaran risiko praktis model deterministik.</p>
  <h4>Kesalahan umum</h4><p>Menerima titik batas teoretis $H_{\max}$ sebagai target operasi harian tanpa margin kesalahan.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan risiko keruntuhan: pemanenan konstan versus usaha konstan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membandingkan stabilitas operasional dua rezim pemanenan (kuota tetap $H$ vs. proporsional $E y$) terhadap guncangan lingkungan dan ketidakpastian daya dukung $K$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan stabilitas operasional dua rezim pemanenan (kuota tetap $H$ vs. proporsional $E y$) terhadap guncangan lingkungan dan ketidakpastian daya dukung $K$.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan titik ekuilibrium pada $H = H_{\text{MSY}} = rK/4$ vs. $E = r/2$.</li><li>Sifat bifurkasi pelana-simpul pada kuota tetap yang memicu keruntuhan mendadak tanpa peringatan panjang.</li><li>Sifat penurunan halus menuju ekuilibrium baru pada strategi usaha konstan $E \lt r$.</li><li>Implikasi kebijakan margin keamanan (precautionary buffer) saat $K$ berfluktuasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$H$ adalah laju pemanenan absolut konstan ($\text{populasi}/\text{waktu}$); $E$ adalah koefisien usaha panen ($\text{waktu}^{-1}$); $H_{\text{MSY}} = rK/4$ adalah hasil lestari maksimum; rasio penyangga $\delta = (H_{\text{MSY}} - H)/H_{\text{MSY}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemanenan konstan: $\frac{dy}{dt} = r y(1 - y/K) - H$, stabil bila $H \lt rK/4$ dan $y(0) > y_-$ (ambang bawah). Pemanenan usaha konstan: $\frac{dy}{dt} = r y(1 - y/K) - E y = (r - E)y - \frac{r}{K}y^2$, memiliki ekuilibrium stabil tunggal $y^* = K(1 - E/r)$ selama $E \lt r$ dengan hasil panen $Y(E) = E K(1 - E/r)$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Populasi ikan memiliki $r = 0,6\,\text{tahun}^{-1}$ dan $K = 1000$ ton sehingga $H_{\text{MSY}} = 150$ ton/tahun. Jika kuota ditetapkan $H = 140$ ton/tahun dan kekeringan menurunkan $K$ sementara sebesar $10\%$ menjadi $900$ ton, maka $H_{\text{MSY}}$ baru menjadi $135$ ton/tahun ($\lt 140$): populasi jatuh menuju nol. Sebaliknya, dengan usaha konstan $E = 0,28\,\text{tahun}^{-1}$, saat $K$ turun ke $900$ ton, stok bergeser mulus ke $y^* = 900(1 - 0,28/0,6) = 480$ ton tanpa runtuh. Latihan: Hitung persentase penurunan $K$ maksimum yang masih aman untuk kuota $H = 120$ ton/tahun.</p>
  <h4>Batas Cakupan</h4><p>Fokus terbatas pada model skalar logistik satu spesies; dinamika predator-mangsa dan interaksi multi-spesies menjadi ruang lingkup Blueprint Buku 10.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung formulasi pemanenan konstan pada Bab 8B dan usaha konstan pada Bab 8C, serta menyiapkan analisis sensitivitas parameter pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hasil panen rata-rata MSY dengan target kuota operasional harian tanpa memperhitungkan ketidakpastian estimasi $r$ dan $K$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pertumbuhan dengan Waktu Tunda (Delay) dan Efek Siklus Sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan secara konseptual dan numerik mengapa jeda respons waktu antara perubahan populasi dan dampaknya dapat memicu overshoot serta osilasi.</p>
  <details>
  <summary><h3>A. Asal mula waktu tunda (time lag) dalam fenomena nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengidentifikasi sumber jeda respons di biologi (masa dewasa individu), ekonomi (waktu konstruksi pabrik), dan rekayasa (jeda transmisi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi sumber jeda respons di biologi (masa dewasa individu), ekonomi (waktu konstruksi pabrik), dan rekayasa (jeda transmisi).</p>
  <h4>Poin bahasan</h4><ul><li>Jeda kematangan/reproduksi $\tau > 0$.</li><li>Keterlambatan informasi umpan balik.</li><li>Pengaruh keadaan masa lalu $y(t - \tau)$.</li><li>Kontras dengan respons instan $y(t)$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan logistik bertunda (Hutchinson): $y'(t) = r y(t)\left(1 - \frac{y(t - \tau)}{K}\right)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan panjang waktu tunda alami sistem (misal masa kehamilan atau durasi bangun pabrik) sebelum menyimpulkan model instan cukup. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila sebuah industri melihat harga tinggi hari ini lalu membangun pabrik yang baru selesai 3 tahun kemudian ($\tau=3$), pasokan akan terus bertambah meski harga sudah mulai turun. Latihan: Beri 2 contoh waktu tunda dalam sistem biologi atau logistik.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian analitik persamaan diferensial tunda (DDE) tidak dibahas; fokus pada perilaku keluaran.</p>
  <h4>Keterkaitan</h4><p>Menjawab pertanyaan mengapa populasi nyata kerap berayun melewati $K$.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap osilasi populasi pasti disebabkan keberadaan predator eksternal.</p>
  </details>
  <details>
  <summary><h3>B. Tiga rezim perilaku keluaran logistik bertunda berdasarkan $r\tau$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengklasifikasikan keluaran berdasarkan besaran bilangan tak berdimensi $r\tau$: monoton, osilasi teredam, dan osilasi berulang (limit cycle).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan keluaran berdasarkan besaran bilangan tak berdimensi $r\tau$: monoton, osilasi teredam, dan osilasi berulang (limit cycle).</p>
  <h4>Poin bahasan</h4><ul><li>Parameter tak berdimensi $r\tau$.</li><li>$r\tau \lt 1/e \approx 0,368$: pendekatan monoton ke $K$.</li><li>$0,368 \lt r\tau \lt \pi/2 \approx 1,571$: overshoot dan osilasi teredam.</li><li>$r\tau > \pi/2$: osilasi periodik stabil berkelanjutan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang batas kestabilan linier: $r\tau = \frac{\pi}{2} \approx 1,5708$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung hasil kali laju pertumbuhan intrinsik $r$ dan jeda waktu $\tau$ untuk memperkirakan apakah sistem akan tenang menuju $K$ atau terus berayun. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $r=0,5\,\text{bulan}^{-1}$ dan $\tau=1$ bulan ($r\tau=0,5$), populasi akan sedikit melewati $K$ lalu mengayun meredam. Bila $\tau=4$ bulan ($r\tau=2,0$), populasi terus berayun naik-turun di sekitar $K$. Latihan: Hitung nilai $\tau$ kritis untuk $r=0,2\,\text{tahun}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Ambang eksak $\pi/2$ berasal dari linearisasi di sekitar ekuilibrium $K$.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan analisis parameter tak berdimensi tanpa rumus panjang.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $\tau$ saja tanpa mengalikannya dengan kecepatan respons $r$.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena overshoot dan siklus boom-bust dalam ekologi dan pasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membaca dampak praktis ketika populasi melonjak melampaui $K$ lalu merosot tajam di bawah $K$ sebelum pulih kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca dampak praktis ketika populasi melonjak melampaui $K$ lalu merosot tajam di bawah $K$ sebelum pulih kembali.</p>
  <h4>Poin bahasan</h4><ul><li>Puncak overshoot proporsional terhadap $r\tau$.</li><li>Lembah populasi sangat dekat nol pada $r\tau$ besar.</li><li>Siklus produksi ternak atau properti.</li><li>Risiko kepunahan saat lembah terlalu dalam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada $r\tau$ besar (misal $>2,5$), rasio puncak terhadap lembah dapat melebihi puluhan kali lipat. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati jarak waktu antara puncak ke puncak (periode osilasi) pada data empiris; untuk logistik bertunda mendekati $4\tau$. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada siklus panen serangga dengan jeda musim ($\tau = 1$ tahun), periode ayunan dari satu wabah puncak ke puncak berikutnya lazim berkisar sekitar 4 tahun. Latihan: Mengapa nilai lembah yang sangat rendah menjadi rawan bagi kelangsungan spesies?</p>
  <h4>Batas Cakupan</h4><p>Osilasi nyata juga dipengaruhi gangguan cuaca musiman yang tidak termasuk model otonom.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori DDE sederhana dengan fenomena nyata.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan penurunan tajam pasca-overshoot sebagai akhir permanen ekosistem.</p>
  </details>
  <details>
  <summary><h3>D. Simulasi diskret sederhana (Euler bertunda) untuk melihat keluaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyusun prosedur iterasi numerik sederhana $y_{n+1} = y_n + \Delta t \cdot r y_n (1 - y_{n-m}/K)$ untuk memplot perilaku tunda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur iterasi numerik sederhana $y_{n+1} = y_n + \Delta t \cdot r y_n (1 - y_{n-m}/K)$ untuk memplot perilaku tunda.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah waktu kecil $\Delta t$.</li><li>Indeks tunda bulat $m = \text{round}(\tau / \Delta t)$.</li><li>Sejarah awal untuk $t \in [-\tau, 0]$.</li><li>Deteksi ketidakstabilan numerik jika $\Delta t$ terlalu besar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y_{n+1} = y_n + \Delta t \cdot r y_n \left(1 - \frac{y_{n-m}}{K}\right)$. [S1] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan iterasi di lembar kerja atau skrip pendek dengan $\Delta t$ kecil (misal $\Delta t \le \tau / 20$) lalu plot kurva $y(t)$ untuk tiga nilai $r\tau$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan $\Delta t = 0,05$, $K=100$, $r=1,0$, dan $m=40$ ($\tau=2,0$), grafik segera menampilkan osilasi berulang yang melampaui 100 lalu turun ke bawah 50. Latihan: Uji perubahan hasil jika $\Delta t$ diperkecil separuh.</p>
  <h4>Batas Cakupan</h4><p>Metode Euler eksplisit digunakan khusus untuk eksplorasi visual; hindari untuk presisi tinggi jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan konsep kontinu dengan intuisi persamaan beda (Blueprint Buku 12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan langkah $\Delta t$ besar sehingga memicu osilasi palsu yang berasal dari galat numerik.</p>
  </details>
  <details>
  <summary><h3>E. Cara membedakan osilasi akibat tunda vs. interaksi dua spesies</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyusun checklist konseptual singkat guna membedakan penyebab siklus internal (delay) dari siklus eksternal (predator-prey di Buku 10).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist konseptual singkat guna membedakan penyebab siklus internal (delay) dari siklus eksternal (predator-prey di Buku 10).</p>
  <h4>Poin bahasan</h4><ul><li>Ketersediaan data spesies kedua (predator/kompetitor).</li><li>Hubungan periode siklus terhadap waktu generasi ($\approx 4\tau$).</li><li>Uji laboratorium isolasi satu spesies.</li><li>Batas cakupan Buku 09 vs. Buku 10.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika osilasi tetap terjadi kuat pada satu spesies terisolasi tanpa predator, hipotesis waktu tunda menjadi kandidat utama. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kemungkinan kedua mekanisme saat menganalisis data deret waktu siklus di alam. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Wabah kutu daun yang diisolasi dalam wadah laboratorium dengan pasokan makanan kontinu tetap dapat berayun karena jeda antara kepadatan populasi dan reproduksi. Latihan: Jelaskan perbedaan utama cakupan Buku 09 dan Buku 10.</p>
  <h4>Batas Cakupan</h4><p>Analisis lengkap sistem predator-prey menjadi fokus Blueprint Buku 10.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan tegas antar-buku di Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan model dua spesies bila data hanya menunjukkan satu variabel dengan jeda pematangan jelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pertumbuhan Relatif, Alometri, dan Hukum Pangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perbandingan dua besaran yang sama-sama bertumbuh (seperti panjang vs. massa, atau luas vs. volume) melalui hubungan alometrik dan skala log-log.</p>
  <details>
  <summary><h3>A. Penurunan hukum alometri dari perbandingan dua laju relatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan bahwa bila rasio dua laju pertumbuhan relatif konstan $\frac{y'/y}{x'/x} = b$, maka berlaku hukum pangkat $y = a x^b$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa bila rasio dua laju pertumbuhan relatif konstan $\frac{y'/y}{x'/x} = b$, maka berlaku hukum pangkat $y = a x^b$.</p>
  <h4>Poin bahasan</h4><ul><li>Besaran $x(t)$ dan $y(t)$ yang sama-sama tumbuh.</li><li>Konstanta alometrik (eksponen) $b$.</li><li>Isometri ($b=1$) vs. alometri positif/negatif.</li><li>Eliminasi variabel waktu $t$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\frac{1}{y}\frac{dy}{dt} = b \cdot \frac{1}{x}\frac{dx}{dt} \iff y = a x^b$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Eliminasi waktu $t$ untuk membandingkan langsung bentuk pertumbuhan dua komponen tubuh atau dua indikator ekonomi. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika massa otak $y$ bertumbuh 0,7 kali laju relatif massa tubuh $x$, maka berlaku $y = a x^{0,7}$ (alometri negatif). Latihan: Tunjukkan arti fisik jika $b > 1$ (misal capit kepiting yang tumbuh jauh lebih cepat dari tubuhnya).</p>
  <h4>Batas Cakupan</h4><p>Hukum pangkat alometrik sah hanya pada rentang skala ukuran tertentu di mana proporsi $b$ stabil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep laju relatif Bab 1A dengan perbandingan bentuk dan skala.</p>
  <h4>Kesalahan umum</h4><p>Mengira hubungan $y = a x^b$ menuntut $x$ dan $y$ selalu tumbuh eksponensial terhadap waktu.</p>
  </details>
  <details>
  <summary><h3>B. Skala luas-volume dan batas ukuran fisik organisme/struktur</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerangkan konsekuensi geometris $A \propto L^2$ dan $V \propto L^3$ terhadap laju metabolisme, pendinginan, dan kekuatan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan konsekuensi geometris $A \propto L^2$ dan $V \propto L^3$ terhadap laju metabolisme, pendinginan, dan kekuatan beban.</p>
  <h4>Poin bahasan</h4><ul><li>Skala linear $L$.</li><li>Luas permukaan $A \propto L^2$ (laju pendinginan/kekuatan penampang).</li><li>Volume/massa $V \propto L^3$ (produksi panas/beban berat).</li><li>Rasio luas/volume $A/V \propto L^{-1}$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh dimensi diperbesar $s$ kali, luas bertambah $s^2$ kali namun volume dan berat bertambah $s^3$ kali. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan eksponen $2/3$ ($A \propto V^{2/3}$) untuk membandingkan laju pertukaran panas antar-benda berukuran berbeda. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ukuran balok es digandakan panjangnya ($s=2$), beratnya naik 8 kali tetapi luas permukaannya hanya naik 4 kali, sehingga waktu mencair relatif jauh lebih lama. Latihan: Mengapa mamalia kecil kehilangan panas jauh lebih cepat dibanding mamalia besar?</p>
  <h4>Batas Cakupan</h4><p>Bentuk geometri kompleks nyata (seperti usus atau paru-paru fraktal) meningkatkan luas efektif di atas skala $L^2$.</p>
  <h4>Keterkaitan</h4><p>Memberi aplikasi lintas disiplin fisika dan biologi yang sangat konkret.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan panjang 2 kali lipat hanya menggandakan volume atau kebutuhan material.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Kleiber dan skala energi terhadap massa tubuh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memperkenalkan contoh empiris terkenal hukum pangkat $B \approx B_0 M^{3/4}$ yang menghubungkan laju metabolisme basal dengan massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan contoh empiris terkenal hukum pangkat $B \approx B_0 M^{3/4}$ yang menghubungkan laju metabolisme basal dengan massa.</p>
  <h4>Poin bahasan</h4><ul><li>Eksponen empiris $3/4$ (0,75) vs. prediksi permukaan $2/3$ (0,67).</li><li>Laju metabolisme per kilogram $B/M \propto M^{-1/4}$.</li><li>Rentang keberlakuan dari mamalia kecil hingga besar.</li><li>Debat teoretis sumber eksponen $3/4$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$B = B_0 M^{0,75} \implies \frac{B}{M} = B_0 M^{-0,25}$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan eksponen $0,75$ saat menaksir kebutuhan energi kasar dua spesies dengan beda massa besar. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mamalia bermassa 10.000 kali lebih berat tidak memerlukan 10.000 kali lebih banyak energi basal, melainkan sekitar $10.000^{0,75} = 1.000$ kali lebih banyak. Latihan: Hitung rasio kebutuhan energi per kg kedua mamalia tersebut.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksponen aktual bervariasi sedikit antar-kelompok taksonomi (misal burung vs. reptil vs. tumbuhan).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peranan hukum pangkat sebagai jembatan teori dan data empiris.</p>
  <h4>Kesalahan umum</h4><p>Menganggap eksponen 0,75 sebagai konstanta mutlak bebas pengecualian untuk seluruh makhluk hidup.</p>
  </details>
  <details>
  <summary><h3>D. Uji grafik log-log untuk mengekstrak parameter $(a, b)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengubah hukum pangkat $y = a x^b$ menjadi persamaan garis lurus $\ln y = \ln a + b \ln x$ agar mudah diuji dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hukum pangkat $y = a x^b$ menjadi persamaan garis lurus $\ln y = \ln a + b \ln x$ agar mudah diuji dari data.</p>
  <h4>Poin bahasan</h4><ul><li>Transformasi ganda logaritma $\ln x$ dan $\ln y$.</li><li>Kemiringan garis lurus = eksponen $b$.</li><li>Intersep vertikal = $\ln a$.</li><li>Perbedaan penting plot semi-log vs. log-log.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\ln y = \ln a + b \ln x$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $(\ln x, \ln y)$ untuk hukum pangkat, berbeda dengan plot $(t, \ln y)$ untuk pertumbuhan eksponensial. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila pasangan $(x, y) = [(2, 12), (4, 48), (8, 192)]$ diubah ke logaritma natural, kemiringan garis tepat $b = 2,0$ dan intersep $\ln a = \ln 3$ sehingga $y = 3 x^2$. Latihan: Tentukan nilai $a$ dan $b$ bila plot $\log_{10} y$ vs. $\log_{10} x$ memiliki intersep 0,5 dan gradien 1,5.</p>
  <h4>Batas Cakupan</h4><p>Regresi OLS di ruang log-log meminimalkan galat relatif, bukan galat absolut.</p>
  <h4>Keterkaitan</h4><p>Membedakan secara tajam antara grafik semi-log (Bab 12) dan grafik log-log.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan plot semi-log untuk menguji hubungan hukum pangkat sehingga menghasilkan kurva melengkung.</p>
  </details>
  <details>
  <summary><h3>E. Elastisitas sebagai laju perubahan persentase per persentase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menafsirkan eksponen $b$ dalam hubungan $y = a x^b$ sebagai angka elastisitas konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan eksponen $b$ dalam hubungan $y = a x^b$ sebagai angka elastisitas konstan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi elastisitas $E_{y,x} = \frac{dy/y}{dx/x}$.</li><li>Elastisitas konstan sama dengan $b$.</li><li>Interpretasi praktis untuk kenaikan 1% pada $x$.</li><li>Aproksimasi cepat tanpa kalkulus ulang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $x$ naik 1%, maka $y$ berubah sekitar $b\%$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan eksponen $b$ langsung sebagai pengali persentase untuk perubahan kecil $x$ di sekitar rentang data. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada hukum $B = B_0 M^{0,75}$, kenaikan massa tubuh 4% meningkatkan laju metabolisme basal sekitar $0,75 \times 4\% = 3\%$. Latihan: Hitung persentase perubahan volume bola jika jari-jarinya naik 2% (pakai eksponen 3).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi elastisitas akurat untuk perubahan kecil (umumnya $\le 5\%$); untuk perubahan besar hitung nilai eksak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum memasuki topik model diskret dan perbandingan kontinu di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi linear $b \times 50\%$ untuk lonjakan $x$ sebesar 50%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Perbandingan Keluaran Diskret vs. Kontinu dan Aproksimasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kesetaraan dan penyimpangan antara pertumbuhan berbasis langkah waktu tetap (tahunan/bulanan) dan pembaruan kontinu.</p>
  <details>
  <summary><h3>A. Konversi tepat langkah diskret $y_n = y_0(1+g)^n$ ke kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memastikan perbandingan adil antara pengamatan tahunan diskret dan rumus eksponensial kontinu melalui $k = \ln(1 + g)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan perbandingan adil antara pengamatan tahunan diskret dan rumus eksponensial kontinu melalui $k = \ln(1 + g)$.</p>
  <h4>Poin bahasan</h4><ul><li>Pertumbuhan periodik $g$.</li><li>Laju kontinu ekuivalen $k = \ln(1+g)$.</li><li>Galat memakai $k \approx g$ saat $g$ besar.</li><li>Kapan model diskret lebih alami.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y_0(1+g)^n = y_0 e^{kn} \iff k = \ln(1 + g) = g - \frac{g^2}{2} + \frac{g^3}{3} - \dots$ [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan konversi logaritma natural saat memindahkan parameter antara buku teks ekologi diskret dan buku teks ODE kontinu. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pertumbuhan $g=50\%$ per tahun, laju kontinu ekuivalen adalah $k = \ln(1,5) = 0,4055$, bukan $0,50$ (memakai $e^{0,5}=1,6487$ meleset hampir 10% hanya dalam 1 tahun). Latihan: Hitung selisih relatif pada $g=2\%$ vs. $g=40\%$.</p>
  <h4>Batas Cakupan</h4><p>Untuk bunga tabungan dan kredit perbankan, gunakan konvensi Matematika Keuangan Buku 03.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali konversi basis pada Bab 2A dan menjembatani Buku 09 dengan Blueprint Buku 12 (Persamaan Beda).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $g$ dan $k$ dapat saling dipertukarkan bebas pada laju pertumbuhan tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Euler untuk menggali keluaran model dari laju perubahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membangun tabel angka keluaran $y(t)$ secara bertahap hanya dengan mengetahui rumus laju $y' = f(t, y)$ dan kondisi awal $y_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel angka keluaran $y(t)$ secara bertahap hanya dengan mengetahui rumus laju $y' = f(t, y)$ dan kondisi awal $y_0$.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah waktu seragam $h = \Delta t$.</li><li>Rumus iterasi $y_{k+1} = y_k + h f(t_k, y_k)$.</li><li>Konsep error lokal vs. global.</li><li>Perbaikan akurasi saat $h$ diperkecil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$y_{k+1} = y_k + h f(t_k, y_k)$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode Euler untuk memvisualisasikan keluaran model rumit dalam lembar kerja saat rumus tertutup tidak diketahui. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $y' = 0,2 y$ dengan $y(0)=100$ dan $h=1$, diperoleh $y_1=120, y_2=144$ (berada di bawah nilai kontinu eksak $100 e^{0,4}=149,18$). Latihan: Ulangi dengan $h=0,5$ untuk melihat galat menyusut sekitar separuh.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam metode numerik tingkat tinggi (Runge-Kutta dsb.) bukan fokus utama buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberi alat hitung mandiri yang praktis bagi pembaca.</p>
  <h4>Kesalahan umum</h4><p>Memakai langkah $h$ terlalu lebar pada kurva logistik sehingga keluaran melompat melewati $K$.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan tajam antara logistik diskret dan logistik kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memperingatkan pembaca bahwa versi diskret $x_{n+1} = r x_n (1 - x_n)$ bisa menghasilkan osilasi dan chaos yang tidak pernah ada pada logistik kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperingatkan pembaca bahwa versi diskret $x_{n+1} = r x_n (1 - x_n)$ bisa menghasilkan osilasi dan chaos yang tidak pernah ada pada logistik kontinu.</p>
  <h4>Poin bahasan</h4><ul><li>Logistik kontinu: selalu monoton menuju $K$.</li><li>Logistik diskret: stabil ($r \lt 3$), osilasi periodik ($3 \lt r \lt 3,57$), chaos ($r > 3,57$).</li><li>Alasan perbedaan: respons bertunda implisit satu langkah penuh.</li><li>Batas cakupan ke Buku 12.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta logistik: $x_{n+1} = r x_n (1 - x_n)$ dengan $x_n \in [0, 1]$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membedakan dua arti kata 'logistik' saat membaca literatur ekologi: kontinu (halus menuju $K$) vs. diskret (berpotensi chaos). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk spesies serangga yang seluruh dewasanya bereproduksi serentak setahun sekali lalu mati, model diskret relevan; untuk manusia atau bakteri kontinu, model kontinu lebih tepat. Latihan: Hitung 5 langkah pertama peta logistik untuk $r=3,2$ dan $x_0=0,2$.</p>
  <h4>Batas Cakupan</h4><p>Analisis bifurkasi penggandaan periode dan eksponen Lyapunov dibahas lanjut pada Buku 12.</p>
  <h4>Keterkaitan</h4><p>Mencegah kebingungan lintas buku di Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh model bernama 'logistik' pasti stabil menuju satu titik keseimbangan.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan skala waktu pengamatan agar diskretisasi akurat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menetapkan aturan praktis menentukan seberapa rapat interval sampling data $\Delta t$ dibandingkan konstanta waktu alami $\tau = 1/k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan praktis menentukan seberapa rapat interval sampling data $\Delta t$ dibandingkan konstanta waktu alami $\tau = 1/k$.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio $\Delta t / \tau$.</li><li>Risiko kehilangan informasi puncak laju jika $\Delta t$ terlalu jarang.</li><li>Rekomendasi minimal 5-10 titik per waktu penggandaan atau waktu paruh.</li><li>Biaya pengukuran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan praktis sampling: $\Delta t \le \frac{t_{1/2}}{5}$ atau $\Delta t \le \frac{T_d}{5}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mengumpulkan data eksperimen, taksir dulu waktu paruh kasar agar jadwal pengukuran tidak terlambat. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suatu reaksi kimia memiliki waktu paruh sekitar 10 menit, mengambil sampel setiap 30 menit akan kehilangan hampir seluruh bentuk kurva awal. Jadwalkan setiap 1-2 menit. Latihan: Tentukan jadwal sampling wajar untuk zat berwaktu paruh 4 jam.</p>
  <h4>Batas Cakupan</h4><p>Untuk data historis arsip yang sudah ada, kita hanya dapat menganalisis resolusi yang tersedia.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori model langsung dengan perancangan pengambilan data.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya 2 sampel pada rentang 5 waktu paruh lalu mencoba mengestimasi kurva eksponensial.</p>
  </details>
  <details>
  <summary><h3>E. Uji konsistensi satuan saat menggabungkan parameter lintas waktu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menghindari kesalahan fatal mencampur laju harian, mingguan, bulanan, dan tahunan dalam satu persamaan keluaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari kesalahan fatal mencampur laju harian, mingguan, bulanan, dan tahunan dalam satu persamaan keluaran.</p>
  <h4>Poin bahasan</h4><ul><li>Konversi laju $k_{\text{bulan}} = k_{\text{hari}} \times 30$.</li><li>Konversi waktu paruh $t_{1/2,\text{jam}} = t_{1/2,\text{hari}} \times 24$.</li><li>Pemeriksaan eksponen tak berdimensi $kt$.</li><li>Daftar konversi cepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Argumen fungsi eksponensial $e^{kt}$ wajib mutlak tidak bersatuan (dimensionless). [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tuliskan satuan di samping $k$ dan $t$ sebelum mengalikan keduanya pada setiap tahap perhitungan. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $k = 0,05\,\text{hari}^{-1}$ dan waktu ditanya dalam 2 minggu, wajib ubah $t = 14$ hari sehingga $kt = 0,70$ (bukan $0,05 \times 2 = 0,10$). Latihan: Konversi $k = 0,12\,\text{bulan}^{-1}$ menjadi satuan per tahun.</p>
  <h4>Batas Cakupan</h4><p>Pada konversi pertumbuhan diskret $g$, gunakan pangkat $(1+g)^{12}-1$, bukan perkalian linear $12g$.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 menuju kalibrasi data Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $k$ bersatuan per jam dengan $t$ bersatuan menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Estimasi Parameter dari Data Nyata dan Diagnostik Residu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prosedur praktis mengekstrak parameter model pertumbuhan/peluruhan dari data pengamatan berderau serta memeriksa kelayakan hasilnya.</p>
  <details>
  <summary><h3>A. Plot semi-logaritmik untuk uji cepat model eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggunakan transformasi $\ln y$ terhadap waktu $t$ untuk memeriksa kelurusan pola dan membaca langsung nilai $k$ serta $\ln y_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan transformasi $\ln y$ terhadap waktu $t$ untuk memeriksa kelurusan pola dan membaca langsung nilai $k$ serta $\ln y_0$.</p>
  <h4>Poin bahasan</h4><ul><li>Persamaan garis lurus $\ln y = \ln y_0 + k t$.</li><li>Regresi linear sederhana pada $(t_i, \ln y_i)$.</li><li>Pemulihan parameter $y_0 = e^{\text{intersep}}$ dan $k = \text{gradien}$.</li><li>Tanda kelengkungan bila model salah.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\hat{k} = \frac{\sum (t_i - \bar{t})(z_i - \bar{z})}{\sum (t_i - \bar{t})^2}$, dengan $z_i = \ln y_i$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot data di sumbu $(t, \ln y)$; jika pola tampak melengkung ke bawah, uji model pertumbuhan terbatas atau logistik. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila regresi semi-log menghasilkan $z = 4,605 + 0,15 t$, maka $y_0 = e^{4,605} \approx 100$ dan $k = 0,15$. Latihan: Tentukan tanda kemiringan untuk data peluruhan radioaktif.</p>
  <h4>Batas Cakupan</h4><p>Transformasi logaritma gagal bila ada data bernilai nol atau negatif akibat kesalahan ukur.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode skrining standar tercepat dalam analisis data pertumbuhan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 tetapi mengambil nilai kemiringan langsung sebagai $k$ tanpa dikali $\ln 10$.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan galat aditif vs. galat multiplikatif dalam regresi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan kapan transformasi log-linear tepat digunakan dan kapan regresi non-linear langsung (NLLS) lebih unggul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan transformasi log-linear tepat digunakan dan kapan regresi non-linear langsung (NLLS) lebih unggul.</p>
  <h4>Poin bahasan</h4><ul><li>Galat multiplikatif: derau proporsional terhadap $y$ (cocok untuk log-linear).</li><li>Galat aditif: varians derau konstan di semua $t$ (cocok untuk NLLS).</li><li>Efek titik ekor kecil pada peluruhan.</li><li>Bias pemulihan rata-rata.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>NLLS meminimalkan $\sum [y_i - f(t_i; \theta)]^2$, sedangkan log-linear meminimalkan $\sum [\ln y_i - \ln f(t_i; \theta)]^2$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati sebaran residu data asli: bila titik awal dan akhir sama-sama berderau $\pm 2$ unit tetap, gunakan NLLS; bila berderau $\pm 5\%$, gunakan log-linear. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada peluruhan zat dari 100 ke 1 dengan derau alat $\pm 0,5$ unit, di titik $y=1$ nilai derau bisa menjadi 50% sehingga metode log-linear memberi bobot berlebih pada noise ekor. Latihan: Pilih metode yang lebih tepat untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk sampel besar yang bersih, kedua metode memberi estimasi parameter yang sangat berdekatan.</p>
  <h4>Keterkaitan</h4><p>Mempertajam kualitas statistika dalam estimasi parameter.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan regresi log-linear secara membabi buta pada data yang memiliki nilai mendekati nol.</p>
  </details>
  <details>
  <summary><h3>C. Diagnostik plot residu dan deteksi bias sistematis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggunakan grafik residu $e_i = y_i - \hat{y}_i$ untuk memastikan tidak ada pola yang tertinggal yang tidak tertangkap model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan grafik residu $e_i = y_i - \hat{y}_i$ untuk memastikan tidak ada pola yang tertinggal yang tidak tertangkap model.</p>
  <h4>Poin bahasan</h4><ul><li>Residu acak tersebar merata di sekitar nol.</li><li>Pola U atau U terbalik (salah bentuk fungsional).</li><li>Heteroskedastisitas (kipas melebar).</li><li>Deteksi pencilan (outlier).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$e_i = y_i - \hat{y}_i$, dengan metrik ringkas $\text{RMSE} = \sqrt{\frac{1}{n}\sum e_i^2}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan berhenti pada angka $R^2$ tinggi; selalu periksa visual plot $e_i$ terhadap waktu $t_i$ untuk menangkap pola melengkung sistematis. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model eksponensial yang dipaksakan pada data logistik sering mencatat $R^2 > 0,95$ namun plot residunya jelas negatif-positif-negatif secara sistematis. Latihan: Jelaskan arti pola residu seperti kipas yang melebar seiring waktu.</p>
  <h4>Batas Cakupan</h4><p>Pada jumlah sampel sangat kecil ($n \lt 8$), uji visual residu memiliki keterbatasan daya deteksi.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang validasi wajib sebelum memercayai keluaran model.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $R^2 = 0,98$ otomatis membuktikan model eksponensial adalah model benar.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan antar-model menggunakan AIC dan validasi silang sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membandingkan model sederhana (2 parameter) terhadap model rumit (3-4 parameter) secara adil dengan memberi penalti kompleksitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan model sederhana (2 parameter) terhadap model rumit (3-4 parameter) secara adil dengan memberi penalti kompleksitas.</p>
  <h4>Poin bahasan</h4><ul><li>Prinsip penghematan (parsimony / Occam's razor).</li><li>Keseimbangan kecocokan vs. jumlah parameter $p$.</li><li>Uji tahan luar sampel (hold-out akhir waktu).</li><li>Bahaya over-fitting.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk sederhana $\text{AIC} \approx n \ln(\text{SSE}/n) + 2p$ (pilih nilai terkecil). [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sisihkan 20% titik pengamatan terakhir sebagai data uji, latih kedua model pada 80% data awal, lalu bandingkan galat prediksi RMSE di data uji. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila model Richards 4 parameter hanya menurunkan galat pelatihan sedikit dibanding logistik 3 parameter namun justru memperburuk galat prediksi data uji, pilih model logistik. Latihan: Hitung selisih AIC jika $n=20$ dan SSE turun dari 100 ke 95 saat $p$ naik dari 2 ke 4.</p>
  <h4>Batas Cakupan</h4><p>AIC bersifat pembandingan relatif antar-model pada dataset yang tepat sama.</p>
  <h4>Keterkaitan</h4><p>Memberi standar ilmiah objektif dalam memilih model pertumbuhan.</p>
  <h4>Kesalahan umum</h4><p>Selalu memilih model dengan parameter terbanyak karena selalu menghasilkan $R^2$ pelatihan tertinggi.</p>
  </details>
  <details>
  <summary><h3>E. Mengukur ketidakpastian parameter dan interval prediksi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerangkan mengapa satu angka estimasi titik (misal $\hat{K} = 1.050$) harus selalu disertai rentang ketidakpastian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mengapa satu angka estimasi titik (misal $\hat{K} = 1.050$) harus selalu disertai rentang ketidakpastian.</p>
  <h4>Poin bahasan</h4><ul><li>Standard error estimasi parameter.</li><li>Pita kepercayaan kurva rata-rata vs. pita prediksi.</li><li>Pelebaran drastis interval saat ekstrapolasi.</li><li>Komunikasi rentang skenario (rendah, dasar, tinggi).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skenario proyeksi: hitung keluaran pada $(\hat{k} - SE_k, \hat{k}, \hat{k} + SE_k)$ untuk melihat sensitivitas rentang. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan keluaran ramalan sebagai rentang (misal 850-1.250 pada $t=10$) bukan angka tunggal palsu presisi. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketidakpastian laju pertumbuhan $\pm 0,02$ per tahun tampak kecil hari ini tetapi pada ekstrapolasi 20 tahun dapat melebarkan rentang hasil hampir 1,5 kali lipat. Latihan: Hitung selisih proyeksi $100 e^{kt}$ pada $t=20$ untuk $k=0,08$ vs. $k=0,12$.</p>
  <h4>Batas Cakupan</h4><p>Untuk model non-linear, metode bootstrap menyediakan interval yang lebih andal daripada aproksimasi normal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dengan disiplin pelaporan ketidakpastian.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka proyeksi 5 tahun dengan 4 angka di belakang koma padahal galat parameternya besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Aplikasi Lintas Bidang: Fisika, Biologi, dan Kimia</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengonsolidasikan pengenalan model pertumbuhan dan peluruhan melalui tiga studi mekanisme lintas ilmu alam.</p>
  <details>
  <summary><h3>A. Kinetika reaksi kimia orde pertama vs. orde nol dan kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membandingkan secara langsung pola keluaran tiga hukum laju reaksi paling dasar dalam kimia fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan secara langsung pola keluaran tiga hukum laju reaksi paling dasar dalam kimia fisik.</p>
  <h4>Poin bahasan</h4><ul><li>Orde nol: $C(t) = C_0 - k t$ (turun linear).</li><li>Orde pertama: $C(t) = C_0 e^{-kt}$ (peluruhan eksponensial).</li><li>Orde kedua: $C(t) = \frac{C_0}{1 + k C_0 t}$ (turun hiperbolik lebih lambat di ekor).</li><li>Uji grafik pembeda: $C$, $\ln C$, dan $1/C$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Linearisasi: Orde 0 ($C$ vs. $t$), Orde 1 ($\ln C$ vs. $t$), Orde 2 ($1/C$ vs. $t$). [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot ketiga transformasi pada dataset konsentrasi terhadap waktu yang sama untuk mengidentifikasi orde reaksi secara langsung. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada orde kedua, waktu paruh bergantung pada konsentrasi awal ($t_{1/2} = 1/(k C_0)$) sehingga makin encer larutan makin panjang waktu paruh berikutnya. Latihan: Verifikasi sifat tersebut untuk $[100, 50, 25]$ pada orde pertama vs. kedua.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup reaksi bolak-balik (kesetimbangan) atau katalisis enzim kompleks.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan ketajaman membedakan peluruhan eksponensial dari peluruhan hiperbolik.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua proses penguraian kimia mengikuti peluruhan eksponensial orde pertama.</p>
  </details>
  <details>
  <summary><h3>B. Peluruhan berantai sederhana (A menjadi B lalu ke C)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan secara kualitatif profil keluaran zat antara $B(t)$ yang naik lalu mencapai puncak kemudian turun menuju nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif profil keluaran zat antara $B(t)$ yang naik lalu mencapai puncak kemudian turun menuju nol.</p>
  <h4>Poin bahasan</h4><ul><li>Zat induk $A(t) = A_0 e^{-\lambda_1 t}$.</li><li>Zat antara $B(t)$ naik saat pembentukan > peluruhan, lalu turun.</li><li>Produk stabil $C(t)$ naik monoton menuju $A_0$.</li><li>Konservasi massa $A(t) + B(t) + C(t) = A_0$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu puncak zat antara (bila $\lambda_1 \neq \lambda_2$): $t_{\max} = \frac{\ln(\lambda_1 / \lambda_2)}{\lambda_1 - \lambda_2}$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa identitas kekekalan jumlah total $A + B + C = A_0$ di setiap waktu sebagai validasi pertama. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obat oral yang diserap dari saluran cerna ($A$) ke aliran darah ($B$) lalu dibuang ($C$) menunjukkan kurva konsentrasi darah berbentuk punuk tunggal. Latihan: Hitung $t_{\max}$ bila $\lambda_1 = 0,8$ dan $\lambda_2 = 0,2\,\text{jam}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Derivasi sistem persamaan diferensial pasangan menjadi milik cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan rantai dua peluruhan dengan kurva punuk nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan peluruhan eksponensial biasa untuk memodelkan konsentrasi zat antara $B(t)$.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan populasi dan laju penggantian alami</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggunakan model laju kelahiran $b$ dan kematian $d$ untuk menafsirkan laju bersih $r = b - d$ dan struktur sederhana pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan model laju kelahiran $b$ dan kematian $d$ untuk menafsirkan laju bersih $r = b - d$ dan struktur sederhana pertumbuhan.</p>
  <h4>Poin bahasan</h4><ul><li>Laju kelahiran kasar $b$ dan kematian $d$.</li><li>Laju pertumbuhan bersih $r = b - d$.</li><li>Transisi demografi ($b$ turun menyusul $d$).</li><li>Laju migrasi bersih tambahan $m$.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$N(t) = N_0 e^{(b - d)t}$ (populasi tertutup tanpa migrasi). [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu bedakan pengaruh penurunan kematian vs. penurunan kelahiran terhadap perubahan arah $r$ dalam data demografi historis. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat suatu negara mengalami penurunan $d$ cepat sementara $b$ masih tinggi, $r = b - d$ melonjak sementara (lonjakan demografi) sebelum kembali melandai saat $b$ turun. Latihan: Hitung waktu penggandaan saat $b=0,030$ dan $d=0,012$.</p>
  <h4>Batas Cakupan</h4><p>Model agregat sederhana mengabaikan piramida umur (model Leslie dibahas pada literatur lanjutan).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstanta $k$ abstrak dengan faktor demografi terukur.</p>
  <h4>Kesalahan umum</h4><p>Mengira penurunan laju pertumbuhan $r$ langsung berarti jumlah penduduk menyusut (padahal masih naik selama $r > 0$).</p>
  </details>
  <details>
  <summary><h3>D. Pertumbuhan energi/biomassa dalam ekosistem dengan suplai terbatas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membandingkan efisiensi model pertumbuhan terbatas (Bab 5) dan logistik (Bab 6) pada proses akumulasi biomassa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi model pertumbuhan terbatas (Bab 5) dan logistik (Bab 6) pada proses akumulasi biomassa.</p>
  <h4>Poin bahasan</h4><ul><li>Akumulasi karbon hutan muda vs. hutan tua.</li><li>Fase pertumbuhan cepat vs. keseimbangan serapan-pelepasan.</li><li>Total biomassa maksimum $K$.</li><li>Peran pemulihan alami pasca-gangguan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laju serapan bersih $\frac{dB}{dt}$ memuncak di pertengahan suksesi lalu mendekati nol pada ekosistem klimaks ($B \approx K$). [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa pada ekosistem klimaks, stok karbon $B$ sangat tinggi tetapi laju serapan tahunan tambahan $dB/dt$ justru mendekati nol. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hutan muda menyerap karbon bersih lebih cepat per tahun daripada hutan tua yang telah jenuh di dekat kapasitas $K$, meski stok total karbon hutan tua jauh lebih besar. Latihan: Bedakan makna stok $B(t)$ dan aliran $dB/dt$ pada laporan lingkungan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan gangguan kebakaran hutan atau perubahan iklim jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perbedaan kritis antara besaran stok dan laju aliran.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan stok total maksimum dengan laju pertumbuhan tahunan maksimum.</p>
  </details>
  <details>
  <summary><h3>E. Kelemahan menyalin mentah model antar-disiplin</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menekankan pentingnya memverifikasi asumsi fisik/biologis sebelum meminjam rumus dari satu cabang ilmu ke cabang lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan pentingnya memverifikasi asumsi fisik/biologis sebelum meminjam rumus dari satu cabang ilmu ke cabang lain.</p>
  <h4>Poin bahasan</h4><ul><li>Kesesuaian mekanisme kausal.</li><li>Makna fisik parameter $K$ dan $r$.</li><li>Ketiadaan variabel tersembunyi.</li><li>Uji ekstrapolasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan audit: sebuah analogi matematika sah hanya jika asumsi laju dasarnya paralel pada kedua disiplin. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menggunakan model pendinginan atau logistik di bidang baru, tulis satu kalimat yang membuktikan makna nyata parameter $r$ dan $K$ pada sistem baru tersebut. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model logistik pada grup pesan tertutup dengan $K = 200$ anggota, $y_0 = 4$, dan $r = 0,8\,\text{jam}^{-1}$ memprediksi separuh anggota tahu dalam $t_{1/2} = \frac{1}{0,8}\ln(196/4) \approx 4,87$ jam; namun di media sosial terbuka dengan penambahan akun baru sehingga $K$ berubah dari $200$ ke $1.000$, asumsi daya dukung tetap langsung gugur. Latihan: Sebutkan 1 asumsi yang sering gagal saat menyalin model fisik ke perilaku sosial.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada etika pemodelan ilmiah.</p>
  <h4>Keterkaitan</h4><p>Menutup blok aplikasi lintas ilmu alam.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus tanpa memahami batasan asumsi aslinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pertumbuhan dan Peluruhan pada Sistem Sosial, Teknologi, dan Informasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas penerapan model laju perubahan pada difusi teknologi, penyebaran informasi, dan perilaku kurva adopsi sosial.</p>
  <details>
  <summary><h3>A. Kurva adopsi teknologi dan hukum empiris pertumbuhan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menilai tren kapasitas komputasi dan penurunan biaya teknologi melalui kacamata model eksponensial dengan batas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tren kapasitas komputasi dan penurunan biaya teknologi melalui kacamata model eksponensial dengan batas fisik.</p>
  <h4>Poin bahasan</h4><ul><li>Penggandaan kapasitas pada selang waktu tetap.</li><li>Penurunan biaya per unit (kurva pengalaman).</li><li>Plot semi-log deret waktu panjang.</li><li>Ambang fisika dan ekonomi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$C(t) = C_0 \cdot 2^{t / T_d}$ untuk kapasitas, atau $P(t) = P_0 e^{-\lambda t}$ untuk biaya per unit. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan plot semi-log untuk menguji apakah suatu tren teknologi masih bertahan di fase eksponensial atau mulai melambat menuju plafon. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika biaya per unit turun 20% setiap kali produksi kumulatif berlipat ganda, grafik biaya terhadap produksi kumulatif di sumbu log-log membentuk garis lurus menurun. Latihan: Hitung selang penggandaan bila pertumbuhan kapasitas 41% per tahun.</p>
  <h4>Batas Cakupan</h4><p>Hukum empiris teknologi bukan hukum fisika mutlak dan bisa berakhir saat batas fisik dicapai.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep Bab 2 dan Bab 10 dengan fenomena modern.</p>
  <h4>Kesalahan umum</h4><p>Menyusun rencana bisnis 20 tahun dengan mengasumsikan penurunan biaya eksponensial berlangsung abadi.</p>
  </details>
  <details>
  <summary><h3>B. Penyebaran informasi sederhana (model SI tanpa pemulihan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan kesetaraan matematis penuh antara model penyebaran informasi/rumor SI satu populasi dengan model pertumbuhan logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kesetaraan matematis penuh antara model penyebaran informasi/rumor SI satu populasi dengan model pertumbuhan logistik.</p>
  <h4>Poin bahasan</h4><ul><li>Populasi tertutup total $N$.</li><li>Jumlah sudah tahu $I(t)$, belum tahu $S(t) = N - I(t)$.</li><li>Laju kontak efektif $\beta$.</li><li>Hasil tepat kurva logistik Bab 6.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\frac{dI}{dt} = \frac{\beta}{N} I (N - I) \implies I(t) = \frac{N}{1 + \left(\frac{N - I_0}{I_0}\right)e^{-\beta t}}$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kembali seluruh rumus titik belok ($N/2$) dan waktu transisi ($10\% \to 90\%$) dari Bab 6 untuk menafsirkan kecepatan viralitas. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di jaringan kampus berisi 1.000 orang dengan 1 orang tahu di awal dan $\beta = 0,8\,\text{hari}^{-1}$, kabar mencapai 500 orang pada $t^* = \ln(999)/0,8 \approx 8,63$ hari. Latihan: Hitung berapa lama untuk menyebar dari 500 ke 900 orang.</p>
  <h4>Batas Cakupan</h4><p>Model epidemiologi lengkap (SIR, SEIR) dan vaksinasi berada di luar cakupan Buku 09.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keseragaman struktur logistik pada fenomena sosial.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh anggota komunitas memiliki tingkat kontak seragam (homogen).</p>
  </details>
  <details>
  <summary><h3>C. Peluruhan perhatian publik dan memori informasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menggunakan peluruhan eksponensial dan hukum pangkat untuk membaca penurunan volume pencarian atau pemberitaan pasca-peristiwa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan peluruhan eksponensial dan hukum pangkat untuk membaca penurunan volume pencarian atau pemberitaan pasca-peristiwa.</p>
  <h4>Poin bahasan</h4><ul><li>Puncak perhatian awal $A_0$.</li><li>Peluruhan cepat eksponensial vs. ekor panjang hukum pangkat.</li><li>Waktu paruh viralitas.</li><li>Uji pembeda grafik semi-log vs. log-log.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Eksponensial: $A(t) = A_0 e^{-\lambda t}$; Hukum pangkat: $A(t) = A_0 (1 + t/t_0)^{-\alpha}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah penurunan perhatian pasca-puncak masih memiliki ekor panjang setelah 10 kali waktu paruh awal. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila perhatian berita memiliki waktu paruh 3 hari, pada hari ke-30 (10 waktu paruh) versi eksponensial menyisakan kurang dari 0,1%, sedangkan versi hukum pangkat masih mencatat beberapa persen sisa. Latihan: Jelaskan perbedaan keduanya pada grafik log-log.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan munculnya pemberitaan ulang yang memicu puncak sekunder.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman variasi bentuk peluruhan di data digital.</p>
  <h4>Kesalahan umum</h4><p>Memakai model eksponensial untuk semua fenomena viral tanpa memeriksa ekor panjang data.</p>
  </details>
  <details>
  <summary><h3>D. Kurva belajar Wright (penurunan waktu per unit produksi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan hubungan hukum pangkat antara waktu pengerjaan per unit dan jumlah unit kumulatif yang pernah diproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan hukum pangkat antara waktu pengerjaan per unit dan jumlah unit kumulatif yang pernah diproduksi.</p>
  <h4>Poin bahasan</h4><ul><li>Waktu unit pertama $T_1$.</li><li>Rasio pembelajaran $p$ (misal 80%).</li><li>Eksponen $b = \frac{\ln p}{\ln 2} \lt 0$.</li><li>Batas bawah fisik waktu produksi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$T(n) = T_1 \cdot n^b$, dengan $b = \log_2(p)$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung eksponen $b$ dari rasio pembelajaran, lalu evaluasi penurunan waktu untuk kelipatan volume produksi berikutnya. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva belajar 80% ($b = \ln 0,8 / \ln 2 \approx -0,3219$), jika unit ke-1 butuh 100 jam, unit ke-2 butuh 80 jam, dan unit ke-4 butuh 64 jam. Latihan: Hitung perkiraan waktu pengerjaan unit ke-8 dan ke-16.</p>
  <h4>Batas Cakupan</h4><p>Dalam praktik selalu terdapat batas bawah teknis sehingga kurva akhirnya mendatar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan nyata hukum pangkat Bab 10 pada manajemen operasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira pengurangan 20% berlanjut untuk setiap tambahan 1 unit bukan setiap penggandaan volume.</p>
  </details>
  <details>
  <summary><h3>E. Batas etis dan interpretasi model pertumbuhan pada isu sosial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menegaskan pentingnya menyatakan asumsi penyederhanaan saat menyajikan proyeksi pertumbuhan yang melibatkan manusia atau kebijakan publik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan pentingnya menyatakan asumsi penyederhanaan saat menyajikan proyeksi pertumbuhan yang melibatkan manusia atau kebijakan publik.</p>
  <h4>Poin bahasan</h4><ul><li>Efek refleksivitas (manusia mengubah perilaku saat melihat ramalan).</li><li>Ketidakpastian jangka panjang.</li><li>Risiko salah komunikasi angka titik.</li><li>Transparansi asumsi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan pelaporan: wajib menyertakan minimal 2 skenario alternatif dan rentang waktu validitas. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari menyamakan keluaran model matematis sederhana dengan takdir pasti saat memublikasikan proyeksi sosial. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari basis awal $10.000$ kendaraan listrik, proyeksi eksponensial 5 tahun tanpa insentif ($r = 0,35\,\text{tahun}^{-1}$) menghasilkan $10.000 e^{1,75} \approx 57.546$ unit, sedangkan dengan insentif baru ($r = 0,50\,\text{tahun}^{-1}$) melonjak ke $10.000 e^{2,50} \approx 121.825$ unit (selisih lebih dari 2 kali lipat akibat respons kebijakan). Latihan: Tulis catatan batas validitas 2 kalimat untuk proyeksi adopsi kendaraan listrik 10 tahun ke depan.</p>
  <h4>Batas Cakupan</h4><p>Menjaga objektivitas ilmiah pada pemodelan terapan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 menuju analisis sensitivitas formal di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mempublikasikan satu grafik ekstrapolasi tanpa peringatan asumsi yang mudah diubah kebijakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Analisis Sensitivitas Parameter dan Elastisitas Keluaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi seberapa peka hasil proyeksi model terhadap perubahan kecil pada kondisi awal dan parameter laju.</p>
  <details>
  <summary><h3>A. Sensitivitas keluaran eksponensial terhadap perubahan $y_0$ dan $k$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menurunkan turunan parsial dan elastisitas keluaran $y(t) = y_0 e^{kt}$ terhadap kedua parameternya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan turunan parsial dan elastisitas keluaran $y(t) = y_0 e^{kt}$ terhadap kedua parameternya.</p>
  <h4>Poin bahasan</h4><ul><li>Elastisitas terhadap $y_0$: selalu 1.</li><li>Elastisitas terhadap $k$: tepat $k t$ (tumbuh linear terhadap waktu).</li><li>Amplifikasi kesalahan parameter $k$ di waktu besar.</li><li>Prioritas ketelitian pengukuran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\partial y / y}{\partial y_0 / y_0} = 1$, dan $\frac{\partial y / y}{\partial k / k} = k t$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan persentase galat taksiran $k$ dengan $kt$ untuk segera menaksir persentase galat ramalan pada waktu $t$. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $k=0,1$ dan $t=20$ ($kt=2$), kesalahan kecil +5% pada nilai $k$ menggeser keluaran sekitar +10% (eksak: $e^{0,1}-1 = +10,5\%$). Latihan: Hitung sensitivitas pada $t=50$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi elastisitas akurat untuk perubahan parameter kecil (biasanya $\le 5\%$).</p>
  <h4>Keterkaitan</h4><p>Membantu menentukan parameter mana yang paling penting diukur ulang dengan teliti.</p>
  <h4>Kesalahan umum</h4><p>Mengira galat pada $y_0$ sama berbahayanya dengan galat pada $k$ untuk proyeksi jangka panjang.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas waktu paruh dan waktu penggandaan terhadap $k$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membuktikan bahwa persentase perubahan pada $t_{1/2}$ atau $T_d$ tepat berlawanan tanda dan sama besar dengan persentase perubahan $k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa persentase perubahan pada $t_{1/2}$ atau $T_d$ tepat berlawanan tanda dan sama besar dengan persentase perubahan $k$.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan invers $T_d = \ln 2 / k$.</li><li>Elastisitas tepat $-1$.</li><li>Pengaruh ketidakpastian eksperimen pada rentang umur sampel.</li><li>Skala logaritma.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta T_d}{T_d} \approx -\frac{\Delta k}{k}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika pengukuran $\lambda$ memiliki ketidakpastian $\pm 4\%$, laporkan segera waktu paruh $t_{1/2}$ dengan rentang $\pm 4\%$. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila nilai $k$ turun dari $0,050$ menjadi $0,048$ ($-4\%$), waktu penggandaan naik sekitar $+4\%$ (eksak: $13,86 \to 14,44$ th, $+4,17\%$). Latihan: Verifikasi hal yang sama pada penanggalan radiokarbon.</p>
  <h4>Batas Cakupan</h4><p>Untuk perubahan besar $k$, gunakan pembagian eksak alih-alih aproksimasi linear.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis Bab 15A untuk keluaran waktu.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan propagasi galat dari $k$ ke $T_d$ atau $t_{1/2}$.</p>
  </details>
  <details>
  <summary><h3>C. Sensitivitas model logistik terhadap $(y_0, r, K)$ di tiga fase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memetakan parameter mana yang paling menentukan keluaran pada fase awal ($t$ kecil), fase tengah ($t \approx t^*$), dan fase akhir ($t$ besar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan parameter mana yang paling menentukan keluaran pada fase awal ($t$ kecil), fase tengah ($t \approx t^*$), dan fase akhir ($t$ besar).</p>
  <h4>Poin bahasan</h4><ul><li>Fase awal: paling peka terhadap $y_0$ dan $r$.</li><li>Fase tengah (titik belok): peka terhadap ketiga parameter.</li><li>Fase akhir (jenuh): paling peka terhadap daya dukung $K$.</li><li>Implikasi desain survei lapangan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas akhir: $\lim_{t \to \infty} y(t) = K$, sehingga elastisitas terhadap $y_0$ dan $r$ menuju 0 sedangkan terhadap $K$ menuju 1. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sesuaikan fokus pengukuran lapangan: jika tujuan utama adalah proyeksi jangka panjang, prioritaskan estimasi akurat kapasitas $K$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memperbaiki ketelitian nilai awal $y_0$ pada populasi yang sudah mencapai 85% $K$ hampir tidak mengubah prediksi 10 tahun ke depan, sedangkan salah taksir $K$ sebesar 15% langsung melesetkan prediksi 15%. Latihan: Tentukan parameter terpenting di awal fase S.</p>
  <h4>Batas Cakupan</h4><p>Model dengan banyak parameter saling berkorelasi (misal Richards) memerlukan analisis sensitivitas global.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan wawasan strategis yang tidak terlihat pada model eksponensial sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan biaya besar memperhalus $y_0$ saat tujuan riset adalah estimasi kapasitas akhir $K$.</p>
  </details>
  <details>
  <summary><h3>D. Diagram tornado dan uji skenario satu-per-satu (one-way sensitivity)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyajikan pengaruh variasi parameter secara visual dari rentang paling pesimis hingga paling optimistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan pengaruh variasi parameter secara visual dari rentang paling pesimis hingga paling optimistis.</p>
  <h4>Poin bahasan</h4><ul><li>Nilai dasar (baseline).</li><li>Rentang rendah-tinggi tiap parameter.</li><li>Pengurutan batang terpanjang di atas.</li><li>Identifikasi pendorong risiko utama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang dampak parameter $j$: $\Delta y_j = y(\theta_j^{\text{tinggi}}) - y(\theta_j^{\text{rendah}})$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ubah satu parameter sekaligus sambil menahan parameter lainnya tetap pada nilai dasar, lalu urutkan selisih hasil dari terbesar ke terkecil. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada proyeksi pendinginan Newton selama 30 menit, bila variasi $T_{\text{env}}$ menggeser hasil $\pm 4^\circ\text{C}$ sedangkan variasi $k$ menggeser $\pm 1^\circ\text{C}$, batang $T_{\text{env}}$ wajib berada di posisi paling atas. Latihan: Rancang diagram tornado 3 baris untuk model logistik di $t=10$.</p>
  <h4>Batas Cakupan</h4><p>Uji satu-per-satu mengabaikan interaksi gabungan dua parameter yang bergerak serentak.</p>
  <h4>Keterkaitan</h4><p>Format komunikasi paling jelas untuk pengambil keputusan non-matematis.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji skenario terburuk gabungan (worst-case multi-parameter).</p>
  </details>
  <details>
  <summary><h3>E. Analisis dimensi dan penskalaan waktu tak berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyederhanakan jumlah parameter model dengan membentuk variabel tak berdimensi ($u = y/K, \tau = rt$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan jumlah parameter model dengan membentuk variabel tak berdimensi ($u = y/K, \tau = rt$).</p>
  <h4>Poin bahasan</h4><ul><li>Variabel ternormalisasi $u = y/K \in [0, 1]$.</li><li>Waktu tak berdimensi $\tau = r t$.</li><li>Reduksi model logistik ke satu kurva universal $u(\tau) = \frac{1}{1 + A e^{-\tau}}$.</li><li>Perbandingan lintas spesies berbeda skala.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\frac{du}{d\tau} = u(1 - u)$ (bebas parameter $r$ dan $K$). [S1] [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasi semua populasi berbeda ukuran menggunakan rasio $y/K$ dan $rt$ untuk memeriksa apakah semuanya jatuh pada satu kurva universal. [S1] [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Koloni ragi di cawan petri ($K=10^7, r=0,5/\text{jam}$) dan populasi domba ($K=2.000, r=0,2/\text{tahun}$) mengikuti satu kurva universal yang tepat sama dalam koordinat $(u, \tau)$. Latihan: Normalisasi model peluruhan $y(t) = y_0 e^{-\lambda t}$.</p>
  <h4>Batas Cakupan</h4><p>Penskalaan tetap memerlukan data awal untuk memulihkan kembali satuan fisik asli saat pelaporan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan konsep fundamental matematika terapan.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan grafik dua spesies dalam satuan mentah sehingga kurva spesies kecil tampak rata di sumbu nol.</p>
  </details>
  <details>
  <summary><h3>F. Perambatan ketidakpastian parameter menuju pita prediksi keluaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menerjemahkan simpangan baku estimasi parameter ($SE_k$, $SE_{y_0}$, $SE_K$) menjadi interval ketidakpastian keluaran model $y(t)$ melalui aproksimasi orde pertama (metode delta) dan uji skenario ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan simpangan baku estimasi parameter ($SE_k$, $SE_{y_0}$, $SE_K$) menjadi interval ketidakpastian keluaran model $y(t)$ melalui aproksimasi orde pertama (metode delta) dan uji skenario ekstrem.</p>
  <h4>Poin bahasan</h4><ul><li>Variansi keluaran aproksimasi linear dari ketidakpastian satu dan dua parameter independen.</li><li>Pertumbuhan lebar pita prediksi terhadap waktu pada model eksponensial vs. penjenuhan pada model logistik.</li><li>Perbedaan antara ketidakpastian parameter (parameter uncertainty) dan galat acak observasi (observation noise).</li><li>Penyajian batas bawah, skenario dasar, dan batas atas yang transparan bagi pengambil keputusan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\sigma_k$ atau $SE_k$ adalah galat baku estimasi parameter $k$; $\text{Var}(\hat{y}(t))$ adalah variansi prediksi di waktu $t$; sensitivitas parsial $S_\theta(t) = \partial y(t)/\partial \theta$; lebar interval prediksi 95% aproksimasi $\pm 1,96\,\sigma_y(t)$. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode delta orde pertama untuk parameter independen $\theta_1, \theta_2$: $\sigma_y(t) \approx \sqrt{\left(\frac{\partial y}{\partial \theta_1}\right)^2 \sigma_{\theta_1}^2 + \left(\frac{\partial y}{\partial \theta_2}\right)^2 \sigma_{\theta_2}^2}$. Untuk model eksponensial $y(t) = y_0 e^{kt}$ dengan $y_0$ pasti: $\sigma_y(t) \approx y(t)\,t\,\sigma_k$, sehingga ketidakpastian relatif $\sigma_y(t)/y(t) \approx t\,\sigma_k$ melebar linear terhadap $t$. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Estimasi laju pertumbuhan memberi $\hat{k} = 0,20\,\text{hari}^{-1}$ dengan $SE_k = 0,02\,\text{hari}^{-1}$ dan $y_0 = 100$. Pada $t = 5$ hari, $\hat{y}(5) = 100 e^{1,0} \approx 271,8$ dan ketidakpastian relatif $5 \times 0,02 = 10\%$ ($\sigma_y \approx 27,2$). Pada $t = 15$ hari, $\hat{y}(15) = 100 e^{3,0} \approx 2008,6$ dan ketidakpastian relatif membengkak menjadi $30\%$ ($\sigma_y \approx 602,6$). Latihan: Hitung lebar pita prediksi pada $t = 10$ hari untuk peluruhan $y(t) = 500 e^{-\lambda t}$ dengan $\hat{\lambda} = 0,15 \pm 0,015\,\text{hari}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup inferensi Bayesian MCMC atau bootstrap non-parametrik penuh; analisis berfokus pada perambatan galat orde pertama yang mudah diverifikasi manual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sensitivitas deterministik Bab 15 dan menjadi dasar estimasi batas atas/bawah waktu aman pada Studi Kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan satu angka prediksi tunggal pada horison waktu jauh tanpa menyertakan pita ketidakpastian sehingga menutupi amplifikasi galat oleh faktor waktu $t$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Diagnostik Kesalahan Model dan Anti-Pola Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengidentifikasi lima kesalahan fatal paling sering terjadi saat membangun, membaca, dan mempresentasikan model pertumbuhan atau peluruhan.</p>
  <details>
  <summary><h3>A. Kesalahan mencampur pertumbuhan linear vs. eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan dampak fatal ketika mengganti penggandaan konstan dengan penambahan tetap (atau sebaliknya) dalam jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak fatal ketika mengganti penggandaan konstan dengan penambahan tetap (atau sebaliknya) dalam jangka panjang.</p>
  <h4>Poin bahasan</h4><ul><li>Linear: selisih $\Delta y$ konstan.</li><li>Eksponensial: rasio $y_{t+1}/y_t$ konstan.</li><li>Titik silang awal yang menipu.</li><li>Kesenjangan raksasa di jangka panjang.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $k > 0$ dan $m > 0$, selalu ada waktu $t^*$ di mana $e^{kt} > mt$ untuk semua $t > t^*$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji tabel selisih pertama ($\Delta y$) dan tabel rasio ($y_{t+1}/y_t$) secara berdampingan sebelum memilih model. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mulai dari 100, tambahan tetap +20/tahun mencapai 300 pada tahun ke-10, sedangkan pertumbuhan +20%/tahun mencapai 619 pada tahun ke-10 dan 3.834 pada tahun ke-20. Latihan: Tentukan selisih kedua keluaran pada tahun ke-5.</p>
  <h4>Batas Cakupan</h4><p>Pada rentang waktu sangat pendek ($kt \ll 1$), keduanya tampak hampir berimpit.</p>
  <h4>Keterkaitan</h4><p>Pencegahan dasar nomor satu dalam literasi kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Mengambil garis tren lurus di spreadsheet untuk memproyeksikan data multiplikatif 10 tahun ke depan.</p>
  </details>
  <details>
  <summary><h3>B. Ilusi kecocokan tinggi pada fase awal (non-identifiability)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menunjukkan mengapa model eksponensial, logistik, dan Gompertz hampir tidak dapat dibedakan bila data hanya berasal dari fase awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa model eksponensial, logistik, dan Gompertz hampir tidak dapat dibedakan bila data hanya berasal dari fase awal.</p>
  <h4>Poin bahasan</h4><ul><li>Kemiripan bentuk saat $y \ll K$.</li><li>Kegagalan estimasi $K$ sebelum titik belok tercapai.</li><li>Interval kepercayaan $K$ melebar hingga tak hingga.</li><li>Kebutuhan menunggu data melandai.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga kurva dengan parameter berbeda jauh bisa sama-sama mencatat $R^2 > 0,99$ pada rentang awal $[0; 0,15 K]$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah estimasi puncak laju $\Delta y$ sudah mulai terlewati sebelum melaporkan angka kapasitas $K$ sebagai estimasi tepercaya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Mencoba menaksir batas akhir jumlah pengguna platform baru ketika adopsi baru menyentuh 5% pasar akan menghasilkan tebakan $K$ yang sangat tidak stabil. Latihan: Jelaskan perubahan stabilitas estimasi $K$ setelah melewati titik $0,5 K$.</p>
  <h4>Batas Cakupan</h4><p>Bila $K$ dapat diketahui dari batas fisik independen (misal total penduduk), estimasi tetap sah di fase awal.</p>
  <h4>Keterkaitan</h4><p>Mencegah klaim ramalan berlebihan di media dan laporan bisnis.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan solver non-linear untuk melaporkan $K$ dari data yang hanya menanjak lurus ke atas.</p>
  </details>
  <details>
  <summary><h3>C. Salah membedakan stok kumulatif dan laju per periode</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengatasi kebingungan paling umum saat membaca grafik gelombang kurva S (stok $y$) versus grafik lonceng (laju $y'$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi kebingungan paling umum saat membaca grafik gelombang kurva S (stok $y$) versus grafik lonceng (laju $y'$).</p>
  <h4>Poin bahasan</h4><ul><li>Kurva stok $y(t)$ terus naik menuju $K$.</li><li>Kurva laju $y'(t)$ naik lalu mencapai puncak lalu turun ke nol.</li><li>Makna penurunan laju $y'$ setelah titik belok.</li><li>Contoh nyata di penjualan kumulatif vs. tahunan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Saat $t > t^*$, berlaku $y'(t) > 0$ (masih bertambah) namun $y''(t) \lt 0$ (pertambahan melambat). [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa label sumbu vertikal: apakah menyatakan total kumulatif atau tambahan baru per hari/bulan/tahun. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika penjualan tahunan sebuah produk baru mulai menurun dari puncaknya, total pengguna kumulatif produk tersebut sebenarnya masih terus bertambah menuju $K$. Latihan: Bedakan makna titik puncak pada kedua grafik.</p>
  <h4>Batas Cakupan</h4><p>Kedua grafik saling berhubungan langsung lewat turunan/integral.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan komunikasi analitik lintas audiens.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan penurunan kurva laju $y'(t)$ sebagai penyusutan stok total $y(t)$.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan perubahan lingkungan atau intervensi mendadak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan kapan data historis harus dipotong (regimisasi) karena terjadi perubahan kondisi fisik, kebijakan, atau guncangan eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan data historis harus dipotong (regimisasi) karena terjadi perubahan kondisi fisik, kebijakan, atau guncangan eksternal.</p>
  <h4>Poin bahasan</h4><ul><li>Patahan struktural (structural break).</li><li>Perubahan parameter $(k_1 \to k_2)$ setelah intervensi.</li><li>Model potongan (piecewise model).</li><li>Bahaya mencampur dua rezim dalam satu regresi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model dua rezim: $y(t) = y_0 e^{k_1 t}$ ($t \le t_b$), lalu $y(t_b) e^{k_2 (t - t_b)}$ ($t > t_b$). [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai tanggal intervensi penting di plot data sebelum menjalankan regresi parameter tunggal. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu pendinginan wadah yang tiba-tiba ditutup rapat pada menit ke-10 tidak bisa lagi di-fit dengan satu konstanta $k$ tunggal dari menit 0 hingga 30. Latihan: Gambarkan pola residu bila dua rezim berbeda dipaksa memakai satu garis semi-log.</p>
  <h4>Batas Cakupan</h4><p>Untuk banyak intervensi acak kontinu, pertimbangkan model deret waktu atau stokastik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analis menghadapi kekotoran data lapangan nyata.</p>
  <h4>Kesalahan umum</h4><p>Menghitung satu nilai rata-rata $k$ gabungan lintas dua rezim mekanisme yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Penyalahgunaan aturan 70 dan taksiran cepat di luar domain</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memeriksa batas kesalahan aproksimasi mental yang kerap disalahgunakan pada laju pertumbuhan atau peluruhan besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa batas kesalahan aproksimasi mental yang kerap disalahgunakan pada laju pertumbuhan atau peluruhan besar.</p>
  <h4>Poin bahasan</h4><ul><li>Domain aman aturan 70: $g \le 10\%$.</li><li>Galat makin besar saat $g$ menuju 30%-100%.</li><li>Ketidakvalidan rumus eksponensial sederhana pada pertumbuhan berubah-ubah.</li><li>Pentingnya memeriksa kembali dengan kalkulator.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio eksak/aproksimasi untuk $T_d$: $\frac{\ln 2 / \ln(1+g)}{0,70 / g}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan rumus eksak $\ln 2 / \ln(1+g)$ untuk laporan tertulis atau keputusan berisiko. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pertumbuhan $g=100\%$ per tahun (menggandakan diri tepat dalam 1 tahun), aturan 70 justru menaksir $70/100 = 0,70$ tahun (meleset 30%!). Latihan: Hitung galat aturan 70 pada $g=25\%$.</p>
  <h4>Batas Cakupan</h4><p>Aturan 72 yang populer di keuangan tetap memiliki batas akurasi serupa.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali rumus waktu penggandaan pada Bab 2C serta menutup Bab 16 sebelum masuk ke dua studi kasus integratif penuh.</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan 70 pada data lonjakan ekstrem 50%-100% per periode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 1: Analisis Peluruhan Zat dan Estimasi Waktu Aman</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkai seluruh alur pemodelan peluruhan dari data observasi mentah hingga estimasi waktu aman disertai rentang ketidakpastian.</p>
  <details>
  <summary><h3>A. Penyiapan dataset eksperimen dan skrining awal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memeriksa kualitas data pengamatan peluruhan konsentrasi selama 24 jam termasuk satuan, pencilan, dan dugaan nilai asimtot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kualitas data pengamatan peluruhan konsentrasi selama 24 jam termasuk satuan, pencilan, dan dugaan nilai asimtot.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel 9 titik waktu $(t_i, C_i)$ dari $t=0$ hingga $24$ jam.</li><li>Pemeriksaan satuan mg/L dan jam.</li><li>Cek rasio berurutan $C_{t+3}/C_t$.</li><li>Keputusan pemilihan model orde pertama.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi awal: apakah $C(t) > 0$ untuk seluruh observasi dan apakah rasio per 3 jam relatif konstan? [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot data mentah dan data semi-log $(t, \ln C)$ berdampingan untuk memeriksa apakah pola mengarah ke nol atau ke asimtot bukan nol. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data yang turun dari 100 menjadi 70, 50, 35, 25, 17,5 pada interval 3 jam menunjukkan rasio konstan sekitar 0,70 setiap 3 jam, mengindikasikan peluruhan eksponensial bersih. Latihan: Hitung dugaan awal waktu paruh langsung dari titik 100 ke 50.</p>
  <h4>Batas Cakupan</h4><p>Data bersifat ilustratif terstruktur untuk keperluan pembelajaran.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kaidah skrining Bab 1, Bab 3, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan regresi tanpa melihat grafik data mentah terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi parameter dengan regresi semi-log dan perbandingan NLLS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menghitung $\hat{C}_0$, $\hat{\lambda}$, dan $\hat{t}_{1/2}$ menggunakan dua metode lalu membandingkan perbedaannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $\hat{C}_0$, $\hat{\lambda}$, dan $\hat{t}_{1/2}$ menggunakan dua metode lalu membandingkan perbedaannya.</p>
  <h4>Poin bahasan</h4><ul><li>Estimasi OLS di ruang $\ln C$.</li><li>Estimasi NLLS di ruang $C$ asli.</li><li>Perbandingan $\hat{\lambda}$ dan RMSE.</li><li>Interpretasi fisik waktu paruh.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\hat{t}_{1/2} = \frac{\ln 2}{\hat{\lambda}}$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua set parameter; selisih kecil mengonfirmasi bahwa model cocok dengan baik dan tidak didominasi pencilan ekor. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\hat{\lambda} \approx 0,118\,\text{jam}^{-1}$, maka waktu paruh $\hat{t}_{1/2} \approx 5,87$ jam dan konstanta waktu $\hat{\tau} \approx 8,47$ jam. Latihan: Verifikasi besarnya $\hat{C}(12)$ memakai kedua hasil estimasi.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan besar antara semi-log dan NLLS menandakan kemungkinan adanya asimtot latar belakang $C_{\text{bg}} > 0$ atau derau besar.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan langsung teori Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya hasil satu metode ketika terjadi deviasi besar di titik akhir.</p>
  </details>
  <details>
  <summary><h3>C. Diagnostik residu dan uji apakah ada orde reaksi alternatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memeriksa plot residu model orde pertama dan membandingkannya dengan uji orde kedua ($1/C$ vs. $t$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa plot residu model orde pertama dan membandingkannya dengan uji orde kedua ($1/C$ vs. $t$).</p>
  <h4>Poin bahasan</h4><ul><li>Plot residu $e_i = C_i - \hat{C}_i$.</li><li>Uji linearitas $1/C$ vs. $t$ (orde dua).</li><li>Perbandingan AIC sederhana.</li><li>Bukti tidak ada pola sistematis tersisa.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika residu orde pertama acak di sekitar nol sementara plot $1/C$ melengkung jelas, orde pertama diterima. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan kedua uji sebagai bukti bahwa model dipilih berdasarkan data, bukan asumsi sepihak. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada dataset peluruhan ber-rasio konstan 0,70, nilai AIC orde pertama jauh lebih rendah dibanding orde nol maupun orde kedua. Latihan: Gambarkan bentuk plot $1/C$ untuk data eksponensial murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model dua eksponensial (dua kompartemen).</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin validasi Bab 12C-12D dan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menerima model hanya karena $R^2$ mendekati 1 tanpa menguji pesaing terdekat.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan waktu tunggu menuju batas aman dan analisis sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menghitung estimasi titik waktu aman $t^*$ menuju ambang $C_{\text{aman}} = 5$ mg/L beserta rentang skenario akibat ketidakpastian $\hat{\lambda}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi titik waktu aman $t^*$ menuju ambang $C_{\text{aman}} = 5$ mg/L beserta rentang skenario akibat ketidakpastian $\hat{\lambda}$.</p>
  <h4>Poin bahasan</h4><ul><li>Titik dasar $t^* = \frac{1}{\hat{\lambda}}\ln(C_0 / 5)$.</li><li>Skenario cepat ($\hat{\lambda} + SE$) dan lambat ($\hat{\lambda} - SE$).</li><li>Cadangan keamanan praktis.</li><li>Rekomendasi jadwal sampling konfirmasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$t^*_{\text{lambat}} = \frac{1}{\hat{\lambda} - SE_\lambda} \ln\left(\frac{C_0}{C_{\text{aman}}}\right)$. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas atas waktu tunggu ($t^*_{\text{lambat}}$) sebagai rekomendasi konservatif untuk pengambilan sampel verifikasi lapangan. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $C_0=100, C_{\text{aman}}=5, \hat{\lambda}=0,118$, titik tengah $t^* = 25,39$ jam; jika $\lambda$ turun $-5\%$, waktu aman mundur menjadi $26,72$ jam. Latihan: Hitung waktu tunggu bila batas aman diperketat menjadi 1 mg/L.</p>
  <h4>Batas Cakupan</h4><p>Hasil matematis tidak menggantikan pengujian laboratorium fisik sebelum menyatakan aman.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3E dan Bab 15B dalam konteks keputusan nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengambil keputusan keamanan tepat pada angka titik tengah tanpa margin ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan eksekutif satu halaman hasil studi kasus 1</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyusun laporan ringkas memuat model terpilih, parameter beserta satuan, grafik residu, waktu aman konservatif, dan batas validitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun laporan ringkas memuat model terpilih, parameter beserta satuan, grafik residu, waktu aman konservatif, dan batas validitas.</p>
  <h4>Poin bahasan</h4><ul><li>Ringkasan parameter + satuan.</li><li>Waktu paruh dan batas waktu aman.</li><li>Catatan asumsi utama.</li><li>Rekomendasi tindak lanjut.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format baku: <code>Model -> Parameter -> Diagnostik -> Proyeksi Rentang -> Batas Validitas</code>. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap angka penting ditulis bersama satuan dan rentang keyakinannya agar mudah diaudit. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memo melaporkan peluruhan orde pertama ($t_{1/2}=5,9$ jam), waktu menuju 5 mg/L sekitar 25-27 jam, dengan catatan valid hanya bila tidak ada tambahan zat baru. Latihan: Periksa apakah seluruh 5 komponen format baku sudah terpenuhi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar regulasi limbah spesifik daerah tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup Studi Kasus 1 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menulis laporan teknis tanpa menyebutkan batas validitas model.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 2: Pemodelan Pertumbuhan Populasi Menuju Daya Dukung</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan model eksponensial, logistik, dan Gompertz pada satu deret waktu populasi nyata dari fase awal hingga mendekati jenuh.</p>
  <details>
  <summary><h3>A. Eksplorasi data dan identifikasi tiga fase pertumbuhan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membagi deret waktu populasi menjadi fase percepatan awal, titik belok laju maksimum, dan fase perlambatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi deret waktu populasi menjadi fase percepatan awal, titik belok laju maksimum, dan fase perlambatan.</p>
  <h4>Poin bahasan</h4><ul><li>Plot stok $N(t)$ dan laju diskret $\Delta N / \Delta t$.</li><li>Deteksi puncak laju tambahan.</li><li>Dugaan kasar kapasitas $K$ dan $r$.</li><li>Verifikasi apakah sudah melewati titik belok.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laju diskret tengah: $v_i = \frac{N_{i+1} - N_{i-1}}{t_{i+1} - t_{i-1}}$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah puncak kurva $v_i$ sudah tampak jelas dan mulai menurun; ini menjadi syarat kelayakan estimasi model kurva S. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Populasi tumbuh dari 10 pada $t=0$, melonjak paling cepat (+130 unit/periode) sekitar $t=6$, lalu melambat mendekati 1.000 pada $t=14$. Latihan: Taksir nilai $K$ dan $t^*$ langsung dari pengamatan grafik tersebut.</p>
  <h4>Batas Cakupan</h4><p>Data bersifat ilustratif terstruktur untuk keperluan latihan perbandingan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kaidah Bab 6, Bab 7, dan Bab 16B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menaksir kurva S sebelum ada tanda perlambatan laju sama sekali.</p>
  </details>
  <details>
  <summary><h3>B. Fitting tiga kandidat model: Eksponensial, Logistik, dan Gompertz</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengevaluasi ketiga model pada 80% data awal (pelatihan) dan menyimpan 20% data akhir sebagai uji validasi luar sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ketiga model pada 80% data awal (pelatihan) dan menyimpan 20% data akhir sebagai uji validasi luar sampel.</p>
  <h4>Poin bahasan</h4><ul><li>Kalibrasi eksponensial (2 parameter).</li><li>Kalibrasi logistik (3 parameter).</li><li>Kalibrasi Gompertz (3 parameter).</li><li>Tabel perbandingan parameter.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sisihkan titik akhir untuk menghitung $\text{RMSE}_{\text{uji}}$ di luar sampel pelatihan. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kesesuaian parameter hasil fit dengan dugaan kasar visual pada langkah 18A untuk mendeteksi konvergensi lokal buruk. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model eksponensial langsung meledak melampaui data uji di 20% periode akhir, sementara logistik dan Gompertz sama-sama mengikuti pelandaian dengan baik. Latihan: Tentukan nilai estimasi $A$ pada model logistik jika $\hat{K}=1.020$ dan $\hat{N}_0=12$.</p>
  <h4>Batas Cakupan</h4><p>Pada optimasi non-linear, gunakan tebakan awal yang masuk akal dari eksplorasi grafik.</p>
  <h4>Keterkaitan</h4><p>Menjalankan praktik terbaik validasi silang Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi model hanya pada data pelatihan tanpa menguji kemampuan proyeksi ke depan.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi residu, AIC, dan pemilihan model terbaik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup membandingkan ketiga model secara objektif menggunakan pola residu, RMSE uji, dan nilai AIC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ketiga model secara objektif menggunakan pola residu, RMSE uji, dan nilai AIC.</p>
  <h4>Poin bahasan</h4><ul><li>Uji kelengkungan residu.</li><li>Perbandingan $\text{AIC}$ antar-model.</li><li>Prinsip penghematan parameter.</li><li>Penentuan pemenang akhir.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>$\Delta \text{AIC}_m = \text{AIC}_m - \min_j \text{AIC}_j$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika dua model (misal logistik dan Gompertz) hanya berbeda tipis ($\Delta \text{AIC} \lt 2$), pilih yang lebih sesuai dengan mekanisme ilmiah atau sajikan keduanya sebagai rentang model. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Logistik mencatat $\text{RMSE}_{\text{uji}}$ paling kecil dan residu acak tanpa pola sistematis, sedangkan Gompertz sedikit meremehkan ekor akhir. Latihan: Hitung selisih AIC dan tafsirkan apakah perbedaannya kuat.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada jaminan model terbaik pada data masa lalu tetap paling akurat bila lingkungan berubah.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan ketelitian ilmiah pemilihan model.</p>
  <h4>Kesalahan umum</h4><p>Memilih model rumit hanya karena selisih SSE sangat kecil di data pelatihan.</p>
  </details>
  <details>
  <summary><h3>D. Uji skenario daya dukung berubah dan batas panen aman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup mengeksplorasi konsekuensi bila kapasitas $K$ menyusut 20% atau bila diterapkan pengambilan tetap $H$ pada model logistik terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksplorasi konsekuensi bila kapasitas $K$ menyusut 20% atau bila diterapkan pengambilan tetap $H$ pada model logistik terpilih.</p>
  <h4>Poin bahasan</h4><ul><li>Skenario penyusutan $K$ menjadi $0,8 K$.</li><li>Pemanenan maksimum baru $H_{\max} = r(0,8 K)/4$.</li><li>Batas aman konservatif (70% dari $H_{\max}$).</li><li>Evaluasi risiko Allee.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jika $K$ turun 20%, batas panen berkelanjutan maksimum ikut turun tepat 20%. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ulang ekuilibrium dan batas aman setiap kali terjadi indikasi penurunan sumber daya lingkungan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $K=1.000, r=0,5$, $H_{\max}=125$; jika kekeringan menurunkan $K$ ke 800, panen tetap 125 menjadi terlalu tinggi (di atas $H_{\max}^{\text{baru}}=100$) dan berisiko meruntuhkan populasi. Latihan: Tentukan kuota panen aman dengan cadangan 30%.</p>
  <h4>Batas Cakupan</h4><p>Merupakan analisis skenario deterministik ilustratif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Studi Kasus 2 dengan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan kuota pemanenan lama ketika daya dukung lingkungan sudah menurun.</p>
  </details>
  <details>
  <summary><h3>E. Laporan integratif proyeksi dan batas validitas model populasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup merangkum hasil perbandingan model, proyeksi rentang jangka pendek, dan alasan menolak ekstrapolasi terlalu jauh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil perbandingan model, proyeksi rentang jangka pendek, dan alasan menolak ekstrapolasi terlalu jauh.</p>
  <h4>Poin bahasan</h4><ul><li>Visualisasi tiga kurva vs. data nyata.</li><li>Estimasi $(r, K, t^*)$ terpilih.</li><li>Pita ketidakpastian proyeksi.</li><li>Rekomendasi pemantauan berkala.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pembaruan model dijadwalkan ulang setiap kali tersedia data pengamatan periode baru. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan catatan tegas bahwa model satu spesies mengabaikan interaksi predator/kompetitor (yang dibahas pada Buku 10). [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan akhir merekomendasikan model logistik dengan rentang daya dukung 950-1.080 dan peringatan batas ekstrapolasi tanpa asumsi perubahan iklim drastis. Latihan: Sebutkan 2 tanda peringatan yang mengharuskan kalibrasi ulang model.</p>
  <h4>Batas Cakupan</h4><p>Menutup Studi Kasus 2 secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup aplikasi praktis sebelum sintesis Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyampaikan hasil estimasi populasi sebagai kepastian mutlak tanpa jadwal evaluasi ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis Buku 09 dan Jembatan ke Buku 10-14 (Rumpun 02)</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta model pertumbuhan, peluruhan, dan laju perubahan sekaligus mengarahkan pembaca ke kelanjutan Rumpun 02 Matematika Terapan.</p>
  <details>
  <summary><h3>A. Peta keputusan pemilihan model dalam satu tabel ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyatukan enam keluarga model utama Buku 09 berdasarkan bentuk kurva, tanda turunan pertama/kedua, asimtot, dan uji linearisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan enam keluarga model utama Buku 09 berdasarkan bentuk kurva, tanda turunan pertama/kedua, asimtot, dan uji linearisasi.</p>
  <h4>Poin bahasan</h4><ul><li>Eksponensial naik ($y' > 0, y'' > 0$, tak terbatas).</li><li>Eksponensial turun ($y' \lt 0, y'' > 0$, asimtot 0).</li><li>Pendinginan/relaksasi (asimtot $T_{\text{env}}$).</li><li>Pertumbuhan terbatas (cekung bawah, asimtot $L$).</li><li>Logistik/Gompertz (kurva S, asimtot $K$).</li><li>Hukum pangkat/alometri ($y = a x^b$).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan: <code>Cek asimtot -> Cek tanda y' -> Cek titik belok (y'') -> Pilih linearisasi/NLLS -> Uji residu</code>. [S1] [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel peta keputusan ini setiap kali menghadapi dataset perubahan baru untuk mempersempit kandidat model dalam hitungan menit. [S1] [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data yang naik monoton, memiliki satu titik belok di sekitar 40%-50% kapasitas, dan melandai mendekati plafon langsung mengarah pada pasangan kandidat Logistik dan Gompertz. Latihan: Tentukan keluarga model terbaik untuk 4 sketsa grafik sederhana.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk perilaku satu variabel terhadap waktu atau pasangan alometri.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh inti Buku 09 secara padat dan mudah dirujuk.</p>
  <h4>Kesalahan umum</h4><p>Mencoba seluruh model secara acak tanpa memeriksa sifat asimtot dan kelengkungan terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Daftar periksa 7 langkah validasi keluaran model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menyediakan checklist kendali mutu final sebelum hasil perhitungan atau grafik model dipublikasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan checklist kendali mutu final sebelum hasil perhitungan atau grafik model dipublikasikan.</p>
  <h4>Poin bahasan</h4><ul><li>Cek satuan dan homogenitas dimensi.</li><li>Cek konsistensi nilai awal $y_0$ dan batas asimtot.</li><li>Cek plot residu terhadap waktu.</li><li>Cek validitas ekstrapolasi dan batas fisik.</li><li>Cek sensitivitas parameter utama.</li><li>Cek rentang ketidakpastian.</li><li>Catat seluruh asumsi penyederhanaan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Seluruh 7 pemeriksaan wajib lolos sebelum angka model digunakan untuk pengambilan keputusan. [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan checklist ini secara konsisten sebagai bagian dari disiplin kerja pemodel matematika terapan. [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $k = 0,05\,\text{bulan}^{-1}$ selama $t = 2$ tahun ($24$ bulan), kesalahan memasukkan $t = 2$ menghasilkan $e^{0,05 \times 2} = 1,105$, sedangkan konversi satuan yang benar memberi $e^{0,05 \times 24} = 3,320$ (meleset lebih dari 3 kali lipat). Latihan: Tandai 2 butir checklist yang paling sering diabaikan dalam tugas kuliah atau laporan kerja.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan tinjauan sejawat pakar domain untuk kasus berdampak tinggi.</p>
  <h4>Keterkaitan</h4><p>Menanamkan budaya verifikasi yang ketat.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada keberhasilan menjalankan perangkat lunak tanpa memeriksa kewajaran fisik keluaran.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Buku 10: Model Populasi, Interaksi, dan Keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menjelaskan bagaimana Buku 09 (satu spesies terisolasi) diperluas menjadi dua atau lebih spesies yang saling berinteraksi di Buku 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana Buku 09 (satu spesies terisolasi) diperluas menjadi dua atau lebih spesies yang saling berinteraksi di Buku 10.</p>
  <h4>Poin bahasan</h4><ul><li>Satu variabel $y(t)$ menjadi dua variabel $(x(t), y(t))$.</li><li>Interaksi kompetisi antar-spesies.</li><li>Sistem predator-prey (Lotka-Volterra).</li><li>Keseimbangan bersama dan kestabilan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perluasan konseptual: dari $y' = f(y)$ menuju sistem pasangan $x' = f(x, y), y' = g(x, y)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penguasaan konsep titik tetap, daya dukung $K$, dan garis fasa 1D (Bab 8D) sebagai prasyarat langsung saat mulai membaca Buku 10. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika pertumbuhan satu populasi ikut dibatasi oleh populasi pesaing atau dimangsa predator, kurva S sederhana berubah menjadi interaksi berayun yang dikaji tuntas di Buku 10. Latihan: Sebutkan 1 fenomena yang tidak bisa dijelaskan oleh model satu spesies Buku 09.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan persamaan Lotka-Volterra secara detail di dalam Buku 09.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan bersih terhadap tetangga langsung di Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan model logistik tunggal pada sistem predator-prey yang jelas saling bergantung.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Buku 11: Medan Arah dan Isoklin & Buku 12: Persamaan Beda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup memetakan hubungan geometris garis fasa 1D ke medan arah planar (Buku 11) serta konversi kontinu-diskret ke persamaan beda penuh (Buku 12).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan hubungan geometris garis fasa 1D ke medan arah planar (Buku 11) serta konversi kontinu-diskret ke persamaan beda penuh (Buku 12).</p>
  <h4>Poin bahasan</h4><ul><li>Buku 11: visualisasi isoklin dan potret fase 2D.</li><li>Buku 12: sistem diskret, kestabilan titik tetap, dan chaos.</li><li>Keterkaitan langsung dari Bab 8D dan Bab 11C Buku 09.</li><li>Posisi dalam kurikulum Matematika Terapan.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga sumbu perluasan: Multi-variabel (Buku 10), Geometri planar (Buku 11), dan Waktu diskret penuh (Buku 12). [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih jalur baca lanjutan sesuai kebutuhan: Buku 11 untuk intuisi geometris atau Buku 12 untuk simulasi tahunan/diskret. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengenalan singkat peta logistik diskret pada Bab 11C menjadi pintu masuk menuju kajian mendalam bifurkasi dan chaos di Buku 12. Latihan: Identifikasi prasyarat utama dari Buku 09 yang dipakai pada masing-masing buku lanjutan.</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan rute belajar; detail teori berada di masing-masing buku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi integrasi struktural Rumpun 02.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pemahaman garis fasa 1D sebelum melompat ke bidang fase 2D.</p>
  </details>
  <details>
  <summary><h3>E. Refleksi batas cakupan lintas cabang (Calculus, ODE, Keuangan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini mencakup menegaskan kembali pembagian wilayah ilmu agar seluruh ekosistem seri Stepping-Stone tetap bebas tumpang tindih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan kembali pembagian wilayah ilmu agar seluruh ekosistem seri Stepping-Stone tetap bebas tumpang tindih.</p>
  <h4>Poin bahasan</h4><ul><li>Calculus Buku 35-37 & ODE: teknik integrasi dan penyelesaian persamaan diferensial.</li><li>Matematika Keuangan Buku 03: bunga majemuk, APR/APY, dan anuitas.</li><li>Matematika Terapan Buku 09: pembacaan keluaran, kalibrasi, dan batas validitas model pertumbuhan/peluruhan.</li><li>Kohesi kurikulum.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Buku 09 berperan sebagai jembatan antara teori kalkulus murni dan analisis data pertumbuhan terapan. [S1] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Rujuk cabang terkait apabila Anda membutuhkan pembuktian analitik ODE umum atau konvensi finansial perbankan. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat menghitung waktu penggandaan dana tabungan dengan bunga nominal bulanan, rujuk cabang Matematika Keuangan; saat membaca keluaran kultur sel dan uji residu data eksperimen, gunakan panduan Buku 09. Latihan: Petakan satu contoh soal ke cabang yang tepat dari ketiga cabang tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menutup keseluruhan Blueprint Buku 09 secara tuntas dan disiplin.</p>
  <h4>Keterkaitan</h4><p>Menjamin keselarasan penuh dengan catatan Batas Cakupan di bagian awal berkas.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah suku bunga perbankan dengan konstanta biologis di satu laporan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
<li><strong>[S1]</strong> Giordano, F. R., Fox, W. P., & Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (5th ed.). Brooks/Cole / Cengage. ISBN 978-1-285-05090-4.</li>
<li><strong>[S2]</strong> Strogatz, S. H. (2024). <em>Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering</em> (3rd ed.). Chapman & Hall/CRC. ISBN 978-0-367-02650-9.</li>
<li><strong>[S3]</strong> Murray, J. D. (2002). <em>Mathematical Biology I: An Introduction</em> (3rd ed.). Springer-Verlag. ISBN 0-387-95223-3.</li>
<li><strong>[S4]</strong> Braun, M. (1993). <em>Differential Equations and Their Applications: An Introduction to Applied Mathematics</em> (4th ed.). Springer-Verlag. ISBN 978-0-387-94330-5.</li>
</ol>

<p><em>Catatan Verifikasi Sumber:</em> Seluruh referensi utama [S1]-[S4] merupakan buku teks akademik otoritatif dari penerbit bereputasi (Cengage/Brooks-Cole, Chapman &amp; Hall/CRC, dan Springer-Verlag) yang diverifikasi langsung melalui pencarian web pada ronde 2026-12-19.</p>