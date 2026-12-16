<h1>Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa-Kekakuan</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Persamaan gerak MDOF; matriks massa, matriks kekakuan (koefisien pengaruh), dan matriks peredam; contoh sistem 2DOF bergandengan; eigenvalue dan eigenvector tingkat pengantar; frekuensi alami dan bentuk modus (mode shape); koordinat utama (modal coordinates); peredam getaran dinamis (dynamic vibration absorber) dan pendekatan Dunkerley-Rayleigh tingkat pengantar. TIDAK membahas analisis modal lengkap dan pengujiannya (milik Buku 31: Konstruksi dan Perancangan Mekanikal), serta tidak membahas prosedur dan validasi analisis modal berbasis FEA (milik Buku 23: Konstruksi dan Perancangan Mekanikal).</p>

<details>
<summary><h2>Bab 1: Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan gerak sistem dua derajat kebebasan bergandengan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Gunakan koordinat x₁ dan x₂ pada arah positif yang sama agar tanda gaya pegas penghubung konsisten dalam model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini mengenalkan notasi matriks massa, redaman, kekakuan, perpindahan, dan gaya untuk mesin dua derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan dua kompresor, massa m₁ = 2 kg dan m₂ = 3 kg dihubungkan pegas k₁ = 120 N/m, k₂ = 90 N/m, dan k₁₂ = 30 N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah matriks massa dalam kg, C matriks redaman dalam N·s/m, K matriks kekakuan dalam N/m, dan x serta f masing-masing dalam m dan N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan geraknya ialah Mẍ + Cẋ + Kx = f, dengan M = diag(m₁,m₂) dan K = [[k₁+k₁₂,−k₁₂],[−k₁₂,k₂+k₁₂]].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m₁ = 1 kg, m₂ = 1 kg, k₁ = k₂ = 2 N/m, dan k₁₂ = 1 N/m, K = [[3,−1],[−1,3]]; Latihan: tentukan satuan setiap entri M, C, dan K.</p>
  <h4>Batas Cakupan</h4><p>Model menganggap perpindahan kecil dan pegas linear; satuan campuran atau arah koordinat yang berbeda merusak konsistensi persamaan.</p>
  <h4>Keterkaitan</h4><p>Notasi matriks pada subbab ini menjadi dasar penyusunan persamaan kerja serta analisis frekuensi alami pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memberi satuan N/m pada massa atau menghilangkan tanda negatif pada elemen kekakuan silang K₁₂.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kerja diperoleh dengan menyeimbangkan gaya inersia, redaman, elastis, dan gaya luar pada masing-masing massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini merumuskan persamaan gerak dua massa dan menjelaskan asumsi yang membatasi penerapan model pada mesin nyata.</p>
  <h4>Poin bahasan</h4><p>Pada meja uji pompa, m₁ = 4 kg dan m₂ = 6 kg ditopang k₁ = 200 N/m, k₂ = 300 N/m, serta pegas penghubung k₁₂ = 100 N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pegas penghubung sebanding dengan beda perpindahan kedua massa, sedangkan gaya redaman viskos sebanding dengan kecepatan relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua massa, m₁ẍ₁+c₁ẋ₁+(k₁+k₁₂)x₁−k₁₂x₂=f₁ dan m₂ẍ₂+c₂ẋ₂+(k₂+k₁₂)x₂−k₁₂x₁=f₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m₁ = m₂ = 1 kg, k₁ = k₂ = 2 N/m, k₁₂ = 1 N/m, dan redaman nol, persamaan bebas memberi det(K−ω²M) = (3−ω²)²−1 = 0, sehingga ω₁ = √2 dan ω₂ = 2 rad/s; Latihan: jelaskan asumsi linearitasnya.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk gerak translasi kecil, parameter konstan, dan elemen linear; kelonggaran sambungan memerlukan model tambahan.</p>
  <h4>Keterkaitan</h4><p>Setelah persamaan gaya ditetapkan, prosedur berikutnya menyusun matriks dan mencari frekuensi serta bentuk modus sistem.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan gaya pegas penghubung dengan tanda sama pada kedua persamaan tanpa memperhatikan arah koordinat.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.1</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Ikuti urutan identifikasi parameter, pembentukan matriks, penentuan determinan karakteristik, lalu pemeriksaan satuan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini memberi alur hitung terstruktur untuk memperoleh frekuensi alami dari model dua derajat kebebasan mesin.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan kipas industri, m₁ = 2 kg dan m₂ = 2 kg, dengan k₁ = 3 N/m, k₂ = 3 N/m, serta k₁₂ = 1 N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami ω diperoleh dari solusi tak nol vektor modus φ bagi persamaan (K−ω²M)φ = 0 tanpa gaya luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat solusi tak nol ialah det(K−ω²M) = 0; setelah akar ω² ditemukan, substitusikan tiap akar untuk mendapatkan rasio komponen modus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M = diag(2,2) kg dan K = [[4,−1],[−1,4]] N/m, det(K−ω²M) = (4−2ω²)²−1 = 0, sehingga ω² = 1,5 atau 2,5 dan ω ≈ 1,225 atau 1,581 rad/s; Latihan: normalisasi modus pertama.</p>
  <h4>Batas Cakupan</h4><p>Akar ω² harus positif untuk sistem stabil konservatif; periksa kembali pembulatan dan kesesuaian dimensi sebelum menafsirkan hasil.</p>
  <h4>Keterkaitan</h4><p>Nilai frekuensi dan vektor modus hasil hitung dapat disajikan sebagai tabel atau grafik respons untuk evaluasi desain.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menyelesaikan determinan terhadap ω, bukan ω², atau memakai matriks K yang tidak simetris.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>D. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Tabel modus dan grafik respons membantu mengenali frekuensi resonansi, arah gerak relatif, serta simpul perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini melatih pembacaan hasil standar agar keluaran analisis dua massa dapat digunakan untuk menilai perilaku mesin.</p>
  <h4>Poin bahasan</h4><p>Pada rangka motor dan panel, m₁ = 1 kg, m₂ = 2 kg, k₁ = 3 N/m, k₂ = 5 N/m, dan k₁₂ = 1 N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk modus φ menunjukkan rasio amplitudo antarkoordinat pada satu frekuensi alami, bukan amplitudo absolut respons paksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk respons harmonik, amplitudo kompleks memenuhi (K−ω²M+iωC)X = F; puncak grafik dapat bergeser akibat redaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M = diag(1,1) kg dan K = [[6,−2],[−2,6]] N/m, ω₁ = 2 rad/s dan φ₁ = [1,1], sedangkan ω₂ = √8 ≈ 2,83 rad/s dan φ₂ = [1,−1]; Latihan: tafsirkan arah gerak panel pada modus kedua.</p>
  <h4>Batas Cakupan</h4><p>Puncak grafik terukur tidak selalu sama dengan frekuensi alami tak teredam, terutama saat redaman atau gaya eksitasi berubah.</p>
  <h4>Keterkaitan</h4><p>Pembacaan frekuensi dan modus menjadi masukan untuk menetapkan batas operasi serta faktor keamanan komponen.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca ordinat grafik modus sebagai perpindahan dalam meter jika bentuk modus telah dinormalisasi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>E. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Batas aman ditentukan dengan membandingkan respons operasi terhadap batas perpindahan, tegangan, dan jarak bebas yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Subbab ini menghubungkan prediksi respons dua derajat kebebasan dengan keputusan operasi dan margin keselamatan mesin.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan mesin pemotong, m₁ = 5 kg dan m₂ = 4 kg, dengan k₁ = 500 N/m, k₂ = 400 N/m, serta k₁₂ = 100 N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan terhadap batas respons adalah rasio nilai batas yang diizinkan terhadap nilai respons maksimum hasil analisis atau pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk batas perpindahan x_izin, faktor keamanan n = x_izin/x_maks; operasi memenuhi kriteria bila x_maks tidak melampaui x_izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika analisis memberi x_maks = 0,8 mm dan batas dudukan x_izin = 2,0 mm, faktor keamanan n = 2,0/0,8 = 2,5; Latihan: hitung n untuk x_maks = 1,25 mm.</p>
  <h4>Batas Cakupan</h4><p>Faktor keamanan berbasis perpindahan tidak menggantikan pemeriksaan tegangan, kelelahan, kelonggaran, atau ketentuan standar mesin terkait.</p>
  <h4>Keterkaitan</h4><p>Kriteria batas aman menggunakan keluaran persamaan gerak dan grafik respons untuk menentukan rentang operasi yang dapat diterima.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan sistem aman hanya dari frekuensi alami tanpa membandingkan amplitudo respons dengan batas yang berlaku.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas matriks massa dan matriks kekakuan dari koefisien pengaruh secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada gantry dua lantai, tabel lendutan akibat gaya satuan memberi koefisien pengaruh yang membentuk matriks fleksibilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah data koefisien pengaruh menjadi matriks kekakuan dan memeriksa konsistensi satuannya.</p>
  <h4>Poin bahasan</h4><p>Untuk gantry, baca αᵢⱼ sebagai perpindahan koordinat i akibat gaya satuan pada koordinat j, bukan sebagai kekakuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien pengaruh αᵢⱼ menyatakan perpindahan pada titik i per satuan gaya yang bekerja di titik j.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α = [[2, 1], [1, 2]] mm/kN, K = α⁻¹ = ⅓[[2, −1], [−1, 2]] kN/mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Gantry dua lantai memiliki α = [[2, 1], [1, 2]] mm/kN; det α = 3, sehingga K = α⁻¹ = ⅓[[2, −1], [−1, 2]] kN/mm. Latihan: hitung K untuk α = [[3, 1], [1, 2]] mm/kN.</p>
  <h4>Batas Cakupan</h4><p>Inversi hanya sah bila matriks pengaruh terukur lengkap, koordinat konsisten, dan determinannya tidak nol.</p>
  <h4>Keterkaitan</h4><p>Matriks kekakuan hasil inversi dipasangkan dengan matriks massa untuk membentuk persamaan eigen getaran bebas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menukar indeks αᵢⱼ dengan αⱼᵢ atau mengabaikan konversi milimeter ke meter sebelum analisis.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor 180 kg, batas aman kekakuan diperiksa terhadap beban dinamis dan faktor keamanan desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan batas kekakuan minimum dengan membedakan nilai desain dari nilai hasil pengukuran.</p>
  <h4>Poin bahasan</h4><p>Untuk kompresor, gunakan faktor keamanan 1,5 pada kekakuan terukur agar penurunan kekakuan layanan tetap terakomodasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan kekakuan adalah rasio kekakuan tersedia terhadap kekakuan minimum yang disyaratkan oleh desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika k_ukur = 270 kN/m dan k_min = 180 kN/m, faktor keamanan n = k_ukur/k_min = 1,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan kompresor 180 kg mensyaratkan k_min = 180 kN/m; hasil uji memberi k_ukur = 270 kN/m, maka n = 270/180 = 1,5 dan batas desain terpenuhi. Latihan: hitung n bila k_ukur turun menjadi 225 kN/m.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini berlaku pada rentang beban dan temperatur uji yang mewakili operasi kompresor, bukan kondisi transien ekstrem.</p>
  <h4>Keterkaitan</h4><p>Kekakuan aman menjaga frekuensi alami sistem tetap jauh dari frekuensi putar dan harmonik dominan mesin.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan faktor keamanan pada massa atau frekuensi tanpa menyatakan besaran desain yang menjadi acuannya.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>C. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Rangka dudukan pompa 2 derajat kebebasan dapat kehilangan kestabilan bila matriks kekakuannya singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali mode gagal berupa mekanisme bebas, ketidakstabilan, dan respons resonan dari matriks sistem.</p>
  <h4>Poin bahasan</h4><p>Untuk rangka pompa, periksa determinan dan nilai eigen K sebelum menafsirkan frekuensi alami sebagai respons fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal mekanisme terjadi ketika ada perpindahan tak nol yang tidak menghasilkan gaya pemulih pada struktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk K = [[200, −100], [−100, 100]] kN/m, det K = 10.000 (kN/m)², sehingga K nonsingular.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka pompa memiliki K = [[200, −100], [−100, 100]] kN/m; det K = 20.000 − 10.000 = 10.000 (kN/m)², jadi tidak singular. Latihan: tentukan apakah K = [[100, −100], [−100, 100]] kN/m memiliki mekanisme bebas.</p>
  <h4>Batas Cakupan</h4><p>Determinannya positif saja belum membuktikan semua mode stabil; periksa juga definit positif dan kondisi tumpuan.</p>
  <h4>Keterkaitan</h4><p>Mode gagal struktural mengubah nilai eigen masalah det(K − ω²M) = 0 dan dapat menghasilkan frekuensi nol.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap frekuensi nol sebagai kesalahan numerik sebelum memeriksa sambungan, tumpuan, dan koordinat bebas.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>D. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Isolator elastomer untuk meja uji 240 kg dipilih dengan mencocokkan kekakuan katalog dan frekuensi sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai komponen katalog berdasarkan massa terpasang, kekakuan, dan batas frekuensi operasi.</p>
  <h4>Poin bahasan</h4><p>Untuk meja uji, empat isolator paralel berkekakuan 60 kN/m masing-masing memberi kekakuan total 240 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan total komponen paralel adalah jumlah kekakuan tiap isolator pada arah gerak yang dianalisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan m = 240 kg dan k = 240 kN/m, ωₙ = √(k/m) = √(1.000) = 31,62 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji 240 kg memakai empat isolator paralel, masing-masing k = 60 kN/m; k_total = 240 kN/m dan ωₙ = √(240.000/240) = 31,62 rad/s. Latihan: hitung ωₙ untuk tiga isolator identik.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog harus dikoreksi terhadap prabeban, temperatur, amplitudo kerja, dan toleransi kekakuan komponen.</p>
  <h4>Keterkaitan</h4><p>Kekakuan katalog mengisi elemen matriks K, sedangkan massa meja dan muatan membentuk matriks M.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih isolator hanya dari kapasitas beban statis tanpa memeriksa kekakuan dinamis dan frekuensi sasaran.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
  <details>
  <summary><h3>E. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Rotor kipas 12 kg pada dua bantalan diperiksa silang dengan pendekatan Rayleigh untuk mendeteksi salah input matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan hasil matriks dengan estimasi tangan melalui energi potensial dan energi kinetik.</p>
  <h4>Poin bahasan</h4><p>Untuk rotor kipas, gunakan bentuk modus uji x = [1, 2]ᵀ dan hitung frekuensi Rayleigh dari energi sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Rayleigh adalah estimasi ω_R yang diperoleh dari rasio energi kekakuan terhadap energi massa pada bentuk modus uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²); gunakan matriks penuh melalui ω_R² = (xᵀKx)/(xᵀMx).</p>
  <h4>Contoh &amp; latihan</h4><p>Rotor kipas memakai K = diag(8.000, 12.000) N/m, M = diag(4, 8) kg, dan x = [1, 2]ᵀ; ω_R² = 56.000/36 = 1.555,56 s⁻². Latihan: hitung ω_R.</p>
  <h4>Batas Cakupan</h4><p>Estimasi Rayleigh bergantung pada bentuk modus uji dan tidak menggantikan penyelesaian eigen untuk nilai frekuensi presisi.</p>
  <h4>Keterkaitan</h4><p>Kesesuaian hasil Rayleigh dengan solusi eigen menjadi pemeriksaan silang atas satuan dan susunan matriks.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai xᵢ sebagai perpindahan terukur bila bentuk tersebut hanya asumsi untuk estimasi Rayleigh.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>F. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada meja mesin frais 320 kg, pencatatan gaya dalam newton dan lendutan dalam milimeter rawan mencampur satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencegah kesalahan bengkel saat mengukur koefisien pengaruh dan menyusun matriks kekakuan.</p>
  <h4>Poin bahasan</h4><p>Untuk meja frais, ubah lendutan milimeter ke meter sebelum menghitung fleksibilitas dalam m/N dan menginversinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan satuan terjadi ketika gaya, perpindahan, massa, atau kekakuan dicampur tanpa konversi ke sistem konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gaya 1.000 N dan lendutan 0,5 mm, α = 0,0005/1.000 = 5 × 10⁻⁷ m/N.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja frais menerima gaya 1.000 N dan melendut 0,5 mm; α = 0,0005/1.000 = 5 × 10⁻⁷ m/N, sehingga k = 1/α = 2.000.000 N/m. Latihan: hitung k untuk lendutan 0,8 mm.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran bengkel harus mencatat arah gaya, titik ukur, kondisi tumpuan, dan resolusi alat sebelum data dipakai.</p>
  <h4>Keterkaitan</h4><p>Koefisien pengaruh yang salah satuan menghasilkan matriks K keliru dan menggeser prediksi frekuensi alami.</p>
  <h4>Kesalahan umum</h4><p>Jangan membalik nilai lendutan numerik dalam milimeter lalu melabeli hasilnya N/m tanpa konversi satuan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas matriks peredam dan asumsi peredam sebanding tingkat pengantar secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Untuk meja uji motor 12 kg, cocokkan koefisien redaman katalog dengan kecepatan operasi dan gaya yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih peredam katalog dengan koefisien yang memadai tanpa melampaui gaya 25 N pada kecepatan 0,12 m/s.</p>
  <h4>Poin bahasan</h4><p>Dua peredam paralel masing-masing 90 N·s/m menghasilkan koefisien ekuivalen 180 N·s/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien redaman c menyatakan gaya viskos per satuan kecepatan relatif, dengan satuan N·s/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = c·v; untuk komponen paralel, c_eq = Σc_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja uji motor, dua peredam 90 N·s/m dipasang paralel; c_eq = 90 + 90 = 180 N·s/m dan F = 180 × 0,12 = 21,6 N. Latihan: hitung gaya saat kecepatannya 0,10 m/s.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog berlaku pada arah kerja, suhu, frekuensi, dan rentang kecepatan yang ditetapkan produsennya.</p>
  <h4>Keterkaitan</h4><p>Koefisien komponen terpilih menjadi entri matriks peredam setelah orientasi dan hubungan mekanis dipastikan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan gaya maksimum katalog dengan koefisien redaman tanpa memeriksa kecepatan kerja.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor dua koordinat, periksa matriks dari satu peredam tanah dan satu peredam antarmassa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pastikan tanda dan jumlah setiap entri konsisten dengan gaya redaman yang bekerja pada kedua koordinat.</p>
  <h4>Poin bahasan</h4><p>Untuk c₁ = 120 dan c₂ = 80 N·s/m, matriks harus simetris dan jumlah barisnya 120 serta 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks peredam memetakan vektor kecepatan koordinat ke gaya redaman bertanda negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = [[c₁ + c₂, −c₂], [−c₂, c₂]]; f_d = −C·ẋ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan kompresor, c₁ = 120 dan c₂ = 80 N·s/m memberi C = [[200, −80], [−80, 80]]; matriks simetris dan jumlah barisnya 120 serta 0. Latihan: verifikasi gaya untuk ẋ = [0,1; 0,2] m/s.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini mengasumsikan gerak translasi sejajar dan peredam linier yang terhubung tanpa kelonggaran.</p>
  <h4>Keterkaitan</h4><p>Matriks yang lolos pemeriksaan dapat dipakai bersama matriks massa dan kekakuan dalam persamaan gerak.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan tanda pada elemen luar diagonal merusak representasi gaya relatif antarmassa.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka pompa 18 kg, pemasangan miring dapat membuat kecepatan batang berbeda dari kecepatan koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali dampak salah orientasi dan sambungan longgar sebelum nilai redaman dimasukkan ke model.</p>
  <h4>Poin bahasan</h4><p>Peredam 250 N·s/m yang menerima kecepatan batang 0,08 m/s menghasilkan gaya aksial 20 N.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman efektif pada koordinat bergantung pada proyeksi arah gerak dan rasio perpindahan mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_d = c·v_rel; untuk gerak searah, c_eff = c·(∂s/∂x)².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka pompa, peredam 250 N·s/m menerima kecepatan batang 0,08 m/s sehingga F_d = 250 × 0,08 = 20 N; jika proyeksi gerak 0,8, c_eff = 250 × 0,8² = 160 N·s/m. Latihan: hitung c_eff untuk proyeksi 0,6.</p>
  <h4>Batas Cakupan</h4><p>Relasi proyeksi tersebut berlaku untuk gerak kecil dengan rasio perpindahan mekanisme yang hampir konstan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan bengkel menghubungkan kondisi sambungan fisik dengan koefisien yang digunakan dalam model matriks.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan sudut pemasangan atau kelonggaran sambungan dapat membuat redaman model jauh dari kondisi nyata.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
  <details>
  <summary><h3>D. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada isolator kipas 40 kg, redaman Rayleigh dapat dipilih untuk mencocokkan dua frekuensi modal sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tentukan koefisien proporsional yang menghasilkan rasio redaman sesuai sasaran pada rentang frekuensi kerja.</p>
  <h4>Poin bahasan</h4><p>Dengan α = 0,8 s⁻¹ dan β = 0,002 s, ζ menjadi 0,05 pada 10 rad/s dan 0,04 pada 20 rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman Rayleigh mengaproksimasi matriks peredam sebagai kombinasi linier matriks massa dan kekakuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>C = αM + βK; ζ_i = 0,5(α/ω_i + βω_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan ω₁ = 10 dan ω₂ = 20 rad/s, α = 0,8 s⁻¹ serta β = 0,002 s memberi ζ₁ = 0,5(0,08 + 0,02) = 0,05 dan ζ₂ = 0,5(0,04 + 0,04) = 0,04. Latihan: evaluasi ζ pada 15 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Model proporsional ini merupakan pendekatan dan tidak menjamin redaman modal tepat di luar rentang sasaran.</p>
  <h4>Keterkaitan</h4><p>Keputusan α dan β menentukan matriks peredam yang dipakai untuk analisis respons modal kipas.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap satu pasangan α dan β menghasilkan rasio redaman yang sama pada semua frekuensi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.5</p>
  </details>
  <details>
  <summary><h3>E. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja optik tiga koordinat, konsistensi satuan m, kg, dan detik mencegah salah skala matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bedakan koefisien redaman, kecepatan relatif, gaya, dan satuan setiap besaran dalam persamaan.</p>
  <h4>Poin bahasan</h4><p>Untuk koordinat translasi, C bersatuan N·s/m dan hasil C·ẋ bersatuan N.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol C menyatakan matriks peredam, c_ij elemennya, dan ẋ menyatakan vektor kecepatan koordinat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mẍ + Cẋ + Kx = f; [M] = kg, [C] = N·s/m, [K] = N/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja optik, elemen c₁₂ = −45 N·s/m dikalikan kecepatan ẋ₂ = 0,2 m/s memberi kontribusi gaya −9 N pada persamaan koordinat pertama. Latihan: tentukan satuan hasil untuk c₁₂ẋ₂.</p>
  <h4>Batas Cakupan</h4><p>Satuan N·s/m hanya sesuai untuk koordinat translasi; koordinat rotasi memerlukan satuan torsi per kecepatan sudut.</p>
  <h4>Keterkaitan</h4><p>Notasi dan satuan yang konsisten memudahkan pemeriksaan dimensi sebelum matriks diselesaikan secara numerik.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan translasi dan rotasi tanpa transformasi mekanis membuat entri matriks tidak sebanding.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>F. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada suspensi kursi operator 25 kg, model linier viskos digunakan untuk respons getaran kecil di sekitar posisi setimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hubungkan gaya redaman dengan kecepatan relatif dan nyatakan syarat penggunaan model linier.</p>
  <h4>Poin bahasan</h4><p>Peredam antarkoordinat menghasilkan gaya berlawanan arah pada kedua massa dan bergantung pada beda kecepatannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman viskos linier menganggap gaya sebanding dengan kecepatan relatif melalui koefisien konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mẍ + Cẋ + Kx = f(t); f_d = −Cẋ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kursi operator, peredam antarkoordinat c = 150 N·s/m melihat kecepatan relatif 0,06 m/s; gaya relatifnya F_d = −150 × 0,06 = −9 N, dengan tanda menentang gerak. Latihan: hitung gaya saat beda kecepatan −0,04 m/s.</p>
  <h4>Batas Cakupan</h4><p>Model mengabaikan gesekan kering, histeresis, kelonggaran, dan perubahan koefisien akibat suhu atau amplitudo.</p>
  <h4>Keterkaitan</h4><p>Persamaan kerja menjadi dasar menyusun respons waktu setelah M, C, K, dan gaya eksitasi ditentukan.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hukum viskos linier pada peredam gesek kering tanpa validasi dapat memberi prediksi keliru.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.1</p>
  </details>
  <details>
  <summary><h3>G. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan sensor 50 kg dengan kekakuan 20.000 N/m, hitung redaman dari rasio redaman sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan urutan hitung dari frekuensi alami hingga koefisien redaman viskos yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Untuk ζ = 0,08, koefisien redaman yang diperlukan adalah 160 N·s/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman kritis adalah nilai acuan yang memisahkan respons osilatif dari respons nonosilatif pada sistem satu derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k/m); c_cr = 2√(km); c = ζc_cr.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan sensor, m = 50 kg dan k = 20.000 N/m memberi c_cr = 2√(50 × 20.000) = 2.000 N·s/m; untuk ζ = 0,08, c = 0,08 × 2.000 = 160 N·s/m. Latihan: hitung ω_n dalam rad/s.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini berlaku untuk model satu derajat kebebasan dengan kekakuan dan redaman linier.</p>
  <h4>Keterkaitan</h4><p>Koefisien hasil hitung dapat menjadi parameter awal sebelum perluasan ke matriks sistem banyak derajat kebebasan.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai c_cr sebagai koefisien desain tanpa mengalikannya dengan rasio redaman sasaran.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.1</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas masalah nilai eigen dan vektor eigen untuk frekuensi serta bentuk modus secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan dua massa, keputusan desain memakai frekuensi alami dan bentuk modus untuk menilai respons dinamis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tentukan pasangan frekuensi dan modus yang menjadi dasar pemilihan kekakuan dudukan mesin dua tingkat.</p>
  <h4>Poin bahasan</h4><p>Untuk m₁ = m₂ = 2 kg dan kekakuan matriks 1.500 serta 500 N/m, evaluasi kedua frekuensi alami sistem.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen adalah kuadrat frekuensi alami, sedangkan vektor eigen menyatakan perbandingan gerak antarmassa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan karakteristiknya det(K − ω²M) = 0, dengan ω = √λ dan Kφ = λMφ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M = 2I kg dan K = [[1.500, −500], [−500, 1.500]] N/m, λ = 500 dan 1.000 s⁻², sehingga ω = 22,36 dan 31,62 rad/s; modusnya [1,1] dan [1,−1]. Latihan: tentukan frekuensi dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini berlaku untuk model linear tanpa redaman dengan massa dan kekakuan konstan selama operasi mesin.</p>
  <h4>Keterkaitan</h4><p>Frekuensi dan modus terpilih menjadi masukan bagi pemeriksaan resonansi serta rancangan isolator dudukan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan nilai eigen λ dengan frekuensi ω karena λ memiliki satuan s⁻², bukan rad/s.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor dua cakram, konsistensi notasi membedakan frekuensi sudut, frekuensi biasa, dan nilai eigen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan simbol dan satuan yang konsisten saat melaporkan karakteristik getaran rotor bermassa 4 kg.</p>
  <h4>Poin bahasan</h4><p>Untuk kekakuan lokal 800 N/m dan massa cakram 4 kg, nyatakan λ, ω, dan f tanpa mencampur satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol φ menyatakan vektor modus tanpa satuan, sedangkan λ berdimensi s⁻² dan ω berdimensi rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungannya ialah λ = ω², ω = 2πf, dan f = ω/(2π), dengan f dalam Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 4 kg dan k = 800 N/m, λ = k/m = 200 s⁻², ω = √200 = 14,14 rad/s, dan f = 14,14/(2π) = 2,25 Hz. Latihan: nyatakan λ dalam s⁻² untuk k = 1.800 N/m.</p>
  <h4>Batas Cakupan</h4><p>Satuan radian tidak mengubah dimensi waktu pada ω, tetapi harus dicantumkan agar pelaporan frekuensi jelas.</p>
  <h4>Keterkaitan</h4><p>Notasi yang seragam memudahkan perbandingan hasil analisis eigen dengan data uji getaran rotor.</p>
  <h4>Kesalahan umum</h4><p>Hindari menuliskan λ dalam Hz atau menyebut ω sebagai frekuensi siklus per detik tanpa konversi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>C. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja mesin dua massa, persamaan eigen berlaku setelah model linear dan koordinat bebas ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pahami asumsi yang memungkinkan persamaan massa-kekakuan digunakan untuk menghitung modus meja mesin.</p>
  <h4>Poin bahasan</h4><p>Modelkan massa 2 kg dan 3 kg dengan kekakuan terpisah 800 N/m dan 2.700 N/m sebagai sistem tanpa kopling.</p>
  <h4>Definisi &amp; notasi</h4><p>Masalah eigen tak teredam mencari gerak harmonik bebas pada sistem dengan matriks massa dan kekakuan tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi x = φ sin(ωt) menghasilkan (K − ω²M)φ = 0 dan syarat solusi nontrivial det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M = diag(2,3) kg dan K = diag(800,2.700) N/m, λ₁ = 800/2 = 400 s⁻² dan λ₂ = 2.700/3 = 900 s⁻², sehingga ω₁ = 20 dan ω₂ = 30 rad/s. Latihan: hitung f₂ dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini tidak langsung menggambarkan redaman, kekakuan nonlinear, atau perubahan kondisi kontak pada meja.</p>
  <h4>Keterkaitan</h4><p>Asumsi model menentukan apakah hasil eigen dapat dipakai untuk prediksi respons mesin yang nyata.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan kopling mekanis apabila elemen penghubung membuat matriks kekakuan memiliki suku luar diagonal.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>D. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka mesin dua tingkat, urutan penyelesaian matriks mencegah kesalahan tanda dan satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan prosedur eigen secara runtut untuk memperoleh frekuensi alami dan bentuk modus rangka mesin.</p>
  <h4>Poin bahasan</h4><p>Gunakan massa masing-masing 1 kg serta matriks kekakuan dalam kN/m dengan diagonal 6 dan luar diagonal −2.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung membentuk determinan karakteristik, mencari λ, lalu menyelesaikan vektor modus tiap nilai eigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk K dalam N/m dan M dalam kg, selesaikan det(K − λM) = 0, kemudian hitung ω = √λ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M = I kg dan K = [[6.000, −2.000], [−2.000, 6.000]] N/m, determinan memberi λ = 4.000 dan 8.000 s⁻²; maka ω = 63,25 dan 89,44 rad/s, dengan modus [1,1] dan [1,−1]. Latihan: hitung frekuensi pertama dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Normalisasi modus boleh dipilih bebas, tetapi seluruh komponen dalam satu vektor harus memakai skala yang sama.</p>
  <h4>Keterkaitan</h4><p>Hasil setiap tahap dapat diperiksa melalui substitusi kembali ke persamaan Kφ = λMφ.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai angka kekakuan kN/m seolah-olah N/m karena kesalahan skala mengubah frekuensi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>E. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada fondasi kompresor dua massa, tabel modus merangkum frekuensi dan amplitudo relatif tiap koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Baca urutan frekuensi serta arah gerak dari tabel dan grafik modus fondasi kompresor.</p>
  <h4>Poin bahasan</h4><p>Untuk M = 2I kg dan K berdagonal 3.000 N/m serta berluar diagonal −1.000 N/m, bandingkan kedua modus.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik modus menampilkan amplitudo relatif koordinat, sedangkan tabel eigen mencatat frekuensi dan vektor terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi dapat dibaca dari λ melalui ω = √λ, sedangkan pemeriksaan bentuk memakai Kφ = λMφ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M = 2I kg dan K = [[3.000, −1.000], [−1.000, 3.000]] N/m, λ = 1.000 dan 2.000 s⁻²; tabel memberi ω = 31,62 dan 44,72 rad/s dengan modus [1,1] dan [1,−1]. Latihan: jelaskan arah gerak modus kedua.</p>
  <h4>Batas Cakupan</h4><p>Skala vertikal grafik modus biasanya relatif, sehingga amplitudonya bukan perpindahan operasi tanpa normalisasi.</p>
  <h4>Keterkaitan</h4><p>Pembacaan tabel membantu menghubungkan frekuensi eigen dengan lokasi massa yang bergerak searah atau berlawanan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan amplitudo fisik dari tinggi grafik modus tanpa mengetahui skala dan normalisasinya.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dua frekuensi alami dan dua bentuk modus sistem bergandengan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka uji dua massa 2 kg, kekakuan lantai 8.000 N/m dan pegas kopel 2.000 N/m membentuk sistem simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tentukan frekuensi alami dan bentuk modus dengan menyusun persamaan gerak matriks, lalu mencari akar persamaan karakteristik.</p>
  <h4>Poin bahasan</h4><p>Susun M dan K, hitung det(K − ω²M) = 0, lalu substitusikan setiap akar untuk memperoleh rasio amplitudo modus.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami adalah frekuensi osilasi bebas, sedangkan bentuk modus menyatakan rasio simpangan antarmassa pada frekuensi tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M = 2I dan K = [[10.000, −2.000], [−2.000, 10.000]], diperoleh det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Akar λ = ω² adalah 4.000 dan 6.000 s⁻², sehingga ω₁ = 63,25 dan ω₂ = 77,46 rad/s; modusnya [1,1] dan [1,−1]. Latihan: verifikasi kedua akar dengan determinan.</p>
  <h4>Batas Cakupan</h4><p>Model menganggap pegas linier, redaman diabaikan, dan massa bergerak hanya pada satu arah translasi.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini menjadi dasar pembacaan tabel eigen dan pemeriksaan hasil analisis sistem MDOF yang lebih besar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghilangkan tanda negatif pada elemen kopel di luar diagonal karena hal itu mengubah persamaan karakteristik.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>B. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada meja isolasi 5 kg per pelat, pegas tanah 10.000 N/m dan kopel 5.000 N/m menghasilkan dua pola gerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan tabel eigen dan grafik modus untuk mengidentifikasi frekuensi, arah gerak relatif, serta amplitudo ternormalisasi.</p>
  <h4>Poin bahasan</h4><p>Baca kolom eigen secara konsisten, periksa satuan frekuensi, lalu bandingkan tanda komponen modus untuk mengenali gerak sefase.</p>
  <h4>Definisi &amp; notasi</h4><p>Modus sefase memiliki komponen bertanda sama, sedangkan modus berlawanan fase memiliki komponen dengan tanda berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua massa sama, λ₁ = k/m dan λ₂ = (k + 2kₐ)/m; frekuensi sudutnya adalah ωᵢ = √λᵢ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 5 kg, k = 10.000 N/m, dan kₐ = 5.000 N/m, tabel memberi λ₁ = 2.000 serta λ₂ = 4.000 s⁻²; ω₁ = 44,72 dan ω₂ = 63,25 rad/s. Latihan: tandai fase tiap modus.</p>
  <h4>Batas Cakupan</h4><p>Skala grafik dapat mengubah panjang vektor tampak, tetapi tidak mengubah rasio komponen eigenvektor yang tertera.</p>
  <h4>Keterkaitan</h4><p>Pembacaan yang benar membantu menghubungkan keluaran perangkat lunak dengan gerak fisik meja dan fondasinya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan frekuensi dalam hertz dengan frekuensi sudut dalam rad/s saat membaca sumbu grafik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>C. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Dudukan kompresor 4 kg memakai kekakuan tanah 12.000 N/m dan pegas kopel 3.000 N/m, dengan putaran operasi 300 rpm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Nilai jarak frekuensi operasi terhadap frekuensi alami terendah sebagai pemeriksaan awal risiko resonansi.</p>
  <h4>Poin bahasan</h4><p>Hitung rasio frekuensi operasi terhadap frekuensi alami, lalu tetapkan batas penerimaan sesuai spesifikasi dan standar proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemisahan frekuensi membandingkan frekuensi alami dengan frekuensi eksitasi, bukan menggantikan analisis respons paksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model simetris memberi ω₁ = √(k/m), ω₂ = √((k + 2kₐ)/m), dan rasio pemisahan r = ω₁/ω_operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 4 kg, k = 12.000 N/m, dan kₐ = 3.000 N/m, ω₁ = 54,77 rad/s; 300 rpm = 31,42 rad/s, jadi r = 1,74. Latihan: bandingkan r dengan batas proyek.</p>
  <h4>Batas Cakupan</h4><p>Rasio 1,74 hanya pemeriksaan awal; batas aman wajib mengikuti redaman, spektrum eksitasi, dan kriteria pemilik mesin.</p>
  <h4>Keterkaitan</h4><p>Hasil pemeriksaan mengarahkan keputusan perubahan massa, kekakuan, atau rentang kecepatan operasi kompresor.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan aman hanya dari rasio frekuensi tanpa memeriksa harmonik putaran dan respons amplitudo.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.10</p>
  </details>
  <details>
  <summary><h3>D. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan pompa 3 kg per unit, kekakuan tanah 9.000 N/m dan kopel 1.500 N/m menentukan pola getar kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali mode berlawanan fase yang dapat memperbesar gerak relatif dan membebani sambungan antardudukan.</p>
  <h4>Poin bahasan</h4><p>Periksa amplitudo relatif, tegangan pengikat, kelonggaran, dan kemungkinan kontak saat modus kedua tereksitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal terjadi ketika respons modus melampaui batas perpindahan, tegangan, atau umur lelah komponen mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem simetris, ω₁ = √(k/m) dan ω₂ = √((k + 2kₐ)/m), dengan vektor modus [1,1] dan [1,−1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 3 kg, k = 9.000 N/m, dan kₐ = 1.500 N/m, ω₁ = 54,77 serta ω₂ = 63,25 rad/s; modus kedua menggerakkan dudukan berlawanan fase. Latihan: tentukan sambungan yang paling terbebani.</p>
  <h4>Batas Cakupan</h4><p>Analisis linear tidak memprediksi benturan, kelonggaran, atau perubahan kekakuan akibat retak dan sambungan longgar.</p>
  <h4>Keterkaitan</h4><p>Identifikasi pola gagal mendukung penempatan sensor dan inspeksi berkala pada sambungan pompa.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan modus kedua hanya karena frekuensinya lebih tinggi daripada modus pertama.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>E. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Isolator dua tingkat untuk mesin 6 kg memakai pegas tanah 18.000 N/m dan kopel antartingkat 6.000 N/m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Cocokkan kekakuan dinamis katalog dengan model agar frekuensi dan bentuk modus rancangan tetap sesuai target.</p>
  <h4>Poin bahasan</h4><p>Periksa rentang beban, kekakuan pada amplitudo kerja, redaman, toleransi produk, serta kondisi pemasangan komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan katalog adalah nilai terukur pada kondisi uji tertentu dan dapat berbeda dari kekakuan dinamis saat operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk massa identik, ω₁ = √(k/m) dan ω₂ = √((k + 2kₐ)/m); gunakan nilai k katalog dalam satuan N/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 6 kg, k = 18.000 N/m, dan kₐ = 6.000 N/m, ω₁ = 54,77 serta ω₂ = 70,71 rad/s; pilih isolator yang memenuhi beban tiap tingkat. Latihan: cek toleransi kekakuan katalog.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog tidak otomatis berlaku pada temperatur, prategang, amplitudo, dan frekuensi operasi yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Data pabrikan yang tervalidasi menjadi masukan matriks kekakuan sebelum evaluasi respons sistem.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih pegas hanya dari kapasitas beban statis tanpa memeriksa kekakuan dinamisnya.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>F. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Rangka mesin 2,5 kg per lantai memiliki kekakuan tanah 5.000 N/m dan kopel 1.000 N/m untuk verifikasi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pastikan akar eigen, bentuk modus, satuan, dan hasil perangkat lunak konsisten dengan hitungan tangan.</p>
  <h4>Poin bahasan</h4><p>Periksa jejak dan determinan matriks, substitusi nilai eigen, serta ortogonalitas modus terhadap matriks massa.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah validasi independen yang menguji kesesuaian hasil numerik dengan persamaan gerak dan asumsi model.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk massa sama, λ₁ = k/m, λ₂ = (k + 2kₐ)/m, dan ortogonalitas massa memenuhi φ₁ᵀMφ₂ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 2,5 kg, k = 5.000 N/m, dan kₐ = 1.000 N/m, λ₁ = 2.000 serta λ₂ = 2.800 s⁻²; ω₁ = 44,72 dan ω₂ = 52,92 rad/s. Latihan: uji φ₁ᵀMφ₂ = 0.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan hanya sah jika model tangan dan model numerik memakai kondisi batas serta parameter yang sama.</p>
  <h4>Keterkaitan</h4><p>Verifikasi ini menutup alur analisis sebelum hasil dipakai untuk keputusan desain dan commissioning.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan eigenvektor dengan skala berbeda tanpa menyamakan normalisasi dan konvensi tandanya.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas koordinat utama (modal coordinates) dan pemisahan persamaan gerak secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka mesin dua tingkat, mode yang terlewat membuat respons antarlantai tampak terpisah padahal kopling masih ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali kegagalan pemisahan akibat mode tak lengkap, normalisasi tidak konsisten, atau matriks massa dan kekakuan yang keliru.</p>
  <h4>Poin bahasan</h4><p>Untuk M = diag(2, 1) kg dan K = diag(800, 500) N/m, kedua mode terpisah karena matriksnya diagonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat utama q menyatakan amplitudo modal, sedangkan perpindahan fisik x diperoleh melalui transformasi x = Φq.</p>
  <h4>Rumus &amp; prosedur</h4><p>det(K − ω²M) = 0; untuk matriks diagonal, ω₁ = √(800/2) = 20 rad/s dan ω₂ = √(500/1) ≈ 22,36 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka dua tingkat dengan M = diag(2, 1) kg dan K = diag(800, 500) N/m, diperoleh ω₁ = 20 rad/s dan ω₂ ≈ 22,36 rad/s; matriks diagonal memastikan pemisahan. Latihan: periksa ortogonalitas kedua mode.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan ideal berlaku untuk sistem linear dengan matriks massa dan kekakuan simetris serta kondisi batas yang tetap.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan mode menjadi dasar untuk membandingkan hasil transformasi koordinat dengan hitungan tangan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan mode dekat dapat menyisakan kopling signifikan, terutama saat frekuensi eksitasi berada di antara kedua mode.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan peredam pada dudukan motor harus memeriksa kecocokan massa aksesori dan kekakuan katalog terhadap sasaran frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan data katalog untuk menentukan kekakuan komponen yang menyetel penyerap dinamik pada frekuensi sasaran.</p>
  <h4>Poin bahasan</h4><p>Untuk penyerap bermassa 5 kg yang ditujukan pada 10 rad/s, kekakuan idealnya 500 N/m sebelum toleransi katalog diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa μ adalah perbandingan massa penyerap terhadap massa utama, sehingga μ = 5/100 = 0,05 untuk unit ini.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₐ = √(kₐ/mₐ); dengan mₐ = 5 kg dan ωₐ = 10 rad/s, kₐ = mₐωₐ² = 500 N/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 100 kg memerlukan penyerap 5 kg pada 10 rad/s; μ = 5/100 = 0,05 dan kₐ = 5 × 10² = 500 N/m. Latihan: bandingkan nilai itu dengan toleransi kekakuan katalog.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog perlu disesuaikan terhadap suhu, prategang, amplitudo kerja, dan variasi produksi komponen.</p>
  <h4>Keterkaitan</h4><p>Kekakuan terpilih masuk ke matriks K dan mengubah frekuensi serta bentuk mode sistem gabungan.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen hanya dari kapasitas beban tanpa memeriksa kekakuan dinamik dapat menggagalkan penyetelan modal.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
  <details>
  <summary><h3>C. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji kompresor, pendekatan Rayleigh memberi pemeriksaan cepat terhadap frekuensi dasar dari model elemen terpusat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Validasi frekuensi hasil komputasi dengan estimasi energi menggunakan bentuk perpindahan coba yang dinyatakan jelas.</p>
  <h4>Poin bahasan</h4><p>Untuk M = diag(3, 2) kg, K = diag(1.200, 400) N/m, dan bentuk x = [1, 0,5]ᵀ, hasil Rayleigh sekitar 19,27 rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi Rayleigh adalah estimasi yang berasal dari rasio energi regangan terhadap energi kinetik untuk bentuk mode pendekatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²) = (1.200 + 100)/(3 + 0,5) ≈ 371,43 s⁻².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meja uji dengan M = diag(3, 2) kg, K = diag(1.200, 400) N/m, dan x = [1, 0,5]ᵀ, ω_R = √(1.300/3,5) ≈ 19,27 rad/s. Latihan: bandingkan dengan frekuensi eigen terendah.</p>
  <h4>Batas Cakupan</h4><p>Estimasi Rayleigh bergantung pada bentuk coba dan tidak menggantikan solusi eigen ketika ketelitian mode diperlukan.</p>
  <h4>Keterkaitan</h4><p>Perbandingan ini membantu menemukan salah satuan atau kekeliruan pemasangan elemen sebelum analisis respons modal.</p>
  <h4>Kesalahan umum</h4><p>Mencampur amplitudo relatif tanpa memasukkannya sebagai kuadrat dalam pembilang dan penyebut mengubah estimasi frekuensi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>D. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan pompa, kekakuan pegas katalog dalam kN/m harus dikonversi sebelum dimasukkan ke model SI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Cegah pergeseran frekuensi modal akibat kesalahan satuan saat data komponen dipindahkan ke lembar kerja analisis.</p>
  <h4>Poin bahasan</h4><p>Dudukan bermassa 100 kg dengan kekakuan 25 kN/m memiliki frekuensi alami sekitar 15,81 rad/s, bukan 0,50 rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsistensi satuan mensyaratkan kekakuan dalam N/m dan massa dalam kg agar ω² berdimensi s⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>25 kN/m = 25.000 N/m; ω = √(k/m) = √(25.000/100) = √250 ≈ 15,81 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan pompa bermassa 100 kg memakai pegas 25 kN/m; konversi memberi 25.000 N/m dan ω = √(25.000/100) ≈ 15,81 rad/s. Latihan: hitung galat bila angka 25 dipakai langsung sebagai N/m.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini menganggap kekakuan linear dan massa efektif dudukan sama dengan massa yang dimodelkan.</p>
  <h4>Keterkaitan</h4><p>Satuan yang benar menjaga matriks M, K, dan persamaan modal tetap konsisten secara dimensional.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan 25 kN/m sebagai 25 N/m menurunkan estimasi frekuensi secara keliru dengan faktor sepuluh.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>E. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan generator 60 kg, keputusan mempertahankan isolator 2.400 N/m didasarkan pada frekuensi target 6,32 rad/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dokumentasikan keputusan desain dengan menautkan parameter komponen, frekuensi sasaran, dan alasan teknis pemilihannya.</p>
  <h4>Poin bahasan</h4><p>Kekakuan 2.400 N/m menghasilkan ωₙ = √(2.400/60) ≈ 6,32 rad/s untuk massa efektif generator tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain modal menetapkan parameter fisik yang menjaga frekuensi dan respons sistem dalam rentang operasi yang dikehendaki.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m); untuk k = 2.400 N/m dan m = 60 kg, ωₙ = √40 ≈ 6,32 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 60 kg dengan isolator 2.400 N/m memberi ωₙ = √(2.400/60) = √40 ≈ 6,32 rad/s; nilai ini dipertahankan karena memenuhi target desain. Latihan: evaluasi perubahan jika massa naik 10%.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini belum menilai redaman, beban kejut, kestabilan fondasi, atau perubahan massa selama operasi.</p>
  <h4>Keterkaitan</h4><p>Frekuensi yang dipilih menjadi masukan untuk memeriksa pemisahan mode dan jarak dari frekuensi eksitasi.</p>
  <h4>Kesalahan umum</h4><p>Mengubah kekakuan demi menaikkan frekuensi tanpa memeriksa beban statik dapat melampaui batas komponen.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>F. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada model rangka sensor 4 kg, penulisan simbol yang konsisten mencegah tertukarnya koordinat fisik dan modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan notasi dan satuan agar transformasi mode dapat dibaca serta diperiksa lintas perangkat lunak dan laporan.</p>
  <h4>Poin bahasan</h4><p>Gunakan x dalam meter, q tanpa satuan untuk mode tak berdimensi, φ sebagai bentuk mode, dan ω dalam rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah matriks massa dalam kg, K matriks kekakuan dalam N/m, Φ matriks mode, dan q vektor koordinat modal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika φ tak berdimensi dan massa modal m₁ = φᵀMφ = 4 kg, maka k₁ = 900 N/m memberi ω₁ = √(900/4) = 15 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka sensor 4 kg dengan φ tak berdimensi dan k₁ = 900 N/m memiliki m₁ = 4 kg serta ω₁ = √(900/4) = 15 rad/s. Latihan: tuliskan satuan untuk ΦᵀKΦ.</p>
  <h4>Batas Cakupan</h4><p>Satuan koordinat modal bergantung pada normalisasi bentuk mode, sehingga konvensi normalisasi harus selalu dinyatakan.</p>
  <h4>Keterkaitan</h4><p>Notasi seragam memudahkan pembentukan persamaan modal dan penafsiran hasil eksperimen getaran.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua koordinat modal selalu bermeter dapat menyebabkan kesalahan saat bentuk mode dinormalisasi terhadap massa.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>G. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada aktuator linier dengan gaya harmonik 10 N, persamaan modal skalar dapat dipakai setelah proyeksi gaya ke mode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan persamaan modal terpisah dengan menyatakan redaman, kekakuan, gaya modal, dan asumsi linearitas secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Untuk m₁ = 2 kg, c₁ = 4 N·s/m, k₁ = 200 N/m, dan Q₁ = 10 sin(5t) N, frekuensi alami ialah 10 rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan modal menyatakan keseimbangan dinamik setiap mode setelah transformasi koordinat dan proyeksi gaya eksitasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>m₁q̈₁ + c₁q̇₁ + k₁q₁ = Q₁(t); tanpa kopling, parameter tiap mode dapat dianalisis sebagai persamaan skalar.</p>
  <h4>Contoh &amp; latihan</h4><p>Aktuator memiliki m₁ = 2 kg, c₁ = 4 N·s/m, k₁ = 200 N/m, dan Q₁ = 10 sin(5t) N; persamaannya 2q̈₁ + 4q̇₁ + 200q₁ = 10 sin(5t), dengan ω₁ = 10 rad/s. Latihan: tentukan ζ₁.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan dengan redaman berlaku tepat bila redaman juga terdiagonalisasi dalam basis mode yang sama.</p>
  <h4>Keterkaitan</h4><p>Persamaan kerja ini meneruskan hasil eigen menjadi prediksi respons terhadap gaya yang diproyeksikan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan gaya fisik langsung sebagai Q₁ tanpa proyeksi pada bentuk mode menghasilkan amplitudo modal yang salah.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peredam getaran dinamis (dynamic vibration absorber) pada massa utama secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas 18 kg yang bergetar pada 25 Hz, absorber yang salah setel dapat memperbesar respons di sekitar resonansi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali kesalahan pemasangan dan penyetelan absorber sebelum menguji mesin berputar pada kecepatan operasinya.</p>
  <h4>Poin bahasan</h4><p>Periksa kekencangan baut, arah gerak absorber, serta frekuensi naturalnya sebelum mengubah massa atau kekakuan pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Absorber pasif memakai massa tambahan dan pegas untuk menekan respons massa utama pada frekuensi sasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi absorber ωₐ = √(kₐ/mₐ); penyetelan ideal tanpa redaman mensyaratkan ωₐ = ωₑ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas 18 kg, absorber 2 kg dengan kₐ = 49.348 N/m memiliki ωₐ = √(49.348/2) = 157,0 rad/s atau 25,0 Hz; bila mesin beroperasi 27 Hz, penyetelannya meleset. Latihan: hitung kₐ untuk 24 Hz.</p>
  <h4>Batas Cakupan</h4><p>Penyetelan ideal hanya meniadakan respons pada frekuensi sasaran dan tidak menjamin getaran rendah di seluruh rentang putaran.</p>
  <h4>Keterkaitan</h4><p>Kesalahan frekuensi absorber menggeser puncak respons sistem dua derajat kebebasan ke sisi frekuensi lain.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap absorber yang terpasang kuat otomatis tepat; ukur frekuensi kerja dan periksa kelonggaran sambungan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>B. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Untuk pompa 40 kg dengan eksitasi 30 Hz, massa absorber 4 kg memberi rasio massa μ = 0,10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan massa, kekakuan, dan pilihan redaman absorber berdasarkan frekuensi eksitasi serta batas ruang pemasangan.</p>
  <h4>Poin bahasan</h4><p>Pilih absorber tanpa redaman untuk penekanan sempit pada frekuensi tetap, atau absorber teredam untuk rentang operasi lebih lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa μ adalah perbandingan massa absorber terhadap massa utama dan memengaruhi kedalaman serta lebar respons.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio massa μ = mₐ/m; untuk setelan ωₐ = ωₑ, kekakuan absorber kₐ = mₐωₑ².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa 40 kg, pilih mₐ = 4 kg dan fₑ = 30 Hz; ωₑ = 2πfₑ = 188,5 rad/s, sehingga kₐ = 4 × 188,5² ≈ 142.128 N/m dan μ = 0,10. Latihan: tentukan kₐ untuk 28 Hz.</p>
  <h4>Batas Cakupan</h4><p>Desain ini mengasumsikan frekuensi eksitasi stabil; perubahan putaran dapat memindahkan mesin dari titik penekanan.</p>
  <h4>Keterkaitan</h4><p>Keputusan redaman dan rasio massa menentukan kompromi antara penekanan puncak respons dan lebar pita operasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih massa tambahan hanya dari ruang tersedia tanpa memeriksa beban struktur, langkah gerak, dan frekuensi eksitasi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>C. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor 12 kg yang beroperasi 20 Hz, tuliskan besaran dengan satuan agar setelan absorber dapat diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan notasi konsisten untuk massa, kekakuan, redaman, perpindahan, dan frekuensi dalam perhitungan absorber.</p>
  <h4>Poin bahasan</h4><p>Bedakan frekuensi sudut dalam rad/s dari frekuensi siklik dalam Hz dan nyatakan satuan setiap parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>m dan mₐ menyatakan massa utama dan absorber dalam kg, sedangkan k dan kₐ menyatakan kekakuan dalam N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = 2πf dalam rad/s; ζ = c/(2√(km)) tanpa satuan; x₁ dan x₂ bersatuan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor 12 kg pada 20 Hz, ω = 2π × 20 = 125,66 rad/s; bila mₐ = 1,2 kg dan kₐ = 18.950 N/m, maka ωₐ = √(18.950/1,2) = 125,7 rad/s. Latihan: nyatakan ω dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Satuan radian dianggap tak berdimensi, tetapi rad/s tetap dicantumkan agar tidak tertukar dengan Hz.</p>
  <h4>Keterkaitan</h4><p>Notasi bersatuan memastikan persamaan gerak dan matriks massa-kekakuan konsisten secara dimensional.</p>
  <h4>Kesalahan umum</h4><p>Hindari memasukkan frekuensi dalam Hz langsung ke persamaan yang memerlukan frekuensi sudut ω dalam rad/s.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>D. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Meja uji 25 kg menerima gaya harmonik 100 N pada 15 Hz dan dimodelkan dengan absorber bermassa 2,5 kg.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hubungkan gaya eksitasi dengan gerak dua massa melalui persamaan diferensial dan kondisi penekanan respons.</p>
  <h4>Poin bahasan</h4><p>Modelkan perpindahan relatif melalui pegas absorber dan gunakan kondisi tunak harmonik pada frekuensi eksitasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem dua derajat kebebasan memiliki koordinat x₁ untuk massa utama dan x₂ untuk massa absorber.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mẍ + Cẋ + Kx = F; untuk absorber tanpa redaman, kₐx₂ = mₐω²x₂ dan kondisi antiresonansi memerlukan ωₐ = ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji 25 kg beroperasi pada 15 Hz dengan absorber 2,5 kg; ω = 2π × 15 = 94,25 rad/s, sehingga kₐ = 2,5 × 94,25² ≈ 22.212 N/m untuk setelan ideal. Latihan: hitung rasio massanya.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ideal menganggap gerak linear, pegas tanpa massa, eksitasi harmonik, dan sambungan absorber tanpa kelonggaran.</p>
  <h4>Keterkaitan</h4><p>Bentuk matriks M, C, dan K memperluas persamaan satu massa menjadi model sistem absorber dua koordinat.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan redaman struktur atau gaya luar pada absorber ketika kondisi nyata menyimpang dari model ideal.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>E. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Rangka generator 50 kg bergetar pada 12 Hz; absorber 5 kg dirancang dengan langkah hitung yang dapat diperiksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hitung kekakuan absorber dari massa dan frekuensi sasaran, lalu verifikasi rasio massa dan satuannya.</p>
  <h4>Poin bahasan</h4><p>Ukur frekuensi eksitasi, ubah ke rad/s, pilih massa absorber, hitung kekakuan, kemudian evaluasi kelayakan pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur desain menghitung kₐ agar frekuensi natural absorber sama dengan frekuensi eksitasi yang hendak ditekan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₐ = 2πfₑ; kₐ = mₐωₐ²; μ = mₐ/m; pemeriksaan akhir memastikan kₐ dalam N/m dan μ tanpa satuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 50 kg memiliki fₑ = 12 Hz dan absorber mₐ = 5 kg; ωₐ = 2π × 12 = 75,40 rad/s, kₐ = 5 × 75,40² ≈ 28.426 N/m, serta μ = 5/50 = 0,10. Latihan: hitung kₐ untuk 14 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hasil hitung perlu divalidasi terhadap langkah gerak, tegangan pegas, ruang bebas, dan rentang variasi putaran.</p>
  <h4>Keterkaitan</h4><p>Nilai kₐ hasil prosedur menjadi masukan matriks kekakuan untuk analisis frekuensi natural sistem gabungan.</p>
  <h4>Kesalahan umum</h4><p>Jangan membulatkan frekuensi terlalu dini atau memakai massa total sebagai pengganti massa absorber saat menghitung kₐ.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penalaan peredam dinamis dan pengaruh massa peredam terhadap pita kerjanya secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Peredam dinamis menyerap respons mesin saat frekuensi eksitasi mendekati frekuensi alaminya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jelaskan hubungan massa, kekakuan, dan penalaan untuk kompresor 30 Hz dengan massa peredam 12 kg.</p>
  <h4>Poin bahasan</h4><p>Model dasar menganggap sistem utama dan peredam linear, redaman kecil, serta eksitasi harmonik tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa μ adalah massa peredam mₐ dibagi massa efektif mesin m yang bergetar pada mode sasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₐ = √(kₐ/mₐ); penalaan tepat terjadi saat ωₐ = ω dan kₐ = mₐω².</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor 30 Hz memakai mₐ = 12 kg; ω = 2π·30 = 188,50 rad/s dan kₐ = 12·188,50² ≈ 426.370 N/m. Latihan: hitung kₐ untuk mₐ = 10 kg pada 25 Hz.</p>
  <h4>Batas Cakupan</h4><p>Persamaan tidak mewakili kelonggaran, gesekan kering, atau perubahan frekuensi akibat temperatur dan beban.</p>
  <h4>Keterkaitan</h4><p>Nilai μ membantu memperkirakan seberapa lebar pita frekuensi yang dapat dikendalikan peredam.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan frekuensi putar mesin dengan frekuensi alami tanpa memeriksa harmonik eksitasi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>B. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Urutan hitung dimulai dari identifikasi mode sasaran, estimasi massa efektif, lalu penentuan rasio massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan prosedur penalaan untuk pompa 24 Hz bermassa efektif 80 kg dan peredam bermassa 4 kg.</p>
  <h4>Poin bahasan</h4><p>Verifikasi frekuensi hasil desain melalui uji respons setelah komponen terpasang pada struktur aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa efektif adalah massa modal yang berpartisipasi pada titik pemasangan peredam dan mode yang dituju.</p>
  <h4>Rumus &amp; prosedur</h4><p>μ = mₐ/m; kₐ = mₐω²; ω = 2πf.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa 24 Hz dengan mₐ = 4 kg memberi μ = 4/80 = 0,05; ω = 2π·24 = 150,80 rad/s dan kₐ = 4·150,80² ≈ 90.960 N/m. Latihan: hitung μ bila mₐ menjadi 6 kg.</p>
  <h4>Batas Cakupan</h4><p>Ketidakpastian massa modal dan frekuensi sasaran perlu dicatat sebelum nilai kekakuan ditetapkan.</p>
  <h4>Keterkaitan</h4><p>Hasil hitung menjadi masukan untuk memilih pegas, massa, dan redaman peredam yang tersedia.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa total pompa sebagai massa efektif dapat menghasilkan rasio massa dan kekakuan yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>C. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Grafik respons menunjukkan bahwa kenaikan rasio massa umumnya memperlebar daerah frekuensi yang teredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Baca kurva penalaan untuk kipas 18 Hz dengan massa efektif 50 kg dan rasio massa 0,08.</p>
  <h4>Poin bahasan</h4><p>Gunakan kurva sesuai asumsi redaman dan kondisi penyangga yang dinyatakan pada tabel atau grafik rujukan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pita kerja adalah rentang frekuensi tempat amplitudo respons memenuhi batas kinerja yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>μ = mₐ/m; rasio frekuensi r = ω/ωₙ; untuk pendekatan penalaan optimum, rₐ ≈ 1/(1 + μ).</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas 18 Hz dengan μ = 0,08 memberi rₐ ≈ 1/1,08 = 0,926 dan fₐ ≈ 0,926·18 = 16,67 Hz. Latihan: tentukan fₐ untuk μ = 0,10 pada kipas 20 Hz.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan kurva standar tidak menggantikan pengukuran bila struktur memiliki beberapa mode berdekatan.</p>
  <h4>Keterkaitan</h4><p>Lebar pita dari grafik membantu menilai apakah perubahan kecepatan operasi masih tercakup.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca kurva tanpa mencocokkan definisi rasio frekuensi dan rasio redaman pada sumbu.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>D. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Kriteria aman mencakup batas langkah relatif, tegangan pegas, dan beban pada titik pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Evaluasi penyangga generator 15 Hz dengan massa peredam 9 kg dan langkah puncak terukur 8 mm.</p>
  <h4>Poin bahasan</h4><p>Sediakan margin terhadap amplitudo maksimum, kelelahan material, dan variasi frekuensi operasi yang terduga.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio kapasitas komponen terhadap beban kerja yang dihitung pada kondisi desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = kapasitas/beban kerja; gaya pegas puncak Fₐ = kₐxₐ.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator 15 Hz memakai mₐ = 9 kg, sehingga kₐ = 9·(2π·15)² ≈ 79.931 N/m; pada xₐ = 8 mm, Fₐ ≈ 639 N. Latihan: hitung gaya untuk langkah 6 mm.</p>
  <h4>Batas Cakupan</h4><p>Batas aman harus mengikuti kapasitas komponen, rentang temperatur, dan aturan keselamatan fasilitas.</p>
  <h4>Keterkaitan</h4><p>Langkah maksimum yang aman membatasi respons yang dapat ditoleransi dalam pita kerja peredam.</p>
  <h4>Kesalahan umum</h4><p>Menilai keamanan hanya dari amplitudo mesin tanpa memeriksa gaya dan tegangan pada peredam berisiko.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>E. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kegagalan umum meliputi retak pegas, benturan massa, longgar pada sambungan, dan pergeseran penalaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Identifikasi risiko pada ayakan industri 12 Hz dengan massa peredam 6 kg dan celah gerak 10 mm.</p>
  <h4>Poin bahasan</h4><p>Periksa kondisi sambungan, jejak benturan, perubahan bunyi, dan pergeseran frekuensi alami secara berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Benturan terjadi saat perpindahan relatif massa peredam melampaui celah bebas yang tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₐ = √(kₐ/mₐ); x_rel,maks harus tetap di bawah celah mekanis yang disediakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ayakan 12 Hz dengan mₐ = 6 kg memerlukan kₐ = 6·(2π·12)² ≈ 34.108 N/m; jika x_rel = 11 mm melampaui celah 10 mm, benturan mungkin terjadi. Latihan: nilai celah 14 mm.</p>
  <h4>Batas Cakupan</h4><p>Inspeksi visual saja tidak mendeteksi seluruh kerusakan lelah atau retak internal pada pegas.</p>
  <h4>Keterkaitan</h4><p>Pergeseran kekakuan akibat kerusakan mengubah penalaan dan dapat mempersempit pita kerja efektif.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan stop mekanis dan kelonggaran baut dapat memicu benturan serta beban kejut berulang.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>F. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan katalog mencocokkan kekakuan, kapasitas beban, langkah, redaman, dan dimensi pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih komponen untuk motor 20 Hz dengan massa peredam 5 kg dan kekakuan sasaran sekitar 79.000 N/m.</p>
  <h4>Poin bahasan</h4><p>Bandingkan toleransi kekakuan dan batas langkah katalog dengan hasil hitung serta kondisi operasi aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan nominal katalog adalah nilai rujukan yang dapat berubah akibat toleransi produksi dan pemasangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>kₐ = mₐ(2πf)²; galat penalaan = |fₐ − f|/f.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 20 Hz dan mₐ = 5 kg memerlukan kₐ = 5·(2π·20)² ≈ 78.957 N/m; katalog 80.000 N/m memberi fₐ ≈ 20,13 Hz. Latihan: hitung galat penalaannya.</p>
  <h4>Batas Cakupan</h4><p>Pastikan katalog menyatakan kapasitas dinamis dan bukan hanya beban statis maksimum komponen.</p>
  <h4>Keterkaitan</h4><p>Komponen terpilih harus mempertahankan pita kerja saat beban mesin dan temperatur berubah.</p>
  <h4>Kesalahan umum</h4><p>Memilih pegas hanya berdasarkan dimensi luar tanpa mengecek kekakuan dinamis dapat menggagalkan penalaan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pendekatan dunkerley dan rayleigh untuk frekuensi terendah tingkat pengantar secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rotor pompa 18 kg dengan kekakuan bantalan 72 kN/m, batas frekuensi harus mempertimbangkan ketidakpastian model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas aman frekuensi operasi dengan membandingkan estimasi Dunkerley dan Rayleigh.</p>
  <h4>Poin bahasan</h4><p>Gunakan margin terhadap eksitasi operasi, lalu verifikasi bahwa frekuensi alami terendah tidak memasuki daerah resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan frekuensi menyatakan rasio frekuensi alami terendah terhadap frekuensi eksitasi yang relevan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_D⁻² ≈ Σ(1/ωᵢᵢ²) dan ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rotor pompa, ω₁₁ = 20 rad/s dan ω₂₂ = 30 rad/s memberi ω_D = 1/√(1/400 + 1/900) ≈ 16,64 rad/s; bila eksitasi 12 rad/s, rasionya 1,39. Latihan: nilai margin bila eksitasi naik menjadi 14 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Dunkerley memberi perkiraan bawah untuk frekuensi terendah, sedangkan Rayleigh bergantung pada bentuk mode coba yang dipilih.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini menghubungkan perhitungan frekuensi dengan pemilihan putaran operasi dan penghindaran resonansi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menetapkan faktor keamanan hanya dari frekuensi Rayleigh tanpa meninjau ketidakpastian massa dan kekakuan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka kipas 24 kg dengan dua penyangga 40 kN/m, mode lentur dapat mendekati harmonik putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mode gagal akibat resonansi yang dapat memperbesar getaran dan mempercepat kerusakan struktur.</p>
  <h4>Poin bahasan</h4><p>Periksa bentuk defleksi dominan serta lokasi massa dan kekakuan yang memengaruhi frekuensi dasar rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal dinamis terjadi saat eksitasi berulang berdekatan dengan frekuensi alami dan respons getaran meningkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²), dengan xᵢ sebagai amplitudo bentuk mode coba.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka kipas, ambil k₁ = k₂ = 40.000 N/m, x₁ = 1, x₂ = 0,5, m₁ = 24 kg dan m₂ = 8 kg; ω_R = √(50.000/26) ≈ 43,85 rad/s. Latihan: tentukan apakah 7 Hz berdekatan dengan mode ini.</p>
  <h4>Batas Cakupan</h4><p>Rasio Rayleigh tidak menggambarkan amplitudo respons paksa tanpa data redaman dan spektrum gaya eksitasi.</p>
  <h4>Keterkaitan</h4><p>Hasil estimasi frekuensi dipakai untuk menilai risiko resonansi, kelelahan, kelonggaran sambungan, dan kebisingan.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan massa motor atau kekakuan dudukan dapat menggeser mode gagal dari perkiraan awal.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Unit kompresor 32 kg memerlukan dudukan katalog dengan kekakuan terukur 95 kN/m pada tiap tumpuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih komponen katalog yang menjaga estimasi frekuensi alami terendah dari rentang eksitasi mesin.</p>
  <h4>Poin bahasan</h4><p>Gunakan kekakuan dinamis katalog pada beban kerja, bukan nilai statis yang diuji pada kondisi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan komponen adalah rasio gaya terhadap defleksi pada arah dan kondisi pembebanan yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk komponen paralel, k_eq = Σkᵢ; untuk dua kontribusi mode, 1/ω_D² ≈ Σ(1/ωᵢᵢ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor 32 kg pada dua dudukan identik 95.000 N/m, k_eq = 190.000 N/m dan ωₙ = √(190.000/32) ≈ 77,06 rad/s, atau 12,27 Hz. Latihan: bandingkan dengan eksitasi 10 Hz.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog berlaku hanya dalam batas beban, suhu, arah pemasangan, dan rentang frekuensi yang ditentukan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Pemilihan dudukan mengubah matriks kekakuan sistem dan karena itu memengaruhi frekuensi serta isolasi getaran.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kekakuan katalog satu dudukan dengan kekakuan total semua dudukan tanpa konfigurasi yang benar.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Meja uji 15 kg dengan pegas 24 kN/m dapat diperiksa memakai model satu derajat kebebasan dan estimasi Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi hasil hitungan tangan dengan pemeriksaan satuan, batas pendekatan, dan perhitungan independen.</p>
  <h4>Poin bahasan</h4><p>Bandingkan hasil Rayleigh dengan perkiraan Dunkerley serta frekuensi dari model sederhana yang sesuai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perbandingan hasil melalui pendekatan berbeda untuk menemukan kesalahan hitung atau asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model ekuivalen, ωₙ = √(k_eq/m_eq); secara MDOF, det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji bermassa 15 kg pada pegas ekuivalen 24.000 N/m memberi ωₙ = √(24.000/15) = 40 rad/s dan fₙ = 40/(2π) ≈ 6,37 Hz. Latihan: periksa hasil bila massa naik 20 persen.</p>
  <h4>Batas Cakupan</h4><p>Kesepakatan dua pendekatan tidak membuktikan bahwa model benar bila kondisi batas atau massa komponen diabaikan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang menjembatani estimasi pengantar dengan penyelesaian eigenvalue sistem MDOF.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah mencampur rad/s dengan Hz atau membandingkan frekuensi tanpa konversi satuan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
  <details>
  <summary><h3>E. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pengaduk 21 kg dengan kekakuan rangka 58 kN/m, kelonggaran baut mengubah kondisi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan pengukuran dan pemodelan saat memperkirakan frekuensi terendah di lingkungan bengkel.</p>
  <h4>Poin bahasan</h4><p>Catat massa aksesori, kondisi baut, arah pengukuran, dan lokasi defleksi sebelum menerapkan Rayleigh.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan prosedur atau asumsi yang membuat hasil hitung tidak mewakili mesin nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²); konsistensi satuan menghasilkan ω_R dalam rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengaduk 21 kg pada kekakuan 58.000 N/m memiliki ωₙ = √(58.000/21) ≈ 52,56 rad/s atau 8,37 Hz; memakai massa 18 kg tanpa aksesori akan memberi 9,03 Hz. Latihan: hitung galat relatif frekuensi.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran lapangan yang bising atau dilakukan saat mesin beroperasi tidak selalu mengisolasi mode alami yang dicari.</p>
  <h4>Keterkaitan</h4><p>Catatan kondisi bengkel diperlukan agar perbandingan antara estimasi analitis dan pengukuran tetap bermakna.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan massa kabel, pelindung, atau perkakas yang terpasang saat pengukuran berlangsung.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>F. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Konveyor 42 kg memakai penyangga terpilih 110 kN/m, sehingga keputusan akhir perlu menimbang eksitasi dan margin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan konfigurasi akhir berdasarkan frekuensi terendah, kebutuhan operasi, dan keterbatasan komponen.</p>
  <h4>Poin bahasan</h4><p>Dokumentasikan alasan teknis pemilihan kekakuan, massa, serta perubahan desain yang menjauhkan sistem dari resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi yang memenuhi batas operasi dan dapat diverifikasi secara teknis.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k_eq/m_eq); faktor pemisahan frekuensi dapat dinilai sebagai ωₙ/ω_exc.</p>
  <h4>Contoh &amp; latihan</h4><p>Konveyor 42 kg dengan k_eq = 110.000 N/m memberi ωₙ = √(110.000/42) ≈ 51,19 rad/s atau 8,15 Hz; terhadap eksitasi 6 Hz, rasio frekuensi 1,36. Latihan: nilai perubahan rasio bila putaran naik 10 persen.</p>
  <h4>Batas Cakupan</h4><p>Keputusan dari pendekatan pengantar perlu ditinjau ulang bila konfigurasi, beban muatan, atau putaran operasi berubah.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain menggabungkan estimasi Dunkerley, bentuk Rayleigh, batas komponen, dan kebutuhan pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih komponen hanya karena frekuensi hitung meningkat tanpa memeriksa beban dan kekuatan dudukan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
  <details>
  <summary><h3>G. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin pemotong 12 kg dengan pegas 30 kN/m, notasi konsisten mencegah salah tafsir hasil frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan simbol dan satuan yang diperlukan untuk membaca persamaan Dunkerley serta Rayleigh secara benar.</p>
  <h4>Poin bahasan</h4><p>Bedakan ω dalam rad/s dari f dalam Hz, serta massa m dalam kg dari kekakuan k dalam N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>ω adalah frekuensi sudut, f adalah frekuensi siklik, m adalah massa, k adalah kekakuan, dan x adalah amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = 2πf; ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²); 1/ω₁² ≈ Σ(1/ωᵢᵢ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pemotong bermassa 12 kg dan kekakuan 30.000 N/m memberi ωₙ = √(30.000/12) = 50 rad/s; fₙ = 50/(2π) ≈ 7,96 Hz. Latihan: tulis satuan ωₙ dan fₙ secara terpisah.</p>
  <h4>Batas Cakupan</h4><p>Rumus tersebut mengasumsikan parameter konsisten dan tidak mencakup pengaruh redaman terhadap frekuensi teredam.</p>
  <h4>Keterkaitan</h4><p>Notasi yang seragam mendukung penyusunan matriks massa dan kekakuan serta interpretasi hasil eigenvalue.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan nilai f dalam Hz ke persamaan yang mensyaratkan ω dalam rad/s tanpa konversi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem rantai massa pegas tiga derajat kebebasan sebagai perluasan model secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan silang memastikan matriks rakitan dan hasil frekuensi alami sesuai dengan model fisik rantai tiga massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Periksa determinan karakteristik dan hasil hitungan tangan untuk rantai tiga massa identik dengan pegas seragam.</p>
  <h4>Poin bahasan</h4><p>Untuk tiga massa identik dan empat pegas identik, frekuensi alami pertama mengikuti nilai eigen terkecil matriks kekakuan ternormalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Determinannya adalah det(K − ω²M), dengan akar positif ω menyatakan frekuensi alami sudut sistem tak teredam.</p>
  <h4>Rumus &amp; prosedur</h4><p>K = k[[2,−1,0],[−1,2,−1],[0,−1,2]], M = mI, dan ω₁² = (2 − √2)k/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Rantai meja uji memakai m = 2 kg dan empat pegas k = 800 N/m; ω₁ = √[(2 − √2)800/2] = 15,31 rad/s. Latihan: hitung ω₂ dan ω₃ dari nilai eigen 2 dan 2 + √2.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini berlaku untuk pegas linear identik, massa titik identik, tumpuan kaku, dan redaman yang diabaikan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan determinan melengkapi hitungan tangan matriks massa dan kekakuan sebelum model dipakai untuk keputusan desain.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan pegas ujung yang terhubung ke tumpuan karena tindakan itu mengubah elemen diagonal matriks kekakuan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan perakitan model di bengkel sering berawal dari arah koordinat yang tidak konsisten pada tiga massa berantai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali dampak salah tanda pada suku kopling saat menyusun matriks sistem meja uji dengan tiga massa.</p>
  <h4>Poin bahasan</h4><p>Pegas antara dua massa memberi kontribusi positif pada kedua diagonal dan negatif pada dua elemen kopling simetris.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien kopling adalah elemen luar diagonal yang menghubungkan perpindahan dua koordinat melalui satu pegas bersama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pegas k₂ di antara massa 2 dan 3, K₂₂ bertambah k₂, K₃₃ bertambah k₂, dan K₂₃ = K₃₂ = −k₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja uji, k₁ = 500 N/m menghubungkan massa 1 dan 2; kontribusinya pada blok lokal ialah 500[[1,−1],[−1,1]] N/m. Latihan: rakit kontribusi pegas k₂ = 700 N/m.</p>
  <h4>Batas Cakupan</h4><p>Pola tanda ini mengasumsikan koordinat semua massa positif searah dan pegas bekerja aksial tanpa celah.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan tanda matriks perlu dilakukan sebelum menghitung frekuensi atau membandingkan hasil simulasi dengan uji bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menulis elemen kopling positif dapat menghasilkan kekakuan yang keliru dan mode getar yang tidak mewakili susunan fisik.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan desain akhir pada dudukan kompresor mempertimbangkan frekuensi alami terendah terhadap rentang putaran operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan hasil model tiga derajat kebebasan untuk menetapkan kebutuhan kekakuan pegas dudukan kompresor.</p>
  <h4>Poin bahasan</h4><p>Frekuensi alami rendah yang berdekatan dengan frekuensi eksitasi dapat memperbesar respons dan perlu dihindari melalui perubahan desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi membandingkan frekuensi eksitasi mesin dengan frekuensi alami mode yang sedang dievaluasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio frekuensi r = Ω/ω₁; keputusan desain mempertimbangkan jarak r dari resonansi serta batas respons yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan kompresor bermassa 3 kg memakai empat pegas 900 N/m; ω₁ = √[(2 − √2)900/3] = 13,26 rad/s. Latihan: bandingkan dengan eksitasi 10 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan frekuensi saja belum menetapkan kelayakan karena amplitudo juga dipengaruhi redaman dan besar gaya eksitasi.</p>
  <h4>Keterkaitan</h4><p>Model matriks menyediakan frekuensi alami awal untuk menyaring pilihan dudukan sebelum validasi melalui pengukuran getaran.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih kekakuan hanya demi menaikkan frekuensi tanpa memeriksa beban statis, langkah pegas, dan batas respons.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi yang konsisten membantu teknisi membaca parameter massa, kekakuan, dan koordinat pada model rantai tiga massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan simbol dan satuan SI untuk model meja isolator dengan tiga massa dan pegas seragam.</p>
  <h4>Poin bahasan</h4><p>Massa dinyatakan dalam kilogram, kekakuan dalam newton per meter, dan frekuensi sudut dalam radian per detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor x memuat perpindahan x₁, x₂, dan x₃ relatif terhadap posisi setimbang dalam arah koordinat yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan gerak memakai Mẍ + Kx = 0; satuan tiap komponen gaya adalah N karena kg·m/s² = N.</p>
  <h4>Contoh &amp; latihan</h4><p>Isolator meja ukur memakai m = 2,5 kg per massa dan k = 500 N/m; K₁₁ = 1.000 N/m dan M₂₂ = 2,5 kg. Latihan: tulis satuan ω₁ dalam rad/s.</p>
  <h4>Batas Cakupan</h4><p>Satuan konsisten SI diperlukan; jangan mencampur kilogram dengan berat dalam newton sebagai nilai massa.</p>
  <h4>Keterkaitan</h4><p>Notasi dan satuan yang seragam mengurangi kesalahan saat matriks model dipindahkan ke perangkat lunak analisis.</p>
  <h4>Kesalahan umum</h4><p>Menamai kekakuan dengan satuan N atau massa dengan satuan N dapat membuat dimensi persamaan gerak tidak seimbang.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>E. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kerja merangkum model tiga massa pada dudukan motor dengan asumsi linier dan gerak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan persamaan matriks untuk memperkirakan frekuensi melalui bentuk mode uji pada dudukan motor.</p>
  <h4>Poin bahasan</h4><p>Pendekatan Rayleigh memberi estimasi frekuensi melalui perbandingan energi kekakuan terhadap energi massa untuk bentuk mode yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor mode uji φ menyatakan rasio perpindahan relatif antarmassa, bukan amplitudo absolut respons.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (φᵀKφ)/(φᵀMφ) = (Σkᵢxᵢ²)/(Σmᵢxᵢ²) untuk koordinat energi yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan motor memakai m = 2,4 kg dan pegas seragam k = 720 N/m; untuk φ = [1,2,1], ω_R² = 720·4/(2,4·6) = 200 s⁻², jadi ω_R = 14,14 rad/s. Latihan: uji φ = [1,1,1].</p>
  <h4>Batas Cakupan</h4><p>Estimasi Rayleigh bergantung pada mutu bentuk mode uji dan tidak menggantikan penyelesaian nilai eigen untuk seluruh mode.</p>
  <h4>Keterkaitan</h4><p>Persamaan kerja menghubungkan matriks massa-kekakuan dengan pemeriksaan awal respons model sebelum pengujian fisik.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai bentuk mode sembarang sebagai hasil eksak karena pendekatan Rayleigh hanya mengestimasi frekuensi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kopling kekakuan melalui poros dan kopling antar dua rotor sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Poros baja pada penggerak kompresor menghubungkan dua rotor dan meneruskan momen puntir melalui kekakuan torsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali G sebagai modulus geser, J sebagai momen inersia polar, L sebagai panjang poros, dan kₛ sebagai kekakuan torsional.</p>
  <h4>Poin bahasan</h4><p>Untuk poros pejal atau berongga elastis, kₛ dinyatakan dalam N·m/rad dan bergantung pada geometri serta material.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsional adalah rasio momen puntir terhadap beda sudut rotasi antara kedua ujung poros.</p>
  <h4>Rumus &amp; prosedur</h4><p>kₛ = GJ/L, dengan G dalam Pa, J dalam m⁴, L dalam m, dan kₛ dalam N·m/rad.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros kompresor memiliki G = 80 GPa, J = 2 × 10⁻⁵ m⁴, dan L = 1,6 m; kₛ = GJ/L = 1.000.000 N·m/rad. Latihan: hitung kₛ jika panjang poros menjadi 2 m.</p>
  <h4>Batas Cakupan</h4><p>Model menganggap poros seragam, isotropik, elastis linier, dan sudut puntir cukup kecil selama operasi.</p>
  <h4>Keterkaitan</h4><p>Nilai kₛ menjadi elemen diagonal dan luar diagonal pada matriks kekakuan sistem rotor terkopel.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai momen inersia massa dalam kg·m² sebagai pengganti momen inersia polar luas dalam m⁴.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pompa sentrifugal dengan dua rotor memakai poros elastis yang menghasilkan momen pemulih saat sudut rotor berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hubungkan momen pada tiap rotor dengan simpangan sudut relatif dan kekakuan poros penghubung.</p>
  <h4>Poin bahasan</h4><p>Momen kopling bekerja berlawanan arah pada kedua rotor, sehingga jumlah momen internal sistem tetap seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sudut θ₁ dan θ₂, momen kopling sebanding dengan beda sudut, bukan sudut absolut salah satu rotor.</p>
  <h4>Rumus &amp; prosedur</h4><p>T₁ = −kₛ(θ₁ − θ₂) dan T₂ = −kₛ(θ₂ − θ₁), dengan tanda mengikuti konvensi momen pemulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa, kₛ = 2.400 N·m/rad, θ₁ = 0,02 rad, dan θ₂ = −0,01 rad; T₁ = −72 N·m serta T₂ = 72 N·m. Latihan: tentukan kedua momen saat θ₂ = 0,005 rad.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengabaikan redaman, kelonggaran sambungan, gesekan bantalan, dan variasi kekakuan terhadap frekuensi.</p>
  <h4>Keterkaitan</h4><p>Penyusunan momen kopling menghasilkan suku kₛ pada diagonal dan −kₛ pada luar diagonal matriks kekakuan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda momen yang sama pada kedua rotor melanggar sifat aksi dan reaksi kopling internal.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Unit turbin kecil dengan dua rotor dianalisis melalui matriks inersia dan kekakuan sebelum frekuensi alaminya ditentukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Susun model dua rotor, bentuk persamaan karakteristik, lalu hitung frekuensi alami dan bentuk modenya.</p>
  <h4>Poin bahasan</h4><p>Tetapkan arah positif sudut, masukkan inersia rotor, lalu rakit kontribusi poros pada matriks kekakuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami diperoleh dari nilai eigen sistem tak teredam ketika gerak bebas memiliki solusi harmonik.</p>
  <h4>Rumus &amp; prosedur</h4><p>det(K − ω²M) = 0; untuk dua rotor, M = diag(I₁,I₂) dan K = kₛ[[1,−1],[−1,1]].</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin memiliki I₁ = 0,4 kg·m², I₂ = 0,6 kg·m², dan kₛ = 900 N·m/rad; ω² = 0 atau 900(1/0,4 + 1/0,6) = 3.750 rad²/s², maka ω = 61,24 rad/s. Latihan: cari frekuensi dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Akar ω = 0 mewakili rotasi benda tegar dan bukan mode puntir relatif yang meregangkan poros.</p>
  <h4>Keterkaitan</h4><p>Mode puntir relatif yang dihitung menjadi masukan untuk pemeriksaan resonansi terhadap orde putaran turbin.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghapus akar nol tanpa menjelaskan bahwa mode tersebut berasal dari ketiadaan kekakuan terhadap rotasi bersama.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>D. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Rotor kipas dan motor dimodelkan dengan koordinat sudut ternormalisasi untuk membaca kontribusi energi pada mode terpilih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan tabel parameter dan grafik bentuk mode untuk memperkirakan frekuensi serta mengenali gerak relatif rotor.</p>
  <h4>Poin bahasan</h4><p>Periksa satuan inersia dan kekakuan pada tabel sebelum membandingkan frekuensi hasil grafik dengan hasil matriks.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi Rayleigh membagi energi regangan maksimum dengan energi kinetik maksimum untuk bentuk mode uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (xᵀKx)/(xᵀMx); untuk elemen kopling, energi kekakuan memuat kₛ(x₁ − x₂)².</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik mode kipas memberi x₁ = 1 dan x₂ = −1, dengan I₁ = 2, I₂ = 3 kg·m² serta kₛ = 600 N·m/rad; ω_R = √(2.400/5) = 21,91 rad/s. Latihan: ubah hasil ke Hz.</p>
  <h4>Batas Cakupan</h4><p>Estimasi Rayleigh bergantung pada mutu bentuk mode uji dan tidak menggantikan penyelesaian eigen yang lengkap.</p>
  <h4>Keterkaitan</h4><p>Grafik mode memperlihatkan apakah rotor bergerak sefase atau berlawanan fase akibat kopling poros.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca amplitudo grafik sebagai sudut absolut tanpa memeriksa skala dan normalisasi mode.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>E. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Poros penghubung rotor generator diperiksa terhadap tegangan geser maksimum akibat momen operasi dan transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bandingkan tegangan puntir dengan tegangan izin dan tentukan faktor keamanan untuk kondisi pembebanan yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Gunakan diameter minimum aktual, momen maksimum yang kredibel, serta sifat material pada temperatur operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio tegangan izin terhadap tegangan kerja yang dihitung untuk kondisi desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk poros pejal, τ = 16T/(πd³) dan n = τ_izin/τ; verifikasi juga batas lelah serta konsentrasi tegangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros generator menerima T = 120 N·m dengan d = 0,02 m dan τ_izin = 150 MPa; τ = 76,4 MPa sehingga n = 150/76,4 = 1,96. Latihan: hitung n jika T naik menjadi 150 N·m.</p>
  <h4>Batas Cakupan</h4><p>Nilai faktor keamanan harus mengikuti standar desain, spektrum beban, mutu material, dan konsekuensi kegagalan.</p>
  <h4>Keterkaitan</h4><p>Perubahan diameter mengubah kekakuan poros sekaligus kapasitas torsional, sehingga kedua pemeriksaan perlu dilakukan bersama.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan faktor keamanan terhadap luluh dengan faktor keamanan terhadap kelelahan torsional.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>F. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian rotor motor dan blower berisiko mengalami resonansi torsional ketika frekuensi eksitasi mendekati mode relatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali resonansi, retak lelah, kelonggaran sambungan, dan kerusakan poros sebagai mode gagal sistem terkopel.</p>
  <h4>Poin bahasan</h4><p>Pantau spektrum getaran dan perubahan fase rotor untuk mendeteksi penguatan respons sebelum kerusakan berkembang.</p>
  <h4>Definisi &amp; notasi</h4><p>Resonansi torsional terjadi saat frekuensi eksitasi mendekati frekuensi alami mode puntir sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua rotor, ω_rel = √[kₛ(1/I₁ + 1/I₂)]; rasio frekuensi membantu menilai kedekatan eksitasi terhadap mode.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor dan blower memiliki I₁ = 0,08 kg·m², I₂ = 0,12 kg·m², serta kₛ = 480 N·m/rad; ω_rel = √[480(12,5 + 8,33)] = 100 rad/s atau 15,92 Hz. Latihan: periksa eksitasi 16 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan frekuensi sederhana belum mencakup redaman, nonlinieritas sambungan, perubahan beban, atau transien start.</p>
  <h4>Keterkaitan</h4><p>Analisis kegagalan melengkapi pemeriksaan kekakuan dan tegangan agar desain rotor aman sepanjang rentang operasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan harmonik torsi dan frekuensi lintas saat menyusun rentang operasi yang diizinkan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan membuang kopling antar derajat kebebasan dalam pemodelan mesin secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka dua massa kompresor, membaca frekuensi diagonal saja mengabaikan pengaruh kekakuan silang terhadap bentuk mode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan tabel frekuensi alami untuk membandingkan prediksi model terkopel dan model yang mengabaikan kopling.</p>
  <h4>Poin bahasan</h4><p>Untuk matriks K = [[6, −2], [−2, 6]] kN/m dan M = I ton, kopling menghasilkan dua frekuensi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Kopling dinamis terjadi saat elemen luar diagonal matriks massa atau kekakuan menghubungkan koordinat berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi diperoleh dari det(K − ω²M) = 0, sedangkan bentuk mode memenuhi (K − ω²M)φ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor, det(K − ω²M) = (6 − ω²)² − 4 = 0 memberi ω² = 4 dan 8, jadi ω = 2 dan 2,828 rad/s; model diagonal memberi 2,449 rad/s untuk keduanya. Latihan: hitung galat frekuensi mode pertama.</p>
  <h4>Batas Cakupan</h4><p>Grafik hasil reduksi diagonal tidak layak dipakai bila selisih prediksi melampaui toleransi desain 5 persen.</p>
  <h4>Keterkaitan</h4><p>Perbedaan frekuensi harus ditelusuri ke bentuk mode sebelum respons getaran mesin dinilai.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menganggap puncak grafik yang berdekatan sebagai bukti bahwa kopling dapat diabaikan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan pompa 2,5 ton, kekakuan silang dapat mengubah cadangan frekuensi terhadap putaran operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan batas kopling yang dapat diterima dengan rasio tak berdimensi dan margin desain yang terukur.</p>
  <h4>Poin bahasan</h4><p>Untuk kekakuan diagonal 100 dan 64 MN/m serta kekakuan silang 3 MN/m, indikator kopling bernilai 0,0375.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kopling ε adalah besar kekakuan silang dibagi akar hasil kali dua kekakuan diagonal.</p>
  <h4>Rumus &amp; prosedur</h4><p>ε = |k₁₂|/√(k₁₁k₂₂); faktor keamanan frekuensi dapat dinyatakan sebagai |ωₙ − ωₒₚ|/ωₒₚ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan pompa, ε = 3/√(100 × 64) = 3/80 = 0,0375; terhadap batas proyek 0,05, margin indikatornya 0,0125. Latihan: tentukan ε bila k₁₂ naik menjadi 4 MN/m.</p>
  <h4>Batas Cakupan</h4><p>Batas ε = 0,05 di sini adalah kriteria proyek, bukan ambang universal untuk semua mesin.</p>
  <h4>Keterkaitan</h4><p>Nilai ε kecil tetap perlu diperiksa terhadap kedekatan frekuensi alami dengan frekuensi operasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu faktor keamanan tanpa memeriksa ketidakpastian kekakuan sambungan dapat memberi margin semu.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka kipas industri, kopling lentur dapat memicu resonansi lokal meski tiap komponen lolos pemeriksaan statik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali mode gagal yang timbul ketika mode lentur rangka dan gerak mesin dipisahkan secara keliru.</p>
  <h4>Poin bahasan</h4><p>Model dua koordinat dengan kekakuan diagonal 10 MN/m, kopling 3 MN/m, dan massa 1 ton memiliki eigenvalue 7.000 dan 13.000 s⁻².</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal dinamis ialah respons berlebih akibat resonansi, amplifikasi, atau gerak relatif yang tidak tertangani.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk massa satuan, ω² є {k − k₁₂, k + k₁₂} pada matriks simetris dengan diagonal k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas, K = [[10, −3], [−3, 10]] MN/m dan M = I ton (1.000 kg) memberi det(K − λM) = (10.000 − λ)² − 9.000.000 = 0, sehingga λ = 7.000 dan 13.000 s⁻². Latihan: hitung frekuensi alami dari kedua eigenvalue.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan mode wajib mencakup rentang putaran, beban, dan kondisi tumpuan yang mungkin terjadi.</p>
  <h4>Keterkaitan</h4><p>Bentuk mode membantu menentukan apakah sambungan, bantalan, atau rangka mengalami gerak relatif berbahaya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lolos uji kekuatan statik berarti aman dari resonansi merupakan kekeliruan desain.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pendingin 1,2 ton, pemilihan isolator dari kekakuan vertikal saja dapat mengabaikan kekakuan lateral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan data katalog komponen pada matriks model tanpa menghapus kopling yang relevan.</p>
  <h4>Poin bahasan</h4><p>Isolator berkekakuan 18 kN/m dengan massa efektif 1,2 ton memberi frekuensi tak terkopel 3,873 rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan katalog adalah nilai komponen pada arah dan kondisi pemasangan yang dinyatakan pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₐ = √(kₐ/mₐ); rasio massa μ = mₐ/m hanya bermakna bila definisi massa acuan konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk isolator pendingin, ωₐ = √(18.000/1.200) = √15 = 3,873 rad/s; angka ini hanya prediksi arah vertikal sebelum kekakuan silang dimasukkan. Latihan: hitung frekuensi bila massa efektif menjadi 1.500 kg.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog perlu dicocokkan dengan beban kerja, arah pemasangan, suhu, dan toleransi produksi.</p>
  <h4>Keterkaitan</h4><p>Data komponen memasok elemen matriks, sedangkan model sistem menentukan frekuensi dan mode gabungan.</p>
  <h4>Kesalahan umum</h4><p>Memakai kekakuan nominal tanpa memeriksa arah ukur dan kondisi beban dapat menggeser prediksi resonansi.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji motor 800 kg, hitungan Rayleigh dapat mengungkap hasil model yang tidak konsisten secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bandingkan frekuensi model numerik dengan estimasi tangan berbasis energi untuk menemukan kesalahan kopling.</p>
  <h4>Poin bahasan</h4><p>Untuk kekakuan 2 dan 3 MN/m serta perpindahan uji 1 dan 0,5 m, Rayleigh memberi ω² = 2.750 s⁻².</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan Rayleigh memperkirakan frekuensi menggunakan energi potensial dan kinetik untuk bentuk uji tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²), dengan massa dan koordinat yang konsisten satuannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja motor, ω_R² = (2.000.000 × 1² + 3.000.000 × 0,5²)/(800 × 1² + 800 × 0,5²) = 2.750.000/1.000 = 2.750 s⁻². Latihan: hitung ω_R dari hasil tersebut.</p>
  <h4>Batas Cakupan</h4><p>Estimasi Rayleigh merupakan pemeriksaan pendekatan dan tidak menggantikan penyelesaian eigen untuk model terkopel.</p>
  <h4>Keterkaitan</h4><p>Selisih besar dengan solusi numerik mengarahkan pemeriksaan ulang matriks massa, kekakuan, dan bentuk uji.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan kilogram dengan ton tanpa konversi membuat frekuensi hasil hitungan tangan keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan gearbox 600 kg, baut yang dikencangkan tidak merata dapat mengubah kekakuan silang rakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Hubungkan kondisi pemasangan bengkel dengan perubahan parameter matriks yang dipakai dalam analisis.</p>
  <h4>Poin bahasan</h4><p>Untuk matriks kekakuan [[40, −8], [−8, 25]] kN/m, defleksi akibat gaya [1, 0] kN memiliki komponen silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan ialah ketidaksesuaian antara asumsi batas model dan kondisi rakitan mesin sebenarnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gaya statik, x = K⁻¹F; elemen luar diagonal K memengaruhi respons koordinat lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gearbox, det K = 40 × 25 − 8² = 936; untuk F = [1, 0] kN, x₁ = 25/936 = 0,0267 m dan x₂ = 8/936 = 0,00855 m. Latihan: hitung respons bila gaya diberikan pada koordinat kedua.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran bengkel perlu dilakukan pada kondisi tumpuan, prategang baut, dan beban yang mewakili operasi.</p>
  <h4>Keterkaitan</h4><p>Kondisi rakitan menentukan parameter efektif yang kemudian dipakai pada model getaran.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut tanpa pola dan torsi terkendali dapat membuat data uji tidak dapat direproduksi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>G. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor 900 kg, keputusan mempertahankan kopling ditentukan oleh pergeseran mode terhadap rentang operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dokumentasikan alasan teknis pemilihan model akhir dan pemeriksaan yang mendukung keputusan desain.</p>
  <h4>Poin bahasan</h4><p>Dengan massa sama dan kekakuan diagonal 9 MN/m serta silang 1,5 MN/m, eigenvalue sistem ialah 7,5 dan 10,5 MN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir menetapkan model, batas operasi, dan bukti verifikasi yang akan dipakai untuk persetujuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem simetris bermassa sama, ω² = (k − k₁₂)/m atau (k + k₁₂)/m pada kedua mode.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor, ω₁ = √(7.500.000/900) = 91,287 rad/s dan ω₂ = √(10.500.000/900) = 108,012 rad/s; kopling dipertahankan agar kedua mode tercakup. Latihan: konversi ω₁ menjadi Hz.</p>
  <h4>Batas Cakupan</h4><p>Persetujuan desain mensyaratkan jarak mode terhadap frekuensi operasi memenuhi kriteria proyek yang terdokumentasi.</p>
  <h4>Keterkaitan</h4><p>Keputusan model menghubungkan data komponen, analisis mode, pemeriksaan tangan, dan pengujian penerimaan.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kopling demi model sederhana tanpa mencatat dampak frekuensinya melemahkan dasar keputusan teknis.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan sistem mdof dengan analisis modal buku 31 dan fea buku 23 secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka dua tingkat, data massa dan kekakuan katalog harus mewakili kondisi pemasangan serta arah getar yang dianalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan hasil modal sebagai dasar memilih pegas katalog tanpa mengabaikan massa komponen dan kekakuan sambungan.</p>
  <h4>Poin bahasan</h4><p>Untuk massa 20 kg dan 12 kg, gunakan matriks massa konsisten dengan susunan komponen pada model rangka dua tingkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan katalog adalah nilai gaya per perpindahan yang berlaku pada rentang beban, arah, dan kondisi batas yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (xᵀKx)/(xᵀMx), sehingga frekuensi taksiran dapat dibandingkan dengan spesifikasi komponen katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka dua tingkat bermassa 20 kg dan 12 kg memakai K = [[8.000, −2.000], [−2.000, 4.000]] N/m dan x = [1; 0,5]; ω_R² = 7.000/23 = 304,35 s⁻², jadi ω_R ≈ 17,45 rad/s. Latihan: cocokkan hasil ini dengan rentang frekuensi katalog pegas.</p>
  <h4>Batas Cakupan</h4><p>Taksiran Rayleigh bergantung pada bentuk mode x yang dipilih dan tidak menggantikan pemeriksaan respons pada seluruh mode.</p>
  <h4>Keterkaitan</h4><p>Frekuensi hasil model membantu menyaring komponen, sedangkan analisis modal dan FEA memeriksa perilaku struktur yang lebih lengkap.</p>
  <h4>Kesalahan umum</h4><p>Memilih pegas hanya dari beban statis dapat menghasilkan kekakuan yang tidak sesuai dengan frekuensi alami rangka.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan motor dua massa, pemeriksaan silang menguji apakah hasil eigen FEA selaras dengan persamaan gerak tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bandingkan frekuensi alami dan bentuk mode dari hitungan tangan dengan keluaran analisis modal FEA.</p>
  <h4>Poin bahasan</h4><p>Model dua derajat kebebasan memakai massa 10 kg dan 8 kg serta matriks kekakuan yang mempertimbangkan kopling pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ adalah kuadrat frekuensi alami sudut, sedangkan vektor eigen φ menggambarkan bentuk mode relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>det(K − ω²M) = 0; untuk setiap mode, λ = ω² dan frekuensi dalam hertz ialah f = ω/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan motor memakai M = diag(10, 8) kg dan K = [[5.000, −1.000], [−1.000, 3.000]] N/m; det(K − λM) = 80λ² − 70.000λ + 14.000.000 = 0 memberi λ₁ ≈ 309,41 dan λ₂ ≈ 565,59 s⁻². Latihan: bandingkan kedua akar dengan keluaran FEA.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan frekuensi tidak membuktikan model benar jika kondisi batas atau distribusi massa FEA keliru.</p>
  <h4>Keterkaitan</h4><p>Hitungan tangan menyediakan acuan independen untuk menilai hasil eigen yang dihitung oleh perangkat lunak FEA.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan frekuensi dalam hertz dengan frekuensi sudut dalam rad/s menimbulkan selisih faktor 2π.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada mesin potong tiga tingkat, satuan kekakuan yang salah dapat menggeser prediksi frekuensi alami secara drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali kesalahan satuan dan pemasangan yang membuat pengukuran bengkel tidak sebanding dengan model MDOF.</p>
  <h4>Poin bahasan</h4><p>Periksa konsistensi satuan N/m, kg, rad/s, serta kondisi baut dan tumpuan sebelum menguji mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan efektif adalah kekakuan struktur terpasang, termasuk kontribusi sambungan, fondasi, dan komponen pendukung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan satu mode, ωₙ = √(k/m); perubahan satuan k atau m langsung mengubah frekuensi taksiran.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kepala mesin potong bermassa efektif 25 kg, kekakuan 100 kN/m memberi ωₙ = √(100.000/25) = 63,25 rad/s atau fₙ ≈ 10,07 Hz; salah membaca 100 kN/m sebagai 100 N/m menghasilkan 2 rad/s. Latihan: audit satuan sebelum uji getar.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan satu mode tidak menangkap kopling antartingkat atau kelenturan lokal pada rangka mesin.</p>
  <h4>Keterkaitan</h4><p>Data ukur bengkel dapat memperbarui model modal hanya setelah sensor, arah pengukuran, dan kondisi operasi dicatat.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut berbeda dari kondisi model dapat mengubah kekakuan sambungan dan memindahkan frekuensi resonansi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada unit ventilasi bermassa 120 kg, keputusan isolator harus mempertimbangkan jarak frekuensi operasi dari resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan pilihan desain yang dapat ditelusuri dari frekuensi alami, rasio redaman, dan kebutuhan operasi.</p>
  <h4>Poin bahasan</h4><p>Bandingkan prediksi model dengan frekuensi eksitasi 8 Hz sebelum menyetujui kekakuan isolator 75 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi r adalah frekuensi eksitasi dibagi frekuensi alami dan membantu menilai kecenderungan penguatan respons.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m); untuk isolator teredam, T = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Unit ventilasi 120 kg dengan isolator 75 kN/m memiliki ωₙ = √(75.000/120) = 25 rad/s dan fₙ ≈ 3,98 Hz; pada 8 Hz, r ≈ 2,01 dan ζ = 0,08 memberi T ≈ 0,34. Latihan: evaluasi pilihan ini terhadap batas getaran proyek.</p>
  <h4>Batas Cakupan</h4><p>Transmisibilitas tersebut mengasumsikan model satu derajat kebebasan dan redaman viskos linier pada kondisi operasi.</p>
  <h4>Keterkaitan</h4><p>Analisis modal dan FEA memeriksa mode struktur, sedangkan keputusan akhir juga memerlukan kriteria operasi dan keselamatan.</p>
  <h4>Kesalahan umum</h4><p>Memutuskan desain hanya dari frekuensi alami tanpa menilai redaman dan frekuensi eksitasi dapat memperbesar respons.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja inspeksi tiga massa, notasi seragam mencegah salah tafsir keluaran eigen antara laporan hitungan dan FEA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan simbol dan satuan konsisten untuk matriks massa, matriks kekakuan, frekuensi, dan bentuk mode.</p>
  <h4>Poin bahasan</h4><p>Nyatakan massa dalam kg, kekakuan dalam N/m, frekuensi sudut dalam rad/s, dan frekuensi dalam Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>M menyatakan matriks massa, K matriks kekakuan, φ bentuk mode, ω frekuensi sudut, dan λ nilai eigen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kφ = λMφ, dengan λ = ω² dalam s⁻²; normalisasi φ harus dinyatakan agar perbandingan mode bermakna.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja inspeksi tiga massa memakai M = diag(6, 9, 12) kg; jika λ₁ = 400 s⁻², maka ω₁ = √400 = 20 rad/s dan f₁ = 20/(2π) ≈ 3,18 Hz. Latihan: tuliskan satuan setiap entri K dan M pada laporan FEA.</p>
  <h4>Batas Cakupan</h4><p>Skala vektor mode tidak unik, sehingga bentuk mode perlu dibandingkan dengan normalisasi dan urutan koordinat yang sama.</p>
  <h4>Keterkaitan</h4><p>Notasi yang konsisten membuat persamaan gerak, analisis modal, dan keluaran FEA dapat diperiksa silang.</p>
  <h4>Kesalahan umum</h4><p>Mencampur λ dalam s⁻² dengan ω dalam rad/s menyebabkan interpretasi nilai eigen yang tidak tepat.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas studi penutup: motor dan pompa di atas satu pelat fondasi elastis secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Model akhir memakai dua massa mesin pada satu pelat elastis, dengan redaman dan kekakuan sambungan dinyatakan eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pilihan fondasi motor 1.200 kg dan pompa 800 kg berdasarkan frekuensi alami serta respons operasi.</p>
  <h4>Poin bahasan</h4><p>Pilih kekakuan fondasi 8,0 MN/m dan sambungan 1,5 MN/m agar mode struktur terpisah dari putaran 1.500 rpm.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan frekuensi berarti jarak memadai antara frekuensi eksitasi dan frekuensi alami sistem bermassa jamak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi alami diperoleh dari det(K − ω²M) = 0, sedangkan frekuensi putar motor adalah 2πn/60.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor 1.200 kg berputar 1.500 rpm, sehingga ω = 2π × 1.500/60 = 157,1 rad/s; pilih fondasi setelah respons mode diperiksa. Latihan: evaluasi kembali bila putaran menjadi 1.800 rpm.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berlaku untuk model linier dan putaran tetap; perubahan kondisi tanah atau sambungan memerlukan analisis ulang.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain menggabungkan model matriks, pemisahan frekuensi, dan batas amplitudo yang dijelaskan pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelat sebagai benda tegar dapat menghilangkan mode lentur lokal dan menghasilkan keputusan isolasi yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.10</p>
  </details>
  <details>
  <summary><h3>B. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Gunakan satuan SI secara konsisten untuk massa, kekakuan, redaman, perpindahan, dan frekuensi sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyamakan notasi model pompa 450 kg dan motor 750 kg sebelum membentuk matriks sistem.</p>
  <h4>Poin bahasan</h4><p>Nyatakan massa dalam kg, kekakuan dalam N/m, redaman dalam N·s/m, perpindahan dalam m, dan ω dalam rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah matriks massa, K matriks kekakuan, C matriks redaman, x vektor perpindahan, dan f vektor gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan gerak bertanda konsisten adalah Mẍ + Cẋ + Kx = f(t), dengan tiap suku berdimensi gaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa 450 kg dan motor 750 kg, massa total 1.200 kg; bila k = 3,6 MN/m, ωₙ = √(3.600.000/1.200) = 54,8 rad/s. Latihan: ubah ωₙ menjadi Hz.</p>
  <h4>Batas Cakupan</h4><p>Konversi kekakuan dari MN/m ke N/m harus dilakukan sebelum perhitungan matriks atau frekuensi alami.</p>
  <h4>Keterkaitan</h4><p>Notasi ini menjadi dasar penyusunan persamaan gerak dan pemeriksaan dimensi pada subbab persamaan kerja.</p>
  <h4>Kesalahan umum</h4><p>Mencampur kg dengan ton atau memakai Hz sebagai pengganti rad/s tanpa faktor 2π merusak hasil hitung.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>C. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kerja merepresentasikan dua mesin yang bergerak vertikal dan terhubung melalui pelat serta elemen elastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memformulasikan model pompa 600 kg dan motor 900 kg dengan kekakuan tanah dan sambungan yang terukur.</p>
  <h4>Poin bahasan</h4><p>Asumsikan simpangan kecil, bahan linier-elastis, tumpuan pasif, serta gaya harmonik motor pada satu koordinat.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien k₁₂ adalah kekakuan kopling antarmassa, sedangkan k₁ dan k₂ menghubungkan massa ke tumpuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk getaran bebas tanpa redaman, persamaan menjadi (K − ω²M)φ = 0 dan solusi taktrivial mensyaratkan det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pompa 600 kg dengan k₁ = 2,4 MN/m, frekuensi terisolasi ialah ω₁₁ = √(2.400.000/600) = 63,2 rad/s. Latihan: hitung frekuensi bila kekakuan turun 10%.</p>
  <h4>Batas Cakupan</h4><p>Model tidak mewakili kelonggaran, kontak nonlinier, gerak rotasi pelat, atau variasi kekakuan tanah terhadap frekuensi.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini menyediakan model yang dipakai dalam prosedur hitung eigenfrekuensi dan respons paksa.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kekakuan silang k₁₂ membuat matriks K tidak mencerminkan gaya interaksi antarmesin.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>D. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Contoh matriks dua derajat kebebasan memperlihatkan urutan pembentukan model, persamaan karakteristik, dan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung frekuensi alami sistem dengan massa 2 kg dan 1 kg serta kopling elastis yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Susun M dan K, bentuk determinan karakteristik, selesaikan nilai eigen, lalu ambil akar positif untuk memperoleh ω.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai eigen λ adalah kuadrat frekuensi alami, sehingga ω = √λ dan satuannya rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M = diag(2,1) kg dan K = [[6.000,−2.000],[−2.000,4.000]] N/m, det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Determinannya memberi 2λ² − 14.000λ + 20.000.000 = 0, sehingga λ = 2.000 atau 5.000 s⁻² dan ω = 44,7 atau 70,7 rad/s. Latihan: tentukan rasio frekuensinya.</p>
  <h4>Batas Cakupan</h4><p>Hasil mengandaikan massa terkumpul, kekakuan konstan, dan redaman diabaikan saat menghitung frekuensi alami.</p>
  <h4>Keterkaitan</h4><p>Frekuensi hasil eigenanalisis dapat dibandingkan dengan rentang operasi dan grafik respons pada subbab pembacaan standar.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda pada elemen luar diagonal K mengubah determinan dan dapat menghasilkan frekuensi yang tidak fisik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>E. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Grafik respons dan tabel faktor dinamis membantu menilai amplifikasi tanpa menggantikan pemeriksaan model dan satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca rasio frekuensi untuk motor 1.000 kg yang bekerja pada 1.200 rpm di atas pelat elastis.</p>
  <h4>Poin bahasan</h4><p>Tentukan r = ω/ωₙ, ambil faktor amplifikasi pada kurva sesuai redaman, lalu cocokkan dengan batas perpindahan proyek.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi r membandingkan frekuensi eksitasi terhadap frekuensi alami mode yang sedang diperiksa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gaya harmonik satu derajat kebebasan, faktor amplifikasi adalah 1/√((1 − r²)² + (2ζr)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ωₙ = 100 rad/s dan motor berputar 1.200 rpm, ω = 125,7 rad/s serta r = 1,257; pada ζ = 0,05 faktor amplifikasi ≈ 1,65. Latihan: baca nilai untuk ζ = 0,10.</p>
  <h4>Batas Cakupan</h4><p>Kurva satu derajat kebebasan hanya pendekatan bagi mode dominan dan tidak menggantikan respons lengkap sistem MDOF.</p>
  <h4>Keterkaitan</h4><p>Pembacaan kurva menghubungkan hasil frekuensi modal dengan evaluasi amplitudo dan kriteria aman.</p>
  <h4>Kesalahan umum</h4><p>Membaca kurva pada r dalam Hz atau mengabaikan nilai redaman menghasilkan faktor amplifikasi yang salah.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>F. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Kelayakan ditentukan dari perpindahan, percepatan, tegangan, dan jarak frekuensi, bukan dari satu indikator saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa batas getaran pompa 500 kg dengan amplitudo terhitung 0,18 mm pada kecepatan operasi.</p>
  <h4>Poin bahasan</h4><p>Bandingkan respons dengan batas proyek, hitung rasio batas terhadap respons, dan dokumentasikan ketidakpastian parameter.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan respons adalah rasio amplitudo izin terhadap amplitudo hasil pada kondisi operasi yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor keamanan amplitudo S = x_izin/x_hitung; nilai di atas satu menunjukkan respons hitung berada di bawah batas yang dipilih.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x_izin = 0,30 mm dan x_hitung = 0,18 mm, S = 0,30/0,18 = 1,67; respons memenuhi batas proyek. Latihan: evaluasi bila amplitudo naik 25%.</p>
  <h4>Batas Cakupan</h4><p>Batas 0,30 mm pada contoh adalah kriteria proyek, bukan nilai universal; gunakan standar dan spesifikasi mesin yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini menutup rangkaian dari notasi dan model hingga keputusan desain akhir fondasi mesin.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor keamanan amplitudo sebagai faktor keamanan kekuatan material mengaburkan jenis risiko yang dinilai.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 7.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas latihan menyusun matriks massa dan kekakuan mesin dua massa secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Modelkan mesin dua massa sebagai koordinat x₁ dan x₂ dengan pegas penghubung serta pegas penumpu yang terpasang ke rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini membangun matriks massa dan kekakuan dari parameter mesin, lalu memeriksa frekuensi alaminya.</p>
  <h4>Poin bahasan</h4><p>Untuk rotor 20 kg dan rumah bantalan 30 kg, pegas penumpu 12 kN/m dan 18 kN/m mengapit pegas kopling 6 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks M memuat massa tiap koordinat, sedangkan K memuat kekakuan penumpu pada diagonal dan kekakuan kopling di luar diagonal.</p>
  <h4>Rumus &amp; prosedur</h4><p>M = diag(m₁,m₂), K = [[k₁+k_c, −k_c], [−k_c, k₂+k_c]], dan det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M = diag(20,30) kg dan K = [[18.000,−6.000],[−6.000,24.000]] N/m, det(K−λM)=600λ²−1.020.000λ+396.000.000=0 memberi λ=600 atau 1.100 s⁻². Latihan: hitung ω₁ dan ω₂.</p>
  <h4>Batas Cakupan</h4><p>Model mengasumsikan gerak translasi kecil, pegas linear, massa terpusat, dan tidak ada redaman atau kelonggaran sambungan.</p>
  <h4>Keterkaitan</h4><p>Akar λ menghasilkan ω₁ ≈ 24,49 rad/s dan ω₂ ≈ 33,17 rad/s untuk pemeriksaan terhadap rentang putaran mesin.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan kekakuan kopling sebagai elemen diagonal saja karena kontribusinya juga memberi suku luar diagonal bernilai negatif.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Gunakan tabel spesifikasi dan grafik defleksi untuk membedakan kekakuan pegas penumpu dari kekakuan kopling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini mengubah data katalog menjadi satuan konsisten sebelum menyusun model getaran mesin.</p>
  <h4>Poin bahasan</h4><p>Untuk pompa 12 kg dan motor 18 kg, tabel memberi pegas penumpu 8 dan 10 kN/m serta pegas kopling 2 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan kurva gaya terhadap defleksi adalah kekakuan lokal, sedangkan luas di bawah kurva bukan nilai kekakuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>K = [[k₁+k_c, −k_c], [−k_c, k₂+k_c]] dan ω_R² = (Σkᵢxᵢ²)/(Σmᵢxᵢ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data pompa, M = diag(12,18) kg dan K = [[10,−2],[−2,12]] kN/m; untuk x=(1,1), ω_R²=18.000/30=600 s⁻², sehingga ω_R≈24,49 rad/s. Latihan: bandingkan dengan grafik pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik berlaku pada daerah linear dan suhu uji yang sama dengan kondisi operasi komponen.</p>
  <h4>Keterkaitan</h4><p>Nilai Rayleigh memberi perkiraan frekuensi yang dapat dibandingkan dengan hasil analisis modal dari matriks lengkap.</p>
  <h4>Kesalahan umum</h4><p>Hindari mencampur kN/m dengan N/m atau membaca skala grafik defleksi tanpa mengubah milimeter menjadi meter.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Tentukan batas beban serta defleksi pegas sebelum menerima matriks untuk dudukan kompresor dua massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini menilai kecukupan komponen berdasarkan beban kerja, batas katalog, dan faktor keamanan.</p>
  <h4>Poin bahasan</h4><p>Kompresor 25 kg dan penggerak 35 kg memakai penumpu 15 dan 20 kN/m serta kopling elastis 5 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah kapasitas batas komponen dibagi beban maksimum yang dihitung pada kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktor keamanan n = F_batas/F_kerja, sedangkan gaya pegas statik dihitung dengan F = kδ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penumpu 20 kN/m dengan defleksi kerja 1 mm, F_kerja=20 N; bila rating batas 100 N, n=100/20=5. Latihan: hitung faktor keamanan penumpu lain dari beban dan ratingnya.</p>
  <h4>Batas Cakupan</h4><p>Penerimaan memerlukan n yang memenuhi ketentuan desain, defleksi dalam batas katalog, dan pemeriksaan beban dinamik.</p>
  <h4>Keterkaitan</h4><p>Matriks yang memenuhi kriteria statik tetap perlu diuji terhadap frekuensi operasi dan kemungkinan resonansi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap faktor keamanan statik otomatis mencakup kelelahan, suhu tinggi, atau ketidakpastian gaya dinamik.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>D. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Periksa pengaruh retak dudukan dan kehilangan kekakuan kopling pada mode getar generator dua massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini mengenali perubahan frekuensi dan bentuk mode yang dapat mendahului kerusakan mekanis.</p>
  <h4>Poin bahasan</h4><p>Generator 40 kg dan kotak roda gigi 60 kg ditopang pegas 24 dan 36 kN/m dengan kopling 12 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal dinamik mencakup resonansi, retak lelah, benturan akibat celah, dan pelepasan sambungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika kekakuan efektif turun menjadi 0,8k, frekuensi terkait berubah menurut ω_baru/ω_lama = √0,8 ≈ 0,894.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode yang didominasi dudukan retak, penurunan kekakuan efektif 20% memberi rasio frekuensi √0,8≈0,894; frekuensi awal 50 rad/s menjadi 44,72 rad/s. Latihan: periksa jaraknya dari putaran kerja.</p>
  <h4>Batas Cakupan</h4><p>Rasio tersebut berlaku bila perubahan kekakuan tidak mengubah distribusi massa dan mode yang ditinjau tetap dominan.</p>
  <h4>Keterkaitan</h4><p>Pergeseran frekuensi hasil pengukuran dapat menjadi pemicu inspeksi dudukan, kopling, dan sambungan baut.</p>
  <h4>Kesalahan umum</h4><p>Jangan menilai kondisi hanya dari amplitudo sesaat karena retak dapat menggeser mode sebelum getaran tampak besar.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.5</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pilih pegas penumpu dari kurva beban-defleksi katalog untuk unit kipas dan motor dua massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini menerjemahkan kebutuhan kekakuan model menjadi spesifikasi komponen yang dapat dibeli.</p>
  <h4>Poin bahasan</h4><p>Kipas 15 kg dan motor 25 kg menggunakan pegas penumpu 10 dan 14 kN/m serta kopling nominal 4 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan katalog harus mengacu pada arah beban, rentang kerja, temperatur, dan kondisi pemasangan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk daerah linear, k = ΔF/Δδ; kekakuan terpilih kemudian ditempatkan pada elemen matriks sesuai titik sambungnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Katalog menunjukkan kenaikan beban 240 N untuk defleksi 2 mm; k=240/0,002=120.000 N/m=120 N/mm. Latihan: cocokkan nilai itu dengan kebutuhan pegas penumpu kipas.</p>
  <h4>Batas Cakupan</h4><p>Jangan memilih komponen hanya dari kekakuan nominal jika kapasitas beban, langkah kerja, atau dimensi pemasangan tidak cocok.</p>
  <h4>Keterkaitan</h4><p>Nilai katalog yang terverifikasi menjadi masukan K dan memengaruhi frekuensi alami serta respons operasi.</p>
  <h4>Kesalahan umum</h4><p>Hindari memakai nilai kekakuan radial untuk model translasi vertikal tanpa konfirmasi orientasi dan kurva pabrikan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>F. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan matriks dari perangkat lunak dengan keseimbangan gaya pada dua massa meja uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini memastikan tanda, satuan, dan susunan elemen matriks sesuai dengan model fisik.</p>
  <h4>Poin bahasan</h4><p>Meja uji 10 kg dan 16 kg memakai pegas penumpu 6 dan 9 kN/m serta kopling 3 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang menguji apakah gaya internal kopling pada dua koordinat sama besar dan berlawanan arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk K = [[k₁+k_c,−k_c],[−k_c,k₂+k_c]], jumlah elemen tiap baris adalah kekakuan penumpu terkait.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k₁=6, k₂=9, dan k_c=3 kN/m, K=[[9,−3],[−3,12]] kN/m; jumlah barisnya 6 dan 9 kN/m, sama dengan penumpu. Latihan: verifikasi simetri matriks hasil perangkat lunak.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini mengasumsikan pegas kopling menghubungkan kedua massa dan tidak terhubung langsung ke rangka.</p>
  <h4>Keterkaitan</h4><p>Simetri K dan M serta jumlah baris yang benar membantu mendeteksi kesalahan perakitan model sebelum analisis eigen.</p>
  <h4>Kesalahan umum</h4><p>Jangan menafsirkan jumlah baris sebagai kekakuan total sistem bila terdapat pegas tambahan atau koneksi ke rangka.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>G. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Audit pencatatan massa dan kekakuan pada mesin bubut kecil setelah penggantian dudukan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Latihan ini mencegah kesalahan satuan, koordinat, dan kondisi batas saat data bengkel dimasukkan ke model.</p>
  <h4>Poin bahasan</h4><p>Mesin bubut 22 kg dan motor 28 kg memakai penumpu 11 dan 16 kN/m serta kopling 5 kN/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan terjadi saat data ukur yang benar dipasangkan dengan satuan, arah, atau elemen matriks yang keliru.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi wajib ialah 1 kN/m = 1.000 N/m; gunakan m₁ dan m₂ dalam kg serta k dalam N/m secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas terukur 11 kN/m harus dimasukkan sebagai 11.000 N/m; untuk massa 22 kg, ω₀=√(11.000/22)=√500≈22,36 rad/s. Latihan: telusuri dampak salah memasukkan 11 N/m.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran bengkel perlu mencatat arah gaya, kondisi baut, suhu, dan apakah komponen terpasang atau diuji terpisah.</p>
  <h4>Keterkaitan</h4><p>Catatan pengukuran yang konsisten memungkinkan model matriks diperbarui setelah penggantian komponen.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur massa total mesin dengan massa per koordinat atau mengabaikan kekakuan dudukan yang ikut menahan beban.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaruh penambahan massa lokal terhadap pergeseran frekuensi modus secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Massa sensor pada antinode dapat menurunkan frekuensi modus pertama hingga resonansi mendekati putaran operasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali risiko perubahan frekuensi akibat sensor 5 kg pada titik simpangan maksimum rangka 20 kg.</p>
  <h4>Poin bahasan</h4><p>Evaluasi pergeseran frekuensi sebelum pemasangan sensor dan pastikan jarak dari frekuensi eksitasi tetap memadai.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa modal efektif adalah massa yang mewakili kontribusi inersia sistem pada modus dan koordinat pengamatan tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk φ ternormalisasi satu pada lokasi massa, ω₁ baru ≈ ω₁ awal/√(1 + mₐ/m modal).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m modal 20 kg, mₐ 5 kg, dan f₁ awal 30 Hz, f₁ baru ≈ 30/√1,25 = 26,83 Hz. Latihan: hitung pergeseran relatif frekuensinya.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan ini menganggap bentuk modus tetap dan massa tambahan kaku terikat pada struktur.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan jarak frekuensi membantu mencegah resonansi baru saat mesin beroperasi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan massa sensor di antinode dapat membuat prediksi resonansi terlalu tinggi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Massa akselerometer 3 kg pada dudukan pompa dapat menggeser modus lentur ketika dipasang jauh dari nodus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih komponen katalog berdasarkan massa, cara pemasangan, dan posisi terhadap bentuk modus struktur.</p>
  <h4>Poin bahasan</h4><p>Cocokkan massa unit beserta adaptor dengan batas pergeseran frekuensi yang ditetapkan pada desain.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa lokal menyatakan massa komponen terpasang dibanding massa modal efektif di titik pemasangannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan φ lokal ternormalisasi satu, μ = mₐ/m modal dan ω baru ≈ ω awal/√(1 + μ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m modal 27 kg, φ lokal 0,8, mₐ 3 kg, dan f awal 42 Hz, m efektif tambahan = 3 × 0,8² = 1,92 kg; f baru ≈ 42√(27/28,92) = 40,58 Hz. Latihan: nilai opsi bermassa 2 kg.</p>
  <h4>Batas Cakupan</h4><p>Data katalog perlu mencakup massa adaptor dan kabel yang ikut bergerak bersama komponen.</p>
  <h4>Keterkaitan</h4><p>Pemilihan berdasarkan massa efektif menghubungkan spesifikasi katalog dengan analisis modal.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa unit saja tanpa dudukan dapat meremehkan pergeseran frekuensi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Beban lokal 4 kg pada balok konveyor perlu dibandingkan antara estimasi Rayleigh dan model matriks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Periksa kewajaran hasil hitungan tangan sebelum menerima frekuensi modus dari perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Bandingkan estimasi energi dengan akar nilai eigen matriks massa dan kekakuan yang telah diperbarui.</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi Rayleigh memberi pendekatan frekuensi melalui rasio energi kekakuan terhadap energi massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ kᵢxᵢ²)/(Σ mᵢxᵢ²), dengan massa lokal menambah suku mₐxₐ² pada penyebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk balok dengan ω_R awal 188 rad/s, massa modal 16 kg, φ lokal 0,5, dan mₐ 4 kg, ω_R baru ≈ 188√(16/17) = 182,38 rad/s. Latihan: bandingkan dengan solusi eigen.</p>
  <h4>Batas Cakupan</h4><p>Estimasi Rayleigh bergantung pada bentuk perkiraan modus dan bukan pengganti solusi eigen lengkap.</p>
  <h4>Keterkaitan</h4><p>Hitungan tangan menjadi pemeriksaan silang independen bagi model MDOF numerik.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan massa lokal tanpa mengalikan kuadrat amplitudo modus menghasilkan estimasi keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Bracket sensor 2 kg pada gearbox dapat melonggar sehingga massa dan kekakuan batas berubah bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Cegah pemasangan yang membuat kondisi aktual menyimpang dari asumsi model getaran.</p>
  <h4>Poin bahasan</h4><p>Catat massa bracket, posisi baut, dan kekencangan sambungan sebelum pengujian frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi batas adalah kendala sambungan yang menentukan kekakuan efektif serta bentuk modus struktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika modus tetap, ω baru ≈ ω awal/√(1 + mₐφₐ²/M modal); perubahan sambungan mengubah asumsi ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gearbox dengan M modal 10 kg, φₐ 0,6, mₐ 2 kg, dan f awal 50 Hz, f baru ≈ 50√(10/10,72) = 48,29 Hz. Latihan: ukur ulang bila baut bracket longgar.</p>
  <h4>Batas Cakupan</h4><p>Rumus massa saja tidak mewakili sambungan longgar, gesekan, atau perubahan kekakuan lokal.</p>
  <h4>Keterkaitan</h4><p>Pencatatan pemasangan memastikan hasil uji bengkel dapat dibandingkan dengan model.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut secara tidak konsisten dapat mengubah frekuensi dan menyamarkan efek massa.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pelat penyeimbang 6 kg pada rangka kipas 30 kg dipilih hanya setelah batas frekuensi operasi diverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan keputusan desain berdasarkan pergeseran modus, risiko resonansi, dan kebutuhan fungsi komponen.</p>
  <h4>Poin bahasan</h4><p>Terima massa tambahan bila frekuensi pascapemasangan tetap di luar pita eksitasi yang disyaratkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir menyeimbangkan fungsi komponen dengan perubahan dinamik struktur yang dapat diterima.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk φ lokal satu dan bentuk modus tetap, f baru ≈ f awal√(M modal/(M modal + mₐ)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka kipas dengan M modal 30 kg, mₐ 6 kg, dan f awal 36 Hz, f baru ≈ 36√(30/36) = 32,86 Hz; terima jika pita eksitasi jauh. Latihan: verifikasi jarak terhadap putaran kerja.</p>
  <h4>Batas Cakupan</h4><p>Keputusan harus ditinjau ulang bila posisi pelat atau kondisi penumpuan berubah.</p>
  <h4>Keterkaitan</h4><p>Verifikasi akhir menyatukan hasil analisis modal, batas operasi, dan kebutuhan komponen.</p>
  <h4>Kesalahan umum</h4><p>Menerima desain hanya karena frekuensi turun tanpa memeriksa pita eksitasi berisiko memicu resonansi.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 7.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas normalisasi bentuk modus dan arti skala vektor eigen secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa bertingkat, skala vektor eigen bukan amplitudo getaran aktual dan tidak boleh ditafsirkan sebagai simpangan terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali kekeliruan skala dengan membedakan bentuk relatif modus dari respons pompa bermassa 20 kg dan 10 kg.</p>
  <h4>Poin bahasan</h4><p>Vektor modus φ = [1; −0,5] tetap menggambarkan rasio gerak yang sama jika seluruh komponennya dikalikan konstanta bukan nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi adalah pemilihan skala vektor eigen tanpa mengubah rasio komponen yang menentukan bentuk modus sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk normalisasi massa, φₙ = φ/√(φᵀMφ), sehingga φₙᵀMφₙ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa memiliki M = diag(20, 10) kg dan φ = [1; −0,5]; φᵀMφ = 22,5 kg, maka φₙ = [0,2108; −0,1054] kg⁻¹ᐟ². Latihan: bandingkan rasio komponen sebelum dan sesudah normalisasi.</p>
  <h4>Batas Cakupan</h4><p>Normalisasi massa mengubah satuan komponen menjadi kg⁻¹ᐟ² dan tidak menetapkan simpangan operasi pompa.</p>
  <h4>Keterkaitan</h4><p>Skala modus harus disepakati sebelum membandingkan hasil uji pompa dengan keluaran perangkat lunak analisis modal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen φ bernilai satu sebagai perpindahan satu meter membuat prediksi respons pompa menjadi keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Untuk kipas industri bermassa tak seragam, normalisasi massa memudahkan penggunaan koordinat modal dalam perhitungan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan konvensi desain yang konsisten bagi kipas dengan massa dua cakram sebesar 8 kg dan 12 kg.</p>
  <h4>Poin bahasan</h4><p>Pilihan normalisasi massa membuat matriks massa modal menjadi satuan, sedangkan normalisasi komponen maksimum memudahkan pembacaan bentuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks massa modal memuat hasil φᵢᵀMφⱼ untuk setiap pasangan bentuk modus yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika modus saling ortogonal terhadap M, maka ΦᵀMΦ menjadi matriks diagonal yang elemennya dapat dinormalkan menjadi satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas memiliki M = diag(8, 12) kg dan φ = [1; 2]; φᵀMφ = 56 kg, sehingga normalisasi massa memberi φₙ = [0,1336; 0,2673] kg⁻¹ᐟ². Latihan: cek hasil φₙᵀMφₙ.</p>
  <h4>Batas Cakupan</h4><p>Keputusan skala tidak mengubah frekuensi alami, tetapi harus dinyatakan agar koefisien modal dapat dibandingkan.</p>
  <h4>Keterkaitan</h4><p>Konvensi normalisasi yang tetap membantu tim desain menafsirkan koordinat modal pada simulasi kipas dan pengujian.</p>
  <h4>Kesalahan umum</h4><p>Mencampur normalisasi massa dan komponen maksimum dalam satu matriks Φ dapat merusak interpretasi koordinat modal.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>C. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor, λ menyatakan kuadrat frekuensi sudut dan berbeda dari frekuensi dalam hertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Bedakan simbol massa, kekakuan, nilai eigen, frekuensi, dan vektor modus untuk kompresor bermassa 15 kg.</p>
  <h4>Poin bahasan</h4><p>Gunakan M dalam kg, K dalam N/m, λ dalam s⁻², ω dalam rad/s, dan φ dengan satuan sesuai normalisasinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor eigen φ menyatakan rasio gerak antarkoordinat, sedangkan besar komponennya bergantung pada konvensi skala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan eigen umum adalah Kφ = λMφ dengan λ = ω² dan f = ω/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor bermassa 15 kg dan berkekakuan 60.000 N/m memiliki λ = k/m = 4.000 s⁻², ω = √4.000 = 63,25 rad/s, serta f ≈ 10,07 Hz. Latihan: tulis satuan λ dan ω.</p>
  <h4>Batas Cakupan</h4><p>Rumus satu derajat kebebasan berlaku untuk model kompresor tereduksi dan tidak menggantikan analisis modus MDOF.</p>
  <h4>Keterkaitan</h4><p>Konsistensi satuan mencegah kekeliruan saat membandingkan nilai eigen dan grafik frekuensi kompresor.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan λ dengan ω atau melaporkan ω dalam Hz tanpa pembagian 2π menghasilkan satuan yang salah.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.1</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Model rangka motor dianggap linear, tak teredam, dan memiliki matriks massa serta kekakuan simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan persamaan eigen untuk rangka motor dengan massa koordinat 5 kg dan 7 kg.</p>
  <h4>Poin bahasan</h4><p>Persamaan Kφ = ω²Mφ berlaku untuk getaran bebas linear dan mengasumsikan kondisi batas telah ditetapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Modus normal adalah solusi tak nol yang memenuhi persamaan eigen pada frekuensi alami tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi alami diperoleh dari det(K − ω²M) = 0, lalu setiap φ memenuhi (K − ω²M)φ = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka motor memiliki M = diag(5, 7) kg dan K = diag(20.000, 28.000) N/m; det(K − ω²M) = 0 memberi ω₁ = ω₂ = √4.000 = 63,25 rad/s. Latihan: jelaskan degenerasi modusnya.</p>
  <h4>Batas Cakupan</h4><p>Kesamaan frekuensi pada model diagonal ini tidak mewakili semua rangka nyata yang memiliki kopling kekakuan.</p>
  <h4>Keterkaitan</h4><p>Asumsi model menentukan apakah skala modus dapat ditafsirkan menggunakan ortogonalitas massa.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kopling pada rangka yang sebenarnya dapat menghasilkan frekuensi dan bentuk modus yang tidak akurat.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>E. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Urutan hitung untuk meja mesin dimulai dari persamaan eigen, lalu diakhiri dengan normalisasi vektor modus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan langkah hitung pada meja mesin bermassa terpusat 4 kg dan 6 kg dengan kekakuan diagonal.</p>
  <h4>Poin bahasan</h4><p>Hitung frekuensi, cari rasio komponen eigen, pilih skala, lalu verifikasi syarat normalisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Normalisasi massa menghasilkan bentuk modus dengan massa modal bernilai satu untuk setiap modus terpilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk φ awal, hitung μ = φᵀMφ lalu gunakan φₙ = φ/√μ agar φₙᵀMφₙ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja mesin memakai M = diag(4, 6) kg dan modus φ = [1; 1]; μ = 10 kg, sehingga φₙ = [0,3162; 0,3162] kg⁻¹ᐟ² dan φₙᵀMφₙ = 1. Latihan: ulangi untuk φ = [1; −1].</p>
  <h4>Batas Cakupan</h4><p>Langkah normalisasi ini mengandaikan M positif definit sehingga μ bernilai positif untuk vektor modus tak nol.</p>
  <h4>Keterkaitan</h4><p>Verifikasi hasil hitung menjadi pemeriksaan penting sebelum matriks modus dipakai dalam analisis respons meja.</p>
  <h4>Kesalahan umum</h4><p>Membagi vektor dengan μ alih-alih √μ tidak menghasilkan normalisasi massa satu.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
  <details>
  <summary><h3>F. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Tabel modus turbin menunjukkan rasio simpangan, sedangkan grafik bentuk modus biasanya memakai skala visual arbitrer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Baca hasil modal turbin dengan massa ekuivalen 9 kg dan kekakuan 36.000 N/m tanpa menyamakan tinggi grafik dengan respons.</p>
  <h4>Poin bahasan</h4><p>Bandingkan tanda dan rasio ordinat pada grafik, lalu periksa label normalisasi sebelum menafsirkan satuannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik bentuk modus menampilkan komponen relatif terhadap koordinat, bukan amplitudo getaran pada kondisi operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk koordinat uji x, frekuensi Rayleigh adalah ωᴿ² = (Σkᵢxᵢ²)/(Σmᵢxᵢ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Turbin satu koordinat memiliki m = 9 kg dan k = 36.000 N/m; ω = √(36.000/9) = 63,25 rad/s. Skala grafik φ = 0,4 atau 1,0 tetap menunjukkan bentuk yang sama. Latihan: jelaskan arti ordinat relatif.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik memerlukan definisi koordinat dan skala, terutama saat membandingkan bentuk modus dari perangkat berbeda.</p>
  <h4>Keterkaitan</h4><p>Tabel massa modal dan grafik bentuk modus saling melengkapi saat memeriksa hasil uji turbin.</p>
  <h4>Kesalahan umum</h4><p>Membaca ordinat grafik yang dinormalisasi sebagai simpangan turbin terukur tanpa data respons merupakan kekeliruan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kopling massa melalui fluida dan struktur bersama sekilas pemodelan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada panel tangki berisi air, fluida menambah inersia struktur; model ini menganggap gerak kecil dan fluida tak termampatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tentukan pengaruh massa tambah fluida pada frekuensi alami panel baja tangki dengan massa struktur 120 kg.</p>
  <h4>Poin bahasan</h4><p>Gunakan koordinat panel tunggal bila bentuk deformasi dominan diketahui dan interaksi fluida dapat diringkas sebagai massa tambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa tambah mₐ adalah inersia fluida ekuivalen yang bergerak bersama panel, bukan massa fluida total di dalam tangki.</p>
  <h4>Rumus &amp; prosedur</h4><p>M_eff = m_s + mₐ; ω_n = √(k/M_eff); f_n = ω_n/(2π), dengan k kekakuan modal panel.</p>
  <h4>Contoh &amp; latihan</h4><p>Panel tangki memiliki m_s = 120 kg, mₐ = 30 kg, dan k = 135.000 N/m; M_eff = 150 kg, ω_n = √(135.000/150) = 30 rad/s, sehingga f_n = 4,77 Hz. Latihan: hitung frekuensi jika mₐ menjadi 45 kg.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan layak untuk amplitudo kecil, fluida tanpa pusaran kuat, dan satu mode panel yang dominan.</p>
  <h4>Keterkaitan</h4><p>Massa tambah mengubah matriks massa sistem, lalu menggeser akar det(K − ω²M) = 0 tanpa langsung mengubah kekakuan.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai seluruh massa air sebagai mₐ karena hanya sebagian fluida yang berpartisipasi pada mode panel terpilih.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>B. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada pipa berisi gliserin, hitungan berurutan mencegah massa fluida terhitung ganda pada model dua koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Susun model getaran pipa bermassa struktur 70 kg dan massa tambah fluida 30 kg sebelum mencari frekuensi alaminya.</p>
  <h4>Poin bahasan</h4><p>Tetapkan koordinat, bentuk matriks massa dan kekakuan, lalu cari frekuensi dari determinan dinamis yang bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat umum x₁ dan x₂ menyatakan perpindahan dua bagian pipa yang terhubung oleh fluida dan penyangga elastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model skalar, ω_n = √(k/(m_s + mₐ)); untuk MDOF, selesaikan det(K − ω²M) = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa memiliki m_s = 70 kg, mₐ = 30 kg, dan k = 100.000 N/m; M_eff = 100 kg, ω_n = √(100.000/100) = 31,62 rad/s, sehingga f_n = 5,03 Hz. Latihan: ulangi untuk mₐ = 40 kg.</p>
  <h4>Batas Cakupan</h4><p>Langkah skalar berlaku bila satu bentuk mode cukup mewakili respons; gunakan matriks penuh jika dua koordinat bergerak independen.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan satuan memastikan K dalam N/m dan M dalam kg menghasilkan ω² dalam s⁻² sebelum akar dihitung.</p>
  <h4>Kesalahan umum</h4><p>Hindari memasukkan massa fluida ke massa struktur sekaligus ke matriks massa tambah karena tindakan itu menggandakan inersia.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada bejana kriogenik, rasio massa dari grafik koreksi menunjukkan penurunan frekuensi akibat fluida yang ikut berosilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Baca faktor koreksi frekuensi untuk bejana bermassa struktur 80 kg dan massa fluida efektif 20 kg.</p>
  <h4>Poin bahasan</h4><p>Cocokkan definisi rasio massa, kondisi batas, dan rentang frekuensi pada legenda sebelum menginterpolasi kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio massa μ = mₐ/m_s membandingkan massa fluida efektif dengan massa struktur untuk memilih faktor koreksi grafik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model massa tambah, μ = mₐ/m_s dan ω_basah/ω_kering = 1/√(1 + μ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_s = 80 kg dan mₐ = 20 kg, μ = 20/80 = 0,25; jika ω_kering = 20 rad/s, maka ω_basah = 20/√1,25 = 17,89 rad/s. Latihan: tentukan rasio frekuensinya untuk μ = 0,40.</p>
  <h4>Batas Cakupan</h4><p>Grafik hanya berlaku pada geometri, kondisi tumpuan, dan rentang μ yang dinyatakan; jangan ekstrapolasi di luar rentang tersebut.</p>
  <h4>Keterkaitan</h4><p>Nilai hasil interpolasi tabel dapat menjadi perkiraan awal mₐ sebelum model matriks fluida-struktur diselesaikan.</p>
  <h4>Kesalahan umum</h4><p>Jangan membaca sumbu frekuensi sebagai frekuensi dimensional bila grafik sebenarnya menampilkan rasio terhadap frekuensi kering.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>D. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan tangki solar, evaluasi batas aman memakai massa fluida efektif dan margin frekuensi terhadap eksitasi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Nilai margin frekuensi struktur tangki dengan massa struktur 180 kg, massa tambah 45 kg, dan kekakuan 225.000 N/m.</p>
  <h4>Poin bahasan</h4><p>Bandingkan frekuensi basah hasil model dengan pita operasi dan toleransi desain yang ditetapkan untuk mesin terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan frekuensi adalah rasio jarak frekuensi alami terhadap frekuensi eksitasi sesuai definisi proyek.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_n = √(k/(m_s + mₐ)); margin relatif = |ω_n − ω_e|/ω_e × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m_s = 180 kg, mₐ = 45 kg, dan k = 225.000 N/m, ω_n = √(225.000/225) = 31,62 rad/s; terhadap eksitasi 28 rad/s, marginnya 12,9%. Latihan: hitung margin untuk eksitasi 30 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Kriteria margin harus mengikuti standar proyek dan ketidakpastian model; angka contoh bukan batas aman universal untuk semua mesin.</p>
  <h4>Keterkaitan</h4><p>Ketidakpastian massa tambah dan kekakuan perlu dimasukkan dalam analisis sensitivitas sebelum margin dinyatakan memadai.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan aman hanya karena frekuensi berbeda, tanpa menilai redaman, amplitudo gaya, dan toleransi operasi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>E. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada saluran pendingin mesin diesel, mode lentur pipa dapat berimpit dengan pulsasi fluida dan memperbesar respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali risiko resonansi pada pipa dengan frekuensi struktur basah 16 Hz dan eksitasi pompa 15 Hz.</p>
  <h4>Poin bahasan</h4><p>Telusuri resonansi, kelelahan sambungan, kavitasi, dan kehilangan kekakuan penyangga sebagai jalur kegagalan yang saling terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme kerusakan seperti retak lelah yang timbul saat respons dinamis melampaui kapasitas komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio pemisahan frekuensi = |f_n − f_e|/f_e × 100%; respons dekat resonansi juga dipengaruhi rasio redaman ζ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa berisi cairan memiliki f_n = 16 Hz dan pulsasi pompa f_e = 15 Hz; pemisahannya = |16 − 15|/15 × 100% = 6,67%, sehingga perlu evaluasi respons dan kelelahan. Latihan: hitung pemisahan jika f_e = 14 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pemisahan frekuensi saja tidak menentukan umur lelah; spektrum gaya, redaman, tegangan lokal, dan siklus operasi tetap diperlukan.</p>
  <h4>Keterkaitan</h4><p>Massa fluida dan kekakuan tumpuan bersama-sama menentukan mode, sedangkan redaman memengaruhi amplitudo saat mendekati resonansi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan sambungan fleksibel atau gelembung gas karena keduanya dapat mengubah frekuensi dan respons sistem.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>F. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa proses, pemilihan isolator harus mempertimbangkan massa basah modul 260 kg, bukan massa rangka kering saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pilih isolator pegas dengan kekakuan total yang sesuai untuk modul pompa bermassa basah 260 kg.</p>
  <h4>Poin bahasan</h4><p>Periksa kekakuan, beban nominal, defleksi, rentang temperatur, dan batas lingkungan yang tercantum pada katalog pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan total isolator adalah jumlah kekakuan paralel komponen yang menopang satu koordinat gerak modul.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n isolator identik paralel, k_total = n k_i dan ω_n = √(k_total/m_total).</p>
  <h4>Contoh &amp; latihan</h4><p>Empat isolator masing-masing berkekakuan 40.000 N/m menopang massa basah 260 kg; k_total = 160.000 N/m dan ω_n = √(160.000/260) = 24,81 rad/s. Latihan: hitung frekuensi dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Data katalog harus cocok dengan beban per isolator dan arah kerja; kekakuan dinamis dapat berbeda dari nilai statis.</p>
  <h4>Keterkaitan</h4><p>Massa fluida efektif harus ditambahkan pada beban bergerak sebelum kekakuan komponen dipilih atau diverifikasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih isolator hanya dari kapasitas beban statis tanpa memeriksa frekuensi alami dan kompatibilitas pemasangan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.1</p>
  </details>
  <details>
  <summary><h3>G. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada pelat penutup tangki berisi minyak, pendekatan Rayleigh memberi pemeriksaan cepat terhadap hasil model elemen hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Periksa estimasi frekuensi modal pelat dengan kekakuan modal 320.000 N/m dan massa modal basah 200 kg.</p>
  <h4>Poin bahasan</h4><p>Bandingkan frekuensi pendekatan tangan dengan hasil numerik, lalu selidiki selisih melalui bentuk mode dan asumsi massa tambah.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa modal basah mencakup kontribusi struktur dan fluida yang berpartisipasi pada bentuk mode yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan Rayleigh: ω_R² = (Σ k_i x_i²)/(Σ m_i x_i²); pendekatan frekuensi dasar: 1/ω₁² ≈ Σ(1/ωᵢᵢ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k_modal = 320.000 N/m dan m_modal basah = 200 kg, ω_R = √(320.000/200) = 40 rad/s, sehingga f_R = 6,37 Hz; bandingkan dengan model numerik. Latihan: hitung f_R bila massa menjadi 220 kg.</p>
  <h4>Batas Cakupan</h4><p>Rayleigh memberi estimasi yang bergantung pada bentuk mode uji; ketelitian turun bila bentuk asumsi jauh dari mode sebenarnya.</p>
  <h4>Keterkaitan</h4><p>Selisih hasil tangan dan numerik dapat mengungkap kesalahan satuan, tumpuan keliru, atau kontribusi fluida yang terlewat.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan frekuensi kering dari hitungan tangan dengan frekuensi basah numerik tanpa menyamakan massa model.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 7.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sistem tiga massa berjajar untuk poros dan dua mesin yang terhubung sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada poros penggerak pompa 18 kW, batas aman ditetapkan dari torsi puncak dan respons puntir ketiga massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah poros dan kopling mampu menahan torsi operasi serta torsi dinamis dengan faktor keamanan memadai.</p>
  <h4>Poin bahasan</h4><p>Untuk poros berdiameter 32 mm, ukur torsi puncak 210 N·m dan bandingkan dengan kapasitas izin katalog 420 N·m.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan torsi adalah perbandingan kapasitas izin komponen terhadap torsi maksimum yang dialami selama operasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = T_izin/T_puncak; untuk beban berubah, gunakan torsi puncak hasil pengukuran atau analisis transien.</p>
  <h4>Contoh &amp; latihan</h4><p>Kopling berkapasitas izin 420 N·m menerima T_puncak 210 N·m, sehingga n = 420/210 = 2,00; nilai ini melampaui target 1,8. Latihan: hitung n bila T_puncak naik menjadi 240 N·m.</p>
  <h4>Batas Cakupan</h4><p>Hentikan operasi bila faktor keamanan turun di bawah 1,8 atau amplitudo puntir melampaui batas pabrikan.</p>
  <h4>Keterkaitan</h4><p>Kapasitas aman tetap harus diperiksa bersama frekuensi alami agar torsi berulang tidak memicu resonansi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan torsi nominal 120 N·m saja mengabaikan lonjakan saat pompa mulai dan dapat mengecilkan kebutuhan kapasitas.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.10</p>
  </details>
  <details>
  <summary><h3>B. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangkaian motor 1.500 rpm, kopling elastomer, dan blower, mode puntir berisiko berimpit dengan harmonik eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi resonansi puntir, kelelahan poros, dan kegagalan kopling sebelum rangkaian mesin dioperasikan.</p>
  <h4>Poin bahasan</h4><p>Untuk motor 22 kW dan blower 900 kg·m², periksa respons pada frekuensi putar 25 Hz serta harmonik torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal puntir terjadi saat eksitasi periodik memperbesar respons sudut hingga melampaui ketahanan poros atau kopling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Det(K − ω²M) = 0 menentukan frekuensi alami; respons membesar bila frekuensi eksitasi mendekati salah satu akar ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mode pertama 24 Hz dan eksitasi motor 25 Hz, selisih relatifnya |25−24|/24 = 0,0417 atau 4,17%, sehingga perlu evaluasi respons. Latihan: hitung selisih relatif untuk mode 30 Hz.</p>
  <h4>Batas Cakupan</h4><p>Jangan menetapkan aman hanya dari selisih frekuensi; verifikasi redaman, amplitudo tegangan, dan batas siklus lelah.</p>
  <h4>Keterkaitan</h4><p>Bentuk mode membantu menentukan lokasi simpul puntir dan posisi sensor atau kopling yang perlu diperiksa.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan harmonik torsi blower dapat melewatkan eksitasi yang bertepatan dengan mode lebih tinggi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>C. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada unit kompresor 30 kW dengan dua kopling, kekakuan puntir katalog harus sesuai dengan model tiga massa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih kopling dan poros berdasarkan torsi, kekakuan puntir, rentang putaran, dan batas ketidakselarasan.</p>
  <h4>Poin bahasan</h4><p>Untuk poros baja berdiameter 40 mm dan panjang 0,8 m, cocokkan kekakuan hasil geometri dengan data katalog kopling.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan puntir adalah rasio torsi terhadap sudut puntir dan menghubungkan inersia mesin melalui poros elastis.</p>
  <h4>Rumus &amp; prosedur</h4><p>k_t = GJ/L dengan J = πd⁴/32 untuk poros pejal; gunakan satuan konsisten N·m/rad dan m.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros pejal d = 0,04 m, L = 0,8 m, G = 80×10⁹ Pa memberi J = πd⁴/32 = 2,513×10⁻⁷ m⁴ dan k_t ≈ 25.133 N·m/rad. Latihan: hitung k_t untuk L = 1,0 m.</p>
  <h4>Batas Cakupan</h4><p>Pastikan katalog menyatakan kekakuan dinamis, kapasitas torsi, suhu kerja, dan rentang putaran untuk konfigurasi terpilih.</p>
  <h4>Keterkaitan</h4><p>Kekakuan katalog masuk ke matriks K, sedangkan inersia rotor dan beban membentuk matriks M.</p>
  <h4>Kesalahan umum</h4><p>Memilih kopling hanya dari diameter lubang tanpa memeriksa kekakuan dinamis dapat menggeser frekuensi alami.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>D. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada penggerak ekstruder 15 kW, hitungan matriks diverifikasi melalui keseimbangan energi dan perkiraan Rayleigh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan satuan, tanda, atau penggabungan inersia sebelum hasil analisis dipakai untuk keputusan desain.</p>
  <h4>Poin bahasan</h4><p>Untuk inersia rotor 0,12 kg·m², beban 0,30 kg·m², dan kekakuan poros 18.000 N·m/rad, bandingkan dua metode.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah evaluasi independen terhadap hasil numerik menggunakan pendekatan fisik yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σ k_i x_i²)/(Σ m_i x_i²); untuk estimasi mode pertama, 1/ω₁² ≈ Σ(1/ω_ii²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = [1, 0,5], k = 18.000 N·m/rad, dan m = [0,12; 0,30] kg·m², ω_R² = 22.500/0,195 = 115.385 rad²/s², sehingga ω_R ≈ 339,7 rad/s. Latihan: ulangi dengan x₂ = 0,4.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan Rayleigh memberi pemeriksaan kewajaran, bukan pengganti penyelesaian nilai eigen dan validasi model.</p>
  <h4>Keterkaitan</h4><p>Nilai ω_R dibandingkan dengan akar det(K − ω²M) untuk menilai konsistensi model tiga massa.</p>
  <h4>Kesalahan umum</h4><p>Mencampur rpm dengan rad/s saat membandingkan frekuensi membuat hasil silang tampak berbeda secara keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.6</p>
  </details>
  <details>
  <summary><h3>E. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada lini penggiling 11 kW, pemasangan kopling dengan celah aksial keliru mengubah kondisi batas poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan pemasangan dan pencatatan yang menyebabkan model tiga massa tidak mewakili mesin aktual.</p>
  <h4>Poin bahasan</h4><p>Untuk putaran 1.480 rpm, catat posisi aksial, keselarasan, kekencangan baut, dan kondisi elastomer setelah pemasangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan antara susunan aktual di bengkel dan asumsi geometri atau sambungan dalam model.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω = 2πf; konversi 1.480 rpm menjadi f = 1.480/60 = 24,67 Hz sebelum membandingkan frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tachometer menunjukkan 1.480 rpm, maka f = 1.480/60 = 24,67 Hz dan ω = 2π(24,67) ≈ 155,0 rad/s. Latihan: hitung ω untuk 1.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Jalankan uji bertahap hanya setelah keselarasan, pelindung, penguncian baut, dan batas getaran dinyatakan laik.</p>
  <h4>Keterkaitan</h4><p>Data putaran dan getaran lapangan menjadi masukan untuk memperbarui massa, kekakuan, serta redaman model.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kopling kaku padahal elastomernya lunak menyebabkan prediksi frekuensi alami menyimpang dari kondisi nyata.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas jumlah derajat kebebasan yang layak untuk hitungan tangan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Periksa konsistensi matriks massa, kekakuan, dan frekuensi alami pada model dua derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gunakan pemeriksaan silang untuk memastikan hasil hitungan tangan sesuai dengan persamaan karakteristik sistem.</p>
  <h4>Poin bahasan</h4><p>Untuk dua massa terkopel, bandingkan akar determinan dengan frekuensi hasil substitusi ke persamaan gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat kebebasan adalah koordinat independen minimum yang diperlukan untuk menyatakan konfigurasi dinamis mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>det(K − ω²M) = 0; untuk M = 2I dan K = [[300, −100], [−100, 300]], ω₁² = 100 dan ω₂² = 200.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin dua massa, M = 2I kg dan K berdiagonal 300 N/m serta kopling −100 N/m menghasilkan ω₁ = 10 rad/s dan ω₂ = 14,14 rad/s; substitusi memberi determinan nol. Latihan: ulangi untuk K berd diagonal 500 N/m.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan manual praktis untuk dua atau tiga koordinat, tetapi cepat rawan salah saat ekspansi determinan makin panjang.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang ini menjadi dasar memilih jumlah koordinat yang tetap dapat diverifikasi tanpa perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah menyamakan akar ω² dengan frekuensi ω atau mengabaikan satuan rad/s.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.4</p>
  </details>
  <details>
  <summary><h3>B. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kasus rangka dudukan motor memperlihatkan dampak salah menyederhanakan koordinat dan kekakuan sambungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kenali kesalahan pemodelan yang membuat hitungan manual tidak mewakili perilaku mesin terpasang.</p>
  <h4>Poin bahasan</h4><p>Periksa apakah bantalan, baut, dan rangka memberi kelenturan yang menambah koordinat dinamis signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat dinamis signifikan ialah gerak independen yang memengaruhi respons dalam rentang frekuensi kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m); untuk m = 12 kg dan k = 48.000 N/m, ωₙ = 63,25 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan motor 12 kg dengan kekakuan efektif 48.000 N/m memiliki ωₙ = √(48.000/12) = 63,25 rad/s; mengunci kelenturan dudukan dapat menghilangkan mode ini. Latihan: hitung ωₙ jika k turun menjadi 36.000 N/m.</p>
  <h4>Batas Cakupan</h4><p>Model satu koordinat hanya layak jika gerak dudukan terpisah cukup jauh dari mode motor dan rangka.</p>
  <h4>Keterkaitan</h4><p>Kesalahan pengabaian kelenturan bengkel mendorong penambahan koordinat sebelum menetapkan batas hitungan tangan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap baut kaku sempurna tanpa menilai kondisi sambungan, prategang, dan kekakuan rangka.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>C. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan model untuk kompresor tiga tingkat perlu menimbang akurasi mode dan beban kerja perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tetapkan jumlah koordinat yang cukup untuk keputusan desain tanpa membuat hitungan manual tidak terkendali.</p>
  <h4>Poin bahasan</h4><p>Pertahankan koordinat yang dominan pada mode sasaran dan dokumentasikan koordinat yang sengaja diabaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Model tereduksi adalah model dengan koordinat lebih sedikit yang tetap mempertahankan respons penting bagi keputusan desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>ω_R² = (Σkᵢxᵢ²)/(Σmᵢxᵢ²); hasil Rayleigh memberi estimasi frekuensi untuk bentuk asumsi x.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor dengan k₁ = 20 kN/m, k₂ = 30 kN/m, m₁ = 10 kg, m₂ = 15 kg, dan x = [1, 1], ω_R = √(50.000/25) = 44,72 rad/s. Latihan: evaluasi x = [1, 0,5].</p>
  <h4>Batas Cakupan</h4><p>Pilih model dua koordinat bila dua mode pertama mengendalikan desain dan galat estimasi dapat diterima.</p>
  <h4>Keterkaitan</h4><p>Keputusan reduksi menghubungkan pemeriksaan silang, sasaran desain, dan keterbatasan waktu hitung manual.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi koordinat hanya demi kemudahan dapat membuang mode yang berimpit dengan frekuensi operasi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>D. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi konsisten mencegah tertukarnya massa rotor dan kekakuan poros pada model dua koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Nyatakan koordinat, matriks, dan satuan secara seragam agar pemeriksaan hitungan dapat diulang.</p>
  <h4>Poin bahasan</h4><p>Gunakan m dalam kg, k dalam N/m, x dalam m, ω dalam rad/s, serta M dan K sesuai urutan koordinat.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah matriks massa, K matriks kekakuan, x vektor perpindahan, dan ω frekuensi sudut alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mẍ + Kx = 0; dimensi K/M = s⁻² sehingga √(K/M) berdimensi rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rotor dua koordinat, m₁ = 8 kg dan k₁ = 32.000 N/m memberi ω₁ = √(32.000/8) = 63,25 rad/s; satuan rasio k₁/m₁ ialah s⁻². Latihan: tulis satuan M dan K.</p>
  <h4>Batas Cakupan</h4><p>Notasi skalar cukup untuk satu koordinat, sedangkan dua koordinat atau lebih memerlukan indeks dan urutan matriks.</p>
  <h4>Keterkaitan</h4><p>Notasi dan satuan yang tertib memudahkan pembandingan hasil hitungan tangan dengan pengukuran bengkel.</p>
  <h4>Kesalahan umum</h4><p>Hindari mencampur frekuensi Hz dengan frekuensi sudut rad/s tanpa faktor 2π.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018 Klausul 2.2</p>
  </details>
  <details>
  <summary><h3>E. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Model meja uji pompa memakai persamaan eigen dengan asumsi getaran kecil dan kekakuan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Terapkan persamaan kerja dengan batas asumsi yang jelas sebelum menyimpulkan jumlah koordinat yang layak.</p>
  <h4>Poin bahasan</h4><p>Persamaan matriks berlaku untuk sistem linear tak teredam atau analisis frekuensi alami dengan redaman diabaikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode alami adalah bentuk gerak bebas yang berosilasi pada frekuensi alami tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>det(K − ω²M) = 0; bentuk mode memenuhi (K − ω²M)φ = 0 dengan φ ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja pompa dua koordinat dengan M = 5I kg dan K = [[250, −50], [−50, 250]] N/m memberi ω₁² = 40 dan ω₂² = 60, sehingga ω₁ = 6,32 rad/s. Latihan: periksa determinan pada ω² = 40.</p>
  <h4>Batas Cakupan</h4><p>Asumsi linear tidak layak bila celah, gesekan kering, atau kelonggaran sambungan mendominasi respons.</p>
  <h4>Keterkaitan</h4><p>Persamaan eigen membantu menilai kapan sistem kecil masih dapat dihitung dan diverifikasi secara manual.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan persamaan linear tanpa menyebut redaman yang diabaikan dan rentang amplitudo model.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 5.3</p>
  </details>
  <details>
  <summary><h3>F. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Prosedur berikut memakai model dua massa pada rel untuk menunjukkan urutan kerja manual yang dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Susun hitungan dari pemilihan koordinat hingga verifikasi akar agar kesalahan aljabar mudah ditemukan.</p>
  <h4>Poin bahasan</h4><p>Tentukan koordinat, susun M dan K, bentuk determinan, cari akar ω², lalu cek satuan dan substitusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung ialah urutan operasi yang menjaga hubungan antara model fisik, persamaan, dan hasil numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk M = diag(3, 3) kg dan K = [[600, −150], [−150, 600]] N/m, det(K − ω²M) = (600 − 3ω²)² − 22.500 = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rel dua massa 3 kg, determinan memberi 3ω² = 450 atau 750, maka ω₁ = √150 ≈ 12,25 rad/s dan ω₂ = √250 ≈ 15,81 rad/s; substitusi kedua akar memenuhi persamaan. Latihan: hitung periode T₁ = 2π/ω₁.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini praktis untuk matriks kecil; gunakan komputasi saat banyak koordinat membuat ekspansi dan verifikasi tidak efisien.</p>
  <h4>Keterkaitan</h4><p>Urutan langkah menyediakan jejak audit untuk keputusan batas jumlah derajat kebebasan yang dihitung tangan.</p>
  <h4>Kesalahan umum</h4><p>Pastikan determinan dikembangkan lengkap dan setiap akar ω² bernilai positif untuk sistem stabil.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
</details>
