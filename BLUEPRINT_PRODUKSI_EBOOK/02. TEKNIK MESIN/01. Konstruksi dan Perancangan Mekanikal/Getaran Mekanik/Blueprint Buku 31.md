<h1>Bentuk Mode: Analisis Modal, Superposisi Modal, dan Pengujian Modal</h1>

<h2>Daftar Bab Buku 31</h2>

<p><strong>Batas Cakupan:</strong> Ortogonalitas bentuk modus; superposisi modal dan decoupling persamaan; analisis modal eksperimental: palu impak, sensor akselerometer, dan fungsi respons frekuensi (FRF); estimasi parameter modal (frekuensi, redaman, mode shape); validasi model getaran terhadap pengukuran. TIDAK membahas operational modal analysis (OMA) (belum dialokasikan, kandidat buku baru), analisis modal berbasis FEA (disebut sebagai alat pembanding; prosedur dan validasinya milik Buku 23, Konstruksi dan Perancangan Mekanikal), dan tidak membahas pengujian struktur sipil skala besar (di luar 12 bidang: bidang 10 TEKNIK SIPIL).</p>

<details>
<summary><h2>Bab 1: Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan syarat ortogonalitas modus, cara menghitungnya, membaca hasil, dan mengenali batas penerapan pada sistem getaran linear.</p>
  <details>
  <summary><h3>A. Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Ortogonalitas massa dan kekakuan berlaku untuk modus berbeda pada sistem linear dengan matriks simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan syarat φᵢᵀMφⱼ=0 dan φᵢᵀKφⱼ=0 untuk modus berbeda dalam model getaran linear.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan mesin dua derajat kebebasan, matriks M dan K simetris menghasilkan hasil kali silang modus yang bernilai nol.</p>
  <h4>Definisi &amp; notasi</h4><p>M menyatakan matriks massa dalam kg, K matriks kekakuan dalam N/m, φ bentuk modus tak berdimensi, dan superskrip T berarti transpose.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk i≠j, hitung φᵢᵀMφⱼ dan φᵢᵀKφⱼ; keduanya nol bila modus eigen berbeda pada sistem konservatif linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M=4,8I kg, K=[[10000,-2000],[-2000,10000]] N/m, φ₁=[1,1]ᵀ dan φ₂=[1,-1]ᵀ, diperoleh φ₁ᵀMφ₂=0,00 kg dan φ₁ᵀKφ₂=0,00 N/m. Latihan: verifikasi kedua hasil.</p>
  <h4>Batas Cakupan</h4><p>Asumsi berlaku untuk sistem linear tak teredam dengan M dan K simetris; bukan prosedur OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Ortogonalitas menjadi dasar pemisahan persamaan modal dan perhitungan massa serta kekakuan modal pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ortogonalitas tetap tepat ketika kekakuan berubah terhadap amplitudo atau matriks sistem tidak simetris.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>B. Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan dilakukan dengan membentuk hasil kali matriks, bukan sekadar membandingkan gambar modus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung hasil kali silang massa dan kekakuan untuk dua vektor modus serta memeriksa satuan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Contoh dudukan pompa dua derajat kebebasan memakai massa 5,2 kg per koordinat dan modus berlawanan arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk modus φᵢ dan φⱼ, massa modal silang φᵢᵀMφⱼ bersatuan kg, sedangkan kekakuan modal silang φᵢᵀKφⱼ bersatuan N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun φᵢᵀ, kalikan dengan M lalu φⱼ, ulangi memakai K, dan catat satuan serta nilai silang sebelum menyimpulkan ortogonalitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil M=5,2I kg dan φ₁=[1,1]ᵀ, φ₂=[1,-1]ᵀ. Hasilnya Mφ₂=[5,2,-5,2]ᵀ kg dan φ₁ᵀMφ₂=5,2−5,2=0,00 kg. Latihan: hitung massa modal φ₁ᵀMφ₁.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini berlaku bagi matriks massa konsisten atau terkumpul yang simetris; tidak menggantikan analisis OMA ataupun prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hasil hitung silang mendukung pembentukan koordinat modal sebelum respons tiap modus dihitung secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan transpose vektor atau menjumlahkan elemen matriks tanpa mengikuti urutan perkalian yang benar.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Tabel hasil kali modal silang membantu membedakan ortogonalitas matematis dari selisih akibat pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan entri silang matriks modal dan menentukan apakah nilainya nol secara numerik dalam toleransi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin 4,6 kg per koordinat, tabel silang menunjukkan entri di luar diagonal yang mendekati nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Entri Gᵢⱼ=φᵢᵀMφⱼ bersatuan kg; entri Hᵢⱼ=φᵢᵀKφⱼ bersatuan N/m dan indeks i,j menandai pasangan modus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk G=ΦᵀMΦ dan H=ΦᵀKΦ, lalu periksa entri di luar diagonal relatif terhadap skala entri diagonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=4,6I kg dan Φ dengan kolom [1,1]ᵀ serta [1,-1]ᵀ, G=[[9,2,0],[0,9,2]] kg. Entri silang nol pada tabel; Latihan: jelaskan arti entri diagonal.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan tabel mengasumsikan normalisasi modus diketahui; grafik pengukuran tidak dengan sendirinya membuktikan validitas model FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Matriks modal diagonal menjadi acuan saat modal massa dan frekuensi alami dibandingkan pada analisis berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menyebut nilai kecil sebagai nol eksak tanpa menyatakan pembulatan, normalisasi, atau toleransi perhitungan.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>D. Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan batas numerik perlu memakai skala relatif agar kesimpulan tidak bergantung pada satuan atau normalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio silang terhadap entri diagonal dan melaporkan toleransi pemeriksaan tanpa menyamakannya dengan faktor keamanan struktur.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan kompresor 5,4 kg per koordinat, hasil silang diperiksa relatif terhadap massa modal diagonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio silang ρᵢⱼ=|Gᵢⱼ|/√(|GᵢᵢGⱼⱼ|) tak berdimensi; G adalah matriks massa modal dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ρᵢⱼ, tetapkan toleransi numerik sesuai ketelitian data, lalu tandai entri yang melampaui toleransi untuk pemeriksaan ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Gᵢᵢ=10,8 kg, Gⱼⱼ=10,8 kg, dan Gᵢⱼ=0,054 kg, ρᵢⱼ=0,054/√116,64=0,005 atau 0,50%. Latihan: bandingkan dengan toleransi 1,00%.</p>
  <h4>Batas Cakupan</h4><p>Toleransi ini menilai ortogonalitas numerik, bukan faktor keamanan komponen; tidak menetapkan kriteria desain FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Rasio silang membantu menilai mutu bentuk modus sebelum parameter frekuensi dan redaman dievaluasi.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan ambang ortogonalitas numerik sebagai faktor keamanan terhadap kegagalan mekanis.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>E. Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan koordinat, pembulatan, dan data matriks dapat membuat hasil silang tampak tidak ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan kesalahan tanda pada bentuk modus dengan menghitung ulang hasil kali silang massa secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Pada rumah bantalan 5,5 kg per koordinat, perubahan tanda kecil pada komponen modus mengubah hasil silang dari nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Komponen φ tak berdimensi menyatakan amplitudo relatif; penyimpangan silang massa tetap bersatuan kg setelah dikalikan M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa urutan koordinat, tanda komponen, simetri M dan K, lalu hitung ulang φᵢᵀMφⱼ sebelum menerima hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M=5,5I kg, φ₁=[1,1]ᵀ dan φ₂=[1,-0,98]ᵀ, diperoleh φ₁ᵀMφ₂=5,5(1−0,98)=0,11 kg, bukan nol. Latihan: cek letak selisih tanda.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku pada pasangan modus model linear; bukan metode OMA dan bukan validasi prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kegagalan ortogonalitas dapat merambat ke decoupling persamaan dan estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Mencampur urutan sensor atau koordinat sehingga komponen dua bentuk modus tidak lagi saling berpadanan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>F. Ortogonalitas Bentuk Modus terhadap Matriks Massa dan Kekakuan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Data komponen terpilih mengubah matriks massa dan dapat mengubah pemeriksaan ortogonalitas bentuk modus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dampak massa komponen katalog yang berbeda pada hasil kali silang sebelum memperbarui model getaran.</p>
  <h4>Poin bahasan</h4><p>Dua bantalan katalog dengan massa berbeda pada dudukan mesin dapat membuat matriks massa tidak lagi seimbang.</p>
  <h4>Definisi &amp; notasi</h4><p>M=diag(m₁,m₂) menyatakan massa terkumpul dalam kg; φ₁ dan φ₂ adalah vektor bentuk modus tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan massa tiap komponen pada koordinatnya, lalu hitung φ₁ᵀMφ₂ dan evaluasi ulang modus jika hasil silang tidak memenuhi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=diag(4,9;5,1) kg, φ₁=[1,1]ᵀ dan φ₂=[1,-1]ᵀ, diperoleh φ₁ᵀMφ₂=4,9−5,1=−0,20 kg. Latihan: tentukan apakah massa seimbang.</p>
  <h4>Batas Cakupan</h4><p>Gunakan massa katalog sebagai masukan model linear saja; pemilihan ini bukan prosedur FEA Buku 23 dan tidak mencakup struktur sipil besar.</p>
  <h4>Keterkaitan</h4><p>Pembaruan massa komponen memengaruhi bentuk modus, frekuensi alami, dan perbandingan model dengan pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan massa komponen katalog tanpa memetakan lokasinya ke koordinat model yang sesuai.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penyusunan respons sistem banyak derajat kebebasan dari kontribusi modal, pemeriksaan hasil, serta batas penerapannya.</p>
  <details>
  <summary><h3>A. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan batas respons dan faktor keamanan sebelum hasil superposisi modal dipakai untuk menilai rancangan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung faktor keamanan simpangan dari respons modal puncak dan membandingkannya dengan batas kerja yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan kompresor, gabungkan respons tiga mode dan bandingkan simpangan puncak hasilnya dengan batas celah 9,5 mm.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan respons x diukur dalam meter, batas kerja x_b dalam meter, dan faktor keamanan n adalah rasio x_b terhadap x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung x sebagai jumlah respons modal bertanda pada titik ukur, lalu tentukan n = x_b/|x|; terima rancangan bila n memenuhi kriteria.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan bermassa 7,6 kg, respons modal puncak 6,00 mm dan batas simpangan 9,00 mm memberi n = 9,00/6,00 = 1,50 tanpa satuan. Latihan: nilai kelayakan bila syarat n minimal 1,40.</p>
  <h4>Batas Cakupan</h4><p>Kriteria berlaku untuk respons getaran mesin dalam domain linier, bukan analisis operasional OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Batas simpangan perlu dibaca bersama frekuensi alami dan redaman yang diperoleh dari estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai simpangan satu mode sebagai respons total ketika kontribusi mode lain masih berarti.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>B. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kenali kegagalan superposisi akibat mode terlewat, koordinat tidak konsisten, atau tanda kontribusi modal yang keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi kontribusi mode yang terabaikan dengan menghitung galat respons relatif terhadap jumlah kontribusi terukur.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin berputar, periksa tiga kontribusi simpangan modal saat frekuensi eksitasi melewati resonansi dekat bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi modal x_r dinyatakan dalam meter, indeks r menandai mode, dan galat relatif e adalah rasio kontribusi terabaikan terhadap respons total.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan koordinat modal dengan tanda dan faktor partisipasi yang benar, kemudian hitung e = |x_terlewat|/|x_total| × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga kontribusi pada rangka bermassa 8,3 kg ialah 2,70 mm, 1,20 mm, dan 0,60 mm; total 4,50 mm, sehingga mengabaikan mode ketiga memberi galat 0,60/4,50 × 100% = 13,33%. Latihan: tentukan galat bila mode kedua terlewat.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mengasumsikan sistem linier dengan bentuk modus konsisten dan tidak mencakup OMA maupun validasi prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan mode terlewat melengkapi kriteria batas aman dan memerlukan bentuk modus serta frekuensi modal yang memadai.</p>
  <h4>Kesalahan umum</h4><p>Jangan menjumlahkan besar kontribusi saja karena tanda koordinat modal menentukan interferensi respons.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>C. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Gunakan parameter katalog komponen yang relevan sebagai masukan model, lalu periksa pengaruhnya pada respons modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung frekuensi alami dari massa dan kekakuan komponen katalog serta membandingkannya dengan rentang operasi mesin.</p>
  <h4>Poin bahasan</h4><p>Pilih dudukan elastomer katalog untuk unit pompa 9,2 kg dengan kekakuan dinamis yang sesuai pada frekuensi kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa modal efektif m dinyatakan dalam kilogram, kekakuan k dalam newton per meter, dan frekuensi alami f dalam hertz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan satu mode, hitung f = √(k/m)/(2π), lalu cocokkan frekuensi hasil dengan rentang eksitasi dan respons yang disyaratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan pompa bermassa 9,2 kg memiliki kekakuan katalog 18.000 N/m; f = √(18.000/9,2)/(2π) = 7,04 Hz setelah pembulatan dua desimal. Latihan: bandingkan hasil dengan eksitasi 6,80 Hz.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog dipakai sebagai parameter model mesin linier, bukan sebagai prosedur validasi FEA Buku 23 atau analisis OMA.</p>
  <h4>Keterkaitan</h4><p>Perubahan kekakuan komponen menggeser frekuensi alami dan dapat mengubah kontribusi modal pada respons total.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan kekakuan statis katalog dengan kekakuan dinamis tanpa memeriksa kondisi pengukuran pabrikan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2.4</p>
  </details>
  <details>
  <summary><h3>D. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan sederhana dengan hitungan tangan membantu mendeteksi kesalahan skala, satuan, dan frekuensi pada hasil modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa frekuensi pendekatan satu derajat kebebasan dari massa dan kekakuan efektif sebelum menafsirkan hasil.</p>
  <h4>Poin bahasan</h4><p>Gunakan pemeriksaan tangan pada dudukan motor kecil untuk menguji apakah frekuensi hasil superposisi masuk akal.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa efektif m memakai satuan kilogram, kekakuan efektif k memakai newton per meter, dan frekuensi alami f memakai hertz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa skala dengan f = √(k/m)/(2π), pastikan k/m berdimensi s pangkat minus dua, lalu bandingkan dengan frekuensi modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk motor bermassa 6,4 kg dan kekakuan efektif 12.500 N/m, f = √(12.500/6,4)/(2π) = 7,03 Hz setelah pembulatan dua desimal. Latihan: periksa perubahan f jika kekakuan naik 8%.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini adalah pendekatan sistem linier sederhana, bukan pengganti pengujian eksperimental atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hitungan tangan memeriksa kewajaran frekuensi sebelum frekuensi, redaman, dan bentuk modus divalidasi bersama.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan kekakuan dalam kN/m seolah-olah nilainya sudah dalam N/m.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.2</p>
  </details>
  <details>
  <summary><h3>E. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan pengukuran dan pemasangan yang kurang cermat dapat membuat superposisi modal menghasilkan tafsiran keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menemukan kesalahan koordinat, pemasangan sensor, dan pengabaian redaman melalui pemeriksaan respons terukur.</p>
  <h4>Poin bahasan</h4><p>Pada uji palu impak rangka mesin, pastikan arah sensor dan titik pukul konsisten agar tanda serta amplitudo FRF dapat ditafsirkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ tidak berdimensi, frekuensi alami f dinyatakan dalam hertz, dan fungsi respons frekuensi FRF menghubungkan gaya dengan respons.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan titik dan arah ukur, rekam gaya serta percepatan, hitung FRF, lalu cocokkan puncak resonansi dan redaman dengan model modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada massa efektif 10,6 kg, redaman kritis c_c = 2√(km) dengan k = 14.400 N/m ialah 781,38 N·s/m; jika c = 31,24 N·s/m, ζ = c/c_c = 0,04. Latihan: jelaskan dampak mengabaikan redaman.</p>
  <h4>Batas Cakupan</h4><p>Uji yang dibahas memakai eksitasi palu terkontrol pada mesin, bukan OMA, pengujian struktur sipil besar, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>FRF hasil uji membantu mengestimasi frekuensi dan redaman yang menentukan besarnya respons modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasang akselerometer longgar karena resonansi sensor dapat disangka sebagai mode struktur.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 4.2</p>
  </details>
  <details>
  <summary><h3>F. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan desain akhir perlu didukung respons gabungan, batas operasi, dan alasan teknis yang dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memutuskan menerima atau mengubah rancangan berdasarkan respons modal, batas simpangan, dan jarak dari resonansi.</p>
  <h4>Poin bahasan</h4><p>Untuk rangka kipas industri, bandingkan respons puncak hasil superposisi dengan celah minimum dan rentang putaran kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Respons puncak x memakai meter, batas yang diizinkan x_b memakai meter, dan rasio margin n adalah x_b dibagi nilai mutlak x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan kontribusi modal, hitung n = x_b/|x|, lalu dokumentasikan keputusan beserta mode dominan dan perubahan desain yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka kipas bermassa 11,8 kg menunjukkan respons gabungan 4,20 mm terhadap batas 8,40 mm; n = 8,40/4,20 = 2,00. Latihan: tentukan keputusan jika syarat minimum n adalah 1,60.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berlaku untuk kondisi operasi dan model linier yang dinilai, bukan validasi FEA Buku 23 atau OMA.</p>
  <h4>Keterkaitan</h4><p>Keputusan akhir merangkum pemeriksaan mode, parameter modal, dan hasil validasi terhadap pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyetujui rancangan hanya karena frekuensi alami berada di luar frekuensi putar nominal.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.4</p>
  </details>
  <details>
  <summary><h3>G. Superposisi Modal untuk Respon Sistem Banyak Derajat Kebebasan: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi dan satuan yang konsisten mencegah salah tafsir ketika persamaan modal diterapkan pada sistem mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca membedakan besaran modal utama beserta simbol dan satuan SI dalam persamaan gerak sistem banyak derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>Terapkan notasi konsisten pada model gearbox bermassa tereduksi saat mencatat massa, kekakuan, redaman, dan koordinat modal.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa m memakai kilogram, kekakuan k newton per meter, redaman c newton sekon per meter, dan frekuensi sudut ω radian per sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan Mq̈ + Cq̇ + Kq = f(t), lalu periksa kesesuaian satuan setiap suku sebagai newton sebelum melakukan transformasi modal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model gearbox bermassa 13,1 kg dengan k = 16.900 N/m, ω = √(k/m) = 35,92 rad/s dan f = ω/(2π) = 5,72 Hz. Latihan: nyatakan dimensi k dari persamaan gerak.</p>
  <h4>Batas Cakupan</h4><p>Notasi berlaku untuk model mekanik linier dan satuan SI, tanpa pembahasan OMA atau prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Notasi seragam mendukung ortogonalitas bentuk modus, decoupling persamaan, dan perbandingan hasil uji modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur frekuensi sudut dalam radian per sekon dengan frekuensi dalam hertz.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 5.1</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Pemisahan (Decoupling) Persamaan Gerak melalui Koordinat Modal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan modal terpisah, memeriksa penerapannya, dan menetapkan asumsi serta notasi untuk sistem getaran linear.</p>
  <details>
  <summary><h3>A. Pemisahan (Decoupling) Persamaan Gerak melalui Koordinat Modal: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan silang memastikan transformasi modal menghasilkan persamaan terpisah yang konsisten dengan hitungan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa frekuensi alami dan perpindahan statis satu koordinat modal dengan galat hitung kurang dari 1 persen.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan motor bermassa modal 12 kg dengan kekakuan modal 30.000 N/m, cocokkan hasil transformasi dengan respons statis.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah massa modal dalam kg, K kekakuan modal dalam N/m, q koordinat modal dalam m, dan ω frekuensi sudut dalam rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω=√(K/M), lalu untuk gaya modal Q, periksa hasil statis q=Q/K dengan memasukkan kembali Kq=Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=12 kg, K=30.000 N/m, dan Q=90 N, ω=√(30.000/12)=50,00 rad/s dan q=90/30.000=0,00300 m; cek Kq=90 N. Latihan: ulangi cek dengan Q=75 N.</p>
  <h4>Batas Cakupan</h4><p>Anggap sistem linear dengan parameter tetap dan massa modal terhitung; ini bukan analisis OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menerapkan ortogonalitas bentuk modus yang menjadi dasar pemisahan persamaan pada bab ini.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur massa fisik dengan massa modal tanpa memperhatikan normalisasi bentuk modus yang digunakan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan (Decoupling) Persamaan Gerak melalui Koordinat Modal: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan unit, normalisasi, dan redaman dapat merusak pemisahan modal saat hasil hitung diterapkan di bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan akibat penghilangan redaman dengan menghitung rasio redaman dan frekuensi alami untuk satu sistem.</p>
  <h4>Poin bahasan</h4><p>Pada rangka uji kipas bermassa modal 10 kg, kekakuan 19.600 N/m, dan redaman 28 N·s/m, nilai rasio redaman sebelum membuat prediksi.</p>
  <h4>Definisi &amp; notasi</h4><p>C adalah redaman modal dalam N·s/m, ωn=√(K/M) dalam rad/s, dan ζ=C/(2√(KM)) adalah rasio redaman tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan M, K, dan C ke ωn=√(K/M) serta ζ=C/(2√(KM)); pertahankan satuan konsisten sebelum membandingkan respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=10 kg, K=19.600 N/m, dan C=28 N·s/m, ωn=√1.960=44,27 rad/s; √(KM)=442,72 dan ζ=28/885,44=0,03162. Latihan: tentukan pengaruh jika C diabaikan.</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku untuk satu modus linear dengan redaman modal; tidak mencakup OMA, dan FEA Buku 23 hanya menjadi pembanding.</p>
  <h4>Keterkaitan</h4><p>Nilai redaman modal yang benar diperlukan untuk menghitung respons tiap modus setelah persamaan gerak dipisahkan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan C dalam N·s/m dengan ζ tanpa membaginya dengan dua kali akar hasil kali massa dan kekakuan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan (Decoupling) Persamaan Gerak melalui Koordinat Modal: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan memakai koordinat modal harus didasarkan pada keterpisahan persamaan serta kecukupan modus untuk respons yang ditinjau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan gaya modal dan kekakuan modal untuk menetapkan perpindahan statis serta alasan pemakaian satu modus.</p>
  <h4>Poin bahasan</h4><p>Untuk meja uji pompa dengan M=8 kg dan K=18.000 N/m, gaya modal 54 N menghasilkan perpindahan yang dapat diperiksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Q adalah gaya modal dalam N, q perpindahan modal dalam m, dan M serta K masing-masing berm satuan kg dan N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk respons statis satu modus, gunakan Kq=Q, sehingga q=Q/K; nyatakan bahwa modus lain diabaikan sebagai asumsi model.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M=8 kg, K=18.000 N/m, dan Q=54 N, ω=√2.250=47,43 rad/s dan q=54/18.000=0,00300 m; Kq=54 N. Latihan: nilai apakah satu modus cukup untuk tujuan ukur.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini berlaku pada model linear dan beban yang diproyeksikan ke modus terpilih, bukan validasi FEA Buku 23 atau OMA.</p>
  <h4>Keterkaitan</h4><p>Pemilihan modus menghubungkan bentuk modus dan frekuensi alami dengan respons yang hendak divalidasi melalui pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih satu modus hanya karena frekuensinya paling rendah tanpa menilai kontribusi modus pada respons sasaran.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan (Decoupling) Persamaan Gerak melalui Koordinat Modal: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi yang konsisten mencegah kekeliruan dimensi saat massa, kekakuan, gaya, dan koordinat modal ditransformasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan satuan massa modal, kekakuan modal, gaya modal, dan koordinat modal pada contoh sistem satu modus.</p>
  <h4>Poin bahasan</h4><p>Pada unit uji kompresor bermassa modal 15 kg dan kekakuan modal 24.000 N/m, periksa dimensi hasil respons terhadap gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>M bermassa modal dalam kg, K berkekakuan modal dalam N/m, Q bergaya modal dalam N, dan q berkoordinat modal dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan Mq̈+Kq=Q; pemeriksaan dimensi memberi kg·m/s²=N dan (N/m)m=N pada kedua suku.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=15 kg, K=24.000 N/m, dan Q=48 N, ω=√1.600=40,00 rad/s serta q=48/24.000=0,00200 m; kedua suku statis bernilai 48 N. Latihan: periksa satuan ω.</p>
  <h4>Batas Cakupan</h4><p>Satuan ini memakai koordinat modal berdimensi panjang dan normalisasi yang dinyatakan; tidak menetapkan format keluaran FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Notasi M, K, Q, dan q digunakan kembali saat menyusun persamaan modal terpisah dan membandingkannya dengan data.</p>
  <h4>Kesalahan umum</h4><p>Jangan memberi q satuan tanpa menyatakan normalisasi bentuk modus, sebab koordinat modal dapat bergantung pada pilihan normalisasi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.2</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan (Decoupling) Persamaan Gerak melalui Koordinat Modal: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kerja menunjukkan bagaimana ortogonalitas massa dan kekakuan menghasilkan persamaan modal yang dapat diselesaikan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan persamaan gerak modal satu modus dan memeriksa hasil respons statis dari data yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan generator dengan M=9 kg, K=18.225 N/m, dan gaya modal 81 N, gunakan persamaan kerja tanpa kopling antarmodus.</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah massa modal dalam kg, K kekakuan modal dalam N/m, C redaman modal dalam N·s/m, dan Q gaya modal dalam N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan modalnya Mq̈+Cq̇+Kq=Q; untuk keadaan statis, turunkan q̇=q̈=0 sehingga q=Q/K.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M=9 kg, K=18.225 N/m, dan Q=81 N, ω=√2.025=45,00 rad/s serta q=81/18.225=0,00444 m; Kq=81,00 N. Latihan: jelaskan asumsi keadaan statis.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk sistem linear dengan modus ortogonal dan parameter tetap; tidak meliputi OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini menggabungkan notasi subbab D dengan pemisahan modal yang dibangun dari ortogonalitas bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghapus suku inersia dan redaman pada respons dinamis; penghapusannya hanya sah pada keadaan statis.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 6.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Analisis Modal Eksperimental: Palu Impak dan Akselerometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran respons akibat palu impak, estimasi parameter modal, pemeriksaan mutu data, dan batas penerapan hasil pada mesin.</p>
  <details>
  <summary><h3>A. Analisis Modal Eksperimental: Palu Impak dan Akselerometer: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Kenali besaran, satuan SI, dan arah pengukuran agar data gaya serta respons mesin dapat dibandingkan secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan satuan massa, kekakuan, frekuensi, gaya, dan percepatan untuk satu pengujian mesin sebelum menghitung frekuensi alami.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan motor bermassa 12 kg dengan kekakuan 19.200 N/m, bedakan frekuensi dalam Hz dari frekuensi sudut dalam rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa m bersatuan kg, kekakuan k bersatuan N/m, gaya F bersatuan N, percepatan a bersatuan m/s², dan frekuensi f bersatuan Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model satu derajat kebebasan, hitung frekuensi alami f_n = √(k/m)/(2π); pastikan k/m bersatuan s⁻² sebelum mengambil akar.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 12 kg dan k = 19.200 N/m, √(k/m) = √1.600 = 40 rad/s; f_n = 40/(2π) = 6,37 Hz. Latihan: ubah 6,37 Hz menjadi rad/s.</p>
  <h4>Batas Cakupan</h4><p>Notasi berlaku untuk pengujian getaran mesin linear; tidak mencakup OMA atau prosedur dan validasi FEA pada Buku 23.</p>
  <h4>Keterkaitan</h4><p>Keseragaman satuan menjadi dasar estimasi frekuensi, redaman, dan bentuk modus pada pembahasan parameter modal berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur frekuensi dalam Hz dengan frekuensi sudut dalam rad/s saat menyusun tabel atau menghitung respons.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2.1</p>
  </details>
  <details>
  <summary><h3>B. Analisis Modal Eksperimental: Palu Impak dan Akselerometer: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pahami hubungan gaya masukan dan respons terukur, serta asumsi linearitas dan kestabilan yang mendasari fungsi respons frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi respons frekuensi sebagai rasio respons terhadap gaya dan menyebutkan dua asumsi dasar pengukuran.</p>
  <h4>Poin bahasan</h4><p>Pada rumah bantalan mesin, pukulan 80 N menghasilkan percepatan 2 m/s²; rasio respons ini memberi inertans terukur pada titik uji.</p>
  <h4>Definisi &amp; notasi</h4><p>F(ω) menyatakan gaya dalam N, A(ω) percepatan dalam m/s², dan H_a(ω) inertans dalam m/s²/N pada frekuensi sudut ω.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung inertans H_a(ω) = A(ω)/F(ω) pada frekuensi yang sama; interpretasi modal mengasumsikan sistem linear dan parameter tidak berubah selama uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya impak 80 N menghasilkan percepatan 2 m/s² pada satu frekuensi; H_a = 2/80 = 0,03 m/s²/N setelah pembulatan dua desimal. Latihan: tentukan H_a untuk gaya 100 N.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk respons mesin linear yang diuji dengan gaya terukur; bukan OMA, dan bukan prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Fungsi respons frekuensi menghubungkan gaya impak dengan puncak resonansi yang dipakai untuk mengestimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan membagi respons pada satu frekuensi dengan gaya pada frekuensi lain atau menganggap rasio itu selalu konstan.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 2.2</p>
  </details>
  <details>
  <summary><h3>C. Analisis Modal Eksperimental: Palu Impak dan Akselerometer: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Lakukan pemeriksaan instrumen, pukulan tunggal, akuisisi respons, lalu estimasi parameter dari data yang layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun urutan pengujian dari pemasangan sensor hingga estimasi frekuensi dan redaman dari respons terukur.</p>
  <h4>Poin bahasan</h4><p>Untuk rangka mesin berputar, tetapkan titik pukul dan sensor, ukur gaya serta percepatan, lalu ulangi pukulan untuk menilai konsistensi.</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah periode dalam s, f_n frekuensi alami dalam Hz, δ logaritma decrement tanpa satuan, dan ζ rasio redaman tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari dua amplitudo puncak x₁ dan x₂, hitung δ = ln(x₁/x₂), lalu ζ = δ/√(4π² + δ²); peroleh f_n dari puncak respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk puncak 8 mm dan 4 mm, δ = ln(2) = 0,69 dan ζ = 0,69/√(4π² + 0,69²) = 0,11. Latihan: hitung δ untuk rasio puncak 3.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini berlaku untuk uji impuls terukur pada mesin dengan respons meluruh; tidak mencakup OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Frekuensi dan redaman hasil prosedur ini digunakan untuk menilai puncak FRF serta kecocokan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menghitung decrement dari puncak yang tidak berurutan atau mencampur amplitudo dari kanal pengukuran berbeda.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>D. Analisis Modal Eksperimental: Palu Impak dan Akselerometer: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Baca FRF dengan memperhatikan sumbu, satuan, puncak resonansi, dan koherensi agar estimasi parameter tidak keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi puncak FRF, membaca satuan ordinat, dan membedakan hasil pengukuran yang konsisten dari data meragukan.</p>
  <h4>Poin bahasan</h4><p>Pada grafik FRF dudukan pompa, bandingkan puncak di sekitar resonansi dengan nilai gaya dan percepatan yang dicatat pada tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>H_a adalah inertans dalam m/s²/N, A adalah amplitudo percepatan dalam m/s², dan F adalah amplitudo gaya dalam N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca frekuensi pada sumbu mendatar dan hitung amplitudo inertans H_a = A/F; periksa satuan serta konsistensi puncak antarpukulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabel, A = 3,6 m/s² dan F = 120 N; H_a = 3,6/120 = 0,03 m/s²/N setelah pembulatan dua desimal. Latihan: cari inertans untuk A = 4,5 m/s² dan F = 150 N.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik terbatas pada FRF hasil palu impak dan sensor terkalibrasi; tidak membahas OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Puncak FRF yang terbaca menjadi petunjuk frekuensi alami untuk dibandingkan dengan hasil estimasi modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan resonansi dari puncak grafik tanpa memeriksa skala frekuensi, satuan, dan mutu pengukuran.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 7</p>
  </details>
  <details>
  <summary><h3>E. Analisis Modal Eksperimental: Palu Impak dan Akselerometer: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan batas gaya dan respons sensor sebelum pengujian agar pukulan tidak membahayakan operator maupun perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya maksimum yang diizinkan dari batas percepatan terukur dan faktor keamanan yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada pengujian dudukan kompresor, batas percepatan sensor 5 m/s² dan inertans puncak 0,02 m/s²/N menjadi dasar pembatasan gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>a_batas adalah percepatan maksimum dalam m/s², H_a inertans dalam m/s²/N, F_batas gaya dalam N, dan n faktor keamanan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan F_batas = a_batas/H_a, lalu gaya kerja aman F_aman = F_batas/n; verifikasi batas sensor dan palu sebelum pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan a_batas = 5 m/s² dan H_a = 0,02 m/s²/N, F_batas = 250 N; untuk n = 2, F_aman = 125 N. Latihan: hitung F_aman jika n = 2,5.</p>
  <h4>Batas Cakupan</h4><p>Batas ini adalah pemeriksaan praktis uji mesin dan harus mengikuti spesifikasi alat; tidak mencakup OMA atau FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Batas gaya membantu menjaga mutu data FRF tanpa melampaui rentang sensor atau mengubah kondisi struktur mesin.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai gaya maksimum palu sebagai gaya aman tanpa memeriksa respons terukur dan rentang sensor.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 6</p>
  </details>
  <details>
  <summary><h3>F. Analisis Modal Eksperimental: Palu Impak dan Akselerometer: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kenali pukulan ganda, pemasangan sensor buruk, dan laju pencuplikan tidak memadai sebelum menafsirkan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali tiga sumber data uji yang tidak sah dan menentukan tindakan koreksi sebelum estimasi modal.</p>
  <h4>Poin bahasan</h4><p>Pada mesin berporos, periksa sinyal gaya untuk mendeteksi pukulan ganda serta pastikan pencuplikan mencakup rentang frekuensi uji.</p>
  <h4>Definisi &amp; notasi</h4><p>f_s adalah laju pencuplikan dalam sampel/s atau Hz, f_max frekuensi tertinggi yang dianalisis dalam Hz, dan f_N frekuensi Nyquist dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas Nyquist f_N = f_s/2 dan pastikan f_max < f_N; ulangi akuisisi bila sinyal gaya menunjukkan pukulan ganda.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f_s = 2.048 Hz, maka f_N = 2.048/2 = 1.024 Hz; rentang analisis hingga 800 Hz berada di bawah batas. Latihan: tentukan f_N untuk f_s = 1.600 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku untuk akuisisi palu impak dan akselerometer pada mesin; tidak membahas OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Data bebas kegagalan mendukung estimasi frekuensi, redaman, dan bentuk modus yang dapat dibandingkan dengan pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima FRF dari pukulan ganda, sensor longgar, atau frekuensi analisis di atas batas Nyquist.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 7</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembacaan FRF untuk mengidentifikasi respons resonan, memperkirakan parameter modal, dan mendukung keputusan desain mesin.</p>
  <details>
  <summary><h3>A. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan magnitudo dan fasa FRF pada tabel serta grafik respons mesin terhadap eksitasi harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali puncak resonansi dan perubahan fasa dari FRF dalam rentang frekuensi uji yang ditentukan.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan motor bermassa 16 kg dengan kekakuan 28.000 N/m, grafik memperlihatkan puncak respons di sekitar frekuensi alami.</p>
  <h4>Definisi &amp; notasi</h4><p>FRF receptance H bernilai X/F dalam m/N, dengan X sebagai perpindahan dalam m dan F sebagai gaya dalam N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem tanpa redaman, hitung frekuensi alami f_n = √(k/m)/(2π), lalu bandingkan puncak grafik dengan hasil hitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 16 kg dan k = 28.000 N/m, f_n = √(28.000/16)/(2π) = √1.750/6,283 = 6,66 Hz; receptance statisnya 1/k = 0,0000357 m/N. Latihan: tandai puncak terdekat pada grafik.</p>
  <h4>Batas Cakupan</h4><p>Contoh berlaku untuk sistem linear satu derajat kebebasan; pengukuran FRF dibahas terpisah dari OMA dan prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pembacaan puncak FRF menjadi dasar estimasi frekuensi alami dan redaman modal pada pembahasan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan puncak magnitudo dengan frekuensi alami tanpa mempertimbangkan redaman dan kondisi pengukuran.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan amplitudo respons terukur untuk menilai batas operasi dan margin keselamatan komponen mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung respons resonan dan faktor keamanan terhadap batas perpindahan yang ditetapkan untuk mesin.</p>
  <h4>Poin bahasan</h4><p>Untuk rangka mesin bermassa 19 kg, gaya harmonik 13 N dan batas perpindahan 0,0046 m menjadi skenario pemeriksaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan perpindahan n adalah rasio batas perpindahan x_izin dalam m terhadap amplitudo terhitung x dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada resonansi sistem teredam, hitung x = F/(2ζk), lalu tentukan n = x_izin/x dan pastikan n lebih besar dari satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan F = 13 N, ζ = 0,05, k = 26.000 N/m, dan x_izin = 0,0046 m, x = 13/(2×0,05×26.000) = 0,00500 m; n = 0,0046/0,00500 = 0,92, sehingga batas terlampaui. Latihan: usulkan pengurangan gaya.</p>
  <h4>Batas Cakupan</h4><p>Penilaian ini berlaku untuk respons harmonik linear pada titik ukur; bukan kriteria desain struktur sipil skala besar atau validasi FEA.</p>
  <h4>Keterkaitan</h4><p>Hasil batas aman memanfaatkan estimasi redaman dan magnitudo FRF yang diperoleh dari pengujian modal.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyatakan desain aman hanya dari frekuensi alami tanpa memeriksa amplitudo respons terhadap batas izin.</p>
  <p><strong>Sumber:</strong> Inman (2014), Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan puncak FRF yang berlebihan dengan risiko resonansi dan kegagalan komponen mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi satu kondisi resonansi berisiko dari frekuensi puncak, amplitudo, serta batas operasi mesin.</p>
  <h4>Poin bahasan</h4><p>Pada poros bermassa 21 kg dan kekakuan ekuivalen 31.000 N/m, eksitasi dekat puncak FRF dapat meningkatkan getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio frekuensi r adalah frekuensi eksitasi f dalam Hz dibagi frekuensi alami f_n dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_n = √(k/m)/(2π), lalu r = f/f_n; periksa apakah puncak magnitudo berada dekat r = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 21 kg dan k = 31.000 N/m, f_n = √(31.000/21)/(2π) = √1.476,19/6,283 = 6,12 Hz; eksitasi 6,20 Hz memberi r = 1,01, dekat resonansi. Latihan: tentukan tindakan pencegahan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada mesin dan komponen mekanis dengan respons linear; tidak mencakup pengujian bangunan atau struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Identifikasi mode berisiko mengarahkan pemeriksaan bentuk modus, redaman, dan pemisahan frekuensi operasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan puncak sempit atau perubahan fasa tajam karena keduanya dapat menandai resonansi berbahaya.</p>
  <p><strong>Sumber:</strong> Rao (2018), Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi cara mencocokkan parameter katalog komponen dengan kebutuhan respons dinamis hasil pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih komponen dari katalog dengan membandingkan kekakuan dan frekuensi alaminya terhadap rentang operasi.</p>
  <h4>Poin bahasan</h4><p>Isolator katalog untuk unit bermassa 23 kg perlu diperiksa terhadap rentang operasi 8,40 Hz sebelum dipasang.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan dinamis k dalam N/m menyatakan perubahan gaya per perubahan perpindahan pada kondisi frekuensi yang dicantumkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f_n = √(k/m)/(2π) untuk tiap kandidat, lalu tolak komponen yang frekuensi alaminya terlalu dekat dengan frekuensi operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat isolator memiliki k = 33.000 N/m untuk m = 23 kg; f_n = √(33.000/23)/(2π) = √1.434,78/6,283 = 6,03 Hz, lebih rendah dari operasi 8,40 Hz. Latihan: bandingkan kandidat kedua.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan memakai data katalog dan beban mesin terpasang; tidak menggantikan prosedur validasi FEA yang dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemilihan komponen mengikuti estimasi massa, kekakuan, dan rentang frekuensi dari model modal terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai nilai kekakuan statis katalog sebagai kekakuan dinamis tanpa memeriksa syarat pengujiannya.</p>
  <p><strong>Sumber:</strong> Inman (2014), Bab 7.4</p>
  </details>
  <details>
  <summary><h3>E. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa konsistensi puncak FRF dengan model sederhana dan hitungan tangan berdimensi benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung magnitudo receptance pada satu frekuensi uji dan membandingkannya dengan FRF terukur.</p>
  <h4>Poin bahasan</h4><p>Sistem dudukan bermassa 18 kg, kekakuan 29.000 N/m, dan redaman 120 Ns/m dapat diperiksa pada 5,30 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gaya harmonik, ω = 2πf dalam rad/s dan magnitudo receptance |H| dinyatakan dalam m/N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |H| = 1/√[(k−mω²)²+(cω)²], dengan k dalam N/m, m dalam kg, dan c dalam Ns/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 18 kg, k = 29.000 N/m, c = 120 Ns/m, dan f = 5,30 Hz, ω = 33,30 rad/s; |H| = 1/√[(29.000−18×33,30²)²+(120×33,30)²] = 0,000101 m/N. Latihan: bandingkan dengan tabel FRF.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan memakai model satu derajat kebebasan linear; selisih dengan pengukuran tidak menjadi prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hitungan silang membantu menilai kewajaran parameter massa, kekakuan, dan redaman sebelum estimasi modal lanjutan.</p>
  <h4>Kesalahan umum</h4><p>Hindari mencampur frekuensi dalam Hz dengan kecepatan sudut dalam rad/s pada persamaan FRF.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 2.4</p>
  </details>
  <details>
  <summary><h3>F. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan kesalahan pemasangan sensor, pemukulan, dan pencatatan yang mengubah FRF hasil uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencegah sedikitnya satu kesalahan pengukuran dengan memeriksa sensor, arah gaya, dan mutu koherensi data.</p>
  <h4>Poin bahasan</h4><p>Pada uji palu impak motor 25 kg, arah pukulan dan pemasangan akselerometer harus tetap pada setiap pengulangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koherensi γ² tanpa satuan menunjukkan konsistensi hubungan input gaya dan output respons pada setiap frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasang akselerometer kaku, pukul sekali tanpa pantulan, rekam gaya dan respons serentak, lalu periksa koherensi serta satuan FRF.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 7,20 Hz, gaya terukur 15 N dan percepatan 0,45 m/s² memberi accelerance |H| = 0,45/15 = 0,030 m/s²/N; bila kanal gaya terbalik, nilai dan fasa dapat salah. Latihan: periksa polaritas sensor.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini khusus pengujian eksperimental dengan palu impak dan akselerometer; tidak membahas OMA atau struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Mutu pengukuran FRF menentukan ketepatan estimasi frekuensi, redaman, dan bentuk modus pada bab modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima data dengan pukulan ganda, sensor longgar, atau kanal gaya dan respons yang tidak tersinkron.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 6</p>
  </details>
  <details>
  <summary><h3>G. Fungsi Respon Frekuensi (FRF) dan Pembacaannya pada Grafik Magnitudo Fasa: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun keputusan desain berdasarkan FRF, batas respons, dan hasil pemeriksaan silang pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan satu keputusan desain dengan menyebutkan bukti frekuensi puncak, amplitudo, dan margin terhadap batas.</p>
  <h4>Poin bahasan</h4><p>Unit pompa bermassa 27 kg dengan kekakuan 35.000 N/m dievaluasi terhadap frekuensi operasi dan respons yang diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan puncak X dalam m adalah amplitudo respons pada frekuensi tertentu, sedangkan X_izin menyatakan batas penerimaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan X hasil FRF dengan X_izin, hitung n = X_izin/X, dan pilih perubahan desain bila n kurang dari satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X = 0,0032 m dan X_izin = 0,0048 m, n = 0,0048/0,0032 = 1,50; desain memenuhi batas perpindahan dengan margin 50,00%. Latihan: jelaskan apakah perubahan desain tetap diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berlaku bagi mesin yang diuji dalam konfigurasi dan kondisi operasi tercatat; FEA Buku 23 hanya dapat menjadi pembanding.</p>
  <h4>Keterkaitan</h4><p>Keputusan akhir merangkum hasil pembacaan FRF, estimasi parameter modal, dan validasi terhadap pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyetujui desain hanya dari satu kurva tanpa mencatat konfigurasi, rentang frekuensi, dan ketidakpastian uji.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 8.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Estimasi Frekuensi Alami, Redaman, dan Bentuk Modus dari Data FRF</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas estimasi parameter modal dari FRF terukur, pemeriksaan hasil, keputusan teknis, dan penggunaan notasi SI yang konsisten.</p>
  <details>
  <summary><h3>A. Estimasi Frekuensi Alami, Redaman, dan Bentuk Modus dari Data FRF: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Gunakan parameter modal hasil FRF untuk membandingkan komponen katalog tanpa menyamakan puncak resonansi dengan frekuensi eksitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat memilih komponen katalog berdasarkan frekuensi alami terukur, rasio redaman, dan bentuk modus pada rentang kerja mesin.</p>
  <h4>Poin bahasan</h4><p>Pada motor 18 kg, FRF menunjukkan puncak 36,40 Hz dan frekuensi setengah daya 35,10 serta 37,70 Hz untuk penilaian komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami f_n dinyatakan dalam Hz, rasio redaman ζ tanpa satuan, dan bentuk modus φ sebagai rasio amplitudo relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan f_n dari puncak FRF, hitung ζ ≈ (f_2 − f_1)/(2f_n), lalu cocokkan kedua nilai dengan rentang katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_n=36,40 Hz, f_1=35,10 Hz, dan f_2=37,70 Hz, ζ=2,60/(2×36,40)=0,0357=3,57%. Latihan: pilih komponen yang rentang kerjanya tidak mencakup 36,40 Hz.</p>
  <h4>Batas Cakupan</h4><p>Gunakan FRF dari pengujian terkontrol pada mesin; pemilihan katalog bukan OMA atau prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Frekuensi alami dan redaman dari subbab ini menjadi masukan untuk pemeriksaan silang terhadap hitungan tangan.</p>
  <h4>Kesalahan umum</h4><p>Hindari memilih komponen hanya dari frekuensi puncak tanpa memeriksa lebar pita, redaman, dan kondisi pemasangan.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Frekuensi Alami, Redaman, dan Bentuk Modus dari Data FRF: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan sederhana dengan massa dan kekakuan membantu menemukan ketidaksesuaian besar antara estimasi FRF dan model satu derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menghitung frekuensi alami pendekatan dari massa dan kekakuan terukur, lalu membandingkannya dengan estimasi puncak FRF.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan pompa bermassa 22 kg dan kekakuan 34.500 N/m, bandingkan hasil hitung pendekatan dengan puncak FRF terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa efektif m dalam kg dan kekakuan k dalam N/m menghasilkan frekuensi alami f_n dalam Hz melalui model satu derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω_n=√(k/m) dalam rad/s, ubah dengan f_n=ω_n/(2π), lalu bandingkan dengan puncak FRF pada arah ukur yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m=22 kg dan k=34.500 N/m, ω_n=√(34.500/22)=39,60 rad/s dan f_n=39,60/(2π)=6,30 Hz. Latihan: bandingkan dengan puncak FRF 6,55 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hitungan tangan mengandaikan model satu derajat kebebasan linear; bukan prosedur validasi FEA Buku 23 atau pengganti FRF.</p>
  <h4>Keterkaitan</h4><p>Selisih hitungan dan FRF dapat ditelusuri melalui asumsi massa efektif, kekakuan, dan redaman pada sistem.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan frekuensi dalam rad/s langsung dengan puncak FRF dalam Hz tanpa konversi faktor 2π.</p>
  <p><strong>Sumber:</strong> Rao (2018), Bab 6.3</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Frekuensi Alami, Redaman, dan Bentuk Modus dari Data FRF: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Mutu estimasi sangat bergantung pada pemasangan sensor, arah pukulan, resolusi frekuensi, dan pemilihan rentang FRF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat mengenali sedikitnya tiga sumber kesalahan pengukuran yang mengubah estimasi frekuensi, redaman, atau bentuk modus.</p>
  <h4>Poin bahasan</h4><p>Pada rangka kipas 42 Hz, pukulan ganda dan sensor longgar dapat mengaburkan puncak serta mengubah lebar pita FRF.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita Δf=f_2−f_1 dinyatakan dalam Hz; f_1 dan f_2 ialah frekuensi pada titik setengah daya di sekitar puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelekatan akselerometer dan mutu pukulan, pilih puncak terisolasi, lalu estimasi ζ≈Δf/(2f_n) hanya untuk redaman kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_n=42,00 Hz dan Δf=2,10 Hz, ζ≈2,10/(2×42,00)=0,0250=2,50%. Latihan: nilai ulang bila pukulan ganda membuat puncak tidak terisolasi.</p>
  <h4>Batas Cakupan</h4><p>Panduan ini berlaku untuk pengujian impak terkontrol pada mesin; tidak mencakup OMA atau struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Kesalahan pengambilan FRF merambat ke estimasi parameter modal dan mengurangi keandalan validasi terhadap pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Hindari memakai akselerometer longgar atau pukulan ganda karena keduanya dapat merusak bentuk puncak FRF.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 7</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Frekuensi Alami, Redaman, dan Bentuk Modus dari Data FRF: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan desain perlu didukung parameter modal terukur, kebutuhan operasi, serta ketidakpastian pengukuran yang dinyatakan jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat menyusun keputusan desain dengan menyebut frekuensi sasaran, parameter terukur, dan alasan teknis yang dapat ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Untuk unit bermassa efektif 16 kg, evaluasi perubahan dudukan berdasarkan frekuensi alami terukur dan jaraknya dari putaran operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan k dalam N/m, massa efektif m dalam kg, frekuensi alami f_n dalam Hz, dan jarak frekuensi dinilai terhadap putaran mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_n=(1/(2π))√(k/m), bandingkan dengan rentang putaran operasi, lalu pilih perubahan dudukan yang menjauhkan resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k=252.000 N/m dan m=16 kg, ω_n=√(252.000/16)=125,50 rad/s dan f_n=125,50/(2π)=19,97 Hz. Latihan: tentukan apakah 19,97 Hz dekat putaran 1.200 rpm.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berlaku untuk perubahan desain mesin yang diuji; analisis ini bukan prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain menggabungkan frekuensi alami, redaman, dan bentuk modus yang telah diestimasi dari FRF.</p>
  <h4>Kesalahan umum</h4><p>Jangan menetapkan perubahan desain hanya dari frekuensi alami tanpa menilai putaran operasi dan bentuk modus.</p>
  <p><strong>Sumber:</strong> Inman (2014), Bab 7.2</p>
  </details>
  <details>
  <summary><h3>E. Estimasi Frekuensi Alami, Redaman, dan Bentuk Modus dari Data FRF: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi dan satuan yang konsisten mencegah kekeliruan antara frekuensi, frekuensi sudut, periode, serta amplitudo modus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Peserta dapat membedakan f dalam Hz, ω dalam rad/s, T dalam s, dan amplitudo modus relatif dalam pelaporan hasil FRF.</p>
  <h4>Poin bahasan</h4><p>Pada pengujian mesin dengan puncak FRF 44 Hz, cantumkan frekuensi, frekuensi sudut, periode, dan satuan pada tabel hasil.</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah frekuensi dalam Hz, ω=2πf adalah frekuensi sudut dalam rad/s, T=1/f adalah periode dalam s, dan φ ialah bentuk modus relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari puncak FRF f, hitung ω=2πf dan T=1/f; tulis satuan setiap besaran serta tetapkan satu titik acuan untuk φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f=44,00 Hz, ω=2π×44,00=276,46 rad/s dan T=1/44,00=0,02273 s. Latihan: tulis ketiga besaran beserta satuannya.</p>
  <h4>Batas Cakupan</h4><p>Notasi ini berlaku pada pelaporan uji modal mesin dan FRF terukur; tidak memperluas pembahasan ke OMA.</p>
  <h4>Keterkaitan</h4><p>Notasi seragam memudahkan perbandingan frekuensi, redaman, dan bentuk modus antar titik ukur.</p>
  <h4>Kesalahan umum</h4><p>Hindari menulis frekuensi sudut dalam Hz atau melaporkan bentuk modus tanpa menyatakan titik acuan amplitudonya.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 2.1</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pemilihan titik eksitasi dan sensor agar bentuk modus struktur mesin terukur tanpa melewatkan simpul penting.</p>
  <details>
  <summary><h3>A. Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Titik pukul dan sensor dipilih agar respons modus sasaran terukur serta simpul modus tidak menjadi lokasi pengukuran utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan satu titik pukul dan tiga titik ukur berdasarkan bentuk modus perkiraan serta menjelaskan alasan teknisnya.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin dengan modus lentur, hindari memukul simpul dan tempatkan sensor pada bentang yang responsnya besar serta mudah diakses.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai bentuk modus tanpa satuan φ_i menandai respons relatif di titik i; gaya pukul F dinyatakan dalam N dan respons dalam m/s².</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan |φ_i| tiap lokasi, pilih titik pukul dengan |φ_i| besar, lalu sebar sensor pada titik yang mewakili bentuk modus dan bukan simpul.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk modus perkiraan φ di dua titik ukur bernilai 0,18 dan 0,72, rasio responsnya 0,72/0,18 = 4,00. Pilih titik kedua sebagai sensor utama. Latihan: tentukan titik pukul dari φ = 0,25 dan 0,80.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini berlaku untuk uji eksperimental struktur mesin dengan modus sasaran yang diperkirakan, bukan OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemilihan lokasi menentukan mutu estimasi bentuk modus dan melengkapi pembahasan frekuensi serta redaman modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menempatkan seluruh sensor berdekatan atau memukul tepat pada simpul karena modus sasaran dapat tidak teramati.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing, Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi yang konsisten mencegah kekeliruan satuan ketika merencanakan kanal gaya dan respons dalam pengujian modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi satuan gaya, percepatan, frekuensi, dan respons frekuensi pada skema pengujian dengan benar.</p>
  <h4>Poin bahasan</h4><p>Pada rumah bantalan mesin, catat kanal gaya palu dalam N dan percepatan akselerometer dalam m/s² sebelum menghitung FRF.</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah gaya dalam N, a percepatan dalam m/s², f frekuensi dalam Hz, dan H_aF FRF percepatan terhadap gaya dalam (m/s²)/N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk respons percepatan, hitung H_aF(f) = A(f)/F(f); periksa bahwa satuan hasilnya (m/s²)/N dan frekuensi dinyatakan dalam Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gaya spektral 24 N menghasilkan percepatan 0,36 m/s² pada suatu frekuensi, maka |H_aF| = 0,36/24 = 0,015 (m/s²)/N. Latihan: hitung FRF untuk 30 N dan 0,45 m/s².</p>
  <h4>Batas Cakupan</h4><p>Notasi ini berlaku untuk FRF eksperimental dengan palu impak dan akselerometer, bukan pengujian OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Konsistensi notasi mendukung estimasi FRF, yang menjadi dasar penentuan frekuensi, redaman, dan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut FRF percepatan sebagai FRF mobilitas karena pembilangnya berbeda dan satuannya tidak sama.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, klausul 5</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan modal menjelaskan bagaimana titik eksitasi dan pengukuran memengaruhi keteramatan respons struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghubungkan gaya, koordinat modal, dan respons terukur melalui persamaan gerak dengan asumsi linear yang jelas.</p>
  <h4>Poin bahasan</h4><p>Untuk dudukan kompresor bermassa 19 kg dengan kekakuan efektif 34.200 N/m, model satu derajat kebebasan memberi perkiraan frekuensi alami.</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa modal dalam kg, k kekakuan modal dalam N/m, ω_n frekuensi sudut alami dalam rad/s, dan f_n frekuensi alami dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ω_n = √(k/m) dan f_n = ω_n/(2π); persamaan berlaku sebagai pendekatan bila sistem linear, redaman kecil, dan modus terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k = 34.200 N/m dan m = 19 kg, ω_n = √(34.200/19) = 42,43 rad/s, sehingga f_n = 42,44/(2π) = 6,75 Hz. Latihan: hitung f_n untuk m = 21 kg dan k = 37.800 N/m.</p>
  <h4>Batas Cakupan</h4><p>Model ini untuk struktur mesin linear dengan modus terpisah; bukan OMA, bukan validasi prosedur FEA Buku 23, dan bukan struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Frekuensi alami memperkirakan rentang pencarian puncak FRF sebelum parameter modal diestimasi dari data ukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerapkan model satu derajat kebebasan pada respons dengan modus berdekatan tanpa memeriksa kontribusi modus lain.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Urutan kerja yang terukur membantu memperoleh data gaya dan respons yang layak untuk estimasi parameter modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan akuisisi, memeriksa kanal gaya dan respons, lalu menghitung rasio FRF pada satu frekuensi.</p>
  <h4>Poin bahasan</h4><p>Pada rangka pompa, pasang akselerometer di titik ukur yang dipilih, pukul titik eksitasi berulang, lalu periksa konsistensi bentuk sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>X_a(f) menyatakan spektrum percepatan dalam m/s², X_F(f) spektrum gaya dalam N, dan H_aF(f) rasio respons terhadap gaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam gaya dan percepatan serentak, buang pukulan ganda, hitung H_aF(f) = X_a(f)/X_F(f), lalu ulangi pukulan untuk menilai kestabilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada frekuensi 17 Hz, X_F = 28 N dan X_a = 0,56 m/s²; maka |H_aF| = 0,56/28 = 0,020 (m/s²)/N. Latihan: hitung rasio untuk 32 N dan 0,64 m/s².</p>
  <h4>Batas Cakupan</h4><p>Prosedur berlaku untuk uji palu impak terukur pada struktur mesin dengan sensor terpasang baik, bukan untuk OMA atau FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hasil FRF dari prosedur ini digunakan untuk membaca puncak resonansi dan mengestimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima pukulan ganda atau kanal gaya yang terpotong karena keduanya merusak estimasi FRF.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, klausul 6</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan grafik FRF perlu membedakan puncak resonansi dari perubahan respons akibat derau atau mutu akuisisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan frekuensi puncak dari data diskret dan menjelaskan batas ketelitian yang ditentukan resolusi frekuensi.</p>
  <h4>Poin bahasan</h4><p>Grafik FRF rumah transmisi dapat memperlihatkan puncak resonansi; tabel frekuensi dan amplitudo membantu memeriksa lokasi puncaknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Δf adalah resolusi frekuensi dalam Hz, f_p frekuensi pada puncak FRF dalam Hz, dan |H| besar FRF dengan satuan sesuai kanal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan indeks amplitudo maksimum pada tabel, baca f_p pada baris yang sama, lalu nyatakan ketidakpastian pembacaan sekitar setengah Δf.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Δf = 2 Hz, data amplitudo pada 26, 28, dan 30 Hz berturut-turut 0,31, 0,47, dan 0,35; puncak terukur f_p = 28 Hz dengan ketidakpastian sekitar ±1 Hz. Latihan: cari puncak pada tabel baru.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan ini berlaku untuk FRF hasil uji mesin dengan resolusi diketahui, bukan OMA, validasi FEA Buku 23, atau struktur sipil besar.</p>
  <h4>Keterkaitan</h4><p>Frekuensi puncak menjadi estimasi awal frekuensi modal sebelum pemeriksaan redaman dan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan frekuensi puncak lebih teliti daripada resolusi spektrum tanpa interpolasi atau bukti tambahan.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing, Bab 4.3</p>
  </details>
  <details>
  <summary><h3>F. Pemilihan Titik Pukul dan Titik Ukur pada Pengujian Modal Struktur Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Batas eksitasi dan pemasangan sensor perlu dijaga agar pengujian tidak merusak mesin maupun menghasilkan data jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan gaya pukul terukur dengan batas kerja yang ditetapkan dan menghitung faktor keamanan sederhana.</p>
  <h4>Poin bahasan</h4><p>Sebelum menguji braket motor, tetapkan batas gaya berdasarkan kapasitas sensor, kondisi struktur, dan respons maksimum yang diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_b adalah batas gaya yang diizinkan dalam N, F_u gaya uji dalam N, dan n faktor keamanan tanpa satuan yang didefinisikan sebagai F_b/F_u.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n = F_b/F_u; hentikan atau kurangi eksitasi bila n kurang dari batas minimum proyek, dan pastikan sinyal sensor tidak mengalami saturasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk batas gaya 150 N dan pukulan 50 N, n = 150/50 = 3,00. Nilai ini memenuhi syarat bila batas minimum proyek 2,00. Latihan: hitung n untuk batas 180 N dan pukulan 60 N.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini merupakan pemeriksaan keselamatan uji mesin sesuai batas proyek, bukan sertifikasi struktur, OMA, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Batas gaya yang aman menjaga kualitas FRF sehingga estimasi frekuensi dan redaman tetap dapat dipercaya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap faktor keamanan cukup bila kapasitas akselerometer terlampaui atau dudukan sensor longgar.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, klausul 5 dan 6</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kebocoran spektrum dan penggunaan jendela eksponensial pada uji impak, termasuk dampaknya pada estimasi parameter modal.</p>
  <details>
  <summary><h3>A. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Urutan pengolahan menghubungkan durasi rekaman, resolusi frekuensi, dan pemilihan jendela untuk respons impak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resolusi spektrum dari durasi rekaman dan menentukan apakah jarak antarpuncak modal dapat dibedakan.</p>
  <h4>Poin bahasan</h4><p>Pada rotor uji 1.200 putaran per menit, rekaman respons 0,32 s memberi resolusi terbatas yang perlu dinilai sebelum membaca puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi frekuensi Δf dinyatakan dalam Hz dan dihitung dari kebalikan durasi rekaman T dalam s; T adalah panjang rekaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Δf = 1/T, tentukan frekuensi bin terdekat, lalu nilai jaraknya dari frekuensi modal; jangan samakan resolusi dengan ketelitian sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rekaman T = 0,32 s, Δf = 1/0,32 = 3,125 Hz, dibulatkan 3,13 Hz. Latihan: tentukan resolusi bila durasi rekaman menjadi 0,64 s.</p>
  <h4>Batas Cakupan</h4><p>Langkah berlaku untuk sinyal impak terukur dan rekaman berhingga, bukan OMA atau prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Resolusi spektrum memengaruhi pemisahan frekuensi alami sebelum estimasi redaman dan bentuk modus pada bab terkait.</p>
  <h4>Kesalahan umum</h4><p>Memperpanjang rekaman tanpa memeriksa respons akhir dapat memasukkan derau dan memberi kesan resolusi modal yang menyesatkan.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Grafik spektrum dan tabel faktor jendela membantu mengenali pelebaran puncak serta penurunan amplitudo respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung bobot jendela pada waktu tertentu dan menjelaskan pengaruhnya terhadap amplitudo respons terukur.</p>
  <h4>Poin bahasan</h4><p>Pada rangka uji bermassa 29 kg, respons percepatan setelah pukulan diperiksa sampai 0,15 s untuk melihat peluruhan sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela w(t) tak berdimensi mengalikan respons x(t), sedangkan konstanta waktu τ dalam s menentukan laju peluruhan eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan w(t) = exp(−t/τ), kalikan setiap sampel respons dengan bobotnya, lalu bandingkan spektrum berjendela dan tanpa jendela.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ = 0,24 s dan t = 0,12 s, w = exp(−0,50) = 0,60653, dibulatkan 0,61. Latihan: hitung bobot pada t = 0,06 s.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi berlaku pada respons bebas hasil uji impak dengan jendela yang dinyatakan, bukan analisis OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Perubahan amplitudo puncak perlu dipertimbangkan saat membandingkan FRF dan estimasi faktor redaman modal.</p>
  <h4>Kesalahan umum</h4><p>Membaca tinggi puncak berjendela sebagai amplitudo asli tanpa mengoreksi atau melaporkan pengaruh jendela.</p>
  <p><strong>Sumber:</strong> Inman (2014), Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Batas penerapan jendela ditetapkan agar redaman tambahan akibat pemrosesan tidak mendominasi redaman struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung redaman semu jendela dan membandingkannya dengan ambang relatif terhadap redaman modal.</p>
  <h4>Poin bahasan</h4><p>Untuk komponen berfrekuensi sekitar 52 Hz, pemilihan konstanta waktu harus menjaga kontribusi redaman jendela tetap kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman semu ζw tak berdimensi, frekuensi f dalam Hz, dan konstanta waktu τ dalam s; ζw mendekati 1/(2πfτ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ζw = 1/(2πfτ), bandingkan dengan ζ struktur, lalu terima jendela hanya bila kontribusi tambahannya berada di bawah batas proyek.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = 52 Hz dan τ = 3,0 s, ζw = 1/(2π × 52 × 3,0) = 0,00102 atau 0,10%. Latihan: bandingkan hasil dengan ζ struktur 1,8%.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan berlaku untuk peluruhan eksponensial dan respons modal terisolasi; tidak mencakup OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Redaman semu jendela berpengaruh langsung pada estimasi redaman dari FRF dan peluruhan respons modal.</p>
  <h4>Kesalahan umum</h4><p>Memilih konstanta waktu terlalu pendek sehingga redaman pemrosesan terbaca sebagai redaman fisik struktur.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 4.3</p>
  </details>
  <details>
  <summary><h3>D. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan mutu mencegah kesalahan akibat respons terlalu singkat, pukulan ganda, atau derau yang tertutup jendela.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali sedikitnya tiga gejala pengolahan sinyal gagal sebelum menerima estimasi parameter modal.</p>
  <h4>Poin bahasan</h4><p>Pada poros uji berputar 1.500 putaran per menit, dua puncak gaya yang berdekatan dapat membuat FRF tidak andal.</p>
  <h4>Definisi &amp; notasi</h4><p>FRF H(f) menyatakan rasio respons terhadap gaya dalam domain frekuensi; gaya diukur dalam N dan respons harus menyebut jenisnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa jejak gaya untuk pukulan ganda, respons untuk pemotongan sebelum peluruhan, dan koherensi; ulangi akuisisi bila salah satu gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pukulan terpisah 0,004 s memiliki jarak waktu 4 ms, sehingga jejak gaya perlu ditolak bila spesifikasi uji mensyaratkan satu pukulan. Latihan: periksa rekaman dengan sela 9 ms.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ditujukan pada akuisisi impak laboratorium, tidak mencakup OMA maupun pengujian struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Mutu gaya masukan dan respons menentukan keandalan FRF sebelum ekstraksi frekuensi, redaman, dan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Menerima pukulan ganda karena hanya memeriksa spektrum respons tanpa meninjau riwayat waktu gaya.</p>
  <p><strong>Sumber:</strong> ISO 7626-5, Klausul 6</p>
  </details>
  <details>
  <summary><h3>E. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan sensor dan sistem akuisisi harus sesuai dengan rentang frekuensi, amplitudo, dan laju sampel uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa kecocokan rentang sensor dan laju sampel terhadap pita frekuensi modal yang ditargetkan.</p>
  <h4>Poin bahasan</h4><p>Untuk rumah bantalan bermassa 31 kg, akselerometer dipilih agar respons pada pita sampai 800 Hz dapat direkam tanpa saturasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sampel fs dalam sampel per s harus melebihi dua kali frekuensi tertinggi menurut batas Nyquist, dengan margin praktis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pita ukur, pilih akselerometer dengan sensitivitas dan rentang sesuai, lalu tetapkan fs > 2fmax serta aktifkan penyaring antialias.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fmax = 800 Hz, batas Nyquist mensyaratkan fs > 1.600 sampel/s; pilihan 2.400 sampel/s memenuhi syarat. Latihan: tentukan batas untuk fmax = 650 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan dibatasi pada sensor uji impak dan rantai akuisisi, bukan pemilihan perangkat untuk OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Respons frekuensi sensor dan laju sampel membatasi mutu FRF serta ketelitian estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan frekuensi resonansi sensor atau penyaring antialias saat memilih rentang ukur dari katalog.</p>
  <p><strong>Sumber:</strong> ISO 7626-5, Klausul 5</p>
  </details>
  <details>
  <summary><h3>F. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Hitungan sederhana memberi pemeriksaan independen terhadap resolusi dan frekuensi bin hasil perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi indeks bin dan frekuensi bin secara manual sebelum menerima posisi puncak spektrum.</p>
  <h4>Poin bahasan</h4><p>Pada bangku uji dengan rekaman 0,48 s, hitungan manual dibandingkan dengan keluaran penganalisis untuk puncak sekitar 47 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks bin k tak berdimensi dan frekuensi bin fk dalam Hz memenuhi fk = kfs/N, dengan fs laju sampel dan N jumlah sampel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Δf = fs/N, tentukan k terdekat dari f/Δf, lalu bandingkan fk hasil hitungan dengan puncak yang ditampilkan alat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan fs = 2.000 sampel/s dan N = 960, Δf = 2,0833 Hz; untuk k = 23, fk = 47,9167 Hz atau 47,92 Hz. Latihan: hitung fk untuk k = 18.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan berlaku untuk spektrum DFT sinyal terukur dengan fs dan N diketahui, bukan prosedur FEA atau OMA.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan bin memperkuat validasi frekuensi modal yang diperoleh dari FRF dan estimasi spektrum.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jumlah sampel yang salah setelah pemotongan rekaman sehingga hasil resolusi dan indeks bin bergeser.</p>
  <p><strong>Sumber:</strong> Rao (2018), Bab 6.3</p>
  </details>
  <details>
  <summary><h3>G. Kebocoran (Leakage) dan Jendela Eksponensial pada Pengolahan Sinyal Impak Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kebiasaan akuisisi dan pengaturan jendela yang keliru dapat mengubah bentuk spektrum dan menurunkan keterulangan hasil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun pemeriksaan bengkel untuk memastikan pengaturan jendela, durasi rekaman, dan satuan tersimpan benar.</p>
  <h4>Poin bahasan</h4><p>Pada uji rangka mesin bermassa 34 kg, operator mencatat posisi sensor, arah pukulan, durasi rekaman, serta pengaturan jendela.</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan waktu t dan τ adalah s, percepatan a adalah m/s², dan frekuensi f adalah Hz; pencatatan satuan menjaga keterlacakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum uji, verifikasi kalibrasi, kanal, satuan, arah sensor, dan jenis jendela; setelah uji, simpan jejak gaya serta respons mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rekaman 0,40 s diberi jendela dengan τ = 0,20 s, bobot akhir w = exp(−2) = 0,1353 atau 0,14. Latihan: hitung bobot akhir untuk τ = 0,25 s.</p>
  <h4>Batas Cakupan</h4><p>Panduan berlaku untuk praktik uji impak mesin di bengkel dan laboratorium, tanpa membahas OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pencatatan yang konsisten mendukung pengulangan FRF dan perbandingan parameter modal antarposisi sensor.</p>
  <h4>Kesalahan umum</h4><p>Menimpa sinyal mentah dengan sinyal berjendela sehingga pemeriksaan ulang pengaruh pemrosesan tidak mungkin dilakukan.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 3.4</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Validasi Model Getaran terhadap Hasil Pengukuran Modal Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan prediksi model dengan parameter modal terukur untuk menilai kesesuaian, menelusuri selisih, dan menetapkan keputusan desain.</p>
  <details>
  <summary><h3>A. Validasi Model Getaran terhadap Hasil Pengukuran Modal Lapangan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kenali mode gagal validasi, terutama pasangan bentuk modus yang keliru dan korelasi spasial yang rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung MAC dua vektor bentuk modus dan mengidentifikasi korelasi rendah dengan ambang evaluasi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pada rotor uji dengan titik ukur di dua bantalan, bandingkan bentuk modus model [1, 2] dengan hasil ukur [2, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>MAC adalah ukuran kesamaan bentuk modus tanpa satuan, sedangkan φa dan φb menyatakan vektor modus model dan hasil ukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung MAC = |φaᵀφb|²/[(φaᵀφa)(φbᵀφb)], lalu periksa urutan titik ukur dan tanda koordinat sebelum menilai kecocokan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk φa=[1,2] dan φb=[2,1], MAC=|1×2+2×1|²/[(1²+2²)(2²+1²)]=16/25=0,64. Latihan: tentukan apakah nilai itu memenuhi ambang 0,80.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berlaku bagi modus terukur pada struktur mesin dengan titik ukur sepadan, bukan OMA atau validasi prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>MAC melengkapi perbandingan frekuensi alami dan rasio redaman yang diestimasi pada bab analisis modal eksperimental.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyimpulkan mode cocok dari frekuensi saja ketika urutan titik ukur atau arah sensor berbeda.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 4</p>
  </details>
  <details>
  <summary><h3>B. Validasi Model Getaran terhadap Hasil Pengukuran Modal Lapangan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Gunakan massa dan kekakuan katalog sebagai pemeriksaan kewajaran prediksi, bukan pengganti pengukuran modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memperkirakan frekuensi alami komponen dari massa dan kekakuan katalog, lalu membandingkannya dengan hasil ukur.</p>
  <h4>Poin bahasan</h4><p>Periksa dudukan mesin berkatalog massa 24 kg dan kekakuan 60000 N/m sebelum menafsirkan puncak FRF hasil uji.</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa dalam kilogram, k kekakuan dalam newton per meter, dan fn frekuensi alami dalam hertz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fn=(1/2π)√(k/m), cocokkan satuan katalog, lalu bandingkan hasil perkiraan dengan frekuensi puncak FRF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=24 kg dan k=60000 N/m, fn=√(60000/24)/(2π)=50/(2π)=7,96 Hz. Latihan: bandingkan hasil ini dengan puncak FRF yang terukur.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan memakai model satu derajat kebebasan linear; katalog hanya pembanding, bukan prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan katalog mendukung penilaian frekuensi alami sebelum korelasi bentuk modus dan redaman.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai kekakuan katalog tanpa memastikan arah pembebanan dan kondisi pemasangan sama dengan pengujian.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 2.3</p>
  </details>
  <details>
  <summary><h3>C. Validasi Model Getaran terhadap Hasil Pengukuran Modal Lapangan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Hitungan tangan sederhana membantu menemukan salah skala parameter sebelum model dibandingkan dengan data lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung frekuensi alami sistem satu derajat kebebasan dan memeriksa kewajaran nilai terhadap estimasi modal.</p>
  <h4>Poin bahasan</h4><p>Untuk unit pompa bermassa efektif 32 kg dengan kekakuan penyangga 72000 N/m, hitung frekuensi alami pendekatan.</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa efektif dalam kilogram, k kekakuan translasi dalam N/m, ωn frekuensi sudut dalam rad/s, dan fn dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ωn=√(k/m), lalu fn=ωn/(2π); bandingkan hasil hitungan tangan dengan frekuensi modal terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=32 kg dan k=72000 N/m, ωn=√(72000/32)=√2250=47,43 rad/s dan fn=47,43/(2π)=7,55 Hz. Latihan: cek selisihnya terhadap hasil ukur.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan berlaku sebagai pendekatan linier satu derajat kebebasan, bukan pengganti analisis multi modus atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Frekuensi hasil hitungan tangan menjadi pembanding bagi frekuensi alami dari estimasi FRF pada bab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Hindari mencampur rad/s dengan Hz tanpa membagi frekuensi sudut dengan 2π.</p>
  <p><strong>Sumber:</strong> Rao (2018), Mechanical Vibrations, Bab 2.4</p>
  </details>
  <details>
  <summary><h3>D. Validasi Model Getaran terhadap Hasil Pengukuran Modal Lapangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kendalikan kesalahan pemasangan sensor, eksitasi, dan pembacaan pita setengah daya saat menguji mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengestimasi rasio redaman dari lebar pita setengah daya dan mengenali pengaruh pembacaan puncak yang tidak konsisten.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin, puncak resonansi 19,2 Hz memiliki titik setengah daya 18,4 Hz dan 20,0 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>f1 dan f2 adalah frekuensi batas setengah daya dalam Hz, fn frekuensi resonansi dalam Hz, dan ζ rasio redaman tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk redaman kecil, hitung ζ≈(f2−f1)/(2fn), gunakan puncak FRF yang sama, lalu catat posisi sensor dan arah pukulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan f1=18,4 Hz, f2=20,0 Hz, dan fn=19,2 Hz, ζ≈(20,0−18,4)/(2×19,2)=1,6/38,4=0,04. Latihan: ulangi bila satu batas pita berubah.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan pita setengah daya berlaku untuk resonansi terpisah dengan redaman kecil, bukan OMA atau struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Redaman hasil uji melengkapi frekuensi dan bentuk modus untuk validasi respons model getaran.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih titik setengah daya dari puncak FRF berbeda atau membiarkan kabel sensor menyentuh bagian bergetar.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, klausul 6</p>
  </details>
  <details>
  <summary><h3>E. Validasi Model Getaran terhadap Hasil Pengukuran Modal Lapangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan keputusan desain dengan kriteria selisih yang terukur dan alasan teknis yang dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung galat relatif frekuensi model terhadap pengukuran dan memutuskan penerimaan berdasarkan batas toleransi eksplisit.</p>
  <h4>Poin bahasan</h4><p>Model dudukan motor memprediksi 25,0 Hz, sedangkan pengukuran modal lapangan menunjukkan frekuensi alami 26,0 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>fm adalah frekuensi model dalam Hz, fu frekuensi ukur dalam Hz, dan e galat relatif terhadap hasil ukur dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e=|fm−fu|/fu×100%; terima bila e tidak melebihi kriteria proyek dan korelasi bentuk modus memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fm=25,0 Hz dan fu=26,0 Hz, e=|25,0−26,0|/26,0×100%=3,85%; terhadap batas 5%, model diterima. Latihan: nyatakan alasan keputusan desain.</p>
  <h4>Batas Cakupan</h4><p>Keputusan berlaku pada kriteria proyek mesin yang ditetapkan dan data modal terukur, bukan validasi prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Keputusan akhir merangkum frekuensi, redaman, bentuk modus, dan mutu pengukuran yang dibahas dalam bab ini.</p>
  <h4>Kesalahan umum</h4><p>Hindari menerima model hanya dari galat frekuensi tanpa meninjau redaman, bentuk modus, dan ketidakpastian pengukuran.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 8</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan MAC untuk membandingkan bentuk modus hitung dan ukur, menafsirkan hasil, serta membatasi kesimpulan teknis.</p>
  <details>
  <summary><h3>A. Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pemasangan sensor, pemilihan titik, dan penyelarasan koordinat dapat membuat nilai MAC menyesatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sedikitnya tiga sumber ketidakcocokan data yang menyebabkan perbandingan bentuk modus hitung dan ukur tidak sah.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin 28 kg, bandingkan dua modus pada lima titik ukur; sensor terbalik dapat membalik tanda respons dan mengacaukan interpretasi.</p>
  <h4>Definisi &amp; notasi</h4><p>MAC adalah kuadrat hasil kali dalam dua vektor modus dibagi hasil kali kuadrat normanya; nilainya tak berdimensi antara nol dan satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung MAC=(xᵀy)²/[(xᵀx)(yᵀy)], setelah menyamakan urutan titik ukur, arah sumbu, satuan respons, dan konvensi tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x=(1,2) dan y=(1; 2,1), xᵀy=5,2; xᵀx=5; yᵀy=5,41; MAC=27,04/27,05=1,00. Latihan: periksa dampak pembalikan tanda satu komponen.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan berlaku bagi vektor modus dengan koordinat ukur sepadan, bukan untuk OMA atau validasi prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini melengkapi estimasi bentuk modus dari FRF dan perlu dibaca bersama frekuensi serta redaman modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan vektor dengan titik ukur atau arah sumbu berbeda, sebab nilai MAC yang dihasilkan tidak mewakili kesesuaian fisik.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 4.3</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Nilai MAC membantu menilai kesesuaian bentuk modus, tetapi keputusan desain tetap memerlukan pertimbangan respons dan fungsi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menetapkan keputusan teknis berdasarkan nilai MAC, frekuensi, dan kebutuhan operasi pada satu kasus mesin yang terukur.</p>
  <h4>Poin bahasan</h4><p>Untuk dudukan pompa 35 kg, nilai MAC rendah pada modus dekat putaran kerja mengarahkan pemeriksaan ulang kekakuan dan kondisi batas.</p>
  <h4>Definisi &amp; notasi</h4><p>x dan y menyatakan vektor modus hitung dan ukur; MAC tidak berdimensi, sedangkan frekuensi f dinyatakan dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangkan modus dengan frekuensi terdekat, hitung MAC, lalu putuskan penerimaan berdasarkan ambang proyek dan risiko resonansi operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x=(1,0) dan y=(0,8;0,6), MAC=0,8²/[(1)(0,8²+0,6²)]=0,64. Latihan: tentukan tindak lanjut bila ambang proyek 0,80.</p>
  <h4>Batas Cakupan</h4><p>Ambang penerimaan bergantung pada tujuan dan mutu data; pembahasan tidak mencakup OMA ataupun validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Keputusan perlu dikaitkan dengan frekuensi natural dan redaman hasil analisis modal eksperimental pada kondisi batas yang sama.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima desain hanya karena MAC tinggi, sebab frekuensi natural yang dekat frekuensi operasi tetap dapat menimbulkan resonansi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi yang konsisten mencegah kekeliruan antara amplitudo modus, respons terukur, frekuensi, dan besaran tanpa dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan simbol vektor modus, indeks titik ukur, frekuensi, dan nilai MAC dalam satu laporan pengujian.</p>
  <h4>Poin bahasan</h4><p>Pada rotor uji 41 kg dengan enam lokasi akselerometer, dokumentasikan koordinat, arah positif, kanal, dan skala respons setiap titik.</p>
  <h4>Definisi &amp; notasi</h4><p>φ menyatakan vektor bentuk modus, φᵢ komponen pada titik ke-i, f frekuensi dalam Hz, dan MAC besaran tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun φ ukur dan φ hitung dalam urutan koordinat yang sama; normalisasi amplitudo boleh berbeda karena MAC tidak berubah oleh skala seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil x=(2,1) dan y=(6,3); MAC=(15)²/[(5)(45)]=225/225=1,00. Latihan: jelaskan mengapa skala vektor berbeda tidak mengubah MAC.</p>
  <h4>Batas Cakupan</h4><p>Notasi berlaku untuk respons linear pada titik ukur sepadan; tidak mencakup analisis operasional OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Notasi φ menghubungkan bentuk modus dengan estimasi parameter modal, sementara f dan redaman diperoleh dari data FRF.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan satuan akselerasi dengan perpindahan tanpa transformasi yang sesuai saat menyusun komponen vektor modus.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan MAC mengukur kemiripan arah dua vektor, dengan asumsi koordinat dan komponen yang dibandingkan konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan asumsi penggunaan MAC dan menjelaskan pengaruh jumlah titik ukur serta pemilihan komponen terhadap hasil.</p>
  <h4>Poin bahasan</h4><p>Pada rangka uji 46 kg, gunakan tujuh titik respons yang sama untuk menghindari perbandingan modus dari domain spasial berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk vektor riil x dan y, xᵀy adalah hasil kali dalam, sedangkan xᵀx dan yᵀy adalah kuadrat norma tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan MAC=(|xᴴy|²)/[(xᴴx)(yᴴy)] untuk data kompleks; untuk vektor riil, transpose menggantikan transpose konjugat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x=(1,1) dan y=(1,−1), xᵀy=0, xᵀx=2, yᵀy=2, sehingga MAC=0²/(2×2)=0,00. Latihan: tafsirkan ketidakmiripannya.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengandaikan pasangan komponen sepadan dan norma tak nol; ini bukan metode OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Asumsi ini menentukan mutu pencocokan modus sebelum hasilnya dibandingkan dengan frekuensi dan redaman modal.</p>
  <h4>Kesalahan umum</h4><p>Hindari menghitung MAC saat salah satu vektor nol atau koordinatnya tidak berpadanan, karena hasil tidak dapat ditafsirkan secara fisik.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 4.4</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Prosedur hitung yang tertib membantu memastikan vektor masukan, operasi matematis, dan pembulatan hasil dapat ditelusuri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung MAC dari dua vektor modus, memeriksa normanya, dan melaporkan hasil hingga dua angka desimal.</p>
  <h4>Poin bahasan</h4><p>Untuk rumah bantalan 52 kg, cocokkan lima kanal FRF dengan lima komponen modus hitung sebelum mengolah nilai MAC.</p>
  <h4>Definisi &amp; notasi</h4><p>xᵢ dan yᵢ ialah komponen modus pada titik ke-i; MAC merupakan rasio tanpa dimensi yang dilaporkan pada rentang nol hingga satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selaraskan titik, hitung xᵀy, xᵀx, dan yᵀy, kuadratkan hasil kali dalam, bagi dengan hasil kali norma, lalu bulatkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x=(1,2,2) dan y=(2,1,2), xᵀy=8, xᵀx=9, yᵀy=9; MAC=64/81=0,79. Latihan: ulangi hitungan dengan vektor terukur lain.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini berlaku untuk vektor terukur dan hitung yang tersusun pada koordinat sama, bukan untuk OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Nilai hasil prosedur dipakai bersama frekuensi natural dan redaman untuk menilai konsistensi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan membagi kuadrat hasil kali dalam dengan jumlah norma; penyebut yang benar adalah hasil kali kedua kuadrat norma.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.4</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Bentuk Modus Hitung dan Ukur dengan Kriteria MAC Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Tabel MAC dan peta warna menunjukkan pasangan modus yang paling mirip, tetapi pola silang perlu ditafsirkan hati-hati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca matriks MAC, menemukan pasangan modus dominan, serta mengenali indikasi pertukaran urutan modus.</p>
  <h4>Poin bahasan</h4><p>Pada mesin uji 59 kg, bandingkan empat modus hitung dan ukur dalam matriks MAC untuk menemukan pasangan dengan nilai tertinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen Mᵢⱼ ialah MAC antara modus hitung ke-i dan modus ukur ke-j; M tak berdimensi dan bernilai dari nol hingga satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi Mᵢⱼ dengan MAC tiap pasangan, tandai nilai terbesar per baris, lalu periksa pola diagonal dan pasangan silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk matriks dua kali dua [[0,91;0,12],[0,18;0,87]], pasangan diagonal memberi 0,91 dan 0,87. Latihan: tunjukkan pasangan modus terbaik.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan matriks berlaku untuk data dengan titik ukur konsisten, bukan pengujian struktur sipil skala besar, OMA, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pola matriks membantu mengaitkan identifikasi bentuk modus dengan pencocokan frekuensi dan pemeriksaan redaman.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan pasangan hanya dari warna grafik; periksa angka, skala legenda, dan kemungkinan nilai tinggi di luar diagonal.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 4.5</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaruh pemasangan dan massa sensor pada benda ringan terhadap frekuensi, bentuk modus, serta mutu pengukuran modal.</p>
  <details>
  <summary><h3>A. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan massa tambahan memperkirakan pergeseran frekuensi alami akibat sensor pada benda ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung pergeseran frekuensi akibat massa sensor dan menyatakan asumsi sistem satu modus yang digunakan.</p>
  <h4>Poin bahasan</h4><p>Pada bilah mesin bermassa 0,42 kg, sensor 0,012 kg dapat menurunkan frekuensi alami terukur dari nilai tanpa sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah massa modal dalam kg, ms massa sensor dalam kg, f0 frekuensi tanpa sensor dalam Hz, dan fL frekuensi terukur dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fL = f0√[m/(m+ms)] untuk pendekatan satu modus, dengan asumsi sensor melekat kaku dan perubahan redaman diabaikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 0,42 kg, ms = 0,012 kg, dan f0 = 61 Hz, fL = 61√(0,42/0,432) = 60,15 Hz. Latihan: hitung penurunan frekuensinya dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk pendekatan satu modus dan massa sensor kecil; bukan OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pergeseran frekuensi akibat massa sensor perlu dipertimbangkan saat membandingkan frekuensi modal antar pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Menganggap massa sensor selalu dapat diabaikan tanpa membandingkannya dengan massa modal pada titik pemasangan.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Urutan hitung yang konsisten mencegah salah satuan dan salah tafsir rasio massa sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung rasio massa, frekuensi terbebani, dan selisih frekuensi dengan satuan SI secara berurutan.</p>
  <h4>Poin bahasan</h4><p>Untuk rumah bantalan bermassa modal 0,36 kg, sensor 0,009 kg mengubah frekuensi awal 64 Hz yang diperkirakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio μ = ms/m tidak berdimensi; m dan ms dinyatakan dalam kg, sedangkan frekuensi dinyatakan dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan μ = ms/m, hitung fL = f0/√(1+μ), lalu cari selisih absolut Δf = f0 − fL dalam Hz.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 0,36 kg, ms = 0,009 kg, dan f0 = 64 Hz, μ = 0,025, fL = 64/√1,025 = 63,21 Hz. Latihan: tentukan Δf dalam Hz.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini mengandaikan satu modus dominan dan sensor terpasang kaku; tidak mencakup OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Rasio massa yang dihitung menjadi dasar penilaian batas aman dan evaluasi mutu estimasi frekuensi modal.</p>
  <h4>Kesalahan umum</h4><p>Mencampur gram dan kilogram saat menghitung rasio massa sehingga hasil pergeseran frekuensi menjadi keliru.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Grafik rasio massa membantu membaca taksiran perubahan frekuensi tanpa menggantikan pemeriksaan hitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghubungkan rasio massa dengan fraksi perubahan frekuensi dan memeriksa hasil baca grafik secara numerik.</p>
  <h4>Poin bahasan</h4><p>Pada panel tipis mesin bermassa modal 0,28 kg, sensor 0,014 kg memberi rasio massa yang dapat dibaca pada kurva koreksi.</p>
  <h4>Definisi &amp; notasi</h4><p>μ menyatakan rasio massa sensor terhadap massa modal, sedangkan δf = (f0 − fL)/f0 adalah fraksi penurunan frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung μ = ms/m, baca δf dari kurva, lalu verifikasi dengan δf = 1 − 1/√(1+μ) sebelum mengoreksi hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 0,28 kg, ms = 0,014 kg, dan f0 = 54 Hz, μ = 0,05 dan fL = 54√(0,28/0,294) = 52,70 Hz. Latihan: hitung δf dalam persen.</p>
  <h4>Batas Cakupan</h4><p>Grafik berlaku untuk model massa tambahan sederhana; tidak mewakili OMA dan bukan prosedur atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pembacaan kurva membantu menilai bias frekuensi sebelum parameter modal dibandingkan dengan model getaran.</p>
  <h4>Kesalahan umum</h4><p>Membaca kurva pada persen yang keliru karena memakai massa total sebagai pembilang rasio.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Batas rasio massa dan faktor keamanan memberi kriteria praktis pemilihan sensor untuk benda ringan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menentukan massa sensor maksimum dari batas rasio yang ditetapkan dan menerapkan faktor keamanan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Pada komponen mesin bermassa modal 0,50 kg, batas rasio 1 persen memberi batas massa sensor yang harus dipatuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>μb adalah rasio massa batas tanpa satuan, ms,maks massa sensor maksimum dalam kg, dan SF faktor keamanan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan ms,maks = μb m/SF; pilih sensor bermassa tidak melebihi hasil tersebut dan verifikasi rasio aktualnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 0,50 kg, μb = 0,01, dan SF = 1,1, ms,maks = 0,01 × 0,50/1,1 = 0,00455 kg atau 4,55 g. Latihan: uji sensor 4,2 g.</p>
  <h4>Batas Cakupan</h4><p>Batas ini adalah kriteria rekayasa untuk pengujian modal benda ringan, bukan ketentuan OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kriteria massa sensor mendukung keputusan apakah frekuensi dan bentuk modus yang terukur cukup mewakili benda uji.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor keamanan atau memakai massa sensor katalog tanpa memasukkan massa kabel dan perekat.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pemasangan yang buruk dapat mengubah respons terukur selain pengaruh massa sensor itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mengenali tiga gejala pemasangan buruk dan mengaitkannya dengan distorsi respons atau ketidakpastian parameter modal.</p>
  <h4>Poin bahasan</h4><p>Pada bilah kompresor bermassa modal 0,33 kg, perekat tebal atau kabel tertarik dapat mengganggu respons di sekitar 59 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah frekuensi dalam Hz, m massa modal dalam kg, dan ms massa sensor beserta aksesori yang ikut bergerak dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kekakuan dudukan, kelonggaran kabel, dan massa aksesori; ulangi pengukuran bila puncak FRF bergeser atau melebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 0,33 kg, ms = 0,011 kg, dan f0 = 59 Hz, model massa tambahan memberi fL = 59√(0,33/0,341) = 58,04 Hz. Latihan: bandingkan dengan hasil ukur.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan berlaku pada pengujian modal eksperimental benda mesin ringan; tidak mencakup OMA atau struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Dudukan dan kabel yang stabil membantu menjaga bentuk modus serta estimasi redaman dari FRF tetap dapat dipercaya.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan kabel sensor menggantung dan menarik benda uji sehingga batas kondisi bebas getar berubah.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 5</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Data massa, rentang, dan pemasangan pada katalog perlu diperiksa bersama kebutuhan benda uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyaring sensor dari katalog berdasarkan massa, sensitivitas, dan kecocokan pemasangan untuk pengukuran modal.</p>
  <h4>Poin bahasan</h4><p>Untuk dudukan sensor mesin bermassa modal 0,31 kg, sensor katalog bermassa 0,0048 kg perlu diuji dampak massanya.</p>
  <h4>Definisi &amp; notasi</h4><p>ms adalah massa sensor katalog dalam kg, m massa modal lokal dalam kg, dan S sensitivitas akselerometer dalam m/s² per satuan keluaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat massa dan metode dudukan dari katalog, hitung μ = ms/m, lalu periksa sensitivitas serta rentang frekuensi terhadap kebutuhan uji.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 0,31 kg, ms = 0,0048 kg, dan f0 = 72 Hz, fL = 72√(0,31/0,3148) = 71,45 Hz. Latihan: hitung μ dalam persen.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan komponen dibatasi pada sensor uji modal eksperimental; katalog bukan prosedur OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Massa dan sensitivitas sensor memengaruhi mutu FRF, sedangkan pemasangan berpengaruh pada bentuk modus yang teridentifikasi.</p>
  <h4>Kesalahan umum</h4><p>Memilih sensor hanya dari sensitivitas tanpa menilai massa, dudukan, kabel, dan rentang frekuensinya.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 5</p>
  </details>
  <details>
  <summary><h3>G. Kesalahan Pemasangan Sensor dan Massa Sensor pada Benda Ringan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan silang terhadap pendekatan analitik dapat mengungkap salah input atau salah satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat membandingkan prediksi hitungan tangan dengan frekuensi terukur dan menetapkan selisih relatif secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Pada penutup mesin bermassa modal 0,47 kg, sensor 0,006 kg memberi prediksi pergeseran yang dapat dicek melalui FRF.</p>
  <h4>Definisi &amp; notasi</h4><p>fH adalah frekuensi hitungan tangan dalam Hz, fU frekuensi ukur dalam Hz, dan e = |fU − fH|/fH × 100 persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fH = f0√[m/(m+ms)], tentukan e terhadap fU, lalu periksa kembali massa, satuan, lokasi, dan kekakuan dudukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 0,47 kg, ms = 0,006 kg, dan f0 = 67 Hz, fH = 67√(0,47/0,476) = 66,58 Hz. Latihan: jika fU = 66,70 Hz, hitung e.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini membandingkan model sederhana dengan pengukuran modal; tidak mencakup OMA maupun prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Selisih relatif membantu menilai konsistensi estimasi frekuensi sebelum mode shape dan redaman dibandingkan.</p>
  <h4>Kesalahan umum</h4><p>Menerima kecocokan frekuensi tanpa memeriksa kemungkinan salah lokasi sensor atau bentuk modus yang berubah.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Hubungan Pengujian Modal dengan Simulasi FEA Buku 23 sebagai Alat Pembanding</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi FEA sebagai pembanding hasil uji modal, dengan perhatian pada kriteria, risiko, komponen, hitungan tangan, dan praktik bengkel.</p>
  <details>
  <summary><h3>A. Hubungan Pengujian Modal dengan Simulasi FEA Buku 23 sebagai Alat Pembanding: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Hasil pengujian modal dibandingkan dengan prediksi FEA untuk menilai deviasi frekuensi dan kecukupan batas aman operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung deviasi frekuensi hasil uji terhadap pembanding dan memutuskan apakah nilai 4,07% memenuhi batas penerimaan 5%.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin berputar, bandingkan frekuensi uji 57,80 Hz dan pembanding FEA 60,25 Hz sebelum menetapkan batas operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi modal f dalam hertz (Hz), deviasi relatif δ dalam persen (%), dan faktor keamanan n tanpa satuan menyatakan rasio batas terhadap beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung δ = |f_uji − f_FEA|/f_FEA × 100%; terima sebagai pembanding bila δ ≤ 5%, lalu tetapkan faktor keamanan dari batas desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_uji = 57,80 Hz dan f_FEA = 60,25 Hz, δ = |57,80 − 60,25|/60,25 × 100% = 4,07%; nilai ini di bawah batas 5%. Latihan: tentukan keputusan penerimaan.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini membandingkan frekuensi modal terukur dengan hasil FEA yang tersedia, tanpa mengajarkan validasi FEA atau analisis OMA.</p>
  <h4>Keterkaitan</h4><p>Deviasi frekuensi perlu dibaca bersama redaman dan bentuk modus agar keputusan batas operasi tidak bergantung pada satu parameter.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut deviasi kecil sebagai faktor keamanan; deviasi adalah ukuran selisih, sedangkan faktor keamanan membandingkan kapasitas dengan tuntutan.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Pengujian Modal dengan Simulasi FEA Buku 23 sebagai Alat Pembanding: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kedekatan frekuensi alami dengan putaran operasi dapat memicu resonansi, sehingga perbandingan hasil uji dan simulasi perlu ditafsirkan hati-hati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengidentifikasi risiko resonansi dengan menghitung frekuensi alami sistem sederhana dan membandingkannya dengan frekuensi eksitasi mesin.</p>
  <h4>Poin bahasan</h4><p>Pada unit pompa dengan massa efektif 25 kg dan kekakuan 40.000 N/m, frekuensi alami perlu dibandingkan dengan eksitasi 7 Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa efektif m dinyatakan dalam kilogram (kg), kekakuan k dalam newton per meter (N/m), dan frekuensi alami f_n dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model satu derajat kebebasan, hitung f_n = √(k/m)/(2π), lalu bandingkan dengan frekuensi eksitasi dan periksa respons pada FRF.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 25 kg dan k = 40.000 N/m, √(k/m) = √1.600 = 40 rad/s, sehingga f_n = 40/(2π) = 6,37 Hz; eksitasi 7 Hz berdekatan. Latihan: jelaskan risiko resonansi.</p>
  <h4>Batas Cakupan</h4><p>Contoh memakai model satu derajat kebebasan dan data uji; pembanding FEA hanya dipakai untuk konteks, bukan prosedur validasi FEA atau OMA.</p>
  <h4>Keterkaitan</h4><p>Risiko resonansi ditentukan oleh frekuensi alami dan redaman modal, sehingga perlu ditautkan dengan estimasi parameter dari FRF.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan mode gagal hanya dari frekuensi yang berdekatan tanpa memeriksa amplitudo respons, redaman, dan kondisi operasi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Pengujian Modal dengan Simulasi FEA Buku 23 sebagai Alat Pembanding: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Data kekakuan komponen pada katalog dapat membantu menyaring pilihan, tetapi tetap perlu dicocokkan dengan pengukuran pada rakitan nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memperkirakan frekuensi alami rakitan dari massa dan kekakuan komponen, lalu menilai kecocokannya terhadap rentang operasi.</p>
  <h4>Poin bahasan</h4><p>Untuk dudukan motor bermassa efektif 36 kg dengan kekakuan katalog 72.000 N/m, periksa apakah mode terendah berada dekat putaran kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan k dalam newton per meter (N/m) menyatakan gaya per perpindahan, sedangkan massa efektif m dalam kilogram (kg) menentukan inersia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f_n = √(k/m)/(2π) sebagai penyaringan awal; verifikasi komponen terpasang melalui uji modal dan bandingkan hasilnya dengan data acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 72.000 N/m dan m = 36 kg, k/m = 2.000 s⁻², √(k/m) = 44,72 rad/s, lalu f_n = 44,72/(2π) = 7,12 Hz. Latihan: bandingkan dengan putaran 8 Hz.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan menganggap kekakuan linear dan massa efektif terpusat; data katalog dan FEA Buku 23 hanya menjadi pembanding awal, bukan pengganti uji.</p>
  <h4>Keterkaitan</h4><p>Pemilihan komponen mengubah kekakuan dan massa efektif, yang kemudian memengaruhi frekuensi serta bentuk modus terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai kekakuan katalog tanpa memeriksa kondisi pemasangan, arah pembebanan, dan kesesuaiannya dengan rakitan yang diuji.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Pengujian Modal dengan Simulasi FEA Buku 23 sebagai Alat Pembanding: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Hitungan tangan sederhana menyediakan pemeriksaan kewajaran independen bagi frekuensi modal hasil pengukuran dan nilai pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memeriksa kewajaran frekuensi model satu derajat kebebasan dan mengenali selisih yang layak ditelusuri lebih lanjut.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan kompresor bermassa efektif 32 kg dan kekakuan 78.956,84 N/m, hitung frekuensi perkiraan sebagai pemeriksaan silang.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi sudut ω_n dinyatakan dalam radian per detik (rad/s), dengan ω_n = √(k/m), sedangkan f_n dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ω_n = √(k/m), ubah menjadi f_n = ω_n/(2π), lalu bandingkan hasil hitungan dengan frekuensi uji dan angka pembanding.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan k = 78.956,84 N/m dan m = 32 kg, k/m = 2.467,40 s⁻², ω_n = 49,67 rad/s, sehingga f_n = 49,67/(2π) = 7,91 Hz. Latihan: bandingkan dengan hasil uji.</p>
  <h4>Batas Cakupan</h4><p>Model ini mengasumsikan satu derajat kebebasan dan kekakuan linear; hitungan tangan hanya pemeriksaan, bukan prosedur FEA Buku 23 atau OMA.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan frekuensi menjadi lebih bermakna bila ditinjau bersama bentuk modus dan redaman yang diperoleh dari pengujian modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan rad/s langsung dengan Hz; konversikan frekuensi sudut menggunakan pembagi 2π sebelum menilai selisih.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2.4</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Pengujian Modal dengan Simulasi FEA Buku 23 sebagai Alat Pembanding: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kondisi batas, pemasangan sensor, dan mutu pukulan dapat mengubah FRF sehingga hasil bengkel perlu ditinjau sebelum dibandingkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca menghitung deviasi frekuensi akibat perbedaan hasil ukur dan menetapkan pemeriksaan dasar pada sensor serta kondisi pemasangan.</p>
  <h4>Poin bahasan</h4><p>Pada rangka kipas dengan frekuensi uji 48,60 Hz dan pembanding 50,10 Hz, periksa ulang dudukan akselerometer dan kekencangan sambungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi respons frekuensi (FRF) mengaitkan respons dengan gaya; frekuensi f memakai hertz (Hz), dan gaya palu F memakai newton (N).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur FRF dengan palu impak dan akselerometer, ulangi pukulan yang konsisten, lalu hitung δ = |f_uji − f_acuan|/f_acuan × 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f_uji = 48,60 Hz dan f_acuan = 50,10 Hz, selisihnya 1,50 Hz dan δ = 1,50/50,10 × 100% = 2,99%. Latihan: tentukan pemeriksaan bengkel berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada uji modal eksperimental mesin; FEA Buku 23 hanya pembanding, tanpa OMA dan tanpa struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Mutu FRF memengaruhi estimasi frekuensi dan redaman, sedangkan kondisi batas juga memengaruhi bentuk modus yang terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima FRF dari pukulan ganda, sensor longgar, atau kondisi tumpuan yang berubah karena dapat menggeser estimasi parameter modal.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum uji palu impak, pemeriksaan hitungan, keputusan desain, notasi, persamaan, dan prosedur hitung modal.</p>
  <details>
  <summary><h3>A. Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan silang membandingkan frekuensi resonansi hasil uji dengan perkiraan model satu derajat kebebasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung frekuensi alami pendekatan dan membandingkannya dengan puncak FRF dalam batas selisih yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pada rangka bermassa efektif 40 kg dan kekakuan 64000 N/m, puncak FRF perlu diperiksa terhadap hitungan tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa efektif m bersatuan kg, kekakuan k bersatuan N/m, dan frekuensi alami f bersatuan Hz untuk pendekatan satu modus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f = (1/(2π))√(k/m), lalu bandingkan hasilnya dengan frekuensi puncak FRF dan laporkan selisih relatifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 40 kg dan k = 64000 N/m, f = √(64000/40)/(2π) = 40/(2π) = 6,37 Hz. Latihan: bandingkan nilai itu dengan puncak FRF 6,50 Hz.</p>
  <h4>Batas Cakupan</h4><p>Hitungan menganggap satu modus dominan dan redaman kecil; ini bukan OMA atau prosedur validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menghubungkan kekakuan dan massa efektif dengan frekuensi modal terukur pada subbab estimasi parameter.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyamakan frekuensi hitungan satu modus dengan hasil ukur tanpa memeriksa kondisi tumpuan dan massa sensor.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>B. Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pukulan, pemasangan sensor, dan pemilihan rentang respons dapat mengaburkan estimasi parameter modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali pengaruh benturan ganda dan menghitung rasio redaman dari lebar puncak FRF secara tepat.</p>
  <h4>Poin bahasan</h4><p>Pada rangka dengan puncak 19 Hz, benturan ganda atau sensor longgar dapat menggeser puncak dan mengubah estimasi redaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi batas bawah f1 dan atas f2 bersatuan Hz, sedangkan rasio redaman ζ tidak berdimensi pada metode setengah daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan f1 dan f2 pada tingkat setengah daya di sekitar puncak, lalu hitung ζ = (f2 − f1)/(2fn).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fn = 19 Hz, f1 = 18,2 Hz, dan f2 = 19,8 Hz, ζ = (19,8 − 18,2)/(2 × 19) = 0,0421 = 4,21%. Latihan: periksa ulang puncak bila pukulan memantul.</p>
  <h4>Batas Cakupan</h4><p>Metode setengah daya berlaku untuk modus terpisah dengan redaman ringan, bukan pengujian OMA atau struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Estimasi redaman melengkapi frekuensi dan bentuk modus untuk menilai mutu FRF hasil pengujian modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menerima FRF dengan benturan ganda, koherensi buruk, atau akselerometer yang pemasangannya mengubah respons rangka.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>C. Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan desain menimbang pemisahan frekuensi operasi, kekakuan rangka, dan hasil ukur modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan apakah jarak frekuensi operasi terhadap modus terukur cukup untuk menerima rancangan awal.</p>
  <h4>Poin bahasan</h4><p>Jika motor beroperasi pada 25 Hz dan modus rangka terukur 31,2 Hz, keputusan perlu mempertimbangkan margin frekuensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi operasi fo dan frekuensi modal fn dinyatakan dalam Hz; margin relatif dihitung terhadap fo dan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung margin = ((fn − fo)/fo) × 100%, lalu tinjau kembali risiko resonansi dan kebutuhan perubahan kekakuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fo = 25 Hz dan fn = 31,2 Hz, margin = ((31,2 − 25)/25) × 100% = 24,8%. Latihan: nilai apakah margin ini memenuhi kriteria proyek.</p>
  <h4>Batas Cakupan</h4><p>Keputusan memakai frekuensi ukur dan kondisi operasi yang ditetapkan; tidak mencakup validasi FEA Buku 23 atau OMA.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain memakai frekuensi dan redaman modal yang diperoleh dari pengujian serta pemeriksaan silang hitungan.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyatakan rancangan aman hanya dari selisih frekuensi tanpa menilai rentang putaran dan mutu pengukuran.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Konsistensi notasi dan satuan mencegah kekeliruan saat mengolah fungsi respons frekuensi dan parameter modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menuliskan satuan frekuensi, frekuensi sudut, dan FRF percepatan terhadap gaya secara konsisten.</p>
  <h4>Poin bahasan</h4><p>Pada pengukuran rangka, akselerometer mencatat percepatan dalam m/s² dan palu berinstrumentasi mengukur gaya dalam N.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi f bersatuan Hz, frekuensi sudut ω = 2πf bersatuan rad/s, dan inertans percepatan per gaya bersatuan m/s²/N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi f menjadi ω dengan ω = 2πf; nyatakan FRF percepatan terhadap gaya sebagai H(ω) = a(ω)/F(ω).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f = 12,5 Hz, ω = 2π × 12,5 = 78,54 rad/s. Jika a = 3 m/s² dan F = 6 N, H = 0,50 m/s²/N. Latihan: tulis satuan kedua kanal.</p>
  <h4>Batas Cakupan</h4><p>Notasi mengikuti pengukuran getaran linear dengan sensor terkalibrasi; tidak membahas prosedur FEA Buku 23 maupun OMA.</p>
  <h4>Keterkaitan</h4><p>Notasi yang seragam diperlukan untuk menafsirkan frekuensi, redaman, bentuk modus, dan FRF antar kanal.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur Hz dengan rad/s atau melaporkan FRF percepatan terhadap gaya tanpa satuan yang sesuai.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 6</p>
  </details>
  <details>
  <summary><h3>E. Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan modal menjelaskan pemisahan respons menjadi koordinat modus untuk sistem linear dengan modus ortogonal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerangkan bagaimana ortogonalitas massa dan kekakuan memisahkan persamaan gerak modal.</p>
  <h4>Poin bahasan</h4><p>Untuk modus dengan frekuensi sudut 50 rad/s dan rasio redaman 0,04, respons modal mengikuti persamaan orde dua.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat modal q bersatuan sesuai normalisasi modus, ωn bersatuan rad/s, ζ tanpa satuan, dan gaya modal Q bersatuan sesuai proyeksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan modus ortogonal, tiap koordinat memenuhi q̈ + 2ζωnq̇ + ωn²q = Q; proyeksikan gaya fisik ke bentuk modus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ωn = 50 rad/s dan ζ = 0,04, koefisien redaman ternormalisasi 2ζωn = 4 s⁻¹ dan ωn² = 2500 s⁻². Latihan: tulis persamaan untuk Q = 3.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan sistem linear, redaman modal, dan basis modus terhitung; tidak mencakup OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini mendasari superposisi modal dan menghubungkan ortogonalitas bentuk modus dengan respons terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengabaikan normalisasi bentuk modus karena nilai koordinat modal bergantung pada skala dan konvensi normalisasi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
  <details>
  <summary><h3>F. Studi Penutup: Pengujian Modal Rangka Dudukan Motor dengan Palu Impak: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Prosedur hitung merangkum akuisisi FRF, identifikasi puncak, dan estimasi parameter modal yang dapat diperiksa ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung massa efektif pendekatan dari kekakuan dan frekuensi alami hasil identifikasi modal.</p>
  <h4>Poin bahasan</h4><p>Gunakan rangka bermassa efektif 44 kg sebagai pemeriksaan akal, lalu bandingkan estimasi dengan frekuensi puncak FRF.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan k dinyatakan dalam N/m, frekuensi alami f dalam Hz, frekuensi sudut ω dalam rad/s, dan massa efektif m dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat gaya palu dan percepatan, bentuk FRF, identifikasi puncak, estimasi redaman, lalu hitung m = k/(2πf)² bila k diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 72000 N/m dan f = 6,43 Hz, m = 72000/(2π × 6,43)² = 44,11 kg. Latihan: bandingkan dengan massa efektif acuan 44 kg.</p>
  <h4>Batas Cakupan</h4><p>Langkah berlaku untuk uji palu impak pada rangka linear yang diuji; bukan OMA, validasi FEA Buku 23, atau struktur sipil besar.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini menyatukan pemeriksaan hitungan, FRF, estimasi frekuensi, redaman, dan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih puncak dari satu kanal saja tanpa memeriksa arah sensor, pengulangan pukulan, dan konsistensi bentuk modus.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan puncak FRF, penautannya ke bentuk modus, dan pemeriksaan hasil modal dari pengukuran mesin.</p>
  <details>
  <summary><h3>A. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Kenali besaran FRF, koordinat ukur, dan komponen bentuk modus sebelum menafsirkan puncak respons mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan satuan FRF dan menghitung hasil kali massa berbobot dua bentuk modus pada model dua koordinat.</p>
  <h4>Poin bahasan</h4><p>Pada rotor uji dua titik, puncak 68,40 Hz ditautkan ke bentuk modus; vektor modus dinormalisasi agar skala amplitudonya konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>FRF receptance H adalah perpindahan per gaya dalam m/N; bentuk modus φ tak berdimensi dan M menyatakan matriks massa dalam kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ortogonalitas dengan φ₁ᵀMφ₂=0; untuk M diagonal, hitung jumlah φ₁ᵢmᵢφ₂ᵢ pada semua koordinat ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk M=diag(3,2) kg, φ₁=(1,2) dan φ₂=(4,−3), hasil kali berbobot =3×1×4+2×2×(−3)=0 kg. Latihan: jelaskan arti ortogonalitas ini.</p>
  <h4>Batas Cakupan</h4><p>Contoh berlaku pada model linear dengan matriks massa simetris; pembandingan hasil dengan FEA Buku 23 bukan prosedur validasi FEA.</p>
  <h4>Keterkaitan</h4><p>Ortogonalitas membantu memahami decoupling persamaan modal yang digunakan saat menafsirkan puncak FRF.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut vektor modus ortogonal tanpa menyatakan matriks pembobot, sebab uji yang relevan memakai massa sistem.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2 (notasi dan representasi FRF)</p>
  </details>
  <details>
  <summary><h3>B. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Tinjau persamaan modal teredam dan asumsi yang memungkinkan respons sistem diuraikan menjadi kontribusi modus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kekakuan modal dari massa modal dan frekuensi sudut untuk satu modus terukur.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan motor, puncak 73,20 Hz diasumsikan berasal dari satu modus dominan dengan redaman kecil dan respons linear.</p>
  <h4>Definisi &amp; notasi</h4><p>Mᵣ adalah massa modal dalam kg, Kᵣ kekakuan modal dalam N/m, ωᵣ frekuensi sudut dalam rad/s, dan ζᵣ rasio redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk modus tak teredam, ωᵣ=2πfᵣ dan Kᵣ=Mᵣωᵣ²; hitung frekuensi sudut dahulu, lalu kuadratkan sebelum dikalikan massa.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Mᵣ=5,00 kg dan fᵣ=73,20 Hz, ωᵣ=2πfᵣ=459,93 rad/s dan Kᵣ=5,00×459,93²=1.057.678,02 N/m. Latihan: tentukan dampak redaman pada puncak.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk sistem linear dengan modus terpisah; bukan OMA dan bukan prosedur atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Persamaan modal menghubungkan frekuensi puncak dengan parameter massa dan kekakuan yang dipakai dalam estimasi modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan frekuensi dalam Hz langsung ke persamaan kekakuan tanpa mengubahnya menjadi frekuensi sudut rad/s.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 4.3 (estimasi parameter modal, massa dan kekakuan modal)</p>
  </details>
  <details>
  <summary><h3>C. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Ikuti urutan pemilihan puncak, pembacaan lebar pita, dan estimasi redaman dari FRF terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan rasio redaman dengan metode setengah daya dari frekuensi puncak dan dua frekuensi tepi.</p>
  <h4>Poin bahasan</h4><p>Pengukuran palu impak pada rangka pompa menunjukkan puncak 72,00 Hz; dua titik setengah daya dibaca pada kurva FRF.</p>
  <h4>Definisi &amp; notasi</h4><p>fₙ adalah frekuensi puncak dalam Hz, f₁ dan f₂ frekuensi setengah daya dalam Hz, sedangkan ζ adalah rasio redaman tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan f₁ dan f₂ pada amplitudo puncak dibagi √2, lalu hitung ζ≈(f₂−f₁)/(2fₙ) untuk redaman kecil dan modus terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika fₙ=72,00 Hz, f₁=70,00 Hz, dan f₂=74,00 Hz, maka ζ≈(74,00−70,00)/(2×72,00)=0,02778 atau 2,78%. Latihan: tandai tiga frekuensi pada grafik.</p>
  <h4>Batas Cakupan</h4><p>Metode ini sesuai untuk FRF linear dengan modus terpisah dan redaman kecil; tidak digunakan sebagai metode OMA.</p>
  <h4>Keterkaitan</h4><p>Estimasi redaman melengkapi frekuensi alami dan bentuk modus dalam identifikasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan mengambil titik setengah daya dari setengah amplitudo puncak, karena kriteria amplitudonya adalah puncak dibagi √2.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 10.5 (pengukuran respons frekuensi dan interpretasi puncak resonansi)</p>
  </details>
  <details>
  <summary><h3>D. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Latih pembacaan sumbu, satuan, dan pola respons pada tabel serta grafik FRF standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi frekuensi puncak dan rasio amplitudo dua titik ukur dari data FRF yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada balok uji mesin, tabel respons menunjukkan puncak 81,60 Hz; dua akselerometer membantu membedakan pola gerak modus.</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah amplitudo FRF dalam m/N, Aᵢ respons di titik i, dan rasio A₂/A₁ tak berdimensi untuk membandingkan gerak relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih nilai A terbesar pada rentang ukur, catat frekuensinya, lalu hitung rasio antartitik R=A₂/A₁ untuk membaca bentuk relatif modus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 81,60 Hz, A₁=0,24 mm/N dan A₂=0,60 mm/N, sehingga R=0,60/0,24=2,50. Latihan: simpulkan gerak relatif titik kedua.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan mengasumsikan kalibrasi kanal dan respons linear; grafik pembanding dari FEA Buku 23 tidak menggantikan validasi pengukuran.</p>
  <h4>Keterkaitan</h4><p>Rasio respons antartitik menjadi petunjuk awal bentuk modus sebelum dibandingkan dengan estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan amplitudo tanpa memastikan satuan, skala sumbu, dan kanal pengukuran telah konsisten.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2 (identifikasi frekuensi alami dan bentuk modus dari FRF)</p>
  </details>
  <details>
  <summary><h3>E. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Terapkan batas gaya dan respons uji yang ditetapkan agar pengukuran modal tidak membebani mesin secara berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan gaya palu terhadap batas uji yang ditetapkan sebelum pengambilan FRF.</p>
  <h4>Poin bahasan</h4><p>Uji rumah bantalan memakai palu impak; gaya puncak hasil ukur dibandingkan dengan batas internal yang disetujui untuk komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>F_batas adalah gaya maksimum yang diizinkan dalam N, F_uji gaya puncak terukur dalam N, dan n=F_batas/F_uji adalah faktor keamanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menguji, tetapkan F_batas dari persyaratan komponen; hitung n=F_batas/F_uji dan hentikan uji bila gaya melampaui batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan F_batas=1.200 N dan F_uji=480 N, n=1.200/480=2,50. Latihan: nyatakan apakah gaya uji berada di bawah batas yang ditetapkan.</p>
  <h4>Batas Cakupan</h4><p>Batas wajib mengikuti persetujuan keselamatan mesin dan tidak menggantikan penilaian risiko; bab ini tidak membahas struktur sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Pengendalian gaya menjaga mutu FRF sehingga puncak dan parameter modal dapat ditafsirkan dengan aman.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap faktor keamanan hasil hitung sebagai izin universal tanpa memeriksa batas komponen dan kondisi pemasangan.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 6 (pengolahan sinyal uji impak dan kalibrasi FRF)</p>
  </details>
  <details>
  <summary><h3>F. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kenali kesalahan akuisisi yang dapat menyamarkan puncak atau membuat bentuk modus tampak keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan resolusi frekuensi akuisisi dan menilai apakah lebar pita pengukuran memadai untuk puncak sasaran.</p>
  <h4>Poin bahasan</h4><p>Pada rangka kompresor dengan puncak sempit, durasi rekaman dan resolusi frekuensi diperiksa sebelum bentuk modus disimpulkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Δf adalah resolusi frekuensi dalam Hz dan T durasi rekaman dalam s; untuk rekaman seragam, Δf=1/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan resolusi yang dibutuhkan, lalu hitung T=1/Δf; periksa pula pemukulan ganda, kliping, koherensi, dan konsistensi titik ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk resolusi Δf=0,50 Hz, durasi minimum T=1/0,50=2,00 s. Latihan: jelaskan risiko jika durasi rekaman lebih singkat.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku pada akuisisi FRF eksperimental; tidak mencakup OMA, prosedur FEA Buku 23, atau pengujian sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Resolusi dan mutu sinyal menentukan ketelitian frekuensi puncak yang dipakai untuk estimasi redaman.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan puncak tidak ada hanya karena resolusi frekuensi terlalu kasar atau sinyal terpotong.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.4 (hubungan puncak FRF, fasa 90 derajat, dan bentuk modus)</p>
  </details>
  <details>
  <summary><h3>G. Latihan Membaca Puncak FRF dan Mengaitkannya dengan Bentuk Modus: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pilih sensor dan perangkat uji dari spesifikasi katalog dengan mempertimbangkan pengaruhnya terhadap respons modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio massa sensor terhadap massa modal dan menilai kelayakan pemilihan sensor.</p>
  <h4>Poin bahasan</h4><p>Akselerometer untuk rangka kipas dipilih dari katalog dengan memperhatikan massa, rentang frekuensi, sensitivitas, dan kapasitas ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>m_s adalah massa sensor dalam kg, Mᵣ massa modal dalam kg, dan r=m_s/Mᵣ rasio massa tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung r=m_s/Mᵣ; bandingkan dengan kriteria pengaruh massa yang ditetapkan untuk uji, lalu periksa sensitivitas dan rentang frekuensi katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_s=0,18 kg dan Mᵣ=36,00 kg, r=0,18/36,00=0,005 atau 0,50%. Latihan: nilai pengaruh massa terhadap modus.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan komponen mengacu pada spesifikasi katalog dan sasaran uji; pembandingan dengan FEA Buku 23 hanya sebagai pembanding.</p>
  <h4>Keterkaitan</h4><p>Massa sensor dapat mengubah respons terukur, sehingga pemilihannya terkait dengan validasi parameter modal terhadap pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih akselerometer hanya dari sensitivitas tanpa memeriksa massa, rentang frekuensi, dan kapasitas ukur.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 7 (evaluasi kualitas pengukuran dan koherensi)</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Modal Massa dan Modal Kekakuan dari Parameter Hasil Identifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan parameter hasil identifikasi dengan massa dan kekakuan modal, pemilihan komponen, serta pemeriksaan silang hitungan.</p>
  <details>
  <summary><h3>A. Modal Massa dan Modal Kekakuan dari Parameter Hasil Identifikasi: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan tabel dan grafik membantu menafsirkan massa serta kekakuan modal berdasarkan frekuensi teridentifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kekakuan modal dari massa modal dan frekuensi teridentifikasi, lalu memeriksa konsistensi satuan SI.</p>
  <h4>Poin bahasan</h4><p>Pada rotor uji bermassa modal 45 kg dengan frekuensi 6 Hz, bandingkan nilai kekakuan hitungan dengan tabel hasil identifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa modal m dalam kg, frekuensi alami f dalam Hz, frekuensi sudut ω dalam rad/s, dan kekakuan modal k dalam N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca m dan f pada tabel, hitung ω = 2πf, lalu tentukan kekakuan modal k = mω² dan cocokkan dengan grafik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 45 kg dan f = 6 Hz, ω = 2π(6) = 37,70 rad/s dan k = 45(37,70)² = 63.955,04 N/m. Latihan: periksa pembulatan k dari nilai ω sebelum pembulatan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk model modal linear dengan parameter teridentifikasi; bukan OMA atau prosedur dan validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hasil pembacaan menjadi dasar menilai konsistensi frekuensi, redaman, dan bentuk modus pada bab identifikasi modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyamakan frekuensi dalam Hz dengan frekuensi sudut dalam rad/s saat menghitung kekakuan modal.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing, Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Modal Massa dan Modal Kekakuan dari Parameter Hasil Identifikasi: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Kriteria batas aman menilai apakah parameter modal hasil identifikasi memenuhi batas rancangan yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kekakuan modal teridentifikasi dan membandingkannya dengan batas minimum rancangan menggunakan rasio keamanan.</p>
  <h4>Poin bahasan</h4><p>Untuk dudukan pompa dengan massa modal 52 kg dan frekuensi 5 Hz, tentukan apakah kekakuannya melampaui batas minimum 48.000 N/m.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan modal k dinyatakan dalam N/m, batas minimum k_min dalam N/m, dan faktor keamanan n adalah rasio tak berdimensi k terhadap k_min.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k = m(2πf)², kemudian evaluasi n = k/k_min; nyatakan penerimaan hanya jika n ≥ 1,00 dan batas telah disepakati.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 52 kg, f = 5 Hz, dan k_min = 48.000 N/m, k = 52(31,42)² = 51.321,94 N/m; n = 51.321,94/48.000 = 1,07. Latihan: tafsirkan hasil rasio.</p>
  <h4>Batas Cakupan</h4><p>Kriteria hanya berlaku pada batas rancangan yang ditetapkan untuk mesin uji; tidak mencakup OMA, FEA Buku 23, atau struktur sipil.</p>
  <h4>Keterkaitan</h4><p>Rasio keamanan memakai massa dan frekuensi modal yang dibaca pada subbab A serta ketidakpastian identifikasi yang dibahas sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Hindari menyebut rasio k terhadap batas sebagai faktor keamanan sah tanpa memastikan batas dan ketidakpastian pengukuran.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Modal Massa dan Modal Kekakuan dari Parameter Hasil Identifikasi: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Mode gagal dapat muncul ketika parameter modal menyimpang atau respons mesin mendekati kondisi resonansi berbahaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali risiko resonansi dengan membandingkan frekuensi eksitasi mesin dan frekuensi modal hasil identifikasi.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin bermassa modal 38 kg, frekuensi 8 Hz yang berdekatan dengan harmonik putaran dapat meningkatkan respons getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi modal f_n dan frekuensi eksitasi f_e bersatuan Hz, massa modal m bersatuan kg, serta kekakuan modal k bersatuan N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k = m(2πf_n)², lalu bandingkan f_e dengan f_n dan tinjau respons terukur untuk mengenali kedekatan resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 38 kg dan f_n = 8 Hz, ω = 2π(8) = 50,27 rad/s dan k = 38(50,27)² = 96.011,52 N/m. Latihan: bandingkan dengan eksitasi 7,8 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada mode gagal getaran mesin yang diuji; tidak mencakup OMA, validasi FEA Buku 23, atau struktur sipil besar.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan resonansi menghubungkan frekuensi modal dan bentuk modus dengan spektrum respons serta redaman hasil identifikasi.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyimpulkan mesin aman hanya dari kekakuan modal tanpa memeriksa frekuensi eksitasi dan respons terukur.</p>
  <p><strong>Sumber:</strong> Rao (2018), Mechanical Vibrations, Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Modal Massa dan Modal Kekakuan dari Parameter Hasil Identifikasi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Data katalog dapat membantu memilih komponen, tetapi perlu dicocokkan dengan parameter modal dan kondisi pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kekakuan modal hasil identifikasi dengan nilai katalog komponen dalam satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Untuk dudukan motor bermassa modal 61 kg dan frekuensi 4 Hz, bandingkan kekakuan hasil identifikasi dengan spesifikasi katalog.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa modal m bersatuan kg, frekuensi f bersatuan Hz, kekakuan k bersatuan N/m, dan nilai katalog harus merujuk arah pembebanan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung k = m(2πf)², samakan arah dan kondisi batas dengan katalog, lalu bandingkan selisih relatif terhadap nilai acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 61 kg dan f = 4 Hz, ω = 2π(4) = 25,13 rad/s dan k = 61(25,13)² = 38.530,94 N/m. Latihan: bandingkan dengan katalog 40.000 N/m.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan berlaku untuk komponen mesin dengan kondisi pemasangan yang sebanding; bukan OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemilihan komponen memakai nilai modal hasil identifikasi dan hasil pemeriksaan batas aman pada subbab sebelumnya.</p>
  <h4>Kesalahan umum</h4><p>Hindari membandingkan kekakuan katalog pada satu arah dengan kekakuan modal pada arah yang berbeda.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing, Bab 3.2</p>
  </details>
  <details>
  <summary><h3>E. Modal Massa dan Modal Kekakuan dari Parameter Hasil Identifikasi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan silang sederhana membantu menemukan salah hitung sebelum parameter modal digunakan dalam keputusan teknis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memeriksa hasil identifikasi dengan menghitung ulang kekakuan modal dari massa modal dan frekuensi alami terukur.</p>
  <h4>Poin bahasan</h4><p>Pada unit ventilator bermassa modal 43 kg dan frekuensi alami 7 Hz, hitungan tangan memeriksa keluaran perangkat lunak identifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa modal m dinyatakan dalam kg, frekuensi alami f dalam Hz, frekuensi sudut ω dalam rad/s, dan kekakuan modal k dalam N/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan k = m(2πf)² sebagai pemeriksaan, hitung ulang dengan angka tak dibulatkan, lalu catat selisih terhadap keluaran identifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 43 kg dan f = 7 Hz, ω = 2π(7) = 43,98 rad/s dan k = 43(43,98)² = 83.180,99 N/m. Latihan: hitung selisih bila keluaran 83.000 N/m.</p>
  <h4>Batas Cakupan</h4><p>Hitungan silang mengasumsikan model linear satu modus; bukan pengganti validasi pengukuran, OMA, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menguji konsistensi parameter frekuensi dan massa modal sebelum digunakan untuk evaluasi kekakuan.</p>
  <h4>Kesalahan umum</h4><p>Jangan membulatkan frekuensi sudut terlalu awal karena pembulatan dapat menggeser nilai kekakuan hasil pemeriksaan.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pengujian mesin terpasang dan komponen bebas, dari pemilihan hingga pemeriksaan hasil modal.</p>
  <details>
  <summary><h3>A. Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Komponen dipilih dari data katalog yang relevan, lalu kondisi tumpuan dan pemasangannya dicatat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih satu komponen katalog dan menghitung frekuensi alami perkiraan dari massa serta kekakuan yang tersedia.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan pompa bermassa 48 kg, bandingkan kekakuan katalog 76.000 N/m dengan kondisi tumpuan aktual sebelum memilih komponen uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa m dinyatakan dalam kg, kekakuan ekuivalen k dalam N/m, dan frekuensi alami f_n dalam Hz untuk model satu derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan f_n = √(k/m)/(2π); cocokkan hasil dengan rentang sensor, lalu catat apakah komponen diuji bebas atau tetap terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=48 kg dan k=76.000 N/m, f_n=√(76.000/48)/(2π)=6,33 Hz. Latihan: hitung f_n komponen lain dengan m=44 kg dan k=70.000 N/m.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan berlaku untuk model linier satu derajat kebebasan; bukan prosedur FEA Buku 23 atau analisis operasional tanpa eksitasi terukur.</p>
  <h4>Keterkaitan</h4><p>Nilai katalog menjadi pembanding awal bagi frekuensi hasil estimasi modal dan pengujian respons frekuensi pada bab terkait.</p>
  <h4>Kesalahan umum</h4><p>Hindari memakai kekakuan katalog tanpa memeriksa apakah cara penjepitan dan kondisi batasnya sama dengan konfigurasi mesin.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 2</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Hitungan sederhana membantu mendeteksi hasil uji yang tidak masuk akal sebelum parameter modal ditafsirkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa frekuensi alami hitungan tangan dan membandingkannya dengan puncak FRF terukur menggunakan selisih relatif.</p>
  <h4>Poin bahasan</h4><p>Untuk rotor bermassa 52 kg dengan kekakuan dudukan 82.000 N/m, bandingkan perkiraan frekuensi dengan puncak FRF hasil pukulan terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi hitungan tangan f_h dan frekuensi hasil uji f_u diukur dalam Hz; galat relatif e dinyatakan sebagai persentase.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f_h=√(k/m)/(2π), lalu e=|f_u−f_h|/f_h×100%; selidiki perbedaan besar melalui tumpuan dan mutu pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=52 kg dan k=82.000 N/m, f_h=√(82.000/52)/(2π)=6,32 Hz; jika f_u=6,70 Hz, e=6,01%. Latihan: nilai kemungkinan penyebab selisih itu.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku sebagai pendekatan linier lokal; tidak menggantikan validasi FEA Buku 23 ataupun analisis modal operasional.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang menghubungkan parameter massa dan kekakuan dengan frekuensi alami serta puncak fungsi respons frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan puncak FRF dengan hitungan tangan tanpa memastikan arah ukur dan kondisi tumpuan serupa.</p>
  <p><strong>Sumber:</strong> Rao (2018), Mechanical Vibrations, Bab 6.3</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pemasangan sensor dan pemberian eksitasi dapat mengubah mutu data modal yang dikumpulkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali tiga sumber kesalahan bengkel dan menetapkan pemeriksaan sebelum menerima data FRF untuk estimasi modal.</p>
  <h4>Poin bahasan</h4><p>Pada rumah bantalan 46 kg, pukulan ganda, kabel sensor longgar, atau titik palu dekat nodus dapat mengaburkan puncak resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>FRF H(ω) adalah rasio respons terhadap gaya; percepatan berunit m/s², gaya N, dan frekuensi sudut ω berunit rad/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa koherensi, bentuk pulsa gaya, dan kekencangan akselerometer; ulangi pukulan tunggal bila puncak FRF melebar atau berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=46 kg dan k=73.500 N/m, f_n=√(73.500/46)/(2π)=6,36 Hz. Latihan: periksa apakah puncak 6,36 Hz tetap muncul setelah sensor dikencangkan.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini berlaku untuk uji modal dengan eksitasi terukur pada mesin atau komponen; tidak mencakup OMA maupun struktur sipil besar.</p>
  <h4>Keterkaitan</h4><p>Mutu FRF menentukan keandalan estimasi frekuensi, redaman, dan bentuk modus yang dipakai dalam validasi pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Hindari menerima data dari pukulan ganda atau sensor yang bergerak karena keduanya merusak keterulangan FRF.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, Mechanical vibration and shock, Bagian 5</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan akhir mempertimbangkan selisih frekuensi, fungsi mesin, dan kondisi batas yang benar-benar terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih konfigurasi pengujian akhir dengan membandingkan frekuensi terukur, frekuensi sasaran, dan toleransi rancangan.</p>
  <h4>Poin bahasan</h4><p>Pada rumah gearbox bermassa 55 kg, keputusan memakai komponen terpasang perlu mempertimbangkan kekakuan rangka dan jalur transmisi getaran.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi rancangan f_r dan frekuensi terukur f_u berunit Hz; rasio selisih d adalah |f_u−f_r|/f_r tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan konfigurasi yang mewakili operasi, hitung d, lalu terima keputusan bila d berada di bawah batas rancangan yang disepakati.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=55 kg dan k=90.000 N/m, f_r=√(90.000/55)/(2π)=6,44 Hz. Jika batas d=10%, tentukan penerimaan saat f_u=6,80 Hz. Latihan: jelaskan pilihan uji.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini membatasi validasi pada data getaran terukur; bukan prosedur atau validasi FEA Buku 23 dan bukan OMA.</p>
  <h4>Keterkaitan</h4><p>Keputusan konfigurasi menentukan apakah bentuk modus terukur mewakili komponen bebas atau sistem mesin beserta dudukannya.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyetujui desain hanya karena frekuensi cocok bila bentuk modus atau kondisi tumpuannya berbeda nyata.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi seragam mencegah tertukarnya parameter hasil estimasi dengan besaran masukan pengujian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendefinisikan frekuensi, redaman, dan massa modal beserta satuan SI untuk satu hasil pengujian.</p>
  <h4>Poin bahasan</h4><p>Pada uji komponen dengan peluruhan bebas, catat puncak berurutan dan gunakan amplitudonya untuk memperkirakan redaman modal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ tidak bersatuan, logaritma decrement δ tidak bersatuan, frekuensi f berunit Hz, dan massa modal m_n berunit kg.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari amplitudo puncak berjarak satu siklus, hitung δ=ln(x₁/x₂), lalu ζ=δ/√(4π²+δ²) untuk redaman kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ=0,314, maka ζ=0,314/√(4π²+0,314²)=0,0499 atau 4,99%. Latihan: hitung ζ untuk δ=0,250 dan bulatkan dua desimal dalam persen.</p>
  <h4>Batas Cakupan</h4><p>Hubungan ini mengasumsikan redaman viskos linier dan peluruhan bebas satu modus; tidak berlaku sebagai analisis OMA.</p>
  <h4>Keterkaitan</h4><p>Notasi redaman melengkapi frekuensi dan bentuk modus sebagai parameter yang diekstrak dari pengukuran modal.</p>
  <h4>Kesalahan umum</h4><p>Hindari menulis rasio redaman sebagai persen tanpa menandai konversinya dari nilai ζ tak bersatuan.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 3.2</p>
  </details>
  <details>
  <summary><h3>F. Pengujian Modal Mesin yang Terpasang versus Komponen Bebas di Meja Uji: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kerja menjelaskan kapan koordinat modal dapat dipakai untuk menyederhanakan respons sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk persamaan modal teredam satu modus dan menyebutkan asumsi yang mendukung pemisahan koordinat.</p>
  <h4>Poin bahasan</h4><p>Pada uji komponen di meja, superposisi respons hanya layak bila modus terukur cukup terpisah dan sistem berperilaku linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat modal q berunit m, massa modal m_n berunit kg, kekakuan modal k_n berunit N/m, dan gaya modal Q berunit N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan m_n q̈+c_n q̇+k_n q=Q; bagi dengan m_n untuk memperoleh persamaan modal ternormalisasi dan susun respons tiap modus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m_n=4 kg dan k_n=16.000 N/m, f_n=√(16.000/4)/(2π)=10,07 Hz. Latihan: hitung f_n bila k_n=18.000 N/m dengan massa sama.</p>
  <h4>Batas Cakupan</h4><p>Persamaan berlaku untuk sistem linier dengan modus ortogonal dan parameter teridentifikasi; bukan prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Ortogonalitas memungkinkan decoupling persamaan gerak, sedangkan parameter modal hasil uji mengisi persamaan setiap modus.</p>
  <h4>Kesalahan umum</h4><p>Jangan menganggap persamaan modal terpisah bila kopling, nonlinieritas, atau kedekatan frekuensi belum diperiksa.</p>
  <p><strong>Sumber:</strong> Rao (2018), Mechanical Vibrations, Bab 6.3</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun cara merekam posisi sensor, orientasi ukur, dan keputusan pengujian agar hasil modal dapat ditinjau ulang.</p>
  <details>
  <summary><h3>A. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Uraikan keputusan akhir tentang posisi dan orientasi sensor serta alasan teknis pemilihannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun skema sensor yang menunjukkan titik ukur, arah positif, titik referensi, dan alasan pemilihan tiap lokasi.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin sepanjang 1,20 m, tempatkan sensor di tiga lokasi yang mewakili ujung, tengah, dan sisi dekat tumpuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat x menyatakan posisi ukur dalam m dari datum; vektor arah e_x, e_y, dan e_z menyatakan sumbu ukur tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan datum, ukur koordinat x tiap sensor, lalu catat arah e_i dan alasan pemilihan titik agar bentuk modus teramati.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka 1,20 m diukur pada x=0,20 m, 0,60 m, dan 1,00 m; jarak antartitik sama, yaitu 0,40 m. Latihan: hitung jarak rata-rata, hasilnya 0,40 m.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini berlaku untuk pengujian modal dengan sensor terpasang; bukan prosedur validasi FEA Buku 23 atau pengujian struktur sipil.</p>
  <h4>Keterkaitan</h4><p>Koordinat dan arah sensor menjadi dasar pembentukan bentuk modus terukur serta perbandingan dengan prediksi model getaran.</p>
  <h4>Kesalahan umum</h4><p>Menggambar posisi sensor tanpa datum atau arah positif membuat koordinat dan tanda respons sulit ditafsirkan ulang.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 4.2</p>
  </details>
  <details>
  <summary><h3>B. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Tegaskan simbol, satuan SI, dan konvensi arah agar data sensor dapat dibaca tanpa ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memberi simbol dan satuan SI pada koordinat, percepatan, gaya, serta respons frekuensi dalam tabel laporan.</p>
  <h4>Poin bahasan</h4><p>Untuk motor 1.450 putaran per menit, laporkan percepatan sensor dalam m/s² dan gaya palu dalam N, bukan satuan campuran.</p>
  <h4>Definisi &amp; notasi</h4><p>a menyatakan percepatan dalam m/s², F gaya dalam N, dan H(ω) fungsi respons frekuensi dengan satuan (m/s²)/N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan H(ω)=A(ω)/F(ω); tulis satuan pembilang dan penyebut, lalu periksa bahwa satuan fungsi respons konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika amplitudo percepatan 3,6 m/s² dan gaya 12 N, maka |H|=3,6/12=0,30 (m/s²)/N. Latihan: hitung |H| untuk 4,2 m/s² dan 14 N, hasilnya 0,30 (m/s²)/N.</p>
  <h4>Batas Cakupan</h4><p>Notasi ini berlaku untuk pengukuran respons dengan gaya masukan terukur; tidak mencakup OMA yang tidak memakai gaya terukur.</p>
  <h4>Keterkaitan</h4><p>Satuan dan notasi yang konsisten mendukung estimasi frekuensi, redaman, dan bentuk modus dari fungsi respons frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur percepatan dalam g dengan m/s² tanpa konversi dapat menghasilkan skala fungsi respons yang keliru.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, Klausul 6</p>
  </details>
  <details>
  <summary><h3>C. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan persamaan kerja dan asumsi yang menghubungkan arah sensor dengan respons struktur terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan proyeksi respons pada sumbu sensor dan menyatakan asumsi yang diperlukan untuk menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan pompa dengan sensor membentuk sudut 30 derajat terhadap arah gerak, respons terukur merupakan proyeksi gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>a_s adalah percepatan pada sumbu sensor dalam m/s², a adalah vektor percepatan, dan e_s adalah vektor satuan arah sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arah sensor yang membentuk sudut θ, hitung a_s=e_s·a; gunakan proyeksi ini bila gerak dan orientasi sensor diketahui.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a=2,00 m/s² dan θ=60°, maka a_s=2,00 cos 60°=1,00 m/s². Latihan: untuk θ=45° dan a=2,00 m/s², hasilnya 1,41 m/s².</p>
  <h4>Batas Cakupan</h4><p>Proyeksi berlaku untuk sensor terpasang kaku dan orientasi terukur; tidak menggantikan analisis OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Proyeksi arah ukur memengaruhi amplitudo bentuk modus dan perlu dipertimbangkan saat membandingkan respons antartitik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sumbu sensor sejajar arah gerak tanpa memeriksa orientasi dapat mengecilkan amplitudo yang dilaporkan.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 3.3</p>
  </details>
  <details>
  <summary><h3>D. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Susun urutan kerja pengukuran dan pengolahan agar dokumentasi susunan sensor dapat direproduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan pencatatan koordinat, pemasangan sensor, pemeriksaan kanal, dan pengarsipan data dengan langkah terverifikasi.</p>
  <h4>Poin bahasan</h4><p>Pada poros uji sepanjang 1,80 m, catat titik sensor, arah ukur, kanal akuisisi, dan titik tumbukan sebelum pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>N menyatakan jumlah kanal aktif, x_i posisi kanal ke-i dalam m, dan s_i arah ukurnya berdasarkan sumbu koordinat benda uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri indeks i pada tiap kanal, catat pasangan (x_i,s_i), periksa polaritas dengan gerak uji, lalu simpan tabel beserta sketsa.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk empat kanal dengan x=0,15; 0,45; 0,75; dan 1,05 m, jarak rata-rata ialah (1,05−0,15)/3=0,30 m. Latihan: tentukan jumlah sela, yaitu 3.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini berlaku bagi pengujian eksperimental dengan kanal teridentifikasi; tidak menetapkan prosedur validasi model FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Urutan pencatatan yang konsisten memudahkan penggabungan pengukuran respons dengan estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Menukar nomor kanal setelah pemasangan tanpa memperbarui sketsa membuat pasangan koordinat dan data respons salah.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, Klausul 7</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pandukan pembacaan tabel koordinat dan grafik respons dengan memperhatikan skala serta arah ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali kanal, koordinat, arah, dan puncak respons pada grafik tanpa menyamakan amplitudo dengan frekuensi.</p>
  <h4>Poin bahasan</h4><p>Grafik respons mesin 1.200 putaran per menit dapat menampilkan puncak pada 40 Hz; tandai kanal dan arah ukur terkait.</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah frekuensi dalam Hz, |H| magnitudo fungsi respons, dan φ fase respons dalam derajat pada kanal yang disebutkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca frekuensi puncak dari sumbu horizontal, magnitudo dari sumbu vertikal, lalu cocokkan kanal dan arah pada legenda.</p>
  <h4>Contoh &amp; latihan</h4><p>Puncak pada 36 Hz memiliki |H|=0,24 (m/s²)/N, sedangkan puncak kedua 54 Hz memiliki 0,18 (m/s²)/N; selisih frekuensi 18 Hz. Latihan: sebutkan puncak terbesar, yaitu pada 36 Hz.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan ini berlaku untuk grafik FRF dari pengujian dengan masukan terukur; bukan analisis OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Puncak FRF membantu memperkirakan frekuensi modal, sedangkan pola kanal dan fase mendukung interpretasi bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Membaca skala logaritmik sebagai skala linear menyebabkan perbandingan magnitudo antarpuncak tidak tepat.</p>
  <p><strong>Sumber:</strong> Inman (2014), Bab 7.2</p>
  </details>
  <details>
  <summary><h3>F. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Bahas batas operasi sensor dan pemasangan agar pengukuran tidak melampaui rentang yang ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan respons terukur dengan batas sensor dan menghitung margin operasi sebelum pengambilan data.</p>
  <h4>Poin bahasan</h4><p>Akselerometer dengan rentang 50 m/s² dipasang pada rumah bantalan; respons puncak harus tetap di bawah rentang kerjanya.</p>
  <h4>Definisi &amp; notasi</h4><p>a_p adalah percepatan puncak terukur dalam m/s², a_b batas sensor dalam m/s², dan n=a_b/a_p faktor margin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung n=a_b/a_p; pastikan a_p<a_b dan ikuti batas beban, frekuensi, serta pemasangan yang ditetapkan pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan a_b=42 m/s² dan a_p=14 m/s², n=42/14=3,00; respons memakai sepertiga rentang. Latihan: jika a_p=21 m/s², n=2,00.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini memeriksa rentang sensor dan bukan sertifikasi keselamatan mesin, OMA, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Rentang sensor yang memadai menjaga mutu data untuk estimasi frekuensi, redaman, dan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas frekuensi atau kapasitas pemasangan sensor meski amplitudo masih berada dalam rentang.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, Klausul 5</p>
  </details>
  <details>
  <summary><h3>G. Dokumentasi Susunan Sensor dan Arah Ukur pada Laporan Pengujian Modal: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi kegagalan dokumentasi dan pemasangan yang dapat merusak interpretasi data pengujian modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menemukan pertukaran kanal, polaritas terbalik, sensor longgar, dan arah ukur yang tidak tercatat sebelum analisis.</p>
  <h4>Poin bahasan</h4><p>Pada rangka kipas 0,90 m, ketidakcocokan kanal atau kabel longgar dapat memberi respons yang tidak mewakili titik ukur.</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah rasio amplitudo dua kanal tanpa dimensi, sedangkan tanda positif atau negatif menyatakan polaritas respons relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan respons uji antar-kanal, periksa polaritas dan kekencangan sensor, lalu ulangi rekaman bila hasil menyimpang dari pemeriksaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal A mencatat 1,6 m/s² dan kanal B 0,8 m/s²; r=1,6/0,8=2,00. Latihan: bila kanal B tertukar menjadi 1,6 m/s², r=1,00.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini berlaku untuk kendali mutu pengukuran modal eksperimen; tidak mencakup OMA maupun validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kegagalan menjaga keterlacakan data yang diperlukan untuk membandingkan bentuk modus dengan pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Menerima data tanpa memeriksa polaritas dan identitas kanal dapat membalik atau menukar komponen bentuk modus.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Bab 4.4</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengujian Modal dengan Pengguncang (Shaker) Sekilas sebagai Alternatif Palu Impak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan shaker untuk eksitasi terkontrol, akuisisi FRF, estimasi parameter modal, dan pemeriksaan keselamatan uji.</p>
  <details>
  <summary><h3>A. Pengujian Modal dengan Pengguncang (Shaker) Sekilas sebagai Alternatif Palu Impak: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Uraikan alur uji shaker terkontrol, mulai dari pemasangan sensor hingga pengambilan FRF dan estimasi parameter modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan uji shaker dan menghitung frekuensi alami pendekatan dari massa serta kekakuan ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan mesin 52 kg dengan kekakuan ekuivalen 82.000 N/m, jelaskan pemilihan titik eksitasi dan respons akselerometer.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa m bersatuan kg, kekakuan k bersatuan N/m, frekuensi alami fn bersatuan Hz, dan simpangan x bersatuan m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan arah ukur, pasang shaker dan sensor, sapukan frekuensi secara terkendali, lalu hitung fn = √(k/m)/(2π) dan periksa FRF.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 49 kg dan k = 78.000 N/m, fn = √(78.000/49)/(2π) = 6,35 Hz setelah pembulatan 2 desimal. Latihan: tentukan respons yang perlu diperiksa di sekitar resonansi.</p>
  <h4>Batas Cakupan</h4><p>Contoh berlaku untuk respons linier mesin uji dan tidak mencakup OMA atau prosedur maupun validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Frekuensi hasil sapuan menjadi petunjuk awal untuk membandingkan frekuensi modal dan bentuk modus dari analisis lain.</p>
  <h4>Kesalahan umum</h4><p>Hindari memasang shaker tanpa memeriksa arah gaya, kekakuan batang penghubung, dan pengaruh massa tambahan pada struktur.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 3.</p>
  </details>
  <details>
  <summary><h3>B. Pengujian Modal dengan Pengguncang (Shaker) Sekilas sebagai Alternatif Palu Impak: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Bahas pembacaan tabel sapuan, grafik FRF, dan indikator mutu data untuk eksitasi sinus atau acak terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung FRF perpindahan per gaya dari satu pasangan data dan mengenali puncak resonansi pada grafik.</p>
  <h4>Poin bahasan</h4><p>Untuk rangka mesin dengan gaya shaker 12 N dan respons perpindahan 1,8 mm, jelaskan rasio FRF serta satuan sumbu grafik.</p>
  <h4>Definisi &amp; notasi</h4><p>FRF perpindahan H bersatuan m/N, respons X bersatuan m, dan gaya eksitasi F bersatuan N pada frekuensi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tiap frekuensi, hitung H = X/F, tandai puncak amplitudo, lalu cocokkan dengan fase dan koherensi sebelum menerima data.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika F = 12 N dan X = 1,8 mm = 0,0018 m, maka |H| = 0,0018/12 = 0,00015 m/N. Latihan: jelaskan perubahan grafik bila respons meningkat.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan ini berlaku untuk FRF dengan input terukur dan tidak mencakup OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Puncak FRF membantu memperkirakan frekuensi modal, sedangkan lebar puncak memberi petunjuk redaman.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan FRF jika satuan gaya, satuan respons, rentang frekuensi, atau skala grafik berbeda.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, Mechanical vibration and shock, Part 5.</p>
  </details>
  <details>
  <summary><h3>C. Pengujian Modal dengan Pengguncang (Shaker) Sekilas sebagai Alternatif Palu Impak: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Tetapkan pemeriksaan gaya, percepatan, dan kapasitas komponen sebelum shaker dijalankan pada struktur mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan gaya dinamis dari massa bergerak dan percepatan serta membandingkannya dengan batas kerja.</p>
  <h4>Poin bahasan</h4><p>Pada uji dudukan pompa, massa bergerak shaker 1,4 kg mengalami percepatan puncak 18 m/s²; bandingkan gaya dengan batas 40 N.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya dinamis F bersatuan N, massa bergerak m bersatuan kg, percepatan a bersatuan m/s², dan faktor keamanan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung F = ma, lalu faktor keamanan n = Fizin/Fkerja; hentikan uji bila gaya kerja melampaui batas komponen terpasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 1,4 kg dan a = 18 m/s², F = 1,4 × 18 = 25,20 N; terhadap batas 40 N, n = 40/25,20 = 1,59. Latihan: evaluasi kecukupan batas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini untuk mesin dan perlengkapan uji laboratorium, bukan struktur sipil besar, OMA, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Batas gaya berkaitan dengan pemilihan shaker, batang penghubung, sensor, serta amplitudo respons yang terukur.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai gaya nominal shaker sebagai batas aman tanpa memeriksa massa bergerak dan percepatan aktual.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 2.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian Modal dengan Pengguncang (Shaker) Sekilas sebagai Alternatif Palu Impak: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Kenali kegagalan pemasangan dan akuisisi yang dapat merusak struktur atau menghasilkan parameter modal keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi risiko sambungan longgar, eksitasi berlebih, dan respons di luar rentang sensor sebelum pengujian.</p>
  <h4>Poin bahasan</h4><p>Pada rangka dengan kekakuan 96.000 N/m, gaya 24 N menghasilkan simpangan statis perkiraan yang perlu dibandingkan dengan batas gerak.</p>
  <h4>Definisi &amp; notasi</h4><p>Simpangan perkiraan x bersatuan m, gaya F bersatuan N, kekakuan k bersatuan N/m, dan batas gerak ditetapkan dari konfigurasi uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa baut, batang penghubung, kabel, rentang sensor, dan hentikan eksitasi bila respons terukur mendekati batas yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F = 24 N dan k = 96.000 N/m, x = F/k = 24/96.000 = 0,00025 m = 0,25 mm. Latihan: sebutkan pemeriksaan sebelum menaikkan gaya.</p>
  <h4>Batas Cakupan</h4><p>Perkiraan berlaku pada kekakuan linier dan bukan evaluasi kerusakan struktur, OMA, atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kualitas pemasangan memengaruhi FRF, koherensi data, estimasi redaman, dan bentuk modus terukur.</p>
  <h4>Kesalahan umum</h4><p>Hindari batang penghubung miring atau sambungan longgar karena keduanya dapat menambah dinamika yang bukan milik struktur.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian Modal dengan Pengguncang (Shaker) Sekilas sebagai Alternatif Palu Impak: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan cara mencocokkan kapasitas shaker, sensor, penguat, dan aksesori dengan kebutuhan uji modal mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan kebutuhan daya dinamis terhadap rating katalog dan menyatakan margin kapasitas secara terukur.</p>
  <h4>Poin bahasan</h4><p>Untuk uji mesin berkecepatan rendah, gaya 31 N pada kecepatan getar 0,12 m/s memerlukan daya mekanis tertentu.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya mekanis P bersatuan W, gaya dinamis F bersatuan N, kecepatan getar v bersatuan m/s, dan rating daya dinyatakan dalam W.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kebutuhan ideal P = Fv, lalu pilih komponen dengan rating di atas kebutuhan serta verifikasi batas gaya dan langkah dari katalog.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan F = 31 N dan v = 0,12 m/s, P = 31 × 0,12 = 3,72 W; untuk rating 6 W, marginnya 6/3,72 = 1,61. Latihan: periksa batas gaya katalog.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan daya ideal hanya untuk seleksi awal dan tidak menggantikan pemeriksaan rating pabrikan, OMA, atau FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kapasitas shaker dan sensor menentukan rentang eksitasi yang dapat digunakan untuk estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Jangan memilih shaker hanya dari rating daya tanpa mengecek gaya maksimum, langkah, massa bergerak, dan rentang frekuensi.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan jendela untuk sinyal respons terpotong, dampaknya pada estimasi modal, serta pemeriksaan hasil pengukuran.</p>
  <details>
  <summary><h3>A. Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Sinyal getaran bebas yang terpotong dapat menimbulkan kebocoran spektrum dan bias estimasi frekuensi maupun redaman modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali kebocoran akibat pemotongan sinyal dan menghitung resolusi frekuensi dari durasi rekaman dengan benar.</p>
  <h4>Poin bahasan</h4><p>Pada rotor uji 1.450 rpm, rekaman respons selama 2,5 s berakhir sebelum peluruhan selesai sehingga spektrum dapat menyebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi frekuensi Δf adalah jarak antarbins spektrum, dengan Δf = 1/T dalam Hz dan T sebagai durasi rekaman dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Resolusi frekuensi spektrum dihitung dari Δf = 1/T, dengan T durasi jendela rekaman (s); pilih T cukup panjang agar sinyal bebas meluruh mendekati nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Rekaman 2,5 s memberi Δf = 1/2,5 = 0,40 Hz; pemotongan pada amplitudo yang belum nol berisiko menambah kebocoran. Latihan: hitung Δf untuk rekaman 3,2 s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berlaku untuk respons bebas terukur pada mesin; bukan OMA dan bukan prosedur atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kebocoran spektrum memengaruhi estimasi frekuensi dan redaman yang dibahas pada bab pengujian modal eksperimental.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rekaman yang berakhir pada amplitudo besar bebas kebocoran karena frekuensi puncaknya masih tampak jelas.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing, Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan jendela respons perlu mempertimbangkan peluruhan sinyal, koreksi amplitudo, dan fitur yang tersedia pada penganalisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih jendela respons dari katalog penganalisis dan menerapkan koreksi penguatan koheren pada amplitudo terukur.</p>
  <h4>Poin bahasan</h4><p>Untuk uji palu pada dudukan pompa 1.780 rpm, pilih jendela respons eksponensial bila getaran bebas terpotong sebelum peluruhan tuntas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan koheren Gc adalah rasio amplitudo keluaran terhadap masukan sinusoidal, tanpa satuan; koreksi amplitudo memakai faktor 1/Gc.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat jenis jendela dan penguatan koherennya dari katalog; kalikan amplitudo spektrum terukur dengan 1/Gc sebelum membandingkan respons.</p>
  <h4>Contoh &amp; latihan</h4><p>Jendela Hann berkekuatan koheren Gc = 0,50 mengubah amplitudo terukur 3,6 m/s² menjadi 3,6/0,50 = 7,20 m/s². Latihan: koreksi amplitudo 2,8 m/s² dengan Gc = 0,50.</p>
  <h4>Batas Cakupan</h4><p>Nilai koreksi mengikuti konfigurasi penganalisis dan berlaku untuk respons terukur, bukan OMA atau validasi model FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Koreksi amplitudo membantu membandingkan bentuk modus hasil pengukuran dengan model modal yang telah dinormalisasi.</p>
  <h4>Kesalahan umum</h4><p>Memilih jendela hanya berdasarkan nama pada katalog tanpa memeriksa penguatan koheren dan sasaran estimasi.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, klausul 6</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Hitungan tangan atas frekuensi dan redaman menjadi pemeriksaan silang sederhana bagi hasil analisis spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio peluruhan dua puncak dan membandingkan redaman hasil logaritma dengan estimasi perangkat lunak.</p>
  <h4>Poin bahasan</h4><p>Pada rangka uji bermassa 52 kg dan berkekakuan 82.000 N/m, pemeriksaan respons bebas membantu menilai konsistensi parameter modal.</p>
  <h4>Definisi &amp; notasi</h4><p>Logaritma decrement δ = ln(x₁/x₂) tidak bersatuan; x₁ dan x₂ adalah amplitudo puncak berturutan pada respons bebas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dekremen logaritmik dihitung dengan δ = ln(x₁/x₂), lalu rasio redaman viskos diperoleh dari ζ = δ / √(4π² + δ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk puncak 4,8 mm dan 3,0 mm, δ = ln(4,8/3,0) = 0,47 dan ζ = 0,47/√(39,48 + 0,22) = 0,07. Latihan: hitung ζ untuk δ = 0,35.</p>
  <h4>Batas Cakupan</h4><p>Hitungan berlaku pada respons bebas linear dengan redaman ringan; tidak menggantikan OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hasil redaman dari peluruhan dapat diperiksa silang dengan estimasi modal berbasis fungsi respons frekuensi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan amplitudo yang bukan puncak berurutan sehingga rasio peluruhan tidak mewakili satu periode.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan pemilihan atau penerapan jendela dapat merusak estimasi fungsi respons frekuensi pada pengujian bengkel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan penanganan jendela gaya impak dan jendela respons berdasarkan durasi rekaman serta bentuk sinyal.</p>
  <h4>Poin bahasan</h4><p>Pada rumah bantalan kipas 1.960 rpm, gaya palu berimpak singkat dan respons akselerometer yang panjang memerlukan pemeriksaan jendela terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pencuplikan fs dinyatakan dalam Hz, jumlah sampel N tanpa satuan, dan durasi rekaman T = N/fs dalam s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Durasi akuisisi ditentukan oleh T = N / f_s dengan N jumlah sampel dan f_s frekuensi cuplik (Hz), sehingga resolusi spektrum Δf = 1/T = f_s / N.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan fs = 2.000 Hz dan N = 3.200 sampel, T = 3.200/2.000 = 1,60 s sehingga Δf = 1/1,60 = 0,63 Hz. Latihan: hitung T untuk N = 2.400 sampel.</p>
  <h4>Batas Cakupan</h4><p>Langkah ini untuk uji impak laboratorium mesin; tidak mencakup pengujian struktur sipil besar, OMA, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Penerapan jendela yang konsisten menjaga mutu fungsi respons frekuensi untuk estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Memberi jendela respons pada kanal gaya tanpa menilai durasi impak sehingga bentuk spektrum gaya berubah.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019, klausul 7</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan akhir mengutamakan jendela yang mengurangi pemotongan tanpa menutupi ciri modal yang hendak diukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan jendela eksponensial dari tingkat peluruhan sasaran dan durasi rekaman untuk satu pengujian respons bebas.</p>
  <h4>Poin bahasan</h4><p>Untuk respons bebas motor uji pada 2.150 rpm, pilih konstanta peluruhan yang cukup agar amplitudo di ujung rekaman mendekati tingkat rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta peluruhan α menyatakan laju penurunan amplitudo, dengan satuan s⁻¹; jendela eksponensial ditulis w(t) = e⁻ᵅᵗ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jendela eksponensial w(t) = e^(−αt) memakai konstanta peluruhan α = −ln(r)/T, dengan r rasio redaman ujung yang dipilih (misalnya 0,01).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T = 0,90 s dan rasio ujung r = 0,01, α = −ln(0,01)/0,90 = 5,12 s⁻¹. Latihan: tentukan α untuk r = 0,02 dan T = 0,75 s.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini berlaku pada pemrosesan respons bebas terpotong dan tidak menetapkan kriteria OMA maupun validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pemilihan jendela memengaruhi taksiran redaman, sehingga harus ditinjau bersama frekuensi dan bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Mengatur peluruhan jendela terlalu cepat sehingga redaman terukur mencakup efek pemrosesan, bukan hanya sistem.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing, Bab 4.3</p>
  </details>
  <details>
  <summary><h3>F. Pemilihan Fungsi Jendela pada Sinyal Getaran Bebas Terpotong Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi yang konsisten memudahkan pencatatan jendela, pembacaan hasil spektrum, dan pelaporan parameter modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendefinisikan massa, kekakuan, frekuensi alami, dan satuannya serta menghitung frekuensi dari model satu derajat kebebasan.</p>
  <h4>Poin bahasan</h4><p>Pada model dudukan kompresor dengan massa efektif 64 kg dan kekakuan 105.000 N/m, catat satuan sebelum membandingkan frekuensi terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa efektif m dinyatakan dalam kg, kekakuan k dalam N/m, dan frekuensi alami fn dalam Hz; fn = √(k/m)/(2π).</p>
  <h4>Rumus &amp; prosedur</h4><p>Frekuensi sudut dan frekuensi alami sistem satu derajat kebebasan dihitung dengan ω_n = √(k/m) (rad/s) dan f_n = ω_n / (2π) (Hz).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 105.000 N/m dan m = 64 kg, ωn = √(105.000/64) = 40,50 rad/s dan fn = 40,50/(2π) = 6,45 Hz. Latihan: hitung fn untuk k = 72.000 N/m dan m = 45 kg.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan digunakan sebagai pemeriksaan dasar; bukan prosedur FEA Buku 23, OMA, atau pengujian sipil skala besar.</p>
  <h4>Keterkaitan</h4><p>Notasi ini menghubungkan parameter model dengan frekuensi hasil analisis modal dan pengukuran respons.</p>
  <h4>Kesalahan umum</h4><p>Mencampur rad/s dengan Hz atau memasukkan massa dalam gram tanpa mengonversinya ke kilogram.</p>
  <p><strong>Sumber:</strong> Rao (2018), Mechanical Vibrations, Bab 6.3</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas deteksi kebocoran spektrum dan pengaruhnya terhadap estimasi redaman dari pengujian modal eksperimental pada mesin.</p>
  <details>
  <summary><h3>A. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Panjang rekaman dan jendela analisis yang keliru dapat membuat lebar pita setengah daya tampak terlalu sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali kebocoran spektrum dengan membandingkan resolusi frekuensi dan lebar pita pada satu pengukuran impak mesin.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin beresonansi 96 Hz, rekaman singkat dapat membuat puncak FRF melebar tidak wajar atau menutupi sisi puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi frekuensi Δf dalam Hz adalah jarak antarbins spektrum, sedangkan T dalam s menyatakan durasi rekaman dan Δf = 1/T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa Δf = 1/T, gunakan jendela yang sesuai, lalu hitung redaman ζ = (f₂ − f₁)/(2fₙ) hanya jika kedua titik setengah daya terwakili.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada puncak 96 Hz, lebar pita terukur 2,40 Hz memberi ζ = 2,40/(2 × 96) = 0,0125 atau 1,25%; rekaman 2 s memiliki Δf = 0,50 Hz. Latihan: jelaskan dampak resolusi itu.</p>
  <h4>Batas Cakupan</h4><p>Contoh berlaku untuk respons linear yang diukur dengan palu impak dan akselerometer, bukan OMA atau validasi prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kebocoran memengaruhi estimasi redaman dan perlu diperiksa sebelum membandingkan frekuensi alami serta bentuk modus.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak FRF yang tampak sempit selalu menunjukkan redaman rendah, tanpa memeriksa durasi rekaman dan resolusi spektrum.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 3.2</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan menerima nilai redaman harus mempertimbangkan mutu rekaman, resolusi spektrum, dan kestabilan estimasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih apakah estimasi redaman layak diterima atau perlu diuji ulang berdasarkan resolusi dan keterbacaan puncak.</p>
  <h4>Poin bahasan</h4><p>Pada dudukan motor dengan puncak 104 Hz, keputusan pengujian ulang didasarkan pada lebar pita yang terukur dan Δf rekaman.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi alami fₙ dan batas setengah daya f₁ serta f₂ dinyatakan dalam Hz; ζ adalah rasio redaman tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terima estimasi hanya jika puncak dan kedua titik setengah daya terurai; hitung ζ = (f₂ − f₁)/(2fₙ) dan ulangi rekaman bila resolusi tidak memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fₙ = 104 Hz dan lebar pita 3,12 Hz, ζ = 3,12/(2 × 104) = 0,015 atau 1,50%; rekaman 8 s memberi Δf = 0,125 Hz. Latihan: putuskan apakah kedua sisi puncak terurai.</p>
  <h4>Batas Cakupan</h4><p>Keputusan ini berlaku pada uji modal eksperimental struktur mesin dan tidak menetapkan prosedur FEA Buku 23 ataupun metode OMA.</p>
  <h4>Keterkaitan</h4><p>Nilai redaman yang diterima dapat dipakai bersama frekuensi dan bentuk modus untuk memeriksa konsistensi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka redaman dari satu rekaman tanpa menilai resolusi, pengulangan, dan keterbacaan kedua titik setengah daya.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Notasi yang konsisten mencegah kekeliruan antara frekuensi, lebar pita, resolusi spektrum, dan redaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendefinisikan besaran utama dan satuannya serta menghitung frekuensi alami tak teredam dari massa dan kekakuan.</p>
  <h4>Poin bahasan</h4><p>Untuk model satu derajat kebebasan dudukan mesin, gunakan massa 58 kg dan kekakuan 92 000 N/m sebagai pemeriksaan satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Massa m bersatuan kg, kekakuan k bersatuan N/m, frekuensi f bersatuan Hz, dan rasio redaman ζ tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung frekuensi alami tak teredam dengan fₙ = (1/(2π))√(k/m), lalu nyatakan hasil dalam Hz setelah memeriksa satuan k/m.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan m = 58 kg dan k = 92 000 N/m, fₙ = √(92 000/58)/(2π) = √1 586,21/6,2832 = 6,34 Hz. Latihan: tentukan pengaruh kenaikan k terhadap fₙ.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan ini menjelaskan notasi dan tidak menggantikan pengujian modal eksperimental atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Notasi fₙ, f₁, f₂, dan ζ menjadi dasar persamaan lebar pita serta pembandingan parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi sudut dalam rad/s dengan frekuensi dalam Hz tanpa membagi hasilnya dengan 2π.</p>
  <p><strong>Sumber:</strong> Rao (2018), Mechanical Vibrations, Bab 6.3</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan setengah daya hanya dapat diandalkan ketika puncak terisolasi dan respons mendekati perilaku modal linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan persamaan setengah daya dan menyebutkan asumsi yang membatasi ketepatan estimasi redaman modal.</p>
  <h4>Poin bahasan</h4><p>Pada poros uji dengan puncak 140 Hz, tumpang tindih modus atau eksitasi yang tidak memadai dapat mengganggu pembacaan lebar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita B = f₂ − f₁ dinyatakan dalam Hz, fₙ adalah frekuensi puncak dalam Hz, dan ζ merupakan rasio redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk modus ringan dan puncak terisolasi, gunakan ζ ≈ B/(2fₙ); pastikan respons linear dan kedua frekuensi setengah daya terbaca.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk fₙ = 140 Hz dan B = 4,20 Hz, ζ ≈ 4,20/(2 × 140) = 0,015 atau 1,50%. Latihan: sebutkan satu asumsi yang perlu diperiksa.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini untuk FRF eksperimental pada modus ringan dan terpisah, bukan OMA, pengujian sipil skala besar, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Persamaan ini menghubungkan pembacaan FRF dengan estimasi redaman yang selanjutnya diperiksa terhadap parameter modus lain.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pendekatan setengah daya pada puncak modus yang bertumpang tindih tanpa memisahkan kontribusi responsnya.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 4.3</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Urutan hitung yang konsisten membantu menemukan keterbatasan resolusi sebelum nilai redaman dilaporkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung resolusi rekaman dan rasio redaman dari data FRF serta melaporkan hasil dengan satuan yang tepat.</p>
  <h4>Poin bahasan</h4><p>Pada pengujian rumah bantalan, rekaman 6,25 s dan puncak 118 Hz dapat dipakai untuk memeriksa kelayakan pembacaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi T diukur dalam s, resolusi Δf dalam Hz, lebar pita B dalam Hz, dan redaman modal ζ tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan Δf = 1/T, baca fₙ, f₁, dan f₂ pada FRF, hitung B = f₂ − f₁, lalu hitung ζ = B/(2fₙ).</p>
  <h4>Contoh &amp; latihan</h4><p>Rekaman 6,25 s memberi Δf = 1/6,25 = 0,16 Hz; jika fₙ = 118 Hz dan B = 3,54 Hz, ζ = 3,54/236 = 0,015 atau 1,50%. Latihan: tulis urutan pemeriksaan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur berlaku untuk FRF dari palu impak dan sensor terpasang baik, tanpa mencakup OMA atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Hasil hitung redaman melengkapi estimasi frekuensi dan bentuk modus dalam evaluasi model getaran terhadap pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan nilai ζ sebelum mengurangi f₂ dengan f₁ atau sebelum memeriksa apakah Δf cukup kecil.</p>
  <p><strong>Sumber:</strong> Inman (2014), Engineering Vibration, Bab 7.2</p>
  </details>
  <details>
  <summary><h3>F. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Grafik FRF dan tabel spektrum harus dibaca dengan skala, bin frekuensi, dan definisi tingkat setengah daya yang benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali puncak, menentukan titik setengah daya, dan menghitung redaman tanpa mencampur skala amplitudo.</p>
  <h4>Poin bahasan</h4><p>Pada grafik FRF gearbox dengan puncak 112 Hz, pembaca perlu memastikan titik setengah daya berada pada sisi kiri dan kanan puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi puncak fₙ serta titik f₁ dan f₂ bersatuan Hz; B adalah selisih f₂ − f₁ dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca tingkat setengah daya pada skala yang sesuai, tentukan f₁ dan f₂, lalu hitung ζ = (f₂ − f₁)/(2fₙ).</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik menunjukkan fₙ = 112 Hz, f₁ = 110,60 Hz, dan f₂ = 113,40 Hz; B = 2,80 Hz dan ζ = 2,80/224 = 0,0125 atau 1,25%. Latihan: tandai kedua titik.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan terbatas pada grafik FRF uji modal mesin dan tidak mencakup interpretasi data OMA atau prosedur FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Pembacaan grafik yang benar menyediakan nilai redaman untuk dibandingkan dengan hasil parameter modal hasil pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Membaca setengah amplitudo sebagai titik setengah daya tanpa mempertimbangkan definisi skala pada grafik FRF.</p>
  <p><strong>Sumber:</strong> Ewins (2000), Modal Testing: Theory, Practice and Application, Bab 3.4</p>
  </details>
  <details>
  <summary><h3>G. Kesalahan Kebocoran Spektrum pada Estimasi Redaman Modal yang Terlalu Kecil: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Batas penerimaan harus mempertimbangkan ketidakpastian pengukuran dan risiko estimasi redaman yang terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan keputusan konservatif dengan membandingkan estimasi redaman dan toleransi pengukuran yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Pada rangka mesin beresonansi 126 Hz, keputusan menggunakan nilai redaman harus memperhitungkan ketidakpastian lebar pita.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ tanpa satuan, ketidakpastian absolut uζ tanpa satuan, dan batas desain ζb adalah nilai minimum yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas konservatif ζkon = ζukur − uζ; terima hanya jika ζkon ≥ ζb dan resolusi spektrum telah dinilai memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ζukur = 0,018, uζ = 0,003, dan ζb = 0,012, maka ζkon = 0,015 ≥ 0,012 sehingga kriteria terpenuhi. Latihan: jelaskan keputusan bila ζukur berubah.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini contoh keputusan rekayasa untuk data uji mesin, bukan standar universal, OMA, pengujian sipil skala besar, atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Batas konservatif menghubungkan ketidakpastian estimasi redaman dengan keputusan desain dan validasi model getaran.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan ketidakpastian estimasi sehingga redaman yang tampak kecil diterima sebagai nilai desain yang pasti.</p>
  <p><strong>Sumber:</strong> ISO 7626-5, Mechanical vibration and shock, Experimental determination of mechanical mobility, Part 5</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Batas Pengujian Modal untuk Mesin yang Beroperasi Panas dan Berputar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas keselamatan dan interpretasi pengujian modal pada mesin panas atau berputar, tanpa menggantikan pengujian saat berhenti.</p>
  <details>
  <summary><h3>A. Batas Pengujian Modal untuk Mesin yang Beroperasi Panas dan Berputar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan modal linier menjadi acuan, tetapi suhu dan putaran dapat mengubah kekakuan, redaman, serta syarat pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan asumsi sistem linier tak berubah waktu dari kondisi mesin panas atau berputar yang melanggarnya.</p>
  <h4>Poin bahasan</h4><p>Pada rotor 61 kg dengan kekakuan efektif 96.000 N/m, perubahan suhu bantalan dapat menggeser frekuensi alami dari kondisi dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>M ialah matriks massa dalam kg, C matriks redaman dalam N·s/m, K matriks kekakuan dalam N/m, dan x simpangan dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Mẍ + Cẋ + Kx = F hanya bila sifat sistem tetap selama pengukuran; catat suhu dan putaran sebagai kondisi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=61 kg dan k=96.000 N/m, f=(1/2π)√(k/m)=(1/6,2832)√1.573,77=6,31 Hz. Latihan: jelaskan mengapa nilai ini tidak otomatis berlaku saat mesin panas.</p>
  <h4>Batas Cakupan</h4><p>Asumsi ini berlaku pada respons linier terukur; bukan OMA dan bukan prosedur atau validasi FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Perubahan kondisi batas perlu dipertimbangkan saat membandingkan frekuensi alami dan redaman hasil identifikasi modal.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kekakuan bantalan dan frekuensi alami tetap sama pada kondisi dingin, panas, diam, dan berputar.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 7.2</p>
  </details>
  <details>
  <summary><h3>B. Batas Pengujian Modal untuk Mesin yang Beroperasi Panas dan Berputar: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Langkah pengukuran harus memprioritaskan isolasi energi, pemasangan sensor aman, dan pencatatan kondisi operasi yang relevan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun urutan pemeriksaan, akuisisi FRF, dan estimasi frekuensi untuk mesin yang telah berhenti dan aman diuji.</p>
  <h4>Poin bahasan</h4><p>Untuk rotor 67 kg dengan kekakuan 104.000 N/m, hitung frekuensi acuan setelah mesin berhenti dan suhu komponen tercatat.</p>
  <h4>Definisi &amp; notasi</h4><p>FRF H ialah rasio respons terhadap gaya, dengan satuan m/N untuk simpangan per gaya; f menyatakan frekuensi dalam Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amankan mesin, pasang akselerometer, ukur gaya palu dan respons, hitung FRF, lalu estimasi puncak resonansi pada kondisi tercatat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m=67 kg dan k=104.000 N/m, f=(1/2π)√(k/m)=(1/6,2832)√1.552,24=6,27 Hz. Latihan: tentukan besaran yang perlu dicatat sebelum membandingkan hasil.</p>
  <h4>Batas Cakupan</h4><p>Prosedur ini untuk uji eksperimental terencana pada mesin yang aman; tidak mencakup OMA atau mesin yang tetap beroperasi.</p>
  <h4>Keterkaitan</h4><p>FRF hasil ukur menjadi masukan estimasi frekuensi, redaman, dan bentuk modus pada pembahasan parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Memukul struktur saat rotor masih berputar atau memasang sensor tanpa menilai risiko suhu dan bagian bergerak.</p>
  <p><strong>Sumber:</strong> ISO 7626-5:2019 Klausul 7</p>
  </details>
  <details>
  <summary><h3>C. Batas Pengujian Modal untuk Mesin yang Beroperasi Panas dan Berputar: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Puncak FRF dan lebar pita membantu membaca parameter modal, tetapi puncak dapat dipengaruhi kondisi operasi dan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh frekuensi puncak dan rasio redaman dari grafik FRF dengan metode setengah daya.</p>
  <h4>Poin bahasan</h4><p>Pada grafik FRF mesin 73 kg, puncak resonansi 102,4 Hz dan lebar pita setengah daya 4,1 Hz memberi estimasi redaman.</p>
  <h4>Definisi &amp; notasi</h4><p>f_n ialah frekuensi alami dalam Hz, Δf lebar pita dalam Hz, dan ζ rasio redaman tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca f_n pada puncak, ukur Δf di titik setengah daya, kemudian hitung ζ≈Δf/(2f_n) untuk modus terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan f_n=102,4 Hz dan Δf=4,1 Hz, ζ≈4,1/(2×102,4)=4,1/204,8=0,0200 atau 2,00%. Latihan: sebutkan asumsi metode setengah daya.</p>
  <h4>Batas Cakupan</h4><p>Metode berlaku untuk modus terpisah dengan respons mendekati linier; bukan pengganti analisis operasi OMA.</p>
  <h4>Keterkaitan</h4><p>Estimasi frekuensi dan redaman dari FRF melengkapi pemeriksaan bentuk modus dan konsistensi hasil ukur.</p>
  <h4>Kesalahan umum</h4><p>Mengukur lebar pita pada tingkat amplitudo yang bukan setengah daya atau mencampur puncak modus berdekatan.</p>
  <p><strong>Sumber:</strong> Ewins (2000) Bab 3.2</p>
  </details>
  <details>
  <summary><h3>D. Batas Pengujian Modal untuk Mesin yang Beroperasi Panas dan Berputar: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Batas aman ditentukan melalui penilaian risiko, batas sensor, temperatur, akses, serta pengendalian energi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menetapkan kriteria penghentian uji berdasarkan ambang temperatur dan rentang kerja sensor yang terdokumentasi.</p>
  <h4>Poin bahasan</h4><p>Akselerometer dengan batas 125 °C tidak boleh dipakai pada rumah bantalan 118 °C bila margin yang disyaratkan 12 °C.</p>
  <h4>Definisi &amp; notasi</h4><p>T ialah temperatur terukur dalam °C, T_max batas sensor dalam °C, dan ΔT margin keselamatan dalam °C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak pemasangan bila T+ΔT>T_max; pastikan pula rentang frekuensi sensor mencakup pita ukur sebelum akuisisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T=118 °C, ΔT=12 °C, dan T_max=125 °C, T+ΔT=130 °C>125 °C; uji ditolak. Latihan: tentukan tindakan aman sebelum sensor dipasang.</p>
  <h4>Batas Cakupan</h4><p>Kriteria ini merupakan penyaringan keselamatan pengujian, bukan standar universal atau validasi model FEA Buku 23.</p>
  <h4>Keterkaitan</h4><p>Kondisi sensor dan batas aman menentukan mutu FRF serta keandalan estimasi parameter modal.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan margin temperatur karena nilai sesaat masih di bawah batas maksimum yang tercantum pada sensor.</p>
  <p><strong>Sumber:</strong> ISO 7626-1</p>
  </details>
  <details>
  <summary><h3>E. Batas Pengujian Modal untuk Mesin yang Beroperasi Panas dan Berputar: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Gangguan pemasangan, drift termal, dan eksitasi tak terkendali dapat merusak mutu data atau membahayakan personel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali sedikitnya tiga sumber kegagalan uji dan menetapkan pemeriksaan pencegahannya sebelum akuisisi.</p>
  <h4>Poin bahasan</h4><p>Pada mesin 79 kg, kabel sensor yang menyentuh poros dapat menambah derau dan menimbulkan bahaya tersangkut selama pemeriksaan.</p>
  <h4>Definisi &amp; notasi</h4><p>e ialah galat relatif bentuk modus tanpa satuan, dihitung sebagai selisih normanya terhadap norma acuan dibagi norma acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kekencangan sensor, jalur kabel, kestabilan temperatur, dan pengulangan FRF; hentikan uji jika data tidak konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika norma acuan=2,50 dan selisih norma=0,15, e=0,15/2,50=0,06 atau 6,00%. Latihan: nilai apakah pengulangan ukur diperlukan sebelum interpretasi.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan ini berlaku untuk pengujian modal eksperimental mesin; bukan pemantauan operasi OMA atau pengujian struktur sipil besar.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan kegagalan data menjaga validasi hasil ukur dan perbandingan bentuk modus pada kondisi yang sepadan.</p>
  <h4>Kesalahan umum</h4><p>Menerima bentuk modus dari satu pengukuran tanpa memeriksa drift, kelonggaran sensor, atau gangguan kabel.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 6.3</p>
  </details>
</details>
