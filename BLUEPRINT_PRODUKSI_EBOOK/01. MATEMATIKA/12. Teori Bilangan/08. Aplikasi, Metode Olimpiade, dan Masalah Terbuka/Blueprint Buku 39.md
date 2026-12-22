<h1>Terkaan Klasik: Perfect Ganjil, Mersenne, dan Hipotesis Riemann</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 08. Aplikasi, Metode Olimpiade, dan Masalah Terbuka | Buku 39.</p>

<p><strong>Batas Cakupan:</strong> pengantar terstruktur terhadap tiga masalah terbuka klasik teori bilangan — keberadaan bilangan sempurna ganjil, ketakterhinggaan prima Mersenne (beserta prima Sophie Germain dan uji Lucas–Lehmer secara ringkas), serta pernyataan dan konsekuensi utama Hipotesis Riemann — dengan disiplin pelaporan status ilmiah per Desember 2026. Tidak mencakup teori analitik fungsi L secara mendalam, bukti formal Teorema Bilangan Prima, implementasi kode GPU GIMPS, maupun pembahasan penuh konjektur Goldbach dan Collatz.</p>

<h2>Daftar Bab Buku 39</h2>
<ol>
  <li>Bab 1: Gagasan terkaan klasik</li>
  <li>Bab 2: Bilangan sempurna ganjil</li>
  <li>Bab 3: Batas bawah bilangan sempurna ganjil</li>
  <li>Bab 4: Terkaan banyaknya prima Mersenne</li>
  <li>Bab 5: Prima Sophie Germain</li>
  <li>Bab 6: Uji prima Mersenne secara ringkas</li>
  <li>Bab 7: Pernyataan hipotesis Riemann</li>
  <li>Bab 8: Hubungan hipotesis Riemann dan sebaran prima</li>
  <li>Bab 9: Akibat bila hipotesis benar</li>
  <li>Bab 10: Tafsiran status terkaan hari ini</li>
  <li>Bab 11: Tabel terkaan dan akibatnya</li>
  <li>Bab 12: Kesalahan umum terkaan klasik</li>
  <li>Bab 13: Latihan sempurna ganjil</li>
  <li>Bab 14: Latihan Mersenne</li>
  <li>Bab 15: Soal cerita menilai klaim bilangan</li>
  <li>Bab 16: Menaksir kemajuan penelitian</li>
  <li>Bab 17: Terkaan dan cara berpikir ilmiah</li>
  <li>Bab 18: Kajian kasus peta terkaan klasik</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan terkaan klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan perbedaan antara terkaan (konjektur), teorema, dan hasil komputasi parsial dalam teori bilangan.</p>
  <details>
  <summary><h3>A. Membedakan terkaan, bukti, dan verifikasi komputasi</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bukti numerik dalam matematika murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konjektur terbuka dari teorema terbukti serta menjelaskan mengapa sejuta contoh benar belum menjadi bukti.</p>
  <h4>Poin bahasan</h4>
  <p>Peran contoh tandingan tunggal; contoh terkaan yang tampak benar lalu gagal (misal prima Fermat F_5); peran bukti deduktif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjektur: pernyataan matematis yang diyakini benar berdasar bukti parsial/heuristik tetapi belum terbukti maupun terbantah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi klaim dengan tiga pertanyaan: apakah ada bukti deduktif? apakah ada contoh tandingan? sampai batas mana verifikasi komputasi berjalan?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: F_n = 2^{2^n} + 1 prima untuk n = 0, 1, 2, 3, 4 (3, 5, 17, 257, 65537), namun F_5 = 4.294.967.297 = 641 · 6.700.417 komposit. Latihan: cek status teorema vs konjektur bagi ketakterhinggaan prima biasa dan prima Mersenne.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika formal atau teori pembuktian aksiomatik (cabang Logika Matematika).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka landasan epistemologis seluruh buku menuju tiga terkaan utama di Bab 2, 4, dan 7. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap verifikasi hingga 10^{13} atau 10^{1500} sudah setara dengan bukti mutlak.</p>
  </details>
  <details>
  <summary><h3>B. Tiga terkaan poros: Sempurna Ganjil, Mersenne, dan Riemann</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan peta tiga masalah terbuka yang membentuk tulang punggung buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan bunyi ringkas ketiga terkaan klasik dan menghubungkannya dengan fungsi σ(n) serta ζ(s).</p>
  <h4>Poin bahasan</h4>
  <p>Keberadaan bilangan sempurna ganjil; ketakterhinggaan prima Mersenne M_p = 2^p - 1; letak seluruh nol tak trivial ζ(s) pada garis Re(s) = 1/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pertanyaan inti: (1) ∃ n ganjil, σ(n) = 2n? (2) |{p prima : 2^p - 1 prima}| = ∞? (3) ζ(s) = 0, 0 &lt; Re(s) &lt; 1 ⇒ Re(s) = 1/2?</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ulang tiap masalah dalam kalimat 'apakah benar bahwa...'; tandai jenis kuantifier (eksistensial, ketakterhinggaan, universal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membuktikan terkaan sempurna ganjil bernilai salah cukup dengan satu contoh tandingan; membantah Hipotesis Riemann cukup dengan satu nol di luar Re(s) = 1/2. Latihan: identifikasi kuantifier masing-masing dari tiga terkaan tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konjektur Goldbach atau Collatz secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peta jalan Bab 2–10. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tingkat kemudahan verifikasi contoh tandingan pada ketiga masalah tersebut.</p>
  </details>
  <details>
  <summary><h3>C. Konjektur yang mudah dinyatakan namun sulit dibuktikan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kesenjangan antara kesederhanaan redaksi dan kedalaman struktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi mengapa fungsi aditif dan multiplikatif berinteraksi pelik pada bilangan bulat.</p>
  <h4>Poin bahasan</h4>
  <p>Interaksi penjumlahan dan perkalian pada σ(n) = 2n dan 2^p - 1; sifat analitik lanjut ζ(s).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan σ(n) = 2n mencampurkan faktorisasi prima (multiplikatif) dengan jumlah pembagi (aditif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan sisi multiplikatif (p^a) dari sisi aditif (1 + p + ... + p^a) untuk melihat sumber kerumitan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = p^a, σ(p^a) = (p^{a+1} - 1)/(p - 1) harus dibagi p^a sehingga muncul deret geometri bercampur perkalian. Latihan: bandingkan kesulitan menentukan σ(n) dari faktorisasi versus memfaktorkan σ(n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode analitik tingkat lanjut seperti saring Selberg.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ketiga terkaan telah bertahan berabad-abad. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pernyataan yang bisa dipahami siswa sekolah pasti mempunyai bukti elementer pendek.</p>
  </details>
  <details>
  <summary><h3>D. Peran heuristik probabilistik dalam merumuskan terkaan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penalaran peluang bagi kelangkaan prima Mersenne.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan mengapa model peluang membantu memprediksi laju munculnya objek langka tanpa menjadi bukti.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema Bilangan Prima: peluang acak bilangan sekitar x menjadi prima ≈ 1/ln(x); prediksi Lenstra–Pomerance–Wagstaff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk M_p = 2^p - 1, ln(M_p) ≈ p ln 2, sehingga heuristik kasar memberi peluang ~ 1/(p ln 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan deret harmonik ∑ 1/p yang divergen untuk memberi alasan intuitif mengapa prima Mersenne diduga tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 100, peluang kasar prima 1/(100 ln 2) ≈ 1,44%, dan makin jarang secara logaritmik namun jumlah parsialnya tetap divergen. Latihan: hitung heuristik kasar 1/(p ln 2) untuk p = 1000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim heuristik Wagstaff sebagai bukti teoretis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju Bab 4 (Mersenne) dan Bab 16 (estimasi laju penemuan). Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan prima Mersenne 'terbukti tak hingga' hanya karena deret ∑ 1/p divergen.</p>
  </details>
  <details>
  <summary><h3>E. Standar pelaporan status terbuka pada Desember 2026</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan disiplin penulisan status riset dan tanggal acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan secara akurat batas pengetahuan terkini yang terverifikasi untuk ketiga terkaan.</p>
  <h4>Poin bahasan</h4>
  <p>Batas bawah sempurna ganjil N > 10^{1500} (Ochem &amp; Rao, 2012); prima Mersenne terbesar M_{136279841} (GIMPS, Okt 2024); 10 triliun nol pertama ζ(s) pada garis kritis (CMI).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status resmi: ketiga terkaan masih TERBUKA (belum ada bukti maupun contoh tandingan tervalidasi peer-review).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu lampirkan nama peneliti, tahun publikasi, dan sifat klaim (batas bawah, rekor komputasi, atau status terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: melaporkan 'M_{136279841} adalah prima Mersenne ke-52 yang ditemukan (GIMPS, 12 Okt 2024)' jauh lebih tepat daripada 'M_{136279841} pasti prima Mersenne terbesar selamanya'. Latihan: tulis satu kalimat status akurat bagi bilangan sempurna ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klaim pracetak arXiv yang belum lulus telaah sejawat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi standar editorial di seluruh buku. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut rekor prima Mersenne tertentu tanpa menyertakan tahun atau sumber GIMPS.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Bilangan sempurna ganjil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pengertian bilangan sempurna dan syarat perlu yang wajib dipenuhi oleh bilangan sempurna ganjil bila benar-benar ada.</p>
  <details>
  <summary><h3>A. Definisi bilangan sempurna, defisien, dan berlebih</h3></summary>
  <p><strong>Catatan:</strong> Mengulang secara ringkas klasifikasi berbasis fungsi jumlah pembagi σ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan bilangan bulat positif ke dalam sempurna, defisien, atau berlebih memakai σ(n).</p>
  <h4>Poin bahasan</h4>
  <p>σ(n) = jumlah seluruh pembagi positif n; sempurna σ(n) = 2n; defisien σ(n) &lt; 2n; berlebih σ(n) > 2n; indeks abundansi I(n) = σ(n)/n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>n sempurna ⇔ σ(n) = 2n ⇔ s(n) = σ(n) - n = n; contoh sempurna genap: 6, 28, 496, 8128.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan n = ∏ p_i^{a_i}; hitung σ(n) = ∏ (p_i^{a_i+1} - 1)/(p_i - 1); bandingkan terhadap 2n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: σ(28) = σ(2^2)·σ(7) = 7·8 = 56 = 2·28 (sempurna); σ(45) = 78 &lt; 90 (defisien); σ(12) = 28 > 24 (berlebih). Latihan: klasifikasikan 18, 496, dan 945.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat umum semua fungsi aritmetik lain (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi syarat Euler pada Subbab 2.C. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan pembagi sejati s(n) = n dari jumlah semua pembagi σ(n) = 2n.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan berlebih ganjil terkecil: 945</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kegagalan menemukan sempurna ganjil bukan berarti tak ada bilangan ganjil berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi σ(945) = 1920 > 1890 dan mematahkan anggapan bahwa bilangan ganjil selalu defisien.</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi 945 = 3^3 · 5 · 7; perhitungan σ(945) = 40 · 6 · 8 = 1920; mengapa 945 penting sebagai contoh tandingan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ(3^3) = 1 + 3 + 9 + 27 = 40; σ(5) = 6; σ(7) = 8; σ(945) = 1920 > 2·945 = 1890.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktorisasi prima 945; kalikan σ masing-masing faktor pangkat prima; bandingkan σ(n) dengan 2n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk semua ganjil n &lt; 945, berlaku σ(n) < 2n; tepat di n = 945 pertama kali muncul σ(n) > 2n. Latihan: cek σ(1575) dengan 1575 = 3^2 · 5^2 · 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bilangan weird ganjil.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.A dan memberi intuisi mengapa argumen paritas sederhana gagal. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ketiadaan sempurna ganjil berasal dari sifat bahwa σ(n) &lt; 2n untuk semua n ganjil.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Bentuk Euler bagi bilangan sempurna ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat struktur terkenal Leonhard Euler bagi sembarang sempurna ganjil N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika N ganjil dan σ(N) = 2N, maka N = p^e m^2 dengan p prima, p ∤ m, dan p ≡ e ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4>
  <p>Paritas σ(q^a) = 1 + q + ... + q^a ≡ a + 1 (mod 2) untuk q ganjil; fakta v_2(2N) = 1 memaksa tepat satu faktor prima q = p memiliki eksponen ganjil e.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika N = ∏ q_i^{a_i} ganjil dan σ(N) = 2N, maka tepat satu q_i = p memenuhi 2 ∥ (a_i + 1) ⇒ p ≡ e ≡ 1 (mod 4), sedangkan semua a_j lain genap.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 2N mod 4 (= 2); periksa paritas σ(q^a) untuk tiap prima ganjil q; simpulkan semua eksponen kecuali satu harus genap dan yang ganjil memenuhi (p ≡ 1, e ≡ 1 mod 4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 3 dan e = 1, σ(3) = 4 kelipatan 4 sehingga gagal; untuk p = 5 dan e = 1, σ(5) = 6 ≡ 2 (mod 4) sehingga memenuhi syarat. Latihan: uji kelayakan pasangan (p, e) = (7, 1), (13, 1), (13, 3), dan (5, 5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat lanjutan Touchard (N ≡ 1 mod 12 atau N ≡ 9 mod 36).</p>
  <h4>Keterkaitan</h4>
  <p>Alat utama bagi penurunan batas bawah Bab 3 dan latihan Bab 13. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat bentuk Euler N = p^e m^2 sudah cukup menjamin N sempurna (padahal 5·3^2 = 45 tidak sempurna).</p>
  </details>
  <details>
  <summary><h3>D. Bukti bahwa sempurna ganjil tidak mungkin berbentuk p^e atau p^e q^2</h3></summary>
  <p><strong>Catatan:</strong> Menyingkirkan kasus jumlah faktor prima berbeda ω(N) = 1 dan ω(N) = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara elementer bahwa bilangan sempurna ganjil wajib memiliki minimal 3 faktor prima berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas indeks abundansi I(p^a) = σ(p^a)/p^a &lt; p/(p - 1); untuk ω = 1: I(p^e) < 3/2 < 2; untuk ω = 2: I(p^e q^2) < (3/2)(5/4) = 15/8 < 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap prima ganjil q dan a ≥ 1: σ(q^a)/q^a = (1 - q^{-(a+1)})/(1 - q^{-1}) &lt; q/(q - 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih dua prima ganjil terkecil (3 dan 5); kalikan batas atas q/(q - 1); bandingkan terhadap 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: I(3^a · 5^b) &lt; (3/2)(5/4) = 15/8 = 1,875 < 2 untuk semua a, b ≥ 0, sehingga tak ada sempurna ganjil berfaktor prima 2 jenis. Latihan: buktikan jika 3 ∤ N, maka ω(N) ≥ 4 memakai 5, 7, 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti ω(N) ≥ 9 (Nielsen, 2007) atau ω(N) ≥ 12 bila 3 ∤ N.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan sifat multiplikatif σ(n) dan menyiapkan batas bawah Bab 3. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis σ(q^a)/q^a ≤ q/(q - 1) padahal ketimpangannya ketat (<) sehingga I = 2 tak mungkin tercapai di batas.</p>
  </details>
  <details>
  <summary><h3>E. Sifat prima khusus p dan hubungan σ(q^a) | 2N</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip rantai faktor yang menjadi mesin pencari larangan faktor pada riset modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat bahwa setiap pembagi prima dari σ(q^a) harus kembali membagi 2N.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan 2N = σ(N) = σ(p^e) ∏ σ(q_i^{2b_i}); implikasi bahwa setiap faktor prima ganjil r | σ(q^a) wajib menjadi salah satu faktor prima N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika q^a ∥ N dan r prima ganjil dengan r | σ(q^a), maka r | N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan p^e atau q^2 kecil ke dalam σ(·); faktorkan σ(q^a); tambahkan semua faktor prima ganjilnya sebagai faktor wajib N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila 3^2 ∥ N, maka σ(3^2) = 13 wajib membagi N sehingga 13 | N. Bila 3^4 ∥ N, maka σ(3^4) = 121 = 11^2 memaksa 11 | N. Latihan: cari faktor prima wajib jika 5^2 ∥ N dan 7^2 ∥ N.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan pohon percabangan komputasi Ochem &amp; Rao secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti teknik pembuktian batas bawah Bab 3. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengeluarkan faktor 2 saat menyimpulkan pembagi dari σ(q^a) harus membagi N.</p>
  </details>
  <details>
  <summary><h3>F. Kontras terhadap bilangan sempurna genap Euclid–Euler</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kesulitan kasus ganjil berdampingan dengan tuntasnya kasus genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum teorema Euclid–Euler: n genap sempurna ⇔ n = 2^{p-1}(2^p - 1) dengan 2^p - 1 prima.</p>
  <h4>Poin bahasan</h4>
  <p>Karakterisasi penuh sempurna genap; pemetaan satu-satu antara sempurna genap dan prima Mersenne; alasan mengapa teknik faktorisasi 2^{k-1} tidak dapat dipindahkan ke kasus ganjil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n = 2^{k-1} m (m ganjil, k ≥ 2): σ(n) = (2^k - 1)σ(m) = 2^k m ⇒ m | (2^k - 1) ⇒ m = 2^k - 1 prima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis n = 2^{k-1} m; manfaatkan fakta gcd(2^{k-1}, m) = 1 untuk memisahkan σ(2^{k-1}) = 2^k - 1 dari σ(m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 2 → 6, p = 3 → 28, p = 5 → 496, p = 7 → 8128. Latihan: hitung bilangan sempurna genap berikutnya yang bersesuaian dengan p = 13.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang bukti penuh bagian Euclid–Euler (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 (sempurna ganjil) langsung ke Bab 4 (Mersenne). Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 2^{p-1}(2^p - 1) selalu sempurna untuk setiap p prima (gagal pada p = 11).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Batas bawah bilangan sempurna ganjil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara matematikawan mendorong batas bawah ukuran, jumlah faktor, dan komponen terbesar bilangan sempurna ganjil.</p>
  <details>
  <summary><h3>A. Batas klasik dan loncatan menuju 10^{1500}</h3></summary>
  <p><strong>Catatan:</strong> Mencatat sejarah peningkatan batas bawah N secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan capaian Ochem &amp; Rao (2012) yang membuktikan N > 10^{1500}.</p>
  <h4>Poin bahasan</h4>
  <p>Perjalanan historis: Brent, Cohen, &amp; te Riele (1991) N > 10^{300}; Ochem &amp; Rao (2012) N > 10^{1500} di Mathematics of Computation.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga batas utama Ochem &amp; Rao (2012): N > 10^{1500}; banyak faktor prima total Ω(N) ≥ 101; komponen prima terbesar p^a > 10^{62}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat ketiga batas beserta satuan kuantitatifnya (magnitudo, Ω(N), dan p^a); jangan mencampur Ω(N) (dengan multiplisitas) dan ω(N) (berbeda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 10^{1500} jauh melebihi jumlah partikel di alam semesta teramati (~10^{80}), namun tetap bukan bukti bahwa N tidak ada. Latihan: bedakan arti Ω(N) ≥ 101 dan ω(N) ≥ 9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan detail algoritme percabangan komputer asli.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.E ke verifikasi literatur modern. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan batas Ω(N) ≥ 101 (dengan multiplisitas) dengan ω(N) (banyak prima berbeda).</p>
  </details>
  <details>
  <summary><h3>B. Prinsip larangan faktor berantai (factor chains)</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan mekanisme sederhana bagaimana faktor kecil ditolak satu demi satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara ringkas bagaimana keberadaan satu prima memicu kontradiksi rantai di dalam σ(q^a) | 2N.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan larangan awal S = {127, 19, 7, 11, ...}; kontradiksi bila rantai memaksa p_1 | N dan p_2 | N sehingga indeks abundansi I(N) > 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila suatu himpunan faktorisasi parsial menghasilkan σ(n_0)/n_0 > 2, maka N tidak mungkin mengandung seluruh faktor tersebut sekaligus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih faktor q^a kecil; hitung faktor prima wajib dari σ(q^a); tambahkan faktor prima baru; periksa apakah hasil kali indeks abundansi melampaui 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika N = 3^2 · 5^2 · 7^2 · 11^2 · ..., cek I(3^2) = 13/9, I(5^2) = 31/25, I(7^2) = 57/49; setiap tambahan faktor menaikkan I(N) mendekati atau melewati 2. Latihan: hitung I(3^2 · 5^2 · 13) untuk melihat seberapa dekat nilainya ke 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan percabangan ratusan juta kasus komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 2.E dalam konteks Ochem &amp; Rao (2012). Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'I(N) > 2 berarti N pasti ada' alih-alih kontradiksi terhadap σ(N) = 2N.</p>
  </details>
  <details>
  <summary><h3>C. Batas jumlah faktor prima berbeda ω(N)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bukti batas atas I(N) untuk ω(N) kecil dari batas bawah total Ω(N).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara elementer bahwa 3 ∤ N ⇒ ω(N) ≥ 4, serta merujuk hasil Nielsen ω(N) ≥ 9.</p>
  <h4>Poin bahasan</h4>
  <p>Hasil Nielsen (2007): ω(N) ≥ 9, dan bila 3 ∤ N maka ω(N) ≥ 12; bukti elementer 3 ∤ N memakai prima 5, 7, 11.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 3 ∤ N dengan ω = 3: I(N) &lt; (5/4)(7/6)(11/10) = 385/240 = 77/48 < 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan batas atas q/(q - 1) dari prima ganjil terkecil yang diperbolehkan; hentikan tepat sebelum hasil kali mencapai 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 · 7 · 11 menghasilkan batas atas 77/48 ≈ 1,604 &lt; 2, sehingga bila 3 ∤ N mustahil hanya ada 3 prima berbeda. Latihan: uji batas atas I(N) untuk 4 prima terkecil tanpa 3 (yaitu 5, 7, 11, 13).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan penuh teorema Nielsen (2007) di Mathematics of Computation.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.D dan Subbab 3.A. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan ω(N) ≥ 9 hanya dengan menghitung hasil kali 3/2 · 5/4 · ... tanpa melihat faktorisasi σ.</p>
  </details>
  <details>
  <summary><h3>D. Batas komponen prima terbesar dan faktor prima terbesar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep 'komponen' p^a sebagai pembagi pangkat prima maksimal dari N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan komponen terbesar (p^a > 10^{62}) dari faktor prima tunggal terbesar.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi komponen p^a ∥ N; hasil Ochem &amp; Rao (2012) p^a > 10^{62}; peran komponen besar dalam mencegah N terlalu kecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p^a disebut komponen dari N bila p^a | N dan p^{a+1} ∤ N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan contoh kecil menjadi pangkat prima maksimal; identifikasi nilai p^a terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada N = 945 = 3^3 · 5 · 7, komponen-komponennya adalah 27, 5, dan 7 (komponen terbesar = 27). Latihan: tentukan semua komponen dan komponen terbesar dari 1575.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas komputer lanjutan di atas 10^{62} dari pracetak non-peer-review.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi profil batas bawah Ochem &amp; Rao (2012). Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan 'komponen terbesar' dengan 'faktor prima terbesar' (misalnya pada 945: 27 ≠ 7).</p>
  </details>
  <details>
  <summary><h3>E. Mengapa batas 10^{1500} tidak pernah membuktikan ketidakadaan</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas logis dari metode pencarian batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan analogi contoh tandingan sangat besar (seperti angka Skewes) untuk menguji intuisi.</p>
  <h4>Poin bahasan</h4>
  <p>Fakta bahwa ada fenomena teori bilangan yang baru berbalik arah jauh di atas 10^{100}; makna matematis 'tidak ada di bawah 10^{1500}'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pernyataan '∀ N &lt; 10^{1500}, σ(N) ≠ 2N' secara logika tetap kompatibel dengan '∃ N > 10^{1500}, σ(N) = 2N'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan bukti hingga batas B terhadap bukti universal; identifikasi celah eksistensial di atas B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kegagalan menemukan sempurna ganjil di bawah 10^{1500} tidak menutup kemungkinan munculnya satu bilangan eksotis dengan lebih dari 101 faktor prima di atas 10^{1500}. Latihan: rumuskan secara singkat perbedaan antara 'tak ditemukan' dan 'terbukti tak ada'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan nilai tepat konstanta Skewes.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.A dengan penutup Bab 3. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'karena lebih besar dari 10^{1500}, bilangan sempurna ganjil praktis pasti tidak ada'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Terkaan banyaknya prima Mersenne</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bilangan Mersenne M_p = 2^p - 1, syarat perlu p prima, faktor pembagi potensial, dan terkaan ketakterhinggaannya.</p>
  <details>
  <summary><h3>A. Definisi bilangan Mersenne dan syarat perlu p prima</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa eksponen komposit langsung membuat 2^n - 1 komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika 2^n - 1 prima (n ≥ 2), maka n wajib berupa bilangan prima.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas a^k - 1 = (a - 1)(a^{k-1} + ... + 1); faktorisasi 2^{ab} - 1 habis dibagi 2^a - 1 dan 2^b - 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_n = 2^n - 1; bila n = ab dengan a, b > 1, maka 2^a - 1 merupakan pembagi sejati dari M_n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis n = ab; substitusikan x = 2^a ke dalam x^b - 1; tunjukkan 1 &lt; 2^a - 1 < 2^{ab} - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: M_6 = 63 habis dibagi M_2 = 3 dan M_3 = 7; M_4 = 15 habis dibagi M_2 = 3. Latihan: faktorkan M_9 = 511 memakai pembagi M_3 = 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat umum bilangan Repunit (10^n - 1)/9.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi Subbab 4.B dan seluruh uji prima di Bab 6. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira konversnya berlaku, yaitu setiap p prima pasti menghasilkan M_p prima.</p>
  </details>
  <details>
  <summary><h3>B. Contoh tandingan terkecil: M_{11} = 2047</h3></summary>
  <p><strong>Catatan:</strong> Mematahkan konvers syarat perlu menggunakan p = 11.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi M_{11} = 2047 = 23 · 89 dan memeriksa bahwa 23 serta 89 memenuhi bentuk 2kp + 1.</p>
  <h4>Poin bahasan</h4>
  <p>Prima Mersenne awal: p = 2, 3, 5, 7 (3, 7, 31, 127); p = 11 gagal; pemfaktoran 2047 = 23 · 89.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{11} = 2^{11} - 1 = 2047 = 23 · 89; 23 = 2·11·1 + 1; 89 = 2·11·4 + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 2047; uji pembagi berbentuk 2kp + 1 = 22k + 1 mulai k = 1 (yaitu 23).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: langsung pada percobaan pertama k = 1, 2047 ÷ 23 = 89 tepat tanpa sisa. Latihan: cek bentuk 2kp + 1 bagi faktor 233 dari M_{29}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode faktorisasi ECM atau NFS.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 4.A dengan teorema pembagi Euler di Subbab 4.C. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji semua bilangan ganjil 3, 5, 7, 9, ... saat memfaktorkan M_p tanpa memanfaatkan bentuk 2kp + 1.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Euler–Fermat tentang bentuk pembagi prima M_p</h3></summary>
  <p><strong>Catatan:</strong> Membatasi secara drastis kandidat pembagi prima bagi M_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap pembagi prima q dari M_p (p prima ganjil) memenuhi q ≡ 1 (mod p) dan q ≡ ±1 (mod 8).</p>
  <h4>Poin bahasan</h4>
  <p>Jika q | (2^p - 1), maka ord_q(2) = p ⇒ p | (q - 1) ⇒ q = 2kp + 1; syarat (2/q) = 1 memaksa q ≡ ±1 (mod 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p prima ganjil dan q | M_p: q = 2kp + 1 sekaligus q ≡ 1 atau 7 (mod 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kandidat q = 2kp + 1; buang nilai q ≡ 3 atau 5 (mod 8) sebelum melakukan pembagian percobaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 11, q = 23 ≡ 7 (mod 8) (sah), q = 45 (bukan prima), q = 67 ≡ 3 (mod 8) (dibuang!), q = 89 ≡ 1 (mod 8) (sah). Latihan: saring kandidat pembagi q &lt; 200 bagi M_{13} = 8191.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian hukum komplemen kedua residu kuadratik (lihat Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Mengurangi biaya pencari faktor M_p dan melatari Bab 5 (Sophie Germain). Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan syarat cukup dan perlu: q ≡ ±1 (mod 8) tidak menjamin q | M_p.</p>
  </details>
  <details>
  <summary><h3>D. Rekor prima Mersenne ke-52: M_{136279841}</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan data terverifikasi terbaru mengenai proyek GIMPS dan rekor prima Mersenne terbesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan fakta utama penemuan M_{136279841} = 2^{136279841} - 1 pada Oktober 2024.</p>
  <h4>Poin bahasan</h4>
  <p>Penemu Luke Durant (GIMPS); tanggal uji Lucas–Lehmer 12 Oktober 2024 (pengumuman 21 Okt 2024); 41.024.320 digit desimal; peralihan dari CPU pribadi ke jaringan GPU cloud.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{136279841} = 2^{136279841} - 1, prima ke-52 yang diketahui pada daftar GIMPS (dengan peringkat sementara di atas beberapa eksponen belum tuntas di bawahnya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tiga elemen data rekor: eksponen p, jumlah digit ≈ p·log_{10}(2), serta tanggal dan lembaga penemu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: taksiran digit 136.279.841 × 0,30102999566 ≈ 41.024.320 digit, tepat cocok dengan laporan GIMPS. Latihan: taksir jumlah digit desimal bagi M_{82589933} (rekor 2018).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail implementasi CUDA/OpenCL dari perangkat lunak GpuOwl.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori klasik Mersenne ke komputasi terdistribusi modern. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada lagi celah eksponen yang belum dicek di bawah M_{136279841}.</p>
  </details>
  <details>
  <summary><h3>E. Heuristik Lenstra–Pomerance–Wagstaff tentang ketakterhinggaan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dasar dugaan bahwa terdapat tak hingga prima Mersenne.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan prediksi jumlah prima Mersenne ber-eksponen p ≤ x ~ (e^γ / ln 2) ln x.</p>
  <h4>Poin bahasan</h4>
  <p>Pertumbuhan logaritmik ganda terhadap ukuran M_p (logaritmik terhadap p); makna heuristik e^γ / ln 2 ≈ 2,57; konsistensi terhadap 52 prima Mersenne yang diketahui.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan cacah eksponen prima p ≤ x dengan M_p prima: ≈ (e^γ / ln 2) ln x (γ ≈ 0,57721 konstanta Euler–Mascheroni).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan nilai x ke rumus heuristik; bandingkan taksiran terhadap cacah riil yang sudah ditemukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x = 136.279.841, ln x ≈ 18,73, sehingga (e^γ / ln 2)·18,73 ≈ 2,5695 × 18,73 ≈ 48,1 (dekat sekali dengan 52 prima yang diketahui!). Latihan: hitung prediksi kasar banyak prima Mersenne hingga x = 10^9.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ketidaknolnya batas kesalahan model heuristik tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dan menjadi persiapan untuk estimasi kemajuan di Bab 16. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus heuristik Wagstaff sebagai batas eksak tanpa kemungkinan simpangan acak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Prima Sophie Germain</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kaitan khusus antara pasangan prima (p, 2p + 1) dan keterbagian bilangan Mersenne M_p.</p>
  <details>
  <summary><h3>A. Definisi prima Sophie Germain dan prima aman</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pasangan prima (p, 2p + 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi prima Sophie Germain dan prima aman (safe prime) pada rentang p ≤ 50.</p>
  <h4>Poin bahasan</h4>
  <p>p prima dan q = 2p + 1 juga prima; pasangan awal (2, 5), (3, 7), (5, 11), (11, 23), (23, 47), (29, 59), (41, 83).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p disebut prima Sophie Germain jika p dan 2p + 1 keduanya prima; 2p + 1 disebut prima aman.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih p prima; hitung q = 2p + 1; uji kepriman q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 11 ⇒ q = 23 (prima, jadi pasangan sah); p = 13 ⇒ q = 27 = 3^3 (bukan prima, gagal). Latihan: uji p = 17, 19, 23, dan 29.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peran historis Sophie Germain pada kasus pertama Teorema Terakhir Fermat.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung menuju teorema keterbagian M_p di Subbab 5.B. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar istilah prima Sophie Germain (p) dengan prima aman (2p + 1).</p>
  </details>
  <details>
  <summary><h3>B. Teorema keterbagian: q = 2p + 1 membagi M_p bila p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa banyak prima Sophie Germain langsung menggugurkan kepriman M_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila p prima, p ≡ 3 (mod 4), dan q = 2p + 1 prima, maka q | M_p.</p>
  <h4>Poin bahasan</h4>
  <p>Jika p = 4k + 3 maka q = 8k + 7 ≡ 7 (mod 8); oleh hukum komplemen kedua (2/q) = 1 ⇒ 2^{(q-1)/2} = 2^p ≡ 1 (mod q) ⇒ q | (2^p - 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat cukup komposititas M_p: p > 3, p ≡ 3 (mod 4), dan 2p + 1 prima ⇒ (2p + 1) | M_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa p > 3; cek p mod 4 (= 3); uji apakah 2p + 1 prima; bila ya, langsung simpulkan M_p komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 11 ≡ 3 (mod 4), 23 prima ⇒ 23 | M_{11}; p = 23 ≡ 3 (mod 4), 47 prima ⇒ 47 | M_{23} (8.388.607 = 47 × 178.481). Latihan: periksa apakah p = 3 termasuk pengecualian (sebab 2·3 + 1 = 7 = M_3 sendiri!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria untuk prima berbentuk 2kp + 1 dengan k > 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 4.C (q ≡ ±1 mod 8) dengan keluarga prima Sophie Germain. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan p = 3, sehingga mengira 7 | M_3 berarti M_3 komposit.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa p ≡ 1 (mod 4) tidak dibagi oleh 2p + 1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam perbedaan p ≡ 1 versus p ≡ 3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa untuk p ≡ 1 (mod 4), q = 2p + 1 justru membagi 2^p + 1, bukan M_p.</p>
  <h4>Poin bahasan</h4>
  <p>p = 4k + 1 ⇒ q = 8k + 3 ≡ 3 (mod 8) ⇒ (2/q) = -1 ⇒ 2^p ≡ -1 (mod q) ⇒ q | (2^p + 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p ≡ 1 (mod 4) dan q = 2p + 1 prima: q | (2^p + 1) dan q ∤ (2^p - 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek p mod 4 (= 1); simpulkan q ≡ 3 (mod 8); gunakan kriteria Euler 2^p ≡ (2/q) = -1 (mod q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 5 ≡ 1 (mod 4), q = 11; 11 | (2^5 + 1) = 33, tetapi 11 ∤ 31 = M_5 (justru M_5 prima!). Latihan: cek p = 29 dan q = 59 terhadap 2^{29} + 1 mod 59.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas sifat faktor bilangan Fermat atau Wagstaff.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 5.B agar syarat p ≡ 3 (mod 4) tak dihafal buta. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'semua prima Sophie Germain menghasilkan M_p komposit' (salah pada p = 5).</p>
  </details>
  <details>
  <summary><h3>D. Konjektur ketakterhinggaan prima Sophie Germain</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan status terbuka prima Sophie Germain beserta hubungan heuristiknya dengan prima kembar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ketakterhinggaan prima Sophie Germain juga masih menjadi terkaan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan dengan konjektur Hardy–Littlewood; dugaan cacah ~ 2C_2 x / (ln x)^2 (jauh lebih jarang dari prima biasa tetapi diduga lebih sering dari prima Mersenne).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status resmi: masih TERBUKA apakah terdapat tak hingga prima Sophie Germain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan laju heuristik prima biasa (x/ln x), Sophie Germain (x/(ln x)^2), dan Mersenne (ln ln M_p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hingga p = 100 terdapat 10 prima Sophie Germain (2, 3, 5, 11, 23, 29, 41, 53, 83, 89) dan 10 eksponen prima Mersenne (2, 3, 5, 7, 13, 17, 19, 31, 61, 89); namun hingga p = 1000 sudah ada 37 prima Sophie Germain sementara eksponen Mersenne hanya bertambah beberapa buah. Latihan: periksa kepriman 2·53 + 1 dan 2·83 + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan konstanta prima kembar C_2 ≈ 0,66016.</p>
  <h4>Keterkaitan</h4>
  <p>Menempatkan prima Sophie Germain di antara prima biasa dan prima Mersenne. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap karena lebih rapat dari Mersenne maka ketakterhinggaannya sudah terbukti.</p>
  </details>
  <details>
  <summary><h3>E. Implikasi bagi penyaringan awal eksponen Mersenne</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana uji Sophie Germain bekerja sebagai saringan super-cepat sebelum Lucas–Lehmer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang alur saringan eksponen M_p memakai uji 2p + 1.</p>
  <h4>Poin bahasan</h4>
  <p>Alur: cek p prima → cek p ≡ 3 (mod 4) dan uji kepriman 2p + 1 → bila lolos, langsung buang M_p tanpa menjalankan uji Lucas–Lehmer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan: satu uji kepriman cepat pada 2p + 1 (ukuran ~ p) menggugurkan M_p (ukuran ~ 2^p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan saringan 2p + 1 terlebih dahulu sebelum menyalakan uji kuadrat berulang Bab 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 251 ≡ 3 (mod 4), 2(251) + 1 = 503 prima ⇒ M_{251} langsung dipastikan komposit dalam sekejap! Latihan: periksa p = 179 (2·179 + 1 = 359 prima) untuk melihat gugurnya M_{179}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritme trial factoring P-1 Pollard atau ECM.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung ke uji Lucas–Lehmer pada Bab 6. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjalankan Lucas–Lehmer pada M_{251} tanpa mengecek 2p + 1 = 503.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Uji prima Mersenne secara ringkas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara kerja uji deterministik Lucas–Lehmer tanpa menyelami bukti aljabar medan kuadrat penuh.</p>
  <details>
  <summary><h3>A. Pernyataan dan aturan iterasi Uji Lucas–Lehmer</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan algoritma uji prima paling efisien untuk bilangan berbentuk M_p = 2^p - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan barisan Lucas–Lehmer s_0 = 4, s_k = (s_{k-1}^2 - 2) mod M_p untuk p ganjil kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Barisan s_0 = 4; pengulangan p - 2 langkah; kriteria M_p prima ⇔ s_{p-2} ≡ 0 (mod M_p).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p prima ganjil: M_p prima ⇔ s_{p-2} ≡ 0 (mod M_p) dengan s_0 = 4 dan s_k ≡ s_{k-1}^2 - 2 (mod M_p).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung M_p = 2^p - 1; mulai s = 4; ulangi s ← (s^2 - 2) mod M_p tepat p - 2 kali; periksa apakah hasil akhir bernilai 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 3 (M_3 = 7): s_0 = 4, s_1 = (16 - 2) mod 7 = 0 ⇒ prima! p = 5 (M_5 = 31): s_0 = 4, s_1 = 14, s_2 = 8, s_3 = 0 ⇒ prima! Latihan: jalankan 5 langkah untuk p = 7 (M_7 = 127).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kecukupan dan keperluan uji menggunakan Z[√3] (lihat Rumpun 01–04 atau Burton).</p>
  <h4>Keterkaitan</h4>
  <p>Memenuhi kebutuhan praktis penemuan GIMPS di Subbab 4.D. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan p = 2 (untuk p = 2, M_2 = 3 prima meski p - 2 = 0 memberi s_0 = 4 ≠ 0 mod 3).</p>
  </details>
  <details>
  <summary><h3>B. Simulasi penolakan pada M_{11} = 2047</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan perilaku barisan ketika M_p komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa s_9 ≡ 1736 ≢ 0 (mod 2047) memastikan M_{11} komposit tanpa perlu menemukan 23 atau 89.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat uji Lucas–Lehmer: deterministik (bukan probabilistik) namun tidak langsung menghasilkan faktor pembagi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk p = 11, M_{11} = 2047, s_9 = 1736 ≠ 0 mod 2047.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat hasil tiap iterasi modulo 2047; bandingkan nilai s_{p-2} dengan 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sisa akhir 1736 membuktikan mutlak bahwa 2047 komposit, meski ia tidak memberi tahu angka 23 atau 89. Latihan: jalankan 4 iterasi awal p = 11 untuk memverifikasi s_0 = 4, s_1 = 14, s_2 = 194, s_3 = 788.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode ekstraksi faktor dari kegagalan uji.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap contoh prima pada Subbab 6.A. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan uji Lucas–Lehmer sekaligus mencetak faktor pembagi ketika hasilnya tak nol.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa uji Lucas–Lehmer jauh lebih cepat dari pembagian percobaan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kompleksitas O(p^3) (atau lebih cepat lewat FFT) terhadap O(2^{p/2}).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif mengapa p = 136.279.841 dapat diuji di GPU padahal pembagian percobaan mustahil.</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian percobaan butuh √M_p ≈ 2^{p/2} langkah (eksponensial); Lucas–Lehmer hanya butuh p - 2 pengkuadratan modulo M_p (polinomial).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio langkah: p - 2 ≈ 1,36 × 10^8 pengkuadratan berbanding 2^{68.139.920} pembagian percobaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan p - 2 (linear terhadap p) terhadap 2^{p/2} (eksponensial terhadap p).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan pada p = 61, 2^{30} > 10^9 langkah untuk pembagian percobaan, sementara Lucas–Lehmer hanya butuh 59 langkah pengkuadratan! Latihan: bandingkan banyak langkah kedua metode pada p = 19 dan p = 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail Fast Fourier Transform (FFT) untuk perkalian bilangan bulat raksasa.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan revolusi komputasi prima sejak tahun 1952 (EDSAC/SWAC). Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan uji hanya berasal dari bertambah cepatnya perangkat keras tanpa perubahan kompleksitas.</p>
  </details>
  <details>
  <summary><h3>D. Peran uji PRP (probable prime) dan konfirmasi ganda GIMPS</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan praktik verifikasi modern yang dipakai pada penemuan M_{136279841}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan uji Fermat PRP cepat dari uji deterministik Lucas–Lehmer sebagai pengesah akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan uji PRP berbasis GPU + bukti residu Gerbicz; konfirmasi ulang menggunakan program berbeda (Prime95, PRPLL/GpuOwl, Mlucas, CUDALucas).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{136279841}: PRP dilaporkan 11 Okt 2024 (NVIDIA A100), dikonfirmasi Lucas–Lehmer 12 Okt 2024 (NVIDIA H100).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti protokol tiga lapis: saringan faktor kecil → uji PRP + cek galat perangkat keras → konfirmasi Lucas–Lehmer independen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: GIMPS menetapkan tanggal penemuan resmi berdasarkan konfirmasi Lucas–Lehmer (12 Oktober 2024), bukan hanya PRP. Latihan: sebutkan mengapa verifikasi di perangkat keras berbeda tetap wajib dilakukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara mendalam pembuktian kesalahan Gerbicz.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Subbab 6.A ke praktik verifikasi ilmiah Subbab 4.D. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengumumkan penemuan prima Mersenne baru hanya dari satu keluaran PRP tanpa verifikasi independen.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan batas penggunaan Uji Lucas–Lehmer</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca tidak menerapkan uji Lucas–Lehmer di luar bentuk 2^p - 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan bilangan Mersenne (Lucas–Lehmer) dari bilangan Fermat (uji Pépin).</p>
  <h4>Poin bahasan</h4>
  <p>Uji Lucas–Lehmer khusus untuk M_p = 2^p - 1 dengan p prima ganjil; untuk F_n = 2^{2^n} + 1 digunakan uji Pépin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat sah: n = 2^p - 1 dan p ≥ 3 prima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk bilangan sebelum memilih uji: 2^p - 1 (Lucas–Lehmer), 2^{2^n} + 1 (Pépin), bentuk umum (Miller–Rabin/AKS/ECPP).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menerapkan s_0 = 4 pada M_4 = 15 atau F_2 = 17 melanggar hipotesis p prima ganjil atau bentuk 2^p - 1. Latihan: tentukan uji yang tepat bagi 2^{17} - 1, 2^{16} + 1, dan 2^{15} - 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan uji Pépin atau ECPP.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian Mersenne (Bab 4–6) menuju Hipotesis Riemann (Bab 7–9). Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menguji kepriman bilangan ganjil sembarang memakai barisan s_k = s_{k-1}^2 - 2 mod n.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pernyataan hipotesis Riemann</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan fungsi zeta Riemann ζ(s), perluasan analitiknya, dan pernyataan resmi Hipotesis Riemann secara jernih.</p>
  <details>
  <summary><h3>A. Deret Dirichlet ζ(s) dan domain konvergensi Re(s) > 1</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan fungsi zeta Riemann pada domain paling dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan deret ζ(s) = ∑_{n=1}^∞ n^{-s} dan menjelaskan mengapa deret ini konvergen tepat untuk Re(s) > 1.</p>
  <h4>Poin bahasan</h4>
  <p>Konvergensi mutlak |n^{-s}| = n^{-σ} (σ = Re(s)); nilai divergen di s = 1 (deret harmonik); nilai khusus ζ(2) = π^2/6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ζ(s) = ∑_{n=1}^∞ 1/n^s untuk s = σ + it ∈ C dengan σ > 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji integral pada ∑ n^{-σ} untuk memastikan konvergensi saat σ > 1 dan divergensi saat σ ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ζ(2) = 1 + 1/4 + 1/9 + ... = π^2/6 ≈ 1,644934; pada s = 1 deret harmonik divergen. Latihan: jelaskan mengapa |n^{-(σ+it)}| tidak bergantung pada bagian imajiner t.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan rumus ζ(2) = π^2/6 via deret Fourier.</p>
  <h4>Keterkaitan</h4>
  <p>Fondasi menuju hasil kali Euler di Subbab 7.B. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasukkan s = 1/2 + 14,134i langsung ke dalam deret ∑ n^{-s} (deret tersebut divergen di sana!).</p>
  </details>
  <details>
  <summary><h3>B. Hasil kali Euler: jembatan antara ζ(s) dan bilangan prima</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan ikatan ajaib antara fungsi analitik ζ(s) dan seluruh bilangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rumus ∏_p (1 - p^{-s})^{-1} = ∑_{n=1}^∞ n^{-s} untuk Re(s) > 1 sebagai bentuk analitik Teorema Dasar Aritmetika.</p>
  <h4>Poin bahasan</h4>
  <p>Deret geometri (1 - p^{-s})^{-1} = 1 + p^{-s} + p^{-2s} + ...; pengalian silang atas semua prima menghasilkan setiap n^{-s} tepat sekali.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk Re(s) > 1: ζ(s) = ∏_{p prima} (1 - p^{-s})^{-1} ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan tiap faktor Euler sebagai deret geometri; terapkan keunikan faktorisasi prima untuk memulihkan ∑ n^{-s}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena hasil kali tak hingga konvergen mutlak untuk Re(s) > 1 tanpa faktor bernilai 0, maka ζ(s) ≠ 0 di seluruh setengah bidang Re(s) > 1. Latihan: tuliskan koefisien 12^{-s} yang muncul dari pengalian faktor p = 2 dan p = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan bukti ketat konvergensi hasil kali tak hingga kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori prima elementer ke fungsi zeta. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rumus hasil kali Euler masih dapat dipakai langsung untuk mengevaluasi nol di pita kritis 0 &lt; Re(s) &lt; 1.</p>
  </details>
  <details>
  <summary><h3>C. Perluasan analitik, nol trivial, dan persamaan fungsional</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana ζ(s) didefinisikan di luar Re(s) > 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kutub sederhana di s = 1, nol trivial di bilangan genap negatif, dan pita kritis 0 ≤ Re(s) ≤ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Perluasan meromorfik tunggal ke seluruh C \ {1}; simetri persamaan fungsional terhadap garis Re(s) = 1/2; nol trivial s = -2, -4, -6, ....</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan fungsional: ζ(s) = 2^s π^{s-1} sin(πs/2) Γ(1 - s) ζ(1 - s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati faktor sin(πs/2): ia bernilai nol tepat di bilangan bulat genap s = -2, -4, -6, ... (nol trivial).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada s = -2, sin(-π) = 0 memberi ζ(-2) = 0. Dari simetri s ↔ 1 - s dan ζ(s) ≠ 0 di Re(s) > 1, semua nol tak trivial terjepit di 0 ≤ Re(s) ≤ 1. Latihan: hitung pasangan simetris dari titik s = 0,25 + 14i terhadap garis Re(s) = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan persamaan fungsional memakai rumus penjumlahan Poisson.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa Hipotesis Riemann berbicara khusus tentang pita kritis. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nol s = -2, -4, -6 melanggar Hipotesis Riemann.</p>
  </details>
  <details>
  <summary><h3>D. Bunyi resmi Hipotesis Riemann dan nol pertama</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan secara presisi masalah Milenium dari Clay Mathematics Institute (2000).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan Hipotesis Riemann dan menyebutkan letak nol tak trivial pertama di garis kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Semua nol tak trivial memenuhi Re(s) = 1/2; nol pertama s_1 ≈ 1/2 + 14,134725i (dan konjugatnya 1/2 - 14,134725i); batas verifikasi 10^{13} nol pertama (CMI).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hipotesis Riemann (Riemann, 1859): jika ζ(s) = 0 dan s bukan bilangan bulat genap negatif, maka Re(s) = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua klaim verifikasi: (1) seluruh nol tak trivial berpasangan simetris terhadap sumbu riil dan garis kritis; (2) secara komputasi 10 triliun nol pertama semuanya berada di Re(s) = 1/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiga bagian imajiner nol pertama yang positif berturut-turut kira-kira t_1 ≈ 14,1347, t_2 ≈ 21,0220, dan t_3 ≈ 25,0109. Latihan: periksa apakah s = 1/2 - 21,0220i juga merupakan nol ζ(s).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan algoritme Riemann–Siegel untuk menghitung nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti konseptual bagi Bab 8 dan Bab 9. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyatakan bahwa 'semua nol ζ(s) memiliki Re(s) = 1/2' tanpa mengecualikan nol trivial -2, -4, -6, ....</p>
  </details>
  <details>
  <summary><h3>E. Status sebagai Masalah Hadiah Milenium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kedudukan resmi Hipotesis Riemann di lembaga matematika internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum latar belakang penetapan oleh Clay Mathematics Institute (2000) dan alasan keutamaannya.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar 7 Masalah Milenium (hadiah 1 juta dolar AS); uraian resmi Enrico Bombieri (2000); status masih terbuka per Desember 2026.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hingga Desember 2026, hanya konjektur Poincaré yang telah diselesaikan dari 7 Masalah Milenium; Hipotesis Riemann masih terbuka.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menilai berita klaim bukti baru, periksa tiga hal: publikasi di jurnal telaah sejawat, verifikasi komunitas independen, dan status resmi CMI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim bukti instan yang muncul di blog atau media sosial tanpa lolos telaah sejawat tidak mengubah status terbuka HR. Latihan: rangkum perbedaan syarat pengakuan bukti antara rekor GIMPS (komputasi terverifikasi) dan Masalah Milenium (bukti teoretis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas enam Masalah Milenium lainnya secara detail.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju hubungan HR dan sebaran prima di Bab 8. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Memercayai klaim viral 'Hipotesis Riemann telah dibuktikan' tanpa cek situs resmi Clay Mathematics Institute.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Hubungan hipotesis Riemann dan sebaran prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa letak nol di bidang kompleks mengendalikan fluktuasi cacah bilangan prima π(x).</p>
  <details>
  <summary><h3>A. Teorema Bilangan Prima sebagai tren rata-rata π(x)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan π(x) dan pendekatan utama x/ln x serta Li(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan π(x) terhadap Li(x) = ∫_2^x dt/ln t sebagai aproksimasi tren utama.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi π(x) = banyak prima ≤ x; Li(x) sebagai pendekatan yang lebih akurat dari x/ln x; bukti PNT oleh Hadamard &amp; de la Vallée Poussin (1896) lewat ketiadaan nol di garis Re(s) = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PNT: lim_{x → ∞} π(x) / (x / ln x) = 1, dan ekuivalen π(x) ~ Li(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung aproksimasi Li(x) versus x/ln x; catat bahwa suku galat |π(x) - Li(x)| inilah yang dikendalikan Hipotesis Riemann.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk x = 10^6, π(10^6) = 78.498, x/ln x ≈ 72.382 (galat ~ 6.116), sedangkan Li(10^6) ≈ 78.628 (galat hanya ~ 130!). Latihan: bandingkan posisi π(100) = 25 terhadap 100/ln 100 ≈ 21,7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Bilangan Prima secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung bagi suku galat eksak di Subbab 8.B–8.C. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Hipotesis Riemann diperlukan untuk membuktikan Teorema Bilangan Prima (PNT sudah terbukti sejak 1896 tanpa HR).</p>
  </details>
  <details>
  <summary><h3>B. Gelombang dari setiap nol ρ = β + iγ</h3></summary>
  <p><strong>Catatan:</strong> Memberikan intuisi bagaimana satu nol ρ menyumbang suku osilasi x^ρ/ρ pada rumus eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hubungan antara bagian riil β = Re(ρ) dengan amplitudo galat x^β dan bagian imajiner γ = Im(ρ) dengan frekuensi gelombang.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus eksplisit Riemann (sketsa intuitif); sifat |x^{β + iγ}| = x^β; mengapa semakin kecil β = Re(ρ), semakin rapat fluktuasi prima ke Li(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku osilasi nol ρ = β + iγ memiliki amplitudo ~ x^β / |ρ| dan osilasi cos(γ ln x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan magnitudo (x^β) dari fase (e^{iγ ln x}); amati bahwa bila semua β = 1/2, seluruh gelombang tumbuh seragam seperti √x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seandainya ada satu nol dengan β = 0,8, maka galat π(x) - Li(x) akan melonjak hingga orde x^{0,8} yang jauh lebih besar daripada √x = x^{0,5}. Latihan: bandingkan nilai x^{0,5} dan x^{0,8} saat x = 10^{10}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus eksplisit von Mangoldt secara formal memakai integral Perron.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 7.D dan ekuivalensi batas galat Bab 8.C. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi tinggi γ membuat suku galat bertambah besar (justru |ρ| di penyebut memperkecil kontribusinya).</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi Hipotesis Riemann dengan batas galat |π(x) - Li(x)|</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hasil terkenal Helge von Koch (1901).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan HR secara ekuivalen dengan batas |π(x) - Li(x)| = O(√x ln x).</p>
  <h4>Poin bahasan</h4>
  <p>Teorema von Koch (1901): HR ⇔ |π(x) - Li(x)| = O(√x ln x); versi eksplisit Schoenfeld (1976): |π(x) - Li(x)| &lt; (1/(8π)) √x ln x untuk x ≥ 2657.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi resmi: HR benar ⇔ π(x) = Li(x) + O(√x ln x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor √x ln x untuk menaksir seberapa dekat π(x) terhadap Li(x) pada skala besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada x = 10^{12}, √x = 10^6 dan ln x ≈ 27,63, sehingga batas Schoenfeld memberi galat &lt; (1/(8π)) × 2,76 × 10^7 ≈ 1,1 × 10^6 (kurang dari 0,003% terhadap π(10^{12}) ≈ 3,76 × 10^{10}). Latihan: hitung nilai √x ln x untuk x = 10^8.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan arah balik teorema von Koch.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti konkret dari pepatah CMI bahwa PNT memberi rata-rata sedangkan HR memberi simpangan. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira HR menyatakan π(x) &lt; Li(x) selalu berlaku (faktanya Littlewood 1914 membuktikan tanda π(x) - Li(x) berganti tak hingga kali!).</p>
  </details>
  <details>
  <summary><h3>D. Bukti parsial tentang garis kritis dan daerah bebas nol</h3></summary>
  <p><strong>Catatan:</strong> Mencatat progres teoretis nyata yang sudah berhasil dicapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan hasil Hardy (1914) dan proporsi positif nol di garis kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Hardy (1914): tak hingga banyaknya nol ζ(s) terletak tepat pada Re(s) = 1/2; Selberg (1942): proporsi positif; Conrey (1989): lebih dari 40% (2/5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fakta terbukti: |{ρ : ζ(ρ) = 0, Re(ρ) = 1/2}| = ∞ dan proporsi > 40% (Conrey, 1989).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan hasil 'tak hingga banyak' dan 'proporsi > c' dari '100% semua nol tanpa kecuali'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meskipun Hardy membuktikan ada tak hingga nol di garis kritis pada 1914, secara logika itu belum menyingkirkan kemungkinan adanya nol di luar garis kritis. Latihan: sebutkan perbedaan makna 'proporsi 100% nol' versus 'seluruh nol tanpa kecuali'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas catatan perbaikan minor persen proporsi dari pracetak terbaru di luar acuan standar.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan posisi progres teoretis dibandingkan verifikasi numerik Bab 7.D. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hasil Conrey > 40% berarti peluang HR benar sebesar 40%.</p>
  </details>
  <details>
  <summary><h3>E. Analogi acak dan gerak 'langkah acak' pada fungsi Möbius</h3></summary>
  <p><strong>Catatan:</strong> Memberikan gambaran probabilistik alternatif terhadap HR via fungsi Mertens M(x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan ekuivalensi HR dengan batas pertumbuhan M(x) = ∑_{n≤x} μ(n) = O(x^{1/2 + ε}).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi M(x) = ∑_{n≤x} μ(n); analogi koin adil (√N simpangan); ekuivalensi HR ⇔ ∀ ε > 0, M(x) = O(x^{1/2 + ε}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika μ(n) bebas kuadrat berperilaku seperti ±1 acak dengan peluang 1/2, simpangan bakunya adalah O(√x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung M(x) untuk x kecil (misal x ≤ 10) untuk merasakan pembatalan tanda +1 dan -1 dari μ(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: μ(1)=1, μ(2)=-1, μ(3)=-1, μ(4)=0, μ(5)=-1, μ(6)=1 ⇒ M(6) = -1. Latihan: hitung M(10) secara langsung dari nilai μ(1) hingga μ(10).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bantahan konjektur Mertens |M(x)| ≤ √x oleh Odlyzko &amp; te Riele (1985).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan fungsi Möbius (Rumpun 03) ke Hipotesis Riemann. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bantahan konjektur kuat Mertens |M(x)| ≤ √x (1985) ikut meruntuhkan Hipotesis Riemann.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Akibat bila hipotesis benar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan dampak langsung Hipotesis Riemann (dan perumumannya GRH) pada teori bilangan serta algoritma.</p>
  <details>
  <summary><h3>A. Batas selisih antar bilangan prima berurutan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak HR terhadap celah p_{n+1} - p_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan batas celah prima bersyarat HR (Cramér 1920) dan membandingkannya dengan dugaan kuat Cramér.</p>
  <h4>Poin bahasan</h4>
  <p>Di bawah HR: p_{n+1} - p_n = O(√p_n ln p_n); dugaan lebih kuat Cramér: O((ln p_n)^2); hasil tanpa syarat Baker–Harman–Pintz (2001): O(p_n^{0,525}).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan eksponen celah: tanpa syarat 0,525; dengan HR 0,5 + log; konjektur Cramér (ln p)^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi √p ln p terhadap p^{0,525} pada skala p besar untuk melihat ketajaman batas HR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 10^{12}, √p ln p ≈ 2,76 × 10^7, sedangkan (ln p)^2 ≈ 763 — jurang besar yang menunjukkan bahwa bahkan HR pun belum mencapai dugaan Cramér. Latihan: hitung √p ln p pada p = 10^6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema Cramér atau Baker–Harman–Pintz.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8.C ke skala lokal antar prima. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan HR langsung membuktikan konjektur prima kembar atau dugaan Cramér (tidak benar!).</p>
  </details>
  <details>
  <summary><h3>B. Konsekuensi bersyarat pada teori bilangan komputasional (GRH)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran Hipotesis Riemann Diperumum (GRH) pada algoritma uji prima dan akar primitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan HR (untuk ζ) dari GRH (untuk fungsi L Dirichlet) beserta aplikasi algoritmiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Uji prima deterministik Miller (1976): polinomial di bawah GRH; batas atas akar primitif terkecil g(p) = O((ln p)^2) di bawah GRH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GRH: seluruh nol tak trivial semua fungsi L Dirichlet L(s, χ) memenuhi Re(s) = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tulis label 'bersyarat GRH' saat mengutip batas polinomial uji Miller atau batas akar primitif terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: uji Miller–Rabin yang dipakai luas secara probabilistik berubah menjadi uji deterministik O((ln n)^4) jika GRH benar. Latihan: bedakan antara uji AKS (deterministik tanpa syarat) dan uji Miller (deterministik bersyarat GRH).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi karakter Dirichlet atau fungsi L secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7–8 ke cabang Ilmu Komputer dan Rumpun 03. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip batas 'uji Miller deterministik polinomial' tanpa mencantumkan prasyarat GRH.</p>
  </details>
  <details>
  <summary><h3>C. Dampak pada prima dalam deret aritmetika (GRH)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas Teorema Bilangan Prima ke kelas residu a (mod q).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana GRH mengendalikan sebaran π(x; q, a) ≈ Li(x)/φ(q).</p>
  <h4>Poin bahasan</h4>
  <p>Sebaran merata prima pada kelas a mod q dengan gcd(a, q) = 1; batas galat O(√x ln(qx)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah GRH: π(x; q, a) = Li(x)/φ(q) + O(√x ln(qx)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung φ(q); bagi Li(x) dengan φ(q) sebagai taksiran utama tiap kelas residu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk q = 4, φ(4) = 2, sehingga prima ganjil terbagi rata antara 1 mod 4 dan 3 mod 4 dengan simpangan terkendali oleh √x ln(4x). Latihan: hitung taksiran tren utama π(x; 10, a) untuk a ∈ {1, 3, 7, 9} di x = 10^6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena bias Chebyshev secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 8.C dan Subbab 9.B. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira GRH menjamin setiap kelas residu memiliki jumlah prima yang persis sama pada x hingga.</p>
  </details>
  <details>
  <summary><h3>D. Ketergantungan ratusan teorema pada label [RH] / [GRH]</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dampak sistemik HR dalam literatur matematika modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan mengapa teori tetap dibangun di atas asumsi HR meskipun belum terbukti.</p>
  <h4>Poin bahasan</h4>
  <p>Pola penulisan teorema bersyarat; manfaat arsitektur dua skenario (jika HR benar maka X, jika salah maka koreksi nol di luar garis kritis).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Label standar literatur: [RH] (bergantung Hipotesis Riemann) dan [GRH] (bergantung versi diperumum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah sebuah teorema mencantumkan asumsi [RH]/[GRH] sebelum menggunakannya sebagai dasar bukti tanpa syarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apabila seseorang membuktikan suatu klaim memakai teorema berlabel [RH], hasil akhirnya tetap bersyarat hingga HR terbukti. Latihan: sebutkan mengapa teorema unconditional seperti AKS (2002) memiliki nilai tersendiri dibanding hasil bersyarat GRH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendata seluruh teorema bersyarat dalam teori bilangan analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan status ilmiah pada Bab 10. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan teorema tanpa syarat dan teorema bersyarat [RH] tanpa mencatat label kondisionalnya.</p>
  </details>
  <details>
  <summary><h3>E. Apakah Hipotesis Riemann berdampak langsung pada kriptografi RSA?</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan salah kaprah populer mengenai efek bukti HR terhadap keamanan internet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa bukti kebenaran HR tidak serta-merta memecahkan faktorisasi RSA.</p>
  <h4>Poin bahasan</h4>
  <p>RSA bergantung pada sulitnya faktorisasi N = pq; tidak ada algoritma faktorisasi polinomial yang langsung terbuka hanya dari bukti HR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran HR memperkuat batas sebaran prima dan uji deterministik, bukan menyediakan algoritma pemecah RSA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan dua klaim berbeda: 'menganalisis distribusi prima' versus 'memfaktorkan bilangan bulat komposit besar'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski bukti HR mungkin memicu alat baru suatu hari, tidak ada jaminan maupun bukti saat ini bahwa HR meruntuhkan RSA-2048. Latihan: tulis dua kalimat pelurus bagi berita populer yang mengklaim 'bukti Riemann akan menghancurkan seluruh enkripsi bank'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma kuantum Shor secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan mencegah sensasionalisme pada Bab 12. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim bahwa pembuktian HR otomatis membongkar semua kata sandi dan kunci kriptografi modern.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran status terkaan hari ini</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum posisi ilmiah dan cara membaca klaim riset terbaru per Desember 2026.</p>
  <details>
  <summary><h3>A. Peta status resmi ketiga masalah per Desember 2026</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan status terpadu agar tidak terjadi pencampuran fakta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jenis masalah, rekor terbaru, dan status terbuka untuk sempurna ganjil, Mersenne, dan HR.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiganya masih TERBUKA; rekor masing-masing: N > 10^{1500} (Ochem &amp; Rao 2012), M_{136279841} (GIMPS 2024), 10^{13} nol pertama ζ(s) (CMI).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status validasi: 'Terbuka' = belum ada bukti maupun bantahan yang lolos telaah sejawat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan nama peneliti, tahun, lembaga, dan batas yang diuji di setiap ringkasan status.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membedakan '52 prima Mersenne diketahui' dari 'prima Mersenne terbukti hingga 52 buah'. Latihan: tulis satu tabel ringkas tiga baris untuk ketiga terkaan beserta sumber primernya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meramalkan tahun penyelesaian ketiga masalah tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Sintesis dari Bab 1–9 menuju tabel Bab 11. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut rekor komputasi terbaru tanpa menuliskan tanggal atau sumber.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan bukti 'tidak ada di bawah B' dan 'tidak ada sama sekali'</h3></summary>
  <p><strong>Catatan:</strong> Menguatkan disiplin logika kuantifier universal versus batas hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis implikasi logis setiap hasil pencarian komputasi pada ketiga masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Batas bawah B hanya memotong domain [1, B]; domain (B, ∞) tetap terbuka sepenuhnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ n ≤ B, ¬P(n) tidak mengimplikasikan ∀ n, ¬P(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah klaim menjadi dua bagian terpisah: bagian terverifikasi (≤ B) dan bagian terbuka (> B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 10^{13} nol pertama ζ(s) di Re(s) = 1/2 membuktikan ketiadaan contoh tandingan di rentang awal, bukan ketiadaannya selamanya. Latihan: rumuskan ulang pernyataan serupa bagi N > 10^{1500}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori komputabilitas undecidability Gödel.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang dan memperdalam Bab 3.E. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'sudah diuji sejauh ini, pasti benar' sebagai argumen deduktif.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa kemajuan parsial tetap bernilai besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat ilmiah dari riset menuju masalah terbuka meski belum tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan alat dan teorema baru yang lahir dari upaya memecahkan ketiga masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai faktor sempurna ganjil memajukan komputasi faktorisasi; GIMPS mendorong FFT/GPU PRP; HR melahirkan teori L-fungsi dan random matrix theory.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manfaat sampingan (spillover): alat, algoritma, dan teorema parsial yang sudah terbukti tanpa syarat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan dua kriteria keberhasilan riset: penyelesaian penuh vs teorema/algoritma baru yang terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan tanpa membuktikan HR, karya Hardy (1914) dan Conrey (1989) serta protokol verifikasi Gerbicz di GIMPS sudah menjadi warisan permanen matematika. Latihan: sebutkan satu manfaat praktis dari proyek GIMPS di luar penemuan prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kebijakan pendanaan riset matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan cara berpikir ilmiah di Bab 17. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap masalah yang belum terjawab selama 150 tahun sebagai usaha sia-sia.</p>
  </details>
  <details>
  <summary><h3>D. Menilai perbedaan antara bukti formal, peer-review, dan pracetak</h3></summary>
  <p><strong>Catatan:</strong> Melatih literasi verifikasi sumber akademik modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan status artikel pracetak (arXiv), jurnal telaah sejawat (Mathematics of Computation), dan pengumuman lembaga (CMI/GIMPS).</p>
  <h4>Poin bahasan</h4>
  <p>Hirarki kepercayaan: bukti formal terverifikasi / jurnal peer-review top > laporan komputasi independen (GIMPS) > pracetak belum ditelaah > media sosial.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ochem &amp; Rao (2012) terbit di Mathematics of Computation; HR tercatat resmi di CMI; M_{136279841} diverifikasi lintas program oleh GIMPS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan di mana klaim diterbitkan, siapa yang memverifikasi ulang secara independen, dan apakah ada koreksi/erratum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap tahun muncul beberapa pracetak mengklaim bukti HR, tetapi hingga Desember 2026 belum ada yang lolos telaah sejawat. Latihan: urutkan empat jenis sumber di atas dari paling otoritatif hingga paling lemah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak proof assistant Lean/Coq secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.E dan menjadi dasar evaluasi klaim di Bab 15. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengutip pracetak arXiv belum ditelaah dengan bobot setara artikel jurnal telaah sejawat.</p>
  </details>
  <details>
  <summary><h3>E. Sinergi antar terkaan dan masalah terbuka lainnya</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan ketiga terkaan di peta besar teori bilangan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan posisi sempurna ganjil, Mersenne, dan HR dengan sempurna genap, prima Sophie Germain, dan GRH.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai keterkaitan: sempurna genap ↔ prima Mersenne; prima Sophie Germain → saringan M_p; HR ⊂ GRH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sempurna genap tak hingga ⇔ prima Mersenne tak hingga (melalui Euclid–Euler).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar diagram arah implikasi: Tandai mana yang sudah ekuivalen terbukti dan mana yang masih satu arah atau konjektural.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika suatu hari prima Mersenne terbukti tak hingga, otomatis bilangan sempurna genap juga langsung terbukti tak hingga dalam satu baris. Latihan: periksa apakah ketakterhinggaan prima Sophie Germain otomatis membuktikan ketakterhinggaan prima Mersenne (tidak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konjektur abc atau konjektur Birch–Swinnerton-Dyer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 menuju tabel acuan Bab 11. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membuktikan HR akan sekaligus membuktikan ada/tidaknya bilangan sempurna ganjil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel terkaan dan akibatnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun tabel acuan terverifikasi bagi bilangan sempurna, prima Mersenne awal, dan perbandingan ketiga terkaan.</p>
  <details>
  <summary><h3>A. Tabel bilangan sempurna genap dan prima Mersenne awal</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan daftar akurat pasangan p, M_p = 2^p - 1, dan bilangan sempurna genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi baris p = 2, 3, 5, 7, 13, 17, 19 beserta jumlah digit M_p.</p>
  <h4>Poin bahasan</h4>
  <p>p = 2 (3, 6), p = 3 (7, 28), p = 5 (31, 496), p = 7 (127, 8128), p = 13 (8191, 33.550.336), p = 17 (131.071), p = 19 (524.287).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{13} = 8191 (prima), M_{17} = 131.071 (prima), M_{19} = 524.287 (prima); p = 11 terlewat karena M_{11} = 2047 = 23·89.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa 2^{p-1} · M_p untuk tiap p; jangan lupa melewati p = 11.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 13 menghasilkan bilangan sempurna genap ke-5: 2^{12} · 8191 = 4096 × 8191 = 33.550.336. Latihan: hitung bilangan sempurna genap ke-6 untuk p = 17.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat seluruh 52 bilangan sempurna genap secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat bagi Bab 2.F, 4, dan 14. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan p = 11 ke dalam daftar eksponen prima Mersenne.</p>
  </details>
  <details>
  <summary><h3>B. Tabel pasangan prima Sophie Germain dan uji M_p (p ≤ 50)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pasangan (p, 2p + 1) menurut kelas p mod 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencatat tujuh pasangan Sophie Germain pertama dan akibatnya terhadap keterbagian M_p.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan: (2, 5), (3, 7), (5, 11), (11, 23), (23, 47), (29, 59), (41, 83).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p ≡ 3 (mod 4) dan p > 3 ⇒ (2p + 1) | M_p (p = 11, 23); p ≡ 1 (mod 4) ⇒ (2p + 1) | (2^p + 1) (p = 5, 29, 41).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek p mod 4; tentukan apakah q = 2p + 1 membagi 2^p - 1 atau 2^p + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (11, 23) dan (23, 47) langsung membuktikan M_{11} dan M_{23} komposit, sedangkan (29, 59) hanya membagi 2^{29} + 1 (walau M_{29} juga komposit karena 233 | M_{29}). Latihan: cek 2^{29} - 1 mod 233.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mendata faktor lengkap semua M_p untuk p ≤ 100.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.B–5.C ke dalam tabel kerja. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 59 membagi M_{29} karena 29 prima Sophie Germain.</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan batas bawah bilangan sempurna ganjil</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tonggak peningkatan batas N secara kronologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan batas Brent–Cohen–te Riele (1991) dan Ochem–Rao (2012).</p>
  <h4>Poin bahasan</h4>
  <p>1991: N > 10^{300}; 2012: N > 10^{1500}, Ω(N) ≥ 101, komponen terbesar p^a > 10^{62}; Nielsen (2007): ω(N) ≥ 9 (≥ 12 bila 3 ∤ N).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga metrik berbeda: ukuran desimal N, total faktor Ω(N), prima berbeda ω(N), dan komponen p^a.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca setiap metrik pada kolomnya sendiri; jangan mencampur Ω dan ω.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: lonjakan dari 10^{300} ke 10^{1500} berarti penambahan faktor 10^{1200} hanya dalam dua dekade komputasi. Latihan: bandingkan ω(N) ≥ 9 terhadap Ω(N) ≥ 101 dan jelaskan mengapa keduanya konsisten.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan batas pracetak yang belum melalui telaah sejawat.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama bagi Bab 3 dan Bab 13. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan angka tahun 1991 (10^{300}) sebagai rekor terkini.</p>
  </details>
  <details>
  <summary><h3>D. Tabel nol tak trivial awal ζ(s) dan galat PNT</h3></summary>
  <p><strong>Catatan:</strong> Merangkum nilai perkiraan nol awal serta ketajaman Li(x) versus x/ln x.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan π(x), x/ln x, dan Li(x) pada x = 10^2, 10^4, 10^6.</p>
  <h4>Poin bahasan</h4>
  <p>t_1 ≈ 14,1347, t_2 ≈ 21,0220, t_3 ≈ 25,0109; π(10^2) = 25, π(10^4) = 1229, π(10^6) = 78.498.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada x = 10^6: Li(10^6) - π(10^6) ≈ 130, sementara π(10^6) - 10^6/ln(10^6) ≈ 6116.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih relatif |aproksimasi - π(x)| / π(x) pada tiap baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: galat relatif Li(x) pada x = 10^6 hanya ~0,17%, jauh lebih kecil dibanding x/ln x (~7,8%). Latihan: hitung galat relatif 100/ln 100 terhadap π(100) = 25.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat tabel ratusan nol ζ(s).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan kuantitatif bagi Bab 7.D dan Bab 8.A. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira x/ln x selalu lebih akurat daripada Li(x) untuk x besar.</p>
  </details>
  <details>
  <summary><h3>E. Tabel ringkas dampak jika masing-masing terkaan terbukti vs terbantah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks dua skenario (Benar vs Salah) untuk ketiga terkaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konsekuensi struktural dari terbuktinya atau terbantahnya tiap masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Sempurna ganjil: tak ada (klasifikasi tuntas) vs ada satu (kajian sifat baru); Mersenne: tak hingga (sempurna genap tak hingga) vs hingga; HR: batas √x ln x &amp; GRH vs adanya nol β > 1/2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pasang konsekuensi asimetris bergantung kuantifier masalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi dua kolom 'Jika terbukti benar' dan 'Jika ada contoh tandingan' untuk tiap terkaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menemukan satu nol β = 0,51 meruntuhkan HR tetapi tidak meruntuhkan Teorema Bilangan Prima (karena nol masih di luar garis Re(s) = 1). Latihan: tuliskan konsekuensi ganda bagi ketakterhinggaan prima Mersenne.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prediksi akibat sosial/ekonomi hipotetis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju diagnosis kesalahan pada Bab 12. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bantahan terhadap HR otomatis meruntuhkan Teorema Bilangan Prima.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum terkaan klasik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan kekeliruan logika, komputasi, dan penulisan status yang paling sering muncul.</p>
  <details>
  <summary><h3>A. Mengira syarat bentuk Euler sudah cukup bagi sempurna ganjil</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan perbedaan syarat perlu versus syarat cukup pada N = p^e m^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh tandingan bilangan berbentuk p^e m^2 (p ≡ e ≡ 1 mod 4) yang tidak sempurna.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh 5 · 3^2 = 45 (σ = 78 ≠ 90) dan 13 · 3^2 = 117 (σ = 182 ≠ 234).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sah: N sempurna ganjil ⇒ N = p^e m^2 (p ≡ e ≡ 1 mod 4). Salah: konversnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung σ(N) secara eksplisit setiap kali melihat kandidat berbentuk Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 45 = 5^1 · 3^2 memenuhi semua syarat paritas dan mod 4 Euler, namun σ(45) = 6 · 13 = 78 &lt; 90. Latihan: uji σ(117) dan bandingkan terhadap 2·117 = 234.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji kandidat besar.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.C. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena p ≡ e ≡ 1 (mod 4), maka p^e m^2 adalah bilangan sempurna ganjil'.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan p prima dengan M_p prima</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembalikan implikasi pada bilangan Mersenne.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengingatkan bahwa p = 11, 23, 29, 37, 41, ... seluruhnya prima namun M_p komposit.</p>
  <h4>Poin bahasan</h4>
  <p>Sah: M_p prima ⇒ p prima. Salah: p prima ⇒ M_p prima.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{11} = 2047 = 23 · 89; M_{23} = 8.388.607 = 47 · 178.481.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan saringan 2kp + 1 atau uji Lucas–Lehmer sebelum menyebut M_p prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari 15 bilangan prima pertama ≤ 50, hanya 8 (2, 3, 5, 7, 13, 17, 19, 31) yang menghasilkan M_p prima. Latihan: uji apakah M_{29} dibagi oleh 233.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bilangan Fermat secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.A–4.B. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung 2^p - 1 untuk p prima besar dan langsung mengklaimnya prima.</p>
  </details>
  <details>
  <summary><h3>C. Mengira deret ∑ n^{-s} berlaku di garis kritis Re(s) = 1/2</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemakaian rumus konvergensi terbatas di luar domainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa deret ∑ n^{-s} divergen di s = 1/2 + it dan perlunya perluasan analitik.</p>
  <h4>Poin bahasan</h4>
  <p>Domain konvergensi mutlak Re(s) > 1; |n^{-1/2 - it}| = n^{-1/2} ⇒ deret ∑ n^{-1/2} divergen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Dirichlet ∑ n^{-s} tidak mendefinisikan ζ(1/2 + 14,134i).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa Re(s) > 1 sebelum memakai ∑ n^{-s} atau hasil kali Euler.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena |n^{-s}| = n^{-1/2} tidak menuju 0 cukup cepat, ∑ n^{-1/2} divergen; evaluasi di pita kritis wajib memakai rumus alternatif seperti deret eta Dirichlet η(s) = (1 - 2^{1-s})ζ(s). Latihan: uji konvergensi deret ∑ (-1)^{n-1} n^{-s} pada s = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus perluasan analitik penuh via Mellin transform.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7.A–7.C. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ζ(-1) = 1 + 2 + 3 + ... = -1/12 seolah penjumlahan biasa yang konvergen.</p>
  </details>
  <details>
  <summary><h3>D. Mengabaikan pengecualian nol trivial dan kasus p = 2 pada Lucas–Lehmer</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian kondisi batas dalam setiap pernyataan teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi dua kalimat yang terlalu luas: 'semua nol ζ(s) di Re(s) = 1/2' dan 'M_p prima ⇔ s_{p-2} ≡ 0 mod M_p untuk semua p prima'.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecualian nol trivial -2, -4, -6, ... pada HR; pengecualian p = 2 pada uji Lucas–Lehmer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat lengkap HR: nol tak trivial; syarat lengkap LL: p prima ganjil (p ≥ 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selalu kata 'tak trivial' pada HR dan 'ganjil' pada Lucas–Lehmer.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 2, p - 2 = 0 sehingga s_0 = 4 ≡ 1 ≢ 0 (mod 3), namun M_2 = 3 jelas prima. Latihan: tuliskan ulang kedua pernyataan dengan kondisi batas yang presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengecualian sifat fungsi L lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan Bab 6.A dan Bab 7.D. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus ringkas tanpa syarat domainnya.</p>
  </details>
  <details>
  <summary><h3>E. Menggeneralisasi verifikasi komputasi menjadi klaim bukti final</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketegasan batas antara bukti empiris numerik dan bukti deduktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi kalimat klaim berlebihan dalam artikel sains populer tentang sempurna ganjil, Mersenne, dan HR.</p>
  <h4>Poin bahasan</h4>
  <p>Batas Ochem–Rao 10^{1500}, 52 prima Mersenne, dan 10^{13} nol pertama ζ(s) tidak satu pun berupa bukti penuh.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bukti komputasi hanya berlaku pada rentang hingga yang diuji.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti kata 'terbukti benar' dengan 'terverifikasi hingga batas X, status masih terbuka'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pernyataan 'HR sudah 99,99% terbukti karena 10 triliun nol cocok' tidak sah secara matematis. Latihan: sunting kalimat populer tersebut menjadi pernyataan akademik baku.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas statistik Bayesian informal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju latihan Bab 13–14. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyampaikan dugaan terkuat komunitas seolah sudah menjadi teorema.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan sempurna ganjil</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih perhitungan σ(n), indeks abundansi I(n), dan pengujian syarat bentuk Euler.</p>
  <details>
  <summary><h3>A. Latihan menghitung σ(n) dan indeks abundansi I(n)</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat kelancaran hitung fungsi σ pada bilangan ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung σ(n) dan I(n) = σ(n)/n untuk 45, 105, 315, dan 945.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus multiplikatif σ; perbandingan terhadap 2n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>45 = 3^2 · 5; 105 = 3 · 5 · 7; 315 = 3^2 · 5 · 7; 945 = 3^3 · 5 · 7.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan n; kalikan σ(p^a); bagi hasil dengan n untuk memperoleh I(n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: σ(315) = 13 · 6 · 8 = 624 &lt; 630 = 2·315 (defisien, sangat dekat ke sempurna dengan selisih 6!). Latihan: hitung σ(105) dan I(105).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai program komputer untuk nilai besar.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.A–2.B. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan faktor 1 atau p^a dalam σ(p^a).</p>
  </details>
  <details>
  <summary><h3>B. Latihan menyaring kandidat menggunakan bentuk Euler</h3></summary>
  <p><strong>Catatan:</strong> Melatih penolakan cepat kandidat yang melanggar syarat p ≡ e ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kelayakan bentuk Euler untuk 3^3 · 5^2, 7^1 · 3^2 · 5^2, 13^1 · 3^2 · 5^2, dan 5^5 · 3^2 · 7^2.</p>
  <h4>Poin bahasan</h4>
  <p>Uji paritas eksponen (tepat satu ganjil); uji p mod 4 dan e mod 4.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat Euler: tepat satu eksponen ganjil e, dengan p ≡ e ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jumlah eksponen ganjil; jika ≠ 1 tolak; jika = 1 cek p mod 4 dan e mod 4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 7^1 · 3^2 · 5^2 ditolak karena p = 7 ≡ 3 (mod 4); 3^3 · 5^2 ditolak karena p = 3 ≡ 3 (mod 4) dan e = 3 ≡ 3 (mod 4). Latihan: uji dua kandidat sisanya (13^1 · 3^2 · 5^2 dan 5^5 · 3^2 · 7^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung σ lengkap setelah lolos saringan.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.C. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek p ≡ 1 (mod 4) tanpa mengecek e ≡ 1 (mod 4).</p>
  </details>
  <details>
  <summary><h3>C. Latihan menurunkan faktor prima wajib dari σ(q^a) | 2N</h3></summary>
  <p><strong>Catatan:</strong> Melatih mekanisme rantai faktor seperti yang dipakai Ochem &amp; Rao.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan faktor prima ganjil wajib bila 3^2 ∥ N, 3^4 ∥ N, atau 5^2 ∥ N.</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi σ(q^a); penarikan seluruh pembagi prima ganjilnya ke dalam N.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>σ(5^2) = 1 + 5 + 25 = 31 (prima ⇒ 31 | N); σ(7^2) = 1 + 7 + 49 = 57 = 3 · 19 (⇒ 3 | N dan 19 | N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung σ(q^a); faktorkan secara penuh; catat setiap pembagi prima ganjil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika 7^2 ∥ N, maka 3 dan 19 keduanya wajib membagi N. Latihan: tentukan faktor prima wajib jika 11^2 ∥ N (σ(121) = 133 = 7 · 19).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan percabangan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.E dan Bab 3.B. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memfaktorkan σ(7^2) = 57 menjadi 3 · 19 sehingga mengira 57 prima.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membuktikan batas atas I(N) < 2 untuk ω kecil</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketimpangan batas atas q/(q - 1) pada himpunan prima terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan mustahil ada sempurna ganjil dengan prima terkecil 7 yang hanya memiliki 5 faktor prima berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas (7/6)(11/10)(13/12)(17/16)(19/18) dibandingkan terhadap 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lima prima terkecil ≥ 7 adalah 7, 11, 13, 17, 19.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan pecahan q/(q - 1) berturut-turut; bandingkan hasil akhir dengan 2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (7/6)(11/10)(13/12)(17/16)(19/18) = 323.323/207.360 ≈ 1,559 &lt; 2, sehingga lima prima berbeda tak cukup jika 3 dan 5 keduanya tidak membagi N. Latihan: cari berapa prima berbeda terkecil mulai dari 5 agar hasil kalinya > 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai teorema Nielsen (2007) penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.D dan Bab 3.C. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ketimpangan lemah ≤ alih-alih ketat <.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan bilangan sempurna ganjil versus bilangan dekat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa σ(n) = 2n - 1 (almost perfect, contoh 2^k) jauh lebih mudah muncul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung σ(2^k) = 2^{k+1} - 1 = 2(2^k) - 1 dan membandingkannya dengan kasus ganjil.</p>
  <h4>Poin bahasan</h4>
  <p>Hampir sempurna σ(n) = 2n - 1; kuasi sempurna σ(n) = 2n + 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap k ≥ 0: σ(2^k) = 2^{k+1} - 1 = 2n - 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih |σ(n) - 2n| untuk beberapa n ganjil kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2^4 = 16 memiliki σ(16) = 31 = 2(16) - 1 (selisih hanya 1!). Latihan: cari selisih σ(n) - 2n untuk n = 945 dan n = 315.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konjektur bahwa semua hampir sempurna berbentuk 2^k.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengasah intuisi terhadap kepekaan σ(n) = 2n. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut n dengan σ(n) = 2n - 1 sebagai bilangan sempurna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Mersenne</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penyaringan faktor M_p, penerapan Sophie Germain, dan simulasi langkah Lucas–Lehmer.</p>
  <details>
  <summary><h3>A. Latihan menyaring pembagi prima M_p memakai q = 2kp + 1</h3></summary>
  <p><strong>Catatan:</strong> Mempercepat pencarian faktor prima kecil bagi M_{11}, M_{23}, dan M_{29}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftar kandidat q = 2kp + 1 dengan q ≡ ±1 (mod 8) lalu membagi M_p.</p>
  <h4>Poin bahasan</h4>
  <p>Penyaringan ganda q ≡ 1 (mod p) dan q ≡ ±1 (mod 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{29} = 536.870.911 habis dibagi q = 233 = 2·29·4 + 1 (233 ≡ 1 mod 8).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung q = 2kp + 1 untuk k = 1, 2, 3, 4; buang yang bukan prima atau ≢ ±1 (mod 8); uji keterbagian 2^p ≡ 1 (mod q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk p = 29: k = 1 (59, prima, ≡ 3 mod 8 → buang), k = 2 (117, komposit), k = 3 (175, komposit), k = 4 (233, prima, ≡ 1 mod 8 → uji → membagi M_{29}!). Latihan: saring kandidat pembagi q &lt; 150 bagi M_{13} = 8191.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai pembagian panjang manual untuk M_{100+}.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 4.C secara operasional. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji q = 59 untuk M_{29} meski 59 ≡ 3 (mod 8).</p>
  </details>
  <details>
  <summary><h3>B. Latihan menggugurkan M_p memakai prima Sophie Germain</h3></summary>
  <p><strong>Catatan:</strong> Melatih deteksi instan komposititas M_p untuk p ≡ 3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pasangan Sophie Germain untuk membuktikan M_{11}, M_{23}, M_{83}, dan M_{131} komposit.</p>
  <h4>Poin bahasan</h4>
  <p>Uji p ≡ 3 (mod 4) dan uji kepriman 2p + 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>2·83 + 1 = 167 (prima); 2·131 + 1 = 263 (prima).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek p mod 4 = 3; pastikan p > 3; cek kepriman 2p + 1; simpulkan (2p + 1) | M_p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena 83 ≡ 3 (mod 4) dan 167 prima, M_{83} langsung terbukti komposit tanpa menghitung 2^{83} - 1. Latihan: uji p = 179 (2p + 1 = 359) dan bandingkan dengan p = 53 (≡ 1 mod 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan ulang teorema (2/q) = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 5.B dan 5.E. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan pembagi 2p + 1 pada p = 53 ≡ 1 (mod 4).</p>
  </details>
  <details>
  <summary><h3>C. Latihan menjalankan iterasi Lucas–Lehmer pada p = 7</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi langkah demi langkah barisan s_0 = 4 hingga s_5 = 0 (mod 127).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung lengkap s_0, s_1, s_2, s_3, s_4, s_5 modulo 127.</p>
  <h4>Poin bahasan</h4>
  <p>M_7 = 127; pengulangan p - 2 = 5 langkah pengkuadratan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan untuk p = 7: s_0 = 4, s_1 = 14, s_2 = 67, s_3 = 42, s_4 = 111, s_5 = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (s^2 - 2) mod 127 pada tiap baris dan pastikan tak ada salah hitung tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: s_4 = 111 ⇒ 111^2 - 2 = 12321 - 2 = 12319 = 97 × 127 ≡ 0 (mod 127), sehingga M_7 = 127 prima! Latihan: verifikasi kembali s_2 = 67 dan s_3 = 42 secara manual.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjalankan Lucas–Lehmer untuk p ≥ 13 tanpa alat bantu hitung.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 6.A secara eksak. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di s_4 (hanya 4 langkah) alih-alih s_5 = s_{p-2}.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menghitung bilangan sempurna genap dari prima Mersenne</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kembali M_p ke pasangan sempurna genap 2^{p-1} M_p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bilangan sempurna genap untuk p = 5, 7, 13 dan memeriksa sifat ujung digitnya.</p>
  <h4>Poin bahasan</h4>
  <p>Semua bilangan sempurna genap berakhir dengan digit 6 atau 8 (selalu 28 atau 6).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p = 5 → 496; p = 7 → 8128; p = 13 → 33.550.336.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan 2^{p-1} dengan 2^p - 1; periksa digit terakhirnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2^6 × 127 = 64 × 127 = 8128 (berakhir 28). Latihan: hitung 2^{16} × 131.071 (sempurna genap ke-6) dan periksa digit terakhirnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan pola digit terakhir 6 atau 28 secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.F dan Bab 11.A. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan 2^p dengan M_p alih-alih 2^{p-1} dengan M_p.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menaksir jumlah digit M_p dan prediksi Wagstaff</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemakaian logaritma basis 10 dan ln pada eksponen besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir digit desimal bagi M_{82589933} dan M_{136279841} serta menguji rumus Wagstaff.</p>
  <h4>Poin bahasan</h4>
  <p>Jumlah digit = ⌊p · log_{10}(2)⌋ + 1; log_{10}(2) ≈ 0,30102999566.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>M_{82589933} memiliki 24.862.048 digit; M_{136279841} memiliki 41.024.320 digit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan p dengan 0,30102999566 lalu ambil lantai dan tambah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 82.589.933 × 0,30102999566 ≈ 24.862.047,4 ⇒ 24.862.048 digit desimal. Latihan: taksir banyak digit desimal bagi M_{77232917} (rekor 2017: 23.249.425 digit).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung digit pertama/terakhir eksak dari M_p raksasa.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 4.D–4.E. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambah 1 setelah mengambil nilai lantai ⌊p · log_{10}(2)⌋.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita menilai klaim bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajak pembaca bertindak sebagai penilai kritis terhadap klaim berita dan argumen populer.</p>
  <details>
  <summary><h3>A. Menilai klaim 'bilangan sempurna ganjil baru ditemukan di komputer'</h3></summary>
  <p><strong>Catatan:</strong> Melatih verifikasi cepat menggunakan bentuk Euler dan batas 10^{1500}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa 3 langkah untuk mengecek klaim sensasional penemuan sempurna ganjil.</p>
  <h4>Poin bahasan</h4>
  <p>Cek bentuk Euler; cek ukuran > 10^{1500}; cek jumlah faktor Ω ≥ 101; cek verifikasi independen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap klaim di bawah 10^{1500} pasti memuat kesalahan hitung karena bertentangan dengan Ochem &amp; Rao (2012).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan faktorisasi prima kandidat; uji syarat Euler; uji batas 10^{1500}; periksa apakah σ(N) = 2N benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seorang penggemar menyodorkan 945 dan mengklaim 'hampir sempurna ganjil' — padahal σ(945) = 1920 > 1890 (berlebih, bukan sempurna). Latihan: susun tiga pertanyaan uji cepat bagi klaim penemuan N &lt; 10^{200}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas audit kode komputer untuk angka > 10^{1500}.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2–3 dan Bab 10.D. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menolak tanpa menunjuk syarat Euler atau batas mana yang dilanggar.</p>
  </details>
  <details>
  <summary><h3>B. Menilai klaim 'prima Mersenne baru ditemukan dari p komposit'</h3></summary>
  <p><strong>Catatan:</strong> Melatih penolakan instan terhadap klaim M_n prima dengan n komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kepada awam memakai contoh M_6 = 63 = 3 · 21 mengapa n komposit selalu gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi eksplisit 2^a - 1 | (2^{ab} - 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika n = ab (a, b > 1), maka 2^a - 1 adalah faktor sejati dari 2^n - 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan eksponen n; langsung cetak pembagi 2^a - 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim '2^{91} - 1 adalah prima Mersenne baru' langsung gugur karena 91 = 7 × 13 sehingga M_7 = 127 membagi 2^{91} - 1. Latihan: berikan satu pembagi sejati dari 2^{119} - 1 tanpa menghitung penuh nilainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung seluruh faktorisasi 2^{91} - 1.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4.A dalam skenario komunikasi. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menjalankan Lucas–Lehmer pada eksponen komposit seperti 91.</p>
  </details>
  <details>
  <summary><h3>C. Menilai berita populer 'Hipotesis Riemann terpecahkan!'</h3></summary>
  <p><strong>Catatan:</strong> Melatih literasi media ilmiah terhadap klaim tahunan mengenai HR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan 4 filter editorial untuk menyaring klaim bukti HR.</p>
  <h4>Poin bahasan</h4>
  <p>Filter: (1) jurnal peer-review; (2) tanggapan pakar teori bilangan analitik; (3) status resmi CMI; (4) konsistensi dengan bukti yang sudah diketahui.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status CMI per Desember 2026: Hipotesis Riemann masih belum terpecahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dulu ke situs resmi Clay Mathematics Institute sebelum mengutip klaim bukti HR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika sebuah berita hanya mengutip unggahan pribadi atau pracetak berumur dua hari, status ilmiahnya tetap 'klaim belum terverifikasi'. Latihan: tulis dua kalimat respons netral bagi artikel media yang melebih-lebihkan sebuah pracetak HR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai satu penulis atau pracetak spesifik secara personal.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 7.E dan Bab 10.D. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima kabar viral sebagai fakta hanya karena memakai istilah teknis seperti 'persamaan fungsional'.</p>
  </details>
  <details>
  <summary><h3>D. Menilai argumen 'karena 10 triliun nol cocok, HR pasti benar'</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyanggahan ramah terhadap kesalahan penalaran induktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun analogi tandingan (misalnya F_n Fermat atau π(x) - Li(x) Skewes) untuk menjelaskan mengapa 10^{13} bukan bukti.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus prima Fermat gagal di n = 5; tanda π(x) - Li(x) selalu negatif hingga batas amat jauh sebelum berbalik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran pada domain awal [0, T] tidak menutup kemungkinan adanya nol di luar Re(s) = 1/2 pada t > T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Berikan satu contoh historis nyata tentang konjektur yang bertahan lama lalu gagal pada angka besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: π(x) &lt; Li(x) bertahan benar melampaui 10^{12} sebelum Littlewood (1914) membuktikan ia berbalik tanda tak hingga kali! Latihan: tulis analogi serupa memakai F_0..F_4 versus F_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung batas eksak Skewes terkini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.A dan Bab 8.C. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab secara kasar tanpa memberi contoh tandingan matematis.</p>
  </details>
  <details>
  <summary><h3>E. Merancang rubrik penilaian klaim matematika populer</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua keterampilan evaluasi menjadi satu instrumen ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rubrik 4 dimensi (definisi, logika, bukti/sumber, status mutakhir) untuk memeriksa artikel teori bilangan.</p>
  <h4>Poin bahasan</h4>
  <p>Empat dimensi skor: ketepatan definisi, pemisahan konjektur vs teorema, keterlacakan sumber primer, ketepatan tanggal data.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skala evaluasi: Valid / Perlu Klarifikasi / Salah Faktual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji setiap kalimat kuantitatif terhadap rubrik empat dimensi sebelum menerbitkan tulisan edukasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: artikel yang menulis 'M_{136279841} ditemukan GIMPS pada Oktober 2024' memperoleh status Valid; artikel yang menulis 'M_{136279841} adalah prima terakhir di alam semesta' memperoleh status Salah Faktual. Latihan: nilai tiga pernyataan campuran memakai rubrik ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun standar jurnalistik umum di luar matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebagai bekal penulisan buku/edukasi sains. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan artikel yang tepat angkanya tetapi salah memberi status 'terbukti' pada konjektur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir kemajuan penelitian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi kuantitatif mengenai laju pertumbuhan rekor komputasi di ketiga bidang.</p>
  <details>
  <summary><h3>A. Menaksir jarak waktu antar penemuan prima Mersenne</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pola interval penemuan prima Mersenne era GIMPS (1996–2024).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rata-rata selang tahun penemuan terbaru dan mengapa jaraknya cenderung melebar.</p>
  <h4>Poin bahasan</h4>
  <p>2013 (M_{57885161}), 2016 (M_{74207281}), 2017 (M_{77232917}), 2018 (M_{82589933}), 2024 (M_{136279841}); peran GPU cloud menggeser batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Interval 2018 → 2024 adalah 6 tahun; lonjakan eksponen hampir 1,65× lipat (82,6 juta → 136,3 juta).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio eksponen p_{k+1}/p_k dan selang tahun penemuan untuk melihat tren heuristik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: heuristik Wagstaff memprediksi rata-rata rasio eksponen antar prima Mersenne berurutan sekitar e^{ln 2 / e^γ} ≈ 1,475; rasio 136,28/82,59 ≈ 1,65 sangat dekat dengan taksiran tersebut! Latihan: hitung rasio eksponen antara 2013 dan 2016.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memprediksi tanggal pasti penemuan M_{p} ke-53.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 4.D–4.E. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan prima Mersenne ke-53 pasti ditemukan tepat 6 tahun setelah 2024.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir biaya lonjakan eksponen batas sempurna ganjil</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa mendorong N > 10^{1500} ke 10^{2000} sangat mahal secara kombinatorial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ledakan pohon faktorisasi rantai σ(q^a) ketika eksponen membesar.</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi bilangan besar di σ(q^a) menjadi hambatan utama; perbandingan biaya 10^{300} (1991) ke 10^{1500} (2012).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Ochem &amp; Rao (2012), peningkatan batas didorong bukan sekadar CPU cepat, melainkan teknik bypass deadlock dan upaya faktorisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kenaikan eksponen (5× lebih tinggi: 300 → 1500) terhadap faktor peningkatan komputasi sekaligus inovasi metode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila satu prima q memaksa σ(q^a) berupa bilangan 120 digit yang sulit difaktorkan, satu cabang pohon bisa macet hingga faktorisasinya selesai. Latihan: sebutkan perbedaan hambatan utama antara menaikkan batas sempurna ganjil versus menaikkan rekor Mersenne.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung estimasi waktu CPU aktual untuk 10^{2000}.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 3.A–3.B. Sumber: Ochem, P., &amp; Rao, M. (2012), Mathematics of Computation 81(279), 1869–1877.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mendorong batas bawah N hanya soal menguji bilangan bulat ganjil 1, 3, 5, 7, ... satu per satu.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa komputasi semata sulit menembus bukti penuh ketiga masalah</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan peran komputer sebagai penemu contoh tandingan vs pembukti teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan batas intrinsik metode komputasi pada masalah bertipe universal dan ketakterhinggaan.</p>
  <h4>Poin bahasan</h4>
  <p>Komputer unggul untuk menemukan contoh tandingan (jika ada), tetapi tak dapat memeriksa himpunan tak hingga satu per satu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pencarian tak hingga prima Mersenne dan nol HR menuntut lompatan konseptual analitik/aljabar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan apakah suatu klaim dapat dipatahkan oleh 1 contoh tandingan atau butuh bukti analitik tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: GIMPS terus menemukan prima Mersenne baru, namun bahkan 1.000 prima Mersenne pun belum membuktikan bahwa jumlahnya tak hingga. Latihan: jelaskan mengapa komputer bisa membantah HR (jika salah) tetapi tidak bisa membuktikan HR (jika benar) lewat pengecekan nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas automated theorem proving penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10.B dengan gambaran riset masa depan. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kemajuan AI atau superkomputer otomatis menyelesaikan bukti tanpa ide konseptual baru.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir ketelitian verifikasi nol ζ(s) seiring t membesar</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa memeriksa nol ke-10^{13} jauh lebih rumit daripada nol ke-100.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif pertumbuhan kepadatan nol ζ(s) ~ (T / 2π) ln(T / 2πe).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Riemann–von Mangoldt N(T) ≈ (T/(2π)) ln(T/(2πe)); semakin tinggi T, semakin rapat jarak antar nol.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jarak rata-rata antar nol di sekitar tinggi T kira-kira 2π / ln(T).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung 2π / ln(T) pada T = 10^3 dan T = 10^{12} untuk melihat perapatan jarak nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di sekitar T = 10^3 jarak rata-rata ≈ 2π / 6,91 ≈ 0,91; di sekitar T = 10^{12} jaraknya menyusut menjadi ≈ 2π / 27,63 ≈ 0,23. Latihan: hitung taksiran N(1000).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fenomena pasangan nol yang hampir berimpit (Lehmer pairs).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7.D. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nol ζ(s) tersebar dengan jarak konstan sepanjang garis kritis.</p>
  </details>
  <details>
  <summary><h3>E. Prioritas literasi: memahami struktur dibanding menghafal angka rekor</h3></summary>
  <p><strong>Catatan:</strong> Menekankan ketahanan pengetahuan jangka panjang pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan konsep inti permanen (bentuk Euler, Lucas–Lehmer, garis kritis Re(s) = 1/2) dari angka rekor yang dapat bergeser.</p>
  <h4>Poin bahasan</h4>
  <p>Angka rekor bisa diperbarui oleh riset baru, tetapi definisi dan teorema struktur tetap abadi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inti permanen: σ(N) = 2N, M_p = 2^p - 1, ζ(s) = 0 di Re(s) = 1/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menulis catatan belajar, pisahkan blok 'Konsep Permanen' dari blok 'Rekor Bertanggal'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seandainya M_{p} ke-53 ditemukan tahun depan, seluruh materi Lucas–Lehmer dan Sophie Germain di buku ini tetap 100% sah. Latihan: kelompokkan 6 fakta dari Bab 2–8 ke dalam 'Konsep Permanen' dan 'Rekor Bertanggal'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperbarui data di luar tanggal acuan Desember 2026.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju refleksi berpikir ilmiah di Bab 17. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal 41 juta digit atau batas 10^{1500} tanpa mengerti mekanisme pembuktiannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Terkaan dan cara berpikir ilmiah</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetik pelajaran metodologis dari ratusan tahun penelitian tiga terkaan klasik.</p>
  <details>
  <summary><h3>A. Siklus pengamatan, heuristik, pembuktian, dan revisi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bagaimana dugaan matematis lahir dan diuji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menelusuri alur penemuan dari pola awal (Euler, Mersenne, Riemann) menuju uji ketat.</p>
  <h4>Poin bahasan</h4>
  <p>Pola kecil → formulasi konjektur → uji contoh tandingan → heuristik → bukti parsial / batas bawah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh nyata: pengamatan 6, 28, 496, 8128 melahirkan rumus Euclid–Euler; pengamatan nol ζ(s) melahirkan Hipotesis Riemann.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan siklus lima tahap pada satu klaim pola bilangan sederhana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: saat menguji apakah 2^p - 1 prima untuk p prima, langkah uji cepat langsung menemukan p = 11 sebagai contoh tandingan. Latihan: susun satu siklus pengamatan hingga revisi memakai n^2 + n + 41 (prima untuk n = 0..39, gagal di n = 40).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode eksperimen ilmu alam empiris secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 ke keseluruhan perjalanan buku. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada tahap pengamatan pola tanpa mencari contoh tandingan.</p>
  </details>
  <details>
  <summary><h3>B. Menghormati bukti parsial tanpa melebih-lebihkan klaim</h3></summary>
  <p><strong>Catatan:</strong> Menanamkan kejujuran intelektual dalam riset matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencontohkan cara menulis simpulan yang akurat bagi hasil Ochem–Rao, Conrey, dan GIMPS.</p>
  <h4>Poin bahasan</h4>
  <p>Presisi bahasa: 'berhasil membuktikan N > 10^{1500}', 'lebih dari 40% nol berada di garis kritis', 'telah diverifikasi pada 10^{13} nol pertama'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klaim tepat selalu menyertakan domain, syarat, dan batas berlakunya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kalimat simpulan: apakah pembaca awam bisa salah mengira masalah sudah tuntas 100%?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis 'Conrey (1989) membuktikan lebih dari 40% nol tak trivial berada di garis kritis' jujur dan akurat. Latihan: perbaiki kalimat 'Conrey hampir membuktikan Hipotesis Riemann'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas etika publikasi ilmiah lintas disiplin.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 10.D dan Bab 15. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata 'hampir terbukti' untuk konjektur yang belum memiliki strategi bukti lengkap.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa contoh tandingan yang baik sangat berharga</h3></summary>
  <p><strong>Catatan:</strong> Menghargai peran negatif yang justru memajukan ilmu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan nilai historis M_{11} = 2047 dan F_5 = 641 · 6.700.417 dalam mengoreksi arah riset.</p>
  <h4>Poin bahasan</h4>
  <p>Mersenne sempat keliru mencantumkan beberapa eksponen dalam daftar awalnya; Euler mengoreksi Fermat pada F_5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu contoh tandingan sah langsung menggugurkan klaim universal dan membuka struktur baru (seperti q = 2kp + 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali pola gagal di satu nilai, jangan dibuang — faktorkan contoh tandingan itu untuk mencari alasan strukturalnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kegagalan M_{11} = 2047 membuka rahasia q = 23 = 2·11 + 1 (Sophie Germain). Latihan: faktorkan n^2 + n + 41 pada n = 40 untuk melihat alasan struktural kegagalannya (41^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan sejarah lengkap kesalahan daftar asli Mersenne (1644).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.B dan Bab 5.B. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap penemuan contoh tandingan sebagai kegagalan riset.</p>
  </details>
  <details>
  <summary><h3>D. Kesabaran ilmiah dan kolaborasi lintas generasi</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan karakter jangka panjang penelitian teori bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan estafet pengetahuan dari Euclid (300 SM) → Fermat/Euler → Riemann (1859) → GIMPS/Ochem–Rao.</p>
  <h4>Poin bahasan</h4>
  <p>Peningkatan bertahap antar abad; keterbukaan hasil dan verifikasi independen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet bukti: Euclid (~300 SM) + Euler (1747) menuntaskan sempurna genap; kasus ganjil masih estafet.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan setiap masalah pada garis waktu kontributor utamanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jarak antara teorema Euclid tentang sempurna genap dan konvers Euler lebih dari 2000 tahun! Latihan: susun garis waktu empat tonggak utama bagi prima Mersenne dari 1644 hingga 2024.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menulis biografi panjang tokoh-tokoh tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi perspektif historis utuh sebelum kajian penutup Bab 18. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira masalah terbuka yang berumur ratusan tahun dapat dipecahkan secara terisolasi tanpa membaca literatur terdahulu.</p>
  </details>
  <details>
  <summary><h3>E. Merumuskan pertanyaan riset lanjutan yang realistis bagi pembaca</h3></summary>
  <p><strong>Catatan:</strong> Mengubah kekaguman pasif menjadi eksplorasi terarah di level belajar pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyarankan proyek mini terukur memakai bilangan sempurna, Mersenne kecil, dan aproksimasi π(x).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga proyek mini: (1) pemetaan σ(n) untuk n ganjil ≤ 10.000; (2) pengujian Lucas–Lehmer hingga p = 31; (3) grafik galat π(x) - Li(x) hingga x = 10^5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek belajar bertujuan memahami mekanisme, bukan memecahkan masalah Milenium semalam.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan batas komputasi kecil, verifikasi hasil dengan rumus buku, dan tulis laporan pengamatan satu halaman.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menggambar perbandingan π(x) - Li(x) dan √x ln x hingga x = 10^5 langsung memvisualisasikan makna batas von Koch. Latihan: pilih satu proyek mini dan rumuskan dua pertanyaan uji.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat kode program lengkap di dalam Blueprint ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai jembatan praktis ke kajian penutup Bab 18. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih proyek ambisius 'mencari sempurna ganjil di bawah 10^6' tanpa menyadari batas Ochem–Rao.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus peta terkaan klasik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh Buku 39 dalam satu peta terpadu tiga terkaan klasik.</p>
  <details>
  <summary><h3>A. Matriks sintesis tiga terkaan utama</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan objek, status, rekor, dan alat kunci dari sempurna ganjil, Mersenne, dan HR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ketiga masalah dalam satu lembar sintesis yang siap dipakai sebagai referensi cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: objek inti, kuantifier, alat utama, batas/rekor resmi per Des 2026, sumber primer.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sempurna ganjil (Ochem &amp; Rao 2012: > 10^{1500}); Mersenne (GIMPS 2024: M_{136279841}); HR (CMI: 10^{13} nol pertama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tiap baris terhadap daftar pustaka utama untuk memastikan nol ketidakkonsistenan angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: semua data kuantitatif pada matriks dapat langsung ditelusuri kembali ke Bab 3, 4, dan 7. Latihan: lengkapi satu baris baru pada matriks untuk konjektur prima Sophie Germain.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas masalah terbuka lain di luar lingkup Buku 39.</p>
  <h4>Keterkaitan</h4>
  <p>Menarik bersama seluruh isi Bab 1–17. Sumber: GIMPS (2024), Mersenne Prime Discovery: 2^136279841 − 1 (rekor ke-52, 12 Okt 2024).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis ulang angka rekor tanpa menyertakan tahun rujukan.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi keterhubungan Euclid–Euler, Sophie Germain, dan Lucas–Lehmer</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana tiga alat berbeda berpadu membedah bilangan sempurna dan Mersenne.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan rantai kerja dari p prima → uji Sophie Germain → saringan 2kp + 1 → uji Lucas–Lehmer → sempurna genap.</p>
  <h4>Poin bahasan</h4>
  <p>Peta alur kerja lengkap untuk menghasilkan atau menolak kandidat prima Mersenne dan sempurna genap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alur: p prima → cek 2p+1 bila p ≡ 3 mod 4 → saring q = 2kp+1 ≡ ±1 mod 8 → Lucas–Lehmer → 2^{p-1} M_p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti keempat tahap berurutan pada p = 11 (gugur di tahap 2) dan p = 13 (lolos hingga tahap 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: p = 11 langsung berhenti di tahap Sophie Germain (23 | M_{11}), sementara p = 13 lolos ke Lucas–Lehmer dan menghasilkan sempurna genap 33.550.336. Latihan: telusuri p = 23 melalui alur kerja empat tahap tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas algoritme PRP berbasis FFT secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 2.F, 4, 5, dan 6 menjadi satu kesatuan. Sumber: Burton, D. M. (2011), Elementary Number Theory (Ed. 7), Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati tahap saringan cepat Sophie Germain sebelum menyalakan Lucas–Lehmer.</p>
  </details>
  <details>
  <summary><h3>C. Anatomi jembatan analitik dari ζ(s) ke π(x)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur konseptual dari ∑ n^{-s} hingga batas galat O(√x ln x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara runtut lima simpul: deret Dirichlet → hasil kali Euler → perluasan analitik → nol kritis Re(s) = 1/2 → batas von Koch.</p>
  <h4>Poin bahasan</h4>
  <p>Lima simpul saling terhubung; posisi PNT (1896) di luar kebutuhan HR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∑ n^{-s} = ∏_p (1 - p^{-s})^{-1} → perluasan ke C \ {1} → Re(ρ) = 1/2 ⇔ π(x) = Li(x) + O(√x ln x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jelaskan tiap panah dalam satu kalimat presisi dengan menyebut domain berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: panah pertama berlaku tepat untuk Re(s) > 1, sedangkan pernyataan nol kritis hidup di pita 0 &lt; Re(s) &lt; 1. Latihan: tuliskan di mana posisi nol trivial -2, -4, -6 dalam diagram lima simpul ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan satu pun panah dengan analisis kompleks tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 7, 8, dan 9. Sumber: Bombieri, E. (2000), The Riemann Hypothesis — Clay Mathematics Institute.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar panah langsung dari deret ∑ n^{-s} menuju nol di pita kritis tanpa lewat perluasan analitik.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa pembaca sebelum meninggalkan cabang Teori Bilangan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kompetensi inti Teori Bilangan tercapai secara utuh pada buku terakhir cabang ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyediakan 5 uji diri konseptual mencakup sempurna ganjil, Mersenne, Sophie Germain, Lucas–Lehmer, dan HR.</p>
  <h4>Poin bahasan</h4>
  <p>Lima pertanyaan uji diri terverifikasi: bentuk Euler, contoh M_{11}, syarat p ≡ 3 mod 4, iterasi s_0=4, serta beda PNT vs HR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lulus kesiapan: mampu menjawab kelima uji diri tanpa mencampuradukkan syarat perlu dan cukup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan lima soal singkat tersebut secara tertutup; rujuk kembali subbab terkait bila ada yang meleset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila masih keliru menyebut 23 tidak membagi M_{11}, ulangi Bab 5.B; bila masih mengira HR diperlukan bagi PNT, ulangi Bab 8.A. Latihan: jawab kelima uji diri secara tertulis singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berisi ujian akhir bergradasi nilai.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup cabang 12. Teori Bilangan (Buku 01–39) secara utuh. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati evaluasi konseptual dan hanya menghafal fakta populer.</p>
  </details>
  <details>
  <summary><h3>E. Penutup cabang Teori Bilangan dan transisi ke cabang Topologi</h3></summary>
  <p><strong>Catatan:</strong> Menutup estafet Teori Bilangan dan memberi orientasi singkat menuju cabang berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyambungkan penutup Buku 39 dengan transisi menuju ruang metrik pada cabang 13. Topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Perpindahan sudut pandang: dari sifat diskrit-analitik bilangan bulat (Teori Bilangan) menuju konsep jarak, kekompakan, dan kekontinuan (Topologi / Buku 01 Ruang Metrik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arah estafet repositori: 12. Teori Bilangan (Buku 39) → 13. Topologi / 01. Ruang Metrik (Buku 01).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat perbedaan jenis bukti: Teori Bilangan bertumpu pada keterbagian, kongruensi, dan ζ(s); Topologi bertumpu pada aksioma jarak dan himpunan terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gagasan 'kedekatan' pada aproksimasi bilangan dan batas jarak nol ζ(s) akan dirumuskan secara abstrak dan umum lewat ruang metrik pada cabang Topologi. Latihan: tuliskan satu paragraf penghubung antara konsep jarak di garis bilangan riil dan ruang metrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan daftar bab cabang Topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan seluruh Buku 39. Sumber: Hardy, G. H., &amp; Wright, E. M. (2008), An Introduction to the Theory of Numbers (Ed. 6), Bab 1 &amp; 22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap cabang Teori Bilangan terputus total dari analisis dan topologi modern.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Bombieri, E. (2000). <em>Problems of the Millennium: The Riemann Hypothesis—Official Problem Description</em>. Clay Mathematics Institute. Tersedia di https://www.claymath.org/millennium/riemann-hypothesis/.</li>
  <li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Edisi ke-7). New York: McGraw-Hill.</li>
  <li>Great Internet Mersenne Prime Search (GIMPS). (2024). <em>Mersenne Prime Number Discovery — 2<sup>136279841</sup> − 1 is Prime!</em> (ditemukan 12 Oktober 2024 oleh Luke Durant, diumumkan 21 Oktober 2024). Tersedia di https://www.mersenne.org/primes/?press=M136279841.</li>
  <li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-6). Oxford: Oxford University Press.</li>
  <li>Ochem, P., &amp; Rao, M. (2012). Odd perfect numbers are greater than 10<sup>1500</sup>. <em>Mathematics of Computation</em>, 81(279), 1869–1877. DOI: 10.1090/S0025-5718-2012-02563-4.</li>
</ul>
