<h1>Permukaan Terkompak: Presentasi Poligonal dan Klasifikasi</h1>
<h2>Daftar Bab Buku 29</h2>
<p><strong>Batas Cakupan:</strong> presentasi poligonal permukaan, jumlah-hubung, orientabilitas, dan teorema klasifikasi permukaan kompak; rumus Euler pada poliedron elementer menjadi milik cabang Geometri Buku 16, dan ukuran kelengkungan permukaan menjadi milik cabang Geometri Buku 22.</p>
<details>
<summary><h2>Bab 1: Gagasan permukaan</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan definisi topologis permukaan kompak sebagai 2-manifold Hausdorff terhitung kedua.</p>
  <details>
  <summary><h3>A. Ruang yang di sekitar tiap titik mirip cakram</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Ruang yang di sekitar tiap titik mirip cakram pada gagasan permukaan: Sifat lokal homeomorfik ke cakram terbuka R^2 untuk setiap titik pada permukaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi sifat lokal homeomorfik ke cakram terbuka r^2 untuk setiap titik pada permukaan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Sifat lokal homeomorfik ke cakram terbuka R^2 untuk setiap titik pada permukaan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan (2-manifold) M: ruang Hausdorff, basis terhitung kedua, tiap x ∈ M punya lingkungan terbuka U ≅ R^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) uji sifat Hausdorff; (2) pastikan setiap titik punya peta lokal φ: U → R^2 homeomorfisme.</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang R^2, bola S^2, dan torus T^2 adalah permukaan; gabungan dua cakram yang menempel di satu titik bukan permukaan karena titik tempel tidak punya lingkungan ≅ R^2. Latihan: Apakah kerucut ganda (dua kerucut bertemu di puncak) permukaan? Kunci: bukan, puncak memutus keterhubungan lokal saat dihapus.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas 2-manifold tanpa batas di bab ini; permukaan berbatas dibahas pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: ruang Hausdorff dan homeomorfisme (cabang Topologi awal). Membuka Bab 2 (contoh permukaan).</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap objek di R^3 otomatis merupakan permukaan tanpa memeriksa titik singular.</p>
  </details>
  <details>
  <summary><h3>B. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Contoh kasus pada gagasan permukaan: Pengenalan visual dan topologis contoh permukaan dan non-permukaan di R^3</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pengenalan visual dan topologis contoh permukaan dan non-permukaan di r^3 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pengenalan visual dan topologis contoh permukaan dan non-permukaan di R^3 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>S^2 = {x ∈ R^3 : ‖x‖ = 1}; T^2 = S^1 × S^1; S^1 × R (silinder tak kompak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kekompakan: tertutup dan terbatas di R^3 (Heine-Borel) sebelum mengklasifikasi sebagai permukaan kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola S^2 kompak dan terhubung; silinder S^1 × R adalah permukaan tetapi tidak kompak. Latihan: Sebutkan 1 perbedaan topologis antara S^2 dan S^1 × R. Kunci: S^2 kompak sedangkan S^1 × R tidak kompak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ukuran kelengkungan Gaussian (milik cabang Geometri Buku 22).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan definisi Subbab 1A dan menjadi dasar Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan permukaan terhubung tanpa batas dengan permukaan berbatas seperti tabung tertutup.</p>
  </details>
  <details>
  <summary><h3>C. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Memeriksa hasil pada gagasan permukaan: Verifikasi dua aksioma tambahan (Hausdorff dan terhitung kedua) pada contoh permukaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi dua aksioma tambahan (hausdorff dan terhitung kedua) pada contoh permukaan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi dua aksioma tambahan (Hausdorff dan terhitung kedua) pada contoh permukaan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Aksioma Hausdorff memisahkan titik berbeda; basis terhitung kedua menjamin sifat metrisabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek subruang R^3 otomatis mewarisi sifat Hausdorff dan basis terhitung kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena S^2 dan T^2 tertanam sebagai subruang R^3, keduanya otomatis Hausdorff dan terhitung kedua. Latihan: Apakah lingkungan terbuka lokal saja sudah cukup tanpa Hausdorff? Kunci: tidak, garis dengan dua titik asal bersifat lokal R tetapi tidak Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi ruang non-Hausdorff hanya disinggung sebagai contoh tandingan.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi Subbab 1A–1B sebelum merangkum.</p>
  <h4>Kesalahan umum</h4><p>Melupakan cek Hausdorff dan kekompakan saat memeriksa ruang hasil bagi.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Menyimpulkan pada gagasan permukaan: Perbedaan sifat intrinsik permukaan terhadap cara penanamannya di R^3</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perbedaan sifat intrinsik permukaan terhadap cara penanamannya di r^3 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan sifat intrinsik permukaan terhadap cara penanamannya di R^3 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Homeomorfisme intrinsik tidak bergantung pada embedding di ruang ambien R^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah dua bentuk dapat diubah menjadi satu sama lain tanpa memotong atau menempel baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Cangkir kopi bertangkai tunggal homeomorfik dengan torus T^2 karena keduanya adalah 2-manifold kompak orientabel bergenus 1. Latihan: Apakah bola S^2 homeomorfik dengan ellipsoid? Kunci: ya, keduanya 2-manifold kompak orientabel bergenus 0.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi simpul (knot theory) embedding tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup intuisi awal Bab 1 menuju konstruksi poligon.</p>
  <h4>Kesalahan umum</h4><p>Mengira permukaan yang tampak berbeda di R^3 pasti berbeda secara topologis.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada gagasan permukaan: Latihan menguji apakah suatu gabungan garis/bidang merupakan 2-manifold</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menguji apakah suatu gabungan garis/bidang merupakan 2-manifold secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menguji apakah suatu gabungan garis/bidang merupakan 2-manifold Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pemotongan satu titik: pada cakram terbuka R^2 \ {p}, lingkungan terhapus tetap memiliki bentuk anulus (π_1 ≅ Z).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus titik p dari lingkungan kecil; periksa keterhubungan dan bentuk lingkungannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga setengah-bidang bertemu sepanjang satu garis (huruf Y × R): menghapus satu titik pada garis tempel merusak sifat cakram lokal. Latihan: Apakah permukaan kubus berongga adalah permukaan topologis? Kunci: ya, homeomorfik dengan S^2.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengujian kualitatif dan lokal.</p>
  <h4>Keterkaitan</h4><p>Melatih pengenalan awal untuk Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudut tajam pada kubus menggagalkan sifat homeomorfisme lokal ke cakram.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa klasifikasi pada gagasan permukaan: Posisi permukaan kompak terhubung dalam peta klasifikasi global</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi posisi permukaan kompak terhubung dalam peta klasifikasi global secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Posisi permukaan kompak terhubung dalam peta klasifikasi global Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua invarian penentu permukaan kompak terhubung tanpa batas: orientabilitas dan karakteristik Euler χ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan tabel invarian dasar sebelum menghitung poligon.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola (orientabel, χ=2) berbeda kelas dari Torus (orientabel, χ=0). Latihan: Sebutkan dua sifat yang harus diverifikasi sebelum memakai teorema klasifikasi permukaan kompak. Kunci: kompak dan terhubung (tanpa batas).</p>
  <h4>Batas Cakupan</h4><p>Permukaan tak kompak tidak tercakup dalam teorema klasifikasi klasik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan klasifikasi permukaan tertutup pada ruang yang berbatas atau tak terhubung.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Contoh permukaan</h2></summary>
<p><strong>Catatan:</strong> Mengkonstruksi bola S^2 dan torus T^2 melalui penempelan sisi poligon fundamental.</p>
  <details>
  <summary><h3>A. Bola</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Bola pada contoh permukaan: Representasi bola S^2 sebagai cakram tertutup dengan batas yang ditempelkan aa^{-1}</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi representasi bola s^2 sebagai cakram tertutup dengan batas yang ditempelkan aa^{-1} secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Representasi bola S^2 sebagai cakram tertutup dengan batas yang ditempelkan aa^{-1} Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Kata poligonal bola: aa^{-1} (atau dari bujur sangkar aba^{-1}b^{-1}? Bukan, ab b^{-1} a^{-1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempel dua sisi bersebelahan searah-berlawanan pada poligon 2-gon (digon) dengan kata aa^{-1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada digon aa^{-1}, terdapat V = 2 titik sudut, E = 1 rusuk teridentifikasi, F = 1 muka → χ = 2 - 1 + 1 = 2 (tepat bola S^2). Latihan: Hitung χ dari penempelan persegi aa^{-1}bb^{-1}. Kunci: V = 3, E = 2, F = 1 → χ = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas proyeksi kartografi permukaan bola.</p>
  <h4>Keterkaitan</h4><p>Menggunakan definisi Bab 1 dan menjadi basis χ = 2 pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis kata torus aba^{-1}b^{-1} untuk bola.</p>
  </details>
  <details>
  <summary><h3>B. Torus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Torus pada contoh permukaan: Konstruksi torus T^2 = S^1 × S^1 dari persegi dengan penempelan sisi berhadapan aba^{-1}b^{-1}</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi konstruksi torus t^2 = s^1 × s^1 dari persegi dengan penempelan sisi berhadapan aba^{-1}b^{-1} secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Konstruksi torus T^2 = S^1 × S^1 dari persegi dengan penempelan sisi berhadapan aba^{-1}b^{-1} Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi satuan [0,1]^2 dengan (x,0) ~ (x,1) dan (0,y) ~ (1,y); kata batas aba^{-1}b^{-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak semua sudut persegi: keempat sudut teridentifikasi menjadi 1 titik puncak saja (V=1, E=2, F=1).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari aba^{-1}b^{-1}: V = 1, E = 2 (rusuk a dan b), F = 1 → χ = 1 - 2 + 1 = 0. Latihan: Jika rusuk persegi hanya ditempel satu arah (x,0) ~ (x,1) saja, ruang apa yang terbentuk? Kunci: silinder berbatas S^1 × [0,1].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas torus berdimensi lebih tinggi T^n (n ≥ 3).</p>
  <h4>Keterkaitan</h4><p>Pembanding utama terhadap bola di Bab 2A dan dipakai lagi di Bab 5 (jumlahan terhubung).</p>
  <h4>Kesalahan umum</h4><p>Menghitung V = 4 pada torus tanpa melacak identifikasi sudut.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Contoh kasus pada contoh permukaan: Membandingkan bola dan torus menggunakan identifikasi titik sudut (pelacakan siklus sudut)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membandingkan bola dan torus menggunakan identifikasi titik sudut (pelacakan siklus sudut) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membandingkan bola dan torus menggunakan identifikasi titik sudut (pelacakan siklus sudut) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pelacakan sudut: ujung awal/akhir tiap huruf rusuk yang berlabel sama harus bertemu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri label P_1, P_2, ... sementara pada sudut, tulis aturan kesetaraan dari tiap pasang sisi, lalu hitung kelas ekivalensinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aba^{-1}b^{-1}: a menghubungkan sudut (1→2) dan a^{-1} menghubungkan (4→3) sehingga 1~4 dan 2~3; b menghubungkan (2→3) dan b^{-1} menghubungkan (1→4) sehingga 1~2~3~4 (hanya 1 kelas sudut, V=1). Latihan: Berapa V pada aa^{-1}? Kunci: V = 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya poligon dengan 2 dan 4 sisi.</p>
  <h4>Keterkaitan</h4><p>Melatih algoritma utama yang dipakai penuh di Bab 9 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menentukan V hanya dengan menebak jumlah sudut poligon sebelum penempelan.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Memeriksa hasil pada contoh permukaan: Verifikasi orientasi panah dan jumlah rusuk setelah penempelan berpasangan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi orientasi panah dan jumlah rusuk setelah penempelan berpasangan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi orientasi panah dan jumlah rusuk setelah penempelan berpasangan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap rusuk poligon terkompak wajib muncul tepat 2 kali dalam kata poligonal (E = total panjang kata / 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek setiap huruf a, b, ... muncul tepat dua kali; jika ada huruf tunggal, itu batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aba^{-1}b^{-1}, panjang kata = 4, huruf a muncul 2 kali, b muncul 2 kali → E = 4/2 = 2. Latihan: Jika ada kata abab^{-1}c, apakah permukaan tertutup tanpa batas? Kunci: tidak, rusuk c hanya muncul sekali (membentuk batas).</p>
  <h4>Batas Cakupan</h4><p>Hanya memeriksa konsistensi label kata poligonal.</p>
  <h4>Keterkaitan</h4><p>Memvalidasi Subbab 2A–2C sebelum Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan huruf yang muncul 3 kali (bukan lagi 2-manifold lokal).</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa klasifikasi pada contoh permukaan: Identifikasi awal kelas bola (χ=2) dan torus (χ=0) dari tabel invarian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi identifikasi awal kelas bola (χ=2) dan torus (χ=0) dari tabel invarian secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Identifikasi awal kelas bola (χ=2) dan torus (χ=0) dari tabel invarian Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Orientabel + χ = 2 ⇔ S^2; Orientabel + χ = 0 ⇔ T^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan (orientabilitas, χ) untuk memisahkan kedua contoh dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola dan torus sama-sama orientabel tetapi χ berbeda (2 ≠ 0), sehingga pasti tidak homeomorfik. Latihan: Apakah kedua ruang dapat dibedakan lewat kekompakan? Kunci: tidak, keduanya sama-sama kompak.</p>
  <h4>Batas Cakupan</h4><p>Permukaan tak orientabel baru diperkenalkan pada Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 menuju permukaan berbatas Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu sifat (kompak saja) untuk membedakan dua permukaan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Permukaan dengan batas</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan permukaan berbatas (titik batas mirip setengah-cakram) dan rumus Euler berbatas.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada permukaan dengan batas: Cakram tertutup D^2, silinder S^1 × [0,1], dan pita Möbius sebagai permukaan berbatas</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cakram tertutup d^2, silinder s^1 × [0,1], dan pita möbius sebagai permukaan berbatas secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cakram tertutup D^2, silinder S^1 × [0,1], dan pita Möbius sebagai permukaan berbatas Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik batas punya lingkungan ≅ setengah-bidang tertutup H^2 = {(x,y) ∈ R^2 : y ≥ 0}; batas ∂M adalah gabungan lingkaran S^1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak komponen lingkaran batas r; perluas rumus χ dengan mengurangkan r cakram yang ditempel (penutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Cakram D^2 punya r = 1 batas lingkaran dan χ(D^2) = 1. Silinder punya r = 2 batas lingkaran dan χ = 0. Latihan: Berapa banyak komponen batas r pada bola S^2 yang dilubangi 3 cakram terbuka? Kunci: r = 3 dan χ = 2 - 3 = -1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manifold berpojok (manifolds with corners) secara formal.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1–2 dan menjadi syarat konstruksi jumlahan terhubung di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan cakram tertutup D^2 (χ=1, r=1) dengan bola S^2 (χ=2, r=0).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada permukaan dengan batas: Hubungan χ(M dengan r lubang) = χ(M tertutup) - r</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi hubungan χ(m dengan r lubang) = χ(m tertutup) - r secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Hubungan χ(M dengan r lubang) = χ(M tertutup) - r Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Menghapus 1 cakram terbuka menghilangkan 1 muka (F turun 1) sambil menjaga V dan E pada batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>χ(M_berlubang) = χ(M_tertutup) - r.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T^2 (χ=0) dengan 2 lubang cakram memiliki χ = 0 - 2 = -2. Latihan: Jika suatu permukaan kompak berbatas punya r = 1 dan χ = 0, apa permukaan tertutupnya? Kunci: χ_tutup = 0 + 1 = 1 (bidang projektif RP^2; permukaan berbatasnya adalah pita Möbius).</p>
  <h4>Batas Cakupan</h4><p>Lubang harus berupa cakram terbuka yang saling lepas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3A langsung ke Bab 4 dan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menambah r alih-alih menguranginya saat menghitung χ permukaan berlubang.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada permukaan dengan batas: Perbedaan topologis antara batas permukaan ∂M dan ketiadaan batas pada ruang tertutup</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi perbedaan topologis antara batas permukaan ∂m dan ketiadaan batas pada ruang tertutup secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Perbedaan topologis antara batas permukaan ∂M dan ketiadaan batas pada ruang tertutup Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik dalam (lingkungan R^2) tidak dapat dipetakan secara homeomorfik ke titik batas (lingkungan H^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah komponen batas r sebagai invarian topologis tambahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder (r=2, χ=0) tidak homeomorfik dengan torus (r=0, χ=0) meski nilai χ sama. Latihan: Apakah silinder homeomorfik dengan pita Möbius? Kunci: tidak, silinder punya r=2 batas sedangkan pita Möbius punya r=1 batas.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada permukaan kompak berbatas.</p>
  <h4>Keterkaitan</h4><p>Menutup perbedaan berbatas vs tanpa batas.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua permukaan homeomorfik hanya karena nilai χ sama tanpa memeriksa r.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada permukaan dengan batas: Format dokumentasi pasangan invarian (orientabilitas, χ, r)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format dokumentasi pasangan invarian (orientabilitas, χ, r) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format dokumentasi pasangan invarian (orientabilitas, χ, r) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel tiga invarian lengkap permukaan berbatas: Orientabilitas | χ | r.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selalu apakah permukaan memiliki batas (r ≥ 1) atau tertutup (r = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Cakram: Orientabel | χ=1 | r=1. Pita Möbius: Tak Orientabel | χ=0 | r=1. Latihan: Lengkapi untuk torus berlubang satu. Kunci: Orientabel | χ=-1 | r=1.</p>
  <h4>Batas Cakupan</h4><p>Format ringkas pencatatan tabel.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan templat Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan nilai r sehingga pembaca mengira permukaan bersifat tertutup.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada permukaan dengan batas: Latihan menemukan huruf bebas (sisi batas) pada kata poligonal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menemukan huruf bebas (sisi batas) pada kata poligonal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menemukan huruf bebas (sisi batas) pada kata poligonal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Huruf yang hanya muncul 1 kali pada kata poligonal membentuk rusuk batas ∂M.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai frekuensi tiap huruf; huruf berfrekuensi 1 disusun menjadi lintasan tertutup untuk menghitung r.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persegi abcb^{-1}: sisi a dan c masing-masing muncul 1 kali (membentuk 2 lingkaran batas saat b ditempel berlawanan → silinder). Latihan: Jika b ditempel searah (abcb), berapa banyak lingkaran batas r? Kunci: r = 1 (pita Möbius).</p>
  <h4>Batas Cakupan</h4><p>Latihan pada poligon 4 sisi sederhana.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 7A (pita Möbius) dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisi berfrekuensi 1 sebagai bagian dalam permukaan.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Karakteristik Euler permukaan</h2></summary>
<p><strong>Catatan:</strong> Menetapkan χ = V - E + F sebagai invarian topologis utama yang tidak bergantung pada triangulasi.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada karakteristik euler permukaan: Menghitung χ = V - E + F pada beberapa dekomposisi sel berbeda dari S^2 dan T^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung χ = v - e + f pada beberapa dekomposisi sel berbeda dari s^2 dan t^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung χ = V - E + F pada beberapa dekomposisi sel berbeda dari S^2 dan T^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Invariansi triangulasi: sub-pembagian sisi atau penambahan diagonal tidak mengubah V - E + F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung V, E, F untuk setiap model sel, lalu cek V - E + F konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Tetrahedron (S^2): 4 - 6 + 4 = 2. Kubus (S^2): 8 - 12 + 6 = 2. Persegi torus: 1 - 2 + 1 = 0. Torus terbagi 1 diagonal: 1 - 3 + 2 = 0. Latihan: Hitung χ dari oktahedron (V=6, E=12, F=8). Kunci: 6 - 12 + 8 = 2.</p>
  <h4>Batas Cakupan</h4><p>Rumus Euler graf planar elementer menjadi milik cabang Geometri Buku 16.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2 dan mendasari Bab 5 serta Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah satu diagonal pada poligon akan menaikkan nilai χ sebesar 1.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada karakteristik euler permukaan: Uji invarian terhadap subdivisi rusuk (V+1, E+1, F tetap) dan subdivisi muka (E+1, F+1, V tetap)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji invarian terhadap subdivisi rusuk (v+1, e+1, f tetap) dan subdivisi muka (e+1, f+1, v tetap) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji invarian terhadap subdivisi rusuk (V+1, E+1, F tetap) dan subdivisi muka (E+1, F+1, V tetap) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Subdivisi rusuk: (V+1)-(E+1)+F = V-E+F. Subdivisi muka dengan diagonal: V-(E+1)+(F+1) = V-E+F.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan kedua operasi elementer untuk mengecek kestabilan hitungan χ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persegi torus (1, 2, 1), menambahkan satu titik di tengah rusuk a dan membelah persegi menjadi dua segitiga menjaga χ = 2 - 4 + 2 = 0. Latihan: Jika sebuah muka dibagi oleh 2 diagonal tak berpotongan, berapa perubahan ΔV, ΔE, ΔF? Kunci: ΔV=0, ΔE=+2, ΔF=+2 → Δχ=0.</p>
  <h4>Batas Cakupan</h4><p>Bukan bukti penuh invariansi homotopi (dibuktikan dengan homologi di Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan komputasi manual ke sifat topologis.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung E pada diagonal baru sebagai 2 rusuk tanpa menambah titik tengah.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada karakteristik euler permukaan: Peran χ sebagai pembeda cepat dua permukaan kompak</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi peran χ sebagai pembeda cepat dua permukaan kompak secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Peran χ sebagai pembeda cepat dua permukaan kompak Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika χ(M_1) ≠ χ(M_2), maka M_1 dan M_2 pasti tidak homeomorfik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan implikasi satu arah: beda χ ⇒ beda permukaan; sama χ perlu cek orientabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Botol Klein (χ=0, tak orientabel) dan torus (χ=0, orientabel) memiliki χ sama tetapi tetap tidak homeomorfik. Latihan: Apakah dua permukaan kompak tertutup dengan χ = 1 dan χ = 2 bisa homeomorfik? Kunci: tidak mungkin.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk permukaan kompak.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 6 (orientabilitas) sebagai invarian pendamping.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua permukaan pasti sama hanya karena nilai χ keduanya 0.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada karakteristik euler permukaan: Menyusun tabel verifikasi V, E, F, dan χ untuk berbagai presentasi poligon</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun tabel verifikasi v, e, f, dan χ untuk berbagai presentasi poligon secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel verifikasi V, E, F, dan χ untuk berbagai presentasi poligon Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom standar: Permukaan | Kata Poligon | V | E | F | χ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan F = 1 untuk poligon tunggal yang belum disubdivisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola: aa^{-1} | 2 | 1 | 1 | 2. Bidang projektif RP^2: aa | 1 | 1 | 1 | 1. Torus: aba^{-1}b^{-1} | 1 | 2 | 1 | 0. Latihan: Verifikasi V pada RP^2 (kata aa). Kunci: kedua sudut teridentifikasi menjadi 1 titik, V = 1.</p>
  <h4>Batas Cakupan</h4><p>Tabel untuk poligon tunggal (F=1).</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Bab 11 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan F = 1 dalam perhitungan χ = V - E + F.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada karakteristik euler permukaan: Latihan menghitung χ dari kata poligonal 6 sisi dan 8 sisi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menghitung χ dari kata poligonal 6 sisi dan 8 sisi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menghitung χ dari kata poligonal 6 sisi dan 8 sisi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma 3 langkah: hitung E = panjang/2, lacak kelas sudut untuk V, lalu χ = V - E + 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Berhati-hatilah mengikuti arah panah kepala-ke-ekor saat melacak sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada model 2-torus (oktagon) aba^{-1}b^{-1}cdc^{-1}d^{-1}: semua 8 sudut bertemu di 1 titik (V=1), E=4, F=1 → χ = 1 - 4 + 1 = -2. Latihan: Berapa χ untuk kata aabb (Botol Klein)? Kunci: V=1, E=2, F=1 → χ = 0.</p>
  <h4>Batas Cakupan</h4><p>Latihan pada F = 1.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 18 (kajian kasus segi delapan).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda pangkat -1 saat melacak ujung panah sudut.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa klasifikasi pada karakteristik euler permukaan: Batas atas χ ≤ 2 untuk seluruh permukaan kompak terhubung tertutup</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi batas atas χ ≤ 2 untuk seluruh permukaan kompak terhubung tertutup secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Batas atas χ ≤ 2 untuk seluruh permukaan kompak terhubung tertutup Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>χ = 2 - 2g (orientabel, g ≥ 0) dan χ = 2 - k (tak orientabel, k ≥ 1); sehingga χ maks = 2 (S^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah nilai χ hasil hitungan berada di ≤ 2; bila χ lebih dari 2, pasti terjadi salah hitung V atau E.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika seorang mahasiswa memperoleh χ = 3 untuk permukaan terhubung tertutup, pasti pelacakan V keliru. Latihan: Apakah nilai χ permukaan tertutup orientabel bisa bernilai ganjil? Kunci: tidak, 2 - 2g selalu genap.</p>
  <h4>Batas Cakupan</h4><p>Permukaan tak terhubung dapat memiliki χ lebih dari 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 menuju Bab 5 (jumlahan terhubung).</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil χ = 1 sebagai permukaan orientabel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Jumlahan terhubung</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan operasi M # N dan rumus aditivitas Euler serta konkatenasi kata poligonal.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada jumlahan terhubung: Membentuk M # N dengan menghapus 1 cakram terbuka dari masing-masing lalu menempel batasnya</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membentuk m # n dengan menghapus 1 cakram terbuka dari masing-masing lalu menempel batasnya secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membentuk M # N dengan menghapus 1 cakram terbuka dari masing-masing lalu menempel batasnya Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>S^2 berperan sebagai elemen identitas: M # S^2 ≅ M; Σ_g = T^2 # ... # T^2 (g kali).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konkatenasi kata poligonal: W(M # N) = W(M) W(N) dengan himpunan huruf saling lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 # T^2 memiliki kata aba^{-1}b^{-1}cdc^{-1}d^{-1} (oktagon), χ = 0 + 0 - 2 = -2 (genus 2). Latihan: Apa hasil RP^2 # S^2? Kunci: RP^2 (karena S^2 elemen identitas).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk permukaan kompak terhubung.</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Bab 3 (permukaan berlubang) dan Bab 4 (χ).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan χ(M # N) = χ(M) + χ(N) tanpa mengurangi 2.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada jumlahan terhubung: Pembuktian ringkas rumus χ(M # N) = χ(M) + χ(N) - 2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pembuktian ringkas rumus χ(m # n) = χ(m) + χ(n) - 2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pembuktian ringkas rumus χ(M # N) = χ(M) + χ(N) - 2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Hapus 1 cakram dari M (χ turun 1) dan 1 dari N (χ turun 1), lalu tempel batas S^1 (χ(S^1) = 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>χ(M # N) = [χ(M) - 1] + [χ(N) - 1] - χ(S^1) = χ(M) + χ(N) - 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek untuk T^2 # RP^2: χ = 0 + 1 - 2 = -1 (ekuivalen dengan 3 RP^2, karena 2 - 3 = -1). Latihan: Hitung χ dari T^2 # T^2 # T^2. Kunci: 0 + 0 + 0 - 2 - 2 = -4.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rumus aditivitas Euler.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi 1 alih-alih 2 saat menggabungkan dua permukaan.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada jumlahan terhubung: Teorema Dyck: T^2 # RP^2 ≅ RP^2 # RP^2 # RP^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi teorema dyck: t^2 # rp^2 ≅ rp^2 # rp^2 # rp^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Teorema Dyck: T^2 # RP^2 ≅ RP^2 # RP^2 # RP^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Kehadiran satu faktor tak orientabel (RP^2) mengubah setiap torus T^2 menjadi dua bidang projektif (RP^2 # RP^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara umum: g T^2 # k RP^2 ≅ (2g + k) RP^2 untuk k ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 # RP^2 (g=1, k=1) setara dengan (2(1)+1) = 3 RP^2 (sama-sama tak orientabel dan χ = -1). Latihan: Sederhanakan 2 T^2 # RP^2. Kunci: 5 RP^2 (χ = 2 - 5 = -3).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bukti gunting-tempel penuh Dyck (diringkas di Bab 8).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bentuk normal teorema klasifikasi di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menulis T^2 # RP^2 sebagai kelas tersendiri yang terpisah dari 3 RP^2.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada jumlahan terhubung: Notasi standar Σ_g (orientabel) dan N_k (tak orientabel)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi notasi standar σ_g (orientabel) dan n_k (tak orientabel) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Notasi standar Σ_g (orientabel) dan N_k (tak orientabel) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Σ_0 = S^2, Σ_g = #_g T^2; N_k = #_k RP^2 (k ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil jumlahan terhubung langsung dalam bentuk normal Σ_g atau N_k.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 # K (Botol Klein K = RP^2 # RP^2) ditulis sebagai N_4 (χ = -2, tak orientabel). Latihan: Nyatakan K # K dalam bentuk normal. Kunci: N_4 (4 bidang projektif).</p>
  <h4>Batas Cakupan</h4><p>Format penamaan baku.</p>
  <h4>Keterkaitan</h4><p>Dipakai di Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan indeks g yang sama untuk menyebut genus tak orientabel tanpa penanda N_k.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa klasifikasi pada jumlahan terhubung: Cek kekekalan orientabilitas: M # N orientabel jika dan hanya jika keduanya orientabel</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek kekekalan orientabilitas: m # n orientabel jika dan hanya jika keduanya orientabel secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek kekekalan orientabilitas: M # N orientabel jika dan hanya jika keduanya orientabel Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika salah satu faktor memuat pita Möbius, hasil jumlahan terhubung pasti memuat pita Möbius.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tanda orientabilitas tiap faktor sebelum memilih keluarga Σ_g atau N_k.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 (orientabel) # K (tak orientabel) pasti tak orientabel (keluarga N_k, bukan Σ_g). Latihan: Apakah jumlahan dua permukaan tak orientabel bisa menjadi orientabel? Kunci: tidak mungkin.</p>
  <h4>Batas Cakupan</h4><p>Prinsip dasar penggabungan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 menuju Bab 6 (orientabilitas).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua pita Möbius dapat saling 'menetralkan' ketakorientabelannya.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Orientabilitas</h2></summary>
<p><strong>Catatan:</strong> Membedakan permukaan orientabel dan tak orientabel melalui kurva pembalik orientasi dan kata poligonal.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada orientabilitas: Ciri geometris pita Möbius di dalam suatu permukaan sebagai penanda tak orientabel</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi ciri geometris pita möbius di dalam suatu permukaan sebagai penanda tak orientabel secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Ciri geometris pita Möbius di dalam suatu permukaan sebagai penanda tak orientabel Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan M tak orientabel jika dan hanya jika memuat subruang homeomorfik dengan pita Möbius.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari apakah terdapat pasangan sisi berlabel sama dengan orientasi searah (a ... a) pada kata poligonal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang projektif (aa), kedua sisi a searah sehingga memuat pita Möbius (tak orientabel). Pada torus (aba^{-1}b^{-1}), setiap huruf muncul berpasangan berlawanan tanda (a dan a^{-1}, b dan b^{-1}) sehingga orientabel. Latihan: Apakah kata abab tak orientabel? Kunci: ya, karena a muncul dua kali bertanda sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas orientasi manifold diferensial melalui bentuk volume.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua permukaan dengan χ genap pasti orientabel (contoh tandingan: Botol Klein).</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada orientabilitas: Aturan tanda pangkat pasangan sisi pada poligon fundamental</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi aturan tanda pangkat pasangan sisi pada poligon fundamental secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Aturan tanda pangkat pasangan sisi pada poligon fundamental Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat cukup tak orientabel: ada minimal satu huruf muncul dua kali dengan pangkat sama (x ... x atau x^{-1} ... x^{-1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai seluruh huruf; perhatikan bahwa tidak adanya pasangan searah pada satu kata sembarang belum tentu membuktikan orientabel sebelum dicek ekuivalensinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kata abab^{-1}, sisi a searah (a ... a) meski sisi b berlawanan → langsung terdeteksi tak orientabel (Botol Klein). Latihan: Cek apakah kata aba^{-1}b^{-1} memenuhi syarat orientabel bentuk normal. Kunci: ya, seluruh pasangan berlawanan tanda.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada presentasi poligonal tunggal F = 1.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A.</p>
  <h4>Kesalahan umum</h4><p>Mengecek tanda hanya pada huruf pertama a lalu melewatkan huruf b, c, dan seterusnya.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada orientabilitas: Peran orientabilitas sebagai invarian independen dari karakteristik Euler</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi peran orientabilitas sebagai invarian independen dari karakteristik euler secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Peran orientabilitas sebagai invarian independen dari karakteristik Euler Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Orientabilitas dan χ membentuk pasangan lengkap yang memisahkan seluruh kelas homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan permukaan ber-χ sama namun beda orientabilitas: T^2 vs K (χ=0) dan Σ_2 vs N_4 (χ=-2).</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T^2 dan Botol Klein K sama-sama kompak, terhubung, tanpa batas, dan χ=0, namun berbeda orientabilitas sehingga tak pernah homeomorfik. Latihan: Sebutkan padanan tak orientabel yang memiliki χ sama dengan Σ_3 (χ=-4). Kunci: N_6 (2 - 6 = -4).</p>
  <h4>Batas Cakupan</h4><p>Khusus permukaan kompak tertutup.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 7 (contoh tak orientabel).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan χ = 0 otomatis berarti permukaan adalah torus.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada orientabilitas: Menambahkan penanda orientabilitas eksplisit (O / TO) pada tabel invarian</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menambahkan penanda orientabilitas eksplisit (o / to) pada tabel invarian secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menambahkan penanda orientabilitas eksplisit (O / TO) pada tabel invarian Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Kode baku: O = orientabel (keluarga Σ_g), TO = tak orientabel (keluarga N_k).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan bukti (alasan adanya pita Möbius atau pasangan huruf searah).</p>
  <h4>Contoh &amp; latihan</h4><p>RP^2: TO | kata aa (pasangan searah) | χ=1. Torus: O | aba^{-1}b^{-1} | χ=0. Latihan: Kode untuk Σ_2? Kunci: O | χ = -2.</p>
  <h4>Batas Cakupan</h4><p>Format pencatatan.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya 'g = 2' tanpa menandai O atau TO.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada orientabilitas: Latihan cepat menguji 4 kata poligonal untuk menentukan O atau TO</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan cepat menguji 4 kata poligonal untuk menentukan o atau to secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan cepat menguji 4 kata poligonal untuk menentukan O atau TO Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Empat kata: (1) aa; (2) aba^{-1}b^{-1}; (3) aabb; (4) abcd a^{-1}b^{-1}c^{-1}d^{-1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek setiap pasangan huruf untuk melihat ada tidaknya pangkat yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>(1) TO (aa); (2) O (semua berlawanan); (3) TO (aa dan bb); (4) O (semua berlawanan). Latihan: Apakah kata acbc a^{-1}b^{-1} tak orientabel? Kunci: ya, karena sisi c muncul dua kali berpangkat +1.</p>
  <h4>Batas Cakupan</h4><p>Uji visual pasangan huruf.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 menuju Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira kata dengan semua huruf muncul dua kali pasti orientabel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Contoh permukaan tak terorientasi</h2></summary>
<p><strong>Catatan:</strong> Mempelajari pita Möbius (berbatas), bidang projektif RP^2, dan botol Klein K.</p>
  <details>
  <summary><h3>A. Pita Mobius</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Pita Mobius pada contoh permukaan tak terorientasi: Konstruksi pita Möbius dari persegi dengan satu pasang sisi berhadapan ditempel terbalik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi konstruksi pita möbius dari persegi dengan satu pasang sisi berhadapan ditempel terbalik secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Konstruksi pita Möbius dari persegi dengan satu pasang sisi berhadapan ditempel terbalik Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Pita Möbius adalah permukaan berbatas (r = 1), tak orientabel, dan χ = 0; tidak dapat ditanam sebagai permukaan tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persegi [0,1]^2 dengan (0,y) ~ (1, 1-y); telusuri sisi bebas atas dan bawah untuk melihat keduanya menyatu menjadi 1 lingkaran batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pita Möbius memiliki χ = 0 dan r = 1; menempelkan satu cakram D^2 ke batasnya menghasilkan RP^2 (χ = 0 + 1 = 1). Latihan: Apa yang terjadi jika pita Möbius digunting tepat di garis tengahnya? Kunci: tetap 1 pita panjang terpilin penuh (bukan 2 pita terpisah).</p>
  <h4>Batas Cakupan</h4><p>Pita Möbius berbatas, bukan permukaan tertutup.</p>
  <h4>Keterkaitan</h4><p>Prasyarat bagi RP^2 (Subbab 7C) dan uji orientabilitas Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira pita Möbius memiliki 2 sisi batas seperti silinder.</p>
  </details>
  <details>
  <summary><h3>B. Botol Klein</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Botol Klein pada contoh permukaan tak terorientasi: Konstruksi Botol Klein K dari kata abab^{-1} maupun bentuk normal aabb (RP^2 # RP^2)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi konstruksi botol klein k dari kata abab^{-1} maupun bentuk normal aabb (rp^2 # rp^2) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Konstruksi Botol Klein K dari kata abab^{-1} maupun bentuk normal aabb (RP^2 # RP^2) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Botol Klein kompak, terhubung, tanpa batas, tak orientabel, χ = 0, dan tidak dapat ditanam tanpa potong-diri di R^3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi abab^{-1}: V = 1, E = 2, F = 1 → χ = 0; terdapat pasangan searah a ... a (tak orientabel).</p>
  <h4>Contoh &amp; latihan</h4><p>Botol Klein ekuivalen dengan N_2 = RP^2 # RP^2 (χ = 1 + 1 - 2 = 0). Latihan: Berapa banyak pemotongan yang menghasilkan dua pita Möbius dari botol Klein? Kunci: tepat 1 pemotongan lingkaran tertentu membelah K menjadi 2 pita Möbius.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi imersi di R^3 hanya untuk intuisi; secara intrinsik K tidak berpotongan diri.</p>
  <h4>Keterkaitan</h4><p>Membandingkan K terhadap torus T^2 (Bab 2B).</p>
  <h4>Kesalahan umum</h4><p>Mengira bagian yang menembus diri di gambar Botol Klein R^3 adalah sifat intrinsik permukaan.</p>
  </details>
  <details>
  <summary><h3>C. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Contoh kasus pada contoh permukaan tak terorientasi: Bidang projektif riil RP^2 sebagai cakram dengan titik antipodal batas diidentifikasi (aa)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi bidang projektif riil rp^2 sebagai cakram dengan titik antipodal batas diidentifikasi (aa) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Bidang projektif riil RP^2 sebagai cakram dengan titik antipodal batas diidentifikasi (aa) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>RP^2 = S^2 / {x ~ -x} = cakram dengan batas ditempel antipodal (kata aa); V = 1, E = 1, F = 1 → χ = 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek orientabilitas dari pasangan searah aa dan buktikan tidak dapat ditanam di R^3 tanpa potong-diri.</p>
  <h4>Contoh &amp; latihan</h4><p>RP^2 = N_1 adalah permukaan tak orientabel paling sederhana (χ = 1, r = 0). Latihan: Hitung χ dari RP^2 # RP^2. Kunci: 1 + 1 - 2 = 0 (Botol Klein).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas geometri projektif aljabar RP^2.</p>
  <h4>Keterkaitan</h4><p>Blok pembangun utama keluarga N_k di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap χ(RP^2) = 0 karena menyamakannya dengan Botol Klein.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Memeriksa hasil pada contoh permukaan tak terorientasi: Verifikasi kesamaan χ(K) = 0 dan perbedaan r antara pita Möbius (r=1) vs K (r=0)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi kesamaan χ(k) = 0 dan perbedaan r antara pita möbius (r=1) vs k (r=0) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi kesamaan χ(K) = 0 dan perbedaan r antara pita Möbius (r=1) vs K (r=0) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek ketiga invarian sekaligus agar tidak tertukar di antara tiga contoh tak orientabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan (TO, χ, r) ketiga ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pita Möbius: (TO, 0, 1); RP^2: (TO, 1, 0); Botol Klein: (TO, 0, 0). Latihan: Permukaan mana yang muncul bila satu cakram ditempelkan pada batas pita Möbius? Kunci: RP^2 (r berubah 1→0, χ berubah 0→1).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan ringkas.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3D dan Bab 7A–C.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara pita Möbius dan botol Klein karena sama-sama punya χ = 0.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada contoh permukaan tak terorientasi: Latihan melacak titik sudut pada kata aabb (bentuk normal Botol Klein)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan melacak titik sudut pada kata aabb (bentuk normal botol klein) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan melacak titik sudut pada kata aabb (bentuk normal Botol Klein) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi dengan sisi berurutan a, a, b, b; lacak ekor dan kepala tiap panah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kesetaraan sudut dari dua sisi a dan dua sisi b untuk memastikan V = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari aabb: sudut 1~2~3 (dari aa) dan 3~4~1 (dari bb) sehingga seluruh 4 sudut bertemu di 1 titik (V=1, E=2, F=1 → χ=0). Latihan: Apakah aabb dan abab^{-1} menghasilkan permukaan homeomorfik? Kunci: ya, keduanya N_2 (Botol Klein).</p>
  <h4>Batas Cakupan</h4><p>Latihan pelacakan sudut 4 sisi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2C dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis V = 2 pada kata aabb karena lupa menggabungkan rantai sudut 3~4~1.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa klasifikasi pada contoh permukaan tak terorientasi: Penempatan RP^2 (N_1) dan Botol Klein (N_2) dalam barisan tak orientabel N_k</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi penempatan rp^2 (n_1) dan botol klein (n_2) dalam barisan tak orientabel n_k secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Penempatan RP^2 (N_1) dan Botol Klein (N_2) dalam barisan tak orientabel N_k Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan N_k: N_1 (RP^2, χ=1), N_2 (K, χ=0), N_3 (T^2 # RP^2, χ=-1), N_4 (K # K, χ=-2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus k = 2 - χ untuk menemukan indeks k secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permukaan kompak tertutup tak orientabel memiliki χ = -3, maka k = 2 - (-3) = 5 → N_5. Latihan: Tentukan indeks k untuk permukaan TO tertutup ber-χ = -1. Kunci: k = 2 - (-1) = 3 (N_3 = T^2 # RP^2).</p>
  <h4>Batas Cakupan</h4><p>Khusus permukaan kompak tertutup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 menuju pernyataan teorema klasifikasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membagi (2 - χ) dengan 2 pada permukaan tak orientabel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Pernyataan teorema klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Menyatakan secara utuh Teorema Klasifikasi Permukaan Kompak Terhubung Tanpa Batas (Munkres, 2000, Ch. 12 §77).</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada pernyataan teorema klasifikasi: Daftar lengkap dan saling lepas seluruh kelas homeomorfisme permukaan kompak tertutup</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi daftar lengkap dan saling lepas seluruh kelas homeomorfisme permukaan kompak tertutup secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Daftar lengkap dan saling lepas seluruh kelas homeomorfisme permukaan kompak tertutup Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap permukaan kompak terhubung tanpa batas homeomorfik tepat ke satu di antara: S^2, Σ_g (g ≥ 1), atau N_k (k ≥ 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk normal poligonal: aa^{-1} (S^2), a_1 b_1 a_1^{-1} b_1^{-1} ... a_g b_g a_g^{-1} b_g^{-1} (Σ_g), dan a_1^2 ... a_k^2 (N_k).</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan ber-χ = -2 bisa berupa tepat Σ_2 (orientabel) atau N_4 (tak orientabel), tidak ada kemungkinan ketiga. Latihan: Sebutkan semua kelas homeomorfisme kompak tertutup ber-χ = 1. Kunci: hanya N_1 (RP^2).</p>
  <h4>Batas Cakupan</h4><p>Bukti triangulasi permukaan (Radó) tidak diturunkan penuh; fokus pada pernyataan dan algoritma gunting-tempel.</p>
  <h4>Keterkaitan</h4><p>Puncak teori buku yang mengintegrasikan Bab 1–7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kemungkinan S^2 (g = 0) saat menyebut daftar Σ_g.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada pernyataan teorema klasifikasi: Skema 5 langkah algoritma gunting-tempel menuju bentuk normal poligonal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi skema 5 langkah algoritma gunting-tempel menuju bentuk normal poligonal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Skema 5 langkah algoritma gunting-tempel menuju bentuk normal poligonal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan Munkres: (1) hapus pasangan berdampingan xx^{-1}; (2) satukan semua sudut ke 1 kelas; (3) kumpulkan pasangan searah menjadi a^2; (4) kumpulkan pasangan bersilang menjadi aba^{-1}b^{-1}; (5) ubah aba^{-1}b^{-1}c^2 menjadi 3 kuadrat (Dyck).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langkah 1 sampai 5 tanpa memutus konektivitas poligon tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada abcb^{-1}ca^{-1}, pasangan searah c...c diubah menjadi cc lebih dulu sebelum menyatukan sudut. Latihan: Mengapa langkah hapus xx^{-1} menjaga nilai χ? Kunci: V turun 1 dan E turun 1 sehingga V - E + F tetap.</p>
  <h4>Batas Cakupan</h4><p>Hanya ringkasan operasional algoritma gunting-tempel.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 8A dan memandu Bab 9 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghapus pasangan xx (searah) seolah-olah sama dengan menghapus xx^{-1} (berlawanan).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada pernyataan teorema klasifikasi: Teorema ketunggalan: dua permukaan berbeda dalam daftar bentuk normal tidak pernah homeomorfik</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi teorema ketunggalan: dua permukaan berbeda dalam daftar bentuk normal tidak pernah homeomorfik secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Teorema ketunggalan: dua permukaan berbeda dalam daftar bentuk normal tidak pernah homeomorfik Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar dibedakan secara sempurna oleh pasangan invarian (orientabilitas, χ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika orientabilitas sama dan χ sama, maka kedua permukaan kompak terhubung tertutup pasti homeomorfik.</p>
  <h4>Contoh &amp; latihan</h4><p>Σ_0 (O, 2), Σ_1 (O, 0), Σ_2 (O, -2), ... serta N_1 (TO, 1), N_2 (TO, 0), N_3 (TO, -1), ... seluruhnya saling lepas. Latihan: Apakah mungkin ada permukaan kompak tertutup orientabel dengan χ = -1? Kunci: tidak mungkin.</p>
  <h4>Batas Cakupan</h4><p>Khusus tanpa batas; untuk berbatas tambahkan invarian jumlah komponen batas r.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4C dan Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema klasifikasi juga berlaku otomatis bagi 3-manifold.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada pernyataan teorema klasifikasi: Format kartu simpulan klasifikasi permukaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format kartu simpulan klasifikasi permukaan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format kartu simpulan klasifikasi permukaan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Isi kartu: Model awal | V, E, F | χ | O/TO | Bentuk Normal | Nama Umum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lampirkan langkah reduksi atau bukti pasangan searah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: abab^{-1} | 1,2,1 | 0 | TO | aabb (N_2) | Botol Klein. Latihan: Lengkapi untuk aba^{-1}b^{-1}cdc^{-1}d^{-1}. Kunci: 1,4,1 | -2 | O | Σ_2 | Torus berlubang dua.</p>
  <h4>Batas Cakupan</h4><p>Templat standar.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencatat nama umum tanpa menyertakan bentuk normal Σ_g atau N_k.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa klasifikasi pada pernyataan teorema klasifikasi: Uji balik bentuk normal dengan menghitung ulang χ dari V=1, E, F=1</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji balik bentuk normal dengan menghitung ulang χ dari v=1, e, f=1 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji balik bentuk normal dengan menghitung ulang χ dari V=1, E, F=1 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §78).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada bentuk normal Σ_g (g ≥ 1): V=1, E=2g, F=1 → χ = 2-2g. Pada N_k: V=1, E=k, F=1 → χ = 2-k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan nilai χ dari model awal terhadap χ bentuk normal; wajib sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika model awal ber-χ = -2 dan orientabel, bentuk normal wajib memiliki 2g = 4 → g = 2 (E = 4 rusuk). Latihan: Jika model awal ber-χ = -3 dan tak orientabel, berapa E pada bentuk normal N_k? Kunci: k = 5 (E = 5 rusuk).</p>
  <h4>Batas Cakupan</h4><p>Cek konsistensi akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju latihan pengenalan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa membandingkan χ sebelum dan sesudah proses gunting-tempel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Mengenali permukaan dari model poligon</h2></summary>
<p><strong>Catatan:</strong> Prosedur praktis menentukan kelas homeomorfisme dari sebarang kata poligonal.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada mengenali permukaan dari model poligon: Mengenali permukaan dari kata poligonal tak baku abcda^{-1}b^{-1}c^{-1}d^{-1}</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mengenali permukaan dari kata poligonal tak baku abcda^{-1}b^{-1}c^{-1}d^{-1} secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengenali permukaan dari kata poligonal tak baku abcda^{-1}b^{-1}c^{-1}d^{-1} Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah langsung tanpa gunting-tempel panjang: hitung V, E, F=1 → χ, lalu uji orientabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kata 8 sisi ini, V=1, E=4, F=1 → χ=-2; seluruh pasangan berlawanan arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil awal menunjukkan χ=-2 dan tidak ada huruf searah (orientabel) → Σ_2 (double torus). Latihan: Berapa E jika sebuah kata poligonal memiliki panjang 12 huruf? Kunci: E = 6.</p>
  <h4>Batas Cakupan</h4><p>Pada kata kompleks, tidak adanya pasangan searah tetap perlu diverifikasi dengan reduksi penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8 langsung ke identifikasi.</p>
  <h4>Kesalahan umum</h4><p>Mengira kata abcd a^{-1}b^{-1}c^{-1}d^{-1} berbeda dari aba^{-1}b^{-1}cdc^{-1}d^{-1} karena urutan huruf berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada mengenali permukaan dari model poligon: Verifikasi orientabilitas dengan mencari pasangan searah tersembunyi setelah 1 pemotongan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi orientabilitas dengan mencari pasangan searah tersembunyi setelah 1 pemotongan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi orientabilitas dengan mencari pasangan searah tersembunyi setelah 1 pemotongan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Terkadang sebuah poligon tidak memiliki pasangan searah secara kasat mata atau setelah sekali potong baru tampak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konsistensi arah putaran muka poligon; bila satu pasang sisi tidak mungkin konsisten saat ditempel, permukaan TO.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kata abc a^{-1}b^{-1}c^{-1}: semua berlawanan arah; cek siklus sudut (1~3~2~4) menghasilkan V=2, E=3, F=1 → χ=0 (Torus T^2). Latihan: Apa tanda bahwa sebuah permukaan adalah TO meski satu kata sudah diuji? Kunci: jika setelah reduksi muncul pasangan x ... x berpangkat sama.</p>
  <h4>Batas Cakupan</h4><p>Metode identifikasi praktis.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengambil kesimpulan O hanya karena dua huruf pertama berlawanan tanda.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada mengenali permukaan dari model poligon: Menyusun langkah lengkap dari kata mentah hingga nama permukaan normal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun langkah lengkap dari kata mentah hingga nama permukaan normal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun langkah lengkap dari kata mentah hingga nama permukaan normal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Skema 4 langkah: (1) pastikan tiap huruf muncul 2x; (2) hitung V, E, F=1 dan χ; (3) tentukan O/TO; (4) terapkan 2-2g atau 2-k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan hasil sebagai pasangan (Bentuk Normal, χ).</p>
  <h4>Contoh &amp; latihan</h4><p>Kata aabbcc (panjang 6): V=1, E=3, F=1 → χ=-1, TO → k = 2-(-1) = 3 → N_3. Latihan: Tentukan bentuk normal dari aabbccdd. Kunci: V=1, E=4, F=1 → χ=-2, TO → N_4.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kata permukaan tertutup tunggal.</p>
  <h4>Keterkaitan</h4><p>Digunakan penuh di Bab 13 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang kata sebagai E tanpa membaginya dengan 2.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada mengenali permukaan dari model poligon: Format lembar kerja pelacakan kelas sudut poligon</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi format lembar kerja pelacakan kelas sudut poligon secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Format lembar kerja pelacakan kelas sudut poligon Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Labeli tiap sudut berurutan s_1, ..., s_{2E}; tuliskan relasi kesetaraan dari tiap pasang sisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan menjadi kelas ekivalensi saling lepas untuk mendapatkan nilai V eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada aa^{-1}bb^{-1}: s_1~s_3 (dari a), s_2 (dari ujung a dan awal b), s_4 (dari ujung b) → 3 kelas sudut (V=3, E=2, F=1 → χ=2, S^2). Latihan: Berapa V untuk aabb? Kunci: V = 1.</p>
  <h4>Batas Cakupan</h4><p>Lembar kerja terstruktur.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Berhenti menggabungkan kelas sudut padahal masih ada transitivitas (misal 1~2 dan 2~3 harus digabung jadi 1~2~3).</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada mengenali permukaan dari model poligon: Latihan cepat menentukan identitas dari 3 kata 4-sisi: aba^{-1}b^{-1}, abab, abab^{-1}</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan cepat menentukan identitas dari 3 kata 4-sisi: aba^{-1}b^{-1}, abab, abab^{-1} secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan cepat menentukan identitas dari 3 kata 4-sisi: aba^{-1}b^{-1}, abab, abab^{-1} Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga kata 4-sisi memiliki E = 2 dan F = 1, sehingga seluruh perbedaan ditentukan oleh V dan O/TO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung V dan cek tanda pangkat tiap kata.</p>
  <h4>Contoh &amp; latihan</h4><p>aba^{-1}b^{-1}: V=1, χ=0, O → T^2. abab: V=2, χ=1, TO → RP^2. abab^{-1}: V=1, χ=0, TO → K. Latihan: Cek mengapa abab memiliki V = 2. Kunci: relasi sudut membagi 4 sudut menjadi {1,3} dan {2,4}.</p>
  <h4>Batas Cakupan</h4><p>Latihan 4 sisi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 menuju perhitungan genus Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua kata 4 sisi tanpa invers pasti memiliki V = 1.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Menghitung genus</h2></summary>
<p><strong>Catatan:</strong> Menghitung genus orientabel g dan genus tak orientabel k dari χ dan bentuk normal.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada menghitung genus: Menghitung g = (2 - χ)/2 dan k = 2 - χ untuk beragam nilai χ</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung g = (2 - χ)/2 dan k = 2 - χ untuk beragam nilai χ secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung g = (2 - χ)/2 dan k = 2 - χ untuk beragam nilai χ Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Genus orientabel g = jumlah pegangan torus pada Σ_g; genus tak orientabel k = jumlah tutup silang (crosscap) RP^2 pada N_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus sesuai status orientabilitas: O → g = (2-χ)/2; TO → k = 2-χ.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika O dan χ = -4: g = (2-(-4))/2 = 3 (Σ_3). Jika TO dan χ = -4: k = 2-(-4) = 6 (N_6). Latihan: Hitung g untuk Σ_g dengan χ = -10. Kunci: g = 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup genus graf (milik Matematika Diskrit).</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4F dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus (2-χ)/2 untuk permukaan tak orientabel.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada menghitung genus: Cek paritas wajib: permukaan orientabel tertutup selalu memiliki χ genap</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek paritas wajib: permukaan orientabel tertutup selalu memiliki χ genap secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek paritas wajib: permukaan orientabel tertutup selalu memiliki χ genap Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>χ = 2 - 2g selalu genap; jika g bukan bilangan bulat, berarti permukaan bukan orientabel tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji (2 - χ) mod 2 == 0 saat mengklaim orientabel.</p>
  <h4>Contoh &amp; latihan</h4><p>χ = -3 tidak mungkin berasal dari permukaan orientabel tertutup karena (2-(-3))/2 = 2,5 (bukan bulat); pasti N_5. Latihan: Apakah χ = 0 boleh berasal dari keduanya? Kunci: ya (Σ_1 dan N_2).</p>
  <h4>Batas Cakupan</h4><p>Uji paritas cepat.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 10A.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan g = 2,5 menjadi 3 alih-alih menyadari permukaan tersebut tak orientabel.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada menghitung genus: Hubungan genus pada jumlahan terhubung: g(Σ_a # Σ_b) = a + b dan k(N_a # N_b) = a + b</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi hubungan genus pada jumlahan terhubung: g(σ_a # σ_b) = a + b dan k(n_a # n_b) = a + b secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Hubungan genus pada jumlahan terhubung: g(Σ_a # Σ_b) = a + b dan k(N_a # N_b) = a + b Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kasus campuran: genus tak orientabel dari Σ_g # N_k adalah k_total = 2g + k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan jumlah pegangan dan tutup silang menggunakan konversi 1 pegangan = 2 tutup silang bila ada faktor TO.</p>
  <h4>Contoh &amp; latihan</h4><p>Σ_2 # Σ_3 = Σ_5 (g=5). Σ_2 # N_1 = N_5 (k = 2(2)+1 = 5). Latihan: Berapa k_total dari Σ_1 # N_2? Kunci: 2(1)+2 = 4 (N_4).</p>
  <h4>Batas Cakupan</h4><p>Sifat aditif genus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dengan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan 2 + 1 = 3 untuk Σ_2 # N_1.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada menghitung genus: Menuliskan genus beserta jenisnya (orientabel vs tak orientabel)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menuliskan genus beserta jenisnya (orientabel vs tak orientabel) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menuliskan genus beserta jenisnya (orientabel vs tak orientabel) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan penulisan tegas 'genus orientabel g = ...' atau 'genus tak orientabel k = ...'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan χ sebagai bukti balik perhitungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 'Σ_3 (genus orientabel g = 3, χ = -4).' Latihan: Tulis untuk Botol Klein. Kunci: 'N_2 (genus tak orientabel k = 2, χ = 0).'</p>
  <h4>Batas Cakupan</h4><p>Standar notasi buku.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 11 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis hanya 'genus = 2' tanpa membedakan torus berlubang dua vs botol Klein.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada menghitung genus: Latihan mencari genus dari selang nilai V, E, F pada triangulasi tertutup</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan mencari genus dari selang nilai v, e, f pada triangulasi tertutup secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan mencari genus dari selang nilai V, E, F pada triangulasi tertutup Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §78).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada triangulasi penuh (setiap muka segitiga dan tanpa batas), 3F = 2E sehingga χ = V - E/3.</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan V, E, F ke χ, cek O/TO, lalu hitung g atau k.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah triangulasi orientabel torus minimal (Császár) memiliki V=7, E=21, F=14 → χ = 7-21+14 = 0 → g = 1. Latihan: Cek 3F = 2E pada triangulasi tersebut. Kunci: 3(14) = 42 = 2(21).</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk triangulasi segitiga murni.</p>
  <h4>Keterkaitan</h4><p>Memperkaya aplikasi Bab 4 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 3F = 2E pada poligon segi empat atau segi delapan.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa klasifikasi pada menghitung genus: Pengecekan balik g ≥ 0 dan k ≥ 1 serta kesesuaiannya dengan χ ≤ 2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pengecekan balik g ≥ 0 dan k ≥ 1 serta kesesuaiannya dengan χ ≤ 2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pengecekan balik g ≥ 0 dan k ≥ 1 serta kesesuaiannya dengan χ ≤ 2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas domain: g ∈ {0, 1, 2, ...} dan k ∈ {1, 2, 3, ...}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak solusi negatif seperti g = -1 atau k = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai k = 0 tidak terdefinisi pada keluarga N_k (χ=2 milik Σ_0 = S^2 yang orientabel). Latihan: Mengapa χ = 2 tidak punya padanan tak orientabel? Kunci: karena k wajib ≥ 1 sehingga χ_TO maks = 2 - 1 = 1.</p>
  <h4>Batas Cakupan</h4><p>Cek batas domain.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan N_0 sebagai permukaan tak orientabel.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Tabel permukaan dan invariannya</h2></summary>
<p><strong>Catatan:</strong> Merangkum seluruh permukaan kompak utama beserta bentuk normal dan invariannya.</p>
  <details>
  <summary><h3>A. Kolom permukaan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Kolom permukaan pada tabel permukaan dan invariannya: Standarisasi penamaan, simbol Σ_g / N_k, dan kata poligonal acuan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi standarisasi penamaan, simbol σ_g / n_k, dan kata poligonal acuan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Standarisasi penamaan, simbol Σ_g / N_k, dan kata poligonal acuan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom: Nama Umum | Simbol | Kata Normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun urut dari χ terbesar (2) ke terkecil (-2) dan pisahkan kelompok O vs TO.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelompok O: S^2 (Σ_0), T^2 (Σ_1), 2-torus (Σ_2). Kelompok TO: RP^2 (N_1), Botol Klein (N_2), N_3, N_4. Latihan: Permukaan mana yang selalu menjadi baris pertama tabel O? Kunci: Bola S^2 (Σ_0).</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi standar.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 2, 5, 7, dan 8.</p>
  <h4>Kesalahan umum</h4><p>Mencampur permukaan berbatas ke dalam tabel permukaan tertutup tanpa kolom r.</p>
  </details>
  <details>
  <summary><h3>B. Kolom genus, orientabilitas, Euler</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Kolom genus, orientabilitas, Euler pada tabel permukaan dan invariannya: Penyelarasan tiga kolom invarian inti beserta rumus balik χ</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi penyelarasan tiga kolom invarian inti beserta rumus balik χ secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Penyelarasan tiga kolom invarian inti beserta rumus balik χ Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom: O/TO | Genus (g atau k) | χ = V - E + F | r (batas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tegas r = 0 untuk seluruh permukaan tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T^2: O | g=1 | χ=0 | r=0. Botol Klein K: TO | k=2 | χ=0 | r=0. Latihan: Mengapa kolom r penting ditambahkan saat menampilkan Pita Möbius? Kunci: karena pita Möbius memiliki r=1 (berbatas).</p>
  <h4>Batas Cakupan</h4><p>Struktur kolom baku.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3D dan 10D.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan keterangan apakah genus merupakan g atau k.</p>
  </details>
  <details>
  <summary><h3>C. Contoh pengisian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Contoh pengisian pada tabel permukaan dan invariannya: Tabel lengkap 8 baris (S^2, T^2, Σ_2, RP^2, K, N_3, Cakram, Pita Möbius)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi tabel lengkap 8 baris (s^2, t^2, σ_2, rp^2, k, n_3, cakram, pita möbius) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Tabel lengkap 8 baris (S^2, T^2, Σ_2, RP^2, K, N_3, Cakram, Pita Möbius) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>S^2 (O, g=0, χ=2, r=0); T^2 (O, g=1, χ=0, r=0); Σ_2 (O, g=2, χ=-2, r=0); RP^2 (TO, k=1, χ=1, r=0); K (TO, k=2, χ=0, r=0); N_3 (TO, k=3, χ=-1, r=0); D^2 (O, -, χ=1, r=1); Möbius (TO, -, χ=0, r=1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi setiap baris terhadap rumus χ = 2-2g atau 2-k (untuk r=0).</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 6 permukaan tertutup memenuhi rumus; dua permukaan berbatas ditandai r=1. Latihan: Tambahkan baris untuk silinder. Kunci: O | χ=0 | r=2.</p>
  <h4>Batas Cakupan</h4><p>Tabel referensi utama buku.</p>
  <h4>Keterkaitan</h4><p>Acuan Bab 14–18.</p>
  <h4>Kesalahan umum</h4><p>Menulis χ = 2 untuk cakram D^2.</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Memeriksa hasil pada tabel permukaan dan invariannya: Audit keunikan baris: tidak ada dua baris r=0 yang memiliki (O/TO, χ) sama</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi audit keunikan baris: tidak ada dua baris r=0 yang memiliki (o/to, χ) sama secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Audit keunikan baris: tidak ada dua baris r=0 yang memiliki (O/TO, χ) sama Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan teorema klasifikasi, pasangan (O/TO, χ) unik untuk tiap permukaan kompak terhubung tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ulang tiap baris agar bebas duplikasi kelas.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 (O, 0) dan K (TO, 0) berbeda pada kolom O/TO sehingga tidak duplikat. Latihan: Apa jadinya bila N_2 dan K dimasukkan terpisah? Kunci: duplikasi kelas karena keduanya identik.</p>
  <h4>Batas Cakupan</h4><p>Audit tabel internal.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan Botol Klein dan RP^2 # RP^2 sebagai dua baris kelas berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa klasifikasi pada tabel permukaan dan invariannya: Panduan menggunakan tabel sebagai kunci determinasi permukaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi panduan menggunakan tabel sebagai kunci determinasi permukaan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Panduan menggunakan tabel sebagai kunci determinasi permukaan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan lookup: cek r → cek O/TO → cek χ → baca nama dan bentuk normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan tiga invarian secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Objek tertutup (r=0), tak orientabel (TO), χ=-1 → langsung mengarah ke baris N_3 = T^2 # RP^2. Latihan: Tentukan baris untuk r=0, O, χ=-2. Kunci: Σ_2 (2-torus).</p>
  <h4>Batas Cakupan</h4><p>Panduan pemakaian tabel.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 menuju Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Mencari nilai χ terlebih dulu tanpa memeriksa r (batas).</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kesalahan umum klasifikasi</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi tiga kekeliruan klasik dalam klasifikasi permukaan beserta perbaikannya.</p>
  <details>
  <summary><h3>A. Mencampur genus dan jumlah lubang pada gambar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Mencampur genus dan jumlah lubang pada gambar pada kesalahan umum klasifikasi: Membedakan genus g (lubang pegangan) dari jumlah lubang cakram r (batas)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membedakan genus g (lubang pegangan) dari jumlah lubang cakram r (batas) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membedakan genus g (lubang pegangan) dari jumlah lubang cakram r (batas) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Bola berlubang 1 cakram = cakram D^2 (g=0, r=1, χ=1); torus punya 1 lubang pegangan tetapi r=0 (batas kosong).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa apakah permukaan tertutup (r=0) atau terbuka/berbatas (r lebih dari 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bola yang dipotong 2 cakram menjadi silinder (r=2, χ=0), bukan torus (g=1, r=0, χ=0). Latihan: Berapa r dan g pada permukaan donat utuh? Kunci: g=1, r=0.</p>
  <h4>Batas Cakupan</h4><p>Koreksi konseptual.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyebut bola berlubang dua sebagai permukaan bergenus 1.</p>
  </details>
  <details>
  <summary><h3>B. Salah menjumlah terhubung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Salah menjumlah terhubung pada kesalahan umum klasifikasi: Mengoreksi kesalahan χ(M # N) = χ(M) + χ(N) dan kesalahan T^2 # RP^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mengoreksi kesalahan χ(m # n) = χ(m) + χ(n) dan kesalahan t^2 # rp^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengoreksi kesalahan χ(M # N) = χ(M) + χ(N) dan kesalahan T^2 # RP^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua kesalahan umum: lupa mengurangkan 2 pada χ dan tidak mereduksi T^2 # RP^2 menjadi 3 RP^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan χ(M # N) = χ(M) + χ(N) - 2 dan k_total = 2g + k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Σ_1 # N_1: χ = 0 + 1 - 2 = -1, bukan 1; hasilnya N_3 (bukan Σ_1 # N_1). Latihan: Koreksi klaim χ(T^2 # T^2) = 0. Kunci: seharusnya 0 + 0 - 2 = -2 (Σ_2).</p>
  <h4>Batas Cakupan</h4><p>Koreksi aljabar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan indeks g dan k mentah-mentah tanpa faktor 2 pada g.</p>
  </details>
  <details>
  <summary><h3>C. Mengabaikan orientabilitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Mengabaikan orientabilitas pada kesalahan umum klasifikasi: Menunjukkan bahaya menentukan kelas permukaan hanya dari karakteristik Euler χ</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menunjukkan bahaya menentukan kelas permukaan hanya dari karakteristik euler χ secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahaya menentukan kelas permukaan hanya dari karakteristik Euler χ Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat genap χ ≤ 0, selalu terdapat tepat DUA permukaan kompak tertutup berbeda (Σ_g dan N_{2g}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu lampirkan pemeriksaan orientabilitas (pasangan huruf searah / pita Möbius) sebelum menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>χ = -2 bisa Σ_2 (O) maupun N_4 (TO). Tanpa cek orientabilitas, klasifikasi gagal membedakan keduanya. Latihan: Untuk χ = -4, sebutkan dua kelas berbeda yang berbagi χ tersebut. Kunci: Σ_3 (O) dan N_6 (TO).</p>
  <h4>Batas Cakupan</h4><p>Koreksi logika.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan semua poligon dengan χ = 0 sebagai torus.</p>
  </details>
  <details>
  <summary><h3>D. Cara memperbaiki</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Cara memperbaiki pada kesalahan umum klasifikasi: Checklist tiga langkah audit sebelum menyatakan klasifikasi permukaan final</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi checklist tiga langkah audit sebelum menyatakan klasifikasi permukaan final secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Checklist tiga langkah audit sebelum menyatakan klasifikasi permukaan final Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah: (1) pastikan r=0; (2) verifikasi V, E, F=1 dan χ = V - E + F; (3) uji orientabilitas O/TO dan konversi ke Σ_g atau N_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan ulang ketiga cek bila muncul angka χ ganjil untuk O atau χ lebih dari 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan checklist ini, salah klasifikasi Botol Klein sebagai torus langsung terdeteksi pada langkah 3 (adanya pasangan searah). Latihan: Perbaikan utama bila mendapat χ = 1 pada permukaan orientabel? Kunci: periksa ulang V (kemungkinan salah lacak sudut) atau cek apakah sebenarnya TO (RP^2).</p>
  <h4>Batas Cakupan</h4><p>Prosedur audit.</p>
  <h4>Keterkaitan</h4><p>Menyatukan perbaikan Bab 12 untuk latihan Bab 13–18.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti nama akhir tanpa menghitung ulang kelas sudut V.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Mencatat hasil pada kesalahan umum klasifikasi: Log audit koreksi klasifikasi sebelum dan sesudah pemeriksaan</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi log audit koreksi klasifikasi sebelum dan sesudah pemeriksaan secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Log audit koreksi klasifikasi sebelum dan sesudah pemeriksaan Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Format log: Kata Poligon | Klaim Salah | Akar Masalah | Klasifikasi Benar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat bukti numerik (V, E, F, χ, O/TO) yang mendukung koreksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Log: abab^{-1} | Torus (χ=0) | Mengabaikan a...a searah | Botol Klein N_2 (TO, χ=0). Latihan: Mengapa log ini membantu belajar? Kunci: menegaskan pola kesalahan yang paling sering terulang.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 menuju latihan Bab 13–18.</p>
  <h4>Keterkaitan</h4><p>Keterlacakan proses.</p>
  <h4>Kesalahan umum</h4><p>Menghapus catatan kesalahan pelacakan sudut.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Latihan model poligon</h2></summary>
<p><strong>Catatan:</strong> Latihan terhitung menentukan V, E, F, χ, dan kelas untuk poligon 4 sisi dan 6 sisi.</p>
  <details>
  <summary><h3>A. Soal empat sisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Soal empat sisi pada latihan model poligon: Identifikasi dua kata 4 sisi: aba^{-1}b^{-1} dan aabb</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi identifikasi dua kata 4 sisi: aba^{-1}b^{-1} dan aabb secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Identifikasi dua kata 4 sisi: aba^{-1}b^{-1} dan aabb Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua kata memiliki panjang 4 (E=2, F=1); uji V dan orientabilitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lacak 4 sudut poligon satu per satu sesuai aturan identifikasi panah.</p>
  <h4>Contoh &amp; latihan</h4><p>aba^{-1}b^{-1}: V=1, E=2, F=1 → χ=0, O → T^2. aabb: V=1, E=2, F=1 → χ=0, TO → N_2 (Botol Klein). Latihan: Hitung V, E, F, χ untuk aa^{-1}bb^{-1}. Kunci: V=3, E=2, F=1 → χ=2, O → S^2.</p>
  <h4>Batas Cakupan</h4><p>Poligon 4 sisi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan semua persegi berpenempelan selalu menghasilkan V = 1.</p>
  </details>
  <details>
  <summary><h3>B. Soal enam sisi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Soal enam sisi pada latihan model poligon: Identifikasi dua kata 6 sisi: aabbcc dan abc a^{-1}b^{-1}c^{-1}</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi identifikasi dua kata 6 sisi: aabbcc dan abc a^{-1}b^{-1}c^{-1} secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Identifikasi dua kata 6 sisi: aabbcc dan abc a^{-1}b^{-1}c^{-1} Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang 6 (E=3, F=1); periksa perbedaan jumlah kelas sudut V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 6 label sudut s_1 sampai s_6 lalu gabungkan kelas ekivalensi.</p>
  <h4>Contoh &amp; latihan</h4><p>aabbcc: V=1, E=3, F=1 → χ=-1, TO → N_3. abc a^{-1}b^{-1}c^{-1}: relasi sudut menghasilkan V=2, E=3, F=1 → χ=0, O → T^2. Latihan: Mengapa kedua poligon 6 sisi ini berbeda χ? Kunci: V berbeda (1 vs 2).</p>
  <h4>Batas Cakupan</h4><p>Poligon 6 sisi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Menebak V = 1 untuk seluruh poligon 6 sisi.</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Soal campuran pada latihan model poligon: Uji 1 kata berbatas (abcb) dan 1 kata tertutup (abccba^{-1})</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji 1 kata berbatas (abcb) dan 1 kata tertutup (abccba^{-1}) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji 1 kata berbatas (abcb) dan 1 kata tertutup (abccba^{-1}) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Deteksi huruf tunggal sebagai batas sebelum menghitung χ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa frekuensi tiap huruf terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>abcb: a dan c muncul sekali (berbatas, b searah → pita Möbius, TO, χ=0, r=1). abccba^{-1}: semua muncul 2x (V=2, E=3, F=1 → χ=0, TO karena cc searah → N_2 Botol Klein). Latihan: Tentukan nilai r kedua kata. Kunci: r=1 dan r=0.</p>
  <h4>Batas Cakupan</h4><p>Campuran berbatas dan tertutup.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3E dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung memasukkan kata berbatas ke rumus Σ_g atau N_k.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Pembahasan pada latihan model poligon: Pembahasan cek silang seluruh pelacakan sudut Subbab A–C</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pembahasan cek silang seluruh pelacakan sudut subbab a–c secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pembahasan cek silang seluruh pelacakan sudut Subbab A–C Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji ulang setiap relasi sudut (s_i ~ s_j) secara transitif dan cek konsistensi χ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai χ terhadap tabel acuan Bab 11C.</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh 6 hasil cocok terhadap batas χ ≤ 2 dan paritas O/TO. Latihan: Cek ulang apakah abccba^{-1} memiliki V=2 dan TO. Kunci: benar (χ = 2-3+1 = 0, TO → N_2).</p>
  <h4>Batas Cakupan</h4><p>Audit latihan.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 13A–C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu sisi saat melacak transitivitas sudut.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada latihan model poligon: Latihan memotong poligon 4 sisi menjadi dua segitiga dengan 1 diagonal d</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan memotong poligon 4 sisi menjadi dua segitiga dengan 1 diagonal d secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan memotong poligon 4 sisi menjadi dua segitiga dengan 1 diagonal d Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Subdivisi diagonal d menambah E dan F masing-masing 1 sambil menjaga V dan χ tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dua kata segitiga baru dan hitung V, E, F gabungannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus aba^{-1}b^{-1} dibagi diagonal d: V=1, E=3 (a,b,d), F=2 → χ = 1-3+2 = 0 (identik). Latihan: Lakukan hal sama pada RP^2 kata aabb? Kunci: untuk K (aabb), V=1, E=3, F=2 → χ = 0.</p>
  <h4>Batas Cakupan</h4><p>Validasi subdivisi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung diagonal d sebagai dua rusuk berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa klasifikasi pada latihan model poligon: Audit akhir seluruh hasil Bab 13 terhadap pasangan (r, O/TO, χ)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi audit akhir seluruh hasil bab 13 terhadap pasangan (r, o/to, χ) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Audit akhir seluruh hasil Bab 13 terhadap pasangan (r, O/TO, χ) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan setiap jawaban menyebut lengkap (r, O/TO, χ, bentuk normal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek satu per satu jawaban A–C menggunakan kunci determinasi Bab 11E.</p>
  <h4>Contoh &amp; latihan</h4><p>Semua 6 soal teridentifikasi tanpa ambiguitas. Latihan: Sebutkan 1 hasil yang menunjukkan bahwa poligon 6 sisi masih bisa menghasilkan torus T^2. Kunci: abc a^{-1}b^{-1}c^{-1} (Bab 13B).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 menuju Bab 14.</p>
  <h4>Keterkaitan</h4><p>Validasi akhir latihan.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis nama permukaan tanpa nilai χ.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Latihan jumlahan terhubung</h2></summary>
<p><strong>Catatan:</strong> Latihan menghitung hasil Σ_g dan N_k dari berbagai kombinasi jumlahan terhubung.</p>
  <details>
  <summary><h3>A. Soal dua torus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Soal dua torus pada latihan jumlahan terhubung: Menghitung T^2 # T^2 dan perluasannya Σ_2 # Σ_3</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung t^2 # t^2 dan perluasannya σ_2 # σ_3 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung T^2 # T^2 dan perluasannya Σ_2 # Σ_3 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada keluarga orientabel murni, g dijumlahkan langsung: Σ_a # Σ_b = Σ_{a+b}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dengan rumus χ(M # N) = χ(M) + χ(N) - 2.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 # T^2 = Σ_2 (χ = 0+0-2 = -2). Σ_2 # Σ_3 = Σ_5 (χ = -2 + (-4) - 2 = -8). Latihan: Hitung χ dari Σ_4 # Σ_1. Kunci: 2 - 2(5) = -8.</p>
  <h4>Batas Cakupan</h4><p>Faktor orientabel murni.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi 2 dua kali saat menghitung χ(Σ_2 # Σ_3).</p>
  </details>
  <details>
  <summary><h3>B. Soal torus dan bidang projektif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Soal torus dan bidang projektif pada latihan jumlahan terhubung: Menghitung T^2 # RP^2 dan Σ_2 # N_2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung t^2 # rp^2 dan σ_2 # n_2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung T^2 # RP^2 dan Σ_2 # N_2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi tiap torus menjadi 2 RP^2: Σ_g # N_k = N_{2g+k}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi χ kedua sisi persamaan sama persis.</p>
  <h4>Contoh &amp; latihan</h4><p>T^2 # RP^2 = N_3 (χ = 0+1-2 = -1 = 2-3). Σ_2 # N_2 = N_6 (χ = -2+0-2 = -4 = 2-6). Latihan: Sederhanakan Σ_3 # K. Kunci: K = N_2 → N_{6+2} = N_8 (χ = -6).</p>
  <h4>Batas Cakupan</h4><p>Kombinasi campuran O # TO.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Teorema Dyck Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menulis Σ_2 # N_2 sebagai N_4 (lupa faktor 2 pada g=2).</p>
  </details>
  <details>
  <summary><h3>C. Soal campuran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Soal campuran pada latihan jumlahan terhubung: Menyederhanakan ekspresi panjang S^2 # T^2 # K # RP^2 # S^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyederhanakan ekspresi panjang s^2 # t^2 # k # rp^2 # s^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyederhanakan ekspresi panjang S^2 # T^2 # K # RP^2 # S^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Buang seluruh elemen identitas S^2 terlebih dahulu, lalu konversi ke N_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi g total dan k total, lalu hitung 2g + k.</p>
  <h4>Contoh &amp; latihan</h4><p>Buang S^2 → T^2 (g=1) # K (k=2) # RP^2 (k=1) = N_{2(1)+2+1} = N_5 (χ = 2-5 = -3). Latihan: Hitung χ dari Σ_1 # N_1 # N_1 # S^2. Kunci: N_4 (χ = -2).</p>
  <h4>Batas Cakupan</h4><p>Sederhana & cepat.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 5 & 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S^2 menurunkan χ sebesar 2 saat disambung.</p>
  </details>
  <details>
  <summary><h3>D. Pembahasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Pembahasan pada latihan jumlahan terhubung: Verifikasi dua cara (via bentuk normal vs via rumus Euler) pada Subbab A–C</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi verifikasi dua cara (via bentuk normal vs via rumus euler) pada subbab a–c secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Verifikasi dua cara (via bentuk normal vs via rumus Euler) pada Subbab A–C Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Cara 1: gunakan aturan 2g + k. Cara 2: hitung χ langsung dengan mengurang 2 setiap tanda #.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kedua cara wajib menghasilkan angka χ identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Subbab C ada 4 tanda # (lima suku: 2+0+0+1+2 = 5) → χ = 5 - 4(2) = -3 (cocok tepat dengan N_5). Latihan: Cek ulang Σ_2 # N_2 via jumlah tanda #. Kunci: χ = -2 + 0 - 2 = -4 (cocok dengan N_6).</p>
  <h4>Batas Cakupan</h4><p>Audit dua arah.</p>
  <h4>Keterkaitan</h4><p>Mengoreksi Bab 14A–C.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung banyak tanda # pada ekspresi panjang.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa klasifikasi pada latihan jumlahan terhubung: Pastikan hasil akhir selalu dalam bentuk Σ_g atau N_k tunggal (bukan campuran)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pastikan hasil akhir selalu dalam bentuk σ_g atau n_k tunggal (bukan campuran) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pastikan hasil akhir selalu dalam bentuk Σ_g atau N_k tunggal (bukan campuran) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk akhir standar tidak pernah menyisakan tanda #.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah masih ada kombinasi Σ # N yang belum disederhanakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jawaban 'T^2 # RP^2' belum selesai; bentuk normal finalnya adalah N_3. Latihan: Apakah bentuk 'N_2 # N_3' sudah final? Kunci: belum, sederhanakan menjadi N_5.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 menuju soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4><p>Disiplin notasi.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan jawaban berhenti pada bentuk terfaktor.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Soal cerita mengenali permukaan dari keterangan</h2></summary>
<p><strong>Catatan:</strong> Menerapkan klasifikasi permukaan dari deskripsi verbal tanpa gambar atau kata poligonal.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Membaca data pada soal cerita mengenali permukaan dari keterangan: Mengekstrak r, O/TO, dan informasi triangulasi (V, E, F) dari narasi soal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mengekstrak r, o/to, dan informasi triangulasi (v, e, f) dari narasi soal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengekstrak r, O/TO, dan informasi triangulasi (V, E, F) dari narasi soal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §78).</p>
  <h4>Definisi &amp; notasi</h4><p>Narasi: sebuah permukaan tertutup terhubung (r=0) memuat pita Möbius dan memiliki triangulasi dengan V=9, E=27, F=18.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kata kunci: 'tertutup' (r=0), 'memuat pita Möbius' (TO), dan angka V, E, F.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari data soal: r=0, TO, V=9, E=27, F=18. Latihan: Cek apakah 3F = 2E terpenuhi. Kunci: 3(18) = 54 = 2(27) (valid sebagai triangulasi).</p>
  <h4>Batas Cakupan</h4><p>Data verbal ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan Bab 1, 4, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan kata kunci 'memuat pita Möbius' di dalam paragraf.</p>
  </details>
  <details>
  <summary><h3>B. Menyusun model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Menyusun model pada soal cerita mengenali permukaan dari keterangan: Menghitung χ dan menentukan keluarga bentuk normal N_k dari data soal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menghitung χ dan menentukan keluarga bentuk normal n_k dari data soal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menghitung χ dan menentukan keluarga bentuk normal N_k dari data soal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>χ = V - E + F = 9 - 27 + 18 = 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan r=0, TO, dan χ=0 untuk mencari indeks k = 2 - χ.</p>
  <h4>Contoh &amp; latihan</h4><p>k = 2 - 0 = 2 → N_2 (Botol Klein, setara RP^2 # RP^2). Latihan: Jika ada keterangan tambahan 'tanpa pita Möbius (orientabel)', permukaan apa jadinya? Kunci: Σ_1 (Torus T^2).</p>
  <h4>Batas Cakupan</h4><p>Kasus identifikasi langsung.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 11E.</p>
  <h4>Kesalahan umum</h4><p>Menebak permukaan sebagai torus hanya karena χ = 0.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada soal cerita mengenali permukaan dari keterangan: Menyampaikan identitas permukaan beserta implikasi penanamannya di R^3</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyampaikan identitas permukaan beserta implikasi penanamannya di r^3 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyampaikan identitas permukaan beserta implikasi penanamannya di R^3 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §74).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena Botol Klein (N_2) tertutup dan tak orientabel, ia tidak dapat ditanam di R^3 tanpa potong-diri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis simpulan yang memuat nama normal, χ, orientabilitas, dan sifat embedding.</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan yang dideskripsikan adalah Botol Klein N_2 (TO, χ=0, r=0), dengan kata poligonal normal aabb. Latihan: Berapa banyak rusuk E pada poligon normal tunggal N_2? Kunci: E = 2 (persegi).</p>
  <h4>Batas Cakupan</h4><p>Simpulan ringkas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menyebut permukaan tersebut sebagai pita Möbius (padahal soal jelas menyebut tertutup r=0).</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Memeriksa pada soal cerita mengenali permukaan dari keterangan: Uji balik apakah N_2 memiliki kemungkinan triangulasi V=9, E=27, F=18</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi uji balik apakah n_2 memiliki kemungkinan triangulasi v=9, e=27, f=18 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Uji balik apakah N_2 memiliki kemungkinan triangulasi V=9, E=27, F=18 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §78).</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat minimum triangulasi simpel untuk N_2 terpenuhi bila V ≥ 8 (karena (V-3)(V-4) ≥ 6(2-χ) = 12 → V=8 memberi 20 ≥ 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketaksamaan Heawood/triangulasi minimum agar data soal realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk V=9: (9-3)(9-4) = 30 ≥ 12, sangat layak ada triangulasi simpel N_2 dengan 9 titik. Latihan: Hitung χ balik dari N_2. Kunci: 2 - 2 = 0 (cocok).</p>
  <h4>Batas Cakupan</h4><p>Sanity check keberadaan triangulasi.</p>
  <h4>Keterkaitan</h4><p>Menjamin konsistensi soal.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa batas minimum titik V.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Mencatat hasil pada soal cerita mengenali permukaan dari keterangan: Mendokumentasikan penyelesaian soal cerita dalam satu blok arsip</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mendokumentasikan penyelesaian soal cerita dalam satu blok arsip secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan penyelesaian soal cerita dalam satu blok arsip Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §78).</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip: r=0 | TO | V=9, E=27, F=18 | χ=0 | k=2 | N_2 (Botol Klein).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat selalu langkah verifikasi 3F = 2E.</p>
  <h4>Contoh &amp; latihan</h4><p>Format ringkas siap dipakai ulang untuk soal sejenis. Latihan: Jika ada soal dengan r=0, O, χ=-2, tulis blok arsipnya. Kunci: r=0 | O | χ=-2 | g=2 | Σ_2 (2-torus).</p>
  <h4>Batas Cakupan</h4><p>Format catatan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 menuju Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghapus keterangan TO saat merangkum.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Menaksir genus dari ciri</h2></summary>
<p><strong>Catatan:</strong> Melatih estimasi cepat genus g atau k dari karakteristik Euler dan sifat geometris permukaan.</p>
  <details>
  <summary><h3>A. Contoh pembanding</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh pembanding pada menaksir genus dari ciri: Membandingkan dua permukaan ber-χ sama (-2) dengan orientabilitas berbeda</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membandingkan dua permukaan ber-χ sama (-2) dengan orientabilitas berbeda secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membandingkan dua permukaan ber-χ sama (-2) dengan orientabilitas berbeda Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Orientabel (Σ_2, g=2) vs Tak orientabel (N_4, k=4) keduanya memiliki χ = -2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pasangan rumus g = (2-χ)/2 dan k = 2-χ berdampingan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada χ = -2: g = 2 (dua pegangan torus), sedangkan k = 4 (empat tutup silang RP^2). Latihan: Bandingkan g dan k bila χ = -6. Kunci: g = 4 (Σ_4) dan k = 8 (N_8).</p>
  <h4>Batas Cakupan</h4><p>Perbandingan pasangan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Mengira g dan k bernilai sama untuk χ yang sama.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa kewajaran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa kewajaran pada menaksir genus dari ciri: Menggunakan hubungan k = 2g untuk mengecek hitungan cepat</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menggunakan hubungan k = 2g untuk mengecek hitungan cepat secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menggunakan hubungan k = 2g untuk mengecek hitungan cepat Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk nilai χ genap yang sama, genus tak orientabel selalu tepat dua kali genus orientabel (k = 2g).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi rasio k / g = 2 pada setiap χ ≤ 0 genap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada χ = 0: g=1, k=2 (rasio 2). Pada χ = -4: g=3, k=6 (rasio 2). Latihan: Cek rasio pada χ = -8. Kunci: g=5, k=10 (rasio 2, tepat).</p>
  <h4>Batas Cakupan</h4><p>Cek aljabar cepat.</p>
  <h4>Keterkaitan</h4><p>Mendukung Subbab 16A.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat χ genap untuk keberadaan g bulat.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada menaksir genus dari ciri: Menentukan batas bawah genus dari jumlah titik triangulasi minimal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menentukan batas bawah genus dari jumlah titik triangulasi minimal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menentukan batas bawah genus dari jumlah titik triangulasi minimal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §78).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari pertidaksamaan χ = V - E/3 ≥ 2 - C(V,2)/3 + ... diperoleh batas maksimum genus bagi V titik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk graf lengkap K_V, E ≤ V(V-1)/2 sehingga χ ≥ V - V(V-1)/6 = V(7-V)/6.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan V = 6 titik, χ ≥ 6(1)/6 = 1 → paling besar hanya bisa membentuk S^2 (χ=2) atau RP^2 (χ=1), mustahil membentuk torus (χ=0). Latihan: Berapa V minimum agar torus (χ=0) dapat ditriangulasi? Kunci: V = 7 (χ ≥ 0).</p>
  <h4>Batas Cakupan</h4><p>Batas kombinatorik triangulasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10E dengan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuat triangulasi torus simpel hanya dengan 5 titik.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada menaksir genus dari ciri: Menyusun tabel pasangan (χ, g, k) untuk χ dari 2 hingga -6</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun tabel pasangan (χ, g, k) untuk χ dari 2 hingga -6 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel pasangan (χ, g, k) untuk χ dari 2 hingga -6 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>χ=2: g=0, k=-; χ=1: g=-, k=1; χ=0: g=1, k=2; χ=-2: g=2, k=4; χ=-4: g=3, k=6; χ=-6: g=4, k=8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tanda '-' bila kelas tidak ada (χ ganjil untuk O, χ=2 untuk TO).</p>
  <h4>Contoh &amp; latihan</h4><p>Tabel memperlihatkan lompatan g sebesar +1 setiap χ turun 2, dan k sebesar +1 setiap χ turun 1. Latihan: Tambahkan baris χ = -5. Kunci: g = '-', k = 7.</p>
  <h4>Batas Cakupan</h4><p>Tabel acuan cepat.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengisi k = 0 pada baris χ = 2.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa model</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Latihan memeriksa model pada menaksir genus dari ciri: Latihan menaksir k atau g dari ciri '4 lubang pegangan pada bola'</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi latihan menaksir k atau g dari ciri '4 lubang pegangan pada bola' secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Latihan menaksir k atau g dari ciri '4 lubang pegangan pada bola' Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Menambahkan 1 pegangan (handle) menurunkan χ sebesar 2; menambah 1 tutup silang (crosscap) menurunkan χ sebesar 1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari χ(S^2) = 2, kurangi 2 per pegangan atau 1 per tutup silang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola ditambah 4 pegangan → χ = 2 - 4(2) = -6 (Σ_4, O). Bola ditambah 4 tutup silang → χ = 2 - 4(1) = -2 (N_4, TO). Latihan: Berapa χ dari bola ditambah 2 pegangan dan 1 tutup silang? Kunci: 2 - 4 - 1 = -3 (N_5, TO).</p>
  <h4>Batas Cakupan</h4><p>Latihan konstruksi intuitif.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi 1 saja saat menambahkan satu pegangan torus.</p>
  </details>
  <details>
  <summary><h3>F. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab F. Memeriksa klasifikasi pada menaksir genus dari ciri: Audit akhir taksiran genus agar selalu konsisten dengan jumlah pegangan/crosscap</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi audit akhir taksiran genus agar selalu konsisten dengan jumlah pegangan/crosscap secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Audit akhir taksiran genus agar selalu konsisten dengan jumlah pegangan/crosscap Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa kembali χ + 2g = 2 (untuk O) dan χ + k = 2 (untuk TO).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan balik hasil taksiran ke persamaan penutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Σ_4: -6 + 2(4) = 2 (tepat). Untuk N_5: -3 + 5 = 2 (tepat). Latihan: Cek ulang pasangan χ = -5, k = 7. Kunci: -5 + 7 = 2 (tepat).</p>
  <h4>Batas Cakupan</h4><p>Uji balik cepat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 menuju Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan cek balik χ + k = 2.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Klasifikasi dan pemodelan</h2></summary>
<p><strong>Catatan:</strong> Mengaitkan presentasi poligonal permukaan dengan pemodelan jaringan graf dan mesh 3D sederhana.</p>
  <details>
  <summary><h3>A. Contoh kasus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Contoh kasus pada klasifikasi dan pemodelan: Pemodelan mesh persegi panjang pada grafik komputer (wrapping tekstur torus)</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi pemodelan mesh persegi panjang pada grafik komputer (wrapping tekstur torus) secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Pemodelan mesh persegi panjang pada grafik komputer (wrapping tekstur torus) Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Peta tekstur persegi yang terhubung kiri-kanan dan atas-bawah secara topologis adalah torus T^2 (aba^{-1}b^{-1}).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek batas peta (tidak ada tepi yang menggantung) dan arah sambungan untuk menentukan permukaan hasil.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta permainan klasik yang 'keluar kanan masuk kiri, keluar atas masuk bawah' memiliki topologi tepat torus T^2 (χ=0, O). Latihan: Jika keluar kanan masuk kiri tetapi atas-bawah terbalik (seperti pita Möbius), permukaan apa itu? Kunci: Botol Klein K (N_2, χ=0, TO).</p>
  <h4>Batas Cakupan</h4><p>Aplikasi pemodelan topologis tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan relevansi Bab 2 dan Bab 7 di luar teori murni.</p>
  <h4>Kesalahan umum</h4><p>Mengira peta wrapping kiri-kanan dan atas-bawah adalah bola S^2.</p>
  </details>
  <details>
  <summary><h3>B. Memeriksa hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Memeriksa hasil pada klasifikasi dan pemodelan: Validasi kerapatan dan integritas mesh tertutup dengan rumus Euler V - E + F = 2 - 2g</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi validasi kerapatan dan integritas mesh tertutup dengan rumus euler v - e + f = 2 - 2g secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Validasi kerapatan dan integritas mesh tertutup dengan rumus Euler V - E + F = 2 - 2g Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Perangkat lunak pemodelan 3D menggunakan χ = V - E + F untuk mengecek adanya lubang atau salah normal pada mesh tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung V, E, F pada mesh segitiga; pastikan tidak ada rusuk yang hanya dipakai 1 segitiga (celah terbuka).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesh bola terkompak memiliki V=42, E=120, F=80 → χ = 42-120+80 = 2 (bebas celah, genus 0). Latihan: Jika mesh torus segitiga punya V=100 dan F=200, berapa jumlah rusuk E wajibnya? Kunci: E = 3F/2 = 300 (cek: 100-300+200 = 0).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi Euler.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4 dan Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orientasi segitiga (flip normal) yang membuat mesh menjadi tak orientabel secara lokal.</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada klasifikasi dan pemodelan: Peran dua invarian (O/TO, χ) dalam menjamin kebenaran topologis model sebelum simulasi</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi peran dua invarian (o/to, χ) dalam menjamin kebenaran topologis model sebelum simulasi secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Peran dua invarian (O/TO, χ) dalam menjamin kebenaran topologis model sebelum simulasi Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan sambungan sekecil satu sisi memutar orientasi mengubah torus T^2 menjadi Botol Klein.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit orientasi seluruh tepi berpasangan sebelum analisis lanjutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan pemeriksaan (O/TO, χ), model yang tampak identik di layar langsung terverifikasi bebas cacat topologis. Latihan: Mengapa cacat lubang kecil (r=1) dapat langsung terdeteksi dari χ? Kunci: χ turun 1 (dari 2 menjadi 1 pada bola).</p>
  <h4>Batas Cakupan</h4><p>Sintesis pemodelan.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek terapan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan tampilan visual layar saja tanpa mengecek χ.</p>
  </details>
  <details>
  <summary><h3>D. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Mencatat hasil pada klasifikasi dan pemodelan: Mendokumentasikan verifikasi Euler pada model mesh/peta</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi mendokumentasikan verifikasi euler pada model mesh/peta secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan verifikasi Euler pada model mesh/peta Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Hatcher, 2002, Ch. 1.2).</p>
  <h4>Definisi &amp; notasi</h4><p>Format: Nama Model | V | E | F | χ | O/TO | Status Integritas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai jelas bila ada celah (rusuk batas) pada model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peta Permainan T^2 | 1 | 2 | 1 | 0 | O | Tertutup valid. Latihan: Lengkapi untuk mesh bola 12 muka pentagonal (dodekahedron: V=20, E=30, F=12). Kunci: χ = 2 | O | Tertutup valid.</p>
  <h4>Batas Cakupan</h4><p>Format dokumentasi.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan jumlah rusuk batas terbuka.</p>
  </details>
  <details>
  <summary><h3>E. Memeriksa klasifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Memeriksa klasifikasi pada klasifikasi dan pemodelan: Cek batas akhir pemodelan: memastikan setiap objek terwakili oleh satu kelas normal</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi cek batas akhir pemodelan: memastikan setiap objek terwakili oleh satu kelas normal secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Cek batas akhir pemodelan: memastikan setiap objek terwakili oleh satu kelas normal Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Semua permukaan kompak terhubung tertutup berakhir tepat di Σ_g atau N_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan ulang tabel invarian Bab 11C.</p>
  <h4>Contoh &amp; latihan</h4><p>Model bola, torus, dan 2-torus berada di keluarga Σ_0, Σ_1, Σ_2 dengan χ = 2, 0, -2. Latihan: Apa kelas normal dari objek berbentuk huruf angka '8' berongga tertutup (permukaan pretzel)? Kunci: Σ_2 (genus 2, χ = -2).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 menuju kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Validasi model akhir.</p>
  <h4>Kesalahan umum</h4><p>Mengira pretzel 2 lubang memiliki χ = 0 seperti torus.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus model poligon segi delapan</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus lengkap klasifikasi model poligon 8 sisi (oktagon) dari pembacaan kata hingga laporan akhir.</p>
  <details>
  <summary><h3>A. Membaca data</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab A. Membaca data pada kajian kasus model poligon segi delapan: Membaca kata poligonal oktagon aba^{-1}b^{-1}cdc^{-1}d^{-1} beserta daftar 8 rusuk dan 8 sudut</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi membaca kata poligonal oktagon aba^{-1}b^{-1}cdc^{-1}d^{-1} beserta daftar 8 rusuk dan 8 sudut secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Membaca kata poligonal oktagon aba^{-1}b^{-1}cdc^{-1}d^{-1} beserta daftar 8 rusuk dan 8 sudut Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang kata = 8, terdiri dari 4 pasang huruf (a, b, c, d), masing-masing muncul tepat 2 kali dengan tanda berlawanan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat label rusuk dan sudut s_1 sampai s_8 searah jarum jam pada oktagon.</p>
  <h4>Contoh &amp; latihan</h4><p>F = 1 muka tunggal, E = 8/2 = 4 rusuk teridentifikasi, seluruh 4 pasangan memiliki pangkat +1 dan -1. Latihan: Apakah terdapat sisi batas (huruf tunggal)? Kunci: tidak ada (r = 0, permukaan tertutup).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus penutup Buku 29.</p>
  <h4>Keterkaitan</h4><p>Memakai kembali Bab 2C, Bab 4E, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung menebak oktagon selalu menghasilkan 2-torus tanpa melacak sudut (sebenarnya bergantung kata poligon!).</p>
  </details>
  <details>
  <summary><h3>B. Menganalisis</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab B. Menganalisis pada kajian kasus model poligon segi delapan: Melacak kesetaraan kedelapan sudut s_1 sampai s_8 dan menghitung χ</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi melacak kesetaraan kedelapan sudut s_1 sampai s_8 dan menghitung χ secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Melacak kesetaraan kedelapan sudut s_1 sampai s_8 dan menghitung χ Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §76).</p>
  <h4>Definisi &amp; notasi</h4><p>Pelacakan sudut dari keempat pasangan: a, b, c, d merangkai seluruh s_1 ~ s_2 ~ ... ~ s_8 menjadi tepat 1 kelas titik sudut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung V = 1, E = 4, F = 1 → χ = 1 - 4 + 1 = -2; cek orientabilitas (seluruh pasangan berlawanan).</p>
  <h4>Contoh &amp; latihan</h4><p>Tidak ada pasangan searah dan kata sudah berbentuk standar a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1} (orientabel). Latihan: Hitung g = (2 - χ)/2. Kunci: g = (2-(-2))/2 = 2.</p>
  <h4>Batas Cakupan</h4><p>Analisis eksak poligon.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4, 6, 8, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di V = 2 sehingga memperoleh χ = -1 (salah, karena mustahil untuk O tertutup).</p>
  </details>
  <details>
  <summary><h3>C. Menyimpulkan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab C. Menyimpulkan pada kajian kasus model poligon segi delapan: Menetapkan identitas oktagon sebagai 2-torus Σ_2 = T^2 # T^2</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menetapkan identitas oktagon sebagai 2-torus σ_2 = t^2 # t^2 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menetapkan identitas oktagon sebagai 2-torus Σ_2 = T^2 # T^2 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari teorema klasifikasi (O, χ = -2, r = 0), permukaan uniknya adalah Σ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsirkan secara geometris: oktagon tersebut adalah hasil pemotongan 2 torus yang disambung pada 1 lingkaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Identitas akhir: Σ_2 (genus orientabel g = 2, karakteristik Euler χ = -2, tanpa batas). Latihan: Jika kata oktagon diubah menjadi aabbccdd, apa identitas barunya? Kunci: V=1, E=4, F=1 → χ=-2, TO → N_4.</p>
  <h4>Batas Cakupan</h4><p>Simpulan definitif.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan Σ_2 (O) dengan N_4 (TO) karena sama-sama berasal dari oktagon ber-χ = -2.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab D. Menyusun laporan pada kajian kasus model poligon segi delapan: Menyusun ringkasan teknis satu halaman kajian kasus oktagon</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menyusun ringkasan teknis satu halaman kajian kasus oktagon secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menyusun ringkasan teknis satu halaman kajian kasus oktagon Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Isi laporan: gambar skema/kata poligonal, bukti r=0, tabel pelacakan sudut (V=1), perhitungan χ=-2, bukti orientabilitas, dan identitas Σ_2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan perbandingan singkat terhadap oktagon tak orientabel aabbccdd (N_4).</p>
  <h4>Contoh &amp; latihan</h4><p>Laporan menunjukkan dua oktagon berbeda menghasilkan dua permukaan berbeda pada χ = -2 (Σ_2 vs N_4), membuktikan pentingnya orientabilitas. Latihan: Mengapa contoh ini cocok menjadi kajian penutup buku? Kunci: merangkum seluruh invarian (r, V, E, F, χ, O/TO, g/k).</p>
  <h4>Batas Cakupan</h4><p>Struktur laporan ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 18A–C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan langkah pelacakan sudut dari laporan akhir.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab E. Mencatat hasil pada kajian kasus model poligon segi delapan: Menutup Blueprint Buku 29 dengan metadata arsip dan jembatan ke Buku 30</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai dan memverifikasi menutup blueprint buku 29 dengan metadata arsip dan jembatan ke buku 30 secara tepat menggunakan definisi, notasi, dan contoh terhitung.</p>
  <h4>Poin bahasan</h4><p>Menutup Blueprint Buku 29 dengan metadata arsip dan jembatan ke Buku 30 Dibahas langkah demi langkah beserta syarat berlakunya dan implikasi geometrisnya (Munkres, 2000, Ch. 12 §77).</p>
  <h4>Definisi &amp; notasi</h4><p>Arsip: 18 bab, 96 subbab, seluruh klasifikasi permukaan kompak terverifikasi, rujukan Munkres (2000, Ch. 12) dan Hatcher (2002, Ch. 1.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelanjutan Rumpun 07: Buku 30 (Teorema Jordan, Invarian Domain, dan Angka Lilit).</p>
  <h4>Contoh &amp; latihan</h4><p>Buku 29 tuntas; pemahaman struktur permukaan dan invarian bulat membuka jalan ke pemisahan bidang serta angka lilit di Buku 30. Latihan: Sebutkan 2 contoh permukaan tertutup ber-χ = 0. Kunci: Torus (Σ_1) dan Botol Klein (N_2).</p>
  <h4>Batas Cakupan</h4><p>Penutup buku.</p>
  <h4>Keterkaitan</h4><p>Menyambung ke Buku 30 pada Rumpun 07.</p>
  <h4>Kesalahan umum</h4><p>Menutup arsip tanpa menyebut rujukan utama.</p>
  </details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed., Ch. 12: §§74–78, Classification of Surfaces). Prentice Hall. ISBN 978-0-13-181629-9.</li>
<li>Hatcher, A. (2002). <em>Algebraic Topology</em> (Ch. 0 &amp; Ch. 1.2). Cambridge University Press. ISBN 978-0-521-79540-1.</li>
</ul>
