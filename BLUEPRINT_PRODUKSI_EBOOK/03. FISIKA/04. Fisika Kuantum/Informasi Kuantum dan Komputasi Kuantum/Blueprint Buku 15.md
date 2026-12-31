<h1>Dekoreherensi dan Noise pada Komputer Kuantum</h1>

<h2>Daftar Bab Buku 15</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas mekanisme noise dan dekoreherensi pada komputer kuantum: sistem kuantum terbuka, waktu relaksasi T1/T2/T2*/T_phi, formalisme Kraus, kanal Pauli/depolarisasi/amplitude damping/phase damping, gate dan readout error, derau 1/f, benchmarking (RB/XEB/GST), dynamical decoupling, serta error mitigation (ZNE/PEC). Detail fabrikasi material dan implementasi QEC (Buku 11) berada di luar cakupan.</p>

<details>
<summary><h2>Bab 1: Mengapa Sistem Kuantum Terbuka Mengalami Noise</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan bagaimana interaksi dengan lingkungan mengubah keadaan kuantum tereduksi, menafsirkan perubahan itu melalui operator densitas dan bola Bloch, serta membatasi kaitannya dengan kinerja NISQ, koreksi galat, dan perangkat keras.</p>
  <details>
  <summary><h3>A. Sistem tertutup uniter vs sistem terbuka berinteraksi lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan evolusi uniter sistem terisolasi dari evolusi efektif sistem yang berinteraksi dengan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan evolusi uniter pada sistem gabungan dari peta keadaan tereduksi pada sistem terbuka.</p>
  <h4>Poin bahasan</h4><p>Untuk sistem tertutup, operator evolusi U memenuhi U†U = I dan mempertahankan kemurnian keadaan. Untuk sistem terbuka, evolusi sistem diperoleh dengan menelusurkan derajat kebebasan lingkungan setelah evolusi gabungan, sehingga keadaan sistem dapat menjadi campuran (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>S adalah sistem kuantum, E adalah lingkungan, U adalah operator evolusi uniter tanpa satuan, ρ adalah operator densitas, dan Tr_E adalah operasi jejak parsial atas lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ′_S = Tr_E[U(ρ_S ⊗ ρ_E)U†]. Langkah 1: bentuk keadaan awal gabungan ρ_S ⊗ ρ_E dan terapkan U. Langkah 2: hitung jejak parsial atas E untuk memperoleh ρ′_S.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan awal |+⟩ = (|0⟩ + |1⟩)/√2 dan gerbang fase U = diag(1, i), keadaan akhir adalah (|0⟩ + i|1⟩)/√2 dan Tr(ρ²) = 1. Jawaban: keadaan tetap murni dengan kemurnian 1; latihan, hitung kemurnian setelah gerbang fase kedua diterapkan: Jawaban: 1.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas model rinci interaksi material atau implementasi penuh koreksi galat kuantum Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan 1A dan menjadi dasar bagi pembahasan keterikatan sistem-lingkungan pada 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap evolusi sistem terbuka dapat diwakili oleh satu operator uniter yang bekerja hanya pada sistem akan mengabaikan derajat kebebasan lingkungan.</p>
  </details>
  <details>
  <summary><h3>B. Konsep entangling qubit dengan bath lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana interaksi yang mengentangkan qubit dengan bath dapat membuat keadaan qubit tereduksi tampak campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keadaan tereduksi qubit setelah interaksi CNOT dengan satu qubit lingkungan.</p>
  <h4>Poin bahasan</h4><p>Keadaan murni sistem gabungan dapat memiliki keadaan tereduksi campuran jika sistem dan lingkungan saling terentang. Jejak parsial atas lingkungan menghilangkan suku koherensi yang menghubungkan keadaan lingkungan ortogonal (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Qubit adalah sistem dua tingkat, bath adalah himpunan derajat kebebasan lingkungan, |0⟩ dan |1⟩ adalah basis komputasi, serta ρ_S = Tr_E(ρ_SE) adalah keadaan tereduksi qubit.</p>
  <h4>Rumus &amp; prosedur</h4><p>|Ψ_SE⟩ = (|00⟩ + |11⟩)/√2, sehingga ρ_S = Tr_E(|Ψ_SE⟩⟨Ψ_SE|) = I/2. Langkah 1: kembangkan proyektor |Ψ_SE⟩⟨Ψ_SE| menjadi empat suku. Langkah 2: jejak atas E menghapus suku silang dan menyisakan (|0⟩⟨0| + |1⟩⟨1|)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>CNOT dengan qubit sistem sebagai kontrol mengubah |+⟩|0⟩ menjadi (|00⟩ + |11⟩)/√2; keadaan tereduksi sistem adalah I/2 dan kemurniannya Tr(ρ_S²) = 1/2. Jawaban: qubit sistem campuran dengan kemurnian 0,5; latihan, tentukan peluang mengukur 0: Jawaban: 0,5.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas dinamika mikroskopis bath atau implementasi penuh koreksi galat kuantum Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 1A dan menyiapkan definisi operator densitas pada 1C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap keadaan gabungan yang murni selalu membuat setiap subsistemnya murni adalah keliru ketika kedua subsistem terentang.</p>
  </details>
  <details>
  <summary><h3>C. Operator densitas ρ dan keadaan murni vs campuran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memakai operator densitas untuk membedakan keadaan murni dari campuran statistik dan keadaan tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji kemurnian keadaan dua tingkat dengan menghitung Tr(ρ²).</p>
  <h4>Poin bahasan</h4><p>Operator densitas memenuhi ρ = ρ†, Tr(ρ) = 1, dan memiliki nilai eigen tidak negatif. Keadaan murni memiliki Tr(ρ²) = 1, sedangkan keadaan campuran memiliki Tr(ρ²)  di bawah  1 (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah operator densitas tanpa satuan; Tr(ρ²) adalah kemurnian tanpa satuan; keadaan murni adalah proyektor peringkat satu, sedangkan keadaan campuran adalah gabungan probabilistik keadaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ρ = diag(p, 1 − p), Tr(ρ²) = p² + (1 − p)². Langkah 1: kuadratkan setiap nilai eigen ρ. Langkah 2: jumlahkan hasil kuadrat untuk memperoleh kemurnian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ρ = diag(0,8, 0,2), Tr(ρ²) = 0,8² + 0,2² = 0,64 + 0,04 = 0,68. Jawaban: keadaan campuran dengan kemurnian 0,68; latihan, hitung kemurnian untuk p = 0,6: Jawaban: 0,52.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas tomografi keadaan eksperimental atau implementasi penuh koreksi galat kuantum Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 1B dan menjadi dasar representasi geometri pada 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengidentifikasi keadaan sebagai murni hanya karena diagonal matriks densitasnya memuat satu probabilitas besar, tanpa menguji Tr(ρ²), tidak sah.</p>
  </details>
  <details>
  <summary><h3>D. Representasi bola Bloch dan penyusutan jari-jari vektor r</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan operator densitas qubit dengan vektor Bloch dan menjelaskan penyusutan vektor akibat kanal depolarisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung panjang vektor Bloch setelah kanal depolarisasi diterapkan.</p>
  <h4>Poin bahasan</h4><p>Keadaan qubit dapat ditulis sebagai ρ = (I + r·σ)/2, dengan r vektor Bloch dan σ = (σ_x, σ_y, σ_z). Keadaan murni berada pada permukaan bola Bloch, sedangkan keadaan campuran berada di bagian dalamnya (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>I adalah matriks identitas dua dimensi, σ adalah triplet matriks Pauli, r adalah vektor Bloch tanpa satuan, dan p adalah probabilitas depolarisasi dengan 0 ≤ p ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kanal depolarisasi memberi r′ = (1 − p)r dan |r′| = (1 − p)|r|. Langkah 1: kalikan setiap komponen r dengan 1 − p. Langkah 2: hitung panjang vektor hasil untuk mendapatkan jari-jari Bloch baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan murni dengan |r| = 1 dan p = 0,2, panjang baru adalah |r′| = (1 − 0,2) × 1 = 0,8. Jawaban: jari-jari vektor Bloch menjadi 0,8; latihan, hitung panjang baru jika p = 0,35: Jawaban: 0,65.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kalibrasi kanal perangkat keras atau implementasi penuh koreksi galat kuantum Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 1C dan menerapkan ukuran noise pada dampak NISQ di 1E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penyusutan |r| sebesar p sama dengan penyusutan sebesar 1 − p membalik faktor kanal depolarisasi.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh noise terhadap hilangnya keunggulan kuantum NISQ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengaitkan akumulasi galat gerbang dengan penurunan peluang sirkuit menghasilkan keluaran tanpa galat dalam model sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan peluang keberhasilan sirkuit dari jumlah gerbang dan peluang keberhasilan tiap gerbang.</p>
  <h4>Poin bahasan</h4><p>Pada model ilustratif dengan galat independen, peluang seluruh n gerbang berhasil adalah qⁿ jika peluang keberhasilan tiap gerbang adalah q. Model ini menunjukkan bagaimana rangkaian panjang dapat menurunkan fidelitas, tetapi tidak dengan sendirinya membuktikan ada atau hilangnya keunggulan kuantum (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>NISQ berarti perangkat kuantum berskala menengah dengan noise; n adalah jumlah gerbang tanpa satuan, q adalah peluang keberhasilan per gerbang, dan qⁿ adalah peluang keberhasilan seluruh rangkaian pada model independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_sukses = qⁿ. Langkah 1: tetapkan q dan n sesuai asumsi model. Langkah 2: hitung q pangkat n untuk memperoleh peluang seluruh gerbang berhasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q = 0,99 dan n = 100, P_sukses = 0,99¹⁰⁰ = 0,3660323413…, atau 0,3660 setelah pembulatan empat angka desimal. Jawaban: peluang keberhasilan seluruh gerbang sekitar 36,60%; latihan, hitung P_sukses untuk q = 0,99 dan n = 10: Jawaban: 0,9043820750….</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembuktian keunggulan kuantum tertentu, material fabrikasi, atau implementasi penuh koreksi galat kuantum Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 1D dan mengantar pembatasan ruang lingkup terhadap Buku 11 dan Buku 14 pada 1F.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peluang semua gerbang berhasil dalam model independen dengan fidelitas keluaran sirkuit untuk semua jenis noise adalah tidak tepat.</p>
  </details>
  <details>
  <summary><h3>F. Pembagian cakupan Buku 15 terhadap Buku 11 (QEC) dan Buku 14 (hardware)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas isi Buku 15 sebagai pembahasan model noise dan dekoreherensi, bukan pengganti pembahasan QEC atau hardware.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengelompokkan pembahasan menjadi fenomena noise pada Buku 15, koreksi galat pada Buku 11, atau perangkat keras pada Buku 14.</p>
  <h4>Poin bahasan</h4><p>Kanal kuantum mendeskripsikan perubahan keadaan, sedangkan koreksi galat kuantum menggunakan pengodean dan prosedur pemulihan untuk melindungi informasi. Karena noise dan koreksi galat memiliki peran berbeda, deskripsi kanal dalam bab ini tidak menggantikan desain kode koreksi galat (Nielsen &amp; Chuang, 2010, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>Kanal kuantum adalah peta linear lengkap positif dan mempertahankan jejak; QEC adalah koreksi galat kuantum; hardware adalah perangkat fisik yang merealisasikan operasi kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peta kanal dapat ditulis E(ρ) = Σ_k E_kρE_k† dengan Σ_k E_k†E_k = I. Langkah 1: gunakan operator E_k untuk memetakan keadaan masukan. Langkah 2: verifikasi syarat Σ_k E_k†E_k = I agar peta mempertahankan jejak.</p>
  <h4>Contoh &amp; latihan</h4><p>Kanal bit-flip dengan peluang p = 0,1 memiliki E_0 = √0,9 I dan E_1 = √0,1 X; syaratnya E_0†E_0 + E_1†E_1 = 0,9I + 0,1I = I. Jawaban: kanal memenuhi syarat mempertahankan jejak; latihan, hitung bobot E_0†E_0 untuk p = 0,2: Jawaban: 0,8I.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi Buku 15 pada pemodelan noise dan dekoreherensi, tanpa membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 1E dan menutup rangkaian subbab 1A sampai 1F.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan pemodelan kanal noise dengan prosedur pemulihan QEC mengabaikan bahwa keduanya melakukan fungsi yang berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Waktu Relaksasi Energi T1 dan Peluruhan Amplitudo</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada relaksasi populasi tingkat tereksitasi |1⟩ menuju |0⟩, pengukuran T₁, mekanisme kehilangan energi, dan pengaruh suhu termal terhadap laju relaksasi.</p>
  <details>
  <summary><h3>A. Definisi T₁ sebagai waktu peluruhan dari |1⟩ ke |0⟩</h3></summary>
  <p><strong>Catatan:</strong> T₁ menyatakan skala waktu karakteristik bagi populasi tingkat |1⟩ untuk berkurang akibat relaksasi energi menuju |0⟩.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menafsirkan T₁ dan menghitung populasi tingkat |1⟩ setelah satu waktu relaksasi untuk keadaan awal |1⟩.</p>
  <h4>Poin bahasan</h4><p>Dalam model relaksasi eksponensial pada suhu rendah, populasi tingkat |1⟩ setelah waktu T₁ menjadi 1/e dari populasi awalnya. T₁ adalah waktu relaksasi longitudinal, bukan waktu koherensi fase T₂. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>T₁ adalah waktu relaksasi energi, dengan satuan SI sekon (s); |1⟩ dan |0⟩ masing-masing menyatakan tingkat tereksitasi dan tingkat dasar, sedangkan p₁(t) adalah probabilitas tanpa satuan untuk mengukur sistem pada |1⟩ pada waktu t.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk p₁(0)=1 dan populasi kesetimbangan diabaikan, p₁(t)=exp(−t/T₁). Langkah 1: masukkan t=T₁ sehingga p₁(T₁)=exp(−1)=0,367879. Langkah 2: kalikan hasil tersebut dengan populasi awal jika p₁(0) tidak sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T₁=20,0 μs dan sistem mula-mula berada pada |1⟩, maka pada t=20,0 μs diperoleh p₁=exp(−1)=0,367879 atau 36,7879%. Latihan: berapa p₁ setelah 40,0 μs untuk T₁ yang sama? (Jawaban: 0,135335 atau 13,5335%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 2B yang merumuskan perubahan populasi sebagai persamaan diferensial.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan T₁ dengan waktu yang diperlukan agar populasi |1⟩ turun sampai nol adalah keliru karena peluruhan eksponensial mendekati nol secara asimtotik.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan diferensial relaksasi populasi dan solusi eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan evolusi populasi tingkat tereksitasi dari laju transisi keluar dan masuk serta membedakan populasi awal dari populasi kesetimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyelesaikan persamaan relaksasi populasi dan menentukan p₁(t) dari kondisi awal serta laju transisi yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk relaksasi ke keadaan dasar pada suhu rendah, laju perubahan populasi memenuhi dp₁/dt=−Γ₁p₁ dan solusinya berupa peluruhan eksponensial. Jika transisi termal ke atas juga diperhitungkan, solusi mendekati populasi kesetimbangan, bukan selalu nol. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>p₁(t) adalah populasi tingkat |1| tanpa satuan; Γ₁ adalah laju relaksasi dalam s⁻¹; T₁=1/Γ₁ dalam sekon pada model peluruhan eksponensial sederhana; p₁,eq adalah populasi kesetimbangan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan umum dua tingkat adalah dp₁/dt=−Γ↓p₁+Γ↑(1−p₁), dengan solusi p₁(t)=p₁,eq+[p₁(0)−p₁,eq]exp[−(Γ↓+Γ↑)t] dan p₁,eq=Γ↑/(Γ↓+Γ↑). Langkah 1: hitung Γ₁=Γ↓+Γ↑ dan p₁,eq dari kedua laju. Langkah 2: masukkan nilai itu serta p₁(0) dan t ke solusi; pada suhu rendah Γ↑≈0 sehingga T₁≈1/Γ↓.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Γ↓=4,00×10⁴ s⁻¹, Γ↑=0, p₁(0)=1, dan t=25,0 μs, diperoleh T₁=1/Γ↓=25,0 μs dan p₁(t)=exp(−1)=0,367879. Latihan: tentukan p₁ pada t=50,0 μs dengan laju yang sama. (Jawaban: exp(−2)=0,135335.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan definisi 2A dan menyediakan model untuk pencocokan data pada 2C.</p>
  <h4>Kesalahan umum</h4><p>Pada suhu yang tidak nol, memakai p₁(t)=p₁(0)exp(−Γ₁t) tanpa suku kesetimbangan dapat memberikan populasi akhir yang salah.</p>
  </details>
  <details>
  <summary><h3>C. Eksperimen pengukuran T₁ dengan inversi pulsa π dan jeda t</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan urutan eksperimen inversi populasi, penundaan terkontrol, dan pengukuran populasi untuk memperoleh T₁ melalui pencocokan eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung T₁ dari populasi terukur pada satu jeda dengan asumsi populasi kesetimbangan nol dan keadaan awal berhasil diinversi sempurna.</p>
  <h4>Poin bahasan</h4><p>Pulsa π membalik populasi sehingga sistem yang mula-mula berada di |0⟩ dipersiapkan mendekati |1⟩, lalu jeda t memungkinkan relaksasi sebelum pembacaan. Pengukuran diulang pada beberapa jeda dan data populasi dicocokkan dengan solusi relaksasi untuk mengestimasi T₁. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Pulsa π adalah pulsa rotasi Bloch sebesar π radian; t adalah jeda dalam sekon; p₁(t) adalah populasi terukur tanpa satuan; T₁ adalah parameter hasil pencocokan dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan p₁(0)=1 dan p₁,eq=0, p₁(t)=exp(−t/T₁), sehingga T₁=−t/ln[p₁(t)]. Langkah 1: bagi populasi terukur setelah jeda dengan populasi awal yang telah dinormalisasi. Langkah 2: hitung −t/ln[p₁(t)] untuk memperoleh T₁, atau cocokkan seluruh rangkaian data dengan fungsi eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah normalisasi, p₁=0,500 pada jeda t=30,0 μs; maka T₁=−30,0 μs/ln(0,500)=43,2809 μs. Latihan: jika p₁=0,250 pada jeda 30,0 μs, tentukan T₁. (Jawaban: 21,6404 μs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan solusi 2B, sedangkan 2D membahas kanal fisik yang menghasilkan relaksasi terukur.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ln[p₁(t)] tanpa membagi dengan populasi awal yang belum dinormalisasi dapat membiaskan estimasi T₁.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme fisik T₁: kerugian dielektrik dan radiasi spontan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan relaksasi energi dengan kopling sistem ke lingkungan, khususnya kerugian dielektrik dan emisi spontan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan secara kualitatif bagaimana kedua mekanisme menghilangkan energi dan menghitung laju relaksasi dari model kerugian dielektrik yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Kerugian dielektrik menyerap energi medan listrik qubit melalui lingkungan yang bersifat lossy, sedangkan radiasi spontan memindahkan energi transisi ke medan elektromagnetik lingkungan. Kedua proses dapat menyumbang kanal relaksasi dan karena itu memperpendek T₁. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>ω adalah frekuensi sudut transisi dalam rad s⁻¹; Q adalah faktor kualitas tanpa satuan; p adalah faktor partisipasi medan dalam bahan lossy tanpa satuan; tanδ adalah tangen rugi dielektrik tanpa satuan; Γ₁ adalah laju relaksasi dalam s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam model kerugian dielektrik sederhana, Γ₁,diel=1/T₁,diel=ωp tanδ. Langkah 1: ubah frekuensi f dalam Hz menjadi ω=2πf dalam rad s⁻¹. Langkah 2: kalikan ω dengan p dan tanδ untuk memperoleh Γ₁,diel, lalu ambil kebalikannya untuk T₁,diel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f=5,00 GHz, p=0,500, dan tanδ=1,00×10⁻⁶, ω=2π(5,00×10⁹)=3,14159265×10¹⁰ rad s⁻¹ dan Γ₁,diel=1,57079633×10⁴ s⁻¹, sehingga T₁,diel=63,6620 μs. Latihan: tentukan Γ₁,diel jika tanδ menjadi 2,00×10⁻⁶ dengan parameter lain tetap. (Jawaban: 3,14159265×10⁴ s⁻¹.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menafsirkan laju Γ₁ pada 2B melalui mekanisme fisik, dan 2E membahas pengaruh suhu terhadap transisi relaksasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil T₁,diel sebagai T₁ total tanpa mempertimbangkan kanal kehilangan energi lain dapat melebihkan waktu relaksasi aktual.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan laju peluruhan Γ₁=1/T₁ dengan suhu termal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana suhu termal mengubah rasio transisi ke atas dan ke bawah serta populasi kesetimbangan qubit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung populasi kesetimbangan tingkat tereksitasi dan menghubungkannya dengan laju relaksasi total pada suhu tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk dua tingkat dengan selisih energi ℏω, keseimbangan termal memenuhi Γ↑/Γ↓=exp(−ℏω/kBT), sehingga populasi tingkat tereksitasi tidak selalu nol. Laju pendekatan menuju kesetimbangan adalah Γ₁=Γ↓+Γ↑=1/T₁ dalam model dua tingkat Markovian. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Γ↓ dan Γ↑ masing-masing adalah laju transisi turun dan naik dalam s⁻¹; Γ₁=Γ↓+Γ↑ dalam s⁻¹; T₁=1/Γ₁ dalam sekon; ℏ adalah konstanta Planck tereduksi dalam J s; kB adalah konstanta Boltzmann dalam J K⁻¹; T adalah suhu termodinamik dalam kelvin; ω adalah frekuensi sudut dalam rad s⁻¹.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk sistem dua tingkat dalam kesetimbangan termal, p₁,eq=1/[1+exp(ℏω/kBT)] dan Γ↑/Γ↓=exp(−ℏω/kBT). Langkah 1: hitung x=ℏω/(kBT)=hf/(kBT), yang tanpa satuan. Langkah 2: hitung p₁,eq=1/(1+exp(x)); untuk laju, gunakan Γ₁=Γ↓[1+exp(−x)] dan T₁=1/Γ₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f=5,00 GHz dan T=20,0 mK, x=hf/(kBT)=11,9980 dan p₁,eq=1/[1+exp(11,9980)]≈6,15×10⁻⁶. Latihan: tentukan p₁,eq pada suhu 40,0 mK dengan frekuensi yang sama. (Jawaban: sekitar 2,48×10⁻³.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi mekanisme pada 2D dengan ketergantungan termal dan memakai persamaan relaksasi dari 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengidentifikasi Γ₁ dengan Γ↓ saja pada suhu berhingga mengabaikan transisi termal ke atas yang turut menentukan laju relaksasi total.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Waktu Defasa T2, T2*, dan T_phi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemisahan mekanisme relaksasi energi dan kehilangan koherensi fase, serta cara mengukur waktu koherensi dengan Ramsey dan Hahn echo tanpa mengulas fabrikasi perangkat.</p>
  <details>
  <summary><h3>A. Perbedaan dephasing murni T_phi vs relaksasi T1</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan relaksasi energi yang mengubah populasi dari dephasing murni yang mengacak fase tanpa mengubah populasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi mekanisme dominan dari perubahan populasi dan koherensi pada dua pengukuran yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Pada relaksasi T1, populasi keadaan tereksitasi meluruh menuju keadaan dasar, sedangkan pada dephasing murni T_phi elemen koherensi luar diagonal berkurang tanpa perpindahan populasi. Karena itu, pengukuran populasi saja tidak cukup untuk menentukan T_phi, tetapi pengukuran koherensi diperlukan (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T1 adalah waktu relaksasi populasi dalam sekon (s); T_phi adalah waktu dephasing murni dalam sekon (s); populasi keadaan tereksitasi dilambangkan P_e dan koherensi dengan rho_01.</p>
  <h4>Rumus &amp; prosedur</h4><p>Relaksasi: P_e(t)=P_e(0)e^(-t/T1); dephasing murni: |rho_01(t)|=|rho_01(0)|e^(-t/T_phi). Langkah 1: ukur P_e pada beberapa waktu dan cocokkan peluruhannya untuk memperoleh T1. Langkah 2: ukur besar koherensi, pisahkan peluruhan yang tersisa setelah kontribusi T1 diperhitungkan, lalu cocokkan untuk memperoleh T_phi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T1=100 mikrodetik dan populasi awal P_e(0)=1, pada t=100 mikrodetik diperoleh P_e=e^(-1)=0,3679. Jika secara terpisah T_phi=200 mikrodetik, koherensi akibat dephasing murni pada t=100 mikrodetik memiliki faktor e^(-0,5)=0,6065. Latihan: berapa P_e/P_e(0) setelah 2T1? (Jawaban: e^(-2)=0,1353)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada model peluruhan eksponensial populasi dan koherensi, bukan mekanisme mikroskopis lingkungan atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 3B yang menggabungkan laju relaksasi dan dephasing murni.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap T_phi sebagai waktu relaksasi populasi, padahal dephasing murni tidak mengubah populasi dalam basis energi.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan fundamental 1/T2 = 1/(2T1) + 1/T_phi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan penjumlahan laju kehilangan koherensi dari relaksasi energi dan dephasing murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung T2 dari T1 dan T_phi serta menyatakan semua waktu dalam satuan yang konsisten.</p>
  <h4>Poin bahasan</h4><p>Relaksasi amplitudo memberi kontribusi laju kehilangan koherensi sebesar 1/(2T1), sedangkan dephasing murni memberi kontribusi 1/T_phi. Dengan kedua mekanisme independen dalam model Markovian sederhana, laju totalnya adalah 1/T2=1/(2T1)+1/T_phi (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T2 adalah waktu koherensi transversal dalam sekon (s); T1 adalah waktu relaksasi energi dalam sekon (s); T_phi adalah waktu dephasing murni dalam sekon (s); laju masing-masing dinyatakan dalam s^(-1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1/T2=1/(2T1)+1/T_phi, sehingga T2=[1/(2T1)+1/T_phi]^(-1). Langkah 1: ubah semua waktu ke satuan yang sama dan hitung kedua laju. Langkah 2: jumlahkan lajunya, lalu ambil kebalikan hasil untuk memperoleh T2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T1=100 mikrodetik dan T_phi=200 mikrodetik, laju relaksasi koherensinya adalah 1/(2T1)=0,005 per mikrodetik dan laju dephasing murni 1/T_phi=0,005 per mikrodetik. Maka 1/T2=0,010 per mikrodetik dan T2=100 mikrodetik. Latihan: jika T_phi tak berhingga, berapa T2 untuk T1=80 mikrodetik? (Jawaban: 160 mikrodetik)</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini berlaku untuk model dua tingkat dengan peluruhan eksponensial dan laju independen, bukan model noise non-Markovian umum atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 3A menjelaskan dua mekanisme penyusun, sedangkan 3C memperkenalkan pengukuran waktu koherensi efektif melalui Ramsey.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai 1/T1 alih-alih 1/(2T1) sebagai kontribusi relaksasi terhadap laju peluruhan koherensi.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran T2* menggunakan interferometri Ramsey</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana peluruhan kontras fringe Ramsey mengukur koherensi efektif yang mencakup variasi frekuensi selama pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan T2* dari kontras dua data waktu Ramsey dan membedakannya dari T2 intrinsik.</p>
  <h4>Poin bahasan</h4><p>Urutan Ramsey menyiapkan superposisi, membiarkan qubit berevolusi selama waktu t, lalu mengubah fase relatif menjadi probabilitas hasil ukur melalui pulsa kedua. Untuk envelope eksponensial, kontrasnya mengikuti C(t)=C(0)e^(-t/T2*), tetapi noise frekuensi lambat dapat membuat T2* lebih pendek daripada T2 (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T2* adalah waktu peluruhan kontras Ramsey efektif dalam sekon (s); C(t) adalah kontras tanpa satuan; t adalah waktu jeda bebas dalam sekon (s); omega adalah frekuensi sudut dalam radian per sekon (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>C(t)/C(0)=e^(-t/T2*), dan sinyal ideal dapat ditulis P_0(t)=[1+C(t)cos(omega t+phi)]/2. Langkah 1: ukur probabilitas hasil pada beberapa waktu jeda dan ekstrak kontras osilasinya. Langkah 2: buat plot ln[C(t)/C(0)] terhadap t; kemiringan negatifnya adalah -1/T2*.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T2*=20 mikrodetik, pada t=10 mikrodetik rasio kontras adalah e^(-10/20)=e^(-0,5)=0,60653066, atau sekitar 0,6065. Latihan: berapa rasio kontras pada t=20 mikrodetik? (Jawaban: e^(-1)=0,3679)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada ekstraksi envelope Ramsey, bukan kalibrasi perangkat penuh, pemodelan spektrum noise terperinci, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 3B memberi definisi T2 intrinsik, sedangkan 3D membandingkan hasil Ramsey dengan pengukuran echo.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan T2* dengan T2 tanpa memeriksa apakah variasi frekuensi lambat turut meluruhkan kontras Ramsey.</p>
  </details>
  <details>
  <summary><h3>D. Pengukuran T2 Hahn echo untuk menghilangkan derau lambat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pembalikan fase oleh pulsa pi dalam urutan Hahn echo untuk mengurangi dampak detuning yang hampir konstan selama satu siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kontras echo dari T2 echo dan membandingkan fungsi urutan echo dengan Ramsey.</p>
  <h4>Poin bahasan</h4><p>Urutan Hahn echo memakai pulsa pi di tengah jeda bebas untuk membalik tanda akumulasi fase akibat detuning kuasistatik, sehingga sebagian dephasing lambat dapat terkompensasi. Envelope echo dapat ditulis C_echo(t)=C_echo(0)e^(-t/T2,echo), dengan waktu total evolusi bebas t yang mencakup kedua jeda (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T2,echo adalah waktu peluruhan koherensi hasil urutan Hahn echo dalam sekon (s); t adalah jumlah durasi dua jeda bebas dalam sekon (s); pulsa pi adalah rotasi Bloch sebesar pi radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>C_echo(t)/C_echo(0)=e^(-t/T2,echo). Langkah 1: jalankan urutan jeda t/2, pulsa pi, jeda t/2, lalu ukur kontras echo. Langkah 2: cocokkan ln[C_echo(t)/C_echo(0)] terhadap t untuk mendapatkan kemiringan -1/T2,echo.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T2,echo=80 mikrodetik, pada waktu total t=40 mikrodetik rasio kontras echo adalah e^(-40/80)=e^(-0,5)=0,60653066, atau sekitar 0,6065. Latihan: berapa rasio kontras pada t=80 mikrodetik? (Jawaban: e^(-1)=0,3679)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pembatalan detuning lambat dengan satu pulsa echo, bukan urutan decoupling berulang, karakterisasi noise lengkap, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 3C membahas Ramsey yang peka terhadap variasi frekuensi, sedangkan 3E menetapkan batas T2 dari T1.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyatakan pulsa echo menghilangkan semua noise, padahal noise cepat atau fluktuasi selama siklus tetap dapat menyebabkan dephasing.</p>
  </details>
  <details>
  <summary><h3>E. Batas fisik maksimum T2  kurang dari atau sama dengan  2T1 pada kondisi tanpa defasa murni</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bahwa relaksasi energi saja membatasi waktu koherensi transversal meskipun dephasing murni tidak ada.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa apakah pasangan nilai T1 dan T2 konsisten dengan batas yang diturunkan dari persamaan laju.</p>
  <h4>Poin bahasan</h4><p>Dengan T_phi tak berhingga, kontribusi laju dephasing murni bernilai nol sehingga persamaan waktu koherensi menyisakan 1/T2=1/(2T1). Akibatnya batas idealnya adalah T2=2T1, dan untuk dephasing murni berhingga berlaku T2 di bawah 2T1 (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T2 adalah waktu koherensi transversal dalam sekon (s); T1 adalah waktu relaksasi energi dalam sekon (s); kondisi tanpa dephasing murni berarti 1/T_phi=0 atau T_phi tak berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari 1/T2=1/(2T1)+1/T_phi, untuk 1/T_phi=0 diperoleh T2=2T1. Langkah 1: tetapkan 1/T_phi=0 pada persamaan laju. Langkah 2: ambil kebalikan laju tersisa, yaitu 1/(2T1), untuk memperoleh T2=2T1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T1=50 mikrodetik dan tanpa dephasing murni, batas idealnya T2=2(50)=100 mikrodetik. Nilai T2=120 mikrodetik tidak konsisten dengan model ini karena melampaui batas 100 mikrodetik. Latihan: berapa batas T2 jika T1=35 mikrodetik? (Jawaban: 70 mikrodetik)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas batas dalam model peluruhan eksponensial dua tingkat, bukan koreksi data eksperimen kompleks, dinamika non-Markovian, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 3D memperkenalkan pengukuran echo, sedangkan subbab ini menutup Bab 3 dengan pemeriksaan batas yang diturunkan dari hubungan pada 3B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyimpulkan pelanggaran batas hanya dari satu estimasi eksperimen tanpa memeriksa definisi waktu koherensi dan ketidakpastian pengukurannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Formalisme Kanal Kuantum dan Representasi Kraus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kanal CPTP berdimensi hingga, representasi Kraus, makna probabilistik operator Kraus, dan komposisi kanal noise berurutan tanpa membahas model noise perangkat tertentu.</p>
  <details>
  <summary><h3>A. Peta linear Completely Positive Trace-Preserving (CPTP)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan syarat matematis agar pemetaan keadaan kuantum tetap sah ketika sistem dipandang sebagai bagian dari sistem gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa linearitas, complete positivity, dan pelestarian trace pada kanal qubit yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Peta linear \(\mathcal E\) bekerja pada operator kerapatan dan complete positivity berarti \(\mathcal E\otimes\mathcal I_n\) tetap positif untuk setiap dimensi ancilla \(n\). Syarat trace-preserving adalah \(\operatorname{Tr}[\mathcal E(\rho)]=\operatorname{Tr}(\rho)\), sehingga keadaan ternormalisasi tetap bernilai trace satu (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>\(\rho\) adalah operator kerapatan, \(\mathcal E\) peta linear, dan \(\mathcal I_n\) peta identitas pada ancilla berdimensi \(n\); trace, probabilitas, dan matriks densitas tidak memiliki satuan SI.</p>
  <h4>Rumus &amp; prosedur</h4><p>\(\mathcal E_p(\rho)=(1-p)\rho+pI/2\), dengan \(0\le p\le1\); langkah 1: masukkan \(\rho\) dan nilai \(p\); langkah 2: hitung kombinasi matriks dan periksa trace hasilnya sama dengan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(\rho=|0\rangle\langle0|=\begin{pmatrix}1&amp;0\\0&amp;0\end{pmatrix}\) dan \(p=0{,}2\), diperoleh \(\mathcal E_p(\rho)=0{,}8\rho+0{,}1I=\begin{pmatrix}0{,}9&amp;0\\0&amp;0{,}1\end{pmatrix}\), dengan trace 1. Latihan: hitung populasi diagonal untuk \(p=0{,}4\) pada masukan yang sama (Jawaban: 0,8 dan 0,2).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan konstruksi matriks Choi atau pembuktian lengkap teorema representasi kanal.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 4B yang menuliskan kanal CPTP dalam bentuk operator-sum Kraus.</p>
  <h4>Kesalahan umum</h4><p>Peta yang mempertahankan trace belum tentu completely positive, sehingga syarat trace saja tidak cukup untuk menyatakan suatu peta sebagai kanal kuantum.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk operator-sum Kraus: \(\mathcal E(\rho)=\sum_k K_k\rho K_k^\dagger\)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerapkan representasi operator-sum pada kanal peredaman amplitudo satu qubit dan menghitung keadaan keluarannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keluaran kanal dari operator Kraus dan keadaan masukan tertentu.</p>
  <h4>Poin bahasan</h4><p>Representasi Kraus menyatakan keluaran sebagai jumlah kontribusi operator \(K_k\) yang bekerja pada keadaan masukan. Untuk peredaman amplitudo dengan parameter \(\gamma\), operatornya adalah \(K_0=\begin{pmatrix}1&amp;0\\0&amp;\sqrt{1-\gamma}\end{pmatrix}\) dan \(K_1=\begin{pmatrix}0&amp;\sqrt\gamma\\0&amp;0\end{pmatrix}\) (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>\(K_k\) adalah operator Kraus, \(K_k^\dagger\) adalah adjoin Hermitian, dan \(\gamma\in[0,1]\) adalah probabilitas transisi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>\(\mathcal E_\gamma(\rho)=K_0\rho K_0^\dagger+K_1\rho K_1^\dagger\); langkah 1: hitung setiap hasil kali \(K_k\rho K_k^\dagger\); langkah 2: jumlahkan matriks-matriks tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(\gamma=0{,}25\) dan \(\rho=|1\rangle\langle1|=\begin{pmatrix}0&amp;0\\0&amp;1\end{pmatrix}\), diperoleh \(K_0\rho K_0^\dagger=\begin{pmatrix}0&amp;0\\0&amp;0{,}75\end{pmatrix}\) dan \(K_1\rho K_1^\dagger=\begin{pmatrix}0{,}25&amp;0\\0&amp;0\end{pmatrix}\), sehingga keluaran \(\begin{pmatrix}0{,}25&amp;0\\0&amp;0{,}75\end{pmatrix}\). Latihan: tentukan keluaran untuk \(\gamma=0{,}1\) pada masukan \(|1\rangle\langle1|\) (Jawaban: \(\operatorname{diag}(0{,}1;0{,}9)\)).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penurunan operator peredaman amplitudo dari interaksi sistem-lingkungan.</p>
  <h4>Keterkaitan</h4><p>Subbab 4A memperkenalkan syarat kanal yang diwujudkan oleh bentuk Kraus ini, sedangkan 4C memeriksa syarat kelengkapannya.</p>
  <h4>Kesalahan umum</h4><p>Mengganti \(K_k^\dagger\) dengan invers \(K_k^{-1}\) adalah keliru karena operator Kraus dapat tidak invertibel.</p>
  </details>
  <details>
  <summary><h3>C. Syarat kelengkapan \(\sum_k K_k^\dagger K_k=I\)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memeriksa bahwa operator Kraus peredaman amplitudo memenuhi syarat trace-preserving melalui penjumlahan eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah \(\sum_kK_k^\dagger K_k\) dan menentukan apakah operator yang diberikan memenuhi syarat trace-preserving.</p>
  <h4>Poin bahasan</h4><p>Untuk representasi Kraus, syarat trace-preserving adalah \(\sum_kK_k^\dagger K_k=I\), sedangkan complete positivity dijamin oleh bentuk operator-sum itu sendiri. Pada kanal peredaman amplitudo, suku diagonal dari kedua operator saling melengkapi menjadi identitas (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>\(I\) adalah matriks identitas pada ruang Hilbert sistem; elemen matriks dan operator Kraus tidak berdimensi dalam model kanal kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>\(K_0^\dagger K_0+K_1^\dagger K_1=\begin{pmatrix}1&amp;0\\0&amp;1-\gamma\end{pmatrix}+\begin{pmatrix}0&amp;0\\0&amp;\gamma\end{pmatrix}=I\); langkah 1: hitung tiap \(K_k^\dagger K_k\); langkah 2: jumlahkan elemen bersesuaian dan bandingkan dengan \(I\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(\gamma=0{,}36\), diperoleh \(K_0^\dagger K_0=\operatorname{diag}(1;0{,}64)\) dan \(K_1^\dagger K_1=\operatorname{diag}(0;0{,}36)\), sehingga jumlahnya \(\operatorname{diag}(1;1)=I\). Latihan: hitung jumlah tersebut untuk \(\gamma=0{,}1\) (Jawaban: \(I\)).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya menguji kelengkapan operator Kraus dan tidak membahas syarat trace-nonincreasing untuk operasi kuantum selektif.</p>
  <h4>Keterkaitan</h4><p>Subbab 4B memberi bentuk operator-sum yang diuji di sini, sedangkan 4D menafsirkan tiap suku sebagai hasil yang mungkin.</p>
  <h4>Kesalahan umum</h4><p>Syarat kelengkapan memakai urutan \(K_k^\dagger K_k\), bukan \(K_kK_k^\dagger\), karena urutan kedua umumnya tidak sama.</p>
  </details>
  <details>
  <summary><h3>D. Interpretasi probabilistik tiap operator kesalahan \(K_k\)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan peluang hasil Kraus dengan norma keadaan tak ternormalisasi untuk masukan superposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung probabilitas setiap hasil Kraus dan keadaan ternormalisasi bersyaratnya.</p>
  <h4>Poin bahasan</h4><p>Jika hasil Kraus \(k\) dicatat, probabilitasnya adalah \(p_k=\operatorname{Tr}(K_k\rho K_k^\dagger)\), dan keadaan bersyaratnya adalah \(K_k\rho K_k^\dagger/p_k\) untuk \(p_k di atas 0\). Tanpa pencatatan hasil, keadaan keluaran adalah jumlah semua suku Kraus, bukan satu hasil yang dipilih (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>\(p_k\) adalah probabilitas hasil ke-\(k\), bernilai antara 0 dan 1 tanpa satuan; \(\rho_k\) menyatakan keadaan keluaran bersyarat setelah hasil tersebut diketahui.</p>
  <h4>Rumus &amp; prosedur</h4><p>\(p_k=\operatorname{Tr}(K_k\rho K_k^\dagger)\), \(\rho_k=K_k\rho K_k^\dagger/p_k\); langkah 1: hitung operator tak ternormalisasi dan trace-nya; langkah 2: bagi operator itu dengan probabilitasnya jika probabilitas tidak nol.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk peredaman amplitudo \(\gamma=0{,}25\) pada \(|+\rangle=(|0\rangle+|1\rangle)/\sqrt2\), diperoleh \(p_0=0{,}875\) dan \(p_1=0{,}125\); keadaan bersyarat untuk hasil 1 adalah \(|0\rangle\langle0|\), sedangkan untuk hasil 0 adalah proyektor pada \((2|0\rangle+\sqrt3|1\rangle)/\sqrt7\). Latihan: berapa peluang hasil 1 untuk \(\gamma=0{,}4\) pada masukan \(|1\rangle\) (Jawaban: 0,4).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas probabilitas hasil Kraus dan keadaan bersyaratnya, bukan dinamika pengukuran berulang atau pembacaan perangkat.</p>
  <h4>Keterkaitan</h4><p>Subbab 4C memastikan jumlah probabilitas hasil sama dengan satu, sedangkan 4E menggunakan operator Kraus untuk kanal berurutan.</p>
  <h4>Kesalahan umum</h4><p>Peluang hasil bukan sekadar koefisien parameter noise untuk semua masukan, melainkan bergantung pada \(\rho\) melalui trace.</p>
  </details>
  <details>
  <summary><h3>E. Komposisi dua kanal noise berurutan dalam sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghitung kanal gabungan ketika dua kanal peredaman amplitudo bekerja berurutan pada qubit yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membentuk operator Kraus komposit dan menghitung parameter efektif kanal berurutan.</p>
  <h4>Poin bahasan</h4><p>Untuk kanal pertama \(\mathcal E\) dan kanal kedua \(\mathcal F\), komposisi berurutan adalah \((\mathcal F\circ\mathcal E)(\rho)=\sum_{j,i}(L_jK_i)\rho(L_jK_i)^\dagger\). Urutan operator harus mengikuti urutan sirkuit, dengan operator kanal yang bekerja kemudian berada di sebelah kiri (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>\(K_i\) adalah operator Kraus kanal pertama, \(L_j\) operator Kraus kanal kedua, dan \(L_jK_i\) operator Kraus kanal komposit; indeks \(i,j\) tidak memiliki satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua kanal peredaman amplitudo, \(\gamma_{\mathrm{ef}}=1-(1-\gamma_1)(1-\gamma_2)=\gamma_1+\gamma_2-\gamma_1\gamma_2\); langkah 1: hitung \(L_jK_i\) untuk semua pasangan indeks; langkah 2: jumlahkan peluang transisi dan gunakan \(\gamma_{\mathrm{ef}}\) untuk menuliskan kanal gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(\gamma_1=0{,}2\) lalu \(\gamma_2=0{,}3\), diperoleh \(\gamma_{\mathrm{ef}}=1-(0{,}8)(0{,}7)=0{,}44\); masukan \(|1\rangle\langle1|\) menjadi \(\operatorname{diag}(0{,}44;0{,}56)\). Latihan: hitung \(\gamma_{\mathrm{ef}}\) untuk \(\gamma_1=0{,}1\) dan \(\gamma_2=0{,}2\) (Jawaban: 0,28).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi komposisi pada kanal peredaman amplitudo satu qubit dan tidak membahas simulasi noise seluruh sirkuit atau koreksi kesalahan kuantum.</p>
  <h4>Keterkaitan</h4><p>Subbab 4D menjelaskan peluang hasil tiap operator, sedangkan komposisi di sini memakai operator tersebut untuk memodelkan kanal berurutan dalam sirkuit.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung \(\gamma_1+\gamma_2\) mengabaikan peluang bahwa populasi tereksitasi telah hilang pada kanal pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kanal Noise Pauli: Bit-Flip, Phase-Flip, dan Depolarisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi analisis pada kanal Pauli dan depolarisasi untuk satu atau dua qubit, dengan parameterisasi kanal dinyatakan secara eksplisit agar probabilitas error tidak tertukar dengan faktor penyusutan Bloch.</p>
  <details>
  <summary><h3>A. Kanal bit-flip (X) dengan probabilitas error p</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kanal yang menerapkan operator Pauli X dengan probabilitas p dan identitas dengan probabilitas 1-p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keluaran kanal bit-flip untuk keadaan qubit tertentu dan menentukan perubahan probabilitas hasil pengukuran Z.</p>
  <h4>Poin bahasan</h4><p>Kanal bit-flip adalah E(ρ)=(1-p)ρ+pXρX, dengan 0≤p≤1 dan X|0⟩=|1⟩ serta X|1⟩=|0⟩. Untuk ρ=|0⟩⟨0|, keluaran menjadi campuran (1-p)|0⟩⟨0|+p|1⟩⟨1|, sehingga peluang hasil 1 dalam pengukuran Z adalah p (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>ρ adalah matriks kerapatan qubit, X=[[0,1],[1,0]] adalah operator Pauli bit-flip, dan p adalah probabilitas tanpa satuan; E adalah peta kanal kuantum.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(ρ)=(1-p)ρ+pXρX. Langkah 1: hitung XρX. Langkah 2: kalikan ρ dengan (1-p), XρX dengan p, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ρ=|0⟩⟨0| dan p=0,2, diperoleh E(ρ)=0,8|0⟩⟨0|+0,2|1⟩⟨1|, sehingga peluang hasil 1 adalah 0,2. Latihan: hitung peluang hasil 1 jika p=0,35. (Jawaban: 0,35)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas koreksi bit-flip menggunakan kode kuantum secara terperinci, detail material fabrikasi, maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar perbandingan dengan phase-flip pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyatakan bahwa X hanya mengubah tanda fase, padahal X menukar |0⟩ dan |1⟩.</p>
  </details>
  <details>
  <summary><h3>B. Kanal phase-flip (Z) dan bit-phase-flip (Y)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan aksi Z yang membalik fase relatif dari aksi Y yang menggabungkan perubahan bit dan fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keluaran kanal Z atau Y pada keadaan masukan yang diberikan serta mengenali komponen Bloch yang berubah tandanya.</p>
  <h4>Poin bahasan</h4><p>Kanal phase-flip ditulis E_Z(ρ)=(1-p)ρ+pZρZ, sedangkan kanal bit-phase-flip ditulis E_Y(ρ)=(1-p)ρ+pYρY. Konjugasi oleh Z membalik tanda komponen x dan y pada vektor Bloch, sedangkan konjugasi oleh Y membalik tanda komponen x dan z (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Z=diag(1,-1), Y=[[0,-i],[i,0]], ρ adalah matriks kerapatan, dan p adalah probabilitas tanpa satuan untuk penerapan operator Pauli terkait.</p>
  <h4>Rumus &amp; prosedur</h4><p>E_P(ρ)=(1-p)ρ+pPρP untuk P=Z atau P=Y. Langkah 1: pilih P dan hitung PρP. Langkah 2: bentuk jumlah berbobot (1-p)ρ+pPρP.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk |+⟩=(|0⟩+|1⟩)/√2, P=Z, dan p=0,25, diperoleh E_Z(ρ)=0,75|+⟩⟨+|+0,25|−⟩⟨−|, dengan |−⟩=(|0⟩−|1⟩)/√2. Latihan: berapa peluang komponen |−⟩ setelah kanal Z pada |+⟩ jika p=0,4? (Jawaban: 0,4)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada kanal Pauli Z dan Y, bukan dinamika fase yang bergantung waktu, detail material fabrikasi, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab B memakai dasar operator X dari subbab A dan menyiapkan perbandingan kanal gabungan pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut Z|0⟩ sebagai |1⟩, padahal Z|0⟩=|0⟩ dan Z|1⟩=−|1⟩.</p>
  </details>
  <details>
  <summary><h3>C. Kanal depolarisasi simetris satu qubit dan dua qubit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konvensi depolarisasi simetris sebagai pencampuran keadaan masukan dengan keadaan campuran maksimal berdimensi d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung keluaran kanal depolarisasi untuk satu atau dua qubit dengan memakai dimensi ruang Hilbert yang sesuai.</p>
  <h4>Poin bahasan</h4><p>Untuk d=2^n, kanal depolarisasi simetris didefinisikan sebagai E_p(ρ)=(1-p)ρ+pI_d/d, dengan I_d matriks identitas berdimensi d. Nilai d=2 berlaku untuk satu qubit dan d=4 untuk dua qubit; definisi ini berbeda secara parameter dari kanal yang menyebut probabilitas total kesalahan Pauli sebagai parameter (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah qubit, d=2^n adalah dimensi ruang keadaan, I_d adalah identitas berdimensi d, dan p adalah bobot pencampuran tanpa satuan pada rentang [0,1].</p>
  <h4>Rumus &amp; prosedur</h4><p>E_p(ρ)=(1-p)ρ+pI_d/d. Langkah 1: tentukan d=2^n dan hitung I_d/d. Langkah 2: jumlahkan (1-p)ρ dengan pI_d/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua qubit dalam keadaan |00⟩, d=4 dan p=0,2, sehingga E_p(ρ)=0,8|00⟩⟨00|+0,05I_4; probabilitas hasil |00⟩ adalah 0,85 dan masing-masing hasil |01⟩, |10⟩, |11⟩ berpeluang 0,05. Latihan: untuk satu qubit dengan p=0,4 pada masukan |0⟩, berapa peluang hasil 1? (Jawaban: 0,2)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya merumuskan kanal campuran maksimal untuk satu dan dua qubit, bukan model noise berkorelasi antargerbang, detail material fabrikasi, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab C menggabungkan jenis error yang dibahas pada A dan B, lalu menjadi dasar penyusutan Bloch pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai I_2/2 untuk kanal dua qubit, yang seharusnya memakai I_4/4.</p>
  </details>
  <details>
  <summary><h3>D. Penyusutan seragam bola Bloch pada depolarisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan perubahan vektor Bloch akibat kanal depolarisasi simetris satu qubit dengan parameter p yang sama seperti pada subbab C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor penyusutan dan panjang vektor Bloch keluaran dari vektor masukan yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Keadaan satu qubit dapat ditulis ρ=(I+r·σ)/2, dengan r vektor Bloch dan σ=(X,Y,Z). Untuk kanal E_p(ρ)=(1-p)ρ+pI_2/2, vektor keluarannya r′=(1-p)r, sehingga seluruh arah menyusut dengan faktor yang sama (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>r dan r′ adalah vektor Bloch masukan dan keluaran, masing-masing berdimensi tiga tanpa satuan; |r|≤1, dan p adalah parameter depolarisasi tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>r′=(1-p)r dan |r′|=(1-p)|r| untuk 0≤p≤1. Langkah 1: hitung faktor s=1-p. Langkah 2: kalikan setiap komponen r dan panjang |r| dengan s.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika r=(0,6;0;0,8) dan p=0,25, maka s=0,75 dan r′=(0,45;0;0,60), dengan |r′|=0,75 karena |r|=1. Latihan: jika |r|=0,8 dan p=0,1, tentukan |r′|. (Jawaban: 0,72)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya membahas penyusutan bola Bloch untuk kanal depolarisasi satu qubit, bukan lintasan noise anisotropik, detail material fabrikasi, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab D menerapkan kanal pada subbab C dan menyediakan parameter yang diperlukan untuk estimasi fidelity pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah menyebut p sebagai faktor penyusutan, karena faktor penyusutan untuk konvensi ini adalah 1-p.</p>
  </details>
  <details>
  <summary><h3>E. Perkiraan fidelity rata-rata gerbang dari parameter depolarisasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan parameter p pada kanal depolarisasi simetris dengan fidelity rata-rata terhadap gerbang identitas ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fidelity rata-rata untuk kanal depolarisasi satu atau dua qubit berdasarkan dimensi d dan parameter p.</p>
  <h4>Poin bahasan</h4><p>Untuk kanal E_p(ρ)=(1-p)ρ+pI_d/d yang dibandingkan dengan gerbang identitas, fidelity rata-rata adalah F_avg=1-p(d−1)/d. Rumus ini memakai p sebagai bobot pencampuran dengan I_d/d, bukan sebagai probabilitas total semua galat Pauli nonidentitas (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>F_avg adalah fidelity rata-rata tanpa satuan terhadap keadaan masukan murni; d=2^n adalah dimensi sistem dan p adalah parameter depolarisasi pada konvensi E_p(ρ)=(1-p)ρ+pI_d/d.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_avg=1-p(d−1)/d. Langkah 1: tentukan d dari jumlah qubit. Langkah 2: substitusikan d dan p, lalu hitung nilai F_avg.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu qubit dengan d=2 dan p=0,06, diperoleh F_avg=1−0,06(1/2)=0,97. Latihan: hitung F_avg untuk kanal yang sama pada dua qubit dengan p=0,04 dan d=4. (Jawaban: 0,97)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memberi relasi fidelity untuk kanal depolarisasi simetris dan gerbang identitas ideal, bukan estimasi lengkap gerbang nyata, detail material fabrikasi, atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab E memakai faktor depolarisasi dan penyusutan pada subbab D serta merangkum kanal yang diperkenalkan pada A hingga C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang perlu dihindari ialah memakai F_avg=1−p langsung untuk konvensi campuran dengan I_d/d, karena rumus yang tepat memuat faktor (d−1)/d.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kanal Amplitude Damping dan Phase Damping</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada kanal satu kubit amplitude damping, phase damping, generalized amplitude damping, aksi kanal pada bola Bloch, dan hubungan parameter kanal dengan waktu relaksasi T1 serta T2.</p>
  <details>
  <summary><h3>A. Operator Kraus amplitude damping dengan parameter γ = 1 − exp(−t/T1)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas relaksasi energi kubit ke keadaan dasar |0⟩ pada lingkungan bersuhu nol melalui operator Kraus dan parameter γ(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung γ dari t dan T1, lalu menerapkan kedua operator Kraus untuk memperoleh matriks densitas keluaran satu kubit.</p>
  <h4>Poin bahasan</h4><p>Operator Krausnya ialah E0 = diag(1, √(1−γ)) dan E1 = [[0, √γ], [0, 0]], sehingga ρ′ = E0ρE0† + E1ρE1†. Untuk ρ = [[ρ00, ρ01], [ρ10, ρ11]], hasilnya ρ′ = [[ρ00 + γρ11, √(1−γ)ρ01], [√(1−γ)ρ10, (1−γ)ρ11]] dan jumlah probabilitasnya tetap satu. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>γ adalah probabilitas transisi |1⟩ ke |0⟩ selama waktu t, tanpa satuan; t adalah waktu dalam sekon (s); T1 adalah waktu relaksasi energi dalam sekon (s); ρ adalah matriks densitas; E0 dan E1 adalah operator Kraus tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>γ(t) = 1 − exp(−t/T1); ρ′ = Σk EkρEk†. Langkah 1: hitung γ dengan rasio tak berdimensi t/T1. Langkah 2: hitung E0ρE0† dan E1ρE1†, lalu jumlahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T1 = 100 μs, t = 20 μs, dan ρ = |1⟩⟨1|, γ = 1 − e^(−0,2) = 0,1812692469; karena itu ρ′ = diag(0,1812692469; 0,8187307531). Latihan: berapa γ saat t = T1? (Jawaban: 1 − e^(−1) = 0,6321205588.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada kanal satu kubit dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab A menetapkan kanal relaksasi energi yang menjadi pembanding bagi dephasing murni pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menempatkan √γ pada elemen |0⟩→|1⟩, padahal kanal ini menurunkan populasi |1⟩ menuju |0⟩.</p>
  </details>
  <details>
  <summary><h3>B. Operator Kraus phase damping (dephasing murni) dengan λ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan kanal yang mengurangi koherensi luar diagonal tanpa mengubah populasi basis komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun matriks keluaran dari tiga operator Kraus dan mengenali faktor pengali koherensi untuk nilai λ tertentu.</p>
  <h4>Poin bahasan</h4><p>Salah satu representasi Kraus ialah K0 = √(1−λ) I, K1 = √λ |0⟩⟨0|, dan K2 = √λ |1⟩⟨1|, dengan 0 ≤ λ ≤ 1. Representasi ini mempertahankan elemen diagonal ρ dan mengalikan setiap elemen luar diagonal dengan 1−λ, tanpa memindahkan populasi antarkeadaan basis. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah parameter dephasing tak berdimensi dalam rentang [0,1]; I adalah operator identitas; |0⟩ dan |1⟩ adalah keadaan basis komputasi; koherensi adalah elemen luar diagonal matriks densitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>ρ′ = Σj KjρKj† = [[ρ00, (1−λ)ρ01], [(1−λ)ρ10, ρ11]]. Langkah 1: hitung faktor koherensi 1−λ. Langkah 2: kalikan ρ01 dan ρ10 dengan faktor itu, sedangkan ρ00 dan ρ11 tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ = 0,25 dan ρ = |+⟩⟨+| = [[0,5, 0,5], [0,5, 0,5]], diperoleh ρ′ = [[0,5, 0,375], [0,375, 0,5]]. Latihan: berapa faktor koherensi jika λ = 0,4? (Jawaban: 0,6.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya meliputi dephasing murni satu kubit dalam basis komputasi dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab B membedakan hilangnya koherensi tanpa relaksasi energi dari kanal generalized amplitude damping pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah mengalikan populasi diagonal dengan 1−λ, sebab kanal ini hanya meredam elemen luar diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Generalized amplitude damping pada suhu berhingga T di atas 0</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas relaksasi dan eksitasi termal kubit yang berinteraksi dengan lingkungan pada suhu T  di atas  0 melalui empat operator Kraus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung probabilitas keadaan dasar termal p dan menggunakan operator Kraus untuk menentukan populasi keluaran dari keadaan masukan yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Dengan p sebagai probabilitas termal keadaan dasar, operatornya ialah E0 = √p diag(1, √(1−γ)), E1 = √p [[0, √γ], [0, 0]], E2 = √(1−p) diag(√(1−γ), 1), dan E3 = √(1−p) [[0, 0], [√γ, 0]]. Untuk celah energi ℏω, p = 1/(1 + exp(−ℏω/(kBT))); keadaan kesetimbangan memiliki populasi dasar p dan populasi tereksitasi 1−p. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah suhu termodinamik dalam kelvin (K), dengan T  di atas  0; kB adalah konstanta Boltzmann dalam J K⁻¹; ℏω adalah celah energi dalam joule (J); p adalah probabilitas termal keadaan dasar; γ adalah parameter relaksasi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>p = 1/[1 + exp(−ℏω/(kBT))] dan ρ′ = Σi EiρEi†. Untuk populasi tereksitasi q = ρ11, q′ = (1−γ)q + γ(1−p). Langkah 1: hitung p dari T dan celah energi. Langkah 2: hitung q′ menggunakan γ dan q, lalu gunakan 1−q′ sebagai populasi dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil p = 0,8 dan γ = 0,2, sehingga ρkesetimbangan = diag(0,8; 0,2); keadaan itu tetap karena q′ = (1−0,2)(0,2) + 0,2(0,2) = 0,2. Latihan: untuk q = 1, p = 0,8, dan γ = 0,2, hitung q′. (Jawaban: 0,84.)</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada kanal termal Markovian satu kubit dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab C memperluas kanal relaksasi pada subbab A dengan transisi termal ke atas, sedangkan subbab D membandingkan bentuk deformasi bola Bloch.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menafsirkan p sebagai probabilitas keadaan tereksitasi, karena definisi di sini menetapkannya sebagai probabilitas keadaan dasar.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan deformasi bola Bloch: pergeseran ke kutub utara vs penyempitan ekuator</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan transformasi vektor Bloch oleh amplitude damping dan phase damping serta membedakan translasi dari penyusutan arah tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koordinat Bloch keluaran untuk kedua kanal dan mengidentifikasi kanal yang menggeser pusat bola atau menyusutkan komponen transversal.</p>
  <h4>Poin bahasan</h4><p>Dengan konvensi |0⟩ sebagai kutub utara, amplitude damping menghasilkan x′ = √(1−γ)x, y′ = √(1−γ)y, dan z′ = (1−γ)z + γ; bola menyusut dan bergeser menuju kutub utara. Phase damping dengan λ menghasilkan x′ = (1−λ)x, y′ = (1−λ)y, dan z′ = z, sehingga arah ekuator menyempit tanpa pergeseran sepanjang sumbu z. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Vektor Bloch r = (x,y,z) tak berdimensi menyatakan ρ = (I + xσx + yσy + zσz)/2; σx, σy, σz adalah matriks Pauli; kutub utara adalah z = +1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Amplitude damping: r′ = (√(1−γ)x, √(1−γ)y, (1−γ)z + γ). Phase damping: r′ = ((1−λ)x, (1−λ)y, z). Langkah 1: substitusikan x, y, z dan parameter kanal. Langkah 2: bandingkan z′−z untuk translasi serta faktor pada x dan y untuk penyusutan transversal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk r = (1, 0, 0), γ = 0,36 memberi r′ = (0,8, 0, 0,36), sedangkan λ = 0,2 memberi r′ = (0,8, 0, 0). Latihan: tentukan keluaran amplitude damping untuk r = (0, 0, −1) dan γ = 0,36. (Jawaban: r′ = (0, 0, −0,28).)</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya mencakup transformasi geometris kanal satu kubit pada bola Bloch dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab D menggunakan kanal pada subbab A dan B, lalu menyiapkan interpretasi geometris pemetaan waktu relaksasi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menyebut phase damping menggeser vektor menuju kutub utara, sebab kanal itu mempertahankan z.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan parameter fisik T1/T2 ke probabilitas kanal noise</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan waktu relaksasi energi T1 dan waktu koherensi T2 dengan parameter amplitude damping serta dephasing dalam model noise Markovian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung γ dan λ dari waktu ukur, T1, dan T2 dengan memisahkan kontribusi relaksasi energi dari dephasing murni.</p>
  <h4>Poin bahasan</h4><p>Dalam model Markovian, 1/T2 = 1/(2T1) + 1/Tφ, dengan Tφ waktu dephasing murni; untuk interval t, γ = 1−exp(−t/T1) dan λ = 1−exp(−t/Tφ). Faktor koherensi gabungan ialah √(1−γ)(1−λ) = exp(−t/T2), sehingga parameter ini konsisten dengan definisi T2 ketika T2 ≤ 2T1. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>T1, T2, dan Tφ adalah waktu karakteristik dalam sekon (s); t adalah interval waktu dalam sekon (s); γ adalah probabilitas amplitude damping; λ adalah parameter dephasing murni; semua probabilitas dan parameter kanal tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/Tφ = 1/T2 − 1/(2T1); γ = 1−e^(−t/T1); λ = 1−e^(−t/Tφ). Langkah 1: hitung Tφ dari T1 dan T2. Langkah 2: hitung γ dan λ dari t, lalu verifikasi √(1−γ)(1−λ) = e^(−t/T2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T1 = 100 μs, T2 = 80 μs, dan t = 20 μs, 1/Tφ = 1/80 − 1/200 = 0,0075 μs⁻¹ sehingga Tφ = 133,3333333 μs; γ = 1−e^(−0,2) = 0,1812692469 dan λ = 1−e^(−0,15) = 0,1392920236. Faktor koherensi gabungan = e^(−0,25) = 0,7788007831. Latihan: untuk T1 = 100 μs dan T2 = 50 μs, tentukan Tφ. (Jawaban: 66,67 μs.)</p>
  <h4>Batas Cakupan</h4><p>Pemetaan berlaku untuk model eksponensial Markovian dengan dephasing murni independen dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab E menyatukan parameter kanal amplitude damping pada subbab A, dephasing pada subbab B, dan interpretasi geometris pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari ialah menetapkan Tφ = T2 tanpa mengurangi kontribusi relaksasi energi 1/(2T1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gate Error: Kesalahan Koheren vs Inkoheren</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada mekanisme kesalahan gerbang kuantum, model kuantitatif sederhana untuk akumulasinya, dan dampaknya terhadap kesetiaan sirkuit, tanpa menguraikan fabrikasi perangkat atau implementasi penuh koreksi kesalahan kuantum.</p>
  <details>
  <summary><h3>A. Kesalahan Koheren: Over-rotation Sudut Pulsa yang Terakumulasi Linier</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengulas penyimpangan sudut rotasi sistematis yang memiliki arah sama pada setiap penerapan gerbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut galat total setelah sejumlah penerapan gerbang identik dari galat sudut per gerbang.</p>
  <h4>Poin bahasan</h4><p>Untuk gerbang rotasi ideal R_x(θ), over-rotation tetap δ menghasilkan gerbang aktual R_x(θ+δ), sehingga setelah n penerapan sudut penyimpangannya menjadi nδ. Akumulasi ini bersifat koheren karena amplitudo galat mempertahankan hubungan fase, berbeda dari penjumlahan probabilitas galat independen (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>R_x(θ)=exp(−iθX/2) adalah gerbang rotasi terhadap sumbu x; θ dan δ diukur dalam radian, n adalah bilangan bulat tanpa satuan, dan galat sudut total Δθ=nδ juga diukur dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Δθ=nδ. Langkah 1: samakan satuan δ dan sudut yang diminta dalam radian; Langkah 2: kalikan δ dengan jumlah penerapan n untuk memperoleh Δθ.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika δ=0,01 rad dan gerbang diterapkan 20 kali, Δθ=20×0,01=0,20 rad. Latihan: untuk δ=0,02 rad dan 5 penerapan, tentukan Δθ. (Jawaban: 0,10 rad)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model over-rotation sudut tetap dan tidak membahas kalibrasi pulsa atau detail material fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar perbandingan bagi akumulasi stokastik pada subbab B dan mendahului pembahasan kebocoran pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung nδ sebagai akumulasi linear mengasumsikan galat sudut yang sama dan searah, sehingga tidak tepat untuk galat acak yang berubah secara independen.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Inkoheren Stokastik yang Terakumulasi Acak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan akumulasi probabilitas galat pada gerbang yang mengalami gangguan acak dan independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan probabilitas terjadinya jumlah ganjil kesalahan bit-flip setelah n kejadian dengan probabilitas galat p per kejadian.</p>
  <h4>Poin bahasan</h4><p>Untuk model bit-flip independen dengan probabilitas p pada setiap penerapan, probabilitas galat bersih setelah n penerapan ditentukan oleh paritas jumlah flip, bukan oleh penjumlahan amplitudo bertanda tetap. Probabilitas jumlah flip ganjil adalah [1−(1−2p)^n]/2, dengan asumsi peluang p sama dan kejadian antarpenerapan independen (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah probabilitas bit-flip per penerapan, n adalah jumlah penerapan tanpa satuan, dan P_ganjil adalah probabilitas total terjadinya jumlah bit-flip ganjil; semua probabilitas tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_ganjil=[1−(1−2p)^n]/2. Langkah 1: hitung peluang paritas genap, (1−2p)^n, dari model flip independen; Langkah 2: kurangi peluang itu dari 1 dan bagi hasilnya dengan 2 untuk memperoleh P_ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=0,01 dan n=10, P_ganjil=[1−(0,98)^10]/2=[1−0,8170728069]/2=0,09146359655, atau sekitar 9,1464%. Latihan: hitung P_ganjil untuk p=0,02 dan n=4. (Jawaban: 0,07532672, atau 7,532672%)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai model bit-flip independen dengan peluang tetap dan tidak membahas korelasi temporal atau implementasi penuh koreksi kesalahan kuantum.</p>
  <h4>Keterkaitan</h4><p>Subbab B membandingkan akumulasi acak dengan akumulasi koheren pada subbab A dan mendahului kebocoran tingkat energi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan Δθ=nδ untuk probabilitas bit-flip stokastik mengabaikan paritas kejadian dan asumsi independensi model.</p>
  </details>
  <details>
  <summary><h3>C. Kebocoran ke Tingkat Energi |2⟩ di Luar Ruang Komputasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas populasi yang berpindah dari ruang komputasi dua tingkat ke tingkat energi |2⟩ yang tidak termasuk basis komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung probabilitas kebocoran dari amplitudo tingkat |2⟩ dan membedakannya dari probabilitas galat di dalam ruang komputasi.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan ternormalisasi |ψ⟩=a_0|0⟩+a_1|1⟩+a_2|2⟩, probabilitas berada di luar ruang komputasi yang direntang oleh |0⟩ dan |1⟩ adalah |a_2|². Kebocoran tidak dapat direpresentasikan hanya sebagai pergantian |0⟩ dan |1⟩ karena sistem telah menempati tingkat di luar ruang tersebut (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>|0⟩ dan |1⟩ adalah keadaan komputasi, |2⟩ adalah tingkat di luar ruang komputasi, a_2 adalah amplitudo kompleks tanpa satuan, dan P_leak=|a_2|² adalah probabilitas tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P_leak=|a_2|². Langkah 1: hitung modulus kompleks amplitudo a_2; Langkah 2: kuadratkan modulus tersebut untuk memperoleh probabilitas kebocoran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a_2=0,12 dengan fase nol, P_leak=|0,12|²=0,0144, atau 1,44%. Latihan: tentukan probabilitas kebocoran jika a_2=0,20. (Jawaban: 0,04, atau 4%)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada definisi dan penghitungan populasi tingkat |2⟩, bukan dinamika perangkat atau detail material fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Subbab C mengikuti model kesalahan stokastik pada subbab B dan mendahului gangguan antarkubit pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap populasi |2⟩ sebagai galat bit-flip di dalam ruang komputasi mengabaikan bahwa |2⟩ bukan keadaan basis komputasi.</p>
  </details>
  <details>
  <summary><h3>D. Crosstalk dan ZZ-coupling antar Qubit Bertetangga</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas interaksi efektif ZZ yang dapat memberi fase bergantung pada keadaan qubit tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung sudut fase ZZ dari frekuensi kopling dan durasi evolusi.</p>
  <h4>Poin bahasan</h4><p>Hamiltonian efektif H_ZZ=(ℏχ/2)Z⊗Z menghasilkan operator evolusi U=exp[−i(χt/2)Z⊗Z], dengan χ dalam radian per sekon dan t dalam sekon. Keadaan dengan paritas Z⊗Z berbeda memperoleh tanda fase berlawanan, sehingga interaksi yang tidak diinginkan dapat menjadi crosstalk terukur pada qubit bertetangga (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>ℏ adalah konstanta Planck tereduksi dalam joule sekon, χ adalah laju kopling sudut dalam radian per sekon, t adalah waktu dalam sekon, dan φ=χt/2 adalah sudut fase dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ=χt/2=πft jika f=χ/(2π). Langkah 1: ubah frekuensi f ke satuan sekon kebalikan dan durasi t ke sekon; Langkah 2: hitung φ=πft untuk memperoleh sudut fase pada eksponen evolusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f=100 kHz=100 000 s⁻¹ dan t=1 μs=10⁻⁶ s, maka φ=π×100 000×10⁻⁶=0,1π rad, atau sekitar 0,314159 rad. Latihan: hitung φ untuk f=50 kHz dan t=2 μs. (Jawaban: 0,1π rad, atau sekitar 0,314159 rad)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas kopling ZZ efektif dan fase yang dihasilkannya, bukan rancangan tata letak atau detail material fabrikasi.</p>
  <h4>Keterkaitan</h4><p>Subbab D mengikuti pembahasan kebocoran pada subbab C dan mendahului dampak kesetiaan gerbang pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan χt dengan φ menghilangkan faktor 1/2 yang muncul dari definisi Hamiltonian H_ZZ=(ℏχ/2)Z⊗Z.</p>
  </details>
  <details>
  <summary><h3>E. Batas Kesetiaan Gerbang Dua Qubit sebagai Leher Botol Sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana ketidaksempurnaan gerbang dua qubit dapat membatasi kesetiaan keseluruhan rangkaian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan kesetiaan sirkuit dari kesetiaan gerbang dua qubit dengan asumsi galat independen dan seragam.</p>
  <h4>Poin bahasan</h4><p>Jika setiap gerbang dua qubit memiliki kesetiaan F dan galatnya independen, pendekatan sederhana untuk kesetiaan gabungan N gerbang adalah F_sirkuit≈F^N. Karena F di bawah 1, kontribusi berulang tersebut dapat menurunkan kesetiaan sirkuit meskipun setiap gerbang secara individual memiliki kesetiaan tinggi (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah kesetiaan per gerbang tanpa satuan dalam rentang 0 sampai 1, N adalah jumlah gerbang dua qubit, dan F_sirkuit adalah perkiraan kesetiaan gabungan tanpa satuan di bawah asumsi independensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_sirkuit≈F^N. Langkah 1: masukkan kesetiaan per gerbang F dan jumlah gerbang N; Langkah 2: hitung pangkat F^N sebagai perkiraan kesetiaan gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk F=0,99 dan N=20, F_sirkuit≈0,99^20=0,8179069376, atau sekitar 81,7907%. Latihan: perkirakan kesetiaan sirkuit untuk F=0,995 dan N=10. (Jawaban: 0,995^10=0,9511101305, atau sekitar 95,1110%)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menggunakan model perkalian kesetiaan sebagai perkiraan dan tidak membahas implementasi penuh koreksi kesalahan kuantum Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab E merangkum dampak kesalahan yang dibahas pada subbab A sampai D terhadap sirkuit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap F_sirkuit=F^N sebagai nilai eksak tanpa memeriksa asumsi independensi dan keseragaman galat dapat menghasilkan perkiraan yang tidak berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Readout Error dan Matriks Kebingungan (Confusion Matrix)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemodelan, kalibrasi, inversi, dan mitigasi kesalahan penugasan hasil ukur komputasional, tanpa mengulas dekoherensi selama gerbang kuantum.</p>
  <details>
  <summary><h3>A. Kesalahan penugasan P(0|1) dan P(1|0) akibat peluruhan saat ukur</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memisahkan kesalahan penugasan dasar dari perubahan hasil ukur akibat relaksasi keadaan tereksitasi selama waktu baca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang peluruhan selama pengukuran dan membedakannya dari kesalahan penugasan keadaan dasar.</p>
  <h4>Poin bahasan</h4><p>Untuk qubit yang disiapkan pada |1⟩, relaksasi dengan waktu karakteristik T₁ selama waktu baca t menghasilkan peluang tetap terbaca 1 sebesar exp(−t/T₁), jika relaksasi selalu menuju |0⟩ dan penugasan ideal. Dengan demikian kontribusi peluruhan pada P(0|1) adalah 1−exp(−t/T₁), sedangkan P(1|0) idealnya nol jika tidak ada eksitasi atau kesalahan penugasan lain (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>P(b|a) adalah peluang membaca b setelah menyiapkan a; t dan T₁ dinyatakan dalam sekon (s), dan P tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(0|1)peluruhan = 1−exp(−t/T₁); P(1|0)ideal = 0. Langkah 1: ukur atau tetapkan t dan T₁ dalam satuan yang sama. Langkah 2: substitusikan rasio t/T₁ ke persamaan untuk memperoleh peluang peluruhan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk t = 2,0 μs dan T₁ = 100 μs, P(0|1)peluruhan = 1−exp(−0,02) = 0,0198013, atau 1,98013%. Latihan: hitung peluang tersebut untuk t = 5,0 μs dan T₁ = 100 μs (Jawaban: 0,0487706, atau 4,87706%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada model relaksasi eksponensial sederhana dan tidak mencakup estimasi T₁ dari data eksperimen atau model transisi multitingkat.</p>
  <h4>Keterkaitan</h4><p>Subbab A menjadi dasar bagi subbab B yang merangkum peluang penugasan dalam matriks kalibrasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap P(0|1) sama dengan 1−exp(−t/T₁) tanpa syarat mengabaikan kesalahan pembacaan lain dan asumsi relaksasi menuju |0⟩.</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi matriks kalibrasi M untuk satu dan beberapa qubit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan konvensi baris sebagai hasil terukur dan kolom sebagai keadaan yang disiapkan agar matriks kalibrasi dapat diterapkan secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membangun matriks satu qubit dari frekuensi bersyarat dan menuliskan bentuk tensor untuk beberapa qubit.</p>
  <h4>Poin bahasan</h4><p>Untuk satu qubit, elemen M_{b,a}=P(b|a), sehingga setiap kolom berjumlah satu dan vektor peluang terukur memenuhi q=Mp. Untuk qubit yang kesalahan penugasannya independen, matriks gabungan dapat dimodelkan sebagai hasil kali Kronecker matriks per qubit, dengan urutan bit yang harus dipertahankan secara konsisten (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah matriks peluang bersyarat tak berdimensi; p dan q adalah vektor kolom peluang keadaan disiapkan dan hasil terukur, masing-masing berjumlah satu.</p>
  <h4>Rumus &amp; prosedur</h4><p>M = [[P(0|0), P(0|1)], [P(1|0), P(1|1)]], q=Mp; untuk n qubit independen, Mₙ=M₁⊗M₂⊗...⊗Mₙ. Langkah 1: siapkan tiap keadaan komputasional dan catat frekuensi hasil untuk mengestimasi tiap kolom M. Langkah 2: normalisasi setiap kolom lalu bentuk produk Kronecker sesuai urutan bit yang dipakai pada data.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika P(1|0)=0,02 dan P(0|1)=0,05, maka M=[[0,98, 0,05], [0,02, 0,95]]. Untuk p=[0,6, 0,4]ᵀ, q=Mp=[0,608, 0,392]ᵀ. Latihan: hitung q bila p=[0, 1]ᵀ (Jawaban: [0,05, 0,95]ᵀ).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas kalibrasi bergantung waktu, korelasi lintas qubit, atau protokol eksperimen lengkap.</p>
  <h4>Keterkaitan</h4><p>Subbab B menggunakan peluang pada A dan menyediakan matriks yang akan diinversi pada C.</p>
  <h4>Kesalahan umum</h4><p>Menukar baris dan kolom tanpa mengubah persamaan q=Mp menyebabkan peluang bersyarat diterapkan pada arah yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Metode inversi matriks dan pemfilteran probabilitas negatif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemulihan distribusi keadaan dari frekuensi hasil terukur ketika matriks kalibrasi dapat diinversi dan data berhingga menimbulkan estimasi tak fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung inversi dua keadaan dan menerapkan pemotongan serta normalisasi pada komponen negatif dengan menyebutkan konsekuensinya.</p>
  <h4>Poin bahasan</h4><p>Estimasi langsung p̂=M⁻¹q dapat menghasilkan komponen negatif karena fluktuasi sampel atau ketidakpastian kalibrasi, meskipun peluang fisik harus tidak negatif dan berjumlah satu. Pemfilteran dengan mengganti komponen negatif menjadi nol lalu menormalisasi kembali menjaga kendala probabilitas, tetapi secara umum mengubah estimator dan dapat menimbulkan bias (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>M⁻¹ adalah invers matriks jika M nonsingular; p̂ adalah estimasi peluang tanpa satuan, dan proyeksi sederhana menetapkan pᵢ⁺=max(0,p̂ᵢ).</p>
  <h4>Rumus &amp; prosedur</h4><p>p̂=M⁻¹q; pᵢ^fil=pᵢ⁺/Σⱼpⱼ⁺. Langkah 1: hitung p̂ dengan inversi atau penyelesaian sistem linear. Langkah 2: ganti setiap komponen negatif dengan nol, lalu bagi tiap komponen tersisa dengan jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan M=[[0,9, 0,1], [0,1, 0,9]] dan q=[0,62, 0,38]ᵀ, inversi memberi p̂=[0,65, 0,35]ᵀ karena 0,9x+0,1(1−x)=0,62. Latihan: gunakan q=[0,95, 0,05]ᵀ pada M yang sama, lalu filter hasilnya (Jawaban: p̂=[1,0625, −0,0625]ᵀ; p^fil=[1, 0]ᵀ).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini hanya memberi inversi dan pemfilteran sederhana, bukan optimisasi terkendala atau analisis statistik lengkap atas ketidakpastian.</p>
  <h4>Keterkaitan</h4><p>Subbab C memakai M dari B dan menyiapkan pembahasan dampak banyak qubit pada D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemotongan komponen negatif sebagai inversi eksak mengabaikan perubahan estimator dan kemungkinan bias.</p>
  </details>
  <details>
  <summary><h3>D. Efek penskalaan eksponensial pada readout error multi-qubit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengkuantifikasi pertumbuhan peluang setidaknya satu kesalahan baca saat jumlah qubit bertambah di bawah asumsi kesalahan independen seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang tidak ada kesalahan dan peluang sedikitnya satu kesalahan untuk register n qubit.</p>
  <h4>Poin bahasan</h4><p>Jika tiap qubit memiliki peluang salah baca e yang independen, peluang seluruh n bit terbaca benar adalah (1−e)ⁿ dan peluang sedikitnya satu kesalahan adalah 1−(1−e)ⁿ. Karena itu, pembalikan distribusi gabungan dapat menjadi sensitif terhadap noise dan ketidakpastian ketika probabilitas hasil benar mengecil secara eksponensial terhadap n (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah qubit, berupa bilangan bulat tanpa satuan; e adalah peluang salah baca per qubit; kedua peluang gabungan tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(tanpa kesalahan)=(1−e)ⁿ; P(setidaknya satu kesalahan)=1−(1−e)ⁿ. Langkah 1: hitung (1−e) untuk satu qubit. Langkah 2: pangkatkan dengan n untuk peluang tanpa kesalahan, lalu kurangkan hasilnya dari satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk e=0,02 dan n=10, P(tanpa kesalahan)=0,98¹⁰=0,8170728069 dan P(setidaknya satu kesalahan)=0,1829271931, atau 18,29271931%. Latihan: hitung peluang setidaknya satu kesalahan untuk e=0,02 dan n=20 (Jawaban: 1−0,98²⁰=0,3323920297, atau 33,23920297%).</p>
  <h4>Batas Cakupan</h4><p>Hasil ini mengasumsikan peluang salah baca identik dan independen, bukan model korelasi readout atau batas universal untuk semua perangkat.</p>
  <h4>Keterkaitan</h4><p>Subbab D memperluas matriks gabungan pada B dan memotivasi pendekatan matrix-free pada E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peluang setidaknya satu kesalahan dengan ne mengabaikan kemungkinan beberapa bit salah sekaligus dan hanya merupakan pendekatan untuk e kecil.</p>
  </details>
  <details>
  <summary><h3>E. Teknik readout mitigation berbasis M3 (matrix-free)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan gagasan mitigasi M3 yang menghindari pembentukan eksplisit matriks kalibrasi gabungan berukuran 2ⁿ×2ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguraikan alur kalibrasi lokal, penerapan operator secara implisit, dan penyelesaian estimasi peluang berbatas.</p>
  <h4>Poin bahasan</h4><p>Pendekatan M3 menggunakan karakterisasi penugasan per qubit dan operasi matriks secara implisit untuk menghindari penyimpanan penuh matriks gabungan yang ukurannya tumbuh eksponensial. Estimasi kemudian dicari pada ruang hasil teramati yang relevan dengan penyelesaian sistem atau optimisasi terkendala probabilitas, sehingga biaya praktik bergantung pada struktur dan jumlah hasil yang dipertahankan (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>M3 adalah mitigasi readout matrix-free; matrix-free berarti perkalian operator dilakukan tanpa menyimpan matriks gabungan penuh; n adalah jumlah qubit dan s adalah jumlah string bit teramati yang dipakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>q≈Mₙp, dengan Mₙ=⊗ᵢMᵢ diterapkan secara implisit; estimasi terkendala dapat ditulis p̂=argmin_{p≥0, 1ᵀp=1} ||Mₙp−q||₂². Langkah 1: kalibrasikan matriks lokal Mᵢ dan pilih himpunan string hasil yang relevan. Langkah 2: terapkan Mₙ dan transposenya secara implisit dalam pemecah optimisasi, lalu evaluasi hasil dengan kendala normalisasi dan nonnegativitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk satu qubit dengan M=[[0,9, 0,1], [0,1, 0,9]] dan frekuensi terukur q=[0,62, 0,38]ᵀ, pemecahan memberi p̂=[0,65, 0,35]ᵀ tanpa perlu menyimpan matriks gabungan lebih besar. Latihan: untuk p̂ tersebut, hitung peluang hasil ideal 0, yaitu p̂₀ (Jawaban: 0,65).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi uraian pada prinsip matrix-free dan tidak memberikan kode, parameter pemecah, atau implementasi penuh algoritme M3.</p>
  <h4>Keterkaitan</h4><p>Subbab E menggunakan model kalibrasi B dan menanggapi pertumbuhan ukuran yang dibahas pada D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matrix-free menghapus semua pertumbuhan biaya eksponensial keliru karena jumlah string hasil yang dipertahankan dan operasi pemecah tetap dapat meningkat tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Derau Berwarna (1/f Noise) dan Spektrum Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada model spektral derau frekuensi qubit, dampaknya terhadap koherensi Ramsey dan respons terhadap pulsa, serta mitigasi sensitivitas melalui titik operasi sweet spot, tanpa membahas fabrikasi material atau implementasi penuh koreksi kesalahan kuantum.</p>
  <details>
  <summary><h3>A. Derau Putih Markovian dan Derau 1/f Non-Markovian</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan korelasi waktu singkat pada derau putih dari korelasi panjang dan spektrum berlebih frekuensi rendah pada derau 1/f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan dua model derau dari bentuk fungsi korelasi dan spektrum dayanya serta menyatakan batas model Markovian.</p>
  <h4>Poin bahasan</h4><p>Derau putih ideal memiliki korelasi waktu proporsional terhadap delta Dirac dan spektrum daya konstan, sehingga memodelkan lingkungan dengan waktu korelasi sangat singkat. Derau 1/f memiliki daya yang meningkat pada frekuensi rendah dan dapat menghasilkan dinamika non-Markovian ketika waktu korelasinya tidak dapat diabaikan (Krantz et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>Derau putih berarti spektrum daya satu sisi S(f) konstan terhadap frekuensi f dalam Hz; derau 1/f berarti S(f)=A/f dengan A bergantung pada besaran yang berfluktuasi; Markovian berarti evolusi efektif tidak bergantung pada riwayat keadaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>S(f)=A/f; langkah 1: tentukan A=S(f0)f0 dari nilai acuan; langkah 2: hitung S(f1)=A/f1 dan bandingkan dengan spektrum putih S0 yang konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika S(1 Hz)=4×10^-12 unit²/Hz, maka A=4×10^-12 unit² dan S(4 Hz)=1×10^-12 unit²/Hz; nilainya turun empat kali saat frekuensi naik empat kali. Latihan: berapa S(2 Hz) untuk A yang sama? (Jawaban: 2×10^-12 unit²/Hz)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan membatasi perbandingan pada korelasi dan bentuk spektrum, bukan penurunan mikroskopik semua mekanisme derau 1/f.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar spektral bagi 9B, sedangkan konteks perangkat fisik yang lebih luas berada pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap spektrum 1/f pasti non-Markovian pada semua skala waktu mengabaikan bahwa klasifikasi bergantung pada rentang waktu observasi dan waktu korelasi efektif.</p>
  </details>
  <details>
  <summary><h3>B. Fluktuasi Medan Magnet atau Fluks dan Two-Level System</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan fluktuasi medan magnet atau fluks dengan pergeseran frekuensi qubit serta memperkenalkan TLS sebagai sumber fluktuasi mikroskopik yang dapat berkontribusi pada derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran frekuensi akibat fluktuasi medan magnet dan menjelaskan secara ringkas bagaimana TLS menghasilkan fluktuasi efektif.</p>
  <h4>Poin bahasan</h4><p>Untuk kopling Zeeman, perubahan medan magnet mengubah frekuensi transisi secara linear dalam pendekatan medan kecil, sedangkan fluktuasi fluks dapat mengubah frekuensi transisi rangkaian yang peka fluks. TLS dapat berpindah di antara dua konfigurasi energi dan menghasilkan fluktuasi parameter lokal yang tampak sebagai derau pada qubit (Krantz et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>δB adalah perubahan medan magnet dalam tesla (T), δf adalah pergeseran frekuensi dalam hertz (Hz), γf adalah faktor giromagnetik dalam Hz/T, dan TLS adalah sistem efektif dengan dua tingkat energi.</p>
  <h4>Rumus &amp; prosedur</h4><p>δf=γfδB; langkah 1: samakan δB ke tesla; langkah 2: kalikan δB dengan γf untuk memperoleh δf dalam hertz.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γf=28×10^9 Hz/T dan δB=1×10^-9 T, diperoleh δf=28 Hz. Latihan: berapa δf jika δB=2×10^-9 T? (Jawaban: 56 Hz)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas model respons frekuensi dan gambaran TLS, bukan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 9A memperkenalkan bentuk spektrum derau, sedangkan 9C menghubungkan spektrum tersebut dengan peluruhan Ramsey.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan frekuensi biasa dalam hertz dengan frekuensi sudut dalam radian per detik tanpa faktor 2π menghasilkan pergeseran yang keliru.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Spektrum Daya Derau dengan Peluruhan Ramsey</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menunjukkan bagaimana spektrum fluktuasi frekuensi memengaruhi fungsi koherensi Ramsey melalui integrasi derau yang lolos selama waktu evolusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koherensi Ramsey untuk derau frekuensi kuasistatik Gaussian menggunakan simpangan baku yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Pada derau kuasistatik Gaussian dengan simpangan baku frekuensi sudut σ, rata-rata fase acak menghasilkan amplop koherensi Gaussian terhadap waktu. Untuk spektrum umum, kontribusi tiap frekuensi ditimbang oleh fungsi filter eksperimen, sehingga bentuk peluruhan tidak ditentukan oleh satu nilai spektrum saja (Krantz et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>W(t) adalah koherensi Ramsey tak berdimensi, σ adalah simpangan baku fluktuasi frekuensi sudut dalam rad/s, dan t adalah waktu dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>W(t)=exp[-σ²t²/2]; langkah 1: hitung x=σt yang tak berdimensi; langkah 2: evaluasi exp(-x²/2) untuk memperoleh W(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk σ=2×10^5 rad/s dan t=5×10^-6 s, σt=1 dan W(t)=exp(-1/2)=0,6065306597. Latihan: berapa W saat σt=2? (Jawaban: exp(-2)=0,1353352832)</p>
  <h4>Batas Cakupan</h4><p>Rumus contoh berlaku untuk derau kuasistatik Gaussian dan tidak mewakili semua spektrum atau seluruh bentuk peluruhan Ramsey.</p>
  <h4>Keterkaitan</h4><p>Subbab 9B menjelaskan asal fluktuasi parameter, sedangkan 9D membahas fungsi filter untuk sekuens pulsa.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan amplop eksponensial derau Markovian untuk kasus kuasistatik Gaussian tanpa memeriksa model menghasilkan prediksi waktu peluruhan yang tidak konsisten.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Filter untuk Mengevaluasi Kepekaan Sekuens Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mendefinisikan fungsi filter sebagai cara menilai frekuensi derau yang diterima atau ditekan oleh sekuens pulsa kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fungsi filter Hahn echo pada frekuensi dan waktu yang ditetapkan serta mengenali pembatalan komponen statik.</p>
  <h4>Poin bahasan</h4><p>Fungsi modulasi y(t) menggambarkan pembalikan tanda akumulasi fase akibat pulsa π, sedangkan transformasi Fourier-nya menentukan fungsi filter terhadap frekuensi derau. Untuk Hahn echo ideal, komponen derau statik dibatalkan karena integral y(t) selama urutan bernilai nol (Krantz et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>y(t) adalah fungsi modulasi tak berdimensi, ω adalah frekuensi sudut dalam rad/s, T adalah durasi urutan dalam sekon, dan F(ω)=|∫₀ᵀy(t)e^(iωt)dt|² memiliki satuan s².</p>
  <h4>Rumus &amp; prosedur</h4><p>F_Hahn(ω)=16sin⁴(ωT/4)/ω²; langkah 1: hitung u=ωT/4; langkah 2: substitusikan u dan ω ke rumus untuk memperoleh F dalam s².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T=10×10^-6 s dan f=100×10^3 Hz, ω=2πf=200000π rad/s serta u=π/2, sehingga F=16/(200000π)²=4,0528473457×10^-11 s². Latihan: berapa F jika u=0? (Jawaban: 0 s²)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi evaluasi pada fungsi filter ideal untuk urutan pulsa sederhana, bukan optimasi pulsa dengan kendala perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Subbab 9C memberi konteks peluruhan koherensi, sedangkan 9E menerapkan pengurangan sensitivitas melalui pilihan titik operasi.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan pada F dapat membuatnya keliru dianggap tak berdimensi, padahal definisi transformasi waktu pada subbab ini menghasilkan satuan s².</p>
  </details>
  <details>
  <summary><h3>E. Perancangan Qubit Sweet Spot untuk Menekan Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pemilihan titik operasi saat turunan pertama frekuensi qubit terhadap parameter derau bernilai nol sehingga sensitivitas orde pertama berkurang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran frekuensi orde kedua di sekitar sweet spot dari turunan kedua dan besar fluktuasi parameter.</p>
  <h4>Poin bahasan</h4><p>Pada sweet spot parameter λ, syarat ∂f/∂λ=0 menghilangkan respons frekuensi orde pertama terhadap fluktuasi kecil δλ. Respons orde kedua tetap dapat muncul, sehingga sweet spot mengurangi sensitivitas linear tetapi tidak menjamin hilangnya seluruh dekoherensi (Krantz et al., 2019).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah parameter kendali, f adalah frekuensi transisi dalam Hz, δλ adalah fluktuasi parameter, dan f&#x27;&#x27; adalah turunan kedua frekuensi terhadap λ pada sweet spot.</p>
  <h4>Rumus &amp; prosedur</h4><p>δf≈(1/2)f&#x27;&#x27;(δλ)²; langkah 1: evaluasi f&#x27;&#x27; pada titik dengan f&#x27;=0; langkah 2: kalikan setengah f&#x27;&#x27; dengan kuadrat δλ untuk memperoleh pergeseran orde kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f&#x27;&#x27;=-2×10^9 Hz/Φ₀² dan δΦ=1×10^-3Φ₀, maka δf≈(1/2)(-2×10^9)(1×10^-3)² Hz=-1×10^3 Hz=-1 kHz. Latihan: berapa δf jika besar δΦ menjadi 2×10^-3Φ₀ dengan f&#x27;&#x27; tetap? (Jawaban: -4 kHz)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip sensitivitas lokal dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 9D membahas penyaringan temporal oleh pulsa, sedangkan sweet spot pada 9E menekan sensitivitas melalui pemilihan titik operasi.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan sweet spot menghapus semua derau mengabaikan suku orde kedua dan sumber derau lain yang tidak terkopel melalui parameter tersebut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengukuran dan Benchmarking Error: RB dan XEB</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara mengestimasi kinerja gerbang kuantum dari data benchmarking, dengan membedakan ketahanan terhadap error SPAM, asumsi protokol, serta makna metrik yang dilaporkan.</p>
  <details>
  <summary><h3>A. Protokol Randomized Benchmarking (RB) standar berbasis Clifford</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pengukuran probabilitas keberhasilan setelah urutan gerbang Clifford acak dan pembalikan urutan yang ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter peluruhan p dan infidelitas rata-rata satu gerbang dari model RB untuk dimensi sistem yang diberikan.</p>
  <h4>Poin bahasan</h4><p>Untuk panjang urutan m, probabilitas keberhasilan dimodelkan sebagai P(m)=A p^m+B, dengan A dan B menampung kontribusi persiapan serta pembacaan. Dalam model gerbang depolarisasi berdimensi d, infidelitas rata-rata per gerbang adalah r=(d−1)(1−p)/d, dengan asumsi noise gerbang seragam dan Markovian (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>m adalah jumlah gerbang Clifford dalam urutan, p adalah parameter peluruhan tanpa satuan, A dan B adalah parameter tanpa satuan yang memuat offset SPAM, d adalah dimensi ruang Hilbert, dan r adalah infidelitas rata-rata tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(m)=A p^m+B; r=(d−1)(1−p)/d. Langkah 1: cocokkan data P(m) terhadap model untuk memperoleh p. Langkah 2: masukkan p dan d ke rumus r; untuk d=2 dan p=0,99 diperoleh r=(1)(0,01)/2=0,005.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk A=0,8, B=0,1, p=0,99, dan m=10, P(10)=0,8(0,99)^10+0,1=0,8235056600064; untuk d=2, r=0,005 atau 0,5%. Latihan: hitung r untuk d=2 dan p=0,98 (Jawaban: r=0,01 atau 1%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada RB standar berbasis Clifford dan tidak menguraikan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar estimasi EPG pada 10B dan pembanding untuk interleaved RB pada 10C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap A dan B sebagai parameter noise gerbang, padahal keduanya menyerap kontribusi persiapan dan pembacaan dalam model fit.</p>
  </details>
  <details>
  <summary><h3>B. Ekstraksi error per gerbang (EPG) tahan terhadap error SPAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penurunan estimasi error rata-rata gerbang fisik dari hasil RB Clifford dengan memperhitungkan banyaknya gerbang fisik per Clifford.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi EPG dari infidelitas RB dan jumlah rata-rata gerbang fisik penyusun Clifford, serta menyatakan asumsi pembagiannya.</p>
  <h4>Poin bahasan</h4><p>Fit RB mengisolasi parameter peluruhan p dari offset SPAM A dan B, sehingga estimasi r_C tidak bergantung langsung pada besaran offset tersebut. Jika setiap Clifford tersusun dari rata-rata g gerbang fisik yang setara, pendekatan EPG adalah r_g≈r_C/g, tetapi pembagian ini tidak memisahkan error gerbang yang berlainan (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>r_C adalah infidelitas rata-rata per Clifford, r_g adalah estimasi infidelitas rata-rata per gerbang fisik, dan g adalah jumlah rata-rata gerbang fisik per Clifford; ketiganya tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_C=(d−1)(1−p)/d; r_g≈r_C/g. Langkah 1: hitung r_C dari p hasil fit RB. Langkah 2: bagi r_C dengan g; jika d=2, p=0,99, dan g=1,875, maka r_g≈0,005/1,875=0,002666666666666667.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p=0,99 pada sistem kubit, r_C=0,005; dengan g=1,875, estimasi r_g≈0,002666666666666667 atau sekitar 0,2666666666666667%. Latihan: jika r_C=0,006 dan g=2, hitung r_g (Jawaban: r_g≈0,003 atau 0,3%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas estimasi EPG dari rata-rata RB dan tidak menguraikan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan hasil protokol 10A dan menyediakan konteks pembanding bagi pengukuran gerbang spesifik pada 10C.</p>
  <h4>Kesalahan umum</h4><p>Membagi r_C dengan jumlah gerbang fisik tanpa menyatakan asumsi bahwa error tiap gerbang dianggap setara.</p>
  </details>
  <details>
  <summary><h3>C. Interleaved RB untuk mengukur fidelity satu gerbang spesifik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penyisipan gerbang target secara bergantian dengan gerbang Clifford acak untuk mengestimasi kinerja gerbang tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung estimasi infidelitas gerbang target dari rasio parameter peluruhan interleaved dan referensi serta mengenali syarat interpretasinya.</p>
  <h4>Poin bahasan</h4><p>Interleaved RB membandingkan parameter peluruhan p_int dari urutan yang menyisipkan gerbang target dengan p_ref dari RB referensi. Estimasi infidelitas gerbang target adalah r_t≈(d−1)(1−p_int/p_ref)/d dalam kondisi noise yang sesuai dengan asumsi protokol, sehingga hasilnya bukan pengukuran bebas asumsi (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>p_int dan p_ref adalah parameter peluruhan tanpa satuan untuk data interleaved dan referensi, d adalah dimensi sistem, dan r_t adalah estimasi infidelitas gerbang target tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>r_t≈(d−1)(1−p_int/p_ref)/d. Langkah 1: hitung rasio p_int/p_ref. Langkah 2: masukkan rasio ke rumus; untuk d=2, p_ref=0,99, dan p_int=0,9801, rasio=0,99 dan r_t≈0,005.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p_ref=0,99, p_int=0,9801, dan d=2, r_t≈(1)(1−0,9801/0,99)/2=0,005 atau 0,5%. Latihan: jika p_int/p_ref=0,98 untuk d=2, hitung r_t (Jawaban: r_t≈0,01 atau 1%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas estimasi interleaved RB dan tidak menguraikan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini memakai kerangka peluruhan 10A dan melengkapi gambaran benchmarking sebelum XEB pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan rasio peluruhan sebagai fidelity gerbang target yang eksak tanpa memeriksa asumsi noise dan batas validitas estimasi.</p>
  </details>
  <details>
  <summary><h3>D. Cross-Entropy Benchmarking (XEB) pada sirkuit acak dalam</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perbandingan probabilitas keluaran terukur dengan distribusi keluaran ideal untuk sirkuit acak dalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung linear XEB fidelity dari probabilitas ideal dan frekuensi hasil ukur pada contoh berskala kecil.</p>
  <h4>Poin bahasan</h4><p>Untuk sirkuit pada n kubit, linear XEB dihitung sebagai F_XEB=2^n⟨P_U(x)⟩_sampel−1, dengan P_U(x) probabilitas ideal keluaran x dan rata-rata diambil atas sampel hasil ukur. XEB menilai korelasi sampel dengan distribusi ideal dan tidak identik dengan infidelitas gerbang RB (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah kubit, x adalah string bit hasil ukur, P_U(x) adalah probabilitas ideal tanpa satuan, dan F_XEB adalah skor tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>F_XEB=2^n(Σ_x N_x P_U(x)/N)−1, dengan N_x jumlah kemunculan x dan N jumlah sampel. Langkah 1: hitung rata-rata P_U(x) berbobot frekuensi. Langkah 2: kalikan dengan 2^n lalu kurangi 1; untuk n=1, probabilitas ideal 0,75 dan 0,25, serta frekuensi 3 dan 1, hasilnya 2[(3×0,75+1×0,25)/4]−1=0,25.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk distribusi ideal satu kubit P_U(0)=0,75 dan P_U(1)=0,25, empat sampel dengan tiga hasil 0 dan satu hasil 1 memberi F_XEB=0,25. Latihan: dengan distribusi yang sama, jika dua sampel keduanya 0, hitung F_XEB (Jawaban: F_XEB=0,5).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada definisi dan hitungan linear XEB serta tidak menguraikan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melengkapi metode interleaved RB pada 10C dan menyiapkan perbandingan metrik pada 10E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung XEB dari jumlah sampel saja tanpa menggunakan probabilitas ideal P_U(x) untuk setiap hasil.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan metrik infidelity 1−F terhadap trace distance</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pembedaan infidelitas berbasis fidelity dan trace distance sebagai ukuran perbedaan keadaan kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung kedua metrik untuk pasangan keadaan yang ditentukan dan menunjukkan bahwa nilainya tidak dapat dipertukarkan.</p>
  <h4>Poin bahasan</h4><p>Untuk keadaan rho dan sigma, infidelitas dapat ditulis 1−F(rho,sigma), sedangkan trace distance adalah D(rho,sigma)=½||rho−sigma||_1. Untuk keadaan murni terkait rotasi sudut theta, infidelitas sin²(theta/2) dan trace distance |sin(theta/2)| memiliki ketergantungan berbeda terhadap theta (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>F adalah fidelity tanpa satuan, D adalah trace distance tanpa satuan, ||·||_1 adalah norma jejak, dan theta adalah sudut rotasi dalam radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk rotasi keadaan murni: 1−F=sin²(theta/2), D=|sin(theta/2)|. Langkah 1: hitung u=|sin(theta/2)|. Langkah 2: tetapkan D=u dan 1−F=u²; untuk theta=0,2 rad, u=0,09983341664682815, sehingga D=0,09983341664682815 dan 1−F=0,009966711079379185.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk theta=0,2 rad, D=|sin(0,1)|=0,09983341664682815, sedangkan 1−F=sin²(0,1)=0,009966711079379185. Latihan: jika u=0,2 pada hubungan keadaan murni tersebut, tentukan D dan 1−F (Jawaban: D=0,2 dan 1−F=0,04).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada definisi metrik dan contoh keadaan murni, serta tidak menguraikan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menafsirkan metrik yang digunakan dalam hasil RB pada 10A sampai 10C dan membedakannya dari skor XEB pada 10D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 1−F dengan trace distance, padahal pada contoh rotasi murni keduanya bernilai u² dan u.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Quantum Process Tomography (QPT) dan Gate Set Tomography</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada model matematis, biaya pengukuran, dan pemilihan metode karakterisasi kanal kuantum, tanpa menguraikan konstruksi perangkat eksperimen secara penuh.</p>
  <details>
  <summary><h3>A. Rekonstruksi matriks chi atau Pauli Transfer Matrix (PTM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada representasi kanal kuantum dalam basis operator dan langkah memperoleh koefisiennya dari data pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung elemen PTM kanal satu qubit dari citra operator Pauli dan mengenali jumlah parameter matriks chi.</p>
  <h4>Poin bahasan</h4><p>Untuk basis operator Pauli satu qubit, kanal ditulis sebagai E(ρ) = Σₘₙ χₘₙ PₘρPₙ†, sedangkan PTM memakai Rᵢⱼ = Tr[PᵢE(Pⱼ)]/2 dengan P₀ = I dan P₁,₂,₃ = X,Y,Z. Kanal depolarisasi dengan parameter p memiliki PTM diag(1, 1−p, 1−p, 1−p), sehingga koherensi dan kontraksi komponen Bloch dapat diperiksa dari matriks tersebut. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah kanal kuantum, χ adalah matriks koefisien proses, Pᵢ adalah operator Pauli tanpa satuan, dan Rᵢⱼ adalah elemen PTM tanpa satuan; Tr menyatakan jejak matriks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rᵢⱼ = Tr[PᵢE(Pⱼ)]/2. Langkah 1: siapkan data keluaran kanal untuk masukan operator basis Pⱼ. Langkah 2: hitung jejak PᵢE(Pⱼ), lalu bagi dua untuk mengisi Rᵢⱼ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kanal depolarisasi dengan p = 0,2, elemen R₁₁ = R₂₂ = R₃₃ = 1−0,2 = 0,8 dan R₀₀ = 1. Jawaban: R = diag(1; 0,8; 0,8; 0,8). Latihan: hitung R₁₁ bila p = 0,1 (Jawaban: 0,9).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan berhenti pada representasi kanal dan rekonstruksi aljabar, tanpa membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 11B tentang skala jumlah pengukuran.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menghilangkan faktor 1/2 pada definisi PTM satu qubit dengan basis Pauli tak ternormalisasi, sehingga elemen matriks menjadi dua kali nilai yang benar.</p>
  </details>
  <details>
  <summary><h3>B. Kebutuhan jumlah pengukuran yang tumbuh eksponensial 16ⁿ</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pertumbuhan parameter proses generik saat karakterisasi kanal n qubit dengan QPT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah elemen proses generik untuk jumlah qubit tertentu dan membedakannya dari jumlah pengaturan eksperimen aktual.</p>
  <h4>Poin bahasan</h4><p>Ruang Hilbert n qubit berdimensi d = 2ⁿ, sehingga matriks proses generik berukuran d² × d² dan memiliki d⁴ = 16ⁿ elemen sebelum kendala fisik diterapkan. Angka 16ⁿ menyatakan skala parameter proses, bukan jaminan bahwa setiap protokol memerlukan tepat 16ⁿ pengaturan pengukuran independen. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah qubit, d = 2ⁿ adalah dimensi ruang Hilbert, dan 16ⁿ = d⁴ adalah jumlah elemen matriks proses generik yang tak dibatasi kendala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Nₚ = d⁴ = (2ⁿ)⁴ = 16ⁿ. Langkah 1: tetapkan n dan hitung d = 2ⁿ. Langkah 2: hitung Nₚ = d⁴; untuk n = 2, Nₚ = 4⁴ = 256.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 3 qubit, d = 2³ = 8 dan Nₚ = 8⁴ = 4096 elemen. Jawaban: matriks proses generik berukuran 64 × 64 dengan 4096 elemen sebelum kendala fisik. Latihan: hitung Nₚ untuk n = 2 (Jawaban: 256).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengukur pertumbuhan parameter QPT, tanpa membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini melanjutkan 11A dan menyiapkan pembahasan bias SPAM pada 11C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut 16ⁿ sebagai jumlah pengaturan pengukuran yang selalu wajib, padahal angka itu menghitung elemen proses generik dan rancangan eksperimen dapat memakai pengelompokan atau kendala.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan QPT akibat ketidakpastian state preparation (SPAM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada bagaimana kesalahan penyiapan keadaan dan pengukuran dapat tercampur dengan estimasi kanal QPT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung bias sederhana pada probabilitas hasil ukur akibat salah penyiapan keadaan.</p>
  <h4>Poin bahasan</h4><p>QPT standar mengasumsikan keadaan masukan dan pengukuran diketahui, sehingga kesalahan state preparation and measurement (SPAM) dapat salah diatribusikan kepada kanal yang diuji. Untuk masukan |0⟩ yang sebenarnya disiapkan sebagai ρ = (1−ε)|0⟩⟨0| + ε|1⟩⟨1|, probabilitas hasil 0 setelah kanal identitas dan pengukuran ideal adalah 1−ε, bukan satu. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>SPAM adalah ketidakpastian penyiapan keadaan dan pengukuran; ε adalah probabilitas salah penyiapan, tanpa satuan, dengan 0 ≤ ε ≤ 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(0) = Tr[|0⟩⟨0|ρ] = 1−ε. Langkah 1: substitusikan campuran ρ ke dalam jejak. Langkah 2: gunakan ⟨0|1⟩ = 0 sehingga hanya suku (1−ε) yang tersisa.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ε = 0,03, maka P(0) = 1−0,03 = 0,97. Jawaban: QPT yang menganggap persiapan ideal dapat salah menafsirkan kehilangan probabilitas 0,03 sebagai efek kanal. Latihan: hitung P(0) untuk ε = 0,08 (Jawaban: 0,92).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas bias SPAM pada asumsi rekonstruksi, tanpa membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 11B dan menjadi alasan metodologis bagi GST pada 11D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap keluaran QPT selalu mengidentifikasi kanal fisik secara terpisah dari kesalahan persiapan dan pengukuran, padahal keduanya dapat saling tertukar dalam data.</p>
  </details>
  <details>
  <summary><h3>D. Gate Set Tomography (GST) untuk karakterisasi bebas SPAM</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada estimasi bersama gerbang, persiapan, dan pengukuran melalui rangkaian gerbang yang dirancang untuk mengidentifikasi satu set operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan objek yang diestimasi GST serta mengidentifikasi bahwa hasilnya memiliki kebebasan gauge.</p>
  <h4>Poin bahasan</h4><p>GST mencocokkan probabilitas hasil rangkaian gerbang dengan model yang mengestimasi operasi gerbang, keadaan awal, dan pengukuran secara bersama, sehingga tidak perlu menganggap SPAM telah diketahui sebelumnya. Kebebasan gauge berarti transformasi serentak pada representasi keadaan, gerbang, dan pengukuran dapat mempertahankan semua probabilitas rangkaian, sehingga interpretasi parameter perlu memakai konvensi gauge yang dinyatakan. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>GST adalah tomografi set gerbang; SPAM mencakup penyiapan dan pengukuran; gauge adalah redundansi representasi yang tidak mengubah probabilitas hasil eksperimen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pr(k|s) = ⟨⟨Eₖ|Gₘ⋯G₁|ρ⟩⟩. Langkah 1: bentuk prediksi probabilitas untuk setiap rangkaian s dari model persiapan, gerbang, dan efek ukur. Langkah 2: estimasikan parameter bersama dengan mencocokkan prediksi pada frekuensi hasil ukur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk model satu qubit, misalkan ρ = |0⟩⟨0|, G = I, dan E₀ = |0⟩⟨0|. Maka Pr(0|G) = Tr[E₀G(ρ)] = 1. Jawaban: prediksi hasil 0 adalah 1 dalam model ideal; GST mengestimasi komponen model bersama dari data rangkaian. Latihan: jika Pr(0|G) terukur 0,96, berapa frekuensi relatif hasil 1? (Jawaban: 0,04).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan prinsip estimasi bersama dan gauge, tanpa membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 11C dan menyediakan pembanding untuk pemilihan RB pada 11E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyebut GST sepenuhnya bebas asumsi SPAM, padahal GST mengestimasi SPAM bersama gerbang dan tetap bergantung pada rancangan serta model eksperimen.</p>
  </details>
  <details>
  <summary><h3>E. Kapan memakai RB cepat dibanding tomografi lengkap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada keputusan memilih randomized benchmarking (RB) untuk estimasi kinerja agregat atau tomografi untuk deskripsi kanal yang lebih lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fidelitas rata-rata satu qubit dari parameter RB dan menyebutkan informasi yang dikorbankan dibanding QPT.</p>
  <h4>Poin bahasan</h4><p>RB mengestimasi peluruhan probabilitas keberhasilan terhadap panjang rangkaian acak, dan pada model depolarisasi satu qubit berlaku Favg = (1+p)/2 untuk parameter peluruhan p. RB sesuai untuk evaluasi kinerja agregat yang relatif efisien, sedangkan QPT dipilih bila diperlukan informasi struktur kanal, dengan biaya data dan sensitivitas SPAM yang lebih besar. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>RB adalah randomized benchmarking; p adalah parameter peluruhan tanpa satuan; Favg adalah fidelitas rata-rata gerbang tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Favg = (1+p)/2 untuk satu qubit pada model depolarisasi. Langkah 1: estimasikan p dari peluruhan data RB. Langkah 2: masukkan p ke rumus untuk memperoleh Favg.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil pencocokan RB memberi p = 0,98, maka Favg = (1+0,98)/2 = 0,99. Jawaban: fidelitas rata-rata model adalah 0,99 atau 99%. Latihan: hitung Favg untuk p = 0,94 (Jawaban: 0,97 atau 97%).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membandingkan tujuan dan keluaran RB dengan QPT, tanpa membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup Bab 11 setelah 11D, dengan RB sebagai alternatif untuk tujuan ukur kinerja agregat.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menafsirkan parameter RB sebagai rekonstruksi lengkap kanal, padahal satu nilai peluruhan tidak menentukan seluruh matriks chi atau PTM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dynamical Decoupling (DD) untuk Memperpanjang Koherensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana pulsa kendali selama waktu diam mengubah akumulasi fase akibat derau dekoheren, serta kapan manfaatnya dikalahkan oleh derau dan kesalahan pulsa tambahan.</p>
  <details>
  <summary><h3>A. Prinsip pembalikan fasa spin echo untuk membatalkan derau lambat</h3></summary>
  <p><strong>Catatan:</strong> Spin echo membalik tanda akumulasi fase akibat detuning yang hampir konstan selama satu siklus kendali, sehingga fase sebelum dan sesudah pulsa dapat saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung fase tanpa pulsa dan menunjukkan pembatalan idealnya setelah satu pulsa π untuk detuning konstan.</p>
  <h4>Poin bahasan</h4><p>Untuk detuning frekuensi sudut konstan Δω, pulsa π pada sumbu x di tengah waktu T membalik tanda kontribusi fase pada paruh kedua, sehingga fase bersih idealnya nol. Pembatalan ini tidak menghilangkan derau yang berubah nyata selama siklus atau kesalahan pulsa. (Sakurai &amp; Napolitano, 2020, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>T adalah waktu evolusi dalam sekon (s), Δω adalah detuning sudut dalam radian per sekon (rad s⁻¹), dan φ adalah fase dalam radian (rad); pulsa π adalah rotasi sudut π radian.</p>
  <h4>Rumus &amp; prosedur</h4><p>φ(T)=Δω∫₀ᵀ y(t)dt, dengan y(t)=+1 untuk 0≤t di bawah T/2 dan y(t)=−1 untuk T/2≤t≤T; maka φ(T)=Δω(T/2−T/2)=0. Langkah 1: hitung fase paruh pertama, φ₁=ΔωT/2. Langkah 2: hitung fase paruh kedua, φ₂=−ΔωT/2, lalu jumlahkan φ₁+φ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T=20 μs dan Δf=1 kHz, fase tanpa pulsa ialah 2πΔfT=0,04π rad≈0,125664 rad; dengan pulsa π ideal di tengah, fase bersihnya 0 rad. Latihan: jika Δf=2 kHz dan T=10 μs, berapakah fase tanpa pulsa dan fase echo ideal? (Jawaban: fase tanpa pulsa 0,04π rad≈0,125664 rad; fase echo ideal 0 rad.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada pembatalan detuning lambat oleh satu pulsa ideal dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi landasan bagi 12B yang memperluas pembalikan fase ke sekuens multi-pulsa.</p>
  <h4>Kesalahan umum</h4><p>Menganggap spin echo membatalkan derau pada semua frekuensi adalah keliru karena pembatalan idealnya berlaku untuk komponen yang berubah lambat relatif terhadap waktu siklus.</p>
  </details>
  <details>
  <summary><h3>B. Sekuens multi-pulsa CPMG dan XY4/XY8 selama waktu diam (idle)</h3></summary>
  <p><strong>Catatan:</strong> CPMG dan XY4/XY8 menyisipkan pulsa selama interval idle untuk membentuk fungsi modulasi fase, dengan pilihan sumbu pulsa yang memengaruhi respons terhadap kesalahan kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi jumlah dan sumbu pulsa pada CPMG, XY4, serta XY8, lalu menghitung jarak waktu antarpulsa untuk interval idle yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Pada CPMG, pulsa π berulang umumnya memakai satu sumbu rotasi, sedangkan XY4 memakai urutan sumbu X,Y,X,Y dan XY8 dapat memakai urutan X,Y,X,Y,Y,X,Y,X. Sekuens tersebut diterapkan di dalam interval idle, bukan sebagai pengganti pulsa gerbang logika yang diperlukan oleh algoritme. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Idle adalah interval tanpa gerbang logika yang disengaja; N adalah jumlah pulsa π (bilangan bulat tanpa satuan), T adalah durasi idle dalam sekon, dan τ adalah jarak antarpulsa dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pulsa yang ditempatkan simetris, tⱼ=(j−1/2)T/N, dengan j=1,…,N; jarak antara pulsa berurutan adalah τ=T/N. Langkah 1: bagi T dengan N untuk memperoleh τ. Langkah 2: gunakan tⱼ untuk menentukan waktu setiap pulsa di dalam interval idle.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk T=40 μs dan N=4, τ=40/4=10 μs, sedangkan waktu pulsa simetris ialah 5, 15, 25, dan 35 μs. Latihan: untuk T=24 μs dengan XY8, berapakah τ? (Jawaban: τ=24/8=3 μs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi uraian pada urutan dan penempatan pulsa selama idle dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan prinsip 12A dan menyiapkan pembahasan pemilihan τ pada 12C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap XY8 sebagai delapan pulsa pada satu sumbu mengabaikan pergiliran sumbu yang menjadi bagian dari definisi urutan tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan jarak antar pulsa tau terhadap frekuensi potong bath</h3></summary>
  <p><strong>Catatan:</strong> Jarak antarpulsa menentukan rentang frekuensi derau yang paling efektif dilemahkan, sehingga pemilihannya perlu dibandingkan dengan frekuensi karakteristik bath dan bukan ditetapkan secara sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengubah frekuensi karakteristik dalam hertz menjadi skala waktu antarpulsa dan mengevaluasi pilihan τ terhadap skala tersebut.</p>
  <h4>Poin bahasan</h4><p>Untuk pulsa berjarak τ, skala frekuensi karakteristik filter sering diperkirakan berorde 1/(2τ) dalam hertz, dengan rincian respons bergantung pada urutan pulsa dan definisi filter. Jika komponen derau dominan berada di bawah frekuensi karakteristik bath, memperkecil τ dapat menggeser respons kendali ke frekuensi lebih tinggi, tetapi manfaatnya harus ditimbang terhadap kesalahan pulsa. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>τ adalah jarak antarpulsa dalam sekon (s), f_c adalah frekuensi potong atau frekuensi karakteristik bath dalam hertz (Hz), dan f_DD≈1/(2τ) adalah perkiraan skala frekuensi kendali dalam hertz.</p>
  <h4>Rumus &amp; prosedur</h4><p>f_DD≈1/(2τ), sehingga syarat perkiraan f_DD di atas f_c memberikan τ di bawah 1/(2f_c). Langkah 1: masukkan f_c dalam Hz untuk menghitung batas τ. Langkah 2: pilih τ di bawah batas tersebut dan periksa bahwa jumlah pulsa serta kesalahan kendali masih dapat diterima.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f_c=100 kHz, batas perkiraan ialah τ di bawah 1/(2×100 000 Hz)=5 μs; pilihan τ=2 μs memberi f_DD≈250 kHz. Latihan: untuk f_c=50 kHz, berapakah batas atas τ menurut perkiraan ini? (Jawaban: τ di bawah 10 μs.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini memakai skala frekuensi karakteristik sebagai panduan pemilihan dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan jadwal pulsa dari 12B dan mengantar ke kompromi kesalahan pulsa pada 12D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan 1/(2τ) dengan frekuensi potong eksak untuk setiap sekuens keliru karena bentuk filter bergantung pada urutan dan definisi frekuensi yang digunakan.</p>
  </details>
  <details>
  <summary><h3>D. Keterbatasan DD akibat error tambahan dari pulsa itu sendiri</h3></summary>
  <p><strong>Catatan:</strong> Pulsa yang tidak ideal dapat menambahkan galat rotasi, sehingga penambahan jumlah pulsa untuk menekan derau lingkungan dapat justru memperburuk hasil kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan peluang galat keadaan akibat galat sudut koheren yang terakumulasi pada N pulsa sejenis.</p>
  <h4>Poin bahasan</h4><p>Jika setiap pulsa memiliki galat sudut koheren ε pada sumbu yang sama, pendekatan batas terburuk memberi galat sudut total sekitar Nε. Untuk keadaan awal |0⟩ yang mengalami rotasi residual sudut δ, peluang transisi ke |1⟩ adalah sin²(δ/2), sehingga hasil aktual bergantung pada orientasi dan korelasi galat pulsa. (Sakurai &amp; Napolitano, 2020, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>N adalah jumlah pulsa tanpa satuan, ε dan δ adalah galat sudut dalam radian (rad), dan P₁ adalah peluang transisi ke |1⟩ tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>δ≈Nε dan P₁=sin²(δ/2). Langkah 1: perkirakan δ dari jumlah pulsa dan galat per pulsa. Langkah 2: substitusikan δ ke persamaan P₁ untuk menghitung peluang transisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N=20 dan ε=0,01 rad, δ≈0,20 rad dan P₁=sin²(0,10)≈0,0099667, atau sekitar 0,99667%. Latihan: untuk N=10 dan ε=0,02 rad, hitung P₁ dengan model yang sama. (Jawaban: δ≈0,20 rad dan P₁=sin²(0,10)≈0,0099667, atau sekitar 0,99667%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi analisis pada galat sudut koheren sebagai ilustrasi dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menilai batas praktis pilihan τ pada 12C dan menjadi pengantar evaluasi eksperimen pada 12E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap galat setiap pulsa selalu saling meniadakan adalah keliru karena galat koheren yang searah dapat terakumulasi.</p>
  </details>
  <details>
  <summary><h3>E. Peningkatan praktis waktu koherensi pada eksperimen superkonduktor</h3></summary>
  <p><strong>Catatan:</strong> Penilaian peningkatan koherensi pada qubit superkonduktor harus membandingkan waktu dekoherensi tanpa DD dan dengan DD pada kondisi pengukuran yang sama, serta menyatakan metrik yang digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor peningkatan waktu koherensi dan persentase perubahannya dari dua nilai pengukuran yang dinyatakan eksplisit.</p>
  <h4>Poin bahasan</h4><p>Pada eksperimen, perbandingan T₂* tanpa DD dan T₂ dengan echo atau DD menunjukkan peningkatan yang terukur hanya jika protokol pengukuran dan definisi waktu koherensi dinyatakan. Nilainya bergantung pada perangkat, kondisi operasi, dan sekuens, sehingga contoh angka tidak boleh diperlakukan sebagai hasil universal untuk semua qubit superkonduktor. (Nielsen &amp; Chuang, 2010, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>T₂* adalah waktu dephasing yang terukur tanpa refokusasi (s), T₂ adalah waktu koherensi hasil protokol refokusasi (s), G=T₂/T₂* adalah faktor peningkatan tanpa satuan, dan persentase peningkatan adalah 100(G−1)%.</p>
  <h4>Rumus &amp; prosedur</h4><p>G=T₂/T₂* dan peningkatan=100[(T₂−T₂*)/T₂*]%. Langkah 1: samakan satuan kedua waktu lalu hitung rasionya. Langkah 2: kurangi satu dari G dan kalikan 100% untuk memperoleh peningkatan relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai contoh hitung ilustratif, jika pengukuran memberi T₂*=20 μs tanpa DD dan T₂=80 μs dengan echo, maka G=80/20=4 dan peningkatan relatif=100[(80−20)/20]%=300%. Latihan: jika T₂*=25 μs dan T₂=75 μs, berapakah G dan persentase peningkatannya? (Jawaban: G=3 dan peningkatan relatif=200%.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas interpretasi perbandingan waktu koherensi pada eksperimen superkonduktor dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini merangkum manfaat dan batas praktis yang dibahas pada 12A sampai 12D.</p>
  <h4>Kesalahan umum</h4><p>Menyebut perubahan dari 20 μs menjadi 80 μs sebagai peningkatan 400% keliru karena nilai akhirnya 400% dari awal, sedangkan peningkatan relatifnya 300%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Error Mitigation 1: Zero-Noise Extrapolation (ZNE)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Zero-Noise Extrapolation (ZNE) sebagai metode mitigasi galat NISQ yang memperkirakan nilai observabel pada tingkat noise nol dari pengukuran pada beberapa tingkat noise terkalibrasi, tanpa menguraikan implementasi penuh koreksi galat kuantum.</p>
  <details>
  <summary><h3>A. Perbedaan quantum error mitigation (NISQ) dan error correction (FTQC)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ZNE sebagai koreksi estimasi berbasis pemrosesan data dari koreksi galat kuantum yang memakai redundansi keadaan dan operasi pemulihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan ZNE dan koreksi galat kuantum berdasarkan sumber daya, keluaran, dan jaminan perlindungan informasinya.</p>
  <h4>Poin bahasan</h4><p>Mitigasi galat mengolah hasil beberapa eksekusi sirkuit bising untuk mengurangi bias estimasi, tetapi tidak memulihkan setiap keadaan kuantum yang telah rusak. Koreksi galat kuantum mengodekan informasi logis ke ruang keadaan lebih besar dan menggunakan sindrom untuk mendeteksi serta mengoreksi galat, dengan overhead sumber daya tambahan (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>NISQ adalah rezim perangkat kuantum bising skala menengah; FTQC adalah komputasi kuantum toleran-galat; galat estimasi dinyatakan sebagai selisih tak berdimensi antara nilai estimasi dan nilai acuan observabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mitigasi: \(\hat E_{\mathrm{mit}}=\sum_i w_i\hat E(\lambda_i)\); koreksi galat: \(\Pr(\text{galat logis}) di bawah p_{\mathrm{ambang}}\) merupakan sasaran toleransi, bukan rumus ZNE. Langkah 1: ukur observabel pada beberapa skala noise \(\lambda_i\). Langkah 2: gabungkan estimasi dengan bobot \(w_i\), tanpa mengklaim bahwa keadaan fisik telah dipulihkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengukuran bising menghasilkan \(\hat E(1)=0{,}70\) dan \(\hat E(2)=0{,}50\), ekstrapolasi linier memberi estimasi nol-noise \(0{,}90\), bukan keadaan kuantum yang telah dikoreksi. Latihan: apakah ZNE sendiri membuat satu eksekusi sirkuit bebas galat? (Jawaban: tidak, ZNE memperkirakan nilai observabel melalui gabungan hasil pengukuran.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan kode koreksi galat, ambang toleransi perangkat tertentu, detail material fabrikasi, maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar konseptual bagi 13B tentang cara mengubah skala noise sebelum melakukan ekstrapolasi pada 13C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menyebut ZNE sebagai koreksi galat yang memulihkan keadaan kuantum pada setiap eksekusi.</p>
  </details>
  <details>
  <summary><h3>B. Teknik penskalaan noise: peregangan pulsa dan unitary folding</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menghasilkan beberapa tingkat noise efektif sambil mempertahankan operasi ideal yang dituju sirkuit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor penskalaan noise dan jumlah operasi hasil unitary folding untuk satu gerbang ideal.</p>
  <h4>Poin bahasan</h4><p>Pada peregangan pulsa, durasi pulsa gerbang diperbesar dengan bentuk pulsa yang tetap sesuai kalibrasi, sehingga paparan terhadap noise selama gerbang dapat meningkat tanpa mengubah operasi ideal secara sengaja. Pada unitary folding, pasangan gerbang ideal dan inversnya disisipkan karena \(UU^\dagger=I\), sehingga operasi ideal tetap sama sementara jumlah lokasi yang terpapar noise bertambah (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>\(\lambda\) adalah faktor skala noise tak berdimensi dengan nilai acuan 1; \(t_g\) adalah durasi gerbang dalam sekon; \(U\) adalah operator uniter tak berdimensi; \(k\) adalah bilangan bulat tak negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Peregangan: \(t_g&#x27;=s t_g\), dengan \(s\geq1\); unitary folding: \(U_k=(UU^\dagger)^kU=U\), dengan jumlah gerbang \(2k+1\) untuk setiap gerbang \(U\). Langkah 1: pilih faktor skala \(s\) atau bilangan lipatan \(k\). Langkah 2: ukur keluaran pada tiap skala dan catat faktor noise aktual yang telah dikalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk gerbang berdurasi \(40\,\text{ns}\) yang diregangkan dengan \(s=1{,}5\), durasi baru \(60\,\text{ns}\); untuk satu gerbang \(U\) dengan \(k=2\), rangkaian \(UU^\dagger UU^\dagger U\) memuat 5 gerbang dan setara idealnya dengan \(U\). Latihan: berapa gerbang diperlukan untuk \(k=3\)? (Jawaban: \(2(3)+1=7\) gerbang.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merinci kalibrasi perangkat keras, kompensasi pulsa tingkat rendah, atau model noise spesifik untuk tiap platform.</p>
  <h4>Keterkaitan</h4><p>Subbab ini meneruskan pembedaan pada 13A dan menyediakan data berskala noise untuk pemodelan ekstrapolasi pada 13C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menganggap penambahan durasi pulsa selalu menghasilkan faktor noise yang tepat sama dengan faktor peregangan durasi.</p>
  </details>
  <details>
  <summary><h3>C. Ekstrapolasi linier, polinomial, dan eksponensial ke noise nol</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan model fungsi nilai observabel terhadap skala noise dan menunjukkan bahwa hasil pada \(\lambda=0\) bergantung pada asumsi model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung intersep linier dari dua titik serta membedakan bentuk model linier, polinomial, dan eksponensial.</p>
  <h4>Poin bahasan</h4><p>Model linier memakai \(E(\lambda)=a+b\lambda\), sedangkan model polinomial dapat memasukkan kelengkungan melalui suku berpangkat lebih tinggi dan memerlukan titik data yang cukup untuk menentukan koefisien. Model eksponensial seperti \(E(\lambda)=A e^{-c\lambda}+d\) mengasumsikan bentuk peluruhan tertentu, sehingga kecocokan data dan validitas rentang ekstrapolasi harus diperiksa (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>\(E(\lambda)\) adalah nilai harapan observabel pada skala noise \(\lambda\); \(E(0)\) adalah estimasi ideal; \(a,b,c,d,A\) adalah parameter model, dengan \(\lambda\) tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Linier: \(E(0)=2E(1)-E(2)\); polinomial: \(E(\lambda)=a+b\lambda+c\lambda^2\); eksponensial: \(E(\lambda)=A e^{-c\lambda}+d\). Langkah 1: tentukan model dan ukur data pada skala noise yang diperlukan untuk menentukan parameternya. Langkah 2: evaluasi model terpasang pada \(\lambda=0\) dan laporkan ketidakpastiannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data linier \(E(1)=0{,}80\) dan \(E(2)=0{,}60\), diperoleh \(E(0)=2(0{,}80)-0{,}60=1{,}00\). Latihan: jika \(E(1)=0{,}70\) dan \(E(2)=0{,}50\), berapa intersep liniernya? (Jawaban: \(2(0{,}70)-0{,}50=0{,}90\).)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada bentuk model dan perhitungan intersep, bukan pemilihan model otomatis atau jaminan bahwa model yang dipilih benar secara fisik.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan skala noise yang dibentuk pada 13B dan menjadi dasar analisis variansi akibat ekstrapolasi pada 13D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menganggap intersep hasil pencocokan pasti sama dengan nilai ideal tanpa memperhitungkan ketidakcocokan model.</p>
  </details>
  <details>
  <summary><h3>D. Overhead sampling tambahan dan variansi akibat ekstrapolasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengukur bagaimana kombinasi hasil pada skala noise berbeda dapat memperbesar variansi estimasi dan menuntut lebih banyak pengambilan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung variansi intersep linier dari dua pengukuran independen dan menentukan pengali variansinya terhadap satu pengukuran.</p>
  <h4>Poin bahasan</h4><p>Untuk pengukuran independen dengan variansi \(\sigma_i^2\), variansi kombinasi berbobot \(\sum_iw_i\hat E_i\) adalah \(\sum_iw_i^2\sigma_i^2\). Bobot ekstrapolasi dapat membuat variansi intersep lebih besar daripada variansi pengukuran tunggal, sehingga pengurangan galat statistik memerlukan lebih banyak shot atau alokasi shot yang dioptimalkan (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Variansi \(\sigma^2\) adalah kuadrat simpangan baku dan tak berdimensi untuk observabel tak berdimensi; shot adalah satu eksekusi pengukuran sirkuit; \(w_i\) adalah bobot tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua skala \(1,2\), \(\hat E(0)=2\hat E(1)-\hat E(2)\) dan, jika keduanya independen, \(\operatorname{Var}[\hat E(0)]=4\sigma_1^2+\sigma_2^2\). Langkah 1: tentukan variansi tiap estimasi dari jumlah shot dan statistik hasil ukur. Langkah 2: kalikan variansi dengan kuadrat bobotnya, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(\sigma_1^2=\sigma_2^2=0{,}01\), variansi intersep adalah \(4(0{,}01)+0{,}01=0{,}05\), yaitu lima kali variansi salah satu pengukuran. Latihan: jika kedua variansi masing-masing \(0{,}002\), berapa variansi intersep? (Jawaban: \(4(0{,}002)+0{,}002=0{,}010\).)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas propagasi variansi untuk estimasi independen dan tidak membahas strategi alokasi shot optimal atau korelasi antarpengukuran.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengukur biaya statistik dari model ekstrapolasi pada 13C dan melengkapi pembahasan kegagalan ZNE pada 13E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menjumlahkan variansi dengan bobot biasa, bukan dengan kuadrat bobot ekstrapolasi.</p>
  </details>
  <details>
  <summary><h3>E. Kondisi kegagalan ZNE pada rezim noise terlalu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengidentifikasi keadaan ketika bias model, pelemahan sinyal, atau ketidakpastian data membuat perkiraan pada noise nol tidak dapat diandalkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali setidaknya dua tanda kuantitatif bahwa ekstrapolasi dari data bising menjadi tidak stabil atau bias.</p>
  <h4>Poin bahasan</h4><p>Ketika noise tinggi, sinyal observabel dapat melemah sampai selisih antartitik tidak lagi terbedakan dari fluktuasi sampling, sementara bentuk respons terhadap noise dapat menyimpang dari model ekstrapolasi. Ekstrapolasi juga gagal secara praktis bila rentang pengukuran terlalu jauh dari nol atau perubahan noise mengubah dinamika efektif sirkuit sehingga data tidak mengikuti satu kurva yang sesuai (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>Bias model adalah selisih sistematis antara nilai harapan model dan nilai sebenarnya; kondisi tidak stabil terjadi saat perubahan kecil pada data menghasilkan perubahan besar pada \(E(0)\); keduanya dinilai terhadap ketidakpastian estimasi observabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model linier dua titik, \(\hat E(0)=2\hat E(1)-\hat E(2)\); residu terhadap data validasi dapat ditulis \(r_i=\hat E(\lambda_i)-E_{\mathrm{model}}(\lambda_i)\). Langkah 1: bandingkan residu dan ketidakpastian pengukuran dengan besar sinyal antartitik. Langkah 2: jika ketidakpastian mendominasi atau hasil sangat berubah saat model maupun titik data diganti, jangan laporkan intersep sebagai nilai ideal yang andal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk peluruhan sebenarnya \(E(\lambda)=e^{-\lambda}\), data pada \(\lambda=2,3\) adalah sekitar \(0{,}135335\) dan \(0{,}049787\); ekstrapolasi linier memberi \(2(0{,}135335)-0{,}049787=0{,}220883\), jauh dari nilai ideal \(E(0)=1\). Latihan: apakah hasil ini membuktikan model linier sesuai? (Jawaban: tidak, karena model linier pada rentang noise tersebut sangat bias terhadap nilai pada nol.)</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas tanda kegagalan ekstrapolasi secara statistik dan pemodelan, bukan diagnosis perangkat keras atau metode mitigasi alternatif secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah 13D dengan menunjukkan kapan overhead sampling tidak cukup untuk menyelamatkan estimasi ZNE.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang harus dihindari adalah menyimpulkan ekstrapolasi berhasil hanya karena kurva cocok pada titik noise tinggi tanpa menguji kestabilan nilai intersep.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Error Mitigation 2: Probabilistic Error Cancellation (PEC)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas estimasi nilai harapan dengan pembatalan probabilistik galat, biaya sampling dan asumsi kanal noise yang diperlukan, tanpa mengulas teori mitigasi galat secara umum.</p>
  <details>
  <summary><h3>A. Representasi invers kanal noise sebagai kombinasi kuasi-probabilitas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menurunkan invers kanal bit-flip sebagai kombinasi bertanda dari operasi fisik yang dapat disampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung koefisien kuasi-probabilitas dan norma satu kanal untuk peluang bit-flip tertentu.</p>
  <h4>Poin bahasan</h4><p>Untuk kanal bit-flip dengan peluang q, kanal noise adalah N=(1−q)I+qX, dengan I kanal identitas dan X kanal konjugasi oleh gerbang Pauli X. Jika q di bawah 1/2, inversnya memiliki koefisien bertanda, sehingga sampling memilih operasi menurut nilai mutlak koefisien dan menyertakan tanda sebagai bobot estimator (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>q adalah peluang bit-flip tanpa satuan; I(ρ)=ρ; X(ρ)=XρX; N⁻¹ adalah peta linear invers; γ=Σᵢ|ηᵢ| adalah norma kuasi-probabilitas dan tak bersatuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>N⁻¹=[(1−q)I−qX]/(1−2q)=ηI I+ηX X; γ=|ηI|+|ηX|=1/(1−2q). Langkah 1: hitung ηI=(1−q)/(1−2q) dan ηX=−q/(1−2q). Langkah 2: ambil nilai mutlak kedua koefisien dan jumlahkan untuk memperoleh γ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk q=0,10, ηI=0,90/0,80=1,125 dan ηX=−0,10/0,80=−0,125, sehingga γ=1,250; peluang sampling I adalah 1,125/1,250=0,900 dan X adalah 0,100, dengan tanda estimator negatif untuk X. Latihan: hitung γ untuk q=0,05 (Jawaban: γ=1/0,90=1,111111…).</p>
  <h4>Batas Cakupan</h4><p>Cakupan berhenti pada invers kanal bit-flip satu qubit dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menjadi dasar bagi 14B yang menghitung dampak norma kuasi-probabilitas pada jumlah sampel.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap koefisien negatif ηX sebagai peluang fisik, padahal peluang sampling memakai nilai mutlak dan tanda dipertahankan pada estimator.</p>
  </details>
  <details>
  <summary><h3>B. Pengukuran sampling overhead γ² yang tumbuh eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan norma kuasi-probabilitas rangkaian dengan varians estimator dan kebutuhan sampel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor overhead sampling untuk rangkaian dengan jumlah lokasi noise dan γ yang diketahui.</p>
  <h4>Poin bahasan</h4><p>Untuk L lokasi noise dengan norma lokal γ yang sama, norma rangkaian terfaktorisasi menjadi Γ=γᴸ apabila noise tiap lokasi dimitigasi secara independen. Varians estimator berbobot meningkat hingga faktor Γ², sehingga untuk mempertahankan galat baku yang sama kebutuhan sampel dapat meningkat sebanding dengan γ²ᴸ (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>L adalah jumlah lokasi noise tanpa satuan; γ adalah norma kuasi-probabilitas per lokasi; Γ=γᴸ adalah norma total; overhead sampling Γ² adalah rasio jumlah sampel terhadap estimasi tanpa overhead, dalam kondisi batas varians yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Γ=γᴸ dan O=Γ²=γ²ᴸ. Langkah 1: hitung Γ dengan mengalikan γ sebanyak L kali. Langkah 2: kuadratkan Γ untuk memperoleh faktor overhead sampling.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γ=1,02 pada L=10 lokasi, Γ=1,02¹⁰=1,2189944199947573 dan O=1,02²⁰=1,485947395978885; overhead sekitar 1,486 kali. Latihan: untuk γ=1,10 dan L=2, hitung O (Jawaban: 1,10⁴=1,4641).</p>
  <h4>Batas Cakupan</h4><p>Cakupan hanya menghitung overhead ideal dari norma dan tidak mengestimasi korelasi noise atau biaya perangkat keras; tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 14A dan menjadi landasan untuk menilai prapemrosesan noise pada 14C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah memakai γᴸ sebagai overhead jumlah sampel, padahal faktor variansnya adalah γ²ᴸ.</p>
  </details>
  <details>
  <summary><h3>C. Penerapan twirling (Pauli twirling) untuk mengubah noise koheren ke Pauli</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana perata-rataan konjugasi Pauli mengubah rotasi koheren menjadi kanal dephasing efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung peluang kesalahan Pauli efektif dari sudut rotasi Z setelah Pauli twirling.</p>
  <h4>Poin bahasan</h4><p>Pauli twirling merata-ratakan kanal yang telah dikonjugasi oleh operator Pauli dan menghapus komponen silang tertentu dalam representasi kanal. Untuk rotasi Z dengan sudut θ, hasil twirling adalah campuran identitas dan Z dengan peluang Z sebesar sin²(θ/2), bukan penghilangan noise (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>θ adalah sudut rotasi dalam radian; U=exp(−iθZ/2); Z adalah matriks Pauli Z; pZ adalah peluang kanal Pauli Z efektif, tak bersatuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>U(ρ)=UρU† dan pZ=sin²(θ/2), sehingga kanal hasil twirling adalah (1−pZ)I+pZ Z. Langkah 1: bagi θ dengan 2. Langkah 2: hitung kuadrat sinus nilai tersebut untuk memperoleh pZ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk θ=0,20 rad, θ/2=0,10 rad dan pZ=sin²(0,10)=0,009966711079379; peluang identitasnya 1−pZ=0,990033288920621. Latihan: hitung pZ untuk θ=0,40 rad (Jawaban: sin²(0,20)=0,039469502998557).</p>
  <h4>Batas Cakupan</h4><p>Cakupan dibatasi pada kanal rotasi Z satu qubit dan twirling Pauli ideal, bukan karakterisasi eksperimental lengkap; tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menggunakan konsep kanal dari 14A dan menyiapkan pembahasan pemakaian mitigasi gabungan pada 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyatakan twirling menghapus rotasi fisik, padahal ia mengubah deskripsi kanal efektif melalui perata-rataan.</p>
  </details>
  <details>
  <summary><h3>D. Kombinasi PEC dengan ZNE pada eksperimen kimia kuantum skala besar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun alur konseptual penggunaan PEC untuk mengurangi noise pada tiap tingkat noise sebelum ekstrapolasi ZNE pada energi kimia kuantum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan ekstrapolasi linear dua titik pada estimasi energi yang masing-masing telah dikoreksi PEC.</p>
  <h4>Poin bahasan</h4><p>Dalam ZNE linear dua titik dengan faktor skala noise 1 dan 2, estimasi nilai tanpa noise diperoleh dari E(0)≈2E(1)−E(2), dengan asumsi ketergantungan energi terhadap skala noise cukup linear pada rentang tersebut. Jika PEC diterapkan pada kedua data, koreksi itu dapat mengurangi bias noise yang dimodelkan, tetapi overhead sampling PEC tetap berlaku pada kedua estimasi (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>E(1) dan E(2) adalah estimasi energi pada faktor skala noise 1 dan 2 dalam joule atau satuan energi yang dinyatakan, misalnya hartree; E(0) adalah ekstrapolasi pada noise nol; faktor skala tak bersatuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>E(0)≈2E(1)−E(2). Langkah 1: lakukan estimasi PEC pada kedua skala noise untuk memperoleh E(1) dan E(2). Langkah 2: substitusikan kedua estimasi ke rumus dan propagasikan ketidakpastian sesuai kovarians pengukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan estimasi PEC menghasilkan E(1)=−1,000 hartree dan E(2)=−0,980 hartree; maka E(0)≈2(−1,000)−(−0,980)=−1,020 hartree. Latihan: jika E(1)=−2,000 hartree dan E(2)=−1,960 hartree, hitung E(0) (Jawaban: −2,040 hartree).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada ekstrapolasi linear dua titik dan tidak mengklaim akurasi untuk Hamiltonian atau perangkat tertentu; tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menerapkan overhead 14B dan menjadi dasar perbandingan biaya kuantitatif pada 14E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menganggap penerapan PEC otomatis menghilangkan bias ZNE, padahal bentuk ekstrapolasi dan asumsi linearitas tetap menentukan bias.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan efisiensi biaya klasik PEC vs ZNE</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan biaya sampling dan pascapemrosesan PEC dengan biaya pengukuran berulang pada ZNE menggunakan model varians yang dinyatakan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung faktor biaya sampling PEC dan varians relatif ekstrapolasi ZNE untuk membandingkan dua rancangan estimasi.</p>
  <h4>Poin bahasan</h4><p>Untuk PEC dengan γ dan L yang sama, faktor overhead sampling ideal adalah γ²ᴸ, sedangkan ZNE dua titik linear dengan bobot 2 dan −1 memiliki varians 4σ²+σ²=5σ² jika kedua estimasi independen dan masing-masing bervarians σ². Perbandingan ini hanya bermakna di bawah asumsi jumlah sampel dasar, varians per sampel, dan biaya pengukuran yang sebanding (Temme et al., 2017).</p>
  <h4>Definisi &amp; notasi</h4><p>σ² adalah varians tiap estimasi energi; bobot ZNE adalah koefisien tak bersatuan; OPEC=γ²ᴸ adalah overhead sampling PEC; OZNE=5 adalah rasio varians ZNE terhadap satu estimasi bervarians σ² pada kondisi independen dan varians sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>OPEC=γ²ᴸ; Var[2E(1)−E(2)]=4σ²+σ²=5σ². Langkah 1: hitung γ²ᴸ untuk PEC. Langkah 2: hitung jumlah kuadrat bobot ZNE, 2²+(−1)², lalu bandingkan kedua faktor dengan asumsi biaya dasar sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk γ=1,25 dan L=2, OPEC=1,25⁴=2,44140625; untuk ZNE dua titik independen dengan varians sama, OZNE=5, sehingga dalam model faktor varians ini PEC memiliki faktor 2,44140625 dibanding faktor 5 pada ZNE. Latihan: hitung OPEC untuk γ=1,10 dan L=2 (Jawaban: 1,10⁴=1,4641).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan dibatasi pada overhead sampling dan varians dua titik dengan asumsi eksplisit, bukan biaya total eksperimen tertentu; tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini menutup rangkaian setelah penerapan gabungan pada 14D dan merangkum penggunaan hasil 14A sampai 14D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum ialah menyamakan faktor varians dengan biaya klasik total tanpa memasukkan jumlah pengukuran dasar, korelasi data, dan biaya kalibrasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Simulasi Sirkuit Bernoise pada Perangkat Lunak Klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan representasi dan metode simulasi noise kuantum klasik, lalu menilai dampaknya pada akurasi serta kebutuhan memori tanpa membahas implementasi penuh koreksi kesalahan kuantum.</p>
  <details>
  <summary><h3>A. Perbedaan simulasi statevector murni dan matriks densitas bernoise</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan representasi keadaan murni oleh vektor kompleks dari keadaan campuran yang diwakili matriks densitas dan dapat berkembang akibat kanal noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung matriks densitas keluaran kanal depolarisasi satu kubit dan membandingkan ukuran representasinya dengan statevector.</p>
  <h4>Poin bahasan</h4><p>Statevector untuk n kubit memiliki 2^n amplitudo kompleks, sedangkan matriks densitas memiliki 4^n elemen kompleks dan mampu merepresentasikan keadaan campuran. Untuk keadaan murni berlaku ρ=|ψ⟩⟨ψ| dan Tr(ρ²)=1, sedangkan keadaan campuran umumnya memiliki Tr(ρ²) di bawah 1; simulasi statevector saja tidak merepresentasikan campuran secara langsung. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>|ψ⟩ adalah vektor keadaan ternormalisasi; ρ adalah matriks densitas; p adalah probabilitas kanal depolarisasi tanpa satuan; n adalah jumlah kubit; Tr menyatakan jejak matriks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kanal satu kubit: ρ′=(1−p)ρ+pI/2. Langkah 1: tetapkan ρ=|0⟩⟨0| dan p=0,2. Langkah 2: hitung ρ′=(1−0,2)diag(1,0)+0,2diag(1/2,1/2)=diag(0,9; 0,1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan awal |0⟩ dan p=0,2, probabilitas mengukur 0 setelah kanal adalah 0,9 dan mengukur 1 adalah 0,1; Tr(ρ′²)=0,9²+0,1²=0,82, sehingga hasilnya campuran. Latihan: hitung Tr(ρ′²) untuk p=0,4 pada keadaan awal yang sama. (Jawaban: 0,68)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada representasi matematis dan kanal depolarisasi sederhana, bukan noise perangkat yang bergantung waktu atau korelasi antarkubit.</p>
  <h4>Keterkaitan</h4><p>Sebagai pembuka Bab 15, subbab ini menyediakan dasar representasi bagi metode lintasan kuantum pada 15B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap vektor statevector tunggal dapat mewakili matriks campuran diag(0,9; 0,1) tanpa pengacakan lintasan atau representasi matriks densitas.</p>
  </details>
  <details>
  <summary><h3>B. Metode lintasan kuantum (quantum trajectory / Monte Carlo wave function)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara mendekati evolusi keadaan terbuka dengan sampel lintasan statevector yang mengalami hasil operasi kuantum secara acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung probabilitas hasil lompatan dan memperkirakan populasi keluaran dari kumpulan lintasan.</p>
  <h4>Poin bahasan</h4><p>Untuk operator Kraus Kᵢ, probabilitas hasil i pada state |ψ⟩ adalah pᵢ=⟨ψ|Kᵢ†Kᵢ|ψ⟩, lalu state keluaran ternormalisasi menjadi Kᵢ|ψ⟩/√pᵢ. Rata-rata proyektor dari banyak lintasan mendekati matriks densitas keluaran, dengan galat statistik yang umumnya berkurang sebanding dengan 1/√N untuk N sampel independen. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Kᵢ adalah operator Kraus; pᵢ adalah probabilitas hasil tanpa satuan; N adalah jumlah lintasan; γ adalah probabilitas relaksasi amplitudo tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk relaksasi amplitudo, K₀=|0⟩⟨0|+√(1−γ)|1⟩⟨1| dan K₁=√γ|0⟩⟨1|. Langkah 1: pada |1⟩, hitung p₀=1−γ dan p₁=γ. Langkah 2: pilih hasil menurut probabilitas tersebut dan normalisasikan state keluaran dengan faktor 1/√pᵢ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan γ=0,25 dan state awal |1⟩, peluang tanpa lompatan adalah 0,75 dengan keluaran |1⟩, sedangkan peluang lompatan adalah 0,25 dengan keluaran |0⟩; dari 1.000 lintasan, nilai harapan jumlah keluaran |0⟩ ialah 250. Latihan: berapa nilai harapan lintasan tanpa lompatan dari 800 sampel? (Jawaban: 600 lintasan)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada lintasan Monte Carlo untuk kanal sederhana, bukan algoritme optimasi sampling atau pemodelan noise non-Markovian.</p>
  <h4>Keterkaitan</h4><p>Subbab 15A memperkenalkan representasi campuran yang didekati lintasan ini, sedangkan 15C menerapkan parameter noise yang dapat diambil dari kalibrasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu lintasan acak sama dengan evolusi campuran eksak, padahal estimasi kanal memerlukan rata-rata atas banyak lintasan.</p>
  </details>
  <details>
  <summary><h3>C. Membangun model noise sederhana dari data kalibrasi perangkat nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengubah waktu relaksasi dan dekoherensi hasil kalibrasi menjadi parameter kanal noise sederhana untuk simulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung parameter relaksasi dan dephasing dari T₁, T₂, serta durasi operasi dan memeriksa konsistensi nilai kalibrasi.</p>
  <h4>Poin bahasan</h4><p>Pada model relaksasi amplitudo, probabilitas relaksasi selama durasi t adalah γ=1−e^(−t/T₁), dengan t dan T₁ memakai satuan waktu yang sama. Dalam model relaksasi dan dephasing Markovian sederhana, 1/T₂=1/(2T₁)+1/Tφ, sehingga T₂ tidak boleh melebihi 2T₁ untuk parameter Tφ positif. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>T₁ adalah waktu relaksasi energi, T₂ waktu dephasing total, Tφ waktu dephasing murni, dan t durasi operasi; semuanya dinyatakan dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>γ=1−e^(−t/T₁) dan 1/Tφ=1/T₂−1/(2T₁). Langkah 1: samakan satuan T₁, T₂, dan t, lalu hitung γ. Langkah 2: hitung 1/Tφ dan pastikan nilainya positif sebelum memasukkan kanal ke simulasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi memberi T₁=50 μs, T₂=70 μs, dan durasi t=1 μs. Diperoleh γ=1−e^(−0,02)=0,0198013 atau 1,98013%, serta 1/Tφ=1/70−1/100=3/700 μs⁻¹ sehingga Tφ=233,333 μs; syarat T₂≤2T₁ terpenuhi. Latihan: untuk T₁=40 μs, T₂=50 μs, hitung Tφ. (Jawaban: 133,333 μs)</p>
  <h4>Batas Cakupan</h4><p>Model dibatasi pada relaksasi dan dephasing Markovian independen, tanpa pemodelan lengkap korelasi noise atau variasi kalibrasi terhadap waktu.</p>
  <h4>Keterkaitan</h4><p>Subbab 15B menjelaskan cara menyampel kanal, sedangkan parameter dari subbab 15C menjadi masukan evaluasi kedalaman sirkuit pada 15D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan T₂ yang lebih besar daripada 2T₁ dalam persamaan tersebut menghasilkan 1/Tφ negatif, yang tidak konsisten dengan model dephasing murni sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi penurunan probabilitas jawaban benar terhadap kedalaman sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengukur bagaimana peluang keberhasilan ideal menurun ketika jumlah operasi bernoise bertambah dalam model galat independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung dan membandingkan probabilitas keberhasilan pada dua kedalaman berdasarkan peluang galat per operasi.</p>
  <h4>Poin bahasan</h4><p>Jika setiap operasi berhasil secara independen dengan peluang 1−ε dan sirkuit memuat m operasi relevan, peluang seluruh operasi berhasil adalah P=(1−ε)^m. Model ini merupakan pendekatan yang mengabaikan korelasi noise, galat pembacaan, dan perbedaan sensitivitas tiap operasi. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>ε adalah peluang galat per operasi tanpa satuan; m adalah jumlah operasi relevan; P adalah peluang seluruh operasi berhasil dalam model independen.</p>
  <h4>Rumus &amp; prosedur</h4><p>P(m)=(1−ε)^m. Langkah 1: tetapkan ε=0,01 dan hitung P untuk m=20. Langkah 2: gunakan ε yang sama untuk m=40 lalu bandingkan kedua hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ε=0,01, P(20)=0,99²⁰=0,8179069376 atau 81,79069376%, sedangkan P(40)=0,99⁴⁰=0,6689717586 atau 66,89717586%; penurunannya sebesar 14,89351790 poin persentase. Latihan: hitung P(10) pada ε yang sama. (Jawaban: 0,9043820750 atau 90,43820750%)</p>
  <h4>Batas Cakupan</h4><p>Analisis menggunakan peluang keberhasilan operasi independen dan tidak membahas estimasi performa menyeluruh dengan noise berkorelasi atau mitigasi noise.</p>
  <h4>Keterkaitan</h4><p>Subbab 15C menyediakan parameter noise untuk model, sedangkan 15E membahas batas memori yang membatasi skala simulasi evaluasi ini.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan (1−ε)^m sebagai peluang jawaban benar universal, padahal rumus hanya berlaku bila keberhasilan tiap operasi independen dan jawaban ideal ditentukan oleh keberhasilan seluruh operasi.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan memori 4^n pada simulasi matriks densitas penuh</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini mengkuantifikasi pertumbuhan memori eksponensial matriks densitas penuh dan membedakannya dari kebutuhan penyimpanan statevector.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung jumlah elemen matriks densitas dan kebutuhan memorinya untuk jumlah kubit tertentu dengan presisi kompleks yang ditetapkan.</p>
  <h4>Poin bahasan</h4><p>Matriks densitas n kubit berukuran 2^n × 2^n sehingga memuat 4^n elemen kompleks. Dengan penyimpanan bilangan kompleks 64-bit yang memerlukan 8 bita per elemen, kebutuhan mentah adalah M=8×4^n bita, belum termasuk salinan sementara dan overhead perangkat lunak. (Nielsen &amp; Chuang, 2010, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>n adalah jumlah kubit; M adalah memori dalam bita; 1 bita=8 bit; kompleks 64-bit di sini berarti 32 bit untuk bagian real dan 32 bit untuk bagian imajiner.</p>
  <h4>Rumus &amp; prosedur</h4><p>M=8×4^n bita. Langkah 1: hitung jumlah elemen 4^n. Langkah 2: kalikan jumlah elemen dengan 8 bita dan, bila perlu, ubah ke tebibita dengan membagi 2^40.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=20, jumlah elemen ialah 4²⁰=1.099.511.627.776 dan kebutuhan mentahnya 8.796.093.022.208 bita, tepat 8 TiB karena 1 TiB=2⁴⁰ bita. Latihan: berapa kebutuhan mentah untuk n=10 dengan format yang sama? (Jawaban: 8.388.608 bita atau 8 MiB)</p>
  <h4>Batas Cakupan</h4><p>Pembahasan hanya menghitung penyimpanan matriks densitas penuh dan tidak membahas optimasi tensor network maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 15D menunjukkan kebutuhan evaluasi yang dapat meningkat dengan kedalaman, sedangkan 15A menjelaskan alasan matriks densitas dipakai untuk merepresentasikan keadaan campuran.</p>
  <h4>Kesalahan umum</h4><p>Menghitung kebutuhan matriks densitas sebagai 2^n elemen, padahal matriks berdimensi 2^n × 2^n dan berisi 4^n elemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Memodelkan dan Menangani Noise</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada lima kekeliruan dalam memilih model noise, menafsirkan waktu koherensi, menerapkan zero-noise extrapolation, membandingkan simulator dengan perangkat nyata, dan memperkirakan biaya sampling mitigasi.</p>
  <details>
  <summary><h3>A. Mengasumsikan semua noise bersifat depolarisasi seragam</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan depolarisasi isotropik dari proses seperti relaksasi energi dan dephasing yang dapat memberi dampak berbeda pada populasi dan koherensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi kapan model depolarisasi tidak memadai dengan membandingkan perubahan populasi dan koherensi pada satu contoh kanal noise.</p>
  <h4>Poin bahasan</h4><p>Kanal depolarisasi satu-qubit mencampurkan keadaan dengan keadaan campuran identitas, sedangkan kanal amplitude damping mengurangi populasi keadaan tereksitasi menuju keadaan dasar. Karena kedua kanal memengaruhi besaran yang berbeda, kecocokan pada satu metrik tidak membuktikan kesetaraan model (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk qubit, I adalah matriks identitas, ρ adalah matriks densitas tanpa satuan, p adalah probabilitas depolarisasi, γ adalah probabilitas relaksasi dalam interval pengamatan, dan T1 adalah waktu relaksasi energi dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kanal depolarisasi: ρ′=(1−p)ρ+pI/2; kanal amplitude damping: ρ′₁₁=(1−γ)ρ₁₁. Langkah 1: tentukan p atau γ dari model dan interval yang diuji; langkah 2: hitung elemen matriks yang relevan dan bandingkan, bukan menyamakan kedua kanal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk keadaan awal |1⟩ dan γ=0,20, kanal amplitude damping memberi peluang tetap berada di |1⟩ sebesar 1−γ=0,80, sedangkan depolarisasi dengan p=0,20 memberi peluang |1⟩ sebesar (1−p)+p/2=0,90; hasilnya berbeda 0,10. Latihan: hitung peluang |1⟩ untuk γ=0,10 pada keadaan awal |1⟩ (Jawaban: 0,90).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas perbedaan model kanal pada tingkat qubit, bukan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini membuka urutan dan menjadi dasar bagi 16B yang membahas pemilihan waktu koherensi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang dibahas ialah memakai satu parameter depolarisasi untuk memprediksi relaksasi populasi tanpa menguji kanal amplitude damping.</p>
  </details>
  <details>
  <summary><h3>B. Mengabaikan perbedaan T2* dan T2 saat menghitung kapasitas sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bahwa T2* dari peluruhan koherensi tanpa refocusing dapat lebih pendek daripada T2 yang diukur dengan echo karena turut memuat variasi frekuensi kuasistatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung laju dephasing tambahan dan memperkirakan faktor koherensi pada durasi operasi tertentu menggunakan waktu yang sesuai dengan protokol pengukuran.</p>
  <h4>Poin bahasan</h4><p>Dalam pendekatan laju eksponensial, laju dephasing efektif memenuhi 1/T2*=1/T2+1/Tϕ*, dengan Tϕ* mewakili kontribusi dephasing tambahan pada pengukuran T2*. Menggunakan T2 sebagai pengganti T2* untuk rangkaian tanpa refocusing dapat melebihkan koherensi yang diperkirakan (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T2* dan T2 adalah waktu peluruhan koherensi dalam sekon (s), Tϕ* adalah waktu karakteristik kontribusi dephasing tambahan dalam sekon (s), dan faktor koherensi C(t) tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1/T2*=1/T2+1/Tϕ* dan C(t)=exp(−t/T). Langkah 1: gunakan T=T2* untuk rangkaian tanpa refocusing atau T=T2 bila protokol echo memang relevan; langkah 2: masukkan durasi akumulasi koherensi t dalam sekon ke persamaan C(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T2=100 μs dan Tϕ*=200 μs, maka 1/T2*=0,010+0,005=0,015 μs⁻¹ sehingga T2*=66,6667 μs; pada t=50 μs, C(t)=exp(−0,75)=0,4724, bukan exp(−0,50)=0,6065 dari penggunaan T2. Latihan: hitung C pada t=20 μs menggunakan T2* tersebut (Jawaban: exp(−0,30)=0,7408).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada model peluruhan eksponensial koherensi, bukan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16A dan mendasari pembahasan kestabilan pengukuran pada 16C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang dibahas ialah memasukkan T2 hasil pengukuran echo ke model rangkaian tanpa refocusing yang seharusnya memakai T2*.</p>
  </details>
  <details>
  <summary><h3>C. Melakukan ZNE tanpa memeriksa stabilitas drift perangkat</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menekankan bahwa zero-noise extrapolation memerlukan pengukuran pada skala noise berbeda yang dapat dibandingkan dalam kondisi perangkat cukup stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa apakah perubahan hasil antarskala noise lebih besar daripada toleransi drift sebelum menafsirkan intersep extrapolation sebagai estimasi hasil tanpa noise.</p>
  <h4>Poin bahasan</h4><p>ZNE mengukur suatu besaran pada beberapa skala noise dan mengekstrapolasi kecenderungannya menuju skala nol, sehingga perubahan perangkat selama rangkaian pengukuran dapat tercampur dengan efek skala noise. Intersep hasil fit tidak dapat ditafsirkan sebagai estimasi andal bila drift terukur sebanding dengan perubahan sinyal yang dipakai untuk fit (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>λ adalah faktor skala noise tanpa satuan, E(λ) adalah nilai ekspektasi terukur, E0 adalah intersep hasil extrapolation, dan δ adalah perubahan akibat drift pada satuan yang sama dengan E.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fit linear E(λ)=E0+aλ, diperoleh E0=(λ2E1−λ1E2)/(λ2−λ1) dari dua titik. Langkah 1: ukur E pada λ yang dipilih dan catat urutan waktu serta indikator drift; langkah 2: hitung E0 dan bandingkan perubahan akibat drift dengan selisih nilai antarskala sebelum menerima estimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk λ=1 dan 2 dengan E1=0,90 dan E2=0,82, intersep linear E0=(2×0,90−1×0,82)/(2−1)=0,98; jika drift antarpengukuran mencapai 0,05, nilainya sebanding dengan selisih 0,08 sehingga intersep tidak layak dianggap stabil tanpa pengukuran ulang. Latihan: untuk E1=0,88 dan E2=0,80 pada λ=1 dan 2, hitung E0 (Jawaban: 0,96).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas validitas pengukuran dan fit ZNE, bukan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16B dan menjadi pengantar kehati-hatian membandingkan hasil pada 16D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang dibahas ialah mengatribusikan perubahan nilai akibat drift waktu sebagai respons terhadap faktor skala noise.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan peningkatan fidelity di simulator dengan hardware nyata</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan fidelity yang dihitung pada model simulasi dari kinerja perangkat yang dipengaruhi noise aktual, kalibrasi, dan ketidakpastian pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyatakan secara terpisah fidelity simulasi dan fidelity eksperimen serta menghindari klaim peningkatan hardware tanpa data perangkat yang sebanding.</p>
  <h4>Poin bahasan</h4><p>Fidelity simulasi mengukur kedekatan keluaran model terhadap acuan di bawah asumsi model, sedangkan fidelity eksperimen diperoleh dari data perangkat dan prosedur estimasi yang nyata. Peningkatan pada simulator hanya mendukung klaim mengenai model yang diuji, bukan otomatis peningkatan kinerja hardware (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Fidelity F adalah ukuran kedekatan keadaan atau proses tanpa satuan dan bernilai antara 0 dan 1; subskrip sim menandai hasil simulasi, sedangkan hw menandai hasil perangkat keras.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk keadaan murni acuan |ψ⟩ dan keluaran ρ, F=⟨ψ|ρ|ψ⟩. Langkah 1: hitung Fsim dari keluaran simulasi terhadap acuan yang sama; langkah 2: hitung Fhw dari data perangkat dengan definisi metrik dan kondisi pembanding yang sama, lalu laporkan keduanya terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika simulator memberikan Fsim=0,96 dan pengukuran hardware memberikan Fhw=0,90 untuk definisi fidelity dan acuan yang sama, selisihnya 0,06; angka 0,96 tidak dapat dilaporkan sebagai fidelity hardware. Latihan: hitung selisih jika Fsim=0,97 dan Fhw=0,92 (Jawaban: 0,05).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi klaim pada interpretasi metrik fidelity, bukan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16C dan mengantar 16E yang menilai biaya pengukuran mitigasi.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang dibahas ialah menyebut fidelity simulasi 0,96 sebagai hasil perangkat keras padahal pengukuran hardware menunjukkan 0,90.</p>
  </details>
  <details>
  <summary><h3>E. Melupakan biaya sampling eksponensial pada metode mitigasi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bahwa pengurangan bias melalui mitigasi dapat meningkatkan varians estimator dan kebutuhan jumlah sampel secara tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memperkirakan kebutuhan sampling dari faktor overhead mitigasi, kedalaman efektif, dan presisi target sebelum menilai kelayakan eksperimen.</p>
  <h4>Poin bahasan</h4><p>Pada pendekatan probabilistic error cancellation, overhead sampling dapat tumbuh sebagai faktor yang meningkat terhadap jumlah operasi yang dimitigasi, sehingga varians estimator dan jumlah sampel dapat menjadi besar. Presisi yang lebih ketat juga menaikkan kebutuhan sampel secara kuadrat dalam batas varians tetap (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Γ adalah overhead sampling per lapisan tanpa satuan, L adalah jumlah lapisan efektif tanpa satuan, ε adalah galat absolut target tanpa satuan, dan N adalah jumlah sampel, yaitu hitungan tanpa satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan model ilustratif Γtotal=Γ^L dan N≈Γtotal²/ε², diperoleh N≈Γ^(2L)/ε². Langkah 1: hitung Γtotal dari Γ dan L; langkah 2: bagi Γtotal² dengan ε² untuk memperoleh perkiraan skala sampel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Γ=1,10, L=20, dan ε=0,01, Γtotal=1,10²⁰≈6,7275, sehingga N≈6,7275²/0,01²≈4525,93/0,0001≈45.259.255 sampel, atau sekitar 4,53×10⁷ sampel. Latihan: dengan Γ=1,10, L=10, dan ε=0,01, perkirakan N (Jawaban: 1,10²⁰/0,0001≈67.275 sampel).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas skala kebutuhan sampel pada model overhead yang dinyatakan, bukan detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab ini mengikuti 16D dan menutup urutan subbab Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang dibahas ialah memperkirakan biaya mitigasi hanya dari jumlah sirkuit, tanpa menghitung overhead kuadrat terhadap presisi target.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Persamaan Noise dan Matriks Mitigasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum persamaan dan pemeriksaan praktis untuk mengukur, membandingkan, dan mengantisipasi dampak noise, tanpa menggantikan analisis implementasi atau koreksi kesalahan kuantum.</p>
  <details>
  <summary><h3>A. Kumpulan Rumus: T₁/T₂/Tφ, Kraus, Infidelity, dan RB Decay</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini mengumpulkan persamaan relaksasi, dekoherensi, kanal kuantum, infidelity, dan peluruhan randomized benchmarking sebagai acuan ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung Tφ dari T₁ dan T₂, peluang relaksasi selama suatu interval, serta laju galat RB dari faktor peluruhannya.</p>
  <h4>Poin bahasan</h4><p>Untuk relaksasi energi dan dekoherensi, 1/T₂ = 1/(2T₁) + 1/Tφ; kanal relaksasi amplitudo selama waktu t memiliki p = 1 − exp(−t/T₁). Pada randomized benchmarking standar, P(m) = A f^m + B dan r = (d−1)(1−f)/d untuk dimensi d, dengan asumsi model galat yang sesuai (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>T₁ adalah waktu relaksasi energi, T₂ waktu dekoherensi, dan Tφ waktu dephasing murni, semuanya dalam sekon; t dalam sekon; p dan f tidak berdimensi; d adalah dimensi ruang Hilbert; r adalah galat rata-rata per gerbang dalam model RB standar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan: 1/Tφ = 1/T₂ − 1/(2T₁); p = 1 − e^(−t/T₁); K₀ = diag(1, √(1−p)), K₁ = [[0, √p], [0, 0]], dengan E(ρ) = ΣᵢKᵢρKᵢ†; r = (d−1)(1−f)/d. Langkah kerja: samakan satuan T₁ dan T₂ lalu hitung Tφ dari selisih laju; masukkan t/T₁ untuk memperoleh p, atau gunakan f dan d untuk memperoleh r.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika T₁ = 100 μs dan T₂ = 80 μs, maka 1/Tφ = 1/80 − 1/200 = 0,0075 μs⁻¹ sehingga Tφ = 133,333… μs; pada t = 10 μs, p = 1 − e⁻⁰·¹ = 0,09516258. Untuk d = 2 dan f = 0,99, r = 0,005. Latihan: hitung Tφ jika T₁ = 120 μs dan T₂ = 100 μs (Jawaban: 171,429 μs).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membatasi diri pada persamaan kanal dan metrik ringkas, tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Bagian A menyediakan besaran noise yang menjadi masukan perbandingan mitigasi pada bagian B.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menganggap T₂ selalu sama dengan T₁, padahal relasi relaksasi dan dephasing murni membatasi T₂ ≤ 2T₁.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan ZNE, PEC, DD, Pauli Twirling, dan Readout Mitigation</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini membedakan sasaran, mekanisme, kebutuhan kalibrasi, dan keterbatasan lima pendekatan mitigasi noise.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih pendekatan yang cocok berdasarkan jenis noise yang ditangani dan data atau overhead yang diperlukan.</p>
  <h4>Poin bahasan</h4><p>Zero-noise extrapolation (ZNE) mengukur hasil pada beberapa tingkat noise lalu mengekstrapolasi ke tingkat noise nol, sedangkan probabilistic error cancellation (PEC) memakai inversi kanal secara stokastik dengan overhead sampling. Dynamical decoupling (DD), Pauli twirling, dan mitigasi readout masing-masing menekan noise koheren selama evolusi, mengacak noise menjadi bentuk Pauli, dan mengoreksi kesalahan pengukuran memakai kalibrasi (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>ZNE adalah ekstrapolasi nilai harapan terhadap skala noise; PEC adalah pembatalan kanal secara probabilistik; DD adalah rangkaian pulsa pembalik evolusi; Pauli twirling adalah pengacakan konjugasi Pauli; readout mitigation adalah koreksi probabilitas hasil ukur dengan matriks kalibrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua titik ZNE dengan skala noise λ₁ dan λ₂, estimasi linear pada λ = 0 ialah E(0) = [λ₂E(λ₁) − λ₁E(λ₂)]/(λ₂−λ₁). Langkah kerja: ukur E pada λ₁ dan λ₂; substitusikan kedua hasil ke persamaan dan laporkan ketidakpastian serta asumsi ekstrapolasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel ringkas: ZNE, ekstrapolasi noise, perlu beberapa skala noise, rentan bias ekstrapolasi; PEC, pembatalan stokastik, perlu model kanal, overhead sampling dapat besar; DD, penekanan noise selama gerbang idle, perlu pulsa dan kondisi noise yang sesuai; Pauli twirling, pengacakan noise koheren, perlu randomisasi rangkaian; readout mitigation, koreksi kesalahan ukur, perlu kalibrasi matriks assignment. Untuk ZNE dengan λ₁ = 1, E(1) = 0,8, λ₂ = 3, E(3) = 0,4, diperoleh E(0) = (3×0,8 − 1×0,4)/(3−1) = 1,0. Latihan: jika E(1) = 0,7 dan E(3) = 0,3, hitung E(0) (Jawaban: 0,9).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membandingkan prinsip dan kebutuhan data, tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Bagian B menggunakan besaran noise dari A dan menjadi dasar pemeriksaan kalibrasi perangkat pada C.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyamakan ZNE dengan pengurangan noise fisik, padahal ZNE mengestimasi nilai ideal melalui ekstrapolasi dan dapat menambah bias.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Karakterisasi Perangkat Sebelum Eksekusi</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menyusun pemeriksaan parameter perangkat dan kalibrasi yang perlu dicatat sebelum rangkaian kuantum dijalankan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengisi daftar pemeriksaan minimum dan menghitung probabilitas terukur terkoreksi dari matriks assignment dua keadaan.</p>
  <h4>Poin bahasan</h4><p>Karakterisasi sebelum eksekusi perlu mencatat T₁, T₂, fidelitas gerbang, fidelitas baca, frekuensi qubit, waktu gerbang, dan kondisi kalibrasi beserta waktu pengukurannya. Untuk mitigasi baca, probabilitas terukur q dan probabilitas sejati p dihubungkan oleh q = Mp, dengan M matriks assignment yang dikalibrasi (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>M adalah matriks assignment tanpa satuan dengan elemen Mᵢⱼ = P(hasil ukur i | keadaan j); p dan q adalah vektor probabilitas; fidelitas dinyatakan sebagai proporsi atau persen; frekuensi dalam hertz; waktu dalam sekon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua keadaan, M = [[P(0|0), P(0|1)], [P(1|0), P(1|1)]] dan p = M⁻¹q bila M dapat diinvers. Langkah kerja: verifikasi kalibrasi kedua kolom M dan jumlah probabilitasnya; hitung p dengan inversi, lalu periksa bahwa hasilnya ternormalisasi dan berada dalam rentang probabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Checklist minimum: identitas dan frekuensi qubit; T₁ dan T₂; waktu serta fidelitas gerbang satu dan dua qubit; matriks assignment baca; waktu kalibrasi; dan perubahan perangkat sejak kalibrasi. Jika M = [[0,95, 0,10], [0,05, 0,90]] dan q = [0,52, 0,48]ᵀ, persamaan 0,95p₀ + 0,10p₁ = 0,52 serta p₀ + p₁ = 1 memberi p₀ = 0,4941176471 dan p₁ = 0,5058823529. Latihan: untuk keadaan sejati |0⟩ dengan P(0|0) = 0,98 dan P(1|0) = 0,02, berapa probabilitas hasil 1 (Jawaban: 0,02).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membatasi daftar pada karakterisasi dan koreksi baca dasar, tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Bagian C memakai metode mitigasi dari B dan menghasilkan data noise untuk pemetaan threshold pada D.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menggunakan matriks assignment yang kolomnya tidak dinormalisasi atau sudah kedaluwarsa sehingga koreksi baca tidak merepresentasikan perangkat saat eksekusi.</p>
  </details>
  <details>
  <summary><h3>D. Peta Hubungan Noise dengan Threshold Koreksi Kesalahan (Buku 11)</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini menghubungkan tingkat noise fisik yang terukur dengan syarat ambang koreksi kesalahan tanpa menganggap satu nilai threshold berlaku universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan galat fisik dengan threshold model yang dinyatakan dan menjelaskan batas makna perbandingan tersebut.</p>
  <h4>Poin bahasan</h4><p>Threshold koreksi kesalahan bergantung pada kode, rangkaian, model noise, dan asumsi operasi, sehingga nilai ambang tidak boleh diperlakukan sebagai konstanta universal. Jika galat fisik berada di bawah threshold yang relevan, koreksi kesalahan dapat menekan galat logis ketika kode dan prosedur memenuhi asumsi analisisnya (Nielsen &amp; Chuang, 2010, Ch. 9).</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah probabilitas galat fisik per lokasi operasi; p_th adalah threshold untuk kode dan model tertentu; rasio p/p_th tidak berdimensi; galat logis adalah probabilitas kegagalan operasi pada informasi terkode.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat ambang dasar ditulis p  di bawah  p_th, dengan p dan p_th berasal dari model operasi yang sama. Langkah kerja: identifikasi model noise dan kode yang menghasilkan p_th; bandingkan p terukur dengan p_th tanpa mencampur definisi galat atau jenis operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi hipotetis dengan p = 0,001 dan p_th = 0,01 pada model yang sama, p/p_th = 0,1 sehingga galat fisik berada di bawah threshold model tersebut dengan faktor sepuluh; ini bukan jaminan kinerja perangkat nyata. Latihan: jika p = 0,012 dan p_th = 0,01, tentukan apakah syarat p  di bawah  p_th terpenuhi (Jawaban: tidak, karena 0,012  di atas  0,01).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini hanya menjelaskan hubungan konseptual terhadap threshold, tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Bagian D menggunakan hasil karakterisasi C dan menetapkan konteks pemilihan satuan serta pelaporan pada E.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah membandingkan galat baca saja dengan threshold gerbang tanpa memastikan bahwa keduanya memakai model dan definisi galat yang sebanding.</p>
  </details>
  <details>
  <summary><h3>E. Konversi Cepat Satuan μs, ns, MHz, dan Fidelity (%)</h3></summary>
  <p><strong>Catatan:</strong> Bagian ini memberi aturan konversi waktu dan frekuensi serta membedakan fidelitas dari infidelity saat melaporkan hasil perangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi μs ke ns, MHz ke periode, dan fidelitas persen ke proporsi galat secara benar.</p>
  <h4>Poin bahasan</h4><p>Satu mikrodetik adalah 10⁻⁶ sekon dan satu nanodetik adalah 10⁻⁹ sekon, sehingga 1 μs = 1000 ns; satu megahertz adalah 10⁶ hertz. Fidelity adalah ukuran kesesuaian yang bergantung pada definisi operasional, sedangkan infidelity untuk fidelity F didefinisikan sebagai 1−F (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>μs adalah mikrodetik, ns nanodetik, MHz megahertz; F adalah fidelity sebagai proporsi antara 0 dan 1; infidelity ε = 1−F; periode T = 1/f.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi: t(ns) = 1000t(μs); T(ns) = 1000/f(MHz); ε = 1 − F(%)/100. Langkah kerja: ubah prefiks satuan sebelum substitusi; untuk fidelity, ubah persen menjadi proporsi lalu hitung komplemennya.</p>
  <h4>Contoh &amp; latihan</h4><p>250 ns = 0,25 μs; pada f = 20 MHz, periode T = 1/(20×10⁶ Hz) = 50 ns; fidelity 99,2% berarti F = 0,992 dan infidelity ε = 0,008 atau 0,8%. Latihan: ubah 3,5 μs menjadi ns dan hitung periode frekuensi 40 MHz (Jawaban: 3500 ns dan 25 ns).</p>
  <h4>Batas Cakupan</h4><p>Bagian ini membatasi diri pada konversi satuan dan pelaporan fidelity, tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Bagian E melengkapi pelaporan angka dari A sampai D agar besaran yang dibandingkan memakai satuan dan konvensi yang konsisten.</p>
  <h4>Kesalahan umum</h4><p>Kesalahan teknis yang umum adalah menyebut infidelity 0,8% untuk fidelity 99,2% sebagai 0,008%, padahal 0,008 adalah proporsi yang setara dengan 0,8%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Metode Hampiran Kuantum (Buku 16)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membatasi pembahasan pada pemodelan gangguan Hamiltonian, pemilihan pendekatan analitik atau NISQ, evaluasi contoh optimasi 20 qubit, prinsip umum FTQC, dan penilaian penguasaan materi Buku 15 tanpa menguraikan fabrikasi perangkat atau implementasi penuh koreksi kesalahan kuantum.</p>
  <details>
  <summary><h3>A. Mengaitkan noise fisik nyata dengan gangguan Hamiltonian Buku 16</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan fluktuasi frekuensi dan medan kendali menjadi suku gangguan Hamiltonian serta menghubungkannya dengan perubahan fase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung pergeseran energi orde pertama dan infidelitas fase untuk satu gangguan kuasi-statik yang dinyatakan dengan satuan SI.</p>
  <h4>Poin bahasan</h4><p>Untuk H=H₀+λV, koreksi energi orde pertama pada keadaan eigen tak terganggu |n⟩ adalah ΔEₙ⁽¹⁾=λ⟨n|V|n⟩. Untuk qubit dengan gangguan δH=ℏδωZ/2, keadaan awal |+⟩ memperoleh infidelitas terhadap evolusi ideal sebesar sin²(δωt/2) (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>H dan V adalah Hamiltonian dalam joule (J), λ adalah parameter gangguan tak berdimensi, ℏ=1,054571817×10⁻³⁴ J·s, δω adalah pergeseran frekuensi sudut dalam rad·s⁻¹, t adalah waktu dalam sekon (s), dan Z adalah operator Pauli tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>ΔEₙ⁽¹⁾=λ⟨n|V|n⟩; untuk gangguan fase, infidelitas=sin²(δωt/2). Langkah 1: tentukan nilai harapan ⟨n|V|n⟩ atau hasil kali δωt dari parameter yang diketahui. Langkah 2: masukkan hasilnya ke rumus yang sesuai dan pastikan argumen sinus tidak berdimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk δω=1,00×10³ rad·s⁻¹ dan t=1,00×10⁻⁶ s, δωt/2=5,00×10⁻⁴ rad sehingga infidelitas=sin²(5,00×10⁻⁴)=2,49999979×10⁻⁷. Latihan: hitung infidelitas jika waktu menjadi 2,00×10⁻⁶ s (Jawaban: sin²(0,001)=9,99999667×10⁻⁷).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada gangguan Hamiltonian efektif dan tidak membahas detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 18A menjadi dasar fisik bagi pemilihan pendekatan pada 18B dan menyediakan konteks noise untuk kasus 18C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap noise sebagai pergeseran energi konstan mengabaikan noise stokastik dan dinamika waktu yang tidak dapat diringkas oleh satu δω.</p>
  </details>
  <details>
  <summary><h3>B. Kapan masalah kuantum dipecahkan lewat perturbasi analitik vs NISQ</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan pendekatan perturbasi untuk kopling lemah dengan estimasi energi berbasis perangkat NISQ yang memiliki noise dan anggaran pengukuran terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung energi eksak dan koreksi orde kedua untuk sistem dua tingkat, lalu menyatakan kriteria praktis pemilihan metode.</p>
  <h4>Poin bahasan</h4><p>Teori perturbasi nondegenerat orde kedua menggunakan Eₙ⁽²⁾=Σₘ≠ₙ |⟨m|V|n⟩|²/(Eₙ⁽⁰⁾−Eₘ⁽⁰⁾), sehingga keandalan pendekatan bergantung pada kecilnya kopling relatif terhadap celah energi. NISQ dapat dipilih ketika sirkuit pendek dan estimasi observabel masih dapat dilakukan dalam batas noise serta jumlah pengukuran, sedangkan ekspansi analitik lebih sesuai bila struktur model memungkinkan pemotongan terkontrol (Sakurai &amp; Napolitano, 2020, Ch. 5).</p>
  <h4>Definisi &amp; notasi</h4><p>E adalah energi dalam elektronvolt (eV) atau joule (J), V adalah operator perturbasi, g adalah elemen kopling dalam eV, Δ adalah celah energi dalam eV, dan orde kedua merujuk pada suku kuadrat dalam kopling.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk H=[[0,g],[g,Δ]], energi dasar eksak E₋=(Δ−√(Δ²+4g²))/2 dan pendekatan orde kedua E₋⁽²⁾≈−g²/Δ. Langkah 1: hitung rasio |g/Δ| untuk menilai kekuatan kopling relatif. Langkah 2: hitung energi eksak dan pendekatan, lalu bandingkan selisihnya dengan ketelitian yang dibutuhkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan g=0,100 eV dan Δ=1,00 eV, |g/Δ|=0,100; energi eksak E₋=(1−√1,04)/2=−0,00990195136 eV, sedangkan orde kedua memberi −0,0100 eV, dengan selisih 0,0000980486 eV. Latihan: hitung pendekatan orde kedua untuk g=0,050 eV dan Δ=1,00 eV (Jawaban: −0,00250 eV).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ini mencakup kriteria metode dan model dua tingkat, bukan kajian lengkap algoritma kuantum atau karakterisasi seluruh perangkat NISQ.</p>
  <h4>Keterkaitan</h4><p>Subbab 18B memakai model gangguan dari 18A dan memberi dasar pemilihan metode bagi optimasi bernoise pada 18C.</p>
  <h4>Kesalahan umum</h4><p>Memakai koreksi perturbasi orde kedua saat kopling sebanding dengan celah energi dapat menghasilkan energi yang tidak akurat.</p>
  </details>
  <details>
  <summary><h3>C. Sintesis studi kasus optimasi sirkuit 20-qubit bernoise</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun contoh evaluasi optimasi pada register 20 qubit dengan model probabilitas galat per lokasi dan estimasi biaya melalui pengukuran berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung probabilitas tidak terjadi galat pada suatu sirkuit dan batas galat baku estimasi rerata observabel untuk jumlah tembakan tertentu.</p>
  <h4>Poin bahasan</h4><p>Jika setiap lokasi qubit-lapisan mengalami galat independen dengan probabilitas p, peluang tidak ada galat pada L lokasi adalah P₀=(1−p)ᴸ. Untuk observabel dengan hasil ±1, galat baku rerata dari N pengukuran paling besar 1/√N; asumsi independensi galat pada model ini adalah penyederhanaan, bukan deskripsi universal perangkat (Nielsen &amp; Chuang, 2010, Ch. 8).</p>
  <h4>Definisi &amp; notasi</h4><p>n=20 adalah jumlah qubit, D adalah kedalaman dalam lapisan sirkuit, L=nD adalah jumlah lokasi qubit-lapisan, p adalah probabilitas galat per lokasi, N adalah jumlah tembakan, dan hasil observabel ±1 tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>P₀=(1−p)⁽ⁿᴰ⁾ dan σ̄≤1/√N. Langkah 1: hitung L=nD lalu evaluasi P₀ dengan p yang diberikan. Langkah 2: hitung batas σ̄ dari jumlah tembakan N dan bandingkan dengan toleransi estimasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n=20, D=10, p=0,001, diperoleh L=200 dan P₀=0,999²⁰⁰≈0,818566; untuk N=10.000 pengukuran, batas galat baku rerata hasil ±1 adalah 1/√10.000=0,0100. Latihan: hitung P₀ jika D=5 dengan p tetap (Jawaban: 0,999¹⁰⁰≈0,904792).</p>
  <h4>Batas Cakupan</h4><p>Kasus ini menggunakan model galat independen dan tidak membahas optimasi perangkat tertentu, detail fabrikasi, maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 18C menerapkan pemodelan noise pada 18A dan kriteria pendekatan pada 18B, lalu memotivasi kebutuhan FTQC pada 18D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan peluang bebas galat seluruh sirkuit dengan fidelitas keluaran tanpa memeriksa bagaimana jenis galat memengaruhi observabel yang diukur.</p>
  </details>
  <details>
  <summary><h3>D. Peta jalan menuju toleransi kesalahan kuantum (FTQC)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hubungan konseptual antara galat fisik, ambang galat kode, jarak kode, dan penurunan galat logis dalam jalur menuju FTQC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan model penskalaan ilustratif untuk menghitung galat logis dan mengidentifikasi syarat kualitatif agar koreksi kesalahan berpotensi menguntungkan.</p>
  <h4>Poin bahasan</h4><p>Pada skema kode koreksi kesalahan, pengodean, pengukuran sindrom, dekode, dan operasi logis harus bekerja bersama, sementara ambang galat bergantung pada kode dan arsitektur. Model ilustratif pL≈A(p/pth)^((d+1)/2) untuk p di bawah pth menunjukkan bahwa jarak kode d yang lebih besar dapat menurunkan galat logis pada kondisi modelnya, tetapi bukan hukum universal untuk semua perangkat (Nielsen &amp; Chuang, 2010, Ch. 10).</p>
  <h4>Definisi &amp; notasi</h4><p>p adalah probabilitas galat fisik per lokasi, pL adalah probabilitas galat logis dalam satu siklus, pth adalah ambang galat model, d adalah jarak kode bilangan bulat positif, dan A adalah konstanta tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>pL≈A(p/pth)^((d+1)/2), berlaku sebagai model ilustratif saat p di bawah pth. Langkah 1: hitung rasio p/pth. Langkah 2: pangkatkan rasio itu dengan (d+1)/2, kalikan dengan A, lalu tafsirkan hasil sebagai estimasi pL model.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan A=0,100, p=1,00×10⁻³, pth=1,00×10⁻², dan d=5, rasio p/pth=0,100 serta eksponen=(5+1)/2=3, sehingga pL≈0,100×0,100³=1,00×10⁻⁴. Latihan: hitung pL model untuk d=3 dengan parameter lain tetap (Jawaban: 1,00×10⁻³).</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan prinsip penskalaan dan tahapan umum FTQC, tanpa detail material fabrikasi maupun implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 18D menanggapi risiko galat yang dihitung pada 18C dan menutup jalur teknis sebelum evaluasi pembelajaran di 18E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai ambang dan konstanta A pada model ilustratif berlaku universal untuk semua kode, perangkat, dan decoder.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguasaan 18 bab Buku 15</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini merancang evaluasi kumulatif yang menguji pemahaman konsep, penggunaan persamaan, dan penalaran batas cakupan dari 18 bab Buku 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung skor evaluasi 18 butir dengan rubrik seragam dan menentukan apakah ambang kelulusan 80 persen tercapai.</p>
  <h4>Poin bahasan</h4><p>Penilaian berbasis kriteria dapat memisahkan ketepatan konsep, langkah matematis, dan interpretasi agar kesalahan tidak disamarkan oleh skor total. Untuk 18 butir dengan skor maksimum 2 per butir, skor maksimum adalah 36 dan ambang 80 persen memerlukan sedikitnya 29 poin jika skor dinyatakan sebagai bilangan bulat (Nielsen &amp; Chuang, 2010, Ch. 2).</p>
  <h4>Definisi &amp; notasi</h4><p>sᵢ adalah skor butir ke-i dengan nilai 0, 1, atau 2, S=Σᵢ₌₁¹⁸sᵢ adalah skor total dalam poin, Smax=36 poin, dan ambang kelulusan adalah 0,80Smax.</p>
  <h4>Rumus &amp; prosedur</h4><p>S=Σᵢ₌₁¹⁸sᵢ; lulus jika S≥⌈0,80×36⌉=29 poin. Langkah 1: jumlahkan skor seluruh 18 butir. Langkah 2: bandingkan jumlah tersebut dengan 29 poin dan tandai topik butir yang kehilangan skor untuk ditinjau ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika skor 18 butir berjumlah 30 poin, persentase nilai=30/36×100%=83,333…% dan peserta lulus karena 30≥29. Latihan: apakah skor 28 poin memenuhi ambang? (Jawaban: tidak, karena 28 di bawah 29).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi ini mengukur penguasaan materi 18 bab Buku 15 dan tidak menambahkan materi fabrikasi atau implementasi penuh QEC Buku 11.</p>
  <h4>Keterkaitan</h4><p>Subbab 18E merangkum capaian yang mendasari 18A sampai 18D dan menjadi penutup evaluasi Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ambang 28 poin sebagai kelulusan keliru karena 80 persen dari 36 adalah 28,8 dan skor harus berupa bilangan bulat.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2><ul>
<li>Nielsen, M. A., &amp; Chuang, I. L. (2010). Quantum Computation and Quantum Information (10th Anniversary ed.). Cambridge University Press. ISBN 978-1-107-00217-3.</li>
<li>Griffiths, D. J., &amp; Schroeter, D. F. (2018). Introduction to Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-107-18963-8.</li>
<li>Sakurai, J. J., &amp; Napolitano, J. (2020). Modern Quantum Mechanics (3rd ed.). Cambridge University Press. ISBN 978-1-108-47322-4.</li>
<li>Shankar, R. (1994). Principles of Quantum Mechanics (2nd ed.). Plenum Press. ISBN 978-0-306-44790-7.</li>
<li>Temme, K., Bravyi, S., &amp; Gambetta, J. M. (2017). Error mitigation for short-depth quantum circuits. Physical Review Letters, 119, 180509. DOI: 10.1103/PhysRevLett.119.180509.</li>
<li>Krantz, P., Kjaergaard, M., Yan, F., Orlando, T. P., Gustavsson, S., &amp; Oliver, W. D. (2019). A quantum engineer's guide to superconducting qubits. Applied Physics Reviews, 6, 021318. DOI: 10.1063/1.5089550.</li>
</ul>