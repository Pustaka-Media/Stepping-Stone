<h1>Pengantar Ruang Metrik: Jarak, Bola, dan Topologi Induks</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 13. Topologi | Rumpun 01. Ruang Metrik | Buku 01.</p>

<p><strong>Batas Cakupan:</strong> definisi dan aksioma ruang metrik, contoh ruang metrik klasik dan non-geometris (Euclid, Manhattan, Chebyshev, diskret, Hamming, produk, dan ruang fungsi C[a, b] serta ℓ^∞), bola terbuka, bola tertutup, sfera, persekitaran titik, sifat Hausdorff, konstruksi topologi terinduksi T_d, ekuivalensi topologis metrik, serta jarak titik ke himpunan dan pengantar Hausdorff. Pembahasan rinci operasi himpunan terbuka/tertutup, interior, penutup, titik batas, dan himpunan padat menjadi milik Buku 02; konvergensi barisan, kekompakan, dan kelengkapan menjadi milik Buku 03–05; ruang topologi umum tanpa metrik menjadi milik Rumpun 02.</p>

<h2>Daftar Bab Buku 01</h2>
<ol>
  <li>Bab 1: Gagasan jarak abstrak</li>
  <li>Bab 2: Aksioma metrik</li>
  <li>Bab 3: Contoh ruang metrik</li>
  <li>Bab 4: Metrik pada ruang fungsi</li>
  <li>Bab 5: Bola terbuka</li>
  <li>Bab 6: Bola tertutup dan sfera</li>
  <li>Bab 7: Persekitaran titik</li>
  <li>Bab 8: Topologi yang terinduksi metrik</li>
  <li>Bab 9: Memeriksa aksioma topologi pada metrik</li>
  <li>Bab 10: Metrik dan jarak antarhimpunan</li>
  <li>Bab 11: Tabel contoh ruang metrik</li>
  <li>Bab 12: Kesalahan umum ruang metrik</li>
  <li>Bab 13: Latihan aksioma metrik</li>
  <li>Bab 14: Latihan bola dan persekitaran</li>
  <li>Bab 15: Soal cerita jarak pada jaringan kota</li>
  <li>Bab 16: Menaksir bentuk bola</li>
  <li>Bab 17: Metrik dan topologi</li>
  <li>Bab 18: Kajian kasus metrik kota dan bolanya</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan jarak abstrak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun jembatan intuisi dari jarak garis lurus di R^2 menuju konsep abstrak metrik pada sembarang himpunan.</p>
  <details>
  <summary><h3>A. Dari jarak Euclid ke fungsi jarak umum</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa kata 'jarak' dapat diterapkan pada grid kota, kata biner, dan grafik fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kebutuhan mengabstraksikan jarak |x - y| ke pasangan titik sembarang x, y ∈ X.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan jarak garis lurus di jalan raya grid; contoh jarak pengeditan/Hamming pada untai biner; jarak antar fungsi kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi jarak d memetakan pasangan (x, y) ∈ X × X ke bilangan riil tak negatif R_{≥0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi himpunan objek X; tentukan ukuran ketidakmiripan dua objek; uji apakah nilai jarak masuk akal (nol bila sama, simetris, tak memotong jalur secara curang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak antara P = (0, 0) dan Q = (3, 4) bernilai 5 pada bidang Euclid, tetapi 7 pada grid kota Manhattan dan 4 pada gerakan catur raja. Latihan: bandingkan jarak Euclid dan jarak Manhattan antara (1, 2) dan (5, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma topologi umum tanpa metrik (ditangani di Rumpun 02).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka landasan seluruh buku menuju aksioma formal pada Bab 2. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira satu himpunan X hanya dapat diberi tepat satu fungsi jarak.</p>
  </details>
  <details>
  <summary><h3>B. Empat sifat intuitif jarak yang wajar</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ekspektasi alami sebelum menguncinya ke aksioma matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan sifat tak negatif, identitas, simetri, dan ketidaksamaan segitiga ke pengalaman nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa jarak tak boleh negatif; jarak ke diri sendiri nol; jarak A ke B sama dengan B ke A; rute memutar tidak lebih pendek dari rute langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Empat syarat intuitif: (M1) tak negatif, (M2) d(x, y) = 0 ⇔ x = y, (M3) simetri, (M4) segitiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap kandidat fungsi jarak d, beri satu contoh konkret yang menguji keempat sifat tersebut satu per satu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: biaya parkir satu arah atau waktu tempuh jalan satu arah dapat melanggar simetri (d(A, B) ≠ d(B, A)) sehingga bukan metrik. Latihan: periksa sifat intuitif mana yang dilanggar oleh d(x, y) = (x - y)^2 pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas quasi-metrik atau pseudometrik secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perumusan formal aksioma metrik pada Subbab 2.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'semakin mirip' sama dengan 'jarak semakin besar'.</p>
  </details>
  <details>
  <summary><h3>C. Objek bukan geometri sebagai titik ruang</h3></summary>
  <p><strong>Catatan:</strong> Memperluas imajinasi pembaca agar fungsi, barisan, dan kode biner diperlakukan sebagai titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh ruang himpunan X yang anggotanya bukan pasangan koordinat (x, y).</p>
  <h4>Poin bahasan</h4>
  <p>Untai biner panjang n; polinomial berderajat ≤ 2; fungsi kontinu pada [0, 1]; barisan terbatas ℓ^∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik x ∈ X dapat berupa objek abstrak seperti x = "10110" ∈ {0, 1}^5 atau x = f ∈ C[0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan dulu anggota ruang X; definisikan aturan membandingkan dua anggota; verifikasi keluaran berupa bilangan riil tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak Hamming antara x = "10110" dan y = "11010" adalah 2 (berbeda di posisi ke-2 dan ke-3). Latihan: hitung jarak Hamming antara "0000" dan "1010".</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori pengkodean koreksi galat (cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan ruang fungsi pada Bab 4 dan ruang diskret pada Bab 3. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap membayangkan setiap titik ruang metrik wajib mempunyai koordinat kartesius.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan metrik dan norma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa ruang bernorma selalu menghasilkan metrik, tetapi tidak sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan struktur aljabar ruang bernorma (X, ∥·∥) dari struktur jarak murni (X, d).</p>
  <h4>Poin bahasan</h4>
  <p>Metrik terinduksi d(x, y) = ∥x - y∥; contoh metrik yang tidak berasal dari norma (metrik diskret dan metrik terbatas d/(1 + d)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang metrik tidak memerlukan operasi penjumlahan x + y atau perkalian skalar αx.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah X punya operasi vektor; bila tidak, hanya konsep metrik d(x, y) yang berlaku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: metrik diskret d(x, y) = 1 untuk x ≠ y melanggar homogenitas d(2x, 2y) = 2d(x, y), sehingga tidak berasal dari norma mana pun. Latihan: periksa apakah d(x, y) = min(|x - y|, 1) berasal dari suatu norma di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ruang Banach atau ruang Hilbert secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah pencampuran dengan cabang Aljabar Linier dan Analisis Fungsional. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis d(x, y) = d(x - y, 0) pada ruang metrik umum tanpa struktur vektor.</p>
  </details>
  <details>
  <summary><h3>E. Peta isi Buku 01 terhadap Rumpun 01 Ruang Metrik</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan batas materi Buku 01 agar tidak bertumpuk dengan Buku 02–05.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan fokus Buku 01 (aksioma metrik, bola, persekitaran, topologi induksi) dari Buku 02 (himpunan terbuka/tertutup, batas, penutup).</p>
  <h4>Poin bahasan</h4>
  <p>Cakupan Buku 01: aksioma, contoh, bola, persekitaran, topologi induksi; Buku 02: operasi himpunan terbuka/tertutup, interior, penutup, batas, padat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan Rumpun 01: Buku 01 (metrik &amp; bola) → Buku 02 (terbuka/tertutup) → Buku 03–05 (konvergensi, kekompakan, kelengkapan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas ini untuk menahan pembahasan penutup Ā dan titik batas ∂A hingga Buku 02.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 01 memperkenalkan bola terbuka B(x, r) dan membuktikan keluarga semua bola terbuka membentuk basis topologi; pembahasan himpunan padat ditunda ke Buku 02. Latihan: kelompokkan topik 'bola tertutup', 'titik batas', 'metrik sup', dan 'metrik Hamming' ke Buku 01 atau 02.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas barisan Cauchy atau ruang lengkap (ditunda ke buku kelengkapan).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan mengantar ke aksioma formal Bab 2. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membahas kekompakan dan kelengkapan sebelum menguasai bola terbuka dan basis topologi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aksioma metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan definisi formal ruang metrik (X, d), menurunkan sifat akibatnya, serta menunjukkan kemandirian aksioma.</p>
  <details>
  <summary><h3>A. Definisi formal ruang metrik (X, d)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan empat aksioma metrik dalam bentuk logika presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan kembali keempat aksioma metrik beserta kuantifier universalnya dengan tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi d: X × X → R; (M1) d(x, y) ≥ 0; (M2) d(x, y) = 0 ⇔ x = y; (M3) d(x, y) = d(y, x); (M4) d(x, z) ≤ d(x, y) + d(y, z).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (X, d) disebut ruang metrik bila X ≠ ∅ (atau himpunan sembarang) dan d memenuhi (M1)–(M4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan (X, d) ruang metrik, verifikasi keempat aksioma secara berurutan bagi sembarang x, y, z ∈ X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R, d(x, y) = |x - y| memenuhi keempat aksioma lewat sifat nilai mutlak. Latihan: tulis secara eksplisit dua arah implikasi (⇒ dan ⇐) pada aksioma (M2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang metrik diperluas (mengizinkan nilai ∞).</p>
  <h4>Keterkaitan</h4>
  <p>Acuan utama untuk seluruh pembuktian pada Bab 3, 4, dan 13. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan x = y ⇒ d(x, y) = 0 pada (M2) dan melupakan arah sebaliknya d(x, y) = 0 ⇒ x = y.</p>
  </details>
  <details>
  <summary><h3>B. Menurunkan tak negatif dari (M2)–(M4)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa aksioma (M1) sebenarnya merupakan akibat dari tiga aksioma lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d(x, y) ≥ 0 menggunakan substitusi z = x pada ketidaksamaan segitiga.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi z = x pada (M4): d(x, x) ≤ d(x, y) + d(y, x); pakai (M2) dan (M3) untuk memperoleh 0 ≤ 2d(x, y).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema reduksi aksioma: (M2) + (M3) + (M4) ⇒ (M1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 0 = d(x, x) ≤ d(x, y) + d(y, x) = 2d(x, y), lalu bagi 2 untuk menyimpulkan d(x, y) ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: inilah alasan beberapa buku teks seperti Munkres merangkum aksioma metrik menjadi hanya tiga butir. Latihan: periksa apakah langkah pembagian 2 sah bila (M3) dihapus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas varian aksioma metrik non-standar seperti ultrametrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan formulasi 4-aksioma Kreyszig dengan formulasi 3-aksioma Munkres. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (M1) bebas secara logis dari (M2)–(M4).</p>
  </details>
  <details>
  <summary><h3>C. Ketidaksamaan segitiga terbalik |d(x, z) - d(y, z)| ≤ d(x, y)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ketimpangan penting yang dipakai untuk menguji kekontinuan fungsi jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan |d(x, z) - d(y, z)| ≤ d(x, y) untuk semua x, y, z ∈ X.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kali pemakaian (M4): d(x, z) ≤ d(x, y) + d(y, z) dan d(y, z) ≤ d(y, x) + d(x, z); penggabungan memakai (M3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua x, y, z ∈ X: |d(x, z) - d(y, z)| ≤ d(x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pindahkan d(y, z) ke kiri; lakukan hal sama dengan x dan y ditukar; terapkan d(y, x) = d(x, y) dan gabungkan menjadi nilai mutlak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2 dengan x = (0, 0), y = (3, 0), z = (3, 4), diperoleh |5 - 4| = 1 ≤ 3 = d(x, y). Latihan: uji ketimpangan segitiga terbalik untuk metrik Manhattan pada tiga titik yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat Lipschitz umum untuk fungsi antara dua ruang metrik berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 10 (jarak titik ke himpunan). Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menukar peran x dan y sehingga hanya membuktikan d(x, z) - d(y, z) ≤ d(x, y) tanpa tanda nilai mutlak.</p>
  </details>
  <details>
  <summary><h3>D. Ketidaksamaan segi-banyak (segitiga diperluas)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas (M4) ke rantai berhingga n titik menggunakan induksi matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d(x_1, x_n) ≤ ∑_{i=1}^{n-1} d(x_i, x_{i+1}) untuk semua n ≥ 2.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah basis n = 2 dan n = 3; langkah induksi memisahkan titik x_n dari rantai x_1, ..., x_{n-1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang barisan hingga x_1, ..., x_n ∈ X: d(x_1, x_n) ≤ d(x_1, x_2) + ... + d(x_{n-1}, x_n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan (M4) sebagai d(x_1, x_n) ≤ d(x_1, x_{n-1}) + d(x_{n-1}, x_n) lalu terapkan hipotesis induksi pada suku pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: rute (0, 0) → (1, 0) → (1, 2) → (3, 4) di R^2 memberi jarak langsung 5 ≤ 1 + 2 + √8 ≈ 5,83. Latihan: buktikan kasus n = 4 secara eksplisit tanpa menyebut induksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas panjang kurva tak hingga (rektifiabilitas).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari konsep jarak lintasan terpendek pada jaringan kota di Bab 15. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai d(x_1, x_n) ≤ d(x_1, x_2) + ... tanpa menyatakan secara jelas arah ketimpangan ≤.</p>
  </details>
  <details>
  <summary><h3>E. Pseudometrik, semimetrik, dan contoh kegagalan aksioma</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dampak menghapus satu per satu aksioma (M2), (M3), atau (M4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan fungsi yang gagal memenuhi tepat satu aksioma metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Pseudometrik (gagal d(x, y) = 0 ⇒ x = y); semimetrik (gagal segitiga); kuasimetrik (gagal simetri).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d(x, y) = |x_1 - y_1| pada R^2 adalah pseudometrik; d(x, y) = (x - y)^2 pada R gagal (M4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan d bukan metrik, cukup sajikan satu contoh tandingan eksplisit (x, y, z) yang melanggar salah satu aksioma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d(x, y) = (x - y)^2 di R, pilih x = 0, y = 1, z = 2: d(0, 2) = 4 > 1 + 1 = d(0, 1) + d(1, 2) ⇒ gagal (M4). Latihan: berikan contoh tandingan yang membuktikan d(x, y) = |x_1 - y_1| gagal (M2) di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi hasil bagi pseudometrik menjadi metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan audit aksioma sebelum Bab 12 dan Bab 13. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menolak (M4) tanpa menuliskan tiga titik konkret beserta hitungan kedua ruas.</p>
  </details>
  <details>
  <summary><h3>F. Metrik terinduksi subruang dan metrik terbatas standar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua cara cepat menghasilkan metrik baru dari metrik lama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan pembatasan d pada A × A dan d̄(x, y) = min(d(x, y), 1) keduanya merupakan metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang metrik (A, d|_{A×A}); metrik terbatas standar d̄(x, y) = min(d(x, y), 1); varian halus d*(x, y) = d(x, y)/(1 + d(x, y)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d̄(x, y) = min(d(x, y), 1) memenuhi (M1)–(M4) dan selalu bernilai di [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk (M4) pada d̄: bagi kasus apakah salah satu d(x, y) ≥ 1 atau d(y, z) ≥ 1 (ruas kanan ≥ 1 ≥ d̄(x, z)), atau keduanya < 1 (pakai (M4) dari d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R, d̄(0, 5) = 1 dan d̄(0, 0,4) = 0,4; semua jarak di atas 1 dipangkas rata ke 1. Latihan: buktikan f(t) = t/(1 + t) bersifat naik dan subaditif f(a + b) ≤ f(a) + f(b) untuk a, b ≥ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa d dan d̄ menginduksi topologi yang sama sampai Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke perbandingan metrik topologis di Bab 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira d(x, y) = min(d(x, y), 1) mengubah urutan kedekatan di sekitar titik (padahal untuk r < 1, bola keduanya identik!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh ruang metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun katalog ruang metrik baku yang menjadi rujukan visual dan analitik di seluruh cabang Topologi.</p>
  <details>
  <summary><h3>A. Ruang Euclid (R^n, d_2)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi metrik jarak garis lurus paling standar menggunakan ketidaksamaan Cauchy–Schwarz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_2(x, y) = √(∑ (x_i - y_i)^2) memenuhi ketidaksamaan segitiga di R^n.</p>
  <h4>Poin bahasan</h4>
  <p>Ketidaksamaan Cauchy–Schwarz (∑ a_i b_i)^2 ≤ (∑ a_i^2)(∑ b_i^2); penurunan Minkowski untuk p = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_2(x, y) = (∑_{i=1}^n (x_i - y_i)^2)^{1/2} untuk x, y ∈ R^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis u = x - y dan v = y - z; kuadratkan ∥u + v∥_2^2 = ∥u∥_2^2 + 2 u·v + ∥v∥_2^2; terapkan u·v ≤ ∥u∥_2 ∥v∥_2; tarik akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: antara (0, 0) dan (3, 4), d_2 = √(9 + 16) = 5. Latihan: verifikasi Cauchy–Schwarz dan ketidaksamaan segitiga pada u = (1, 2), v = (2, -1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kasus umum ketidaksamaan Minkowski untuk p ∈ (1, ∞) selain p = 2.</p>
  <h4>Keterkaitan</h4>
  <p>Tolok ukur pembanding bagi seluruh metrik lain pada Bab 3. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menarik akar per suku √(a^2 + b^2) = |a| + |b| saat menyederhanakan d_2.</p>
  </details>
  <details>
  <summary><h3>B. Metrik Manhattan (d_1) dan metrik maksimum/Chebyshev (d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua metrik grid paling penting di R^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan (M1)–(M4) bagi d_1 dan d_∞ serta membandingkan nilainya terhadap d_2.</p>
  <h4>Poin bahasan</h4>
  <p>d_1(x, y) = ∑ |x_i - y_i|; d_∞(x, y) = max_i |x_i - y_i|; ketimpangan d_∞ ≤ d_2 ≤ d_1 ≤ n · d_∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk R^2: d_∞(x, y) ≤ d_2(x, y) ≤ d_1(x, y) ≤ 2 d_∞(x, y) dan d_2(x, y) ≤ √2 d_∞(x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti (M4) pada d_1: pakai |a + b| ≤ |a| + |b| tiap koordinat lalu jumlahkan; pada d_∞: pakai |x_i - z_i| ≤ d_∞(x, y) + d_∞(y, z) lalu ambil maksimum atas i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada (0, 0) dan (3, 4): d_∞ = 4 ≤ d_2 = 5 ≤ d_1 = 7 ≤ 2(4) = 8. Latihan: uji rantai ketimpangan yang sama untuk (1, -2) dan (5, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat norm ℓ_p pada dimensi tak hingga (Rumpun 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh inti studi kasus kota pada Bab 18 dan bentuk bola pada Bab 5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis max(a_i + b_i) = max(a_i) + max(b_i) padahal yang benar adalah ≤.</p>
  </details>
  <details>
  <summary><h3>C. Ruang metrik diskret</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metrik paling ekstrem di mana setiap dua titik berbeda berjarak tepat 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_diskret memenuhi (M1)–(M4) pada sembarang himpunan tak kosong X.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi 0 bila x = y, 1 bila x ≠ y; verifikasi (M4) lewat pemisahan kasus x = z versus x ≠ z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_diskret(x, y) = 0 jika x = y, dan 1 jika x ≠ y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk (M4): jika x = z maka ruas kiri 0 ≤ ruas kanan; jika x ≠ z maka minimal salah satu y ≠ x atau y ≠ z sehingga ruas kanan ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X = {a, b, c}, d(a, b) = d(b, c) = d(a, c) = 1. Latihan: buktikan kasus x = z dan x ≠ z secara lengkap tanpa melompati kemungkinan x = y = z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat himpunan terbuka/tertutup ruang diskret secara penuh (ditangani Buku 02 Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Contoh tandingan utama untuk hampir semua intuisi geometris di R^n. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada ruang diskret bola berjari-jari 1 memuat seluruh ruang (padahal B(x, 1) = {x}!).</p>
  </details>
  <details>
  <summary><h3>D. Metrik Hamming pada himpunan untai biner {0, 1}^n</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan aplikasi konkret teori ruang metrik pada ilmu komputer dan komunikasi data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jarak Hamming memenuhi (M1)–(M4) pada {0, 1}^n.</p>
  <h4>Poin bahasan</h4>
  <p>Pencacahan posisi berbeda; pembuktian (M4) memakai fakta bahwa jika s_i ≠ u_i maka s_i ≠ t_i atau t_i ≠ u_i.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_H(s, t) = |{i ∈ {1, ..., n} : s_i ≠ t_i}|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan indikator δ(s_i, t_i) = 0 jika sama, 1 jika beda; perhatikan d_H adalah jumlah n metrik diskret satu dimensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d_H("10110", "11010") = 2 dan d_H("000", "111") = 3. Latihan: hitung d_H("10101", "01100") dan cek ketidaksamaan segitiga dengan "11100".</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kode koreksi galat BCH atau Reed–Solomon.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan contoh non-geometris Bab 1.C dengan struktur formal Bab 2. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih nilai biner (seperti |5 - 3|) alih-alih banyaknya posisi bit yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Metrik hasil kali pada X × Y</h3></summary>
  <p><strong>Catatan:</strong> Membangun ruang metrik pada produk Kartesius dua ruang metrik (X, d_X) dan (Y, d_Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_max((x_1, y_1), (x_2, y_2)) = max(d_X(x_1, x_2), d_Y(y_1, y_2)) merupakan metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga pilihan baku: d_1 = d_X + d_Y, d_2 = √(d_X^2 + d_Y^2), dan d_max = max(d_X, d_Y).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_max(p, q) = max(d_X(p_1, q_1), d_Y(p_2, q_2)) untuk p = (p_1, p_2), q = (q_1, q_2) ∈ X × Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan (M4) pada d_X dan d_Y masing-masing; pakai fakta max(a + b, c + d) ≤ max(a, c) + max(b, d).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika X = R (metrik biasa) dan Y = {0, 1} (metrik diskret), jarak antara (2, 0) dan (2, 1) pada d_max adalah max(0, 1) = 1. Latihan: hitung jarak d_1 dan d_max antara (1, 0) dan (4, 1) pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi produk tak hingga (Rumpun 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konstruksi d_1, d_2, d_∞ dari Subbab 3.A–3.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan metrik produk dari metrik yang hanya mengambil satu koordinat (pseudometrik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Metrik pada ruang fungsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep ruang metrik ke himpunan fungsi kontinu C[a, b] dan ruang barisan.</p>
  <details>
  <summary><h3>A. Ruang fungsi kontinu C[a, b] dan metrik sup (d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan jarak keseragaman antar dua grafik fungsi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_∞(f, g) = max_{t∈[a,b]} |f(t) - g(t)| memenuhi (M1)–(M4) pada C[a, b].</p>
  <h4>Poin bahasan</h4>
  <p>Peran Teorema Nilai Ekstrem agar nilai maksimum tercapai; makna geometris 'pita vertikal tersempit'; verifikasi (M1)–(M4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_∞(f, g) = max_{t ∈ [a, b]} |f(t) - g(t)| untuk f, g ∈ C[a, b].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis h(t) = |f(t) - g(t)|; maksimum ada karena h kontinu pada [a, b] kompak; untuk (M4), ambil max sesudah memakai |f(t) - k(t)| ≤ |f(t) - g(t)| + |g(t) - k(t)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C[0, 1], untuk f(t) = t dan g(t) = t^2, selisih |t - t^2| mencapai maksimum di t = 1/2 bernilai 1/4, jadi d_∞(f, g) = 0,25. Latihan: hitung d_∞(f, g) pada C[0, 1] untuk f(t) = 2t dan g(t) = t + 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelengkapan C[a, b] terhadap konvergensi seragam (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep fungsi kalkulus dengan geometri abstrak Bab 1–3. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'max' pada interval terbuka (0, 1) tanpa syarat 'sup' (maksimum bisa tak tercapai pada C(0, 1)).</p>
  </details>
  <details>
  <summary><h3>B. Metrik integral (d_1) pada C[a, b]</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ukuran jarak berbasis luas daerah di antara dua kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_1(f, g) = ∫_a^b |f(t) - g(t)| dt memenuhi (M1)–(M4) pada C[a, b].</p>
  <h4>Poin bahasan</h4>
  <p>Peran kekontinuan untuk membuktikan ∫_a^b |f - g| = 0 ⇒ f = g; kelinearan dan monotonisitas integral.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_1(f, g) = ∫_a^b |f(t) - g(t)| dt untuk f, g ∈ C[a, b].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk (M2) arah balik: andaikan ∃ t_0 dengan |f(t_0) - g(t_0)| = ε > 0; pakai kekontinuan untuk mendapat interval kecil bernilai ≥ ε/2 sehingga integral > 0 (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C[0, 1], untuk f(t) = t dan g(t) = t^2, diperoleh d_1(f, g) = ∫_0^1 (t - t^2) dt = 1/2 - 1/3 = 1/6 ≈ 0,1667 (< 0,25 = d_∞). Latihan: hitung d_1(f, g) untuk f(t) = t dan g(t) = 1 - t pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang L^1 berbasis integral Lebesgue.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap d_∞ pada Subbab 4.A. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ∫_a^b |f - g| dt = 0 ⇒ f = g juga berlaku untuk fungsi tak kontinu (gagal bila berbeda di satu titik saja).</p>
  </details>
  <details>
  <summary><h3>C. Ketimpangan d_1(f, g) ≤ (b - a) d_∞(f, g) dan ketidaksetaraan arah balik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kedua metrik pada C[0, 1] untuk melihat mana yang lebih ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_1 ≤ (b - a) d_∞ serta membuat contoh fungsi segitiga runcing yang mematahkan d_∞ ≤ C · d_1.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi tenda segitiga tinggi 1 dan alas 2/n: d_∞(f_n, 0) = 1 tetapi d_1(f_n, 0) = 1/n → 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada C[0, 1]: d_1(f, g) ≤ d_∞(f, g), tetapi tidak ada konstanta C > 0 dengan d_∞(f, g) ≤ C · d_1(f, g).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Integralkan |f(t) - g(t)| ≤ d_∞(f, g) untuk arah pertama; bangun fungsi segitiga tinggi 1 dan lebar alas kecil ε untuk membantah arah balik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi tenda tinggi 1 di t = 1/n dan 0 di t ≥ 2/n memberi d_∞ = 1 namun luas segitiga d_1 = 1/n. Latihan: cek d_∞ dan d_1 untuk f_n(t) = t^n terhadap g(t) = 0 pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konsep ekuivalensi metrik di luar bola dasar hingga Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh kunci mengapa metrik di dimensi tak hingga tidak selalu ekuivalen seperti di R^n. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'karena semua norma di R^n ekuivalen, d_1 dan d_∞ di C[0, 1] juga pasti ekuivalen'.</p>
  </details>
  <details>
  <summary><h3>D. Ruang barisan terbatas ℓ^∞</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metrik sup pada barisan tak hingga bilangan riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ℓ^∞ = {(x_n) : sup_n |x_n| < ∞} dengan d_∞(x, y) = sup_n |x_n - y_n| adalah ruang metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa batas terbatas (bounded) diperlukan agar d_∞(x, y) < ∞; perbedaan sup dari max.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_∞(x, y) = sup_{n ≥ 1} |x_n - y_n| untuk x, y ∈ ℓ^∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan |x_n - y_n| ≤ |x_n| + |y_n| ≤ M_x + M_y sehingga sup berhingga; bukti (M4) lewat sup sesudah ketidaksamaan segitiga per suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan x = (1, 1/2, 1/3, ...) dan y = (0, 0, ...) di ℓ^∞ berjarak d_∞(x, y) = 1. Untuk x = (1 - 1/n) dan y = (0), sup = 1 meski tak ada suku yang mencapai 1. Latihan: hitung d_∞(((-1)^n), (0)) di ℓ^∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Hilbert ℓ^2 secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 4.A ke domain diskret tak hingga. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan max alih-alih sup pada barisan tak hingga seperti (1 - 1/n).</p>
  </details>
  <details>
  <summary><h3>E. Mengapa C[a, b] tidak sama dengan C(a, b) bagi d_∞</h3></summary>
  <p><strong>Catatan:</strong> Menekankan peran penting titik ujung dan kekompakan domain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan fungsi f(t) = 1/t ∈ C(0, 1) yang merusak keberhinggaan metrik sup.</p>
  <h4>Poin bahasan</h4>
  <p>Pada interval terbuka (0, 1), fungsi kontinu tidak wajib terbatas; solusinya adalah membatasi ke ruang fungsi kontinu terbatas C_b(0, 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(t) = 1/t kontinu pada (0, 1) namun sup_{t ∈ (0, 1)} |f(t)| = ∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji keterbatasan selisih |f(t) - g(t)| sebelum mendefinisikan d_∞ pada domain tak kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d_∞(1/t, 0) = ∞ pada C(0, 1) sehingga melanggar syarat keluaran bilangan riil. Latihan: periksa apakah f(t) = sin(1/t) terbatas pada (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas compact-open topology umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 menuju geometri bola di Bab 5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis d_∞(f, g) = max |f - g| pada ruang semua fungsi kontinu di R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Bola terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep 'lingkungan sekitar titik' ke dalam himpunan bola terbuka B(x, r).</p>
  <details>
  <summary><h3>A. Definisi formal bola terbuka B(x, r)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan bola terbuka sebagai himpunan titik berjarak ketat kurang dari r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dan menafsirkan B_d(x, r) = {y ∈ X : d(x, y) < r} untuk r > 0.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat jari-jari r > 0; fakta pusat x ∈ B(x, r); penggunaan ketimpangan ketat (<) bukan (≤).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_d(x, r) = {y ∈ X : d(x, y) < r}, dengan x ∈ X (pusat) dan r > 0 (jari-jari).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji y ∈ B(x, r), hitung d(x, y) dan periksa apakah nilainya < r secara ketat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (R, d_2), B(3, 2) = (1, 5); titik batas 1 dan 5 tidak termasuk. Latihan: tentukan anggota B(0, 1) pada (R, d_2) versus pada (Z, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat keterbukaan himpunan secara umum (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi menuju sifat basis topologi di Bab 8 dan Bab 9. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik berjarak tepat r ke dalam bola terbuka B(x, r).</p>
  </details>
  <details>
  <summary><h3>B. Bentuk bola terbuka di R^2 untuk d_1, d_2, dan d_∞</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara visual tiga geometri bola satuan di sekitar titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambar dan menentukan pertidaksamaan batas serta luas B_1(0, 1), B_2(0, 1), dan B_∞(0, 1) di R^2.</p>
  <h4>Poin bahasan</h4>
  <p>d_1: belah ketupat (luas 2); d_2: cakram lingkaran (luas π); d_∞: persegi sisi 2 (luas 4); inklusi B_1 ⊂ B_2 ⊂ B_∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R^2: B_1(0, 1) = {(x, y) : |x| + |y| < 1}; B_∞(0, 1) = (-1, 1) × (-1, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan rumus d(0, (x, y)) < 1; tandai titik potong sumbu dan sudut; hitung luas daerah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: perbandingan luas di R^2 memenuhi 2 < π ≈ 3,1416 < 4, sejalan dengan inklusi B_1(0, 1) ⊂ B_2(0, 1) ⊂ B_∞(0, 1). Latihan: periksa apakah titik (0,6, 0,6) berada di dalam B_1, B_2, atau B_∞ satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bola satuan untuk norma L_p dengan p < 1 (bukan cembung).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.B ke perbandingan inklusi bola di Bab 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap 'bola' dalam ruang metrik harus berbentuk bundar seperti lingkaran.</p>
  </details>
  <details>
  <summary><h3>C. Bola terbuka pada ruang diskret dan ruang Hamming</h3></summary>
  <p><strong>Catatan:</strong> Melihat perilaku mengejutkan bola ketika r melewati ambang 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan anggota B(x, r) pada ruang diskret untuk r ≤ 1 versus r > 1 serta bola Hamming kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Diskret: B(x, r) = {x} untuk 0 < r ≤ 1, dan B(x, r) = X untuk r > 1; Hamming: cacah titik dalam bola = ∑_{k=0}^{⌊r⌋} C(n, k).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (X, d_diskret): r = 1 ⇒ B(x, 1) = {x}; r = 1,01 ⇒ B(x, 1,01) = X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai r terhadap 1 pada ruang diskret; pada Hamming, cacah string yang berbeda tepat k bit dari x untuk setiap k < r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada {0, 1}^3, B_H("000", 1,5) memuat "000" dan ketiga string berbeda 1 bit ("100", "010", "001"), total 4 titik. Latihan: tentukan anggota B_diskret(a, 0,5), B_diskret(a, 1), dan B_diskret(a, 2) pada X = {a, b, c}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas pengepakan bola Hamming (Hamming bound).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekhasan ruang non-Euclid sebelum Bab 6 dan Bab 18. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis B_diskret(x, 1) = X karena mengira r = 1 sudah mencakup jarak 1.</p>
  </details>
  <details>
  <summary><h3>D. Bola terbuka sebagai pita pada ruang fungsi C[a, b]</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan bola B_∞(f, ε) sebagai tabung vertikal selebar 2ε di sekitar kurva f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan syarat g ∈ B_∞(f, ε) sebagai f(t) - ε < g(t) < f(t) + ε untuk semua t ∈ [a, b].</p>
  <h4>Poin bahasan</h4>
  <p>Konsep kedekatan seragam; pita ε-tabung; perbandingan terhadap bola d_1 yang mengizinkan lonjakan lokal tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_∞(f, ε) = {g ∈ C[a, b] : ∀ t ∈ [a, b], |g(t) - f(t)| < ε}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar grafik f(t) + ε dan f(t) - ε; periksa apakah seluruh kurva g(t) berada ketat di antara kedua kurva batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi g(t) = t^2 tidak berada di B_∞(t, 0,2) pada [0, 1] karena |0,5 - 0,25| = 0,25 ≥ 0,2, tetapi berada di B_∞(t, 0,3). Latihan: uji apakah g(t) = t + 0,1 sin(10t) berada di B_∞(t, 0,2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi seragam barisan fungsi (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.A ke konsep kedekatan topologis. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan bola B_∞(f, ε) dengan syarat luas ∫ |f - g| < ε.</p>
  </details>
  <details>
  <summary><h3>E. Sifat inklusi bola kecil di dalam bola besar</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat kunci yang membuat bola terbuka membentuk basis topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika y ∈ B(x, r), maka ∃ δ > 0 sehingga B(y, δ) ⊆ B(x, r).</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan δ = r - d(x, y) > 0; pembuktian memakai ketidaksamaan segitiga (M4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ y ∈ B(x, r), ambil δ = r - d(x, y) > 0 ⇒ B(y, δ) ⊆ B(x, r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang z ∈ B(y, δ); pakai d(x, z) ≤ d(x, y) + d(y, z) < d(x, y) + (r - d(x, y)) = r ⇒ z ∈ B(x, r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, x = (0, 0), r = 5, y = (3, 0) memberi δ = 5 - 3 = 2; setiap titik berjarak < 2 dari (3, 0) dijamin berjarak < 5 dari (0, 0). Latihan: tentukan nilai δ terbesar bagi y = (1, 1) di dalam B_1((0, 0), 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat umum basis ruang topologi abstrak (dibahas di Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Kunci utama pembuktian pada Bab 8 dan Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih δ = r alih-alih δ = r - d(x, y) sehingga bola baru bisa meluap keluar dari B(x, r).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Bola tertutup dan sfera</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan bola terbuka, bola tertutup, dan sfera serta mewaspadai keanehan di ruang non-Euclid.</p>
  <details>
  <summary><h3>A. Definisi bola tertutup B̄(x, r) dan sfera S(x, r)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pertidaksamaan ≤ r dan persamaan = r dalam ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan notasi dan keanggotaan B(x, r), B̄(x, r), dan S(x, r).</p>
  <h4>Poin bahasan</h4>
  <p>B̄(x, r) = {y : d(x, y) ≤ r}; S(x, r) = {y : d(x, y) = r}; partisi disjoin B̄(x, r) = B(x, r) ∪ S(x, r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B̄_d(x, r) = {y ∈ X : d(x, y) ≤ r}; S_d(x, r) = {y ∈ X : d(x, y) = r} untuk r > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji d(x, y) terhadap r: < r (hanya bola terbuka dan tertutup), = r (sfera dan bola tertutup), > r (di luar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (R, d_2), B(3, 2) = (1, 5), B̄(3, 2) = [1, 5], dan S(3, 2) = {1, 5}. Latihan: tentukan S_1((0, 0), 1) dan S_∞((0, 0), 1) di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutup himpunan umum cl(B(x, r)) sebagai konsep topologis (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5 dan menyiapkan peringatan anomali pada Subbab 6.C. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis B(x, r) ∪ S(x, r) tanpa memisahkan ketimpangan < dan =.</p>
  </details>
  <details>
  <summary><h3>B. Anomali ruang diskret: B̄(x, 1) = X tetapi B(x, 1) = {x}</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh paling tajam bahwa penutup bola terbuka tidak selalu sama dengan bola tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa pada (X, d_diskret), B(x, 1) = {x}, S(x, 1) = X \ {x}, dan B̄(x, 1) = X.</p>
  <h4>Poin bahasan</h4>
  <p>Sfera satuan memuat seluruh titik lain; bola terbuka satuan hanya memuat pusat; perbedaan antara 'penutup' dan 'bola tertutup'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika |X| ≥ 2 dan d diskret: B(x, 1) = {x}, S(x, 1) = X \ {x}, B̄(x, 1) = X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan r = 1 ke definisi < 1, = 1, dan ≤ 1 pada fungsi d_diskret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X = {a, b, c}, B(a, 1) = {a} sedangkan B̄(a, 1) = {a, b, c} dan S(a, 1) = {b, c}. Latihan: tentukan B(a, 0,5), B̄(a, 0,5), dan S(a, 0,5) pada ruang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kekompakan himpunan diskret.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan pembaca agar tidak membawa intuisi R^n secara buta ke ruang metrik. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan B̄(x, r) selalu sama dengan penutup himpunan B(x, r) di semua ruang metrik.</p>
  </details>
  <details>
  <summary><h3>C. Keunikan bola dan ketidakunikan pusat/jari-jari</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dua bola dengan pusat dan jari-jari berbeda dapat menjadi himpunan yang sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh di ruang diskret di mana B(x, 2) = B(y, 3) = X meski x ≠ y dan 2 ≠ 3.</p>
  <h4>Poin bahasan</h4>
  <p>Di ruang metrik umum, B(x, r_1) = B(y, r_2) tidak memaksa x = y maupun r_1 = r_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (X, d_diskret): ∀ x, y ∈ X dan ∀ r_1, r_2 > 1, B(x, r_1) = B(y, r_2) = X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keanggotaan dua himpunan, bukan sekadar membandingkan parameter (x, r) secara sintaksis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ruang diskret beranggota {a, b}, B(a, 2) = {a, b} = B(b, 5). Bahkan bola berjari-jari lebih besar B(a, 0,8) = {a} bisa sama dengan B(a, 0,2) = {a}. Latihan: cari dua bola di (Z, d_2) berjari-jari berbeda yang sama sebagai himpunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat geodesik ruang metrik panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan ketelitian definisi himpunan sebelum Bab 8. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B(x, r_1) ⊂ B(x, r_2) selalu menjadi inklusi ketat bila r_1 < r_2.</p>
  </details>
  <details>
  <summary><h3>D. Diameter himpunan dan himpunan terbatas</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ukuran rentang suatu himpunan bagian A ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung diam(A) = sup{d(x, y) : x, y ∈ A} serta memeriksa keterbatasan bola.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi terbatas: diam(A) < ∞ (ekuivalen A ⊆ B(x_0, R)); ketimpangan diam(B(x, r)) ≤ 2r.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>diam(A) = sup{d(x, y) : x, y ∈ A}; untuk bola terbuka berlaku diam(B(x, r)) ≤ 2r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan diam(B(x, r)) ≤ 2r, ambil y, z ∈ B(x, r) lalu gunakan d(y, z) ≤ d(y, x) + d(x, z) < r + r = 2r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, diam(B_2(0, 3)) = 6 = 2r; pada ruang diskret (|X| ≥ 2), diam(B(x, 1)) = 0 < 2 dan diam(X) = 1. Latihan: hitung diam(B_∞(0, 1)) di R^2 memakai metrik d_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema irisan bola bersarang Cantor (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan kembali pada Bab 10 (jarak antarhimpunan). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis diam(B(x, r)) = 2r sebagai kesamaan pasti di semua ruang metrik.</p>
  </details>
  <details>
  <summary><h3>E. Sfera kosong dan degenerasi pada subruang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sfera S(x, r) dapat menjadi himpunan kosong untuk nilai r tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh di (Z, d_2) dan ruang diskret tempat S(x, r) = ∅.</p>
  <h4>Poin bahasan</h4>
  <p>Sfera kosong bila tidak ada y ∈ X berjarak tepat r dari x; contoh r = 1/2 di (Z, d_2) dan r = 0,5 di ruang diskret.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di (Z, d_2): S(0, 0,5) = ∅ karena jarak antar bilangan bulat selalu bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah himpunan nilai d(X × X) memuat bilangan r sebelum menggambar sfera S(x, r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada ruang diskret, S(x, r) = ∅ untuk semua r > 0 kecuali r = 1. Latihan: tentukan himpunan semua r > 0 sehingga S(0, r) ≠ ∅ di (Z, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri diferensial sfera.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju konsep persekitaran Bab 7. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sfera S(x, r) selalu tak kosong untuk setiap r > 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Persekitaran titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan konsep persekitaran (neighborhood) titik sebagai langkah transisi langsung menuju topologi.</p>
  <details>
  <summary><h3>A. Definisi persekitaran-ε dan persekitaran umum</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bola terbuka B(x, ε) dari sembarang himpunan N yang memuat B(x, ε).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan syarat agar suatu himpunan N ⊆ X disebut persekitaran dari titik x.</p>
  <h4>Poin bahasan</h4>
  <p>N disebut persekitaran x bila ∃ ε > 0 sehingga B(x, ε) ⊆ N; fakta bahwa setiap bola terbuka B(x, r) adalah persekitaran semua titiknya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N ∈ N(x) ⇔ ∃ ε > 0, B(x, ε) ⊆ N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan N persekitaran x, konstruksikan secara eksplisit ε > 0 lalu tunjukkan ∀ y, d(x, y) < ε ⇒ y ∈ N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, [0, 2] adalah persekitaran dari x = 1 (pilih ε = 1 sehingga (0, 2) ⊆ [0, 2]), tetapi bukan persekitaran dari x = 0. Latihan: uji apakah [-1, 1] persekitaran dari 0,5 dan 1 di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan konvensi buku teks yang mewajibkan persekitaran selalu terbuka (dicatat sebagai variasi).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Bab 5 ke definisi himpunan terbuka di Bab 8. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira persekitaran titik x wajib berupa himpunan terbuka atau wajib berbentuk bola.</p>
  </details>
  <details>
  <summary><h3>B. Empat sifat sistem persekitaran di ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aksioma filter persekitaran pada titik x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa N(x) tertutup terhadap superset dan irisan berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat: (1) x ∈ N; (2) N ⊆ M ⇒ M ∈ N(x); (3) N_1, N_2 ∈ N(x) ⇒ N_1 ∩ N_2 ∈ N(x); (4) ∃ V ∈ N(x) yang menjadi persekitaran bagi setiap y ∈ V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk irisan: jika B(x, ε_1) ⊆ N_1 dan B(x, ε_2) ⊆ N_2, pilih ε = min(ε_1, ε_2) > 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil ε = min(ε_1, ε_2) untuk membuktikan B(x, ε) ⊆ N_1 ∩ N_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, (-1, 1) dan [-0,5, 2] keduanya persekitaran 0; ambil ε = min(1, 0,5) = 0,5 sehingga (-0,5, 0,5) berada di irisan keduanya. Latihan: buktikan sifat (4) menggunakan V = B(x, ε) dan Subbab 5.E.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filter Cartan umum pada ruang topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti tertutup terhadap irisan berhingga pada Bab 9. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan tak hingga persekitaran titik x selalu tetap menjadi persekitaran x (gagal: ⋂ (-1/n, 1/n) = {0}!).</p>
  </details>
  <details>
  <summary><h3>C. Sifat Hausdorff pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dua titik berbeda selalu dapat dipisahkan oleh dua bola terbuka saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi dua bola terbuka disjoin B(x, r) dan B(y, r) untuk sembarang x ≠ y.</p>
  <h4>Poin bahasan</h4>
  <p>Pilih r = d(x, y)/2 > 0; pembuktian disjoin memakai ketidaksamaan segitiga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ x ≠ y ∈ X, r = d(x, y)/2 > 0 ⇒ B(x, r) ∩ B(y, r) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan z ∈ B(x, r) ∩ B(y, r); maka d(x, y) ≤ d(x, z) + d(z, y) < r + r = d(x, y) (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, x = (0, 0) dan y = (6, 0) dipisahkan oleh B(x, 3) dan B(y, 3) yang saling lepas. Latihan: pilih r eksplisit untuk memisahkan x = (1, 1) dan y = (4, 5) di (R^2, d_1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma separasi T_3, T_4 (Urysohn) secara penuh (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ruang non-Hausdorff tidak pernah dapat dimetrisasi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih r = d(x, y) sehingga kedua bola justru saling beririsan.</p>
  </details>
  <details>
  <summary><h3>D. Persekitaran terhapus (deleted neighborhood)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan B*(x, ε) = B(x, ε) \ {x} sebagai bekal konsep limit dan titik kumpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan suatu persekitaran terhapus menjadi himpunan kosong (titik terisolasi).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi B*(x, ε) = {y : 0 < d(x, y) < ε}; titik terisolasi di ruang diskret dan Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x disebut titik terisolasi bila ∃ ε > 0 sehingga B*(x, ε) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buang titik pusat x dari B(x, ε); cek apakah masih tersisa minimal satu titik lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di ruang diskret, B*(x, 1) = ∅ sehingga setiap titik adalah titik terisolasi. Di (R, d_2), B*(x, ε) = (x - ε, x) ∪ (x, x + ε) selalu tak kosong. Latihan: uji apakah 2 titik terisolasi di (Z, d_2) dan di (Q, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi lengkap limit fungsi (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5–6 ke konsep titik kumpul di Buku 02. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persekitaran terhapus B*(x, ε) selalu tak kosong di semua ruang metrik.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan persekitaran pada dua metrik berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana mengubah metrik mengubah bentuk (atau bahkan keberadaan) persekitaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah setiap bola B_1(x, ε) memuat suatu bola B_2(x, δ) di R^2 dan apakah itu gagal pada C[0, 1].</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi bersarang B_∞(x, ε/2) ⊆ B_1(x, ε) di R^2; kegagalan inklusi bola d_∞ di dalam bola d_1 pada C[0, 1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R^2: d_1 ≤ 2 d_∞ ⇒ B_∞(x, r/2) ⊆ B_1(x, r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji apakah dua metrik punya 'persekitaran sama', periksa saling muat kedua arah: B_{d}(x, r) ⊇ B_{d'}(x, δ_1) dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, belah ketupat B_1(0, 1) memuat persegi B_∞(0, 0,5) di dalamnya. Latihan: cari δ > 0 terbesar agar B_2(0, δ) ⊆ B_1(0, 1) di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema ekuivalensi semua norma di ruang vektor berdimensi hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebagai pembuka langsung menuju topologi induksi Bab 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu arah inklusi bola saat menyatakan dua metrik ekuivalen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Topologi yang terinduksi metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara bola terbuka membangun keluarga himpunan terbuka yang disebut topologi metrik T_d.</p>
  <details>
  <summary><h3>A. Definisi himpunan terbuka via bola terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mengangkat sifat 'memuat bola di sekitar setiap titik' menjadi definisi himpunan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan definisi himpunan U ⊆ X terbuka di (X, d) dan menguji contoh sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>U terbuka ⇔ ∀ x ∈ U, ∃ ε > 0 sehingga B(x, ε) ⊆ U; himpunan kosong ∅ terbuka secara hampa (vacuously true).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_d = {U ⊆ X : ∀ x ∈ U, ∃ ε > 0, B_d(x, ε) ⊆ U}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang x ∈ U; konstruksikan ε(x) > 0 yang mungkin bergantung pada x; buktikan d(x, y) < ε ⇒ y ∈ U.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, U = (0, 1) terbuka (pilih ε = min(x, 1 - x)); sedangkan [0, 1) tidak terbuka (di x = 0 tak ada ε > 0 agar (-ε, ε) ⊆ [0, 1)). Latihan: buktikan sumbu-x tidak terbuka di (R^2, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operasi penutup dan batas himpunan secara mendalam (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Inti konseptual penghubung antara ruang metrik dan topologi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai ε > 0 harus sama (seragam) untuk semua titik x ∈ U.</p>
  </details>
  <details>
  <summary><h3>B. Topologi metrik sebagai koleksi semua gabungan bola terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ekuivalensi antara definisi ε-bola dan definisi gabungan bola terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan U terbuka ⇔ U dapat ditulis sebagai gabungan (bisa tak hingga) bola terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>U = ⋃_{x ∈ U} B(x, ε_x); peran bola terbuka sebagai basis topologi T_d.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluarga B = {B_d(x, r) : x ∈ X, r > 0} membangkitkan T_d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): untuk setiap x ∈ U ambil B(x, ε_x) ⊆ U, maka U = ⋃ B(x, ε_x). Arah (⇐): tiap titik di gabungan berada di salah satu bola sehingga memuat bola kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interval (0, 1) = ⋃_{n=3}^∞ (1/n, 1 - 1/n) adalah gabungan bola terbuka. Latihan: tuliskan himpunan {a, b} di ruang diskret sebagai gabungan bola terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas subbasis topologi umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan bukti basis formal Munkres pada Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gabungan harus berhingga atau terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Topologi terinduksi metrik diskret: topologi diskret 2^X</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa semua himpunan bagian X terbuka di ruang metrik diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa T_{d_diskret} = P(X) (himpunan kuasa dari X).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap singleton {x} = B(x, 1) terbuka; setiap A ⊆ X adalah gabungan singleton {x} untuk x ∈ A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada (X, d_diskret): ∀ A ⊆ X, A ∈ T_d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap x ∈ A, pilih ε = 1 maka B(x, 1) = {x} ⊆ A ⇒ A terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X = {1, 2, 3}, T_d memiliki 2^3 = 8 himpunan terbuka. Latihan: periksa apakah {0} terbuka di (Z, d_2) (ya, pilih ε = 1!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat keterhubungan atau kekompakan ruang diskret (Buku 02/Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 3.C ke topologi ekstrem. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya (X, d_diskret) yang memiliki {x} terbuka (padahal (Z, d_2) juga diskret secara topologis!).</p>
  </details>
  <details>
  <summary><h3>D. Ekuivalensi topologis dua metrik berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan dua metrik berbeda d_1 dan d_2 menghasilkan topologi T_{d_1} = T_{d_2} yang persis sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_1, d_2, dan d_∞ di R^2 menginduksi topologi yang sama persis.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria saling muat bola: d_1 ~ d_2 (topologis) ⇔ T_{d_1} = T_{d_2}; cukup bila c d_1 ≤ d_2 ≤ C d_1 (ekuivalensi kuat/Lipschitz).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R^2: d_∞ ≤ d_2 ≤ d_1 ≤ 2 d_∞ ⇒ T_{d_∞} = T_{d_2} = T_{d_1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan T_{d_a} = T_{d_b}, tunjukkan setiap bola B_a(x, r) memuat suatu B_b(x, δ) dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski d_1 ≠ d_2, kedua metrik menghasilkan himpunan terbuka yang identik di R^2. Demikian pula d dan d̄ = min(d, 1) menginduksi topologi identik. Latihan: buktikan T_d = T_{d̄} untuk sembarang ruang metrik (X, d).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa ekuivalensi topologis memelihara kelengkapan Cauchy (salah! R dan (-1, 1) homeomorfik namun berbeda kelengkapan).</p>
  <h4>Keterkaitan</h4>
  <p>Puncak konseptual hubungan antara metrik (Bab 3) dan topologi (Bab 8). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua metrik yang menginduksi topologi sama pasti mempunyai nilai jarak yang sama.</p>
  </details>
  <details>
  <summary><h3>E. Contoh metrik tak ekuivalen: d_∞ vs d_1 di C[0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara tegas bahwa dua metrik di C[0, 1] melahirkan topologi yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan B_∞(0, 1) terbuka di (C[0, 1], d_∞) tetapi tidak terbuka di (C[0, 1], d_1).</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan fungsi tenda tinggi 1 dan alas 2/n yang selalu berada di B_1(0, δ) untuk n cukup besar namun keluar dari B_∞(0, 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_{d_1} ⊊ T_{d_∞} (topologi d_∞ lebih halus daripada d_1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil f = 0 ∈ B_∞(0, 1); untuk sembarang δ > 0 pilih n > 1/δ sehingga f_n ∈ B_1(0, δ) namun d_∞(f_n, 0) = 1 ≥ 1 ⇒ f_n ∉ B_∞(0, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap himpunan terbuka di d_1 tetap terbuka di d_∞ (karena d_1 ≤ d_∞), tetapi tidak sebaliknya. Latihan: jelaskan arah mana inklusi T_{d_1} ⊂ T_{d_∞} berlangsung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi lemah (weak topology) pada ruang Banach.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju verifikasi aksioma topologi di Bab 9. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Terbalik menyatakan bahwa d_1 lebih halus daripada d_∞ karena nilai d_1 lebih kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Memeriksa aksioma topologi pada metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara formal bahwa T_d benar-benar memenuhi seluruh aksioma ruang topologi.</p>
  <details>
  <summary><h3>A. Tiga aksioma ruang topologi umum</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan definisi standar ruang topologi (X, T) sebagai target pembuktian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan ketiga aksioma topologi (T1)–(T3) dan membandingkannya dengan sifat bola.</p>
  <h4>Poin bahasan</h4>
  <p>(T1) ∅, X ∈ T; (T2) gabungan sembarang anggota T tetap di T; (T3) irisan berhingga anggota T tetap di T.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan (X, T) adalah ruang topologi bila T ⊆ P(X) memenuhi (T1), (T2), dan (T3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga aksioma secara terpisah; waspadai bahwa (T2) berlaku untuk gabungan sembarang (tak hingga tak terhitung), sedangkan (T3) hanya untuk irisan berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, irisan tak hingga ⋂_{n=1}^∞ (-1/n, 1/n) = {0} tidak terbuka, menegaskan mengapa (T3) wajib terbatas pada irisan berhingga. Latihan: berikan contoh irisan tak hingga bola terbuka di R^2 yang tidak terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi semua topologi abstrak non-metrisabel (Rumpun 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 ke definisi formal cabang Topologi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis (T3) berlaku untuk irisan sembarang anggota T.</p>
  </details>
  <details>
  <summary><h3>B. Bukti ∅ dan X terbuka di T_d</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi aksioma (T1) bagi topologi metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ∅ ∈ T_d secara hampa dan X ∈ T_d dengan memilih ε = 1.</p>
  <h4>Poin bahasan</h4>
  <p>Logika kuantifier universal pada himpunan kosong; inklusi B(x, 1) ⊆ X berdasarkan kodomain definisi bola.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∅ ∈ T_d (vacuous truth); ∀ x ∈ X, B(x, 1) ⊆ X ⇒ X ∈ T_d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis alasan singkat satu kalimat yang tepat bagi ∅ dan pilih ε > 0 mana pun (misalnya ε = 1) bagi X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (R, d_2), untuk setiap x ∈ R berlaku B(x, 1) = (x - 1, x + 1) ⊆ R. Latihan: cek apakah pembuktian X ∈ T_d berubah pada ruang diskret.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus khusus X = ∅ secara berkepanjangan.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah pertama dari verifikasi lengkap (T1)–(T3). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan ∅ ∈ T_d dengan mengambil 'sebarang x ∈ ∅'.</p>
  </details>
  <details>
  <summary><h3>C. Bukti gabungan sembarang himpunan terbuka tetap terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi aksioma (T2) bagi topologi metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ⋃_{α ∈ I} U_α ∈ T_d bila setiap U_α ∈ T_d.</p>
  <h4>Poin bahasan</h4>
  <p>Mengambil x ∈ ⋃ U_α ⇒ ∃ α_0 dengan x ∈ U_{α_0}; pakai keterbukaan U_{α_0} untuk memperoleh B(x, ε) ⊆ U_{α_0} ⊆ ⋃ U_α.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ x ∈ ⋃_{α ∈ I} U_α, ∃ α_0 ∈ I, ∃ ε > 0 : B(x, ε) ⊆ U_{α_0} ⊆ ⋃_{α ∈ I} U_α.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti rantai 3 baris: pilih titik x → temukan satu indeks α_0 → ambil bola di U_{α_0} lalu perluas ke gabungan penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gabungan tak hingga ⋃_{n=1}^∞ (n - 0,4, n + 0,4) tetap terbuka di R karena tiap titik x berada di salah satu interval terbuka. Latihan: terapkan bukti ini pada gabungan sembarang himpunan terbuka di (R^2, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat himpunan terbuka pada topologi ko-hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah kedua dari verifikasi lengkap (T1)–(T3). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan indeks n = 1, 2, ... saja sehingga seolah bukti hanya berlaku untuk gabungan terhitung.</p>
  </details>
  <details>
  <summary><h3>D. Bukti irisan berhingga himpunan terbuka tetap terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi aksioma (T3) bagi topologi metrik menggunakan min(ε_1, ..., ε_k).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ⋂_{i=1}^k U_i ∈ T_d bila masing-masing U_i ∈ T_d.</p>
  <h4>Poin bahasan</h4>
  <p>Mengambil ε = min{ε_1, ..., ε_k}; alasan mengapa ε > 0 dijamin karena k berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika x ∈ ⋂_{i=1}^k U_i dengan B(x, ε_i) ⊆ U_i, pilih ε = min_{1≤i≤k} ε_i > 0 ⇒ B(x, ε) ⊆ ⋂_{i=1}^k U_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan ε > 0 hanya terjamin bila himpunan {ε_1, ..., ε_k} berhingga; jika tak hingga, infimumnya bisa menjadi 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk U_1 = (-2, 2) dan U_2 = (-0,5, 3) di sekitar x = 0, pilih ε = min(2, 0,5) = 0,5 ⇒ (-0,5, 0,5) ⊆ U_1 ∩ U_2. Latihan: jelaskan di baris mana bukti gagal bila diterapkan pada ⋂_{n=1}^∞ (-1/n, 1/n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat irisan berhingga pada aksioma filter.</p>
  <h4>Keterkaitan</h4>
  <p>Langkah ketiga yang menuntaskan pembuktian bahwa (X, T_d) adalah ruang topologi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis min{ε_n} > 0 untuk barisan tak hingga (seharusnya inf, yang bisa bernilai 0!).</p>
  </details>
  <details>
  <summary><h3>E. Kriteria basis topologi dan gagasan ruang metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Merangkum syarat basis Munkres dan mendefinisikan arti 'metrisabel'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa bola terbuka B membentuk basis dan memperkenalkan pertanyaan metrisabilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Dua syarat basis: (B1) mencakup X; (B2) irisan dua bola memuat bola ketiga di sekitar tiap titik irisan. Definisi metrisabel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologi (X, T) disebut metrisabel jika ∃ metrik d pada X sehingga T = T_d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Subbab 5.E untuk memverifikasi (B2): untuk x ∈ B_1 ∩ B_2 ambil δ = min(r_1 - d(x, p_1), r_2 - d(x, p_2)) > 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang diskret metrisabel (lewat d_diskret); sebaliknya ruang dengan topologi trivial (hanya ∅ dan X) pada |X| ≥ 2 tidak metrisabel karena gagal Hausdorff (Subbab 7.C). Latihan: buktikan topologi trivial pada {a, b} tidak metrisabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Metrisasi Urysohn (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan memberi panggung ke Bab 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang topologi pasti berasal dari suatu metrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Metrik dan jarak antarhimpunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas fungsi jarak dari dua titik menjadi jarak titik ke himpunan dan jarak antar dua himpunan.</p>
  <details>
  <summary><h3>A. Jarak titik ke himpunan d(x, A)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan d(x, A) = inf_{a ∈ A} d(x, a) bagi himpunan tak kosong A ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung d(x, A) dan menjelaskan mengapa infimum tidak selalu tercapai.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat A ≠ ∅; sifat d(x, A) = 0 bila x ∈ A (dan konversnya gagal bila A tidak tertutup!); contoh A = (0, 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d(x, A) = inf{d(x, a) : a ∈ A} untuk A ⊆ X, A ≠ ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil himpunan nilai jarak {d(x, a) : a ∈ A}; cari batas bawah terbesarnya (infimum), lalu cek apakah nilai itu tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, untuk A = (0, 1) dan x = 0, diperoleh d(0, A) = 0 meskipun 0 ∉ A. Untuk A = [1, 3] dan x = -1, d(-1, A) = 2 (tercapai di a = 1). Latihan: hitung d((0, 0), A) di (R^2, d_2) untuk A = {(x, y) : x + y = 2}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat penutup Ā = {x : d(x, A) = 0} secara penuh (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas aksioma jarak Bab 2 ke objek himpunan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan d(x, A) = 0 ⇒ x ∈ A tanpa syarat himpunan A tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Sifat |d(x, A) - d(y, A)| ≤ d(x, y)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fungsi x ↦ d(x, A) bersifat 1-Lipschitz (kontinu seragam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan ketimpangan segitiga untuk jarak titik ke himpunan.</p>
  <h4>Poin bahasan</h4>
  <p>d(x, A) ≤ d(x, a) ≤ d(x, y) + d(y, a) untuk semua a ∈ A; ambil infimum atas a ∈ A; tukar x dan y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ x, y ∈ X dan A ≠ ∅: |d(x, A) - d(y, A)| ≤ d(x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan ketidaksamaan segitiga pada tiap a ∈ A; ambil infimum di sisi kanan; ulangi dengan x dan y ditukar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, jarak titik (0, 0) dan (3, 0) berjarak 3; selisih jarak keduanya ke garis x = 5 adalah |5 - 2| = 3 ≤ 3. Latihan: uji ketimpangan untuk x = (1, 0), y = (2, 1), dan A = {(0, 2)} pada d_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori pemetaan kontinu umum (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung dari Bab 2.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap d(x, A) ≤ d(x, y) + d(y, A) menuntut infimum dicapai oleh suatu titik a_0 ∈ A.</p>
  </details>
  <details>
  <summary><h3>C. Jarak antar dua himpunan d(A, B)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan d(A, B) = inf{d(a, b) : a ∈ A, b ∈ B} dan memeriksa apakah ia membentuk metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa d(A, B) gagal memenuhi aksioma identitas (M2) dan ketidaksamaan segitiga (M4).</p>
  <h4>Poin bahasan</h4>
  <p>Dua himpunan disjoin bisa berjarak 0 (A = {0}, B = (0, 1)); kegagalan (M4) lewat himpunan perantara B yang lebar.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d(A, B) = inf_{a ∈ A, b ∈ B} d(a, b) untuk A, B ≠ ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat contoh tandingan eksplisit: pilih A = {0}, B = [1, 2], C = {3} di R; hitung d(A, B) = 1, d(B, C) = 1, d(A, C) = 3 > 1 + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk A = {0}, B = [1, 2], dan C = {3} di R, diperoleh d(A, C) = 3 > 1 + 1 = d(A, B) + d(B, C), sehingga d(A, B) bukan metrik. Latihan: beri contoh dua himpunan tertutup saling lepas di R^2 dengan d(A, B) = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema jarak positif antara dua himpunan kompak dan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pentingnya uji aksioma Bab 2.E. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap d(A, B) = 0 ⇒ A ∩ B ≠ ∅.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar ringkas jarak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan cara memperbaiki kegagalan d(A, B) menjadi metrik pada himpunan kompak tak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung jarak Hausdorff d_H(A, B) = max(sup_{a∈A} d(a, B), sup_{b∈B} d(b, A)) untuk himpunan hingga kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi asimetris h(A, B) = sup_{a∈A} d(a, B); penyimetrian dengan max(h(A, B), h(B, A)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_H(A, B) = max(sup_{a ∈ A} d(a, B), sup_{b ∈ B} d(b, A)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak tiap titik a ∈ A ke B lalu ambil max; ulangi untuk tiap b ∈ B ke A; ambil maksimum dari kedua nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, untuk A = {0, 1} dan B = {0, 3}: h(A, B) = max(0, 1) = 1; h(B, A) = max(0, 2) = 2 ⇒ d_H(A, B) = 2. Latihan: hitung d_H(A, B) di (R^2, d_2) untuk A = {(0, 0), (1, 0)} dan B = {(0, 2), (2, 0)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kelengkapan ruang Hausdorff bagi himpunan kompak (di luar ruang lingkup Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Solusi konseptual bagi kegagalan Subbab 10.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyimetrikan h(A, B) dengan h(B, A) sehingga melanggar (M3).</p>
  </details>
  <details>
  <summary><h3>E. Hubungan d(x, A) dengan persekitaran dan bola</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan d(x, A) > 0 menjadi keberadaan bola terbuka yang bebas dari A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika d(x, A) = r > 0, maka B(x, r) ∩ A = ∅.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan ε-ketetanggaan dari himpunan A; uji cepat apakah x terpisah dari A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d(x, A) = r > 0 ⇒ B(x, r) ∩ A = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan ∃ a ∈ B(x, r) ∩ A; maka d(x, a) < r = d(x, A) = inf_{y ∈ A} d(x, y) (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, x = 0 dan A = [2, 5] memberi d(0, A) = 2, sehingga B(0, 2) = (-2, 2) saling lepas dari [2, 5]. Latihan: periksa apakah B(x, r) ∩ A = ∅ berlaku untuk himpunan A = (2, 5) dan r = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat komplemen himpunan tertutup secara penuh (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel acuan Bab 11. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap B(x, r) ∩ A = ∅ gagal pada A = (2, 5) padahal bola terbuka tidak memuat titik 2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel contoh ruang metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun tabel acuan terverifikasi bagi metrik baku, bentuk bola, dan ekuivalensi topologis.</p>
  <details>
  <summary><h3>A. Tabel metrik klasik pada R^n dan perbandingannya</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus d_1, d_2, d_∞, dan d̄ beserta ketimpangan utamanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rumus, rentang nilai, bentuk bola di R^2, dan luas bola satuan.</p>
  <h4>Poin bahasan</h4>
  <p>d_1 (belah ketupat, luas 2); d_2 (lingkaran, luas π); d_∞ (persegi, luas 4); d̄ = min(d_2, 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R^2: d_∞ ≤ d_2 ≤ d_1 ≤ 2 d_∞; luas B_1 = 2 < B_2 = π < B_∞ = 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kasus uji (0, 0) dan (3, 4) untuk memverifikasi seluruh baris tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk (0, 0) dan (3, 4), berturut-turut d_1 = 7, d_2 = 5, d_∞ = 4, d̄ = 1. Latihan: tambahkan baris nilai untuk (0, 0) dan (0,6, 0,8).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan metrik hiperbolik atau Riemann.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat bagi Bab 3, 5, 8, dan 18. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar rumus d_1 (jumlah nilai mutlak) dengan d_∞ (maksimum nilai mutlak).</p>
  </details>
  <details>
  <summary><h3>B. Tabel metrik non-geometris (diskret, Hamming, dan fungsi)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rumus, sifat bola satuan, dan status ekuivalensi dari metrik non-standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan d_diskret, d_H, d_∞ di C[0, 1], d_1 di C[0, 1], dan d_∞ di ℓ^∞.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: himpunan X, rumus d, contoh B(x, r), apakah berasal dari norma, catatan khusus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_diskret dan d_H bukan dari norma; d_∞ dan d_1 pada C[0, 1] keduanya berasal dari norma namun tak ekuivalen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah himpunan X mempunyai struktur ruang vektor sebelum menilai status norma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C[0, 1], f(t) = t dan g(t) = t^2 memberi d_∞ = 0,25 dan d_1 = 1/6. Latihan: lengkapi nilai metrik pada f(t) = 1 dan g(t) = t di [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan ruang L^p atau Sobolev.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 11.A. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira d_H pada {0, 1}^n berasal dari norma vektor atas R.</p>
  </details>
  <details>
  <summary><h3>C. Tabel sifat bola terbuka, bola tertutup, dan sfera</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan ketiga himpunan pada R, R^2, Z, dan ruang diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan B(x, 1), B̄(x, 1), S(x, 1), serta diam(B(x, 1)).</p>
  <h4>Poin bahasan</h4>
  <p>Di R^2 (d_2): S = lingkaran, diam = 2; di Z (d_2): B(0, 1) = {0}, S(0, 1) = {-1, 1}, B̄(0, 1) = {-1, 0, 1}; di diskret: diam(B(x, 1)) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan mencolok di r = 1: pada ruang diskret B(x, 1) = {x}, S(x, 1) = X \ {x}, B̄(x, 1) = X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung tiap kondisi < 1, = 1, dan ≤ 1 pada ruang masing-masing.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (Z, d_2), diam(B(0, 1)) = 0 tetapi diam(B̄(0, 1)) = 2. Latihan: isi baris serupa untuk r = 1,5 pada (Z, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutup topologis cl(B) secara rinci (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan langsung bagi Bab 6 dan Bab 14. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B̄(0, 1) di (Z, d_2) hanya berisi {0}.</p>
  </details>
  <details>
  <summary><h3>D. Tabel uji cepat kegagalan aksioma pada kandidat fungsi jarak</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan contoh fungsi populer yang gagal menjadi metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi aksioma pertama yang gagal pada (x - y)^2, |x_1 - y_1|, x - y, dan |x - y|/(1 + x + y).</p>
  <h4>Poin bahasan</h4>
  <p>(x - y)^2 gagal (M4); |x_1 - y_1| di R^2 gagal (M2); x - y gagal (M1)/(M3); max(|x - y| - 1, 0) gagal (M2) dan (M4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu contoh tandingan cukup untuk mendiskualifikasi kandidat dari status metrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji secara berurutan (M2) → (M3) → (M4); catat contoh konkret pelanggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: max(|x - y| - 1, 0) di R bernilai 0 untuk x = 0, y = 0,5 padahal 0 ≠ 0,5 (gagal M2!). Latihan: cari contoh tandingan pelanggaran (M4) pada d(x, y) = |x - y|^{2} di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi perbaikan pseudometrik.</p>
  <h4>Keterkaitan</h4>
  <p>Acuan diagnosis bagi Bab 12 dan Bab 13. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'gagal (M4)' tanpa menyertakan tiga titik x, y, z konkret.</p>
  </details>
  <details>
  <summary><h3>E. Tabel ekuivalensi topologis pasangan metrik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pasangan metrik yang menghasilkan topologi sama versus berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan (d_1, d_2, d_∞ di R^n), (d, min(d, 1)), (d_2, d_diskret di R), dan (d_1, d_∞ di C[0, 1]).</p>
  <h4>Poin bahasan</h4>
  <p>Ekuivalen: (d_1, d_2, d_∞ di R^n), (d, d̄), (d_2, d_diskret di Z); Tidak ekuivalen: (d_2, d_diskret di R), (d_1, d_∞ di C[0, 1]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Z, d_2 dan d_diskret sama-sama menginduksi topologi diskret P(Z)!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah tiap bola di metrik pertama memuat bola di metrik kedua dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R, T_{d_2} ⊊ T_{d_diskret} (tidak ekuivalen karena {0} terbuka di diskret tapi tidak di d_2). Latihan: jelaskan mengapa di Z keduanya justru ekuivalen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekuivalensi seragam atau bi-Lipschitz secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju diagnosis kesalahan Bab 12. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira d_2 dan d_diskret tidak pernah ekuivalen pada himpunan tak hingga mana pun (gagal pada Z!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ruang metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan kekeliruan teknis dan konseptual paling sering saat mempelajari ruang metrik.</p>
  <details>
  <summary><h3>A. Salah menguji aksioma identitas (M2) dan simetri (M3)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kegagalan membuktikan dua arah pada (M2) dan asumsi tersembunyi pada (M3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi bukti (M2) yang pincang serta contoh jarak berarah yang gagal (M3).</p>
  <h4>Poin bahasan</h4>
  <p>Arah d(x, y) = 0 ⇒ x = y sering terlewat pada d_1(f, g) = ∫ |f - g| dt; waktu tempuh satu arah melanggar (M3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d(x, y) = 0 ⇔ x = y wajib dibuktikan ke kanan dan ke kiri.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Audit setiap bukti metrik: tandai dua baris terpisah untuk (⇒) dan (⇐) pada (M2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada fungsi f(t) = t^2 dan g(t) = t^2 + 1_{t=0} (tak kontinu), ∫ |f - g| dt = 0 meski f ≠ g. Latihan: periksa apakah d(x, y) = max(y - x, 0) di R memenuhi (M3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang quasi-metrik berarah.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.A dan Bab 4.B. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim 'jelas nol bila sama' sebagai bukti lengkap aksioma (M2).</p>
  </details>
  <details>
  <summary><h3>B. Menukar arah ketidaksamaan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemakaian (M4) terbalik dalam pembuktian inklusi bola atau batas jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi langkah salah d(x, z) ≥ d(x, y) + d(y, z) dan penggunaan akar √(a + b) ≤ √a + √b.</p>
  <h4>Poin bahasan</h4>
  <p>Fakta sah: √(a + b) ≤ √a + √b untuk a, b ≥ 0 (subaditif); salah bila ditulis untuk a^2 + b^2 tanpa nilai mutlak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d(x, z) ≤ d(x, y) + d(y, z); jangan pernah membalik tanda ≤ menjadi ≥.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda ketimpangan dengan kasus khusus x = z (harus menghasilkan 0 ≤ 2d(x, y)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d*(x, y) = √d(x, y), ketidaksamaan segitiga sah karena √(a + b) ≤ √a + √b untuk a, b ≥ 0. Latihan: buktikan √(a + b) ≤ √a + √b dengan mengkuadratkan kedua ruas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketidaksamaan Minkowski umum untuk p > 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.B dan Bab 2.F. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap fungsi naik f dengan f(0) = 0 otomatis menjaga aksioma (M4) (gagal pada f(t) = t^2!).</p>
  </details>
  <details>
  <summary><h3>C. Mengira penutup bola terbuka selalu sama dengan bola tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membongkar bias geometri Euclid di ruang metrik diskret dan subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh tandingan B(x, 1) = {x} tetapi B̄(x, 1) = X di ruang diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan definisi '< r' versus '≤ r'; sifat bola pada ruang diskret dan (Z, d_2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang diskret beranggota ≥ 2: B(x, 1) = {x} ≠ B̄(x, 1) = X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji selalu klaim 'penutup bola = bola tertutup' di ruang metrik diskret sebelum menerimanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (Z, d_2), bola terbuka B(0, 1) = {0} hanya memiliki satu titik sehingga tidak menyentuh -1 dan 1 di B̄(0, 1) = {-1, 0, 1}. Latihan: cek apakah S(0, 1) bisa dicapai dari B(0, 1) di (Z, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi lengkap penutup topologis (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 6.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus cl(B(x, r)) = B̄(x, r) dari R^n ke sembarang ruang metrik.</p>
  </details>
  <details>
  <summary><h3>D. Menyamakan ε seragam dengan ε bergantung titik</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas kuantifier pada definisi himpunan terbuka dan irisan tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ∀ x ∈ U, ∃ ε_x > 0 (benar) dari ∃ ε > 0, ∀ x ∈ U (salah, terlalu kuat).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk U = (0, 1), ε bergantung pada jarak x ke tepi; untuk irisan tak hingga ⋂ (-1/n, 1/n), tak ada ε_0 > 0 yang muat di semuanya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U terbuka ⇔ ∀ x ∈ U, ∃ ε > 0, B(x, ε) ⊆ U.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis secara eksplisit rumus ε sebagai fungsi dari x (misalnya ε(x) = min(x, 1 - x)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika kita memaksa ε konstan pada U = (0, 1), tak ada satu pun ε > 0 yang bekerja untuk x = ε/2! Latihan: tulis rumus ε(x) untuk membuktikan daerah {(x, y) : x^2 + y^2 < 4} terbuka di (R^2, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekontinuan seragam (Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8.A dan Bab 9.D. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan terbuka tak terbatas seperti (0, ∞) gagal terbuka karena ε tak seragam.</p>
  </details>
  <details>
  <summary><h3>E. Mengira topologi sama berarti semua sifat metrik ikut sama</h3></summary>
  <p><strong>Catatan:</strong> Menjaga batas pembedaan antara sifat topologis dan sifat metrik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa keterbatasan (boundedness) tidak terpelihara meski topologi T_d = T_{d̄} sama.</p>
  <h4>Poin bahasan</h4>
  <p>d(x, y) = |x - y| (R tak terbatas) versus d̄(x, y) = min(|x - y|, 1) (R terbatas), namun T_d = T_{d̄}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat keterbatasan dan diam(X) < ∞ adalah sifat metrik, bukan sifat topologis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah suatu sifat masih sama bila d diganti d̄ = min(d, 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: diam(R) = ∞ di d_2 tetapi diam(R) = 1 di d̄, walaupun keduanya memiliki himpunan terbuka yang identik. Latihan: periksa apakah sifat Hausdorff terpelihara saat d diganti d̄.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelengkapan Cauchy secara detail (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju latihan Bab 13–14. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut 'ruang terbatas' sebagai invarian topologis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan aksioma metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertahap untuk menguji apakah kandidat fungsi jarak merupakan metrik.</p>
  <details>
  <summary><h3>A. Latihan menguji metrik dasar pada R dan R^2</h3></summary>
  <p><strong>Catatan:</strong> Mengasah ketelitian pembuktian (M1)–(M4) pada fungsi aljabar sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah d_a(x, y) = |x^3 - y^3|, d_b(x, y) = |x - y|^{1/2}, dan d_c(x, y) = |x_1 - y_1| + 2|x_2 - y_2| adalah metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat injektif x ↦ x^3 untuk (M2); sifat subaditif √(a + b) ≤ √a + √b untuk (M4); bobot positif pada d_1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga fungsi di atas adalah metrik valid pada domain masing-masing.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi keempat aksioma; gunakan f(x) = x^3 injektif untuk d_a dan pembobotan koordinat untuk d_c.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada d_a(x, y) = |x^3 - y^3|, d_a(x, y) = 0 ⇔ x^3 = y^3 ⇔ x = y (karena fungsi kubik injektif di R). Latihan: buktikan d_b(x, y) = |x - y|^{1/2} memenuhi ketidaksamaan segitiga.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik Riemannian.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.A–2.D. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira d(x, y) = |x^2 - y^2| juga metrik di R (gagal (M2) karena d(1, -1) = 0!).</p>
  </details>
  <details>
  <summary><h3>B. Latihan menolak kandidat fungsi yang gagal menjadi metrik</h3></summary>
  <p><strong>Catatan:</strong> Melatih pencarian contoh tandingan cepat dan rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan aksioma pertama yang gagal pada d_1(x, y) = (x - y)^2, d_2(x, y) = |x^2 - y^2|, dan d_3(x, y) = sin|x - y|.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh tandingan eksplisit (x, y) atau (x, y, z) dengan hitungan kedua ruas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_1 gagal (M4); d_2 gagal (M2); d_3 gagal (M1) (negatif saat |x - y| = 3π/2) dan (M2) (nol saat |x - y| = π).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih nilai sederhana seperti (0, 1, 2), (1, -1), atau (0, π) untuk menguji aksioma secara langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada d_2(x, y) = |x^2 - y^2|, d_2(1, -1) = |1 - 1| = 0 padahal 1 ≠ -1 ⇒ gagal (M2). Latihan: berikan contoh tandingan (x, y, z) yang membuktikan d_1(x, y) = (x - y)^2 gagal (M4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode modifikasi agar fungsi tersebut menjadi metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.E dan Bab 11.D. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak suatu kandidat hanya dengan menyatakan 'tampak tidak linier'.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menguji metrik terbatas d/(1 + d) dan min(d, c)</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat penguasaan transformasi metrik naik dan subaditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika d metrik dan c > 0, maka d_c(x, y) = min(d(x, y), c) dan d*(x, y) = d(x, y)/(1 + d(x, y)) adalah metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Uji sifat monoton f(t) = t/(1 + t) dan f(a + b) ≤ f(a) + f(b) untuk a, b ≥ 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ≥ 0: (a + b)/(1 + a + b) = a/(1 + a + b) + b/(1 + a + b) ≤ a/(1 + a) + b/(1 + b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah pembilang a + b lalu kecilkan penyebut masing-masing suku sehingga nilai pecahan naik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d(x, y) = 2 dan d(y, z) = 3, d*(x, z) ≤ 5/6 = 0,833 ≤ 2/3 + 3/4 = 1,417. Latihan: selesaikan pembuktian pemisahan kasus untuk d_c(x, y) = min(d(x, y), 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema umum fungsi concave pada metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.F. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyederhanakan (a + b)/(1 + a + b) menjadi a/(1 + a) + b/(1 + b) sebagai kesamaan.</p>
  </details>
  <details>
  <summary><h3>D. Latihan metrik pada ruang fungsi dan barisan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penguasaan aksioma pada domain tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung d_∞ dan d_1 pada C[0, 1] untuk pasangan polinomial dan menguji d_w(x, y) = ∑_{n=1}^∞ 2^{-n} |x_n - y_n| pada ℓ^∞.</p>
  <h4>Poin bahasan</h4>
  <p>Konvergensi deret geometri ∑ 2^{-n} = 1; perhitungan integral dan titik kritis fungsi selisih.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f(t) = 1 dan g(t) = t pada [0, 1]: d_∞(f, g) = 1 dan d_1(f, g) = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung titik kritis |f(t) - g(t)| pada [a, b] beserta kedua titik ujung a, b; untuk d_1, pecah integral bila kurva berpotongan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada C[0, 1], f(t) = t dan g(t) = 1 - t berpotongan di t = 1/2, sehingga d_1 = ∫_0^{1/2} (1 - 2t) dt + ∫_{1/2}^1 (2t - 1) dt = 1/4 + 1/4 = 1/2. Latihan: hitung d_∞ dan d_1 untuk f(t) = t^2 dan g(t) = t^3 pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang ℓ^2 atau konvergensi deret L^2.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 4.A–4.D. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memecah integral di titik potong kurva saat menghitung ∫_0^1 |f(t) - g(t)| dt.</p>
  </details>
  <details>
  <summary><h3>E. Latihan metrik diskret dan Hamming</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketangkasan berhitung dan pembuktian di ruang diskret hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung matriks jarak Hamming antar 4 kata biner panjang 4 serta memverifikasi (M4).</p>
  <h4>Poin bahasan</h4>
  <p>Pencacahan beda bit per posisi; pemeriksaan d_H(s, u) ≤ d_H(s, t) + d_H(t, u).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misal s = "0000", t = "0011", u = "1111" ⇒ d_H(s, t) = 2, d_H(t, u) = 2, d_H(s, u) = 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bit demi bit dari kiri ke kanan; catat jumlah indeks berbeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk s = "0000", t = "0011", u = "1111", ketidaksamaan segitiga tercapai sebagai kesamaan 4 = 2 + 2. Latihan: susun tabel jarak Hamming untuk {"000", "101", "110", "011"}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas jarak Levenshtein (panjang string berbeda).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 3.C–3.D. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah 1 pada string sama dengan jarak Hamming antar dua string sembarang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan bola dan persekitaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih menggambar, menentukan inklusi, dan menghitung jari-jari δ pada bola dan persekitaran.</p>
  <details>
  <summary><h3>A. Latihan menggambar bola B_1, B_2, dan B_∞ di R^2</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat intuisi visual perbedaan ketiga bola di sekitar titik pusat bukan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik sudut dan sumbu bagi B_1((1, 2), 2), B_2((1, 2), 2), dan B_∞((1, 2), 2).</p>
  <h4>Poin bahasan</h4>
  <p>Translasi titik asal ke pusat (1, 2); uji keanggotaan titik-titik uji (2, 3), (3, 2), (2,5, 3,5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_∞((1, 2), 2) = (-1, 3) × (0, 4); sudut B_1((1, 2), 2) di (3, 2), (-1, 2), (1, 4), (1, 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan koordinat titik uji ke rumus metrik masing-masing dan bandingkan ketat terhadap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (2, 3) berjarak d_1 = 2 (di batas, tidak masuk B_1), d_2 = √2 < 2 (masuk B_2), d_∞ = 1 < 2 (masuk B_∞). Latihan: uji keanggotaan titik (2,5, 3,5) terhadap ketiga bola tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggambaran bola di R^3 secara perspektif.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 5.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan titik di batas tepat r = 2 ke dalam bola terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Latihan mencari δ untuk bola kecil di dalam bola besar</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan memilih jari-jari pengaman δ dalam pembuktian keterbukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan nilai δ > 0 terbesar agar B(y, δ) ⊆ B(x, r) pada beberapa titik y.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian rumus δ = r - d(x, y) pada d_1, d_2, dan d_∞.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R^2 dengan d_1: x = (0, 0), r = 4, y = (1, 1) ⇒ d_1(x, y) = 2 ⇒ δ = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d(x, y) dulu; kurangkan dari r; periksa dengan mengambil satu titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada B_2((0, 0), 5) dan y = (3, 4)... perhatikan y berjarak tepat 5 sehingga y ∉ B_2((0, 0), 5)! Baru untuk y = (3, 0) diperoleh δ = 5 - 3 = 2. Latihan: tentukan δ bagi y = (1, -2) di dalam B_∞((0, 0), 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi bola bersarang tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 5.E dan Bab 8.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan y ∈ B(x, r) sebelum menghitung r - d(x, y).</p>
  </details>
  <details>
  <summary><h3>C. Latihan bola tertutup, sfera, dan diameter di ruang diskret serta Z</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketelitian dalam menghadapi ruang metrik non-Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung B(x, r), B̄(x, r), S(x, r), dan diam(B) pada (Z, d_2) dan ruang diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan r = 0,5, r = 1, dan r = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di (Z, d_2): B(0, 2) = {-1, 0, 1}, S(0, 2) = {-2, 2}, B̄(0, 2) = {-2, -1, 0, 1, 2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh elemen himpunan secara eksplisit lalu hitung jarak terjauh antar dua elemennya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di (Z, d_2), diam(B(0, 2)) = d(-1, 1) = 2 < 2r = 4, sedangkan diam(B̄(0, 2)) = d(-2, 2) = 4. Latihan: lakukan perhitungan sama untuk r = 1,5 pada (Z, d_2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kompak dari bola tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 6.A–6.E. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis diam(B(0, 2)) = 4 di (Z, d_2) dengan menyalin rumus R.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menguji persekitaran dan memisahkan titik (Hausdorff)</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan definisi N(x) dan pemisahan dua bola saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji apakah himpunan yang diberikan adalah persekitaran dari x, serta memilih r pemisah untuk pasangan titik x ≠ y.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi ε > 0 agar B(x, ε) ⊆ N; pemilihan r = d(x, y)/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x = (1, 1) dan y = (4, 5) di (R^2, d_2): d_2 = 5 ⇒ r = 2,5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan jarak x ke batas luar N untuk ε; untuk Hausdorff, bagi jarak x ke y dengan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, setengah bidang tertutup {(x, y) : x ≥ 0} adalah persekitaran (1, 0) (pilih ε = 1), tetapi bukan persekitaran (0, 0). Latihan: pisahkan x = (1, 1) dan y = (4, 5) memakai bola d_1 yang disjoin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma separasi T_3 atau T_4.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 7.A–7.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih ε negatif atau nol saat mengklaim suatu himpunan adalah persekitaran titik tepi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan inklusi bola silang antara d_1, d_2, dan d_∞ di R^2</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penguasaan pembuktian ekuivalensi topologis melalui saling muat bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan jari-jari δ terbesar agar B_a(0, δ) ⊆ B_b(0, 1) untuk seluruh 6 pasangan berbeda dari {d_1, d_2, d_∞}.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan konstanta 1, 1/√2, 1/2, √2, dan 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_2(0, 1/√2) ⊆ B_∞(0, 1/√2) ⊆ B_1(0, 1); B_∞(0, 1/√2) ⊆ B_2(0, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketimpangan d_∞ ≤ d_2 ≤ d_1 ≤ 2 d_∞ dan d_2 ≤ √2 d_∞ untuk menurunkan δ langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena d_2(0, p) ≤ √2 d_∞(0, p), maka untuk p ∈ B_∞(0, 1/√2) berlaku d_2(0, p) < √2 · (1/√2) = 1 ⇒ B_∞(0, 1/√2) ⊆ B_2(0, 1). Latihan: cari δ terbesar agar B_1(0, δ) ⊆ B_∞(0, 1) dan B_2(0, δ) ⊆ B_1(0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dimensi umum n ≥ 3 secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 7.E dan Bab 8.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jari-jari δ terbesar untuk B_∞ ⊆ B_1 adalah 1 (seharusnya 1/2).</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita jarak pada jaringan kota</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep metrik pada pemodelan tata kota grid, layanan darurat, dan rute jaringan.</p>
  <details>
  <summary><h3>A. Pemilihan rute ambulans pada jaringan jalan grid</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa metrik d_1 lebih realistis daripada d_2 untuk kota berblok persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jarak lurus dan jarak jalan raya antara rumah sakit dan lokasi darurat.</p>
  <h4>Poin bahasan</h4>
  <p>Koordinat blok (x, y); rute memutar sama panjangnya di d_1; ketidakunikan lintasan terpendek di metrik Manhattan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Antara (0, 0) dan (3, 4), panjang d_1 = 7 blok dicapai oleh banyak rute berbeda (C(7, 3) = 35 rute monoton).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih horizontal dan vertikal; jumlahkan keduanya untuk jarak blok tempuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ambulans dari (1, 2) ke (5, 7) menempuh |5 - 1| + |7 - 2| = 9 blok, bukan √(16 + 25) ≈ 6,40. Latihan: hitung banyak rute monoton terpendek antara (0, 0) dan (2, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengaruh kemacetan atau lampu lalu lintas satu arah (yang merusak simetri).</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan Bab 3.B dalam konteks spasial nyata. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan jarak garis lurus untuk menghitung waktu tempuh mobil di jaringan blok.</p>
  </details>
  <details>
  <summary><h3>B. Area jangkauan 5 menit: belah ketupat versus lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan bola terbuka B_1(pos, R) sebagai zona layanan maksimum R blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan luas area cakupan pos pemadam berdasarkan d_1 (2R^2) versus taksiran naif d_2 (πR^2).</p>
  <h4>Poin bahasan</h4>
  <p>Rasio cakupan luas 2R^2 / (πR^2) = 2/π ≈ 63,7%; titik pojok yang tak terjangkau meski tampak dekat secara garis lurus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas B_1(p, R) = 2R^2; luas B_2(p, R) = πR^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan R ke rumus luas kedua bola; hitung selisih persentase titik yang 'salah dikira terjangkau'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk R = 5 blok, model lingkaran memperkirakan luas ≈ 78,5 blok^2, padahal jangkauan nyata grid hanya 2(25) = 50 blok^2! Latihan: uji apakah titik (3, 3) terjangkau dalam R = 5 blok dari (0, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas optimasi lokasi fasilitas multi-pos (operations research).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung geometri bola Bab 5.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan peta lingkaran radius R untuk menentukan cakupan layanan di kota grid.</p>
  </details>
  <details>
  <summary><h3>C. Pergerakan drone pengantar dan metrik Chebyshev d_∞</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kendaraan yang dapat bergerak diagonal dan lurus dengan kecepatan sumbu independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kapan d_∞(x, y) = max(|Δx|, |Δy|) tepat memodelkan waktu tempuh.</p>
  <h4>Poin bahasan</h4>
  <p>Dua motor sumbu-x dan sumbu-y independen (seperti plotter CNC atau mesin cetak 2D); waktu tempuh ditentukan sumbu yang paling jauh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kedua sumbu bergerak bersamaan berkecepatan 1 satuan/detik, waktu dari p ke q tepat d_∞(p, q).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung |x_2 - x_1| dan |y_2 - y_1|; ambil nilai maksimumnya sebagai waktu tempuh minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kepala cetak bergerak dari (1, 1) ke (6, 3) membutuhkan max(5, 2) = 5 detik, bukan 7 detik (d_1) atau √29 ≈ 5,39 detik (d_2). Latihan: hitung waktu tempuh dari (2, 7) ke (5, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akselerasi dan inersia fisik mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas makna fisik metrik d_∞ dari Bab 3.B. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pergerakan diagonal bebas selalu menempuh jarak Euclid.</p>
  </details>
  <details>
  <summary><h3>D. Jarak terpendek pada graf tak berarah berbobot positif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan perluasan alami jarak grid ke jaringan jalan sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa jarak graf terhubung tak berarah berbobot positif memenuhi (M1)–(M4).</p>
  <h4>Poin bahasan</h4>
  <p>d_G(u, v) = bobot minimum semua lintasan dari u ke v; peran syarat tak berarah bagi (M3) dan bobot > 0 bagi (M2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf terhubung G = (V, E) dengan w(e) > 0 mendefinisikan ruang metrik (V, d_G).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk (M4): sambungkan lintasan terpendek u → v dengan v → w untuk mendapat suatu lintasan u → w; jarak minimum u → w pasti ≤ bobot gabungan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalan satu arah (graf berarah) melanggar simetri d(u, v) = d(v, u) sehingga bukan metrik. Latihan: hitung matriks jarak pada graf segitiga berbobot sisi 2, 3, 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Dijkstra atau Floyd–Warshall (cabang Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.D (ketidaksamaan rantai) ke teori graf. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan bobot sisi nol atau negatif lalu menganggap d_G masih memenuhi (M1) dan (M2).</p>
  </details>
  <details>
  <summary><h3>E. Merancang masalah pemodelan jarak untuk kota hibrida</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menentukan fungsi metrik paling tepat untuk situasi campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang satu soal cerita membandingkan dua moda transportasi (mobil grid vs drone d_∞) beserta verifikasi metriknya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan moda; perbandingan d_1 versus d_∞; penentuan kapan dua titik sama-sama terjangkau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Irisan dua zona jangkauan B_1(pos, R) ∩ B_∞(pos, R) = B_1(pos, R) karena B_1 ⊆ B_∞.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis parameter pos dan batas R; bandingkan daerah jangkauan kedua moda memakai inklusi bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila batas sama-sama R = 4 satuan, setiap titik yang terjangkau ambulans grid pasti juga terjangkau plotter/drone sumbu independen. Latihan: rancang soal serupa dengan batas waktu berbeda (R_1 = 6, R_∞ = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan data lalu lintas dunia nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebagai sintesis aplikatif. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan d_1 dan d_∞ tanpa menyamakan satuan waktu atau jarak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir bentuk bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi geometris untuk memperkirakan bentuk, luas, dan perbandingan ukuran bola di berbagai metrik.</p>
  <details>
  <summary><h3>A. Pola bola L_p di R^2 untuk p = 1, 2, 4, hingga ∞</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri perubahan mulus dari belah ketupat (p = 1) menuju lingkaran (p = 2) hingga persegi (p = ∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara visual bagaimana bola |x|^p + |y|^p < 1 'menggembung' ke arah sudut (±1, ±1) saat p membesar.</p>
  <h4>Poin bahasan</h4>
  <p>Empat titik sumbu (±1, 0), (0, ±1) selalu tetap; nilai di diagonal x = y bergerak dari 1/2 (p = 1) ke 1/√2 (p = 2) ke 2^{-1/p} → 1 (p → ∞).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p ≥ 1: d_p((0, 0), (t, t)) = 2^{1/p} |t| = 1 ⇔ |t| = 2^{-1/p}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan (t, t) ke |x|^p + |y|^p = 1; hitung |t| = 2^{-1/p} untuk p = 1, 2, 4, 10, ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di diagonal pertama, batas bola bergerak dari 0,5 (p = 1), 0,707 (p = 2), 0,841 (p = 4), hingga mendekati 1 (p = ∞). Latihan: hitung nilai t untuk p = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat tak cembung bola L_p untuk 0 < p < 1.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas visualisasi Bab 5.B secara kontinu. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola p = 1 dan p = 2 memiliki perpotongan hanya di dua titik.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir efek translasi dan penskalaan pada bola</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perilaku homogenitas pada metrik dari norma versus metrik non-norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan luas bola B(x, kr) terhadap k^2 · luas(B(x, r)) pada d_2 vs d̄ = min(d_2, 1).</p>
  <h4>Poin bahasan</h4>
  <p>Pada metrik dari norma di R^2, luas berskala k^2; pada d̄ = min(d_2, 1), bola berjari-jari r > 1 tiba-tiba melompat menjadi seluruh R^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R^2: luas(B_2(x, kr)) = k^2 π r^2; pada d̄: B̄(x, 1,1) = R^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah d(kx, ky) = |k| d(x, y) berlaku; bila ya, bentuk bola hanya diperbesar atau digeser.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada metrik terbatas d̄ = min(d_2, 1), bola B(0, 0,5) berluas 0,25π, namun B(0, 1,01) meluap menjadi tak hingga. Latihan: cek bentuk bola B_d(0, r) untuk d(x, y) = |x_1 - y_1| + 2|x_2 - y_2|.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran volume bola n-dimensi dengan fungsi Gamma.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.D dan Bab 2.F ke intuisi skala. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bentuk bola selalu serupa (similar) saat r diperbesar pada setiap ruang metrik.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir volume dan sudut bola di dimensi tinggi n</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fenomena tak terduga saat membandingkan B_2(0, 1) terhadap kubus B_∞(0, 1) di R^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rasio panjang diagonal √n membuat kubus B_∞(0, 1) jauh melampaui bola B_2(0, 1) saat n besar.</p>
  <h4>Poin bahasan</h4>
  <p>Titik sudut kubus (1, 1, ..., 1) berjarak Euclid √n dari titik asal; untuk n = 100, jarak sudut = 10 kali jari-jari bola!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R^n: d_2(0, (1, ..., 1)) = √n, sedangkan d_∞(0, (1, ..., 1)) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jarak titik sudut (1, ..., 1) terhadap jari-jari bola satuan 1 pada tiap dimensi n = 2, 4, 9, 100.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^4, titik sudut (1, 1, 1, 1) berjarak d_2 = 2 (dua kali lipat jari-jari bola satuan); di R^100 jaraknya 10. Latihan: hitung perbandingan d_1 / d_∞ untuk titik sudut (1, ..., 1) di R^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus tepat volume bola satuan ω_n.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kewaspadaan terhadap intuisi 2D/3D (persiapan analisis dimensi tinggi). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B_2(0, 1) tetap mengisi sebagian besar volume kubus B_∞(0, 1) di dimensi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir bentuk pita pada bola ruang fungsi C[0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara kualitatif kendala bola B_∞(0, ε) terhadap B_1(0, ε).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan apakah suatu fungsi berlonjakan tajam dapat masuk ke B_1(0, 0,1) sekaligus keluar dari B_∞(0, 0,1).</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi tinggi 10 dan alas 0,01 memiliki luas 0,05 (masuk B_1(0, 0,1)) tetapi tinggi 10 (jauh keluar dari B_∞(0, 0,1)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_∞(0, ε) membatasi tinggi di semua titik; B_1(0, ε) hanya membatasi luas total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung puncak |f(t)| untuk B_∞ dan luas ∫ |f(t)| dt untuk B_1 secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sebuah segitiga tinggi 10 dan alas 0,01 berjarak d_1 = 0,05 < 0,1 namun d_∞ = 10 ≫ 0,1. Latihan: rancang segitiga yang masuk ke B_1(0, 0,01) namun mempunyai puncak d_∞ = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran atau teori probabilitas di ruang fungsi.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan kembali ketidaksetaraan Bab 4.C dan Bab 8.E. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayangkan bola B_1(0, ε) di C[0, 1] sebagai pita tipis di sekitar sumbu-t.</p>
  </details>
  <details>
  <summary><h3>E. Strategi cepat menaksir bentuk bola dari rumus metrik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur 3 langkah mengenali bentuk bola tanpa harus menghitung banyak titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan uji titik potong sumbu, uji simetri kuadran, dan uji titik diagonal.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) uji titik (±a, 0) dan (0, ±b); (2) uji simetri tanda (±x, ±y); (3) uji titik diagonal (t, t).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 3 uji tersebut, kita langsung membedakan belah ketupat, elips/lingkaran, persegi, atau bentuk miring.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan ketiga uji singkat sebelum menggambar kurva batas bola d(0, p) = r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d((0, 0), (x, y)) = |x| + 2|y| = 2, titik sumbu berada di (±2, 0) dan (0, ±1), simetris 4 kuadran, dan berupa garis lurus ⇒ belah ketupat lebar. Latihan: taksir bentuk bola satuan bagi d = max(|x|, 2|y|).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bola pada ruang metrik kurva atau fraktal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju sintesis teoretis Bab 17. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menebak bentuk bola tanpa menguji titik sumbu dan titik diagonal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metrik dan topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesiskan hubungan antara struktur jarak (kuantitatif) dan struktur topologi (kualitatif).</p>
  <details>
  <summary><h3>A. Informasi apa yang hilang saat pindah dari metrik ke topologi?</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas abstraksi yang terjadi ketika kita hanya mempertahankan keluarga himpunan terbuka T_d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat metrik (jarak tepat, diameter, keterbatasan) dari sifat topologis (keterbukaan, Hausdorff, kekontinuan).</p>
  <h4>Poin bahasan</h4>
  <p>Topologi melupakan skala metrik exact; R dengan d_2 dan d̄ = min(d_2, 1) punya topologi sama tetapi diameter berbeda (∞ vs 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat topologis terpelihara di bawah kesamaan T_{d_1} = T_{d_2}; sifat metrik belum tentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji pergantian d → d̄ = min(d, 1) untuk melihat sifat mana yang bertahan dan mana yang hilang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pernyataan 'R terbatas' berubah dari salah (di d_2) menjadi benar (di d̄), sehingga keterbatasan bukan sifat topologis. Latihan: periksa apakah pernyataan 'setiap dua titik berbeda terpisah bola terbuka disjoin' bertahan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelengkapan Cauchy secara teknis (Buku 05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Buku 01 menuju Rumpun 02 (Ruang Topologi Umum). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua ruang metrik bertopologi sama pasti isometrik.</p>
  </details>
  <details>
  <summary><h3>B. Keterkaitan konsep metrik dengan homeomorfisme dan isometri</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sekilas dua gagasan kesamaan struktur yang akan sering dipakai di bab lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan syarat isometri (d_Y(f(x), f(y)) = d_X(x, y)) dari kesamaan topologi (f dan f^{-1} kontinu).</p>
  <h4>Poin bahasan</h4>
  <p>Setiap isometri adalah homeomorfisme, namun konversnya gagal (contoh (0, 1) dan R).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Isometri menjaga jarak persis; homeomorfisme hanya menjaga himpunan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah jarak persis dipertahankan atau hanya kedekatan kualitatifnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = tan(π(x - 1/2)) memetakan (0, 1) ke R secara homeomorfik, tetapi (0, 1) berdiameter 1 sedangkan R berdiameter ∞ sehingga bukan isometri. Latihan: beri contoh isometri sederhana di R^2 selain translasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi ruang hingga homeomorfisme.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pandangan ke depan menuju Rumpun 02–04. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata 'sama secara topologi' dan 'isometrik' sebagai sinonim.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa banyak sifat topologi lahir dari ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Memberi konteks historis lahirnya topologi dari analisis riil dan ruang fungsi (Fréchet 1906, Hausdorff 1914).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana aksioma jarak mengilhami aksioma himpunan terbuka dan aksioma separasi.</p>
  <h4>Poin bahasan</h4>
  <p>Evolusi konsep: kalkulus R^n → ruang metrik abstrak (Fréchet) → aksioma persekitaran (Hausdorff) → topologi terbuka (Kuratowski/Alexandroff).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga aksioma topologi (T1)–(T3) merupakan ekstraksi minimal dari sifat-sifat bola terbuka di ruang metrik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan setiap aksioma (T1), (T2), (T3) kembali ke bukti padanannya pada Bab 9.B–9.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sifat pemisahan Hausdorff (Bab 7.C) langsung diangkat dari r = d(x, y)/2 menjadi aksioma T_2 bagi ruang topologi abstrak. Latihan: sebutkan sifat bola terbuka mana yang melahirkan aksioma (T3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis sejarah biografis panjang para tokoh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7 dan Bab 9 ke perkembangan cabang Topologi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aksioma topologi (T1)–(T3) dirumuskan secara acak tanpa motivasi analitik.</p>
  </details>
  <details>
  <summary><h3>D. Ruang non-metrisabel sederhana sebagai pengingat batas metrik</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa topologi umum jauh lebih luas daripada topologi metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dua topologi non-metrisabel kecil (topologi trivial pada {a, b} dan topologi Sierpiński).</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan sifat Hausdorff langsung mematahkan metrisabilitas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi trivial T = {∅, X} pada |X| ≥ 2 dan topologi Sierpiński T = {∅, {1}, {0, 1}} keduanya gagal T_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kontraposisi dari Subbab 7.C: ¬Hausdorff ⇒ ¬metrisabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada {0, 1} dengan T = {∅, {1}, {0, 1}}, tidak ada himpunan terbuka yang memuat 0 selain {0, 1} yang juga memuat 1; jadi gagal Hausdorff dan pasti tak metrisabel. Latihan: buktikan topologi ko-hingga pada R gagal Hausdorff (sehingga tak metrisabel).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Metrisasi Urysohn atau Nagata–Smirnov (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterbukaan wawasan menuju Rumpun 02. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari metrik aneh untuk membuktikan topologi trivial metrisabel (mustahil!).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan transisi menuju Buku 02 (Himpunan Terbuka dan Tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bekal konseptual pembaca sebelum melangkah ke Buku 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum lima prasyarat wajib yang dibawa dari Buku 01 ke Buku 02.</p>
  <h4>Poin bahasan</h4>
  <p>Prasyarat: (M1)–(M4), contoh klasik &amp; diskret, bola terbuka/tertutup, persekitaran, dan (T1)–(T3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet Rumpun 01: Buku 01 (jarak &amp; bola) → Buku 02 (terbuka/tertutup, interior, penutup, batas, padat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kelima prasyarat dapat dibuktikan ulang tanpa membuka catatan sebelum memulai Buku 02.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Buku 02, komplemen himpunan terbuka akan langsung didefinisikan sebagai himpunan tertutup, dan d(x, A) = 0 akan mengkarakterisasi titik penutup Ā. Latihan: tulis satu kalimat definisi bagi masing-masing dari lima prasyarat di atas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas isi rinci bab-bab Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju kajian kasus penutup Bab 18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke konsep titik batas dan himpunan padat tanpa menguasai definisi bola terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus metrik kota dan bolanya</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perangkat Buku 01 melalui kajian kasus lengkap pada ruang metrik kota (R^2, d_1).</p>
  <details>
  <summary><h3>A. Verifikasi penuh aksioma metrik kota (R^2, d_1)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan pembuktian formal (M1)–(M4) bagi d_1((x_1, y_1), (x_2, y_2)) = |x_1 - x_2| + |y_1 - y_2|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara utuh bahwa (R^2, d_1) adalah ruang metrik tanpa satu pun celah logika.</p>
  <h4>Poin bahasan</h4>
  <p>Tak negatif dari nilai mutlak; identitas dua arah; simetri; ketidaksamaan segitiga per koordinat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>d_1(p, q) = |x_1 - x_2| + |y_1 - y_2| memenuhi (M1)–(M4) dan berasal dari norma ∥(x, y)∥_1 = |x| + |y|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan keempat langkah berurutan dan tutup dengan kesimpulan bahwa (R^2, d_1) ruang metrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jumlah dua bilangan tak negatif bernilai 0 jika dan hanya jika keduanya 0 ⇒ (x_1 = x_2 dan y_1 = y_2) ⇒ p = q. Latihan: tuliskan bukti dua arah lengkap bagi aksioma (M2) pada d_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas varian metrik kota dengan hambatan fisik (misalnya sungai/taman).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 2 dan Bab 3.B dalam satu bukti utuh. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |x_1 - x_2| + |y_1 - y_2| = 0 masih mengizinkan x_1 - x_2 = -(y_1 - y_2) ≠ 0.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi bola terbuka, bola tertutup, dan sfera di (R^2, d_1)</h3></summary>
  <p><strong>Catatan:</strong> Membedah semua besaran geometris bola belah ketupat pusat p = (0, 0) berjari-jari r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung titik sudut, panjang sisi, keliling, luas, dan diameter dari B_1(0, r), B̄_1(0, r), dan S_1(0, r).</p>
  <h4>Poin bahasan</h4>
  <p>Sudut (±r, 0), (0, ±r); panjang sisi (secara Euclid) r√2; panjang sisi (secara d_1!) = 2r; luas 2r^2; diameter d_1 = 2r.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk r = 1: B_1(0, 1) = {(x, y) : |x| + |y| < 1}, luas = 2, keliling d_1 = 4(2) = 8, diam_1 = 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jarak antara dua sudut berdekatan (1, 0) dan (0, 1) baik memakai d_2 (√2) maupun d_1 (2).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: keliling sfera satuan S_1(0, 1) dihitung dalam metrik d_1 sendiri adalah 4 × 2 = 8, dan rasio keliling/diameter = 8/2 = 4 (analog 'π = 4' pada metrik kota!). Latihan: verifikasi rasio keliling/diameter yang sama bagi bola d_∞ satuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat geodesik lengkung pada sfera kota.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5.B, Bab 6.A, dan Bab 6.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan panjang sisi Euclid (r√2) dengan panjang sisi dalam metrik kota sendiri (2r).</p>
  </details>
  <details>
  <summary><h3>C. Uji persekitaran, Hausdorff, dan basis bola di (R^2, d_1)</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan seluruh sifat topologis Bab 7–9 secara konkret pada (R^2, d_1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi pemisahan Hausdorff dua titik dan verifikasi inklusi δ pada B_1.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk p = (0, 0) dan q = (3, 4), d_1 = 7 ⇒ pilih r = 3,5 untuk dua belah ketupat disjoin; untuk y = (1, 1) ∈ B_1(0, 4), δ = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_1(p, 3,5) ∩ B_1(q, 3,5) = ∅ karena d_1(p, q) = 7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai rumus r = d_1(p, q)/2 untuk Hausdorff dan δ = r - d_1(x, y) untuk bola di dalam bola.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap titik z ∈ B_1((1, 1), 2) memenuhi d_1(0, z) ≤ 2 + d_1((1, 1), z) < 4 ⇒ B_1((1, 1), 2) ⊆ B_1(0, 4). Latihan: uji secara numerik apakah (3, 0) berada di dalam B_1((1, 1), 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutup himpunan terbuka di (R^2, d_1) (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5.E, Bab 7.C, dan Bab 9.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar dua bola d_1 yang berjarak r = 3,5 lalu keliru menggambar sudutnya saling tumpang tindih.</p>
  </details>
  <details>
  <summary><h3>D. Ekuivalensi topologis penuh (R^2, d_1) dengan (R^2, d_2) dan (R^2, d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara eksplisit saling muat ketiga bola satuan di sekitar titik asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan T_{d_1} = T_{d_2} = T_{d_∞} memakai rantai ketimpangan eksplisit.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai: d_∞ ≤ d_2 ≤ d_1 ≤ 2 d_∞ ⇒ B_∞(x, r/2) ⊆ B_1(x, r) ⊆ B_2(x, r) ⊆ B_∞(x, r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inklusi bersarang untuk sembarang x ∈ R^2 dan r > 0: B_∞(x, r/2) ⊆ B_1(x, r) ⊆ B_2(x, r) ⊆ B_∞(x, r).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rantai inklusi tiga bola untuk membuktikan setiap himpunan terbuka di satu metrik langsung terbuka di dua metrik lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk r = 1 di titik asal, persegi (-0,5, 0,5)^2 termuat di belah ketupat B_1(0, 1), yang termuat di cakram B_2(0, 1), yang termuat di persegi (-1, 1)^2. Latihan: cek titik sudut (0,5, 0,5) berada pada batas belah ketupat B_1(0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke pembuktian umum ekuivalensi semua norma di R^n.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 3.B, Bab 7.E, dan Bab 8.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §20–21.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor 1/2 pada B_∞(x, r/2) sehingga sudut persegi mencuat keluar dari belah ketupat.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi menyeluruh dan transisi menuju Buku 02</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 01 dengan refleksi menyeluruh atas kekuatan dan batas ruang metrik kota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum capaian kompetensi Buku 01 dan mengarahkan pembaca ke Buku 02 (Himpunan Terbuka dan Tertutup pada Ruang Metrik).</p>
  <h4>Poin bahasan</h4>
  <p>Checklist tuntas: bukti (M1)–(M4), perbandingan bola d_1/d_2/d_∞, anomali diskret, pembuktian (T1)–(T3), ekuivalensi topologis.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target lanjut: Buku 02 akan memakai seluruh hasil (R^2, d_1), (R^2, d_2), dan (X, d_diskret) dari buku ini untuk membangun interior, penutup, dan titik batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji mandiri 10 menit: buktikan kembali T_d memenuhi (T1)–(T3) dan gambarkan B_1, B_2, B_∞ satuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah menuntaskan kajian kasus (R^2, d_1), pembaca siap menguji apakah persegi terbuka B_∞(0, 1) memiliki titik batas berupa empat segmen garis di Buku 02. Latihan: tuliskan satu paragraf perbandingan antara ruang metrik kota (R^2, d_1) dan ruang metrik diskret.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang daftar bab Buku 02.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan seluruh Buku 01 secara utuh. Sumber: Kreyszig, E. (1989), Introductory Functional Analysis with Applications, Bab 1 §1.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melanjutkan ke Buku 02 tanpa mampu membuktikan ketidaksamaan segitiga dan (T1)–(T3) secara mandiri.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Kreyszig, E. (1989). <em>Introductory Functional Analysis with Applications</em> (Wiley Classics Library). New York: John Wiley &amp; Sons.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall.</li>
</ul>
