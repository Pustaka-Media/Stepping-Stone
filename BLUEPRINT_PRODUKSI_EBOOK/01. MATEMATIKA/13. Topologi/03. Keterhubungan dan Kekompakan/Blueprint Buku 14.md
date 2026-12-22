<h1>Kekompakan-Lokal, Partisi Kesatuan, dan Pemetaan Proper</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 03. Keterhubungan dan Kekompakan</p>
<p><strong>Batas Cakupan:</strong> gagasan dan varian definisi kekompakan lokal (LCH vs. non-Hausdorff), hubungan kekompakan lokal dengan kompaktifikasi satu-titik Alexandroff dan ruang terbuka dalam ruang kompak Hausdorff, pewarisan serta stabilitas kekompakan lokal, kelokalan keterhubungan dan kekompakan lokal, ruang kompak lokal Hausdorff sebagai ruang Baire, ruang &sigma;-kompak dan hemikompak, sifat keterbilangan dan metrisabilitas pada ruang LCH, ruang k-kompak (compactly generated), topologi kompak-terbuka pada C(X, Y), fungsi berpenopang kompak dan lemma penyangga halus/Urysohn lokal, penyusutan penutup (shrinking lemma) dan kekompak-lokalan vs. parakompak, partisi kesatuan kontinu (termasuk konstruksi di bawah parakompak dan pada ruang LCH &sigma;-kompak), pemetaan tertutup dan pemetaan proper (dua definisi Bourbaki vs. invers himpunan kompak), karakterisasi dan sifat dasar pemetaan proper, pemetaan kuosien proper serta dekomposisi ruang, pengantar ruang metrik proper dan Teorema Hopf-Rinow topologis, serta studi kasus aplikasi lintas bidang (analisis fungsional/C_0(X), teori ukuran Radon, dan manifold topologis). Teorema Tychonoff serta kompaktifikasi Stone-&Ccaron;ech menjadi milik Buku 13; teori separasi lanjutan menjadi milik Buku 15-16, sedangkan sifat parakompak umum dan metrisasi (Nagata-Smirnov) menjadi milik Buku 18; serta teori analisis manifold dan partisi kesatuan mulus (C^&infin;) dibahas pada Geometri Diferensial.</p>
<p><strong>Rujukan Primer:</strong> Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall (Bab 3 &sect;29, Bab 4 &sect;36, Bab 5 &sect;41, Bab 7 &sect;46-48); Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley (&sect;18, &sect;20, &sect;25, &sect;43); Engelking, R. (1989). <em>General Topology</em> (Edisi revisi). Berlin: Heldermann Verlag (&sect;3.3-3.4, &sect;3.7-3.8, &sect;5.1); Bourbaki, N. (1966). <em>General Topology</em>, Part 1 (Bab I &sect;10); Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Edisi ke-2). New York: John Wiley &amp; Sons (Bab 4 &sect;4.5-4.7, Bab 7 &sect;7.1); Steen, L. A., &amp; Seebach, J. A. (1978). <em>Counterexamples in Topology</em> (Edisi ke-2). New York: Springer-Verlag (cetak ulang Dover, 1995).</p>

<details>
<summary><h2>Bab 1: Gagasan kekompakan lokal</h2></summary>
<p><strong>Catatan:</strong> Membangun definisi tepat kekompakan lokal beserta beberapa varian definisinya pada ruang umum versus ruang Hausdorff.</p>
  <details>
  <summary><h3>A. Definisi standar kekompakan lokal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kekompakan lokal pada satu titik dan secara global melalui keberadaan himpunan kompak yang memuat lingkungan terbuka titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kekompakan lokal pada satu titik dan secara global melalui keberadaan himpunan kompak yang memuat lingkungan terbuka titik.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi x ∈ X kompak lokal: terdapat terbuka U dan kompak K sehingga x ∈ U ⊆ K; ruang kompak lokal bila berlaku di setiap titik x ∈ X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak lokal ⇔ ∀x ∈ X, ∃U ∈ T_X dan K kompak sehingga x ∈ U ⊆ K (Munkres, 2000, §29; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa syarat ini ekuivalen dengan mensyaratkan setiap titik memiliki lingkungan kompak (tidak harus terbuka).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, untuk x ∈ ℝ pilih U = (x - 1, x + 1) dan K = [x - 1, x + 1]. Latihan: periksa apakah definisi terpenuhi pada ruang diskret sembarang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kekompakan abstrak dasar secara penuh (milik Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi definisi jangkar seluruh Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kekompakan lokal mengharuskan lingkungan terbuka U itu sendiri bersifat kompak (hampir tidak pernah benar di ℝ!).</p>
  </details>
  <details>
  <summary><h3>B. Empat definisi kekompakan lokal di literatur</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan empat definisi kekompakan lokal (ada lingkungan kompak, basis lingkungan kompak, pra-kompak relatif, ada terbuka berpenutup kompak) dan kapan keempatnya ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan empat definisi kekompakan lokal (ada lingkungan kompak, basis lingkungan kompak, pra-kompak relatif, ada terbuka berpenutup kompak) dan kapan keempatnya ekuivalen.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga implikasi umum pada ruang sembarang serta bukti ekuivalensi penuh keempat definisi ketika X adalah ruang Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang Hausdorff, keempat versi kekompakan lokal (L1-L4) saling ekuivalen (Willard, 1970, §18.2; Steen &amp; Seebach, 1978, Pendahuluan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan rantai implikasi (basis lingkungan kompak ⇒ ada lingkungan terbuka berpenutup kompak ⇒ ada lingkungan kompak) dan tutup siklus memakai ketertutupan himpunan kompak di ruang Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa pada ruang tak Hausdorff (seperti ruang satu titik terkhusus atau topologi indiskrit), keempat definisi bisa berbeda secara halus. Latihan: sebutkan syarat minimum agar cl(U) kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus utama Buku 14 berikutnya adalah ruang kompak lokal Hausdorff (LCH).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan ketika pembaca membandingkan Munkres, Willard, dan Engelking.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan definisi 'memiliki basis lingkungan kompak' tanpa mengecek apakah ruangnya Hausdorff.</p>
  </details>
  <details>
  <summary><h3>C. Basis lingkungan kompak relatif di ruang LCH</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema kunci bahwa di ruang kompak lokal Hausdorff (LCH), setiap lingkungan terbuka V ∋ x memuat lingkungan terbuka U ∋ x dengan cl(U) kompak dan cl(U) ⊆ V.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema kunci bahwa di ruang kompak lokal Hausdorff (LCH), setiap lingkungan terbuka V ∋ x memuat lingkungan terbuka U ∋ x dengan cl(U) kompak dan cl(U) ⊆ V.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep himpunan pra-kompak (precompact / relatively compact: cl(U) kompak) dan pengkerutan lingkungan melalui kekompakan lokal dan Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di ruang LCH, ∀x ∈ X dan ∀V ∈ T_X dengan x ∈ V, ∃U ∈ T_X sehingga x ∈ U ⊆ cl(U) ⊆ V dan cl(U) kompak (Munkres, 2000, Teorema 29.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil lingkungan kompak K ∋ x, gunakan sifat normal ruang kompak Hausdorff K untuk memisahkan {x} dari K \ (V ∩ int(K)), lalu ambil terbuka U di dalam int(K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada X = ℝ, x = 0, V = (-1/10, 1/10): pilih U = (-1/20, 1/20) sehingga cl(U) = [-1/20, 1/20] kompak ⊆ V. Latihan: di mana tepatnya sifat Hausdorff digunakan dalam bukti?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi kompaktifikasi satu-titik (sudah tuntas di Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan alat teknis paling sering dipakai pada pembuktian partisi kesatuan Bab 6-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengambil U = V ∩ int(K) tanpa mengecilkan cl(U) sehingga batas cl(U) bisa menyentuh tepi luar V.</p>
  </details>
  <details>
  <summary><h3>D. Sifat reguler (T_3) dan reguler lengkap (T_3½) pada ruang LCH</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap ruang kompak lokal Hausdorff otomatis reguler dan reguler lengkap (Tychonoff).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang kompak lokal Hausdorff otomatis reguler dan reguler lengkap (Tychonoff).</p>
  <h4>Poin bahasan</h4>
  <p>Bukti langsung T_3 dari basis lingkungan kompak relatif (Subbab C), serta bukti T_3½ melalui kompaktifikasi satu-titik X* (atau Lemma Urysohn pada K).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang LCH ⇒ reguler (T_3) ⇒ Tychonoff (T_3½) (Folland, 1999, §4.5; Munkres, 2000, §33).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∉ F tertutup, ambil V = X \ F dan pakai Subbab C untuk mendapatkan U dengan cl(U) ⊆ V; maka U dan X \ cl(U) memisahkan x dari F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Simpulkan bahwa setiap ruang LCH juga merupakan ruang Baire (Teorema Kategori Baire lokal). Latihan: apakah setiap ruang LCH bersifat normal (T_4)? (tidak; papan Tychonoff).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan formal aksioma separasi penuh berada pada Buku 15-16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa ruang LCH selalu menyediakan cukup banyak fungsi kontinu bertumpuan kompak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang kompak lokal Hausdorff otomatis normal (T_4).</p>
  </details>
  <details>
  <summary><h3>E. Motivasi intuitif: analisis lokal vs global</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kekompakan lokal menjadi kerangka kerja paling nyaman bagi analisis harmonik, teori ukuran Radon, dan manifold topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kekompakan lokal menjadi kerangka kerja paling nyaman bagi analisis harmonik, teori ukuran Radon, dan manifold topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Peran himpunan kompak lokal sebagai 'kepingan aman' tempat fungsi kontinu mencapai ekstrem dan integral dapat didefinisikan tanpa kehilangan informasi di batas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang LCH, ruang fungsi C_c(X) (kontinu bertumpuan kompak) kaya dan memisahkan titik dari himpunan tertutup (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kekakuan ruang kompak (tak memuat ℝ maupun ℝ^n) dengan keluwesan ruang LCH (memuat ℝ^n, grup Lie, manifold, dan ruang diskret).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa fungsi tenda f(x) = max(0, 1 - |x|) di ℝ termasuk C_c(ℝ) dan bernilai 1 di 0. Latihan: sebutkan dua ruang standar kalkulus yang LCH tetapi tidak kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori ukuran Haar atau integral Lebesgue di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan panggung bagi contoh ruang (Bab 2-3) dan partisi kesatuan (Bab 5-7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap ruang yang kompak lokal harus memiliki ukuran berhingga atau terbatas.</p>
  </details>
  <details>
  <summary><h3>F. Kekompakan lokal pada ruang topologi berpenghitung kedua</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana sifat second-countable pada ruang LCH langsung menjamin ke-σ-kompakan dan sifat hemikompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana sifat second-countable pada ruang LCH langsung menjamin ke-σ-kompakan dan sifat hemikompak.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang LCH X yang terhitung kedua (second-countable) bersifat σ-kompak, hemikompak, serta memiliki barisan terbuka relatif kompak U_n dengan cl(U_n) ⊆ U_{n+1} dan ⋃_n U_n = X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Misalkan B = {B_k}_{k≥1} basis terhitung dari X yang anggota-anggotanya relatif kompak: X = ⋃_{k=1}^∞ cl(B_k) (Munkres, 2000, §29; Folland, 1999, Preposisi 4.39).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun U_1 = B_1, lalu untuk setiap n ≥ 1 pilih gabungan berhingga U_{n+1} dari anggota B yang memuat cl(U_n) sehingga cl(U_{n+1}) kompak dan memuat cl(U_n).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ^d, bola terbuka rasional B_r(q) dengan q ∈ ℚ^d dan r ∈ ℚ_{>0} membentuk basis terhitung relatif kompak. Latihan: konstruksi barisan U_n serupa untuk ruang terbuka U = ℝ^2 \ {(0,0)}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrisasi Nagata-Smirnov atau sifat parakompak abstrak (Topologi Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 dengan pembahasan ke-σ-kompakan di Bab 2 serta konstruksi partisi kesatuan di Bab 6-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan bahwa gabungan tak terhitung terbuka relatif kompak selalu dapat disaring menjadi barisan berjenjang tanpa hipotesis second-countable.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Contoh ruang kompak lokal</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan contoh kanonis ruang kompak lokal mulai dari ruang kompak, ruang Euclidean, ruang diskret, hingga subruang terbuka dan manifold.</p>
  <details>
  <summary><h3>A. Semua ruang kompak adalah kompak lokal</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kasus trivial bahwa setiap ruang kompak X memenuhi definisi kekompakan lokal dengan memilih U = K = X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kasus trivial bahwa setiap ruang kompak X memenuhi definisi kekompakan lokal dengan memilih U = K = X.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: [a, b], S^n, torus T^n, ruang Cantor {0, 1}^ℕ, dan kubus Hilbert [0, 1]^ℕ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak ⇒ X kompak lokal (pilih U = K = X untuk setiap x ∈ X) (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa inklusi x ∈ X ⊆ X dan fakta bahwa X sendiri terbuka dan kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada ruang Cantor {0, 1}^ℕ: kompak sehingga kompak lokal, bahkan punya basis himpunan clopen kompak. Latihan: apakah ruang kompak non-Hausdorff tetap kompak lokal menurut definisi standar?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti kekompakan kubus Hilbert (Buku 12/13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kelas pertama dalam taksonomi contoh Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'lokal' berarti 'bukan global'; di matematika setiap sifat global kompak otomatis kompak lokal.</p>
  </details>
  <details>
  <summary><h3>B. Ruang Euclidean ℝ^n dan ruang bernorma berdimensi berhingga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kekompakan lokal ℝ^n, ℂ^n, dan sembarang ruang vektor bernorma berdimensi berhingga menggunakan Teorema Heine-Borel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kekompakan lokal ℝ^n, ℂ^n, dan sembarang ruang vektor bernorma berdimensi berhingga menggunakan Teorema Heine-Borel.</p>
  <h4>Poin bahasan</h4>
  <p>Bola terbuka B(x, r) termuat di bola tertutup B̄(x, r) yang kompak di ℝ^n; ekuivalensi semua norma pada dimensi berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x ∈ ℝ^n dan r > 0, x ∈ B(x, r) ⊆ B̄(x, r) dengan B̄(x, r) tertutup dan terbatas (kompak oleh Heine-Borel) (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bola tertutup B̄(x, r) kompak, lalu perpanjang ke sembarang ruang bernorma V dengan dim(V) = n via isomorfisme linear kontinu ke ℝ^n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa ℂ ≅ ℝ^2 dan ruang matriks M_{m×n}(ℝ) ≅ ℝ^{mn} semuanya kompak lokal. Latihan: mengapa argumen ini berhenti bekerja pada dimensi tak berhingga?</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh tandingan dimensi tak berhingga dianalisis khusus pada Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sumber utama contoh bagi manifold topologis dan analisis multivariabel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola terbuka B(x, r) itu sendiri kompak di ℝ^n.</p>
  </details>
  <details>
  <summary><h3>C. Ruang diskret dan ruang dengan titik terasing</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa sembarang ruang diskret (berhingga, terhitung, maupun tak terhitung) selalu bersifat kompak lokal Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa sembarang ruang diskret (berhingga, terhitung, maupun tak terhitung) selalu bersifat kompak lokal Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Lingkungan tunggal {x} yang sekaligus terbuka dan kompak di topologi diskret; analisis titik terasing pada ruang campuran.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang diskret D, x ∈ {x} ⊆ {x} dengan {x} ∈ T_D dan {x} kompak (Munkres, 2000, §29; Steen &amp; Seebach, 1978, #1-2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kedua sifat (terbuka dan kompak) untuk himpunan satu titik {x}, dan cek Hausdorff lewat {x} ∩ {y} = ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa ℤ dan ℝ dengan topologi diskret keduanya LCH walaupun ℝ_diskret tak kedua-terhitung. Latihan: tunjukkan bahwa pada ℝ, tidak ada satu pun titik terasing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ruang Fort atau kompaktifikasi satu-titik D* (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bahwa kekompakan lokal tidak memaksa keterbilangan atau separabilitas.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang diskret tak terhitung gagal kompak lokal karena tak σ-kompak.</p>
  </details>
  <details>
  <summary><h3>D. Himpunan terbuka pada ruang LCH dan manifold topologis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap subruang terbuka di ruang LCH (seperti (0, 1), GL_n(ℝ), dan semua manifold topologis) tetap kompak lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap subruang terbuka di ruang LCH (seperti (0, 1), GL_n(ℝ), dan semua manifold topologis) tetap kompak lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ringkas manifold topologis berdimensi n (Hausdorff, kedua-terhitung, lokal Euclidean) dan alasan otomatis bersifat kompak lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U terbuka di ℝ^n ⇒ U LCH; GL_n(ℝ) = det^{-1}(ℝ \ {0}) terbuka di M_n(ℝ) sehingga LCH (Munkres, 2000, §29; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Subbab 1.C: untuk x ∈ U terbuka di X LCH, terdapat terbuka W dengan x ∈ W ⊆ cl(W) ⊆ U dan cl(W) kompak di X (sehingga juga kompak di U).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa bola berlubang ℝ^n \ {0} dan setengah-ruang atas H^n = {x_n > 0} kompak lokal. Latihan: mengapa SL_n(ℝ) = det^{-1}({1}) juga LCH?</p>
  <h4>Batas Cakupan</h4>
  <p>Struktur diferensial dan atlas licin manifold hanya diulas sekilas pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka jalan ke teori pewarisan kekompakan lokal pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira (0, 1) tidak kompak lokal karena tidak kompak (justru karena terbuka di ℝ!).</p>
  </details>
  <details>
  <summary><h3>E. Garis panjang (long line) dan ruang ordinal [0, ω_1)</h3></summary>
  <p><strong>Catatan:</strong> Menguji kekompakan lokal pada dua ruang non-metrisabel klasik: ruang ordinal [0, ω_1) dan garis panjang tertutup/terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kekompakan lokal pada dua ruang non-metrisabel klasik: ruang ordinal [0, ω_1) dan garis panjang tertutup/terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Lingkungan kompak awal [0, α] di [0, ω_1) untuk setiap α < ω_1; ketakterbilangan kedua yang tidak menghalangi kekompakan lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada [0, ω_1), himpunan [0, α+1) = [0, α] bersifat terbuka dan kompak sehingga [0, ω_1) LCH (Steen &amp; Seebach, 1978, #42).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi untuk setiap α < ω_1, selang awal [0, α] kompak dalam topologi urutan dan memuat lingkungan terbuka titik α.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan sifat [0, ω_1) (LCH, tak kompak, tak σ-kompak, tak metrisabel) dengan ℝ (LCH, tak kompak, σ-kompak, metrisabel). Latihan: apakah [0, ω_1) kedua-terhitung?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi lengkap β([0, ω_1)) = [0, ω_1] (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan antara kompak lokal dan σ-kompak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang LCH yang terhubung seperti garis panjang pasti metrisabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh ruang yang tidak kompak lokal</h2></summary>
<p><strong>Catatan:</strong> Membangun koleksi contoh tandingan klasik ruang yang gagal kompak lokal: ℚ, bilangan irasional, ruang bernorma tak berdimensi hingga, dan produk tak berhingga.</p>
  <details>
  <summary><h3>A. Bilangan rasional ℚ gagal kompak lokal di setiap titik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tidak satu pun titik q ∈ ℚ memiliki lingkungan kompak di dalam topologi subruang ℚ ⊆ ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak satu pun titik q ∈ ℚ memiliki lingkungan kompak di dalam topologi subruang ℚ ⊆ ℝ.</p>
  <h4>Poin bahasan</h4>
  <p>Kerapatan bilangan irasional di setiap selang terbuka (q - δ, q + δ); bukti bahwa setiap lingkungan kompak K memuat barisan rasional yang konvergen ke bilangan irasional.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika K ⊆ ℚ kompak dan memuat (q - δ, q + δ) ∩ ℚ, maka K tertutup di ℝ dan memuat [q - δ, q + δ] ⊆ ℝ, kontradiksi (Munkres, 2000, §29; Steen &amp; Seebach, 1978, #28).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan q ∈ U ⊆ K dengan U terbuka dan K kompak di ℚ; pilih δ > 0 sehingga (q-δ, q+δ) ∩ ℚ ⊆ U; pilih irasional r ∈ (q-δ, q+δ) dan barisan q_n ∈ ℚ dengan q_n -> r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan argumen paralel yang persis sama bahwa himpunan bilangan irasional ℝ \ ℚ juga gagal kompak lokal di setiap titik! Latihan: mengapa ruang ℚ ∪ {√2} tetap gagal di titik √2?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi Baire/ruang Polish secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi contoh paling sederhana dari ruang metrisabel yang tidak kompak lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena ℚ terhitung dan metrisabel maka ia kompak lokal seperti ℤ.</p>
  </details>
  <details>
  <summary><h3>B. Ruang bernorma berdimensi tak berhingga (Teorema Riesz)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa tidak ada ruang vektor bernorma berdimensi tak berhingga (seperti l^2, C([0,1]), c_0) yang bersifat kompak lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa tidak ada ruang vektor bernorma berdimensi tak berhingga (seperti l^2, C([0,1]), c_0) yang bersifat kompak lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Lemma Riesz tentang hampir-ortogonalitas, ketiadaan bola satuan tertutup yang kompak, dan perluasan ke sembarang lingkungan titik oleh translasi dan penskalaan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang bernorma V kompak lokal ⇔ dim(V) kurang dari ∞ (Teorema Riesz; Folland, 1999, Teorema 5.21).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksi barisan (x_n) di bola satuan tertutup dengan ||x_n - x_m|| ≥ 1/2 untuk n ≠ m sehingga tidak punya subbarisan konvergen; gunakan translasi untuk menyangkal kekompakan lokal di tiap v ∈ V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada l^2, gunakan basis ortonormal baku (e_n) dengan ||e_n - e_m||_2 = √2. Latihan: bangun barisan serupa di ruang C([0, 1]) dengan norma supremum (gunakan fungsi tenda lepas!).</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi lemah dan lemah-* (yang bisa membuat bola satuan kompak via Alaoglu) berada di Analisis Fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa analisis fungsional tak berdimensi hingga tak bisa memakai ukuran Haar maupun kompaktifikasi satu-titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola tertutup B̄(0, 1) di l^2 kompak hanya karena tertutup dan terbatas (gagalnya Heine-Borel di dimensi tak berhingga!).</p>
  </details>
  <details>
  <summary><h3>C. Produk tak berhingga ruang tidak kompak (ℝ^ℕ)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa produk terhitung ℝ^ℕ (dengan topologi produk) gagal kompak lokal di setiap titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa produk terhitung ℝ^ℕ (dengan topologi produk) gagal kompak lokal di setiap titik.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur lingkungan basis di ℝ^ℕ yang membiarkan tak berhingga koordinat bebas penuh sama dengan ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ∈ ℬ basis ℝ^ℕ ⇒ U = ∏_{i=1}^n U_i × ∏_{i>n} ℝ; proyeksi ke koordinat n+1 adalah ℝ yang tidak kompak (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan x ∈ U ⊆ K dengan K kompak; pilih basis ℬ dengan x ∈ B ⊆ U ⊆ K; proyeksikan K ke koordinat m di mana π_m(B) = ℝ sehingga π_m(K) = ℝ harus kompak, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Perumum ke sembarang produk Π_{α∈J} X_α dengan tak berhingga faktor non-kompak (tidak hanya ℝ^ℕ). Latihan: bagaimana dengan produk tak berhingga [0, 1]^ℕ? (kompak oleh Tychonoff, jadi kompak lokal!).</p>
  <h4>Batas Cakupan</h4>
  <p>Kriteria penuh pewarisan produk kekompakan lokal dianalisis pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat perlu pada teorema produk kekompakan lokal Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap produk terhitung dari ruang kompak lokal (seperti ℝ^ℕ) tetap kompak lokal.</p>
  </details>
  <details>
  <summary><h3>D. Bidang dengan dua titik asal / ruang sisir / irisan tak tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menguji beberapa contoh tandingan topologi yang gagal kompak lokal hanya di titik-titik tertentu (tidak di setiap titik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji beberapa contoh tandingan topologi yang gagal kompak lokal hanya di titik-titik tertentu (tidak di setiap titik).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: subruang X = ((0, 1) × (0, 1)) ∪ {(0, 0)} di ℝ^2, dan karangan tak berhingga lingkaran (Hawaiian earring vs bouquet tak berhingga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada X = ((0, 1) × (0, 1)) ∪ {(0, 0)}, titik (0, 0) gagal kompak lokal sementara semua titik di (0, 1)^2 kompak lokal (Steen &amp; Seebach, 1978, #121).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa setiap lingkungan terbuka titik (0, 0) memuat segmen terbuka dekat sumbu tanpa batas tertutup di dalam X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji bunga tak berhingga (wedge sum countably many circles) di titik pusat p: lingkungan p tidak punya penutup kompak karena setiap lingkaran memberi barisan tanpa titik limit. Latihan: bedakan antara ruang gagal di satu titik dan gagal di setiap titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang grup fundamental Hawaiian earring (Topologi Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan bahwa kekompakan lokal adalah sifat lokal titik demi titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suatu ruang gagal kompak lokal hanya bila gagal di seluruh titiknya.</p>
  </details>
  <details>
  <summary><h3>E. Kegagalan kekompakan lokal pada ruang kuosien</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana proyeksi kuosien dari ruang kompak lokal ℝ dapat menghasilkan ruang ℝ / ℤ yang tidak kompak lokal di titik kelas [ℤ].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana proyeksi kuosien dari ruang kompak lokal ℝ dapat menghasilkan ruang ℝ / ℤ yang tidak kompak lokal di titik kelas [ℤ].</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi semua bilangan bulat ℤ menjadi satu titik p ∈ ℝ/ℤ; lingkungan terbuka p memuat tak berhingga ujung lepas dari masing-masing bilangan bulat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℝ/ℤ (dengan ℤ diruntuhkan ke satu titik p), pilih barisan x_n = n + 1/(2n) di setiap lingkungan terbuka p yang tidak memiliki subbarisan konvergen (Munkres, 2000, §22 &amp; §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih lingkungan terbuka U ∋ p; untuk tiap n ∈ ℤ, pra-peta π^{-1}(U) memuat (n - δ_n, n + δ_n). Pilih titik y_n ∈ (n, n + min(δ_n, 1/4)) yang tidak terakumulasi di p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa {y_n} tertutup diskret di ℝ/ℤ tetapi termuat di U, sehingga cl(U) tidak kompak. Latihan: bandingkan ini dengan ℝ/ℤ versi aksi translasi x ~ x+1 (yaitu S^1, yang justru kompak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencampurkan kuosien relasi ekivalensi ℤ diruntuhkan dengan kuosien grup ℝ/ℤ ≅ S^1.</p>
  <h4>Keterkaitan</h4>
  <p>Memperingatkan pembaca bahwa peta kuosien kontinu tidak selalu melestarikan kekompakan lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara ruang kuosien ℝ/ℤ (kelompok translasi = S^1) dan ruang ℝ/ℤ (himpunan ℤ diruntuhkan ke satu titik).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hubungan kekompakan lokal dengan kekompakan, σ-kompak, dan keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Memetakan hubungan kekompakan lokal dengan kekompakan global, kekompakan-σ, ruang Lindelöf, sifat Baire, dan kekompakan terhitung.</p>
  <details>
  <summary><h3>A. Kekompakan lokal versus σ-kompak</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ruang σ-kompak (gabungan terhitung himpunan kompak) dan menunjukkan keterkaitannya dengan exhaustion by compact sets pada ruang LCH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan ruang σ-kompak (gabungan terhitung himpunan kompak) dan menunjukkan keterkaitannya dengan exhaustion by compact sets pada ruang LCH.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi σ-kompak (X = ⋃_{n=1}^∞ K_n), exhaustion by compact sets (K_n ⊆ int(K_{n+1})), dan bukti LCH + σ-kompak ⇔ punya exhaustion.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X LCH: X σ-kompak ⇔ ∃ barisan kompak K_n dengan K_n ⊆ int(K_{n+1}) dan ⋃ K_n = X (Folland, 1999, §4.5; Willard, 1970, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari gabungan terhitung C_n kompak, bangun K_1 = C_1, lalu tutup K_n ∪ C_{n+1} oleh berhingga lingkungan terbuka pra-kompak untuk membentuk K_{n+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bangun exhaustion eksplisit untuk ℝ (K_n = [-n, n]) dan untuk (0, 1) (K_n = [1/(n+2), 1 - 1/(n+2)]). Latihan: berikan contoh ruang LCH yang tidak σ-kompak (ruang diskret tak terhitung atau [0, ω_1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori ukuran σ-hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat teknis utama pada pembangunan partisi kesatuan terhitung (Bab 6).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua ruang σ-kompak pasti kompak lokal (ℚ adalah gabungan terhitung titik-titik kompak, tapi gagal kompak lokal!).</p>
  </details>
  <details>
  <summary><h3>B. Kekompakan lokal dan sifat kedua-terhitung ⇒ σ-kompak &amp; Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap ruang LCH kedua-terhitung bersifat σ-kompak, Lindelöf, dan memiliki basis terhitung lingkungan terbuka pra-kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang LCH kedua-terhitung bersifat σ-kompak, Lindelöf, dan memiliki basis terhitung lingkungan terbuka pra-kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Penyaringan basis terhitung ℬ menjadi subbasis ℬ_0 = {B ∈ ℬ : cl(B) kompak}, pembuktian ℬ_0 masih basis, dan dekomposisi X = ⋃ cl(B_n).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X LCH dan kedua-terhitung ⇒ X σ-kompak, memiliki exhaustion, dan Lindelöf (Munkres, 2000, §30; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk x ∈ V terbuka, pakai Subbab 1.C untuk dapat U dengan cl(U) kompak ⊆ V, lalu pilih B ∈ ℬ dengan x ∈ B ⊆ U sehingga cl(B) ⊆ cl(U) kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada setiap manifold topologis (yang berdasarkan definisi adalah Hausdorff dan kedua-terhitung) untuk memperoleh exhaustion kompak otomatis! Latihan: periksa apakah σ-kompak ⇒ Lindelöf.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema parakompak penuh dan metrisasi dibahas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat lokal ke sifat global yang dipakai dalam integrasi dan partisi kesatuan manifold.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa ruang LCH Lindelöf (atau σ-kompak) belum tentu kedua-terhitung (misal X* untuk diskret tak terhitung sudah kompak sehingga Lindelöf).</p>
  </details>
  <details>
  <summary><h3>C. Kekompakan lokal dan Teorema Kategori Baire</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap ruang kompak lokal Hausdorff (LCH) adalah ruang Baire: irisan terhitung himpunan terbuka rapat tetap rapat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang kompak lokal Hausdorff (LCH) adalah ruang Baire: irisan terhitung himpunan terbuka rapat tetap rapat.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian himpunan tak di mana-mana rapat, ruang Baire, dan pembuktian memakai barisan terbuka pra-kompak bersarang cl(V_{n+1}) ⊆ V_n ∩ U_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang LCH adalah ruang Baire (Munkres, 2000, Teorema 48.2; Folland, 1999, §5.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diberikan U_n terbuka rapat dan W terbuka tak kosong, bangun induktif V_n tak kosong dengan cl(V_n) kompak ⊆ V_{n-1} ∩ U_n; oleh FIP, ⋂ cl(V_n) ≠ ∅ di dalam W ∩ ⋂ U_n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan sifat ini sebagai bukti cepat mengapa ℚ bukan ruang LCH (ℚ adalah gabungan terhitung tertutup tanpa interior {q_n}, melanggar Baire!). Latihan: apakah ruang Baire harus LCH? (tidak; ℝ \ ℚ ruang Baire).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Pemetaan Terbuka dan Banach-Steinhaus berada di Analisis Fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kemiripan struktural mendalam antara ruang LCH dan ruang metrik lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dari sifat Baire pada ruang LCH bahwa ruang tersebut pasti metrisabel lengkap.</p>
  </details>
  <details>
  <summary><h3>D. Kapan ruang kompak lokal menjadi kompak?</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi syarat tambahan yang mengangkat sifat kompak lokal menjadi kekompakan global (seperti Lindelöf + tak ada exhaustion tak terbatas, atau pseudokompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi syarat tambahan yang mengangkat sifat kompak lokal menjadi kekompakan global (seperti Lindelöf + tak ada exhaustion tak terbatas, atau pseudokompak).</p>
  <h4>Poin bahasan</h4>
  <p>Fakta: kompak lokal + kompak berurutan / kompak titik limit tidak selalu kompak tanpa syarat tambahan, tetapi kompak lokal + tertutup di kompak selalu kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X LCH dan setiap himpunan tertutup diskret di X berhingga, apakah X kompak? Tidak selalu, tetapi bila X Lindelöf maka ya (Engelking, 1989, §3.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan garis panjang / [0, ω_1) (kompak lokal dan kompak berurutan tapi tidak kompak!) dengan kasus σ-kompak di mana setiap barisan menuju ∞ harus terdeteksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa [0, ω_1) bersifat LCH sekaligus kompak berurutan, tetapi gagal kompak karena tidak Lindelöf! Latihan: tambahkan syarat Lindelöf dan buktikan setiap ruang LCH Lindelöf yang kompak berurutan pasti kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh klasifikasi kekompakan abstrak Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup celah miskonsepsi antara kompak lokal, kompak berurutan, dan kompak global.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kompak lokal ditambah kompak berurutan otomatis berarti kompak (gagal di [0, ω_1)!).</p>
  </details>
  <details>
  <summary><h3>E. Hubungan dengan keterhubungan lokal dan contoh ruang campuran</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kekompakan lokal dengan sifat lokal lain (keterhubungan lokal, keterhubungan lintasan lokal) untuk memperjelas kemandirian masing-masing sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kekompakan lokal dengan sifat lokal lain (keterhubungan lokal, keterhubungan lintasan lokal) untuk memperjelas kemandirian masing-masing sifat.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh terpisah: ruang Cantor (LCH tetapi tidak terhubung lokal), dan l^2 (terhubung lokal dan terhubung lintasan lokal tetapi tidak LCH).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua sifat 'kompak lokal' dan 'terhubung lokal' saling independen logis (Steen &amp; Seebach, 1978, Tabel Umum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 2×2 empat kombinasi ruang: (1) ℝ^n, (2) ruang Cantor {0, 1}^ℕ, (3) l^2, (4) ℚ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi keempat sel tabel: ℝ^n (ya/ya), {0, 1}^ℕ (ya/tidak), l^2 (tidak/ya), ℚ (tidak/tidak). Latihan: berikan contoh ruang tak terhubung lokal lain yang LCH selain Cantor (ℤ* atau sisir kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang definisi rinci keterhubungan lokal (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca tidak mencampurkan kata 'lokal' di berbagai sifat topologis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kekompakan lokal menjamin lingkungan terhubung atau sebaliknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Gagasan dan definisi partisi kesatuan</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan konsep partisi kesatuan kontinu sebagai alat penempelan informasi lokal menjadi fungsi global.</p>
  <details>
  <summary><h3>A. Tumpuan (support) suatu fungsi kontinu</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan tumpuan (support) supp(f) = cl({x ∈ X : f(x) ≠ 0}) dan ruang fungsi bertumpuan kompak C_c(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan tumpuan (support) supp(f) = cl({x ∈ X : f(x) ≠ 0}) dan ruang fungsi bertumpuan kompak C_c(X).</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan himpunan {f ≠ 0} dengan penutupnya supp(f); arti supp(f) ⊆ U (ketertutupan tumpuan wajib di dalam U) dan definisi C_c(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>supp(f) := cl_X({x ∈ X : f(x) ≠ 0}); f ∈ C_c(X) ⇔ f ∈ C(X, ℝ) dan supp(f) kompak (Folland, 1999, §4.5; Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung {x : f(x) ≠ 0} terlebih dahulu lalu ambil penutupnya; periksa apakah titik batas masuk dalam supp(f).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = max(0, 1 - |x|) di ℝ, {f ≠ 0} = (-1, 1) sedangkan supp(f) = [-1, 1] kompak sehingga f ∈ C_c(ℝ). Latihan: periksa apakah g(x) = e^{-x^2} berada di C_c(ℝ) (tidak, supp(g) = ℝ).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi atau fungsi uji C_c^∞ (Analisis Diferensial).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa wajib pada seluruh Bab 5-7 mengenai partisi kesatuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira supp(f) hanyalah himpunan tempat f(x) ≠ 0 tanpa mengambil penutupnya.</p>
  </details>
  <details>
  <summary><h3>B. Keluarga lokal berhingga (locally finite family)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan keluarga himpunan lokal berhingga yang memungkinkan penjumlahan tak berhingga fungsi kontinu tetap terdefinisi dan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan keluarga himpunan lokal berhingga yang memungkinkan penjumlahan tak berhingga fungsi kontinu tetap terdefinisi dan kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian lokal berhingga: setiap x ∈ X punya lingkungan terbuka W yang hanya memotong berhingga anggota keluarga {A_α}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>{A_α}_{α∈J} lokal berhingga ⇔ ∀x ∈ X, ∃W ∈ T_X dengan x ∈ W dan |{α ∈ J : W ∩ A_α ≠ ∅}| kurang dari ∞ (Munkres, 2000, §39; Willard, 1970, §20.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua sifat penting: (1) lokal berhingga ⇒ pointwise finite (tapi tidak sebaliknya), (2) penutup gabungan keluarga lokal berhingga sama dengan gabungan penutupnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, keluarga {[n, n+1] : n ∈ ℤ} lokal berhingga, sedangkan {(0, 1/n) : n ≥ 1} bukan lokal berhingga di titik 0 (meski pointwise finite!). Latihan: buktikan cl(⋃ A_α) = ⋃ cl(A_α) untuk keluarga lokal berhingga.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori penuh ruang parakompak berada di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat kekontinuan jumlah ∑ φ_α(x) dalam definisi partisi kesatuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan lokal berhingga dengan berhingga di setiap titik (pointwise finite).</p>
  </details>
  <details>
  <summary><h3>C. Definisi partisi kesatuan yang disubordinasikan pada penutup terbuka</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan partisi kesatuan {φ_α} yang disubordinasikan pada penutup terbuka {U_α} dalam dua varian: berhingga dan lokal berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan partisi kesatuan {φ_α} yang disubordinasikan pada penutup terbuka {U_α} dalam dua varian: berhingga dan lokal berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Empat aksioma partisi kesatuan: (1) 0 ≤ φ_α ≤ 1 kontinu, (2) supp(φ_α) ⊆ U_α, (3) {supp(φ_α)} lokal berhingga, (4) ∑_α φ_α(x) = 1 untuk semua x ∈ X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∑_{α∈J} φ_α(x) = 1 dengan φ_α ∈ C(X, [0, 1]), supp(φ_α) ⊆ U_α, dan {supp(φ_α)} lokal berhingga (Munkres, 2000, §36; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa mengapa kondisi (3) menjamin di sekitar tiap titik x hanya ada berhingga suku tak nol sehingga jumlah ∑ φ_α(x) berupa jumlah berhingga lokal dan pasti kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ dengan penutup U_n = (n - 1.1, n + 1.1) (n ∈ ℤ), fungsi tenda φ_n(x) = max(0, 1 - |x - n|) memiliki supp(φ_n) = [n - 1, n + 1] ⊆ U_n dan membentuk partisi kesatuan bertumpuan kompak! Latihan: cek nilai ∑_{n∈ℤ} φ_n(x) pada x = 2,3.</p>
  <h4>Batas Cakupan</h4>
  <p>Partisi kesatuan licin (C^∞) hanya disinggung sebagai catatan jembatan di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti definisi bagi konstruksi Bab 6 dan aplikasi Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa syarat supp(φ_α) ⊆ U_α dan hanya menuntut {φ_α ≠ 0} ⊆ U_α (lebih lemah).</p>
  </details>
  <details>
  <summary><h3>D. Fungsi bump (bump functions) via Lemma Urysohn lokal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan Lemma Urysohn versi lokal: pada ruang LCH, untuk kompak K ⊆ U terbuka, terdapat f ∈ C_c(X, [0, 1]) dengan f|_K = 1 dan supp(f) ⊆ U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan Lemma Urysohn versi lokal: pada ruang LCH, untuk kompak K ⊆ U terbuka, terdapat f ∈ C_c(X, [0, 1]) dengan f|_K = 1 dan supp(f) ⊆ U.</p>
  <h4>Poin bahasan</h4>
  <p>Pemakaian kompaktifikasi satu-titik X* (atau lingkungan terbuka pra-kompak V dengan K ⊆ V ⊆ cl(V) ⊆ U) dan Lemma Urysohn pada ruang kompak Hausdorff.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di ruang LCH, ∀K kompak ⊆ U terbuka, ∃f ∈ C_c(X, [0, 1]) dengan K ≺ f ≺ U (yaitu f = 1 di K dan supp(f) ⊆ U) (Folland, 1999, Lemma 4.32).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih V terbuka pra-kompak dengan K ⊆ V ⊆ cl(V) ⊆ U, terapkan Lemma Urysohn pada ruang normal kompak cl(V) untuk memisahkan K dan cl(V) \ V, lalu perpanjang dengan 0 di luar cl(V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, untuk K = [0, 1] dan U = (-1, 2), bangun fungsi trapesium kontinu bernilai 1 di [0, 1], turun linier ke 0 pada [-1/2, 0] dan [1, 3/2], dan 0 di luar itu. Latihan: pastikan supp(f) = [-1/2, 3/2] ⊆ U.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap Lemma Urysohn abstrak berada pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan bahan baku utama untuk membangun setiap fungsi φ_α pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mendefinisikan f = 0 di luar U tanpa mengecilkan V sehingga perpanjangan 0 gagal kontinu di batas ∂U.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan partisi kesatuan kontinu vs licin (C^∞)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas kesamaan peran namun perbedaan bahan baku (fungsi Urysohn vs fungsi bump eksponensial e^{-1/t}) antara topologi dan geometri diferensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas kesamaan peran namun perbedaan bahan baku (fungsi Urysohn vs fungsi bump eksponensial e^{-1/t}) antara topologi dan geometri diferensial.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat topologis hanya membutuhkan kekontinuan (C^0) tanpa turunan; manifold diferensial menambahkan syarat turunan dari semua orde (C^∞).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ψ(t) = exp(-1/t) untuk t > 0 dan 0 untuk t ≤ 0 memungkinkan bump C^∞ yang analog dengan Lemma Urysohn lokal (Folland, 1999, §8.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sifat analitik dan sifat tumpuan kompak pada fungsi tenda C^0 versus fungsi bump C^∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa pada ℝ, fungsi tenda φ(x) = max(0, 1 - |x|) gagal terdiferensialkan di x = -1, 0, 1 tetapi tetap sempurna untuk partisi kesatuan topologis. Latihan: apakah setiap partisi kesatuan C^∞ otomatis C^0?</p>
  <h4>Batas Cakupan</h4>
  <p>Konstruksi penuh bump C^∞ dibahas pada cabang Geometri/Manifold Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pembaca dari analisis/topologi ke kursus manifold diferensial.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira partisi kesatuan kontinu saja gagal untuk menempelkan fungsi kontinu lokal atau metrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Menyusun partisi kesatuan pada ruang kompak dan ruang LCH</h2></summary>
<p><strong>Catatan:</strong> Membuktikan keberadaan partisi kesatuan berhingga pada ruang kompak serta partisi kesatuan terhitung lokal berhingga pada ruang LCH σ-kompak.</p>
  <details>
  <summary><h3>A. Partisi kesatuan berhingga pada ruang kompak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keberadaan partisi kesatuan {φ_1, ..., φ_n} bertumpuan kompak yang disubordinasikan pada sembarang penutup terbuka berhingga {U_1, ..., U_n} dari ruang kompak Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keberadaan partisi kesatuan {φ_1, ..., φ_n} bertumpuan kompak yang disubordinasikan pada sembarang penutup terbuka berhingga {U_1, ..., U_n} dari ruang kompak Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Penyusutan penutup (shrinking lemma), pembangunan fungsi Urysohn ψ_i dengan ψ_i = 1 di cl(V_i) dan supp(ψ_i) ⊆ U_i, lalu normalisasi φ_i = ψ_i / ∑ ψ_j.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>φ_i(x) = ψ_i(x) / ∑_{j=1}^n ψ_j(x) terdefinisi baik dan kontinu karena ∑_{j=1}^n ψ_j(x) ≥ 1 untuk semua x ∈ X (Munkres, 2000, Teorema 36.1; Folland, 1999, Teorema 4.33).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah 1: untuk tiap x, pilih V_x terbuka dengan cl(V_x) ⊆ U_{i(x)}. Langkah 2: ekstrak subpenutup berhingga dan gabungkan ke V_i sehingga cl(V_i) ⊆ U_i. Langkah 3: pakai Urysohn untuk ψ_i. Langkah 4: bagi dengan jumlah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada X = [0, 1] dengan penutup U_1 = [0, 0.7) dan U_2 = (0.3, 1]. Latihan: periksa apakah penyebut ψ_1(x) + ψ_2(x) pernah bernilai 0 pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang bukti normalitas ruang kompak Hausdorff (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan utama bagi versi kompak dalam ruang LCH (Subbab B).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyusutkan U_i menjadi V_i sebelum memanggil Lemma Urysohn, sehingga ∑ ψ_j bisa bernilai 0 di titik tertentu.</p>
  </details>
  <details>
  <summary><h3>B. Partisi kesatuan untuk himpunan kompak K di dalam ruang LCH</h3></summary>
  <p><strong>Catatan:</strong> Memperumum hasil Subbab A untuk menutupi himpunan kompak K ⊆ X di ruang LCH dengan fungsi-fungsi bertumpuan kompak φ_i ∈ C_c(X).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperumum hasil Subbab A untuk menutupi himpunan kompak K ⊆ X di ruang LCH dengan fungsi-fungsi bertumpuan kompak φ_i ∈ C_c(X).</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan kompak K ⊆ ⋃_{i=1}^n U_i di ruang LCH ⇒ terdapat φ_1, ..., φ_n ∈ C_c(X, [0, 1]) dengan supp(φ_i) ⊆ U_i, ∑ φ_i ≤ 1 di X, dan ∑ φ_i = 1 di K.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk K ⊆ ⋃_{i=1}^n U_i di X LCH, tutup K oleh terbuka relatif kompak V_i dengan cl(V_i) ⊆ U_i dan pilih ψ_i ∈ C_c(X, [0, 1]) dengan ψ_i = 1 pada cl(V_i) dan supp(ψ_i) ⊆ U_i (Folland, 1999, Teorema 4.33).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan metode produk Folland: φ_1 = ψ_1 dan φ_i = ψ_i ∏_{j=1}^{i-1} (1 - ψ_j) untuk i ≥ 2. Karena setiap x ∈ K berada di minimal satu V_k sehingga ψ_k(x) = 1, berlaku ∏_{i=1}^n (1 - ψ_i(x)) = 0 pada K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi bahwa metode produk ψ_1 + ψ_2(1-ψ_1) + ... + ψ_n ∏_{j<n}(1-ψ_j) = 1 - ∏_{i=1}^n (1 - ψ_i) selalu bernilai 1 di K dan ≥ 0 di semua X dengan supp(φ_i) ⊆ supp(ψ_i) ⊆ U_i! Latihan: cek rumus ini untuk n = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Menghindari pembagian oleh nol di luar K secara otomatis!</p>
  <h4>Keterkaitan</h4>
  <p>Trik aljabar 1 - ∏(1 - ψ_i) adalah salah satu teknik paling bersih dalam analisis.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi ψ_i dengan ∑ ψ_j pada seluruh X tanpa menjaga penyebut tetap positif di luar K.</p>
  </details>
  <details>
  <summary><h3>C. Penyusunan partisi kesatuan terhitung pada ruang LCH σ-kompak</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap ruang LCH yang σ-kompak (khususnya setiap ruang LCH kedua-terhitung dan manifold) memiliki partisi kesatuan lokal berhingga bertumpuan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang LCH yang σ-kompak (khususnya setiap ruang LCH kedua-terhitung dan manifold) memiliki partisi kesatuan lokal berhingga bertumpuan kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Exhaustion by compact sets K_1 ⊆ int(K_2) ⊆ K_2 ⊆ ..., dekomposisi cincin kompak A_n = K_n \ int(K_{n-1}), dan penempatan tumpuan di cincin terbuka W_n = int(K_{n+1}) \ K_{n-2}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada exhaustion kompak K_n, setiap cincin kompak A_n = K_n \ int(K_{n-1}) tertutup dan termuat di terbuka W_n = int(K_{n+1}) \ K_{n-2} (Folland, 1999, §4.5; Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap n, potong penutup terbuka {U_α} dengan W_n, ambil berhingga fungsi bump ψ_{n, j} ∈ C_c(W_n) yang jumlahnya positif pada A_n, lalu normalisasi seluruh keluarga global ∑_{n, j} ψ_{n, j}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lacak mengapa pada titik x ∈ int(K_m), hanya suku dari n ≤ m + 1 yang mungkin tak nol sehingga keluarga {supp(ψ_{n,j})} otomatis lokal berhingga! Latihan: gambarkan posisi A_3 dan W_3 pada ℝ dengan K_n = [-n, n].</p>
  <h4>Batas Cakupan</h4>
  <p>Partisi kesatuan pada ruang parakompak non-LCH dirujuk ke Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan alat konstruksi utama bagi aplikasi pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan celah K_{n-2} pada definisi W_n sehingga setiap titik hanya dijamin bebas dari suku jauh pada jarak indeks ≥ 2.</p>
  </details>
  <details>
  <summary><h3>D. Normalisasi global dan verifikasi sifat lokal berhingga</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi dengan ketat dua hal terakhir pada konstruksi Subbab C: (1) jumlah global ∑ ψ_{n,j}(x) selalu positif dan kontinu, (2) pembagian menjaga supp(φ) = supp(ψ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi dengan ketat dua hal terakhir pada konstruksi Subbab C: (1) jumlah global ∑ ψ_{n,j}(x) selalu positif dan kontinu, (2) pembagian menjaga supp(φ) = supp(ψ).</p>
  <h4>Poin bahasan</h4>
  <p>Bukti kekontinuan jumlah lokal berhingga, ketidaksamaan ∑ ψ_{n,j}(x) > 0 untuk setiap x ∈ X, dan kesetaraan supp(ψ / S) = supp(ψ) untuk S > 0 kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika S(x) = ∑_k ψ_k(x) > 0 di mana-mana dan {supp(ψ_k)} lokal berhingga, maka φ_k = ψ_k / S kontinu dan ∑_k φ_k = 1 (Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sembarang x ∈ X, cari lingkungan terbuka V yang hanya memotong berhingga tumpuan supp(ψ_k); di V, S adalah jumlah berhingga fungsi kontinu yang positif sehingga 1/S kontinu di V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa karena S(x) > 0 untuk semua x, himpunan {x : φ_k(x) ≠ 0} tepat sama dengan {x : ψ_k(x) ≠ 0} sehingga penutupnya pun identik. Latihan: periksa apakah supp(φ_k) tetap kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi cincin kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan bukti ketat teorema keberadaan partisi kesatuan pada ruang LCH σ-kompak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat jumlah tak berhingga fungsi kontinu selalu kontinu tanpa memeriksa lokal berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Contoh numerik eksplisit partisi kesatuan pada garis real ℝ</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara eksplisit rumus fungsi tenda periodik pada ℝ dan memeriksa seluruh empat aksioma partisi kesatuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung secara eksplisit rumus fungsi tenda periodik pada ℝ dan memeriksa seluruh empat aksioma partisi kesatuan.</p>
  <h4>Poin bahasan</h4>
  <p>Penutup terbuka U_n = (n - 1.1, n + 1.1) (n ∈ ℤ) dan keluarga fungsi φ_n(x) = max(0, 1 - |x - n|).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk x ∈ [k, k+1], hanya φ_k(x) = k + 1 - x dan φ_{k+1}(x) = x - k yang tak nol; jumlahnya tepat 1 (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan setiap aksioma satu per satu: rentang φ_n(x) ∈ [0, 1], inklusi tumpuan ketat supp(φ_n) = [n - 1, n + 1] ⊆ U_n = (n - 1.1, n + 1.1), sifat lokal berhingga, serta jumlah total 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi pada x = 3.25: φ_3(3.25) = 0.75, φ_4(3.25) = 0.25, semua φ_n lain bernilai 0, jumlah = 1.00. Latihan: tuliskan himpunan terbuka W sekitar x = 3 yang hanya memotong berhingga tumpuan.</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh ini juga menjadi pola langsung bagi contoh manifold 1-dimensi S^1.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi ketajaman praktis untuk membedakan (n-1, n+1) dari [n-1, n+1] pada syarat supp(φ_n) ⊆ U_n.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan penutup U_n = (n-1, n+1) untuk fungsi tenda bertumpuan [n-1, n+1] (melanggar syarat inklusi ketat supp ⊆ U!).</p>
  </details>
  <details>
  <summary><h3>F. Partisi kesatuan pada ruang metrik umum</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan hasil penyusutan penutup lokal berhingga dengan keberadaan partisi kesatuan kontinu pada sebarang ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan hasil penyusutan penutup lokal berhingga dengan keberadaan partisi kesatuan kontinu pada sebarang ruang metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap penutup terbuka {U_α} pada ruang metrik (X, d) memiliki partisi kesatuan kontinu {φ_α} yang tersubordinasi kepadanya dan memiliki penyangga lokal berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan sifat parakompak ruang metrik (Teorema Stone), ambil penyempurnaan terbuka lokal berhingga {V_α} dengan cl(V_α) ⊆ U_α, lalu definisikan f_α(x) = d(x, X \ V_α) dan φ_α(x) = f_α(x) / ∑_β f_β(x) (Munkres, 2000, Teorema 41.7; Engelking, 1989, Teorema 5.1.9).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa setiap x memiliki lingkungan terbuka W yang hanya memotong berhingga V_β, sehingga penyebut ∑_β f_β(x) adalah jumlah berhingga fungsi kontinu yang bernilai positif tegas di x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ dengan penutup terbuka U_n = (n - 1.5, n + 1.5) dan penyusutan V_n = (n - 1, n + 1) sehingga cl(V_n) ⊆ U_n, konstruksi jarak f_n(x) = d(x, ℝ \ V_n) menghasilkan fungsi tenda f_n(x) = max(0, 1 - |x - n|) dengan supp(φ_n) = [n - 1, n + 1] ⊆ U_n. Latihan: verifikasi ∑_n φ_n(x) = 1 untuk seluruh x ∈ ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Stone secara umum maupun metrisasi penuh ruang parakompak (Topologi Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan antara konstruksi partisi kesatuan di LCH σ-kompak (Bab 6-7) dan kasus ruang metrik non-kompak lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memastikan penyebut ∑_β f_β(x) benar-benar kontinu dengan memverifikasi sifat lokal berhingga sebelum membagi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemakaian partisi kesatuan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan partisi kesatuan untuk menempelkan data lokal menjadi global: teorema benam manifold kompak, kerapatan fungsi, perluasan lokal, dan integral/metrik.</p>
  <details>
  <summary><h3>A. Menempelkan fungsi kontinu lokal menjadi fungsi global</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mekanisme umum membentuk rata-rata berbobot f(x) = ∑_α φ_α(x) f_α(x) untuk membangun fungsi global dari fungsi-fungsi yang hanya terdefinisi lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mekanisme umum membentuk rata-rata berbobot f(x) = ∑_α φ_α(x) f_α(x) untuk membangun fungsi global dari fungsi-fungsi yang hanya terdefinisi lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus rata-rata berbobot pada domain U_α, perpanjangan φ_α f_α dengan 0 di luar supp(φ_α), dan pelestarian sifat konveks (positif, batas atas/bawah).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(x) = ∑_α φ_α(x) f_α(x) kontinu global karena supp(φ_α) ⊆ U_α dan {supp(φ_α)} lokal berhingga (Munkres, 2000, §36; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap α, definisikan g_α(x) = φ_α(x) f_α(x) di U_α dan 0 di X \ supp(φ_α); cek kekontinuan g_α dengan Lemma Penempelan pada dua terbuka U_α dan X \ supp(φ_α).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika setiap f_α memenuhi f_α(x) > 0 pada U_α, buktikan bahwa f(x) = ∑ φ_α(x) f_α(x) > 0 untuk semua x ∈ X! Latihan: apakah sifat 'f_α injektif' terpelihara saat dijumlahkan?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut f_α cocok di daerah tumpang tindih (berbeda dari penempelan Lemma Pasting!).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola kerja bagi seluruh Subbab B-E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahgunakan φ_α f_α di luar U_α tanpa memakai ketertutupan supp(φ_α) ⊆ U_α untuk menjamin kekontinuan di perbatasan.</p>
  </details>
  <details>
  <summary><h3>B. Benam manifold topologis kompak ke dalam ruang Euclidean ℝ^N</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema klasik Munkres (§36): setiap manifold topologis kompak berdimensi m dapat dibenamkan ke dalam ruang Euclidean ℝ^N untuk suatu N berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema klasik Munkres (§36): setiap manifold topologis kompak berdimensi m dapat dibenamkan ke dalam ruang Euclidean ℝ^N untuk suatu N berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Atlas berhingga {(U_i, h_i)}_{i=1}^k dengan h_i: U_i → ℝ^m benam, partisi kesatuan {φ_i}, dan konstruksi peta F(x) = (φ_1(x), ..., φ_k(x), φ_1(x)h_1(x), ..., φ_k(x)h_k(x)) ∈ ℝ^{k + km}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F: M → ℝ^{k(m+1)} adalah kontinu, injektif, dan dari ruang kompak ke ruang Hausdorff sehingga merupakan benam topologis (Munkres, 2000, Teorema 36.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan injektivitas F(x) = F(y): pilih i sehingga φ_i(x) > 0; maka φ_i(y) = φ_i(x) > 0 sehingga x, y ∈ U_i, lalu bagi koordinat φ_i(x)h_i(x) = φ_i(y)h_i(y) untuk memperoleh h_i(x) = h_i(y) dan x = y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung dimensi target N = k(m + 1) untuk lingkaran S^1 yang ditutupi 2 peta stereografik (k = 2, m = 1 ⇒ N = 4). Latihan: mengapa bukti ini sangat sederhana dibanding Teorema Benam Whitney?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas benam diferensial Whitney (yang butuh N = 2m).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi paling spektakuler dari partisi kesatuan dalam buku pengantar topologi.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan koordinat skalar φ_i(x) itu sendiri ke dalam F(x); tanpanya, pembuktian injektivitas gagal total!</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi lokal fungsi kontinu oleh fungsi sederhana/polinomial</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana partisi kesatuan memungkinkan membangun aproksimasi seragam global dari aproksimasi lokal pada himpunan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana partisi kesatuan memungkinkan membangun aproksimasi seragam global dari aproksimasi lokal pada himpunan kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Jika |f(x) - g_i(x)| < ε pada U_i, maka global g(x) = ∑ φ_i(x) g_i(x) memenuhi |f(x) - g(x)| < ε pada seluruh X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|f(x) - ∑_i φ_i(x) g_i(x)| = |∑_i φ_i(x)(f(x) - g_i(x))| ≤ ∑_i φ_i(x) |f(x) - g_i(x)| kurang dari ε (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta ∑ φ_i(x) = 1 untuk menulis f(x) = ∑ φ_i(x) f(x), lalu terapkan ketidaksamaan segitiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan metode ini untuk mengaproksimasi fungsi kontinu f pada [0, 1] dengan fungsi piecewise-linear melalui partisi kesatuan tenda. Latihan: periksa apakah aproksimasi tetap dalam rentang [m, M] bila setiap g_i berada di [m, M].</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Stone-Weierstrass penuh tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan partisi kesatuan dalam analisis numerik dan teori aproksimasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa setiap suku φ_i(x)(f(x) - g_i(x)) bernilai 0 di luar U_i sehingga ketidaksamaan hanya perlu dicek pada U_i.</p>
  </details>
  <details>
  <summary><h3>D. Membangun fungsi pemisah global dan metrik Riemannian (sketsa)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara menempelkan hasil kali dalam lokal pada ruang tangen manifold menjadi satu metrik global positif definit melalui partisi kesatuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan cara menempelkan hasil kali dalam lokal pada ruang tangen manifold menjadi satu metrik global positif definit melalui partisi kesatuan.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat konveks ruang matriks/bentuk bilinear simetris positif definit; jumlah g = ∑ φ_α g_α tetap positif definit di setiap titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika g_α(v, v) > 0 untuk semua v ≠ 0 di U_α, maka ∑ φ_α(x) g_α(v, v) > 0 karena φ_α ≥ 0 dan ada minimal satu α dengan φ_α(x) > 0 (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketiga aksioma hasil kali dalam (bilinearity, simetri, positif definit) untuk g = ∑ φ_α g_α pada satu titik x tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada bola S^2, tunjukkan bagaimana metrik standar dari dua peta stereografik dapat ditempelkan menjadi satu metrik global positif definit tanpa harus memakai metrik terinduksi dari ℝ^3. Latihan: mengapa 'invers matriks' tidak bisa ditempelkan langsung dengan rata-rata?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian geometri Riemannian (geodesik, kelengkungan) berada di Geometri Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan mengapa sifat 'positif definit' selalu selamat di bawah partisi kesatuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menempelkan sifat yang tidak konveks (seperti ortogonalitas atau determinan = 1) dengan partisi kesatuan.</p>
  </details>
  <details>
  <summary><h3>E. Membangun fungsi peluruh global dan pembuktian Lemma Urysohn lokal berantai</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana partisi kesatuan menyederhanakan definisi fungsi kontinu f: X → [0, ∞) yang menuju ∞ di luar setiap kompak (fungsi exhaustion).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana partisi kesatuan menyederhanakan definisi fungsi kontinu f: X → [0, ∞) yang menuju ∞ di luar setiap kompak (fungsi exhaustion).</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi f(x) = ∑_{n=1}^∞ n φ_n(x) pada exhaustion kompak K_n sehingga untuk setiap R > 0, sublevel {x : f(x) ≤ R} kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan supp(φ_n) ⊆ W_n = int(K_{n+1}) \ K_{n-2}, untuk x ∉ K_m berlaku semua φ_n(x) = 0 bagi n kurang dari m - 1, sehingga f(x) ≥ m - 1 (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi kekontinuan f (lokal berhingga), lalu buktikan {x : f(x) ≤ R} tertutup dan termuat di kompak K_M (untuk M > R + 1), sehingga kompak!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ, dengan partisi kesatuan tenda φ_n (n ∈ ℤ), bangun fungsi f(x) = ∑ |n| φ_n(x) dan cek f(x) ≈ |x| -> ∞ saat |x| -> ∞. Latihan: periksa apakah {x ∈ ℝ : f(x) ≤ 5} kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi Morse atau topologi diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke pemetaan proper pada Bab 8 (fungsi f: X → [0, ∞) ini adalah contoh peta proper!).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(x) = ∑ n φ_n(x) gagal terdefinisi di x karena jumlah tak berhingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Gagasan dan definisi pemetaan proper</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan pemetaan proper (sempurna/tertutup dengan serat kompak) dan menguji berbagai formulasi standarnya.</p>
  <details>
  <summary><h3>A. Definisi analitik pemetaan proper (pra-peta kompak)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pemetaan proper secara klasik sebagai peta kontinu f: X → Y di mana pra-peta f^{-1}(K) selalu kompak untuk setiap K ⊆ Y kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan pemetaan proper secara klasik sebagai peta kontinu f: X → Y di mana pra-peta f^{-1}(K) selalu kompak untuk setiap K ⊆ Y kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi f: X → Y proper, makna geometris 'tidak ada titik yang lolos ke tak hingga saat citranya tetap di dalam kompak', dan syarat kekontinuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y (kontinu) disebut proper (versi kompak) ⇔ ∀K ⊆ Y kompak, f^{-1}(K) kompak di X (Folland, 1999, §4.5; Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sembarang K ⊆ Y kompak, hitung f^{-1}(K), lalu periksa kekompakan f^{-1}(K) di ruang asal X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan f(x) = x^2 dari ℝ ke ℝ proper (pra-peta [-M, M] adalah [-√M, √M] kompak), sedangkan f(x) = e^x dari ℝ ke ℝ tidak proper (pra-peta [0, 1] adalah (-∞, 0]). Latihan: cek apakah f(x) = sin(x) proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan dengan definisi Bourbaki (closed + compact fibers) dianalisis khusus pada Subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi konsep pusat bagi Bab 8, 9, dan 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap f kontinu dan memetakan himpunan kompak ke kompak otomatis proper (itu berlaku untuk SEMUA peta kontinu!).</p>
  </details>
  <details>
  <summary><h3>B. Definisi topologis (Bourbaki): peta tertutup dengan serat kompak</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan definisi topologis murni pemetaan proper (sering disebut perfect map) sebagai peta kontinu surjektif/umum yang tertutup dan memiliki serat f^{-1}(y) kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan definisi topologis murni pemetaan proper (sering disebut perfect map) sebagai peta kontinu surjektif/umum yang tertutup dan memiliki serat f^{-1}(y) kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian serat (fiber) f^{-1}({y}), peta tertutup (f(F) tertutup ∀F tertutup), dan hubungan kedua definisi (proper kompak vs proper Bourbaki).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f disebut perfect / proper Bourbaki ⇔ f kontinu, tertutup, dan ∀y ∈ Y, f^{-1}({y}) kompak (Engelking, 1989, Teorema 3.7.2; Willard, 1970, §20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan segera bahwa setiap peta proper Bourbaki memenuhi definisi kompak: bila K kompak di Y, tutup f^{-1}(K) dan pakai argumen penutup berhingga memakai keterbukaan Y \ f(X \ U).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa jika X Hausdorff dan Y adalah ruang kompak lokal Hausdorff (LCH), maka kedua definisi proper (pra-peta kompak ⇔ tertutup dengan serat kompak) tepat ekuivalen! Latihan: periksa serat dari f(x) = x^2 pada y = 4 dan y = -1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan f surjektif kecuali disebutkan eksplisit.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan perbedaan terminologi antara buku analisis (Folland/Lee) dan buku topologi umum (Engelking/Willard).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f kontinu dengan semua serat kompak saja sudah cukup menjamin proper (contoh tandingan: f(x) = e^x punya serat ≤ 1 titik tapi tidak proper!).</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan proper sebagai perluasan kontinu ke kompaktifikasi satu-titik</h3></summary>
  <p><strong>Catatan:</strong> Mengingat kembali dan memperdalam karakterisasi pemetaan proper antar ruang LCH lewat perluasan f*: X* → Y* dengan f*(∞_X) = ∞_Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengingat kembali dan memperdalam karakterisasi pemetaan proper antar ruang LCH lewat perluasan f*: X* → Y* dengan f*(∞_X) = ∞_Y.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: untuk X, Y ruang LCH, f: X → Y kontinu proper ⇔ perluasan f*(∞_X) = ∞_Y kontinu pada kompaktifikasi satu-titik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f proper ⇔ ∀K ⊆ Y kompak, X* \ f^{-1}(K) = (f*)^{-1}(Y* \ K) terbuka di X* (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung kedua arah definisi kekontinuan f* pada titik ∞_X memakai basis lingkungan terbuka Y* \ K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ℝ → ℝ, tunjukkan f(x) = x^3 - x proper sehingga f*: S^1 → S^1 kontinu, sedangkan f(x) = arctan(x) tidak proper karena x -> +∞ tidak menuju ∞_Y. Latihan: uji fungsi rasional p(z)/q(z) pada ℂ dengan deg(p) > deg(q).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang seluruh konstruksi topologi Alexandroff X* (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan erat teori kekompakan lokal di Buku 14 dengan teori kompaktifikasi di Buku 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap f: X → Y kontinu dengan f(x) -> ∞ hanya di +∞ (bukan di -∞) sudah proper.</p>
  </details>
  <details>
  <summary><h3>D. Karakterisasi barisan pada ruang metrik (norm-coercive)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kriteria praktis pemetaan proper f: ℝ^n → ℝ^m melalui perilaku norma ||f(x)|| saat ||x|| -> ∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan kriteria praktis pemetaan proper f: ℝ^n → ℝ^m melalui perilaku norma ||f(x)|| saat ||x|| -> ∞.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria koersif: f: ℝ^n → ℝ^m kontinu proper ⇔ (||x_k|| -> ∞ ⇒ ||f(x_k)|| -> ∞) ⇔ tidak ada barisan tak terbatas dengan citra terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X = ℝ^n, Y = ℝ^m: f proper ⇔ lim_{||x||->∞} ||f(x)|| = ∞ (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Teorema Heine-Borel di ℝ^n dan ℝ^m: f^{-1}(K) selalu tertutup; ia kompak tepat bila selalu terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa f(x, y) = x^2 + y^2 dari ℝ^2 ke ℝ proper karena ||(x, y)||^2 -> ∞ saat ||(x, y)|| -> ∞, sedangkan g(x, y) = x^2 - y^2 tidak proper (lihat barisan (n, n)). Latihan: periksa apakah f(x, y) = (x, xy) proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila domain dan kodomain memiliki sifat Heine-Borel (dimensi berhingga / LCH metrik tertentu).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat pengujian tercepat untuk soal latihan pemetaan proper di ruang Euclidean.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai syarat ||f(x)|| -> ∞ pada ruang yang memiliki bola tertutup tak kompak seperti l^2.</p>
  </details>
  <details>
  <summary><h3>E. Contoh non-proper klasik dan klasifikasi penyebab kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis tiga penyebab utama sebuah peta kontinu gagal bersifat proper: (1) domain terlalu besar (serat tak kompak), (2) kabur ke ∞ tanpa citra kabur, (3) kehilangan titik batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis tiga penyebab utama sebuah peta kontinu gagal bersifat proper: (1) domain terlalu besar (serat tak kompak), (2) kabur ke ∞ tanpa citra kabur, (3) kehilangan titik batas.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga contoh khas: proyeksi π_1: ℝ^2 → ℝ (serat ℝ tak kompak), f(x) = e^{-x^2} (citra tetap di [0,1] saat x -> ∞), dan inklusi (0, 1) ↪ [0, 1] (citra [0, 1] kompak tetapi pra-petanya (0, 1) tidak kompak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan salah satu dari sifat (a) tertutup, (b) serat kompak, atau (c) koersif langsung menggagalkan sifat proper (Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Klasifikasikan lima fungsi kontinu standar ke dalam ketiga kategori kegagalan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Inklusi i: (0, 1) ↪ ℝ memiliki serat ≤ 1 titik tetapi gagal proper karena i^{-1}([0, 1]) = (0, 1) tidak kompak (kategori 3: citra tak tertutup). Latihan: klasifikasikan f(x) = cos(x) di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat terbuka/tertutup pemetaan holomorfik kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menajamkan intuisi sebelum masuk ke sifat aljabar dan pewarisan pemetaan proper di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua inklusi subruang i: A ↪ X bersifat proper (faktanya i proper ⇔ A tertutup di X!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sifat-sifat pemetaan proper</h2></summary>
<p><strong>Catatan:</strong> Membuktikan sifat aljabar, stabilitas komposisi, pelestarian sifat kompak dan kompak lokal, serta teorema pemetaan tertutup bagi peta proper.</p>
  <details>
  <summary><h3>A. Peta kontinu dari ruang kompak ke ruang Hausdorff selalu proper</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema dasar bahwa setiap peta kontinu f: X → Y dengan X kompak dan Y Hausdorff otomatis bersifat proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema dasar bahwa setiap peta kontinu f: X → Y dengan X kompak dan Y Hausdorff otomatis bersifat proper.</p>
  <h4>Poin bahasan</h4>
  <p>Kepadatan/ketertutupan kompak K di Y Hausdorff ⇒ f^{-1}(K) tertutup di X kompak ⇒ f^{-1}(K) kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X kompak, Y Hausdorff, f kontinu ⇒ f proper (Munkres, 2000, §26; Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk K ⊆ Y kompak, pakai ketertutupan K di Y Hausdorff, kekontinuan f memberi f^{-1}(K) tertutup di X, lalu subhimpunan tertutup ruang kompak selalu kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada semua kurva kontinu γ: [0, 1] → ℝ^n untuk menyimpulkan seluruhnya proper! Latihan: berikan contoh peta kontinu dari ruang kompak X ke ruang tak Hausdorff Y yang tidak proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian ketertutupan himpunan kompak di Hausdorff (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kelas pertama pemetaan proper yang paling sering dijumpai.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat Y Hausdorff ketika menyimpulkan f^{-1}(K) tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Komposisi, pembatasan, dan inklusi subruang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa komposisi dua peta proper tetap proper, inklusi A ↪ X proper tepat bila A tertutup, dan pembatasan ke pra-peta jenuh tetap proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa komposisi dua peta proper tetap proper, inklusi A ↪ X proper tepat bila A tertutup, dan pembatasan ke pra-peta jenuh tetap proper.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus (g ∘ f)^{-1}(K) = f^{-1}(g^{-1}(K)), karakterisasi inklusi tertutup i: A ↪ X, dan pembatasan f|_{f^{-1}(B)}: f^{-1}(B) → B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y dan g: Y → Z proper, maka g ∘ f: X → Z proper; inklusi i: A ↪ X proper ⇔ A tertutup di X (bila X Hausdorff) (Engelking, 1989, §3.7.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek (g ∘ f)^{-1}(K) = f^{-1}(g^{-1}(K)) kompak dalam dua langkah langsung; untuk inklusi tertutup, gunakan i^{-1}(K) = A ∩ K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa bahwa jika f: ℝ → ℝ proper (misal f(x) = x^2) dan g(y) = y^3 + y proper, maka (g ∘ f)(x) = x^6 + x^2 proper. Latihan: apakah jika g ∘ f proper maka f dan g masing-masing wajib proper? (cek f: injektif dan g surjektif!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat pullback pada kategori ruang topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin himpunan pemetaan proper membentuk suatu kategori yang tertutup terhadap komposisi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembatasan peta proper f|_A: A → Y ke sembarang subruang A selalu proper (gagal bila A terbuka tak tertutup!).</p>
  </details>
  <details>
  <summary><h3>C. Pelestarian ketertutupan oleh peta proper ke ruang LCH</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f: X → Y proper (versi kompak) dan Y adalah ruang LCH, maka f adalah peta tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika f: X → Y proper (versi kompak) dan Y adalah ruang LCH, maka f adalah peta tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuktian lokal: untuk membuktikan f(F) tertutup di Y, cukup membuktikan f(F) ∩ K tertutup di K untuk setiap lingkungan kompak K di Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika Y LCH (atau kompakly generated), maka H tertutup di Y ⇔ H ∩ K tertutup di K ∀K ⊆ Y kompak (Folland, 1999, Proposisi 4.35; Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil titik y ∈ cl(f(F)) dan lingkungan kompak K ∋ y; tunjukkan f(F) ∩ K = f(F ∩ f^{-1}(K)) kompak sehingga tertutup di K Hausdorff, lalu simpulkan y ∈ f(F).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan sifat ini untuk langsung menyimpulkan bahwa setiap peta kontinu proper bijektif f: X → Y (dengan Y LCH) adalah homeomorfisme! Latihan: bandingkan ini dengan teorema homeomorfisme kompak-ke-Hausdorff.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ruang compactly generated (k-spaces) secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting yang membuktikan ekuivalensi dua definisi proper pada Bab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira untuk membuktikan f(F) tertutup diperlukan X kompak; cukup f proper dan Y kompak lokal Hausdorff.</p>
  </details>
  <details>
  <summary><h3>D. Pemetaan proper dan homeomorfisme lokal / covering map berderajat berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan indah antara pemetaan proper dan pemetaan penutup (covering map) berderajat berhingga serta kriteria Hadamard global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis hubungan indah antara pemetaan proper dan pemetaan penutup (covering map) berderajat berhingga serta kriteria Hadamard global.</p>
  <h4>Poin bahasan</h4>
  <p>Fakta: setiap peta penutup surjektif proper f: X → Y memiliki serat berhingga (karena serat adalah himpunan diskret sekaligus kompak).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y adalah homeomorfisme lokal proper dan Y terhubung (LCH), maka f adalah peta penutup berlembar berhingga (Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi mengapa setiap serat f^{-1}(y) diskret (dari homeomorfisme lokal) dan kompak (dari proper), sehingga wajib berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa p(z) = z^k (k ≥ 1) dari ℂ \ {0} ke ℂ \ {0} adalah peta penutup berderajat k sekaligus proper. Latihan: mengapa peta eksponensial exp: ℂ → ℂ \ {0} bukan proper? (seratnya tak berhingga 2πiℤ).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema monodromi dan lifting penuh dibahas di Topologi Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa analisis kompleks sangat menyukai pemetaan holomorfik proper.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua peta penutup (covering map) otomatis proper (gagal pada exp dan proyeksi ℝ → S^1).</p>
  </details>
  <details>
  <summary><h3>E. Pewarisan sifat kekompakan lokal dan Hausdorff di bawah peta proper surjektif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa citra ruang LCH oleh peta proper surjektif f: X → Y (dengan sifat Bourbaki/tertutup) tetap bersifat kompak lokal (dan mempertahankan σ-kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa citra ruang LCH oleh peta proper surjektif f: X → Y (dengan sifat Bourbaki/tertutup) tetap bersifat kompak lokal (dan mempertahankan σ-kompak).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk y ∈ Y, tutup serat kompak f^{-1}(y) oleh berhingga lingkungan terbuka pra-kompak W_i di X, bentuk W = ⋃ W_i, lalu pakai sifat tertutup f untuk menemukan V terbuka di Y dengan y ∈ V dan f^{-1}(V) ⊆ W.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan V = Y \ f(X \ W) terbuka memuat y, diperoleh V ⊆ f(cl(W)) yang kompak di Y (Engelking, 1989, Teorema 3.7.20-21; Willard, 1970, §20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tiga langkah: (1) tutup serat kompak dengan terbuka pra-kompak W, (2) bangun V = Y \ f(X \ W) terbuka, (3) simpulkan y ∈ V ⊆ f(cl(W)) kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi juga bahwa sifat σ-kompak langsung diwariskan oleh sembarang peta kontinu surjektif (termasuk peta proper). Latihan: mengapa sifat Hausdorff Y bisa gagal bila kita hanya tahu f tertutup tanpa serat kompak?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian lengkap pelestarian metrisabilitas (Teorema Hanai-Morita-Stone) hanya dicatat sebagai pengayaan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka langsung bahasan pewarisan sifat pada Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sembarang peta kontinu terbuka atau tertutup selalu mempertahankan kekompakan lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pewarisan kekompakan lokal pada subruang dan produk</h2></summary>
<p><strong>Catatan:</strong> Menentukan secara tepat kapan subruang dan ruang produk mempertahankan sifat kekompakan lokal.</p>
  <details>
  <summary><h3>A. Subruang tertutup dari ruang kompak lokal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap subruang tertutup F dari ruang kompak lokal X tetap bersifat kompak lokal (tanpa perlu Hausdorff).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap subruang tertutup F dari ruang kompak lokal X tetap bersifat kompak lokal (tanpa perlu Hausdorff).</p>
  <h4>Poin bahasan</h4>
  <p>Jika x ∈ U ⊆ K dengan U terbuka dan K kompak di X, maka x ∈ U ∩ F ⊆ K ∩ F dengan U ∩ F terbuka relatif dan K ∩ F tertutup di kompak K sehingga kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F tertutup di X kompak lokal ⇒ F kompak lokal (Munkres, 2000, §29; Willard, 1970, §18.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa K ∩ F tertutup relatif dalam K sehingga otomatis kompak, lalu cek U ∩ F terbuka relatif dalam F.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa bola n-dimensi S^n ⊆ ℝ^{n+1} dan grup SL_n(ℝ) = det^{-1}({1}) ⊆ M_n(ℝ) kompak lokal karena tertutup di ruang Euclidean. Latihan: mengapa garis lurus di ℝ^2 kompak lokal?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengasumsikan X Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.D (subruang terbuka).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira hanya subruang terbuka saja yang mewarisi kekompakan lokal.</p>
  </details>
  <details>
  <summary><h3>B. Subruang lokal tertutup (irisan terbuka dan tertutup) di ruang LCH</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema karakterisasi subruang pada ruang LCH: A ⊆ X kompak lokal ⇔ A adalah subruang lokal tertutup (A = U ∩ F).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema karakterisasi subruang pada ruang LCH: A ⊆ X kompak lokal ⇔ A adalah subruang lokal tertutup (A = U ∩ F).</p>
  <h4>Poin bahasan</h4>
  <p>Definisi himpunan lokal tertutup (terbuka di dalam penutupnya cl(A), ekuivalen irisan terbuka dan tertutup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk X LCH dan A ⊆ X: A kompak lokal ⇔ A lokal tertutup di X (A = U ∩ cl(A) untuk suatu U terbuka di X) (Engelking, 1989, Teorema 3.3.9; Willard, 1970, §18.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇐): gabungan Subbab 2.D (terbuka) dan 10.A (tertutup). Arah (⇒): untuk tiap a ∈ A, ambil lingkungan terbuka W_a di X sehingga cl_A(W_a ∩ A) kompak di A (sehingga tertutup di X); maka A terbuka di cl_X(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa selang setengah terbuka [0, 1) kompak lokal di ℝ karena [0, 1) = (-1, 1) ∩ [0, ∞) (lokal tertutup!), sedangkan ℚ tidak lokal tertutup di ℝ. Latihan: buktikan bahwa himpunan Cantor C lokal tertutup di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila X bukan ruang Hausdorff.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tuntas semua subruang LCH dari ℝ^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena [0, 1) tidak terbuka maupun tertutup di ℝ maka ia tidak kompak lokal.</p>
  </details>
  <details>
  <summary><h3>C. Produk berhingga ruang kompak lokal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa produk berhingga X_1 × ... × X_n dari ruang kompak lokal tetap bersifat kompak lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa produk berhingga X_1 × ... × X_n dari ruang kompak lokal tetap bersifat kompak lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x = (x_1, ..., x_n), pilih x_i ∈ U_i ⊆ K_i; maka x ∈ ∏ U_i ⊆ ∏ K_i dengan ∏ K_i kompak oleh induksi produk berhingga (Buku 13).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X_1, ..., X_n kompak lokal ⇒ ∏_{i=1}^n X_i kompak lokal (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keterbukaan ∏ U_i di topologi produk dan kekompakan ∏ K_i di ruang produk berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa silinder S^1 × ℝ dan ruang konfigurasi ℝ^n × T^m kompak lokal. Latihan: periksa konversnya (jika ∏_{i=1}^n X_i tak kosong dan kompak lokal, apakah tiap X_i kompak lokal?).</p>
  <h4>Batas Cakupan</h4>
  <p>Produk tak berhingga dianalisis khusus pada Subbab D.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan membangun manifold produk M × N.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat kompak lokal tidak diwariskan oleh produk berhingga karena gagal pada produk tak berhingga.</p>
  </details>
  <details>
  <summary><h3>D. Syarat perlu dan cukup kekompakan lokal pada produk sembarang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema karakterisasi penuh kekompakan lokal untuk produk Kartesius sembarang Π_{α∈J} X_α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema karakterisasi penuh kekompakan lokal untuk produk Kartesius sembarang Π_{α∈J} X_α.</p>
  <h4>Poin bahasan</h4>
  <p>Produk tak kosong Π_{α∈J} X_α kompak lokal ⇔ setiap X_α kompak lokal DAN semua kecuali berhingga faktor X_α kompak!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Π_{α∈J} X_α ≠ ∅ kompak lokal ⇔ (∀α, X_α kompak lokal) ∧ (|{α : X_α tidak kompak}| kurang dari ∞) (Munkres, 2000, Teorema 29.2/latihan; Willard, 1970, Teorema 18.6).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Arah (⇒): proyeksi π_α terbuka &amp; kontinu memberi setiap X_α kompak lokal, dan untuk suatu basis B ⊆ K kompak, semua kecuali berhingga α memenuhi π_α(B) = X_α sehingga X_α kompak. Arah (⇐): pakai Tychonoff untuk faktor-faktor kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa ℝ^3 × [0, 1]^ℕ kompak lokal (hanya 3 faktor tak kompak), sedangkan ℝ^ℕ × [0, 1] tidak kompak lokal. Latihan: periksa apakah ℤ × {0, 1}^ℝ kompak lokal (ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian Teorema Tychonoff (Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tajam perbedaan perilaku pewarisan produk antara kompak (Tychonoff) dan kompak lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira produk tak terhitung ruang kompak lokal kompak seperti {0, 1}^ℝ gagal kompak lokal (faktanya ia kompak!).</p>
  </details>
  <details>
  <summary><h3>E. Pewarisan di bawah peta terbuka kontinu (dan bukan sembarang peta kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa citra ruang kompak lokal oleh peta kontinu terbuka surjektif tetap kompak lokal, serta mengingat contoh tandingan peta kuosien ℝ/ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa citra ruang kompak lokal oleh peta kontinu terbuka surjektif tetap kompak lokal, serta mengingat contoh tandingan peta kuosien ℝ/ℤ.</p>
  <h4>Poin bahasan</h4>
  <p>Jika f: X → Y kontinu, terbuka, dan surjektif, dan X kompak lokal, maka Y kompak lokal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y = f(x), pilih x ∈ U ⊆ K kompak di X; maka y ∈ f(U) ⊆ f(K) dengan f(U) terbuka dan f(K) kompak di Y (Munkres, 2000, §29; Willard, 1970, §18.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi langsung keterbukaan f(U) (sifat peta terbuka) dan kekompakan f(K) (sifat peta kontinu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan untuk membuktikan bahwa ruang grup kuosien G/H selalu kompak lokal jika G grup topologis kompak lokal (proyeksi π: G → G/H terbuka!). Latihan: mengapa argumen ini gagal pada ℝ/ℤ (ℤ diruntuhkan ke 1 titik)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke teori grup Lie penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9.E (peta proper surjektif) dengan kriteria peta terbuka surjektif.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap citra kontinu surjektif dari ruang kompak lokal pasti kompak lokal (contoh tandingan: ℝ → ℝ/ℤ).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel sifat ruang kompak lokal dan perbandingan sistematis</h2></summary>
<p><strong>Catatan:</strong> Menyusun rujukan ringkas lintas contoh ruang untuk membandingkan kekompakan lokal, Hausdorff, σ-kompak, kedua-terhitung, dan metrisabilitas.</p>
  <details>
  <summary><h3>A. Matriks sifat ruang-ruang baku</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan sepuluh ruang baku (ℝ^n, S^n, (0,1), ℚ, ℝ\ℚ, ℤ, ℝ_diskret, l^2, [0, ω_1), ℝ^ℕ) terhadap enam sifat kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan sepuluh ruang baku (ℝ^n, S^n, (0,1), ℚ, ℝ\ℚ, ℤ, ℝ_diskret, l^2, [0, ω_1), ℝ^ℕ) terhadap enam sifat kunci.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom perbandingan: Kompak?, Kompak lokal?, Hausdorff?, σ-kompak?, Kedua-terhitung?, Metrisabel?.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh sel tabel mengikuti teorema resmi di Munkres (2000, §29-30) dan Steen &amp; Seebach (1978, Tabel Umum).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi dan verifikasi tiap baris dengan satu alasan singkat dari bab sebelumnya (misal l^2 gagal LCH karena Riesz; [0, ω_1) LCH tapi gagal σ-kompak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji baris ℝ_diskret: tidak kompak, ya LCH, ya Hausdorff, tidak σ-kompak, tidak kedua-terhitung, ya metrisabel (metrik diskret). Latihan: tentukan ruang mana di antara sepuluh itu yang LCH tetapi tidak metrisabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum sifat yang dibahas di Buku 12-14.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lembar rujukan cepat sebelum memasuki latihan Bab 13-14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan σ-kompak dengan kedua-terhitung pada ruang LCH.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan operasi topologis pada sifat kompak lokal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tabel ya/tidak untuk operasi: subruang terbuka, subruang tertutup, subruang sembarang, produk berhingga, produk tak berhingga, kuosien kontinu, peta terbuka kontinu, dan peta proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum tabel ya/tidak untuk operasi: subruang terbuka, subruang tertutup, subruang sembarang, produk berhingga, produk tak berhingga, kuosien kontinu, peta terbuka kontinu, dan peta proper.</p>
  <h4>Poin bahasan</h4>
  <p>Delapan operasi dasar beserta contoh tandingan satu baris untuk setiap operasi yang bertanda 'tidak'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan pewarisan selaras dengan Willard (1970, §18.4) dan Engelking (1989, §3.3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan operasi menjadi 'selalu mewarisi', 'mewarisi dengan syarat tambahan', dan 'gagal secara umum'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tandingan untuk subruang sembarang: ℚ ⊆ ℝ. Contoh tandingan untuk produk tak berhingga: ℝ^ℕ. Latihan: sebutkan syarat tepat agar produk tak berhingga mewarisi kekompakan lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan operasi limit invers umum di luar contoh khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu pembaca menghafal perilaku struktural kekompakan lokal dalam sekali pandang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat kompak lokal diwariskan oleh sembarang subruang seperti sifat Hausdorff.</p>
  </details>
  <details>
  <summary><h3>C. Diagram implikasi antar sifat kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan panah implikasi antara kompak, σ-kompak, LCH, kedua-terhitung, Lindelöf, dan Baire beserta contoh tandingan panah balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan panah implikasi antara kompak, σ-kompak, LCH, kedua-terhitung, Lindelöf, dan Baire beserta contoh tandingan panah balik.</p>
  <h4>Poin bahasan</h4>
  <p>Implikasi sah: kompak ⇒ LCH, kompak ⇒ σ-kompak, LCH + kedua-terhitung ⇒ σ-kompak ⇒ Lindelöf, LCH ⇒ Baire, LCH ⇒ T_3½.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh panah implikasi dibuktikan pada Bab 1, 2, 4, dan 10 (Folland, 1999, §4.5; Munkres, 2000, §29-30).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tiap panah satu per satu dan lampirkan tepat satu contoh tandingan bagi panah kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh tandingan σ-kompak ⇏ LCH adalah ℚ; contoh tandingan LCH ⇏ σ-kompak adalah ℝ_diskret atau [0, ω_1). Latihan: verifikasi bahwa kompaktifikasi satu-titik (ℝ_diskret)* adalah contoh tandingan LCH + σ-kompak ⇏ kedua-terhitung karena kompak (sehingga LCH dan σ-kompak) tetapi memuat subruang diskret tak terhitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan sifat parakompak (milik Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan peta konsep logis sebelum beralih ke analisis kesalahan umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan panah LCH ⇒ T_3½ sebagai LCH ⇒ T_4.</p>
  </details>
  <details>
  <summary><h3>D. Kapan ruang LCH bersifat normal (T_4)?</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi syarat tambahan (seperti σ-kompak atau kedua-terhitung) yang mengangkat ruang LCH menjadi normal (T_4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi syarat tambahan (seperti σ-kompak atau kedua-terhitung) yang mengangkat ruang LCH menjadi normal (T_4).</p>
  <h4>Poin bahasan</h4>
  <p>Fakta: setiap ruang LCH kedua-terhitung bersifat reguler + Lindelöf sehingga otomatis normal (Teorema Tychonoff/Munkres §32).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X LCH + σ-kompak ⇒ X reguler + Lindelöf ⇒ X normal (T_4) (Munkres, 2000, Teorema 32.1; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai implikasi: LCH ⇒ reguler (Bab 1.D), σ-kompak ⇒ Lindelöf, dan reguler + Lindelöf ⇒ normal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa papan Tychonoff adalah ruang LCH (karena subruang terbuka dari [0, ω_1] × [0, ω]!) yang gagal normal karena tidak σ-kompak. Latihan: periksa apakah semua manifold topologis bersifat normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti rinci reguler + Lindelöf ⇒ normal berada pada Buku 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara jelas kapan ruang LCH juga menikmati Teorema Tietze dan normalitas penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap papan Tychonoff gagal kompak lokal karena gagal normal.</p>
  </details>
  <details>
  <summary><h3>E. Tabel perbandingan definisi pemetaan proper di berbagai buku teks</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan terminologi antara proper (Folland/Lee), perfect (Engelking/Munkres), dan quasi-proper pada literatur matematika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan perbedaan terminologi antara proper (Folland/Lee), perfect (Engelking/Munkres), dan quasi-proper pada literatur matematika.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan tabel tiga kolom: Folland (pra-peta kompak), Bourbaki/Engelking (tertutup + serat kompak), dan Lee (kontinu pra-peta kompak antar LCH).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kategori ruang LCH, definisi Folland/Lee dan definisi Bourbaki/Engelking tepat ekuivalen (Engelking, 1989, Teorema 3.7.2; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan perilaku ketiga definisi tersebut pada ruang non-Hausdorff dan non-LCH.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji peta f: {a} → {a, b} dengan topologi indiskrit pada kodomain: pra-peta {b} kosong (kompak), pra-peta {a, b} = {a} (kompak), apakah f tertutup? (tidak, {a} tidak tertutup di indiskrit!). Latihan: mengapa para penulis analisis memilih definisi pra-peta kompak?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemetaan proper dalam geometri aljabar (skema).</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan pembaca dari salah tafsir ketika membaca dua buku teks berbeda sekaligus.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan istilah 'proper' dan 'closed map' selalu sinonim tanpa memeriksa syarat serat kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum kekompakan lokal, partisi kesatuan, dan pemetaan proper</h2></summary>
<p><strong>Catatan:</strong> Mengkatalogkan dan memperbaiki kesalahan pembuktian paling umum pada seluruh materi Buku 14.</p>
  <details>
  <summary><h3>A. Kesalahan: mengira lingkungan terbuka U harus kompak</h3></summary>
  <p><strong>Catatan:</strong> Membedah kekeliruan membaca definisi x ∈ U ⊆ K sebagai 'U sendiri kompak' lalu memberikan perbaikan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah kekeliruan membaca definisi x ∈ U ⊆ K sebagai 'U sendiri kompak' lalu memberikan perbaikan presisi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan U terbuka kompak (sangat jarang di ruang terhubung seperti ℝ^n) vs U terbuka dengan penutup cl(U) kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℝ^n yang terhubung, satu-satunya himpunan terbuka sekaligus kompak hanyalah ∅ (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri contoh U = (0, 1) dan K = [0, 1] di ℝ, lalu tunjukkan bagaimana definisi yang benar selalu memakai dua himpunan (U dan K).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Koreksi kalimat salah: 'ℝ kompak lokal karena setiap titik punya selang terbuka kompak.' Perbaikan: 'karena setiap titik punya selang terbuka (x-1, x+1) yang termuat di selang tertutup kompak [x-1, x+1].' Latihan: sebutkan satu ruang tak terhubung di mana tiap titik punya lingkungan terbuka kompak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang dasar keterhubungan (Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan paling awal saat siswa pertama kali mempelajari Buku 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan clopen selalu diperlukan untuk kekompakan lokal.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan: mengabaikan syarat supp(φ_α) ⊆ U_α pada partisi kesatuan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menuntut {φ_α ≠ 0} ⊆ U_α tidak cukup ketika hendak menempelkan fungsi kontinu f_α yang hanya terdefinisi di U_α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa menuntut {φ_α ≠ 0} ⊆ U_α tidak cukup ketika hendak menempelkan fungsi kontinu f_α yang hanya terdefinisi di U_α.</p>
  <h4>Poin bahasan</h4>
  <p>Perilaku batas ∂U_α ketika f_α meledak menuju ∞ (seperti f_α(x) = 1/x pada U_α = (0, 2)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penempelan φ_α f_α dengan 0 di luar U_α dijamin kontinu oleh Lemma Penempelan hanya bila cl({φ_α ≠ 0}) = supp(φ_α) ⊆ U_α (Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan secara eksplisit contoh gagal ketika φ(x) = x pada (0, 1), f(x) = 1/x pada (0, 1), sehingga φ(x) f(x) = 1 tidak bisa diperpanjang dengan 0 di x = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ganti φ dengan fungsi yang bernilai 0 pada seluruh [0, 1/4] sehingga supp(φ) ⊆ [1/4, 1] ⊆ (0, 2); maka perpanjangan 0 kontinu sempurna di x = 0! Latihan: periksa apakah fungsi tenda Bab 6.E aman untuk U_n = (n-1, n+1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi atau fungsi Sobolev.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat disiplin penulisan syarat tumpuan pada seluruh bukti Bab 6-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan terbuka {φ_α ≠ 0} ⊆ U_α sudah menjamin fungsi hasil kali kontinu di batas U_α.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan: menyamakan lokal berhingga dengan berhingga di setiap titik</h3></summary>
  <p><strong>Catatan:</strong> Memberikan contoh tandingan tajam bahwa jumlah fungsi kontinu yang hanya berhingga suku tak nol di tiap titik bisa gagal kontinu!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh tandingan tajam bahwa jumlah fungsi kontinu yang hanya berhingga suku tak nol di tiap titik bisa gagal kontinu!</p>
  <h4>Poin bahasan</h4>
  <p>Contoh tandingan keluarga U_n = (1/(n+1), 1/n) di ℝ dengan fungsi tenda φ_n beramplitudo 1 di tiap U_n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah S(x) = ∑_{n=1}^∞ φ_n(x) bernilai 0 di x = 0 namun mencapai nilai 1 pada titik tengah tiap selang (1/(n+1), 1/n) sehingga diskontinu di 0 (Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa di x = 0 tidak ada suku yang tak nol (pointwise finite!), namun setiap lingkungan (-δ, δ) memotong tak terhingga banyak supp(φ_n) (gagal lokal berhingga!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung S(0) = 0 sementara untuk x_n = (1/(n+1) + 1/n)/2 -> 0 berlaku S(x_n) = 1. Latihan: modifikasi fungsi di tiap selang atau buktikan mengapa lokal berhingga menyelamatkan kekontinuan di 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang teori deret fungsi seragam (Analisis Real).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara visual alasan teknis aksioma lokal berhingga pada partisi kesatuan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat 'untuk setiap x hanya berhingga α dengan φ_α(x) ≠ 0' sudah cukup menjamin ∑ φ_α kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan: mengira semua peta kontinu dari kompak atau semua inklusi bersifat proper</h3></summary>
  <p><strong>Catatan:</strong> Membedah dua kekeliruan pemetaan proper: (1) mengabaikan kodomain Hausdorff, (2) menganggap setiap inklusi subruang A ↪ X bersifat proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah dua kekeliruan pemetaan proper: (1) mengabaikan kodomain Hausdorff, (2) menganggap setiap inklusi subruang A ↪ X bersifat proper.</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi i: (0, 1) ↪ ℝ gagal proper karena (0, 1) tidak tertutup; peta id: [0, 1] → [0, 1]_indiskrit gagal proper (versi Bourbaki: tidak tertutup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inklusi i: A ↪ X (X Hausdorff) proper ⇔ A tertutup di X (Folland, 1999, §4.5; Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap klaim salah, bangun satu himpunan kompak K di kodomain yang pra-petanya gagal kompak di domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ambil K = [0, 1] di ℝ untuk inklusi i: (0, 1) ↪ ℝ; diperoleh i^{-1}([0, 1]) = (0, 1) yang tidak kompak! Latihan: periksa apakah inklusi i: ℤ ↪ ℝ bersifat proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang semua sifat aljabar Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan ketepatan uji pemetaan proper pada soal-soal latihan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peta injektif kontinu selalu proper.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan: mengabaikan syarat 'lokal berhingga' atau 'Hausdorff' pada produk/kuosien</h3></summary>
  <p><strong>Catatan:</strong> Meninjau kesalahan umum mengasumsikan semua produk dan kuosien dari ruang LCH tetap LCH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meninjau kesalahan umum mengasumsikan semua produk dan kuosien dari ruang LCH tetap LCH.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap contoh tandingan: ℝ^ℕ (gagal karena tak berhingga faktor tak kompak), l^2 (dimensi tak berhingga), dan ℝ/ℤ (ℤ diruntuhkan ke 1 titik).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh contoh tandingan sesuai dengan Munkres (2000, §29) dan Steen &amp; Seebach (1978).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun format 'Klaim salah -> Contoh tandingan -> Perbaikan tepat' untuk ketiga jebakan ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji klaim: 'Hasil kali tak berhingga dari ruang LCH tidak pernah LCH.' Perbaikan: salah! Produk tak berhingga ruang kompak (seperti {0, 1}^ℝ atau [0, 1]^ℕ) tetap kompak sehingga LCH. Latihan: sebutkan syarat penuh agar produk tak berhingga LCH.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan topik baru di luar cakupan Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian kesalahan umum sebelum masuk ke dua bab latihan terstruktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafal aturan umum tanpa mengecek pengecualian ruang kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan terstruktur kekompakan lokal</h2></summary>
<p><strong>Catatan:</strong> Menyediakan paket latihan bertahap dari verifikasi dasar, pembuktian, hingga contoh tandingan untuk kekompakan lokal dan exhaustion kompak.</p>
  <details>
  <summary><h3>A. Latihan verifikasi kekompakan lokal pada ruang konkret</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan mengidentifikasi secara cepat apakah delapan ruang konkret bersifat kompak lokal atau tidak beserta buktinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan mengidentifikasi secara cepat apakah delapan ruang konkret bersifat kompak lokal atau tidak beserta buktinya.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang uji: ℝ^2 \ {0}, ℚ, ℤ, ruang Cantor {0, 1}^ℕ, S^1 × ℝ, l^2, {(x, y) : xy = 1}, dan {0} ∪ {1/n : n ≥ 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap putusan wajib mencantumkan pasangan U terbuka dan K kompak (jika ya) atau kontradiksi penutup kompak (jika tidak) (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan tiap butir memakai strategi tiga baris: (1) klaim ya/tidak, (2) rujuk sifat pewarisan atau contoh langsung, (3) tulis verifikasi singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terselesaikan: {(x, y) : xy = 1} tertutup di ℝ^2 yang LCH sehingga langsung LCH (Subbab 10.A). Latihan: selesaikan ketujuh ruang lainnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meminta pembuktian metrisasi (Buku 18).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih kecepatan diagnosis sebelum soal pembuktian abstrak di Subbab B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjawab 'tidak kompak lokal' untuk ℝ^2 \ {0} hanya karena tidak kompak.</p>
  </details>
  <details>
  <summary><h3>B. Latihan pembuktian sifat basis dan pewarisan</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyusunan bukti formal untuk tiga sifat utama: basis lingkungan kompak relatif, subruang tertutup, dan produk berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih penyusunan bukti formal untuk tiga sifat utama: basis lingkungan kompak relatif, subruang tertutup, dan produk berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal bukti standar: (1) jika X LCH dan K ⊆ U terbuka kompak, ada V terbuka dengan K ⊆ V ⊆ cl(V) ⊆ U dan cl(V) kompak; (2) A tertutup di LCH ⇒ A LCH; (3) jika X × Y LCH tak kosong ⇒ X dan Y LCH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh soal bersumber dari kerangka teorema Munkres (2000, §29) dan Folland (1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk soal (1), tutup K oleh berhingga lingkungan terbuka pra-kompak V_i yang penutupnya termuat di U, lalu ambil V = ⋃ V_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi soal (3): proyeksi π_X dan π_Y terbuka kontinu surjektif sehingga langsung menerapkan Subbab 10.E! Latihan: tulis bukti lengkap soal (1) tanpa melompati verifikasi kekompakan cl(V).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi Urysohn lokal (Bab 5.D).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan penguasaan teknik pengkerutan lingkungan terbuka.</p>
  <h4>Kesalahan umum</h4>
  <p>Pada soal (1), lupa bahwa gabungan tak berhingga penutup kompak belum tentu kompak (wajib ekstrak subpenutup berhingga untuk K!).</p>
  </details>
  <details>
  <summary><h3>C. Latihan konstruksi exhaustion by compact sets</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembangunan barisan kompak K_1 ⊆ int(K_2) ⊆ K_2 ⊆ ... yang menghabiskan ruang LCH kedua-terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pembangunan barisan kompak K_1 ⊆ int(K_2) ⊆ K_2 ⊆ ... yang menghabiskan ruang LCH kedua-terhitung.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga ruang sasaran: (1) ℝ^n \ {0}, (2) selang terbuka (a, b), (3) bidang berlubang ℝ^2 \ ℤ^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat exhaustion: setiap K_n kompak, K_n ⊆ int(K_{n+1}), dan ⋃_{n=1}^∞ K_n = X (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rumus eksplisit K_n dengan parameter n, buktikan ketiga syarat, dan uji bahwa setiap kompak C ⊆ X termuat di suatu K_N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ℝ^n \ {0}, ambil K_n = {x ∈ ℝ^n : 1/n ≤ ||x|| ≤ n}. Cek K_n kompak (tertutup dan terbatas di ℝ^n) dan K_n ⊆ {1/(n+1) < ||x|| < n+1} = int(K_{n+1}). Latihan: tulis rumus K_n untuk (0, ∞) × (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan bahasa jarak manifold Riemannian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung sebelum menyusun partisi kesatuan di atas ruang berlubang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis K_n ⊆ K_{n+1} tanpa syarat ketat K_n ⊆ int(K_{n+1}).</p>
  </details>
  <details>
  <summary><h3>D. Latihan contoh tandingan dan analisis 'jika dan hanya jika'</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketajaman menemukan contoh tandingan bagi konvers yang salah pada teorema-teorema kekompakan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketajaman menemukan contoh tandingan bagi konvers yang salah pada teorema-teorema kekompakan lokal.</p>
  <h4>Poin bahasan</h4>
  <p>Empat pernyataan salah: (1) σ-kompak ⇒ LCH, (2) LCH ⇒ normal, (3) LCH + kompak berurutan ⇒ kompak, (4) kuosien LCH ⇒ LCH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keempat contoh tandingan telah diuji pada Bab 3, 4, dan 11 (Steen &amp; Seebach, 1978, #28, #42, #82).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan tiap pernyataan salah dengan tepat satu ruang tandingan beserta penjelasan dua kalimat mengapa ia menggugurkan klaim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pernyataan (1): ℚ σ-kompak (gabungan titik) namun gagal LCH. Latihan: lengkapi (2), (3), dan (4) tanpa melihat kembali Bab 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meminta konstruksi ruang baru yang tak ada di literatur.</p>
  <h4>Keterkaitan</h4>
  <p>Menumbuhkan kebiasaan kritis memeriksa hipotesis setiap teorema.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan contoh tandingan untuk LCH vs kompak global.</p>
  </details>
  <details>
  <summary><h3>E. Latihan singkat partisi kesatuan eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembangunan rumus fungsi tenda/trapesium eksplisit untuk partisi kesatuan di atas [0, 1], S^1, dan (0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pembangunan rumus fungsi tenda/trapesium eksplisit untuk partisi kesatuan di atas [0, 1], S^1, dan (0, 1).</p>
  <h4>Poin bahasan</h4>
  <p>Penutup dua terbuka [0, 2/3) dan (1/3, 1] pada [0, 1]; penutup tiga busur terbuka pada S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua fungsi φ_i wajib kontinu, bernilai di [0, 1], supp(φ_i) ⊆ U_i, dan ∑ φ_i = 1 (Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan selang tengah tempat fungsi transisi linier turun dari 1 ke 0 agar supp(φ_i) tertutup ketat di dalam U_i.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada [0, 1] dengan U_1 = [0, 2/3) dan U_2 = (1/3, 1], definisikan φ_1(x) = 1 di [0, 0.4], turun linier ke 0 di [0.4, 0.6], dan 0 di [0.6, 1]; lalu φ_2(x) = 1 - φ_1(x). Cek supp(φ_1) = [0, 0.6] ⊆ U_1 dan supp(φ_2) = [0.4, 1] ⊆ U_2! Latihan: lakukan hal sama untuk penutup 3 selang terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut rumus C^∞.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan pembaca terampil memverifikasi inklusi ketat supp(φ_i) ⊆ U_i.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat transisi langsung di [1/3, 2/3] sehingga titik batas 2/3 ikut masuk ke supp(φ_1) yang dilarang!</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan terstruktur pemetaan proper</h2></summary>
<p><strong>Catatan:</strong> Menyediakan latihan bertahap untuk menguji, membuktikan, dan mengklasifikasikan sifat pemetaan proper pada ℝ^n dan ruang abstrak.</p>
  <details>
  <summary><h3>A. Latihan uji proper pada fungsi real dan multivariabel</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah delapan fungsi kontinu antar ruang Euclidean bersifat proper atau tidak menggunakan kriteria pra-peta kompak atau koersif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah delapan fungsi kontinu antar ruang Euclidean bersifat proper atau tidak menggunakan kriteria pra-peta kompak atau koersif.</p>
  <h4>Poin bahasan</h4>
  <p>Fungsi uji: x^3 - x, x^2 e^{-x^2}, (x, y) ↦ x^2 + y^2, (x, y) ↦ x^2 - y^2, (x, y) ↦ (x, xy), (x, y) ↦ (x^2 + y^2, x), e^x, dan p(z) = z^k (k ≥ 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f: ℝ^n → ℝ^m kontinu, f proper ⇔ ||x_k|| -> ∞ ⇒ ||f(x_k)|| -> ∞ (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika diduga proper, buktikan ||f(x)|| -> ∞ memakai ketidaksamaan eksplisit; jika diduga tidak proper, bangun satu barisan tak terbatas (x_k) dengan f(x_k) terbatas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh 1: (x, y) ↦ x^2 + y^2 proper karena ||(x, y)||^2 -> ∞. Contoh 2: (x, y) ↦ (x, xy) tidak proper (ambil (1/k, k) yang tak terbatas tetapi citranya (1/k, 1) -> (0, 1)). Latihan: selesaikan enam fungsi sisanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melibatkan fungsi meromorfik dengan kutub di luar ℝ^n.</p>
  <h4>Keterkaitan</h4>
  <p>Mengasah intuisi praktis uji koersif.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira (x, y) ↦ (x, xy) proper karena injektif pada daerah x ≠ 0.</p>
  </details>
  <details>
  <summary><h3>B. Latihan sifat komposisi dan pembatalan pemetaan proper</h3></summary>
  <p><strong>Catatan:</strong> Menguji sifat aljabar komposisi g ∘ f untuk dua peta kontinu f: X → Y dan g: Y → Z antar ruang LCH.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji sifat aljabar komposisi g ∘ f untuk dua peta kontinu f: X → Y dan g: Y → Z antar ruang LCH.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal: (1) jika g ∘ f proper dan g injektif kontinu, apakah f proper? (2) jika g ∘ f proper dan f surjektif kontinu, apakah g proper? (3) berikan contoh g ∘ f proper dengan g tidak proper, serta jelaskan mengapa pada ruang Hausdorff peta f tidak mungkin gagal proper jika g ∘ f proper.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis memakai identitas f^{-1}(K) ⊆ (g ∘ f)^{-1}(g(K)) dan g^{-1}(K) = f((g ∘ f)^{-1}(K)) (Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk (1), perhatikan bahwa f^{-1}(K) adalah subhimpunan tertutup dari (g ∘ f)^{-1}(g(K)) yang kompak! Untuk (2), gunakan f((g ∘ f)^{-1}(K)) = g^{-1}(K) yang kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (3): f: ℝ → ℝ^2 dengan f(x) = (x, 0) (proper, karena inklusi tertutup) dan g: ℝ^2 → ℝ dengan g(x, y) = x (tidak proper, karena g^{-1}({0}) = {0} × ℝ tak kompak), sedangkan g ∘ f = id_ℝ proper. Pada ruang Hausdorff, f^{-1}(K) tertutup di dalam himpunan kompak (g ∘ f)^{-1}(g(K)), sehingga f otomatis wajib proper. Latihan: buktikan soal (1) dan (2) secara penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperluas ke kategori topologi lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan ketelitian aljabar pada himpunan pra-peta.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyimpulkan f proper tanpa mengecek apakah f^{-1}(K) tertutup di dalam (g ∘ f)^{-1}(g(K)).</p>
  </details>
  <details>
  <summary><h3>C. Latihan karakterisasi inklusi dan pembatasan proper</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan syarat tepat agar inklusi subruang i: A ↪ X dan pembatasan f|_A: A → Y bersifat proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan syarat tepat agar inklusi subruang i: A ↪ X dan pembatasan f|_A: A → Y bersifat proper.</p>
  <h4>Poin bahasan</h4>
  <p>Soal: (1) buktikan jika f: X → Y proper dan A ⊆ X tertutup, maka f|_A: A → Y proper; (2) buktikan jika f: X → Y proper dan B ⊆ Y sembarang, maka f|_{f^{-1}(B)}: f^{-1}(B) → B proper.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua hasil merupakan akibat langsung dari sifat subruang tertutup ruang kompak dan komposisi dengan inklusi tertutup (Engelking, 1989, §3.7.4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk (1), tulis f|_A = f ∘ i_A dan pakai komposisi dua peta proper. Untuk (2), untuk K ⊆ B kompak, cek bahwa K kompak di Y sehingga (f|_{f^{-1}(B)})^{-1}(K) = f^{-1}(K) kompak di f^{-1}(B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gunakan (1) untuk membuktikan bahwa pembatasan f(x, y) = x^2 + y^2 ke parabola y = x^2 tetap proper. Latihan: berikan contoh f proper dan A terbuka di X di mana f|_A tidak proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat proper secara lokal (proper over base).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fleksibilitas pembatasan domain tertutup dan pra-peta jenuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara pembatasan domain A sembarang vs A tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Latihan pembuktian ekuivalensi dua definisi pemetaan proper pada LCH</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ulang kedua arah bukti bahwa untuk f: X → Y kontinu antar ruang LCH, (pra-peta kompak selalu kompak) ⇔ (f tertutup dan semua serat f^{-1}(y) kompak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun ulang kedua arah bukti bahwa untuk f: X → Y kontinu antar ruang LCH, (pra-peta kompak selalu kompak) ⇔ (f tertutup dan semua serat f^{-1}(y) kompak).</p>
  <h4>Poin bahasan</h4>
  <p>Arah (⇒) sudah ditunjukkan di Bab 9.C; arah (⇐) menggunakan penutup terbuka f^{-1}(K) dan keterbukaan Y \ f(X \ U).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua definisi ekuivalen ketika X Hausdorff dan Y adalah LCH (Engelking, 1989, Teorema 3.7.2; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada arah (⇐), ambil penutup terbuka 𝒞 dari f^{-1}(K); untuk tiap y ∈ K, tutup serat kompak f^{-1}(y) dengan berhingga anggota 𝒞 membentuk U_y, lalu bentuk V_y = Y \ f(X \ U_y) terbuka memuat y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Lengkapi langkah akhir: tutup K kompak dengan berhingga V_{y_1}, ..., V_{y_m}, lalu simpulkan koleksi berhingga anggota 𝒞 pembentuk U_{y_1}, ..., U_{y_m} menutupi seluruh f^{-1}(K)! Latihan: sebutkan persis di langkah mana sifat tertutup f dipakai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut kasus Y non-LCH.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat erat definisi analisis dan definisi topologi umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa {y} selalu kompak sehingga serat f^{-1}({y}) otomatis kompak pada arah (⇒).</p>
  </details>
  <details>
  <summary><h3>E. Latihan penghubung: perluasan peta proper ke X* → Y*</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengecekan kekontinuan perluasan satu-titik f*: X* → Y* untuk peta polinomial, fungsi rasional, dan peta non-proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melatih pengecekan kekontinuan perluasan satu-titik f*: X* → Y* untuk peta polinomial, fungsi rasional, dan peta non-proper.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga fungsi: (1) p(z) = z^3 + 1 pada ℂ, (2) f(x) = x sin(x) pada ℝ, (3) g(x) = x + sin(x) pada ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f*: X* → Y* kontinu (dengan f*(∞_X) = ∞_Y) ⇔ f: X → Y kontinu dan proper (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji koersif masing-masing fungsi saat |z| -> ∞ atau |x| -> ∞ untuk menyimpulkan kekontinuan f* di titik ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada (2), ambil x_n = nπ sehingga f(x_n) = 0; maka f* tidak kontinu di ∞. Pada (3), |g(x)| ≥ |x| - 1 -> ∞ sehingga g* kontinu di ∞! Latihan: uji kekontinuan f* pada ∞ untuk p(z)/q(z) bila deg(p) = deg(q) (gagal menjadi ∞_Y, tapi meluas ke titik hingga!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang sifat holomorfik pada bola Riemann.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup siklus verifikasi proper lewat tiga kacamata: pra-peta kompak, Bourbaki, dan kompaktifikasi satu-titik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(x) = x sin(x) menuju ∞ karena ada faktor x di depannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita dan pemodelan: menutup peta tanpa kehilangan informasi</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan intuisi abstrak pemetaan proper dan kekompakan lokal ke dalam skenario pemodelan geometris dan komputasional.</p>
  <details>
  <summary><h3>A. Masalah proyeksi perspektif dan titik yang melarikan diri ke tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan bagaimana kamera atau proyeksi ortogonal kehilangan informasi kedalaman saat serat tak kompak versus pemetaan proper yang menjaga seluruh pra-peta di jendela pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan bagaimana kamera atau proyeksi ortogonal kehilangan informasi kedalaman saat serat tak kompak versus pemetaan proper yang menjaga seluruh pra-peta di jendela pandang.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan proyeksi π: ℝ^3 → ℝ^2 (serat garis lurus tak kompak) versus proyeksi parabola/kerucut paraboloid (x, y) ↦ (x, y, x^2 + y^2) yang proper.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada grafik fungsi kontinu Γ_f = {(x, f(x))}, peta x ↦ (x, f(x)) selalu merupakan benam tertutup sehingga proper (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pra-peta dari kotak pandang kompak K = [-M, M]^2 pada kedua jenis pemetaan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk grafik paraboloid G(x, y) = (x, y, x^2 + y^2), pra-peta dari bola tertutup B̄(0, R) di ℝ^3 selalu terbatas di dalam disk x^2 + y^2 ≤ R sehingga kompak! Latihan: mengapa proyeksi bayangan bola S^2 → ℝ^2 tetap proper?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aljabar kamera komputer secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan makna fisik langsung bagi definisi pra-peta kompak.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peta kontinu menuju layar 2D yang terbatas harus proper.</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan himpunan level energi yang terbatas (fungsi koersif)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pemetaan energi E: ℝ^n → [0, ∞) yang proper menjamin keberadaan minimum global energi melalui Teorema Nilai Ekstrem!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana pemetaan energi E: ℝ^n → [0, ∞) yang proper menjamin keberadaan minimum global energi melalui Teorema Nilai Ekstrem!</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian fungsi energi koersif (E(x) -> ∞ saat ||x|| -> ∞) dan bukti keberadaan minimizer global x* ∈ ℝ^n tanpa perlu domain awal kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika E: ℝ^n → ℝ kontinu dan proper ke bawah (sublevel E^{-1}((-∞, c]) kompak), maka E selalu mencapai minimum global (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu titik uji x_0, bentuk sublevel kompak K = E^{-1}((-∞, E(x_0)]), lalu terapkan Teorema Nilai Ekstrem pada K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji E(x, y) = x^4 + y^4 - 2x^2 + 3y^2 di ℝ^2: karena suku orde-4 mendominasi, E(x, y) -> ∞ saat ||(x, y)|| -> ∞ sehingga sublevel kompak dan minimum global terjamin ada! Latihan: mengapa E(x) = e^x tidak punya minimum global di ℝ?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kalkulus variasi atau metode gradien numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan proper langsung ke optimasi global di ℝ^n.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat E(x) ≥ 0 saja cukup menjamin minimum global tercapai (contoh tandingan: E(x) = e^{-x^2} > 0 tapi inf = 0 tak tercapai!).</p>
  </details>
  <details>
  <summary><h3>C. Menempelkan sensor lokal di peta kota menggunakan partisi kesatuan</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan pembuatan peta suhu/polusi global yang mulus dari pembacaan sensor yang masing-masing hanya sah pada cakram wilayah lokal U_i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengilustrasikan pembuatan peta suhu/polusi global yang mulus dari pembacaan sensor yang masing-masing hanya sah pada cakram wilayah lokal U_i.</p>
  <h4>Poin bahasan</h4>
  <p>Wilayah layanan lokal U_i, fungsi bobot kepercayaan φ_i (partisi kesatuan), dan prediksi global T(x) = ∑ φ_i(x) T_i(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena ∑ φ_i(x) = 1 dan φ_i ≥ 0, suhu global T(x) selalu berada di antara suhu minimum dan maksimum sensor yang aktif di sekitar x (Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan fungsi bobot φ_i bernilai 0 di luar cakram radius aman r_i < R_i sehingga supp(φ_i) ⊆ U_i dan transisi antar zona bebas lonjakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor 1 membaca T_1 = 28°C (bobot 0,65) dan sensor 2 membaca T_2 = 30°C (bobot 0,35) di titik tumpang tindih x, hitung T(x) = 0,65(28) + 0,35(30) = 28,7°C. Latihan: apa yang terjadi jika lupa menormalisasi ∑ φ_i(x)?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas interpolasi kriging statistik.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan intuisi sehari-hari yang kuat bagi partisi kesatuan Bab 5-7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat normalisasi sehingga jumlah bobot 1,5 melambungkan suhu buatan menjadi 42°C.</p>
  </details>
  <details>
  <summary><h3>D. Pemodelan domain berbatas: exhaustion kompak pada wilayah berlubang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan exhaustion kompak K_1 ⊆ int(K_2) ⊆ ... untuk memantau simulasi fluida atau gelombang pada domain yang mendekati rintangan atau tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan exhaustion kompak K_1 ⊆ int(K_2) ⊆ ... untuk memantau simulasi fluida atau gelombang pada domain yang mendekati rintangan atau tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Domain Ω = ℝ^2 \ D̄(0, 1) (luar pulau lingkaran), pemotongan bertahap K_n = {x : 1 + 1/n ≤ ||x|| ≤ n}, dan sifat setiap titik uji x ∈ Ω akhirnya berada di int(K_N).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Exhaustion kompak K_n memenuhi ⋃ int(K_n) = Ω sehingga setiap daerah kerja kompak di Ω tertutup penuh dalam berhingga langkah (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan bahwa jika suatu objek bergerak sepanjang lintasan kontinu γ: [0, T] → Ω, seluruh lintasannya termuat aman di satu K_N tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tentukan N minimal agar lintasan lingkaran jari-jari 2,5 dan 1,05 berada seluruhnya di dalam K_N (butuh 1 + 1/N ≤ 1,05 ⇒ N ≥ 20 dan N ≥ 3, jadi N = 20). Latihan: lakukan perhitungan sama untuk domain terbuka (0, 10).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak masuk ke metode elemen hingga (FEM).</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan konkret exhaustion kompak dari Bab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil batas tertutup yang ikut menyentuh lubang sehingga K_n keluar dari domain Ω.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pemodelan sintesis: memilih syarat tepat agar peta aman</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca merumuskan tiga syarat topologis (LCH, partisi kesatuan, proper) untuk sebuah masalah pemodelan gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kemampuan pembaca merumuskan tiga syarat topologis (LCH, partisi kesatuan, proper) untuk sebuah masalah pemodelan gabungan.</p>
  <h4>Poin bahasan</h4>
  <p>Skenario: pemetaan citra energi pada manifold permukaan terbuka M dengan atlas lokal dan evaluasi titik minimum global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi atlas LCH + exhaustion kompak + fungsi energi proper menjamin eksistensi solusi global kontinu (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai langkah: (1) pastikan M LCH kedua-terhitung, (2) bangun partisi kesatuan {φ_k}, (3) tempelkan model energi lokal E_k menjadi E = ∑ φ_k E_k, (4) tambahkan penalti exhaustion ε ∑ n φ_n agar E proper.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jelaskan mengapa penambahan penalti kecil ε ∑ n φ_n (ε > 0) pada fungsi energi terbatas ≥ 0 langsung memaksa sublevel menjadi kompak! Latihan: periksa mengapa ε > 0 sangat penting (bila ε = 0 penalti hilang).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menuntut pembuktian algoritma optimasi numerik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan ketiga pilar Buku 14 dalam satu skenario pemodelan utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penjumlahan lokal saja otomatis menghasilkan fungsi global yang proper.</p>
  </details>
  <details>
  <summary><h3>F. Pemetaan meliputi berlembar berhingga sebagai pemetaan proper</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemetaan meliputi (covering map) p: E → B dengan serat berhingga bersifat tertutup dan proper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pemetaan meliputi (covering map) p: E → B dengan serat berhingga bersifat tertutup dan proper.</p>
  <h4>Poin bahasan</h4>
  <p>Jika p: E → B adalah pemetaan meliputi surjektif dan |p^{-1}(b)| terhingga untuk setiap b ∈ B, maka p adalah pemetaan proper dan tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap K ⊆ B kompak, tutup K dengan berhingga himpunan terbuka merata terbagi (evenly covered) U_1, ..., U_m; setiap lembaran di atas cl(U_i) ∩ K bersifat kompak (Munkres, 2000, §53; Bourbaki, 1966, Bab I §10.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih lingkungan terbuka merata terbagi U_b untuk setiap b ∈ K, perhalus dengan himpunan kompak V_b ⊆ U_b yang interiornya memuat b, lalu ambil subpenutup berhingga untuk menunjukkan p^{-1}(K) adalah gabungan berhingga himpunan kompak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pemetaan kuadrat z ↦ z^n pada S^1 adalah pemetaan meliputi n-lembar yang bersifat proper karena S^1 kompak dan tiap serat beranggota n titik. Latihan: tunjukkan pemetaan eksponensial exp: ℝ → S^1 tidak proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup fundamental atau klasifikasi ruang meliputi (Topologi Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi contoh pemetaan proper geometris pada Bab 15 dan 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap pemetaan meliputi otomatis proper tanpa memeriksa keberhinggaan kardinalitas serat p^{-1}(b).</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir sifat lokal ruang dan alat diagnostik cepat</h2></summary>
<p><strong>Catatan:</strong> Memberikan kerangka diagnostik praktis untuk mengenali apakah suatu ruang asing bersifat LCH, σ-kompak, dan memiliki partisi kesatuan.</p>
  <details>
  <summary><h3>A. Daftar periksa lima langkah untuk menguji kekompakan lokal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum protokol lima langkah yang cepat dan andal saat menghadapi ruang topologi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum protokol lima langkah yang cepat dan andal saat menghadapi ruang topologi baru.</p>
  <h4>Poin bahasan</h4>
  <p>Lima langkah: (1) cek Hausdorff, (2) cek apakah sudah kompak, (3) cek apakah terbuka/tertutup/lokal tertutup di ruang LCH dikenal, (4) cek apakah faktor produk tak kompak hanya berhingga, (5) cari barisan tak terbatas di lingkungan titik atau titik batas yang hilang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh langkah berakar langsung pada teorema Bab 1, 2, 3, dan 10 (Munkres, 2000, §29; Willard, 1970, §18).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan protokol berurutan dari langkah yang paling murah secara komputasi (langkah 2 dan 3) menuju analisis titik (langkah 5).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji pada ruang X = {(x, y) ∈ ℝ^2 : y > 0} ∪ {(0, 0)}: (1) Hausdorff (subruang ℝ^2), (2) tak kompak, (3) apakah lokal tertutup di ℝ^2? (tidak! (0, 0) gagal memiliki lingkungan terbuka U dengan U ∩ cl(X) = U ∩ X) ⇒ langsung vonis gagal LCH! Latihan: uji pula X = ℝ^2 \ {(n, 0) : n ∈ ℤ}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti formal ketika diperlukan.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat pengenalan pola soal pada ujian dan riset awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencoba membangun penutup terbuka dari nol sebelum memeriksa apakah ruang itu lokal tertutup di ℝ^n.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan antara kekompakan lokal, kelengkapan lokal, dan metrisasi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kekompakan lokal pada ruang metrik dengan sifat kelengkapan lokal dan kriteria Heine-Borel topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan kekompakan lokal pada ruang metrik dengan sifat kelengkapan lokal dan kriteria Heine-Borel topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ruang LCH metrisabel X: setiap titik punya lingkungan pra-kompak yang otomatis lengkap (karena kompak ⇒ lengkap!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X ruang LCH kedua-terhitung, maka X memiliki metrik kompatibel yang membuat setiap bola tertutup kompak (teorema metrisasi proper; Engelking, 1989, §4.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa keberadaan fungsi exhaustion proper f: X → [0, ∞) memungkinkan membangun metrik proper d'(x, y) = d(x, y) + |f(x) - f(y)|.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan pada (0, 1) dengan f(x) = 1/x + 1/(1-x): metrik baru d'(x, y) = |x - y| + |f(x) - f(y)| menghasilkan topologi yang sama tetapi membuat (0, 1) lengkap dan tiap bola tertutup kompak! Latihan: verifikasi ketidaksamaan segitiga bagi d'.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema metrisasi penuh (Nagata-Smirnov, Urysohn) menjadi milik Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan bagaimana kekompakan lokal membantu membangun metrik yang jauh lebih rapi daripada metrik subruang biasa.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira metrik standar pada (0, 1) sudah lengkap hanya karena (0, 1) homeomorfik dengan ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Menguji keberadaan partisi kesatuan pada ruang baru</h3></summary>
  <p><strong>Catatan:</strong> Merangkum jalur cepat memastikan suatu ruang LCH menjamin keberadaan partisi kesatuan lokal berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum jalur cepat memastikan suatu ruang LCH menjamin keberadaan partisi kesatuan lokal berhingga.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram keputusan: kompak Hausdorff ⇒ pasti ada (berhingga); LCH + σ-kompak (atau kedua-terhitung) ⇒ pasti ada (terhitung, bertumpuan kompak); LCH tak σ-kompak ⇒ tetap mungkin ada jika parakompak (seperti ruang diskret tak terhitung!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang diskret tak terhitung D bersifat LCH dan parakompak sehingga memiliki partisi kesatuan ({δ_x}_{x∈D}) bertumpuan kompak (Willard, 1970, §20).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa secara berurutan: kompak? -> kedua-terhitung? -> σ-kompak? -> parakompak/diskret?.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ruang diskret tak terhitung D, fungsi indikator δ_x(y) = 1 jika y = x dan 0 selainnya membentuk partisi kesatuan bertumpuan kompak sempurna meski D tidak σ-kompak! Latihan: cek apakah setiap ruang LCH memiliki partisi kesatuan bertumpuan kompak (dibahas lanjut di Buku 18 melalui parakompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti parakompak penuh (Teorema Stone untuk metrisabel) dibahas pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah siswa mengira 'tidak σ-kompak berarti tidak ada partisi kesatuan'.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap syarat σ-kompak mutlak diperlukan untuk semua partisi kesatuan (syarat yang sebenarnya tepat adalah parakompak!).</p>
  </details>
  <details>
  <summary><h3>D. Diagnostik sifat ujung dan remainder dari sifat lokal</h3></summary>
  <p><strong>Catatan:</strong> Mengingat kembali uji cepat apakah remainder K \ e(X) bersifat kompak atau tidak berdasarkan kekompakan lokal ruang asal X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengingat kembali uji cepat apakah remainder K \ e(X) bersifat kompak atau tidak berdasarkan kekompakan lokal ruang asal X.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema penentu: X kompak lokal ⇔ e(X) terbuka di setiap kompaktifikasi Hausdorff K ⇔ remainder K \ e(X) kompak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji balik: jika sebuah ruang Tychonoff X memiliki satu kompaktifikasi Hausdorff K di mana e(X) terbuka, maka X pasti kompak lokal (Munkres, 2000, §38; Willard, 1970, §19.1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup periksa apakah X dapat ditulis sebagai ruang kompak Hausdorff dikurangi satu himpunan tertutup!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa S^n dikurangi himpunan Cantor tertutup adalah ruang LCH secara instan tanpa perlu menghitung bola terbuka! Latihan: apakah ℝ^3 dikurangi garis lurus tertutup bersifat LCH?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi poset 𝒦(X) dari Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan trik satu baris paling kuat untuk membuktikan kekompakan lokal.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan himpunan terbuka di ruang kompak tak Hausdorff otomatis kompak lokal.</p>
  </details>
  <details>
  <summary><h3>E. Latihan diagnostik kilat enam ruang campuran</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan seluruh alat diagnostik Bab 16 pada enam ruang asing sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan seluruh alat diagnostik Bab 16 pada enam ruang asing sekaligus.</p>
  <h4>Poin bahasan</h4>
  <p>Ruang: ℝ \ ℤ, S^2 \ {3 titik}, ∏_{n=1}^∞ [0, 1/n], ∏_{n=1}^∞ (0, 1/n), ℚ × [0, 1], dan {(x, y) : x^2 + y^2 < 1} ∪ {(1, 0)}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh klasifikasi dicek memakai kombinasi Subbab 10.B, 10.D, dan 16.A (Munkres, 2000, §29).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap ruang, jawab empat pertanyaan: (1) LCH?, (2) σ-kompak?, (3) metrisabel?, (4) ada exhaustion kompak?.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ∏ [0, 1/n] (kompak ⇒ LCH, σ-kompak, metrisabel) dengan ∏ (0, 1/n) (tak berhingga faktor tak kompak ⇒ gagal LCH!). Latihan: periksa apakah {(x, y) : x^2 + y^2 < 1} ∪ {(1, 0)} lokal tertutup di ℝ^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada topik baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memasuki bab keterkaitan manifold (Bab 17).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena panjang selang (0, 1/n) menuju 0 maka produknya otomatis kompak lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Kekompakan lokal dan manifold topologis</h2></summary>
<p><strong>Catatan:</strong> Menunjukkan peran sentral kekompakan lokal, keterbilangan kedua, dan partisi kesatuan di dalam fondasi teori manifold topologis.</p>
  <details>
  <summary><h3>A. Mengapa setiap manifold topologis otomatis LCH?</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa definisi standar manifold (Hausdorff, kedua-terhitung, lokal Euclidean) langsung menjamin sifat LCH, σ-kompak, normal, dan ruang Baire.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa definisi standar manifold (Hausdorff, kedua-terhitung, lokal Euclidean) langsung menjamin sifat LCH, σ-kompak, normal, dan ruang Baire.</p>
  <h4>Poin bahasan</h4>
  <p>Chart (U, φ) dengan φ: U → V terbuka di ℝ^n; penarikan mundur bola tertutup kompak φ^{-1}(B̄(φ(p), r)) ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Manifold topologis M adalah ruang LCH, kedua-terhitung, σ-kompak, dan normal (T_4) (Munkres, 2000, §36; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk p ∈ M, pilih chart (U, φ), ambil r > 0 dengan B̄(φ(p), r) ⊆ φ(U), lalu tarik mundur dengan homeomorfisme φ^{-1} untuk mendapatkan lingkungan kompak p di M.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa lingkaran S^1, torus T^2 = S^1 × S^1, dan bola S^n semuanya memenuhi ketiga syarat manifold sekaligus. Latihan: mengapa garis panjang gagal menjadi manifold standar? (gagal kedua-terhitung!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur diferensial/smooth atlas secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara langsung semua teorema Buku 14 ke geometri manifold.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira syarat 'lokal Euclidean' saja sudah cukup menjamin sifat Hausdorff atau keterbilangan kedua (contoh tandingan: garis dengan dua titik asal).</p>
  </details>
  <details>
  <summary><h3>B. Garis dengan dua titik asal: lokal Euclidean tetapi gagal Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Mengulas secara ringkas contoh tandingan terkenal bahwa lokal Euclidean tanpa Hausdorff gagal menjadi manifold dan merusak sifat kekompakan lokal versi kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengulas secara ringkas contoh tandingan terkenal bahwa lokal Euclidean tanpa Hausdorff gagal menjadi manifold dan merusak sifat kekompakan lokal versi kuat.</p>
  <h4>Poin bahasan</h4>
  <p>Konstruksi X = (ℝ × {0, 1}) / ~ dengan (x, 0) ~ (x, 1) untuk semua x ≠ 0; dua titik asal 0_A dan 0_B tak bisa dipisahkan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada garis dua titik asal, setiap lingkungan terbuka 0_A dan 0_B saling beririsan pada (-ε, ε) \ {0} sehingga X bukan Hausdorff (Steen &amp; Seebach, 1978, #123; Munkres, 2000, §36).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan sifat lokal Euclidean di 0_A dan 0_B, buktikan kegagalan Hausdorff, lalu periksa bahwa himpunan kompak [-1, 1]_A gagal tertutup di X (karena 0_B adalah titik limitnya!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan mengapa kegagalan ketertutupan kompak ini merusak pembuktian basis lingkungan kompak relatif (Subbab 1.C). Latihan: apakah garis dua titik asal masih memenuhi definisi paling lemah 'setiap titik punya lingkungan kompak'?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema atau manifold non-Hausdorff (seperti ruang daun foliasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa definisi manifold selalu memuat huruf 'H' (Hausdorff).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lokal Euclidean otomatis mengimplikasikan ruangnya Hausdorff.</p>
  </details>
  <details>
  <summary><h3>C. Exhaustion kompak dan partisi kesatuan pada manifold tak kompak</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan Bab 4.B dan Bab 6.C untuk menjamin setiap manifold topologis (kompak maupun tak kompak) memiliki exhaustion kompak dan partisi kesatuan lokal berhingga bertumpuan kompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan Bab 4.B dan Bab 6.C untuk menjamin setiap manifold topologis (kompak maupun tak kompak) memiliki exhaustion kompak dan partisi kesatuan lokal berhingga bertumpuan kompak.</p>
  <h4>Poin bahasan</h4>
  <p>Atlas berhingga vs atlas terhitung; eksistensi partisi kesatuan {φ_k} yang disubordinasikan pada sembarang penutup terbuka manifold.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap manifold topologis M memiliki exhaustion kompak K_n dan partisi kesatuan bertumpuan kompak yang disubordinasikan pada sembarang atlas terbuka {U_α} (Munkres, 2000, §36; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkai tiga langkah: M LCH + kedua-terhitung ⇒ M σ-kompak (Bab 4.B) ⇒ ada exhaustion K_n (Bab 4.A) ⇒ ada partisi kesatuan (Bab 6.C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada silinder tak terbatas M = S^1 × ℝ dengan K_n = S^1 × [-n, n] dan penutup dua peta pada S^1 dikali selang terbuka (k-1.1, k+1.1). Latihan: mengapa garis panjang gagal memiliki exhaustion kompak terhitung?</p>
  <h4>Batas Cakupan</h4>
  <p>Partisi kesatuan licin C^∞ pada manifold diferensial berada di cabang Geometri Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi konstruksi teori integrasi pada manifold (bentuk diferensial).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira manifold tak kompak tidak dapat memiliki partisi kesatuan bertumpuan kompak.</p>
  </details>
  <details>
  <summary><h3>D. Benam manifold kompak dan metrisabilitas manifold umum</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan dua akibat besar bagi manifold: benam manifold kompak ke ℝ^N (Munkres §36) serta metrisabilitas semua manifold topologis via Teorema Metrisasi Urysohn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan dua akibat besar bagi manifold: benam manifold kompak ke ℝ^N (Munkres §36) serta metrisabilitas semua manifold topologis via Teorema Metrisasi Urysohn.</p>
  <h4>Poin bahasan</h4>
  <p>Rantai implikasi: manifold ⇒ LCH + kedua-terhitung ⇒ reguler + kedua-terhitung ⇒ metrisabel (Urysohn).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap manifold topologis M bersifat metrisabel dan (bila kompak) terbenam di ℝ^N untuk suatu N berhingga (Munkres, 2000, Teorema 34.1 &amp; 36.2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa bagi manifold kompak, benam F ke ℝ^{k(m+1)} (Bab 7.B) bahkan memberi metrik langsung tanpa perlu memanggil Teorema Metrisasi Urysohn.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Hitung bahwa torus T^2 = S^1 × S^1 yang ditutupi 4 chart (k = 4, m = 2) terbenam langsung oleh konstruksi Munkres ke ℝ^{4(2+1)} = ℝ^{12} (meski secara geometris ia bahkan terbenam di ℝ^3!). Latihan: mengapa benam ini tidak selalu menghasilkan dimensi N terkecil?</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti penuh Teorema Metrisasi Urysohn berada pada Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kesatuan topik Buku 14 dengan kelompok 04 (Buku 15-18).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi N = k(m+1) pada bukti Munkres selalu sama dengan dimensi benam optimal Whitney.</p>
  </details>
  <details>
  <summary><h3>E. Peta proper pada manifold (penyelubungan dan derajat)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat peran pemetaan proper antar manifold (seperti peta penutup berlembar berhingga dan peta difeomorfisme lokal proper).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat peran pemetaan proper antar manifold (seperti peta penutup berlembar berhingga dan peta difeomorfisme lokal proper).</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian lokal homeomorfisme proper antar manifold terhubung berdimensi sama; pelestarian kerapatan dan sifat surjektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: M → N kontinu, lokal homeomorfisme, dan proper antar manifold terhubung (N tak kosong), maka f surjektif dan merupakan peta penutup berderajat berhingga (Engelking, 1989, §3.7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan f(M) sekaligus terbuka (dari lokal homeomorfisme) dan tertutup (dari proper, Bab 9.C) di ruang terhubung N, sehingga f(M) = N.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terapkan pada peta f(z) = z^n dari S^1 ke S^1: karena S^1 kompak Hausdorff, f otomatis proper, lokal homeomorfisme, dan berderajat n! Latihan: bandingkan f_1: ℝ → ℝ^+ dengan f_1(x) = e^x (homeomorfisme, sehingga peta penutup berderajat 1 dan proper karena f_1^{-1}([a, b]) = [ln a, ln b] kompak) dengan f_2: ℝ → ℝ, f_2(x) = e^x (bukan surjektif, bukan peta penutup, dan tidak proper karena f_2^{-1}([0, 1]) = (-∞, 0] tak kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Teori derajat Brouwer/homologi dibahas pada Topologi Aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sudut pandang geometris pemetaan proper sebelum kajian kasus akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap lokal homeomorfisme antar manifold kompak harus injektif (contoh tandingan: z ↦ z^2 pada S^1).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus pemetaan proper pada garis real dan sintesis menuju Buku 15</h2></summary>
<p><strong>Catatan:</strong> Mengonsolidasikan seluruh gagasan kekompakan lokal, partisi kesatuan, dan pemetaan proper lewat kajian kasus komprehensif peta kontinu ℝ → ℝ dan jembatan menuju Buku 15.</p>
  <details>
  <summary><h3>A. Klasifikasi lengkap peta kontinu f: ℝ → ℝ yang proper</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan karakterisasi lengkap bahwa f: ℝ → ℝ kontinu proper jika dan hanya jika lim_{x -> +∞} |f(x)| = ∞ dan lim_{x -> -∞} |f(x)| = ∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan karakterisasi lengkap bahwa f: ℝ → ℝ kontinu proper jika dan hanya jika lim_{x -> +∞} |f(x)| = ∞ dan lim_{x -> -∞} |f(x)| = ∞.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan menjadi empat kasus perilaku ujung (+∞/+∞, +∞/-∞, -∞/+∞, -∞/-∞) memakai Teorema Nilai Antara.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: ℝ → ℝ kontinu proper ⇔ (lim_{x->+∞} f(x) = ±∞) ∧ (lim_{x->-∞} f(x) = ±∞) (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa karena |f(x)| -> ∞ di +∞ dan f kontinu, tanda f(x) harus tetap untuk x cukup besar (jika berubah tanda, Teorema Nilai Antara memberi nol yang melanggar |f(x)| > 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Klasifikasikan semua polinomial tak konstan p(x) = a_n x^n + ... + a_0 (n ≥ 1): jika n genap kedua ujung menuju tanda a_n; jika n ganjil kedua ujung berlawanan tanda; semuanya proper! Latihan: apakah polinomial konstan p(x) = 5 proper di ℝ?</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk domain dan kodomain 1-dimensi ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan sintesis indah antara kalkulus dasar dan definisi proper topologis.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi osilasi membesar f(x) = x sin(x) masuk dalam kategori proper (melanggar batas karena nol di x = nπ).</p>
  </details>
  <details>
  <summary><h3>B. Analisis sifat citra dan ekstremum global untuk keempat kasus ujung</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keempat kasus ujung Subbab A dengan sifat surjektivitas, pencapaian minimum global, dan pencapaian maksimum global pada ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan keempat kasus ujung Subbab A dengan sifat surjektivitas, pencapaian minimum global, dan pencapaian maksimum global pada ℝ.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 4 kasus: (+∞, +∞) ⇒ mencapai minimum global; (-∞, -∞) ⇒ mencapai maksimum global; (+∞, -∞) dan (-∞, +∞) ⇒ surjektif ke seluruh ℝ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f: ℝ → ℝ kontinu proper, f surjektif ⇔ kedua limit ujung berlawanan tanda (Munkres, 2000, §24 &amp; §29; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Teorema Nilai Antara untuk kasus berlawanan tanda dan Teorema Nilai Ekstrem pada sublevel kompak untuk kasus bertanda sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan bahwa setiap polinomial berderajat ganjil atas ℝ pasti surjektif dan memiliki paling sedikit satu akar real! Latihan: buktikan bahwa f(x) = x^4 - 10x^2 + 3 selalu mencapai minimum global di ℝ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang rumus akar kubik/kuartik aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kekuatan argumen proper dalam membuktikan teorema aljabar dan analisis dasar sekaligus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua peta proper f: ℝ → ℝ harus surjektif (salah; f(x) = x^2 proper tapi tidak surjektif).</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan proper pada selang terbuka (0, 1) → ℝ dan fungsi tangen</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pemetaan proper f: ℝ → ℝ dengan peta kontinu g: (0, 1) → ℝ seperti g(x) = tan(π(x - 1/2)) atau g(x) = 1/(x(1-x)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan pemetaan proper f: ℝ → ℝ dengan peta kontinu g: (0, 1) → ℝ seperti g(x) = tan(π(x - 1/2)) atau g(x) = 1/(x(1-x)).</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria proper pada (0, 1) → ℝ: |g(x)| -> ∞ saat x -> 0^+ DAN saat x -> 1^-.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk homeomorfisme h: (0, 1) → ℝ, f: ℝ → ℝ proper ⇔ f ∘ h: (0, 1) → ℝ proper (Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa semua homeomorfisme bersifat proper dan stabilitas komposisi dua peta proper (Bab 9.B).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tunjukkan bahwa g(x) = 1/(x(1-x)) pada (0, 1) bersifat proper, mencapai minimum global 4 di x = 1/2, dan tidak surjektif (citranya [4, ∞)). Latihan: periksa apakah g(x) = ln(x) dari (0, ∞) ke ℝ proper.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang pembuktian homeomorfisme (0, 1) ≅ ℝ.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat invarian topologis dari pemetaan proper terhadap homeomorfisme domain.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena domain (0, 1) terbatas maka semua fungsi kontinu g: (0, 1) → ℝ gagal proper (sebenarnya bergantung pada perilakunya di titik batas!).</p>
  </details>
  <details>
  <summary><h3>D. Peta sintesis lengkap Buku 14 (Kekompakan-Lokal, Partisi Kesatuan, Pemetaan Proper)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun rangkuman akhir yang mengaitkan ketiga topik utama Buku 14 menjadi satu kesatuan koheren.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rangkuman akhir yang mengaitkan ketiga topik utama Buku 14 menjadi satu kesatuan koheren.</p>
  <h4>Poin bahasan</h4>
  <p>Benang merah: LCH ⇒ basis lingkungan kompak relatif ⇒ Lemma Urysohn lokal ⇒ partisi kesatuan (pada σ-kompak) ⇒ fungsi exhaustion proper ⇒ perluasan X* → Y* dan benam manifold.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh rantai konsep telah dibuktikan secara lengkap pada Bab 1-17 (Munkres, 2000, §29, §36; Folland, 1999, §4.5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Latihan sintesis mandiri: tanpa membuka kembali catatan, jelaskan dalam satu paragraf bagaimana kekompakan lokal membantu membuktikan keberadaan partisi kesatuan dan bagaimana partisi kesatuan membantu membangun peta proper.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tutup latihan dengan satu contoh ruang tunggal yang menyatukan semuanya: ℝ^2 \ {0} (LCH, kedua-terhitung, exhaustion kompak K_n = {1/n ≤ ||x|| ≤ n}, partisi kesatuan terhitung, dan peta proper z ↦ z + 1/z dari ℂ \ {0} ke ℂ, karena |z + 1/z| → ∞ baik saat z → 0 maupun saat |z| → ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan materi baru di luar Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan buku secara tuntas dan runtut.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempelajari ketiga topik Buku 14 secara terpisah tanpa melihat kaitannya satu sama lain.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan menuju Buku 15 (Kelompok 04: Separasi, Keterbilangan, dan Metrisasi)</h3></summary>
  <p><strong>Catatan:</strong> Menutup Rumpun 03 (Keterhubungan dan Kekompakan, Buku 11-14) dan membuka Rumpun 04 dengan pertanyaan besar mengenai aksioma separasi, parakompak, dan metrisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menutup Rumpun 03 (Keterhubungan dan Kekompakan, Buku 11-14) dan membuka Rumpun 04 dengan pertanyaan besar mengenai aksioma separasi, parakompak, dan metrisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Rekap posisi Rumpun 03: keterhubungan (Buku 11), kekompakan dasar (Buku 12), Tychonoff &amp; kompaktifikasi (Buku 13), kekompakan lokal/partisi kesatuan/proper (Buku 14); batas tegas menuju Buku 15-18.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksioma separasi penuh (T_0 hingga T_4), Lemma Urysohn &amp; Tietze lengkap, ruang parakompak, dan teorema metrisasi menjadi milik Kelompok 04 Buku 15-18 (Munkres, 2000, §30-35, §39-42).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan tiga pertanyaan terbuka dari Buku 14 yang akan dijawab tuntas di Kelompok 04: (1) hierarki lengkap T_0-T_4, (2) bagaimana membuktikan Lemma Urysohn dari normalitas, (3) syarat tepat ruang non-LCH memiliki partisi kesatuan (parakompak).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Latihan pemetaan kurikulum: hubungkan sifat 'LCH ⇒ reguler (T_3) ⇒ Tychonoff (T_3½)' pada Bab 1.D sebagai pengantar alami menuju hierarki aksioma separasi Buku 15. Latihan: identifikasi satu teorema Buku 14 yang tadi meminjam Lemma Urysohn.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membuktikan Lemma Urysohn atau mendefinisikan ruang parakompak penuh di dalam Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menandai akhir Rumpun 03 secara rapi dan bertransisi bersih ke Rumpun 04.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan pembahasan bukti Lemma Urysohn atau Teorema Metrisasi Nagata-Smirnov di dalam Buku 14.</p>
  </details>
</details>

<h2>Daftar Rujukan</h2>
<ul>
  <li>Bourbaki, N. (1966). <em>General Topology</em>, Part 1 (Chapters 1-4). Paris: Hermann / Reading, MA: Addison-Wesley.</li>
  <li>Dugundji, J. (1966). <em>Topology</em>. Boston, MA: Allyn and Bacon.</li>
  <li>Engelking, R. (1989). <em>General Topology</em> (Edisi revisi). Berlin: Heldermann Verlag.</li>
  <li>Folland, G. B. (1999). <em>Real Analysis: Modern Techniques and Their Applications</em> (Edisi ke-2). New York: John Wiley &amp; Sons.</li>
  <li>Kelley, J. L. (1955). <em>General Topology</em>. Princeton, NJ: D. Van Nostrand.</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall.</li>
  <li>Rudin, W. (1987). <em>Real and Complex Analysis</em> (Edisi ke-3). New York: McGraw-Hill.</li>
  <li>Steen, L. A., &amp; Seebach, J. A. (1978). <em>Counterexamples in Topology</em> (Edisi ke-2). New York: Springer-Verlag (cetak ulang Dover, 1995).</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley.</li>
</ul>
