<h1>Konstruksi Ruang Baru: Subruang, Produk, dan Kuotient</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 13. Topologi | Rumpun 02. Ruang Topologi dan Konstruksi | Buku 08.</p>

<p><strong>Batas Cakupan:</strong> konstruksi topologi subruang (relatif, basis, transitivitas, sifat herediter), topologi produk berhingga dan tak berhingga (perbandingan topologi produk Tychonoff versus topologi kotak, basis/subbasis proyeksi, dan sifat universal produk), serta topologi kuotien (himpunan jenuh, peta terbuka/tertutup, sifat universal kuotien, dan contoh lingkaran, silinder, pita Möbius, torus, serta R/Q). Aksioma ruang topologi dasar dan contoh awal menjadi milik Buku 06–07; kriteria umum fungsi kontinu menjadi milik Buku 09; pembahasan penuh homeomorfisme dan penyematan menjadi milik Buku 10.</p>

<h2>Daftar Bab Buku 08</h2>
<ol>
  <li>Bab 1: Gagasan membangun ruang dari ruang lain</li>
  <li>Bab 2: Topologi subruang</li>
  <li>Bab 3: Sifat pewarisan subruang</li>
  <li>Bab 4: Topologi produk berhingga</li>
  <li>Bab 5: Basis produk</li>
  <li>Bab 6: Produk tak berhingga</li>
  <li>Bab 7: Sifat universal produk</li>
  <li>Bab 8: Topologi kuotient</li>
  <li>Bab 9: Sifat universal kuotient</li>
  <li>Bab 10: Contoh kuotient sederhana</li>
  <li>Bab 11: Tabel konstruksi dan sifatnya</li>
  <li>Bab 12: Kesalahan umum konstruksi</li>
  <li>Bab 13: Latihan subruang</li>
  <li>Bab 14: Latihan produk dan kuotient</li>
  <li>Bab 15: Soal cerita merekatkan tepi pita</li>
  <li>Bab 16: Menaksir hasil konstruksi</li>
  <li>Bab 17: Konstruksi dan klasifikasi</li>
  <li>Bab 18: Kajian kasus lingkaran sebagai ruang kuotien</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan membangun ruang dari ruang lain</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan tiga konstruksi utama untuk melahirkan ruang topologi baru dari ruang yang sudah dikenal.</p>
  <details>
  <summary><h3>A. Mengapa topologi memerlukan konstruksi terstruktur</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sebagian besar ruang penting dibentuk dari ruang sederhana seperti [0, 1] dan R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan peran subruang, produk, dan kuotien dalam membangun ruang kompleks.</p>
  <h4>Poin bahasan</h4>
  <p>Analogi memotong (subruang), mengalikan (produk), dan merekatkan (kuotien); efisiensi pewarisan sifat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga operasi dasar: A ⊆ X (subruang), ∏ X_α (produk), dan X/~ (kuotien).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi apakah ruang target diperoleh dengan membatasi himpunan titik, menggabungkan koordinat, atau menyatukan titik ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: silinder S^1 × [0, 1] dibangun dari produk lingkaran dan interval, sedangkan lingkaran S^1 dibangun sebagai kuotien [0, 1]/(0 ~ 1). Latihan: klasifikasikan torus T^2 dan interval (0, 1) ⊂ R ke dalam jenis konstruksi yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma topologi dasar dari nol (milik Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka seluruh rangkaian konstruksi pada Bab 2–10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membangun topologi dari awal menggunakan aksioma (T1)–(T3) padahal sifat universal sudah menjaminnya.</p>
  </details>
  <details>
  <summary><h3>B. Analogi memotong, menyusun, dan merekatkan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan intuisi geometris cepat untuk membedakan ketiga operasi konstruksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan tindakan geometris pada himpunan ke perubahan keluarga himpunan terbukanya.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang = mengiris terbuka dari induk; produk = membuat kotak terbuka; kuotien = mempertahankan himpunan yang prapetanya terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tiga peta kanonik: inklusi i: A ↪ X, proyeksi π_α: ∏ X_β → X_α, dan peta kuotien q: X → X/~.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati arah panah: inklusi dan proyeksi mengarah KELUAR dari ruang baru (topologi awal), sedangkan peta kuotien mengarah MASUK (topologi akhir).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada subruang A = [0, 1) ⊂ R, irisan (-1, 0,5) ∩ A = [0, 0,5) terbuka di A walaupun tidak terbuka di R. Latihan: sebutkan arah panah peta kanonik untuk produk X × Y dan kuotien X/~.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori kategori formal secara abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi panggung menuju sifat universal pada Bab 7 dan Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira arah panah peta kuotien sama dengan arah panah proyeksi produk.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip topologi terkasar versus terhalus</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua strategi optimasi yang mendasari konstruksi produk dan kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan topologi terkasar yang membuat peta keluar kontinu dari topologi terhalus yang membuat peta masuk kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang dan produk mengambil topologi terkasar (paling sedikit terbuka); kuotien mengambil topologi terhalus (paling banyak terbuka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_1 lebih kasar dari T_2 ⇔ T_1 ⊆ T_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah tujuan konstruksi adalah menjamin kontinuitas proyeksi/inklusi (pilih terkasar) atau kontinuitas peta proyeksi kuotien (pilih terhalus).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada produk R × R, topologi diskret juga membuat proyeksi kontinu, tetapi terlalu halus; topologi produk adalah yang terkasar yang masih menjaga kedua proyeksi kontinu. Latihan: periksa apakah topologi trivial pada X/~ selalu membuat q kontinu (ya, tetapi bukan yang terhalus!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kisi (lattice) seluruh topologi pada himpunan (Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan motivasi teoretis di balik definisi Bab 2, 4, dan 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar memilih 'terhalus' bagi produk dan 'terkasar' bagi kuotien.</p>
  </details>
  <details>
  <summary><h3>D. Daftar simbol baku dan peta konstruksi Buku 08</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan notasi agar seluruh bab konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan notasi T_A, T_{prod}, T_{box}, X/~, dan q secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang (A, T_A); produk (∏ X_α, T_{prod}); kotak (∏ X_α, T_{box}); kuotien (X/~, T_q).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p_α atau π_α untuk proyeksi koordinat; i: A → X untuk inklusi; q: X → X/~ untuk peta kuotien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan nama ruang induk beserta topologinya sebelum mendefinisikan ruang hasil konstruksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis S^1 = [0, 1]/~ lebih jelas bila ditulis lengkap dengan relasi 0 ~ 1 dan topologi baku pada [0, 1]. Latihan: tuliskan notasi peta proyeksi kedua pada R × S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas notasi homologi atau homotopi (Rumpun 06–07).</p>
  <h4>Keterkaitan</h4>
  <p>Standar notasi bagi Bab 2–18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'A terbuka' tanpa menegaskan apakah terbuka di subruang A atau di ruang induk X.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan Buku 08 terhadap Buku 09–10</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar Buku 08 tidak menyerobot materi kontinuitas umum dan homeomorfisme.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan konstruksi ruang baru (Buku 08) dari kriteria umum fungsi kontinu (Buku 09) dan homeomorfisme/penyematan (Buku 10).</p>
  <h4>Poin bahasan</h4>
  <p>Buku 08 memakai kontinuitas secukupnya untuk sifat universal; klasifikasi homeomorfisme mendalam ditangani di Buku 10.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet Rumpun 02: Buku 06–07 (definisi &amp; contoh) → Buku 08 (konstruksi) → Buku 09 (kontinu) → Buku 10 (homeomorfisme).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tahan pembuktian homeomorfisme kompleks antar ruang hasil konstruksi hingga Buku 10.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buku 08 membuktikan q: [0, 1] → [0, 1]/(0 ~ 1) memenuhi sifat universal kuotien; pembuktian formal bahwa hasilnya homeomorfik dengan S^1 ⊂ R^2 diselesaikan singkat di Bab 18. Latihan: kelompokkan topik 'topologi kotak', 'teorema pasta', dan 'embedding' ke Buku 08, 09, atau 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekompakan (Tychonoff) atau keterhubungan produk (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 menuju konstruksi pertama: topologi subruang pada Bab 2. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur pembahasan sifat universal kuotien dengan definisi lengkap penyematan topologis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Topologi subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan topologi terinduksi pada himpunan bagian A ⊆ X dan membedakan keterbukaan relatif dari keterbukaan mutlak.</p>
  <details>
  <summary><h3>A. Definisi formal topologi subruang T_A</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan keluarga himpunan terbuka pada A melalui irisan dengan anggota T_X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan dan memverifikasi bahwa T_A = {A ∩ U : U ∈ T_X} adalah topologi pada A.</p>
  <h4>Poin bahasan</h4>
  <p>Ketiga aksioma (T1)–(T3) pada T_A memakai sifat distributif irisan terhadap gabungan dan irisan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_A = {V ⊆ A : ∃ U ∈ T_X, V = A ∩ U}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek (T1): A ∩ ∅ = ∅, A ∩ X = A; cek (T2): ⋃(A ∩ U_α) = A ∩ (⋃ U_α); cek (T3): ⋂(A ∩ U_i) = A ∩ (⋂ U_i).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X = {a, b, c} dengan T_X = {∅, {a}, {a, b}, X}, subruang A = {b, c} memiliki T_A = {∅, {b}, {b, c}}. Latihan: tentukan T_A bagi A = {a, c} pada ruang yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi subruang terinduksi pada himpunan tak kosong dengan metrik khusus di luar perbandingan singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi seluruh sifat subruang pada Bab 3. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira T_A hanya memuat anggota T_X yang sudah menjadi himpunan bagian A.</p>
  </details>
  <details>
  <summary><h3>B. Terbuka relatif versus terbuka di ruang induk</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas bahwa 'terbuka di A' dapat gagal menjadi 'terbuka di X'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan kapan suatu himpunan terbuka relatif V ∈ T_A juga terbuka di ruang induk X.</p>
  <h4>Poin bahasan</h4>
  <p>Lemma transitivity: jika A terbuka di X dan V terbuka di A, maka V terbuka di X. Kondisi sama berlaku untuk himpunan tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ∈ T_X dan V ∈ T_A ⇒ V ∈ T_X (karena V = A ∩ U adalah irisan dua himpunan terbuka di X).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dulu apakah V = A ∩ U untuk suatu U ∈ T_X; baru periksa apakah A sendiri terbuka di X bila ingin menyimpulkan V ∈ T_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = [0, 1] ⊂ R, himpunan V = [0, 0,5) = A ∩ (-1, 0,5) terbuka di A, tetapi tidak terbuka di R karena A tidak terbuka di R. Sebaliknya, pada B = (0, 2) ⊂ R, setiap himpunan terbuka di B pasti terbuka di R. Latihan: uji apakah {1} terbuka di Z ⊂ R dan apakah {1} terbuka di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat komplemen penuh secara detail (Buku 02/06).</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kekeliruan paling umum pada latihan Bab 13. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'V terbuka' secara rancu tanpa menyebut ruang tempat keterbukaan itu berlaku.</p>
  </details>
  <details>
  <summary><h3>C. Himpunan tertutup pada subruang</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan karakterisasi F tertutup di A ⇔ F = A ∩ C untuk suatu C tertutup di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan komplemen relatif A \ (A ∩ U) = A ∩ (X \ U).</p>
  <h4>Poin bahasan</h4>
  <p>Hukum De Morgan dalam subruang; contoh tertutup relatif yang tak tertutup di X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F tertutup di A ⇔ ∃ C tertutup di X sehingga F = A ∩ C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil komplemen di A: F tertutup di A ⇔ A \ F terbuka di A ⇔ A \ F = A ∩ U ⇔ F = A ∩ (X \ U).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = (0, 1) ⊂ R, himpunan F = (0, 0,5] = A ∩ (-∞, 0,5] tertutup di A, namun tidak tertutup di R karena kehilangan titik 0. Latihan: nyatakan F = [0,5, 1) sebagai irisan A dengan himpunan tertutup di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat penutup cl_A(S) = A ∩ cl_X(S) secara panjang (dityinggung ringkas di Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.A dengan versi dual tertutup. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira F tertutup di A menuntut semua titik limitnya di X berada di F.</p>
  </details>
  <details>
  <summary><h3>D. Basis bagi topologi subruang</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa irisan anggota basis X dengan A membentuk basis bagi T_A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika B basis untuk T_X, maka B_A = {A ∩ U : U ∈ B} adalah basis untuk T_A.</p>
  <h4>Poin bahasan</h4>
  <p>Efisiensi membangun T_A tanpa mendaftarkan seluruh anggota T_X.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_A = {A ∩ U : U ∈ B} membangkitkan T_A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil V ∈ T_A dan x ∈ V; tulis V = A ∩ W dengan W ∈ T_X; pilih U ∈ B dengan x ∈ U ⊆ W; maka x ∈ A ∩ U ⊆ V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: basis interval terbuka (a, b) di R menghasilkan basis interval relatif (a, b) ∩ [0, 1] seperti [0, b), (a, b), dan (a, 1] pada [0, 1]. Latihan: tuliskan basis subruang bagi S^1 ⊂ R^2 memakai bola terbuka Euclid.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas basis lokal pada subruang.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan topologi subruang pada Bab 13. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang interval (a, b) yang hanya memotong sebagian [0, 1] saat menyusun basis B_A.</p>
  </details>
  <details>
  <summary><h3>E. Transitivitas subruang: (A)_B = A di X</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa mengambil subruang dari sebuah subruang sama dengan langsung mengambilnya dari ruang induk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika A ⊆ B ⊆ X, maka topologi subruang pada A dari (B, T_B) identik dengan T_A dari (X, T_X).</p>
  <h4>Poin bahasan</h4>
  <p>Bukti dua inklusi memakai sifat asosiatif irisan A ∩ (B ∩ U) = (A ∩ B) ∩ U = A ∩ U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ B ⊆ X ⇒ (T_B)_A = T_A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa himpunan terbuka di (T_B)_A berbentuk A ∩ V dengan V = B ∩ U; sederhanakan menjadi A ∩ U ∈ T_A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: topologi [0, 1] sebagai subruang dari [-2, 2] ⊂ R sama persis dengan topologi [0, 1] sebagai subruang langsung dari R. Latihan: uji transitivitas pada A = {c} ⊆ B = {b, c} ⊆ X = {a, b, c}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subruang bersarang tak hingga.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 2.A dengan sifat hierarkis subruang di Bab 3. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengambil subruang dua kali berpotensi menghasilkan lebih sedikit himpunan terbuka.</p>
  </details>
  <details>
  <summary><h3>F. Subruang dalam konteks ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kecocokan sempurna antara topologi subruang dan metrik terinduksi d|_{A×A}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan T_{d|_{A×A}} = (T_d)_A bagi sembarang subruang A ⊆ (X, d).</p>
  <h4>Poin bahasan</h4>
  <p>Identitas bola relatif B_{d_A}(a, r) = A ∩ B_d(a, r) untuk semua a ∈ A dan r > 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik (X, d): T_{d|_{A×A}} = (T_d)_A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Subbab 2.D pada basis bola terbuka B_d(x, r), atau buktikan tiap bola relatif adalah A ∩ B_d(a, r).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = [0, 1] ⊂ R, bola berpusat 0 berjari-jari 0,3 dalam metrik terbatas d_A tepat adalah [0, 0,3) = [0, 1] ∩ (-0,3, 0,3). Latihan: tuliskan bola relatif B(a, 1) pada subruang Q ⊂ R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang aksioma ruang metrik dari Buku 01.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan Cabang Ruang Metrik (Rumpun 01) dengan konstruksi subruang umum. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola relatif di (Q, d_2) berubah rumus jaraknya dibandingkan R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Sifat pewarisan subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan sifat topologis yang bersifat herediter (selalu diwariskan ke subruang) dari yang tidak.</p>
  <details>
  <summary><h3>A. Konsep sifat herediter pada ruang topologi</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan kapan suatu sifat topologis selalu bertahan saat berpindah ke sembarang subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat herediter penuh dari sifat yang hanya diwariskan ke subruang tertutup.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat P herediter jika X punya P ⇒ setiap A ⊆ X punya P; sifat herediter tertutup jika berlaku untuk A tertutup.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Herediter: Hausdorff (T_2), T_1, T_0, first-countable, second-countable, metrisabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk membuktikan P herediter, ambil A ⊆ X dan turunkan bukti P pada A dari irisan A ∩ U; untuk membantah, cukup satu contoh subruang gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sifat T_2 (Hausdorff) herediter karena bila x, y ∈ A dipisahkan U, V di X, maka A ∩ U dan A ∩ V memisahkannya di A. Latihan: berikan contoh ruang X dan subruang A untuk memeriksa apakah sifat keterhubungan diwariskan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat normalitas T_4 secara mendalam (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2 menuju tabel pewarisan Bab 11. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sifat baik suatu ruang otomatis menurun ke setiap himpunan bagiannya.</p>
  </details>
  <details>
  <summary><h3>B. Pewarisan aksioma pemisahan dasar (T_0, T_1, T_2)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara langsung mengapa sifat Hausdorff dan T_1 selalu diwariskan ke subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan bukti singkat bahwa subruang dari ruang Hausdorff pasti Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Irisan dua himpunan terbuka saling lepas tetap saling lepas: (A ∩ U) ∩ (A ∩ V) = A ∩ (U ∩ V) = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X Hausdorff ⇒ ∀ A ⊆ X, A Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x ≠ y ∈ A; karena x, y ∈ X pilih U, V ∈ T_X disjoin yang memuat x dan y; ambil A ∩ U dan A ∩ V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena R Hausdorff, maka Q, Z, [0, 1], dan himpunan Cantor seluruhnya pasti Hausdorff. Latihan: adaptasi bukti 3 baris ini untuk sifat T_1 (setiap singleton tertutup).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang reguler T_3 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan konsep subruang untuk memotong pekerjaan pembuktian. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu membuktikan ulang Hausdorff di Q atau [0, 1] dari awal menggunakan ε.</p>
  </details>
  <details>
  <summary><h3>C. Pewarisan basis terhitung (second-countable) dan metrisabilitas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa irisan basis terhitung dengan A tetap terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan sifat second-countable bersifat herediter.</p>
  <h4>Poin bahasan</h4>
  <p>Jika B terhitung membangkitkan T_X, maka B_A = {A ∩ U : U ∈ B} terhitung dan membangkitkan T_A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X second-countable ⇒ A second-countable; X metrisabel ⇒ A metrisabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fakta peta U ↦ A ∩ U bersifat surjektif dari B ke B_A sehingga |B_A| ≤ |B| ≤ ℵ_0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena R second-countable (basis interval berujung rasional), maka sembarang subruang A ⊆ R juga second-countable. Latihan: tuliskan basis terhitung bagi S^1 ⊂ R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat separabel (separabilitas TIDAK herediter pada topologi umum!).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Subbab 2.D dan Subbab 2.F. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan separabilitas selalu herediter (gagal pada bidang Sorgenfrey!).</p>
  </details>
  <details>
  <summary><h3>D. Sifat yang tidak herediter: keterbukaan, ketertutupan, dan kelengkapan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan contoh sederhana di mana sifat induk hilang pada subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh tandingan untuk keterbukaan, kekompakan, keterhubungan, dan kelengkapan.</p>
  <h4>Poin bahasan</h4>
  <p>R terhubung tetapi (-1, 0) ∪ (0, 1) tak terhubung; [0, 1] kompak tetapi (0, 1) tak kompak; R lengkap tetapi Q tak lengkap.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat yang gagal herediter: terhubung, kompak, lengkap, separabel.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah subruang A memotong ruang menjadi beberapa bagian atau membuang titik batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interval tertutup [0, 1] kompak, tetapi subruangnya (0, 1) kehilangan titik ujung sehingga tidak kompak. Latihan: berikan contoh subruang tak terhubung dari R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema kekompakan Heine–Borel (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan tabel sifat konstruksi pada Bab 11. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap subruang dari ruang lengkap atau kompak pasti lengkap atau kompak.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan interior relatif pada subruang</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas hubungan cl_A(S) = A ∩ cl_X(S).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung penutup relatif suatu himpunan S ⊆ A di dalam A versus di dalam X.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas cl_A(S) = A ∩ cl_X(S); ketidaksamaan int_A(S) ⊇ A ∩ int_X(S) (bisa ketat!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk S ⊆ A ⊆ X: cl_A(S) = A ∩ cl_X(S).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan A ∩ cl_X(S) tertutup di A dan memuat S; untuk arah balik gunakan F tertutup di A ⇒ F = A ∩ C.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = [0, 1) dan S = [0, 0,5) ⊂ A: cl_A(S) = [0, 0,5] dan cl_R(S) = [0, 0,5]. Namun untuk S = (0, 1) ⊂ [0, 1]: int_R(S) = (0, 1), sedangkan untuk S = [0, 0,5) di A = [0, 1], int_A(S) = [0, 0,5) ≠ (0, 0,5) = A ∩ int_R(S)! Latihan: hitung cl_Q((0, √2) ∩ Q).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat penutup secara panjang lebar (Buku 02).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 menuju konstruksi kedua: topologi produk pada Bab 4. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis int_A(S) = A ∩ int_X(S) sebagai kesamaan yang selalu berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Topologi produk berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun topologi pada produk Kartesius dua atau n ruang topologi X_1 × ... × X_n.</p>
  <details>
  <summary><h3>A. Definisi topologi produk pada X × Y</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kita menggunakan basis persegi terbuka U × V alih-alih sembarang himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan basis B = {U × V : U ∈ T_X, V ∈ T_Y} dan membuktikan (B1)–(B2).</p>
  <h4>Poin bahasan</h4>
  <p>Peran irisan (U_1 × V_1) ∩ (U_2 × V_2) = (U_1 ∩ U_2) × (V_1 ∩ V_2); mengapa gabungan U × V dibutuhkan (karena cakram bukan persegi tunggal!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi produk T_{X×Y} dibangkitkan oleh basis B = {U × V : U ∈ T_X, V ∈ T_Y}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek (B1): X × Y ∈ B; cek (B2): irisan dua kotak terbuka langsung berupa satu kotak terbuka lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R × R = R^2, cakram terbuka x^2 + y^2 < 1 bukan satu kotak U × V tunggal, tetapi merupakan gabungan tak hingga kotak terbuka sehingga tetap terbuka di topologi produk. Latihan: tentukan anggota T_{X×Y} untuk X = {0, 1} (Sierpiński) dan Y = {a, b} (indiskret).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas produk tak berhingga sampai Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka bagian produk setelah tuntasnya subruang (Bab 2–3). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap himpunan terbuka di X × Y wajib berbentuk tunggal U × V.</p>
  </details>
  <details>
  <summary><h3>B. Peta proyeksi π_1 dan π_2 yang kontinu dan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat paling penting dari peta proyeksi koordinat pada produk berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa π_1: X × Y → X dan π_2: X × Y → Y kontinu dan memetakan himpunan terbuka ke himpunan terbuka.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta π_1^{-1}(U) = U × Y terbuka; peta π_1(U × V) = U (bila V ≠ ∅) terbuka; kegagalan sifat peta tertutup (hyperbola xy = 1!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1(x, y) = x, π_2(x, y) = y; keduanya kontinu dan terbuka (open map), tetapi TIDAK selalu tertutup (closed map).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk kontinuitas: cek π_1^{-1}(U) = U × Y ∈ T_{X×Y}; untuk keterbukaan: tulis W = ⋃ U_α × V_α ⇒ π_1(W) = ⋃ U_α terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan tertutup H = {(x, y) ∈ R^2 : xy = 1} diproyeksikan oleh π_1 menjadi R \ {0}, yang TIDAK tertutup di R! Latihan: buktikan π_2(U × V) terbuka untuk semua kotak terbuka tak kosong.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proyeksi tepat (proper map) dari ruang kompak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan sifat universal produk pada Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena π_1 adalah peta terbuka, maka π_1 otomatis juga peta tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Irisan horizontal, vertikal, dan salinan ruang faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa setiap irisan garis horizontal X × {y_0} homeomorfik dengan X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi posisi ruang faktor X dan Y sebagai subruang tersemat di dalam X × Y.</p>
  <h4>Poin bahasan</h4>
  <p>Subruang X × {y_0} memiliki topologi identik dengan X; keterbukaan di dalam irisan versus di dalam X × Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y_0 ∈ Y tetap, himpunan terbuka relatif di X × {y_0} tepat berbentuk U × {y_0} dengan U ∈ T_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil irisan (X × {y_0}) ∩ (U × V) = U × {y_0} (bila y_0 ∈ V) atau ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sumbu-x = R × {0} bukan himpunan terbuka di R^2, tetapi topologi subruangnya sama persis dengan topologi baku R. Latihan: periksa apakah {0} × R terbuka di (Z × R) dengan Z diskret.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi lengkap penyematan (Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 (subruang) dengan Bab 4 (produk). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sumbu-x terbuka di R^2 karena ia menyerupai salinan garis riil R.</p>
  </details>
  <details>
  <summary><h3>D. Produk berhingga n ruang: X_1 × ... × X_n</h3></summary>
  <p><strong>Catatan:</strong> Memperluas definisi dari 2 faktor ke n faktor berhingga secara simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan basis kotak terbuka n-dimensi dan mengaitkannya dengan R^n.</p>
  <h4>Poin bahasan</h4>
  <p>Basis U_1 × U_2 × ... × U_n dengan U_i ∈ T_{X_i}; kesamaan T_{R^n} dengan topologi Euclid.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B = {U_1 × ... × U_n : U_i ∈ T_{X_i}} membangkitkan topologi produk pada ∏_{i=1}^n X_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek (B2) secara komponen per komponen; verifikasi kompatibilitas asosiatif (X × Y) × Z ≅ X × (Y × Z).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^3, kubus terbuka (a_1, b_1) × (a_2, b_2) × (a_3, b_3) merupakan bola terbuka d_∞ sekaligus anggota basis produk. Latihan: tuliskan syarat agar sebuah titik p = (x, y, z) berada di irisan dua balok terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus tak hingga (dibahas khusus di Bab 6).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terhadap topologi kotak di Bab 6. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira (X_1 × X_2) × X_3 memiliki jumlah himpunan terbuka yang berbeda dari X_1 × X_2 × X_3.</p>
  </details>
  <details>
  <summary><h3>E. Sifat pewarisan produk berhingga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum sifat yang bertahan saat mengambil produk berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa produk dua ruang Hausdorff pasti Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Pewarisan T_0, T_1, T_2, second-countable, dan metrisabilitas pada produk berhingga.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika X dan Y Hausdorff, maka X × Y Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil (x_1, y_1) ≠ (x_2, y_2); tanpa mengurangi keumuman x_1 ≠ x_2; pisahkan x_1, x_2 oleh U_1, U_2 disjoin di X; maka U_1 × Y dan U_2 × Y memisahkan kedua titik di X × Y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 = S^1 × S^1 dan silinder S^1 × [0, 1] otomatis Hausdorff karena S^1 dan [0, 1] Hausdorff. Latihan: buktikan jika X dan Y second-countable, maka X × Y second-countable.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pewarisan sifat normalitas (T_4 gagal pada produk Sorgenfrey!).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3 dan menyiapkan tabel Bab 11. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memisahkan (x_1, y_1) dan (x_2, y_2) dengan menuntut x_1 ≠ x_2 sekaligus y_1 ≠ y_2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Basis produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyederhanakan pembangunan topologi produk memakai basis masing-masing ruang faktor dan subbasis proyeksi.</p>
  <details>
  <summary><h3>A. Membangun basis produk dari basis ruang faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan tidak perlu mengambil semua U ∈ T_X dan V ∈ T_Y — cukup dari basis B_X dan B_Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika B_X basis T_X dan B_Y basis T_Y, maka {B_1 × B_2 : B_1 ∈ B_X, B_2 ∈ B_Y} basis bagi T_{X×Y}.</p>
  <h4>Poin bahasan</h4>
  <p>Pengurangan ukuran basis; contoh basis interval rasional × interval rasional di R^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_X basis T_X dan B_Y basis T_Y ⇒ B_X × B_Y = {B_1 × B_2} basis T_{X×Y}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil (x, y) ∈ W terbuka di X × Y; temukan U × V ⊆ W; temukan B_1 ⊆ U dan B_2 ⊆ V sehingga (x, y) ∈ B_1 × B_2 ⊆ W.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: persegi panjang terbuka berkoordinat sudut rasional membentuk basis terhitung di R^2. Latihan: tuliskan basis minimal bagi produk dua ruang diskret {0, 1} × {a, b}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas basis lokal tak terhitung.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 4.A dan langsung membuktikan sifat second-countable pada produk. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira irisan anggota B_X × B_Y selalu berupa anggota tunggal B_X × B_Y.</p>
  </details>
  <details>
  <summary><h3>B. Subbasis topologi produk dari prapeta proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan definisi produk ke bahasa subbasis yang siap diperluas ke produk tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan keluarga S = {π_1^{-1}(U) : U ∈ T_X} ∪ {π_2^{-1}(V) : V ∈ T_Y} adalah subbasis bagi T_{X×Y}.</p>
  <h4>Poin bahasan</h4>
  <p>Irisan dua anggota subbasis π_1^{-1}(U) ∩ π_2^{-1}(V) = U × V memulihkan basis kotak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>U × V = π_1^{-1}(U) ∩ π_2^{-1}(V).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil sebarang irisan berhingga dari pita vertikal (U × Y) dan pita horizontal (X × V) untuk membentuk kotak U × V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^2, pita vertikal (1, 2) × R dan pita horizontal R × (3, 5) beririsan menjadi persegi panjang (1, 2) × (3, 5). Latihan: gambarkan prapeta π_1^{-1}((0, 1)) dan π_2^{-1}((-1, 1)) di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang definisi umum subbasis dari Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan terpenting menuju topologi produk tak berhingga di Bab 6. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan subbasis S (pita-pita) dengan basis (persegi panjang).</p>
  </details>
  <details>
  <summary><h3>C. Uji ekuivalensi dua basis pada X × Y</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan basis persegi (d_∞) terhadap basis cakram (d_2) di R^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kedua basis membangkitkan topologi yang persis sama di R^2.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria saling muat dua basis B dan B'; penggunaan bola Euclid vs persegi produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T(B) = T(B') ⇔ setiap anggota B memuat anggota B' di sekitar tiap titiknya dan sebaliknya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar persegi kecil di dalam cakram dan cakram kecil di dalam persegi pada titik (x, y) sembarang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di sekitar (x, y), cakram B_2((x, y), r) memuat persegi (x - r/√2, x + r/√2) × (y - r/√2, y + r/√2), dan persegi memuat cakram. Latihan: uji apakah himpunan semua segitiga terbuka sama sisi membentuk basis topologi biasa R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrik non-standar di C[0, 1] (Buku 01).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.D ke Buku 01 (Rumpun 01). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua basis berbeda yang membangkitkan topologi sama harus mempunyai anggota yang beririsan persis.</p>
  </details>
  <details>
  <summary><h3>D. Diagonal Δ dan karakterisasi Hausdorff lewat produk</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hubungan elegan antara topologi X × X dan sifat Hausdorff dari X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa X Hausdorff ⇔ diagonal Δ = {(x, x) : x ∈ X} tertutup di X × X.</p>
  <h4>Poin bahasan</h4>
  <p>Komplemen (X × X) \ Δ berisi titik (x, y) dengan x ≠ y; kotak terbuka U × V di dalam komplemen tepat ekuivalen dengan U ∩ V = ∅.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Δ = {(x, x) : x ∈ X} tertutup di X × X ⇔ X adalah ruang Hausdorff (T_2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji (x, y) ∉ Δ ⇔ x ≠ y; kotak terbuka U × V memisahkan dari Δ ⇔ ∀ a ∈ U, b ∈ V berlaku a ≠ b ⇔ U ∩ V = ∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R^2, diagonal garis y = x tertutup sehingga R Hausdorff. Pada ruang trivial {a, b}, titik (a, b) tak punya kotak terbuka selain {a, b}^2 yang memuat (a, a) ∈ Δ. Latihan: uji keterbukaan komplemen diagonal pada ruang diskret {0, 1} × {0, 1}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ketunggalan limit barisan jaring (net).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi memikat dari basis produk pada aksioma separasi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira (x, y) ∈ U × V dengan U × V ∩ Δ = ∅ berbeda artinya dengan U ∩ V = ∅.</p>
  </details>
  <details>
  <summary><h3>E. Contoh basis produk tak baku: bidang Sorgenfrey R_ℓ × R_ℓ</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan salah satu contoh penyangkal terpenting dalam topologi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan basis kotak setengah terbuka [a, b) × [c, d) pada bidang Sorgenfrey.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa [a, b) × [c, d) lebih halus dari topologi biasa R^2; fakta bahwa diagonal terbalik {(x, -x)} berupa subruang diskret tak terhitung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis R_ℓ × R_ℓ: {[a, b) × [c, d) : a < b, c < d}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil titik (x, -x) pada garis anti-diagonal; potong dengan kotak [x, x + 1) × [-x, -x + 1); peroleh irisan tunggal {(x, -x)}!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk titik (1, -1), kotak [1, 2) × [-1, 0) hanya memuat tepat satu titik pada garis y = -x (yaitu (1, -1)). Latihan: periksa apakah bola Euclid terbuka B_2((0, 0), 1) terbuka pada bidang Sorgenfrey.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan kegagalan sifat normalitas bidang Sorgenfrey (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan contoh tandingan klasik topologi produk. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena R_ℓ normal, maka R_ℓ × R_ℓ pasti normal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Produk tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan topologi kotak (box topology) dari topologi produk (Tychonoff) pada hasil kali tak berhingga.</p>
  <details>
  <summary><h3>A. Definisi produk Kartesius tak berhingga ∏_{α∈J} X_α</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan anggota produk tak berhingga sebagai fungsi pemilihan koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan x ∈ ∏_{α∈J} X_α sebagai fungsi x: J → ⋃ X_α dengan x(α) ∈ X_α.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi tupel tak hingga R^ω = ∏_{n=1}^∞ R; peta proyeksi π_β(x) = x(β).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∏_{α ∈ J} X_α = {x: J → ⋃_{α ∈ J} X_α : ∀ α ∈ J, x(α) ∈ X_α}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis elemen sebagai barisan (x_1, x_2, ...) untuk indeks terhitung J = Z_{>0}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: barisan (1, 1/2, 1/3, ...) adalah satu titik tunggal di R^ω. Latihan: tuliskan nilai π_3(x) bagi barisan x_n = 2^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma pilihan (AC) secara mendalam (Cabang Logika/Teori Himpunan).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka Bab 6 setelah produk berhingga Bab 4–5. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap titik di R^ω hanya memiliki berhingga koordinat tak nol.</p>
  </details>
  <details>
  <summary><h3>B. Topologi kotak (box topology) versus topologi produk</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua cara berbeda membangun basis pada ∏_{α∈J} X_α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan syarat 'semua U_α terbuka' (kotak) dari syarat 'semua U_α terbuka, dan U_α = X_α kecuali berhingga indeks' (produk).</p>
  <h4>Poin bahasan</h4>
  <p>T_{prod} ⊆ T_{box}; pada J berhingga keduanya identik; pada J tak hingga T_{box} jauh lebih halus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis T_{prod}: {∏ U_α : U_α ∈ T_{X_α}, dan U_α ≠ X_α hanya untuk berhingga α}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa himpunan indeks pengecualian I = {α ∈ J : U_α ≠ X_α}; bila I berhingga maka masuk T_{prod}, bila tak hingga hanya masuk T_{box}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^ω, himpunan ∏_{n=1}^∞ (-1, 1) terbuka di topologi kotak, tetapi TIDAK terbuka di topologi produk karena ada tak hingga faktor (-1, 1) ≠ R! Latihan: periksa apakah (-1, 1) × (0, 2) × R × R × ... terbuka di topologi produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Tychonoff tentang kekompakan (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Inti konseptual Bab 6 dan salah satu pembedaan tersohor di Munkres §19. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'semua U_α terbuka' sebagai definisi topologi produk tak berhingga.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa topologi produk dipilih: kontinuitas fungsi f(t) = (t, t, ...)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh terkenal mengapa topologi kotak gagal menjaga kontinuitas pemetaan alami.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan fungsi diagonal f: R → R^ω, f(t) = (t, t, t, ...) kontinu di T_{prod} namun gagal kontinu di T_{box}.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta dari ∏_{n=1}^∞ (-1/n, 1/n) adalah ⋂ (-1/n, 1/n) = {0} yang tidak terbuka di R!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(t) = (t, t, t, ...) kontinu ke (R^ω, T_{prod}), TIDAK kontinu ke (R^ω, T_{box}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil kotak terbuka U = ∏_{n=1}^∞ (-1/n, 1/n) yang memuat f(0) = (0, 0, ...); hitung f^{-1}(U) = {0} ∉ T_R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena tidak ada ε > 0 sehingga (-ε, ε) ⊆ {0}, fungsi diagonal yang sangat sederhana ini patah pada topologi kotak! Latihan: cek f^{-1}(U) untuk U = (-1, 1) × (-1/2, 1/2) × R × R × ... pada topologi produk.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat konvergensi titik demi titik di ruang fungsi R^J.</p>
  <h4>Keterkaitan</h4>
  <p>Pembenaran utama bagi definisi T_{prod} dan sifat universal Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap topologi kotak lebih alami karena 'mirip produk berhingga'.</p>
  </details>
  <details>
  <summary><h3>D. Subbasis proyeksi untuk produk tak berhingga</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan definisi topologi produk sebagai topologi yang dibangkitkan oleh seluruh π_α^{-1}(U_α).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa irisan berhingga anggota S = {π_α^{-1}(U_α) : α ∈ J, U_α ∈ T_{X_α}} tepat menghasilkan basis T_{prod}.</p>
  <h4>Poin bahasan</h4>
  <p>Mengapa irisan berhingga otomatis memaksa U_α = X_α untuk hampir semua α kecuali berhingga indeks.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_{prod} = topologi yang dibangkitkan oleh subbasis S = ⋃_{α ∈ J} {π_α^{-1}(U_α) : U_α ∈ T_{X_α}}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil k anggota subbasis π_{α_1}^{-1}(U_1) ∩ ... ∩ π_{α_k}^{-1}(U_k); untuk β ∉ {α_1, ..., α_k}, koordinat β bebas di seluruh X_β.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: π_2^{-1}((0, 1)) ∩ π_5^{-1}((2, 3)) di R^ω membatasi hanya koordinat ke-2 dan ke-5, sedangkan semua koordinat lain tetap R. Latihan: tuliskan irisan 3 anggota subbasis untuk membatasi koordinat 1, 4, dan 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi filter konvergensi produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5.B langsung ke Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil irisan tak hingga anggota subbasis untuk membentuk basis (salah!).</p>
  </details>
  <details>
  <summary><h3>E. Pewarisan Hausdorff dan sifat awal pada ∏ X_α</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ruang Hausdorff selalu bertahan pada produk sebesar apa pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika setiap X_α Hausdorff, maka (∏ X_α, T_{prod}) Hausdorff.</p>
  <h4>Poin bahasan</h4>
  <p>Jika x ≠ y di ∏ X_α, ∃ satu koordinat β dengan x_β ≠ y_β; pisahkan dengan π_β^{-1}(U) dan π_β^{-1}(V).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>∀ α, X_α Hausdorff ⇒ ∏_{α ∈ J} X_α Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu saja indeks pemisah β; tidak perlu memisahkan semua koordinat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bahkan pada produk tak terhitung R^R, dua fungsi berbeda f ≠ g pasti berbeda di suatu titik t_0 ∈ R sehingga π_{t_0}^{-1}(U) dan π_{t_0}^{-1}(V) langsung memisahkannya. Latihan: cek apakah bukti yang sama juga berlaku bagi T_{box}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metrisabilitas produk tak berhingga (R^ω metrisabel, R^R tidak).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 menuju sifat universal produk Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memisahkan dua titik di produk tak berhingga butuh irisan tak hingga himpunan terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Sifat universal produk</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan kriteria utama untuk menguji kontinuitas fungsi f: Z → ∏ X_α ke dalam ruang produk.</p>
  <details>
  <summary><h3>A. Pernyataan Sifat Universal Produk</h3></summary>
  <p><strong>Catatan:</strong> Mengubah uji kontinuitas ke ruang produk menjadi uji kontinuitas tiap fungsi komponen f_α = π_α ∘ f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dan membuktikan f: Z → ∏ X_α kontinu ⇔ ∀ α ∈ J, f_α = π_α ∘ f: Z → X_α kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Arah (⇒) memakai komposisi fungsi kontinu; arah (⇐) memakai subbasis π_α^{-1}(U_α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu ⇔ ∀ α ∈ J, π_α ∘ f kontinu (berlaku untuk T_{prod}, GAGAL untuk T_{box}!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah (⇐): cek prapeta elemen subbasis f^{-1}(π_α^{-1}(U_α)) = (π_α ∘ f)^{-1}(U_α) = f_α^{-1}(U_α), yang terbuka karena f_α kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(t) = (cos t, sin t, t) dari R ke R^3 kontinu karena ketiga komponennya cos t, sin t, t kontinu di R. Latihan: gunakan sifat universal untuk menunjukkan f(t) = (t, t^2, t^3, ...) dari R ke (R^ω, T_{prod}) kontinu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas detail penuh kriteria umum kontinuitas subbasis (Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Puncak konseptual dari konstruksi produk Bab 4–6. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai sifat universal yang sama pada topologi kotak T_{box}.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi komponen dan makna f(z) = (f_1(z), f_2(z))</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas cara membangun fungsi kontinu bernilai pasangan koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonstruksi fungsi dari Z ke X × Y memakai dua fungsi kontinu f_1: Z → X dan f_2: Z → Y.</p>
  <h4>Poin bahasan</h4>
  <p>Ketunggalan peta produk f = (f_1, f_2) sehingga π_1 ∘ f = f_1 dan π_2 ∘ f = f_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan kontinu (f_1, f_2), terdapat tepat satu fungsi kontinu f: Z → X × Y dengan komponen f_1, f_2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa domain Z keduanya sama; gabungkan sebagai f(z) = (f_1(z), f_2(z)); terapkan Subbab 7.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemetaan grafik g(x) = (x, f(x)) dari R ke R^2 kontinu bila f: R → R kontinu, karena komponen pertama (id) dan kedua (f) kontinu. Latihan: uji kontinuitas kurva α(t) = (t, e^t) ke R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kekontinuan dari produk X × Y ke Z (berbeda!).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Subbab 7.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f: X × Y → Z kontinu jika hanya kontinu di masing-masing variabel x dan y secara terpisah (kontinuitas terpisah ≠ kontinuitas bersama!).</p>
  </details>
  <details>
  <summary><h3>C. Ketunggalan topologi produk dari sifat universal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sifat universal justru menentukan T_{prod} secara tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika T' adalah topologi lain pada P = ∏ X_α yang memenuhi sifat universal sama, maka T' = T_{prod}.</p>
  <h4>Poin bahasan</h4>
  <p>Uji identitas id: (P, T') → (P, T_{prod}) dan inversnya id: (P, T_{prod}) → (P, T').</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika T' memenuhi sifat universal produk, maka T' = T_{prod}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan sifat universal pada f = id untuk kedua arah; simpulkan kedua arah kontinu ⇒ T' = T_{prod}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: argumen dua baris dengan id membuktikan tidak ada dua topologi berbeda pada R × R yang sama-sama memenuhi sifat universal produk. Latihan: tuliskan kedua penerapan f = id secara eksplisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bahasa limit kategori formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara tuntas mengapa T_{prod} bersifat 'kanonik'. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik arah identitas sehingga hanya membuktikan satu inklusi T_{prod} ⊆ T'.</p>
  </details>
  <details>
  <summary><h3>D. Produk pemetaan f × g: X_1 × X_2 → Y_1 × Y_2</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan cara mengalikan dua fungsi kontinu secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika f: X_1 → Y_1 dan g: X_2 → Y_2 kontinu, maka (f × g)(x_1, x_2) = (f(x_1), g(x_2)) kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Komposisi komponen: π_1 ∘ (f × g) = f ∘ π_1 dan π_2 ∘ (f × g) = g ∘ π_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f, g kontinu ⇒ f × g kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Subbab 7.A: periksa kedua komponennya sebagai komposisi dua fungsi kontinu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = 2x dan g(y) = sin y memberi peta bidang (x, y) ↦ (2x, sin y) yang langsung terbukti kontinu tanpa ε-δ. Latihan: buktikan peta geser-peregangan (x, y) ↦ (x + 1, y^2) kontinu di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat homeomorfisme produk (Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Alat penting untuk konstruksi silinder dan torus di Bab 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan kontinuitas f × g dengan menulis (f × g)^{-1}(W) = f^{-1}(W_1) × g^{-1}(W_2) pada W yang bukan kotak.</p>
  </details>
  <details>
  <summary><h3>E. Contoh penyangkal: kontinuitas terpisah versus bersama</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah kaprah besar saat fungsi masuk (bukan keluar) dari ruang produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan f(x, y) = xy/(x^2 + y^2) (0 di (0, 0)) kontinu terhadap x saja dan y saja, namun tidak kontinu di (0, 0).</p>
  <h4>Poin bahasan</h4>
  <p>Kontras antara Z → X × Y (cukup cek komponen) versus X × Y → Z (tidak cukup cek satu variabel!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f(t, t) = 1/2 ≠ 0 = f(0, 0) untuk t ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan jalur y = x dan y = 0 untuk melihat perbedaan limit di titik asal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika y = 0 konstan, f(x, 0) = 0 kontinu; jika x = 0 konstan, f(0, y) = 0 kontinu; namun sepanjang y = x nilainya konstan 1/2! Latihan: periksa apakah fungsi yang sama kontinu di (1, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kalkulus multivariabel lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 sebelum beralih ke konstruksi ketiga: topologi kuotien pada Bab 8. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat universal produk pada domain X × Y seolah ia adalah kodomain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Topologi kuotient</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan topologi hasil perekat (identifikasi titik) menggunakan peta surjektif q: X → Y.</p>
  <details>
  <summary><h3>A. Definisi peta kuotien dan topologi kuotien</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat agar sebuah pemetaan surjektif menentukan topologi di kodomainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan definisi peta kuotien q: X → Y dan memverifikasi aksioma (T1)–(T3) bagi T_q.</p>
  <h4>Poin bahasan</h4>
  <p>q surjektif; U terbuka di Y ⇔ q^{-1}(U) terbuka di X; sifat T_q sebagai topologi terhalus agar q kontinu.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T_q = {U ⊆ Y : q^{-1}(U) ∈ T_X}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji (T1)–(T3) memakai fakta prapeta menjaga ∅, himpunan penuh, gabungan sembarang, dan irisan berhingga secara eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pemetaan q: [0, 1] → S^1, q(t) = (cos 2πt, sin 2πt) adalah peta kuotien; himpunan U ⊆ S^1 terbuka bila q^{-1}(U) terbuka di [0, 1]. Latihan: periksa apakah U = {(1, 0)} terbuka di T_q (tidak, sebab q^{-1}(U) = {0, 1} tidak terbuka di [0, 1]).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat universal penuh sampai Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka konstruksi ketiga setelah subruang (Bab 2) dan produk (Bab 4–7). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'U terbuka di Y ⇔ q(U) terbuka di X' (arah peta terbalik!).</p>
  </details>
  <details>
  <summary><h3>B. Himpunan jenuh (saturated set) terhadap q</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara visual himpunan mana di X yang 'tidak terpotong' oleh kelas ekuivalensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah sebuah himpunan V ⊆ X jenuh terhadap q (V = q^{-1}(q(V))).</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan V jenuh bila setiap kali memuat satu titik x, ia memuat seluruh kelas ekuivalensi q^{-1}(q(x)); hubungan V jenuh terbuka ⇔ q(V) terbuka di Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V ⊆ X jenuh terhadap q ⇔ V = q^{-1}(q(V)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil x ∈ V; periksa apakah semua x' dengan x' ~ x juga berada di V.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada q: [0, 1] → [0, 1]/(0 ~ 1), interval (0,2, 0,5) jenuh, sedangkan [0, 0,5) tidak jenuh karena memuat 0 tetapi tidak memuat 1. Latihan: periksa apakah [0, 0,2) ∪ (0,8, 1] jenuh dan terbuka di [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi serat umum bundel serat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat paling praktis untuk membayangkan himpunan terbuka di ruang kuotien. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [0, 0,2) di [0, 1] langsung terproyeksi menjadi himpunan terbuka di S^1.</p>
  </details>
  <details>
  <summary><h3>C. Himpunan tertutup pada ruang kuotien</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan karakterisasi dual: F tertutup di Y ⇔ q^{-1}(F) tertutup di X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan komplemen pada prapeta q^{-1}(Y \ F) = X \ q^{-1}(F).</p>
  <h4>Poin bahasan</h4>
  <p>Identitas prapeta menjaga komplemen; syarat praktis untuk menguji ketertutupan titik di Y.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>F tertutup di Y ⇔ q^{-1}(F) tertutup di X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan F tertutup ⇔ Y \ F terbuka ⇔ q^{-1}(Y \ F) = X \ q^{-1}(F) terbuka ⇔ q^{-1}(F) tertutup.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di S^1 = [0, 1]/(0 ~ 1), titik tunggal {(1, 0)} tertutup karena q^{-1}({(1, 0)}) = {0, 1} tertutup di [0, 1]. Latihan: uji apakah {x} tertutup di R/Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat normalitas ruang kuotien secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 8.A dengan kriteria tertutup. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa ketertutupan di ruang kuotien belum tentu menjamin sifat Hausdorff (lihat Bab 12!).</p>
  </details>
  <details>
  <summary><h3>D. Ruang kuotien X/~ dari relasi ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstruksi standar himpunan kelas ekuivalensi X/~ beserta peta proyeksi q(x) = [x].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun ruang kuotien R/Z atau [0, 1]/(0 ~ 1) dari relasi refleksif, simetris, transitif.</p>
  <h4>Poin bahasan</h4>
  <p>Partisi X menjadi kelas ekuivalensi [x]; peta surjektif alami q: X → X/~; topologi kuotien T_q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X/~ = {[x] : x ∈ X}, dengan q(x) = [x] dan U ∈ T_q ⇔ q^{-1}(U) ∈ T_X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan relasi ~; buktikan refleksif, simetris, transitif; tetapkan topologi kuotien pada X/~.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R dengan relasi x ~ y ⇔ x - y ∈ Z, setiap kelas ekuivalensi adalah himpunan x + Z. Latihan: tuliskan kelas ekuivalensi dari 0 dan 1/2 pada R/Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi grup topologis penuh (Rumpun 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan contoh-contoh kuotien populer pada Bab 10 dan Bab 18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendefinisikan relasi yang tidak transitif lalu menganggapnya langsung menghasilkan partisi X/~.</p>
  </details>
  <details>
  <summary><h3>E. Peta terbuka dan peta tertutup surjektif adalah peta kuotien</h3></summary>
  <p><strong>Catatan:</strong> Memberi syarat cukup yang sangat sering dipakai untuk mengenali peta kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika q: X → Y kontinu, surjektif, dan terbuka (atau tertutup), maka q adalah peta kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti dua baris: q^{-1}(U) terbuka ⇒ U = q(q^{-1}(U)) terbuka (karena q surjektif dan terbuka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q kontinu + surjektif + (terbuka atau tertutup) ⇒ q peta kuotien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk arah penting (q^{-1}(U) terbuka ⇒ U terbuka), gunakan surjektivitas q(q^{-1}(U)) = U lalu terapkan keterbukaan q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi π_1: X × Y → X kontinu, surjektif (jika Y ≠ ∅), dan terbuka, sehingga π_1 selalu merupakan peta kuotien! Latihan: gunakan versi tertutup untuk menguji q: [0, 1] → S^1 (karena [0, 1] kompak dan S^1 Hausdorff).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contoh peta kuotien yang bukan terbuka maupun tertutup (dicatat di Bab 12).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.B (proyeksi terbuka) dengan Bab 8.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap peta kuotien wajib berupa peta terbuka atau peta tertutup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sifat universal kuotient</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan cara menurunkan fungsi kontinu g: X/~ → Z dari fungsi kontinu f: X → Z yang konsisten terhadap relasi ~.</p>
  <details>
  <summary><h3>A. Pernyataan Sifat Universal Kuotien</h3></summary>
  <p><strong>Catatan:</strong> Mengubah uji kontinuitas fungsi dari ruang kuotien menjadi uji kontinuitas dari ruang asal X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika q: X → Y peta kuotien dan f: X → Z kontinu serta konstan pada tiap serat q^{-1}(y), maka ∃! g: Y → Z kontinu dengan g ∘ q = f.</p>
  <h4>Poin bahasan</h4>
  <p>Peran sifat 'konstan pada tiap serat' (respects equivalence relation) agar g terdefinisi baik; bukti kontinuitas g memakai definisi T_q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g([x]) = f(x) kontinu ⇔ f = g ∘ q kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa dua hal: (1) well-defined (x ~ x' ⇒ f(x) = f(x')); (2) kontinu di X (f kontinu). Maka untuk U ∈ T_Z, q^{-1}(g^{-1}(U)) = f^{-1}(U) ∈ T_X ⇒ g^{-1}(U) ∈ T_q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fungsi f(t) = (cos 2πt, sin 2πt) pada [0, 1] kontinu dan memenuhi f(0) = f(1) = (1, 0), sehingga otomatis turun menjadi fungsi kontinu g: [0, 1]/(0 ~ 1) → S^1. Latihan: uji apakah f(t) = t dapat turun menjadi fungsi kontinu pada [0, 1]/(0 ~ 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram komutatif kategori umum.</p>
  <h4>Keterkaitan</h4>
  <p>Dual langsung dari sifat universal produk Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa f(0) = f(1) sebelum menurunkan fungsi f ke ruang kuotien.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 'turun ke kuotien' (passing to the quotient)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum prosedur praktis 3 langkah mendefinisikan peta kontinu dari ruang hasil perekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan prosedur 3 langkah pada fungsi periodik f: R → Z yang turun ke R/Z.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat f(x + 1) = f(x) pada R; contoh f(x) = sin(2πx) dan g([x]) = sin(2πx).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f: R → Z turun kontinu ke R/Z ⇔ f kontinu dan periodik dengan periode 1 (f(x + 1) = f(x)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Definisikan f pada R; verifikasi kontinuitas f; verifikasi f(x + n) = f(x) ∀ n ∈ Z; terapkan Subbab 9.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = e^{2πix} memenuhi f(x + 1) = f(x) dan kontinu, sehingga turun menjadi bijeksi kontinu g: R/Z → S^1. Latihan: uji apakah f(x) = cos(πx) dapat turun menjadi fungsi pada R/Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema invers kompak-Hausdorff secara panjang (Buku 10 / Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi operasional Subbab 9.A pada ruang R/Z. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap periode 2 (seperti cos(πx)) sudah cukup untuk turun ke R/Z (gagal: cos(0) = 1 ≠ -1 = cos(π) = cos(1·π)!).</p>
  </details>
  <details>
  <summary><h3>C. Ketunggalan topologi kuotien</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sifat universal menentukan T_q secara tunggal pada Y.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika T' adalah topologi lain pada Y dengan sifat universal kuotien sama, maka T' = T_q.</p>
  <h4>Poin bahasan</h4>
  <p>Gunakan identitas id: (Y, T_q) → (Y, T') dan inversnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi kuotien T_q bersifat tunggal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji q: X → (Y, T') kontinu lalu turunkan id: (Y, T_q) → (Y, T'); tukar peran kedua topologi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tak mungkin ada dua topologi berbeda pada [0, 1]/(0 ~ 1) yang keduanya memenuhi sifat universal kuotien dari [0, 1]. Latihan: tuliskan bukti dua barisnya memakai g = id.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan kategori lokal.</p>
  <h4>Keterkaitan</h4>
  <p>Simetri langsung dari Subbab 7.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa satu arah sehingga gagal membuktikan kesamaan himpunan terbuka.</p>
  </details>
  <details>
  <summary><h3>D. Komposisi dua peta kuotien</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan sifat stabilitas peta kuotien di bawah komposisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan jika q_1: X → Y dan q_2: Y → Z keduanya peta kuotien, maka q_2 ∘ q_1: X → Z adalah peta kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Prapeta (q_2 ∘ q_1)^{-1}(U) = q_1^{-1}(q_2^{-1}(U)); rantai ekuivalensi dua langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q_1 dan q_2 peta kuotien ⇒ q_2 ∘ q_1 peta kuotien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>U ∈ T_Z ⇔ q_2^{-1}(U) ∈ T_Y ⇔ q_1^{-1}(q_2^{-1}(U)) ∈ T_X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: merekatkan tepi vertikal persegi [0, 1]^2 menjadi silinder, lalu merekatkan kedua tepi lingkarannya menjadi torus T^2 adalah komposisi dua peta kuotien yang sah. Latihan: periksa surjektivitas q_2 ∘ q_1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas peringatan bahwa hasil kali dua peta kuotien q_1 × q_2 belum tentu peta kuotien!</p>
  <h4>Keterkaitan</h4>
  <p>Membenarkan konstruksi perekat bertahap pada Bab 10 dan Bab 15. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat yang sama berlaku pada pembatasan peta kuotien ke subruang (gagal!).</p>
  </details>
  <details>
  <summary><h3>E. Peringatan pembatasan dan produk peta kuotien</h3></summary>
  <p><strong>Catatan:</strong> Menjaga kewaspadaan: tidak semua operasi menjaga sifat peta kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa pembatasan q|_A pada subruang A ⊆ X tidak selalu menjadi peta kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh klasik pada q: [0, 1] → S^1 dibatasi ke A = [0, 1): bijeksi kontinu, bukan homeomorfisme/kuotien!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q peta kuotien pada X tidak menjamin q|_A peta kuotien pada A ⊆ X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek prapeta pada A untuk mencari himpunan terbuka di A yang bayangannya gagal terbuka di q(A).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = [0, 1), q|_A adalah bijeksi kontinu ke S^1, dan [0, 0,5) terbuka di A tetapi bayangannya di S^1 tidak terbuka (karena titik (1, 0) kehilangan sisi dari arah 1^-!). Latihan: jelaskan mengapa q|_{[0, 1)} gagal menjadi peta terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contoh Whitehead untuk produk peta kuotien.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju katalog contoh kuotien Bab 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua subruang mewarisi sifat peta kuotien dari ruang induk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Contoh kuotient sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan katalog contoh perekat klasik dari garis dan persegi menjadi objek geometris terkenal.</p>
  <details>
  <summary><h3>A. Lingkaran S^1 dari [0, 1] dan dari R/Z</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan dua representasi kuotien terpenting dari lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan relasi 0 ~ 1 pada [0, 1] terhadap x - y ∈ Z pada R.</p>
  <h4>Poin bahasan</h4>
  <p>Peta q_1(t) = (cos 2πt, sin 2πt) pada [0, 1] dan q_2(x) = (cos 2πx, sin 2πx) pada R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 ≅ [0, 1]/(0 ~ 1) ≅ R/Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi titik batas 0 dan 1 (pada [0, 1]) atau kelipatan bulat (pada R); verifikasi prapeta terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan busur kecil yang memuat titik (1, 0) di S^1 memiliki prapeta berbentuk [0, ε) ∪ (1 - ε, 1] di [0, 1]. Latihan: tuliskan prapeta busur yang sama di R terhadap q_2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat grup pokok π_1(S^1) = Z (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Dasar bagi kajian kasus penuh Bab 18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira [0, 1]/(0 ~ 1) berbeda secara topologi dari R/Z karena [0, 1] kompak sementara R tidak.</p>
  </details>
  <details>
  <summary><h3>B. Silinder dan pita Möbius dari persegi [0, 1]^2</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana membalik satu arah perekat mengubah orientasi permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan relasi (0, y) ~ (1, y) (silinder) dari (0, y) ~ (1, 1 - y) (pita Möbius).</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi sejajar versus identifikasi terbalik pada dua tepi vertikal persegi [0, 1]^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Silinder: (0, y) ~ (1, y). Pita Möbius: (0, y) ~ (1, 1 - y) untuk semua y ∈ [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan pasangan titik sudut persegi: (0, 0) → (1, 0) pada silinder, sedangkan (0, 0) → (1, 1) pada Möbius.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pita Möbius, tepi bawah [0, 1] × {0} bersambung ke tepi atas [0, 1] × {1} sehingga hanya membentuk satu lingkaran batas, bukan dua! Latihan: telusuri jalur mulai dari (0, 0) sepanjang tepi pada silinder dan pita Möbius.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal non-orientabilitas Möbius (Rumpun 07).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8.D dengan soal cerita Bab 15. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menyamakan (0, 0) dengan (1, 0) pada pita Möbius.</p>
  </details>
  <details>
  <summary><h3>C. Torus T^2 dari persegi [0, 1]^2</h3></summary>
  <p><strong>Catatan:</strong> Membangun permukaan donat dengan merekatkan kedua pasang tepi berhadapan persegi secara sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan relasi ekuivalensi torus dan mengaitkannya dengan produk S^1 × S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi (0, y) ~ (1, y) dan (x, 0) ~ (x, 1); keempat sudut persegi melebur menjadi satu titik tunggal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>T^2 = [0, 1]^2 / ~ dengan (0, y) ~ (1, y) dan (x, 0) ~ (x, 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kelas ekuivalensi sudut: (0, 0) ~ (1, 0) ~ (1, 1) ~ (0, 1) (satu titik saja).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kelas titik (0, 0,5) beranggotakan {(0, 0,5), (1, 0,5)}, sedangkan (0,5, 0,5) berupa singleton. Latihan: daftarkan semua anggota kelas ekuivalensi dari (1, 0) dan (0,3, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas botol Klein atau bidang projektif RP^2 secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 4 (produk S^1 × S^1) dengan Bab 8 (kuotien). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keempat sudut persegi menghasilkan dua titik berbeda pada torus.</p>
  </details>
  <details>
  <summary><h3>D. Mengerutkan satu himpunan bagian: X/A</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan operasi menciutkan seluruh subruang A menjadi satu titik tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun sfera S^2 dari cakram D^2 dengan mengerutkan tepi lingkaran S^1 menjadi satu titik.</p>
  <h4>Poin bahasan</h4>
  <p>Relasi x ~ y ⇔ (x = y atau x, y ∈ A); contoh X = D^2, A = S^1 menghasilkan D^2/S^1 ≅ S^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X/A memiliki satu kelas istimewa [A] dan sisanya singleton {x} untuk x ∉ A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah A tertutup di X agar titik [A] menjadi tertutup di X/A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada [0, 1], mengerutkan A = {0, 1} menghasilkan [0, 1]/{0, 1} = S^1. Pada D^2, mengerutkan seluruh tepi S^1 menjadi satu titik kutub utara menghasilkan sfera S^2. Latihan: identifikasi hasil dari mengerutkan interval [0, 1/2] di dalam [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas CW-kompleks umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan fleksibilitas relasi ekuivalensi di luar perekat tepi. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa mengerutkan subruang tak tertutup (seperti (0, 1) ⊂ R) merusak sifat T_1!</p>
  </details>
  <details>
  <summary><h3>E. Contoh kuotien patologis: R/Q dan garis berujung dua</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan bahwa operasi kuotien dapat merusak sifat pemisahan (Hausdorff dan bahkan T_1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa R/Q memiliki topologi trivial (indiskret) {∅, R/Q}.</p>
  <h4>Poin bahasan</h4>
  <p>Karena Q padat di R, setiap himpunan terbuka tak kosong U ⊆ R pasti memotong Q dan semua translasinya q + U.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi kuotien pada R/Q adalah T_{trivial} = {∅, R/Q}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil U ≠ ∅ terbuka di R/Q; q^{-1}(U) terbuka tak kosong di R memuat suatu interval (a, b); karena x + Q padat di R untuk setiap x, maka q^{-1}(U) memotong semua kelas [x] ⇒ U = R/Q!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: walaupun R ruang metrik yang sangat baik (Hausdorff, normal, lengkap), kuotien R/Q menjadi topologi trivial yang bahkan gagal T_0! Latihan: uji apakah {0 + Q} tertutup di R/Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas garis dengan dua titik asal secara rinci (dicatat sebagai referensi).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebagai peringatan penting sebelum tabel sifat Bab 11. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap hasil kuotien dari ruang Hausdorff pasti tetap Hausdorff.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel konstruksi dan sifatnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun matriks pewarisan sifat topologis bagi ketiga konstruksi utama.</p>
  <details>
  <summary><h3>A. Matriks pewarisan T_0, T_1, T_2, dan second-countable</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara simetris pewarisan pada subruang, produk berhingga, produk tak hingga, dan kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca tabel status (Ya/Tidak) untuk tiap kombinasi sifat dan konstruksi.</p>
  <h4>Poin bahasan</h4>
  <p>T_0/T_1/T_2 diwariskan subruang dan semua produk, namun TIDAK oleh kuotien (contoh R/Q).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Second-countable: Ya (subruang), Ya (produk berhingga/terhitung), Tidak (produk tak terhitung), Tidak (kuotien).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan baris sifat dan kolom konstruksi sebelum mengklaim sifat bertahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika X dan Y Hausdorff, maka X × Y dan semua subruangnya Hausdorff, namun X/~ wajib diperiksa ulang (lihat R/Q). Latihan: tandai status pewarisan sifat T_1 pada kuotien R/Q.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat normalitas T_4 (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan utama dari Bab 3, 4, 6, dan 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat T_2 bertahan pada semua operasi konstruksi.</p>
  </details>
  <details>
  <summary><h3>B. Tabel peta kanonik dan arah panahnya</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan inklusi i, proyeksi π_α, dan peta kuotien q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat injektif/surjektif, terbuka/tertutup, dan tipe topologi (awal vs akhir).</p>
  <h4>Poin bahasan</h4>
  <p>Inklusi: injektif, awal; proyeksi: surjektif, terbuka, awal (belum tentu tertutup); kuotien: surjektif, akhir (belum tentu terbuka/tertutup).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>i: A ↪ X; π_α: ∏ X_β → X_α; q: X → X/~.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa arah panah untuk langsung mengingat apakah topologi dibuat terkasar (awal) atau terhalus (akhir).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: proyeksi π_1: R^2 → R selalu terbuka tetapi tidak tertutup (hiperbola xy = 1). Latihan: sebutkan sifat injektif/surjektif bagi ketiga peta kanonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas adjungsi kategori.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1.B, Bab 4.B, dan Bab 8.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar menganggap peta kuotien selalu terbuka seperti proyeksi.</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan topologi produk vs topologi kotak</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh perbedaan kritis antara T_{prod} dan T_{box} pada produk tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan definisi basis, inklusi, sifat universal, dan kontinuitas f(t) = (t, t, ...).</p>
  <h4>Poin bahasan</h4>
  <p>Untuk indeks berhingga keduanya sama; untuk indeks tak hingga T_{prod} ⊊ T_{box}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hanya T_{prod} yang memenuhi sifat universal produk dan menjaga f(t) = (t, t, ...) kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan selalu memeriksa apakah indeks J berhingga atau tak hingga sebelum menyamakan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di R^ω, ∏ (-1, 1) terbuka di T_{box} tetapi tidak di T_{prod}. Latihan: cek status terbuka bagi (-1, 1) × R × R × ... di kedua topologi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi uniform pada R^ω.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat Bab 6 dan Bab 7. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'topologi kotak dan topologi produk berbeda pada R^3' (salah, keduanya sama pada indeks berhingga!).</p>
  </details>
  <details>
  <summary><h3>D. Tabel identifikasi persegi [0, 1]^2 menjadi permukaan klasik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum relasi ekuivalensi tepi persegi untuk silinder, pita Möbius, dan torus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah titik sudut hasil identifikasi dan orientabilitas dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Silinder: (0, y)~(1, y); Möbius: (0, y)~(1, 1-y); Torus: (0, y)~(1, y) &amp; (x, 0)~(x, 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Banyak kelas sudut: silinder (2), Möbius (2), torus (1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri rantai ekuivalensi dimulai dari (0, 0) untuk menghitung jumlah kelas sudut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di silinder {(0,0),(1,0)} dan {(0,1),(1,1)} tetap dua kelas terpisah; di torus keempat sudut menyatu. Latihan: hitung banyak kelas sudut pada (0, y)~(1, 1-y) dan (x, 0)~(x, 1) (botol Klein).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi lengkap permukaan tertutup.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan visual bagi Bab 10 dan Bab 15. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung banyak kelas sudut pada pita Möbius.</p>
  </details>
  <details>
  <summary><h3>E. Daftar periksa cepat pemilihan konstruksi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan satu menit saat merancang ruang topologi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih subruang, produk, atau kuotien dari deskripsi masalah.</p>
  <h4>Poin bahasan</h4>
  <p>Potong = subruang; koordinat ganda = produk; rekatkan/identifikasi = kuotien.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gabungan dua langkah, jalankan berurutan (misal produk lalu kuotien, atau subruang lalu kuotien).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis ruang asal, tulis operasi tunggalnya, lalu cek sifat pewarisan dari tabel 11.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: membangun torus dari S^1 × S^1 (produk) atau dari [0, 1]^2/~ (kuotien). Latihan: tentukan urutan konstruksi untuk silinder S^1 × [0, 1] sebagai subruang dari R^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi pushout atau pullback umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju diagnosis kesalahan Bab 12. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba merekatkan dua titik berbeda dengan memakai operasi produk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan kekeliruan yang paling sering terjadi saat membangun subruang, produk, dan kuotien.</p>
  <details>
  <summary><h3>A. Mengira terbuka di subruang berarti terbuka di ruang induk</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah pakai keterbukaan relatif pada subruang tak terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi klaim keliru seperti '[0, 0,5) terbuka sehingga...' tanpa menyebut ruang [0, 1].</p>
  <h4>Poin bahasan</h4>
  <p>Keterbukaan bersifat relatif terhadap ruang; [0, 0,5) terbuka di [0, 1] namun bukan di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V terbuka di A ∧ A terbuka di X ⇒ V terbuka di X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tanyakan: 'apakah subruang A terbuka di X?' sebelum menaikkan status keterbukaan V ke X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: {0} terbuka di Z ⊂ R, tetapi tidak terbuka di R karena Z tidak terbuka di R. Latihan: periksa pernyataan 'karena (0, 1] terbuka di (0, 1], maka (0, 1] terbuka di R'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas himpunan klopen secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 2.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'terbuka' tanpa menyebut nama ruang topologinya.</p>
  </details>
  <details>
  <summary><h3>B. Menukar definisi topologi produk dengan topologi kotak pada R^ω</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kekeliruan paling terkenal pada produk tak berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki definisi salah 'U_n terbuka untuk semua n ⇒ ∏ U_n terbuka di T_{prod}'.</p>
  <h4>Poin bahasan</h4>
  <p>Kewajiban U_n = X_n kecuali berhingga banyak indeks n; contoh gagal f(t) = (t, t, ...).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada produk tak hingga, ∏ U_n terbuka di T_{prod} hanya bila U_n = X_n untuk hampir semua n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berapa indeks yang memiliki U_n ≠ X_n; bila tak hingga, tolak dari T_{prod}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan ∏_{n=1}^∞ (0, 1) tidak terbuka di (R^ω, T_{prod}), ia hanya terbuka di T_{box}. Latihan: periksa status terbuka bagi R × R × (-1, 1) × R × R × ... di T_{prod}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi uniform.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 6.B–6.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'semua faktor terbuka' pada produk tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Mengira proyeksi π_1 selalu peta tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membongkar anggapan keliru dari analogi bahwa π_1 adalah peta terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan contoh tandingan hiperbola xy = 1 di R^2.</p>
  <h4>Poin bahasan</h4>
  <p>H = {(x, y) : xy = 1} tertutup di R^2 tetapi π_1(H) = R \ {0} tidak tertutup di R.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1 adalah open map, BUKAN closed map secara umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sifat tertutup π_1 memakai himpunan tak terbatas seperti xy = 1 atau y = e^x.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: grafik G = {(x, y) : y = e^x} tertutup di R^2, namun proyeksi π_2(G) = (0, ∞) gagal tertutup di R! Latihan: cek apakah π_1(H) tertutup bila H = [0, 1] × [0, 1] (ya, karena kompak).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Tube Lemma (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 4.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan semua peta kontinu terbuka pasti juga peta tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Mengira U terbuka di X/~ bila q(V) terbuka atau V tak jenuh</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas arah prapeta q^{-1}(U) dan syarat himpunan jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi klaim keliru di [0, 1]/(0 ~ 1) memakai interval [0, 0,3).</p>
  <h4>Poin bahasan</h4>
  <p>U terbuka di Y ⇔ q^{-1}(U) terbuka di X (bukan q(V) terbuka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V = [0, 0,3) terbuka di [0, 1], tetapi q^{-1}(q(V)) = [0, 0,3) ∪ {1} tidak terbuka di [0, 1].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung kembali q^{-1}(q(V)) sebelum menyatakan bayangan V terbuka di ruang kuotien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik {1} yang ikut tertarik ke dalam q^{-1}(q([0, 0,3))) tidak punya lingkungan kiri (1 - ε, 1] di dalamnya sehingga gagal terbuka. Latihan: periksa q^{-1}(q((0,2, 0,8))) pada [0, 1]/(0 ~ 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas contoh peta kuotien non-terbuka non-tertutup secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8.A–8.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan titik lain yang setara (ekuivalen) saat mengambil bayangan q(V).</p>
  </details>
  <details>
  <summary><h3>E. Lupa memeriksa well-defined saat menurunkan fungsi ke kuotien</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pendefinisian peta f̃: X/~ → Z yang bergantung pada pilihan wakil kelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa syarat f(x) = f(y) untuk setiap pasangan x ~ y sebelum memakai sifat universal kuotien.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh gagal f(t) = t di [0, 1]/(0 ~ 1); contoh gagal f(x) = cos(πx) di R/Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat well-defined: x ~ y ⇒ f(x) = f(y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung pada pasangan titik yang direkatkan (seperti 0 dan 1, atau x dan x + 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(x) = x^2 kontinu di R tetapi f(0) = 0 ≠ 1 = f(1) sehingga mustahil turun menjadi fungsi pada R/Z. Latihan: uji apakah f(x) = |sin(πx)| dapat turun menjadi fungsi kontinu pada R/Z (ya!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelanjutan homotopi pada ruang kuotien.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju latihan Bab 13–14. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis 'g([x]) = f(x) kontinu karena f kontinu' tanpa mengecek kebebasan dari wakil kelas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan subruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan bertahap untuk menentukan T_A, keterbukaan relatif, dan pewarisan.</p>
  <details>
  <summary><h3>A. Latihan mendaftar topologi subruang pada himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Memperkuat ketangkasan menghitung irisan A ∩ U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan T_A secara lengkap bagi tiga subruang berbeda dari X = {a, b, c, d}.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung seluruh A ∩ U; buang duplikat; verifikasi (T1)–(T3) pada T_A.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk T_X = {∅, {a}, {a, b}, {c}, {a, c}, {a, b, c}, X} dan A = {b, c, d}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel dua kolom (U ∈ T_X, A ∩ U) lalu kumpulkan himpunan unik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = {b, c, d}, irisan {a, b} ∩ A = {b} dan {a, c} ∩ A = {c} sehingga {b, c} juga masuk T_A. Latihan: tentukan T_B lengkap bagi B = {b, d}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencacahan seluruh topologi mungkin pada 4 titik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuang irisan duplikat atau lupa mencantumkan ∅ dan A.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menguji terbuka relatif dan tertutup relatif di R</h3></summary>
  <p><strong>Catatan:</strong> Membedakan status relatif di [0, 1], (0, 2), dan [0, ∞) dari status di R.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan status terbuka/tertutup di A sekaligus di R bagi empat interval.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: [0, 0,5) di [0, 1]; (0,5, 1] di [0, 1]; (0, 0,5] di (0, 1); {0} di [0, 1].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji terbuka relatif: V = A ∩ U (U terbuka di R). Uji tertutup relatif: F = A ∩ C (C tertutup di R).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan secara eksplisit himpunan U atau C di R untuk membuktikan klaim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [0, 0,5) = [0, 1] ∩ (-1, 0,5) terbuka di [0, 1] tetapi tidak di R. Latihan: tentukan status terbuka dan tertutup bagi [0,5, 1] di dalam A = [0, 1] dan di dalam R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutup himpunan tak terbatas secara panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.B–2.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan klopen hanya ∅ dan A (padahal di A = [0, 1] ∪ [2, 3], [0, 1] klopen di A!).</p>
  </details>
  <details>
  <summary><h3>C. Latihan menulis basis subruang untuk S^1 dan garis miring</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan irisan basis induk dengan subruang geometris di R^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeskripsikan bentuk geometri anggota B_A bagi S^1 dan garis y = x di R^2.</p>
  <h4>Poin bahasan</h4>
  <p>Irisan bola terbuka R^2 dengan S^1 (busur terbuka); irisan persegi terbuka dengan garis y = x (segmen terbuka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>B_{S^1} = {S^1 ∩ B_2(p, r) : p ∈ R^2, r > 0}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk potongan ketika bola terbuka memotong kurva subruang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola terbuka R^2 berpusat pada S^1 yang berjari-jari kecil memotong S^1 menjadi satu busur terbuka. Latihan: deskripsikan bentuk irisan kotak (a, b) × (c, d) dengan garis y = x di R^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas atlas manifold 1-dimensi (Rumpun 08).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bola yang berpusat di luar S^1 tidak boleh dipakai dalam basis B_{S^1}.</p>
  </details>
  <details>
  <summary><h3>D. Latihan transitivitas subruang dan metrik terinduksi</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesamaan (T_B)_A = T_A dan T_{d_A} = (T_d)_A pada contoh konkret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan subruang [0, 1] ⊂ (-1, 2) ⊂ R dan Q ⊂ R memiliki topologi identik dari dua jalur.</p>
  <h4>Poin bahasan</h4>
  <p>Jalur langsung dari R versus jalur bertahap lewat (-1, 2); bola relatif di Q.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Q ∩ (a, b) membentuk basis terbuka baik bagi (T_R)_Q maupun bagi T_{d|_Q}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan basis yang dihasilkan kedua jalur dan tunjukkan identik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bola B_Q(0, 1) = {q ∈ Q : |q| < 1} = Q ∩ (-1, 1) langsung menyatukan kedua definisi. Latihan: uji apakah {1} terbuka di Z ⊂ Q ⊂ R melalui kedua jalur.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas subruang non-metrisabel.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 2.E–2.F. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan himpunan terbuka di Q dari himpunan terbuka di R.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pewarisan sifat dan penutup relatif cl_A(S)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung cl_A(S) dan menguji sifat herediter T_2 / second-countable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan cl_Q(S) untuk S = {q ∈ Q : q^2 < 2} dan memeriksa apakah S tertutup di Q.</p>
  <h4>Poin bahasan</h4>
  <p>S = (-√2, √2) ∩ Q = [-√2, √2] ∩ Q ⇒ cl_Q(S) = S (klopen di Q!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>cl_Q(S) = Q ∩ cl_R(S) = Q ∩ [-√2, √2] = (-√2, √2) ∩ Q = S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung penutup di R dahulu lalu iriskan dengan A untuk memperoleh cl_A(S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan S = {q ∈ Q : q^2 < 2} terbuka sekaligus tertutup di Q karena ±√2 ∉ Q! Latihan: hitung cl_{(0, 1)}((0, 0,5)) dan cl_R((0, 0,5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implikasi keterhubungan Q (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 3.A–3.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis cl_Q(S) = [-√2, √2] padahal ±√2 bukan anggota Q.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan produk dan kuotient</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembuktian kontinuitas memakai sifat universal produk serta identifikasi peta kuotien.</p>
  <details>
  <summary><h3>A. Latihan menggunakan sifat universal produk</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kontinuitas fungsi ke R^n dan R^ω tanpa ε-δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kontinuitas α(t) = (t, sin t, e^t) ke R^3 dan β(t) = (t/n)_{n≥1} ke (R^ω, T_{prod}).</p>
  <h4>Poin bahasan</h4>
  <p>Uji tiap komponen α_i(t) dan β_n(t); bandingkan β(t) pada T_{box}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>β(t) = (t, t/2, t/3, ...) kontinu ke T_{prod} karena setiap β_n(t) = t/n kontinu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan Bab 7.A: periksa setiap komponen secara terpisah pada domain R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada T_{box}, prapeta β^{-1}(∏ (-1/n^2, 1/n^2)) = ⋂ (-1/n, 1/n) = {0}, yang tidak terbuka di R, sehingga β gagal kontinu di T_{box}! Latihan: uji kontinuitas γ(t) = (t, 2t, 3t, ...) pada T_{prod} dan T_{box}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontinuitas ke ruang fungsi C[0, 1].</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 6.C dan Bab 7.A. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan jawaban untuk T_{prod} dari T_{box}.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menguji apakah peta surjektif adalah peta kuotien</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan uji definisi q^{-1}(U) dan syarat cukup terbuka/tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji q_1: R → R/Z dan proyeksi π_1: R^2 → R serta memeriksa q|_{[0, 1)}: [0, 1) → S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Peta terbuka surjektif ⇒ kuotien; contoh gagal pada pembatasan domain setengah terbuka.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1 kontinu, surjektif, terbuka ⇒ peta kuotien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek kontinuitas dan surjektivitas; lalu cek apakah terbuka/tertutup; jika tidak, uji definisi prapeta langsung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: q_1(x) = e^{2πix} dari R ke S^1 kontinu, surjektif, dan terbuka (peta setiap interval (a, b) adalah busur terbuka S^1), sehingga pasti peta kuotien. Latihan: uji apakah f: [0, 1] → [0, 2] dengan f(x) = x pada [0, 1] gagal surjektif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema pemetaan terbuka Banach.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 8.E dan Bab 9.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek 'kontinu dan surjektif' lalu langsung menyimpulkan peta kuotien (salah!).</p>
  </details>
  <details>
  <summary><h3>C. Latihan himpunan jenuh dan keterbukaan di [0, 1]/(0 ~ 1)</h3></summary>
  <p><strong>Catatan:</strong> Memperdalam intuisi visual mengenai himpunan terbuka di ruang kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan himpunan mana di [0, 1] yang jenuh dan terbuka terhadap relasi 0 ~ 1.</p>
  <h4>Poin bahasan</h4>
  <p>Uji empat himpunan: (0,1, 0,4); [0, 0,2); [0, 0,2) ∪ (0,8, 1]; {0, 1}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>V terbuka dan jenuh ⇔ q(V) terbuka di [0, 1]/(0 ~ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dua syarat terpisah: (1) apakah V terbuka di [0, 1]? (2) apakah 0 ∈ V ⇔ 1 ∈ V?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: [0, 0,2) ∪ (0,8, 1] terbuka di [0, 1] DAN memuat keduanya (0 dan 1), sehingga bayangannya terbuka di S^1. Latihan: tentukan himpunan mana dari keempat contoh di atas yang bayangannya tertutup di S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi terbuka pada botol Klein.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 8.B–8.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap {0, 1} terbuka karena bersifat jenuh.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menurunkan fungsi kontinu ke R/Z dan S^1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat universal kuotien pada fungsi trigonometri dan polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan fungsi mana yang turun kontinu ke R/Z dan mana yang gagal well-defined.</p>
  <h4>Poin bahasan</h4>
  <p>Uji f_1(x) = cos(2πx), f_2(x) = cos(πx), f_3(x) = |cos(πx)|, dan f_4(x) = x - ⌊x⌋.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>f turun kontinu ke R/Z ⇔ f kontinu dan f(x + 1) = f(x) ∀ x ∈ R.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kontinuitas di R (terutama di x ∈ Z!) dan periksa periodisitas periode 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f_4(x) = x - ⌊x⌋ memang periodik 1 (well-defined!), tetapi tidak kontinu di x ∈ Z sehingga turunannya di R/Z gagal kontinu. Latihan: uji f_1, f_2, dan f_3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan fungsi ke grup hasil bagi G/H.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 9.A–9.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Meloloskan f_4 karena periodik 1 tanpa memeriksa loncatan di bilangan bulat.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membuktikan R Hausdorff lewat diagonal Δ</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kembali basis produk R × R dengan aksioma separasi T_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan secara eksplisit kotak terbuka di sekitar (x, y) ∉ Δ yang tak menyentuh Δ.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk x ≠ y, pilih r = |x - y|/2 dan kotak (x - r, x + r) × (y - r, y + r).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(x - r, x + r) × (y - r, y + r) ∩ Δ = ∅.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan (t, t) berada di kotak; maka |t - x| < r dan |t - y| < r ⇒ |x - y| < 2r = |x - y| (kontradiksi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk (1, 5) ∉ Δ, r = 2 menghasilkan kotak terbuka (-1, 3) × (3, 7) yang seluruhnya bebas dari garis y = x. Latihan: terapkan konstruksi sama untuk (0, 2) ∉ Δ.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagonal pada ruang tak Hausdorff penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 5.D. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih r = |x - y| sehingga kotak tetap menyentuh titik tengah ((x+y)/2, (x+y)/2) ∈ Δ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita merekatkan tepi pita</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan konstruksi kuotien menjadi aktivitas konkret melipat dan merekatkan pita kertas.</p>
  <details>
  <summary><h3>A. Merekatkan dua ujung pita kertas: gelang versus pita Möbius</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan percobaan fisik pita kertas dengan rumus relasi ekuivalensi persegi [0, 1]^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah sisi dan jumlah lingkaran tepi setelah memutar ujung pita 0° versus 180°.</p>
  <h4>Poin bahasan</h4>
  <p>0° = silinder (2 tepi lingkaran, 2 muka); 180° = Möbius (1 tepi lingkaran, 1 muka).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Putaran 0°: (0, y) ~ (1, y); putaran 180°: (0, y) ~ (1, 1 - y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri garis tepi mulai dari (0, 0) ke (1, 0), lalu ikuti aturan identifikasi tepi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada pita Möbius, dari (0, 0) → (1, 0) ~ (0, 1) → (1, 1) ~ (0, 0) — seluruh tepi membentuk satu loop tertutup tunggal! Latihan: telusuri apa yang terjadi jika pita diputar 360° (dua kali setengah putaran).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat simpul tiga dimensi (teori knot) pita 360°.</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan Bab 10.B dalam percobaan geometris nyata. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira putaran 360° menghasilkan pita Möbius baru (secara intrinsik ia homeomorfik dengan silinder!).</p>
  </details>
  <details>
  <summary><h3>B. Memotong pita Möbius tepat di garis tengah y = 1/2</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan hasil tak terduga pemotongan subruang dari ruang kuotien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kombinatoris dari persegi [0, 1]^2 mengapa memotong y = 1/2 menghasilkan satu pita panjang tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Persegi terbelah menjadi [0, 1] × [0, 1/2] (A) dan [0, 1] × [1/2, 1] (B); identifikasi (1, y) ~ (0, 1 - y) menyambung ujung kanan A ke ujung kiri B!</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Memotong garis tengah pita Möbius tidak memutusnya menjadi dua pita terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label A (bawah) dan B (atas) pada diagram persegi; ikuti penyambungan ujung kanan A ke ujung kiri B dan kanan B ke kiri A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah dipotong di y = 1/2, panjang pita menjadi dua kali lipat dan membentuk satu loop utuh dengan dua setengah putaran (360°). Latihan: analisis dengan diagram persegi yang sama apa yang terjadi pada silinder bila dipotong di y = 1/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemotongan di garis y = 1/3.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih keterampilan membaca relasi kuotien tanpa hanya menebak. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menebak pita Möbius akan terbelah menjadi dua pita Möbius lebih kecil.</p>
  </details>
  <details>
  <summary><h3>C. Permainan papan melingkar (wrap-around) dan torus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan aturan 'keluar kanan masuk kiri, keluar atas masuk bawah' pada game dengan torus T^2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi karakter game (x mod 1, y mod 1) ke topologi kuotien R^2/Z^2 ≅ T^2.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi (x, y) ~ (x + 1, y) dan (x, y) ~ (x, y + 1); ketiadaan tepi sudut pada layar game torus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R^2/Z^2 ≅ [0, 1]^2 / ~ = T^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji jarak terpendek antara (0,05, 0,5) dan (0,95, 0,5) pada arena melingkar (hanya 0,1 melewati batas tepi!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karakter di (0,95, 0,5) bergerak ke kanan 0,1 satuan langsung muncul di (0,05, 0,5), sesuai kelas ekuivalensi yang sama di R^2/Z^2. Latihan: hitung posisi akhir karakter di (0,8, 0,9) setelah bergeser (+0,3, +0,2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengembangan perangkat lunak game.</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan Bab 10.C dalam konteks komputasi grafis/permainan. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira layar wrap-around berlubang atau terputus di tepi x = 0 dan x = 1.</p>
  </details>
  <details>
  <summary><h3>D. Menjahit lembaran untuk menutup balon (D^2/S^1 ≅ S^2)</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan pengerutan tepi melingkar menjadi satu titik kutub utara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan analogi tas serut (drawstring bag) untuk konstruksi D^2/S^1.</p>
  <h4>Poin bahasan</h4>
  <p>Tali serut menutup seluruh lingkaran tepi S^1 menjadi satu titik simpul; sisa cakram menggembung menjadi bola S^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>D^2/S^1 ≅ S^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan koordinat kutub (r, θ) pada cakram: r = 1 seluruhnya disamakan menjadi satu titik kutub utara.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: titik (0, 0) di pusat cakram menjadi kutub selatan, sedangkan seluruh tepi r = 1 berkumpul di kutub utara. Latihan: sebutkan lokasi titik ekuator S^2 pada cakram D^2 (r = 1/2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuktian formal menggunakan fungsi proyeksi stereografis.</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan Bab 10.D secara visual. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira mengerutkan tepi cakram menghasilkan kerucut runcing yang berbeda secara topologi dari S^2.</p>
  </details>
  <details>
  <summary><h3>E. Merancang soal cerita konstruksi gabungan</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pembaca memadukan dua operasi (subruang + kuotien atau produk + kuotien).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun satu soal identifikasi singkat beserta penulisan formal ruang asal dan relasi ekuivalensinya.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur soal: benda awal → aturan tempel/potong → ruang hasil + satu uji keanggotaan kelas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komposisi sah: [0, 1] × [0, 1] (produk) lalu ~ (kuotien) menghasilkan silinder/Möbius/torus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan ruang asal, tulis rumus relasi ~, dan minta pembaca menguji dua titik apakah berada di kelas sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal membandingkan titik (0, 0,2) dan (1, 0,8) pada silinder (beda kelas) versus pita Möbius (kelas sama!). Latihan: rancang soal serupa memakai titik (0, 0,3) dan (1, 0,7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas soal kompetisi tingkat olimpiade topologi aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 menuju taksiran hasil konstruksi Bab 16. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis soal tanpa menegaskan orientasi panah identifikasi tepi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir hasil konstruksi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi untuk menebak sifat ruang hasil konstruksi sebelum menulis bukti formal.</p>
  <details>
  <summary><h3>A. Menaksir ukuran keluarga terbuka pada subruang dan produk</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan batas bawah/atas banyaknya himpunan terbuka pada ruang hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bahwa |T_A| ≤ |T_X| pada subruang dan memperkirakan pertumbuhan |T_{X×Y}|.</p>
  <h4>Poin bahasan</h4>
  <p>Peta surjektif U ↦ A ∩ U menjamin |T_A| ≤ |T_X|; pada produk dua ruang diskret |X × Y| = mn ⇒ |T_{X×Y}| = 2^{mn}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Subruang: |T_A| ≤ |T_X|. Produk diskret: |T_{X×Y}| = 2^{|X|·|Y|}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji contoh ekstrem diskret dan indiskret untuk melihat batas ukuran topologi hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk dua ruang diskret beranggota 2 dan 3, ruang produknya beranggota 6 dengan 2^6 = 64 himpunan terbuka! Latihan: hitung |T_A| jika |T_X| = 4 dan A = {a} singleton.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencacahan eksak jumlah semua topologi pada n titik.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih intuisi kuantitatif terhadap konstruksi Bab 2 dan 4. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira |T_{X×Y}| = |T_X| · |T_Y| (hanya menghitung kotak tunggal, lupa menggabungkannya!).</p>
  </details>
  <details>
  <summary><h3>B. Menaksir kapan kuotien tetap Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri cepat apakah sebuah relasi ekuivalensi berisiko merusak T_2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa ketertutupan kelas ekuivalensi sebagai syarat perlu T_1 pada X/~.</p>
  <h4>Poin bahasan</h4>
  <p>Bila ada satu kelas [x] yang tidak tertutup di X (seperti Q di R), maka X/~ langsung gagal T_1 dan T_2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>X/~ bersifat T_1 ⇔ setiap kelas ekuivalensi [x] tertutup di X.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah uji cepat: periksa dulu apakah seluruh kelas ekuivalensi [x] tertutup di X sebelum menyelidiki T_2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R/Z, tiap kelas x + Z tertutup di R (lulus T_1, bahkan T_2); pada R/Q, kelas Q tidak tertutup di R sehingga langsung gagal T_1 dan T_2! Latihan: uji ketertutupan kelas pada R/~ dengan relasi x ~ y bila x, y ∈ (0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria lengkap grafik relasi tertutup di X × X.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8.C dan Bab 10.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua kelas tertutup otomatis menjamin Hausdorff (gagal pada garis dengan dua titik asal!).</p>
  </details>
  <details>
  <summary><h3>C. Menaksir perbedaan T_{prod} versus T_{box} pada barisan titik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan seberapa banyak himpunan terbuka tambahan yang muncul di T_{box}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kualitatif mengapa hampir semua kotak 'sempit di semua koordinat' gagal masuk T_{prod}.</p>
  <h4>Poin bahasan</h4>
  <p>Pada R^ω, setiap anggota basis T_{prod} hanya membatasi berhingga koordinat (sisanya = R).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Anggota basis T_{prod} memuat ruang bagian ber-kodimensi hingga yang terbentang bebas di sisa koordinat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lihat koordinat ke-1000: jika masih terbatas pada (-1, 1) terus sampai ∞, himpunan itu pasti di luar T_{prod}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan barisan terbatas ℓ^∞ tidak terbuka di (R^ω, T_{prod}), bahkan tidak memuat satu pun bola basis T_{prod}! Latihan: periksa apakah {(x_n) ∈ R^ω : |x_n| < 1 untuk n ≤ 100} terbuka di T_{prod}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kelengkapan ruang ℓ^∞ (Buku 04).</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 6.B. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayangkan himpunan terbuka di R^ω sebagai 'bola sangat kecil di setiap koordinat'.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir dimensi intuitif produk dan kuotien</h3></summary>
  <p><strong>Catatan:</strong> Membangun intuisi dimensi dari penjumlahan dimensi produk versus pengurangan oleh identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menaksir dimensi intuitif S^1 × [0, 1], S^1 × S^1, dan D^2/S^1.</p>
  <h4>Poin bahasan</h4>
  <p>dim(X × Y) ≈ dim X + dim Y; perekat tepi berdimensi lebih rendah tidak menurunkan dimensi interior.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>S^1 (1D) × [0, 1] (1D) → silinder (2D); S^1 × S^1 → torus (2D); [0, 1]^2/~ → 2D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan dimensi faktor pada produk; periksa apakah kuotien hanya merekatkan batas atau seluruh arah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: torus T^2 = S^1 × S^1 berdimensi 1 + 1 = 2; sedangkan R/Z berdimensi 1 karena hanya merekatkan titik terpisah. Latihan: taksir dimensi intuitif dari S^1 × S^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori dimensi Lebesgue atau Hausdorff secara formal.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu visualisasi cepat sebelum pembuktian formal. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira merekatkan tepi persegi menurunkan dimensi dari 2D ke 1D.</p>
  </details>
  <details>
  <summary><h3>E. Strategi membaca diagram perekat dalam 3 detik</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kebiasaan membaca panah tepi pada poligon identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali silinder, pita Möbius, dan torus dari simbol panah pada tepi persegi.</p>
  <h4>Poin bahasan</h4>
  <p>Tanda panah tunggal dan ganda; searah versus berlawanan arah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Panah searah pada satu pasang tepi = silinder; berlawanan arah = Möbius; dua pasang searah = torus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti arah kedua panah berpasangan secara serentak untuk memastikan titik mana menempel ke titik mana.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: jika panah tepi kiri mengarah ke atas dan tepi kanan mengarah ke bawah, maka bagian bawah kiri menempel ke bagian atas kanan ⇒ pita Möbius. Latihan: sketsa panah persegi untuk torus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas poligon bersisi ≥ 6 (permukaan genus ≥ 2).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 menuju sintesis teoretis Bab 17. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan arah panah dan hanya mencocokkan jenis tanda (tunggal/ganda).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Konstruksi dan klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan subruang, produk, dan kuotien sebagai bahasa klasifikasi dan pengantar ke Buku 09–10.</p>
  <details>
  <summary><h3>A. Sifat universal sebagai bahasa definisi modern</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesatuan pola di balik produk (panah keluar) dan kuotien (panah masuk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan diagram sifat universal produk dan kuotien berdampingan.</p>
  <h4>Poin bahasan</h4>
  <p>Produk: ∀ f_α: Z → X_α ∃! f: Z → ∏ X_α; Kuotien: ∀ f: X → Z konsisten ∃! g: X/~ → Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua dual: topologi awal (produk/subruang) versus topologi akhir (kuotien).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan apakah peta uji mengarah ke dalam ruang konstruksi atau keluar darinya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memahami sifat universal memotong bukti kontinuitas kurva ke T^2 menjadi dua baris dan bukti turunnya e^{2πix} ke R/Z menjadi dua baris. Latihan: tulis satu kalimat perbedaan arah panah antara kedua sifat universal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas bahasa adjungsi teori kategori.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 7 dan Bab 9. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan syarat 'ada tunggal' pada kedua diagram.</p>
  </details>
  <details>
  <summary><h3>B. Menghubungkan T^2 = S^1 × S^1 dengan [0, 1]^2/~</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana konstruksi berbeda dapat melahirkan ruang yang sama secara topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun bijeksi kontinu g: [0, 1]^2/~ → S^1 × S^1 memakai sifat universal kuotien dan produk.</p>
  <h4>Poin bahasan</h4>
  <p>Peta f(x, y) = (q(x), q(y)) dengan q(t) = (cos 2πt, sin 2πt); uji well-defined pada kedua pasangan tepi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>g([x, y]) = ((cos 2πx, sin 2πx), (cos 2πy, sin 2πy)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan sifat universal produk untuk memastikan f kontinu; uji konsistensi pada tepi persegi; gunakan sifat universal kuotien untuk menurunkan g.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(0, y) = ((1, 0), q(y)) = f(1, y) dan f(x, 0) = (q(x), (1, 0)) = f(x, 1), sehingga f turun menjadi bijeksi kontinu g. Latihan: periksa apakah g bersifat injektif di interior (0, 1)^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan penuh teorema invers kompak-Hausdorff (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Puncak kolaborasi Bab 7, 9, dan 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa g adalah bijeksi sebelum mengklaim kesamaan himpunan.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa urutan konstruksi bisa saling ditukar atau tidak</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapan dua operasi konstruksi saling komutatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis perbedaan antara mengambil subruang lalu produk (A × B) versus subruang dari X × Y.</p>
  <h4>Poin bahasan</h4>
  <p>Selalu berlaku: T_A × T_B = T_{A×B} (subruang dan produk saling komutatif!). Sebaliknya, subruang dan kuotien TIDAK selalu komutatif.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X, B ⊆ Y ⇒ (T_A × T_B) = (T_{X×Y})_{A×B}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji langsung pada basis: (A ∩ U) × (B ∩ V) = (A × B) ∩ (U × V).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu baris identitas (A ∩ U) × (B ∩ V) = (A × B) ∩ (U × V) membuktikan produk dan subruang selalu komutatif. Latihan: hubungkan ketidak-komutatifan subruang &amp; kuotien dengan contoh [0, 1) → S^1 (Subbab 9.E).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat komutatif colimit/limit umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2, 4, dan 9.E secara struktural. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membatasi peta kuotien ke subruang selalu tetap menghasilkan peta kuotien.</p>
  </details>
  <details>
  <summary><h3>D. Peran konstruksi dalam membangun manifold dan ruang proyeksi</h3></summary>
  <p><strong>Catatan:</strong> Memberi pandangan ke depan mengapa subruang, produk, dan kuotien menjadi batu bata topologi lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyebutkan contoh ruang lanjut yang dibangun dari ketiga operasi buku ini.</p>
  <h4>Poin bahasan</h4>
  <p>Silinder, torus, pita Möbius, RP^n = S^n/(x ~ -x), dan himpunan Cantor {0, 1}^ω.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>RP^n = S^n / (x ~ -x) (kuotien antipodal); Cantor ≅ {0, 1}^ω (produk terhitung ruang diskret 2 titik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi operasi tunggal atau ganda di balik tiap contoh ruang klasik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan Cantor yang tampak rumit di R ternyata secara topologis hanya produk tak hingga {0, 1}^ω dari ruang diskret dua titik! Latihan: sebutkan dua operasi yang membangun S^1 × RP^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi atlas manifold terdiferensialkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan materi ini menuju Rumpun 07–08. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ruang seperti torus atau Cantor membutuhkan aksioma topologi khusus.</p>
  </details>
  <details>
  <summary><h3>E. Transisi menuju Buku 09 (Fungsi Kontinu)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan bekal pembaca sebelum melangkah ke pendalaman fungsi kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum 4 modal utama dari Buku 08 untuk Buku 09.</p>
  <h4>Poin bahasan</h4>
  <p>Modal: peta inklusi, proyeksi produk, peta kuotien, dan dua sifat universal (produk &amp; kuotien).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet Rumpun 02: Buku 08 (konstruksi) → Buku 09 (kriteria &amp; sifat fungsi kontinu).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembaca menguasai arah prapeta pada T_A, T_{prod}, dan T_q sebelum mempelajari teorema pasta (pasting lemma).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Buku 09, teorema universal produk dan kuotien akan langsung diperluas dengan kriteria basis, subbasis, penutup, dan pembatasan kontinu. Latihan: tuliskan syarat kontinuitas dari masing-masing tiga peta kanonik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas isi rinci bab-bab Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 menuju kajian kasus penutup Bab 18. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke Buku 09 tanpa memahami beda prapeta U ∈ T_q dengan bayangan q(V).</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus lingkaran sebagai ruang kuotien</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perangkat Buku 08 pada satu kajian kasus utuh: pembuktian S^1 ≅ [0, 1]/(0 ~ 1).</p>
  <details>
  <summary><h3>A. Membangun relasi ekuivalensi dan peta q: [0, 1] → S^1</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan dua ruang asal ([0, 1] dan S^1 ⊂ R^2) dengan topologi subruang masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi formal q(t) = (cos 2πt, sin 2πt) dan memverifikasi kontinuitas serta surjektivitasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Topologi subruang pada [0, 1] ⊂ R dan S^1 ⊂ R^2; verifikasi dua komponen kontinu memakai sifat universal produk.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q: [0, 1] → S^1, q(t) = (cos 2πt, sin 2πt); q(0) = q(1) = (1, 0).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan Bab 7.A (cos 2πt dan sin 2πt kontinu di R) lalu batasi domain ke [0, 1] dan kodomain ke subruang S^1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tiap titik (x, y) ∈ S^1 berkorespondensi dengan sudut θ ∈ [0, 2π), sehingga t = θ/(2π) ∈ [0, 1) memberi q(t) = (x, y) (surjektif!). Latihan: tentukan semua t ∈ [0, 1] dengan q(t) = (0, -1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat homologi H_1(S^1) = Z.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 2 (subruang), Bab 7 (produk), dan Bab 8 (kuotien). Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa q benar-benar kontinu ke subruang S^1 (bukan hanya ke R^2).</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi q sebagai peta kuotien</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa topologi S^1 dari R^2 cocok persis dengan topologi kuotien T_q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan q: [0, 1] → S^1 adalah peta kuotien menggunakan sifat tertutup (atau langsung lewat prapeta).</p>
  <h4>Poin bahasan</h4>
  <p>Karena [0, 1] kompak dan S^1 Hausdorff, setiap himpunan tertutup F ⊆ [0, 1] menghasilkan q(F) kompak, hence tertutup di S^1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>q kontinu + surjektif + tertutup ⇒ q adalah peta kuotien (Subbab 8.E).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alternatif langsung tanpa kekompakan: tunjukkan setiap busur terbuka di S^1 memiliki prapeta terbuka di [0, 1] dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: himpunan tertutup F = [0, 0,25] dipetakan menjadi busur kuadran pertama yang tertutup di S^1. Latihan: periksa apakah bayangan (0, 0,5) terbuka di S^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema kompak-Hausdorff dari nol (Rumpun 03).</p>
  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung Subbab 8.E. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mengklaim q adalah peta terbuka di [0, 1] (gagal pada [0, 0,2)!).</p>
  </details>
  <details>
  <summary><h3>C. Menurunkan bijeksi kontinu g: [0, 1]/(0 ~ 1) → S^1</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat universal kuotien secara utuh pada q.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan g([t]) = q(t) terdefinisi baik, bijektif, dan memiliki invers kontinu.</p>
  <h4>Poin bahasan</h4>
  <p>Uji t ~ t' ⇔ t = t' atau {t, t'} = {0, 1} ⇔ q(t) = q(t'); bukti g adalah homeomorfisme (peta kuotien bijektif = homeomorfisme!).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika q: X → Y peta kuotien dan ~ adalah relasi serat q, maka g: X/~ → Y adalah homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi U terbuka di Y ⇔ q^{-1}(U) terbuka di X ⇔ p^{-1}(g^{-1}(U)) terbuka di X ⇔ g^{-1}(U) terbuka di X/~.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dengan satu rantai ekuivalensi 3 langkah di atas, terbukti bahwa [0, 1]/(0 ~ 1) dan S^1 ⊂ R^2 benar-benar identik secara topologi! Latihan: identifikasi tepat di langkah mana argumen berubah bila [0, 1] diganti [0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat unik homeomorfisme lain selain g.</p>
  <h4>Keterkaitan</h4>
  <p>Puncak dari Bab 8, 9, dan 10. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bijeksi kontinu g saja sudah cukup membuktikan homeomorfisme tanpa mengecek keterbukaan g(V) atau kekontinuan g^{-1}.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan dengan representasi R/Z → S^1</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesamaan penuh antara [0, 1]/(0 ~ 1) dan R/Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan peta q_2: R → S^1 (terbuka) terhadap q: [0, 1] → S^1 (tertutup).</p>
  <h4>Poin bahasan</h4>
  <p>q_2 adalah peta terbuka surjektif kontinu (covering map lokal) sekaligus peta kuotien; q adalah peta tertutup surjektif kontinu sekaligus peta kuotien.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>R/Z ≅ S^1 ≅ [0, 1]/(0 ~ 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat kelebihan tiap model: [0, 1]/(0 ~ 1) kompak dan mudah digambar; R/Z bersifat grup topologis aditif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: interval (0, 0,5) dipetakan terbuka oleh kedua peta, tetapi [0, 0,5] dipetakan tertutup oleh q dan [0, 0,5) gagal terbuka oleh q. Latihan: jelaskan mengapa q_2: R → S^1 bersifat peta terbuka tetapi bukan peta tertutup.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat covering space p: R → S^1 secara penuh (Rumpun 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 10.A dan Subbab 18.C. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka q_2: R → S^1 adalah peta tertutup seperti q: [0, 1] → S^1 (salah: H = {n + 1/(n+2)} tertutup di R tapi bayangannya tak tertutup di S^1!).</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi menyeluruh Buku 08 dan kesiapan ke Buku 09</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 08 dengan rangkuman capaian dan checklist kesiapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memastikan pembaca sanggup membangun ruang baru dan memakai dua sifat universal tanpa salah arah.</p>
  <h4>Poin bahasan</h4>
  <p>Checklist: T_A, T_{prod} vs T_{box}, sifat universal produk, T_q, himpunan jenuh, sifat universal kuotien, dan S^1 = [0, 1]/(0 ~ 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estafet selesai: Buku 08 tuntas → siap melangkah ke Buku 09 (Fungsi Kontinu: Kriteria dan Sifat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan uji diri: buktikan T_q memenuhi (T1)–(T3), jelaskan mengapa R/Q trivial, dan buktikan S^1 ≅ [0, 1]/(0 ~ 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bila seluruh 3 uji diri dapat dituliskan bersih dari ingatan, seluruh fondasi konstruksi Rumpun 02 sudah mantap. Latihan: tuliskan satu paragraf perbandingan antara topologi awal (produk/subruang) dan topologi akhir (kuotien).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang daftar bab Buku 09.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan seluruh Buku 08 secara utuh. Sumber: Munkres, J. R. (2000), Topology (Ed. 2), Bab 2 §22.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melanjutkan ke Buku 09 tanpa memahami syarat well-defined dan himpunan jenuh.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Munkres, J. R. (2000). <em>Topology</em> (Edisi ke-2). Upper Saddle River, NJ: Prentice Hall. (Bab 2 §15–16, §18–19, §22).</li>
  <li>Willard, S. (1970). <em>General Topology</em>. Reading, MA: Addison-Wesley. (Bab 3 *New Spaces from Old*).</li>
</ul>
