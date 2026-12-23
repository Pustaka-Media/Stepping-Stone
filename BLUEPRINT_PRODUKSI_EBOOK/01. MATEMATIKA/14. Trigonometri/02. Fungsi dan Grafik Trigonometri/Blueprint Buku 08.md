<h1>Transformasi Gelombang dan Model Periodik</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Batas Cakupan:</strong> transformasi gelombang, superposisi, metode sudut bantu (R-Formula), layangan, gelombang berdiri, serta pemodelan periodik pada fenomena berulang beserta evaluasi residualnya; grafik dasar sinus-kosinus dan fungsi lainnya menjadi milik Buku 06–07, fungsi invers trigonometri menjadi milik Buku 09, identitas jumlah-selisih serta pembuktian umum menjadi milik Buku 10–12, dan deret Fourier serta analisis konvergensinya menjadi milik cabang Calculus Buku 34.</p>

<details>
<summary><h2>Bab 1: Gagasan Superposisi Gelombang dan Penjumlahan Titik demi Titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pemahaman inti mengenai prinsip superposisi linear: menjumlahkan dua fungsi gelombang y₁(t) dan y₂(t) secara aljabar maupun grafik titik demi titik. Materi dibatasi pada kombinasi dua fungsi harmonik berhingga tanpa membahas deret Fourier tak berhingga yang menjadi ranah cabang Calculus Buku 34.</p>
  <details>
  <summary><h3>A. Prinsip superposisi linear dua fungsi periodik</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat linearitas agar penjumlahan dua gelombang menghasilkan simpangan total y(t) = y₁(t) + y₂(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip superposisi untuk menghitung simpangan gabungan dua gelombang sinusoidal pada sebarang waktu t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi superposisi: y_res(t) = y₁(t) + y₂(t) pada domain bersama.</li>
    <li>Mengapa amplitudo total tidak selalu sama dengan A₁ + A₂.</li>
    <li>Visualisasi penjumlahan tinggi ordinat pada sumbu waktu yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip superposisi menyatakan bahwa ketika dua gelombang merambat pada medium linear yang sama, simpangan resultan pada setiap posisi x dan waktu t adalah jumlah aljabar simpangan masing-masing gelombang: y(x, t) = y₁(x, t) + y₂(x, t). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi y₁(t) dan y₂(t) pada nilai t yang sama (wajib dalam satuan sudut konsisten). 2. Jumlahkan kedua bilangan real tersebut dengan memperhatikan tanda positif dan negatif. 3. Ulangi untuk sekurang-kurangnya lima titik kunci per periode untuk membentuk kurva resultan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y₁(t) = 3 sin t dan y₂(t) = 2 cos t pada t = π/2: y₁ = 3, y₂ = 0 sehingga y_res = 3; pada t = π: y₁ = 0, y₂ = −2 sehingga y_res = −2. Latihan: Hitung nilai y_res(t) untuk t = 0, π/4, π/2, π, dan 3π/2 pada y₁(t) = 4 sin t dan y₂(t) = −2 sin t.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk gelombang non-linear beramplitudo ekstrem (misalnya gelombang kejut atau gelombang pecah).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep grafik dasar sinus-kosinus dari Buku 06 dan menjadi fondasi bagi seluruh Bab 2–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai amplitudo puncak saja (3 + 2 = 5) seolah-olah puncak kedua gelombang selalu terjadi di waktu yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Penjumlahan grafik menggunakan metode titik kunci</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel evaluasi dan memplot simpangan total tanpa alat bantu komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun sketsa grafik y₁(t) + y₂(t) menggunakan lima hingga sembilan titik pembagi satu siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan langkah waktu Δt = T/8 atau T/4 pada satu periode persekutuan.</li>
    <li>Penandaan titik nol (node waktu) tempat y₁(t) = −y₂(t).</li>
    <li>Pencarian titik puncak resultan lokal di antara titik kunci.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode penjumlahan ordinat (graphical addition) memplot y₁ dan y₂ dengan garis tipis lalu menempatkan titik resultan pada tinggi y₁(tᵢ) + y₂(tᵢ) untuk setiap absis sampel tᵢ. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5) untuk prinsip superposisi; tabel titik kunci fungsi sinusoidal merujuk (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan periode bersama T (kelipatan persekutuan terkecil T₁ dan T₂). 2. Buat tabel kolom t, y₁(t), y₂(t), dan y₁(t)+y₂(t) untuk minimal 9 titik dari 0 hingga T. 3. Plot pasangan (t, y_res) lalu hubungkan dengan kurva halus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = sin t + sin(2t) pada [0, 2π], di t = 0, π, 2π nilai y = 0; di t = π/2 nilai y = 1 + 0 = 1; di t = π/4 nilai y ≈ 0,707 + 1 = 1,707; di t = 3π/4 nilai y ≈ 0,707 − 1 = −0,293. Latihan: Buat tabel 9 titik untuk y = 2 cos t + sin t pada [0, 2π] dan tandai posisi maksimumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode grafik manual hanya memberi taksiran posisi puncak; pencarian nilai puncak eksak menggunakan rumus amplitudo gabungan pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bantu visual sebelum pembaca menurunkan rumus aljabar di Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan titik kunci menggunakan garis patah lurus tajam bukannya kurva halus yang sesuai sifat kontinu fungsi sinusoidal.</p>
  </details>
  <details>
  <summary><h3>C. Periode persekutuan dari jumlah dua gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah jumlah dua fungsi periodik tetap periodik dan menghitung periode terkecilnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan periode gabungan T = KPK(T₁, T₂) untuk dua fungsi berperiode rasional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat periodisitas jumlah: rasio T₁/T₂ harus bilangan rasional p/q.</li>
    <li>Rumus periode persekutuan terkecil T = q·T₁ = p·T₂ dengan gcd(p, q) = 1.</li>
    <li>Contoh kasus non-periodik (kuasi-periodik) seperti sin t + sin(√2 t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika y₁ berperiode T₁ dan y₂ berperiode T₂ dengan rasio rasional T₁/T₂ = p/q (pecahan sederhana), maka jumlah y₁ + y₂ bersifat periodik dengan periode fundamental (periode positif terkecil) T = q·T₁ = p·T₂. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung T₁ = 2π/|B₁| dan T₂ = 2π/|B₂|. 2. Hitung rasio T₁/T₂ dan sederhanakan ke pecahan bilangan bulat p/q. 3. Jika p/q rasional, kalikan T = q·T₁ = p·T₂. 4. Jika rasio irasional, nyatakan fungsi bersifat kuasi-periodik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = sin(2t) + cos(3t), T₁ = π dan T₂ = 2π/3. Rasio T₁/T₂ = 3/2 (p = 3, q = 2), sehingga periode gabungan T = 2·π = 2π (uji: 3·(2π/3) = 2π). Latihan: Tentukan periode gabungan dari (a) sin(4t) + sin(6t), (b) cos(t) + cos(πt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi hampir-periodik Bohr secara formal; cukup mengenali kapan rasio T₁/T₂ irasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep periode 2π/|B| dari Buku 06 dan dibutuhkan untuk analisis layangan (Bab 5) serta pemodelan data (Bab 10).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata kedua periode (T₁ + T₂)/2 sebagai periode gabungan.</p>
  </details>
  <details>
  <summary><h3>D. Simetri dan batas simpangan superposisi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas atas dan bawah kasar (envelope) dari |y₁(t) + y₂(t)| menggunakan ketidaksamaan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan apakah suatu gelombang gabungan bersifat genap, ganjil, serta menetapkan rentang maksimum teoretisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas ketidaksamaan segitiga: |y₁(t) + y₂(t)| ≤ A₁ + A₂.</li>
    <li>Paritas: jumlah dua fungsi ganjil tetap ganjil; jumlah dua fungsi genap tetap genap.</li>
    <li>Kapan nilai batas atas A₁ + A₂ benar-benar tercapai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y₁ dan y₂ beramplitudo A₁, A₂ positif, nilai absolut simpangan total selalu dibatasi oleh A₁ + A₂. Nilai maksimum tepat sama dengan A₁ + A₂ hanya jika terdapat waktu t di mana kedua gelombang mencapai puncak bersamaan. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan A₁ + A₂ sebagai batas atas kasar. 2. Periksa paritas tiap suku terhadap −t. 3. Uji apakah ada t yang membuat kedua argumen menghasilkan nilai puncak simultan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = 3 sin t + 4 cos t, batas kasar adalah 3 + 4 = 7, namun karena puncak sin dan cos tidak pernah bersamaan, amplitudo sebenarnya hanya √(3² + 4²) = 5 kurang dari 7. Latihan: Tentukan paritas dan batas kasar untuk y = 2 cos(2t) − 5 cos(4t).</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan amplitudo eksak untuk gelombang berbeda amplitudo dan fase dibahas mendalam pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan pagar pemeriksaan kewajaran bagi seluruh soal superposisi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan range fungsi 3 sin t + 4 cos t sebagai [−7, 7] tanpa memeriksa ketercapaian puncak bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Contoh konteks dua sumber getaran searah</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penjumlahan aljabar dengan peristiwa nyata dua pengeras suara atau dua riak air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan makna fisis dari simpangan nol (penguatan/pelemahan) pada dua gelombang yang tiba di titik pengamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda lintasan Δr yang menghasilkan beda fase Δφ = 2π(Δr/λ).</li>
    <li>Interferensi konstruktif (saling menguatkan) vs destruktif (saling meniadakan).</li>
    <li>Pemetaan istilah fisika ke parameter matematika Buku 08.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang harmonik koheren berfrekuensi sama yang merambat dari dua sumber ke satu titik pengamatan menghasilkan interferensi konstruktif bila beda fase Δφ = 2πm dan destruktif bila Δφ = (2m + 1)π (m ∈ ℤ). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi beda fase Δφ dalam radian. 2. Periksa apakah Δφ kelipatan genap π (konstruktif) atau kelipatan ganjil π (destruktif). 3. Hitung amplitudo resultan pada titik pengamatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua speaker mengeluarkan gelombang A = 0,2 Pa dengan λ = 1 m. Jika titik pengamatan berjarak 3,0 m dan 3,5 m (Δr = 0,5 m = λ/2), maka Δφ = π sehingga terjadi interferensi destruktif total (y_res = 0). Latihan: Tentukan jenis interferensi jika Δr = 2,0 m dan Δr = 1,5 m untuk λ = 1 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas difraksi celah ganda atau intensitas optik 3D.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan abstraksi aljabar Bab 1 dengan aplikasi fisika gelombang pada Bab 2, 3, dan 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan selisih jarak Δr dengan selisih fase tanpa membaginya dengan panjang gelombang λ lalu mengalikan dengan 2π.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan konvensi fase sinus vs kosinus</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan model y(t) = A sin(ωt + φ) dengan y(t) = A cos(ωt + ψ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi representasi gelombang dari sinus ke kosinus dan sebaliknya tanpa mengubah grafik maupun fasa fisiknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas pergeseran fase: sin u = cos(u − π/2) dan cos u = sin(u + π/2).</li>
    <li>Konsistensi tanda positif/negatif pada konstanta fase φ.</li>
    <li>Mengapa penting memakai satu basis (sin saja atau cos saja) saat menjumlahkan dua gelombang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi sinusoidal dapat ditulis dalam basis sinus maupun kosinus karena cos(ωt) = sin(ωt + π/2) dan sin(ωt) = cos(ωt − π/2). Konversi ini wajib dilakukan sebelum membandingkan beda fase dua gelombang. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu basis seragam (umumnya kosinus atau sinus). 2. Konversi suku yang berbeda menggunakan ±π/2. 3. Pastikan koefisien frekuensi ω bernilai positif sebelum membaca beda fase.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y₁ = 4 sin(2t) dan y₂ = 4 cos(2t), ubah y₂ = 4 sin(2t + π/2) sehingga beda fase antara keduanya tepat π/2 rad (90°), bukan 0. Latihan: Ubah y = 3 cos(5t − π/6) ke dalam bentuk A sin(5t + φ) dengan φ ∈ (−π, π].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi notasi fasor bilangan kompleks A∠φ (ranah teknik elektro/bilangan kompleks).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan disiplin fase yang krusial untuk Bab 2 (sefase), Bab 3 (beda fase), dan Bab 8 (pemilihan model).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap y₁ = sin(ωt) dan y₂ = cos(ωt) sefase karena sama-sama tidak memiliki konstanta tambahan di dalam tanda kurung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Menjumlah Dua Gelombang Sefase dan Berlawanan Fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji kasus khusus paling sederhana dalam superposisi dua gelombang berfrekuensi sama: saat beda fase Δφ = 0 (sefase / konstruktif penuh) dan Δφ = π (berlawanan fase / destruktif). Kasus beda fase sembarang diulas pada Bab 3.</p>
  <details>
  <summary><h3>A. Superposisi dua gelombang sefase (Δφ = 0)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa amplitudo dua gelombang sefase dijumlahkan langsung secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan A₁ sin(ωt + φ) + A₂ sin(ωt + φ) menjadi (A₁ + A₂) sin(ωt + φ) dan menjelaskan sifat fisisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat distributif aljabar terhadap faktor gelombang yang identik.</li>
    <li>Invariansi periode, frekuensi, dan konstanta fase.</li>
    <li>Kasus khusus amplitudo sama: A sin u + A sin u = 2A sin u.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang y₁ = A₁ sin(ωt + φ) dan y₂ = A₂ sin(ωt + φ) dikatakan sefase (in phase) karena memiliki argumen sudut identik. Jumlahnya adalah y_res = (A₁ + A₂) sin(ωt + φ) dengan amplitudo A_res = A₁ + A₂. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi kedua gelombang memiliki basis fungsi (sin/cos), frekuensi ω, dan fase φ yang sama (atau berselisih 2πk). 2. Jumlahkan amplitudo A₁ + A₂. 3. Pertahankan ω dan φ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁ = 2,5 sin(3t − π/4) dan y₂ = 1,5 sin(3t + 7π/4). Karena 7π/4 − (−π/4) = 2π, keduanya sefase sehingga y_res = 4 sin(3t − π/4). Latihan: Sederhanakan 6 cos(2t) + 3,5 cos(2t + 4π).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan energi gelombang (yang sebanding kuadrat amplitudo A²) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas prinsip superposisi Bab 1.A ke kasus khusus konstruktif maksimum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggandakan frekuensi ω menjadi 2ω saat menjumlahkan dua gelombang berfrekuensi ω.</p>
  </details>
  <details>
  <summary><h3>B. Superposisi dua gelombang berlawanan fase (Δφ = π)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan saling pelemahan hingga saling meniadakan saat dua gelombang berselisih setengah siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan penjumlahan dua gelombang berlawanan fase menjadi |A₁ − A₂| sin(ωt + φ_dominan).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas sin(u + π) = −sin u dan cos(u + π) = −cos u.</li>
    <li>Amplitudo resultan A_res = |A₁ − A₂|.</li>
    <li>Penghapusan sempurna (y_res = 0) ketika A₁ = A₂ (prinsip peredam bising aktif).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang berselisih fase π rad (180°) dikatakan berlawanan fase (completely out of phase). Karena sin(u + π) = −sin u, superposisinya menghasilkan y_res = (A₁ − A₂) sin u dengan amplitudo |A₁ − A₂|. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa selisih fase Δφ ≡ π (mod 2π). 2. Ubah suku kedua memakai tanda negatif. 3. Kurangkan amplitudo: hasil akhir mengikuti fase gelombang beramplitudo lebih besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁ = 5 sin(4t) dan y₂ = 3 sin(4t + π) = −3 sin(4t) menghasilkan y_res = 2 sin(4t). Jika A₂ = 5, maka y_res = 0 di setiap t. Latihan: Sederhanakan 4 cos(t + π/3) + 7 cos(t − 2π/3) dengan amplitudo positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Peredaman bising aktif di dunia nyata menghadapi tundaan waktu mikrodetik dan pantulan 3D di luar model 1D ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan identitas sudut berelasi Buku 04 pada fenomena gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan amplitudo resultan sebagai bilangan negatif (mis. −3), padahal amplitudo selalu |A| ≥ 0.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali kondisi sefase pada sudut kelipatan 2π</h3></summary>
  <p><strong>Catatan:</strong> Menentukan kesefasean dua gelombang saat fase ditulis dengan perbedaan bilangan bulat kelipatan 2π atau 360°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah dua gelombang y₁ = A₁ sin(ωt + φ₁) dan y₂ = A₂ sin(ωt + φ₂) sefase atau berlawanan fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji Δφ = |φ₂ − φ₁| dibagi π.</li>
    <li>Jika Δφ/π genap (0, 2, 4, ...): sefase.</li>
    <li>Jika Δφ/π ganjil (1, 3, 5, ...): berlawanan fase.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda fase modulo 2π menentukan keadaan interferensi dua gelombang berfrekuensi sama: Δφ mod 2π = 0 berarti konstruktif penuh, dan Δφ mod 2π = π berarti destruktif penuh. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Samakan basis fungsi dan pastikan koefisien ω identik dan positif. 2. Hitung rasio r = (φ₂ − φ₁)/π. 3. Jika r bilangan bulat genap → sefase; jika ganjil → berlawanan fase; jika bukan bulat → beda fase umum (Bab 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁ = sin(3t + π/6) dan y₂ = 2 sin(3t − 11π/6). Rasio (π/6 − (−11π/6))/π = (12π/6)/π = 2 (genap), sehingga sefase dan y_res = 3 sin(3t + π/6). Latihan: Uji apakah 2 cos(t + 5π/4) dan 3 cos(t − 3π/4) sefase atau berlawanan fase.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika frekuensi angular ω₁ = ω₂.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan aritmetika modulo sudut dari Buku 04 dengan perbandingan fase gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan berbeda fase hanya karena angka φ₁ dan φ₂ tidak persis sama (misal π/6 dan −11π/6).</p>
  </details>
  <details>
  <summary><h3>D. Menjaga amplitudo positif dan memilih pergeseran fase</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi bentuk negatif −A sin(ωt + φ) menjadi bentuk amplitudo positif baku A sin(ωt + φ + π).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan setiap hasil superposisi dalam bentuk standar A sin(ωt + φ_baku) dengan A positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan −A sin u = A sin(u + π) = A sin(u − π).</li>
    <li>Pengurangan atau penambahan kelipatan 2π agar φ_baku berada di (−π, π].</li>
    <li>Memastikan A selalu tak-negatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam pemodelan periodik standar, amplitudo didefinisikan sebagai nilai mutlak |A| (setengah selisih maksimum ke minimum), sehingga koefisien negatif diserap sebagai pergeseran fase sebesar π radian. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika koefisien hasil penjumlahan bernilai negatif (−c dengan c positif), ubah menjadi +c. 2. Tambahkan π pada fase di dalam kurung. 3. Reduksi fase ke rentang baku (−π, π].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: −4 sin(2t + π/3) ditulis baku menjadi 4 sin(2t + 4π/3) atau 4 sin(2t − 2π/3). Latihan: Tulis ulang −7 cos(3t − π/4) dalam bentuk A cos(3t + φ) dengan A positif dan φ ∈ (−π, π].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk fungsi non-sinusoidal seperti tangen atau sekan.</p>
  <h4>Keterkaitan</h4>
  <p>Menstandarkan keluaran Bab 2 sebelum masuk ke perbandingan fase Bab 3 dan parameter model Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan tanda minus di depan A lalu tetap melaporkan fase awal tanpa menambahkan π.</p>
  </details>
  <details>
  <summary><h3>E. Energi dan perbandingan daya pada gelombang sefase</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan amplitudo resultan 2A dengan lonjakan intensitas menjadi 4 kali lipat (karena I ∝ A²).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio intensitas/energi gabungan dua gelombang sefase dan berlawanan fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi gelombang harmonik sebanding kuadrat amplitudo: E ∝ A².</li>
    <li>Dua gelombang identik sefase: A_res = 2A sehingga I_res = 4I₀ (bukan 2I₀).</li>
    <li>Dua gelombang identik berlawanan fase: I_res = 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada gelombang mekanik harmonik, laju transfer daya dan intensitas sebanding dengan kuadrat amplitudo: I = c·A². Maka untuk dua gelombang beramplitudo sama A yang sefase, I_res = c(2A)² = 4I₀. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung amplitudo resultan A_res. 2. Kuadratkan rasio A_res / A₁ untuk memperoleh rasio intensitas I_res / I₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua gelombang beramplitudo 3 cm (masing-masing berenergi sebanding 9) yang sefase menghasilkan amplitudo 6 cm dengan energi sebanding 36 (4 kali satu gelombang!). Latihan: Hitung rasio intensitas I_res/I₁ jika A₁ = 4 dan A₂ = 2 dalam keadaan (a) sefase dan (b) berlawanan fase.</p>
  <h4>Batas Cakupan</h4>
  <p>Kekekalan energi total pada ruang 3D tetap terpenuhi karena penguatan 4I di satu tempat diimbangi pelemahan 0 di tempat lain.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan fisis penting menuju rumus amplitudo umum pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi dua gelombang sefase hanya berlipat dua (2I₀) bukannya empat (4I₀).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Menjumlah Dua Gelombang Berbeda Fase (Δφ Sembarang)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus jumlah-ke-perkalian untuk superposisi dua gelombang beramplitudo sama dengan beda fase sembarang φ, serta memperlihatkan peran sudut rata-rata dan setengah beda fase. Kasus beda amplitudo dibahas pada Bab 4.</p>
  <details>
  <summary><h3>A. Identitas jumlah-ke-perkalian untuk gelombang berbeda fase</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan sin u + sin v = 2 sin((u+v)/2) cos((u−v)/2) untuk menyatukan dua gelombang beramplitudo sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah jumlah dua gelombang identik berbeda fase menjadi satu gelombang sinusoidal tunggal dengan amplitudo termodulasi konstan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas dasar: sin u + sin v = 2 sin((u+v)/2) cos((u−v)/2).</li>
    <li>Substitusi u = ωt + φ dan v = ωt menghasilkan faktor 2A cos(φ/2) sin(ωt + φ/2).</li>
    <li>Mengapa cos(φ/2) bersifat konstan terhadap waktu t.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua gelombang y₁ = A sin(ωt) dan y₂ = A sin(ωt + φ) dengan frekuensi dan amplitudo sama, identitas jumlah-ke-perkalian menghasilkan y_res = [2A cos(φ/2)] sin(ωt + φ/2). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan u = ωt + φ dan v = ωt. 2. Hitung rata-rata (u+v)/2 = ωt + φ/2 dan setengah selisih (u−v)/2 = φ/2. 3. Substitusikan ke rumus 2A cos(φ/2) sin(ωt + φ/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁ = 3 sin(2t) dan y₂ = 3 sin(2t + π/3). Diperoleh φ/2 = π/6, cos(π/6) = √3/2, sehingga y_res = 3√3 sin(2t + π/6) ≈ 5,20 sin(2t + π/6). Latihan: Sederhanakan 5 sin(4t) + 5 sin(4t + 2π/3) ke dalam satu gelombang sinusoidal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk 2A cos(φ/2) langsung berlaku hanya jika A₁ = A₂; untuk A₁ ≠ A₂ gunakan metode fasor/kombinasi linear di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kasus khusus Bab 2 (φ = 0 memberi 2A cos 0 = 2A; φ = π memberi 2A cos(π/2) = 0).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai φ utuh ke dalam cos(φ) alih-alih cos(φ/2) sehingga salah menghitung amplitudo resultan.</p>
  </details>
  <details>
  <summary><h3>B. Penafsiran pergeseran fase setengah (φ/2) pada gelombang resultan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa gelombang hasil penjumlahan dua gelombang seukuran selalu memiliki fase tepat di tengah kedua gelombang awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konstanta fase hasil superposisi φ_res = (φ₁ + φ₂)/2 serta memeriksa tanda cos((φ₁ − φ₂)/2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika φ₁ dan φ₂ keduanya tak nol, fase tengah adalah (φ₁ + φ₂)/2.</li>
    <li>Penanganan ketika cos((φ₁ − φ₂)/2) bernilai negatif (tambahkan π pada fase resultan).</li>
    <li>Verifikasi terhadap grafik dua gelombang awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi A sin(ωt + φ₁) + A sin(ωt + φ₂) menghasilkan 2A cos((φ₁ − φ₂)/2) sin(ωt + (φ₁ + φ₂)/2). Bila faktor cos bernilai negatif, amplitudo baku diambil positif dan fase digeser sebesar π. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung φ_mid = (φ₁ + φ₂)/2 dan Δ = (φ₁ − φ₂)/2. 2. Evaluasi faktor 2A cos Δ. 3. Jika cos Δ negatif, ambil nilai mutlak |2A cos Δ| dan tambahkan π ke φ_mid.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁ = 4 sin(t + π/6) dan y₂ = 4 sin(t + 5π/6). Δ = −π/3 (cos Δ = +1/2), φ_mid = π/2 → y_res = 4 sin(t + π/2) = 4 cos t. Latihan: Sederhanakan 2 sin(3t) + 2 sin(3t + 4π/3) dengan memastikan amplitudo positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk A₁ = A₂; pada A₁ ≠ A₂ fase resultan lebih dekat ke gelombang beramplitudo lebih besar (Bab 4).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 3.A dan mempersiapkan verifikasi fase Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa tanda cos(Δφ/2) ketika beda fase melebihi π sehingga amplitudo tertulis negatif.</p>
  </details>
  <details>
  <summary><h3>C. Gelombang ortogonal (kuadratur) dengan beda fase π/2</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kasus penting Δφ = π/2 seperti A sin ωt + A cos ωt = A√2 sin(ωt + π/4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan penjumlahan gelombang yang berbeda fase 90° secara cepat tanpa kalkulator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk A₁ = A₂ = A dan Δφ = π/2: amplitudo resultan A√2 ≈ 1,414A.</li>
    <li>Fase resultan tepat di tengah: +45° (+π/4) dari gelombang tertinggal.</li>
    <li>Hubungan langsung dengan segitiga siku-siku sama kaki (1 : 1 : √2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena cos(π/4) = √2/2, superposisi dua gelombang identik berbeda fase π/2 menghasilkan amplitudo 2A(√2/2) = A√2 dan energi dua kali lipat energi satu gelombang. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kenali beda fase π/2 (mis. sin ωt + cos ωt). 2. Kalikan amplitudo dengan √2. 3. Geser fase ke tengah (+π/4 dari sinus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 6 sin(5t) + 6 cos(5t) = 6√2 sin(5t + π/4) ≈ 8,49 sin(5t + π/4). Latihan: Ubah 3 cos(2t) − 3 sin(2t) menjadi satu fungsi A sin(2t + φ).</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus A₁ ≠ A₂ dengan Δφ = π/2 (yaitu a sin ωt + b cos ωt) dibahas penuh di Bab 4.A.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting dari Bab 3 menuju rumus kombinasi linear R = √(a² + b²) di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan 6 sin(5t) + 6 cos(5t) menjadi 12 sin(5t + π/4) alih-alih 6√2 sin(5t + π/4).</p>
  </details>
  <details>
  <summary><h3>D. Superposisi dua gelombang kosinus berbeda fase</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan identitas cos u + cos v = 2 cos((u+v)/2) cos((u−v)/2) secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan jumlah dua gelombang kosinus beramplitudo sama dan memverifikasi hasilnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas cos u + cos v = 2 cos((u+v)/2) cos((u−v)/2).</li>
    <li>Perbedaan kecil terhadap rumus sinus: faktor pembawa tetap cosinus.</li>
    <li>Uji konsistensi dengan mengubah kedua suku ke sinus terlebih dahulu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua gelombang kosinus y₁ = A cos(ωt) dan y₂ = A cos(ωt + φ), jumlahnya adalah y_res = [2A cos(φ/2)] cos(ωt + φ/2). Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung φ/2 sebagai setengah beda fase dan rata-rata sudut ωt + φ/2. 2. Gunakan rumus 2A cos(φ/2) cos(ωt + φ/2). 3. Periksa tanda cos(φ/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 2 cos(3t) + 2 cos(3t + π/2) = 4 cos(π/4) cos(3t + π/4) = 2√2 cos(3t + π/4). Uji di t = 0: kiri = 2 + 0 = 2; kanan = 2√2(√2/2) = 2. Latihan: Sederhanakan 4 cos(t − π/6) + 4 cos(t + π/6).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pengurangan cos u − cos v, hasilnya berubah menjadi −2 sin((u+v)/2) sin((u−v)/2).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.A agar pembaca luwes memakai basis sinus maupun kosinus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis cos u + cos v = 2 sin((u+v)/2) cos((u−v)/2) (mencampur rumus sinus ke kosinus).</p>
  </details>
  <details>
  <summary><h3>E. Menentukan beda fase yang menghasilkan amplitudo target</h3></summary>
  <p><strong>Catatan:</strong> Memecahkan masalah balik: diberikan amplitudo resultan A_res, tentukan beda fase φ yang diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beda fase φ ∈ [0, π] agar dua gelombang beramplitudo A menghasilkan amplitudo target tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan |2A cos(φ/2)| = A_res.</li>
    <li>Syarat ketercapaian: 0 ≤ A_res ≤ 2A.</li>
    <li>Contoh mencari φ agar A_res = A (memberi φ = 2π/3 atau 120°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar dua gelombang identik beramplitudo A memiliki resultan A_res ∈ [0, 2A], beda fase terkecilnya memenuhi φ = 2 arccos(A_res / (2A)). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan 0 ≤ A_res ≤ 2A. 2. Hitung rasio r = A_res / (2A). 3. Ambil sudut setengah arccos(r) lalu kalikan dua untuk memperoleh φ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua gelombang beramplitudo 3 cm menghasilkan resultan 5 cm. Maka cos(φ/2) = 5/6 ≈ 0,8333 → φ/2 ≈ 0,5857 rad → φ ≈ 1,1714 rad (≈ 67,1°). Latihan: Tentukan beda fase φ ∈ [0, π] agar A_res = A (sehingga resultan sama kuat dengan satu gelombang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas nilai solusi periodik penuh φ = ±φ₀ + 2πk di luar satu siklus utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan aplikasi analitik dari Subbab 3.A untuk desain interferensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan hasil arccos(A_res/2A) dengan angka 2 sehingga melaporkan φ/2 sebagai beda fase φ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Amplitudo Hasil Jumlah dan Metode Sudut Bantu (R-Formula)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan puncak aljabar superposisi sefrekuensi: menyatukan kombinasi linear a sin(ωt) + b cos(ωt) serta penjumlahan dua gelombang beramplitudo dan berfase berbeda (A₁ ≠ A₂, Δφ sembarang) ke dalam satu gelombang sinusoidal R sin(ωt + α).</p>
  <details>
  <summary><h3>A. Bentuk kombinasi linear a sin(ωt) + b cos(ωt) = R sin(ωt + α)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus amplitudo gabungan R = √(a² + b²) dan sudut fase α melalui rumus jumlah sinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah sembarang kombinasi linear a sin(ωt) + b cos(ωt) menjadi bentuk tunggal R sin(ωt + α) dengan R positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjabaran R sin(ωt + α) = (R cos α) sin ωt + (R sin α) cos ωt.</li>
    <li>Identifikasi R cos α = a dan R sin α = b.</li>
    <li>Amplitudo R = √(a² + b²) dan penentuan kuadran α dari pasangan tanda (a, b).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kombinasi linear a sin(ωt) + b cos(ωt) (dengan a, b tidak keduanya nol) dapat ditulis tunggal sebagai R sin(ωt + α) di mana R = √(a² + b²), cos α = a/R, dan sin α = b/R. Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung R = √(a² + b²). 2. Tentukan kuadran α dari tanda (cos α, sin α) = (a/R, b/R). 3. Cari sudut referensi α' = arctan(|b/a|) lalu sesuaikan ke kuadran sebenarnya. 4. Tuliskan R sin(ωt + α).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ubah y = 3 sin(2t) + 4 cos(2t). R = √(9 + 16) = 5. Karena a = 3 (positif) dan b = 4 (positif), α di QI dengan tan α = 4/3 → α ≈ 0,9273 rad (53,13°). Jadi y = 5 sin(2t + 0,9273). Latihan: Ubah y = −√3 sin t + cos t ke bentuk R sin(t + α).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika kedua suku memiliki frekuensi sudut ω yang sama persis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kasus khusus Bab 3.C (a = b) menjadi metode universal untuk seluruh kombinasi linear harmonik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan α = arctan(b/a) secara membabi buta saat a negatif sehingga α jatuh di kuadran yang salah (selisih 180°).</p>
  </details>
  <details>
  <summary><h3>B. Penentuan kuadran sudut fase α pada empat kasus tanda (a, b)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan kuadran dengan memeriksa tanda cos α dan sin α secara terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan sudut α ∈ (−π, π] atau [0, 2π) untuk keempat kombinasi tanda koefisien (a, b).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a positif, b positif → QI (α = α').</li>
    <li>a negatif, b positif → QII (α = π − α').</li>
    <li>a negatif, b negatif → QIII (α = π + α' atau α' − π); a positif, b negatif → QIV (α = −α').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang keluaran fungsi kalkulator arctan(b/a) hanya mencakup (−π/2, π/2) (kuadran I dan IV), sehingga setiap kali a negatif, wajib ditambahkan π rad untuk memindahkan sudut ke kuadran II atau III. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tanda a. 2. Jika a positif, gunakan α = arctan(b/a). 3. Jika a negatif, gunakan α = arctan(b/a) + π (atau −π jika menginginkan rentang (−π, π]). 4. Jika a = 0, tetapkan α = π/2 (b positif) atau −π/2 (b negatif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = −1 sin t + 1 cos t, a = −1 negatif dan b = 1 positif (QII). arctan(1/−1) = −π/4, lalu tambahkan π → α = 3π/4. Uji: √2 sin(t + 3π/4) di t = 0 memberi √2(√2/2) = +1 (cocok dengan cos 0 = 1). Latihan: Tentukan α dan R untuk −3 sin t − 3 cos t dan 1 sin t − √3 cos t.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman komputer menggunakan fungsi atan2(b, a) untuk menangani pembagian oleh nol dan penentuan kuadran otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung aturan kuadran sudut berelasi Buku 04 ke dalam bentuk gelombang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji tanda akhir hanya pada t = π/2 dan lupa menguji t = 0 (yang langsung membongkar kesalahan kuadran 180°).</p>
  </details>
  <details>
  <summary><h3>C. Nilai maksimum, minimum, dan titik puncak gabungan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ekstremum global fungsi y = a sin(ωt) + b cos(ωt) + D tanpa turunan kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai maksimum D + R, minimum D − R, dan waktu terjadinya puncak pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai maksimum = D + √(a² + b²), terjadi saat ωt + α = π/2 + 2πk.</li>
    <li>Nilai minimum = D − √(a² + b²), terjadi saat ωt + α = 3π/2 + 2πk.</li>
    <li>Penyelesaian waktu t puncak pertama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah diubah menjadi y = R sin(ωt + α) + D, rentang fungsi adalah [D − R, D + R] dengan nilai maksimum tercapai tepat ketika argumen sinus sama dengan π/2 + 2πk (k ∈ ℤ). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah a sin(ωt) + b cos(ωt) ke R sin(ωt + α). 2. Catat maksimum D + R dan minimum D − R. 3. Selesaikan ωt + α = π/2 untuk mencari waktu puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = 5 sin(2t) + 12 cos(2t) − 3, R = √(25 + 144) = 13. Nilai maksimum = −3 + 13 = 10, minimum = −3 − 13 = −16. Latihan: Tentukan nilai maksimum, minimum, dan waktu t ∈ [0, 2π) tercapainya puncak untuk y = 4 sin t + 4√3 cos t + 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi dengan frekuensi campuran seperti 2 sin t + 3 cos(2t) yang memerlukan kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada analisis data periodik Bab 9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai maksimum 5 sin(2t) + 12 cos(2t) adalah 5 + 12 = 17, padahal nilai sebenarnya adalah 13.</p>
  </details>
  <details>
  <summary><h3>D. Rumus umum amplitudo dua gelombang A₁ ≠ A₂, beda fase Δφ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hukum kosinus amplitudo: A_res = √(A₁² + A₂² + 2A₁A₂ cos Δφ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplitudo resultan dari dua gelombang berfrekuensi sama dengan amplitudo dan fase sembarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjabaran A₂ sin(ωt + Δφ) menjadi (A₂ cos Δφ) sin ωt + (A₂ sin Δφ) cos ωt.</li>
    <li>Penjumlahan koefisien: a = A₁ + A₂ cos Δφ dan b = A₂ sin Δφ.</li>
    <li>Penyederhanaan a² + b² = A₁² + A₂² + 2A₁A₂ cos Δφ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y₁ = A₁ sin(ωt) dan y₂ = A₂ sin(ωt + Δφ), amplitudo gabungan diberikan oleh A_res = √(A₁² + A₂² + 2A₁A₂ cos Δφ). Perhatikan tanda PLUS pada suku 2A₁A₂ cos Δφ (karena Δφ adalah sudut luar vektor fasor). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi A₁, A₂, dan beda fase Δφ = φ₂ − φ₁. 2. Substitusikan ke √(A₁² + A₂² + 2A₁A₂ cos Δφ). 3. Periksa kasus batas Δφ = 0 (A₁ + A₂) dan Δφ = π (|A₁ − A₂|).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A₁ = 4, A₂ = 6, dan Δφ = π/3 (cos π/3 = 1/2). Diperoleh A_res = √(16 + 36 + 2·4·6·0,5) = √(52 + 24) = √76 = 2√19 ≈ 8,72. Latihan: Hitung A_res untuk A₁ = 3, A₂ = 5 pada beda fase Δφ = 2π/3 dan Δφ = π/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku jika kedua gelombang memiliki frekuensi ω identik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2 (Δφ = 0, π) dan Bab 3 (A₁ = A₂) dalam satu rumus payung umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memakai tanda minus −2A₁A₂ cos Δφ akibat tertukar dengan rumus panjang sisi segitiga pada Aturan Cosinus.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif penulisan dalam bentuk kosinus R cos(ωt − β)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kombinasi linear menjadi basis kosinus untuk memudahkan perbandingan dengan data yang bermula di titik puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan a cos(ωt) + b sin(ωt) sebagai R cos(ωt − β) secara tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas R cos(ωt − β) = (R cos β) cos ωt + (R sin β) sin ωt.</li>
    <li>Cos β = a/R dan sin β = b/R.</li>
    <li>Kegunaan bentuk kosinus untuk memodelkan fenomena yang memuncak di t = β/ω.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a cos(ωt) + b sin(ωt), penulisan R cos(ωt − β) memiliki R = √(a² + b²), cos β = a/R, sin β = b/R, sehingga puncak fungsi jatuh tepat pada waktu t = β/ω (modulo periode). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung R = √(a² + b²). 2. Ambil koefisien cos sebagai a dan koefisien sin sebagai b. 3. Tentukan kuadran β dari (a/R, b/R). 4. Tulis R cos(ωt − β).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 3 cos t + 3√3 sin t → R = 6, cos β = 1/2, sin β = √3/2 → β = π/3. Jadi y = 6 cos(t − π/3), puncak terjadi di t = π/3. Latihan: Ubah 2 cos(3t) − 2 sin(3t) ke bentuk R cos(3t − β).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan tanda di dalam kurung (ωt − β vs ωt + α) harus selalu diverifikasi pada titik uji t = 0.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan penulisan model data kosinus pada Bab 8 dan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menempatkan tanda + dan − di dalam kurung cos(ωt − β) sehingga fase bergeser ke arah yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Layangan (Beats) sebagai Selubung Gelombang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas superposisi dua gelombang beramplitudo sama dengan frekuensi sedikit berbeda (ω₁ ≈ ω₂). Fokus pembahasan adalah penurunan faktor selubung (envelope) lambat dan frekuensi layangan f_b = |f₁ − f₂| tanpa melebar ke analisis modulasi radio AM/FM kompleks.</p>
  <details>
  <summary><h3>A. Penurunan aljabar gelombang layangan</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan identitas jumlah-ke-perkalian pada sin(2πf₁t) + sin(2πf₂t) untuk memisahkan pembawa cepat dan selubung lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan y(t) = [2A cos(π|f₁ − f₂|t)] · sin(π(f₁ + f₂)t).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan u = 2πf₁t dan v = 2πf₂t.</li>
    <li>Faktor cepat (pembawa): frekuensi rata-rata f_avg = (f₁ + f₂)/2.</li>
    <li>Faktor lambat (selubung): cos(πΔf t) dengan Δf = |f₁ − f₂|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi dua gelombang beramplitudo sama dengan frekuensi f₁ dan f₂ menghasilkan y(t) = [2A cos(π(f₁ − f₂)t)] · sin(π(f₁ + f₂)t), yaitu gelombang cepat berfrekuensi rata-rata yang amplitudonya naik-turun perlahan. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan f₁ dan f₂ dengan f₁ ≈ f₂. 2. Hitung frekuensi pembawa f_avg = (f₁ + f₂)/2. 3. Hitung setengah selisih frekuensi Δf/2 = |f₁ − f₂|/2 untuk fungsi selubung cos.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = sin(2π·256t) + sin(2π·260t) = 2 cos(2π·2t) · sin(2π·258t). Gelombang bergetar cepat di 258 Hz sementara selubungnya berayun lambat di 2 Hz. Latihan: Uraikan sin(100πt) + sin(106πt) menjadi hasil kali pembawa dan selubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tampak jelas sebagai layangan apabila selisih |f₁ − f₂| jauh lebih kecil dibanding f_avg.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan rumus jumlah-ke-perkalian yang sama dari Bab 3.A namun untuk beda frekuensi, bukan beda fase.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap frekuensi gelombang pembawa sama dengan f₁ + f₂ (lupa membagi dua).</p>
  </details>
  <details>
  <summary><h3>B. Mengapa frekuensi layangan f_b = |f₁ − f₂|, bukan |f₁ − f₂|/2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara grafik bahwa puncak keras suara terjadi DUA kali dalam satu siklus kosinus selubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan antara frekuensi fungsi selubung (Δf/2) dan frekuensi layangan teramati (Δf).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Telinga maupun pengukur intensitas merasakan magnitudo |cos(πΔf t)|, bukan tandanya.</li>
    <li>Nilai |cos| mencapai maksimum 1 baik ketika cos = +1 maupun cos = −1.</li>
    <li>Akibatnya periode layangan T_b = 1/|f₁ − f₂| adalah separuh periode selubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena intensitas bunyi sebanding dengan kuadrat selubung [2A cos(πΔf t)]², setiap satu periode kosinus selubung memuat dua puncak keras (di +2A dan −2A), sehingga frekuensi layangan f_b = 2·(Δf/2) = |f₁ − f₂|. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung periode fungsi cos(πΔf t) yaitu T_env = 2/|f₁ − f₂|. 2. Bagi dua untuk memperoleh selang waktu antar dua puncak amplitudo maksimum T_b = 1/|f₁ − f₂|. 3. Ambil kebalikannya: f_b = |f₁ − f₂|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada contoh 256 Hz dan 260 Hz, faktor cos(2π·2t) memiliki frekuensi 2 Hz (periode 0,5 s), namun puncak keras terjadi di t = 0; 0,25 s; 0,5 s, sehingga terdengar 4 layangan/detik (f_b = |260 − 256| = 4 Hz). Latihan: Tentukan selang waktu antar dua puncak keras untuk dua garpu tala 440 Hz dan 445 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menghitung layangan amplitudo; fenomena psikoakustik seperti kombinasi nada Tartini tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas salah tafsir tersering pada Subbab 5.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan frekuensi layangan sebagai |f₁ − f₂|/2 karena hanya membaca koefisien cos(πΔf t).</p>
  </details>
  <details>
  <summary><h3>C. Menggambar kurva selubung ±2A cos(πΔf t)</h3></summary>
  <p><strong>Catatan:</strong> Memplot kedua garis batas atas dan bawah untuk memvisualisasikan gelombang layangan secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar selubung atas dan bawah serta menentukan lokasi simpul selubung (saat bunyi hening).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis selubung atas: +2A cos(πΔf t); bawah: −2A cos(πΔf t).</li>
    <li>Lokasi simpul (hening): saat cos(πΔf t) = 0, yaitu t = (2k+1)/(2Δf).</li>
    <li>Pola gelombang cepat terkurung sepenuhnya di antara kedua selubung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grafik gelombang layangan y(t) menyinggung kurva batas ±2A cos(πΔf t) setiap kali sin(π(f₁+f₂)t) = ±1, dan melewati nol total saat selubung bernilai nol. Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar kedua kurva batas ±2A cos(πΔf t) dengan garis putus-putus pada rentang [0, T_env]. 2. Tandai perpotongan sumbu waktu (simpul hening). 3. Isikan osilasi cepat pembawa yang menyinggung kedua garis batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = 2 cos(πt) sin(20πt), kurva selubung adalah ±2 cos(πt) dengan titik hening di t = 0,5; 1,5; 2,5 s. Latihan: Tentukan tiga waktu positif pertama terjadinya kondisi hening untuk y = sin(18πt) + sin(20πt).</p>
  <h4>Batas Cakupan</h4>
  <p>Kurva selubung hanya berlaku untuk dua gelombang beramplitudo sama A₁ = A₂.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan transformasi perkalian grafik sebagai perluasan dari transformasi amplitudo Buku 06.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar gelombang pembawa menembus keluar melewati batas kurva selubung ±2A cos(πΔf t).</p>
  </details>
  <details>
  <summary><h3>D. Menstem alat musik dan menentukan frekuensi tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan masalah ambiguitas ganda f₂ = f₁ ± f_b dalam pengukuran frekuensi layangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dua kemungkinan frekuensi sumber tak diketahui dan menyelesaikannya dengan data tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan |f₂ − f₁| = f_b selalu memberi dua kandidat: f₁ + f_b dan f₁ − f_b.</li>
    <li>Cara membedakan: ubah frekuensi secara diketahui (mis. menambah massa lilin pada garpu tala menurunkan f₂).</li>
    <li>Cek apakah layangan melambat (mendekati f₁) atau memcepat (menjauhi f₁).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari pembacaan frekuensi layangan f_b terhadap referensi f₁, nilai f₂ memenuhi f₂ = f₁ ± f_b. Informasi tambahan mengenai arah perubahan f_b saat salah satu frekuensi digeser wajib digunakan untuk mengunci satu nilai. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis dua kandidat: f₂ = f₁ + f_b dan f₂ = f₁ − f_b. 2. Identifikasi efek fisis perlakuan tambahan (massa naik/tegangan turun → frekuensi turun). 3. Pilih kandidat yang cocok dengan perubahan f_b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Senar dibandingkan dengan garpu tala 440 Hz menghasilkan 3 layangan/detik (kandidat: 437 atau 443 Hz). Ketika senar dikendurkan (frekuensi turun), layangan meningkat menjadi 5 Hz. Karena makin menjauh dari 440 Hz, frekuensi awal senar adalah 437 Hz. Latihan: Selesaikan kasus serupa jika garpu tala 512 Hz memberi 4 Hz layangan, dan setelah ditempeli lilin menjadi 2 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode spektrogram FFT digital untuk pengukuran presisi frekuensi.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih penalaran masalah balik berbasis rumus Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak satu nilai f₁ + f_b tanpa menguji apakah nilai f₁ − f_b juga sesuai.</p>
  </details>
  <details>
  <summary><h3>E. Efek ketidakseimbangan amplitudo pada layangan (A₁ ≠ A₂)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika A₁ ≠ A₂, bunyi tidak pernah benar-benar hening total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplitudo maksimum (A₁ + A₂) dan minimum (|A₁ − A₂|) pada layangan tak simetris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas selubung: A₁ + A₂.</li>
    <li>Batas bawah selubung (tidak nol): |A₁ − A₂|.</li>
    <li>Kedalaman modulasi dinyatakan lewat rasio batas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada superposisi dua gelombang berfrekuensi dekat dengan A₁ ≠ A₂, amplitudo sesaat berosilasi mulus di antara batas minimum |A₁ − A₂| dan maksimum A₁ + A₂ dengan frekuensi f_b = |f₁ − f₂|. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A_max = A₁ + A₂. 2. Hitung A_min = |A₁ − A₂|. 3. Nyatakan bahwa kondisi 'hening sempurna' hanya tercapai jika A_min = 0 (yakni A₁ = A₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang A₁ = 5 dan A₂ = 3 dengan frekuensi 100 Hz dan 102 Hz menghasilkan layangan 2 Hz yang berayun antara amplitudo minimum 2 dan maksimum 8. Latihan: Hitung rentang amplitudo dan frekuensi layangan untuk y = 4 sin(200πt) + 1,5 sin(206πt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus bentuk eksak selubung akar untuk A₁ ≠ A₂ (diperluas lewat Hukum Cosinus Bab 4.D).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 4.D dengan fenomena layangan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tetap ada titik hening total y = 0 meski kedua amplitudo berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Gelombang Berdiri secara Grafik dan Analitik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan superposisi dua gelombang beramplitudo dan berfrekuensi sama yang merambat berlawanan arah, menghasilkan pola gelombang berdiri y(x, t) = 2A sin(kx) cos(ωt). Pembahasan dibatasi pada bentuk geometri simpul-perut dan syarat batas sederhana.</p>
  <details>
  <summary><h3>A. Penurunan y(x, t) = 2A sin(kx) cos(ωt)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan identitas trigonometri untuk memisahkan peubah ruang x dan peubah waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan gelombang berdiri dari jumlah dua gelombang berjalan berlawanan arah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>y₁(x, t) = A sin(kx − ωt) (merambat ke kanan).</li>
    <li>y₂(x, t) = A sin(kx + ωt) (merambat ke kiri).</li>
    <li>Penjumlahan memberi 2A sin(kx) cos(ωt) dengan pemisahan fungsi ruang dan waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi dua gelombang berjalan identik yang berlawanan arah y₁ = A sin(kx − ωt) dan y₂ = A sin(kx + ωt) menghasilkan gelombang berdiri (standing wave) y(x, t) = [2A sin(kx)] cos(ωt). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan u = kx + ωt dan v = kx − ωt. 2. Hitung (u+v)/2 = kx dan (u−v)/2 = ωt. 3. Substitusikan ke rumus 2A sin((u+v)/2) cos((u−v)/2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y₁ = 0,04 sin(3x − 5t) dan y₂ = 0,04 sin(3x + 5t) bersuperposisi menjadi y(x, t) = 0,08 sin(3x) cos(5t). Latihan: Turunkan persamaan gelombang berdiri dari y₁ = 2 cos(πx − 4πt) dan y₂ = 2 cos(πx + 4πt).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas redaman gesekan udara yang meluruhkan amplitudo terhadap waktu.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan identitas Bab 3.A untuk fungsi dua peubah ruang-waktu.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gelombang berdiri tetap memindahkan energi secara neto dari satu ujung ke ujung lain.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan letak simpul (node) dan perut (antinode)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi tetap simpul (amplitudo selalu nol) dan perut (amplitudo maksimum 2A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh koordinat x untuk simpul dan perut pada gelombang berdiri y(x, t) = 2A sin(kx) cos(ωt).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Simpul (node): sin(kx) = 0 ⇒ kx = nπ ⇒ x = nλ/2 (n = 0, 1, 2, ...).</li>
    <li>Perut (antinode): |sin(kx)| = 1 ⇒ kx = (2n+1)π/2 ⇒ x = (2n+1)λ/4.</li>
    <li>Jarak antar dua simpul berurutan atau dua perut berurutan adalah tepat λ/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam gelombang berdiri y = 2A sin(kx) cos(ωt), simpul terjadi di mana faktor ruang sin(kx) = 0 (berjarak λ/2 antar simpul) dan perut terjadi di mana |sin(kx)| = 1 (berjarak λ/4 dari simpul terdekat). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang gelombang λ = 2π/k. 2. Selesaikan sin(kx) = 0 untuk mendapatkan seluruh lokasi simpul x_N. 3. Selesaikan |sin(kx)| = 1 untuk lokasi perut x_A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y(x, t) = 6 sin(πx/2) cos(10t), k = π/2 → λ = 4 m. Simpul berada di x = 0, 2, 4, 6 m; perut berada di x = 1, 3, 5 m. Latihan: Tentukan tiga simpul pertama dan tiga perut pertama untuk y(x, t) = 4 sin(2πx) cos(8πt).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk fungsi ruang berbentuk cos(kx), posisi simpul dan perut saling bertukar (simpul mulai di x = λ/4).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan penyelesaian nol fungsi sinus dari Buku 06 pada sumbu ruang x.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan jarak antar dua simpul berurutan sebagai satu panjang gelombang λ (padahal jaraknya hanya λ/2).</p>
  </details>
  <details>
  <summary><h3>C. Menggambar potret sesaat gelombang berdiri pada berbagai t</h3></summary>
  <p><strong>Catatan:</strong> Memplot bentuk tali y(x, tᵢ) pada t = 0, T/8, T/4, 3T/8, dan T/2 untuk memperlihatkan ayunan stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat sketsa berlapis yang menunjukkan tali selalu diam di simpul dan berayun penuh di perut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada t = 0: cos 0 = 1 (simpangan penuh +2A sin kx).</li>
    <li>Pada t = T/4: cos(π/2) = 0 (tali lurus mendatar sesaat di seluruh x!).</li>
    <li>Pada t = T/2: cos π = −1 (bentuk terbalik −2A sin kx).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh titik pada satu segmen di antara dua simpul berurutan berosilasi sefase dan melewati garis kesetimbangan y = 0 secara serempak pada waktu t = (2m+1)T/4. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung periode T = 2π/ω. 2. Evaluasi faktor waktu cos(ωt) pada lima waktu sampel 0, T/8, T/4, 3T/8, dan T/2. 3. Sketsa kurva sin(kx) diskalakan dengan nilai cos(ωt) masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = 2 sin(πx) cos(4πt), T = 0,5 s. Di t = 0 tali berbentuk +2 sin(πx); di t = 0,125 s tali datar (y = 0); di t = 0,25 s tali berbentuk −2 sin(πx). Latihan: Gambar lima lapis potret sesaat untuk y = 4 sin(x) cos(2t) pada x ∈ [0, 2π].</p>
  <h4>Batas Cakupan</h4>
  <p>Sketsa mengabaikan pemanjangan elastis kecil dari panjang busur tali.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas makna faktor ruang-waktu terpisah dari Subbab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tidak pernah ada saat di mana seluruh tali lurus mendatar.</p>
  </details>
  <details>
  <summary><h3>D. Syarat batas tali terikat kedua ujung dan harmonik ke-n</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan panjang tali L dengan kelipatan setengah panjang gelombang L = n(λ/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang gelombang λ_n dan frekuensi normal f_n untuk modus harmonik ke-n pada tali terikat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung x = 0 dan x = L wajib menjadi simpul: sin(kL) = 0 ⇒ k_n = nπ/L.</li>
    <li>Panjang gelombang harmonik: λ_n = 2L/n.</li>
    <li>Frekuensi harmonik: f_n = n·f₁ dengan f₁ = v/(2L).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada tali sepanjang L yang terikat kaku di kedua ujungnya, hanya gelombang berdiri berbilangan bulat n ≥ 1 yang diizinkan: λ_n = 2L/n dan f_n = n·(v/2L). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan L dan n (n = 1 nada dasar, n = 2 harmonik ke-2/nada atas ke-1, dst.). 2. Hitung λ_n = 2L/n. 3. Hitung f_n = n·f₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tali L = 1,2 m memiliki cepat rambat gelombang v = 60 m/s. Nada dasar f₁ = 60/(2·1,2) = 25 Hz; harmonik ke-3 memiliki λ₃ = 0,8 m dan f₃ = 75 Hz. Latihan: Tentukan frekuensi dan lokasi seluruh simpul untuk harmonik ke-4 pada tali sepanjang 2 m dengan f₁ = 15 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Model mengasumsikan tali sangat tipis dan lentur ideal tanpa kekakuan lentur.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan peran langsung penyelesaian trigonometri sin(kL) = 0 dalam akustik musik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut harmonik ke-2 sebagai 'nada atas ke-2' padahal harmonik ke-2 adalah nada atas PERTAMA.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan cepat rambat gelombang pada tali dan pipa</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana perubahan syarat batas ujung terbuka mengubah rumus menjadi harmonik ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pola gelombang berdiri ujung tertutup-tertutup vs tertutup-terbuka (sin(kL) = ±1).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ujung tertutup-terbuka memiliki simpul di x = 0 dan perut di x = L.</li>
    <li>Syarat batas cos(kL) = 0 atau |sin(kL)| = 1 menghasilkan L = (2m−1)(λ/4).</li>
    <li>Hanya harmonik ganjil (n = 1, 3, 5, ...) yang muncul.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pipa organa tertutup satu ujung sepanjang L, syarat batas menghasilkan panjang gelombang yang diizinkan λ_n = 4L/n untuk bilangan bulat ganjil n = 1, 3, 5, ... saja. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah kedua ujung bertipe sama (terikat-terikat/terbuka-terbuka → L = nλ/2) atau berbeda (tertutup-terbuka → L = nλ/4 dengan n ganjil). 2. Hitung λ_n dan f_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pipa sepanjang L = 0,5 m tertutup di satu ujung memiliki λ₁ = 4(0,5) = 2,0 m dan λ₃ = 2,0/3 ≈ 0,67 m (tidak ada harmonik genap). Latihan: Bandingkan tiga frekuensi terendah dari dua pipa sepanjang 1 m (satu terbuka kedua ujung, satu tertutup satu ujung) bila v = 340 m/s.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi ujung pipa (end correction) akibat geometri radius lubang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian superposisi gelombang Bab 1–6 sebelum memasuki pemodelan data periodik Bab 7–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus L = nλ/2 untuk pipa tertutup satu ujung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konsep Model Periodik dari Data Empiris</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeser fokus dari teori gelombang menuju pemodelan data nyata yang berulang (suhu harian, pasang surut, jam matahari). Materi berfokus pada pemeriksaan awal pola periodik data dan peran empat parameter (A, B, C, D) sebelum masuk ke teknik estimasi rinci di Bab 9–10.</p>
  <details>
  <summary><h3>A. Ciri data deret waktu yang cocok dimodelkan sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah data empiris memperlihatkan osilasi teratur di sekitar garis tengah stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan data periodik murni, data periodik bertren, dan data acak non-periodik dari plot deret waktu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola berulang dengan jarak antar puncak hampir seragam.</li>
    <li>Amplitudo fluktuasi yang relatif konstan sepanjang siklus.</li>
    <li>Pemisahan antara osilasi periodik dan tren naik/turun jangka panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model sinusoidal tunggal y(t) = A cos(B(t − C)) + D sesuai bila data deret waktu memiliki siklus berulang stabil, rentang osilasi simetris terhadap garis tengah konstan D, dan tanpa lonjakan tajam tak berpola. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot pasangan data (t, y). 2. Periksa jarak antar puncak berurutan (apakah konsisten). 3. Periksa tinggi puncak dan lembah (apakah datar atau menanjak). 4. Putuskan apakah model sinusoidal tunggal memadai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu udara rata-rata bulanan sepanjang 5 tahun berulang setiap 12 bulan di sekitar 27°C sehingga cocok untuk model sinusoidal; sebaliknya, harga saham harian tidak periodik tetap. Latihan: Klasifikasikan mana yang cocok dimodelkan sinusoidal tunggal: (a) panjang siang harian setahun, (b) jumlah populasi eksponensial, (c) tinggi gelombang pasang surut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model SARIMA atau dekomposisi musiman statistik tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka bagian kedua buku (pemodelan periodik Bab 7–12) setelah teori gelombang Bab 1–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan model sinusoidal pada data yang memiliki tren pertumbuhan kuat tanpa memisahkan tren linearnya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Makna fisis empat parameter y = A cos(B(t − C)) + D</h3></summary>
  <p><strong>Catatan:</strong> Memetakan setiap parameter aljabar A, B, C, dan D langsung ke besaran fisis yang terbaca dari tabel data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan arti fisis dan satuan dari A, B, C, dan D dalam berbagai konteks fenomena periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>D: garis tengah (rata-rata antara puncak dan lembah), bersatuan sama dengan y.</li>
    <li>A: amplitudo (setengah selisih puncak ke lembah), bersatuan sama dengan y.</li>
    <li>B = 2π/T: frekuensi angular (rad per satuan waktu); C: waktu terjadinya puncak pertama (bersatuan sama dengan t).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bentuk standar y(t) = A cos(B(t − C)) + D (dengan A, B positif), parameter D = (y_max + y_min)/2, A = (y_max − y_min)/2, T = 2π/B, dan C adalah geseran fase horizontal tempat kosinus mencapai maksimum pertamanya. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai nilai maksimum y_max dan minimum y_min dari data. 2. Hitung D dan A. 3. Ukur periode T lalu hitung B = 2π/T. 4. Baca waktu terjadinya y_max sebagai nilai C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model suhu T(m) = 4 cos((π/6)(m − 7)) + 26 berarti suhu rata-rata 26°C, berfluktuasi ±4°C (antara 22°C dan 30°C), bersiklus 12 bulan, dan memuncak pada bulan ke-7 (Juli). Latihan: Tafsirkan keempat parameter pada model pasang surut h(t) = 1,8 cos((π/6,2)(t − 3)) + 2,5 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila memakai fungsi sinus y = A sin(B(t − C_s)) + D, nilai C_s merupakan waktu saat grafik melewati garis tengah D sambil menanjak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan transformasi grafik Buku 06 dengan bahasa pemodelan data.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca parameter C dari bentuk unfactored cos(Bt − C) langsung sebagai waktu puncak (seharusnya waktu puncak adalah C/B!).</p>
  </details>
  <details>
  <summary><h3>C. Mengenali fenomena derau (noise) pada pengukuran nyata</h3></summary>
  <p><strong>Catatan:</strong> Membedakan variasi acak kecil akibat alat ukur atau cuaca dari pola gelombang sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa titik data nyata tidak pernah jatuh tepat 100% di atas kurva model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Selisih residual rᵢ = y_aktual(tᵢ) − y_model(tᵢ).</li>
    <li>Pengaruh cuaca sesaat pada data suhu atau angin pada data pasang surut.</li>
    <li>Menghindari overfitting ekstrem terhadap satu titik pencilan (outlier).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residual adalah deviasi vertikal antara pengamatan empiris dan prediksi model: rᵢ = yᵢ − ŷ(tᵢ). Pada model periodik yang baik, residual berpola acak kecil di sekitar nol. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan titik data dengan prediksi model. 2. Tandai bila ada satu titik ekstrem menyimpang jauh (outlier). 3. Gunakan pola menyeluruh seluruh siklus untuk menaksir parameter, bukan hanya satu pasang titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 11 titik data suhu bulanan sangat dekat kurva namun satu hari badai tercatat turun 6°C dari biasanya, maka titik badai itu diperlakukan sebagai gangguan acak dan tidak menurunkan taksiran D secara ekstrem. Latihan: Hitung residual untuk 4 titik bila model ŷ(t) = 2 cos(πt/2) + 5 dan data y = [7,2; 4,8; 2,9; 5,3] pada t = 0, 1, 2, 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode statistika regresi kuadrat terkecil non-linear secara matematis (hanya perkenalan evaluasi galat di Bab 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar kewaspadaan pemodelan untuk Bab 9 (amplitudo), Bab 10 (periode), dan Bab 17 (galat).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah amplitudo model semata-mata agar melewati satu titik pencilan ekstrim.</p>
  </details>
  <details>
  <summary><h3>D. Menjaga konsistensi satuan waktu dan sudut</h3></summary>
  <p><strong>Catatan:</strong> Mencegah galat fatal akibat mencampurkan jam, menit, bulan, dan radian/derajat dalam satu rumus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan satuan eksplisit untuk B, t, C, A, dan D pada setiap persamaan model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satuan B wajib radian per satuan waktu (mis. rad/jam atau rad/bulan).</li>
    <li>Satuan C wajib identik dengan satuan peubah bebas t.</li>
    <li>Argumen B(t − C) bersifat tak berdimensi sudut (radian).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam setiap persamaan model periodik y(t) = A cos(B(t − C)) + D, pasangan (t, C) wajib bersatuan identik dan hasil perkalian B(t − C) wajib bernilai radian agar konsisten dengan fungsi trigonometri baku. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan satuan waktu t (mis. jam sejak tengah malam). 2. Konversi seluruh titik waktu (mis. 06:30 menjadi 6,5 jam). 3. Hitung B = 2π/T dalam satuan rad/jam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jam ditulis 02:15, dalam satuan jam nilainya t = 2,25 (bukan 2,15!). Untuk periode T = 12 jam, B = 2π/12 = π/6 rad/jam. Latihan: Konversi 04:45, 13:30, dan 21:20 ke jam desimal untuk dipakai pada model pasang surut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk konversi satuan waktu standar (menit/jam/hari/bulan).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga kebersihan satuan sebelum masuk ke soal cerita pasang surut Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan jam 02:30 sebagai angka desimal 2,30 sehingga salah waktu sebesar 12 menit.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja lima langkah membangun model periodik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan standar: plot data → taksir T & B → taksir D & A → pilih fungsi & C → validasi residual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengikuti alur sistematis lima langkah untuk membangun model dari tabel data mentah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Identifikasi siklus & plot kasar.</li>
    <li>Langkah 2: Taksir D dan A dari ekstremum.</li>
    <li>Langkah 3: Taksir T dan B; Langkah 4: Tentukan fungsi sin/cos & fase C; Langkah 5: Evaluasi galat terhadap data sisa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstruksi model periodik mengikuti prinsip dekomposisi terstruktur: penentuan skala vertikal (A, D) dipisahkan dari penentuan skala horizontal (B, C) lalu diverifikasi terhadap seluruh titik data. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot data atau baca daftar nilai. 2. Hitung D dan A. 3. Hitung T dan B = 2π/T. 4. Pilih cos atau sin lalu hitung C. 5. Uji minimal tiga titik yang tidak dipakai menghitung parameter.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data tinggi kincir angin r = 10 m, pusat 15 m, T = 20 s, mulai di titik terendah pada t = 0: D = 15, A = −10 (cos terbalik), B = π/10, C = 0 → h(t) = −10 cos(πt/10) + 15. Uji t = 10 s → h(10) = −10(−1) + 15 = 25 m (titik puncak!). Latihan: Terapkan 5 langkah untuk kincir berjari-jari 8 m, pusat 12 m, T = 16 s, mulai di tengah menanjak.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini mengasumsikan osilasi harmonik murni (satu frekuensi tunggal).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan peta jalan bagi Bab 8 sampai Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung nilai C sebelum nilai B ditentukan sehingga geseran fase salah skala.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Memilih Fungsi Pemodelan: Sinus vs Kosinus dan Bentuk Refleksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membantu pembaca memilih bentuk fungsi paling efisien—cos, −cos, sin, atau −sin—berdasarkan titik awal data (t = 0). Dibahas pula pembuktian bahwa keempat pilihan itu menghasilkan kurva yang sama persis apabila fase C disesuaikan.</p>
  <details>
  <summary><h3>A. Empat pilihan jangkar titik awal pada t = 0</h3></summary>
  <p><strong>Catatan:</strong> Memilih fungsi yang membuat konstanta geseran fase C sama dengan nol agar rumus paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih di antara +cos, −cos, +sin, dan −sin sesuai kondisi awal t = 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>t = 0 di maksimum → +A cos(Bt) + D.</li>
    <li>t = 0 di minimum → −A cos(Bt) + D.</li>
    <li>t = 0 di garis tengah naik → +A sin(Bt) + D; turun → −A sin(Bt) + D.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Memilih basis fungsi yang selaras dengan titik jangkar t = 0 menghilangkan kebutuhan geseran fase C sehingga meminimalkan risiko kesalahan tanda. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Amati nilai y(0) terhadap garis tengah D. 2. Jika di puncak/lembah, gunakan ±cos. 3. Jika tepat di garis tengah, amati arah gerak berikutnya (naik/turun) untuk memilih ±sin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penumpang bianglala naik dari titik terendah pada t = 0 paling sederhana dimodelkan dengan −A cos(Bt) + D. Latihan: Pilih fungsi paling ringkas (C = 0) untuk empat fenomena: (a) pegas dilepas dari titik tertinggi, (b) arus AC nol mulai menanjak, (c) pasang surut mulai surut dari tengah, (d) suhu tahunan mulai di dingin terendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Pilihan ini hanya untuk kemudahan penulisan; secara matematis keempat bentuk sepenuhnya ekuivalen dengan fase C berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Langkah 4 pada alur kerja Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memaksa memakai +sin dengan geseran fase rumit padahal data jelas dimulai di puncak atau lembah.</p>
  </details>
  <details>
  <summary><h3>B. Menyetarakan model sinus dan kosinus dengan geseran T/4</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa mengubah +cos menjadi +sin hanya membutuhkan geseran fase sebesar seperempat periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi model y = A cos(B(t − C_c)) + D menjadi A sin(B(t − C_s)) + D secara eksak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena cos(u) = sin(u + π/2), maka cos(B(t − C_c)) = sin(B(t − (C_c − T/4))).</li>
    <li>Pergeseran ke kiri sebesar T/4 pada waktu C_s = C_c − T/4.</li>
    <li>Verifikasi kesamaan nilai pada tiga titik uji.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan identitas sudut berelasi sin(θ + π/2) = cos θ dan hubungan B·(T/4) = π/2, maka C_s ≡ C_c − T/4 (mod T) menghasilkan kurva yang identik 100% di seluruh t ∈ ℝ. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi periode T dan waktu puncak C_c. 2. Hitung T/4. 3. Kurangkan: C_s = C_c − T/4. 4. Substitusikan ke bentuk A sin(B(t − C_s)) + D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model h(t) = 3 cos((π/6)(t − 4)) + 5 memiliki T = 12 dan T/4 = 3. Maka C_s = 4 − 3 = 1, sehingga ekuivalen dengan h(t) = 3 sin((π/6)(t − 1)) + 5. Uji di t = 4: cos(0) = 1 dan sin(π/2) = 1. Latihan: Ubah T(m) = 5 cos((π/6)(m − 7)) + 22 menjadi bentuk +sin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk fungsi non-sinusoidal seperti gelombang segitiga atau gergaji.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan identitas kofungsi Buku 04 dengan kesetaraan model Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan T/4 (bukan mengurangkan) saat mengonversi cos ke sin sehingga gelombang bergeser setengah periode dari seharusnya.</p>
  </details>
  <details>
  <summary><h3>C. Mengubah refleksi −cos menjadi +cos bergeser T/2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa tanda negatif di depan amplitudo setara dengan geseran fase setengah periode T/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan tanda negatif di depan A untuk memenuhi konvensi standar amplitudo positif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identitas −cos(u) = cos(u ± π).</li>
    <li>Geseran waktu sebesar ±T/2 karena B·(T/2) = π.</li>
    <li>Penggunaan nilai C dalam rentang satu siklus [0, T).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap kurva periodik berperiode T, refleksi vertikal terhadap garis tengah −A cos(B(t − C)) + D identik dengan +A cos(B(t − (C ± T/2))) + D. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah −A menjadi +A. 2. Tambahkan atau kurangkan T/2 pada konstanta fase C. 3. Pastikan nilai C baru berada di [0, T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: h(t) = −10 cos((π/10)t) + 15 (T = 20, T/2 = 10) ekuivalen dengan h(t) = 10 cos((π/10)(t − 10)) + 15. Puncak terjadi di t = 10 s. Latihan: Hilangkan tanda negatif pada y = −4 cos((π/3)(t − 1)) + 8 dan y = −6 sin((π/4)t) + 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada model −sin, pergeseran juga sebesar T/2 karena −sin u = sin(u ± π).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 2.D (amplitudo positif) dengan pemodelan praktis Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda garis tengah D ikut menjadi negatif saat menghilangkan tanda minus pada A.</p>
  </details>
  <details>
  <summary><h3>D. Menangani kondisi awal yang bukan puncak, lembah, atau tengah</h3></summary>
  <p><strong>Catatan:</strong> Mencari fase C bila pengamatan dimulai di nilai antara (mis. y(0) = D + A/2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan kosinus dasar untuk menentukan geseran fase C dari satu titik nilai antara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi t = 0 ke y(0) = A cos(−BC) + D = A cos(BC) + D.</li>
    <li>Periksa arah naik/turun pada t = 0 untuk menentukan tanda C (karena cos genap memberi dua kandidat!).</li>
    <li>Uji titik berikutnya t₁ untuk mengunci satu model tepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika y(0) diketahui di antara minimum dan maksimum, persamaan cos(BC) = (y(0) − D)/A memiliki dua solusi dalam satu periode. Arah perubahan (naik vs turun) di t = 0 menentukan tanda C secara unik. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r = (y(0) − D)/A ∈ (−1, 1). 2. Cari θ₀ = arccos(r) ∈ (0, π). 3. Jika grafik naik menuju puncak setelah t = 0, maka C = +θ₀/B; jika turun dari puncak yang sudah lewat, maka C = −θ₀/B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: D = 10, A = 4, T = 12 (B = π/6). Pada t = 0, y(0) = 12 dan sedang menanjak. r = 2/4 = 0,5 → θ₀ = π/3. Karena sedang menuju puncak, puncak berada di C = +(π/3)/(π/6) = +2. Maka y = 4 cos((π/6)(t − 2)) + 10. Latihan: Tentukan C bila y(0) = 12 tetapi sedang menurun.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila hanya diberikan nilai y(0) tanpa informasi arah naik/turun, model tidak tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode penentuan parameter lengkap untuk soal cerita Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil C negatif saat data masih menanjak menuju puncak.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan kepraktisan beberapa model ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menilai mengapa empat model berbeda dapat memperoleh nilai galat identik terhadap data yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara komputasi bahwa dua model berbeda penulisan (sin dan cos) memberi prediksi sama di setiap t.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kesetaraan pada minimal tiga titik waktu berbeda.</li>
    <li>Standar keterbacaan: utamakan A positif dan C terkecil dalam [0, T).</li>
    <li>Menghindari kebingungan saat mencocokkan kunci jawaban model.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua ekspresi sinusoidal berbeda bentuk disebut ekuivalen apabila seluruh nilai keluarannya identik pada domain t ∈ ℝ, meski parameter (fungsi, C) tampak berbeda. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih tiga titik uji bukan nol (mis. t = 0, T/6, T/3). 2. Evaluasi kedua persamaan model. 3. Periksa kecocokan nilai atau buktikan lewat identitas sudut berelasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model 1: 4 cos((π/4)(t − 2)) + 3 dan Model 2: 4 sin((π/4)t) + 3. Di t = 0, 2, 4 keduanya menghasilkan 3, 7, 3. Latihan: Buktikan bahwa y₁ = 5 cos(2t − π) + 1 dan y₂ = −5 cos(2t) + 1 identik secara aljabar.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan model sinusoidal tunggal; perbandingan model sinusoidal vs polinomial bukan topik bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah salah penilaian saat memeriksa dua bentuk jawaban benar di Bab 12 dan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan dua rumus berbeda salah hanya karena satu menggunakan sin dan satu menggunakan cos.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Menaksir Amplitudo dan Garis Tengah dari Data Empiris</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur menaksir skala vertikal model periodik: amplitudo A dan garis tengah D. Dibahas metode pasangan ekstremum, metode rata-rata siklus penuh, serta cara mengatasi data yang tidak menyertakan titik puncak eksak.</p>
  <details>
  <summary><h3>A. Menaksir A dan D dari pasangan ekstremum (y_max, y_min)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus standar A = (y_max − y_min)/2 dan D = (y_max + y_min)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplitudo A dan garis tengah D beserta satuannya dari data ekstremum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang total (range) = y_max − y_min = 2A.</li>
    <li>D adalah titik tengah aritmetika ekstremum.</li>
    <li>A adalah jarak dari D ke salah satu ekstremum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data periodik yang mencakup titik puncak dan lembah sesungguhnya, taksiran dasar adalah A = (y_max − y_min)/2 dan D = (y_max + y_min)/2. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai tertinggi y_max dan terendah y_min. 2. Hitung selisihnya lalu bagi dua untuk A. 3. Jumlahkan keduanya lalu bagi dua untuk D. 4. Verifikasi D + A = y_max dan D − A = y_min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data pasang surut mencatat pasang tertinggi 3,8 m dan surut terendah 0,6 m. Diperoleh A = (3,8 − 0,6)/2 = 1,6 m dan D = (3,8 + 0,6)/2 = 2,2 m. Latihan: Hitung A dan D bila suhu harian berayun antara 19,4°C dan 31,8°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat bila titik maksimum dan minimum sesungguhnya berhasil terekam dan bukan pencilan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur standar dalam Langkah 2 Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut selisih total (y_max − y_min = 3,2 m) sebagai amplitudo padahal amplitudo adalah setengahnya (1,6 m).</p>
  </details>
  <details>
  <summary><h3>B. Menaksir garis tengah D memakai rata-rata satu siklus penuh</h3></summary>
  <p><strong>Catatan:</strong> Menghindari bias pencilan dengan menghitung rata-rata aritmetika seluruh titik berselang waktu seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan mean satu siklus penuh sebagai penaksir D yang lebih tahan derau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah nilai sinusoidal pada titik-titik berjarak seragam dalam satu periode penuh tepat sama dengan 0.</li>
    <li>Oleh sebab itu rata-rata n titik seragam ≈ D.</li>
    <li>Harus tepat satu siklus penuh (jangan memotong sebagian siklus).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n ≥ 3 titik sampel berjarak seragam pada satu periode penuh tᵢ = t₀ + (i/n)T (i = 0, …, n−1), berlaku Σ cos(B(tᵢ − C)) = 0 sehingga rata-rata yᵢ tepat sama dengan D. Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan data mencakup tepat satu periode (atau kelipatan bulat periode) dengan jeda waktu tetap. 2. Jumlahkan seluruh nilai yᵢ lalu bagi dengan banyaknya data n. 3. Bandingkan dengan hasil (y_max + y_min)/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat sampel kuartalan (jarak T/4) bernilai [20, 28, 22, 14]. Rata-ratanya = 84/4 = 21. Gunakan D ≈ 21 meski sampel belum tentu tepat mengenai puncak. Latihan: Bandingkan taksiran D lewat ekstremum vs rata-rata pada 12 data suhu bulanan sintetis [24, 25, 27, 29, 30, 29, 27, 25, 24, 23, 22, 23].</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan memasukkan titik ulangan ujung siklus (mis. Januari awal sekaligus Januari akhir) agar rata-rata tidak berat sebelah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.A untuk menghadapi derau data Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan 13 titik data (Januari sampai Januari tahun depan) saat menghitung rata-rata tahunan 12 bulan.</p>
  </details>
  <details>
  <summary><h3>C. Mengukur amplitudo lewat rata-rata selisih absolut atau kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Menaksir amplitudo saat puncak dan lembah tidak jatuh tepat pada jam pencatatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung taksiran amplitudo RMS (root-mean-square) A ≈ √2 · σ_y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk gelombang sinusoidal murni, simpangan baku (deviasi RMS) dari garis tengah adalah A/√2.</li>
    <li>Maka taksiran amplitudo A = √2 · √[(1/n)Σ(yᵢ − D)²].</li>
    <li>Ketahanan lebih baik terhadap pencuplikan kasar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai efektif (root-mean-square / RMS) simpangan gelombang sinusoidal terhadap garis tengahnya adalah y_rms = A/√2 ≈ 0,707 A, sehingga amplitudo puncak dapat dipulihkan lewat A = √2 · y_rms. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung garis tengah D. 2. Hitung kuadrat deviasi (yᵢ − D)² untuk tiap titik dalam satu siklus penuh. 3. Hitung rata-ratanya lalu tarik akar kuadrat untuk y_rms. 4. Kalikan √2 ≈ 1,414 untuk memperoleh A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat sampel [20, 28, 20, 12] dengan D = 20 memberi deviasi [0, 8, 0, −8]. Rata-rata kuadrat = (0 + 64 + 0 + 64)/4 = 32 → y_rms = √32 ≈ 5,66 → A = √2·√32 = √64 = 8! Latihan: Hitung taksiran amplitudo RMS untuk data [10, 15, 10, 5] dan bandingkan dengan ekstremumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan sampel seragam tepat sepanjang satu siklus penuh (atau kelipatan bulatnya).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan statistika deviasi dasar dengan fisika gelombang AC (tegangan puncak vs efektif).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan nilai y_rms dengan √2 sehingga melaporkan nilai RMS yang terlalu kecil 29% sebagai amplitudo puncak.</p>
  </details>
  <details>
  <summary><h3>D. Efek pencuplikan kasar terhadap kehilangan tinggi puncak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pencatatan setiap 3 jam dapat menghasilkan y_max tercatat lebih rendah dari puncak asli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan batas selisih antara puncak terekam dan puncak sesungguhnya saat titik puncak jatuh di antara dua pengamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika sampel jatuh di jarak Δt/2 dari puncak, simpangan turun menjadi A cos(BΔt/2).</li>
    <li>Misalnya selang 3 jam pada siklus 12 jam (Δt = T/4): kasus terburuk puncak terekam hanya A cos(π/4) ≈ 0,707 A.</li>
    <li>Semakin rapat jeda pencatatan, semakin kecil kehilangan puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pengamatan berjeda waktu tetap Δt, kesalahan fase maksimum ke titik puncak terdekat adalah Δt/2, sehingga puncak teramati memenuhi A cos(πΔt/T) ≤ y_max − D ≤ A. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio jarak sampel terhadap periode Δt/T. 2. Evaluasi cos(πΔt/T) sebagai fraksi minimum tinggi puncak yang pasti terekam. 3. Gunakan Subbab 9.C untuk koreksi bila pencuplikan terlalu jarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siklus pasang surut T = 12 jam dicatat setiap Δt = 2 jam. Fraksi minimum = cos(π·2/12) = cos(π/6) = √3/2 ≈ 0,866 (berpotensi kehilangan hingga 13,4% amplitudo!). Latihan: Berapa kehilangan maksimum jika dicatat setiap 1 jam pada siklus 12 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal batas Nyquist-Shannon berada di ranah Pemrosesan Sinyal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman keterbatasan metode ekstremum Subbab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Meyakini bahwa data tertinggi di dalam tabel pasti adalah puncak matematis sesungguhnya.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir A dan D dengan data dua ekstremum berlainan siklus</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus ketika siklus pertama mencatat puncak lebih tinggi dari siklus kedua akibat derau kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan median atau rata-rata beberapa puncak (ȳ_max) dan lembah (ȳ_min) agar estimasi lebih stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ambil rata-rata semua puncak lokal sebagai ȳ_max.</li>
    <li>Ambil rata-rata semua lembah lokal sebagai ȳ_min.</li>
    <li>Hitung A = (ȳ_max − ȳ_min)/2 dan D = (ȳ_max + ȳ_min)/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Merata-ratakan ekstremum lintas beberapa siklus (k siklus) menurunkan simpangan baku galat acak sebesar faktor 1/√k dibandingkan hanya mengambil satu pasang nilai terbesar dan terkecil mutlak. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai seluruh puncak lokal dan seluruh lembah lokal. 2. Hitung rata-rata puncak ȳ_max dan rata-rata lembah ȳ_min. 3. Substitusikan keduanya ke rumus A dan D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga puncak pasang tercatat [3,6; 3,9; 3,7] m (ȳ_max = 3,73 m) dan tiga lembah [0,5; 0,7; 0,6] m (ȳ_min = 0,60 m). Maka A ≈ 1,57 m dan D ≈ 2,17 m. Latihan: Hitung A dan D dari empat siklus suhu maksimum [31, 33, 30, 32]°C dan minimum [21, 20, 22, 21]°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah apabila data tidak mengalami perubahan amplitudo sistematis (peluruhan atau pertumbuhan).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis data multi-siklus pada Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil nilai tertinggi mutlak (3,9) dan terendah mutlak (0,5) yang memperbesar amplitudo secara semu.</p>
  </details>
  <details>
  <summary><h3>F. Uji kewajaran fisik atas hasil taksiran A dan D</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas D − A ≥ 0 untuk besaran fisis yang mustahil negatif (seperti kedalaman air atau konsumsi listrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi apakah nilai taksiran A dan D masuk akal secara domain fisik fenomena.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kedalaman air, jumlah energi listrik, dan intensitas cahaya wajib non-negatif (D − A ≥ 0).</li>
    <li>Suhu dalam °C boleh negatif, tetapi tidak boleh melewati batas fisik ekstrem.</li>
    <li>Kewajaran D terhadap median data.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap model periodik fisis wajib memenuhi batas domain fisik: untuk besaran tak-negatif y(t) ≥ 0, pasangan parameter harus mematuhi D ≥ A (sehingga D − A ≥ 0). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas minimum model y_min = D − A dan maksimum y_max = D + A. 2. Bandingkan dengan batas fisis masalah. 3. Jika melanggar batas fisik, periksa kembali apakah terdapat kesalahan hitung pada D atau A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model kedalaman air h(t) = 3,5 cos(Bt) + 2,5 m memberi nilai minimum −1,0 m (mustahil!), menandakan kemungkinan amplitudo 3,5 m keliru dicatat dari selisih total. Latihan: Periksa kelayakan model beban listrik P(t) = 60 cos(Bt) + 50 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada model pasang surut berbasis referensi muka air surut rendah (LAT), nilai negatif sesekali mungkin terjadi untuk surut astronomis ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pagar validasi sebelum lanjut ke Bab 10 (periode).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya fokus pada bentuk kurva matematika tanpa memeriksa apakah nilai negatif dari model masuk akal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Menaksir Periode dan Frekuensi Angular dari Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik menentukan periode T dan frekuensi angular B = 2π/T secara presisi dari tabel waktu pengamatan. Perhatian khusus diberikan pada jarak antar puncak, jarak puncak ke lembah (setengah periode), dan pengurangan galat lewat multi-siklus.</p>
  <details>
  <summary><h3>A. Menaksir T dari jarak antar puncak atau lembah berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih waktu dua puncak lokal terdekat (t₂ − t₁) untuk memperkirakan satu periode penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur periode T dari pasangan puncak maupun lembah dan mengonversinya menjadi B = 2π/T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>T = t_puncak2 − t_puncak1.</li>
    <li>Bisa pula dari dua lembah berurutan: T = t_lembah2 − t_lembah1.</li>
    <li>Perhitungan B = 2π/T dengan menjaga satuan radian/waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode fundamental T adalah interval waktu terkecil antara dua keadaan puncak (atau dua keadaan lembah) yang berurutan. Frekuensi angular B = 2π/T. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca waktu puncak pertama t₁ dan puncak kedua t₂. 2. Hitung selisih T = t₂ − t₁. 3. Hitung B = 2π/T dalam satuan radian per satuan waktu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasang tinggi terjadi pukul 04:15 (4,25 jam) dan pasang tinggi berikutnya pukul 16:45 (16,75 jam). T = 16,75 − 4,25 = 12,5 jam, sehingga B = 2π/12,5 = 4π/25 ≈ 0,5027 rad/jam. Latihan: Tentukan T dan B jika dua suhu terendah terjadi pada tanggal 10 Januari dan 10 Januari tahun berikutnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika hanya ada dua titik, galat bacaan pada satu titik langsung menggeser nilai T sepenuhnya.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi estimasi vertikal Bab 9 dengan skala horizontal T dan B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan B = 2π·T (mengali) alih-alih B = 2π/T (membagi).</p>
  </details>
  <details>
  <summary><h3>B. Menaksir T dari jarak puncak ke lembah (setengah periode)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan pasangan ekstremum berlawanan ketika data pengamatan hanya sepanjang setengah siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung T = 2 · |t_puncak − t_lembah| dan membedakannya dari perpotongan garis tengah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak ke lembah terdekat berjarak tepat T/2.</li>
    <li>Lembah ke garis tengah naik berikutnya berjarak T/4.</li>
    <li>Kegunaan saat tabel data hanya berdurasi 6 jam untuk siklus 12 jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam gelombang sinusoidal murni yang simetris, jarak waktu antara puncak dan lembah terdekat adalah setengah periode (T/2), sehingga T = 2·|t_max − t_min|. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat waktu maksimum t_max dan minimum terdekat t_min. 2. Hitung selisih waktu Δt = |t_max − t_min|. 3. Kalikan dua: T = 2Δt.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu harian terendah pukul 05:00 dan tertinggi pukul 17:00 (jarak 12 jam). Maka T = 2 × 12 = 24 jam, sehingga B = 2π/24 = π/12 rad/jam. Latihan: Pasang tertinggi terjadi pukul 02:30 dan surut terendah pukul 08:42; taksir periode T dan parameter B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku akurat pada fenomena asimetris (seperti durasi siang lebih cepat naik dibanding turun).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 10.A untuk data pengamatan singkat.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan selisih puncak-ke-lembah dengan angka 2 sehingga mengira periode pasang surut hanya 6 jam.</p>
  </details>
  <details>
  <summary><h3>C. Mengurangi galat taksiran T lewat rata-rata k siklus</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selang waktu dari puncak ke-1 sampai puncak ke-(k+1) lalu membaginya dengan k.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rentang waktu terpanjang multi-siklus untuk memperkecil ketidakpastian T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus T = (t_(k+1) − t_1) / k.</li>
    <li>Pengukuran langsung ujung-ke-ujung lebih presisi daripada merata-ratakan pembacaan pendek.</li>
    <li>Ketidakpastian periode turun sebanding 1/k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika k siklus penuh berlangsung dari puncak ke-1 di t₁ hingga puncak ke-(k+1) di t_(k+1), taksiran periode T = (t_(k+1) − t₁)/k mengurangi galat bacaan ujung sebesar faktor k. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung banyaknya siklus penuh k = (nomor puncak akhir − nomor puncak awal). 2. Ambil selisih waktu ujung-ke-ujung Δt = t_akhir − t_awal. 3. Bagi Δt dengan k untuk memperoleh T.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Puncak ke-1 tercatat pada t = 2,0 s dan puncak ke-11 tercatat pada t = 27,0 s. Ada k = 10 siklus (bukan 11!), sehingga T = (27,0 − 2,0)/10 = 2,50 s. Latihan: Jika 20 puncak berturut-turut teramati dalam selang 57 detik, hitung T, f, dan B.</p>
  <h4>Batas Cakupan</h4>
  <p>Memerlukan kepastian tidak ada satu siklus pun yang terlewat di tengah rekaman.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah efek galat bacaan kecil yang memperburuk ramalan di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selang waktu dengan 11 (banyaknya puncak) alih-alih 10 (banyaknya siklus di antara puncak ke-1 dan ke-11).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung periode dari perpotongan garis tengah D</h3></summary>
  <p><strong>Catatan:</strong> Menentukan periode dengan mencatat waktu saat kurva melintasi garis tengah D secara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan T dari dua perpotongan garis tengah searah (keduanya naik atau keduanya turun).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua perpotongan garis tengah berlawanan arah (naik lalu turun) berjarak T/2.</li>
    <li>Dua perpotongan searah (naik lalu naik lagi) berjarak tepat T.</li>
    <li>Keunggulan: kemiringan kurva paling curam di garis tengah sehingga waktu baca lebih tajam!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kurva sinusoidal, laju perubahan terbesar terjadi di garis tengah D (zero-crossing). Oleh sebab itu penentuan waktu perpotongan garis tengah memiliki resolusi lebih tinggi daripada pembacaan puncak yang landai. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan nilai garis tengah D. 2. Cari dua waktu t₁ dan t₂ saat data melintasi D dengan arah sama (keduanya naik). 3. Hitung T = t₂ − t₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konsumsi daya melewati rata-rata 50 MW sambil menanjak pada pukul 08:00 dan kembali melewati 50 MW sambil menanjak pada pukul 08:00 esok hari → T = 24 jam. Latihan: Jika kurva melewati D menanjak di t = 1,5 s dan menurun di t = 4,0 s, berapa periode T dan B?</p>
  <h4>Batas Cakupan</h4>
  <p>Sensitif terhadap derau vertikal bila D tidak tepat berada di tengah data.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan alternatif berpresisi tinggi terhadap metode puncak Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jarak dua perpotongan garis tengah yang berurutan selalu sama dengan satu periode T (seharusnya T/2).</p>
  </details>
  <details>
  <summary><h3>E. Mengenali fenomena aliasing ketika pencuplikan terlalu jarang</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya mencuplik sinyal berfrekuensi tinggi dengan jeda waktu terlalu panjang sehingga tampak sebagai periode palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali secara intuitif mengapa wajib ada lebih dari dua sampel per periode untuk menangkap T dengan benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika jeda Δt = T, seluruh titik data terbaca sama persis (tampak konstan!).</li>
    <li>Jika Δt sedikit lebih kecil atau besar dari T, muncul gelombang palsu berperiode panjang.</li>
    <li>Aturan praktis minimum: ambil minimal 8–12 titik per siklus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Agar gelombang periodik dapat direkonstruksi tanpa kesalahan frekuensi palsu (aliasing), laju pencuplikan minimal harus melebihi dua kali frekuensi gelombang (frekuensi Nyquist). Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jarak waktu pengamatan Δt terhadap perkiraan periode T. 2. Pastikan Δt jauh lebih kecil dari T/2 (idealnya Δt ≤ T/8). 3. Bila data hanya memiliki 1–2 titik per siklus, jangan langsung percaya pada periode semu yang terlihat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang pengamat mencatat tinggi pasang laut hanya setiap tepat 12 jam 25 menit (sama dengan periode pasang), permukaan laut akan tampak diam tidak pernah berubah! Latihan: Apa yang tampak jika gelombang berperiode 10 s difoto setiap tepat 5 s?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan konsep secara intuitif tanpa menurunkan transformasi Fourier waktu diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan isu pencuplikan kasar Bab 9.D dengan penentuan periode Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan periode panjang pada data jarang tanpa memeriksa apakah ada siklus cepat yang tersembunyi di antara pencatatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Ramalan Satu Periode ke Depan dan Evaluasi Fase</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan model sinusoidal yang sudah terbentuk untuk meramalkan nilai satu periode ke depan, menentukan waktu terjadinya ambang batas tertentu, serta memahami peluruhan akurasi ramalan jangka panjang.</p>
  <details>
  <summary><h3>A. Ekstrapolasi nilai satu periode ke depan</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat periodik f(t + T) = f(t) untuk memprediksi siklus berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung prediksi y(t + T) dan y(t + Δt) dari persamaan model yang telah dikalibrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invariansi satu siklus penuh: y(t + T) = y(t).</li>
    <li>Prediksi di titik antara memakai substitusi langsung.</li>
    <li>Syarat kestabilan kondisi lingkungan eksternal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam model periodik murni berperiode T, prediksi pada satu periode ke depan identik dengan siklus dasar: y(t + T) = y(t) untuk seluruh t dalam domain. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Reduksi waktu target t_f modulo T menjadi t₀ ∈ [0, T). 2. Evaluasi y(t₀) menggunakan rumus model. 3. Laporkan prediksi beserta catatan asumsi kestabilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model suhu T(m) = 4 cos((π/6)(m − 7)) + 26, prediksi bulan ke-19 (Juli tahun depan) sama dengan bulan ke-7 yaitu 30°C. Latihan: Prediksi tinggi pasang pada t = 18 jam jika h(t) = 1,8 cos((π/6)(t − 2)) + 2,5 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila tidak ada tren jangka panjang atau gangguan ekstrem musiman.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan parameter Bab 9–10 menjadi keluaran prediksi praktis.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka bulan besar tanpa memeriksa konsistensi fase satuan.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan waktu tercapainya nilai ambang batas</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan A cos(B(t − C)) + D = y_target pada satu periode [0, T).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kedua waktu dalam satu siklus saat model mencapai suatu ambang batas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Isolasi cos(B(t − C)) = (y_target − D)/A = r.</li>
    <li>Syarat ada solusi real: |r| ≤ 1.</li>
    <li>Dua solusi simetris terhadap waktu puncak C: t = C ± (1/B) arccos(r).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada satu siklus penuh di sekitar puncak C, nilai y_target ∈ (D − A, D + A) selalu tercapai tepat dua kali: sekali saat kurva naik dan sekali saat kurva turun. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung r = (y_target − D)/A. 2. Pastikan −1 ≤ r ≤ 1. 3. Hitung θ₀ = arccos(r). 4. Dapatkan t₁ = C − θ₀/B dan t₂ = C + θ₀/B lalu reduksi ke [0, T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk h(t) = 2 cos((π/6)(t − 4)) + 3 m, cari kapan h(t) = 4 m. Diperoleh r = 0,5 → θ₀ = π/3 → θ₀/B = 2 jam → t₁ = 2 jam dan t₂ = 6 jam. Latihan: Tentukan kapan h(t) = 2 m pada [0, 12).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika |r| lebih dari 1, nyatakan tidak ada solusi real (ambang di luar rentang osilasi).</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis rentang jam operasional pada soal cerita Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menuliskan satu waktu solusi arccos(r) dan melewatkan titik simetris keduanya.</p>
  </details>
  <details>
  <summary><h3>C. Menghitung durasi waktu di atas suatu ambang batas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lama jendela aman (misalnya berapa jam pelabuhan cukup dalam untuk kapal bersandar).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selang waktu total y(t) ≥ y_target di dalam satu periode penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Durasi di atas ambang = t₂ − t₁ = (2/B) arccos(r).</li>
    <li>Di atas garis tengah D, durasi tepat T/2.</li>
    <li>Di bawah garis tengah D, durasi lebih dari T/2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena simetri kosinus terhadap puncak C, lama waktu dalam satu periode di mana y(t) ≥ y_target adalah Δt = (2/B) arccos((y_target − D)/A). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari kedua waktu ambang t₁ dan t₂ yang mengapit puncak C. 2. Kurangkan Δt = t₂ − t₁. 3. Pastikan Δt ∈ [0, T].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari contoh Subbab 11.B (h ≥ 4 m di antara t = 2 dan t = 6 jam), pelabuhan aman dimasuki selama 4 jam dalam setiap siklus 12 jam. Latihan: Hitung durasi per siklus saat suhu T(t) = 6 cos((π/12)(t − 14)) + 26 berada di atas 29°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika ambang berada tepat di puncak (r = 1), durasi sesaat bernilai nol.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 11.B ke masalah keputusan operasional.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dua titik waktu yang mengapit lembah (bukan puncak) sehingga memperoleh durasi di bawah ambang.</p>
  </details>
  <details>
  <summary><h3>D. Propagasi pergeseran fase pada ramalan banyak siklus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana galat kecil pada periode ΔT menumpuk menjadi pergeseran fase besar setelah N siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung akumulasi keterlambatan puncak sebesar N · ΔT setelah N siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat 1 siklus: ΔT.</li>
    <li>Galat N siklus: N · ΔT (bertambah secara linear).</li>
    <li>Kapan ramalan benar-benar terbalik fase (N·ΔT = T/2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika periode model meleset sebesar ΔT terhadap periode nyata, setelah N siklus puncak prediksi bergeser sejauh N·ΔT; ketika N·ΔT = T/2, puncak prediksi tepat berhadapan dengan lembah nyata! Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan galat periode ΔT = |T_model − T_nyata|. 2. Kalikan N·ΔT untuk mencari geseran fase pada siklus ke-N. 3. Hitung N_balik = T / (2ΔT) untuk titik pembalikan total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pasang surut dimodelkan T = 12,0 jam padahal nyatanya 12,4 jam (ΔT = 0,4 jam), setelah hanya 15 siklus (~7,5 hari) ramalan sudah terbalik fase total (15×0,4 = 6,0 jam = T/2)! Latihan: Berapa hari sebelum ramalan meleset 3 jam bila ΔT = 0,25 jam?</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan batas alamiah ramalan jangka panjang dengan parameter aproksimasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa metode multi-siklus Bab 10.C sangat vital.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap galat 0,4 jam pada satu siklus selalu dapat diabaikan untuk ramalan sebulan ke depan.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa validasi ramalan sebelum pelaporan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan satuan, rentang nilai, dan batas asumsi telah diperiksa sebelum menyerahkan hasil prediksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit akhir atas nilai ramalan satu periode ke depan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek rentang: prediksi wajib berada di [D − A, D + A].</li>
    <li>Cek satuan: cocok dengan variabel y.</li>
    <li>Sertakan peringatan bila prediksi bersifat ekstrapolasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap nilai ramalan model periodik wajib memenuhi batas D − A ≤ ŷ(t) ≤ D + A serta mencantumkan interval waktu validitas asumsi kestabilan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan ŷ berada di dalam rentang [D − A, D + A]. 2. Verifikasi konsistensi nilai terhadap pola naik/turun siklus sebelumnya. 3. Laporkan nilai prediksi beserta asumsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika model memiliki D = 25°C dan A = 4°C, ramalan 31°C langsung tertolak karena di luar [21, 29]°C. Latihan: Susun tiga baris evaluasi validitas atas ramalan konsumsi listrik P(26) = 142 MW dari P(t) = 30 cos((π/12)(t − 19)) + 110 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interval kepercayaan statistik Bootstrap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup alur ramalan Bab 11 menuju tabel parameter Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil ramalan sebagai kepastian mutlak tanpa menyebut keterbatasan asumsi periodisitas konstan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Parameter Model Periodik dan Standarisasi Notasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun format tabel kerja standar untuk mendokumentasikan parameter model sinusoidal beserta satuan, sumber data, rumus hitung, dan hasil validasi. Tabel ini digunakan ulang pada latihan Bab 15 dan kajian kasus Bab 18.</p>
  <details>
  <summary><h3>A. Merancang kolom tabel parameter (A, B, C, D, T, f)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tata letak dokumentasi model yang lengkap dan mudah diaudit ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel parameter model enam baris dengan kolom nilai, satuan, dan metode estimasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom standar: Parameter | Simbol | Nilai | Satuan | Cara Perolehan.</li>
    <li>Memasukkan T (periode), f = 1/T (frekuensi), B = 2π/T, A, D, dan C.</li>
    <li>Mencantumkan bentuk basis fungsi (+cos, −cos, +sin, −sin).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi parameter model yang terstandar memisahkan besaran pengamatan primer (y_max, y_min, T, C) dari parameter turunan (A, D, B, f) agar mudah ditelusuri. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buat tabel 5 kolom. 2. Isi baris T, f, B, D, A, dan C. 3. Tambahkan satu baris persamaan akhir utuh di bawah tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk h(t) = 1,5 cos((π/6)(t − 3)) + 2,0 m: T = 12 jam, f = 1/12 siklus/jam, B = π/6 rad/jam, D = 2,0 m, A = 1,5 m, C = 3 jam. Latihan: Susun tabel parameter lengkap untuk T(m) = −5 cos((π/6)(m − 1)) + 24 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan interval galat parameter regresi matriks kovarians.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh definisi Bab 7–10 ke dalam satu templat baku.</p>
  <h4>Kesalahan umum</h4>
  <p>Meninggalkan kolom satuan kosong sehingga pembaca keliru memakai menit pada rumus berperiode jam.</p>
  </details>
  <details>
  <summary><h3>B. Konversi bentuk tak-terfaktor cos(Bt − φ) ke cos(B(t − C))</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah tafsir geseran fase dengan selalu memfaktorkan koefisien B ke luar tanda kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi bentuk cos(Bt − φ) menjadi cos(B(t − C)) dengan C = φ/B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>cos(Bt − φ) = cos(B(t − φ/B)).</li>
    <li>Geseran fase waktu C = φ/B (bersatuan waktu).</li>
    <li>Pembedaan istilah: φ adalah beda sudut fase (rad); C adalah geseran fase waktu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam bentuk tak-terfaktor y = A cos(Bt − φ) + D, waktu terjadinya puncak pertama adalah C = φ/B, bukan φ. Pemfaktoran B wajib dilakukan sebelum mengisi tabel parameter. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarkan koefisien B dari dalam argumen sudut. 2. Bagi konstanta sudut φ dengan B untuk memperoleh C = φ/B. 3. Uji t = C apakah benar menghasilkan argumen 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y = 4 cos(2t − π) + 1, B = 2 dan φ = π, sehingga C = π/2 (bukan π!). Uji: di t = π/2, 2(π/2) − π = 0 → maksimum! Latihan: Faktorkan 3 sin(πt/4 + π/2) − 2 dan tentukan C.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan B positif terlebih dahulu dengan sifat genap/ganjil bila koefisien t bertanda negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas peringatan penting Bab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membaca angka π sebagai geseran waktu pada cos(2t − π).</p>
  </details>
  <details>
  <summary><h3>C. Mengubah koefisien negatif pada waktu B menjadi positif</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat fungsi genap-ganjil untuk menormalisasi y = A cos(−Bt + φ) + D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghilangkan tanda negatif di depan peubah t sebelum membaca fase dan periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>cos(−u) = cos(u) (genap).</li>
    <li>sin(−u) = −sin(u) (ganjil).</li>
    <li>Aturan periode tetap T = 2π/|B|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap B positif, fungsi genap memberi cos(−Bt + φ) = cos(Bt − φ), sedangkan fungsi ganjil memberi sin(−Bt + φ) = −sin(Bt − φ). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Keluarkan tanda negatif dari seluruh argumen sudut. 2. Serap tanda minus untuk cos atau pindahkan ke depan amplitudo untuk sin. 3. Jika amplitudo menjadi negatif, geser fase sebesar π.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 5 cos(−2t + π/3) = 5 cos(2t − π/3) dengan B = 2, C = π/6. Latihan: Normalisasi y = 4 sin(−3t + π/2) menjadi bentuk A positif dan B positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku khusus pada fungsi sinusoidal; tidak berlaku untuk fungsi tanpa simetri paritas.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat genap-ganjil dari Buku 04 dalam normalisasi tabel parameter.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira periode fungsi y = cos(−2t) bernilai negatif (−π).</p>
  </details>
  <details>
  <summary><h3>D. Menghubungkan parameter tabel dengan bentuk kombinasi linear</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi y = A cos(B(t − C)) + D menjadi a cos(Bt) + b sin(Bt) + D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekspansi model fase C menjadi kombinasi linear cos dan sin tanpa fase.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>a = A cos(BC).</li>
    <li>b = A sin(BC).</li>
    <li>Keunggulan bentuk linear: mudah dijumlahkan dengan gelombang sefrekuensi lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Melalui rumus selisih sudut cos(Bt − BC) = (A cos BC) cos Bt + (A sin BC) sin Bt, setiap entri tabel parameter dapat ditulis sebagai kombinasi linear ortogonal. Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sudut fase φ = BC. 2. Hitung a = A cos φ dan b = A sin φ. 3. Periksa kembali √(a² + b²) = A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y = 10 cos(t − π/3) + 4 → a = 10 cos(π/3) = 5, b = 10 sin(π/3) = 5√3 → y = 5 cos t + 5√3 sin t + 4. Latihan: Ubah y = 4 cos(2t − π/4) ke bentuk a cos(2t) + b sin(2t).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kuadrat terkecil linear untuk mencari (a, b) dari data secara otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tabel Bab 12 kembali ke R-Formula Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar tanda plus/minus saat mengekspansi cos(Bt − φ).</p>
  </details>
  <details>
  <summary><h3>E. Audit cepat konsistensi tabel sebelum digunakan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa hubungan B·T = 2π, f·T = 1, dan nilai puncak D + A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan ketidakcocokan aritmetika di dalam tabel parameter dalam satu menit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek 1: B × T = 2π.</li>
    <li>Cek 2: y(C) = D + A (untuk basis +cos).</li>
    <li>Cek 3: y(C + T/2) = D − A.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat identitas konsistensi wajib pada setiap tabel parameter (+cos) adalah B·T = 2π, f·T = 1, y(C) = D + A, dan y(C + T/2) = D − A. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan nilai kolom B dan kolom T; pastikan ≈ 6,2832. 2. Substitusikan t = C dan t = C + T/2 ke rumus akhir. 3. Perbaiki baris yang tidak lolos uji.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tabel menulis T = 12 dan B = π/12, cek B·T = π ≠ 2π sehingga langsung ketahuan B salah (seharusnya π/6). Latihan: Audit tabel dengan klaim T = 20, B = π/10, A = 4, D = 7, C = 5, basis +cos, y(5) = 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit numerik memastikan konsistensi internal rumus, bukan ketepatan terhadap data empiris.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang penutup konstruksi parameter Bab 7–12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek B·T = 2π sehingga salah skala frekuensi merambat ke semua ramalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kesalahan Umum Transformasi Gelombang dan Model Periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menginventarisasi lima jebakan konseptual tersering dalam superposisi dan pemodelan periodik beserta strategi perbaikan konkretnya.</p>
  <details>
  <summary><h3>A. Salah menjumlahkan amplitudo dan frekuensi secara langsung</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kesalahan menuliskan A₁ sin ω₁t + A₂ sin ω₂t = (A₁+A₂) sin((ω₁+ω₂)t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa amplitudo hanya dapat dijumlahkan langsung saat sefase dan ω₁ = ω₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh salah: 3 sin(2t) + 4 sin(2t + π/2) ≠ 7 sin(4t).</li>
    <li>Frekuensi gabungan tidak pernah menjadi ω₁ + ω₂.</li>
    <li>Gunakan R-Formula (Bab 4) atau layangan (Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan dua gelombang sefrekuensi mempertahankan frekuensi ω yang sama dengan amplitudo paling besar A₁ + A₂; hanya perkalian gelombang yang menghasilkan suku frekuensi jumlah/selisih. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ω₁ = ω₂. 2. Jika sama, periksa beda fase Δφ. 3. Jika berbeda, gunakan rumus layangan atau penjumlahan titik demi titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai benar untuk 3 sin(2t) + 4 cos(2t) adalah 5 sin(2t + 0,927), bukan 7 sin(4t). Latihan: Koreksi dua klaim salah: (a) sin t + sin t = sin(2t), (b) 2 sin(3t) + 2 cos(3t) = 4 sin(3t).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencampuran sinyal non-linear (intermodulasi harmonik).</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum kesalahan inti dari Bab 1–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua gelombang berbeda fase selalu memperkuat satu sama lain.</p>
  </details>
  <details>
  <summary><h3>B. Salah membaca parameter C dari bentuk unfactored</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kekeliruan membaca φ sebagai geseran horizontal pada A cos(Bt − φ) + D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki setiap kesalahan skala geseran fase dengan memfaktorkan B.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh salah: geseran fase y = cos(2t − π) disebut π (seharusnya π/2).</li>
    <li>Cara uji: substitusikan nilai klaim t = C dan periksa apakah argumen menjadi 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Geseran horizontal hanya dapat dibaca langsung sebagai C bila koefisien t di dalam tanda kurung bernilai 1, yakni y = A cos(B(t − C)) + D. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Faktorkan B dari seluruh isi tanda kurung. 2. Hitung C = φ/B. 3. Uji nilai y(C) = D + A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y = 5 cos((π/4)t − π/2), faktorisasi memberi 5 cos((π/4)(t − 2)) sehingga puncak berada di t = 2, bukan π/2. Latihan: Tentukan geseran waktu yang benar untuk y = 3 sin(4t + π) − 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sama untuk basis sinus, kosinus, dan tangen.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan disiplin aljabar Bab 7.B dan Bab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalin konstanta di kanan tanda minus sebagai waktu puncak.</p>
  </details>
  <details>
  <summary><h3>C. Salah menyimpulkan amplitudo dari rentang total</h3></summary>
  <p><strong>Catatan:</strong> Mencegah tertukarnya rentang total (y_max − y_min = 2A) dengan amplitudo A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi nilai A menggunakan D + A = y_max dan D − A = y_min.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Amplitudo = setengah rentang total.</li>
    <li>Kesalahan menyebabkan prediksi puncak ganda melebihi data nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih y_max − y_min merupakan tinggi puncak-ke-lembah (peak-to-peak, 2A), bukan amplitudo (A). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rentang R = y_max − y_min. 2. Bagi dua untuk memperoleh A. 3. Periksa kembali bahwa D + A = y_max.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Suhu berayun dari 20°C sampai 32°C → rentang 12°C → amplitudo A = 6°C (bukan 12°C). Latihan: Koreksi model suhu T(t) = 12 cos((π/12)t) + 26°C untuk rentang nyata [20, 32]°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam teknik elektro, tegangan peak-to-peak (V_pp) memang digunakan tetapi wajib diberi label jelas.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan kehati-hatian Bab 9.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan rentang total langsung ke koefisien di depan cos.</p>
  </details>
  <details>
  <summary><h3>D. Salah menggunakan mode derajat pada argumen B(t − C)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hasil melenceng akibat menghitung cos(π/6) dalam mode DEG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi ketidaksesuaian mode kalkulator saat mengevaluasi model berfrekuensi B = 2π/T.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>B = 2π/T menghasilkan argumen dalam radian.</li>
    <li>Bila ingin mode DEG, wajib memakai B_deg = 360°/T.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumus standar B = 2π/T selalu mewajibkan mode kalkulator RAD; penggunaan mode DEG pada rumus ini menghasilkan angka yang tampak hampir konstan mendekati 1. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa rumus B: jika memuat π, kunci kalkulator pada RAD. 2. Uji satu nilai seperempat siklus t = C + T/4: hasil wajib tepat sama dengan D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk y = 10 cos((π/6)t) + 5 pada t = 3 (T/4), mode RAD memberi 5, sedangkan mode DEG memberi 14,996! Latihan: Hitung kesalahan nilai pada t = 6 jika kalkulator tertinggal di mode DEG.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kesalahan konversi satuan waktu jam-menit (dibahas di Bab 7.D).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan disiplin satuan Buku 04 dengan pemodelan Buku 08.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji t = C + T/4 sehingga kesalahan mode RAD/DEG tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Salah membedakan frekuensi layangan dan selubung</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi kesalahan membagi dua frekuensi layangan f_b = |f₁ − f₂|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan koefisien dalam cos(πΔf t) dengan frekuensi keras-lemah teramati.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor selubung cos(πΔf t) berfrekuensi Δf/2.</li>
    <li>Frekuensi layangan yang terdengar adalah Δf = |f₁ − f₂|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap satu periode fungsi cos(πΔf t) melewati dua ekstremum (+1 dan −1) yang keduanya berbunyi maksimum, sehingga f_b = |f₁ − f₂|. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δf = |f₁ − f₂|. 2. Laporkan f_b = Δf langsung untuk jumlah layangan per detik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gelombang 400 Hz dan 406 Hz memberi f_b = 6 Hz (bukan 3 Hz). Latihan: Jelaskan mengapa grafik |cos(3πt)| memiliki periode 1/3 detik meski cos(3πt) berperiode 2/3 detik.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk layangan dua nada berfrekuensi dekat.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali Bab 5.B sebelum masuk ke bank latihan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil koefisien t dibagi 2π dari cos(πΔf t) sebagai frekuensi layangan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terstruktur Superposisi, Layangan, dan Gelombang Berdiri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan bertahap untuk mengasah penguasaan aljabar dan grafik pada superposisi sefrekuensi, R-Formula, layangan, dan gelombang berdiri.</p>
  <details>
  <summary><h3>A. Latihan penjumlahan gelombang sefase dan berlawanan fase</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyederhanaan cepat dengan amplitudo positif dan fase baku (−π, π].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan lima soal campuran sefase/berlawanan fase tanpa galat tanda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan amplitudo pada beda fase 0 dan 2πk.</li>
    <li>Pengurangan amplitudo pada beda fase π dan (2k+1)π.</li>
    <li>Normalisasi fase baku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan gelombang berfrekuensi sama dengan Δφ ≡ 0 atau π (mod 2π) tidak memerlukan identitas kompleks dan langsung diselesaikan lewat aturan tanda kuadran. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Samakan basis sin/cos. 2. Cek rasio Δφ/π. 3. Jumlah atau kurangkan amplitudo dengan memastikan hasil akhir positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 sin(2t + π/4) + 7 sin(2t − 3π/4) = −3 sin(2t + π/4) = 3 sin(2t − 3π/4). Latihan: Sederhanakan 5 cos(3t) + 5 cos(3t + π) dan 2 sin(t + π/6) + 6 cos(t − π/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup kasus Δφ kelipatan bulat π.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan langsung Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan amplitudo negatif pada hasil akhir.</p>
  </details>
  <details>
  <summary><h3>B. Latihan jumlah-ke-perkalian untuk beda fase umum</h3></summary>
  <p><strong>Catatan:</strong> Melatih evaluasi y₁ + y₂ menjadi bentuk tunggal 2A cos(φ/2) sin(ωt + φ_mid).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan empat kombinasi gelombang beramplitudo sama dengan beda fase pecahan π.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda fase π/3, π/2, 2π/3, dan 5π/6.</li>
    <li>Uji numerik di t = 0 dan t = π/(2ω).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan sin u + sin v = 2 sin((u+v)/2) cos((u−v)/2) dan cos u + cos v = 2 cos((u+v)/2) cos((u−v)/2) memadatkan dua gelombang menjadi satu gelombang beramplitudo konstan. Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung φ_mid dan setengah beda fase. 2. Terapkan rumus. 3. Verifikasi nilai di t = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 sin(t) + 4 sin(t + 2π/3) = 8 cos(π/3) sin(t + π/3) = 4 sin(t + π/3). Latihan: Sederhanakan 6 cos(2t) + 6 cos(2t + π/3) dan 3 sin(t − π/4) + 3 sin(t + π/4).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku eksak hanya bila kedua amplitudo sama besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kesesuaian hasil di t = 0.</p>
  </details>
  <details>
  <summary><h3>C. Latihan R-Formula dan pencarian titik ekstremum</h3></summary>
  <p><strong>Catatan:</strong> Melatih perubahan a sin(ωt) + b cos(ωt) menjadi R sin(ωt + α) di semua empat kuadran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan konversi R-Formula, nilai ekstremum, dan waktu puncak pertama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keempat kombinasi tanda (a, b).</li>
    <li>Pencarian maksimum D + R dan minimum D − R.</li>
    <li>Konversi alternatif ke R cos(ωt − β).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metode sudut bantu R = √(a² + b²) dan (cos α, sin α) = (a/R, b/R) berlaku universal untuk kombinasi linear frekuensi sama. Sumber: (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung R. 2. Tentukan kuadran α dari (a, b). 3. Hitung waktu puncak dari ωt + α = π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: −√3 sin t − cos t memberi R = 2, QIII (α = −5π/6) → 2 sin(t − 5π/6). Latihan: Ubah 6 sin(2t) − 8 cos(2t) + 3 ke bentuk R sin(2t + α) + 3 dan tentukan maksimumnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kombinasi dua frekuensi berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada a saat memanggil fungsi arctan(b/a).</p>
  </details>
  <details>
  <summary><h3>D. Latihan soal layangan dan penentuan frekuensi garpu tala</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan pembawa, selubung, frekuensi layangan, dan ambiguitas dua kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan empat variasi soal layangan akustik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi f_avg dan f_b.</li>
    <li>Menentukan waktu hening pertama.</li>
    <li>Pemecahan ambiguitas f₁ ± f_b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua nada berfrekuensi f₁ dan f₂ menghasilkan frekuensi pembawa (f₁+f₂)/2 dan layangan f_b = |f₁ − f₂|. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis dua kandidat f₂ = f₁ ± f_b. 2. Analisis arah pergeseran akibat perubahan massa/tegangan. 3. Hitung interval waktu hening bila diminta.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sumber 256 Hz + garpu tala menghasilkan 5 layangan/s; setelah diberi lilin turun menjadi 2 layangan/s → frekuensi awal 261 Hz. Latihan: Tentukan selang waktu antar dua bunyi hening untuk 320 Hz dan 324 Hz.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi kedua amplitudo hampir sama besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selang waktu hening sebagai 1/(2f_b) bukannya 1/f_b.</p>
  </details>
  <details>
  <summary><h3>E. Latihan gelombang berdiri: simpul, perut, dan harmonik</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis y(x, t) = 2A sin(kx) cos(ωt) pada tali dan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang gelombang, frekuensi, jumlah simpul, dan posisi perut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi A, k, ω, λ, dan f dari persamaan.</li>
    <li>Menghitung lokasi simpul dan perut.</li>
    <li>Membedakan tali terikat-terikat vs pipa tertutup satu ujung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam gelombang berdiri y = 2A sin(kx) cos(ωt), cepat rambat gelombang komponennya adalah v = ω/k = λf. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca k dan ω dari persamaan. 2. Hitung λ = 2π/k dan v = ω/k. 3. Hitung simpul dari sin(kx) = 0 dan perut dari |sin(kx)| = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada y = 0,06 sin(2πx) cos(100πt), λ = 1 m, f = 50 Hz, v = 50 m/s, simpul di 0; 0,5; 1,0 m. Latihan: Untuk pipa tertutup satu ujung L = 0,85 m (v = 340 m/s), hitung f₁ dan f₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas redaman udara atau harmonik pelat 2D.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung v = k/ω (terbalik) alih-alih v = ω/k.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Latihan Pemodelan Periodik dari Tabel Data</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur membangun persamaan model sinusoidal dari deskripsi verbal, grafik, dan tabel pengamatan diskret lengkap dengan validasi residual.</p>
  <details>
  <summary><h3>A. Membangun model dari spesifikasi puncak dan lembah</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan persamaan y = A cos(B(t − C)) + D dari empat data dasar ekstremum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun dan menguji model dari informasi waktu dan tinggi maksimum-minimum.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung A, D, T, B, dan C.</li>
    <li>Tulis persamaan bentuk kosinus maupun sinus ekuivalennya.</li>
    <li>Uji balik di t_max dan t_min.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua pasangan data (t_max, y_max) dan (t_min, y_min) yang berurutan sudah cukup menentukan seluruh parameter model sinusoidal murni secara unik. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A dan D dari y_max, y_min. 2. Hitung T = 2|t_max − t_min| dan B = 2π/T. 3. Tetapkan C = t_max untuk basis +cos. 4. Substitusi balik kedua titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Puncak (3, 18) dan lembah terdekat (9, 6) memberi A = 6, D = 12, T = 12, B = π/6, C = 3 → y = 6 cos((π/6)(t − 3)) + 12. Latihan: Bangun model untuk puncak (5, 32) dan lembah terdekat (11, 20).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan derau data.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih alur lima langkah Bab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan selisih waktu puncak-lembah dengan 2 untuk mencari T.</p>
  </details>
  <details>
  <summary><h3>B. Membangun model gerak bianglala dan kincir</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ketinggian titik pada roda berputar berkecepatan sudut tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan fungsi ketinggian h(t) terhadap waktu dari jari-jari, tinggi poros, periode putar, dan posisi awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A = jari-jari roda r.</li>
    <li>D = tinggi pusat roda dari tanah.</li>
    <li>Pemilihan −cos (mulai di bawah), +cos (mulai di atas), atau ±sin (mulai di samping).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi vertikal titik pada roda berjari-jari r yang berputar seragam berperiode T dengan poros setinggi h_c mengikuti h(t) = ±r cos(2πt/T) + h_c (atau ±r sin). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan A = r dan D = h_c. 2. Hitung B = 2π/T. 3. Pilih bentuk awal sesuai titik naik penumpang. 4. Jawab pertanyaan kapan ketinggian mencapai nilai target.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bianglala berdiameter 40 m (r = 20 m), naik di tinggi 3 m (D = 23 m), T = 4 menit → h(t) = −20 cos((π/2)t) + 23. Pada t = 1 menit, tinggi = 23 m. Latihan: Hitung selama berapa menit per putaran penumpang berada di atas tinggi 33 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi roda berputar tanpa berhenti naik-turun penumpang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri lingkaran dengan pemodelan sinusoidal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter roda (40 m) sebagai amplitudo bukannya jari-jarinya (20 m).</p>
  </details>
  <details>
  <summary><h3>C. Membangun model dari tabel 8–12 titik dengan derau ringan</h3></summary>
  <p><strong>Catatan:</strong> Menaksir A, D, B, C secara stabil ketika titik data tidak mulus sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rata-rata siklus untuk D dan ekstremum rata-rata untuk A lalu menghitung residual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>D dari mean satu siklus.</li>
    <li>A dari (ȳ_max − ȳ_min)/2.</li>
    <li>Evaluasi residual rᵢ = yᵢ − ŷ(tᵢ).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan estimasi rata-rata melindungi parameter dari gangguan acak sesaat pada satu titik pengukuran tunggal. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung D dari rata-rata titik seragam satu siklus. 2. Hitung A dan T dari data puncak/lembah. 3. Evaluasi ŷ(tᵢ) dan hitung seluruh residual rᵢ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Data [10,2; 14,9; 19,8; 15,1; 10,0] pada t = 0, 1, 2, 3, 4 (T = 4): D = 15,0; A = 5,0; C = 2 → ŷ = 5 cos((π/2)(t − 2)) + 15. Residual maksimum hanya 0,2! Latihan: Bangun model dan hitung residual untuk [21, 25, 29, 24, 21] pada t = 0, 2, 4, 6, 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Regresi kuadrat terkecil penuh diselesaikan secara komputasi pada perangkat lunak statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketahanan analisis data nyata Bab 9.B dan 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap residual nol adalah satu-satunya ukuran model yang valid.</p>
  </details>
  <details>
  <summary><h3>D. Menulis dua versi ekuivalen (cos dan sin) dari satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Melatih keluwesan berpindah antara representasi sinus dan kosinus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel parameter lengkap dalam dua basis berbeda dan membuktikan kesetaraannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi C_s = C_c − T/4.</li>
    <li>Pengujian kecocokan pada tiga titik data.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap model berbasis kosinus memiliki padanan sinus tepat dengan pergeseran waktu C_s ≡ C_c − T/4 (mod T). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun model +cos terlebih dahulu. 2. Kurangkan T/4 dari C_c untuk memperoleh model +sin. 3. Verifikasi kesamaan keluaran pada tiga nilai t.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 cos((π/6)(t − 8)) + 20 identik dengan 5 sin((π/6)(t − 5)) + 20. Latihan: Tulis bentuk +sin dan −cos dari model h(t) = 2,5 cos((π/12)(t − 14)) + 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk model sinusoidal tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji pemahaman Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser tanda waktu berlawanan arah saat berpindah dari cos ke sin.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memprediksi dan mengaudit nilai ambang batas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapan model melampaui batas tertentu dan memverifikasi durasinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjawab pertanyaan prediksi dan jendela waktu aman dari model buatannya sendiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi prediksi satu siklus ke depan.</li>
    <li>Pencarian dua akar dalam [0, T).</li>
    <li>Perhitungan durasi Δt = t₂ − t₁.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan model teruji saat mampu memberi jawaban operasional yang lolos pemeriksaan rentang [D − A, D + A] dan [0, T]. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung prediksi pada t target. 2. Selesaikan persamaan ambang batas. 3. Hitung durasi dan periksa kewajaran fisik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model suhu T(t) = 6 cos((π/12)(t − 14)) + 26, suhu 29°C dicapai pada t = 10:00 dan t = 18:00 (durasi panas ≥ 29°C selama 8 jam). Latihan: Hitung durasi saat T(t) ≤ 23°C dalam sehari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan ketidakpastian ramalan cuaca makro.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan satu waktu tercapainya ambang tanpa menghitung durasi penuhnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Soal Cerita Pasang Surut dan Suhu Harian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan pemodelan periodik ke dua fenomena alam klasik: pasang surut air laut (periode ≈ 12,4 jam) dan siklus suhu harian/tahunan (periode 24 jam atau 12 bulan).</p>
  <details>
  <summary><h3>A. Pemodelan kedalaman pelabuhan pasang surut (T ≈ 12,4 jam)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan jadwal pasang-surut maritim menjadi persamaan kedalaman air h(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun model kedalaman laut dengan jam desimal dan periode semi-diurnal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konversi waktu jam:menit ke jam desimal.</li>
    <li>Periode pasang surut semi-diurnal lunar ≈ 12,42 jam.</li>
    <li>Penentuan waktu minimum aman bagi kapal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasang surut semi-diurnal di banyak pelabuhan berulang dengan periode mendekati 12,42 jam (setengah hari bulan) sehingga B = 2π/12,42 ≈ 0,5059 rad/jam. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi waktu pasang/surut ke jam desimal. 2. Tentukan A dan D dari kedalaman maksimum/minimum. 3. Hitung B = 2π/T dan C = t_pasang. 4. Selesaikan syarat h(t) ≥ draft_kapal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pasang pukul 02:00 (h = 6 m) dan surut pukul 08:12 (h = 2 m). T = 2(6,2) = 12,4 jam, A = 2 m, D = 4 m → h(t) = 2 cos((2π/12,4)(t − 2)) + 4. Kapal berdraft 5 m aman saat cos ≥ 0,5 → 2,07 jam sebelum hingga 2,07 jam sesudah pasang (durasi 4,13 jam). Latihan: Hitung jendela aman untuk draft 3 m.</p>
  <h4>Batas Cakupan</h4>
  <p>Pasang surut nyata dipengaruhi pula oleh fase bulan purnama/perbani (spring/neap tide) dan angin lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7.D, Bab 9–11 dalam satu konteks maritim nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan periode pasang surut menjadi tepat 12 jam sehingga setelah 5 hari jadwal meleset beberapa jam.</p>
  </details>
  <details>
  <summary><h3>B. Pasang surut ganda dan perbedaan tinggi pasang siang vs malam</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan mengapa model satu kosinus saja memiliki keterbatasan pada pasang campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan kapan diperlukan superposisi dua suku (solar 12 jam + diurnal 24 jam).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pasang diurnal (24 jam) + semi-diurnal (12,4 jam).</li>
    <li>Ketidaksimetrisan tinggi dua pasang berturut-turut.</li>
    <li>Keterkaitan langsung dengan superposisi Bab 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika tinggi dua pasang harian berbeda jauh, fenomena tersebut merupakan superposisi komponen pasang semi-diurnal (~12,4 jam) dan diurnal (~24,8 jam), bukan gelombang tunggal. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan tinggi pasang pertama dan kedua dalam sehari. 2. Bila selisihnya signifikan, catat perlunya model dua frekuensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pasang pagi 4,0 m dan pasang sore hanya 2,8 m, model tunggal dengan A tetap akan memberi galat ±0,6 m pada setiap pasang. Latihan: Sketsakan bentuk y(t) = 2 cos(2πt/12) + 0,8 cos(2πt/24) pada [0, 24] jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis harmonik pasang surut penuh (puluhan konstituen) di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keterbatasan model tunggal Bab 16.A kembali ke superposisi Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu gelombang kosinus murni untuk memprediksi pasang harian campuran yang sangat timpang.</p>
  </details>
  <details>
  <summary><h3>C. Pemodelan siklus suhu udara harian (T = 24 jam)</h3></summary>
  <p><strong>Catatan:</strong> Membangun model suhu harian T(t) dengan puncak siang-sore dan lembah dini hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jam terpanas, suhu rata-rata harian, dan rentang jam kenyamanan termal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Puncak suhu udara umumnya sekitar pukul 14:00–15:00 (lag termal terhadap matahari).</li>
    <li>Lembah suhu umumnya sekitar pukul 02:00–05:00.</li>
    <li>Taksiran B = 2π/24 = π/12 rad/jam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suhu udara harian umumnya mengikuti osilasi berperiode T = 24 jam dengan jeda termal (thermal lag) sehingga puncak terjadi 2–3 jam setelah tengah hari matahari. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil T_max dan T_min harian. 2. Hitung A dan D. 3. Gunakan B = π/12 dan C = t_max. 4. Hitung rentang jam suhu di atas/bawah ambang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: T_min = 22°C (pukul 03:00), T_max = 34°C (pukul 15:00) → T(t) = 6 cos((π/12)(t − 15)) + 28. Pada pukul 09:00 suhu = 28°C. Latihan: Pada jam berapa saja suhu melebihi 31°C?</p>
  <h4>Batas Cakupan</h4>
  <p>Model sinusoidal simetris mengabaikan pendinginan malam yang lebih lambat daripada pemanasan pagi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penerapan Bab 8 dan Bab 11 pada fenomena meteorologi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan pukul 12:00 sebagai puncak suhu tanpa melihat data pengamatan pukul 15:00.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan suhu rata-rata bulanan sepanjang tahun (T = 12 bulan)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model musiman tahunan dari 12 nilai suhu rata-rata bulanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun model T(m) untuk m = 1..12 dan menghitung selisih suhu antar musim.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode T = 12 bulan → B = 2π/12 = π/6 rad/bulan.</li>
    <li>Puncak suhu lintang utara umumnya bulan Juli (m = 7).</li>
    <li>Puncak suhu lintang selatan umumnya bulan Januari (m = 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk indeks bulan m ∈ {1, …, 12}, model suhu tahunan sinusoidal memiliki frekuensi angular B = π/6 rad/bulan. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan bulan terpanas (C) dan terdingin. 2. Hitung A dan D. 3. Evaluasi prediksi beberapa bulan dan bandingkan terhadap tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kota lintang utara memiliki rata-rata Januari 2°C dan Juli 26°C → T(m) = 12 cos((π/6)(m − 7)) + 14. Latihan: Prediksi suhu rata-rata bulan Oktober (m = 10) dan April (m = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku tajam di daerah khatulistiwa yang fluktuasi suhu tahunannya sangat kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konteks iklim Subbab 16.C pada skala waktu tahunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar nilai m = 1 dan m = 0 tanpa mencantumkan definisi indeks bulan di awal model.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan dua stasiun berbeda fase musiman</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis beda fase antara dua lokasi (misalnya belahan bumi utara vs selatan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beda fase waktu ΔC dan selisih suhu serentak dua model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua belahan bumi berlawanan fase (ΔC = 6 bulan = T/2).</li>
    <li>Selisih dua model sinusoidal berfrekuensi sama tetap sinusoidal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua gelombang suhu tahunan berlawanan fase (ΔC = 6 bulan) menghasilkan fungsi selisih T₁(m) − T₂(m) yang amplitudonya sama dengan A₁ + A₂. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kedua model T₁(m) dan T₂(m) dalam basis sama. 2. Hitung selisih T₁(m) − T₂(m) memakai R-Formula atau aturan berlawanan fase. 3. Cari bulan dengan perbedaan suhu terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utara 10 cos((π/6)(m − 7)) + 15 dan Selatan 10 cos((π/6)(m − 1)) + 15 memberi selisih 20 cos((π/6)(m − 7)) yang memuncak 20°C di bulan Juli dan −20°C di Januari. Latihan: Hitung selisih suhu sepanjang tahun untuk dua kota berselisih fase 2 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan stasiun dengan periode siklus sama (12 bulan).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali teori interferensi Bab 2–4 dengan pemodelan iklim Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dua amplitudo saja tanpa memperhatikan beda fase musiman keduanya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Menaksir Galat Model Periodik dan Diagnostik Residual</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengukur kualitas kesesuaian (goodness of fit) suatu model periodik terhadap data nyata menggunakan metrik residual MAE, RMSE, dan residual maksimum.</p>
  <details>
  <summary><h3>A. Menghitung residual titik demi titik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel selisih rᵢ = y_aktual(tᵢ) − y_model(tᵢ) untuk setiap pengamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh residual bertanda positif/negatif dan memeriksa jumlahnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>rᵢ positif berarti model menaksir terlalu rendah (underestimate).</li>
    <li>rᵢ negatif berarti model menaksir terlalu tinggi (overestimate).</li>
    <li>Rata-rata residual mendekati 0 bila garis tengah D tepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Residual ke-i adalah rᵢ = yᵢ − ŷ(tᵢ). Jumlah residual Σrᵢ yang jauh dari nol mengindikasikan bias vertikal pada parameter garis tengah D. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi ŷ(tᵢ) untuk setiap tᵢ. 2. Hitung rᵢ = yᵢ − ŷ(tᵢ). 3. Hitung rata-rata residual r̄ = (Σrᵢ)/n untuk menguji bias.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika data [7,2; 4,8; 2,8; 5,2] dan model [7,0; 5,0; 3,0; 5,0], maka residualnya [+0,2; −0,2; −0,2; +0,2] dengan rata-rata tepat 0,0. Latihan: Hitung tabel residual dan rata-ratanya untuk 4 titik bila D dinaikkan menjadi 5,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Rata-rata residual nol tidak menjamin tidak ada galat besar bila positif dan negatif saling menghapus.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan gagasan derau Bab 7.C menjadi alat ukur kuantitatif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rᵢ = ŷ − y lalu menafsirkan tanda positif sebagai model terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>B. Metrik galat rata-rata: MAE dan RMSE</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan MAE = (1/n)Σ|rᵢ| dan RMSE = √[(1/n)Σrᵢ²] untuk merangkum ukuran galat dalam satuan asli data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MAE dan RMSE serta memilih metrik yang paling sensitif terhadap pencilan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>MAE (Mean Absolute Error): rata-rata besar meleset absolut.</li>
    <li>RMSE (Root Mean Square Error): menghukum galat besar lebih berat karena pengkuadratan.</li>
    <li>Hubungan selalu MAE ≤ RMSE.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MAE dan RMSE memiliki satuan identik dengan data y. Ketidaksamaan Cauchy-Schwarz menjamin MAE ≤ RMSE, dengan kesamaan hanya bila seluruh |rᵢ| bernilai sama. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil nilai absolut |rᵢ| lalu rata-ratakan untuk MAE. 2. Kuadratkan rᵢ, rata-ratakan, lalu tarik akar kuadrat untuk RMSE. 3. Bandingkan besar MAE dan RMSE terhadap amplitudo A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk residual [+0,2; −0,2; −0,2; +0,2], MAE = 0,2 dan RMSE = 0,2. Bila muncul satu galat ekstrem [+1,0; 0; 0; 0], MAE = 0,25 namun RMSE = 0,50 (dua kali lebih peka!). Latihan: Hitung MAE dan RMSE untuk residual [+1, −2, +0,5, −1,5].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koefisien determinasi R² secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat ukur perbandingan dua model kandidat pada Subbab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menarik akar kuadrat pada akhir perhitungan sehingga melaporkan MSE (bersatuan kuadrat) sebagai RMSE.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali pola bias fase dari grafik residual</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa residual berbentuk gelombang sinus menandakan parameter C atau T sedikit meleset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis apakah residual berasal dari bias D, kesalahan A, atau geseran fase C.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Residual konstan positif/negatif → salah D.</li>
    <li>Residual membesar tepat di puncak dan lembah → salah A.</li>
    <li>Residual membesar di garis tengah (kemiringan curam) → salah C atau T.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Plot residual rᵢ terhadap waktu tᵢ merupakan cermin diagnostik: model memadai hanya bila residual tampak acak tanpa pola gelombang teratur. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot (tᵢ, rᵢ). 2. Periksa letak residual terbesar (di puncak/lembah atau di garis tengah). 3. Sesuaikan parameter yang bermasalah (D, A, C, atau T).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika data selalu mendahului prediksi di setiap garis tengah (positif saat naik, negatif saat turun), geseran fase C terlalu besar sehingga harus dikurangi. Latihan: Diagnosis parameter mana yang meleset bila seluruh titik residual bernilai antara +1,8 dan +2,2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mendiagnosis bias satu parameter dominan secara visual.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan langkah umpan balik untuk memperbaiki model Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menaikkan amplitudo A padahal sumber galat sebenarnya adalah geseran fase C.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan dua model kandidat secara kuantitatif</h3></summary>
  <p><strong>Catatan:</strong> Memilih model lebih baik berdasarkan kombinasi RMSE lebih kecil dan kesederhanaan parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua model berbeda parameter (mis. T = 12 vs T = 12,4) memakai data uji.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gunakan data uji yang tidak dipakai saat menyusun parameter.</li>
    <li>Bandingkan RMSE dan residual maksimum |r|_max.</li>
    <li>Pertimbangan parsimoni (kesederhanaan model).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan model yang objektif membandingkan galat prediksi pada data yang sama menggunakan metrik RMSE dan galat absolut maksimum |r|_max = max|rᵢ|. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung residual Model 1 dan Model 2 pada himpunan titik uji yang sama. 2. Bandingkan MAE, RMSE, dan |r|_max. 3. Pilih model dengan galat lebih kecil dan residual lebih acak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Model 1 (RMSE = 0,85 m, |r|_max = 1,4 m) kalah dari Model 2 (RMSE = 0,28 m, |r|_max = 0,5 m) karena pengurangan galat mencapai 67%. Latihan: Bandingkan dua model suhu dengan residual [−1, 1, −1, 1] dan [0, 0, −2, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria statistik AIC atau BIC.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan metrik Subbab 17.B pada pengambilan keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih model hanya karena melewati tepat satu titik pilihan sambil mengabaikan galat besar di titik lain.</p>
  </details>
  <details>
  <summary><h3>E. Galat relatif terhadap amplitudo (RMSE / A)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan kualitas model secara tak berdimensi sebagai persentase dari amplitudo osilasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan apakah RMSE = 0,5 unit tergolong sangat baik atau buruk bergantung ukuran A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tak berdimensi: Galat Relatif = (RMSE / A) × 100%.</li>
    <li>Di bawah 10%: representasi gelombang cukup kuat.</li>
    <li>Di atas 30%: gelombang tunggal kurang memadai.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Normalisasi RMSE terhadap amplitudo A memungkinkan perbandingan mutu model lintas besaran fisik berbeda (mis. suhu dalam °C vs pasang surut dalam m). Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung RMSE dan amplitudo A. 2. Bagi RMSE dengan A lalu kalikan 100%. 3. Tafsirkan kekuatan model relatif terhadap rentang osilasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: RMSE = 0,5°C sangat akurat bila A = 10°C (5%), namun sangat buruk bila A = 1°C (50%). Latihan: Hitung galat relatif model pasang surut (A = 1,6 m, RMSE = 0,12 m) vs model suhu (A = 6°C, RMSE = 0,9°C).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila A mendekati 0 (sinyal hampir datar).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan evaluasi ke kajian kasus konsumsi listrik Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai RMSE = 1,0 selalu lebih baik dari RMSE = 2,0 tanpa membandingkan besar amplitudo dan satuannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian Kasus: Model Periodik Konsumsi Listrik Harian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan kajian kasus sintesis terpadu yang menerapkan seluruh prinsip Buku 08 pada data sintetis beban listrik harian (24 jam): penaksiran parameter, pembangunan model awal, deteksi ketidaksesuaian dua puncak, perbaikan dengan superposisi dua harmonik, dan evaluasi galat.</p>
  <details>
  <summary><h3>A. Pemeriksaan pola data beban listrik 24 jam</h3></summary>
  <p><strong>Catatan:</strong> Membaca profil konsumsi listrik harian dengan lembah dini hari dan puncak sore-malam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak ekstremum, waktu puncak, dan pola awal dari tabel beban 24 jam sintetis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Data sintetis: minimum 60 MW pukul 03:00; maksimum 140 MW pukul 19:00; titik tengah sekitar 100 MW.</li>
    <li>Periode harian T = 24 jam.</li>
    <li>Munculnya puncak sekunder pagi sekitar pukul 09:00.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Profil beban listrik harian merupakan contoh klasik deret waktu periodik berperiode T = 24 jam yang sering memuat lebih dari satu harmonik frekuensi. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot atau daftar 12 titik sampel berjeda 2 jam. 2. Tandai minimum (60 MW) dan maksimum (140 MW). 3. Catat posisi puncak sekunder bila ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rentang beban 140 − 60 = 80 MW memberi taksiran kasar A = 40 MW dan D = 100 MW. Latihan: Identifikasi apakah data memiliki jarak puncak-lembah simetris (12 jam) atau asimetris (16 jam naik, 8 jam turun).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan angka skenario sintetis terstruktur untuk latihan terpadu, bukan rekaman aktual utilitas tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan prosedur Bab 7, Bab 9, dan Bab 10 dalam satu kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan jadwal beban 16 jam naik dan 8 jam turun sebagai gelombang simetris penuh tanpa memeriksa residualnya.</p>
  </details>
  <details>
  <summary><h3>B. Membangun model harmonik pertama (T = 24 jam)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun model awal P₁(t) = 40 cos((π/12)(t − 19)) + 100 MW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan model dasar satu frekuensi dan mengevaluasi nilai prediksinya tiap 2 jam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A = 40 MW, D = 100 MW, T = 24 jam, B = π/12 rad/jam, C = 19 jam.</li>
    <li>Evaluasi di titik kunci t = 3, 7, 11, 15, 19, 23.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model harmonik pertama P₁(t) = A cos(B(t − C)) + D menjadi garis dasar (baseline) yang menangkap ayunan utama siang-malam. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun P₁(t) dengan A, D, B, C dasar. 2. Evaluasi nilai P₁(t) untuk t = 0, 2, 4, …, 22. 3. Bandingkan secara visual terhadap profil data.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada t = 19: P₁ = 140 MW; pada t = 7: P₁ = 60 MW (meleset dari minimum nyata yang ada di pukul 03:00 karena jarak asimetris!). Latihan: Hitung selisih P₁(t) terhadap beban pukul 03:00 (60 MW) dan pukul 19:00 (140 MW).</p>
  <h4>Batas Cakupan</h4>
  <p>Model harmonik tunggal belum mampu menangkap puncak ganda pagi dan malam.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterbatasan model tunggal sebagai motivasi superposisi Bab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeser C sesuka hati tanpa menyadari perubahan itu merusak kecocokan di sisi lain kurva.</p>
  </details>
  <details>
  <summary><h3>C. Mengenali pola harmonik kedua dari grafik residual</h3></summary>
  <p><strong>Catatan:</strong> Melihat bahwa residual r(t) = P_aktual(t) − P₁(t) membentuk gelombang baru berperiode 12 jam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir amplitudo dan fase gelombang koreksi berperiode T₂ = 12 jam (frekuensi dua kali lipat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua puncak residual per 24 jam → periode kedua T₂ = 12 jam.</li>
    <li>B₂ = 2π/12 = π/6 rad/jam.</li>
    <li>Prinsip superposisi: P₂(t) = P₁(t) + A₂ cos(B₂(t − C₂)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika residual model periodik berperiode T memperlihatkan dua siklus osilasi dalam selang T, penambahan suku harmonik kedua berperiode T/2 meningkatkan ketajaman bentuk kurva secara signifikan. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6); (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot residual r(t). 2. Hitung banyaknya puncak residual dalam 24 jam (muncul 2 puncak → T₂ = 12 jam). 3. Taksir amplitudo koreksi A₂ dan waktu puncak koreksi C₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan residual menunjukkan puncak +15 MW di pukul 09:00 dan 21:00 serta lembah −15 MW di pukul 03:00 dan 15:00 → suku koreksi = 15 cos((π/6)(t − 9)). Latihan: Hitung jumlah siklus koreksi jika residual berulang tiap 8 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Penambahan harmonik berurutan tak berhingga (deret Fourier penuh) dibahas di cabang Calculus Buku 34.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan bagian pertama buku (superposisi Bab 1) dengan bagian kedua buku (pemodelan Bab 7–17).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan suku koreksi T₂ = 12 jam tanpa memastikan satuannya tetap konsisten (rad/jam).</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi model gabungan dua harmonik vs model tunggal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penurunan RMSE dan galat relatif antara P₁(t) dan P₂(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase penurunan RMSE akibat penambahan harmonik kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>P₂(t) = 100 + 40 cos((π/12)(t − 19)) + 15 cos((π/6)(t − 9)).</li>
    <li>Uji nilai di pukul 03:00, 09:00, 15:00, dan 19:00.</li>
    <li>Perbandingan RMSE dan galat relatif (RMSE/A).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan satu suku harmonik kedua memangkas RMSE secara tajam apabila data nyata memiliki sifat puncak ganda atau asimetri siklus. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung RMSE model tunggal P₁(t). 2. Hitung RMSE model dua harmonik P₂(t). 3. Hitung persentase reduksi galat = [(RMSE₁ − RMSE₂)/RMSE₁] × 100%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada empat titik sampel sintetis (t, P_obs): (3, 64 MW), (9, 82 MW), (15, 106 MW), dan (19, 146 MW), model tunggal menghasilkan P₁(t) = (80,00; 65,36; 120,00; 140,00) MW dengan galat kuadrat = (256,00; 276,89; 196,00; 36,00) sehingga RMSE₁ = √(764,89/4) ≈ 13,83 MW. Model dua harmonik menghasilkan P₂(t) = (65,00; 80,36; 105,00; 147,50) MW dengan galat kuadrat = (1,00; 2,69; 1,00; 2,25) sehingga RMSE₂ = √(6,94/4) ≈ 1,32 MW, menurunkan galat sebesar (13,83 − 1,32)/13,83 × 100% ≈ 90,5%. Latihan: Tambahkan titik t = 12 jam (P_obs = 91 MW) dan hitung ulang RMSE₁, RMSE₂, serta persentase penurunannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Model dua harmonik masih dapat meleset pada lonjakan beban mendadak akibat cuaca ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi kuantitatif Bab 17 dengan studi kasus utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambahkan terlalu banyak suku harmonik hingga kurva mulai menghafal derau acak (overfitting).</p>
  </details>
  <details>
  <summary><h3>E. Implikasi operasional penjadwalan pembangkit</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persamaan P₂(t) menjadi rekomendasi jadwal operasi beban dasar dan beban puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca ambang beban dasar (base load) dan durasi jam beban puncak dari kurva gabungan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Beban dasar ≈ nilai minimum harian (sekitar 60 MW).</li>
    <li>Beban menengah ≈ garis tengah (100 MW).</li>
    <li>Beban puncak memerlukan pembangkit cadangan saat P₂(t) ≥ 120 MW.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model matematis beban listrik hanya bernilai operasional bila diterjemahkan ke parameter keputusan nyata seperti kapasitas dasar, cadangan putar, dan durasi beban puncak. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tingkat beban dasar dari minimum model. 2. Identifikasi jam masuk dan keluar ambang 120 MW. 3. Hitung total jam beban puncak per hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi numerik terhadap P₂(t) = 100 + 40 cos((π/12)(t − 19)) + 15 cos((π/6)(t − 9)) menunjukkan beban melewati ambang 120 MW pada t ≈ 16,41 (pukul 16:24) hingga t ≈ 23,45 (pukul 23:27), dengan nilai di t = 16:30 sebesar 121,13 MW, puncak t = 19:00 sebesar 147,50 MW, dan t = 21:30 masih 146,22 MW; kapasitas cadangan tambahan diperlukan sekitar 7 jam 3 menit (7,05 jam) tiap malam. Latihan: Tentukan interval dan durasi dalam sehari ketika P₂(t) berada di bawah 85 MW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan faktor ekonomi tarif listrik atau hari libur akhir pekan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan penutup aplikasi praktis sebelum refleksi teoretis Bab 19–20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata harian 100 MW sebagai kapasitas terpasang pembangkit sehingga memicu pemadaman saat beban puncak 140 MW.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan batas model deterministik harian</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan antara model harmonik deterministik dan peramalan stokastik beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan minimal tiga faktor luar yang belum tertangkap model P₂(t).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan hari kerja vs akhir pekan.</li>
    <li>Lonjakan penggunaan pendingin ruangan saat gelombang panas.</li>
    <li>Pertumbuhan jumlah pelanggan tahunan (tren jangka panjang).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Model periodik deterministik merupakan lapisan dasar peramalan musiman yang perlu dipadukan dengan komponen tren dan cuaca pada sistem nyata. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebutkan asumsi kestabilan harian. 2. Identifikasi penyimpangan musiman atau cuaca. 3. Rekomendasikan pembaruan parameter berkala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beban listrik hari Minggu biasanya 10–15% lebih rendah daripada hari kerja sehingga membutuhkan parameter D terpisah. Latihan: Susun daftar dua perubahan parameter bila kota mengalami kenaikan suhu rata-rata 3°C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model pembelajaran mesin atau jaringan saraf tiruan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kajian kasus Bab 18 secara jujur dan ilmiah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu persamaan P₂(t) tetap berlaku tanpa koreksi sepanjang dekade.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Transisi dari Dua Harmonik ke Kombinasi Sinyal Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas secara konseptual dan aljabar sederhana bagaimana penambahan harmonik ketiga dan keempat membentuk gelombang mendekati kotak atau gergaji, tanpa memasuki teori konvergensi deret Fourier tak berhingga (Calculus Buku 34).</p>
  <details>
  <summary><h3>A. Efek penambahan harmonik ganjil pada bentuk gelombang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sin(t) + (1/3) sin(3t) mulai meratakan puncak dan menajamkan tebing gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan memplot gabungan hingga tiga suku harmonik ganjil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Harmonik dasar: sin(t).</li>
    <li>Penambahan (1/3) sin(3t) menekan puncak tengah dan menaikkan bahu gelombang.</li>
    <li>Penambahan (1/5) sin(5t) kian mendekati bentuk gelombang kotak (square wave).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi harmonik ganjil berbobot terbalik y_N(t) = Σ_(k=0)^(N−1) [sin((2k+1)t) / (2k+1)] secara bertahap membentuk gelombang kotak berperiode 2π. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi suku pertama pada 0, π/4, π/2. 2. Tambahkan suku kedua (1/3) sin(3t) lalu suku ketiga (1/5) sin(5t). 3. Amati perataan puncak di sekitar π/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada t = π/2: sin(π/2) = 1,000; tambah (1/3)sin(3π/2) = 0,667; tambah (1/5)sin(5π/2) = 0,867 (mendekati π/4 ≈ 0,785!). Latihan: Hitung nilai ketiga aproksimasi tersebut pada t = π/4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema konvergensi titik demi titik maupun fenomena Gibbs secara analitik (Calculus Buku 34).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas superposisi dua gelombang Bab 1 menuju tiga atau lebih harmonik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira puncak gelombang kotak hasil penjumlahan tepat setinggi 1 + 1/3 + 1/5.</p>
  </details>
  <details>
  <summary><h3>B. Efek penambahan harmonik berurutan pada gelombang gergaji</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana seluruh harmonik sin(nt)/n membentuk kemiringan linear bertangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi jumlah terbatas tiga suku harmonik berurutan pada satu siklus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Suku: sin(t) − (1/2)sin(2t) + (1/3)sin(3t).</li>
    <li>Tanda selang-seling memindahkan lompatan ke t = π.</li>
    <li>Periode tetap 2π.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Superposisi harmonik berurutan berbobot selang-seling membentuk pendekatan gelombang gergaji (sawtooth wave) yang asimetris terhadap sumbu vertikal. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jumlah suku berhingga (mis. 3 suku). 2. Evaluasi nilai pada titik 0, π/3, π/2, 2π/3. 3. Amati ketidaksimetrisan naik lambat dan turun cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada t = π/2, nilai = 1 − 0 − 1/3 = 0,667; pada t = 3π/2, nilai = −1 − 0 + 1/3 = −0,667. Latihan: Evaluasi y(t) = sin(t) − (1/2)sin(2t) + (1/3)sin(3t) pada t = π/6 dan t = 5π/6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus integral koefisien Fourier a_n dan b_n.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan bentuk gelombang simetris vs asimetris.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan sin(2t) akan mengubah periode fundamental menjadi π (periode gabungan tetap 2π!).</p>
  </details>
  <details>
  <summary><h3>C. Mengapa harmonik tinggi mengubah bentuk bukan periode</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa KPK dari periode (T, T/2, T/3, ..., T/n) tetap sama dengan T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan invariansi periode fundamental saat harmonik kelipatan bulat ditambahkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Periode harmonik ke-n adalah T/n.</li>
    <li>Selama n bilangan bulat, satu siklus T memuat tepat n siklus harmonik ke-n.</li>
    <li>Oleh karena itu y(t + T) = y(t) tetap berlaku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap fungsi yang tersusun atas kombinasi linear sin(nωt) dan cos(nωt) dengan n bilangan bulat tetap memiliki periode T = 2π/ω. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan t + T ke setiap suku sin(nω(t + T)). 2. Karena nωT = 2πn (kelipatan bulat 2π), tiap suku kembali ke nilai semula.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y(t) = sin(2t) + 0,5 cos(6t) + 0,2 sin(10t) tetap berperiode fundamental T = π (sama dengan suku pertama sin(2t)). Latihan: Tentukan periode fundamental dari 3 cos(4t) + sin(8t) − 2 cos(12t).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila salah satu suku berfrekuensi non-kelipatan bulat (seperti sin(√2 t)).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali aturan KPK periode Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka periode selalu memendek mengikuti suku berfrekuensi paling tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan timbre alat musik dari spektrum harmonik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan proporsi amplitudo harmonik (A₁, A₂, A₃) dengan karakter bunyi seruling vs biola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan bagaimana dua gelombang berfrekuensi nada sama dapat terdengar berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Nada (pitch) ditentukan oleh frekuensi dasar f₁.</li>
    <li>Warna bunyi (timbre) ditentukan oleh rasio amplitudo harmonik atas.</li>
    <li>Gelombang murni (sinus tunggal) terdengar datar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alat musik yang memainkan nada dasar sama menghasilkan bentuk gelombang berbeda karena komposisi relatif amplitudo harmonik ke-n yang khas bagi tiap instrumen. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi frekuensi dasar f₁ sebagai nada. 2. Bandingkan rasio A₂/A₁ dan A₃/A₁ untuk membedakan kekayaan harmonik dua bunyi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua sinyal sama-sama memiliki f₁ = 440 Hz; Sinyal A hanya A₁ = 1, sedangkan Sinyal B memiliki A₁ = 1, A₂ = 0,5, A₃ = 0,25 sehingga terdengar lebih kaya. Latihan: Gambarkan secara kualitatif perbedaan bentuk gelombang nada murni vs gelombang dengan tambahan harmonik ketiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas respons pendengaran manusia terhadap fase relatif (hukum Ohm akustik).</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan jembatan fisis nyata antara Bab 6 (harmonik tali) dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua nada berfrekuensi sama pasti memiliki bentuk grafik identik.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan menuju deret Fourier di Calculus Buku 34</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas akhir pembahasan buku ini terhadap kalkulus integral dan konvergensi tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan analisis penjumlahan berhingga (Buku 08) dari analisis deret tak berhingga (Calculus Buku 34).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 08: penjumlahan berhingga (2–4 suku), metode grafik, R-Formula, dan estimasi parameter langsung.</li>
    <li>Calculus Buku 34: integral ortogonalitas, koefisien Fourier a_n, b_n, dan konvergensi L²/titik demi titik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan batas cakupan mencegah pengulangan materi kalkulus integral lanjutan di dalam cabang Trigonometri. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah soal hanya meminta evaluasi atau sketsa beberapa suku harmonik (wilayah Buku 08). 2. Jika memerlukan perhitungan koefisien a_n via integral, arahkan ke Calculus Buku 34.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung nilai sin t + (1/3) sin 3t pada t = π/4 adalah materi Buku 08; mencari rumus umum koefisien deret Fourier untuk fungsi f(t) = |t| adalah materi Calculus Buku 34. Latihan: Klasifikasikan mana tugas Buku 08 dan mana tugas Calculus Buku 34.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pembuktian konvergensi deret tak berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perluasan harmonik Bab 19 dengan batas kurikulum yang jernih.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa menggunakan integral parsial untuk menyelesaikan soal pemodelan data dasar Buku 08.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis Parameter, Checklist Mutu Model, dan Peta Jalan Cabang</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh keterampilan transformasi gelombang dan pemodelan periodik menjadi satu daftar periksa mutu akhir serta memetakan transisi menuju rumpun Identitas dan Persamaan (Buku 10–15).</p>
  <details>
  <summary><h3>A. Matriks keputusan memilih metode superposisi</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kondisi (ω₁ vs ω₂, A₁ vs A₂, Δφ) langsung ke rumus penyelesaian yang tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode penyelesaian superposisi paling cepat untuk sebarang pasangan gelombang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ω sama, Δφ = 0 atau π → jumlah/selisih langsung (Bab 2).</li>
    <li>ω sama, A sama, Δφ umum → jumlah-ke-perkalian (Bab 3).</li>
    <li>ω sama, A beda atau a sin + b cos → R-Formula (Bab 4); ω sedikit beda → layangan (Bab 5).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan metode superposisi yang tepat bergantung pada tiga uji berurutan: kesamaan frekuensi, kesamaan amplitudo, dan nilai beda fase. Sumber: (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah ω₁ = ω₂ (jika berbeda arah → gelombang berdiri; jika dekat → layangan). 2. Uji apakah A₁ = A₂. 3. Pilih metode teringkas yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 4 sin(2t) + 7 cos(2t), ω sama dan kombinasi sin-cos → langsung gunakan R-Formula (R = √65). Latihan: Tentukan metode terbaik untuk (a) 3 sin t + 3 sin(t + π/3), (b) sin(200πt) + sin(204πt), (c) sin(3x − 2t) + sin(3x + 2t).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup superposisi dua gelombang harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–6 dalam satu tabel keputusan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus layangan pada dua gelombang yang memiliki frekuensi ω sama persis.</p>
  </details>
  <details>
  <summary><h3>B. Checklist tujuh poin verifikasi model periodik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun protokol audit cepat sebelum mempublikasikan persamaan model data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi tujuh syarat mutu dasar dari model periodik yang dibangunnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>(1) Satuan t, C, B, A, D lengkap.</li>
    <li>(2) B·T = 2π dan B positif.</li>
    <li>(3) A positif atau bentuk refleksi terjelaskan.</li>
    <li>(4) D − A memenuhi batas fisik.</li>
    <li>(5) Residual bebas bias D.</li>
    <li>(6) RMSE/A di bawah batas wajar.</li>
    <li>(7) Asumsi stabilitas tertulis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit tujuh poin menjamin setiap model periodik memenuhi konsistensi dimensional, matematis, fisis, dan statistik dasar secara serempak. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satu per satu ketujuh butir checklist. 2. Perbaiki segera bila ada satu butir yang gagal. 3. Lampirkan hasil uji pada laporan pemodelan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika poin (2) gagal karena B·T = π, seluruh hasil ramalan waktu akan meleset dua kali lipat dan wajib dikoreksi. Latihan: Terapkan checklist 7 poin pada model suhu T(t) = −6 cos((π/12)t) + 26 °C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan uji statistik lanjutan seperti uji autokorelasi Durbin-Watson.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan standar mutu dari Bab 7–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa kecocokan satu titik data lalu melewatkan enam butir verifikasi lainnya.</p>
  </details>
  <details>
  <summary><h3>C. Uji kepekaan prediksi terhadap perubahan kecil parameter</h3></summary>
  <p><strong>Catatan:</strong> Menilai seberapa besar prediksi berubah bila A, D, atau C bergeser 5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi parameter mana yang paling sensitif dalam suatu model periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan ΔD menggeser seluruh kurva secara konstan.</li>
    <li>Perubahan ΔA hanya memengaruhi titik ekstremum.</li>
    <li>Perubahan kecil pada periode ΔT memicu geseran besar seiring waktu t bertambah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada evaluasi jangka panjang (t besar), parameter frekuensi angular B = 2π/T memiliki sensitivitas tertinggi karena galatnya terakumulasi linier terhadap waktu t. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah masing-masing parameter sebesar ±5% satu per satu. 2. Bandingkan perubahan nilai y(t) di satu titik dekat puncak dan di garis tengah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model T = 12 jam, pergeseran D = 0,2 m hanya menggeser tinggi 0,2 m selalu; tetapi pergeseran T = 0,6 jam (5%) menggeser jadwal puncak sejauh 6 jam setelah 10 siklus! Latihan: Hitung perubahan nilai di t = 3 jam jika B berubah 5% pada y = 4 cos((π/6)t) + 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas formal menggunakan turunan parsial ditunda hingga Kalkulus.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan pelajaran propagasi galat Bab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua parameter memiliki bobot risiko galat yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Ringkasan perbandingan empat fungsi dasar dan batas invers</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan sifat periodik Buku 08 dengan kebutuhan pembatasan domain Buku 09.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pemecahan waktu t dari model periodik membutuhkan domain invers terbatas di Buku 09.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap nilai y_target ∈ (D − A, D + A) memiliki tak hingga banyaknya waktu t.</li>
    <li>Fungsi arccos pada kalkulator hanya memberi satu nilai sudut di [0, π].</li>
    <li>Buku 09 membedah penuh sifat, grafik, dan domain fungsi invers trigonometri.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena sifat berulang gelombang periodik, pencarian solusi waktu t dari suatu nilai simpangan selalu membutuhkan pemetaan balik melalui domain utama fungsi invers trigonometri. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi rentang [0, π] keluaran arccos. 2. Gunakan simetri terhadap puncak C untuk mendapatkan solusi kedua dalam satu periode. 3. Tambahkan k·T untuk periode berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk memecahkan cos(πt/6) = 0,5, arccos(0,5) = π/3 hanya memberi t = 2 jam; solusi kedua t = 10 jam didapat dari simetri siklus 12 jam. Latihan: Jelaskan mengapa kalkulator tidak bisa langsung mengeluarkan t = 10 jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh fungsi invers arcsin, arccos, dan arctan diserahkan ke Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca langsung ke buku tetangga berikutnya (Blueprint Buku 09).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada keluaran tunggal kalkulator ketika soal menanyakan seluruh waktu dalam satu siklus.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan menuju rumpun Identitas dan Persamaan (Buku 10–15)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan keterampilan prasyarat dari Buku 08 untuk memasuki rumpun berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan keterkaitan materi Buku 08 terhadap Buku 09–15 dan Calculus Buku 34.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 08 (tuntas): superposisi, R-Formula, layangan, gelombang berdiri, model periodik.</li>
    <li>Buku 09: fungsi invers trigonometri.</li>
    <li>Buku 10–15: pembuktian identitas majemuk, rumus jumlah-selisih sudut, dan persamaan trigonometri umum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kejelasan peta jalan menjaga kesinambungan belajar serta mencegah tumpang tindih antar-buku dalam cabang 14. Trigonometri. Sumber: (Abramson, 2021), Precalculus 2e (OpenStax, Bab 6.1 & 7.6); (Ling, Sanny, & Moebs, 2016), University Physics Volume 1 (OpenStax, Bab 16.5–16.6); (Gelfand & Saul, 2001), Trigonometry (Springer Science+Business Media).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tinjau checklist 20.B sebagai evaluasi akhir penguasaan Buku 08. 2. Tandai konsep rumus jumlah sudut yang perlu diperdalam secara formal pada Buku 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggunaan identitas sin u + sin v di Buku 08 berfokus pada hasil gelombang dan selubung, sedangkan pembuktian umum serta manipulasi identitasnya dibedah penuh di Buku 12. Latihan: Kelompokkan tiga topik berikut ke buku yang sesuai: (a) grafik y = arcsin x, (b) rumus sin(A+B), (c) model pasang surut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan silabus lengkap di luar kaitan langsung dengan cabang Trigonometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Blueprint Buku 08 secara utuh dan terarah.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua topik persamaan trigonometri sudah tuntas di Buku 08.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Rujukan primer dan buku ajar akademik standar yang melandasi seluruh definisi, identitas superposisi, mekanisme gelombang, dan prosedur pemodelan periodik pada Buku 08.</p>
<ul>
  <li>Abramson, J. (2021). <em>Precalculus 2e</em> (Bab 6.1 Graphs of the Sine and Cosine Functions; Bab 7.6 Modeling with Trigonometric Functions). OpenStax, Rice University. https://openstax.org/books/precalculus-2e/pages/6-1-graphs-of-the-sine-and-cosine-functions</li>
  <li>Ling, S. J., Sanny, J., &amp; Moebs, W. (2016). <em>University Physics Volume 1</em> (Bab 16.5 Interference of Waves; Bab 16.6 Standing Waves and Resonance). OpenStax, Rice University. https://openstax.org/books/university-physics-volume-1/pages/16-introduction</li>
  <li>Gelfand, I. M., &amp; Saul, M. (2001). <em>Trigonometry</em>. Birkhäuser / Springer Science+Business Media.</li>
</ul>
</details>
