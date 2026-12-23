<h1>Film yang Menyelamatkan: Hidrodinamik dan Elasto-Hidrodinamik</h1>

<h2>Daftar Bab Buku 76</h2>

<p><strong>Batas Cakupan:</strong> Pembentukan film pelumasan fluida: persamaan Reynolds tingkat pengantar, solusi hidrodinamik untuk bantalan luncur dan bantalan jurnal (fokus pada pembentukan film dan distribusi tekanan; prosedur memilih ukuran bantalan, menghitung beban, dan memilih rasio L/D menjadi cakupan Buku 06), tebal film minimum, parameter Sommerfeld, kurva Stribeck, serta konsep pelumasan elasto-hidrodinamik (EHL) pada kontak garis dan titik. Pelumasan grease dan grading NLGI menjadi cakupan Buku 75, sedangkan mekanisme keausan dan persamaan Archard menjadi cakupan Buku 77.</p>

<h2>Sumber Rujukan Primer</h2>
<ul>
  <li>Hamrock, B. J., Schmid, S. R., &amp; Jacobson, B. O. (2004). <em>Fundamentals of Fluid Film Lubrication</em> (2nd ed.). CRC Press. ISBN 978-0-8247-5371-9.</li>
  <li>Stachowiak, G. W., &amp; Batchelor, A. W. (2014). <em>Engineering Tribology</em> (4th ed.). Butterworth-Heinemann. ISBN 978-0-12-397047-3.</li>
  <li>Hutchings, I., &amp; Shipway, P. (2017). <em>Tribology: Friction and Wear of Engineering Materials</em> (2nd ed.). Butterworth-Heinemann. ISBN 978-0-08-100910-9.</li>
</ul>

<details>
<summary><h2>Bab 1: Rezim Pelumasan dan Kurva Stribeck</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tiga rezim pelumasan, makna kurva Stribeck, hubungan gesekan dengan ketebalan film, serta penggunaan parameter ketebalan film spesifik λ. Pembahasan berfungsi sebagai dasar untuk memahami pembentukan film fluida pada bab berikutnya; perancangan ukuran bantalan, perhitungan kapasitas beban, dan pemilihan rasio L/D berada di luar cakupan bab ini.</p>
  <details>
  <summary><h3>A. Tiga rezim utama pelumasan: batas, campuran, dan film fluida penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan rezim pelumasan berdasarkan tingkat pemisahan permukaan oleh pelumas dan kontribusi kontak antaspermukaan. Peralihan rezim dijelaskan sebagai perubahan bertahap yang dipengaruhi kondisi operasi dan sifat material.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan ciri fisik rezim batas, campuran, dan film fluida penuh. Pembaca juga mampu mengklasifikasikan kondisi pelumasan dari data ketebalan film dan kekasaran permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada rezim batas, film pelumas sangat tipis sehingga interaksi asperitas dan lapisan permukaan berperan besar dalam menopang beban serta menentukan gesekan (Stachowiak & Batchelor, 2014). Rezim campuran menggabungkan pemisahan oleh sebagian film fluida dengan kontak asperitas yang masih terjadi. Pada rezim film fluida penuh, permukaan terpisah oleh film pelumas sehingga beban terutama ditopang oleh tekanan fluida; kebocoran, pemanasan, dan kondisi masuk pelumas tetap memengaruhi kinerja (Hamrock dkk., 2004). Rezim tersebut bukan kategori yang sepenuhnya terpisah, melainkan gambaran perubahan mekanisme dominan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rezim pelumasan adalah keadaan kontak tribologis yang diklasifikasikan menurut kontribusi film fluida dan kontak asperitas. Ketebalan film minimum h_min dinyatakan dalam m atau μm, sedangkan kekasaran kuadrat rata-rata gabungan σ_gabungan dinyatakan dalam satuan yang sama. Rezim batas didominasi kontak asperitas, rezim campuran melibatkan kontak asperitas dan film, sedangkan film fluida penuh memisahkan permukaan secara dominan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan awal λ = h_min / σ_gabungan. Tentukan h_min dan kekasaran kedua permukaan dalam satuan yang sama, hitung λ, lalu gunakan sebagai indikator rezim: λ kurang dari 1 umumnya menunjukkan rezim batas, λ dari sekitar 1 sampai 3 menunjukkan rezim campuran, dan λ lebih dari sekitar 3 menunjukkan pemisahan film yang baik. Batas ini merupakan panduan praktis, bukan hukum universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: h_min = 0,40 μm dan σ_gabungan = 0,50 μm, sehingga λ = 0,40 / 0,50 = 0,80; kondisi ini mengindikasikan pelumasan batas atau campuran yang sangat awal. Sebagai pemeriksaan kondisi operasi, untuk η = 0,05 Pa·s, N = 20 s⁻¹, dan p = 1,0 × 10⁶ Pa, parameter Hersey ηN/p = (0,05 × 20)/(1,0 × 10⁶) = 1,0 × 10⁻⁶. Latihan: Tentukan nilai λ dan perkiraan rezim jika h_min = 1,2 μm dan σ_gabungan = 0,60 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi ini bersifat konseptual dan tidak menghitung kapasitas beban atau umur komponen. Mekanisme keausan terperinci dan persamaan Archard dibahas dalam Buku 77, sedangkan pelumasan grease dan grading NLGI dibahas dalam Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang pemisahan permukaan menjadi prasyarat untuk menafsirkan perubahan gesekan pada kurva Stribeck. Subbab B menghubungkan kondisi tersebut dengan parameter Hersey η·N/p.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap film fluida penuh selalu berarti gesekan nol; film tetap mengalami geser viskos. Hindari pula menetapkan rezim hanya dari jenis pelumas tanpa mempertimbangkan ketebalan film dan kekasaran.</p>
  </details>
  <details>
  <summary><h3>B. Parameter Hersey η·N/p dan interpretasi fisik kurva Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas parameter Hersey sebagai parameter operasi yang menggabungkan viskositas, kecepatan, dan tekanan. Kurva Stribeck digunakan untuk menjelaskan kecenderungan perubahan koefisien gesek ketika parameter tersebut berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung parameter Hersey dari besaran bersatuan SI dan menjelaskan kecenderungan umum kurva Stribeck. Pembaca mampu mengidentifikasi pengaruh perubahan viskositas, kecepatan, atau tekanan terhadap rezim pelumasan.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter Hersey η·N/p menggabungkan viskositas dinamis η, frekuensi putar N, dan tekanan karakteristik p; dengan satuan SI, nilainya tak berdimensi jika N dinyatakan dalam s⁻¹ (Hamrock dkk., 2004). Pada kurva Stribeck, koefisien gesek umumnya tinggi pada pelumasan batas, menurun pada rezim campuran, lalu dapat meningkat kembali akibat geser viskos pada film fluida penuh (Hutchings & Shipway, 2017). Bentuk dan letak kurva bergantung pada geometri, bahan, temperatur, kondisi suplai pelumas, serta definisi tekanan dan kecepatan yang digunakan. Karena itu, kurva merupakan alat interpretasi kecenderungan, bukan kurva universal untuk semua bantalan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Hersey H = ηN/p, dengan η sebagai viskositas dinamis dalam Pa·s, N sebagai frekuensi putar dalam s⁻¹, dan p sebagai tekanan karakteristik dalam Pa. Karena Pa·s × s⁻¹ dibagi Pa, H tak berdimensi. Jika laju putar dinyatakan sebagai n dalam putaran per menit, gunakan N = n/60 s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung N = n/60, kemudian H = ηN/p. Untuk menafsirkan kurva Stribeck, tempatkan H pada sumbu operasi yang sesuai dan amati kecenderungan koefisien gesek μ_f terhadap perubahan H; pastikan konvensi tekanan, geometri, dan kondisi pengujian konsisten sebelum membandingkan kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: η = 0,030 Pa·s, n = 600 putaran per menit, dan p = 0,60 × 10⁶ Pa. Frekuensi putar N = 600/60 = 10 s⁻¹; maka H = (0,030 × 10)/(0,60 × 10⁶) = 5,0 × 10⁻⁷. Jika kecepatan atau viskositas dinaikkan dengan besaran lain tetap, H meningkat dan kondisi cenderung bergerak menuju pembentukan film lebih tebal. Latihan: Hitung H untuk η = 0,045 Pa·s, n = 900 putaran per menit, dan p = 0,90 × 10⁶ Pa.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter Hersey tidak menentukan sendiri tekanan distribusi atau kapasitas beban bantalan; hasilnya adalah indikator perbandingan kondisi operasi. Pemilihan dimensi bantalan, beban rancang, dan rasio L/D dibahas dalam Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep rezim dari Subbab A dan menyediakan kerangka untuk memahami perubahan gesekan. Subbab C memperinci kaitan antara koefisien gesek, ketebalan film minimum, dan kekasaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memasukkan putaran per menit langsung sebagai s⁻¹ tanpa membagi dengan 60. Periksa pula bahwa tekanan dinyatakan dalam Pa dan viskositas merupakan viskositas dinamis dalam Pa·s.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan koefisien gesek terhadap ketebalan film minimum dan kekasaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana perubahan ketebalan film dan kekasaran permukaan berkaitan dengan kontak asperitas serta geser viskos. Hubungan tersebut ditafsirkan bersama, bukan sebagai ketergantungan tunggal yang berlaku untuk semua sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kecenderungan koefisien gesek ketika ketebalan film berubah relatif terhadap kekasaran. Pembaca mampu menghitung tegangan geser viskos dengan pendekatan film sederhana dan menyatakan keterbatasan pendekatan tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Saat film makin tipis relatif terhadap kekasaran, kontak asperitas dapat meningkat dan kontribusinya terhadap gesekan menjadi lebih besar; saat pemisahan fluida membaik, gesekan kontak dapat berkurang (Stachowiak & Batchelor, 2014). Dalam film fluida penuh, geser viskos tetap menghasilkan gaya hambat, yang pada pendekatan Couette sederhana meningkat seiring viskositas dan kecepatan serta menurun seiring ketebalan film. Karena itu, koefisien gesek dapat mencapai nilai minimum dan kemudian meningkat kembali pada kondisi film penuh (Hamrock dkk., 2004). Kekasaran, temperatur, aditif, dan geometri mengubah kecenderungan tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien gesek μ_f adalah nisbah gaya tangensial terhadap gaya normal dan tak berdimensi. Tegangan geser τ dinyatakan dalam Pa; viskositas dinamis η dalam Pa·s; kecepatan relatif U dalam m/s; dan ketebalan film h dalam m. Pada model Couette, τ = ηU/h dengan asumsi fluida Newtonian, aliran laminar, dan gradien kecepatan linier.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perkiraan geser Couette, hitung τ = ηU/h. Gaya geser pada luas A adalah F_t = τA, dengan A dalam m² dan F_t dalam N. Koefisien gesek dapat diperkirakan dari μ_f = F_t/F_n hanya jika gaya normal F_n dan seluruh komponen gaya geser yang relevan diketahui; jangan menyamakan tegangan geser dengan koefisien gesek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: η = 0,040 Pa·s, U = 0,50 m/s, dan h = 2,0 μm = 2,0 × 10⁻⁶ m. Tegangan geser τ = (0,040 × 0,50)/(2,0 × 10⁻⁶) = 1,0 × 10⁴ Pa. Untuk A = 0,010 m², gaya geser F_t = 1,0 × 10⁴ × 0,010 = 100 N. Latihan: Hitung τ dan F_t untuk η = 0,025 Pa·s, U = 0,80 m/s, h = 4,0 μm, dan A = 0,0050 m².</p>
  <h4>Batas Cakupan</h4>
  <p>Model Couette pada contoh mengabaikan gradien tekanan, perubahan viskositas akibat temperatur, dan deformasi permukaan. Perhitungan distribusi tekanan hidrodinamik yang lebih lengkap dibahas pada bab berikutnya, sedangkan keausan dibahas dalam Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan kecenderungan kurva Stribeck dengan mekanika geser film. Subbab D merangkum pengaruh ketebalan dan kekasaran melalui parameter λ.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menggunakan h dalam μm tanpa mengubahnya menjadi m saat menghitung tegangan dalam Pa. Hindari pula menyimpulkan bahwa film lebih tebal selalu menurunkan gesekan, sebab geser viskos dapat meningkat atau tetap berarti.</p>
  </details>
  <details>
  <summary><h3>D. Definisi parameter ketebalan film spesifik λ = h_min / σ_gabungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan definisi operasional parameter λ dan cara menggabungkan kekasaran dua permukaan. Fokusnya adalah konsistensi satuan serta interpretasi rasio sebagai ukuran relatif pemisahan permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kekasaran gabungan dan λ dari data h_min serta kekasaran masing-masing permukaan. Pembaca mampu menjelaskan arti fisik nilai λ tanpa menganggapnya sebagai ukuran langsung koefisien gesek.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter ketebalan film spesifik didefinisikan sebagai λ = h_min/σ_gabungan, dengan h_min sebagai ketebalan film minimum dan σ_gabungan sebagai kekasaran kuadrat rata-rata gabungan kedua permukaan (Hamrock dkk., 2004). Jika kekasaran dilaporkan sebagai nilai RMS, penggabungan lazim dilakukan dengan akar jumlah kuadrat kedua nilai. Nilai λ membandingkan skala pemisahan film dengan skala kekasaran, sehingga merupakan besaran tak berdimensi. Hasilnya bergantung pada mutu pengukuran, panjang evaluasi kekasaran, serta lokasi h_min yang dipakai.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>λ adalah rasio tak berdimensi antara h_min dalam m atau μm dan σ_gabungan dalam satuan panjang yang sama. Untuk kekasaran RMS permukaan 1 dan 2, σ_gabungan = √(σ₁² + σ₂²), dengan σ₁ dan σ₂ dalam m atau μm. Simbol σ di sini menyatakan kekasaran RMS, bukan tegangan mekanis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah atau pertahankan seluruh panjang dalam satuan yang sama. Hitung σ_gabungan = √(σ₁² + σ₂²), lalu hitung λ = h_min/σ_gabungan. Periksa bahwa hasil λ tidak berdimensi dan bahwa h_min merupakan nilai minimum film, bukan ketebalan nominal atau celah rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: σ₁ = 0,20 μm, σ₂ = 0,30 μm, dan h_min = 0,90 μm. Kekasaran gabungan σ_gabungan = √(0,20² + 0,30²) μm = √0,13 μm = 0,361 μm; maka λ = 0,90/0,361 = 2,49, atau sekitar 2,5. Nilai ini menunjukkan pemisahan menengah relatif terhadap kekasaran. Latihan: Hitung σ_gabungan dan λ jika σ₁ = 0,15 μm, σ₂ = 0,25 μm, dan h_min = 1,00 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter λ merupakan indikator geometris dan tidak menggantikan pengukuran gesekan, temperatur, atau tekanan. Penentuan h_min dari solusi bantalan secara terperinci berada pada pembahasan hidrodinamik berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Definisi λ menggunakan konsep ketebalan film dan kekasaran yang dibahas pada Subbab C. Subbab E memakai nilai ini untuk merumuskan kriteria praktis peralihan rezim.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menjumlahkan σ₁ dan σ₂ secara langsung, padahal untuk kekasaran RMS digunakan akar jumlah kuadrat. Pastikan kedua kekasaran dan h_min memakai satuan yang sama sebelum pembagian.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria praktis peralihan rezim pelumasan berdasarkan nilai λ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan rentang λ sebagai panduan praktis untuk memperkirakan rezim pelumasan. Kriteria tersebut dipadukan dengan pemeriksaan kewajaran aliran dan gaya angkat agar hasil tidak ditafsirkan di luar asumsi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan kondisi pelumasan berdasarkan λ dengan menyebutkan ketidakpastian batas klasifikasinya. Pembaca mampu melakukan pemeriksaan numerik dasar terhadap bilangan Reynolds dan gaya angkat dari tekanan rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Sebagai aturan praktis, λ kurang dari 1 sering dikaitkan dengan pelumasan batas, λ sekitar 1 sampai 3 dengan pelumasan campuran, dan λ lebih dari 3 dengan pemisahan film yang relatif baik (Hutchings & Shipway, 2017). Ambang tersebut tidak bersifat mutlak karena distribusi tekanan, arah aliran, deformasi, dan sifat permukaan turut memengaruhi kontak. Pemeriksaan bilangan Reynolds dapat membantu menilai konsistensi asumsi aliran laminar, tetapi kriteria kritisnya bergantung pada geometri dan kondisi batas. Perkiraan gaya angkat dari tekanan rata-rata hanya sah jika luas proyeksi dan distribusi tekanan yang digunakan didefinisikan dengan jelas (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds film Re = ρUh/η adalah bilangan tak berdimensi, dengan ρ dalam kg/m³, U dalam m/s, h dalam m, dan η dalam Pa·s. Gaya angkat perkiraan F = p_rata-rata A dalam N, dengan tekanan p_rata-rata dalam Pa dan luas proyeksi A dalam m². λ tetap didefinisikan sebagai h_min/σ_gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung λ lebih dahulu dan klasifikasikan secara indikatif menggunakan rentang praktis. Untuk pemeriksaan aliran, hitung Re = ρUh/η menggunakan skala panjang film yang sesuai. Untuk estimasi gaya angkat sederhana, hitung F = p_rata-rata A; jika tekanan tidak seragam, integrasikan distribusi tekanan pada luas yang relevan alih-alih menganggapnya seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ρ = 850 kg/m³, U = 2,0 m/s, h = 20 μm = 20 × 10⁻⁶ m, dan η = 0,030 Pa·s, diperoleh Re = (850 × 2,0 × 20 × 10⁻⁶)/0,030 = 1,13. Untuk p_rata-rata = 0,80 × 10⁶ Pa dan A = 0,010 m², gaya angkat perkiraan F = 0,80 × 10⁶ × 0,010 = 8,0 × 10³ N. Jika h_min = 0,90 μm dan σ_gabungan = 0,30 μm, λ = 3,0, tepat pada batas panduan antara campuran dan film yang relatif baik. Latihan: Hitung Re untuk ρ = 900 kg/m³, U = 1,5 m/s, h = 15 μm, dan η = 0,045 Pa·s; klasifikasikan λ = 0,75 sebagai perkiraan rezim.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi berdasarkan λ dan perhitungan gaya di sini bersifat pengantar, bukan prosedur desain bantalan atau prediksi lengkap kinerja. Persamaan Reynolds tingkat pengantar dan solusi pembentukan tekanan dibahas pada bab berikutnya; pemilihan ukuran, beban rancang, dan rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum parameter dan kecenderungan yang diperkenalkan pada Subbab A sampai D. Pemeriksaan λ menjadi landasan konseptual untuk mempelajari pembentukan film hidrodinamik dan kemudian konsep pelumasan elasto-hidrodinamik pada kontak garis dan titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memperlakukan ambang λ sebagai batas pasti atau menganggap bilangan Reynolds kecil sendirian membuktikan kemampuan bantalan menopang beban. Nyatakan asumsi tekanan dan luas saat menghitung gaya, serta gunakan distribusi tekanan apabila tersedia.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Sifat Fisik Fluida Pelumas: Viskositas, Tekanan, dan Temperatur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat fluida yang menentukan kemampuannya membentuk dan mempertahankan film pelumasan: viskositas, pengaruh temperatur dan tekanan, perilaku geser, serta sifat termal. Pembahasan memberi dasar untuk memahami persamaan Reynolds dan distribusi tekanan pada bab berikutnya, tanpa mencakup pemilihan ukuran bantalan, pelumasan grease, atau mekanisme keausan.</p>
  <details>
  <summary><h3>A. Viskositas dinamik (Pa·s) versus viskositas kinematik (m²/s dan cSt)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ukuran resistansi fluida terhadap geser dari ukuran viskositas yang dinormalkan terhadap densitas. Konversi satuan dan dampaknya terhadap pembentukan film dibahas melalui contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonversi viskositas dinamik menjadi viskositas kinematik dan sebaliknya dengan menggunakan densitas pada temperatur yang sama. Pembaca juga dapat menafsirkan hubungan viskositas dengan tegangan geser dan kemampuan film memisahkan permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Viskositas dinamik μ menyatakan resistansi fluida terhadap deformasi geser, sedangkan viskositas kinematik ν adalah viskositas dinamik dibagi densitas ρ. Satu cSt sama dengan 1 mm²/s atau 10⁻⁶ m²/s, sehingga nilai cSt perlu dikalikan 10⁻⁶ sebelum digunakan dalam perhitungan SI. Sebagai contoh, μ = 0,045 Pa·s dan ρ = 900 kg/m³ menghasilkan ν = 5,0 × 10⁻⁵ m²/s atau 50 cSt; pada laju geser 1.000 s⁻¹, fluida Newtonian tersebut memiliki tegangan geser 45 Pa. Hubungan sifat fluida ini dengan pembentukan film dan persamaan pelumasan dibahas dalam konteks teori film fluida (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas dinamik μ adalah koefisien pada hubungan tegangan geser dan laju geser untuk fluida Newtonian; satuannya Pa·s. Viskositas kinematik ν didefinisikan sebagai μ/ρ, dengan satuan m²/s; densitas ρ bersatuan kg/m³. Konversi 1 cSt = 10⁻⁶ m²/s berlaku untuk nilai viskositas, bukan densitas. Besaran ini dinilai pada kondisi temperatur dan tekanan yang dinyatakan; simbol λ untuk rasio ketebalan film terhadap kekasaran gabungan hanya diperkenalkan sebagai penghubung ke pembahasan pelumasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ν = μ/ρ dan μ = ρν. Untuk mengubah cSt menjadi m²/s, kalikan nilai cSt dengan 10⁻⁶; untuk mengubah m²/s menjadi cSt, kalikan dengan 10⁶. Pada geser Newtonian, tegangan geser τ = μγ̇, dengan γ̇ dalam s⁻¹. Langkah operasional: samakan kondisi temperatur dan tekanan data, konversikan satuan ke SI, masukkan densitas, lalu periksa konsistensi satuan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diketahui μ = 0,045 Pa·s dan ρ = 900 kg/m³. Maka ν = 0,045/900 = 0,000050 m²/s = 5,0 × 10⁻⁵ m²/s = 50 cSt. Jika laju geser γ̇ = 1.000 s⁻¹, maka τ = 0,045 × 1.000 = 45 Pa. Latihan: Fluida memiliki ν = 32 cSt dan ρ = 850 kg/m³; hitung μ dalam Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini menganggap densitas diketahui pada temperatur dan tekanan yang sama dengan pengukuran viskositas serta tidak membahas prosedur pemilihan ukuran bantalan. Penentuan rasio L/D dan prosedur perancangan bantalan termasuk cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Densitas yang diperlukan dalam konversi menjadi masukan penting untuk memahami pengaruh temperatur dan perpindahan panas pada Subbab E. Viskositas yang telah dinyatakan pada kondisi tertentu menjadi masukan sifat fluida untuk pembentukan film pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan cSt dengan m²/s, padahal terdapat faktor konversi 10⁻⁶. Hindari pula membagi atau mengalikan dengan densitas secara terbalik: ν = μ/ρ, sedangkan μ = ρν.</p>
  </details>
  <details>
  <summary><h3>B. Ketergantungan viskositas terhadap temperatur: persamaan Vogel dan indeks viskositas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan penurunan viskositas pelumas ketika temperatur meningkat dan penggunaan persamaan Vogel untuk menggambarkan perubahan tersebut. Indeks viskositas diperkenalkan sebagai ukuran komparatif kestabilan viskositas terhadap temperatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung viskositas pada temperatur tertentu menggunakan parameter persamaan Vogel yang diberikan. Pembaca dapat menjelaskan arti indeks viskositas dan membedakannya dari nilai viskositas pada satu temperatur.</p>
  <h4>Poin bahasan</h4>
  <p>Pada banyak pelumas cair, viskositas menurun ketika temperatur meningkat, sehingga keadaan termal perlu dinyatakan bersama nilai viskositas. Persamaan Vogel merepresentasikan hubungan tersebut dengan parameter yang ditentukan dari data fluida dan rentang temperatur pengujian. Indeks viskositas membandingkan perubahan viskositas terhadap temperatur berdasarkan prosedur dan nilai acuan standar; indeks ini bukan satuan viskositas. Hubungan temperatur, viskositas, dan performa pelumasan merupakan bagian penting analisis film fluida (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Vogel menyatakan viskositas dinamik μ sebagai fungsi temperatur T, dengan μ dalam Pa·s, T dalam °C, A sebagai faktor skala viskositas, B sebagai parameter temperatur, dan C sebagai parameter pergeseran temperatur. Untuk bentuk μ = A exp[B/(T − C)], satuan A adalah Pa·s, sedangkan B dan C dinyatakan dalam °C pada penggunaan temperatur Celsius. Indeks viskositas IV adalah bilangan tanpa satuan yang menunjukkan perubahan relatif viskositas terhadap temperatur menurut metode pembandingan standar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan μ(T) = A exp[B/(T − C)]. Pastikan T tidak sama dengan C dan gunakan satuan temperatur yang sama pada T dan C. Langkah operasional: ambil A, B, dan C yang sesuai dengan fluida, masukkan temperatur sasaran, hitung eksponen, lalu evaluasi fungsi eksponensial. Untuk indeks viskositas, gunakan viskositas pada temperatur pengujian standar dan prosedur standar yang berlaku; jangan menyimpulkan IV hanya dari satu nilai viskositas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gunakan parameter ilustratif A = 0,0001 Pa·s, B = 500 °C, C = −100 °C, dan T = 60 °C. Eksponen = 500/[60 − (−100)] = 3,125, sehingga μ = 0,0001 exp(3,125) = 0,00228 Pa·s. Latihan: Dengan A = 0,00008 Pa·s, B = 450 °C, C = −80 °C, dan T = 40 °C, hitung μ dalam Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Parameter Vogel pada contoh hanya ilustrasi dan tidak menggantikan pencocokan data pengukuran untuk pelumas tertentu. Penilaian indeks viskositas memerlukan data dan metode standar, sedangkan analisis termal lengkap kontak dibahas terbatas pada Subbab E.</p>
  <h4>Keterkaitan</h4>
  <p>Nilai viskositas yang telah dikoreksi terhadap temperatur diperlukan untuk menghitung tegangan geser dan aliran pada subbab berikutnya. Perubahan temperatur akibat gesekan juga berkaitan dengan kapasitas pembuangan panas yang dibahas di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi adalah memasukkan temperatur dalam °C ke persamaan yang parameternya telah disesuaikan untuk skala lain. Periksa definisi parameter dan satuannya sebelum menghitung serta jangan menyamakan indeks viskositas dengan viskositas dinamik.</p>
  </details>
  <details>
  <summary><h3>C. Ketergantungan viskositas terhadap tekanan: hukum eksponensial Barus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kenaikan viskositas fluida akibat tekanan dan pendekatan eksponensial Barus. Perhatian diberikan pada satuan tekanan, koefisien tekanan-viskositas, dan keterbatasan pendekatan tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung viskositas pada tekanan tertentu menggunakan hukum Barus dengan satuan yang konsisten. Pembaca dapat menjelaskan mengapa kenaikan viskositas akibat tekanan relevan pada kontak pelumasan bertekanan tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam banyak kondisi, viskositas pelumas meningkat ketika tekanan meningkat, dan hukum Barus menggambarkan perubahan itu secara eksponensial. Koefisien tekanan-viskositas αp harus digunakan dengan satuan yang konsisten dengan tekanan, sehingga hasil kali αp p tidak berdimensi. Pada tekanan kontak tinggi, perubahan viskositas memengaruhi aliran dan pembentukan film, terutama dalam pelumasan elasto-hidrodinamik. Hukum Barus merupakan model pendekatan, bukan deskripsi universal untuk semua fluida dan rentang tekanan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hukum Barus mendefinisikan viskositas dinamik μ(p) pada tekanan p relatif terhadap viskositas acuan μ₀. μ dan μ₀ bersatuan Pa·s, p bersatuan Pa, dan koefisien tekanan-viskositas αp bersatuan Pa⁻¹. Tekanan acuan serta temperatur pengukuran μ₀ harus dinyatakan karena keduanya menentukan nilai dasar perhitungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan μ(p) = μ₀ exp(αp p), dengan p sebagai kenaikan tekanan relatif terhadap tekanan acuan. Langkah operasional: ubah p ke Pa, pastikan αp dalam Pa⁻¹, hitung hasil kali αp p, kemudian kalikan μ₀ dengan nilai eksponensialnya. Periksa bahwa eksponen tidak berdimensi dan temperatur acuan tetap sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ₀ = 0,050 Pa·s, αp = 1,0 × 10⁻⁸ Pa⁻¹, dan p = 20 MPa = 20.000.000 Pa. Maka αp p = 0,20 dan μ = 0,050 exp(0,20) = 0,0611 Pa·s. Latihan: Jika μ₀ = 0,040 Pa·s, αp = 1,5 × 10⁻⁸ Pa⁻¹, dan p = 10 MPa, hitung μ(p) dalam Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Hukum Barus digunakan sebagai pendekatan dalam rentang tekanan yang sesuai dan tidak mencakup seluruh perilaku reologi fluida pada tekanan ekstrem. Analisis rinci kontak EHL garis dan titik ditempatkan pada bab khusus konsep EHL dalam buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Hasil perhitungan memberi viskositas operasional untuk pemodelan aliran film. Subbab D membedakan respons Newtonian dari non-Newtonian, sedangkan pembahasan EHL menghubungkan kenaikan viskositas dan tekanan kontak.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan numerik yang umum adalah memasukkan tekanan dalam MPa tanpa mengubah αp dari Pa⁻¹, sehingga eksponen keliru sejuta kali. Gunakan tekanan dalam Pa atau konversikan koefisien secara konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku fluida Newtonian versus non-Newtonian pada laju geser tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan hubungan linier Newtonian antara tegangan dan laju geser dari respons non-Newtonian yang berubah terhadap laju geser. Rezim geser tinggi dibahas melalui tegangan geser dan bilangan Reynolds berbasis celah sebagai besaran diagnostik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tegangan geser fluida Newtonian dari viskositas dan laju geser. Pembaca dapat menghitung bilangan Reynolds berbasis celah dan mengenali bahwa model Newtonian mungkin tidak memadai pada kondisi geser tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Fluida Newtonian memiliki viskositas yang tidak berubah terhadap laju geser pada temperatur dan tekanan tertentu, sehingga tegangan geser berbanding lurus dengan laju geser. Fluida non-Newtonian dapat mengalami penurunan atau kenaikan viskositas tampak ketika laju geser berubah; pemilihan model harus didukung data reologi. Untuk aliran film, bilangan Reynolds berbasis celah dapat dipakai untuk menilai perbandingan efek inersia dan viskositas, tetapi kriteria transisi bergantung pada geometri dan kondisi aliran. Pembedaan perilaku ini penting dalam penerapan teori pelumasan teknik (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju geser γ̇ adalah perubahan kecepatan tangensial per jarak normal, bersatuan s⁻¹; tegangan geser τ bersatuan Pa. Fluida Newtonian memenuhi τ = μγ̇ dengan μ konstan pada keadaan termal dan tekanan tertentu. Bilangan Reynolds berbasis celah Reh = ρUh/μ tidak berdimensi, dengan ρ dalam kg/m³, U dalam m/s, h dalam m, dan μ dalam Pa·s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk fluida Newtonian, hitung τ = μγ̇. Untuk estimasi aliran film, hitung Reh = ρUh/μ. Langkah operasional: samakan kondisi μ dan ρ dengan kondisi aliran, ubah ketebalan celah ke meter, masukkan ke Reh, lalu evaluasi apakah asumsi aliran yang digunakan sesuai dengan geometri dan rezimnya. Model fluida non-Newtonian memerlukan hubungan tegangan-laju geser hasil pengukuran atau model reologi yang dinyatakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ = 0,020 Pa·s dan γ̇ = 1,5 × 10⁵ s⁻¹ memberikan τ = 0,020 × 1,5 × 10⁵ = 3.000 Pa. Untuk ρ = 850 kg/m³, U = 2,0 m/s, dan h = 0,00010 m, Reh = (850 × 2,0 × 0,00010)/0,020 = 8,5. Latihan: Fluida dengan μ = 0,015 Pa·s mengalami γ̇ = 8,0 × 10⁴ s⁻¹; hitung τ dalam Pa.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan contoh menganggap fluida Newtonian, sifat konstan, dan laju geser terwakili oleh gradien kecepatan sederhana. Pembahasan ini tidak menetapkan batas universal transisi aliran dan tidak membahas mekanisme keausan atau persamaan Archard, yang termasuk cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Viskositas yang digunakan dalam perhitungan harus ditentukan pada temperatur dan tekanan operasi melalui Subbab B dan C. Tegangan geser menghasilkan disipasi energi yang berkaitan dengan pembuangan panas pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menggunakan viskositas kinematik dalam rumus τ = μγ̇, padahal rumus tersebut memerlukan viskositas dinamik Pa·s. Untuk Reh, pastikan h dinyatakan dalam meter dan jangan menganggap nilai Reynolds sebagai kriteria transisi universal.</p>
  </details>
  <details>
  <summary><h3>E. Peran densitas, kalor jenis, dan konduktivitas termal dalam pembuangan panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagaimana densitas, kalor jenis, dan konduktivitas termal menentukan kapasitas fluida membawa dan melepaskan panas. Contoh kuantitatif mencakup laju aliran panas secara konduksi dan kapasitas pengangkutan panas oleh aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung laju perpindahan panas konduksi melalui lapisan fluida dan laju pengangkutan panas oleh aliran menggunakan besaran SI. Pembaca dapat menjelaskan peran berbeda densitas, kalor jenis, dan konduktivitas termal.</p>
  <h4>Poin bahasan</h4>
  <p>Densitas ρ dan kalor jenis pada tekanan tetap cp menentukan kapasitas aliran membawa panas, sedangkan konduktivitas termal k menentukan kemampuan fluida menghantarkan panas melalui gradien temperatur. Untuk aliran tunak, laju panas yang terbawa dapat diestimasi dari laju massa, kalor jenis, dan beda temperatur. Konduksi melalui lapisan datar dapat diperkirakan menggunakan hukum Fourier, dengan asumsi sifat dan gradien temperatur seragam. Pelepasan panas memengaruhi temperatur fluida dan dengan demikian viskositas serta kestabilan film pelumasan (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Densitas ρ bersatuan kg/m³, kalor jenis cp bersatuan J/(kg·K), konduktivitas termal k bersatuan W/(m·K), dan laju panas Q̇ bersatuan W. Laju aliran volume V̇ bersatuan m³/s, laju massa ṁ = ρV̇ bersatuan kg/s, serta beda temperatur ΔT dapat dinyatakan dalam K atau °C untuk selisih temperatur. Luas A bersatuan m² dan tebal lapisan L bersatuan m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk konduksi satu dimensi pada lapisan datar, gunakan Q̇ = kAΔT/L. Untuk panas yang terbawa aliran, gunakan Q̇ = ρV̇cpΔT. Langkah operasional: tetapkan mode perpindahan panas, ubah luas dan tebal ke satuan SI, gunakan beda temperatur yang sesuai, lalu hitung Q̇ dalam W. Kedua rumus merupakan estimasi sederhana dan tidak menjumlahkan mekanisme tanpa neraca energi yang jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lapisan dengan k = 0,13 W/(m·K), A = 0,020 m², ΔT = 30 °C, dan L = 0,0050 m. Laju konduksi Q̇ = 0,13 × 0,020 × 30/0,0050 = 15,6 W. Jika aliran memiliki ρ = 850 kg/m³, V̇ = 1,0 × 10⁻⁵ m³/s, cp = 2.000 J/(kg·K), dan ΔT = 10 °C, panas yang terbawa adalah 170 W. Latihan: Untuk k = 0,16 W/(m·K), A = 0,015 m², ΔT = 20 °C, dan L = 0,0040 m, hitung laju konduksi dalam W.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan contoh menganggap kondisi tunak, sifat termal konstan, dan geometri sederhana; persamaan tersebut bukan analisis termal rinci bantalan. Pembahasan tidak mencakup pemilihan ukuran bantalan, pelumasan grease atau grading NLGI yang termasuk Buku 75, maupun perhitungan keausan yang termasuk Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Temperatur yang diperkirakan dari neraca panas menentukan viskositas yang dipakai pada Subbab B dan dapat memengaruhi perilaku geser pada Subbab D. Sifat termal fluida menjadi masukan untuk memahami pembentukan film dan distribusi tekanan pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang sering terjadi adalah memasukkan tebal lapisan dalam milimeter tanpa mengubahnya menjadi meter atau memakai laju aliran volume seolah-olah laju massa. Gunakan ṁ = ρV̇ sebelum menghitung panas yang terbawa aliran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aliran Viskos Dasar dan Hukum Geser Newton</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan hubungan antara gerak fluida, gradien tekanan, dan tegangan geser sebagai dasar untuk memahami pembentukan film pelumasan. Pembahasannya dibatasi pada aliran viskos laminar di celah sederhana, superposisi aliran, rugi daya gesek, dan pemeriksaan awal menggunakan bilangan Reynolds celah. Persamaan Reynolds dan analisis bantalan dibahas pada bab berikutnya.</p>
  <details>
  <summary><h3>A. Profil kecepatan aliran Couette di antara dua pelat sejajar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas aliran yang timbul ketika satu pelat bergerak relatif terhadap pelat lain, tanpa gradien tekanan sepanjang celah. Profil kecepatan linier menjadi model dasar untuk menghubungkan viskositas dan geseran fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan profil kecepatan Couette dari kecepatan pelat dan tebal celah. Pembaca juga dapat menghitung laju alir per satuan lebar dan tegangan geser pada dinding.</p>
  <h4>Poin bahasan</h4>
  <p>Model menganggap dua pelat sejajar dipisahkan celah seragam, fluida Newtonian, aliran tunak, dan kondisi tanpa selip pada dinding. Jika pelat bawah diam dan pelat atas bergerak dengan kecepatan U, kecepatan fluida berubah linier dari nol menjadi U sepanjang koordinat y. Laju alir per satuan lebar adalah integral profil kecepatan pada celah. Model ini memperkenalkan peran viskositas dalam aliran film dan menjadi dasar pemahaman pelumasan hidrodinamik (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran Couette ialah aliran viskos yang digerakkan oleh gerak relatif dinding tanpa gradien tekanan sepanjang arah aliran. U adalah kecepatan pelat bergerak dalam m/s, h adalah tebal celah dalam m, y adalah koordinat melintasi celah dengan 0 ≤ y ≤ h dalam m, μ adalah viskositas dinamik dalam Pa·s, dan u(y) adalah kecepatan fluida dalam m/s. Profil berlaku untuk fluida Newtonian, aliran tunak, dan pelat sejajar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan pelat bawah diam dan pelat atas bergerak: u(y) = U y / h. Laju alir per satuan lebar q′ = ∫₀ʰ u(y)dy = Uh/2 dalam m²/s. Tegangan geser pada kedua dinding dalam magnitudo adalah τ = μ du/dy = μU/h dalam Pa. Prosedur: masukkan U dan h untuk memperoleh profil, lalu gunakan μU/h untuk menghitung tegangan geser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat atas bergerak dengan U = 0,20 m/s, celah h = 100 μm = 1,00 × 10⁻⁴ m, dan μ = 0,030 Pa·s. Pada y = 40 μm, u = 0,20 × 40/100 = 0,080 m/s. Laju alir per satuan lebar q′ = 0,20 × 1,00 × 10⁻⁴/2 = 1,00 × 10⁻⁵ m²/s, sedangkan τ = 0,030 × 0,20/(1,00 × 10⁻⁴) = 60 Pa. Latihan: hitung u pada y = 30 μm, q′, dan τ untuk U = 0,15 m/s, h = 75 μm, dan μ = 0,024 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mengasumsikan celah seragam, temperatur dan viskositas konstan, serta tidak ada efek tepi atau selip. Pembentukan film akibat geometri baji dan distribusi tekanan bantalan diserahkan ke pembahasan persamaan Reynolds dan bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tentang kecepatan, viskositas, dan hukum geser Newton. Profil Couette menjadi salah satu komponen yang disuperposisikan dengan aliran akibat gradien tekanan pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap kecepatan rata-rata sama dengan kecepatan pelat; pada profil linier ini, kecepatan rata-ratanya U/2. Pastikan h dikonversi dari μm ke m sebelum menghitung tegangan geser.</p>
  </details>
  <details>
  <summary><h3>B. Profil kecepatan aliran Poiseuille akibat gradien tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah aliran yang digerakkan oleh perbedaan tekanan di antara dua pelat diam. Profil parabolik menjelaskan bagaimana gradien tekanan menghasilkan laju alir dan tegangan geser pada dinding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan profil kecepatan Poiseuille dari gradien tekanan, viskositas, dan tebal celah. Pembaca dapat menghitung kecepatan maksimum serta laju alir per satuan lebar.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk dua pelat diam dan celah seragam, gradien tekanan konstan menghasilkan profil kecepatan berbentuk parabola yang bernilai nol pada kedua dinding. Aliran mengarah dari tekanan tinggi ke tekanan rendah, sedangkan tanda gradien tekanan bergantung pada arah koordinat yang dipilih. Laju alir meningkat sebanding dengan pangkat tiga tebal celah, sehingga perubahan kecil pada celah dapat berdampak besar. Bentuk dasar aliran ini mendukung analisis distribusi tekanan pada film pelumasan (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran Poiseuille pada celah pelat sejajar ialah aliran laminar tunak yang digerakkan oleh gradien tekanan, dengan kedua dinding diam. x adalah koordinat arah aliran dalam m, p adalah tekanan dalam Pa, G = −dp/dx adalah gradien pendorong positif dalam Pa/m bila tekanan menurun ke arah x, h adalah tebal celah dalam m, dan μ adalah viskositas dalam Pa·s. Kecepatan u dinyatakan dalam m/s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk G konstan, u(y) = G y(h − y)/(2μ). Kecepatan maksimum berada di y = h/2, yaitu u maks = Gh²/(8μ). Laju alir per satuan lebar q′ = Gh³/(12μ) dalam m²/s. Jika penurunan tekanan Δp terjadi sepanjang L, gunakan G = Δp/L. Prosedur: hitung G, masukkan ke profil atau rumus laju alir, lalu periksa satuan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Δp = 1.200 Pa sepanjang L = 0,10 m, h = 200 μm = 2,00 × 10⁻⁴ m, dan μ = 0,040 Pa·s. G = 1.200/0,10 = 12.000 Pa/m. Kecepatan maksimum = 12.000 × (2,00 × 10⁻⁴)²/(8 × 0,040) = 0,0015 m/s. Laju alir per satuan lebar = 12.000 × (2,00 × 10⁻⁴)³/(12 × 0,040) = 2,00 × 10⁻⁷ m²/s. Latihan: hitung kecepatan maksimum dan laju alir per satuan lebar untuk Δp = 900 Pa, L = 0,15 m, h = 150 μm, dan μ = 0,030 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Model berlaku untuk pelat diam sejajar, aliran laminar tunak, sifat fluida konstan, serta tekanan yang berubah linier sepanjang celah. Model ini tidak menentukan tekanan pada bantalan dengan geometri baji atau kebocoran tiga dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pengertian viskositas dan gradien tekanan. Profil Poiseuille dipadukan dengan profil Couette pada Subbab C untuk merepresentasikan celah dengan dinding bergerak dan tekanan yang berubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai tekanan Δp sebagai pengganti gradien G tanpa membaginya dengan panjang L. Periksa pula bahwa h dipangkatkan tiga dalam rumus laju alir, bukan dipangkatkan dua.</p>
  </details>
  <details>
  <summary><h3>C. Superposisi aliran Couette–Poiseuille dalam celah sempit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan gerak dinding dan gradien tekanan dalam satu model celah. Arah serta besar kedua pengaruh menentukan bentuk profil kecepatan dan apakah aliran bersih searah atau berlawanan dengan gerak pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun profil kecepatan gabungan dengan konvensi tanda yang konsisten. Pembaca dapat menghitung kecepatan pada posisi tertentu dan laju alir bersih per satuan lebar.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam pendekatan aliran laminar dengan sifat fluida konstan, persamaan momentum linier memungkinkan profil Couette dan Poiseuille dijumlahkan. Komponen Couette ditentukan oleh gerak dinding, sedangkan komponen Poiseuille ditentukan oleh gradien tekanan. Kedua komponen dapat saling memperkuat atau berlawanan, sehingga laju alir bersih tidak selalu searah dengan pelat. Superposisi ini merupakan gambaran pengantar untuk memahami aliran dalam film pelumasan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aliran Couette–Poiseuille ialah gabungan aliran akibat gerak dinding dan akibat gradien tekanan dalam celah. U adalah kecepatan dinding atas dalam m/s, y adalah koordinat dari dinding bawah dalam m, h adalah tebal celah dalam m, G = −dp/dx adalah gradien pendorong dalam Pa/m, dan μ adalah viskositas dalam Pa·s. Tanda U dan G harus ditetapkan terhadap arah x yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dinding bawah diam dan dinding atas bergerak searah x: u(y) = Uy/h + Gy(h − y)/(2μ). Laju alir bersih per satuan lebar q′ = Uh/2 + Gh³/(12μ). Prosedur: hitung masing-masing komponen, jumlahkan dengan tanda sesuai arah, lalu evaluasi u pada y yang diminta. Jika komponen berlawanan arah, gunakan tanda negatif untuk komponen yang melawan arah x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U = 0,10 m/s, h = 100 μm = 1,00 × 10⁻⁴ m, μ = 0,020 Pa·s, dan G = 1.000 Pa/m. Pada y = 50 μm, komponen Couette = 0,10 × 0,5 = 0,050 m/s, sedangkan komponen tekanan = 1.000 × 5,00 × 10⁻⁵ × 5,00 × 10⁻⁵/(2 × 0,020) = 0,0000625 m/s. Jadi u = 0,0500625 m/s. Laju alir bersih per satuan lebar = 0,10 × 1,00 × 10⁻⁴/2 + 1.000 × (1,00 × 10⁻⁴)³/(12 × 0,020) = 5,0042 × 10⁻⁶ m²/s. Latihan: hitung u pada y = 40 μm dan q′ untuk U = 0,08 m/s, h = 120 μm, μ = 0,025 Pa·s, dan G = 2.000 Pa/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Superposisi ini mengasumsikan celah sejajar dan seragam, aliran tunak laminar, fluida Newtonian, serta tidak ada variasi sifat fluida. Efek baji, deformasi permukaan, dan penentuan distribusi tekanan bantalan berada di luar model subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah penguasaan profil Couette pada Subbab A dan Poiseuille pada Subbab B. Hasil profil gabungan menyediakan dasar untuk menghitung geseran dan daya pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menjumlahkan magnitudo komponen tanpa memperhatikan arah gradien tekanan. Tetapkan arah x terlebih dahulu dan gunakan G = −dp/dx agar tanda aliran konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung tegangan geser fluida dan rugi daya gesek viskos</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan gradien kecepatan dengan tegangan geser, gaya pada permukaan, dan daya yang hilang akibat gesekan viskos. Contoh berfokus pada pelat bergerak dalam celah dengan profil Couette.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tegangan geser, gaya gesek, dan daya mekanis yang diperlukan untuk menggerakkan pelat. Pembaca dapat membedakan tegangan geser pada aliran Couette murni dari aliran yang memiliki gradien tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Hukum geser Newton menyatakan bahwa tegangan geser sebanding dengan laju perubahan kecepatan terhadap arah normal permukaan. Pada aliran Couette dengan profil linier, tegangan geser seragam di dalam celah dan gaya gesek diperoleh dari tegangan dikalikan luas permukaan. Daya untuk mempertahankan gerak pelat sama dengan gaya gesek dikalikan kecepatan relatif. Pada aliran gabungan, gradien kecepatan dan tegangan geser dapat berubah terhadap posisi (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan geser τ adalah gaya tangensial per luas permukaan dalam Pa, μ adalah viskositas dinamik dalam Pa·s, du/dy adalah laju geser dalam s⁻¹, A adalah luas permukaan dalam m², F adalah gaya dalam N, U adalah kecepatan pelat dalam m/s, dan P adalah daya dalam W. Untuk fluida Newtonian, τ = μ du/dy; magnitudo dipakai untuk menghitung rugi daya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum Newton: τ = μ du/dy. Untuk Couette murni, τ = μU/h, F = τA, dan P = FU = τAU. Prosedur: konversi h ke m, hitung τ dalam Pa, kalikan dengan A untuk memperoleh F dalam N, lalu kalikan F dengan U untuk memperoleh P dalam W. Rumus daya ini menganggap gaya yang dihitung melawan gerak pelat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pelat seluas A = 0,020 m² bergerak dengan U = 0,30 m/s di atas permukaan diam; h = 150 μm = 1,50 × 10⁻⁴ m dan μ = 0,050 Pa·s. Tegangan geser τ = 0,050 × 0,30/(1,50 × 10⁻⁴) = 100 Pa. Gaya gesek F = 100 × 0,020 = 2,0 N. Daya P = 2,0 × 0,30 = 0,60 W. Latihan: hitung τ, F, dan P untuk A = 0,015 m², U = 0,25 m/s, h = 100 μm, dan μ = 0,032 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh mengasumsikan aliran Couette murni, kondisi tanpa selip, suhu tetap, dan tidak ada rugi mekanis selain geseran fluida. Perhitungan ini tidak mencakup pemanasan viskos yang mengubah μ atau gesekan batas antarpadatan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah profil kecepatan dan viskositas dari Subbab A sampai C. Hasil tegangan geser dan daya dapat digunakan bersama pemeriksaan rejim aliran pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghitung gaya sebagai μU/h tanpa mengalikannya dengan luas, padahal μU/h adalah tegangan geser dalam Pa. Pastikan daya dihitung sebagai gaya kali kecepatan dan hasilnya berdimensi W.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria validitas aliran laminar menggunakan bilangan Reynolds celah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan bilangan Reynolds berbasis celah untuk menilai perbandingan pengaruh inersia dan viskositas. Kriteria tersebut menjadi pemeriksaan awal, bukan batas transisi universal untuk semua konfigurasi film pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung bilangan Reynolds celah dari massa jenis, kecepatan, tebal celah, dan viskositas. Pembaca dapat menjelaskan mengapa nilai Reynolds kecil mendukung pendekatan laminar serta menyebutkan keterbatasan kriteria tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan Reynolds membandingkan pengaruh inersia dengan pengaruh viskositas dan tidak berdimensi. Untuk aliran dalam celah pelumasan, panjang karakteristik yang digunakan pada pemeriksaan pengantar ini adalah tebal celah h. Nilai Reynolds yang kecil menunjukkan dominasi viskositas, tetapi nilai kritis bergantung pada geometri, kondisi masuk, kekasaran, dan gangguan aliran. Karena itu, pemeriksaan ini tidak menggantikan validasi model aliran pada sistem nyata (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Reynolds celah Reₕ adalah bilangan tak berdimensi yang membandingkan inersia dengan viskositas, dengan Reₕ = ρUh/μ. ρ adalah massa jenis fluida dalam kg/m³, U adalah skala kecepatan dalam m/s, h adalah tebal celah dalam m, dan μ adalah viskositas dinamik dalam Pa·s. Temperatur, dalam °C, perlu dicatat karena perubahan temperatur dapat mengubah viskositas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Reₕ = ρUh/μ. Prosedur: nyatakan ρ, U, h, dan μ dalam satuan SI; hitung pembilang ρUh; bagi dengan μ; lalu bandingkan hasil dengan kriteria yang sesuai untuk geometri dan kondisi aliran. Untuk pemeriksaan pengantar, nilai Reₕ yang jauh kurang dari 1 menandakan pengaruh viskositas sangat dominan, tetapi bukan ambang transisi universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fluida dengan ρ = 850 kg/m³, U = 0,40 m/s, h = 80 μm = 8,0 × 10⁻⁵ m, dan μ = 0,034 Pa·s pada suhu 40 °C. Reₕ = 850 × 0,40 × 8,0 × 10⁻⁵/0,034 = 0,80. Nilai ini menunjukkan dominasi viskositas pada skala celah untuk kondisi tersebut, tanpa menetapkan batas transisi universal. Latihan: hitung Reₕ untuk ρ = 900 kg/m³, U = 0,25 m/s, h = 120 μm, dan μ = 0,045 Pa·s pada suhu 35 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria ini merupakan pemeriksaan skala untuk aliran sederhana dan tidak menentukan secara tunggal transisi laminar ke turbulen dalam bantalan. Pemilihan ukuran bantalan, penghitungan beban, dan pemilihan rasio L/D termasuk cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tentang massa jenis, kecepatan, tebal celah, dan viskositas. Bilangan Reynolds membantu menilai asumsi aliran laminar yang digunakan dalam pembahasan pembentukan film dan persamaan Reynolds pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan h dalam μm tanpa mengubahnya menjadi m, sehingga hasil Reynolds keliru dengan faktor satu juta. Hindari pula menyatakan satu angka Reₕ sebagai batas transisi mutlak tanpa mempertimbangkan geometri dan kondisi aliran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Asumsi Film Tipis dan Penurunan Persamaan Reynolds</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan asumsi fisik dan matematis yang diperlukan untuk menurunkan persamaan Reynolds bagi film pelumas tipis, lalu menjelaskan makna sumber tekanan di dalam persamaan tersebut. Pembahasan berfokus pada pembentukan film dan tekanan, bukan prosedur pemilihan ukuran bantalan, penghitungan kapasitas beban, atau penentuan rasio L/D, yang menjadi cakupan Buku 06.</p>
  <details>
  <summary><h3>A. Asumsi dasar pelumasan film tipis: fluida kontinu, laminar, dan tanpa slip</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan model fluida kontinu serta kondisi aliran laminar dan tanpa slip pada permukaan padat. Asumsi tersebut memungkinkan kecepatan dan tekanan dinyatakan sebagai medan yang berubah secara halus di dalam celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi asumsi yang mendasari model film tipis dan menghitung laju geser serta tegangan geser pada celah dengan aliran Couette sederhana. Pembaca juga dapat menyatakan satuan SI setiap besaran yang dihitung.</p>
  <h4>Poin bahasan</h4>
  <p>Fluida kontinu dimodelkan memiliki sifat seperti tekanan dan kecepatan yang terdefinisi pada setiap titik, dengan skala celah jauh lebih besar daripada skala molekuler. Aliran laminar berarti gerak fluida teratur dan lapisan-lapisannya tidak bercampur secara turbulen; pada kondisi tanpa slip, kecepatan fluida tepat di permukaan sama dengan kecepatan permukaan itu. Untuk fluida Newtonian, tegangan geser sebanding dengan viskositas dinamis dan laju geser. Asumsi ini merupakan dasar pendekatan film pelumasan yang dibahas dalam literatur tribologi (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h adalah tebal film, satuan m; μ adalah viskositas dinamis, satuan Pa·s; U adalah kecepatan permukaan, satuan m/s; y adalah koordinat melintang celah, satuan m; τ adalah tegangan geser, satuan Pa. Fluida Newtonian memenuhi τ = μ(∂u/∂y), dengan u sebagai komponen kecepatan dalam m/s. Kontinuum berarti skala perubahan medan jauh lebih besar daripada skala molekuler; kondisi tanpa slip berarti u pada dinding sama dengan kecepatan dinding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua permukaan sejajar yang dipisahkan celah h, dengan permukaan bawah diam dan permukaan atas bergerak berkecepatan U, profil Couette ialah u(y) = Uy/h untuk 0 ≤ y ≤ h. Laju geser seragam ialah ∂u/∂y = U/h, sedangkan besar tegangan geser ialah τ = μU/h. Prosedur: samakan satuan semua masukan ke SI, hitung U/h dalam s⁻¹, lalu kalikan dengan μ untuk memperoleh τ dalam Pa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ = 0,040 Pa·s, U = 0,20 m/s, dan h = 20 μm = 20 × 10⁻⁶ m. Laju geser = 0,20/(20 × 10⁻⁶) = 10.000 s⁻¹; tegangan geser = 0,040 × 10.000 = 400 Pa. Latihan: Untuk μ = 0,030 Pa·s, U = 0,15 m/s, dan h = 15 μm, hitung laju geser serta tegangan geser.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini mengasumsikan fluida Newtonian, permukaan padat tanpa slip, dan sifat fluida yang dapat diwakili secara kontinu. Perilaku grease dan sistem penilaian NLGI dibahas dalam Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman viskositas, kecepatan, dan celah menjadi prasyarat untuk menilai dominasi gaya viskos pada Subbab B. Profil kecepatan Couette juga menjadi bagian dari fluks yang digunakan dalam neraca massa pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan h dalam mikrometer tanpa mengubahnya ke meter, sehingga tegangan geser salah dengan faktor satu juta. Ubah dahulu 20 μm menjadi 20 × 10⁻⁶ m sebelum menghitung U/h.</p>
  </details>
  <details>
  <summary><h3>B. Pengabaian gaya inersia terhadap gaya viskos pada celah mikroskopis</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan alasan gaya viskos sering dominan dibandingkan gaya inersia dalam film pelumas yang tipis dan mengalir lambat. Bilangan Reynolds digunakan sebagai indikator awal, bukan sebagai pengganti pemeriksaan kondisi aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung bilangan Reynolds berdasarkan panjang karakteristik celah dan menjelaskan makna hasilnya bagi pendekatan aliran film tipis. Pembaca dapat membedakan indikator dominasi viskos dari syarat lengkap berlakunya persamaan Reynolds.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan skala gaya inersia dan viskos dinyatakan melalui bilangan Reynolds Re = ρUh/μ, dengan h sebagai panjang karakteristik celah. Nilai Re yang kecil menunjukkan bahwa pengaruh inersia relatif lemah dibandingkan pengaruh viskos, sehingga penyederhanaan persamaan momentum menjadi masuk akal. Pada film pelumas, ketipisan celah dan viskositas yang memadai sering mendukung kondisi tersebut, tetapi geometri, kecepatan, dan sifat fluida tetap harus diperiksa. Penggunaan pendekatan ini sejalan dengan uraian pelumasan film fluida pada rujukan tribologi (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Re adalah bilangan Reynolds tanpa satuan; ρ adalah massa jenis fluida dalam kg/m³; U adalah skala kecepatan dalam m/s; h adalah tebal celah dalam m; μ adalah viskositas dinamis dalam Pa·s. Re membandingkan skala inersia dengan skala viskos berdasarkan pilihan panjang karakteristik h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Re = ρUh/μ. Prosedur: ubah h ke meter, kalikan ρ, U, dan h, lalu bagi hasilnya dengan μ dalam Pa·s; periksa bahwa satuan pembilang dan penyebut setara sehingga hasilnya tanpa satuan. Sebagai pemeriksaan asumsi, catat bahwa Re kecil mendukung pengabaian inersia, tetapi tidak dengan sendirinya membuktikan semua asumsi film tipis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ρ = 850 kg/m³, U = 0,20 m/s, h = 20 μm = 20 × 10⁻⁶ m, dan μ = 0,040 Pa·s. Re = (850 × 0,20 × 20 × 10⁻⁶)/0,040 = 0,085; nilai ini menunjukkan skala inersia kecil dibandingkan skala viskos untuk kondisi tersebut. Latihan: Hitung Re untuk ρ = 900 kg/m³, U = 0,30 m/s, h = 30 μm, dan μ = 0,060 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Bilangan Reynolds dalam subbab ini merupakan pemeriksaan skala untuk aliran film, bukan analisis transisi turbulensi yang menyeluruh. Penentuan ukuran bantalan dan kapasitas beban berada di luar Bab 4 dan dibahas dalam Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan besaran viskositas dan kecepatan yang diperlukan untuk menghitung Re. Setelah inersia dinilai kecil, neraca massa diferensial pada Subbab C dapat dipadukan dengan pendekatan momentum viskos.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah memakai viskositas kinematik dalam m²/s pada rumus Re yang menggunakan viskositas dinamis μ dalam Pa·s. Gunakan Re = ρUh/μ, atau ubah secara konsisten ke bentuk Re = Uh/ν dengan ν = μ/ρ.</p>
  </details>
  <details>
  <summary><h3>C. Neraca massa pada elemen volume fluida diferensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan hubungan kontinuitas untuk elemen kecil film dengan mempertimbangkan perubahan massa tersimpan dan fluks yang masuk serta keluar. Bentuk neraca tersebut menjadi dasar penggabungan fluks Couette dan fluks akibat gradien tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan neraca massa dua dimensi untuk fluida inkompresibel dan menghubungkan perubahan tebal film dengan divergensi fluks. Pembaca dapat memeriksa konsistensi satuan pada setiap suku neraca.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil elemen film berukuran dx × dz dengan tebal h(x,z,t), lalu hitung fluks volume per satuan lebar qₓ dan q_z pada sisi-sisinya. Kekekalan massa menyatakan bahwa laju perubahan volume fluida di dalam elemen ditambah fluks netto yang keluar harus sama dengan nol. Untuk fluida inkompresibel, hubungan lokalnya adalah ∂h/∂t + ∂qₓ/∂x + ∂q_z/∂z = 0. Neraca ini merupakan langkah pokok dalam penurunan persamaan Reynolds (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x dan z adalah koordinat sepanjang permukaan dalam m; t adalah waktu dalam s; h adalah tebal film dalam m; qₓ dan q_z adalah fluks volume per satuan lebar dalam m²/s. Fluida inkompresibel memiliki massa jenis yang dianggap konstan, sehingga neraca massa dapat dinyatakan sebagai neraca volume.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk elemen diferensial, ∂h/∂t + ∂qₓ/∂x + ∂q_z/∂z = 0. Fluks netto arah x diperoleh dari [qₓ(x + dx) − qₓ(x)]dz, dan arah z dari [q_z(z + dz) − q_z(z)]dx; bagi neraca volume dengan dx dz, lalu ambil limit dx dan dz menuju nol. Setiap suku persamaan memiliki satuan m/s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada satu titik, ∂h/∂t = 2,0 × 10⁻⁶ m/s, ∂qₓ/∂x = −1,2 × 10⁻⁶ m/s, dan ∂q_z/∂z = −0,8 × 10⁻⁶ m/s. Jumlahnya 2,0 × 10⁻⁶ − 1,2 × 10⁻⁶ − 0,8 × 10⁻⁶ = 0 m/s, sehingga neraca massa terpenuhi. Latihan: Jika ∂h/∂t = −1,5 × 10⁻⁶ m/s dan ∂qₓ/∂x = 0,9 × 10⁻⁶ m/s, tentukan nilai ∂q_z/∂z yang memenuhi kontinuitas.</p>
  <h4>Batas Cakupan</h4>
  <p>Neraca di sini mengasumsikan fluida inkompresibel dan tidak memasukkan sumber massa, kebocoran melalui permukaan, atau perubahan massa jenis. Pembahasan rinci aliran turbulen dan model kompresibel tidak termasuk cakupan subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Bentuk kontinuitas menggunakan fluks yang dipengaruhi oleh gerak permukaan dan gradien tekanan. Subbab D memperoleh fluks tersebut dari profil kecepatan viskos dan menyusunnya menjadi persamaan Reynolds.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan suku ∂h/∂t pada celah yang berubah terhadap waktu. Pertahankan suku itu untuk kasus squeeze, meskipun pada geometri tunak nilainya memang nol.</p>
  </details>
  <details>
  <summary><h3>D. Bentuk persamaan Reynolds 2D untuk fluida inkompresibel dan isotermal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan neraca massa dengan profil kecepatan Couette dan Poiseuille untuk memperoleh persamaan Reynolds dua dimensi. Pembahasan menafsirkan bentuk umum dan satuan, bukan menyelesaikan rancangan bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan persamaan Reynolds 2D dengan konvensi tanda yang jelas serta mengidentifikasi koefisien aliran dan sumber kinematiknya. Pembaca dapat menghitung fluks Couette sederhana dan mengenali kondisi ketika gradien tekanan bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk fluida Newtonian dengan viskositas konstan, profil kecepatan dalam arah ketebalan terdiri atas kontribusi gerak permukaan dan gradien tekanan. Integrasi profil itu menghasilkan fluks Couette dan Poiseuille, yang kemudian dimasukkan ke neraca massa Subbab C. Dengan sumbu x dan z pada bidang permukaan, bentuk 2D memuat gradien tekanan pada kedua arah serta perubahan tebal film terhadap ruang dan waktu. Persamaan Reynolds merupakan model dasar pembentukan tekanan pada film pelumasan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p adalah tekanan dalam Pa; μ adalah viskositas dinamis dalam Pa·s; h adalah tebal film dalam m; U₁ dan U₂ adalah kecepatan permukaan dalam arah x, satuan m/s; t adalah waktu dalam s. Fluida isotermal dimodelkan memiliki temperatur tetap sehingga μ dianggap konstan; persamaan ini berlaku pada model film tipis dengan aliran laminar dan sifat yang dinyatakan dalam asumsi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan Ū = (U₁ + U₂)/2, persamaannya ialah ∂/∂x[(h³/(12μ))∂p/∂x] + ∂/∂z[(h³/(12μ))∂p/∂z] = Ū∂h/∂x + ∂h/∂t. Fluks arah x ialah qₓ = Ūh − (h³/(12μ))∂p/∂x. Koefisien h³/(12μ) bersatuan m³/(Pa·s); setelah dikalikan gradien tekanan dalam Pa/m, hasilnya bersatuan m²/s. Prosedur: tentukan geometri h, kecepatan permukaan, dan tekanan; susun kedua fluks; masukkan ke kontinuitas dengan tanda yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dua permukaan sejajar memiliki h = 20 μm = 20 × 10⁻⁶ m, U₁ = 0,20 m/s, U₂ = 0 m/s, dan gradien tekanan nol. Maka Ū = 0,10 m/s dan qₓ = Ūh = 0,10 × 20 × 10⁻⁶ = 2,0 × 10⁻⁶ m²/s; pada celah seragam dan tunak, persamaan Reynolds konsisten dengan tekanan konstan. Latihan: Untuk h = 30 μm, U₁ = 0,24 m/s, U₂ = 0,06 m/s, dan gradien tekanan nol, hitung Ū dan qₓ.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan tersebut mengasumsikan fluida inkompresibel, isotermal, Newtonian, aliran laminar, dan permukaan tanpa slip. Penghitungan beban bantalan, pemilihan ukuran, serta rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Persamaan Reynolds diperoleh dari asumsi Subbab A dan B serta neraca massa Subbab C. Suku ruas kanan dan kontribusi tekanan menjadi dasar penjelasan sumber tekanan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda dapat muncul jika kecepatan rata-rata permukaan atau arah gradien tekanan didefinisikan secara tidak konsisten. Tetapkan arah positif x terlebih dahulu dan gunakan fluks qₓ = Ūh − (h³/(12μ))∂p/∂x bersama kontinuitas yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Arti fisik tiga suku pembangkit tekanan: baji, peregangan, dan tekan (squeeze)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan kontribusi geometri baji, perubahan bentuk film sepanjang arah gerak, dan gerak mendekat atau menjauh pada suku sumber persamaan Reynolds. Penekanan diberikan pada arah dan skala sumber, bukan pada penyelesaian lengkap medan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan sumber baji, peregangan, dan squeeze berdasarkan bentuk matematis serta kondisi fisiknya. Pembaca dapat menghitung besar setiap sumber untuk data geometri dan gerak yang diberikan, dengan satuan m/s.</p>
  <h4>Poin bahasan</h4>
  <p>Pada bentuk persamaan Reynolds Subbab D, suku Ū∂h/∂x menyatakan sumber baji: gerak permukaan melintasi celah yang berubah dapat membangkitkan tekanan. Suku ∂h/∂t menyatakan efek squeeze ketika celah berubah terhadap waktu; penutupan celah memberi ∂h/∂t negatif dalam konvensi ini. Istilah peregangan digunakan untuk perubahan ketebalan film sepanjang arah aliran akibat perubahan geometri atau gerak permukaan, dan secara matematis tercakup dalam suku Ū∂h/∂x. Pemisahan makna ini membantu menafsirkan mekanisme pembentukan film (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ū adalah kecepatan rata-rata permukaan dalam arah x, satuan m/s; ∂h/∂x adalah kemiringan celah tanpa satuan; ∂h/∂t adalah laju perubahan tebal film dalam m/s. Suku baji dan peregangan dinyatakan oleh Ū∂h/∂x, sedangkan suku squeeze dinyatakan oleh ∂h/∂t; jumlah keduanya menjadi sumber pada ruas kanan persamaan Reynolds.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sumber total ialah S = Ū(∂h/∂x) + ∂h/∂t, bersatuan m/s. Untuk memisahkan kontribusi, hitung S_baji = Ū(∂h/∂x) dan S_squeeze = ∂h/∂t, lalu jumlahkan secara aljabar. Prosedur interpretasi: tetapkan arah x, tentukan tanda kemiringan celah dan perubahan waktu, kemudian bandingkan besar serta tanda kedua kontribusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U₁ = 0,20 m/s dan U₂ = 0 m/s sehingga Ū = 0,10 m/s; kemiringan celah ∂h/∂x = 0,010 dan laju penutupan ∂h/∂t = −2,0 × 10⁻⁶ m/s. S_baji = 0,10 × 0,010 = 1,0 × 10⁻³ m/s; S_squeeze = −2,0 × 10⁻⁶ m/s; S = 9,98 × 10⁻⁴ m/s. Latihan: Dengan U₁ = 0,12 m/s, U₂ = 0,04 m/s, ∂h/∂x = −0,005, dan ∂h/∂t = 1,0 × 10⁻⁶ m/s, hitung kedua kontribusi dan sumber total.</p>
  <h4>Batas Cakupan</h4>
  <p>Suku sumber menunjukkan kecenderungan lokal pembangkitan tekanan, tetapi tidak cukup untuk menentukan tekanan tanpa geometri lengkap dan syarat batas. Konsep EHL pada kontak garis dan titik dibahas pada bagian lain buku; mekanisme keausan serta persamaan Archard menjadi cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan persamaan Reynolds 2D dari Subbab D dan menghubungkan kemiringan celah dengan perubahan tekanan. Penafsiran sumber tersebut menjadi landasan bagi pembahasan solusi hidrodinamik bantalan dalam bab selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menganggap celah yang menutup selalu menghasilkan suku squeeze positif. Dengan definisi h sebagai jarak antarp permukaan, penutupan membuat ∂h/∂t bernilai negatif; periksa definisi sumbu dan tanda sebelum menafsirkan hasil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Mekanisme Pembangkitan Tekanan: Efek Baji (Wedge Action)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana geometri celah konvergen dan gerak relatif permukaan membangkitkan tekanan dalam film pelumas, serta mengapa tekanan tersebut dapat berkurang atau gagal menopang beban. Pembahasan mencakup analisis kualitatif dan perkiraan skala tekanan pada bantalan geser serta bantalan jurnal, bukan prosedur pemilihan ukuran bantalan.</p>
  <details>
  <summary><h3>A. Syarat geometris konvergensi celah untuk menghasilkan tekanan positif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan geometri celah yang diperlukan agar efek baji dapat membangkitkan tekanan hidrodinamik. Perhatian diberikan pada arah penyempitan celah, kesinambungan film, dan syarat batas tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi celah konvergen dari profil ketebalan film dan menentukan arah gerak yang sesuai untuk membangkitkan tekanan positif. Pembaca dapat menghitung kemiringan celah dari dua nilai tebal film.</p>
  <h4>Poin bahasan</h4>
  <p>Efek baji terjadi saat permukaan membentuk celah yang menyempit searah aliran, sehingga fluida tertarik menuju daerah yang lebih tipis dan tekanannya meningkat. Untuk model satu dimensi, tekanan positif memerlukan geometri konvergen, gerak relatif yang membawa fluida ke arah penyempitan, serta kondisi film dan batas yang memungkinkan terbentuknya tekanan. Celah divergen tidak dengan sendirinya membangkitkan tekanan positif pada solusi Reynolds sederhana; penjelasan ini mengikuti kerangka pelumasan film fluida (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal film h(x) adalah jarak lokal antara permukaan, dalam m; x adalah koordinat searah aliran, dalam m; α = −dh/dx adalah kemiringan konvergen tak berdimensi. Untuk baji linear, h masuk lebih besar daripada h keluar, sehingga α bernilai positif. Tekanan ukur p dinyatakan dalam Pa dan tekanan positif berarti p lebih besar daripada tekanan lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk baji linear, h(x) = h₁ − (h₁ − h₂)x/L, dengan 0 ≤ x ≤ L dan h₁ lebih besar daripada h₂. Kemiringan α = (h₁ − h₂)/L. Prosedur: tetapkan arah x mengikuti aliran, ukur h₁ dan h₂, lalu hitung α; α positif menunjukkan konvergensi dalam konvensi ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: h₁ = 100 μm = 1,00 × 10⁻⁴ m, h₂ = 50 μm = 5,00 × 10⁻⁵ m, dan L = 0,010 m. Maka α = (1,00 × 10⁻⁴ − 5,00 × 10⁻⁵)/0,010 = 0,005, sehingga celah konvergen. Latihan: h₁ = 80 μm, h₂ = 60 μm, dan L = 0,020 m; hitung α dan tentukan apakah celah konvergen.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri ini merupakan syarat untuk pembangkitan tekanan, bukan jaminan bahwa bantalan mampu menopang beban tertentu. Pemilihan ukuran bantalan, beban rancangan, dan rasio L/D dibahas dalam Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memahami tebal film dan arah gerak relatif dua permukaan. Hasil identifikasi geometri menjadi dasar untuk mengkaji pemasukan fluida pada Subbab B dan distribusi tekanan pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyebut celah konvergen hanya berdasarkan bentuk tanpa menetapkan arah aliran. Tetapkan dahulu arah x dan gerak permukaan, kemudian periksa tanda dh/dx dengan konvensi yang dinyatakan.</p>
  </details>
  <details>
  <summary><h3>B. Peran gerak relatif permukaan dalam menarik fluida ke dalam celah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas aliran yang timbul karena permukaan bergerak menyeret fluida ke dalam celah. Hubungan antara kecepatan permukaan, viskositas, debit, dan pembentukan tekanan diperkenalkan melalui persamaan Reynolds tingkat pengantar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan kontribusi gerak permukaan terhadap aliran film dan menghitung bilangan Reynolds film serta tegangan geser dengan data yang diberikan. Pembaca dapat membedakan aliran akibat seretan permukaan dari aliran akibat gradien tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Gerak permukaan menimbulkan aliran seretan Couette yang membawa fluida ke celah; viskositas dan geometri celah menentukan respons alirannya. Dalam pendekatan film tipis, aliran total menggabungkan kontribusi seretan dan kontribusi gradien tekanan, yang diringkas oleh persamaan Reynolds. Model ini mengasumsikan fluida Newtonian, film kontinu, dan aliran laminar; keterkaitan antara viskositas, kecepatan, serta tekanan dijelaskan dalam literatur tribologi (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U adalah kecepatan relatif permukaan, dalam m/s; μ adalah viskositas dinamik, dalam Pa·s; ρ adalah massa jenis, dalam kg/m³; h adalah tebal film, dalam m; dan Reₕ = ρUh/μ adalah bilangan Reynolds film tak berdimensi. Tegangan geser akibat seretan pada pendekatan celah seragam ialah τ = μU/h, dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua permukaan yang bergerak relatif, skala aliran seretan per satuan lebar ialah q꜀ ≈ Uh/2, dalam m²/s, jika satu permukaan bergerak dan tidak ada gradien tekanan. Hitung Reₕ = ρUh/μ dan τ = μU/h. Prosedur: samakan satuan SI, hitung Reₕ untuk menilai inersia relatif, lalu hitung τ; rumus q꜀ adalah pendekatan Couette, bukan debit total pada baji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ρ = 850 kg/m³, U = 1,0 m/s, h = 75 μm = 75 × 10⁻⁶ m, dan μ = 0,020 Pa·s. Reₕ = 850 × 1,0 × 75 × 10⁻⁶/0,020 = 3,19; τ = 0,020 × 1,0/(75 × 10⁻⁶) = 267 Pa; q꜀ ≈ 3,75 × 10⁻⁵ m²/s. Latihan: gunakan ρ = 900 kg/m³, U = 0,8 m/s, h = 50 μm, dan μ = 0,030 Pa·s untuk menghitung Reₕ dan τ.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini memakai pendekatan film tipis dan sifat fluida konstan; perubahan suhu, turbulensi, serta deformasi permukaan tidak diselesaikan di sini. Pelumasan grease dan grading NLGI termasuk cakupan Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi geometri celah pada Subbab A. Aliran seretan yang dibahas di sini menjadi masukan untuk memahami bentuk distribusi tekanan pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan q꜀ dengan debit total pada baji, karena gradien tekanan turut mengubah aliran. Pastikan viskositas dimasukkan dalam Pa·s dan tebal film dikonversi dari μm menjadi m sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>C. Analisis kualitatif distribusi tekanan pada celah konvergen dan divergen</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menafsirkan perubahan tekanan sepanjang celah serta memperkenalkan bentuk persamaan Reynolds satu dimensi untuk film dengan ketebalan berubah. Contoh menggunakan skala tekanan sebagai perkiraan, bukan solusi eksak seluruh profil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggambarkan secara kualitatif tekanan pada celah konvergen dan membedakannya dari respons celah divergen. Pembaca dapat menghitung skala tekanan dari parameter geometri, kecepatan, dan viskositas serta mengenali batas perkiraan tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Pada celah konvergen, aliran seretan dan perubahan geometri menghasilkan gradien tekanan; tekanan biasanya meningkat dari batas masuk, mencapai nilai puncak di dalam daerah bertekanan, lalu kembali ke tekanan batas. Bentuk dan letak puncak bergantung pada profil h(x) dan syarat batas, sehingga skala tekanan tidak boleh dianggap sebagai distribusi eksak. Persamaan Reynolds menghubungkan gradien tekanan dengan perubahan ketebalan film dan kecepatan permukaan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x) adalah tekanan ukur dalam Pa; U adalah kecepatan permukaan dalam m/s; μ adalah viskositas dinamik dalam Pa·s; L adalah panjang celah dalam m; Δh adalah perubahan tebal film dalam m; dan hₘ adalah tebal film acuan dalam m. Skala pₛ = 6μULΔh/hₘ³ berdimensi Pa dan digunakan untuk memperkirakan besaran tekanan, bukan menyatakan puncak eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk satu dimensi persamaan Reynolds untuk permukaan bergerak dengan kecepatan relatif U ialah d/dx(h³ dp/dx) = 6μU dh/dx, dengan asumsi keadaan tunak dan film tipis. Untuk estimasi skala, gunakan pₛ = 6μULΔh/hₘ³. Prosedur: ubah semua panjang ke m, substitusikan μ dan U dalam SI, lalu laporkan hasil sebagai skala tekanan dengan asumsi yang menyertainya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh estimasi: μ = 0,020 Pa·s, U = 1,0 m/s, L = 0,010 m, Δh = 50 μm = 5,0 × 10⁻⁵ m, dan hₘ = 75 μm = 7,5 × 10⁻⁵ m. pₛ = 6(0,020)(1,0)(0,010)(5,0 × 10⁻⁵)/(7,5 × 10⁻⁵)³ = 1,42 × 10⁵ Pa. Ini skala tekanan, bukan puncak eksak. Latihan: hitung pₛ untuk μ = 0,030 Pa·s, U = 0,5 m/s, L = 0,020 m, Δh = 40 μm, dan hₘ = 80 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi pₛ tidak menentukan profil tekanan atau gaya angkat eksak tanpa penyelesaian persamaan Reynolds dan syarat batas yang sesuai. Analisis ini juga tidak mencakup perubahan viskositas akibat kenaikan suhu dalam operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memahami geometri dan aliran seretan pada Subbab A dan B. Hasilnya menjadi dasar untuk mengenali aliran balik dan kavitasi pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah menggunakan hₘ dalam μm langsung pada penyebut pangkat tiga, sehingga hasil meleset beberapa orde besaran. Konversikan seluruh panjang ke m dan bedakan skala tekanan dari solusi profil lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Kapan efek baji gagal menopang beban akibat aliran balik atau kavitasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan keadaan ketika tekanan baji tidak membentuk distribusi positif yang memadai untuk menopang beban, khususnya akibat arah gerak yang tidak sesuai, kebocoran aliran, dan kavitasi. Hubungannya dengan kecukupan film dibahas secara konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi kondisi yang menyebabkan tekanan baji berkurang atau terputus dan menjelaskan peran kavitasi dalam membatasi tekanan. Pembaca dapat menghitung rasio lambda dari tebal film minimum dan kekasaran gabungan.</p>
  <h4>Poin bahasan</h4>
  <p>Baji gagal menghasilkan daya dukung yang memadai jika gerak tidak menarik fluida ke daerah konvergen, fluida tidak tersedia, atau aliran balik mengurangi tekanan bersih yang terbentuk. Pada daerah divergen, tekanan hasil solusi matematis dapat turun hingga mendekati tekanan kavitasi; fluida kemudian terpisah dan tekanan tidak terus mengikuti solusi tekanan negatif. Kavitasi dan kondisi film nyata perlu dibedakan dari prediksi ideal persamaan Reynolds (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p꜀ adalah tekanan batas kavitasi dalam Pa; hₘᵢₙ adalah tebal film minimum dalam m; σ₁ dan σ₂ adalah kekasaran RMS dua permukaan dalam m; σ = √(σ₁² + σ₂²) adalah kekasaran gabungan; dan λ = hₘᵢₙ/σ adalah rasio film tak berdimensi. Nilai λ membandingkan pemisahan film dengan kekasaran, tetapi tidak menetapkan sendiri daya dukung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan λ = hₘᵢₙ/√(σ₁² + σ₂²). Untuk menilai risiko kehilangan tekanan, periksa arah U terhadap konvergensi, ketersediaan suplai fluida, dan apakah hasil model memprediksi p di bawah p꜀; jika demikian, gunakan kondisi batas kavitasi alih-alih tekanan negatif fisik. Prosedur ini merupakan pemeriksaan konseptual, bukan model kavitasi lengkap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hₘᵢₙ = 2,0 μm, σ₁ = 0,40 μm, dan σ₂ = 0,30 μm. σ = √(0,40² + 0,30²) μm = 0,50 μm, sehingga λ = 2,0/0,50 = 4,0. Nilai ini menyatakan film empat kali kekasaran gabungan; kesimpulan tentang daya dukung tetap memerlukan kondisi operasi. Latihan: hₘᵢₙ = 1,5 μm, σ₁ = 0,60 μm, dan σ₂ = 0,80 μm; hitung σ dan λ.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio lambda adalah indikator perbandingan ketebalan film dan kekasaran, bukan persamaan keausan atau ukuran langsung umur komponen. Mekanisme keausan dan persamaan Archard termasuk cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memahami distribusi tekanan konvergen dan divergen pada Subbab C. Pemahaman tentang keterbatasan efek baji ini membantu membandingkan bentuk pembangkitan tekanan pada bantalan geser dan jurnal di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan membiarkan solusi Reynolds ideal menghasilkan tekanan tarik negatif tanpa meninjau kavitasi atau kondisi batas fisik. Saat menghitung λ, gunakan kekasaran gabungan RMS, bukan penjumlahan aritmetika σ₁ dan σ₂.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan pembangkitan tekanan baji pada bantalan geser dan bantalan jurnal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan sumber geometris efek baji pada bantalan geser dan bantalan jurnal. Fokusnya ialah pembentukan film serta pola tekanan secara kualitatif, bukan prosedur perancangan dimensi atau penentuan kapasitas beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan perbedaan pembentukan baji pada permukaan geser datar dan permukaan jurnal yang eksentrik. Pembaca dapat menghitung perkiraan gaya angkat dari tekanan rata-rata dan luas proyeksi serta menghubungkannya dengan kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada bantalan geser, konvergensi biasanya dibentuk oleh kemiringan permukaan atau deformasi geometris yang menghasilkan celah menyempit. Pada bantalan jurnal, eksentrisitas antara jurnal dan selubung membentuk celah dengan ketebalan yang berubah mengelilingi keliling, sehingga daerah konvergen yang bergerak membangkitkan tekanan. Perbandingan ini berfokus pada mekanisme film dan tekanan, bukan pemilihan dimensi bantalan (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>e adalah eksentrisitas pusat jurnal terhadap pusat selubung, dalam m; c adalah kelonggaran radial, dalam m; ε = e/c adalah rasio eksentrisitas tak berdimensi; D adalah diameter jurnal, dalam m; L adalah panjang bantalan, dalam m; Aₚ = LD adalah luas proyeksi, dalam m²; W adalah gaya angkat, dalam N. Untuk perkiraan seragam, W ≈ p̄Aₚ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada bantalan jurnal, rasio eksentrisitas ε = e/c dan celah berubah mengelilingi keliling sesuai posisi sudut; daerah celah konvergen bergerak bersama posisi jurnal. Pada bantalan geser, profil h(x) dapat dinyatakan langsung sepanjang arah gerak. Untuk perkiraan gaya, hitung Aₚ = LD, lalu W ≈ p̄LD. Daya gesek perkiraan ialah P = FₜU, dengan Fₜ = τA dan P dalam W; hasil ini tidak menggantikan integrasi tekanan atau geser yang sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan geser memiliki L = 0,010 m, D = 0,020 m, p̄ = 0,20 MPa = 2,0 × 10⁵ Pa, U = 1,0 m/s, dan τ = 267 Pa. Aₚ = 0,010 × 0,020 = 2,0 × 10⁻⁴ m²; W ≈ 2,0 × 10⁵ × 2,0 × 10⁻⁴ = 40 N. Jika A = 2,0 × 10⁻⁴ m², Fₜ = 267 × A = 0,0534 N dan P = 0,0534 W. Latihan: bantalan jurnal memiliki e = 40 μm dan c = 100 μm; hitung ε, lalu perkirakan W jika L = 0,015 m, D = 0,030 m, dan p̄ = 0,12 MPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkiraan gaya memakai tekanan rata-rata pada luas proyeksi dan tidak menentukan distribusi tekanan tiga dimensi, kapasitas beban, atau suhu operasi. Prosedur memilih ukuran bantalan, menghitung beban rancangan, dan memilih rasio L/D diserahkan kepada Buku 06; konsep EHL kontak garis dan titik dibahas pada bagian lain buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah memahami syarat konvergensi, aliran seretan, dan distribusi tekanan pada Subbab A sampai D. Perbandingan ini mengantar pembaca kepada kajian bantalan dan pembentukan film yang lebih lanjut tanpa mengambil alih perancangan bantalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap tekanan pada bantalan jurnal seragam di seluruh keliling atau menyamakan eksentrisitas dengan kelonggaran radial. Nyatakan rasio ε = e/c dengan jelas, dan gunakan p̄ hanya untuk perkiraan gaya, bukan sebagai profil tekanan aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Solusi Analitik Bantalan Baji Linier (Slider Bearing) 1D</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan tekanan dan daya dukung pada bantalan baji linier satu dimensi melalui persamaan Reynolds untuk fluida Newtonian, aliran laminar, dan geometri tetap. Pembahasan meliputi tekanan, gaya angkat, gesekan, pusat tekanan, serta optimasi rasio celah. Pemilihan ukuran bantalan, beban desain, dan rasio L/D berada di Buku 06; grease dan keausan dibahas di Buku 75 dan Buku 77.</p>
  <details>
  <summary><h3>A. Geometri baji linier: celah masuk h₁, celah keluar h₀, dan kemiringan m</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan koordinat, arah gerak, dan profil celah linear yang membentuk baji konvergen. Penetapan tanda kemiringan menjadi dasar penggunaan persamaan Reynolds pada subbab berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung celah lokal h(x), kemiringan m, dan rasio celah dari data geometri dalam satuan SI. Pembaca juga dapat membedakan baji konvergen yang membangkitkan tekanan dari celah sejajar.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang pelat L diukur sepanjang arah gerak, sedangkan x = 0 berada di sisi masuk dan x = L di sisi keluar. Untuk baji konvergen, celah masuk h₁ lebih besar daripada celah keluar h₀, sehingga profilnya linear. Kemiringan bertanda adalah m = (h₀ − h₁)/L dan bernilai negatif untuk baji konvergen. Model ini menganggap lebar pelat jauh lebih besar daripada tebal film sehingga perubahan tekanan melintang diabaikan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x adalah koordinat sepanjang pelat, 0 ≤ x ≤ L, dalam m; L adalah panjang pelat dalam m; h₁ dan h₀ adalah tebal film masuk dan keluar dalam m atau μm; h(x) adalah celah lokal dalam m; m adalah kemiringan tanpa satuan. U adalah kecepatan relatif permukaan dalam m/s dan μ adalah viskositas dinamis dalam Pa·s.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan h(x) = h₁ + mx = h₁ − [(h₁ − h₀)/L]x. Hitung m = (h₀ − h₁)/L, lalu periksa h(0) = h₁ dan h(L) = h₀. Rasio celah didefinisikan sebagai r = h₁/h₀.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: L = 0,10 m, h₁ = 40 μm = 0,000040 m, dan h₀ = 20 μm = 0,000020 m. Maka m = (0,000020 − 0,000040)/0,10 = −0,00020, r = 2, dan pada x = 0,050 m diperoleh h = 0,000040 − 0,00020 × 0,050 = 0,000030 m = 30 μm. Latihan: Untuk L = 0,080 m, h₁ = 36 μm, dan h₀ = 24 μm, hitung m, r, dan h pada x = 0,020 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Profil dianggap linear, permukaan kaku, dan tidak berubah terhadap waktu; deformasi elastis dibahas pada konsep EHL di bagian lain buku. Pembahasan pemilihan ukuran bantalan dan rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman satuan panjang dan kecepatan relatif permukaan. Profil h(x) dari subbab ini menjadi masukan langsung untuk integrasi persamaan Reynolds pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menukar h₁ dan h₀ sehingga tanda kemiringan serta arah baji terbalik. Verifikasi nilai h di kedua ujung pelat dan pastikan h₁ lebih besar daripada h₀ untuk kasus konvergen.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi persamaan Reynolds 1D untuk memperoleh profil tekanan p(x)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan distribusi tekanan sepanjang baji dengan mengintegrasikan persamaan Reynolds satu dimensi. Kondisi tekanan pada kedua ujung digunakan untuk menentukan konstanta integrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun persamaan Reynolds dari profil celah dan syarat batas tekanan. Pembaca dapat memperoleh p(x) melalui integrasi analitik atau kuadratur numerik yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk fluida Newtonian, aliran laminar, keadaan tunak, dan permukaan kaku, persamaan Reynolds 1D adalah d/dx[h³(dp/dx)] = 6μU dh/dx. Untuk h(x) linear, integrasi pertama menghasilkan h³ dp/dx = 6μUh + C, dengan C ditentukan dari tekanan masuk dan keluar. Dengan p(0) = p(L) = pₐ, profil tekanan diperoleh dengan mengintegrasikan dp/dx dan memenuhi kedua syarat batas. Asumsi dan bentuk persamaan ini merupakan pendekatan pengantar bagi film pelumas tipis (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x) adalah tekanan fluida dalam Pa, pₐ adalah tekanan acuan pada ujung pelat dalam Pa, C adalah konstanta integrasi, μ adalah viskositas dinamis dalam Pa·s, U adalah kecepatan relatif dalam m/s, dan h adalah tebal film dalam m. Domain koordinat ialah 0 ≤ x ≤ L.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan h(x) dari subbab A. Integrasikan persamaan h³ dp/dx = 6μUh + C sehingga p(x) = pₐ + ∫₀ˣ [6μU h(s) + C]/h(s)³ ds. Pilih C = −6μU [∫₀ᴸ h(s)⁻² ds]/[∫₀ᴸ h(s)⁻³ ds] agar ∫₀ᴸ dp/dx dx = 0. Periksa p(0) = p(L) = pₐ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk h₁ = 40 μm, h₀ = 20 μm, L = 0,10 m, μ = 0,020 Pa·s, dan U = 1,0 m/s, faktor tekanan K = 6μUL/h₀² = 30.000.000 Pa. Dengan t = h/h₀, konstanta ternormalisasi c = −4/3; tekanan relatif di lokasi t = 1,5 ialah p − pₐ = K[1/t − (2/3)/t² − 1/3] ≈ 1.111.111 Pa (1,11 MPa). Latihan: Untuk h₁ = 30 μm, h₀ = 15 μm, L = 0,080 m, μ = 0,015 Pa·s, dan U = 0,80 m/s, susun integral p(x) dan tentukan konstanta C dengan syarat tekanan ujung sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengabaikan inersia, kebocoran samping, pemanasan viskos, dan perubahan viskositas terhadap suhu. Tekanan negatif hasil solusi matematis tidak ditafsirkan sebagai tekanan tarik fluida; batas kavitasi memerlukan model tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Profil geometri dan parameter operasi dari subbab A merupakan masukan wajib. Profil tekanan yang diperoleh di sini digunakan untuk mencari tekanan puncak pada subbab C dan gaya angkat pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah menghilangkan faktor h³ atau menentukan C tanpa syarat kedua ujung. Substitusikan kembali solusi ke persamaan diferensial dan periksa kedua nilai tekanan batas.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan lokasi dan besar tekanan puncak di sepanjang panjang pelat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menentukan lokasi maksimum tekanan dari turunan profil tekanan dan menghitung nilainya. Hasilnya digunakan untuk menilai distribusi beban lokal, bukan untuk memilih dimensi bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mencari titik tekanan puncak dengan menyelesaikan dp/dx = 0 di dalam domain. Pembaca dapat menghitung tekanan puncak dan memeriksa bahwa lokasinya berada di antara kedua ujung pelat.</p>
  <h4>Poin bahasan</h4>
  <p>Titik stasioner tekanan memenuhi dp/dx = 0, sehingga dari persamaan terintegrasi berlaku 6μUh + C = 0. Untuk baji linear konvergen dengan tekanan ujung sama, titik ini berada di dalam pelat dan umumnya merupakan maksimum tekanan. Pada contoh rasio r = 2, celah di titik puncak adalah 4h₀/3 dan lokasinya x = 2L/3 dari sisi masuk. Besar tekanan harus dihitung dari profil yang memenuhi kedua syarat batas, bukan dari gradien lokal saja (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>pmax adalah tekanan maksimum dalam Pa; xp adalah koordinat tekanan maksimum dalam m; hp = h(xp) adalah celah lokal dalam m. Tekanan lebih diukur sebagai p − pₐ, dengan pₐ tekanan acuan dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari akar dp/dx = [6μUh(x) + C]/h(x)³ = 0, sehingga hp = −C/(6μU). Gunakan profil geometri untuk memperoleh xp = (hp − h₁)/m. Substitusikan xp ke rumus tekanan terintegrasi untuk menghitung pmax = p(xp), lalu periksa 0 &lt; xp &lt; L.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk data subbab B dengan r = 2, titik puncak mempunyai t = h/h₀ = 4/3, sehingga xp = L(2 − 4/3) = 0,0667 m. Tekanan puncak relatif ialah 30.000.000 × 0,041667 = 1.250.000 Pa atau 1,25 MPa. Latihan: Untuk h₁ = 45 μm, h₀ = 30 μm, L = 0,12 m, μ = 0,025 Pa·s, dan U = 1,2 m/s, tentukan lokasi tekanan puncak dengan mencari akar dp/dx = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil tekanan puncak berlaku untuk solusi satu dimensi dan tidak mencakup kavitasi, deformasi permukaan, maupun perubahan suhu. Evaluasi tegangan material dan faktor keselamatan struktur berada di luar subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan konstanta integrasi dan profil tekanan yang diperlukan. Lokasi serta besar puncak melengkapi integral tekanan untuk menentukan daya dukung pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan lokasi puncak dengan titik tengah pelat tanpa memeriksa syarat dp/dx = 0. Hindari kesalahan dengan menggunakan konstanta C hasil syarat batas dan memastikan xp berada dalam domain.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung kapasitas angkat per satuan lebar dari integral tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah distribusi tekanan menjadi kapasitas angkat per satuan lebar melalui integrasi sepanjang pelat. Nilai tersebut membedakan besaran gaya total dari beban per satuan lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengintegrasikan tekanan ukur untuk memperoleh kapasitas angkat per satuan lebar dalam N/m. Pembaca dapat menghitung gaya total untuk lebar pelat tertentu dan memeriksa konsistensi satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan ukur adalah p(x) − pₐ, sehingga kapasitas angkat per satuan lebar ialah integral tekanan ukur terhadap x. Untuk lebar pelat B, gaya angkat total sama dengan B kali kapasitas per satuan lebar. Pada baji linear dengan r = 2, solusi Reynolds memberi kapasitas per satuan lebar W′ ≈ 0,02648 K L, dengan K = 6μUL/h₀². Konvensi integral tekanan sebagai daya dukung film digunakan dalam analisis pelumasan hidrodinamik (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W′ adalah kapasitas angkat per satuan lebar dalam N/m; W adalah gaya angkat total dalam N; B adalah lebar pelat dalam m; p − pₐ adalah tekanan ukur dalam Pa. Karena Pa·m = N/m, integral sepanjang x menghasilkan satuan W′ yang benar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung W′ = ∫₀ᴸ [p(x) − pₐ] dx. Untuk pelat berlebar B, hitung W = BW′. Pada r = 2, gunakan W′ ≈ 0,02648(6μUL/h₀²)L. Pastikan tekanan yang diintegrasikan merupakan tekanan ukur, bukan tekanan absolut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan K = 30.000.000 Pa dan L = 0,10 m pada contoh sebelumnya, W′ ≈ 0,02648 × 30.000.000 × 0,10 ≈ 79.442 N/m. Untuk B = 0,050 m, W ≈ 79.442 × 0,050 ≈ 3.972 N. Latihan: Untuk r = 2, μ = 0,018 Pa·s, U = 0,90 m/s, L = 0,080 m, h₀ = 18 μm, dan B = 0,040 m, hitung W′ dan W menggunakan rumus khusus r = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus khusus numerik di atas berlaku untuk baji linear, tekanan ujung sama, dan rasio r = 2; rasio lain memerlukan integrasi profilnya sendiri. Prosedur memilih beban desain dan ukuran bantalan diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan p(x), sedangkan subbab C membantu memeriksa kewajaran distribusinya. Kapasitas angkat ini digunakan bersama analisis gesekan dan pusat tekanan pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan satuan yang lazim ialah menyebut W′ dalam N atau mengalikan lebar B dua kali. Tulis satuan pada setiap langkah: integral tekanan menghasilkan N/m, lalu perkalian dengan B menghasilkan N.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung gaya gesek permukaan dan lokasi pusat tekanan baji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung tegangan geser pada permukaan dan resultan gaya gesek, serta menentukan posisi resultan tekanan. Analisis memisahkan kontribusi geser Couette dari gradien tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tegangan geser dinding dari profil kecepatan dan mengintegrasikannya menjadi gaya gesek per satuan lebar. Pembaca dapat menentukan pusat tekanan dari momen distribusi tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam pendekatan film tipis, tegangan geser pada permukaan bergerak dapat dihitung dari τ = μU/h + (h/2)(dp/dx), dengan tanda mengikuti konvensi arah gaya. Gaya gesek per satuan lebar diperoleh dari integral tegangan geser sepanjang pelat; daya disipasi gesek ialah gaya gesek kali kecepatan relatif. Pusat tekanan adalah letak resultan distribusi tekanan ukur dan diperoleh dari rasio momen terhadap gaya angkat. Pemisahan geser Couette dan kontribusi gradien tekanan merupakan bagian dasar analisis film pelumas (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>τ(x) adalah tegangan geser dalam Pa; F′ adalah gaya gesek per satuan lebar dalam N/m; P adalah daya dalam W; xp,c adalah koordinat pusat tekanan dalam m; W′ adalah kapasitas angkat per satuan lebar dalam N/m. Semua koordinat diukur dari sisi masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung τ(x) = μU/h(x) + [h(x)/2]dp/dx. Tentukan F′ = ∫₀ᴸ τ(x) dx dengan tanda sesuai arah gaya, dan besar daya disipasi P = |F′|BU. Hitung pusat tekanan xp,c = {∫₀ᴸ x[p(x) − pₐ]dx}/W′. Periksa dimensi gaya, momen, dan daya secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sisi keluar dengan μ = 0,020 Pa·s, U = 1,0 m/s, dan h₀ = 20 μm, tegangan Couette lokal ialah μU/h₀ = 0,020/0,000020 = 1.000 Pa. Jika gradien tekanan lokal di sisi tersebut nol karena kondisi ujung, tegangan total setempat juga 1.000 Pa. Latihan: Untuk μ = 0,030 Pa·s, U = 0,75 m/s, dan h = 25 μm pada titik dengan dp/dx = 2,0 × 10⁶ Pa/m, hitung τ menggunakan persamaan di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tegangan dihitung dengan pendekatan aliran laminar Newtonian dan tidak memasukkan kekasaran, pemanasan, atau variasi viskositas. Mekanisme keausan dan persamaan Archard termasuk cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Profil tekanan dari subbab B dan kapasitas angkat dari subbab D menjadi masukan untuk pusat tekanan. Hasil gaya gesek melengkapi penilaian kinerja yang kemudian dapat dibandingkan untuk berbagai rasio celah di subbab F.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menghitung hanya μU/h dan mengabaikan suku gradien tekanan ketika dp/dx tidak nol. Untuk pusat tekanan, gunakan tekanan ukur dan momen terhadap koordinat yang sama dengan definisi x.</p>
  </details>
  <details>
  <summary><h3>F. Optimasi rasio celah h₁/h₀ untuk memaksimalkan daya dukung beban</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kapasitas angkat untuk rasio celah berbeda dengan kondisi operasi dan celah keluar yang dinyatakan secara eksplisit. Optimasi dibatasi pada model baji kaku dan tidak menggantikan pemilihan desain bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan daya dukung saat rasio celah diubah dan mengidentifikasi rasio terbaik dalam rentang yang diuji. Pembaca dapat menjelaskan bahwa hasil optimum bergantung pada besaran yang dipertahankan tetap.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio r = h₁/h₀ mengatur kekonvergenan baji dan karena itu memengaruhi tekanan serta integral daya dukung. Untuk perbandingan analitik, nyatakan dengan jelas parameter yang tetap, misalnya μ, U, L, dan h₀. Dengan kondisi tersebut, kapasitas per satuan lebar dapat ditulis W′ = (μUL²/h₀²) f(r), dengan f(r) diperoleh dari integrasi solusi Reynolds. Rasio optimum dalam satu model tidak otomatis menjadi rasio desain karena batas suhu, kavitasi, deformasi, dan geometri nyata dapat mengubah hasil (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r adalah rasio celah tanpa satuan, r = h₁/h₀; f(r) adalah fungsi daya dukung tanpa satuan; W′ adalah kapasitas angkat per satuan lebar dalam N/m. Optimasi berarti mencari nilai r yang memaksimalkan W′ pada kondisi tetap yang telah dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap nilai r, tetapkan h₁ = rh₀, susun h(x), integrasikan persamaan Reynolds dengan p(0) = p(L) = pₐ, lalu hitung W′ = ∫₀ᴸ(p − pₐ)dx. Bandingkan W′ pada rentang r yang ditetapkan atau cari akar dW′/dr = 0. Untuk r = 2, f(2) = 6 × [ln(2) − 2/3] ≈ 0,1589 sehingga W′ ≈ 0,1589μUL²/h₀².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan μ = 0,020 Pa·s, U = 1,0 m/s, L = 0,10 m, h₀ = 20 μm, dan r = 2, W′ ≈ 0,1589 × 0,020 × 1,0 × 0,10²/(0,000020)² ≈ 79.442 N/m. Nilai ini cocok dengan hasil subbab D. Latihan: Dengan μ = 0,025 Pa·s, U = 1,2 m/s, L = 0,080 m, dan h₀ = 16 μm, hitung W′ untuk r = 2, lalu bandingkan dengan W′ pada r = 1,5 setelah memperoleh f(1,5) melalui integrasi Reynolds.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi ini bersifat analitik untuk geometri baji 1D, permukaan kaku, dan kondisi batas tekanan sama; tidak menetapkan ukuran bantalan maupun rasio L/D. Pemilihan dimensi dan beban desain dibahas di Buku 06, sedangkan pelumasan grease dan grading NLGI di Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A sampai E menyediakan geometri, tekanan, daya dukung, dan besaran gesek yang diperlukan untuk membandingkan kandidat rasio. Hasil optimasi menjadi penutup analisis baji linier dan pengantar menuju solusi bantalan luncur serta bantalan jurnal dalam bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan optimasi ialah membandingkan rasio dengan h₀ atau parameter operasi yang berubah tanpa menyatakannya, sehingga hasil tidak sebanding. Tetapkan variabel yang dipertahankan tetap dan verifikasi setiap nilai daya dukung melalui integral tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Bantalan Langkah (Rayleigh Step) dan Tekstur Permukaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana perubahan bertingkat pada celah dan tekstur mikro dapat membangkitkan tekanan serta gaya angkat dalam film pelumasan. Uraiannya mencakup kesinambungan aliran, distribusi tekanan, perbandingan daya dukung, dan pengaruh geometri terhadap gesekan. Analisis dibatasi pada model pengantar film fluida, tanpa prosedur pemilihan ukuran bantalan atau pembahasan keausan.</p>
  <details>
  <summary><h3>A. Geometri celah bertingkat tunggal dan kesinambungan laju aliran di langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan model satu dimensi untuk dua bagian celah dengan ketebalan berbeda dan sambungan mendadak. Fokusnya ialah penerapan kesinambungan laju aliran serta persamaan aliran film pada kedua bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan laju aliran per satuan lebar yang sama pada kedua sisi langkah dari geometri, kecepatan, dan viskositas yang diberikan. Pembaca juga dapat mengidentifikasi asumsi yang diperlukan untuk memakai model aliran laminar.</p>
  <h4>Poin bahasan</h4>
  <p>Celah dibagi menjadi bagian hulu setebal h₁ sepanjang l₁ dan bagian hilir setebal h₂ sepanjang l₂, dengan lebar bantalan B dan gerak permukaan berkecepatan U. Untuk film Newtonian laminar, laju aliran per satuan lebar adalah q = Uh/2 − h³(dp/dx)/(12μ), sehingga nilai q pada kedua bagian harus sama pada keadaan tunak. Kontinuitas ini menghubungkan kemiringan tekanan di kedua bagian; pembalikan urutan langkah dapat mengubah tanda tekanan yang terbentuk. Model dan persamaan film dibahas sebagai pendekatan pengantar dalam (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h₁ dan h₂ adalah ketebalan film pada bagian hulu dan hilir (m); l₁ dan l₂ adalah panjang masing-masing bagian (m); B adalah lebar (m); U adalah kecepatan permukaan (m/s); μ adalah viskositas dinamik (Pa·s); p adalah tekanan (Pa); q adalah laju aliran per satuan lebar (m²/s). Domain model: aliran tunak, tak termampatkan, Newtonian, dan laminar; koordinat x sejajar arah gerak. Notasi rasio kedalaman r = h₂/h₁ tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada setiap bagian i, q = U hᵢ/2 − hᵢ³(dp/dx)ᵢ/(12μ). Prosedur: tentukan h₁, h₂, l₁, l₂, U, dan μ; samakan q pada kedua bagian; gunakan dp/dx = 12μ(Uhᵢ/2 − q)/hᵢ³; lalu integrasikan gradien tekanan pada tiap bagian dengan syarat tekanan batas yang ditetapkan. Laju volumetrik total adalah Q = Bq (m³/s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada celah seragam h = 20 μm = 2,0 × 10⁻⁵ m, U = 1,0 m/s, dan μ = 0,020 Pa·s, tanpa gradien tekanan q = Uh/2 = 1,0 × 10⁻⁵ m²/s. Untuk B = 0,010 m, Q = Bq = 1,0 × 10⁻⁷ m³/s. Dengan ρ = 850 kg/m³, bilangan Reynolds film Re = ρUh/μ = 0,85, konsisten dengan pendekatan laminar. Latihan: hitung q dan Q untuk h = 30 μm, U = 0,80 m/s, dan B = 0,020 m pada gradien tekanan nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengabaikan kebocoran samping, deformasi permukaan, perubahan viskositas akibat suhu, dan efek inersia. Penentuan ukuran bantalan dan beban rancangan diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman kesinambungan aliran menjadi prasyarat untuk memperoleh tekanan pada bantalan langkah di Subbab B. Hasilnya juga menjadi dasar membandingkan bentuk langkah dengan baji linier pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan gradien tekanan pada bagian celah berbeda, padahal yang harus kontinu adalah q. Hindari pula mencampuradukkan q dalam m²/s dengan Q dalam m³/s; konversikan melalui Q = Bq.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi tekanan segitiga pada bantalan langkah Rayleigh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk distribusi tekanan ideal pada langkah Rayleigh dengan tekanan batas nol. Pembahasan menekankan lokasi tekanan maksimum dan kaitan antara geometri, viskositas, serta gradien tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gradien tekanan pada dua bagian celah dan menentukan tekanan maksimum untuk geometri yang diberikan. Pembaca dapat menjelaskan mengapa distribusi ideal berbentuk segitiga-sepotong dan kapan bentuk tersebut tidak berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>Pada model satu dimensi dengan tekanan batas nol di kedua ujung, tekanan berubah linier pada tiap bagian celah yang ketebalannya konstan; profil keseluruhannya berupa segitiga-sepotong dengan puncak di dekat langkah. Nilai puncak diperoleh dengan mengintegrasikan gradien tekanan dan menerapkan kontinuitas q serta syarat tekanan batas, bukan dengan mengasumsikan tekanan maksimum berada tepat pada setiap geometri langkah. Orientasi permukaan bergerak dan urutan kedalaman menentukan apakah tekanan ukur yang dihasilkan positif. Asumsi dan solusi film bantalan bertingkat dibahas dalam (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x) adalah tekanan ukur (Pa), pₘₐₓ tekanan maksimum (Pa), dan xₘ lokasi puncak tekanan (m). h₁, h₂, l₁, l₂, U, μ, serta q mengikuti definisi Subbab A. Distribusi segitiga ideal berarti p berubah linier pada masing-masing bagian dan memenuhi p = 0 pada kedua batas; nilai tekanan absolut dapat berbeda jika tekanan ambien tidak nol.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap bagian, (dp/dx)ᵢ = 12μ(Uhᵢ/2 − q)/hᵢ³. Terapkan p(0) = 0, kontinuitas q, dan p(l₁ + l₂) = 0. Tekanan pada sambungan ialah pₛ = l₁(dp/dx)₁; pada bagian kedua, p(x) = pₛ + (x − l₁)(dp/dx)₂. Tentukan pₘₐₓ dari pₛ apabila gradien berubah dari positif ke negatif; gaya angkat per lebar adalah W′ = ∫p(x) dx (N/m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada profil segitiga ideal dengan panjang total 0,020 m dan puncak 1,0 kPa di tengah, luas di bawah profil adalah (1/2)(0,020 m)(1.000 Pa) = 10 N/m. Untuk B = 0,010 m, gaya angkat W = 0,10 N. Pada luas efektif 2,0 × 10⁻⁴ m², tekanan rata-rata yang setara adalah 0,10 N/(2,0 × 10⁻⁴ m²) = 500 Pa. Latihan: hitung W per satuan lebar untuk profil segitiga dengan panjang 0,030 m dan puncak 1,8 kPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Profil segitiga-sepotong merupakan idealisasi celah bertingkat dan aliran laminar tunak; efek masuk-keluar, kebocoran samping, serta kavitasi tidak dihitung. Analisis ini bukan prosedur pemilihan kapasitas beban bantalan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan persamaan aliran yang diperlukan untuk menentukan gradien tekanan. Gaya angkat dari distribusi ini digunakan sebagai dasar perbandingan dengan baji linier pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menghitung luas profil tekanan sebagai persegi panjang pₘₐₓL, yang melebihkan gaya dua kali untuk segitiga simetris. Gunakan integral atau luas segitiga dan pastikan tekanan dinyatakan dalam Pa.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan daya dukung beban bantalan langkah terhadap baji linier</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pembangkitan tekanan oleh perubahan ketebalan mendadak dengan perubahan celah yang linier. Perbandingan dilakukan berdasarkan profil tekanan, gaya angkat, dan kondisi geometri serta operasi yang setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan gaya angkat dari dua profil tekanan dengan mengintegrasikan tekanan terhadap luas. Pembaca dapat menyebutkan alasan hasil ideal tidak langsung menjadi ukuran kapasitas rancangan.</p>
  <h4>Poin bahasan</h4>
  <p>Bantalan langkah menghasilkan perubahan gradien tekanan pada diskontinuitas geometri, sedangkan baji linier menghasilkan gradien yang berubah bersama ketebalan celah. Perbandingan yang adil mensyaratkan viskositas, kecepatan, lebar, panjang, dan batas tekanan yang sama; gaya angkat dihitung dari integral tekanan, bukan hanya tekanan puncak. Geometri optimal bergantung pada rasio kedalaman dan panjang tiap bagian, sehingga tidak ada rasio keunggulan universal. Perbedaan model dan keterbatasan analisis ideal dibahas dalam (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W adalah gaya angkat total (N), p(x) tekanan ukur (Pa), B lebar (m), dan L panjang (m). Subskrip s menyatakan bantalan langkah dan w menyatakan baji linier. Rasio daya dukung Rw = Wₛ/Ww tidak berdimensi, dan hanya bermakna untuk kondisi batas serta parameter operasi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk masing-masing geometri, W = B∫₀ᴸ p(x) dx. Untuk profil segitiga dengan puncak pₘₐₓ dan panjang L, W = BpₘₐₓL/2. Untuk profil baji, tentukan p(x) dari persamaan Reynolds satu dimensi dp/dx = 6μU(dh/dx)/h³ − 12μq/h³, terapkan tekanan batas, lalu integrasikan. Hitung Rw = Wₛ/Ww setelah kedua gaya dihitung dalam N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada lebar B = 0,010 m dan panjang L = 0,020 m, profil langkah segitiga dengan puncak 1,0 kPa memberi Wₛ = BpₘₐₓL/2 = 0,10 N. Jika integral profil baji pada kondisi sama menghasilkan gaya terukur 0,080 N, rasio Rw = 0,10/0,080 = 1,25; gaya langkah pada contoh ini 25% lebih besar. Latihan: profil baji menghasilkan 0,060 N dan profil langkah 0,090 N pada B dan L yang sama; hitung Rw dan persentase perbedaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan ini mengasumsikan film penuh, permukaan kaku, viskositas konstan, dan aliran laminar. Pemilihan ukuran, beban kerja, serta rasio L/D merupakan cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B menyediakan cara menentukan gaya dari distribusi tekanan langkah. Subbab D memperluas gagasan pembangkitan tekanan dari langkah makro ke tekstur permukaan mikro.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tekanan puncak tanpa membandingkan luas profil dapat menghasilkan kesimpulan keliru tentang gaya angkat. Pastikan semua kondisi operasi dan satuan luas sama sebelum menghitung Rw.</p>
  </details>
  <details>
  <summary><h3>D. Konsep tekstur permukaan mikro (kantong dan alur) sebagai pembangkit angkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan kantong dan alur mikro sebagai variasi lokal celah yang dapat membentuk tekanan hidrodinamik. Pembahasan menekankan orientasi tekstur terhadap gerak dan batas penggunaan model film kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana tekstur mikro menghasilkan perubahan tekanan melalui variasi ketebalan film. Pembaca dapat menghitung skala sederhana Reynolds film dan membedakan panjang tekstur dari ketebalan film.</p>
  <h4>Poin bahasan</h4>
  <p>Kantong atau alur membentuk celah lokal yang berubah sepanjang arah gerak, sehingga dapat bertindak sebagai langkah atau baji mikro dan membangkitkan tekanan bila kondisi aliran mendukung. Orientasi, kedalaman, lebar, dan jarak antarfitur menentukan apakah tekstur meningkatkan gaya angkat atau justru menambah rugi geser. Model kontinu memerlukan skala fitur yang memadai dibandingkan ketebalan film dan tidak menggantikan analisis tiga dimensi ketika aliran samping dominan. Konsep tekstur dan fungsi tribologinya dijelaskan dalam (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d adalah kedalaman tekstur (m atau μm), a adalah panjang kantong atau alur sepanjang gerak (m), s adalah jarak antartekstur (m), dan h₀ adalah ketebalan film dasar (m). λ adalah rasio panjang karakteristik terhadap tinggi film, λ = a/h₀, tanpa satuan. Re = ρUh₀/μ adalah bilangan Reynolds film tanpa satuan, dengan ρ dalam kg/m³.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah analisis: ukur h₀, d, a, s, U, μ, dan ρ; bentuk profil lokal h(x) dari h₀ dan geometri tekstur; hitung Re = ρUh₀/μ serta λ = a/h₀; lalu gunakan persamaan Reynolds dengan syarat tekanan batas untuk memperoleh p(x). Gaya tekstur adalah W = B∫p(x) dx. Untuk pemeriksaan geser Couette sederhana, τ ≈ μU/h₀ (Pa), dan daya gesek P ≈ τUB L (W).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekstur memiliki a = 200 μm = 2,0 × 10⁻⁴ m dan h₀ = 20 μm = 2,0 × 10⁻⁵ m, sehingga λ = 10. Untuk U = 1,0 m/s, μ = 0,020 Pa·s, dan ρ = 850 kg/m³, Re = 0,85. Tegangan geser Couette dasar τ = μU/h₀ = 1.000 Pa. Latihan: hitung λ dan Re untuk a = 150 μm, h₀ = 25 μm, U = 0,60 m/s, μ = 0,030 Pa·s, dan ρ = 900 kg/m³.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan contoh Re dan tegangan geser hanya memeriksa skala film dasar, bukan prediksi lengkap kinerja tekstur. Interaksi asperitas, keausan, dan persamaan Archard dibahas dalam Buku 77; pelumasan grease dan grading NLGI dibahas dalam Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A dan B menyediakan dasar aliran serta tekanan untuk memahami fitur mikro. Parameter geometri mikro ini menjadi pengantar bagi pembahasan pengaruh kedalaman dan lebar terhadap gesekan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap setiap alur otomatis menghasilkan gaya angkat positif tanpa memperhatikan orientasi dan tekanan batas. Periksa rasio λ dengan satuan yang konsisten dan jangan menyamakan kedalaman tekstur d dengan ketebalan film h₀.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh rasio kedalaman dan lebar langkah terhadap efisiensi gesek</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan pengaruh relatif kedalaman dan lebar langkah terhadap tekanan, gaya angkat, dan gesekan viskos. Efisiensi dibahas sebagai kompromi kualitatif yang perlu dinilai pada kondisi operasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rasio kedalaman dan rasio panjang langkah dari data geometri. Pembaca dapat menghitung tegangan geser serta daya gesek Couette sederhana dan menjelaskan mengapa rasio geometri saja tidak menentukan efisiensi.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio kedalaman r = h₂/h₁ dan fraksi panjang f = l₁/(l₁ + l₂) mengubah aliran yang harus kontinu serta bentuk distribusi tekanan. Kedalaman yang lebih besar dapat mengubah tekanan dan gaya angkat, sedangkan bagian celah yang lebih sempit cenderung meningkatkan gradien kecepatan dan geser viskos. Efisiensi gesek tidak dapat dinilai dari gaya angkat saja; rugi daya P = FₛU perlu dipertimbangkan bersama beban dan kondisi operasi. Keterkaitan geometri, tekanan, dan gesekan dibahas dalam (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r = h₂/h₁ dan f = l₁/L, dengan L = l₁ + l₂; keduanya tanpa satuan. τ adalah tegangan geser (Pa), Fₛ gaya gesek (N), U kecepatan (m/s), dan P daya gesek (W). Dalam pendekatan Couette pada celah seragam, τ ≈ μU/h; nilai ini bukan total gesekan apabila tekanan dan geometri berubah sepanjang bantalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r dan f dari geometri; tentukan q melalui kontinuitas; hitung tekanan dari gradien lokal; integrasikan tekanan untuk W; lalu hitung geser lokal τ ≈ μU/h dan daya P ≈ τUB L untuk estimasi Couette seragam. Contoh perbandingan: pada h₁ = 20 μm dan h₂ = 40 μm, r = 2,0; pada l₁ = 6 mm dan L = 10 mm, f = 0,60. Penilaian rancangan memerlukan perhitungan tekanan dan geser untuk profil yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk μ = 0,020 Pa·s, U = 1,0 m/s, h = 20 μm, B = 0,010 m, dan L = 0,010 m, τ ≈ μU/h = 1.000 Pa. Luas geser BL = 1,0 × 10⁻⁴ m², sehingga Fₛ ≈ τBL = 0,10 N dan P ≈ FₛU = 0,10 W. Pada h = 40 μm dengan parameter lain sama, τ ≈ 500 Pa dan P ≈ 0,050 W. Latihan: hitung τ, Fₛ, dan P untuk μ = 0,025 Pa·s, U = 0,80 m/s, h = 25 μm, B = 0,015 m, dan L = 0,020 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi geser menganggap celah seragam dan hanya memuat komponen Couette; geser akibat gradien tekanan serta perubahan suhu belum dimasukkan. Pemilihan rasio L/D dan dimensi bantalan diserahkan kepada Buku 06, sedangkan keausan diserahkan kepada Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan geometri dan kesinambungan aliran dari Subbab A dengan pembangkitan tekanan pada Subbab B serta tekstur mikro pada Subbab D. Konsep film fluida yang telah dibahas menjadi landasan untuk memahami pelumasan elasto-hidrodinamik pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah memakai h dalam μm tanpa mengubahnya ke meter saat menghitung τ, sehingga hasil meleset satu juta kali. Hindari menyimpulkan efisiensi hanya dari tekanan atau gaya angkat; hitung pula daya gesek dengan satuan yang konsisten.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pelumasan Film Tekan (Squeeze Film) pada Beban Dinamis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan tekanan ketika dua permukaan berpelumas bergerak saling mendekat, persamaan Reynolds untuk gerak tekan normal, serta penerapannya pada celah cakram dan komponen mekanis. Fokusnya adalah model film tekan dan respons dinamis sederhana, bukan pemilihan ukuran bantalan atau analisis keausan. Asumsi aliran laminar, fluida Newtonian, dan geometri ideal dinyatakan secara eksplisit.</p>
  <details>
  <summary><h3>A. Mekanisme pembentukan tekanan saat dua permukaan saling mendekat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana gerak normal permukaan memaksa fluida keluar dari celah dan menimbulkan tekanan yang menahan gerak tersebut. Besarnya tekanan dipengaruhi oleh viskositas, laju pendekatan, geometri, dan tebal film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan sebab fisik timbulnya gaya film tekan dan mengidentifikasi variabel yang memperbesar atau memperkecilnya. Pembaca dapat menghitung laju pendekatan dari gaya pada geometri cakram sejajar dengan model film tekan.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika permukaan mendekat, volume celah berkurang dan fluida harus mengalir ke tepi; hambatan aliran viskos menghasilkan tekanan positif di dalam film. Untuk cakram sejajar, gaya tahan meningkat sebanding dengan viskositas dan laju pendekatan serta berbanding terbalik dengan pangkat tiga tebal film (Hamrock dkk., 2004). Sebagai ilustrasi, untuk μ = 0,050 Pa·s, R = 0,010 m, h = 50 μm, dan beban 100 N, model memberi laju pendekatan sekitar 0,00531 m/s. Tekanan film bersifat dinamis: saat laju pendekatan menjadi nol, tekanan tekan ideal dari gerak normal juga menjadi nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Squeeze film adalah lapisan fluida yang menghasilkan tekanan akibat perubahan ketebalan celah. μ ialah viskositas dinamis dalam Pa·s, h ialah tebal film dalam m, R ialah jari-jari cakram dalam m, V = −dh/dt ialah laju pendekatan dalam m/s, p ialah tekanan dalam Pa, dan F ialah gaya normal dalam N. Untuk model ideal, h &gt; 0, 0 ≤ r ≤ R, dan V ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua cakram sejajar, F = 3πμR⁴V/(2h³). Langkah operasional: ubah semua besaran ke SI, masukkan μ, R, V, dan h ke persamaan, lalu periksa bahwa hasil F bersatuan N. Jika gaya diketahui, susun ulang menjadi V = 2Fh³/(3πμR⁴).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ = 0,050 Pa·s, R = 0,010 m, h = 50 μm = 5,0 × 10⁻⁵ m, dan F = 100 N. V = 2(100)(5,0 × 10⁻⁵)³/[3π(0,050)(0,010)⁴] = 0,00531 m/s. Latihan: hitung V untuk μ = 0,080 Pa·s, R = 0,012 m, h = 60 μm, dan F = 150 N; nyatakan hasil dalam m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ini menganggap permukaan kaku, sejajar, cakram penuh, fluida Newtonian, dan aliran laminar tanpa kebocoran selain melalui tepi. Pengaruh deformasi elastis dan pemilihan dimensi bantalan tidak dihitung di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman viskositas, tekanan, dan kontinuitas aliran. Mekanisme ini menjadi dasar persamaan Reynolds untuk gerak tekan murni pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap tekanan timbul hanya karena viskositas, tanpa adanya gerak relatif yang mengubah celah. Pastikan V dihitung sebagai laju pendekatan positif dan h dikonversi dari μm ke m sebelum digunakan.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Reynolds untuk kasus kecepatan tekan normal murni</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk persamaan Reynolds untuk dua permukaan sejajar yang hanya bergerak normal, tanpa kecepatan geser tangensial. Bentuk tersebut menghubungkan perubahan tebal celah terhadap waktu dengan distribusi tekanan radial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan persamaan Reynolds untuk gerak tekan normal murni dan menerapkan kondisi batas tekanan. Pembaca dapat memeriksa kewajaran asumsi aliran laminar melalui bilangan Reynolds yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk celah seragam h(t) dan gerak normal murni, persamaan Reynolds aksisimetris menjadi 1/r · ∂/∂r[r h³(∂p/∂r)] = 12μ dh/dt, dengan tekanan acuan tepi p(R) = 0. Karena dh/dt bernilai negatif ketika celah menyempit, solusi tekan di bagian dalam celah bernilai positif (Stachowiak & Batchelor, 2014). Persamaan ini mengabaikan inersia fluida, sehingga penerapannya memerlukan aliran yang cukup didominasi viskositas. Sebagai pemeriksaan skala, untuk ρ = 850 kg/m³, U = 0,00531 m/s, h = 50 μm, dan μ = 0,050 Pa·s, Re = ρUh/μ ≈ 0,0045.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>r ialah koordinat radial dalam m, t ialah waktu dalam s, p ialah tekanan relatif terhadap tepi dalam Pa, dan dh/dt ialah laju perubahan tebal film dalam m/s. ρ ialah massa jenis dalam kg/m³, U ialah skala kecepatan dalam m/s, dan Re = ρUh/μ ialah bilangan Reynolds tak berdimensi. Domain cakram ialah 0 ≤ r ≤ R dan h(t) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Reynolds untuk celah seragam: 1/r · ∂/∂r[r h³(∂p/∂r)] = 12μ dh/dt. Gunakan syarat simetri ∂p/∂r = 0 pada r = 0 dan tekanan tepi p(R) = 0. Untuk menilai asumsi, hitung Re = ρUh/μ; nilai kecil menunjukkan bahwa inersia relatif lemah, tetapi batas penerimaan tetap bergantung pada geometri dan kondisi aliran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan ρ = 850 kg/m³, U = 0,00531 m/s, h = 5,0 × 10⁻⁵ m, dan μ = 0,050 Pa·s, Re = (850)(0,00531)(5,0 × 10⁻⁵)/0,050 = 0,00451, sehingga inersia dapat diabaikan dalam model pengantar. Latihan: hitung Re untuk ρ = 900 kg/m³, U = 0,020 m/s, h = 80 μm, dan μ = 0,030 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan ini menggunakan pendekatan film tipis dan mengabaikan inersia, turbulensi, pemanasan viskos, serta perubahan viskositas terhadap tekanan dan suhu. Analisis EHL dan deformasi permukaan bukan bagian dari penyelesaian ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini bertumpu pada mekanisme fisik di Subbab A. Penyelesaian dengan kondisi batas cakram menghasilkan distribusi parabolik yang dibahas di Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan tanda yang sering terjadi adalah memakai dh/dt positif saat celah sedang menutup, sehingga tekanan terhitung negatif. Tetapkan V = −dh/dt positif untuk gerak mendekat dan gunakan tekanan tepi sebagai acuan nol.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi tekanan parabolik pada dua pelat sejajar berbentuk cakram</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyelesaikan persamaan Reynolds untuk cakram sejajar dengan tekanan tepi atmosfer sebagai acuan. Hasilnya menunjukkan tekanan maksimum di pusat dan turun secara parabolik menuju tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tekanan pada jari-jari tertentu dan tekanan maksimum di pusat cakram. Pembaca dapat mengintegrasikan distribusi tekanan untuk mendapatkan gaya angkat film.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan V = −dh/dt, solusi tekanan untuk cakram sejajar adalah p(r) = 3μV(R² − r²)/h³, sehingga distribusinya parabolik terhadap r. Tekanan maksimum terjadi di pusat, p(0) = 3μVR²/h³, dan tekanan menjadi nol pada tepi (Hamrock dkk., 2004). Integrasi tekanan pada luas cakram menghasilkan F = 3πμR⁴V/(2h³). Untuk μ = 0,050 Pa·s, V = 0,00531 m/s, R = 0,010 m, dan h = 50 μm, tekanan pusat sekitar 6,37 × 10⁵ Pa dan gaya sekitar 100 N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(r) ialah tekanan ukur di posisi radial r dalam Pa, p(0) ialah tekanan pusat dalam Pa, dan R ialah jari-jari cakram dalam m. V ialah laju pendekatan dalam m/s, μ ialah viskositas dinamis dalam Pa·s, h ialah celah seragam dalam m, dan F ialah integral tekanan pada permukaan dalam N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan p(r) = 3μV(R² − r²)/h³. Untuk tekanan pusat, tetapkan r = 0; untuk gaya, gunakan F = ∫₀ᴿ p(r)2πr dr = 3πμR⁴V/(2h³). Pastikan satuan tekanan Pa dan gaya N serta p(R) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ = 0,050 Pa·s, V = 0,00531 m/s, R = 0,010 m, dan h = 5,0 × 10⁻⁵ m. p(0) = 3(0,050)(0,00531)(0,010)²/(5,0 × 10⁻⁵)³ = 6,37 × 10⁵ Pa; integrasi memberi F = 100 N. Latihan: hitung p(0) dan F untuk μ = 0,040 Pa·s, V = 0,0030 m/s, R = 0,0080 m, dan h = 40 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi berlaku untuk celah seragam, cakram kaku, tekanan tepi seragam, dan kondisi kuasi-tunak. Ketidakparalelan, kekasaran, deformasi elastis, dan efek tepi kompleks tidak tercakup.</p>
  <h4>Keterkaitan</h4>
  <p>Penyelesaian ini menggunakan persamaan dan kondisi batas pada Subbab B. Persamaan gaya sebagai fungsi h menjadi dasar perhitungan waktu penutupan celah pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menghilangkan faktor 2πr saat mengintegralkan tekanan, yang menghasilkan gaya keliru. Periksa bahwa tekanan nol di r = R dan maksimum di r = 0.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung waktu turun celah dari h₁ ke h₂ akibat beban konstan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan beban normal konstan dengan perubahan celah terhadap waktu pada cakram sejajar. Integrasi persamaan gaya tekan memberikan waktu yang diperlukan untuk turun dari tebal awal ke tebal akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung waktu penurunan celah dengan viskositas dan beban konstan. Pembaca dapat memeriksa bahwa hasil waktu positif ketika h₁ lebih besar daripada h₂.</p>
  <h4>Poin bahasan</h4>
  <p>Dari F = 3πμR⁴V/(2h³) dan V = −dh/dt, beban konstan menghasilkan persamaan diferensial yang dapat diintegralkan antara h₁ dan h₂. Waktu penutupan ialah t = 3πμR⁴/(4F) · (1/h₂² − 1/h₁²), dengan h₁ lebih besar daripada h₂ (Stachowiak & Batchelor, 2014). Untuk μ = 0,050 Pa·s, R = 0,010 m, F = 100 N, h₁ = 100 μm, dan h₂ = 50 μm, waktu idealnya 0,00353 s. Waktu meningkat jika viskositas atau ukuran cakram meningkat, dan menurun jika beban diperbesar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h₁ dan h₂ ialah tebal film awal dan akhir dalam m, dengan h₁ &gt; h₂ &gt; 0; t ialah waktu dalam s; F ialah beban konstan dalam N; R ialah jari-jari cakram dalam m; dan μ ialah viskositas dalam Pa·s. Persamaan menganggap parameter tersebut tidak berubah sepanjang interval.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integrasikan dh/dt = −2Fh³/(3πμR⁴) dari h₁ ke h₂ untuk memperoleh t = 3πμR⁴/(4F)(1/h₂² − 1/h₁²). Konversikan μm menjadi m, hitung selisih kebalikan kuadrat celah, lalu evaluasi waktu dalam s.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ = 0,050 Pa·s, R = 0,010 m, F = 100 N, h₁ = 1,0 × 10⁻⁴ m, dan h₂ = 5,0 × 10⁻⁵ m. t = [3π(0,050)(0,010)⁴/(4 × 100)] × [1/(5,0 × 10⁻⁵)² − 1/(1,0 × 10⁻⁴)²] = 0,00353 s. Latihan: hitung waktu untuk μ = 0,060 Pa·s, R = 0,0080 m, F = 80 N, h₁ = 120 μm, dan h₂ = 60 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil berlaku untuk beban konstan, viskositas konstan, dan cakram sejajar kaku dengan kebocoran radial ideal. Beban berubah terhadap waktu, deformasi, dan pemanasan film memerlukan model yang lebih lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan distribusi dan gaya pada Subbab C serta kondisi gerak pada Subbab B. Hasilnya membantu menjelaskan bagaimana film tekan memberi dukungan sesaat pada komponen mekanis di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang lazim ialah menukar h₁ dan h₂ sehingga waktu menjadi negatif, atau memakai μm langsung sebagai m. Pastikan h₁ lebih besar daripada h₂ dan semua panjang telah dikonversi ke meter.</p>
  </details>
  <details>
  <summary><h3>E. Peran film tekan pada bantalan piston, engkol, dan sambungan sendi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan teori film tekan dengan komponen yang mengalami beban berubah dan gerak saling mendekat. Pembahasan menekankan dukungan beban sesaat, pemisahan permukaan, dan batas model cakram ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi lokasi terjadinya efek film tekan pada piston, engkol, dan sambungan sendi. Pembaca dapat memperkirakan tekanan dan gaya film untuk geometri sederhana serta membedakan hasil model ideal dari kinerja komponen nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Pada piston, perubahan beban dan gerak aksial dapat menekan film di antara permukaan yang saling mendekat; pada sambungan engkol dan sendi, gerak osilasi dapat menimbulkan dukungan tekan sesaat di celah. Efek ini membantu mempertahankan pemisahan permukaan, tetapi besarnya bergantung pada geometri, suplai fluida, viskositas, dan riwayat gerak (Hutchings & Shipway, 2017). Sebagai contoh skala, cakram dengan μ = 0,050 Pa·s, R = 0,010 m, h = 50 μm, dan V = 0,00531 m/s menopang sekitar 100 N dengan tekanan pusat 0,637 MPa. Jika luas cakram 3,14 × 10⁻⁴ m² dan bergerak pada 0,00531 m/s, laju volume geometris perubahan celah sekitar 1,67 × 10⁻⁶ m³/s; hasil ini bukan debit suplai aktual. Untuk tegangan geser skala μV/h diperoleh 5,31 Pa, daya geser skala τAV sekitar 8,8 × 10⁻⁶ W, dan suhu operasi 40 °C hanya menjadi kondisi acuan bila viskositas 0,050 Pa·s memang berlaku pada suhu tersebut.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ialah luas efektif dalam m², τ ialah tegangan geser skala dalam Pa, Q ialah laju perubahan volume celah dalam m³/s, dan P ialah daya geser skala dalam W. Untuk cakram, A = πR² dan Q = AV; besaran-besaran ini adalah estimasi geometris, bukan ukuran langsung debit kebocoran atau rugi daya komponen nyata.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk model cakram gunakan p(0) = 3μVR²/h³ dan F = 3πμR⁴V/(2h³). Estimasi tambahan: Q = πR²V, τ ≈ μV/h, dan P ≈ τAV. Langkah: tentukan kondisi celah dan gerak, evaluasi viskositas pada suhu operasi, hitung besaran film, lalu nyatakan bahwa geometri nyata dapat mengubah hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk μ = 0,050 Pa·s, R = 0,010 m, h = 50 μm, dan V = 0,00531 m/s, diperoleh F ≈ 100 N dan p(0) ≈ 6,37 × 10⁵ Pa. A = π(0,010)² = 3,14 × 10⁻⁴ m²; Q = AV = 1,67 × 10⁻⁶ m³/s; τ ≈ μV/h = 5,31 Pa; P ≈ τAV = 8,8 × 10⁻⁶ W. Angka viskositas berlaku pada suhu yang ditetapkan, misalnya 40 °C. Latihan: untuk μ = 0,070 Pa·s, R = 0,0060 m, h = 30 μm, dan V = 0,0020 m/s, hitung gaya film dan tekanan pusat.</p>
  <h4>Batas Cakupan</h4>
  <p>Model cakram sejajar hanya memberi ilustrasi mekanisme dan bukan rancangan atau prediksi lengkap bantalan piston, engkol, maupun sendi. Prosedur memilih ukuran bantalan, menghitung kapasitas beban rancangan, dan memilih rasio L/D termasuk cakupan Buku 06; grease dan grading NLGI termasuk Buku 75, sedangkan keausan dan persamaan Archard termasuk Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah persamaan tekanan dan gaya pada Subbab C serta respons celah terhadap beban pada Subbab D. Pembahasan ini menghubungkan dasar film tekan Bab 8 dengan konsep pembentukan film hidrodinamik dan EHL dalam cakupan buku.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menyamakan Q = AV dengan debit suplai atau menganggap film tekan selalu menanggung seluruh beban komponen. Bedakan estimasi model ideal dari perilaku nyata, dan gunakan viskositas pada suhu operasi yang sesuai.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Bantalan Jurnal Hidrodinamik: Geometri dan Eksentrisitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan geometri bantalan jurnal dan hubungan antara perpindahan pusat poros, bentuk celah, serta pembentukan baji fluida. Pembahasan menyiapkan pembaca untuk memahami distribusi tekanan hidrodinamik tanpa membahas prosedur memilih ukuran bantalan, menghitung kapasitas beban secara lengkap, atau menentukan rasio L/D, yang menjadi cakupan Buku 06.</p>
  <details>
  <summary><h3>A. Geometri poros dan selongsong: jari-jari R, celah radial c, dan eksentrisitas e</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan geometri ideal bantalan jurnal dari poros berbentuk silinder dan selongsong konsentris sebagai acuan. Perbedaan posisi pusat poros dan selongsong diperkenalkan sebagai dasar untuk menyatakan eksentrisitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi R, c, dan e pada skema penampang bantalan serta membedakan celah radial dari celah diametral. Pembaca dapat menghitung celah radial dari ukuran poros dan selongsong yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Jari-jari poros dinyatakan dengan R, sedangkan jari-jari dalam selongsong dinyatakan dengan R_b; pada model celah tipis, celah radial nominal ialah c = R_b − R. Celah diametral sama dengan 2c, sehingga keduanya tidak boleh dipertukarkan dalam perhitungan. Eksentrisitas e adalah jarak antara pusat poros dan pusat selongsong, dengan 0 ≤ e kurang dari c untuk geometri yang masih memiliki celah positif di seluruh keliling. Pengertian geometri dan penyederhanaan celah tipis ini menjadi landasan analisis film pelumas (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R adalah jari-jari poros dan R_b adalah jari-jari dalam selongsong, keduanya dalam m; c adalah celah radial nominal dalam m; e adalah jarak pusat poros dari pusat selongsong dalam m. Untuk poros berdiameter d dan selongsong berdiameter dalam D, R = d/2, R_b = D/2, dan c = (D − d)/2. Model menganggap permukaan silinder kaku dan sejajar sepanjang lebar bantalan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: samakan satuan ukuran ke m; hitung R = d/2 dan R_b = D/2; lalu hitung c = R_b − R. Jika yang diketahui adalah celah diametral C_d, gunakan c = C_d/2. Periksa bahwa e kurang dari c agar film tidak menutup secara geometris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Poros berdiameter 50,00 mm berada dalam selongsong berdiameter dalam 50,10 mm. R = 50,00/2 = 25,00 mm = 0,02500 m dan R_b = 50,10/2 = 25,05 mm = 0,02505 m. Maka c = 0,00005 m = 50 μm, sedangkan celah diametralnya 100 μm. Latihan: Poros berdiameter 40,00 mm berada dalam selongsong berdiameter dalam 40,08 mm; hitung R, c dalam m, dan celah diametral dalam μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Geometri dibahas dengan penampang lingkaran ideal, tanpa deformasi termal, ketidakbulatan, atau ketidaksejajaran. Pemilihan ukuran bantalan dan toleransi desain diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca memerlukan pemahaman diameter, jari-jari, dan satuan panjang SI. Besaran c dan e menjadi masukan langsung untuk rasio eksentrisitas serta profil film pada Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan celah diametral sebagai c, sehingga hasil tebal film dan rasio eksentrisitas meleset dengan faktor dua. Hindari kesalahan ini dengan menuliskan c = (D − d)/2 sebelum memasukkan angka.</p>
  </details>
  <details>
  <summary><h3>B. Definisi rasio eksentrisitas ε = e/c dan tebal film h(θ) = c(1 + ε cos θ)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan posisi poros yang eksentrik dengan perubahan tebal film di sepanjang keliling bantalan. Konvensi sudut dan orientasi titik tebal maksimum dinyatakan secara eksplisit agar profil dapat ditafsirkan dengan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ε dari e dan c serta menentukan h pada sudut θ tertentu. Pembaca dapat memeriksa bahwa profil berada dalam rentang c(1 − ε) hingga c(1 + ε).</p>
  <h4>Poin bahasan</h4>
  <p>Rasio eksentrisitas ε = e/c menyatakan perpindahan pusat poros relatif terhadap celah radial dan tidak berdimensi. Dengan θ diukur dari garis pusat yang mengarah ke celah maksimum, profil film ideal ialah h(θ) = c(1 + ε cos θ), sehingga θ = 0° memberi celah maksimum. Untuk 0 ≤ ε kurang dari 1, nilai tebal film berkisar dari c(1 − ε) sampai c(1 + ε), sesuai geometri bantalan jurnal ideal (Stachowiak & Batchelor, 2014). Persamaan ini mengasumsikan celah kecil dibandingkan jari-jari dan tidak dengan sendirinya menentukan distribusi tekanan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ε adalah rasio eksentrisitas tanpa satuan; θ adalah koordinat sudut keliling dalam radian atau derajat; h(θ) dan c dinyatakan dalam m. Dalam konvensi ini θ = 0° berada pada arah celah maksimum, sedangkan θ = 180° berada pada arah celah minimum. Simbol μ pada subbab lain menyatakan viskositas dinamis, bukan rasio eksentrisitas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ε = e/c, lalu ubah θ ke sudut yang konsisten dengan fungsi kosinus. Evaluasi h(θ) = c(1 + ε cos θ). Pemeriksaan batas: h(0°) = c(1 + ε), h(90°) = c, dan h(180°) = c(1 − ε).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil c = 50 μm = 50 × 10⁻⁶ m dan e = 25 μm = 25 × 10⁻⁶ m. Maka ε = 25/50 = 0,50. Pada θ = 60°, h = 50[1 + 0,50 cos 60°] μm = 50(1 + 0,25) μm = 62,5 μm. Latihan: Untuk c = 40 μm dan e = 12 μm, hitung ε serta h pada θ = 120°.</p>
  <h4>Batas Cakupan</h4>
  <p>Profil tersebut merupakan pendekatan geometris untuk bantalan silindris sejajar dan tidak memasukkan deformasi permukaan atau perubahan viskositas. Pembentukan tekanan dari profil film dibahas sebagai konsep pada subbab berikutnya, sedangkan penyelesaian distribusi tekanan lengkap termasuk cakupan materi hidrodinamik lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan R, c, dan e dari Subbab A. Nilai minimum profil menjadi penghubung langsung ke Subbab C, sementara sudut θ membantu menjelaskan orientasi beban pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan mengukur θ dari arah celah minimum lalu tetap memakai tanda tambah pada kosinus tanpa mengubah konvensi. Tetapkan titik nol sudut pada gambar dan periksa nilai h di 0°, 90°, serta 180°.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan tebal film minimum h_min = c(1 − ε) dengan beban operasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan makna tebal film minimum sebagai ukuran geometris celah terkecil saat poros beroperasi eksentrik. Hubungannya dengan beban dijelaskan secara kualitatif, tanpa menggantikan analisis kapasitas beban bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung h_min dari c dan ε serta mengidentifikasi nilai ε yang sesuai dengan celah minimum yang diketahui. Pembaca dapat menjelaskan mengapa perubahan beban dapat mengubah eksentrisitas dan tebal film minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Tebal film minimum terjadi pada sisi celah terkecil dan dalam konvensi Subbab B diberikan oleh h_min = c(1 − ε). Pada bantalan hidrodinamik, beban operasi memengaruhi posisi setimbang poros; perubahan posisi itu mengubah e, ε, dan karena itu h_min. Sebagai pemeriksaan tribologis awal, rasio λ dapat dihitung dari h_min dibagi kekasaran gabungan permukaan, tetapi nilainya bukan pengganti penyelesaian tekanan atau verifikasi kondisi operasi. Analisis hubungan geometri, kondisi pelumasan, dan beban harus ditafsirkan bersama asumsi model bantalan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_min adalah tebal film terkecil dalam m; c adalah celah radial nominal dalam m; ε adalah rasio eksentrisitas; W adalah besar beban dalam N; λ adalah rasio tak berdimensi antara h_min dan kekasaran gabungan σ. Untuk kekasaran RMS poros σ₁ dan selongsong σ₂, σ = √(σ₁² + σ₂²). Beban dapat mengubah keadaan setimbang, tetapi persamaan geometri saja tidak menghasilkan nilai W yang dapat ditopang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan h_min = c(1 − ε) = c − e. Jika h_min dan c diketahui, hitung ε = 1 − h_min/c dan e = c − h_min. Untuk pemeriksaan rasio permukaan, hitung λ = h_min/σ setelah semua panjang dinyatakan dalam satuan yang sama; tentukan kapasitas beban dengan model tekanan yang sesuai, bukan dari h_min saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan c = 50 μm dan ε = 0,60, h_min = 50(1 − 0,60) = 20 μm = 20 × 10⁻⁶ m. Jika σ₁ = 0,6 μm dan σ₂ = 0,8 μm, σ = √(0,6² + 0,8²) μm = 1,0 μm, sehingga λ = 20/1,0 = 20. Angka ini hanya rasio geometris terhadap kekasaran, bukan bukti kapasitas beban tertentu. Latihan: Untuk c = 40 μm dan h_min = 10 μm, hitung ε dan e.</p>
  <h4>Batas Cakupan</h4>
  <p>Hubungan h_min dengan beban di sini bersifat kualitatif karena beban setimbang memerlukan persamaan tekanan dan kondisi batas. Pemilihan ukuran bantalan, perhitungan kapasitas beban, rasio L/D, serta evaluasi keausan Archard masing-masing berada di Buku 06 dan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai profil h(θ) dan rasio ε dari Subbab B. Tebal film minimum membantu menafsirkan posisi poros dan sudut sikap pada Subbab D, serta menjadi masukan untuk pembahasan kondisi film pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menghitung h_min = c(1 + ε), yang sebenarnya menghasilkan celah maksimum. Gunakan ε antara nol dan satu, lalu cek bahwa h_min berada di antara nol dan c.</p>
  </details>
  <details>
  <summary><h3>D. Sudut sikap (attitude angle) antara arah beban dan garis pusat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan sudut sikap sebagai orientasi garis pusat poros yang eksentrik terhadap arah beban. Konvensi arah dan tanda komponen dijelaskan agar sudut tidak tertukar dengan koordinat posisi atau sudut keliling film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan besar eksentrisitas dan sudut sikap dari komponen perpindahan pusat pada dua sumbu. Pembaca dapat membedakan sudut sikap dari sudut θ yang digunakan untuk menyatakan posisi keliling bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Sudut sikap menyatakan orientasi garis yang menghubungkan pusat selongsong dengan pusat poros terhadap arah beban, dengan definisi tanda yang harus dinyatakan pada diagram. Jika komponen perpindahan pusat adalah e_x dan e_y, besar eksentrisitas diperoleh dari e = √(e_x² + e_y²), sedangkan arah garis pusat dapat ditentukan dengan fungsi atan2. Sudut sikap tidak sama dengan θ pada profil film: θ menelusuri posisi keliling dari acuan yang ditetapkan, sedangkan sudut sikap membandingkan orientasi garis pusat dengan arah beban. Pentingnya membedakan koordinat dan arah gaya dalam analisis bantalan dibahas dalam rujukan tribologi teknik (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>e_x dan e_y adalah komponen perpindahan pusat poros dalam m pada sumbu koordinat yang ditentukan; e adalah magnitudo eksentrisitas dalam m. φ adalah sudut sikap dalam ° atau radian, diukur dari arah beban menurut konvensi gambar. W adalah vektor beban dalam N. Nilai φ bergantung pada pilihan arah positif sumbu dan pada apakah sudut dilaporkan dari arah beban atau garis yang berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sumbu dan arah vektor beban pada diagram. Hitung e = √(e_x² + e_y²), lalu arah garis pusat α = atan2(e_y, e_x); dapatkan φ sebagai selisih berarah antara α dan arah beban, dinormalisasi dalam rentang 0° sampai 360°. Jangan mengganti atan2 dengan tan⁻¹(e_y/e_x) tanpa memeriksa kuadrannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan e_x = 30 μm dan e_y = 40 μm. Maka e = √(30² + 40²) μm = 50 μm dan arah garis pusat dari sumbu x positif ialah atan2(40, 30) = 53,13°. Jika arah beban berimpit dengan sumbu x positif, sudut berarahnya 53,13° menurut konvensi tersebut; sudut sikap terhadap arah beban yang berlawanan akan berbeda 180°. Latihan: Untuk e_x = −24 μm dan e_y = 32 μm, hitung e dan arah garis pusat dari sumbu x positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi sudut sikap memerlukan konvensi koordinat yang dinyatakan, dan tidak menetapkan sendiri distribusi tekanan atau posisi setimbang. Perhitungan gaya serta pemilihan bantalan tidak dilakukan pada subbab ini dan diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman komponen vektor, eksentrisitas, dan fungsi sudut. Orientasi yang diperoleh membantu menjelaskan baji fluida pada Subbab E dan menafsirkan arah tekanan relatif terhadap beban.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah melaporkan sudut 53,13° dari atan(e_y/e_x) tanpa memeriksa kuadran, khususnya ketika e_x negatif. Gunakan atan2 dan tulis acuan serta arah beban secara eksplisit.</p>
  </details>
  <details>
  <summary><h3>E. Pembentukan baji fluida alami akibat perpindahan pusat poros</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana eksentrisitas membentuk celah konvergen yang dapat menghasilkan tekanan hidrodinamik ketika permukaan bergerak relatif dan membawa fluida. Pembahasan menghubungkan bentuk geometri dengan konsep pembentukan film tanpa menyajikan prosedur desain bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan peran celah konvergen, gerak permukaan, dan viskositas dalam pembentukan tekanan film. Pembaca dapat melakukan pemeriksaan orde besaran aliran geser dan gaya dari tekanan rata-rata ilustratif.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika pusat poros berpindah dari pusat selongsong, celah menjadi tidak seragam dan membentuk bagian konvergen yang disebut baji fluida. Gerak relatif permukaan menyeret fluida kental ke dalam baji; dalam kondisi yang sesuai, tekanan berkembang dan menghasilkan gaya angkat yang membantu menopang beban. Persamaan Reynolds merangkum hubungan antara geometri film, gerak permukaan, viskositas, dan tekanan untuk film tipis, tetapi penyelesaian distribusi tekanannya memerlukan kondisi batas yang jelas. Penjelasan pembentukan film dan asumsi pelumasan fluida dapat dirujuk pada Hamrock dkk. (2004) serta Hutchings & Shipway (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baji fluida adalah celah dengan tebal h yang berubah sepanjang arah gerak permukaan. U adalah kecepatan relatif dalam m/s; μ adalah viskositas dinamis dalam Pa·s; ρ adalah massa jenis dalam kg/m³; Q adalah laju alir dalam m³/s; τ adalah tegangan geser dalam Pa; p adalah tekanan dalam Pa; dan F adalah gaya dalam N. Angka Reynolds film Re = ρUh/μ merupakan pemeriksaan sederhana untuk menilai pengaruh inersia pada skala film.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi aliran Couette melalui celah seragam, gunakan Q = U h b/2, dengan b lebar lintasan dalam m. Estimasi tegangan geser sederhana ialah τ = μU/h dan daya geser P = τUA, dengan A luas permukaan dalam m². Gaya akibat tekanan rata-rata seragam pada area proyeksi ialah F = p̄A; pada bantalan nyata, gaya harus diperoleh dengan mengintegrasikan distribusi tekanan. Periksa Re = ρUh/μ dan nyatakan bahwa estimasi ini bukan penyelesaian lengkap persamaan Reynolds.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil μ = 0,030 Pa·s pada 40 °C, ρ = 850 kg/m³, U = 2,0 m/s, h = 50 μm = 50 × 10⁻⁶ m, dan b = 0,040 m. Re = 850 × 2,0 × 50 × 10⁻⁶/0,030 = 2,83; Q = 2,0 × 50 × 10⁻⁶ × 0,040/2 = 2,0 × 10⁻⁶ m³/s. Estimasi τ = 0,030 × 2,0/(50 × 10⁻⁶) = 1,20 × 10³ Pa. Untuk area ilustratif A = 0,040 × 0,050 = 0,0020 m² dan tekanan rata-rata p̄ = 0,20 MPa, F = 200 000 × 0,0020 = 400 N; jika area geser sama, P = 1 200 × 2,0 × 0,0020 = 4,8 W. Latihan: Dengan μ = 0,025 Pa·s, ρ = 870 kg/m³, U = 1,5 m/s, h = 40 μm, dan b = 0,030 m, hitung Re, Q, dan τ.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan contoh memakai celah seragam untuk estimasi aliran dan geser serta tekanan rata-rata seragam untuk ilustrasi gaya, sehingga bukan prediksi kapasitas bantalan nyata. Persamaan Reynolds lengkap, solusi bantalan, dan pemilihan rasio L/D berada di luar subbab ini dan terkait dengan cakupan Buku 06; grease serta grading NLGI dibahas di Buku 75, sedangkan keausan dan persamaan Archard dibahas di Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menyatukan geometri dari Subbab A sampai D dengan konsep pembentukan tekanan hidrodinamik. Pemahaman baji menjadi prasyarat untuk bab mengenai persamaan Reynolds pengantar, distribusi tekanan, dan kurva Stribeck.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menyimpulkan bahwa setiap celah eksentrik pasti menghasilkan gaya angkat tanpa gerak relatif, pasokan fluida, atau kondisi batas yang sesuai. Hindari pula menyebut F = p̄A sebagai kapasitas bantalan aktual jika tekanan tidak seragam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Aproksimasi Bantalan Panjang (Sommerfeld) dan Pendek (Ocvirk)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pendekatan analitik bantalan panjang dan pendek untuk memperkirakan tekanan serta kebocoran samping film pelumas. Pembahasan mencakup syarat batas Sommerfeld penuh dan setengah, distribusi tekanan, serta batas penerapan kedua pendekatan. Bab ini tidak membahas pemilihan ukuran bantalan atau rasio L/D, yang menjadi cakupan Buku 06.</p>
  <details>
  <summary><h3>A. Asumsi dan syarat batas kondisi Sommerfeld penuh dan setengah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kondisi Sommerfeld penuh yang mengizinkan tekanan matematis negatif dari kondisi setengah yang memotong tekanan negatif menjadi nol. Syarat batas dijelaskan dalam konteks film pelumas ideal dan zona kavitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi asumsi model dan menuliskan syarat batas untuk kedua kondisi. Pembaca dapat menghitung tekanan tak berdimensi setelah menentukan eksentrisitas dan posisi sudut.</p>
  <h4>Poin bahasan</h4>
  <p>Model mengasumsikan fluida Newtonian, viskositas konstan, aliran laminar, film tipis, dan deformasi serta iner­tia fluida yang dapat diabaikan. Pada kondisi Sommerfeld penuh, tekanan periodik sepanjang keliling dipertahankan, termasuk nilai matematis negatif yang tidak merepresentasikan tekanan tarik nyata dalam film. Kondisi Sommerfeld setengah mempertahankan tekanan positif dan menetapkan tekanan nol pada bagian divergen yang mengalami kavitasi, sebagai pendekatan sederhana terhadap pemutusan film. Pilihan syarat batas dapat mengubah distribusi tekanan dan prediksi beban, sehingga perlu dinyatakan bersama hasil perhitungan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p adalah tekanan ukur dalam Pa; pₐ adalah tekanan acuan dalam Pa; θ adalah koordinat sudut keliling dalam rad dengan θ ∈ [0, 2π]; h adalah tebal film dalam m; c adalah kelonggaran radial dalam m; ε = e/c adalah eksentrisitas relatif tanpa satuan, dengan e dalam m dan 0 ≤ ε &lt; 1. Notasi yang digunakan mencakup °, ′, ″, π, δ, α, φ, λ, ω, ≤, ≥, ≠, ∈, √, dan ²; nilai sudut dapat pula dinyatakan dalam °.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan h(θ) = c(1 + ε cos θ), lalu selesaikan persamaan Reynolds dengan syarat batas yang dipilih. Sommerfeld penuh: p(0) = p(2π), serta periodisitas gradien tekanan; tidak ada pemotongan tekanan negatif. Sommerfeld setengah: p(θ) = max[pₛ(θ), 0], dengan pₛ solusi penuh, dan tetapkan p = 0 pada batas zona kavitasi sebagai pendekatan. Tekanan tak berdimensi adalah p̄ = p c²/(μωR²), dengan μ dalam Pa·s, ω dalam rad/s, dan R dalam m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ε = 0,5 dan tekanan hasil solusi penuh pₛ = −0,20 p₀ pada suatu titik, kondisi setengah memberi p = 0; kondisi penuh mempertahankan p = −0,20 p₀. Jika p₀ = 50.000 Pa, tekanan setengah adalah 0 Pa, sedangkan tekanan penuh adalah −10.000 Pa. Langkahnya ialah mengidentifikasi tanda pₛ, kemudian menerapkan syarat batas model yang dipilih. Latihan: pada ε = 0,35, pₛ = −0,12 p₀ dan p₀ = 80.000 Pa, tentukan tekanan menurut kedua kondisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemotongan Sommerfeld setengah merupakan penyederhanaan dan tidak menyelesaikan dinamika pembentukan serta pecahnya film di zona kavitasi. Model ini tidak mencakup prosedur pemilihan ukuran bantalan, yang dibahas dalam Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tekanan ukur, tebal film, dan eksentrisitas menjadi prasyarat untuk menghitung distribusi pada bantalan panjang di Subbab B. Perbedaan syarat batas juga menjadi dasar untuk menilai keterbatasan hasil pendekatan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap tekanan negatif dari solusi penuh sebagai tekanan tarik fisik yang benar-benar dapat dipertahankan film. Nyatakan kondisi batas secara eksplisit dan jangan mencampur hasil solusi penuh dengan pemotongan kondisi setengah.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi tekanan pada bantalan sangat panjang (L/D besar)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan bentuk distribusi tekanan keliling ketika aliran aksial diabaikan. Perhatian diberikan pada hubungan tekanan dengan geometri celah dan parameter operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan alasan pendekatan bantalan panjang mengabaikan gradien tekanan aksial. Pembaca dapat mengevaluasi skala tekanan dengan parameter yang diberikan dan mengenali pengaruh perubahan kelonggaran.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk bantalan sangat panjang, aliran aksial dianggap kecil dibandingkan aliran keliling sehingga suku gradien tekanan aksial dalam persamaan Reynolds diabaikan. Dengan koordinat x = Rθ, bentuk satu dimensinya adalah d/dx(h³ dp/dx) = 6μU dh/dx, dengan U = ωR. Solusi harus dipadukan dengan syarat batas keliling, dan bentuk penuh dapat memprediksi tekanan negatif pada bagian divergen, sedangkan pendekatan setengah memotong bagian tersebut. Tekanan sangat peka terhadap kelonggaran karena skala umumnya sebanding dengan μωR²/c² (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L adalah panjang bantalan dalam m; D = 2R adalah diameter jurnal dalam m; L/D adalah rasio geometri tanpa satuan; x adalah koordinat keliling dalam m; U adalah kecepatan permukaan dalam m/s; μ adalah viskositas dinamik dalam Pa·s; ω adalah kecepatan sudut dalam rad/s; p adalah tekanan dalam Pa; h dan c masing-masing tebal film dan kelonggaran radial dalam m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan h(θ) = c(1 + ε cos θ), U = ωR, dan d/dx(h³ dp/dx) = 6μU dh/dx dengan x = Rθ. Langkahnya ialah menghitung h(θ), menyelesaikan persamaan tekanan dengan periodisitas serta pilihan syarat batas Subbab A, lalu mengubah p tak berdimensi menjadi Pa menggunakan skala μωR²/c². Pendekatan panjang mengabaikan suku ∂/∂z(h³ ∂p/∂z), dengan z sebagai koordinat aksial dalam m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil μ = 0,030 Pa·s, ω = 100 rad/s, R = 0,050 m, c = 50 μm = 5,0 × 10⁻⁵ m, dan ε = 0,50. Skala tekanan μωR²/c² = 0,030 × 100 × 0,050²/(5,0 × 10⁻⁵)² = 3,0 × 10⁶ Pa; jadi p̄ = 0,020 pada suatu titik setara dengan p = 60.000 Pa. Latihan: hitung skala tekanan untuk μ = 0,025 Pa·s, ω = 80 rad/s, R = 0,040 m, dan c = 40 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini mengasumsikan aliran aksial dapat diabaikan dan karena itu tidak tepat untuk memperkirakan kebocoran ujung. Penentuan dimensi bantalan, beban rancang, dan pemilihan L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Persamaan Reynolds dan syarat batas pada Subbab A merupakan prasyarat langsung. Subbab C mengembangkan pendekatan alternatif ketika gradien tekanan aksial justru dominan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang lazim ialah memasukkan diameter D sebagai pengganti jari-jari R dalam skala tekanan, sehingga hasil dapat berbeda dengan faktor empat. Periksa definisi geometri dan konversi μm ke m sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi tekanan parabolik aksial pada bantalan sangat pendek (L/D kecil)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pendekatan Ocvirk, yang mengabaikan aliran keliling dibandingkan aliran aksial. Profil tekanan aksial berbentuk parabola dan bernilai nol pada kedua ujung bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan distribusi tekanan pendek bantalan sebagai fungsi sudut dan posisi aksial. Pembaca dapat menghitung tekanan pusat bantalan dari data operasi dengan satuan SI.</p>
  <h4>Poin bahasan</h4>
  <p>Pada pendekatan bantalan pendek, gradien tekanan aksial dominan dan perubahan tekanan keliling diabaikan dalam persamaan Reynolds. Untuk tebal film yang berubah menurut sudut, integrasi arah aksial dengan tekanan nol pada z = ±L/2 menghasilkan profil parabolik. Tekanan lokal bergantung pada μ, ω, kelonggaran, eksentrisitas, sudut, dan posisi aksial, sehingga tekanan maksimum model terjadi di bidang tengah untuk sudut yang sama. Aproksimasi ini dikenal sebagai pendekatan Ocvirk dan digunakan terutama ketika panjang relatif kecil terhadap diameter (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>z adalah koordinat aksial dalam m, dengan −L/2 ≤ z ≤ L/2; L adalah panjang bantalan dalam m; R adalah jari-jari jurnal dalam m; h(θ) = c(1 + ε cos θ) adalah tebal film dalam m; μ adalah viskositas dalam Pa·s; ω adalah kecepatan sudut dalam rad/s; ε adalah eksentrisitas relatif tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan yang digunakan adalah ∂/∂z(h³ ∂p/∂z) = 6μωR dh/dx, dengan x = Rθ dan dh/dx = −cε sin θ/R. Setelah menerapkan p(θ, −L/2) = p(θ, L/2) = 0, diperoleh p(θ,z) = [3μωcε sin θ/h(θ)³](L²/4 − z²). Untuk menghitung, konversikan semua panjang ke m, hitung h pada sudut yang diminta, lalu substitusikan z dan parameter ke persamaan; hasil tekanan dalam Pa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ = 0,030 Pa·s, ω = 100 rad/s, c = 50 μm, ε = 0,50, L = 0,010 m, dan θ = 90°. Pada bidang tengah z = 0, h = c = 5,0 × 10⁻⁵ m. Tekanan p = [3 × 0,030 × 100 × 5,0 × 10⁻⁵ × 0,50 × (0,010²/4)]/(5,0 × 10⁻⁵)³ = 45.000 Pa. Latihan: gunakan μ = 0,025 Pa·s, ω = 80 rad/s, c = 40 μm, ε = 0,40, L = 0,008 m, θ = 90°, dan z = 0 untuk menghitung tekanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Model menganggap aliran keliling dapat diabaikan dan tidak menggambarkan distribusi tekanan secara akurat pada bantalan panjang. Penghitungan beban total dan pemilihan L/D sebagai keputusan desain berada di luar cakupan bab ini dan dibahas dalam Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B memberikan kontras terhadap asumsi dominasi aliran keliling. Hasil tekanan aksial pada subbab ini menjadi dasar pembahasan perbedaan kebocoran samping pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah memakai L²/4 − z² dengan z dalam mm sementara panjang lain sudah dalam m. Samakan satuan sebelum substitusi dan pastikan tekanan nol pada kedua ujung aksial.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kebocoran samping fluida pada kedua pendekatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan implikasi aliran aksial pada pendekatan bantalan panjang dan pendek. Kebocoran samping dihubungkan dengan gradien tekanan dan syarat batas pada ujung bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa pendekatan panjang tidak cocok untuk memprediksi kebocoran ujung. Pembaca dapat menghitung laju aliran aksial melalui ujung dari gradien tekanan dan geometri celah.</p>
  <h4>Poin bahasan</h4>
  <p>Kebocoran samping adalah aliran fluida yang keluar melalui kedua ujung aksial bantalan akibat gradien tekanan sepanjang z. Pendekatan bantalan pendek menyertakan gradien tersebut secara langsung, sedangkan pendekatan bantalan panjang mengabaikannya sehingga tidak dapat memprediksi kebocoran ujung secara konsisten. Hukum Poiseuille lokal untuk celah tipis mengaitkan laju aliran dengan h³ dan gradien tekanan, sehingga perubahan kecil tebal film dapat memberi pengaruh besar. Perbandingan harus menggunakan geometri, viskositas, kecepatan, serta kondisi batas yang sama (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>qₛ adalah laju aliran aksial per satuan lebar dalam m²/s; Qₛ adalah laju volume dalam m³/s; z adalah koordinat aksial dalam m; h adalah tebal film dalam m; μ adalah viskositas dinamik dalam Pa·s; dp/dz adalah gradien tekanan dalam Pa/m; p adalah tekanan dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aliran lokal antara permukaan sejajar, qₛ = −h³(dp/dz)/(12μ). Langkah operasional: tentukan h dan gradien tekanan di lokasi, hitung qₛ, lalu integrasikan sepanjang lebar keliling yang relevan untuk memperoleh Qₛ dalam m³/s. Dalam pendekatan panjang, suku aksial dihilangkan; karena itu nilai Qₛ tidak boleh dianggap sebagai prediksi dari solusi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada celah dengan h = 50 μm = 5,0 × 10⁻⁵ m, μ = 0,030 Pa·s, dan dp/dz = 1,0 × 10⁶ Pa/m, qₛ = −(5,0 × 10⁻⁵)³ × (1,0 × 10⁶)/(12 × 0,030) = −3,47 × 10⁻⁷ m²/s. Tanda negatif menunjukkan aliran menuju arah tekanan menurun; besar laju per satuan lebar adalah 3,47 × 10⁻⁷ m²/s. Latihan: hitung besar qₛ untuk h = 40 μm, μ = 0,025 Pa·s, dan dp/dz = 8,0 × 10⁵ Pa/m.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan aliran lokal mengasumsikan celah tipis, aliran laminar, fluida Newtonian, dan viskositas konstan. Perhitungan ini bukan prosedur pemilihan bantalan atau penentuan suplai pelumas.</p>
  <h4>Keterkaitan</h4>
  <p>Persamaan profil tekanan parabolik Subbab C menyediakan gradien aksial yang diperlukan untuk memperkirakan aliran. Perbedaan kemampuan prediksi kebocoran mendukung evaluasi batas penggunaan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah melaporkan qₛ dalam m³/s, padahal qₛ adalah laju aliran per satuan lebar dengan satuan m²/s. Untuk memperoleh m³/s, integrasikan terhadap lebar dan periksa tanda arah aliran.</p>
  </details>
  <details>
  <summary><h3>E. Batasan penerapan praktis masing-masing aproksimasi analitik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum kondisi yang membuat pendekatan panjang atau pendek layak digunakan dan sumber penyimpangannya. Pemeriksaan asumsi dilakukan sebelum hasil tekanan atau kebocoran dipakai dalam analisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih pendekatan awal berdasarkan dominasi aliran keliling atau aksial. Pembaca dapat menyebutkan sekurang-kurangnya tiga kondisi fisik yang membatasi keabsahan solusi analitik.</p>
  <h4>Poin bahasan</h4>
  <p>Aproksimasi panjang paling sesuai ketika perubahan tekanan keliling dominan dan pengaruh kebocoran ujung kecil; aproksimasi pendek paling sesuai ketika gradien aksial dominan. Keduanya menyederhanakan persamaan Reynolds dan bukan pengganti solusi numerik untuk geometri menengah, aliran kompleks, atau kondisi batas kavitasi yang rinci. Perubahan viskositas akibat kenaikan suhu, turbulensi, deformasi permukaan, serta efek inersia dapat menurunkan ketepatan asumsi film tipis laminar. Hasil analitik sebaiknya dipakai sebagai estimasi dan diperiksa terhadap kondisi operasi serta model yang lebih lengkap bila diperlukan (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Re adalah bilangan Reynolds tanpa satuan; ρ adalah massa jenis fluida dalam kg/m³; U adalah kecepatan permukaan dalam m/s; h adalah tebal film dalam m; μ adalah viskositas dalam Pa·s; T adalah suhu dalam °C; λ adalah rasio ketebalan film terhadap kekasaran gabungan tanpa satuan. Notasi ρ, μ, T, dan λ tidak mengubah syarat batas tekanan yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pemeriksaan awal: Re = ρUh/μ; hitung dengan ρ dalam kg/m³, U dalam m/s, h dalam m, dan μ dalam Pa·s. Bandingkan Re dengan batas rezim yang sesuai untuk konfigurasi aliran, lalu periksa apakah μ dapat dianggap konstan pada rentang T operasi dan apakah deformasi permukaan dapat diabaikan. Pilih model panjang jika aliran keliling dominan atau model pendek jika aliran aksial dominan; bila asumsi tidak memadai, gunakan solusi Reynolds dengan kedua arah aliran dan kondisi batas yang lebih realistis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk ρ = 850 kg/m³, U = 5,0 m/s, h = 20 μm = 2,0 × 10⁻⁵ m, dan μ = 0,030 Pa·s, Re = 850 × 5,0 × 2,0 × 10⁻⁵/0,030 = 2,83. Nilai ini merupakan pemeriksaan rezim berbasis skala celah, bukan jaminan bahwa seluruh asumsi model terpenuhi; geometri dan suhu tetap perlu diperiksa. Latihan: hitung Re untuk ρ = 870 kg/m³, U = 3,0 m/s, h = 30 μm, dan μ = 0,025 Pa·s, lalu nyatakan satu asumsi lain yang perlu diperiksa.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini membatasi analisis pada aproksimasi Reynolds untuk bantalan luncur, bukan prosedur desain ukuran, beban, atau pemilihan rasio L/D yang menjadi cakupan Buku 06. Pelumasan grease dan grading NLGI dibahas dalam Buku 75, sedangkan mekanisme keausan dan persamaan Archard dibahas dalam Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Persamaan Reynolds pengantar dan definisi geometri dari bab sebelumnya diperlukan untuk menilai asumsi kedua aproksimasi. Pemahaman batas model menjadi bekal untuk bab berikutnya yang membahas tebal film minimum, parameter Sommerfeld, dan kurva Stribeck.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah memilih pendekatan hanya dari label panjang atau pendek tanpa memeriksa arah dominan gradien tekanan dan kebocoran ujung. Kesalahan satuan pada Re, terutama penggunaan μm tanpa konversi ke m, harus dihindari dengan menuliskan semua besaran SI sebelum substitusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Bilangan Sommerfeld dan Parameter Kinerja Film Jurnal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bilangan Sommerfeld sebagai parameter tak berdimensi untuk menafsirkan keadaan film pada bantalan jurnal, kaitannya dengan eksentrisitas, gesekan, kavitasi, dan temperatur oli. Uraian berfokus pada pembentukan film dan distribusi tekanan, bukan prosedur pemilihan ukuran bantalan, perhitungan kapasitas beban, atau pemilihan rasio L/D yang dibahas dalam Buku 06.</p>
  <details>
  <summary><h3>A. Definisi bilangan Sommerfeld S = (η·N / P)·(R/c)² dalam bentuk tak berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan bilangan Sommerfeld berdasarkan viskositas dinamis, putaran, tekanan rata-rata, dan geometri celah. Penekanan diberikan pada konsistensi definisi tekanan dan satuan agar nilai S dapat dibandingkan dengan benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung S dari parameter operasi bantalan jurnal dan menjelaskan mengapa nilainya tak berdimensi. Pembaca juga mampu mengidentifikasi tekanan rata-rata yang digunakan dalam perhitungan.</p>
  <h4>Poin bahasan</h4>
  <p>Bilangan Sommerfeld dinyatakan sebagai S = (η·N/P)(R/c)², dengan N dalam putaran per detik dan P sebagai tekanan rata-rata pada luas proyeksi bantalan. Untuk bantalan dengan diameter D dan panjang L, tekanan rata-rata dapat ditetapkan sebagai P = W/(LD), dengan W dalam N dan L serta D dalam m. Satuan ηN/P saling meniadakan, demikian pula R/c, sehingga S tidak memiliki satuan. Definisi serta penggunaannya dalam analisis bantalan jurnal dibahas dalam (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S adalah bilangan Sommerfeld tak berdimensi; η adalah viskositas dinamis dalam Pa·s; N adalah frekuensi putaran dalam s⁻¹; P adalah tekanan rata-rata dalam Pa; R adalah jari-jari jurnal dalam m; c adalah celah radial dalam m; W adalah beban dalam N; L dan D masing-masing adalah panjang dan diameter bantalan dalam m. Domain parameter fisik adalah η, N, P, R, c, L, D lebih dari nol dan S ∈ bilangan riil positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung P = W/(LD), pastikan η dalam Pa·s, N dalam s⁻¹, P dalam Pa, serta R dan c dalam satuan yang sama, lalu hitung S = (η·N/P)(R/c)². Contoh: W = 1.000 N, L = 0,02 m, D = 0,10 m, η = 0,03 Pa·s, N = 25 s⁻¹, R = 0,05 m, dan c = 50 μm = 0,00005 m. P = 1.000/(0,02 × 0,10) = 500.000 Pa; S = (0,03 × 25/500.000)(0,05/0,00005)² = 1,5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: Untuk data W = 1.000 N, L = 0,02 m, D = 0,10 m, η = 0,03 Pa·s, N = 25 s⁻¹, R = 0,05 m, dan c = 50 μm, tekanan rata-rata adalah 500.000 Pa. Rasio R/c = 1.000, sehingga S = (0,75/500.000) × 1.000.000 = 1,5, tanpa satuan. Latihan: Dengan W = 800 N, L = 0,025 m, D = 0,08 m, η = 0,025 Pa·s, N = 30 s⁻¹, R = 0,04 m, dan c = 40 μm, hitung P dan S.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini memberikan parameter operasi tak berdimensi, bukan nilai kapasitas beban atau ukuran bantalan yang direkomendasikan. Pemilihan ukuran, perhitungan beban desain, dan pemilihan rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Pembaca perlu memahami viskositas, putaran, beban, dan geometri bantalan jurnal. Nilai S yang dihitung menjadi dasar untuk menafsirkan eksentrisitas dan tebal film pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah memasukkan putaran dalam rpm tanpa mengubahnya menjadi s⁻¹ atau menggunakan luas permukaan yang keliru untuk menghitung P. Ubah rpm dengan membaginya dengan 60 dan gunakan luas proyeksi LD secara konsisten.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan bilangan Sommerfeld dengan rasio eksentrisitas ε dan h_min</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan S dengan rasio eksentrisitas dan tebal film minimum pada bantalan jurnal. Hubungan tersebut dipahami melalui solusi persamaan Reynolds dan bergantung pada geometri serta kondisi batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio eksentrisitas dan tebal film minimum dari posisi pusat jurnal. Pembaca mampu menjelaskan bahwa hubungan antara S dan eksentrisitas tidak berupa rumus universal yang terlepas dari kondisi bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio eksentrisitas ε menyatakan perbandingan jarak pusat jurnal dari pusat bantalan terhadap celah radial. Tebal film minimum diperoleh pada sisi celah paling sempit dan, untuk geometri ideal dengan celah radial c, dirumuskan h_min = c(1 − ε). Pada kondisi dan geometri yang ditetapkan, kenaikan S umumnya berkaitan dengan eksentrisitas yang lebih rendah dan film minimum yang lebih tebal, tetapi nilai tepatnya memerlukan solusi persamaan Reynolds atau diagram kinerja yang sesuai. Hubungan parameter film dan pendekatan analisis bantalan dijelaskan dalam (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ε adalah rasio eksentrisitas tanpa satuan, ε = e/c; e adalah eksentrisitas atau jarak pusat jurnal dari pusat bantalan dalam m; c adalah celah radial dalam m; h_min adalah tebal film minimum dalam m atau μm. Untuk model geometri ideal, 0 ≤ ε kurang dari 1 dan 0 &lt; h_min ≤ c; batas operasi nyata dipengaruhi deformasi, kekasaran, dan kondisi pelumasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan e dari geometri atau hasil solusi, lalu hitung ε = e/c dan h_min = c − e = c(1 − ε). Contoh: c = 50 μm dan e = 35 μm, maka ε = 35/50 = 0,70 dan h_min = 50(1 − 0,70) = 15 μm. Untuk memperoleh ε dari S, gunakan kurva atau solusi Reynolds yang sesuai dengan rasio geometri dan kondisi batas; jangan menganggap ada satu rumus ε(S) yang berlaku untuk semua bantalan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: Celah radial c = 50 μm dan eksentrisitas e = 35 μm menghasilkan ε = 0,70 serta h_min = 15 μm. Jika e berkurang menjadi 30 μm pada c yang sama, ε menjadi 0,60 dan h_min menjadi 20 μm. Latihan: Untuk c = 60 μm dan e = 42 μm, hitung ε dan h_min dalam μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus h_min = c(1 − ε) mengasumsikan geometri celah ideal dan tidak menghitung deformasi elastis, kekasaran permukaan, atau perubahan termal. Perhitungan beban dan pemilihan ukuran bantalan tetap berada di luar cakupan bab ini dan diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi S dari subbab A dan konsep celah yang terbentuk pada bantalan jurnal. Tebal film minimum menjadi salah satu parameter untuk menafsirkan keadaan pelumasan dan dibahas kembali saat mengaitkan kinerja film dengan kurva Stribeck.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah memakai diameter celah sebagai c, padahal c pada rumus ini merupakan celah radial. Nyatakan semua panjang dalam satuan yang seragam sebelum menghitung ε dan h_min.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi koefisien gesek menggunakan persamaan Petroff untuk ε kecil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan persamaan Petroff sebagai perkiraan koefisien gesek pada bantalan jurnal dengan eksentrisitas kecil. Asumsi aliran viskos dan celah yang hampir seragam membatasi penerapan perkiraan tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien gesek Petroff menggunakan η, N, R, P, dan c dalam satuan konsisten. Pembaca mampu memeriksa kelayakan hasil berdasarkan asumsi eksentrisitas kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Petroff memperkirakan gesekan viskos dengan menganggap jurnal hampir sepusat di dalam bantalan dan distribusi celah relatif seragam. Untuk N dalam s⁻¹ serta P sebagai tekanan rata-rata, koefisien gesek diperkirakan dengan f = 2π²ηNR/(Pc). Nilai ini merupakan estimasi untuk eksentrisitas kecil, bukan prediksi umum bagi bantalan dengan eksentrisitas besar atau kondisi kavitasi yang dominan. Asumsi dan penerapan pendekatan Petroff dibahas dalam (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f adalah koefisien gesek tanpa satuan; η adalah viskositas dinamis dalam Pa·s; N adalah putaran per detik dalam s⁻¹; R dan c adalah jari-jari jurnal dan celah radial dalam m; P adalah tekanan rata-rata dalam Pa; π adalah konstanta pi. Pendekatan berlaku sebagai estimasi saat ε kecil dan aliran film viskos mendominasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung f = 2π²ηNR/(Pc), dengan semua besaran dinyatakan dalam satuan SI. Contoh: η = 0,02 Pa·s, N = 20 s⁻¹, R = 0,05 m, P = 500.000 Pa, dan c = 50 μm = 0,00005 m. f = 2π²(0,02)(20)(0,05)/[(500.000)(0,00005)] = 0,0158. Sebagai pemeriksaan geser, kecepatan permukaan U = 2πNR = 6,28 m/s dan tegangan geser ideal τ = ηU/c = 2.513 Pa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: Untuk η = 0,02 Pa·s, N = 20 s⁻¹, R = 0,05 m, P = 500.000 Pa, dan c = 50 μm, persamaan Petroff menghasilkan f ≈ 0,0158. Kecepatan permukaan 6,28 m/s memberi tegangan geser ideal sekitar 2.513 Pa melalui τ = ηU/c. Latihan: Gunakan η = 0,015 Pa·s, N = 25 s⁻¹, R = 0,04 m, P = 400.000 Pa, dan c = 40 μm untuk menghitung f Petroff.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan Petroff mengabaikan perubahan celah akibat eksentrisitas dan tidak menyelesaikan distribusi tekanan pada bantalan berbeban. Untuk eksentrisitas besar, distribusi tekanan dan kondisi batas harus diperhitungkan melalui pendekatan hidrodinamik yang sesuai.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan besaran geometri dan tekanan yang telah didefinisikan pada subbab A serta asumsi eksentrisitas kecil yang kontras dengan pembahasan subbab B. Batas asumsi aliran penuh mengantar pembahasan kavitasi pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi adalah memasukkan N dalam rpm langsung ke persamaan atau memakai c dalam μm tanpa mengubahnya ke m. Konversikan satuan terlebih dahulu dan jangan menafsirkan f Petroff sebagai koefisien gesek akurat untuk eksentrisitas besar.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh kavitasi dan batas pecah film (kondisi Reynolds/Swift–Stieber)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana kavitasi membatasi daerah film dengan tekanan positif dan memengaruhi distribusi tekanan bantalan. Kondisi Reynolds dan Swift–Stieber diperkenalkan sebagai pendekatan batas pecah film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tekanan film penuh dari daerah kavitasi serta menyebutkan kondisi batas tekanan dan gradien pada titik pecah film. Pembaca mampu menjelaskan mengapa prediksi tekanan bergantung pada model kavitasi yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sisi konvergen bantalan jurnal, gerak permukaan membentuk tekanan hidrodinamik, sedangkan pada sisi divergen tekanan dapat turun hingga tekanan kavitasi dan film menjadi terputus atau mengandung rongga. Kondisi Swift–Stieber menetapkan tekanan sama dengan tekanan kavitasi di titik pecah film dan gradien tekanan sepanjang arah aliran sama dengan nol pada titik itu. Formulasi Reynolds klasik tanpa kondisi kavitasi dapat memprediksi tekanan tarik yang tidak fisik; karena itu lokasi pecah film dan kondisi batas harus dinyatakan. Pembahasan model film dan tekanan bantalan dapat dirujuk pada (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p adalah tekanan film dalam Pa; p_cav adalah tekanan kavitasi atau tekanan batas yang ditetapkan dalam Pa; x adalah koordinat sepanjang arah aliran dalam m; x_r adalah lokasi pecah film dalam m. Kondisi Swift–Stieber pada lokasi tersebut ialah p(x_r) = p_cav dan dp/dx pada x_r = 0; kondisi batas ini bukan hukum universal untuk semua model kavitasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan persamaan Reynolds pada daerah film dengan tekanan batas yang dinyatakan secara eksplisit. Pada titik pecah film x_r, terapkan p(x_r) = p_cav dan dp/dx pada x_r = 0 untuk kondisi Swift–Stieber; pada model Reynolds yang lebih sederhana, tekanan di daerah kavitasi dapat dipotong pada p_cav, tetapi pendekatan tersebut tidak selalu menjaga konservasi massa. Contoh: jika p_cav ditetapkan 100.000 Pa, tekanan pada titik pecah film adalah 100.000 Pa dan gradien lokalnya nol Pa/m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: Untuk model Swift–Stieber dengan p_cav = 100.000 Pa, pada x_r = 0,012 m syarat batasnya adalah p = 100.000 Pa dan dp/dx = 0 Pa/m. Syarat gradien nol menunjukkan tekanan mencapai titik ekstrem lokal pada batas pecah film. Latihan: Jika p_cav = 85.000 Pa dan lokasi pecah film x_r = 0,018 m, nyatakan nilai tekanan dan gradien yang harus diterapkan pada batas Swift–Stieber.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian ini memperkenalkan kondisi batas, bukan prosedur lengkap untuk menyelesaikan masalah kavitasi tiga dimensi atau model konservasi massa. Efek kavitasi terhadap gesekan, aliran bocor, dan prediksi kapasitas beban memerlukan model serta validasi tersendiri.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini melengkapi estimasi Petroff pada subbab C dengan menunjukkan batas asumsi film penuh. Distribusi tekanan dan pecah film yang bergantung pada kondisi operasi juga penting saat menafsirkan perubahan temperatur oli pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep adalah menganggap tekanan tarik hasil persamaan Reynolds klasik sebagai tekanan fisik yang dapat dipertahankan oleh oli. Tetapkan tekanan kavitasi dan kondisi batas secara eksplisit serta bedakan model pemotongan tekanan dari kondisi Swift–Stieber.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi perubahan temperatur oli terhadap nilai S dan ketebalan film</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri pengaruh temperatur oli melalui perubahan viskositas dinamis terhadap S dan tebal film minimum. Perbandingan dilakukan dengan parameter geometri, beban, dan putaran tetap agar pengaruh viskositas dapat diisolasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan S akibat perubahan viskositas yang diketahui pada dua temperatur. Pembaca mampu menjelaskan arah perubahan ketebalan film secara kualitatif tanpa menganggapnya berbanding lurus secara universal dengan S.</p>
  <h4>Poin bahasan</h4>
  <p>Pada banyak oli pelumas cair, kenaikan temperatur operasi menurunkan viskositas dinamis η, meskipun besar penurunan bergantung pada jenis oli dan rentang temperatur. Karena S berbanding lurus dengan η pada N, P, R, dan c tetap, penurunan η menurunkan S dan umumnya mengurangi dukungan film atau ketebalan film minimum pada konfigurasi yang sama. Nilai viskositas pada temperatur berbeda perlu diperoleh dari data oli atau pengukuran, bukan diasumsikan memiliki satu hubungan linear universal. Pengaruh sifat pelumas dan temperatur dalam tribologi dibahas dalam (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η(T) adalah viskositas dinamis oli pada temperatur T, dengan η dalam Pa·s dan T dalam °C; S(T) adalah bilangan Sommerfeld pada temperatur tersebut; h_min adalah tebal film minimum dalam m atau μm. Perbandingan langsung mengandaikan N, P, R, dan c tetap; respons h_min tetap memerlukan solusi bantalan yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk parameter geometri dan operasi tetap, S₂/S₁ = η₂/η₁. Contoh: pada 40 °C, η₁ = 0,03 Pa·s dan S₁ = 1,5; pada 80 °C, η₂ = 0,018 Pa·s. Maka S₂ = 1,5(0,018/0,03) = 0,90. Jika solusi pada konfigurasi tertentu memberi ε₁ = 0,70, maka h_min,1 = 50(1 − 0,70) = 15 μm untuk c = 50 μm; perubahan h_min pada 80 °C harus ditentukan dari ε₂ hasil solusi, bukan dengan mengalikan 15 μm langsung dengan rasio viskositas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh numerik: Dengan c = 50 μm, η turun dari 0,03 Pa·s pada 40 °C menjadi 0,018 Pa·s pada 80 °C, sementara putaran, beban, dan geometri tetap. Jika S awal 1,5, S pada 80 °C menjadi 0,90; untuk ε awal 0,70, h_min awal adalah 15 μm. Nilai h_min pada 80 °C tidak dapat ditentukan tepat tanpa memperoleh ε baru dari solusi bantalan. Latihan: Pada 50 °C, η = 0,024 Pa·s dan S = 1,20; pada 90 °C, η = 0,015 Pa·s dengan parameter lain tetap. Hitung S pada 90 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menganggap perubahan viskositas diketahui dan parameter operasi serta geometri tetap; contoh tidak menghitung keseimbangan termal atau perubahan dimensi akibat pemanasan. Pemilihan grease dan grading NLGI dibahas dalam Buku 75, sedangkan mekanisme keausan dan persamaan Archard dibahas dalam Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan definisi S dari subbab A dengan hubungan S dan eksentrisitas dari subbab B. Perubahan temperatur dan viskositas juga membantu menafsirkan perubahan rezim pada kurva Stribeck dalam pembahasan kinerja pelumasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret adalah menyimpulkan bahwa h_min turun tepat sebanding dengan η atau S tanpa menghitung ulang eksentrisitas. Gunakan viskositas pada temperatur operasi dan tentukan h_min melalui ε yang sesuai dengan solusi bantalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Keseimbangan Termal pada Bantalan Film Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas asal dan pelepasan panas pada bantalan film fluida serta cara memperkirakan kenaikan temperatur oli dan dampaknya pada viskositas serta tebal film minimum. Pembahasan berfokus pada neraca energi dan batas keselamatan termal, bukan pada pemilihan dimensi bantalan, perhitungan kapasitas beban rancangan, pelumasan grease, atau mekanisme keausan.</p>
  <details>
  <summary><h3>A. Sumber panas akibat disipasi geser viskos di dalam lapisan film</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan gerak relatif permukaan, viskositas, dan gradien kecepatan dengan tegangan geser serta pembentukan panas di dalam film. Pembangkitan panas lokal dibedakan dari daya total yang terdisipasi pada bidang bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tegangan geser dan laju pembangkitan panas per satuan luas dari data viskositas, kecepatan, dan tebal film. Pembaca juga dapat memperkirakan bilangan Reynolds film untuk menilai apakah pendekatan aliran laminar sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Pada pendekatan Couette dengan film seragam, tegangan geser bertambah seiring viskositas dan kecepatan permukaan, serta berkurang saat tebal film bertambah. Laju disipasi per satuan luas dapat dihitung sebagai hasil kali tegangan geser dan kecepatan relatif. Untuk contoh oli dengan ρ = 850 kg/m³, μ = 0,020 Pa·s, U = 2,0 m/s, dan h = 20 μm, Re = ρUh/μ = 1,7, sedangkan τ = μU/h = 2.000 Pa dan fluks panas geser τU = 4.000 W/m². Jika luas aktif 0,010 m², daya disipasi model ini 40 W; pemodelan sumber panas dan aliran film dijelaskan dalam (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ρ adalah massa jenis oli dalam kg/m³; μ adalah viskositas dinamis dalam Pa·s; U adalah kecepatan relatif permukaan dalam m/s; h adalah tebal film dalam m; τ adalah tegangan geser dalam Pa; q″ adalah fluks panas dalam W/m²; Re adalah bilangan Reynolds tak berdimensi. Pada pendekatan film seragam, Re = ρUh/μ dan τ = μU/h.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan U, h, μ, dan ρ dalam satuan SI; hitung Re = ρUh/μ; hitung gradien kecepatan U/h; lalu hitung τ = μU/h dan q″ = τU = μU²/h. Untuk luas geser A, daya disipasi P = q″A. Contoh: Re = 850 × 2,0 × 20 × 10⁻⁶ ÷ 0,020 = 1,7; τ = 0,020 × 2,0 ÷ 20 × 10⁻⁶ = 2.000 Pa; q″ = 2.000 × 2,0 = 4.000 W/m²; P = 4.000 × 0,010 = 40 W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan memiliki μ = 0,020 Pa·s, U = 2,0 m/s, h = 20 μm, ρ = 850 kg/m³, dan luas aktif 0,010 m². Konversi h = 20 × 10⁻⁶ m; Re = 850 × 2,0 × 20 × 10⁻⁶ ÷ 0,020 = 1,7; τ = 0,020 × 2,0 ÷ 20 × 10⁻⁶ = 2.000 Pa; q″ = 2.000 × 2,0 = 4.000 W/m²; sehingga P = 4.000 × 0,010 = 40 W. Latihan: untuk μ = 0,015 Pa·s, U = 1,5 m/s, h = 30 μm, ρ = 900 kg/m³, dan A = 0,020 m², hitung Re, τ, q″, dan P.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan film seragam, aliran laminar, dan perubahan kecepatan linier melintasi film; kondisi bantalan nyata memiliki distribusi tekanan, temperatur, dan tebal yang tidak seragam. Persamaan Reynolds dan solusi distribusi tekanan dibahas pada bab sebelumnya, sedangkan perancangan ukuran bantalan termasuk cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tentang sumber panas ini menjadi masukan untuk neraca pelepasan panas pada Subbab B. Prasyaratnya ialah pemahaman viskositas, kecepatan permukaan, dan tebal film dari pembahasan pembentukan film pelumasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan h dalam μm langsung ke rumus tanpa mengubahnya menjadi m, sehingga tegangan geser meleset dengan faktor satu juta. Gunakan h dalam m dan bedakan fluks panas q″ dalam W/m² dari daya total P dalam W.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme pembuangan panas oleh aliran oli bocor samping dan konduksi rumah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa oli yang keluar dari sisi bantalan membawa energi termal, sementara sebagian panas mengalir melalui bahan bantalan dan rumah menuju lingkungan. Kedua jalur dapat bekerja serentak dan dihitung sebagai komponen neraca energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya panas yang dibawa aliran oli bocor samping dan daya konduksi melalui rumah bantalan. Pembaca dapat membedakan laju panas total dari kenaikan temperatur yang dialami oli.</p>
  <h4>Poin bahasan</h4>
  <p>Panas yang dibawa oli keluar bergantung pada laju alir massa, kalor jenis, dan selisih temperatur antara oli keluar dan masuk. Untuk oli dengan ρ = 850 kg/m³, cp = 2.000 J/(kg·K), laju bocor samping Q = 2,0 × 10⁻⁵ m³/s, dan kenaikan temperatur 10 °C, laju panas yang dibawa adalah ρcpQΔT = 340 W. Konduksi melalui rumah dapat diperkirakan dengan hukum Fourier, tetapi besarnya bergantung pada konduktivitas, luas lintang, panjang lintasan, dan beda temperatur. Model aliran dan perpindahan panas pada bantalan memerlukan asumsi batas yang dinyatakan secara jelas (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q adalah laju alir volumetrik dalam m³/s; ṁ = ρQ adalah laju alir massa dalam kg/s; cp adalah kalor jenis oli dalam J/(kg·K); ΔT adalah beda temperatur dalam K atau °C untuk selisih temperatur; k adalah konduktivitas termal dalam W/(m·K); A adalah luas lintang konduksi dalam m²; L adalah panjang lintasan konduksi dalam m; Pkonduksi adalah laju panas dalam W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung panas yang dibawa oli dengan Poli = ρQcp(Tkeluar − Tmasuk). Hitung konduksi satu dimensi dengan Pkonduksi = kA(Thangat − Tdingin)/L. Contoh aliran oli: ṁ = 850 × 2,0 × 10⁻⁵ = 0,017 kg/s; Poli = 0,017 × 2.000 × 10 = 340 W. Contoh konduksi: k = 45 W/(m·K), A = 0,020 m², beda temperatur 20 °C, dan L = 0,010 m memberi Pkonduksi = 45 × 0,020 × 20 ÷ 0,010 = 1.800 W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oli dengan ρ = 850 kg/m³ dan cp = 2.000 J/(kg·K) mengalir keluar sebesar 2,0 × 10⁻⁵ m³/s, dengan temperatur keluar 10 °C di atas temperatur masuk. Laju alir massa = 850 × 2,0 × 10⁻⁵ = 0,017 kg/s; panas yang dibawa = 0,017 × 2.000 × 10 = 340 W. Untuk rumah dengan k = 45 W/(m·K), A = 0,020 m², L = 0,010 m, dan beda temperatur 20 °C, konduksi model satu dimensi = 1.800 W. Latihan: oli dengan ρ = 870 kg/m³, cp = 1.900 J/(kg·K), Q = 1,5 × 10⁻⁵ m³/s, dan beda temperatur 12 °C keluar melalui sisi bantalan; hitung daya panas yang dibawanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Konduksi yang dihitung memakai model satu dimensi tunak dan tidak mencakup tahanan kontak, konveksi luar, atau geometri rumah yang rumit. Pembahasan ini tidak menetapkan laju bocor samping dari geometri bantalan; penentuan tersebut bergantung pada analisis aliran film dan rancangan yang menjadi cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan daya disipasi yang dihitung pada Subbab A dan menyediakan komponen pembuangan panas untuk neraca energi Subbab C. Hasilnya juga membantu mengidentifikasi jalur yang paling berpengaruh terhadap temperatur oli.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai laju alir volumetrik seolah-olah sama dengan laju alir massa; kalikan Q dengan ρ sebelum menggunakan cp. Jangan menjumlahkan panas yang dibawa oli dan panas konduksi tanpa memastikan bahwa keduanya merupakan jalur pembuangan yang terpisah dalam neraca.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung kenaikan temperatur rata-rata ΔT oli dari neraca energi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun neraca energi antara panas yang dibangkitkan, panas yang dilepas, dan panas yang dibawa aliran oli. Perhitungan temperatur rata-rata disajikan sebagai pendekatan rekayasa dengan sifat oli yang dianggap tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kenaikan temperatur rata-rata oli dari daya panas bersih dan laju alir massa. Pembaca dapat memeriksa konsistensi satuan dan mengenali kapan model rata-rata tidak cukup untuk memperkirakan temperatur puncak.</p>
  <h4>Poin bahasan</h4>
  <p>Pada keadaan tunak, daya panas bersih yang masuk ke oli sama dengan ṁcpΔT apabila perubahan energi potensial dan kinetik diabaikan. Untuk Pbersih = 300 W, ρ = 850 kg/m³, Q = 1,5 × 10⁻⁵ m³/s, dan cp = 2.000 J/(kg·K), laju alir massa adalah 0,01275 kg/s dan ΔT = 11,8 °C setelah pembulatan. Neraca perlu mengurangi panas yang dilepas melalui rumah dari daya disipasi yang masuk ke oli, tanpa menghitung ganda jalur panas yang sama. Model temperatur rata-rata merupakan penyederhanaan dari analisis termohidrodinamik yang lebih terperinci (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pbersih adalah daya panas bersih yang diterima oli dalam W; ṁ adalah laju alir massa dalam kg/s; cp adalah kalor jenis dalam J/(kg·K); ΔT adalah kenaikan temperatur rata-rata oli dalam K atau °C; ρ adalah massa jenis dalam kg/m³; Q adalah laju alir volumetrik dalam m³/s. Temperatur rata-rata hasil neraca bukan temperatur lokal maksimum film.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun neraca tunak Pbersih = Pmasuk − Pkeluar. Untuk pendekatan pemanasan aliran oli, gunakan Pbersih = ṁcpΔT dan ṁ = ρQ, sehingga ΔT = Pbersih/(ρQcp). Contoh: ṁ = 850 × 1,5 × 10⁻⁵ = 0,01275 kg/s; ΔT = 300/(0,01275 × 2.000) = 11,7647 °C, dibulatkan menjadi 11,8 °C. Pastikan penyebut memiliki satuan W/K dan daya dalam W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan memasukkan daya panas bersih 300 W ke oli yang memiliki ρ = 850 kg/m³, cp = 2.000 J/(kg·K), dan Q = 1,5 × 10⁻⁵ m³/s. Laju alir massa = 850 × 1,5 × 10⁻⁵ = 0,01275 kg/s; kapasitas aliran panas = 0,01275 × 2.000 = 25,5 W/K; kenaikan temperatur = 300 ÷ 25,5 = 11,7647 °C, atau 11,8 °C. Latihan: untuk Pbersih = 420 W, ρ = 880 kg/m³, cp = 1.950 J/(kg·K), dan Q = 2,0 × 10⁻⁵ m³/s, hitung ΔT dalam °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Model menganggap keadaan tunak, sifat oli konstan, dan temperatur keluar dapat diwakili oleh satu temperatur rata-rata; model tidak memprediksi gradien temperatur lokal atau titik panas. Analisis rinci yang menggabungkan distribusi tekanan, aliran, dan temperatur berada di luar pendekatan pengantar bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggabungkan sumber panas pada Subbab A dengan jalur pembuangan pada Subbab B. Kenaikan temperatur yang diperoleh menjadi masukan untuk menilai perubahan viskositas dan tebal film pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menggunakan daya disipasi total sebagai Pbersih meskipun sebagian panas telah dilepas melalui rumah. Hitung dahulu daya bersih, lalu periksa satuan ρQcpΔT agar hasilnya kembali dalam W.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh penurunan viskositas akibat pemanasan terhadap tebal film minimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bahwa pemanasan umumnya menurunkan viskositas oli dan dapat mengurangi kemampuan film mempertahankan pemisahan permukaan pada kondisi operasi tertentu. Penilaian tebal film minimum perlu memakai sifat oli pada temperatur operasi, bukan hanya pada temperatur acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan perubahan viskositas dengan model temperatur sederhana dan menjelaskan akibatnya terhadap tebal film minimum. Pembaca dapat menghitung rasio λ dari tebal film minimum dan kekasaran gabungan permukaan.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam rentang temperatur terbatas, pendekatan μ(T) = μref exp[−β(T − Tref)] dapat digunakan untuk menggambarkan penurunan viskositas, dengan β dalam K⁻¹. Perubahan viskositas memengaruhi pembentukan tekanan dan tebal film, tetapi hubungan kuantitatifnya bergantung pada geometri, beban, kecepatan, dan kondisi termal sehingga tidak boleh diganti dengan satu faktor universal. Sebagai ukuran pemisahan relatif, λ = hmin/√(Rq1² + Rq2²); jika hmin turun dari 8,0 μm menjadi 6,0 μm dan kekasaran gabungan 0,40 μm, λ berubah dari 20 menjadi 15. Pengaruh sifat material dan keadaan kontak perlu dinilai bersama kondisi operasi (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>μ(T) adalah viskositas dinamis pada temperatur T dalam Pa·s; μref adalah viskositas pada temperatur acuan Tref dalam Pa·s; β adalah koefisien sensitivitas temperatur dalam K⁻¹; hmin adalah tebal film minimum dalam μm atau m; Rq1 dan Rq2 adalah kekasaran kuadrat rata-rata dua permukaan dalam satuan panjang yang sama; λ adalah rasio tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi sifat, hitung μ(T) = μref exp[−β(T − Tref)]. Untuk pemisahan permukaan, hitung kekasaran gabungan σ = √(Rq1² + Rq2²), lalu λ = hmin/σ dengan seluruh panjang dalam satuan yang sama. Contoh λ: σ = √(0,30² + 0,2646²) μm ≈ 0,40 μm; λawal = 8,0/0,40 = 20; λpanas = 6,0/0,40 = 15. Nilai hmin pada temperatur operasi harus diperoleh dari analisis bantalan yang sesuai, bukan dari rasio viskositas saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: oli memiliki μref = 0,040 Pa·s pada Tref = 40 °C, β = 0,030 K⁻¹, dan temperatur operasi 60 °C. μ(60) = 0,040 × exp[−0,030 × (60 − 40)] = 0,040 × exp(−0,6) ≈ 0,02195 Pa·s. Jika analisis pada kondisi operasi memberikan hmin = 6,0 μm dan Rq1 = 0,30 μm serta Rq2 = 0,2646 μm, σ ≈ 0,40 μm dan λ = 6,0/0,40 = 15. Latihan: untuk μref = 0,060 Pa·s pada 40 °C, β = 0,025 K⁻¹, dan temperatur 70 °C, hitung μ(T); jika hmin = 4,5 μm dan σ = 0,30 μm, hitung λ.</p>
  <h4>Batas Cakupan</h4>
  <p>Model eksponensial hanya pendekatan pada rentang temperatur yang sesuai dengan data oli dan tidak menggantikan kurva viskositas-temperatur pabrikan. Perhitungan ukuran bantalan, beban rancangan, dan pemilihan rasio L/D diserahkan ke Buku 06; mekanisme keausan dan persamaan Archard diserahkan ke Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan kenaikan temperatur dari Subbab C untuk memperbarui viskositas dan menilai film pada kondisi operasi. Evaluasi tersebut mengantar pada pemeriksaan batas temperatur aman di Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menghitung λ dengan hmin dalam μm tetapi kekasaran dalam m tanpa konversi, sehingga hasil meleset sejuta kali. Hindari pula menyimpulkan bahwa penurunan viskositas menghasilkan perubahan hmin dengan perbandingan yang selalu linier.</p>
  </details>
  <details>
  <summary><h3>E. Batas suhu operasi aman untuk mencegah oksidasi oli dan kerusakan lapisan bantalan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penetapan batas temperatur operasi berdasarkan spesifikasi oli, bahan bantalan, sistem pasokan, dan kondisi kerja. Batas temperatur diperlakukan sebagai kriteria rekayasa khusus sistem, bukan sebagai satu nilai universal untuk semua bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan temperatur oli terukur dengan batas yang ditetapkan pabrikan dan menghitung margin temperatur. Pembaca dapat menyusun tindakan pemeriksaan saat margin keselamatan menipis atau batas operasi terlampaui.</p>
  <h4>Poin bahasan</h4>
  <p>Temperatur tinggi mempercepat oksidasi oli dan dapat menurunkan kemampuan pelumasannya, sedangkan batas bahan lapisan bantalan bergantung pada material, ikatan lapisan, dan rancangan. Batas kerja harus ditentukan dari spesifikasi oli dan bantalan, lalu dibandingkan dengan temperatur oli yang diukur pada lokasi yang ditetapkan. Jika batas sistem adalah 100 °C dan temperatur terukur 85 °C, margin temperatur adalah 15 °C; angka ini hanya contoh kriteria, bukan batas universal. Penilaian kerusakan termal dan degradasi pelumas perlu mempertimbangkan kondisi operasi serta pemeliharaan (Stachowiak & Batchelor, 2014; Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Top adalah temperatur operasi terukur dalam °C; Tbatas adalah batas temperatur yang ditetapkan berdasarkan spesifikasi sistem dalam °C; M adalah margin temperatur dalam °C, dengan M = Tbatas − Top. Kenaikan atau selisih temperatur dalam °C memiliki nilai numerik yang sama dengan selisih dalam K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan Tbatas dari data pabrikan oli dan bantalan serta definisikan lokasi pengukuran. Ukur Top pada kondisi operasi yang relevan, lalu hitung M = Tbatas − Top. Contoh: M = 100 − 85 = 15 °C. Jika M ≤ 0 °C, kondisi telah mencapai atau melampaui batas yang ditetapkan; hentikan atau kurangi operasi sesuai prosedur keselamatan dan periksa sebab termal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas temperatur yang ditetapkan untuk sistem tertentu ialah 100 °C, sedangkan temperatur oli terukur 85 °C. Margin M = 100 − 85 = 15 °C; sistem masih 15 °C di bawah batas tersebut, tetapi keputusan operasi tetap harus mengikuti spesifikasi dan tren temperatur. Latihan: suatu sistem memiliki Tbatas = 95 °C dan Top = 88 °C; hitung margin temperatur dan nyatakan apakah batas telah terlampaui.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada satu batas temperatur aman yang berlaku bagi semua jenis oli, material bantalan, dan rancangan; data pabrikan serta prosedur operasi setempat menjadi acuan. Subbab ini tidak menetapkan formulasi oli atau batas material generik dan tidak membahas pelumasan grease maupun grading NLGI, yang menjadi cakupan Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Penilaian batas aman menggabungkan neraca energi pada Subbab C dengan perubahan viskositas dan tebal film pada Subbab D. Hasil pemantauan temperatur dapat menjadi dasar pemeriksaan sistem pasokan oli, pelepasan panas, dan kondisi bantalan dalam kegiatan pemeliharaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap temperatur batas dari satu jenis oli berlaku untuk seluruh oli atau mengukur temperatur di lokasi yang berbeda dari lokasi acuan spesifikasi. Cantumkan sumber batas dan lokasi pengukuran, lalu bandingkan nilai yang setara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Pelumasan Hidrostatik dan Perbandingan Sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pelumasan hidrostatik sebagai sistem yang membentuk film melalui tekanan dari pompa, termasuk peran pembatas aliran dan kebutuhan dayanya. Pembahasan membandingkannya secara konseptual dengan pelumasan hidrodinamik, tanpa merancang dimensi bantalan atau menentukan kapasitas beban menurut prosedur desain. Fokusnya adalah prinsip kerja, besaran dasar, asumsi perhitungan, dan pemilihan awal berdasarkan kondisi operasi.</p>
  <details>
  <summary><h3>A. Prinsip penopangan beban menggunakan tekanan pompa eksternal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa tekanan suplai dari pompa dapat membentuk film dan menghasilkan gaya angkat meskipun belum ada gerak relatif. Hubungan antara tekanan rata-rata, luas efektif, dan beban diperkenalkan sebagai model dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan sumber tekanan hidrostatik dari tekanan yang dibangkitkan oleh gerak pada pelumasan hidrodinamik. Pembaca dapat menghitung gaya angkat ideal dari tekanan dan luas efektif dengan satuan SI yang konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Pompa memasok fluida bertekanan ke celah bantalan, sehingga tekanan dalam film menghasilkan gaya normal yang menopang permukaan. Untuk pendekatan tekanan seragam, gaya angkat adalah hasil kali tekanan ukur dengan luas efektif, sedangkan distribusi tekanan nyata dipengaruhi geometri dan aliran keluar. Sebagai contoh, tekanan ukur 2,0 MPa pada luas efektif 0,010 m² menghasilkan gaya ideal 20.000 N. Tekanan hidrostatik tersedia tanpa mengandalkan kecepatan permukaan, berbeda dari pembentukan tekanan hidrodinamik yang memerlukan gerak relatif (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan ukur p adalah tekanan fluida relatif terhadap tekanan lingkungan, dalam Pa; luas efektif A dalam m²; dan gaya angkat W dalam N. Dalam model seragam, p = W/A. Celah film h dinyatakan dalam m atau μm; tekanan aktual p(x,y) dapat berubah terhadap posisi. Notasi yang digunakan mencakup π, δ untuk perubahan celah, α untuk koefisien, φ untuk sudut, λ untuk rasio film, ω untuk kecepatan sudut, serta °, ′, ″ untuk satuan sudut; √ dan ² menyatakan akar dan kuadrat, sedangkan ≤, ≥, ≠, dan ∈ menyatakan relasi matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Model dasar: W = pA. Prosedur: ubah p dari MPa menjadi Pa, hitung luas efektif dalam m², kalikan p dengan A, lalu nyatakan hasil dalam N. Untuk tekanan tidak seragam, gunakan W = ∫A p(x,y) dA; pendekatan tekanan rata-rata memberi W ≈ p̄A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 2,0 MPa = 2,0 × 10⁶ Pa dan A = 0,010 m². Maka W = pA = (2,0 × 10⁶)(0,010) = 20.000 N. Latihan: tekanan ukur 1,5 MPa bekerja pada luas efektif 0,012 m²; hitung gaya angkat ideal dalam N.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan tekanan seragam dan mengabaikan deformasi, kebocoran, serta rugi tekanan pada saluran. Penentuan ukuran bantalan, kapasitas beban desain, dan pemilihan rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman tekanan dan gaya menjadi prasyarat untuk menilai dukungan beban ketika poros tidak bergerak. Konsep ini dilanjutkan pada subbab B melalui kondisi saat start, berhenti, dan kecepatan nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah mengalikan tekanan dalam MPa dengan luas dalam m² lalu menuliskan hasil seolah-olah satuannya N; tekanan harus lebih dahulu dikonversi ke Pa. Tekanan ukur juga tidak boleh dicampur dengan tekanan absolut tanpa menetapkan acuan.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan kapasitas beban pada kecepatan nol (saat start dan berhenti)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kemampuan sistem hidrostatik mempertahankan film ketika kecepatan permukaan nol, sehingga kontak langsung saat awal gerak atau penghentian dapat dikurangi. Perhatian diberikan pada kebutuhan tekanan suplai dan pemeriksaan ketebalan film terhadap kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerangkan mengapa tekanan pompa eksternal memungkinkan penopangan pada kecepatan nol. Pembaca dapat menghitung gaya ideal dan rasio λ dari ketebalan film serta kekasaran gabungan untuk menilai pemisahan permukaan secara awal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada bantalan hidrostatik, pompa mempertahankan tekanan di dalam kantong bantalan saat kecepatan relatif sama dengan nol. Karena itu, gaya angkat dapat tersedia saat start dan berhenti, selama suplai tekanan berfungsi dan celah belum tertutup. Pemeriksaan awal pemisahan permukaan dapat memakai rasio λ, yaitu ketebalan film minimum dibagi kekasaran gabungan RMS kedua permukaan. Nilai λ tidak menggantikan analisis deformasi, kontaminasi, atau transien tekanan (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan relatif U dinyatakan dalam m/s; kondisi diam berarti U = 0 m/s. Ketebalan film minimum hₘᵢₙ dinyatakan dalam m atau μm. Kekasaran gabungan RMS σ = √(σ₁² + σ₂²), dengan σ₁ dan σ₂ dalam m. Rasio λ = hₘᵢₙ/σ tidak berdimensi; W adalah gaya angkat dalam N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tekanan seragam, W = pA. Untuk pemeriksaan pemisahan, hitung σ = √(σ₁² + σ₂²), lalu λ = hₘᵢₙ/σ. Prosedur: tetapkan hₘᵢₙ dan kedua nilai kekasaran dalam satuan yang sama, hitung σ, kemudian bagi hₘᵢₙ dengan σ; nyatakan U = 0 m/s secara eksplisit untuk kondisi diam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 1,2 MPa dan A = 0,008 m², sehingga W = (1,2 × 10⁶ Pa)(0,008 m²) = 9.600 N pada U = 0 m/s. Jika hₘᵢₙ = 20 μm, σ₁ = 0,6 μm, dan σ₂ = 0,8 μm, maka σ = √(0,6² + 0,8²) μm = 1,0 μm dan λ = 20/1,0 = 20. Latihan: pada U = 0 m/s, p = 0,9 MPa, A = 0,006 m², hₘᵢₙ = 12 μm, σ₁ = 0,5 μm, dan σ₂ = 0,7 μm; hitung W dan λ.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio λ merupakan indikator geometris sederhana dan bukan jaminan bahwa tidak terjadi kontak lokal. Analisis transien saat tekanan belum terbentuk, pemilihan pompa cadangan, dan rancangan sistem keselamatan berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan hubungan tekanan-gaya dari subbab A dan memperluasnya ke keadaan tanpa gerak. Subbab C menjelaskan bagaimana pembatas aliran membantu mempertahankan tekanan dan kekakuan film ketika celah berubah.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi adalah menganggap kecepatan nol selalu berarti film hilang; pada sistem hidrostatik, tekanan eksternal dapat menopang beban. Saat menghitung λ, kekasaran gabungan harus dihitung dengan akar jumlah kuadrat, bukan dengan menjumlahkan nilai RMS secara langsung.</p>
  </details>
  <details>
  <summary><h3>C. Peran pembatas aliran (kapiler dan orifis) dalam menjaga kekakuan film</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi kapiler dan orifis dalam mengatur debit menuju kantong bantalan serta hubungan perubahan celah dengan perubahan tekanan. Contoh kuantitatif memperlihatkan pengaruh diameter kapiler terhadap aliran dalam model laminar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan pembatas aliran kapiler dari orifis berdasarkan prinsip alirannya. Pembaca dapat menghitung debit kapiler dengan persamaan Hagen–Poiseuille dan menjelaskan secara kualitatif bagaimana pembatas membantu menghasilkan kekakuan film.</p>
  <h4>Poin bahasan</h4>
  <p>Pembatas aliran mengatur debit dari saluran suplai menuju kantong bantalan; kapiler memanfaatkan tahanan viskos dalam saluran sempit, sedangkan orifis mengandalkan kehilangan tekanan pada lubang pendek. Ketika celah bantalan mengecil, aliran keluar cenderung berkurang dan tekanan kantong dapat meningkat, sehingga sistem memberi respons pemulih terhadap perubahan celah. Respons tersebut bergantung pada karakteristik pembatas, viskositas, tekanan suplai, dan kebocoran celah. Model kapiler laminar dapat dihitung dengan persamaan Hagen–Poiseuille (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Debit Q dinyatakan dalam m³/s; diameter dalam kapiler d dan panjang kapiler ℓ dalam m; beda tekanan Δp dalam Pa; viskositas dinamik μ dalam Pa·s. Kekakuan film K didefinisikan sebagai besar perubahan gaya terhadap perubahan celah, K = |dW/dh|, dengan satuan N/m. Untuk fluida Newtonian dan aliran laminar berkembang penuh di kapiler bundar, faktor geometri aliran adalah d⁴.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kapiler bundar: Q = πd⁴Δp/(128μℓ). Langkah: konversi d dan ℓ ke m, gunakan μ dalam Pa·s serta Δp dalam Pa, hitung Q dalam m³/s, lalu periksa bahwa aliran berada dalam rezim laminar. Untuk orifis, pendekatan dasar Q = C_d A_o √(2Δp/ρ), dengan C_d tak berdimensi, luas orifis A_o dalam m², dan massa jenis ρ dalam kg/m³.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d = 2,0 mm = 0,0020 m, ℓ = 0,050 m, μ = 0,030 Pa·s, dan Δp = 1,0 MPa = 1,0 × 10⁶ Pa. Q = π(0,0020)⁴(1,0 × 10⁶)/[128(0,030)(0,050)] = 2,62 × 10⁻⁴ m³/s. Latihan: kapiler memiliki d = 1,5 mm, ℓ = 0,040 m, μ = 0,025 Pa·s, dan Δp = 0,80 MPa; hitung Q dengan asumsi aliran laminar.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan kapiler mengasumsikan fluida Newtonian, aliran laminar berkembang penuh, suhu dan viskositas konstan, serta tidak ada rugi masuk yang berarti. Pemilihan dimensi pembatas untuk bantalan tertentu dan pemodelan jaringan saluran lengkap bukan bagian dari prosedur desain dalam subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab C menghubungkan kapasitas penopangan pada subbab B dengan kebutuhan pengaturan debit agar tekanan kantong tidak hilang saat celah berubah. Debit hasil perhitungan menjadi masukan bagi estimasi kebutuhan pompa dan daya pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung umum adalah memakai diameter dalam milimeter tanpa mengubahnya ke meter, padahal debit kapiler sebanding dengan d⁴. Menggunakan persamaan kapiler untuk orifis pendek juga keliru karena keduanya memiliki mekanisme kehilangan tekanan berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan laju aliran pompa dan daya pemompaan dasar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan neraca debit dan daya hidraulik yang diperlukan untuk memasok bantalan hidrostatik. Pemeriksaan bilangan Reynolds dan tegangan geser diberikan sebagai pengecekan dasar pada contoh aliran di saluran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya hidraulik dan daya masuk pompa dari debit, beda tekanan, serta efisiensi. Pembaca dapat menghitung kecepatan rata-rata, bilangan Reynolds, dan tegangan geser dinding untuk saluran bundar dengan asumsi aliran laminar.</p>
  <h4>Poin bahasan</h4>
  <p>Debit pompa harus mencukupi jumlah aliran yang masuk ke kantong dan kebocoran melalui celah, dengan tambahan kebutuhan untuk pengisian atau kebocoran saluran bila relevan. Daya hidraulik ideal adalah hasil kali beda tekanan dan debit; daya masuk lebih besar apabila efisiensi pompa kurang dari satu. Pada saluran bundar, bilangan Reynolds dapat dipakai untuk memeriksa kesesuaian asumsi laminar, sedangkan tegangan geser dinding dapat diperkirakan dari gradien tekanan. Perhitungan ini memberi estimasi dasar, bukan kurva kinerja pompa atau rancangan termal lengkap (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q adalah debit dalam m³/s; Δp adalah beda tekanan dalam Pa; Pₕ adalah daya hidraulik dalam W; Pₘ adalah daya masuk poros atau listrik dalam W; ηₚ adalah efisiensi pompa tak berdimensi. Untuk pipa bundar, D adalah diameter dalam m, v adalah kecepatan rata-rata dalam m/s, ρ adalah massa jenis dalam kg/m³, dan μ adalah viskositas dinamik dalam Pa·s. Bilangan Reynolds Re tidak berdimensi; tegangan geser τ dinyatakan dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pₕ = ΔpQ dan Pₘ = Pₕ/ηₚ. Untuk saluran bundar, v = 4Q/(πD²), Re = ρvD/μ, dan bagi aliran laminar berkembang penuh τw = 8μv/D = ΔpD/(4ℓ). Prosedur: hitung v, evaluasi Re terhadap batas rezim yang sesuai, hitung daya hidraulik, lalu bagi dengan efisiensi untuk memperoleh daya masuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Q = 1,20 × 10⁻⁴ m³/s, Δp = 4,0 MPa, ηₚ = 0,75, D = 0,0080 m, ρ = 850 kg/m³, dan μ = 0,030 Pa·s. Pₕ = (4,0 × 10⁶)(1,20 × 10⁻⁴) = 480 W; Pₘ = 480/0,75 = 640 W. Luas saluran = πD²/4 = 5,03 × 10⁻⁵ m², sehingga v = 2,39 m/s dan Re = (850)(2,39)(0,0080)/0,030 = 541, konsisten dengan aliran laminar dalam pipa lurus. Tegangan geser dinding τw = 8(0,030)(2,39)/0,0080 = 71,7 Pa. Latihan: Q = 8,0 × 10⁻⁵ m³/s, Δp = 3,0 MPa, ηₚ = 0,80, D = 0,0060 m, ρ = 900 kg/m³, dan μ = 0,040 Pa·s; hitung Pₕ, Pₘ, v, Re, dan τw.</p>
  <h4>Batas Cakupan</h4>
  <p>Model menganggap fluida tak termampatkan, sifat fluida konstan, dan rugi pada komponen selain beda tekanan yang diberikan tidak dihitung terpisah. Pemilihan pompa komersial, perhitungan kenaikan suhu sistem, serta analisis jaringan lengkap diserahkan kepada perancangan sistem pelumasan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini memakai debit pembatas dari subbab C dan mengubahnya menjadi kebutuhan daya yang dapat dibandingkan antarsistem. Hasil perhitungan daya menjadi dasar pembahasan efisiensi energi pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan daya hidraulik dengan daya masuk tanpa memperhitungkan efisiensi pompa. Kesalahan lain ialah menggunakan viskositas dalam cP langsung pada rumus SI; 1 cP = 0,001 Pa·s, sehingga satuan harus dikonversi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi energi sistem hidrostatik versus hidrodinamik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kebutuhan energi pompa eksternal pada sistem hidrostatik dengan pembangkitan film melalui gerak relatif pada sistem hidrodinamik. Perbandingan dilakukan secara bersyarat karena rugi energi, kondisi start, dan tugas operasi berbeda antarperalatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi sumber konsumsi daya utama pada kedua sistem dan menjelaskan pengaruh durasi operasi terhadap energi total. Pembaca dapat menghitung energi dari daya dan waktu serta membandingkan dua skenario dengan asumsi yang dinyatakan.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem hidrostatik memerlukan daya untuk menghasilkan aliran bertekanan, termasuk ketika poros diam, tetapi memberi kapasitas film pada kecepatan nol. Sistem hidrodinamik membentuk tekanan melalui gerak relatif dan tetap mengalami rugi viskos, tetapi tidak selalu memerlukan pompa tekanan tinggi khusus untuk membentuk film. Perbandingan efisiensi harus memasukkan rugi pompa, rugi geser, kebocoran, kondisi start, dan lama operasi, bukan hanya membandingkan daya puncak. Karena itu, sistem hidrostatik tidak selalu lebih boros atau lebih hemat; hasilnya bergantung pada siklus tugas dan kebutuhan penopangan (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi E dinyatakan dalam J atau kWh; daya P dalam W; dan waktu t dalam s. Energi listrik atau mekanis untuk daya konstan dihitung sebagai E = Pt. Daya geser fluida secara umum adalah Pgeser = FgeserU, dengan gaya geser Fgeser dalam N dan kecepatan relatif U dalam m/s. Efisiensi keseluruhan η adalah rasio daya berguna terhadap daya masukan, tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sistem hidrostatik, estimasi daya masukan pompa Pₘ = ΔpQ/ηₚ. Energi selama waktu operasi t adalah Eₘ = Pₘt. Untuk pembanding hidrodinamik, jumlahkan daya geser dan rugi lain yang relevan; energi totalnya Eₕ = Pₕyd t. Langkah perbandingan: samakan beban, lama operasi, keadaan start/berhenti, dan batas sistem; hitung daya tiap komponen; kalikan dengan durasi masing-masing keadaan; lalu bandingkan energi total dalam J atau kWh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sistem hidrostatik memerlukan daya masuk pompa 640 W selama 2,0 jam, sehingga energinya 640 W × 7.200 s = 4,608 × 10⁶ J = 1,28 kWh. Sebuah sistem hidrodinamik pada tugas pembanding memiliki rugi geser dan rugi terkait sebesar 900 W selama 2,0 jam; energinya 900 × 7.200 = 6,48 × 10⁶ J = 1,80 kWh. Dalam skenario terbatas ini, energi hidrostatik lebih rendah 0,52 kWh, tetapi hasil tidak berlaku umum karena kondisi operasi dan rugi aktual dapat berubah. Latihan: sistem hidrostatik memakai daya masuk 500 W selama 3,0 jam, sedangkan sistem hidrodinamik mengalami rugi 620 W selama waktu yang sama; hitung energi keduanya dalam kWh dan selisihnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh perbandingan menganggap daya konstan dan membandingkan tugas serta durasi yang sama; daya aktual dapat berubah terhadap beban, suhu, viskositas, dan kecepatan. Pembahasan tidak memilih ukuran bantalan, menghitung beban desain, atau menetapkan rasio L/D, yang menjadi cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum konsep tekanan, debit, dan daya dari subbab A sampai D untuk mendukung pemilihan awal prinsip pelumasan. Pembahasan juga melengkapi konteks buku mengenai pembentukan film tanpa menggantikan analisis hidrodinamik dan elasto-hidrodinamik pada bagian lain.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan daya pompa hidrostatik dengan daya geser hidrodinamik tanpa menyamakan beban dan durasi menghasilkan kesimpulan efisiensi yang menyesatkan. Pastikan satuan waktu konsisten; untuk konversi ke kWh, bagi energi dalam joule dengan 3,6 × 10⁶.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Dasar Mekanika Kontak Hertz untuk Elemen Mesin Berbeban Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan geometri dan tekanan pada kontak Hertz sebagai landasan untuk memahami pembentukan film pada kontak non-konformal. Pembahasan mencakup kontak garis dan titik, jari-jari serta modulus tereduksi, dan keterbatasan teori hidrodinamik klasik. Perhitungan pemilihan ukuran bantalan, beban rancangan, rasio L/D, keausan, dan pelumasan grease berada di luar cakupan bab ini.</p>
  <details>
  <summary><h3>A. Perbedaan kontak konformal (jurnal) dan non-konformal (roda gigi, bantalan bola)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan geometri kontak konformal pada jurnal dan bantalan luncur dari kontak lokal non-konformal pada roda gigi dan bantalan bola. Fokusnya ialah hubungan antara bentuk permukaan, luas kontak, dan tekanan lokal sebelum terbentuknya film pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengklasifikasikan sedikitnya empat contoh elemen mesin sebagai kontak konformal atau non-konformal. Pembaca juga dapat menjelaskan secara kuantitatif mengapa beban yang sama dapat menghasilkan tekanan lokal berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Kontak konformal memiliki permukaan yang bentuknya saling menyesuaikan, sehingga daerah geometris yang berdekatan relatif luas, seperti pasangan jurnal dan bantalan luncur. Kontak non-konformal bermula pada daerah kecil yang dapat dimodelkan sebagai kontak garis atau titik, seperti kontak gigi dan bola dengan lintasannya. Sebagai ilustrasi, gaya 1.000 N yang tersebar pada 100 mm² menghasilkan tekanan nominal 10 MPa, sedangkan gaya sama pada 1 mm² menghasilkan 1.000 MPa. Klasifikasi geometri ini penting karena tekanan dan perubahan bentuk elastis menjadi masukan bagi analisis EHL (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontak konformal adalah kontak dengan kelengkungan permukaan pasangan yang saling menyesuaikan pada daerah berukuran nyata; kontak non-konformal adalah kontak yang pada pendekatan awal terjadi pada garis atau titik dan melebar akibat deformasi elastis. Tekanan nominal p̄ = W/A dinyatakan dalam Pa, dengan W gaya normal dalam N dan A luas dalam m²; tekanan Hertz lokal tidak sama dengan p̄.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan nominal dihitung dengan p̄ = W/A. Prosedur: identifikasi bentuk permukaan sebelum pembebanan; tentukan apakah daerah pendekatan berupa bidang luas, garis, atau titik; hitung p̄ bila luas nominal diketahui; lalu gunakan model Hertz untuk kontak non-konformal, bukan p̄ sebagai pengganti tekanan puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W = 1.000 N pada luas nominal 100 mm² = 1,0 × 10⁻⁴ m² menghasilkan p̄ = 1.000/(1,0 × 10⁻⁴) = 1,0 × 10⁷ Pa = 10 MPa. Jika luasnya 1 mm² = 1,0 × 10⁻⁶ m², p̄ = 1.000 MPa; angka ini tekanan nominal, bukan tekanan puncak Hertz. Latihan: Tentukan tekanan nominal untuk beban 600 N yang tersebar pada luas 30 mm²; nyatakan hasil dalam Pa dan MPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Klasifikasi ini mengasumsikan permukaan halus dan pembebanan normal untuk memperkenalkan geometri, bukan untuk menentukan umur atau keamanan komponen. Pemilihan ukuran bantalan, beban rancangan, dan rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman gaya, luas, tekanan, dan kelengkungan dasar. Klasifikasi kontak menjadi masukan untuk menentukan jari-jari ekivalen dan modulus elastisitas tereduksi pada subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyamakan tekanan nominal dengan tekanan puncak Hertz atau menganggap kontak bola selalu mempunyai luas kontak tetap. Hindari kesalahan tersebut dengan membedakan luas geometris awal dari bidang kontak yang terbentuk setelah deformasi.</p>
  </details>
  <details>
  <summary><h3>B. Definisi jari-jari ekivalen R′ dan modulus elastisitas tereduksi E′</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara mereduksi dua permukaan melengkung dan dua bahan elastis menjadi parameter kontak ekuivalen. Tanda kelengkungan harus dipilih konsisten dengan arah kelengkungan dan konfigurasi kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung R′ dan E′ dari jari-jari, modulus Young, serta rasio Poisson dua benda. Pembaca dapat menyebutkan satuan hasil dan memeriksa apakah nilai jari-jari ekuivalen sesuai dengan geometri kontak.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk dua silinder dengan sumbu sejajar dan kelengkungan searah, 1/R′ = 1/R₁ + 1/R₂; geometri cekung memerlukan tanda kelengkungan yang sesuai, sehingga konvensi tanda harus dinyatakan. Modulus tereduksi memenuhi 1/E′ = (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂, dengan E dalam Pa dan ν tanpa satuan. Untuk dua baja identik dengan E = 210 GPa dan ν = 0,30, diperoleh E′ = 115,4 GPa. Parameter tereduksi ini memungkinkan deformasi elastis kedua benda dianalisis sebagai satu kontak ekuivalen (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R′ adalah jari-jari kelengkungan ekuivalen dalam m, ditentukan dari kelengkungan gabungan kedua permukaan; untuk dua permukaan cembung yang saling bersentuhan, 1/R′ = 1/R₁ + 1/R₂. E′ adalah modulus elastisitas tereduksi dalam Pa, dengan 1/E′ = (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂; E₁ dan E₂ ialah modulus Young dalam Pa, sedangkan ν₁ dan ν₂ ialah rasio Poisson tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua permukaan cembung: R′ = 1/(1/R₁ + 1/R₂). Untuk bahan elastis: E′ = 1/[(1 − ν₁²)/E₁ + (1 − ν₂²)/E₂]. Prosedur: ubah semua jari-jari ke m dan modulus ke Pa; tetapkan tanda kelengkungan; hitung jumlah kebalikan jari-jari; hitung jumlah kelenturan elastis; ambil kebalikan masing-masing jumlah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R₁ = 10 mm = 0,010 m dan R₂ = 20 mm = 0,020 m, maka R′ = 1/(100 + 50) = 0,006667 m. Untuk dua baja identik, E₁ = E₂ = 210 × 10⁹ Pa dan ν₁ = ν₂ = 0,30; E′ = 210 × 10⁹/[2(1 − 0,30²)] = 115,4 × 10⁹ Pa = 115,4 GPa. Latihan: Hitung R′ untuk R₁ = 15 mm dan R₂ = 30 mm, serta E′ untuk dua bahan identik dengan E = 200 GPa dan ν = 0,28.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini berlaku dalam pendekatan elastis linier, deformasi kecil, dan geometri lokal yang dapat direpresentasikan dengan kelengkungan utama. Plastisitas, kekasaran, tegangan sisa, dan kelengkungan dengan orientasi umum memerlukan analisis tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah klasifikasi geometri kontak pada subbab A serta pengetahuan modulus Young dan rasio Poisson. Nilai R′ dan E′ menjadi masukan langsung bagi rumus lebar dan tekanan pada kontak garis dan titik di subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah menjumlahkan jari-jari secara langsung, menggunakan mm bersama Pa tanpa konversi, atau menghilangkan kuadrat rasio Poisson. Periksa dimensi dan gunakan kebalikan jari-jari serta kebalikan modulus sesuai definisi.</p>
  </details>
  <details>
  <summary><h3>C. Lebar bidang kontak dan tekanan puncak Hertz untuk kontak garis (silinder)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kontak dua silinder sejajar yang dimodelkan sebagai kontak garis, lalu melebar menjadi pita akibat deformasi elastis. Hubungan yang dibahas mengaitkan beban per satuan panjang dengan lebar setengah pita dan tekanan puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung lebar setengah kontak a dan tekanan puncak p₀ dari beban per satuan panjang, R′, dan E′. Pembaca dapat memeriksa dimensi hasil dan membedakan lebar penuh 2a dari setengah lebar a.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kontak garis elastis Hertz, setengah lebar kontak ialah a = √(4wR′/(πE′)), sedangkan lebar penuh pita ialah 2a. Tekanan sepanjang lebar mengikuti distribusi elips dan mencapai puncak p₀ = 2w/(πa), dengan w beban per satuan panjang dalam N/m. Bila w = 10.000 N/m, R′ = 0,010 m, dan E′ = 115 GPa, hasilnya a ≈ 3,33 × 10⁻⁵ m dan p₀ ≈ 191,3 MPa. Model Hertz kontak garis dan batas penerapannya dibahas dalam literatur tribologi (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a adalah setengah lebar bidang kontak dalam m; 2a adalah lebar penuh dalam m; w = W/L adalah beban per satuan panjang dalam N/m; p₀ adalah tekanan puncak Hertz dalam Pa; R′ dalam m dan E′ dalam Pa. Distribusi tekanan ideal pada koordinat melintang x ialah p(x) = p₀√(1 − x²/a²) untuk −a ≤ x ≤ a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung a = √(4wR′/(πE′)), lalu hitung lebar penuh 2a dan p₀ = 2w/(πa). Pemeriksaan: w memiliki satuan N/m; wR′/E′ berdimensi m²; p₀ berdimensi N/m² = Pa. Model menganggap silinder panjang, elastis, dan tanpa efek ujung yang dominan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: w = 10.000 N/m, R′ = 0,010 m, dan E′ = 115 × 10⁹ Pa. Maka a = √[(4 × 10.000 × 0,010)/(π × 115 × 10⁹)] = 3,33 × 10⁻⁵ m = 33,3 μm; lebar penuh 2a = 66,5 μm. Tekanan puncak p₀ = 2 × 10.000/[π × 3,327 × 10⁻⁵] ≈ 191,3 × 10⁶ Pa = 191,3 MPa. Latihan: Hitung a, 2a, dan p₀ untuk w = 8.000 N/m, R′ = 0,012 m, dan E′ = 100 GPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini mengandaikan kontak garis yang panjang dibandingkan lebarnya, bahan homogen elastis linier, dan tidak adanya deformasi plastis. Pengaruh film pelumas terhadap bentuk kontak dibahas melalui EHL, bukan dengan mengubah tekanan Hertz secara langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah perhitungan R′ dan E′ pada subbab B. Hasil subbab ini menjadi pembanding bagi kontak titik pada subbab D dan membantu menjelaskan keterbatasan hidrodinamik klasik pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah melaporkan 2a sebagai a atau memakai gaya total W seolah-olah beban per panjang w. Gunakan w = W/L dan nyatakan secara eksplisit apakah hasil lebar merupakan setengah lebar atau lebar penuh.</p>
  </details>
  <details>
  <summary><h3>D. Jari-jari bidang kontak dan tekanan puncak Hertz untuk kontak titik (bola)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan pendekatan Hertz untuk kontak bola atau kontak titik ekuivalen yang membentuk bidang kontak bundar. Perhitungan menghubungkan beban normal dengan jari-jari bidang kontak dan tekanan puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung jari-jari bidang kontak a dan tekanan puncak p₀ untuk kontak titik. Pembaca dapat membedakan jari-jari bidang kontak dari jari-jari kelengkungan ekuivalen R′.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kontak titik Hertz, jari-jari bidang kontak ialah a = [3WR′/(4E′)]^(1/3), dengan W dalam N, R′ dalam m, dan E′ dalam Pa. Tekanan puncaknya adalah p₀ = 3W/(2πa²), sedangkan tekanan menurun secara radial hingga nol di tepi ideal bidang kontak. Untuk W = 1.000 N, R′ = 0,010 m, dan E′ = 115 GPa, diperoleh a ≈ 0,402 mm dan p₀ ≈ 2,95 GPa. Persamaan ini merupakan pendekatan elastis untuk kontak lokal dan menjadi landasan analisis kontak berpelumas (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a adalah jari-jari bidang kontak bundar dalam m; W adalah gaya normal dalam N; R′ adalah jari-jari kelengkungan ekuivalen dalam m; E′ adalah modulus elastisitas tereduksi dalam Pa; p₀ adalah tekanan puncak dalam Pa. Untuk kontak sumbu simetris ideal, p(r) = p₀√(1 − r²/a²) pada 0 ≤ r ≤ a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung a = [3WR′/(4E′)]^(1/3), kemudian hitung p₀ = 3W/(2πa²). Pastikan masukan dalam satuan SI; besaran WR′/E′ berdimensi m³ sehingga akar pangkat tiga menghasilkan m. Luas bidang kontak ialah A = πa².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W = 1.000 N, R′ = 0,010 m, dan E′ = 115 × 10⁹ Pa. Maka a = [3 × 1.000 × 0,010/(4 × 115 × 10⁹)]^(1/3) = 4,027 × 10⁻⁴ m = 0,403 mm. Tekanan puncak p₀ = 3.000/[2π(4,027 × 10⁻⁴)²] = 2,94 × 10⁹ Pa = 2,94 GPa. Latihan: Hitung a dan p₀ untuk W = 500 N, R′ = 0,008 m, dan E′ = 110 GPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan bahan isotropik dan elastis linier, permukaan halus, serta bidang kontak kecil dibandingkan jari-jari kelengkungan. Tekanan tinggi yang menyebabkan plastisitas, kekasaran, dan pengaruh tekanan terhadap viskositas memerlukan model di luar Hertz dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah definisi R′ dan E′ dari subbab B serta pemahaman tekanan puncak dari subbab C. Nilai geometri dan tekanan ini menjadi latar untuk menerangkan mengapa film pada kontak titik membutuhkan teori EHL.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai persamaan kontak garis pada bola atau mencampur a sebagai jari-jari bidang kontak dengan R′ sebagai jari-jari kelengkungan. Pilih persamaan berdasarkan geometri dan periksa kembali satuan hasil sebelum menafsirkan tekanan.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa hidrodinamik klasik gagal menjelaskan film pada kontak non-konformal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan keterbatasan asumsi Reynolds klasik ketika diterapkan pada kontak roda gigi dan bantalan bola yang sempit, bertekanan tinggi, serta mengalami deformasi elastis. Konsep EHL diperkenalkan sebagai kerangka yang menggabungkan aliran fluida, perubahan viskositas, dan deformasi kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan asumsi hidrodinamik klasik yang tidak memadai pada kontak non-konformal dan menjelaskan fungsi tiga pengaruh utama dalam EHL. Pembaca dapat menghitung bilangan Reynolds, tegangan geser Couette, debit perkiraan, daya geser, dan rasio lambda dari data sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan Reynolds klasik lazimnya menganggap celah tipis dengan geometri yang ditentukan, viskositas tetap, dan permukaan yang tidak berubah bentuk; asumsi ini tidak memadai saat tekanan kontak menaikkan viskositas dan mengubah bentuk elastis permukaan. Kontak Hertz sempit dapat memiliki tekanan puncak gigapascal, sehingga analisis EHL menggabungkan persamaan aliran, hubungan tekanan-viskositas, dan deformasi elastis. Sebagai pemeriksaan skala, fluida dengan ρ = 850 kg/m³, η = 0,020 Pa·s, U = 1,0 m/s, dan h = 1,0 μm menghasilkan bilangan Reynolds celah Re = ρUh/η = 0,0425; tegangan geser Couette ηU/h = 20.000 Pa. Rasio lambda menghubungkan tebal film dengan kekasaran gabungan dan membantu menilai pemisahan permukaan, tetapi bukan pengganti penyelesaian EHL (Hamrock dkk., 2004; Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EHL adalah pelumasan pada kontak bermuatan tinggi ketika tekanan fluida mengubah viskositas dan tekanan kontak menyebabkan deformasi elastis yang memengaruhi ketebalan film. Untuk pemeriksaan skala, Re = ρUh/η tanpa satuan; τ = ηU/h dalam Pa; q′ ≈ Uh/2 dalam m²/s per satuan lebar; λ = hmin/σ, dengan hmin dan kekasaran gabungan σ dalam m. Debit Q = q′b dalam m³/s untuk lebar b dalam m, sedangkan daya geser perkiraan P = τUA dalam W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Re = ρUh/η, τ = ηU/h, q′ = Uh/2, Q = q′b, P = τUA, dan λ = hmin/σ. Contoh skala: ρ = 850 kg/m³, U = 1,0 m/s, h = 1,0 × 10⁻⁶ m, η = 0,020 Pa·s, b = 0,010 m, A = 1,0 × 10⁻⁴ m², hmin = 0,50 μm, dan σ = 0,25 μm. Rumus-rumus aliran ini hanya pemeriksaan sederhana, bukan solusi lengkap tekanan maupun gaya angkat pada kontak EHL.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan data pada definisi, Re = 850 × 1,0 × 10⁻⁶/0,020 = 0,0425; τ = 0,020 × 1,0/(1,0 × 10⁻⁶) = 20.000 Pa. Debit perkiraan Q = (1,0 × 10⁻⁶ × 1,0/2) × 0,010 = 5,0 × 10⁻⁹ m³/s; daya geser P = 20.000 × 1,0 × 1,0 × 10⁻⁴ = 2,0 W. Rasio lambda λ = 0,50/0,25 = 2,0. Data η = 0,020 Pa·s dapat diperlakukan sebagai nilai pada 40 °C untuk contoh, tetapi viskositas EHL nyata berubah terhadap tekanan dan suhu. Latihan: Untuk ρ = 900 kg/m³, η = 0,030 Pa·s, U = 2,0 m/s, h = 0,80 μm, b = 0,012 m, A = 1,2 × 10⁻⁴ m², hmin = 0,60 μm, dan σ = 0,20 μm, hitung Re, τ, Q, P, dan λ.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh numerik Reynolds, geser, debit, dan daya menggunakan pendekatan celah seragam dan aliran Couette sederhana, sehingga tidak memberikan gaya angkat atau distribusi tekanan EHL yang lengkap. Perhitungan tebal film EHL dan distribusi tekanan terkopel berada di luar penurunan dasar bab ini; pelumasan grease dan grading NLGI dibahas dalam Buku 75, sedangkan keausan dan persamaan Archard dibahas dalam Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah konsep kontak non-konformal pada subbab A dan tekanan Hertz pada subbab C serta D. Subbab ini menghubungkan mekanika kontak dengan pembentukan film pelumas yang menjadi fokus pembahasan EHL selanjutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menganggap bilangan Reynolds kecil membuktikan tekanan EHL kecil, atau menganggap viskositas tetap pada tekanan gigapascal. Hindari keduanya dengan membedakan skala inersia dari tekanan kontak dan dengan menyatakan bahwa EHL memerlukan keterkaitan aliran, viskositas-tekanan, serta deformasi elastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Fisika Pelumasan Elasto-Hidrodinamik (EHL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana deformasi elastis permukaan dan perubahan viskositas akibat tekanan membentuk film pelumas pada kontak EHL. Pembahasan mencakup profil film, distribusi tekanan, parameter tak berdimensi, serta skala tekanan dan ketebalan film yang lazim. Bab ini berfokus pada fisika kontak, bukan prosedur pemilihan ukuran bantalan atau analisis keausan.</p>
  <details>
  <summary><h3>A. Dua efek kunci EHL: deformasi elastis permukaan dan lonjakan viskositas Barus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan keterkaitan antara tekanan kontak, deformasi elastis kedua permukaan, dan kenaikan viskositas pelumas. Model Barus diperkenalkan sebagai pendekatan untuk menggambarkan pengaruh tekanan terhadap viskositas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan peran dua efek utama EHL dan menghitung viskositas pada tekanan tertentu menggunakan persamaan Barus. Pembaca juga mampu membedakan viskositas pada tekanan ambien dari viskositas efektif di zona kontak.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam EHL, tekanan pelumas mendeformasi elastis permukaan sehingga geometri kontak berubah dan film dapat terbentuk pada beban tinggi. Pada saat yang sama, viskositas meningkat terhadap tekanan; pendekatan Barus menyatakan kenaikan ini secara eksponensial. Sebagai ilustrasi, jika η₀ = 0,030 Pa·s, α = 2,0 × 10⁻⁸ Pa⁻¹, dan p = 0,20 GPa, model menghasilkan η ≈ 1,64 Pa·s. Model Barus merupakan penyederhanaan dan dapat kurang akurat pada tekanan sangat tinggi (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>EHL adalah pelumasan kontak terkonsentrasi yang melibatkan interaksi hidrodinamika dan elastisitas permukaan. η₀ ialah viskositas dinamik pada tekanan acuan, dalam Pa·s; η ialah viskositas pada tekanan p, dalam Pa·s; α ialah koefisien tekanan-viskositas, dalam Pa⁻¹; p ialah tekanan, dalam Pa. Deformasi elastis δ dinyatakan dalam m dan bergantung pada beban N, geometri m, serta sifat material. Simbol π, φ, λ, ω, °, ′, ″, √, ², ≤, ≥, dan ≠ dapat digunakan dalam notasi geometri, sudut, rasio, serta pertidaksamaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan Barus: η = η₀ exp(αp). Langkah operasional: nyatakan p dalam Pa; kalikan α dengan p untuk memperoleh eksponen tak berdimensi; hitung exp(αp); kalikan hasilnya dengan η₀. Untuk deformasi, gunakan hubungan elastisitas kontak yang sesuai dengan geometri dan modulus elastis efektif E′, bukan menganggap permukaan kaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: η₀ = 0,030 Pa·s, α = 2,0 × 10⁻⁸ Pa⁻¹, dan p = 0,20 GPa = 2,0 × 10⁸ Pa. Eksponen αp = 4; η = 0,030 exp(4) = 0,030 × 54,60 = 1,64 Pa·s. Latihan: Hitung η untuk η₀ = 0,025 Pa·s, α = 1,5 × 10⁻⁸ Pa⁻¹, dan p = 0,15 GPa.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan Barus dipakai sebagai model pengantar dan tidak mewakili seluruh perilaku reologi pelumas pada tekanan ekstrem. Perhitungan rinci deformasi kontak dan pemilihan material berada di luar fokus subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman viskositas bertekanan dan deformasi elastis menjadi prasyarat untuk membaca profil film pada subbab B. Konsep ini juga digunakan untuk menafsirkan parameter material pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan tekanan dalam GPa langsung ke α yang bersatuan Pa⁻¹; ubah tekanan ke Pa terlebih dahulu. Jangan menyamakan η₀ dengan η pada zona kontak ketika αp tidak dapat diabaikan.</p>
  </details>
  <details>
  <summary><h3>B. Profil khas tebal film EHL: daerah datar hampir seragam dan penyempitan keluar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bentuk memanjang film EHL, khususnya bagian tengah yang relatif datar dan penyempitan di sisi keluar kontak. Pembaca diperkenalkan pada perbedaan antara ketebalan film minimum dan ketebalan film pada daerah tengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi tiga ciri profil film EHL pada sketsa atau data pengukuran. Pembaca mampu menentukan lokasi ketebalan minimum dari data profil sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Profil film EHL umumnya memiliki bagian tengah yang relatif datar karena deformasi elastis menyesuaikan permukaan terhadap tekanan. Di sisi keluar, film menyempit dan dapat membentuk leher dengan ketebalan minimum. Sebagai contoh profil, ketebalan tengah 0,30 μm dapat turun menjadi 0,25 μm di leher keluar. Bentuk ini terkait dengan keseimbangan aliran, tekanan, dan deformasi, bukan dengan geometri kaku semata (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal film h ialah jarak lokal antara dua permukaan yang dipisahkan pelumas, dalam m atau μm; h_min ialah nilai minimum sepanjang zona film, dalam m atau μm. Arah masuk dan keluar ditentukan oleh gerak relatif permukaan, dengan kecepatan u dalam m/s. Koordinat sepanjang kontak dapat dinyatakan dalam m; profil dapat ditulis h(x), dengan x sebagai posisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari data profil h(x), tentukan h_min = min h(x) pada seluruh zona film. Untuk membandingkan nilai, ubah semua ketebalan ke satuan sama: 1 μm = 1 × 10⁻⁶ m. Catat posisi x_min saat h mencapai nilai minimum, lalu bedakan h_min dari ketebalan bagian tengah h_c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: data film pada arah gerak menunjukkan h_c = 0,30 μm, sedangkan nilai di sisi keluar adalah 0,25 μm. Konversi memberikan h_c = 3,0 × 10⁻⁷ m dan h_min = 2,5 × 10⁻⁷ m; karena 0,25 μm merupakan nilai terkecil, itulah ketebalan film minimum. Latihan: Profil memiliki ketebalan 0,42 μm di bagian tengah dan 0,18 μm di leher keluar; nyatakan h_min dalam m dan tentukan lokasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan bentuk kualitatif profil dan pembacaan ketebalan, bukan prosedur lengkap untuk menghitung ukuran bantalan. Pengaruh kekasaran permukaan dibahas hanya sebagai konteks, bukan sebagai analisis keausan.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menjelaskan efek fisik yang memungkinkan film menyesuaikan diri dengan kontak. Profil ini menjadi pasangan interpretatif distribusi tekanan pada subbab C dan ketebalan film pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyebut ketebalan bagian tengah sebagai h_min tanpa memeriksa leher keluar. Hindari kesalahan konversi dengan mengubah μm ke m sebelum memasukkan nilai ke persamaan SI.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi tekanan EHL dengan puncak tajam (pressure spike) di sisi keluar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bentuk distribusi tekanan EHL dan kemunculan puncak tajam di sisi keluar kontak. Hubungan antara luas di bawah kurva tekanan dan beban per satuan lebar diperkenalkan melalui pendekatan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali puncak tekanan di sisi keluar pada kurva EHL dan menjelaskan hubungannya dengan penyempitan film. Pembaca mampu mengestimasi beban per satuan lebar dari distribusi tekanan berbentuk segitiga.</p>
  <h4>Poin bahasan</h4>
  <p>Distribusi tekanan EHL memiliki daerah tekanan tinggi di dalam kontak dan dapat menunjukkan puncak tajam di dekat sisi keluar. Puncak ini berkaitan dengan perubahan cepat profil film dan sifat fluida bertekanan, bukan merupakan tekanan seragam di seluruh kontak. Luas di bawah kurva tekanan sepanjang arah kontak memberi beban per satuan lebar. Untuk ilustrasi kurva segitiga dengan puncak 1,2 GPa dan lebar 0,50 mm, beban per satuan lebar adalah sekitar 300 kN/m (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p(x) ialah tekanan lokal dalam Pa; p_max ialah tekanan maksimum dalam Pa; x ialah koordinat sepanjang arah gerak dalam m. Beban per satuan lebar q′ ialah integral tekanan terhadap x, bersatuan N/m. Lebar zona tekanan b dinyatakan dalam m, sedangkan tekanan dapat dinyatakan dalam GPa setelah konversi 1 GPa = 10⁹ Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hubungan umum beban per satuan lebar: q′ = ∫ p(x) dx. Untuk distribusi segitiga dengan puncak p_max dan lebar b, gunakan q′ ≈ 0,5 p_max b. Pastikan p dalam Pa dan b dalam m; hasilnya N/m. Beban total untuk lebar kontak B dapat diestimasi sebagai F ≈ q′B, dengan F dalam N dan B dalam m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p_max = 1,2 GPa = 1,2 × 10⁹ Pa dan b = 0,50 mm = 5,0 × 10⁻⁴ m. Maka q′ ≈ 0,5 × 1,2 × 10⁹ × 5,0 × 10⁻⁴ = 3,0 × 10⁵ N/m = 300 kN/m. Latihan: Dengan pendekatan segitiga, hitung q′ untuk p_max = 0,80 GPa dan b = 0,40 mm.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan segitiga hanya digunakan untuk estimasi dan tidak menggantikan penyelesaian distribusi tekanan EHL yang sesungguhnya. Perhitungan desain beban bantalan dan pemilihan rasio L/D termasuk cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Profil film pada subbab B membantu menjelaskan perubahan tekanan di sisi keluar. Bentuk tekanan dan beban tak berdimensi menjadi landasan untuk memahami peran W*, U*, dan G* pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah memakai b dalam mm tanpa mengubahnya ke m, sehingga hasil meleset seribu kali. Puncak lokal p_max juga tidak boleh dianggap sebagai tekanan rata-rata ketika menghitung beban.</p>
  </details>
  <details>
  <summary><h3>D. Peran parameter tak berdimensi beban W*, kecepatan U*, dan material G*</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan kelompok parameter tak berdimensi yang digunakan untuk merangkum pengaruh beban, kecepatan, viskositas, geometri, dan material terhadap film EHL. Definisi yang digunakan dinyatakan secara eksplisit untuk kontak titik agar tidak tertukar dengan variasi definisi untuk geometri lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung W*, U*, dan G* untuk contoh kontak titik menggunakan satuan SI. Pembaca mampu menjelaskan secara kualitatif bagaimana perubahan setiap kelompok parameter dapat memengaruhi pembentukan film.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter tak berdimensi memudahkan perbandingan kontak dengan beban, kecepatan, dan sifat material berbeda. Untuk definisi kontak titik yang digunakan di sini, W* = F/(E′R²), U* = η₀u/(E′R), dan G* = αE′. Dengan F = 100 N, E′ = 115 GPa, R = 0,010 m, η₀ = 0,040 Pa·s, u = 1,0 m/s, dan α = 2,0 × 10⁻⁸ Pa⁻¹, diperoleh W* = 8,70 × 10⁻⁶, U* = 3,48 × 10⁻¹¹, dan G* = 2300. Bentuk korelasi film harus dipilih sesuai geometri kontak dan definisi parameter sumber (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W* ialah parameter beban, U* parameter kecepatan-viskositas, dan G* parameter material; ketiganya tak berdimensi dalam definisi kontak titik yang dinyatakan. F ialah beban dalam N, E′ modulus elastis efektif dalam Pa, R jari-jari ekuivalen dalam m, η₀ viskositas acuan dalam Pa·s, u kecepatan entrainment dalam m/s, dan α koefisien tekanan-viskositas dalam Pa⁻¹. Tanda * menandai parameter tak berdimensi, bukan operasi perkalian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan W* = F/(E′R²), U* = η₀u/(E′R), dan G* = αE′. Langkah: konversi E′ ke Pa dan R ke m; hitung penyebut tiap persamaan; masukkan besaran SI; periksa satuan saling meniadakan. Untuk model film, gunakan korelasi yang cocok dengan kontak titik atau garis serta konvensi parameter yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F = 100 N, E′ = 115 × 10⁹ Pa, R = 0,010 m, η₀ = 0,040 Pa·s, u = 1,0 m/s, dan α = 2,0 × 10⁻⁸ Pa⁻¹. W* = 100/(115 × 10⁹ × 0,010²) = 8,70 × 10⁻⁶; U* = (0,040 × 1,0)/(115 × 10⁹ × 0,010) = 3,48 × 10⁻¹¹; G* = 2,0 × 10⁻⁸ × 115 × 10⁹ = 2300. Latihan: Hitung ketiga parameter untuk F = 80 N, E′ = 100 GPa, R = 0,0080 m, η₀ = 0,030 Pa·s, u = 0,80 m/s, dan α = 1,8 × 10⁻⁸ Pa⁻¹.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi dan contoh di sini dibatasi pada bentuk kontak titik; formulasi kontak garis dapat memakai skala dan eksponen yang berbeda. Penggunaan parameter untuk memilih ukuran bantalan atau rasio L/D diserahkan ke Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan makna fisik α dan viskositas, sedangkan subbab C menghubungkan beban dengan tekanan. Parameter ini membantu menafsirkan skala tekanan dan ketebalan pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memakai R dalam mm atau E′ dalam GPa tanpa konversi, sehingga parameter tidak lagi konsisten. Jangan mencampur definisi W* kontak titik dengan korelasi kontak garis.</p>
  </details>
  <details>
  <summary><h3>E. Rentang tekanan kontak tipikal EHL (0,5–3 GPa) dan ketebalan film sub-mikron</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum skala tekanan kontak EHL dan ketebalan film yang lazim dijumpai pada kontak terkonsentrasi. Rasio lambda diperkenalkan sebagai perbandingan ketebalan film minimum dengan kekasaran komposit, tanpa mengembangkan analisis keausan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi tekanan dalam GPa dan ketebalan dalam μm ke satuan SI. Pembaca mampu menghitung rasio lambda dari ketebalan film minimum dan kekasaran komposit RMS.</p>
  <h4>Poin bahasan</h4>
  <p>Tekanan kontak EHL tipikal berada pada kisaran 0,5–3 GPa, sedangkan film yang terbentuk sering kali memiliki ketebalan sub-mikron. Sebagai ilustrasi, h_min = 0,30 μm setara dengan 3,0 × 10⁻⁷ m. Jika kekasaran komposit RMS σ = 0,10 μm, rasio lambda adalah 3,0. Rentang tersebut merupakan gambaran umum; nilai aktual bergantung pada beban, kecepatan, viskositas, geometri, dan material (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan kontak p dinyatakan dalam Pa; 0,5–3 GPa setara dengan 5 × 10⁸–3 × 10⁹ Pa. h_min ialah ketebalan film minimum dalam m atau μm. σ ialah kekasaran komposit RMS dalam satuan panjang yang sama dengan h_min. Rasio lambda, λ, ialah rasio tak berdimensi antara h_min dan σ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi tekanan: p(Pa) = p(GPa) × 10⁹. Konversi ketebalan: h(m) = h(μm) × 10⁻⁶. Rasio lambda dihitung dengan λ = h_min/σ setelah kedua besaran dinyatakan dalam satuan sama; langkahnya ialah mengukur atau memperoleh h_min, menentukan σ komposit, menyamakan satuan, lalu membagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 1,5 GPa = 1,5 × 10⁹ Pa; h_min = 0,30 μm = 3,0 × 10⁻⁷ m; dan σ = 0,10 μm = 1,0 × 10⁻⁷ m. Maka λ = (3,0 × 10⁻⁷)/(1,0 × 10⁻⁷) = 3,0. Latihan: Untuk p = 0,80 GPa, h_min = 0,24 μm, dan σ = 0,08 μm, konversikan p ke Pa dan hitung λ.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang tekanan dan film yang diberikan merupakan skala tipikal, bukan batas universal untuk semua pasangan material dan kondisi operasi. Mekanisme keausan serta persamaan Archard termasuk cakupan Buku 77, sedangkan grease dan grading NLGI termasuk cakupan Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab D menjelaskan parameter tak berdimensi yang memengaruhi ketebalan film dan kondisi kontak. Rasio lambda melengkapi pembacaan ketebalan film dengan membandingkannya terhadap kekasaran permukaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membagi h_min dalam μm dengan σ dalam m, yang menghasilkan rasio salah dengan faktor sejuta. Jangan menafsirkan λ sebagai ketebalan berdimensi; λ tidak memiliki satuan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Persamaan Tebal Film EHL Dowson–Higginson dan Hamrock–Dowson</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas korelasi tebal film elasto-hidrodinamik (EHL) untuk kontak garis dan titik, pengaruh kecepatan, beban, viskositas, serta tekanan-viskositas, dan penerapannya pada roda gigi serta bantalan bola. Fokusnya adalah estimasi film pada kondisi operasi yang dinyatakan; pemilihan ukuran bantalan, perhitungan kapasitas beban, dan rasio L/D berada di Buku 06, sedangkan grease dan keausan dibahas di Buku 75 dan Buku 77.</p>
  <details>
  <summary><h3>A. Rumus tebal film minimum kontak garis (Dowson–Higginson) beserta domainnya</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan korelasi Dowson–Higginson untuk estimasi tebal film minimum pada kontak garis elastohidrodinamik. Penekanan diberikan pada definisi parameter tak berdimensi dan syarat penggunaan korelasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tebal film minimum dari sifat material, pelumas, kecepatan, jari-jari, dan beban garis. Pembaca juga dapat mengidentifikasi asumsi yang membatasi penerapan rumus.</p>
  <h4>Poin bahasan</h4>
  <p>Korelasi Dowson–Higginson menyatakan H_min = 2,65 U^0,70 G^0,54 W^−0,13, dengan H_min = h_min/R, U = η₀u_m/(E′R), G = αE′, dan W = w/(E′R). Di sini w adalah beban per satuan panjang dalam N/m, bukan gaya total dalam N; E′ adalah modulus elastisitas tereduksi dalam Pa. Korelasi digunakan untuk kontak garis dengan pelumasan masuk yang cukup, sifat pelumas yang dinyatakan melalui η₀ dan α, serta kondisi EHL yang sesuai dengan basis eksperimen dan asumsi model; hasilnya bukan batas universal untuk semua geometri atau kondisi termal (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_min ialah tebal film minimum dalam m; R ialah jari-jari efektif dalam m; η₀ ialah viskositas dinamis pada tekanan ambien dalam Pa·s; u_m ialah kecepatan gelinding rata-rata dalam m/s; E′ ialah modulus elastisitas tereduksi dalam Pa; α ialah koefisien tekanan-viskositas dalam Pa⁻¹; w ialah beban garis dalam N/m. U, G, W, dan H_min adalah besaran tak berdimensi. Berlaku untuk pasangan permukaan elastis dengan geometri kontak garis dan suplai pelumas memadai; parameter harus berada dalam domain validasi korelasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E′ dari 1/E′ = (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂. Hitung U = η₀u_m/(E′R), G = αE′, dan W = w/(E′R); lalu hitung H_min = 2,65U^0,70G^0,54W^−0,13 dan h_min = RH_min. Periksa konsistensi satuan sebelum substitusi: U, G, W tidak berdimensi dan h_min harus dalam m.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil R = 0,010 m, E′ = 1,15 × 10¹¹ Pa, η₀ = 0,040 Pa·s, u_m = 1,0 m/s, α = 2,0 × 10⁻⁸ Pa⁻¹, dan w = 1,0 × 10⁵ N/m. Diperoleh U = 3,48 × 10⁻¹¹, G = 2,30 × 10³, W = 8,70 × 10⁻⁵; substitusi memberi H_min ≈ 2,79 × 10⁻⁵ dan h_min ≈ 2,79 × 10⁻⁷ m = 0,279 μm. Latihan: gunakan R = 0,008 m, E′ = 1,00 × 10¹¹ Pa, η₀ = 0,030 Pa·s, u_m = 2,0 m/s, α = 1,8 × 10⁻⁸ Pa⁻¹, dan w = 8,0 × 10⁴ N/m; tentukan U, G, W, dan h_min.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini merupakan korelasi untuk kontak garis, bukan rumus kontak titik, dan tidak dengan sendirinya menghitung distribusi tekanan atau deformasi lokal lengkap. Efek kenaikan suhu, kelaparan pelumas, kekasaran, serta perilaku non-Newtonian perlu dianalisis terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya ialah pemahaman viskositas, modulus elastisitas tereduksi, dan geometri kontak. Hasilnya menjadi pembanding bagi rumus kontak titik pada subbab B dan analisis pengaruh kecepatan pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan gaya total dalam N sebagai w, padahal w harus dalam N/m; hal itu mengubah W dan hasil film. Hindari pula mencampur E′ dalam GPa dengan besaran SI lain tanpa konversi ke Pa.</p>
  </details>
  <details>
  <summary><h3>B. Rumus tebal film minimum dan pusat kontak titik (Hamrock–Dowson)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan korelasi film minimum dan film pusat untuk kontak titik elips. Pengaruh kelonjongan kontak diringkas melalui parameter k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih korelasi Hamrock–Dowson yang sesuai untuk film minimum atau film pusat dan menghitung ketebalannya dalam μm. Pembaca dapat menjelaskan peran parameter kelonjongan k.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kontak titik, korelasi film minimum adalah H_min = 3,63U^0,68G^0,49W^−0,073[1 − exp(−0,68k)], sedangkan korelasi film pusat adalah H_c = 2,69U^0,67G^0,53W^−0,067[1 − 0,61 exp(−0,73k)]. Normalisasi masing-masing ialah H = h/R, dengan U = η₀u_m/(E′R), G = αE′, dan W = F/(E′R²), di mana F adalah beban normal dalam N. Bentuk korelasi bergantung pada geometri elips, pelumasan masuk yang memadai, dan asumsi kondisi EHL yang mendasari formulasi; film pusat dan minimum tidak boleh dipertukarkan (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h_min ialah tebal film minimum dan h_c tebal film pusat, keduanya dalam m; R ialah jari-jari kelengkungan efektif dalam m; F ialah beban normal dalam N; η₀ dalam Pa·s; u_m dalam m/s; E′ dalam Pa; α dalam Pa⁻¹; k ialah parameter kelonjongan elips; U, G, W, H_min, dan H_c tidak berdimensi. Untuk kontak melingkar, k mendekati 1; nilai dan definisi k harus konsisten dengan konvensi korelasi yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung E′ = [ (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂ ]⁻¹, U = η₀u_m/(E′R), G = αE′, dan W = F/(E′R²). Untuk film minimum, hitung h_min = R × 3,63U^0,68G^0,49W^−0,073[1 − exp(−0,68k)]; untuk film pusat, ganti faktor korelasi dengan 2,69U^0,67G^0,53W^−0,067[1 − 0,61 exp(−0,73k)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambil R = 0,010 m, E′ = 1,15 × 10¹¹ Pa, η₀ = 0,040 Pa·s, u_m = 0,50 m/s, α = 2,0 × 10⁻⁸ Pa⁻¹, F = 1,00 × 10³ N, dan k = 1. Diperoleh U = 1,74 × 10⁻¹¹, G = 2,30 × 10³, W = 8,70 × 10⁻⁵; rumus film minimum memberi h_min ≈ 0,076 μm dan rumus film pusat memberi h_c ≈ 0,133 μm. Latihan: gunakan R = 0,006 m, E′ = 1,00 × 10¹¹ Pa, η₀ = 0,025 Pa·s, u_m = 1,2 m/s, α = 1,5 × 10⁻⁸ Pa⁻¹, F = 600 N, dan k = 1,5; hitung h_min dan h_c.</p>
  <h4>Batas Cakupan</h4>
  <p>Korelasi ini tidak menggantikan penyelesaian medan tekanan atau deformasi untuk geometri kompleks dan kondisi transien. Nilai k dan jari-jari efektif harus ditetapkan dari geometri kontak, bukan dipilih untuk mencocokkan hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan pembanding untuk kontak garis, sedangkan subbab ini menerapkan formulasi pada kontak titik. Hasilnya digunakan pada contoh roda gigi dan bantalan bola di subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah memakai W = F/(E′R) seperti pada kontak garis; untuk kontak titik harus digunakan F/(E′R²). Kesalahan lain ialah melaporkan h_c sebagai h_min tanpa menyebut jenis ketebalan film.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh kecepatan gelinding rata-rata u_m terhadap ketebalan film EHL</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan kaitan antara kecepatan gelinding rata-rata dan parameter kecepatan tak berdimensi. Perbandingan pangkat korelasi kontak garis dan titik menunjukkan sensitivitas film terhadap perubahan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan relatif h_min akibat perubahan u_m dengan parameter lain tetap. Pembaca dapat membedakan kecepatan gelinding rata-rata dari kecepatan geser.</p>
  <h4>Poin bahasan</h4>
  <p>Pada korelasi kontak garis, U sebanding dengan u_m dan h_min sebanding dengan u_m^0,70; pada kontak titik, h_min sebanding dengan u_m^0,68 dan h_c sebanding dengan u_m^0,67. Karena itu, kenaikan kecepatan meningkatkan film, tetapi secara sublinier, selama η₀, α, beban, geometri, dan kondisi termal dianggap tetap. Kecepatan gelinding rata-rata mengendalikan entrainment pelumas ke dalam kontak, sedangkan kecepatan geser berkaitan dengan gesekan dan pemanasan; kedua besaran tersebut tidak identik (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>u_m ialah kecepatan gelinding rata-rata dalam m/s, lazimnya setengah jumlah kecepatan tangensial kedua permukaan pada kontak; u_s ialah kecepatan geser relatif dalam m/s. η₀ ialah viskositas dinamis ambien dalam Pa·s. Eksponen 0,70 untuk kontak garis dan 0,68 atau 0,67 untuk kontak titik berlaku dalam korelasi EHL yang disebutkan, bukan hukum universal di semua rezim.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk parameter lain tetap, h₂/h₁ = (u_m₂/u_m₁)^n, dengan n = 0,70 untuk kontak garis, 0,68 untuk h_min kontak titik, dan 0,67 untuk h_c kontak titik. Untuk dua permukaan dengan kecepatan tangensial bertanda v₁ dan v₂, hitung kecepatan entrainment sesuai arah geraknya; untuk kontak gelinding searah, u_m = (v₁ + v₂)/2 dan u_s = |v₁ − v₂|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kontak garis dengan h_min awal 0,20 μm dan u_m naik dari 1,0 m/s menjadi 2,0 m/s, rasio film ialah 2^0,70 = 1,625; film baru ≈ 0,325 μm. Kenaikan kecepatan tidak menggandakan film karena eksponennya kurang dari satu. Latihan: untuk kontak titik dengan h_min awal 0,30 μm, u_m naik dari 0,8 m/s menjadi 1,6 m/s; hitung h_min baru memakai eksponen 0,68.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan rasio ini menganggap viskositas dan suhu tetap serta suplai pelumas cukup. Pada kecepatan tinggi, pemanasan geser dan perubahan viskositas dapat membuat pendekatan parameter tetap tidak memadai.</p>
  <h4>Keterkaitan</h4>
  <p>Pemahaman U dari subbab A dan B menjadi prasyarat langsung. Perbedaan antara u_m dan u_s diperlukan untuk memahami tegangan geser serta neraca termal yang tidak dihitung lengkap dalam bab ini.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menggunakan kecepatan geser sebagai u_m tanpa memeriksa kinematika pasangan permukaan. Jangan pula menyimpulkan bahwa penggandaan kecepatan selalu menggandakan film; pangkat korelasi menunjukkan kenaikan yang lebih kecil.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa beban W memiliki eksponen kecil (sekitar −0,07 hingga −0,13)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan makna eksponen beban negatif yang kecil pada korelasi film EHL. Pembahasan membedakan pengaruh langsung beban terhadap ketebalan film dari pengaruhnya terhadap tekanan dan deformasi kontak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menginterpretasikan eksponen beban dan menghitung perubahan film untuk perubahan beban tertentu. Pembaca dapat menjelaskan mengapa respons film terhadap beban lebih lemah daripada responsnya terhadap kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada korelasi film minimum, eksponen beban sekitar −0,13 untuk kontak garis dan −0,073 untuk kontak titik; pada film pusat kontak titik nilainya sekitar −0,067. Pangkat negatif berarti kenaikan beban menurunkan ketebalan film, tetapi nilai mutlak pangkat yang kecil membuat penurunan relatifnya terbatas pada asumsi parameter lain tetap. Dalam EHL, beban juga mengubah tekanan dan deformasi elastis, sehingga pangkat tersebut merangkum perilaku hasil korelasi dan bukan hukum sederhana fluida kaku (Hamrock dkk., 2004; Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W ialah beban tak berdimensi: w/(E′R) untuk kontak garis dan F/(E′R²) untuk kontak titik. Eksponen beban n_W bernilai negatif pada korelasi film yang dibahas. Perubahan relatif film untuk perubahan W dapat diperkirakan dengan rasio pangkat hanya jika U, G, geometri, dan asumsi operasi tetap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kontak garis, h₂/h₁ = (W₂/W₁)^−0,13; untuk film minimum kontak titik, h₂/h₁ = (W₂/W₁)^−0,073; untuk film pusat kontak titik, gunakan pangkat −0,067. Karena geometri dan E′ tetap, rasio W sama dengan rasio w atau F masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika beban titik naik dua kali lipat, film minimum berubah dengan faktor 2^−0,073 ≈ 0,951. Film awal 0,30 μm menjadi sekitar 0,285 μm, yakni penurunan sekitar 0,015 μm atau 4,9 persen. Latihan: pada kontak garis, beban naik dari 4,0 × 10⁴ N/m menjadi 1,2 × 10⁵ N/m dan film awal 0,40 μm; hitung film baru memakai eksponen −0,13.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio pangkat hanya berlaku dalam kerangka korelasi EHL yang sama dan tidak memprediksi kegagalan film, deformasi plastis, atau perubahan suhu. Penilaian kapasitas beban dan pemilihan ukuran bantalan berada di Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan definisi W dari subbab A dan B serta melengkapi pengaruh u_m pada subbab C. Pemahaman ini diperlukan untuk menafsirkan perhitungan aplikasi di subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Eksponen negatif tidak berarti film menjadi negatif; artinya film berkurang saat beban naik. Hindari menganggap pangkat −0,073 sebagai penurunan 7,3 persen setiap kenaikan beban, sebab perubahan ditentukan oleh rasio beban berpangkat.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung tebal film EHL dan rasio λ pada pasangan roda gigi dan bantalan bola</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan korelasi kontak titik dan garis pada representasi sederhana pasangan roda gigi serta bantalan bola. Langkah hitung menekankan penetapan geometri efektif, beban kontak, viskositas, dan rasio lambda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun data masukan, menghitung tebal film EHL, dan menentukan rasio lambda dari kekasaran komposit. Pembaca dapat menyatakan keterbatasan estimasi ketika geometri nyata lebih kompleks daripada model kontak.</p>
  <h4>Poin bahasan</h4>
  <p>Pada gigi lurus, kontak lokal dapat dimodelkan sebagai kontak garis atau elips sesuai geometri dan arah kontak; pada bantalan bola, model kontak titik elips biasanya lebih sesuai. Untuk kedua aplikasi, beban kontak harus berasal dari analisis gaya yang relevan, sedangkan jari-jari efektif dan E′ ditentukan dari geometri serta sifat bahan. Rasio lambda membandingkan film minimum dengan kekasaran komposit, tetapi tidak menggantikan analisis distribusi tekanan, pelumasan masuk, atau dinamika sistem (Stachowiak & Batchelor, 2014; Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R_x ialah jari-jari efektif pada arah gelinding dalam m; F ialah beban normal pada kontak dalam N; h_min ialah film minimum dalam m; σ₁ dan σ₂ ialah kekasaran RMS masing-masing permukaan dalam m; σ = √(σ₁² + σ₂²) ialah kekasaran komposit; λ = h_min/σ tidak berdimensi. η₀ dalam Pa·s, α dalam Pa⁻¹, u_m dalam m/s, dan E′ dalam Pa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan bahan dan hitung E′ = [ (1 − ν₁²)/E₁ + (1 − ν₂²)/E₂ ]⁻¹; tentukan R_x, F, η₀, α, dan u_m. Untuk kontak titik, hitung U = η₀u_m/(E′R_x), G = αE′, W = F/(E′R_x²), lalu h_min dari korelasi Hamrock–Dowson; hitung σ = √(σ₁² + σ₂²) dan λ = h_min/σ. Untuk kontak garis, gunakan w dalam N/m dan korelasi Dowson–Higginson.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh bantalan bola: gunakan h_min = 0,076 μm dari contoh kontak titik subbab B dan kekasaran RMS σ₁ = 0,08 μm serta σ₂ = 0,10 μm. Kekasaran komposit σ = √(0,08² + 0,10²) μm = 0,128 μm; maka λ = 0,076/0,128 ≈ 0,59. Nilai ini menunjukkan film hanya sekitar 0,59 kali kekasaran komposit, bukan bukti bahwa seluruh kontak selalu terpisah. Latihan: untuk pasangan gigi dengan h_min = 0,35 μm, σ₁ = 0,12 μm, dan σ₂ = 0,16 μm, hitung σ dan λ; nyatakan pula data geometri serta beban yang diperlukan untuk menghitung h_min dari awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh numerik merupakan estimasi berdasarkan korelasi dan data yang disederhanakan; beban roda gigi atau bantalan nyata dapat berubah sepanjang siklus dan pada tiap elemen gelinding. Prosedur memilih ukuran bantalan, menghitung kapasitas beban, serta memilih rasio L/D termasuk cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A dan B menyediakan persamaan film yang digunakan, sedangkan subbab C dan D menjelaskan sensitivitas terhadap kecepatan dan beban. Rasio lambda menghubungkan hasil film dengan kondisi kekasaran permukaan tanpa membahas mekanisme keausan.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menjumlahkan kekasaran RMS secara aritmetika; gunakan akar jumlah kuadrat. Jangan menggunakan diameter sebagai R_x tanpa konversi geometri, dan pastikan F adalah beban pada kontak yang sedang dianalisis.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan sensitivitas h_min terhadap viskositas η₀ dan koefisien α</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pengaruh viskositas ambien dan koefisien tekanan-viskositas dalam korelasi EHL. Eksponen kedua parameter digunakan untuk membuat perbandingan kuantitatif saat variabel lain tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan relatif h_min akibat perubahan η₀ atau α pada kontak garis dan titik. Pembaca dapat menjelaskan bahwa sensitivitas hasil bergantung pada geometri dan korelasi yang digunakan.</p>
  <h4>Poin bahasan</h4>
  <p>Karena U sebanding dengan η₀ dan G sebanding dengan α, korelasi kontak garis memberi h_min sebanding dengan η₀^0,70 dan α^0,54. Korelasi film minimum kontak titik memberi ketergantungan η₀^0,68 dan α^0,49, sedangkan film pusat memberi η₀^0,67 dan α^0,53. Pangkat ini menunjukkan bahwa kenaikan kedua parameter meningkatkan film, tetapi perbandingan praktis tetap harus memperhitungkan perubahan viskositas akibat suhu dan ketidakpastian pengukuran (Hamrock dkk., 2004; Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>η₀ ialah viskositas dinamis pada tekanan ambien dalam Pa·s; α ialah koefisien tekanan-viskositas dalam Pa⁻¹. Sensitivitas pangkat n didefinisikan sebagai perubahan logaritmik film terhadap perubahan logaritmik parameter, dengan variabel lain tetap. Eksponen yang digunakan ialah 0,70 dan 0,54 untuk kontak garis; 0,68 dan 0,49 untuk h_min titik; serta 0,67 dan 0,53 untuk h_c titik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk perubahan viskositas, h₂/h₁ = (η₀₂/η₀₁)^nη; untuk perubahan koefisien tekanan-viskositas, h₂/h₁ = (α₂/α₁)^nα. Gunakan eksponen sesuai jenis kontak dan jenis ketebalan film. Jika η₀ dan α berubah bersamaan, kalikan faktor masing-masing hanya bila variabel lain dan model korelasi tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kontak titik minimum: jika η₀ naik dari 0,030 Pa·s menjadi 0,045 Pa·s, sementara parameter lain tetap, rasio film ialah 1,5^0,68 ≈ 1,31. Jika α naik 25 persen, faktor film ialah 1,25^0,49 ≈ 1,12; bila keduanya berubah, faktor gabungan sekitar 1,31 × 1,12 = 1,47. Latihan: untuk kontak garis, η₀ naik dari 0,020 Pa·s menjadi 0,050 Pa·s dan α turun dari 2,0 × 10⁻⁸ Pa⁻¹ menjadi 1,6 × 10⁻⁸ Pa⁻¹; hitung faktor perubahan h_min memakai eksponen 0,70 dan 0,54.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan pangkat mengandaikan parameter lain konstan dan tidak menghitung perubahan η₀ karena pemanasan maupun variasi α terhadap kondisi. Pemilihan grease dan klasifikasi NLGI berada di Buku 75; mekanisme keausan dan persamaan Archard berada di Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini merangkum peran η₀ dan α dalam U serta G yang diperkenalkan pada subbab A dan B. Hasilnya membantu menilai kepekaan estimasi pada aplikasi subbab E dan menyiapkan pembaca untuk membandingkan rezim pelumasan pada bab berikutnya.</p>
  <h4>Kesalahan umum</h4>
  <p>Jangan menyamakan η₀ dalam Pa·s dengan viskositas kinematik dalam m²/s; konversi memerlukan massa jenis dalam kg/m³. Jangan memakai eksponen kontak garis untuk kontak titik atau mengabaikan pengaruh suhu terhadap viskositas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Efek Termal dan Pelumasan EHL Campuran (Mixed EHL)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perubahan film elastohidrodinamik akibat pemanasan geser, pengaruh rasio geser terhadap gelinding, dan interaksi antara film fluida dengan puncak kekasaran permukaan. Pembahasan mengaitkan pembagian beban, rasio λ, serta risiko kelelahan permukaan dan scuffing. Bab ini tidak mencakup prosedur pemilihan ukuran bantalan, pelumasan grease, atau perhitungan keausan Archard.</p>
  <details>
  <summary><h3>A. Pemanasan geser di zona masuk (inlet shear heating) yang menipiskan film EHL</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana geseran fluida di zona masuk kontak menaikkan suhu dan menurunkan viskositas, sehingga dapat mengurangi pembentukan film EHL. Perhitungan pengantar menghubungkan viskositas, tegangan geser, dan bilangan Reynolds.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan viskositas akibat kenaikan suhu menggunakan model eksponensial sederhana. Pembaca juga dapat menghitung tegangan geser dan bilangan Reynolds untuk menilai besaran aliran pada celah film.</p>
  <h4>Poin bahasan</h4>
  <p>Pada zona masuk, fluida yang terseret menuju celah kontak mengalami geseran; disipasi energi meningkatkan suhu dan biasanya menurunkan viskositas. Model viskositas sederhana μ(T) = μ₀ exp[−β(T − T₀)] dapat digunakan untuk memperkirakan perubahan tersebut, tetapi bukan pengganti model termal EHL lengkap. Untuk μ₀ = 0,040 Pa·s, β = 0,025 °C⁻¹, dan kenaikan suhu 20 °C, viskositas menjadi 0,0243 Pa·s. Dengan kecepatan relatif 2,0 m/s dan celah 1,0 μm, tegangan geser pada viskositas baru sekitar 48.600 Pa dan bilangan Reynolds berbasis celah, ρUh/μ, sekitar 0,070 untuk ρ = 850 kg/m³; pemanasan dan penipisan film dibahas sebagai keterkaitan fisik, bukan disimpulkan dari bilangan Reynolds saja (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemanasan geser inlet adalah kenaikan suhu fluida pada daerah masuk kontak akibat disipasi kerja geser. μ adalah viskositas dinamis dalam Pa·s, μ₀ viskositas pada suhu acuan T₀, β koefisien sensitivitas suhu dalam °C⁻¹, T suhu dalam °C, ρ massa jenis dalam kg/m³, U kecepatan dalam m/s, h celah dalam m, dan τ tegangan geser dalam Pa. Bilangan Reynolds Re = ρUh/μ tidak berdimensi; untuk taksiran ini diasumsikan fluida Newtonian dan aliran laminar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasional: tentukan μ₀, T₀, β, dan T; hitung μ = μ₀ exp[−β(T − T₀)]; hitung laju geser γ̇ ≈ U/h dalam s⁻¹; hitung τ = μγ̇ dalam Pa; lalu hitung Re = ρUh/μ. Untuk celah sederhana, laju alir per satuan lebar dapat ditaksir sebagai q′ = Uh/2 dalam m²/s, tetapi aliran EHL nyata memerlukan distribusi tekanan dan kondisi batas yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ₀ = 0,040 Pa·s pada T₀ = 40 °C, β = 0,025 °C⁻¹, T = 60 °C, ρ = 850 kg/m³, U = 2,0 m/s, dan h = 1,0 μm = 1,0 × 10⁻⁶ m. μ = 0,040 exp[−0,025(60 − 40)] = 0,0243 Pa·s; γ̇ = 2,0/(1,0 × 10⁻⁶) = 2,0 × 10⁶ s⁻¹; τ = 0,0243 × 2,0 × 10⁶ = 48.600 Pa; Re = 850 × 2,0 × 1,0 × 10⁻⁶/0,0243 = 0,070. Latihan: untuk μ₀ = 0,050 Pa·s, β = 0,020 °C⁻¹, T₀ = 30 °C, T = 50 °C, U = 1,5 m/s, h = 0,8 μm, dan ρ = 900 kg/m³, hitung μ, τ, dan Re.</p>
  <h4>Batas Cakupan</h4>
  <p>Model eksponensial dan celah seragam hanya merupakan pendekatan pengantar; keduanya tidak menyelesaikan persamaan energi dan Reynolds termal secara terkopel. Penentuan ukuran bantalan dan beban rancang diserahkan ke Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan konsep viskositas dan pembentukan film EHL sebagai prasyarat. Besarnya geseran menjadi dasar pembahasan SRR pada Subbab B dan interaksi film dengan kekasaran pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan suhu dalam °C langsung sebagai eksponen tanpa selisih terhadap suhu acuan; gunakan T − T₀. Jangan menyamakan nilai Re yang kecil dengan bukti bahwa pemanasan geser tidak terjadi, karena Re tidak mengukur disipasi viskos.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh rasio geser terhadap gelinding (slide-to-roll ratio / SRR)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan SRR sebagai ukuran gerak geser relatif dibandingkan gerak gelinding rata-rata pada kontak. Pembahasan menautkan SRR dengan laju geser, tegangan geser, dan kemungkinan pemanasan film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung SRR dari dua kecepatan permukaan dan menentukan apakah kontak mengalami gelinding murni, gelinding dengan geser, atau geser dominan. Pembaca dapat memperkirakan laju geser dan tegangan geser dengan asumsi celah serta viskositas yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kecepatan gelinding rata-rata didefinisikan sebagai uₘ = (u₁ + u₂)/2, sedangkan SRR = (u₁ − u₂)/uₘ; tanda SRR menunjukkan arah relatif geser sesuai konvensi kecepatan yang dipilih. Pada u₁ = 2,2 m/s dan u₂ = 1,8 m/s, uₘ = 2,0 m/s dan SRR = 0,20 atau 20 persen. Jika celah film 1,5 μm dan viskositas 0,030 Pa·s, laju geser perkiraan sebesar 0,4/(1,5 × 10⁻⁶) = 266.667 s⁻¹ dan tegangan geser Newtonian sebesar 8.000 Pa. Nilai SRR yang meningkat umumnya memperbesar geseran serta potensi pemanasan, tetapi dampak kuantitatif pada film bergantung pada kondisi termal, reologi pelumas, dan geometri kontak (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SRR adalah rasio tak berdimensi antara kecepatan geser relatif dan kecepatan gelinding rata-rata. u₁ dan u₂ adalah kecepatan permukaan dalam m/s, uₘ kecepatan gelinding rata-rata dalam m/s, h ketebalan film dalam m, γ̇ laju geser dalam s⁻¹, μ viskositas dinamis dalam Pa·s, dan τ tegangan geser dalam Pa. Untuk kontak dengan kecepatan berlawanan arah, konvensi tanda harus dinyatakan secara eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung uₘ = (u₁ + u₂)/2, lalu SRR = (u₁ − u₂)/uₘ. Untuk perkiraan celah seragam, hitung Δu = u₁ − u₂, γ̇ ≈ |Δu|/h, dan τ ≈ μγ̇. Daya disipasi geser per luas dapat ditaksir sebagai q″ = τ|Δu| dalam W/m²; integrasi terhadap luas kontak dalam m² memberi daya dalam W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u₁ = 2,2 m/s, u₂ = 1,8 m/s, h = 1,5 μm = 1,5 × 10⁻⁶ m, dan μ = 0,030 Pa·s. uₘ = (2,2 + 1,8)/2 = 2,0 m/s; SRR = (2,2 − 1,8)/2,0 = 0,20; γ̇ = 0,4/(1,5 × 10⁻⁶) = 266.667 s⁻¹; τ = 0,030 × 266.667 = 8.000 Pa. Latihan: untuk u₁ = 3,0 m/s, u₂ = 2,4 m/s, h = 2,0 μm, dan μ = 0,025 Pa·s, hitung uₘ, SRR, γ̇, dan τ.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkiraan laju geser menganggap kecepatan berubah linier melintasi celah dan viskositas konstan. Model ini tidak menghitung profil kecepatan, perubahan viskositas, atau distribusi suhu EHL secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menerapkan konsep tegangan geser dan pemanasan dari Subbab A. Geseran yang menambah panas dapat menurunkan ketebalan film, yang kemudian berhubungan dengan parameter λ pada Subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah membagi selisih kecepatan dengan salah satu kecepatan permukaan, bukan dengan uₘ sesuai definisi SRR yang digunakan. Nyatakan konvensi tanda dan gunakan satuan kecepatan yang sama sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi puncak kekasaran permukaan (asperity contact) saat nilai λ mendekati 1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan arti rasio λ sebagai perbandingan ketebalan film minimum dengan kekasaran gabungan dua permukaan. Fokusnya adalah meningkatnya peluang interaksi puncak kekasaran ketika pemisahan film menjadi sebanding dengan kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kekasaran gabungan dan rasio λ dari data ketebalan film serta kekasaran RMS. Pembaca dapat menafsirkan nilai λ mendekati satu sebagai kondisi yang memungkinkan kontak asperiti, tanpa menganggapnya sebagai ambang universal yang pasti.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio λ membandingkan ketebalan film minimum hmin dengan kekasaran gabungan RMS σ = √(σ₁² + σ₂²), sehingga λ = hmin/σ. Untuk hmin = 0,60 μm, σ₁ = 0,30 μm, dan σ₂ = 0,40 μm, kekasaran gabungan adalah 0,50 μm dan λ = 1,20. Ketika λ mendekati satu, sebagian puncak permukaan dapat berinteraksi, tetapi distribusi kekasaran, arah tekstur, deformasi, dan kondisi operasi turut menentukan kejadian kontak. Karena itu, λ adalah indikator rekayasa, bukan prediksi deterministik jumlah asperiti yang menyentuh (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>λ adalah rasio tak berdimensi antara hmin dalam μm atau m dan kekasaran gabungan σ dalam satuan panjang yang sama. σ₁ dan σ₂ adalah kekasaran RMS masing-masing permukaan, sedangkan hmin adalah ketebalan film minimum yang diprediksi atau diukur. Nilai λ mendekati 1 menunjukkan skala pemisahan film yang sebanding dengan kekasaran gabungan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur atau tetapkan hmin, σ₁, dan σ₂ dalam satuan panjang yang sama. Hitung σ = √(σ₁² + σ₂²), lalu λ = hmin/σ. Bandingkan λ dengan satu sebagai penilaian kualitatif potensi interaksi asperiti; jangan mengubah indikator tersebut menjadi probabilitas kontak tanpa model kekasaran yang tervalidasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hmin = 0,60 μm, σ₁ = 0,30 μm, dan σ₂ = 0,40 μm. σ = √(0,30² + 0,40²) μm = √0,25 μm² = 0,50 μm; λ = 0,60/0,50 = 1,20. Karena nilainya dekat dengan satu, kontak puncak kekasaran mungkin terjadi dan perlu dipertimbangkan dalam analisis mixed EHL. Latihan: jika hmin = 0,45 μm, σ₁ = 0,25 μm, dan σ₂ = 0,35 μm, hitung σ dan λ serta jelaskan makna kualitatifnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan ini mengasumsikan kekasaran kedua permukaan dapat digabungkan melalui RMS dan tidak memodelkan bentuk atau distribusi statistik asperiti. Analisis keausan dan persamaan Archard berada di luar cakupan bab ini dan dibahas dalam Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep film EHL dan ketebalan film minimum menjadi prasyarat perhitungan λ. Ketika λ mendekati satu, analisis harus beralih dari film fluida saja menuju pembagian beban mixed EHL pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menjumlahkan σ₁ dan σ₂ secara aritmetis, padahal kekasaran gabungan RMS dihitung dengan akar jumlah kuadrat. Pastikan hmin dan kedua nilai kekasaran memakai satuan yang sama sebelum membentuk rasio.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi beban antara tekanan film fluida dan kontak padat antar-asperiti</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas keseimbangan beban pada mixed EHL, ketika tekanan film fluida dan gaya kontak asperiti sama-sama menahan beban luar. Perhitungan pengantar memisahkan kontribusi kedua mekanisme tanpa mengasumsikan distribusi tekanan seragam pada kontak nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun persamaan keseimbangan beban mixed EHL dan menghitung fraksi beban yang ditopang film serta asperiti dari data yang tersedia. Pembaca dapat membedakan tekanan lokal dalam Pa dari beban total dalam N.</p>
  <h4>Poin bahasan</h4>
  <p>Pada mixed EHL, beban normal total W ditopang oleh resultan tekanan film Wf dan resultan kontak padat asperiti Wa, sehingga W = Wf + Wa. Jika W = 1.000 N, Wf = 760 N, dan luas proyeksi film efektif A = 0,0020 m², tekanan rata-rata setara Wf/A adalah 380.000 Pa, sedangkan Wa = 240 N. Fraksi beban fluida adalah 76 persen dan fraksi asperiti 24 persen, yang jumlahnya 100 persen. Tekanan film bersifat terdistribusi dan beban asperiti bergantung pada kontak lokal; nilai rata-rata tidak menggambarkan puncak tekanan setempat (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W adalah beban normal total dalam N, Wf resultan tekanan fluida dalam N, dan Wa resultan gaya kontak padat asperiti dalam N. p(x,y) adalah tekanan film lokal dalam Pa pada bidang kontak, A luas proyeksi efektif dalam m², serta f = Wf/W dan 1 − f = Wa/W adalah fraksi beban tak berdimensi. Keseimbangan yang digunakan mengandaikan beban kuasi-statik dan mengabaikan gaya inersia.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan W = Wf + Wa dengan Wf = ∬A p(x,y) dA. Jika hanya tekanan rata-rata tersedia, hitung p̄ = Wf/A; hitung fraksi fluida f = Wf/W dan fraksi asperiti fa = Wa/W. Verifikasi penutupan keseimbangan dengan menjumlahkan Wf dan Wa, serta pastikan satuan tekanan memenuhi N/m² = Pa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: W = 1.000 N, Wf = 760 N, dan A = 0,0020 m². Wa = W − Wf = 1.000 − 760 = 240 N; p̄ = 760/0,0020 = 380.000 Pa; f = 760/1.000 = 0,76 atau 76 persen; fa = 240/1.000 = 0,24 atau 24 persen. Pemeriksaan: 760 N + 240 N = 1.000 N. Latihan: W = 1.500 N, Wf = 1.050 N, dan A = 0,0030 m²; hitung Wa, p̄, f, dan fa.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh menggunakan pembagian beban yang telah diberikan dan luas efektif sederhana; contoh ini tidak menyelesaikan persamaan film EHL maupun hukum kontak asperiti secara numerik. Prosedur memilih dimensi dan rasio L/D bantalan diserahkan ke Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan λ dari Subbab C untuk memahami mengapa kontribusi asperiti dapat menjadi penting. Pembagian beban tersebut menjadi dasar pembahasan risiko permukaan pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menjumlahkan tekanan dalam Pa langsung dengan beban dalam N; tekanan harus diintegralkan terhadap luas untuk memperoleh gaya. Periksa konsistensi satuan dan pastikan Wf + Wa sama dengan W.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi pengoperasian film tipis terhadap risiko kelelahan permukaan dan scuffing</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan film tipis dan kontak asperiti dengan risiko kelelahan permukaan serta scuffing. Penekanan diberikan pada mekanisme risiko dan indikator operasi, bukan pada prediksi umur atau ambang kegagalan universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya gesek sederhana dari koefisien gesek, beban, dan kecepatan geser. Pembaca dapat menjelaskan mengapa film tipis, beban asperiti, dan pemanasan dapat meningkatkan risiko kerusakan permukaan tanpa menyatakan umur atau suhu gagal yang universal.</p>
  <h4>Poin bahasan</h4>
  <p>Film tipis dan nilai λ yang mendekati satu dapat meningkatkan peluang kontak asperiti, sehingga tegangan lokal dan pemanasan gesek dapat meningkat. Pembebanan berulang pada permukaan berpotensi mendorong kelelahan permukaan, sedangkan geseran dan pemanasan yang berlebihan dapat memicu scuffing; besarnya risiko bergantung pada material, pelumas, kekasaran, suhu, serta kondisi operasi. Sebagai taksiran daya gesek, untuk koefisien gesek efektif 0,040, beban 1.200 N, dan kecepatan geser 0,30 m/s, daya adalah 0,040 × 1.200 × 0,30 = 14,4 W. Nilai daya ini bukan prediksi suhu atau batas aman scuffing, yang memerlukan data termal dan material khusus (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelelahan permukaan adalah kerusakan akibat tegangan siklik berulang pada atau dekat permukaan kontak. Scuffing adalah kerusakan permukaan berat yang berkaitan dengan geseran dan kondisi pelumasan yang tidak memadai. μf adalah koefisien gesek efektif tak berdimensi, W beban normal dalam N, Us kecepatan geser dalam m/s, dan P daya gesek dalam W; simbol μf dibedakan dari μ sebagai viskositas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi mekanik sederhana, hitung gaya gesek Ff = μfW dalam N, lalu daya gesek P = FfUs = μfWUs dalam W. Catat bahwa pendekatan ini menganggap μf dan Us konstan; untuk menilai risiko, evaluasi juga hmin, λ, suhu, material, dan riwayat beban, tanpa menafsirkan P sebagai suhu kontak langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μf = 0,040, W = 1.200 N, dan Us = 0,30 m/s. Ff = 0,040 × 1.200 = 48 N; P = 48 × 0,30 = 14,4 W. Hasil menunjukkan laju disipasi mekanik pada asumsi tersebut, bukan ambang scuffing. Latihan: untuk μf = 0,025, W = 2.000 N, dan Us = 0,15 m/s, hitung Ff dan P serta sebutkan dua faktor lain yang perlu diperiksa untuk menilai risiko.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan daya gesek merupakan estimasi sederhana dan tidak menghitung temperatur, distribusi tegangan, umur lelah, atau laju keausan. Pelumasan grease dan grading NLGI dibahas dalam Buku 75, sedangkan mekanisme keausan dan persamaan Archard dibahas dalam Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Penilaian risiko pada subbab ini menggabungkan pengaruh pemanasan geser dari Subbab A, SRR dari Subbab B, λ dari Subbab C, dan pembagian beban dari Subbab D. Bab ini menyiapkan pembaca untuk memahami konsekuensi operasional mixed EHL tanpa menggantikan analisis desain atau umur komponen.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap daya gesek dalam W sama dengan kenaikan suhu dalam °C; hubungan keduanya memerlukan model perpindahan panas dan kapasitas termal. Hindari pula menetapkan satu nilai λ atau daya sebagai ambang kegagalan universal tanpa data material dan kondisi operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pelumasan Gas dan Fluida Kompresibel Secara Singkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perbedaan pelumasan gas dan cairan, bentuk pengantar persamaan Reynolds kompresibel, bilangan kompresibilitas, serta manfaat dan keterbatasan bantalan gas. Pembahasan dibatasi pada prinsip pembentukan film dan contoh aplikasi; perancangan ukuran bantalan, analisis rinci kestabilan, pelumasan grease, keausan, dan kontak elasto-hidrodinamik dibahas di bagian atau buku lain.</p>
  <details>
  <summary><h3>A. Perbedaan utama pelumasan gas terhadap cairan: viskositas rendah dan kompresibilitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan sifat gas dan cairan yang menentukan pembentukan film, tekanan, serta geseran pada bantalan. Perbandingan diletakkan pada konteks rentang kondisi operasi, bukan sebagai nilai sifat yang berlaku universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan pengaruh viskositas dan kompresibilitas terhadap film pelumas. Pembaca juga dapat menghitung tegangan geser Couette sederhana dari viskositas, kecepatan, dan celah.</p>
  <h4>Poin bahasan</h4>
  <p>Gas umumnya mempunyai viskositas dinamis lebih rendah daripada cairan pelumas, sehingga pada geometri dan kecepatan yang sama tegangan geser viskos dapat lebih kecil. Gas juga lebih mudah dimampatkan, sehingga perubahan tekanan dapat mengubah massa jenis dan distribusi tekanan film secara berarti. Sebagai contoh nilai representatif, udara pada sekitar 20 °C memiliki viskositas dinamis sekitar 1,81 × 10⁻⁵ Pa·s, sedangkan oli dengan viskositas 0,030 Pa·s jauh lebih kental; nilai aktual bergantung pada suhu dan tekanan. Perbedaan sifat ini mengubah kapasitas pembentukan tekanan dan kebutuhan kendali celah (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Viskositas dinamis μ menyatakan ketahanan fluida terhadap geseran, dengan satuan Pa·s; kecepatan relatif U bersatuan m/s; celah film h bersatuan m. Untuk aliran geser sederhana, tegangan geser τ bersatuan Pa dan diasumsikan seragam melintasi celah. Massa jenis gas ρ bersatuan kg/m³ dan dapat berubah terhadap tekanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aliran Couette laminar antara permukaan sejajar, τ = μU/h. Gaya geser pada luas A adalah F = τA. Prosedur: samakan satuan U dan h ke SI, hitung U/h, kalikan dengan μ untuk memperoleh τ, lalu kalikan dengan A bila diperlukan untuk memperoleh F dalam N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: udara dengan μ = 1,81 × 10⁻⁵ Pa·s bergerak relatif pada U = 20 m/s dalam celah h = 10 μm = 1,0 × 10⁻⁵ m. Gradien kecepatan U/h = 2,0 × 10⁶ s⁻¹, sehingga τ = μU/h = 36,2 Pa. Pada luas A = 0,010 m², gaya geser F = 36,2 × 0,010 = 0,362 N. Latihan: hitung τ dan F untuk μ = 1,90 × 10⁻⁵ Pa·s, U = 30 m/s, h = 12 μm, dan A = 0,0080 m².</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan mengasumsikan aliran laminar, sifat fluida seragam, dan profil kecepatan linear tanpa gradien tekanan. Pembahasan ini tidak menentukan pemilihan oli atau analisis kehilangan daya menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Konsep μ, h, dan perubahan massa jenis menjadi prasyarat untuk memahami persamaan Reynolds kompresibel pada subbab B. Perbedaan tersebut juga menjelaskan mengapa hasil model cairan tak termampatkan tidak dapat langsung diterapkan pada gas.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menganggap viskositas rendah berarti gas tidak dapat membentuk tekanan film; geometri dan gerak relatif tetap dapat menghasilkan tekanan. Hindari pula mencampur satuan μm dengan m tanpa konversi sebelum menghitung U/h.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Reynolds kompresibel dan bilangan bantalan kompresibilitas Λ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengenalkan bentuk satu dimensi persamaan Reynolds untuk gas isothermal serta parameter tak berdimensi yang membandingkan efek gerak dengan tekanan sekitar. Penekanan diberikan pada arti fisik dan penggunaan orde besarnya, bukan penyelesaian desain penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi suku tekanan dan suku gerak pada persamaan Reynolds kompresibel. Pembaca dapat menghitung Λ dari panjang karakteristik, kecepatan, viskositas, tekanan sekitar, dan celah.</p>
  <h4>Poin bahasan</h4>
  <p>Pada pendekatan gas ideal isothermal, massa jenis sebanding dengan tekanan, sehingga suku aliran membawa faktor p dan persamaan Reynolds berbeda dari bentuk cairan tak termampatkan. Untuk aliran tunak satu dimensi dengan kecepatan permukaan U dan celah h(x), bentuk pengantar yang digunakan ialah d/dx[p h³ dp/dx] = 6μU d(ph)/dx. Bilangan kompresibilitas Λ = 6μUL/(pₐh₀²) membandingkan pengaruh viskositas dan gerak dengan tekanan sekitar pₐ; definisi faktor numeriknya dapat berbeda menurut konvensi geometri (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p adalah tekanan absolut gas dalam Pa; pₐ adalah tekanan sekitar absolut dalam Pa; x dan L adalah koordinat dan panjang karakteristik dalam m; h(x) dan h₀ adalah celah lokal dan celah acuan dalam m; U dalam m/s; μ dalam Pa·s. Λ tidak berdimensi dan berlaku sebagai parameter skala dalam model geometri serta asumsi yang dinyatakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Persamaan tunak satu dimensi: d/dx[p h³ dp/dx] = 6μU d(ph)/dx. Parameter: Λ = 6μUL/(pₐh₀²). Prosedur: gunakan p absolut, ubah seluruh panjang ke m, hitung pembilang 6μUL dan penyebut pₐh₀², kemudian bagi; periksa bahwa hasilnya tak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk udara dengan μ = 1,81 × 10⁻⁵ Pa·s, U = 20 m/s, L = 0,010 m, pₐ = 1,00 × 10⁵ Pa, dan h₀ = 10 μm = 1,0 × 10⁻⁵ m, pembilang 6μUL = 2,172 × 10⁻⁵ Pa·m² dan penyebut pₐh₀² = 1,00 × 10⁻⁵ Pa·m². Jadi Λ = 2,172. Latihan: hitung Λ untuk μ = 1,90 × 10⁻⁵ Pa·s, U = 25 m/s, L = 0,0080 m, pₐ = 1,01 × 10⁵ Pa, dan h₀ = 8,0 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan yang ditampilkan mengandaikan gas ideal isothermal, aliran laminar, dan model celah kontinu; kondisi batas tetap diperlukan untuk memperoleh distribusi tekanan. Nilai Λ bukan pengganti prosedur memilih ukuran bantalan atau menghitung beban, yang termasuk cakupan Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab A menyediakan makna fisik viskositas dan kompresibilitas yang muncul dalam persamaan ini. Pemahaman Λ menjadi dasar untuk membahas keuntungan dan keterbatasan bantalan gas pada subbab C dan D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang umum ialah memakai tekanan ukur alih-alih tekanan absolut pₐ atau memasukkan celah dalam μm tanpa mengubahnya ke m. Periksa juga dimensi pembilang dan penyebut agar Λ tidak berdimensi.</p>
  </details>
  <details>
  <summary><h3>C. Keunggulan bantalan gas untuk kecepatan sangat tinggi dan suhu ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan alasan bantalan gas dapat sesuai untuk putaran tinggi dan lingkungan yang membatasi penggunaan cairan. Uraian menghubungkan geseran viskos, kestabilan sifat, dan kebutuhan sistem pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyebutkan sedikitnya dua keunggulan operasional bantalan gas dan satu konsekuensi teknisnya. Pembaca dapat mengestimasi daya geser sederhana pada permukaan bantalan.</p>
  <h4>Poin bahasan</h4>
  <p>Viskositas gas yang rendah dapat mengurangi tegangan geser dan pemanasan viskos pada kondisi geometri tertentu, sehingga bantalan gas menarik untuk putaran tinggi. Gas tidak mengalami perubahan fase seperti pelumas cair pada rentang operasi tertentu, tetapi viskositas dan sifat termalnya tetap dipengaruhi suhu. Keunggulan tersebut tidak berarti bantalan bebas rugi daya atau bebas kebutuhan pengendalian; pasokan gas, kebersihan, celah, dan kestabilan dinamis tetap penting (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya geser P dalam W adalah laju kerja untuk mengatasi gaya tangensial. Untuk permukaan dengan luas A dalam m², tegangan geser τ dalam Pa, dan kecepatan U dalam m/s, gaya tangensial F = τA dalam N dan daya P = FU dalam W.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan τ = μU/h, F = τA, dan P = FU = μU²A/h. Prosedur: konversikan celah ke m, hitung τ, lalu F dan P; hasil ini merupakan estimasi Couette sederhana, bukan daya total mesin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bantalan gas memiliki μ = 1,81 × 10⁻⁵ Pa·s, U = 100 m/s, h = 20 μm = 2,0 × 10⁻⁵ m, dan A = 0,020 m². Tegangan geser τ = 1,81 × 10⁻⁵ × 100/(2,0 × 10⁻⁵) = 90,5 Pa; gaya F = 90,5 × 0,020 = 1,81 N; daya P = 1,81 × 100 = 181 W. Latihan: tentukan τ, F, dan P untuk μ = 2,00 × 10⁻⁵ Pa·s, U = 80 m/s, h = 16 μm, dan A = 0,015 m².</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi mengabaikan kebocoran tepi, gradien tekanan, perubahan suhu, dan rugi komponen lain. Ketahanan material pada suhu ekstrem dan rancangan sistem pendingin tidak dihitung di subbab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Persamaan tegangan geser pada subbab A digunakan untuk menaksir salah satu aspek keuntungan bantalan gas. Subbab D melengkapi pembahasan dengan batas kapasitas beban dan ketelitian celah.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah menyimpulkan bahwa daya geser rendah menjamin suhu operasi rendah; rugi lain dan kondisi termal mesin juga berpengaruh. Jangan menggunakan P = τA saja karena besaran itu adalah gaya, bukan daya.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan kapasitas beban dan kebutuhan celah super-presisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti kapasitas beban gas yang umumnya terbatas oleh tekanan film yang dapat dibangkitkan dan sensitivitas terhadap celah. Contoh numerik digunakan untuk memperlihatkan skala perubahan tekanan dan gaya, bukan sebagai metode desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya normal dari tekanan rata-rata dan luas efektif. Pembaca dapat menjelaskan mengapa perubahan kecil celah dapat mengubah perilaku bantalan secara berarti.</p>
  <h4>Poin bahasan</h4>
  <p>Karena massa jenis dan viskositas gas rendah, tekanan film serta kapasitas beban dapat terbatas dibandingkan bantalan cairan pada ukuran dan kondisi tertentu. Celah kecil diperlukan agar tekanan yang memadai terbentuk, tetapi penyimpangan bentuk, kekasaran, kontaminasi, dan pemuaian termal menjadi signifikan terhadap celah operasi. Tekanan rata-rata hanya memberi estimasi gaya normal; distribusi tekanan nyata memerlukan penyelesaian persamaan dan kondisi batas (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya normal W dalam N adalah integral tekanan lebih terhadap luas efektif. Dalam estimasi tekanan seragam, W = ΔpA, dengan Δp dalam Pa dan A dalam m². Celah h dalam m atau μm merupakan jarak antara permukaan yang bergerak relatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tekanan seragam, W = ΔpA. Prosedur: tentukan tekanan film relatif terhadap tekanan sekitar Δp, hitung luas efektif dalam m², lalu kalikan untuk memperoleh W dalam N. Estimasi ini tidak menggantikan integrasi W = ∫A Δp dA atas distribusi tekanan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tekanan lebih rata-rata Δp = 20 kPa = 2,0 × 10⁴ Pa bekerja pada luas efektif A = 10 cm² = 1,0 × 10⁻³ m². Gaya normal perkiraan W = ΔpA = 2,0 × 10⁴ × 1,0 × 10⁻³ = 20 N. Latihan: hitung gaya perkiraan untuk Δp = 35 kPa dan A = 8,0 cm².</p>
  <h4>Batas Cakupan</h4>
  <p>Model tekanan seragam hanya ilustrasi gaya dan tidak memprediksi kapasitas beban aktual, kebocoran, atau kestabilan. Prosedur memilih ukuran bantalan, menghitung beban rancangan, dan memilih rasio L/D diserahkan ke Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab B memberikan model tekanan yang diperlukan untuk memahami asal gaya film, sedangkan subbab C membahas keuntungan yang harus dipertimbangkan bersama keterbatasan ini. Subbab E mengaitkan prinsip tersebut dengan perangkat nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan yang sering terjadi ialah mengalikan tekanan dengan luas dalam cm² tanpa mengonversi ke m², sehingga gaya meleset dengan faktor 10.000. Hindari pula menyamakan tekanan maksimum setempat dengan tekanan rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Contoh aplikasi pada spindel pemesinan cepat dan turbomesin ringan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan spindel pemesinan cepat dan turbomesin ringan sebagai contoh pemilihan alasan penggunaan bantalan gas. Fokusnya adalah keterkaitan kecepatan, celah, tekanan film, dan kebutuhan ketelitian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengaitkan kecepatan periferal dan celah film dengan penerapan bantalan gas. Pembaca dapat menghitung kecepatan periferal dari diameter dan putaran serta menafsirkan hasilnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pada spindel pemesinan cepat, bantalan gas dapat mengurangi geseran dan menghindari kontaminasi pelumas cair pada ruang kerja tertentu, tetapi menuntut keselarasan serta celah yang presisi. Pada turbomesin ringan, massa fluida yang kecil dan potensi operasi pada kecepatan tinggi dapat menjadi pertimbangan, sementara kapasitas beban dan kestabilan tetap harus diverifikasi. Aplikasi nyata memerlukan analisis termal, dinamis, dan pasokan gas yang melampaui contoh pengantar ini (Hamrock dkk., 2004; Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan periferal U dalam m/s adalah kecepatan tangensial permukaan berputar; D adalah diameter dalam m; n adalah putaran dalam putaran per menit; ω adalah kecepatan sudut dalam rad/s. Hubungannya ialah ω = 2πn/60 dan U = ωD/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ω = 2πn/60, lalu U = ωD/2 = πDn/60. Prosedur: ubah diameter ke m dan putaran ke putaran per menit, hitung ω dalam rad/s, lalu hitung U dalam m/s. Untuk menilai skala geser ideal, gunakan τ = μU/h.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: spindel berdiameter D = 40 mm = 0,040 m berputar pada n = 60.000 putaran per menit. ω = 2π × 60.000/60 = 6.283 rad/s, sehingga U = ωD/2 = 6.283 × 0,020 = 125,7 m/s. Jika μ = 1,81 × 10⁻⁵ Pa·s dan h = 10 μm, estimasi τ = μU/h = 227,5 Pa. Latihan: hitung U untuk turbomesin ringan berdiameter 30 mm yang berputar pada 90.000 putaran per menit.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tidak menetapkan batas kecepatan aman atau mengesahkan suatu rancangan; nilai operasi harus dinilai bersama beban, kestabilan, suhu, dan toleransi manufaktur. Pembahasan tidak mencakup prosedur pemilihan ukuran bantalan atau analisis poros lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Perhitungan menggunakan kecepatan dan tegangan geser dari subbab A serta menghubungkannya dengan manfaat subbab C dan keterbatasan subbab D. Prinsip pembentukan film gas melengkapi kajian film fluida, sementara EHL kontak garis dan titik tetap berada dalam cakupan buku sesuai batas yang ditetapkan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan putaran per menit langsung sebagai rad/s atau memakai diameter dalam milimeter pada rumus SI. Konversikan n melalui faktor 2π/60 dan D ke meter sebelum menghitung U.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Stabilitas Film, Getaran Whirl, dan Diagnosis Kegagalan Film</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ketidakstabilan dinamik film pada bantalan jurnal, gejala penipisan film, pengaruh aerasi dan kavitasi, pengukuran film, serta mitigasi melalui desain bantalan. Fokusnya adalah mekanisme, diagnosis, dan prinsip pengendalian, bukan prosedur memilih ukuran bantalan atau menghitung kapasitas beban yang menjadi cakupan Buku 06. Pelumasan grease dan keausan dibahas di Buku 75 dan Buku 77.</p>
  <details>
  <summary><h3>A. Fenomena oil whirl dan oil whip akibat ketidakstabilan film jurnal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana gaya dinamik film pada bantalan jurnal dapat memicu gerak orbit poros yang tidak stabil. Perbedaan oil whirl dan oil whip ditinjau melalui frekuensi getaran dan keterkaitannya dengan kecepatan putar serta frekuensi alami rotor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung frekuensi putar, memperkirakan frekuensi oil whirl, dan membedakan oil whirl dari oil whip berdasarkan data spektrum getaran. Pembaca juga dapat menghitung bilangan Reynolds dan tegangan geser film untuk kondisi yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Gaya hidrodinamik yang bekerja pada poros dapat memiliki komponen silang yang memasukkan energi ke gerak lateral, sehingga orbit poros membesar dan stabilitas berkurang (Hamrock dkk., 2004). Oil whirl umumnya muncul pada frekuensi subsinkron yang mendekati setengah frekuensi putar, sedangkan oil whip terjadi ketika frekuensi whirl terkunci di sekitar frekuensi alami rotor. Untuk ilustrasi, minyak dengan ρ = 850 kg/m³, μ = 0,020 Pa·s, kecepatan permukaan U = 5 m/s, dan celah radial c = 0,10 mm memiliki Re = ρUc/μ = 21,3. Pada ketebalan film h = 100 μm, perkiraan tegangan geser Couette adalah τ = μU/h = 1.000 Pa; nilai ini bukan kriteria tunggal stabilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Oil whirl adalah ketidakstabilan orbit poros yang didorong gaya film dan berfrekuensi subsinkron; oil whip adalah respons whirl yang terkunci dekat frekuensi alami rotor. Re = ρUc/μ adalah bilangan Reynolds tak berdimensi, dengan ρ dalam kg/m³, U dalam m/s, c dalam m, dan μ dalam Pa·s; τ dalam Pa adalah tegangan geser. Frekuensi putar f dalam Hz dan kecepatan sudut ω = 2πf dalam rad/s. Orbit poros dinyatakan dalam domain waktu atau frekuensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: ubah putaran n dari rpm menjadi f = n/60 dalam Hz; perkirakan frekuensi oil whirl f_w ≈ 0,5f; hitung ω = 2πf. Untuk pemeriksaan aliran, gunakan Re = ρUc/μ. Untuk estimasi geser film, gunakan τ = μU/h dengan asumsi aliran Couette, viskositas konstan, dan gradien kecepatan linier. Contoh n = 3.000 rpm memberi f = 50 Hz dan f_w ≈ 25 Hz; jika frekuensi alami rotor 24 Hz, kecenderungan oil whip perlu diperiksa pada spektrum sekitar frekuensi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: poros berputar 3.000 rpm, sehingga f = 3.000/60 = 50 Hz. Perkiraan oil whirl adalah f_w ≈ 0,5 × 50 = 25 Hz, sedangkan ω = 2π × 50 = 314,2 rad/s. Dengan ρ = 850 kg/m³, U = 5 m/s, c = 0,00010 m, dan μ = 0,020 Pa·s, Re = 850 × 5 × 0,00010/0,020 = 21,25. Pada h = 0,00010 m, τ = 0,020 × 5/0,00010 = 1.000 Pa. Latihan: poros berputar 2.400 rpm; hitung f dan perkiraan f_w, lalu hitung Re jika ρ = 870 kg/m³, U = 4 m/s, c = 0,12 mm, dan μ = 0,018 Pa·s.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkiraan frekuensi setengah putaran hanya panduan diagnosis, bukan batas universal kestabilan; prediksi rinci memerlukan model rotor-bantalan dan kondisi batas yang sesuai. Pemilihan dimensi bantalan dan penentuan kapasitas beban diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman kecepatan putar, viskositas, dan pembentukan tekanan film pada bantalan jurnal. Hasil diagnosis spektrum menjadi dasar untuk menilai gejala penipisan film pada Subbab B dan memilih mitigasi pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menyamakan oil whirl dengan getaran pada frekuensi putar atau menganggap frekuensi setengah putaran sebagai nilai pasti. Hindari hal tersebut dengan membandingkan spektrum, kecepatan poros, dan frekuensi alami rotor serta mencatat kondisi operasi.</p>
  </details>
  <details>
  <summary><h3>B. Gejala penipisan film akibat ketidaksejajaran poros dan kontaminasi air</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan ketidaksejajaran poros dan masuknya air dengan perubahan geometri celah, viskositas efektif, dan kemampuan film memisahkan permukaan. Gejala operasi dan indikator rasio lambda digunakan untuk menyusun diagnosis awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung rasio lambda dari tebal film minimum dan kekasaran gabungan permukaan. Pembaca dapat menjelaskan arah pengaruh ketidaksejajaran serta kontaminasi air terhadap ketebalan film dan mengidentifikasi data yang perlu diperiksa.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidaksejajaran mengubah distribusi celah secara aksial, sehingga sebagian tepi bantalan dapat mengalami penurunan ketebalan film dan kenaikan temperatur lokal (Stachowiak & Batchelor, 2014). Air yang mencemari minyak dapat mengubah viskositas dan kestabilan pelumasan, mempercepat korosi, serta mengganggu pembentukan film; akibatnya perlu diperiksa kadar air, temperatur, dan kondisi minyak. Rasio lambda didefinisikan sebagai tebal film minimum dibagi kekasaran gabungan RMS permukaan. Jika h_min = 2,4 μm dan kekasaran RMS kedua permukaan masing-masing 0,8 μm dan 0,6 μm, kekasaran gabungan adalah 1,0 μm dan lambda = 2,4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidaksejajaran adalah penyimpangan sumbu poros terhadap sumbu bantalan dari posisi sejajar yang dirancang. Tebal film minimum h_min dinyatakan dalam m atau μm; kekasaran RMS masing-masing permukaan dinyatakan sebagai σ₁ dan σ₂ dalam m atau μm. Kekasaran gabungan σ = √(σ₁² + σ₂²), sedangkan rasio lambda λ = h_min/σ tidak berdimensi. Diagnosis berlaku pada keadaan operasi yang ditentukan, termasuk beban, putaran, temperatur, dan kondisi minyak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah operasional: ukur atau estimasikan h_min pada kondisi operasi; ukur kekasaran RMS kedua permukaan dengan metode yang sama; hitung σ = √(σ₁² + σ₂²); lalu hitung λ = h_min/σ. Contoh: h_min = 2,4 μm, σ₁ = 0,8 μm, dan σ₂ = 0,6 μm menghasilkan σ = √(0,64 + 0,36) μm = 1,0 μm dan λ = 2,4. Bandingkan nilai tersebut dengan kriteria yang sesuai untuk aplikasi, bukan sebagai batas universal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hasil estimasi film memberikan h_min = 2,4 μm. Pengukuran permukaan memberi σ₁ = 0,8 μm dan σ₂ = 0,6 μm, sehingga σ = √(0,8² + 0,6²) = √1,00 = 1,0 μm. Maka λ = 2,4/1,0 = 2,4. Angka ini menunjukkan film hanya beberapa kali lebih tebal daripada kekasaran gabungan dan perlu ditafsirkan bersama beban, temperatur, serta kontaminasi. Latihan: hitung σ dan λ jika h_min = 1,8 μm, σ₁ = 0,7 μm, dan σ₂ = 0,9 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan lambda tidak menentukan sendiri tingkat keausan atau umur komponen dan tidak menggantikan pengukuran kondisi minyak. Mekanisme keausan dan persamaan Archard dibahas dalam Buku 77, sedangkan pemilihan ukuran bantalan diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman ketebalan film dan kekasaran permukaan. Hasil pemeriksaan kondisi minyak dan geometri dapat dilanjutkan dengan kajian aerasi serta kavitasi pada Subbab C dan pengukuran film pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah membagi h_min dengan jumlah aritmetika kekasaran, bukan dengan kekasaran gabungan RMS. Pastikan satuan kedua kekasaran sama dan gunakan pengukuran yang mewakili permukaan kontak.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh udara terlarut (aerasi) dan kavitasi terhadap erosi selongsong</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan udara yang terlarut atau terbawa dalam minyak dari rongga uap akibat tekanan lokal yang rendah. Pembahasan menitikberatkan pada perubahan kontinuitas film, keruntuhan gelembung, dan risiko kerusakan permukaan selongsong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan aerasi dan kavitasi berdasarkan mekanisme pembentukan rongga serta mengenali kondisi operasi yang mendukungnya. Pembaca dapat menghitung kecepatan rambat gelombang tekanan dari data jarak dan waktu sebagai indikator pengukuran, tanpa menyamakannya dengan laju erosi.</p>
  <h4>Poin bahasan</h4>
  <p>Aerasi adalah keberadaan udara terlarut atau gelembung gas yang terbawa minyak, sedangkan kavitasi terbentuk ketika tekanan lokal turun cukup rendah untuk menghasilkan rongga uap yang kemudian dapat runtuh (Hutchings & Shipway, 2017). Keruntuhan rongga dekat permukaan dapat menimbulkan impuls tekanan dan erosi selongsong; udara terlarut juga dapat mengubah kekakuan efektif film dan respons dinamik. Diagnosis perlu menggabungkan pemeriksaan gelembung, tekanan, temperatur, kebisingan, serta kondisi permukaan, sebab satu gejala saja tidak membuktikan kavitasi. Untuk contoh pengukuran, pulsa yang menempuh 0,20 m dalam 0,00014 s memiliki kecepatan rambat 1.429 m/s.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aerasi adalah kandungan udara dalam minyak dalam bentuk terlarut atau gelembung; kavitasi adalah pembentukan rongga uap ketika tekanan lokal turun mendekati atau di bawah tekanan uap cairan pada temperatur setempat. Tekanan dinyatakan dalam Pa, temperatur dalam °C, kecepatan rambat gelombang c_a dalam m/s, dan waktu rambat t dalam s. Domain diagnosis mencakup daerah masuk dan keluar bantalan serta permukaan selongsong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk estimasi kecepatan rambat pulsa, ukur jarak lintasan s dalam m dan waktu rambat t dalam s, kemudian hitung c_a = s/t. Contoh: s = 0,20 m dan t = 0,00014 s memberi c_a = 1.429 m/s setelah pembulatan. Nilai ini merupakan indikator sifat efektif campuran dan jalur ukur, bukan pengukuran langsung kadar udara atau laju erosi. Verifikasi diagnosis dengan tekanan lokal, temperatur minyak, inspeksi permukaan, dan pemeriksaan sumber masuknya udara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sensor ultrasonik mengukur jarak lintasan 0,20 m dan waktu rambat 0,00014 s. Kecepatan rambatnya c_a = 0,20/0,00014 = 1.428,6 m/s, atau sekitar 1.429 m/s. Perubahan nilai dari kondisi acuan dapat menandakan perubahan sifat efektif fluida, tetapi harus diperiksa bersama tekanan dan inspeksi selongsong. Latihan: hitung kecepatan rambat jika lintasan 0,15 m ditempuh dalam 0,00012 s, lalu sebutkan dua pemeriksaan tambahan untuk menguji dugaan kavitasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan waktu rambat tidak memprediksi laju erosi dan tidak mengukur fraksi udara secara langsung. Analisis terperinci kerusakan akibat keausan tidak termasuk bab ini dan menjadi cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman tekanan, temperatur, dan perilaku fluida dalam celah bantalan. Temuan rongga atau perubahan respons fluida dapat dikaji lebih lanjut melalui pengukuran ketebalan film pada Subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap semua gelembung sebagai kavitasi atau menyimpulkan erosi hanya dari kebisingan. Bedakan gas yang terbawa dari rongga uap dengan memeriksa tekanan lokal, temperatur, jalur aliran, dan pola kerusakan permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran ketebalan film secara eksperimental (kapasitansi dan ultrasonik)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan prinsip pengukuran ketebalan film dengan sensor kapasitif dan ultrasonik, termasuk besaran yang diamati dan asumsi kalibrasinya. Perbandingan metode menekankan pengaruh geometri, sifat dielektrik, dan waktu rambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kapasitansi atau ketebalan film berdasarkan model kapasitor keping sejajar dan dapat mengestimasi ketebalan film dari waktu tempuh pulsa ultrasonik. Pembaca dapat menyebutkan asumsi utama yang membatasi ketelitian kedua metode.</p>
  <h4>Poin bahasan</h4>
  <p>Sensor kapasitif menghubungkan perubahan celah dengan perubahan kapasitansi; model keping sejajar hanya sesuai sebagai pendekatan ketika luas elektroda diketahui dan efek tepi dapat diabaikan (Hamrock dkk., 2004). Untuk luas A = 0,001 m², permitivitas efektif ε = 2,2 × 10⁻¹¹ F/m, dan ketebalan h = 5 μm, kapasitansi ideal C = εA/h = 4,4 nF. Pada metode ultrasonik, waktu tempuh pulsa dipakai bersama kecepatan rambat terkalibrasi; untuk lintasan bolak-balik melalui film berlaku t = 2h/c_a. Ketidakseragaman celah, temperatur, gelembung, dan pemasangan sensor dapat menimbulkan bias sehingga kalibrasi pada kondisi kerja penting.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi C dinyatakan dalam F, luas elektroda A dalam m², permitivitas efektif ε dalam F/m, dan jarak atau ketebalan film h dalam m. Untuk lintasan ultrasonik bolak-balik, waktu tempuh t dalam s dan kecepatan rambat c_a dalam m/s terkait dengan h = c_a t/2. Besaran terukur mewakili area atau lintasan sensor, bukan selalu titik kontak tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Metode kapasitansi: ukur C, tentukan A dan ε efektif melalui kalibrasi, lalu hitung h = εA/C dengan asumsi keping sejajar dan medan seragam. Metode ultrasonik: ukur waktu bolak-balik t, kalibrasikan c_a untuk fluida dan temperatur terkait, lalu hitung h = c_a t/2. Contoh ultrasonik dengan c_a = 1.400 m/s dan t = 14,3 ns menghasilkan h = 1.400 × 14,3 × 10⁻⁹/2 = 10,01 μm, sekitar 10,0 μm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kapasitif: A = 0,001 m², ε = 2,2 × 10⁻¹¹ F/m, dan h = 5 μm = 5 × 10⁻⁶ m. Maka C = εA/h = (2,2 × 10⁻¹¹ × 0,001)/(5 × 10⁻⁶) = 4,4 × 10⁻⁹ F = 4,4 nF. Untuk ultrasonik, c_a = 1.400 m/s dan waktu bolak-balik t = 14,3 ns memberi h = 1.400 × 14,3 × 10⁻⁹/2 = 10,01 μm. Latihan: hitung C jika ε = 2,0 × 10⁻¹¹ F/m, A = 0,0008 m², dan h = 4 μm; lalu hitung h ultrasonik jika c_a = 1.500 m/s dan t = 12 ns.</p>
  <h4>Batas Cakupan</h4>
  <p>Model keping sejajar mengabaikan efek tepi, variasi permitivitas, dan perubahan geometri; metode ultrasonik bergantung pada kalibrasi kecepatan rambat dan pemisahan gema. Prosedur pemilihan ukuran bantalan dan perhitungan kapasitas beban berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman satuan listrik, gelombang, dan ketebalan film. Data eksperimen dapat dipakai untuk memvalidasi diagnosis pada Subbab B dan menilai efektivitas mitigasi pada Subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum pada sensor kapasitif adalah memasukkan ketebalan dalam μm seolah-olah bersatuan m, sehingga hasil meleset dengan faktor satu juta. Pada ultrasonik, pastikan apakah waktu yang diberikan merupakan lintasan satu arah atau bolak-balik sebelum menggunakan faktor dua.</p>
  </details>
  <details>
  <summary><h3>E. Strategi mitigasi ketidakstabilan melalui profil alur dan bantalan tilting-pad</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas prinsip mitigasi ketidakstabilan melalui pengaturan suplai dan profil alur serta penggunaan bantalan tilting-pad. Pemilihan strategi dikaitkan dengan arah gaya silang, kestabilan orbit, temperatur, dan kebutuhan validasi pada kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan bagaimana geometri alur dan gerak bebas pad mengubah respons film serta membandingkan fungsi kedua strategi mitigasi. Pembaca dapat menghitung daya geser ideal dari data viskositas, kecepatan, luas, dan ketebalan film untuk menilai konsekuensi termal awal.</p>
  <h4>Poin bahasan</h4>
  <p>Profil alur dapat mengatur suplai minyak dan distribusi tekanan, tetapi geometri yang tidak tepat dapat menambah kehilangan aliran atau mengganggu kontinuitas film (Stachowiak & Batchelor, 2014). Bantalan tilting-pad memungkinkan tiap pad menyesuaikan orientasi terhadap arah aliran sehingga karakter gaya silang dapat berkurang dan kestabilan dinamik meningkat. Sebagai estimasi daya geser Couette, dengan μ = 0,020 Pa·s, U = 5 m/s, h = 100 μm, dan luas geser A = 0,010 m², tegangan geser τ = 1.000 Pa dan daya P = τUA = 50 W. Nilai ini mengabaikan aliran tekanan, rugi tepi, dan perubahan viskositas akibat temperatur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bantalan tilting-pad adalah bantalan dengan beberapa pad yang dapat berputar pada tumpuannya untuk membentuk baji pelumasan yang menyesuaikan diri. Profil alur adalah geometri saluran atau cekungan pada bantalan untuk mengarahkan suplai dan aliran minyak. Dalam estimasi geser, P dalam W, τ dalam Pa, U dalam m/s, A dalam m², h dalam m, dan μ dalam Pa·s; domainnya adalah pendekatan aliran Couette pada permukaan geser.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah estimasi termal awal: samakan satuan μ, U, h, dan A; hitung τ = μU/h; lalu hitung P = τUA. Contoh: μ = 0,020 Pa·s, U = 5 m/s, h = 100 μm = 0,00010 m, A = 0,010 m². Maka τ = 0,020 × 5/0,00010 = 1.000 Pa dan P = 1.000 × 5 × 0,010 = 50 W. Setelah estimasi, evaluasi temperatur, suplai minyak, gaya dinamik, dan respons rotor untuk membandingkan rancangan alur atau tilting-pad.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada μ = 0,020 Pa·s, U = 5 m/s, h = 100 μm, dan A = 0,010 m², τ = μU/h = 0,020 × 5/0,00010 = 1.000 Pa. Daya geser ideal P = τUA = 1.000 × 5 × 0,010 = 50 W. Angka ini merupakan estimasi kontribusi geser pada luas tersebut, bukan daya total bantalan. Latihan: hitung τ dan P jika μ = 0,018 Pa·s, U = 4 m/s, h = 90 μm, dan A = 0,012 m².</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan daya hanya model geser sederhana dan tidak menggantikan analisis termohidrodinamik atau rotor-dinamik. Prosedur memilih dimensi, menghitung beban, dan memilih rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyaratnya adalah pemahaman distribusi tekanan, tegangan geser, serta diagnosis oil whirl dan oil whip. Evaluasi mitigasi perlu menggunakan hasil pengukuran film dari Subbab D dan pemeriksaan gejala pada Subbab B serta C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum adalah menganggap alur selalu meningkatkan kestabilan atau memperlakukan bantalan tilting-pad sebagai jaminan bebas getaran. Bandingkan respons dinamik, suplai minyak, dan temperatur pada kondisi operasi nyata, serta pastikan konversi μm ke m benar saat menghitung daya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Analisis Film Bantalan dan Kontak Roda Gigi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan analisis pembentukan film pada bantalan jurnal turbin uap dengan analisis kontak elasto-hidrodinamik pada roda gigi taji. Contoh kuantitatif menghubungkan parameter operasi, distribusi tekanan, tebal film, temperatur, dan rasio ketebalan film spesifik. Pemilihan ukuran bantalan serta kajian grease dan keausan tetap berada di luar cakupan bab.</p>
  <details>
  <summary><h3>A. Data operasi bantalan jurnal turbin uap dan pasangan kontak roda gigi taji</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan data geometri, beban, kecepatan, sifat oli, dan kekasaran permukaan yang diperlukan untuk dua analisis pada bab ini. Pemeriksaan konsistensi satuan dan keadaan aliran menjadi dasar bagi perhitungan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengubah putaran menjadi kecepatan sudut dan kecepatan permukaan, serta memeriksa satuan seluruh data operasi. Pembaca juga dapat menghitung bilangan Reynolds film dengan data yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus bantalan menggunakan diameter 0,10 m, panjang 0,10 m, kelonggaran radial 100 μm, beban 20.000 N, putaran 3.000 rpm, viskositas dinamik 0,020 Pa·s, dan massa jenis oli 860 kg/m³ pada 60 °C. Kecepatan sudutnya 314,16 rad/s dan kecepatan permukaan jurnalnya 15,71 m/s; dengan tebal karakteristik 100 μm, bilangan Reynoldsnya sekitar 67,5 sehingga pendekatan aliran laminar layak untuk ilustrasi pengantar. Kasus roda gigi menggunakan beban garis 100.000 N/m, kecepatan entrainment 5,0 m/s, viskositas dinamik 0,040 Pa·s, jari-jari kelengkungan ekuivalen 0,010 m, modulus elastisitas ekuivalen 115 GPa, dan koefisien tekanan-viskositas 2,0 × 10⁻⁸ Pa⁻¹. Kekasaran akar kuadrat rerata masing-masing permukaan roda gigi diasumsikan 0,30 μm; pengaruh suhu terhadap viskositas kelak harus dinilai dengan kurva viskositas-suhu oli aktual (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D adalah diameter jurnal (m), L panjang bantalan (m), c kelonggaran radial (m), W beban (N), n putaran (s⁻¹), ω kecepatan sudut (rad/s), U kecepatan permukaan atau entrainment (m/s), μ viskositas dinamik (Pa·s), ρ massa jenis (kg/m³), dan Re bilangan Reynolds (tak berdimensi). Data roda gigi memakai w sebagai beban per satuan panjang (N/m), R′ sebagai jari-jari ekuivalen (m), E′ sebagai modulus ekuivalen (Pa), α sebagai koefisien tekanan-viskositas (Pa⁻¹), serta Rq sebagai kekasaran permukaan (m); satuan SI harus konsisten dan π tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi putaran: n = rpm/60; ω = 2πn; U = ωD/2. Tekanan rata-rata bantalan p = W/(LD). Pemeriksaan aliran: Re = ρUh/μ, dengan h tebal karakteristik yang dinyatakan eksplisit. Untuk dua permukaan, kekasaran gabungan σ = √(Rq1² + Rq2²). Langkah kerja: catat besaran dan satuannya, ubah rpm ke s⁻¹, hitung besaran turunan, lalu periksa dimensi setiap hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk bantalan, n = 3.000/60 = 50 s⁻¹; ω = 2π × 50 = 314,16 rad/s; U = 314,16 × 0,10/2 = 15,71 m/s. Tekanan rata-rata p = 20.000/(0,10 × 0,10) = 2,00 × 10⁶ Pa. Dengan h = 100 × 10⁻⁶ m, Re = 860 × 15,71 × 100 × 10⁻⁶/0,020 = 67,5. Latihan: hitung ω dan U untuk jurnal berdiameter 0,12 m yang berputar pada 1.800 rpm; hasil acuan masing-masing 188,50 rad/s dan 11,31 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Data dan pemeriksaan ini merupakan kondisi awal ideal, bukan spesifikasi rancangan atau jaminan kinerja mesin. Pemilihan ukuran bantalan, kapasitas beban rancangan, dan rasio L/D diserahkan kepada Buku 06; grease dan grading NLGI kepada Buku 75.</p>
  <h4>Keterkaitan</h4>
  <p>Konversi data pada subbab ini menjadi prasyarat perhitungan Sommerfeld, tebal film, dan temperatur pada subbab B. Nilai kecepatan entrainment, beban garis, dan sifat material digunakan kembali pada subbab C.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan 3.000 rpm langsung sebagai putaran per detik atau memakai kelonggaran diametral sebagai kelonggaran radial. Hindari keduanya dengan mengonversi rpm melalui pembagian 60 dan menetapkan definisi c sebelum menghitung.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan parameter Sommerfeld, tebal film minimum, dan kenaikan temperatur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan parameter Sommerfeld dan pendekatan geometri film untuk menautkan kondisi operasi bantalan jurnal dengan tebal film minimum. Estimasi pemanasan menggunakan daya geser dan neraca energi sederhana yang asumsi-asumsinya dinyatakan secara terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung parameter Sommerfeld dan tebal film minimum dari data kasus. Pembaca juga dapat memperkirakan tegangan geser, daya disipasi, dan kenaikan temperatur oli dengan asumsi aliran yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk jari-jari jurnal r = 0,050 m dan kelonggaran radial c = 100 μm, parameter Sommerfeld didefinisikan sebagai S = (μn/p)(r/c)², dengan n dalam s⁻¹. Data kasus memberi S = 1,25; untuk ilustrasi, rasio eksentrisitas ε = 0,55 diambil dari pembacaan kurva solusi bantalan yang sesuai, sehingga hmin = c(1 − ε) = 45 μm. Tegangan geser Couette diperkirakan sebagai τ = μU/h̄ = 3.142 Pa dengan h̄ = 100 μm; pada luas geser πDL, daya geser sekitar 1.551 W. Jika debit oli diasumsikan 1,0 × 10⁻³ m³/s dan kalor jenisnya 2.000 J/(kg·°C), kenaikan temperatur adiabatik sederhana sekitar 0,90 °C; koreksi nyata memerlukan neraca panas dan aliran yang lebih lengkap (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S adalah parameter Sommerfeld tak berdimensi, p tekanan rata-rata bantalan (Pa), r jari-jari jurnal (m), ε rasio eksentrisitas tak berdimensi, hmin tebal film minimum (m), dan h̄ tebal film karakteristik (m). τ adalah tegangan geser (Pa), P daya disipasi (W), Q debit (m³/s), cp kalor jenis (J/(kg·°C)), dan ΔT kenaikan temperatur (°C). Nilai ε bergantung pada solusi geometri dan kondisi operasi, bukan konstanta universal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p = W/(LD), lalu S = (μn/p)(r/c)². Dapatkan ε dari solusi atau kurva bantalan untuk konfigurasi yang sama dan hitung hmin = c(1 − ε). Untuk estimasi Couette, gunakan τ = μU/h̄, P = τUπDL, dan ΔT = P/(ρQcp). Langkah ini merupakan estimasi orde pertama; jangan menafsirkan h̄ = c sebagai distribusi film sesungguhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 2,00 × 10⁶ Pa dan r/c = 0,050/(100 × 10⁻⁶) = 500. Maka S = (0,020 × 50/2,00 × 10⁶) × 500² = 1,25. Dengan ε = 0,55, hmin = 100 μm × 0,45 = 45 μm. τ = 0,020 × 15,71/(100 × 10⁻⁶) = 3.142 Pa; P = 3.142 × 15,71 × π × 0,10 × 0,10 = 1.551 W. ΔT = 1.551/(860 × 1,0 × 10⁻³ × 2.000) = 0,90 °C. Latihan: gunakan μ = 0,030 Pa·s, n = 40 s⁻¹, p = 1,50 × 10⁶ Pa, r/c = 400, dan ε = 0,60; hitung S dan hmin jika c = 80 μm. Hasil acuan S = 1,28 dan hmin = 32 μm.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai ε pada contoh merupakan pembacaan ilustratif solusi bantalan, bukan hasil desain atau prediksi universal; distribusi tekanan dan temperatur nyata memerlukan kondisi batas, debit, serta sifat oli yang sesuai. Perancangan ukuran bantalan dan pemilihan rasio L/D diserahkan kepada Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Subbab ini menggunakan data A dan menyiapkan pemahaman tentang film fluida untuk membandingkannya dengan film EHL pada subbab C. Nilai hmin dan kenaikan temperatur selanjutnya dipertimbangkan ketika mengevaluasi risiko operasi pada subbab D dan E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan hitung yang sering terjadi ialah memakai diameter sebagai r atau mencampur μm dengan m sehingga S dan hmin meleset besar. Gunakan r = D/2, ubah seluruh panjang ke meter dalam rumus, dan bedakan hasil hitung dari nilai ε yang dibaca dari solusi.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan tekanan Hertz, parameter W*, U*, G*, dan tebal film EHL roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan deformasi elastis kontak roda gigi dengan kenaikan viskositas akibat tekanan dan pembentukan film EHL. Perhitungan menggunakan pendekatan kontak garis dan korelasi film minimum yang dinyatakan untuk kondisi elastohidrodinamik yang sesuai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tekanan Hertz maksimum dan kelompok tak berdimensi W*, U*, serta G* untuk kontak garis. Pembaca dapat menggunakan korelasi tebal film minimum untuk memperoleh estimasi film EHL dalam satuan SI.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk kontak garis ideal, tekanan Hertz maksimum dihitung dari p0 = √(wE′/(πR′)); data kasus menghasilkan sekitar 6,05 × 10⁸ Pa. Kelompok tak berdimensi yang digunakan ialah W* = w/(E′R′) = 8,70 × 10⁻⁵, U* = μuₑ/(E′R′) = 1,74 × 10⁻¹⁰, dan G* = αE′ = 2.300. Korelasi pendekatan film minimum kontak garis yang dipakai adalah Hmin = 2,65(U*)⁰·⁷(G*)⁰·⁵⁴(W*)⁻⁰·¹³, dengan Hmin = hmin/R′; hasilnya Hmin sekitar 1,45 × 10⁻⁴ dan hmin sekitar 1,45 μm. Korelasi empiris ini bergantung pada definisi kelompok tak berdimensi dan asumsi kontak, sehingga pemakaiannya harus mengikuti konvensi rujukan yang sama (Hamrock dkk., 2004).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>w adalah beban per satuan panjang kontak (N/m), E′ modulus elastisitas ekuivalen (Pa), R′ jari-jari kelengkungan ekuivalen (m), dan p0 tekanan Hertz maksimum (Pa). μ adalah viskositas dinamik inlet (Pa·s), uₑ kecepatan entrainment (m/s), α koefisien tekanan-viskositas (Pa⁻¹), sedangkan W*, U*, G*, dan Hmin merupakan kelompok tak berdimensi; hmin adalah tebal film minimum (m). Simbol ′ menandai besaran ekuivalen kontak, bukan turunan waktu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tekanan kontak garis: p0 = √(wE′/(πR′)). Kelompok tak berdimensi: W* = w/(E′R′), U* = μuₑ/(E′R′), G* = αE′. Korelasi yang dipakai: Hmin = 2,65(U*)⁰·⁷(G*)⁰·⁵⁴(W*)⁻⁰·¹³ dan hmin = HminR′. Prosedur: pastikan w dalam N/m, ubah E′ ke Pa dan R′ ke m, hitung kelompok tanpa dimensi, evaluasi korelasi, lalu ubah hasil film ke μm.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p0 = √[(100.000 × 115 × 10⁹)/(π × 0,010)] = 6,05 × 10⁸ Pa. W* = 100.000/(115 × 10⁹ × 0,010) = 8,70 × 10⁻⁵; U* = (0,040 × 5,0)/(115 × 10⁹ × 0,010) = 1,74 × 10⁻¹⁰; G* = 2,0 × 10⁻⁸ × 115 × 10⁹ = 2.300. Substitusi ke korelasi memberi Hmin sekitar 1,45 × 10⁻⁴, sehingga hmin = 1,45 × 10⁻⁴ × 0,010 m = 1,45 × 10⁻⁶ m = 1,45 μm. Latihan: untuk w = 80.000 N/m, E′ = 120 GPa, R′ = 0,012 m, μ = 0,030 Pa·s, uₑ = 4,0 m/s, dan α = 1,8 × 10⁻⁸ Pa⁻¹, hitung p0, W*, U*, dan G*; hasil acuan p0 sekitar 5,05 × 10⁸ Pa, W* = 5,56 × 10⁻⁵, U* = 8,33 × 10⁻¹¹, dan G* = 2.160.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh memakai kontak garis ideal, oli Newtonian, sifat inlet tetap, dan korelasi film minimum yang dinyatakan; efek termal, kekasaran, serta geometri gigi lengkap tidak diselesaikan. Pembahasan tidak mencakup prosedur pemilihan ukuran bantalan maupun teori aus.</p>
  <h4>Keterkaitan</h4>
  <p>Data material dan operasi dari subbab A menjadi masukan langsung untuk tekanan Hertz dan kelompok EHL. Tebal film minimum hasil subbab ini dipadukan dengan kekasaran pada subbab D.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum ialah memasukkan beban total roda gigi sebagai w dalam N/m atau memakai E′ dalam GPa tanpa mengubahnya ke Pa. Periksa dimensi setiap kelompok tak berdimensi dan pastikan korelasi film yang dipilih memang untuk kontak garis.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi rasio ketebalan film spesifik λ terhadap batas aman operasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai pemisahan permukaan melalui rasio antara tebal film minimum dan kekasaran gabungan. Penilaian membedakan estimasi film EHL ideal dari kondisi aktual yang dipengaruhi temperatur, kontaminasi, dan variasi kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kekasaran gabungan dan rasio λ dari hasil analisis kontak roda gigi. Pembaca dapat menafsirkan nilai λ sebagai indikator risiko kontak asperitas tanpa menganggapnya sebagai jaminan bebas kerusakan.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio ketebalan film spesifik didefinisikan sebagai λ = hmin/σ, dengan σ = √(Rq1² + Rq2²). Untuk dua permukaan dengan Rq masing-masing 0,30 μm dan tebal film hasil subbab C sebesar 1,45 μm, σ = 0,424 μm dan λ = 3,42. Sebagai pedoman interpretatif, λ sekitar 3 atau lebih menunjukkan pemisahan film yang baik dalam kondisi ideal, sedangkan nilai yang menurun menuju 1 menandakan peluang interaksi asperitas yang makin besar; batas operasional harus disesuaikan dengan material, geometri, dan ketidakpastian pengukuran. Penilaian tidak menggantikan evaluasi pelumas dan kondisi mesin secara menyeluruh (Hutchings & Shipway, 2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>λ adalah rasio ketebalan film spesifik tak berdimensi, hmin tebal film minimum (m atau μm), Rq1 dan Rq2 kekasaran akar kuadrat rerata dua permukaan (m atau μm), serta σ kekasaran gabungan dengan satuan yang sama. λ adalah indikator pemisahan permukaan pada skala kekasaran, bukan besaran tekanan atau probabilitas kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung σ = √(Rq1² + Rq2²), kemudian λ = hmin/σ. Gunakan satuan panjang yang sama untuk pembilang dan penyebut. Langkah keputusan: hitung λ, bandingkan dengan pedoman yang relevan untuk aplikasi, lalu pertimbangkan ketidakpastian film, kekasaran, temperatur, dan kondisi operasi sebelum menetapkan kelayakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: σ = √[(0,30 μm)² + (0,30 μm)²] = √0,18 μm² = 0,424 μm. Dengan hmin = 1,45 μm, λ = 1,45/0,424 = 3,42. Nilai ini mengindikasikan pemisahan film yang baik menurut pedoman umum, tetapi tidak menjamin operasi aman jika suhu menaikkan kehilangan viskositas atau permukaan mengalami kerusakan. Latihan: bila hmin = 0,80 μm, Rq1 = 0,40 μm, dan Rq2 = 0,30 μm, hitung σ dan λ; hasil acuan σ = 0,50 μm dan λ = 1,60.</p>
  <h4>Batas Cakupan</h4>
  <p>Pedoman λ bukan batas universal yang berdiri sendiri dan tidak memperhitungkan seluruh variasi lokal permukaan atau transien operasi. Mekanisme keausan, termasuk persamaan Archard, menjadi cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Perhitungan memerlukan hmin dari subbab C dan data kekasaran dari subbab A. Hasil λ menjadi masukan untuk rekomendasi viskositas dan suhu kerja pada subbab E.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konkret ialah menjumlahkan Rq1 dan Rq2 secara langsung, bukan menggabungkannya dengan akar jumlah kuadrat, atau mencampur μm dengan m. Samakan satuan dan gunakan σ = √(Rq1² + Rq2²) sebelum menghitung λ.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi viskositas oli dan penyesuaian suhu kerja untuk mencegah kontak logam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerjemahkan hasil film, temperatur, dan rasio λ menjadi langkah evaluasi pelumas dan pengendalian suhu. Rekomendasi dibatasi sebagai prosedur teknis berbasis data, bukan pemilihan merek atau kelas oli tanpa informasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi hubungan perubahan viskositas dan suhu dengan pembentukan film pada bantalan serta kontak EHL. Pembaca dapat menyusun rekomendasi pemeriksaan dan penyesuaian operasi yang didukung data viskositas-suhu.</p>
  <h4>Poin bahasan</h4>
  <p>Viskositas inlet yang lebih tinggi umumnya meningkatkan tebal film hidrodinamik dan EHL, tetapi juga dapat menaikkan rugi gesek dan pemanasan; karena itu viskositas harus dinilai pada suhu operasi, bukan hanya pada suhu acuan. Untuk ilustrasi sensitivitas, korelasi subbab C memberi hmin berbanding μ⁰·⁷: kenaikan μ dari 0,040 menjadi 0,050 Pa·s pada kondisi lain tetap menaikkan estimasi film dengan faktor (0,050/0,040)⁰·⁷ = 1,17, sehingga hmin menjadi sekitar 1,70 μm dan λ sekitar 4,00. Rekomendasi operasional ialah memakai kurva viskositas-suhu dan data pabrikan, memantau suhu serta debit oli, dan memeriksa kembali λ pada kondisi terpanas yang stabil. Pemilihan viskositas harus menyeimbangkan pembentukan film, kehilangan daya, dan batas suhu mesin (Stachowiak & Batchelor, 2014).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>μ(T) adalah viskositas dinamik oli pada suhu T (Pa·s), ΔT perubahan suhu (°C), hmin tebal film minimum (m), dan λ rasio ketebalan film spesifik tak berdimensi. Hubungan μ(T) harus berasal dari data oli aktual; simbol ° menyatakan derajat suhu dan tidak mengubah satuan viskositas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sensitivitas EHL pada kondisi lain tetap, hmin,2/hmin,1 = (μ2/μ1)⁰·⁷. Setelah memperoleh hmin,2, hitung λ2 = hmin,2/σ. Prosedur rekomendasi: tentukan suhu operasi terburuk yang relevan, dapatkan μ pada suhu itu dari kurva oli, hitung ulang film dan λ, lalu verifikasi temperatur, debit, dan batas pabrikan sebelum mengubah kelas viskositas atau sistem pendingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari μ1 = 0,040 Pa·s dan hmin,1 = 1,45 μm, naikkan viskositas inlet menjadi μ2 = 0,050 Pa·s. Faktor film = (0,050/0,040)⁰·⁷ = 1,17; hmin,2 = 1,45 × 1,17 = 1,70 μm. Dengan σ = 0,424 μm, λ2 = 1,70/0,424 = 4,01. Hasil ini hanya analisis sensitivitas: viskositas tersebut harus tersedia pada suhu operasi aktual dan tidak boleh dipilih tanpa pemeriksaan rugi gesek serta batas pabrikan. Latihan: jika viskositas turun dari 0,040 menjadi 0,032 Pa·s dan hmin awal 1,45 μm, tentukan estimasi hmin baru dan λ untuk σ = 0,424 μm; hasil acuan hmin sekitar 1,24 μm dan λ sekitar 2,93.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan sensitivitas menganggap kondisi lain tetap dan tidak memodelkan perubahan temperatur, aliran, atau reologi oli secara terkopel. Pelumasan grease dan grading NLGI berada di Buku 75; pembahasan keausan dan persamaan Archard berada di Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Rekomendasi menggunakan hasil temperatur dari subbab B, tebal film EHL dari subbab C, dan λ dari subbab D. Evaluasi akhir perlu mengembalikan nilai viskositas pada suhu operasi ke perhitungan film dan memeriksa kesesuaiannya dengan data pabrikan.</p>
  <h4>Kesalahan umum</h4>
  <p>Kesalahan konsep ialah menganggap oli dengan viskositas nominal lebih tinggi selalu lebih aman, tanpa memperhitungkan viskositas pada suhu kerja dan rugi gesek. Gunakan data μ(T), hitung ulang film pada suhu terburuk, lalu verifikasi batas temperatur dan debit yang diizinkan.</p>
  </details>
</details>
