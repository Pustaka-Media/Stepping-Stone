<h1>Konstruksi Ruang Baru: Subruang, Produk, dan Kuotient</h1>

<h2>Daftar Bab Buku 08</h2>

<p><strong>Bidang:</strong> 01. Matematika | <strong>Cabang:</strong> 13. Topologi | <strong>Rumpun:</strong> 02. Ruang Topologi dan Konstruksi</p>
<p><strong>Batas Cakupan:</strong> topologi pada subruang, ruang hasil-produk (berhingga maupun tak berhingga), dan ruang kuotient (kuosien) termasuk sifat universal serta pewarisannya; definisi aksioma ruang topologi dan basis berada di Buku 06, keluarga topologi diskrit, kofinit, dan urutan berada di Buku 07, sifat umum pemetaan kontinu berada di Buku 09, homeomorfisma serta penyematan berada di Buku 10, sifat topologis permukaan lanjut berada di Buku 29, dan kalkulus multivariabel di atasnya menjadi milik cabang Calculus Buku 15.</p>

<details>
<summary><h2>Bab 1: Gagasan membangun ruang dari ruang lain</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini memetakan motivasi, taksonomi, dan kerangka sifat awal-akhir untuk tiga konstruksi fundamental—subruang, produk, dan kuotient—beserta batasnya terhadap Buku 06 dan Buku 07.</p>

  <details>
  <summary><h3>A. Motivasi konstruksi ruang baru dari ruang yang dikenal</h3></summary>
  <p><strong>Catatan:</strong> Menelaah alasan matematis membangun ruang topologi baru tanpa memeriksa aksioma satu per satu dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan pendekatan konstruktif dibanding pendefinisian topologi eksplisit melalui aksioma himpunan terbuka pada contoh konkret seperti lingkaran dan torus.</p>
  <h4>Poin bahasan</h4><ul><li>Kebutuhan memodelkan himpunan bagian, koordinat majemuk, dan perekatan batas</li><li>Perbandingan verifikasi aksioma langsung versus pewarisan struktur melalui pemetaan</li><li>Peta tiga operasi baku: pembatasan (subruang), perkalian Kartesius (produk), dan identifikasi (kuotient)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ruang topologi \((X, \mathcal{T}_X)\) dengan \(\mathcal{T}_X \subseteq \mathcal{P}(X)\); keluarga pemetaan pembentuk struktur \(f_i\); subruang \(A \subseteq X\), produk \(\prod_\alpha X_\alpha\), dan kuotient — padanan baku KBBI: kuosien — \(X/{\sim}\) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan himpunan dasar baru \(Y\) dari ruang asal \((X_\alpha, \mathcal{T}_\alpha)\). (2) Tetapkan pemetaan alami (inklusi \(\iota\), proyeksi \(\pi_\alpha\), atau proyeksi kanonik \(q\)). (3) Pilih topologi terkecil atau terbesar pada \(Y\) agar pemetaan alami kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memodelkan silinder \(S^1 \times [0,1]\) tanpa mendaftarkan seluruh himpunan terbuka secara manual, gunakan hasil kali ruang lingkaran \(S^1\) dan selang tertutup \([0,1]\). Latihan: sebutkan pemetaan alami yang membentuk interval setengah-terbuka \([0,1) \subset \mathbb{R}\), bidang \(\mathbb{R}^2\), dan lingkaran dari \([0,1]\) dengan \(0 \sim 1\).</p>
  <h4>Batas Cakupan</h4><p>Hanya mengkaji motivasi konseptual; aksioma umum himpunan terbuka tetap mengacu pada Buku 06 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Berpijak pada definisi ruang topologi di Buku 06 dan menjadi pintu masuk bagi seluruh konstruksi pada Bab 2–10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap himpunan baru otomatis memperoleh topologi diskrit atau trivial tanpa memerhatikan pemetaan asal.</p>
  </details>

  <details>
  <summary><h3>B. Topologi awal (initial) sebagai prinsip bersama subruang dan produk</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep topologi terkasar yang membuat keluarga pemetaan ke ruang sasaran menjadi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merumuskan topologi awal dari keluarga fungsi \(f_i : Y \to X_i\) dan mengenalinya sebagai payung bagi topologi subruang maupun produk.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi subbasis \(\{f_i^{-1}(U_i) : i \in I,\, U_i \in \mathcal{T}_{X_i}\}\)</li><li>Karakteristik minimalitas (paling kasar) terhadap kontinuitas seluruh \(f_i\)</li><li>Uji awal kontinuitas fungsi masuk \(g : Z \to Y\) lewat komposisi \(f_i \circ g\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Topologi awal (weak/initial topology) \(\mathcal{T}_{\mathrm{init}}\) pada himpunan \(Y\) terhadap keluarga \(\{f_i : Y \to (X_i, \mathcal{T}_i)\}_{i \in I}\) (Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan semua prapeta \(f_i^{-1}(U_i)\) untuk \(U_i \in \mathcal{T}_i\). (2) Bentuk basis dari irisan berhingga anggota koleksi tersebut. (3) Bangkitkan \(\mathcal{T}_{\mathrm{init}}\) lewat gabungan sebarang elemen basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(Y = \{a,b,c\}\), \(X_1 = \{0,1\}\) bertopologi Sierpiński \(\{\emptyset, \{1\}, \{0,1\}\}\), dan \(f(a)=1, f(b)=f(c)=0\), maka \(\mathcal{T}_{\mathrm{init}} = \{\emptyset, \{a\}, Y\}\). Latihan: tentukan \(\mathcal{T}_{\mathrm{init}}\) bila \(f(a)=f(b)=1\) dan \(f(c)=0\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat kategori abstrak atau adjoint funktor secara penuh; fokus pada definisi himpunan-teoretik di topologi umum (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: basis dan subbasis (Buku 06). Digunakan langsung pada Bab 2 (inklusi) dan Bab 4–7 (proyeksi).</p>
  <h4>Kesalahan umum</h4><p>Menukar arah inklusi sehingga mengira prapeta harus terbuka untuk setiap fungsi sebarang, bukan hanya keluarga pembangkit.</p>
  </details>

  <details>
  <summary><h3>C. Topologi akhir (final) sebagai prinsip bagi kuotient dan gabungan disjoin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dual dari topologi awal, yakni topologi terhalus yang membuat keluarga pemetaan dari ruang asal kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun topologi akhir dari keluarga \(f_i : X_i \to Y\) dan membedakannya secara tegas dari topologi awal.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi eksplisit: \(V \in \mathcal{T}_{\mathrm{final}} \iff \forall i,\, f_i^{-1}(V) \in \mathcal{T}_i\)</li><li>Pembuktian bahwa \(\mathcal{T}_{\mathrm{final}}\) memenuhi ketiga aksioma topologi</li><li>Uji kontinuitas fungsi keluar \(h : Y \to Z\) lewat komposisi \(h \circ f_i\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Topologi akhir (strong/coinduced/final topology) \(\mathcal{T}_{\mathrm{final}}\) pada \(Y\) oleh \(\{f_i : (X_i, \mathcal{T}_i) \to Y\}_{i \in I}\) (Willard, 2004; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil sebarang \(V \subseteq Y\). (2) Periksa apakah \(f_i^{-1}(V)\) terbuka di \(X_i\) untuk setiap \(i\). (3) Masukkan \(V\) ke \(\mathcal{T}_{\mathrm{final}}\) hanya jika semua prapeta terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan disjoin \(X_1 \sqcup X_2\) memakai topologi akhir dari inklusi \(j_1, j_2\): himpunan \(V\) terbuka tepat bila \(V \cap X_1\) terbuka di \(X_1\) dan \(V \cap X_2\) terbuka di \(X_2\). Latihan: buktikan \(V\) tertutup pada \(\mathcal{T}_{\mathrm{final}}\) tepat bila \(f_i^{-1}(V)\) tertutup untuk semua \(i\).</p>
  <h4>Batas Cakupan</h4><p>Topologi koheren pada kompleks seluler tak berhingga di luar ruang cakupan; hanya dirujuk sebagai ilustrasi (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan 1.B dan menjadi fondasi bagi Bab 8–9 mengenai topologi kuotient.</p>
  <h4>Kesalahan umum</h4><p>Menyangka \(f_i(U)\) harus terbuka untuk setiap terbuka \(U \subseteq X_i\), padahal syarat topologi akhir berada pada prapeta \(f_i^{-1}(V)\).</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan tiga cara baku: himpunan dasar, pemetaan, dan sifat universal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pembanding awal antara subruang, produk, dan kuotient sebelum masing-masing dibahas mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan arah pemetaan alami, kriteria himpunan terbuka, serta bentuk uji kontinuitas dari ketiga konstruksi.</p>
  <h4>Poin bahasan</h4><ul><li>Arah panah: inklusi \(A \hookrightarrow X\), proyeksi \(\prod X_\alpha \to X_\alpha\), dan kuotient \(X \twoheadrightarrow X/{\sim}\)</li><li>Jumlah ruang masukan: satu himpunan bagian, keluarga berindeks, dan satu ruang berelasi ekuivalensi</li><li>Ringkasan uji kontinuitas untuk pemetaan masuk atau keluar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram komutatif sederhana dengan \(\iota : A \to X\), \(\pi_\alpha : \prod X_\beta \to X_\alpha\), dan \(q : X \to X/{\sim}\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah masalah berupa pembatasan domain, penggabungan koordinat, atau perekatan titik. (2) Cocokkan arah panah fungsi uji. (3) Pilih konstruksi awal (subruang/produk) atau akhir (kuotient).</p>
  <h4>Contoh &amp; latihan</h4><p>Menyusun \(S^1\) sebagai \(\{(x,y) \in \mathbb{R}^2 : x^2+y^2=1\}\) memakai subruang, sedangkan \([0,1]/(0\sim 1)\) memakai kuotient. Latihan: klasifikasikan konstruksi torus sebagai \(S^1 \times S^1\) dan sebagai \([0,1]^2/{\sim}\).</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan homeomorfik antar-hasil konstruksi dibuktikan secara formal di Buku 10, bukan di sini (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan cepat bagi Bab 2, 4, 8, dan rangkuman komparatif di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan dua deskripsi berbeda tanpa menyadari perbedaan topologi yang mungkin timbul bila salah satu bukan kompak atau bukan Hausdorff.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih konstruksi untuk ruang geometris sederhana</h3></summary>
  <p><strong>Catatan:</strong> Melatih intuisi memilih konstruksi subruang, produk, kuotient, atau gabungannya untuk ruang standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang sedikitnya dua representasi konstruksi untuk objek seperti silinder, kerucut, dan gelang.</p>
  <h4>Poin bahasan</h4><ul><li>Pemodelan garis miring, bola satuan, dan selang sebagai subruang \(\mathbb{R}^n\)</li><li>Pemodelan tabung tanpa tutup dan bidang kartesius sebagai hasil produk</li><li>Pemodelan lingkaran dan kerucut sebagai hasil kuotient dari selang atau silinder</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Representasi \(S^1 \times [0,1]\) (silinder), \(S^n \subset \mathbb{R}^{n+1}\) (bola-n), dan \((S^1 \times [0,1]) / (S^1 \times \{1\})\) (kerucut) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Deskripsikan titik objek sebagai tupel, titik bersyarat, atau kelas ekuivalensi. (2) Tentukan ruang asal paling sederhana. (3) Periksa apakah ada dua titik berbeda yang harus direkatkan menjadi satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kerucut berujung dapat dibentuk dengan menciutkan tepi atas \(S^1 \times \{1\}\) pada silinder menjadi satu titik. Latihan: rancang dua konstruksi berbeda untuk cincin (annulus) tertutup \([1,2] \times S^1\).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung grup fundamental atau invariants aljabar dari ruang hasil (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.A–1.D. Menyiapkan studi kasus pita di Bab 15 dan lingkaran di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengidentifikasi batas tanpa menuliskan relasi ekuivalensi lengkap (termasuk refleksif untuk titik interior).</p>
  </details>

  <details>
  <summary><h3>F. Peta sifat warisan dan pertanyaan dasar stabilitas topologis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan istilah sifat herediter, produktif, dan sifat yang dipertahankan kuotient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami pertanyaan inti mengenai sifat mana yang bertahan, rusak, atau memerlukan syarat tambahan pada tiap konstruksi.</p>
  <h4>Poin bahasan</h4><ul><li>Makna sifat herediter (diturunkan ke setiap subruang) versus herediter tertutup</li><li>Makna sifat produktif (berhingga, terbilang, sebarang)</li><li>Alasan topologi kuotient mudah merusak aksioma pemisahan \(T_1, T_2\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Properti \(P\) disebut herediter jika \(X \models P \Rightarrow A \models P\) untuk setiap \(A \subseteq X\); disebut produktif jika \(\prod_\alpha X_\alpha \models P\) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sebutkan sifat \(P\) (misal Hausdorff, kompak, terhubung, metrizable). (2) Uji apakah \(P\) bertahan pada subruang, produk, dan kuotient. (3) Catat syarat tambahan atau contoh tandingan bila gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat Hausdorff bersifat herediter dan produktif, tetapi tidak selalu bertahan pada kuotient (misal garis dengan dua titik asal). Latihan: berikan dugaan awal apakah keterpisahan (separabilitas) diwarisi oleh subruang sebarang.</p>
  <h4>Batas Cakupan</h4><p>Bukti rinci setiap sifat pewarisan diletakkan pada Bab 3, Bab 6, Bab 11, dan Bab 12 (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke Bab 3 (pewarisan subruang), Bab 6 (produk tak berhingga), dan Bab 11 (tabel sifat).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua sifat topologis berperilaku sama di ketiga konstruksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Topologi subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan topologi subruang lewat irisan terbuka, menguji aksioma, menjelaskan himpunan tertutup relatif, basis, serta keterbatasan inklusi dan sifat lokal.</p>

  <details>
  <summary><h3>A. Definisi irisan terbuka dengan himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan aksioma topologi subruang secara lengkap dari irisan \(A \cap U\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa koleksi \(\mathcal{T}_A = \{A \cap U : U \in \mathcal{T}_X\}\) merupakan topologi pada \(A\).</p>
  <h4>Poin bahasan</h4><ul><li>Aksioma himpunan kosong dan ruang penuh \(A = A \cap X\)</li><li>Hukum distributif irisan terhadap gabungan sebarang</li><li>Asosiatif dan komutatif irisan untuk irisan berhingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\mathcal{T}_A = \{A \cap U \mid U \in \mathcal{T}_X\}\); \(V \subseteq A\) disebut terbuka relatif di \(A\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa \(\emptyset = A \cap \emptyset\) dan \(A = A \cap X\). (2) Ambil \(\{A \cap U_\alpha\}\), tulis \(\bigcup (A \cap U_\alpha) = A \cap (\bigcup U_\alpha)\). (3) Ambil irisan berhingga \(\bigcap_{k=1}^n (A \cap U_k) = A \cap (\bigcap_{k=1}^n U_k)\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(A = [0,1] \subset \mathbb{R}\), himpunan \([0, 1/2) = [0,1] \cap (-1, 1/2)\) terbuka relatif di \(A\) meski bukan terbuka di \(\mathbb{R}\). Latihan: tunjukkan bahwa \(\{1/2\}\) bukan terbuka di \([0,1]\), sedangkan \(\{2\}\) terbuka relatif di \(A = [0,1) \cup \{2\}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus di mana \(A\) sendiri diberi topologi independen di luar inklusi (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Memakai konsep topologi awal (1.B) dan menjadi dasar seluruh Bab 3 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menulis bahwa \(V\) terbuka di \(A\) berarti \(V\) harus terbuka di ruang induk \(X\).</p>
  </details>

  <details>
  <summary><h3>B. Himpunan tertutup, penutup (closure), dan interior relatif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan operasi closure/interior pada subruang \(A\) terhadap operasi serupa di ruang induk \(X\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung \(\mathrm{Cl}_A(B)\) dan membandingkannya dengan \(\mathrm{Cl}_X(B) \cap A\) serta \(\mathrm{Int}_A(B)\) terhadap \(\mathrm{Int}_X(B)\).</p>
  <h4>Poin bahasan</h4><ul><li>Karakterisasi tertutup relatif: \(F = A \cap C\) dengan \(C\) tertutup di \(X\)</li><li>Identitas tepat \(\mathrm{Cl}_A(B) = \mathrm{Cl}_X(B) \cap A\)</li><li>Inklusi searah \(\mathrm{Int}_X(B) \subseteq \mathrm{Int}_A(B)\) yang bisa ketat</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\mathrm{Cl}_A(B)\), \(\mathrm{Int}_A(B)\), dan \(\partial_A(B)\) untuk \(B \subseteq A \subseteq X\) (Munkres, 2000; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk tertutup relatif, gunakan komplemen \(A \setminus (A \cap U) = A \cap (X \setminus U)\). (2) Untuk closure, buktikan kesetaraan dua inklusi memakai himpunan tertutup terkecil. (3) Untuk interior, gunakan fakta \(U \subseteq B \Rightarrow A \cap U \subseteq B\).</p>
  <h4>Contoh &amp; latihan</h4><p>Misal \(X = \mathbb{R}\), \(A = (0,1]\), dan \(B = (0, 1/2]\). Maka \(\mathrm{Cl}_A(B) = (0, 1/2] = [0, 1/2] \cap (0,1]\). Sementara untuk \(B = (0,1]\), \(\mathrm{Int}_X(B) = (0,1) \subsetneq (0,1] = \mathrm{Int}_A(B)\). Latihan: hitung \(\mathrm{Cl}_A(B)\) dan \(\mathrm{Int}_A(B)\) untuk \(A = \mathbb{Q}\), \(B = \mathbb{Q} \cap (0,1)\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas batas topologis permukaan manifold (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung dari 2.A; dipakai pada soal garis dan bidang di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira \(\mathrm{Int}_A(B)\) selalu sama dengan \(\mathrm{Int}_X(B) \cap A\).</p>
  </details>

  <details>
  <summary><h3>C. Basis subruang dan pembatasan basis ruang induk</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa irisan elemen basis \(X\) dengan \(A\) langsung membentuk basis bagi \(\mathcal{T}_A\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menurunkan basis \(\mathcal{B}_A\) tanpa membangun ulang seluruh \(\mathcal{T}_A\).</p>
  <h4>Poin bahasan</h4><ul><li>Bukti \(\mathcal{B}_A = \{A \cap B : B \in \mathcal{B}_X\}\) adalah basis \(\mathcal{T}_A\)</li><li>Aplikasi pada bola terbuka metrik \(B_A(a,r) = A \cap B_X(a,r)\)</li><li>Kasus subruang diskrit saat setiap titik memiliki irisan singleton</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Basis \(\mathcal{B}_X\) bagi \((X, \mathcal{T}_X)\) dan basis induksi \(\mathcal{B}_A = \{A \cap B \mid B \in \mathcal{B}_X\}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil sebarang \(V = A \cap U \in \mathcal{T}_A\) dan \(a \in V\). (2) Pilih \(B \in \mathcal{B}_X\) dengan \(a \in B \subseteq U\). (3) Verifikasi \(a \in A \cap B \subseteq V\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(A = \mathbb{Z} \subset \mathbb{R}\), irisan \((-1/2 + n, 1/2 + n) \cap \mathbb{Z} = \{n\}\) sehingga topologi subruang pada \(\mathbb{Z}\) adalah diskrit. Latihan: tentukan basis subruang paling sederhana untuk \(A = [0,1) \cup \{2\} \subset \mathbb{R}\).</p>
  <h4>Batas Cakupan</h4><p>Pembentukan basis pada ruang produk ditunda ke Bab 5 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: definisi basis (Buku 06) dan 2.A. Menyiapkan 2.D dan 3.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan adanya basis berbeda pada \(A\) yang tidak berasal dari irisan tunggal elemen basis tetap.</p>
  </details>

  <details>
  <summary><h3>D. Keterbukaan dan ketertutupan berjenjang (transitivitas subruang)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji sifat transitif topologi subruang dan syarat kapan terbuka di \(A\) berarti terbuka di \(X\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan \((\mathcal{T}_A)_B = \mathcal{T}_B\) untuk \(B \subseteq A \subseteq X\) serta syarat cukup keterbukaan di \(X\).</p>
  <h4>Poin bahasan</h4><ul><li>Kesetaraan topologi berjenjang \(B \subseteq A \subseteq X\)</li><li>Teorema: jika \(V\) terbuka di \(A\) dan \(A\) terbuka di \(X\), maka \(V\) terbuka di \(X\)</li><li>Versi dual untuk himpunan tertutup bila \(A\) tertutup di \(X\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai inklusi \(B \subseteq A \subseteq X\); notasi \(V \in \mathcal{T}_A\) dan \(A \in \mathcal{T}_X \implies V \in \mathcal{T}_X\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis elemen \((\mathcal{T}_A)_B\) sebagai \(B \cap (A \cap U)\). (2) Gunakan \(B \subseteq A\) sehingga \(B \cap A = B\). (3) Untuk keterbukaan penuh, periksa apakah \(A\) terbuka di \(X\).</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan \((0,1) \times \{0\}\) terbuka pada sumbu-\(x\) \(A = \mathbb{R} \times \{0\}\), tetapi tidak terbuka di \(\mathbb{R}^2\) karena sumbu-\(x\) bukan himpunan terbuka di \(\mathbb{R}^2\). Latihan: buktikan bahwa jika \(F\) tertutup di \(A\) dan \(A\) tertutup di \(X\), maka \(F\) tertutup di \(X\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat embedding topologis atau submanifold (Buku 10) (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan menuju pewarisan lokal di Bab 3 dan kekeliruan umum di Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka subruang dari subruang menghasilkan topologi yang berbeda dari subruang langsung.</p>
  </details>

  <details>
  <summary><h3>E. Topologi subruang pada ruang urutan dan jebakan urutan kamus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa topologi subruang pada \(A\) tidak selalu sama dengan topologi urutan yang diinduksi oleh urutan parsial \(A\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan topologi subruang versus topologi urutan pada contoh klasik di \(\mathbb{R}\) dan \(\mathbb{R}^2\).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi ulang topologi urutan pada \(A\) (mengacu Buku 07)</li><li>Kasus di mana kedua topologi bertepatan (misal himpunan konveks di \(X\))</li><li>Contoh tandingan klasik \(A = [0,1) \cup \{2\} \subset \mathbb{R}\) dan \(I^2\) berurutan kamus</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan cembung urutan (order-convex); \(\mathbb{R}^2\) dengan urutan leksikografis \(\prec_{\mathrm{lex}}\) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan basis topologi subruang \(\mathcal{B}_{\mathrm{sub}}\). (2) Tentukan basis topologi urutan \(\mathcal{B}_{\mathrm{ord}}\) dari sinar/selang terbuka di \(A\). (3) Cari titik \(a \in A\) yang punya lingkungan berbeda di salah satu topologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(Y = [0,1] \times \{0,1\}\) sebagai subruang \(\mathbb{R}^2\) berurutan kamus, titik \((1,0)\) memiliki lingkungan \(\{(1,0)\}\) di topologi subruang karena \(Y \cap (\{1\} \times (-1,1)) = \{(1,0)\}\), namun tidak di topologi urutan. Latihan: bandingkan topologi subruang dan urutan pada \(A = [0,1) \cup \{2\}\) di \(\mathbb{R}\).</p>
  <h4>Batas Cakupan</h4><p>Uraian menyeluruh tentang aksioma topologi urutan berada di Buku 07 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menautkan langsung Buku 07 ke Bab 2 ini dan memperingatkan pembaca sebelum Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan urutan induksi selalu melahirkan topologi yang sama dengan topologi subruang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat pewarisan subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji sifat topologis utama—aksioma pemisahan, pencacahan, keterpisahan, kekompakan, dan keterhubungan—apakah diwarisi oleh subruang sebarang atau hanya subruang tertutup/terbuka.</p>

  <details>
  <summary><h3>A. Pewarisan aksioma pemisahan T0, T1, T2, dan reguler</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan sifat herediter untuk \(T_0, T_1, T_2\), dan regularitas (\(T_3\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan secara singkat bahwa subruang dari ruang Hausdorff dan ruang reguler tetap Hausdorff dan reguler.</p>
  <h4>Poin bahasan</h4><ul><li>Uji pemisahan dua titik \(a, b \in A\) memakai irisan \(A \cap U, A \cap V\)</li><li>Pembuktian regularitas pada subruang lewat tertutup relatif \(F = A \cap C\)</li><li>Alasan mengapa ke-normalan (\(T_4\)) gagal bersifat herediter penuh</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aksioma \(T_0, T_1, T_2\) (Hausdorff), \(T_3\) (reguler + \(T_1\)), dan \(T_4\) (normal + \(T_1\)) (Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk \(T_2\): ambil \(x \neq y \in A\), temukan \(U, V \in \mathcal{T}_X\) saling lepas, lalu bentuk \(A \cap U, A \cap V\). (2) Untuk reguler: ambil \(a \notin F\) tertutup di \(A\), tulis \(F = A \cap C\) dengan \(a \notin C\), lalu pisahkan \(a\) dan \(C\) di \(X\). (3) Iris lingkungan pemisah dengan \(A\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(X\) Hausdorff dan \(A \subseteq X\), maka setiap dua titik di \(A\) tetap terpisah oleh dua irisan terbuka saling lepas. Latihan: buktikan bahwa setiap subruang dari ruang metrik tetap metrik (sehingga otomatis \(T_4\) dan membuktikan sifat non-metrik bila ada subruang tak normal).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang Tychonoff secara penuh; cukup menyebut regularitas lengkap sebagai catatan (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.A–2.B. Berlanjut ke pengecualian normalitas di 3.B dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua himpunan tertutup saling lepas di \(A\) pasti dapat diperluas menjadi dua himpunan tertutup saling lepas di \(X\).</p>
  </details>

  <details>
  <summary><h3>B. Kegagalan pewarisan normalitas dan subruang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan normalitas diwarisi (subruang tertutup) dan kapan gagal (subruang sebarang seperti papan Tychonoff).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan subruang tertutup dari ruang normal tetap normal serta mengenal contoh tandingan klasik.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti: \(F_1, F_2\) tertutup di \(A\) dan \(A\) tertutup di \(X \implies F_1, F_2\) tertutup di \(X\)</li><li>Pengantar singkat papan Tychonoff (Tychonoff plank) sebagai ruang normal yang memuat subruang tak normal</li><li>Konsep ruang normal sempurna / herediter normal (\(T_5\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Papan Tychonoff \(T = [0,\omega_1] \times [0,\omega] \setminus \{(\omega_1,\omega)\}\) sebagai subruang terbuka dari ruang kompak Hausdorff \([0,\omega_1] \times [0,\omega]\) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bila \(A\) tertutup di \(X\): pakai transitivitas himpunan tertutup (2.D) lalu terapkan sifat normalitas \(X\). (2) Bila \(A\) tidak tertutup: cari dua himpunan tertutup relatif yang closure-nya di \(X\) bertemu.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam papan Tychonoff, dua sisi batas \(A = \{\omega_1\} \times [0,\omega)\) dan \(B = [0,\omega_1) \times \{\omega\}\) tertutup relatif dan saling lepas, tetapi tidak bisa dipisahkan oleh himpunan terbuka saling lepas. Latihan: buktikan setiap subruang tertutup dari ruang normal pasti normal.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ordinal \(\omega_1\) tidak diuraikan mendalam; hanya dipakai sebagai fakta contoh tandingan (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 2.D dan 3.A dengan tabel perbandingan sifat di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira normalitas diwarisi oleh semua subruang terbuka karena ruang induknya kompak Hausdorff.</p>
  </details>

  <details>
  <summary><h3>C. Aksioma pencacahan pertama, kedua, dan separabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis nasib basis lingkungan terbilang, basis terbilang, dan subhimpunan rapat terbilang pada subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan \(C_1\) dan \(C_2\) herediter, sementara separabilitas bisa gagal pada subruang.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti \(C_1\) (first-countable) dan \(C_2\) (second-countable) bersifat herediter lewat \(\mathcal{B}_A\)</li><li>Bukti separabilitas diwarisi oleh subruang terbuka</li><li>Contoh tandingan: garis anti-diagonal pada bidang Sorgenfrey \(\mathbb{R}_\ell^2\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Basis lokal \(\mathcal{U}_x\), basis terbilang \(\mathcal{B}\), dan himpunan rapat \(D\) (\(\mathrm{Cl}(D) = X\)) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk \(C_2\): ambil basis terbilang \(\mathcal{B}_X\), bentuk \(\mathcal{B}_A = \{A \cap B : B \in \mathcal{B}_X\}\) yang tetap terbilang. (2) Untuk subruang terbuka pada ruang separabel: iris himpunan rapat \(D\) dengan \(U\) terbuka. (3) Uji apakah \(D \cap U\) rapat di \(U\).</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang Sorgenfrey \(\mathbb{R}_\ell^2\) separabel karena \(\mathbb{Q} \times \mathbb{Q}\) rapat, namun subruang tertutup \(L = \{(x,-x) : x \in \mathbb{R}\}\) memiliki topologi diskrit tak terbilang sehingga tidak separabel. Latihan: buktikan bahwa setiap subruang terbuka dari ruang separabel pasti separabel.</p>
  <h4>Batas Cakupan</h4><p>Topologi Sorgenfrey \(\mathbb{R}_\ell\) hanya dipakai sebagai contoh; pembangunan basisnya ada di Buku 06–07 (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Memakai basis subruang dari 2.C; dirujuk kembali di Bab 4 ketika membahas produk ruang Sorgenfrey.</p>
  <h4>Kesalahan umum</h4><p>Mengira subhimpunan dari ruang separabel pasti memuat titik dari himpunan rapat awal.</p>
  </details>

  <details>
  <summary><h3>D. Kekompakan dan subruang tertutup versus subruang sebarang</h3></summary>
  <p><strong>Catatan:</strong> Membedakan perilaku kekompakan terhadap subruang umum dibandingkan subruang tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan setiap subruang tertutup dari ruang kompak tetap kompak serta memberi contoh subruang tak kompak.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti lewat peliputan terbuka \(\{A \cap U_\alpha\}\) ditambah \(X \setminus A\)</li><li>Hubungan dengan ruang Hausdorff: subruang kompak di ruang Hausdorff pasti tertutup</li><li>Contoh subruang tak kompak \((0,1) \subset [0,1]\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peliputan terbuka (open cover) dan subpeliputan berhingga (finite subcover) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil peliputan terbuka \(\{V_\alpha\}\) dari \(A\) tertutup di ruang kompak \(X\). (2) Tulis \(V_\alpha = A \cap U_\alpha\), lalu tambahkan \(X \setminus A\) menjadi peliputan \(X\). (3) Ambil subpeliputan berhingga dan buang \(X \setminus A\).</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan \((0,1)\) bukan kompak di \([0,1]\) karena peliputan \(\{(1/n, 1) : n \ge 2\}\) tidak punya subpeliputan berhingga; namun \([1/4, 3/4]\) tertutup di \([0,1]\) sehingga kompak. Latihan: buktikan bahwa pada ruang Hausdorff, gabungan dua subruang kompak adalah kompak dan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Teorema Heine-Borel di \(\mathbb{R}^n\) dan kekompakan barisan dibahas di cabang analisis/ruang metrik (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.B (tertutup relatif). Digunakan kembali di Bab 6 untuk teorema Tychonoff.</p>
  <h4>Kesalahan umum</h4><p>Menulis peliputan terbuka untuk \(A\) tanpa mengaitkannya ke himpunan terbuka \(U_\alpha\) pada ruang induk \(X\).</p>
  </details>

  <details>
  <summary><h3>E. Latihan membuktikan atau membantah pewarisan sifat subruang</h3></summary>
  <p><strong>Catatan:</strong> Melatih strategi pemilihan antara bukti umum atau contoh tandingan untuk soal pewarisan sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan status herediter sifat keterhubungan, keterhubungan lintasan, dan sifat Lindelöf.</p>
  <h4>Poin bahasan</h4><ul><li>Contoh kegagalan keterhubungan pada subruang \(\mathbb{R} \setminus \{0\} \subset \mathbb{R}\)</li><li>Uji sifat Lindelöf pada subruang tertutup versus subruang sebarang</li><li>Prosedur menyusun argumen bukti atau contoh tandingan yang minimal</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sifat Lindelöf (setiap peliputan terbuka punya subpeliputan terbilang) dan keterhubungan (connectedness) (Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tanyakan apakah definisi sifat dapat ditarik ke \(A\) lewat \(A \cap U\) atau tertutup relatif. (2) Jika ya, tulis bukti langsung. (3) Jika tidak, uji subruang seperti diskrit tak terbilang, garis rasional, atau papan Tychonoff.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun \(\mathbb{R}\) terhubung, subruang \(\{0,1\} \subset \mathbb{R}\) jelas tak terhubung. Sementara sifat Lindelöf diwarisi oleh subruang tertutup (dengan trik menambahkan \(X \setminus A\) seperti 3.D). Latihan: buktikan setiap subruang tertutup dari ruang Lindelöf bersifat Lindelöf.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas klasifikasi penuh komponen terhubung (dibahas terpisah di cabang Topologi lanjutan) (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 3 dan mempersiapkan transisi ke Bab 4 tentang topologi produk.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu contoh positif untuk menyimpulkan bahwa suatu sifat bersifat herediter.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Topologi produk berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun topologi hasil kali Kartesius berhingga \(X \times Y\) dan \(X_1 \times \dots \times X_n\), memeriksa sifat kotak terbuka, proyeksi, serta contoh geometris.</p>

  <details>
  <summary><h3>A. Definisi topologi produk pada X × Y lewat persegi terbuka</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan basis \(\mathcal{B} = \{U \times V : U \in \mathcal{T}_X,\, V \in \mathcal{T}_Y\}\) pada hasil kali dua ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa kumpulan persegi terbuka memenuhi dua aksioma basis topologi pada \(X \times Y\).</p>
  <h4>Poin bahasan</h4><ul><li>Aksioma peliputan: \((x,y) \in X \times Y\)</li><li>Rumus irisan dua persegi: \((U_1 \times V_1) \cap (U_2 \times V_2) = (U_1 \cap U_2) \times (V_1 \cap V_2)\)</li><li>Fakta bahwa gabungan dua persegi terbuka belum tentu berupa persegi terbuka</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hasil kali Kartesius \(X \times Y\); elemen basis persegi terbuka \(U \times V\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan \(X \times Y\) sendiri merupakan anggota koleksi karena \(X \in \mathcal{T}_X, Y \in \mathcal{T}_Y\). (2) Hitung irisan dua elemen koleksi dan periksa kedua faktornya terbuka. (3) Definisikan \(\mathcal{T}_{X \times Y}\) sebagai semua gabungan persegi terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R} \times \mathbb{R}\), cakram terbuka \(x^2 + y^2 &lt; 1\) terbuka karena untuk setiap titik \((a,b)\) di dalamnya terdapat persegi \((a-\delta, a+\delta) \times (b-\delta, b+\delta)\) yang termuat di dalam cakram. Latihan: buktikan bahwa himpunan \(U \times V\) bukan merupakan bentuk umum dari setiap himpunan terbuka di \(\mathbb{R}^2\).</p>
  <h4>Batas Cakupan</h4><p>Generalisasi ke produk tak berhingga ditunda ke Bab 6 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Berpijak pada aksioma basis (Buku 06) dan menjadi fondasi bagi Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menulis \(\mathcal{T}_{X \times Y} = \{U \times V : U \in \mathcal{T}_X, V \in \mathcal{T}_Y\}\), padahal himpunan itu hanya basis, bukan seluruh topologi.</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan proyeksi dan keterbukaan proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa proyeksi \(\pi_1, \pi_2\) kontinu dan merupakan pemetaan terbuka, tetapi tidak selalu tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kontinuitas serta keterbukaan \(\pi_1 : X \times Y \to X\) dan menunjukkan contoh tandingan ketertutupan.</p>
  <h4>Poin bahasan</h4><ul><li>Prapeta \(\pi_1^{-1}(U) = U \times Y\) sebagai dasar kontinuitas</li><li>Peta persegi \(\pi_1(U \times V) = U\) (bila \(V \neq \emptyset\)) sebagai bukti peta terbuka</li><li>Contoh tandingan proyeksi tak tertutup: hiperbola \(xy = 1\) di \(\mathbb{R}^2\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Proyeksi kanonik \(\pi_1(x,y) = x\), \(\pi_2(x,y) = y\); pemetaan terbuka (open map) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk kontinuitas, ambil \(U \in \mathcal{T}_X\) dan tunjukkan \(\pi_1^{-1}(U) = U \times Y \in \mathcal{T}_{X \times Y}\). (2) Untuk keterbukaan, tulis terbuka \(W = \bigcup (U_\alpha \times V_\alpha)\) lalu gunakan \(\pi_1(\bigcup A_\alpha) = \bigcup \pi_1(A_\alpha)\). (3) Untuk uji tertutup, periksa himpunan tak berbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Hiperbola \(H = \{(x,y) \in \mathbb{R}^2 : xy = 1\}\) tertutup di \(\mathbb{R}^2\), tetapi proyeksinya \(\pi_1(H) = \mathbb{R} \setminus \{0\}\) tidak tertutup di \(\mathbb{R}\). Latihan: buktikan \(\pi_1(X \times Y)\) tertutup jika \(Y\) kompak (pengantar Tube Lemma).</p>
  <h4>Batas Cakupan</h4><p>Sifat umum pemetaan tertutup dan pemetaan kuotient dibahas lebih lengkap di Buku 09 dan Bab 8 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4.A. Dipakai untuk membuktikan sifat universal produk pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua proyeksi otomatis memetakan himpunan tertutup menjadi himpunan tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Interaksi produk dengan subruang dan operasi closure</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa topologi subruang pada \(A \times B \subseteq X \times Y\) sama dengan topologi produk dari masing-masing subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan \((A \times B)_{\mathrm{sub}} = A_{\mathrm{sub}} \times B_{\mathrm{sub}}\) dan \(\mathrm{Cl}_{X \times Y}(A \times B) = \mathrm{Cl}_X(A) \times \mathrm{Cl}_Y(B)\).</p>
  <h4>Poin bahasan</h4><ul><li>Kesetaraan basis \((A \times B) \cap (U \times V) = (A \cap U) \times (B \cap V)\)</li><li>Pembuktian dua arah untuk rumus closure produk</li><li>Rumus serupa untuk interior \(\mathrm{Int}(A \times B) = \mathrm{Int}(A) \times \mathrm{Int}(B)\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subruang persegi \(A \times B \subseteq X \times Y\); closure \(\mathrm{Cl}(A) \times \mathrm{Cl}(B)\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan elemen basis dari kedua topologi menggunakan identitas himpunan \((A \times B) \cap (U \times V) = (A \cap U) \times (B \cap V)\). (2) Untuk closure, gunakan lingkungan persegi \((x,y) \in U \times V\) yang memotong \(A \times B\) tepat bila \(U \cap A \neq \emptyset\) dan \(V \cap B \neq \emptyset\).</p>
  <h4>Contoh &amp; latihan</h4><p>Di \(\mathbb{R}^2\), jika \(A = [0,1)\) dan \(B = (2,3]\), maka \(\mathrm{Cl}_{\mathbb{R}^2}(A \times B) = [0,1] \times [2,3]\) dan \(\mathrm{Int}_{\mathbb{R}^2}(A \times B) = (0,1) \times (2,3)\). Latihan: buktikan bahwa \(\mathrm{Int}(A \times B) = \mathrm{Int}(A) \times \mathrm{Int}(B)\) berlaku tanpa syarat tambahan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus closure untuk irisan himpunan tak berbentuk produk \(S \subseteq X \times Y\) (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 (subruang) dengan 4.A (produk).</p>
  <h4>Kesalahan umum</h4><p>Menyangka batas \(\partial(A \times B)\) sama dengan \(\partial A \times \partial B\), padahal yang benar adalah \((\partial A \times \mathrm{Cl} B) \cup (\mathrm{Cl} A \times \partial B)\).</p>
  </details>

  <details>
  <summary><h3>D. Perluasan ke produk berhingga n faktor dan asosiatifitas</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan topologi produk pada \(X_1 \times X_2 \times \dots \times X_n\) lewat kotak terbuka berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi basis \(\prod_{k=1}^n U_k\) dan sifat identifikasi \((X \times Y) \times Z \cong X \times (Y \times Z)\).</p>
  <h4>Poin bahasan</h4><ul><li>Basis kotak berhingga \(\mathcal{B}_n = \{U_1 \times \dots \times U_n : U_k \in \mathcal{T}_k\}\)</li><li>Pembuktian induktif bahwa \(\mathcal{T}_{X \times Y \times Z}\) selaras dengan iterasi biner</li><li>Kesesuaian dengan topologi baku \(\mathbb{R}^n\) dari metrik Euklides</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Produk berhingga \(\prod_{k=1}^n X_k\) dengan proyeksi \(\pi_k : \prod X_j \to X_k\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan kotak terbuka \(U_1 \times \dots \times U_n\). (2) Periksa irisan dua kotak per koordinat. (3) Buktikan setiap bola Euklides memuat kotak terbuka dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R}^3\), kubus terbuka \((x_0-\delta, x_0+\delta)^3\) termuat di bola \(B(p, r)\) bila \(\delta &lt; r/\sqrt{3}\), sehingga topologi produk \(\mathbb{R} \times \mathbb{R} \times \mathbb{R}\) sama dengan topologi metrik \(\mathbb{R}^3\). Latihan: tentukan nilai \(\delta\) terhadap \(r\) untuk \(\mathbb{R}^n\) secara umum.</p>
  <h4>Batas Cakupan</h4><p>Kasus tak berhingga dibahas tersendiri pada Bab 6 karena perbedaan produk versus kotak (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Lanjutan 4.A–4.C dan menyiapkan konsep basis umum di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak tak hingga \(\max_k |x_k - y_k|\) dan jarak Euklides memberi topologi berbeda pada \(\mathbb{R}^n\).</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa himpunan terbuka pada produk non-metrik</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi himpunan terbuka pada produk yang melibatkan topologi diskrit, kofinit, atau Sorgenfrey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan dan menguji keterbukaan pada \(\mathbb{R} \times \mathbb{Z}_d\) dan bidang Sorgenfrey \(\mathbb{R}_\ell^2\).</p>
  <h4>Poin bahasan</h4><ul><li>Irisan persegi pada \(\mathbb{R} \times \mathbb{R}_d\) (garis vertikal terbuka sebagai irisan tipis)</li><li>Struktur lingkungan sudut kiri-bawah \([a,b) \times [c,d)\) di \(\mathbb{R}_\ell^2\)</li><li>Ciri bahwa himpunan diagonal terbalik di \(\mathbb{R}_\ell^2\) berdiskrit</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\mathbb{R}_d\) (topologi diskrit), \(\mathbb{R}_\ell\) (batas bawah / Sorgenfrey) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan basis masing-masing faktor. (2) Kalikan kedua elemen basis. (3) Uji apakah setiap titik pada himpunan \(S\) mempunyai persegi basis di dalam \(S\).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam \(\mathbb{R}_\ell^2\), himpunan \(S = \{(x,y) : x + y \ge 0\}\) terbuka karena untuk \((a,-a) \in S\) persegi \([a, a+1) \times [-a, -a+1) \subseteq S\). Latihan: periksa apakah \(T = \{(x,y) : x + y &gt; 0\}\) terbuka di \(\mathbb{R}_\ell^2\) dan apakah \(\{(x,-x)\}\) tertutup.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat normalitas bidang Sorgenfrey secara tuntas; cukup keterbukaan dasar (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Memperkuat 3.C (bidang Sorgenfrey) dan menjadi jembatan ke Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan intuisi cakram Euklides saat menguji keterbukaan pada ruang produk non-Euklides.</p>
  </details>

  <details>
  <summary><h3>F. Pewarisan sifat dasar pada produk berhingga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum dan membuktikan pewarisan Hausdorff, \(C_2\), separabilitas, dan keterhubungan pada produk berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa \(X \times Y\) Hausdorff dan separabel bila masing-masing faktor demikian.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti \(X \times Y\) Hausdorff memakai proyeksi koordinat yang berbeda</li><li>Bukti \(D_X \times D_Y\) rapat terbilang di \(X \times Y\)</li><li>Fakta pewarisan normalitas gagal pada \(\mathbb{R}_\ell \times \mathbb{R}_\ell\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pasangan titik \((x_1, y_1) \neq (x_2, y_2)\) dan himpunan rapat \(D_X \times D_Y\) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk Hausdorff: tanpa mengurangi keumuman misalkan \(x_1 \neq x_2\), pisahkan \(x_1, x_2\) dengan \(U_1, U_2\), lalu bentuk \(U_1 \times Y\) dan \(U_2 \times Y\). (2) Untuk separabilitas: periksa setiap persegi tak kosong \(U \times V\) memotong \(D_X \times D_Y\).</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang \(\mathbb{R}_\ell\) bersifat normal dan separabel, tetapi produk dua salinannya \(\mathbb{R}_\ell^2\) tidak normal (dibuktikan lewat Lemma Jones atau kategori). Latihan: buktikan \(X \times Y\) memenuhi \(C_1\) jika \(X\) dan \(Y\) memenuhi \(C_1\).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kekompakan produk berhingga dibahas bersama kasus umum di Bab 6 atau Buku 09/10 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel sifat di Bab 11 dan memperlihatkan kontras terhadap Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa produk dua ruang normal selalu menghasilkan ruang normal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Basis produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan diri pada efisiensi representasi basis dan subbasis untuk topologi produk, termasuk syarat kesetaraan dua basis serta pemisahan dari topologi kotak.</p>

  <details>
  <summary><h3>A. Membangun basis produk langsung dari basis masing-masing faktor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika \(\mathcal{B}_X\) basis \(X\) dan \(\mathcal{B}_Y\) basis \(Y\), maka \(\{B_1 \times B_2\}\) basis \(X \times Y\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan basis efisien \(\mathbb{R}^2\) dari selang rasional saja tanpa memakai semua himpunan terbuka.</p>
  <h4>Poin bahasan</h4><ul><li>Kriteria basis dari elemen terbuka: setiap \((x,y) \in W\) memuat \(B_1 \times B_2 \subseteq W\)</li><li>Pembuktian menggunakan dua langkah pemilihan elemen basis per faktor</li><li>Penurunan kardinalitas basis (basis terbilang pada produk berhingga ruang \(C_2\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\mathcal{B}_1 \times \mathcal{B}_2 = \{B_1 \times B_2 \mid B_1 \in \mathcal{B}_1, B_2 \in \mathcal{B}_2\}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil sebarang \(W \in \mathcal{T}_{X \times Y}\) dan \((x,y) \in W\). (2) Pilih \(U \times V\) dengan \((x,y) \in U \times V \subseteq W\). (3) Pilih \(B_1 \in \mathcal{B}_1\) di \(U\) dan \(B_2 \in \mathcal{B}_2\) di \(V\), lalu bentuk \(B_1 \times B_2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(\mathcal{B}_{\mathbb{Q}} = \{(p,q) : p,q \in \mathbb{Q}, p &lt; q\}\), maka persegi dengan titik sudut rasional membentuk basis terbilang bagi \(\mathbb{R}^2\). Latihan: buktikan bahwa himpunan persegi berpusat di titik rasional dengan sisi sama panjang juga merupakan basis bagi \(\mathbb{R}^2\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrisasi ruang berbasis terbilang (Teorema Urysohn) (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4.A dan definisi basis (Buku 06). Dipakai langsung di 5.B–5.E.</p>
  <h4>Kesalahan umum</h4><p>Menyangka perkalian dua subbasis secara langsung selalu menghasilkan subbasis produk yang benar.</p>
  </details>

  <details>
  <summary><h3>B. Subbasis produk dari prapeta proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa topologi produk dibangkitkan oleh subbasis \(\mathcal{S} = \{\pi_1^{-1}(U)\} \cup \{\pi_2^{-1}(V)\}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan kesamaan topologi yang dibangkitkan oleh subbasis proyeksi dengan basis persegi terbuka.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk elemen subbasis berupa pita vertikal \(U \times Y\) dan pita horizontal \(X \times V\)</li><li>Irisan dua pita berbeda menghasilkan persegi \(U \times V\)</li><li>Keunggulan definisi subbasis saat berpindah ke indeks tak berhingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subbasis \(\mathcal{S} = \bigcup_{k=1}^n \{\pi_k^{-1}(U_k) : U_k \in \mathcal{T}_k\}\) (Munkres, 2000; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan semua pita \(\pi_k^{-1}(U_k)\). (2) Ambil irisan berhingga pita untuk membentuk basis. (3) Tunjukkan setiap elemen basis subbasis adalah kotak terbuka dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R}^2\), irisan pita vertikal \((0,1) \times \mathbb{R}\) dan pita horizontal \(\mathbb{R} \times (2,3)\) menghasilkan persegi \((0,1) \times (2,3)\). Latihan: tuliskan subbasis terkecil bagi produk dua ruang Sierpiński \(S \times S\).</p>
  <h4>Batas Cakupan</h4><p>Perluasan subbasis ke indeks tak berhingga dianalisis terperinci pada Bab 6 (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 1.B (topologi awal) dengan 4.A dan membuka jalan menuju 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan pita memakai gabungan (union) alih-alih irisan berhingga saat membangkitkan basis dari subbasis.</p>
  </details>

  <details>
  <summary><h3>C. Uji kesetaraan dua basis pada ruang hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Memberikan kriteria standar untuk memverifikasi bahwa dua keluarga himpunan membangkitkan topologi produk yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan basis persegi, basis cakram terbuka, dan basis intan (belah ketupat) di \(\mathbb{R}^2\).</p>
  <h4>Poin bahasan</h4><ul><li>Lemma perbandingan basis: \(\mathcal{T}_1 \subseteq \mathcal{T}_2\) jika tiap \(B_1\) memuat \(B_2\) di sebarang titiknya</li><li>Bukti ekuivalensi basis metrik \(\ell_1, \ell_2, \ell_\infty\) pada \(\mathbb{R}^2\)</li><li>Alur menyusun ketaksamaan jari-jari eksplisit</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bola terbuka \(B_p(x,r) = \{y : \|y-x\|_p &lt; r\}\) untuk \(p \in \{1, 2, \infty\}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih titik \(z \in B_1\) dari basis pertama. (2) Cari \(B_2\) dari basis kedua sedemikian hingga \(z \in B_2 \subseteq B_1\). (3) Ulangi dengan menukar peran kedua basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola \(\ell_1\) (belah ketupat) berjari-jari \(r/\sqrt{2}\) selalu termuat di dalam cakram \(\ell_2\) berjari-jari \(r\), yang termuat di dalam persegi \(\ell_\infty\) berjari-jari \(r\). Latihan: temukan jari-jari terbesar bola \(\ell_2\) yang termuat di dalam bola \(\ell_1\) berjari-jari \(r\).</p>
  <h4>Batas Cakupan</h4><p>Topologi metrik umum pada ruang bernorma tak berhingga dibahas di cabang Analisis Fungsional (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 4.D dan 5.A. Melatih teknik yang juga dipakai di 6.B saat membandingkan topologi produk dan kotak.</p>
  <h4>Kesalahan umum</h4><p>Membuktikan hanya satu arah inklusi lalu menyimpulkan kedua topologi identik.</p>
  </details>

  <details>
  <summary><h3>D. Basis lokal di sekitar titik dan implikasi pada barisan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan struktur basis produk dengan lingkungan lokal serta kekonvergenan barisan per koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa \((x_n, y_n) \to (x,y)\) di \(X \times Y\) tepat bila \(x_n \to x\) di \(X\) dan \(y_n \to y\) di \(Y\).</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk basis lokal \(\mathcal{U}_{(x,y)} = \{U \times V : U \in \mathcal{U}_x, V \in \mathcal{U}_y\}\)</li><li>Uji kekonvergenan barisan memakai kuantor \(\exists N\) untuk masing-masing faktor</li><li>Pemilihan \(N = \max(N_1, N_2)\) pada produk berhingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Barisan \((x_n, y_n)\) konvergen ke \((x,y)\) ditulis \((x_n, y_n) \to (x,y)\) (Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Arah maju: gunakan kontinuitas proyeksi \(\pi_1, \pi_2\). (2) Arah balik: ambil elemen basis lokal \(U \times V\) sekitar \((x,y)\). (3) Pilih \(N_1\) untuk \(U\), \(N_2\) untuk \(V\), lalu tetapkan \(N = \max(N_1, N_2)\).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan \((1/n, \cos(1/n))\) konvergen ke \((0,1)\) di \(\mathbb{R}^2\) karena \(1/n \to 0\) dan \(\cos(1/n) \to 1\). Latihan: buktikan bahwa jika \(f : \mathbb{R} \to \mathbb{R}^2\) punya \(f(t) = (t, \sin t)\), maka setiap titik limit barisan di citra mematuhi aturan koordinat.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan kekonvergenan barisan pada produk tak berhingga (dan kegagalan di topologi kotak) ditangani di Bab 6 (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5.A. Berhubungan dengan sifat konvergensi titik-demi-titik pada 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan \(N = \min(N_1, N_2)\) atau mengira aturan konvergensi per koordinat otomatis berlaku di semua topologi lebih halus.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pohon generasi basis untuk produk berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ceklis praktis membangun dan memeriksa basis produk pada beragam kombinasi ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih basis terbersih untuk produk ruang metrik, ruang diskrit, dan ruang urutan.</p>
  <h4>Poin bahasan</h4><ul><li>Pola pemilihan basis paling ringkas (minim elemen)</li><li>Pemeriksaan tidak adanya elemen basis berlebih atau kosong</li><li>Verifikasi aksioma kedua basis memakai ketaksamaan eksplisit</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Representasi basis minimal \(\mathcal{B}_{\min}\) untuk \(X \times Y\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi basis baku tiap faktor. (2) Bentuk produk Kartesius antar-basis. (3) Sederhanakan bila salah satu faktor diskrit (gunakan singleton \(\{y\}\)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(S^1 \times \mathbb{Z}_d\), basis paling ringkas berupa busur terbuka \(I \times \{k\}\) untuk \(k \in \mathbb{Z}\) dan busur \(I \subset S^1\). Latihan: susun basis paling ringkas bagi \(\mathbb{R}_{\mathrm{cof}} \times \{0,1\}_d\), dengan \(\mathbb{R}_{\mathrm{cof}}\) bertopologi kofinit.</p>
  <h4>Batas Cakupan</h4><p>Basis pada ruang kuotient tidak selalu berasal dari peta langsung basis; dibahas di Bab 8 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan menyiapkan perbandingan produk versus kotak di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan himpunan kosong berulang kali secara keliru ke dalam verifikasi contoh titik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Produk tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konstruksi produk ke keluarga berindeks sebarang \(\prod_{\alpha \in J} X_\alpha\), membedakan topologi produk dari topologi kotak, serta mengkaji sifat konvergensi dan teorema Tychonoff.</p>

  <details>
  <summary><h3>A. Definisi topologi produk tak berhingga dan pembatasan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan topologi produk pada \(\prod_{\alpha \in J} X_\alpha\) melalui subbasis proyeksi \(\pi_\alpha^{-1}(U_\alpha)\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat eksplisit sebuah himpunan basis di topologi produk tak berhingga.</p>
  <h4>Poin bahasan</h4><ul><li>Makna syarat \(\pi_\alpha(B) = X_\alpha\) untuk semua kecuali berhingga indeks \(\alpha\)</li><li>Perbandingan terhadap topologi paling kasar yang membuat setiap \(\pi_\alpha\) kontinu</li><li>Interpretasi ruang fungsi \(X^J\) sebagai produk salinan \(X\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Produk tak berhingga \(\prod_{\alpha \in J} X_\alpha = \{x : J \to \bigcup_\alpha X_\alpha \mid x(\alpha) \in X_\alpha\}\); subbasis \(\mathcal{S} = \{\pi_\alpha^{-1}(U_\alpha)\}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil irisan berhingga anggota subbasis \(\bigcap_{k=1}^n \pi_{\alpha_k}^{-1}(U_{\alpha_k})\). (2) Tuliskan hasilnya sebagai \(\prod_\alpha V_\alpha\) dengan \(V_\alpha = U_\alpha\) untuk \(\alpha \in \{\alpha_1,\dots,\alpha_n\}\) dan \(V_\alpha = X_\alpha\) lainnya. (3) Bentuk topologi dari gabungan sebarang elemen basis tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam ruang barisan \(\mathbb{R}^\omega = \prod_{n=1}^\infty \mathbb{R}\), himpunan \(\prod_{n=1}^\infty (-1,1)\) bukan anggota basis (dan bahkan bukan terbuka) karena membatasi tak berhingga banyak koordinat. Latihan: periksa apakah \(\{x \in \mathbb{R}^\omega : |x_1| &lt; 1 \text{ dan } x_5 &gt; 0\}\) terbuka di topologi produk.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas konstruksi produk tensor di aljabar linier atau produk ukuran di teori ukuran (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung dari 5.B dan dasar bagi sifat universal pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan terbuka pada \(\mathbb{R}^\omega\) boleh membatasi semua koordinat secara serempak seperti pada produk berhingga.</p>
  </details>

  <details>
  <summary><h3>B. Topologi kotak (box topology) dan perbedaannya dari topologi produk</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan topologi produk dengan topologi kotak yang mengizinkan pembatasan pada seluruh koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa topologi kotak strictly lebih halus dari topologi produk saat tak berhingga banyak faktor non-trivial.</p>
  <h4>Poin bahasan</h4><ul><li>Basis kotak \(\mathcal{B}_{\mathrm{box}} = \{\prod_\alpha U_\alpha : U_\alpha \in \mathcal{T}_\alpha\}\)</li><li>Bukti \(\mathcal{T}_{\mathrm{prod}} \subsetneq \mathcal{T}_{\mathrm{box}}\) pada \(\mathbb{R}^\omega\)</li><li>Alasan topologi kotak merusak kontinuitas fungsi diagonal \(f(t) = (t, t/2, t/3, \dots)\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Topologi kotak \(\mathcal{T}_{\mathrm{box}}\) dan fungsi diagonal \(f : \mathbb{R} \to \mathbb{R}^\omega\) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tunjukkan setiap elemen basis produk adalah elemen basis kotak. (2) Ambil \(W = \prod_{n=1}^\infty (-1/n, 1/n) \in \mathcal{T}_{\mathrm{box}}\). (3) Buktikan tidak ada elemen basis produk yang memuat titik nol dan termuat di \(W\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(f(t) = (t, t, t, \dots)\) dari \(\mathbb{R}\) ke \(\mathbb{R}^\omega\), prapeta dari kotak \(W = \prod_{n=1}^\infty (-1/n, 1/n)\) adalah \(\bigcap_{n=1}^\infty (-1/n, 1/n) = \{0\}\), yang tidak terbuka di \(\mathbb{R}\). Jadi \(f\) tidak kontinu ke topologi kotak, padahal kontinu ke topologi produk. Latihan: uji kontinuitas \(g(t) = (t, 2t, 3t, \dots)\) pada kedua topologi.</p>
  <h4>Batas Cakupan</h4><p>Pertanyaan metrisabilitas lanjutan pada topologi kotak di luar cakupan buku ini (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan 6.A dan kesalahan umum yang diulas pada Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Memilih topologi kotak sebagai generalisasi alami produk tak berhingga hanya karena terlihat paling simetris.</p>
  </details>

  <details>
  <summary><h3>C. Konvergensi titik-demi-titik pada ruang fungsi X^J</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa konvergensi barisan dalam topologi produk \(X^J\) persis sama dengan konvergensi titik-demi-titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan \(f_n \to f\) di \(X^J\) bertopologi produk tepat bila \(f_n(j) \to f(j)\) di \(X\) untuk setiap \(j \in J\).</p>
  <h4>Poin bahasan</h4><ul><li>Kaitan elemen basis \(\bigcap_{k=1}^m \pi_{j_k}^{-1}(U_k)\) dengan syarat berhingga titik evaluasi</li><li>Bukti perbandingan terhadap gagalnya konvergensi di topologi kotak</li><li>Contoh barisan fungsi \(f_n(x) = x^n\) pada \([0,1]\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ruang fungsi \(X^J = \prod_{j \in J} X\); topologi konvergensi titik-demi-titik (topology of pointwise convergence) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Arah maju: gunakan proyeksi evaluasi \(\pi_j(f_n) = f_n(j)\) yang kontinu. (2) Arah balik: ambil elemen basis sekitar \(f\) yang hanya membatasi \(j_1, \dots, j_m\). (3) Pilih \(N = \max_{1 \le k \le m} N_k\).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan \(f_n(x) = x^n\) konvergen di \([0,1]^{[0,1]}\) ke fungsi \(f(x) = 0\) untuk \(x &lt; 1\) dan \(f(1) = 1\) karena konvergen di setiap titik secara terpisah. Latihan: tunjukkan bahwa pada topologi kotak, barisan \(x^{(n)} = (1/n, 1/n, \dots)\) gagal konvergen ke \(0\) di \(\mathbb{R}^\omega\).</p>
  <h4>Batas Cakupan</h4><p>Topologi kompak-terbuka dan konvergensi seragam dibahas di cabang Analisis dan Buku 10/ruang fungsi (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Generalisasi langsung dari 5.D ke indeks sebarang.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi pada topologi produk \(X^J\) menjamin konvergensi seragam.</p>
  </details>

  <details>
  <summary><h3>D. Ruang metrik produk terbilang dan keterhubungan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa produk terbilang ruang metrik tetap metrizable serta menganalisis keterhubungan pada produk sebarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis metrik produk standar \(D(x,y) = \sup_n \bar{d}_n(x_n, y_n)/n\) pada \(\mathbb{R}^\omega\) dan menjelaskan mengapa \(\mathbb{R}^\omega\) terhubung.</p>
  <h4>Poin bahasan</h4><ul><li>Konstruksi metrik terbatas \(\bar{d}(a,b) = \min(d(a,b), 1)\)</li><li>Pembuktian kesetaraan topologi metrik produk dengan topologi produk terbilang</li><li>Bukti keterhubungan produk memakai irisan komponen yang memuat satu titik dasar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Metrik seragam terbatas \(D(x,y) = \sup_{n \ge 1} \frac{\min(d_n(x_n, y_n), 1)}{n}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ganti tiap metrik \(d_n\) dengan metrik terbatas \(\bar{d}_n \le 1\). (2) Kalikan faktor \(1/n\) sehingga koordinat besar hanya memberi kontribusi kecil. (3) Periksa bola terbuka \(B_D(x,\varepsilon)\) hanya membatasi koordinat \(n \le 1/\varepsilon\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R}^\omega\), untuk \(\varepsilon = 1/4\), syarat \(D(x,y) &lt; 1/4\) memaksa \(|x_n - y_n| &lt; n/4\) untuk \(n=1,2,3,4\) (khususnya \(n=4\) memaksa \(|x_4 - y_4| &lt; 1\)), sementara koordinat \(n \ge 5\) bebas karena \(1/n \le 1/5 &lt; 1/4\). Latihan: periksa apakah \(D(x,y) = \sup_n \min(|x_n - y_n|, 1)\) (tanpa faktor \(1/n\)) menghasilkan topologi yang sama dengan topologi produk.</p>
  <h4>Batas Cakupan</h4><p>Produk tak terbilang \(\mathbb{R}^J\) tidak memenuhi \(C_1\) sehingga tidak metrizable (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 01–05 (Ruang Metrik) ke 6.A–6.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap produk tak berhingga ruang metrik selalu dapat dimetrisasi memakai metrik \(\sup_n d_n(x_n, y_n)\) tanpa pembobotan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penerapan Teorema Tychonoff dan batas normalitas produk</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan pernyataan Teorema Tychonoff tanpa bukti penuh (Zorn) serta konsekuensi normalitas produk (hasil Nogura).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Teorema Tychonoff pada kubus Hilbert \([0,1]^\omega\) dan menjelaskan mengapa hasil kali ruang kompak Hausdorff dengan ruang normal belum tentu normal.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan Teorema Tychonoff: produk sebarang ruang kompak tetap kompak</li><li>Aplikasi pada himpunan Cantor \(\{0,1\}^\omega\) dan kubus Hilbert \([0,1]^\omega\)</li><li>Catatan penelitian Nogura (1976) tentang tightness ruang kompak Hausdorff dan normalitas produk</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kubus Hilbert \(I^\omega = \prod_{n=1}^\infty [0,1]\); himpunan Cantor \(C \cong \{0,1\}^\omega\); sifat countably tight (Munkres, 2000; Nogura, 1976).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa kekompakan setiap faktor \(X_\alpha\). (2) Terapkan Tychonoff untuk menyimpulkan kekompakan \(\prod X_\alpha\) pada topologi produk (bukan kotak!). (3) Bila memeriksa normalitas \(X \times K\) untuk \(K\) kompak Hausdorff, periksa apakah \(K\) countably tight (Nogura, 1976).</p>
  <h4>Contoh &amp; latihan</h4><p>Kubus Hilbert \([0,1]^\omega\) kompak karena setiap \([0,1]\) kompak, dan tetap metrizable; sebaliknya pada topologi kotak \([0,1]^\omega\) tidak kompak. Menurut Steen &amp; Seebach (1995) dan analisis Nogura (1976), produk \([0,\omega_1) \times [0,1]^{\omega_1}\) gagal normal karena \([0,\omega_1)\) tidak kompak dan produknya bahkan tidak normal karena \([0,1]^{\omega_1}\) tidak countably tight. Latihan: berikan peliputan terbuka pada \(\{0,1\}^\omega\) bertopologi kotak yang tidak memiliki subpeliputan berhingga.</p>
  <h4>Batas Cakupan</h4><p>Bukti lengkap Teorema Tychonoff berbasis Lemma Zorn / Aksioma Pemilihan berada di kursus topologi lanjutan (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan menjadi acuan utama bagi Bab 11 (tabel sifat produk) dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Teorema Tychonoff pada topologi kotak, padahal teorema itu gagal total pada topologi kotak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sifat universal produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan karakterisasi pemetaan kontinu ke dalam ruang produk, membuktikan ketunggalan hingga homeomorfisma, serta membahas fungsi koordinat dan diagram komutatif.</p>

  <details>
  <summary><h3>A. Pernyataan sifat universal produk untuk pemetaan masuk</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dan membuktikan bahwa fungsi \(f : Z \to \prod_\alpha X_\alpha\) kontinu tepat bila setiap komponen \(\pi_\alpha \circ f\) kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memakai sifat universal untuk membuktikan kontinuitas kurva, permukaan berparameter, dan peta antar-produk.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan dua arah (jika dan hanya jika) sifat universal produk</li><li>Pemakaian subbasis proyeksi agar bukti berlaku seragam untuk indeks berhingga maupun tak berhingga</li><li>Kegagalan sifat universal pada topologi kotak</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta koordinat \(f_\alpha = \pi_\alpha \circ f : Z \to X_\alpha\); diagram komutatif \(Z \to \prod X_\alpha \to X_\alpha\) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Arah maju: komposisi dua fungsi kontinu (\(f\) dan \(\pi_\alpha\)) tetap kontinu. (2) Arah balik: ambil elemen subbasis \(\pi_\alpha^{-1}(U_\alpha)\) dan hitung \(f^{-1}(\pi_\alpha^{-1}(U_\alpha)) = f_\alpha^{-1}(U_\alpha)\). (3) Karena semua \(f_\alpha\) kontinu, prapeta setiap subbasis terbuka sehingga \(f\) kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kurva heliks \(h(t) = (\cos t, \sin t, t)\) dari \(\mathbb{R}\) ke \(\mathbb{R}^3\) kontinu karena tiga fungsi komponennya \(\cos t, \sin t, t\) masing-masing kontinu. Latihan: gunakan sifat universal produk untuk membuktikan bahwa \(g(t) = (t, t^2, t^3, \dots)\) kontinu dari \(\mathbb{R}\) ke \(\mathbb{R}^\omega\) bertopologi produk.</p>
  <h4>Batas Cakupan</h4><p>Kriteria kontinuitas umum antar-ruang topologi menjadi fokus Buku 09 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Berpijak pada 1.B, 4.B, dan 6.A. Menjadi padanan dual dari sifat universal kuotient di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji kontinuitas fungsi masuk ke produk dengan mengambil prapeta himpunan terbuka umum \(W\), bukan subbasis proyeksi.</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan ruang produk hingga homeomorfisma</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika ruang \(P\) beserta peta \(p_\alpha : P \to X_\alpha\) memenuhi sifat universal produk, maka \(P\) unik hingga homeomorfisma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dua peta saling invers \(\Phi : P \to \prod X_\alpha\) dan \(\Psi : \prod X_\alpha \to P\) lewat sifat universal.</p>
  <h4>Poin bahasan</h4><ul><li>Konstruksi peta pembanding \(\Phi\) dari sifat universal \(\prod X_\alpha\)</li><li>Konstruksi peta balik \(\Psi\) dari sifat universal \(P\)</li><li>Pembuktian \(\Psi \circ \Phi = \mathrm{id}_P\) dan \(\Phi \circ \Psi = \mathrm{id}\) memakai ketunggalan faktorisasi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta kanonik tunggal \(\Phi : P \to \prod_\alpha X_\alpha\) dengan \(\pi_\alpha \circ \Phi = p_\alpha\) (Lee, 2011; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Terapkan sifat universal produk pada keluarga \(\{p_\alpha\}\) untuk memperoleh \(\Phi\). (2) Terapkan sifat universal \(P\) pada keluarga \(\{\pi_\alpha\}\) untuk memperoleh \(\Psi\). (3) Tunjukkan \(\pi_\alpha \circ (\Phi \circ \Psi) = \pi_\alpha = \pi_\alpha \circ \mathrm{id}\) sehingga \(\Phi \circ \Psi = \mathrm{id}\), dan simetris untuk \(\Psi \circ \Phi\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan \((\mathbb{C}, (\mathrm{Re}, \mathrm{Im}))\) memenuhi sifat universal produk bagi \(\mathbb{R} \times \mathbb{R}\), sehingga \(\mathbb{C} \cong \mathbb{R}^2\) secara alami. Latihan: gunakan ketunggalan sifat universal untuk membuktikan bahwa \(X \times Y \cong Y \times X\) tanpa memeriksa elemen basis.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh tentang definisi formal homeomorfisma dibahas lebih lanjut di Buku 10 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Lanjutan 7.A dan menjadi model bagi bukti ketunggalan ruang kuotient di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat ketunggalan peta faktorisasi saat membuktikan \(\Psi \circ \Phi = \mathrm{id}\).</p>
  </details>

  <details>
  <summary><h3>C. Peta produk f × g dan peta diagonal Δ</h3></summary>
  <p><strong>Catatan:</strong> Membangun dua peta kanonik penting: peta produk \((f \times g)(x,y) = (f(x), g(y))\) dan peta diagonal \(\Delta(x) = (x,x)\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan kontinuitas \(f \times g\) dan \(\Delta\) serta mengaitkan ketertutupan \(\Delta(X)\) dengan sifat Hausdorff.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi dan kontinuitas \(f \times g = (f \circ \pi_1, g \circ \pi_2)\)</li><li>Karakterisasi terkenal: \(X\) Hausdorff tepat bila diagonal \(\Delta(X)\) tertutup di \(X \times X\)</li><li>Keterkaitan grafik fungsi \(G_f = \{(x, f(x))\}\) dengan ruang Hausdorff</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diagonal \(\Delta_X = \{(x,x) \mid x \in X\} \subseteq X \times X\); grafik \(G_f \subseteq X \times Y\) (Willard, 2004; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk kontinuitas \(\Delta\), cek \(\pi_1 \circ \Delta = \mathrm{id}_X\) dan \(\pi_2 \circ \Delta = \mathrm{id}_X\). (2) Untuk karakterisasi Hausdorff, tunjukkan \((x,y) \in (X \times X) \setminus \Delta_X\) punya persegi \(U \times V\) saling lepas dari \(\Delta_X\) tepat bila \(U \cap V = \emptyset\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(f : \mathbb{R} \to \mathbb{R}\) kontinu, grafiknya \(G_f\) tertutup di \(\mathbb{R}^2\) karena merupakan prapeta dari \(\Delta_{\mathbb{R}}\) oleh peta kontinu \((x,y) \mapsto (f(x), y)\). Latihan: buktikan bahwa jika \(f, g : Z \to X\) kontinu dan \(X\) Hausdorff, maka himpunan \(\{z \in Z : f(z) = g(z)\}\) tertutup di \(Z\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema grafik tertutup pada ruang Banach di Analisis Fungsional (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung 7.A; sangat berguna saat menganalisis pemisahan pada Bab 11 dan 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap grafik fungsi kontinu selalu tertutup sekalipun kodomainnya bukan ruang Hausdorff (misal ruang Sierpiński).</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan topologi produk versus topologi kotak pada uji sifat universal</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan melalui peta konkret bagaimana topologi kotak gagal memenuhi sifat universal produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memberikan contoh peta \(f : Z \to \prod X_\alpha\) yang semua komponennya kontinu tetapi gagal kontinu pada topologi kotak.</p>
  <h4>Poin bahasan</h4><ul><li>Analisis diagonal \(d : \mathbb{R} \to \mathbb{R}^\omega\) dengan \(d(t) = (t,t,t,\dots)\)</li><li>Identifikasi topologi paling kasar yang memenuhi sifat universal</li><li>Uji peta \(f(t) = (t, t^2, t^3, \dots)\) pada selang \([0,1]\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta diagonal \(d(t) = (t, t, \dots)\); kotak terbuka \(W = \prod_{n=1}^\infty (-1/n, 1/n)\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa bahwa tiap komponen \(f_n(t) = t\) kontinu di \(\mathbb{R}\). (2) Tentukan kotak terbuka \(W\) di sekitar \(f(0)\) yang jari-jarinya menuju 0. (3) Hitung \(f^{-1}(W)\) dan buktikan bukan lingkungan terbuka dari 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(f(t) = (t, t/2, t/3, \dots)\) ke \(\mathbb{R}^\omega\) bertopologi kotak, pilih \(W = \prod_{n=1}^\infty (-1/n^2, 1/n^2)\). Maka \(|t|/n &lt; 1/n^2 \iff |t| &lt; 1/n\) untuk semua \(n\), sehingga \(f^{-1}(W) = \{0\}\) tidak terbuka. Latihan: cari kotak \(W\) untuk membuktikan bahwa \(h(t) = (t, t^2, t^3, \dots)\) juga tidak kontinu di \(t = 1\) menuju \(\mathbb{R}^\omega_{\mathrm{box}}\).</p>
  <h4>Batas Cakupan</h4><p>Kajian mendalam topologi kotak sebagai ruang vektor topologis berada di luar cakupan (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Memperkuat kontras di 6.B dan menutup celah kesalahan umum di 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menguji \(f^{-1}(W)\) hanya untuk kotak seragam \(\prod (-1,1)\), padahal kegagalan muncul pada kotak yang menyusut ke 0.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorisasi pemetaan masuk ke ruang produk majemuk</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan sifat universal pada komposisi bertingkat seperti \((X \times Y) \times Z\) dan \(X^A \times X^B\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kontinuitas peta eksponensial dan identifikasi \(X^{A \sqcup B} \cong X^A \times X^B\).</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi fungsi pada gabungan disjoin \(A \sqcup B\) dengan pasangan fungsi</li><li>Pemakaian berulang sifat universal pada kedua arah</li><li>Penerapan pada kurva berparameter ke silinder \(S^1 \times \mathbb{R}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Isomorfisma alami \(X^{A \sqcup B} \cong X^A \times X^B\) dan \((X \times Y)^Z \cong X^Z \times Y^Z\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan \(\Theta(f) = (f|_A, f|_B)\) dari \(X^{A \sqcup B}\) ke \(X^A \times X^B\). (2) Periksa tiap komponen evaluasi \(\mathrm{ev}_a \circ \pi_1 \circ \Theta = \mathrm{ev}_a\) kontinu. (3) Definisikan invers \(\Theta^{-1}(g,h)\) dan uji kontinuitasnya lewat evaluasi tiap titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang semua barisan bilangan real \(\mathbb{R}^{\mathbb{N}}\) berhomeomorfisma dengan \(\mathbb{R}^{\mathbb{N}_{\mathrm{genap}}} \times \mathbb{R}^{\mathbb{N}_{\mathrm{ganjil}}}\) lewat pemecahan indeks genap dan ganjil. Latihan: buktikan bahwa \((X \times Y)^Z \cong X^Z \times Y^Z\) memakai sifat universal produk.</p>
  <h4>Batas Cakupan</h4><p>Hukum eksponensial penuh \((X^Y)^Z \cong X^{Y \times Z}\) membutuhkan syarat kompak lokal (topologi kompak-terbuka) di luar cakupan (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 1.C (gabungan disjoin) dengan 7.A–7.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memeriksa kontinuitas \(\Theta\) secara manual lewat irisan basis tanpa memakai proyeksi evaluasi.</p>
  </details>

  <details>
  <summary><h3>F. Menguji apakah sifat ruang ikut terbawa pada peta universal</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji bagaimana pemetaan proyeksi dan inklusi irisan mengawetkan sifat seperti keterpisahan dan ketertutupan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memanfaatkan sifat universal untuk membuktikan bahwa retrak ruang Hausdorff selalu tertutup.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi irisan (section) \(s : X \to X \times Y\), \(s(x) = (x, y_0)\)</li><li>Pembuktian bahwa setiap \(X \times \{y_0\}\) salinan homeomorfik dari \(X\)</li><li>Implikasi: jika \(X \times Y\) Hausdorff, maka \(X\) dan \(Y\) wajib Hausdorff</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta irisan (slice embedding) \(i_{y_0}(x) = (x, y_0)\) dengan \(\pi_1 \circ i_{y_0} = \mathrm{id}_X\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan \(i_{y_0}(x) = (x, y_0)\). (2) Gunakan sifat universal untuk memastikan \(i_{y_0}\) kontinu (komponennya \(\mathrm{id}_X\) dan fungsi konstan). (3) Karena \(\pi_1\) kontinu dan menjadi invers kiri, \(X\) tersemat sebagai subruang \(X \times \{y_0\}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila \(X \times Y\) kompak (dengan \(Y \neq \emptyset\)), maka \(X = \pi_1(X \times Y)\) kompak karena citra kontinu ruang kompak. Latihan: buktikan kebalikan parsial bahwa jika \(X \times Y\) terhubung dan tak kosong, maka \(X\) dan \(Y\) keduanya terhubung.</p>
  <h4>Batas Cakupan</h4><p>Ulasan penuh sifat retraksi dan homotopi berada di cabang Topologi Aljabar (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 ke rangkuman dua-arah pada tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil negatif seperti \(X \times Y\) kosong tetap mengharuskan kedua faktornya kosong secara terpisah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Topologi kuotient</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan perekatan titik melalui relasi ekuivalensi, mendefinisikan topologi kuotient sebagai topologi akhir proyeksi kanonik, serta membedakannya dari pemetaan terbuka dan tertutup.</p>

  <details>
  <summary><h3>A. Relasi ekuivalensi, kelas, dan definisi topologi kuotient</h3></summary>
  <p><strong>Catatan:</strong> Membangun topologi pada himpunan hasil bagi \(X/{\sim}\) dari proyeksi kanonik \(q : X \to X/{\sim}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa koleksi \(\mathcal{T}_q = \{V \subseteq X/{\sim} : q^{-1}(V) \in \mathcal{T}_X\}\) adalah topologi terhalus yang membuat \(q\) kontinu.</p>
  <h4>Poin bahasan</h4><ul><li>Sifat prapeta terhadap gabungan sebarang dan irisan berhingga</li><li>Himpunan jenuh (saturated set): \(U = q^{-1}(q(U))\)</li><li>Karakterisasi dual lewat himpunan tertutup: \(F\) tertutup di \(X/{\sim} \iff q^{-1}(F)\) tertutup di \(X\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi ekuivalensi \(\sim\); kelas \([x]\); proyeksi kanonik \(q(x) = [x]\); himpunan jenuh (saturated) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek \(q^{-1}(\emptyset) = \emptyset\) dan \(q^{-1}(X/{\sim}) = X\). (2) Gunakan \(q^{-1}(\bigcup V_\alpha) = \bigcup q^{-1}(V_\alpha)\) dan \(q^{-1}(\bigcap V_k) = \bigcap q^{-1}(V_k)\). (3) Buktikan bahwa jika \(\mathcal{T}'\) membuat \(q\) kontinu, maka \(\mathcal{T}' \subseteq \mathcal{T}_q\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(X = \mathbb{R}\) dengan relasi \(x \sim y \iff x - y \in \mathbb{Z}\), himpunan \(U = (0, 1/4)\) tidak jenuh karena \(q^{-1}(q(U)) = \bigcup_{n \in \mathbb{Z}} (n, n + 1/4)\), yang tetap terbuka sehingga \(q(U)\) terbuka. Latihan: periksa apakah \(q([0, 1/2))\) terbuka di \(\mathbb{R}/\mathbb{Z}\).</p>
  <h4>Batas Cakupan</h4><p>Kajian teori himpunan murni mengenai partisi dan kelas ekuivalensi mengacu pada cabang Logika Matematika (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung topologi akhir (1.C). Menjadi fondasi bagi Bab 9, 10, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa keterbukaan \(V\) dengan melihat apakah \(q(U)\) tampak terbuka secara visual tanpa menghitung prapeta jenuh \(q^{-1}(V)\).</p>
  </details>

  <details>
  <summary><h3>B. Pemetaan kuotient (quotient map) yang surjektif dan kuat</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan pemetaan kuotient \(p : X \to Y\) untuk ruang sasaran \(Y\) sebarang, bukan hanya \(X/{\sim}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pemetaan surjektif kontinu biasa dari pemetaan kuotient lewat uji himpunan terbuka jenuh.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat lengkap: \(p\) surjektif dan \(V \in \mathcal{T}_Y \iff p^{-1}(V) \in \mathcal{T}_X\)</li><li>Ciri pembeda: setiap pemetaan kontinu, surjektif, terbuka (atau tertutup) adalah pemetaan kuotient</li><li>Contoh tandingan peta kontinu surjektif yang bukan pemetaan kuotient</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan kuotient (identification/quotient map) \(p : X \twoheadrightarrow Y\) (Munkres, 2000; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah \(p\) surjektif dan kontinu. (2) Uji arah balik: bila \(p^{-1}(V)\) terbuka di \(X\), periksa apakah \(V\) wajib terbuka di \(Y\). (3) Atau cek syarat cukup apakah \(p\) terbuka atau tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta \(p : [0, 2\pi) \to S^1\), \(p(t) = (\cos t, \sin t)\), kontinu dan bijektif (jadi surjektif), tetapi bukan pemetaan kuotient karena \(V = p([0, \pi/2))\) punya \(p^{-1}(V) = [0, \pi/2)\) yang terbuka di \([0,2\pi)\), sedangkan \(V\) tidak terbuka di \(S^1\). Latihan: buktikan bahwa proyeksi \(q : [0, 2\pi] \to S^1\) merupakan pemetaan kuotient.</p>
  <h4>Batas Cakupan</h4><p>Teorema karakterisasi pemetaan bikuotient dan hereditarily quotient di luar cakupan (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Lanjutan 8.A dan jembatan menuju sifat universal kuotient di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap fungsi bijektif kontinu otomatis menjadi pemetaan kuotient (padahal bisa gagal jika tidak homeomorfisma).</p>
  </details>

  <details>
  <summary><h3>C. Pemetaan tertutup dan terbuka sebagai syarat cukup kuotient</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kriteria praktis bahwa surjektif kontinu + (terbuka atau tertutup) selalu menghasilkan pemetaan kuotient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan dengan cepat bahwa \(p : X \to Y\) dari ruang kompak ke ruang Hausdorff adalah pemetaan kuotient.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti peta terbuka surjektif kontinu adalah kuotient memakai \(p(p^{-1}(V)) = V\)</li><li>Bukti peta tertutup surjektif kontinu memakai komplemen \(Y \setminus V\)</li><li>Korolari utama: surjektif kontinu dari ruang kompak ke ruang Hausdorff pasti tertutup dan kuotient</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta tertutup (closed map) dan Closed Map Lemma untuk \(X\) kompak, \(Y\) Hausdorff (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Asumsikan \(p\) surjektif kontinu. (2) Ambil \(V \subseteq Y\) dengan \(p^{-1}(V) \in \mathcal{T}_X\). (3) Jika \(p\) terbuka, gunakan \(V = p(p^{-1}(V)) \in \mathcal{T}_Y\). Jika \(p\) tertutup, terapkan pada \(X \setminus p^{-1}(V) = p^{-1}(Y \setminus V)\).</p>
  <h4>Contoh &amp; latihan</h4><p>Peta \(p : [0,1] \to S^1\), \(p(t) = (\cos 2\pi t, \sin 2\pi t)\), kontinu dan surjektif dari ruang kompak \([0,1]\) ke ruang Hausdorff \(S^1\); menurut Closed Map Lemma, \(p\) tertutup dan langsung merupakan pemetaan kuotient. Latihan: tunjukkan bahwa proyeksi \(\pi_1 : \mathbb{R}^2 \to \mathbb{R}\) adalah pemetaan kuotient meski bukan pemetaan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Kajian lebih luas tentang pemetaan sejati (proper map) berada di buku topologi manifold (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 4.B (proyeksi terbuka) dengan 8.B dan dipakai terus di Bab 10, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua pemetaan kuotient harus merupakan pemetaan terbuka atau tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Ruang dekomposisi dan topologi dari menciutkan subhimpunan X/A</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstruksi khusus menciutkan satu subruang \(A \subseteq X\) menjadi satu titik tunggal, ditulis \(X/A\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan relasi ekuivalensi untuk \(X/A\) dan menguji keterbukaan titik hasil penciutan \([A]\).</p>
  <h4>Poin bahasan</h4><ul><li>Relasi ekuivalensi: \(x \sim y \iff x = y\) atau \(x, y \in A\)</li><li>Syarat ketertutupan titik \([A]\) di \(X/A\) tepat bila \(A\) tertutup di \(X\)</li><li>Contoh geometris: \([0,1]/\{0,1\} \cong S^1\) dan \(D^n / S^{n-1} \cong S^n\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ruang hasil bagi subruang \(X/A\) (collapse/quotient by a subspace); partisi (dekomposisi) \(\mathcal{D}\) (Willard, 2004; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan partisi \(\mathcal{D} = \{A\} \cup \{\{x\} : x \notin A\}\). (2) Periksa \(q^{-1}(U)\) terbuka tepat bila \(U\) terbuka di \(X\) yang memuat seluruh \(A\) atau lepas dari \(A\). (3) Uji apakah \(A\) tertutup untuk memastikan singleton \(\{[A]\}\) tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kita menciutkan \(A = (0,1)\) pada \(\mathbb{R}\), titik tunggal \(p = [A]\) memiliki prapeta \(q^{-1}(\{p\}) = (0,1)\) yang terbuka (bukan tertutup!) sehingga \(\mathbb{R}/(0,1)\) bahkan bukan ruang \(T_1\). Latihan: gambarkan dan periksa sifat \(T_1\) pada ruang penciutan \(\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}\) (menciutkan seluruh \(\mathbb{Z}\) menjadi satu titik \([\mathbb{Z}]\), dibedakan dari kuotient periodik \(\mathbb{R}/\mathbb{Z} \cong S^1\)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi CW-kompleks atau attachment cell umum (dibahas di Topologi Aljabar) (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8.A. Dipakai langsung pada Bab 10 (lingkaran/bola) dan 15 (penciutan tepi).</p>
  <h4>Kesalahan umum</h4><p>Menulis notasi \(X/A\) sebagai selisih himpunan \(X \setminus A\), padahal maknanya adalah menciutkan \(A\) menjadi satu titik.</p>
  </details>

  <details>
  <summary><h3>E. Pewarisan sifat pada kuotient: apa yang bertahan dan apa yang rusak</h3></summary>
  <p><strong>Catatan:</strong> Memetakan sifat topologis yang dipertahankan oleh pemetaan kuotient (kompak, terhubung, terhubung lintasan) dibanding yang rusak (Hausdorff, \(C_1, C_2\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kekompakan dan keterhubungan bertahan pada kuotient, serta mengenal kegagalan \(C_1\) pada penciutan \(\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}\).</p>
  <h4>Poin bahasan</h4><ul><li>Bukti kompak dan terhubung bertahan lewat citra kontinu surjektif</li><li>Kegagalan \(T_1\) saat kelas ekuivalensi tidak tertutup</li><li>Kegagalan \(T_2\) dan \(C_1\) (misal penciutan \(\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}\) tidak first-countable di titik \([\mathbb{Z}]\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sifat yang diinvarian oleh citra kontinu surjektif versus kegagalan pemisahan (Steen &amp; Seebach, 1995; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk sifat berbasis citra kontinu (kompak, terhubung, separabel), langsung pakai kontinuitas dan surjektivitas \(q\). (2) Untuk \(T_1\): cek apakah setiap kelas \([x]\) tertutup di \(X\). (3) Untuk \(T_2\) dan \(C_1\): uji memakai diagonalisasi barisan atau contoh tandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang penciutan \(\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}\) (bukan grup kuotient periodik \(\mathbb{R}/\mathbb{Z} \cong S^1\); melainkan buket terbilang banyak lingkaran yang tidak metrik di titik pusatnya) tidak memiliki basis lingkungan terbilang di titik \([\mathbb{Z}]\) (dibuktikan lewat argumen diagonal: pilih \(1/n\) lebih dekat ke \(n\) daripada lingkungan ke-\(n\)). Latihan: buktikan bahwa jika \(X\) separabel dan \(q : X \to Y\) kuotient, maka \(Y\) juga separabel.</p>
  <h4>Batas Cakupan</h4><p>Syarat penuh kapan kuotient tetap Hausdorff (dekomposisi upper semicontinuous) hanya disinggung sebagai bacaan lanjutan (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 8.D dengan peringatan di Bab 12.B dan tabel ringkasan di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kuotient dari ruang metrik bagus seperti \(\mathbb{R}\) pasti tetap metrizable atau Hausdorff.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Sifat universal kuotient</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kriteria tunggal kontinuitas fungsi keluar dari ruang kuotient, membuktikan ketunggalan hingga homeomorfisma, dan mengkaji interaksi kuotient dengan subruang serta produk.</p>

  <details>
  <summary><h3>A. Pernyataan sifat universal kuotient (Pass-to-the-Quotient)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika \(p : X \to Y\) pemetaan kuotient, fungsi \(g : Y \to Z\) kontinu tepat bila \(g \circ p : X \to Z\) kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan peta kontinu dari \(X/{\sim}\) ke ruang target \(Z\) hanya dengan memeriksa invarian terhadap relasi \(\sim\).</p>
  <h4>Poin bahasan</h4><ul><li>Syarat kompatibilitas (well-defined): \(x_1 \sim x_2 \implies f(x_1) = f(x_2)\)</li><li>Faktorisasi tunggal \(f = \tilde{f} \circ q\)</li><li>Bukti kontinuitas \(\tilde{f}\) langsung dari definisi prapeta jenuh</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta turun (induced map) \(\tilde{f} : X/{\sim} \to Z\) dengan \(\tilde{f} \circ q = f\) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan \(f : X \to Z\) kontinu. (2) Buktikan bahwa \(x_1 \sim x_2 \implies f(x_1) = f(x_2)\) agar \(\tilde{f}([x]) = f(x)\) terdefinisi baik. (3) Untuk sebarang \(W \in \mathcal{T}_Z\), tulis \(q^{-1}(\tilde{f}^{-1}(W)) = f^{-1}(W) \in \mathcal{T}_X\), sehingga \(\tilde{f}^{-1}(W) \in \mathcal{T}_q\).</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi \(f : [0,1] \to \mathbb{R}^2\), \(f(t) = (\cos 2\pi t, \sin 2\pi t)\), kontinu dan memenuhi \(f(0) = f(1) = (1,0)\). Maka ia turun menjadi peta kontinu injektif \(\tilde{f} : [0,1]/(0 \sim 1) \to S^1\). Latihan: buktikan bahwa fungsi \(h : \mathbb{R} \to \mathbb{C}\), \(h(t) = e^{2\pi i t}\), turun menjadi peta kontinu dari \(\mathbb{R}/\mathbb{Z}\) ke \(S^1\).</p>
  <h4>Batas Cakupan</h4><p>Detail bahwa \(\tilde{f}\) bijektif kontinu dari kompak ke Hausdorff menjadi homeomorfisma dituntaskan secara formal di Buku 10 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Dual langsung dari Bab 7.A; digunakan untuk seluruh konstruksi kuotient di Bab 10, 15, dan 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa membuktikan \(f\) konstan pada tiap kelas ekuivalensi sebelum mengklaim adanya peta turun \(\tilde{f}\).</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan ruang kuotient dan sifat dua-arah pemetaan kuotient</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa ruang kuotient dari suatu relasi ekuivalensi tunggal hingga homeomorfisma dan menguji aturan komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa komposisi dua pemetaan kuotient adalah pemetaan kuotient dan menerapkan prinsip ketunggalan.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti komposisi \(q_2 \circ q_1\) tetap merupakan pemetaan kuotient</li><li>Konsekuensi: jika \(p : X \to Y\) kuotient dengan serat kelas \(\sim\), maka \(X/{\sim} \cong Y\)</li><li>Pembuktian invers \(\tilde{p}^{-1}\) kontinu lewat sifat universal \(p\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Teorema keunikan kuotient (Characteristic Property of Quotient Spaces) (Lee, 2011; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil dua pemetaan kuotient \(q : X \to X/{\sim}\) dan \(p : X \to Y\) dengan relasi serat identik. (2) Turunkan \(\tilde{p} : X/{\sim} \to Y\) dari sifat universal \(q\). (3) Turunkan \(\tilde{q} : Y \to X/{\sim}\) dari sifat universal \(p\), lalu tunjukkan keduanya saling invers.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta \(p(t) = (\cos 2\pi t, \sin 2\pi t)\) dari \([0,1]\) ke \(S^1\) adalah pemetaan kuotient (8.C) yang hanya menyatukan \(0\) dan \(1\); oleh sebab itu \([0,1]/(0 \sim 1) \cong S^1\). Latihan: buktikan bahwa jika \(g \circ f\) adalah pemetaan kuotient dan \(f\) kontinu, maka \(g\) adalah pemetaan kuotient.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi umum jenis-jenis ekuivalensi topologis berada di Buku 10 (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan 7.B dan menjadi pembuktian kunci pada Bab 18 (lingkaran).</p>
  <h4>Kesalahan umum</h4><p>Menganggap jika \(g \circ f\) kuotient maka \(f\) juga pasti pemetaan kuotient.</p>
  </details>

  <details>
  <summary><h3>C. Kegagalan pembatasan pemetaan kuotient pada subruang sebarang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa pembatasan \(q|_A : A \to q(A)\) dari pemetaan kuotient tidak selalu tetap berupa pemetaan kuotient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan syarat cukup (jenuh terbuka atau jenuh tertutup) agar \(q|_A\) tetap pemetaan kuotient.</p>
  <h4>Poin bahasan</h4><ul><li>Bukti \(q|_A\) kuotient bila \(A\) himpunan jenuh yang terbuka (atau tertutup) di \(X\)</li><li>Contoh tandingan ketika \(A\) bukan jenuh atau tidak terbuka/tertutup</li><li>Peringatan umum tentang menggabung subruang dan kuotient</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pembatasan \(q|_A : A \to q(A)\) dengan topologi subruang pada \(A \subseteq X\) dan \(q(A) \subseteq Y\) (Munkres, 2000; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah \(A = q^{-1}(q(A))\) (jenuh). (2) Periksa apakah \(A\) terbuka atau tertutup di \(X\). (3) Jika ya, ambil \(V \subseteq q(A)\) dengan \(q|_A^{-1}(V) = q^{-1}(V)\) terbuka relatif di \(A\), lalu pakai transitivitas (2.D).</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil \(q : [0, 1] \to S^1\) dengan \(q(0)=q(1)\), dan pilih subruang \(A = [0, 1)\). Meski \(q|_A\) bijektif kontinu ke seluruh \(S^1\), \(q|_A\) bukan pemetaan kuotient karena \(A\) tidak jenuh (dan tidak tertutup). Latihan: berikan contoh subruang \(A\) yang jenuh pada \(\mathbb{R}\) dengan \(q : \mathbb{R} \to \mathbb{R}/\mathbb{Z}\) namun pembatasannya bukan pemetaan kuotient.</p>
  <h4>Batas Cakupan</h4><p>Teorema pembatasan lanjutan untuk ruang lokal kompak hanya dirujuk sekilas (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 (subruang) dengan Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan operasi mengambil subruang selalu komutatif dengan operasi kuotient.</p>
  </details>

  <details>
  <summary><h3>D. Interaksi pemetaan kuotient dengan perkalian ruang (produk)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fakta mengejutkan bahwa hasil kali dua pemetaan kuotient \(q_1 \times q_2\) belum tentu menjadi pemetaan kuotient.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan Teorema Whitehead (bila \(Z\) lokal kompak Hausdorff maka \(q \times \mathrm{id}_Z\) kuotient) dan mengenal batasnya.</p>
  <h4>Poin bahasan</h4><ul><li>Pernyataan Teorema Whitehead: \(q : X \to Y\) kuotient dan \(Z\) lokal kompak Hausdorff \(\implies q \times \mathrm{id}_Z\) kuotient</li><li>Aplikasi aman pada silinder/torus karena \([0,1]\) dan \(S^1\) kompak Hausdorff</li><li>Contoh tandingan klasik kegagalan \(q \times \mathrm{id}_{\mathbb{Q}}\) pada \((\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}_+}}) \times \mathbb{Q}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta produk \(q \times \mathrm{id}_Z : X \times Z \to Y \times Z\); ruang lokal kompak Hausdorff (LCH) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Sebelum menyatakan \((X/{\sim}) \times Z \cong (X \times Z)/({\sim} \times =)\), periksa apakah \(Z\) lokal kompak Hausdorff. (2) Jika ya, terapkan Teorema Whitehead. (3) Bila salah satu faktor kompak dan hasilnya Hausdorff, pakai Closed Map Lemma (8.C).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembentukan torus \(T^2 = S^1 \times S^1\) dari \([0,1] \times [0,1]\), karena \(q : [0,1] \to S^1\) kuotient dan \([0,1]\) maupun \(S^1\) kompak Hausdorff, maka \(q \times q\) pasti pemetaan kuotient! Sebaliknya, saat \(q : \mathbb{R} \to \mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}_+}}\) menciutkan subhimpunan tertutup \(\mathbb{Z}_+\) menjadi satu titik (bukan kuotient periodik \(\mathbb{R}/\mathbb{Z} \cong S^1\) yang pemetaannya terbuka), peta \(q \times \mathrm{id}_{\mathbb{Q}}\) gagal menjadi pemetaan kuotient (contoh terkenal dari Dowker/Munkres). Latihan: verifikasi mengapa \(q_1 \times q_2\) dari \(I \times I \to S^1 \times S^1\) dapat dibuktikan langsung dengan Closed Map Lemma tanpa Teorema Whitehead.</p>
  <h4>Batas Cakupan</h4><p>Bukti rinci Teorema Whitehead dan ruang kompakly generated (\(k\)-spaces) berada di luar cakupan (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 4, 8, dan menjadi fondasi pembuktian permukaan pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap produk dua pemetaan kuotient selalu otomatis menghasilkan pemetaan kuotient tanpa syarat lokal kompak atau kekompakan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji faktorisasi pemetaan keluar pada contoh non-trivial</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan sifat universal kuotient pada fungsi polinomial, fungsi periodik, dan proyeksi antipodal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi keterbukaan/kontinuitas peta turun dari \(S^n/\{x \sim -x\}\) ke ruang matriks atau \(\mathbb{R}^k\).</p>
  <h4>Poin bahasan</h4><ul><li>Pemetaan kuadrat \(\mathbb{R} \to \mathbb{R}_{\ge 0}\) sebagai kuotient oleh \(x \sim -x\)</li><li>Pemetaan genap \(S^2 \to \mathbb{R}^4\), \((x,y,z) \mapsto (x^2-y^2, xy, xz, yz)\)</li><li>Langkah sistematis verifikasi well-defined + kontinuitas + Closed Map Lemma</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi antipodal \(x \sim -x\) pada \(S^n\); ruang proyektif real \(\mathbb{R}P^n = S^n/{\sim}\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa bahwa peta \(f : S^n \to Z\) memenuhi \(f(-x) = f(x)\). (2) Verifikasi \(f\) kontinu lewat komponen polinomial. (3) Gunakan sifat universal untuk mendapat \(\tilde{f} : \mathbb{R}P^n \to Z\) yang kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta \(f : S^1 \to \mathbb{C}\) dengan \(f(z) = z^2\) memenuhi \(f(-z) = f(z)\), sehingga turun menjadi peta kontinu \(\tilde{f} : \mathbb{R}P^1 \to S^1\). Karena \(\tilde{f}\) bijektif dari ruang kompak \(\mathbb{R}P^1\) ke Hausdorff \(S^1\), diperoleh \(\mathbb{R}P^1 \cong S^1\). Latihan: tunjukkan \(g : \mathbb{R} \to \mathbb{R}\), \(g(x) = x^2\), menuruni \(\mathbb{R}/(x \sim -x) \cong [0,\infty)\).</p>
  <h4>Batas Cakupan</h4><p>Sifat diferensial dari \(\mathbb{R}P^n\) sebagai manifold mulus dibahas di luar cabang ini (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi studi kasus eksplisit Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengklaim peta turun \(\tilde{f}\) bersifat injektif tanpa memeriksa apakah \(f(x) = f(y)\) hanya terjadi saat \(x \sim y\).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Contoh kuotien sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah enam contoh kuotient klasik secara konkret—dari lingkaran, silinder, pita Möbius, torus, hingga garis berdua titik asal dan ruang kuotient tak-\(T_1\).</p>

  <details>
  <summary><h3>A. Lingkaran S1 dari selang tertutup [0,1]</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara mendalam pembentukan \(S^1\) dengan merekatkan ujung \(0\) dan \(1\) pada \([0,1]\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan basis lingkungan titik \([0]\) di \([0,1]/(0 \sim 1)\) sebagai gabungan dua setengah-selang.</p>
  <h4>Poin bahasan</h4><ul><li>Relasi ekuivalensi minimal pada \([0,1]\) yang hanya memuat \(\{0,1\}\)</li><li>Bentuk himpunan terbuka jenuh sekitar titik perekat \([0] = [1]\)</li><li>Perbandingan terhadap \(\mathbb{R}/\mathbb{Z}\) yang punya selimut tak berhingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi \(0 \sim 1\) pada \(I = [0,1]\); lingkungan \([0,\varepsilon) \cup (1-\varepsilon, 1]\) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan \(q : [0,1] \to I/{\sim}\). (2) Ambil titik \(x \in (0,1)\): prapeta lingkungan terbuka adalah selang \((x-\varepsilon, x+\varepsilon)\). (3) Ambil titik \([0]\): prapeta lingkungan terbuka harus memuat \([0,\varepsilon) \cup (1-\varepsilon, 1]\).</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan \(V = q([0, 0.1) \cup (0.9, 1])\) adalah lingkungan terbuka dari titik \([0]\) di \(I/{\sim}\), sedangkan \(q([0, 0.1))\) tidak terbuka karena prapetanya \([0, 0.1) \cup \{1\}\) gagal memuat selang di sekitar \(1\). Latihan: gambarkan prapeta di \([0,1]\) dari busur tertutup pada \(S^1\) yang memuat titik \((1,0)\).</p>
  <h4>Batas Cakupan</h4><p>Bukti homeomorfisma penuh lengkap dengan evaluasi metrik akan diulas menyeluruh sebagai kajian kasus di Bab 18 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 8.A, 9.A. Menjadi model utama bagi Bab 10.B–10.F dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggambarkan lingkungan titik perekat hanya berupa satu setengah-selang \([0,\varepsilon)\) tanpa pasangan di dekat \(1\).</p>
  </details>

  <details>
  <summary><h3>B. Silinder dan pita Möbius dari persegi [0,1] × [0,1]</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan perekatan searah (silinder) dan perekatan terbalik (pita Möbius) pada dua sisi tegak persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kedua relasi ekuivalensi secara tepat dan membedakan lingkungan titik di garis jahitan.</p>
  <h4>Poin bahasan</h4><ul><li>Relasi silinder: \((0,y) \sim (1,y)\)</li><li>Relasi pita Möbius: \((0,y) \sim (1, 1-y)\)</li><li>Perbandingan himpunan terbuka jenuh di garis jahitan dan batas tepi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persegi satuan \(I^2 = [0,1]^2\); silinder \(S^1 \times I\); pita Möbius \(M = I^2/{\sim_M}\) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan pasangan titik pada sisi \(x=0\) dan \(x=1\). (2) Pastikan relasi simetris dan transitif (tidak ada titik sudut yang bertemu tiga arah). (3) Periksa prapeta terbuka di sekitar titik \((0, y_0) \sim (1, 1-y_0)\) dengan dua persegi tepi yang saling terbalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk titik jahitan \((0, 0.2) \sim (1, 0.8)\) pada pita Möbius, lingkungan terbuka berasal dari gabungan \([0, \varepsilon) \times (0.2-\delta, 0.2+\delta)\) dan \((1-\varepsilon, 1] \times (0.8-\delta, 0.8+\delta)\). Latihan: tentukan pasangan titik di tepi \(y=0\) dan \(y=1\) pada pita Möbius dan periksa mengapa batasnya hanya membentuk satu lingkaran.</p>
  <h4>Batas Cakupan</h4><p>Orientabilitas manifold permukaan sebagai invarian homologi menjadi bahasan Buku 29 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke Bab 15 (soal cerita merekatkan tepi pita).</p>
  <h4>Kesalahan umum</h4><p>Mengira orientasi koordinat \(y\) pada sisi kanan tetap searah saat membuat pita Möbius.</p>
  </details>

  <details>
  <summary><h3>C. Torus T2 dan botol Klein dari identifikasi dua pasang sisi persegi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan perekatan serempak sisi tegak dan sisi mendatar pada \(I^2\) untuk membentuk torus dan botol Klein.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan kelas ekuivalensi sudut-sudut persegi dan memeriksa lingkungan titik sudut.</p>
  <h4>Poin bahasan</h4><ul><li>Relasi torus: \((0,y) \sim (1,y)\) dan \((x,0) \sim (x,1)\)</li><li>Relasi botol Klein: \((0,y) \sim (1, 1-y)\) dan \((x,0) \sim (x,1)\)</li><li>Struktur kelas sudut yang beranggotakan tepat 4 titik: \(\{(0,0),(1,0),(0,1),(1,1)\}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Torus \(T^2 = I^2/{\sim_T} \cong \mathbb{R}^2/\mathbb{Z}^2\); botol Klein \(K = I^2/{\sim_K}\) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasangkan sisi vertikal dan horizontal sesuai arah panah. (2) Telusuri rantai transitivitas pada titik sudut \((0,0)\). (3) Verifikasi lingkungan titik sudut berasal dari empat seperempat-cakram di keempat sudut persegi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus \(T^2\), himpunan jenuh terbuka terkecil di sekitar sudut \([(0,0)]\) tersusun dari empat bujur sangkar kecil di \([0,\varepsilon) \times [0,\varepsilon)\), \((1-\varepsilon,1] \times [0,\varepsilon)\), \([0,\varepsilon) \times (1-\varepsilon,1]\), dan \((1-\varepsilon,1] \times (1-\varepsilon,1]\). Latihan: tuliskan empat komponen lingkungan sudut pada botol Klein dan buktikan bahwa batas panah cocok saat disambung.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi umum permukaan tertutup kompak berada di Buku 29 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Memperluas 10.B dan menyandingkan dua representasi torus (\(S^1 \times S^1\) versus kuotient \(I^2\)).</p>
  <h4>Kesalahan umum</h4><p>Lupa menerapkan transitivitas di sudut sehingga memisahkan \((0,0)\) dan \((1,1)\) menjadi kelas berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Ruang kuotient kerucut dan suspensi dari produk dengan I</h3></summary>
  <p><strong>Catatan:</strong> Membangun kerucut \(CX\) dan suspensi \(\Sigma X\) dari hasil kali \(X \times [0,1]\) lewat penciutan ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis relasi ekuivalensi \(CX\) dan \(\Sigma X\) serta melihat kasus \(C(S^{n-1}) \cong D^n\) dan \(\Sigma(S^{n-1}) \cong S^n\).</p>
  <h4>Poin bahasan</h4><ul><li>Kerucut \(CX = (X \times I) / (X \times \{1\})\)</li><li>Suspensi \(\Sigma X\) dengan menciutkan \(X \times \{0\}\) dan \(X \times \{1\}\) ke dua kutub berbeda</li><li>Himpunan terbuka di titik puncak berupa pita atas \(X \times (1-\varepsilon, 1]\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kerucut (cone) \(CX\) dan suspensi (suspension) \(\Sigma X\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalikan ruang \(X\) dengan \(I = [0,1]\). (2) Ciutkan lapisan atas \(X \times \{1\}\) menjadi satu titik (kerucut). (3) Untuk suspensi, ciutkan juga lapisan bawah \(X \times \{0\}\) menjadi titik kedua yang terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Suspensi dari lingkaran \(S^1\) membentuk bola-2 \(S^2\), di mana \(S^1 \times \{1\}\) menjadi kutub utara dan \(S^1 \times \{0\}\) menjadi kutub selatan. Latihan: periksa mengapa lingkungan puncak kerucut \(C\mathbb{R}\) tidak memiliki basis lingkungan yang kecil terhadap metrik standar di \(\mathbb{R} \times [0,1]\) (tidak first-countable bila \(X\) tidak kompak).</p>
  <h4>Batas Cakupan</h4><p>Topologi aljabar mengenai kontraksibilitas kerucut dibahas di cabang terkait (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 4 (produk) dan Bab 8.D (penciutan subhimpunan).</p>
  <h4>Kesalahan umum</h4><p>Menyatukan \(X \times \{0\}\) dan \(X \times \{1\}\) menjadi satu titik saat mendefinisikan suspensi (itu menghasilkan baji/torus terjepit).</p>
  </details>

  <details>
  <summary><h3>E. Garis dengan dua titik asal sebagai contoh kuotient tak-Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Membentuk garis dengan dua titik asal dari dua salinan \(\mathbb{R}\) dan membuktikan kegagalan aksioma Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan bahwa garis dengan dua titik asal bersifat lokal Euklides dan \(T_1\), tetapi gagal \(T_2\).</p>
  <h4>Poin bahasan</h4><ul><li>Ruang awal \(X = \mathbb{R} \times \{0,1\}\) (dua garis sejajar lepas)</li><li>Relasi \((x,0) \sim (x,1)\) untuk semua \(x \neq 0\)</li><li>Bukti tidak adanya dua lingkungan terbuka saling lepas untuk \(0_a = [(0,0)]\) dan \(0_b = [(0,1)]\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Garis berdua titik asal \(L = (\mathbb{R} \times \{0,1\})/{\sim}\); aksioma lokal Euklides (Steen &amp; Seebach, 1995; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Definisikan lingkungan terbuka \(U\) dari \(0_a\) dan \(V\) dari \(0_b\). (2) Ambil prapeta \(q^{-1}(U)\) yang memuat \((-\varepsilon_1, \varepsilon_1) \times \{0\}\) dan \(q^{-1}(V)\) yang memuat \((-\varepsilon_2, \varepsilon_2) \times \{1\}\). (3) Ambil \(\delta = \min(\varepsilon_1, \varepsilon_2)/2 &gt; 0\) dan tunjukkan \([(\delta, 0)] = [(\delta, 1)] \in U \cap V\).</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap titik \(0_a\) memiliki lingkungan terbuka \(q((-1,1) \times \{0\})\) yang homeomorfik dengan \((-1,1)\), tetapi \(0_a\) dan \(0_b\) tak dapat dipisahkan di \(L\). Contoh ini krusial dalam definisi manifold topologis untuk menjelaskan mengapa aksioma Hausdorff wajib dimasukkan secara terpisah. Latihan: buktikan bahwa setiap titik tunggal di \(L\) tertutup (jadi \(L\) adalah ruang \(T_1\)).</p>
  <h4>Batas Cakupan</h4><p>Diskusi definisi manifold umum berada di luar cakupan (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti nyata dari peringatan di 8.E dan 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang yang lokal Euklides di setiap titik otomatis bersifat Hausdorff.</p>
  </details>

  <details>
  <summary><h3>F. Kuotient tak-T1 dari perekatan himpunan padat R/Q</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan degenerasi ekstrem ketika setiap kelas ekuivalensi padat di ruang asal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa \(\mathbb{R}/\mathbb{Q}\) memiliki topologi indiskrit (trivial).</p>
  <h4>Poin bahasan</h4><ul><li>Relasi \(x \sim y \iff x - y \in \mathbb{Q}\)</li><li>Bukti setiap himpunan terbuka tak kosong jenuh harus sama dengan seluruh \(\mathbb{R}\)</li><li>Perbandingan terhadap \(\mathbb{R}/\mathbb{Z}\) yang tetap Hausdorff</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Topologi trivial/indiskrit \(\{\emptyset, Y\}\); sifat rapat \(\mathbb{Q} \subset \mathbb{R}\) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Misal \(V \subseteq \mathbb{R}/\mathbb{Q}\) terbuka tak kosong, maka \(U = q^{-1}(V)\) terbuka tak kosong di \(\mathbb{R}\). (2) Ambil \(x_0 \in U\) dan \((x_0 - \varepsilon, x_0 + \varepsilon) \subseteq U\). (3) Untuk sebarang \(y \in \mathbb{R}\), pilih \(r \in \mathbb{Q}\) sehingga \(|y - r - x_0| &lt; \varepsilon\), maka \(y - r \in U\) sehingga \(y \in U\) karena \(U\) jenuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R}/\mathbb{Q}\), satu-satunya himpunan terbuka adalah \(\emptyset\) dan \(\mathbb{R}/\mathbb{Q}\) sendiri, meskipun himpunan dasarnya memiliki kardinalitas kontinum! Latihan: periksa apakah \(\mathbb{R}/\mathbb{Q}\) kompak dan terhubung (jawab: ya, secara trivial), lalu buktikan ruang ini bahkan gagal \(T_0\).</p>
  <h4>Batas Cakupan</h4><p>Aspek aljabar koset grup \(\mathbb{R}/\mathbb{Q}\) tidak dibahas di luar struktur topologisnya (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Melengkapi spektrum contoh kuotient di Bab 10 sebelum tabel komparasi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan tak terbilang dengan banyak kelas ekuivalensi otomatis memperoleh topologi yang memisahkan titik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel konstruksi dan sifatnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengompilasi matriks lengkap pemetaan, definisi, sifat universal, dan pewarisan sifat topologis lintas subruang, produk berhingga, produk tak berhingga, dan kuotient.</p>

  <details>
  <summary><h3>A. Kolom definisi, pemetaan alami, dan kriteria terbuka-tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur baris-kolom matriks perbandingan untuk aspek struktural ketiga konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengisi secara akurat kolom pemetaan alami, basis, himpunan terbuka, dan himpunan tertutup untuk keempat konstruksi.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan 4 kolom: Subruang, Produk Berhingga, Produk Tak Berhingga, dan Kuotient</li><li>Pola simetri antara prapeta subbasis (awal) versus prapeta penuh (akhir)</li><li>Ringkasan syarat proyeksi/inklusi menjadi terbuka atau tertutup</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks perbandingan struktural \(\{ \mathcal{T}_A, \mathcal{T}_{\prod_{i=1}^n}, \mathcal{T}_{\prod_\alpha}, \mathcal{T}_q \}\) (Munkres, 2000; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan empat kolom konstruksi dan empat baris atribut struktural. (2) Tuliskan rumus eksak himpunan terbuka untuk tiap kolom. (3) Tandai kasus khusus (misal subruang terbuka/tertutup, produk kotak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kolom Produk Tak Berhingga, basis membatasi berhingga koordinat; sedangkan pada kolom Kuotient, belum tentu ada rumus basis sederhana selain memeriksa prapeta jenuh \(q^{-1}(V)\). Latihan: lengkapi baris ‘Basis’ untuk ruang diskrit pada keempat kolom tabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan konstruksi batas invers (inverse limit) atau kolimit umum (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Mensintesis Bab 2, 4, 5, 6, dan 8 ke dalam satu referensi cepat.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan kolom Produk Berhingga dan Produk Tak Berhingga sehingga syarat ‘berhingga faktor’ hilang.</p>
  </details>

  <details>
  <summary><h3>B. Kolom sifat universal dan kriteria uji kontinuitas</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan arah uji kontinuitas (fungsi masuk versus fungsi keluar) dalam tabel ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung memilih uji kontinuitas yang tepat ketika dihadapkan pada fungsi ke subruang, ke produk, atau dari kuotient.</p>
  <h4>Poin bahasan</h4><ul><li>Uji fungsi masuk ke subruang \(f : Z \to A\) lewat \(\iota \circ f\)</li><li>Uji fungsi masuk ke produk \(f : Z \to \prod X_\alpha\) lewat \(\pi_\alpha \circ f\)</li><li>Uji fungsi keluar dari kuotient \(g : X/{\sim} \to Z\) lewat \(g \circ q\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram uji kontinuitas untuk tiga arah panah kanonik (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah ruang konstruksi berada di domain atau kodomain fungsi. (2) Jika di kodomain dan bertipe awal (subruang/produk), komposisikan di kiri dengan \(\iota\) atau \(\pi_\alpha\). (3) Jika di domain dan bertipe akhir (kuotient), komposisikan di kanan dengan \(q\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji apakah \(h : S^1 \to \mathbb{R}^2\) kontinu saat \(S^1\) dianggap sebagai \([0,1]/(0 \sim 1)\), kita komposisikan di kanan dengan \(q : [0,1] \to S^1\). Sebaliknya untuk \(k : \mathbb{R} \to S^1 \subset \mathbb{R}^2\), kita komposisikan di kiri dengan inklusi \(\iota : S^1 \hookrightarrow \mathbb{R}^2\). Latihan: tuliskan uji kontinuitas untuk fungsi \(F : [0,1]/(0 \sim 1) \to \mathbb{R} \times [0,1]\).</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum uji kontinuitas satu tingkat; aturan rantai kompleks dibahas di Buku 09 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 7 dan Bab 9 secara berdampingan.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai \(\pi_\alpha\) di kanan (fungsi keluar dari produk) sebagai kriteria kontinuitas tunggal.</p>
  </details>

  <details>
  <summary><h3>C. Matriks pewarisan aksioma pemisahan dan pencacahan</h3></summary>
  <p><strong>Catatan:</strong> Mengisi sel matriks untuk sifat \(T_0, T_1, T_2, T_3, T_4, C_1, C_2\), dan separabilitas lengkap dengan status Ya/Tidak/Bersyarat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merujuk dan memverifikasi setiap entri matriks pemisahan dan pencacahan beserta contoh tandingannya.</p>
  <h4>Poin bahasan</h4><ul><li>Status Ya penuh: \(T_0, T_1, T_2, T_3\) pada subruang &amp; produk; \(C_1, C_2\) pada subruang &amp; produk terbilang</li><li>Status Gagal: \(T_4\) pada subruang umum &amp; produk (\(\mathbb{R}_\ell^2\)); \(T_2\) pada kuotient</li><li>Pencantuman syarat tambahan pada setiap sel ‘Bersyarat’</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel status pewarisan sifat: Ya (\checkmark), Bersyarat (*), Tidak (\(\times\)) (Steen &amp; Seebach, 1995; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan setiap baris sifat (\(T_0\)–\(T_4\), \(C_1, C_2\), separabel). (2) Isi kolom dengan status dan rujukan subbab bukti atau contoh tandingan. (3) Pastikan tidak ada klaim ‘Ya’ tanpa bukti atau ‘Tidak’ tanpa contoh tandingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sel (Separabilitas, Produk Tak Berhingga) bernilai ‘Ya’ hanya hingga kardinalitas kontinum \(\mathfrak{c}\) (Teorema Hewitt-Marczewski-Pondiczery), sedangkan untuk \(2^{\mathfrak{c}}\) bernilai ‘Tidak’. Latihan: sebutkan contoh tandingan paling ringkas untuk sel (\(T_1\), Kuotient) dan (\(T_4\), Subruang).</p>
  <h4>Batas Cakupan</h4><p>Teorema Hewitt-Marczewski-Pondiczery hanya dicatat sebagai batas kardinalitas tanpa bukti penuh (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Menyatukan temuan Bab 3, 4.F, 6.D, 6.E, dan 8.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis ‘Ya’ untuk separabilitas pada produk tak berhingga sebarang tanpa menyebut batas kardinalitas.</p>
  </details>

  <details>
  <summary><h3>D. Matriks pewarisan kekompakan, keterhubungan, dan metrisabilitas</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi tabel dengan sifat geometris-analitik utama: kompak, Lindelöf, terhubung, terhubung lintasan, dan metrizable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan perilaku kekompakan (butuh tertutup di subruang, Tychonoff di produk, bebas di kuotient) secara presisi.</p>
  <h4>Poin bahasan</h4><ul><li>Kekompakan: Bersyarat (tertutup) di subruang, Ya (Tychonoff) di produk, Ya di kuotient</li><li>Keterhubungan &amp; terhubung lintasan: Tidak di subruang, Ya di produk sebarang, Ya di kuotient</li><li>Metrisabilitas: Ya di subruang, Ya di produk terbilang, Tidak di produk tak terbilang &amp; kuotient</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rujukan teorema pendukung: Tychonoff (6.E), metrik terbobot (6.D), citra kontinu (8.E) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa sifat terhadap masing-masing dari empat kolom. (2) Bedakan metrisabilitas produk terbilang versus tak terbilang. (3) Catat contoh tandingan untuk setiap kegagalan (misal \(\mathbb{R}_\ell^2\) gagal Lindelöf).</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat Lindelöf bertahan pada subruang tertutup dan kuotient (citra kontinu), tetapi gagal pada produk bahkan untuk dua faktor: \(\mathbb{R}_\ell\) Lindelöf, namun \(\mathbb{R}_\ell^2\) memuat subruang tertutup diskrit tak terbilang sehingga tidak Lindelöf. Latihan: jelaskan mengapa produk dua ruang metrik kompak selalu metrik kompak, sementara kuotientnya belum tentu metrik.</p>
  <h4>Batas Cakupan</h4><p>Sifat kompak barisan (sequentially compact) berbeda dari kompak umum pada produk tak terbilang (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 11.C dan menjadi ceklis verifikasi sebelum mengerjakan Bab 16 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan perilaku sifat Lindelöf dengan kekompakan pada produk dua ruang.</p>
  </details>

  <details>
  <summary><h3>E. Audit silang tabel terhadap contoh tandingan kanonik</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan tabel melalui pemeriksaan konsistensi pada ruang uji seperti \(\mathbb{R}, \mathbb{R}_\ell, S^1, \mathbb{R}/\mathbb{Z}, \mathbb{R}/\mathbb{Q}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendeteksi klaim salah pada matriks pewarisan dengan mencocokkan satu ruang uji yang tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Pencocokan klaim versus contoh tandingan yang minimal</li><li>Prosedur audit cepat: periksa ekstrem (diskrit, trivial, non-terbilang, non-tertutup)</li><li>Dokumentasi alasan di balik setiap sel ‘Tidak’</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar ruang uji minimal \(\{I, \mathbb{R}, \mathbb{Q}, \mathbb{R}_\ell, \mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}, \mathbb{R}/\mathbb{Q}, \mathbb{R}^\omega, I^{\omega_1}\}\) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil satu klaim pewarisan. (2) Uji dengan ruang uji ekstrem sesuai kategori (pemisahan, pencacahan, atau kekompakan). (3) Jika ada kontradiksi, revisi status tabel menjadi ‘Tidak’ atau tambahkan syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah tabel mengklaim ‘kuotient dari ruang metrik selalu \(C_1\)’, langsung uji memakai ruang penciutan \(\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}\) (lihat 8.E) untuk membantahnya. Latihan: pilih dua ruang uji untuk membantah klaim bahwa produk tak berhingga ruang \(C_2\) selalu \(C_2\).</p>
  <h4>Batas Cakupan</h4><p>Tidak menyusun daftar ratusan contoh tandingan seperti monografi penuh (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan langsung mengantar ke katalog kesalahan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memvalidasi seluruh tabel hanya menggunakan subruang tertutup dari \(\mathbb{R}^n\).</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah lima sumber galat yang paling sering terjadi saat bekerja dengan subruang, produk, dan kuotient beserta strategi koreksi langkah demi langkah.</p>

  <details>
  <summary><h3>A. Memakai topologi kotak secara tidak sadar pada produk tak berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kesalahan menyalin intuisi kotak terbuka berhingga ke produk tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala penggunaan topologi kotak yang keliru dan menggantinya dengan batasan berhingga koordinat.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala galat: membatasi semua \(\varepsilon_n\) sekaligus dalam satu lingkungan</li><li>Dampak fatal: merusak sifat universal, kekompakan Tychonoff, dan konvergensi titik-demi-titik</li><li>Perbaikan: gunakan irisan berhingga \(\bigcap_{k=1}^m \pi_{\alpha_k}^{-1}(U_k)\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan \(\mathcal{T}_{\mathrm{prod}}\) vs. \(\mathcal{T}_{\mathrm{box}}\) pada \(\prod_{n=1}^\infty X_n\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa daftar koordinat yang dibatasi dalam himpunan \(W\). (2) Jika jumlahnya tak berhingga dan faktor \(U_\alpha \neq X_\alpha\), maka \(W\) bukan elemen basis produk. (3) Ganti argumen dengan hanya membatasi berhingga koordinat indeks \(\alpha_1,\dots,\alpha_m\).</p>
  <h4>Contoh &amp; latihan</h4><p>Galat lazim: ‘Ambil \(\varepsilon_n = 1/n\) lalu bentuk \(U = \prod (-1/n, 1/n)\) sebagai lingkungan terbuka dari 0 di \(\mathbb{R}^\omega\)’. Perbaikan: dalam \(\mathbb{R}^\omega\) bertopologi produk, tidak ada lingkungan terbuka dari 0 yang terkandung di \(U\). Latihan: temukan dan perbaiki galat dalam klaim bahwa \(\{x \in [0,1]^\omega : x_n &gt; 0 \ \forall n\}\) terbuka di topologi produk.</p>
  <h4>Batas Cakupan</h4><p>Topologi kotak tetap valid jika memang sengaja dipilih sebagai topik kajian terpisah (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Berakar pada 6.B dan 7.D.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa kalimat ‘untuk setiap \(n\), \(x_n \in U_n\)’ otomatis mendefinisikan himpunan terbuka di topologi produk.</p>
  </details>

  <details>
  <summary><h3>B. Menganggap ruang kuotient selalu Hausdorff atau T1</h3></summary>
  <p><strong>Catatan:</strong> Membongkar miskonsepsi bahwa perekatan rapi pada ruang Hausdorff pasti menghasilkan ruang Hausdorff.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kegagalan \(T_1\) (kelas tak tertutup) dan \(T_2\) (kegagalan pemisahan dua titik) pada contoh kuotient.</p>
  <h4>Poin bahasan</h4><ul><li>Uji awal \(T_1\): apakah semua kelas ekuivalensi tertutup di ruang asal</li><li>Gejala kegagalan \(T_2\): lingkungan dua titik berbeda terus berpotongan di dekat titik limit</li><li>Tindakan perbaikan: tambahkan hipotesis kompak + kelas tertutup / dekomposisi upper semicontinuous</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Contoh pembanding: \(\mathbb{R}/\mathbb{Q}\) (gagal \(T_0\)), \(\mathbb{R}/(0,1)\) (gagal \(T_1\)), garis dua asal (gagal \(T_2\)) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah setiap kelas \([x]\) tertutup di \(X\) (syarat mutlak \(T_1\)). (2) Jika \(T_1\) terpenuhi, periksa apakah dua titik berbeda tetap punya dua lingkungan terbuka jenuh saling lepas. (3) Jika tidak, laporkan kegagalan Hausdorff alih-alih melanjutkan klaim metrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Galat: ‘\(\mathbb{R}\) Hausdorff, jadi setiap ruang kuotient \(\mathbb{R}/{\sim}\) pasti Hausdorff’. Bantahan langsung: kuotient periodik \(\mathbb{R}/\mathbb{Z} \cong S^1\) tetap Hausdorff, tetapi \(\mathbb{R}/\mathbb{Q}\) trivial. Latihan: periksa apakah ruang \(\mathbb{R}/{\sim}\) yang menyatukan semua \(x \ge 0\) ke satu titik bersifat \(T_1\) dan \(T_2\).</p>
  <h4>Batas Cakupan</h4><p>Kondisi perlu-cukup topologis penuh untuk kuotient Hausdorff tidak diuraikan tuntas (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Rujukan balik ke 8.D, 8.E, 10.E, dan 10.F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap syarat \(X\) kompak saja cukup untuk membuat \(X/{\sim}\) Hausdorff (contoh tandingan: dua salinan \([0,1]\) direkatkan pada \((0,1]\)).</p>
  </details>

  <details>
  <summary><h3>C. Salah memasang atau menafsirkan topologi subruang</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi kesalahan umum mencampur ‘terbuka di \(A\)’ dengan ‘terbuka di \(X\)’, serta mencampur subruang dengan topologi urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat meluruskan argumen keliru tentang keterbukaan relatif, closure relatif, dan interior relatif.</p>
  <h4>Poin bahasan</h4><ul><li>Pembedaan \(V = A \cap U \in \mathcal{T}_A\) versus \(V \in \mathcal{T}_X\)</li><li>Koreksi salah tafsir \(\mathrm{Int}_A(B) = \mathrm{Int}_X(B) \cap A\)</li><li>Koreksi kesalahan memakai topologi urutan pada subruang tak konveks</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Relasi inklusi \(B \subseteq A \subseteq X\); identitas \(\mathrm{Cl}_A(B) = \mathrm{Cl}_X(B) \cap A\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Setiap kali menulis ‘\(V\) terbuka’, selalu tambahkan frasa ‘di \(A\)’ atau ‘di \(X\)’. (2) Untuk membuktikan \(V\) terbuka di \(A\), tampilkan secara eksplisit \(U \in \mathcal{T}_X\) sedemikian hingga \(V = A \cap U\). (3) Jangan menghapus simbol irisan sebelum mengecek apakah \(A\) sendiri terbuka di \(X\).</p>
  <h4>Contoh &amp; latihan</h4><p>Galat: ‘Titik \(0\) bukan titik interior dari \([0, 1/2]\) di dalam \([0,1]\) karena tidak ada \((-\varepsilon, \varepsilon) \subseteq [0,1/2]\)’. Perbaikan: \([0, 1/2) = [0,1] \cap (-1/2, 1/2)\) terbuka di \([0,1]\), sehingga \(0 \in \mathrm{Int}_{[0,1]}([0,1/2])\). Latihan: perbaiki klaim bahwa himpunan \(\mathbb{Q} \cap [0,1]\) tertutup di \([0,1]\).</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada galat definisi topologi subruang, bukan soal analisis real (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Berpijak pada 2.A, 2.B, dan 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan definisi \(\varepsilon\)-bola Euklides tanpa mengirisnya dengan \(A\) saat menghitung interior relatif.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur diagnosis dan perbaikan kesalahan konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan daftar periksa 4 langkah untuk mengaudit argumen topologi konstruksi sendiri atau orang lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menelusuri akar kesalahan dalam bukti yang melibatkan subruang, produk, atau kuotient dan memperbaikinya.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: Cek ulang arah panah dan jenis topologi (awal vs. akhir)</li><li>Langkah 2: Verifikasi himpunan jenuh (kuotient) atau irisan berhingga (produk)</li><li>Langkah 3: Periksa apakah ada sifat yang dipakai di luar domain pewarisannya</li><li>Langkah 4: Uji dengan contoh tandingan cepat bila langkah buntu</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Protokol audit argumen 4 langkah berbasis sifat universal dan tabel pewarisan (Lee, 2011; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai setiap kalimat ‘jelas terbuka’ atau ‘otomatis kontinu’. (2) Mintalah saksi eksplisit (\(U\) di ruang induk, batasan berhingga koordinat, atau prapeta \(q^{-1}(V)\)). (3) Cocokkan setiap transisi pewarisan sifat dengan matriks Bab 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika memeriksa bukti yang mengklaim ‘\((X/{\sim}) \times Y \cong (X \times Y)/({\sim} \times =)\)’, diagnosis menemukan asumsi tersembunyi bahwa \(q \times \mathrm{id}_Y\) adalah pemetaan kuotient; perbaikan membutuhkan tambahan syarat \(Y\) lokal kompak Hausdorff (9.D). Latihan: diagnosis galat dalam klaim ‘karena \(f : X \to Y\) bijektif kontinu dan \(X, Y\) ruang topologi, maka \(f\) pemetaan kuotient’.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan pembuktian formal lengkap; bertindak sebagai panduan debugging matematis (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca menghadapi soal-soal diagnostik di Bab 13, 14, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menerima bukti yang salah hanya karena kesimpulannya kebetulan benar pada kasus \(\mathbb{R}^n\).</p>
  </details>

  <details>
  <summary><h3>E. Pola pencatatan kesalahan dan contoh tandingan pribadi</h3></summary>
  <p><strong>Catatan:</strong> Membangun metode pencatatan terstruktur agar setiap kesalahan konseptual ditautkan langsung ke satu contoh tandingan penangkal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun kartu kesalahan standar berisi klaim keliru, alasan gagal, dan contoh tandingan minimal.</p>
  <h4>Poin bahasan</h4><ul><li>Format catatan: Klaim keliru – Titik patah – Contoh tandingan – Versi yang benar</li><li>Prioritas contoh tandingan dari ruang minimal (Sierpiński, \(\mathbb{R}_\ell, \mathbb{R}/\mathbb{Q}, I^\omega_{\mathrm{box}}\))</li><li>Evaluasi ulang berkala sebelum mempelajari ruang manifold atau topologi aljabar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kartu log kesalahan (error-log matrix) berbasis kasus Steen &amp; Seebach (1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat kalimat asumsi yang keliru secara verbatim. (2) Tuliskan ruang tandingan terkecil yang mematahkannya. (3) Rumuskan syarat tambahan paling lemah yang memulihkan kebenaran klaim.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim keliru: ‘Subruang kompak selalu tertutup’. Titik patah: tanpa sifat Hausdorff, komplemen tidak selalu terbuka. Contoh tandingan: \(X = \{a,b\}\) trivial, \(A = \{a\}\) kompak tetapi tidak tertutup. Versi benar: ‘Subruang kompak di ruang Hausdorff selalu tertutup’. Latihan: susun kartu serupa untuk klaim ‘hasil bagi dua ruang \(C_2\) selalu \(C_2\)’.</p>
  <h4>Batas Cakupan</h4><p>Catatan bersifat metodologis untuk pembelajaran mandiri di bidang topologi umum (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok teori inti Bab 1–12 sebelum masuk ke latihan intensif Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menghafal daftar ‘benar/salah’ tanpa mengingat satu pun contoh tandingan konkret sebagai jangkar memori.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan terstruktur mengenai topologi subruang pada garis, bidang, gabungan ruang, dan pewarisan sifat, lengkap dengan strategi pembahasan dan uji tandingan.</p>

  <details>
  <summary><h3>A. Soal subruang pada garis bilangan real R</h3></summary>
  <p><strong>Catatan:</strong> Melatih identifikasi himpunan terbuka, tertutup, closure, dan interior relatif pada subruang seperti \([0,1]\), \(\mathbb{Q}\), \(\mathbb{Z}\), dan \(\{0\} \cup \{1/n\}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan status keterbukaan relatif serta menghitung \(\mathrm{Cl}_A(B)\) dan \(\mathrm{Int}_A(B)\) pada subruang 1-dimensi.</p>
  <h4>Poin bahasan</h4><ul><li>Analisis titik terisolasi pada \(\mathbb{Z}\) dan \(\{0\} \cup \{1/n : n \ge 1\}\)</li><li>Struktur clopen (terbuka sekaligus tertutup) pada \(\mathbb{Q}\)</li><li>Perbandingan himpunan terbuka di \([0,1] \cup [2,3]\) versus \(\mathbb{R}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Himpunan harmonik \(H = \{0\} \cup \{1/n : n \in \mathbb{N}\} \subset \mathbb{R}\); clopen di \(\mathbb{Q}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah titik \(a \in A\) punya selang \((a-\varepsilon, a+\varepsilon)\) yang hanya memotong \(A\) di \(\{a\}\). (2) Gunakan \(\mathrm{Cl}_A(B) = \mathrm{Cl}_{\mathbb{R}}(B) \cap A\). (3) Untuk clopen di \(\mathbb{Q}\), gunakan batas bilangan irasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(H = \{0\} \cup \{1/n\}\), setiap singleton \(\{1/n\}\) terbuka relatif karena \(H \cap (1/n - \varepsilon, 1/n + \varepsilon) = \{1/n\}\) untuk \(\varepsilon\) cukup kecil, sedangkan \(\{0\}\) tidak terbuka relatif namun tertutup. Latihan: buktikan bahwa \((0, \sqrt{2}) \cap \mathbb{Q}\) bersifat clopen di \(\mathbb{Q}\), lalu hitung \(\mathrm{Cl}_{[0,1]}((0,1) \cap \mathbb{Q})\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran Lebesgue atau dimensi Hausdorff subruang \(\mathbb{R}\) (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2.A–2.C secara intensif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap \(\{0\}\) ikut terisolasi di dalam \(H\) karena semua titik \(1/n\) terisolasi.</p>
  </details>

  <details>
  <summary><h3>B. Soal subruang pada bidang R2 dan permukaan klasik</h3></summary>
  <p><strong>Catatan:</strong> Melatih uji keterbukaan dan ketertutupan pada subruang bidang seperti lingkaran \(S^1\), grafik fungsi, dan sisir topologis (topologist's sine curve).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi irisan bola/persegi terbuka di \(\mathbb{R}^2\) dengan kurva dan daerah bertingkat.</p>
  <h4>Poin bahasan</h4><ul><li>Lingkaran \(S^1 = \{(x,y) : x^2+y^2=1\}\) dan busur terbuka</li><li>Kurva sinus topolog \(\overline{S} = \{(x, \sin(1/x)) : 0 &lt; x \le 1\} \cup (\{0\} \times [-1,1])\)</li><li>Grafik hiperbola \(xy = 1\) dan batasnya</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kurva sinus topolog (topologist's sine curve) \(\overline{S} \subset \mathbb{R}^2\) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan subruang \(A \subset \mathbb{R}^2\) sebagai himpunan titik \((x,y)\). (2) Iris bola terbuka \(B((x_0,y_0), r)\) dengan \(A\). (3) Uji sifat terhubung versus terhubung lintasan dari titik limit di sumbu-\(y\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kurva sinus topolog \(\overline{S}\), himpunan \(S = \{(x, \sin(1/x)) : 0 &lt; x \le 1\}\) terbuka relatif di \(\overline{S}\) karena \(\overline{S} \cap \{(x,y) : x &gt; 0\} = S\). Namun \(S\) tidak tertutup di \(\overline{S}\) karena titik \((0,0)\) merupakan titik limitnya. Latihan: buktikan bahwa setiap titik \((0,y)\) dengan \(|y| \le 1\) masuk ke \(\mathrm{Cl}_{\mathbb{R}^2}(S)\).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian formal non-path-connectedness kurva sinus topolog cukup diringkas sebagai fakta terapan (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Berpijak pada 2.A, 2.B, dan 4.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kurva yang tampak ‘satu garis utuh’ otomatis memiliki setiap bagiannya terbuka di bidang induk \(\mathbb{R}^2\).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran subruang pada ruang non-metrik</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemahaman subruang pada ruang Sierpiński, topologi kofinit, dan garis Sorgenfrey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung topologi subruang induksi tanpa bergantung pada jarak atau bola terbuka.</p>
  <h4>Poin bahasan</h4><ul><li>Subruang 2-titik dari ruang topologi kofinit pada \(\mathbb{R}\)</li><li>Subruang \(A = \mathbb{Z}\) pada garis Sorgenfrey \(\mathbb{R}_\ell\)</li><li>Subruang \(\{0\}\) dan \(\{1\}\) pada ruang Sierpiński</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Topologi kofinit \(\mathcal{T}_{\mathrm{cof}}\); garis Sorgenfrey \(\mathbb{R}_\ell\) (Willard, 2004; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis eksplisit bentuk himpunan terbuka \(U\) di ruang induk \(X\). (2) Bentuk semua irisan \(A \cap U\). (3) Kenali topologi yang terbentuk (diskrit, kofinit, trivial, atau lainnya).</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap himpunan bagian berhingga \(F\) dari ruang bertopologi kofinit selalu mendapat topologi diskrit, karena untuk tiap \(a \in F\) himpunan \(X \setminus (F \setminus \{a\})\) terbuka dan irisannya dengan \(F\) adalah \(\{a\}\). Latihan: tentukan topologi subruang yang diinduksi oleh \(\mathbb{R}_\ell\) pada \(A = \{-1/n : n \ge 1\} \cup \{0\}\) dan pada \(B = \{1/n : n \ge 1\} \cup \{0\}\).</p>
  <h4>Batas Cakupan</h4><p>Detail aksioma ruang kofinit dan kokountabel tetap merujuk ke Buku 07 (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Buku 07 dengan Bab 2.A dan Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan intuisi \(\mathbb{R}\) biasa pada \(\mathbb{R}_\ell\) sehingga lupa perbedaan titik limit dari kiri versus dari kanan.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan strategi pembuktian subruang</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan pola penulisan bukti subruang yang rapi untuk keterbukaan, ketertutupan, dan kesetaraan dua topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun bukti dua inklusi \(\mathcal{T}_1 = \mathcal{T}_2\) untuk memverifikasi topologi subruang.</p>
  <h4>Poin bahasan</h4><ul><li>Template bukti \(V \in \mathcal{T}_A\) menggunakan saksi \(U \in \mathcal{T}_X\)</li><li>Template bukti \((\mathcal{T}_A)_B = \mathcal{T}_B\) (transitivitas)</li><li>Pola verifikasi contoh tandingan ketika \(\mathcal{T}_{\mathrm{sub}} \neq \mathcal{T}_{\mathrm{ord}}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Saksi terbuka (open witness) \(U \in \mathcal{T}_X\) untuk \(V = A \cap U\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan target inklusi (\(\subseteq\) lalu \(\supseteq\)). (2) Ambil elemen basis pertama \(B_1\) dan titik \(a \in B_1\). (3) Bangun saksi \(U \in \mathcal{T}_X\) sehingga \(a \in A \cap U \subseteq B_1\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membuktikan topologi subruang pada \(A = [0,1) \cup \{2\} \subset \mathbb{R}\) berbeda dari topologi urutan, gunakan saksi \(U = (1.5, 2.5) \in \mathcal{T}_{\mathbb{R}}\): maka \(A \cap U = \{2\}\) terbuka di \(\mathcal{T}_{\mathrm{sub}}\), sementara setiap selang terbuka urutan yang memuat \(2\) harus memuat elemen \([0,1)\) di sebelah kiri \(2\). Latihan: tulis bukti lengkap bahwa topologi subruang pada \((0,1) \subset \mathbb{R}\) sama dengan topologi urutan pada \((0,1)\).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan khusus latihan produk dan kuotient dikumpulkan pada Bab 14 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik dari 13.A–13.C dengan standar penulisan di Bab 12.D.</p>
  <h4>Kesalahan umum</h4><p>Melompati penulisan saksi \(U\) eksplisit dengan hanya menulis ‘jelas terlihat terbuka relatif’.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memasang topologi subruang pada ruang bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan subruang berjenjang \(C \subseteq B \subseteq A \subseteq X\) termasuk irisan dua subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat topologi subruang pada irisan \(A \cap B\) dan gabungan terbatas subruang tertutup.</p>
  <h4>Poin bahasan</h4><ul><li>Analisis \(S^1 \subset \mathbb{R}^2 \subset \mathbb{R}^3\)</li><li>Irisan dua subruang \(A \cap B\) dan Pasting Lemma sederhana untuk dua subruang tertutup</li><li>Uji kapan fungsi terpotong (piecewise) kontinu pada \(A \cup B\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pasting Lemma: jika \(X = A \cup B\) dengan \(A, B\) tertutup dan \(f|_A, f|_B\) kontinu yang sepakat di \(A \cap B\), maka \(f\) kontinu (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan \(A\) dan \(B\) sama-sama tertutup (atau sama-sama terbuka) di \(X\). (2) Uji \(f|_A(x) = f|_B(x)\) pada \(A \cap B\). (3) Periksa prapeta himpunan tertutup \(F\) sebagai \(f|_A^{-1}(F) \cup f|_B^{-1}(F)\).</p>
  <h4>Contoh &amp; latihan</h4><p>Fungsi \(f(x) = |x|\) kontinu pada \(\mathbb{R}\) karena \(A = (-\infty, 0]\) dan \(B = [0, \infty)\) tertutup, \(f|_A(x) = -x\) dan \(f|_B(x) = x\) kontinu, serta sepakat di \(x=0\). Latihan: berikan contoh dua himpunan \(A, B\) yang tidak sama-sama tertutup sehingga fungsi kontinu pada masing-masing potongan gagal kontinu di \(A \cup B\).</p>
  <h4>Batas Cakupan</h4><p>Pembuktian Pasting Lemma untuk gabungan lokal berhingga berada di Buku 09 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 2.D (transitivitas) dengan kriteria kontinuitas di Buku 09.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Pasting Lemma pada gabungan tak berhingga himpunan tertutup (gagal pada \(\bigcup_{n \ge 1} [1/n, 1] \cup \{0\}\)).</p>
  </details>

  <details>
  <summary><h3>F. Latihan menguji sifat warisan subruang pada kasus batas</h3></summary>
  <p><strong>Catatan:</strong> Menantang pembaca memeriksa sifat pewarisan (\(T_2, T_3, T_4, C_1, C_2\), kompak, Lindelöf) pada himpunan gabungan khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi dan membuktikan nasib sifat topologis pada subruang rapat, terbuka, maupun tertutup.</p>
  <h4>Poin bahasan</h4><ul><li>Pewarisan sifat pada subruang rapat di ruang Hausdorff</li><li>Uji sifat pada \(\mathbb{R}^2 \setminus \{(0,0)\}\) dan \(\mathbb{R}^2 \setminus \mathbb{Q}^2\)</li><li>Rangkuman pola keputusan herediter vs. tak-herediter</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Subruang rapat (dense subspace) \(D \subseteq X\) dan komplemen terbilang (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Klasifikasikan \(A\) sebagai terbuka, tertutup, rapat, atau umum. (2) Cocokkan dengan matriks Bab 11. (3) Buat bukti singkat atau contoh tandingan untuk mengonfirmasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang \(\mathbb{R}^2 \setminus \mathbb{Q}^2\) bukan hanya tak kosong, tetapi tetap terhubung lintasan dan metrizable (karena subruang dari \(\mathbb{R}^2\)), meski tidak kompak dan tidak lengkap dalam metrik Euklides. Latihan: buktikan bahwa setiap subruang terbuka dari ruang lokal kompak Hausdorff tetap lokal kompak Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Kelengkapan metrik (completeness) bukan sifat topologis murni melainkan sifat metrik; lihat Buku 01–05 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan membuka latihan produk &amp; kuotient di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa subruang dari ruang metrik lengkap pasti tetap lengkap (bantahan: \((0,1) \subset [0,1]\)).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan produk dan kuotient</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu latihan terpadu mengenai basis produk, sifat universal produk dan kuotient, topologi kotak, serta kombinasi konstruksi ganda.</p>

  <details>
  <summary><h3>A. Soal konstruksi dan kontinuitas pada ruang produk</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan sifat universal produk, peta diagonal, dan pembuktian basis produk pada berbagai ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan kontinuitas peta bernilai produk serta membandingkan produk metrik versus non-metrik.</p>
  <h4>Poin bahasan</h4><ul><li>Pembuktian kontinuitas \(f : \mathbb{R} \to S^1 \times \mathbb{R}\) dan \(g : X \times Y \to Y \times X\)</li><li>Uji keterbukaan proyeksi dan irisan pada \(\mathbb{R} \times S^1\)</li><li>Soal produk tak berhingga \(\{0,1\}^\omega\) (ruang Cantor) dan \(\mathbb{R}^\omega\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ruang Cantor \(\{0,1\}^\omega\); proyeksi koordinat \(\pi_n\) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Urai fungsi target ke masing-masing koordinat \(\pi_\alpha \circ f\). (2) Buktikan tiap koordinat kontinu. (3) Untuk ruang Cantor, pakai basis silinder yang membatasi berhingga bit awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan silinder \(C_{b_1,\dots,b_k} = \{x \in \{0,1\}^\omega : x_1 = b_1, \dots, x_k = b_k\}\) bersifat clopen di ruang Cantor karena komplemennya adalah gabungan berhingga silinder lain. Latihan: buktikan bahwa ruang Cantor \(\{0,1\}^\omega\) bersifat kompak, Hausdorff, dan tak terhubung total (totally disconnected).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi Cantor tengah-sepertiga sebagai subruang \([0,1]\) hanya dijadikan rujukan perbandingan (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 4, 5, 6, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap titik singleton di \(\{0,1\}^\omega\) terbuka karena faktornya diskrit \(\{0,1\}\).</p>
  </details>

  <details>
  <summary><h3>B. Soal menguji pemetaan kuotient dan relasi ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penentuan apakah suatu peta surjektif kontinu merupakan pemetaan kuotient atau gagal karena prapeta jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan soal klasifikasi pemetaan kuotient pada garis, lingkaran, bidang, dan ruang diskrit.</p>
  <h4>Poin bahasan</h4><ul><li>Peta eksponensial \(p : \mathbb{R} \to S^1\), \(p(t) = e^{2\pi i t}\)</li><li>Peta absolut \(|x| : \mathbb{R} \to [0, \infty)\) dan peta lantai \(\lfloor x \rfloor : \mathbb{R} \to \mathbb{Z}\)</li><li>Proyeksi dari \(\mathbb{R}^2 \setminus \{0\}\) ke \(S^1\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta proyeksi radial \(r(v) = v/\|v\|\); peta lantai \(\lfloor \cdot \rfloor\) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah \(p\) surjektif dan kontinu. (2) Uji apakah \(p\) terbuka atau tertutup (8.C). (3) Jika tidak keduanya, langsung uji syarat \(p^{-1}(V)\) terbuka \(\implies V\) terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta lantai \(\lfloor \cdot \rfloor : \mathbb{R} \to \mathbb{Z}\) tidak kontinu sehingga bukan pemetaan kuotient. Sebaliknya, proyeksi radial \(r : \mathbb{R}^2 \setminus \{0\} \to S^1\) kontinu, surjektif, dan terbuka (setiap bola terbuka memetakan ke busur terbuka), sehingga pasti pemetaan kuotient. Latihan: buktikan bahwa \(p(t) = (\cos 2\pi t, \sin 2\pi t)\) dari \(\mathbb{R}\) ke \(S^1\) adalah pemetaan terbuka dan kuotient.</p>
  <h4>Batas Cakupan</h4><p>Struktur ruang peliput (covering space) dari \(p : \mathbb{R} \to S^1\) berada di Topologi Aljabar (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 8.B–8.C dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap peta \(p : \mathbb{R} \to S^1\) tertutup (padahal himpunan tertutup \(\{n + 1/n : n \ge 2\}\) dipetakan ke himpunan tak tertutup!).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran menggabungkan subruang, produk, dan kuotient</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembuktian ekuivalensi dua konstruksi berurutan, seperti \((X/A) \times I\) versus \((X \times I)/(A \times I)\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan Teorema Whitehead (9.D) dan Closed Map Lemma (8.C) dengan tepat pada soal gabungan.</p>
  <h4>Poin bahasan</h4><ul><li>Identifikasi silinder sebagai \([0,1]/(0 \sim 1) \times [0,1]\) versus kuotient \(I^2\)</li><li>Pembentukan bola \(S^n\) dari penciutan batas cakram \(D^n / S^{n-1}\)</li><li>Konstruksi baji (wedge sum) \(S^1 \vee S^1\) dari gabungan disjoin</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Baji (wedge sum) \(X \vee Y = (X \sqcup Y) / \{x_0, y_0\}\); bola tertutup \(D^n\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambarkan ruang awal dan identifikasi apakah menggunakan gabungan disjoin atau produk. (2) Tuliskan pemetaan kontinu surjektif menuju ruang sasaran geometris. (3) Gunakan kekompakan domain dan sifat Hausdorff kodomain (atau Whitehead) untuk memvalidasi status kuotient.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membentuk \(S^1 \vee S^1\), ambil dua salinan \(S^1\) dalam gabungan disjoin \(S^1 \sqcup S^1\), lalu rekatkan titik \((1,0)\) dari keduanya. Karena kedua titik merupakan himpunan tertutup dan ruang asalnya kompak, ruang hasilnya kompak dan Hausdorff. Latihan: buktikan bahwa \(D^2 / S^1 \cong S^2\) dengan merancang pemetaan kontinu surjektif eksplisit dari \(D^2\) ke \(S^2\) yang hanya memetakan \(S^1\) ke kutub utara.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh homeomorfisma sebagai kategori ekuivalensi dituntaskan di Buku 10 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 8.D, 9.D, dan 10.A–10.D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat lokal kompak Hausdorff saat memindahkan operasi kuotient ke dalam produk.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan strategis dan perbandingan metode penyelesaian</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua rute penyelesaian soal konstruksi: rute definisi langsung versus rute sifat universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rute bukti paling pendek dan tahan galat untuk setiap tipe soal.</p>
  <h4>Poin bahasan</h4><ul><li>Kapan rute definisi basis/prapeta lebih cepat (contoh kecil atau disproving)</li><li>Kapan sifat universal + Closed Map Lemma menghemat halaman (torus, \(\mathbb{R}P^n\), \(S^n\))</li><li>Pola verifikasi cepat atas semua kondisi hipotesis teorema</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Strategi dua rute: langsung (direct open-set check) versus universal (factorization + Closed Map Lemma) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jika soal meminta membantah (counterexample), selalu gunakan rute langsung dan tunjukkan satu himpunan \(V\) gagal terbuka. (2) Jika soal meminta membuktikan homeomorfisma ruang kompak ke Hausdorff, pakai rute universal + Closed Map Lemma. (3) Periksa satu per satu: terdefinisi baik, kontinu, bijektif, kompak, Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4><p>Membuktikan \(\mathbb{R}P^1 \cong S^1\) lewat rute basis memerlukan kasus terpisah di sekitar garis vertikal dan mendatar; lewat rute sifat universal (pakai \(z \mapsto z^2\)), bukti selesai dalam lima baris (lihat 9.E). Latihan: selesaikan bukti \(I^2/{\sim_T} \cong S^1 \times S^1\) menggunakan peta \(f(s,t) = (e^{2\pi i s}, e^{2\pi i t})\) dan Closed Map Lemma.</p>
  <h4>Batas Cakupan</h4><p>Teknik lanjutan memakai lemma penutup kompak hanya dirujuk sebagai pengembangan (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Merangkum keahlian pemecahan masalah dari 14.A–14.C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rute definisi terbuka manual untuk soal kompleks saat Closed Map Lemma tersedia dan jauh lebih bersih.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengaudit pewarisan sifat pada hasil produk dan kuotient</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca memprediksi sifat akhir ruang hasil kombinasi konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai sifat \(T_1, T_2, C_1, C_2\), kompak, dan terhubung dari ruang seperti \(S^1 \times \mathbb{R}\), \(\mathbb{R}P^2\), dan \((\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}) \times [0,1]\).</p>
  <h4>Poin bahasan</h4><ul><li>Evaluasi produk ruang kompak Hausdorff dengan ruang tak kompak</li><li>Evaluasi kuotient ruang kompak oleh relasi tertutup</li><li>Identifikasi tepat sifat yang gugur pada kombinasi \((\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}) \times [0,1]\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ruang uji kombinasi: \(S^1 \times \mathbb{R}\), \((\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}) \times [0,1]\), dan \((\mathbb{R} \times \{0,1\})/{\sim}\) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Decomposisi ruang menjadi langkah konstruksi berurutan. (2) Lacak setiap sifat lewat matriks Bab 11 dari langkah pertama ke langkah terakhir. (3) Tandai langkah pertama di mana suatu sifat gugur atau baru terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang \((\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}) \times [0,1]\) bersifat terhubung dan separabel karena keduanya bertahan pada kuotient dan produk berhingga; namun ruang ini tidak first-countable (\(C_1\)) karena memuat salinan irisan \((\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}) \times \{0\}\) yang gagal \(C_1\) (lihat 8.E dan 7.F). Latihan: tentukan sifat \(T_2\), kompak, terhubung, dan \(C_2\) bagi ruang \((\mathbb{R}/\mathbb{Q}) \times S^1\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas invarians homotopi dari konstruksi kombinasi tersebut (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok latihan 13–14 dan mengantar ke studi kasus Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap produk dengan ruang bagus \([0,1]\) dapat memulihkan sifat \(C_1\) atau \(T_2\) yang sudah rusak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita merekatkan tepi pita</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah fisik pemodelan dan perekatan pita kertas—silinder, pita Möbius, dan torus—menjadi relasi ekuivalensi, topologi kuotient, dan verifikasi ketat.</p>

  <details>
  <summary><h3>A. Membaca masalah fisik pita kertas dan memetakan ke persegi [0,1] × [0,1]</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan selembar pita persegi panjang berhingga menjadi domain kompak \(I^2 = [0,1] \times [0,1]\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerjemahkan instruksi verbal ‘tempelkan ujung kiri ke kanan tanpa/dengan puntiran setengah’ ke koordinat \((x,y)\).</p>
  <h4>Poin bahasan</h4><ul><li>Penetapan sumbu panjang \(x \in [0,1]\) dan sumbu lebar \(y \in [0,1]\)</li><li>Pemisahan tepi jahitan (\(x=0, x=1\)) dari tepi bebas (\(y=0, y=1\))</li><li>Pengabaian ketebalan kertas (model permukaan 2-dimensi ideal)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Model persegi satuan \(I^2 = [0,1] \times [0,1]\) dengan parameter \((x,y)\) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan ujung kiri sebagai \(\{0\} \times [0,1]\) dan ujung kanan sebagai \(\{1\} \times [0,1]\). (2) Arahkan tanda panah pada kedua ujung sesuai instruksi fisik. (3) Tulis fungsi pasangan titik ujung kiri ke ujung kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perekatan langsung tanpa puntiran memasangkan pojok kiri-bawah \((0,0)\) ke pojok kanan-bawah \((1,0)\) dan \((0,1)\) ke \((1,1)\). Dengan puntiran setengah (\(180^\circ\)), \((0,0)\) bertemu \((1,1)\) dan \((0,1)\) bertemu \((1,0)\). Latihan: tuliskan rumus pasangan titik bila pita dipuntir satu putaran penuh (\(360^\circ\)) dan bandingkan relasi ekuivalensinya dengan silinder.</p>
  <h4>Batas Cakupan</h4><p>Sifat fisik kelenturan atau tegangan mekanik kertas tidak dimodelkan; ini murni topologi (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 10.B dengan pemodelan matematis terapan.</p>
  <h4>Kesalahan umum</h4><p>Mencampur arah sumbu \(y\) yang menunjuk ke atas pada kedua sisi tanpa memeriksa arah panah setelah diputar.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun relasi ekuivalensi dan memeriksa kelas serta kejenuhan</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan partisi titik dari masalah pita menjadi relasi ekuivalensi sah yang refleksif, simetris, dan transitif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelas ekuivalensi pada interior, tepi bebas, tepi jahitan, dan titik sudut pita.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi penuh \(\sim_S\) (silinder) dan \(\sim_M\) (pita Möbius)</li><li>Ukuran setiap kelas ekuivalensi (1 untuk interior/tepi bebas, 2 untuk jahitan)</li><li>Pengecekan himpunan terbuka jenuh melintasi garis jahitan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kelas ekuivalensi \([(x,y)]\); proyeksi \(q_S : I^2 \to I^2/{\sim_S}\) dan \(q_M : I^2 \to I^2/{\sim_M}\) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan semua pasangan tak trivial \((0,y) \sim (1, \phi(y))\). (2) Pastikan \(\phi : [0,1] \to [0,1]\) bijektif sehingga tidak muncul kelas berukuran 3. (3) Tutup relasi secara refleksif dan simetris, lalu cek tidak ada rantai transitivitas tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pita Möbius, \(\phi(y) = 1 - y\) adalah involusi bijektif; setiap titik di \(x=0\) hanya terikat pada satu titik di \(x=1\). Untuk titik tengah \((0, 1/2)\), titik pasangannya adalah \((1, 1/2)\) yang tetap di tengah pita! Latihan: periksa apakah relasi yang memasangkan \((0,y) \sim (1, y^2)\) masih menghasilkan pita yang homeomorfik dengan silinder.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat diferensial lipatan pada jahitan (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung 15.A dan 8.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan pasangan refleksif \((x,y) \sim (x,y)\) untuk titik-titik di luar tepi jahitan.</p>
  </details>

  <details>
  <summary><h3>C. Menganalisis tepi batas (boundary) dan efek pemotongan pita</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana tepi bebas \(y=0\) dan \(y=1\) bergabung menjadi dua lingkaran (silinder) atau satu lingkaran (pita Möbius).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan secara topologis bahwa batas pita Möbius merupakan satu komponen lingkaran tunggal \(S^1\).</p>
  <h4>Poin bahasan</h4><ul><li>Penelusuran rantai batas pada silinder: 2 lingkaran terpisah</li><li>Penelusuran rantai batas pada Möbius: \((0,0) \to (1,0) \sim (0,1) \to (1,1) \sim (0,0)\)</li><li>Deskripsi topologis hasil pemotongan garis tengah \(y = 1/2\) sebagai subruang terhapus</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tepi bebas \(B = ([0,1] \times \{0\}) \cup ([0,1] \times \{1\})\) dan garis tengah \(C = [0,1] \times \{1/2\}\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pandang subruang batas \(q_M(B) \subset M\). (2) Susun peta kontinu \(g : [0,2] \to M\) dengan \(g(t) = q_M(t,0)\) untuk \(t \in [0,1]\) dan \(g(t) = q_M(t-1, 1)\) untuk \(t \in [1,2]\). (3) Verifikasi \(g(0) = g(2)\) dan \(g\) turun ke homeomorfisma \(S^1 \cong q_M(B)\).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika garis tengah \(y = 1/2\) dihapus dari pita Möbius \(M\), sisa pita \(M \setminus q_M(C)\) ternyata tetap terhubung (hanya menjadi satu pita tunggal sepanjang dua kali keliling!), sedangkan memotong garis tengah silinder memecahnya menjadi dua silinder lepas. Latihan: tuliskan peta pembanding untuk membuktikan \(M \setminus q_M(C)\) homeomorfik dengan silinder terbuka.</p>
  <h4>Batas Cakupan</h4><p>Kajian mendalam topologi permukaan batas dan teori knot berada di Buku 29 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan subruang batas (Bab 2) dengan kuotient pita (15.B).</p>
  <h4>Kesalahan umum</h4><p>Mengira pemotongan sepanjang garis tengah \(y = 1/2\) selalu membelah permukaan menjadi dua komponen terpisah.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa sifat Hausdorff, kompak, dan penyematan dalam R3</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa hasil kuotient silinder dan pita Möbius bersifat kompak, Hausdorff, dan tidak mengalami keruntuhan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan sifat Hausdorff secara langsung melalui konstruksi dua lingkungan terbuka jenuh saling lepas.</p>
  <h4>Poin bahasan</h4><ul><li>Kekompakan langsung dari citra kontinu \(I^2\) kompak</li><li>Uji pemisahan Hausdorff untuk pasangan titik: (interior-interior), (interior-jahitan), dan (jahitan-jahitan)</li><li>Catatan tentang penyematan di \(\mathbb{R}^3\) versus kegagalan untuk botol Klein</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Parametrisasi penyematan pita Möbius di \(\mathbb{R}^3\) untuk pembandingan (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Untuk dua titik berbeda di garis jahitan \((0, y_1)\) dan \((0, y_2)\), pilih \(\delta &lt; |y_1 - y_2|/2\) agar selang vertikal tidak berpotongan. (2) Pastikan juga sisi kanan \(1 - y_1\) dan \(1 - y_2\) berjarak \(|y_1 - y_2|\). (3) Bentuk lingkungan jenuh gabungan di sekitar masing-masing titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena \(| (1-y_1) - (1-y_2) | = |y_1 - y_2| &gt; 2\delta\), dua lingkungan jenuh berbentuk kupu-kupu di sekitar \([(0,y_1)]\) dan \([(0,y_2)]\) terjamin saling lepas, sehingga pita Möbius \(M\) benar-benar Hausdorff. Latihan: ulangi pemeriksaan pemisahan Hausdorff serupa untuk titik di tepi atas/bawah pita Möbius.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian non-embeddability botol Klein di \(\mathbb{R}^3\) menjadi bahasan Buku 29 / topologi aljabar (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Memverifikasi keabsahan ruang sebelum klaim penyematan (Buku 10).</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa bukti Hausdorff otomatis terjamin karena \(I^2\) kompak dan Hausdorff (padahal harus dibuktikan via lingkungan jenuh atau peta injektif ke \(\mathbb{R}^3\)).</p>
  </details>

  <details>
  <summary><h3>E. Merangkum model pita dan variasinya sebagai portofolio kuotient</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ringkasan model perekatan sisi \(I^2\): silinder, Möbius, torus, botol Klein, dan \(\mathbb{R}P^2\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan kelima model perekatan sisi persegi dari segi relasi, jumlah komponen batas, dan keterlekatan di \(\mathbb{R}^3\).</p>
  <h4>Poin bahasan</h4><ul><li>Tabel pembanding 5 ruang: relasi sisi, titik sudut, komponen batas, kompak, Hausdorff</li><li>Pola mengenali ruang proyektif \(\mathbb{R}P^2\) dari perekatan antipodal kedua pasang sisi</li><li>Ringkasan langkah kerja untuk memodelkan perekatan sisi baru</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lima ruang kuotient klasik dari \(I^2\): \(S^1 \times I, M, T^2, K, \mathbb{R}P^2\) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat pasangan sisi vertikal dan horizontal dengan panah. (2) Hitung ukuran kelas titik sudut (2 atau 4). (3) Catat sifat dasar (kompak, Hausdorff, batas, dapat disematkan di \(\mathbb{R}^3\) atau tidak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R}P^2\) sebagai kuotient \(I^2\) dengan \((0,y) \sim (1, 1-y)\) dan \((x,0) \sim (1-x, 1)\), keempat sudut terbagi menjadi dua kelas: \(\{(0,0), (1,1)\}\) dan \(\{(1,0), (0,1)\}\), berbeda dari torus yang menyatukan keempatnya dalam satu kelas. Latihan: lengkapi baris ‘Kelas Sudut’ dan ‘Komponen Batas’ untuk kelima ruang di atas.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan karakteristik Euler atau orientabilitas penuh menjadi cakupan Buku 29 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 15 dan menjadi pijakan perbandingan di Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua identifikasi sisi berhadapan persegi \(I^2\) selalu menyatukan keempat sudutnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir hasil konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi heuristik untuk memprediksi sifat, ukuran, keterpisahan, dan bentuk akhir ruang hasil konstruksi sebelum menyusun bukti formal penuh.</p>

  <details>
  <summary><h3>A. Membangun ruang pembanding sederhana sebagai patokan intuisi</h3></summary>
  <p><strong>Catatan:</strong> Memilih prototipe ruang standar (\(I, S^1, \mathbb{R}^n, \mathbb{Z}_d, \mathbb{R}_{\mathrm{triv}}\)) untuk memprediksi sifat ruang baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasangkan deskripsi ruang konstruksi kompleks dengan pembanding terdekat untuk menguji dugaan awal.</p>
  <h4>Poin bahasan</h4><ul><li>Pembanding untuk ruang terpisah baik: \(\mathbb{R}^n\) dan \(S^n\)</li><li>Pembanding untuk kegagalan pemisahan: ruang Sierpiński dan garis dua asal</li><li>Pembanding untuk kegagalan pencacahan/metrik: \(\mathbb{R}^\omega_{\mathrm{box}}\) dan \(\mathbb{R}/{\sim_{\mathrm{ciut}\,\mathbb{Z}}}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar ruang pembanding baku (reference prototypes) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kenali ciri ekstrem ruang target (apakah ada faktor tak terbilang, kelas tak tertutup, atau penciutan tak kompak). (2) Pilih satu ruang pembanding dengan ciri serupa. (3) Gunakan sifat ruang pembanding untuk merumuskan hipotesis kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menghadapi kuotient \(\mathbb{R} / (\mathbb{Z} + \sqrt{2}\mathbb{Z})\), karena himpunan \(\mathbb{Z} + \sqrt{2}\mathbb{Z}\) rapat di \(\mathbb{R}\), gunakan pembanding \(\mathbb{R}/\mathbb{Q}\) (10.F) untuk segera menduga topologinya trivial! Latihan: pilih ruang pembanding paling sesuai untuk menduga sifat \(C_1\) pada \((\mathbb{R} \times \mathbb{R}) / (\mathbb{Z} \times \{0\})\).</p>
  <h4>Batas Cakupan</h4><p>Taksiran heuristik tidak menggantikan pembuktian formal pada Bab 2–10 (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan contoh-contoh Bab 3, 6, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih \(\mathbb{R}^n\) sebagai satu-satunya pembanding intuisi untuk semua konstruksi topologi umum.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran dimensi lokal, keterhubungan, dan kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Melakukan uji kewajaran tiga kriteria cepat (kompak, terhubung, lokal) pada ruang konstruksi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyaring klaim mustahil tentang hasil konstruksi dengan cepat menggunakan sifat dasar.</p>
  <h4>Poin bahasan</h4><ul><li>Uji batas kekompakan: apakah hasil dari ruang kompak, atau produk ruang kompak?</li><li>Uji komponen terhubung: berapa banyak potongan terpisah sebelum dan sesudah perekatan?</li><li>Uji lokal: apakah ada titik jahitan, titik sudut, atau titik singular?</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa kewajaran tiga sumbu (compactness, connectedness, local behavior) (Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek kekompakan tiap faktor/domain asal; tandai bila klaim menyatakan kuotient ruang kompak ternyata tak kompak (mustahil!). (2) Hitung komponen sebelum-sesudah perekatan (perekatan tidak pernah menambah komponen). (3) Periksa titik yang disatukan tak berhingga banyak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seseorang mengklaim ruang kuotient \(S^2 / {\sim}\) ternyata berhomeomorfisma dengan \(\mathbb{R}^2\), uji kewajaran langsung menolaknya: \(S^2\) kompak sehingga setiap kuotientnya wajib kompak, sedangkan \(\mathbb{R}^2\) tidak kompak! Latihan: tolak klaim bahwa \([0,1] \times [0,1]\) berhomeomorfisma dengan \(\mathbb{R} \times [0,1]\), dan jelaskan sumbu uji mana yang mematahkannya.</p>
  <h4>Batas Cakupan</h4><p>Invariansi dimensi topologis penuh (Invariance of Domain) tidak dibuktikan di buku ini (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Berpijak pada matriks Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencari rumus peta eksplisit sebelum melakukan uji kewajaran kompak dan terhubung.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir kapan topologi menjadi terlalu halus atau terlalu kasar</h3></summary>
  <p><strong>Catatan:</strong> Memahami mekanisme perubahan jumlah himpunan terbuka saat menambahkan relasi, menghapus titik, atau mengganti topologi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan kehalusan relatif dua topologi konstruksi (\(\mathcal{T}_1 \subseteq \mathcal{T}_2\)) secara intuitif.</p>
  <h4>Poin bahasan</h4><ul><li>Efek menambah relasi ekuivalensi: topologi kuotient menjadi semakin kasar</li><li>Efek beralih dari produk ke kotak: topologi menjadi semakin halus</li><li>Efek memperhalus topologi faktor: produk menjadi semakin halus</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hubungan inklusi topologi \(\mathcal{T}_{\mathrm{kasar}} \subseteq \mathcal{T}_{\mathrm{halus}}\) (Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati apakah perubahan memperketat syarat keterbukaan (lebih kasar) atau melonggarkannya (lebih halus). (2) Gunakan sifat: semakin kasar memudahkan kompak/terhubung, semakin halus memudahkan Hausdorff/\(T_1\). (3) Simpulkan potensi sifat yang muncul atau hilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Memperbesar kelas ekuivalensi pada \(\mathbb{R}/\mathbb{Z}\) menjadi \(\mathbb{R}/\mathbb{Q}\) memperkasar topologi secara drastis: kekompakan tetap bertahan, namun sifat Hausdorff langsung musnah. Latihan: urutkan kehalusan topologi pada \(\mathbb{R}^\omega\) antara topologi produk, topologi seragam (uniform), dan topologi kotak.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan kisi (lattice) seluruh topologi pada himpunan \(X\) di luar cakupan (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Memperdalam 6.B, 10.F, dan 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa topologi yang lebih halus selalu mempertahankan kekompakan dari topologi yang lebih kasar.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun dugaan formal dan memverifikasinya dengan contoh uji</h3></summary>
  <p><strong>Catatan:</strong> Melatih siklus riset mini: amati pola → tulis dugaan → uji di kasus batas → buktikan atau koreksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memformulasikan hipotesis pewarisan atau identifikasi ruang lalu mengujinya pada minimal dua kasus ekstrem.</p>
  <h4>Poin bahasan</h4><ul><li>Merumuskan dugaan dengan kuantor dan hipotesis eksplisit</li><li>Uji kasus ekstrem: ruang kosong, singleton, diskrit, trivial, tak terbilang</li><li>Revisi hipotesis bila satu kasus gagal</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format hipotesis-uji: Klaim \(\to\) Uji batas \(\to\) Status (Terbukti / Perlu syarat / Gugur) (Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis klaim lengkap bersama semua hipotesis. (2) Substitusi \(X = \emptyset\), \(X = \{p\}\), dan \(X = \mathbb{R}_{\mathrm{triv}}\). (3) Jika lolos uji batas, coba susun bukti menggunakan sifat universal atau matriks Bab 11.</p>
  <h4>Contoh &amp; latihan</h4><p>Dugaan awal: ‘Jika \(A\) rapat di \(X\) dan \(B\) rapat di \(Y\), maka \(A \times B\) rapat di \(X \times Y\)’. Uji batas: jika \(A = \emptyset\) maka \(X = \emptyset\) dan klaim benar secara kosong; untuk kasus umum terbukti langsung lewat 4.C karena \(\mathrm{Cl}(A \times B) = \mathrm{Cl}(A) \times \mathrm{Cl}(B) = X \times Y\). Latihan: uji dugaan ‘jika \(f : X \to Y\) pemetaan kuotient, maka \(f(A)\) rapat di \(Y\) setiap kali \(A\) rapat di \(X\)’.</p>
  <h4>Batas Cakupan</h4><p>Protokol ini berfokus pada pembentukan intuisi dan penyaringan dini dalam konstruksi topologi (Steen &amp; Seebach, 1995).</p>
  <h4>Keterkaitan</h4><p>Jembatan antara Bab 12 (diagnosis kesalahan) dan Bab 17 (klasifikasi).</p>
  <h4>Kesalahan umum</h4><p>Menguji dugaan hanya pada contoh ‘bagus’ seperti \([0,1]\) dan \(\mathbb{R}\) lalu berhenti.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat menebak ruang hasil dari tiga kombinasi operasi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pengenalan pola cepat untuk kombinasi subruang-produk-kuotient yang lazim muncul dalam buku teks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali ruang seperti \((\mathbb{R}^2 \setminus \{0\}) / (v \sim \lambda v, \lambda &gt; 0) \cong S^1\) dan \((\mathbb{C} \setminus \{0\}) / \mathbb{R}_{>0} \cong S^1\).</p>
  <h4>Poin bahasan</h4><ul><li>Normalisasi skala positif \(\lambda &gt; 0\) pada \(\mathbb{R}^n \setminus \{0\}\) menuju \(S^{n-1}\)</li><li>Normalisasi skala tak nol \(\lambda \neq 0\) pada \(\mathbb{R}^n \setminus \{0\}\) menuju \(\mathbb{R}P^{n-1}\)</li><li>Penciutan setengah-bola tertutup terhadap ekuator</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kuotient aksi skala grup \(\mathbb{R}_{>0}\) dan \(\mathbb{R}^\times\) pada \(\mathbb{R}^n \setminus \{0\}\) (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari invarian utama dari relasi (misal arah vektor \(v/\|v\|\) atau garis yang direntang). (2) Tentukan ruang representatif unik untuk tiap kelas. (3) Periksa apakah representatif tersebut merupakan subruang kompak dari ruang asal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mathbb{R}^3 \setminus \{0\}\) dengan relasi \(v \sim \lambda v\) (\(\lambda &gt; 0\)), setiap sinar dari titik asal memotong bola satuan \(S^2\) tepat di satu titik, sehingga taksiran hasilnya adalah \(S^2\) (dan dapat diverifikasi lewat peta terbuka \(v \mapsto v/\|v\|\)). Latihan: taksir dan verifikasi ruang hasil kuotient dari \(S^2\) bila hanya pasangan kutub utara dan kutub selatan yang direkatkan menjadi satu titik.</p>
  <h4>Batas Cakupan</h4><p>Aksi grup topologis umum dan ruang orbit berada di luar cakupan buku ini (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca menghadapi klasifikasi di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan relasi skala \(\lambda &gt; 0\) (menghasilkan bola \(S^{n-1}\)) dengan \(\lambda \in \mathbb{R}^\times\) (menghasilkan ruang proyektif \(\mathbb{R}P^{n-1}\)).</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan heuristik sifat warisan untuk evaluasi cepat</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan kaidah emas (rule of thumb) untuk mengingat seluruh perilaku pewarisan tanpa menghafal tabel secara membabi buta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan struktural di balik setiap pola pewarisan sifat pada subruang, produk, dan kuotient.</p>
  <h4>Poin bahasan</h4><ul><li>Pola sifat awal: pemisahan \(T_0\)–\(T_3\) aman di subruang dan produk</li><li>Pola citra kontinu: kompak, terhubung, separabel aman di kuotient</li><li>Pola bahaya klasik: normalitas (\(T_4\)), \(C_1/C_2\) pada kuotient, dan kotak tak berhingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga kaidah struktural pewarisan sifat (Munkres, 2000; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tanya apakah sifat berbasis ‘pemisahan titik’ (biasanya aman di awal). (2) Tanya apakah sifat berbasis ‘peliputan/citra kontinu’ (biasanya aman di kuotient). (3) Tandai pengecualian utama: normalitas \(T_4\), Lindelöf, dan metrisabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Sifat terhubung didefinisikan lewat ketiadaan pemetaan surjektif kontinu ke \(\{0,1\}_d\); karena komposisi fungsi kontinu tetap kontinu, keterhubungan langsung terjamin bertahan pada setiap kuotient. Latihan: jelaskan dengan penalaran serupa mengapa keterhubungan lintasan bertahan pada kuotient maupun produk sebarang.</p>
  <h4>Batas Cakupan</h4><p>Peringatan: heuristik selalu tunduk pada pembuktian atau contoh tandingan di matriks Bab 11 (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan mengantar ke Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan hafalan semata tanpa memahami mekanisme pemetaan di balik sifat tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Konstruksi dan klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaitkan tiga operasi konstruksi dengan pertanyaan klasifikasi ruang topologi, menunjukkan peran invarian dasar dan batas pembedaan sebelum masuk ke Buku 10 dan Buku 29.</p>

  <details>
  <summary><h3>A. Membedakan dua hasil konstruksi memakai invarian dasar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara membuktikan bahwa dua ruang hasil konstruksi tidak homeomorfik memakai kompak, terhubung, dan titik potong (cut point).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pasangan ruang seperti \([0,1]\) vs. \((0,1)\), \([0,1]\) vs. \(S^1\), dan silinder vs. pita Möbius.</p>
  <h4>Poin bahasan</h4><ul><li>Invarian kekompakan dan keterhubungan sebagai penyaring pertama</li><li>Metode titik potong (menghapus satu titik lalu menghitung komponen)</li><li>Aplikasi pada pembedaan \(S^1\), \([0,1]\), dan \([0,1)\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Titik potong (cut point): titik \(p \in X\) sedemikian hingga \(X \setminus \{p\}\) tak terhubung (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Uji kekompakan dan keterhubungan kedua ruang. (2) Jika keduanya kompak dan terhubung, hapus satu atau dua titik dan hitung komponen sisanya. (3) Jika hasil berbeda (misal \([0,1] \setminus \{1/2\}\) putus, \(S^1 \setminus \{p\}\) tetap terhubung), maka kedua ruang pasti tidak homeomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghapus satu titik sebarang dari \(S^1\) selalu meninggalkan ruang terhubung (homeomorfik dengan \(\mathbb{R}\)), sedangkan menghapus titik tengah \(1/2\) dari \([0,1]\) memutusnya menjadi dua komponen; maka \(S^1 \not\cong [0,1]\). Latihan: gunakan metode titik potong untuk membedakan huruf T dari huruf I sebagai subruang \(\mathbb{R}^2\).</p>
  <h4>Batas Cakupan</h4><p>Teori invarian aljabar seperti grup fundamental berada di cabang Topologi Aljabar (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konstruksi Buku 08 dengan studi homeomorfisma di Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua ruang yang sama-sama kompak, Hausdorff, dan terhubung pasti homeomorfik.</p>
  </details>

  <details>
  <summary><h3>B. Kelas kesetaraan konstruksi untuk kurva dan permukaan awal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kesetaraan baku antar-konstruksi berbeda yang menghasilkan objek geometris yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami pasangan identifikasi klasik seperti \(\mathbb{R}/\mathbb{Z} \cong [0,1]/(0 \sim 1) \cong S^1\) dan \(S^1 \times S^1 \cong I^2/{\sim_T}\).</p>
  <h4>Poin bahasan</h4><ul><li>Tiga wajah lingkaran \(S^1\): subruang \(\mathbb{R}^2\), kuotient \([0,1]\), dan kuotient \(\mathbb{R}/\mathbb{Z}\)</li><li>Dua wajah torus \(T^2\): produk \(S^1 \times S^1\) dan kuotient \(I^2/{\sim_T}\)</li><li>Dua wajah bola \(S^n\): subruang \(\mathbb{R}^{n+1}\) dan kuotient \(D^n/S^{n-1}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ekuivalensi konstruksi (multipresentations) bagi \(S^1, T^2, S^n\) (Lee, 2011; Munkres, 2000).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pilih satu representasi kanonik (misal subruang \(\mathbb{R}^k\)). (2) Susun peta kontinu surjektif dari tiap representasi kuotient ke representasi kanonik. (3) Terapkan sifat universal + Closed Map Lemma untuk memastikan keduanya homeomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus \(T^2\) dapat dibangun sebagai produk \(S^1 \times S^1\) (menguntungkan saat membuktikan Hausdorff dan metrisabilitas) atau sebagai kuotient \(I^2/{\sim_T}\) (menguntungkan saat membandingkannya dengan botol Klein). Latihan: jelaskan keunggulan masing-masing representasi ketika membuktikan bahwa torus bersifat terhubung lintasan.</p>
  <h4>Batas Cakupan</h4><p>Detail formal aksioma homeomorfisma dan penyematan berada di Buku 10 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pembaca untuk studi mendalam lingkaran di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa hanya satu konstruksi yang ‘benar’ dan representasi lainnya sekadar analogi informal.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali batasan metode klasifikasi elementer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan invarian elementer (kompak, terhubung, Hausdorff, titik potong) tidak lagi cukup untuk membedakan dua ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa diperlukan alat lanjut (seperti orientabilitas dan grup fundamental) untuk membedakan torus, botol Klein, dan \(\mathbb{R}P^2\).</p>
  <h4>Poin bahasan</h4><ul><li>Kasus sama sifat dasar: \(S^1 \times I\) (silinder) dan \(M\) (pita Möbius) sama-sama kompak, Hausdorff, terhubung</li><li>Pembeda masih bisa dilakukan lewat komponen batas (2 vs. 1), tetapi tidak berlaku untuk \(T^2\) vs. \(S^2\)!</li><li>Kebutuhan invarian aljabar (grup fundamental) untuk \(T^2 \not\cong S^2\) dan \(T^2 \not\cong K\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas invarian titik-himpunan (point-set invariants) pada permukaan tertutup (Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftar semua sifat titik-himpunan dari kedua ruang (\(T_2\), kompak, terhubung, lokal Euklides, batas). (2) Jika semuanya identik (seperti \(S^2\) dan \(T^2\)), nyatakan bahwa klasifikasi titik-himpunan sudah mentok. (3) Serahkan pembedaan lanjutan ke Buku 29 atau topologi aljabar.</p>
  <h4>Contoh &amp; latihan</h4><p>Baik bola \(S^2\) maupun torus \(T^2\) sama-sama kompak, Hausdorff, \(C_2\), terhubung lintasan, dan lokal homeomorfik dengan \(\mathbb{R}^2\) tanpa batas. Menariknya, menghapus satu titik pun tidak memutus keduanya! Jadi membedakan keduanya memerlukan alat lebih kuat di luar cakupan buku ini. Latihan: sebutkan mengapa silinder dan pita Möbius masih bisa dibedakan dengan alat buku ini (lewat subruang batasnya).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi permukaan tertutup kompak lewat karakteristik Euler berada di Buku 29 (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Menegaskan Batas Cakupan buku ini terhadap Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengklaim \(S^2 \not\cong T^2\) hanya dengan alasan ‘torus punya lubang’ tanpa definisi lubang yang ketat.</p>
  </details>

  <details>
  <summary><h3>D. Dokumentasi spesifikasi ruang konstruksi untuk buku lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Membuat format ringkas spesifikasi ruang agar hasil konstruksi Buku 08 siap dipakai pada Buku 09, 10, dan 29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum sebuah ruang konstruksi ke dalam kartu spesifikasi (asal, konstruksi, sifat terverifikasi, dan contoh peta).</p>
  <h4>Poin bahasan</h4><ul><li>Komponen kartu: Himpunan dasar, Ruang asal, Pemetaan kanonik, Basis/Terbuka, Sifat terbukti</li><li>Pencantuman rujukan bukti spesifik (bukan hanya ‘ya/tidak’)</li><li>Penanda keterbatasan atau sifat yang gagal</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Templat kartu spesifikasi ruang topologi terverifikasi (Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis notasi baku ruang dan asal konstruksinya. (2) Cantumkan formula himpunan terbuka atau relasi ekuivalensi. (3) Rangkum status sifat (\(T_2\), kompak, \(C_2\), terhubung) beserta status buktinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kartu spesifikasi untuk torus \(T^2\): asal \(S^1 \times S^1\) (produk) atau \(I^2/{\sim_T}\) (kuotient); sifat: kompak (Tychonoff/citra kontinu), Hausdorff (produk \(T_2\)), \(C_2\) (basis rasional produk), terhubung lintasan. Latihan: susun kartu spesifikasi lengkap untuk ruang proyektif real \(\mathbb{R}P^2\).</p>
  <h4>Batas Cakupan</h4><p>Kartu spesifikasi hanya mencakup sifat titik-himpunan dasar (Willard, 2004).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 08 ke Buku 09 (fungsi kontinu) dan Buku 10 (homeomorfisma).</p>
  <h4>Kesalahan umum</h4><p>Menulis ‘metrizable’ pada kartu spesifikasi ruang kuotient tanpa menyebut bukti atau penyematan.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan konseptual menuju fungsi kontinu dan homeomorfisma</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tepat materi mana yang langsung dilanjutkan ke Buku 09 dan Buku 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan prasyarat konstruksi dari Buku 08 yang akan digunakan saat mempelajari kekontinuan dan penyematan.</p>
  <h4>Poin bahasan</h4><ul><li>Kebutuhan Buku 09: kriteria kontinu pada subruang, produk, dan kuotient</li><li>Kebutuhan Buku 10: pemetaan homeomorfik, embedding ke \(\mathbb{R}^n\), dan topologi induks</li><li>Kebutuhan cabang Calculus Buku 15: topologi produk pada \(\mathbb{R}^n\) sebagai panggung kalkulus multivariabel</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta transisi antar-buku: Buku 08 \(\to\) Buku 09 \(\to\) Buku 10 \(\to\) Buku 29 (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau ulang sifat universal awal (subruang/produk) dan akhir (kuotient). (2) Catat bahwa Buku 09 memperdalam kontinuitas serta himpunan tertutup/batas umum. (3) Catat bahwa Buku 10 membuktikan penyematan dan homeomorfisma secara tuntas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika Buku 10 mendefinisikan embedding topologis \(f : X \to Y\) sebagai homeomorfisma onto citranya \(f(X)\) yang bertopologi subruang, seluruh definisi subruang (Bab 2) dan pemetaan kontinu (Bab 7/9) langsung menjadi prasyarat aktif. Latihan: tuliskan satu pertanyaan dari Bab 1–17 yang jawabannya paling bergantung pada definisi homeomorfisma di Buku 10.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas isi internal Buku 09, Buku 10, atau kalkulus multivariabel (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Menutup tema klasifikasi sebelum kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua topik permukaan dan kalkulus vektor berada dalam cakupan konstruksi titik-himpunan ini.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus lingkaran sebagai ruang kuotien</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan studi kasus tuntas tentang lingkaran \(S^1\) melalui tiga konstruksi berbeda—subruang \(\mathbb{R}^2\), kuotient \([0,1]/(0\sim 1)\), dan kuotient \(\mathbb{R}/\mathbb{Z}\)—lengkap dengan bukti homeomorfisma dan laporan terstruktur.</p>

  <details>
  <summary><h3>A. Membaca spesifikasi tiga model lingkaran S1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan data definisi dari model subruang \(S^1 \subset \mathbb{R}^2\), model kompak \([0,1]/(0\sim 1)\), dan model periodik \(\mathbb{R}/\mathbb{Z}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan himpunan dasar, topologi, dan pemetaan kanonik ketiga model lingkaran secara berdampingan.</p>
  <h4>Poin bahasan</h4><ul><li>Model 1 (Subruang): \(S^1 = \{(x,y) \in \mathbb{R}^2 : x^2+y^2=1\}\) dengan \(\mathcal{T}_{\mathrm{sub}}\)</li><li>Model 2 (Kuotient kompak): \(I/{\sim_0}\) dengan \(0 \sim_0 1\)</li><li>Model 3 (Kuotient periodik): \(\mathbb{R}/\mathbb{Z}\) dengan \(x \sim_{\mathbb{Z}} y \iff x - y \in \mathbb{Z}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga model lingkaran: \(S^1_{\mathrm{sub}},\, I/{\sim_0},\, \mathbb{R}/\mathbb{Z}\); peta \(e(t) = (\cos 2\pi t, \sin 2\pi t)\) (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan ruang asal dan jenis konstruksi tiap model. (2) Tuliskan bentuk lingkungan terbuka sekitar titik acuan \((1,0)\), \([0]\), dan \([0]_{\mathbb{Z}}\). (3) Catat sifat ruang asal (kompak vs. tak kompak).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model \(I/{\sim_0}\), lingkungan sekitar \([0]\) berupa \(q_0([0,\varepsilon) \cup (1-\varepsilon, 1])\). Pada model \(\mathbb{R}/\mathbb{Z}\), lingkungan sekitar \([0]_{\mathbb{Z}}\) berupa \(q_{\mathbb{Z}}(\bigcup_{n \in \mathbb{Z}} (n-\varepsilon, n+\varepsilon))\). Latihan: tuliskan prapeta terbuka di ketiga model yang berkorespondensi dengan busur terbuka kuadran pertama \(\{(\cos 2\pi t, \sin 2\pi t) : 0 &lt; t &lt; 1/4\}\).</p>
  <h4>Batas Cakupan</h4><p>Studi ini hanya mengkaji struktur topologi murni, bukan struktur grup Lie \(U(1)\) atau geometri kurvatur (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 2, 8, 9, dan 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengacaukan topologi \(\mathbb{R}/\mathbb{Z}\) dengan topologi \([0,1)\) yang tidak menyatukan ujungnya.</p>
  </details>

  <details>
  <summary><h3>B. Menganalisis dan membuktikan homeomorfisma I/~0 ≅ S1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langkah-demi-langkah bahwa peta turun \(\tilde{e}_0 : I/{\sim_0} \to S^1\) adalah homeomorfisma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan rantai bukti lengkap: terdefinisi baik, kontinu, bijektif, kompak, Hausdorff, homeomorfisma.</p>
  <h4>Poin bahasan</h4><ul><li>Verifikasi \(e_0(t) = (\cos 2\pi t, \sin 2\pi t)\) kontinu lewat sifat universal produk \(\mathbb{R}^2\) dan subruang \(S^1\)</li><li>Verifikasi \(e_0(0) = e_0(1)\) dan sifat bijektif \(\tilde{e}_0\)</li><li>Penerapan Closed Map Lemma (8.C) dari \(I/{\sim_0}\) kompak ke \(S^1\) Hausdorff</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta turun \(\tilde{e}_0 : I/{\sim_0} \to S^1\); Closed Map Lemma (Munkres, 2000; Lee, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Buktikan \(e_0 : [0,1] \to \mathbb{R}^2\) kontinu per koordinat lalu batasi kodomain ke subruang \(S^1\). (2) Cek bahwa \(e_0(s) = e_0(t) \iff s = t\) atau \(\{s,t\} = \{0,1\}\), sehingga \(\tilde{e}_0\) terdefinisi baik dan bijektif. (3) Gunakan sifat universal kuotient untuk kontinuitas \(\tilde{e}_0\), lalu simpulkan homeomorfisma karena \(I/{\sim_0}\) kompak dan \(S^1\) Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena \(\cos 2\pi t\) dan \(\sin 2\pi t\) keduanya kontinu pada \([0,1]\) dan memenuhi \(\cos^2 2\pi t + \sin^2 2\pi t = 1\), maka \(e_0\) kontinu ke \(S^1\). Untuk \(s, t \in [0,1]\), \(e_0(s)=e_0(t)\) terjadi tepat bila \(s - t \in \mathbb{Z}\), yaitu \(s = t\) atau \(\{s,t\} = \{0,1\}\). Latihan: buktikan secara eksplisit bahwa \(I/{\sim_0}\) kompak tanpa mengasumsikan homeomorfisma terlebih dulu.</p>
  <h4>Batas Cakupan</h4><p>Bukti ulang memakai metrik busur pada \(S^1\) menjadi latihan perbandingan di cabang Ruang Metrik (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Puncak pembuktian dari 7.A, 8.C, 9.A, dan 10.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bijeksi kontinu \(\tilde{e}_0\) otomatis homeomorfisma tanpa menyebut kekompakan \(I/{\sim_0}\) dan sifat Hausdorff \(S^1\).</p>
  </details>

  <details>
  <summary><h3>C. Menganalisis dan membuktikan homeomorfisma R/Z ≅ S1</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan homeomorfisma kedua tanpa bisa memakai kekompakan \(\mathbb{R}\) secara langsung pada domain awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan argumen pemetaan terbuka (8.C) dan sifat universal kuotient (9.A) untuk membuktikan \(\mathbb{R}/\mathbb{Z} \cong S^1\).</p>
  <h4>Poin bahasan</h4><ul><li>Bukti bahwa \(e : \mathbb{R} \to S^1\), \(e(t) = (\cos 2\pi t, \sin 2\pi t)\), adalah pemetaan terbuka</li><li>Konsekuensi: \(e\) adalah pemetaan kuotient (8.C)</li><li>Ketunggalan kuotient (9.B) langsung menghasilkan \(\mathbb{R}/\mathbb{Z} \cong S^1\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta eksponensial \(e : \mathbb{R} \to S^1\); teorema keunikan ruang kuotient (Lee, 2011; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil sebarang selang terbuka \((a,b) \subset \mathbb{R}\). (2) Jika \(b - a &gt; 1\), citranya seluruh \(S^1\) (terbuka). Jika \(b - a \le 1\), citranya adalah busur terbuka \(S^1 \setminus \{\text{busur tertutup}\}\). (3) Karena \(e\) surjektif kontinu dan terbuka, \(e\) kuotient dengan relasi serat \(x - y \in \mathbb{Z}\); pakai 9.B untuk menyimpulkan \(\mathbb{R}/\mathbb{Z} \cong S^1\).</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan mengapa domain \(\mathbb{R}\) yang tak kompak justru tetap mudah ditangani: alih-alih Closed Map Lemma, kita cukup menunjukkan \(e\) memetakan selang basis \((a,b)\) menjadi busur terbuka di \(S^1\), sehingga \(e\) adalah pemetaan terbuka. Latihan: gunakan fakta bahwa pembatasan \(e|_{[0,1]}\) adalah pemetaan kuotient dan sifat universal untuk menyusun bukti alternatif \(\mathbb{R}/\mathbb{Z} \cong I/{\sim_0}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat homomorfisma grup topologis \(\mathbb{R}/\mathbb{Z} \cong U(1)\) secara mendalam (Lee, 2011).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kekuatan komparatif metode peta terbuka (8.C) versus Closed Map Lemma (18.B).</p>
  <h4>Kesalahan umum</h4><p>Mencoba menerapkan Closed Map Lemma pada \(e : \mathbb{R} \to S^1\), padahal \(\mathbb{R}\) tidak kompak dan \(e\) tidak tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun perbandingan sintetik dan verifikasi kegagalan non-kuotient</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa \([0,1) \to S^1\) gagal menjadi homeomorfisma meski bijektif kontinu, serta menyusun laporan pembandingan ketiga model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan perbedaan esensial antara \([0,1)\), \(I/{\sim_0}\), dan \(\mathbb{R}/\mathbb{Z}\) dalam satu sintesis ringkas.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan 4 objek: \(S^1\), \(I/{\sim_0}\), \(\mathbb{R}/\mathbb{Z}\), dan \([0,1)\)</li><li>Demonstrasi gagalnya invers \(e|_{[0,1)}^{-1}\) kontinu di \((1,0)\)</li><li>Pola sintesis laporan: hipotesis, bukti, verifikasi sifat, dan contoh pembanding gagal</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta pembanding non-kuotient \(e|_{[0,1)} : [0,1) \to S^1\) (Munkres, 2000; Steen &amp; Seebach, 1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tabelkan keempat objek berdasarkan sifat kompak, Hausdorff, \(C_2\), dan keterhubungan. (2) Uji kontinuitas invers \(e|_{[0,1)}^{-1}\) di titik \((1,0)\) memakai barisan \(t_n = 1 - 1/n \to 1\). (3) Pastikan \(e(t_n) \to (1,0) = e(0)\), tetapi \(t_n \not\to 0\) di \([0,1)\).</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan \(z_n = (\cos(2\pi(1 - 1/n)), \sin(2\pi(1 - 1/n)))\) konvergen ke \((1,0)\) di \(S^1\), tetapi prapeta tunggalnya di \([0,1)\) adalah \(t_n = 1 - 1/n\), yang tidak konvergen ke \(0 = e|_{[0,1)}^{-1}(1,0)\). Maka \([0,1) \not\cong S^1\). Latihan: tulis satu paragraf laporan sintetik yang menjelaskan mengapa hilangnya satu titik ujung \(1\) merusak status pemetaan kuotient.</p>
  <h4>Batas Cakupan</h4><p>Topik ruang peliput universal \(\mathbb{R} \to S^1\) dilanjutkan pada cabang Topologi Aljabar (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung 8.B, 9.C, dan 18.B–18.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika sebuah peta surjektif dibatasi menjadi bijektif maka ia otomatis tetap menjadi pemetaan kuotient.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil penutupan kajian kasus dan kesimpulan buku</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan kesimpulan final seluruh konstruksi Buku 08 menggunakan contoh lingkaran sebagai benchmark terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum alur kerja lengkap—dari definisi awal/akhir, pembuktian pewarisan, hingga verifikasi homeomorfisma—dalam satu catatan penutup.</p>
  <h4>Poin bahasan</h4><ul><li>Checklist akhir penguasaan subruang, produk, dan kuotient</li><li>Ringkasan posisi ketiga model \(S^1\) terhadap kriteria validasi Bab 11 dan Bab 12</li><li>Peta bacaan lanjutan resmi (Munkres 2000, Willard 2004, Lee 2011, Steen &amp; Seebach 1995, Nogura 1976)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Portofolio penutup Buku 08 dan rujukan utama lintas bab (Munkres, 2000; Lee, 2011; Willard, 2004; Steen &amp; Seebach, 1995; Nogura, 1976).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan setiap konstruksi selalu menyebutkan himpunan asal, pemetaan kanonik, dan jenis topologi (awal/akhir). (2) Verifikasi sifat utama dengan bukti langsung atau contoh tandingan teruji. (3) Dokumentasikan batas cakupan sebelum berpindah ke Buku 09 (Fungsi Kontinu) dan Buku 10 (Homeomorfisma).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menuntaskan ketiga model \(S^1\), pembaca telah mempraktikkan seluruh perangkat buku ini: subruang (Model 1), sifat universal produk &amp; kuotient + Closed Map Lemma (Model 2), peta terbuka + ketunggalan kuotient (Model 3), serta deteksi kegagalan non-kuotient (\([0,1)\)). Latihan: rancang outline 1 halaman serupa untuk membuktikan kesetaraan dua model torus \(S^1 \times S^1\) dan \(I^2/{\sim_T}\) sebagai proyek mandiri penutup.</p>
  <h4>Batas Cakupan</h4><p>Materi lanjutan di luar konstruksi titik-himpunan diserahkan ke Buku 09, 10, 29, dan Calculus Buku 15 (Munkres, 2000).</p>
  <h4>Keterkaitan</h4><p>Penutup resmi seluruh rangkaian Bab 1–18 Blueprint Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan daftar asumsi (misal kompak atau lokal kompak Hausdorff) saat meringkas hasil sebuah konstruksi.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Lee, J. M. (2011). <em>Introduction to Topological Manifolds</em> (2nd ed., Graduate Texts in Mathematics, Vol. 202). Springer. https://sites.math.washington.edu/~lee/Books/ITM/</li>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall. ISBN 978-0-13-181629-9.</li>
  <li>Nogura, T. (1976). Tightness of compact Hausdorff space and normality of product spaces. <em>Journal of the Mathematical Society of Japan</em>, 28(2), 360–362.</li>
  <li>Steen, L. A., &amp; Seebach, J. A., Jr. (1995). <em>Counterexamples in Topology</em> (Reprint of 2nd ed., 1978). Dover Publications. ISBN 978-0-486-68735-3.</li>
  <li>Willard, S. (2004). <em>General Topology</em> (Reprint of 1970 ed.). Dover Publications. ISBN 978-0-486-43479-7.</li>
</ul>
