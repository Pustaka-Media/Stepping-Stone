<h1>Hukum Trigonometri Sferis dan Penyelesaian Segitiga</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> hukum kosinus sisi, hukum kosinus sudut (dual), hukum sinus sferis, formula empat dan lima bagian, rumus setengah sudut dan setengah sisi (L'Huilier dan Cagnoli), Analogi Napier, persamaan Delambre/Gauss, penyelesaian lengkap enam kasus oblik (SSS, AAA, SAS, ASA, SSA ambigu, AAS ambigu), serta stabilitas numerik; aturan Napier siku-siku menjadi milik Buku 21, geometri dasar bola menjadi milik Buku 20, dan aplikasi navigasi serta astronomi menjadi milik Buku 23–24.</p>

<p><strong>Daftar Pustaka Terverifikasi:</strong> (1) Van Brummelen, G. (2013). Heavenly Mathematics: The Forgotten Art of Spherical Trigonometry. Princeton University Press. ISBN 978-0-691-14892-2. (2) Todhunter, I. (2025 [asli 1886]). Spherical Trigonometry: For the Use of Colleges and Schools. Macmillan (cetak ulang BoD 2025, ISBN 978-3-386-79111-3). (3) Green, R. M. (1985). Spherical Astronomy. Cambridge University Press. ISBN 978-0-521-31779-5. (4) Smart, W. M. &amp; Green, R. M. (1977). Textbook on Spherical Astronomy (ed. ke-6). Cambridge University Press. ISBN 978-0-521-29180-4.</p>

<details>
<summary><h2>Bab 1: Hukum Kosinus Sisi (First Law of Cosines)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan hukum kosinus sisi pada segitiga sferis oblik ABC.</p>

  <details>
  <summary><h3>A. Penurunan vektor hukum kosinus sisi</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan cos a = cos b cos c + sin b sin c cos A melalui hasil kali titik dua vektor proyeksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan penurunan vektor hukum kosinus sisi berlandaskan cos a = cos b cos c + sin b sin c cos A (dan permutasi siklis unt.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan cos a = cos b cos c + sin b sin c cos A melalui hasil kali titik dua vektor proyeksi; Fokus 1A: Gunakan tiga vektor satuan A, B, C; Verifikasi: Jika b = 60°, c = 60°, dan A = 60°: cos a = (0,5)(0,5) + (0,866)(0,866)(0,5) = 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos b cos c + sin b sin c cos A (dan permutasi siklis untuk b, c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga vektor satuan A, B, C; hitung (A × B) · (A × C) = cos a − cos b cos c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b = 60°, c = 60°, dan A = 60°: cos a = (0,5)(0,5) + (0,866)(0,866)(0,5) = 0,25 + 0,375 = 0,625 ⇒ a ≈ 51,32°!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 1A (Penurunan vektor hukum kosinus sisi), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuka Hukum Trigonometri Sferis dan Penyelesaian Segitiga, mengalir ke Subbab 1B (Mencari sudut dari tiga sisi (kasus SSS)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada penurunan vektor hukum kosinus sisi: salah tanda atau satuan pada 'cos a = cos b cos c + sin b sin c cos A (dan ' maupun urutan langkah 'Gunakan tiga vektor satuan A, B, C'.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sudut dari tiga sisi (kasus SSS)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung mencari sudut dari tiga sisi (kasus sss) berlandaskan cos A = (cos a − cos b cos c) / (sin b sin c).</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c); Fokus 1B: Karena cos bersifat 1-ke-1 pada (0°, 180°), hasil sudut A selalu tunggal dan bebas ambiguitas!; Verifikasi: Pada segitiga sama sisi a = b = c = 60°: cos A = (0,5 − 0,25) / 0,75 = 1/3 ⇒ A ≈.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = (cos a − cos b cos c) / (sin b sin c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena cos bersifat 1-ke-1 pada (0°, 180°), hasil sudut A selalu tunggal dan bebas ambiguitas!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga sama sisi a = b = c = 60°: cos A = (0,5 − 0,25) / 0,75 = 1/3 ⇒ A ≈ 70,53° (cocok persis dengan Buku 21!).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 1B (Mencari sudut dari tiga sisi (kasus SSS)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 1A (Penurunan vektor hukum kosinus sisi) dan menyiapkan 1C (Mencari sisi ketiga dari SAS) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari sudut dari tiga sisi (kasus sss): salah tanda atau satuan pada 'cos A = (cos a − cos b cos c) / (sin b sin c)' maupun urutan langkah 'Karena cos bersifat 1-ke-1 pada (0°, 180°), h'.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi ketiga dari SAS</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan mencari sisi ketiga dari sas berlandaskan a = arccos(cos b cos c + sin b sin c cos A).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui; Fokus 1C: Selalu pastikan nilai argumen berada di dalam [−1, 1]; Verifikasi: Untuk b = 90°, c = 45°, A = 60°: cos a = 0 + (1)(0,7071)(0,5) = 0,3536 ⇒ a ≈ 69,.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = arccos(cos b cos c + sin b sin c cos A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pastikan nilai argumen berada di dalam [−1, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 90°, c = 45°, A = 60°: cos a = 0 + (1)(0,7071)(0,5) = 0,3536 ⇒ a ≈ 69,30°.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 1C (Mencari sisi ketiga dari SAS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 1B (Mencari sudut dari tiga sisi (kasus SSS)) dan menyiapkan 1D (Reduksi ke Pythagoras sferis (A = 90°)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari sisi ketiga dari sas: salah tanda atau satuan pada 'a = arccos(cos b cos c + sin b sin c cos A).' maupun urutan langkah 'Selalu pastikan nilai argumen berada di dalam'.</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke Pythagoras sferis (A = 90°)</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi reduksi ke pythagoras sferis (a = 90°) berlandaskan A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°; Fokus 1D: Gunakan sifat cos 90° = 0 untuk kembali ke rumus Buku 21; Verifikasi: Untuk b = 30°, c = 45°, A = 90°: cos a = cos 30° cos 45° ≈ 0,6124 ⇒ a ≈ 52,24°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat cos 90° = 0 untuk kembali ke rumus Buku 21.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 30°, c = 45°, A = 90°: cos a = cos 30° cos 45° ≈ 0,6124 ⇒ a ≈ 52,24°.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 1D (Reduksi ke Pythagoras sferis (A = 90°)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 1C (Mencari sisi ketiga dari SAS) dan menyiapkan 1E (Reduksi ke hukum kosinus datar saat R → ∞) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada reduksi ke pythagoras sferis (a = 90°): salah tanda atau satuan pada 'A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.' maupun urutan langkah 'Gunakan sifat cos 90° = 0 untuk kembali ke ru'.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi ke hukum kosinus datar saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji reduksi ke hukum kosinus datar saat r → ∞ berlandaskan 1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R².</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A; Fokus 1E: Kalikan kedua ruas dengan −2R² dan abaikan suku orde R⁻⁴; Verifikasi: Untuk s_b = 3 km, s_c = 4 km, A = 60°: hukum kosinus datar memberi √13 ≈ 3,60555.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua ruas dengan −2R² dan abaikan suku orde R⁻⁴.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s_b = 3 km, s_c = 4 km, A = 60°: hukum kosinus datar memberi √13 ≈ 3,60555 km; di Bumi sferis cocok hingga 6 desimal!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 1E (Reduksi ke hukum kosinus datar saat R → ∞), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 1 menuju Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada reduksi ke hukum kosinus datar saat r → ∞: salah tanda atau satuan pada '1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2' maupun urutan langkah 'Kalikan kedua ruas dengan −2R² dan abaikan su'.</p>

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
  <p>Pembaca sanggup menurunkan dan menghitung penurunan via segitiga kutub berlandaskan cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Poin bahasan</h4>
  <p>Mensubstitusikan a' = π − A, b' = π − B, c' = π − C ke hukum kosinus sisi; Fokus 2A: Perhatikan tanda minus tunggal di depan cos B cos C!; Verifikasi: Pada segitiga tri-kuadranal (90°, 90°, 90°), cos a = (0 + 0)/(1·1) = 0 ⇒ a = 90°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda minus tunggal di depan cos B cos C!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (90°, 90°, 90°), cos a = (0 + 0)/(1·1) = 0 ⇒ a = 90° (cocok!).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 2A (Penurunan via segitiga kutub), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1 (Hukum Kosinus Sisi (First Law of Cosines)) menuju 2B (Mencari sisi dari tiga sudut (kasus AAA)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada penurunan via segitiga kutub: salah tanda atau satuan pada 'cos A = −cos B cos C + sin B sin C cos a.' maupun urutan langkah 'Perhatikan tanda minus tunggal di depan cos B'.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sisi dari tiga sudut (kasus AAA)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan mencari sisi dari tiga sudut (kasus aaa) berlandaskan cos a = (cos A + cos B cos C) / (sin B sin C).</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C); Fokus 2B: Perhatikan tanda PLUS di pembilang (+ cos B cos C); Verifikasi: Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = (cos A + cos B cos C) / (sin B sin C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda PLUS di pembilang (+ cos B cos C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) = (4/9)/(8/9) = 0,5 ⇒ a = 60,00°!</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 2B (Mencari sisi dari tiga sudut (kasus AAA)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 2A (Penurunan via segitiga kutub) dan menyiapkan 2C (Mencari sudut ketiga dari ASA) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari sisi dari tiga sudut (kasus aaa): salah tanda atau satuan pada 'cos a = (cos A + cos B cos C) / (sin B sin C)' maupun urutan langkah 'Perhatikan tanda PLUS di pembilang (+ cos B c'.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sudut ketiga dari ASA</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi mencari sudut ketiga dari asa berlandaskan A = arccos(−cos B cos C + sin B sin C cos a).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui; Fokus 2C: Cek batas validitas A ∈ (0°, 180°); Verifikasi: Untuk B = 60°, C = 60°, a = 90°: cos A = −(0,25) + 0 = −0,25 ⇒ A ≈ 104,48° (tump.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = arccos(−cos B cos C + sin B sin C cos a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas validitas A ∈ (0°, 180°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 60°, C = 60°, a = 90°: cos A = −(0,25) + 0 = −0,25 ⇒ A ≈ 104,48° (tumpul!).</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 2C (Mencari sudut ketiga dari ASA), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 2B (Mencari sisi dari tiga sudut (kasus AAA)) dan menyiapkan 2D (Reduksi ke rumus datar A = 180° − (B + C) saat a → 0) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari sudut ketiga dari asa: salah tanda atau satuan pada 'A = arccos(−cos B cos C + sin B sin C cos a).' maupun urutan langkah 'Cek batas validitas A ∈ (0°, 180°).'.</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke rumus datar A = 180° − (B + C) saat a → 0</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji reduksi ke rumus datar a = 180° − (b + c) saat a → 0 berlandaskan cos A = sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B +.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C); Fokus 2D: Ini membuktikan mengapa di bidang datar (sisi relatif sangat kecil) jumlah sudut selalu 180°!; Verifikasi: Untuk B = 50°, C = 60°, a → 0: cos A → −cos 110° = cos 70° ⇒ A → 70°!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B + C)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini membuktikan mengapa di bidang datar (sisi relatif sangat kecil) jumlah sudut selalu 180°!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 50°, C = 60°, a → 0: cos A → −cos 110° = cos 70° ⇒ A → 70°!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 2D (Reduksi ke rumus datar A = 180° − (B + C) saat a → 0), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 2C (Mencari sudut ketiga dari ASA) dan menyiapkan 2E (Contoh gagal tanda minus di hukum kosinus sudut) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada reduksi ke rumus datar a = 180° − (b + c) saat a → 0: salah tanda atau satuan pada 'cos A = sin B sin C − cos B cos C = −cos(B + ' maupun urutan langkah 'Ini membuktikan mengapa di bidang datar (sisi'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh gagal tanda minus di hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan contoh gagal tanda minus di hukum kosinus sudut berlandaskan Tanda salah menghasilkan suplemen sudut yang keliru (180° − A saa.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a; Fokus 2E: Uji cepat setiap rumus dengan A = B = C = 90° dan a = 90°; Verifikasi: Pada A = B = C = 70,53°, memakai tanda minus salah di pembilang AAA memberi (1/3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda salah menghasilkan suplemen sudut yang keliru (180° − A saat a = 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat setiap rumus dengan A = B = C = 90° dan a = 90°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = B = C = 70,53°, memakai tanda minus salah di pembilang AAA memberi (1/3 − 1/9)/(8/9) = 1/4 ⇒ a = 75,5° (salah besar!).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 2E (Contoh gagal tanda minus di hukum kosinus sudut), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 2 menuju Bab 3 (Hukum Sinus Sferis) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada contoh gagal tanda minus di hukum kosinus sudut: salah tanda atau satuan pada 'Tanda salah menghasilkan suplemen sudut yang ' maupun urutan langkah 'Uji cepat setiap rumus dengan A = B = C = 90°'.</p>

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
  <p>Pembaca sanggup membuktikan lalu membedakan pernyataan dan bukti hukum sinus sferis berlandaskan sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan sin a / sin A = sin b / sin B = sin c / sin C memakai garis tinggi atau hasil kali silang triple product; Fokus 3A: Dari dua segitiga siku-siku dengan garis tinggi p: sin p = sin b sin C = sin c sin B ⇒ sin b/sin B = sin c/sin C; Verifikasi: Pada a = 60°, A = 70,53°, b = 60°: sin a/sin A = 0,8660/0,9428 ≈ 0,9186 = sin b/.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari dua segitiga siku-siku dengan garis tinggi p: sin p = sin b sin C = sin c sin B ⇒ sin b/sin B = sin c/sin C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 60°, A = 70,53°, b = 60°: sin a/sin A = 0,8660/0,9428 ≈ 0,9186 = sin b/sin B.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 3A (Pernyataan dan bukti hukum sinus sferis), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) menuju 3B (Simetri terhadap segitiga kutub (swadual)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada pernyataan dan bukti hukum sinus sferis: salah tanda atau satuan pada 'sin a / sin A = sin b / sin B = sin c / sin C' maupun urutan langkah 'Dari dua segitiga siku-siku dengan garis ting'.</p>

  </details>

  <details>
  <summary><h3>B. Simetri terhadap segitiga kutub (swadual)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi simetri terhadap segitiga kutub (swadual) berlandaskan sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'; Fokus 3B: Karena sinus bersifat suplemen-invarian, hukum sinus adalah identitas swadual!; Verifikasi: Inilah pula alasan mengapa hukum sinus tidak mampu membedakan sudut lancip vs su.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena sinus bersifat suplemen-invarian, hukum sinus adalah identitas swadual!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inilah pula alasan mengapa hukum sinus tidak mampu membedakan sudut lancip vs sudut tumpul.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 3B (Simetri terhadap segitiga kutub (swadual)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 3A (Pernyataan dan bukti hukum sinus sferis) dan menyiapkan 3C (Limit datar hukum sinus saat R → ∞) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada simetri terhadap segitiga kutub (swadual): salah tanda atau satuan pada 'sin(π − A) = sin A dan sin(π − a) = sin a.' maupun urutan langkah 'Karena sinus bersifat suplemen-invarian, huku'.</p>

  </details>

  <details>
  <summary><h3>C. Limit datar hukum sinus saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji limit datar hukum sinus saat r → ∞ berlandaskan Kalikan ketiga rasio dengan R saat R → ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C; Fokus 3C: Identitas a/sin A = 2R_lingkaran_luar hanya berlaku eksak pada bidang datar; Verifikasi: Pada s_a = 10 km, s_b = 15 km di Bumi, rasio sin(s_a/R)/sin(s_b/R) = 0,6666667 i.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalikan ketiga rasio dengan R saat R → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identitas a/sin A = 2R_lingkaran_luar hanya berlaku eksak pada bidang datar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada s_a = 10 km, s_b = 15 km di Bumi, rasio sin(s_a/R)/sin(s_b/R) = 0,6666667 identik dengan 10/15 hingga 7 digit.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 3C (Limit datar hukum sinus saat R → ∞), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 3B (Simetri terhadap segitiga kutub (swadual)) dan menyiapkan 3D (Kelebihan dan bahaya ambiguitas hukum sinus) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada limit datar hukum sinus saat r → ∞: salah tanda atau satuan pada 'Kalikan ketiga rasio dengan R saat R → ∞.' maupun urutan langkah 'Identitas a/sin A = 2R_lingkaran_luar hanya b'.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan dan bahaya ambiguitas hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan kelebihan dan bahaya ambiguitas hukum sinus berlandaskan Jika sin x = k ∈ (0, 1), kedua nilai x_1 = arcsin k dan x_2 = 180.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya; Fokus 3D: Selalu cek syarat urutan sisi-sudut: a &gt; b ⇒ A &gt; B; Verifikasi: Saat menyelesaikan segitiga dari (a, b, A) atau (a, A, B), hukum sinus dapat men.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sin x = k ∈ (0, 1), kedua nilai x_1 = arcsin k dan x_2 = 180° − x_1 mungkin sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek syarat urutan sisi-sudut: a &gt; b ⇒ A &gt; B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menyelesaikan segitiga dari (a, b, A) atau (a, A, B), hukum sinus dapat menghasilkan dua segitiga valid sekaligus (Bab 10–11)!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 3D (Kelebihan dan bahaya ambiguitas hukum sinus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 3C (Limit datar hukum sinus saat R → ∞) dan menyiapkan 3E (Rasio konstanta sferis k = sin a / sin A) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada kelebihan dan bahaya ambiguitas hukum sinus: salah tanda atau satuan pada 'Jika sin x = k ∈ (0, 1), kedua nilai x_1 = ar' maupun urutan langkah 'Selalu cek syarat urutan sisi-sudut: a &gt; b ⇒ '.</p>

  </details>

  <details>
  <summary><h3>E. Rasio konstanta sferis k = sin a / sin A</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung rasio konstanta sferis k = sin a / sin a berlandaskan Hitung k_a, k_b, k_c dan pastikan |k_i − k_j| &lt; 10⁻⁴.</p>

  <h4>Poin bahasan</h4>
  <p>Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga; Fokus 3E: Gunakan rasio ini sesudah menyelesaikan SSS, SAS, ASA, atau AAA; Verifikasi: Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung k_a, k_b, k_c dan pastikan |k_i − k_j| &lt; 10⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio ini sesudah menyelesaikan SSS, SAS, ASA, atau AAA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 3E (Rasio konstanta sferis k = sin a / sin A), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 3 menuju Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada rasio konstanta sferis k = sin a / sin a: salah tanda atau satuan pada 'Hitung k_a, k_b, k_c dan pastikan |k_i − k_j|' maupun urutan langkah 'Gunakan rasio ini sesudah menyelesaikan SSS, '.</p>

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
  <p>Pembaca sanggup mengevaluasi dan memverifikasi formula empat bagian (cotangent four-part formula) berlandaskan cos c cos B = sin c cot a − sin B cot A.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan hubungan langsung antara empat unsur berurutan di sekitar segitiga: misalnya (a, B, c, A); Fokus 4A: Cocok sekali dipakai saat SAS (a, B, c) diketahui dan ingin langsung mencari sudut A tanpa mencari sisi b terlebih dahulu!; Verifikasi: Pada b = 60°, c = 60°, A = 60° (berurutan b, A, c, B): cos b cos A = sin b cot c.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos c cos B = sin c cot a − sin B cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocok sekali dipakai saat SAS (a, B, c) diketahui dan ingin langsung mencari sudut A tanpa mencari sisi b terlebih dahulu!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada b = 60°, c = 60°, A = 60° (berurutan b, A, c, B): cos b cos A = sin b cot c − sin A cot B ⇒ 0,25 = 0,866(0,5774) − 0,866 cot B ⇒ cot B = 0,2887 ⇒ B ≈ 73,90°!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 4A (Formula empat bagian (cotangent four-part formula)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 (Hukum Sinus Sferis) menuju 4B (Penulisan enam variasi siklis formula empat bagian) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada formula empat bagian (cotangent four-part formula): salah tanda atau satuan pada 'cos c cos B = sin c cot a − sin B cot A.' maupun urutan langkah 'Cocok sekali dipakai saat SAS (a, B, c) diket'.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan enam variasi siklis formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji penulisan enam variasi siklis formula empat bagian berlandaskan cos(sisi_tengah) cos(sudut_tengah) = sin(sisi_tengah) cot(sisi_la.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal; Fokus 4B: Periksa selalu tanda minus di suku kedua; Verifikasi: Di astronomi (Bab 24), rumus empat bagian langsung menghitung sudut azimut binta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(sisi_tengah) cos(sudut_tengah) = sin(sisi_tengah) cot(sisi_lain) − sin(sudut_tengah) cot(sudut_lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu tanda minus di suku kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di astronomi (Bab 24), rumus empat bagian langsung menghitung sudut azimut bintang dari lintang, deklinasi, dan jam sudut!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 4B (Penulisan enam variasi siklis formula empat bagian), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 4A (Formula empat bagian (cotangent four-part formula)) dan menyiapkan 4C (Formula lima bagian (five-part formula)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada penulisan enam variasi siklis formula empat bagian: salah tanda atau satuan pada 'cos(sisi_tengah) cos(sudut_tengah) = sin(sisi' maupun urutan langkah 'Periksa selalu tanda minus di suku kedua.'.</p>

  </details>

  <details>
  <summary><h3>C. Formula lima bagian (five-part formula)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan formula lima bagian (five-part formula) berlandaskan sin a cos B = cos b sin c − sin b cos c cos A.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus; Fokus 4C: Gunakan saat membutuhkan hasil kali sin a cos B (misalnya dalam penurunan koordinat ekuatorial ke horizon); Verifikasi: Uji pada segitiga tri-kuadranal: 1·0 = 0·1 − 1·0·0 ⇒ 0 = 0 (cocok!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a cos B = cos b sin c − sin b cos c cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan saat membutuhkan hasil kali sin a cos B (misalnya dalam penurunan koordinat ekuatorial ke horizon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: 1·0 = 0·1 − 1·0·0 ⇒ 0 = 0 (cocok!).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 4C (Formula lima bagian (five-part formula)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 4B (Penulisan enam variasi siklis formula empat bagian) dan menyiapkan 4D (Dual formula lima bagian via segitiga kutub) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada formula lima bagian (five-part formula): salah tanda atau satuan pada 'sin a cos B = cos b sin c − sin b cos c cos A' maupun urutan langkah 'Gunakan saat membutuhkan hasil kali sin a cos'.</p>

  </details>

  <details>
  <summary><h3>D. Dual formula lima bagian via segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan substitusi suplemen π − x pada formula lima bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung dual formula lima bagian via segitiga kutub berlandaskan sin A cos b = cos B sin C + sin B cos C cos a.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan substitusi suplemen π − x pada formula lima bagian; Fokus 4D: Perhatikan tanda PLUS pada suku terakhir akibat tiga faktor cos(π − x); Verifikasi: Pada segitiga siku-siku C = 90°, ini langsung mereduksi menjadi sin A cos b = co.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin A cos b = cos B sin C + sin B cos C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda PLUS pada suku terakhir akibat tiga faktor cos(π − x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, ini langsung mereduksi menjadi sin A cos b = cos B (salah satu 10 rumus Napier!).</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 4D (Dual formula lima bagian via segitiga kutub), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 4C (Formula lima bagian (five-part formula)) dan menyiapkan 4E (Contoh perhitungan SAS satu langkah memakai formula empat bagian) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada dual formula lima bagian via segitiga kutub: salah tanda atau satuan pada 'sin A cos b = cos B sin C + sin B cos C cos a' maupun urutan langkah 'Perhatikan tanda PLUS pada suku terakhir akib'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan SAS satu langkah memakai formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan contoh perhitungan sas satu langkah memakai formula empat bagian berlandaskan cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°); Fokus 4E: Masukkan nilai b, c, dan A untuk langsung memperoleh B (1-ke-1 lewat cot!); Verifikasi: Substitusi b = 60°, c = 40°, A = 80°: cot B ≈ (0,6428·0,5774 − 0,7660·0,1736) / .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan nilai b, c, dan A untuk langsung memperoleh B (1-ke-1 lewat cot!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi b = 60°, c = 40°, A = 80°: cot B ≈ (0,6428·0,5774 − 0,7660·0,1736) / 0,9848 ≈ 0,2418 ⇒ B ≈ 76,41°!</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 4E (Contoh perhitungan SAS satu langkah memakai formula empat bagian), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 4 menuju Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada contoh perhitungan sas satu langkah memakai formula empat bagian: salah tanda atau satuan pada 'cot B = (sin c cot b − cos c cos A) / sin A.' maupun urutan langkah 'Masukkan nilai b, c, dan A untuk langsung mem'.</p>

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
  <p>Pembaca sanggup merumuskan dan menguji definisi setengah keliling s dan rumus sin(a/2) berlandaskan s = (a + b + c)/2.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin(A/2) = √(sin(s − b) sin(s − c) / (sin b sin c)) dari 1 − cos A = 2 sin²(A/2); Fokus 5A: Stabil secara numerik ketika sudut A kecil (&lt; 90°); Verifikasi: Untuk segitiga sama sisi a = b = c = 60°: s = 90°, s − b = 30° ⇒ sin(A/2) = √(0,.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>s = (a + b + c)/2; sin(A/2) = √[ sin(s − b) sin(s − c) / (sin b sin c) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Stabil secara numerik ketika sudut A kecil (&lt; 90°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga sama sisi a = b = c = 60°: s = 90°, s − b = 30° ⇒ sin(A/2) = √(0,25 / 0,75) = 1/√3 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 5A (Definisi setengah keliling s dan rumus sin(A/2)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) menuju 5B (Rumus cos(A/2) dan tan(A/2)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada definisi setengah keliling s dan rumus sin(a/2): salah tanda atau satuan pada 's = (a + b + c)/2' maupun urutan langkah 'Stabil secara numerik ketika sudut A kecil (&lt;'.</p>

  </details>

  <details>
  <summary><h3>B. Rumus cos(A/2) dan tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan rumus cos(a/2) dan tan(a/2) berlandaskan cos(A/2) = √[ sin s sin(s − a) / (sin b sin c) ].</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))); Fokus 5B: Gunakan tan(A/2) agar stabil untuk semua sudut A ∈ (0°, 180°)!; Verifikasi: Pada a = b = c = 60° (s = 90°): tan(A/2) = √(0,25 / (1 · 0,5)) = 1/√2 ⇒ A/2 ≈ 35.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(A/2) = √[ sin s sin(s − a) / (sin b sin c) ]; tan(A/2) = √[ sin(s − b) sin(s − c) / (sin s sin(s − a)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tan(A/2) agar stabil untuk semua sudut A ∈ (0°, 180°)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan(A/2) = √(0,25 / (1 · 0,5)) = 1/√2 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 5B (Rumus cos(A/2) dan tan(A/2)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 5A (Definisi setengah keliling s dan rumus sin(A/2)) dan menyiapkan 5C (Rumus setengah sisi dari setengah jumlah sudut S) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada rumus cos(a/2) dan tan(a/2): salah tanda atau satuan pada 'cos(A/2) = √[ sin s sin(s − a) / (sin b sin c' maupun urutan langkah 'Gunakan tan(A/2) agar stabil untuk semua sudu'.</p>

  </details>

  <details>
  <summary><h3>C. Rumus setengah sisi dari setengah jumlah sudut S</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung rumus setengah sisi dari setengah jumlah sudut s berlandaskan S = (A + B + C)/2.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2; Fokus 5C: Karena 90° &lt; S &lt; 270°, cos S selalu negatif sehingga −cos S &gt; 0!; Verifikasi: Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = (A + B + C)/2; tan(a/2) = √[ −cos S cos(S − A) / (cos(S − B) cos(S − C)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena 90° &lt; S &lt; 270°, cos S selalu negatif sehingga −cos S &gt; 0!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/√2)(1/√2) / (1/2) ] = 1 ⇒ a/2 = 45° ⇒ a = 90°!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 5C (Rumus setengah sisi dari setengah jumlah sudut S), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 5B (Rumus cos(A/2) dan tan(A/2)) dan menyiapkan 5D (Hubungan dengan jari-jari lingkaran dalam r dan luar R_s) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada rumus setengah sisi dari setengah jumlah sudut s: salah tanda atau satuan pada 'S = (A + B + C)/2' maupun urutan langkah 'Karena 90° &lt; S &lt; 270°, cos S selalu negatif s'.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan dengan jari-jari lingkaran dalam r dan luar R_s</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan hubungan dengan jari-jari lingkaran dalam r dan luar r_s berlandaskan tan r = sin(s − a) tan(A/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s; Fokus 5D: Hitung r dan R_s langsung dari SSS atau AAA tanpa mencari titik pusat di R³; Verifikasi: Pada a = b = c = 60° (s = 90°): tan r = √(0,5³ / 1) = √0,125 ≈ 0,3536 ⇒ r ≈ 19,4.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan r = sin(s − a) tan(A/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r dan R_s langsung dari SSS atau AAA tanpa mencari titik pusat di R³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan r = √(0,5³ / 1) = √0,125 ≈ 0,3536 ⇒ r ≈ 19,47°!</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 5D (Hubungan dengan jari-jari lingkaran dalam r dan luar R_s), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 5C (Rumus setengah sisi dari setengah jumlah sudut S) dan menyiapkan 5E (Rumus L'Huilier untuk lebihan sferis E dari SSS) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada hubungan dengan jari-jari lingkaran dalam r dan luar r_s: salah tanda atau satuan pada 'tan r = sin(s − a) tan(A/2).' maupun urutan langkah 'Hitung r dan R_s langsung dari SSS atau AAA t'.</p>

  </details>

  <details>
  <summary><h3>E. Rumus L'Huilier untuk lebihan sferis E dari SSS</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi rumus l'huilier untuk lebihan sferis e dari sss berlandaskan tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!); Fokus 5E: Gunakan ketika ketiga sisi diketahui untuk langsung menghitung luas R²E tanpa mencari satu sudut pun!; Verifikasi: Pada segitiga tri-kuadranal (a = b = c = 90°, s = 135°): tan(s/2) = tan 67,5° = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/2) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketika ketiga sisi diketahui untuk langsung menghitung luas R²E tanpa mencari satu sudut pun!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (a = b = c = 90°, s = 135°): tan(s/2) = tan 67,5° = √2 + 1, tan((s−a)/2) = tan 22,5° = √2 − 1 ⇒ tan(E/4) = √[(√2+1)(√2−1)³] = √[(√2−1)²] = √2 − 1 = tan 22,5° ⇒ E = 90°!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 5E (Rumus L'Huilier untuk lebihan sferis E dari SSS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5 menuju Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada rumus l'huilier untuk lebihan sferis e dari sss: salah tanda atau satuan pada 'tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s ' maupun urutan langkah 'Gunakan ketika ketiga sisi diketahui untuk la'.</p>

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
  <p>Pembaca sanggup menganalisis serta menerapkan empat analogi napier berlandaskan tan((A+B)/2) = [cos((a−b)/2) / cos((a+b)/2)] cot(C/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan keempat persamaan tangen yang menghubungkan (A ± B)/2 dengan (a ± b)/2 dan C/2 atau c/2; Fokus 6A: Dua analogi lainnya diperoleh secara dual (tukar sisi ↔ sudut, ganti cot dengan tan); Verifikasi: Karena kedua persamaan ini memberi (A + B)/2 dan (A − B)/2 lewat arctan, nilai A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((A+B)/2) = [cos((a−b)/2) / cos((a+b)/2)] cot(C/2); tan((A−B)/2) = [sin((a−b)/2) / sin((a+b)/2)] cot(C/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua analogi lainnya diperoleh secara dual (tukar sisi ↔ sudut, ganti cot dengan tan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena kedua persamaan ini memberi (A + B)/2 dan (A − B)/2 lewat arctan, nilai A dan B langsung keluar secara tunggal!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 6A (Empat Analogi Napier), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) menuju 6B (Menyelesaikan SAS dengan Analogi Napier) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada empat analogi napier: salah tanda atau satuan pada 'tan((A+B)/2) = [cos((a−b)/2) / cos((a+b)/2)] ' maupun urutan langkah 'Dua analogi lainnya diperoleh secara dual (tu'.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan SAS dengan Analogi Napier</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung menyelesaikan sas dengan analogi napier berlandaskan Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → .</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil; Fokus 6B: Cek aturan kuadran (A + B)/2 mengikuti tanda cos((a + b)/2)!; Verifikasi: Untuk a = 70°, b = 50°, C = 60°: (a+b)/2 = 60°, (a−b)/2 = 10° ⇒ tan((A+B)/2) = (.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → hitung c dari analogi sisi atau hukum sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek aturan kuadran (A + B)/2 mengikuti tanda cos((a + b)/2)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 50°, C = 60°: (a+b)/2 = 60°, (a−b)/2 = 10° ⇒ tan((A+B)/2) = (cos 10°/cos 60°) cot 30° ≈ 3,411 ⇒ (A+B)/2 ≈ 73,66°!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 6B (Menyelesaikan SAS dengan Analogi Napier), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 6A (Empat Analogi Napier) dan menyiapkan 6C (Menyelesaikan ASA dengan Analogi Napier dual) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menyelesaikan sas dengan analogi napier: salah tanda atau satuan pada 'Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurang' maupun urutan langkah 'Cek aturan kuadran (A + B)/2 mengikuti tanda '.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan ASA dengan Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan menyelesaikan asa dengan analogi napier dual berlandaskan tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b); Fokus 6C: Periksa tanda cos((A+B)/2) untuk menentukan apakah (a+b)/2 lancip atau tumpul; Verifikasi: Sangat penting ketika kedua sudut B dan A jumlahnya &gt; 180° sehingga cos((A+B)/2).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda cos((A+B)/2) untuk menentukan apakah (a+b)/2 lancip atau tumpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sangat penting ketika kedua sudut B dan A jumlahnya &gt; 180° sehingga cos((A+B)/2) negatif!</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 6C (Menyelesaikan ASA dengan Analogi Napier dual), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 6B (Menyelesaikan SAS dengan Analogi Napier) dan menyiapkan 6D (Empat Persamaan Delambre (Gauss)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menyelesaikan asa dengan analogi napier dual: salah tanda atau satuan pada 'tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] ta' maupun urutan langkah 'Periksa tanda cos((A+B)/2) untuk menentukan a'.</p>

  </details>

  <details>
  <summary><h3>D. Empat Persamaan Delambre (Gauss)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi empat persamaan delambre (gauss) berlandaskan sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi; Fokus 6D: Membagi dua persamaan Delambre secara langsung menghasilkan keempat Analogi Napier!; Verifikasi: Uji pada segitiga tri-kuadranal: sin 90° / cos 45° = 1/(1/√2) = √2; cos 0° / cos.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Membagi dua persamaan Delambre secara langsung menghasilkan keempat Analogi Napier!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: sin 90° / cos 45° = 1/(1/√2) = √2; cos 0° / cos 45° = √2 — cocok tepat!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 6D (Empat Persamaan Delambre (Gauss)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 6C (Menyelesaikan ASA dengan Analogi Napier dual) dan menyiapkan 6E (Contoh perbandingan Analogi Napier vs Hukum Kosinus) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada empat persamaan delambre (gauss): salah tanda atau satuan pada 'sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(' maupun urutan langkah 'Membagi dua persamaan Delambre secara langsun'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perbandingan Analogi Napier vs Hukum Kosinus</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji contoh perbandingan analogi napier vs hukum kosinus berlandaskan Hukum kosinus mengalami pembatalan digit pada cos a − cos b cos c.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°; Fokus 6E: Analogi Napier mempertahankan presisi penuh untuk sudut A dan B; Verifikasi: Pada segitiga kecil/sempit, pilih Analogi Napier atau rumus setengah sudut.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kosinus mengalami pembatalan digit pada cos a − cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analogi Napier mempertahankan presisi penuh untuk sudut A dan B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga kecil/sempit, pilih Analogi Napier atau rumus setengah sudut.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 6E (Contoh perbandingan Analogi Napier vs Hukum Kosinus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 6 menuju Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada contoh perbandingan analogi napier vs hukum kosinus: salah tanda atau satuan pada 'Hukum kosinus mengalami pembatalan digit pada' maupun urutan langkah 'Analogi Napier mempertahankan presisi penuh u'.</p>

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
  <p>Pembaca sanggup menurunkan dan menghitung uji validitas sss sebelum menghitung berlandaskan Syarat perlu dan cukup eksistensi solusi tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 &lt; a, b, c &lt; 180°, a + b &gt; c, dan a + b + c &lt; 360°; Fokus 7A: Tolak langsung jika keliling ≥ 360° atau ada satu sisi ≥ jumlah dua lainnya; Verifikasi: Sisi (100°, 110°, 160°): keliling = 370° &gt; 360° ⇒ TIDAK ADA SEGITIGA!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu dan cukup eksistensi solusi tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak langsung jika keliling ≥ 360° atau ada satu sisi ≥ jumlah dua lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisi (100°, 110°, 160°): keliling = 370° &gt; 360° ⇒ TIDAK ADA SEGITIGA!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 7A (Uji validitas SSS sebelum menghitung), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) menuju 7B (Menghitung ketiga sudut memakai hukum kosinus) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada uji validitas sss sebelum menghitung: salah tanda atau satuan pada 'Syarat perlu dan cukup eksistensi solusi tung' maupun urutan langkah 'Tolak langsung jika keliling ≥ 360° atau ada '.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sudut memakai hukum kosinus</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan menghitung ketiga sudut memakai hukum kosinus berlandaskan Tiga perhitungan independen.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C; Fokus 7B: Simpan minimal 6 angka di belakang koma di langkah antara; Verifikasi: Untuk a = 70°, b = 60°, c = 50°: cos A = (0,3420 − 0,5·0,6428)/(0,8660·0,7660) ≈.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga perhitungan independen; nol ambiguitas kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan minimal 6 angka di belakang koma di langkah antara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: cos A = (0,3420 − 0,5·0,6428)/(0,8660·0,7660) ≈ 0,0311 ⇒ A ≈ 88,22°.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 7B (Menghitung ketiga sudut memakai hukum kosinus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 7A (Uji validitas SSS sebelum menghitung) dan menyiapkan 7C (Menghitung ketiga sudut memakai rumus tan(A/2)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung ketiga sudut memakai hukum kosinus: salah tanda atau satuan pada 'Tiga perhitungan independen' maupun urutan langkah 'Simpan minimal 6 angka di belakang koma di la'.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung ketiga sudut memakai rumus tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi menghitung ketiga sudut memakai rumus tan(a/2) berlandaskan Hitung s = (a+b+c)/2 terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil; Fokus 7C: Bandingkan akurasi dengan hukum kosinus untuk sisi &lt; 5°; Verifikasi: Untuk a = 70°, b = 60°, c = 50°: s = 90°, s−a = 20°, s−b = 30°, s−c = 40° ⇒ tan(.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung s = (a+b+c)/2 terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan akurasi dengan hukum kosinus untuk sisi &lt; 5°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: s = 90°, s−a = 20°, s−b = 30°, s−c = 40° ⇒ tan(A/2) = √[(0,5·0,6428)/(1·0,3420)] ≈ 0,9694 ⇒ A ≈ 88,22°!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 7C (Menghitung ketiga sudut memakai rumus tan(A/2)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 7B (Menghitung ketiga sudut memakai hukum kosinus) dan menyiapkan 7D (Verifikasi residu hukum sinus dan lebihan sferis) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung ketiga sudut memakai rumus tan(a/2): salah tanda atau satuan pada 'Hitung s = (a+b+c)/2 terlebih dahulu.' maupun urutan langkah 'Bandingkan akurasi dengan hukum kosinus untuk'.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan lebihan sferis</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C &gt; 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji verifikasi residu hukum sinus dan lebihan sferis berlandaskan Cek juga E lewat rumus L'Huilier.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C &gt; 180°; Fokus 7D: Bila |k_i − k_j| &lt; 0,0005, perhitungan sah; Verifikasi: Pada (70°, 60°, 50°): didapat A ≈ 88,22°, B ≈ 66,34°, C ≈ 52,70° ⇒ E = 27,26° &gt; .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek juga E lewat rumus L'Huilier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila |k_i − k_j| &lt; 0,0005, perhitungan sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (70°, 60°, 50°): didapat A ≈ 88,22°, B ≈ 66,34°, C ≈ 52,70° ⇒ E = 27,26° &gt; 0!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 7D (Verifikasi residu hukum sinus dan lebihan sferis), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 7C (Menghitung ketiga sudut memakai rumus tan(A/2)) dan menyiapkan 7E (Latihan SSS penuh dengan angka nyata) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada verifikasi residu hukum sinus dan lebihan sferis: salah tanda atau satuan pada 'Cek juga E lewat rumus L'Huilier.' maupun urutan langkah 'Bila |k_i − k_j| &lt; 0,0005, perhitungan sah.'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan SSS penuh dengan angka nyata</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan latihan sss penuh dengan angka nyata berlandaskan Hitung A, B, C, E, dan Luas = 100 E_rad.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm; Fokus 7E: Cek keliling = 190° &lt; 360° dan 65 + 45 = 110 &gt; 80 (valid!); Verifikasi: Tampilkan semua tiga sudut dengan akurasi 0,01° beserta verifikasi rasio sinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung A, B, C, E, dan Luas = 100 E_rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keliling = 190° &lt; 360° dan 65 + 45 = 110 &gt; 80 (valid!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tampilkan semua tiga sudut dengan akurasi 0,01° beserta verifikasi rasio sinus.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 7E (Latihan SSS penuh dengan angka nyata), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 7 menuju Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada latihan sss penuh dengan angka nyata: salah tanda atau satuan pada 'Hitung A, B, C, E, dan Luas = 100 E_rad.' maupun urutan langkah 'Cek keliling = 190° &lt; 360° dan 65 + 45 = 110 '.</p>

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
  <p>Pembaca sanggup membuktikan lalu membedakan uji validitas aaa sebelum menghitung berlandaskan Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 &lt; A, B, C &lt; 180°, 180° &lt; A + B + C &lt; 540°, dan A + B − C &lt; 180°; Fokus 8A: Tolak segera jika E ≤ 0 atau salah satu sudut melampaui selisih/jumlah lainnya; Verifikasi: Sudut (80°, 70°, 20°) gagal karena total = 170° &lt; 180° (E negatif!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak segera jika E ≤ 0 atau salah satu sudut melampaui selisih/jumlah lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sudut (80°, 70°, 20°) gagal karena total = 170° &lt; 180° (E negatif!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 8A (Uji validitas AAA sebelum menghitung), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) menuju 8B (Menghitung ketiga sisi memakai hukum kosinus sudut) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada uji validitas aaa sebelum menghitung: salah tanda atau satuan pada 'Tiga syarat ketidaksamaan sudut (dual dari SS' maupun urutan langkah 'Tolak segera jika E ≤ 0 atau salah satu sudut'.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sisi memakai hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi menghitung ketiga sisi memakai hukum kosinus sudut berlandaskan Solusi selalu tunggal dan bebas ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c; Fokus 8B: Hati-hati pada tanda + di pembilang!; Verifikasi: Untuk A = 100°, B = 90°, C = 80°: cos a = (−0,1736 + 0)/(1·0,9848) = −0,1763 ⇒ a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi selalu tunggal dan bebas ambiguitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati pada tanda + di pembilang!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 100°, B = 90°, C = 80°: cos a = (−0,1736 + 0)/(1·0,9848) = −0,1763 ⇒ a ≈ 100,15°.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 8B (Menghitung ketiga sisi memakai hukum kosinus sudut), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 8A (Uji validitas AAA sebelum menghitung) dan menyiapkan 8C (Metode alternatif lewat segitiga kutub → SSS) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung ketiga sisi memakai hukum kosinus sudut: salah tanda atau satuan pada 'Solusi selalu tunggal dan bebas ambiguitas.' maupun urutan langkah 'Hati-hati pada tanda + di pembilang!'.</p>

  </details>

  <details>
  <summary><h3>C. Metode alternatif lewat segitiga kutub → SSS</h3></summary>

  <p><strong>Catatan:</strong> Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji metode alternatif lewat segitiga kutub → sss berlandaskan a' = 180°−A, b' = 180°−B, c' = 180°−C.</p>

  <h4>Poin bahasan</h4>
  <p>Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik; Fokus 8C: Berguna jika kalkulator/program sudah memiliki fungsi SSS; Verifikasi: Untuk (100°, 90°, 80°), sisi kutubnya adalah (80°, 90°, 100°) — sangat mudah dic.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = 180°−A, b' = 180°−B, c' = 180°−C; akhir: a = 180° − A'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berguna jika kalkulator/program sudah memiliki fungsi SSS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (100°, 90°, 80°), sisi kutubnya adalah (80°, 90°, 100°) — sangat mudah dicek!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 8C (Metode alternatif lewat segitiga kutub → SSS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 8B (Menghitung ketiga sisi memakai hukum kosinus sudut) dan menyiapkan 8D (Verifikasi residu hukum sinus dan keliling) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada metode alternatif lewat segitiga kutub → sss: salah tanda atau satuan pada 'a' = 180°−A, b' = 180°−B, c' = 180°−C' maupun urutan langkah 'Berguna jika kalkulator/program sudah memilik'.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan keliling</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 &lt; a + b + c &lt; 360° dan rasio sin a/sin A sama untuk ketiganya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan verifikasi residu hukum sinus dan keliling berlandaskan Cek pula pertidaksamaan a + b &gt; c.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 &lt; a + b + c &lt; 360° dan rasio sin a/sin A sama untuk ketiganya; Fokus 8D: Perhatikan bahwa luas sudah langsung diketahui dari A + B + C − 180° tanpa mencari sisi!; Verifikasi: Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek pula pertidaksamaan a + b &gt; c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa luas sudah langsung diketahui dari A + B + C − 180° tanpa mencari sisi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 8D (Verifikasi residu hukum sinus dan keliling), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 8C (Metode alternatif lewat segitiga kutub → SSS) dan menyiapkan 8E (Latihan AAA dengan satu sudut tumpul) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada verifikasi residu hukum sinus dan keliling: salah tanda atau satuan pada 'Cek pula pertidaksamaan a + b &gt; c.' maupun urutan langkah 'Perhatikan bahwa luas sudah langsung diketahu'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAA dengan satu sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung latihan aaa dengan satu sudut tumpul berlandaskan Total = 270° ∈ (180°, 540°).</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c); Fokus 8E: Hitung dengan hukum kosinus sudut dan verifikasi dengan rasio sinus; Verifikasi: Pastikan sisi terpanjang berhadapan dengan sudut terbesar A = 110°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total = 270° ∈ (180°, 540°); 110 + 85 − 75 = 120° &lt; 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan hukum kosinus sudut dan verifikasi dengan rasio sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan sisi terpanjang berhadapan dengan sudut terbesar A = 110°.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 8E (Latihan AAA dengan satu sudut tumpul), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8 menuju Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada latihan aaa dengan satu sudut tumpul: salah tanda atau satuan pada 'Total = 270° ∈ (180°, 540°)' maupun urutan langkah 'Hitung dengan hukum kosinus sudut dan verifik'.</p>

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
  <p>Pembaca sanggup mengevaluasi dan memverifikasi alur sas: hukum kosinus → formula empat bagian/napier berlandaskan SAS selalu memiliki tepat satu solusi valid untuk b, c, A ∈ (0°, .</p>

  <h4>Poin bahasan</h4>
  <p>Dari (b, c, A): hitung a dengan hukum kosinus sisi, lalu hitung B dan C memakai hukum kosinus atau Analogi Napier; Fokus 9A: Hindari memakai hukum sinus mentah untuk sudut B jika berisiko tumpul!; Verifikasi: Untuk b = 70°, c = 50°, A = 60°: cos a = 0,3420·0,6428 + 0,9397·0,7660·0,5 ≈ 0,5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SAS selalu memiliki tepat satu solusi valid untuk b, c, A ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari memakai hukum sinus mentah untuk sudut B jika berisiko tumpul!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 70°, c = 50°, A = 60°: cos a = 0,3420·0,6428 + 0,9397·0,7660·0,5 ≈ 0,5797 ⇒ a ≈ 54,57°.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 9A (Alur SAS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) menuju 9B (Menghindari jebakan sudut tumpul pada SAS) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada alur sas: salah tanda atau satuan pada 'SAS selalu memiliki tepat satu solusi valid u' maupun urutan langkah 'Hindari memakai hukum sinus mentah untuk sudu'.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari jebakan sudut tumpul pada SAS</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji menghindari jebakan sudut tumpul pada sas berlandaskan Selalu cari sudut terbesar (di hadapan sisi terbesar) memakai huk.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul; Fokus 9B: Hukum sinus aman hanya untuk sudut di hadapan sisi bukan terpanjang (selalu lancip!); Verifikasi: Jika diperoleh a = 54,57°, b = 70°, c = 50°, maka B adalah sudut terbesar dan wa.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu cari sudut terbesar (di hadapan sisi terbesar) memakai hukum kosinus!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum sinus aman hanya untuk sudut di hadapan sisi bukan terpanjang (selalu lancip!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh a = 54,57°, b = 70°, c = 50°, maka B adalah sudut terbesar dan wajib dihitung via cos B.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 9B (Menghindari jebakan sudut tumpul pada SAS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 9A (Alur SAS: hukum kosinus → formula empat bagian/Napier) dan menyiapkan 9C (Alur ASA: hukum kosinus sudut → Analogi Napier dual) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghindari jebakan sudut tumpul pada sas: salah tanda atau satuan pada 'Selalu cari sudut terbesar (di hadapan sisi t' maupun urutan langkah 'Hukum sinus aman hanya untuk sudut di hadapan'.</p>

  </details>

  <details>
  <summary><h3>C. Alur ASA: hukum kosinus sudut → Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan alur asa: hukum kosinus sudut → analogi napier dual berlandaskan ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, .</p>

  <h4>Poin bahasan</h4>
  <p>Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus; Fokus 9C: Gunakan dualitas SAS via segitiga kutub bila diinginkan; Verifikasi: Untuk B = 75°, C = 60°, a = 80°: cos A = −0,2588·0,5 + 0,9659·0,8660·0,1736 ≈ 0,.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dualitas SAS via segitiga kutub bila diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 75°, C = 60°, a = 80°: cos A = −0,2588·0,5 + 0,9659·0,8660·0,1736 ≈ 0,0158 ⇒ A ≈ 89,09°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 9C (Alur ASA), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 9B (Menghindari jebakan sudut tumpul pada SAS) dan menyiapkan 9D (Dualisasi penuh antara SAS dan ASA) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada alur asa: salah tanda atau satuan pada 'ASA selalu memiliki tepat satu solusi valid u' maupun urutan langkah 'Gunakan dualitas SAS via segitiga kutub bila '.</p>

  </details>

  <details>
  <summary><h3>D. Dualisasi penuh antara SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung dualisasi penuh antara sas dan asa berlandaskan ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub; Fokus 9D: Suplemenkan balik hasil akhir; Verifikasi: Ini memangkas setengah jumlah kode pemecah segitiga sferis!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suplemenkan balik hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ini memangkas setengah jumlah kode pemecah segitiga sferis!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 9D (Dualisasi penuh antara SAS dan ASA), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 9C (Alur ASA: hukum kosinus sudut → Analogi Napier dual) dan menyiapkan 9E (Latihan terpadu SAS dan ASA) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada dualisasi penuh antara sas dan asa: salah tanda atau satuan pada 'ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).' maupun urutan langkah 'Suplemenkan balik hasil akhir.'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan latihan terpadu sas dan asa berlandaskan Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap; Fokus 9E: Laporkan juga lebihan sferis E; Verifikasi: Pastikan selisih rasio sinus antar sisi kurang dari 0,0005.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan juga lebihan sferis E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan selisih rasio sinus antar sisi kurang dari 0,0005.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 9E (Latihan terpadu SAS dan ASA), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 9 menuju Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada latihan terpadu sas dan asa: salah tanda atau satuan pada 'Cek sin a/sin A = sin b/sin B = sin c/sin C.' maupun urutan langkah 'Laporkan juga lebihan sferis E.'.</p>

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
  <p>Pembaca sanggup merumuskan dan menguji mencari kandidat sudut b dari hukum sinus berlandaskan B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1 (tumpul).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sin B = sin b sin A / sin a dan membagi analisis menjadi sin B &gt; 1, sin B = 1, dan sin B &lt; 1; Fokus 10A: Jika k &gt; 1, langsung simpulkan 0 solusi!; Verifikasi: Untuk a = 40°, b = 50°, A = 35°: sin B = 0,7660·0,5736 / 0,6428 ≈ 0,6835 ⇒ B_1 ≈.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1 (tumpul).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika k &gt; 1, langsung simpulkan 0 solusi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 50°, A = 35°: sin B = 0,7660·0,5736 / 0,6428 ≈ 0,6835 ⇒ B_1 ≈ 43,12° dan B_2 ≈ 136,88°.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 10A (Mencari kandidat sudut B dari hukum sinus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) menuju 10B (Aturan uji validitas untuk B_1 dan B_2) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari kandidat sudut b dari hukum sinus: salah tanda atau satuan pada 'B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1' maupun urutan langkah 'Jika k &gt; 1, langsung simpulkan 0 solusi!'.</p>

  </details>

  <details>
  <summary><h3>B. Aturan uji validitas untuk B_1 dan B_2</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan aturan uji validitas untuk b_1 dan b_2 berlandaskan Syarat sah: (a − b)(A − B_i) &gt; 0 (atau keduanya nol).</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!; Fokus 10B: Ini langsung berasal dari sifat a &gt; b ⇔ A &gt; B (Bab 8D Buku 20); Verifikasi: Pada contoh (a = 40°, b = 50°, A = 35°): karena a &lt; b (40° &lt; 50°), wajib A &lt; B! .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: (a − b)(A − B_i) &gt; 0 (atau keduanya nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini langsung berasal dari sifat a &gt; b ⇔ A &gt; B (Bab 8D Buku 20).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh (a = 40°, b = 50°, A = 35°): karena a &lt; b (40° &lt; 50°), wajib A &lt; B! Cek B_1: 35° &lt; 43,12° (SAH!). Cek B_2: 35° &lt; 136,88° (SAH!). Jadi ADA 2 SOLUSI!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 10B (Aturan uji validitas untuk B_1 dan B_2), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 10A (Mencari kandidat sudut B dari hukum sinus) dan menyiapkan 10C (Mencari sisi c dan sudut C untuk masing-masing cabang) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada aturan uji validitas untuk b_1 dan b_2: salah tanda atau satuan pada 'Syarat sah: (a − b)(A − B_i) &gt; 0 (atau keduan' maupun urutan langkah 'Ini langsung berasal dari sifat a &gt; b ⇔ A &gt; B'.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi c dan sudut C untuk masing-masing cabang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung mencari sisi c dan sudut c untuk masing-masing cabang berlandaskan tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan((a−b)/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji; Fokus 10C: Hitung terpisah untuk cabang 1 (B_1) dan cabang 2 (B_2); Verifikasi: Selalu cek apakah c ∈ (0°, 180°) dan C ∈ (0°, 180°) pada kedua cabang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan((a−b)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terpisah untuk cabang 1 (B_1) dan cabang 2 (B_2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selalu cek apakah c ∈ (0°, 180°) dan C ∈ (0°, 180°) pada kedua cabang.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 10C (Mencari sisi c dan sudut C untuk masing-masing cabang), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 10B (Aturan uji validitas untuk B_1 dan B_2) dan menyiapkan 10D (Kondisi khusus 1 solusi dan 0 solusi) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari sisi c dan sudut c untuk masing-masing cabang: salah tanda atau satuan pada 'tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan(' maupun urutan langkah 'Hitung terpisah untuk cabang 1 (B_1) dan caba'.</p>

  </details>

  <details>
  <summary><h3>D. Kondisi khusus 1 solusi dan 0 solusi</h3></summary>

  <p><strong>Catatan:</strong> Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan kondisi khusus 1 solusi dan 0 solusi berlandaskan Jika hanya satu dari B_1, B_2 lolos (a − b)(A − B_i) &gt; 0 ⇒ tepat .</p>

  <h4>Poin bahasan</h4>
  <p>Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b; Fokus 10D: Hati-hati bila a = 90° atau b = 90° (uji khusus); Verifikasi: Untuk a = 60°, b = 50°, A = 70°: karena a &gt; b, wajib B &lt; A = 70°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya satu dari B_1, B_2 lolos (a − b)(A − B_i) &gt; 0 ⇒ tepat 1 solusi; jika keduanya gagal ⇒ 0 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati bila a = 90° atau b = 90° (uji khusus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 60°, b = 50°, A = 70°: karena a &gt; b, wajib B &lt; A = 70°. Kandidat lancip B_1 ≈ 55,6° (SAH!), kandidat tumpul B_2 ≈ 124,4° (GAGAL karena &gt; 70°!) ⇒ tepat 1 solusi!</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 10D (Kondisi khusus 1 solusi dan 0 solusi), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 10C (Mencari sisi c dan sudut C untuk masing-masing cabang) dan menyiapkan 10E (Gambaran geometris perpotongan busur lingkaran kecil) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada kondisi khusus 1 solusi dan 0 solusi: salah tanda atau satuan pada 'Jika hanya satu dari B_1, B_2 lolos (a − b)(A' maupun urutan langkah 'Hati-hati bila a = 90° atau b = 90° (uji khus'.</p>

  </details>

  <details>
  <summary><h3>E. Gambaran geometris perpotongan busur lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi gambaran geometris perpotongan busur lingkaran kecil berlandaskan Titik potong harus berada pada sisi depan sinar AB (0 &lt; c &lt; 180°).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik; Fokus 10E: Visualisasi ini persis analog dengan kasus SSA segitiga datar — bedanya pada bola bisa juga terjadi karena lengkungan tutup 180°; Verifikasi: Jika salah satu titik potong jatuh pada sisi perpanjangan ≥ 180°, kandidat terse.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong harus berada pada sisi depan sinar AB (0 &lt; c &lt; 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Visualisasi ini persis analog dengan kasus SSA segitiga datar — bedanya pada bola bisa juga terjadi karena lengkungan tutup 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika salah satu titik potong jatuh pada sisi perpanjangan ≥ 180°, kandidat tersebut ditolak.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 10E (Gambaran geometris perpotongan busur lingkaran kecil), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 10 menuju Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada gambaran geometris perpotongan busur lingkaran kecil: salah tanda atau satuan pada 'Titik potong harus berada pada sisi depan sin' maupun urutan langkah 'Visualisasi ini persis analog dengan kasus SS'.</p>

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
  <p>Pembaca sanggup menganalisis serta menerapkan reduksi aas menjadi ssa pada segitiga kutub berlandaskan a' = π − A, b' = π − B, A' = π − a.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa AAS(A, B, a) tepat ekuivalen dengan SSA(a', b', A') pada segitiga kutub; Fokus 11A: Selesaikan SSA kutub (Bab 10) lalu suplemenkan balik setiap solusi valid; Verifikasi: Dengan metode ini, tidak diperlukan hafalan uji baru untuk AAS!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = π − A, b' = π − B, A' = π − a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan SSA kutub (Bab 10) lalu suplemenkan balik setiap solusi valid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan metode ini, tidak diperlukan hafalan uji baru untuk AAS!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 11A (Reduksi AAS menjadi SSA pada segitiga kutub), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) menuju 11B (Mencari kandidat sisi b dari hukum sinus) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada reduksi aas menjadi ssa pada segitiga kutub: salah tanda atau satuan pada 'a' = π − A, b' = π − B, A' = π − a.' maupun urutan langkah 'Selesaikan SSA kutub (Bab 10) lalu suplemenka'.</p>

  </details>

  <details>
  <summary><h3>B. Mencari kandidat sisi b dari hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) &gt; 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung mencari kandidat sisi b dari hukum sinus berlandaskan b_1 = arcsin(k), b_2 = 180° − b_1.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) &gt; 0; Fokus 11B: Jika k &gt; 1 ⇒ 0 solusi; Verifikasi: Untuk A = 50°, B = 65°, a = 40°: sin b = sin 40° sin 65° / sin 50° ≈ 0,7605 ⇒ b_.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b_1 = arcsin(k), b_2 = 180° − b_1; sah ⇔ (A − B)(a − b_i) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika k &gt; 1 ⇒ 0 solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 50°, B = 65°, a = 40°: sin b = sin 40° sin 65° / sin 50° ≈ 0,7605 ⇒ b_1 ≈ 49,51°, b_2 ≈ 130,49°. Karena A &lt; B, wajib a &lt; b: keduanya &gt; 40° ⇒ 2 solusi!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 11B (Mencari kandidat sisi b dari hukum sinus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 11A (Reduksi AAS menjadi SSA pada segitiga kutub) dan menyiapkan 11C (Menghitung sisi c dan sudut C pada tiap cabang valid) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mencari kandidat sisi b dari hukum sinus: salah tanda atau satuan pada 'b_1 = arcsin(k), b_2 = 180° − b_1' maupun urutan langkah 'Jika k &gt; 1 ⇒ 0 solusi.'.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung sisi c dan sudut C pada tiap cabang valid</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan menghitung sisi c dan sudut c pada tiap cabang valid berlandaskan tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i; Fokus 11C: Periksa bahwa C_i &gt; 0° dan E_i &gt; 0°; Verifikasi: Pastikan kedua cabang diperiksa ulang menggunakan hukum sinus dan hukum kosinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa C_i &gt; 0° dan E_i &gt; 0°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan kedua cabang diperiksa ulang menggunakan hukum sinus dan hukum kosinus.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 11C (Menghitung sisi c dan sudut C pada tiap cabang valid), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 11B (Mencari kandidat sisi b dari hukum sinus) dan menyiapkan 11D (Perbedaan penting dengan AAS bidang datar) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung sisi c dan sudut c pada tiap cabang valid: salah tanda atau satuan pada 'tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot(' maupun urutan langkah 'Periksa bahwa C_i &gt; 0° dan E_i &gt; 0°.'.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan penting dengan AAS bidang datar</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi perbedaan penting dengan aas bidang datar berlandaskan Datar: AAS tunggal. Sferis: AAS bisa 0, 1, atau 2 solusi!.</p>

  <h4>Poin bahasan</h4>
  <p>Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!; Fokus 11D: Jangan pernah menganggap dua sudut langsung menentukan sudut ketiga di bola; Verifikasi: Ini adalah salah satu kejutan paling khas dalam trigonometri sferis dibanding tr.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Datar: AAS tunggal. Sferis: AAS bisa 0, 1, atau 2 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menganggap dua sudut langsung menentukan sudut ketiga di bola.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ini adalah salah satu kejutan paling khas dalam trigonometri sferis dibanding trigonometri datar.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 11D (Perbedaan penting dengan AAS bidang datar), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 11C (Menghitung sisi c dan sudut C pada tiap cabang valid) dan menyiapkan 11E (Latihan AAS lengkap) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada perbedaan penting dengan aas bidang datar: salah tanda atau satuan pada 'Datar: AAS tunggal. Sferis: AAS bisa 0, 1, at' maupun urutan langkah 'Jangan pernah menganggap dua sudut langsung m'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAS lengkap</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji latihan aas lengkap berlandaskan Verifikasi syarat (A − B)(a − b_i) &gt; 0 dan hitung rasio sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS; Fokus 11E: Hitung luas kedua solusi bila ada 2 cabang; Verifikasi: Laporkan seluruh nilai sampai 0,01°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi syarat (A − B)(a − b_i) &gt; 0 dan hitung rasio sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas kedua solusi bila ada 2 cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporkan seluruh nilai sampai 0,01°.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 11E (Latihan AAS lengkap), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11 menuju Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada latihan aas lengkap: salah tanda atau satuan pada 'Verifikasi syarat (A − B)(a − b_i) &gt; 0 dan hi' maupun urutan langkah 'Hitung luas kedua solusi bila ada 2 cabang.'.</p>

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
  <p>Pembaca sanggup menurunkan dan menghitung tabel matriks 6 kasus: jumlah solusi dan rumus utama berlandaskan 4 kasus selalu tunggal (SSS, AAA, SAS, ASA) dan 2 kasus ambigu (S.</p>

  <h4>Poin bahasan</h4>
  <p>Merangkum dalam satu tabel: input, jumlah solusi, langkah 1, langkah 2, dan potensi ambiguitas; Fokus 12A: Gunakan tabel ini sebagai halaman referensi cepat saat memecahkan soal; Verifikasi: Perhatikan pasangan dualitas sempurna: (SSS ↔ AAA), (SAS ↔ ASA), (SSA ↔ AAS)!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>4 kasus selalu tunggal (SSS, AAA, SAS, ASA) dan 2 kasus ambigu (SSA, AAS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini sebagai halaman referensi cepat saat memecahkan soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perhatikan pasangan dualitas sempurna: (SSS ↔ AAA), (SAS ↔ ASA), (SSA ↔ AAS)!</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 12A (Tabel matriks 6 kasus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) menuju 12B (Diagram alur pemilihan rumus berdasarkan ukuran sudut) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada tabel matriks 6 kasus: salah tanda atau satuan pada '4 kasus selalu tunggal (SSS, AAA, SAS, ASA) d' maupun urutan langkah 'Gunakan tabel ini sebagai halaman referensi c'.</p>

  </details>

  <details>
  <summary><h3>B. Diagram alur pemilihan rumus berdasarkan ukuran sudut</h3></summary>

  <p><strong>Catatan:</strong> Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan diagram alur pemilihan rumus berdasarkan ukuran sudut berlandaskan Sudut normal (10°–170°) → hukum kosinus/sinus. Sudut sangat kecil.</p>

  <h4>Poin bahasan</h4>
  <p>Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem); Fokus 12B: Selalu hindari pembatalan angka desimal; Verifikasi: Pada segitiga navigasi jarak pendek (&lt; 100 km), beralihlah ke rumus setengah sud.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut normal (10°–170°) → hukum kosinus/sinus. Sudut sangat kecil (&lt; 5°) → setengah sudut / haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hindari pembatalan angka desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga navigasi jarak pendek (&lt; 100 km), beralihlah ke rumus setengah sudut atau haversine (Buku 23).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 12B (Diagram alur pemilihan rumus berdasarkan ukuran sudut), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 12A (Tabel matriks 6 kasus: jumlah solusi dan rumus utama) dan menyiapkan 12C (Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada diagram alur pemilihan rumus berdasarkan ukuran sudut: salah tanda atau satuan pada 'Sudut normal (10°–170°) → hukum kosinus/sinus' maupun urutan langkah 'Selalu hindari pembatalan angka desimal.'.</p>

  </details>

  <details>
  <summary><h3>C. Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga</h3></summary>

  <p><strong>Catatan:</strong> Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut &gt; 180°, (3) konsistensi rasio hukum sinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi protokol verifikasi 3 tahap sesudah menyelesaikan segitiga berlandaskan Tiga cek ini menangkap &gt; 95% kesalahan hitung tanda atau kuadran.</p>

  <h4>Poin bahasan</h4>
  <p>Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut &gt; 180°, (3) konsistensi rasio hukum sinus; Fokus 12C: Jangan pernah menyerahkan jawaban akhir tanpa menjalankan ketiga cek; Verifikasi: Bila cek ketiga gagal, segera periksa kembali tanda cos/arccos pada langkah pert.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga cek ini menangkap &gt; 95% kesalahan hitung tanda atau kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menyerahkan jawaban akhir tanpa menjalankan ketiga cek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila cek ketiga gagal, segera periksa kembali tanda cos/arccos pada langkah pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 12C (Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 12B (Diagram alur pemilihan rumus berdasarkan ukuran sudut) dan menyiapkan 12D (Menangani kasus degenerat atau siku-siku yang muncul di tengah) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada protokol verifikasi 3 tahap sesudah menyelesaikan segitiga: salah tanda atau satuan pada 'Tiga cek ini menangkap &gt; 95% kesalahan hitung' maupun urutan langkah 'Jangan pernah menyerahkan jawaban akhir tanpa'.</p>

  </details>

  <details>
  <summary><h3>D. Menangani kasus degenerat atau siku-siku yang muncul di tengah</h3></summary>

  <p><strong>Catatan:</strong> Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji menangani kasus degenerat atau siku-siku yang muncul di tengah berlandaskan Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan leb.</p>

  <h4>Poin bahasan</h4>
  <p>Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21; Fokus 12D: Periksa tanda 90° sejak awal membaca soal; Verifikasi: Mencoba memakai tan(c/2) ketika suatu penyebut mendekati 0 dapat diatasi dengan .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan lebih jernih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda 90° sejak awal membaca soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencoba memakai tan(c/2) ketika suatu penyebut mendekati 0 dapat diatasi dengan beralih ke bentuk kosinus.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 12D (Menangani kasus degenerat atau siku-siku yang muncul di tengah), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 12C (Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga) dan menyiapkan 12E (Latihan klasifikasi cepat 6 konfigurasi) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menangani kasus degenerat atau siku-siku yang muncul di tengah: salah tanda atau satuan pada 'Rumus oblik tetap benar di 90°, tetapi Napier' maupun urutan langkah 'Periksa tanda 90° sejak awal membaca soal.'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan klasifikasi cepat 6 konfigurasi</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan latihan klasifikasi cepat 6 konfigurasi berlandaskan Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Poin bahasan</h4>
  <p>Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda; Fokus 12E: Tandai secara tegas mana yang memiliki risiko 2 solusi; Verifikasi: Memilih urutan kerja yang benar menghemat separuh waktu pengerjaan ujian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara tegas mana yang memiliki risiko 2 solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memilih urutan kerja yang benar menghemat separuh waktu pengerjaan ujian.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 12E (Latihan klasifikasi cepat 6 konfigurasi), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 12 menuju Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada latihan klasifikasi cepat 6 konfigurasi: salah tanda atau satuan pada 'Fokus pada ketepatan memilih strategi sebelum' maupun urutan langkah 'Tandai secara tegas mana yang memiliki risiko'.</p>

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
  <p>Pembaca sanggup membuktikan lalu membedakan menerjemahkan dua kota menjadi konfigurasi sas berlandaskan cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan dua kota A(φ_A, λ_A) dan B(φ_B, λ_B) ke sisi b = 90° − φ_A, c = 90° − φ_B, dan sudut apit Δλ = |λ_A − λ_B|; Fokus 13A: Rumus ini adalah terjemahan langsung hukum kosinus sisi Bab 1A karena cos(90°−φ) = sin φ dan sin(90°−φ) = cos φ!; Verifikasi: Untuk A(0°, 0°) dan B(0°, 90°T): cos d = 0 + 1·1·0 = 0 ⇒ d = 90° = 5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ini adalah terjemahan langsung hukum kosinus sisi Bab 1A karena cos(90°−φ) = sin φ dan sin(90°−φ) = cos φ!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(0°, 0°) dan B(0°, 90°T): cos d = 0 + 1·1·0 = 0 ⇒ d = 90° = 5.400 mil laut ≈ 10.008 km!</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 13A (Menerjemahkan dua kota menjadi konfigurasi SAS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) menuju 13B (Mengapa Buku 23 memerlukan rumus haversine?) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menerjemahkan dua kota menjadi konfigurasi sas: salah tanda atau satuan pada 'cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos' maupun urutan langkah 'Rumus ini adalah terjemahan langsung hukum ko'.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Buku 23 memerlukan rumus haversine?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi mengapa buku 23 memerlukan rumus haversine? berlandaskan hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) dengan hav(θ) = sin²(θ.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi; Fokus 13B: Penjelasan lengkap, penurunan, dan perhitungan rute diberikan di Buku 23; Verifikasi: Pada jarak 1 km, cos d ≈ 0,999999988, sedangkan sin²(d/2) tetap tajam dan bebas .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) dengan hav(θ) = sin²(θ/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penjelasan lengkap, penurunan, dan perhitungan rute diberikan di Buku 23.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak 1 km, cos d ≈ 0,999999988, sedangkan sin²(d/2) tetap tajam dan bebas kehilangan digit!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 13B (Mengapa Buku 23 memerlukan rumus haversine?), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 13A (Menerjemahkan dua kota menjadi konfigurasi SAS) dan menyiapkan 13C (Sudut haluan awal sebagai sudut B pada segitiga kutub) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mengapa buku 23 memerlukan rumus haversine?: salah tanda atau satuan pada 'hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) de' maupun urutan langkah 'Penjelasan lengkap, penurunan, dan perhitunga'.</p>

  </details>

  <details>
  <summary><h3>C. Sudut haluan awal sebagai sudut B pada segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji sudut haluan awal sebagai sudut b pada segitiga kutub berlandaskan cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / sin Δλ.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian; Fokus 13C: Arah lengkap dan perubahan haluan sepanjang rute dibahas di Buku 23; Verifikasi: Rute lingkaran besar memiliki haluan awal yang terus berubah (kecuali sepanjang .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / sin Δλ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah lengkap dan perubahan haluan sepanjang rute dibahas di Buku 23.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute lingkaran besar memiliki haluan awal yang terus berubah (kecuali sepanjang meridian atau khatulistiwa).</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 13C (Sudut haluan awal sebagai sudut B pada segitiga kutub), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 13B (Mengapa Buku 23 memerlukan rumus haversine?) dan menyiapkan 13D (Perhitungan jarak satu contoh dua kota) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada sudut haluan awal sebagai sudut b pada segitiga kutub: salah tanda atau satuan pada 'cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / ' maupun urutan langkah 'Arah lengkap dan perubahan haluan sepanjang r'.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan jarak satu contoh dua kota</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan perhitungan jarak satu contoh dua kota berlandaskan φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus; Fokus 13D: cos d = sin(−6,2°)sin(35,7°) + cos(−6,2°)cos(35,7°)cos(32,9°) ≈ −0,0630 + 0,6786 = 0,6156; Verifikasi: Didapat d ≈ 52,00° ≈ 3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>cos d = sin(−6,2°)sin(35,7°) + cos(−6,2°)cos(35,7°)cos(32,9°) ≈ −0,0630 + 0,6786 = 0,6156.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Didapat d ≈ 52,00° ≈ 3.120 mil laut ≈ 5.778 km!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 13D (Perhitungan jarak satu contoh dua kota), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 13C (Sudut haluan awal sebagai sudut B pada segitiga kutub) dan menyiapkan 13E (Batas cakupan dengan Buku 23) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada perhitungan jarak satu contoh dua kota: salah tanda atau satuan pada 'φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.' maupun urutan langkah 'cos d = sin(−6,2°)sin(35,7°) + cos(−6,2°)cos('.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 23</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung batas cakupan dengan buku 23 berlandaskan Buku 22 berhenti pada penurunan hukum umum.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23; Fokus 13E: Gunakan contoh Jakarta–Tokyo semata sebagai motivasi nyata hukum kosinus SAS; Verifikasi: Tidak mengulang daftar tabel konversi mil laut/km secara luas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 berhenti pada penurunan hukum umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan contoh Jakarta–Tokyo semata sebagai motivasi nyata hukum kosinus SAS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tidak mengulang daftar tabel konversi mil laut/km secara luas.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 13E (Batas cakupan dengan Buku 23), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 13 menuju Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada batas cakupan dengan buku 23: salah tanda atau satuan pada 'Buku 22 berhenti pada penurunan hukum umum.' maupun urutan langkah 'Gunakan contoh Jakarta–Tokyo semata sebagai m'.</p>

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
  <p>Pembaca sanggup mengevaluasi dan memverifikasi segitiga astronomi p–z–s (kutub–zenit–bintang) berlandaskan sin h = sin φ sin δ + cos φ cos δ cos H.</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan sisi kolatitude PZ = 90°−φ, kodeklinasi PS = 90°−δ, jarak zenit ZS = 90°−h, dan sudut jam H; Fokus 14A: Rumus ini juga merupakan terjemahan langsung hukum kosinus sisi Bab 1A!; Verifikasi: Pada meridian atas (H = 0°): sin h = sin φ sin δ + cos φ cos δ = cos(φ − δ) ⇒ h .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin φ sin δ + cos φ cos δ cos H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ini juga merupakan terjemahan langsung hukum kosinus sisi Bab 1A!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada meridian atas (H = 0°): sin h = sin φ sin δ + cos φ cos δ = cos(φ − δ) ⇒ h = 90° − |φ − δ|!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 14A (Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) menuju 14B (Menghitung tinggi matahari saat tengah hari) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada segitiga astronomi p–z–s (kutub–zenit–bintang): salah tanda atau satuan pada 'sin h = sin φ sin δ + cos φ cos δ cos H.' maupun urutan langkah 'Rumus ini juga merupakan terjemahan langsung '.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tinggi matahari saat tengah hari</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji menghitung tinggi matahari saat tengah hari berlandaskan sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84°.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°); Fokus 14B: Tinggi maksimum matahari selalu terjadi di H = 0°; Verifikasi: Saat matahari tepat di atas kepala (zenit), φ = δ sehingga h = 90°!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi maksimum matahari selalu terjadi di H = 0°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat matahari tepat di atas kepala (zenit), φ = δ sehingga h = 90°!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 14B (Menghitung tinggi matahari saat tengah hari), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 14A (Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)) dan menyiapkan 14C (Menggunakan formula empat bagian untuk azimut bintang) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung tinggi matahari saat tengah hari: salah tanda atau satuan pada 'sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ ' maupun urutan langkah 'Tinggi maksimum matahari selalu terjadi di H '.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan formula empat bagian untuk azimut bintang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan menggunakan formula empat bagian untuk azimut bintang berlandaskan sin A / cos δ = −sin H / cos h.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali; Fokus 14C: Rincian tanda arah barat/timur dibahas penuh di Buku 24; Verifikasi: Memahami segitiga PZS membuat seluruh sistem koordinat langit di Buku 24 menjadi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin A / cos δ = −sin H / cos h.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rincian tanda arah barat/timur dibahas penuh di Buku 24.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memahami segitiga PZS membuat seluruh sistem koordinat langit di Buku 24 menjadi mudah diikuti.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 14C (Menggunakan formula empat bagian untuk azimut bintang), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 14B (Menghitung tinggi matahari saat tengah hari) dan menyiapkan 14D (Menghitung kasus bintang sirkumpolar (pratinjau)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menggunakan formula empat bagian untuk azimut bintang: salah tanda atau satuan pada 'sin A / cos δ = −sin H / cos h.' maupun urutan langkah 'Rincian tanda arah barat/timur dibahas penuh '.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kasus bintang sirkumpolar (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung menghitung kasus bintang sirkumpolar (pratinjau) berlandaskan Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ .</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk; Fokus 14D: Jika h_min &gt; 0, bintang selalu tampak sepanjang malam; Verifikasi: Bintang Polaris (δ ≈ +89,3°) bersifat sirkumpolar untuk hampir seluruh belahan b.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika h_min &gt; 0, bintang selalu tampak sepanjang malam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bintang Polaris (δ ≈ +89,3°) bersifat sirkumpolar untuk hampir seluruh belahan bumi utara.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 14D (Menghitung kasus bintang sirkumpolar (pratinjau)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 14C (Menggunakan formula empat bagian untuk azimut bintang) dan menyiapkan 14E (Batas cakupan dengan Buku 24) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung kasus bintang sirkumpolar (pratinjau): salah tanda atau satuan pada 'Tinggi minimum (H = 180°): sin h_min = sin φ ' maupun urutan langkah 'Jika h_min &gt; 0, bintang selalu tampak sepanja'.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 24</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan batas cakupan dengan buku 24 berlandaskan Buku 22 fokus pada rumus trigonometri murninya.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24; Fokus 14E: Berpindah ke Buku 24 setelah menguasai seluruh 6 kasus penyelesaian; Verifikasi: Jangan mencampurkan istilah waktu matahari sejati ke dalam pembuktian rumus sfer.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 fokus pada rumus trigonometri murninya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berpindah ke Buku 24 setelah menguasai seluruh 6 kasus penyelesaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jangan mencampurkan istilah waktu matahari sejati ke dalam pembuktian rumus sferis murni.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 14E (Batas cakupan dengan Buku 24), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14 menuju Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada batas cakupan dengan buku 24: salah tanda atau satuan pada 'Buku 22 fokus pada rumus trigonometri murniny' maupun urutan langkah 'Berpindah ke Buku 24 setelah menguasai seluru'.</p>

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
  <p>Pembaca sanggup merumuskan dan menguji pembatalan angka (catastrophic cancellation) pada hukum kosinus berlandaskan Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak digit depan saling men.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan mengapa cos a = cos b cos c + sin b sin c cos A kehilangan ketelitian saat a ≈ 0° atau a ≈ 180°; Fokus 15A: Solusi: ubah ke rumus sinus kuadrat setengah sudut (haversine)!; Verifikasi: Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting aga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak digit depan saling menghilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi: ubah ke rumus sinus kuadrat setengah sudut (haversine)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting agar akurat.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 15A (Pembatalan angka (catastrophic cancellation) pada hukum kosinus), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) menuju 15B (Keunggulan mutlak rumus tan(A/2) pada SSS) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada pembatalan angka (catastrophic cancellation) pada hukum kosinus: salah tanda atau satuan pada 'Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak di' maupun urutan langkah 'Solusi: ubah ke rumus sinus kuadrat setengah '.</p>

  </details>

  <details>
  <summary><h3>B. Keunggulan mutlak rumus tan(A/2) pada SSS</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan keunggulan mutlak rumus tan(a/2) pada sss berlandaskan tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−a))].</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul; Fokus 15B: Gunakan tan(A/2) sebagai pilihan default untuk implementasi perangkat lunak SSS; Verifikasi: Selalu hindari pembagian nol bila s ≈ 180° (segitiga degenerat).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−a))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tan(A/2) sebagai pilihan default untuk implementasi perangkat lunak SSS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Selalu hindari pembagian nol bila s ≈ 180° (segitiga degenerat).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 15B (Keunggulan mutlak rumus tan(A/2) pada SSS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 15A (Pembatalan angka (catastrophic cancellation) pada hukum kosinus) dan menyiapkan 15C (Kapan hukum sinus gagal memberi presisi tinggi?) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada keunggulan mutlak rumus tan(a/2) pada sss: salah tanda atau satuan pada 'tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−' maupun urutan langkah 'Gunakan tan(A/2) sebagai pilihan default untu'.</p>

  </details>

  <details>
  <summary><h3>C. Kapan hukum sinus gagal memberi presisi tinggi?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung kapan hukum sinus gagal memberi presisi tinggi? berlandaskan Selisih kecil Δy = 0,0001 pada y = 0,9999 menggeser sudut sebesar.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar; Fokus 15C: Gunakan cos atau tan bila sudut dugaan berada di kisaran 80°–100°; Verifikasi: Inilah sebabnya pada segitiga hampir siku-siku, rumus kosinus jauh lebih dapat d.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecil Δy = 0,0001 pada y = 0,9999 menggeser sudut sebesar 0,8°!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cos atau tan bila sudut dugaan berada di kisaran 80°–100°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inilah sebabnya pada segitiga hampir siku-siku, rumus kosinus jauh lebih dapat dipercaya daripada hukum sinus.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 15C (Kapan hukum sinus gagal memberi presisi tinggi?), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 15B (Keunggulan mutlak rumus tan(A/2) pada SSS) dan menyiapkan 15D (Menangani pembulatan argumen sedikit di luar [−1, 1]) (Smart &amp; Green, 1977).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada kapan hukum sinus gagal memberi presisi tinggi?: salah tanda atau satuan pada 'Selisih kecil Δy = 0,0001 pada y = 0,9999 men' maupun urutan langkah 'Gunakan cos atau tan bila sudut dugaan berada'.</p>

  </details>

  <details>
  <summary><h3>D. Menangani pembulatan argumen sedikit di luar [−1, 1]</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan menangani pembulatan argumen sedikit di luar [−1, 1] berlandaskan x_aman = max(−1, min(1, x)).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002; Fokus 15D: Lakukan clamp hanya jika kelebihan &lt; 10⁻⁶; Verifikasi: Tanpa clamp, fungsi acos(1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_aman = max(−1, min(1, x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan clamp hanya jika kelebihan &lt; 10⁻⁶; bila lebih besar, data input memang tidak valid!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanpa clamp, fungsi acos(1.0000001) di banyak bahasa pemrograman langsung menghasilkan NaN.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 15D (Menangani pembulatan argumen sedikit di luar [−1, 1]), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 15C (Kapan hukum sinus gagal memberi presisi tinggi?) dan menyiapkan 15E (Latihan membandingkan akurasi dua metode) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menangani pembulatan argumen sedikit di luar [−1, 1]: salah tanda atau satuan pada 'x_aman = max(−1, min(1, x)).' maupun urutan langkah 'Lakukan clamp hanya jika kelebihan &lt; 10⁻⁶'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan akurasi dua metode</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi latihan membandingkan akurasi dua metode berlandaskan Bandingkan hasil 6 digit dengan 4 digit.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2); Fokus 15E: Lihat betapa tajam penurunan galat pada rumus setengah sudut; Verifikasi: Untuk segitiga datar hampir tepat, hasil keduanya mendekati nilai kosinus datar .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan hasil 6 digit dengan 4 digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat betapa tajam penurunan galat pada rumus setengah sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga datar hampir tepat, hasil keduanya mendekati nilai kosinus datar 44,42°.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 15E (Latihan membandingkan akurasi dua metode), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15 menuju Bab 16 (Identitas Tambahan dan Dualitas Kompleks) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada latihan membandingkan akurasi dua metode: salah tanda atau satuan pada 'Bandingkan hasil 6 digit dengan 4 digit.' maupun urutan langkah 'Lihat betapa tajam penurunan galat pada rumus'.</p>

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
  <p>Pembaca sanggup menganalisis serta menerapkan aturan sin²(a/2) versi kosinus sisi (fondasi haversine) berlandaskan hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin²(a/2) = sin²((b−c)/2) + sin b sin c sin²(A/2) langsung dari hukum kosinus sisi; Fokus 16A: Gunakan identitas cos x = 1 − 2 sin²(x/2) pada kedua sisi hukum kosinus; Verifikasi: Bentuk inilah yang di Buku 23 berubah menjadi rumus haversine navigasi modern!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas cos x = 1 − 2 sin²(x/2) pada kedua sisi hukum kosinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bentuk inilah yang di Buku 23 berubah menjadi rumus haversine navigasi modern!</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 16A (Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) menuju 16B (Teorema Menelaus sferis (pengantar singkat)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada aturan sin²(a/2) versi kosinus sisi (fondasi haversine): salah tanda atau satuan pada 'hav(a) = hav(b − c) + sin b sin c · hav(A).' maupun urutan langkah 'Gunakan identitas cos x = 1 − 2 sin²(x/2) pad'.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Menelaus sferis (pengantar singkat)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung teorema menelaus sferis (pengantar singkat) berlandaskan (sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  <h4>Poin bahasan</h4>
  <p>Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal; Fokus 16B: Ini adalah rumus tertua di seluruh sejarah trigonometri sferis (Menelaus, ~100 M)!; Verifikasi: Semua hukum sinus dan kosinus modern pada awalnya diturunkan dari Teorema Menela.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini adalah rumus tertua di seluruh sejarah trigonometri sferis (Menelaus, ~100 M)!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua hukum sinus dan kosinus modern pada awalnya diturunkan dari Teorema Menelaus.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 16B (Teorema Menelaus sferis (pengantar singkat)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 16A (Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)) dan menyiapkan 16C (Teorema Ceva sferis (konkurensi garis besar)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada teorema menelaus sferis (pengantar singkat): salah tanda atau satuan pada '(sin BD / sin DC) · (sin CE / sin EA) · (sin ' maupun urutan langkah 'Ini adalah rumus tertua di seluruh sejarah tr'.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Ceva sferis (konkurensi garis besar)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan teorema ceva sferis (konkurensi garis besar) berlandaskan sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · sin(∠ACF)/sin(∠FCB) =.</p>

  <h4>Poin bahasan</h4>
  <p>Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga; Fokus 16C: Berlaku sebagai alat bukti bahwa garis berat dan garis bagi berpotongan di satu titik; Verifikasi: Bentuk sisinya juga memakai rasio sinus busur (bukan panjang fisik!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · sin(∠ACF)/sin(∠FCB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berlaku sebagai alat bukti bahwa garis berat dan garis bagi berpotongan di satu titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bentuk sisinya juga memakai rasio sinus busur (bukan panjang fisik!).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 16C (Teorema Ceva sferis (konkurensi garis besar)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 16B (Teorema Menelaus sferis (pengantar singkat)) dan menyiapkan 16D (Rumus Cagnoli untuk luas dari dua sisi dan sudut apit) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada teorema ceva sferis (konkurensi garis besar): salah tanda atau satuan pada 'sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · s' maupun urutan langkah 'Berlaku sebagai alat bukti bahwa garis berat '.</p>

  </details>

  <details>
  <summary><h3>D. Rumus Cagnoli untuk luas dari dua sisi dan sudut apit</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi rumus cagnoli untuk luas dari dua sisi dan sudut apit berlandaskan tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + tan(b/2) tan(c/2) cos.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS; Fokus 16D: Sangat praktis saat hanya (b, c, A) diketahui dan ingin luas cepat; Verifikasi: Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 =.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + tan(b/2) tan(c/2) cos A].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sangat praktis saat hanya (b, c, A) diketahui dan ingin luas cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 = 45° ⇒ E = 90°!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 16D (Rumus Cagnoli untuk luas dari dua sisi dan sudut apit), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 16C (Teorema Ceva sferis (konkurensi garis besar)) dan menyiapkan 16E (Ringkasan identitas turunan untuk referensi cepat) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada rumus cagnoli untuk luas dari dua sisi dan sudut apit: salah tanda atau satuan pada 'tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + t' maupun urutan langkah 'Sangat praktis saat hanya (b, c, A) diketahui'.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas turunan untuk referensi cepat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji ringkasan identitas turunan untuk referensi cepat berlandaskan Pilih sesuai input: SSS → L'Huilier, SAS → Cagnoli, jarak kecil →.</p>

  <h4>Poin bahasan</h4>
  <p>Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar; Fokus 16E: Seluruh identitas ini tetap konsisten 100% di bawah limit R → ∞; Verifikasi: Saat b, c kecil, rumus Cagnoli langsung mereduksi menjadi E ≈ (1/2) b c sin A = .</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih sesuai input: SSS → L'Huilier, SAS → Cagnoli, jarak kecil → haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh identitas ini tetap konsisten 100% di bawah limit R → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat b, c kecil, rumus Cagnoli langsung mereduksi menjadi E ≈ (1/2) b c sin A = Luas / R²!</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 16E (Ringkasan identitas turunan untuk referensi cepat), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 16 menuju Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada ringkasan identitas turunan untuk referensi cepat: salah tanda atau satuan pada 'Pilih sesuai input: SSS → L'Huilier, SAS → Ca' maupun urutan langkah 'Seluruh identitas ini tetap konsisten 100% di'.</p>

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
  <p>Pembaca sanggup menurunkan dan menghitung salah tanda minus pada hukum kosinus sudut berlandaskan Bentuk benar: cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan dampak fatal menulis cos A = +cos B cos C + sin B sin C cos a; Fokus 17A: Uji tanda selalu dengan segitiga tri-kuadranal (90°, 90°, 90°); Verifikasi: Tanda salah langsung menghancurkan kasus AAA maupun ASA.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk benar: cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda selalu dengan segitiga tri-kuadranal (90°, 90°, 90°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tanda salah langsung menghancurkan kasus AAA maupun ASA.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 17A (Salah tanda minus pada hukum kosinus sudut), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16 (Identitas Tambahan dan Dualitas Kompleks) menuju 17B (Menggunakan hukum sinus tanpa mengecek sudut tumpul) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada salah tanda minus pada hukum kosinus sudut: salah tanda atau satuan pada 'Bentuk benar: cos A = −cos B cos C + sin B si' maupun urutan langkah 'Uji tanda selalu dengan segitiga tri-kuadrana'.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan hukum sinus tanpa mengecek sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan menggunakan hukum sinus tanpa mengecek sudut tumpul berlandaskan Gunakan hukum kosinus untuk sudut terbesar terlebih dahulu.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul; Fokus 17B: Periksa syarat urutan a &gt; b ⇔ A &gt; B pada setiap jawaban; Verifikasi: Bila sisi a adalah yang paling panjang, sudut A harus dicek apakah tumpul dengan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus untuk sudut terbesar terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat urutan a &gt; b ⇔ A &gt; B pada setiap jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila sisi a adalah yang paling panjang, sudut A harus dicek apakah tumpul dengan hukum kosinus.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 17B (Menggunakan hukum sinus tanpa mengecek sudut tumpul), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 17A (Salah tanda minus pada hukum kosinus sudut) dan menyiapkan 17C (Mengabaikan cabang kedua pada kasus SSA dan AAS) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menggunakan hukum sinus tanpa mengecek sudut tumpul: salah tanda atau satuan pada 'Gunakan hukum kosinus untuk sudut terbesar te' maupun urutan langkah 'Periksa syarat urutan a &gt; b ⇔ A &gt; B pada seti'.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan cabang kedua pada kasus SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan aturan uji (a − b)(A − B_i) &gt; 0 untuk menemukan kedua solusi valid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi mengabaikan cabang kedua pada kasus ssa dan aas berlandaskan Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1.</p>

  <h4>Poin bahasan</h4>
  <p>Mengingatkan aturan uji (a − b)(A − B_i) &gt; 0 untuk menemukan kedua solusi valid; Fokus 17C: Laporkan kedua segitiga secara terpisah lengkap dengan E masing-masing; Verifikasi: Berbeda dari segitiga datar, di bola AAS pun bisa menghasilkan dua solusi!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan kedua segitiga secara terpisah lengkap dengan E masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berbeda dari segitiga datar, di bola AAS pun bisa menghasilkan dua solusi!</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 17C (Mengabaikan cabang kedua pada kasus SSA dan AAS), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 17B (Menggunakan hukum sinus tanpa mengecek sudut tumpul) dan menyiapkan 17D (Menghitung sudut ketiga dengan 180° − (A + B)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada mengabaikan cabang kedua pada kasus ssa dan aas: salah tanda atau satuan pada 'Wajib memeriksa B_1 = arcsin k DAN B_2 = 180°' maupun urutan langkah 'Laporkan kedua segitiga secara terpisah lengk'.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung sudut ketiga dengan 180° − (A + B)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji menghitung sudut ketiga dengan 180° − (a + b) berlandaskan Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B; Fokus 17D: Selalu cek bahwa A + B + C &gt; 180°; Verifikasi: Mengira E = 0 membuat seluruh penyelesaian ASA dan AAS menjadi salah total.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek bahwa A + B + C &gt; 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengira E = 0 membuat seluruh penyelesaian ASA dan AAS menjadi salah total.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 17D (Menghitung sudut ketiga dengan 180° − (A + B)), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 17C (Mengabaikan cabang kedua pada kasus SSA dan AAS) dan menyiapkan 17E (Memasukkan kilometer langsung ke sin/cos) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada menghitung sudut ketiga dengan 180° − (a + b): salah tanda atau satuan pada 'Gunakan hukum kosinus sudut atau Analogi Napi' maupun urutan langkah 'Selalu cek bahwa A + B + C &gt; 180°.'.</p>

  </details>

  <details>
  <summary><h3>E. Memasukkan kilometer langsung ke sin/cos</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan memasukkan kilometer langsung ke sin/cos berlandaskan Ubah s ke θ = s / R (radian).</p>

  <h4>Poin bahasan</h4>
  <p>Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat); Fokus 17E: Periksa bahwa semua nilai sinus dan kosinus berada di [−1, 1]; Verifikasi: Mencetak sin(1200) di kalkulator menghasilkan angka acak yang tak bermakna geome.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ubah s ke θ = s / R (radian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa semua nilai sinus dan kosinus berada di [−1, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mencetak sin(1200) di kalkulator menghasilkan angka acak yang tak bermakna geometris.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 17E (Memasukkan kilometer langsung ke sin/cos), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17 menuju Bab 18 (Latihan Sintesis Lengkap Enam Kasus) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada memasukkan kilometer langsung ke sin/cos: salah tanda atau satuan pada 'Ubah s ke θ = s / R (radian).' maupun urutan langkah 'Periksa bahwa semua nilai sinus dan kosinus b'.</p>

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
  <p>Pembaca sanggup membuktikan lalu membedakan sintesis 1: sss penuh (a = 75°, b = 60°, c = 55°) berlandaskan Keliling = 190° &lt; 360° (valid!).</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan ketiga sudut A, B, C, lebihan E, dan memverifikasi dengan rumus L'Huilier; Fokus 18A: Hitung dengan hukum kosinus lalu cek rasio hukum sinus; Verifikasi: Pastikan sudut terbesar A berhadapan dengan sisi terbesar a = 75° dan E &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keliling = 190° &lt; 360° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan hukum kosinus lalu cek rasio hukum sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan sudut terbesar A berhadapan dengan sisi terbesar a = 75° dan E &gt; 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 18A (Sintesis 1), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) menuju 18B (Sintesis 2: AAA penuh (A = 105°, B = 80°, C = 65°)) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada sintesis 1: salah tanda atau satuan pada 'Keliling = 190° &lt; 360° (valid!).' maupun urutan langkah 'Hitung dengan hukum kosinus lalu cek rasio hu'.</p>

  </details>

  <details>
  <summary><h3>B. Sintesis 2: AAA penuh (A = 105°, B = 80°, C = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling &lt; 360°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup mengevaluasi dan memverifikasi sintesis 2: aaa penuh (a = 105°, b = 80°, c = 65°) berlandaskan Jumlah sudut = 250° ∈ (180°, 540°).</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling &lt; 360°; Fokus 18B: Gunakan hukum kosinus sudut atau segitiga kutub; Verifikasi: Hitung juga luas langsung dari E = 70° = 7π/18 rad.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sudut = 250° ∈ (180°, 540°); 105 + 80 − 65 = 120° &lt; 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum kosinus sudut atau segitiga kutub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung juga luas langsung dari E = 70° = 7π/18 rad.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengutamakan derivasi eksak dan pemeriksaan kuadran/residu sebelum perhitungan numerik. Pada 18B (Sintesis 2), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 18A (Sintesis 1: SSS penuh (a = 75°, b = 60°, c = 55°)) dan menyiapkan 18C (Sintesis 3: SAS penuh (b = 80°, c = 45°, A = 70°)) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada sintesis 2: salah tanda atau satuan pada 'Jumlah sudut = 250° ∈ (180°, 540°)' maupun urutan langkah 'Gunakan hukum kosinus sudut atau segitiga kut'.</p>

  </details>

  <details>
  <summary><h3>C. Sintesis 3: SAS penuh (b = 80°, c = 45°, A = 70°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup merumuskan dan menguji sintesis 3: sas penuh (b = 80°, c = 45°, a = 70°) berlandaskan cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli; Fokus 18C: Verifikasi silang dengan rasio hukum sinus; Verifikasi: Pastikan ketiga cek akhir (urut sisi-sudut, E &gt; 0, rasio sinus) semuanya lolos.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi silang dengan rasio hukum sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan ketiga cek akhir (urut sisi-sudut, E &gt; 0, rasio sinus) semuanya lolos.</p>

  <h4>Batas Cakupan</h4>
  <p>Membatasi kajian pada ruang lingkup Buku 22 tanpa mengambil alih aplikasi penuh navigasi Buku 23. Pada 18C (Sintesis 3), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 18B (Sintesis 2: AAA penuh (A = 105°, B = 80°, C = 65°)) dan menyiapkan 18D (Sintesis 4: ASA penuh (B = 85°, C = 55°, a = 65°)) (Green, 1985).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada sintesis 3: salah tanda atau satuan pada 'cos a = cos 80° cos 45° + sin 80° sin 45° cos' maupun urutan langkah 'Verifikasi silang dengan rasio hukum sinus.'.</p>

  </details>

  <details>
  <summary><h3>D. Sintesis 4: ASA penuh (B = 85°, C = 55°, a = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menganalisis serta menerapkan sintesis 4: asa penuh (b = 85°, c = 55°, a = 65°) berlandaskan cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65°.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier; Fokus 18D: Cek konsistensi hasil terhadap dualitas kutub; Verifikasi: Laporkan seluruh unsur sampai ketelitian 0,01°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek konsistensi hasil terhadap dualitas kutub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporkan seluruh unsur sampai ketelitian 0,01°.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menggunakan segitiga sferis Eulerian dengan sisi dan sudut di (0°, 180°). Pada 18D (Sintesis 4), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 18C (Sintesis 3: SAS penuh (b = 80°, c = 45°, A = 70°)) dan menyiapkan 18E (Sintesis 5: kasus ambigu SSA dan AAS) (Todhunter, 2025).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada sintesis 4: salah tanda atau satuan pada 'cos A = −cos 85° cos 55° + sin 85° sin 55° co' maupun urutan langkah 'Cek konsistensi hasil terhadap dualitas kutub'.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis 5: kasus ambigu SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu soal SSA 2 solusi (a = 45°, b = 60°, A = 40°) dan satu soal AAS 1 solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menurunkan dan menghitung sintesis 5: kasus ambigu ssa dan aas berlandaskan Cek tanda (a − b)(A − B_i) &gt; 0.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan satu soal SSA 2 solusi (a = 45°, b = 60°, A = 40°) dan satu soal AAS 1 solusi; Fokus 18E: Hitung kedua cabang lengkap beserta E_1 dan E_2; Verifikasi: Bandingkan dengan versi datar untuk melihat perbedaan jumlah solusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tanda (a − b)(A − B_i) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua cabang lengkap beserta E_1 dan E_2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan dengan versi datar untuk melihat perbedaan jumlah solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan Napier khusus siku-siku sudah dituntaskan di Buku 21; di sini dipakai sebagai pembanding. Pada 18E (Sintesis 5), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertumpu pada 18D (Sintesis 4: ASA penuh (B = 85°, C = 55°, a = 65°)) dan menyiapkan 18F (Uji diagnostik benar/salah Buku 22) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada sintesis 5: salah tanda atau satuan pada 'Cek tanda (a − b)(A − B_i) &gt; 0.' maupun urutan langkah 'Hitung kedua cabang lengkap beserta E_1 dan E'.</p>

  </details>

  <details>
  <summary><h3>F. Uji diagnostik benar/salah Buku 22</h3></summary>

  <p><strong>Catatan:</strong> Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup membuktikan lalu membedakan uji diagnostik benar/salah buku 22 berlandaskan Wajib memberi bukti atau contoh tandingan.</p>

  <h4>Poin bahasan</h4>
  <p>Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24; Fokus 18F: Menutup seluruh rangkaian trigonometri sferis teoretis; Verifikasi: (1) 'Hukum sinus sferis bersifat swadual' (Benar).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memberi bukti atau contoh tandingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menutup seluruh rangkaian trigonometri sferis teoretis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1) 'Hukum sinus sferis bersifat swadual' (Benar). (2) 'Kasus AAA di bola memiliki banyak solusi sebangun' (Salah, tunggal!). (3) 'Pada bola, AAS dapat memiliki dua solusi valid' (Benar). (4) 'Tanda depan cos B cos C pada hukum kosinus sudut adalah negatif' (Benar). (5) 'Rumus haversine diturunkan langsung dari hukum kosinus sisi' (Benar).</p>

  <h4>Batas Cakupan</h4>
  <p>Sistem koordinat langit dan astronomi observasi menjadi wilayah penuh Buku 24. Pada 18F (Uji diagnostik benar/salah Buku 22), bahasan tidak melebar ke luar topik.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 18 menuju Buku 23 (Navigasi Lingkaran Besar) (Van Brummelen, 2013).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan khas pada uji diagnostik benar/salah buku 22: salah tanda atau satuan pada 'Wajib memberi bukti atau contoh tandingan.' maupun urutan langkah 'Menutup seluruh rangkaian trigonometri sferis'.</p>

  </details>

</details>
