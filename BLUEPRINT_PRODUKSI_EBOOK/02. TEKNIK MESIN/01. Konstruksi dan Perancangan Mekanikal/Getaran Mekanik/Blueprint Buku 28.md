<h1>Redaman Getaran: Viskos, Coulomb, dan Struktural</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Jenis redaman: viscous, Coulomb (dry friction), dan struktural/histeretik; nisbah redaman ζ, faktor kualitas Q, faktor rugi η, dan hubungan ketiganya; pengukuran redaman (half-power bandwidth dan resonant rise; dekremen logaritmik pada getaran bebas dibahas di Buku 26); pengaruh redaman terhadap resonansi dan transmissibilitas. TIDAK membahas mekanika redaman material viskoelastis mendalam (milik Buku 73: Sifat dan Perilaku Polimer), bahan redam fabrikasi, maupun redaman aerodinamik pada kecepatan tinggi.</p>

<details>
<summary><h2>Bab 1: Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas redaman viskos dan gaya redam yang sebanding dengan kecepatan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas sentrifugal bengkel, getaran motor yang terasa saat putaran meningkat sering keliru ditangani dengan mengencangkan dudukan atau menambah pelumas tanpa memeriksa sumber getarannya. Redaman viskos menghasilkan gaya yang berlawanan arah dengan kecepatan, bukan gaya pemulih yang menahan perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan gejala yang mungkin dikurangi oleh redaman viskos dari masalah ketidakseimbangan, kelonggaran dudukan, dan ketidaksejajaran poros.</p>
  <h4>Poin bahasan</h4><p>['Model viskos linear menggunakan gaya redam yang besarnya sebanding dengan kecepatan relatif.', 'Penambahan redaman tidak otomatis memperbaiki ketidakseimbangan rotor atau sambungan yang longgar.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman viskos adalah idealisasi gaya disipatif yang berbanding lurus dengan kecepatan relatif komponen dan bekerja melawan arah gerak tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_d = −cẋ; untuk gerak relatif antara dua komponen, F_d = −c(ẋ₁ − ẋ₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk unit kipas bermassa 12 kg dengan kekakuan dudukan 3.000 N/m dan koefisien redaman 60 N·s/m, ωₙ = √(k/m) = √250 ≈ 15,81 rad/s. Redaman kritis c_c = 2√(km) = 2√36.000 ≈ 379,47 N·s/m, sehingga ζ = c/c_c ≈ 0,158.</p>
  <h4>Batas Cakupan</h4><p>Hubungan linear gaya dan kecepatan merupakan pendekatan; karakteristik peredam nyata dapat berubah terhadap temperatur, kecepatan, dan kondisi fluida.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan keseimbangan rotor dan kekakuan dudukan membantu menentukan apakah redaman merupakan intervensi yang tepat.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya redam sebagai gaya pemulih, atau menaikkan c untuk menutupi ketidakseimbangan kipas, dapat menghasilkan diagnosis dan tindakan perbaikan yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada platform inspeksi yang ditopang isolator, keputusan desain akhir perlu menyeimbangkan pengurangan respons resonansi dengan kebutuhan gerak yang tidak terlalu lambat setelah gangguan berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koefisien redaman sasaran dari rasio redaman yang dipilih dan menjelaskan pertimbangan desainnya.</p>
  <h4>Poin bahasan</h4><p>['Rasio redaman ζ menghubungkan koefisien aktual dengan redaman kritis.', 'Redaman yang ditingkatkan dapat menekan respons dekat resonansi, tetapi juga memengaruhi respons transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman kritis adalah koefisien redaman pada batas respons bebas antara gerak nonosilasi dan osilasi pada sistem linear satu derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m); c_c = 2√(km) = 2mωₙ; ζ = c/c_c; c = ζc_c.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk platform bermassa 25 kg dan kekakuan efektif isolator 10.000 N/m, ωₙ = √(10.000/25) = 20 rad/s dan c_c = 2√(10.000 × 25) = 1.000 N·s/m. Jika sasaran desain ζ = 0,20, koefisien yang dipilih adalah c = 0,20 × 1.000 = 200 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Nilai c hasil perhitungan adalah sasaran model linear; pemilihan komponen nyata tetap memerlukan verifikasi kapasitas, suhu kerja, dan respons pada frekuensi operasi.</p>
  <h4>Keterkaitan</h4><p>Keputusan ini menjadi masukan untuk pemilihan peredam dan pengujian respons platform setelah pemasangan.</p>
  <h4>Kesalahan umum</h4><p>Menentukan c hanya dari massa tanpa memasukkan kekakuan atau sasaran ζ mengabaikan perubahan frekuensi alami sistem.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Dalam pemodelan sway jembatan pejalan kaki, konsistensi notasi penting ketika data massa, kekakuan, dan koefisien redaman dihimpun dari laporan pengukuran yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali simbol utama redaman viskos beserta satuan SI dan makna fisiknya.</p>
  <h4>Poin bahasan</h4><p>['c menyatakan koefisien redaman viskos dengan satuan N·s/m atau kg/s.', 'c_c menyatakan redaman kritis dan ζ menyatakan rasio redaman yang tidak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi redaman menyatakan parameter model dan besaran respons; setiap simbol perlu dibaca bersama definisi serta satuannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_c = 2mωₙ; ζ = c/c_c; Q = 1/(2ζ) untuk sistem viskos linear dengan redaman kecil; η = 2ζ pada pendekatan redaman kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu mode sway dengan m = 5.000 kg, k = 2.000.000 N/m, dan c = 30.000 N·s/m, ωₙ = √(k/m) = 20 rad/s. Maka c_c = 2 × 5.000 × 20 = 200.000 N·s/m dan ζ = 30.000/200.000 = 0,15. Pendekatan redaman kecil memberi Q ≈ 1/(2 × 0,15) = 3,33 serta η ≈ 2 × 0,15 = 0,30.</p>
  <h4>Batas Cakupan</h4><p>Hubungan Q = 1/(2ζ) dan η = 2ζ merupakan pendekatan untuk redaman kecil dalam konteks model yang sesuai, bukan identitas universal bagi semua sistem.</p>
  <h4>Keterkaitan</h4><p>Notasi yang konsisten diperlukan sebelum memakai persamaan gerak, membaca hasil uji, atau membandingkan parameter antarmode.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan c dalam N/m atau mencampurkan η dengan satuan N·s/m menyebabkan ketidaksesuaian dimensi dan interpretasi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan mesin frais, model gerak satu derajat kebebasan dapat dipakai untuk mengestimasi respons translasi selama gerak dominan terjadi pada satu arah dan parameter dudukan dapat dianggap tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan persamaan gerak sistem bermassa, pegas, dan peredam viskos serta mengenali asumsi di balik modelnya.</p>
  <h4>Poin bahasan</h4><p>['Gaya inersia, gaya redam, dan gaya pegas dijumlahkan bersama gaya luar.', 'Tanda negatif pada gaya redam menunjukkan bahwa gaya tersebut melawan kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah persamaan keseimbangan dinamis yang menghubungkan respons perpindahan dengan sifat sistem dan gaya luar.</p>
  <h4>Rumus &amp; prosedur</h4><p>mẍ + cẋ + kx = F(t); untuk getaran bebas, F(t) = 0; ωₙ = √(k/m); ζ = c/(2√(km)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan dengan m = 10 kg, k = 4.000 N/m, dan c = 120 N·s/m, persamaan getaran bebasnya adalah 10ẍ + 120ẋ + 4.000x = 0. Frekuensi alami tak teredam ωₙ = √(4.000/10) = 20 rad/s, c_c = 2√(10 × 4.000) = 400 N·s/m, dan ζ = 120/400 = 0,30.</p>
  <h4>Batas Cakupan</h4><p>Model ini tidak mencakup secara langsung kelonggaran, gesekan Coulomb, redaman bergantung frekuensi, atau interaksi beberapa derajat kebebasan.</p>
  <h4>Keterkaitan</h4><p>Persamaan gerak menjadi dasar untuk menghitung respons bebas maupun respons terhadap gaya periodik pada dudukan mesin.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan linear ketika kekakuan atau gaya redam berubah kuat terhadap amplitudo dapat membuat prediksi berbeda dari pengukuran.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Untuk merancang peredam pada rangka konveyor bermotor, urutan hitung yang tertib mencegah kekeliruan saat parameter mekanik dikonversi menjadi nilai komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan prosedur terstruktur untuk memperoleh frekuensi alami, redaman kritis, dan koefisien redaman terpasang.</p>
  <h4>Poin bahasan</h4><p>['Tentukan massa efektif dan kekakuan pada arah gerak yang dianalisis.', 'Hitung frekuensi alami tak teredam dan redaman kritis.', 'Gunakan rasio redaman sasaran untuk memperoleh koefisien redaman yang diperlukan.', 'Periksa satuan dan kewajaran hasil terhadap karakteristik komponen.']</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian operasi berurutan yang mengubah data mekanik menjadi parameter redaman untuk desain atau evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m); c_c = 2√(km); c = ζc_c; Q ≈ 1/(2ζ) untuk redaman kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah 1: untuk rangka konveyor dengan m = 40 kg dan k = 16.000 N/m, ωₙ = √(16.000/40) = 20 rad/s. Langkah 2: c_c = 2√(16.000 × 40) = 1.600 N·s/m. Langkah 3: untuk ζ sasaran 0,30, c = 0,30 × 1.600 = 480 N·s/m. Langkah 4: Q ≈ 1/(2 × 0,30) ≈ 1,67.</p>
  <h4>Batas Cakupan</h4><p>Hasil berlaku untuk massa dan kekakuan efektif yang digunakan; perubahan konfigurasi rangka atau kondisi operasi memerlukan evaluasi ulang.</p>
  <h4>Keterkaitan</h4><p>Nilai koefisien hasil hitung dapat dibandingkan dengan data teknis peredam sebelum uji penerimaan konveyor.</p>
  <h4>Kesalahan umum</h4><p>Menghitung c_c dengan menghilangkan faktor 2 atau memasukkan k dalam N/m dan m dalam satuan yang tidak konsisten mengubah hasil desain.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>F. Redaman Viskos dan Gaya Redam yang Sebanding dengan Kecepatan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada pengujian rotor laboratorium, grafik amplitudo terhadap frekuensi dapat dipakai untuk memperkirakan redaman melalui lebar pita di sekitar puncak resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca frekuensi puncak dan frekuensi setengah daya untuk memperoleh perkiraan rasio redaman.</p>
  <h4>Poin bahasan</h4><p>['Identifikasi frekuensi alami atau frekuensi resonansi yang menjadi acuan pembacaan.', 'Tentukan dua frekuensi batas setengah daya pada sisi kiri dan kanan puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Metode lebar pita setengah daya memperkirakan redaman dari jarak antara dua frekuensi yang respons amplitudonya setara dengan 1/√2 dari amplitudo puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>ζ ≈ (ω₂ − ω₁)/(2ωₙ); Q ≈ 1/(2ζ); untuk redaman kecil, M_max ≈ Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari grafik rotor, ambil ωₙ = 100 rad/s, ω₁ = 85 rad/s, dan ω₂ = 115 rad/s. Maka ζ ≈ (115 − 85)/(2 × 100) = 0,15. Selanjutnya Q ≈ 1/(2 × 0,15) = 3,33 dan M_max ≈ Q ≈ 3,33. Nilai ini konsisten sebagai pendekatan redaman kecil.</p>
  <h4>Batas Cakupan</h4><p>Metode lebar pita merupakan pendekatan; hasil dapat dipengaruhi resolusi frekuensi, derau, mode yang berdekatan, serta redaman yang tidak kecil.</p>
  <h4>Keterkaitan</h4><p>Estimasi dari grafik dapat dibandingkan dengan koefisien redaman yang diperoleh dari pengukuran gaya dan kecepatan.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi dalam Hz dengan frekuensi sudut dalam rad/s pada satu perhitungan dapat menghasilkan rasio redaman yang salah.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas redaman coulomb akibat gesekan kering pada antarmuka geser secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada kereta penegang sabuk, gesekan pada sepatu geser dapat dimodelkan sebagai gaya Coulomb selama permukaan benar-benar meluncur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan persamaan dasar dan mengenali batas berlakunya model gesekan kering.</p>
  <h4>Poin bahasan</h4><p>['Besar gaya gesek saat meluncur adalah F_c = μN, dengan arah selalu berlawanan terhadap kecepatan relatif.', 'Untuk gerak harmonik dengan amplitudo X dan frekuensi sudut ω, redaman viskos ekuivalen yang menyerap energi sama ialah c_eq = 4μN/(πωX).', 'Energi yang terdisipasi oleh gesekan Coulomb selama satu siklus penuh adalah ΔE = 4μNX.']</p>
  <h4>Definisi &amp; notasi</h4><p>μ adalah koefisien gesek kinetik, N adalah gaya normal, dan X adalah amplitudo perpindahan relatif pada bidang geser.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_c = μN', 'ΔE = 4F_cX', 'c_eq = 4F_c/(πωX)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kereta penegang memiliki μ = 0,15 dan N = 300 N, sehingga F_c = 45 N. Jika amplitudo gesernya 0,02 m, energi yang hilang per siklus adalah 4 × 45 × 0,02 = 3,6 J.</p>
  <h4>Batas Cakupan</h4><p>Model menganggap μ dan N konstan, kontak tetap terjaga, dan gerak berlangsung dengan selip; model ini tidak mewakili transisi lengket, pelumasan, atau perubahan sifat permukaan.</p>
  <h4>Keterkaitan</h4><p>Persamaan energi menjadi dasar untuk prosedur hitung amplitudo dan estimasi redaman ekuivalen pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arah gaya gesek yang sama dengan kecepatan akan membuat model seolah-olah memasok energi ke kereta.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Analisis meja isolasi mesin dilakukan dari gaya normal yang terukur hingga pemeriksaan apakah amplitudo masih cukup untuk mempertahankan selip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan perhitungan penurunan amplitudo akibat gesekan kering.</p>
  <h4>Poin bahasan</h4><p>['Tentukan μ, N, kekakuan pegas k, dan amplitudo awal X₀.', 'Hitung gaya gesek F_c = μN, lalu penurunan amplitudo per siklus ΔX = 4F_c/k.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan amplitudo per siklus adalah selisih amplitudo dua puncak berturutan pada sisi yang sama dalam kondisi selip Coulomb ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔX = 4F_c/k', 'X_n = X₀ − nΔX', 'X_stick ≈ F_c/k']</p>
  <h4>Contoh &amp; latihan</h4><p>Meja isolasi memiliki k = 20.000 N/m, μ = 0,20, N = 1.000 N, dan X₀ = 0,12 m. Gaya geseknya 200 N, sehingga ΔX = 4 × 200/20.000 = 0,04 m per siklus. Setelah dua siklus, estimasi amplitudo adalah 0,12 − 2 × 0,04 = 0,04 m, masih di atas X_stick ≈ 200/20.000 = 0,01 m.</p>
  <h4>Batas Cakupan</h4><p>Ekstrapolasi rumus penurunan amplitudo tidak boleh diteruskan hingga menghasilkan amplitudo negatif; perilaku dekat berhenti harus diperiksa dengan model gesekan statis.</p>
  <h4>Keterkaitan</h4><p>Hasil per siklus dapat dibandingkan dengan data puncak pengukuran atau grafik peluruhan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi amplitudo dengan persentase tetap setiap siklus keliru untuk model Coulomb ideal karena penurunan amplitudonya berupa selisih hampir konstan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Grafik peluruhan simpangan dudukan motor menunjukkan jarak antarpuncak yang dapat digunakan untuk menaksir gaya gesek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca data amplitudo berurutan tanpa menyamakan peluruhan Coulomb dengan peluruhan viskos.</p>
  <h4>Poin bahasan</h4><p>['Ambil amplitudo pada puncak dengan arah yang sama agar satu interval data mewakili satu siklus.', 'Untuk gesekan Coulomb ideal, selisih puncak berturutan relatif konstan, sedangkan rasio puncaknya tidak harus konstan.', 'Jika k diketahui, taksiran gaya gesek adalah F_c = kΔX/4.']</p>
  <h4>Definisi &amp; notasi</h4><p>ΔX adalah selisih amplitudo puncak berturutan pada sisi yang sama, bukan rasio logaritmik seperti decrement logaritmik untuk redaman viskos ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔX = X_n − X_(n+1)', 'F_c ≈ kΔX/4', 'μ ≈ F_c/N']</p>
  <h4>Contoh &amp; latihan</h4><p>Dari grafik dudukan motor, amplitudo turun dari 0,030 m menjadi 0,022 m dalam satu siklus, sehingga ΔX = 0,008 m. Dengan k = 10.000 N/m, taksiran F_c = 10.000 × 0,008/4 = 20 N. Bila N = 200 N, koefisien gesek taksirannya μ = 20/200 = 0,10.</p>
  <h4>Batas Cakupan</h4><p>Taksiran dari grafik sensitif terhadap resolusi pembacaan, ketidaklinieran pegas, dan perubahan gaya normal sepanjang gerak.</p>
  <h4>Keterkaitan</h4><p>Taksiran gaya gesek dari kurva dapat digunakan sebagai masukan untuk pemeriksaan batas desain di subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung decrement logaritmik dari rasio dua puncak lalu langsung menafsirkan hasilnya sebagai parameter Coulomb dapat menghasilkan estimasi yang tidak sesuai.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada penahan geser dudukan pompa, kapasitas tahan harus dinilai terhadap gaya gangguan desain dan variasi koefisien gesek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kecukupan kapasitas gesek dengan faktor keamanan yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>['Gunakan nilai μ minimum yang dapat dipertanggungjawabkan untuk pemeriksaan kapasitas, bukan nilai nominal yang paling menguntungkan.', 'Bandingkan μ_minN dengan gaya gangguan yang harus ditahan.</p>
  <h4>Definisi &amp; notasi</h4><p>F_desain adalah gaya gangguan yang telah ditetapkan untuk pemeriksaan, sedangkan n adalah rasio kapasitas gesek minimum terhadap gaya tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_kapasitas = μ_minN', 'n = μ_minN/F_desain', 'N_perlu = n_targetF_desain/μ_min']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan pompa menghadapi F_desain = 600 N, dengan μ_min = 0,25 dan N = 2.000 N. Kapasitas gesek minimum 500 N, sehingga n = 500/600 ≈ 0,83 dan tidak memenuhi target n_target = 1,5. Gaya normal yang diperlukan adalah 1,5 × 600/0,25 = 3.600 N.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan ini hanya mencakup kapasitas terhadap selip dalam arah yang ditinjau; tegangan baut, kelelahan, pemanasan, dan distribusi tekanan kontak tetap harus diperiksa terpisah.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini melengkapi identifikasi mode gagal pada sambungan geser di subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai gaya normal rata-rata ketika distribusi kontak tidak merata dapat melebihkan kapasitas gesek lokal.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Sambungan rel geser pada rangka mesin dapat mengalami kerusakan berbeda meskipun gaya gesek rata-rata tampak stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kerusakan antarmuka dan respons dinamis yang perlu dicegah.</p>
  <h4>Poin bahasan</h4><p>['Keausan adhesif atau abrasif dapat mengubah μ dan geometri bidang kontak, sehingga gaya redam tidak lagi konsisten.', 'Fretting dapat muncul akibat gerak osilasi kecil yang berulang, terutama di area kontak berbeban.', 'Panas lokal, pelonggaran pengikat, dan stick-slip dapat memicu perubahan respons atau gerak tersentak.', 'Periksa kontaminasi, kondisi pelapis, tekanan kontak, dan tanda perpindahan material saat inspeksi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Stick-slip adalah pergantian antara kondisi melekat dan meluncur yang dapat menimbulkan gerak tidak mulus serta eksitasi getaran tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['P_rata-rata = ΔE f', 'ΔE = 4μNX']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rel geser dengan μ = 0,12, N = 500 N, X = 0,005 m, dan frekuensi 4 Hz, energi hilang per siklus adalah 4 × 0,12 × 500 × 0,005 = 1,2 J. Daya rata-ratanya 1,2 × 4 = 4,8 W, sehingga pembuangan panas tetap perlu dipertimbangkan.</p>
  <h4>Batas Cakupan</h4><p>Estimasi daya rata-rata tidak menggambarkan suhu puncak di titik kontak maupun distribusi panas sepanjang rel.</p>
  <h4>Keterkaitan</h4><p>Mode gagal yang teridentifikasi perlu dicocokkan dengan batas beban, langkah, dan disipasi energi pada katalog komponen di subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya redam yang besar selalu menguntungkan dapat mengabaikan panas, keausan, dan gaya reaksi yang diteruskan ke rangka.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>F. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Peredam gesek katalog untuk rangka kamera industri harus cocok dengan gaya, langkah, laju siklus, dan kondisi lingkungannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah kebutuhan desain menjadi parameter yang dapat diperiksa pada lembar data pabrikan.</p>
  <h4>Poin bahasan</h4><p>['Pastikan rentang gaya gesek, langkah kerja, arah pemasangan, dan beban normal yang diizinkan mencakup kebutuhan sistem.', 'Periksa batas energi per siklus dan daya disipasi rata-rata pada frekuensi operasi.', 'Tinjau material bidang geser, ketahanan korosi, rentang suhu, toleransi pemasangan, serta prosedur inspeksi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Energi per siklus adalah kerja yang diubah menjadi panas selama satu siklus gerak geser; untuk Coulomb ideal nilainya 4F_cX.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔE = 4F_cX', 'P_rata-rata = ΔE f']</p>
  <h4>Contoh &amp; latihan</h4><p>Peredam katalog dengan gaya gesek 150 N bekerja pada amplitudo 0,01 m dan frekuensi 5 Hz. Energi per siklusnya 4 × 150 × 0,01 = 6 J, dan daya rata-rata yang harus ditangani adalah 6 × 5 = 30 W.</p>
  <h4>Batas Cakupan</h4><p>Data katalog pada kondisi uji pabrikan tidak otomatis berlaku untuk kontaminasi, suhu, orientasi, atau siklus kerja yang berbeda.</p>
  <h4>Keterkaitan</h4><p>Parameter komponen terpilih dapat diuji kembali dengan hitungan tangan dan data operasi pada subbab G.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen hanya dari nilai gaya maksimum tanpa memeriksa langkah dan kapasitas termal berisiko menyebabkan kegagalan dini.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>G. Redaman Coulomb Akibat Gesekan Kering pada Antarmuka Geser: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Hitungan awal pelat geser pada rangka sensor dapat diperiksa dengan dua jalur, yaitu energi per siklus dan redaman viskos ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil hitungan Coulomb konsisten secara dimensi dan numerik sebelum dipakai dalam evaluasi desain.</p>
  <h4>Poin bahasan</h4><p>['Hitung frekuensi alami tak teredam ω_n = √(k/m) untuk evaluasi ekuivalen pada frekuensi tersebut.', 'Bandingkan energi Coulomb 4F_cX dengan energi viskos ekuivalen πc_eqω_nX².</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman viskos ekuivalen adalah nilai c yang menyerap energi sama dengan gesekan Coulomb pada amplitudo dan frekuensi tertentu; nilainya bergantung pada amplitudo.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'c_eq = 4F_c/(πω_nX)', 'ζ = c_eq/(2mω_n)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Pelat geser memiliki m = 12 kg, k = 3.000 N/m, μ = 0,10, N = 120 N, dan X = 0,02 m. Diperoleh F_c = 12 N dan ω_n = √(3.000/12) ≈ 15,81 rad/s. Maka c_eq = 48/(π × 15,81 × 0,02) ≈ 48,34 Ns/m dan ζ = 48,34/(2 × 12 × 15,81) ≈ 0,127. Pemeriksaan energi memberi ΔE = 4 × 12 × 0,02 = 0,96 J; πc_eqω_nX² juga ≈ 0,96 J.</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan berlaku pada amplitudo dan frekuensi yang dipilih, bukan sebagai konstanta redaman viskos universal untuk semua kondisi gerak.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan energi ini menggabungkan persamaan dasar, data peluruhan, dan parameter komponen dari subbab A, C, serta F.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil c_eq pada amplitudo berbeda tanpa memperhitungkan ketergantungan c_eq terhadap 1/X dapat memberi kesimpulan yang menyesatkan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Redaman Struktural dan Histeretik pada Material dan Sambungan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas redaman struktural dan histeretik pada material dan sambungan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Redaman Struktural dan Histeretik pada Material dan Sambungan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Kriteria penerimaan harus membatasi respons dinamis sekaligus menjaga tegangan material dan sambungan di bawah nilai izin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas respons, tegangan, dan faktor keamanan yang dapat diverifikasi untuk struktur dengan redaman struktural.</p>
  <h4>Poin bahasan</h4><p>['Tentukan kekakuan, massa efektif, frekuensi alami, dan rentang frekuensi eksitasi dari kondisi operasi yang relevan.', 'Gunakan faktor kehilangan η yang sesuai dengan material, sambungan, suhu, amplitudo, dan frekuensi pengujian.', 'Periksa tegangan dinamis terhadap tegangan izin serta pastikan faktor keamanan memenuhi persyaratan desain yang berlaku.', 'Evaluasi respons di sekitar resonansi; nilai redaman saja tidak membuktikan bahwa tegangan rangka aman.']</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman struktural atau histeretik adalah disipasi energi yang terjadi ketika material atau sambungan mengalami siklus deformasi. Faktor kehilangan η menyatakan perbandingan energi yang terdisipasi terhadap energi regangan tersimpan menurut konvensi yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Untuk redaman kecil: η ≈ 2ζ', 'Faktor keamanan terhadap tegangan: n = σ_izin/σ_kerja', 'Frekuensi alami sistem satu derajat kebebasan: ω_n = √(k/m)']</p>
  <h4>Contoh &amp; latihan</h4><p>Rangka kipas memiliki kekakuan efektif 2.000.000 N/m dan massa efektif 50 kg. Frekuensi alaminya ω_n = √(2.000.000/50) = 200 rad/s. Jika pengukuran material menunjukkan η = 0,04, maka ζ ≈ 0,02 dan Q ≈ 1/(2ζ) = 25.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan η ≈ 2ζ berlaku untuk redaman kecil dan model respons yang sesuai. Nilai izin serta faktor keamanan harus ditetapkan berdasarkan standar desain, kondisi beban, dan konsekuensi kegagalan.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini menjadi dasar untuk mengenali mode gagal akibat tegangan siklik dan untuk memeriksa silang perhitungan respons.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Q tinggi selalu aman karena struktur masih beroperasi, tanpa memeriksa tegangan siklik, konsentrasi tegangan, dan faktor keamanan sambungan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Redaman Struktural dan Histeretik pada Material dan Sambungan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada sambungan laminat komposit di dudukan motor, disipasi energi dapat meningkat ketika lapisan mulai mengalami delaminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mekanisme kerusakan yang dapat berkembang di bawah pembebanan getaran berulang.</p>
  <h4>Poin bahasan</h4><p>['Periksa retak lelah pada pelat, las, dan daerah perubahan geometri yang menerima tegangan siklik.', 'Cari kelonggaran baut, slip antarmuka, fretting, dan penurunan gaya jepit pada sambungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme kerusakan yang mengurangi kemampuan komponen menjalankan fungsi strukturalnya, termasuk retak lelah, slip sambungan, delaminasi, dan degradasi perekat.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Tegangan siklik nominal: σ = F/A', 'Faktor kehilangan ekuivalen untuk redaman kecil: η ≈ 2ζ']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu lapisan penahan dengan luas penampang 400 mm² yang menerima gaya siklik 8.000 N, tegangan nominal adalah σ = 8.000/400 = 20 N/mm² atau 20 MPa. Angka ini belum memperhitungkan konsentrasi tegangan, efek lelah, atau pembagian beban antarlapisan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan nominal tidak cukup untuk memprediksi umur lelah atau pertumbuhan delaminasi. Penilaian memerlukan data material, geometri, spektrum beban, dan metode inspeksi yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Pengenalan mode gagal melengkapi kriteria batas aman dan memberi dasar untuk memilih komponen pengganti dari katalog.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa sambungan laminat masih sehat hanya dari nilai redaman total, tanpa inspeksi delaminasi dan pemeriksaan kekakuan.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>C. Redaman Struktural dan Histeretik pada Material dan Sambungan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan lapisan redaman untuk panel pelindung kompresor harus mencocokkan data katalog dengan suhu panel, frekuensi dominan, amplitudo regangan, dan metode pemasangan yang benar-benar akan digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan data katalog menjadi keputusan pemilihan komponen yang dapat ditelusuri dan diverifikasi.</p>
  <h4>Poin bahasan</h4><p>['Pastikan nilai faktor kehilangan dan modulus dinamis merujuk pada kondisi suhu serta frekuensi yang relevan.', 'Periksa batas regangan, ketebalan, massa, ketahanan lingkungan, dan persyaratan adhesi komponen.', 'Konfirmasi apakah data katalog berasal dari pengujian material, komponen, atau rakitan lengkap.', 'Gunakan kurva ketergantungan suhu dan frekuensi, bukan satu angka nominal yang terlepas dari kondisi pengujian.']</p>
  <h4>Definisi &amp; notasi</h4><p>Data katalog adalah informasi kinerja dan batas penggunaan yang diterbitkan pabrikan untuk material atau komponen tertentu berdasarkan kondisi pengujian yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Kekakuan dinamis lapisan: k = E′A/t', 'Koefisien redaman struktural ekuivalen: h = ηk']</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lapisan katalog memiliki modulus dinamis E′ = 2.000.000 Pa, luas efektif A = 0,30 m², ketebalan t = 0,01 m, dan faktor kehilangan η = 0,12 pada kondisi operasi yang sesuai. Kekakuannya k = E′A/t = 2.000.000 × 0,30/0,01 = 60.000.000 N/m, sehingga h = ηk = 0,12 × 60.000.000 = 7.200.000 N/m.</p>
  <h4>Batas Cakupan</h4><p>Hasil tersebut hanya berlaku jika nilai katalog mewakili suhu, frekuensi, amplitudo, dan kondisi ikatan pada panel.</p>
  <h4>Keterkaitan</h4><p>Data komponen terpilih perlu diuji dengan hitungan tangan dan dibandingkan dengan batas aman serta mode gagal yang relevan.</p>
  <h4>Kesalahan umum</h4><p>Memilih bahan hanya berdasarkan nilai η tertinggi tanpa menilai kekakuan, suhu kerja, batas regangan, dan kecocokan perekat.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Redaman Struktural dan Histeretik pada Material dan Sambungan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Untuk balok penyangga instrumen optik, estimasi rasio redaman dari lebar puncak resonansi dapat menjadi pemeriksaan silang terhadap model struktural, selama puncak yang digunakan terisolasi dan pengukuran dilakukan dalam daerah linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi antara estimasi redaman dari pengukuran dan model hitungan tangan.</p>
  <h4>Poin bahasan</h4><p>['Gunakan frekuensi batas setengah daya yang diukur pada mode yang sama.', 'Bandingkan estimasi rasio redaman dengan nilai faktor kehilangan melalui η ≈ 2ζ untuk redaman kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perbandingan hasil dari pendekatan analitis sederhana dengan data pengukuran atau model lain untuk menemukan ketidakkonsistenan asumsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = (ω₂ − ω₁)/(2ω_n)', 'Q = 1/(2ζ)', 'η ≈ 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian balok menunjukkan ω₁ = 98 rad/s dan ω₂ = 102 rad/s di sekitar ω_n = 100 rad/s. Maka ζ = (102 − 98)/(2 × 100) = 0,02. Dari nilai tersebut Q = 1/(2 × 0,02) = 25 dan η ≈ 2 × 0,02 = 0,04, yang konsisten dengan η ≈ 1/25 = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Metode lebar pita mengasumsikan redaman kecil, mode dominan tunggal, dan respons linear. Tumpang tindih mode atau resolusi frekuensi yang buruk dapat mengubah estimasi.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menghubungkan hasil pengukuran dengan parameter katalog dan kriteria batas aman yang digunakan dalam desain.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan lebar pita pada dua puncak berbeda atau menggunakan frekuensi pusat yang tidak mewakili mode yang sedang diperiksa.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Redaman Struktural dan Histeretik pada Material dan Sambungan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Saat memasang lembar redaman pada rumah pompa, kebersihan permukaan, ketebalan perekat, tekanan pemasangan, dan waktu pematangan menentukan apakah lapisan bekerja sebagaimana diasumsikan dalam desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah praktik pemasangan yang mengubah kinerja redaman atau merusak sambungan.</p>
  <h4>Poin bahasan</h4><p>['Bersihkan permukaan dan ikuti prosedur persiapan yang ditentukan pabrikan.', 'Jaga ketebalan lapisan serta tekanan pemasangan agar kontak tidak terputus atau berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan proses pemasangan atau penggunaan dari spesifikasi desain dan petunjuk pabrikan yang dapat mengurangi kinerja komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>['η ≈ 2ζ untuk redaman kecil', 'h = ηk']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lapisan yang direncanakan memiliki η = 0,08 dan kekakuan efektif k = 500.000 N/m, maka koefisien redaman struktural ekuivalennya h = ηk = 0,08 × 500.000 = 40.000 N/m. Nilai ini hanya mewakili rancangan bila pemasangan aktual mempertahankan sifat dan kontak lapisan.</p>
  <h4>Batas Cakupan</h4><p>Nilai ekuivalen tidak menggantikan pemeriksaan mutu pemasangan. Sifat aktual dapat berubah akibat suhu, kontaminasi permukaan, pematangan perekat, dan pembebanan di luar spesifikasi.</p>
  <h4>Keterkaitan</h4><p>Praktik bengkel yang terkendali menjaga kesesuaian antara kinerja katalog, hitungan tangan, dan batas aman struktur.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan pompa segera setelah pemasangan tanpa memeriksa waktu pematangan, sehingga lapisan bergeser dan kehilangan kontak dengan rumah pompa.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas nisbah redaman zeta dan faktor kualitas q serta hubungan ketiganya secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan pompa sentrifugal, pemeriksaan silang antara ζ, Q, dan η dapat menemukan kesalahan hitung sebelum hasil dipakai untuk menilai respons dekat resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi hasil hitung redaman viskos menggunakan tiga parameter yang saling berhubungan.</p>
  <h4>Poin bahasan</h4><p>['Untuk sistem dengan redaman viskos, ζ = c/c_c, Q = 1/(2ζ), dan η = 2ζ = 1/Q.', 'Nilai c_c dihitung dari massa dan kekakuan, bukan ditentukan dari Q.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ adalah nisbah redaman tak berdimensi, Q adalah faktor kualitas tak berdimensi, dan η adalah faktor kehilangan tak berdimensi yang dalam model viskos setara dengan 2ζ.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'c_c = 2√(km)', 'ζ = c/c_c', 'Q = 1/(2ζ)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan pompa bermassa 25 kg memiliki kekakuan 100000 N/m dan koefisien redaman 500 N·s/m. Diperoleh ω_n = √(100000/25) = 63,25 rad/s dan c_c = 2√(25 × 100000) = 3162,28 N·s/m. Maka ζ = 500/3162,28 ≈ 0,1581, Q = 1/(2 × 0,1581) ≈ 3,162, dan η = 2 × 0,1581 ≈ 0,3162 = 1/3,162.</p>
  <h4>Batas Cakupan</h4><p>Hubungan Q = 1/(2ζ) merupakan pendekatan karakterisasi resonansi yang lazim untuk redaman kecil pada sistem viskos linear; penerapannya perlu ditinjau ulang untuk respons yang sangat teredam atau model nonlinier.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini menyambungkan data massa, kekakuan, dan redaman dengan besarnya puncak respons resonansi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang perlu dihindari adalah menghitung ζ dengan membagi c oleh k, karena nisbah yang benar memakai c_c sebagai penyebut.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran getaran pada kipas industri sering disalahartikan ketika teknisi menyamakan amplitudo puncak pada satu kecepatan putar dengan nilai Q sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kesalahan pengukuran lapangan dari kesalahan dalam menerapkan hubungan ζ, Q, dan η.</p>
  <h4>Poin bahasan</h4><p>['Q berkaitan dengan karakteristik resonansi, bukan ukuran langsung amplitudo getaran pada sembarang frekuensi.', 'Perbandingan lebar pita resonansi memerlukan pengukuran yang memadai di sekitar frekuensi alami.', 'Nilai ζ, Q, dan η harus merujuk pada model redaman serta kondisi operasi yang sama.']</p>
  <h4>Definisi &amp; notasi</h4><p>Q menggambarkan ketajaman resonansi, ζ menyatakan redaman relatif terhadap redaman kritis, sedangkan η menyatakan kehilangan energi relatif dalam formulasi redaman struktural atau ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = c/c_c', 'Q ≈ 1/(2ζ) untuk redaman kecil pada model viskos', 'η ≈ 1/Q ≈ 2ζ untuk redaman kecil']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas industri, satu pembacaan amplitudo saat putaran nominal tidak cukup untuk menetapkan Q. Teknisi perlu melakukan sapuan kecepatan yang terkendali di sekitar resonansi dan mencatat respons terhadap frekuensi; tanpa data tersebut, nilai Q tidak dapat ditentukan secara andal dari amplitudo tunggal.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan lebar pita setengah daya hanya layak jika puncak resonansi dapat dikenali, respons relatif linear, dan pengukuran cukup rapat di sekitar puncak.</p>
  <h4>Keterkaitan</h4><p>Pemilihan metode identifikasi yang tepat mencegah angka Q hasil pengujian dipakai sebagai pengganti koefisien redaman viskos tanpa dasar.</p>
  <h4>Kesalahan umum</h4><p>Kekeliruan lazim ialah menganggap η selalu sama dengan ζ; untuk hubungan redaman kecil yang digunakan di sini, η ≈ 2ζ.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka dudukan kompresor, pemilihan redaman perlu mempertimbangkan pengurangan puncak resonansi sekaligus transmisi getaran pada rentang kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan dasar teknis untuk memilih sasaran redaman dalam keputusan desain akhir.</p>
  <h4>Poin bahasan</h4><p>['Sasaran ζ yang lebih besar umumnya menurunkan ketajaman puncak resonansi pada model viskos.', 'Pemilihan redaman tidak boleh hanya didasarkan pada nilai Q; respons dan gaya yang diteruskan ke struktur penyangga juga perlu dinilai.', 'Verifikasi desain dilakukan pada rentang frekuensi operasi dan kondisi beban yang relevan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain redaman adalah pemilihan karakteristik dissipasi energi yang memenuhi kebutuhan respons, batas beban, dan kondisi operasi yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Q = 1/(2ζ)', 'η = 2ζ = 1/Q', 'c = 2ζ√(km)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model viskos dudukan kompresor dengan sasaran ζ = 0,20, diperoleh Q = 1/(2 × 0,20) = 2,5 dan η = 2 × 0,20 = 0,40. Nilai ini memberi titik awal perancangan; keputusan akhir tetap perlu diperiksa terhadap respons gaya dan getaran pada rentang operasi kompresor.</p>
  <h4>Batas Cakupan</h4><p>Sasaran ζ tidak menjamin kinerja memadai bila kekakuan, massa, eksitasi, atau karakteristik bantalan berubah dari kondisi model.</p>
  <h4>Keterkaitan</h4><p>Nilai ζ yang dipilih menentukan Q dan η yang konsisten, sedangkan hasil respons sistem menentukan apakah rancangan perlu direvisi.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan redaman tertinggi sebagai pilihan terbaik tanpa memeriksa transmisi getaran dan kebutuhan operasi dapat menghasilkan desain yang tidak sesuai.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Dalam laporan uji getaran panel pelindung mesin, notasi yang konsisten mencegah faktor kualitas tertukar dengan perpindahan atau besaran lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan simbol, arti fisik, dan satuan parameter redaman yang dipakai pada analisis.</p>
  <h4>Poin bahasan</h4><p>['ζ, Q, dan η tidak memiliki satuan.', 'c memiliki satuan N·s/m, sedangkan c_c memiliki satuan yang sama.', 'ω dan ω_n dinyatakan dalam rad/s, sementara frekuensi biasa dinyatakan dalam Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>ζ menyatakan nisbah redaman, Q menyatakan faktor kualitas, η menyatakan faktor kehilangan, c menyatakan koefisien redaman viskos, dan c_c menyatakan koefisien redaman kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = c/c_c', 'c_c = 2mω_n = 2√(km)', 'Q = 1/(2ζ)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian panel pelindung mesin, laporan mencatat ζ dan Q sebagai besaran tak berdimensi serta c dalam N·s/m. Dengan format itu, pembaca dapat membedakan nilai koefisien redaman dari nilai rasio redaman tanpa perlu menafsirkan angka berdasarkan satuan yang keliru.</p>
  <h4>Batas Cakupan</h4><p>Rad/s dan Hz tidak dapat dipertukarkan tanpa konversi; ω = 2πf.</p>
  <h4>Keterkaitan</h4><p>Notasi dan satuan yang jelas menjadi dasar untuk membandingkan hasil pengujian panel dengan hasil analisis atau spesifikasi.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan satuan pada ζ atau Q, atau memakai Hz sebagai pengganti ω dalam persamaan yang mensyaratkan rad/s, membuat interpretasi hasil tidak konsisten.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>E. Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Untuk panel aluminium yang bergetar, redaman struktural dapat dimodelkan melalui faktor kehilangan, tetapi penyetaraannya dengan redaman viskos bergantung pada asumsi respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan persamaan kerja serta kondisi saat hubungan antara ζ, Q, dan η dapat digunakan.</p>
  <h4>Poin bahasan</h4><p>['Pada model viskos, ζ ditentukan dari koefisien redaman terhadap redaman kritis.', 'Untuk redaman struktural ringan, η dapat dikaitkan dengan ζ melalui η ≈ 2ζ.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman struktural merepresentasikan kehilangan energi internal material atau sambungan, sedangkan redaman viskos merepresentasikan gaya yang sebanding dengan kecepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = c/c_c', 'Q ≈ 1/η', 'η ≈ 2ζ', 'h = ηk']</p>
  <h4>Contoh &amp; latihan</h4><p>Panel aluminium dengan faktor kehilangan η = 0,04 memiliki perkiraan ζ ≈ 0,04/2 = 0,02 dan Q ≈ 1/0,04 = 25. Nilai-nilai tersebut konsisten karena 1/(2 × 0,02) = 25; penyetaraan ini dipakai sebagai pendekatan redaman kecil.</p>
  <h4>Batas Cakupan</h4><p>Model η tidak selalu dapat diganti dengan koefisien viskos konstan pada seluruh rentang frekuensi, terutama bila sifat material atau sambungan berubah terhadap frekuensi.</p>
  <h4>Keterkaitan</h4><p>Persamaan kerja memberi jembatan antara pengukuran kehilangan energi panel dan parameter respons yang lebih umum dipakai dalam model getaran.</p>
  <h4>Kesalahan umum</h4><p>Memakai η = 2ζ sebagai identitas eksak untuk semua kondisi, termasuk redaman besar atau perilaku material yang bergantung frekuensi, melampaui asumsi pendekatan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>F. Nisbah Redaman Zeta dan Faktor Kualitas Q serta Hubungan Ketiganya: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Uji modal pada rangka mesin menggunakan lebar pita setengah daya untuk menaksir redaman dari puncak respons frekuensi yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan hitung yang dapat diikuti dari data frekuensi menuju ζ, Q, dan η.</p>
  <h4>Poin bahasan</h4><p>['Tentukan frekuensi alami ω_n dari puncak resonansi yang telah diidentifikasi.', 'Catat frekuensi batas setengah daya ω_1 dan ω_2.', 'Hitung ζ, lalu gunakan hubungan redaman kecil untuk mendapatkan Q dan η.', 'Periksa kembali konsistensi dengan menghitung 1/(2ζ) dan 1/Q.']</p>
  <h4>Definisi &amp; notasi</h4><p>Metode lebar pita setengah daya menaksir nisbah redaman dari jarak antara dua frekuensi di sekitar resonansi yang memenuhi kriteria setengah daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = (ω_2 − ω_1)/(2ω_n)', 'Q ≈ 1/(2ζ)', 'η ≈ 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka mesin, hasil uji memberikan ω_1 = 98 rad/s, ω_2 = 102 rad/s, dan ω_n = 100 rad/s. Langkah pertama, ζ = (102 − 98)/(2 × 100) = 4/200 = 0,02. Langkah kedua, Q ≈ 1/(2 × 0,02) = 25. Langkah ketiga, η ≈ 2 × 0,02 = 0,04, dan pemeriksaan 1/Q = 1/25 = 0,04 mengonfirmasi konsistensi.</p>
  <h4>Batas Cakupan</h4><p>Rumus lebar pita ini merupakan pendekatan untuk sistem dengan redaman kecil dan puncak resonansi yang dapat diukur secara jelas.</p>
  <h4>Keterkaitan</h4><p>Urutan tersebut mengubah data uji frekuensi menjadi parameter yang dapat dibandingkan dengan model dan sasaran desain.</p>
  <h4>Kesalahan umum</h4><p>Menukar ω_1 dengan ω_2 hingga selisih frekuensi bernilai negatif menunjukkan kesalahan pengurutan data; gunakan batas bawah sebagai ω_1 dan batas atas sebagai ω_2.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran redaman dengan metode setengah daya (half-power bandwidth) secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka motor pompa yang diuji dengan eksitasi harmonik, identifikasi simbol sejak awal mencegah kekeliruan antara frekuensi sudut dan frekuensi dalam hertz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan notasi dan satuan yang diperlukan untuk membaca lebar pita setengah daya pada kurva respons frekuensi.</p>
  <h4>Poin bahasan</h4><p>['ω_n adalah frekuensi sudut alami tak teredam, dengan satuan rad/s.', 'ω_1 dan ω_2 adalah frekuensi sudut pada kedua sisi puncak ketika daya respons mencapai setengah nilai puncaknya, dengan satuan rad/s.', 'Δω = ω_2 − ω_1 adalah lebar pita setengah daya, dengan satuan rad/s.', 'ζ adalah rasio redaman, tanpa satuan; Q adalah faktor kualitas, tanpa satuan.', 'f_1, f_2, dan f_n menyatakan frekuensi dalam hertz, dengan hubungan ω = 2πf.']</p>
  <h4>Definisi &amp; notasi</h4><p>Titik setengah daya pada respons amplitudo terjadi ketika amplitudo turun menjadi 1/√2 kali amplitudo puncak, sehingga kuadrat amplitudo sebanding dengan setengah nilai puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Δω = ω_2 − ω_1', 'Δf = f_2 − f_1', 'ζ ≈ Δω/(2ω_n) = Δf/(2f_n)', 'Q ≈ 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka motor dengan f_n ≈ 50 Hz, titik setengah daya tercatat pada f_1 = 48 Hz dan f_2 = 52 Hz. Δf = 4 Hz, sehingga ζ ≈ 4/(2 × 50) = 0,04 dan Q ≈ 1/(2 × 0,04) = 12,5.</p>
  <h4>Batas Cakupan</h4><p>Simbol frekuensi sudut dan frekuensi biasa tidak boleh dicampur dalam satu perhitungan tanpa konversi faktor 2π.</p>
  <h4>Keterkaitan</h4><p>Notasi ini menjadi dasar persamaan, pembacaan kurva, dan evaluasi hasil uji pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Δf sebagai frekuensi alami, bukan selisih antara dua frekuensi setengah daya, menghasilkan rasio redaman yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji pegas-redam untuk dudukan instrumen, metode ini menghubungkan bentuk puncak resonansi dengan redaman ekuivalen sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan pendekatan dan kondisi yang diperlukan agar lebar pita dapat ditafsirkan sebagai rasio redaman.</p>
  <h4>Poin bahasan</h4><p>['Metode diterapkan pada respons frekuensi sistem yang memiliki puncak resonansi terpisah dan dapat diukur dengan resolusi memadai.', 'Respons diasumsikan linear, stasioner, dan didominasi satu mode di sekitar puncak yang dianalisis.', 'Redaman harus cukup kecil agar pendekatan pita sempit layak digunakan.', 'Untuk model viskos satu derajat kebebasan, titik setengah daya ditentukan dari respons terhadap gaya harmonik.']</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ membandingkan koefisien redaman aktual c dengan redaman kritis c_c; metode setengah daya memperkirakan ζ dari lebar resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'ζ = c/c_c', 'ζ ≈ (ω_2 − ω_1)/(2ω_n)', 'Q ≈ 1/(2ζ)', 'Untuk redaman struktural ringan, η ≈ 2ζ dan h = ηk']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja uji dengan m = 20 kg dan k = 80.000 N/m, c_c = 2√(80.000 × 20) = 2.529,82 N·s/m. Jika hasil pita setengah daya memberi ζ ≈ 0,03, maka c ekuivalen ≈ 0,03 × 2.529,82 = 75,89 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Rumus ζ ≈ Δω/(2ω_n) merupakan pendekatan untuk redaman ringan; kopling mode, ketidaklinieran, atau puncak yang tumpang tindih dapat membuat estimasi bias.</p>
  <h4>Keterkaitan</h4><p>Asumsi ini harus diperiksa sebelum prosedur hitung pada subbab C diterapkan pada data eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan persamaan pita sempit pada respons dengan beberapa puncak berdekatan tanpa pemisahan modal dapat menghasilkan redaman yang tidak mewakili satu mode.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pengujian balok konsol dengan sensor akselerometer memerlukan urutan pengolahan data yang konsisten agar frekuensi batas tidak dipilih hanya berdasarkan perkiraan visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan urutan kerja dari pemeriksaan data hingga perhitungan rasio redaman.</p>
  <h4>Poin bahasan</h4><p>['Ambil respons amplitudo terhadap frekuensi dengan rentang yang mencakup kedua sisi resonansi.', 'Tentukan amplitudo maksimum dan frekuensi puncak ω_r.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah rangkaian penentuan puncak, tingkat setengah daya, frekuensi batas, dan rasio redaman dari data respons yang telah dikalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['A_hp = A_max/√2', 'Δω = ω_2 − ω_1', 'ζ ≈ Δω/(2ω_n)', 'Q ≈ 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada balok konsol, amplitudo puncak 14,14 mm/s² memberi A_hp = 14,14/√2 = 10,00 mm/s². Jika titik silang berada pada 31 Hz dan 33 Hz serta f_n ≈ 32 Hz, maka Δf = 2 Hz dan ζ ≈ 2/(2 × 32) = 0,03125.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi antar titik ukur hanya layak jika resolusi frekuensi cukup rapat dan kurva berubah mulus di sekitar kedua titik setengah daya.</p>
  <h4>Keterkaitan</h4><p>Hasil frekuensi batas dari langkah ini dapat diperiksa terhadap kurva atau tabel standar pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan setengah amplitudo, bukan amplitudo maksimum dibagi √2, akan memilih titik yang bukan titik setengah daya.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada rumah bantalan kipas industri, kurva respons yang diplot pada sumbu frekuensi membantu teknisi menilai posisi batas pita tanpa membaca titik puncak secara keliru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan grafik dan tabel respons untuk memperoleh frekuensi setengah daya serta mengenali keterbatasan resolusi pembacaan.</p>
  <h4>Poin bahasan</h4><p>['Pastikan sumbu horizontal menunjukkan frekuensi dengan satuan yang jelas dan sumbu vertikal menunjukkan amplitudo respons.', 'Baca amplitudo maksimum, lalu tentukan tingkat 0,707 kali nilai puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Grafik standar respons frekuensi menyajikan perubahan amplitudo terhadap frekuensi; lebar antara dua persilangan pada tingkat 0,707 dari puncak adalah Δf.</p>
  <h4>Rumus &amp; prosedur</h4><p>['A_hp ≈ 0,707A_max', 'Δf = f_2 − f_1', 'ζ ≈ Δf/(2f_n)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva rumah bantalan kipas menunjukkan puncak 7,0 mm/s pada 25 Hz. Tingkat setengah daya ≈ 0,707 × 7,0 = 4,949 mm/s. Pembacaan kurva memberi f_1 = 24 Hz dan f_2 = 26 Hz, sehingga ζ ≈ 2/(2 × 25) = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Ketebalan garis, skala grafik, derau, dan jarak antarbaris tabel membatasi ketelitian pembacaan; catat ketidakpastian frekuensi batas.</p>
  <h4>Keterkaitan</h4><p>Pembacaan grafik yang baik menyediakan masukan kuantitatif untuk penilaian batas aman pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Membaca frekuensi puncak sebagai salah satu batas pita membuat Δf lebih kecil daripada nilai sebenarnya.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Untuk penyangga motor kompresor yang beroperasi dekat frekuensi putar, hasil redaman perlu ditinjau bersama amplitudo getaran dan rentang kecepatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun pemeriksaan rekayasa yang mengaitkan hasil ζ dengan risiko penguatan resonansi tanpa menyamakan estimasi redaman dengan sertifikasi keselamatan.</p>
  <h4>Poin bahasan</h4><p>['Bandingkan frekuensi operasi dengan rentang resonansi yang diperkirakan dari lebar pita.', 'Periksa amplitudo aktual pada kecepatan minimum, nominal, dan maksimum yang diizinkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah margin desain yang ditetapkan terhadap batas operasi atau respons yang diizinkan; nilainya tidak dapat ditentukan hanya dari ζ hasil uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Q ≈ 1/(2ζ)', 'M_max ≈ Q untuk sistem ringan teredam dekat resonansi', 'Faktor keamanan = batas respons yang diizinkan/respons hasil analisis']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penyangga kompresor dengan ζ = 0,05, Q ≈ 1/(2 × 0,05) = 10 dan penguatan maksimum pendekatan M_max ≈ Q = 10. Jika batas respons proyek 5 mm/s dan respons hasil analisis 2,5 mm/s, faktor keamanan respons = 5/2,5 = 2.</p>
  <h4>Batas Cakupan</h4><p>Hubungan M_max ≈ Q adalah pendekatan untuk sistem linear dengan redaman ringan; batas aman harus ditentukan dari beban, fatigue, spesifikasi mesin, dan evaluasi risiko.</p>
  <h4>Keterkaitan</h4><p>Jika margin hasil penilaian tidak mencukupi, telaah mode gagal pada subbab F sebelum memilih komponen pengganti.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Q sebagai faktor keamanan universal mengabaikan amplitudo eksitasi, batas tegangan, dan kondisi operasi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>F. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka gantry laboratorium, gangguan pemasangan sensor dan eksitasi dari motor penggerak dapat menyamarkan bentuk puncak modal yang sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali penyebab hasil setengah daya tidak andal dan menentukan tindakan pencegahan yang sesuai.</p>
  <h4>Poin bahasan</h4><p>['Klip sensor yang longgar dapat menambah derau atau mengubah respons lokal rangka.', 'Resolusi sapuan yang terlalu kasar dapat melewatkan persilangan pada tingkat setengah daya.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal pengukuran adalah keadaan akuisisi atau pemodelan yang membuat frekuensi batas dan redaman terhitung tidak mewakili respons sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>['A_hp = A_max/√2', 'ζ ≈ (ω_2 − ω_1)/(2ω_n)', 'Ketidakpastian Δω dipengaruhi ketidakpastian ω_1 dan ω_2']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gantry dengan f_n ≈ 40 Hz, persilangan terukur f_1 = 39 Hz dan f_2 = 41 Hz memberi ζ ≈ 2/(2 × 40) = 0,025. Jika sapuan kasar membuat kedua batas masing-masing meleset 0,5 Hz ke arah yang memperlebar pita, Δf tercatat 3 Hz dan ζ terhitung 3/(2 × 40) = 0,0375.</p>
  <h4>Batas Cakupan</h4><p>Besarnya bias dalam contoh bergantung pada arah kesalahan pembacaan; data nyata perlu dinilai dengan ketidakpastian instrumen dan pengulangan.</p>
  <h4>Keterkaitan</h4><p>Pencegahan kesalahan pengukuran penting sebelum hasil digunakan untuk memilih isolator atau komponen redam dari katalog.</p>
  <h4>Kesalahan umum</h4><p>Menerima satu sapuan tanpa memeriksa kestabilan eksitasi dan pengulangan dapat menyembunyikan variasi yang signifikan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>G. Pengukuran Redaman dengan Metode Setengah Daya (Half-Power Bandwidth): Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Untuk isolator elastomer pada unit HVAC atap, hasil uji perlu diterjemahkan menjadi persyaratan dinamis yang dapat dibandingkan dengan data katalog pabrikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan estimasi redaman dengan parameter komponen, kondisi pemasangan, dan proses verifikasi pemilihan.</p>
  <h4>Poin bahasan</h4><p>['Catat massa yang ditopang, frekuensi operasi, suhu, beban tiap penyangga, dan kondisi lingkungan.', 'Bandingkan kekakuan dinamis serta data redaman katalog pada frekuensi dan suhu yang relevan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan komponen dari katalog adalah pencocokan kebutuhan sistem dengan karakteristik terukur atau terdeklarasi pabrikan, bukan sekadar memilih nilai redaman nominal.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ ≈ Δf/(2f_n)', 'Q ≈ 1/(2ζ)', 'c_c = 2√(km)', 'c = ζc_c']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk unit HVAC dengan m = 120 kg dan kekakuan ekuivalen k = 1.200.000 N/m, c_c = 2√(1.200.000 × 120) = 24.000 N·s/m. Jika pengukuran memberi ζ ≈ 0,04, kebutuhan redaman viskos ekuivalen c ≈ 0,04 × 24.000 = 960 N·s/m; nilai katalog harus diperiksa pada kondisi kerja yang sama.</p>
  <h4>Batas Cakupan</h4><p>Parameter katalog dapat berbeda menurut frekuensi, suhu, amplitudo, prategang, dan metode uji pabrikan; nilai nominal tidak menjamin kinerja terpasang.</p>
  <h4>Keterkaitan</h4><p>Verifikasi rakitan menutup siklus dari pengukuran setengah daya menuju evaluasi kinerja komponen di lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memilih isolator hanya berdasarkan nilai kekakuan statis tanpa memeriksa redaman dinamis dan beban aktual dapat menghasilkan respons yang tidak sesuai.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pengukuran Redaman dengan Kenaikan Resonansi (Resonant Rise)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran redaman dengan kenaikan resonansi (resonant rise) secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengukuran Redaman dengan Kenaikan Resonansi (Resonant Rise): Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada pengujian meja mesin kecil dengan eksitasi harmonik, kenaikan resonansi dibaca dari kurva rasio amplitudo respons terhadap amplitudo gaya sebagai fungsi rasio frekuensi r = ω/ωₙ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah tinggi puncak kurva resonansi menjadi perkiraan redaman viskos tanpa mencampuradukkan amplitudo respons dengan amplitudo eksitasi.</p>
  <h4>Poin bahasan</h4><p>['Pastikan sumbu vertikal menyatakan faktor pembesaran M, bukan perpindahan absolut.', 'Catat frekuensi alami ωₙ dan tinggi puncak Mₘₐₓ pada kondisi uji yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pembesaran M adalah perbandingan amplitudo respons tunak dengan amplitudo respons statis akibat gaya harmonik yang sama. Kenaikan resonansi adalah nilai puncak M saat frekuensi eksitasi mendekati frekuensi alami.</p>
  <h4>Rumus &amp; prosedur</h4><p>M(r) = 1/√((1 − r²)² + (2ζr)²); untuk redaman kecil, Mₘₐₓ ≈ Q = 1/(2ζ), η = 2ζ = 1/Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja mesin, grafik menunjukkan Mₘₐₓ = 12,5. Maka Q ≈ 12,5, ζ ≈ 1/(2 × 12,5) = 0,04, dan η ≈ 0,08.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Mₘₐₓ ≈ Q berlaku untuk sistem linear dengan redaman kecil dan respons dominan satu mode; ketidakpastian pembacaan grafik langsung memengaruhi hasil ζ.</p>
  <h4>Keterkaitan</h4><p>Pembacaan puncak menjadi masukan awal untuk pemeriksaan batas operasi dan dapat dibandingkan dengan estimasi dari lebar pita setengah daya.</p>
  <h4>Kesalahan umum</h4><p>Membaca kurva pada skala logaritmik seolah-olah skalanya linear akan menghasilkan faktor pembesaran yang keliru.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran Redaman dengan Kenaikan Resonansi (Resonant Rise): Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka dudukan pompa yang beroperasi dekat frekuensi alami, kriteria penerimaan harus mempertimbangkan batas amplitudo struktur, variasi kecepatan, dan ketidakpastian pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cara membandingkan kenaikan resonansi terukur dengan batas rancangan tanpa menganggap satu faktor keamanan berlaku untuk semua mesin.</p>
  <h4>Poin bahasan</h4><p>['Tentukan amplitudo maksimum yang diizinkan dari persyaratan komponen, sambungan, dan proses.', 'Gunakan faktor keamanan yang ditetapkan oleh standar atau analisis risiko proyek, lalu dokumentasikan dasar pemilihannya.', 'Periksa rentang frekuensi operasi dan kemungkinan perubahan kekakuan atau massa setelah instalasi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio kapasitas atau batas yang dapat diterima terhadap tuntutan desain. Dalam evaluasi resonansi, penerapannya harus dinyatakan terhadap besaran yang jelas, misalnya amplitudo atau tegangan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk redaman kecil, Mₘₐₓ ≈ Q = 1/(2ζ), η = 2ζ = 1/Q; faktor keamanan amplitudo dapat ditulis n_A = A_batas/A_operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan pompa, amplitudo respons terukur 0,6 mm dan batas proyek 1,5 mm. Faktor keamanan amplitudo n_A = 1,5/0,6 = 2,5. Nilai tersebut hanya memenuhi kriteria proyek jika batas dan kondisi pengukurannya memang sebanding.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada nilai faktor keamanan universal yang dapat diturunkan hanya dari tinggi puncak resonansi; batas penerimaan harus mengikuti standar, spesifikasi mesin, dan konsekuensi kegagalan.</p>
  <h4>Keterkaitan</h4><p>Setelah nilai batas ditetapkan, pemilihan peredam dan verifikasi respons pada seluruh rentang putaran dapat dilakukan secara konsisten.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sistem aman hanya karena ζ terukur positif mengabaikan amplitudo yang mungkin tetap melampaui batas komponen.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Redaman dengan Kenaikan Resonansi (Resonant Rise): Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada struktur penyangga kipas industri, puncak resonansi yang tampak dapat berubah akibat kelonggaran baut, gesekan sambungan, atau respons beberapa mode yang bertumpuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kondisi pengujian yang membuat estimasi redaman dari kenaikan resonansi tidak mewakili perilaku struktur sebenarnya.</p>
  <h4>Poin bahasan</h4><p>['Periksa kelonggaran sambungan dan perubahan kondisi tumpuan sebelum menyapu frekuensi.', 'Gunakan rentang sapuan yang cukup untuk menangkap puncak dan sisi kurva di sekitarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal pengukuran adalah kondisi mekanis atau prosedural yang menyebabkan bentuk puncak, frekuensi puncak, atau amplitudo respons terukur menyimpang dari respons sistem yang hendak dievaluasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model satu derajat kebebasan dengan redaman kecil, Mₘₐₓ ≈ Q = 1/(2ζ); hubungan ini tidak dapat diandalkan bila respons nonlinier atau puncak mode saling tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas, sapuan naik menghasilkan puncak 8,0 sedangkan sapuan turun menghasilkan 10,0. Karena hasil berbeda, menghitung ζ dari satu puncak saja tidak layak; penyebab seperti kelonggaran atau gesekan perlu diperiksa terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan puncak tidak membuktikan satu penyebab tertentu; diagnosis memerlukan pemeriksaan sambungan, sensor, kondisi eksitasi, dan respons terhadap perubahan amplitudo.</p>
  <h4>Keterkaitan</h4><p>Kualitas hasil pengukuran menentukan apakah data dapat dipakai untuk kriteria keselamatan atau pemilihan komponen.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak yang melebar selalu berarti redaman viskos meningkat dapat menutupi gesekan kering atau kerusakan sambungan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran Redaman dengan Kenaikan Resonansi (Resonant Rise): Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada isolator elastomer untuk unit ventilasi atap, data katalog perlu dicocokkan dengan massa yang ditopang, frekuensi kerja, suhu, dan batas perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan target redaman hasil pengukuran menjadi persyaratan komponen yang dapat dibandingkan dengan data pabrikan.</p>
  <h4>Poin bahasan</h4><p>['Periksa apakah katalog menyatakan koefisien redaman, rasio redaman ζ, faktor rugi η, atau hanya kurva respons.', 'Cocokkan kondisi uji katalog dengan suhu, frekuensi, beban, dan amplitudo aplikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan komponen adalah proses mencocokkan parameter dinamis dan batas mekanis komponen katalog dengan kebutuhan sistem aktual, bukan sekadar memilih nilai redaman terbesar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model viskos, ζ = c/c_c dan c_c = 2√(km); untuk redaman kecil, Q ≈ 1/(2ζ) dan η = 2ζ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk unit dengan k = 400 000 N/m dan m = 100 kg, c_c = 2√(400 000 × 100) = 12 649,1 N·s/m. Jika target ζ = 0,05, maka c = 0,05 × 12 649,1 ≈ 632,5 N·s/m, dengan asumsi model viskos setara.</p>
  <h4>Batas Cakupan</h4><p>Nilai ekuivalen c tidak selalu dapat dibandingkan langsung dengan isolator elastomer karena sifatnya dapat bergantung pada frekuensi, suhu, amplitudo, dan prategang.</p>
  <h4>Keterkaitan</h4><p>Parameter katalog yang dipilih perlu diuji pada rakitan aktual agar pengaruh dudukan, baut, dan distribusi beban ikut tercakup.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen hanya berdasarkan satu angka ζ katalog tanpa memeriksa kondisi pengujian dapat menghasilkan respons terpasang yang berbeda.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Redaman dengan Kenaikan Resonansi (Resonant Rise): Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada balok penyangga instrumen laboratorium, hasil puncak resonansi dapat diperiksa silang dengan perkiraan redaman dari frekuensi batas setengah daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji konsistensi hasil pengukuran resonant rise menggunakan perhitungan sederhana yang independen.</p>
  <h4>Poin bahasan</h4><p>['Catat frekuensi alami ωₙ serta dua frekuensi pada titik setengah daya, ω₁ dan ω₂.', 'Hitung ζ dari lebar pita dan bandingkan dengan estimasi dari puncak resonansi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah pembandingan dua estimasi redaman yang berasal dari ciri respons berbeda, dengan asumsi pengujian berada pada kondisi linear dan mode yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk redaman kecil, ζ ≈ (ω₂ − ω₁)/(2ωₙ), Q ≈ 1/(2ζ), η = 2ζ = 1/Q, dan Mₘₐₓ ≈ Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada balok instrumen, ωₙ = 100 rad/s, ω₁ = 98 rad/s, dan ω₂ = 102 rad/s. Maka ζ ≈ (102 − 98)/(2 × 100) = 0,02, Q ≈ 25, η ≈ 0,04, dan Mₘₐₓ ≈ 25.</p>
  <h4>Batas Cakupan</h4><p>Rumus lebar pita merupakan pendekatan untuk redaman kecil; resolusi frekuensi, derau, dan tumpang tindih mode dapat menggeser titik setengah daya.</p>
  <h4>Keterkaitan</h4><p>Kesesuaian antara hasil lebar pita dan tinggi puncak memperkuat keyakinan terhadap model satu mode, tetapi tidak menggantikan validasi kondisi operasi.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi dalam hertz dengan frekuensi sudut dalam rad/s pada satu hitungan dapat membuat rasio lebar pita tidak konsisten.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dekremen logaritmik pada getaran bebas sebagai pembanding metode ukur redaman secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini memakai meja uji pompa kecil dengan massa bergerak 18 kg dan pegas katalog yang kekakuannya 12.000 N/m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah redaman yang terukur pada rakitan meja uji sesuai dengan kebutuhan pemilihan komponen dan karakteristik yang tercantum di katalog.</p>
  <h4>Poin bahasan</h4><p>['Berikan simpangan awal pada meja, lepaskan tanpa dorongan tambahan, lalu rekam puncak simpangan pada sisi yang sama.', 'Pilih pegas berdasarkan kekakuan dan batas beban katalog; gunakan pengukuran dekremen untuk mengevaluasi redaman rakitan, bukan untuk menggantikan data katalog.', 'Catat suhu, konfigurasi dudukan, dan kondisi pelumas karena semuanya dapat memengaruhi hasil pengukuran.']</p>
  <h4>Definisi &amp; notasi</h4><p>Dekremen logaritmik adalah logaritma natural rasio amplitudo dua puncak searah yang dipisahkan sejumlah siklus tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (1/n) ln(x₀/xₙ); ζ = δ/√(4π² + δ²); c_c = 2√(km).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan puncak awal 8,0 mm dan puncak kelima 3,6 mm, δ = ln(8,0/3,6)/5 ≈ 0,1597 dan ζ ≈ 0,0254. Untuk m = 18 kg dan k = 12.000 N/m, c_c = 2√(18 × 12.000) ≈ 929,5 N·s/m; estimasi c = ζc_c ≈ 23,6 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Estimasi ζ dan c mengasumsikan respons mendekati sistem satu derajat kebebasan dengan redaman viskos ringan dan sifat komponen yang tidak berubah selama pengujian.</p>
  <h4>Keterkaitan</h4><p>Nilai hasil uji dapat dibandingkan dengan informasi katalog pegas, tetapi koefisien redaman rakitan perlu diukur atau diperoleh dari spesifikasi peredam yang terpisah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai kekakuan pegas katalog sekaligus menentukan redaman adalah keliru karena kekakuan dan koefisien redaman merupakan parameter berbeda.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan ini menggunakan osilasi bebas dudukan motor listrik pada rangka baja setelah motor dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan hasil pengolahan puncak simpangan konsisten dengan hitungan manual dan hubungan antara dekremen, rasio redaman, serta faktor kualitas.</p>
  <h4>Poin bahasan</h4><p>['Gunakan puncak dengan arah yang sama agar rasio amplitudo mewakili jumlah siklus yang diketahui.', 'Periksa satuan amplitudo karena rasio x₀/xₙ harus tak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ menyatakan perbandingan koefisien redaman terhadap redaman kritis, sedangkan faktor kualitas Q untuk redaman ringan berhubungan dengan ζ melalui Q = 1/(2ζ).</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (1/n) ln(x₀/xₙ); ζ = δ/√(4π² + δ²); Q = 1/(2ζ).</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga siklus setelah puncak 12,0 mm, amplitudo terukur 8,0 mm. Maka δ = ln(12,0/8,0)/3 ≈ 0,1352, ζ = 0,1352/√(4π² + 0,1352²) ≈ 0,0215, dan Q ≈ 1/(2 × 0,0215) ≈ 23,2.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ζ ≈ δ/(2π) dan Q ≈ π/δ hanya layak ketika redaman cukup kecil; hitungan di atas menggunakan persamaan eksak untuk ζ.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang ini membantu menemukan salah hitung jumlah siklus atau kesalahan memasukkan rasio amplitudo pada lembar kerja.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jarak antara dua puncak searah sebagai setengah siklus akan menggandakan nilai dekremen yang diperoleh.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Skenario bengkel ini mengamati getaran bebas pintu pelindung mesin perkakas setelah pintu dilepas dari posisi kecil yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali gangguan pengukuran yang membuat dekremen logaritmik tidak lagi mewakili redaman pintu dan engsel.</p>
  <h4>Poin bahasan</h4><p>['Pasang sensor pada titik yang sama untuk seluruh rekaman dan hindari kabel sensor menarik panel.', 'Rekam beberapa puncak searah dengan laju sampling memadai agar puncak tidak terlewat.</p>
  <h4>Definisi &amp; notasi</h4><p>Penerapan dekremen logaritmik yang sah memerlukan peluruhan amplitudo yang dapat direpresentasikan secara konsisten oleh model redaman yang dipilih.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (1/n) ln(x₀/xₙ); ζ = δ/√(4π² + δ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rekaman pintu, puncak searah turun dari 10 mm menjadi 7 mm dalam dua siklus. Jika respons bebas dan puncaknya sah, δ = ln(10/7)/2 ≈ 0,1783 dan ζ ≈ 0,0284. Nilai ini tidak layak dipakai apabila salah satu puncak terjadi saat pintu membentur pembatas.</p>
  <h4>Batas Cakupan</h4><p>Benturan, kelonggaran engsel, gesekan kering yang berubah terhadap amplitudo, dan tumpang tindih getaran rangka dapat melanggar asumsi redaman viskos linear.</p>
  <h4>Keterkaitan</h4><p>Jika peluruhan menunjukkan perubahan pola yang jelas antarbagian rekaman, pertimbangkan model redaman nonviskos atau evaluasi komponen secara terpisah.</p>
  <h4>Kesalahan umum</h4><p>Memilih puncak terdekat tanpa memeriksa arah osilasi dan jumlah siklus dapat menghasilkan nilai δ yang tidak sebanding.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Keputusan desain diterapkan pada penyangga tangki pencampur laboratorium yang menunjukkan getaran setelah pengaduk berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hasil pengukuran peluruhan menjadi dasar teknis untuk menerima konfigurasi penyangga atau meminta penyesuaian.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan rentang penerimaan ζ sebelum pengujian dan nyatakan kondisi beban serta titik ukur.', 'Gunakan hasil beberapa pengulangan untuk menilai sebaran, bukan hanya satu rekaman yang tampak baik.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah penilaian terdokumentasi atas kesesuaian hasil pengukuran terhadap kriteria kinerja dan batas model yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (1/n) ln(x₀/xₙ); ζ = δ/√(4π² + δ²); Q = 1/(2ζ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tangki, puncak 6,0 mm turun menjadi 3,0 mm dalam empat siklus. δ = ln(2)/4 ≈ 0,1733, ζ ≈ 0,0276, dan Q ≈ 18,1. Jika kriteria proyek mensyaratkan ζ sekurang-kurangnya 0,025, hasil ini memenuhi kriteria tersebut, dengan syarat pengulangan dan kondisi operasi juga memenuhi prosedur.</p>
  <h4>Batas Cakupan</h4><p>Kesimpulan penerimaan tidak dapat digeneralisasi ke kondisi massa, suhu, atau sambungan yang berbeda dari pengujian.</p>
  <h4>Keterkaitan</h4><p>Keputusan dapat diikuti pengujian respons paksa atau pemeriksaan sambungan bila gejala operasi tidak sejalan dengan hasil getaran bebas.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan desain aman hanya dari ζ yang memenuhi target tanpa memeriksa amplitudo operasi, beban, dan kemungkinan resonansi merupakan keputusan yang tidak lengkap.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Contoh notasi merujuk pada pengukuran getaran bebas bentang pendek jembatan pejalan kaki menggunakan sensor perpindahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan pencatatan simbol dan satuan agar data pengukuran dapat ditafsirkan serta dibandingkan tanpa ambiguitas.</p>
  <h4>Poin bahasan</h4><p>['Nyatakan x₀ dan xₙ sebagai amplitudo puncak searah, bukan posisi rata-rata.', 'Tuliskan n sebagai jumlah siklus penuh di antara kedua puncak yang dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol δ menyatakan dekremen logaritmik, ζ rasio redaman, x amplitudo simpangan, dan n jumlah siklus penuh antara puncak yang dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (1/n) ln(|x₀|/|xₙ|); ζ = δ/√(4π² + δ²); f_d = ω_d/(2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jembatan, amplitudo puncak searah turun dari 4,0 mm menjadi 2,5 mm setelah tiga siklus. δ = ln(4,0/2,5)/3 ≈ 0,1567 dan ζ ≈ 0,0249. Milimeter saling menghapus dalam rasio, sehingga δ dan ζ tak berdimensi.</p>
  <h4>Batas Cakupan</h4><p>Nilai f_d bersatuan Hz, sedangkan ω_d bersatuan rad/s; jangan menyamakan keduanya tanpa faktor 2π.</p>
  <h4>Keterkaitan</h4><p>Pencatatan simbol yang konsisten memungkinkan data lapangan dibandingkan dengan model dinamik serta laporan laboratorium.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan xₙ dalam meter dan x₀ dalam milimeter tanpa konversi membuat rasio amplitudo keliru sebesar faktor 1.000.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>F. Dekremen Logaritmik pada Getaran Bebas sebagai Pembanding Metode Ukur Redaman: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Persamaan kerja diterapkan pada unit kipas ventilasi yang diuji setelah suplai daya diputus dan rotor dibiarkan meluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rangkaian perhitungan dekremen logaritmik serta kondisi yang harus dipenuhi sebelum hasilnya digunakan sebagai estimasi redaman.</p>
  <h4>Poin bahasan</h4><p>['Ambil amplitudo puncak dari komponen getaran yang sama dan pilih puncak searah.', 'Hitung δ dari rasio amplitudo, kemudian konversi ke ζ menggunakan hubungan eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Getaran bebas teredam adalah respons sistem setelah eksitasi luar dihentikan, dengan amplitudo yang berkurang akibat mekanisme redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ = (1/n) ln(x₀/xₙ); ζ = δ/√(4π² + δ²); ω_d = ω_n√(1 − ζ²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas, puncak getaran turun dari 5,0 mm menjadi 3,0 mm dalam empat siklus. δ = ln(5,0/3,0)/4 ≈ 0,1277 dan ζ = 0,1277/√(4π² + 0,1277²) ≈ 0,0203.</p>
  <h4>Batas Cakupan</h4><p>Persamaan mengasumsikan sistem linear dengan satu mode dominan, redaman viskos, amplitudo terukur yang tidak tercemar mode lain, dan respons kurang teredam.</p>
  <h4>Keterkaitan</h4><p>Untuk peluruhan yang dipengaruhi gesekan bantalan atau beberapa mode, dekremen logaritmik tetap dapat menjadi indikator, tetapi interpretasi sebagai ζ viskos perlu kehati-hatian.</p>
  <h4>Kesalahan umum</h4><p>Memakai amplitudo puncak yang berasal dari mode berbeda dapat membuat rasio x₀/xₙ tidak menggambarkan peluruhan satu respons yang sama.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengaruh redaman terhadap amplitudo resonansi dan transmissibilitas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan pompa sentrifugal di pabrik, keputusan desain harus menimbang amplitudo mesin sekaligus gaya getar yang diteruskan ke fondasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pilihan redaman dan isolasi yang sesuai dengan rentang kecepatan operasi pompa.</p>
  <h4>Poin bahasan</h4><p>['Redaman viskos yang lebih besar umumnya menurunkan puncak respons di sekitar resonansi.', 'Di atas resonansi, peningkatan redaman dapat menaikkan transmissibilitas gaya pada sebagian rentang frekuensi.', 'Keputusan akhir perlu memeriksa respons saat penyalaan, operasi tunak, dan penghentian pompa.']</p>
  <h4>Definisi &amp; notasi</h4><p>Transmissibilitas adalah rasio amplitudo respons keluaran terhadap amplitudo masukan, dengan jenis respons dan masukan dinyatakan secara jelas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk eksitasi harmonik oleh gaya, magnifikasi perpindahan M = 1/√[(1 − r²)² + (2ζr)²], dengan r = ω/ωₙ. Untuk isolator yang menerima gerak dasar, transmissibilitas perpindahan Tₓ = √[1 + (2ζr)²]/√[(1 − r²)² + (2ζr)²].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika frekuensi operasi pompa berada tepat pada ωₙ dan ζ = 0,10, magnifikasi perpindahan akibat gaya harmonik adalah M = 1/(2ζ) = 5. Karena itu, menggeser frekuensi alami dari rentang operasi dapat lebih efektif daripada hanya menambah redaman.</p>
  <h4>Batas Cakupan</h4><p>Model satu derajat kebebasan tidak mewakili seluruh mode pompa, fondasi, pipa, dan sambungan.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain menjadi dasar penetapan notasi, parameter, dan model hitung pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memilih isolator hanya dari nilai redaman tanpa mengevaluasi transmissibilitas pada seluruh rentang frekuensi operasi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan dudukan kompresor reciprocating memerlukan satuan konsisten agar rasio redaman dan frekuensi tak berdimensi tidak tertukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan arti simbol dan satuan yang dipakai dalam evaluasi respons resonansi.</p>
  <h4>Poin bahasan</h4><p>['Massa m dinyatakan dalam kg, kekakuan k dalam N/m, dan koefisien redaman viskos c dalam N·s/m.', 'Frekuensi sudut ω dan ωₙ memakai rad/s, sedangkan r dan ζ tidak berdimensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ adalah perbandingan redaman aktual dengan redaman kritis, sedangkan faktor kualitas Q untuk sistem viskos ringan berhubungan dengan ζ melalui Q = 1/(2ζ).</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ = √(k/m), c_c = 2√(km), ζ = c/c_c, r = ω/ωₙ, dan Q = 1/(2ζ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 40 kg, k = 180000 N/m, dan c = 805 N·s/m, c_c = 2√(180000 × 40) = 5366,6 N·s/m. Maka ζ = 805/5366,6 ≈ 0,150 dan Q = 1/(2 × 0,150) ≈ 3,33.</p>
  <h4>Batas Cakupan</h4><p>Hubungan Q = 1/(2ζ) digunakan untuk model redaman viskos linear dan bukan definisi universal bagi redaman Coulomb.</p>
  <h4>Keterkaitan</h4><p>Notasi ini dipakai untuk memilih persamaan kerja yang sesuai dengan jenis eksitasi kompresor.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi dalam Hz dengan frekuensi sudut dalam rad/s tanpa konversi ω = 2πf.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Analisis rumah kipas ventilasi dengan gaya periodik perlu membedakan magnifikasi perpindahan dari transmissibilitas gerak dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih persamaan respons yang konsisten dengan sumber eksitasi dan keluaran yang sedang dinilai.</p>
  <h4>Poin bahasan</h4><p>['Untuk gaya harmonik pada massa, gunakan fungsi magnifikasi perpindahan.', 'Untuk gerak harmonik fondasi, gunakan transmissibilitas perpindahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Magnifikasi perpindahan adalah rasio amplitudo perpindahan respons terhadap perpindahan statik akibat amplitudo gaya harmonik yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gaya harmonik, M = 1/√[(1 − r²)² + (2ζr)²]. Untuk eksitasi dasar, Tₓ = √[1 + (2ζr)²]/√[(1 − r²)² + (2ζr)²].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rumah kipas yang menerima gaya harmonik dengan r = 1 dan ζ = 0,10, M = 1/√[(1 − 1²)² + (2 × 0,10 × 1)²] = 1/0,20 = 5.</p>
  <h4>Batas Cakupan</h4><p>Persamaan keadaan tunak tidak memprediksi secara langsung transien saat kipas melewati resonansi ketika mulai berputar.</p>
  <h4>Keterkaitan</h4><p>Setelah persamaan dipilih, prosedur hitung dapat diterapkan untuk memperoleh amplitudo respons.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan persamaan transmissibilitas gerak dasar untuk kasus gaya harmonik tanpa memeriksa definisi masukan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas menara pendingin, penghitungan bertahap membantu teknisi membandingkan respons pada putaran kerja dengan batas perpindahan yang diizinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan perhitungan respons harmonik dari data mekanis hingga amplitudo.</p>
  <h4>Poin bahasan</h4><p>['Tentukan m, k, c, dan amplitudo gaya F₀ dari data desain atau pengukuran.', 'Hitung ωₙ, c_c, ζ, dan rasio frekuensi r.', 'Hitung magnifikasi lalu kalikan dengan perpindahan statik F₀/k.']</p>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan statik ekuivalen adalah x_st = F₀/k, yaitu perpindahan yang akan terjadi jika gaya amplitudo F₀ bekerja secara perlahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>x = x_st M, dengan x_st = F₀/k dan M = 1/√[(1 − r²)² + (2ζr)²].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan m = 20 kg, k = 80000 N/m, c = 400 N·s/m, F₀ = 100 N, dan ω = 60 rad/s, diperoleh ωₙ = √(80000/20) ≈ 63,25 rad/s, c_c = 2√(80000 × 20) = 2529,8 N·s/m, ζ ≈ 0,158, dan r ≈ 0,949. x_st = 100/80000 = 0,00125 m. M ≈ 1/√[(1 − 0,949²)² + (2 × 0,158 × 0,949)²] ≈ 3,22, sehingga x ≈ 0,00403 m atau 4,03 mm.</p>
  <h4>Batas Cakupan</h4><p>Hasil ini mengasumsikan respons satu derajat kebebasan, gaya harmonik, dan parameter linear yang tetap.</p>
  <h4>Keterkaitan</h4><p>Nilai respons hasil hitung dapat dibandingkan dengan kurva standar dan kriteria batas desain.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ωₙ atau ζ terlalu dini sehingga hasil amplitudo dekat resonansi berubah secara berarti.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Uji getaran rangka mesin cetak dapat memakai kurva magnifikasi untuk memperkirakan rasio redaman dari lebar puncak resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva respons frekuensi dan mengaitkan lebar pita resonansi dengan rasio redaman.</p>
  <h4>Poin bahasan</h4><p>['Pastikan sumbu horizontal menyatakan r atau frekuensi dan sumbu vertikal menyatakan respons yang benar.', 'Metode setengah daya menggunakan dua frekuensi pada tingkat amplitudo tertentu di sekitar puncak.', 'Nilai dari grafik merupakan pendekatan dan perlu dikonfirmasi dengan data pengukuran.']</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita Δω adalah selisih frekuensi sudut di antara dua titik setengah daya yang mengapit puncak resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk redaman ringan, ζ ≈ Δω/(2ωₙ), dan Q ≈ ωₙ/Δω ≈ 1/(2ζ). Pada redaman ringan, magnifikasi puncak M_max ≈ Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka mesin cetak dengan fₙ = 30 Hz dan lebar pita Δf = 3 Hz, ζ ≈ Δf/(2fₙ) = 3/60 = 0,05. Maka Q ≈ 1/(2 × 0,05) = 10 dan M_max ≈ Q ≈ 10 sebagai pendekatan redaman ringan.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan lebar pita kurang akurat bila puncak tumpang tindih dengan mode lain atau redaman tidak ringan.</p>
  <h4>Keterkaitan</h4><p>Pembacaan kurva memberikan estimasi parameter yang dapat dimasukkan ke pemeriksaan batas aman.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai puncak aktual selalu tepat sama dengan Q, padahal hubungan tersebut merupakan pendekatan untuk redaman ringan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Rangka penyangga pipa proses harus memenuhi batas respons yang ditetapkan proyek pada rentang frekuensi operasi pompa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan respons terhitung dengan batas desain serta menyatakan margin yang tersedia.</p>
  <h4>Poin bahasan</h4><p>['Batas aman harus berasal dari persyaratan proyek, standar yang berlaku, atau batas kelelahan komponen.', 'Periksa perpindahan, percepatan, gaya pada dudukan, dan transmissibilitas sesuai mode kegagalan yang relevan.', 'Gunakan faktor keamanan terhadap nilai batas yang dinyatakan dengan satuan dan kondisi pembebanan yang sama.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan respons adalah rasio batas respons yang diizinkan terhadap respons hasil analisis, apabila keduanya positif dan merujuk pada besaran yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_s = x_izin/x_hitung. Untuk gerak dasar, Tₓ = √[1 + (2ζr)²]/√[(1 − r²)² + (2ζr)²].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengukuran gerak dasar pada rangka pipa memiliki r = 2 dan ζ = 0,10, Tₓ = √(1 + 0,4²)/√[(1 − 2²)² + 0,4²] = √1,16/√9,16 ≈ 0,356. Jika batas proyek untuk transmissibilitas adalah 0,50, margin rasio terhadap batas adalah 0,50/0,356 ≈ 1,40.</p>
  <h4>Batas Cakupan</h4><p>Nilai transmissibilitas di bawah satu tidak dengan sendirinya membuktikan keselamatan terhadap tegangan, kelelahan, atau kelonggaran sambungan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan batas ini menjadi masukan untuk mengidentifikasi mode gagal yang perlu dicegah.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan faktor keamanan respons sebagai pengganti pemeriksaan kekuatan dan umur lelah struktur.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>G. Pengaruh Redaman terhadap Amplitudo Resonansi dan Transmissibilitas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Rangka torsional penggerak konveyor dapat mengalami kerusakan sambungan bila frekuensi eksitasi berulang mendekati frekuensi alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jalur kerusakan yang dipicu resonansi dan transmissibilitas tinggi.</p>
  <h4>Poin bahasan</h4><p>['Amplitudo besar dapat mempercepat retak lelah pada las dan baut.', 'Gaya yang diteruskan ke struktur sekitar dapat memicu kelonggaran sambungan atau gangguan pada instrumen.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah bentuk kerusakan atau kehilangan fungsi yang muncul ketika respons dinamis melampaui kemampuan komponen atau sambungannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Magnifikasi respons gaya harmonik M = 1/√[(1 − r²)² + (2ζr)²]. Untuk sistem dengan redaman viskos ringan, Q = 1/(2ζ) memberi perkiraan tingkat respons dekat resonansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika frekuensi eksitasi penggerak konveyor tepat pada frekuensi alami dan ζ = 0,05, M = 1/(2 × 0,05) = 10. Respons sepuluh kali perpindahan statik tersebut menandakan perlunya pemeriksaan tegangan siklik dan sambungan, bukan hanya pemeriksaan amplitudo.</p>
  <h4>Batas Cakupan</h4><p>Model linear tidak memprediksi pertumbuhan retak, kontak longgar, atau perubahan kekakuan yang terjadi selama kerusakan.</p>
  <h4>Keterkaitan</h4><p>Pencegahan mode gagal menutup rangkaian desain dari prediksi respons hingga inspeksi dan pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penambahan redaman saja akan menghilangkan risiko ketika eksitasi tetap berada dekat frekuensi alami.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Redaman pada Sambungan Baut dan Lapisan Antarmuka Rakitan Mesin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas redaman pada sambungan baut dan lapisan antarmuka rakitan mesin secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Redaman pada Sambungan Baut dan Lapisan Antarmuka Rakitan Mesin: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Contoh ini memakai sambungan pelat dudukan motor dengan gesekan Coulomb pada bidang kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung redaman viskos ekuivalen dari energi yang hilang akibat gesekan pada satu siklus getaran.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan gaya normal efektif antarmuka N, koefisien gesek μ, frekuensi sudut ω, dan amplitudo perpindahan X.', 'Hitung gaya gesek dengan F = μN, lalu hitung energi hilang per siklus dengan ΔE = 4μNX.', 'Samakan ΔE dengan energi yang hilang oleh redaman viskos, πc_eqωX², untuk memperoleh c_eq.', 'Untuk m = 25 kg dan k = 1.600.000 N/m, hitung c_c = 2√(km) = 12.649,1 N·s/m.', 'Evaluasi rasio redaman dengan ζ = c_eq/c_c setelah memperoleh c_eq.']</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman viskos ekuivalen adalah nilai redaman linier yang menghasilkan energi hilang per siklus setara dengan mekanisme gesek yang dianalisis pada amplitudo dan frekuensi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_eq = 4μN/(πωX)', 'c_c = 2√(km)', 'ζ = c_eq/c_c']</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil μ = 0,20, N = 100 N, ω = 100 rad/s, dan X = 0,0002 m. Maka c_eq = 4(0,20)(100)/(π(100)(0,0002)) = 1.273,2 N·s/m. Dengan m = 25 kg dan k = 1.600.000 N/m, c_c = 12.649,1 N·s/m dan ζ = 1.273,2/12.649,1 = 0,1007.</p>
  <h4>Batas Cakupan</h4><p>Nilai c_eq bergantung pada amplitudo dan frekuensi yang dipilih sehingga tidak boleh dianggap sebagai konstanta material untuk seluruh kondisi operasi.</p>
  <h4>Keterkaitan</h4><p>Hasil perhitungan dapat dipakai sebagai masukan model respons motor, tetapi perlu dicocokkan dengan pengujian getaran pada dudukan terpasang.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan amplitudo puncak-ke-puncak sebagai X tanpa membaginya dua akan menggandakan penyebut yang semestinya dan menghasilkan c_eq terlalu kecil.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 3</p>
  </details>
  <details>
  <summary><h3>B. Redaman pada Sambungan Baut dan Lapisan Antarmuka Rakitan Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini membahas identifikasi redaman pada rangka pompa melalui kurva respons frekuensi di sekitar resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan frekuensi setengah daya pada grafik untuk memperkirakan rasio redaman rangkaian sambungan.</p>
  <h4>Poin bahasan</h4><p>['Temukan puncak amplitudo resonansi pada grafik respons frekuensi dan catat frekuensi alaminya.', 'Tarik tingkat amplitudo setengah daya, yaitu amplitudo puncak dibagi √2, lalu baca frekuensi potong bawah f₁ dan atas f₂.', 'Periksa bahwa rentang frekuensi tersebut sempit dibanding frekuensi alami sebelum menggunakan pendekatan bandwidth.', 'Gunakan tabel standar hanya jika definisi amplitudo, satuan frekuensi, dan kondisi batas pengujiannya sepadan dengan pengukuran rangka pompa.']</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita setengah daya Δf adalah selisih frekuensi antara dua titik di sekitar resonansi ketika respons amplitudo turun menjadi 1/√2 dari nilai puncaknya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Δf = f₂ − f₁', 'ζ ≈ Δf/(2f_n)']</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik rangka pompa menunjukkan f_n = 200 Hz, f₁ = 196 Hz, dan f₂ = 204 Hz. Jadi Δf = 204 − 196 = 8 Hz dan ζ ≈ 8/(2 × 200) = 0,020.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan bandwidth paling layak untuk redaman ringan dan satu puncak resonansi yang terpisah; puncak berdekatan atau respons nonlinier dapat menggeser hasil.</p>
  <h4>Keterkaitan</h4><p>Estimasi ζ dari grafik dapat dibandingkan dengan redaman ekuivalen hasil hitung untuk memeriksa apakah model sambungan mewakili perilaku rangka.</p>
  <h4>Kesalahan umum</h4><p>Membaca titik setengah daya sebagai setengah amplitudo, bukan amplitudo puncak dibagi √2, membuat lebar pita dan estimasi ζ keliru.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Redaman pada Sambungan Baut dan Lapisan Antarmuka Rakitan Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Penilaian berikut ditujukan untuk sambungan baut pada penyangga saluran udara yang menerima gaya geser berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah kapasitas gesek antarmuka cukup untuk menahan gaya geser desain tanpa mengandalkan redaman sebagai pengganti kekuatan sambungan.</p>
  <h4>Poin bahasan</h4><p>['Tentukan gaya normal efektif minimum yang masih tersedia setelah memperhitungkan toleransi prategang dan kehilangan prategang.', 'Hitung kapasitas gesek μN dan bandingkan dengan gaya geser desain yang relevan.', 'Tentukan faktor keamanan sebagai rasio kapasitas terhadap tuntutan, lalu bandingkan dengan persyaratan proyek atau standar desain yang berlaku.', 'Periksa terpisah tegangan baut, tekanan bidang kontak, dan kemungkinan slip; kelulusan satu pemeriksaan tidak membuktikan semua batas aman terpenuhi.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan geser adalah perbandingan kapasitas gesek antarmuka terhadap gaya geser desain pada kondisi yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_kapasitas = μN', 'FS = F_kapasitas/F_geser']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk μ = 0,20, N = 10.000 N, dan gaya geser desain 500 N, kapasitas gesek adalah 0,20 × 10.000 = 2.000 N dan FS = 2.000/500 = 4,0. Nilai ini hanya memenuhi batas bila kriteria proyek mensyaratkan FS tidak melebihi 4,0.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu nilai faktor keamanan yang berlaku universal; gunakan kombinasi beban, faktor material, dan kriteria penerimaan yang ditetapkan untuk aplikasi tersebut.</p>
  <h4>Keterkaitan</h4><p>Prategang yang cukup dapat menjaga kontak antarmuka, sementara kekakuan kontak dan slip mikro turut memengaruhi redaman rakitan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya normal awal tetap utuh sepanjang umur mesin dapat melebihkan kapasitas gesek ketika terjadi relaksasi, suhu tinggi, atau penurunan prategang.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Redaman pada Sambungan Baut dan Lapisan Antarmuka Rakitan Mesin: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Skenario ini meninjau sambungan penutup rumah gearbox yang mengalami getaran torsi dan siklus suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kerusakan sambungan yang dapat mengurangi keandalan sekaligus mengubah redaman antarmuka.</p>
  <h4>Poin bahasan</h4><p>['Pantau slip makro yang dapat mengikis permukaan kontak dan menimbulkan suara atau pergeseran posisi penutup.', 'Cegah kelelahan baut akibat beban berulang, terutama bila sambungan mengalami pemisahan lokal atau distribusi beban tidak merata.', 'Periksa relaksasi prategang akibat penurunan permukaan, suhu, dan perubahan kondisi pelumas.', 'Tinjau fretting, korosi, serta deformasi permukaan karena kerusakan tersebut dapat mengubah koefisien gesek dan kekakuan kontak.', 'Pastikan metode penguncian tidak menggantikan pemeriksaan prategang dan kondisi permukaan yang diperlukan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Fretting adalah kerusakan permukaan akibat gerak relatif kecil berulang pada bidang kontak yang dibebani.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔE = 4μNX', 'c_eq = ΔE/(πωX²)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada antarmuka gearbox dengan μ = 0,15, N = 2.000 N, dan X = 0,00005 m, energi gesek per siklus idealisasi Coulomb adalah ΔE = 4(0,15)(2.000)(0,00005) = 0,060 J. Jika permukaan aus mengubah μ, nilai ΔE dan redaman ekuivalen ikut berubah.</p>
  <h4>Batas Cakupan</h4><p>Model gesekan ideal tidak memprediksi laju pertumbuhan retak baut, keausan jangka panjang, atau perubahan kimia permukaan; evaluasi itu memerlukan metode material dan inspeksi yang sesuai.</p>
  <h4>Keterkaitan</h4><p>Perubahan prategang dan kondisi permukaan memengaruhi kapasitas slip serta karakteristik redaman, sehingga inspeksi berkala perlu mengamati keduanya.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan prategang tanpa memeriksa batas tegangan baut dan tekanan kontak dapat memindahkan risiko dari slip menuju kerusakan komponen.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Redaman pada Sambungan Baut dan Lapisan Antarmuka Rakitan Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan ini mempertimbangkan lapisan antarmuka viskoelastik untuk panel pelindung kompresor yang dibaut ke rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring komponen katalog berdasarkan kekakuan dinamis, faktor kehilangan, rentang suhu, dan batas beban pemasangan.</p>
  <h4>Poin bahasan</h4><p>['Pilih nilai kekakuan dinamis pada frekuensi dan suhu kerja, bukan hanya kekakuan statis yang tercantum pada halaman ringkasan.', 'Periksa faktor kehilangan η, rentang suhu, ketahanan lingkungan, ketebalan, dan kompatibilitas dengan permukaan panel.', 'Konversikan faktor kehilangan menjadi redaman struktural h untuk membandingkan kandidat pada kekakuan yang sama.', 'Pastikan data katalog menyebut kondisi pengujian dan metode pemasangan yang relevan dengan panel kompresor.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kehilangan η menyatakan perbandingan komponen imajiner terhadap komponen elastis pada kekakuan kompleks, sedangkan h adalah parameter redaman struktural dalam model linier.</p>
  <h4>Rumus &amp; prosedur</h4><p>['h = ηk', 'η = 2ζ']</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat katalog memiliki k = 2.000.000 N/m dan η = 0,04 pada kondisi operasi yang dituju. Maka h = 0,04 × 2.000.000 = 80.000 N/m; rasio redaman ekuivalennya adalah ζ = η/2 = 0,020.</p>
  <h4>Batas Cakupan</h4><p>Data katalog berlaku pada konfigurasi uji yang dinyatakan pabrikan; perubahan luas ikatan, tekanan baut, frekuensi, atau suhu dapat mengubah k dan η terpasang.</p>
  <h4>Keterkaitan</h4><p>Komponen terpilih harus dipadukan dengan rancangan baut agar lapisan tidak mengalami tekanan berlebih atau kehilangan kontak selama operasi.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai η dari katalog berbeda tanpa menyamakan frekuensi dan suhu pengujian dapat menghasilkan pemilihan yang tidak setara.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas peredam viskos cair dan peredam gesek pada dudukan mesin sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan kompresor refrigerasi, kegagalan peredam dapat muncul sebagai kebocoran fluida, kehilangan gaya redam, atau perpindahan mesin yang berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mode gagal yang dapat mengurangi kestabilan kompresor dan membahayakan sambungan pipa.</p>
  <h4>Poin bahasan</h4><p>['Kebocoran, perubahan viskositas akibat suhu, dan degradasi seal dapat menurunkan gaya peredam viskos.', 'Peredam gesek dapat mengalami keausan lapisan, perubahan gaya normal, dan stick-slip.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah keadaan ketika peredam tidak lagi memberikan gaya disipasi atau gerak relatif yang sesuai dengan kebutuhan desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'ζ = c/c_c', 'Q = 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompresor bermassa 25 kg dengan kekakuan dudukan 100000 N/m, c_c = 2√(25 × 100000) ≈ 3162,28 N·s/m. Jika koefisien redam aktual 300 N·s/m, ζ ≈ 0,0949 dan Q ≈ 5,27.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan linear ini tidak menangkap variasi redaman terhadap suhu, amplitudo, frekuensi, atau kondisi keausan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan mode gagal menjadi masukan bagi pemilihan komponen dan jadwal pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peredam tetap berfungsi hanya karena mesin masih dapat beroperasi dapat menunda deteksi kebocoran atau kelonggaran.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sentrifugal di lantai fasilitas, pemilihan peredam perlu mencocokkan kebutuhan koefisien redam dengan rentang kerja komponen katalog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria seleksi katalog yang terkait dengan massa, kekakuan, frekuensi, suhu, dan langkah kerja.</p>
  <h4>Poin bahasan</h4><p>['Bandingkan koefisien redam nominal dengan kebutuhan pada kondisi operasi, bukan hanya nilai pada suhu ruang.', 'Pastikan kapasitas beban, langkah maksimum, rentang suhu, arah pemasangan, serta kompatibilitas fluida.', 'Untuk unit gesek, periksa rentang gaya normal dan bahan pasangan gesek yang dinyatakan pabrikan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan komponen dari katalog adalah pencocokan karakteristik terukur pabrikan dengan kebutuhan dinamis dan batas lingkungan instalasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'c = 2ζ√(km)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bermassa efektif 40 kg memiliki kekakuan dudukan 160000 N/m. Untuk sasaran ζ = 0,15, kebutuhan redamnya c = 2 × 0,15 × √(40 × 160000) ≈ 758,95 N·s/m. Pilih komponen katalog yang memenuhi nilai tersebut pada rentang suhu dan langkah operasi pompa.</p>
  <h4>Batas Cakupan</h4><p>Nilai katalog perlu ditafsirkan sesuai metode uji dan kondisi pemasangan yang dinyatakan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Hasil seleksi perlu diuji silang dengan hitungan tangan dan data operasi aktual.</p>
  <h4>Kesalahan umum</h4><p>Memilih hanya berdasarkan kapasitas beban statis dapat menghasilkan peredam yang tidak sesuai untuk kebutuhan dinamis.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada kipas ventilasi atap, pengukuran frekuensi puncak sebelum dan sesudah pemasangan dapat dibandingkan dengan estimasi redaman dari lebar pita respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kewajaran estimasi redaman hasil hitungan terhadap data getaran terukur.</p>
  <h4>Poin bahasan</h4><p>['Gunakan frekuensi alami dan dua frekuensi sisi pada tingkat respons yang konsisten.', 'Bandingkan rasio redaman hasil lebar pita dengan nilai yang diasumsikan dalam model.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah pembandingan hasil model sederhana dengan pengukuran atau metode estimasi independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = (ω₂ − ω₁)/(2ωₙ)', 'Q = 1/(2ζ)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas dengan ωₙ = 30 rad/s dan batas pita ω₁ = 29 rad/s serta ω₂ = 31 rad/s, ζ = (31 − 29)/(2 × 30) = 0,0333. Maka Q ≈ 15 dan η ≈ 0,0667.</p>
  <h4>Batas Cakupan</h4><p>Estimasi lebar pita paling sesuai untuk respons yang dapat didekati oleh sistem linear dengan satu modus dominan.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan ini membantu menilai apakah asumsi redaman yang dipakai saat memilih komponen cukup representatif.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi dalam hertz dengan frekuensi sudut dalam rad/s tanpa konversi dapat menghasilkan estimasi keliru.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka mesin pres kecil, pemasangan bantalan gesek yang tidak sejajar dapat memicu kontak tidak merata dan respons stick-slip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi kesalahan perakitan yang membuat redaman aktual berbeda dari rancangan.</p>
  <h4>Poin bahasan</h4><p>['Jaga keselarasan bidang kontak serta kekencangan baut sesuai prosedur pabrikan.', 'Hindari kontaminasi minyak pada bidang gesek yang dirancang bekerja kering.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan pemasangan atau pemeliharaan yang mengubah karakteristik redaman atau jalur beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_eq = 4μN/(πωX)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bantalan gesek dengan μ = 0,2, gaya normal N = 1000 N, ω = 20 rad/s, dan amplitudo X = 0,005 m, c_eq = 4 × 0,2 × 1000/(π × 20 × 0,005) ≈ 2546,48 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Hubungan redaman ekuivalen tersebut berlaku sebagai pendekatan harmonik untuk amplitudo dan gaya gesek yang dianggap tetap.</p>
  <h4>Keterkaitan</h4><p>Kesalahan bengkel yang mengubah μ atau N juga mengubah redaman ekuivalen yang diperkirakan.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan pelumas pada permukaan gesek tanpa memeriksa spesifikasi dapat menurunkan gaya disipasi secara tidak terkendali.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada unit pendingin air di ruang utilitas, keputusan akhir perlu mempertimbangkan kebutuhan redaman, kebisingan, pemeliharaan, dan kestabilan dudukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pilihan desain yang dapat dipertanggungjawabkan berdasarkan perilaku dinamis dan kondisi layanan.</p>
  <h4>Poin bahasan</h4><p>['Gunakan peredam viskos saat respons yang diinginkan memerlukan gaya yang berubah mengikuti kecepatan relatif.', 'Pertimbangkan peredam gesek jika kebutuhan disipasi dan kemampuan inspeksi permukaan kontak mendukung pendekatan tersebut.', 'Dokumentasikan asumsi model, rentang suhu, amplitudo, dan kriteria penerimaan setelah pemasangan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi peredam setelah kebutuhan, batas teknis, dan konsekuensi pemeliharaan dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['η = 2ζ', 'h = ηk']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan dengan k = 500000 N/m dan sasaran η = 0,04, koefisien redam struktural ekuivalen h = 0,04 × 500000 = 20000 N·s/m. Nilai ini menjadi acuan perbandingan, bukan pengganti verifikasi komponen nyata.</p>
  <h4>Batas Cakupan</h4><p>Redaman ekuivalen tidak memastikan kesetaraan respons pada semua frekuensi, amplitudo, dan kondisi suhu.</p>
  <h4>Keterkaitan</h4><p>Keputusan akhir merangkum temuan mode gagal, hasil katalog, pemeriksaan hitungan, serta kondisi penerapan di bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan pilihan hanya dari satu angka redaman tanpa menilai umur pakai dan kemudahan inspeksi dapat mengabaikan risiko layanan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>F. Peredam Viskos Cair dan Peredam Gesek pada Dudukan Mesin Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja uji motor listrik, keseragaman notasi membantu teknisi, analis, dan pemasok membandingkan data dudukan tanpa salah tafsir satuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan simbol dan satuan yang konsisten untuk parameter redaman dan respons getaran.</p>
  <h4>Poin bahasan</h4><p>['Gunakan m untuk massa dalam kg dan k untuk kekakuan dalam N/m.', 'Gunakan c untuk koefisien redam viskos dalam N·s/m dan ζ untuk rasio redaman tanpa satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi adalah sistem simbol yang mengaitkan besaran mekanis dengan makna dan satuan yang tegas.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'ζ = c/c_c', 'Q = 1/(2ζ)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meja uji dengan m = 10 kg, k = 40000 N/m, dan c = 126,49 N·s/m, c_c = 2√(10 × 40000) ≈ 1264,91 N·s/m. Dengan demikian ζ ≈ 0,100, Q ≈ 5,00, dan η ≈ 0,200.</p>
  <h4>Batas Cakupan</h4><p>Rasio ζ, Q, dan η tidak memiliki satuan; koefisien redam c memiliki satuan N·s/m.</p>
  <h4>Keterkaitan</h4><p>Notasi konsisten mendukung penelusuran hitungan, pembacaan katalog, dan komunikasi spesifikasi desain.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simbol c untuk menyatakan kekakuan pada satu tabel dan koefisien redam pada tabel lain tanpa definisi dapat menyebabkan salah hitung.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas energi yang dilesapkan per siklus oleh ketiga jenis redaman secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan mesin bubut, teknisi perlu membedakan kehilangan energi akibat oli, gesekan kering, dan deformasi internal material sebelum menafsirkan pemanasan atau amplitudo getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kekeliruan praktis yang membuat estimasi energi hilang per siklus menyimpang dari perilaku mesin sebenarnya.</p>
  <h4>Poin bahasan</h4><p>['Redaman viskos bergantung pada kecepatan, sehingga energi hilang tidak dihitung hanya dari gaya redam maksimum.', 'Redaman Coulomb memiliki gaya gesek yang kira-kira konstan selama gerak, tetapi arah gayanya berbalik saat kecepatan berubah tanda.', 'Redaman struktural berkaitan dengan histeresis material dan lazim dinyatakan memakai faktor kehilangan η.', 'Gesekan bantalan, kelonggaran sambungan, dan pelumas dapat hadir bersamaan; satu model redaman tidak selalu mewakili semuanya.']</p>
  <h4>Definisi &amp; notasi</h4><p>Energi yang dilesapkan per siklus adalah kerja bersih yang diubah menjadi panas atau proses disipatif lain selama satu periode getaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Viskos: ΔE_v = πcωX²', 'Coulomb: ΔE_C = 4F_cX', 'Struktural: ΔE_s = πηkX²']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan yang bergetar dengan ω = 20 rad/s dan X = 0,002 m, redaman viskos c = 120 N·s/m menghasilkan ΔE_v = π × 120 × 20 × 0,002² = 0,0302 J per siklus. Kesalahan umum adalah memakai ΔE_v = cωX² tanpa faktor π, yang memberi hasil terlalu kecil.</p>
  <h4>Batas Cakupan</h4><p>Rumus tersebut mengasumsikan gerak harmonik dengan amplitudo X yang tetap selama satu siklus dan parameter redaman yang tidak berubah terhadap amplitudo atau suhu.</p>
  <h4>Keterkaitan</h4><p>Pembedaan mekanisme ini menjadi dasar pemilihan persamaan kerja pada subbab D dan pemeriksaan hitungan pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien redaman viskos, gaya gesek Coulomb, dan faktor kehilangan struktural sebagai parameter yang dapat saling dipertukarkan tanpa konversi.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada rancangan isolator pompa sentrifugal, keputusan akhir harus mempertimbangkan energi yang masuk ke penyangga, panas yang dapat dibuang, dan kestabilan respons pada rentang putaran operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan cara memilih model redaman yang paling sesuai untuk keputusan desain dan menjelaskan dasar teknisnya.</p>
  <h4>Poin bahasan</h4><p>['Pilih model viskos bila elemen fluida atau peredam memberikan gaya yang sebanding dengan kecepatan.', 'Pilih model Coulomb bila disipasi utama berasal dari kontak geser dengan gaya gesek kering yang relatif konstan.', 'Gunakan model struktural untuk histeresis material atau sambungan yang kehilangan energi sebanding dengan energi regangan.', 'Jika beberapa mekanisme penting hadir, hitung kontribusi masing-masing dan nilai totalnya dengan tetap memeriksa interaksi mekanis.']</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain redaman adalah pemilihan mekanisme dan parameter model yang paling mewakili disipasi energi pada kondisi kerja yang ditentukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔE_total ≈ ΔE_v + ΔE_C + ΔE_s, bila kontribusi mekanisme dapat dipisahkan', 'c_eq = ηk/ω untuk menyetarakan redaman struktural dengan model viskos pada frekuensi tertentu', 'c_eq = 4F_c/(πωX) untuk menyetarakan redaman Coulomb pada amplitudo dan frekuensi tertentu']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk penyangga pompa dengan k = 8,0 × 10⁵ N/m, η = 0,025, ω = 100 rad/s, dan X = 0,001 m, estimasi kehilangan struktural adalah ΔE_s = π × 0,025 × 8,0 × 10⁵ × 0,001² = 0,0628 J per siklus. Nilai ini mendukung pemakaian model struktural bila deformasi elastis penyangga menjadi mekanisme dominan.</p>
  <h4>Batas Cakupan</h4><p>Penyetaraan ke c_eq hanya berlaku pada frekuensi dan amplitudo yang digunakan untuk menghitungnya; nilai tersebut bukan konstanta universal bahan atau sistem.</p>
  <h4>Keterkaitan</h4><p>Keputusan model harus menggunakan notasi yang konsisten sebagaimana dirangkum pada subbab C dan asumsi persamaan pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan peredam hanya dari satu nilai kehilangan energi tanpa memeriksa rentang frekuensi, amplitudo, temperatur, dan kapasitas pembuangan panas.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Dalam dokumentasi analisis getaran rangka konveyor, notasi harus membedakan gaya gesek pada sambungan dari koefisien redam dan kekakuan struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan acuan simbol dan satuan agar perhitungan energi disipasi dapat ditelusuri serta diperiksa.</p>
  <h4>Poin bahasan</h4><p>['ΔE menyatakan energi yang hilang selama satu siklus, dengan satuan joule (J).', 'c adalah koefisien redaman viskos dalam N·s/m, sedangkan F_c adalah besar gaya gesek Coulomb dalam newton (N).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi teknik adalah lambang yang ditetapkan secara konsisten untuk besaran fisik beserta satuannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔE_v = πcωX²', 'ΔE_C = 4F_cX', 'ΔE_s = πηkX²', 'ω = 2πf']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rangka konveyor dengan k = 1,5 × 10⁶ N/m, η = 0,02, dan X = 0,0005 m, ΔE_s = π × 0,02 × 1,5 × 10⁶ × 0,0005² = 0,0236 J. Satuan hasil konsisten karena (N/m) × m² setara dengan N·m atau J.</p>
  <h4>Batas Cakupan</h4><p>Satuan radian secara dimensional tidak berdimensi, tetapi rad/s tetap dicantumkan agar frekuensi sudut tidak tertukar dengan frekuensi dalam Hz.</p>
  <h4>Keterkaitan</h4><p>Notasi ini dipakai dalam seluruh persamaan kerja dan prosedur hitung pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4><p>Mencampur frekuensi f dalam Hz dengan frekuensi sudut ω dalam rad/s tanpa konversi ω = 2πf.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada analisis getaran rangka kipas ventilasi, persamaan energi dipilih dengan menyatakan bentuk gerak dan mekanisme disipasi yang diasumsikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan asal persamaan energi per siklus dan kondisi penggunaannya.</p>
  <h4>Poin bahasan</h4><p>['Kerja disipatif dihitung dari integral gaya redam terhadap perpindahan sepanjang lintasan satu siklus.', 'Untuk redaman viskos, gaya redam berbanding lurus dengan kecepatan dan berlawanan arah terhadap kecepatan.', 'Untuk Coulomb, besar gaya gesek dianggap tetap selama kontak bergeser, sehingga kerja satu siklus terkait dengan total jarak geser.', 'Untuk redaman struktural, luas loop histeresis gaya-simpangan menyatakan energi yang hilang per siklus.']</p>
  <h4>Definisi &amp; notasi</h4><p>Kerja disipatif adalah integral lintasan gaya redam terhadap perpindahan; dalam siklus stabil, besarnya sama dengan energi yang dilesapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔE = ∮ F_d dx, dengan tanda kerja mengikuti konvensi gaya dan arah lintasan', 'ΔE_v = πcωX² untuk x = X cos(ωt) dan c konstan', 'ΔE_C = 4F_cX untuk gerak bolak-balik simetris dengan gesekan Coulomb', 'ΔE_s = πηkX² untuk histeresis struktural linear dengan faktor kehilangan η']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kipas dengan kekakuan ekuivalen k = 2,0 × 10⁵ N/m, faktor kehilangan η = 0,03, dan amplitudo X = 0,002 m, luas loop histeresis yang diperkirakan adalah ΔE_s = π × 0,03 × 2,0 × 10⁵ × 0,002² = 0,0754 J per siklus.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ringkas menganggap respons harmonik, parameter tetap selama siklus, kontak gesek tanpa pemisahan untuk model Coulomb, dan redaman struktural yang dapat diwakili faktor kehilangan η.</p>
  <h4>Keterkaitan</h4><p>Asumsi persamaan ini menjadi pemeriksaan awal sebelum menjalankan urutan hitung pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Coulomb untuk kontak yang mengalami pemisahan atau memakai faktor kehilangan konstan pada rentang frekuensi yang belum tervalidasi.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Untuk meja uji motor listrik, prosedur hitung yang berurutan membantu teknisi memeriksa kontribusi peredam fluida, gesekan kaki, dan deformasi bantalan elastomer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun langkah praktis untuk menghitung energi hilang per siklus tanpa mencampur parameter dari model yang berbeda.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan mekanisme redaman yang akan dihitung dan pastikan satuan seluruh masukan konsisten.', 'Ukur atau tentukan amplitudo simpangan X serta frekuensi sudut ω pada kondisi operasi yang ditinjau.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan penetapan data, pemilihan model, substitusi, dan pemeriksaan satuan untuk memperoleh ΔE.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ΔE_v = πcωX²', 'ΔE_C = 4F_cX', 'ΔE_s = πηkX²']</p>
  <h4>Contoh &amp; latihan</h4><p>Meja uji memiliki c = 40 N·s/m, ω = 50 rad/s, X = 0,001 m, gaya gesek F_c = 3 N, η = 0,02, dan k = 1,0 × 10⁵ N/m. Hasilnya ΔE_v = π × 40 × 50 × 0,001² = 0,00628 J, ΔE_C = 4 × 3 × 0,001 = 0,0120 J, dan ΔE_s = π × 0,02 × 1,0 × 10⁵ × 0,001² = 0,00628 J. Jumlah estimasi kontribusi adalah 0,0246 J per siklus.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan contoh merupakan pendekatan ketika ketiga mekanisme bekerja dalam siklus yang sama dan tidak mengubah amplitudo atau kondisi kontak secara berarti.</p>
  <h4>Keterkaitan</h4><p>Setelah memperoleh nilai ΔE, hasil dapat dibandingkan dengan data pengujian atau kurva acuan pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengkuadratkan gaya atau amplitudo dengan pangkat yang keliru; hanya X yang berpangkat dua pada persamaan viskos dan struktural.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>F. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada uji modal balok penyangga instrumen, grafik respons frekuensi dapat digunakan untuk memperkirakan redaman ringan di sekitar resonansi, lalu menghubungkannya dengan kehilangan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan cara membaca kurva atau tabel standar agar nilai redaman dan kehilangan energi tidak ditafsirkan di luar konteksnya.</p>
  <h4>Poin bahasan</h4><p>['Metode setengah daya memakai dua frekuensi di sekitar puncak resonansi yang responsnya turun ke 1/√2 dari amplitudo puncak.', 'Untuk redaman ringan, rasio redaman dapat diperkirakan dari lebar pita relatif terhadap frekuensi alami.', 'Faktor kehilangan struktural pada pendekatan redaman ringan berhubungan dengan rasio redaman melalui η ≈ 2ζ.', 'Kurva pabrikan harus dibaca pada temperatur, frekuensi, amplitudo, dan kondisi pemasangan yang sesuai.']</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita setengah daya adalah selisih frekuensi sudut antara dua titik respons setengah daya di sekitar resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ ≈ (ω₂ − ω₁)/(2ωₙ)', 'η ≈ 2ζ', 'Q ≈ 1/(2ζ)', 'ΔE_s = πηkX²']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ωₙ = 100 rad/s dan titik setengah daya terukur pada ω₁ = 98 rad/s serta ω₂ = 102 rad/s, maka ζ ≈ (102 − 98)/(2 × 100) = 0,02. Dengan demikian η ≈ 0,04 dan Q ≈ 1/(2 × 0,02) = 25. Untuk k = 2,0 × 10⁵ N/m dan X = 0,001 m, ΔE_s ≈ π × 0,04 × 2,0 × 10⁵ × 0,001² = 0,0251 J per siklus.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan setengah daya dan hubungan η ≈ 2ζ sesuai untuk redaman ringan serta mode yang cukup terpisah; respons multimoda dapat mengaburkan titik ukur.</p>
  <h4>Keterkaitan</h4><p>Nilai dari grafik perlu diuji terhadap kriteria energi dan margin desain sebagaimana dibahas pada subbab G.</p>
  <h4>Kesalahan umum</h4><p>Mengambil lebar pita dalam Hz tetapi memasukkannya sebagai rad/s tanpa mengubah ω = 2πf.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>G. Energi yang Dilesapkan per Siklus oleh Ketiga Jenis Redaman: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada struktur dudukan tangki beragitator, batas aman perlu menilai kemampuan material dan sambungan menahan siklus disipasi berulang tanpa kenaikan temperatur atau kerusakan lelah yang melampaui batas desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemeriksaan penerimaan berbasis energi dan menjelaskan penggunaan faktor keamanan secara transparan.</p>
  <h4>Poin bahasan</h4><p>['Bandingkan energi disipasi aktual per siklus dengan kapasitas energi yang diizinkan dari data uji atau spesifikasi komponen.', 'Periksa pula laju panas rata-rata karena energi kecil per siklus dapat menjadi beban termal besar pada frekuensi tinggi.', 'Gunakan faktor keamanan terhadap ketidakpastian pengukuran, variasi material, dan perubahan kondisi operasi.', 'Kriteria energi tidak menggantikan pemeriksaan tegangan, temperatur, kelelahan, dan integritas sambungan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan energi adalah rasio kapasitas disipasi yang diizinkan terhadap estimasi energi kerja per siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>['n_E = ΔE_izin/ΔE_kerja', 'P_d = fΔE', 'Kriteria penerimaan: n_E ≥ n_min']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan tangki, estimasi energi kerja adalah ΔE_kerja = 0,080 J per siklus dan kapasitas yang diizinkan berdasarkan data kualifikasi adalah ΔE_izin = 0,240 J per siklus. Faktor keamanan energi n_E = 0,240/0,080 = 3,0. Bila frekuensi operasi f = 25 Hz, daya disipasi rata-rata adalah P_d = 25 × 0,080 = 2,0 W.</p>
  <h4>Batas Cakupan</h4><p>Nilai kapasitas yang diizinkan harus berasal dari spesifikasi, pengujian, atau standar yang berlaku; angka contoh tidak menetapkan batas universal.</p>
  <h4>Keterkaitan</h4><p>Kriteria ini menutup rangkaian analisis dari pemilihan model, perhitungan, hingga interpretasi data grafik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap faktor keamanan energi yang memadai otomatis menjamin umur lelah atau keselamatan termal tanpa pemeriksaan tambahan.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan Menyamakan Semua Redaman sebagai Viskos dalam Pemodelan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan menyamakan semua redaman sebagai viskos dalam pemodelan secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Kesalahan Menyamakan Semua Redaman sebagai Viskos dalam Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada model dudukan pompa sentrifugal, persamaan redaman viskos hanya layak jika gaya redam sebanding dengan kecepatan dan berlawanan arahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas penggunaan model viskos sebelum parameter redaman dimasukkan ke persamaan gerak.</p>
  <h4>Poin bahasan</h4><p>['Redaman viskos ideal dinyatakan sebagai gaya yang bergantung pada kecepatan sesaat.', 'Redaman Coulomb bergantung pada besar gaya gesek dan berganti arah saat arah gerak berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien redaman viskos c menghubungkan gaya redam F_d dengan kecepatan ẋ melalui F_d = c ẋ, dengan arah gaya berlawanan terhadap gerak.</p>
  <h4>Rumus &amp; prosedur</h4><p>['m ẍ + c ẋ + kx = F(t)', 'ω_n = √(k/m)', 'c_c = 2√(km)', 'ζ = c/c_c', 'Q = 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dudukan pompa dengan m = 20 kg dan k = 80 000 N/m, c_c = 2√(20 × 80 000) = 2 529,82 N·s/m. Jika c = 380 N·s/m, maka ζ = 380/2 529,82 ≈ 0,1502 dan Q = 1/(2 × 0,1502) ≈ 3,33. Nilai ini berlaku sebagai model viskos hanya jika respons dudukan mendekati gaya redam yang sebanding dengan kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Model tersebut tidak otomatis mewakili gesekan kering, redaman bergantung amplitudo, atau rugi material yang berubah terhadap frekuensi.</p>
  <h4>Keterkaitan</h4><p>Pemilihan persamaan ini menjadi dasar pemeriksaan parameter dan prosedur hitung pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai c hasil pencocokan satu kondisi operasi sebagai konstanta universal dapat menghasilkan prediksi respons yang keliru pada kondisi lain.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Menyamakan Semua Redaman sebagai Viskos dalam Pemodelan: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Konveyor dengan kontak gesek kering pada sepatu penuntun memerlukan pemeriksaan kesetaraan sebelum gaya Coulomb diganti dengan redaman viskos ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan hitung yang menyatakan secara eksplisit amplitudo dan frekuensi yang mendasari nilai redaman ekuivalen.</p>
  <h4>Poin bahasan</h4><p>['Identifikasi sumber redaman dan tentukan apakah gaya dominan bersifat viskos, Coulomb, atau struktural.', 'Untuk pendekatan Coulomb, gunakan amplitudo gerak dan frekuensi operasi yang sedang dianalisis.', 'Hitung koefisien ekuivalen, lalu tandai bahwa nilainya tidak tetap jika amplitudo atau frekuensi berubah.', 'Bandingkan hasil pendekatan dengan data uji pada rentang kerja yang relevan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien viskos ekuivalen c_eq adalah nilai yang menyamakan energi yang hilang per siklus pada gerak harmonik tertentu, bukan bukti bahwa mekanisme fisiknya viskos.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_eq = 4μN/(πωX)', 'E_Coulomb = 4μNX', 'E_viskos = πc_eqωX²']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sepatu penuntun konveyor, ambil μ = 0,20, N = 500 N, ω = 10 rad/s, dan X = 0,010 m. Maka c_eq = 4 × 0,20 × 500/(π × 10 × 0,010) = 1 273,24 N·s/m. Nilai ini hanya ekuivalen untuk amplitudo dan frekuensi yang dipakai dalam hitungan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Persamaan kesetaraan energi mengandaikan gerak harmonik dan gaya Coulomb yang konstan selama siklus; kondisi menempel, pelepasan kontak, atau perubahan koefisien gesek memerlukan model yang lebih rinci.</p>
  <h4>Keterkaitan</h4><p>Hasil hitung ekuivalen dapat disajikan sebagai titik operasi pada tabel atau grafik, tetapi tidak boleh dibaca sebagai sifat material yang tetap.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan c_eq tersebut ke simulasi dengan amplitudo yang sangat berbeda tanpa menghitung ulang dapat menyimpangkan prediksi energi terdisipasi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Menyamakan Semua Redaman sebagai Viskos dalam Pemodelan: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pengujian panel komposit pada meja getar dapat menghasilkan kurva resonansi yang digunakan untuk memperkirakan redaman modal struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca lebar pita resonansi dan menghubungkannya dengan faktor redaman tanpa menyamakan faktor rugi material dengan koefisien viskos fisik.</p>
  <h4>Poin bahasan</h4><p>['Tentukan frekuensi alami ω_n dari kurva respons atau data modal.', 'Baca frekuensi batas ω_1 dan ω_2 pada tingkat respons setengah daya sesuai konvensi pengujian.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor rugi struktural η menyatakan perbandingan energi yang hilang terhadap energi tersimpan menurut konvensi yang digunakan; untuk redaman ringan, η ≈ 2ζ.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = (ω_2 - ω_1)/(2ω_n)', 'η = 2ζ', 'Q = 1/(2ζ)', 'M_max ≈ Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva panel menunjukkan ω_n = 100 rad/s, ω_1 = 98 rad/s, dan ω_2 = 102 rad/s. Maka ζ = (102 - 98)/(2 × 100) = 0,020, η = 2 × 0,020 = 0,040, dan Q = 1/(2 × 0,020) = 25. Untuk pendekatan satu derajat kebebasan dengan redaman ringan, M_max ≈ Q ≈ 25.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan lebar pita mengasumsikan puncak modal cukup terpisah dan redaman ringan; tumpang tindih antarmode atau respons nonlinier dapat membuat pembacaan grafik tidak mewakili satu mode.</p>
  <h4>Keterkaitan</h4><p>Pembacaan grafik memberi parameter untuk dibandingkan dengan model viskos, sementara subbab batas aman membahas margin ketika parameter tersebut memiliki ketidakpastian.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan η sebagai c tanpa konversi yang sesuai terhadap frekuensi dan kekakuan akan mencampurkan besaran yang berbeda.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Menyamakan Semua Redaman sebagai Viskos dalam Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Rangka penyangga mesin uji dengan kekakuan terukur perlu dinilai menggunakan batas bawah redaman ketika data menunjukkan variasi antarperakitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemeriksaan konservatif agar ketidakpastian redaman tidak membuat respons resonansi diperkirakan terlalu rendah.</p>
  <h4>Poin bahasan</h4><p>['Tentukan rentang parameter redaman dari pengukuran, bukan hanya dari satu sampel.', 'Gunakan nilai redaman yang lebih rendah untuk pemeriksaan respons resonansi konservatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan redaman dalam contoh ini adalah pembagi nilai hasil ukur untuk memperoleh nilai desain konservatif; faktor tersebut bukan konstanta universal untuk semua struktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_desain = c_ukur/F_s', 'c_c = 2√(km)', 'ζ_desain = c_desain/c_c', 'Q = 1/(2ζ_desain)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rangka dengan m = 1 000 kg dan k = 4 000 000 N/m, c_c = 2√(1 000 × 4 000 000) ≈ 126 491,11 N·s/m. Jika c_ukur = 20 000 N·s/m dan faktor keamanan yang dipilih F_s = 1,25, maka c_desain = 20 000/1,25 = 16 000 N·s/m, ζ_desain = 16 000/126 491,11 ≈ 0,1265, dan Q ≈ 1/(2 × 0,1265) ≈ 3,95.</p>
  <h4>Batas Cakupan</h4><p>Nilai faktor keamanan 1,25 pada contoh merupakan asumsi rancangan yang harus dibenarkan dari variasi data, konsekuensi kegagalan, dan ketentuan proyek.</p>
  <h4>Keterkaitan</h4><p>Kriteria konservatif ini melengkapi pembacaan parameter dari pengujian dan membantu mengenali kondisi yang dapat memicu kegagalan model.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan redaman rata-rata tanpa memeriksa nilai rendah dapat mengabaikan kemungkinan amplifikasi resonansi yang lebih besar.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Menyamakan Semua Redaman sebagai Viskos dalam Pemodelan: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Bantalan geser meja pemposisi dapat mengalami lengket-lepas ketika gaya gesek kering dimodelkan sebagai redaman viskos biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali keluaran model yang tidak masuk akal secara fisik dan mencegah keputusan desain berdasarkan prediksi yang menyesatkan.</p>
  <h4>Poin bahasan</h4><p>['Periksa apakah model memprediksi gaya redam nol saat kecepatan nol, padahal gaya gesek statis masih dapat menahan gerak.', 'Cari indikasi gerak lengket-lepas, loncatan amplitudo, atau respons yang bergantung pada arah lintasan.', 'Bandingkan prediksi linear dengan pengujian pada beberapa amplitudo dan tingkat eksitasi.', 'Gunakan model gesekan atau model redaman nonlinier bila observasi menunjukkan perilaku yang tidak dapat dijelaskan oleh c konstan.']</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal pemodelan adalah keadaan ketika penyederhanaan redaman menghasilkan prediksi yang tidak mewakili respons fisik pada kondisi operasi yang dinilai.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_viskos = c ẋ', 'F_Coulomb = μN sgn(ẋ)', 'F_statis ≤ μ_sN']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada meja pemposisi yang berhenti sesaat sebelum bergerak kembali, model F_viskos = c ẋ memberikan gaya redam nol tepat ketika ẋ = 0. Namun gaya gesek statis dapat tetap bernilai hingga μ_sN. Karena itu, model viskos saja dapat melewatkan ambang gaya untuk mulai bergerak dan gagal memprediksi perilaku lengket-lepas.</p>
  <h4>Batas Cakupan</h4><p>F_Coulomb ideal mengabaikan transisi gesekan pada kecepatan rendah, sedangkan gesekan statis memerlukan perlakuan khusus saat kontak tidak bergerak.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan mode gagal menutup rangkaian pemodelan dengan menguji apakah persamaan, parameter hasil hitung, dan batas desain tetap sesuai dengan fenomena yang diamati.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua respons yang meluruh sebagai bukti redaman viskos dapat menyembunyikan gesekan kering, histeresis, atau redaman struktural yang bergantung kondisi.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan redaman dengan kurva stribeck gesekan buku 73 sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada meja geser mesin frais, gaya gesek berubah ketika kecepatan melintasi wilayah batas, campuran, dan hidrodinamik pada kurva Stribeck; nilai redaman yang aman perlu diperiksa pada rentang operasi, bukan hanya satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan batas redaman dan margin operasi agar meja tidak mengalami respons berlebih saat melintasi kecepatan transisi.</p>
  <h4>Poin bahasan</h4><p>['Tentukan rentang kecepatan geser, beban normal, temperatur, dan pelumasan yang benar-benar dialami meja.', 'Periksa apakah kemiringan gaya gesek terhadap kecepatan menjadi negatif pada rentang tersebut karena kondisi itu dapat mengurangi redaman efektif.', 'Gunakan faktor keamanan terhadap batas respons yang ditentukan dari kebutuhan presisi dan keselamatan mesin.']</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman efektif adalah gabungan redaman mekanis dan kontribusi gesekan yang dilinearkan di sekitar kecepatan operasi. Pada daerah kurva Stribeck dengan kemiringan negatif, kontribusi gesekan dapat bertindak sebagai redaman negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'ζ = c/c_c', 'FS = batas respons yang diizinkan / respons hasil analisis']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk meja dengan m = 20 kg dan k = 80.000 N/m, c_c = 2√(20 × 80.000) = 2.529,82 N·s/m. Jika redaman efektif terukur c = 506 N·s/m, maka ζ = 506/2.529,82 ≈ 0,200. Nilai tersebut menjadi titik pemeriksaan, bukan jaminan aman sebelum pengaruh kemiringan kurva Stribeck dan batas respons diverifikasi.</p>
  <h4>Batas Cakupan</h4><p>Model linier berlaku sebagai pendekatan lokal di sekitar kondisi operasi; perubahan pelumas, temperatur, beban, dan keausan dapat menggeser kurva Stribeck.</p>
  <h4>Keterkaitan</h4><p>Hasil penetapan batas menjadi masukan untuk pemeriksaan mode gagal, pemilihan elemen redaman, dan keputusan akhir desain.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koefisien gesek konstan pada seluruh kecepatan dapat menghasilkan estimasi redaman yang terlalu optimistis.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada kopling cakram berpelumas, penurunan gaya gesek saat kecepatan relatif meningkat dapat memicu stick-slip, bunyi, dan osilasi torsional jika kemiringan karakteristik gesek mengalahkan redaman sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mode gagal yang berkaitan dengan perubahan gesekan agar rancangan kopling tidak kehilangan kestabilan saat transisi operasi.</p>
  <h4>Poin bahasan</h4><p>['Evaluasi stick-slip saat kopling bergerak perlahan dan berulang kali melewati kondisi hampir diam.', 'Periksa potensi getaran torsional pada kecepatan yang bertepatan dengan frekuensi alami poros.</p>
  <h4>Definisi &amp; notasi</h4><p>Stick-slip adalah gerak tersendat yang timbul ketika fase melekat berganti dengan fase meluncur, sering kali diperkuat oleh penurunan gaya gesek terhadap kecepatan pada rentang tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>['F_f = μ(v)N', 'c_g = dF_f/dv', 'c_efektif = c_mekanis + c_g']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengujian kopling, gaya gesek turun dari 120 N menjadi 100 N ketika kecepatan relatif naik dari 0,10 m/s menjadi 0,30 m/s. Kemiringan pendekatannya adalah c_g = (100 − 120)/(0,30 − 0,10) = −100 N·s/m. Jika redaman mekanis lokal 140 N·s/m, maka c_efektif = 140 − 100 = 40 N·s/m, sehingga margin terhadap redaman negatif tinggal 40 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Kemiringan yang dihitung dari dua titik hanya pendekatan; pengujian lebih rapat diperlukan di sekitar kecepatan transisi dan kondisi temperatur kritis.</p>
  <h4>Keterkaitan</h4><p>Identifikasi mode gagal menentukan kebutuhan pengujian katalog, inspeksi permukaan, dan verifikasi redaman pada prototipe.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunyi atau getaran sesaat ketika kopling melewati kecepatan rendah dapat membuat gejala awal stick-slip luput dari evaluasi.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Untuk bantalan luncur pada meja putar inspeksi, data katalog harus dicocokkan dengan beban, kecepatan, jenis pelumas, dan kondisi permukaan yang membentuk kurva Stribeck aktual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih bantalan dan pelumas berdasarkan kondisi kerja nyata serta memastikan data katalog cukup untuk menilai perilaku gesek.</p>
  <h4>Poin bahasan</h4><p>['Cocokkan batas beban dan kecepatan komponen dengan kondisi kontinu maupun transien.', 'Pastikan jenis pelumas dan rentang temperatur pada katalog sesuai dengan lingkungan mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan berbasis katalog adalah proses mencocokkan spesifikasi komponen yang terdokumentasi dengan kebutuhan sistem, sambil mencatat asumsi yang belum dikonfirmasi oleh data pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_eq = 4μN/(πωX)', 'ζ = c_eq/(2√(km))']</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai pendekatan ekuivalen Coulomb, untuk μ = 0,08, N = 500 N, ω = 20 rad/s, dan amplitudo X = 0,002 m, diperoleh c_eq = 4 × 0,08 × 500/(π × 20 × 0,002) = 1273,24 N·s/m. Nilai ini dapat dibandingkan dengan kebutuhan sistem, tetapi bukan pengganti data gesek bergantung kecepatan dari pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Rumus ekuivalen mengasumsikan gaya Coulomb dan gerak harmonik; ia tidak menggambarkan seluruh bentuk kurva Stribeck.</p>
  <h4>Keterkaitan</h4><p>Data katalog yang tervalidasi menjadi dasar pemeriksaan silang hitungan tangan dan konfirmasi melalui uji komponen.</p>
  <h4>Kesalahan umum</h4><p>Memilih komponen hanya dari kapasitas beban nominal tanpa memeriksa jenis pelumas dan rentang kecepatan dapat menyebabkan karakteristik gesek berbeda dari asumsi desain.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka sensor optik, penurunan amplitudo setelah eksitasi dapat dibandingkan dengan prediksi hitungan tangan untuk mendeteksi apakah gesekan pemandu mengubah redaman terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji konsistensi perhitungan redaman dengan data osilasi bebas dan memastikan asumsi gesekan tidak bertentangan dengan hasil pengukuran.</p>
  <h4>Poin bahasan</h4><p>['Catat amplitudo puncak berurutan pada kondisi beban dan pelumasan yang sama.', 'Hitung redaman dari decrement logaritmik untuk respons yang mendekati linier.</p>
  <h4>Definisi &amp; notasi</h4><p>Decrement logaritmik adalah logaritma natural rasio amplitudo puncak yang terpisah satu siklus dan digunakan untuk memperkirakan rasio redaman pada sistem underdamped.</p>
  <h4>Rumus &amp; prosedur</h4><p>['δ = ln(x₁/x₂)', 'ζ = δ/√(4π² + δ²)', 'ω_n = √(k/m)']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika amplitudo dua puncak berurutan adalah x₁ = 10 mm dan x₂ = 7 mm, maka δ = ln(10/7) ≈ 0,3567. Rasio redamannya ζ = 0,3567/√(4π² + 0,3567²) ≈ 0,0567. Nilai ini dapat dibandingkan dengan estimasi hitungan tangan pada rangka yang sama.</p>
  <h4>Batas Cakupan</h4><p>Metode decrement logaritmik mengandaikan redaman linier dan parameter yang relatif tetap; gesekan Stribeck dapat membuat peluruhan amplitudo tidak seragam antarsiklus.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan silang ini melengkapi evaluasi batas aman dan membantu menilai apakah model komponen yang dipilih mewakili rangka aktual.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rasio dari puncak yang tidak berurutan atau dari data yang telah terpengaruh gangguan sensor akan menghasilkan estimasi redaman yang menyesatkan.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada rel pemandu mesin potong, praktik pelumasan dan penyetelan prabeban yang tidak seragam dapat mengubah kurva gesek sehingga getaran muncul meskipun komponen terlihat terpasang rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah kesalahan pengerjaan dan perawatan yang mengubah redaman serta perilaku gesek dari kondisi rancangan.</p>
  <h4>Poin bahasan</h4><p>['Gunakan jenis dan jumlah pelumas sesuai spesifikasi, lalu catat kondisi sebelum pengujian.', 'Periksa kelurusan rel, prabeban, kebersihan permukaan, dan konsistensi pengencangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah penyimpangan proses bengkel atau perawatan yang mengubah kondisi kontak, pelumasan, atau kekakuan sambungan dibandingkan asumsi analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>['η = 2ζ', 'Q = 1/(2ζ)', 'η = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengukuran rel menghasilkan ζ = 0,05, maka η = 2 × 0,05 = 0,10 dan Q = 1/(2 × 0,05) = 10; pemeriksaan konsistensi memberi 1/Q = 0,10. Ketidaksesuaian terhadap nilai tersebut menandakan kemungkinan kesalahan hitung atau pengukuran.</p>
  <h4>Batas Cakupan</h4><p>Hubungan η dan Q tersebut berlaku untuk model redaman linier ringan di sekitar resonansi, bukan untuk seluruh respons gesek nonlinier.</p>
  <h4>Keterkaitan</h4><p>Temuan bengkel harus ditelusuri kembali ke data katalog, hasil uji, dan batas aman sebelum keputusan desain ditutup.</p>
  <h4>Kesalahan umum</h4><p>Menambah pelumas tanpa mengidentifikasi spesifikasinya dapat menurunkan atau mengubah gesekan dengan cara yang tidak diperkirakan.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>F. Hubungan Redaman dengan Kurva Stribeck Gesekan Buku 73 Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Pada isolator getaran dudukan pompa, keputusan akhir perlu menimbang kestabilan sepanjang kurva Stribeck, kemudahan perawatan, dan bukti uji pada beban serta kecepatan operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan pilihan desain yang paling sesuai dengan kebutuhan redaman, kestabilan, dan pemeliharaan sistem.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan rentang operasi dan kondisi transisi yang harus dilalui tanpa stick-slip atau resonansi berlebih.', 'Bandingkan redaman mekanis, karakteristik gesek, umur pakai, dan ketersediaan komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi yang memenuhi kriteria kinerja dan batas operasi berdasarkan analisis, data komponen, serta bukti pengujian.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_total = c_mekanis + c_gesek,lin', 'M_max ≈ Q', 'Q = 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika isolator memiliki ζ = 0,10 pada model linier ringan, maka Q = 1/(2 × 0,10) = 5 dan perkiraan amplifikasi resonansi M_max ≈ Q ≈ 5. Angka ini menjadi pembanding awal; keputusan penerimaan tetap memerlukan respons terukur pada kondisi operasi pompa.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan M_max ≈ Q tidak mewakili seluruh respons ketika gesekan bergantung pada kecepatan, amplitudo, temperatur, atau kondisi pelumasan.</p>
  <h4>Keterkaitan</h4><p>Keputusan akhir merangkum kriteria keselamatan, mode gagal, pemilihan komponen, pemeriksaan hitungan, dan pelajaran dari penerapan bengkel.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan pilihan hanya dari nilai redaman nominal tanpa menyertakan bukti kestabilan pada rentang kecepatan aktual membuat alasan teknis keputusan tidak lengkap.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas studi penutup: mengukur zeta dari rekaman getaran bebas dan paksa sekaligus secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Kasus ini memeriksa konsistensi dua cara estimasi pada dudukan motor uji: peluruhan getaran bebas dan lebar pita resonansi saat motor diberi eksitasi harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah estimasi ζ dari rekaman bebas sejalan dengan estimasi berbasis bandwidth, lalu membandingkan hasilnya dengan hitungan tangan.</p>
  <h4>Poin bahasan</h4><p>['Dari rekaman bebas, amplitudo puncak berurutan setelah satu siklus adalah 10,0 mm dan 6,0 mm.', 'Logaritmic decrement per siklus adalah δ = ln(10,0/6,0) ≈ 0,5108.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang adalah perbandingan estimasi parameter redaman yang diperoleh dari respons bebas dan respons paksa, dengan memperhatikan asumsi serta ketidakpastian masing-masing metode.</p>
  <h4>Rumus &amp; prosedur</h4><p>['δ = ln(x₁/x₂)', 'ζ = δ/√(4π² + δ²)', 'ζ ≈ Δω/(2ω_n), untuk redaman kecil dan sistem satu derajat kebebasan']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dudukan motor, δ = ln(10,0/6,0) ≈ 0,5108 dan ζ bebas ≈ 0,0810. Pengukuran paksa memberi Δω = 16 rad/s serta ω_n ≈ 100 rad/s, sehingga ζ paksa ≈ 16/(2 × 100) = 0,080. Selisih relatif terhadap nilai paksa sekitar 1,25%.</p>
  <h4>Batas Cakupan</h4><p>Kesesuaian ini tidak membuktikan bahwa redaman konstan pada semua amplitudo atau frekuensi; pemeriksaan hanya berlaku pada kondisi pengujian dan rentang respons yang diamati.</p>
  <h4>Keterkaitan</h4><p>Hasil silang menjadi dasar untuk memilih nilai ζ yang dipakai dalam analisis respons resonansi dan untuk menentukan apakah pengujian tambahan diperlukan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua hasil yang hampir sama sebagai bukti bahwa seluruh redaman pasti viskos dapat menyesatkan, sebab gesekan sambungan atau redaman struktural juga dapat memengaruhi kedua rekaman.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka pompa yang diuji di bengkel, pantulan sensor dan kelonggaran baut dapat membuat puncak rekaman tampak lebih besar atau lebih kecil daripada gerak sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kekeliruan akuisisi dan pengolahan data yang membuat estimasi ζ dari rekaman bebas maupun paksa tidak dapat dipercaya.</p>
  <h4>Poin bahasan</h4><p>['Sensor akselerasi harus dipasang kaku pada rangka, bukan pada pelindung tipis yang ikut bergetar lokal.', 'Puncak yang dibandingkan untuk δ harus memiliki arah dan fase yang setara, misalnya puncak positif pada siklus yang sama jenisnya.', 'Frekuensi eksitasi perlu diubah bertahap agar puncak resonansi dan kedua titik setengah daya dapat dikenali.', 'Satuan frekuensi harus konsisten; bandwidth dalam Hz tidak boleh langsung dimasukkan sebagai rad/s.', 'Baut longgar dan kontak yang berubah-ubah dapat menghasilkan redaman nonlinier sehingga satu nilai ζ tidak mewakili seluruh amplitudo.']</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan penerapan adalah kekeliruan pemasangan, pengukuran, pemilihan data, atau penggunaan model yang menimbulkan bias pada parameter redaman hasil uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>['δ = ln(x₁/x₂), dengan x₁ dan x₂ berupa amplitudo puncak sejenis', 'Δω = 2πΔf', 'ζ ≈ Δω/(2ω_n), untuk pendekatan bandwidth redaman kecil']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bandwidth yang terbaca adalah Δf = 2,0 Hz, maka Δω = 2π × 2,0 ≈ 12,57 rad/s. Dengan ω_n ≈ 80 rad/s, ζ ≈ 12,57/(2 × 80) ≈ 0,0785. Memasukkan angka 2,0 langsung sebagai rad/s akan menghasilkan ζ = 0,0125 dan merupakan kesalahan satuan.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini menganggap respons didominasi satu mode dan pengukuran berada pada kondisi tunak; pengaruh mode berdekatan memerlukan analisis modal yang lebih sesuai.</p>
  <h4>Keterkaitan</h4><p>Pemeriksaan pemasangan sensor dan konsistensi satuan harus dilakukan sebelum hasil bengkel dibandingkan dengan hitungan teori.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah menghitung bandwidth dari puncak amplitudo tanpa menetapkan tingkat setengah daya, lalu memperlakukan hasilnya sebagai Δω yang benar.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Untuk balok penyangga instrumen optik, keputusan akhir harus menimbang batas simpangan saat melewati resonansi, massa tambahan, dan kemudahan perawatan peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah hasil estimasi ζ menjadi keputusan desain yang dapat ditelusuri alasan teknisnya.</p>
  <h4>Poin bahasan</h4><p>['Rekaman bebas pada balok memberi ζ ≈ 0,050, sedangkan pengujian paksa memberi perkiraan yang sebanding.', 'Untuk redaman viskos pada sistem satu derajat kebebasan, faktor pembesaran resonansi dapat diperkirakan dengan Q ≈ 1/(2ζ).', 'Pada ζ = 0,050, Q ≈ 10, sehingga respons resonansi masih perlu dikendalikan.', 'Peredam viskos dapat dipilih bila tersedia ruang pemasangan dan rentang suhu fluida dapat dikendalikan.', 'Uji penerimaan perlu mengulang pengukuran pada konfigurasi akhir agar perubahan sambungan dan massa aksesori ikut tercakup.']</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir adalah pemilihan konfigurasi yang memenuhi sasaran kinerja dengan mempertimbangkan hasil ukur, batas operasi, dan keterbatasan implementasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Q ≈ 1/(2ζ), untuk redaman kecil dekat resonansi', 'η = 2ζ = 1/Q, untuk redaman viskos pada definisi faktor rugi ekuivalen']</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil uji balok memberi ζ = 0,050, maka Q ≈ 1/(2 × 0,050) = 10 dan η = 2 × 0,050 = 0,100. Keputusan teknisnya adalah menambahkan peredam viskos yang dapat disetel, kemudian memverifikasi bahwa respons resonansi berkurang pada konfigurasi terpasang.</p>
  <h4>Batas Cakupan</h4><p>Hubungan Q ≈ 1/(2ζ) merupakan pendekatan untuk redaman kecil dan tidak boleh digunakan sebagai prediksi tepat pada redaman besar atau respons dengan beberapa mode yang bertumpang tindih.</p>
  <h4>Keterkaitan</h4><p>Nilai ζ hasil pemeriksaan silang menyediakan masukan kuantitatif bagi pemilihan peredam, sementara persyaratan operasi menentukan apakah solusi tersebut praktis.</p>
  <h4>Kesalahan umum</h4><p>Memilih peredam hanya karena nilai ζ naik tanpa memeriksa gaya reaksi, suhu kerja, dan perubahan frekuensi alami dapat memindahkan masalah ke bagian struktur lain.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Dalam laporan uji menara kipas, pemisahan simbol simpangan, frekuensi, redaman, dan faktor rugi mencegah kekeliruan saat data berpindah dari teknisi ke perancang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan notasi dan satuan yang konsisten untuk menyajikan hasil pengukuran ζ dari respons bebas dan paksa.</p>
  <h4>Poin bahasan</h4><p>['ζ adalah rasio redaman dan tidak berdimensi.', 'δ menyatakan logaritmic decrement per siklus dan tidak berdimensi.', 'ω_n adalah frekuensi alami dalam rad/s, sedangkan f_n dinyatakan dalam Hz.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi teknis adalah himpunan simbol, makna, dan satuan yang disepakati agar persamaan serta hasil uji dapat ditafsirkan secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = 2πf_n', 'Δω = 2πΔf', 'ζ = c/c_c, dengan ζ tidak berdimensi']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada menara kipas dengan f_n = 12 Hz, frekuensi sudut alami adalah ω_n = 2π × 12 ≈ 75,40 rad/s. Jika bandwidth terukur Δf = 1,2 Hz, maka Δω = 2π × 1,2 ≈ 7,54 rad/s; kedua besaran tidak boleh dicatat memakai satuan yang tertukar.</p>
  <h4>Batas Cakupan</h4><p>Nilai numerik hasil konversi bergantung pada pembulatan, sehingga laporan sebaiknya menyimpan angka mentah dalam Hz dan hasil konversinya dalam rad/s.</p>
  <h4>Keterkaitan</h4><p>Notasi yang rapi memungkinkan hasil pengujian menara kipas dibandingkan langsung dengan model dinamis dan catatan kalibrasi sensor.</p>
  <h4>Kesalahan umum</h4><p>Menulis ω_n dalam Hz atau menuliskan ζ dengan satuan persen tanpa menyatakan bahwa angka tersebut merupakan 100ζ berisiko menimbulkan salah tafsir.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>E. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada panel mesin tekstil, persamaan kerja perlu dipilih menurut jenis redaman yang paling masuk akal dan karakter data yang benar-benar tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan estimasi ζ serta asumsi yang membatasi penerapannya pada rekaman bebas dan pengujian harmonik.</p>
  <h4>Poin bahasan</h4><p>['Model viskos menggunakan gaya redam yang sebanding dengan kecepatan relatif.', 'Rasio redaman didefinisikan sebagai ζ = c/c_c dengan c_c = 2√(km).</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan kerja adalah hubungan matematis yang digunakan untuk mengestimasi parameter berdasarkan model dan asumsi yang dinyatakan secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'ζ = c/c_c', 'δ = ln(x₁/x₂)', 'ζ = δ/√(4π² + δ²)', 'ζ ≈ (ω₂ − ω₁)/(2ω_n)']</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk panel yang dimodelkan dengan m = 20 kg dan k = 80 000 N/m, c_c = 2√(20 × 80 000) = 2 529,82 N·s/m. Jika koefisien redam terukur c = 202,39 N·s/m, maka ζ = 202,39/2 529,82 ≈ 0,0800.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan contoh berlaku untuk model satu derajat kebebasan linear; parameter ekuivalen tidak otomatis mewakili panel pada semua kondisi pemasangan.</p>
  <h4>Keterkaitan</h4><p>Persamaan decrement dan bandwidth memberi dua jalur estimasi, sedangkan model c/c_c menjelaskan arti fisik rasio yang diperoleh.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan hubungan bandwidth redaman kecil pada kurva resonansi yang sangat asimetris atau dipengaruhi mode lain dapat menghasilkan ζ yang bias.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>F. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Prosedur berikut memakai rumah bantalan konveyor sebagai benda uji dan menggabungkan pencatatan peluruhan setelah impuls dengan sapuan frekuensi terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur hitung yang dapat diulang dari persiapan data hingga keputusan menerima atau mengulang pengujian.</p>
  <h4>Poin bahasan</h4><p>['Pasang sensor pada rumah bantalan dan catat frekuensi sampling serta skala kalibrasinya.', 'Berikan gangguan awal yang aman, lalu rekam beberapa puncak bebas yang tidak tertutup derau.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung adalah urutan pengolahan data yang menjaga keterlacakan dari sinyal mentah sampai nilai redaman yang dilaporkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['δ = ln(x₁/x₂)/N', 'ζ = δ/√(4π² + δ²)', 'ζ ≈ (ω₂ − ω₁)/(2ω_n)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rumah bantalan, amplitudo puncak positif turun dari 8,0 mm menjadi 4,0 mm dalam N = 3 siklus. Maka δ = ln(8,0/4,0)/3 ≈ 0,2310 dan ζ ≈ 0,0367. Sapuan paksa dengan ω_n ≈ 60 rad/s serta ω₂ − ω₁ = 4,4 rad/s memberi ζ ≈ 4,4/(2 × 60) ≈ 0,0367.</p>
  <h4>Batas Cakupan</h4><p>Kecocokan angka contoh mengandaikan puncak yang dipilih bersih dan uji paksa cukup dekat dengan perilaku linear; derau atau perubahan beban dapat memperlebar ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Urutan ini menghubungkan akuisisi sinyal, hitungan tangan, dan pemeriksaan silang sebelum angka ζ dimasukkan ke laporan pemeliharaan.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak waktu antar puncak sebagai jumlah siklus tanpa memeriksa periode dapat membuat δ per siklus salah.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>G. Studi Penutup: Mengukur Zeta dari Rekaman Getaran Bebas dan Paksa Sekaligus: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka papan nama tinggi, grafik respons frekuensi dipakai untuk memperkirakan bandwidth, sementara tabel referensi membantu mengecek kisaran Q dan ζ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca grafik dan tabel standar dengan cara yang konsisten, lalu menghubungkan besaran yang dibaca dengan ζ hasil pengujian.</p>
  <h4>Poin bahasan</h4><p>['Tentukan frekuensi puncak resonansi terlebih dahulu sebagai perkiraan ω_n pada redaman kecil.', 'Baca ω₁ dan ω₂ pada kedua sisi puncak ketika daya respons turun menjadi setengah nilai puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembacaan grafik standar adalah penentuan besaran dinamis dari kurva respons dengan kriteria dan skala yang telah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['Δω = ω₂ − ω₁', 'ζ ≈ Δω/(2ω_n)', 'Q ≈ 1/(2ζ)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik rangka papan nama menunjukkan ω_n ≈ 40 rad/s, ω₁ = 38 rad/s, dan ω₂ = 42 rad/s pada titik setengah daya. Jadi Δω = 4 rad/s dan ζ ≈ 4/(2 × 40) = 0,050. Nilai pemeriksaan yang sepadan adalah Q ≈ 1/(2 × 0,050) = 10 serta η = 2 × 0,050 = 0,100.</p>
  <h4>Batas Cakupan</h4><p>Pembacaan grafik kurang andal jika skala frekuensi terlalu kasar, puncak resonansi bertumpang tindih, atau tingkat setengah daya tidak dapat diidentifikasi dengan jelas.</p>
  <h4>Keterkaitan</h4><p>Grafik menyediakan estimasi dari pengujian paksa, sedangkan tabel Q dan η menjadi pemeriksaan konsistensi terhadap nilai ζ yang dilaporkan.</p>
  <h4>Kesalahan umum</h4><p>Membaca ω₁ dan ω₂ pada setengah amplitudo, bukan pada setengah daya, dapat memberi bandwidth yang keliru karena kedua kriteria tersebut tidak sama.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Menghitung Q dari Lebar Pita Setengah Daya Sebuah Puncak Spektrum</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas latihan menghitung q dari lebar pita setengah daya sebuah puncak spektrum secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Latihan Menghitung Q dari Lebar Pita Setengah Daya Sebuah Puncak Spektrum: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada spektrum akselerasi rangka motor listrik, dua frekuensi di sekitar puncak dapat dipakai untuk memperkirakan lebar pita setengah daya dan faktor kualitas Q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali besaran, simbol, dan satuan yang diperlukan sebelum menghitung Q dari puncak spektrum.</p>
  <h4>Poin bahasan</h4><p>['Frekuensi sudut alami ωₙ dan frekuensi sudut setengah daya ω₁ serta ω₂ dinyatakan dalam rad/s.', 'Lebar pita Δω adalah selisih frekuensi sudut atas dan bawah, dengan satuan rad/s.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi setengah daya adalah frekuensi pada kedua sisi puncak ketika kuadrat amplitudo respons menjadi setengah dari nilai maksimum, atau amplitudonya menjadi 1/√2 dari amplitudo puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δω = ω₂ − ω₁; Q ≈ ωₙ/Δω; ζ ≈ Δω/(2ωₙ); Q ≈ 1/(2ζ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada puncak respons rangka motor, ω₁ = 96 rad/s dan ω₂ = 104 rad/s, sedangkan ωₙ diperkirakan 100 rad/s. Maka Δω = 104 − 96 = 8 rad/s, Q ≈ 100/8 = 12,5, dan ζ ≈ 8/(2 × 100) = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan tersebut paling sesuai untuk satu modus yang terpisah jelas dan redaman ringan; puncak yang bertumpang tindih dapat mengaburkan titik setengah daya.</p>
  <h4>Keterkaitan</h4><p>Hubungan Q ≈ 1/(2ζ) mengaitkan pembacaan spektrum dengan redaman viskos ekuivalen pada model satu derajat kebebasan.</p>
  <h4>Kesalahan umum</h4><p>Jangan mencampur frekuensi dalam hertz dengan frekuensi sudut dalam rad/s tanpa konversi ω = 2πf.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Latihan Menghitung Q dari Lebar Pita Setengah Daya Sebuah Puncak Spektrum: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Puncak spektrum kecepatan pada kipas sentrifugal dapat dianalisis dengan persamaan lebar pita jika responsnya didominasi satu modus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih persamaan kerja yang sesuai serta menyatakan asumsi yang mendasari perhitungan Q.</p>
  <h4>Poin bahasan</h4><p>['Tentukan ω₁ dan ω₂ pada titik setengah daya di kedua sisi puncak.', 'Gunakan frekuensi pusat ωₙ sebagai pendekatan frekuensi alami bila redamannya ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar pita setengah daya adalah jarak frekuensi antara dua titik respons setengah daya yang mengapit puncak resonansi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q ≈ ωₙ/(ω₂ − ω₁); ζ ≈ (ω₂ − ω₁)/(2ωₙ); η = 2ζ = 1/Q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk puncak kipas, titik setengah daya berada pada 48 rad/s dan 52 rad/s. Frekuensi pusatnya 50 rad/s, sehingga Δω = 4 rad/s, Q ≈ 50/4 = 12,5, ζ ≈ 4/(2 × 50) = 0,04, dan η ≈ 0,08 = 1/12,5.</p>
  <h4>Batas Cakupan</h4><p>Persamaan pendekatan mengandaikan sistem linear, redaman ringan, eksitasi yang tidak mengubah karakteristik sistem, serta satu puncak yang dapat dipisahkan dari modus lain.</p>
  <h4>Keterkaitan</h4><p>Besaran η menyatakan redaman internal ekuivalen, sedangkan Q menyatakan ketajaman resonansi yang tampak pada spektrum.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap puncak spektrum sebagai modus tunggal tanpa memeriksa puncak tetangga dapat menghasilkan Q yang menyesatkan.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Latihan Menghitung Q dari Lebar Pita Setengah Daya Sebuah Puncak Spektrum: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Respons percepatan gelagar jembatan diuji untuk memperoleh urutan hitung Q dari data spektrum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melaksanakan perhitungan lebar pita dan Q secara runtut serta memeriksa konsistensi hasilnya.</p>
  <h4>Poin bahasan</h4><p>['Identifikasi frekuensi puncak gelagar dan amplitudo maksimumnya.', 'Cari frekuensi pada kedua sisi puncak ketika amplitudo mencapai 1/√2 dari amplitudo maksimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi pusat pendekatan adalah rata-rata frekuensi setengah daya bawah dan atas yang digunakan sebagai taksiran ωₙ untuk redaman ringan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ωₙ ≈ (ω₁ + ω₂)/2; Δω = ω₂ − ω₁; Q ≈ ωₙ/Δω; ζ ≈ Δω/(2ωₙ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada gelagar, ω₁ = 19,2 rad/s dan ω₂ = 20,8 rad/s. Frekuensi pusatnya ωₙ ≈ (19,2 + 20,8)/2 = 20 rad/s, Δω = 20,8 − 19,2 = 1,6 rad/s, Q ≈ 20/1,6 = 12,5, dan ζ ≈ 1,6/(2 × 20) = 0,04.</p>
  <h4>Batas Cakupan</h4><p>Ketelitian hasil bergantung pada resolusi frekuensi, kestabilan kondisi pengujian, dan ketepatan penentuan amplitudo setengah daya.</p>
  <h4>Keterkaitan</h4><p>Nilai ζ hasil perhitungan dapat dibandingkan dengan estimasi redaman dari peluruhan getaran bebas pada gelagar yang sama.</p>
  <h4>Kesalahan umum</h4><p>Jangan memakai setengah amplitudo puncak sebagai kriteria setengah daya; kriteria amplitudo yang benar adalah 1/√2 dari nilai puncak.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Latihan Menghitung Q dari Lebar Pita Setengah Daya Sebuah Puncak Spektrum: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Data spektrum rumah pompa disajikan sebagai tabel agar pembacaan dua titik setengah daya dapat dibandingkan dengan pembacaan grafik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah data tabel atau grafik standar menjadi lebar pita dan estimasi Q.</p>
  <h4>Poin bahasan</h4><p>['Catat amplitudo maksimum puncak rumah pompa.', 'Tentukan amplitudo setengah daya dengan mengalikan amplitudo puncak dengan 1/√2.', 'Interpolasikan frekuensi pada sisi kiri dan kanan bila nilai tabel tidak tepat berada pada tingkat setengah daya.']</p>
  <h4>Definisi &amp; notasi</h4><p>Interpolasi linier memperkirakan frekuensi di antara dua sampel tabel yang mengapit amplitudo sasaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>A₁/₂ = Aₘₐₓ/√2; Q ≈ ωₙ/(ω₂ − ω₁), dengan ωₙ ≈ (ω₁ + ω₂)/2 untuk redaman ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel spektrum rumah pompa menunjukkan puncak 10 mm/s pada 300 rad/s. Tingkat setengah daya amplitudonya 10/√2 ≈ 7,071 mm/s. Pembacaan grafik memberi ω₁ = 295 rad/s dan ω₂ = 305 rad/s; maka Δω = 10 rad/s, ωₙ ≈ 300 rad/s, dan Q ≈ 300/10 = 30.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi linier hanya perkiraan lokal dan tidak memperbaiki kesalahan akibat resolusi tabel yang terlalu jarang atau derau pengukuran.</p>
  <h4>Keterkaitan</h4><p>Grafik respons frekuensi memperlihatkan lebar pita secara visual, sementara tabel memudahkan pencatatan nilai numerik untuk perhitungan.</p>
  <h4>Kesalahan umum</h4><p>Membaca titik setengah daya dari skala amplitudo logaritmik tanpa memperhatikan jenis skala dapat menyebabkan penentuan frekuensi yang keliru.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Latihan Menghitung Q dari Lebar Pita Setengah Daya Sebuah Puncak Spektrum: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi puncak getaran pada fondasi kompresor menghubungkan estimasi Q dengan kriteria penerimaan proyek yang telah ditetapkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai hasil Q terhadap batas desain dan menghitung rasio pemanfaatan tanpa menganggap adanya satu batas universal untuk semua mesin.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan Q izin berdasarkan spesifikasi desain atau kriteria proyek yang berlaku.', 'Hitung Q terukur dari lebar pita setengah daya dan bandingkan dengan Q izin.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pemanfaatan Q adalah Q terukur dibagi Q izin; nilai di bawah satu memenuhi batas yang dinyatakan, sedangkan nilai di atas satu melampauinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q ≈ ωₙ/Δω; UQ = Q terukur/Q izin; faktor margin terhadap batas = Q izin/Q terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fondasi kompresor, ω₁ = 98 rad/s dan ω₂ = 102 rad/s, sehingga ωₙ ≈ 100 rad/s, Δω = 4 rad/s, dan Q ≈ 100/4 = 25. Jika spesifikasi proyek menetapkan Q izin = 20, maka UQ = 25/20 = 1,25 dan faktor margin = 20/25 = 0,80; hasil tersebut melampaui batas proyek.</p>
  <h4>Batas Cakupan</h4><p>Nilai Q izin harus berasal dari kebutuhan fungsi, respons dinamis yang diizinkan, dan aturan proyek; Q saja tidak menggantikan pemeriksaan tegangan, perpindahan, atau kelelahan.</p>
  <h4>Keterkaitan</h4><p>Untuk respons resonansi ideal satu modus dengan normalisasi yang sesuai, Mₘₐₓ ≈ Q pada redaman ringan, sehingga Q tinggi dapat menandakan penguatan resonansi yang besar.</p>
  <h4>Kesalahan umum</h4><p>Jangan menyebut Q tertentu aman secara universal; penerimaan harus merujuk pada batas yang dinyatakan dan kondisi operasi kompresor.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas redaman pada karet dudukan dan ketergantungannya pada temperatur sekilas secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan motor konveyor, angka kekakuan dan redaman dalam katalog harus dibaca pada temperatur serta arah pembebanan yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan perubahan kekakuan dan faktor kehilangan karet terhadap temperatur dari tabel atau grafik pabrikan.</p>
  <h4>Poin bahasan</h4><p>['Pastikan grafik menunjukkan temperatur benda kerja, bukan hanya temperatur udara sekitar.', 'Bedakan kekakuan dinamis dari kekakuan statis; keduanya tidak otomatis memiliki nilai yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kehilangan η menyatakan perbandingan energi yang hilang terhadap energi elastis tersimpan sesuai konvensi pengujian yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ = η/2', 'ω_n = √(k/m)', 'f_n = ω_n/(2π)']</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan tabel ilustratif untuk dudukan motor menunjukkan k = 120 kN/m pada 20 °C dan k = 90 kN/m pada 60 °C. Untuk massa motor 80 kg pada 60 °C, ω_n = √(90 000/80) ≈ 33,54 rad/s dan f_n ≈ 5,34 Hz. Jika η pada kondisi itu 0,12, maka ζ = 0,06. Angka tabel ini hanya contoh pembacaan, bukan data katalog produk tertentu.</p>
  <h4>Batas Cakupan</h4><p>Nilai hasil pembacaan hanya berlaku untuk rentang temperatur, frekuensi, amplitudo, dan konfigurasi uji yang dinyatakan sumber data.</p>
  <h4>Keterkaitan</h4><p>Perubahan k terhadap temperatur menggeser frekuensi alami, sedangkan perubahan η memengaruhi puncak respons di sekitar resonansi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah membaca kurva pada temperatur ruang meskipun motor bekerja dalam ruang tertutup yang lebih panas.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>
  <p><strong>Catatan:</strong> Pada dudukan tangki proses, batas aman perlu mencakup beban tekan, temperatur operasi, dan kemungkinan beban dinamis selama pengisian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemeriksaan batas kerja karet dan faktor keamanan sebelum komponen dipasang.</p>
  <h4>Poin bahasan</h4><p>['Bandingkan tegangan tekan aktual dengan tegangan izin pabrikan pada temperatur tertinggi yang diperkirakan.', 'Perhitungkan beban tidak merata akibat posisi pusat massa atau kekakuan rangka.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor keamanan adalah rasio kapasitas izin terhadap tuntutan kerja yang relevan. Nilainya harus ditetapkan berdasarkan kriteria desain dan data produk, bukan dipilih sebagai pengganti data yang tidak tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>['σ = F/A', 'n = σ_izin/σ_aktual']</p>
  <h4>Contoh &amp; latihan</h4><p>Satu bantalan tangki menerima beban tekan 2 000 N pada luas efektif 0,004 m². Tegangan aktualnya σ = 2 000/0,004 = 500 000 Pa = 0,5 MPa. Jika tegangan izin yang telah dikoreksi untuk temperatur kerja adalah 1,0 MPa, faktor keamanannya n = 1,0/0,5 = 2,0.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan tegangan tekan sederhana tidak menggantikan verifikasi terhadap geser, tekuk, kelelahan, ikatan, atau batas deformasi yang diberikan pabrikan.</p>
  <h4>Keterkaitan</h4><p>Temperatur dapat mengubah kekakuan dan kapasitas izin, sehingga faktor keamanan yang memadai pada kondisi dingin belum tentu memadai saat tangki beroperasi panas.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kapasitas nominal pada temperatur acuan katalog tanpa koreksi ketika tangki berada dekat sumber panas dapat menghasilkan margin keselamatan yang semu.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>C. Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>
  <p><strong>Catatan:</strong> Pada kompresor pendingin, siklus hidup-mati dan paparan oli dapat memicu kerusakan dudukan yang tidak tampak dari pemeriksaan kekakuan awal saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali mekanisme kerusakan karet dan menghubungkannya dengan kondisi operasi yang dapat dikendalikan.</p>
  <h4>Poin bahasan</h4><p>['Pantau retak lelah pada tepi yang mengalami regangan berulang.', 'Hindari beban tarik atau geser yang melampaui kemampuan komponen dan sambungannya.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode gagal adalah mekanisme yang menyebabkan dudukan kehilangan fungsi isolasi atau kapasitas penyangga, misalnya retak lelah, sobek, delaminasi, pengerasan, atau deformasi permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>['ε = ΔL/L', 'P_r = 1/f_r']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan kompresor dengan panjang karet awal L = 50 mm mengalami perubahan panjang berulang ΔL = 2 mm. Regangan nominalnya ε = 2/50 = 0,04 atau 4%. Jika kompresor berulang pada 10 siklus per menit, periode siklusnya P_r = 1/10 menit = 0,1 menit atau 6 s.</p>
  <h4>Batas Cakupan</h4><p>Prediksi umur tidak dapat disimpulkan dari regangan nominal saja; diperlukan data bahan, temperatur, bentuk geometri, paparan fluida, dan riwayat beban.</p>
  <h4>Keterkaitan</h4><p>Kenaikan temperatur dapat mempercepat perubahan sifat bahan dan memperbesar risiko kerusakan bila frekuensi siklus serta regangan tetap tinggi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap karet yang tidak retak di permukaan pasti sehat dapat melewatkan delaminasi tersembunyi atau perubahan sifat akibat oli.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>D. Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan dudukan generator memerlukan kecocokan antara beban tiap titik tumpu, arah pemasangan, lingkungan temperatur, dan karakter dinamis mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun proses seleksi komponen katalog berdasarkan data beban dan batas kerja yang relevan.</p>
  <h4>Poin bahasan</h4><p>['Ambil massa operasi generator, termasuk bahan bakar dan aksesori yang ikut ditopang.', 'Tentukan reaksi beban pada setiap dudukan dengan mempertimbangkan posisi pusat massa.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban nominal per dudukan adalah bagian beban total yang dipikul titik tumpu tersebut menurut distribusi reaksi struktur; pembagian sama rata hanya berlaku bila geometri dan kekakuan mendukung asumsi itu.</p>
  <h4>Rumus &amp; prosedur</h4><p>['W = mg', 'δ = F/k']</p>
  <h4>Contoh &amp; latihan</h4><p>Generator bermassa 600 kg ditopang empat dudukan dengan asumsi pembagian beban sama. Dengan g = 9,81 m/s², beban total W = 600 × 9,81 = 5 886 N, sehingga tiap dudukan menerima 1 471,5 N. Jika kekakuan katalog tiap dudukan 200 kN/m, simpangan statisnya δ = 1 471,5/200 000 = 0,0073575 m ≈ 7,36 mm.</p>
  <h4>Batas Cakupan</h4><p>Kesesuaian kapasitas katalog tidak menjamin isolasi getaran yang baik; frekuensi alami sistem dan jarak dari frekuensi eksitasi tetap harus dievaluasi.</p>
  <h4>Keterkaitan</h4><p>Data temperatur pada katalog membantu memastikan kekakuan yang dipakai dalam perhitungan adalah kekakuan pada kondisi kerja generator.</p>
  <h4>Kesalahan umum</h4><p>Memilih dudukan hanya dari kapasitas beban maksimum tanpa memeriksa simpangan, temperatur, dan frekuensi kerja dapat menghasilkan rancangan yang tidak sesuai.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Untuk dudukan mesin uji laboratorium, hitungan tangan dapat menjadi pemeriksaan independen atas parameter yang dimasukkan ke perangkat lunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa konsistensi rasio redaman, faktor kualitas, dan faktor kehilangan sebelum hasil analisis diterima.</p>
  <h4>Poin bahasan</h4><p>['Gunakan massa dan kekakuan yang mewakili kondisi temperatur pengujian.', 'Hitung frekuensi alami tak teredam sebelum membandingkan respons terukur.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman viskos ekuivalen adalah pendekatan yang mewakili kehilangan energi sistem melalui koefisien redaman c dalam model satu derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_c = 2√(km)', 'ζ = c/c_c', 'Q = 1/(2ζ)', 'η = 2ζ = 1/Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem uji memiliki m = 50 kg, k = 200 000 N/m, dan koefisien redaman ekuivalen c = 380 N·s/m. Maka c_c = 2√(200 000 × 50) ≈ 6 324,56 N·s/m. Rasio redaman ζ = 380/6 324,56 ≈ 0,06008. Selanjutnya Q = 1/(2 × 0,06008) ≈ 8,32 dan η = 2 × 0,06008 ≈ 0,1202, konsisten dengan η = 1/Q.</p>
  <h4>Batas Cakupan</h4><p>Hubungan η = 2ζ dan Q = 1/(2ζ) merupakan pendekatan untuk kondisi redaman ringan dan definisi respons yang sesuai; jangan menerapkannya tanpa memeriksa model.</p>
  <h4>Keterkaitan</h4><p>Perbedaan temperatur dapat mengubah k dan c, sehingga pemeriksaan silang perlu memakai pasangan parameter dari kondisi temperatur yang sama.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kekakuan pada temperatur rendah bersama koefisien redaman yang diukur pada temperatur tinggi membuat hasil hitungan tidak mewakili satu kondisi fisik.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>F. Redaman pada Karet Dudukan dan Ketergantungannya pada Temperatur Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada pompa sirkulasi yang dipasang ulang, kesalahan perataan alas dapat memindahkan beban ke satu dudukan dan mengubah perilaku isolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi kesalahan pemasangan yang menyebabkan prategang, beban tidak seimbang, atau kontak mekanis yang tidak direncanakan.</p>
  <h4>Poin bahasan</h4><p>['Ratakan alas dan periksa kontak seluruh dudukan sebelum mengencangkan baut.', 'Kencangkan pengikat dengan urutan dan torsi yang sesuai petunjuk pabrikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prategang pemasangan adalah gaya awal yang timbul akibat pengencangan atau ketidakselarasan sebelum beban operasi bekerja; prategang berlebihan dapat mengubah distribusi beban dan kekakuan efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>['W = mg', 'F_i = α_i W']</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa bermassa 400 kg ditopang empat titik. Beban totalnya W = 400 × 9,81 = 3 924 N. Jika pemasangan tidak rata menghasilkan pembagian 40%, 30%, 20%, dan 10%, beban tiap titik menjadi 1 569,6 N, 1 177,2 N, 784,8 N, dan 392,4 N. Jumlahnya tetap 3 924 N, tetapi dudukan pertama menerima beban empat kali dudukan terakhir.</p>
  <h4>Batas Cakupan</h4><p>Pembagian beban tersebut merupakan ilustrasi distribusi; beban aktual harus ditentukan dari geometri, kekakuan struktur, dan hasil pemeriksaan pemasangan.</p>
  <h4>Keterkaitan</h4><p>Ketidakrataan pemasangan dapat mengubah simpangan awal, sementara temperatur operasi mengubah sifat karet yang sudah menerima beban tidak merata.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan semua baut sampai rapat tanpa memeriksa kerataan dapat membuat dudukan terpuntir atau satu titik tumpu kelebihan beban.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas memilih nilai zeta asumsi untuk perhitungan awal mesin baru secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Untuk motor listrik yang dipasang pada isolator elastomer, angka redaman dari katalog perlu ditafsirkan sesuai kondisi uji dan arah pembebanan. Nilai ζ untuk perhitungan awal sebaiknya diturunkan dari data kekakuan dan koefisien redaman komponen, bukan dipilih hanya dari label material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan nilai ζ awal yang dapat ditelusuri ke data pabrikan dan kondisi operasi motor.</p>
  <h4>Poin bahasan</h4><p>['Periksa apakah katalog mencantumkan koefisien redaman, rasio redaman, atau hanya kurva transmisibilitas.', 'Cocokkan kekakuan katalog dengan beban per isolator, arah kerja, suhu, dan frekuensi operasi.', 'Jika hanya tersedia rentang data, gunakan nilai yang mewakili kondisi terburuk yang relevan untuk pemeriksaan awal.']</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ adalah perbandingan koefisien redaman aktual c terhadap redaman kritis c_c untuk sistem dengan massa dan kekakuan yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_c = 2√(km); ζ = c/c_c</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah motor bermassa efektif 40 kg memakai isolator dengan kekakuan total 160.000 N/m dan koefisien redaman katalog 320 N·s/m. Redaman kritisnya c_c = 2√(40 × 160.000) ≈ 5.059,6 N·s/m, sehingga ζ = 320/5.059,6 ≈ 0,063. Nilai ini merupakan taksiran untuk konfigurasi tersebut, bukan konstanta universal elastomer.</p>
  <h4>Batas Cakupan</h4><p>Data katalog dapat berasal dari frekuensi, suhu, prategang, atau metode uji yang berbeda dari pemasangan aktual.</p>
  <h4>Keterkaitan</h4><p>Nilai katalog menjadi masukan awal untuk pemeriksaan silang hitungan tangan dan penilaian respons dekat resonansi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan yang sering terjadi ialah memakai angka redaman katalog tanpa memastikan apakah angka itu berlaku untuk satu isolator atau seluruh susunan penyangga.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>B. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>
  <p><strong>Catatan:</strong> Pada penyangga kipas sentrifugal, hitungan tangan dapat menguji apakah asumsi ζ yang dipilih selaras dengan massa, kekakuan, dan redaman yang tersedia. Pemeriksaan ini berguna sebelum model numerik rinci dibuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji konsistensi asumsi redaman dengan parameter mekanis dasar serta besaran respons yang diturunkan darinya.</p>
  <h4>Poin bahasan</h4><p>['Hitung redaman kritis dari massa efektif dan kekakuan penyangga.', 'Bandingkan koefisien redaman yang diperkirakan dengan redaman kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kualitas Q untuk sistem teredam ringan dapat diperkirakan sebagai kebalikan dua kali rasio redaman.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_c = 2√(km); ζ = c/c_c; Q ≈ 1/(2ζ)</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas dan rangka efektif bermassa 200 kg ditopang dengan kekakuan 800.000 N/m, sedangkan redaman ekuivalennya diperkirakan 8.000 N·s/m. Diperoleh c_c = 2√(200 × 800.000) ≈ 25.298,2 N·s/m dan ζ ≈ 8.000/25.298,2 ≈ 0,316. Dengan pendekatan Q ≈ 1/(2ζ), Q ≈ 1,58.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Q ≈ 1/(2ζ) paling sesuai untuk redaman ringan dan model linear satu derajat kebebasan; untuk ζ sebesar contoh ini, hasilnya hanya pemeriksaan kasar.</p>
  <h4>Keterkaitan</h4><p>Hasil silang membantu membedakan ketidakcocokan asumsi redaman dari kesalahan pada massa atau kekakuan model.</p>
  <h4>Kesalahan umum</h4><p>Jangan membandingkan ζ sistem dengan koefisien redaman c secara langsung; keduanya memiliki definisi dan satuan yang berbeda.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>C. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Pada uji meja mesin dengan sambungan gesek, redaman Coulomb dapat berubah ketika amplitudo getaran berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kesalahan lapangan yang muncul saat redaman gesek disetarakan dengan redaman viskos.</p>
  <h4>Poin bahasan</h4><p>['Catat amplitudo X dan frekuensi sudut ω saat mengukur atau menyetarakan redaman Coulomb.', 'Pastikan gaya normal N dan koefisien gesek μ mewakili keadaan sambungan aktual.</p>
  <h4>Definisi &amp; notasi</h4><p>Redaman viskos ekuivalen c_eq adalah koefisien viskos yang menyerap energi per siklus sama dengan redaman Coulomb pada amplitudo dan frekuensi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_eq = 4μN/(πωX); ζ_eq = c_eq/c_c</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sambungan dengan μ = 0,30, N = 100 N, ω = 100 rad/s, dan X = 0,001 m, c_eq = 4 × 0,30 × 100/(π × 100 × 0,001) ≈ 381,97 N·s/m. Jika c_c = 2.000 N·s/m, maka ζ_eq ≈ 381,97/2.000 ≈ 0,191. Nilai tersebut hanya berlaku pada amplitudo dan frekuensi yang dinyatakan.</p>
  <h4>Batas Cakupan</h4><p>Penyetaraan energi tidak menjadikan gesekan Coulomb sebagai redaman viskos sejati. Pada amplitudo mendekati nol, model ekuivalen dapat kehilangan kegunaan praktisnya.</p>
  <h4>Keterkaitan</h4><p>Pencatatan kondisi uji diperlukan agar hasil pengukuran bengkel dapat dibandingkan secara wajar dengan asumsi desain.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan lazim ialah mengubah nilai c_eq dari satu amplitudo menjadi angka tetap untuk semua kondisi operasi.</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Untuk unit pompa baru dengan putaran yang melewati daerah resonansi saat start, keputusan nilai ζ perlu mempertimbangkan kompromi antara puncak respons, isolasi getaran, dan batas gerak penyangga. Nilai asumsi harus disertai alasan desain dan rencana verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan pilihan ζ desain awal beserta konsekuensi teknis dan kondisi validasinya.</p>
  <h4>Poin bahasan</h4><p>['Tetapkan target respons berdasarkan kecepatan operasi, lintasan start, dan batas perpindahan yang diizinkan.', 'Gunakan ζ asumsi yang konsisten dengan komponen terpilih dan analisis sensitivitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir pada tahap awal adalah nilai kerja sementara yang dipilih dengan alasan teknis, bukan klaim bahwa redaman aktual telah diukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q ≈ 1/(2ζ); η ≈ 2ζ untuk redaman ringan</p>
  <h4>Contoh &amp; latihan</h4><p>Tim menetapkan ζ = 0,20 untuk model awal penyangga pompa setelah meninjau rentang data komponen dan batas lintasan start. Dengan pendekatan redaman ringan, Q ≈ 1/(2 × 0,20) = 2,5 dan η ≈ 2 × 0,20 = 0,40. Angka ini dipakai untuk studi sensitivitas, lalu harus dibandingkan dengan respons prototipe.</p>
  <h4>Batas Cakupan</h4><p>Korelasi η ≈ 2ζ dan estimasi Q tersebut merupakan pendekatan untuk sistem dengan redaman ringan; ζ = 0,20 tidak boleh dianggap sebagai nilai universal atau hasil uji.</p>
  <h4>Keterkaitan</h4><p>Pilihan ini merangkum data katalog, pemeriksaan hitungan tangan, dan persyaratan operasi menjadi satu asumsi yang dapat ditinjau.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan desain ialah menyebut nilai asumsi sebagai nilai terukur, atau mengabaikan perubahan redaman akibat suhu dan penuaan komponen.</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Pada rangka uji torsi poros, notasi yang konsisten mencegah rasio redaman tertukar dengan redaman struktural atau koefisien redaman. Simbol dan satuan perlu ditetapkan sebelum data frekuensi digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeragamkan simbol yang dipakai untuk menyatakan redaman, frekuensi alami, dan faktor kualitas.</p>
  <h4>Poin bahasan</h4><p>['Gunakan ζ untuk rasio redaman tanpa satuan dan c untuk koefisien redaman viskos dalam N·s/m pada sistem translasi.', 'Gunakan ω_n dalam rad/s untuk frekuensi alami sudut dan Q untuk faktor kualitas tanpa satuan.', 'Untuk pendekatan setengah daya, nyatakan frekuensi batas dan frekuensi alami dengan satu sistem satuan yang konsisten.']</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio redaman ζ adalah besaran tak berdimensi; koefisien redaman c memiliki satuan yang bergantung pada jenis gerak dan koordinat yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ζ = (ω_2 − ω_1)/(2ω_n); Q ≈ 1/(2ζ)</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangka uji torsi dengan ω_1 = 98 rad/s, ω_2 = 102 rad/s, dan ω_n = 100 rad/s, ζ = (102 − 98)/(2 × 100) = 0,020. Pendekatan faktor kualitasnya Q ≈ 1/(2 × 0,020) = 25.</p>
  <h4>Batas Cakupan</h4><p>Persamaan lebar pita merupakan pendekatan untuk resonansi terisolasi dengan redaman ringan. Untuk sistem berkopel atau puncak resonansi yang tumpang tindih, identifikasi modal lebih sesuai.</p>
  <h4>Keterkaitan</h4><p>Notasi yang jelas memungkinkan nilai ζ dari pengukuran rangka dibandingkan dengan nilai yang dipakai dalam model.</p>
  <h4>Kesalahan umum</h4><p>Jangan memberi satuan pada ζ atau mencampur frekuensi dalam Hz dengan frekuensi sudut dalam rad/s pada persamaan yang sama.</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
  <details>
  <summary><h3>F. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Pada panel mesin dengan sambungan berlapis yang menunjukkan redaman struktural, model viskos ekuivalen dapat mempermudah perhitungan awal. Konversi itu perlu dinyatakan sebagai pendekatan pada frekuensi kerja tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan persamaan kerja untuk menghubungkan faktor kehilangan struktural dengan rasio redaman ekuivalen.</p>
  <h4>Poin bahasan</h4><p>['Gunakan η untuk faktor kehilangan struktural dan ζ untuk rasio redaman viskos ekuivalen.', 'Nyatakan rentang frekuensi saat pendekatan konversi diterapkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor kehilangan η menyatakan ukuran disipasi energi relatif terhadap energi elastis tersimpan; pada redaman ringan, η ≈ 2ζ.</p>
  <h4>Rumus &amp; prosedur</h4><p>η ≈ 2ζ; h = ηk</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sambungan panel memiliki η = 0,040 dan kekakuan ekuivalen k = 500.000 N/m, maka ζ ≈ 0,040/2 = 0,020 dan h = 0,040 × 500.000 = 20.000 N·s/m. Nilai h adalah koefisien viskos ekuivalen dalam pendekatan yang digunakan.</p>
  <h4>Batas Cakupan</h4><p>Hubungan η ≈ 2ζ bergantung pada redaman ringan dan kesetaraan energi per siklus; perilaku struktural dapat bergantung pada frekuensi, suhu, serta keadaan sambungan.</p>
  <h4>Keterkaitan</h4><p>Konversi ini menyediakan cara praktis memasukkan redaman struktural ke model awal yang menggunakan persamaan gerak viskos.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan umum ialah memakai h sebagai koefisien material yang tetap tanpa menyebut kekakuan dan frekuensi acuan.</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>G. Memilih Nilai Zeta Asumsi untuk Perhitungan Awal Mesin Baru: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Untuk skid kompresor kecil yang belum memiliki data uji, prosedur bertahap dapat menghasilkan asumsi ζ yang transparan dan mudah diperbarui ketika data prototipe tersedia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun alur hitung awal dari parameter penyangga hingga nilai ζ yang dipakai dalam model.</p>
  <h4>Poin bahasan</h4><p>['Tentukan massa efektif m dan kekakuan total k pada arah getar yang ditinjau.', 'Dapatkan koefisien redaman c dari data komponen atau asumsi terdokumentasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur hitung awal adalah rangkaian perhitungan sederhana untuk memperoleh parameter model sementara sebelum pengujian lengkap.</p>
  <h4>Rumus &amp; prosedur</h4><p>c_c = 2√(km); ζ = c/c_c</p>
  <h4>Contoh &amp; latihan</h4><p>Skid kompresor memiliki massa efektif 50 kg, kekakuan total 200.000 N/m, dan koefisien redaman asumsi 500 N·s/m. Langkah pertama, c_c = 2√(50 × 200.000) ≈ 6.324,6 N·s/m. Langkah berikutnya, ζ = 500/6.324,6 ≈ 0,079. Catat nilai tersebut sebagai asumsi awal yang perlu diverifikasi.</p>
  <h4>Batas Cakupan</h4><p>Hasil berlaku untuk model satu derajat kebebasan linear dengan parameter efektif yang digunakan. Distribusi massa, kekakuan arah lain, atau sambungan nonlinier dapat mengubah redaman modal.</p>
  <h4>Keterkaitan</h4><p>Alur ini mengubah data komponen dan asumsi yang terdokumentasi menjadi masukan model yang dapat diperiksa ulang.</p>
  <h4>Kesalahan umum</h4><p>Jangan memasukkan kekakuan satu penyangga bersama massa seluruh mesin jika penyangga bekerja paralel tanpa menghitung kekakuan total yang benar.</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Batas Keberlakuan Angka Redaman Katalog untuk Rakitan Nyata</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas keberlakuan angka redaman katalog untuk rakitan nyata secara terstruktur dan terukur.</p>
  <details>
  <summary><h3>A. Batas Keberlakuan Angka Redaman Katalog untuk Rakitan Nyata: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>
  <p><strong>Catatan:</strong> Angka redaman katalog adalah masukan awal, bukan jaminan kinerja setelah komponen dipasang pada mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan apakah nilai redaman katalog peredam viskos dapat dipakai langsung untuk keputusan desain dudukan motor.</p>
  <h4>Poin bahasan</h4><p>['Periksa apakah nilai katalog berlaku pada suhu, frekuensi, amplitudo, dan arah gerak yang sesuai dengan operasi motor.', 'Bedakan redaman komponen tunggal dari redaman efektif rakitan, karena sambungan, kekakuan rangka, dan jalur transmisi getaran turut memengaruhi respons.', 'Untuk keputusan akhir, gunakan pengukuran pada rakitan atau data pabrikan yang secara eksplisit mewakili kondisi pemasangan.']</p>
  <h4>Definisi &amp; notasi</h4><p>['Redaman katalog adalah nilai yang dilaporkan untuk komponen dalam kondisi uji yang ditentukan oleh pemasok.', 'Redaman efektif rakitan adalah nilai ekuivalen yang menggambarkan disipasi energi pada sistem terpasang dalam rentang operasi tertentu.']</p>
  <h4>Rumus &amp; prosedur</h4><p>['ω_n = √(k/m)', 'c_c = 2√(km)', 'ζ = c/c_c']</p>
  <h4>Contoh &amp; latihan</h4><p>Dudukan motor bermassa efektif 25 kg memiliki kekakuan 100 000 N/m dan koefisien redaman katalog 500 N·s/m. Frekuensi sudut alaminya ω_n = √(100 000/25) ≈ 63,25 rad/s. Redaman kritisnya c_c = 2√(100 000 × 25) ≈ 3162,3 N·s/m, sehingga ζ ≈ 500/3162,3 ≈ 0,158.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan satu derajat kebebasan tidak menangkap kelenturan rangka, interaksi antardudukan, perubahan suhu, maupun variasi redaman terhadap frekuensi.</p>
  <h4>Keterkaitan</h4><p>Keputusan desain ini menjadi dasar pemilihan notasi pada subbab B dan pemilihan model matematis pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>['Menganggap koefisien redaman katalog tetap untuk semua suhu dan amplitudo.', 'Menyamakan redaman satu isolator dengan redaman seluruh mesin tanpa memeriksa jalur getaran.']</p>
  <p><strong>Sumber:</strong> Rao (2018) Bab 2 atau 3</p>
  </details>
  <details>
  <summary><h3>B. Batas Keberlakuan Angka Redaman Katalog untuk Rakitan Nyata: Notasi, Simbol, dan Satuannya</h3></summary>
  <p><strong>Catatan:</strong> Penyamaan simbol dan satuan mencegah salah tafsir saat data peredam dibaca bersama hasil uji rangka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan parameter redaman viskos dan struktural pada rangka baja yang ditopang isolator elastomer.</p>
  <h4>Poin bahasan</h4><p>['Koefisien redaman viskos c dinyatakan dalam N·s/m untuk gerak translasi.', 'Rasio redaman ζ dan faktor kehilangan η tidak berdimensi, tetapi mewakili model redaman yang berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>['c adalah koefisien redaman viskos ekuivalen.', 'ζ adalah rasio redaman terhadap redaman kritis pada model viskos.', 'η adalah faktor kehilangan struktural, yaitu perbandingan komponen imajiner terhadap komponen nyata kekakuan kompleks.', 'Q adalah faktor kualitas yang, untuk sistem viskos dengan redaman kecil, berkaitan dengan ζ melalui Q ≈ 1/(2ζ).']</p>
  <h4>Rumus &amp; prosedur</h4><p>['η = 2ζ', 'Q = 1/(2ζ)', 'h = ηk']</p>
  <h4>Contoh &amp; latihan</h4><p>Satu panel rangka baja memiliki kekakuan dinamis k = 2 000 000 N/m dan faktor kehilangan terukur η = 0,06 pada rentang uji tertentu. Nilai viskos ekuivalennya adalah ζ = η/2 = 0,03, sehingga Q ≈ 1/(2 × 0,03) ≈ 16,67. Kekakuan kehilangan h = ηk = 0,06 × 2 000 000 = 120 000 N/m.</p>
  <h4>Batas Cakupan</h4><p>Hubungan η = 2ζ merupakan pendekatan redaman kecil di sekitar resonansi dan tidak menyatakan bahwa redaman struktural selalu setara dengan redaman viskos pada semua frekuensi.</p>
  <h4>Keterkaitan</h4><p>Simbol dan satuan ini digunakan untuk membangun persamaan kerja pada subbab C serta memeriksa konsistensi data katalog.</p>
  <h4>Kesalahan umum</h4><p>['Menuliskan ζ dalam satuan N·s/m, padahal ζ tidak berdimensi.', 'Menyamakan η dengan c tanpa konversi model dan rentang frekuensi.']</p>
  <p><strong>Sumber:</strong> Inman (2014) Bab 2</p>
  </details>
  <details>
  <summary><h3>C. Batas Keberlakuan Angka Redaman Katalog untuk Rakitan Nyata: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Model satu massa dapat berguna untuk pemeriksaan awal kompresor, tetapi asumsi model perlu dinyatakan sebelum hasilnya dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan respons untuk kompresor pada dudukan yang dimodelkan sebagai sistem satu derajat kebebasan dengan redaman viskos.</p>
  <h4>Poin bahasan</h4><p>['Model menganggap massa kompresor kaku dan gerak utama terjadi pada satu arah.', 'Kekakuan dan redaman dianggap linear serta tidak berubah selama amplitudo getaran yang dianalisis.</p>
  <h4>Definisi &amp; notasi</h4><p>['m adalah massa efektif kompresor dalam kg.', 'k adalah kekakuan dudukan dalam N/m.', 'c adalah koefisien redaman ekuivalen dalam N·s/m.', 'ω adalah frekuensi sudut gaya eksitasi dalam rad/s.']</p>
  <h4>Rumus &amp; prosedur</h4><p>['mẍ + cẋ + kx = F₀ sin(ωt)', 'ω_n = √(k/m)', 'ζ = c/(2√(km))', 'Q = 1/(2ζ)']</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor bermassa efektif 80 kg dipasang pada dudukan dengan k = 320 000 N/m dan c = 800 N·s/m. Frekuensi alaminya ω_n = √(320 000/80) ≈ 63,25 rad/s. Rasio redamannya ζ = 800/[2√(320 000 × 80)] ≈ 0,1265, sehingga Q ≈ 1/(2 × 0,1265) ≈ 3,95.</p>
  <h4>Batas Cakupan</h4><p>Persamaan tidak mencakup kelonggaran sambungan, kontak nonlinier, kopling antarsumbu, atau perubahan kekakuan dan redaman akibat temperatur.</p>
  <h4>Keterkaitan</h4><p>Persamaan model memberikan dasar untuk urutan perhitungan pada subbab D dan membantu menilai kecocokan asumsi saat membaca grafik pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>['Memasukkan frekuensi dalam Hz ke persamaan yang mensyaratkan ω dalam rad/s tanpa konversi.', 'Menggunakan c katalog sebagai nilai sistem tanpa memastikan bahwa satuan dan arah geraknya sama.']</p>
  <p><strong>Sumber:</strong> Thomson & Dahleh (1998) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>D. Batas Keberlakuan Angka Redaman Katalog untuk Rakitan Nyata: Prosedur Hitung Langkah demi Langkah</h3></summary>
  <p><strong>Catatan:</strong> Gesekan kering pada luncuran meja mesin dapat diubah menjadi redaman viskos ekuivalen untuk satu kondisi gerak tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung redaman ekuivalen Coulomb dari gaya gesek dan gerak harmonik meja mesin.</p>
  <h4>Poin bahasan</h4><p>['Tentukan koefisien gesek μ dan gaya normal N pada bidang luncur.', 'Ukur amplitudo perpindahan X dan frekuensi sudut ω pada kondisi operasi yang ditinjau.</p>
  <h4>Definisi &amp; notasi</h4><p>['μ adalah koefisien gesek tanpa satuan.', 'N adalah gaya normal dalam newton.', 'X adalah amplitudo perpindahan dalam meter.', 'c_eq adalah koefisien redaman viskos ekuivalen dalam N·s/m.']</p>
  <h4>Rumus &amp; prosedur</h4><p>['c_eq = 4μN/(πωX)']</p>
  <h4>Contoh &amp; latihan</h4><p>Pada luncuran meja mesin, μ = 0,15, N = 40 N, ω = 20 rad/s, dan X = 0,01 m. Gaya gesek Coulomb adalah μN = 6 N. Redaman ekuivalennya c_eq = 4 × 0,15 × 40/(π × 20 × 0,01) = 24/0,6283 ≈ 38,20 N·s/m.</p>
  <h4>Batas Cakupan</h4><p>Nilai c_eq berubah jika amplitudo atau frekuensi berubah dan tidak menggambarkan perilaku saat terjadi stick-slip, pelumasan berubah, atau kontak terputus.</p>
  <h4>Keterkaitan</h4><p>Prosedur ini menerapkan prinsip pemilihan model dari subbab C dan menghasilkan parameter ekuivalen yang dapat dibandingkan secara hati-hati dengan data katalog.</p>
  <h4>Kesalahan umum</h4><p>['Menganggap c_eq tetap ketika amplitudo gerak meja berubah.', 'Menggunakan nilai gaya normal yang tidak sesuai dengan beban aktual pada bidang luncur.']</p>
  <p><strong>Sumber:</strong> Kelly (2012) Bab 2-3</p>
  </details>
  <details>
  <summary><h3>E. Batas Keberlakuan Angka Redaman Katalog untuk Rakitan Nyata: Pembacaan Tabel dan Grafik Standar</h3></summary>
  <p><strong>Catatan:</strong> Lebar puncak resonansi dari uji rangka pompa memberi perkiraan redaman, selama puncaknya terisolasi dan redamannya kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca faktor redaman dari frekuensi setengah daya pada kurva respons frekuensi rangka pompa.</p>
  <h4>Poin bahasan</h4><p>['Identifikasi frekuensi resonansi f_n dan dua frekuensi di sekitar puncak yang menunjukkan tingkat setengah daya.', 'Hitung lebar pita Δf dari selisih kedua frekuensi tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>['f₁ dan f₂ adalah frekuensi batas bawah dan atas pada titik setengah daya.', 'Δf adalah lebar pita, yaitu f₂ − f₁.', 'Metode lebar pita setengah daya memberikan estimasi rasio redaman untuk resonansi yang terpisah dengan jelas.']</p>
  <h4>Rumus &amp; prosedur</h4><p>['ζ ≈ Δω/(2ω_n)', 'ζ ≈ Δf/(2f_n)', 'Q ≈ 1/(2ζ)', 'M_max ≈ Q']</p>
  <h4>Contoh &amp; latihan</h4><p>Grafik respons rangka pompa menunjukkan f_n = 30 Hz, f₁ = 28,5 Hz, dan f₂ = 31,5 Hz pada titik setengah daya. Lebar pita Δf = 31,5 − 28,5 = 3 Hz. Rasio redaman diperkirakan ζ ≈ 3/(2 × 30) = 0,05. Maka Q ≈ 1/(2 × 0,05) = 10 dan magnifikasi maksimum untuk model satu derajat kebebasan dengan redaman kecil diperkirakan M_max ≈ Q ≈ 10.</p>
  <h4>Batas Cakupan</h4><p>Estimasi lebar pita kurang andal apabila puncak berdekatan, respons dipengaruhi banyak mode, atau tingkat derau menyulitkan penentuan titik setengah daya.</p>
  <h4>Keterkaitan</h4><p>Hasil pembacaan grafik dapat digunakan untuk menguji kewajaran nilai redaman katalog dan keputusan desain pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>['Menghitung Δf sebagai jumlah f₁ dan f₂, bukan selisihnya.', 'Menerapkan M_max ≈ Q tanpa memeriksa bahwa model dan kondisi redaman kecil sesuai.']</p>
  <p><strong>Sumber:</strong> ISO 2041:2018</p>
  </details>
</details>
