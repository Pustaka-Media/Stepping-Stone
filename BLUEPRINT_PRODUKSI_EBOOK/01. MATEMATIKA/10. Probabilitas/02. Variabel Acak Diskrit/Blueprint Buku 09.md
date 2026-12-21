<h1>Peluang dan Harapan Bersyarat pada Variabel Acak Diskrit</h1>

<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 10. Probabilitas | <strong>Rumpun:</strong> 02. Variabel Acak Diskrit | <strong>Buku:</strong> 09</p>
<p><strong>Level &amp; Prasyarat:</strong> Sarjana awal (S1) Matematika, Statistika, Sains Data, dan Teknik. Prasyarat meliputi kalkulus dasar deret tak hingga, peluang kejadian dan kombinatorika (Buku 01–06), distribusi serta ekspektasi peubah acak tunggal (Buku 07), dan pengantar PMF bersama serta marjinal (Buku 08).</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas sebaran bersyarat diskrit (PMF dan CDF bersyarat), independensi bersyarat, pembaruan Bayes diskrit, harapan bersyarat sebagai bilangan maupun variabel acak, Hukum Harapan Total (Adam's Law), Hukum Varian Total (Eve's Law), kovariansi bersyarat, PGF/MGF bersyarat, jumlah acak majemuk dan Persamaan Wald, peramalan MMSE serta kerugian alternatif, pemodelan hierarki dua tahap, nilai informasi (EVPI/EVSI), dan studi kasus terpadu dua cuaca. Definisi dasar peubah tunggal menjadi milik Buku 07; PMF bersama-marjinal dasar menjadi milik Buku 08; keluarga distribusi klasik menjadi milik Buku 10–11; versi kontinu dan ukuran Lebesgue menjadi milik Buku 13 atau teks pascasarjana; sedangkan estimasi berbasis sampel data menjadi milik cabang Statistika.</p>
<p><strong>Ringkasan Struktur:</strong> 20 bab, 104 subbab (variasi 5–6 subbab per bab), setiap subbab memuat Brief lengkap 8 label (7 wajib + 1 opsional terakhir).</p>

<h2>Daftar Bab Buku 09</h2>

<details>
<summary><h2>Bab 1: Ruang Peluang Bersyarat dan Pembaruan Informasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jembatan dari peluang bersyarat antar-kejadian menuju pengondisian pada nilai suatu variabel acak diskrit. Pembuktian difokuskan pada ruang sampel terhitung dan aksioma Kolmogorov yang tetap bertahan setelah pembatasan ruang sampel.</p>
  <details>
  <summary><h3>A. Pembatasan ruang sampel dan pengamatan parsial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara formal bagaimana kejadian B yang diketahui terjadi menyempitkan ruang sampel Ω menjadi Ω ∩ B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan ulang ruang sampel dan menguji keabsahan fungsi peluang setelah informasi kejadian B diterima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan himpunan hasil yang konsisten versus yang gugur akibat informasi B</li>
    <li>Syarat mutlak P(B) > 0 agar pembagian peluang bersyarat terdefinisi</li>
    <li>Perbandingan geometri massa peluang sebelum dan sesudah normalisasi ulang</li>
    <li>Rujukan pengantar peluang bersyarat kejadian (Blitzstein & Hwang, 2019, Bab 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang sampel asal Ω, kejadian penanda informasi B ⊆ Ω dengan P(B) > 0, kejadian sasaran A ⊆ Ω, dan fungsi peluang bersyarat P(A | B) = P(A ∩ B) / P(B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi himpunan hasil ω ∈ B; (2) hitung massa awal P(B) = Σ_{ω∈B} p(ω); (3) jika P(B) > 0, petakan setiap ω ∈ B ke bobot baru p(ω | B) = p(ω) / P(B) dan ω ∉ B ke 0; (4) jumlahkan bobot baru untuk ω ∈ A ∩ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua dadu setimbang dilempar (|Ω| = 36). Kejadian B: jumlah mata dadu tepat 7 (|B| = 6), kejadian A: dadu pertama bernilai 5 atau 6. Maka A ∩ B = {(5,2), (6,1)} sehingga P(A | B) = 2/6 = 1/3 ≈ 0,33. Latihan: tentukan P(dadu kedua genap | jumlah mata dadu ≤ 4) dan periksa kembali normalisasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas ruang sampel diskrit berhingga atau terhitung. Ruang kontinu bervolume nol tidak dicakup di sini dan diserahkan ke Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi Bab 1B (aksioma Kolmogorov bersyarat) dan membutuhkan konsep ruang sampel serta peluang kejadian dari cabang Probabilitas Buku 01–03.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi P(A ∩ B) dengan P(A) alih-alih P(B), sehingga arah pengondisian terbalik.</p>
  </details>
  <details>
  <summary><h3>B. Aksioma Kolmogorov pada ukuran peluang bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa untuk B tetap dengan P(B) > 0, pemetaan A ↦ P(A | B) membentuk ukuran peluang sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi tiga aksioma peluang dan menurunkan sifat komplemen, penjumlahan, serta monotonisitas untuk P(· | B).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi non-negativitas P(A | B) ≥ 0 untuk setiap A ⊆ Ω</li>
    <li>Verifikasi normalisasi P(Ω | B) = P(B | B) = 1</li>
    <li>Bukti aditivitas terhitung pada barisan kejadian saling lepas A₁, A₂, …</li>
    <li>Turunan cepat: P(Aᶜ | B) = 1 − P(A | B) dan P(A₁ ∪ A₂ | B) = P(A₁ | B) + P(A₂ | B) − P(A₁ ∩ A₂ | B)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>P(· | B) disebut ukuran peluang bersyarat terhadap B (Ross, 2020, Bab 3). Barisan {Aᵢ} saling lepas memenuhi Aᵢ ∩ Aⱼ = ∅ untuk i ≠ j.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti aditivitas: (∪ᵢ Aᵢ) ∩ B = ∪ᵢ (Aᵢ ∩ B) yang juga saling lepas. Karena P bersifat aditif terhitung, P((∪ᵢ Aᵢ) ∩ B) / P(B) = Σᵢ P(Aᵢ ∩ B) / P(B) = Σᵢ P(Aᵢ | B). Prosedur verifikasi soal: selalu kunci kondisi B tetap sama di seluruh suku sebelum memakai aturan komplemen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji kualitas 100 komponen dengan 12 cacat (B = komponen dari pemasok I, 40 unit, 6 cacat), P(cacat | B) = 6/40 = 0,15 dan P(baik | B) = 1 − 0,15 = 0,85. Latihan: buktikan P(A₁ ⊆ A₂ ⇒ P(A₁ | B) ≤ P(A₂ | B)) dengan menyatakan A₂ = A₁ ∪ (A₂ \ A₁).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi ukuran bersyarat reguler untuk σ-aljabar umum (Durrett, 2019, Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin bahwa seluruh identitas distribusi tunggal dari Buku 07 boleh dipakai ulang di dalam dunia bersyarat Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan P(A | B₁) + P(A | B₂) = 1 padahal yang wajib berjumlah 1 adalah P(A | B) + P(Aᶜ | B).</p>
  </details>
  <details>
  <summary><h3>C. Aturan perkalian berantai dan pohon peluang</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pengondisian berurutan dengan peluang irisan multi-tahap tanpa asumsi independensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peluang irisan k kejadian bertahap melalui aturan rantai dan memeriksa konsistensi cabang pohon.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan perkalian dua kejadian P(A ∩ B) = P(B)P(A | B)</li>
    <li>Induksi ke rantai P(A₁ ∩ … ∩ Aₖ) dengan syarat P(A₁ ∩ … ∩ Aₖ₋₁) > 0</li>
    <li>Representasi pohon berlabel dan uji jumlah cabang keluar setiap simpul = 1</li>
    <li>Deteksi cabang mustahil (peluang 0) agar pembagian tidak gagal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kejadian berurutan A₁, A₂, …, Aₖ dengan peluang jalur Πⱼ P(Aⱼ | ∩ᵢ<ⱼ Aᵢ). Syarat terdefinisi: setiap irisan awal memiliki peluang positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) urutkan kejadian secara kronologis atau kausal-informasional; (2) tuliskan peluang marjinal tahap 1; (3) pada setiap cabang tahap j, cantumkan peluang bersyarat terhadap seluruh riwayat cabang sebelumnya; (4) kalikan bobot sepanjang jalur untuk irisan dan jumlahkan jalur berbeda untuk gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kotak berisi 3 bola merah dan 2 bola biru, diambil 2 bola tanpa pengembalian. P(merah₁ ∩ biru₂) = (3/5)(2/4) = 6/20 = 0,30; P(biru₁ ∩ merah₂) = (2/5)(3/4) = 0,30. Total 1 bola merah dan 1 bola biru = 0,60. Latihan: perluas ke 3 pengambilan tanpa pengembalian dan periksa jumlah seluruh 8 jalur = 1,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai Markov stasioner atau matriks transisi pangkat tinggi yang merupakan cakupan Buku 23–25.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2). Mempersiapkan kerangka pohon peluang dua tahap pada Bab 2C, Bab 6C, dan Bab 17E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan peluang marjinal P(A₁)P(A₂) untuk pengambilan tanpa pengembalian.</p>
  </details>
  <details>
  <summary><h3>D. Partisi ruang sampel dan hukum peluang total</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemecahan ruang sampel ke dalam kepingan saling lepas mempermudah perhitungan peluang marjinal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih partisi yang tepat, memverifikasi syarat kelengkapan, dan menghitung P(A) lewat hukum peluang total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat partisi {B₁, …, Bₙ}: saling lepas sepasang-sepasang dan gabungan sama dengan Ω</li>
    <li>Penurunan P(A) = Σᵢ P(A | Bᵢ)P(Bᵢ) untuk Bᵢ dengan P(Bᵢ) > 0</li>
    <li>Perluasan ke partisi terhitung tak hingga pada ruang sampel diskrit</li>
    <li>Rujukan aplikasi hukum peluang total (Bertsekas & Tsitsiklis, 2008, Bab 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi {Bᵢ}ᵢ∈I memenuhi Bᵢ ∩ Bⱼ = ∅ (i ≠ j) dan ∪ᵢ Bᵢ = Ω. Suku dengan P(Bᵢ) = 0 diabaikan dari penjumlahan dengan konvensi 0 × (tak terdefinisi) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan tidak ada tumpang tindih antar-Bᵢ dan Σᵢ P(Bᵢ) = 1; (2) peroleh atau hitung P(A | Bᵢ) untuk tiap i; (3) bentuk penjumlahan berbobot Σᵢ P(A | Bᵢ)P(Bᵢ); (4) cek batas logis minᵢ P(A | Bᵢ) ≤ P(A) ≤ maxᵢ P(A | Bᵢ).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga mesin menghasilkan 50%, 30%, dan 20% baut dengan laju cacat 0,02, 0,03, dan 0,05. Maka P(cacat) = 0,50(0,02) + 0,30(0,03) + 0,20(0,05) = 0,010 + 0,009 + 0,010 = 0,029. Latihan: bila baut cacat bertambah 1% khusus mesin 3, hitung perubahan P(cacat).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dekomposisi integral kontinu; batas partisi hanya diskrit berhingga atau terhitung.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi Hukum Harapan Total (Bab 9) dan pembaruan Bayes (Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan irisan Bᵢ yang saling tumpang tindih ke dalam partisi sehingga Σ P(Bᵢ) > 1.</p>
  </details>
  <details>
  <summary><h3>E. Transisi dari kejadian ke nilai variabel acak</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sudut pandang dari kejadian tunggal B menjadi partisi terstruktur {X = x} yang dibangkitkan oleh variabel acak diskrit X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan kejadian {X = x} menjadi partisi alami ruang sampel dan menyiapkan definisi PMF bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dukungan diskrit S_X = {x : P(X = x) > 0}</li>
    <li>Bukti bahwa keluarga kejadian { {X = x} : x ∈ S_X } membentuk partisi Ω (kecuali himpunan peluang nol)</li>
    <li>Penggunaan simbol X sebagai label peubah dan x sebagai realisasi numerik</li>
    <li>Motivasi efisiensi notasi bersyarat tingkat peubah (Blitzstein & Hwang, 2019, Bab 9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak diskrit X: Ω → ℝ dengan dukungan S_X yang berhingga atau terhitung. Kejadian atomik ditulis {X = x} dan peluangnya p_X(x) = P(X = x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) daftar seluruh nilai x ∈ S_X; (2) verifikasi {X = x₁} ∩ {X = x₂} = ∅ untuk x₁ ≠ x₂; (3) periksa Σ_{x∈S_X} p_X(x) = 1; (4) untuk peubah lain Y, substitusi B = {X = x} ke dalam P(Y = y | B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika X ∈ {0, 1, 2} menyatakan banyaknya pesan masuk per menit dengan p_X(0)=0,20, p_X(1)=0,50, p_X(2)=0,30, maka tiga kejadian {X=0}, {X=1}, {X=2} mempartisi Ω. Untuk Y = jumlah pesan penting, kita dapat mendefinisikan tiga sebaran terpisah P(Y = y | X = x) bagi x = 0, 1, 2. Latihan: tuliskan syarat agar kejadian {X ≤ 1} juga dapat menjadi bagian dari partisi biner.</p>
  <h4>Batas Cakupan</h4>
  <p>Definisi dasar peubah acak tunggal dan CDF miliknya telah dibahas pada Buku 07; di sini hanya ditinjau untuk membentuk partisi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 ke Bab 2 (PMF bersyarat) dan Bab 7 (harapan bersyarat sebagai fungsi dari X).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ekspresi {X = x} dengan bilangan x itu sendiri atau mencampurkan notasi peubah kapital dan nilai huruf kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Fungsi Massa Peluang (PMF) Bersyarat Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji objek utama buku: PMF bersyarat p_{Y|X}(y|x), cara menurunkannya dari tabel bersama maupun skenario dua tahap, serta penanganan kasus batas ketika p_X(x) bernilai nol.</p>
  <details>
  <summary><h3>A. Definisi formal PMF bersyarat p_{Y|X}(y|x)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi massa peluang bersyarat dua peubah diskrit dan mengaitkannya dengan PMF bersama serta marjinal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi p_{Y|X}(y|x), menyebutkan syarat domain, dan memverifikasi validitasnya sebagai PMF terhadap y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus p_{Y|X}(y | x) = p_{X,Y}(x, y) / p_X(x) untuk p_X(x) > 0</li>
    <li>Verifikasi dua syarat PMF: non-negatif dan Σ_y p_{Y|X}(y | x) = 1 untuk tiap x tetap</li>
    <li>Pemisahan makna antara p_{Y|X}(y | x) dan p_{X|Y}(x | y)</li>
    <li>Penggunaan dukungan bersyarat S_{Y|X=x} = {y : p_{X,Y}(x, y) > 0}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>p_{X,Y}(x,y) adalah PMF bersama X dan Y; p_X(x) = Σ_y p_{X,Y}(x,y) adalah PMF marjinal X; p_{Y|X}(y|x) adalah PMF bersyarat Y diberikan X = x (Ross, 2020, Bab 6–7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan p_X(x) > 0; (2) bagi setiap entri irisan p_{X,Y}(x, y) dengan p_X(x); (3) periksa 0 ≤ p_{Y|X}(y|x) ≤ 1; (4) jumlahkan terhadap seluruh y ∈ S_Y dan pastikan tepat bernilai 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan p_{X,Y}(0,0)=0,10; p_{X,Y}(0,1)=0,30; p_{X,Y}(1,0)=0,24; p_{X,Y}(1,1)=0,36. Maka p_X(0)=0,40 dan p_X(1)=0,60. Untuk X=0: p_{Y|X}(0|0)=0,10/0,40=0,25 dan p_{Y|X}(1|0)=0,75. Untuk X=1: p_{Y|X}(0|1)=0,40 dan p_{Y|X}(1|1)=0,60. Latihan: susun p_{X|Y}(x|y) untuk y ∈ {0,1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembentukan tabel PMF bersama dan marjinal secara luas menjadi cakupan Buku 08; Bab 2 ini fokus pada struktur dan sifat PMF bersyarat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi CDF bersyarat (Bab 3) dan harapan bersyarat (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan p_{Y|X}(y|x) terhadap x alih-alih terhadap y saat menguji normalisasi.</p>
  </details>
  <details>
  <summary><h3>B. Normalisasi baris dan kolom pada tabel kontingensi bersama</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca membaca tabel bersama 2×3 atau 3×3 secara cepat tanpa mencampuradukkan bobot baris dan bobot kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak seluruh sebaran bersyarat baris maupun kolom dari tabel bersama serta mengembalikan tabel bersama dari salah satunya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencocokan p_{Y|X}(·|x) dengan normalisasi baris X = x</li>
    <li>Pencocokan p_{X|Y}(·|y) dengan normalisasi kolom Y = y</li>
    <li>Rekonstruksi p_{X,Y}(x,y) = p_{Y|X}(y|x)p_X(x) = p_{X|Y}(x|y)p_Y(y)</li>
    <li>Uji simetri konsistensi total tabel = 1,00</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris menyatakan realisasi X, kolom menyatakan realisasi Y. Jumlah baris ke-i adalah p_X(x_i) dan jumlah kolom ke-j adalah p_Y(y_j).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung total baris p_X(x_i) dan total kolom p_Y(y_j); (2) pastikan Σ_i p_X(x_i) = Σ_j p_Y(y_j) = 1; (3) bagi baris ke-i dengan p_X(x_i) untuk p_{Y|X}(·|x_i); (4) bagi kolom ke-j dengan p_Y(y_j) untuk p_{X|Y}(·|y_j).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tabel X∈{0,1} × Y∈{1,2,3}: baris X=0 berisi (0,06; 0,14; 0,20) dengan total 0,40; baris X=1 berisi (0,18; 0,24; 0,18) dengan total 0,60. Maka p_{Y|X}(·|0) = (0,15; 0,35; 0,50) dan p_{Y|X}(·|1) = (0,30; 0,40; 0,30). Latihan: hitung p_{X|Y}(0|2) dan p_{X|Y}(1|2) dari kolom Y=2 (total 0,38).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji independensi chi-kuadrat berbasis frekuensi sampel (cakupan cabang Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 6–7). Mendukung perhitungan tabel kelompok pada Bab 11 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi sel (x,y) dengan jumlah total 1 alih-alih total baris/kolom, sehingga mengembalikan peluang bersama bukan bersyarat.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi PMF bersyarat dari skenario dua tahap</h3></summary>
  <p><strong>Catatan:</strong> Dalam banyak model nyata, p_{Y|X}(y|x) dan p_X(x) diketahui terlebih dahulu, lalu PMF bersama dan marjinal diturunkan darinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkai PMF bersama dan PMF marjinal Y dari spesifikasi tahap-1 p_X(x) dan tahap-2 p_{Y|X}(y|x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola pemodelan generatif p_X(x) → p_{Y|X}(y|x) → p_{X,Y}(x,y)</li>
    <li>Penurunan p_Y(y) = Σ_x p_{Y|X}(y|x)p_X(x)</li>
    <li>Kasus dukungan Y bergantung pada nilai x (misal 0 ≤ y ≤ x)</li>
    <li>Contoh pencabutan sampel tanpa pengembalian dua tingkat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dukungan segitiga/bergantung: {(x, y) : x ∈ S_X, y ∈ S_{Y|X=x}}. Penjumlahan marjinal hanya melintasi x yang memungkinkan nilai y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) definisikan p_X(x) dan dukungannya; (2) tulis p_{Y|X}(y|x) lengkap dengan batas y sebagai fungsi dari x; (3) kalikan keduanya menjadi p_{X,Y}(x,y); (4) jumlahkan terhadap x yang memenuhi syarat y ∈ S_{Y|X=x} untuk memperoleh p_Y(y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jumlah pesanan masuk X ∈ {1, 2} dengan p_X(1)=0,40, p_X(2)=0,60. Mengingat X=x, jumlah pesanan selesai tepat waktu Y ∈ {0, …, x} bernilai seragam diskrit 1/(x+1). Maka p_{X,Y}(1,1)=0,40×0,50=0,20; p_{X,Y}(2,1)=0,60×(1/3)=0,20; sehingga p_Y(1)=0,40. Latihan: hitung p_Y(0) dan p_Y(2) serta periksa totalnya = 1,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan teorema keluarga distribusi klasik Binomial/Hipergeometrik secara menyeluruh (cakupan Buku 10–11).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 6–7). Dasar langsung untuk Bab 6C (first-step conditioning) dan Bab 14 (jumlah acak majemuk).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas y ≤ x ketika menjumlahkan p_{X,Y}(x, y) untuk mencari p_Y(y).</p>
  </details>
  <details>
  <summary><h3>D. PMF bersyarat majemuk p_{Z|X,Y}(z|x,y) dan p_{Y,Z|X}</h3></summary>
  <p><strong>Catatan:</strong> Memperluas konsep pengondisian dari satu peubah menjadi dua atau lebih peubah penjelas sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan memverifikasi PMF bersyarat bersama p_{Y,Z|X} serta PMF bersyarat penuh p_{Z|X,Y}.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi p_{Y,Z|X}(y,z|x) = p_{X,Y,Z}(x,y,z) / p_X(x)</li>
    <li>Definisi p_{Z|X,Y}(z|x,y) = p_{X,Y,Z}(x,y,z) / p_{X,Y}(x,y)</li>
    <li>Faktorisasi berantai p_{Y,Z|X}(y,z|x) = p_{Y|X}(y|x) p_{Z|X,Y}(z|x,y)</li>
    <li>Marjinalisasi bersyarat p_{Y|X}(y|x) = Σ_z p_{Y,Z|X}(y,z|x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Triple peubah acak diskrit (X, Y, Z) dengan PMF bersama p_{X,Y,Z}(x,y,z). Syarat definisi: penyebut p_X(x) > 0 atau p_{X,Y}(x,y) > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kunci variabel di sebelah kanan garis tegak; (2) pastikan peluang bersama variabel kondisi positif; (3) bagi p_{X,Y,Z} dengan peluang bersama kondisi; (4) gunakan faktorisasi berantai untuk menyederhanakan perhitungan 3 tahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem memiliki X ∈ {0,1} (mode hemat/penuh), Y ∈ {0,1} (status sensor), dan Z ∈ {0,1} (alarm). Bila p_X(1)=0,50, p_{Y|X}(1|1)=0,80, dan p_{Z|X,Y}(1|1,1)=0,90, maka p_{Y,Z|X}(1,1|1)=0,80×0,90=0,72 dan p_{X,Y,Z}(1,1,1)=0,36. Latihan: tuliskan rumus p_{Y|X,Z}(y|x,z) dari p_{Y,Z|X}.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada dimensi kecil (3 peubah diskrit) untuk keperluan pembuktian dan contoh; jaringan Bayesian skala besar ada di cabang Ilmu Komputer/AI.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 6–7). Prasyarat untuk Bab 4 (independensi bersyarat) dan Bab 9B (hukum iterasi bertingkat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap p_{Z|X,Y}(z|x,y) selalu sama dengan p_{Z|X}(z|x) tanpa memeriksa independensi bersyarat.</p>
  </details>
  <details>
  <summary><h3>E. Kasus batas p_X(x) = 0 dan konvensi keterdefinisian</h3></summary>
  <p><strong>Catatan:</strong> Menangani ketelitian matematis ketika suatu nilai x tidak berada dalam dukungan S_X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa p_{Y|X}(·|x) tidak terdefinisi ketika p_X(x) = 0 dan menerapkan konvensi penjumlahan yang benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan aljabar ketakterdefinisian 0/0 pada p_{X,Y}(x,y)/p_X(x)</li>
    <li>Pernyataan 'hampir pasti' (almost surely) pada ruang diskrit: berlaku untuk seluruh x ∈ S_X</li>
    <li>Konvensi Σ_{x: p_X(x)>0} pada pembuktian hukum peluang dan harapan total</li>
    <li>Perbedaan nilai tidak mungkin (p_X(x)=0) dengan nilai yang sangat jarang (p_X(x)=10⁻⁶)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Himpunan nol diskrit N = {x : p_X(x) = 0}. Sifat bersyarat disebut berlaku hampir pasti jika berlaku untuk semua ω ∉ {X ∈ N}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan kerja: (1) selalu periksa p_X(x) > 0 sebelum mengevaluasi rumus p_{Y|X}(y|x); (2) bila p_X(x)=0, nyatakan tidak terdefinisi dan jangan memaksa nilai 0 atau 1; (3) batasi indeks penjumlahan hukum total pada dukungan S_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika X adalah hasil lemparan dadu adil ∈ {1,2,3,4,5,6}, maka p_{Y|X}(y | 7) tidak terdefinisi karena p_X(7) = 0. Sebaliknya, pada dua dadu, untuk X = 2, p_X(2) = 1/36 > 0 sehingga p_{Y|X}(y | 2) terdefinisi penuh. Latihan: identifikasi pasangan (x,y) terlarang bila Y = X + Z dan Z ∈ {0,1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengondisian terhadap peristiwa peluang nol pada variabel acak kontinu (paradoks Borel-Kolmogorov dibahas pada teori peluang lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 6–7). Menjaga ketelitian formal dalam Bab 7B (E[Y|X] terdefinisi hampir pasti) dan Bab 9E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengisi nilai p_{Y|X}(y|x) = 0 ketika p_X(x) = 0, yang melanggar aksioma Σ_y p_{Y|X}(y|x) = 1.</p>
  </details>
  <details>
  <summary><h3>F. Uji konsistensi numerik dan pemeriksaan dukungan bersama</h3></summary>
  <p><strong>Catatan:</strong> Memberikan daftar periksa aljabar dan skrip konseptual untuk memvalidasi tabel PMF bersyarat sebelum dipakai dalam perhitungan lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit suatu spesifikasi PMF bersyarat terhadap empat syarat konsistensi sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji non-negativitas seluruh sel p_{Y|X}(y|x) ≥ 0</li>
    <li>Uji normalisasi baris Σ_y p_{Y|X}(y|x) = 1 untuk tiap x ∈ S_X</li>
    <li>Uji kompatibilitas marjinal Σ_x p_{Y|X}(y|x)p_X(x) ∈ [0,1] dan total = 1</li>
    <li>Uji toleransi pembulatan numerik (misal |jumlah − 1| < 10⁻⁹)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residual normalisasi r(x) = |Σ_y p_{Y|X}(y|x) − 1|. Tabel dinyatakan valid secara numerik jika max_{x∈S_X} r(x) ≤ ε (misal ε = 10⁻⁹).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Algoritma verifikasi: (1) iterasi seluruh x ∈ S_X; (2) cek setiap entri ≥ 0; (3) hitung r(x); (4) hitung p_{X,Y}(x,y) = p_{Y|X}(y|x)p_X(x) dan cek |Σ_{x,y} p_{X,Y}(x,y) − 1| ≤ ε; (5) bila gagal, lacak pembulatan atau sel hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Spesifikasi menyatakan untuk X=1: p_{Y|X}(0|1)=0,33; p_{Y|X}(1|1)=0,33; p_{Y|X}(2|1)=0,33. Maka r(1) = |0,99 − 1| = 0,01 > 10⁻⁹, menandakan kesalahan pembulatan yang seharusnya ditulis 1/3. Latihan: periksa tabel 3×3 hasil pembulatan dua desimal dan sesuaikan dalam bentuk pecahan eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pustaka pemrograman statistik lanjutan atau inferensi numerik MCMC.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 6–7). Digunakan kembali pada protokol verifikasi numerik Bab 19E dan studi kasus Bab 20B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima tabel bersyarat dengan jumlah baris 0,98 atau 1,02 sebagai hasil yang 'cukup dekat' tanpa koreksi pecahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Distribusi Kumulatif Bersyarat dan Peluang Peristiwa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas CDF bersyarat F_{Y|X}(y|x) untuk variabel acak diskrit, termasuk sifat fungsi tangga, peluang interval, serta perbandingan pengurutan stokastik antar-kelompok kondisi.</p>
  <details>
  <summary><h3>A. Definisi CDF bersyarat F_{Y|X}(y|x)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi sebaran kumulatif bersyarat sebagai jumlah PMF bersyarat sampai ambang y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung F_{Y|X}(y|x) untuk sebarang bilangan real y ∈ ℝ dan membuktikan keempat sifat dasarnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus F_{Y|X}(y | x) = P(Y ≤ y | X = x) = Σ_{t ≤ y} p_{Y|X}(t | x)</li>
    <li>Bukti sifat tak turun, kontinu kanan (càdlàg), limit −∞ = 0, dan limit +∞ = 1</li>
    <li>Evaluasi F_{Y|X}(y|x) pada titik di antara dua nilai dukungan diskrit</li>
    <li>Kaitan dengan hukum peluang total: F_Y(y) = Σ_x F_{Y|X}(y|x)p_X(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>CDF bersyarat F_{Y|X}(·|x) : ℝ → [0, 1] untuk setiap x ∈ S_X. Batas kiri ditulis F_{Y|X}(y⁻ | x) = P(Y < y | X = x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) urutkan nilai dukungan S_{Y|X=x} secara menaik y₁ < y₂ < …; (2) hitung jumlah kumulatif c_k = Σ_{j≤k} p_{Y|X}(y_j | x); (3) tulis bentuk sepotong-sepotong F_{Y|X}(y|x) = 0 (y < y₁), c_k (y_k ≤ y < y_{k+1}), dan 1 (y ≥ y_max).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 2B untuk X=0, dukungan Y={1,2,3} dengan PMF (0,15; 0,35; 0,50). Maka F_{Y|X}(y|0) = 0 untuk y<1; 0,15 untuk 1≤y<2; 0,50 untuk 2≤y<3; dan 1,00 untuk y≥3. Evaluasi F_{Y|X}(2,7 | 0) = 0,50. Latihan: susun F_{Y|X}(y|1) dan hitung F_Y(2) = 0,40(0,50) + 0,60(0,70).</p>
  <h4>Batas Cakupan</h4>
  <p>CDF tanpa kondisi dan sifat dasar peubah tunggal telah dibahas pada Buku 07; fokus di sini adalah ketergantungan pada kondisi x.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 2–3). Melengkapi Bab 2A dan menjadi alat untuk perbandingan ekor distribusi pada Bab 3D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap F_{Y|X}(y|x) bernilai 0 di titik y = 2,5 padahal CDF bersifat kontinu kanan dan konstan di antara titik massa.</p>
  </details>
  <details>
  <summary><h3>B. Lompatan dan pemulihan PMF dari CDF bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa PMF bersyarat dapat dipulihkan secara unik dari besar lompatan fungsi tangga CDF bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung p_{Y|X}(y|x) langsung dari selisih batas kanan dan kiri F_{Y|X}(·|x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas lompatan p_{Y|X}(y | x) = F_{Y|X}(y | x) − F_{Y|X}(y⁻ | x)</li>
    <li>Penyederhanaan untuk dukungan bilangan bulat: p_{Y|X}(k | x) = F_{Y|X}(k | x) − F_{Y|X}(k − 1 | x)</li>
    <li>Titik tanpa lompatan memiliki massa bersyarat nol</li>
    <li>Keunikan korespondensi satu-satu antara PMF dan CDF bersyarat diskrit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Lompatan di titik y dinotasikan ΔF_{Y|X}(y|x) = F_{Y|X}(y|x) − lim_{t↑y} F_{Y|X}(t|x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi semua titik diskontinuitas pada grafik tangga F_{Y|X}(·|x); (2) hitung tinggi lompatan di tiap titik; (3) periksa jumlah seluruh tinggi lompatan = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui F_{Y|X}(y|x) bernilai 0 (y<0), 0,20 (0≤y<2), 0,65 (2≤y<5), dan 1,00 (y≥5). Titik lompatan berada di {0, 2, 5} dengan p_{Y|X}(0|x)=0,20, p_{Y|X}(2|x)=0,45, dan p_{Y|X}(5|x)=0,35. Latihan: bila seorang menulis P(Y=3|x), tunjukkan nilainya 0 langsung dari selisih batas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diferensiasi CDF untuk memperoleh PDF kontinu (cakupan Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 2–3). Menghubungkan kembali CDF bersyarat ke perhitungan momen di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis p_{Y|X}(k|x) = F_{Y|X}(k|x) − F_{Y|X}(k−1|x) untuk dukungan bukan bilangan bulat berjarak 1.</p>
  </details>
  <details>
  <summary><h3>C. Peluang interval dan peristiwa bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketelitian tanda ketidaksamaan (< versus ≤) pada perhitungan peluang interval diskrit bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung empat bentuk peluang interval bersyarat secara tepat tanpa kesalahan titik ujung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P(a < Y ≤ b | X = x) = F_{Y|X}(b | x) − F_{Y|X}(a | x)</li>
    <li>P(a ≤ Y ≤ b | X = x) = F_{Y|X}(b | x) − F_{Y|X}(a⁻ | x)</li>
    <li>P(a < Y < b | X = x) = F_{Y|X}(b⁻ | x) − F_{Y|X}(a | x)</li>
    <li>Peluang ekor atas P(Y > a | X = x) = 1 − F_{Y|X}(a | x) dan P(Y ≥ a | X = x) = 1 − F_{Y|X}(a⁻ | x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kelangsungan hidup bersyarat (survival function) diskrit: S_{Y|X}(y | x) = P(Y > y | X = x) = 1 − F_{Y|X}(y | x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tandai secara eksplisit apakah titik ujung a dan b termasuk; (2) ubah ke selisih F atau F⁻; (3) verifikasi dengan menjumlahkan langsung p_{Y|X}(y|x) pada y yang masuk interval.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada dukungan Y ∈ {0,1,2,3,4} dengan p_{Y|X}(·|x) = (0,10; 0,20; 0,30; 0,25; 0,15): P(1 < Y ≤ 3 | x) = F(3|x) − F(1|x) = 0,85 − 0,30 = 0,55. Sementara P(1 ≤ Y ≤ 3 | x) = 0,85 − 0,10 = 0,75. Latihan: hitung P(Y ≥ 2 | x) dan P(Y > 2 | x) lalu jelaskan selisih 0,30.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas waktu tahan hidup kontinu atau laju kegagalan diferensial (cakupan teori keandalan).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 2–3). Menjadi dasar analisis kuantil dan median bersyarat pada Bab 16A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan P(Y ≤ b | x) dengan P(Y < b | x) seperti pada variabel kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan CDF bersyarat dan dominansi stokastik orde pertama</h3></summary>
  <p><strong>Catatan:</strong> Mengukur apakah peningkatan kondisi x 'menggeser' sebaran Y ke nilai yang lebih besar secara seragam di semua ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji hubungan dominansi stokastik orde pertama antar dua kondisi x₁ dan x₂ serta menyimpulkan implikasinya terhadap harapan bersyarat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: (Y | X = x₂) mendominasi stokastik (Y | X = x₁) jika F_{Y|X}(y | x₂) ≤ F_{Y|X}(y | x₁) untuk semua y ∈ ℝ</li>
    <li>Ekuivalensi fungsi ekor: P(Y > y | X = x₂) ≥ P(Y > y | X = x₁) untuk semua y</li>
    <li>Implikasi ke harapan (via rumus ekor diskrit): E[Y | X = x₂] ≥ E[Y | X = x₁]</li>
    <li>Bukti contoh tandingan bahwa konvers tidak berlaku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi dominansi stokastik orde pertama: (Y | X = x₂) ≥_{st} (Y | X = x₁). Untuk Y ≥ 0 bilangan bulat, E[Y | X = x] = Σ_{k=0}^∞ P(Y > k | X = x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) gabungkan seluruh titik lompatan dari S_{Y|X=x₁} dan S_{Y|X=x₂}; (2) bandingkan nilai F_{Y|X}(y|x₁) dan F_{Y|X}(y|x₂) di tiap titik; (3) jika seluruh selisih memiliki tanda yang sama, dominansi berlaku; jika kurva bersilangan, dominansi tidak berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Y ∈ {1,2,3}, kondisi x₁ memiliki PMF (0,30; 0,40; 0,30) → CDF (0,30; 0,70; 1,00); kondisi x₂ memiliki PMF (0,15; 0,35; 0,50) → CDF (0,15; 0,50; 1,00). Karena 0,15 ≤ 0,30 dan 0,50 ≤ 0,70, kondisi x₂ mendominasi x₁, dan E[Y|x₂] = 2,35 > E[Y|x₁] = 2,00. Latihan: buat sebaran x₃ dengan E[Y|x₃]=2,10 yang bersilangan CDF-nya terhadap x₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji orde pertama diskrit; dominansi orde kedua/utilitas cekung disajikan pada Bab teori keputusan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 2–3). Menjembatani analisis distribusi (Bab 3) ke perbandingan E[Y|X=x] (Bab 7) dan pengambilan keputusan (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dominansi stokastik semata-mata karena E[Y|x₂] > E[Y|x₁] tanpa memeriksa persilangan CDF.</p>
  </details>
  <details>
  <summary><h3>E. Kuantil bersyarat dan fungsi invers tergeneralisasi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan median serta kuantil tingkat q bersyarat untuk fungsi tangga diskrit yang tidak selalu invertibel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kuantil bersyarat Q_{Y|X}(q | x) dan menangani kasus nilai CDF tepat sama dengan q.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Q_{Y|X}(q | x) = inf { y ∈ ℝ : F_{Y|X}(y | x) ≥ q } untuk q ∈ (0, 1)</li>
    <li>Kasus khusus q = 0,50 sebagai median bersyarat Med(Y | X = x)</li>
    <li>Alasan mengapa kuantil bersyarat mungkin bukan satu-satunya pengurang risiko bila F tepat menyentuh q</li>
    <li>Penggunaan kuantil dalam penetapan persediaan minimum dengan peluang kekurangan dibatasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuantil bersyarat ke-q: Q_{Y|X}(q | x) = min { y ∈ S_{Y|X=x} : F_{Y|X}(y | x) ≥ q } pada dukungan berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tentukan tingkat q ∈ (0,1); (2) susun tabel CDF kumulatif F_{Y|X}(y|x); (3) pilih nilai y terkecil pertama yang memenuhi F_{Y|X}(y|x) ≥ q; (4) verifikasi F_{Y|X}(y⁻ | x) < q ≤ F_{Y|X}(y | x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Permintaan barang Y ∈ {0,1,2,3,4} saat akhir pekan (X=1) memiliki CDF (0,05; 0,20; 0,55; 0,85; 1,00). Kuantil 0,50 (median) = 2 karena 0,20 < 0,50 ≤ 0,55. Kuantil layanan 0,80 = 3 karena 0,55 < 0,80 ≤ 0,85. Latihan: tentukan semua kandidat median bila F(1|x)=0,50 dan F(2|x)=0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi kuantil regresi sampel atau interpolasi persentil perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 2–3). Menjadi landasan langsung Bab 16A–B (prediktor MAE dan kerugian pinball).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari y di mana F_{Y|X}(y|x) terdekat ke q meskipun lebih kecil dari q, sehingga melanggar syarat F ≥ q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Independensi dan Independensi Bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengurai kapan informasi satu peubah tidak mengubah sebaran peubah lain, baik secara marjinal maupun setelah dikondisikan pada peubah ketiga Z, termasuk fenomena non-implikasi dan paradoks Simpson diskrit.</p>
  <details>
  <summary><h3>A. Karakterisasi independensi melalui PMF bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan independensi marjinal dua peubah diskrit dengan ketidaktergantungan PMF bersyarat terhadap x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan ekuivalensi antara faktorisasi PMF bersama dan persamaan p_{Y|X}(y|x) = p_Y(y).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi p_{X,Y}(x,y) = p_X(x)p_Y(y) ⇔ p_{Y|X}(y|x) = p_Y(y) untuk semua x ∈ S_X</li>
    <li>Syarat dukungan persegi panjang S_{X,Y} = S_X × S_Y sebagai syarat perlu</li>
    <li>Bukti cepat bahwa satu sel pelanggaran saja cukup untuk menggugurkan independensi</li>
    <li>Notasi standar X ⊥ Y</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua peubah diskrit X dan Y disebut independen (X ⊥ Y) bila p_{X,Y}(x,y) = p_X(x)p_Y(y) untuk seluruh (x,y) ∈ ℝ² (Ross, 2020, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji: (1) cek apakah dukungan S_{X,Y} berbentuk produk Kartesius S_X × S_Y; jika terdapat sel kosong di dalam kotak, langsung tolak independensi; (2) bila berbentuk persegi panjang, bandingkan setiap baris p_{Y|X}(·|x) terhadap p_Y(·).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diketahui S_{X,Y} = {(0,0),(0,1),(1,0)} dengan peluang masing-masing 1/3. Tanpa menghitung perkalian pun, ketiadaan sel (1,1) di dalam {0,1}×{0,1} langsung memastikan X dan Y tidak independen karena p_{X,Y}(1,1)=0 ≠ (1/3)(1/3)=1/9. Latihan: uji independensi pada tabel Bab 2B.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep kovariansi dan korelasi nol sebagai bukan-syarat-cukup independensi dibahas mendalam pada Buku 08 dan hanya dirujuk singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kasus acuan bagi Bab 4B (independensi bersyarat) dan Bab 8C (E[Y|X] = E[Y]).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan independensi hanya karena satu baris p_{Y|X}(·|0) cocok dengan p_Y(·) tanpa mengecek seluruh x.</p>
  </details>
  <details>
  <summary><h3>B. Definisi independensi bersyarat X ⊥ Y | Z</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat dua peubah acak menjadi saling bebas begitu nilai peubah ketiga Z diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan dan membuktikan tiga bentuk ekuivalen definisi independensi bersyarat diskrit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk PMF bersama bersyarat: p_{X,Y|Z}(x,y|z) = p_{X|Z}(x|z)p_{Y|Z}(y|z)</li>
    <li>Bentuk reduksi bersyarat: p_{Y|X,Z}(y|x,z) = p_{Y|Z}(y|z) untuk semua z ∈ S_Z dan p_{X|Z}(x|z) > 0</li>
    <li>Bentuk faktorisasi tiga peubah: p_{X,Y,Z}(x,y,z) = g(x,z)h(y,z)</li>
    <li>Notasi baku X ⊥ Y | Z</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>X ⊥ Y | Z berarti untuk setiap z dengan p_Z(z) > 0, peubah X dan Y independen di dalam ukuran peluang bersyarat P(· | Z = z) (Blitzstein & Hwang, 2019, Bab 2 & 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah bukti ekuivalensi: mulai dari p_{X,Y|Z}(x,y|z) = p_{X|Z}(x|z)p_{Y|Z}(y|z), bagi kedua sisi dengan p_{X|Z}(x|z) > 0 untuk mendapatkan p_{Y|X,Z}(y|x,z) = p_{Y|Z}(y|z). Untuk uji faktorisasi, cek apakah p_{X,Y,Z}(x,y,z) terpisah menjadi fungsi (x,z) kali fungsi (y,z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua sensor rusak/baik (X, Y ∈ {0,1}) bergantung pada suhu ruangan Z ∈ {normal, panas}. Pada Z=normal: p_X=p_Y=0,10 dan p_{X,Y|Z}(1,1|normal)=0,01. Pada Z=panas: p_X=p_Y=0,50 dan p_{X,Y|Z}(1,1|panas)=0,25. Karena berlaku di tiap lapisan Z, maka X ⊥ Y | Z. Latihan: buktikan secara numerik bahwa X dan Y TIDAK independen secara marjinal bila P(Z=panas)=0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian struktur d-separation graf berarah asiklik (DAG) tidak dicakup; itu milik cabang Ilmu Komputer/Grafis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bagi penyederhanaan hukum kovariansi total (Bab 12E) dan model dua tahap (Bab 14 & 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap X ⊥ Y | Z otomatis membuat p_{X,Y}(x,y) = p_X(x)p_Y(y).</p>
  </details>
  <details>
  <summary><h3>C. Independensi bersyarat tidak menyiratkan independensi marjinal (dan sebaliknya)</h3></summary>
  <p><strong>Catatan:</strong> Membongkar dua kekeliruan logis klasik: perancu bersama dan efek benturan (explaining away).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberikan contoh tandingan eksplisit untuk kedua arah non-implikasi antara X ⊥ Y dan X ⊥ Y | Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah 1 (X ⊥ Y | Z ⇏ X ⊥ Y): skema rantai penyebab bersama X ← Z → Y</li>
    <li>Arah 2 (X ⊥ Y ⇏ X ⊥ Y | Z): skema penjumlahan/benturan X → Z ← Y</li>
    <li>Analisis mekanisme explaining away pada peubah biner independen</li>
    <li>Peran struktur pengamatan dalam menjaga validitas kesimpulan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontercontoh struktur (Z = X + Y): dua peubah bebas X, Y ∈ {0,1} menjadi bergantung negatif sempurna saat Z = 1 diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi arah 2: (1) tetapkan X, Y independen adil (masing-masing 0,50); (2) definisikan Z = X + Y; (3) hitung P(Y=1 | X=1, Z=1) = 0 ≠ P(Y=1 | Z=1) = 0,50; (4) simpulkan X ⊥̸ Y | Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua alarm independen X dan Y menyala masing-masing dengan peluang 0,20. Diketahui Z = max(X,Y) = 1 (setidaknya satu alarm berbunyi). P(Z=1) = 1 − 0,80² = 0,36. Maka P(X=1 | Z=1) = 0,20/0,36 ≈ 0,556, sedangkan P(X=1 | Y=1, Z=1) = P(X=1 | Y=1) = P(X=1) = 0,20 dan P(X=1 | Y=0, Z=1) = 0,16/0,16 = 1,00 (efek explaining away yang tajam). Latihan: hitung ulang bila Z = X + Y.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas inferensi kausal formal (do-calculus Pearl); fokus pada identitas peluang diskrit murni.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2 &amp; 7). Membekali kewaspadaan sebelum Bab 5 (Bayes berantai) dan Bab 12D (kovariansi semu).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kondisi Z dalam rumus tanpa memeriksa apakah Z penyebab bersama atau akibat bersama.</p>
  </details>
  <details>
  <summary><h3>D. Paradoks Simpson dalam tabel peluang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana arah ketidaksamaan P(Y=1 | X=1, Z=z) > P(Y=1 | X=0, Z=z) untuk semua z dapat berbalik pada tabel marjinal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dan menjelaskan pembalikan tanda asosiasi melalui bobot P(Z = z | X = x) yang timpang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan rata-rata terbobot P(Y=1|X=x) = Σ_z P(Y=1|X=x,Z=z)P(Z=z|X=x)</li>
    <li>Syarat terjadinya pembalikan arah: perbedaan tajam antara P(Z|X=1) dan P(Z|X=0)</li>
    <li>Batas aljabar: nilai agregat tetap berada di antara nilai bersyarat terendah dan tertinggi</li>
    <li>Identifikasi perancu dalam konteks edukasi/kesehatan/operasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembalikan arah asosiasi (Simpson's paradox): P(Y=1|X=1,Z=z) > P(Y=1|X=0,Z=z) ∀z ∈ S_Z, namun P(Y=1|X=1) < P(Y=1|X=0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnostik: (1) hitung rasio bersyarat per lapisan z; (2) periksa tabel bobot P(Z=z|X=1) versus P(Z=z|X=0); (3) hitung peluang marjinal via hukum peluang total; (4) jika arah berbalik, identifikasi perancu Z sebagai penyebab perbedaan bobot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perawatan X=1 vs X=0 pada penyakit ringan (Z=0) dan berat (Z=1). Pada Z=0: P(sembuh|X=1,Z=0)=0,90 vs P(sembuh|X=0,Z=0)=0,85. Pada Z=1: P(sembuh|X=1,Z=1)=0,60 vs P(sembuh|X=0,Z=1)=0,55. Namun X=1 diberi 80% kasus berat (P(Z=1|X=1)=0,80), sehingga P(sembuh|X=1)=0,20(0,90)+0,80(0,60)=0,66. X=0 hanya 20% kasus berat, sehingga P(sembuh|X=0)=0,80(0,85)+0,20(0,55)=0,79. Latihan: cari ambang P(Z=1|X=1) tempat pembalikan mulai terjadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan memilih tabel bersyarat atau marjinal untuk kebijakan bergantung pada graf kausal, yang berada di luar fokus buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2 &amp; 7). Menghubungkan Bab 1D (hukum peluang total) dengan Bab 17D (efek Simpson pada ekspektasi bersyarat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap paradoks Simpson sebagai kesalahan hitung aritmetika padahal itu murni akibat ketidakseimbangan bobot lapisan.</p>
  </details>
  <details>
  <summary><h3>E. Protokol audit tabel tiga arah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun metode sistematis untuk mengecek seluruh relasi independensi bersyarat pada distribusi diskrit tiga peubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji X ⊥ Y | Z secara menyeluruh dan mendeteksi pelanggaran sekecil apa pun pada tabel 2×2×2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan tabel 3D menjadi |S_Z| irisan matriks 2D</li>
    <li>Perhitungan determinan 2×2 bersyarat untuk tiap irisan z</li>
    <li>Kaitan determinan nol dengan faktorisasi baris×kolom pada irisan z</li>
    <li>Pencatatan rasio odds bersyarat OR(X,Y|Z=z)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada irisan biner Z=z, det_z = p_{00|z}p_{11|z} − p_{01|z}p_{10|z}. Independensi bersyarat biner setara dengan det_z = 0 untuk setiap z ∈ S_Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) normalisasi tiap irisan p_{X,Y|Z}(·,·|z); (2) hitung det_z; (3) jika semua det_z = 0 (dalam toleransi ε), nyatakan X ⊥ Y | Z; (4) jika tidak, laporkan irisan z dan sel penyimpang terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk Z=0: p_{00|0}=0,12; p_{01|0}=0,28; p_{10|0}=0,18; p_{11|0}=0,42 → det_0 = 0,12(0,42) − 0,28(0,18) = 0,0504 − 0,0504 = 0. Untuk Z=1: p_{00|1}=0,30; p_{01|1}=0,10; p_{10|1}=0,20; p_{11|1}=0,40 → det_1 = 0,12 − 0,02 = 0,10 ≠ 0. Maka X dan Y tidak independen bersyarat terhadap Z karena gagal di lapisan Z=1. Latihan: modifikasi satu sel irisan Z=1 agar det_1=0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk peubah diskrit dimensi kecil; model log-linear inferensial adalah cakupan Statistika lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2 &amp; 7). Melengkapi pemahaman Bab 4B–D dan menyiapkan pemodelan hierarki Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengecek det = 0 hanya pada tabel marjinal gabungan dan menganggap semua irisan juga bernilai nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Bayes pada Variabel Acak Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeser teorema Bayes dari bentuk kejadian tunggal menjadi pembaruan penuh sebaran PMF prior p_X(x) menjadi PMF posterior p_{X|Y}(x|y) setelah pengamatan peubah diskrit Y.</p>
  <details>
  <summary><h3>A. Pembaruan prior ke posterior p_{X|Y}(x|y)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk lengkap aturan Bayes untuk peubah acak diskrit dan memaknai ketiga komponen utamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh PMF posterior p_{X|Y}(·|y) dari prior p_X(x) dan likelihood p_{Y|X}(y|x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus p_{X|Y}(x|y) = p_{Y|X}(y|x)p_X(x) / Σ_{x'} p_{Y|X}(y|x')p_X(x')</li>
    <li>Peran prior p_X(x), likelihood p_{Y|X}(y|x), dan bukti marjinal p_Y(y)</li>
    <li>Syarat keterdefinisian p_Y(y) > 0</li>
    <li>Kaitan dengan kesebandingan p_{X|Y}(x|y) ∝ p_{Y|X}(y|x)p_X(x) (Blitzstein & Hwang, 2019, Bab 2)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi prior p_X(x) adalah keyakinan awal sebelum mengamati Y; likelihood L(x; y) = p_{Y|X}(y|x) adalah fungsi terhadap x saat y tetap; posterior p_{X|Y}(x|y) adalah sebaran terbarui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung bobot tak ternormalisasi w(x) = p_{Y|X}(y|x)p_X(x) untuk tiap x ∈ S_X; (2) jumlahkan Z = Σ_x w(x) (= p_Y(y)); (3) bagi p_{X|Y}(x|y) = w(x) / Z; (4) verifikasi Σ_x p_{X|Y}(x|y) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tingkat permintaan tersembunyi X ∈ {rendah, sedang, tinggi} berprior (0,30; 0,50; 0,20). Sinyal survei Y='baik' memiliki likelihood (0,10; 0,50; 0,90). Bobot w = (0,03; 0,25; 0,18), total Z = 0,46. Posterior p_{X|Y}(·|'baik') = (3/46; 25/46; 18/46) ≈ (0,065; 0,543; 0,391). Latihan: hitung posterior bila Y='buruk' dengan likelihood komplemen.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi Bayesian kontinu (Beta-Binomial, Normal-Normal) masuk cakupan cabang Statistika, bukan buku diskrit ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan Bab 2A dan Bab 2C serta langsung dipakai pada Bab 18C (nilai informasi sampel).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap likelihood Σ_x p_{Y|X}(y|x) wajib berjumlah 1 terhadap x, padahal yang wajib 1 adalah penjumlahan terhadap y.</p>
  </details>
  <details>
  <summary><h3>B. Bentuk odds dan faktor Bayes diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perbandingan dua hipotesis x₁ dan x₂ tanpa perlu menghitung konstanta normalisasi p_Y(y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung odds posterior dari hasil kali odds prior dan faktor Bayes untuk sebarang pasangan nilai x₁, x₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Odds prior O(x₁, x₂) = p_X(x₁) / p_X(x₂)</li>
    <li>Faktor Bayes / rasio likelihood BF(x₁, x₂; y) = p_{Y|X}(y|x₁) / p_{Y|X}(y|x₂)</li>
    <li>Persamaan odds posterior O(x₁, x₂ | y) = O(x₁, x₂) × BF(x₁, x₂; y)</li>
    <li>Konversi kembali dari odds ke peluang bila X biner: p = O / (1 + O)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Odds posterior membandingkan kepantasan relatif dua keadaan x₁ dan x₂ setelah mengamati Y = y, asalkan p_X(x₂) > 0 dan p_{Y|X}(y|x₂) > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung rasio prior p_X(x₁)/p_X(x₂); (2) kalikan dengan rasio likelihood p_{Y|X}(y|x₁)/p_{Y|X}(y|x₂); (3) untuk X biner, ubah ke peluang posterior p_{X|Y}(x₁|y) = O / (1 + O).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 5A, odds prior tinggi terhadap rendah = 0,20/0,30 = 2/3. Faktor Bayes untuk Y='baik' = 0,90/0,10 = 9. Maka odds posterior tinggi:rendah = (2/3)×9 = 6:1 (sesuai dengan 18/46 ÷ 3/46 = 6). Latihan: uji bila prior diubah menjadi seragam 1/3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian hipotesis klasik nilai-p atau taraf signifikansi α (cabang Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 1 &amp; 8). Memberi intuisi cepat tentang kekuatan sinyal pada Bab 5C dan Bab 18D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan faktor Bayes ke odds prior alih-alih mengalikannya.</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan berurutan dengan dua pengamatan independen bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan konsistensi (koherensi) teorema Bayes ketika pengamatan Y₁ dan Y₂ datang bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa pembaruan bertahap (Y₁ lalu Y₂) memberi posterior identik dengan pembaruan sekaligus (Y₁, Y₂).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat independensi bersyarat Y₁ ⊥ Y₂ | X</li>
    <li>Bukti p_{X|Y₁,Y₂}(x|y₁,y₂) ∝ p_{Y₂|X}(y₂|x) × p_{X|Y₁}(x|y₁)</li>
    <li>Sifat komutatif urutan pengamatan (urutan Y₁ lalu Y₂ = Y₂ lalu Y₁)</li>
    <li>Bahaya mengalikan likelihood ketika Y₁ dan Y₂ saling bergantung given X</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posterior tahap 1 p_{X|Y₁}(x|y₁) berfungsi sebagai prior baru untuk tahap 2 bila Y₁ ⊥ Y₂ | X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) perbarui prior p_X dengan Y₁ menghasilkan p₁(x) = p_{X|Y₁}(x|y₁); (2) gunakan p₁(x) sebagai prior terhadap likelihood p_{Y₂|X}(y₂|x); (3) normalisasi; (4) bandingkan hasilnya dengan pembaruan serentak memakai p_{Y₁|X}(y₁|x)p_{Y₂|X}(y₂|x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 5A, bila sinyal kedua Y₂='baik' bersifat independen bersyarat dengan likelihood sama (0,10; 0,50; 0,90), bobot baru dari posterior (3/46; 25/46; 18/46) adalah (0,30; 12,50; 16,20)/46. Total pembilang = 29,00; posterior menjadi (0,3/29; 12,5/29; 16,2/29) ≈ (0,010; 0,431; 0,559). Latihan: buktikan hasil identik jika Y₁ dan Y₂ dimasukkan sekaligus.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembaruan berurutan dengan banyak pengamatan tak terbatas dan konvergensi posterior masuk cakupan Statistika Bayes.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 1 &amp; 8). Memakai langsung konsep independensi bersyarat Bab 4B dan menjadi pola analisis informasi bertahap Bab 18C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan dua likelihood identik padahal pengamatan kedua hanya duplikat pengamatan pertama (tidak independen bersyarat).</p>
  </details>
  <details>
  <summary><h3>D. Kekeliruan laju dasar (base-rate fallacy) kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa kejadian langka tetap menghasilkan posterior kecil meski sinyal uji memiliki akurasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kesenjangan antara p_{Y|X}(1|1) dan p_{X|Y}(1|1) serta mengidentifikasi ambang prior yang membalik keputusan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan sensitivitas p_{Y|X}(1|1), spesifisitas p_{Y|X}(0|0), dan nilai prediksi positif p_{X|Y}(1|1)</li>
    <li>Penurunan ambang prior minimum p_X(1) agar p_{X|Y}(1|1) ≥ 0,50</li>
    <li>Visualisasi frekuensi alami (dari 10.000 kasus) sebagai alat pemeriksaan silang</li>
    <li>Rujukan kasus klasik dalam Ross (2020, Bab 3) dan Bertsekas & Tsitsiklis (2008, Bab 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai prediksi positif PPV = p_{X|Y}(1|1) = (sens × prior) / [sens × prior + (1 − spes) × (1 − prior)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) petakan sensitivitas dan laju positif palsu (1 − spes); (2) hitung ekspektasi frekuensi positif benar dan palsu dalam populasi N=10.000; (3) bagi positif benar dengan total positif; (4) untuk ambang PPV=0,50, selesaikan prior = (1 − spes)/(sens + 1 − spes).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kerusakan langka X=1 terjadi pada 1% unit (prior=0,01). Sensor memiliki sensitivitas 0,95 dan spesifisitas 0,95 (positif palsu 0,05). Dari 10.000 unit: 100 rusak → 95 terdeteksi; 9.900 baik → 495 alarm palsu. Maka p_{X|Y}(1|1) = 95 / (95 + 495) = 95/590 ≈ 0,161 (16,1%), jauh di bawah 95%. Latihan: hitung prior minimum agar PPV ≥ 0,50 (jawaban eksak: 5/100 = 0,05).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pedoman diagnosis klinis medis (bidang Kedokteran); contoh dibatasi pada konteks inspeksi mutu/sinyal umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa evaluasi peluang bersyarat terbalik di Bab 19A sangat berbahaya bagi pengambilan keputusan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan akurasi uji 95% dengan peluang bahwa kondisi X=1 benar-benar terjadi sebesar 95%.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas posterior terhadap perubahan prior</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa tahan kesimpulan posterior bila prior awal mengalami ketidakpastian atau sedikit bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung turunan atau rentang nilai posterior terhadap selang prior [p_min, p_max].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Monotonisitas p_{X|Y}(1|1) terhadap prior p = p_X(1) bila faktor Bayes > 1</li>
    <li>Evaluasi batas bawah dan atas posterior untuk interval prior</li>
    <li>Kasus ekstrem prior degeneratif p_X(x)=0 (sinyal apa pun tidak menghidupkannya)</li>
    <li>Pengukuran jarak perpindahan |p_{X|Y}(x|y) − p_X(x)|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi respons posterior f(p) = (a p) / (a p + b(1 − p)) dengan a = p_{Y|X}(y|1) dan b = p_{Y|X}(y|0), a > b > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa tanda turunan f'(p) = ab / (ap + b(1−p))² > 0; (2) karena monoton naik, cukup evaluasi ujung interval p_min dan p_max untuk mendapatkan rentang posterior; (3) identifikasi apakah ambang keputusan terlewati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal inspeksi memiliki a=0,90 dan b=0,10, sedangkan prior rusak p diyakini berada di [0,05; 0,20], maka f(0,05) = 0,045/0,140 ≈ 0,321 dan f(0,20) = 0,180/0,260 ≈ 0,692. Rentang posterior [0,321; 0,692] melintasi 0,50 (titik silang p = 0,10). Latihan: hitung ulang bila kualitas sinyal ditingkatkan menjadi a=0,95, b=0,05.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori robust Bayesian penuh dengan kelas prior tak hingga (topik statistika lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 1 &amp; 8). Menjadi persiapan analisis sensitivitas studi kasus Bab 20F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan bukti kuat selalu mengatasi prior 0; jika p_X(x) = 0 maka f(0) tetap 0 berapa pun besarnya a.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Harapan Bersyarat Diberi Suatu Kejadian</h2></summary>
<p><strong>Catatan:</strong> Sebelum memperlakukan harapan bersyarat sebagai variabel acak, bab ini memantapkan definisi dan aljabar E[Y | A] untuk sebuah kejadian A berpeluang positif serta teknik pemecahan masalah langkah pertama.</p>
  <details>
  <summary><h3>A. Definisi E[Y | A] dan syarat keterintegralan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan nilai harapan bersyarat terhadap kejadian A sebagai ekspektasi terhadap PMF bersyarat p_{Y|A}(y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung E[Y | A] secara langsung dan menyatakan syarat konvergensi mutlak bila dukungan Y tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus E[Y | A] = Σ_y y · P(Y = y | A) untuk P(A) > 0</li>
    <li>Bentuk alternatif melalui indikator: E[Y | A] = E[Y · I_A] / P(A)</li>
    <li>Syarat konvergensi mutlak Σ_y |y| · P(Y = y | A) < ∞ pada dukungan tak hingga</li>
    <li>Konsep LOTUS bersyarat: E[h(Y) | A] = Σ_y h(y) P(Y = y | A)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>I_A adalah peubah indikator kejadian A (bernilai 1 jika ω ∈ A, 0 selainnya). E[Y | A] adalah sebuah bilangan real tetap, bukan variabel acak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan P(A) > 0; (2) tentukan PMF bersyarat p_{Y|A}(y); (3) periksa konvergensi mutlak bila S_Y tak hingga; (4) hitung Σ_y y · p_{Y|A}(y) atau gunakan E[Y · I_A] / P(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah dadu adil Y ∈ {1,2,3,4,5,6} dilempar. Diberikan kejadian A = {Y ≥ 4}, maka P(A) = 3/6 = 0,50 dan p_{Y|A}(y) = 1/3 untuk y ∈ {4,5,6}. Jadi E[Y | A] = (4+5+6)/3 = 5,00. Dengan indikator: E[Y·I_A] = (4+5+6)/6 = 2,50; dibagi 0,50 memberi 5,00. Latihan: hitung E[Y² | A] dan E[Y | Y genap].</p>
  <h4>Batas Cakupan</h4>
  <p>Pengulangan definisi harapan tanpa kondisi E[Y] adalah cakupan Buku 07; fokus di sini adalah pembatasan kejadian A.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9). Menjadi batu loncatan ke Bab 7A (mengganti A menjadi {X = x}).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi E[Y · I_A] dengan P(Y) atau lupa membagi dengan P(A).</p>
  </details>
  <details>
  <summary><h3>B. Linieritas dan monotonisitas E[· | A]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat-sifat operasional harapan biasa yang diwariskan langsung oleh ukuran peluang bersyarat P(· | A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan linieritas pada kombinasi linier peubah acak di dalam kejadian A tetap tanpa mengulang penjumlahan PMF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[aY + bZ + c | A] = a E[Y | A] + b E[Z | A] + c (untuk kejadian A tetap)</li>
    <li>Tidak perlu asumsi independensi antara Y dan Z untuk linieritas bersyarat</li>
    <li>Monotonisitas: jika Y ≤ Z pada A, maka E[Y | A] ≤ E[Z | A]</li>
    <li>Catatan penting: tidak boleh mencampur dua kejadian A₁ ≠ A₂ dalam satu linieritas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta a, b, c ∈ ℝ; Y dan Z peubah acak diskrit dengan E[|Y| | A] < ∞ dan E[|Z| | A] < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti singkat: karena P(· | A) adalah ukuran peluang sah (Bab 1B), seluruh sifat integral/penjumlahan terhadap P(· | A) berlaku. Prosedur: selalu periksa bahwa semua suku memakai kejadian kondisi A yang persis sama sebelum menggabungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua dadu adil Y dan Z dilempar; A = {Y + Z = 7}. Secara simetri E[Y | A] = E[Z | A] = 3,50. Melalui linieritas: E[2Y − Z + 4 | A] = 2(3,50) − 3,50 + 4 = 7,50. Latihan: tunjukkan mengapa E[Y + Z | Y + Z = 7] = 7 dan gunakan simetri untuk membuktikan E[Y | Y + Z = 7] = 3,50 tanpa menghitung 6 pasangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Perkalian E[YZ | A] umumnya tidak sama dengan E[Y | A]E[Z | A] kecuali Y dan Z independen bersyarat terhadap A.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9). Dipakai secara langsung dalam penurunan hukum harapan total (Bab 6C) dan aljabar Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap E[Y | A₁] + E[Y | A₂] = E[Y | A₁ ∪ A₂], yang salah besar karena bobot kejadian berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Hukum ekspektasi total untuk partisi kejadian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus rata-rata berbobot E[Y] dari nilai harapan bersyarat pada setiap kepingan partisi {B₁, …, Bₙ}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih partisi kejadian yang menyederhanakan persoalan dan menghitung E[Y] secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus E[Y] = Σᵢ E[Y | Bᵢ] P(Bᵢ) untuk partisi {Bᵢ}</li>
    <li>Bukti lewat hukum peluang total P(Y = y) = Σᵢ P(Y = y | Bᵢ)P(Bᵢ) dan pertukaran urutan penjumlahan</li>
    <li>Syarat pertukaran jumlah (teorema Tonelli/Fubini diskrit): Σᵢ Σ_y |y| P(Y=y, Bᵢ) < ∞</li>
    <li>Interpretasi pusat massa gabungan dari subpopulasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi terhitung {Bᵢ} dari Ω dengan P(Bᵢ) > 0; rata-rata bersyarat μᵢ = E[Y | Bᵢ] dan bobot wᵢ = P(Bᵢ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan {Bᵢ} saling lepas dan melingkupi seluruh Ω; (2) hitung μᵢ = E[Y | Bᵢ] untuk tiap i; (3) jumlahkan Σᵢ μᵢ wᵢ; (4) periksa bahwa hasil berada di antara minᵢ μᵢ dan maxᵢ μᵢ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Layanan perbaikan dibagi 3 jenis: ringan (B₁, 60%, rata-rata 2 jam), sedang (B₂, 30%, rata-rata 5 jam), berat (B₃, 10%, rata-rata 12 jam). Maka E[Y] = 0,60(2) + 0,30(5) + 0,10(12) = 1,20 + 1,50 + 1,20 = 3,90 jam. Latihan: bila proporsi kasus berat naik menjadi 20% dan ringan turun menjadi 50%, hitung E[Y] baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Versi pengondisian terhadap variabel acak penuh E[E[Y|X]] dibahas khusus di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9). Menghubungkan Bab 1D (peluang total) dengan Bab 6D (first-step conditioning).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika polos (2 + 5 + 12)/3 = 6,33 alih-alih rata-rata berbobot 3,90.</p>
  </details>
  <details>
  <summary><h3>D. Teknik pengondisian langkah pertama (first-step conditioning)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan partisi hasil percobaan pertama untuk menyelesaikan persamaan rekursif nilai harapan tanpa menjumlahkan deret tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan linier untuk waktu tunggu/skor harapan pada percobaan berulang dan memverifikasi syarat kehinggaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi rekursi: pecah berdasarkan hasil langkah ke-1 {B₁, …, Bₖ}</li>
    <li>Syarat mutlak pembatalan variabel E[Y] di kedua ruas: pastikan E[Y] < ∞ terlebih dahulu</li>
    <li>Aplikasi klasik: jumlah lemparan koin hingga pola 'AA' atau 'AG' muncul</li>
    <li>Rujukan metode cerita dan rekursi (Blitzstein & Hwang, 2019, Bab 9; Ross, 2020, Bab 7)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah Y = waktu/langkah pertama mencapai target. Partisi dibuat atas status setelah langkah 1: berhenti (0 langkah tambahan) atau lanjut (mengulang keadaan awal/antara).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) definisikan status-status unik dan variabel harapan μ_s = E[Y | mulai dari status s]; (2) tulis μ_s = 1 + Σ_t p_{s→t} μ_t (dengan μ_target = 0); (3) selesaikan sistem persamaan linier; (4) pastikan ada probabilitas positif mencapai target sehingga μ_s < ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melempar koin adil hingga muncul dua Angka berturut-turut ('AA'). Definisikan μ₀ (awal) dan μ₁ (baru dapat 1 'A'). Langkah pertama: dari awal, jika G (0,5) tetap di awal → 1+μ₀; jika A (0,5) masuk μ₁ → 1+μ₁. Maka μ₀ = 1 + 0,5μ₀ + 0,5μ₁. Dari μ₁: jika A (0,5) selesai → 1; jika G (0,5) kembali ke awal → 1+μ₀, jadi μ₁ = 1 + 0,5μ₀. Substitusi memberi μ₀ = 1 + 0,5μ₀ + 0,5(1 + 0,5μ₀) ⇒ 0,25μ₀ = 1,5 ⇒ μ₀ = 6 lemparan. Latihan: hitung harapan lemparan hingga muncul pola 'AG' (hasil: 4 lemparan).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori umum waktu serap rantai Markov bermuatan matriks fundamental (cakupan Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan mengondisikan secara kreatif sebelum memasuki Bab 9C dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan suku μ dari kanan ke kiri secara aljabar ketika sebenarnya E[Y] = ∞ (menghasilkan nilai negatif atau palsu).</p>
  </details>
  <details>
  <summary><h3>E. Partisi terhitung tak hingga dan syarat Fubini diskrit</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sah atau tidaknya pertukaran tanda jumlah pada ruang sampel diskrit tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek syarat konvergensi mutlak sebelum menukar urutan penjumlahan dalam E[Y] = Σ_{i=1}^∞ E[Y|B_i]P(B_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi mutlak E[|Y|] = Σ_{i=1}^∞ E[|Y| | B_i]P(B_i) < ∞</li>
    <li>Kasus peubah non-negatif Y ≥ 0: selalu sah menukar urutan penjumlahan (boleh bernilai +∞)</li>
    <li>Contoh paradoks bila deret tidak konvergen mutlak (tanda bergantian)</li>
    <li>Batas penerapan rumus untuk eksperimen waktu tunggu tak terbatas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret ganda Σᵢ Σ_y y P(Y=y, Bᵢ). Teorema Tonelli menjamin pertukaran untuk Y ≥ 0; teorema Fubini diskrit menjaminnya bila Σᵢ Σ_y |y| P(Y=y, Bᵢ) < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa apakah Y ≥ 0; jika ya, pertukaran selalu sah; (2) jika Y dapat bernilai negatif dan tak terbatas, hitung dulu Σ_{i=1}^∞ E[|Y| | B_i]P(B_i); (3) hanya bila jumlah itu berhingga, terapkan rumus ekspektasi total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan P(B_n) = 2⁻ⁿ untuk n ≥ 1. Pada B_n, Y = (−1)ⁿ 2ⁿ. Suku E[Y|B_n]P(B_n) = (−1)ⁿ sehingga deret Σ (−1)ⁿ divergen karena E[|Y|] = Σ 1 = ∞. Sebaliknya, jika Y = 2ⁿ/n² pada B_n, maka E[|Y|] = Σ 1/n² = π²/6 < ∞ sehingga pertukaran jumlah sah sepenuhnya. Latihan: uji keterintegralan bila Y = n pada B_n dengan P(B_n) = 2⁻ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum integral Lebesgue dan teorema konvergensi terdominasi diserahkan ke teori peluang tingkat lanjut (Durrett, 2019, Bab 1).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan kehati-hatian formal bagi Bab 9E (syarat tower property).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan dua deret tak hingga bernilai positif-negatif tanpa menguji konvergensi mutlak terlebih dahulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Harapan Bersyarat sebagai Fungsi dan Variabel Acak</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pergeseran konseptual terpenting dalam buku: membedakan E[Y | X = x] (sebuah bilangan) dari E[Y | X] (sebuah variabel acak yang nilainya bergantung pada X).</p>
  <details>
  <summary><h3>A. Fungsi deterministik g(x) = E[Y | X = x]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi nilai rata-rata bersyarat pada setiap nilai dukungan x ∈ S_X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menabulasikan fungsi g(x) = E[Y | X = x] dari PMF bersyarat maupun rumus parametrik diskrit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi g(x) = Σ_y y · p_{Y|X}(y | x) untuk setiap x ∈ S_X</li>
    <li>Penggunaan g sebagai fungsi deterministik ℝ → ℝ</li>
    <li>Pembacaan kurva regresi populasi diskrit (plot titik (x, g(x)))</li>
    <li>Syarat E[|Y| | X = x] < ∞ di tiap titik dukungan x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>g : S_X → ℝ disebut fungsi regresi populasi dari Y terhadap X. Nilai g(x) adalah bilangan tunggal untuk tiap x tetap (Blitzstein & Hwang, 2019, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan p_X(x) > 0; (2) ambil baris PMF bersyarat p_{Y|X}(· | x); (3) hitung hasil kali titik g(x) = Σ_y y · p_{Y|X}(y | x); (4) susun pasangan terurut (x, g(x)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan tabel Bab 2B: untuk X=0, p_{Y|X}(·|0) = (0,15; 0,35; 0,50) atas Y ∈ {1,2,3}, sehingga g(0) = 1(0,15) + 2(0,35) + 3(0,50) = 2,35. Untuk X=1, p_{Y|X}(·|1) = (0,30; 0,40; 0,30), sehingga g(1) = 1(0,30) + 2(0,40) + 3(0,30) = 2,00. Latihan: bila Y ∈ {0,1,2} dengan g(x) = 0,5x + 0,2, hitung g(0), g(1), g(2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan garis regresi kuadrat terkecil dari data sampel (cakupan cabang Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi Bab 7B untuk membentuk variabel acak E[Y | X].</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan g(x) masih mengandung huruf y setelah penjumlahan selesai.</p>
  </details>
  <details>
  <summary><h3>B. Promosi menjadi variabel acak E[Y | X] = g(X)</h3></summary>
  <p><strong>Catatan:</strong> Mengganti input deterministik x dengan variabel acak X sehingga E[Y | X] mewarisi keacakan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan secara tegas status tipe matematis E[Y | X = x] (angka) dan E[Y | X] (peubah acak).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi E[Y | X] := g(X) di mana g(x) = E[Y | X = x]</li>
    <li>Alasan E[Y | X] tidak lagi acak terhadap Y, melainkan hanya fungsi dari X</li>
    <li>Evaluasi realisasi: saat X(ω) = x, nilai peubah acak E[Y | X](ω) = g(x)</li>
    <li>Penggunaan pernyataan 'terdefinisi hampir pasti' (untuk semua x ∈ S_X)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah acak W := E[Y | X] = g(X) memetakan Ω → ℝ melalui komposisi ω ↦ X(ω) ↦ g(X(ω)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pembentukan: (1) turunkan fungsi g(x) terlebih dahulu; (2) bila berupa rumus tertutup (misal g(x) = 2x + 1), ganti x dengan X untuk menulis E[Y | X] = 2X + 1; (3) bila berupa tabel, petakan setiap x ∈ S_X ke g(x) dengan peluang p_X(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh Bab 7A dengan p_X(0)=0,40 dan p_X(1)=0,60, variabel acak W = E[Y | X] mengambil nilai 2,35 dengan peluang 0,40 dan nilai 2,00 dengan peluang 0,60. Tidak mungkin W mengambil nilai 2,14 (rata-rata marjinal Y). Latihan: jika Y adalah jumlah mata dadu kedua ditambah X, tuliskan bentuk tertutup E[Y | X].</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi definisi Radon-Nikodym E[Y | ℱ] untuk σ-aljabar umum berada di luar buku ini (Durrett, 2019, Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep inti bagi seluruh Bab 8 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis E[Y | X] = 2,14 (bilangan rata-rata marjinal) dan menganggapnya bukan variabel acak.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi dan momen dari peubah acak E[Y | X]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung PMF, rata-rata, dan varians dari peubah acak W = E[Y | X] terutama saat g tidak satu-satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan PMF dari W = E[Y | X] dengan menggabungkan peluang nilai x yang menghasilkan g(x) sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PMF transformasi: P(W = w) = Σ_{x: g(x)=w} p_X(x)</li>
    <li>Penggabungan atom bila dua nilai berbeda x₁ ≠ x₂ memberi g(x₁) = g(x₂)</li>
    <li>Ekspektasi E[W] = Σ_x g(x)p_X(x) via LOTUS</li>
    <li>Varians Var(W) = Σ_x (g(x) − E[W])² p_X(x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>W = E[Y | X] memiliki dukungan S_W = {g(x) : x ∈ S_X}. Momen kedua dihitung dengan E[W²] = Σ_x g(x)² p_X(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) daftar nilai g(x) beserta p_X(x); (2) kelompokkan x yang memiliki nilai g(x) sama dan jumlahkan peluangnya; (3) hitung E[W] dan Var(W) seperti peubah diskrit biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misal X ∈ {−1, 0, 1} dengan p_X = (0,25; 0,50; 0,25) dan g(x) = x². Maka W = X² bernilai 0 dengan peluang 0,50 dan bernilai 1 dengan peluang 0,25 + 0,25 = 0,50. Diperoleh E[W] = 0,50 dan Var(W) = 0,25. Latihan: hitung E[W] dan Var(W) untuk contoh Bab 7B (hasil: E[W]=2,14; Var(W)=0,0294).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori distribusi asimtotik dari estimator nonparametrik E[Y|X].</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.2). Menyiapkan komponen antar-kelompok Var(E[Y|X]) bagi Hukum Varian Total di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung Var(W) dengan merata-ratakan g(x) secara tidak berbobot tanpa mengalikan p_X(x).</p>
  </details>
  <details>
  <summary><h3>D. Disiplin notasi dan peran peubah bebas versus terikat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kerancuan baca yang paling sering muncul dalam manipulasi ekspresi bersyarat bertingkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mana peubah yang dirata-ratakan dan mana yang dipertahankan tetap dalam simbol E[f(X,Y) | X].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah kondisi (kanan garis tegak) diperlakukan seperti konstanta di dalam ekspektasi</li>
    <li>Ekspektasi ganda E[Y | X] dengan indeks eksplisit E_Y[Y | X] bila rawan ambigu</li>
    <li>Kapan ekspresi menghasilkan fungsi x, fungsi X, atau bilangan real murni</li>
    <li>Bahaya menulis E[E[Y | X] | Y] tanpa memisahkan peubah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi notasi: huruf besar X, Y menyatakan peubah acak; huruf kecil x, y menyatakan konstanta realisasi. E[h(X,Y) | X = x] = E[h(x,Y) | X = x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan uji cepat: cek apakah peubah masih berada di sisi kanan garis tegak setelah ekspektasi dihitung. E[Y|X] masih 'tergantung X' (peubah acak); E[E[Y|X]] sudah tidak punya sisi kanan (bilangan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan ekspresi E[X · Y | X = 3] = 3 · E[Y | X = 3] (angka). Sementara E[X · Y | X] = X · E[Y | X] (peubah acak). Ekspresi E[X · Y] adalah bilangan tunggal. Latihan: klasifikasikan tipe objek (angka, fungsi x, atau peubah acak) untuk lima ekspresi bersyarat campuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks notasi integral Lebesgue ∫_A E[Y|ℱ] dP.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.2). Menjamin kelancaran pembaca saat mengerjakan pembuktian Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis E[E[Y | X]] sebagai masih bergantung pada X atau memperlakukan Y seolah diketahui di dalam E[Y | X].</p>
  </details>
  <details>
  <summary><h3>E. Harapan bersyarat terhadap vektor diskrit (X₁, X₂)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas fungsi harapan bersyarat ke pengondisian multi-peubah E[Y | X₁, X₂].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membentuk g(x₁, x₂) = E[Y | X₁ = x₁, X₂ = x₂] dan mempromosikannya menjadi peubah acak g(X₁, X₂).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi g(x₁, x₂) = Σ_y y · p_{Y|X₁,X₂}(y | x₁, x₂)</li>
    <li>Pengondisian terhadap pasangan (X₁, X₂) sebagai pemecahan ruang sampel yang lebih halus</li>
    <li>Perbandingan kehalusan partisi {(X₁, X₂) = (x₁, x₂)} versus {X₁ = x₁}</li>
    <li>Hubungan pemulihan: merata-ratakan E[Y | X₁, X₂] terhadap X₂ given X₁ menghasilkan E[Y | X₁]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor acak diskrit X = (X₁, X₂) dengan dukungan S_{X₁,X₂} = {(x₁,x₂) : p_{X₁,X₂}(x₁,x₂) > 0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan p_{X₁,X₂}(x₁, x₂) > 0; (2) hitung ekspektasi bersyarat Y terhadap baris PMF p_{Y|X₁,X₂}; (3) susun tabel dua arah atau rumus tertutup g(X₁, X₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan skor penjualan Y memiliki E[Y | cuaca=cerah, akhir_pekan=1] = 80, (cerah,0)=50, (hujan,1)=45, (hujan,0)=25. Bila peluang keempat kombinasi masing-masing 0,25, maka E[Y | X₁, X₂] mengambil 4 nilai dengan bobot 0,25. Jika hanya cuaca yang diketahui, E[Y | cuaca=cerah] = 0,5(80)+0,5(50) = 65. Latihan: hitung E[Y | hujan] dan E[Y] total.</p>
  <h4>Batas Cakupan</h4>
  <p>Dimensi vektor tinggi (k > 3) dan masalah kutukan dimensi merupakan ranah statistika komputasional.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.2). Prasyarat langsung bagi hukum iterasi bertingkat di Bab 9B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap E[Y | X₁, X₂] selalu sama dengan rata-rata E[Y | X₁] dan E[Y | X₂].</p>
  </details>
  <details>
  <summary><h3>F. Interpretasi partisi informasi diskrit (jembatan ke σ-aljabar)</h3></summary>
  <p><strong>Catatan:</strong> Memberi pembaca intuisi modern mengapa pengondisian terhadap peubah X berarti mengetahui tepat satu sel partisi Ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan informasi X sebagai partisi halus/kasar dan menjelaskan sifat 'nilai konstan pada setiap sel partisi'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Partisi alami 𝒫_X = { {X = x} : x ∈ S_X }</li>
    <li>Pengurutan informasi: 𝒫_{X,Z} lebih halus (refinement) dari 𝒫_X</li>
    <li>Konsep terukur (measurable) diskrit: peubah W konstan di setiap sel partisi 𝒫_X ⇔ W = h(X)</li>
    <li>Transisi konseptual ke E[Y | ℱ] pada teks teori peluang lanjut (Durrett, 2019, Bab 4)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Partisi 𝒬 memperhalus 𝒫 (𝒬 ⪰ 𝒫) bila setiap sel dalam 𝒫 merupakan gabungan dari beberapa sel di 𝒬.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: (1) tuliskan sel-sel partisi dari peubah penjelas; (2) periksa apakah suatu peubah W hanya mengambil satu nilai tunggal di setiap sel; (3) jika ya, W 'diketahui' oleh informasi tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika dadu dilempar dan kita hanya diberitahu X = paritas (ganjil/genap), maka 𝒫_X = {{1,3,5}, {2,4,6}}. Peubah W = E[Y | X] hanya dapat bernilai konstan pada {1,3,5} (yaitu 3) dan konstan pada {2,4,6} (yaitu 4). Jika kemudian nilai penuh dadu diketahui, partisi menghalus menjadi 6 sel tunggal. Latihan: tentukan partisi untuk X = I_{Y≥5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperkenalkan konstruksi aksomatik σ-aljabar Borel, himpunan terukur Lebesgue, ataupun teorema Radon-Nikodym.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan landasan intuitif kuat bagi sifat menarik keluar faktor terukur (Bab 8B) dan proyeksi MMSE (Bab 15).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan informasi lebih halus dengan nilai E[Y | X] yang selalu lebih besar; yang berkurang adalah ketidakpastian/variansnya, bukan nilai harapannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Sifat Aljabar dan Monotonisitas Harapan Bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkodifikasi aturan manipulasi simbolik E[· | X] yang membuat perhitungan stokastik menjadi ringkas dan bebas kesalahan.</p>
  <details>
  <summary><h3>A. Linieritas harapan bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan mempraktikkan linieritas operator E[· | X] sebagai persamaan antar-variabel acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan E[aY + bZ | X] menjadi aE[Y|X] + bE[Z|X] dengan syarat keterintegralan yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[aY + bZ | X] = a E[Y | X] + b E[Z | X] hampir pasti</li>
    <li>Perluasan ke jumlah berhingga Σᵢ aᵢ Yᵢ tanpa syarat independensi</li>
    <li>Kasus khusus konstanta: E[c | X] = c</li>
    <li>Pencocokan bukti titik-demi-titik pada tiap x ∈ S_X</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta a, b, c ∈ ℝ; peubah diskrit Y, Z dengan E[|Y| | X = x] < ∞ dan E[|Z| | X = x] < ∞ untuk semua x ∈ S_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti: untuk tiap x tetap ∈ S_X, E[aY + bZ | X = x] = a E[Y | X = x] + b E[Z | X = x] (berdasarkan Bab 6B). Promosikan x → X untuk memperoleh kesamaan peubah acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika E[Y | X] = 2X + 1 dan E[Z | X] = X² − 3, maka E[3Y − 2Z + 5 | X] = 3(2X + 1) − 2(X² − 3) + 5 = −2X² + 6X + 14. Latihan: buktikan E[Y − E[Y | X] | X] = 0 menggunakan linieritas dan sifat Bab 8B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas pertukaran ekspektasi bersyarat dengan limit tak hingga (konvergensi monoton/terdominasi).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Menjadi aturan kerja harian bagi Bab 9 sampai Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan linieritas ketika peubah pengondisian berbeda antar-suku.</p>
  </details>
  <details>
  <summary><h3>B. Menarik keluar faktor terukur (pulling out what is known)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat ikonik E[h(X)Y | X] = h(X)E[Y | X] yang membedakan harapan bersyarat dari harapan biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali faktor yang hanya bergantung pada X dan mengeluarkannya dengan aman dari operator E[· | X].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus E[h(X)Y | X] = h(X) E[Y | X] hampir pasti</li>
    <li>Bukti lewat penjumlahan Σ_y h(x)y p_{Y|X}(y|x) = h(x) Σ_y y p_{Y|X}(y|x)</li>
    <li>Kasus khusus Y = 1: E[h(X) | X] = h(X)</li>
    <li>Perluasan ke faktor g(X, Z) ketika mengondisikan pada (X, Z)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sembarang h : ℝ → ℝ dengan syarat E[|h(X)Y| | X = x] < ∞ untuk tiap x ∈ S_X (Ross, 2020, Bab 7; Blitzstein & Hwang, 2019, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa setiap faktor dalam perkalian di dalam E[· | X]; (2) pisahkan faktor yang nilainya pasti diketahui bila X diketahui; (3) keluarkan faktor tersebut ke depan operator E[· | X] dan biarkan faktor sisanya tetap di dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan E[Y | X] = 4X + 2. Maka E[(X² + 1)Y | X] = (X² + 1)(4X + 2) = 4X³ + 2X² + 4X + 2. Sedangkan E[X(Y − 4X − 2) | X] = X(E[Y|X] − 4X − 2) = 0. Latihan: sederhanakan E[h(X) · E[Y | X] | X] menjadi satu bentuk ringkas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk faktor yang mengandung variabel bebas lain di luar kondisi (misal E[ZY | X] ≠ Z E[Y | X]).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5); Blitzstein &amp; Hwang (2019, Bab 9). Kunci pembuktian ortogonalitas galat proyeksi MMSE pada Bab 15D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik keluar h(X) dari ekspektasi tak bersyarat E[h(X)Y] seolah-olah sama dengan h(X)E[Y].</p>
  </details>
  <details>
  <summary><h3>C. Independensi dan reduksi ke harapan marjinal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi saat pengondisian pada X tidak memberi informasi tambahan terhadap rata-rata Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa X ⊥ Y menyiratkan E[Y | X] = E[Y], serta menunjukkan bahwa konversnya tidak berlaku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti X ⊥ Y ⇒ E[Y | X] = E[Y] lewat p_{Y|X}(y|x) = p_Y(y)</li>
    <li>Perluasan ke fungsi: X ⊥ Y ⇒ E[h(X,Y) | X = x] = E[h(x,Y)]</li>
    <li>Kontercontoh konvers: E[Y | X] = E[Y] namun X dan Y tidak independen (ketergantungan varians)</li>
    <li>Hubungan dengan kovariansi nol: E[Y | X] = E[Y] ⇒ Cov(X, Y) = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta μ_Y = E[Y] dapat dipandang sebagai variabel acak degenerat yang sama di seluruh ω ∈ Ω.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji kontercontoh: susun X ∈ {−1, 1} adil dan Y | X = x mengambil nilai ±(2 + x) masing-masing 0,50. Cek E[Y|X=x] = 0 untuk kedua x, tetapi Var(Y|X=−1)=1 ≠ Var(Y|X=1)=9 sehingga X dan Y jelas bergantung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika X ∈ {−1, 0, 1} adil dan Y = X², maka E[X | Y = 1] = 0,5(−1)+0,5(1) = 0 dan E[X | Y = 0] = 0, sehingga E[X | Y] = 0 = E[X] meski X dan Y bergantung deterministik. Latihan: gunakan aturan E[h(x,Y)] untuk menghitung E[(X+Y)² | X] bila X ⊥ Y.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas independensi karakterisasi fungsi karakteristik (ranah teori peluang lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Menjadi fondasi penyederhanaan pada Bab 12C dan Bab 14C (jumlah acak majemuk).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan X dan Y independen semata-mata karena E[Y | X] konstan.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaksamaan Jensen bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ketidaksamaan fungsi cembung dan cekung ke dunia bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan φ(E[Y | X]) ≤ E[φ(Y) | X] untuk fungsi cembung φ dan mengidentifikasi syarat kesamaannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan: jika φ cembung, maka φ(E[Y | X]) ≤ E[φ(Y) | X] hampir pasti</li>
    <li>Arah terbalik untuk fungsi cekung (misal log, akar kuadrat)</li>
    <li>Kasus khusus φ(y) = y²: (E[Y | X])² ≤ E[Y² | X] (jaminan Var(Y|X) ≥ 0)</li>
    <li>Kasus khusus φ(y) = |y|: |E[Y | X]| ≤ E[|Y| | X]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi φ : I → ℝ cembung (convex) bila φ(λu + (1−λ)v) ≤ λφ(u) + (1−λ)φ(v) untuk semua λ ∈ [0,1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti singkat: untuk tiap x ∈ S_X, gunakan garis singgung pendukung φ(y) ≥ φ(μ_x) + m_x(y − μ_x) di μ_x = E[Y|X=x], lalu terapkan E[· | X = x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika E[Y | X] = 4 dan E[Y² | X] = 20, Jensen menjamin E[Y² | X] ≥ 4² = 16 (terpenuhi, selisih 4 adalah Var(Y|X)). Untuk φ(y) = 1/y pada y > 0, E[1/Y | X] ≥ 1/E[Y | X]. Latihan: gunakan Jensen bersyarat pada φ(y) = e^{ty} untuk membuktikan E[e^{tY} | X] ≥ e^{tE[Y|X]}.</p>
  <h4>Batas Cakupan</h4>
  <p>Syarat φ hanya berlaku pada interval yang memuat seluruh dukungan S_{Y|X=x}.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Mendukung pembuktian batas non-negativitas varians bersyarat (Bab 10A) dan MGF bersyarat (Bab 13D).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah ketidaksamaan antara fungsi cembung (e^{y}, y²) dan cekung (ln y, √y).</p>
  </details>
  <details>
  <summary><h3>E. Monotonisitas dan ketidaksamaan Markov bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Mengikat peluang ekor bersyarat menggunakan nilai harapan bersyarat tanpa mengetahui bentuk penuh PMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan batas Markov bersyarat P(Y ≥ a | X) ≤ E[Y | X] / a.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Monotonisitas: Y ≤ Z pada Ω ⇒ E[Y | X] ≤ E[Z | X] hampir pasti</li>
    <li>Bukti Markov bersyarat untuk Y ≥ 0 dan a > 0: a·I_{Y≥a} ≤ Y ⇒ P(Y ≥ a | X) ≤ E[Y | X] / a</li>
    <li>Perluasan ke Chebyshev bersyarat menggunakan (Y − E[Y|X])²</li>
    <li>Penerapan saat hanya E[Y|X] yang tersedia dari model ringkas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta ambang a > 0 dan peubah non-negatif Y ≥ 0 dengan E[Y | X = x] < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan Y ≥ 0 dan a > 0; (2) hitung μ(X) = E[Y | X]; (3) terapkan batas P(Y ≥ a | X) ≤ μ(X) / a; (4) bila hasilnya > 1, pangkas menjadi 1 karena peluang tidak melampaui 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Waktu antre Y ≥ 0 (menit) saat jam sibuk X=1 memiliki E[Y | X=1] = 12 menit. Maka P(Y ≥ 36 | X=1) ≤ 12/36 = 1/3 ≈ 0,333. Jika a=10, batas Markov 12/10 = 1,20 dipangkas menjadi batas trivial 1,00. Latihan: gunakan Markov bersyarat pada peubah non-negatif (Y − μ(X))² untuk menurunkan batas Chebyshev bersyarat.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketidaksamaan ekor tajam lainnya (Chernoff, Hoeffding) merupakan cakupan Buku 17–22.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Melengkapi himpunan sifat dasar E[· | X] sebelum melangkah ke Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan Markov bersyarat pada peubah Y yang dapat bernilai negatif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Hukum Harapan Total (Tower Property / Adam's Law)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dan mengeksploitasi identitas sentral E[E[Y | X]] = E[Y], baik dalam bentuk dasar maupun bentuk bertingkat tiga peubah, untuk menyederhanakan perhitungan yang rumit.</p>
  <details>
  <summary><h3>A. Pembuktian formal E[E[Y | X]] = E[Y]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan tower property (Adam's Law) secara langsung dari definisi PMF bersyarat dan pertukaran urutan penjumlahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hukum harapan total langkah demi langkah dengan menjustifikasi setiap perpindahan tanda jumlah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pembuktian melalui Σ_x (Σ_y y p_{Y|X}(y|x)) p_X(x)</li>
    <li>Penggabungan p_{Y|X}(y|x) p_X(x) = p_{X,Y}(x,y) dan marjinalisasi Σ_x p_{X,Y}(x,y) = p_Y(y)</li>
    <li>Syarat mutlak E[|Y|] < ∞ untuk pertukaran tanda jumlah tak hingga</li>
    <li>Rujukan penamaan Adam's Law (Blitzstein & Hwang, 2019, Bab 9)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: E[Y] = E[ E[Y | X] ] = Σ_{x ∈ S_X} E[Y | X = x] p_X(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi: (1) identifikasi peubah pengganggu/tahap awal X yang jika diketahui membuat rata-rata Y mudah dihitung; (2) tentukan fungsi g(X) = E[Y | X]; (3) hitung ekspektasi g(X) terhadap sebaran marjinal p_X(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 7B–C: E[Y | X=0] = 2,35 (peluang 0,40) dan E[Y | X=1] = 2,00 (peluang 0,60). Adam's Law memberi E[Y] = 0,40(2,35) + 0,60(2,00) = 0,94 + 1,20 = 2,14. Verifikasi marjinal p_Y = (0,24; 0,38; 0,38) juga memberi 1(0,24)+2(0,38)+3(0,38) = 2,14. Latihan: buktikan ulang menggunakan contoh dua tahap Bab 2C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian versi integral Lebesgue (E[E[Y|ℱ]] = E[Y]) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6C dan menjadi kunci pembuktian Bab 11 (Eve's Law) serta Bab 14C (Wald).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil E[Y | X = x] untuk satu nilai x saja lalu mengklaim nilainya sama dengan E[Y].</p>
  </details>
  <details>
  <summary><h3>B. Versi bersyarat bertingkat E[E[Y | X, Z] | X] = E[Y | X]</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan aturan 'menara': ketika dua ekspektasi bersyarat bersarang, informasi yang lebih kasar yang bertahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan ekspresi bertingkat E[E[Y | X, Z] | X] maupun E[E[Y | X] | X, Z].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat menara: E[ E[Y | X, Z] | X ] = E[Y | X]</li>
    <li>Sifat penyerapan sebaliknya: E[ E[Y | X] | X, Z ] = E[Y | X] (karena E[Y|X] sudah fungsi dari (X,Z))</li>
    <li>Bukti lewat hukum peluang total bersyarat p_{Y|X}(y|x) = Σ_z p_{Y|X,Z}(y|x,z) p_{Z|X}(z|x)</li>
    <li>Intuisi: partisi yang lebih kecil/kasar 'menang' di luar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah diskrit (X, Y, Z) dengan X informasi kasar dan (X, Z) informasi halus (Bab 7F).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bandingkan isi sebelah kanan garis tegak bagian dalam dan luar; (2) bila satu merupakan himpunan bagian dari yang lain, pertahankan yang lebih kecil (lebih kasar); (3) hitung ekspektasi sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam contoh Bab 7E (X=cuaca, Z=akhir_pekan): untuk X=cerah, E[Y|cerah,1]=80 dan E[Y|cerah,0]=50 dengan p_{Z|X}(1|cerah)=p_{Z|X}(0|cerah)=0,50. Maka E[E[Y|X,Z] | X=cerah] = 0,50(80)+0,50(50) = 65 = E[Y|X=cerah]. Latihan: tunjukkan mengapa E[E[Y | X, Z] | Z] umumnya TIDAK sama dengan E[Y | X].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat menara untuk filtrasi martingale waktu diskrit penuh (cakupan Buku 26–27).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.3). Prasyarat untuk analisis keputusan bertahap dan nilai informasi Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan yang 'lebih halus' (X,Z) selalu bertahan saat berada di dalam maupun di luar operator.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung ekspektasi sulit tanpa PMF marjinal eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kekuatan praktis pengondisian untuk menghindari aljabar kombinatorika atau deret ganda yang berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih peubah pengondisian X yang paling strategis agar E[Y | X] berbentuk sederhana.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria pemilihan X: X mudah diketahui sebarannya dan membuat Y | X sederhana</li>
    <li>Aplikasi: rata-rata jumlah jenis kupon/kategori, rata-rata lemparan berturut-turut, dan eksperimen dengan parameter acak</li>
    <li>Strategi dua tingkat E[Y] = E[g(X)]</li>
    <li>Pencocokan hasil dengan metode indikator bila memungkinkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan peubah bantu (auxiliary conditioning variable) X yang didefinisikan langsung di ruang sampel Ω yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) coba 2 kandidat peubah pengondisian X; (2) pilih X yang membuat distribusi Y|X standar atau berumus pendek; (3) hitung E[Y|X]; (4) terapkan E[E[Y|X]].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seorang kurir menerima X ∈ {1, 2, 3, 4} paket sama-rata (peluang 0,25). Tiap paket berpeluang 0,20 harus dikirim ulang (independen). Banyaknya kiriman ulang Y memenuhi E[Y | X] = 0,20 X. Tanpa menyusun PMF marjinal Y, Adam's Law memberi E[Y] = 0,20 E[X] = 0,20(2,50) = 0,50 paket. Latihan: perluas bila peluang kirim ulang bergantung pada X, yakni p(x) = 0,10x.</p>
  <h4>Batas Cakupan</h4>
  <p>Keluarga model campuran parametrik (seperti Poisson-Gamma) dibahas di Buku 10–13.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.3). Mengantar langsung ke Bab 14 (jumlah acak majemuk N dan X_i).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari PMF marjinal Y secara paksa padahal cukup menghitung E[Y|X] sebagai fungsi linier X.</p>
  </details>
  <details>
  <summary><h3>D. Perluasan untuk ekspektasi produk dan fungsi h(X, Y)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan sifat pulling out (Bab 8B) dengan Adam's Law (Bab 9A) untuk menghitung E[h(X)Y] dan E[XY].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung E[XY] dengan mengondisikan terlebih dahulu pada X: E[XY] = E[X · E[Y | X]].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan E[h(X)Y] = E[h(X) E[Y | X]]</li>
    <li>Kasus khusus E[XY] = E[X E[Y | X]] untuk kovariansi</li>
    <li>Perluasan umum E[g(X, Y)] = E[E[g(X, Y) | X]]</li>
    <li>Penerapan pada momen campuran tingkat tinggi E[X^r Y^s]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas proyeksi tak bersyarat: E[h(X)Y] = Σ_x h(x) E[Y | X = x] p_X(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) sisipkan operator bersyarat di dalam E[·]: E[E[h(X)Y | X]]; (2) tarik keluar h(X) via Bab 8B; (3) hitung nilai harapan luar terhadap sebaran marjinal X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel Bab 2B (p_X(0)=0,40, p_X(1)=0,60; E[Y|0]=2,35, E[Y|1]=2,00): E[XY] = 0·2,35·0,40 + 1·2,00·0,60 = 1,20. Karena E[X]=0,60 dan E[Y]=2,14, maka Cov(X,Y) = 1,20 − 0,60(2,14) = −0,084. Latihan: hitung E[X²Y] dengan cara serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat penuh kovariansi dan korelasi antar-peubah disajikan pada Buku 08 dan diperdalam pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.3). Menjadi langkah pembuktian langsung ortogonalitas MMSE (Bab 15D) dan hukum kovariansi total (Bab 12C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti E[X · E[Y|X]] dengan E[X] · E[Y] ketika X dan Y tidak independen.</p>
  </details>
  <details>
  <summary><h3>E. Syarat keterintegralan mutlak E[|Y|] < ∞ dan kasus tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas sah berlakunya tower property agar pembaca tidak terjebak pada manipulasi besaran tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah Adam's Law boleh dipakai pada suatu variabel acak diskrit berdukungan tak hingga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[|Y|] = E[E[|Y| | X]] (selalu sah untuk peubah non-negatif)</li>
    <li>Syarat E[|Y|] < ∞ agar E[E[Y | X]] = E[Y] terjamin secara mutlak</li>
    <li>Kasus E[Y | X] terhingga untuk tiap x tetapi E[E[Y | X]] = ∞</li>
    <li>Tinjauan ulang kehati-hatian terhadap pembagian nol dan deret divergen</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi integrabilitas L¹: Σ_{x∈S_X} Σ_{y∈S_Y} |y| p_{X,Y}(x,y) < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan: (1) uji terlebih dahulu apakah E[E[|Y| | X]] < ∞; (2) jika bernilai berhingga, seluruh manipulasi Adam's Law sah; (3) jika +∞ pada peubah bertanda ganda, nyatakan ekspektasi tidak terdefinisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan X ≥ 1 berpeluang p_X(x) = 2⁻ˣ, dan diberikan X=x, Y = 2ˣ dengan peluang 1. Maka untuk setiap x tetap, E[Y | X = x] = 2ˣ < ∞. Namun E[E[Y | X]] = Σ_{x=1}^∞ 2ˣ · 2⁻ˣ = Σ 1 = ∞. Jadi memiliki E[Y|X] berhingga di tiap titik belum menjamin E[Y] berhingga! Latihan: ubah Y menjadi 2ˣ/x² dan buktikan E[Y] berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas integrabilitas seragam (uniform integrability) martingale yang memerlukan teori ukur.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.3). Menutup Bab 9 dengan ketelitian teoretis sebelum masuk ke momen orde kedua pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan E[Y] pasti ada dan berhingga hanya karena E[Y | X = x] berhingga untuk semua x.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Varian Bersyarat dan Dekomposisi Variabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran sebaran di sekitar rata-rata bersyarat, yakni Var(Y | X = x) dan versi variabel acaknya Var(Y | X), sekaligus menegaskan mengapa penjumlahan naif terhadap varians bersyarat gagal.</p>
  <details>
  <summary><h3>A. Definisi Var(Y | X = x) dan rumus pintas momen kedua</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan varians bersyarat sebagai momen pusat orde kedua terhadap ukuran peluang bersyarat p_{Y|X}(·|x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Var(Y | X = x) menggunakan definisi kuadrat simpangan maupun bentuk pintas E[Y² | X = x] − (E[Y | X = x])².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Var(Y | X = x) = E[(Y − E[Y | X = x])² | X = x]</li>
    <li>Bukti rumus pintas Var(Y | X = x) = E[Y² | X = x] − (E[Y | X = x])²</li>
    <li>Syarat keterintegralan E[Y² | X = x] < ∞</li>
    <li>Non-negativitas dijamin oleh Jensen bersyarat (Bab 8D)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan baku bersyarat σ_{Y|X}(x) = √Var(Y | X = x). Satuan Var(Y|X=x) adalah kuadrat satuan Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan E[Y² | X = x] < ∞; (2) hitung μ(x) = E[Y | X = x] dan m₂(x) = E[Y² | X = x]; (3) kurangkan Var(Y|X=x) = m₂(x) − μ(x)²; (4) cek hasil ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel Bab 2B, untuk X=0: Y∈{1,2,3} dengan PMF (0,15; 0,35; 0,50). Didapat μ(0) = 2,35 dan m₂(0) = 1(0,15)+4(0,35)+9(0,50) = 6,05. Maka Var(Y|X=0) = 6,05 − 2,35² = 6,05 − 5,5225 = 0,5275. Latihan: hitung Var(Y|X=1) dari PMF (0,30; 0,40; 0,30) (hasil: 0,60).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimator varians sampel tak bias (pembagi n−1) dari cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Menjadi batu loncatan ke Bab 10B (promosi menjadi peubah acak) dan Bab 11 (Eve's Law).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi E[Y² | X = x] dengan (E[Y])² marjinal alih-alih (E[Y | X = x])² bersyarat.</p>
  </details>
  <details>
  <summary><h3>B. Promosi menjadi variabel acak Var(Y | X)</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan v(x) = Var(Y | X = x) ke dalam kerangka fungsi variabel acak v(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan distribusi Var(Y | X) serta menghitung nilai harapannya E[Var(Y | X)].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Var(Y | X) := v(X) dengan v(x) = Var(Y | X = x)</li>
    <li>Penulisan identitas operator: Var(Y | X) = E[Y² | X] − (E[Y | X])²</li>
    <li>Evaluasi E[Var(Y | X)] = Σ_x Var(Y | X = x) p_X(x)</li>
    <li>Kasus khusus Var(Y | X) = 0 hampir pasti ⇔ Y adalah fungsi deterministik dari X</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>v(X) = Var(Y | X) adalah peubah acak non-negatif yang mengukur ketidakpastian sisa Y sesudah nilai X diketahui.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung v(x) untuk setiap x ∈ S_X; (2) petakan x ↦ v(x) dengan bobot p_X(x); (3) hitung rata-rata dalam-kelompok E[Var(Y|X)] = Σ_x v(x)p_X(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 10A dengan p_X(0)=0,40 dan p_X(1)=0,60: Var(Y|X) bernilai 0,5275 dengan peluang 0,40 dan 0,60 dengan peluang 0,60. Maka E[Var(Y|X)] = 0,40(0,5275) + 0,60(0,60) = 0,211 + 0,360 = 0,571. Latihan: bila Y = 3X + 5, buktikan Var(Y | X) = 0 secara aljabar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas model deret waktu GARCH atau volatilitas stokastik kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Menyediakan suku pertama dalam dekomposisi Eve's Law (Bab 11A).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Var(Y | X) adalah bilangan tunggal sebelum dilakukan operasi E[·] di luarnya.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakberlakuan rata-rata naif terhadap varians total</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif dan aljabar mengapa E[Var(Y | X)] hampir selalu lebih kecil daripada Var(Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih Var(Y) − E[Var(Y | X)] dan menafsirkannya sebagai variabilitas antar-nilai X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung langsung selisih Var(Y) − E[Var(Y | X)] pada contoh diskrit</li>
    <li>Identifikasi komponen hilang: keragaman antar-rata-rata kelompok</li>
    <li>Kasus ekstrem: tiap kelompok internal konstan (Var(Y|X)=0) namun Var(Y) > 0</li>
    <li>Kapan kebetulan E[Var(Y | X)] = Var(Y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesenjangan varians Δ = Var(Y) − E[Var(Y | X)] ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian numerik: (1) hitung Var(Y) langsung dari PMF marjinal; (2) hitung E[Var(Y|X)]; (3) periksa bahwa selisihnya persis sama dengan Var(E[Y|X]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 10B: marjinal p_Y = (0,24; 0,38; 0,38) memberi E[Y]=2,14 dan E[Y²]=1(0,24)+4(0,38)+9(0,38)=5,18, sehingga Var(Y) = 5,18 − 2,14² = 5,18 − 4,5796 = 0,6004. Bandingkan dengan E[Var(Y|X)] = 0,5710; selisih Δ = 0,0294 tepat sama dengan Var(E[Y|X]) dari Bab 7C! Latihan: beri contoh Y bergantung X dengan Δ = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal identitas penuh untuk semua (X,Y) disajikan di Bab 11A.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Memotivasi langsung kebutuhan akan Hukum Varian Total (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan Var(Y) = E[Var(Y | X)] dengan alasan serupa Adam's Law.</p>
  </details>
  <details>
  <summary><h3>D. Sifat pergeseran dan skala bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan cara fungsi terukur h(X) memengaruhi Var(Y | X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan Var(h(X)Y + g(X) | X) secara tepat tanpa melakukan ekspansi panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invariansi pergeseran bersyarat: Var(Y + g(X) | X) = Var(Y | X)</li>
    <li>Skala kuadrat bersyarat: Var(h(X)Y | X) = [h(X)]² Var(Y | X)</li>
    <li>Gabungan: Var(h(X)Y + g(X) | X) = [h(X)]² Var(Y | X)</li>
    <li>Kasus khusus: Var(g(X) | X) = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi sembarang g, h : ℝ → ℝ dengan syarat momen kedua bersyarat berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) identifikasi suku aditif yang hanya memuat X, lalu coret karena tidak memengaruhi sebaran bersyarat; (2) tarik keluar koefisien pengali fungsi X dalam bentuk kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya kirim Y dengan jumlah paket X memenuhi biaya total T = 10X + X·Y (tarif tetap 10X ditambah variabel Y per paket). Maka Var(T | X) = X² Var(Y | X). Bila Var(Y|X)=4 dan X∈{1,2}, maka Var(T|X=1)=4 dan Var(T|X=2)=16. Latihan: tunjukkan Var(Y − E[Y|X] | X) = Var(Y | X).</p>
  <h4>Batas Cakupan</h4>
  <p>Transformasi non-linier terhadap Y (misal Var(Y² | X)) tidak dapat disederhanakan dengan sifat skala ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Berguna saat menurunkan varians galat ramalan MMSE (Bab 15) dan persamaan Wald (Bab 14D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis Var(h(X)Y | X) = h(X)Var(Y | X) tanpa mengkuadratkan h(X).</p>
  </details>
  <details>
  <summary><h3>E. Heteroskedastisitas diskrit antar-kelompok</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi di mana rata-rata bersyarat E[Y | X] tetap, tetapi tingkat risiko/varians Var(Y | X) berubah tajam menurut X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan homoskedastisitas dan heteroskedastisitas bersyarat pada tabel diskrit beserta implikasinya terhadap prediksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Homoskedastisitas bersyarat: Var(Y | X = x) = σ² konstan untuk seluruh x ∈ S_X</li>
    <li>Heteroskedastisitas bersyarat: Var(Y | X = x) bervariasi menurut x</li>
    <li>Dampak terhadap ketepatan ramalan titik (interval ketidakpastian tidak seragam antar-kelompok)</li>
    <li>Rasio dispersi max_x Var(Y|X=x) / min_x Var(Y|X=x)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Heteroskedastisitas populasi diskrit: terdapat x₁, x₂ ∈ S_X dengan Var(Y | X = x₁) ≠ Var(Y | X = x₂).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung v(x) = Var(Y | X = x) untuk seluruh x ∈ S_X; (2) periksa rasio dispersi max/min; (3) laporkan kelompok dengan risiko tertinggi dan terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lini produksi X=0 dan X=1 memiliki rata-rata cacat sama E[Y|0]=E[Y|1]=2,0. Namun lini 0 selalu menghasilkan {2} (Var=0), sedangkan lini 1 menghasilkan {0,4} sama-rata (Var=4). Secara rata-rata kedua lini setara, tetapi ketidakpastian berada penuh di lini 1. Latihan: hitung Var(Y) total bila p_X(0)=0,70 dan p_X(1)=0,30.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji statistik heteroskedastisitas berbasis sampel (uji Levene, Breusch-Pagan) berada pada cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5). Menghubungkan Bab 8C (E[Y|X] konstan tidak berarti independen) dengan Bab 11E (proporsi varians terjelaskan).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua kelompok sama-sama dapat diprediksi secara akurat hanya karena nilai E[Y|X] keduanya identik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Hukum Varian Total (Eve's Law) dan Pengurangan Ketidakpastian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan Hukum Varian Total secara penuh, menafsirkan kedua komponennya dalam konteks dalam-kelompok versus antar-kelompok, serta mengukur seberapa besar ketidakpastian Y yang berkurang ketika X diketahui.</p>
  <details>
  <summary><h3>A. Pembuktian formal Var(Y) = E[Var(Y|X)] + Var(E[Y|X])</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan Eve's Law secara aljabar menggunakan Adam's Law dan identitas varians standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan Hukum Varian Total tanpa melompati satu pun langkah aljabar dan menyebutkan syarat E[Y²] < ∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi E[Y²] = E[E[Y² | X]] = E[Var(Y | X) + (E[Y | X])²]</li>
    <li>Substitusi (E[Y])² = (E[E[Y | X]])² dari Adam's Law</li>
    <li>Pengelompokan suku E[(E[Y|X])²] − (E[E[Y|X]])² = Var(E[Y|X])</li>
    <li>Rujukan Eve's Law (Blitzstein & Hwang, 2019, Bab 9; Ross, 2020, Bab 7)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Eve's Law: Var(Y) = E[Var(Y | X)] + Var(E[Y | X]), dengan syarat E[Y²] < ∞ agar seluruh suku berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur aplikasi: (1) cari rumus atau tabel μ(X) = E[Y | X]; (2) cari v(X) = Var(Y | X); (3) hitung rata-rata dari v(X) dan varians dari μ(X); (4) jumlahkan keduanya untuk mendapatkan Var(Y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan X ~ Seragam diskrit pada {1, 2, 3} (masing-masing peluang 1/3). Diberikan X=x, Y memiliki E[Y|X=x] = 2x dan Var(Y|X=x) = x. Maka E[Var(Y|X)] = (1+2+3)/3 = 2,00. Karena μ(X) = 2X dan Var(X) = ((3−1+1)²−1)/12 = 8/12 = 2/3, maka Var(μ(X)) = 4×(2/3) = 8/3 ≈ 2,667. Jadi Var(Y) = 2 + 8/3 = 14/3 ≈ 4,667. Latihan: verifikasi angka 14/3 dengan menghitung E[Y²] − (E[Y])² langsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Versi bersyarat terhadap peubah tambahan Var(Y|Z) hanya dibahas sepintas sebagai catatan lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10C dan menjadi alat pembuktian utama Persamaan Wald orde kedua (Bab 14D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar urutan operator menjadi Var(E[Y|X]) + Var(Var(Y|X)), yang keliru secara dimensi (kuadrat varians).</p>
  </details>
  <details>
  <summary><h3>B. Makna komponen dalam-kelompok dan antar-kelompok</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan E[Var(Y|X)] sebagai variasi tak terjelaskan dan Var(E[Y|X]) sebagai variasi terjelaskan oleh X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase kontribusi masing-masing komponen dan menjelaskan maknanya bagi pemodelan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[Var(Y|X)] = varians sisa rata-rata di dalam setiap kelompok X = x</li>
    <li>Var(E[Y|X)] = sebaran pusat kelompok X = x di sekitar rata-rata global E[Y]</li>
    <li>Identitas kuadrat galat ramalan: E[(Y − E[Y|X])²] = E[Var(Y|X)]</li>
    <li>Kaitan dengan pembongkaran ANOVA populasi (tanpa uji F sampel)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen dalam-kelompok (within-group variance): W = E[Var(Y|X)]. Komponen antar-kelompok (between-group variance): B = Var(E[Y|X]).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung W dan B; (2) periksa W + B = Var(Y); (3) hitung rasio W/Var(Y) dan B/Var(Y) dalam persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua kelas belajar (X=A p=0,40; X=B p=0,60) memiliki nilai ujian: kelas A μ=70, Var=25; kelas B μ=85, Var=16. Rata-rata global = 0,40(70)+0,60(85)=79. Maka W = 0,40(25)+0,60(16) = 19,60; B = 0,40(70−79)²+0,60(85−79)² = 32,40+21,60 = 54,00. Total Var(Y) = 73,60 (26,6% dalam-kelas, 73,4% antar-kelas). Latihan: geser μ kelas B menjadi 80 dan bandingkan porsi W terhadap B.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji hipotesis F dan jumlah kuadrat sampel pada rancangan percobaan adalah cakupan cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.5). Menyiapkan pembaca untuk definisi R² populasi diskrit pada Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap perbedaan rata-rata kelompok besar otomatis menjamin varians dalam-kelompok kecil.</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksamaan dasar Var(Y) ≥ Var(E[Y|X]) dan E[Var(Y|X)] ≤ Var(Y)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan non-negativitas kedua suku Eve's Law untuk membuktikan batas reduksi varians.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan kedua ketidaksamaan tersebut dan menentukan apakah informasi X benar-benar mengurangi risiko rata-rata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti Var(E[Y|X]) ≤ Var(Y) karena E[Var(Y|X)] ≥ 0</li>
    <li>Bukti E[Var(Y|X)] ≤ Var(Y) karena Var(E[Y|X]) ≥ 0</li>
    <li>Makna praktis: secara rata-rata, mengondisikan tidak pernah menaikkan varians</li>
    <li>Catatan kritis: untuk satu nilai x tertentu, Var(Y|X=x) bisa saja lebih besar daripada Var(Y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip kontraksi varians rata-rata: E[Var(Y|X)] ≤ Var(Y), namun tidak berlaku titik-demi-titik bagi tiap x ∈ S_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi kasus lokal: bandingkan v(x) = Var(Y|X=x) per kelompok terhadap Var(Y) marjinal; meski rata-rata terbobot Σ v(x)p_X(x) ≤ Var(Y), kelompok ekstrem berpeluang kecil dapat memiliki v(x) > Var(Y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan X=0 (peluang 0,90) memberi Y=0 pasti (v(0)=0), sedangkan X=1 (peluang 0,10) memberi Y ∈ {−10, 10} sama-rata (v(1)=100). Diperoleh E[Y|X]=0 sehingga B=0, W=E[Var(Y|X)]=10, dan Var(Y)=10. Meski secara rata-rata W=Var(Y), pada saat X=1 diamati, varians lokal melonjak menjadi 100 (10 kali lipat Var(Y)!). Latihan: rancang contoh saat X mengurangi rata-rata varians sebesar 80% tetapi masih memiliki satu nilai x dengan v(x) > Var(Y).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengurangan varians Monte Carlo (control variates / Rao-Blackwellisasi sampel penuh).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.5). Membekali kewaspadaan pada Bab 15 (MMSE adalah rata-rata galat kuadrat, bukan jaminan titik).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'tahu X selalu membuat Var(Y | X = x) lebih kecil daripada Var(Y)'.</p>
  </details>
  <details>
  <summary><h3>D. Kasus batas dekomposisi varians</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua titik ekstrem pada Eve's Law: saat X menentukan Y sepenuhnya dan saat E[Y|X] konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencirikan kondisi yang membuat W = 0 atau B = 0 beserta contoh konkretnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus W = 0: Var(Y|X) = 0 hampir pasti ⇔ Y = g(X) fungsi deterministik dari X</li>
    <li>Kasus B = 0: Var(E[Y|X]) = 0 ⇔ E[Y|X] = E[Y] konstan hampir pasti</li>
    <li>Pengaitan dengan B = 0 tanpa independensi (heteroskedastisitas murni Bab 10E)</li>
    <li>Kasus ganda W = 0 dan B = 0: Y konstanta degenerat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi ekstrem Eve's Law untuk 0 < Var(Y) < ∞: proporsi B/Var(Y) ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah identifikasi: (1) periksa apakah setiap baris PMF bersyarat hanya memuat satu angka 1 (→ W=0); (2) periksa apakah seluruh nilai g(x) identik (→ B=0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Y = X² untuk X ∈ {−1, 0, 1} adil, maka diberikan X, Y pasti sehingga W = 0 dan seluruh Var(Y) = 2/9 ≈ 0,222 berasal dari B = Var(X²) = 2/9 ≈ 0,222. Sebaliknya, pada contoh Bab 10E (lini produksi), B = 0 sehingga seluruh Var(Y) berasal dari W. Latihan: berikan contoh peubah biner dengan B = W tepat setengah-setengah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakterisasi ruang Hilbert proyeksi ortogonal dimensi tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.5). Menjembatani struktur aljabar Bab 11A ke ukuran daya jelas Bab 11E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan B = 0 hanya mungkin bila X dan Y saling bebas.</p>
  </details>
  <details>
  <summary><h3>E. Proporsi varians terjelaskan (R² populasi diskrit)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kekuatan penjelasan tak-linier peubah X terhadap Y menggunakan rasio Eve's Law.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung η² = R² populasi dan membandingkannya dengan koefisien korelasi kuadrat ρ².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi η² = Var(E[Y|X]) / Var(Y) = 1 − E[Var(Y|X)] / Var(Y) untuk Var(Y) > 0</li>
    <li>Bukti ketidaksamaan umum 0 ≤ ρ²_{X,Y} ≤ η² ≤ 1</li>
    <li>Kapan η² = ρ²: tepat saat fungsi regresi E[Y|X] berbentuk linier aX + b</li>
    <li>Alasan η² menangkap hubungan non-linier yang terlewat oleh ρ²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio korelasi (correlation ratio) populasi η²_{Y|X} = Var(E[Y|X]) / Var(Y). Syarat terdefinisi: 0 < Var(Y) < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung Var(Y), B = Var(E[Y|X]), dan Cov(X,Y); (2) hitung η² = B / Var(Y) dan ρ² = Cov(X,Y)² / (Var(X)Var(Y)); (3) selisih η² − ρ² mengukur besarnya kelengkungan non-linier E[Y|X].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X ∈ {−1, 0, 1} adil dan Y = X². Didapat E[X]=0, E[Y]=2/3, E[XY]=E[X³]=0 ⇒ Cov(X,Y)=0 ⇒ ρ²=0. Namun E[Y|X]=X² sehingga B=Var(Y)=2/9 ⇒ η²=1,00 (100% terjelaskan sempurna secara non-linier!). Latihan: hitung η² dan ρ² untuk contoh dua kelas Bab 11B (untuk X biner, keduanya wajib sama).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas adjusted R² atau statistik uji sampel regresi berganda (cabang Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.5). Menjadi ukuran langsung kualitas prediktor MMSE pada Bab 15E dan studi kasus Bab 20D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ρ² = 0 membuktikan X tidak punya daya prediksi apa pun terhadap Y.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kovariansi Bersyarat dan Hukum Kovariansi Total</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis orde kedua dari satu peubah respons Y ke pasangan dua peubah (Y, Z) yang dikondisikan secara bersama terhadap X.</p>
  <details>
  <summary><h3>A. Definisi kovariansi bersyarat Cov(Y, Z | X = x)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ukuran keterkaitan linier antara Y dan Z setelah nilai peubah ketiga X dikunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Cov(Y, Z | X = x) lewat definisi maupun rumus pintas E[YZ | X = x] − E[Y|X=x]E[Z|X=x].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Cov(Y, Z | X = x) = E[(Y − E[Y|X=x])(Z − E[Z|X=x]) | X = x]</li>
    <li>Rumus pintas Cov(Y, Z | X) = E[YZ | X] − E[Y|X]E[Z|X]</li>
    <li>Sifat bilinearity dan simetri terhadap pasangan (Y, Z)</li>
    <li>Kasus khusus Y = Z: Cov(Y, Y | X) = Var(Y | X)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cov(Y, Z | X) adalah variabel acak yang nilainya pada X = x merupakan kovariansi Y dan Z di dalam sebaran bersyarat p_{Y,Z|X}(·,·|x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan E[Y²|X=x] < ∞ dan E[Z²|X=x] < ∞; (2) hitung E[Y|X=x], E[Z|X=x], dan E[YZ|X=x]; (3) kurangkan E[YZ|X=x] − E[Y|X=x]E[Z|X=x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X=0, (Y,Z) bernilai (0,0) dan (1,1) masing-masing peluang 0,50 → E[Y|0]=0,50, E[Z|0]=0,50, E[YZ|0]=0,50 ⇒ Cov(Y,Z|X=0) = 0,25. Pada X=1, (Y,Z) bernilai (0,1) dan (1,0) masing-masing 0,50 → Cov(Y,Z|X=1) = −0,25. Latihan: hitung Cov(Y + 2X, Z − 3 | X) menggunakan sifat invariansi pergeseran.</p>
  <h4>Batas Cakupan</h4>
  <p>Kovariansi tak bersyarat Cov(Y, Z) telah dibahas pada Buku 08; bab ini fokus pada versi bersyarat dan dekomposisinya.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.4–7.5). Menjadi prasyarat bagi korelasi bersyarat (Bab 12B) dan Hukum Kovariansi Total (Bab 12C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Cov(Y, Z | X = x) harus memiliki tanda yang sama dengan Cov(Y, Z) marjinal.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi bersyarat diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menormalkan kovariansi bersyarat agar tak bersatuan dan terikat di dalam interval [−1, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung Corr(Y, Z | X = x) dan mengenali syarat keterdefinisiannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus ρ_{Y,Z|X}(x) = Cov(Y, Z | X = x) / √(Var(Y|X=x) Var(Z|X=x))</li>
    <li>Syarat mutlak Var(Y|X=x) > 0 dan Var(Z|X=x) > 0</li>
    <li>Batas Cauchy-Schwarz bersyarat: |ρ_{Y,Z|X}(x)| ≤ 1</li>
    <li>Kapan ρ_{Y,Z|X}(x) = ±1: hubungan linier pasti di dalam kelompok X = x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Korelasi bersyarat ρ_{Y,Z|X}(x) ∈ [−1, 1] tidak memiliki satuan fisik dan bebas dari transformasi skala positif terhadap Y maupun Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung Cov(Y,Z|X=x), Var(Y|X=x), dan Var(Z|X=x); (2) pastikan kedua varians positif; (3) bagi kovariansi dengan akar hasil kali kedua varians.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 12A: pada X=0, Var(Y|0)=Var(Z|0)=0,25 ⇒ ρ_{Y,Z|X}(0) = 0,25/0,25 = +1,00. Pada X=1, Var(Y|1)=Var(Z|1)=0,25 ⇒ ρ_{Y,Z|X}(1) = −0,25/0,25 = −1,00. Bila p_X(0)=p_X(1)=0,50, perhatikan bahwa korelasi marjinal justru 0! Latihan: tafsirkan mengapa ρ marjinal = 0 meski di setiap lapisan |ρ| = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi parsial linier berbasis residu regresi (ranah Statistika multivariat).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.4–7.5). Memperlihatkan mengapa stratifikasi menurut X sangat penting sebelum meringkas hubungan (Y, Z).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi Cov(Y, Z | X = x) dengan simpangan baku marjinal σ_Y σ_Z alih-alih simpangan baku bersyarat.</p>
  </details>
  <details>
  <summary><h3>C. Pembuktian hukum kovariansi total (Law of Total Covariance)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dekomposisi Cov(Y, Z) = E[Cov(Y, Z | X)] + Cov(E[Y | X], E[Z | X]).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hukum kovariansi total dan mengaitkannya langsung dengan Eve's Law saat Y = Z.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti lewat E[YZ] = E[E[YZ|X]] = E[Cov(Y,Z|X) + E[Y|X]E[Z|X]]</li>
    <li>Pengurangan E[Y]E[Z] = E[E[Y|X]] · E[E[Z|X]]</li>
    <li>Reduksi menjadi Eve's Law ketika Z = Y</li>
    <li>Suku dalam-kelompok vs suku antar-kelompok bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas: Cov(Y, Z) = E[Cov(Y, Z | X)] + Cov(E[Y | X], E[Z | X]), berlaku bila E[Y²] < ∞ dan E[Z²] < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung E[Y|X], E[Z|X], dan Cov(Y,Z|X); (2) ambil rata-rata dari Cov(Y,Z|X); (3) hitung kovariansi antar dua peubah rata-rata kelompok E[Y|X] dan E[Z|X]; (4) jumlahkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga wilayah X ∈ {1,2,3} sama-rata (1/3). Di tiap wilayah Y dan Z tidak berkorelasi (Cov(Y,Z|X)=0). Namun rata-rata pendapatan Y dan pengeluaran Z bergerak bersama: (μ_Y, μ_Z) = (10,8), (20,14), (30,20). Maka E[μ_Y]=20, E[μ_Z]=14, sehingga Cov(μ_Y, μ_Z) = [(−10)(−6) + 0 + (10)(6)]/3 = 120/3 = 40. Total Cov(Y,Z) = 0 + 40 = 40. Latihan: bila di dalam tiap wilayah terdapat Cov(Y,Z|X) = −5, hitung Cov(Y,Z) baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas versi tiga peubah diskrit; matriks kovariansi umum berdimensi tinggi dibahas pada statistika multivariat.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.4–7.5). Menjadi landasan Bab 12D (kovariansi semu akibat perancu) dan Bab 12E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku Cov(E[Y|X], E[Z|X]) sehingga mengira Cov(Y,Z|X)=0 selalu membuat Cov(Y,Z)=0.</p>
  </details>
  <details>
  <summary><h3>D. Kovariansi semu dan pembalikan tanda akibat perancu diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif bagaimana dua peubah acak dapat berkorelasi kuat secara marjinal hanya karena keduanya dipengaruhi oleh X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kapan tanda Cov(Y, Z) marjinal didominasi oleh suku antar-kelompok Cov(E[Y|X], E[Z|X]).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario Cov(Y, Z | X) = 0 namun Cov(Y, Z) > 0 akibat perancu bersama</li>
    <li>Skenario pembalikan tanda: Cov(Y, Z | X) < 0 tetapi Cov(Y, Z) > 0</li>
    <li>Identifikasi perancu X berdasarkan perbandingan magnitudo dua suku</li>
    <li>Batas interpretasi: kovariansi bukan bukti hubungan sebab-akibat langsung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi pembalikan tanda: tanda(Cov(Y, Z | X = x)) seragam untuk semua x ∈ S_X, tetapi tanda(Cov(Y, Z)) berlawanan karena |Cov(E[Y|X], E[Z|X])| > |E[Cov(Y,Z|X)]|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah diagnostik: (1) hitung suku W = E[Cov(Y,Z|X)] dan suku B = Cov(E[Y|X], E[Z|X]); (2) bandingkan tanda dan besar mutlak keduanya; (3) nyatakan bila B membalik tanda W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada satu kelompok usia/tingkat (X tetap), waktu belajar Y dan jumlah kesalahan Z memiliki Cov(Y,Z|X) = −4 (semakin lama belajar, kesalahan turun). Namun kelompok lanjutan (X=1) punya materi sulit: E[Y|1]=10, E[Z|1]=8, sedangkan kelompok dasar (X=0): E[Y|0]=2, E[Z|0]=2 (p_X=0,50). Maka B = 0,25(10−2)(8−2) = +12. Total Cov(Y,Z) = −4 + 12 = +8 (positif!). Latihan: cari nilai Cov(Y,Z|X) yang membuat Cov(Y,Z) tepat 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identifikasi kausal formal ataupun regresi variabel instrumental.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.4–7.5). Menghubungkan Bab 4D (paradoks Simpson peluang) dengan momen orde kedua (kovariansi).</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan korelasi marjinal positif sebagai bukti peningkatan Y secara langsung menaikkan Z.</p>
  </details>
  <details>
  <summary><h3>E. Kasus independensi bersyarat Y ⊥ Z | X</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan hukum kovariansi total ketika seluruh keterkaitan antara Y dan Z sepenuhnya dijembatani oleh X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa Y ⊥ Z | X memaksa E[YZ | X] = E[Y|X]E[Z|X] dan Cov(Y,Z) = Cov(E[Y|X], E[Z|X]).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti Cov(Y, Z | X) = 0 hampir pasti ketika Y ⊥ Z | X</li>
    <li>Reduksi rumus Cov(Y, Z) = Cov(E[Y|X], E[Z|X])</li>
    <li>Kasus khusus tambahan bila E[Y|X] dan E[Z|X] linier terhadap X</li>
    <li>Verifikasi bahwa Cov(Y,Z) sering kali positif pada pasangan peubah berulang yang diberi parameter sama X</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah Y dan Z independen bersyarat terhadap X (Bab 4B) dengan momen kedua berhingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan Y ⊥ Z | X; (2) tetapkan Cov(Y,Z|X) = 0; (3) jika E[Y|X]=aX+b dan E[Z|X]=cX+d, langsung hitung Cov(Y,Z) = ac·Var(X).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua pengukuran sensor Y dan Z independen bersyarat terhadap nilai sebenarnya X (dengan Var(X)=4). Masing-masing tak bias: E[Y|X] = X dan E[Z|X] = X. Maka tanpa perlu tahu varians derau sensor, Cov(Y, Z) = Cov(X, X) = Var(X) = 4. Latihan: hitung Corr(Y, Z) bila Var(Y|X) = Var(Z|X) = 5 (hasil: 4/9).</p>
  <h4>Batas Cakupan</h4>
  <p>Pemanfaatan pada uji reliabilitas instrumen psikometri berada pada Bidang 12 (Psikologi).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.4–7.5). Menjadi landasan matematis untuk model dua tahap dengan pengamatan ulang Bab 17A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Cov(Y, Z) = 0 hanya karena Y dan Z independen bersyarat terhadap X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fungsi Pembangkit Peluang (PGF) dan Momen Bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi pembangkit peluang bersyarat G_{Y|X}(s|x) dan MGF bersyarat M_{Y|X}(t|x) sebagai alat ringkas untuk menurunkan momen faktorial dan distribusi jumlah acak pada Bab 14.</p>
  <details>
  <summary><h3>A. Definisi PGF bersyarat G_{Y|X}(s | x)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi pembangkit peluang untuk peubah acak diskrit bernilai bilangan bulat non-negatif Y | X = x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan G_{Y|X}(s|x) untuk sebaran diskrit bersyarat dan memeriksa radius konvergensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi G_{Y|X}(s | x) = E[s^Y | X = x] = Σ_{k=0}^∞ s^k p_{Y|X}(k | x)</li>
    <li>Domain konvergensi mutlak wajib memuat |s| ≤ 1</li>
    <li>Evaluasi dasar G_{Y|X}(1 | x) = 1 dan G_{Y|X}(0 | x) = p_{Y|X}(0 | x)</li>
    <li>Pemulihan PMF via turunan di s = 0: p_{Y|X}(k | x) = G^{(k)}_{Y|X}(0 | x) / k!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PGF bersyarat G_{Y|X}(s | x) hanya berlaku untuk peubah Y berdukungan bilangan bulat non-negatif {0, 1, 2, …}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan dukungan Y ⊆ {0, 1, 2, …}; (2) bentuk deret Σ_k p_{Y|X}(k|x) s^k; (3) sederhanakan ke bentuk tertutup bila memungkinkan; (4) periksa G_{Y|X}(1|x) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan X=x, Y mengambil nilai 0 dengan peluang 1−q(x) dan nilai 2 dengan peluang q(x). Maka G_{Y|X}(s|x) = (1 − q(x)) + q(x)s². Pengecekan: G(1|x)=1, G(0|x)=1−q(x), koefisien s¹ = 0. Latihan: tuliskan G_{Y|X}(s|x) bila Y|X=x seragam pada {0, 1, …, x}.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat PGF tak bersyarat dibahas pada Buku 07; kajian keluarga distribusi Poisson/Binomial lengkap ada di Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Grinstead &amp; Snell (2003, Bab 10). Menjadi bahan baku langsung bagi Bab 13B dan komposisi jumlah acak Bab 14E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan PGF untuk peubah acak yang dapat bernilai negatif atau bukan bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Adam's Law untuk PGF: G_Y(s) = E[G_{Y|X}(s | X)]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan cara menghitung PGF marjinal Y dengan mengambil ekspektasi dari PGF bersyarat terhadap X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh PGF marjinal dari model dua tahap menggunakan identitas G_Y(s) = E[G_{Y|X}(s | X)].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti G_Y(s) = E[s^Y] = E[E[s^Y | X]] = E[G_{Y|X}(s | X)]</li>
    <li>Penggunaan identitas untuk jumlah acak dan distribusi campuran diskrit</li>
    <li>Domain konvergensi gabungan: |s| ≤ 1</li>
    <li>Verifikasi bahwa G_Y(1) = E[1] = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>PGF bersyarat sebagai peubah acak G_{Y|X}(s | X) dievaluasi untuk tiap realisasi X lalu dirata-ratakan terhadap p_X(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) turunkan G_{Y|X}(s | x); (2) ganti x dengan X; (3) hitung ekspektasi terhadap sebaran X untuk memperoleh G_Y(s); (4) ekstrak PMF atau momen Y dari G_Y(s).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 13A dengan q(x) = 0,20x untuk X ∈ {1, 2} sama-rata (p_X=0,50). Maka G_{Y|X}(s|1) = 0,80 + 0,20s² dan G_{Y|X}(s|2) = 0,60 + 0,40s². Rata-ratanya G_Y(s) = 0,70 + 0,30s², sehingga p_Y(0)=0,70 dan p_Y(2)=0,30. Latihan: hitung G_Y(s) bila Y|X=x berpeluang 1/2 untuk bernilai 0 dan 1/2 untuk bernilai x, dengan X ∈ {1,2,3} seragam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi karakteristik bilangan kompleks φ_Y(t) = E[e^{itY}] (ranah teori peluang lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Grinstead &amp; Snell (2003, Bab 10). Menjembatani Bab 9A (Adam's Law) ke komposisi G_N(G_X(s)) di Bab 14E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil produk Π_x G_{Y|X}(s|x) alih-alih rata-rata berbobot Σ_x G_{Y|X}(s|x) p_X(x).</p>
  </details>
  <details>
  <summary><h3>C. Momen faktorial bersyarat dari turunan PGF</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspektasi dan varians bersyarat langsung dari turunan pertama dan kedua PGF bersyarat di s = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung E[Y|X=x], E[Y(Y−1)|X=x], dan Var(Y|X=x) dari G_{Y|X}(s|x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[Y | X = x] = G'_{Y|X}(1⁻ | x)</li>
    <li>E[Y(Y − 1) | X = x] = G''_{Y|X}(1⁻ | x)</li>
    <li>Var(Y | X = x) = G''_{Y|X}(1⁻ | x) + G'_{Y|X}(1⁻ | x) − (G'_{Y|X}(1⁻ | x))²</li>
    <li>Makna limit kiri s ↑ 1 bila dukungan Y tak hingga</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen faktorial orde ke-k bersyarat: E[Y(Y−1)⋯(Y−k+1) | X = x] = lim_{s↑1} d^k/ds^k G_{Y|X}(s | x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) turunkan G_{Y|X}(s|x) terhadap s (perlakukan x sebagai konstanta); (2) evaluasi di s → 1⁻; (3) susun varians dari G''(1) + G'(1) − [G'(1)]².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 13A, G_{Y|X}(s|x) = (1−q) + qs². Turunan pertama G'(s|x) = 2qs ⇒ E[Y|x] = 2q. Turunan kedua G''(s|x) = 2q ⇒ E[Y(Y−1)|x] = 2q. Maka Var(Y|x) = 2q + 2q − 4q² = 4q(1−q). Cek: Y = 2·Bernoulli(q), jadi Var = 4q(1−q), tepat! Latihan: turunkan momen untuk G(s|x) = ((1+s)/2)^x.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya valid bila momen terkait bernilai berhingga (turunan kiri di 1⁻ ada).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Grinstead &amp; Snell (2003, Bab 10). Menyediakan rumus cepat untuk mencari momen jumlah acak pada Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap G''(1⁻ | x) sama dengan E[Y² | X = x], padahal itu adalah E[Y(Y−1) | X = x].</p>
  </details>
  <details>
  <summary><h3>D. Fungsi pembangkit momen (MGF) bersyarat M_{Y|X}(t | x)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas alat pembangkit ke peubah diskrit yang boleh bernilai negatif atau non-bulat melalui M_{Y|X}(t|x) = E[e^{tY} | X = x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MGF bersyarat, menerapkan M_Y(t) = E[M_{Y|X}(t|X)], dan menurunkan momen biasa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi M_{Y|X}(t | x) = E[e^{tY} | X = x] untuk t di sekitar 0</li>
    <li>Identitas M_Y(t) = E[M_{Y|X}(t | X)] via Adam's Law</li>
    <li>Hubungan momen biasa E[Y^k | X = x] = M^{(k)}_{Y|X}(0 | x)</li>
    <li>Hubungan dengan PGF: M_{Y|X}(t|x) = G_{Y|X}(e^t | x) untuk Y bilangan bulat non-negatif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MGF bersyarat M_{Y|X}(t | x) ada bila terdapat δ > 0 sehingga E[e^{tY} | X = x] < ∞ untuk seluruh |t| < δ (Ross, 2020, Bab 7.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa apakah M_{Y|X}(t|x) terhingga pada selang terbuka (−δ, δ); (2) turunkan terhadap t sebanyak k kali dan evaluasi di t=0; (3) gunakan M_Y(t) = Σ_x M_{Y|X}(t|x)p_X(x) untuk MGF marjinal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika Y | X = x mengambil nilai −x dan +x sama-rata (peluang 0,50), maka M_{Y|X}(t|x) = (e^{−tx} + e^{tx})/2 = cosh(tx). Turunan di t=0: E[Y|x]=0, E[Y²|x]=x². Bila X ∈ {1,2} sama-rata, M_Y(t) = 0,5cosh(t) + 0,5cosh(2t). Latihan: hitung E[Y⁴] langsung dari turunan keempat M_Y(t) di t=0.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema keunikan MGF dan bukti inversinya berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.7). Mendukung batas Chernoff bersyarat (lanjutan dari Bab 8E) dan catatan MGF jumlah acak Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi M^{(k)}(t) di t = 1 alih-alih di t = 0.</p>
  </details>
  <details>
  <summary><h3>E. Syarat domain konvergensi deret pangkat</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan batas keamanan saat memanipulasi deret tak hingga G_{Y|X}(s|x) dan M_{Y|X}(t|x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu MGF/PGF konvergen pada domain yang diminta dan membedakan kegagalan eksistensi MGF.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PGF selalu konvergen untuk |s| ≤ 1 (karena Σ p_k = 1)</li>
    <li>MGF bisa gagal ada di luar t = 0 meski semua momen E[Y^k] berhingga</li>
    <li>Penggunaan uji rasio atau batas geometri pada dukungan tak hingga</li>
    <li>Ketelitian mengambil rata-rata E[M_{Y|X}(t|X)] pada irisan domain x ∈ S_X</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Radius konvergensi R = 1 / limsup_{k→∞} [p_{Y|X}(k|x)]^{1/k} untuk deret PGF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan |s| ≤ 1 untuk PGF; (2) untuk MGF, periksa batas ekor atas p_{Y|X}(k|x) e^{tk} ketika k → ∞; (3) jika E[M_{Y|X}(t|X)] melibatkan banyak nilai x, pakai irisan terkecil domain konvergensi tiap x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peubah Y berpeluang p(k) = c / (k³) untuk k ≥ 1 (distribusi ekor berat). PGF-nya tetap ada untuk |s| ≤ 1 dan E[Y] berhingga, tetapi MGF E[e^{tY}] = ∞ untuk setiap t > 0 karena e^{tk}/k³ → ∞. Oleh sebab itu, MGF tidak dapat dipakai pada kasus ini. Latihan: tentukan batas t maksimum untuk MGF bila p(k) = (1−p)^{k−1}p (hasil: t < −ln(1−p)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema analitik kompleks atau batas Tauberian.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Grinstead &amp; Snell (2003, Bab 10). Menutup Bab 13 dengan verifikasi ketelitian matematis sebelum memasuki Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap variabel acak diskrit otomatis memiliki MGF di sekitar t = 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Jumlah Acak Majemuk dan Persamaan Wald</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan salah satu aplikasi terkuat dari Adam's Law, Eve's Law, dan PGF bersyarat: menjumlahkan sejumlah acak N dari peubah acak diskrit X₁, X₂, …, X_N.</p>
  <details>
  <summary><h3>A. Konstruksi jumlah acak S = Σ_{i=1}^N X_i</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan secara formal jumlah acak ketika batas atas penjumlahan N sendiri adalah variabel acak diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jumlah tetap n dari jumlah acak N serta menetapkan konvensi jumlah kosong S = 0 saat N = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvensi formal: jika N = 0, maka S = 0 (jumlah kosong)</li>
    <li>Dukungan N ⊆ {0, 1, 2, …} dan barisan {X_i}_{i≥1} i.i.d. diskrit</li>
    <li>Evaluasi bersyarat S | N = n = X₁ + X₂ + … + X_n</li>
    <li>Contoh nyata: total klaim asuransi, total pembeli harian, total cacat dalam N kotak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah S disebut jumlah acak majemuk (compound random sum) dengan peubah hitung N dan peubah besar/komponen X_i (Blitzstein & Hwang, 2019, Bab 9; Ross, 2020, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) identifikasi variabel jumlah kejadian N; (2) identifikasi variabel nilai per kejadian X_i; (3) periksa apakah X_i saling bebas berdistribusi identik; (4) periksa independensi antara N dan barisan {X_i}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Toko daring menerima N ∈ {0, 1, 2} pesanan per jam dengan peluang (0,20; 0,50; 0,30). Setiap pesanan berisi X_i ∈ {1, 2} unit (peluang 0,60 dan 0,40). Ketika N=0, total unit S=0. Ketika N=2, S = X₁ + X₂ ∈ {2, 3, 4}. Latihan: hitung langsung P(S = 0), P(S = 1), dan P(S = 2) melalui hukum peluang total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas proses Poisson majemuk waktu kontinu (cakupan Buku 28–30).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 2C (dua tahap) dan Bab 13 (PGF) menjadi model terpadu.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan S = N · X₁, yang hanya benar jika seluruh pesanan dipaksa bernilai identik satu sama lain.</p>
  </details>
  <details>
  <summary><h3>B. Asumsi independensi N terhadap barisan {X_i}</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan mengapa persamaan Wald sederhana memerlukan asumsi N ⊥ {X_i} dan apa akibatnya bila dilanggar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek apakah N bebas terhadap nilai X_i pada suatu skenario dan memberi contoh kegagalan bila N bergantung pada X₁.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat formal: N independen terhadap seluruh barisan (X₁, X₂, …)</li>
    <li>Implikasi bersyarat: E[X_i | N = n] = E[X_i] untuk setiap i ≤ n</li>
    <li>Kontercontoh ketergantungan: N ditentukan oleh nilai X₁ (aturan berhenti)</li>
    <li>Perbedaan dengan sifat waktu henti (Bab 14F)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Independensi penuh antara peubah jumlah N dan komponen {X_i} menjamin distribusi X_1, …, X_n tidak bergeser saat kita mengetahui N = n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan: ajukan pertanyaan 'jika saya tahu total ada N = n item, apakah sebaran nilai item pertama berubah?'. Jika ya, asumsi independensi gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan seorang melempar dadu: N adalah hasil dadu pertama (X₁), lalu ia menjumlahkan X₁ + … + X_N. Maka pada N=6, diketahui X₁=6 bukan lagi rata-rata 3,5! Jadi E[S | N=6] = 6 + 5(3,5) = 23,5 ≠ 6(3,5) = 21. Latihan: hitung E[S] eksak untuk contoh ketergantungan ini (petunjuk: hitung per n = 1, …, 6 memakai E[S | N = n] = n + (n − 1)·3,5; hasil: E[S] = 12,25).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Wald untuk barisan bergantung (martingale umum).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5 &amp; 7.7). Menjaga validitas pembuktian Bab 14C–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus E[S] = E[N]E[X] secara otomatis pada skenario di mana N ditentukan oleh nilai X₁.</p>
  </details>
  <details>
  <summary><h3>C. Penurunan E[S] = E[N]E[X] melalui Adam's Law</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan persamaan Wald orde pertama dengan mengondisikan pada N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan E[S] = E[N]E[X] dan menghitungnya dengan cepat pada berbagai model majemuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: E[S | N = n] = E[X₁ + … + X_n | N = n] = n E[X]</li>
    <li>Langkah 2: promosi menjadi peubah acak E[S | N] = N · E[X]</li>
    <li>Langkah 3: terapkan Adam's Law E[S] = E[N · E[X]] = E[N] E[X]</li>
    <li>Syarat E[N] < ∞ dan E[|X|] < ∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Wald (orde 1): E[S] = E[N] · E[X], dengan N ≥ 0 bulat dan X_i i.i.d. independen dari N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan N ⊥ {X_i}, E[N] < ∞, E[|X|] < ∞; (2) hitung μ_N = E[N] dan μ_X = E[X]; (3) kalikan E[S] = μ_N · μ_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 14A: E[N] = 0(0,20)+1(0,50)+2(0,30) = 1,10 pesanan/jam; E[X] = 1(0,60)+2(0,40) = 1,40 unit/pesanan. Maka E[S] = 1,10 × 1,40 = 1,54 unit/jam. Latihan: bila N juga mencakup nilai 3 dengan p_N=(0,10; 0,40; 0,30; 0,20), hitung E[S] baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk E[X_i] seragam (identik); bila rata-rata berbeda antar-i maka masuk penjumlahan tak identik.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5 &amp; 7.7). Memakai langsung Bab 9A dan Bab 8A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap S = N·X tanpa melihat perbedaan pada varians (yang dibahas di Bab 14D).</p>
  </details>
  <details>
  <summary><h3>D. Penurunan Var(S) melalui Eve's Law</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus varians jumlah acak majemuk yang mengandung dua sumber ketidakpastian: isi per kejadian dan banyaknya kejadian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan menghitung Var(S) = E[N]Var(X) + (E[X])²Var(N).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Var(S | N = n) = n · Var(X) ⇒ Var(S | N) = N · Var(X)</li>
    <li>Langkah 2: E[S | N] = N · E[X] ⇒ Var(E[S | N]) = (E[X])² Var(N)</li>
    <li>Langkah 3: Eve's Law memberi Var(S) = E[N]Var(X) + (E[X])²Var(N)</li>
    <li>Interpretasi fisik kedua suku dan perbandingan terhadap N · X</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus varians majemuk: Var(S) = μ_N σ_X² + μ_X² σ_N², dengan syarat E[N²] < ∞ dan E[X²] < ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung μ_N, σ_N², μ_X, σ_X²; (2) hitung suku dalam (μ_N σ_X²) dan suku jumlah (μ_X² σ_N²); (3) jumlahkan; (4) bandingkan proporsi sumber risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 14A & 14C: E[N²]=0,50+4(0,30)=1,70 ⇒ σ_N² = 1,70 − 1,10² = 0,49. Untuk X: E[X²]=0,60+4(0,40)=2,20 ⇒ σ_X² = 2,20 − 1,40² = 0,24. Maka Var(S) = 1,10(0,24) + (1,40)²(0,49) = 0,2640 + 0,9604 = 1,2244. Perhatikan 78,4% varians berasal dari ketidakpastian jumlah pesanan N! Latihan: hitung ulang bila X bernilai konstan 1,40 (σ_X²=0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus kurtosis atau skewness majemuk.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5 &amp; 7.7). Menunjukkan keunggulan Eve's Law (Bab 11A) dalam memisahkan dua sumber risiko.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis Var(S) = Var(N)Var(X) atau lupa mengkuadratkan E[X] pada suku kedua.</p>
  </details>
  <details>
  <summary><h3>E. PGF komposisi G_S(s) = G_N(G_X(s))</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan PGF penuh dari jumlah acak S ketika X_i bernilai bulat non-negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan G_S(s) = G_N(G_X(s)) dan memverifikasi kembali E[S] serta Var(S) via aturan rantai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti bersyarat: E[s^S | N = n] = E[s^{X₁+…+X_n}] = [G_X(s)]^n</li>
    <li>Promosi & Adam's Law: G_S(s) = E[ [G_X(s)]^N ] = G_N(G_X(s))</li>
    <li>Turunan pertama di s=1: G'_S(1) = G'_N(1)G'_X(1) = E[N]E[X]</li>
    <li>Turunan kedua di s=1 menghasilkan kembali rumus Var(S) Bab 14D</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi fungsi pembangkit G_S(s) = G_N(G_X(s)) untuk N, X_i ∈ {0, 1, 2, …} dan |s| ≤ 1 (Grinstead & Snell, 2003, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tulis G_N(u) dan G_X(s); (2) substitusikan u = G_X(s) ke dalam G_N; (3) periksa G_S(1) = G_N(1) = 1; (4) ekstrak peluang P(S=k) dari koefisien s^k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 14A: G_N(u) = 0,20 + 0,50u + 0,30u² dan G_X(s) = 0,60s + 0,40s². Substitusi memberi G_S(s) = 0,20 + 0,50(0,60s + 0,40s²) + 0,30(0,36s² + 0,48s³ + 0,16s⁴) = 0,20 + 0,30s + 0,308s² + 0,144s³ + 0,048s⁴. Verifikasi total koefisien = 1,000! Latihan: hitung E[S] dari G'_S(1) = 0,30 + 0,616 + 0,432 + 0,192 = 1,54.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk X_i bernilai real umum/negatif, gunakan MGF komposisi M_S(t) = G_N(M_X(t)) pada domain konvergensinya.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung Bab 13B ke distribusi penuh jumlah acak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis G_S(s) = G_X(G_N(s)) (urutan komposisi terbalik).</p>
  </details>
  <details>
  <summary><h3>F. Catatan batas: waktu henti sederhana dan N bergantung terbatas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep waktu henti (stopping time) di mana N boleh bergantung pada X₁, …, X_N namun tidak pada masa depan X_{N+1}, ….</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan waktu henti sah dari waktu acak yang mengintip masa depan dan menerapkan Wald orde 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi informal: kejadian {N = n} hanya ditentukan oleh (X₁, …, X_n)</li>
    <li>Pernyataan Persamaan Wald untuk waktu henti: E[S_N] = E[N]E[X] bila E[N]<∞ dan E[|X|]<∞</li>
    <li>Mengapa bukti langsung menggunakan indikator I_{N ≥ i} ⊥ X_i</li>
    <li>Peringatan: rumus varians Bab 14D tidak berlaku untuk waktu henti umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah bulat positif N disebut waktu henti terhadap {X_i} jika {N = n} bebas terhadap (X_{n+1}, X_{n+2}, …) (Ross, 2020, Bab 7; Durrett, 2019, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian E[S_N] = E[N]E[X]: tulis S_N = Σ_{i=1}^∞ X_i I_{N ≥ i}. Karena {N ≥ i} = {N ≤ i−1}ᶜ hanya bergantung pada X₁,…,X_{i−1}, maka I_{N≥i} ⊥ X_i sehingga E[X_i I_{N≥i}] = E[X]P(N≥i). Jumlahkan atas i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah permainan melempar dadu X_i sampai muncul angka 6 (maka N = waktu pertama muncul 6, E[N]=6). Karena tidak mengintip masa depan, N adalah waktu henti sah. Jadi ekspektasi total mata dadu E[S_N] = E[N]E[X] = 6 × 3,50 = 21,00. Latihan: jelaskan mengapa N = 'lemparan terakhir sebelum muncul angka 6 pertama' BUKAN waktu henti.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema pemberhentian opsional martingale penuh dibahas pada Buku 26–27 (Proses Stokastik Diskret).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi batas keabsahan Bab 14B dengan presisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh waktu acak otomatis memenuhi E[S_N] = E[N]E[X] meskipun mengintip nilai X berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Peramalan Optimal dan Prediktor MMSE</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan mengapa harapan bersyarat E[Y | X] merupakan prediktor terbaik bagi Y berdasarkan informasi X menurut ukuran galat kuadrat rata-rata (Mean Squared Error).</p>
  <details>
  <summary><h3>A. Formulasi masalah prediksi kuadrat terkecil E[(Y − f(X))²]</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pemilihan fungsi ramalan f(X) terbaik di antara seluruh fungsi f : S_X → ℝ untuk meminimalkan MSE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan masalah optimisasi risiko kuadrat dan memisahkan dua suku melalui penyisipan E[Y | X].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi MSE(f) = E[(Y − f(X))²] dengan syarat E[Y²] < ∞</li>
    <li>Trik tambah-kurang E[Y|X]: Y − f(X) = (Y − E[Y|X]) + (E[Y|X] − f(X))</li>
    <li>Kelas kandidat prediktor: semua fungsi deterministik f(X) dengan E[f(X)²] < ∞</li>
    <li>Rujukan teorema prediksi optimal (Bertsekas & Tsitsiklis, 2008, Bab 8/9; Ross, 2020, Bab 7.6)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kerugian kuadrat L(y, a) = (y − a)². Risiko bersyarat di X = x adalah R(a | x) = E[(Y − a)² | X = x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) kunci X = x; (2) minimalkan R(a|x) = E[(Y − μ(x) + μ(x) − a)² | X=x] = Var(Y|X=x) + (μ(x) − a)² terhadap skalar a; (3) peroleh a* = μ(x) = E[Y|X=x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peubah Y ∈ {0, 2, 5} given X=1 memiliki PMF (0,20; 0,50; 0,30) → μ(1)=2,50 dan Var(Y|1)=3,25. Jika seorang memprediksi a=2, MSE bersyaratnya = 3,25 + (2,50−2)² = 3,50. Jika memakai a=3, MSE bersyaratnya = 3,25 + 0,25 = 3,50. Minimum tepat di a*=2,50 dengan MSE = 3,25. Latihan: verifikasi angka 3,25 dengan menghitung langsung Σ (y − 2,50)² p(y|1).</p>
  <h4>Batas Cakupan</h4>
  <p>Optimisasi empiris berbasis sampel (minimisasi RSS dari data latih) berada pada cabang Statistika/Pembelajaran Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan formal bagi Bab 15B–E dan perbandingan kerugian alternatif Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap meminimalkan E[(Y − f(X))²] hanya memerlukan E[|Y|] < ∞; syarat wajibnya adalah E[Y²] < ∞.</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian f*(X) = E[Y | X] sebagai prediktor MMSE unik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dekomposisi MSE(f) = E[Var(Y|X)] + E[(E[Y|X] − f(X))²] secara global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan keoptimalan dan keunikan hampir pasti dari E[Y | X] sebagai prediktor MMSE.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti hilangnya suku silang 2·E[(Y − E[Y|X])(E[Y|X] − f(X))] = 0 via Adam's Law</li>
    <li>Dekomposisi MSE(f) = E[Var(Y|X)] + E[(E[Y|X] − f(X))²]</li>
    <li>MSE minimum tercapai tepat saat f(X) = E[Y | X] hampir pasti</li>
    <li>Nilai minimum tak terhindarkan: MMSE = E[Var(Y | X)]</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prediktor MMSE (Minimum Mean Squared Error): Ŷ_{MMSE} = E[Y | X]. Nilai galat minimumnya adalah MMSE = E[(Y − Ŷ_{MMSE})²] = E[Var(Y|X)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur bukti: (1) ekspansi kuadrat; (2) kondisikan suku silang pada X; (3) keluarkan faktor (E[Y|X] − f(X)) via Bab 8B; (4) gunakan E[Y − E[Y|X] | X] = 0; (5) simpulkan kedua suku tersisa non-negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel Bab 2B (p_X=(0,40; 0,60), E[Y|0]=2,35, E[Y|1]=2,00), prediktor MMSE adalah Ŷ = 2,35 − 0,35X dengan MMSE = E[Var(Y|X)] = 0,5710. Bandingkan dengan prediktor konstan f₀ = E[Y] = 2,14 yang memiliki MSE = Var(Y) = 0,6004. Latihan: hitung MSE dari aturan tebak f(X) = 2 untuk semua X dan tunjukkan selisihnya terhadap 0,5710.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian eksistensi proyeksi Hilbert umum (L²(Ω, ℱ, P)) diserahkan ke teori peluang tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Menghubungkan langsung ke Eve's Law (Bab 11A) dan sifat ortogonalitas (Bab 15D).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan MMSE = 0 ketika memakai E[Y | X]; MMSE = 0 hanya terjadi bila Var(Y | X) = 0 hampir pasti.</p>
  </details>
  <details>
  <summary><h3>C. Ketakbiasan dan sifat residu e = Y − E[Y | X]</h3></summary>
  <p><strong>Catatan:</strong> Mengkarakterisasi galat ramalan optimal e = Y − E[Y | X] sebagai komponen murni tak terduga oleh X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan sifat E[e | X] = 0, E[e] = 0, dan Var(e) = E[Var(Y | X)].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[e | X] = E[Y − E[Y|X] | X] = 0 hampir pasti (ketakbiasan bersyarat)</li>
    <li>E[e] = E[E[e | X]] = 0 (ketakbiasan global)</li>
    <li>Var(e) = E[e²] = E[Var(Y | X)]</li>
    <li>Kovariansi antara galat dan ramalan: Cov(e, E[Y|X]) = 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu proyeksi (galat ramalan): e := Y − E[Y | X].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pembuktian Cov(e, Ŷ) = 0: Cov(e, Ŷ) = E[eŶ] − E[e]E[Ŷ] = E[E[eŶ|X]] − 0 = E[Ŷ·E[e|X]] = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan contoh Bab 15B: Y ∈ {1,2,3}, untuk X=0 (Ŷ=2,35) galat e ∈ {−1,35; −0,35; 0,65} dengan peluang (0,15; 0,35; 0,50) → E[e|0] = −0,2025 − 0,1225 + 0,3250 = 0,0000! Untuk X=1 (Ŷ=2,00), E[e|1]=0,0000. Maka Var(Y) = Var(Ŷ) + Var(e) tepat berlaku (0,6004 = 0,0294 + 0,5710). Latihan: uji apakah e dan X independen (petunjuk: cek Var(e|X=0) vs Var(e|X=1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji diagnostik residu heteroskedastisitas/autokorelasi sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Mendasari konsep ortogonalitas Bab 15D dan dekomposisi Pythagoras di ruang L².</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan e independen terhadap X hanya karena E[e | X] = 0 dan Cov(e, X) = 0.</p>
  </details>
  <details>
  <summary><h3>D. Prinsip ortogonalitas E[h(X)(Y − E[Y|X])] = 0</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan E[Y | X] sebagai proyeksi ortogonal Y pada ruang seluruh fungsi dari X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan dan memanfaatkan prinsip ortogonalitas untuk memeriksa apakah suatu kandidat ramalan sudah optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti E[h(X)(Y − E[Y|X])] = E[h(X) E[Y − E[Y|X] | X]] = 0</li>
    <li>Teorema kebalikan diskrit: jika E[h(X)(Y − f(X))] = 0 untuk semua h, maka f(X) = E[Y|X]</li>
    <li>Analogi Pythagoras: E[Y²] = E[(E[Y|X])²] + E[(Y − E[Y|X])²]</li>
    <li>Penerapan cepat pada pengujian kesalahan fungsi ramalan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua peubah A, B ∈ L² disebut ortogonal (A ⊥_2 B) jika E[AB] = 0. Perhatikan ini berbeda dari independensi (A ⊥ B).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji keoptimalan kandidat f(X): pilih h(X) = I_{X=x} untuk tiap x ∈ S_X; jika E[I_{X=x}(Y − f(X))] = 0 untuk semua x, maka f(X) pasti identik dengan E[Y|X].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tim mengusulkan ramalan f(X) = X untuk X ∈ {−1, 0, 1} adil dan Y = X². Cek h(X)=X: E[X(X² − X)] = E[X³] − E[X²] = −2/3 ≠ 0. Artinya ramalan f(X)=X gagal uji ortogonalitas dan pasti bukan MMSE. Latihan: uji f(X)=X² dengan h(X)=I_{X=x} dan verifikasi seluruh hasil = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian proyeksi Riesz di ruang Hilbert kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Memberikan justifikasi geometris penuh atas Bab 15B dan 15E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan ortogonalitas (E[e·h(X)] = 0) dengan independensi stokastik.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan MSE: konstan, prediktor linier terbaik (BLP), dan MMSE</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara eksak tiga tingkat kecanggihan ramalan: tanpa X, fungsi linier a+bX, dan fungsi penuh E[Y|X].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MSE konstan, MSE BLP, dan MMSE serta menjelaskan selisih kedua kesenjangan tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prediktor konstan terbaik: f₀ = E[Y] dengan MSE = Var(Y)</li>
    <li>Prediktor linier terbaik (BLP): f_L(X) = E[Y] + [Cov(X,Y)/Var(X)](X − E[X]) dengan MSE = Var(Y)(1 − ρ²)</li>
    <li>Prediktor MMSE: f*(X) = E[Y|X] dengan MSE = Var(Y)(1 − η²)</li>
    <li>Urutan tak pernah terbalik: MMSE ≤ MSE(BLP) ≤ Var(Y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>BLP (Best Linear Predictor) meminimalkan E[(Y − (a + bX))²] khusus pada kelas fungsi linier; MMSE meminimalkan pada seluruh kelas fungsi f(X).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah perbandingan: (1) hitung Var(Y), ρ², dan η²; (2) hitung ketiga MSE; (3) tafsirkan Var(Y)·ρ² sebagai perbaikan linier dan Var(Y)·(η² − ρ²) sebagai perbaikan non-linier tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk X ∈ {−1, 0, 1} adil dan Y = X² (Var(Y)=2/9 ≈ 0,222): konstan memberi MSE=0,222; karena ρ=0, BLP sama dengan konstan (MSE=0,222); sedangkan MMSE=E[Y|X]=X² memberi MSE=0,000! Seluruh pengurangan 100% berasal dari kelengkungan non-linier. Latihan: buktikan bahwa jika X hanya bernilai biner {0, 1}, maka BLP selalu tepat sama dengan MMSE.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi parameter β₀, β₁ dari data sampel (OLS) merupakan cakupan cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Menyatukan seluruh materi Bab 11E, Bab 12, dan Bab 15 dalam satu hierarki ramalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap prediktor linier terbaik (BLP) selalu sama dengan E[Y | X] pada variabel non-biner.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Fungsi Kerugian Alternatif dan Prediktor Bersyarat</h2></summary>
<p><strong>Catatan:</strong> Tidak semua masalah nyata meminimalkan galat kuadrat. Bab ini menunjukkan bahwa mengubah fungsi kerugian mengubah prediktor bersyarat optimal dari rata-rata menjadi median, kuantil, atau modus.</p>
  <details>
  <summary><h3>A. Kerugian absolut (MAE) dan median bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa minimisasi E[|Y − f(X)|] menghasilkan median bersyarat Med(Y | X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung median bersyarat dari CDF bersyarat dan membandingkan nilainya terhadap E[Y | X] pada sebaran miring.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko absolut bersyarat E[|Y − a| | X = x]</li>
    <li>Bukti optimalitas: setiap bilangan m memenuhi P(Y ≤ m | x) ≥ 0,50 dan P(Y ≥ m | x) ≥ 0,50</li>
    <li>Penggunaan kuantil Q_{Y|X}(0,50 | x) dari Bab 3E</li>
    <li>Ketahanan median bersyarat terhadap nilai ekstrem (outlier) pada ekor distribusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian absolut L₁(y, a) = |y − a|. Risiko rata-rata disebut Mean Absolute Error (MAE).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) kunci x ∈ S_X; (2) susun CDF bersyarat F_{Y|X}(y|x); (3) tentukan interval atau titik m yang memenuhi F(m|x) ≥ 0,50 dan F(m⁻|x) ≤ 0,50; (4) evaluasi E[|Y − m| | X = x].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Biaya perbaikan Y | X=1 bernilai 10 (p=0,60), 20 (p=0,25), dan 100 (p=0,15). Maka E[Y|1] = 6 + 5 + 15 = 26. Sebaliknya, F(10|1)=0,60 ≥ 0,50 sehingga median bersyarat = 10. Cek MAE: di a=10, MAE = 0,25(10)+0,15(90)=16,00; di a=26, MAE = 0,60(16)+0,25(6)+0,15(74)=22,20. Jelas a=10 jauh lebih unggul untuk MAE! Latihan: cari semua median optimal bila p=(0,50; 0,30; 0,20).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pemrograman linier regresi kuantil sampel.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Menghubungkan langsung kuantil CDF Bab 3E ke optimisasi prediksi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata E[Y | X] secara refleks untuk meminimalkan kesalahan absolut pada distribusi menceng.</p>
  </details>
  <details>
  <summary><h3>B. Kerugian asimetris (pinball) dan masalah persediaan diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus biaya kelebihan stok (overage) dan kekurangan stok (underage) yang tidak simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rasio kritis q* = c_u / (c_u + c_o) dan memilih kuantil bersyarat optimal Q_{Y|X}(q* | x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi biaya: c_o(a − Y)⁺ + c_u(Y − a)⁺ untuk pesanan stok a dan permintaan Y</li>
    <li>Syarat optimalitas inkremental diskrit: F_{Y|X}(a* | x) ≥ q* dan F_{Y|X}(a* − 1 | x) < q*</li>
    <li>Rasio kritis q* = c_u / (c_u + c_o)</li>
    <li>Reduksi menjadi median saat c_u = c_o (q* = 0,50)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya kekurangan per unit c_u > 0 (underage cost); biaya kelebihan per unit c_o > 0 (overage cost); rasio kritis q* = c_u / (c_u + c_o) ∈ (0, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) identifikasi c_u dan c_o; (2) hitung q* = c_u/(c_u+c_o); (3) baca tabel CDF bersyarat F_{Y|X}(y|x); (4) pilih nilai a* terkecil sehingga F_{Y|X}(a*|x) ≥ q*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pedagang roti memesan a loyang saat akhir pekan (X=1) dengan permintaan Y ∈ {0,1,2,3,4} dan CDF (0,05; 0,20; 0,55; 0,85; 1,00) dari Bab 3E. Jika rugi sisa c_o = Rp10.000 dan laba hilang c_u = Rp30.000, maka q* = 30/(30+10) = 0,75. Nilai pertama dengan F ≥ 0,75 adalah a* = 3 loyang (F(2)=0,55 < 0,75 ≤ 0,85=F(3)). Latihan: tentukan a* jika biaya sisa naik menjadi c_o = Rp30.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Model persediaan multi-periode dengan pemesanan ulang stok (backorder) masuk cabang Riset Operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Digunakan kembali pada perhitungan nilai informasi dan stok optimal Bab 18 dan Bab 20E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih nilai a yang F(a|x) paling dekat dengan q* meskipun masih kurang dari q*.</p>
  </details>
  <details>
  <summary><h3>C. Kerugian 0-1 dan modus bersyarat (aturan Bayes)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prediktor klasifikasi diskrit terbaik ketika tujuan hanya memaksimalkan peluang tebakan tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa aturan tebak f*(x) = argmax_y p_{Y|X}(y | x) meminimalkan P(Y ≠ f(X)).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Risiko 0-1: E[I_{Y ≠ f(X)}] = 1 − Σ_x p_{Y|X}(f(x) | x) p_X(x)</li>
    <li>Optimalitas modus bersyarat (maximum a posteriori / MAP rule)</li>
    <li>Penanganan seri (tie-breaking) ketika dua kelas memiliki peluang bersyarat sama</li>
    <li>Perbandingan tingkat salah klasifikasi terhadap prediktor tebak acak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian 0-1: L₀₁(y, a) = 0 bila y = a, dan 1 bila y ≠ a. Laju kesalahan Bayes R* = 1 − E[max_y p_{Y|X}(y | X)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) untuk tiap x ∈ S_X, temukan nilai y dengan p_{Y|X}(y|x) terbesar; (2) tetapkan f*(x) sebagai nilai tersebut; (3) hitung laju salah R* = Σ_x (1 − max_y p_{Y|X}(y|x)) p_X(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal X ∈ {0, 1} dengan p_X(0)=0,40, p_X(1)=0,60 memprediksi kelas Y ∈ {A, B, C}. Untuk X=0: p_{Y|X}=(0,15; 0,35; 0,50) → f*(0)=C, galat lokal 0,50. Untuk X=1: p_{Y|X}=(0,30; 0,40; 0,30) → f*(1)=B, galat lokal 0,60. Risiko Bayes total R* = 0,40(0,50)+0,60(0,60) = 0,56 (akurasi maksimum 44%). Latihan: bandingkan dengan aturan tebak kelas tetap terbaik (C=0,38, akurasi 38%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma klasifikasi parametrik seperti Regresi Logistik atau SVM (cabang Ilmu Komputer/Statistika).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Menunjukkan kesatuan konsep prediksi: mean (kuadrat), median (absolut), kuantil (asimetris), modus (0-1).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan akurasi maksimum 1 − R* dengan 100% hanya karena memilih aturan optimal.</p>
  </details>
  <details>
  <summary><h3>D. Skor Brier untuk ramalan peluang biner</h3></summary>
  <p><strong>Catatan:</strong> Mengukur mutu ramalan probabilistik p̂(X) ∈ [0, 1] terhadap hasil biner aktual Y ∈ {0, 1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa skor Brier bersifat proper (terendah tepat saat p̂(X) = P(Y = 1 | X)).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi skor Brier: BS = E[(Y − p̂(X))²] untuk Y ∈ {0, 1}</li>
    <li>Identitas khusus biner: E[Y | X] = P(Y = 1 | X)</li>
    <li>Dekomposisi langsung dari Bab 15B: BS = E[p(X)(1−p(X))] + E[(p(X) − p̂(X))²]</li>
    <li>Pemisahan ketajaman (resolution) dan kalibrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah biner Y ∈ {0, 1} dengan peluang bersyarat sejati p(X) = P(Y = 1 | X) dan ramalan probabilistik p̂(X) ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung BS untuk ramalan sejati p(X) sebagai tolok ukur: BS_min = E[p(X)(1−p(X))]; (2) hitung BS untuk ramalan kandidat p̂(X); (3) selisih keduanya mengukur biaya kesalahan kalibrasi E[(p(X) − p̂(X))²].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peluang hujan sejati X=0 adalah 0,20 (p_X=0,50) dan X=1 adalah 0,80 (p_X=0,50). BS minimum = 0,50(0,16) + 0,50(0,16) = 0,160. Peramal yang terlalu yakin memprediksi p̂(0)=0,00 dan p̂(1)=1,00 menghasilkan BS = 0,160 + (0,20)² = 0,200 (lebih buruk daripada peramal sejati!). Latihan: hitung BS dari peramal konstan p̂ = 0,50.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan log-loss / cross-entropy secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Aplikasi langsung Bab 15B pada kejadian indikator biner.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menebak 0 atau 1 pasti selalu memberi skor Brier lebih baik daripada meramal peluang 0,20/0,80.</p>
  </details>
  <details>
  <summary><h3>E. Matriks pemilihan prediktor bersyarat sesuai biaya</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan keempat kriteria kerugian ke dalam satu panduan keputusan praktis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih prediktor bersyarat optimal yang tepat untuk deskripsi tujuan bisnis, rekayasa, atau ilmiah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerugian kuadrat → rata-rata bersyarat E[Y | X]</li>
    <li>Kerugian absolut → median bersyarat Med(Y | X)</li>
    <li>Kerugian asimetris c_u, c_o → kuantil bersyarat Q_{Y|X}(c_u/(c_u+c_o) | X)</li>
    <li>Kerugian klasifikasi 0-1 → modus bersyarat argmax_y p_{Y|X}(y | X)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemetaan fungsi kerugian L(y, a) ↦ prediktor bersyarat optimal f*(x) = argmin_a E[L(Y, a) | X = x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) rumuskan dampak finansial/operasional saat tebakan a terlalu tinggi vs terlalu rendah; (2) petakan ke L₂, L₁, pinball, atau L₀₁; (3) ambil besaran statistik bersyarat yang cocok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu sebaran Y | X=1 (0, 1, 5 dengan p=0,50; 0,30; 0,20) menghasilkan tiga rekomendasi berbeda: untuk L₀₁ (modus)=0; untuk L₁ (median)=0 (karena F(0)=0,50); untuk L₂ (mean)=0+0,30+1,00=1,30; dan untuk pinball q*=0,85 adalah 5! Latihan: susun rekomendasi untuk layanan ambulans (c_u jauh lebih besar daripada c_o) dibandingkan cetak brosur (c_o ≈ c_u).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fungsi utilitas risk-averse eksponensial/logaritmik (dibahas pada teori utilitas Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 9). Menjadi jembatan langsung dari bab prediksi (Bab 15–16) ke bab pengambilan keputusan (Bab 18).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan E[Y | X] sebagai satu-satunya angka ringkas tanpa mempertimbangkan asimetri biaya kesalahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pemodelan Hierarki Diskrit Dua Tahap dan Tabel Kelompok</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pemodelan generatif dua tahap dengan penyusunan tabel harapan serta varians per kelompok yang siap diaudit.</p>
  <details>
  <summary><h3>A. Spesifikasi model hierarki diskrit (Θ tahap-1, Y | Θ tahap-2)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan struktur parameter acak diskrit Θ pada tahap 1 yang mengatur distribusi pengamatan Y pada tahap 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun PMF bersama, marjinal, serta posterior p_{Θ|Y} pada model hierarki dua tahap diskrit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diagram ketergantungan Θ → Y (dan Θ → Y₁, Y₂ dengan Y₁ ⊥ Y₂ | Θ)</li>
    <li>Penggunaan prior p_Θ(θ) dan likelihood p_{Y|Θ}(y|θ)</li>
    <li>Hukum harapan dan varians total sebagai alat ringkas momen marjinal Y</li>
    <li>Kovariansi positif antar dua pengamatan ulang Y₁ dan Y₂ akibat Θ bersama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Peubah laten/parameter diskrit Θ ∈ S_Θ; pengamatan Y₁, Y₂ independen bersyarat terhadap Θ (exchangeability diskrit sederhana).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) tetapkan p_Θ(θ); (2) nyatakan p_{Y|Θ}(y|θ); (3) hitung E[Y] = E[E[Y|Θ]] dan Var(Y) = E[Var(Y|Θ)] + Var(E[Y|Θ]); (4) hitung Cov(Y₁, Y₂) = Var(E[Y|Θ]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin dipilih acak dari tipe baik (Θ=0, p=0,70, laju cacat μ=1, σ²=1) atau tua (Θ=1, p=0,30, laju cacat μ=5, σ²=5). Jumlah cacat hari 1 (Y₁) dan hari 2 (Y₂) independen given Θ. Maka E[Y₁] = 0,7(1)+0,3(5) = 2,20; E[Var(Y₁|Θ)] = 2,20; Var(E[Y₁|Θ]) = 0,7(0,3)(5−1)² = 3,36. Jadi Var(Y₁) = 5,56 dan Cov(Y₁,Y₂) = 3,36! Latihan: hitung Corr(Y₁, Y₂) (hasil: 3,36/5,56 ≈ 0,604).</p>
  <h4>Batas Cakupan</h4>
  <p>Model hierarki Bayesian kontinu (Beta-Binomial, Gamma-Poisson) dan inferensi MCMC berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.6). Menyatukan Bab 5 (Bayes), Bab 11 (Eve's Law), dan Bab 12E (independensi bersyarat).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua pengamatan berulang Y₁ dan Y₂ dari mesin yang sama tidak berkorelasi (Cov = 0).</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan tabel harapan dan varians per kelompok</h3></summary>
  <p><strong>Catatan:</strong> Merancang format tabel standar untuk mengaudit dekomposisi Adam's Law dan Eve's Law dari data/model kelompok diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi lengkap kolom bobot p_X(x), rata-rata μ_x, varians v_x, dan kontribusi kuadrat antar-kelompok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom wajib tabel: x, p_X(x), μ_x = E[Y|x], v_x = Var(Y|x), p_X(x)μ_x, p_X(x)v_x, p_X(x)(μ_x − μ)²</li>
    <li>Baris penjumlahan bawah untuk memverifikasi Σ p_X = 1, E[Y], W, B, dan Var(Y)</li>
    <li>Uji silang η² = B / (W + B)</li>
    <li>Deteksi cepat penyumbang terbesar terhadap variabilitas total</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Format tabel ringkasan kelompok (summary table): satu baris per x ∈ S_X, dilengkapi baris total terverifikasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan Σ p_X(x) = 1; (2) hitung E[Y] = Σ p_X(x)μ_x; (3) hitung W = Σ p_X(x)v_x; (4) hitung B = Σ p_X(x)(μ_x − E[Y])²; (5) laporkan Var(Y) = W + B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga cabang toko (x=1,2,3) memiliki bobot p_X=(0,50; 0,30; 0,20), rata-rata omzet μ_x=(20, 30, 50), dan varians v_x=(16, 25, 36). Didapat E[Y] = 10+9+10 = 29; W = 8+7,5+7,2 = 22,70; B = 0,50(−9)²+0,30(1)²+0,20(21)² = 40,5+0,3+88,2 = 129,00. Total Var(Y) = 151,70 (η² = 85,0%). Latihan: tambahkan baris toko ke-4 dan hitung ulang semua kolom.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan tabel tidak menggantikan pemeriksaan apakah PMF dasar masing-masing kelompok sah.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.6). Menjadi templat kerja utama pada studi kasus Bab 20D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan (μ_x − μ)² dengan bobot p_X(x) saat mengisi kolom B.</p>
  </details>
  <details>
  <summary><h3>C. Penggabungan kelompok tidak seimbang dengan bobot marjinal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan risiko bias ketika dua atau lebih subpopulasi digabungkan memakai rata-rata aritmetika polos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rata-rata dan varians gabungan eksak saat menggabungkan dua kelompok berukuran tidak sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus rata-rata gabungan μ = w₁μ₁ + w₂μ₂ dengan w₁ + w₂ = 1</li>
    <li>Rumus varians gabungan Var = w₁v₁ + w₂v₂ + w₁w₂(μ₁ − μ₂)²</li>
    <li>Bukti identitas B = w₁w₂(μ₁ − μ₂)² untuk kasus biner</li>
    <li>Perbandingan langsung terhadap rata-rata polos (μ₁+μ₂)/2</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua kelompok saling lepas dengan bobot w₁ = p_X(0) dan w₂ = p_X(1) = 1 − w₁.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) periksa bobot w₁ dan w₂; (2) hitung μ gabungan berbobot; (3) tambahkan suku jarak kuadrat w₁w₂(μ₁ − μ₂)² ke rata-rata varians berbobot.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gudang utama (w₁=0,90) memiliki waktu kirim rata-rata μ₁=2 hari, v₁=0,50; gudang terpencil (w₂=0,10) memiliki μ₂=8 hari, v₂=4,00. Rata-rata gabungan = 0,90(2)+0,10(8) = 2,60 hari (bukan 5,00!). Varians gabungan = 0,90(0,50)+0,10(4,00)+0,90(0,10)(2−8)² = 0,45+0,40+3,24 = 4,09. Latihan: periksa pada nilai w₁ berapakah suku antar-kelompok w₁w₂(μ₁−μ₂)² mencapai maksimum.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk penggabungan kelompok saling lepas (partisi); tidak berlaku bila anggota kelompok tumpang tindih.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.6). Kasus khusus dua kelompok dari Bab 17B dan pengantar ke Bab 17D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata gabungan dengan (μ₁+μ₂)/2 dan varians gabungan dengan (v₁+v₂)/2.</p>
  </details>
  <details>
  <summary><h3>D. Efek Simpson pada ekspektasi bersyarat</h3></summary>
  <p><strong>Catatan:</strong> Memperluas paradoks Simpson dari peluang biner (Bab 4D) menjadi pembalikan urutan nilai harapan bersyarat E[Y | X = x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun dan mendiagnosis pembalikan E[Y|X=1,Z=z] > E[Y|X=0,Z=z] menjadi E[Y|X=1] < E[Y|X=0].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>E[Y | X = x] = Σ_z E[Y | X = x, Z = z] P(Z = z | X = x)</li>
    <li>Pengaruh distribusi bersyarat perancu P(Z | X = x) yang timpang</li>
    <li>Evaluasi per lapisan Z sebagai langkah pencegahan keputusan keliru</li>
    <li>Perbedaan rata-rata terbobot aktual vs standardisasi bobot P(Z = z)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek Simpson pada rata-rata: E[Y|X=1,Z=z] > E[Y|X=0,Z=z] untuk semua z ∈ S_Z, namun E[Y|X=1] < E[Y|X=0].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) tampilkan E[Y|X,Z] per lapisan z; (2) tampilkan tabel bobot P(Z|X); (3) hitung ekspektasi terstandarisasi memakai bobot marjinal tetap P(Z=z) untuk pembandingan yang adil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Metode ajar X=1 unggul di kelas dasar Z=0 (82 vs 80) dan unggul di kelas lanjutan Z=1 (62 vs 60). Namun X=1 diterapkan pada 75% kelas lanjutan sehingga E[Y|X=1] = 0,25(82)+0,75(62) = 67,0. X=0 hanya diterapkan pada 25% kelas lanjutan sehingga E[Y|X=0] = 0,75(80)+0,25(60) = 75,0. Pada bobot standar 50:50, X=1 unggul (72 vs 70)! Latihan: hitung ambang p(Z=1|X=1) pembalik arah.</p>
  <h4>Batas Cakupan</h4>
  <p>Penentuan apakah harus melakukan stratifikasi dalam kebijakan nyata membutuhkan analisis kausal yang berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.6). Melengkapi Bab 4D dengan bahasa ekspektasi Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghukum metode X=1 hanya karena skor agregat E[Y|X=1] lebih rendah tanpa mengecek bobot kesulitan Z.</p>
  </details>
  <details>
  <summary><h3>E. Perancangan pohon peluang numerik terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur penggambaran dan pengecekan pohon peluang dua hingga tiga tahap beserta tabel nilai daun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah cerita hierarki menjadi pohon berlabel, menghitung nilai harapan jalur, dan mengaudit jumlah peluang daun = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pelabelan cabang tahap 1 (p_X) dan cabang tahap 2 (p_{Y|X})</li>
    <li>Pencantuman peluang daun p_{X,Y} = p_X · p_{Y|X} dan nilai fungsi hasil g(x, y)</li>
    <li>Uji jumlah cabang keluar setiap simpul = 1,00 dan jumlah seluruh daun = 1,00</li>
    <li>Ekstraksi cepat E[g(X,Y)] = Σ daun (p_{daun} · g_{daun})</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon peluang berakar dengan simpul dalam mewakili variabel tahap awal dan simpul daun mewakili realisasi lengkap ω = (x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan urutan kronologis atau bersyarat jelas; (2) isi peluang bersyarat di tiap cabang; (3) kalikan sepanjang jalur ke daun; (4) verifikasi total peluang semua daun = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pohon 2 tahap: cuaca X ∈ {cerah 0,60; hujan 0,40}; hasil panen Y ∈ {tinggi, rendah} dengan p_{Y|X}(tinggi|cerah)=0,80 dan p_{Y|X}(tinggi|hujan)=0,30. Peluang 4 daun: (cerah,tinggi)=0,48; (cerah,rendah)=0,12; (hujan,tinggi)=0,12; (hujan,rendah)=0,28. Total = 1,00. Bila laba=(100, 40, 60, 10), ekspektasi laba = 48 + 4,8 + 7,2 + 2,8 = 62,80. Latihan: balikkan pohon menjadi tahap Y dulu baru X|Y memakai Bayes.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram pengaruh keputusan berskala besar atau perangkat lunak komersial.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 9.6). Menyiapkan langsung struktur pohon keputusan Bab 18 dan studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan peluang marjinal p_Y(y) pada cabang tahap kedua alih-alih peluang bersyarat p_{Y|X}(y|x).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Nilai Informasi dan Pengambilan Keputusan Bersyarat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan peluang dan harapan bersyarat menjadi tindakan nyata: memilih aksi optimal a* sebelum dan sesudah informasi tersedia, serta menghitung harga maksimum yang layak dibayar untuk informasi tersebut.</p>
  <details>
  <summary><h3>A. Pohon keputusan diskrit dan maksimisasi ekspektasi hasil</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pilihan aksi a ∈ A untuk memaksimalkan nilai harapan imbalan U(a, Θ) di bawah ketidakpastian keadaan Θ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai setiap cabang keputusan dan memilih aksi terbaik tanpa informasi tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan aksi A, keadaan alam diskrit Θ dengan prior p_Θ(θ), fungsi imbalan U(a, θ)</li>
    <li>Nilai keputusan tanpa informasi: EV* = max_{a ∈ A} E[U(a, Θ)]</li>
    <li>Konvensi simpul persegi (keputusan) vs simpul lingkaran (acak)</li>
    <li>Pemisahan keputusan netral risiko (maks E[U]) dari preferensi penghindaran risiko</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai ekspektasi maksimum sebelum informasi: EV* = max_{a ∈ A} Σ_{θ ∈ S_Θ} U(a, θ) p_Θ(θ).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) susun matriks imbalan U(a, θ); (2) hitung E[U(a, Θ)] untuk setiap baris aksi a; (3) pilih aksi a₀* dengan ekspektasi tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Petani memilih tanam padi (a₁) atau jagung (a₂) dengan cuaca cerah (θ₁, p=0,60) atau hujan lebat (θ₂, p=0,40). Imbalan (juta Rp): U(a₁, θ₁)=100, U(a₁, θ₂)=20; U(a₂, θ₁)=65, U(a₂, θ₂)=55. Maka E[U(a₁)]=0,6(100)+0,4(20)=68; E[U(a₂)]=0,6(65)+0,4(55)=61. Pilihan awal optimal: a₀* = a₁ dengan EV* = 68 juta Rp. Latihan: cari prior p(θ₁) titik impas antara padi dan jagung.</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi utilitas cekung (risk aversion / teori prospek) tidak dikaji mendalam; fokus pada ekspektasi imbalan standar.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 8). Menjadi tolok ukur utama untuk menghitung EVPI (Bab 18B) dan EVSI (Bab 18C).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih aksi berdasarkan imbalan terbaik satu skenario (max-max) alih-alih nilai harapan berbobot prior.</p>
  </details>
  <details>
  <summary><h3>B. Nilai ekspektasi informasi sempurna (EVPI)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur batas atas absolut berapa pun harga yang pantas dibayar untuk mengetahui keadaan Θ dengan kepastian 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung EVwPI, EVPI, dan membuktikan sifat non-negativitas E[max_a U(a, Θ)] ≥ max_a E[U(a, Θ)].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>EVwPI (dengan informasi sempurna) = E_Θ[ max_{a ∈ A} U(a, Θ) ]</li>
    <li>EVPI = EVwPI − EV*</li>
    <li>Bukti EVPI ≥ 0 (menukar max dan E tidak pernah menurunkan nilai)</li>
    <li>Kesetaraan EVPI dengan ekspektasi penyesalan minimum (EOL)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EVPI = E[max_a U(a, Θ)] − max_a E[U(a, Θ)]. Nilai ini selalu ≥ 0 dan satuannya sama dengan U.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) untuk tiap kolom θ, pilih nilai imbalan tertinggi max_a U(a, θ); (2) hitung rata-rata berbobot p_Θ(θ) untuk memperoleh EVwPI; (3) kurangkan EV* dari EVwPI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari contoh Bab 18A: jika θ₁ terjadi, pilih padi (100); jika θ₂ terjadi, pilih jagung (55). Maka EVwPI = 0,60(100) + 0,40(55) = 60 + 22 = 82 juta Rp. Oleh sebab itu, EVPI = 82 − 68 = 14 juta Rp. Artinya, ramalan cuaca seakurat apa pun tidak pernah layak dibeli di atas Rp14 juta. Latihan: tunjukkan EVPI = 0 jika a₁ selalu mendominasi a₂ pada setiap θ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nilai informasi untuk permainan strategis multi-pemain (cakupan cabang Matematika Terapan).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 8). Memakai ketidaksamaan Jensen untuk operator cembung max(·) (Bab 8D) dan menjadi batas atas EVSI (Bab 18C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan EV* dari EVwPI lalu menambahkan biaya informasi ke EVPI alih-alih membandingkannya.</p>
  </details>
  <details>
  <summary><h3>C. Nilai ekspektasi informasi sampel (EVSI) dari sinyal diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung manfaat ekonomi dari sinyal prakiraan Y yang tidak sempurna (berpeluang salah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung EVwSI melalui pembaruan Bayes dan memeriksa batas 0 ≤ EVSI ≤ EVPI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: hitung peluang sinyal marjinal p_Y(y) dan posterior p_{Θ|Y}(θ|y) via Bayes (Bab 5A)</li>
    <li>Langkah 2: untuk tiap sinyal y, pilih aksi optimal a*(y) = argmax_a E[U(a, Θ) | Y = y]</li>
    <li>Langkah 3: EVwSI = Σ_y p_Y(y) max_a E[U(a, Θ) | Y = y]</li>
    <li>EVSI = EVwSI − EV* dan efisiensi informasi η_info = EVSI / EVPI</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>EVSI mengukur peningkatan ekspektasi hasil akibat pengamatan sinyal Y sebelum biaya pembelian sinyal dikurangkan. Net Gain (ENGS) = EVSI − biaya sinyal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bangun tabel p_Θ × p_{Y|Θ}; (2) hitung p_Y(y) dan p_{Θ|Y}(θ|y); (3) hitung nilai terbaik di dalam tiap sinyal; (4) rata-ratakan dengan p_Y(y) lalu kurangi EV*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 18A, sinyal BMKG Y ∈ {C=cerah, H=hujan} punya p_{Y|Θ}(C|θ₁)=0,80 dan p_{Y|Θ}(H|θ₂)=0,75. Maka p_{Θ,Y}: (θ₁,C)=0,48; (θ₁,H)=0,12; (θ₂,C)=0,10; (θ₂,H)=0,30. Jadi p_Y(C)=0,58, p_Y(H)=0,42. Saat Y=C, posterior θ₁=48/58, θ₂=10/58 → padi=(4800+200)/58=5000/58≈86,21 vs jagung=(3120+550)/58=3670/58≈63,28 (pilih padi!). Saat Y=H, posterior θ₁=12/42, θ₂=30/42 → padi=(1200+600)/42=1800/42≈42,86 vs jagung=(780+1650)/42=2430/42≈57,86 (pilih jagung!). Maka EVwSI = (5000 + 2430)/100 = 74,30 juta Rp, sehingga EVSI = 74,30 − 68 = 6,30 juta Rp (efisiensi 6,30/14 = 45%). Latihan: bila biaya sinyal Rp4 juta, apakah layak dibeli?</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan ukuran sampel optimal n pada percobaan Binomial/Normal dibahas dalam cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 8). Menerapkan penuh Bab 5A (Bayes) dan Bab 9A (Adam's Law) dalam satu keputusan kuantitatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung EVSI menggunakan prior lama p_Θ tanpa memperbarui menjadi posterior p_{Θ|Y} setelah sinyal Y diamati.</p>
  </details>
  <details>
  <summary><h3>D. Kapan sebuah sinyal bernilai nol (EVSI = 0)?</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sinyal yang informatif secara statistik tetap dapat memiliki nilai ekonomi nol bila tidak pernah mengubah pilihan aksi optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah a*(y) sama dengan a₀* untuk seluruh nilai sinyal y ∈ S_Y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti jika a*(y) = a₀* untuk semua y ∈ S_Y, maka EVwSI = EV* ⇒ EVSI = 0</li>
    <li>Penggunaan Adam's Law: Σ_y p_Y(y) E[U(a₀*, Θ) | Y = y] = E[U(a₀*, Θ)]</li>
    <li>Interpretasi: informasi hanya bernilai bila sanggup mengubah keputusan</li>
    <li>Analisis ambang akurasi sinyal minimum agar sinyal mulai mengubah aksi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal tak berguna secara keputusan (decision-irrelevant signal): terdapat aksi tunggal a₀* yang tetap optimal pada seluruh realisasi y ∈ S_Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah cek cepat: (1) cek apakah setiap sinyal y menghasilkan a*(y) = a₀*; (2) jika semua sama, langsung simpulkan EVSI = 0 tanpa perlu menghitung pembobotan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan pada contoh Bab 18C, sinyal cuaca sangat lemah: p_{Y|Θ}(C|θ₁)=0,55 dan p_{Y|Θ}(H|θ₂)=0,55. Titik impas padi vs jagung dari Bab 18A diperoleh dari 100p + 20(1−p) = 65p + 55(1−p) ⇒ 80p + 20 = 10p + 55 ⇒ 70p = 35 ⇒ p(θ₁) = 0,50. Saat Y = H: p_{Θ|Y}(θ₁|H) = 0,6(0,45)/(0,6×0,45 + 0,4×0,55) = 0,27/0,49 ≈ 0,551 > 0,50. Karena posterior masih di atas 0,50, petani tetap memilih padi bahkan saat sinyal bilang hujan! Akibatnya EVSI = 0. Latihan: cari akurasi sinyal minimum q agar EVSI > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konsep entropi/informasi bersama Shannon (bidang Ilmu Komputer/Teori Informasi).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 8). Menghubungkan sensitivitas posterior Bab 5E dengan nilai ekonomi nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap sinyal berakurasi > 50% pasti memiliki EVSI positif.</p>
  </details>
  <details>
  <summary><h3>E. Analisis sensitivitas keputusan terhadap prior</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang prior di mana suatu aksi atau sinyal tetap optimal secara ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung interval prior [p_L, p_U] tempat sinyal Y benar-benar bernilai positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan garis linear E[U(a, Θ)] sebagai fungsi dari prior p = P(θ₁)</li>
    <li>Penentuan titik impas prior p* di mana kedua aksi memiliki ekspektasi sama</li>
    <li>Evaluasi grafik EVPI(p) berbentuk segitiga dengan puncak tepat di p*</li>
    <li>Evaluasi rentang p tempat EVSI(p) > 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi nilai informasi sempurna EVPI(p) adalah fungsi kontinu non-negatif dari prior p ∈ [0, 1] dengan nilai 0 di p = 0 dan p = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tuliskan E[U(a₁)] dan E[U(a₂)] sebagai garis linier dalam p; (2) temukan titik potong p*; (3) hitung EVPI maksimum tepat di p = p*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 18A, E[U(a₁)] = 80p + 20 dan E[U(a₂)] = 10p + 55. Titik potong tepat di p* = 0,50 dengan EV* = 60. Di p=0,50, EVwPI = 0,50(100)+0,50(55) = 77,50 sehingga EVPI mencapai puncak 17,50 juta Rp. Bila p=0,60 (contoh Bab 18B), EVPI turun menjadi 14 juta Rp. Latihan: tentukan rentang p agar sinyal akurasi 0,80/0,75 pada Bab 18C memiliki EVSI > 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk tiga atau lebih keadaan Θ, analisis sensitivitas dilakukan pada simpleks 2D atau perpotongan bidang hiper.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Bertsekas &amp; Tsitsiklis (2008, Bab 8). Menyiapkan analisis sensitivitas studi kasus panen Bab 20F.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar biaya riset pasar yang sama besar ketika keyakinan prior sudah sangat tinggi (p ≈ 0,98).</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Jebakan Konseptual dan Verifikasi Komputasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun empat kekeliruan paling sering terjadi pada manipulasi peluang dan harapan bersyarat diskrit beserta protokol verifikasi numerik mandiri.</p>
  <details>
  <summary><h3>A. Kekeliruan membalik arah P(A | B) dan P(B | A)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola salah tafsir 'kekeliruan jaksa' (prosecutor's fallacy) dan kesalahan base rate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi pembalikan arah pengondisian dalam soal cerita maupun pembuktian aljabar dan memperbaikinya lewat Bayes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi rasio P(A|B) / P(B|A) = P(A) / P(B)</li>
    <li>Alasan kedua angka hanya sama bila P(A) = P(B)</li>
    <li>Contoh kesalahan nyata pada peringatan dini, uji mutu, dan bukti probabilistik</li>
    <li>Daftar periksa kalimat bahasa Indonesia: 'jika/diketahui/bila' selalu ditaruh di kanan garis tegak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan transposisi bersyarat (confusion of the inverse): menganggap P(X = x | Y = y) = P(Y = y | X = x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah koreksi: (1) terjemahkan kalimat soal menjadi dua kejadian terpisah; (2) letakkan kejadian yang 'sudah diketahui' di sisi kanan '|'; (3) bila arah yang tersedia terbalik, wajib gunakan teorema Bayes dengan menyertakan prior P(X) dan peluang total P(Y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Peluang sebuah komponen rusak (X=1) adalah 0,02. Uji layar menunjukkan alarm menyala (Y=1) pada 90% komponen rusak, namun juga pada 5% komponen baik. Menyamakan P(rusak|alarm) = 90% mengabaikan fakta P(rusak)=0,02 ≠ P(alarm)=0,067. Melalui Bayes: P(rusak|alarm) = (0,02×0,90)/0,067 ≈ 0,269. Latihan: periksa kembali pernyataan media/laporan yang menyamakan sensitivitas dengan nilai prediksi positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas implikasi hukum peradilan secara yuridis.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2.8 &amp; 9). Mengingatkan kembali Bab 5A & 5D dalam format audit cepat.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan besarnya laju dasar (base rate) P(X) saat menafsirkan sinyal akurat.</p>
  </details>
  <details>
  <summary><h3>B. Jebakan menganggap E[Y | X] sebagai bilangan konstan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan tipe objek yang membuat manipulasi aljabar seperti Var(E[Y|X]) = 0 selalu salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan operasi yang menghasilkan skalar dari operasi yang menghasilkan peubah acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji konsistensi tipe: E[Y|X=x] (bilangan), E[Y|X] (peubah acak), E[E[Y|X]] (bilangan)</li>
    <li>Mengapa Var(E[Y|X]) umumnya > 0 dan bukan 0</li>
    <li>Kesalahan umum menulis E[X · E[Y|X]] = E[X] · E[Y|X]</li>
    <li>Kapan kebetulan E[Y|X] benar-benar konstan (Bab 8C & 11D)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan kategori objek (type error): menerapkan aturan konstanta pada variabel acak W = E[Y|X].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemeriksaan: (1) lingkari seluruh variabel yang berada di sebelah kanan '|'; (2) bila masih ada huruf kapital bebas di luar tanda E[·] terluar, hasilnya masih variabel acak; (3) jika suatu langkah menyederhanakan ekspresi peubah acak menjadi angka tanpa mengambil E luar, tandai sebagai kesalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan E[Y|X] = 3X + 1 dengan Var(X) = 2. Seorang penulis menulis E[X · E[Y|X]] = E[X] · E[Y|X], lalu bingung mengapa ruas kiri skalar dan ruas kanan peubah acak. Perbaikan yang benar: E[X(3X+1)] = 3E[X²] + E[X]. Bila E[X]=1, maka E[X²]=3, sehingga hasilnya 3(3)+1 = 10. Latihan: perbaiki tiga baris manipulasi bersyarat cacat tipe.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji disiplin notasi dalam lingkup buku diskrit ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2.8 &amp; 9). Menegaskan ulang disiplin notasi Bab 7B & 7D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik keluar E[Y|X] ke luar tanda ekspektasi tak bersyarat E[·].</p>
  </details>
  <details>
  <summary><h3>C. Jebakan rata-rata tak berbobot (unweighted average fallacy)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan besarnya distorsi angka ketika kelompok dengan ukuran p_X(x) timpang dirata-ratakan secara polos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkuantifikasi bias akibat mengganti Σ p_X(x)μ_x dengan (1/k) Σ μ_x.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus bias = Σ_x (p_X(x) − 1/k) μ_x = k · Cov_{seragam}(p_X, μ)</li>
    <li>Kondisi tanpa bias: p_X(x) seragam 1/k atau μ_x konstan</li>
    <li>Dampak nyata pada penggabungan nilai kelas, laju cacat pabrik, atau waktu layanan</li>
    <li>Langkah pembuktian cepat menggunakan batas min/max</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata tak berbobot μ̄_polos = (1/k) Σ_{x∈S_X} μ_x dengan k = |S_X|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) periksa apakah bobot p_X(x) semuanya sama 1/k; (2) jika tidak sama, tandai penggunaan rata-rata polos sebagai salah; (3) hitung ulang memakai bobot sejati p_X(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua lini produksi memproduksi 95% (lini A, laju cacat 0,01) dan 5% (lini B, laju cacat 0,21). Rata-rata polos memberi (0,01+0,21)/2 = 0,11 (bias +0,09!), padahal laju cacat sebenarnya adalah 0,95(0,01) + 0,05(0,21) = 0,020 (hanya 2%). Latihan: hitung bias jika proporsi berubah menjadi 70%:30%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik pembobotan survei statistik (post-stratification).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2.8 &amp; 9). Menghubungkan kembali Bab 6C, Bab 9A, dan Bab 17C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran populasi masing-masing cabang dapat diabaikan selama nilai rata-rata setiap cabang diketahui.</p>
  </details>
  <details>
  <summary><h3>D. Jebakan mengabaikan suku antar-kelompok pada varians</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kembali kesalahan mengganti Var(Y) dengan E[Var(Y|X)] dalam analisis risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur seberapa parah risiko diremehkan bila suku Var(E[Y|X]) dibuang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio peremehan risiko = E[Var(Y|X)] / Var(Y) = 1 − η²</li>
    <li>Semakin tinggi η², semakin fatal kesalahan membuang suku antar-kelompok</li>
    <li>Contoh nyata pada total klaim/pesanan majemuk S = Σ_{i=1}^N X_i</li>
    <li>Pemeriksaan ulang satuan kuadrat pada kedua suku Eve's Law</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kehilangan varians = Var(E[Y|X]) = η² · Var(Y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit: (1) hitung W = E[Var(Y|X)] dan B = Var(E[Y|X]); (2) periksa porsi B/(W+B); (3) pastikan tidak ada perhitungan varians gabungan yang melupakan suku B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada model majemuk Bab 14D, W = 0,2640 dan B = 0,9604, sehingga Var(S) = 1,2244 (σ_S ≈ 1,107). Jika seseorang hanya memakai √W = √0,2640 ≈ 0,514, ia meremehkan simpangan baku lebih dari setengahnya! Latihan: hitung seberapa besar persentase kerugian informasi varians pada toko 3 cabang Bab 17B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas propagasi ralat eksperimental fisika.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2.8 &amp; 9). Menutup rangkaian kehati-hatian momen orde kedua (Bab 10–14).</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan rata-rata varians per skenario sebagai varians keseluruhan sistem.</p>
  </details>
  <details>
  <summary><h3>E. Protokol verifikasi numerik dengan Python/Monte Carlo terbatas</h3></summary>
  <p><strong>Catatan:</strong> Memberikan alur kerja praktis untuk memeriksa ulang seluruh perhitungan analitis bersyarat dengan kode singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang uji eksak matriks dan uji simulasi Monte Carlo terbatas untuk memverifikasi Adam's Law, Eve's Law, dan Bayes.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi eksak (numerik langsung atas array PMF bersama p_{X,Y})</li>
    <li>Simulasi N_sim = 100.000 sampel berpasangan (X, Y) untuk mengonfirmasi rumus teoretis</li>
    <li>Ambang toleransi: eksak ≤ 10⁻¹², Monte Carlo selaras dalam ±3 galat baku</li>
    <li>Manfaat menemukan bug tanda, pembulatan, atau dukungan terlewat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat baku Monte Carlo rata-rata: SE = σ / √N_sim. Dengan N_sim = 100.000, SE ≈ σ / 316.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi 4 langkah: (1) representasikan p_{X,Y} sebagai matriks numpy atau daftar tupel; (2) hitung E[Y], Var(Y), E[E[Y|X]], E[Var(Y|X)], dan Var(E[Y|X]) secara eksak; (3) periksa selisih |LHS − RHS| < 10⁻¹²; (4) jika model sangat rumit, jalankan simulasi berulang dengan seed tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh Bab 2B, matriks P = [[0,06; 0,14; 0,20], [0,18; 0,24; 0,18]] dan dukungan Y = [1, 2, 3]. Skrip verifikasi mencetak: p_X = [0,40; 0,60], g = [2,35; 2,00], v = [0,5275; 0,6000], W = 0,5710, B = 0,0294, W+B = 0,6004, Var(Y) = 0,6004. Selisih eksak = 0,000000000000. Latihan: tuliskan alur verifikasi numerik yang sama untuk jumlah acak majemuk Bab 14A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik MCMC, bootstrapping inferensial, atau komputasi paralel GPU.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Blitzstein &amp; Hwang (2019, Bab 2.8 &amp; 9). Digunakan langsung sebagai penutup verifikasi studi kasus Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap simulasi Monte Carlo N_sim = 100 sudah cukup untuk memverifikasi ketepatan 4 angka desimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Terpadu: Peramalan Panen dan Permintaan Dua Cuaca</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat buku — PMF bersama-bersyarat, Bayes, Adam's Law, Eve's Law, prediksi MMSE, kuantil asimetris, dan EVSI — dalam satu studi kasus pertanian-distribusi yang utuh dan terverifikasi secara numerik.</p>
  <details>
  <summary><h3>A. Spesifikasi ruang sampel cuaca, panen, dan sinyal prakiraan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan seluruh variabel acak diskrit studi kasus beserta prior dan batas asumsi modelnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan model tiga peubah (W cuaca, Y hasil panen, S sinyal prakiraan) secara formal dan lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peubah cuaca W ∈ {0=kering, 1=basah} dengan prior p_W(0)=0,40, p_W(1)=0,60</li>
    <li>Peubah hasil panen Y ∈ {2, 4, 6} (ton/hektar) dengan PMF bersyarat p_{Y|W}(y|w)</li>
    <li>Peubah sinyal prakiraan S ∈ {K=kering, B=basah} dengan akurasi p_{S|W}</li>
    <li>Asumsi independensi bersyarat Y ⊥ S | W (prakiraan hanya memantau cuaca, tidak melihat kondisi tanah lokal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Triple diskrit (W, Y, S). Dukungan gabungan memuat 2 × 3 × 2 = 12 titik sampel. Asumsi inti: p_{Y,S|W}(y,s|w) = p_{Y|W}(y|w) p_{S|W}(s|w).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Spesifikasi parameter: p_{Y|W}(·|0) = (0,50; 0,40; 0,10) dan p_{Y|W}(·|1) = (0,10; 0,30; 0,60). Akurasi sinyal: p_{S|W}(K|0) = 0,80 (salah 0,20) dan p_{S|W}(B|1) = 0,75 (salah 0,25).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari spesifikasi ini, panen tinggi (6 ton) berpeluang 60% saat musim basah tetapi hanya 10% saat musim kering. Dengan asumsi Y ⊥ S | W, sinyal S tidak mengandung informasi tambahan di luar cuaca W. Latihan: gambarkan pohon peluang tiga tahap lengkap dengan 12 daun dan periksa jumlah peluang seluruh daun = 1,000.</p>
  <h4>Batas Cakupan</h4>
  <p>Model disederhanakan ke dua rezim cuaca dan tiga tingkat panen diskrit; data curah hujan kontinu berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5–7.6). Mengintegrasikan definisi pemodelan Bab 2C, Bab 4B, dan Bab 17E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan Y ⊥ S secara marjinal padahal keduanya terhubung kuat melalui W.</p>
  </details>
  <details>
  <summary><h3>B. Penyusunan PMF bersama, marjinal, dan uji konsistensi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tabel distribusi penuh p_{W,Y}, marjinal p_Y, serta memverifikasi keempat syarat konsistensi PMF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan p_{W,Y}(w,y), p_Y(y), dan p_S(s) serta memastikan seluruh jumlah baris dan kolom tepat 1,000.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perkalian p_{W,Y}(w,y) = p_{Y|W}(y|w)p_W(w)</li>
    <li>Marjinalisasi p_Y(y) = Σ_w p_{W,Y}(w,y)</li>
    <li>Marjinalisasi sinyal p_S(s) = Σ_w p_{S|W}(s|w)p_W(w)</li>
    <li>Pengecekan residual normalisasi r = 0,000</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel PMF bersama 2×3 atas (W, Y) dan marjinal atas S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) isi baris W=0 dengan mengalikan 0,40 × (0,50; 0,40; 0,10); (2) isi baris W=1 dengan mengalikan 0,60 × (0,10; 0,30; 0,60); (3) jumlahkan kolom untuk p_Y; (4) hitung p_S(K) dan p_S(B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hasil eksak p_{W,Y}: baris W=0 adalah (0,20; 0,16; 0,04) [total 0,40]; baris W=1 adalah (0,06; 0,18; 0,36) [total 0,60]. Maka marjinal p_Y = (0,26; 0,34; 0,40) [total 1,00]. Untuk sinyal: p_S(K) = 0,40(0,80)+0,60(0,25) = 0,32+0,15 = 0,47; p_S(B) = 0,40(0,20)+0,60(0,75) = 0,08+0,45 = 0,53 [total 1,00]. Latihan: verifikasi peluang tiga arah p_{W,Y,S}(1,6,B) = 0,27.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup estimasi matriks transisi dari data deret waktu historis.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5–7.6). Menerapkan secara penuh protokol Bab 2B dan Bab 2F.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan p_S menjadi 0,50 dan 0,50 sehingga melanggar konsistensi Bayes pada subbab berikutnya.</p>
  </details>
  <details>
  <summary><h3>C. Pembaruan Bayes cuaca dan distribusi panen setelah sinyal S</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posterior p_{W|S}(w|s) lalu menurunkan distribusi panen prediktif p_{Y|S}(y|s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan teorema Bayes dan hukum peluang total untuk memperoleh PMF panen setelah sinyal diterima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Posterior p_{W|S}(0|K) = 0,32/0,47 dan p_{W|S}(1|K) = 0,15/0,47</li>
    <li>Posterior p_{W|S}(0|B) = 0,08/0,53 dan p_{W|S}(1|B) = 0,45/0,53</li>
    <li>Distribusi prediktif p_{Y|S}(y|s) = Σ_w p_{Y|W}(y|w) p_{W|S}(w|s)</li>
    <li>Perbandingan pergeseran CDF prediktif terhadap CDF awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Distribusi prediktif posterior p_{Y|S}(y | s) merupakan rata-rata terbobot dari p_{Y|W}(·|w) memakai bobot posterior p_{W|S}(w|s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung posterior cuaca p_{W|S}; (2) kalikan matriks transisi p_{Y|W} dengan vektor posterior; (3) periksa jumlah probabilitas p_{Y|S}(·|s) = 1 untuk kedua sinyal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat S=K: p_{W|S}=(32/47; 15/47) ≈ (0,681; 0,319). Prediktif p_{Y|S}(·|K): Y=2 → (32×0,50 + 15×0,10)/47 = 17,5/47 ≈ 0,372; Y=4 → (12,8+4,5)/47 = 17,3/47 ≈ 0,368; Y=6 → (3,2+9,0)/47 = 12,2/47 ≈ 0,260. Saat S=B: p_{W|S}=(8/53; 45/53) ≈ (0,151; 0,849). Prediktif p_{Y|S}(·|B): Y=2 → (4,0+4,5)/53 = 8,5/53 ≈ 0,160; Y=4 → (3,2+13,5)/53 = 16,7/53 ≈ 0,315; Y=6 → (0,8+27,0)/53 = 27,8/53 ≈ 0,525. Latihan: cek kembali hukum peluang total 0,47·p_{Y|S}(·|K) + 0,53·p_{Y|S}(·|B) = p_Y.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembaruan kontinu multi-musim berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5–7.6). Penerapan langsung Bab 5A dan Bab 4B (Y ⊥ S | W).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai langsung p_{Y|W}(·|0) saat menerima sinyal S=K tanpa memperhitungkan peluang sinyal salah 15/47.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan ekspektasi, varians total, dan R² populasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel audit lengkap (format Bab 17B) untuk membandingkan reduksi ketidakpastian panen oleh cuaca W vs oleh sinyal S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung E[Y], Var(Y), η²_{Y|W}, dan η²_{Y|S} serta menafsirkan selisih daya jelas keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harapan bersyarat cuaca: E[Y|W=0] = 3,20 ton; E[Y|W=1] = 5,00 ton</li>
    <li>Varians bersyarat cuaca: Var(Y|W=0) = 1,76; Var(Y|W=1) = 1,80</li>
    <li>Dekomposisi terhadap W: E[Y]=4,28; W_var=1,784; B_var=0,7776; Var(Y)=2,5616</li>
    <li>Dekomposisi terhadap sinyal S: bandingkan pengurangan varians aktual vs sempurna</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi statistik sinyal terhadap pengurangan varians = η²_{Y|S} / η²_{Y|W}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung E[Y|W=w] dan Var(Y|W=w); (2) verifikasi Var(Y) dari Eve's Law dan dari PMF marjinal p_Y=(0,26; 0,34; 0,40); (3) hitung E[Y|S=s] dan Var(E[Y|S]).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terhadap W: E[Y|0]=2(0,50)+4(0,40)+6(0,10)=3,20; E[Y²|0]=12,00 ⇒ Var(Y|0)=12,00−10,24=1,76. E[Y|1]=2(0,10)+4(0,30)+6(0,60)=5,00; E[Y²|1]=26,80 ⇒ Var(Y|1)=26,80−25,00=1,80. Jadi E[Y]=0,40(3,20)+0,60(5,00)=4,28; W_var=0,40(1,76)+0,60(1,80)=1,784; B_var=0,40(0,60)(5,00−3,20)²=0,7776; Var(Y)=2,5616. Daya jelas cuaca η²_{Y|W}=0,7776/2,5616 ≈ 30,4%. Terhadap sinyal S: E[Y|K]=(32×3,20+15×5,00)/47=177,4/47≈3,774; E[Y|B]=(8×3,20+45×5,00)/53=250,6/53≈4,728. Jadi B_S = 0,47(3,774−4,28)² + 0,53(4,728−4,28)² ≈ 0,1203 + 0,1065 = 0,2268, sehingga η²_{Y|S} ≈ 8,85%! Latihan: cek ulang Var(Y)=2,5616 langsung dari marjinal p_Y=(0,26; 0,34; 0,40).</p>
  <h4>Batas Cakupan</h4>
  <p>Model tidak memperhitungkan korelasi spasial antar-lahan pertanian.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5–7.6). Menerapkan penuh Bab 11A, Bab 11E, Bab 15B, dan Bab 17B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal berakurasi 75–80% pasti mempertahankan 75–80% dari η² cuaca (padahal turun drastis ke 29% dari η² cuaca).</p>
  </details>
  <details>
  <summary><h3>E. Penentuan kuota kontrak jual optimal dan EVSI</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan distribusi prediktif Bab 20C ke keputusan kuota pengiriman a ∈ {2, 4, 6} ton beserta nilai ekonomi sinyal S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kuota kontrak terbaik tanpa sinyal, dengan sinyal S, dan dengan cuaca sempurna W untuk menghitung EVPI dan EVSI.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur biaya asimetris: kekurangan kirim c_u = Rp5 juta/ton, kelebihan panen/biaya simpan c_o = Rp2 juta/ton</li>
    <li>Rasio kritis q* = 5/(5+2) ≈ 0,714 (bandingkan dengan Bab 16B)</li>
    <li>Penentuan kuota optimal a₀* tanpa sinyal, a*(K), a*(B), dan a*(W=0), a*(W=1)</li>
    <li>Perhitungan ekspektasi kerugian minimum, EVPI, dan EVSI dalam juta rupiah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kerugian total L(a, y) = c_o(a − y)⁺ + c_u(y − a)⁺ untuk pilihan kontrak a ∈ {2, 4, 6} ton.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung rasio kritis q* = 5/7 ≈ 0,714; (2) cek CDF marjinal F_Y = (0,26; 0,60; 1,00) → a₀* = 6 ton (nilai pertama ≥ 0,714); (3) cek CDF bersyarat F_{Y|S}(·|K) = (0,372; 0,740; 1,000) → a*(K) = 4 ton! dan F_{Y|S}(·|B) = (0,160; 0,475; 1,000) → a*(B) = 6 ton; (4) hitung penghematan biaya rata-rata.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Cek biaya harapan awal (pilih a₀*=6): E[L(6,Y)] = 0,26(8) + 0,34(4) + 0,40(0) = 2,08 + 1,36 = 3,44 juta Rp. Saat S=K (peluang 0,47), pilih a=4: E[L(4,Y)|K] = 0,372(4) + 0,368(0) + 0,260(10) ≈ 1,488 + 2,600 = 4,088 juta Rp; bandingkan dengan tetap memilih a=6 saat S=K: 0,372(8) + 0,368(4) ≈ 4,448 juta Rp (hemat 0,360 juta Rp!). Saat S=B (peluang 0,53), tetap pilih a=6. Jadi EVSI = 0,47 × (4,448 − 4,088) = 0,169 juta Rp (≈ Rp169.200 per hektar). Latihan: hitung EVPI dengan mengecek pilihan optimal a*(W=0)=4 (karena F_{Y|W}(4|0)=0,90 ≥ 0,714) dan a*(W=1)=6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kontrak opsi lindung nilai finansial (bidang Matematika Keuangan).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5–7.6). Menyatukan Bab 16B (kuantil pinball) dan Bab 18B–C (EVPI/EVSI) secara eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata panen E[Y]=4,28 (lalu membulatkan ke 4) tanpa memperhitungkan biaya kekurangan c_u yang 2,5 kali lebih mahal daripada c_o.</p>
  </details>
  <details>
  <summary><h3>F. Audit sensitivitas dan batas model diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan kesimpulan studi kasus terhadap pergeseran prior cuaca serta merangkum keterbatasan struktural model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pada rentang prior apa sinyal S benar-benar mengubah keputusan kontrak dan menyatakan batas aplikasi model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pergeseran prior cuaca kering p_W(0) ∈ [0, 1] terhadap keputusan a*(K)</li>
    <li>Uji kepekaan terhadap pelanggaran asumsi Y ⊥ S | W</li>
    <li>Evaluasi batas diskritisasi panen menjadi hanya 3 nilai {2, 4, 6}</li>
    <li>Rekomendasi peralihan ke Buku 13 (variabel kontinu) dan cabang Statistika bila data lapangan melimpah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sensitivitas keputusan = {p ∈ [0, 1] : a*(K; p) ≠ a₀*(p) atau a*(B; p) ≠ a₀*(p)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah audit akhir: (1) uji perubahan p_W(0) dari 0,40 ke 0,20 dan 0,60; (2) periksa kembali apakah F_{Y|S}(4|K) masih melampaui q* = 5/7; (3) catat tiga batas utama model sebelum menyimpulkan rekomendasi lapangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika cuaca kering menjadi jarang (p_W(0) = 0,20), saat S=K posterior cuaca kering hanya (0,20×0,80)/(0,20×0,80 + 0,80×0,25) = 0,16/0,36 = 4/9 ≈ 0,444. Maka F_{Y|S}(4|K) = (4/9)(0,90) + (5/9)(0,40) = 0,40 + 0,222 = 0,622 < 0,714! Pada kondisi ini sinyal S=K tidak lagi mampu menggeser kontrak dari 6 ke 4 sehingga EVSI jatuh menjadi 0. Batas model: (1) hanya 2 rezim cuaca; (2) biaya diasumsikan linier tanpa diskon volume; (3) parameter prior dianggap diketahui pasti. Latihan: rancang spesifikasi pengembangan model ke variabel kontinu untuk dipelajari di Buku 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas transisi menuju Buku 13 (kontinu) dan cabang Statistika (inferensi data empiris).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama: Ross (2020, Bab 7.5–7.6). Menutup seluruh rangkaian 20 bab dengan audit jujur dan transparan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengekstrapolasi angka EVSI tunggal dari prior 0,40 seolah-olah berlaku di semua musim dan semua wilayah iklim.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul><h2>Daftar Pustaka</h2>
<ul>
  <li>Bertsekas, D. P., &amp; Tsitsiklis, J. N. (2008). <em>Introduction to Probability</em> (2nd ed.). Athena Scientific. ISBN 978-1-886529-23-6. Tautan: <a href="http://www.athenasc.com/probbook.html">athenasc.com/probbook.html</a>. (Rujukan utama Bab 1, 3, 5, 15, 16, 18).</li>
  <li>Blitzstein, J. K., &amp; Hwang, J. (2019). <em>Introduction to Probability</em> (2nd ed.). Chapman and Hall/CRC. ISBN 978-1-138-36991-7. (Rujukan utama Bab 1, 4, 5, 6, 7, 8, 9, 11, 14, 17, 19).</li>
  <li>Durrett, R. (2019). <em>Probability: Theory and Examples</em> (5th ed.). Cambridge University Press. ISBN 978-1-108-47368-2. (Rujukan batas teori ukur dan σ-aljabar pada Bab 1, 6, 7, 14).</li>
  <li>Grinstead, C. M., &amp; Snell, J. L. (2003). <em>Introduction to Probability</em> (2nd ed.). American Mathematical Society. Tautan: <a href="https://math.dartmouth.edu/~prob/prob/prob.pdf">math.dartmouth.edu/~prob/prob/prob.pdf</a>. (Rujukan fungsi pembangkit dan simulasi pada Bab 13, 14).</li>
  <li>Ross, S. M. (2020). <em>A First Course in Probability</em> (10th ed., Global Edition). Pearson Education. ISBN 978-1-292-26920-7. (Rujukan utama Bab 1, 2, 4, 5, 6, 8, 10, 11, 12, 13, 14, 15, 20).</li>
</ul>
