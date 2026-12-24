<h1>Hukum Trigonometri Sferis dan Penyelesaian Segitiga</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> hukum kosinus sisi, hukum kosinus sudut (dual), hukum sinus sferis, formula empat dan lima bagian, rumus setengah sudut/sisi (L'Huilier dan Cagnoli), Analogi Napier, persamaan Delambre/Gauss, enam kasus oblik (SSS, AAA, SAS, ASA, SSA, AAS), serta stabilitas numerik; aturan Napier siku-siku menjadi milik Buku 21 dan aplikasi navigasi/astronomi menjadi milik Buku 23–24.</p>

<p><strong>Daftar Pustaka Terverifikasi:</strong> (1) Van Brummelen, G. (2013). Heavenly Mathematics: The Forgotten Art of Spherical Trigonometry. Princeton University Press. ISBN 978-0-691-14892-2. (2) Todhunter, I. (2025 [asli 1886]). Spherical Trigonometry: For the Use of Colleges and Schools. Macmillan (cetak ulang BoD 2025, ISBN 978-3-386-79111-3). (3) Green, R. M. (1985). Spherical Astronomy. Cambridge University Press. ISBN 978-0-521-31779-5. (4) Smart, W. M. &amp; Green, R. M. (1977). Textbook on Spherical Astronomy (ed. ke-6). Cambridge University Press. ISBN 978-0-521-29180-4.</p>

<details>
<summary><h2>Bab 1: Hukum Kosinus Sisi (First Law of Cosines)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan hukum kosinus sisi pada segitiga sferis oblik ABC.</p>

  <details>
  <summary><h3>A. Penurunan vektor hukum kosinus sisi</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan cos a = cos b cos c + sin b sin c cos A melalui hasil kali titik dua vektor proyeksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum kosinus sisi cos a = cos b cos c + sin b sin c cos A melalui identitas Lagrange pada vektor satuan A, B, C.</p>

  <h4>Poin bahasan</h4>
  <p>Evaluasi (A × B)·(A × C) dari dua arah—geometris sin b sin c cos A dan aljabar cos a − cos b cos c—menghasilkan rumus inti segitiga oblik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos b cos c + sin b sin c cos A (dan permutasi siklis untuk b, c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung (A × B)·(A × C) = |A × B||A × C| cos A = sin b sin c cos A. 2. Terapkan identitas Binet–Cauchy (A·A)(B·C) − (A·C)(B·A) = cos a − cos b cos c. 3. Samakan kedua ruas untuk memperoleh cos a = cos b cos c + sin b sin c cos A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b = 60°, c = 60°, dan A = 60°: cos a = (0,5)(0,5) + (0,866)(0,866)(0,5) = 0,25 + 0,375 = 0,625 ⇒ a ≈ 51,32°!. Latihan: Tuliskan dua variasi siklis hukum kosinus sisi untuk mencari cos b dan cos c.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1A: penurunan vektor di R³ untuk hukum kosinus sisi; hukum kosinus sudut dual diturunkan di Bab 2A.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuka Buku 22, menuju 1B (Mencari sudut dari tiga sisi (kasus SSS)) (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hasil kali silang dengan tanda terbalik sehingga suku sin b sin c cos A salah bertanda negatif.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sudut dari tiga sisi (kasus SSS)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari besar sudut A secara tunggal dari tiga panjang sisi (a, b, c) menggunakan bentuk invers hukum kosinus sisi.</p>

  <h4>Poin bahasan</h4>
  <p>Isolasi cos A = (cos a − cos b cos c)/(sin b sin c) bersifat 1-ke-1 pada (0°, 180°) sehingga langsung membedakan sudut lancip dan tumpul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = (cos a − cos b cos c) / (sin b sin c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi nilai cos a, cos b, cos c ke pembilang. 2. Bagi dengan penyebut positif sin b sin c. 3. Terapkan arccos untuk memperoleh A ∈ (0°, 180°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga sama sisi a = b = c = 60°: cos A = (0,5 − 0,25) / 0,75 = 1/3 ⇒ A ≈ 70,53° (cocok persis dengan Buku 21!). Latihan: Hitung sudut A untuk segitiga bersisi a = 65°, b = 55°, dan c = 45° menggunakan 4 desimal antara.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1B: rumus sudut SSS tunggal; protokol uji validitas SSS sebelum menghitung dirinci di Bab 7A.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1A ke 1C (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembagian sin a sin b alih-alih sin b sin c di penyebut saat menyelesaikan cos A.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi ketiga dari SAS</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan panjang sisi ketiga a dari dua sisi b, c dan sudut apit A (kasus SAS) dalam satu langkah.</p>

  <h4>Poin bahasan</h4>
  <p>Ruas kanan cos b cos c + sin b sin c cos A selalu berada dalam [−1, 1] untuk segitiga sferis valid dan langsung mengembalikan a tunggal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = arccos(cos b cos c + sin b sin c cos A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung suku pertama cos b cos c. 2. Hitung suku kedua sin b sin c cos A (perhatikan tanda negatif bila A &gt; 90°). 3. Jumlahkan dan terapkan arccos untuk mendapatkan sisi a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 90°, c = 45°, A = 60°: cos a = 0 + (1)(0,7071)(0,5) = 0,3536 ⇒ a ≈ 69,30°. Latihan: Hitung sisi a pada kasus SAS b = 40°, c = 55°, dan sudut apit A = 100°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1C: pencarian sisi a pada SAS; pencarian sudut B dan C dibahas di Bab 9A.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1B ke 1D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif cos A saat sudut apit A tumpul (&gt; 90°).</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke Pythagoras sferis (A = 90°)</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan reduksi hukum kosinus sisi ke Teorema Pythagoras sferis saat sudut apit A = 90°.</p>

  <h4>Poin bahasan</h4>
  <p>Karena cos 90° = 0, suku sin b sin c cos A lenyap sehingga tersisa cos a = cos b cos c.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi A = 90° ke cos a = cos b cos c + sin b sin c cos A. 2. Sederhanakan suku sin b sin c · 0 = 0. 3. Cocokkan dengan rumus Pythagoras sferis Buku 21.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 30°, c = 45°, A = 90°: cos a = cos 30° cos 45° ≈ 0,6124 ⇒ a ≈ 52,24°. Latihan: Tunjukkan reduksi serupa untuk kasus sudut apit A = 0° (cos a = cos(b − c)) dan A = 180° (cos a = cos(b + c)).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1D: jembatan reduksi ke kasus siku-siku Buku 21, bukan pengulangan 10 rumus Napier.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1C ke 1E (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sin 90° = 0 sehingga salah menyederhanakan suku cos b cos c.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi ke hukum kosinus datar saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum kosinus bidang datar a² = b² + c² − 2bc cos A sebagai limit saat jari-jari bola R → ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Ekspansi Taylor cos x ≈ 1 − x²/2 dan sin x ≈ x untuk sisi kecil dalam radian memulihkan tepat tanda minus pada −2bc cos A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti a, b, c dengan s_a/R, s_b/R, s_c/R. 2. Ekspansi cos dan sin sampai orde 1/R². 3. Kalikan kedua ruas dengan −2R² dan ambil limit R → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s_b = 3 km, s_c = 4 km, A = 60°: hukum kosinus datar memberi √13 ≈ 3,60555 km; di Bumi sferis cocok hingga 6 desimal!. Latihan: Bandingkan nilai sisi a sferis vs datar untuk b = 0,1 rad, c = 0,15 rad, dan A = 60°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1E: pembuktian limit lokal; koreksi praktis Legendre sudah dibahas di Buku 20 Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 1 menuju Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan derajat pada deret Taylor cos x ≈ 1 − x²/2 sehingga faktor skala keliru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Hukum Kosinus Sudut (Dual Law of Cosines)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan segitiga kutub pada hukum kosinus sisi untuk memperoleh hukum kosinus sudut yang menyelesaikan AAA dan ASA.</p>

  <details>
  <summary><h3>A. Penurunan via segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Mensubstitusikan a' = π − A, b' = π − B, c' = π − C ke hukum kosinus sisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum kosinus sudut cos A = −cos B cos C + sin B sin C cos a memakai segitiga kutub.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi a' = π − A, b' = π − B, c' = π − C, dan A' = π − a ke hukum kosinus sisi menghasilkan tanda minus khas pada suku −cos B cos C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis hukum kosinus sisi untuk segitiga kutub A'B'C'. 2. Ganti setiap sisi dan sudut dengan suplemen π − x. 3. Sederhanakan cos(π − x) = −cos x dan sin(π − x) = sin x.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (90°, 90°, 90°), cos a = (0 + 0)/(1·1) = 0 ⇒ a = 90° (cocok!). Latihan: Turunkan variasi siklis untuk cos B dan cos C dengan metode substitusi segitiga kutub.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2A: derivasi aljabar hukum kosinus sudut dari dualitas polar Buku 20 Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1 (Hukum Kosinus Sisi (First Law of Cosines)) ke 2B (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kedua ruas dengan −1 setelah mengganti cos(π − A) menjadi −cos A.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sisi dari tiga sudut (kasus AAA)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan panjang sisi a secara tunggal dari tiga sudut (A, B, C) pada kasus AAA.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus cos a = (cos A + cos B cos C)/(sin B sin C) memanfaatkan tanda tambah di pembilang akibat pemindahan −cos B cos C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = (cos A + cos B cos C) / (sin B sin C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung pembilang cos A + cos B cos C. 2. Bagi dengan penyebut sin B sin C. 3. Terapkan arccos untuk memperoleh sisi a ∈ (0°, 180°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) = (4/9)/(8/9) = 0,5 ⇒ a = 60,00°!. Latihan: Hitung sisi a untuk segitiga dengan sudut A = 95°, B = 75°, dan C = 65°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2B: pencarian satu sisi pada AAA; uji validitas penuh AAA dibahas di Bab 8A.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2A ke 2C (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tanda minus di pembilang (cos A − cos B cos C) seperti pada hukum kosinus sisi.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sudut ketiga dari ASA</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan sudut ketiga A pada kasus ASA (diketahui B, C, dan sisi apit a) dalam satu langkah.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas cos A = −cos B cos C + sin B sin C cos a menggantikan rumus 180° − (B + C) yang tidak berlaku di bola.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = arccos(−cos B cos C + sin B sin C cos a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung −cos B cos C. 2. Tambahkan sin B sin C cos a. 3. Terapkan arccos untuk menemukan sudut A tunggal di (0°, 180°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 60°, C = 60°, a = 90°: cos A = −(0,25) + 0 = −0,25 ⇒ A ≈ 104,48° (tumpul!). Latihan: Hitung sudut A untuk kasus ASA B = 70°, C = 80°, dan sisi apit a = 45°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2C: pencarian sudut A pada ASA; pencarian sisi b dan c dilanjutkan di Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2B ke 2D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sudut ketiga secara datar A = 180° − (B + C) sehingga mengabaikan lebihan sferis.</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke rumus datar A = 180° − (B + C) saat a → 0</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan reduksi hukum kosinus sudut menjadi A = 180° − (B + C) saat sisi apit a → 0.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi cos a = 1 mengubah ruas kanan menjadi sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B + C)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B + C)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil limit a → 0 sehingga cos a → 1. 2. Gunakan identitas jumlah sudut kosinus cos(B + C). 3. Ubah −cos(B + C) menjadi cos(180° − (B + C)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 50°, C = 60°, a → 0: cos A → −cos 110° = cos 70° ⇒ A → 70°!. Latihan: Uji seberapa dekat nilai A eksak terhadap 180° − (60° + 70°) = 50° ketika sisi a = 5°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2D: verifikasi limit datar dari hukum kosinus sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2C ke 2E (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira −cos(B + C) sama dengan cos(B + C − 90°) alih-alih cos(180° − (B + C)).</p>

  </details>

  <details>
  <summary><h3>E. Contoh gagal tanda minus di hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan dampak kesalahan tanda minus pada hukum kosinus sudut melalui perbandingan numerik.</p>

  <h4>Poin bahasan</h4>
  <p>Menghilangkan tanda minus di depan cos B cos C langsung menghasilkan nilai cos a yang terlalu kecil atau salah kuadran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda salah menghasilkan suplemen sudut yang keliru (180° − A saat a = 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cos a dengan rumus benar (tanda + di pembilang SSS/AAA). 2. Bandingkan dengan rumus salah (tanda −). 3. Catat besar selisih sudut yang muncul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = B = C = 70,53°, memakai tanda minus salah di pembilang AAA memberi (1/3 − 1/9)/(8/9) = 1/4 ⇒ a = 75,5° (salah besar!). Latihan: Pada A = 70°, B = 75°, C = 80°, hitung selisih nilai sisi a antara rumus benar dan rumus salah tanda.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2E: demonstrasi aljabar tanda minus; studi kasus kesalahan mahasiswa dirangkum di Bab 17A.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 2 menuju Bab 3 (Hukum Sinus Sferis) (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin struktur tanda hukum kosinus sisi secara langsung tanpa membalik tanda pada suku cos B cos C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Hukum Sinus Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan dan menerapkan hukum sinus sferis serta menggarisbawahi risiko ambiguitas kuadran arcsin.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti hukum sinus sferis</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sin a / sin A = sin b / sin B = sin c / sin C memakai garis tinggi atau hasil kali silang triple product.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatakan dan membuktikan hukum sinus sferis sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio ini dapat dibuktikan melalui hukum kosinus sisi untuk menemukan ekspresi simetris sin A / sin a yang tidak bergantung indeks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tuliskan sin² A = 1 − cos² A dari hukum kosinus sisi. 2. Faktorkan pembilang menjadi bentuk simetris dalam (a, b, c). 3. Bagi dengan sin² a untuk memperoleh kesamaan tiga rasio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 60°, A = 70,53°, b = 60°: sin a/sin A = 0,8660/0,9428 ≈ 0,9186 = sin b/sin B. Latihan: Tunjukkan bahwa bila C = 90°, hukum sinus sferis langsung menyederhana menjadi sin a = sin c sin A.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3A: pembuktian kesamaan rasio; peringatan ambiguitas invers sinus dibahas di Bab 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) ke 3B (Van Brummelen, 2013, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rasio sisi terhadap sinus sudut (a / sin A) berlaku konstan pada permukaan bola.</p>

  </details>

  <details>
  <summary><h3>B. Simetri terhadap segitiga kutub (swadual)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan sifat swadual hukum sinus sferis terhadap transformasi segitiga kutub A'B'C'.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi sin(π − A) = sin A dan sin(π − a) = sin a membiarkan hukum sinus tetap tidak berubah sama sekali pada segitiga kutubnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sudut segitiga SSS (a = 50°, b = 60°, c = 70°) memakai hukum kosinus. 2. Bentuk sisi &amp; sudut segitiga kutub (a' = π − A, A' = π − a). 3. Bandingkan rasio sin a'/sin A' terhadap sin a/sin A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga a = 50°, b = 60°, c = 70°, hukum kosinus sisi menghasilkan A ≈ 54,57°, B ≈ 67,10°, dan C ≈ 88,22° (rasio sin a/sin A ≈ 0,94010). Pada segitiga kutubnya, a' = 125,43° dan A' = 130° menghasilkan sin a'/sin A' = sin 125,43°/sin 130° = sin 54,57°/sin 50° ≈ 1,06372 = 1/0,94010 (rasio kebalikan yang simetris). Latihan: Verifikasi kesamaan rasio sin b'/sin B' pada segitiga kutub dari data 3B (b = 60°, B ≈ 67,10°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3B: simetri dual hukum sinus; bukan penurunan rumus setengah sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3A ke 3C (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira nilai rasio k = sin a/sin A tetap sama nilainya pada segitiga kutub padahal berubah menjadi 1/k.</p>

  </details>

  <details>
  <summary><h3>C. Limit datar hukum sinus saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan hukum sinus bidang datar a/sin A = b/sin B = c/sin C saat jari-jari bola R → ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Pada busur kecil s_a/R, pendekatan sin(s_a/R) ≈ s_a/R membuat faktor 1/R saling mencoret di ketiga rasio.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalikan ketiga rasio dengan R saat R → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi a = s_a/R, b = s_b/R, c = s_c/R. 2. Ganti sin(s/R) dengan aproksimasi s/R. 3. Kalikan ketiga rasio dengan R dan ambil limit R → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada s_a = 10 km, s_b = 15 km di Bumi, rasio sin(s_a/R)/sin(s_b/R) = 0,6666667 identik dengan 10/15 hingga 7 digit. Latihan: Bandingkan sin 0,05/0,05 terhadap 1 untuk menilai ketelitian limit datar pada sudut 2,86°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3C: batas konvergensi hukum sinus menuju trigonometri datar.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3B ke 3D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti sin A (sudut segitiga) dengan A juga saat mengambil limit R → ∞.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan dan bahaya ambiguitas hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kelebihan kecepatan hukum sinus sekaligus bahaya ambiguitas kuadran pada invers arcsin.</p>

  <h4>Poin bahasan</h4>
  <p>Karena sin θ = sin(180° − θ), setiap pemakaian arcsin menghasilkan dua kandidat sudut lancip dan tumpul yang wajib diuji.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sin x = k ∈ (0, 1), kedua nilai x_1 = arcsin k dan x_2 = 180° − x_1 mungkin sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai sin B dari rasio hukum sinus. 2. Catat kedua kandidat B_1 = arcsin(x) dan B_2 = 180° − B_1. 3. Uji keduanya memakai urutan sisi-sudut (a &gt; b ⇔ A &gt; B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus a = 40°, b = 55°, dan A = 30° (sin B = sin 55° sin 30° / sin 40° ≈ 0,6372), nilai B = arcsin(0,6372) memberi 39,58° tetapi sudut tumpul B_2 = 140,42° juga memenuhi sin B yang sama. Latihan: Jika sin B = 0,8000 dengan a = 50°, b = 65°, dan A = 45°, tentukan kandidat mana saja yang memenuhi syarat.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3D: sifat dasar ambiguitas sinus; algoritma lengkap kasus SSA ada di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3C ke 3E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerima hasil sudut lancip dari kalkulator tanpa memeriksa apakah cabang suplemen juga sah.</p>

  </details>

  <details>
  <summary><h3>E. Rasio konstanta sferis k = sin a / sin A</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan menafsirkan konstanta rasio sinus sferis k = sin a / sin A pada suatu segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai k bernilai seragam untuk ketiga pasangan sisi-sudut dan selalu positif selama segitiga memenuhi syarat Eulerian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung k_a, k_b, k_c dan pastikan |k_i − k_j| &lt; 10⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung k_a = sin a / sin A. 2. Hitung k_b = sin b / sin B dan k_c = sin c / sin C. 3. Periksa selisih maksimum |k_i − k_j| sebagai indikator akurasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!. Latihan: Hitung konstanta k untuk segitiga siku-siku sferis dengan c = 75°, C = 90°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3E: pemanfaatan k sebagai alat verifikasi residu, bukan mencari jari-jari lingkaran luar datar.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 3 menuju Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai k sferis langsung dengan diameter lingkaran luar 2R_s seperti di bidang datar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Formula Lima Bagian dan Empat Bagian (Kotangen)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas rumus empat bagian berurutan (four-part cotangent formula) dan rumus lima bagian yang sangat efektif untuk menghitung sudut dalam satu langkah dari SAS.</p>

  <details>
  <summary><h3>A. Formula empat bagian (cotangent four-part formula)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan hubungan langsung antara empat unsur berurutan di sekitar segitiga: misalnya (a, B, c, A).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan formula empat bagian (cotangent four-part formula) yang mengaitkan empat unsur berurutan segitiga sferis.</p>

  <h4>Poin bahasan</h4>
  <p>Dari dua sisi dan dua sudut berurutan (a, C, b, A), berlaku cos b cos C = sin b cot a − sin C cot A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos c cos B = sin c cot a − sin B cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan empat elemen berurutan: sisi luar (a), sudut dalam (C), sisi dalam (b), sudut luar (A). 2. Tulis cos(sisi dalam) cos(sudut dalam) pada ruas kiri. 3. Tulis sin(sisi dalam) cot(sisi luar) − sin(sudut dalam) cot(sudut luar) di ruas kanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada b = 60°, c = 60°, A = 60° (berurutan b, A, c, B): cos b cos A = sin b cot c − sin A cot B ⇒ 0,25 = 0,866(0,5774) − 0,866 cot B ⇒ cot B = 0,2887 ⇒ B ≈ 73,90°!. Latihan: Gunakan formula empat bagian untuk mencari cot A jika a = 55°, b = 65°, dan C = 80°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4A: bentuk standar formula empat bagian; penerapan pada azimut dibahas di Bab 14C.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 (Hukum Sinus Sferis) ke 4B (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi sisi dalam dan sisi luar sehingga tanda minus jatuh pada suku yang keliru.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan enam variasi siklis formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan keenam variasi siklis formula empat bagian menggunakan mnemonik sisi luar dan sudut dalam.</p>

  <h4>Poin bahasan</h4>
  <p>Setiap segitiga memiliki 3 sisi × 2 arah pembacaan sehingga menghasilkan tepat 6 rumus kotangen yang setara.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(sisi_tengah) cos(sudut_tengah) = sin(sisi_tengah) cot(sisi_lain) − sin(sudut_tengah) cot(sudut_lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih satu arah putar (searah atau berlawanan jarum jam). 2. Tetapkan 4 unsur berurutan (sisi_luar, sudut_dalam, sisi_dalam, sudut_luar). 3. Uji kesamaan ruas kiri dan kanan pada segitiga terverifikasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga konsisten a = 50°, b = 60°, C = 70° (dihasilkan c ≈ 56,75° dan A ≈ 59,40°), uji formula empat bagian: ruas kiri cos 60° cos 70° = 0,17101; ruas kanan sin 60° cot 50° − sin 70° cot 59,40° = 0,72676 − 0,55575 = 0,17101 (cocok tepat hingga 5 desimal). Latihan: Tuliskan variasi formula empat bagian yang melibatkan empat unsur berurutan (b, A, c, B).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4B: katalog 6 variasi siklis formula empat bagian untuk penyelesaian oblik.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4A ke 4C (Van Brummelen, 2013, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai data sudut sembarang yang tidak konsisten dengan ketiga sisinya saat menguji identitas.</p>

  </details>

  <details>
  <summary><h3>C. Formula lima bagian (five-part formula)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan formula lima bagian untuk mengaitkan cos c = cos a cos b + sin a sin b cos C dalam satu identitas dengan sin c cos B.</p>

  <h4>Poin bahasan</h4>
  <p>Formula lima bagian sin c cos B = cos b sin a − sin b cos a cos C menghubungkan tiga sisi dan dua sudut sekaligus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a cos B = cos b sin c − sin b cos c cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sisi c yang dicari atau diuji beserta dua sisi a, b dan sudut C, B. 2. Hitung cos b sin a − sin b cos a cos C. 3. Bagi dengan sin c untuk memperoleh cos B secara tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: 1·0 = 0·1 − 1·0·0 ⇒ 0 = 0 (cocok!). Latihan: Gunakan formula lima bagian untuk menghitung cos B jika a = 50°, b = 60°, c ≈ 56,75°, dan C = 70°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4C: bentuk sisi formula lima bagian; bentuk dual sudutnya disajikan di Bab 4D.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4B ke 4D (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar sin a dan cos b pada suku pertama ruas kanan formula lima bagian.</p>

  </details>

  <details>
  <summary><h3>D. Dual formula lima bagian via segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan substitusi suplemen π − x pada formula lima bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dual formula lima bagian (mengaitkan 3 sudut dan 2 sisi) melalui substitusi segitiga kutub.</p>

  <h4>Poin bahasan</h4>
  <p>Transformasi suplemen menghasilkan sin C cos b = cos B sin A + sin B cos A cos c dengan tanda tambah pada suku kedua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin A cos b = cos B sin C + sin B cos C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis formula lima bagian sisi pada segitiga kutub A'B'C'. 2. Ganti setiap unsur dengan π − x. 3. Rapikan tanda minus sehingga terbentuk suku tambah sin B cos A cos c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, ini langsung mereduksi menjadi sin A cos b = cos B (salah satu 10 rumus Napier!). Latihan: Tentukan nilai cos b dari dual formula lima bagian untuk A = 59,40°, B = 76,68°, C = 70°, dan c = 56,75°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4D: bentuk dual sudut formula lima bagian.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4C ke 4E (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan tanda minus pada suku kedua alih-alih mengubahnya menjadi tambah setelah dualisasi.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan SAS satu langkah memakai formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan pencarian sudut pada kasus SAS dalam satu langkah memakai formula empat bagian tanpa menghitung sisi ketiga dulu.</p>

  <h4>Poin bahasan</h4>
  <p>Bila hanya sudut A yang dibutuhkan dari (a, b, C), formula empat bagian memangkas satu tahap penuh perhitungan kosinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun empat unsur berurutan (a, C, b, A). 2. Isolasi cot A = (sin b cot a − cos b cos C)/sin C. 3. Ambil acot (atau atan2) untuk memperoleh A tunggal di (0°, 180°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi b = 60°, c = 40°, A = 80°: cot B ≈ (0,6428·0,5774 − 0,7660·0,1736) / 0,9848 ≈ 0,2418 ⇒ B ≈ 76,41°!. Latihan: Hitung langsung sudut A pada kasus SAS a = 45°, b = 70°, dan C = 60° memakai formula empat bagian.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4E: pemanfaatan efisiensi satu langkah formula empat bagian untuk kasus SAS.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 4 menuju Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah cot A bernilai negatif yang menandakan sudut A tumpul (&gt; 90°).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Rumus Setengah Sudut dan Setengah Sisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengembangkan rumus setengah sudut (untuk SSS) dan setengah sisi (untuk AAA) memakai setengah keliling s dan setengah jumlah sudut S.</p>

  <details>
  <summary><h3>A. Definisi setengah keliling s dan rumus sin(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin(A/2) = √(sin(s − b) sin(s − c) / (sin b sin c)) dari 1 − cos A = 2 sin²(A/2).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan setengah keliling s = (a + b + c)/2 dan menerapkan rumus setengah sudut sin(A/2).</p>

  <h4>Poin bahasan</h4>
  <p>Rumus sin(A/2) = √(sin(s − b) sin(s − c)/(sin b sin c)) selalu bernilai positif dan bebas dari pembalikan kuadran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>s = (a + b + c)/2; sin(A/2) = √[ sin(s − b) sin(s − c) / (sin b sin c) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s = (a + b + c)/2 serta selisih s − b dan s − c. 2. Hitung rasio sin(s − b) sin(s − c)/(sin b sin c). 3. Tarik akar kuadrat, ambil arcsin, lalu kalikan 2 untuk memperoleh A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga sama sisi a = b = c = 60°: s = 90°, s − b = 30° ⇒ sin(A/2) = √(0,25 / 0,75) = 1/√3 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!. Latihan: Hitung sudut A memakai sin(A/2) untuk segitiga bersisi a = 50°, b = 70°, c = 80° (s = 100°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5A: rumus sin(A/2) untuk SSS; perbandingan stabilitas terhadap tan(A/2) dibahas di Bab 15B.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) ke 5B (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor (s − a) di pembilang alih-alih (s − b) dan (s − c).</p>

  </details>

  <details>
  <summary><h3>B. Rumus cos(A/2) dan tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan dan menggunakan rumus cos(A/2) dan tan(A/2) untuk menghitung sudut SSS secara presisi.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus tan(A/2) = √(sin(s − b) sin(s − c)/(sin s sin(s − a))) paling stabil secara numerik di seluruh rentang sudut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(A/2) = √[ sin s sin(s − a) / (sin b sin c) ]; tan(A/2) = √[ sin(s − b) sin(s − c) / (sin s sin(s − a)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s, s − a, s − b, s − c. 2. Bagi sin(s − b) sin(s − c) oleh sin s sin(s − a). 3. Tarik akar kuadrat, hitung arctan, dan kalikan 2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan(A/2) = √(0,25 / (1 · 0,5)) = 1/√2 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!. Latihan: Hitung sudut B memakai tan(B/2) pada segitiga bersisi a = 45°, b = 65°, dan c = 80°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5B: pengenalan rumus cos(A/2) dan tan(A/2); implementasi penuh SSS ada di Bab 7C.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5A ke 5C (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira s − a = 0 boleh terjadi pada segitiga sferis valid padahal menyebabkan pembagian dengan nol.</p>

  </details>

  <details>
  <summary><h3>C. Rumus setengah sisi dari setengah jumlah sudut S</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan rumus setengah sisi sin(a/2), cos(a/2), dan tan(a/2) dari setengah jumlah sudut S = (A + B + C)/2.</p>

  <h4>Poin bahasan</h4>
  <p>Pada segitiga valid, S ∈ (90°, 270°) sehingga cos S bernilai negatif dan semua suku di dalam akar bernilai positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = (A + B + C)/2; tan(a/2) = √[ −cos S cos(S − A) / (cos(S − B) cos(S − C)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung S = (A + B + C)/2 serta S − A, S − B, S − C. 2. Substitusi ke tan(a/2) = √(−cos S cos(S − A)/(cos(S − B) cos(S − C))). 3. Ambil arctan lalu kalikan 2 untuk mendapatkan sisi a.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/√2)(1/√2) / (1/2) ] = 1 ⇒ a/2 = 45° ⇒ a = 90°!. Latihan: Hitung sisi a memakai tan(a/2) untuk segitiga AAA dengan A = 85°, B = 75°, C = 60° (S = 110°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5C: rumus setengah sisi untuk kasus AAA.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5B ke 5D (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus di depan cos S sehingga menghasilkan angka negatif di dalam tanda akar.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan dengan jari-jari lingkaran dalam r dan luar R_s</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan jari-jari lingkaran dalam r dan lingkaran luar R_s dengan rumus setengah sudut dan setengah sisi.</p>

  <h4>Poin bahasan</h4>
  <p>Melalui tan r = k / sin s dan tan R_s = K / (−cos S), jari-jari kedua lingkaran dapat dihitung langsung dari data SSS atau AAA.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan r = sin(s − a) tan(A/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s = (a + b + c)/2 serta selisih s − a, s − b, s − c. 2. Evaluasi tan r = √(sin(s − a) sin(s − b) sin(s − c) / sin s). 3. Ambil arctan untuk memperoleh jari-jari sudut r.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan r = √(0,5³ / 1) = √0,125 ≈ 0,3536 ⇒ r ≈ 19,47°!. Latihan: Hitung jari-jari sudut lingkaran dalam r untuk segitiga bersisi a = 40°, b = 50°, c = 60° (s = 75°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5D: hubungan rumus setengah sudut terhadap r dan R_s; geometri dasar kedua lingkaran sudah di Buku 20 Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5C ke 5E (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan jari-jari sudut r dengan panjang jarak fisik R·r tanpa mengalikan jari-jari bola.</p>

  </details>

  <details>
  <summary><h3>E. Rumus L'Huilier untuk lebihan sferis E dari SSS</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebihan sferis E langsung dari tiga sisi SSS menggunakan rumus L'Huilier.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus tan²(E/4) = tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/2) langsung memberi luas tanpa mencari ketiga sudut dahulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/2) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s = (a + b + c)/2 dan keempat setengah selisih s/2, (s−a)/2, (s−b)/2, (s−c)/2. 2. Kalikan keempat nilai tangennya. 3. Tarik akar, hitung arctan, lalu kalikan 4 untuk memperoleh E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (a = b = c = 90°, s = 135°): tan(s/2) = tan 67,5° = √2 + 1, tan((s−a)/2) = tan 22,5° = √2 − 1 ⇒ tan(E/4) = √[(√2+1)(√2−1)³] = √[(√2−1)²] = √2 − 1 = tan 22,5° ⇒ E = 90°!. Latihan: Hitung lebihan sferis E (derajat) memakai L'Huilier untuk a = 40°, b = 50°, c = 60°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5E: rumus L'Huilier untuk SSS; rumus Cagnoli untuk SAS ada di Bab 16D.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5 menuju Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan hasil arctan dengan 4 sehingga melaporkan E/4 sebagai lebihan sferis penuh.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Analogi Napier dan Persamaan Delambre (Gauss)</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pasangan identitas setengah sudut/sisi untuk menyelesaikan SAS dan ASA dengan stabilitas tinggi tanpa ambiguitas.</p>

  <details>
  <summary><h3>A. Empat Analogi Napier</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan keempat persamaan tangen yang menghubungkan (A ± B)/2 dengan (a ± b)/2 dan C/2 atau c/2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghafal dan menerapkan keempat Analogi Napier untuk menghitung jumlah dan selisih dua sudut dari data SAS.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus tan((A±B)/2) memanfaatkan rasio cos/sin dari setengah selisih dan setengah jumlah sisi yang berhadapan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((A+B)/2) = [cos((a−b)/2) / cos((a+b)/2)] cot(C/2); tan((A−B)/2) = [sin((a−b)/2) / sin((a+b)/2)] cot(C/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung (a+b)/2, (a−b)/2, dan C/2. 2. Hitung tan((A+B)/2) = (cos((a−b)/2)/cos((a+b)/2)) cot(C/2). 3. Hitung tan((A−B)/2) = (sin((a−b)/2)/sin((a+b)/2)) cot(C/2), lalu jumlah/kurangkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kasus SAS dengan a = 50°, b = 60°, dan C = 70° (C/2 = 35°, (a+b)/2 = 55°, (b−a)/2 = 5°). Analogi Napier memberi tan((B+A)/2) = (cos 5° / cos 55°) cot 35° ≈ (0,99619 / 0,57358) × 1,42815 ≈ 2,4803 ⇒ (B+A)/2 ≈ 68,04°; dan tan((B−A)/2) = (sin 5° / sin 55°) cot 35° ≈ (0,08716 / 0,81915) × 1,42815 ≈ 0,15195 ⇒ (B−A)/2 ≈ 8,64°. Jadi B ≈ 76,68° dan A ≈ 59,40°. Latihan: Gunakan Analogi Napier untuk mencari A dan B dari SAS a = 70°, b = 50°, C = 60°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6A: pasangan sudut Analogi Napier; pasangan sisi dual dibahas di Bab 6C.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) ke 6B (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar sin dengan cos pada rasio pembilang/penyebut sehingga nilai A − B terbalik tanda.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan SAS dengan Analogi Napier</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan tuntas kasus SAS (a, b, C) memakai Analogi Napier untuk memperoleh sudut A, B, dan sisi c.</p>

  <h4>Poin bahasan</h4>
  <p>Analogi Napier menghasilkan A dan B secara langsung tanpa risiko pembatalan angka di sudut sempit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → hitung c dari analogi sisi atau hukum sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung (A+B)/2 dan (A−B)/2 dari dua Analogi Napier. 2. Tentukan A dan B dengan penjumlahan dan pengurangan. 3. Cari sisi c memakai tan(c/2) atau hukum kosinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 50°, C = 60°: (a+b)/2 = 60°, (a−b)/2 = 10° ⇒ tan((A+B)/2) = (cos 10°/cos 60°) cot 30° ≈ 3,411 ⇒ (A+B)/2 ≈ 73,66°!. Latihan: Selesaikan penuh kasus SAS a = 55°, b = 40°, C = 80° memakai Analogi Napier.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6B: alur lengkap SAS memakai Analogi Napier.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6A ke 6C (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kuadran (A+B)/2 ketika cos((a+b)/2) bernilai negatif (a + b &gt; 180°).</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan ASA dengan Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kasus ASA (A, B, c) memakai dua Analogi Napier dual untuk menemukan sisi a dan b.</p>

  <h4>Poin bahasan</h4>
  <p>Analogi Napier dual memanfaatkan tan((a±b)/2) yang dikalikan tan(c/2) (bukan cot).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung (A+B)/2, (A−B)/2, dan c/2. 2. Hitung tan((a+b)/2) = (cos((A−B)/2)/cos((A+B)/2)) tan(c/2). 3. Hitung tan((a−b)/2) = (sin((A−B)/2)/sin((A+B)/2)) tan(c/2), lalu cari a dan b.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kasus ASA dengan A = 50°, B = 70°, dan c = 60° (c/2 = 30°, (B+A)/2 = 60°, (B−A)/2 = 10°). Analogi Napier dual memberi tan((b+a)/2) = (cos 10° / cos 60°) tan 30° ≈ (0,98481 / 0,5) × 0,57735 ≈ 1,13716 ⇒ (b+a)/2 ≈ 48,67°; dan tan((b−a)/2) = (sin 10° / sin 60°) tan 30° ≈ (0,17365 / 0,86603) × 0,57735 ≈ 0,11576 ⇒ (b−a)/2 ≈ 6,60°. Jadi b ≈ 55,27° dan a ≈ 42,07°. Latihan: Selesaikan sisi a dan b untuk kasus ASA A = 75°, B = 45°, dan c = 50°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6C: alur ASA memakai Analogi Napier dual.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6B ke 6D (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan cot(c/2) alih-alih tan(c/2) karena tertukar dengan rumus pencarian sudut SAS.</p>

  </details>

  <details>
  <summary><h3>D. Empat Persamaan Delambre (Gauss)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal empat Persamaan Delambre (Gauss) yang memuat seluruh enam unsur segitiga sferis dalam satu identitas.</p>

  <h4>Poin bahasan</h4>
  <p>Keempat persamaan ini menghubungkan sin/cos setengah jumlah dan selisih sudut terhadap setengah jumlah dan selisih sisi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung setengah jumlah/selisih semua sisi dan sudut hasil penyelesaian. 2. Substitusi ke salah satu persamaan Delambre, misalnya sin((A+B)/2) sin(c/2) = cos((a−b)/2) cos(C/2). 3. Verifikasi selisih ruas kiri dan kanan mendekati 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: sin 90° / cos 45° = 1/(1/√2) = √2; cos 0° / cos 45° = √2 — cocok tepat!. Latihan: Uji satu Persamaan Delambre pada segitiga sama sisi a = b = c = 60°, A = B = C = 70,53°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6D: fungsi Persamaan Delambre sebagai uji residu simultan keenam unsur.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6C ke 6E (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar posisi cos((a−b)/2) dan sin((a+b)/2) di antara keempat bentuk persamaan.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perbandingan Analogi Napier vs Hukum Kosinus</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan ketelitian Analogi Napier vs Hukum Kosinus pada segitiga berdimensi sempit.</p>

  <h4>Poin bahasan</h4>
  <p>Saat sudut apit C kecil, Analogi Napier menghindari pembatalan angka berarti yang kerap terjadi pada selisih cosinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kosinus mengalami pembatalan digit pada cos a − cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A dan B memakai Analogi Napier. 2. Hitung c lalu A dan B memakai Hukum Kosinus. 3. Bandingkan residu hukum sinus kedua metode.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan pada segitiga sempit a = 12°, b = 10°, C = 15°: dengan Analogi Napier, (a+b)/2 = 11°, (a−b)/2 = 1°, C/2 = 7,5° memberi tan((A+B)/2) = (cos 1°/cos 11°) cot 7,5° ≈ 7,7388 ⇒ (A+B)/2 ≈ 82,64° dan tan((A−B)/2) = (sin 1°/sin 11°) cot 7,5° ≈ 0,6948 ⇒ (A−B)/2 ≈ 34,79°, sehingga A ≈ 117,43° dan B ≈ 47,85° tanpa pembatalan angka seperti pada rumus kosinus. Latihan: Uji perbandingan untuk segitiga sempit a = 15°, b = 14°, C = 10°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6E: studi komparatif akurasi dua metode SAS.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 6 menuju Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kedua metode selalu memiliki ketelitian digit yang sama pada segitiga sangat lancip.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan langkah lengkap untuk menyelesaikan segitiga sferis dari (a, b, c) beserta uji validitas awal.</p>

  <details>
  <summary><h3>A. Uji validitas SSS sebelum menghitung</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 &lt; a, b, c &lt; 180°, a + b &gt; c, dan a + b + c &lt; 360°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi tiga syarat eksistensi kasus SSS sebelum memulai perhitungan sudut.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga sisi valid bila masing-masing ∈ (0°, 180°), memenuhi ketidaksamaan segitiga, dan keliling a + b + c &lt; 360°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu dan cukup eksistensi solusi tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa 0° &lt; a, b, c &lt; 180°. 2. Periksa a + b &gt; c, b + c &gt; a, c + a &gt; b. 3. Periksa a + b + c &lt; 360°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisi (100°, 110°, 160°): keliling = 370° &gt; 360° ⇒ TIDAK ADA SEGITIGA!. Latihan: Tentukan mana yang valid sebagai SSS: (1) 120°, 130°, 140°; (2) 60°, 70°, 140°; (3) 60°, 70°, 80°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7A: uji validitas awal SSS sebelum memakai rumus Bab 7B atau 7C.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) ke 7B (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Meloloskan (120°, 130°, 140°) hanya karena tiap sisi &lt; 180° padahal keliling 390° &gt; 360°.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sudut memakai hukum kosinus</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketiga sudut (A, B, C) pada kasus SSS menggunakan tiga persamaan hukum kosinus sisi.</p>

  <h4>Poin bahasan</h4>
  <p>Metode ini langsung, tunggal, dan tidak memerlukan pencarian setengah keliling s.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga perhitungan independen; nol ambiguitas kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cos A = (cos a − cos b cos c)/(sin b sin c). 2. Lakukan permutasi siklis untuk cos B dan cos C. 3. Terapkan arccos pada ketiga nilai (jepit ke [−1, 1] bila perlu).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: cos A = (0,3420 − 0,5·0,6428)/(0,8660·0,7660) ≈ 0,0311 ⇒ A ≈ 88,22°. Latihan: Hitung ketiga sudut segitiga bersisi a = 60°, b = 70°, dan c = 80°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7B: jalur hukum kosinus untuk SSS; alternatif tan(A/2) di Bab 7C.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7A ke 7C (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pembulatan nilai cos a yang terlalu kasar pada segitiga kecil sehingga sudut bergeser.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung ketiga sudut memakai rumus tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketiga sudut pada kasus SSS memakai rumus setengah sudut tan(A/2) yang stabil secara numerik.</p>

  <h4>Poin bahasan</h4>
  <p>Hanya diperlukan empat nilai tangen/sinus dari s dan s − a, s − b, s − c untuk mendapatkan ketiga sudut sekaligus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung s = (a+b+c)/2 terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s, s − a, s − b, s − c. 2. Hitung faktor konstan k = √(sin(s−a)sin(s−b)sin(s−c)/sin s). 3. Hitung tan(A/2) = k/sin(s−a), tan(B/2) = k/sin(s−b), tan(C/2) = k/sin(s−c).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: s = 90°, s−a = 20°, s−b = 30°, s−c = 40° ⇒ tan(A/2) = √[(0,5·0,6428)/(1·0,3420)] ≈ 0,9694 ⇒ A ≈ 88,22°!. Latihan: Gunakan rumus faktor k untuk mencari A, B, dan C pada SSS a = 45°, b = 55°, c = 65°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7C: algoritma k yang efisien untuk SSS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7B ke 7D (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi k dengan sin(s − b) saat mencari sudut A (seharusnya sin(s − a)).</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan lebihan sferis</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C &gt; 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil penyelesaian SSS menggunakan kesamaan rasio hukum sinus dan lebihan sferis L'Huilier.</p>

  <h4>Poin bahasan</h4>
  <p>Nilai konstanta k = sin a/sin A harus seragam pada ketiga sisi dan E = A + B + C − 180° harus positif sesuai L'Huilier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek juga E lewat rumus L'Huilier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ketiga rasio sin a/sin A, sin b/sin B, sin c/sin C. 2. Hitung E = A + B + C − 180°. 3. Cocokkan E terhadap hasil L'Huilier dari tiga sisi awal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50° diperoleh A ≈ 88,22°, B ≈ 67,10°, dan C ≈ 54,57°. Ketiga rasio sinus konsisten: sin 70°/sin 88,22° ≈ sin 60°/sin 67,10° ≈ sin 50°/sin 54,57° ≈ 0,94010. Lebihan sferisnya adalah E = 88,22° + 67,10° + 54,57° − 180° = 29,89° (cocok dengan hasil L'Huilier ≈ 29,88°). Latihan: Hitung rasio k dan lebihan sferis E pada segitiga bersisi a = 60°, b = 70°, c = 80°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7D: protokol uji residu khusus kasus SSS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7C ke 7E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan selisih rasio sinus &gt; 0,01 yang menandakan salah pembulatan atau salah tanda pada salah satu sudut.</p>

  </details>

  <details>
  <summary><h3>E. Latihan SSS penuh dengan angka nyata</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal SSS penuh dari uji validitas, perhitungan ketiga sudut, hingga luas pada bola R = 10 cm.</p>

  <h4>Poin bahasan</h4>
  <p>Seluruh nilai akhir A, B, C, lebihan E, dan luas L disajikan eksplisit sebagai standar pengerjaan tuntas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung A, B, C, E, dan Luas = 100 E_rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji validitas a = 80°, b = 65°, c = 45° (keliling 190° &lt; 360°). 2. Hitung A, B, C dengan hukum kosinus sisi. 3. Hitung E = A + B + C − 180° dan luas L = R²·E(rad).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 80°, b = 65°, c = 45° (valid: keliling 190° &lt; 360° dan 65°+45° &gt; 80°), hukum kosinus sisi memberi A ≈ 101,26°, B ≈ 64,50°, dan C ≈ 44,76°. Lebihan sferisnya E = 101,26° + 64,50° + 44,76° − 180° = 30,52° ≈ 0,5328 rad, sehingga pada bola R = 10 cm diperoleh luas L = 100 × 0,5328 ≈ 53,28 cm². Latihan: Hitung ulang luas segitiga 7E jika jari-jari bola diubah menjadi R = 20 cm.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7E: latihan penutup penuh Kasus 1 (SSS).</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 7 menuju Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) (Van Brummelen, 2013, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan E dalam derajat (30,52°) langsung dengan R² = 100 tanpa konversi radian.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan langkah lengkap untuk menyelesaikan segitiga sferis dari (A, B, C) menggunakan hukum kosinus sudut atau transformasi kutub.</p>

  <details>
  <summary><h3>A. Uji validitas AAA sebelum menghitung</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 &lt; A, B, C &lt; 180°, 180° &lt; A + B + C &lt; 540°, dan A + B − C &lt; 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi keempat syarat eksistensi kasus AAA sebelum mencari ketiga sisi segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>Ketiga sudut valid bila masing-masing ∈ (0°, 180°), jumlahnya ∈ (180°, 540°), serta memenuhi ketiga syarat A + B &lt; 180° + C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek 0° &lt; A, B, C &lt; 180°. 2. Cek 180° &lt; A + B + C &lt; 540°. 3. Cek A + B &lt; 180° + C untuk ketiga permutasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sudut (80°, 70°, 20°) gagal karena total = 170° &lt; 180° (E negatif!). Latihan: Periksa keabsahan AAA berikut: (1) 150°, 150°, 40°; (2) 95°, 85°, 75°; (3) 50°, 60°, 70°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8A: uji validitas awal kasus AAA.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) ke 8B (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Meloloskan (150°, 150°, 40°) hanya karena jumlah 340° ∈ (180°, 540°), padahal 150+150 &gt; 180+40.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sisi memakai hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung ketiga sisi (a, b, c) pada kasus AAA memakai hukum kosinus sudut.</p>

  <h4>Poin bahasan</h4>
  <p>Hasil a, b, c bersifat tunggal dan tidak bergantung pada jari-jari bola (ukuran dinyatakan dalam sudut pusat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi selalu tunggal dan bebas ambiguitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cos a = (cos A + cos B cos C)/(sin B sin C). 2. Lakukan permutasi siklis untuk cos b dan cos c. 3. Terapkan arccos untuk mendapatkan sisi a, b, c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 100°, B = 90°, C = 80°: cos a = (−0,1736 + 0)/(1·0,9848) = −0,1763 ⇒ a ≈ 100,15°. Latihan: Hitung sisi a, b, dan c untuk segitiga dengan sudut A = 90°, B = 80°, C = 70°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8B: penyelesaian langsung AAA menggunakan hukum kosinus sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8A ke 8C (Van Brummelen, 2013, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung sisi dalam satuan km padahal AAA hanya menghasilkan ukuran sudut (derajat/radian) tanpa data R.</p>

  </details>

  <details>
  <summary><h3>C. Metode alternatif lewat segitiga kutub → SSS</h3></summary>

  <p><strong>Catatan:</strong> Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan kasus AAA dengan mengubahnya menjadi kasus SSS pada segitiga kutub A'B'C'.</p>

  <h4>Poin bahasan</h4>
  <p>Substitusi a' = 180° − A, b' = 180° − B, c' = 180° − C memungkinkan penggunaan algoritma tan(A'/2) Bab 7C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = 180°−A, b' = 180°−B, c' = 180°−C; akhir: a = 180° − A'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk sisi segitiga kutub a' = 180° − A, b' = 180° − B, c' = 180° − C. 2. Selesaikan sudut A', B', C' memakai metode SSS. 3. Konversi balik sisi asal: a = 180° − A', b = 180° − B', c = 180° − C'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (100°, 90°, 80°), sisi kutubnya adalah (80°, 90°, 100°) — sangat mudah dicek!. Latihan: Selesaikan AAA (100°, 90°, 80°) dengan mengonversinya menjadi SSS (80°, 90°, 100°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8C: metode alternatif polar untuk kasus AAA.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8B ke 8D (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil suplemen 180° − A' pada langkah akhir sehingga melaporkan sudut kutub sebagai sisi asal.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan keliling</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 &lt; a + b + c &lt; 360° dan rasio sin a/sin A sama untuk ketiganya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi hasil penyelesaian AAA memakai kesamaan rasio sinus dan batas keliling &lt; 360°.</p>

  <h4>Poin bahasan</h4>
  <p>Selisih ketiga rasio sin a/sin A harus mendekati nol dan urutan besar sisi harus cocok dengan urutan sudut hadapnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek pula pertidaksamaan a + b &gt; c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung keliling a + b + c dan pastikan &lt; 360°. 2. Cek urutan sisi terhadap urutan sudut. 3. Hitung ketiga rasio sin a/sin A dan verifikasi selisihnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2. Latihan: Periksa residu rasio sinus untuk hasil AAA (110°, 85°, 75° → a ≈ 109,39°, b ≈ 90,09°, c ≈ 75,84°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8D: audit residu khusus penyelesaian AAA.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8C ke 8E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek keliling &lt; 360° tanpa memverifikasi kesamaan ketiga rasio hukum sinus.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAA dengan satu sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu soal AAA penuh yang memuat sudut tumpul (A = 110°, B = 85°, C = 75°).</p>

  <h4>Poin bahasan</h4>
  <p>Hasil numerik eksplisit a, b, c memperlihatkan bahwa sudut tumpul 110° selalu berhadapan dengan sisi terpanjang (&gt; 90°).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total = 270° ∈ (180°, 540°); 110 + 85 − 75 = 120° &lt; 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji validitas AAA: jumlah 270° ∈ (180°, 540°), 110+85 &lt; 180+75. 2. Hitung a, b, c memakai hukum kosinus sudut. 3. Hitung lebihan sferis E = 270° − 180° = 90°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 110°, B = 85°, C = 75° (valid, E = 90°), hukum kosinus sudut menghasilkan sisi a ≈ 109,39°, b ≈ 90,09°, dan c ≈ 75,84°. Perhatikan bahwa sisi terpanjang a (tumpul) tepat berhadapan dengan sudut terbesar A = 110°. Latihan: Hitung luas segitiga AAA 8E pada bola berjari-jari R = 6 cm (gunakan E = 90° = π/2 rad).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8E: latihan penutup penuh Kasus 2 (AAA).</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8 menuju Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar tanda pada suku cos B cos C sehingga sisi a keliru bernilai lancip (&lt; 90°).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kasus 3 &amp; 4: Penyelesaian SAS dan ASA</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum prosedur satu-arah bebas ambiguitas untuk kasus SAS (sisi-sudut apit-sisi) dan ASA (sudut-sisi apit-sudut).</p>

  <details>
  <summary><h3>A. Alur SAS: hukum kosinus → formula empat bagian/Napier</h3></summary>

  <p><strong>Catatan:</strong> Dari (b, c, A): hitung a dengan hukum kosinus sisi, lalu hitung B dan C memakai hukum kosinus atau Analogi Napier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan alur standar penyelesaian SAS: mencari sisi ketiga dengan hukum kosinus lalu kedua sudut dengan Napier atau formula empat bagian.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan ini bebas dari ambiguitas kuadran invers sinus di seluruh tahapan perhitungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SAS selalu memiliki tepat satu solusi valid untuk b, c, A ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sisi a dari cos a = cos b cos c + sin b sin c cos A. 2. Gunakan Analogi Napier untuk (B+C)/2 dan (B−C)/2. 3. Tentukan B dan C lalu verifikasi memakai hukum sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 70°, c = 50°, A = 60°: cos a = 0,3420·0,6428 + 0,9397·0,7660·0,5 ≈ 0,5797 ⇒ a ≈ 54,57°. Latihan: Selesaikan penuh kasus SAS b = 55°, c = 65°, dan A = 50°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9A: alur kerja utama kasus SAS.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) ke 9B (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencari sudut B terbesar memakai arcsin dari hukum sinus setelah mendapatkan sisi a.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari jebakan sudut tumpul pada SAS</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah jebakan sudut tumpul pada penyelesaian SAS dengan menjauhi pemakaian arcsin tanpa uji.</p>

  <h4>Poin bahasan</h4>
  <p>Sudut di hadapan sisi terpanjang pada SAS sangat mungkin tumpul sehingga arcsin kalkulator memberi suplemen yang salah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu cari sudut terbesar (di hadapan sisi terbesar) memakai hukum kosinus!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi sisi terpanjang di antara (a, b, c). 2. Gunakan hukum kosinus atau formula empat bagian untuk mencari sudut terbesar. 3. Verifikasi agar urutan sudut cocok dengan urutan sisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh a = 54,57°, b = 70°, c = 50°, maka B adalah sudut terbesar dan wajib dihitung via cos B. Latihan: Pada b = 80°, c = 45°, A = 70° (a ≈ 68,84°), tunjukkan bahwa B ≈ 97,11° (tumpul) terlewat bila memakai arcsin saja.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9B: mitigasi risiko sudut tumpul khusus kasus SAS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9A ke 9C (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil sudut B lancip 82,89° padahal b = 80° adalah sisi terpanjang yang berhadapan dengan sudut tumpul.</p>

  </details>

  <details>
  <summary><h3>C. Alur ASA: hukum kosinus sudut → Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan alur standar penyelesaian ASA: mencari sudut ketiga dengan hukum kosinus sudut lalu dua sisi dengan Analogi Napier dual.</p>

  <h4>Poin bahasan</h4>
  <p>Seluruh nilai akhir A, b, dan c diperoleh secara unik tanpa cabang solusi ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sudut A dari cos A = −cos B cos C + sin B sin C cos a. 2. Hitung (b+c)/2 dan (b−c)/2 memakai Analogi Napier dual. 3. Tentukan b dan c serta uji residu hukum sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 75°, C = 60°, a = 80°: cos A = −0,2588·0,5 + 0,9659·0,8660·0,1736 ≈ 0,0158 ⇒ A ≈ 89,09°. Latihan: Selesaikan penuh kasus ASA B = 60°, C = 75°, dan sisi apit a = 50°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9C: alur kerja utama kasus ASA.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9B ke 9D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 180° − (B + C) untuk menemukan A pada langkah pertama ASA.</p>

  </details>

  <details>
  <summary><h3>D. Dualisasi penuh antara SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan dualisasi penuh untuk mengubah setiap soal ASA menjadi soal SAS pada segitiga kutubnya.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan ASA(B, C, a) ↔ SAS(π − B, π − C, π − a) menyatukan kedua kasus menjadi satu algoritma yang identik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah ASA(B, C, a) ke segitiga kutub SAS(b' = π−B, c' = π−C, A' = π−a). 2. Selesaikan (a', B', C') dengan prosedur SAS. 3. Suplemenkan balik menjadi (A = π−a', b = π−B', c = π−C').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dualisasi ASA ke SAS: ambil ASA (B = 50°, C = 70°, a = 60°). Bentuk segitiga kutub SAS dengan b' = 180° − 50° = 130°, c' = 180° − 70° = 110°, dan A' = 180° − 60° = 120°. Hitung cos a' = cos 130° cos 110° + sin 130° sin 110° cos 120° ≈ 0,21985 − 0,35992 = −0,14008 ⇒ a' ≈ 98,05°, sehingga sudut A = 180° − 98,05° = 81,95°. Latihan: Ubah kasus ASA(B = 70°, C = 80°, a = 50°) menjadi SAS kutubnya dan selesaikan sudut A.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9D: hubungan dualitas antara Bab 9A dan Bab 9C.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9C ke 9E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil suplemen balik setelah selesai menyelesaikan segitiga kutub SAS.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan satu pasangan soal terpadu SAS dan ASA lengkap dengan cek residu rasio sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan langsung mempertegas simetri rumus kosinus sisi (SAS) dan kosinus sudut (ASA).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan soal SAS (b, c, A) hingga memperoleh (a, B, C). 2. Selesaikan soal ASA (B, C, a) hingga memperoleh (A, b, c). 3. Verifikasi kesamaan tiga rasio sinus pada masing-masing soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan terpadu: (i) SAS (a = 50°, b = 60°, C = 70°) memberi cos c = cos 50° cos 60° + sin 50° sin 60° cos 70° ≈ 0,32139 + 0,22690 = 0,54829 ⇒ c ≈ 56,75°; (ii) ASA (A = 50°, B = 70°, c = 60°) dari Analogi Napier memberi b ≈ 55,27°, a ≈ 42,07°, dan cos C = −cos 50° cos 70° + sin 50° sin 70° cos 60° ≈ 0,14008 ⇒ C ≈ 81,95°. Latihan: Bandingkan lebihan sferis E dari contoh SAS (50°, 60°, 70°) dan contoh ASA (50°, 70°, 60°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9E: latihan penutup gabungan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 9 menuju Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar rumus Analogi Napier sudut (cot) dengan rumus sisi (tan) saat berpindah dari SAS ke ASA.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji tuntas kasus ambigu SSA (a, b, A diketahui) yang dapat menghasilkan 0, 1, atau 2 segitiga sferis valid.</p>

  <details>
  <summary><h3>A. Mencari kandidat sudut B dari hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sin B = sin b sin A / sin a dan membagi analisis menjadi sin B &gt; 1, sin B = 1, dan sin B &lt; 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai sin B dan kedua kandidat sudut (B_1 lancip, B_2 tumpul) pada kasus SSA menggunakan hukum sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Bila sin B = (sin b sin A)/sin a ≤ 1, diperoleh B_1 = arcsin(sin B) dan cabang suplemen B_2 = 180° − B_1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1 (tumpul).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung x = (sin b sin A)/sin a. 2. Jika x &gt; 1, hentikan (0 solusi). 3. Jika x ≤ 1, catat B_1 = arcsin(x) dan B_2 = 180° − B_1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 50°, A = 35°: sin B = 0,7660·0,5736 / 0,6428 ≈ 0,6835 ⇒ B_1 ≈ 43,12° dan B_2 ≈ 136,88°. Latihan: Tentukan kedua kandidat B_1 dan B_2 untuk kasus SSA a = 45°, b = 60°, dan A = 40°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10A: tahap pencarian kandidat B; pengujian keabsahan cabang dibahas di Bab 10B.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) ke 10B (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuang cabang tumpul B_2 sebelum memeriksa syarat urutan sisi–sudut.</p>

  </details>

  <details>
  <summary><h3>B. Aturan uji validitas untuk B_1 dan B_2</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji validitas masing-masing kandidat B_1 dan B_2 memakai aturan urutan sisi–sudut sferis (a − b)(A − B_i) &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <p>Cabang B_i sah tepat ketika perbandingan besar antara (A, B_i) searah dengan perbandingan besar antara (a, b).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: (a − b)(A − B_i) &gt; 0 (atau keduanya nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi tanda (a − b). 2. Evaluasi tanda (A − B_1) dan (A − B_2). 3. Terima cabang B_i hanya jika hasil kali (a − b)(A − B_i) &gt; 0 (atau = 0 saat a = b).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh (a = 40°, b = 50°, A = 35°): karena a &lt; b (40° &lt; 50°), wajib A &lt; B! Cek B_1: 35° &lt; 43,12° (SAH!). Cek B_2: 35° &lt; 136,88° (SAH!). Jadi ADA 2 SOLUSI!. Latihan: Uji mana cabang yang valid untuk a = 55°, b = 45°, A = 65° bila B_1 ≈ 51,0° dan B_2 ≈ 129,0°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10B: aturan seleksi cabang valid khusus SSA.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10A ke 10C (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan syarat jumlah sudut datar A + B_i &lt; 180° untuk menyaring kandidat B_i di permukaan bola.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi c dan sudut C untuk masing-masing cabang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pasangan sisi c dan sudut C secara tuntas untuk setiap cabang valid (B_1, B_2) memakai Analogi Napier.</p>

  <h4>Poin bahasan</h4>
  <p>Setelah B_i diterima, Analogi Napier menghasilkan (c_i, C_i) tunggal untuk masing-masing cabang tanpa risiko ambiguitas baru.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan((a−b)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung tan(c_i/2) = [sin((A+B_i)/2)/sin(|A−B_i|/2)] · tan(|a−b|/2). 2. Hitung cot(C_i/2) = [sin((a+b)/2)/sin(|a−b|/2)] · tan(|A−B_i|/2). 3. Kalikan 2 untuk memperoleh c_i dan C_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 50°, b = 60°, A = 55° (sin B ≈ 0,92616), kedua cabang valid karena b &gt; a dan B_i &gt; A. Cabang 1 (B_1 ≈ 67,83°): tan(c_1/2) ≈ 0,68762 ⇒ c_1 ≈ 69,03° dan cot(C_1/2) ≈ 1,05681 ⇒ C_1 ≈ 86,84°. Cabang 2 (B_2 ≈ 112,17°): tan(c_2/2) ≈ 0,18174 ⇒ c_2 ≈ 20,60° dan cot(C_2/2) ≈ 5,12333 ⇒ C_2 ≈ 22,10°. Latihan: Hitung lebihan sferis E_1 dan E_2 dari kedua cabang solusi pada contoh 10C di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10C: penyelesaian lengkap (c_i, C_i) pada kasus SSA dua solusi.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10B ke 10D (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti setelah menemukan B_1 dan B_2 tanpa menghitung c_i dan C_i untuk masing-masing segitiga.</p>

  </details>

  <details>
  <summary><h3>D. Kondisi khusus 1 solusi dan 0 solusi</h3></summary>

  <p><strong>Catatan:</strong> Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi kondisi khusus SSA yang menghasilkan tepat 1 solusi tunggal atau 0 solusi.</p>

  <h4>Poin bahasan</h4>
  <p>Jika hanya satu B_i yang memenuhi (a − b)(A − B_i) &gt; 0, ada 1 solusi; jika sin B &gt; 1 atau tidak ada B_i yang lolos, ada 0 solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya satu dari B_1, B_2 lolos (a − b)(A − B_i) &gt; 0 ⇒ tepat 1 solusi; jika keduanya gagal ⇒ 0 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah sin B &gt; 1 (langsung 0 solusi). 2. Cek kasus tepat sin B = 1 (B = 90°). 3. Uji kedua cabang terhadap (a − b)(A − B_i) &gt; 0 untuk menghitung jumlah solusi sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan a = 60°, b = 50°, dan A = 70° (SSA). Diperoleh sin B = (sin 50° sin 70°) / sin 60° ≈ (0,76604 × 0,93969) / 0,86603 ≈ 0,83120, sehingga B_1 ≈ 56,22° dan B_2 ≈ 123,78°. Karena a &gt; b (60° &gt; 50°), wajib A &gt; B; sebab B_2 = 123,78° &gt; 70°, maka B_2 ditolak dan hanya ada 1 solusi valid (B ≈ 56,22°). Latihan: Tentukan jumlah solusi (0, 1, atau 2) untuk a = 70°, b = 45°, A = 50°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10D: klasifikasi batas jumlah solusi kasus SSA.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10C ke 10E (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima cabang B_2 tumpul ketika a &gt; b tetapi A &lt; B_2 sehingga melanggar urutan sisi–sudut.</p>

  </details>

  <details>
  <summary><h3>E. Gambaran geometris perpotongan busur lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvisualisasikan asal-usul 0, 1, atau 2 solusi SSA dari perpotongan busur lingkaran besar dengan lingkaran kecil berjari-jari a.</p>

  <h4>Poin bahasan</h4>
  <p>Lingkaran kecil berpusat di C dengan jari-jari sudut a dapat tidak menyentuh (0), menyinggung (1), atau memotong di dua titik (2) busur sisi c.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong harus berada pada sisi depan sinar AB (0 &lt; c &lt; 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jarak tegak lurus p dari C ke sisi c: sin p = sin b sin A. 2. Bandingkan sin a terhadap sin p. 3. Simpulkan 0 solusi (sin a &lt; sin p), 1 (menyinggung), atau 2 (memotong bila kedua titik jatuh di sisi yang sama).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 70°, A = 65°, hitung sin B = (sin 70° sin 65°) / sin 40° ≈ 1,3250 &gt; 1. Karena tidak ada sudut real dengan sinus &gt; 1, kasus ini memiliki 0 solusi. Latihan: Untuk b = 60° dan A = 45°, hitung tinggi minimum sin p agar terdapat solusi SSA.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10E: interpretasi geometris kasus ambigu SSA di permukaan bola.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 10 menuju Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan sin a &lt; sin b sebagai syarat 2 solusi tanpa memeriksa jarak tinggi sin p = sin b sin A.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan kasus AAS (A, B, a diketahui) secara langsung melalui dualitas segitiga kutub terhadap kasus SSA.</p>

  <details>
  <summary><h3>A. Reduksi AAS menjadi SSA pada segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa AAS(A, B, a) tepat ekuivalen dengan SSA(a', b', A') pada segitiga kutub.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mereduksi setiap soal AAS (A, B, a) menjadi kasus SSA pada segitiga kutub A'B'C'.</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan a' = π − A, b' = π − B, dan A' = π − a mengubah seluruh aturan ambiguitas AAS menjadi identik dengan Bab 10.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = π − A, b' = π − B, A' = π − a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transformasikan (A, B, a) ke (a' = π−A, b' = π−B, A' = π−a). 2. Selesaikan cabang valid B'_i, c'_i, C'_i memakai metode SSA. 3. Suplemenkan balik menjadi b_i = π−B'_i, c_i = π−C'_i, C_i = π−c'_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 70°, B = 60°, a = 55°, hitung sin b = (sin 55° sin 60°) / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° dan b_2 ≈ 130,98°. Karena B &lt; A, wajib b &lt; a sehingga b_2 ditolak dan tersisa 1 solusi b ≈ 49,02°. Latihan: Tuliskan data SSA segitiga kutub yang setara dengan soal AAS A = 65°, B = 50°, a = 55°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11A: transformasi dual AAS ke SSA polar.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) ke 11B (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira AAS selalu memiliki 1 solusi tunggal seperti pada bidang datar.</p>

  </details>

  <details>
  <summary><h3>B. Mencari kandidat sisi b dari hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) &gt; 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencari kedua kandidat sisi (b_1, b_2) pada kasus AAS langsung memakai hukum sinus dan uji (A − B)(a − b_i) &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <p>Karena sudut A dan B keduanya diketahui, sin b = (sin a sin B)/sin A menghasilkan kandidat lancip b_1 dan tumpul b_2 = 180° − b_1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b_1 = arcsin(k), b_2 = 180° − b_1; sah ⇔ (A − B)(a − b_i) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung x = (sin a sin B)/sin A. 2. Bila x ≤ 1, tentukan b_1 = arcsin(x) dan b_2 = 180° − b_1. 3. Saring memakai syarat (A − B)(a − b_i) &gt; 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 50°, B = 65°, a = 40°: sin b = sin 40° sin 65° / sin 50° ≈ 0,7605 ⇒ b_1 ≈ 49,51°, b_2 ≈ 130,49°. Karena A &lt; B, wajib a &lt; b: keduanya &gt; 40° ⇒ 2 solusi!. Latihan: Cari nilai b_1 dan b_2 lalu uji validitasnya untuk AAS A = 75°, B = 55°, a = 60°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11B: seleksi kandidat sisi b pada kasus AAS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11A ke 11C (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima cabang b_2 tumpul ketika B &lt; A dan b_2 &gt; a.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung sisi c dan sudut C pada tiap cabang valid</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sisi c_i dan sudut C_i pada tiap cabang valid AAS menggunakan Analogi Napier.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan Analogi Napier memastikan seluruh tiga sisi dan tiga sudut kedua cabang konsisten tanpa ambiguitas kuadran.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusi pasangan (a, b_i, A, B) ke tan(c_i/2) dari Analogi Napier. 2. Substitusi ke cot(C_i/2) untuk sudut C_i. 3. Uji kesamaan tiga rasio sinus tiap cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus A = 65°, B = 80°, a = 70°: sin b = (sin 70° sin 80°) / sin 65° ≈ 1,021 &gt; 1 ⇒ tidak ada solusi valid (0 solusi). Latihan: Hitung sisi c dan sudut C untuk cabang valid b_1 ≈ 49,02° dari AAS A = 70°, B = 60°, a = 55°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11C: tahap akhir penyelesaian tiap cabang AAS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11B ke 11D (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 180° − (A + B) untuk mencari sudut C pada segitiga sferis.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan penting dengan AAS bidang datar</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengontraskan sifat kasus AAS pada bola (bisa 0, 1, atau 2 solusi) dengan AAS pada bidang datar (selalu 1 solusi).</p>

  <h4>Poin bahasan</h4>
  <p>Pada bidang datar, dua sudut langsung mengunci sudut ketiga (C = 180°−A−B); pada bola, C tetap bergantung pada panjang sisi sehingga cabang kedua dapat muncul.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Datar: AAS tunggal. Sferis: AAS bisa 0, 1, atau 2 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah kasus (A, B, a) di bola memberi sin b ≤ 1. 2. Uji kedua cabang b_1 dan b_2 terhadap urutan sudut. 3. Bandingkan dengan ketunggalan AAS Euclidean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A = 50°, B = 75°, a = 38°: sin b = (sin 38° sin 75°) / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08°. Kedua kandidat memenuhi b &gt; a sehingga diperoleh 2 solusi valid. Latihan: Berikan satu contoh angka AAS (A, B, a) yang menghasilkan 2 solusi sah di bola padahal hanya 1 solusi di bidang datar.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11D: perbedaan konseptual AAS sferis vs datar.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11C ke 11E (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung sudut C terlebih dahulu pada AAS sferis dengan mengurangkan dari 180°.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAS lengkap</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan paket latihan lengkap AAS mencakup kasus 1 solusi dan kasus 2 solusi beserta uji tandanya.</p>

  <h4>Poin bahasan</h4>
  <p>Dua contoh komplementer memperlihatkan perbedaan langsung saat (A − B)(a − b_2) berubah tanda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi syarat (A − B)(a − b_i) &gt; 0 dan hitung rasio sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk tiap soal, hitung sin b dan kedua kandidat b_1, b_2. 2. Uji (A − B)(a − b_i) &gt; 0 pada kedua cabang. 3. Lanjutkan perhitungan (c_i, C_i) hanya untuk cabang yang sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan AAS: (i) 1 solusi untuk A = 70°, B = 60°, a = 55°: sin b = sin 55° sin 60° / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° valid (b_2 ≈ 130,98° ditolak karena B &lt; A); (ii) 2 solusi untuk A = 50°, B = 75°, a = 38°: sin b = sin 38° sin 75° / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08° keduanya memenuhi (A − B)(a − b_i) &gt; 0. Latihan: Tentukan jumlah solusi dan nilai b untuk AAS A = 45°, B = 80°, a = 35°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11E: latihan penutup Kasus 6 (AAS).</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11 menuju Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji cabang kedua saat B &gt; A dan a &lt; b_2.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Ringkasan Enam Kasus Penyelesaian Oblik</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun satu tabel induk pemetaan seluruh 6 kasus segitiga sferis oblik (SSS, AAA, SAS, ASA, SSA, AAS).</p>

  <details>
  <summary><h3>A. Tabel matriks 6 kasus: jumlah solusi dan rumus utama</h3></summary>

  <p><strong>Catatan:</strong> Merangkum dalam satu tabel: input, jumlah solusi, langkah 1, langkah 2, dan potensi ambiguitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel matriks 6 kasus oblik (SSS, AAA, SAS, ASA, SSA, AAS) beserta jumlah solusi dan rumus utamanya.</p>

  <h4>Poin bahasan</h4>
  <p>Empat kasus pertama selalu tunggal bila valid; hanya dua kasus terakhir (SSA, AAS) yang dapat menghasilkan 0, 1, atau 2 solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>4 kasus selalu tunggal (SSS, AAA, SAS, ASA) dan 2 kasus ambigu (SSA, AAS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan input ke salah satu dari 6 kategori. 2. Baca jumlah solusi yang mungkin. 3. Pilih urutan rumus terbaik bebas ambiguitas dari kolom rumus utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan tiga sisi a = 40°, b = 50°, c = 60°: langsung pilih hukum kosinus sisi untuk memperoleh sudut A (cos A = 0,6830 ⇒ A ≈ 46,92°), lalu B dan C. Latihan: Kelompokkan input (a=60°, B=50°, C=75°) dan (a=40°, b=50°, A=35°) ke dalam kategori tabel 12A.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12A: peta ringkas seluruh 6 kasus Buku 22 Bab 7–11.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) ke 12B (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan pasangan dua sisi dan sudut apit (SAS) ke prosedur ambigu SSA.</p>

  </details>

  <details>
  <summary><h3>B. Diagram alur pemilihan rumus berdasarkan ukuran sudut</h3></summary>

  <p><strong>Catatan:</strong> Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengikuti diagram alur pemilihan rumus berdasarkan ukuran sudut dan sisi (sangat kecil, sedang, atau dekat 90°/180°).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan pemilihan menghindari arccos dekat 0° dan arcsin dekat 90° agar ketelitian angka berarti tetap tinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut normal (10°–170°) → hukum kosinus/sinus. Sudut sangat kecil (&lt; 5°) → setengah sudut / haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada sudut/sisi &lt; 5° atau &gt; 175°. 2. Jika ada, hindari hukum kosinus langsung dan pilih Analogi Napier atau tan(A/2). 3. Jika sedang, gunakan jalur paling singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga navigasi jarak pendek (&lt; 100 km), beralihlah ke rumus setengah sudut atau haversine (Buku 23). Latihan: Rumus mana yang lebih tepat untuk mencari sudut A pada segitiga SSS bersisi (1°, 1,2°, 1,5°)?.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12B: panduan pemilihan strategi sebelum perhitungan numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12A ke 12C (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu memaksa memakai hukum kosinus sisi untuk semua ukuran sudut termasuk skala busur &lt; 1°.</p>

  </details>

  <details>
  <summary><h3>C. Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga</h3></summary>

  <p><strong>Catatan:</strong> Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut &gt; 180°, (3) konsistensi rasio hukum sinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan protokol verifikasi 3 tahap sesudah menyelesaikan setiap segitiga sferis oblik.</p>

  <h4>Poin bahasan</h4>
  <p>Tahap uji mencakup pertidaksamaan sisi/sudut, rentang lebihan sferis E &gt; 0, dan kesamaan ketiga rasio hukum sinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga cek ini menangkap &gt; 95% kesalahan hitung tanda atau kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji a + b &gt; c dan a + b + c &lt; 360°. 2. Uji 180° &lt; A + B + C &lt; 540° dan urutan sisi–sudut. 3. Hitung sin a/sin A, sin b/sin B, sin c/sin C dan pastikan selisih &lt; 10⁻³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi 3 tahap pada SAS (b = 50°, c = 60°, A = 70° → a ≈ 56,75°, B ≈ 59,40°, C ≈ 76,68°): (1) cek pertidaksamaan sisi: 50° + 56,75° &gt; 60° (lulus); (2) cek jumlah sudut: 70° + 59,40° + 76,68° = 206,08° &gt; 180° (lulus); (3) cek rasio sinus: sin a/sin A = sin b/sin B = sin c/sin C ≈ 0,88996 (cocok penuh hingga 5 desimal). Latihan: Jalankan ketiga tahap verifikasi pada segitiga hasil SAS a ≈ 68,84°, b = 80°, c = 45°, A = 70°, B ≈ 97,11°, C ≈ 45,44°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12C: audit kualitas akhir tiap soal oblik.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12B ke 12D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima rasio sinus yang berbeda 0,05 sebagai galat pembulatan padahal itu adalah kesalahan hitung.</p>

  </details>

  <details>
  <summary><h3>D. Menangani kasus degenerat atau siku-siku yang muncul di tengah</h3></summary>

  <p><strong>Catatan:</strong> Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali dan menyederhanakan perhitungan ketika salah satu unsur sudut atau sisi bernilai tepat 90°.</p>

  <h4>Poin bahasan</h4>
  <p>Keberadaan satu unsur 90° langsung mengubah kasus oblik menjadi segitiga siku-siku atau kuadranal Buku 21 yang jauh lebih ringkas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan lebih jernih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai keenam unsur untuk nilai 90°. 2. Jika ada sudut 90°, pakai aturan Napier langsung. 3. Jika ada sisi 90°, konversi ke segitiga kutub siku-siku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal oblik yang ternyata memiliki sudut A = 90° (a = 60°, b = 45°), seluruh hukum kosinus langsung menyederhana ke aturan Napier siku-siku: cos 60° = cos 45° cos c ⇒ cos c = 0,70711 ⇒ c ≈ 45,00° tanpa perlu Analogi Napier. Latihan: Selesaikan cepat segitiga dengan A = 90°, b = 50°, c = 60° memakai rumus Pythagoras sferis.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12D: peralihan cepat dari jalur oblik ke Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12C ke 12E (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap menjalankan seluruh langkah Analogi Napier pada segitiga yang salah satu sudutnya 90°.</p>

  </details>

  <details>
  <summary><h3>E. Latihan klasifikasi cepat 6 konfigurasi</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih klasifikasi cepat jenis kasus dan rumus pembuka untuk enam konfigurasi segitiga acak.</p>

  <h4>Poin bahasan</h4>
  <p>Pengenalan pola cepat meminimalkan salah pilih rumus dan mempersingkat waktu penyelesaian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah sisi dan sudut yang diketahui. 2. Cek apakah unsur tunggal diapit oleh dua unsur pasangan. 3. Tentukan nama kasus dan rumus pertama yang harus dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data (a = 60°, b = 60°, c = 60°), mengenali simetri sama sisi menghemat langkah: langsung cos A = 1/3 ⇒ A = B = C ≈ 70,53° tanpa menghitung tiga rumus terpisah. Latihan: Sebutkan jenis kasus dan rumus pertama untuk: (1) a=50°, b=60°, C=70°; (2) A=60°, B=70°, C=80°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12E: latihan penutup Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 12 menuju Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar kasus ASA dengan AAS karena tidak menggambar sketsa posisi unsur yang diketahui.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan satu contoh SAS geografis sederhana memakai hukum kosinus sebagai jembatan menuju rumus haversine dan perhitungan haluan di Buku 23.</p>

  <details>
  <summary><h3>A. Menerjemahkan dua kota menjadi konfigurasi SAS</h3></summary>

  <p><strong>Catatan:</strong> Memetakan dua kota A(φ_A, λ_A) dan B(φ_B, λ_B) ke sisi b = 90° − φ_A, c = 90° − φ_B, dan sudut apit Δλ = |λ_A − λ_B|.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan koordinat geografis dua kota (φ_1, λ_1) dan (φ_2, λ_2) menjadi kasus SAS pada segitiga kutub P-A-B.</p>

  <h4>Poin bahasan</h4>
  <p>Dua sisi dari kutub adalah kolatitude PA = 90° − φ_1 dan PB = 90° − φ_2 dengan sudut apit Δλ = |λ_2 − λ_1|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kolatitude a = 90° − φ_1 dan b = 90° − φ_2. 2. Hitung beda bujur terpendek Δλ ∈ [0°, 180°]. 3. Masukkan (a, b, Δλ) ke alur SAS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(0°, 0°) dan B(0°, 90°T): cos d = 0 + 1·1·0 = 0 ⇒ d = 90° = 5.400 mil laut ≈ 10.008 km!. Latihan: Tuliskan data SAS segitiga kutub untuk rute Singapura (1,3°U, 103,8°T) ke Sydney (−33,9°S, 151,2°T).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13A: pemodelan SAS rute dua kota; rincian navigasi penuh dibahas di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) ke 13B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan tanda negatif lintang selatan sehingga kolatitude kota selatan salah &lt; 90°.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Buku 23 memerlukan rumus haversine?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa navigasi jarak pendek membutuhkan rumus haversine untuk menggantikan hukum kosinus sisi.</p>

  <h4>Poin bahasan</h4>
  <p>Pada jarak beberapa kilometer, cos d mendekati 0,999999 sehingga hukum kosinus kehilangan hampir semua digit berarti akibat pembatalan angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) dengan hav(θ) = sin²(θ/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δφ dan Δλ dalam radian. 2. Evaluasi hav(d) = hav(Δφ) + cos φ_1 cos φ_2 hav(Δλ). 3. Hitung d = 2 arcsin(√hav(d)) dan kalikan R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak 1 km, cos d ≈ 0,999999988, sedangkan sin²(d/2) tetap tajam dan bebas kehilangan digit!. Latihan: Hitung jarak antara dua titik dekat (φ_1 = 0°, λ_1 = 0°) dan (φ_2 = 0,01°, λ_2 = 0,01°) memakai haversine.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13B: motivasi numerik rumus haversine; optimasi dan implementasi kode ada di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13A ke 13C (Van Brummelen, 2013, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hukum kosinus pada presisi 4 desimal untuk titik yang berjarak &lt; 10 km.</p>

  </details>

  <details>
  <summary><h3>C. Sudut haluan awal sebagai sudut B pada segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut haluan awal α (initial bearing) sebagai sudut pada titik keberangkatan segitiga kutub P-A-B.</p>

  <h4>Poin bahasan</h4>
  <p>Formula empat bagian langsung menghubungkan lintang asal, lintang tujuan, dan beda bujur tanpa menghitung jarak dulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / sin Δλ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung pembilang cos φ_A tan φ_B − sin φ_A cos Δλ. 2. Bagi dengan penyebut sin Δλ. 3. Ambil sudut α memakai atan2 dan sesuaikan kuadran kompas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut haluan awal α dari A(φ_A = 0°) ke B(φ_B = 30°U) dengan Δλ = 45°T: cot α = (cos 0° tan 30° − sin 0° cos 45°) / sin 45° = 0,57735 / 0,70711 ≈ 0,81650 ⇒ α ≈ 50,77° (haluan U 50,77° T). Latihan: Hitung haluan awal α dari (φ_A = 10°U, λ_A = 0°) ke (φ_B = 40°U, λ_B = 30°T).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13C: pengenalan haluan awal; penelusuran titik antara (waypoints) dibahas di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13B ke 13D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda barat/timur Δλ sehingga arah haluan terbalik 180° atau cermin kiri-kanan.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan jarak satu contoh dua kota</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan satu perhitungan jarak lingkaran besar penuh antara dua kota memakai hukum kosinus sisi.</p>

  <h4>Poin bahasan</h4>
  <p>Penyimpanan minimal 5 desimal pada hasil antara menjaga akurasi jarak akhir dalam satuan kilometer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sin φ_1 sin φ_2. 2. Hitung cos φ_1 cos φ_2 cos Δλ. 3. Jumlahkan, ambil arccos (radian), dan kalikan R = 6.371 km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute Jakarta (φ_1 = −6,20°, λ_1 = 106,85°) ke Tokyo (φ_2 = 35,68°, λ_2 = 139,69°, Δλ = 32,84°): sin(−6,20°) sin(35,68°) = (−0,10799)(0,58326) = −0,06299; cos(−6,20°) cos(35,68°) cos(32,84°) = (0,99415)(0,81229)(0,84019) = 0,67848; jumlah cos d = 0,61549 ⇒ d ≈ 52,01° ≈ 0,9078 rad. Jarak lingkaran besar ≈ 6.371 × 0,9078 ≈ 5.783 km. Latihan: Hitung jarak lingkaran besar antara London (51,51°U, 0,13°B) dan New York (40,71°U, 74,01°B).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13D: satu contoh ilustratif Jakarta–Tokyo; studi kasus rute global ada di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13C ke 13E (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan sudut d dalam derajat ke bilangan bulat sebelum mengalikan π/180 dan R = 6.371 km.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 23</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan yang memisahkan hukum oblik murni Buku 22 dari navigasi terapan Buku 23.</p>

  <h4>Poin bahasan</h4>
  <p>Buku 22 fokus pada identitas matematis umum, sedangkan Buku 23 menangani waypoint, titik puncak lintasan (vertex), dan model ellipsoid navigasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 berhenti pada penurunan hukum umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan perhitungan teori (sisi/sudut murni) dari konversi kompas/mil laut. 2. Serahkan kalkulasi rute bertahap ke Buku 23. 3. Gunakan hasil d Buku 22 sebagai kontrol akurasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai pembanding batas cakupan, untuk rute khatulistiwa (0°, 0°) ke (0°, 60°T), Buku 22 cukup menghitung sudut pusat d = 60° = π/3 rad; Buku 23 melanjutkannya dengan jalur kompas, konversi 3.600 mil laut, dan titik antara. Latihan: Sebutkan dua topik navigasi yang sengaja tidak dibahas di Buku 22 dan diserahkan ke Buku 23.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13E: garis pemisah cakupan Buku 22 terhadap Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 13 menuju Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) (Van Brummelen, 2013, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk algoritma pelayaran lengkap dan koreksi datum peta ke dalam naskah teori Buku 22.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan satu contoh transformasi koordinat ekuatorial ke horizon memakai hukum kosinus dan sinus sebagai pengantar singkat ke Buku 24.</p>

  <details>
  <summary><h3>A. Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan sisi kolatitude PZ = 90°−φ, kodeklinasi PS = 90°−δ, jarak zenit ZS = 90°−h, dan sudut jam H.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun segitiga astronomi P–Z–S (Kutub Langit Utara–Zenit–Bintang) sebagai kasus SAS/SSS di bola langit.</p>

  <h4>Poin bahasan</h4>
  <p>Ketiga sisinya adalah kolatitude PZ = 90° − φ, jarak kutub bintang PS = 90° − δ, dan jarak zenit ZS = 90° − h.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin φ sin δ + cos φ cos δ cos H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi lintang pengamat φ dan deklinasi bintang δ. 2. Hitung sisi PZ = 90° − φ dan PS = 90° − δ. 3. Gunakan sudut jam H di kutub P untuk mencari tinggi h dan azimut A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada meridian atas (H = 0°): sin h = sin φ sin δ + cos φ cos δ = cos(φ − δ) ⇒ h = 90° − |φ − δ|!. Latihan: Tuliskan panjang sisi PZ dan PS untuk pengamat di φ = 45°U yang mengamati bintang berdeklinasi δ = +25°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14A: pratinjau struktur segitiga P–Z–S; koordinat ekuatorial/ekliptika lengkap ada di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) ke 14B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tinggi bintang h langsung sebagai sisi ZS alih-alih jarak zenit 90° − h.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tinggi matahari saat tengah hari</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tinggi maksimum matahari atau bintang saat melintasi meridian (tengah hari / kulminasi atas).</p>

  <h4>Poin bahasan</h4>
  <p>Saat sudut jam H = 0°, segitiga P–Z–S menyusut menjadi garis meridian sehingga jarak zenit z = |φ − δ| dan tinggi h = 90° − |φ − δ|.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan selisih mutlak |φ − δ|. 2. Kurangkan dari 90° untuk memperoleh tinggi kulminasi atas h_max. 3. Pastikan hasilnya berada dalam rentang [0°, 90°].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat matahari tepat di atas kepala (zenit), φ = δ sehingga h = 90°!. Latihan: Hitung tinggi maksimum matahari saat kulminasi atas di Jakarta (φ = −6,2°S) ketika solstis δ = −23,44°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14B: kasus degenerat H = 0° pada segitiga P–Z–S.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14A ke 14C (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung |φ + δ| alih-alih |φ − δ| saat menentukan jarak zenit tengah hari.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan formula empat bagian untuk azimut bintang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung sudut azimut bintang A langsung dari lintang φ, deklinasi δ, dan sudut jam H memakai formula empat bagian.</p>

  <h4>Poin bahasan</h4>
  <p>Formula cot A = (cos φ tan δ − sin φ cos H)/sin H menghindari keharusan menghitung tinggi h terlebih dahulu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula empat bagian untuk azimut bintang A (diukur dari utara) pada segitiga PZS dengan lintang φ, deklinasi δ, dan sudut jam H adalah: cot A = (cos φ tan δ − sin φ cos H) / sin H, ekuivalen dengan sin φ cos H = cos φ tan δ − sin H cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung pembilang cos φ tan δ − sin φ cos H. 2. Bagi dengan sin H. 3. Tentukan azimut A sesuai kuadran timur (H &lt; 0) atau barat (H &gt; 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada φ = 30°, δ = 20°, dan H = 45°: cos 30° tan 20° − sin 30° cos 45° = (0,86603)(0,36397) − (0,5)(0,70711) = 0,31521 − 0,35355 = −0,03834. Dibagi sin 45° = 0,70711 memberi cot A ≈ −0,05422 ⇒ A ≈ 93,10° (atau 266,90° sesuai tanda barat/timur sudut jam H). Latihan: Hitung azimut bintang A pada φ = 40°U, δ = 10°U, dan sudut jam H = 60° (barat).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14C: penerapan formula empat bagian pada azimut astronomi.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14B ke 14D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai hukum sinus tanpa menghitung tinggi h terlebih dahulu sehingga tidak dapat menentukan kuadran azimut.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kasus bintang sirkumpolar (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji kondisi bintang sirkumpolar (tidak pernah terbenam) memakai syarat |φ + δ| ≥ 90°.</p>

  <h4>Poin bahasan</h4>
  <p>Pada belahan bumi utara, tinggi minimum di kulminasi bawah adalah h_min = φ + δ − 90°; bila ≥ 0°, bintang selalu di atas ufuk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah φ dan δ bertanda sama. 2. Hitung h_min = |φ| + |δ| − 90°. 3. Simpulkan sirkumpolar jika h_min ≥ 0°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengamat di lintang φ = 40°U dan bintang berdeklinasi δ = 60°U, cek syarat sirkumpolar |φ + δ| = 100° ≥ 90°. Tinggi minimum bintang di kulminasi bawah adalah h_min = φ + δ − 90° = 10° &gt; 0° sehingga bintang tidak pernah terbenam. Latihan: Periksa apakah bintang berdeklinasi δ = 55°U bersifat sirkumpolar bagi pengamat di φ = 30°U.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14D: pengenalan syarat sirkumpolar; katalog bintang dan refraksi dibahas di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14C ke 14E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan syarat sirkumpolar pada bintang yang memiliki tanda deklinasi berlawanan dengan lintang pengamat.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 24</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan yang memisahkan pratinjau P–Z–S Buku 22 dari astronomi sferis penuh Buku 24.</p>

  <h4>Poin bahasan</h4>
  <p>Buku 22 tidak membahas transformasi waktu sideris, presesi, nutasi, maupun refraksi atmosfer yang menjadi inti Buku 24.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 fokus pada rumus trigonometri murninya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan rumus SAS/empat bagian untuk jarak zenit dan azimut geometris ideal. 2. Abaikan koreksi refraksi dan paralaks pada tingkat Buku 22. 3. Rujuk Buku 24 untuk pengamatan teleskopik nyata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk contoh pembanding berbeda dari 14C: pada φ = 50°U, δ = 30°U, H = 90°, Buku 22 menghitung jarak zenit ideal cos z = sin 50° sin 30° ≈ 0,38302 ⇒ z ≈ 67,48° (h ≈ 22,52°); koreksi refraksi atmosfer dikerjakan di Buku 24. Latihan: Sebutkan dua koreksi observasi nyata yang diserahkan penuh ke Buku 24.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14E: garis pemisah cakupan Buku 22 terhadap Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14 menuju Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung koreksi waktu sideris Greenwich di tengah bab hukum trigonometri murni.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Stabilitas Numerik dan Pemilihan Rumus Terbaik</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas jebakan presisi floating-point dan kalkulator pada hukum kosinus, hukum sinus, dan rumus setengah sudut.</p>

  <details>
  <summary><h3>A. Pembatalan angka (catastrophic cancellation) pada hukum kosinus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan mengapa cos a = cos b cos c + sin b sin c cos A kehilangan ketelitian saat a ≈ 0° atau a ≈ 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali fenomena pembatalan angka berarti (catastrophic cancellation) pada hukum kosinus untuk sisi sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Saat dua bilangan sangat dekat 1 dikurangkan (mis. 0,9999998 − 0,9999996), hampir seluruh digit signifikan lenyap seketika.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak digit depan saling menghilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi apakah a, b, c &lt; 1° (atau &lt; 0,02 rad). 2. Periksa berapa banyak digit nol di depan selisih cos a − cos b cos c. 3. Beralih ke haversine atau tan(A/2) bila kehilangan &gt; 3 digit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting agar akurat. Latihan: Tunjukkan berapa digit berarti yang hilang saat menghitung 1 − cos(0,01°) pada aritmetika 7 digit.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15A: diagnosis numerik hukum kosinus di Buku 22; implementasi kode haversine penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) ke 15B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap galat floating-point 10⁻⁷ tidak berpengaruh pada hasil arccos.</p>

  </details>

  <details>
  <summary><h3>B. Keunggulan mutlak rumus tan(A/2) pada SSS</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keunggulan stabilitas rumus setengah sudut tan(A/2) dibandingkan cos A pada kasus SSS.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus tan(A/2) hanya mengolah sinus sudut kecil dan tidak pernah melakukan pengurangan dua angka yang hampir sama dengan 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−a))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung s, s − a, s − b, s − c langsung dari sisi. 2. Evaluasi tan(A/2) = √(sin(s−b)sin(s−c)/(sin s sin(s−a))). 3. Ambil 2 arctan untuk ketelitian penuh hingga batas mesin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada SSS sangat lancip (a = 0,02 rad, b = 0,02 rad, c = 0,03 rad, s = 0,035 rad), hukum kosinus menghasilkan cos A ≈ 0,4375 dengan kehilangan angka berarti, sedangkan rumus setengah sudut tan(A/2) = √(sin(s−b)sin(s−c)/(sin s sin(s−a))) hanya memakai sinus sudut kecil sehingga stabil hingga presisi penuh mesin. Latihan: Hitung sudut A memakai tan(A/2) untuk segitiga sempit a = 0,02 rad, b = 0,02 rad, c = 0,03 rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15B: rekomendasi metode numerik terbaik untuk kasus SSS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15A ke 15C (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Tetap memakai hukum kosinus pada segitiga SSS dengan sisi berukuran beberapa menit busur.</p>

  </details>

  <details>
  <summary><h3>C. Kapan hukum sinus gagal memberi presisi tinggi?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi zona sudut saat hukum sinus kehilangan presisi tinggi ketika mencari sudut dekat 90°.</p>

  <h4>Poin bahasan</h4>
  <p>Di sekitar θ = 90°, turunan d(sin θ)/dθ = cos θ mendekati nol sehingga galat kecil pada argumen membesar drastis pada arcsin.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecil Δy = 0,0001 pada y = 0,9999 menggeser sudut sebesar 0,8°!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah |sin θ| &gt; 0,99. 2. Hindari menentukan sudut θ memakai arcsin pada zona ini. 3. Ganti dengan hukum kosinus atau rumus tangen setengah sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inilah sebabnya pada segitiga hampir siku-siku, rumus kosinus jauh lebih dapat dipercaya daripada hukum sinus. Latihan: Hitung selisih sudut jika argumen arcsin bergeser dari 0,9990 ke 0,9995 (dibanding 0,5000 ke 0,5005).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15C: batas presisi invers sinus pada trigonometri sferis.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15B ke 15D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai arcsin untuk mencari sudut hampir siku-siku 89°–91° ketika rumus cos/tan tersedia.</p>

  </details>

  <details>
  <summary><h3>D. Menangani pembulatan argumen sedikit di luar [−1, 1]</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani argumen arccos atau arcsin yang sedikit melampaui rentang [−1, 1] akibat pembulatan aritmetika titik-ambang.</p>

  <h4>Poin bahasan</h4>
  <p>Penerapan fungsi penjepit clamp(x, −1, 1) mencegah galat runtime domain NaN tanpa mengubah makna geometris sudut 0° atau 180°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_aman = max(−1, min(1, x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung nilai argumen mentah x untuk arccos/arcsin. 2. Periksa bila |x| ≤ 1 + 10⁻⁶, terapkan x_aman = max(−1, min(1, x)). 3. Jika |x| &gt; 1 + 10⁻⁶, tandai sebagai kesalahan data/segitiga tidak sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada komputer IEEE-754, galat pembulatan dapat menghasilkan argumen cos A = 1,0000002 sehingga memicu galat domain NaN pada arccos(1,0000002). Menerapkan penjepit clamp(x, −1, 1) mengubah nilai menjadi tepat 1,0 sehingga mengembalikan A = 0° secara aman. Latihan: Terapkan aturan clamp pada dua keluaran: (1) x = 1,0000002; (2) x = 1,05.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15D: penanganan numerik domain titik-ambang (standar komputasi IEEE-754) pada implementasi rumus Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15C ke 15E (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjepit nilai x = 1,05 menjadi 1,0 sehingga menyembunyikan segitiga yang sebenarnya mustahil.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan akurasi dua metode</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan akurasi residu dua metode berbeda pada satu segitiga sferis acuan yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Uji silang memperlihatkan langsung selisih digit akhir antara jalur kosinus langsung dan jalur setengah sudut/Napier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan hasil 6 digit dengan 4 digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan segitiga memakai metode A (hukum kosinus). 2. Selesaikan kembali memakai metode B (tan(A/2) atau Napier). 3. Bandingkan residu hukum sinus dan lebihan sferis kedua hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga datar hampir tepat, hasil keduanya mendekati nilai kosinus datar 44,42°. Latihan: Bandingkan nilai sudut A dari cos A vs tan(A/2) untuk SSS a = 2°, b = 3°, c = 4°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15E: latihan penutup Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15 menuju Bab 16 (Identitas Tambahan dan Dualitas Kompleks) (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan metode tercepat selalu paling akurat tanpa menguji residu angkanya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Identitas Tambahan dan Dualitas Kompleks</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan beberapa identitas turunan indah seperti rumus sinus-kosinus gabungan dan teorema titik tengah/berat sferis (ringkas).</p>

  <details>
  <summary><h3>A. Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin²(a/2) = sin²((b−c)/2) + sin b sin c sin²(A/2) langsung dari hukum kosinus sisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan identitas sin²(a/2) = (1 − cos a)/2 dalam konteks hukum kosinus sisi sebagai fondasi rumus haversine.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan hav(x) = sin²(x/2) mengubah selisih 1 − cos a menjadi suku positif murni yang aman dari pembatalan angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis 1 − cos a = 1 − cos b cos c − sin b sin c cos A. 2. Substitusi cos b cos c = cos(b−c) − sin b sin c. 3. Bagi 2 untuk memperoleh hav(a) = hav(b−c) + sin b sin c hav(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sisi kecil a = 0,1 rad, b = 0,15 rad, C = 60°, rumus sferis eksak memberi c ≈ 0,13229 rad, selisih tipis dari hukum kosinus datar √(0,01 + 0,0225 − 0,015) = 0,13229 rad hingga 5 desimal. Latihan: Buktikan bahwa hav(60°) = 0,25 dan hav(90°) = 0,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16A: derivasi aljabar rumus haversine dari hukum kosinus Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) ke 16B (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi dua ketika mengubah 1 − cos a menjadi sin²(a/2).</p>

  </details>

  <details>
  <summary><h3>B. Teorema Menelaus sferis (pengantar singkat)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal Teorema Menelaus sferis sebagai syarat kolinearitas tiga titik potong busur transversal pada segitiga sferis.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga titik D, E, F pada sisi/perpanjangan sisi ABC terletak di satu lingkaran besar tepat jika hasil kali tiga rasio sinus segmen sama dengan 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan ketiga pasangan segmen berarah (AD, DB), (BE, EC), (CF, FA). 2. Kalikan rasio (sin AD/sin DB)(sin BE/sin EC)(sin CF/sin FA). 3. Periksa apakah hasil kalinya tepat sama dengan 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Menelaus sferis: ambil segitiga sferis dengan titik potong transversal membagi sisi menjadi pasangan (AD = 30°, DB = 30°), (BE = 40°, EC = 20°), dan perbandingan luar sin CF / sin FA ditentukan tepat oleh (sin 30°/sin 30°) × (sin 40°/sin 20°) × (sin CF/sin FA) = 1 ⇒ sin CF / sin FA = sin 20° / sin 40° ≈ 0,5321. Latihan: Jika AD = 25°, DB = 35°, BE = 45°, EC = 45°, tentukan nilai rasio sin CF / sin FA agar D, E, F se-lingkaran besar.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16B: pengantar ringkas Teorema Menelaus sferis.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16A ke 16C (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai perbandingan panjang sisi langsung AD/DB alih-alih rasio sinus sin AD/sin DB.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Ceva sferis (konkurensi garis besar)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenal Teorema Ceva sferis sebagai syarat kekonkurenan tiga busur lingkaran besar dari titik sudut segitiga.</p>

  <h4>Poin bahasan</h4>
  <p>Bentuk sudutnya menyatakan hasil kali rasio sinus pasangan sudut puncak (sin α_1/sin α_2)(sin β_1/sin β_2)(sin γ_1/sin γ_2) = 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · sin(∠ACF)/sin(∠FCB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur pembagian sudut puncak di A, B, dan C oleh tiga garis besar. 2. Susun ketiga rasio sinus secara siklis. 3. Pastikan hasil kalinya tepat bernilai 1 untuk memastikan konkurensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Ceva sferis: pada segitiga sferis sama sisi dengan tiga garis besar berat (sudut puncak terbagi sama besar 35° dan 35°), hasil kali rasio sinus ketiga pasangan sudut adalah (sin 35°/sin 35°) × (sin 35°/sin 35°) × (sin 35°/sin 35°) = 1, memverifikasi kekonkurenan secara eksak. Latihan: Pada segitiga dengan sudut puncak terbagi (20°, 40°), (30°, 30°), dan (γ_1, γ_2), tentukan rasio sin γ_1 / sin γ_2 agar konkuren.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16C: pengantar ringkas Teorema Ceva sferis.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16B ke 16D (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar arah pembacaan sudut puncak sehingga rasio menjadi kebalikan 1/x.</p>

  </details>

  <details>
  <summary><h3>D. Rumus Cagnoli untuk luas dari dua sisi dan sudut apit</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung lebihan sferis E dan luas langsung dari dua sisi dan sudut apit (SAS) memakai rumus Cagnoli.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus sin(E/2) = [sin(a/2) sin(b/2) sin C] / cos(c/2) menghubungkan luas dengan kasus SAS secara langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + tan(b/2) tan(c/2) cos A].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sisi ketiga c dari hukum kosinus SAS. 2. Substitusi a/2, b/2, c/2, dan C ke rumus Cagnoli. 3. Ambil arcsin lalu kalikan 2 untuk memperoleh lebihan sferis E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 = 45° ⇒ E = 90°!. Latihan: Hitung lebihan sferis E memakai Cagnoli untuk a = 60°, b = 60°, C = 90° (c ≈ 75,52°).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16D: rumus Cagnoli untuk SAS; L'Huilier untuk SSS sudah di Bab 5E.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16C ke 16E (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sin(c/2) di penyebut alih-alih cos(c/2) pada rumus Cagnoli.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas turunan untuk referensi cepat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum identitas turunan penting (L'Huilier, Cagnoli, haversine, dan jumlah sudut) sebagai lembar referensi cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Verifikasi silang seluruh identitas pada satu segitiga acuan (a = 50°, b = 60°, c = 70°) memastikan angka konsisten di seluruh bab.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih sesuai input: SSS → L'Huilier, SAS → Cagnoli, jarak kecil → haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A ≈ 54,57°, B ≈ 67,10°, C ≈ 88,22° dari SSS. 2. Hitung E = 54,57° + 67,10° + 88,22° − 180° = 29,89°. 3. Bandingkan hasil E terhadap rumus L'Huilier (≈ 29,88°) dan Cagnoli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi acuan pada a = 50°, b = 60°, c = 70°: ketiga sudut hasil hukum kosinus adalah A ≈ 54,57°, B ≈ 67,10°, dan C ≈ 88,22° dengan jumlah 209,89° sehingga lebihan sferis E ≈ 29,89° (selaras dengan L'Huilier ≈ 29,88° dan rasio sinus k ≈ 0,94010). Latihan: Verifikasi kembali rumus L'Huilier pada a = 50°, b = 60°, c = 70° (s = 90°) dengan 5 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16E: lembar ringkas akhir identitas turunan Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 16 menuju Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai sudut keliru 53,01° dan 78,46° alih-alih 54,57° dan 88,22° pada segitiga (50°, 60°, 70°).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kesalahan Umum dalam Hukum Trigonometri Sferis</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaudit kekeliruan paling sering muncul saat menyelesaikan segitiga sferis oblik.</p>

  <details>
  <summary><h3>A. Salah tanda minus pada hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan dampak fatal menulis cos A = +cos B cos C + sin B sin C cos a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis kesalahan salah tanda minus pada pembilang hukum kosinus sudut saat mencari sisi dari AAA.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan (cos A − cos B cos C) menghasilkan nilai sisi yang keliru drastis dibandingkan rumus benar (cos A + cos B cos C).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk benar: cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan tanda suku cos B cos C di pembilang. 2. Pastikan bernilai + pada AAA dan − pada ASA. 3. Cek kewajaran: sudut tumpul harus menghasilkan sisi terpanjang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kesalahan tanda: untuk A = 60°, B = 70°, C = 80°, rumus salah cos a = (cos A − cos B cos C)/(sin B sin C) memberi cos a ≈ 0,468 ⇒ a ≈ 62,1°, berbeda jauh dari rumus benar cos a = (cos A + cos B cos C)/(sin B sin C) ≈ 0,605 ⇒ a ≈ 52,8°. Latihan: Hitung selisih sisi a akibat salah tanda pada segitiga A = 100°, B = 70°, C = 60°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17A: studi kasus kesalahan tanda hukum kosinus sudut.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16 (Identitas Tambahan dan Dualitas Kompleks) ke 17B (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghafal pola tanda hukum kosinus sisi lalu memakainya mentah-mentah pada kasus AAA.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan hukum sinus tanpa mengecek sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan memakai tombol arcsin hukum sinus tanpa memeriksa kemungkinan sudut tumpul.</p>

  <h4>Poin bahasan</h4>
  <p>Sudut di hadapan sisi terpanjang pada segitiga sferis wajib diuji menggunakan hukum kosinus atau formula empat bagian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus untuk sudut terbesar terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai sisi terbesar di antara tiga sisi segitiga. 2. Hindari arcsin untuk mencari sudut di hadapan sisi terbesar tersebut. 3. Gunakan hukum kosinus atau uji suplemen 180° − arcsin(x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menghitung sin B = 0,8000 pada segitiga dengan sudut tumpul B = 126,87°, menekan arcsin di kalkulator hanya memberi 53,13°; wajib cek pertidaksamaan sisi-sudut untuk menolak atau menerima komplemen 126,87°. Latihan: Jelaskan mengapa sin B = 0,8000 pada segitiga bersisi a = 50°, b = 75°, c = 60° mungkin memiliki B = 126,87°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17B: pencegahan kesalahan kuadran pada invers sinus.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17A ke 17C (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan keluaran tunggal kalkulator selalu benar tanpa memeriksa urutan sisi–sudut.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan cabang kedua pada kasus SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan aturan uji (a − b)(A − B_i) &gt; 0 untuk menemukan kedua solusi valid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan cabang solusi kedua pada kasus ambigu SSA dan AAS selalu diperiksa dan dilaporkan bila valid.</p>

  <h4>Poin bahasan</h4>
  <p>Dua cabang sah muncul setiap kali rasio sinus &lt; 1 dan kedua kandidat lolos uji urutan (a − b)(A − B_i) &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kedua cabang lancip dan suplemen. 2. Uji masing-masing cabang dengan tanda (a − b)(A − B_i) &gt; 0. 3. Tulis kedua himpunan solusi lengkap (c_i, C_i) bila keduanya sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus SSA dengan a = 50°, b = 65°, dan A = 48,59° sehingga sin B = sin 65° sin 48,59° / sin 50° ≈ 0,8872 (atau contoh sin B = 0,7500), mengabaikan uji b &gt; a membuat cabang kedua tumpul B_2 = 180° − arcsin(sin B) hilang dari solusi. Latihan: Diberikan SSA a = 45°, b = 60°, A = 40° (B_1 ≈ 51,93°), tentukan nilai cabang kedua B_2 dan buktikan keabsahannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17C: pencegahan hilangnya cabang kedua pada SSA dan AAS.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17B ke 17D (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada solusi pertama yang ditemukan kalkulator tanpa menguji cabang suplemen.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung sudut ketiga dengan 180° − (A + B)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghapus kesalahan fatal menghitung sudut ketiga segitiga sferis memakai rumus datar C = 180° − (A + B).</p>

  <h4>Poin bahasan</h4>
  <p>Selisih antara nilai sferis eksak dan rumus datar persis sama dengan lebihan sferis E yang nilainya positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan hukum kosinus sudut cos C = −cos A cos B + sin A sin B cos c. 2. Bandingkan hasilnya dengan 180° − (A + B). 3. Verifikasi bahwa C selalu lebih besar daripada 180° − (A + B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan segitiga ASA dengan A = 60°, B = 70°, c = 50°. Mengira C = 180° − (60° + 70°) = 50° salah fatal; nilai eksak dari hukum kosinus sudut adalah cos C = −cos 60° cos 70° + sin 60° sin 70° cos 50° ≈ 0,35211 ⇒ C ≈ 69,38° (selisih +19,38°). Latihan: Hitung besar galat jika seseorang memakai C = 180° − (A + B) pada ASA A = 70°, B = 80°, c = 60°.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17D: pencegahan kebiasaan sudut 180° bidang datar.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17C ke 17E (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 180° − (A + B) untuk menghemat waktu pada kasus ASA.</p>

  </details>

  <details>
  <summary><h3>E. Memasukkan kilometer langsung ke sin/cos</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan satuan akibat memasukkan jarak fisik (kilometer/mil) langsung ke fungsi sin atau cos.</p>

  <h4>Poin bahasan</h4>
  <p>Seluruh fungsi trigonometri sferis hanya menerima ukuran sudut pusat (s/R dalam radian atau (s/R)·180/π dalam derajat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ubah s ke θ = s / R (radian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi setiap panjang busur fisik s dengan jari-jari bola R (mis. 6.371 km). 2. Gunakan hasil sudut pusat dalam radian (atau konversi ke derajat). 3. Hitung ulang E dalam radian saat mencari luas L = R²E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung lebihan sferis E = 30° lalu langsung mengalikannya dengan R² = 6.371² tanpa mengubah 30° ke π/6 rad menghasilkan luas 30 kali lipat terlalu besar (salah satuan fatal). Latihan: Ubah jarak fisik Jakarta–Surabaya s ≈ 660 km menjadi sudut pusat dalam radian dan derajat (R = 6.371 km).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17E: pencegahan kesalahan satuan input sisi dan output luas.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17 menuju Bab 18 (Latihan Sintesis Lengkap Enam Kasus) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung cos(660) alih-alih cos(660 / 6.371) ketika menyelesaikan segitiga geodesi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Latihan Sintesis Lengkap Enam Kasus</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyajikan satu paket evaluasi penuh mencakup SSS, AAA, SAS, ASA, SSA, AAS, dan rumus luas L'Huilier/Cagnoli.</p>

  <details>
  <summary><h3>A. Sintesis 1: SSS penuh (a = 75°, b = 60°, c = 55°)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ketiga sudut A, B, C, lebihan E, dan memverifikasi dengan rumus L'Huilier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan latihan sintesis SSS penuh (a = 75°, b = 60°, c = 55°) beserta lebihan sferis dan cek residu.</p>

  <h4>Poin bahasan</h4>
  <p>Penggunaan hukum kosinus sisi menghasilkan ketiga sudut A ≈ 92,26°, B ≈ 63,62°, C ≈ 57,93° dan E = 33,81°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keliling = 190° &lt; 360° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji validitas keliling 190° &lt; 360°. 2. Hitung A, B, C memakai hukum kosinus sisi. 3. Hitung E = A + B + C − 180° dan cek kesamaan rasio sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SSS (a = 75°, b = 60°, c = 55°): dari hukum kosinus sisi diperoleh A ≈ 92,26°, B ≈ 63,62°, dan C ≈ 57,93° (jumlah sudut 213,81° &gt; 180°, lebihan sferis E = 33,81°). Latihan: Verifikasi kesamaan ketiga rasio sin a/sin A, sin b/sin B, dan sin c/sin C untuk soal 18A.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18A: sintesis Kasus 1 (SSS).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) ke 18B (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Salah membaca tanda negatif cos A ≈ −0,0394 sehingga melaporkan sudut A lancip alih-alih tumpul 92,26°.</p>

  </details>

  <details>
  <summary><h3>B. Sintesis 2: AAA penuh (A = 105°, B = 80°, C = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling &lt; 360°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan latihan sintesis AAA penuh (A = 105°, B = 80°, C = 65°) secara sinkron di seluruh label.</p>

  <h4>Poin bahasan</h4>
  <p>Data (105°, 80°, 65°) memiliki jumlah 250° (E = 70°) dan menghasilkan sisi tunggal a ≈ 101,99°, b ≈ 85,79°, c ≈ 66,61°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sudut = 250° ∈ (180°, 540°); 105 + 80 − 65 = 120° &lt; 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji validitas 105°+80° &lt; 180°+65°. 2. Hitung a, b, c memakai hukum kosinus sudut. 3. Pastikan keliling a + b + c &lt; 360° dan urutan sisi cocok dengan sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk AAA (A = 105°, B = 80°, C = 65°, E = 70°), hukum kosinus sudut menghasilkan ketiga sisi: a ≈ 101,99°, b ≈ 85,79°, dan c ≈ 66,61°. Verifikasi keliling: 101,99° + 85,79° + 66,61° = 254,39° &lt; 360° (valid), dengan sisi terpanjang a berhadapan dengan sudut terbesar A = 105°. Latihan: Hitung luas segitiga AAA 18B pada bola berjari-jari R = 10 cm (E = 70° ≈ 1,2217 rad).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18B: sintesis Kasus 2 (AAA).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18A ke 18C (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan data sudut berbeda antara catatan dan contoh sehingga hasil akhir tidak cocok.</p>

  </details>

  <details>
  <summary><h3>C. Sintesis 3: SAS penuh (b = 80°, c = 45°, A = 70°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan latihan sintesis SAS penuh (b = 80°, c = 45°, A = 70°) secara sinkron di seluruh label.</p>

  <h4>Poin bahasan</h4>
  <p>Sisi ketiga a ≈ 68,84° dan kedua sudut B ≈ 97,11°, C ≈ 45,44° diverifikasi penuh dengan lebihan E ≈ 32,55°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung a dari cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°. 2. Cari B dan C memakai Analogi Napier atau hukum kosinus. 3. Verifikasi lebihan E = A + B + C − 180° memakai Cagnoli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk SAS (b = 80°, c = 45°, A = 70°): diperoleh cos a ≈ 0,36094 ⇒ a ≈ 68,84°; lalu sudut B ≈ 97,11° (tumpul, sesuai sisi terpanjang b = 80°) dan C ≈ 45,44°, dengan lebihan sferis E = 70° + 97,11° + 45,44° − 180° = 32,55°. Latihan: Hitung rasio sinus k = sin a/sin A, sin b/sin B, dan sin c/sin C untuk memastikan selisihnya &lt; 10⁻³.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18C: sintesis Kasus 3 (SAS).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18B ke 18D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil sudut B lancip 82,89° akibat memakai arcsin tanpa memeriksa b = 80° sebagai sisi terpanjang.</p>

  </details>

  <details>
  <summary><h3>D. Sintesis 4: ASA penuh (B = 85°, C = 55°, a = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan latihan sintesis ASA penuh (B = 85°, C = 55°, a = 65°) secara sinkron di seluruh label.</p>

  <h4>Poin bahasan</h4>
  <p>Sudut ketiga A ≈ 72,85° dan kedua sisi b ≈ 70,89°, c ≈ 50,98° menghasilkan lebihan E ≈ 32,85°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung A dari cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65°. 2. Cari b dan c memakai Analogi Napier dual atau hukum kosinus sudut. 3. Verifikasi keliling &lt; 360° dan rasio sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ASA (B = 85°, C = 55°, a = 65°): diperoleh cos A ≈ 0,29495 ⇒ A ≈ 72,85°; lalu sisi b ≈ 70,89° dan c ≈ 50,98° (keliling 186,87° &lt; 360°, lebihan sferis E = 72,85° + 85° + 55° − 180° = 32,85°). Latihan: Periksa apakah urutan besar sisi (b &gt; a &gt; c) sudah tepat sesuai urutan besar sudut (B &gt; A &gt; C).</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18D: sintesis Kasus 4 (ASA).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18C ke 18E (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung A = 180° − (85° + 55°) = 40° yang jauh meleset dari nilai eksak 72,85°.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis 5: kasus ambigu SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu soal SSA dua solusi lengkap (a = 45°, b = 60°, A = 40°) dengan verifikasi urutan sisi–sudut dan lebihan sferis kedua cabang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan latihan sintesis kasus ambigu SSA (a = 45°, b = 60°, A = 40°) dengan kedua cabang solusi lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Kedua cabang valid karena b &gt; a dan B_i &gt; A: masing-masing dihitung tuntas hingga (c_i, C_i, E_i).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji validitas cabang SSA: (a − b)(A − B_i) &gt; 0 dengan b &gt; a ⇒ B_i &gt; A; penyelesaian lanjutan memakai Analogi Napier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sin B = (sin 60° sin 40°)/sin 45° ≈ 0,78734. 2. Tentukan B_1 ≈ 51,93° dan B_2 ≈ 128,07°; uji keduanya terhadap (a − b)(A − B_i) &gt; 0. 3. Hitung c_i, C_i memakai Analogi Napier serta E_i = A + B_i + C_i − 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk SSA (a = 45°, b = 60°, A = 40°), diperoleh dua cabang solusi lengkap: Cabang 1: B_1 ≈ 51,93°, c_1 ≈ 84,65°, C_1 ≈ 115,17°, lebihan E_1 ≈ 27,09°. Cabang 2: B_2 ≈ 128,07°, c_2 ≈ 21,34°, C_2 ≈ 19,31°, lebihan E_2 ≈ 7,38°. Keduanya memenuhi syarat urutan sisi–sudut. Latihan: Verifikasi konstanta rasio sinus sin c_1/sin C_1 dan sin c_2/sin C_2 terhadap sin 45°/sin 40° ≈ 1,1000.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18E: sintesis Kasus 5 (SSA ambigu).</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18D ke 18F (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan cabang B_1 ≈ 51,93° tanpa menuntaskan c_2, C_2, dan E_2 pada cabang kedua.</p>

  </details>

  <details>
  <summary><h3>F. Uji diagnostik benar/salah Buku 22</h3></summary>

  <p><strong>Catatan:</strong> Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi pemahaman akhir seluruh Buku 22 melalui uji diagnostik benar/salah atas keenam kasus oblik.</p>

  <h4>Poin bahasan</h4>
  <p>Seluruh butir uji mengonfirmasi kesiapan pembaca melangkah ke navigasi (Buku 23) dan astronomi bola (Buku 24).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memberi bukti atau contoh tandingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca tiap pernyataan diagnostik dengan saksama. 2. Uji terhadap hukum kosinus, sinus, atau aturan dualitas. 3. Berikan alasan singkat 1 kalimat untuk tiap jawaban Benar/Salah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1) 'Hukum sinus sferis bersifat swadual' (Benar). (2) 'Kasus AAA di bola memiliki banyak solusi sebangun' (Salah, tunggal!). (3) 'Pada bola, AAS dapat memiliki dua solusi valid' (Benar). (4) 'Tanda depan cos B cos C pada hukum kosinus sudut adalah negatif' (Benar). (5) 'Rumus haversine diturunkan langsung dari hukum kosinus sisi' (Benar). Latihan: Tentukan Benar/Salah beserta alasan: (1) AAS selalu tunggal di bola; (2) AAA menentukan sisi tunggal di bola; (3) L'Huilier memerlukan sudut.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18F: penutup evaluasi diagnostik Buku 22.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Buku 22; prasyarat Buku 23 (Navigasi Lingkaran Besar dan Jarak Haversine) (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab berdasarkan rumus segitiga datar tanpa memeriksa sifat dualitas segitiga kutub.</p>

  </details>

</details>
