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
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Penurunan vektor hukum kosinus sisi' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan cos a = cos b cos c + sin b sin c cos A melalui hasil kali titik dua vektor proyeksi. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos b cos c + sin b sin c cos A (dan permutasi siklis untuk b, c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung (A × B) · (A × C) melalui identitas Lagrange/Binet–Cauchy = |A × B||A × C| cos A = sin b sin c cos A. 2. samakan dengan (A·A)(B·C) − (A·C)(B·A) = cos a − cos b cos c sehingga diperoleh cos a = cos b cos c + sin b sin c cos A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika b = 60°, c = 60°, dan A = 60°: cos a = (0,5)(0,5) + (0,866)(0,866)(0,5) = 0,25 + 0,375 = 0,625 ⇒ a ≈ 51,32°!. Latihan: periksa kembali seluruh langkah antara pada contoh 1A menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1A (Penurunan vektor hukum kosinus sisi): hukum segitiga oblik Bab 1; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Pembuka Buku 22, menuju 1B (Mencari sudut dari tiga sisi (kasus SSS)) (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Penurunan vektor hukum kosinus sisi'.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sudut dari tiga sisi (kasus SSS)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Mencari sudut dari tiga sisi (kasus SSS)' sesuai cakupan Bab 1 (Hukum Kosinus Sisi (First Law of Cosines)).</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun ulang hukum kosinus untuk menghitung sudut A langsung dari (a, b, c). Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = (cos a − cos b cos c) / (sin b sin c).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena cos bersifat 1-ke-1 pada (0°, 180°), hasil sudut A selalu tunggal dan bebas ambiguitas!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga sama sisi a = b = c = 60°: cos A = (0,5 − 0,25) / 0,75 = 1/3 ⇒ A ≈ 70,53° (cocok persis dengan Buku 21!). Latihan: verifikasi jawaban contoh 1B memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1B (Mencari sudut dari tiga sisi (kasus SSS)): hukum segitiga oblik Bab 1; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1A ke 1C (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Mencari sudut dari tiga sisi (kasus SSS)'.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi ketiga dari SAS</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 1C: menurunkan konsep 'Mencari sisi ketiga dari SAS' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sisi a ketika dua sisi (b, c) dan sudut apit A diketahui. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a = arccos(cos b cos c + sin b sin c cos A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu pastikan nilai argumen berada di dalam [−1, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 90°, c = 45°, A = 60°: cos a = 0 + (1)(0,7071)(0,5) = 0,3536 ⇒ a ≈ 69,30°. Latihan: periksa kembali seluruh langkah antara pada contoh 1C menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1C (Mencari sisi ketiga dari SAS): hukum segitiga oblik Bab 1; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1B ke 1D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Mencari sisi ketiga dari SAS'.</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke Pythagoras sferis (A = 90°)</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Reduksi ke Pythagoras sferis (A = 90°)' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa konsistensi hukum kosinus sisi saat sudut apit tepat 90°. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = 90° ⇒ cos A = 0 ⇒ cos a = cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat cos 90° = 0 untuk kembali ke rumus Buku 21.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 30°, c = 45°, A = 90°: cos a = cos 30° cos 45° ≈ 0,6124 ⇒ a ≈ 52,24°. Latihan: verifikasi jawaban contoh 1D memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1D (Reduksi ke Pythagoras sferis (A = 90°)): hukum segitiga oblik Bab 1; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 1C ke 1E (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Reduksi ke Pythagoras sferis (A = 90°)'.</p>

  </details>

  <details>
  <summary><h3>E. Reduksi ke hukum kosinus datar saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 1E: memahami dan menerapkan 'Reduksi ke hukum kosinus datar saat R → ∞'.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan a = s_a/R, b = s_b/R, c = s_c/R memulihkan s_a² = s_b² + s_c² − 2 s_b s_c cos A. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>1 − s_a²/(2R²) ≈ (1 − s_b²/(2R²))(1 − s_c²/(2R²)) + (s_b s_c / R²) cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua ruas dengan −2R² dan abaikan suku orde R⁻⁴.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk s_b = 3 km, s_c = 4 km, A = 60°: hukum kosinus datar memberi √13 ≈ 3,60555 km; di Bumi sferis cocok hingga 6 desimal!. Latihan: periksa kembali seluruh langkah antara pada contoh 1E menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 1E (Reduksi ke hukum kosinus datar saat R → ∞): hukum segitiga oblik Bab 1; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 1 menuju Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Reduksi ke hukum kosinus datar saat R → ∞'.</p>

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
  <p>Capaian belajar: menjelaskan prinsip 'Penurunan via segitiga kutub' serta memverifikasinya pada contoh 2A.</p>

  <h4>Poin bahasan</h4>
  <p>Mensubstitusikan a' = π − A, b' = π − B, c' = π − C ke hukum kosinus sisi. Alur materi bergerak dari perumusan teori ke contoh terhitung 2A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda minus tunggal di depan cos B cos C!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (90°, 90°, 90°), cos a = (0 + 0)/(1·1) = 0 ⇒ a = 90° (cocok!). Latihan: selesaikan ulang soal 'Penurunan via segitiga kutub' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2A (Penurunan via segitiga kutub): hukum segitiga oblik Bab 2; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1 (Hukum Kosinus Sisi (First Law of Cosines)) ke 2B (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Penurunan via segitiga kutub'.</p>

  </details>

  <details>
  <summary><h3>B. Mencari sisi dari tiga sudut (kasus AAA)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Mencari sisi dari tiga sudut (kasus AAA)' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyusun ulang hukum kosinus sudut untuk menghitung sisi a dari (A, B, C). Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = (cos A + cos B cos C) / (sin B sin C).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda PLUS di pembilang (+ cos B cos C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = B = C = 70,53° (cos ≈ 1/3, sin ≈ 0,9428): cos a = (1/3 + 1/9) / (8/9) = (4/9)/(8/9) = 0,5 ⇒ a = 60,00°!. Latihan: uji satu nilai batas yang sah pada rumus 2B dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2B (Mencari sisi dari tiga sudut (kasus AAA)): hukum segitiga oblik Bab 2; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2A ke 2C (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Mencari sisi dari tiga sudut (kasus AAA)'.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sudut ketiga dari ASA</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Mencari sudut ketiga dari ASA' sesuai cakupan Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut A ketika dua sudut (B, C) dan sisi apit a diketahui. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A = arccos(−cos B cos C + sin B sin C cos a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek batas validitas A ∈ (0°, 180°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 60°, C = 60°, a = 90°: cos A = −(0,25) + 0 = −0,25 ⇒ A ≈ 104,48° (tumpul!). Latihan: selesaikan ulang soal 'Mencari sudut ketiga dari ASA' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2C (Mencari sudut ketiga dari ASA): hukum segitiga oblik Bab 2; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2B ke 2D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Mencari sudut ketiga dari ASA'.</p>

  </details>

  <details>
  <summary><h3>D. Reduksi ke rumus datar A = 180° − (B + C) saat a → 0</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 2D: menurunkan konsep 'Reduksi ke rumus datar A = 180° − (B + C) saat a → 0' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa ketika sisi a → 0 (cos a → 1), rumus berubah menjadi cos A = −cos(B + C) = cos(π − B − C). Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = sin B sin C − cos B cos C = −cos(B + C) = cos(180° − (B + C)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini membuktikan mengapa di bidang datar (sisi relatif sangat kecil) jumlah sudut selalu 180°!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 50°, C = 60°, a → 0: cos A → −cos 110° = cos 70° ⇒ A → 70°!. Latihan: uji satu nilai batas yang sah pada rumus 2D dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2D (Reduksi ke rumus datar A = 180° − (B + C) saat a → 0): hukum segitiga oblik Bab 2; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 2C ke 2E (Van Brummelen, 2013, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Reduksi ke rumus datar A = 180° − (B + C) saat a → 0'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh gagal tanda minus di hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Contoh gagal tanda minus di hukum kosinus sudut' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan kesalahan fatal bila lupa tanda minus pada cos A = −cos B cos C + sin B sin C cos a. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tanda salah menghasilkan suplemen sudut yang keliru (180° − A saat a = 90°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji cepat setiap rumus dengan A = B = C = 90° dan a = 90°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = B = C = 70,53°, memakai tanda minus salah di pembilang AAA memberi (1/3 − 1/9)/(8/9) = 1/4 ⇒ a = 75,5° (salah besar!). Latihan: selesaikan ulang soal 'Contoh gagal tanda minus di hukum kosinus sudut' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 2E (Contoh gagal tanda minus di hukum kosinus sudut): hukum segitiga oblik Bab 2; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 2 menuju Bab 3 (Hukum Sinus Sferis) (Todhunter, 2025, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Contoh gagal tanda minus di hukum kosinus sudut'.</p>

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
  <p>Keterampilan utama: menerapkan prosedur 'Pernyataan dan bukti hukum sinus sferis' secara konsisten pada contoh 3A.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan sin a / sin A = sin b / sin B = sin c / sin C memakai garis tinggi atau hasil kali silang triple product. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a / sin A = sin b / sin B = sin c / sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dari dua segitiga siku-siku dengan garis tinggi p: sin p = sin b sin C = sin c sin B ⇒ sin b/sin B = sin c/sin C.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 60°, A = 70,53°, b = 60°: sin a/sin A = 0,8660/0,9428 ≈ 0,9186 = sin b/sin B. Latihan: buat satu contoh sederhana bertema 'Pernyataan dan bukti hukum sinus sferis' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3A (Pernyataan dan bukti hukum sinus sferis): hukum segitiga oblik Bab 3; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 (Hukum Kosinus Sudut (Dual Law of Cosines)) ke 3B (Van Brummelen, 2013, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Pernyataan dan bukti hukum sinus sferis'.</p>

  </details>

  <details>
  <summary><h3>B. Simetri terhadap segitiga kutub (swadual)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Simetri terhadap segitiga kutub (swadual)' serta memverifikasinya pada contoh 3B.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa hukum sinus sferis persis sama bentuknya pada segitiga kutub A'B'C'. Alur materi bergerak dari perumusan teori ke contoh terhitung 3B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(π − A) = sin A dan sin(π − a) = sin a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena sinus bersifat suplemen-invarian, hukum sinus adalah identitas swadual!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil segitiga SSS dengan a = 50°, b = 60°, c = 70° (C ≈ 78,46°): rasio sin c / sin C = sin 70° / sin 78,46° ≈ 0,9590; diperoleh sin A ≈ 0,76604/0,9590 ≈ 0,7988 ⇒ A ≈ 53,01°. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Simetri terhadap segitiga kutub (swadual)'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3B (Simetri terhadap segitiga kutub (swadual)): hukum segitiga oblik Bab 3; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3A ke 3C (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Simetri terhadap segitiga kutub (swadual)'.</p>

  </details>

  <details>
  <summary><h3>C. Limit datar hukum sinus saat R → ∞</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Limit datar hukum sinus saat R → ∞' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana sin(s/R) / sin A mereduksi menjadi s_a / sin A = s_b / sin B = s_c / sin C. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalikan ketiga rasio dengan R saat R → ∞.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identitas a/sin A = 2R_lingkaran_luar hanya berlaku eksak pada bidang datar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada s_a = 10 km, s_b = 15 km di Bumi, rasio sin(s_a/R)/sin(s_b/R) = 0,6666667 identik dengan 10/15 hingga 7 digit. Latihan: buat satu contoh sederhana bertema 'Limit datar hukum sinus saat R → ∞' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3C (Limit datar hukum sinus saat R → ∞): hukum segitiga oblik Bab 3; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3B ke 3D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Limit datar hukum sinus saat R → ∞'.</p>

  </details>

  <details>
  <summary><h3>D. Kelebihan dan bahaya ambiguitas hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Kelebihan dan bahaya ambiguitas hukum sinus' sesuai cakupan Bab 3 (Hukum Sinus Sferis).</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan kapan memakai hukum sinus aman (bila kuadran sudah terkunci oleh urutan sisi/sudut) dan kapan berbahaya. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika sin x = k ∈ (0, 1), kedua nilai x_1 = arcsin k dan x_2 = 180° − x_1 mungkin sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek syarat urutan sisi-sudut: a > b ⇒ A > B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kasus a = 40°, b = 55°, dan A = 30° (sin B = sin 55° sin 30° / sin 40° ≈ 0,6372), nilai B = arcsin(0,6372) memberi 39,58° tetapi sudut tumpul B_2 = 140,42° juga memenuhi sin B yang sama. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Kelebihan dan bahaya ambiguitas hukum sinus'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3D (Kelebihan dan bahaya ambiguitas hukum sinus): hukum segitiga oblik Bab 3; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 3C ke 3E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Kelebihan dan bahaya ambiguitas hukum sinus'.</p>

  </details>

  <details>
  <summary><h3>E. Rasio konstanta sferis k = sin a / sin A</h3></summary>

  <p><strong>Catatan:</strong> Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 3E: menurunkan konsep 'Rasio konstanta sferis k = sin a / sin A' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Memanfaatkan konstanta k sebagai pemeriksaan silang akhir (self-check) untuk seluruh enam bagian segitiga. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung k_a, k_b, k_c dan pastikan |k_i − k_j| < 10⁻⁴.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio ini sesudah menyelesaikan SSS, SAS, ASA, atau AAA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, nilai konstanta k tepat sama dengan sin c!. Latihan: buat satu contoh sederhana bertema 'Rasio konstanta sferis k = sin a / sin A' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 3E (Rasio konstanta sferis k = sin a / sin A): hukum segitiga oblik Bab 3; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 3 menuju Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Rasio konstanta sferis k = sin a / sin A'.</p>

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
  <p>Fokus penguasaan: membedakan aspek inti 'Formula empat bagian (cotangent four-part formula)' dari konsep terkait di Bab 4.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan hubungan langsung antara empat unsur berurutan di sekitar segitiga: misalnya (a, B, c, A). Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 4.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos c cos B = sin c cot a − sin B cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocok sekali dipakai saat SAS (a, B, c) diketahui dan ingin langsung mencari sudut A tanpa mencari sisi b terlebih dahulu!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada b = 60°, c = 60°, A = 60° (berurutan b, A, c, B): cos b cos A = sin b cot c − sin A cot B ⇒ 0,25 = 0,866(0,5774) − 0,866 cot B ⇒ cot B = 0,2887 ⇒ B ≈ 73,90°!. Latihan: verifikasi jawaban contoh 4A memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4A (Formula empat bagian (cotangent four-part formula)): hukum segitiga oblik Bab 4; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3 (Hukum Sinus Sferis) ke 4B (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Formula empat bagian (cotangent four-part formula)'.</p>

  </details>

  <details>
  <summary><h3>B. Penulisan enam variasi siklis formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Penulisan enam variasi siklis formula empat bagian' secara konsisten pada contoh 4B.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan pola mnemonik 'sisi luar, sudut dalam' untuk menurunkan keenam bentuk tanpa menghafal. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(sisi_tengah) cos(sudut_tengah) = sin(sisi_tengah) cot(sisi_lain) − sin(sudut_tengah) cot(sudut_lain).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu tanda minus di suku kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga konsisten a = 50°, b = 60°, C = 70° (dihasilkan c ≈ 56,75° dan A ≈ 59,40°), uji formula empat bagian: ruas kiri cos 60° cos 70° = 0,17101; ruas kanan sin 60° cot 50° − sin 70° cot 59,40° = 0,72676 − 0,55575 = 0,17101 (cocok tepat hingga 5 desimal). Latihan: periksa kembali seluruh langkah antara pada contoh 4B menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4B (Penulisan enam variasi siklis formula empat bagian): hukum segitiga oblik Bab 4; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4A ke 4C (Van Brummelen, 2013, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Penulisan enam variasi siklis formula empat bagian'.</p>

  </details>

  <details>
  <summary><h3>C. Formula lima bagian (five-part formula)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Formula lima bagian (five-part formula)' serta memverifikasinya pada contoh 4C.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin a cos B = cos b sin c − sin b cos c cos A dari substitusi hukum kosinus. Alur materi bergerak dari perumusan teori ke contoh terhitung 4C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin a cos B = cos b sin c − sin b cos c cos A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan saat membutuhkan hasil kali sin a cos B (misalnya dalam penurunan koordinat ekuatorial ke horizon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: 1·0 = 0·1 − 1·0·0 ⇒ 0 = 0 (cocok!). Latihan: verifikasi jawaban contoh 4C memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4C (Formula lima bagian (five-part formula)): hukum segitiga oblik Bab 4; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4B ke 4D (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Formula lima bagian (five-part formula)'.</p>

  </details>

  <details>
  <summary><h3>D. Dual formula lima bagian via segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan substitusi suplemen π − x pada formula lima bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Dual formula lima bagian via segitiga kutub' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan substitusi suplemen π − x pada formula lima bagian. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin A cos b = cos B sin C + sin B cos C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda PLUS pada suku terakhir akibat tiga faktor cos(π − x).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga siku-siku C = 90°, ini langsung mereduksi menjadi sin A cos b = cos B (salah satu 10 rumus Napier!). Latihan: periksa kembali seluruh langkah antara pada contoh 4D menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4D (Dual formula lima bagian via segitiga kutub): hukum segitiga oblik Bab 4; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 4C ke 4E (Todhunter, 2025, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Dual formula lima bagian via segitiga kutub'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perhitungan SAS satu langkah memakai formula empat bagian</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Contoh perhitungan SAS satu langkah memakai formula empat bagian' sesuai cakupan Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut B dari (a = 70°, c = 50°, B = ?) — yaitu dari (b = 60°, A = 80°, c = 40°). Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot B = (sin c cot b − cos c cos A) / sin A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan nilai b, c, dan A untuk langsung memperoleh B (1-ke-1 lewat cot!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Substitusi b = 60°, c = 40°, A = 80°: cot B ≈ (0,6428·0,5774 − 0,7660·0,1736) / 0,9848 ≈ 0,2418 ⇒ B ≈ 76,41°!. Latihan: verifikasi jawaban contoh 4E memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 4E (Contoh perhitungan SAS satu langkah memakai formula empat bagian): hukum segitiga oblik Bab 4; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 4 menuju Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Contoh perhitungan SAS satu langkah memakai formula empat bagian'.</p>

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
  <p>Target kompetensi Bab 5A: memahami dan menerapkan 'Definisi setengah keliling s dan rumus sin(A/2)'.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin(A/2) = √(sin(s − b) sin(s − c) / (sin b sin c)) dari 1 − cos A = 2 sin²(A/2). Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>s = (a + b + c)/2; sin(A/2) = √[ sin(s − b) sin(s − c) / (sin b sin c) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Stabil secara numerik ketika sudut A kecil (< 90°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga sama sisi a = b = c = 60°: s = 90°, s − b = 30° ⇒ sin(A/2) = √(0,25 / 0,75) = 1/√3 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!. Latihan: uji satu nilai batas yang sah pada rumus 5A dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5A (Definisi setengah keliling s dan rumus sin(A/2)): hukum segitiga oblik Bab 5; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4 (Formula Lima Bagian dan Empat Bagian (Kotangen)) ke 5B (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Definisi setengah keliling s dan rumus sin(A/2)'.</p>

  </details>

  <details>
  <summary><h3>B. Rumus cos(A/2) dan tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Rumus cos(A/2) dan tan(A/2)' dari konsep terkait di Bab 5.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan cos(A/2) dan tan(A/2) = √(sin(s − b) sin(s − c) / (sin s sin(s − a))). Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos(A/2) = √[ sin s sin(s − a) / (sin b sin c) ]; tan(A/2) = √[ sin(s − b) sin(s − c) / (sin s sin(s − a)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tan(A/2) agar stabil untuk semua sudut A ∈ (0°, 180°)!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan(A/2) = √(0,25 / (1 · 0,5)) = 1/√2 ⇒ A/2 ≈ 35,26° ⇒ A ≈ 70,53°!. Latihan: selesaikan ulang soal 'Rumus cos(A/2) dan tan(A/2)' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5B (Rumus cos(A/2) dan tan(A/2)): hukum segitiga oblik Bab 5; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5A ke 5C (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Rumus cos(A/2) dan tan(A/2)'.</p>

  </details>

  <details>
  <summary><h3>C. Rumus setengah sisi dari setengah jumlah sudut S</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Rumus setengah sisi dari setengah jumlah sudut S' secara konsisten pada contoh 5C.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan bentuk dual untuk menghitung a/2 dari (A, B, C) dengan S = (A + B + C)/2. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>S = (A + B + C)/2; tan(a/2) = √[ −cos S cos(S − A) / (cos(S − B) cos(S − C)) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Karena 90° < S < 270°, cos S selalu negatif sehingga −cos S > 0!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tri-kuadranal A = B = C = 90°: S = 135°, S − A = 45° ⇒ tan(a/2) = √[ −(−1/√2)(1/√2) / (1/2) ] = 1 ⇒ a/2 = 45° ⇒ a = 90°!. Latihan: uji satu nilai batas yang sah pada rumus 5C dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5C (Rumus setengah sisi dari setengah jumlah sudut S): hukum segitiga oblik Bab 5; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5B ke 5D (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Rumus setengah sisi dari setengah jumlah sudut S'.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan dengan jari-jari lingkaran dalam r dan luar R_s</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Hubungan dengan jari-jari lingkaran dalam r dan luar R_s' serta memverifikasinya pada contoh 5D.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan rumus cepat tan r = √[ sin(s − a) sin(s − b) sin(s − c) / sin s ] dan bentuk dual cot R_s. Alur materi bergerak dari perumusan teori ke contoh terhitung 5D.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan r = sin(s − a) tan(A/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung r dan R_s langsung dari SSS atau AAA tanpa mencari titik pusat di R³.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = b = c = 60° (s = 90°): tan r = √(0,5³ / 1) = √0,125 ≈ 0,3536 ⇒ r ≈ 19,47°!. Latihan: selesaikan ulang soal 'Hubungan dengan jari-jari lingkaran dalam r dan luar R_s' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5D (Hubungan dengan jari-jari lingkaran dalam r dan luar R_s): hukum segitiga oblik Bab 5; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 5C ke 5E (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Hubungan dengan jari-jari lingkaran dalam r dan luar R_s'.</p>

  </details>

  <details>
  <summary><h3>E. Rumus L'Huilier untuk lebihan sferis E dari SSS</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Rumus L'Huilier untuk lebihan sferis E dari SSS' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan rumus elegan L'Huilier: tan(E/4) = √[ tan(s/2) tan((s−a)/2) tan((s−b)/2) tan((s−c)/2) ] (padanan rumus Heron di bola!). Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/4) = √[ tan(s/2) tan((s − a)/2) tan((s − b)/2) tan((s − c)/2) ].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ketika ketiga sisi diketahui untuk langsung menghitung luas R²E tanpa mencari satu sudut pun!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (a = b = c = 90°, s = 135°): tan(s/2) = tan 67,5° = √2 + 1, tan((s−a)/2) = tan 22,5° = √2 − 1 ⇒ tan(E/4) = √[(√2+1)(√2−1)³] = √[(√2−1)²] = √2 − 1 = tan 22,5° ⇒ E = 90°!. Latihan: uji satu nilai batas yang sah pada rumus 5E dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 5E (Rumus L'Huilier untuk lebihan sferis E dari SSS): hukum segitiga oblik Bab 5; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 5 menuju Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Rumus L'Huilier untuk lebihan sferis E dari SSS'.</p>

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
  <p>Indikator tuntas: membuktikan keterkaitan 'Empat Analogi Napier' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan keempat persamaan tangen yang menghubungkan (A ± B)/2 dengan (a ± b)/2 dan C/2 atau c/2. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((A+B)/2) = [cos((a−b)/2) / cos((a+b)/2)] cot(C/2); tan((A−B)/2) = [sin((a−b)/2) / sin((a+b)/2)] cot(C/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua analogi lainnya diperoleh secara dual (tukar sisi ↔ sudut, ganti cot dengan tan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kasus SAS dengan a = 50°, b = 60°, dan C = 70° (C/2 = 35°, (a+b)/2 = 55°, (b−a)/2 = 5°). Analogi Napier memberi tan((B+A)/2) = (cos 5° / cos 55°) cot 35° ≈ (0,99619 / 0,57358) × 1,42815 ≈ 2,4803 ⇒ (B+A)/2 ≈ 68,04°; dan tan((B−A)/2) = (sin 5° / sin 55°) cot 35° ≈ (0,08716 / 0,81915) × 1,42815 ≈ 0,15195 ⇒ (B−A)/2 ≈ 8,64°. Jadi B ≈ 76,68° dan A ≈ 59,40°. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Empat Analogi Napier'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6A (Empat Analogi Napier): hukum segitiga oblik Bab 6; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 5 (Rumus Setengah Sudut dan Setengah Sisi) ke 6B (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Empat Analogi Napier'.</p>

  </details>

  <details>
  <summary><h3>B. Menyelesaikan SAS dengan Analogi Napier</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 6B: memahami dan menerapkan 'Menyelesaikan SAS dengan Analogi Napier'.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan alur 3 langkah menghitung A, B, dan c dari (a, b, C) secara stabil. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung (A+B)/2 dan (A−B)/2 → jumlahkan/kurangkan untuk A dan B → hitung c dari analogi sisi atau hukum sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek aturan kuadran (A + B)/2 mengikuti tanda cos((a + b)/2)!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 50°, C = 60°: (a+b)/2 = 60°, (a−b)/2 = 10° ⇒ tan((A+B)/2) = (cos 10°/cos 60°) cot 30° ≈ 3,411 ⇒ (A+B)/2 ≈ 73,66°!. Latihan: buat satu contoh sederhana bertema 'Menyelesaikan SAS dengan Analogi Napier' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6B (Menyelesaikan SAS dengan Analogi Napier): hukum segitiga oblik Bab 6; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6A ke 6C (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Menyelesaikan SAS dengan Analogi Napier'.</p>

  </details>

  <details>
  <summary><h3>C. Menyelesaikan ASA dengan Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Menyelesaikan ASA dengan Analogi Napier dual' dari konsep terkait di Bab 6.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan analogi sisi: tan((a+b)/2) = [cos((A−B)/2)/cos((A+B)/2)] tan(c/2) untuk mencari (a, b). Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 6.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan((a−b)/2) = [sin((A−B)/2)/sin((A+B)/2)] tan(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda cos((A+B)/2) untuk menentukan apakah (a+b)/2 lancip atau tumpul.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan kasus ASA dengan A = 50°, B = 70°, dan c = 60° (c/2 = 30°, (B+A)/2 = 60°, (B−A)/2 = 10°). Analogi Napier dual memberi tan((b+a)/2) = (cos 10° / cos 60°) tan 30° ≈ (0,98481 / 0,5) × 0,57735 ≈ 1,13716 ⇒ (b+a)/2 ≈ 48,67°; dan tan((b−a)/2) = (sin 10° / sin 60°) tan 30° ≈ (0,17365 / 0,86603) × 0,57735 ≈ 0,11576 ⇒ (b−a)/2 ≈ 6,60°. Jadi b ≈ 55,27° dan a ≈ 42,07°. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Menyelesaikan ASA dengan Analogi Napier dual'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6C (Menyelesaikan ASA dengan Analogi Napier dual): hukum segitiga oblik Bab 6; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6B ke 6D (Todhunter, 2025, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Menyelesaikan ASA dengan Analogi Napier dual'.</p>

  </details>

  <details>
  <summary><h3>D. Empat Persamaan Delambre (Gauss)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Empat Persamaan Delambre (Gauss)' secara konsisten pada contoh 6D.</p>

  <h4>Poin bahasan</h4>
  <p>Menyajikan bentuk simetris tanpa tangen yang sering dipakai sebagai identitas verifikasi. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin((A+B)/2) / cos(C/2) = cos((a−b)/2) / cos(c/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Membagi dua persamaan Delambre secara langsung menghasilkan keempat Analogi Napier!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada segitiga tri-kuadranal: sin 90° / cos 45° = 1/(1/√2) = √2; cos 0° / cos 45° = √2 — cocok tepat!. Latihan: buat satu contoh sederhana bertema 'Empat Persamaan Delambre (Gauss)' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6D (Empat Persamaan Delambre (Gauss)): hukum segitiga oblik Bab 6; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 6C ke 6E (Van Brummelen, 2013, Bab 3).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Empat Persamaan Delambre (Gauss)'.</p>

  </details>

  <details>
  <summary><h3>E. Contoh perbandingan Analogi Napier vs Hukum Kosinus</h3></summary>

  <p><strong>Catatan:</strong> Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Contoh perbandingan Analogi Napier vs Hukum Kosinus' serta memverifikasinya pada contoh 6E.</p>

  <h4>Poin bahasan</h4>
  <p>Membandingkan langkah kerja dan presisi keduanya pada segitiga sempit a = 12°, b = 10°, C = 15°. Alur materi bergerak dari perumusan teori ke contoh terhitung 6E.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hukum kosinus mengalami pembatalan digit pada cos a − cos b cos c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Analogi Napier mempertahankan presisi penuh untuk sudut A dan B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Perbandingan pada segitiga sempit a = 12°, b = 10°, C = 15°: dengan Analogi Napier, (a+b)/2 = 11°, (a−b)/2 = 1°, C/2 = 7,5° memberi tan((A+B)/2) = (cos 1°/cos 11°) cot 7,5° ≈ 7,7388 ⇒ (A+B)/2 ≈ 82,64° dan tan((A−B)/2) = (sin 1°/sin 11°) cot 7,5° ≈ 0,6948 ⇒ (A−B)/2 ≈ 34,79°, sehingga A ≈ 117,43° dan B ≈ 47,85° tanpa pembatalan angka seperti pada rumus kosinus. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Contoh perbandingan Analogi Napier vs Hukum Kosinus'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 6E (Contoh perbandingan Analogi Napier vs Hukum Kosinus): hukum segitiga oblik Bab 6; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 6 menuju Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Contoh perbandingan Analogi Napier vs Hukum Kosinus'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan langkah lengkap untuk menyelesaikan segitiga sferis dari (a, b, c) beserta uji validitas awal.</p>

  <details>
  <summary><h3>A. Uji validitas SSS sebelum menghitung</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 < a, b, c < 180°, a + b > c, dan a + b + c < 360°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 7A: menurunkan konsep 'Uji validitas SSS sebelum menghitung' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 < a, b, c < 180°, a + b > c, dan a + b + c < 360°. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu dan cukup eksistensi solusi tunggal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak langsung jika keliling ≥ 360° atau ada satu sisi ≥ jumlah dua lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sisi (100°, 110°, 160°): keliling = 370° > 360° ⇒ TIDAK ADA SEGITIGA!. Latihan: periksa kembali seluruh langkah antara pada contoh 7A menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7A (Uji validitas SSS sebelum menghitung): hukum segitiga oblik Bab 7; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6 (Analogi Napier dan Persamaan Delambre (Gauss)) ke 7B (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Uji validitas SSS sebelum menghitung'.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sudut memakai hukum kosinus</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Menghitung ketiga sudut memakai hukum kosinus' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan cos A = (cos a − cos b cos c)/(sin b sin c) untuk A, B, dan C. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga perhitungan independen; nol ambiguitas kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan minimal 6 angka di belakang koma di langkah antara.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: cos A = (0,3420 − 0,5·0,6428)/(0,8660·0,7660) ≈ 0,0311 ⇒ A ≈ 88,22°. Latihan: verifikasi jawaban contoh 7B memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7B (Menghitung ketiga sudut memakai hukum kosinus): hukum segitiga oblik Bab 7; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7A ke 7C (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Menghitung ketiga sudut memakai hukum kosinus'.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung ketiga sudut memakai rumus tan(A/2)</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 7C: memahami dan menerapkan 'Menghitung ketiga sudut memakai rumus tan(A/2)'.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan tan(A/2) = √[sin(s−b)sin(s−c)/(sin s sin(s−a))] bila sisi-sisi sangat kecil. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung s = (a+b+c)/2 terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan akurasi dengan hukum kosinus untuk sisi < 5°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 70°, b = 60°, c = 50°: s = 90°, s−a = 20°, s−b = 30°, s−c = 40° ⇒ tan(A/2) = √[(0,5·0,6428)/(1·0,3420)] ≈ 0,9694 ⇒ A ≈ 88,22°!. Latihan: periksa kembali seluruh langkah antara pada contoh 7C menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7C (Menghitung ketiga sudut memakai rumus tan(A/2)): hukum segitiga oblik Bab 7; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7B ke 7D (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Menghitung ketiga sudut memakai rumus tan(A/2)'.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan lebihan sferis</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C > 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Verifikasi residu hukum sinus dan lebihan sferis' dari konsep terkait di Bab 7.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa bahwa ketiga sudut memenuhi sin a/sin A = sin b/sin B = sin c/sin C dan A + B + C > 180°. Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 7.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek juga E lewat rumus L'Huilier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila |k_i − k_j| < 0,0005, perhitungan sah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (70°, 60°, 50°): didapat A ≈ 88,22°, B ≈ 66,34°, C ≈ 52,70° ⇒ E = 27,26° > 0!. Latihan: verifikasi jawaban contoh 7D memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7D (Verifikasi residu hukum sinus dan lebihan sferis): hukum segitiga oblik Bab 7; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 7C ke 7E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Verifikasi residu hukum sinus dan lebihan sferis'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan SSS penuh dengan angka nyata</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Latihan SSS penuh dengan angka nyata' secara konsisten pada contoh 7E.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan a = 80°, b = 65°, c = 45° lengkap hingga luas pada bola R = 10 cm. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung A, B, C, E, dan Luas = 100 E_rad.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keliling = 190° < 360° dan 65 + 45 = 110 > 80 (valid!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tampilkan semua tiga sudut dengan akurasi 0,01° beserta verifikasi rasio sinus. Latihan: periksa kembali seluruh langkah antara pada contoh 7E menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 7E (Latihan SSS penuh dengan angka nyata): hukum segitiga oblik Bab 7; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 7 menuju Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) (Van Brummelen, 2013, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Latihan SSS penuh dengan angka nyata'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan langkah lengkap untuk menyelesaikan segitiga sferis dari (A, B, C) menggunakan hukum kosinus sudut atau transformasi kutub.</p>

  <details>
  <summary><h3>A. Uji validitas AAA sebelum menghitung</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 < A, B, C < 180°, 180° < A + B + C < 540°, dan A + B − C < 180°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Uji validitas AAA sebelum menghitung' sesuai cakupan Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)).</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 < A, B, C < 180°, 180° < A + B + C < 540°, dan A + B − C < 180°. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga syarat ketidaksamaan sudut (dual dari SSS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak segera jika E ≤ 0 atau salah satu sudut melampaui selisih/jumlah lainnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sudut (80°, 70°, 20°) gagal karena total = 170° < 180° (E negatif!). Latihan: selesaikan ulang soal 'Uji validitas AAA sebelum menghitung' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8A (Uji validitas AAA sebelum menghitung): hukum segitiga oblik Bab 8; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7 (Kasus 1: Penyelesaian SSS (Tiga Sisi Diketahui)) ke 8B (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Uji validitas AAA sebelum menghitung'.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ketiga sisi memakai hukum kosinus sudut</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 8B: menurunkan konsep 'Menghitung ketiga sisi memakai hukum kosinus sudut' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menerapkan cos a = (cos A + cos B cos C) / (sin B sin C) untuk a, b, dan c. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Solusi selalu tunggal dan bebas ambiguitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati pada tanda + di pembilang!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 100°, B = 90°, C = 80°: cos a = (−0,1736 + 0)/(1·0,9848) = −0,1763 ⇒ a ≈ 100,15°. Latihan: uji satu nilai batas yang sah pada rumus 8B dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8B (Menghitung ketiga sisi memakai hukum kosinus sudut): hukum segitiga oblik Bab 8; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8A ke 8C (Van Brummelen, 2013, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Menghitung ketiga sisi memakai hukum kosinus sudut'.</p>

  </details>

  <details>
  <summary><h3>C. Metode alternatif lewat segitiga kutub → SSS</h3></summary>

  <p><strong>Catatan:</strong> Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Metode alternatif lewat segitiga kutub → SSS' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Mengubah (A, B, C) menjadi sisi kutub (180°−A, 180°−B, 180°−C), selesaikan SSS, lalu suplemenkan balik. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = 180°−A, b' = 180°−B, c' = 180°−C; akhir: a = 180° − A'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berguna jika kalkulator/program sudah memiliki fungsi SSS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk (100°, 90°, 80°), sisi kutubnya adalah (80°, 90°, 100°) — sangat mudah dicek!. Latihan: selesaikan ulang soal 'Metode alternatif lewat segitiga kutub → SSS' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8C (Metode alternatif lewat segitiga kutub → SSS): hukum segitiga oblik Bab 8; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8B ke 8D (Todhunter, 2025, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Metode alternatif lewat segitiga kutub → SSS'.</p>

  </details>

  <details>
  <summary><h3>D. Verifikasi residu hukum sinus dan keliling</h3></summary>

  <p><strong>Catatan:</strong> Memastikan 0 < a + b + c < 360° dan rasio sin a/sin A sama untuk ketiganya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 8D: memahami dan menerapkan 'Verifikasi residu hukum sinus dan keliling'.</p>

  <h4>Poin bahasan</h4>
  <p>Memastikan 0 < a + b + c < 360° dan rasio sin a/sin A sama untuk ketiganya. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek pula pertidaksamaan a + b > c.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa luas sudah langsung diketahui dari A + B + C − 180° tanpa mencari sisi!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada (100°, 90°, 80°), E = 90° = π/2 rad ⇒ luas tepat πR²/2. Latihan: uji satu nilai batas yang sah pada rumus 8D dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8D (Verifikasi residu hukum sinus dan keliling): hukum segitiga oblik Bab 8; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 8C ke 8E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Verifikasi residu hukum sinus dan keliling'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAA dengan satu sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Latihan AAA dengan satu sudut tumpul' dari konsep terkait di Bab 8.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan A = 110°, B = 85°, C = 75° hingga ketemu (a, b, c). Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 8.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total = 270° ∈ (180°, 540°); 110 + 85 − 75 = 120° < 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan hukum kosinus sudut dan verifikasi dengan rasio sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pastikan sisi terpanjang berhadapan dengan sudut terbesar A = 110°. Latihan: selesaikan ulang soal 'Latihan AAA dengan satu sudut tumpul' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 8E (Latihan AAA dengan satu sudut tumpul): hukum segitiga oblik Bab 8; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 8 menuju Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Latihan AAA dengan satu sudut tumpul'.</p>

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
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Alur SAS' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Dari (b, c, A): hitung a dengan hukum kosinus sisi, lalu hitung B dan C memakai hukum kosinus atau Analogi Napier. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SAS selalu memiliki tepat satu solusi valid untuk b, c, A ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hindari memakai hukum sinus mentah untuk sudut B jika berisiko tumpul!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk b = 70°, c = 50°, A = 60°: cos a = 0,3420·0,6428 + 0,9397·0,7660·0,5 ≈ 0,5797 ⇒ a ≈ 54,57°. Latihan: buat satu contoh sederhana bertema 'Alur SAS' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9A (Alur SAS): hukum segitiga oblik Bab 9; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8 (Kasus 2: Penyelesaian AAA (Tiga Sudut Diketahui)) ke 9B (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Alur SAS'.</p>

  </details>

  <details>
  <summary><h3>B. Menghindari jebakan sudut tumpul pada SAS</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Menghindari jebakan sudut tumpul pada SAS' sesuai cakupan Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA).</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan bagaimana memakai hukum sinus untuk B bisa memberi sudut lancip padahal sebenarnya tumpul. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu cari sudut terbesar (di hadapan sisi terbesar) memakai hukum kosinus!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hukum sinus aman hanya untuk sudut di hadapan sisi bukan terpanjang (selalu lancip!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh a = 54,57°, b = 70°, c = 50°, maka B adalah sudut terbesar dan wajib dihitung via cos B. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Menghindari jebakan sudut tumpul pada SAS'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9B (Menghindari jebakan sudut tumpul pada SAS): hukum segitiga oblik Bab 9; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9A ke 9C (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Menghindari jebakan sudut tumpul pada SAS'.</p>

  </details>

  <details>
  <summary><h3>C. Alur ASA: hukum kosinus sudut → Analogi Napier dual</h3></summary>

  <p><strong>Catatan:</strong> Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 9C: menurunkan konsep 'Alur ASA' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Dari (B, C, a): hitung A dengan hukum kosinus sudut, lalu b dan c dengan Analogi Napier atau hukum kosinus. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA selalu memiliki tepat satu solusi valid untuk B, C, a ∈ (0°, 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan dualitas SAS via segitiga kutub bila diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk B = 75°, C = 60°, a = 80°: cos A = −0,2588·0,5 + 0,9659·0,8660·0,1736 ≈ 0,0158 ⇒ A ≈ 89,09°. Latihan: buat satu contoh sederhana bertema 'Alur ASA' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9C (Alur ASA): hukum segitiga oblik Bab 9; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9B ke 9D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Alur ASA'.</p>

  </details>

  <details>
  <summary><h3>D. Dualisasi penuh antara SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Dualisasi penuh antara SAS dan ASA' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana kode program/skrip cukup mengimplementasikan SAS lalu memakainya untuk ASA melalui segitiga kutub. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>ASA(B, C, a) ↔ SAS(π−B, π−C, π−a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Suplemenkan balik hasil akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dualisasi ASA ke SAS: ambil ASA (B = 50°, C = 70°, a = 60°). Bentuk segitiga kutub SAS dengan b' = 180° − 50° = 130°, c' = 180° − 70° = 110°, dan A' = 180° − 60° = 120°. Hitung cos a' = cos 130° cos 110° + sin 130° sin 110° cos 120° ≈ 0,21985 − 0,35992 = −0,14008 ⇒ a' ≈ 98,05°, sehingga sudut A = 180° − 98,05° = 81,95°. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Dualisasi penuh antara SAS dan ASA'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9D (Dualisasi penuh antara SAS dan ASA): hukum segitiga oblik Bab 9; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 9C ke 9E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Dualisasi penuh antara SAS dan ASA'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan terpadu SAS dan ASA</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 9E: memahami dan menerapkan 'Latihan terpadu SAS dan ASA'.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan satu pasangan soal SAS dan satu soal ASA dengan pengecekan residu lengkap. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek sin a/sin A = sin b/sin B = sin c/sin C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan juga lebihan sferis E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pasangan terpadu: (i) SAS (a = 50°, b = 60°, C = 70°) memberi cos c = cos 50° cos 60° + sin 50° sin 60° cos 70° ≈ 0,32139 + 0,22690 = 0,54829 ⇒ c ≈ 56,75°; (ii) ASA (A = 50°, B = 70°, c = 60°) dari Analogi Napier memberi b ≈ 55,27°, a ≈ 42,07°, dan cos C = −cos 50° cos 70° + sin 50° sin 70° cos 60° ≈ 0,14008 ⇒ C ≈ 81,95°. Latihan: buat satu contoh sederhana bertema 'Latihan terpadu SAS dan ASA' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 9E (Latihan terpadu SAS dan ASA): hukum segitiga oblik Bab 9; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 9 menuju Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Latihan terpadu SAS dan ASA'.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkaji tuntas kasus ambigu SSA (a, b, A diketahui) yang dapat menghasilkan 0, 1, atau 2 segitiga sferis valid.</p>

  <details>
  <summary><h3>A. Mencari kandidat sudut B dari hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sin B = sin b sin A / sin a dan membagi analisis menjadi sin B > 1, sin B = 1, dan sin B < 1.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Mencari kandidat sudut B dari hukum sinus' serta memverifikasinya pada contoh 10A.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sin B = sin b sin A / sin a dan membagi analisis menjadi sin B > 1, sin B = 1, dan sin B < 1. Alur materi bergerak dari perumusan teori ke contoh terhitung 10A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>B_1 = arcsin(k) (lancip) dan B_2 = 180° − B_1 (tumpul).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika k > 1, langsung simpulkan 0 solusi!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 50°, A = 35°: sin B = 0,7660·0,5736 / 0,6428 ≈ 0,6835 ⇒ B_1 ≈ 43,12° dan B_2 ≈ 136,88°. Latihan: verifikasi jawaban contoh 10A memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10A (Mencari kandidat sudut B dari hukum sinus): hukum segitiga oblik Bab 10; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 9 (Kasus 3 &amp; 4: Penyelesaian SAS dan ASA) ke 10B (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Mencari kandidat sudut B dari hukum sinus'.</p>

  </details>

  <details>
  <summary><h3>B. Aturan uji validitas untuk B_1 dan B_2</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Aturan uji validitas untuk B_1 dan B_2' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa kandidat B_i valid jika dan hanya jika (a − b) dan (A − B_i) memiliki tanda yang sama!. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: (a − b)(A − B_i) > 0 (atau keduanya nol).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini langsung berasal dari sifat a > b ⇔ A > B (Bab 8D Buku 20).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada contoh (a = 40°, b = 50°, A = 35°): karena a < b (40° < 50°), wajib A < B! Cek B_1: 35° < 43,12° (SAH!). Cek B_2: 35° < 136,88° (SAH!). Jadi ADA 2 SOLUSI!. Latihan: periksa kembali seluruh langkah antara pada contoh 10B menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10B (Aturan uji validitas untuk B_1 dan B_2): hukum segitiga oblik Bab 10; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10A ke 10C (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Aturan uji validitas untuk B_1 dan B_2'.</p>

  </details>

  <details>
  <summary><h3>C. Mencari sisi c dan sudut C untuk masing-masing cabang</h3></summary>

  <p><strong>Catatan:</strong> Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Mencari sisi c dan sudut C untuk masing-masing cabang' sesuai cakupan Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung c dan C dengan Analogi Napier pada setiap kandidat B_i yang lolos uji. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(c/2) = [sin((A+B)/2) / sin((A−B)/2)] tan((a−b)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terpisah untuk cabang 1 (B_1) dan cabang 2 (B_2).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan a = 50°, b = 60°, A = 55°. Rasio sin B = (sin 60° sin 55°) / sin 50° ≈ 0,92616 memberi B_1 ≈ 67,84° dan B_2 ≈ 112,16°. Karena b > a (60° > 50°), kedua kandidat B_1 dan B_2 memenuhi B > A sehingga terbentuk 2 solusi valid. Latihan: verifikasi jawaban contoh 10C memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10C (Mencari sisi c dan sudut C untuk masing-masing cabang): hukum segitiga oblik Bab 10; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10B ke 10D (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Mencari sisi c dan sudut C untuk masing-masing cabang'.</p>

  </details>

  <details>
  <summary><h3>D. Kondisi khusus 1 solusi dan 0 solusi</h3></summary>

  <p><strong>Catatan:</strong> Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 10D: menurunkan konsep 'Kondisi khusus 1 solusi dan 0 solusi' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Meringkas tabel lengkap kapan SSA menghasilkan tepat 0, 1, atau 2 solusi berdasarkan perbandingan sin b sin A vs sin a dan urutan a vs b. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya satu dari B_1, B_2 lolos (a − b)(A − B_i) > 0 ⇒ tepat 1 solusi; jika keduanya gagal ⇒ 0 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hati-hati bila a = 90° atau b = 90° (uji khusus).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan a = 60°, b = 50°, dan A = 70° (SSA). Diperoleh sin B = (sin 50° sin 70°) / sin 60° ≈ (0,76604 × 0,93969) / 0,86603 ≈ 0,83120, sehingga B_1 ≈ 56,22° dan B_2 ≈ 123,78°. Karena a > b (60° > 50°), wajib A > B; sebab B_2 = 123,78° > 70°, maka B_2 ditolak dan hanya ada 1 solusi valid (B ≈ 56,22°). Latihan: periksa kembali seluruh langkah antara pada contoh 10D menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10D (Kondisi khusus 1 solusi dan 0 solusi): hukum segitiga oblik Bab 10; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 10C ke 10E (Todhunter, 2025, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Kondisi khusus 1 solusi dan 0 solusi'.</p>

  </details>

  <details>
  <summary><h3>E. Gambaran geometris perpotongan busur lingkaran kecil</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Gambaran geometris perpotongan busur lingkaran kecil' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan secara visual bagaimana lingkaran berjari-jari sudut a dari C memotong sinar dari A di 0, 1, atau 2 titik. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik potong harus berada pada sisi depan sinar AB (0 < c < 180°).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Visualisasi ini persis analog dengan kasus SSA segitiga datar — bedanya pada bola bisa juga terjadi karena lengkungan tutup 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk a = 40°, b = 70°, A = 65°, hitung sin B = (sin 70° sin 65°) / sin 40° ≈ 1,3250 > 1. Karena tidak ada sudut real dengan sinus > 1, kasus ini memiliki 0 solusi. Latihan: verifikasi jawaban contoh 10E memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 10E (Gambaran geometris perpotongan busur lingkaran kecil): hukum segitiga oblik Bab 10; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 10 menuju Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) (Van Brummelen, 2013, Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Gambaran geometris perpotongan busur lingkaran kecil'.</p>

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
  <p>Keterampilan utama: menerapkan prosedur 'Reduksi AAS menjadi SSA pada segitiga kutub' secara konsisten pada contoh 11A.</p>

  <h4>Poin bahasan</h4>
  <p>Membuktikan bahwa AAS(A, B, a) tepat ekuivalen dengan SSA(a', b', A') pada segitiga kutub. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>a' = π − A, b' = π − B, A' = π − a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan SSA kutub (Bab 10) lalu suplemenkan balik setiap solusi valid.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 70°, B = 60°, a = 55°, hitung sin b = (sin 55° sin 60°) / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° dan b_2 ≈ 130,98°. Karena B < A, wajib b < a sehingga b_2 ditolak dan tersisa 1 solusi b ≈ 49,02°. Latihan: uji satu nilai batas yang sah pada rumus 11A dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11A (Reduksi AAS menjadi SSA pada segitiga kutub): hukum segitiga oblik Bab 11; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 10 (Kasus 5 (Ambigu): Penyelesaian SSA (Dua Sisi dan Sudut Berhadapan)) ke 11B (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Reduksi AAS menjadi SSA pada segitiga kutub'.</p>

  </details>

  <details>
  <summary><h3>B. Mencari kandidat sisi b dari hukum sinus</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) > 0.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Mencari kandidat sisi b dari hukum sinus' serta memverifikasinya pada contoh 11B.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sin b = sin a sin B / sin A lalu menerapkan uji tanda (A − B)(a − b_i) > 0. Alur materi bergerak dari perumusan teori ke contoh terhitung 11B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>b_1 = arcsin(k), b_2 = 180° − b_1; sah ⇔ (A − B)(a − b_i) > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika k > 1 ⇒ 0 solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A = 50°, B = 65°, a = 40°: sin b = sin 40° sin 65° / sin 50° ≈ 0,7605 ⇒ b_1 ≈ 49,51°, b_2 ≈ 130,49°. Karena A < B, wajib a < b: keduanya > 40° ⇒ 2 solusi!. Latihan: selesaikan ulang soal 'Mencari kandidat sisi b dari hukum sinus' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11B (Mencari kandidat sisi b dari hukum sinus): hukum segitiga oblik Bab 11; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11A ke 11C (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Mencari kandidat sisi b dari hukum sinus'.</p>

  </details>

  <details>
  <summary><h3>C. Menghitung sisi c dan sudut C pada tiap cabang valid</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Menghitung sisi c dan sudut C pada tiap cabang valid' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menggunakan Analogi Napier pada pasangan (a, b_i, A, B) untuk memperoleh c_i dan C_i. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(C/2) = [cos((a−b)/2) / cos((a+b)/2)] cot((A+B)/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa C_i > 0° dan E_i > 0°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus A = 65°, B = 80°, a = 70°: sin b = (sin 70° sin 80°) / sin 65° ≈ 1,021 > 1 ⇒ tidak ada solusi valid (0 solusi). Latihan: uji satu nilai batas yang sah pada rumus 11C dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11C (Menghitung sisi c dan sudut C pada tiap cabang valid): hukum segitiga oblik Bab 11; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11B ke 11D (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Menghitung sisi c dan sudut C pada tiap cabang valid'.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan penting dengan AAS bidang datar</h3></summary>

  <p><strong>Catatan:</strong> Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Perbedaan penting dengan AAS bidang datar' sesuai cakupan Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)).</p>

  <h4>Poin bahasan</h4>
  <p>Menekankan bahwa pada bidang datar, AAS SELALU memiliki tepat 1 solusi (karena C = 180° − A − B langsung ketemu!), sedangkan pada bola AAS bersifat ambigu!. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Datar: AAS tunggal. Sferis: AAS bisa 0, 1, atau 2 solusi!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menganggap dua sudut langsung menentukan sudut ketiga di bola.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika A = 50°, B = 75°, a = 38°: sin b = (sin 38° sin 75°) / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08°. Kedua kandidat memenuhi b > a sehingga diperoleh 2 solusi valid. Latihan: selesaikan ulang soal 'Perbedaan penting dengan AAS bidang datar' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11D (Perbedaan penting dengan AAS bidang datar): hukum segitiga oblik Bab 11; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 11C ke 11E (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Perbedaan penting dengan AAS bidang datar'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan AAS lengkap</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 11E: menurunkan konsep 'Latihan AAS lengkap' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan satu soal 1 solusi dan satu soal 2 solusi pada kasus AAS. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Verifikasi syarat (A − B)(a − b_i) > 0 dan hitung rasio sinus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas kedua solusi bila ada 2 cabang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan AAS: (i) 1 solusi untuk A = 70°, B = 60°, a = 55°: sin b = sin 55° sin 60° / sin 70° ≈ 0,75498 ⇒ b_1 ≈ 49,02° valid (b_2 ≈ 130,98° ditolak karena B < A); (ii) 2 solusi untuk A = 50°, B = 75°, a = 38°: sin b = sin 38° sin 75° / sin 50° ≈ 0,77631 ⇒ b_1 ≈ 50,92° dan b_2 ≈ 129,08° keduanya memenuhi (A − B)(a − b_i) > 0. Latihan: uji satu nilai batas yang sah pada rumus 11E dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 11E (Latihan AAS lengkap): hukum segitiga oblik Bab 11; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 11 menuju Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Latihan AAS lengkap'.</p>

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
  <p>Fokus penguasaan: membedakan aspek inti 'Tabel matriks 6 kasus' dari konsep terkait di Bab 12.</p>

  <h4>Poin bahasan</h4>
  <p>Merangkum dalam satu tabel: input, jumlah solusi, langkah 1, langkah 2, dan potensi ambiguitas. Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 12.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>4 kasus selalu tunggal (SSS, AAA, SAS, ASA) dan 2 kasus ambigu (SSA, AAS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel ini sebagai halaman referensi cepat saat memecahkan soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan tiga sisi a = 40°, b = 50°, c = 60°: langsung pilih hukum kosinus sisi untuk memperoleh sudut A (cos A = 0,6830 ⇒ A ≈ 46,92°), lalu B dan C. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Tabel matriks 6 kasus'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12A (Tabel matriks 6 kasus): hukum segitiga oblik Bab 12; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 11 (Kasus 6 (Ambigu): Penyelesaian AAS (Dua Sudut dan Sisi Berhadapan)) ke 12B (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Tabel matriks 6 kasus'.</p>

  </details>

  <details>
  <summary><h3>B. Diagram alur pemilihan rumus berdasarkan ukuran sudut</h3></summary>

  <p><strong>Catatan:</strong> Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Diagram alur pemilihan rumus berdasarkan ukuran sudut' secara konsisten pada contoh 12B.</p>

  <h4>Poin bahasan</h4>
  <p>Membantu memilih antara hukum kosinus (lebih sederhana) dan Analogi Napier/setengah sudut (lebih akurat untuk sudut ekstrem). Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut normal (10°–170°) → hukum kosinus/sinus. Sudut sangat kecil (< 5°) → setengah sudut / haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hindari pembatalan angka desimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga navigasi jarak pendek (< 100 km), beralihlah ke rumus setengah sudut atau haversine (Buku 23). Latihan: buat satu contoh sederhana bertema 'Diagram alur pemilihan rumus berdasarkan ukuran sudut' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12B (Diagram alur pemilihan rumus berdasarkan ukuran sudut): hukum segitiga oblik Bab 12; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12A ke 12C (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Diagram alur pemilihan rumus berdasarkan ukuran sudut'.</p>

  </details>

  <details>
  <summary><h3>C. Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga</h3></summary>

  <p><strong>Catatan:</strong> Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut > 180°, (3) konsistensi rasio hukum sinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga' serta memverifikasinya pada contoh 12C.</p>

  <h4>Poin bahasan</h4>
  <p>Mewajibkan tiga cek cepat: (1) pertidaksamaan sisi/sudut, (2) jumlah sudut > 180°, (3) konsistensi rasio hukum sinus. Alur materi bergerak dari perumusan teori ke contoh terhitung 12C.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tiga cek ini menangkap > 95% kesalahan hitung tanda atau kuadran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah menyerahkan jawaban akhir tanpa menjalankan ketiga cek.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi 3 tahap pada SAS (b = 50°, c = 60°, A = 70° → a ≈ 56,75°, B ≈ 59,40°, C ≈ 76,68°): (1) cek pertidaksamaan sisi: 50° + 56,75° > 60° (lulus); (2) cek jumlah sudut: 70° + 59,40° + 76,68° = 206,08° > 180° (lulus); (3) cek rasio sinus: sin a/sin A = sin b/sin B = sin c/sin C ≈ 0,88996 (cocok penuh hingga 5 desimal). Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12C (Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga): hukum segitiga oblik Bab 12; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12B ke 12D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Protokol verifikasi 3 tahap sesudah menyelesaikan segitiga'.</p>

  </details>

  <details>
  <summary><h3>D. Menangani kasus degenerat atau siku-siku yang muncul di tengah</h3></summary>

  <p><strong>Catatan:</strong> Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Menangani kasus degenerat atau siku-siku yang muncul di tengah' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyarankan agar bila salah satu sudut terdeteksi tepat 90° (atau sisi 90°), langsung beralih ke Aturan Napier Buku 21. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus oblik tetap benar di 90°, tetapi Napier lebih cepat dan lebih jernih.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda 90° sejak awal membaca soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada soal oblik yang ternyata memiliki sudut A = 90° (a = 60°, b = 45°), seluruh hukum kosinus langsung menyederhana ke aturan Napier siku-siku: cos 60° = cos 45° cos c ⇒ cos c = 0,70711 ⇒ c ≈ 45,00° tanpa perlu Analogi Napier. Latihan: buat satu contoh sederhana bertema 'Menangani kasus degenerat atau siku-siku yang muncul di tengah' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12D (Menangani kasus degenerat atau siku-siku yang muncul di tengah): hukum segitiga oblik Bab 12; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 12C ke 12E (Van Brummelen, 2013, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Menangani kasus degenerat atau siku-siku yang muncul di tengah'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan klasifikasi cepat 6 konfigurasi</h3></summary>

  <p><strong>Catatan:</strong> Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Latihan klasifikasi cepat 6 konfigurasi' sesuai cakupan Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik).</p>

  <h4>Poin bahasan</h4>
  <p>Mengidentifikasi nama kasus, potensi ambiguitas, dan langkah pertama yang tepat untuk 6 soal berbeda. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fokus pada ketepatan memilih strategi sebelum menghitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara tegas mana yang memiliki risiko 2 solusi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data (a = 60°, b = 60°, c = 60°), mengenali simetri sama sisi menghemat langkah: langsung cos A = 1/3 ⇒ A = B = C ≈ 70,53° tanpa menghitung tiga rumus terpisah. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Latihan klasifikasi cepat 6 konfigurasi'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 12E (Latihan klasifikasi cepat 6 konfigurasi): hukum segitiga oblik Bab 12; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 12 menuju Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) (Todhunter, 2025, Bab 6).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Latihan klasifikasi cepat 6 konfigurasi'.</p>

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
  <p>Target kompetensi Bab 13A: memahami dan menerapkan 'Menerjemahkan dua kota menjadi konfigurasi SAS'.</p>

  <h4>Poin bahasan</h4>
  <p>Memetakan dua kota A(φ_A, λ_A) dan B(φ_B, λ_B) ke sisi b = 90° − φ_A, c = 90° − φ_B, dan sudut apit Δλ = |λ_A − λ_B|. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos d = sin φ_A sin φ_B + cos φ_A cos φ_B cos(Δλ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ini adalah terjemahan langsung hukum kosinus sisi Bab 1A karena cos(90°−φ) = sin φ dan sin(90°−φ) = cos φ!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk A(0°, 0°) dan B(0°, 90°T): cos d = 0 + 1·1·0 = 0 ⇒ d = 90° = 5.400 mil laut ≈ 10.008 km!. Latihan: periksa kembali seluruh langkah antara pada contoh 13A menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13A (Menerjemahkan dua kota menjadi konfigurasi SAS): pratinjau jarak/haluan; navigasi lengkap di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 12 (Ringkasan Enam Kasus Penyelesaian Oblik) ke 13B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Menerjemahkan dua kota menjadi konfigurasi SAS'.</p>

  </details>

  <details>
  <summary><h3>B. Mengapa Buku 23 memerlukan rumus haversine?</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Mengapa Buku 23 memerlukan rumus haversine?' dari konsep terkait di Bab 13.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa cos d mendekati 1 saat dua kota berjarak dekat, sehingga rumus setengah sudut (haversine) diperlukan untuk presisi. Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 13.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(d) = hav(Δφ) + cos φ_A cos φ_B hav(Δλ) dengan hav(θ) = sin²(θ/2).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Penjelasan lengkap, penurunan, dan perhitungan rute diberikan di Buku 23.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak 1 km, cos d ≈ 0,999999988, sedangkan sin²(d/2) tetap tajam dan bebas kehilangan digit!. Latihan: verifikasi jawaban contoh 13B memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13B (Mengapa Buku 23 memerlukan rumus haversine?): pratinjau jarak/haluan; navigasi lengkap di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13A ke 13C (Van Brummelen, 2013, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Mengapa Buku 23 memerlukan rumus haversine?'.</p>

  </details>

  <details>
  <summary><h3>C. Sudut haluan awal sebagai sudut B pada segitiga kutub</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Sudut haluan awal sebagai sudut B pada segitiga kutub' secara konsisten pada contoh 13C.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan bahwa sudut arah kompas awal (initial bearing) diperoleh dari sudut segitiga kutub menggunakan formula empat bagian. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cot α = (cos φ_A tan φ_B − sin φ_A cos Δλ) / sin Δλ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Arah lengkap dan perubahan haluan sepanjang rute dibahas di Buku 23.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut haluan awal α dari A(φ_A = 0°) ke B(φ_B = 30°U) dengan Δλ = 45°T: cot α = (cos 0° tan 30° − sin 0° cos 45°) / sin 45° = 0,57735 / 0,70711 ≈ 0,81650 ⇒ α ≈ 50,77° (haluan U 50,77° T). Latihan: periksa kembali seluruh langkah antara pada contoh 13C menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13C (Sudut haluan awal sebagai sudut B pada segitiga kutub): pratinjau jarak/haluan; navigasi lengkap di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13B ke 13D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Sudut haluan awal sebagai sudut B pada segitiga kutub'.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan jarak satu contoh dua kota</h3></summary>

  <p><strong>Catatan:</strong> Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Perhitungan jarak satu contoh dua kota' serta memverifikasinya pada contoh 13D.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung jarak sferis kasar Jakarta (6,2°S, 106,8°T) ke Tokyo (35,7°U, 139,7°T) memakai hukum kosinus. Alur materi bergerak dari perumusan teori ke contoh terhitung 13D.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>φ_A = −6,2°, φ_B = +35,7°, Δλ = 32,9°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dengan ketelitian 5 desimal: cos d = sin φ_1 sin φ_2 + cos φ_1 cos φ_2 cos(Δλ). 2. lalu kalikan sudut d (radian) dengan R = 6.371 km.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rute Jakarta (φ_1 = −6,20°, λ_1 = 106,85°) ke Tokyo (φ_2 = 35,68°, λ_2 = 139,69°, Δλ = 32,84°): sin(−6,20°) sin(35,68°) = (−0,10799)(0,58326) = −0,06299; cos(−6,20°) cos(35,68°) cos(32,84°) = (0,99415)(0,81229)(0,84019) = 0,67848; jumlah cos d = 0,61549 ⇒ d ≈ 52,01° ≈ 0,9078 rad. Jarak lingkaran besar ≈ 6.371 × 0,9078 ≈ 5.783 km. Latihan: verifikasi jawaban contoh 13D memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13D (Perhitungan jarak satu contoh dua kota): pratinjau jarak/haluan; navigasi lengkap di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 13C ke 13E (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Perhitungan jarak satu contoh dua kota'.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 23</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Batas cakupan dengan Buku 23' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa seluruh topik navigasi lanjutan (waypoint, vertex, haversine) sepenuhnya milik Buku 23. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 berhenti pada penurunan hukum umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan contoh Jakarta–Tokyo semata sebagai motivasi nyata hukum kosinus SAS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jarak lingkaran besar Jakarta–Tokyo (d ≈ 52,01° ≈ 5.783 km) dihitung di Buku 22 dengan hukum kosinus sisi; rincian azimuth awal, titik puncak lintasan, dan waypoints pelayaran dibahas tuntas di Buku 23. Latihan: periksa kembali seluruh langkah antara pada contoh 13E menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 13E (Batas cakupan dengan Buku 23): pratinjau jarak/haluan; navigasi lengkap di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 13 menuju Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) (Van Brummelen, 2013, Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Batas cakupan dengan Buku 23'.</p>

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
  <p>Indikator tuntas: membuktikan keterkaitan 'Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan sisi kolatitude PZ = 90°−φ, kodeklinasi PS = 90°−δ, jarak zenit ZS = 90°−h, dan sudut jam H. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin φ sin δ + cos φ cos δ cos H.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus ini juga merupakan terjemahan langsung hukum kosinus sisi Bab 1A!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada meridian atas (H = 0°): sin h = sin φ sin δ + cos φ cos δ = cos(φ − δ) ⇒ h = 90° − |φ − δ|!. Latihan: selesaikan ulang soal 'Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14A (Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)): pratinjau segitiga PZS; astronomi observasi di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 13 (Hubungan dengan Navigasi Lingkaran Besar (Pratinjau Buku 23)) ke 14B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Segitiga astronomi P–Z–S (Kutub–Zenit–Bintang)'.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung tinggi matahari saat tengah hari</h3></summary>

  <p><strong>Catatan:</strong> Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 14B: memahami dan menerapkan 'Menghitung tinggi matahari saat tengah hari'.</p>

  <h4>Poin bahasan</h4>
  <p>Memeriksa kasus H = 0° untuk kota di lintang 6°S saat ekuinoks (δ = 0°). Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin h = sin(−6°)·0 + cos(−6°)·1·1 = cos 6° ⇒ h = 84°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi maksimum matahari selalu terjadi di H = 0°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat matahari tepat di atas kepala (zenit), φ = δ sehingga h = 90°!. Latihan: uji satu nilai batas yang sah pada rumus 14B dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14B (Menghitung tinggi matahari saat tengah hari): pratinjau segitiga PZS; astronomi observasi di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14A ke 14C (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Menghitung tinggi matahari saat tengah hari'.</p>

  </details>

  <details>
  <summary><h3>C. Menggunakan formula empat bagian untuk azimut bintang</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Menggunakan formula empat bagian untuk azimut bintang' dari konsep terkait di Bab 14.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana azimut A muncul dari rumus empat bagian tanpa menghitung tinggi h dua kali. Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 14.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula empat bagian untuk azimut bintang A (diukur dari utara) pada segitiga PZS dengan lintang φ, deklinasi δ, dan sudut jam H adalah: cot A = (cos φ tan δ − sin φ cos H) / sin H, ekuivalen dengan sin φ cos H = cos φ tan δ − sin H cot A.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan φ, δ, dan H ke pembilang cos φ tan δ − sin φ cos H dan penyebut sin H, lalu gunakan atan2 untuk menentukan kuadran azimut A secara tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada φ = 30°, δ = 20°, dan H = 45°: cos 30° tan 20° − sin 30° cos 45° = (0,86603)(0,36397) − (0,5)(0,70711) = 0,31521 − 0,35355 = −0,03834. Dibagi sin 45° = 0,70711 memberi cot A ≈ −0,05422 ⇒ A ≈ 93,10° (atau 266,90° sesuai tanda barat/timur sudut jam H). Latihan: selesaikan ulang soal 'Menggunakan formula empat bagian untuk azimut bintang' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14C (Menggunakan formula empat bagian untuk azimut bintang): pratinjau segitiga PZS; astronomi observasi di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14B ke 14D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Menggunakan formula empat bagian untuk azimut bintang'.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung kasus bintang sirkumpolar (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Menghitung kasus bintang sirkumpolar (pratinjau)' secara konsisten pada contoh 14D.</p>

  <h4>Poin bahasan</h4>
  <p>Mengenalkan syarat |φ + δ| ≥ 90° saat bintang tidak pernah terbenam di bawah ufuk. Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi minimum (H = 180°): sin h_min = sin φ sin δ − cos φ cos δ = −cos(φ + δ).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika h_min > 0, bintang selalu tampak sepanjang malam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengamat di lintang φ = 40°U dan bintang berdeklinasi δ = 60°U, cek syarat sirkumpolar |φ + δ| = 100° ≥ 90°. Tinggi minimum bintang di kulminasi bawah adalah h_min = φ + δ − 90° = 10° > 0° sehingga bintang tidak pernah terbenam. Latihan: uji satu nilai batas yang sah pada rumus 14D dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14D (Menghitung kasus bintang sirkumpolar (pratinjau)): pratinjau segitiga PZS; astronomi observasi di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 14C ke 14E (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Menghitung kasus bintang sirkumpolar (pratinjau)'.</p>

  </details>

  <details>
  <summary><h3>E. Batas cakupan dengan Buku 24</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Capaian belajar: menjelaskan prinsip 'Batas cakupan dengan Buku 24' serta memverifikasinya pada contoh 14E.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan bahwa waktu sideris, refraksi atmosfer, dan sistem ekliptika sepenuhnya milik Buku 24. Alur materi bergerak dari perumusan teori ke contoh terhitung 14E.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 22 fokus pada rumus trigonometri murninya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berpindah ke Buku 24 setelah menguasai seluruh 6 kasus penyelesaian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga PZS dengan φ = 30°, δ = 20°, H = 45°: cos z = sin 30° sin 20° + cos 30° cos 20° cos 45° ≈ 0,7465 ⇒ z ≈ 41,71° (tinggi bintang h ≈ 48,29°). Latihan: selesaikan ulang soal 'Batas cakupan dengan Buku 24' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 14E (Batas cakupan dengan Buku 24): pratinjau segitiga PZS; astronomi observasi di Buku 24.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 14 menuju Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Batas cakupan dengan Buku 24'.</p>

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
  <p>Sasaran subbab 15A: menurunkan konsep 'Pembatalan angka (catastrophic cancellation) pada hukum kosinus' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan mengapa cos a = cos b cos c + sin b sin c cos A kehilangan ketelitian saat a ≈ 0° atau a ≈ 180°. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dekat 0°: 1 − cos a ≈ a²/2 sehingga banyak digit depan saling menghilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Solusi: ubah ke rumus sinus kuadrat setengah sudut (haversine)!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada a = 0,01°, cos a = 0,999999985 memerlukan minimal 9 digit angka penting agar akurat. Latihan: buat satu contoh sederhana bertema 'Pembatalan angka (catastrophic cancellation) pada hukum kosinus' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15A (Pembatalan angka (catastrophic cancellation) pada hukum kosinus): hukum segitiga oblik Bab 15; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 14 (Hubungan dengan Astronomi Sferis (Pratinjau Buku 24)) ke 15B (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Pembatalan angka (catastrophic cancellation) pada hukum kosinus'.</p>

  </details>

  <details>
  <summary><h3>B. Keunggulan mutlak rumus tan(A/2) pada SSS</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Keunggulan mutlak rumus tan(A/2) pada SSS' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa tan(A/2) tetap akurat baik untuk sudut sangat lancip maupun sangat tumpul. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(A/2) = √[sin(s−b)sin(s−c) / (sin s sin(s−a))].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tan(A/2) sebagai pilihan default untuk implementasi perangkat lunak SSS.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada SSS sangat lancip (a = 0,02 rad, b = 0,02 rad, c = 0,03 rad, s = 0,035 rad), hukum kosinus menghasilkan cos A ≈ 0,4375 dengan kehilangan angka berarti, sedangkan rumus setengah sudut tan(A/2) = √(sin(s−b)sin(s−c)/(sin s sin(s−a))) hanya memakai sinus sudut kecil sehingga stabil hingga presisi penuh mesin. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Keunggulan mutlak rumus tan(A/2) pada SSS'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15B (Keunggulan mutlak rumus tan(A/2) pada SSS): hukum segitiga oblik Bab 15; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15A ke 15C (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Keunggulan mutlak rumus tan(A/2) pada SSS'.</p>

  </details>

  <details>
  <summary><h3>C. Kapan hukum sinus gagal memberi presisi tinggi?</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 15C: memahami dan menerapkan 'Kapan hukum sinus gagal memberi presisi tinggi?'.</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bahwa dekat 90° turunan d(arcsin y)/dy = 1/√(1−y²) membengkak sangat besar. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kecil Δy = 0,0001 pada y = 0,9999 menggeser sudut sebesar 0,8°!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cos atau tan bila sudut dugaan berada di kisaran 80°–100°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Inilah sebabnya pada segitiga hampir siku-siku, rumus kosinus jauh lebih dapat dipercaya daripada hukum sinus. Latihan: buat satu contoh sederhana bertema 'Kapan hukum sinus gagal memberi presisi tinggi?' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15C (Kapan hukum sinus gagal memberi presisi tinggi?): hukum segitiga oblik Bab 15; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15B ke 15D (Smart &amp; Green, 1977, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Kapan hukum sinus gagal memberi presisi tinggi?'.</p>

  </details>

  <details>
  <summary><h3>D. Menangani pembulatan argumen sedikit di luar [−1, 1]</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Menangani pembulatan argumen sedikit di luar [−1, 1]' dari konsep terkait di Bab 15.</p>

  <h4>Poin bahasan</h4>
  <p>Menjelaskan praktik pemrograman aman clamp(x, −1, 1) saat galat pembulatan menghasilkan cos A = 1,0000002. Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 15.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_aman = max(−1, min(1, x)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan clamp hanya jika kelebihan < 10⁻⁶. 2. bila lebih besar, data input memang tidak valid!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada komputer IEEE-754, galat pembulatan dapat menghasilkan argumen cos A = 1,0000002 sehingga memicu galat domain NaN pada arccos(1,0000002). Menerapkan penjepit clamp(x, −1, 1) mengubah nilai menjadi tepat 1,0 sehingga mengembalikan A = 0° secara aman. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Menangani pembulatan argumen sedikit di luar [−1, 1]'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15D (Menangani pembulatan argumen sedikit di luar [−1, 1]): hukum segitiga oblik Bab 15; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 15C ke 15E (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Menangani pembulatan argumen sedikit di luar [−1, 1]'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan akurasi dua metode</h3></summary>

  <p><strong>Catatan:</strong> Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Keterampilan utama: menerapkan prosedur 'Latihan membandingkan akurasi dua metode' secara konsisten pada contoh 15E.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung sudut A pada segitiga kecil a = 0,5°, b = 0,6°, c = 0,7° memakai hukum kosinus vs tan(A/2). Penekanan utama ada pada ketepatan konsep dan keterkaitan antar-langkah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan hasil 6 digit dengan 4 digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat betapa tajam penurunan galat pada rumus setengah sudut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk segitiga datar hampir tepat, hasil keduanya mendekati nilai kosinus datar 44,42°. Latihan: buat satu contoh sederhana bertema 'Latihan membandingkan akurasi dua metode' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 15E (Latihan membandingkan akurasi dua metode): hukum segitiga oblik Bab 15; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 15 menuju Bab 16 (Identitas Tambahan dan Dualitas Kompleks) (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Latihan membandingkan akurasi dua metode'.</p>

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
  <p>Pembaca sanggup menguasai 'Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)' sesuai cakupan Bab 16 (Identitas Tambahan dan Dualitas Kompleks).</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin²(a/2) = sin²((b−c)/2) + sin b sin c sin²(A/2) langsung dari hukum kosinus sisi. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>hav(a) = hav(b − c) + sin b sin c · hav(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan identitas cos x = 1 − 2 sin²(x/2) pada kedua sisi hukum kosinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sisi kecil a = 0,1 rad, b = 0,15 rad, C = 60°, rumus sferis eksak memberi c ≈ 0,13229 rad, selisih tipis dari hukum kosinus datar √(0,01 + 0,0225 − 0,015) = 0,13229 rad hingga 5 desimal. Latihan: verifikasi jawaban contoh 16A memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16A (Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)): hukum segitiga oblik Bab 16; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 15 (Stabilitas Numerik dan Pemilihan Rumus Terbaik) ke 16B (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Aturan sin²(a/2) versi kosinus sisi (fondasi haversine)'.</p>

  </details>

  <details>
  <summary><h3>B. Teorema Menelaus sferis (pengantar singkat)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 16B: menurunkan konsep 'Teorema Menelaus sferis (pengantar singkat)' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Memperkenalkan perbandingan sinus pada segitiga sferis yang dipotong satu busur lingkaran besar transversal. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(sin BD / sin DC) · (sin CE / sin EA) · (sin AF / sin FB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ini adalah rumus tertua di seluruh sejarah trigonometri sferis (Menelaus, ~100 M)!.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Menelaus sferis: ambil segitiga sferis dengan titik potong transversal membagi sisi menjadi pasangan (AD = 30°, DB = 30°), (BE = 40°, EC = 20°), dan perbandingan luar sin CF / sin FA ditentukan tepat oleh (sin 30°/sin 30°) × (sin 40°/sin 20°) × (sin CF/sin FA) = 1 ⇒ sin CF / sin FA = sin 20° / sin 40° ≈ 0,5321. Latihan: periksa kembali seluruh langkah antara pada contoh 16B menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16B (Teorema Menelaus sferis (pengantar singkat)): hukum segitiga oblik Bab 16; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16A ke 16C (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Teorema Menelaus sferis (pengantar singkat)'.</p>

  </details>

  <details>
  <summary><h3>C. Teorema Ceva sferis (konkurensi garis besar)</h3></summary>

  <p><strong>Catatan:</strong> Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Teorema Ceva sferis (konkurensi garis besar)' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menyatakan syarat agar tiga lingkaran besar dari puncak A, B, C berpotongan di satu titik yang sama di dalam segitiga. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sin(∠BAD)/sin(∠DAC) · sin(∠CBE)/sin(∠EBA) · sin(∠ACF)/sin(∠FCB) = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Berlaku sebagai alat bukti bahwa garis berat dan garis bagi berpotongan di satu titik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji Ceva sferis: pada segitiga sferis sama sisi dengan tiga garis besar berat (sudut puncak terbagi sama besar 35° dan 35°), hasil kali rasio sinus ketiga pasangan sudut adalah (sin 35°/sin 35°) × (sin 35°/sin 35°) × (sin 35°/sin 35°) = 1, memverifikasi kekonkurenan secara eksak. Latihan: verifikasi jawaban contoh 16C memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16C (Teorema Ceva sferis (konkurensi garis besar)): hukum segitiga oblik Bab 16; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16B ke 16D (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Teorema Ceva sferis (konkurensi garis besar)'.</p>

  </details>

  <details>
  <summary><h3>D. Rumus Cagnoli untuk luas dari dua sisi dan sudut apit</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 16D: memahami dan menerapkan 'Rumus Cagnoli untuk luas dari dua sisi dan sudut apit'.</p>

  <h4>Poin bahasan</h4>
  <p>Menurunkan sin(E/2) = [sin(b/2) sin(c/2) sin A] / cos(a/2) untuk langsung menghitung E dari SAS. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>tan(E/2) = [tan(b/2) tan(c/2) sin A] / [1 + tan(b/2) tan(c/2) cos A].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sangat praktis saat hanya (b, c, A) diketahui dan ingin luas cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga tri-kuadranal (b = c = 90°, A = 90°): tan(E/2) = 1 / 1 = 1 ⇒ E/2 = 45° ⇒ E = 90°!. Latihan: periksa kembali seluruh langkah antara pada contoh 16D menggunakan 4 desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16D (Rumus Cagnoli untuk luas dari dua sisi dan sudut apit): hukum segitiga oblik Bab 16; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 16C ke 16E (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Pastikan seluruh notasi dan konvensi tanda konsisten sepanjang pengerjaan 'Rumus Cagnoli untuk luas dari dua sisi dan sudut apit'.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan identitas turunan untuk referensi cepat</h3></summary>

  <p><strong>Catatan:</strong> Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Fokus penguasaan: membedakan aspek inti 'Ringkasan identitas turunan untuk referensi cepat' dari konsep terkait di Bab 16.</p>

  <h4>Poin bahasan</h4>
  <p>Merangkum haversine, Cagnoli, L'Huilier, dan Delambre dalam satu daftar. Kajian mempertegas perbedaan kasus khusus dan kasus umum pada Bab 16.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih sesuai input: SSS → L'Huilier, SAS → Cagnoli, jarak kecil → haversine.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh identitas ini tetap konsisten 100% di bawah limit R → ∞.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada segitiga dengan a = 50°, b = 60°, c = 70°, jumlah sudut hasil sferis adalah 53,01° + 67,10° + 78,46° ≈ 198,57° > 180°, melampaui batas datar sebesar lebihan sferis E ≈ 18,57°. Latihan: verifikasi jawaban contoh 16E memakai identitas atau metode pembanding lain.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 16E (Ringkasan identitas turunan untuk referensi cepat): hukum segitiga oblik Bab 16; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 16 menuju Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) (Van Brummelen, 2013, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Waspadai salah tafsir syarat domain dan satuan saat menyelesaikan 'Ringkasan identitas turunan untuk referensi cepat'.</p>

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
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Salah tanda minus pada hukum kosinus sudut' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Memperlihatkan dampak fatal menulis cos A = +cos B cos C + sin B sin C cos a. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk benar: cos A = −cos B cos C + sin B sin C cos a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tanda selalu dengan segitiga tri-kuadranal (90°, 90°, 90°).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Uji kesalahan tanda: untuk A = 60°, B = 70°, C = 80°, rumus salah cos a = (cos A − cos B cos C)/(sin B sin C) memberi cos a ≈ 0,468 ⇒ a ≈ 62,1°, berbeda jauh dari rumus benar cos a = (cos A + cos B cos C)/(sin B sin C) ≈ 0,605 ⇒ a ≈ 52,8°. Latihan: uji satu nilai batas yang sah pada rumus 17A dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17A (Salah tanda minus pada hukum kosinus sudut): hukum segitiga oblik Bab 17; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 16 (Identitas Tambahan dan Dualitas Kompleks) ke 17B (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Salah tanda minus pada hukum kosinus sudut'.</p>

  </details>

  <details>
  <summary><h3>B. Menggunakan hukum sinus tanpa mengecek sudut tumpul</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Menggunakan hukum sinus tanpa mengecek sudut tumpul' sesuai cakupan Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis).</p>

  <h4>Poin bahasan</h4>
  <p>Menunjukkan bagaimana arcsin selalu mengembalikan nilai di (0°, 90°) sehingga berisiko kehilangan sudut tumpul. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus untuk sudut terbesar terlebih dahulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat urutan a > b ⇔ A > B pada setiap jawaban.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menghitung sin B = 0,8000 pada segitiga dengan sudut tumpul B = 126,87°, menekan arcsin di kalkulator hanya memberi 53,13°; wajib cek pertidaksamaan sisi-sudut untuk menolak atau menerima komplemen 126,87°. Latihan: selesaikan ulang soal 'Menggunakan hukum sinus tanpa mengecek sudut tumpul' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17B (Menggunakan hukum sinus tanpa mengecek sudut tumpul): hukum segitiga oblik Bab 17; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17A ke 17C (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Menggunakan hukum sinus tanpa mengecek sudut tumpul'.</p>

  </details>

  <details>
  <summary><h3>C. Mengabaikan cabang kedua pada kasus SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan aturan uji (a − b)(A − B_i) > 0 untuk menemukan kedua solusi valid.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 17C: menurunkan konsep 'Mengabaikan cabang kedua pada kasus SSA dan AAS' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Mengingatkan aturan uji (a − b)(A − B_i) > 0 untuk menemukan kedua solusi valid. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memeriksa B_1 = arcsin k DAN B_2 = 180° − B_1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan kedua segitiga secara terpisah lengkap dengan E masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kasus SSA dengan a = 50°, b = 65°, dan A = 48,59° sehingga sin B = sin 65° sin 48,59° / sin 50° ≈ 0,8872 (atau contoh sin B = 0,7500), mengabaikan uji b > a membuat cabang kedua tumpul B_2 = 180° − arcsin(sin B) hilang dari solusi. Latihan: uji satu nilai batas yang sah pada rumus 17C dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17C (Mengabaikan cabang kedua pada kasus SSA dan AAS): hukum segitiga oblik Bab 17; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17B ke 17D (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Mengabaikan cabang kedua pada kasus SSA dan AAS'.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung sudut ketiga dengan 180° − (A + B)</h3></summary>

  <p><strong>Catatan:</strong> Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Menghitung sudut ketiga dengan 180° − (A + B)' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Menegaskan berulang kali bahwa pada bola tidak ada rumus C = 180° − A − B. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan hukum kosinus sudut atau Analogi Napier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu cek bahwa A + B + C > 180°.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan segitiga ASA dengan A = 60°, B = 70°, c = 50°. Mengira C = 180° − (60° + 70°) = 50° salah fatal; nilai eksak dari hukum kosinus sudut adalah cos C = −cos 60° cos 70° + sin 60° sin 70° cos 50° ≈ 0,35211 ⇒ C ≈ 69,38° (selisih +19,38°). Latihan: selesaikan ulang soal 'Menghitung sudut ketiga dengan 180° − (A + B)' dengan data numerik berbeda dan cocokkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17D (Menghitung sudut ketiga dengan 180° − (A + B)): hukum segitiga oblik Bab 17; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 17C ke 17E (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Periksa ketelitian pembulatan angka antara sebelum menarik kesimpulan di 'Menghitung sudut ketiga dengan 180° − (A + B)'.</p>

  </details>

  <details>
  <summary><h3>E. Memasukkan kilometer langsung ke sin/cos</h3></summary>

  <p><strong>Catatan:</strong> Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 17E: memahami dan menerapkan 'Memasukkan kilometer langsung ke sin/cos'.</p>

  <h4>Poin bahasan</h4>
  <p>Mengingatkan bahwa seluruh a, b, c harus dalam satuan sudut (radian atau derajat). Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ubah s ke θ = s / R (radian).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bahwa semua nilai sinus dan kosinus berada di [−1, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung lebihan sferis E = 30° lalu langsung mengalikannya dengan R² = 6.371² tanpa mengubah 30° ke π/6 rad menghasilkan luas 30 kali lipat terlalu besar (salah satuan fatal). Latihan: uji satu nilai batas yang sah pada rumus 17E dan tafsirkan maknanya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 17E (Memasukkan kilometer langsung ke sin/cos): hukum segitiga oblik Bab 17; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Bab 17 menuju Bab 18 (Latihan Sintesis Lengkap Enam Kasus) (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Cek ulang kesesuaian besaran input terhadap syarat berlakunya rumus 'Memasukkan kilometer langsung ke sin/cos'.</p>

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
  <p>Capaian belajar: menjelaskan prinsip 'Sintesis 1' serta memverifikasinya pada contoh 18A.</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan ketiga sudut A, B, C, lebihan E, dan memverifikasi dengan rumus L'Huilier. Alur materi bergerak dari perumusan teori ke contoh terhitung 18A.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keliling = 190° < 360° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dengan hukum kosinus lalu cek rasio hukum sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SSS (a = 75°, b = 60°, c = 55°): dari hukum kosinus sisi diperoleh A ≈ 92,26°, B ≈ 63,62°, dan C ≈ 57,93° (jumlah sudut 213,81° > 180°, lebihan sferis E = 33,81°). Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Sintesis 1'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18A (Sintesis 1): hukum segitiga oblik Bab 18; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 17 (Kesalahan Umum dalam Hukum Trigonometri Sferis) ke 18B (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Sintesis 1'.</p>

  </details>

  <details>
  <summary><h3>B. Sintesis 2: AAA penuh (A = 105°, B = 80°, C = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling < 360°.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Kompetensi akhir: menyelesaikan kasus bertema 'Sintesis 2' dengan perhitungan terverifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Menyelesaikan ketiga sisi a, b, c dari tiga sudut dan memverifikasi keliling < 360°. Penjelasan memadukan representasi analitis dengan latihan mandiri pembaca.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah sudut = 250° ∈ (180°, 540°); 105 + 80 − 65 = 120° < 180° (valid!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hukum kosinus sudut atau segitiga kutub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu AAA (A = 72°, B = 64°, C = 80°): lebihan sferis E = 72° + 64° + 80° − 180° = 36°; gunakan hukum kosinus sudut cos a = (cos A + cos B cos C)/(sin B sin C) untuk memperoleh ketiga sisi a, b, c. Latihan: buat satu contoh sederhana bertema 'Sintesis 2' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18B (Sintesis 2): hukum segitiga oblik Bab 18; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18A ke 18C (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Sintesis 2'.</p>

  </details>

  <details>
  <summary><h3>C. Sintesis 3: SAS penuh (b = 80°, c = 45°, A = 70°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca sanggup menguasai 'Sintesis 3' sesuai cakupan Bab 18 (Latihan Sintesis Lengkap Enam Kasus).</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung a, B, C memakai hukum kosinus lalu formula empat bagian/Napier, serta E via Cagnoli. Uraian menghubungkan definisi baku dengan verifikasi numerik langsung.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos a = cos 80° cos 45° + sin 80° sin 45° cos 70°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi silang dengan rasio hukum sinus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SAS (b = 48°, c = 66°, A = 54°): hitung sisi a dengan cos a = cos 48° cos 66° + sin 48° sin 66° cos 54° ≈ 0,67123 ⇒ a ≈ 47,84°, lalu cari sudut B dan C lewat Analogi Napier. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Sintesis 3'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18C (Sintesis 3): hukum segitiga oblik Bab 18; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18B ke 18D (Green, 1985, Bab 1–2).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Sintesis 3'.</p>

  </details>

  <details>
  <summary><h3>D. Sintesis 4: ASA penuh (B = 85°, C = 55°, a = 65°)</h3></summary>

  <p><strong>Catatan:</strong> Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Sasaran subbab 18D: menurunkan konsep 'Sintesis 4' secara runtut dan tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Menghitung A, b, c memakai hukum kosinus sudut dan Analogi Napier. Pokok bahasan dilengkapi pengecekan konsistensi hasil terhadap kasus acuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cos A = −cos 85° cos 55° + sin 85° sin 55° cos 65°.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek konsistensi hasil terhadap dualitas kutub.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu ASA (A = 50°, B = 68°, c = 55°): hitung sudut C dengan cos C = −cos 50° cos 68° + sin 50° sin 68° cos 55° ≈ 0,16645 ⇒ C ≈ 80,42°, lalu cari sisi a dan b lewat Analogi Napier dual. Latihan: buat satu contoh sederhana bertema 'Sintesis 4' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18D (Sintesis 4): hukum segitiga oblik Bab 18; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18C ke 18E (Todhunter, 2025, Bab 8).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Sintesis 4'.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis 5: kasus ambigu SSA dan AAS</h3></summary>

  <p><strong>Catatan:</strong> Mengerjakan satu soal SSA 2 solusi (a = 45°, b = 60°, A = 40°) dan satu soal AAS 1 solusi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Indikator tuntas: membuktikan keterkaitan 'Sintesis 5' dan memeriksa validitas hasilnya.</p>

  <h4>Poin bahasan</h4>
  <p>Mengerjakan satu soal SSA 2 solusi (a = 45°, b = 60°, A = 40°) dan satu soal AAS 1 solusi. Inti materi dirangkai agar langsung siap digunakan pada subbab berikutnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cek tanda (a − b)(A − B_i) > 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua cabang lengkap beserta E_1 dan E_2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Latihan terpadu SSA (a = 45°, b = 55°, A = 40°): hitung sin B = (sin 55° sin 40°)/sin 45° ≈ 0,74463 ⇒ B_1 ≈ 48,13° dan B_2 ≈ 131,87°; karena b > a (55° > 45°), kedua cabang memenuhi syarat sehingga terdapat 2 solusi valid. Latihan: balik salah satu besaran diketahui dan ditanyakan pada kasus 'Sintesis 5'.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18E (Sintesis 5): hukum segitiga oblik Bab 18; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung 18D ke 18F (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Jangan mengasumsikan berlaku sifat geometri bidang datar pada persoalan 'Sintesis 5'.</p>

  </details>

  <details>
  <summary><h3>F. Uji diagnostik benar/salah Buku 22</h3></summary>

  <p><strong>Catatan:</strong> Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Target kompetensi Bab 18F: memahami dan menerapkan 'Uji diagnostik benar/salah Buku 22'.</p>

  <h4>Poin bahasan</h4>
  <p>Lima pernyataan uji mencakup seluruh hukum oblik, dualitas, dan ambiguitas sebagai persiapan melangkah ke Buku 23–24. Pembahasan menyoroti syarat berlakunya rumus dan interpretasi geometrisnya.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib memberi bukti atau contoh tandingan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menutup seluruh rangkaian trigonometri sferis teoretis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>(1) 'Hukum sinus sferis bersifat swadual' (Benar). (2) 'Kasus AAA di bola memiliki banyak solusi sebangun' (Salah, tunggal!). (3) 'Pada bola, AAS dapat memiliki dua solusi valid' (Benar). (4) 'Tanda depan cos B cos C pada hukum kosinus sudut adalah negatif' (Benar). (5) 'Rumus haversine diturunkan langsung dari hukum kosinus sisi' (Benar). Latihan: buat satu contoh sederhana bertema 'Uji diagnostik benar/salah Buku 22' lalu tuliskan langkah penyelesaiannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Lingkup 18F (Uji diagnostik benar/salah Buku 22): hukum segitiga oblik Bab 18; aturan Napier di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Penutup Buku 22; prasyarat Buku 23 (Navigasi Lingkaran Besar dan Jarak Haversine) (Van Brummelen, 2013, Bab 9).</p>

  <h4>Kesalahan umum</h4>
  <p>Hindari melompati verifikasi hasil antara atau salah memindahkan tanda pada 'Uji diagnostik benar/salah Buku 22'.</p>

  </details>

</details>
