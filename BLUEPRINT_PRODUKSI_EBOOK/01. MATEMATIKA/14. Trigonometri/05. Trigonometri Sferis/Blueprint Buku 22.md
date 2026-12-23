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
  <p>Keterampilan utama: merangkai langkah 'Penurunan vektor hukum kosinus sisi' mulai dari cos a = cos b cos c + sin b sin c cos A (dan permutasi siklis untuk b, c) sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan cos a = cos b cos c + sin b sin c cos A melalui hasil kali titik dua vektor proyeksi. Inti teknis: Gunakan tiga vektor satuan A, B, C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos b cos c + sin b sin c cos A (dan permutasi siklis untuk b, c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Gunakan tiga vektor satuan A, B, C. Langkah 2: hitung (A × B) · (A × C) = cos a − cos b cos c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b = 60°, c = 60°, dan A = 60°: cos a = (0,5)(0,5) + (0,866)(0,866)(0,5) = 0,25 + 0,375 = 0,625 ⇒ a ≈ 51,32°!. Tugas pembaca: kerjakan versi terbalik dari contoh 1A untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1A ('Penurunan vektor hukum kosinus sisi'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuka Buku 22, menuju 1B (Mencari sudut dari tiga sisi (kasus SSS)) (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Penurunan vektor hukum kosinus sisi': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sudut dari tiga sisi (kasus SSS)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Mencari sudut dari tiga sisi (kasus SSS)' terhadap kasus berbasis Karena cos bersifat 1-ke-1 pada (0°, 180°), hasil sudut A selalu tunggal dan bebas ambiguitas!.</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c). Urutan sajian meliputi konsep, perumusan Karena cos bersifat 1-ke-1 pada (0°, 180°), hasil sudut A selalu tunggal dan bebas ambiguitas!, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = (cos a − cos b cos c) / (sin b sin c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Karena cos bersifat 1-ke-1 pada (0°, 180°), hasil sudut A selalu tunggal dan bebas ambiguitas!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga sama sisi a = b = c = 60°: cos A = (0,5 − 0,25) / 0,75 = 1/3 ⇒ A ≈ 70,53° (cocok persis dengan Buku 21!). Latihan cek: verifikasi kembali hasil 1B dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1B ('Mencari sudut dari tiga sisi (kasus SSS)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1A ke 1C (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Mencari sudut dari tiga sisi (kasus SSS)': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi ketiga dari SAS</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Mencari sisi ketiga dari SAS' secara analitis menggunakan a = arccos(cos b cos c + sin b sin c cos A).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui. Diskusi menggabungkan teori a = arccos(cos b cos c + sin b sin c cos A) dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = arccos(cos b cos c + sin b sin c cos A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Selalu pastikan nilai argumen berada di dalam [−1, 1]. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 90°, c = 45°, A = 60°: cos a = 0 + (1)(0,7071)(0,5) = 0,3536 ⇒ a ≈ 69,30°. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1C ('Mencari sisi ketiga dari SAS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1B ke 1D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Mencari sisi ketiga dari SAS': keliru memilih tanda ± ketika mengevaluasi Selalu pastikan nilai argumen berada di dalam [−1, 1].</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke Pythagoras sferis (A = 90°)</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Reduksi ke Pythagoras sferis (A = 90°) memakai acuan A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°. Pokok bahasan berpusat pada A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan sifat cos 90° = 0 untuk kembali ke rumus Buku 21. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 30°, c = 45°, A = 90°: cos a = cos 30° cos 45° ≈ 0,6124 ⇒ a ≈ 52,24°. Soal cepat: ganti data numerik 'Reduksi ke Pythagoras sferis (A = 90°)' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1D ('Reduksi ke Pythagoras sferis (A = 90°)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1C ke 1E (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Reduksi ke Pythagoras sferis (A = 90°)': memakai intuisi geometri datar pada langkah Gunakan sifat cos 90° = 0 untuk kembali ke rumus Buku 21.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi ke hukum kosinus datar saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Reduksi ke hukum kosinus datar saat R → ∞' lalu memverifikasinya lewat 1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A. Materi menyoroti syarat 1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Kalikan kedua ruas dengan −2R² dan abaikan suku orde R⁻⁴. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s_b = 3 km, s_c = 4 km, A = 60°: hukum kosinus datar memberi √13 ≈ 3,60555 km; di Bumi sferis cocok hingga 6 desimal!. Tantangan singkat: bandingkan keluaran 'Reduksi ke hukum kosinus datar saat R → ∞' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1E ('Reduksi ke hukum kosinus datar saat R → ∞'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 1 menuju Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Reduksi ke hukum kosinus datar saat R → ∞': salah memetakan posisi komponen di dalam 1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A.</p>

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
  <p>Indikator tuntas: membuktikan kebenaran 'Penurunan via segitiga kutub' serta mengecek syarat Perhatikan tanda minus tunggal di depan cos B cos C!.</p>

  <h4>Poin bahasan</h4>
  <p>Mensubstitusikan a' = π − A, b' = π − B, c' = π − C ke hukum kosinus sisi. Poin kunci berawal dari identifikasi besaran pada Perhatikan tanda minus tunggal di depan cos B cos C!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Perhatikan tanda minus tunggal di depan cos B cos C!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (90°, 90°, 90°), cos a = (0 + 0)/(1·1) = 0 ⇒ a = 90° (cocok!). Uji mandiri: modifikasi satu sudut atau sisi pada 'Penurunan via segitiga kutub', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2A ('Penurunan via segitiga kutub'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1 (Hukum Kosinus Sisi (First Law of Cosines)) ke 2B (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah cos A = −cos B cos C + sin B sin C cos a.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sisi dari tiga sudut (kasus AAA)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Mencari sisi dari tiga sudut (kasus AAA)' dari cos a = (cos A + cos B cos C) / (sin B sin C).</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C). Penekanan hitungan di Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) = (4/9)/(8/9) = 0,5 ⇒ a = 60,00°!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = (cos A + cos B cos C) / (sin B sin C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Perhatikan tanda PLUS di pembilang (+ cos B cos C). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) = (4/9)/(8/9) = 0,5 ⇒ a = 60,00°!. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2B ('Mencari sisi dari tiga sudut (kasus AAA)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2A ke 2C (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Mencari sisi dari tiga sudut (kasus AAA)': melompati pemeriksaan hasil antara pada Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) = (4/9)/(8/9) = 0,5 ⇒ a = 60,00°!.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sudut ketiga dari ASA</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Mencari sudut ketiga dari ASA' dan konsekuensi numeriknya pada Cek batas validitas A ∈ (0°, 180°).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui. Bahasan merinci peran Cek batas validitas A ∈ (0°, 180°) pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = arccos(−cos B cos C + sin B sin C cos a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Cek batas validitas A ∈ (0°, 180°). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 60°, C = 60°, a = 90°: cos A = −(0,25) + 0 = −0,25 ⇒ A ≈ 104,48° (tumpul!). Praktik langsung: selesaikan satu kasus baru bertema 'Mencari sudut ketiga dari ASA' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2C ('Mencari sudut ketiga dari ASA'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2B ke 2D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Mencari sudut ketiga dari ASA': mengabaikan syarat domain A = arccos(−cos B cos C + sin B sin C cos a).</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke rumus datar A = 180° − (B + C) saat a → 0</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Reduksi ke rumus datar A = 180° − (B + C) saat a → 0' mulai dari cos A = sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B + C)) sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C). Inti teknis: Ini membuktikan mengapa di bidang datar (sisi relatif sangat kecil) jumlah sudut selalu 180°!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B + C)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Ini membuktikan mengapa di bidang datar (sisi relatif sangat kecil) jumlah sudut selalu 180°!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 50°, C = 60°, a → 0: cos A → −cos 110° = cos 70° ⇒ A → 70°!. Tugas pembaca: kerjakan versi terbalik dari contoh 2D untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2D ('Reduksi ke rumus datar A = 180° − (B + C) saat a → 0'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2C ke 2E (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Reduksi ke rumus datar A = 180° − (B + C) saat a → 0': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>E. Contoh gagal tanda minus di hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Contoh gagal tanda minus di hukum kosinus sudut' terhadap kasus berbasis Uji cepat setiap rumus dengan A = B = C = 90° dan a = 90°.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a. Urutan sajian meliputi konsep, perumusan Uji cepat setiap rumus dengan A = B = C = 90° dan a = 90°, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda salah menghasilkan suplemen sudut yang keliru (180° − A saat a = 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Uji cepat setiap rumus dengan A = B = C = 90° dan a = 90°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = B = C = 70,53°, memakai tanda minus salah di pembilang AAA memberi (1/3 − 1/9)/(8/9) = 1/4 ⇒ a = 75,5° (salah besar!). Latihan cek: verifikasi kembali hasil 2E dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2E ('Contoh gagal tanda minus di hukum kosinus sudut'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 2 menuju Bab 3 (Hukum Sinus Sferis) (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Contoh gagal tanda minus di hukum kosinus sudut': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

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
  <p>Kompetensi akhir: menyelesaikan persoalan 'Pernyataan dan bukti hukum sinus sferis' secara analitis menggunakan sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan sin a / sin A = sin b / sin B = sin c / sin C memakai garis tinggi atau hasil kali silang triple product. Diskusi menggabungkan teori sin a / sin A = sin b / sin B = sin c / sin C dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Dari dua segitiga siku-siku dengan garis tinggi p: sin p = sin b sin C = sin c sin B ⇒ sin b/sin B = sin c/sin C. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 60°, A = 70,53°, b = 60°: sin a/sin A = 0,8660/0,9428 ≈ 0,9186 = sin b/sin B. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3A ('Pernyataan dan bukti hukum sinus sferis'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) ke 3B (Van Brummelen, 2013, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Pernyataan dan bukti hukum sinus sferis': keliru memilih tanda ± ketika mengevaluasi Dari dua segitiga siku-siku dengan garis tinggi p: sin p = sin b sin C = sin c sin B ⇒ sin b/sin B = sin c/sin C.</p>

  </details>

  <details>
  <summary><h3>B. Simetri terhadap segitiga kutub (swadual)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Simetri terhadap segitiga kutub (swadual) memakai acuan sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'. Pokok bahasan berpusat pada sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Karena sinus bersifat suplemen-invarian, hukum sinus adalah identitas swadual!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil segitiga SSS dengan a = 50°, b = 60°, c = 70° (C ≈ 78,46°): rasio sin c / sin C = sin 70° / sin 78,46° ≈ 0,9590; diperoleh sin A ≈ 0,76604/0,9590 ≈ 0,7988 ⇒ A ≈ 53,01°. Soal cepat: ganti data numerik 'Simetri terhadap segitiga kutub (swadual)' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3B ('Simetri terhadap segitiga kutub (swadual)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3A ke 3C (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Simetri terhadap segitiga kutub (swadual)': memakai intuisi geometri datar pada langkah Karena sinus bersifat suplemen-invarian, hukum sinus adalah identitas swadual!.</p>

  </details>

  <details>
  <summary><h3>C. Limit datar hukum sinus saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Limit datar hukum sinus saat R → ∞' lalu memverifikasinya lewat Kalikan ketiga rasio dengan R saat R → ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C. Materi menyoroti syarat Kalikan ketiga rasio dengan R saat R → ∞ serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalikan ketiga rasio dengan R saat R → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Identitas a/sin A = 2R_lingkaran_luar hanya berlaku eksak pada bidang datar. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada s_a = 10 km, s_b = 15 km di Bumi, rasio sin(s_a/R)/sin(s_b/R) = 0,6666667 identik dengan 10/15 hingga 7 digit. Tantangan singkat: bandingkan keluaran 'Limit datar hukum sinus saat R → ∞' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3C ('Limit datar hukum sinus saat R → ∞'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3B ke 3D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Limit datar hukum sinus saat R → ∞': salah memetakan posisi komponen di dalam Kalikan ketiga rasio dengan R saat R → ∞.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan dan bahaya ambiguitas hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Kelebihan dan bahaya ambiguitas hukum sinus' serta mengecek syarat Selalu cek syarat urutan sisi-sudut: a &gt; b ⇒ A &gt; B.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya. Poin kunci berawal dari identifikasi besaran pada Selalu cek syarat urutan sisi-sudut: a &gt; b ⇒ A &gt; B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sin x = k ∈ (0, 1), kedua nilai x_1 = arcsin k dan x_2 = 180° − x_1 mungkin sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Selalu cek syarat urutan sisi-sudut: a &gt; b ⇒ A &gt; B. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus a = 40°, b = 55°, dan A = 30° (sin B = sin 55° sin 30° / sin 40° ≈ 0,6372), nilai B = arcsin(0,6372) memberi 39,58° tetapi sudut tumpul B_2 = 140,42° juga memenuhi sin B yang sama. Uji mandiri: modifikasi satu sudut atau sisi pada 'Kelebihan dan bahaya ambiguitas hukum sinus', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3D ('Kelebihan dan bahaya ambiguitas hukum sinus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3C ke 3E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah Jika sin x = k ∈ (0, 1), kedua nilai x_1 = arcsin k dan x_2 = 180° − x_1 mungkin sah.</p>

  </details>

  <details>
  <summary><h3>E. Rasio konstanta sferis k = sin a / sin A</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Rasio konstanta sferis k = sin a / sin A' dari Hitung k_a, k_b, k_c dan pastikan |k_i − k_j| &lt; 10⁻⁴.</p>

  <h4>Poin bahasan</h4>
  <p>Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga. Penekanan hitungan di Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung k_a, k_b, k_c dan pastikan |k_i − k_j| &lt; 10⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan rasio ini sesudah menyelesaikan SSS, SAS, ASA, atau AAA. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3E ('Rasio konstanta sferis k = sin a / sin A'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 3 menuju Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Rasio konstanta sferis k = sin a / sin A': melompati pemeriksaan hasil antara pada Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!.</p>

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
  <p>Fokus penguasaan: membedakan sifat 'Formula empat bagian (cotangent four-part formula)' dan konsekuensi numeriknya pada Cocok sekali dipakai saat SAS (a, B, c) diketahui dan ingin langsung mencari sudut A tanpa mencari sisi b terlebih dahulu!.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan hubungan langsung antara empat unsur berurutan di sekitar segitiga: misalnya (a, B, c, A). Bahasan merinci peran Cocok sekali dipakai saat SAS (a, B, c) diketahui dan ingin langsung mencari sudut A tanpa mencari sisi b terlebih dahulu! pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos c cos B = sin c cot a − sin B cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Cocok sekali dipakai saat SAS (a, B, c) diketahui dan ingin langsung mencari sudut A tanpa mencari sisi b terlebih dahulu!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada b = 60°, c = 60°, A = 60° (berurutan b, A, c, B): cos b cos A = sin b cot c − sin A cot B ⇒ 0,25 = 0,866(0,5774) − 0,866 cot B ⇒ cot B = 0,2887 ⇒ B ≈ 73,90°!. Praktik langsung: selesaikan satu kasus baru bertema 'Formula empat bagian (cotangent four-part formula)' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4A ('Formula empat bagian (cotangent four-part formula)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 (Hukum Sinus Sferis) ke 4B (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Formula empat bagian (cotangent four-part formula)': mengabaikan syarat domain cos c cos B = sin c cot a − sin B cot A.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan enam variasi siklis formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Penulisan enam variasi siklis formula empat bagian' mulai dari cos(sisi_tengah) cos(sudut_tengah) = sin(sisi_tengah) cot(sisi_lain) − sin(sudut_tengah) cot(sudut_lain) sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal. Inti teknis: Periksa selalu tanda minus di suku kedua.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(sisi_tengah) cos(sudut_tengah) = sin(sisi_tengah) cot(sisi_lain) − sin(sudut_tengah) cot(sudut_lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Periksa selalu tanda minus di suku kedua. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam koordinat langit (Buku 24), formula empat bagian menghubungkan lintang φ, deklinasi δ, sudut jam H, dan azimut A dalam satu langkah tanpa perlu menghitung tinggi bintang terlebih dahulu. Contoh numerik: pada segitiga sisi a = 50°, b = 60°, C = 70°, A = 55°, berlaku cos 60° cos 70° = sin 60° cot 50° − sin 70° cot 55° (verifikasi nilai numerik selisih ≈ 0,07). Tugas pembaca: kerjakan versi terbalik dari contoh 4B untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4B ('Penulisan enam variasi siklis formula empat bagian'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4A ke 4C (Van Brummelen, 2013, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Penulisan enam variasi siklis formula empat bagian': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>C. Formula lima bagian (five-part formula)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Formula lima bagian (five-part formula)' terhadap kasus berbasis Gunakan saat membutuhkan hasil kali sin a cos B (misalnya dalam penurunan koordinat ekuatorial ke horizon).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus. Urutan sajian meliputi konsep, perumusan Gunakan saat membutuhkan hasil kali sin a cos B (misalnya dalam penurunan koordinat ekuatorial ke horizon), dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a cos B = cos b sin c − sin b cos c cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan saat membutuhkan hasil kali sin a cos B (misalnya dalam penurunan koordinat ekuatorial ke horizon). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: 1·0 = 0·1 − 1·0·0 ⇒ 0 = 0 (cocok!). Latihan cek: verifikasi kembali hasil 4C dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4C ('Formula lima bagian (five-part formula)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4B ke 4D (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Formula lima bagian (five-part formula)': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>D. Dual formula lima bagian via segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan substitusi suplemen π − x pada formula lima bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Dual formula lima bagian via segitiga kutub' secara analitis menggunakan sin A cos b = cos B sin C + sin B cos C cos a.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan substitusi suplemen π − x pada formula lima bagian. Diskusi menggabungkan teori sin A cos b = cos B sin C + sin B cos C cos a dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin A cos b = cos B sin C + sin B cos C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Perhatikan tanda PLUS pada suku terakhir akibat tiga faktor cos(π − x). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, ini langsung mereduksi menjadi sin A cos b = cos B (salah satu 10 rumus Napier!). Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4D ('Dual formula lima bagian via segitiga kutub'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4C ke 4E (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Dual formula lima bagian via segitiga kutub': keliru memilih tanda ± ketika mengevaluasi Perhatikan tanda PLUS pada suku terakhir akibat tiga faktor cos(π − x).</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan SAS satu langkah memakai formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Contoh perhitungan SAS satu langkah memakai formula empat bagian memakai acuan cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°). Pokok bahasan berpusat pada cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Masukkan nilai b, c, dan A untuk langsung memperoleh B (1-ke-1 lewat cot!). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi b = 60°, c = 40°, A = 80°: cot B ≈ (0,6428·0,5774 − 0,7660·0,1736) / 0,9848 ≈ 0,2418 ⇒ B ≈ 76,41°!. Soal cepat: ganti data numerik 'Contoh perhitungan SAS satu langkah memakai formula empat bagian' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4E ('Contoh perhitungan SAS satu langkah memakai formula empat bagian'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 4 menuju Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Contoh perhitungan SAS satu langkah memakai formula empat bagian': memakai intuisi geometri datar pada langkah Masukkan nilai b, c, dan A untuk langsung memperoleh B (1-ke-1 lewat cot!).</p>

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
  <p>Sasaran subbab: menurunkan hasil 'Definisi setengah keliling s dan rumus sin(A/2)' lalu memverifikasinya lewat s = (a + b + c)/2.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin(A/2) = √(sin(s − b) sin(s − c) / (sin b sin c)) dari 1 − cos A = 2 sin²(A/2). Materi menyoroti syarat s = (a + b + c)/2 serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>s = (a + b + c)/2; sin(A/2) = √[ sin(s − b) sin(s − c) / (sin b sin c) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Stabil secara numerik ketika sudut A kecil (&lt; 90°). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga sama sisi a = b = c = 60°: s = 90°, s − b = 30° ⇒ sin(A/2) = √(0,25 / 0,75) = 1/√3 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!. Tantangan singkat: bandingkan keluaran 'Definisi setengah keliling s dan rumus sin(A/2)' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5A ('Definisi setengah keliling s dan rumus sin(A/2)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) ke 5B (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Definisi setengah keliling s dan rumus sin(A/2)': salah memetakan posisi komponen di dalam s = (a + b + c)/2.</p>

  </details>

  <details>
  <summary><h3>B. Rumus cos(A/2) dan tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Rumus cos(A/2) dan tan(A/2)' serta mengecek syarat Gunakan tan(A/2) agar stabil untuk semua sudut A ∈ (0°, 180°)!.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))). Poin kunci berawal dari identifikasi besaran pada Gunakan tan(A/2) agar stabil untuk semua sudut A ∈ (0°, 180°)!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(A/2) = √[ sin s sin(s − a) / (sin b sin c) ]; tan(A/2) = √[ sin(s − b) sin(s − c) / (sin s sin(s − a)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan tan(A/2) agar stabil untuk semua sudut A ∈ (0°, 180°)!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan(A/2) = √(0,25 / (1 · 0,5)) = 1/√2 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!. Uji mandiri: modifikasi satu sudut atau sisi pada 'Rumus cos(A/2) dan tan(A/2)', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5B ('Rumus cos(A/2) dan tan(A/2)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5A ke 5C (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah cos(A/2) = √[ sin s sin(s − a) / (sin b sin c) ].</p>

  </details>

  <details>
  <summary><h3>C. Rumus setengah sisi dari setengah jumlah sudut S</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Rumus setengah sisi dari setengah jumlah sudut S' dari S = (A + B + C)/2.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2. Penekanan hitungan di Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/√2)(1/√2) / (1/2) ] = 1 ⇒ a/2 = 45° ⇒ a = 90°!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = (A + B + C)/2; tan(a/2) = √[ −cos S cos(S − A) / (cos(S − B) cos(S − C)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Karena 90° &lt; S &lt; 270°, cos S selalu negatif sehingga −cos S &gt; 0!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/√2)(1/√2) / (1/2) ] = 1 ⇒ a/2 = 45° ⇒ a = 90°!. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5C ('Rumus setengah sisi dari setengah jumlah sudut S'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5B ke 5D (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Rumus setengah sisi dari setengah jumlah sudut S': melompati pemeriksaan hasil antara pada Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/√2)(1/√2) / (1/2) ] = 1 ⇒ a/2 = 45° ⇒ a = 90°!.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan dengan jari-jari lingkaran dalam r dan luar R_s</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Hubungan dengan jari-jari lingkaran dalam r dan luar R_s' dan konsekuensi numeriknya pada Hitung r dan R_s langsung dari SSS atau AAA tanpa mencari titik pusat di R³.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s. Bahasan merinci peran Hitung r dan R_s langsung dari SSS atau AAA tanpa mencari titik pusat di R³ pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan r = sin(s − a) tan(A/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hitung r dan R_s langsung dari SSS atau AAA tanpa mencari titik pusat di R³. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan r = √(0,5³ / 1) = √0,125 ≈ 0,3536 ⇒ r ≈ 19,47°!. Praktik langsung: selesaikan satu kasus baru bertema 'Hubungan dengan jari-jari lingkaran dalam r dan luar R_s' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5D ('Hubungan dengan jari-jari lingkaran dalam r dan luar R_s'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5C ke 5E (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Hubungan dengan jari-jari lingkaran dalam r dan luar R_s': mengabaikan syarat domain tan r = sin(s − a) tan(A/2).</p>

  </details>

  <details>
  <summary><h3>E. Rumus L'Huilier untuk lebihan sferis E dari SSS</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Rumus L'Huilier untuk lebihan sferis E dari SSS' mulai dari tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/2) ] sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!). Inti teknis: Gunakan ketika ketiga sisi diketahui untuk langsung menghitung luas R²E tanpa mencari satu sudut pun!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/2) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan ketika ketiga sisi diketahui untuk langsung menghitung luas R²E tanpa mencari satu sudut pun!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (a = b = c = 90°, s = 135°): tan(s/2) = tan 67,5° = √2 + 1, tan((s−a)/2) = tan 22,5° = √2 − 1 ⇒ tan(E/4) = √[(√2+1)(√2−1)³] = √[(√2−1)²] = √2 − 1 = tan 22,5° ⇒ E = 90°!. Tugas pembaca: kerjakan versi terbalik dari contoh 5E untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5E ('Rumus L'Huilier untuk lebihan sferis E dari SSS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5 menuju Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Rumus L'Huilier untuk lebihan sferis E dari SSS': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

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
  <p>Capaian belajar: menerapkan prinsip 'Empat Analogi Napier' terhadap kasus berbasis Dua analogi lainnya diperoleh secara dual (tukar sisi ↔ sudut, ganti cot dengan tan).</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan keempat persamaan tangen yang menghubungkan (A ± B)/2 dengan (a ± b)/2 dan C/2 atau c/2. Urutan sajian meliputi konsep, perumusan Dua analogi lainnya diperoleh secara dual (tukar sisi ↔ sudut, ganti cot dengan tan), dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((A+B)/2) = [cos((a−b)/2) / cos((a+b)/2)] cot(C/2); tan((A−B)/2) = [sin((a−b)/2) / sin((a+b)/2)] cot(C/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Dua analogi lainnya diperoleh secara dual (tukar sisi ↔ sudut, ganti cot dengan tan). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kasus SAS dengan a = 50°, b = 60°, dan C = 70° (C/2 = 35°, (a+b)/2 = 55°, (b−a)/2 = 5°). Analogi Napier memberi tan((B+A)/2) = (cos 5° / cos 55°) cot 35° ≈ (0,99619 / 0,57358) × 1,42815 ≈ 2,4803 ⇒ (B+A)/2 ≈ 68,04°; dan tan((B−A)/2) = (sin 5° / sin 55°) cot 35° ≈ (0,08716 / 0,81915) × 1,42815 ≈ 0,15195 ⇒ (B−A)/2 ≈ 8,64°. Jadi B ≈ 76,68° dan A ≈ 59,40°. Latihan cek: verifikasi kembali hasil 6A dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6A ('Empat Analogi Napier'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) ke 6B (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Empat Analogi Napier': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan SAS dengan Analogi Napier</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Menyelesaikan SAS dengan Analogi Napier' secara analitis menggunakan Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → hitung c dari analogi sisi atau hukum sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil. Diskusi menggabungkan teori Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → hitung c dari analogi sisi atau hukum sinus dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → hitung c dari analogi sisi atau hukum sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Cek aturan kuadran (A + B)/2 mengikuti tanda cos((a + b)/2)!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 50°, C = 60°: (a+b)/2 = 60°, (a−b)/2 = 10° ⇒ tan((A+B)/2) = (cos 10°/cos 60°) cot 30° ≈ 3,411 ⇒ (A+B)/2 ≈ 73,66°!. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6B ('Menyelesaikan SAS dengan Analogi Napier'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6A ke 6C (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Menyelesaikan SAS dengan Analogi Napier': keliru memilih tanda ± ketika mengevaluasi Cek aturan kuadran (A + B)/2 mengikuti tanda cos((a + b)/2)!.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan ASA dengan Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Menyelesaikan ASA dengan Analogi Napier dual memakai acuan tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b). Pokok bahasan berpusat pada tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Periksa tanda cos((A+B)/2) untuk menentukan apakah (a+b)/2 lancip atau tumpul. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kasus ASA dengan A = 50°, B = 70°, dan c = 60° (c/2 = 30°, (B+A)/2 = 60°, (B−A)/2 = 10°). Analogi Napier dual memberi tan((b+a)/2) = (cos 10° / cos 60°) tan 30° ≈ (0,98481 / 0,5) × 0,57735 ≈ 1,13716 ⇒ (b+a)/2 ≈ 48,67°; dan tan((b−a)/2) = (sin 10° / sin 60°) tan 30° ≈ (0,17365 / 0,86603) × 0,57735 ≈ 0,11576 ⇒ (b−a)/2 ≈ 6,60°. Jadi b ≈ 55,27° dan a ≈ 42,07°. Soal cepat: ganti data numerik 'Menyelesaikan ASA dengan Analogi Napier dual' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6C ('Menyelesaikan ASA dengan Analogi Napier dual'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6B ke 6D (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Menyelesaikan ASA dengan Analogi Napier dual': memakai intuisi geometri datar pada langkah Periksa tanda cos((A+B)/2) untuk menentukan apakah (a+b)/2 lancip atau tumpul.</p>

  </details>

  <details>
  <summary><h3>D. Empat Persamaan Delambre (Gauss)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Empat Persamaan Delambre (Gauss)' lalu memverifikasinya lewat sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi. Materi menyoroti syarat sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2) serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Membagi dua persamaan Delambre secara langsung menghasilkan keempat Analogi Napier!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: sin 90° / cos 45° = 1/(1/√2) = √2; cos 0° / cos 45° = √2 — cocok tepat!. Tantangan singkat: bandingkan keluaran 'Empat Persamaan Delambre (Gauss)' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6D ('Empat Persamaan Delambre (Gauss)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6C ke 6E (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Empat Persamaan Delambre (Gauss)': salah memetakan posisi komponen di dalam sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  </details>

  <details>
  <summary><h3>E. Contoh perbandingan Analogi Napier vs Hukum Kosinus</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Contoh perbandingan Analogi Napier vs Hukum Kosinus' serta mengecek syarat Analogi Napier mempertahankan presisi penuh untuk sudut A dan B.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°. Poin kunci berawal dari identifikasi besaran pada Analogi Napier mempertahankan presisi penuh untuk sudut A dan B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kosinus mengalami pembatalan digit pada cos a − cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Analogi Napier mempertahankan presisi penuh untuk sudut A dan B. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan pada segitiga sempit a = 12°, b = 10°, C = 15°: dengan Analogi Napier, (a+b)/2 = 11°, (a−b)/2 = 1°, C/2 = 7,5° memberi tan((A+B)/2) = (cos 1°/cos 11°) cot 7,5° ≈ 7,7388 ⇒ (A+B)/2 ≈ 82,64° dan tan((A−B)/2) = (sin 1°/sin 11°) cot 7,5° ≈ 0,6948 ⇒ (A−B)/2 ≈ 34,79°, sehingga A ≈ 117,43° dan B ≈ 47,85° tanpa pembatalan angka seperti pada rumus kosinus. Uji mandiri: modifikasi satu sudut atau sisi pada 'Contoh perbandingan Analogi Napier vs Hukum Kosinus', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6E ('Contoh perbandingan Analogi Napier vs Hukum Kosinus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 6 menuju Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah Hukum kosinus mengalami pembatalan digit pada cos a − cos b cos c.</p>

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
  <p>Target kompetensi: menguji hubungan 'Uji validitas SSS sebelum menghitung' dari Syarat perlu dan cukup eksistensi solusi tunggal.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 &lt; a, b, c &lt; 180°, a + b &gt; c, dan a + b + c &lt; 360°. Penekanan hitungan di Sisi (100°, 110°, 160°): keliling = 370° &gt; 360° ⇒ TIDAK ADA SEGITIGA!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu dan cukup eksistensi solusi tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Tolak langsung jika keliling ≥ 360° atau ada satu sisi ≥ jumlah dua lainnya. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisi (100°, 110°, 160°): keliling = 370° &gt; 360° ⇒ TIDAK ADA SEGITIGA!. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7A ('Uji validitas SSS sebelum menghitung'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) ke 7B (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Uji validitas SSS sebelum menghitung': melompati pemeriksaan hasil antara pada Sisi (100°, 110°, 160°): keliling = 370° &gt; 360° ⇒ TIDAK ADA SEGITIGA!.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sudut memakai hukum kosinus</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Menghitung ketiga sudut memakai hukum kosinus' dan konsekuensi numeriknya pada Simpan minimal 6 angka di belakang koma di langkah antara.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C. Bahasan merinci peran Simpan minimal 6 angka di belakang koma di langkah antara pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga perhitungan independen; nol ambiguitas kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Simpan minimal 6 angka di belakang koma di langkah antara. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: cos A = (0,3420 − 0,5·0,6428)/(0,8660·0,7660) ≈ 0,0311 ⇒ A ≈ 88,22°. Praktik langsung: selesaikan satu kasus baru bertema 'Menghitung ketiga sudut memakai hukum kosinus' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7B ('Menghitung ketiga sudut memakai hukum kosinus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7A ke 7C (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Menghitung ketiga sudut memakai hukum kosinus': mengabaikan syarat domain Tiga perhitungan independen.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung ketiga sudut memakai rumus tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Menghitung ketiga sudut memakai rumus tan(A/2)' mulai dari Hitung s = (a+b+c)/2 terlebih dahulu sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil. Inti teknis: Bandingkan akurasi dengan hukum kosinus untuk sisi &lt; 5°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung s = (a+b+c)/2 terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Bandingkan akurasi dengan hukum kosinus untuk sisi &lt; 5°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: s = 90°, s−a = 20°, s−b = 30°, s−c = 40° ⇒ tan(A/2) = √[(0,5·0,6428)/(1·0,3420)] ≈ 0,9694 ⇒ A ≈ 88,22°!. Tugas pembaca: kerjakan versi terbalik dari contoh 7C untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7C ('Menghitung ketiga sudut memakai rumus tan(A/2)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7B ke 7D (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Menghitung ketiga sudut memakai rumus tan(A/2)': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan lebihan sferis</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C &gt; 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Verifikasi residu hukum sinus dan lebihan sferis' terhadap kasus berbasis Bila |k_i − k_j| &lt; 0,0005, perhitungan sah.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C &gt; 180°. Urutan sajian meliputi konsep, perumusan Bila |k_i − k_j| &lt; 0,0005, perhitungan sah, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek juga E lewat rumus L'Huilier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Bila |k_i − k_j| &lt; 0,0005, perhitungan sah. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (70°, 60°, 50°): didapat A ≈ 88,22°, B ≈ 66,34°, C ≈ 52,70° ⇒ E = 27,26° &gt; 0!. Latihan cek: verifikasi kembali hasil 7D dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7D ('Verifikasi residu hukum sinus dan lebihan sferis'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7C ke 7E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Verifikasi residu hukum sinus dan lebihan sferis': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>E. Latihan SSS penuh dengan angka nyata</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Latihan SSS penuh dengan angka nyata' secara analitis menggunakan Hitung A, B, C, E, dan Luas = 100 E_rad.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm. Diskusi menggabungkan teori Hitung A, B, C, E, dan Luas = 100 E_rad dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung A, B, C, E, dan Luas = 100 E_rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Cek keliling = 190° &lt; 360° dan 65 + 45 = 110 &gt; 80 (valid!). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tampilkan semua tiga sudut dengan akurasi 0,01° beserta verifikasi rasio sinus. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7E ('Latihan SSS penuh dengan angka nyata'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 7 menuju Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) (Van Brummelen, 2013, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Latihan SSS penuh dengan angka nyata': keliru memilih tanda ± ketika mengevaluasi Cek keliling = 190° &lt; 360° dan 65 + 45 = 110 &gt; 80 (valid!).</p>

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
  <p>Pembaca sanggup menjelaskan Uji validitas AAA sebelum menghitung memakai acuan Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 &lt; A, B, C &lt; 180°, 180° &lt; A + B + C &lt; 540°, dan A + B − C &lt; 180°. Pokok bahasan berpusat pada Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Tolak segera jika E ≤ 0 atau salah satu sudut melampaui selisih/jumlah lainnya. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sudut (80°, 70°, 20°) gagal karena total = 170° &lt; 180° (E negatif!). Soal cepat: ganti data numerik 'Uji validitas AAA sebelum menghitung' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8A ('Uji validitas AAA sebelum menghitung'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) ke 8B (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Uji validitas AAA sebelum menghitung': memakai intuisi geometri datar pada langkah Tolak segera jika E ≤ 0 atau salah satu sudut melampaui selisih/jumlah lainnya.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sisi memakai hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Menghitung ketiga sisi memakai hukum kosinus sudut' lalu memverifikasinya lewat Solusi selalu tunggal dan bebas ambiguitas.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c. Materi menyoroti syarat Solusi selalu tunggal dan bebas ambiguitas serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi selalu tunggal dan bebas ambiguitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hati-hati pada tanda + di pembilang!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 100°, B = 90°, C = 80°: cos a = (−0,1736 + 0)/(1·0,9848) = −0,1763 ⇒ a ≈ 100,15°. Tantangan singkat: bandingkan keluaran 'Menghitung ketiga sisi memakai hukum kosinus sudut' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8B ('Menghitung ketiga sisi memakai hukum kosinus sudut'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8A ke 8C (Van Brummelen, 2013, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Menghitung ketiga sisi memakai hukum kosinus sudut': salah memetakan posisi komponen di dalam Solusi selalu tunggal dan bebas ambiguitas.</p>

  </details>

  <details>
  <summary><h3>C. Metode alternatif lewat segitiga kutub → SSS</h3></summary>

  <p><strong>Catatan:</strong> Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Metode alternatif lewat segitiga kutub → SSS' serta mengecek syarat Berguna jika kalkulator/program sudah memiliki fungsi SSS.</p>

  <h4>Poin bahasan</h4>
  <p>Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik. Poin kunci berawal dari identifikasi besaran pada Berguna jika kalkulator/program sudah memiliki fungsi SSS.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = 180°−A, b' = 180°−B, c' = 180°−C; akhir: a = 180° − A'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Berguna jika kalkulator/program sudah memiliki fungsi SSS. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (100°, 90°, 80°), sisi kutubnya adalah (80°, 90°, 100°) — sangat mudah dicek!. Uji mandiri: modifikasi satu sudut atau sisi pada 'Metode alternatif lewat segitiga kutub → SSS', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8C ('Metode alternatif lewat segitiga kutub → SSS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8B ke 8D (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah a' = 180°−A, b' = 180°−B, c' = 180°−C.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan keliling</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 &lt; a + b + c &lt; 360° dan rasio sin a/sin A sama untuk ketiganya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Verifikasi residu hukum sinus dan keliling' dari Cek pula pertidaksamaan a + b &gt; c.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 &lt; a + b + c &lt; 360° dan rasio sin a/sin A sama untuk ketiganya. Penekanan hitungan di Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek pula pertidaksamaan a + b &gt; c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Perhatikan bahwa luas sudah langsung diketahui dari A + B + C − 180° tanpa mencari sisi!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8D ('Verifikasi residu hukum sinus dan keliling'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8C ke 8E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Verifikasi residu hukum sinus dan keliling': melompati pemeriksaan hasil antara pada Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAA dengan satu sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Latihan AAA dengan satu sudut tumpul' dan konsekuensi numeriknya pada Hitung dengan hukum kosinus sudut dan verifikasi dengan rasio sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c). Bahasan merinci peran Hitung dengan hukum kosinus sudut dan verifikasi dengan rasio sinus pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total = 270° ∈ (180°, 540°); 110 + 85 − 75 = 120° &lt; 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hitung dengan hukum kosinus sudut dan verifikasi dengan rasio sinus. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan sisi terpanjang berhadapan dengan sudut terbesar A = 110°. Praktik langsung: selesaikan satu kasus baru bertema 'Latihan AAA dengan satu sudut tumpul' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8E ('Latihan AAA dengan satu sudut tumpul'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8 menuju Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Latihan AAA dengan satu sudut tumpul': mengabaikan syarat domain Total = 270° ∈ (180°, 540°).</p>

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
  <p>Keterampilan utama: merangkai langkah 'Alur SAS' mulai dari SAS selalu memiliki tepat satu solusi valid untuk b, c, A ∈ (0°, 180°) sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Dari (b, c, A): hitung a dengan hukum kosinus sisi, lalu hitung B dan C memakai hukum kosinus atau Analogi Napier. Inti teknis: Hindari memakai hukum sinus mentah untuk sudut B jika berisiko tumpul!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SAS selalu memiliki tepat satu solusi valid untuk b, c, A ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hindari memakai hukum sinus mentah untuk sudut B jika berisiko tumpul!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 70°, c = 50°, A = 60°: cos a = 0,3420·0,6428 + 0,9397·0,7660·0,5 ≈ 0,5797 ⇒ a ≈ 54,57°. Tugas pembaca: kerjakan versi terbalik dari contoh 9A untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9A ('Alur SAS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) ke 9B (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Alur SAS': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari jebakan sudut tumpul pada SAS</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Menghindari jebakan sudut tumpul pada SAS' terhadap kasus berbasis Hukum sinus aman hanya untuk sudut di hadapan sisi bukan terpanjang (selalu lancip!).</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul. Urutan sajian meliputi konsep, perumusan Hukum sinus aman hanya untuk sudut di hadapan sisi bukan terpanjang (selalu lancip!), dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu cari sudut terbesar (di hadapan sisi terbesar) memakai hukum kosinus!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hukum sinus aman hanya untuk sudut di hadapan sisi bukan terpanjang (selalu lancip!). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh a = 54,57°, b = 70°, c = 50°, maka B adalah sudut terbesar dan wajib dihitung via cos B. Latihan cek: verifikasi kembali hasil 9B dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9B ('Menghindari jebakan sudut tumpul pada SAS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9A ke 9C (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Menghindari jebakan sudut tumpul pada SAS': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>C. Alur ASA: hukum kosinus sudut → Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Alur ASA' secara analitis menggunakan ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, 180°).</p>

  <h4>Poin bahasan</h4>
  <p>Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus. Diskusi menggabungkan teori ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, 180°) dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan dualitas SAS via segitiga kutub bila diinginkan. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 75°, C = 60°, a = 80°: cos A = −0,2588·0,5 + 0,9659·0,8660·0,1736 ≈ 0,0158 ⇒ A ≈ 89,09°. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9C ('Alur ASA'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9B ke 9D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Alur ASA': keliru memilih tanda ± ketika mengevaluasi Gunakan dualitas SAS via segitiga kutub bila diinginkan.</p>

  </details>

  <details>
  <summary><h3>D. Dualisasi penuh antara SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Dualisasi penuh antara SAS dan ASA memakai acuan ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub. Pokok bahasan berpusat pada ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Suplemenkan balik hasil akhir. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dualisasi ASA ke SAS: ambil ASA (B = 50°, C = 70°, a = 60°). Bentuk segitiga kutub SAS dengan b' = 180° − 50° = 130°, c' = 180° − 70° = 110°, dan A' = 180° − 60° = 120°. Hitung cos a' = cos 130° cos 110° + sin 130° sin 110° cos 120° ≈ 0,21985 − 0,35992 = −0,14008 ⇒ a' ≈ 98,05°, sehingga sudut A = 180° − 98,05° = 81,95°. Soal cepat: ganti data numerik 'Dualisasi penuh antara SAS dan ASA' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9D ('Dualisasi penuh antara SAS dan ASA'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9C ke 9E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Dualisasi penuh antara SAS dan ASA': memakai intuisi geometri datar pada langkah Suplemenkan balik hasil akhir.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Latihan terpadu SAS dan ASA' lalu memverifikasinya lewat Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap. Materi menyoroti syarat Cek sin a/sin A = sin b/sin B = sin c/sin C serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Laporkan juga lebihan sferis E. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan terpadu: (i) SAS (a = 50°, b = 60°, C = 70°) memberi cos c = cos 50° cos 60° + sin 50° sin 60° cos 70° ≈ 0,32139 + 0,22690 = 0,54829 ⇒ c ≈ 56,75°; (ii) ASA (A = 50°, B = 70°, c = 60°) dari Analogi Napier memberi b ≈ 55,27°, a ≈ 42,07°, dan cos C = −cos 50° cos 70° + sin 50° sin 70° cos 60° ≈ 0,14008 ⇒ C ≈ 81,95°. Tantangan singkat: bandingkan keluaran 'Latihan terpadu SAS dan ASA' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9E ('Latihan terpadu SAS dan ASA'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 9 menuju Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Latihan terpadu SAS dan ASA': salah memetakan posisi komponen di dalam Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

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
  <p>Indikator tuntas: membuktikan kebenaran 'Mencari kandidat sudut B dari hukum sinus' serta mengecek syarat Jika k &gt; 1, langsung simpulkan 0 solusi!.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sin B = sin b sin A / sin a dan membagi analisis menjadi sin B &gt; 1, sin B = 1, dan sin B &lt; 1. Poin kunci berawal dari identifikasi besaran pada Jika k &gt; 1, langsung simpulkan 0 solusi!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1 (tumpul).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Jika k &gt; 1, langsung simpulkan 0 solusi!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 50°, A = 35°: sin B = 0,7660·0,5736 / 0,6428 ≈ 0,6835 ⇒ B_1 ≈ 43,12° dan B_2 ≈ 136,88°. Uji mandiri: modifikasi satu sudut atau sisi pada 'Mencari kandidat sudut B dari hukum sinus', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10A ('Mencari kandidat sudut B dari hukum sinus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) ke 10B (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1 (tumpul).</p>

  </details>

  <details>
  <summary><h3>B. Aturan uji validitas untuk B_1 dan B_2</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Aturan uji validitas untuk B_1 dan B_2' dari Syarat sah: (a − b)(A − B_i) &gt; 0 (atau keduanya nol).</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!. Penekanan hitungan di Pada contoh (a = 40°, b = 50°, A = 35°): karena a &lt; b (40° &lt; 50°), wajib A &lt; B! Cek B_1: 35° &lt; 43,12° (SAH!).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: (a − b)(A − B_i) &gt; 0 (atau keduanya nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Ini langsung berasal dari sifat a &gt; b ⇔ A &gt; B (Bab 8D Buku 20). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh (a = 40°, b = 50°, A = 35°): karena a &lt; b (40° &lt; 50°), wajib A &lt; B! Cek B_1: 35° &lt; 43,12° (SAH!). Cek B_2: 35° &lt; 136,88° (SAH!). Jadi ADA 2 SOLUSI!. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10B ('Aturan uji validitas untuk B_1 dan B_2'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10A ke 10C (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Aturan uji validitas untuk B_1 dan B_2': melompati pemeriksaan hasil antara pada Pada contoh (a = 40°, b = 50°, A = 35°): karena a &lt; b (40° &lt; 50°), wajib A &lt; B! Cek B_1: 35° &lt; 43,12° (SAH!).</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi c dan sudut C untuk masing-masing cabang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Mencari sisi c dan sudut C untuk masing-masing cabang' dan konsekuensi numeriknya pada Hitung terpisah untuk cabang 1 (B_1) dan cabang 2 (B_2).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji. Bahasan merinci peran Hitung terpisah untuk cabang 1 (B_1) dan cabang 2 (B_2) pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan((a−b)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hitung terpisah untuk cabang 1 (B_1) dan cabang 2 (B_2). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan a = 50°, b = 60°, A = 55°. Rasio sin B = (sin 60° sin 55°) / sin 50° ≈ 0,92616 memberi B_1 ≈ 67,84° dan B_2 ≈ 112,16°. Karena b &gt; a (60° &gt; 50°), kedua kandidat B_1 dan B_2 memenuhi B &gt; A sehingga terbentuk 2 solusi valid. Praktik langsung: selesaikan satu kasus baru bertema 'Mencari sisi c dan sudut C untuk masing-masing cabang' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10C ('Mencari sisi c dan sudut C untuk masing-masing cabang'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10B ke 10D (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Mencari sisi c dan sudut C untuk masing-masing cabang': mengabaikan syarat domain tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan((a−b)/2).</p>

  </details>

  <details>
  <summary><h3>D. Kondisi khusus 1 solusi dan 0 solusi</h3></summary>

  <p><strong>Catatan:</strong> Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Kondisi khusus 1 solusi dan 0 solusi' mulai dari Jika hanya satu dari B_1, B_2 lolos (a − b)(A − B_i) &gt; 0 ⇒ tepat 1 solusi sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b. Inti teknis: Hati-hati bila a = 90° atau b = 90° (uji khusus).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya satu dari B_1, B_2 lolos (a − b)(A − B_i) &gt; 0 ⇒ tepat 1 solusi; jika keduanya gagal ⇒ 0 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hati-hati bila a = 90° atau b = 90° (uji khusus). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan a = 60°, b = 50°, dan A = 70° (SSA). Diperoleh sin B = (sin 50° sin 70°) / sin 60° ≈ (0,76604 × 0,93969) / 0,86603 ≈ 0,83120, sehingga B_1 ≈ 56,22° dan B_2 ≈ 123,78°. Karena a &gt; b (60° &gt; 50°), wajib A &gt; B; sebab B_2 = 123,78° &gt; 70°, maka B_2 ditolak dan hanya ada 1 solusi valid (B ≈ 56,22°). Tugas pembaca: kerjakan versi terbalik dari contoh 10D untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10D ('Kondisi khusus 1 solusi dan 0 solusi'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10C ke 10E (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Kondisi khusus 1 solusi dan 0 solusi': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>E. Gambaran geometris perpotongan busur lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Gambaran geometris perpotongan busur lingkaran kecil' terhadap kasus berbasis Visualisasi ini persis analog dengan kasus SSA segitiga datar — bedanya pada bola bisa juga terjadi karena lengkungan tutup 180°.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik. Urutan sajian meliputi konsep, perumusan Visualisasi ini persis analog dengan kasus SSA segitiga datar — bedanya pada bola bisa juga terjadi karena lengkungan tutup 180°, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong harus berada pada sisi depan sinar AB (0 &lt; c &lt; 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Visualisasi ini persis analog dengan kasus SSA segitiga datar — bedanya pada bola bisa juga terjadi karena lengkungan tutup 180°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 70°, A = 65°, hitung sin B = (sin 70° sin 65°) / sin 40° ≈ 1,3250 &gt; 1. Karena tidak ada sudut real dengan sinus &gt; 1, kasus ini memiliki 0 solusi. Latihan cek: verifikasi kembali hasil 10E dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10E ('Gambaran geometris perpotongan busur lingkaran kecil'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 10 menuju Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Gambaran geometris perpotongan busur lingkaran kecil': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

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
  <p>Kompetensi akhir: menyelesaikan persoalan 'Reduksi AAS menjadi SSA pada segitiga kutub' secara analitis menggunakan a' = π − A, b' = π − B, A' = π − a.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa AAS(A, B, a) tepat ekuivalen dengan SSA(a', b', A') pada segitiga kutub. Diskusi menggabungkan teori a' = π − A, b' = π − B, A' = π − a dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = π − A, b' = π − B, A' = π − a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Selesaikan SSA kutub (Bab 10) lalu suplemenkan balik setiap solusi valid. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 70°, B = 60°, a = 55°, hitung sin b = (sin 55° sin 60°) / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° dan b_2 ≈ 130,98°. Karena B &lt; A, wajib b &lt; a sehingga b_2 ditolak dan tersisa 1 solusi b ≈ 49,02°. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11A ('Reduksi AAS menjadi SSA pada segitiga kutub'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) ke 11B (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Reduksi AAS menjadi SSA pada segitiga kutub': keliru memilih tanda ± ketika mengevaluasi Selesaikan SSA kutub (Bab 10) lalu suplemenkan balik setiap solusi valid.</p>

  </details>

  <details>
  <summary><h3>B. Mencari kandidat sisi b dari hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) &gt; 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Mencari kandidat sisi b dari hukum sinus memakai acuan b_1 = arcsin(k), b_2 = 180° − b_1.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) &gt; 0. Pokok bahasan berpusat pada b_1 = arcsin(k), b_2 = 180° − b_1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b_1 = arcsin(k), b_2 = 180° − b_1; sah ⇔ (A − B)(a − b_i) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Jika k &gt; 1 ⇒ 0 solusi. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 50°, B = 65°, a = 40°: sin b = sin 40° sin 65° / sin 50° ≈ 0,7605 ⇒ b_1 ≈ 49,51°, b_2 ≈ 130,49°. Karena A &lt; B, wajib a &lt; b: keduanya &gt; 40° ⇒ 2 solusi!. Soal cepat: ganti data numerik 'Mencari kandidat sisi b dari hukum sinus' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11B ('Mencari kandidat sisi b dari hukum sinus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11A ke 11C (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Mencari kandidat sisi b dari hukum sinus': memakai intuisi geometri datar pada langkah Jika k &gt; 1 ⇒ 0 solusi.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung sisi c dan sudut C pada tiap cabang valid</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Menghitung sisi c dan sudut C pada tiap cabang valid' lalu memverifikasinya lewat tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i. Materi menyoroti syarat tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2) serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Periksa bahwa C_i &gt; 0° dan E_i &gt; 0°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus A = 65°, B = 80°, a = 70°: sin b = (sin 70° sin 80°) / sin 65° ≈ 1,021 &gt; 1 ⇒ tidak ada solusi valid (0 solusi). Tantangan singkat: bandingkan keluaran 'Menghitung sisi c dan sudut C pada tiap cabang valid' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11C ('Menghitung sisi c dan sudut C pada tiap cabang valid'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11B ke 11D (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Menghitung sisi c dan sudut C pada tiap cabang valid': salah memetakan posisi komponen di dalam tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan penting dengan AAS bidang datar</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Perbedaan penting dengan AAS bidang datar' serta mengecek syarat Jangan pernah menganggap dua sudut langsung menentukan sudut ketiga di bola.</p>

  <h4>Poin bahasan</h4>
  <p>Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!. Poin kunci berawal dari identifikasi besaran pada Jangan pernah menganggap dua sudut langsung menentukan sudut ketiga di bola.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Datar: AAS tunggal. Sferis: AAS bisa 0, 1, atau 2 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Jangan pernah menganggap dua sudut langsung menentukan sudut ketiga di bola. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A = 50°, B = 75°, a = 38°: sin b = (sin 38° sin 75°) / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08°. Kedua kandidat memenuhi b &gt; a sehingga diperoleh 2 solusi valid. Uji mandiri: modifikasi satu sudut atau sisi pada 'Perbedaan penting dengan AAS bidang datar', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11D ('Perbedaan penting dengan AAS bidang datar'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11C ke 11E (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah Datar: AAS tunggal. Sferis: AAS bisa 0, 1, atau 2 solusi!.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAS lengkap</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Latihan AAS lengkap' dari Verifikasi syarat (A − B)(a − b_i) &gt; 0 dan hitung rasio sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS. Penekanan hitungan di Latihan AAS: (i) 1 solusi untuk A = 70°, B = 60°, a = 55°: sin b = sin 55° sin 60° / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° valid (b_2 ≈ 130,98° ditolak karena B &lt; A); (ii) 2 solusi untuk A = 50°, B = 75°, a = 38°: sin b = sin 38° sin 75° / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08° keduanya memenuhi (A − B)(a − b_i) &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi syarat (A − B)(a − b_i) &gt; 0 dan hitung rasio sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hitung luas kedua solusi bila ada 2 cabang. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan AAS: (i) 1 solusi untuk A = 70°, B = 60°, a = 55°: sin b = sin 55° sin 60° / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° valid (b_2 ≈ 130,98° ditolak karena B &lt; A); (ii) 2 solusi untuk A = 50°, B = 75°, a = 38°: sin b = sin 38° sin 75° / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08° keduanya memenuhi (A − B)(a − b_i) &gt; 0. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11E ('Latihan AAS lengkap'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11 menuju Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Latihan AAS lengkap': melompati pemeriksaan hasil antara pada Latihan AAS: (i) 1 solusi untuk A = 70°, B = 60°, a = 55°: sin b = sin 55° sin 60° / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° valid (b_2 ≈ 130,98° ditolak karena B &lt; A); (ii) 2 solusi untuk A = 50°, B = 75°, a = 38°: sin b = sin 38° sin 75° / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08° keduanya memenuhi (A − B)(a − b_i) &gt; 0.</p>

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
  <p>Fokus penguasaan: membedakan sifat 'Tabel matriks 6 kasus' dan konsekuensi numeriknya pada Gunakan tabel ini sebagai halaman referensi cepat saat memecahkan soal.</p>

  <h4>Poin bahasan</h4>
  <p>Merangkum dalam satu tabel: input, jumlah solusi, langkah 1, langkah 2, dan potensi ambiguitas. Bahasan merinci peran Gunakan tabel ini sebagai halaman referensi cepat saat memecahkan soal pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>4 kasus selalu tunggal (SSS, AAA, SAS, ASA) dan 2 kasus ambigu (SSA, AAS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan tabel ini sebagai halaman referensi cepat saat memecahkan soal. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan tiga sisi a = 40°, b = 50°, c = 60°: langsung pilih hukum kosinus sisi untuk memperoleh sudut A (cos A = 0,6830 ⇒ A ≈ 46,92°), lalu B dan C. Praktik langsung: selesaikan satu kasus baru bertema 'Tabel matriks 6 kasus' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12A ('Tabel matriks 6 kasus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) ke 12B (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Tabel matriks 6 kasus': mengabaikan syarat domain 4 kasus selalu tunggal (SSS, AAA, SAS, ASA) dan 2 kasus ambigu (SSA, AAS).</p>

  </details>

  <details>
  <summary><h3>B. Diagram alur pemilihan rumus berdasarkan ukuran sudut</h3></summary>

  <p><strong>Catatan:</strong> Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Diagram alur pemilihan rumus berdasarkan ukuran sudut' mulai dari Sudut normal (10°–170°) → hukum kosinus/sinus. Sudut sangat kecil (&lt; 5°) → setengah sudut / haversine sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem). Inti teknis: Selalu hindari pembatalan angka desimal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut normal (10°–170°) → hukum kosinus/sinus. Sudut sangat kecil (&lt; 5°) → setengah sudut / haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Selalu hindari pembatalan angka desimal. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga navigasi jarak pendek (&lt; 100 km), beralihlah ke rumus setengah sudut atau haversine (Buku 23). Tugas pembaca: kerjakan versi terbalik dari contoh 12B untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12B ('Diagram alur pemilihan rumus berdasarkan ukuran sudut'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12A ke 12C (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Diagram alur pemilihan rumus berdasarkan ukuran sudut': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>C. Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga</h3></summary>

  <p><strong>Catatan:</strong> Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut &gt; 180°, (3) konsistensi rasio hukum sinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga' terhadap kasus berbasis Jangan pernah menyerahkan jawaban akhir tanpa menjalankan ketiga cek.</p>

  <h4>Poin bahasan</h4>
  <p>Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut &gt; 180°, (3) konsistensi rasio hukum sinus. Urutan sajian meliputi konsep, perumusan Jangan pernah menyerahkan jawaban akhir tanpa menjalankan ketiga cek, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga cek ini menangkap &gt; 95% kesalahan hitung tanda atau kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Jangan pernah menyerahkan jawaban akhir tanpa menjalankan ketiga cek. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi 3 tahap pada SAS (b = 50°, c = 60°, A = 70° → a ≈ 59,59°, B ≈ 51,61°, C ≈ 72,33°): (1) cek pertidaksamaan sisi: 50° + 59,59° &gt; 60° (lulus); (2) cek jumlah sudut: 70° + 51,61° + 72,33° = 193,94° &gt; 180° (lulus); (3) cek rasio sinus: sin a/sin A ≈ 0,918, sin b/sin B ≈ 0,977 — sesuaikan pembulatan sudut hingga ketiga rasio konsisten. Latihan cek: verifikasi kembali hasil 12C dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12C ('Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12B ke 12D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>D. Menangani kasus degenerat atau siku-siku yang muncul di tengah</h3></summary>

  <p><strong>Catatan:</strong> Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Menangani kasus degenerat atau siku-siku yang muncul di tengah' secara analitis menggunakan Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan lebih jernih.</p>

  <h4>Poin bahasan</h4>
  <p>Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21. Diskusi menggabungkan teori Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan lebih jernih dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan lebih jernih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Periksa tanda 90° sejak awal membaca soal. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal oblik yang ternyata memiliki sudut A = 90° (a = 60°, b = 45°), seluruh hukum kosinus langsung menyederhana ke aturan Napier siku-siku: cos 60° = cos 45° cos c ⇒ cos c = 0,70711 ⇒ c ≈ 45,00° tanpa perlu Analogi Napier. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12D ('Menangani kasus degenerat atau siku-siku yang muncul di tengah'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12C ke 12E (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Menangani kasus degenerat atau siku-siku yang muncul di tengah': keliru memilih tanda ± ketika mengevaluasi Periksa tanda 90° sejak awal membaca soal.</p>

  </details>

  <details>
  <summary><h3>E. Latihan klasifikasi cepat 6 konfigurasi</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Latihan klasifikasi cepat 6 konfigurasi memakai acuan Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Poin bahasan</h4>
  <p>Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda. Pokok bahasan berpusat pada Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Tandai secara tegas mana yang memiliki risiko 2 solusi. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data (a = 60°, b = 60°, c = 60°), mengenali simetri sama sisi menghemat langkah: langsung cos A = 1/3 ⇒ A = B = C ≈ 70,53° tanpa menghitung tiga rumus terpisah. Soal cepat: ganti data numerik 'Latihan klasifikasi cepat 6 konfigurasi' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12E ('Latihan klasifikasi cepat 6 konfigurasi'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 12 menuju Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Latihan klasifikasi cepat 6 konfigurasi': memakai intuisi geometri datar pada langkah Tandai secara tegas mana yang memiliki risiko 2 solusi.</p>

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
  <p>Sasaran subbab: menurunkan hasil 'Menerjemahkan dua kota menjadi konfigurasi SAS' lalu memverifikasinya lewat cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan dua kota A(φ_A, λ_A) dan B(φ_B, λ_B) ke sisi b = 90° − φ_A, c = 90° − φ_B, dan sudut apit Δλ = |λ_A − λ_B|. Materi menyoroti syarat cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ) serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Rumus ini adalah terjemahan langsung hukum kosinus sisi Bab 1A karena cos(90°−φ) = sin φ dan sin(90°−φ) = cos φ!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(0°, 0°) dan B(0°, 90°T): cos d = 0 + 1·1·0 = 0 ⇒ d = 90° = 5.400 mil laut ≈ 10.008 km!. Tantangan singkat: bandingkan keluaran 'Menerjemahkan dua kota menjadi konfigurasi SAS' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau jarak 13A ('Menerjemahkan dua kota menjadi konfigurasi SAS'); azimuth/navigasi penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) ke 13B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Menerjemahkan dua kota menjadi konfigurasi SAS': salah memetakan posisi komponen di dalam cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Buku 23 memerlukan rumus haversine?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Mengapa Buku 23 memerlukan rumus haversine?' serta mengecek syarat Penjelasan lengkap, penurunan, dan perhitungan rute diberikan di Buku 23.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi. Poin kunci berawal dari identifikasi besaran pada Penjelasan lengkap, penurunan, dan perhitungan rute diberikan di Buku 23.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) dengan hav(θ) = sin²(θ/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Penjelasan lengkap, penurunan, dan perhitungan rute diberikan di Buku 23. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak 1 km, cos d ≈ 0,999999988, sedangkan sin²(d/2) tetap tajam dan bebas kehilangan digit!. Uji mandiri: modifikasi satu sudut atau sisi pada 'Mengapa Buku 23 memerlukan rumus haversine?', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau jarak 13B ('Mengapa Buku 23 memerlukan rumus haversine?'); azimuth/navigasi penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13A ke 13C (Van Brummelen, 2013, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) dengan hav(θ) = sin²(θ/2).</p>

  </details>

  <details>
  <summary><h3>C. Sudut haluan awal sebagai sudut B pada segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Sudut haluan awal sebagai sudut B pada segitiga kutub' dari cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / sin Δλ.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian. Penekanan hitungan di Untuk jarak dua titik sangat dekat Δφ = 0,001° dan Δλ = 0,001° di khatulistiwa, rumus kosinus memberi cos d ≈ 0,9999999997 (rawan pembulatan), sedangkan haversine memberi d ≈ 0,001414° ≈ 157 m secara stabil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / sin Δλ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Arah lengkap dan perubahan haluan sepanjang rute dibahas di Buku 23. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jarak dua titik sangat dekat Δφ = 0,001° dan Δλ = 0,001° di khatulistiwa, rumus kosinus memberi cos d ≈ 0,9999999997 (rawan pembulatan), sedangkan haversine memberi d ≈ 0,001414° ≈ 157 m secara stabil. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau jarak 13C ('Sudut haluan awal sebagai sudut B pada segitiga kutub'); azimuth/navigasi penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13B ke 13D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Sudut haluan awal sebagai sudut B pada segitiga kutub': melompati pemeriksaan hasil antara pada Untuk jarak dua titik sangat dekat Δφ = 0,001° dan Δλ = 0,001° di khatulistiwa, rumus kosinus memberi cos d ≈ 0,9999999997 (rawan pembulatan), sedangkan haversine memberi d ≈ 0,001414° ≈ 157 m secara stabil.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan jarak satu contoh dua kota</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Perhitungan jarak satu contoh dua kota' dan konsekuensi numeriknya pada Hitung dengan ketelitian 5 desimal: cos d = sin φ_1 sin φ_2 + cos φ_1 cos φ_2 cos(Δλ).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus. Bahasan merinci peran Hitung dengan ketelitian 5 desimal: cos d = sin φ_1 sin φ_2 + cos φ_1 cos φ_2 cos(Δλ) pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Hitung dengan ketelitian 5 desimal: cos d = sin φ_1 sin φ_2 + cos φ_1 cos φ_2 cos(Δλ). Langkah 2: lalu kalikan sudut d (radian) dengan R = 6.371 km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute Jakarta (φ_1 = −6,20°, λ_1 = 106,85°) ke Tokyo (φ_2 = 35,68°, λ_2 = 139,69°, Δλ = 32,84°): sin(−6,20°) sin(35,68°) = (−0,10799)(0,58326) = −0,06299; cos(−6,20°) cos(35,68°) cos(32,84°) = (0,99415)(0,81229)(0,84019) = 0,67848; jumlah cos d = 0,61549 ⇒ d ≈ 52,01° ≈ 0,9078 rad. Jarak lingkaran besar ≈ 6.371 × 0,9078 ≈ 5.783 km. Praktik langsung: selesaikan satu kasus baru bertema 'Perhitungan jarak satu contoh dua kota' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau jarak 13D ('Perhitungan jarak satu contoh dua kota'); azimuth/navigasi penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13C ke 13E (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Perhitungan jarak satu contoh dua kota': mengabaikan syarat domain φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 23</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Batas cakupan dengan Buku 23' mulai dari Buku 22 berhenti pada penurunan hukum umum sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23. Inti teknis: Gunakan contoh Jakarta–Tokyo semata sebagai motivasi nyata hukum kosinus SAS.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 berhenti pada penurunan hukum umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan contoh Jakarta–Tokyo semata sebagai motivasi nyata hukum kosinus SAS. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak lingkaran besar Jakarta–Tokyo (d ≈ 52,01° ≈ 5.783 km) dihitung di Buku 22 dengan hukum kosinus sisi; rincian azimuth awal, titik puncak lintasan, dan waypoints pelayaran dibahas tuntas di Buku 23. Tugas pembaca: kerjakan versi terbalik dari contoh 13E untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau jarak 13E ('Batas cakupan dengan Buku 23'); azimuth/navigasi penuh di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 13 menuju Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) (Van Brummelen, 2013, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Batas cakupan dengan Buku 23': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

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
  <p>Capaian belajar: menerapkan prinsip 'Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)' terhadap kasus berbasis Rumus ini juga merupakan terjemahan langsung hukum kosinus sisi Bab 1A!.</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan sisi kolatitude PZ = 90°−φ, kodeklinasi PS = 90°−δ, jarak zenit ZS = 90°−h, dan sudut jam H. Urutan sajian meliputi konsep, perumusan Rumus ini juga merupakan terjemahan langsung hukum kosinus sisi Bab 1A!, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin φ sin δ + cos φ cos δ cos H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Rumus ini juga merupakan terjemahan langsung hukum kosinus sisi Bab 1A!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada meridian atas (H = 0°): sin h = sin φ sin δ + cos φ cos δ = cos(φ − δ) ⇒ h = 90° − |φ − δ|!. Latihan cek: verifikasi kembali hasil 14A dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau PZS 14A ('Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)'); koordinat langit rinci di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) ke 14B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tinggi matahari saat tengah hari</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Menghitung tinggi matahari saat tengah hari' secara analitis menggunakan sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84°.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°). Diskusi menggabungkan teori sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84° dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Tinggi maksimum matahari selalu terjadi di H = 0°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat matahari tepat di atas kepala (zenit), φ = δ sehingga h = 90°!. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau PZS 14B ('Menghitung tinggi matahari saat tengah hari'); koordinat langit rinci di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14A ke 14C (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Menghitung tinggi matahari saat tengah hari': keliru memilih tanda ± ketika mengevaluasi Tinggi maksimum matahari selalu terjadi di H = 0°.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan formula empat bagian untuk azimut bintang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Menggunakan formula empat bagian untuk azimut bintang memakai acuan Formula empat bagian untuk azimut bintang A (diukur dari utara) pada segitiga PZS dengan lintang φ, deklinasi δ, dan sudut jam H adalah: cot A = (cos φ tan δ − sin φ cos H) / sin H, ekuivalen dengan sin φ cos H = cos φ tan δ − sin H cot A.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali. Pokok bahasan berpusat pada Formula empat bagian untuk azimut bintang A (diukur dari utara) pada segitiga PZS dengan lintang φ, deklinasi δ, dan sudut jam H adalah: cot A = (cos φ tan δ − sin φ cos H) / sin H, ekuivalen dengan sin φ cos H = cos φ tan δ − sin H cot A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula empat bagian untuk azimut bintang A (diukur dari utara) pada segitiga PZS dengan lintang φ, deklinasi δ, dan sudut jam H adalah: cot A = (cos φ tan δ − sin φ cos H) / sin H, ekuivalen dengan sin φ cos H = cos φ tan δ − sin H cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Substitusikan φ, δ, dan H ke pembilang cos φ tan δ − sin φ cos H dan penyebut sin H, lalu gunakan atan2 untuk menentukan kuadran azimut A secara tepat. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada φ = 30°, δ = 20°, dan H = 45°: cos 30° tan 20° − sin 30° cos 45° = (0,86603)(0,36397) − (0,5)(0,70711) = 0,31521 − 0,35355 = −0,03834. Dibagi sin 45° = 0,70711 memberi cot A ≈ −0,05422 ⇒ A ≈ 93,10° (atau 266,90° sesuai tanda barat/timur sudut jam H). Soal cepat: ganti data numerik 'Menggunakan formula empat bagian untuk azimut bintang' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau PZS 14C ('Menggunakan formula empat bagian untuk azimut bintang'); koordinat langit rinci di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14B ke 14D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Menggunakan formula empat bagian untuk azimut bintang': memakai intuisi geometri datar pada langkah Substitusikan φ, δ, dan H ke pembilang cos φ tan δ − sin φ cos H dan penyebut sin H, lalu gunakan atan2 untuk menentukan kuadran azimut A secara tepat.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kasus bintang sirkumpolar (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Menghitung kasus bintang sirkumpolar (pratinjau)' lalu memverifikasinya lewat Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ).</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk. Materi menyoroti syarat Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ) serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Jika h_min &gt; 0, bintang selalu tampak sepanjang malam. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk bintang dengan δ = 15° dan lintang φ = 30°, saat terbit (h = 0°) hukum kosinus memberi cos H_0 = −tan 30° tan 15° ≈ −0,1547 ⇒ H_0 ≈ 98,90° (lama siang ≈ 13 jam 11 menit). Tantangan singkat: bandingkan keluaran 'Menghitung kasus bintang sirkumpolar (pratinjau)' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau PZS 14D ('Menghitung kasus bintang sirkumpolar (pratinjau)'); koordinat langit rinci di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14C ke 14E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Menghitung kasus bintang sirkumpolar (pratinjau)': salah memetakan posisi komponen di dalam Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ).</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 24</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Batas cakupan dengan Buku 24' serta mengecek syarat Berpindah ke Buku 24 setelah menguasai seluruh 6 kasus penyelesaian.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24. Poin kunci berawal dari identifikasi besaran pada Berpindah ke Buku 24 setelah menguasai seluruh 6 kasus penyelesaian.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 fokus pada rumus trigonometri murninya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Berpindah ke Buku 24 setelah menguasai seluruh 6 kasus penyelesaian. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga PZS dengan φ = 30°, δ = 20°, H = 45°: cos z = sin 30° sin 20° + cos 30° cos 20° cos 45° ≈ 0,7465 ⇒ z ≈ 41,71° (tinggi bintang h ≈ 48,29°). Uji mandiri: modifikasi satu sudut atau sisi pada 'Batas cakupan dengan Buku 24', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Pratinjau PZS 14E ('Batas cakupan dengan Buku 24'); koordinat langit rinci di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14 menuju Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah Buku 22 fokus pada rumus trigonometri murninya.</p>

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
  <p>Target kompetensi: menguji hubungan 'Pembatalan angka (catastrophic cancellation) pada hukum kosinus' dari Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak digit depan saling menghilangkan.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan mengapa cos a = cos b cos c + sin b sin c cos A kehilangan ketelitian saat a ≈ 0° atau a ≈ 180°. Penekanan hitungan di Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting agar akurat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak digit depan saling menghilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Solusi: ubah ke rumus sinus kuadrat setengah sudut (haversine)!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting agar akurat. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15A ('Pembatalan angka (catastrophic cancellation) pada hukum kosinus'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) ke 15B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Pembatalan angka (catastrophic cancellation) pada hukum kosinus': melompati pemeriksaan hasil antara pada Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting agar akurat.</p>

  </details>

  <details>
  <summary><h3>B. Keunggulan mutlak rumus tan(A/2) pada SSS</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Keunggulan mutlak rumus tan(A/2) pada SSS' dan konsekuensi numeriknya pada Gunakan tan(A/2) sebagai pilihan default untuk implementasi perangkat lunak SSS.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul. Bahasan merinci peran Gunakan tan(A/2) sebagai pilihan default untuk implementasi perangkat lunak SSS pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−a))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan tan(A/2) sebagai pilihan default untuk implementasi perangkat lunak SSS. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada SSS sangat lancip (a = 0,02 rad, b = 0,02 rad, c = 0,03 rad, s = 0,035 rad), hukum kosinus menghasilkan cos A ≈ 0,4375 dengan kehilangan angka berarti, sedangkan rumus setengah sudut tan(A/2) = √(sin(s−b)sin(s−c)/(sin s sin(s−a))) hanya memakai sinus sudut kecil sehingga stabil hingga presisi penuh mesin. Praktik langsung: selesaikan satu kasus baru bertema 'Keunggulan mutlak rumus tan(A/2) pada SSS' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15B ('Keunggulan mutlak rumus tan(A/2) pada SSS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15A ke 15C (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Keunggulan mutlak rumus tan(A/2) pada SSS': mengabaikan syarat domain tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−a))].</p>

  </details>

  <details>
  <summary><h3>C. Kapan hukum sinus gagal memberi presisi tinggi?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Kapan hukum sinus gagal memberi presisi tinggi?' mulai dari Selisih kecil Δy = 0,0001 pada y = 0,9999 menggeser sudut sebesar 0,8°! sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar. Inti teknis: Gunakan cos atau tan bila sudut dugaan berada di kisaran 80°–100°.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecil Δy = 0,0001 pada y = 0,9999 menggeser sudut sebesar 0,8°!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan cos atau tan bila sudut dugaan berada di kisaran 80°–100°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inilah sebabnya pada segitiga hampir siku-siku, rumus kosinus jauh lebih dapat dipercaya daripada hukum sinus. Tugas pembaca: kerjakan versi terbalik dari contoh 15C untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15C ('Kapan hukum sinus gagal memberi presisi tinggi?'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15B ke 15D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Kapan hukum sinus gagal memberi presisi tinggi?': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>D. Menangani pembulatan argumen sedikit di luar [−1, 1]</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Menangani pembulatan argumen sedikit di luar [−1, 1]' terhadap kasus berbasis Lakukan clamp hanya jika kelebihan &lt; 10⁻⁶.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002. Urutan sajian meliputi konsep, perumusan Lakukan clamp hanya jika kelebihan &lt; 10⁻⁶, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_aman = max(−1, min(1, x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Lakukan clamp hanya jika kelebihan &lt; 10⁻⁶. Langkah 2: bila lebih besar, data input memang tidak valid!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada komputer IEEE-754, galat pembulatan dapat menghasilkan argumen cos A = 1,0000002 sehingga memicu galat domain NaN pada arccos(1,0000002). Menerapkan penjepit clamp(x, −1, 1) mengubah nilai menjadi tepat 1,0 sehingga mengembalikan A = 0° secara aman. Latihan cek: verifikasi kembali hasil 15D dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15D ('Menangani pembulatan argumen sedikit di luar [−1, 1]'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15C ke 15E (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Menangani pembulatan argumen sedikit di luar [−1, 1]': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan akurasi dua metode</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Latihan membandingkan akurasi dua metode' secara analitis menggunakan Bandingkan hasil 6 digit dengan 4 digit.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2). Diskusi menggabungkan teori Bandingkan hasil 6 digit dengan 4 digit dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan hasil 6 digit dengan 4 digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Lihat betapa tajam penurunan galat pada rumus setengah sudut. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga datar hampir tepat, hasil keduanya mendekati nilai kosinus datar 44,42°. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15E ('Latihan membandingkan akurasi dua metode'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15 menuju Bab 16 (Identitas Tambahan dan Dualitas Kompleks) (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Latihan membandingkan akurasi dua metode': keliru memilih tanda ± ketika mengevaluasi Lihat betapa tajam penurunan galat pada rumus setengah sudut.</p>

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
  <p>Pembaca sanggup menjelaskan Aturan sin²(a/2) versi kosinus sisi (fondasi haversine) memakai acuan hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin²(a/2) = sin²((b−c)/2) + sin b sin c sin²(A/2) langsung dari hukum kosinus sisi. Pokok bahasan berpusat pada hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan identitas cos x = 1 − 2 sin²(x/2) pada kedua sisi hukum kosinus. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sisi kecil a = 0,1 rad, b = 0,15 rad, C = 60°, rumus sferis eksak memberi c ≈ 0,13229 rad, selisih tipis dari hukum kosinus datar √(0,01 + 0,0225 − 0,015) = 0,13229 rad hingga 5 desimal. Soal cepat: ganti data numerik 'Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16A ('Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) ke 16B (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)': memakai intuisi geometri datar pada langkah Gunakan identitas cos x = 1 − 2 sin²(x/2) pada kedua sisi hukum kosinus.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Menelaus sferis (pengantar singkat)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Teorema Menelaus sferis (pengantar singkat)' lalu memverifikasinya lewat (sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  <h4>Poin bahasan</h4>
  <p>Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal. Materi menyoroti syarat (sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1 serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Ini adalah rumus tertua di seluruh sejarah trigonometri sferis (Menelaus, ~100 M)!. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Menelaus sferis: ambil segitiga sferis dengan titik potong transversal membagi sisi menjadi pasangan (AD = 30°, DB = 30°), (BE = 40°, EC = 20°), dan perbandingan luar sin CF / sin FA ditentukan tepat oleh (sin 30°/sin 30°) × (sin 40°/sin 20°) × (sin CF/sin FA) = 1 ⇒ sin CF / sin FA = sin 20° / sin 40° ≈ 0,5321. Tantangan singkat: bandingkan keluaran 'Teorema Menelaus sferis (pengantar singkat)' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16B ('Teorema Menelaus sferis (pengantar singkat)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16A ke 16C (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Teorema Menelaus sferis (pengantar singkat)': salah memetakan posisi komponen di dalam (sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Ceva sferis (konkurensi garis besar)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan kebenaran 'Teorema Ceva sferis (konkurensi garis besar)' serta mengecek syarat Berlaku sebagai alat bukti bahwa garis berat dan garis bagi berpotongan di satu titik.</p>

  <h4>Poin bahasan</h4>
  <p>Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga. Poin kunci berawal dari identifikasi besaran pada Berlaku sebagai alat bukti bahwa garis berat dan garis bagi berpotongan di satu titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · sin(∠ACF)/sin(∠FCB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Berlaku sebagai alat bukti bahwa garis berat dan garis bagi berpotongan di satu titik. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Ceva sferis: pada segitiga sferis sama sisi dengan tiga garis besar berat (sudut puncak terbagi sama besar 35° dan 35°), hasil kali rasio sinus ketiga pasangan sudut adalah (sin 35°/sin 35°) × (sin 35°/sin 35°) × (sin 35°/sin 35°) = 1, memverifikasi kekonkurenan secara eksak. Uji mandiri: modifikasi satu sudut atau sisi pada 'Teorema Ceva sferis (konkurensi garis besar)', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16C ('Teorema Ceva sferis (konkurensi garis besar)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16B ke 16D (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · sin(∠ACF)/sin(∠FCB) = 1.</p>

  </details>

  <details>
  <summary><h3>D. Rumus Cagnoli untuk luas dari dua sisi dan sudut apit</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Rumus Cagnoli untuk luas dari dua sisi dan sudut apit' dari tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + tan(b/2) tan(c/2) cos A].</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS. Penekanan hitungan di Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 = 45° ⇒ E = 90°!.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + tan(b/2) tan(c/2) cos A].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Sangat praktis saat hanya (b, c, A) diketahui dan ingin luas cepat. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 = 45° ⇒ E = 90°!. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16D ('Rumus Cagnoli untuk luas dari dua sisi dan sudut apit'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16C ke 16E (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Rumus Cagnoli untuk luas dari dua sisi dan sudut apit': melompati pemeriksaan hasil antara pada Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 = 45° ⇒ E = 90°!.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas turunan untuk referensi cepat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Ringkasan identitas turunan untuk referensi cepat' dan konsekuensi numeriknya pada Seluruh identitas ini tetap konsisten 100% di bawah limit R → ∞.</p>

  <h4>Poin bahasan</h4>
  <p>Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar. Bahasan merinci peran Seluruh identitas ini tetap konsisten 100% di bawah limit R → ∞ pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih sesuai input: SSS → L'Huilier, SAS → Cagnoli, jarak kecil → haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Seluruh identitas ini tetap konsisten 100% di bawah limit R → ∞. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga dengan a = 50°, b = 60°, c = 70°, jumlah sudut hasil sferis adalah 53,01° + 67,10° + 78,46° ≈ 198,57° &gt; 180°, melampaui batas datar sebesar lebihan sferis E ≈ 18,57°. Praktik langsung: selesaikan satu kasus baru bertema 'Ringkasan identitas turunan untuk referensi cepat' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16E ('Ringkasan identitas turunan untuk referensi cepat'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 16 menuju Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Ringkasan identitas turunan untuk referensi cepat': mengabaikan syarat domain Pilih sesuai input: SSS → L'Huilier, SAS → Cagnoli, jarak kecil → haversine.</p>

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
  <p>Keterampilan utama: merangkai langkah 'Salah tanda minus pada hukum kosinus sudut' mulai dari Bentuk benar: cos A = −cos B cos C + sin B sin C cos a sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan dampak fatal menulis cos A = +cos B cos C + sin B sin C cos a. Inti teknis: Uji tanda selalu dengan segitiga tri-kuadranal (90°, 90°, 90°).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk benar: cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Uji tanda selalu dengan segitiga tri-kuadranal (90°, 90°, 90°). Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kesalahan tanda: untuk A = 60°, B = 70°, C = 80°, rumus salah cos a = (cos A − cos B cos C)/(sin B sin C) memberi cos a ≈ 0,468 ⇒ a ≈ 62,1°, berbeda jauh dari rumus benar cos a = (cos A + cos B cos C)/(sin B sin C) ≈ 0,605 ⇒ a ≈ 52,8°. Tugas pembaca: kerjakan versi terbalik dari contoh 17A untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17A ('Salah tanda minus pada hukum kosinus sudut'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16 (Identitas Tambahan dan Dualitas Kompleks) ke 17B (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Salah tanda minus pada hukum kosinus sudut': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan hukum sinus tanpa mengecek sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Menggunakan hukum sinus tanpa mengecek sudut tumpul' terhadap kasus berbasis Periksa syarat urutan a &gt; b ⇔ A &gt; B pada setiap jawaban.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul. Urutan sajian meliputi konsep, perumusan Periksa syarat urutan a &gt; b ⇔ A &gt; B pada setiap jawaban, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus untuk sudut terbesar terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Periksa syarat urutan a &gt; b ⇔ A &gt; B pada setiap jawaban. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menghitung sin B = 0,8000 pada segitiga dengan sudut tumpul B = 126,87°, menekan arcsin di kalkulator hanya memberi 53,13°; wajib cek pertidaksamaan sisi-sudut untuk menolak atau menerima komplemen 126,87°. Latihan cek: verifikasi kembali hasil 17B dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17B ('Menggunakan hukum sinus tanpa mengecek sudut tumpul'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17A ke 17C (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Menggunakan hukum sinus tanpa mengecek sudut tumpul': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan cabang kedua pada kasus SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan aturan uji (a − b)(A − B_i) &gt; 0 untuk menemukan kedua solusi valid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Mengabaikan cabang kedua pada kasus SSA dan AAS' secara analitis menggunakan Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1.</p>

  <h4>Poin bahasan</h4>
  <p>Mengingatkan aturan uji (a − b)(A − B_i) &gt; 0 untuk menemukan kedua solusi valid. Diskusi menggabungkan teori Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1 dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Laporkan kedua segitiga secara terpisah lengkap dengan E masing-masing. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga hampir datar (a = 0,002 rad), pemakaian hukum kosinus langsung memberi 1 − cos a ≈ 2×10⁻⁶ sehingga kalkulator 6 digit kehilangan hampir seluruh angka berarti. Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17C ('Mengabaikan cabang kedua pada kasus SSA dan AAS'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17B ke 17D (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Mengabaikan cabang kedua pada kasus SSA dan AAS': keliru memilih tanda ± ketika mengevaluasi Laporkan kedua segitiga secara terpisah lengkap dengan E masing-masing.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung sudut ketiga dengan 180° − (A + B)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menjelaskan Menghitung sudut ketiga dengan 180° − (A + B) memakai acuan Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B. Pokok bahasan berpusat pada Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Selalu cek bahwa A + B + C &gt; 180°. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu soal SSA memberi sin B = 0,7500 dengan a = 50° dan b = 65°, mengabaikan uji b &gt; a membuat solusi sah B_2 = 131,41° hilang sehingga analisis menjadi tidak lengkap. Soal cepat: ganti data numerik 'Menghitung sudut ketiga dengan 180° − (A + B)' ke kuadran berbeda dan periksa tanda hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17D ('Menghitung sudut ketiga dengan 180° − (A + B)'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17C ke 17E (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesalahan umum 'Menghitung sudut ketiga dengan 180° − (A + B)': memakai intuisi geometri datar pada langkah Selalu cek bahwa A + B + C &gt; 180°.</p>

  </details>

  <details>
  <summary><h3>E. Memasukkan kilometer langsung ke sin/cos</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab: menurunkan hasil 'Memasukkan kilometer langsung ke sin/cos' lalu memverifikasinya lewat Ubah s ke θ = s / R (radian).</p>

  <h4>Poin bahasan</h4>
  <p>Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat). Materi menyoroti syarat Ubah s ke θ = s / R (radian) serta penerapannya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ubah s ke θ = s / R (radian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Periksa bahwa semua nilai sinus dan kosinus berada di [−1, 1]. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung lebihan sferis E = 30° lalu langsung mengalikannya dengan R² = 6.371² tanpa mengubah 30° ke π/6 rad menghasilkan luas 30 kali lipat terlalu besar (salah satuan fatal). Tantangan singkat: bandingkan keluaran 'Memasukkan kilometer langsung ke sin/cos' saat ukuran sudut diperkecil separuhnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17E ('Memasukkan kilometer langsung ke sin/cos'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17 menuju Bab 18 (Latihan Sintesis Lengkap Enam Kasus) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Kesilapan prosedural 'Memasukkan kilometer langsung ke sin/cos': salah memetakan posisi komponen di dalam Ubah s ke θ = s / R (radian).</p>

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
  <p>Indikator tuntas: membuktikan kebenaran 'Sintesis 1' serta mengecek syarat Hitung dengan hukum kosinus lalu cek rasio hukum sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan ketiga sudut A, B, C, lebihan E, dan memverifikasi dengan rumus L'Huilier. Poin kunci berawal dari identifikasi besaran pada Hitung dengan hukum kosinus lalu cek rasio hukum sinus.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keliling = 190° &lt; 360° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hitung dengan hukum kosinus lalu cek rasio hukum sinus. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SSS: untuk a = 52°, b = 64°, c = 72°, hitung sudut A, B, C dengan hukum kosinus sisi lalu verifikasi silang memakai hukum sinus. Uji mandiri: modifikasi satu sudut atau sisi pada 'Sintesis 1', lalu hitung ulang.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18A ('Sintesis 1'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) ke 18B (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan sering terjadi: mencampur satuan derajat dan radian saat mengolah Keliling = 190° &lt; 360° (valid!).</p>

  </details>

  <details>
  <summary><h3>B. Sintesis 2: AAA penuh (A = 105°, B = 80°, C = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling &lt; 360°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi: menguji hubungan 'Sintesis 2' dari Jumlah sudut = 250° ∈ (180°, 540°).</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling &lt; 360°. Penekanan hitungan di Latihan terpadu SAS: untuk b = 48°, c = 66°, A = 54°, cari a melalui hukum kosinus sisi dan sudut B, C melalui Analogi Napier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sudut = 250° ∈ (180°, 540°); 105 + 80 − 65 = 120° &lt; 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Gunakan hukum kosinus sudut atau segitiga kutub. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SAS: untuk b = 48°, c = 66°, A = 54°, cari a melalui hukum kosinus sisi dan sudut B, C melalui Analogi Napier. Eksperimen kecil: substitusi nilai batas ke rumus di atas dan tafsirkan keluarannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18B ('Sintesis 2'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18A ke 18C (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Peringatan hitung 'Sintesis 2': melompati pemeriksaan hasil antara pada Latihan terpadu SAS: untuk b = 48°, c = 66°, A = 54°, cari a melalui hukum kosinus sisi dan sudut B, C melalui Analogi Napier.</p>

  </details>

  <details>
  <summary><h3>C. Sintesis 3: SAS penuh (b = 80°, c = 45°, A = 70°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan sifat 'Sintesis 3' dan konsekuensi numeriknya pada Verifikasi silang dengan rasio hukum sinus.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli. Bahasan merinci peran Verifikasi silang dengan rasio hukum sinus pada segitiga terkait.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Verifikasi silang dengan rasio hukum sinus. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu ASA: untuk A = 50°, B = 68°, c = 55°, cari C lewat kosinus sudut dan sisi a, b lewat Analogi Napier. Praktik langsung: selesaikan satu kasus baru bertema 'Sintesis 3' memakai tiga desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18C ('Sintesis 3'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18B ke 18D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jebakan khas 'Sintesis 3': mengabaikan syarat domain cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°.</p>

  </details>

  <details>
  <summary><h3>D. Sintesis 4: ASA penuh (B = 85°, C = 55°, a = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: merangkai langkah 'Sintesis 4' mulai dari cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65° sampai hasil akhir.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier. Inti teknis: Cek konsistensi hasil terhadap dualitas kutub.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Cek konsistensi hasil terhadap dualitas kutub. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SSA: untuk a = 45°, b = 55°, A = 40°, cek nilai sin B dan tentukan apakah terbentuk 0, 1, atau 2 solusi. Tugas pembaca: kerjakan versi terbalik dari contoh 18D untuk mencari besaran asal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18D ('Sintesis 4'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18C ke 18E (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Catatan koreksi 'Sintesis 4': huruf besar (A, B, C) menyatakan sudut, bukan sisi.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis 5: kasus ambigu SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu soal SSA 2 solusi (a = 45°, b = 60°, A = 40°) dan satu soal AAS 1 solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menerapkan prinsip 'Sintesis 5' terhadap kasus berbasis Hitung kedua cabang lengkap beserta E_1 dan E_2.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan satu soal SSA 2 solusi (a = 45°, b = 60°, A = 40°) dan satu soal AAS 1 solusi. Urutan sajian meliputi konsep, perumusan Hitung kedua cabang lengkap beserta E_1 dan E_2, dan uji angka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tanda (a − b)(A − B_i) &gt; 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Hitung kedua cabang lengkap beserta E_1 dan E_2. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu AAA: untuk A = 72°, B = 64°, C = 80°, tentukan sisi a, b, c dari hukum kosinus sudut serta hitung lebihan sferis E = 36°. Latihan cek: verifikasi kembali hasil 18E dengan identitas sferis pasangan.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18E ('Sintesis 5'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18D ke 18F (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hati-hati di 'Sintesis 5': mengambil keluaran arcsin/arccos tanpa uji kuadran.</p>

  </details>

  <details>
  <summary><h3>F. Uji diagnostik benar/salah Buku 22</h3></summary>

  <p><strong>Catatan:</strong> Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan persoalan 'Uji diagnostik benar/salah Buku 22' secara analitis menggunakan Wajib memberi bukti atau contoh tandingan.</p>

  <h4>Poin bahasan</h4>
  <p>Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24. Diskusi menggabungkan teori Wajib memberi bukti atau contoh tandingan dengan verifikasi numerik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memberi bukti atau contoh tandingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: Identifikasi besaran dan syarat domain pada rumus. Langkah 2: Menutup seluruh rangkaian trigonometri sferis teoretis. Langkah 3: Verifikasi satuan (derajat/radian) serta konsistensi kuadran hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1) 'Hukum sinus sferis bersifat swadual' (Benar). (2) 'Kasus AAA di bola memiliki banyak solusi sebangun' (Salah, tunggal!). (3) 'Pada bola, AAS dapat memiliki dua solusi valid' (Benar). (4) 'Tanda depan cos B cos C pada hukum kosinus sudut adalah negatif' (Benar). (5) 'Rumus haversine diturunkan langsung dari hukum kosinus sisi' (Benar). Refleksi hitung: hitung ulang dengan pembulatan dua vs empat desimal lalu catat selisihnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18F ('Uji diagnostik benar/salah Buku 22'): hukum oblik di Buku 22; Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Buku 22; prasyarat Buku 23 (Navigasi Lingkaran Besar dan Jarak Haversine) (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspada pada 'Uji diagnostik benar/salah Buku 22': keliru memilih tanda ± ketika mengevaluasi Menutup seluruh rangkaian trigonometri sferis teoretis.</p>

  </details>

</details>
