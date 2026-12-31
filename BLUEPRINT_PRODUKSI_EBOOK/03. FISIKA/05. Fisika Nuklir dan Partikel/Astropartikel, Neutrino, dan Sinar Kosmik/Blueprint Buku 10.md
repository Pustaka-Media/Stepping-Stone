<h1>Shower Udara: EAS dan Detektor Permukaan</h1>

<h2>Daftar Bab Buku 10</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas Extensive Air Shower (EAS) dan detektor permukaan: model Heitler dan Heitler-Matthews, profil longitudinal Gaisser-Hillas, distribusi lateral NKG, radiasi Cherenkov, array detektor permukaan (WCD/sintilator), teleskop fluoresensi (FD), rekonstruksi arah dan energi hibrida, identifikasi massa dan Muon Puzzle, deteksi radio, serta simulasi Monte Carlo. Pencitraan teleskop astronomi optik dibahas di rumpun Astronomi Observasional.</p>

<details>
<summary><h2>Bab 1: Pengantar Extensive Air Shower (EAS) di Atmosfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan dan pengamatan shower udara luas dari interaksi primer di atmosfer sampai alasan penggunaan detektor permukaan, serta menetapkan batas materi Buku 10 terhadap Buku 09 dan Astronomi Observasional.</p>
  <details>
  <summary><h3>A. Interaksi pertama partikel kosmik primer pada ketinggian sekitar 20 km</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa ketinggian interaksi pertama bersifat stokastik dan menghubungkan ketinggian dengan kedalaman atmosfer yang dilalui partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kedalaman atmosfer pada ketinggian yang ditentukan menggunakan model eksponensial dan menyatakan keterbatasan hasilnya.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan atmosfer eksponensial, kedalaman atmosfer berkurang terhadap ketinggian, tetapi lokasi interaksi pertama berfluktuasi karena proses tumbukan bersifat probabilistik. Dengan tinggi skala 8 km, kedalaman pada 20 km sekitar 84,5 g/cm², bukan nilai tetap untuk semua shower (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah kedalaman atmosfer atau massa kolom, dalam kg/m² atau g/cm²; h adalah ketinggian, dalam m atau km; X₀ adalah kedalaman atmosfer di permukaan; H adalah tinggi skala atmosfer, dalam m atau km.</p>
  <h4>Rumus &amp; prosedur</h4><p>X(h)=X₀ exp(−h/H). Langkah 1: masukkan X₀=1030 g/cm², h=20 km, dan H=8 km. Langkah 2: hitung X=1030 exp(−2,5)=84,5 g/cm², setara dengan 845 kg/m².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X₀=1030 g/cm², h=20 km, dan H=8 km, kedalaman atmosfer ialah 84,5 g/cm² atau 845 kg/m². Latihan: hitung X pada h=16 km dengan parameter yang sama (Jawaban: 139,3 g/cm²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 1A menyediakan kondisi awal bagi pemisahan komponen shower pada subbab 1B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyatakan 20 km sebagai ketinggian interaksi yang pasti, padahal kedalaman interaksi pertama berfluktuasi.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan tiga komponen shower: hadronik, elektromagnetik, dan muon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan jalur pembentukan tiga komponen utama shower dan pertukaran energi di antara komponen tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan partikel shower ke dalam tiga komponen utama dan menuliskan neraca energi yang menyertakan energi tak teramati.</p>
  <h4>Poin bahasan</h4><p>Komponen hadronik terbentuk melalui tumbukan dan peluruhan hadron, sedangkan peluruhan pion netral memasok foton bagi komponen elektromagnetik. Peluruhan pion dan kaon bermuatan menghasilkan muon dan neutrino, sehingga neraca energi harus mengakui energi yang dibawa partikel tak teramati (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E₀ adalah energi primer dalam joule atau eV; E_h, E_em, dan E_μ masing-masing adalah energi komponen hadronik, elektromagnetik, dan muon; E_inv adalah energi tak teramati, termasuk yang dibawa neutrino, semuanya dalam satuan energi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₀=E_h+E_em+E_μ+E_inv. Langkah 1: samakan satuan semua suku. Langkah 2: jumlahkan energi komponen yang terukur dan tak teramati untuk memeriksa neraca energi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_h=0,020 J, E_em=0,100 J, dan E_μ=0,010 J untuk E₀=0,160 J, maka E_inv=0,030 J. Latihan: hitung E_inv jika E₀=0,160 J, E_h=0,015 J, E_em=0,110 J, dan E_μ=0,012 J (Jawaban: 0,023 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 1B merinci komponen yang membentuk populasi partikel yang jumlah puncaknya dibahas pada subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap seluruh energi primer terdeposit sebagai energi elektromagnetik dan mengabaikan energi neutrino.</p>
  </details>
  <details>
  <summary><h3>C. Perkiraan jumlah partikel puncak untuk primer 10¹⁸ eV</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji klaim orde 10⁹ partikel dengan pendekatan Heitler dan membedakan estimasi sederhana dari hasil shower nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi jumlah partikel maksimum dari energi primer dan energi kritis serta menilai perbedaan orde besarnya.</p>
  <h4>Poin bahasan</h4><p>Dalam model Heitler sederhana, jumlah partikel maksimum diperkirakan sebanding dengan energi shower yang tersedia dibagi energi kritis elektromagnetik udara, sekitar 85 MeV. Untuk primer 10¹⁸ eV, estimasi ini menghasilkan sekitar 1,2×10¹⁰, sehingga angka 10⁹ tidak dapat diperlakukan sebagai nilai universal tanpa menjelaskan model dan definisi jumlah partikel (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N_max adalah jumlah partikel pada maksimum shower, tanpa satuan; E₀ adalah energi primer; E_c adalah energi kritis elektron dalam udara, diambil sekitar 85 MeV pada estimasi sederhana.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_max≈E₀/E_c. Langkah 1: ubah E_c=85 MeV menjadi 8,5×10⁷ eV. Langkah 2: hitung 10¹⁸ eV/(8,5×10⁷ eV)=1,176470588×10¹⁰, atau 1,2×10¹⁰ dengan dua angka penting.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan E₀=10¹⁸ eV dan E_c=85 MeV, model Heitler memberi N_max≈1,176470588×10¹⁰, dibulatkan menjadi 1,2×10¹⁰; ini menunjukkan bahwa angka 10⁹ bukan hasil langsung rumus tersebut. Latihan: hitung N_max untuk E₀=10¹⁷ eV dengan E_c sama (Jawaban: 1,176470588×10⁹, atau 1,2×10⁹ dengan dua angka penting).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 1C membahas jumlah partikel pada puncak shower, sedangkan subbab 1D membahas distribusi waktu kedatangannya di permukaan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengutip 10⁹ sebagai angka pasti untuk 10¹⁸ eV tanpa menyebut bahwa estimasi Heitler dengan E_c=85 MeV memberi sekitar 1,2×10¹⁰.</p>
  </details>
  <details>
  <summary><h3>D. Jejak waktu tiba berbentuk piringan tipis di permukaan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan front shower yang mendekati bentuk piringan tipis dan memperkirakan selisih waktu akibat kelengkungan front.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih waktu geometris orde pertama antara partikel pada sumbu shower dan partikel pada jarak lateral tertentu.</p>
  <h4>Poin bahasan</h4><p>Partikel shower tiba dalam front yang relatif tipis, tetapi hamburan dan sebaran jalur membuat ketebalan waktu terukur tidak nol. Untuk front yang didekati sebagai permukaan bola berjari-jari R, selisih waktu geometris pada jarak lateral r dapat diperkirakan dengan pendekatan sudut kecil (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Δt adalah selisih waktu dalam sekon; r adalah jarak lateral dari sumbu shower dalam meter; R adalah jari-jari kelengkungan front dalam meter; c=299 792 458 m/s adalah laju cahaya di vakum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt≈r²/(2cR). Langkah 1: masukkan r=100 m, R=10 000 m, dan c=299 792 458 m/s. Langkah 2: hitung Δt≈10 000/(2×299 792 458×10 000)=1,667820475×10⁻⁶ s, atau 1,67 μs.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r=100 m dan R=10 km, selisih waktu geometris pendekatan ialah 1,667820475 μs, dibulatkan menjadi 1,67 μs. Latihan: hitung Δt untuk r=50 m dengan R=10 km (Jawaban: 4,169551188×10⁻⁷ s, atau 0,417 μs).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 1D menghubungkan geometri front dengan sinyal detektor permukaan yang menjadi alasan praktis pada subbab 1E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai r/c sebagai selisih waktu kelengkungan, padahal pendekatan geometris untuk front bola memberi Δt≈r²/(2cR).</p>
  </details>
  <details>
  <summary><h3>E. Mengapa deteksi shower udara mutlak di atas energi PeV</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kebutuhan detektor berluas besar ketika fluks partikel primer berenergi tinggi rendah dan shower dapat diamati melalui banyak partikel sekundernya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi PeV ke joule dan menggunakan hubungan laju kejadian untuk menjelaskan peran luas efektif, sudut ruang, dan waktu pengamatan.</p>
  <h4>Poin bahasan</h4><p>Pada energi sangat tinggi, laju kedatangan primer makin rendah sehingga pengamatan langsung dengan detektor kecil tidak memadai untuk mengumpulkan banyak kejadian. Detektor permukaan memanfaatkan jejak partikel sekunder yang menyebar luas dan meningkatkan luas efektif pengamatan shower (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>PeV adalah petaelektronvolt, dengan 1 PeV=10¹⁵ eV; E adalah energi dalam joule; Φ adalah fluks diferensial terintegrasi dalam m⁻² s⁻¹ sr⁻¹; A adalah luas efektif dalam m²; Ω adalah sudut ruang dalam sr; T adalah waktu dalam sekon; N adalah jumlah kejadian.</p>
  <h4>Rumus &amp; prosedur</h4><p>N≈ΦAΩT. Langkah 1: pastikan Φ, A, Ω, dan T merujuk pada rentang energi serta penerimaan instrumen yang sama. Langkah 2: kalikan besaran tersebut untuk memperoleh estimasi jumlah kejadian.</p>
  <h4>Contoh &amp; latihan</h4><p>Konversi 1 PeV memberi 10¹⁵×1,602176634×10⁻¹⁹ J=1,602176634×10⁻⁴ J. Latihan: hitung energi 2 PeV dalam joule (Jawaban: 3,204353268×10⁻⁴ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 1E menerapkan gambaran shower pada kebutuhan pengamatan, sedangkan subbab 1F menetapkan batas cakupan buku dan hubungan antarrumpun.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan energi 1 PeV dengan 1 joule, padahal nilainya hanya 1,602176634×10⁻⁴ joule.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 10 terhadap Buku 09 dan rumpun Astronomi Observasional</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan bahwa Buku 10 berfokus pada shower udara dan detektor permukaan, Buku 09 pada konteks astrofisika sumber, dan Astronomi Observasional pada metode pengamatan astronomi yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan sedikitnya tiga pertanyaan ilmiah berdasarkan apakah pertanyaan itu menyangkut detektor shower, astrofisika sumber, atau observasi astronomi optik.</p>
  <h4>Poin bahasan</h4><p>Pembahasan Buku 10 mencakup interaksi shower, observabel partikel sekunder, dan prinsip pengukuran oleh detektor permukaan. Pembahasan sifat serta asal astrofisika sumber ditempatkan di Buku 09, sedangkan pencitraan teleskop astronomi optik berada di luar cakupan bab ini (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E_rec adalah energi primer hasil rekonstruksi dalam eV atau joule; E_dep adalah energi terdeposit; E_inv adalah energi yang tidak terukur langsung; detektor permukaan adalah instrumen di permukaan yang merekam partikel sekunder shower.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_rec≈E_dep+E_inv. Langkah 1: nyatakan E_dep dan E_inv dalam satuan yang sama. Langkah 2: jumlahkan keduanya sebagai skema neraca energi untuk rekonstruksi, dengan koreksi instrumen dan model yang tidak dirinci di subbab ini.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_dep=0,120 J dan estimasi E_inv=0,040 J, maka E_rec≈0,160 J. Latihan: tentukan E_rec untuk E_dep=0,090 J dan E_inv=0,025 J (Jawaban: 0,115 J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 1F menutup rangkaian 1A sampai 1E dengan memisahkan cakupan Buku 10 dari Buku 09 dan rumpun Astronomi Observasional.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan rekonstruksi energi dari detektor permukaan dengan pengukuran langsung seluruh energi primer tanpa koreksi energi tak teramati.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kaskade Elektromagnetik: Model Heitler</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada model Heitler satu dimensi untuk perkembangan kaskade elektromagnetik di atmosfer, dari proses pembelahan energi hingga estimasi kedalaman maksimum.</p>
  <details>
  <summary><h3>A. Mekanisme Bremstrahlung Elektron dan Produksi Pasangan Foton</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pergiliran elektron atau positron yang memancarkan foton melalui bremstrahlung dan foton berenergi tinggi yang menghasilkan pasangan elektron-positron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengurutkan dua proses tersebut dan menghitung energi tiap partikel setelah satu pembelahan simetris dalam pendekatan Heitler.</p>
  <h4>Poin bahasan</h4><p>Elektron berenergi tinggi memancarkan foton dalam medan inti melalui bremstrahlung, sedangkan foton berenergi cukup tinggi dapat berubah menjadi pasangan elektron-positron dalam medan inti. Dalam idealisasi Heitler, energi dibagi sama rata pada setiap langkah; pembagian ini merupakan asumsi model, bukan hasil yang wajib terjadi pada setiap interaksi nyata (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Bremstrahlung adalah radiasi pengereman; pasangan elektron-positron terdiri atas e⁻ dan e⁺; E menyatakan energi dalam eV atau joule (J), dengan 1 eV = 1,602176634 × 10⁻¹⁹ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pembelahan simetris: E_anak = E_induk/2. Langkah 1: tetapkan E_induk = 10 GeV untuk foton yang menghasilkan pasangan. Langkah 2: hitung E_e⁻ = E_e⁺ = 10/2 = 5 GeV.</p>
  <h4>Contoh &amp; latihan</h4><p>Foton 10 GeV menghasilkan pasangan dalam pendekatan pembagian sama rata, sehingga elektron dan positron masing-masing berenergi 5 GeV. Latihan: jika elektron 8 GeV memancarkan foton yang membawa separuh energinya, berapa energi foton dan elektron sisanya? (Jawaban: masing-masing 4 GeV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 2A menjadi dasar proses fisik bagi 2B yang mendefinisikan skala panjang radiasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap interaksi nyata selalu membagi energi tepat sama rata adalah keliru karena pembagian sama rata hanya asumsi penyederhanaan model Heitler.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Panjang Radiasi Atmosfer X_0 (~37 g/cm^2)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan panjang radiasi sebagai skala ketebalan massa atmosfer yang mengatur perkembangan elektromagnetik dalam pendekatan Heitler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan X_0 = 37 g/cm² untuk mengubah jumlah langkah kaskade menjadi kedalaman atmosfer dalam g/cm².</p>
  <h4>Poin bahasan</h4><p>Panjang radiasi X_0 adalah skala ketebalan massa yang mencirikan pelemahan energi elektron melalui bremstrahlung dan konversi foton menjadi pasangan dalam bahan. Untuk udara digunakan nilai pendekatan X_0 ≈ 37 g/cm², sehingga X_0 menyatakan kedalaman massa, bukan jarak geometris tetap (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_0 adalah panjang radiasi dalam ketebalan massa, satuan baku g/cm²; t adalah jumlah langkah tak berdimensi; X adalah kedalaman atmosfer dalam g/cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedalaman setelah t langkah: X = tX_0. Langkah 1: masukkan t = 3 dan X_0 = 37 g/cm². Langkah 2: X = 3 × 37 = 111 g/cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiga langkah kaskade dan X_0 = 37 g/cm², kedalaman yang ditempuh dalam model adalah 111 g/cm². Latihan: berapa kedalaman untuk dua langkah dengan nilai X_0 yang sama? (Jawaban: 74 g/cm².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 2B memakai proses pada 2A dan menyediakan skala kedalaman untuk 2C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan X_0 = 37 g/cm² dengan panjang geometris 37 cm adalah keliru karena g/cm² merupakan satuan ketebalan massa.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan Jumlah Partikel N(t) = 2^t pada Model Heitler</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pertumbuhan jumlah partikel dalam model yang menggandakan populasi pada setiap langkah interaksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung N untuk nilai t bilangan bulat dengan menerapkan N(t) = 2^t dan menyebutkan asumsi penggandaan model.</p>
  <h4>Poin bahasan</h4><p>Dalam model Heitler, setiap partikel pada satu langkah menghasilkan dua partikel penerus, sehingga jumlah partikel setelah t langkah adalah N(t) = 2^t jika populasi awal satu partikel. Pertumbuhan ini adalah hasil idealisasi penggandaan seragam dan tidak memasukkan kehilangan energi kontinu atau variasi interaksi (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N(t) adalah jumlah partikel, tak berdimensi; t adalah jumlah langkah generasi, bilangan bulat tak berdimensi; populasi awal yang diasumsikan adalah satu partikel.</p>
  <h4>Rumus &amp; prosedur</h4><p>N(t) = 2^t. Langkah 1: tetapkan t = 5. Langkah 2: hitung N = 2⁵ = 32 partikel.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah lima langkah dari satu partikel awal, model memberi N = 32 partikel. Latihan: berapa partikel setelah empat langkah? (Jawaban: 16 partikel.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 2C menggunakan skala langkah dari 2B dan mengantar pembatasan pertumbuhan pada 2D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung N = 2t alih-alih N = 2^t mengabaikan sifat penggandaan eksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Energi Kritis E_c (~86 MeV di Udara) yang Menghentikan Perkalian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan energi kritis sebagai ambang pendekatan Heitler ketika pembelahan kaskade dihentikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan jumlah langkah sampai energi partikel mencapai E_c untuk energi awal yang merupakan kelipatan pangkat dua dari E_c.</p>
  <h4>Poin bahasan</h4><p>Energi kritis E_c di udara diambil sekitar 86 MeV dalam pendekatan yang digunakan di sini; pada energi sekitar atau di bawah skala ini, kehilangan energi ionisasi menjadi penting dibandingkan kehilangan radiatif elektron. Model Heitler menghentikan penggandaan saat energi per partikel turun ke E_c, sehingga jumlah generasi memenuhi E_0/2^t = E_c (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>E_c adalah energi kritis, sekitar 86 MeV = 0,086 GeV; E_0 adalah energi awal dan E adalah energi per partikel, semuanya dinyatakan dalam eV atau kelipatannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_0/2^t = E_c. Langkah 1: untuk E_0 = 8,6 GeV, hitung E_0/E_c = 8,6/0,086 = 100. Langkah 2: t = log₂(100) ≈ 6,644 langkah; nilai ini bukan bilangan bulat, sehingga penghentian tepat pada ambang tidak terjadi pada generasi bulat dalam model diskret.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_0 = 8,6 GeV dan E_c = 86 MeV, rasio energinya tepat 100 dan t = log₂(100) ≈ 6,643856 langkah. Latihan: jika E_0 = 16E_c, berapa langkah hingga ambang? (Jawaban: 4 langkah.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 2D memakai pertumbuhan pada 2C dan menetapkan ambang yang diperlukan untuk 2E.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan t = 6,643856 sebagai jumlah generasi fisik bulat adalah keliru karena model diskret hanya memiliki generasi bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>E. Rumus Kedalaman Puncak X_max = X_0 ln(E_0 / E_c)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan estimasi kedalaman puncak kaskade dari kondisi energi partikel mencapai energi kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung X_max dari E_0, E_c, dan X_0 dengan rasio energi tak berdimensi serta membulatkan hasil dalam g/cm².</p>
  <h4>Poin bahasan</h4><p>Pada puncak Heitler, jumlah generasi memenuhi t = ln(E_0/E_c)/ln 2, sedangkan kedalaman generasi ke-t adalah X_max = tX_0 ln 2. Penggabungan kedua hubungan menghasilkan X_max = X_0 ln(E_0/E_c), dengan ln menyatakan logaritma natural dan rasio energi tidak berdimensi (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_max adalah kedalaman atmosfer pada maksimum jumlah partikel, satuan g/cm²; X_0 ≈ 37 g/cm²; E_0 dan E_c adalah energi dengan satuan yang sama; ln adalah logaritma natural.</p>
  <h4>Rumus &amp; prosedur</h4><p>X_max = X_0 ln(E_0/E_c). Langkah 1: untuk E_0 = 8,6 GeV dan E_c = 0,086 GeV, hitung rasio E_0/E_c = 100. Langkah 2: X_max = 37 ln(100) = 170,3912969 g/cm² ≈ 170,39 g/cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan E_0 = 8,6 GeV, E_c = 86 MeV = 0,086 GeV, dan X_0 = 37 g/cm², diperoleh X_max = 37 ln(100) = 170,3912969 g/cm², atau 170,39 g/cm². Latihan: hitung X_max jika E_0/E_c = 10. (Jawaban: 37 ln(10) = 85,1956485 g/cm², atau 85,20 g/cm².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 2E merangkum skala kedalaman 2B dan ambang energi 2D menjadi estimasi kedalaman puncak.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 tanpa faktor konversi ln(10) menghasilkan X_max yang salah karena rumus mensyaratkan logaritma natural.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Kaskade Hadronik: Model Heitler-Matthews</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada model Heitler-Matthews untuk produksi pion, pembagian energi, jumlah muon, kedalaman maksimum, dan variasi kedalaman interaksi dalam kaskade hadronik EAS.</p>
  <details>
  <summary><h3>A. Tumbukan inti primer dengan nitrogen/oksigen menghasilkan pion</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan tumbukan hadron primer dengan inti N atau O di atmosfer sebagai sumber pion dan hadron sekunder dalam EAS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi rata-rata per pion dalam model pembagian energi sama untuk multiplicity yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Inti primer yang berinteraksi dengan inti nitrogen atau oksigen menghasilkan partikel sekunder, termasuk pion, melalui interaksi kuat. Dalam pendekatan pembagian energi sama, energi rata-rata tiap pion diperoleh dengan membagi energi yang tersedia dengan multiplicity pion (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>E_0 adalah energi primer dalam joule (J) atau elektronvolt (eV); N_pi adalah multiplicity pion, tanpa satuan;  kurang dari E_pi lebih besar dari  adalah energi rata-rata per pion dalam J atau eV; 1 PeV = 10^15 eV.</p>
  <h4>Rumus &amp; prosedur</h4><p> kurang dari E_pi lebih besar dari  = E_0/N_pi. Langkah 1: ubah E_0 ke satuan yang sama dengan hasil yang diinginkan. Langkah 2: bagi E_0 dengan N_pi untuk memperoleh  kurang dari E_pi lebih besar dari .</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_0 = 1 PeV = 10^15 eV dan N_pi = 20,  kurang dari E_pi lebih besar dari  = 10^15/20 = 5 × 10^13 eV = 50 TeV. Latihan: tentukan  kurang dari E_pi lebih besar dari  jika E_0 = 2 PeV dan N_pi = 40 (Jawaban: 50 TeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas produksi pion dan pembagian energi rata-rata, bukan rincian penampang lintang nuklir atau simulasi transport partikel.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar untuk 3B, yang membedakan pembagian energi pion netral dan bermuatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap multiplicity pion tetap untuk semua energi primer adalah keliru karena multiplicity bergantung pada energi dan sifat interaksi.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian energi fraksi 1/3 ke pion netral (pi0) dan 2/3 ke pion bermuatan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan pendekatan Heitler-Matthews bahwa sepertiga energi hadronik dialihkan ke pi0 dan dua pertiga tetap pada pion bermuatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan energi pada kanal netral dan kanal bermuatan dari energi hadronik awal dengan fraksi model yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pion netral meluruh cepat menjadi foton dan menyalurkan energinya ke komponen elektromagnetik kaskade, sedangkan pion bermuatan melanjutkan komponen hadronik sebelum meluruh atau berinteraksi. Fraksi 1/3 dan 2/3 adalah penyederhanaan model, bukan pembagian pasti pada setiap tumbukan individual (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>E_h adalah energi hadronik sebelum pembagian dalam eV atau J; E_pi0 adalah energi kanal pion netral dalam eV atau J; E_pic adalah energi kanal pion bermuatan dalam eV atau J; pi0 berarti pion netral dan pi± berarti pion bermuatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_pi0 = E_h/3 dan E_pic = 2E_h/3. Langkah 1: kalikan E_h dengan 1/3 untuk memperoleh E_pi0. Langkah 2: kalikan E_h dengan 2/3 untuk memperoleh E_pic dan periksa bahwa E_pi0 + E_pic = E_h.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk E_h = 3 PeV, E_pi0 = 3/3 = 1 PeV dan E_pic = 2(3)/3 = 2 PeV; jumlahnya 3 PeV. Latihan: tentukan kedua kanal untuk E_h = 6 PeV (Jawaban: E_pi0 = 2 PeV dan E_pic = 4 PeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pembagian energi dalam model pion, bukan spektrum foton hasil peluruhan atau rincian elektromagnetik shower.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 3A dan menyediakan dasar bagi 3C untuk membahas muon dari kanal pion bermuatan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh energi pion netral masuk ke muon adalah salah karena pi0 terutama meluruh menjadi foton.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan pertumbuhan jumlah muon N_mu sebanding E_0^beta (beta ~ 0,9)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas hukum penskalaan jumlah muon terhadap energi primer dalam model Heitler-Matthews dengan eksponen sekitar 0,9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah muon relatif terhadap nilai acuan menggunakan rasio energi primer dan eksponen yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Dalam model, jumlah muon meningkat sebagai pangkat energi primer, N_mu ∝ E_0^beta, dengan beta sekitar 0,9 untuk parameterisasi yang lazim. Karena beta kurang dari satu, jumlah muon per satuan energi primer menurun saat energi primer meningkat (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N_mu adalah jumlah muon pada tingkat pengamatan, tanpa satuan; E_0 adalah energi primer dalam eV; E_ref adalah energi acuan dalam eV; N_ref adalah jumlah muon pada E_ref; beta adalah eksponen tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>N_mu = N_ref(E_0/E_ref)^beta. Langkah 1: hitung rasio E_0/E_ref. Langkah 2: pangkatkan rasio itu dengan beta lalu kalikan hasilnya dengan N_ref.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil N_ref = 1,00 × 10^5 pada E_ref = 1 PeV, E_0 = 10 PeV, dan beta = 0,9; maka N_mu = 1,00 × 10^5 × 10^0,9 = 7,943282347 × 10^5, atau 7,94 × 10^5 muon pada tiga angka penting. Latihan: hitung N_mu untuk E_0 = 100 PeV dengan acuan dan beta yang sama (Jawaban: 6,309573445 × 10^6, atau 6,31 × 10^6 muon pada tiga angka penting).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas hukum skala muon pada model, bukan koreksi detektor, efisiensi pencatatan, atau distribusi lateral muon.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 3B dan mendahului 3D, yang membandingkan kedalaman maksimum shower proton dan besi.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan beta sebagai faktor linear, bukan eksponen pada rasio energi, menghasilkan pertumbuhan N_mu yang salah.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan X_max antara proton primer dan inti besi (prinsip superposisi)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan prinsip superposisi untuk memperkirakan perbedaan kedalaman maksimum shower yang diprakarsai proton dan inti besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan X_max inti besi dari X_max proton pada energi yang sama dengan memakai A, energi per nukleon, dan laju elongasi yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan superposisi, inti dengan nomor massa A diperlakukan sebagai A nukleon yang masing-masing membawa energi sekitar E_0/A. Akibatnya, pada model elongasi sederhana, X_max inti lebih kecil daripada X_max proton pada energi total yang sama (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_max adalah kedalaman atmosfer saat jumlah partikel shower maksimum, dinyatakan dalam g cm^-2; E_0 adalah energi total primer dalam eV; A adalah nomor massa tanpa satuan; D adalah laju elongasi dalam g cm^-2 per dekade energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>X_max^A(E_0) ≈ X_max^p(E_0/A) = X_max^p(E_0) − D log10(A). Langkah 1: hitung log10(A) dan kalikan dengan D. Langkah 2: kurangi hasilnya dari X_max proton pada E_0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk inti besi A = 56, X_max^p(10^18 eV) = 800 g cm^-2, dan D = 60 g cm^-2 per dekade, selisihnya 60 log10(56) = 104,8913 g cm^-2; jadi X_max^Fe ≈ 695,1087 g cm^-2. Latihan: gunakan A = 56 dan D yang sama jika X_max^p = 780 g cm^-2 (Jawaban: X_max^Fe ≈ 675,1087 g cm^-2).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perbandingan pada pendekatan superposisi dan laju elongasi konstan, bukan prediksi komposisi dari data observasi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 3C dan mendahului 3E, yang membahas variasi X_max akibat panjang interaksi hadronik.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan proton dan besi pada energi per nukleon yang sama, alih-alih energi total yang sama, tidak menerapkan perbandingan superposisi yang dimaksud.</p>
  </details>
  <details>
  <summary><h3>E. Peran panjang interaksi hadronik lambda_I terhadap variasi X_max</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa kedalaman interaksi pertama yang terdistribusi eksponensial menimbulkan variasi pada kedalaman maksimum shower.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang interaksi pertama berlangsung setelah kedalaman tertentu dan simpangan baku kedalaman interaksi dari lambda_I.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan atmosfer dengan panjang interaksi konstan terhadap kedalaman slant, kedalaman interaksi pertama mengikuti distribusi eksponensial dengan nilai rata-rata lambda_I. Fluktuasi kedalaman awal ini menyumbang variasi X_max, tetapi bukan satu-satunya sumber variasinya (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_1 adalah kedalaman slant interaksi pertama dalam g cm^-2; lambda_I adalah panjang interaksi hadronik dalam satuan kedalaman g cm^-2; P(X_1  lebih besar dari  x) adalah peluang tak berdimensi; 1 g cm^-2 = 10 kg m^-2.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(X_1  lebih besar dari  x) = exp(−x/lambda_I), dengan nilai rata-rata dan simpangan baku distribusi eksponensial masing-masing lambda_I. Langkah 1: samakan satuan x dan lambda_I. Langkah 2: hitung x/lambda_I, lalu evaluasi eksponensial negatifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lambda_I = 70 g cm^-2 dan x = 100 g cm^-2, maka P(X_1  lebih besar dari  100) = exp(−100/70) = exp(−10/7) = 0,2396510364, atau 23,9651%; simpangan baku X_1 = 70 g cm^-2 = 700 kg m^-2. Latihan: hitung peluang X_1  lebih besar dari  70 g cm^-2 untuk lambda_I yang sama (Jawaban: exp(−1) = 0,3678794412, atau 36,7879%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi variasi pada distribusi kedalaman interaksi pertama, bukan fluktuasi multiplicity, energi pion, atau rekonstruksi X_max oleh detektor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 3D dan menutup urutan pembahasan dari produksi pion hingga variasi kedalaman shower.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lambda_I dengan simpangan baku X_max secara langsung adalah keliru karena lambda_I adalah skala fluktuasi X_1, bukan keseluruhan variasi X_max.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Profil Longitudinal dan Fungsi Gaisser-Hillas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kedalaman atmosfer miring, perubahan jumlah partikel sepanjang shower, pemodelan Gaisser-Hillas, penaksiran energi kalorimetrik, dan koreksi energi tak terlihat tanpa membahas rekonstruksi geometri detektor secara rinci.</p>
  <details>
  <summary><h3>A. Kedalaman atmosfer miring X</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa kedalaman atmosfer miring menyatakan massa udara yang dilalui shower per satuan luas sepanjang lintasan partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung X dari profil densitas dan panjang lintasan serta mengonversi hasilnya ke g/cm² dengan benar.</p>
  <h4>Poin bahasan</h4><p>Untuk lintasan dengan koordinat panjang s dan densitas lokal udara ρ(s), kedalaman miring adalah integral massa kolom, bukan jarak geometris semata. Nilainya bergantung pada lintasan shower dan dapat berbeda dari kedalaman vertikal pada titik yang sama. (Gaisser et al., 2016, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah kedalaman atmosfer miring dalam g/cm²; ρ adalah densitas massa dalam kg/m³; s adalah panjang lintasan dalam m; 1 kg/m² = 0,1 g/cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>X = ∫ρ(s) ds. Langkah 1: untuk densitas konstan, hitung kolom massa ρL dalam kg/m². Langkah 2: kalikan hasil dengan 0,1 untuk mengubahnya menjadi g/cm².</p>
  <h4>Contoh &amp; latihan</h4><p>Lintasan 10 km melalui udara berdensitas konstan 1,20 kg/m³ memberi X = 1,20 × 10.000 = 12.000 kg/m² = 1.200 g/cm². Latihan: berapa X untuk lintasan 5 km pada densitas 0,80 kg/m³? (Jawaban: 400 g/cm².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas definisi dan perhitungan kolom massa atmosfer, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 4B, yang meninjau perubahan jumlah partikel sebagai fungsi X.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan X dengan panjang lintasan tanpa mengalikan panjang tersebut dengan densitas udara.</p>
  </details>
  <details>
  <summary><h3>B. Kurva pertumbuhan dan peluruhan jumlah partikel N(X)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas perubahan jumlah partikel shower terhadap kedalaman atmosfer, termasuk kenaikan sebelum maksimum dan penurunan sesudahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan perubahan rata-rata N per satuan kedalaman dari dua pengukuran dan mengidentifikasi fase pertumbuhan atau peluruhan.</p>
  <h4>Poin bahasan</h4><p>Pada fase pertumbuhan, produksi partikel melalui interaksi berantai lebih besar daripada kehilangan akibat proses seperti ionisasi dan peluruhan. Setelah maksimum shower, kehilangan bersih mendominasi sehingga N(X) menurun terhadap X. (Gaisser et al., 2016, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>N(X) adalah jumlah partikel shower pada kedalaman X, berupa hitungan partikel; X dinyatakan dalam g/cm²; ΔN/ΔX adalah perubahan jumlah partikel per g/cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔN/ΔX = [N(X₂) − N(X₁)]/(X₂ − X₁). Langkah 1: kurangkan jumlah partikel pada kedalaman awal dari jumlah pada kedalaman akhir. Langkah 2: bagi selisih itu dengan selisih kedalaman untuk memperoleh laju perubahan rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika N berubah dari 2,0 × 10⁶ pada 500 g/cm² menjadi 3,0 × 10⁶ pada 600 g/cm², maka ΔN/ΔX = 1,0 × 10⁶/100 = 1,0 × 10⁴ partikel per g/cm², sehingga shower sedang tumbuh pada interval itu. Latihan: jika N turun dari 3,0 × 10⁶ menjadi 2,5 × 10⁶ dalam interval 50 g/cm², hitung ΔN/ΔX. (Jawaban: −1,0 × 10⁴ partikel per g/cm².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas bentuk dan perubahan N(X), bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 4A menyediakan definisi X yang digunakan di sini, sedangkan 4C memparametrisasikan kurva N(X).</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap jumlah partikel terus meningkat setelah maksimum shower.</p>
  </details>
  <details>
  <summary><h3>C. Parametrisasi Gaisser-Hillas: N_max, X_max, X_0, dan λ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan fungsi Gaisser-Hillas dan arti parameter yang mengatur amplitudo, posisi maksimum, serta bentuk kurva longitudinal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memasukkan parameter Gaisser-Hillas ke persamaan dan menghitung N pada kedalaman tertentu dengan satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Fungsi Gaisser-Hillas menghubungkan jumlah partikel shower dengan kedalaman atmosfer melalui bentuk yang memuat maksimum dan skala perkembangan longitudinal. Parameter X₀ dan λ mengatur bentuk kurva, sehingga nilainya harus ditafsirkan bersama N_max dan X_max. (Gaisser et al., 2016, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>N_max adalah jumlah partikel maksimum; X_max adalah kedalaman saat maksimum; X₀ adalah parameter kedalaman awal; λ adalah parameter skala kedalaman; X, X_max, X₀, dan λ dinyatakan dalam g/cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>N(X) = N_max [(X − X₀)/(X_max − X₀)]^((X_max − X₀)/λ) exp[(X_max − X)/λ], untuk X  lebih besar dari  X₀. Langkah 1: hitung rasio (X − X₀)/(X_max − X₀) dan pangkatnya. Langkah 2: kalikan N_max dengan rasio berpangkat dan faktor eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil N_max = 1,00 × 10⁸, X_max = 700 g/cm², X₀ = 0 g/cm², λ = 70 g/cm², dan X = 770 g/cm². Maka N = 1,00 × 10⁸ × (1,1)¹⁰ × e⁻¹ = 9,54 × 10⁷ partikel setelah pembulatan tiga angka penting. Latihan: untuk parameter yang sama, berapa N tepat di X_max? (Jawaban: 1,00 × 10⁸ partikel.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas fungsi dan interpretasi parameter Gaisser-Hillas, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 4B memperkenalkan kurva N(X), sedangkan 4D menggunakan profil longitudinal untuk menghitung energi kalorimetrik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menukar X₀ dengan X_max, padahal X_max adalah lokasi maksimum dan X₀ merupakan parameter kedalaman awal.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi profil longitudinal untuk memperoleh energi kalorimetrik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pengubahan profil jumlah partikel terhadap kedalaman menjadi estimasi energi yang didepositkan secara kalorimetrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi kalorimetrik dari integral profil N(X) dengan koefisien deposisi energi yang dinyatakan secara eksplisit.</p>
  <h4>Poin bahasan</h4><p>Energi kalorimetrik diperoleh dengan mengintegrasikan deposisi energi sepanjang kedalaman shower, yang dapat dinyatakan sebagai integral N(X) dikalikan energi deposisi rata-rata per partikel per satuan kedalaman. Penggunaan profil diskret atau pendekatan geometris harus dinyatakan sebagai pendekatan, bukan disamakan dengan integral profil terukur. (Gaisser et al., 2016, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>E_cal adalah energi kalorimetrik dalam eV atau J; α adalah koefisien deposisi dalam MeV per (partikel·g/cm²); N(X) adalah jumlah partikel; dX dinyatakan dalam g/cm².</p>
  <h4>Rumus &amp; prosedur</h4><p>E_cal = α∫N(X)dX. Langkah 1: hitung luas di bawah kurva N(X), misalnya dengan luas segitiga jika profil disederhanakan menjadi segitiga. Langkah 2: kalikan luas tersebut dengan α dan konversikan MeV ke eV bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk profil segitiga dengan alas 600 g/cm² dan tinggi 1,0 × 10⁸ partikel, luasnya ½ × 600 × 1,0 × 10⁸ = 3,0 × 10¹⁰ partikel·g/cm². Dengan α = 2,2 MeV per (partikel·g/cm²), E_cal = 6,6 × 10¹⁰ MeV = 6,6 × 10¹⁶ eV = 0,0105732 J. Latihan: jika luas profil 2,0 × 10¹⁰ partikel·g/cm² dengan α yang sama, hitung E_cal dalam eV. (Jawaban: 4,4 × 10¹⁶ eV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas integrasi deposisi energi dari profil longitudinal, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 4C menyediakan model N(X), sedangkan 4E membahas energi yang tidak tercakup dalam estimasi kalorimetrik.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengalikan N(X) dengan α tanpa mengintegrasikannya terhadap kedalaman X.</p>
  </details>
  <details>
  <summary><h3>E. Koreksi energi tak terlihat (invisible energy) dari neutrino dan muon</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan koreksi dari energi kalorimetrik ke energi total shower untuk memperhitungkan energi yang dibawa komponen yang tidak terukur sepenuhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi total dari energi kalorimetrik dan fraksi energi tak terlihat yang didefinisikan terhadap energi total.</p>
  <h4>Poin bahasan</h4><p>Neutrino dan sebagian muon dapat membawa energi keluar dari komponen shower yang terukur secara kalorimetrik, sehingga energi kalorimetrik umumnya lebih rendah daripada energi total. Jika f_inv didefinisikan sebagai fraksi energi total yang tak terlihat, koreksi harus memakai pembagian dengan 1 − f_inv. (Gaisser et al., 2016, Ch. 9)</p>
  <h4>Definisi &amp; notasi</h4><p>E_cal adalah energi kalorimetrik; E_inv adalah energi tak terlihat; E_total adalah energi total; f_inv = E_inv/E_total adalah fraksi tak terlihat tanpa satuan; semua energi dapat dinyatakan dalam eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_cal = (1 − f_inv)E_total, sehingga E_total = E_cal/(1 − f_inv). Langkah 1: hitung fraksi terlihat 1 − f_inv. Langkah 2: bagi E_cal dengan fraksi terlihat untuk memperoleh E_total.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_cal = 1,00 × 10¹⁸ eV dan f_inv = 0,10, maka E_total = 1,00 × 10¹⁸/0,90 = 1,111… × 10¹⁸ eV, atau 1,11 × 10¹⁸ eV pada tiga angka penting. Latihan: hitung E_total untuk E_cal = 9,0 × 10¹⁷ eV dan f_inv = 0,10. (Jawaban: 1,0 × 10¹⁸ eV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi koreksi pada fraksi energi tak terlihat akibat komponen shower seperti neutrino dan muon, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 4D menghasilkan E_cal yang dikoreksi pada subbab ini, yang menutup rangkaian subbab Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menghitung E_total = E_cal(1 + f_inv) meskipun f_inv telah didefinisikan sebagai fraksi dari energi total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Distribusi Lateral (LDF) dan Fungsi NKG</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk lateral shower udara dan estimasi kerapatan elektromagnetik serta sinyal pada jarak tertentu, tanpa mengembangkan kalibrasi energi universal yang bergantung pada eksperimen.</p>
  <details>
  <summary><h3>A. Penyebaran partikel menjauhi sumbu inti akibat hamburan Coulomb</h3></summary>
  <p><strong>Catatan:</strong> Uraian dibatasi pada penyebaran lateral elektron dan positron akibat hamburan Coulomb berulang di atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut hamburan RMS pendekatan untuk elektron berenergi tertentu yang melintasi ketebalan atmosfer tertentu.</p>
  <h4>Poin bahasan</h4><p>Hamburan Coulomb oleh inti dan elektron udara mengubah arah gerak elektron shower sehingga sebagian partikel menjauhi sumbu inti. Dalam pendekatan hamburan ganda, sudut RMS bergantung pada momentum, kecepatan, dan ketebalan lintasan relatif terhadap panjang radiasi. (Gaisser et al., 2016, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>θ₀ adalah sudut hamburan proyeksi RMS dalam radian; p adalah momentum dalam MeV/c; β=v/c; x adalah ketebalan lintasan dalam g cm⁻²; X₀ adalah panjang radiasi bahan dalam g cm⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan Highland: θ₀ ≈ (13,6 MeV/(βpc))√(x/X₀)[1+0,038 ln(x/X₀)]. Langkah 1: hitung β, x/X₀, dan faktor koreksi logaritmik; langkah 2: masukkan nilai tersebut untuk memperoleh θ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Elektron berenergi 100 MeV melintasi udara dengan x/X₀=0,10; dengan mengabaikan massa elektron pada β dan memakai pc≈100 MeV, θ₀≈0,136√0,10[1+0,038 ln(0,10)]=0,0365 rad=2,09°. Latihan: untuk pc=200 MeV dan x/X₀=0,10, hitung θ₀ dengan pendekatan yang sama (Jawaban: 0,0183 rad atau 1,05°).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar fisik bagi skala lateral 5B dan pemodelan distribusi pada 5C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menggunakan ketebalan lintasan x dalam meter langsung sebagai pengganti x/X₀ tanpa mengubahnya ke satuan massa per luas.</p>
  </details>
  <details>
  <summary><h3>B. Jari-jari Molière atmosfer r_M</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan skala lateral karakteristik shower elektromagnetik dan ketergantungannya pada kondisi atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan nilai r_M yang diberikan untuk mengubah jarak lateral menjadi jarak ternormalisasi r/r_M.</p>
  <h4>Poin bahasan</h4><p>Jari-jari Molière, r_M, merupakan skala yang mencakup sebagian besar penyebaran lateral shower elektromagnetik akibat hamburan dan kehilangan energi. Nilainya sekitar 80 m dekat permukaan laut, tetapi berubah mengikuti kerapatan dan kondisi atmosfer sehingga angka itu bukan konstanta universal. (Gaisser et al., 2016, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>r_M adalah jari-jari Molière dalam meter; r adalah jarak tegak lurus dari sumbu inti dalam meter; r/r_M tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk atmosfer setempat, gunakan r_M ≈ X₀ E_s/E_c dengan X₀ dalam g cm⁻², E_s≈21 MeV, E_c dalam MeV, dan kerapatan massa udara dalam g cm⁻³ sehingga hasil panjang dinyatakan dalam cm; sebagai nilai acuan permukaan laut gunakan r_M≈80 m. Langkah 1: tetapkan nilai r_M yang sesuai dengan kondisi lokasi; langkah 2: hitung r/r_M untuk menyatakan jarak dalam skala Molière.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada permukaan laut, ambil r_M=80 m dan r=160 m; jarak ternormalisasi adalah r/r_M=160/80=2. Latihan: untuk r=40 m dengan r_M yang sama, tentukan r/r_M (Jawaban: 0,5).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti dasar hamburan pada 5A dan menyediakan skala panjang untuk fungsi NKG pada 5C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menerapkan r_M=80 m pada semua ketinggian tanpa menyebut bahwa nilai tersebut hanya acuan sekitar permukaan laut.</p>
  </details>
  <details>
  <summary><h3>C. Fungsi Nishimura-Kamata-Greisen (NKG) dan parameter umur shower s</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi model NKG pada profil lateral komponen elektromagnetik shower dan makna parameter umurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerapatan elektron dari fungsi NKG untuk nilai N_e, s, r, dan r_M yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Fungsi NKG memodelkan kerapatan lateral elektron shower dengan normalisasi jumlah elektron N_e, skala r_M, dan parameter umur shower s. Bentuk standar mengandung fungsi gamma dan menerangkan perubahan profil ketika shower berkembang, tetapi bukan model langsung bagi kerapatan muon. (Gaisser et al., 2016, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>ρ_e(r) adalah kerapatan elektron dalam m⁻²; N_e adalah jumlah elektron shower tanpa satuan; s adalah parameter umur tanpa satuan; r dan r_M dinyatakan dalam meter; Γ adalah fungsi gamma.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ_e(r)=N_e/(2πr_M²)·C(s)·(r/r_M)^(s−2)·(1+r/r_M)^(s−4,5), dengan C(s)=Γ(4,5−s)/[Γ(s)Γ(4,5−2s)]. Langkah 1: hitung C(s) dan r/r_M; langkah 2: substitusikan semua nilai untuk memperoleh ρ_e(r).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_e=1.000.000, s=1,5, r=r_M=80 m, C=8/π dan ρ_e=1.000.000/(2π²·80²)=7,916 m⁻². Latihan: untuk N_e=500.000 dengan s dan r/r_M yang sama serta r_M=80 m, hitung kerapatan (Jawaban: 3,958 m⁻²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan skala 5B dan menjadi acuan untuk memisahkan komponen elektromagnetik dari muon pada 5D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memakai faktor normalisasi C(s) yang keliru atau menerapkan profil NKG elektron langsung pada muon.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan kerapatan sinyal elektron/foton vs muon pada jarak jauh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemisahan komponen elektromagnetik dan muon dalam interpretasi sinyal detektor permukaan pada jarak lateral besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fraksi sinyal muon dari sinyal total jika kontribusi elektromagnetik dan muon telah dipisahkan secara eksperimen.</p>
  <h4>Poin bahasan</h4><p>Pada jarak lateral besar, kontribusi muon dapat menjadi relatif penting karena komponen elektromagnetik lebih banyak teredam atau diserap selama propagasi shower. Detektor permukaan membedakan komponen melalui respons dan teknik analisis yang telah dikalibrasi, sehingga sinyal total tidak boleh langsung dianggap sebagai kerapatan elektron NKG. (Gaisser et al., 2016, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>S_tot adalah sinyal total; S_em adalah sinyal elektromagnetik dari elektron, positron, dan foton; S_μ adalah sinyal muon; f_μ adalah fraksi muon; semua S dinyatakan dalam satuan kalibrasi detektor, misalnya VEM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika respons telah dinyatakan dalam satuan yang sama, S_tot=S_em+S_μ dan f_μ=S_μ/S_tot. Langkah 1: tentukan S_em dan S_μ dengan respons atau analisis terkalibrasi; langkah 2: jumlahkan keduanya dan hitung f_μ dari rasio tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada satu detektor S_em=30 VEM dan S_μ=20 VEM, maka S_tot=50 VEM dan f_μ=20/50=0,40 atau 40%. Latihan: jika S_em=45 VEM dan S_μ=15 VEM, tentukan f_μ (Jawaban: 15/60=0,25 atau 25%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membedakan komponen setelah profil 5C dan menyiapkan interpretasi sinyal lateral untuk S(1000) pada 5E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menjumlahkan kerapatan partikel dan sinyal VEM seolah-olah keduanya besaran dengan satuan yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan parameter energi lokal S(1000) pada jarak 1.000 m</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi S(1000) sebagai ukuran sinyal shower pada jarak lateral acuan 1.000 m yang diperoleh dari distribusi lateral hasil rekonstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung S(1000) dengan mengekstrapolasi sinyal pada jarak lain menggunakan model pangkat yang parameternya telah ditetapkan.</p>
  <h4>Poin bahasan</h4><p>S(1000) adalah sinyal rekonstruksi pada jarak 1.000 m dari sumbu shower, bukan pengukuran yang selalu berasal dari satu detektor tepat pada jarak itu. Nilainya dapat dipakai sebagai estimator energi setelah hubungan dengan energi dikalibrasi untuk konfigurasi eksperimen tertentu. (Gaisser et al., 2016, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>S(1000) adalah sinyal pada r=1.000 m dalam satuan kalibrasi detektor, misalnya VEM; S(r) adalah sinyal pada jarak r; β adalah indeks kemiringan profil tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model lokal S(r)=S(1000)(r/1.000 m)^(−β), diperoleh S(1000)=S(r)(r/1.000 m)^β. Langkah 1: tetapkan β dari fit distribusi lateral yang sesuai; langkah 2: masukkan S(r) dan r untuk menghitung S(1000).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika S(800 m)=10 VEM dan β=3, maka S(1000)=10(800/1.000)^3=10·0,512=5,12 VEM. Latihan: jika S(800 m)=20 VEM dengan β=3, tentukan S(1000) (Jawaban: 10,24 VEM).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan pemisahan komponen 5D dan menutup rangkaian distribusi lateral yang dimulai pada 5A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menyamakan S(1000) dengan energi primer tanpa menerapkan kalibrasi khusus eksperimen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Fisika Radiasi Cherenkov dalam Air dan Es</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada syarat, geometri, spektrum, dan perkiraan hasil cahaya Cherenkov dalam air atau es serta kegunaan tangki air untuk deteksi muon, tanpa menguraikan rekonstruksi shower secara menyeluruh.</p>
  <details>
  <summary><h3>A. Syarat kecepatan partikel v lebih besar dari c/n medium air</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada ambang kinematis agar partikel bermuatan menghasilkan radiasi Cherenkov di air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kecepatan ambang dan energi kinetik ambang partikel bermassa tertentu dari indeks bias air.</p>
  <h4>Poin bahasan</h4><p>Radiasi Cherenkov terjadi apabila komponen kecepatan partikel bermuatan dalam medium memenuhi v  lebih besar dari  c/n, dengan c sebagai laju cahaya di vakum dan n sebagai indeks bias medium. Untuk air dengan n = 1,33, ambang beta = v/c sekitar 0,752, sehingga partikel di bawah ambang tidak menghasilkan radiasi Cherenkov dalam model medium seragam (Knoll, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah laju partikel dalam m s⁻¹, c = 2,997 924 58 × 10⁸ m s⁻¹, n adalah indeks bias tanpa satuan, beta = v/c, dan gamma = 1/sqrt(1 - beta²).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat ambang: beta  lebih besar dari  1/n; beta_ambang = 1/n. Langkah 1: hitung beta_ambang dari n. Langkah 2: bila energi ambang diperlukan, hitung K_ambang = (gamma_ambang - 1)mc² dengan gamma_ambang = 1/sqrt(1 - beta_ambang²).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk muon dalam air dengan n = 1,33, beta_ambang = 1/1,33 = 0,75188 dan gamma_ambang = 1,5168; memakai energi diam muon 105,658 MeV, K_ambang = (1,5168 - 1) × 105,658 = 54,6 MeV. Latihan: hitung K_ambang elektron dengan energi diam 0,511 MeV pada indeks bias yang sama (Jawaban: 0,264 MeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas ambang kinematis dalam medium dengan indeks bias yang ditetapkan dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 6A menetapkan ambang yang menjadi prasyarat geometri sudut pada 6B dan perhitungan foton pada 6C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan v  lebih besar dari  c sebagai syarat adalah keliru karena ambang dalam medium ialah v  lebih besar dari  c/n, sedangkan partikel tetap tidak melampaui c di vakum.</p>
  </details>
  <details>
  <summary><h3>B. Sudut kerucut Cherenkov theta_C ≈ 41 derajat di dalam air</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hubungan antara kecepatan partikel, indeks bias, dan sudut pancaran Cherenkov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan sudut Cherenkov dalam derajat untuk nilai beta dan indeks bias yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Sudut Cherenkov terhadap arah gerak partikel memenuhi cos(theta_C) = 1/(n beta), dengan syarat n beta  lebih besar dari  1. Untuk partikel ultrarelativistik dalam air berindeks bias 1,33, sudutnya sekitar 41,3 derajat, bukan sudut tetap untuk semua kecepatan (Knoll, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>theta_C adalah sudut kerucut terhadap arah gerak dalam derajat atau radian, beta = v/c tanpa satuan, dan n adalah indeks bias tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>cos(theta_C) = 1/(n beta), sehingga theta_C = arccos[1/(n beta)]. Langkah 1: pastikan n beta  lebih besar dari  1. Langkah 2: masukkan n dan beta, lalu hitung arccos dan nyatakan hasil dalam derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk partikel dengan beta = 1 sebagai pendekatan ultrarelativistik dalam air n = 1,33, theta_C = arccos(1/1,33) = 41,26 derajat, atau 41,3 derajat setelah pembulatan. Latihan: hitung sudut untuk beta = 0,90 (Jawaban: 33,3 derajat).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas sudut pancaran pada medium homogen dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 6B menggunakan ambang pada 6A dan menjadi landasan arah pancaran bagi pembahasan spektrum di 6C.</p>
  <h4>Kesalahan umum</h4><p>Memakai theta_C = arccos(1/n) untuk partikel dengan beta jauh di bawah satu mengabaikan faktor beta dan menghasilkan sudut yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Spektrum panjang gelombang biru-UV mengikuti rumus Frank-Tamm</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada distribusi spektral foton Cherenkov dan ketergantungannya pada panjang gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengintegralkan rumus Frank-Tamm pada rentang panjang gelombang tertentu untuk memperoleh jumlah foton per lintasan.</p>
  <h4>Poin bahasan</h4><p>Dalam medium nondispersif, hasil Frank-Tamm per satuan panjang dan panjang gelombang sebanding dengan 1/lambda² serta faktor (1 - 1/(beta²n²)). Karena itu, jumlah foton pada rentang panjang gelombang biru hingga UV perlu dihitung dengan batas panjang gelombang yang dinyatakan secara eksplisit, bukan dengan menganggap emisi seragam terhadap lambda (Knoll, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>d²N/(dx dλ) adalah jumlah foton per panjang lintasan per panjang gelombang, x dan λ diukur dalam m, z adalah muatan partikel dalam satuan muatan elementer, alpha ≈ 1/137, dan n serta beta tidak bersatuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Frank-Tamm: d²N/(dx dλ) = 2παz²/λ² × [1 - 1/(beta²n²)]. Untuk n dan beta konstan, N/L = 2παz²[1 - 1/(beta²n²)](1/λ1 - 1/λ2). Langkah 1: ubah kedua batas λ ke meter dan pastikan beta n  lebih besar dari  1. Langkah 2: masukkan batas dalam rumus terintegralkan untuk memperoleh foton per meter lintasan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk partikel bermuatan elementer dengan z = 1 dan beta = 1 dalam air n = 1,33, pada 300-600 nm diperoleh N/L = 2π/137 × [1 - 1/(1,33²)] × [1/(300 × 10⁻⁹) - 1/(600 × 10⁻⁹)] = 3,32 × 10⁴ foton m⁻¹, atau 332 foton cm⁻¹. Latihan: hitung hasil untuk lintasan 2 cm pada kondisi sama (Jawaban: 664 foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menghitung spektrum ideal pada rentang yang ditentukan dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 6C menerapkan ambang 6A dan geometri 6B, lalu menyediakan dasar kuantitatif bagi estimasi jumlah foton pada 6E.</p>
  <h4>Kesalahan umum</h4><p>Mengintegralkan 1/lambda² sebagai ln(lambda) adalah keliru karena integral yang benar menghasilkan selisih kebalikan batas panjang gelombang.</p>
  </details>
  <details>
  <summary><h3>D. Kelebihan tangki air dibanding sintilator tipis untuk memisahkan muon</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbedaan cara tangki air dan sintilator tipis menghasilkan serta mengukur sinyal partikel bermuatan, khususnya muon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dua alasan fisik tangki air berguna untuk mengenali lintasan muon dan menyatakan batas inferensi dari sinyalnya.</p>
  <h4>Poin bahasan</h4><p>Tangki air Cherenkov menyediakan volume target yang besar sehingga muon yang melintasinya di atas ambang dapat menghasilkan cahaya sepanjang lintasan, sedangkan sintilator tipis umumnya menghasilkan sinyal melalui deposisi energi pada lapisan tipis. Sinyal tangki air tidak dengan sendirinya mengidentifikasi muon secara unik; pemisahan memerlukan pola atau amplitudo sinyal serta konteks detektor, bukan anggapan bahwa hanya muon menghasilkan cahaya (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Muon adalah lepton bermuatan dengan massa diam sekitar 105,658 MeV/c²; sintilator adalah bahan yang memancarkan cahaya akibat deposisi energi; tangki air Cherenkov mengukur cahaya Cherenkov yang diterima sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panjang jejak aktif dalam tangki adalah L, dan perkiraan foton pada rentang λ1-λ2 ialah N = L × 2παz²[1 - 1/(beta²n²)](1/λ1 - 1/λ2). Langkah 1: periksa beta n  lebih besar dari  1 serta tentukan panjang lintasan L. Langkah 2: hitung N dan bedakan jumlah foton yang dipancarkan dari jumlah fotoelektron yang terukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk muon bermuatan elementer dengan beta ≈ 1 yang melintasi 1,0 m air n = 1,33, pada rentang 300-600 nm perkiraan emisi ideal adalah 1,0 × 3,32 × 10⁴ = 3,32 × 10⁴ foton; ini jumlah pancaran, bukan jumlah fotoelektron sensor. Latihan: berapa perkiraan emisi pada lintasan 0,50 m dengan kondisi sama (Jawaban: 1,66 × 10⁴ foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan prinsip sinyal dan kegunaan deteksi muon tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 6D menggunakan ambang 6A dan hasil foton 6C untuk membandingkan tangki air dengan sintilator tipis, sebelum estimasi rinci pada 6E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa setiap sinyal Cherenkov dalam tangki pasti berasal dari muon adalah keliru karena partikel bermuatan lain di atas ambang juga dapat memancarkan cahaya.</p>
  </details>
  <details>
  <summary><h3>E. Estimasi jumlah foton Cherenkov per sentimeter lintasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengubahan rumus Frank-Tamm menjadi perkiraan foton per sentimeter untuk rentang optik yang dinyatakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dan membulatkan jumlah foton yang dipancarkan per sentimeter dengan menyebut asumsi indeks bias, beta, dan rentang panjang gelombang.</p>
  <h4>Poin bahasan</h4><p>Untuk partikel bermuatan elementer ultrarelativistik dalam air, integrasi Frank-Tamm pada 300-600 nm memberi sekitar 332 foton per sentimeter dalam kondisi ideal. Nilai ini adalah foton yang dipancarkan, sedangkan penyerapan, geometri pengumpulan, efisiensi kuantum, dan respons sensor menentukan jumlah yang akhirnya terdeteksi (Knoll, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>N/L adalah hasil foton per panjang lintasan, dinyatakan dalam m⁻¹ atau cm⁻¹; λ1 dan λ2 adalah batas rentang panjang gelombang dalam meter; beta = v/c dan n adalah indeks bias.</p>
  <h4>Rumus &amp; prosedur</h4><p>N/L = 2παz²[1 - 1/(beta²n²)](1/λ1 - 1/λ2). Langkah 1: masukkan z, beta, n, serta λ1 dan λ2 dalam meter. Langkah 2: hitung N/L dalam m⁻¹ lalu bagi 100 untuk memperoleh cm⁻¹.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan z = 1, beta = 1, n = 1,33, λ1 = 300 nm dan λ2 = 600 nm, rumus memberi N/L = 3,32 × 10⁴ m⁻¹; dibagi 100, hasilnya 332 foton cm⁻¹. Latihan: untuk lintasan 5,0 cm pada kondisi sama, hitung jumlah foton ideal (Jawaban: 1,66 × 10³ foton).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya mengestimasi foton terintegrasi pada rentang 300-600 nm dalam pendekatan ideal dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 6E menerapkan integral spektrum pada 6C dan memperjelas jumlah emisi yang mendasari perbandingan detektor pada 6D.</p>
  <h4>Kesalahan umum</h4><p>Menyebut 332 foton cm⁻¹ sebagai jumlah yang pasti terdeteksi sensor adalah keliru karena angka itu mengabaikan penyerapan dan efisiensi pengumpulan serta deteksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Detektor Permukaan (Surface Detector / SD) Array</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas geometri susunan dan prinsip kerja detektor permukaan untuk mengukur partikel sekunder shower udara, tanpa menguraikan rekonstruksi lengkap energi primer.</p>
  <details>
  <summary><h3>A. Konfigurasi kisi segitiga dan persegi stasiun detektor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan luas cakupan per stasiun pada kisi segitiga dan kisi persegi untuk jarak antartetangga 0,75-1,5 km.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kerapatan stasiun per kilometer persegi dari jarak kisi dan membedakan hasil kedua geometri.</p>
  <h4>Poin bahasan</h4><p>Untuk jarak tetangga terdekat d, luas sel kisi persegi adalah d², sedangkan luas sel kisi segitiga adalah (√3/2)d². Dengan demikian, kerapatan nominal stasiun masing-masing adalah 1/d² dan 2/(√3d²), sebelum koreksi batas array. (Gaisser et al., 2016, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>d adalah jarak antartetangga terdekat dalam kilometer (km); A adalah luas sel per stasiun dalam km²; ρ adalah kerapatan nominal stasiun dalam km⁻²; kisi segitiga memiliki sel heksagonal yang setara luasnya dengan jajaran genjang √3d²/2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kisi persegi: A=d² dan ρ=1/A; kisi segitiga: A=√3d²/2 dan ρ=1/A. Langkah 1: tetapkan d=1,00 km. Langkah 2: hitung A persegi=1,00 km² dan A segitiga=0,866025 km², sehingga ρ masing-masing 1,00 km⁻² dan 1,15470 km⁻².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d=1,00 km, kisi segitiga memberi ρ=2/(√3×1,00²)=1,15470 km⁻², sedangkan kisi persegi memberi ρ=1,00000 km⁻²; kisi segitiga memiliki kerapatan nominal lebih tinggi. Latihan: hitung kerapatan kisi persegi untuk d=0,75 km (Jawaban: 1/0,75²=1,77778 km⁻²).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada geometri dan kerapatan nominal array, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka Bab 7 pada 7A dan menjadi dasar spasial bagi anatomi stasiun yang dibahas pada 7B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai luas sel persegi d² untuk kisi segitiga, sehingga kerapatan stasiun segitiga terhitung terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi stasiun Water-Cherenkov Detector Pierre Auger</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan tangki WCD Auger, air, lapisan pemantul difus, dan susunan sensor optiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi komponen utama WCD dan menghitung volume geometris air dari luas alas dan kedalaman tangki.</p>
  <h4>Poin bahasan</h4><p>Stasiun WCD Auger berupa tangki silindris dengan luas alas sekitar 10 m² dan kedalaman air sekitar 1,2 m, dengan permukaan dalam berlapis bahan reflektif difus. Tiga PMT mengumpulkan cahaya Cherenkov yang dihasilkan partikel bermuatan saat melintasi air, sehingga sinyal dapat dicatat dari beberapa kanal sensor. (Knoll, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>WCD adalah water-Cherenkov detector; S adalah luas alas dalam m²; h adalah kedalaman air dalam m; V adalah volume air dalam m³; PMT adalah photomultiplier tube atau tabung fotomultiplier.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan tangki beralas tetap, V=Sh. Langkah 1: masukkan S=10 m² dan h=1,2 m. Langkah 2: kalikan, sehingga V=10×1,2=12 m³.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki dengan S=10 m² dan h=1,2 m menampung volume geometris V=12 m³, setara 12.000 L; angka ini mengabaikan ruang bebas dan detail bentuk dasar tangki. Latihan: berapa volume untuk S=10 m² dan h=1,0 m? (Jawaban: 10 m³ atau 10.000 L).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada struktur dan prinsip deteksi WCD Auger, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 7B menjelaskan perangkat yang disebut dalam 7A dan menyiapkan uraian fungsi elektronik serta waktu pada 7C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menyebut WCD sebagai kalorimeter yang mengukur seluruh energi shower, padahal sinyalnya berasal dari cahaya Cherenkov partikel yang melintas.</p>
  </details>
  <details>
  <summary><h3>C. Peran PMT, panel surya, dan GPS timing</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan rantai pengubahan cahaya menjadi sinyal listrik serta kebutuhan daya dan penandaan waktu stasiun terpencil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung muatan keluaran ideal PMT dari jumlah fotoelektron dan gain serta membedakan fungsi pencatu daya dari penentuan waktu.</p>
  <h4>Poin bahasan</h4><p>PMT mengubah fotoelektron di fotokatode menjadi pulsa elektron berpenguatan tinggi pada anode; muatan idealnya Q=NeG, dengan N jumlah fotoelektron dan G gain. Panel surya mengisi baterai untuk memasok stasiun, sedangkan penerima GPS menyediakan acuan waktu bersama agar perbedaan waktu tiba antartangki dapat dianalisis. (Knoll, 2010, Ch. 7)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah fotoelektron, tanpa satuan; e=1,602176634×10⁻¹⁹ C adalah muatan elementer; G adalah gain PMT, tanpa satuan; Q adalah muatan keluaran dalam coulomb (C); GPS adalah Global Positioning System.</p>
  <h4>Rumus &amp; prosedur</h4><p>Q=NeG. Langkah 1: gunakan N=100 dan G=10⁶. Langkah 2: hitung Q=100×1,602176634×10⁻¹⁹×10⁶=1,602176634×10⁻¹¹ C.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 100 fotoelektron dan gain 10⁶, muatan anode ideal adalah 1,602176634×10⁻¹¹ C atau 16,02176634 pC. Latihan: hitung Q untuk 50 fotoelektron pada gain 10⁶ (Jawaban: 8,01088317×10⁻¹² C atau 8,01088317 pC).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada PMT, daya mandiri, dan sinkronisasi waktu stasiun, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 7C menerangkan subsistem pada stasiun 7B dan mendukung perbandingan teknologi sensor pada 7D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap GPS memasok daya atau mengukur pulsa detektor, padahal panel surya dan baterai menyediakan daya sementara GPS memberi acuan waktu dan posisi.</p>
  </details>
  <details>
  <summary><h3>D. Komparasi WCD Auger dan sintilator plastik Telescope Array</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan medium pendeteksi, sinyal, dan rancangan stasiun pada array Auger dan Telescope Array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan perbedaan mekanisme sinyal WCD dan sintilator serta menghitung luas cakupan nominal kisi dari jarak stasiun.</p>
  <h4>Poin bahasan</h4><p>WCD Auger mendeteksi cahaya Cherenkov dalam air dan menggunakan beberapa PMT, sedangkan detektor permukaan Telescope Array memakai sintilator plastik untuk menghasilkan cahaya saat partikel terdeposit energinya. Keduanya mengukur shower melalui stasiun berjarak kilometer, tetapi respons medium dan kalibrasi sinyalnya tidak dapat dipertukarkan begitu saja. (Knoll, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Sintilator plastik adalah bahan yang menghasilkan kilatan cahaya akibat deposisi energi partikel; d adalah jarak kisi dalam km; Aₛ adalah luas nominal per stasiun untuk kisi persegi dalam km²; perbandingan respons memerlukan kalibrasi detektor.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kisi persegi, Aₛ=d². Langkah 1: gunakan jarak nominal Telescope Array d=1,2 km. Langkah 2: hitung Aₛ=1,2²=1,44 km² per stasiun secara nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pendekatan kisi persegi dan d=1,2 km, luas nominal per stasiun adalah 1,44 km²; ini bukan luas tanah terukur karena batas array dan lokasi nyata dapat mengubahnya. Latihan: hitung Aₛ untuk d=0,75 km (Jawaban: 0,5625 km²).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada prinsip medium dan cakupan nominal WCD serta sintilator, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 7D membandingkan WCD yang dijelaskan pada 7B dengan teknologi sintilator dan mengantar pembaruan hibrida pada 7E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menyamakan sinyal optik sintilator dengan cahaya Cherenkov dalam air, padahal mekanisme pembentukan cahayanya berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Pembaruan AugerPrime dengan SSD dan radio</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penambahan Surface Scintillator Detector dan antena radio untuk memperkaya informasi komposisi shower bersama sinyal WCD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio luas SSD terhadap luas permukaan WCD dan menjelaskan manfaat pengukuran gabungan tanpa menyamakan respons kedua detektor.</p>
  <h4>Poin bahasan</h4><p>AugerPrime menambahkan SSD seluas sekitar 3,8 m² pada stasiun yang berpasangan dengan WCD, sehingga respons terhadap komponen elektromagnetik dapat dipisahkan lebih baik dari respons WCD. Antena radio mengukur emisi radio shower dan melengkapi data partikel permukaan, bukan menggantikan fungsi WCD atau SSD. (Gaisser et al., 2016, Ch. 10)</p>
  <h4>Definisi &amp; notasi</h4><p>SSD adalah Surface Scintillator Detector; A_SSD adalah luas aktif SSD dalam m²; A_WCD adalah luas alas WCD dalam m²; r adalah rasio luas tanpa satuan; antena radio merekam medan elektromagnetik shower.</p>
  <h4>Rumus &amp; prosedur</h4><p>r=A_SSD/A_WCD. Langkah 1: tetapkan A_SSD=3,8 m² dan A_WCD=10 m². Langkah 2: hitung r=3,8/10=0,38, atau 38%.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk SSD 3,8 m² dan alas WCD 10 m², rasio luasnya 0,38 atau 38%; rasio ini hanya membandingkan luas geometris, bukan efisiensi deteksi. Latihan: jika luas SSD 3,8 m² dan alas WCD 12 m², hitung r (Jawaban: 3,8/12=0,3167 atau 31,67% setelah pembulatan dua desimal persentase).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada fungsi tambahan SSD dan radio dalam AugerPrime, bukan pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 7E menutup rangkaian 7A-7D dengan menunjukkan pengembangan array permukaan melalui pengukuran beragam kanal.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menafsirkan rasio luas SSD terhadap WCD sebagai rasio langsung efisiensi atau jumlah sinyal, padahal respons dan kalibrasi detektornya berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Teleskop Fluoresensi (Fluorescence Detector / FD)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan, pengumpulan, dan koreksi cahaya fluoresensi yang dipakai FD untuk merekonstruksi jejak shower udara, tanpa membahas rekonstruksi gabungan FD dan detektor permukaan.</p>
  <details>
  <summary><h3>A. Eksitasi molekul nitrogen N₂ oleh elektron bermuatan di udara</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bagaimana elektron shower mentransfer energi ke molekul N₂ melalui tumbukan dan menghasilkan molekul tereksitasi yang dapat memancarkan fluoresensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi foton dari panjang gelombang dan membandingkannya dengan skala energi eksitasi molekul.</p>
  <h4>Poin bahasan</h4><p>Elektron bermuatan yang melintasi udara dapat mengeksitasi N₂ melalui tumbukan, dan deeksitasi radiatif menghasilkan foton fluoresensi. Energi foton 337 nm sekitar 3,68 eV, sehingga besaran energi foton perlu dibedakan dari energi kinetik elektron pemicu (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>N₂ adalah molekul nitrogen; λ adalah panjang gelombang dalam meter (m); h adalah konstanta Planck, 6,62607015 × 10⁻³⁴ J s; c adalah laju cahaya vakum, 299 792 458 m s⁻¹; Eγ adalah energi foton dalam joule (J) atau elektronvolt (eV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Eγ = hc/λ. Langkah 1: ubah λ = 337 nm menjadi 3,37 × 10⁻⁷ m. Langkah 2: hitung Eγ = (6,62607015 × 10⁻³⁴)(299 792 458)/(3,37 × 10⁻⁷) = 5,895 × 10⁻¹⁹ J = 3,679 eV.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: foton fluoresensi pada 337 nm memiliki energi 5,895 × 10⁻¹⁹ J atau 3,679 eV. Latihan: hitung energi foton 400 nm (Jawaban: 4,966 × 10⁻¹⁹ J atau 3,101 eV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada eksitasi N₂ oleh partikel bermuatan di udara dan tidak menguraikan mekanisme emisi molekul lain.</p>
  <h4>Keterkaitan</h4><p>Subbab 8A menjadi dasar bagi 8B, yang membahas panjang gelombang dan arah emisi foton fluoresensi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menyamakan energi satu foton dengan energi total yang hilang oleh elektron dalam tumbukan.</p>
  </details>
  <details>
  <summary><h3>B. Emisi cahaya UV pita 300-430 nm secara isotropik</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pita fluoresensi ultraviolet yang dipakai FD dan pembagian emisi isotropik ke berbagai arah ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fraksi foton isotropik yang menembus luas efektif tertentu pada jarak yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Emisi fluoresensi N₂ yang digunakan FD berada pada pita ultraviolet sekitar 300-430 nm, dengan intensitas yang secara pendekatan dipancarkan isotropik. Untuk sumber titik isotropik, fraksi foton yang melewati luas kecil tegak lurus garis pandang berbanding dengan luas dibagi 4πr² (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Nγ adalah jumlah foton yang dipancarkan; A adalah luas efektif dalam m²; r adalah jarak sumber ke detektor dalam m; f adalah fraksi foton yang mencapai luas efektif, tanpa memperhitungkan transmisi maupun efisiensi kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>f = A/(4πr²). Langkah 1: masukkan luas efektif A dan jarak r dalam satuan SI. Langkah 2: hitung jumlah foton yang melintasi luas itu sebagai Nγ,terima = Nγf.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: sumber titik memancarkan 1,00 × 10¹² foton isotropik, luas efektif 1,00 m² berada 10,0 km darinya; f = 1/(4π × 10 000²) = 7,9577 × 10⁻¹⁰, sehingga Nγ,terima = 795,8 foton. Latihan: untuk jarak 20,0 km dan luas sama, berapa foton diterima? (Jawaban: 198,9 foton).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya meliputi geometri emisi fluoresensi untuk FD dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 8B meneruskan mekanisme 8A dan menyediakan masukan cahaya bagi optik serta kamera yang dibahas pada 8C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah memakai faktor 1/(4πr) untuk fraksi geometris, padahal penyebaran isotropik berlangsung pada luas bola 4πr².</p>
  </details>
  <details>
  <summary><h3>C. Cermin Schmidt, kamera PMT, dan optik pencatat jejak langit</h3></summary>
  <p><strong>Catatan:</strong> Paparkan fungsi cermin Schmidt untuk mengumpulkan cahaya, kamera tabung pengganda foton untuk merekam sinyal, serta pemetaan jejak sudut pada bidang kamera.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah fotoelektron harapan dari fluks foton, luas efektif, transmisi, dan efisiensi kuantum.</p>
  <h4>Poin bahasan</h4><p>Cermin Schmidt mengumpulkan cahaya fluoresensi ke bidang kamera, sedangkan PMT mengubah foton yang terdeteksi menjadi pulsa listrik melalui fotoelektron dan penggandaan muatan. Jumlah fotoelektron harapan ditentukan oleh geometri, transmisi optik, dan efisiensi kuantum, bukan oleh jumlah foton yang dipancarkan saja (Knoll, 2010, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Npe adalah jumlah fotoelektron harapan; Nγ adalah jumlah foton isotropik; Aeff adalah luas efektif cermin dalam m²; r adalah jarak dalam m; T adalah transmisi optik tanpa satuan; QE adalah efisiensi kuantum tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Npe = Nγ[Aeff/(4πr²)]T QE. Langkah 1: hitung fraksi geometris Aeff/(4πr²). Langkah 2: kalikan fraksi itu dengan Nγ, T, dan QE.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: Nγ = 1,00 × 10¹², Aeff = 1,00 m², r = 10,0 km, T = 0,500, dan QE = 0,200; Npe = (1,00 × 10¹²)(7,9577 × 10⁻¹⁰)(0,500)(0,200) = 79,58 fotoelektron. Latihan: jika QE menjadi 0,250 dengan parameter lain tetap, hitung Npe (Jawaban: 99,47 fotoelektron).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengumpulan dan deteksi foton FD, bukan desain rinci rangkaian PMT maupun pencitraan teleskop astronomi optik.</p>
  <h4>Keterkaitan</h4><p>Subbab 8C mengubah cahaya yang dijelaskan pada 8B menjadi sinyal kamera, yang kemudian memerlukan koreksi atmosfer pada 8D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menyamakan QE dengan penguatan PMT, sebab QE menentukan peluang konversi foton menjadi fotoelektron sedangkan penguatan terjadi sesudahnya.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi transmisi atmosfer, hamburan Rayleigh, dan aerosol Mie</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan pengurangan sinyal akibat hamburan dan serapan sepanjang lintasan cahaya serta kebutuhan memperkirakan kondisi atmosfer saat pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung transmisi dari kedalaman optik dan mengoreksi sinyal terukur dengan faktor transmisi tersebut.</p>
  <h4>Poin bahasan</h4><p>Transmisi atmosfer pada lintasan dapat dinyatakan sebagai eksponensial negatif dari kedalaman optik, dengan kontribusi hamburan Rayleigh oleh molekul dan hamburan Mie oleh aerosol. Koreksi harus memakai lintasan dan kondisi atmosfer yang relevan karena perubahan aerosol dapat mengubah transmisi secara nyata (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah transmisi tanpa satuan; τ adalah kedalaman optik tanpa satuan; α(s) adalah koefisien ekstingsi dalam m⁻¹ pada posisi s; L adalah panjang lintasan dalam m; Sobs dan Sint adalah sinyal teramati dan sinyal intrinsik dalam satuan sinyal yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>T = exp(−τ), dengan τ = ∫₀ᴸ α(s) ds dan Sint = Sobs/T. Langkah 1: tentukan τ sepanjang lintasan dan hitung T. Langkah 2: bagi sinyal teramati dengan T untuk memperoleh taksiran sinyal intrinsik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: τ = 0,200 dan Sobs = 100 unit; T = exp(−0,200) = 0,8187308, sehingga Sint = 100/0,8187308 = 122,14 unit. Latihan: untuk τ = 0,500 dan Sobs = 80 unit, hitung Sint (Jawaban: 131,90 unit).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada transmisi lintasan FD dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 8D mengoreksi sinyal kamera dari 8C dan menjadi prasyarat untuk menilai pengamatan yang dibatasi pada 8E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah mengoreksi sinyal dengan mengalikan T, padahal pemulihan sinyal intrinsik dari sinyal teratenuasi memerlukan pembagian dengan T.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan duty cycle FD (~15%) pada malam tanpa bulan</h3></summary>
  <p><strong>Catatan:</strong> Jabarkan bahwa FD hanya dapat mengambil data pada sebagian waktu karena memerlukan langit gelap dan kondisi cuaca serta instrumen yang layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah duty cycle menjadi perkiraan waktu pengamatan efektif dalam satu tahun kalender.</p>
  <h4>Poin bahasan</h4><p>Duty cycle FD sekitar 15% merupakan perkiraan fraksi waktu operasional dalam kondisi pengamatan yang memungkinkan, terutama malam gelap tanpa cahaya bulan yang mengganggu. Nilai tersebut tidak berarti FD merekam data selama 15% dari setiap malam secara seragam, karena cuaca, kondisi langit, dan operasi instrumen ikut membatasi waktu (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>D adalah duty cycle sebagai fraksi tanpa satuan; t efektif adalah waktu operasi dalam jam (h); t total adalah waktu kalender dalam jam (h); satu tahun kalender biasa memiliki 365 hari.</p>
  <h4>Rumus &amp; prosedur</h4><p>t efektif = D × t total. Langkah 1: ubah duty cycle 15% menjadi D = 0,15 dan hitung t total = 365 × 24 h. Langkah 2: kalikan t total dengan D untuk memperoleh perkiraan waktu efektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus: untuk satu tahun 365 hari dan D = 0,15, t total = 8 760 h dan t efektif = 0,15 × 8 760 = 1 314 h. Latihan: hitung waktu efektif untuk D = 0,12 pada tahun 365 hari (Jawaban: 1 051,2 h).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada konsekuensi waktu operasi FD dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 8E menutup Bab 8 dengan menghubungkan batas atmosfer dan deteksi pada 8D dengan ketersediaan waktu pengamatan.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menganggap duty cycle 15% sebagai efisiensi deteksi foton, bukan fraksi waktu pengamatan efektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Rekonstruksi Arah Kedatangan Partikel Primer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penentuan arah datang primer dari beda waktu tiba di stasiun detektor permukaan dan geometri jejak shower yang teramati detektor fluoresensi, tanpa membahas estimasi energi atau komposisi primer.</p>
  <details>
  <summary><h3>A. Prinsip timing triangulasi antarstasiun SD yang terpicu</h3></summary>
  <p><strong>Catatan:</strong> Uraikan cara beda waktu tiba pada stasiun detektor permukaan yang terpicu mengikat arah gerak bidang depan shower terhadap garis dasar antardetektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung komponen arah sepanjang garis dasar dari beda waktu terukur dan mengenali degenerasi arah yang tidak ditentukan oleh satu garis dasar saja.</p>
  <h4>Poin bahasan</h4><p>Untuk jarak antardetektor L dan arah rambat satuan u, beda waktu tiba memenuhi Δt = −u·b/c, dengan b vektor garis dasar dari stasiun acuan ke stasiun kedua. Satu pasangan stasiun hanya mengukur proyeksi u pada b sehingga sedikitnya dua garis dasar yang tidak sejajar diperlukan untuk membatasi arah dua dimensi (Gaisser et al., 2016, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah panjang garis dasar dalam meter (m); b adalah vektor garis dasar dalam meter (m); u adalah vektor satuan arah rambat tanpa satuan; Δt adalah waktu tiba kedua dikurangi waktu tiba pertama dalam sekon (s); c = 299.792.458 m/s adalah laju cahaya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt = −(L/c) cos α. Langkah 1: hitung cos α = −cΔt/L dari waktu tiba dan garis dasar. Langkah 2: hitung α = arccos(−cΔt/L), lalu periksa bahwa |cΔt/L| ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk L = 1.000 m dan Δt = −2,00 μs, cos α = 299.792.458 × 2,00 × 10⁻⁶ / 1.000 = 0,599584916 dan α = arccos(0,599584916) = 53,1° (3 angka penting). Jawaban: sudut arah rambat terhadap garis dasar adalah 53,1°, tetapi satu garis dasar belum menetapkan azimut penuh. Latihan: jika L = 500 m dan Δt = −1,00 μs, tentukan α. Jawaban: 53,1°.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A menyiapkan hubungan waktu dan arah yang dipakai 9B untuk menetapkan ketelitian sinkronisasi.</p>
  <h4>Kesalahan umum</h4><p>Mengambil nilai mutlak Δt tanpa mempertahankan urutan stasiun menghilangkan tanda proyeksi arah rambat.</p>
  </details>
  <details>
  <summary><h3>B. Sinkronisasi waktu GPS skala nanodetik antarstasiun kilometer</h3></summary>
  <p><strong>Catatan:</strong> Bahas syarat kalibrasi jam dan pencatatan waktu agar beda waktu antardetektor berjarak kilometer dapat dipakai untuk rekonstruksi arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah galat waktu relatif menjadi skala galat sudut dan menghitung tuntutan sinkronisasi untuk garis dasar tertentu.</p>
  <h4>Poin bahasan</h4><p>Waktu GPS yang dicatat stasiun perlu dikoreksi terhadap offset jam, keterlambatan kabel dan elektronik, serta kestabilan pencatat waktu; label waktu GPS saja tidak menjamin sinkronisasi nanodetik. Untuk garis dasar L, kontribusi galat waktu σt pada sudut kecil berskala σθ ≈ cσt/L sebelum faktor geometri dan galat lain diperhitungkan (Knoll, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>σt adalah simpangan baku ketidakpastian beda waktu dalam sekon (s); σθ adalah ketidakpastian sudut dalam radian (rad); L adalah garis dasar efektif dalam meter (m); c adalah laju cahaya dalam m/s; ns berarti 10⁻⁹ s.</p>
  <h4>Rumus &amp; prosedur</h4><p>σθ ≈ cσt/L. Langkah 1: ubah σt ke sekon dan hitung cσt/L dalam radian. Langkah 2: kalikan hasil dengan 180/π untuk memperoleh derajat, atau gunakan σt ≈ Lσθ/c untuk menentukan batas galat waktu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan L = 1.000 m dan σt = 10 ns = 1,0 × 10⁻⁸ s, diperoleh σθ ≈ 299.792.458 × 1,0 × 10⁻⁸ / 1.000 = 0,00299792458 rad = 0,1718° (4 angka penting). Jawaban: kontribusi galat waktu saja sekitar 0,172°. Latihan: untuk L = 2.000 m dan σt = 20 ns, hitung σθ. Jawaban: 0,00299792458 rad = 0,1718°.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B menetapkan mutu data waktu yang menjadi masukan perbandingan model bidang datar dan muka melengkung pada 9C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ketelitian nominal GPS sebagai ketidakpastian waktu relatif sistem tanpa mengukur offset dan tunda elektronik dapat menghasilkan galat sudut yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Model bidang datar (plane front) versus kelengkungan bola (curved front)</h3></summary>
  <p><strong>Catatan:</strong> Bandingkan pendekatan bidang datar dengan pendekatan muka shower melengkung dan jelaskan kapan beda waktu akibat kelengkungan tidak dapat diabaikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keterlambatan geometris akibat kelengkungan bola serta membandingkannya dengan resolusi waktu detektor.</p>
  <h4>Poin bahasan</h4><p>Dalam model bidang datar, waktu tiba berubah linear terhadap posisi stasiun sepanjang arah rambat, sedangkan model muka bola memberi keterlambatan kuadratik terhadap jarak lateral dekat sumbu. Untuk radius kelengkungan R dan jarak lateral r yang jauh lebih kecil daripada R, keterlambatan relatif terhadap titik pada sumbu mendekati Δt ≈ r²/(2cR) (Gaisser et al., 2016, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah jarak lateral dari sumbu shower dalam meter (m); R adalah radius kelengkungan muka shower dalam meter (m); c adalah laju cahaya dalam m/s; Δt adalah keterlambatan muka melengkung terhadap bidang singgung dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Δt ≈ r²/(2cR), berlaku untuk r ≪ R. Langkah 1: hitung r²/(2R) sebagai beda lintasan dalam meter. Langkah 2: bagi beda lintasan itu dengan c untuk memperoleh keterlambatan dalam sekon.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 1.000 m dan R = 10.000 m, beda lintasan pendekatan = 1.000²/(2 × 10.000) = 50 m dan Δt = 50/299.792.458 = 1,66782048 × 10⁻⁷ s = 166,8 ns (4 angka penting). Jawaban: muka melengkung terlambat sekitar 167 ns terhadap bidang singgung pada jarak lateral tersebut. Latihan: untuk r = 500 m dan R = 10.000 m, hitung keterlambatannya. Jawaban: 12,5/299.792.458 s = 41,70 ns.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C memakai ketelitian waktu dari 9B dan menyediakan model waktu untuk evaluasi resolusi sudut pada 9D.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pendekatan Δt ≈ r²/(2cR) saat r tidak kecil dibandingkan R mengabaikan syarat pendekatan geometri yang digunakan.</p>
  </details>
  <details>
  <summary><h3>D. Koreksi ketidakpastian sudut (angular resolution sekitar 1 derajat)</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan propagasi ketidakpastian waktu, konfigurasi stasiun, dan model muka shower ke ketidakpastian arah hasil rekonstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengestimasi skala galat sudut dari galat waktu dan menghitung batas galat waktu yang konsisten dengan sasaran resolusi satu derajat.</p>
  <h4>Poin bahasan</h4><p>Pendekatan garis dasar memberi skala σθ ≈ cσt/L untuk sudut kecil, tetapi resolusi akhir juga dipengaruhi geometri sebaran stasiun, jumlah titik waktu, dan ketepatan model muka shower. Nilai sekitar 1° harus diperlakukan sebagai sasaran atau hasil kinerja instrumen tertentu, bukan sebagai konstanta universal untuk semua kejadian (Wilson, 2001, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>σθ adalah simpangan baku sudut rekonstruksi dalam radian atau derajat; σt adalah simpangan baku waktu dalam sekon (s); L adalah garis dasar efektif dalam meter (m); c adalah laju cahaya dalam m/s; 1° = π/180 rad.</p>
  <h4>Rumus &amp; prosedur</h4><p>σθ ≈ cσt/L dan σt ≈ Lσθ/c. Langkah 1: untuk estimasi dari data, masukkan σt dan L ke persamaan pertama. Langkah 2: untuk sasaran sudut, ubah derajat ke radian lalu gunakan persamaan kedua untuk memperoleh batas σt.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sasaran σθ = 1° = 0,01745329252 rad dan L = 1.000 m, batas skala galat waktu adalah σt ≈ 1.000 × 0,01745329252 / 299.792.458 = 5,822 × 10⁻⁸ s = 58,22 ns (4 angka penting). Jawaban: skala galat waktu harus sekitar 58,2 ns atau lebih kecil agar kontribusinya sendiri tidak melampaui 1°. Latihan: untuk σt = 20 ns dan L = 1.000 m, hitung skala σθ. Jawaban: 0,00599584916 rad = 0,3436°.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D menerapkan model waktu dari 9C sebelum geometri sumbu pada detektor fluoresensi dibahas dalam 9E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan galat sudut secara linear tanpa membedakan komponen acak dan sistematik dapat melebihkan atau mengecilkan ketidakpastian total.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi geometri sumbu shower-detector plane pada FD</h3></summary>
  <p><strong>Catatan:</strong> Terangkan bahwa arah pandang piksel yang dilintasi jejak shower menentukan bidang shower-detector, sedangkan waktu jejak membantu menentukan sumbu di dalam bidang tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk normal bidang dari dua arah pandang tak sejajar dan menjelaskan mengapa bidang tersebut belum dengan sendirinya menetapkan orientasi sumbu tiga dimensi secara tunggal.</p>
  <h4>Poin bahasan</h4><p>Pada detektor fluoresensi, garis pandang ke titik-titik jejak shower terletak kira-kira pada satu bidang yang memuat detektor, yaitu shower-detector plane (SDP); normal bidang diperoleh dari hasil kali silang dua vektor garis pandang yang tidak sejajar. Informasi waktu tiba sepanjang jejak kemudian membatasi geometri sumbu di dalam SDP, sementara geometri atau informasi tambahan dapat diperlukan untuk mengatasi degenerasi rekonstruksi (Gaisser et al., 2016, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>ℓ₁ dan ℓ₂ adalah vektor satuan garis pandang tanpa satuan; n adalah vektor normal satuan bidang tanpa satuan; SDP adalah bidang shower-detector; sumbu shower adalah garis arah gerak shower dalam ruang tiga dimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>n = (ℓ₁ × ℓ₂)/|ℓ₁ × ℓ₂|. Langkah 1: bentuk hasil kali silang dua vektor satuan garis pandang. Langkah 2: normalisasikan hasilnya; jika hasil kali silang nol, kedua garis pandang sejajar dan tidak menentukan bidang secara unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil dua arah pandang ℓ₁ = (1, 0, 0) dan ℓ₂ = (0, 1, 0), keduanya vektor satuan. Hasil kali silang adalah (0, 0, 1) dengan norma 1, sehingga n = (0, 0, 1) dan bidang SDP memenuhi z = 0. Jawaban: dua arah pandang itu menentukan bidang xy, tetapi belum menentukan satu arah sumbu di dalam bidang tersebut. Latihan: jika ℓ₁ = (1, 0, 0) dan ℓ₂ = (0, 0, 1), tentukan normalnya. Jawaban: n = (0, −1, 0).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 9E menggunakan hasil rekonstruksi arah dan ketidakpastian dari 9D untuk menafsirkan geometri jejak pada detektor fluoresensi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap normal SDP sebagai arah sumbu shower mengacaukan bidang yang memuat jejak dengan garis arah gerak shower di dalam bidang itu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Rekonstruksi Energi Primer dan Kalibrasi Hibrida</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada penentuan energi shower dengan fluoresensi, koreksi sinyal detektor permukaan, kalibrasi silang hibrida, koreksi energi tak terlihat, dan penggabungan ketidakpastian skala energi.</p>
  <details>
  <summary><h3>A. Estimasi energi kalorimetrik independen model dari FD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan perolehan energi kalorimetrik dari profil deposisi energi shower yang direkonstruksi oleh detektor fluoresensi (FD).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi kalorimetrik dengan mengintegralkan deposisi energi per panjang lintasan terhadap kedalaman atmosfer dan menyatakan hasilnya dalam joule atau elektronvolt.</p>
  <h4>Poin bahasan</h4><p>FD merekonstruksi profil deposisi energi dE/dX terhadap kedalaman atmosfer X, lalu mengintegrasikannya untuk memperoleh energi yang terdeposit; metode ini tidak memerlukan asumsi bentuk spektrum energi primer. Koreksi energi tak terlihat dibahas terpisah pada subbab 10D agar energi kalorimetrik tidak disamakan dengan energi primer total (Gaisser et al., 2016, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>E_cal adalah energi kalorimetrik terdeposit dalam joule atau eV; X adalah kedalaman atmosfer dalam kg m⁻²; dE/dX adalah laju deposisi energi dalam J kg⁻¹ m².</p>
  <h4>Rumus &amp; prosedur</h4><p>E_cal = ∫(dE/dX)dX. Langkah 1: susun nilai dE/dX terhadap X dari profil FD. Langkah 2: integralkan profil pada seluruh rentang shower, secara numerik misalnya dengan aturan trapesium.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk profil ilustratif dengan dE/dX konstan 1,00 × 10¹⁴ J kg⁻¹ m² pada rentang 500 kg m⁻², E_cal = 1,00 × 10¹⁴ × 500 = 5,00 × 10¹⁶ J = 3,12 × 10²⁶ eV (1 eV = 1,602176634 × 10⁻¹⁹ J). Latihan: hitung E_cal jika laju tersebut berlaku pada 400 kg m⁻² (Jawaban: 4,00 × 10¹⁶ J).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada integrasi profil deposisi FD dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar energi hibrida yang dipakai dalam regresi 10C dan dibedakan dari koreksi energi tak terlihat pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap integral deposisi FD sudah sama dengan energi primer tanpa menambahkan koreksi energi tak terlihat.</p>
  </details>
  <details>
  <summary><h3>B. Metode Constant Intensity Cut (CIC) untuk koreksi sudut zenit SD</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas koreksi pelemahan sinyal detektor permukaan (SD) terhadap sudut zenit dengan metode intensitas konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah S(1000) terukur pada sudut zenit tertentu menjadi sinyal ekuivalen pada sudut zenit acuan 38° menggunakan fungsi CIC yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Metode CIC memilih ambang sinyal pada beberapa interval sudut zenit sehingga laju kejadian terintegrasi yang dibandingkan setara, dengan asumsi paparan dan efisiensi pemilihan telah ditangani. Fungsi atenuasi hasilnya digunakan untuk mengoreksi S(1000) sebelum kalibrasi energi, bukan untuk mengubah energi FD (Gaisser et al., 2016, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>S(1000) adalah sinyal SD pada jarak 1000 m dari sumbu shower, dalam VEM; θ adalah sudut zenit; S₃₈ adalah sinyal terkoreksi pada sudut acuan 38°; C(θ) adalah fungsi atenuasi tak berdimensi dengan C(38°) = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>S₃₈ = S(1000)/C(θ), dengan contoh parameterisasi C(θ) = 1 + a x + b x² dan x = cos²θ − cos²38°. Langkah 1: hitung x dan C(θ) dari sudut serta koefisien hasil CIC. Langkah 2: bagi S(1000) dengan C(θ) untuk memperoleh S₃₈.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan koefisien ilustratif a = 0,94 dan b = −1,21, θ = 45°, S(1000) = 50,0 VEM, diperoleh x = 0,500000 − 0,620291 = −0,120291; C(45°) = 1 + 0,94(−0,120291) − 1,21(−0,120291)² = 0,869160; S₃₈ = 50,0/0,869160 = 57,5 VEM. Latihan: untuk S(1000) = 40,0 VEM pada 38°, tentukan S₃₈ (Jawaban: 40,0 VEM).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya koreksi sinyal SD berbasis zenit dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghasilkan S₃₈ yang menjadi variabel sinyal pada regresi kalibrasi 10C, sedangkan 10A membahas energi FD.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengalikan S(1000) dengan C(θ) padahal definisi koreksi yang dipakai adalah pembagian.</p>
  </details>
  <details>
  <summary><h3>C. Regresi kurva kalibrasi S₃₈ terhadap E_FD pada event hibrida</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan hubungan empiris antara sinyal SD terkoreksi dan energi kalorimetrik FD untuk kejadian yang direkonstruksi secara hibrida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan pasangan data hibrida untuk menerapkan kurva pangkat E = A(S₃₈/S₀)ᴮ dan menghitung energi dari sinyal SD.</p>
  <h4>Poin bahasan</h4><p>Untuk setiap kejadian hibrida, S₃₈ dikoreksi terhadap zenit dan E_FD digunakan sebagai estimasi energi referensi setelah koreksi energi tak terlihat yang ditetapkan analisis. Regresi dilakukan pada pasangan logaritmik dengan memperhitungkan ketidakpastian kedua besaran dan seleksi kejadian agar kurva kalibrasi tidak bias (Gaisser et al., 2016, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi rekonstruksi dalam EeV; E_FD adalah energi referensi FD dalam EeV; S₃₈ adalah sinyal terkoreksi dalam VEM; A adalah normalisasi dalam EeV; B adalah eksponen tak berdimensi; S₀ adalah sinyal acuan dalam VEM.</p>
  <h4>Rumus &amp; prosedur</h4><p>E = A(S₃₈/S₀)ᴮ. Langkah 1: hitung rasio S₃₈/S₀ untuk kejadian yang akan dikalibrasi. Langkah 2: pangkatkan rasio itu dengan B dan kalikan dengan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan parameter ilustratif A = 10,0 EeV, S₀ = 50,0 VEM, B = 1,00, dan S₃₈ = 75,0 VEM, E = 10,0(75,0/50,0)¹ = 15,0 EeV. Latihan: gunakan parameter sama untuk S₃₈ = 25,0 VEM (Jawaban: 5,00 EeV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya regresi kalibrasi hibrida SD-FD dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan S₃₈ dari 10B dan energi referensi yang berlandaskan rekonstruksi 10A; koreksi energi tak terlihat dijelaskan pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memasukkan S(1000) mentah ke kurva yang parameternya dilatih menggunakan S₃₈.</p>
  </details>
  <details>
  <summary><h3>D. Komponen energi tak terlihat akibat muon dan neutrino</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan energi yang tidak tercatat sebagai deposisi kalorimetrik FD dari energi total primer, dengan perhatian pada muon dan neutrino.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan faktor koreksi energi tak terlihat pada energi kalorimetrik dan menghitung energi primer terkoreksi.</p>
  <h4>Poin bahasan</h4><p>Muatan energi yang dibawa partikel yang lolos dari pengukuran kalorimetrik, termasuk neutrino dan sebagian muon, menyebabkan E_cal lebih kecil daripada energi primer. Besar koreksi bergantung pada model shower dan komposisi yang diasumsikan, sehingga harus dinyatakan sebagai ketidakpastian sistematis, bukan dianggap terukur langsung oleh FD (Gaisser et al., 2016, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>E₀ adalah energi primer dalam eV; E_cal adalah energi kalorimetrik dalam eV; f_miss adalah fraksi energi tak terlihat terhadap E₀, tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>E₀ = E_cal/(1 − f_miss). Langkah 1: nyatakan f_miss sebagai pecahan, bukan persen. Langkah 2: bagi E_cal dengan 1 − f_miss untuk memperoleh E₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika E_cal = 10,0 EeV dan f_miss = 0,100, maka E₀ = 10,0/(1 − 0,100) = 11,111… EeV, dibulatkan menjadi 11,1 EeV. Latihan: hitung E₀ untuk E_cal = 9,00 EeV dan f_miss = 0,100 (Jawaban: 10,0 EeV).</p>
  <h4>Batas Cakupan</h4><p>Cakupan terbatas pada koreksi energi yang tidak terukur secara kalorimetrik dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi energi FD pada 10A dan memengaruhi energi acuan dalam regresi 10C; ketidakpastian koreksinya masuk anggaran 10E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menghitung E₀ = E_cal(1 + f_miss) ketika f_miss didefinisikan sebagai fraksi dari E₀.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran ketidakpastian sistematis total skala energi (~14%)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan sumber ketidakpastian sistematis yang memengaruhi skala energi rekonstruksi menjadi satu ketidakpastian relatif total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketidakpastian gabungan dari kontribusi relatif independen dan melaporkan hasilnya dengan pembulatan yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Kontribusi sistematis yang relevan dapat mencakup kalibrasi FD, hasil fluoresensi, transmisi atmosfer, rekonstruksi profil, koreksi energi tak terlihat, dan kalibrasi hibrida. Jika kontribusi dianggap independen, kuadrat ketidakpastian relatif dijumlahkan; korelasi antarsumber memerlukan kovariansi dan tidak boleh diabaikan (Knoll, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>δᵢ adalah ketidakpastian relatif sumber ke-i dalam persen; δ_tot adalah ketidakpastian sistematis total dalam persen; EeV adalah exaelektronvolt, 10¹⁸ eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ_tot = √(Σᵢ δᵢ²). Langkah 1: ubah tiap kontribusi persen ke nilai numerik yang konsisten dan kuadratkan. Langkah 2: jumlahkan kuadrat, ambil akar kuadrat, lalu bulatkan sesuai ketelitian anggaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Anggaran ilustratif dengan kontribusi independen 10%, 7%, 5%, 4%, 3%, dan 2% memberi δ_tot = √(100 + 49 + 25 + 16 + 9 + 4)% = √203% = 14,2478…%, atau 14,2% pada tiga angka penting. Latihan: gabungkan kontribusi independen 6% dan 8% (Jawaban: 10%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya penggabungan ketidakpastian skala energi dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum ketidakpastian dari estimasi FD pada 10A, CIC pada 10B, kalibrasi hibrida pada 10C, dan koreksi energi tak terlihat pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menjumlahkan kontribusi relatif secara langsung untuk sumber independen, bukan menggabungkan kuadratnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Identifikasi Massa Primer dan Muon Puzzle</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menafsirkan kedalaman maksimum, fluktuasi, waktu tiba sinyal permukaan, kandungan muon, dan ketidakpastian model hadronik untuk memperkirakan massa primer tanpa mengklaim identifikasi massa secara pasti dari satu observabel.</p>
  <details>
  <summary><h3>A. Mengapa inti besi menghasilkan X_max lebih dangkal dibanding proton</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pendekatan superposisi yang membandingkan perkembangan shower dari proton dan inti besi pada energi total yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung selisih perkiraan X_max proton dan besi dengan model superposisi sederhana.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan superposisi, inti bermassa A dan energi E diperlakukan sebagai A nukleon yang masing-masing membawa energi sekitar E/A, sehingga shower inti berkembang lebih awal daripada shower proton pada energi total yang sama. Model Heitler sederhana memberi X_max(A) ≈ X_1 + X_0 ln(E/(A E_c)); ini pendekatan ilustratif, bukan prediksi presisi untuk shower nyata (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_max adalah kedalaman atmosfer saat jumlah maksimum partikel shower tercapai, lazim dinyatakan dalam g cm⁻²; A adalah jumlah nukleon; E dan E_c adalah energi dalam eV; X_0 adalah skala kedalaman atmosfer dalam g cm⁻²; X_1 adalah kedalaman awal perkembangan dalam g cm⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔX_max = X_max(p) − X_max(Fe) = X_0 ln 56. Langkah 1: masukkan X_0 = 37 g cm⁻² dan A_Fe = 56. Langkah 2: hitung 37 ln 56 = 148,94 g cm⁻².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X_0 = 37 g cm⁻², selisih model antara proton dan besi adalah 148,94 g cm⁻², dengan X_max besi lebih kecil atau lebih dangkal. Latihan: hitung selisih untuk A = 4 dengan X_0 sama (Jawaban: 37 ln 4 = 51,29 g cm⁻²).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada alasan perkembangan shower dalam model superposisi, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 11B yang membahas fluktuasi X_max sebagai informasi tambahan tentang komposisi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih X_max model tersebut sebagai nilai universal yang tidak bergantung pada energi, model interaksi, atau kondisi atmosfer.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran fluktuasi sigma(X_max) sebagai indikator komposisi murni/campur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana sebaran X_max pada kumpulan kejadian dapat membedakan komposisi sempit dari campuran spesies dalam kondisi pengukuran yang terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung varians X_max campuran dua spesies dari fraksi, rerata, dan varians masing-masing spesies.</p>
  <h4>Poin bahasan</h4><p>Untuk satu spesies primer, sebaran X_max mencerminkan fluktuasi intrinsik shower dan resolusi pengukuran; campuran spesies juga menambahkan sebaran akibat perbedaan rerata X_max antarkomponen. Karena resolusi detektor dan pemilihan kejadian turut memengaruhi lebar sebaran, sigma(X_max) tidak boleh ditafsirkan sebagai ukuran kemurnian komposisi tanpa koreksi tersebut (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_max adalah kedalaman maksimum shower dalam g cm⁻²; μ_i adalah rerata X_max spesies i; σ_i adalah simpangan baku spesies i dalam g cm⁻²; f_i adalah fraksi kejadian tanpa satuan dan jumlah seluruh f_i sama dengan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>σ_mix² = Σ_i f_i[σ_i² + (μ_i − μ_mix)²], dengan μ_mix = Σ_i f_i μ_i. Langkah 1: hitung μ_mix dari fraksi dan rerata tiap spesies. Langkah 2: jumlahkan varians internal dan suku sebaran antarrataan, lalu ambil akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil campuran 50% proton dan 50% besi, dengan μ_p = 800 g cm⁻², μ_Fe = 650 g cm⁻², serta σ_p = σ_Fe = 60 g cm⁻². μ_mix = 725 g cm⁻² dan σ_mix = √[0,5(60² + 75²) + 0,5(60² + 75²)] = √9225 = 96,05 g cm⁻². Latihan: untuk dua komponen dengan rerata sama dan simpangan baku masing-masing 40 g cm⁻², tentukan σ campuran (Jawaban: 40 g cm⁻²).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada statistik sebaran X_max dan efek campuran dua komponen, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan 11A dan menyiapkan 11C yang memakai informasi waktu sinyal permukaan sebagai observabel komposisi tambahan.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sigma terukur langsung dengan fluktuasi intrinsik shower tanpa mengurangi kontribusi resolusi detektor.</p>
  </details>
  <details>
  <summary><h3>C. Sinyal waktu naik (risetime) pada PMT sebagai pembeda muon/EM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada definisi risetime dari bentuk pulsa PMT dan keterbatasan penggunaannya untuk menguji perbedaan kontribusi muon dan elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung risetime pulsa dari waktu lintasan ambang 10% dan 90% serta menafsirkan hasilnya secara kualitatif.</p>
  <h4>Poin bahasan</h4><p>Risetime pulsa dapat didefinisikan sebagai selang antara saat muatan terintegrasi mencapai 10% dan 90% dari muatan total, sehingga nilainya bergantung pada definisi analisis, respons PMT, dan elektronik pembaca. Komponen muon yang tiba lebih awal dan komponen elektromagnetik yang lebih tersebar dapat memengaruhi bentuk serta risetime sinyal, tetapi pemisahan keduanya memerlukan kalibrasi detektor dan tidak ditentukan oleh risetime saja (Knoll, 2010, Ch. 16).</p>
  <h4>Definisi &amp; notasi</h4><p>Q(t) adalah muatan terintegrasi sampai waktu t dalam coulomb; Q_tot adalah muatan total dalam coulomb; t_10 dan t_90 adalah waktu saat Q mencapai 0,10 Q_tot dan 0,90 Q_tot dalam sekon; t_rise adalah risetime dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>t_rise = t_90 − t_10. Langkah 1: tentukan Q_tot dan cari waktu ketika Q(t) mencapai 0,10 Q_tot serta 0,90 Q_tot. Langkah 2: kurangkan t_10 dari t_90 dan laporkan satuannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q_tot = 2,00 nC, t_10 = 120 ns dan t_90 = 340 ns, maka t_rise = 340 ns − 120 ns = 220 ns. Latihan: hitung risetime bila t_10 = 80 ns dan t_90 = 275 ns (Jawaban: 195 ns).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada definisi risetime dan tafsir kualitatif pulsa PMT, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 11B dan mengantar ke 11D yang membahas jumlah muon sebagai persoalan tersendiri dalam simulasi shower.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu nilai risetime sebagai pengukuran langsung jumlah muon tanpa memperhitungkan geometri, respons PMT, dan komponen elektromagnetik.</p>
  </details>
  <details>
  <summary><h3>D. Fenomena Muon Puzzle: defisit muon pada simulasi hadronik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membatasi pembahasan pada ketidaksesuaian jumlah muon terukur dan simulasi serta cara menyatakan rasio ketidaksesuaian secara transparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio muon data terhadap simulasi dan persentase selisih relatif terhadap simulasi.</p>
  <h4>Poin bahasan</h4><p>Muon puzzle merujuk pada temuan bahwa beberapa pengukuran shower energi ultra tinggi melaporkan kandungan muon lebih besar daripada prediksi simulasi hadronik yang dibandingkan, dengan besar ketidaksesuaian bergantung pada eksperimen dan asumsi analisis. Rasio data terhadap simulasi harus dilaporkan bersama energi, sudut zenit, definisi muon, dan model hadronik karena perbandingan yang berbeda tidak otomatis mengukur ketidaksesuaian yang sama (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N_μ adalah jumlah muon menurut definisi ambang energi dan geometri yang dinyatakan; R_μ = N_μ,data/N_μ,MC adalah rasio tanpa satuan; δ_μ = (R_μ − 1) × 100% adalah kelebihan relatif terhadap simulasi dalam persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>R_μ = N_μ,data/N_μ,MC dan δ_μ = (R_μ − 1) × 100%. Langkah 1: bagi jumlah muon data dengan jumlah muon simulasi yang sepadan. Langkah 2: kurangi satu dari rasio dan kalikan 100% untuk memperoleh selisih relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk contoh ilustratif dengan N_μ,data = 1300 dan N_μ,MC = 1000 pada definisi seleksi yang sama, R_μ = 1,30 dan δ_μ = 30%. Latihan: hitung R_μ dan δ_μ untuk data 900 dan simulasi 1000 (Jawaban: R_μ = 0,90 dan δ_μ = −10%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada definisi defisit atau kelebihan muon relatif terhadap simulasi, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 11C dan mengantar ke 11E yang membahas pengaruh model interaksi hadronik terhadap penafsiran massa.</p>
  <h4>Kesalahan umum</h4><p>Menyebut defisit muon sebagai sifat data tanpa menyatakan model simulasi pembanding dan definisi muon yang digunakan.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan model interaksi LHC dengan kalibrasi massa shower</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa pengukuran LHC membantu menguji model interaksi hadronik, tetapi tidak menghapus ketidakpastian ekstrapolasi model ke energi dan kondisi shower sinar kosmik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran estimasi massa logaritmik akibat perubahan prediksi observabel pada kalibrasi model sederhana.</p>
  <h4>Poin bahasan</h4><p>Data LHC membatasi sebagian parameter interaksi hadronik, seperti produksi partikel dan distribusi energi, yang memengaruhi prediksi X_max serta jumlah muon dalam shower. Karena energi pusat massa, wilayah kinematik, dan kondisi tumbukan shower dapat melampaui jangkauan pengukuran langsung, kalibrasi massa tetap perlu menguji ketergantungan hasil pada beberapa model hadronik (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>⟨ln A⟩ adalah rerata logaritma alami nomor massa dan tanpa satuan; X_max adalah kedalaman maksimum dalam g cm⁻²; D adalah kemiringan model X_max terhadap ln A dalam g cm⁻²; δX_model adalah pergeseran X_max akibat pilihan model dalam g cm⁻².</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam linearisasi lokal, δ⟨ln A⟩ ≈ −δX_model/D. Langkah 1: tentukan δX_model sebagai perubahan prediksi X_max antara kalibrasi acuan dan model yang diuji. Langkah 2: bagi nilai tersebut dengan D dan terapkan tanda minus untuk memperoleh pergeseran ⟨ln A⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi dengan D = 25 g cm⁻² dan perubahan prediksi δX_model = +10 g cm⁻², diperoleh δ⟨ln A⟩ ≈ −10/25 = −0,40. Latihan: hitung pergeseran bila δX_model = −5 g cm⁻² dan D = 25 g cm⁻² (Jawaban: +0,20).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada pengaruh model interaksi hadronik dan propagasi pergeseran X_max ke estimasi massa, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian 11A sampai 11D dengan mengaitkan observabel shower dan ketidakpastian model pada interpretasi massa.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan batasan model dari LHC seolah-olah menghilangkan seluruh ketidakpastian ekstrapolasi ke energi sinar kosmik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Deteksi Radio dan Gelombang Akustik dari Shower</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada asal, sifat frekuensi dan polarisasi, serta penggabungan sinyal radio dan akustik dengan detektor partikel, tanpa menguraikan rekonstruksi penuh shower.</p>
  <details>
  <summary><h3>A. Mekanisme emisi geomagnetik</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana medan magnet Bumi membelokkan elektron dan positron shower sehingga timbul arus transversal yang memancarkan gelombang radio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan arah gaya Lorentz pada satu partikel dan menghitung besar gayanya untuk medan yang tegak lurus terhadap kecepatan.</p>
  <h4>Poin bahasan</h4><p>Elektron dan positron mengalami gaya Lorentz berlawanan arah, sehingga pemisahan muatan membentuk arus transversal terhadap arah shower dan medan magnet Bumi. Emisi koheren terutama terkait perubahan arus transversal dalam shower, bukan pancaran satu partikel yang berdiri sendiri (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah muatan partikel (C), v adalah kecepatan (m s⁻¹), B adalah induksi magnetik (T), dan F adalah gaya Lorentz (N); e = 1,602176634 × 10⁻¹⁹ C.</p>
  <h4>Rumus &amp; prosedur</h4><p>F = q(v × B); untuk v tegak lurus B, |F| = |q|vB. Langkah 1: pastikan v ⟂ B dan ubah semua besaran ke SI. Langkah 2: hitung |q|vB serta gunakan tanda q dan aturan tangan kanan untuk menentukan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Elektron dengan v = 0,99c dalam B = 50 μT tegak lurus arah gerak mengalami |F| = (1,602176634 × 10⁻¹⁹ C)(0,99 × 299792458 m s⁻¹)(50 × 10⁻⁶ T) = 2,377 × 10⁻¹⁵ N. Latihan: hitung gaya bila B menjadi 100 μT dengan v tetap. (Jawaban: 4,754 × 10⁻¹⁵ N.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada gaya dan arus transversal, tidak menghitung spektrum emisi shower secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar mekanisme pembanding pada 12B dan menyiapkan pembahasan pita frekuensi pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap gaya pada elektron dan positron searah, padahal tanda muatannya berlawanan.</p>
  </details>
  <details>
  <summary><h3>B. Mekanisme Askaryan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas emisi radio yang timbul dari kelebihan muatan negatif dalam shower yang berkembang di udara atau es.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung muatan berlebih dari jumlah partikel shower dan fraksi kelebihan muatannya.</p>
  <h4>Poin bahasan</h4><p>Kelebihan elektron terbentuk antara lain melalui hamburan elektron dari medium dan proses ionisasi, sehingga shower memiliki muatan bersih negatif. Perubahan distribusi muatan bersih itu menghasilkan emisi Askaryan yang dapat koheren pada panjang gelombang yang lebih besar daripada skala shower (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah partikel shower (tak berdimensi), f adalah fraksi kelebihan muatan negatif (tak berdimensi), e adalah muatan elementer (C), dan Q_ex adalah besar muatan berlebih (C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_ex = fNe. Langkah 1: tentukan N dan f sebagai bilangan tak berdimensi. Langkah 2: kalikan fN dengan e untuk memperoleh besar muatan dalam coulomb; tanda muatan bersihnya negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 1,00 × 10⁸ dan f = 0,20, Q_ex = (0,20)(1,00 × 10⁸)(1,602176634 × 10⁻¹⁹ C) = 3,204353268 × 10⁻¹² C, dengan muatan bersih bertanda negatif. Latihan: hitung besar Q_ex untuk N = 5,00 × 10⁷ dan f = 0,20. (Jawaban: 1,602176634 × 10⁻¹² C, bertanda negatif.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada asal muatan berlebih dan hubungan kuantitatifnya, tanpa membahas simulasi transport partikel dalam es.</p>
  <h4>Keterkaitan</h4><p>Subbab 12A membahas mekanisme geomagnetik yang berbeda, sedangkan 12C menerangkan pita frekuensi yang dapat memuat emisi radio shower.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memberi tanda positif pada muatan bersih Askaryan, padahal kelebihan muatan yang dibahas adalah elektron.</p>
  </details>
  <details>
  <summary><h3>C. Pita MHz dan duty cycle</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan penggunaan pita 30-80 MHz dan alasan deteksi radio dapat beroperasi dengan duty cycle mendekati 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah frekuensi dalam pita tersebut menjadi panjang gelombang dan membedakan duty cycle radio dari keterbatasan pengamatan optik.</p>
  <h4>Poin bahasan</h4><p>Pada pita 30-80 MHz, panjang gelombang berada pada orde beberapa meter hingga sekitar 10 m, sehingga emisi shower dapat terdeteksi melalui antena yang sesuai. Deteksi radio tidak bergantung pada langit gelap seperti fluoresensi optik, sehingga duty cycle dapat mendekati 100% ketika perangkat beroperasi dan kondisi gangguan radio memungkinkan (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>f adalah frekuensi (Hz), λ adalah panjang gelombang (m), c = 299792458 m s⁻¹ adalah laju cahaya vakum, dan duty cycle adalah fraksi waktu pengamatan yang tersedia.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = c/f; duty cycle = T_tersedia/T_total × 100%. Langkah 1: nyatakan f dalam Hz lalu hitung λ = c/f. Langkah 2: untuk duty cycle, bagi waktu tersedia dengan waktu total dan kalikan 100%.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada f = 50 MHz = 5,0 × 10⁷ Hz, λ = 299792458/(5,0 × 10⁷) = 5,99584916 m. Bila alat tersedia 99 jam dari 100 jam, duty cycle = 99/100 × 100% = 99%. Latihan: tentukan λ pada 60 MHz. (Jawaban: 4,9965409667 m.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas rentang frekuensi dan ketersediaan waktu pengamatan, bukan desain rangkaian penerima atau mitigasi rinci gangguan radio.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menghubungkan emisi pada 12A dan 12B dengan orientasi polarisasi yang dibahas pada 12D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut duty cycle radio tepat 100% tanpa memperhitungkan perawatan alat dan gangguan radio.</p>
  </details>
  <details>
  <summary><h3>D. Polarisasi sebagai penanda arah medan magnet</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan arah polarisasi emisi geomagnetik untuk mengaitkan geometri sinyal dengan arah shower dan medan magnet Bumi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan arah v × B untuk v dan B yang diberikan serta mengenali komponen medan yang menghasilkan polarisasi geomagnetik.</p>
  <h4>Poin bahasan</h4><p>Komponen polarisasi geomagnetik dominan berarah v × B, dengan v menunjuk arah gerak shower dan B arah medan magnet Bumi. Emisi Askaryan menambah komponen polarisasi yang radial terhadap sumbu shower, sehingga sinyal terukur dapat merupakan gabungan kedua komponen tersebut (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>v adalah vektor kecepatan shower (m s⁻¹), B adalah vektor induksi magnetik (T), dan E adalah vektor medan listrik gelombang radio (V m⁻¹); × menyatakan perkalian silang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah E_geo ∝ v × B. Langkah 1: nyatakan v dan B pada sumbu koordinat yang sama. Langkah 2: hitung perkalian silang dan normalkan hasilnya bila hanya arah polarisasi yang diperlukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk v̂ = (0, 0, 1) dan B = (30, 0, 40) μT, v̂ × B = (0, 30, 0) μT, sehingga arah polarisasi geomagnetik adalah +y. Latihan: bila komponen x B berubah menjadi 20 μT dan komponen lainnya tetap, tentukan arah v̂ × B. (Jawaban: +y.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi interpretasi pada arah polarisasi geomagnetik dan kontribusi Askaryan, bukan rekonstruksi tiga dimensi shower secara penuh.</p>
  <h4>Keterkaitan</h4><p>Subbab 12C memperkenalkan pita pengamatan, sedangkan 12E menerapkan informasi polarisasi dalam integrasi dengan detektor partikel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah membalik urutan perkalian silang menjadi B × v tanpa membalik arah hasilnya.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi antena radio dengan detektor partikel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas penggunaan bersama antena radio dan detektor partikel, termasuk contoh susunan seperti AERA dan pengembangan AugerPrime.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung tegangan terinduksi sederhana dari medan listrik radio dan tinggi efektif antena serta menjelaskan manfaat pencocokan waktu antarsistem.</p>
  <h4>Poin bahasan</h4><p>AERA merupakan susunan antena radio di Observatorio Pierre Auger yang beroperasi bersama detektor partikel, sedangkan AugerPrime mengembangkan pendekatan hibrida untuk memperkaya informasi shower. Pencocokan waktu dan lokasi kejadian radio dengan detektor partikel membantu menghubungkan sinyal radio dengan shower yang sama serta membandingkan observabelnya (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>V_ant adalah tegangan antena (V), h_eff adalah tinggi efektif antena (m), dan E adalah komponen medan listrik radio yang terproyeksi pada polarisasi antena (V m⁻¹).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_ant = h_eff E. Langkah 1: gunakan komponen E yang sejajar dengan respons polarisasi antena dan pastikan satuannya V m⁻¹. Langkah 2: kalikan dengan h_eff dalam meter untuk memperoleh tegangan dalam volt.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika h_eff = 0,50 m dan E = 2,0 μV m⁻¹, maka V_ant = (0,50 m)(2,0 × 10⁻⁶ V m⁻¹) = 1,0 μV. Latihan: hitung tegangan untuk h_eff = 0,40 m dan E = 5,0 μV m⁻¹. (Jawaban: 2,0 μV.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi integrasi pada prinsip pencocokan sinyal dan hubungan tegangan sederhana, bukan rancangan perangkat keras rinci atau algoritme rekonstruksi eksperimen.</p>
  <h4>Keterkaitan</h4><p>Subbab 12D membahas informasi arah dari polarisasi, sedangkan subbab ini menutup Bab 12 dengan penggabungan informasi radio dan partikel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengalikan tinggi efektif dengan besar medan total tanpa memproyeksikan medan pada respons polarisasi antena.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Simulasi Monte Carlo Shower Udara (CORSIKA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan shower udara dengan CORSIKA, pemilihan model hadronik, pengendalian biaya komputasi, pembentukan respons detektor, dan perbandingan simulasi dengan data, tanpa merinci analisis sumber astrofisika.</p>
  <details>
  <summary><h3>A. Arsitektur kode simulasi pelacakan jutaan partikel sekunder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada alur CORSIKA dari interaksi partikel primer hingga pencatatan partikel sekunder di permukaan, termasuk implikasi penyimpanan rekam jejak partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kebutuhan memori rekam jejak dari jumlah partikel tersimpan dan ukuran rekam tiap partikel.</p>
  <h4>Poin bahasan</h4><p>CORSIKA mengembangkan shower dengan memperbarui keadaan partikel, memilih proses interaksi atau peluruhan, lalu meneruskan partikel yang dihasilkan sampai kondisi penghentian terpenuhi. Perkiraan memori rekam jejak dasar adalah jumlah rekam dikalikan ukuran setiap rekam, belum termasuk struktur data dan keluaran program (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N ialah jumlah rekam partikel, tanpa satuan; b ialah ukuran satu rekam dalam byte; M ialah memori dalam byte; 1 byte = 8 bit.</p>
  <h4>Rumus &amp; prosedur</h4><p>M = N b. Langkah 1: tentukan N dan b dalam byte. Langkah 2: kalikan keduanya untuk memperoleh M, lalu bagi dengan 10^9 untuk menyatakan GB desimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 10^7 rekam dan b = 64 byte, M = 10^7 × 64 = 640.000.000 byte = 0,64 GB desimal. Jawaban: kebutuhan dasar 0,64 GB. Latihan: berapa memori untuk 2 × 10^6 rekam berukuran 80 byte? (Jawaban: 160.000.000 byte = 0,16 GB.)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada arsitektur pelacakan dan estimasi rekam dasar, bukan optimasi kode tingkat sumber atau analisis pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 13B yang menentukan model interaksi untuk proses yang dilacak.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran rekam partikel sebagai seluruh pemakaian memori mengabaikan indeks, tumpukan antrean, dan buffer keluaran.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan model interaksi hadronik energi tinggi (EPOS, QGSJET, Sibyll)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan dan pencatatan versi model EPOS, QGSJET, atau Sibyll agar prediksi shower dapat dibandingkan secara terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang interaksi hadronik dari penampang lintang yang diberikan dan mengidentifikasi parameter model yang perlu dicatat.</p>
  <h4>Poin bahasan</h4><p>Model EPOS, QGSJET, dan Sibyll memberi deskripsi berbeda untuk interaksi hadronik energi tinggi, sehingga pilihan model perlu dinyatakan bersama versi dan pengaturan simulasi. Panjang interaksi kolom dapat dihitung dari penampang lintang dan massa molar efektif udara sebagai pemeriksaan skala, bukan sebagai pengganti seluruh model shower (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>λ ialah panjang interaksi dalam g cm^-2; A ialah massa molar efektif dalam g mol^-1; N_A = 6,02214076 × 10^23 mol^-1; σ ialah penampang lintang dalam cm^2; 1 mb = 10^-27 cm^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>λ = A/(N_A σ). Langkah 1: ubah σ ke cm^2 dan tetapkan A dalam g mol^-1. Langkah 2: hitung A/(N_A σ) untuk memperoleh λ dalam g cm^-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan A = 14,5 g mol^-1 dan σ = 500 mb = 5,00 × 10^-25 cm^2, λ = 14,5/(6,02214076 × 10^23 × 5,00 × 10^-25) = 48,16 g cm^-2. Jawaban: λ ≈ 48,2 g cm^-2. Latihan: hitung λ untuk σ = 400 mb dengan A sama. (Jawaban: 60,20 g cm^-2.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pemilihan model dan skala panjang interaksi, bukan perumusan internal model atau detail astrofisika sumber Buku 09, serta tidak membahas pencitraan teleskop astronomi optik.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 13A dan menyediakan pilihan fisika interaksi yang digunakan pada 13C.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil EPOS, QGSJET, dan Sibyll tanpa menyamakan energi primer, komposisi primer, atmosfer, dan pengaturan simulasi membuat selisih model bercampur dengan perubahan kondisi simulasi.</p>
  </details>
  <details>
  <summary><h3>C. Teknik thinning untuk menghemat memori pada energi 10^20 eV</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada thinning berbobot untuk mengurangi jumlah partikel yang dilacak pada shower berenergi sangat tinggi tanpa menafsirkan partikel terpilih sebagai seluruh populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan bobot representasi dari peluang pemilihan thinning dan menghitung kontribusi berbobot pada estimasi jumlah partikel.</p>
  <h4>Poin bahasan</h4><p>Thinning menyimpan sampel partikel yang dipilih secara probabilistik dan memberi bobot agar besaran rata-rata dapat mewakili populasi yang tidak dilacak satu per satu. Besar thinning perlu dicatat karena sampel lebih jarang dapat meningkatkan fluktuasi statistik dan artefak lokal (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>p ialah peluang partikel terpilih, tanpa satuan; w ialah bobot representasi, tanpa satuan; n_s ialah jumlah partikel terpilih; N_hat ialah estimasi jumlah populasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>w = 1/p dan N_hat = Σw_i. Langkah 1: tentukan p dan hitung bobot w untuk tiap partikel terpilih. Langkah 2: jumlahkan bobot partikel terpilih untuk memperoleh estimasi populasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika p = 10^-3 dan satu partikel terpilih, bobotnya w = 1/(10^-3) = 1000, sehingga estimasi populasi yang diwakilinya 1000 partikel. Jawaban: bobot 1000. Latihan: jika p = 0,02, berapa bobotnya? (Jawaban: 50.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip bobot thinning, bukan konfigurasi rinci setiap versi CORSIKA atau detail astrofisika sumber Buku 09, dan tidak membahas pencitraan teleskop astronomi optik.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 13B dan mendukung penyusunan sampel masukan untuk respons detektor pada 13D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan partikel terpilih tanpa bobot akan meremehkan populasi ketika peluang pemilihannya lebih kecil dari satu.</p>
  </details>
  <details>
  <summary><h3>D. Pembangkitan tabel simulasi respons detektor (Geant4/Offline)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembentukan tabel respons dari simulasi partikel yang melewati geometri detektor, termasuk pencatatan kondisi geometri dan kalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi deteksi dan ketidakpastian binomial dari jumlah kejadian yang disimulasikan.</p>
  <h4>Poin bahasan</h4><p>Geant4 dapat digunakan untuk memodelkan transport partikel dan deposisi energi pada geometri detektor, sedangkan kerangka Offline dapat mengolah simulasi dan rekonstruksi sesuai konfigurasi eksperimen. Tabel respons harus mengaitkan masukan simulasi, keluaran terukur, seleksi, dan versi konfigurasi agar efisiensi dapat ditafsirkan ulang (Knoll, 2010, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>N_gen ialah jumlah kejadian yang ditembakkan ke detektor; N_det ialah jumlah kejadian yang lolos kriteria deteksi; ε ialah efisiensi tanpa satuan; σ_ε ialah ketidakpastian baku binomial.</p>
  <h4>Rumus &amp; prosedur</h4><p>ε = N_det/N_gen dan σ_ε = √[ε(1−ε)/N_gen]. Langkah 1: hitung ε dari jumlah kejadian terdeteksi dibagi jumlah kejadian yang dibangkitkan. Langkah 2: masukkan ε dan N_gen ke rumus untuk memperoleh σ_ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N_gen = 1000 dan N_det = 720, ε = 720/1000 = 0,720; σ_ε = √(0,720 × 0,280/1000) = 0,01420. Jawaban: ε = 72,0% ± 1,42 poin persentase sebagai ketidakpastian baku. Latihan: jika N_gen = 400 dan N_det = 300, hitung ε. (Jawaban: 0,750 atau 75,0%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini dibatasi pada respons dan efisiensi detektor, bukan validasi semua sistem elektronik atau detail astrofisika sumber Buku 09, serta tidak membahas pencitraan teleskop astronomi optik.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 13C dan menghasilkan respons simulasi yang diuji terhadap data pada 13E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan N_det/N_gen dengan efisiensi fisik tanpa menerapkan seleksi, ambang, dan rentang energi yang sama pada sampel simulasi dan definisi pengukuran eksperimen dapat menghasilkan respons yang tidak sebanding.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan distribusi simulasi terhadap data eksperimen nyata</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan bin distribusi simulasi dan data dengan memperhitungkan normalisasi serta ketidakpastian statistik yang dinyatakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung statistik chi-kuadrat sederhana untuk data dan prediksi pada bin independen dengan ketidakpastian yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Distribusi simulasi perlu dibandingkan dengan data pada definisi observabel, bin, seleksi, dan normalisasi yang sama; perbedaan tidak otomatis menunjukkan kegagalan model sebelum ketidakpastian diperhitungkan. Untuk bin dengan ketidakpastian Gaussian yang diketahui, chi-kuadrat menjumlahkan kuadrat residu yang dinormalisasi oleh variansnya (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>O_i ialah hitungan observasi pada bin i; E_i ialah prediksi; σ_i ialah ketidakpastian baku bin i dalam satuan hitungan; χ² ialah statistik chi-kuadrat tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>χ² = Σ_i[(O_i−E_i)/σ_i]^2. Langkah 1: hitung residu O_i−E_i pada setiap bin dan bagi dengan σ_i. Langkah 2: kuadratkan hasil tiap bin, lalu jumlahkan untuk memperoleh χ².</p>
  <h4>Contoh &amp; latihan</h4><p>Dua bin memiliki O = (100, 120), E = (110, 110), dan σ = (10, 10). Maka χ² = [(100−110)/10]^2 + [(120−110)/10]^2 = 1 + 1 = 2. Jawaban: χ² = 2. Latihan: untuk satu bin O = 54, E = 50, σ = 2, hitung χ². (Jawaban: 4.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi perbandingan pada statistik hitungan berbinned dengan ketidakpastian yang dinyatakan, bukan inferensi sumber astrofisika Buku 09 atau pencitraan teleskop astronomi optik.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup urutan 13A sampai 13D dengan menguji distribusi hasil simulasi dan respons terhadap data eksperimen.</p>
  <h4>Kesalahan umum</h4><p>Menghitung chi-kuadrat dengan σ_i yang tidak mencakup definisi ketidakpastian yang dipakai, atau mengabaikan korelasi antarbin, dapat membuat kecocokan tampak lebih baik atau lebih buruk daripada semestinya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Statistik Pemicuan (Trigger) dan Efisiensi Detektor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada keputusan pemicuan stasiun dan array, efisiensi deteksi, paparan geometris, serta pengendalian derau muon untuk kisi permukaan berjarak 1,5 km.</p>
  <details>
  <summary><h3>A. Pemicuan lokal T1/T2 di stasiun dan pemicuan array T3</h3></summary>
  <p><strong>Catatan:</strong> Uraikan alur dari keputusan lokal berbasis sinyal tiap stasiun hingga keputusan array yang menggabungkan waktu dan posisi stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan T1, T2, dan T3 serta menghitung jumlah stasiun yang memenuhi syarat koinsidensi dalam satu jendela waktu.</p>
  <h4>Poin bahasan</h4><p>T1 dapat dipahami sebagai seleksi awal sinyal lokal, T2 sebagai seleksi lokal lanjutan, dan T3 sebagai penerimaan peristiwa array berdasarkan koinsidensi ant stasiun. Untuk tiga stasiun dengan waktu tiba t1, t2, dan t3, syarat koinsidensi dapat dinyatakan max(ti) − min(ti) ≤ Δt (Knoll, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>T1 dan T2 adalah tingkat pemicuan lokal; T3 adalah pemicuan array; ti adalah waktu tiba sinyal stasiun ke-i dalam sekon (s); Δt adalah lebar jendela koinsidensi dalam sekon (s); N adalah jumlah stasiun yang lolos syarat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat koinsidensi: max(ti) − min(ti) ≤ Δt. Langkah 1: tentukan waktu tiba setiap stasiun dan urutkan nilainya. Langkah 2: kurangi waktu terkecil dari waktu terbesar, lalu bandingkan hasilnya dengan Δt.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga stasiun mencatat 12,0 μs, 14,5 μs, dan 16,0 μs dengan Δt = 5,0 μs; rentang waktunya 16,0 − 12,0 = 4,0 μs, sehingga syarat koinsidensi terpenuhi dan T3 menerima peristiwa. Latihan: jika waktu tiba 8,0 μs, 11,0 μs, dan 14,0 μs dengan Δt = 5,0 μs, apakah syarat terpenuhi? (Jawaban: tidak, karena rentangnya 6,0 μs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas logika pemicuan dan waktu koinsidensi, bukan rekonstruksi arah atau energi shower secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab 14A menjadi dasar bagi 14B karena efisiensi penuh bergantung pada lolosnya sinyal melalui seleksi lokal dan array.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap semua sinyal yang lolos T2 otomatis menjadi peristiwa T3 tanpa menguji koinsidensi ant stasiun.</p>
  </details>
  <details>
  <summary><h3>B. Ambang energi efisiensi penuh kisi 1,5 km</h3></summary>
  <p><strong>Catatan:</strong> Bahas penentuan energi saat efisiensi pemicuan array mendekati plateau dengan mempertimbangkan jarak kisi, geometri inti shower, dan variasi respons detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung efisiensi dari jumlah peristiwa terpicu terhadap jumlah peristiwa yang diuji serta mengidentifikasi ambang operasional berdasarkan kriteria efisiensi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Efisiensi pemicuan pada energi E dihitung sebagai ε(E) = Nlolos(E)/Nuji(E), dengan syarat sampel pembanding dan definisi peristiwa lolos dinyatakan secara konsisten. Nilai ambang energi tidak dapat ditetapkan hanya dari jarak kisi 1,5 km, melainkan perlu kurva efisiensi hasil simulasi yang tervalidasi atau pengukuran (Knoll, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi primer dalam elektronvolt (eV); ε adalah efisiensi tak berdimensi; Nlolos adalah jumlah peristiwa yang lolos pemicuan; Nuji adalah jumlah peristiwa pembanding; kisi 1,5 km berarti jarak nominal ant stasiun sebesar 1,5 km.</p>
  <h4>Rumus &amp; prosedur</h4><p>Efisiensi: ε = Nlolos/Nuji. Langkah 1: hitung rasio jumlah peristiwa lolos terhadap jumlah peristiwa yang diuji pada tiap bin energi. Langkah 2: tetapkan ambang sesuai kriteria yang diumumkan, misalnya energi terendah dengan ε ≥ 0,95 pada bin-bin energi di atasnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam sampel ilustratif terukur pada suatu bin energi, 950 dari 1.000 peristiwa lolos, sehingga ε = 950/1.000 = 0,950 = 95,0%; bin itu memenuhi kriteria 95% jika efisiensi bin-bin energi yang lebih tinggi juga tetap sedikitnya 95%. Latihan: jika 980 dari 1.000 peristiwa lolos, berapa efisiensinya? (Jawaban: 98,0%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas efisiensi pemicuan kisi permukaan dan tidak menetapkan satu ambang energi universal untuk semua konfigurasi atau kondisi operasi.</p>
  <h4>Keterkaitan</h4><p>Subbab 14B menggunakan definisi pemicuan dari 14A dan menyediakan efisiensi yang diperlukan untuk penafsiran bukaan pada 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menyebut energi sebagai ambang efisiensi penuh hanya berdasarkan jarak kisi tanpa menunjukkan kurva efisiensi dan kriteria plateau.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan bukaan (aperture/exposure) dalam km^2 sr tahun</h3></summary>
  <p><strong>Catatan:</strong> Jelaskan hubungan antara luas efektif, penerimaan sudut, efisiensi, dan lama operasi dalam penghitungan paparan array.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung bukaan geometris untuk luas datar dengan batas sudut zenit tertentu serta membedakannya dari paparan yang telah dikalikan efisiensi dan waktu operasi.</p>
  <h4>Poin bahasan</h4><p>Untuk permukaan datar horizontal dengan penerimaan azimut penuh dan sudut zenit 0 ≤ θ ≤ θmaks, bukaan geometris adalah AΩ = Aπ sin²θmaks. Paparan selama waktu operasi T dengan efisiensi rata-rata ε konstan adalah X = AΩ εT, dengan satuan km² sr tahun jika A dinyatakan dalam km² dan T dalam tahun (Knoll, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah luas datar dalam kilometer persegi (km²); Ω adalah sudut ruang dalam steradian (sr); θ adalah sudut zenit; θmaks adalah batas sudut zenit; T adalah waktu operasi dalam tahun; ε adalah efisiensi tak berdimensi; X adalah paparan dalam km² sr tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>AΩ = Aπ sin²θmaks dan X = AΩ εT. Langkah 1: hitung bukaan geometris dari A dan θmaks. Langkah 2: kalikan AΩ dengan ε dan T untuk memperoleh paparan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 1.000 km², θmaks = 60°, ε = 1, dan T = 1 tahun, AΩ = 1.000π sin²60° = 1.000π × 0,75 = 2.356,194490192345 km² sr; paparan X = 2.356,194490192345 km² sr tahun. Latihan: jika efisiensi 0,80 pada kondisi lain tetap sama, berapa X? (Jawaban: 1.884,955592153876 km² sr tahun.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menghitung bukaan untuk permukaan datar dengan penerimaan azimut penuh dan tidak membahas koreksi variasi spasial atau waktu yang memerlukan integrasi rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab 14C memakai efisiensi yang diperkenalkan di 14B dan menjadi acuan geometris bagi pembahasan proyeksi pada 14E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai Aπ tanpa faktor sin²θmaks meskipun penerimaan dibatasi pada sudut zenit kurang dari 90°.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan pemicuan palsu akibat derau muon latar acak</h3></summary>
  <p><strong>Catatan:</strong> Bahas peluang koinsidensi palsu dari muon latar dan cara menekan kontribusinya melalui batas muatan, jendela waktu, serta syarat multipel stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang sedikitnya satu kejadian latar dalam jendela waktu dan menilai dampak memperkecil jendela tersebut terhadap laju pemicu palsu.</p>
  <h4>Poin bahasan</h4><p>Jika kejadian latar mengikuti proses Poisson dengan laju r, peluang sedikitnya satu kejadian dalam jendela Δt adalah P(≥1) = 1 − exp(−rΔt). Pemicuan palsu dapat ditekan dengan memperkecil Δt yang masih sesuai resolusi waktu shower dan meminta koinsidensi spasial ant stasiun, bukan hanya satu pulsa lokal (Knoll, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>r adalah laju kejadian latar dalam sekon pangkat −1 (s⁻¹); Δt adalah durasi jendela dalam sekon (s); P(≥1) adalah peluang tak berdimensi sedikitnya satu kejadian latar; exp adalah fungsi eksponensial.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(≥1) = 1 − exp(−rΔt). Langkah 1: ubah r dan Δt ke satuan yang konsisten, lalu hitung rΔt. Langkah 2: hitung 1 − exp(−rΔt) sebagai peluang kejadian latar dalam jendela.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = 2.000 s⁻¹ dan Δt = 10 μs = 10⁻⁵ s, rΔt = 0,02 dan P(≥1) = 1 − exp(−0,02) = 0,0198013266932447, atau sekitar 1,98013%. Latihan: untuk r yang sama dan Δt = 5 μs, berapa peluangnya? (Jawaban: 1 − exp(−0,01) = 0,0099501662508319, atau sekitar 0,99502%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas peluang latar Poisson dan syarat pemicuan, bukan pemodelan lengkap korelasi muon dalam shower.</p>
  <h4>Keterkaitan</h4><p>Subbab 14D menerapkan jendela koinsidensi yang diperkenalkan pada 14A dan mendukung estimasi efisiensi serta paparan pada 14B dan 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai pendekatan P ≈ rΔt saat rΔt tidak cukup kecil tanpa memeriksa selisihnya dari rumus Poisson eksak.</p>
  </details>
  <details>
  <summary><h3>E. Dampak sudut zenit besar (inclined showers) pada proyeksi luas</h3></summary>
  <p><strong>Catatan:</strong> Uraikan bagaimana kenaikan sudut zenit mengubah proyeksi luas bidang horizontal dan mengapa faktor geometri tidak boleh dicampur dengan efisiensi detektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung proyeksi luas untuk sudut zenit tertentu dan menerapkan faktor proyeksi yang sesuai pada penerimaan bidang datar.</p>
  <h4>Poin bahasan</h4><p>Untuk bidang datar horizontal yang dilalui berkas dengan sudut zenit θ, luas proyeksi terhadap arah berkas adalah Aproj = A cosθ. Saat θ membesar, proyeksi luas untuk arah tetap mengecil, sedangkan bukaan terintegrasi hingga θmaks harus dihitung dengan integrasi sudut yang menghasilkan Aπ sin²θmaks (Knoll, 2010, Ch. 6).</p>
  <h4>Definisi &amp; notasi</h4><p>A adalah luas bidang horizontal dalam km²; Aproj adalah luas proyeksi tegak lurus arah datang dalam km²; θ adalah sudut zenit dalam derajat atau radian; cosθ adalah faktor proyeksi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproj = A cosθ. Langkah 1: pastikan θ diukur dari garis vertikal terhadap bidang horizontal. Langkah 2: kalikan luas A dengan cosθ untuk memperoleh luas proyeksi pada arah shower.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 100 km² dan θ = 60°, cos60° = 0,5 sehingga Aproj = 100 × 0,5 = 50 km². Latihan: jika A = 100 km² dan θ = 70°, berapa Aproj? (Jawaban: 100 cos70° = 34,2020143325669 km².)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas proyeksi geometris shower miring pada permukaan datar, bukan transportasi partikel dalam atmosfer atau rekonstruksi detail shower.</p>
  <h4>Keterkaitan</h4><p>Subbab 14E melengkapi bukaan terintegrasi pada 14C dengan faktor proyeksi untuk arah tertentu dan menggunakan definisi sudut dari pembahasan pemicuan 14A.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menggunakan A sinθ ketika θ didefinisikan sebagai sudut zenit dari vertikal, padahal proyeksi bidang horizontal memakai A cosθ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus Terhitung: Analisis Satu Event Hibrida 10^19 eV</h2></summary>
<p><strong>Catatan:</strong> Bab ini menelusuri satu contoh sintetis event hibrida dengan data yang dinyatakan eksplisit, dari rekonstruksi arah lima stasiun sampai pelaporan energi, komposisi, dan ketidakpastian.</p>
  <details>
  <summary><h3>A. Membaca waktu tiba 5 stasiun SD untuk sudut zenit dan azimut</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merekonstruksi arah shower dari waktu tiba pada lima stasiun permukaan dengan asumsi muka shower datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperoleh sudut zenit 30,0° dan azimut 60,0° dari koordinat serta waktu tiba sintetis yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk muka shower datar, gradien waktu pada arah timur dan utara masing-masing adalah sinθ sinφ/c dan sinθ cosφ/c, dengan φ diukur searah jarum jam dari utara. Koordinat stasiun harus dinyatakan dalam meter dan waktu tiba dikoreksi terhadap offset jam sebelum pencocokan bidang dilakukan (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>θ adalah sudut zenit dalam derajat; φ adalah azimut searah jarum jam dari utara dalam derajat; c = 299 792 458 m s⁻¹; x dan y adalah koordinat timur dan utara dalam meter; t adalah waktu tiba dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>t(x,y)=t₀+(x sinθ sinφ+y sinθ cosφ)/c. Langkah 1: cocokkan bidang t=t₀+pₓx+pᵧy pada lima waktu tiba untuk memperoleh pₓ dan pᵧ. Langkah 2: hitung θ=arcsin(c√(pₓ²+pᵧ²)) dan φ=atan2(pₓ,pᵧ).</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan stasiun pada (x,y)=(0,0), (1000,0), (0,1000), (1000,1000), dan (500,500) m dengan waktu relatif 0,000; 1,445; 0,834; 2,279; dan 1,139 μs. Pencocokan memberi pₓ≈1,444×10⁻⁹ s m⁻¹ dan pᵧ≈8,340×10⁻¹⁰ s m⁻¹, sehingga θ≈30,0° dan φ≈60,0°. Latihan: jika pₓ=0 dan pᵧ=1,668×10⁻⁹ s m⁻¹, tentukan arah. (Jawaban: θ≈30,0°, φ=0,0°.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada rekonstruksi arah dari waktu tiba stasiun permukaan dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 15A menetapkan arah yang dipakai untuk koreksi sudut pada 15C dan menjadi masukan geometri bagi 15E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan atan2(pᵧ,pₓ) tanpa menyesuaikan konvensi azimut yang diukur dari utara menukar arah timur dan utara.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung X_max dan E_0 dari profil Gaisser-Hillas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai parameterisasi Gaisser-Hillas untuk mengambil kedalaman maksimum shower dan menghubungkan integral profil deposisi energi dengan energi primer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi X_max dari parameter hasil fit dan menghitung E₀ setelah koreksi energi tak tampak pada contoh numerik.</p>
  <h4>Poin bahasan</h4><p>Bentuk Gaisser-Hillas memparameterkan perkembangan longitudinal shower dengan kedalaman atmosfer X, kedalaman awal X₀, skala λ, dan ukuran maksimum N_max. Untuk profil deposisi energi, integral dE/dX terhadap X memberi energi kalorimetrik, yang kemudian dikoreksi atas energi tak tampak dengan faktor yang ditentukan analisis (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah kedalaman atmosfer dalam g cm⁻²; X₀ dan X_max dalam g cm⁻²; λ dalam g cm⁻²; N_max adalah ukuran maksimum shower; E_cal adalah energi kalorimetrik dalam eV; f_inv adalah fraksi energi tak tampak; E₀ adalah energi primer dalam eV.</p>
  <h4>Rumus &amp; prosedur</h4><p>N(X)=N_max[(X−X₀)/(X_max−X₀)]^((X_max−X₀)/λ) exp[(X_max−X)/λ], untuk X lebih besar dari X₀; E₀=E_cal/(1−f_inv). Langkah 1: fit profil untuk memperoleh X_max dan integralkan profil deposisi energi guna memperoleh E_cal. Langkah 2: masukkan f_inv dan hitung E₀ dengan persamaan koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan fit memberi X₀=−100 g cm⁻², λ=70 g cm⁻², dan X_max=750 g cm⁻²; integral profil deposisi energi terukur adalah E_cal=8,00×10¹⁸ eV dan fraksi tak tampak f_inv=0,10. Maka X_max=750 g cm⁻² dan E₀=8,00×10¹⁸/(1−0,10)=8,89×10¹⁸ eV. Latihan: untuk E_cal=9,00×10¹⁸ eV dan f_inv=0,10, hitung E₀. (Jawaban: 1,00×10¹⁹ eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada fit profil longitudinal dan koreksi energi tak tampak, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 15B menyediakan estimasi energi kalorimetrik untuk dibandingkan dengan estimasi permukaan pada 15C, sedangkan 15D memakai X_max hasil fit.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi kalorimetrik dengan energi primer tanpa menerapkan koreksi energi tak tampak akan merendahkan E₀.</p>
  </details>
  <details>
  <summary><h3>C. Mengevaluasi S(1000) dan mengonversi ke energi via kurva kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah sinyal permukaan pada jarak acuan menjadi energi menggunakan koreksi atenuasi dan kurva kalibrasi yang dinyatakan untuk contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung S₃₈ dari S(1000) dan memperoleh energi dengan parameter kalibrasi contoh tanpa mencampur satuan sinyal.</p>
  <h4>Poin bahasan</h4><p>S(1000) adalah sinyal pada jarak 1000 m dari sumbu shower, lazim dinyatakan dalam vertical-equivalent muon (VEM). Kurva kalibrasi energi permukaan harus ditetapkan dari kalibrasi hibrida; parameter numerik pada contoh berikut bersifat ilustratif, bukan konstanta universal (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>S(1000) dan S₃₈ adalah sinyal dalam VEM; θ adalah sudut zenit dalam derajat; C adalah koefisien koreksi tanpa satuan; S_ref=38°; E dalam eV; A dan B adalah parameter kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>S₃₈=S(1000)/[1+C(cos²θ−cos²38°)]; E=A(S₃₈/VEM)^B. Langkah 1: koreksi S(1000) ke sudut acuan 38° dengan persamaan pertama. Langkah 2: masukkan S₃₈, A=1,49×10¹⁷ eV, dan B=1,08 ke kurva ilustratif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S(1000)=45,0 VEM, θ=30,0°, dan C=1,20, faktor penyebut adalah 1+1,20(0,750000−0,620536)=1,155357; maka S₃₈=38,95 VEM. Dengan A=1,49×10¹⁷ eV dan B=1,08, E=1,49×10¹⁷×38,95^1,08≈7,80×10¹⁸ eV. Latihan: jika S₃₈=10,0 VEM dengan kalibrasi sama, hitung E. (Jawaban: 1,79×10¹⁸ eV.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada sinyal permukaan, koreksi sudut, dan kurva kalibrasi ilustratif, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 15C memakai arah dari 15A untuk koreksi atenuasi, lalu estimasi energinya dibandingkan dengan hasil 15B dan ketidakpastian 15E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan S(1000) mentah ke kurva yang dikalibrasi untuk S₃₈ mengabaikan koreksi sudut dan menghasilkan estimasi energi yang bias.</p>
  </details>
  <details>
  <summary><h3>D. Menilai kemungkinan primer proton vs besi dari X_max</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan X_max terukur dengan distribusi prediksi proton dan besi sambil mempertahankan ketergantungan pada model interaksi hadron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung rasio likelihood proton terhadap besi untuk nilai X_max dan parameter distribusi yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada energi sama, proton umumnya menghasilkan X_max rata-rata lebih dalam daripada inti besi, tetapi fluktuasi shower membuat distribusi keduanya saling tumpang tindih. Penilaian komposisi memerlukan prediksi model hadronik dan ketidakpastian pengukuran, sehingga satu nilai X_max bukan identifikasi pasti spesies primer (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_obs adalah X_max terukur dalam g cm⁻²; μ_p dan μ_Fe adalah nilai rata-rata model untuk proton dan besi dalam g cm⁻²; σ adalah lebar gabungan distribusi dan galat pengukuran dalam g cm⁻²; L adalah likelihood.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ilustrasi Gaussian dengan σ sama, L_i∝exp[−(X_obs−μ_i)²/(2σ²)] dan L_p/L_Fe=exp{[(X_obs−μ_Fe)²−(X_obs−μ_p)²]/(2σ²)}. Langkah 1: tetapkan X_obs, μ, dan σ dari contoh model beserta galat. Langkah 2: hitung kedua deviasi kuadrat dan evaluasi rasio likelihood.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil X_obs=750 g cm⁻², μ_p=800 g cm⁻², μ_Fe=700 g cm⁻², dan σ=60 g cm⁻² sebagai parameter ilustratif. Kedua deviasi bernilai 50 g cm⁻², sehingga L_p/L_Fe=exp[(2500−2500)/7200]=1,00; data contoh tidak memihak salah satu hipotesis. Latihan: dengan parameter sama, hitung rasio jika X_obs=780 g cm⁻². (Jawaban: exp(3000/7200)≈1,52, sehingga likelihood proton lebih besar.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada perbandingan likelihood X_max proton dan besi, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 15D menggunakan X_max dari 15B dan ketidakpastian pengukuran yang dihitung secara menyeluruh pada 15E.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan X_max tunggal sebagai bukti pasti proton atau besi mengabaikan fluktuasi shower, galat detektor, dan ketergantungan model.</p>
  </details>
  <details>
  <summary><h3>E. Menghitung ketidakpastian energi dan sudut akhir event</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggabungkan komponen galat energi secara kuadratur dan menghitung ketidakpastian sudut dari resolusi waktu serta panjang garis dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melaporkan energi beserta galat relatif dan sudut beserta galat dalam derajat dari komponen yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Komponen ketidakpastian independen pada energi dapat dijumlahkan dalam kuadratur, sedangkan korelasi antarkomponen harus dipertahankan bila diketahui. Untuk estimasi arah sederhana, galat beda waktu pada garis dasar L memberi skala galat sudut yang bergantung pada cosθ (Knoll, 2010, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>δE/E adalah ketidakpastian relatif energi; δS/S, δA/A, dan δθ adalah komponen relatif dalam contoh; σ_t adalah resolusi waktu dalam sekon; L adalah panjang garis dasar dalam meter; δθ_dir adalah galat arah dalam radian atau derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>δE/E=√[(δS/S)²+(δA/A)²+δθ²]; δθ_dir≈cσ_t/(L cosθ). Langkah 1: hitung akar jumlah kuadrat komponen energi. Langkah 2: gunakan σ_t, L, dan θ hasil rekonstruksi untuk memperoleh galat arah, lalu ubah radian ke derajat dengan mengalikan 180/π.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk energi 7,80×10¹⁸ eV dengan galat relatif sinyal 12%, kalibrasi 8%, dan sudut 5%, δE/E=√(0,12²+0,08²+0,05²)=0,153623, sehingga δE≈1,20×10¹⁸ eV dan hasilnya (7,80±1,20)×10¹⁸ eV. Dengan σ_t=10 ns, L=1000 m, θ=30,0°, dan c=299 792 458 m s⁻¹, δθ_dir≈0,003462 rad=0,198°. Latihan: hitung galat energi untuk komponen 10%, 5%, dan 5%. (Jawaban: 12,25%.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada propagasi galat energi dan galat arah event, tanpa membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab 15E merangkum ketidakpastian hasil 15A dan 15C serta galat X_max yang relevan bagi interpretasi 15D.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan galat relatif independen secara linear, alih-alih dalam kuadratur, melebihkan ketidakpastian gabungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Eksperimen dan Analisis EAS</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada lima kekeliruan kuantitatif dalam rekonstruksi geometri, energi, skala lateral, resolusi arah, dan paparan detektor EAS, tanpa membahas pencitraan teleskop astronomi optik atau detail astrofisika sumber Buku 09.</p>
  <details>
  <summary><h3>A. Mengabaikan efek sudut zenit miring pada slant depth X</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan kedalaman atmosfer vertikal dari kedalaman yang dilalui shower miring serta mengenali batas pendekatan atmosfer datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kedalaman lintasan pada sudut zenit tertentu dan menyatakan kapan pendekatan secan tidak memadai.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan atmosfer datar, slant depth meningkat terhadap kedalaman vertikal sebagai faktor sec θ, dengan θ diukur dari vertikal lokal. Pada sudut besar, kelengkungan bumi dan perubahan profil atmosfer membuat pendekatan ini tidak memadai sehingga diperlukan integrasi lintasan pada atmosfer berlapis atau model atmosfer yang sesuai (Gaisser et al., 2016, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>X adalah slant depth dalam kg m⁻² (sering dilaporkan sebagai g cm⁻²), Xv adalah kedalaman vertikal dalam satuan yang sama, dan θ adalah sudut zenit dalam derajat atau radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>X(θ) = Xv sec θ = Xv/cos θ. Langkah 1: hitung cos θ dari sudut zenit. Langkah 2: bagi Xv dengan cos θ untuk memperoleh X pada pendekatan atmosfer datar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Xv = 800 g cm⁻² dan θ = 60°, cos θ = 0,5 sehingga X = 800/0,5 = 1.600 g cm⁻²; jadi lintasan miring memiliki kedalaman dua kali kedalaman vertikal. Latihan: jika Xv = 700 g cm⁻² dan θ = 45°, hitung X (Jawaban: 989,95 g cm⁻²).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas koreksi geometris kedalaman lintasan, bukan rekonstruksi profil atmosfer lengkap atau simulasi transport partikel.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi 16A dan mendahului 16B tentang perbedaan energi elektromagnetik teramati dan energi total primer.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan X = Xv pada θ bukan nol mengabaikan lintasan atmosfer yang lebih panjang dan menghasilkan estimasi tahap perkembangan shower yang keliru.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan energi elektromagnetik teramati dengan energi total primer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah memisahkan energi yang terukur pada komponen elektromagnetik dari energi primer yang juga dibawa komponen tak teramati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan faktor koreksi energi tak teramati dan menghitung energi primer dari energi kalorimetrik elektromagnetik.</p>
  <h4>Poin bahasan</h4><p>Energi kalorimetrik shower yang disimpulkan dari komponen elektromagnetik tidak otomatis sama dengan energi primer karena neutrino dan muon dapat membawa energi yang tidak tercakup dalam pengukuran tersebut. Koreksi energi tak teramati bergantung pada model shower dan komposisi primer, sehingga faktor koreksi harus dinyatakan sebagai asumsi analisis, bukan konstanta universal (Gaisser et al., 2016, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Eem adalah energi elektromagnetik teramati dalam joule atau eV, E0 adalah energi total primer dalam joule atau eV, dan fmiss adalah fraksi energi primer yang tidak teramati, tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>E0 = Eem/(1 − fmiss). Langkah 1: hitung fraksi teramati 1 − fmiss. Langkah 2: bagi Eem dengan fraksi teramati untuk memperoleh E0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Eem = 8,0 × 10¹⁸ eV dan fmiss = 0,10, maka E0 = (8,0 × 10¹⁸)/0,90 = 8,89 × 10¹⁸ eV setelah pembulatan tiga angka signifikan. Latihan: untuk Eem = 6,0 × 10¹⁸ eV dan fmiss = 0,20, hitung E0 (Jawaban: 7,5 × 10¹⁸ eV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas koreksi energi tak teramati dalam rekonstruksi shower, bukan penentuan komposisi primer secara rinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini adalah 16B, berada setelah 16A dan sebelum 16C tentang jari-jari Molière pada ketinggian detektor.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan Eem sebagai E0 tanpa koreksi fmiss menyebabkan energi primer terestimasi terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>C. Menggunakan jari-jari Molière permukaan laut di ketinggian gunung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah pengaruh kerapatan udara setempat terhadap skala lateral shower dan jari-jari Molière.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan jari-jari Molière berdasarkan kerapatan udara lokal dengan menjaga kedalaman radiasi dan energi kritis tetap pada asumsi yang dinyatakan.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan udara setempat, jari-jari Molière adalah panjang lateral yang berbanding terbalik dengan kerapatan massa udara, sehingga nilainya membesar ketika kerapatan berkurang. Nilai permukaan laut tidak dapat dipindahkan begitu saja ke lokasi gunung; perbandingan harus memakai kerapatan lokal dan asumsi material yang sama (Gaisser et al., 2016, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>rM adalah jari-jari Molière dalam meter, X0 adalah panjang radiasi dalam kg m⁻², Es adalah skala energi hamburan dalam eV, Ec adalah energi kritis dalam eV, dan ρ adalah kerapatan massa udara dalam kg m⁻³.</p>
  <h4>Rumus &amp; prosedur</h4><p>rM = (X0 Es/Ec)/ρ. Langkah 1: hitung panjang massa RM = X0 Es/Ec dalam kg m⁻². Langkah 2: bagi RM dengan kerapatan lokal ρ untuk memperoleh rM dalam meter.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan RM = 9,0 kg m⁻², ρpermukaan = 1,20 kg m⁻³, dan ρgunung = 0,80 kg m⁻³, diperoleh rM,permukaan = 9,0/1,20 = 7,5 m dan rM,gunung = 9,0/0,80 = 11,25 m; penggunaan nilai permukaan laut di gunung meremehkan skala sebesar 3,75 m. Latihan: jika ρ = 0,75 kg m⁻³ dengan RM sama, hitung rM (Jawaban: 12 m).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas penskalaan lateral lokal, bukan pemodelan perubahan atmosfer terhadap waktu atau profil kerapatan vertikal penuh.</p>
  <h4>Keterkaitan</h4><p>Subbab ini adalah 16C, terletak setelah 16B dan sebelum 16D tentang resolusi sudut array stasiun.</p>
  <h4>Kesalahan umum</h4><p>Memakai kerapatan permukaan laut untuk menghitung rM di lokasi berelevasi tinggi menghasilkan jari-jari yang terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Mengira resolusi sudut tetap sama untuk event 3 stasiun vs 20 stasiun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah ketergantungan resolusi arah pada jumlah stasiun yang berpartisipasi, ketidakpastian waktu, dan geometri sebaran stasiun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung ketidakpastian arah pada model garis-baseline sederhana dan membandingkan hasil untuk dua jumlah stasiun dengan asumsi yang sama.</p>
  <h4>Poin bahasan</h4><p>Resolusi arah diperoleh dari propagasi ketidakpastian waktu melalui geometri dan fit arah, sehingga tidak memiliki satu nilai tetap untuk semua multiplicity event. Penambahan stasiun dapat memperkecil ketidakpastian statistik jika data independen dan geometri memadai, tetapi korelasi, sebaran stasiun, serta ketidakpastian kalibrasi waktu membatasi perbaikan tersebut (Gaisser et al., 2016, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>σθ adalah ketidakpastian sudut dalam radian, c adalah laju cahaya dalam m s⁻¹, σt adalah ketidakpastian waktu tiap stasiun dalam sekon, L adalah baseline efektif dalam meter, dan N adalah jumlah stasiun dengan waktu independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam model baseline sederhana, σθ ≈ c√2 σt/(L√N). Langkah 1: masukkan c, σt, L, dan N untuk menghitung σθ dalam radian. Langkah 2: kalikan hasil dengan 180/π untuk mengubahnya menjadi derajat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk c = 3,00 × 10⁸ m s⁻¹, σt = 10 ns, dan L = 1.000 m, model memberi σθ = 0,004243 rad = 0,243° pada N = 3 dan σθ = 0,001643 rad = 0,0941° pada N = 20; ini estimasi statistik model sederhana, bukan resolusi universal array. Latihan: dengan baseline dan σt sama, hitung σθ untuk N = 5 (Jawaban: 0,188°).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan model baseline sederhana untuk memperlihatkan skala statistik, bukan menggantikan fit bidang waktu penuh atau evaluasi respons detektor.</p>
  <h4>Keterkaitan</h4><p>Subbab ini adalah 16D, berada setelah 16C dan sebelum 16E tentang duty cycle FD dan SD dalam fluks.</p>
  <h4>Kesalahan umum</h4><p>Menganggap event dengan tiga dan dua puluh stasiun memiliki resolusi sudut identik mengabaikan informasi statistik dan geometri yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Melupakan pemisahan duty cycle FD dan SD saat menghitung fluks</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah penggunaan waktu hidup yang sesuai dengan kanal deteksi fluoresensi dan detektor permukaan ketika menentukan paparan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fluks terintegrasi dari jumlah event, luas efektif, sudut ruang, dan waktu hidup yang cocok untuk kanal yang dipakai.</p>
  <h4>Poin bahasan</h4><p>Fluks terintegrasi harus dibagi dengan paparan kanal yang benar, yang mencakup luas efektif, sudut ruang, dan waktu hidup aktual setelah syarat kualitas diterapkan. FD dan SD memiliki ketersediaan operasi yang berbeda, sehingga waktu hidup FD tidak boleh dipakai untuk sampel SD atau digabung tanpa definisi seleksi hybrid yang konsisten (Gaisser et al., 2016, Ch. 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Φ adalah fluks terintegrasi dalam m⁻² s⁻¹ sr⁻¹, N adalah jumlah event tanpa satuan, A adalah luas efektif dalam m², Ω adalah sudut ruang dalam sr, dan Tlive adalah waktu hidup kanal dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Φ = N/(A Ω Tlive). Langkah 1: tentukan N dan paparan AΩTlive untuk kanal serta seleksi yang sama. Langkah 2: bagi N dengan paparan tersebut untuk memperoleh Φ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sampel SD dengan N = 100, A = 1,00 × 10⁶ m², Ω = 2π sr, dan Tlive = 1 tahun = 31.536.000 s, Φ = 100/[(1,00 × 10⁶)(2π)(31.536.000)] = 5,04 × 10⁻¹³ m⁻² s⁻¹ sr⁻¹. Latihan: jika N = 50 dengan A, Ω, dan Tlive sama, hitung Φ (Jawaban: 2,52 × 10⁻¹³ m⁻² s⁻¹ sr⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas normalisasi fluks terintegrasi terhadap paparan, bukan rekonstruksi spektrum diferensial atau koreksi migrasi energi.</p>
  <h4>Keterkaitan</h4><p>Subbab ini adalah 16E, terletak setelah 16D dan menutup rangkaian subbab Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu hidup FD yang lebih singkat untuk normalisasi sampel SD akan membesar-besarkan fluks hasil perhitungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan Kunci Shower Udara</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan dan parameter yang dipakai untuk memperkirakan perkembangan shower udara, menghubungkan sinyal detektor dengan besaran rekonstruksi, serta membatasi pendekatan atmosfer yang digunakan.</p>
  <details>
  <summary><h3>A. Kumpulan rumus: Heitler, X_max, Gaisser-Hillas, NKG, Cherenkov, exposure</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengumpulkan persamaan dasar untuk perkembangan longitudinal dan lateral shower, emisi Cherenkov, serta exposure eksperimen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih dan menghitung besaran utama dari keenam kelompok persamaan dengan menyatakan asumsi dan satuannya.</p>
  <h4>Poin bahasan</h4><p>Dalam model Heitler elektromagnetik, jumlah partikel berlipat dua setiap panjang radiasi X_0 sampai energi rata-rata mencapai E_c, sehingga X_max ≈ X_0 ln(E_0/E_c)/ln 2. Profil longitudinal dapat diparameterkan dengan Gaisser-Hillas, profil lateral dengan NKG, emisi Cherenkov dengan relasi sudut dan Frank-Tamm, sedangkan exposure mengintegrasikan luas efektif, sudut ruang, waktu, dan efisiensi (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>E_0 adalah energi primer (eV); E_c energi kritis (eV); X dan X_max kedalaman atmosfer (g cm^-2); X_0 panjang radiasi dalam satuan kedalaman (g cm^-2); N_e jumlah elektron; r dan r_M jarak lateral dan jari-jari Molière (m); s usia shower; β=v/c; n indeks bias; θ_C sudut Cherenkov; λ panjang gelombang; A_eff luas efektif (m^2); Ω sudut ruang (sr); T waktu (s); ε efisiensi; exposure ℰ bersatuan m^2 sr s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Heitler: X_max ≈ X_0 ln(E_0/E_c)/ln 2; Gaisser-Hillas: N(X)=N_max[(X-X_0p)/(X_max-X_0p)]^((X_max-X_0p)/λ_GH) exp[(X_max-X)/λ_GH]; NKG: ρ(r)=N_e/(2πr_M²) C(s)(r/r_M)^(s-2)(1+r/r_M)^(s-4.5), dengan C(s)=Γ(4.5-s)/[2πΓ(s)Γ(4.5-2s)]; Cherenkov: cos θ_C=1/(βn), dan d²N/(dx dλ)=2πα z²/λ²[1-1/(β²n²)]; exposure ℰ=∫A_eff(Ω,t)ε(Ω,t)dΩdt. Langkah 1: masukkan besaran dengan satuan konsisten ke persamaan yang sesuai dan tetapkan parameter model; langkah 2: evaluasi numerik, lalu periksa domain fisik seperti X lebih besar dari X_0p, βn lebih besar dari 1, dan exposure tidak negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model Heitler dengan E_0=1,00 TeV=1,00×10^6 MeV, E_c=85,0 MeV, dan X_0=36,7 g cm^-2, X_max≈36,7 ln(1,00×10^6/85,0)/ln 2=496,1 g cm^-2. Latihan: hitung X_max untuk E_0=10,0 TeV dengan E_c dan X_0 sama (Jawaban: 618,4 g cm^-2).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas rumus shower dan paparan detektor saja, tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi tabel karakteristik detektor pada 17B dan menggunakan parameter atmosfer yang diringkas pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang radiasi X_0 dalam cm pada rumus Heitler yang memerlukan kedalaman X_0 dalam g cm^-2 menghasilkan X_max dengan satuan yang salah.</p>
  </details>
  <details>
  <summary><h3>B. Tabel perbandingan WCD, sintilator, FD, dan antena radio</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan jenis sinyal, cakupan pengamatan, dan keterbatasan operasional empat keluarga detektor EAS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan empat detektor berdasarkan sinyal terukur, keluaran rekonstruksi, dan kondisi pengoperasiannya.</p>
  <h4>Poin bahasan</h4><p>WCD dan sintilator adalah detektor permukaan yang mencuplik komponen shower di tanah, sedangkan FD mengukur fluoresensi atmosfer dan antena radio menangkap pulsa emisi koheren. Perbandingan harus mempertimbangkan efisiensi, ketergantungan cuaca atau waktu operasi, kalibrasi, dan kemampuan masing-masing kanal mengestimasi energi maupun geometri (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>WCD adalah water-Cherenkov detector; FD adalah fluorescence detector; antena radio merekam medan listrik terinduksi shower; sinyal WCD lazim dilaporkan dalam satuan muon-equivalent, sinyal sintilator dalam muatan atau hit, FD dalam foton atau jumlah fotoelektron, dan radio dalam V m^-1 atau V m^-1 Hz^-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel perbandingan: WCD | cahaya Cherenkov dalam air | partikel bermuatan, termasuk muon | permukaan, beroperasi siang-malam; sintilator | cahaya sintilasi | partikel bermuatan | permukaan, memerlukan kalibrasi respons dan pemisahan komponen; FD | fluoresensi nitrogen | deposisi energi sepanjang lintasan | rekonstruksi longitudinal, umumnya malam cerah; antena radio | medan elektromagnetik pulsa | emisi radio shower | rekonstruksi arah dan geometri, dipengaruhi gangguan radio. Langkah 1: cocokkan sinyal mentah dengan respons dan kalibrasi masing-masing detektor; langkah 2: gunakan geometri array serta waktu dan amplitudo terkalibrasi untuk memperoleh besaran shower yang dapat dibandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk array ilustratif dengan duty cycle FD 10% dan detektor permukaan 95%, selama 100 jam kalender waktu operasi efektifnya masing-masing 10 jam dan 95 jam. Latihan: jika duty cycle antena radio 80% pada 100 jam kalender, tentukan waktu efektifnya (Jawaban: 80 jam).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada fungsi deteksi EAS dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai persamaan 17A dan menyediakan pilihan kanal masukan untuk alur rekonstruksi di 17C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap FD mengambil data dengan duty cycle setara detektor permukaan mengabaikan kebutuhan langit gelap dan kondisi atmosfer yang sesuai.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa 7 langkah rekonstruksi event EAS lengkap</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan urutan kerja dari validasi data mentah hingga pemeriksaan konsistensi hasil rekonstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun rekonstruksi satu event dalam tujuh tahap berurutan dan mencatat pemeriksaan kualitas pada setiap tahap.</p>
  <h4>Poin bahasan</h4><p>Rekonstruksi menggabungkan waktu, amplitudo, posisi stasiun, dan respons instrumen untuk mengestimasi arah datang, inti shower, energi, dan parameter perkembangan. Hasil akhir perlu diuji terhadap ketidakpastian, ambang pemicu, serta konsistensi antarkanal jika tersedia (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Event adalah rekaman respons detektor yang dikaitkan dengan satu shower; inti adalah titik jatuh sumbu shower pada bidang tanah; zenit θ diukur dari vertikal; kualitas fit dinilai dengan residu dan statistik seperti χ² per derajat kebebasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa tujuh langkah: 1) validasi timestamp, kanal, dan status detektor; 2) kalibrasi baseline, gain, dan waktu; 3) terapkan pemicu dan seleksi event; 4) estimasi arah dari waktu tiba; 5) estimasi inti dan ukuran shower dari pola lateral; 6) estimasi energi serta X_max atau parameter longitudinal sesuai kanal; 7) hitung ketidakpastian dan uji kualitas serta konsistensi kanal. Langkah kerja: jalankan tiap tahap berurutan sambil menyimpan keluaran dan flag kualitas; ulangi fit bila residu gagal kriteria yang ditetapkan analisis, tanpa mengubah kriteria secara pasca-hoc.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam pendekatan bidang datar, dua stasiun terpisah 300 m mencatat beda waktu 0,500 μs pada arah baseline; proyeksi arah memenuhi sin θ= cΔt/d=0,4997, sehingga θ≈30,0°. Latihan: untuk d=300 m dan Δt=0,250 μs, hitung θ dengan pendekatan yang sama (Jawaban: θ≈14,5°).</p>
  <h4>Batas Cakupan</h4><p>Alur ini mencakup rekonstruksi event EAS dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai karakteristik kanal pada 17B, menerapkan persamaan 17A, dan menggunakan konversi kedalaman pada 17D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan beda waktu antardetektor tanpa memproyeksikan baseline pada arah datang menghasilkan estimasi zenit yang bias.</p>
  </details>
  <details>
  <summary><h3>D. Konversi cepat slant depth (g/cm^2) ke ketinggian (km)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi konversi pendekatan antara kedalaman atmosfer vertikal dan ketinggian geometris dalam atmosfer eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah nilai kedalaman atmosfer menjadi perkiraan ketinggian dan mengidentifikasi batas validitas pendekatan tersebut.</p>
  <h4>Poin bahasan</h4><p>Untuk konversi cepat, kedalaman vertikal dimodelkan sebagai X_v(h)=X_g exp(-h/H), dengan X_g=1030 g cm^-2 dan skala tinggi H=8,4 km sebagai pendekatan dekat permukaan hingga troposfer. Untuk lintasan miring bidang-paralel dengan sudut zenit θ, slant depth diperkirakan X_s≈X_v sec θ, sehingga ketinggian perlu dihitung dari kedalaman vertikal, bukan langsung dari X_s (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_s adalah slant depth sepanjang lintasan (g cm^-2); X_v adalah kedalaman vertikal (g cm^-2); h adalah ketinggian di atas permukaan acuan (km); H adalah skala tinggi atmosfer (km); θ adalah sudut zenit.</p>
  <h4>Rumus &amp; prosedur</h4><p>X_v=X_g exp(-h/H), sehingga h=H ln(X_g/X_v); untuk lintasan miring, X_v≈X_s cos θ. Langkah 1: ubah X_s menjadi X_v dengan mengalikan cos θ jika θ diketahui; langkah 2: substitusikan X_v ke rumus logaritmik dan laporkan hasil sebagai perkiraan model, bukan ketinggian atmosfer presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X_s=500 g cm^-2 pada θ=0°, X_v=500 g cm^-2 dan h=8,4 ln(1030/500)=6,07 km. Latihan: untuk X_s=300 g cm^-2 pada θ=0°, hitung h dengan parameter sama (Jawaban: 10,33 km).</p>
  <h4>Batas Cakupan</h4><p>Konversi ini hanya pendekatan atmosfer eksponensial dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerjemahkan X_max dari 17A dan mendukung pemeriksaan ketinggian emisi pada 17C, sedangkan parameter acuan dibahas pada 17E.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan slant depth pada θ bukan nol langsung sebagai X_v tanpa faktor cos θ memberi ketinggian yang keliru.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan parameter atmosfer standar (X_0, E_c, r_M)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merangkum nilai acuan parameter shower elektromagnetik di udara dan ketergantungannya pada kerapatan setempat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih nilai acuan yang sesuai, menyatakan satuannya, dan membedakan besaran intrinsik dari besaran yang bergantung pada ketinggian.</p>
  <h4>Poin bahasan</h4><p>Di udara, panjang radiasi dalam satuan kedalaman sekitar X_0=36,7 g cm^-2 dan energi kritis elektron sekitar E_c=85 MeV sebagai nilai acuan yang bergantung pada definisi serta komposisi medium. Jari-jari Molière adalah skala lateral sekitar 9,6 g cm^-2 dalam satuan kedalaman, setara kira-kira 78 m pada kerapatan udara permukaan laut ρ≈1,225 kg m^-3, sehingga jarak fisiknya berubah terhadap kerapatan (Gaisser et al., 2016, Ch. 3).</p>
  <h4>Definisi &amp; notasi</h4><p>X_0 adalah panjang radiasi dalam g cm^-2; E_c adalah energi ketika kehilangan energi radiatif dan ionisasi sebanding, dalam MeV; r_M adalah jari-jari Molière, dapat dinyatakan sebagai kedalaman lateral dalam g cm^-2 atau panjang fisik dalam m; ρ adalah kerapatan udara dalam kg m^-3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan udara, r_M≈X_0 E_s/E_c dengan E_s≈21,2 MeV, menghasilkan sekitar 9,2 g cm^-2 untuk nilai pembulatan X_0=36,7 dan E_c=85 MeV; nilai tabel r_M acuan lazim dibulatkan sekitar 9,6 g cm^-2. Konversi lokal memakai r_M(m)≈r_M(g cm^-2)/[100ρ(kg m^-3)], sehingga 9,6 g cm^-2 pada ρ=1,225 kg m^-3 menjadi 0,0784 km. Langkah 1: pilih parameter konsisten dengan komposisi dan definisi yang digunakan; langkah 2: bila perlu ubah skala kedalaman ke panjang fisik menggunakan kerapatan lokal, bukan nilai permukaan laut untuk semua ketinggian.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan r_M=9,6 g cm^-2 dan ρ=1,225 kg m^-3, r_M=9,6/(100×1,225)=0,0784 km=78,4 m. Latihan: pada ρ=0,700 kg m^-3, hitung panjang fisik untuk kedalaman Molière yang sama (Jawaban: 0,137 km, atau 137 m).</p>
  <h4>Batas Cakupan</h4><p>Nilai yang dicantumkan merupakan acuan shower di udara dan tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Parameter ini mengisi persamaan 17A, memandu interpretasi detektor pada 17B, dan menyediakan konstanta untuk konversi atmosfer di 17D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur r_M dalam g cm^-2 dengan r_M dalam meter tanpa faktor kerapatan menghasilkan skala lateral yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Fisika Neutrino dan Energi Nuklir</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada peralihan dari pengukuran shower udara ekstensif (EAS) dan detektor permukaan ke pencarian tau neutrino ultra-tinggi, interpretasi multi-messenger, rancangan observatorium generasi berikut, sintesis Buku 08 sampai Buku 10, dan evaluasi capaian Buku 10; rincian reaksi serta teknologi energi nuklir tidak dibahas sebagai materi tersendiri.</p>
  <details>
  <summary><h3>A. Peran teknologi EAS dalam mendeteksi neutrino ultra-tinggi (tau shower)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana neutrino tau berenergi ultra-tinggi dapat menghasilkan tau yang keluar dari kerak atau pegunungan lalu meluruh menjadi shower udara yang dapat dicari oleh susunan detektor permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang peluruhan tau pada energi tertentu dan menjelaskan mengapa geometri lintasan tau memengaruhi peluang deteksi.</p>
  <h4>Poin bahasan</h4><p>Untuk tau relativistik, panjang peluruhan rata-rata di ruang bebas ialah L = cτ₀Eτ/(mτc²), sehingga meningkat sebanding dengan energi tau sebelum efek kehilangan energi di batuan diperhitungkan. Pencarian tau shower membedakan shower yang muncul dekat cakrawala dari latar shower kosmik yang datang dari atas, dengan efisiensi yang bergantung pada topografi, atmosfer, dan cakupan detektor (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>EAS = shower udara ekstensif; τ₀ = waktu hidup tau di kerangka diam, 2,903 × 10⁻¹³ s; c = 2,99792458 × 10⁸ m s⁻¹; mτc² = 1,77686 GeV; Eτ = energi tau dalam eV; L = panjang peluruhan rata-rata dalam m.</p>
  <h4>Rumus &amp; prosedur</h4><p>L = cτ₀Eτ/(mτc²). Langkah 1: hitung faktor Lorentz γ = Eτ/(mτc²) dengan satuan energi yang sama. Langkah 2: hitung L = γcτ₀, lalu nyatakan hasil dalam km.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Eτ = 1,000 × 10¹⁸ eV, γ = (1,000 × 10¹⁸ eV)/(1,77686 × 10⁹ eV) = 5,628 × 10⁸ dan cτ₀ = 8,703 × 10⁻⁵ m, sehingga L = 4,899 × 10⁴ m = 48,99 km. Latihan: hitung L untuk Eτ = 2,000 × 10¹⁷ eV dengan parameter sama (Jawaban: 9,798 km).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan dasar deteksi EAS dari bagian sebelumnya dan menyiapkan hubungan observasi yang dibahas pada 18B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap panjang peluruhan tau sebagai jarak yang pasti, padahal L menyatakan nilai rata-rata dan lintasan aktual juga dipengaruhi kehilangan energi.</p>
  </details>
  <details>
  <summary><h3>B. Kaitan observasi air shower dengan astrofisika multi-messenger</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan arah, energi, dan waktu kedatangan shower dengan pencarian bertepatan bersama neutrino, foton, atau gelombang gravitasi tanpa menganggap satu asosiasi sebagai bukti sumber yang pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung signifikansi sederhana kelebihan kandidat terhadap latar dan mengidentifikasi informasi observasional yang perlu dicocokkan lintas messenger.</p>
  <h4>Poin bahasan</h4><p>Analisis multi-messenger menguji kecocokan arah dan waktu di antara kanal pengamatan, sambil memperhitungkan resolusi sudut, jendela waktu, dan peluang kebetulan latar. Untuk hitungan sederhana dengan latar B yang diketahui dan cukup besar, ukuran pendekatan signifikansi kelebihan ialah Z ≈ (N − B)/√B, bukan bukti identifikasi sumber dengan sendirinya (Gaisser et al., 2016, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>N = jumlah kandidat teramati; B = jumlah latar harapan; Z = signifikansi pendekatan dalam satuan simpangan baku; E = energi, lazim dinyatakan dalam eV; arah = koordinat kedatangan yang dibandingkan dengan ketidakpastian sudut instrumen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Z ≈ (N − B)/√B. Langkah 1: tentukan N dan B untuk jendela arah serta waktu yang ditetapkan sebelum analisis. Langkah 2: hitung selisih N − B dan bagi dengan √B.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika N = 25 kandidat dan B = 9,00 kejadian, maka Z ≈ (25 − 9,00)/√9,00 = 16,00/3,00 = 5,333. Latihan: untuk N = 16 dan B = 9,00, hitung Z dengan pendekatan yang sama (Jawaban: 2,333).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan kanal tau shower dari 18A dan mengantar pembahasan rancangan observatorium pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang nyata ialah menafsirkan Z dari rumus pendekatan ini sebagai signifikansi final tanpa memasukkan ketidakpastian latar, pemindaian banyak jendela, dan koreksi percobaan berganda.</p>
  </details>
  <details>
  <summary><h3>C. Arah pengembangan detektor generasi berikut (GRAND, GCOS, POEMMA)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan GRAND, GCOS, dan POEMMA sebagai rancangan observasi berskala besar dengan penekanan pada geometri cakupan, kanal deteksi, dan kebutuhan paparan efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung paparan ideal dari luas, sudut ruang, dan waktu operasi serta menyebutkan faktor yang membuat paparan nyata lebih kecil.</p>
  <h4>Poin bahasan</h4><p>GRAND mengembangkan konsep susunan antena radio berskala besar untuk pencarian shower yang dipicu tau, sedangkan POEMMA mengusulkan pengamatan dari ruang angkasa dengan kanal partikel kosmik dan neutrino tau. GCOS menekankan cakupan permukaan berskala global; untuk ketiganya, paparan aktual tetap memerlukan efisiensi pemicu, fraksi waktu operasi, geometri pandang, dan seleksi kualitas (Knoll, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>A = luas efektif dalam m²; Ω = sudut ruang dalam sr; T = waktu operasi dalam s; X = paparan geometris ideal dalam m² sr s; ε = efisiensi tak berdimensi antara 0 dan 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>X = AΩT dan Xef = εAΩT. Langkah 1: ubah luas dan waktu ke satuan SI lalu hitung X. Langkah 2: kalikan X dengan efisiensi ε untuk memperoleh paparan efektif sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A = 1,00 × 10⁶ m², Ω = 1,00 sr, T = 1,00 × 10⁶ s, dan ε = 0,200, diperoleh X = 1,00 × 10¹² m² sr s dan Xef = 2,00 × 10¹¹ m² sr s. Latihan: hitung Xef jika ε = 0,500 dan tiga besaran lain tetap (Jawaban: 5,00 × 10¹¹ m² sr s).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan kebutuhan pengamatan multi-messenger dari 18B dan menyediakan konteks instrumentasi bagi sintesis pada 18D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan luas geometris dengan luas efektif tanpa memperhitungkan efisiensi pemicu, penerimaan sudut, dan waktu hidup instrumen.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan benang merah Buku 08, Buku 09, dan Buku 10</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan alur dari interaksi partikel dan perkembangan shower, melalui konteks pengamatan astrofisika Buku 09, hingga respons instrumen serta rekonstruksi yang dipelajari dalam Buku 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun alur analisis dari energi primer hingga observabel detektor dan membedakan besaran fisik dari besaran hasil rekonstruksi.</p>
  <h4>Poin bahasan</h4><p>Benang merah ketiga buku ialah rantai inferensi: partikel primer memulai shower, shower menghasilkan partikel sekunder dan sinyal, lalu respons detektor dipakai untuk merekonstruksi observabel dengan ketidakpastian. Hubungan energi terukur dengan kalibrasi dan respons instrumen harus dijaga agar perbandingan antar-kanal tidak mencampur energi primer, energi deposisi, dan sinyal elektronik (Gaisser et al., 2016, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>E₀ = energi primer dalam eV; Edep = energi yang terdeposisi dalam medium dalam J atau eV; S = sinyal terukur dalam satuan kanal instrumen; R = respons detektor yang menghubungkan besaran fisik dengan sinyal.</p>
  <h4>Rumus &amp; prosedur</h4><p>S = R(E₀) untuk respons yang telah dikalibrasi; dalam model linear lokal, S = kE₀ dengan k sebagai konstanta kalibrasi. Langkah 1: gunakan k hasil kalibrasi untuk mengubah energi menjadi sinyal prediksi. Langkah 2: balikkan hubungan, Erek = S/k, dan bandingkan dengan ketidakpastian kalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan kalibrasi ilustratif k = 2,00 kanal per EeV dan E₀ = 3,00 EeV, sinyal prediksi S = 2,00 × 3,00 = 6,00 kanal; jika sinyal terukur 5,40 kanal, energi rekonstruksi Erek = 5,40/2,00 = 2,70 EeV. Latihan: untuk S = 8,00 kanal dengan k yang sama, hitung Erek (Jawaban: 4,00 EeV).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum jalur konsep dari 18A sampai 18C dan menjadi dasar evaluasi pada 18E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan sinyal kanal mentah dengan energi primer tanpa menerapkan kalibrasi dan respons detektor.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 10</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguji kemampuan pembaca mengintegrasikan konsep, persamaan, satuan, dan batas interpretasi dari seluruh 18 bab Buku 10, termasuk penerapannya pada transisi menuju neutrino dan observatorium generasi berikut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan sedikitnya empat dari lima tugas evaluasi yang mencakup satuan, rekonstruksi, geometri detektor, dan interpretasi latar dengan langkah yang dapat diperiksa.</p>
  <h4>Poin bahasan</h4><p>Evaluasi perlu membedakan kemampuan menghitung dari kemampuan menafsirkan: hasil numerik harus disertai definisi besaran, satuan, dan asumsi model. Sebagai pemeriksaan dimensional dasar, energi total N partikel identik berenergi E adalah Etot = NE, dengan N tak berdimensi dan Etot serta E memiliki satuan energi yang sama (Knoll, 2010, Ch. 1).</p>
  <h4>Definisi &amp; notasi</h4><p>N = jumlah partikel atau kejadian, tak berdimensi; E = energi per partikel dalam J atau eV; Etot = energi total dalam satuan yang sama; skor = jumlah butir benar dari jumlah butir yang ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Etot = NE. Langkah 1: pastikan N tak berdimensi dan energi E memakai satuan yang konsisten. Langkah 2: kalikan N dengan E dan tulis satuan energi pada hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 1,00 × 10⁶ partikel, masing-masing berenergi E = 1,00 GeV, Etot = 1,00 × 10⁶ GeV = 1,00 × 10¹⁵ eV = 1,602176634 × 10⁻⁴ J. Latihan: hitung Etot untuk 2,00 × 10⁶ partikel yang masing-masing berenergi 0,500 GeV (Jawaban: 1,00 × 10⁶ GeV = 1,602176634 × 10⁻⁴ J).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pencitraan teleskop astronomi optik maupun detail astrofisika sumber Buku 09.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai sintesis 18D untuk menilai penguasaan materi Buku 10 dan menutup rangkaian Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah mengubah GeV ke joule dengan faktor yang keliru; faktor tepatnya adalah 1 GeV = 1,602176634 × 10⁻¹⁰ J.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Gaisser, T. K., Engel, R., &amp; Resconi, E. (2016). Cosmic Rays and Particle Physics (2nd ed.). Cambridge University Press. ISBN 978-0-521-01646-9.</li>
<li>Wilson, E. J. N. (2001). An Introduction to Particle Accelerators. Oxford University Press. ISBN 978-0-19-850829-8.</li>
<li>Knoll, G. F. (2010). Radiation Detection and Measurement (4th ed.). John Wiley &amp; Sons. ISBN 978-0-470-13148-0.</li>
<li>Griffiths, D. (2008). Introduction to Elementary Particles (2nd rev. ed.). Wiley-VCH. ISBN 978-3-527-40601-2.</li>
</ul>