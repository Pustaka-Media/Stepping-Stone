<h1>Keterhubungan, Jalur, dan Komponen</h1>

<h2>Daftar Bab Buku 11</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 03. Keterhubungan dan Kekompakan</p>
<p><strong>Batas Cakupan:</strong> keterhubungan, keterhubungan-jalur, komponen, komponen jalur, keterhubungan lokal, dan pelestariannya oleh peta kontinu pada ruang topologi; keterhubungan himpunan pada garis bilangan real menjadi milik cabang Calculus Buku 39, dan keterhubungan graf beserta jalurnya menjadi milik cabang Matematika Diskrit Buku 20–21.</p>
<p><strong>Rujukan Primer:</strong> Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall (Bab 3 §23–25); Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley (Bab 8 §26–27).</p>

<details>
<summary><h2>Bab 1: Gagasan keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan pengertian pemisahan (separation) dan keterhubungan secara topologis tanpa bergantung pada jarak metrik.</p>
  <details>
  <summary><h3>A. Pemisahan (separation) oleh dua himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kapan sebuah ruang topologi dapat dipecah menjadi dua bagian terbuka tak kosong yang saling lepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan syarat eksak pemisahan (U, V) bagi suatu ruang topologi X.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga syarat pemisahan: U dan V terbuka di X, keduanya tak kosong, saling lepas (U ∩ V = ∅), dan menutup seluruh X (U ∪ V = X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan X = U ∪ V dengan U, V ∈ T_X, U ≠ ∅, V ≠ ∅, dan U ∩ V = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan X tak terhubung, cukup temukan satu pasangan (U, V) yang memenuhi keempat syarat tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: X = (-∞, 0) ∪ (0, ∞) sebagai subruang R memiliki pemisahan U = (-∞, 0) dan V = (0, ∞). Latihan: berikan pemisahan eksplisit bagi Q di dalam R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji keterhubungan himpunan dalam R menggunakan sifat supremum (dibahas singkat di Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi seluruh definisi di Buku 11 dan melanjutkan konstruksi subruang dari Buku 08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa U dan V harus tak kosong (∅ dan X bukan pemisahan).</p>
  </details>
  <details>
  <summary><h3>B. Definisi ruang terhubung</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat terhubung sebagai ketiadaan pemisahan pada ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan definisi negatif keterhubungan dan memahami maknanya secara geometris maupun abstrak.</p>
  <h4>Poin bahasan</h4>
  <p>X terhubung bila tidak terdapat pemisahan bagi X; ruang kosong dan ruang titik tunggal (singleton) secara hampa terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung ⇔ ∀ U, V ∈ T_X: (U ∪ V = X ∧ U ∩ V = ∅) ⇒ (U = ∅ ∨ V = ∅).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dalam pembuktian kontradiksi, anggap ada pemisahan (U, V) lalu turunkan kontradiksi bahwa U = ∅ atau V = ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang indiskret (X, {∅, X}) selalu terhubung untuk sembarang himpunan X karena tak ada dua himpunan terbuka tak kosong saling lepas. Latihan: periksa keterhubungan ruang X = {a, b} dengan T = {∅, {a}, {a, b}}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keterhubungan-jalur (mulai Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.A dengan sudut pandang positif dari sifat tunggal. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang tak terhubung selalu terdiri atas dua potongan visual yang terpisah jarak positif.</p>
  </details>
  <details>
  <summary><h3>C. Karakterisasi melalui himpunan klopen</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan syarat pemisahan ke dalam keberadaan himpunan sekaligus terbuka dan tertutup (klopen) tak trivial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ekuivalensi antara keterhubungan dan ketiadaan himpunan klopen selain ∅ dan X.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X = U ∪ V adalah pemisahan, maka U = X \ V sekaligus terbuka dan tertutup; sebaliknya himpunan klopen tak trivial A membentuk pemisahan (A, X \ A).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung ⇔ satu-satunya himpunan klopen di X adalah ∅ dan X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mematahkan keterhubungan suatu ruang, cari satu himpunan A ∉ {∅, X} yang terbuka sekaligus tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada subruang A = [0, 1) ∪ [2, 3] di R, himpunan [0, 1) klopen di A karena [0, 1) = A ∩ (-1, 1,5) = A ∩ [-1, 1,5]. Latihan: tunjukkan setiap singleton di ruang diskret bersifat klopen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komponen terhubung maksimal (Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat pemisahan Subbab 1.A dengan konsep klopen dari Buku 08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat 'klopen' hanya mungkin ada pada ruang diskret.</p>
  </details>
  <details>
  <summary><h3>D. Karakterisasi melalui fungsi kontinu bernilai {0, 1}</h3></summary>
  <p><strong>Catatan:</strong> Mengubah definisi keterhubungan menjadi pernyataan fungsional memakai ruang diskret dua titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan X terhubung jika dan hanya jika setiap peta kontinu f: X → {0, 1} bersifat konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika f: X → {0, 1} kontinu surjektif, maka (f^{-1}({0}), f^{-1}({1})) merupakan pemisahan bagi X; sebaliknya pemisahan (U, V) mendefinisikan fungsi indikator 1_V yang kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung ⇔ ∀ f ∈ C(X, {0, 1}_diskret), f konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan uji ini saat sifat ruang mudah dipakai untuk menunjukkan fungsi bernilai diskret tidak dapat berubah nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: X = {a, b} dengan topologi Sierpinski tidak membolehkan surjeksi kontinu ke {0, 1} diskret sehingga X terhubung. Latihan: buktikan pemetaan kontinu f: X → Z (diskret) pasti konstan jika X terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Nilai Antara umum (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan alat utama pembuktian pada Bab 2 dan Bab 6. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan topologi indiskret pada {0, 1} alih-alih topologi diskret dalam karakterisasi.</p>
  </details>
  <details>
  <summary><h3>E. Keterhubungan sebagai sifat intrinsik subruang</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa keterhubungan sebuah himpunan Y ⊆ X bergantung hanya pada topologi subruang T_Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan pemisahan di Y (oleh himpunan terbuka di Y) dari pemisahan oleh himpunan terbuka di ruang induk X.</p>
  <h4>Poin bahasan</h4>
  <p>Lemma pemisahan di X: U, V terbuka di X, Y ⊆ U ∪ V, dan U ∩ V ∩ Y = ∅ (tidak harus U ∩ V = ∅ di X); secara ekuivalen, pemisahan Y = A ∪ B memenuhi cl_X(A) ∩ B = ∅ dan A ∩ cl_X(B) = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan Y = A ∪ B (A, B ≠ ∅, disjoin) memenuhi cl_X(A) ∩ B = ∅ dan A ∩ cl_X(B) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memeriksa subruang Y ⊆ X, selalu tulis U = Y ∩ U' dan V = Y ∩ V' dengan U', V' ∈ T_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Y = (0, 1) ∪ (1, 2) terpisah di R oleh U = (-∞, 1) dan V = (1, ∞) walau cl_R((0, 1)) ∩ cl_R((1, 2)) = {1} ≠ ∅. Latihan: verifikasi syarat cl_X(A) ∩ B = ∅ pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutup himpunan terhubung secara penuh (dibahas di Bab 2.B).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan langsung dipakai pada seluruh uji keterhubungan Bab 2. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyaratkan cl_X(A) ∩ cl_X(B) = ∅ padahal cukup cl_X(A) ∩ B = ∅ dan A ∩ cl_X(B) = ∅.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Uji keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Mengembangkan teorema-teorema praktis untuk membuktikan suatu ruang terhubung tanpa selalu kembali ke definisi mentah.</p>
  <details>
  <summary><h3>A. Lemma subruang terhubung di dalam pemisahan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap subruang terhubung C ⊆ X harus termuat seluruhnya di salah satu sisi pemisahan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Lemma Munkres 23.2 untuk membatasi posisi himpunan terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X = U ∪ V adalah pemisahan dan C ⊆ X terhubung, maka C ⊆ U atau C ⊆ V.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(C terhubung ∧ X = U ∪ V pemisahan) ⇒ (C ⊆ U ∨ C ⊆ V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila C memotong U maupun V, maka (C ∩ U, C ∩ V) membentuk pemisahan bagi C, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam X = R \ {0}, interval [2, 5] terhubung sehingga termuat seluruhnya di (0, ∞). Latihan: gunakan lemma ini untuk membuktikan jika A ⊆ B ⊆ X dan A terhubung serta A memuat titik potong kedua sisi pemisahan B, maka kontradiksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lemma untuk gabungan tak hingga (Subbab 2.C).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kunci bukti bagi seluruh sisa Bab 2. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebaliknya: jika C ⊆ U maka C otomatis terhubung.</p>
  </details>
  <details>
  <summary><h3>B. Penutup himpunan terhubung tetap terhubung</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika A terhubung dan A ⊆ B ⊆ cl_X(A), maka B juga terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan penutup (closure) untuk memperluas bukti keterhubungan dengan satu langkah.</p>
  <h4>Poin bahasan</h4>
  <p>Misalkan B = U ∪ V pemisahan; menurut 2.A, tanpa mengurangi keumuman A ⊆ U; karena V terbuka dan V ∩ A = ∅, maka V ∩ cl_X(A) = ∅, sehingga V ∩ B = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A terhubung ∧ A ⊆ B ⊆ cl_X(A) ⇒ B terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan keterhubungan himpunan bagian padat (dense) yang lebih sederhana, lalu ambil penutupnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari (0, 1) terhubung, otomatis [0, 1), (0, 1], dan [0, 1] terhubung; demikian pula penutup kurva sinus topologis tetap terhubung. Latihan: buktikan jika A padat di X dan A terhubung, maka X terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim bahwa interior himpunan terhubung tetap terhubung (salah! lihat Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas penggunaan Lemma 2.A dan akan dipakai untuk kurva sinus topologis pada Bab 6. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira operasi interior int(A) juga selalu melestarikan keterhubungan.</p>
  </details>
  <details>
  <summary><h3>C. Gabungan himpunan terhubung beririsan tak kosong</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa gabungan keluarga himpunan terhubung yang saling memiliki satu titik persekutuan tetap terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji keterhubungan himpunan kompleks dengan memecahnya menjadi potongan-potongan terhubung yang saling bersinggungan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika {A_α} keluarga subruang terhubung dan ⋂_α A_α ≠ ∅ (atau ada titik p ∈ A_α untuk semua α), maka ⋃_α A_α terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(∀ α, A_α terhubung ∧ p ∈ ⋂_α A_α) ⇒ ⋃_α A_α terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil p ∈ U dalam pemisahan (U, V) gabungan; karena setiap A_α memuat p dan terhubung, seluruh A_α ⊆ U sehingga V = ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumbu-x dan sumbu-y di R^2 keduanya terhubung dan bertemu di (0, 0), sehingga gabungan {(x, y) : xy = 0} terhubung. Latihan: buktikan semua ruang Euclid R^n terhubung memakai gabungan garis yang melewati titik asal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rantai berhingga (disajikan khusus di Subbab 2.D).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi uji penutup Subbab 2.B dengan uji gabungan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa irisan tak kosong diperlukan: gabungan (0, 1) ∪ (2, 3) tidak terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Rantai berhingga himpunan terhubung (simple chain)</h3></summary>
  <p><strong>Catatan:</strong> Memperumum Subbab 2.C ke kasus dua himpunan tidak beririsan langsung tetapi terhubung lewat perantara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keterhubungan gabungan A_1 ∪ A_2 ∪ ... ∪ A_k saat A_i ∩ A_{i+1} ≠ ∅.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan induksi pada k: C_m = ⋃_{i=1}^m A_i terhubung dan C_m ∩ A_{m+1} ⊇ A_m ∩ A_{m+1} ≠ ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(∀ i, A_i terhubung ∧ A_i ∩ A_{i+1} ≠ ∅) ⇒ ⋃_{i=1}^k A_i terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan bagian-bagian ruang dalam urutan berantai sehingga dua suku berurutan selalu beririsan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: batas segitiga atau kotak pada R^2 terdiri dari rantai 3 atau 4 segmen tertutup yang beririsan di titik sudut. Latihan: buktikan gabungan tak hingga {A_n}_{n=1}^∞ terhubung jika A_n terhubung dan A_n ∩ A_{n+1} ≠ ∅.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang kontinuum (peano continua).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat metode uji konstruktif Subbab 2.C. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kondisi 'semua A_i berpasangan tak disjoin' sama dengan 'irisan seluruhnya tak kosong' (rantai cukup beririsan berurutan).</p>
  </details>
  <details>
  <summary><h3>E. Keterhubungan produk berhingga dua ruang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema bahwa produk X × Y terhubung jika dan hanya jika kedua faktor X dan Y terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan sifat keterhubungan faktor dengan ruang produk menggunakan irisan garis horizontal dan vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Pilih titik dasar (x_0, y_0) ∈ X × Y; untuk tiap x ∈ X bentuk himpunan berbentuk huruf L: T_x = (X × {y_0}) ∪ ({x} × Y) yang terhubung oleh 2.C dan selalu memuat (x_0, y_0).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X × Y terhubung ⇔ (X terhubung ∧ Y terhubung).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta proyeksi π_1, π_2 untuk arah (⇒), dan gabungan T_x untuk arah (⇐).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder S^1 × [0, 1] dan torus T^2 = S^1 × S^1 terhubung karena S^1 dan [0, 1] terhubung. Latihan: buktikan dengan induksi bahwa produk berhingga X_1 × ... × X_n terhubung jika tiap X_i terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kasus produk tak hingga (dibahas ringkas di Subbab 2.F).</p>
  <h4>Keterkaitan</h4>
  <p>Memakai kembali konstruksi topologi produk dari Buku 08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat produk berhingga tidak memerlukan satu titik dasar tetap (x_0, y_0) untuk menyatukan semua T_x.</p>
  </details>
  <details>
  <summary><h3>F. Produk sewenang-wenang dalam topologi produk vs kotak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keterhubungan produk tak hingga di topologi produk versus topologi kotak (box topology).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat mengapa topologi produk melestarikan keterhubungan untuk keluarga indeks tak hingga.</p>
  <h4>Poin bahasan</h4>
  <p>Dalam topologi produk, himpunan titik yang berbeda dari titik dasar a pada berhingga banyak koordinat bersifat padat di ∏ X_α dan terhubung sebagai gabungan produk berhingga; gunakan 2.B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∏_α X_α (topologi produk) terhubung ⇔ ∀ α, X_α terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gagasan gabungan naik K_n lalu ambil penutupnya; bandingkan dengan R^ω bertopologi kotak yang gagal terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kubus Hilbert [0, 1]^ω dalam topologi produk terhubung. Latihan: berikan pemisahan R^ω dalam topologi kotak memakai himpunan barisan terbatas.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian detail eksistensi titik dasar tak terhitung cukup disampaikan sebagai gagasan utama.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan pandangan umum konstruksi produk. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan topologi kotak juga selalu melestarikan keterhubungan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Contoh ruang terhubung</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan katalog utama ruang terhubung klasik untuk menjadi bank rujukan cepat dalam pembuktian.</p>
  <details>
  <summary><h3>A. Interval dan garis bilangan real (kontinum linier)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan hasil dasar bahwa setiap interval di R bersifat terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaitkan keterhubungan interval dengan sifat batas atas terkecil (supremum) pada R.</p>
  <h4>Poin bahasan</h4>
  <p>Jika sebuah kontinum linier L (seperti R) memiliki sifat supremum dan antara dua titik selalu ada titik ketiga, maka L dan setiap interval konveksnya terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ R terhubung ⇔ A adalah interval (a, b), [a, b], [a, b), (a, b], sinar, R, atau singleton/∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan himpunan bagian I ⊆ R terhubung, cukup periksa sifat konveksitas: x, y ∈ I ∧ x &lt; z &lt; y ⇒ z ∈ I.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (0, 1), [0, ∞), dan R seluruhnya terhubung. Latihan: buktikan bahwa himpunan A = {x ∈ R : x^2 ≤ 2} terhubung lewat sifat interval.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi aksioma supremum Calculus Buku 39 secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh pokok pertama sebelum ruang berdimensi tinggi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap definisi 'tidak ada lompatan' sudah cukup tanpa syarat ketiadaan celah (completeness).</p>
  </details>
  <details>
  <summary><h3>B. Ruang Euclid R^n dan bola terbuka maupun tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keterhubungan R^n, bola B(x, r), dan bola tertutup B̄(x, r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan hasil interval dengan uji produk atau uji gabungan garis.</p>
  <h4>Poin bahasan</h4>
  <p>R^n adalah produk berhingga R × ... × R sehingga terhubung menurut Bab 2.E; setiap bola terbuka maupun tertutup dapat ditulis sebagai gabungan segmen garis yang berpusat di titik pusat x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^n, B(x, r), dan B̄(x, r) terhubung untuk semua n ≥ 1 dan r &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai argumen bintang (star-shaped): tiap titik y ∈ B dihubungkan ke pusat x oleh segmen (1 − t)x + ty ⊆ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram satuan terbuka D^2 dan tertutup D̄^2 di R^2 terhubung. Latihan: tunjukkan setiap himpunan konveks di R^n terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homotopi atau keterhubungan sederhana (simply connected).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 2.C dan 2.E pada geometri standar. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola bertusuk R^n \ {0} untuk n = 1 masih terhubung (gagal di R!).</p>
  </details>
  <details>
  <summary><h3>C. Lingkaran S^1, bola S^n (n ≥ 1), dan ruang tertusuk R^n \ {0}</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menghapus satu titik dari R^n (n ≥ 2) tidak memutus keterhubungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan keterhubungan bola dimensi n ≥ 1 memakai citra kontinu atau gabungan dua potongan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>S^n untuk n ≥ 1 adalah gabungan belahan atas tertutup dan belahan bawah tertutup (keduanya homeomorfik ke D̄^n dan beririsan pada ekuator S^{n-1} ≠ ∅); R^n \ {0} homeomorfik ke S^{n-1} × (0, ∞).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^n terhubung untuk semua n ≥ 1; R^n \ {0} terhubung untuk semua n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk R^2 \ {p}, tulis sebagai gabungan semua sinar atau garis yang tidak melalui p; untuk S^n gunakan proyeksi stereografis S^n \ {N} ≅ R^n lalu ambil penutupnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^1 = q([0, 1]) sebagai citra kontinu dari [0, 1] melalui t ↦ (cos 2πt, sin 2πt) langsung terhubung! Latihan: buktikan R^2 \ Q^2 tetap terhubung? (Ya, karena titik irasional dapat dihubungkan garis).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup fundamental π_1(S^1) = Z.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan peta kuotien S^1 dari Buku 08 dengan keterhubungan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap S^0 = {-1, 1} juga terhubung (salah, S^0 terdiri dari dua titik terpisah!).</p>
  </details>
  <details>
  <summary><h3>D. Ruang kuotien klasik: torus, tabung, dan pita Möbius</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan fakta bahwa peta kuotien bersifat kontinu surjektif untuk menyimpulkan keterhubungan ruang hasil perekatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan keterhubungan ruang permukaan dasar dengan satu baris argumen.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X terhubung dan q: X → X/~ peta kuotien, maka X/~ = q(X) langsung terhubung sebagai citra kontinu (diantisipasi dari Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung ⇒ X/~ terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi ruang induk terhubung (misalnya persegi [0, 1]^2), lalu terapkan kontinuitas surjektif q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2, pita Möbius, botol Klein, dan bola proyeksi RP^2 semuanya terhubung karena merupakan citra kuotien dari [0, 1]^2. Latihan: buktikan ruang kuotien R/Z terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi permukaan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai kembali contoh perekatkan persegi dari Buku 08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari pemisahan eksplisit di torus alih-alih memakai fakta q kontinu surjektif.</p>
  </details>
  <details>
  <summary><h3>E. Topologi kofinit pada himpunan tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh ruang non-Hausdorff yang tetap terhubung berkat besarnya irisan dua himpunan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap ruang dengan topologi kofinit pada himpunan tak hingga X selalu terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Dua himpunan terbuka tak kosong U, V memiliki komplemen berhingga, sehingga komplemen U ∩ V yaitu (X \ U) ∪ (X \ V) juga berhingga; karena X tak hingga, U ∩ V ≠ ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(X tak hingga, T_kofinit) ⇒ setiap U, V ∈ T tak kosong beririsan ⇒ terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap pasangan himpunan terbuka tak kosong pasti saling beririsan (sifat ruang hiperterhubung / irreducible).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R dengan topologi kofinit terhubung meskipun tidak ada interval yang terbuka. Latihan: periksa apakah himpunan tak hingga dengan topologi kofinit tetap terhubung bila satu titik dihapus (ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi Zariski secara mendalam (hanya menyebut analogi hiperterhubung).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 dengan memperlihatkan keterhubungan tidak bergantung pada aksioma Hausdorff. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat terhubung memerlukan ruang menjadi metrisabel atau T_2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Contoh ruang tak terhubung</h2></summary>
<p><strong>Catatan:</strong> Mempelajari spektrum ruang tak terhubung mulai dari dua titik hingga ruang terputus total (totally disconnected).</p>
  <details>
  <summary><h3>A. Ruang diskret dan ruang dengan titik terisolasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bentuk paling ekstrem ketidakberhubungan ketika setiap titik adalah himpunan klopen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ruang diskret dengan |X| ≥ 2 selalu tak terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x ∈ X, singleton {x} terbuka dan tertutup (karena komplemennya gabungan singleton lain), sehingga ({x}, X \ {x}) adalah pemisahan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang diskret |X| ≥ 2 ⇒ tak terhubung (bahkan terputus total).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cukup pilih satu titik terisolasi x dan pisahkan dari sisa ruang X \ {x}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z sebagai subruang R bersifat diskret dan tak terhubung; S^0 = {-1, 1} juga demikian. Latihan: buktikan ruang dengan tepat satu titik terisolasi dan ≥ 2 titik pasti tak terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komponen dari ruang diskret (dirinci di Bab 7).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi lawan langsung dari ruang indiskret di Bab 1.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa ruang diskret dengan tepat 1 titik justru terhubung.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan rasional Q dan irasional R \ Q</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa Q dan R \ Q tak terhubung walau keduanya padat di dalam R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan pemisahan eksplisit memakai titik potong irasional atau rasional.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk Q, ambil α = √2 ∉ Q sehingga U = Q ∩ (-∞, √2) dan V = Q ∩ (√2, ∞) membentuk pemisahan; hal serupa berlaku pada R \ Q dengan titik potong rasional r = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q dan R \ Q tidak memuat satu pun interval tak trivial, sehingga keduanya terputus total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua titik berbeda a &lt; b di Q, selalu ada bilangan irasional α di antara keduanya yang memisahkan a dan b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U = {q ∈ Q : q &lt; √2} bersifat klopen di Q karena titik batas √2 tidak berada di Q. Latihan: tuliskan pemisahan R \ Q yang memisahkan −√2 dan π.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakterisasi topologis Q oleh Sierpiński.</p>
  <h4>Keterkaitan</h4>
  <p>Menekankan pelajaran Bab 1.E bahwa kepadatan tidak menjamin keterhubungan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena Q padat di R dan R terhubung, maka Q juga terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Garis Sorgenfrey R_ℓ (topologi limit bawah)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana memperhalus topologi R menjadi [a, b) menghancurkan keterhubungan garis real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap himpunan basis [a, b) adalah klopen di R_ℓ.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen [a, b) adalah (−∞, a) ∪ [b, ∞), yang merupakan gabungan himpunan terbuka [n, a) dan [b, m) sehingga [a, b) tertutup sekaligus terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R_ℓ, setiap interval [a, b) klopen; R_ℓ terputus total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua titik berbeda x &lt; y di R_ℓ, pemisahan ([x, y), R_ℓ \ [x, y)) memisahkan x dan y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: U = [0, 1) dan V = (−∞, 0) ∪ [1, ∞) memisahkan R_ℓ. Latihan: periksa apakah R_ℓ × R_ℓ juga terputus total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat normalitas bidang Sorgenfrey.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan pengaruh penghalusan topologi terhadap keterhubungan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23 &amp; §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap topologi pada himpunan R otomatis membuat R terhubung.</p>
  </details>
  <details>
  <summary><h3>D. Himpunan Cantor C</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan himpunan Cantor sebagai ruang kompak, tak terhitung, tanpa titik terisolasi, namun terputus total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan alasan topologis mengapa dua titik berbeda di himpunan Cantor selalu dapat dipisahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Antara dua ekspansi basis-3 berbeda x &lt; y di C, selalu ada interval tengah (1/3)^k yang terhapus sehingga titik potong di interval itu memisahkan C menjadi dua himpunan klopen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C = ⋂_{n=0}^∞ C_n memiliki kardinalitas tak terhitung namun tidak memuat satu pun interval berpanjang positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan titik tengah interval yang dibuang pada tahap ke-n untuk memisahkan x dan y di C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik 0 dan 1 di C dipisahkan oleh U = C ∩ (-∞, 1/2) dan V = C ∩ (1/2, ∞). Latihan: buktikan C ∩ [0, 1/3] bersifat klopen di C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kekompakan himpunan Cantor (dibahas di Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan contoh penting ruang terputus total yang tidak diskret. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'terputus total' sama dengan 'diskret' (salah pada Q dan C!).</p>
  </details>
  <details>
  <summary><h3>E. Matriks tak singular GL(n, R)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh alami ruang tak terhubung dalam aljabar dan analisis melalui peta determinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan GL(n, R) tak terhubung memakai kontinuitas fungsi det: GL(n, R) → R \ {0}.</p>
  <h4>Poin bahasan</h4>
  <p>Determinan memetakan GL(n, R) secara kontinu surjektif ke R \ {0} = (-∞, 0) ∪ (0, ∞); prapeta kedua interval tersebut membentuk pemisahan GL^-(n, R) dan GL^+(n, R).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>GL(n, R) = {A : det(A) &lt; 0} ∪ {A : det(A) &gt; 0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kontraposisi teorema citra kontinu (Bab 10): jika f(X) tak terhubung dan f kontinu, maka X tak terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks identitas I ∈ GL^+(n, R) dan matriks refleksi diag(-1, 1, ..., 1) ∈ GL^-(n, R) berada di dua bagian berbeda. Latihan: uji apakah O(n) terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa GL^+(n, R) dan SO(n) terhubung-jalur secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dengan aplikasi nyata teori keterhubungan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memisahkan GL(n, R) dengan melihat tanda satu entri matriks alih-alih determinannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Keterhubungan-jalur</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan pengertian keterhubungan yang lebih intuitif melalui kurva kontinu dari satu titik ke titik lain.</p>
  <details>
  <summary><h3>A. Definisi jalur (path) dan ruang terhubung-jalur</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan jalur kontinu sebagai peta γ: [0, 1] → X beserta syarat awal dan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi eksak path-connectedness pada sembarang ruang topologi.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur dari x ke y adalah fungsi kontinu γ: [0, 1] → X dengan γ(0) = x dan γ(1) = y; ruang X terhubung-jalur jika setiap pasangan titik (x, y) dihubungkan oleh suatu jalur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung-jalur ⇔ ∀ x, y ∈ X, ∃ γ ∈ C([0, 1], X) : γ(0) = x ∧ γ(1) = y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan X terhubung-jalur, cukup konstruksikan γ(t) secara eksplisit dan periksa kontinuitas serta nilai di t = 0 dan t = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R^n, segmen garis γ(t) = (1 − t)x + ty selalu berupa jalur kontinu. Latihan: tuliskan jalur kontinu eksplisit antara dua titik berbeda pada S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mensyaratkan jalur harus injektif (lintasan busur / arc).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tandingan geometris bagi definisi keterhubungan Bab 1. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jalur γ harus berupa fungsi injektif atau kurva mulus terdiferensialkan.</p>
  </details>
  <details>
  <summary><h3>B. Operasi jalur: pembalikan dan penggabungan (concatenation)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa keterhubungan titik oleh jalur bersifat relasi ekuivalensi melalui refleksivitas, simetri, dan transitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jalur konstan, jalur balik γ̄, dan gabungan jalur γ_1 * γ_2 seluruhnya kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur konstan c_x(t) = x; jalur balik γ̄(t) = γ(1 − t); penggabungan memakai Lemma Perekatkan (Pasting Lemma) pada [0, 1/2] dan [1/2, 1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(γ_1 * γ_2)(t) = γ_1(2t) untuk t ∈ [0, 1/2], dan γ_2(2t − 1) untuk t ∈ [1/2, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa syarat kecocokan di titik temu t = 1/2 yaitu γ_1(1) = γ_2(0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jalur dari (−1, 0) ke (1, 0) melalui (0, 1) di R^2 \ {0} diperoleh dengan menggabungkan dua segmen garis. Latihan: buktikan relasi x ~_p y merupakan relasi ekuivalensi pada X.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas asosiatifitas homotopi antar jalur.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar definisi komponen jalur pada Bab 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi selang menjadi [0, 1/2] dan [1/2, 1] saat menggabungkan dua jalur.</p>
  </details>
  <details>
  <summary><h3>C. Himpunan konveks dan berbentuk bintang (star-shaped)</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kelas besar himpunan di R^n yang langsung terhubung-jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan sifat bintang untuk membuktikan keterhubungan-jalur bola dan ruang tertusuk.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan A ⊆ R^n berbentuk bintang terhadap p ∈ A jika untuk setiap x ∈ A, segmen garis dari p ke x berada dalam A; sambungkan x ke y lewat jalur x → p → y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A star-shaped ⇒ A terhubung-jalur (konveks ⇒ star-shaped terhadap setiap titiknya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu titik pusat p ∈ A, lalu rangkai segmen dari x ke p dengan segmen dari p ke y memakai Bab 5.B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gabungan dua sumbu koordinat {(x, y) : xy = 0} tidak konveks tetapi star-shaped terhadap (0, 0), sehingga terhubung-jalur. Latihan: buktikan S^n \ {N} terhubung-jalur (memakai homeomorfisma ke R^n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kontraktif (contractibility) homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat katalog contoh Bab 3.B. Sumber: Willard, S. (1970), General Topology, Bab 8 §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan harus konveks agar terhubung-jalur.</p>
  </details>
  <details>
  <summary><h3>D. Keterhubungan-jalur pada produk dan citra kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan stabilitas sifat terhubung-jalur terhadap peta kontinu dan produk Kartesius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X terhubung-jalur dan f: X → Y kontinu surjektif, maka Y terhubung-jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Diberikan y_1, y_2 ∈ Y, ambil x_1 ∈ f^{-1}(y_1) dan x_2 ∈ f^{-1}(y_2), hubungkan dengan γ di X, maka f ∘ γ menghubungkan y_1 dan y_2 di Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu surjektif ∧ X terhubung-jalur ⇒ Y terhubung-jalur; ∏ X_α terhubung-jalur ⇔ ∀ α, X_α terhubung-jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada produk ∏ X_α, gunakan sifat universal topologi produk: jalur γ(t) = (γ_α(t)) kontinu jika setiap koordinat γ_α kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 = S^1 × S^1 dan ruang proyeksi RP^2 terhubung-jalur. Latihan: buktikan R^2 \ A terhubung-jalur jika A himpunan terhitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lifting jalur (path lifting).</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 2.E dan Bab 10.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa surjektivitas diperlukan agar Y seluruhnya tercakup oleh f(X).</p>
  </details>
  <details>
  <summary><h3>E. Contoh ruang terhubung-jalur berdimensi tinggi dan non-metrik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas daftar contoh ruang terhubung-jalur ke luar R^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ruang kuotien dan topologi kofinit sebagai ruang terhubung-jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Pada himpunan tak hingga X dengan topologi kofinit, ambil dua titik berbeda x, y; setiap fungsi bijektif dari [0, 1] ke subhimpunan tak hingga memuat x dan y bersifat kontinu! (karena prapeta himpunan berhingga adalah himpunan berhingga di [0, 1], yang tertutup!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi injektif γ: [0, 1] → (X, T_kofinit) kontinu bila X tak terhitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta bahwa untuk γ injektif, γ^{-1}(F) untuk F berhingga di X selalu berhingga sehingga tertutup di [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R dengan topologi kofinit terhubung-jalur karena kardinalitas R ≥ |[0, 1]|. Latihan: buktikan bahwa (N, T_kofinit) yang terhitung tidak memuat jalur non-konstan (setiap singleton {n} tertutup, sehingga menurut Teorema Sierpiński [0, 1] tidak dapat dipartisi menjadi terhitung banyak himpunan tertutup tak kosong saling lepas).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas garis panjang (long line) secara lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan kontras tajam terhadap Bab 6. Sumber: Willard, S. (1970), General Topology, Bab 8 §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap jalur kontinu harus berada di ruang Hausdorff.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Hubungan dua jenis keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Membandingkan keterhubungan dan keterhubungan-jalur, termasuk contoh penyangkal klasik yang memisahkan keduanya.</p>
  <details>
  <summary><h3>A. Teorema: terhubung-jalur selalu mengakibatkan terhubung</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan implikasi satu arah dari keterhubungan-jalur ke keterhubungan umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan bukti tiga baris memakai Bab 2.C dan citra kontinu [0, 1].</p>
  <h4>Poin bahasan</h4>
  <p>Ambil titik tetap x_0 ∈ X; untuk tiap x ∈ X ada jalur γ_x dari x_0 ke x; maka X = ⋃_{x ∈ X} γ_x([0, 1]) adalah gabungan ruang terhubung yang semuanya memuat x_0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung-jalur ⇒ X terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan juga bukti lewat kontradiksi: jika X = U ∪ V pemisahan, pilih x ∈ U dan y ∈ V, maka γ^{-1}(U) dan γ^{-1}(V) memisahkan [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: begitu diketahui bola S^n terhubung-jalur, otomatis S^n terhubung. Latihan: tulis ulang bukti memakai karakterisasi fungsi kontinu f: X → {0, 1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim kebalikannya berlaku secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1 dan Bab 5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan implikasi sebagai ekuivalensi 'jika dan hanya jika'.</p>
  </details>
  <details>
  <summary><h3>B. Kurva sinus topologis (topologist's sine curve)</h3></summary>
  <p><strong>Catatan:</strong> Membangun contoh tandingan paling terkenal mengenai ruang terhubung yang gagal terhubung-jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa penutup grafik y = sin(1/x) pada (0, 1] terhubung namun tidak terhubung-jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Definisikan S = {(x, sin(1/x)) : 0 &lt; x ≤ 1} dan S̄ = S ∪ ({0} × [-1, 1]); S adalah citra kontinu (0, 1] sehingga terhubung, maka penutupnya S̄ terhubung oleh Bab 2.B.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S̄ = cl_{R^2}(S) = S ∪ ({0} × [-1, 1]).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan tidak ada jalur γ: [0, 1] → S̄ dari (0, 0) ke (1/π, 0), pilih t_0 = sup {t : γ(t) ∈ {0} × [-1, 1]} lalu buat barisan t_n → t_0^+ dengan koordinat y berosilasi antara +1 dan −1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva sinus topologis juga menjadi contoh ruang yang tidak terhubung-jalur lokal pada titik-titik {0} × [-1, 1]. Latihan: verifikasi bahwa (0, y) ∈ cl_{R^2}(S) untuk setiap y ∈ [-1, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Warsaw circle secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 2.B secara langsung untuk membentuk contoh penyangkal. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira S̄ memiliki pemisahan S dan {0} × [-1, 1] (keduanya tidak terbuka di S̄!).</p>
  </details>
  <details>
  <summary><h3>C. Sisir topologis (comb space) dan variasinya</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ruang yang terhubung-jalur secara global namun gagal terhubung-jalur lokal pada titik-titik tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan perilaku comb space dari topologist's sine curve.</p>
  <h4>Poin bahasan</h4>
  <p>Comb space K = ([0, 1] × {0}) ∪ ({0} × [0, 1]) ∪ ⋃_{n=1}^∞ ({1/n} × [0, 1]) terhubung-jalur karena semua gigi bertemu di alas [0, 1] × {0}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Deleted comb space K_d = K \ ({0} × (0, 1)) tetap terhubung tetapi gagal terhubung-jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan titik (0, 1) tidak dapat disambungkan ke (1, 0) di K_d dengan jalur kontinu, namun (0, 1) tetap berada di penutup gigi {1/n} × [0, 1].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan K (terhubung-jalur) dan K_d (hanya terhubung). Latihan: sketsa lingkungan kecil sekitar (0, 1) pada K untuk melihat tidak adanya lingkungan terhubung yang termuat di bola radius 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strong deformation retract pada comb space.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi bagi keterhubungan lokal pada Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keterhubungan-jalur otomatis menjamin keterhubungan-jalur lokal.</p>
  </details>
  <details>
  <summary><h3>D. Kapan kedua pengertian tersebut menjadi ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan syarat tambahan keterhubungan-jalur lokal agar keterhubungan menjamin keterhubungan-jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan teorema bahwa ruang terhubung dan terhubung-jalur lokal pasti terhubung-jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap komponen jalur bersifat terbuka bila X terhubung-jalur lokal; karena komplemennya gabungan komponen jalur lain (juga terbuka), maka setiap komponen jalur klopen sehingga hanya ada satu komponen jalur bila X terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(X terhubung ∧ X terhubung-jalur lokal) ⇒ X terhubung-jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan P(x) (komponen jalur x) terbuka dengan mengambil lingkungan terhubung-jalur U sekitar tiap y ∈ P(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap himpunan terbuka terhubung U ⊆ R^n otomatis terhubung-jalur karena bola terbuka B(x, r) ⊆ U selalu terhubung-jalur! Latihan: terapkan teorema ini pada manifold topologis terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas syarat ruang Peano.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 langsung ke Bab 8 dan Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa syarat 'terhubung-jalur lokal' (bukan sekadar 'terhubung lokal') diperlukan untuk implikasi ini.</p>
  </details>
  <details>
  <summary><h3>E. Contoh ruang terbuka terhubung vs tertutup terhubung di R^n</h3></summary>
  <p><strong>Catatan:</strong> Meringkas perbedaan praktis saat bekerja dengan domain terbuka versus himpunan tertutup di R^n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memutuskan dengan cepat kapan keterhubungan dan keterhubungan-jalur sama di R^n.</p>
  <h4>Poin bahasan</h4>
  <p>Domain terbuka U ⊆ R^n terhubung ⇔ U terhubung-jalur (bahkan polygonal path-connected); tetapi untuk himpunan tertutup seperti kurva sinus topologis S̄, implikasi balik gagal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ⊆ R^n terbuka: U terhubung ⇔ U terhubung-jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keterbukaan himpunan terlebih dahulu sebelum menyamakan kedua konsep.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: S^1 dan D̄^2 keduanya tertutup dan kebetulan terhubung-jalur, sedangkan S̄ tertutup dan gagal. Latihan: berikan contoh domain terbuka tak konveks yang terhubung-jalur di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori fungsi kompleks (Cauchy).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dengan aturan praktis analisis. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi ekuivalensi 'terhubung ⇔ terhubung-jalur' ke semua himpunan tertutup di R^2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Komponen ruang</h2></summary>
<p><strong>Catatan:</strong> Memecah sembarang ruang topologi menjadi partisi potongan-potongan terhubung terbesar.</p>
  <details>
  <summary><h3>A. Relasi ekuivalensi keterhubungan pada X</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan relasi x ~ y jika terdapat subruang terhubung C ⊆ X yang memuat x sekaligus y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan refleksivitas, simetri, dan transitivitas relasi keterhubungan.</p>
  <h4>Poin bahasan</h4>
  <p>Refleksif memakai singleton {x}; simetri jelas; transitif memakai Bab 2.C pada C_1 ∪ C_2 yang beririsan di y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x ~ y ⇔ ∃ C ⊆ X terhubung dengan x, y ∈ C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelas ekuivalensi C(x) = {y ∈ X : x ~ y} disebut komponen terhubung (connected component) yang memuat x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R \ {0}, terdapat dua kelas ekuivalensi yaitu (−∞, 0) dan (0, ∞). Latihan: tentukan semua komponen dari [0, 1] ∪ (2, 3) ∪ {5}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kuasi-komponen (irisan semua himpunan klopen yang memuat x).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadikan partisi formal dari gagasan keterhubungan Bab 1. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen hanya terdefinisi untuk ruang metrik.</p>
  </details>
  <details>
  <summary><h3>B. Komponen sebagai subruang terhubung maksimal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap komponen C(x) sendiri terhubung dan tidak termuat secara ketat dalam subruang terhubung yang lebih besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan kesetaraan antara definisi kelas ekuivalensi dan definisi maksimalitas.</p>
  <h4>Poin bahasan</h4>
  <p>C(x) adalah gabungan semua subruang terhubung yang memuat x; menurut Bab 2.C, C(x) terhubung; bila D ⊇ C(x) terhubung, maka semua y ∈ D memenuhi x ~ y sehingga D = C(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C komponen X ⇔ C terhubung ∧ (C ⊆ D ⊆ X, D terhubung ⇒ D = C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk memverifikasi A adalah sebuah komponen, buktikan (1) A terhubung, dan (2) tiap superset ketat B ⊃ A tak terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dalam X = R \ {0, 1}, interval (0, 1) terhubung maksimal sehingga merupakan satu komponen. Latihan: buktikan dua komponen berbeda selalu saling lepas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kardinalitas banyaknya komponen (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 7.A dengan sifat maksimal. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan langkah maksimalitas dan menyebut sembarang subruang terhubung sebagai komponen.</p>
  </details>
  <details>
  <summary><h3>C. Ketertutupan setiap komponen di ruang X</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat fundamental bahwa setiap komponen terhubung selalu merupakan himpunan tertutup di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan Bab 2.B untuk menyimpulkan cl_X(C) = C.</p>
  <h4>Poin bahasan</h4>
  <p>Karena C terhubung, penutupnya cl_X(C) juga terhubung (Bab 2.B); karena C ⊆ cl_X(C) dan C maksimal, haruslah cl_X(C) = C.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap komponen C dari X, C selalu tertutup di X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah berasumsi C terbuka bila komponen berjumlah tak hingga!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada Q, tiap singleton {q} adalah komponen yang tertutup di Q, namun {q} tidak terbuka di Q. Latihan: buktikan jika X hanya memiliki berhingga banyak komponen, maka setiap komponen otomatis terbuka (klopen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim keterbukaan komponen di ruang umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi sifat pembeda tajam terhadap Bab 8 (komponen jalur tidak selalu tertutup). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan setiap komponen selalu terbuka seperti pada kasus komponen berhingga.</p>
  </details>
  <details>
  <summary><h3>D. Ruang terputus total (totally disconnected)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ruang yang semua komponen terhubungnya berupa himpunan titik tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan ruang terputus total dari ruang diskret.</p>
  <h4>Poin bahasan</h4>
  <p>X terputus total jika setiap komponen C(x) = {x}; setiap ruang diskret terputus total, tetapi kebalikannya gagal (Q, R \ Q, C, dan R_ℓ).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X totally disconnected ⇔ ∀ x ∈ X, C(x) = {x}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan untuk dua titik berbeda x ≠ y, ada pemisahan (U, V) bagi X dengan x ∈ U dan y ∈ V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor C adalah ruang kompak metrisabel terputus total tanpa titik terisolasi. Latihan: buktikan produk sewenang-wenang ruang terputus total tetap terputus total.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang berdimensi nol (zero-dimensional) secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kembali contoh-contoh Bab 4 di bawah satu istilah baku. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap singleton dalam ruang terputus total harus terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Invariansi topologis banyaknya komponen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa homeomorfisma memetakan komponen secara bijektif ke komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan jumlah komponen sebagai invarian topologis untuk membuktikan dua ruang tidak homeomorfik.</p>
  <h4>Poin bahasan</h4>
  <p>Jika h: X → Y homeomorfisma, maka C komponen di X ⇔ h(C) komponen di Y; akibatnya |π_0(X)| = |π_0(Y)|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ≅ Y ⇒ komponen(X) berkorespondensi 1-1 dengan komponen(Y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hapus satu titik (cut-point) dari X dan Y; jika jumlah komponen hasil penghapusan berbeda, maka X ≇ Y!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R tidak homeomorfik dengan R^2 karena menghapus 1 titik memutus R menjadi 2 komponen, sedangkan R^2 \ {p} tetap 1 komponen. Latihan: buktikan interval [0, 1] tidak homeomorfik dengan S^1 memakai penghapusan satu titik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invariansi dimensi Brouwer umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dengan teknik pembeda ruang paling populer (mengait ke Buku 10). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa menghapus titik yang tepat (misal titik interior bukan titik ujung) dapat membedakan [0, 1) dari [0, 1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Komponen jalur</h2></summary>
<p><strong>Catatan:</strong> Mempelajari partisi ruang berdasarkan keterhubungan-jalur beserta sifat keterbukaannya dan perbandingannya dengan komponen.</p>
  <details>
  <summary><h3>A. Relasi ekuivalensi jalur dan definisi komponen jalur</h3></summary>
  <p><strong>Catatan:</strong> Membentuk partisi X ke dalam kelas-kelas ekuivalensi jalur (path components).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi P(x) dan himpunan komponen jalur π_0(X).</p>
  <h4>Poin bahasan</h4>
  <p>Berdasarkan Bab 5.B, x ~_p y jika ada jalur dari x ke y adalah relasi ekuivalensi; kelas P(x) = {y ∈ X : x ~_p y} disebut komponen jalur dari x.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P(x) adalah subruang terhubung-jalur maksimal yang memuat x.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan dua titik dapat dihubungkan jalur untuk menyatukan mereka ke komponen jalur yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada GL(n, R), dua komponen jalurnya adalah GL^+(n, R) dan GL^-(n, R). Latihan: tentukan semua komponen jalur dari R^2 \ (sumbu-x).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur grup pada π_0 untuk grup topologis.</p>
  <h4>Keterkaitan</h4>
  <p>Sejajar dengan Bab 7.A namun memakai relasi jalur. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan begitu saja komponen jalur dengan komponen terhubung pada ruang sewenang-wenang.</p>
  </details>
  <details>
  <summary><h3>B. Setiap komponen jalur termuat di satu komponen terhubung</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa partisi komponen jalur merupakan penghalusan (refinement) dari partisi komponen terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan hubungan inklusi P(x) ⊆ C(x) bagi setiap titik x ∈ X.</p>
  <h4>Poin bahasan</h4>
  <p>Karena P(x) terhubung-jalur, maka P(x) terhubung (Bab 6.A); karena x ∈ P(x) dan C(x) adalah komponen terhubung maksimal yang memuat x, haruslah P(x) ⊆ C(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ x ∈ X, P(x) ⊆ C(x); setiap C(x) adalah gabungan disjoin komponen-komponen jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah komponen jalur versus jumlah komponen terhubung untuk mengidentifikasi ruang patologis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada kurva sinus topologis S̄, hanya ada 1 komponen terhubung (S̄ sendiri), namun terdapat 2 komponen jalur: S dan {0} × [-1, 1]! Latihan: verifikasi apakah P((0, 0)) tertutup di S̄.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contoh Warsaw circle.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas contoh Bab 6.B dalam bahasa partisi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan P(x) selalu sama dengan C(x) bila X terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Komponen jalur tidak selalu tertutup maupun terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh komponen jalur yang gagal tertutup sekaligus gagal terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menekankan perbedaan sifat topologis antara komponen (selalu tertutup) dan komponen jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kurva sinus topologis S̄, komponen jalur S = {(x, sin(1/x))} terbuka di S̄ namun TIDAK tertutup karena cl(S) = S̄; sebaliknya komponen jalur L = {0} × [-1, 1] tertutup namun TIDAK terbuka di S̄.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan C(x) yang selalu tertutup, P(x) bisa gagal tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa sifat keterhubungan-jalur lokal sebelum menganggap P(x) terbuka atau tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: periksa apakah ada komponen jalur yang tidak terbuka dan tidak tertutup sekaligus (misal pada kurva sinus ganda). Latihan: buktikan jika setiap P(x) terbuka, maka setiap P(x) juga otomatis tertutup (klopen).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi kuotien X/~_p.</p>
  <h4>Keterkaitan</h4>
  <p>Mempertegas kontras terhadap Bab 7.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan cl(P(x)) = P(x) memakai analogi Bab 7.C (gagal karena penutup ruang terhubung-jalur tidak selalu terhubung-jalur!).</p>
  </details>
  <details>
  <summary><h3>D. Invariansi komponen jalur oleh homeomorfisma</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa peta kontinu membawa komponen jalur ke dalam komponen jalur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa homeomorfisma menginduksi bijeksi π_0(X) → π_0(Y).</p>
  <h4>Poin bahasan</h4>
  <p>Jika f: X → Y kontinu dan γ jalur dari x_1 ke x_2, maka f ∘ γ jalur dari f(x_1) ke f(x_2), sehingga f(P(x)) ⊆ P(f(x)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu ⇒ ada peta terinduksi f_*: π_0(X) → π_0(Y); X ≅ Y ⇒ |π_0(X)| = |π_0(Y)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan jumlah komponen jalur sebagai pembeda ruang selain jumlah komponen terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kurva sinus topologis S̄ (2 komponen jalur) tidak homeomorfik dengan interval [0, 1] (1 komponen jalur) meskipun keduanya terhubung! Latihan: buktikan f_* bersifat fungtorial (g ∘ f)_* = g_* ∘ f_*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kategori homotopi secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat komponen jalur dengan klasifikasi Buku 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira peta kontinu surjektif harus melestarikan jumlah komponen jalur (bisa menyusut/menyatukan komponen).</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan kasus khusus: ruang terbuka di R^n dan manifold</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan situasi ideal ketika P(x) dan C(x) berimpit dan keduanya klopen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan kriteria ekuivalensi pada analisis real dan geometri dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ruang terhubung-jalur lokal (seperti himpunan terbuka di R^n dan manifold), setiap P(x) terbuka, sehingga klopen, dan berimpit dengan C(x).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung-jalur lokal ⇒ ∀ x ∈ X, P(x) = C(x) dan bersifat klopen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi lingkungan bola kecil terhubung-jalur untuk memastikan partisi ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan terbuka U ⊆ R^2 berupa gabungan disjoin paling banyak terhitung dari komponen jalur terbuka. Latihan: mengapa komponen dari U ⊆ R^2 terbuka maksimal terhitung? (Karena tiap komponen memuat titik berkoordinat rasional!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi manifold.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 menuju definisi formal sifat lokal pada Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa himpunan komponen terbuka disjoin di ruang separabel seperti R^n paling banyak terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Keterhubungan lokal</h2></summary>
<p><strong>Catatan:</strong> Mempelajari sifat keterhubungan dan keterhubungan-jalur pada skala lingkungan kecil di sekitar setiap titik.</p>
  <details>
  <summary><h3>A. Definisi ruang terhubung lokal (locally connected)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan keberadaan basis lingkungan terhubung pada setiap titik x ∈ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat 'terhubung' (global) dari 'terhubung lokal' (basis lingkungan).</p>
  <h4>Poin bahasan</h4>
  <p>X terhubung lokal di x jika untuk setiap lingkungan terbuka U yang memuat x, terdapat lingkungan terbuka V yang terhubung dengan x ∈ V ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X locally connected ⇔ T_X memiliki basis yang terdiri dari himpunan terbuka terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah setiap titik x dan sembarang bola/lingkungan terbuka U memuat sub-lingkungan terbuka terhubung V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^n terhubung lokal karena bola terbuka terhubung membentuk basis; ruang diskret terhubung lokal karena {x} terbuka dan terhubung! Latihan: berikan bukti bahwa R \ {0} terhubung lokal walau tak terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keterhubungan di suatu titik saja (connected im kleinen).</p>
  <h4>Keterkaitan</h4>
  <p>Memisahkan sifat lokal dari sifat global. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 'terhubung lokal' menuntut ruang menjadi terhubung secara global (salah pada ruang diskret dan R \ {0}!).</p>
  </details>
  <details>
  <summary><h3>B. Definisi ruang terhubung-jalur lokal (locally path-connected)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan keberadaan basis lingkungan terbuka yang terhubung-jalur pada tiap titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi keterhubungan-jalur lokal sebagai syarat kuat bagi ekuivalensi Bab 6.D.</p>
  <h4>Poin bahasan</h4>
  <p>X terhubung-jalur lokal di x jika setiap lingkungan terbuka U memuat x memiliki lingkungan terbuka V terhubung-jalur dengan x ∈ V ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X locally path-connected ⇒ X locally connected.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada ruang metrik, cukup periksa bola B(x, r) atau lingkungan lebih kecil di dalam B(x, r) yang terhubung-jalur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap bola terbuka di R^n terhubung-jalur, sehingga setiap subruang terbuka R^n terhubung-jalur lokal. Latihan: periksa apakah Q terhubung lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang terhubung-lokal-sederhana (semilocally simply connected).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari Bab 9.A ke teorema komponen terbuka. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'terhubung' ditambah 'terhubung lokal' sudah cukup untuk menjamin 'terhubung-jalur' (gagal secara umum, lihat counterexample non-metrik).</p>
  </details>
  <details>
  <summary><h3>C. Karakterisasi melalui keterbukaan komponen himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan teorema Munkres 25.3 tentang ciri global keterhubungan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengubah definisi lokal ε-lingkungan menjadi syarat keterbukaan komponen setiap subruang terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>X terhubung lokal ⇔ untuk setiap himpunan terbuka U ⊆ X, setiap komponen terhubung dari U terbuka di X; pernyataan serupa berlaku untuk komponen jalur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X locally connected ⇔ (U ∈ T_X ∧ C komponen U) ⇒ C ∈ T_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah (⇒), ambil x ∈ C; pilih lingkungan terbuka terhubung V dengan x ∈ V ⊆ U; karena V terhubung, V ⊆ C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap himpunan terbuka U ⊆ R adalah gabungan disjoin terhitung dari interval-interval terbuka. Latihan: gunakan hasil ini untuk membuktikan bahwa ruang terhubung lokal memiliki semua komponen global yang klopen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pewarisan ke himpunan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat bukti utama pada Bab 8.E dan Bab 17. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa kata 'terbuka' dan mengira komponen subruang tertutup juga harus terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Contoh ruang gagal terhubung lokal: comb space</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa comb space K gagal terhubung lokal di titik-titik pada gigi kiri selain alas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan secara eksplisit tidak adanya lingkungan terbuka terhubung di dalam bola kecil sekitar (0, 1).</p>
  <h4>Poin bahasan</h4>
  <p>Pada K, ambil U = K ∩ B((0, 1), 1/2); setiap lingkungan terbuka V ⊆ U yang memuat (0, 1) pasti memotong tak hingga gigi vertikal {1/n} × (1/2, 1] yang tidak saling tersambung di dalam U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>K terhubung-jalur (global), namun TIDAK terhubung lokal di (0, y) untuk semua y ∈ (0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan argumen garis pemisah horizontal y = c untuk memotong sebuah gigi dari (0, 1) di dalam V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap titik (x, y) di comb space dengan x &gt; 0 atau y = 0 memiliki lingkungan lokal baik, hanya segmen {0} × (0, 1] yang bermasalah. Latihan: bandingkan kegagalan lokal pada comb space dan topologist's sine curve.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Hawaiian earring secara teknis.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus Bab 6.B dan 6.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat global yang lebih kuat (terhubung-jalur) otomatis menghasilkan sifat lokal yang baik.</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas sifat lokal terhadap subruang terbuka dan peta kuotien</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konstruksi topologi mana yang melestarikan keterhubungan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa subruang terbuka dan citra kuotien mempertahankan sifat lokal, namun citra kontinu biasa bisa gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X terhubung lokal dan U ⊆ X terbuka, maka U terhubung lokal; jika q: X → Y peta kuotien, maka setiap prapeta komponen himpunan terbuka di Y adalah gabungan komponen di X yang terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X locally connected ⇒ U terbuka dan ruang kuotien X/~ juga locally connected.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan bahwa subruang tertutup dari ruang terhubung lokal (seperti comb space di R^2!) TIDAK selalu terhubung lokal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: R^2 terhubung lokal, tetapi subruang tertutupnya K (comb space) dan S̄ (sine curve) gagal terhubung lokal. Latihan: buktikan produk berhingga dua ruang terhubung lokal tetap terhubung lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Hahn–Mazurkiewicz.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 sebelum membahas citra kontinu global Bab 10. Sumber: Willard, S. (1970), General Topology, Bab 8 §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keterhubungan lokal adalah sifat herediter bagi semua subruang (gagal pada subruang tertutup!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Citra ruang terhubung</h2></summary>
<p><strong>Catatan:</strong> Membuktikan teorema pelestarian keterhubungan oleh peta kontinu beserta akibat pentingnya pada analisis.</p>
  <details>
  <summary><h3>A. Teorema citra kontinu ruang terhubung</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa peta kontinu tidak dapat memutus satu ruang terhubung menjadi dua potongan terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika X terhubung dan f: X → Y kontinu, maka f(X) terhubung di Y.</p>
  <h4>Poin bahasan</h4>
  <p>Anggap f(X) = U ∪ V adalah pemisahan; bentuk prapeta A = f^{-1}(U) ∩ X dan B = f^{-1}(V) ∩ X; keduanya terbuka tak kosong saling lepas di X, kontradiksi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(X terhubung ∧ f kontinu) ⇒ f(X) terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membatasi ruang target, ganti kodomain menjadi subruang f(X) sehingga f: X → f(X) kontinu surjektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: citra kontinu interval [0, 2π] oleh t ↦ (cos t, sin t) langsung membuktikan S^1 terhubung. Latihan: buktikan bahwa jika f: R → Z kontinu, maka f konstan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim bahwa prapeta himpunan terhubung pasti terhubung (salah! lihat Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti bukti bagi seluruh sisa Bab 10 dan Bab 17. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa yang dijamin terhubung adalah citra f(X), bukan seluruh kodomain Y jika f tidak surjektif.</p>
  </details>
  <details>
  <summary><h3>B. Teorema Nilai Antara (Intermediate Value Theorem) umum</h3></summary>
  <p><strong>Catatan:</strong> Menggeneralisasi IVT kalkulus dari interval [a, b] ke sembarang ruang topologi terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa peta kontinu bernilai real pada ruang terhubung selalu melewati seluruh nilai antara f(a) dan f(b).</p>
  <h4>Poin bahasan</h4>
  <p>Jika X terhubung dan f: X → R kontinu dengan f(a) &lt; r &lt; f(b), maka f(X) terhubung di R sehingga berupa interval (Bab 3.A); karena f(a), f(b) ∈ f(X), maka r ∈ f(X).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(X terhubung ∧ f: X → R kontinu ∧ f(a) &lt; r &lt; f(b)) ⇒ ∃ c ∈ X : f(c) = r.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan untuk membuktikan keberadaan solusi persamaan g(x) = 0 pada domain abstrak seperti S^1 atau matriks GL^+(n, R).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: terdapat titik antipodal pada S^1 yang suhunya sama (g(x) = f(x) − f(−x) pada S^1). Latihan: buktikan bahwa setiap polinom berderajat ganjil atas R mempunyai minimal satu akar real.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Borsuk–Ulam dimensi tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.A dan Bab 10.A langsung ke aplikasi klasik. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menerapkan IVT pada ruang tak terhubung seperti R \ {0} (gagal pada f(x) = 1/x).</p>
  </details>
  <details>
  <summary><h3>C. Teorema titik tetap satu dimensi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan keberadaan titik tetap bagi setiap fungsi kontinu dari [0, 1] ke dirinya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan IVT umum pada fungsi selisih g(x) = f(x) − x.</p>
  <h4>Poin bahasan</h4>
  <p>Karena f([0, 1]) ⊆ [0, 1], maka g(0) = f(0) ≥ 0 dan g(1) = f(1) − 1 ≤ 0; jika tidak ada kesamaan, IVT menjamin ada c ∈ (0, 1) dengan g(c) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ f ∈ C([0, 1], [0, 1]), ∃ c ∈ [0, 1] : f(c) = c.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah masalah persamaan f(x) = x menjadi masalah mencari akar g(x) = f(x) − x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = cos(x) pada [0, 1], g(0) = 1 &gt; 0 dan g(1) ≈ −0,46 &lt; 0, sehingga ada titik tetap di (0, 1). Latihan: berikan contoh fungsi kontinu f: (0, 1) → (0, 1) tanpa titik tetap (f(x) = x^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Titik Tetap Brouwer di dimensi n ≥ 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan akibat cepat Bab 10.B pada interval kompak. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira teorema titik tetap juga berlaku pada interval terbuka (0, 1) atau gabungan [0, 1] ∪ [2, 3].</p>
  </details>
  <details>
  <summary><h3>D. Ketidakhomeomorfikan ruang memakai peta kontinu dan citra</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pemotongan titik dan Teorema Citra Kontinu untuk membedakan ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan S^1 tidak homeomorfik dengan R maupun [0, 1].</p>
  <h4>Poin bahasan</h4>
  <p>Jika h: S^1 → R homeomorfisma, hapus satu titik p ∈ S^1; S^1 \ {p} masih terhubung, namun h(S^1 \ {p}) = R \ {h(p)} tak terhubung, kontradiksi!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X ≅ Y ⇒ ∀ p ∈ X, X \ {p} terhubung ⇔ Y \ {h(p)} terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah titik potong (cut-point) yang memutus keterhubungan masing-masing ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: huruf 'T' memiliki 1 titik yang bila dihapus memutus ruang menjadi 3 komponen, sedangkan [0, 1] paling banyak 2 komponen sehingga T ≇ [0, 1]. Latihan: bedakan huruf 'X' dan 'Y' secara topologis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invariansi jumlah dimensi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas teknik Bab 7.E memakai kontinuitas. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua titik di X harus menjadi titik potong; cukup bandingkan titik maksimum atau eksistensi titik potong.</p>
  </details>
  <details>
  <summary><h3>E. Sifat peta kontinu terhadap fungsi bernilai Z atau ruang diskret</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan ketunggalan nilai fungsi kontinu dari ruang terhubung ke ruang terputus total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan setiap fungsi kontinu dari ruang terhubung ke Q atau R_ℓ adalah fungsi konstan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika f: X → Y kontinu, X terhubung, dan Y terputus total, maka f(X) adalah subruang terhubung di Y sehingga harus termuat dalam satu komponen tunggal {y_0}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(X terhubung ∧ Y totally disconnected ∧ f kontinu) ⇒ f konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai fakta bahwa komponen tunggal pada ruang terputus total adalah singleton.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap peta kontinu f: S^1 → Q harus konstan (misalnya selalu bernilai 3/4). Latihan: tentukan semua fungsi kontinu f: R^2 → Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema lifting ruang peliput.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dengan generalisasi Bab 1.D. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Q tidak bisa menjadi kodomain konstan karena Q padat di R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel pemeriksaan keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Menyusun matriks evaluasi terpadu untuk 10+ ruang standar terhadap empat sifat keterhubungan utama.</p>
  <details>
  <summary><h3>A. Kolom evaluasi: terhubung, terhubung-jalur, lokal, dan komponen</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan empat kriteria baku pada tabel rujukan lintas ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang kerangka tabel perbandingan yang seragam dan mudah dipindai.</p>
  <h4>Poin bahasan</h4>
  <p>Empat indikator: (1) Terhubung, (2) Terhubung-jalur, (3) Terhubung lokal, (4) Terhubung-jalur lokal; ditambah kolom catatan jumlah komponen.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tipe evaluasi biner (Ya/Tidak) disertai pengecualian titik bila relevan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan logis: uji terhubung-jalur lokal dulu karena paling kuat, lalu periksa relasi implikasinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk R^n semua empat indikator bernilai Ya dengan 1 komponen. Latihan: lengkapi baris kosong bagi ruang torus T^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kolom kekompakan (dibahas di Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan seluruh definisi Bab 1, 5, 7, 8, dan 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23–25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan kolom 'terhubung' dengan 'terhubung lokal'.</p>
  </details>
  <details>
  <summary><h3>B. Baris ruang metrik baku: R, [0,1], S^n, R^n \ {0}, Q, dan C</h3></summary>
  <p><strong>Catatan:</strong> Mengisi nilai audit untuk enam ruang metrik dasar paling sering muncul di soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi konsistensi hasil Bab 3 dan Bab 4 dalam satu pandangan.</p>
  <h4>Poin bahasan</h4>
  <p>R, [0,1], S^n (n ≥ 1), R^n \ {0} (n ≥ 2): semua Ya. Q dan himpunan Cantor C: semua Tidak (terputus total, komponen berupa singleton).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R \ {0}: Terhubung=Tidak, Terhubung-jalur=Tidak, Lokal=Ya, Jalur-Lokal=Ya (2 komponen).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah tiap titik punya basis lingkungan bola terbuka yang tetap berada di dalam ruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Q, setiap lingkungan terbuka memuat dua titik yang terpisah oleh irasional sehingga lokal gagal. Latihan: tambahkan baris bagi GL(2, R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik p-adik secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Memadatkan isi Bab 3–4 untuk ulangan cepat. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23–25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menandai Q sebagai 'terhubung lokal' karena bola di R terhubung (padahal bola di Q terputus!).</p>
  </details>
  <details>
  <summary><h3>C. Baris ruang patologis: S̄, K, K_d, R_ℓ, dan diskret</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perilaku lima ruang non-standar dalam tabel pemeriksaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat sekilas perbedaan S̄ (terhubung, bukan jalur), K (jalur, bukan lokal), dan R_ℓ (terputus total, bukan lokal).</p>
  <h4>Poin bahasan</h4>
  <p>S̄ (sine curve): Ya/Tidak/Tidak/Tidak (1 C, 2 P). K (comb): Ya/Ya/Tidak/Tidak (1 C, 1 P). K_d (deleted comb): Ya/Tidak/Tidak/Tidak (1 C, 2 P). R_ℓ: Tidak/Tidak/Tidak/Tidak. Diskret (|X|≥2): Tidak/Tidak/Ya/Ya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perbedaan kolom harus dapat dijelaskan dengan satu contoh titik atau satu pemisahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan baris K dan S̄ sebagai pasangan penguji implikasi saat lupa arah teorema.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ruang diskret adalah contoh utama ruang tak terhubung yang tetap terhubung-jalur lokal. Latihan: verifikasi keempat nilai untuk ruang indiskret (|X| ≥ 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan topologi order pada R^2 (lexicographic order).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rujukan cepat bagi Bab 12 dan latihan Bab 13–14. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24–25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang terputus total selalu gagal terhubung lokal (gagal pada ruang diskret!).</p>
  </details>
  <details>
  <summary><h3>D. Tabel pelestarian oleh konstruksi: subruang, produk, kuotien, dan peta</h3></summary>
  <p><strong>Catatan:</strong> Merangkum operasi topologi mana yang menjaga keterhubungan, jalur, dan sifat lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencegah pemakaian teorema pewarisan yang salah saat mengerjakan pembuktian.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang umum: semua gagal. Subruang terbuka: lokal Ya. Produk sewenang-wenang: terhubung &amp; jalur Ya, lokal hanya berhingga (atau semua kecuali berhingga terhubung). Citra kontinu: terhubung &amp; jalur Ya, lokal Tidak. Kuotien: semua Ya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas sifat bergantung pada jenis konstruksi (subruang, produk, citra, kuotien).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rujuk baris tabel ini sebelum mengklaim sifat otomatis turun ke subruang atau naik ke produk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: citra kuotien melestarikan ketiga sifat (terhubung, jalur, lokal). Latihan: berikan contoh subruang dari R yang gagal terhubung dan gagal terhubung lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat kompak (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 08 (konstruksi) dengan Buku 11 (keterhubungan). Sumber: Willard, S. (1970), General Topology, Bab 8 §26–27.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira citra kontinu selalu melestarikan keterhubungan lokal.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa sebelum menjawab soal pembuktian</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alur kerja 4 langkah untuk memilih metode pembuktian keterhubungan paling singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membiasakan pembaca memeriksa jalur tercepat (citra/penutup/produk) sebelum mencoba kontradiksi mentah.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan: (1) Bisakah ditulis sebagai citra kontinu ruang terhubung? (2) Bisakah ditulis sebagai penutup? (3) Gabungan beririsan? (4) Produk? Jika gagal, baru gunakan definisi pemisahan (U, V).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist diagnostik 4 tingkat pembuktian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan juga saat membuktikan tak terhubung: adakah peta kontinu ke ruang tak terhubung seperti R \ {0} atau {0, 1}?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk membuktikan S^1 terhubung, langkah (1) selesai dalam 1 kalimat memakai t ↦ (cos t, sin t). Latihan: pilih langkah tercepat untuk membuktikan {(x, y) : x^2 + y^2 ≥ 1} terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan rigor penulisan bukti formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju katalog miskonsepsi Bab 12. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membangun argumen kontradiksi panjang padahal ruang adalah citra kontinu dari [0, 1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Membongkar lima jebakan penalaran paling sering terjadi saat membuktikan atau menyangkal keterhubungan.</p>
  <details>
  <summary><h3>A. Mengira irisan dua himpunan terhubung selalu terhubung</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh tandingan geometris bahwa irisan A ∩ B dapat terputus menjadi dua bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membantah klaim salah 'A, B terhubung ⇒ A ∩ B terhubung'.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil dua lengkungan setengah lingkaran atas dan bawah pada S^1 yang saling bertumpuk tipis di sekitar (−1, 0) dan (1, 0); masing-masing terhubung tetapi irisannya terdiri dari dua busur disjoin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A, B terhubung ⇏ A ∩ B terhubung (bahkan jika A ∩ B ≠ ∅).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pula dua interval melingkar atau dua pita berbentuk huruf U yang disusun berhadapan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada S^1, U_1 = S^1 \ {(0, −1)} dan U_2 = S^1 \ {(0, 1)} keduanya terhubung, namun U_1 ∩ U_2 = S^1 \ {(0, ±1)} terpecah menjadi dua komponen! Latihan: cari contoh di R^2 menggunakan dua himpunan tertutup tak konveks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengecualian untuk himpunan konveks di R^n (irisan konveks tetap konveks).</p>
  <h4>Keterkaitan</h4>
  <p>Menyeimbangkan aturan gabungan Bab 2.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan sifat irisan himpunan konveks dengan sifat irisan sembarang himpunan terhubung.</p>
  </details>
  <details>
  <summary><h3>B. Mengira prapeta himpunan terhubung oleh peta kontinu terhubung</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan contoh tandingan fungsi f(x) = x^2 dan proyeksi diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan prapeta f^{-1}(B) bisa terputus meskipun f kontinu dan B terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Pada f(x) = x^2 dari R ke R, himpunan B = [1, 4] terhubung namun f^{-1}([1, 4]) = [−2, −1] ∪ [1, 2] tak terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu ∧ B terhubung ⇏ f^{-1}(B) terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan f(x) = sin(x) dengan B = {0} (prapeta = πZ) atau f(x) = x^2 dengan B = [1, 4].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f: R^2 → R, f(x, y) = x^2 − y^2, prapeta f^{-1}({1}) adalah hiperbola dengan dua cabang terpisah! Latihan: sebutkan syarat tambahan (misal f homeomorfisma) agar prapeta tetap terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas monotone maps.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan arah maju (Bab 10.A) dari arah mundur. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kata 'kontinu' otomatis mengawetkan keterhubungan saat mengambil prapeta f^{-1}.</p>
  </details>
  <details>
  <summary><h3>C. Mengira interior himpunan terhubung tetap terhubung</h3></summary>
  <p><strong>Catatan:</strong> Membongkar kesalahan analogi terhadap Bab 2.B (penutup himpunan terhubung).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan contoh dua cakram tertutup yang bersinggungan di satu titik.</p>
  <h4>Poin bahasan</h4>
  <p>Ambil A = B̄((−1, 0), 1) ∪ B̄((1, 0), 1) ⊆ R^2; A terhubung karena beririsan di (0, 0), namun int_{R^2}(A) = B((−1, 0), 1) ∪ B((1, 0), 1) kehilangan titik (0, 0) sehingga tak terhubung!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A terhubung ⇏ int_X(A) terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuklah dua daerah tertutup beririsan pada tepat satu titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: demikian pula pada garis real tidak mungkin terjadi untuk R, tetapi pada R^2 contoh dua cakram atau dua persegi yang bertemu di satu sudut langsung mematahkan klaim. Latihan: periksa apakah batas ∂A suatu himpunan terhubung harus terhubung (tidak! lihat annulus).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi aljabar domain Jordan.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap Bab 2.B. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap karena penutup melestarikan keterhubungan, maka interior dan batas juga demikian.</p>
  </details>
  <details>
  <summary><h3>D. Menulis pemisahan tanpa memeriksa syarat terbuka di subruang</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kembali ketelitian syarat U, V ∈ T_Y ketika menguji subruang Y ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari pemisahan palsu yang memakai himpunan tidak terbuka pada Y.</p>
  <h4>Poin bahasan</h4>
  <p>Banyak kesalahan terjadi saat menulis [0, 1] = [0, 1/2] ∪ (1/2, 1] dan mengira ini pemisahan karena saling lepas; padahal [0, 1/2] tidak terbuka di [0, 1]!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan wajib: U, V ∈ T_Y (terbuka relatif di Y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan secara eksplisit U = Y ∩ U' dengan U' terbuka di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kesalahan klasik pada S̄ = S ∪ ({0} × [-1, 1]) yang memperlakukan kedua potongan sebagai himpunan terbuka di S̄. Latihan: periksa apakah (−∞, 0] dan (0, ∞) memisahkan R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemisahan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan kembali Bab 1.A dan 1.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Cukup memeriksa U ∩ V = ∅ dan U ∪ V = Y tanpa membuktikan U dan V sama-sama terbuka di Y.</p>
  </details>
  <details>
  <summary><h3>E. Menyamakan 'padat', 'terputus total', dan 'diskret' secara keliru</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan tiga istilah berbeda yang sering tertukar saat menganalisis Q dan C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan trik uji cepat memakai singleton dan titik potong untuk memisahkan ketiga konsep.</p>
  <h4>Poin bahasan</h4>
  <p>Q padat di R namun terputus total (bukan terhubung); Q dan C terputus total namun tidak diskret (tidak ada titik terisolasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga properti terpisah: padat (cl = X), diskret ({x} ∈ T), terputus total (C(x) = {x}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa masing-masing definisi terpisah tanpa menarik implikasi di antara ketiganya kecuali Diskret ⇒ Terputus total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R^2, Q^2 padat tetapi terputus total; Z diskret dan tidak padat di R. Latihan: apakah ada ruang terhubung sekaligus diskret? (Hanya singleton atau ∅!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang sempurna (perfect sets).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 sebelum masuk ke paket latihan Bab 13–14. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23 &amp; §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 'tidak diskret' berarti 'pasti terhubung'.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan keterhubungan</h2></summary>
<p><strong>Catatan:</strong> Kumpulan latihan bertahap dari verifikasi pemisahan langsung hingga pembuktian teorema abstrak.</p>
  <details>
  <summary><h3>A. Latihan tingkat 1: identifikasi pemisahan eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Melatih penulisan pasangan terbuka (U, V) yang sah pada subruang R dan R^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan 4 soal pemisahan cepat dengan memeriksa seluruh syarat Bab 1.A.</p>
  <h4>Poin bahasan</h4>
  <p>Uji himpunan: (1) [0, 1) ∪ (1, 2], (2) {(x, y) : xy = 1}, (3) {(x, y) : y^2 − x^2 = 1}, (4) Z ⊂ R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jawaban sah wajib mencantumkan U, V, bukti terbuka di subruang, tak kosong, disjoin, dan gabungan = Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada R^2, gunakan garis lurus ax + by = c atau kurva kontinu f(x, y) = 0 untuk memisahkan kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: hiperbola xy = 1 dipisahkan oleh U = {(x, y) ∈ H : x &gt; 0} dan V = {(x, y) ∈ H : x &lt; 0}. Latihan: pisahkan parabola y^2 − x^2 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komponen jalur pada tahap ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1.A dan 1.E secara langsung. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pemisahan tanpa membuktikan keduanya tak kosong.</p>
  </details>
  <details>
  <summary><h3>B. Latihan tingkat 2: bukti memakai penutup dan gabungan</h3></summary>
  <p><strong>Catatan:</strong> Melatih strategi Bab 2.B dan 2.C tanpa menggunakan definisi mentah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan bukti keterhubungan 3 ruang geometri menggunakan teorema konstruktif.</p>
  <h4>Poin bahasan</h4>
  <p>Buktikan terhubung: (1) R^2 \ {(0, 0)}, (2) R^2 \ (Q × {0}), dan (3) R^2 \ {(x, 0) : x ≥ 0}; sebagai soal pengecoh, tunjukkan mengapa R^2 \ S^1 justru tak terhubung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan penutup A ⊆ B ⊆ cl(A) atau gabungan keluarga ⋃ A_α dengan irisan tak kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk R^2 \ (himpunan terhitung A), tunjukkan dua titik x, y dapat disambungkan oleh salah satu dari tak terhitung banyak garis patah dua segmen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: R^2 \ A terhubung-jalur (sehingga terhubung) bila A terhitung. Latihan: buktikan R^2 \ ({0} × [0, 1]) terhubung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak meminta bukti kasus R^n umum untuk n ≥ 3 pada latihan wajib.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan Bab 2.B–2.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23–24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari pemisahan untuk ruang yang sebenarnya terhubung.</p>
  </details>
  <details>
  <summary><h3>C. Latihan tingkat 3: pembuktian dengan peta kontinu dan IVT</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Bab 10.A dan 10.B pada ruang abstrak dan fungsi real.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan soal keberadaan titik dan pembuktian ketidakberhubungan memakai citra kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Soal: (1) Jika X terhubung dan f: X → R kontinu dengan f(x) ∈ Q untuk semua x, buktikan f konstan. (2) Buktikan tidak ada fungsi kontinu surjektif [0, 1] → {0, 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan sifat citra kontinu f(X) terhubung digabung dengan struktur R atau {0, 1}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk soal (1), jika f tak konstan maka f(X) memuat interval non-trivial yang pasti berisi bilangan irasional, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: f(x) ∈ Q dengan f kontinu pada ruang terhubung ⇒ f konstan. Latihan: buktikan terdapat titik x ∈ S^1 dengan f(x) = f(−x) untuk setiap f: S^1 → R kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Borsuk–Ulam untuk S^2.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 ke latihan pemecahan masalah. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira domain harus berupa [0, 1] untuk memakai argumen IVT.</p>
  </details>
  <details>
  <summary><h3>D. Latihan tingkat 4: keterhubungan dalam topologi tak baku</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman abstrak pada topologi kofinit, Sierpiński, dan limit bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa keterhubungan ruang ketika intuisi Euclid tidak lagi berlaku.</p>
  <h4>Poin bahasan</h4>
  <p>Tentukan keterhubungan: (1) ruang komplemen terhitung (cocountable) pada R, (2) ruang topologi inklusi titik {p}, (3) R × R_ℓ.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu kembali ke definisi T_X dan irisan dua himpunan terbuka tak kosong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada topologi cocountable di R, dua himpunan terbuka tak kosong selalu beririsan karena gabungan dua himpunan terhitung tetap terhitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: topologi inklusi titik p terhubung karena setiap himpunan terbuka tak kosong memuat p! Latihan: periksa keterhubungan topologi eksklusi titik p.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi Zariski skema.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih ketahanan abstraksi topologi di luar ruang metrik. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan intuisi jarak Euclid pada ruang non-metrik.</p>
  </details>
  <details>
  <summary><h3>E. Latihan proyek kecil: membuktikan teorema ruang terhubung dari aksioma</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ulang satu bukti mandiri mengenai keterhubungan himpunan terbuka terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan bukti lengkap bahwa jika A ⊆ X terhubung dan C komponen, apakah A terhubung jika hanya beririsan dengan batas.</p>
  <h4>Poin bahasan</h4>
  <p>Proyek: buktikan jika Y ⊆ X terhubung dan A ⊆ X memenuhi Y ∩ A ≠ ∅ dan Y ∩ (X \ A) ≠ ∅, maka Y memotong batas ∂A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Y terhubung ∧ Y ∩ A ≠ ∅ ∧ Y ∩ (X \ A) ≠ ∅ ⇒ Y ∩ ∂A ≠ ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bukti kontradiksi: jika Y ∩ ∂A = ∅, maka Y ⊆ int(A) ∪ int(X \ A) membentuk pemisahan bagi Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: teorema ini adalah versi topologis murni dari Teorema Nilai Antara! Latihan: terapkan teorema ini pada daerah cakram terbuka dan himpunan A = {(x, y) : x &gt; 0}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori dimensi Lebesgue.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan satu teorema kecil bernilai tinggi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa ∂A = X \ (int(A) ∪ int(X \ A)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan komponen</h2></summary>
<p><strong>Catatan:</strong> Berfokus pada penghitungan, karakterisasi, dan pembedaan komponen terhubung maupun komponen jalur.</p>
  <details>
  <summary><h3>A. Menentukan komponen dan komponen jalur ruang bagian R dan R^2</h3></summary>
  <p><strong>Catatan:</strong> Melatih pendataan tepat komponen dari himpunan campuran interval, titik, dan kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis partisi lengkap suatu subruang menjadi komponen terhubung dan komponen jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ruang: (1) A = (0, 1) ∪ {1} ∪ [2, 3) ∪ {4}, (2) B = {(x, y) ∈ R^2 : x ∈ Z}, (3) C = {(x, y) ∈ R^2 : xy = 0}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa apakah titik batas seperti {1} bergabung ke (0, 1) menjadi [0, 1]? Ya, (0, 1) ∪ {1} = (0, 1] terhubung!</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gabungkan dulu setiap subhimpunan yang bersinggungan dengan penutup atau beririsan langsung sebelum menghitung komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: B = ⋃_{n ∈ Z} ({n} × R) memiliki terhitung banyak komponen vertikal yang masing-masing terbuka di B. Latihan: tentukan semua komponen dari R \ Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang Cantor berlapis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 7.B–7.C pada contoh konkret. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung (0, 1) dan {1} sebagai dua komponen terpisah.</p>
  </details>
  <details>
  <summary><h3>B. Membuktikan apakah suatu komponen bersifat terbuka atau tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketelitian antara sifat universal tertutup dan keterbukaan kondisional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis dua contoh komponen: satu klopen, satu tertutup tetapi gagal terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Pada B = {(x, y) : x ∈ Z}, tiap garis vertikal {n} × R terbuka sekaligus tertutup; pada H = ({0} × R) ∪ ⋃_{n=1}^∞ ({1/n} × R), garis {0} × R tertutup tetapi TIDAK terbuka di H.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa apakah titik di komponen memiliki lingkungan terbuka yang tidak memotong komponen lain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan barisan titik di komponen tetangga yang konvergen ke titik komponen target untuk menyangkal keterbukaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada H, barisan (1/n, 0) → (0, 0) sehingga setiap bola sekitar (0, 0) memuat komponen lain. Latihan: uji keterbukaan komponen {0} di subruang {0} ∪ {1/n : n ≥ 1} ⊂ R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang komponen ekstremal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 7.C dan 8.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen yang berupa garis lurus selalu terbuka di subruang.</p>
  </details>
  <details>
  <summary><h3>C. Latihan membandingkan komponen vs komponen jalur</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi ruang yang jumlah komponen terhubungnya lebih kecil daripada komponen jalurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan perhitungan C(x) dan P(x) pada variasi kurva sinus topologis.</p>
  <h4>Poin bahasan</h4>
  <p>Bandingkan: (1) kurva sinus topologis terpotong S_1 = {(x, sin(1/x)) : 0 &lt; x ≤ 1/π} ∪ ({0} × [-1, 1]), dan (2) kurva sinus ganda simetris S_2 = {(x, sin(1/x)) : 0 &lt; |x| ≤ 1} ∪ ({0} × [-1, 1]).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada S_2, seluruh ruang membentuk 1 komponen terhubung namun terpecah menjadi 3 komponen jalur (cabang kiri, segmen vertikal tengah, dan cabang kanan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa keberadaan jalur menuju segmen vertikal {0} × [-1, 1] dari luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada S_1, |komponen| = 1 tetapi |komponen jalur| = 2; pada S_2, |komponen| = 1 tetapi |komponen jalur| = 3. Latihan: selidiki keterhubungan-jalur gabungan S_1 dengan titik (0, 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grup fundamental Warsaw circle.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 6.B dan Bab 8.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24–25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambahkan busur luar pada S̄ membuat ruang menjadi terhubung lokal.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membuktikan ketidakhomeomorfikan memakai cut-point</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan jumlah komponen hasil penghapusan satu atau dua titik untuk membedakan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan koleksi huruf topologis {I, L, O, T, X, Y, 8}.</p>
  <h4>Poin bahasan</h4>
  <p>Hapus titik cabang berderajat ≥ 3: 'X' memiliki titik yang memutus jadi 4 komponen; 'T' dan 'Y' jadi 3; 'I' dan 'L' paling banyak 2; 'O' butuh 2 titik untuk terputus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Klasifikasi hingga homeomorfisma pada huruf tersebut: {I, L}, {T, Y}, {X}, {O}, {8}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah maksimum komponen setelah menghapus 1 titik: k_1(X) = 4, k_1(T) = 3, k_1(I) = 2, k_1(O) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: 'I' dan 'L' homeomorfik karena keduanya homeomorfik ke [0, 1]. Latihan: pisahkan huruf 'P', 'A', dan 'H' dengan argumen komponen.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas invarian Euler untuk graf kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 7.E dan Bab 10.D secara menyenangkan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa ketebalan tinta huruf diabaikan dalam model graf 1-dimensi.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pembuktian sifat komponen ruang hasil produk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa komponen produk adalah produk dari komponen masing-masing faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan C((x, y)) = C(x) × C(y) pada ruang produk X × Y.</p>
  <h4>Poin bahasan</h4>
  <p>Pertama C(x) × C(y) terhubung (Bab 2.E) dan memuat (x, y) sehingga ⊆ C((x, y)); sebaliknya proyeksi π_1(C((x, y))) terhubung dan memuat x sehingga ⊆ C(x), serupa untuk π_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>C_X×Y((x, y)) = C_X(x) × C_Y(y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan metode dua arah inklusi: produk komponen terhubung, dan proyeksi komponen terhubung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kunci: pada R_ℓ × R_ℓ, setiap komponen adalah {(x)} × {(y)} = {(x, y)} sehingga terputus total. Latihan: perluas bukti ke produk sewenang-wenang ∏ X_α.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komponen dari ruang kuotien.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan memperluas Bab 2.E ke tingkat komponen. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen produk harus memiliki indeks yang sama di kedua faktor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita daerah yang menyambung</h2></summary>
<p><strong>Catatan:</strong> Menerjemahkan persoalan aplikasi spasial, navigasi, dan analisis ke dalam model keterhubungan topologi.</p>
  <details>
  <summary><h3>A. Memodelkan peta wilayah dan terusan penghubung</h3></summary>
  <p><strong>Catatan:</strong> Mengubah sketsa pulau, kanal, dan jembatan menjadi gabungan subruang terbuka/tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah dua lokasi berada pada komponen jalur yang sama setelah beberapa jalur ditutup.</p>
  <h4>Poin bahasan</h4>
  <p>Wilayah dimodelkan sebagai subruang terbuka U ⊆ R^2; menutup jalan sama dengan membuang himpunan tertutup F dari U dan menguji keterhubungan U \ F.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aksesibilitas fisik kontinu = kesamaan komponen jalur di U \ F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah F memotong U dari satu batas luar ke batas luar lain (membentuk pemisahan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: cakram taman D^2 tetap terhubung meski satu air mancur titik dibuang, tetapi terputus bila satu tembok garis penuh membelah cakram. Latihan: modelkan dua gedung dengan jembatan layang sebagai gabungan dua ruang terhubung-jalur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencarian jalur terpendek graf (Matematika Diskrit).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep Bab 5 dan Bab 8 ke intuisi fisik. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik persinggungan tunggal yang berstatus batas selalu bisa dilewati pada daerah terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari singularitas dalam bidang gerak robot</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis ruang konfigurasi robot dengan titik halangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan apakah lengan robot 2-sendi memiliki ruang konfigurasi yang terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Dua sudut rotasi (θ_1, θ_2) tanpa batas membentuk torus T^2 = S^1 × S^1 yang terhubung-jalur; menambahkan larangan garis lurus θ_1 = θ_2 memotong torus menjadi silinder terbuka yang tetap terhubung!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konfigurasi bebas = (S^1 × S^1) \ F.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambarkan torus sebagai persegi [0, 2π]^2 dengan sisi berhadapan direkatkan lalu buang kurva halangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada persegi [0, 2π]^2, membuang diagonal utama y = x menyisakan satu pita silinder tunggal karena tepi atas dan bawah direkatkan! Latihan: berapa komponen tersisa jika dua garis paralel θ_1 − θ_2 = 0 dan θ_1 − θ_2 = π dibuang?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perencanaan lintasan optimal (motion planning).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan model ruang kuotien Bab 3.D. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat persegi [0, 2π]^2 tanpa merekatkan tepinya sehingga salah mengira torus terbelah dua oleh satu diagonal.</p>
  </details>
  <details>
  <summary><h3>C. Teorema titik suhu sama (antipodal) di sepanjang ekuator</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Nilai Antara umum pada model distribusi suhu kontinu sepanjang lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa selalu ada dua titik berseberangan pada ekuator bumi yang bersuhu tepat sama.</p>
  <h4>Poin bahasan</h4>
  <p>Modelkan ekuator sebagai S^1 dan suhu sebagai peta kontinu T: S^1 → R; definisikan g(x) = T(x) − T(−x); karena g(−x) = −g(x), maka g(x_0) dan g(−x_0) berlawanan tanda sehingga IVT menjamin ada c dengan g(c) = 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ T ∈ C(S^1, R), ∃ c ∈ S^1 : T(c) = T(−c).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa syarat kontinuitas T dan simetri g(−x) = −g(x).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika T(cos θ, sin θ) = 20 + 5 cos θ, maka di θ = π/2 dan 3π/2 suhu sama-sama 20. Latihan: adaptasi bukti untuk menunjukkan dua titik antipodal memiliki tekanan udara sekaligus suhu yang sama (sebutkan saja sebagai Borsuk–Ulam S^2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Borsuk–Ulam untuk dimensi 2.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi favorit Bab 10.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan dua titik acak dari dua titik antipodal (berseberangan tepat 180°).</p>
  </details>
  <details>
  <summary><h3>D. Kontinuitas perubahan parameter dalam matriks transformasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara topologis mengapa tidak mungkin mengubah matriks refleksi menjadi rotasi secara kontinu dalam GL(n, R).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memanfaatkan dua komponen jalur GL^+(n, R) dan GL^-(n, R) dari Bab 4.E.</p>
  <h4>Poin bahasan</h4>
  <p>Sebuah animasi kontinu matriks A(t) untuk t ∈ [0, 1] dengan det(A(t)) ≠ 0 adalah jalur kontinu di GL(n, R); karena det(I) = +1 dan det(R_ref) = −1, tidak ada jalur kontinu yang menghubungkannya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Orientasi (+/−) adalah invarian komponen jalur pada GL(n, R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tanda determinan titik awal dan titik akhir sebelum mengklaim adanya deformasi kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: matriks rotasi R(θ) berada pada satu komponen dengan I (jalur θ ↦ R(θ)), sedangkan matriks pencerminan sumbu-x berada di komponen berbeda. Latihan: uji apakah matriks [[2, 0], [0, 3]] dapat dideformasikan kontinu ke I di GL(2, R).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat keterhubungan grup Lie kompleks GL(n, C).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 4.E dan Bab 8.A dalam fisika dan grafika komputer. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap matriks 2×2 tak singular dapat disambungkan garis lurus tanpa melewati matriks singular (det = 0).</p>
  </details>
  <details>
  <summary><h3>E. Daerah konvergensi dan pemetaan fungsi real sepotong-sepotong</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah suatu fungsi dapat melompat nilai tanpa melewati titik batas pada domain terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyimpulkan kestabilan tanda suatu fungsi kontinu f(x) ≠ 0 di setiap komponen domainnya.</p>
  <h4>Poin bahasan</h4>
  <p>Jika f: X → R kontinu dan f(x) ≠ 0 untuk semua x ∈ X, maka pada setiap komponen terhubung C dari X, tanda f selalu tetap (seluruhnya positif atau seluruhnya negatif).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu tak nol pada C terhubung ⇒ (f &gt; 0 di C) ∨ (f &lt; 0 di C).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah domain menjadi komponen-komponennya, lalu uji cukup satu titik wakil pada masing-masing komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk f(x) = 1/(x^2 − 1), domain terbagi 3 komponen (−∞, −1), (−1, 1), (1, ∞) sehingga tanda f konstan di tiap interval (+, −, +). Latihan: terapkan prinsip ini pada fungsi dua variabel f(x, y) = x^2 + y^2 − 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema tanda perubahan turunan kalkulus lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dengan jembatan langsung ke uji tanda kalkulus. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji satu titik saja lalu menyimpulkan tanda f berlaku di seluruh domain yang memiliki beberapa komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir banyak komponen</h2></summary>
<p><strong>Catatan:</strong> Mengembangkan teknik batas atas, batas bawah, dan perhitungan kardinalitas himpunan komponen suatu ruang.</p>
  <details>
  <summary><h3>A. Batas atas dari banyaknya komponen lewat dekomposisi terhubung</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika X = ⋃_{i=1}^k A_i dengan tiap A_i terhubung, maka X memiliki paling banyak k komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir batas atas |π_0(X)| memakai penutupan oleh bagian-bagian terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap A_i termuat utuh dalam tepat satu komponen C (Bab 7.B); karena semua A_i menutup X, fungsi yang mengirim indeks i ke komponen pemuat A_i bersifat surjektif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X = ⋃_{α ∈ I} A_α (A_α terhubung) ⇒ |komponen(X)| ≤ |I|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika ada dua A_i dan A_j yang beririsan, batas atas langsung berkurang minimal 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: solusi persamaan (x^2 − 1)(y^2 − 1) = 0 terdiri dari 4 garis lurus sehingga komponennya ≤ 4; karena beririsan membentuk kotak, komponen sebenarnya hanya 1! Latihan: taksir batas atas komponen grafik polinomial berderajat d yang membuang titik akarnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema Bézout aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan sifat universal komponen Bab 7.B. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah bagian terhubung dalam penulisan gabungan otomatis sama dengan jumlah komponen.</p>
  </details>
  <details>
  <summary><h3>B. Batas bawah memakai peta kontinu ke ruang diskret</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa jika f: X → Y kontinu surjektif, maka |komponen(X)| ≥ |komponen(Y)|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir batas bawah komponen dari jumlah nilai berbeda sebuah fungsi kontinu berdiskret.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap komponen di X dipetakan ke dalam satu komponen di Y; karena f surjektif, peta induksi pada himpunan komponen bersifat surjektif sehingga |komponen(X)| ≥ |komponen(Y)|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu surjektif ⇒ |komponen(X)| ≥ |komponen(Y)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konstruksikan invarian diskret kontinu (seperti tanda determinan atau indeks putar) untuk membedakan minimal k komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tanda determinan pada GL(n, R) memetakan surjektif ke {−1, +1} sehingga komponen GL(n, R) ≥ 2. Latihan: gunakan f(x, y) = sgn(x) + 2 sgn(y) pada {(x, y) : xy ≠ 0} untuk membuktikan komponen ≥ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas derajat pemetaan homotopi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas ide Bab 4.E dan 10.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa surjektivitas f ke target diskret saat menarik batas bawah.</p>
  </details>
  <details>
  <summary><h3>C. Komponen terhitung maksimal pada ruang terbuka separabel</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setiap himpunan terbuka U ⊆ R^n memiliki paling banyak terhitung banyak komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memakai kepadatan Q^n di R^n untuk menyuntikkan himpunan komponen ke Q^n.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap komponen C dari U terbuka (Bab 9.C) sehingga memuat minimal satu titik rasional q_C ∈ Q^n; karena komponen-komponen saling lepas, peta C ↦ q_C injektif ke himpunan terhitung Q^n.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U ⊆ R^n terbuka ⇒ |komponen(U)| ≤ ℵ_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan strategi pemilihan satu titik dari himpunan padat terhitung D pada setiap himpunan terbuka disjoin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor C tertutup dan memiliki tak terhitung (c) banyak komponen, sedangkan komplemennya [0, 1] \ C terbuka sehingga hanya memiliki ℵ_0 komponen! Latihan: periksa apakah argumen ini berlaku pada sembarang ruang separabel terhubung lokal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hipotesis kontinum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat lokal Bab 9.C dengan keterbilangan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas terhitung ini pada himpunan tertutup di R^n (gagal pada himpunan Cantor!).</p>
  </details>
  <details>
  <summary><h3>D. Menghitung komponen daerah komplemen kurva di R^2</h3></summary>
  <p><strong>Catatan:</strong> Menelaah secara intuitif berapa potongan yang dihasilkan bila kita membuang gabungan garis atau lingkaran dari bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung komponen R^2 \ (L_1 ∪ ... ∪ L_n) secara kombinatorial untuk garis posisi umum.</p>
  <h4>Poin bahasan</h4>
  <p>Membuang 1 garis menghasilkan 2 komponen; garis ke-2 yang memotong menambah 2 wilayah menjadi 4; garis ke-n yang memotong seluruh (n−1) garis sebelumnya menambah n wilayah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n garis posisi umum di R^2: banyak komponen = 1 + n(n + 1)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan induksi matematis berdasarkan banyaknya titik potong baru pada garis ke-n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk n = 3 garis yang membentuk segitiga, komponen R^2 \ (L_1 ∪ L_2 ∪ L_3) berjumlah 1 + 6 = 7 wilayah. Latihan: berapa komponen bila dua lingkaran sepusat dibuang dari R^2?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Kurva Jordan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan intuisi geometris dengan rumus hitung eksak. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan dua garis paralel yang mengurangi jumlah wilayah.</p>
  </details>
  <details>
  <summary><h3>E. Kasus kardinalitas tak terhitung pada produk tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh ruang sederhana yang memiliki tepat 2^{ℵ_0} (kontinum) komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan banyak komponen dari {0, 1}^ω dan himpunan Cantor C.</p>
  <h4>Poin bahasan</h4>
  <p>Setiap titik di {0, 1}^ω adalah komponen tunggal karena ruang produk ruang diskret selalu terputus total (Bab 7.D); kardinalitas {0, 1}^ω adalah 2^{ℵ_0}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|komponen({0, 1}^ω)| = |{0, 1}^ω| = c = 2^{ℵ_0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Padankan komponen-komponen ruang dengan barisan biner tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena himpunan Cantor C homeomorfik dengan {0, 1}^ω, C memiliki tepat c komponen tunggal. Latihan: berapa banyak komponen dari ruang diskret berukuran ℵ_0?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi Stone–Čech.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dengan pandangan kardinalitas penuh. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §27.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua produk tak hingga ruang tak terhubung hanya punya ℵ_0 komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keterhubungan dan peta kontinu</h2></summary>
<p><strong>Catatan:</strong> Mengkaji interaksi halus antara komponen, peta kontinu, peta terbuka, dan peta kuotien.</p>
  <details>
  <summary><h3>A. Peta induksi pada himpunan komponen f_*: Komp(X) → Komp(Y)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan fungsi alami yang dipicu oleh sembarang peta kontinu f: X → Y antar ruang topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa f_*(C(x)) = C(f(x)) terdefinisi baik (well-defined).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk komponen C di X, f(C) terhubung (Bab 10.A) sehingga termuat dalam satu komponen unik D di Y; tetapkan f_*(C) = D.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu ⇒ ∀ C ∈ Komp(X), ∃! D ∈ Komp(Y) : f(C) ⊆ D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat ketunggalan D untuk memeriksa komposisi (g ∘ f)_* = g_* ∘ f_* dan id_* = id.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi π_1: R^2 \ (sumbu-y) → R \ {0} menginduksi bijeksi 2 komponen. Latihan: buktikan jika f surjektif maka f_* juga surjektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kategori secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyamaratakan Bab 8.D ke komponen terhubung. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(C) harus sama persis dengan D (padahal secara umum hanya berlaku inklusi f(C) ⊆ D!).</p>
  </details>
  <details>
  <summary><h3>B. Syarat agar f(C) tepat sama dengan satu komponen di Y</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kondisi tambahan (homeomorfisma atau sifat peta terbuka dan tertutup) bagi kesamaan f(C) = D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika f peta klopen kontinu dan surjektif, maka setiap komponen klopen di X dipetakan ke satu komponen penuh di Y.</p>
  <h4>Poin bahasan</h4>
  <p>Pada peta homeomorfisma, kesamaan jelas; jika f: X → Y kontinu terbuka sekaligus tertutup dan C komponen klopen di X, maka f(C) klopen dan terhubung di Y sehingga harus merupakan komponen penuh!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f klopen kontinu ∧ C komponen klopen ⇒ f(C) komponen di Y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek keterhubungan f(C) (karena kontinu) dan maksimalitasnya (karena klopen).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi π_1: X × Y → X bila Y kompak selalu kontinu terbuka dan tertutup, sehingga jika C komponen klopen di X × Y maka π_1(C) komponen di X. Latihan: berikan contoh f terbuka kontinu dengan f(C) ⊊ D.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian Tube Lemma (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam pengamatan Subbab 17.A. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kontinuitas dan surjektivitas saja sudah cukup untuk f(C) = D.</p>
  </details>
  <details>
  <summary><h3>C. Peta kuotien dan pelestarian keterhubungan serta komponen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan peran peta kuotien q: X → X/~ dalam menyatukan atau membentuk ruang baru yang terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika q^{-1}(U) terbuka dan semua serat q^{-1}({y}) terhubung, serta Y terhubung, maka X juga terhubung.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema pembalikan (Munkres latihan §23): anggap X = U ∪ V pemisahan; tiap serat q^{-1}({y}) terhubung sehingga utuh di U atau di V; akibatnya U dan V adalah himpunan jenuh (saturated) sehingga q(U) dan q(V) memisahkan Y, kontradiksi!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(q kuotien ∧ Y terhubung ∧ ∀ y, q^{-1}({y}) terhubung) ⇒ X terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat himpunan jenuh pada peta kuotien: U = q^{-1}(q(U)) bila U memuat penuh setiap serat yang dipotongnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi silinder q: S^1 × [0, 1] → S^1 memiliki serat [0, 1] terhubung dan target S^1 terhubung, sehingga silinder pasti terhubung. Latihan: terapkan argumen ini pada ruang total berkas garis di atas S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat serat berkas (fiber bundle) umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teorema jembatan penting bagi topologi aljabar. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa U dan V harus jenuh sebelum menyatakan q(U) terbuka di Y.</p>
  </details>
  <details>
  <summary><h3>D. Ruang kuotien atas komponen klopen X / ~ menjadi terputus total</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa menciutkan setiap komponen terhubung menjadi satu titik menghasilkan ruang terputus total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila setiap komponen terhubung di X bersifat klopen (misalnya X terhubung lokal atau berhingga komponen), maka ruang kuotien komponen X/~ terputus total (bahkan diskret).</p>
  <h4>Poin bahasan</h4>
  <p>Misalkan q: X → X/~ peta kuotien; bila setiap komponen C di X bersifat klopen dan jenuh terhadap ~, maka {[x]} = q(C(x)) terbuka sekaligus tertutup di X/~ sehingga setiap dua titik berbeda terpisah dan X/~ terputus total (bahkan diskret).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap komponen dari X dipetakan ke satu titik di X/~.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk ruang terhubung lokal, setiap komponen C klopen sehingga tiap singleton {[x]} terbuka di X/~ (bahkan diskret!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada GL(n, R), ruang kuotien komponen memiliki tepat 2 titik diskret yang mewakili orientasi (+ dan −). Latihan: selidiki topologi kuotien pada Q/~.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang kuasi-komponen (tempat X/~_q selalu T_1 terputus total untuk kompak Hausdorff).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7.A ke konstruksi kuotien Buku 08. Sumber: Willard, S. (1970), General Topology, Bab 8 §26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang kuotien komponen selalu diskret (gagal bila jumlah komponen tak hingga dan tidak terbuka, misal Q!).</p>
  </details>
  <details>
  <summary><h3>E. Perpanjangan fungsi kontinu melalui perekatan (Pasting Lemma)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kembali kondisi keterhubungan pada domain saat dua fungsi kontinu direkatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan Pasting Lemma untuk membuktikan kontinuitas jalur gabungan dan uji pemisahan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika X = A ∪ B dengan A, B tertutup (atau keduanya terbuka) dan f|_A, f|_B kontinu serta cocok di A ∩ B, maka f kontinu pada X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua potongan tertutup yang cocok pada irisannya menghasilkan fungsi kontinu tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan untuk mengonstruksi pemisahan f: X → {0, 1} dari dua himpunan klopen disjoin (karena A ∩ B = ∅ otomatis cocok!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: penggabungan jalur γ_1 * γ_2 pada Bab 5.B sah karena [0, 1/2] dan [1/2, 1] tertutup dan nilai di titik temu 1/2 sama. Latihan: gunakan Pasting Lemma untuk menguji f(x) = 0 di (−∞, 0] dan f(x) = 1 di [1, ∞) pada X = (−∞, 0] ∪ [1, ∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keluarga tertutup tak hingga yang locally finite.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebelum kajian kasus terpadu Bab 18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18 &amp; Bab 3 §23.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai Pasting Lemma pada dua himpunan yang satu terbuka dan satu tertutup tanpa verifikasi tambahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus komponen pada himpunan pada bidang</h2></summary>
<p><strong>Catatan:</strong> Sintesis akhir Buku 11 dengan membedah lima himpunan kaya di R^2 menggunakan seluruh teori Bab 1–17.</p>
  <details>
  <summary><h3>A. Himpunan rasional bergaris: (Q × R) ∪ (R × {0})</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis satu ruang tunggal di bidang yang tampak bercabang seperti sisir padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan keterhubungan, keterhubungan-jalur, komponen, dan keterhubungan lokal himpunan A.</p>
  <h4>Poin bahasan</h4>
  <p>A terhubung-jalur (setiap titik (q, y) turun ke (q, 0) lalu berjalan sepanjang sumbu-x ke (0, 0)), sehingga A terhubung dengan 1 komponen dan 1 komponen jalur!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A = (Q × R) ∪ (R × {0}) ⊆ R^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menguji sifat lokal di (0, 1), potong dengan bola radius 1/2; garis-garis vertikal {q} × (1/2, 3/2) terpisah sehingga gagal terhubung lokal di semua titik dengan y ≠ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: apakah A terhubung lokal di titik asal (0, 0)? Periksa bola radius 1/2 sekitar (0, 0): semua garis vertikal yang masuk masih menyentuh segmen sumbu-x di dalam bola, sehingga A terhubung-jalur lokal di (x, 0)! Latihan: buktikan klaim lokal di (0, 0) tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang metrik lengkap atas A.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5, 6, dan 9 secara bersamaan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24–25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan A tidak terhubung lokal di mana pun (padahal pada sumbu-x, A terhubung-jalur lokal!).</p>
  </details>
  <details>
  <summary><h3>B. Lingkaran konsentris berjari-jari 1/n beserta titik asal</h3></summary>
  <p><strong>Catatan:</strong> Menelaah himpunan kompak tertutup B = {(0, 0)} ∪ ⋃_{n=1}^∞ S^1(0, 1/n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung semua komponen B dan memeriksa keterbukaan maupun ketertutupan masing-masing.</p>
  <h4>Poin bahasan</h4>
  <p>B memiliki ℵ_0 (tak hingga terhitung) komponen: ℵ_0 buah lingkaran S^1(0, 1/n) yang masing-masing klopen di B, ditambah 1 singleton {(0, 0)} yang tertutup tetapi TIDAK terbuka di B!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B = {(0, 0)} ∪ ⋃_{n=1}^∞ {(x, y) : x^2 + y^2 = 1/n^2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan {(0, 0)} bukan terbuka memakai barisan (1/n, 0) → (0, 0); buktikan tiap lingkaran ke-n klopen memakai anulus terbuka (1/(n+1), 1/(n−1)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap lingkaran S^1(0, 1/n) terhubung-jalur sehingga komponen dan komponen jalur berimpit pada B. Latihan: apakah B terhubung lokal di (1, 0)? (Ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekompakan B (Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 7.C dan Bab 14.B pada ruang berjari-jari menyusut. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik asal {(0, 0)} adalah himpunan terbuka karena merupakan satu komponen tersendiri.</p>
  </details>
  <details>
  <summary><h3>C. Anting Hawaii (Hawaiian earring) H</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan himpunan lingkaran-lingkaran yang saling bersinggungan di titik asal (0, 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan H dengan lingkaran konsentris B dari Subbab 18.B.</p>
  <h4>Poin bahasan</h4>
  <p>H = ⋃_{n=1}^∞ C_n dengan C_n lingkaran berpusat (1/n, 0) berjari-jari 1/n; semua lingkaran memuat (0, 0), sehingga oleh Bab 2.C dan Bab 5.B, H terhubung dan terhubung-jalur!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>H = ⋃_{n=1}^∞ {(x, y) : (x − 1/n)^2 + y^2 = 1/n^2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keterhubungan-jalur lokal di (0, 0): setiap bola B((0, 0), ε) memuat utuh semua lingkaran C_n dengan 2/n &lt; ε, sehingga potongannya berupa bintang terhubung-jalur!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hawaiian earring adalah contoh klasik ruang yang terhubung-jalur dan terhubung-jalur lokal, namun GAGAL semilocally simply connected di (0, 0). Latihan: bandingkan jumlah komponen H (1) dengan B (ℵ_0 + 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung grup fundamental π_1(H).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan akibat dramatis menyatukan semua lingkaran di satu titik temu. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §25.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan Hawaiian earring dengan wedge tak hingga (bouquet) lingkaran bertopologi lemah.</p>
  </details>
  <details>
  <summary><h3>D. Gabungan kurva sinus dengan sumbu tegak dan segmen penutup</h3></summary>
  <p><strong>Catatan:</strong> Merangkum studi kasus kurva sinus topologis diperluas dan cara menganalisis komponen jalurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi transisi sifat keterhubungan-jalur ketika titik atau busur tambahan ditempelkan.</p>
  <h4>Poin bahasan</h4>
  <p>Pada S̄ = {(x, sin(1/x)) : 0 &lt; x ≤ 1} ∪ ({0} × [−1, 1]), terdapat 1 komponen terhubung dan 2 komponen jalur; jika ditambahkan satu kurva γ dari (0, 0) ke (1/π, 0) di luar S̄, terbentuk Warsaw circle dengan 1 komponen jalur.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>W = S̄ ∪ γ dengan γ busur sederhana yang menghubungkan kedua komponen jalur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah setiap pasangan titik di W dapat dirangkai jalur kontinu memakai γ sebagai jembatan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bandingkan S̄ (tidak terhubung-jalur) versus W (terhubung-jalur) versus R^2 (terhubung-jalur lokal). Latihan: apakah penambahan γ membuat W menjadi terhubung lokal di (0, 1)? (Tidak!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kohesi homotopi lemah W.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan kembali Bab 6.B, 8.B, dan 14.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §24.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Warsaw circle homeomorfik dengan S^1 karena keduanya terhubung-jalur dan kompak.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Buku 11 dan jembatan menuju Kekompakan (Buku 12)</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 11 dengan memetakan kembali keterkaitan antara keterhubungan, komponen, dan sifat lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kesiapan pembaca memasuki topik kedua Rumpun 03 yaitu Kekompakan.</p>
  <h4>Poin bahasan</h4>
  <p>Benang merah: sifat terhubung adalah invarian global paling dasar; sifat jalur lebih kuat namun bisa berbeda dari terhubung tanpa sifat lokal; komponen selalu tertutup namun belum tentu terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga pilar utama: C(x) ⊇ P(x), lokal ⇒ (C(x) = P(x) klopen), kontinu ⇒ f(terhubung) terhubung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa Bab 11.E serta katalog contoh Bab 3, 4, dan 18 saat menguji dugaan baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh transisi ke Buku 12: ketika keterhubungan digabungkan dengan kekompakan, kita memperoleh teorema seperti citra kontinu [a, b] adalah interval tertutup terbatas [m, M] (Teorema Nilai Ekstrem!). Latihan reflektif: susun 3 pasang ruang dengan sifat berbeda (satu Ya, satu Tidak) dari memori.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membuktikan definisi penutup terbuka hingga berhingga (milik Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab Buku 11 menuju Buku 12 (Kekompakan). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 3 §23–26.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan pembuktian keterhubungan dengan pembuktian kekompakan tanpa menyebutkan hipotesis masing-masing.</p>
  </details>
</details>
