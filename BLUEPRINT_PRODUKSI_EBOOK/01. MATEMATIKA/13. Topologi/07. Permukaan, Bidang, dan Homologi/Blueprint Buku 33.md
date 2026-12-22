<h1>Homologi Sel, Karakteristik Euler, dan Derajat</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 07. Permukaan, Bidang, dan Homologi — Blueprint Buku 33 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> homologi kompleks sel, perhitungan karakteristik Euler, derajat pemetaan, serta teorema titik tetap Lefschetz; kompleks simplicial serta triangulasi menjadi milik Buku 35, dan rumus Euler pada poliedron elementer menjadi milik Geometri.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Bredon, G. E. (1993). <em>Topology and Geometry</em>. Springer.</li>
<li>Hatcher, A. (2002). <em>Algebraic Topology</em>. Cambridge University Press.</li>
<li>May, J. P. (1999). <em>A Concise Course in Algebraic Topology</em>. University of Chicago Press.</li>
<li>Munkres, J. R. (1984). <em>Elements of Algebraic Topology</em>. Addison-Wesley.</li>
<li>Rotman, J. J. (1988). <em>An Introduction to Algebraic Topology</em>. Springer.</li>
</ul>

<h2>Daftar Bab Buku 33</h2>

<details>
<summary><h2>Bab 1: Gagasan homologi sel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan homologi kompleks sel (CW-kompleks) sebagai cara jauh lebih ringkas dan terhitung untuk menghitung grup homologi ruang topologi.</p>
  <details>
  <summary><h3>A. Mengapa kompleks sel jauh lebih hemat dari rantai singular</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Mengapa kompleks sel jauh lebih hemat dari rantai singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kompleks rantai singular (tak terhitung) dengan kompleks rantai seluler (berhingga pada ruang kompak).</p>
  <h4>Poin bahasan</h4><p>Rantai singular C_n(X) vs rantai seluler C_n^{CW}(X); rangka-n (n-skeleton) Xⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kompleks CW berhingga, grup rantai seluler C_n^{CW}(X) = H_n(Xⁿ, X^{n−1}) adalah grup abelian bebas ber-rank tepat sama dengan banyaknya sel berdimensi n (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya sel berdimensi 0 (titik), 1 (sisi), 2 (cakram), dst., lalu bentuk rantai ℤ^{c_n} yang langsung jauh lebih kecil dari rantai singular.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola S², kita cukup memakai 1 sel-0 dan 1 sel-2 (total 2 sel!), sehingga kompleks rantai seluler hanya 0 → ℤ → 0 → ℤ → 0! Latihan: Tuliskan jumlah sel minimal yang dibutuhkan untuk membentuk torus T².</p>
  <h4>Batas Cakupan</h4><p>Kompleks simplicial dan triangulasi penuh dibahas pada Buku 35.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung fondasi eksisi dan pasangan baik dari Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Mengira homologi seluler menghasilkan grup berbeda dari homologi singular.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal rangka-n (Xⁿ) dan penempelan sel Dⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Mengenal rangka-n (Xⁿ) dan penempelan sel Dⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami pembentukan bertahap ruang CW dari X⁰ (titik-titik) dengan menempelkan cakram Dⁿ melalui peta tempel φ_α: S^{n−1} → X^{n−1}.</p>
  <h4>Poin bahasan</h4><p>Rangka X⁰ ⊆ X¹ ⊆ X² ⊆ ...; peta karakteristik Φ_α dan peta tempel φ_α.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah kompleks CW dibangun secara induktif dengan menempelkan sel-sel n-dimensi e_αⁿ melalui peta tempel φ_α: ∂Dⁿ → X^{n−1} (Hatcher, 2002, Bab 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Mulai dari himpunan titik diskrit X⁰. Langkah 2: Tempelkan ujung-ujung sel-1 ([0, 1]) ke X⁰ membentuk X¹. Langkah 3: Tempelkan tepi sel-2 (S¹) ke X¹ membentuk X².</p>
  <h4>Contoh &amp; latihan</h4><p>Lingkaran S¹ dibentuk dari 1 titik X⁰ = {p} dan 1 sel-1 yang kedua ujungnya ditempel ke p. Bidang proyektif ℝP² dibentuk dari ℝP¹ = S¹ lalu menempel 1 sel-2 melalui peta 2-ke-1! Latihan: Jelaskan peta tempel 1 sel-2 pada torus T² dengan rangka-1 berbentuk S¹ ∨ S¹.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur CW berhingga berdimensi rendah.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua ujung dari satu sel-1 harus selalu ditempel pada dua titik yang berbeda.</p>
  </details>
  <details>
  <summary><h3>C. Kompleks rantai seluler dan operator batas d_n</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Kompleks rantai seluler dan operator batas d_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan barisan 0 → C_d^{CW} →^{d_d} ... → C₁^{CW} →^{d₁} C₀^{CW} → 0 dan rumus batas d_n melalui derajat peta tempel.</p>
  <h4>Poin bahasan</h4><p>d_n(e_αⁿ) = Σ_β d_{αβ} e_β^{n−1}; koefisien insidensi d_{αβ} = deg(φ_{αβ}).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada homologi seluler, operator batas d_n: H_n(Xⁿ, X^{n−1}) → H_{n−1}(X^{n−1}, X^{n−2}) ditentukan oleh d_n(e_αⁿ) = Σ_β d_{αβ} e_β^{n−1} dengan d_{αβ} adalah derajat peta tempel ke sel-(n−1) ke-β (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap sel-n e_αⁿ, telusuri bagaimana tepinya ∂Dⁿ = S^{n−1} membungkus setiap sel-(n−1) e_β^{n−1} (memperhatikan arah orientasi +1/−1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹ dengan 1 sel-0 (v) dan 1 sel-1 (e): ujung awal dan akhir e sama-sama di v dengan tanda berlawanan, sehingga d₁(e) = v − v = 0! Pada ℝP² dengan 1 sel-1 (a) dan 1 sel-2 (e): tepi e melilit a dua kali searah, sehingga d₂(e) = 2a! Latihan: Tuliskan operator batas d₂ pada sel-2 torus T².</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas derajat dasar secara intuitif di Bab 1; rincian penuh derajat ada di Bab 7–9.</p>
  <h4>Keterkaitan</h4><p>Menjadi jantung perhitungan homologi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan tanda orientasi (+ atau −) ketika tepi sel melewati sel-1 dua kali berlawanan arah.</p>
  </details>
  <details>
  <summary><h3>D. Isomorfisma homologi seluler dengan homologi singular</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Isomorfisma homologi seluler dengan homologi singular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa H_k^{CW}(X) ≅ H_k(X) selalu berlaku untuk setiap kompleks CW.</p>
  <h4>Poin bahasan</h4><p>H_k(Xⁿ, X^{n−1}) = 0 untuk k ≠ n; H_k(Xⁿ) ≅ H_k(X) untuk k kurang dari n.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan barisan tepat pasangan (Xⁿ, X^{n−1}) dan eksisi dari Buku 32, selalu berlaku isomorfisma H_k^{CW}(X) ≅ H_k(X) untuk seluruh kompleks CW dan seluruh dimensi k (Hatcher, 2002, Bab 2, Teorema 2.35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua sifat: (1) H_k(Xⁿ, X^{n−1}) hanya tak nol di k = n (sejumlah c_n salinan ℤ); (2) menambah sel berdimensi ≥ k + 2 tidak mengubah H_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Akibat langsung: jika sebuah kompleks CW tidak mempunyai sel berdimensi n, maka pasti H_n(X) = 0! Contoh: karena S² hanya punya sel di dimensi 0 dan 2, langsung terjamin H₁(S²) = 0! Latihan: Mengapa torus T² tidak mungkin memiliki H₃(T²) ≠ 0?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan ringkas berbasis hasil Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 32 dengan seluruh Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mengira adanya sel berdimensi n pasti memaksa H_n(X) ≠ 0 (salah: ℝP² punya 1 sel-2 tetapi H₂ = 0!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca struktur sel tiga ruang sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Latihan membaca struktur sel tiga ruang sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi banyaknya sel (c₀, c₁, c₂) pada lingkaran S¹, silinder S¹ × [0, 1], dan figur delapan S¹ ∨ S¹.</p>
  <h4>Poin bahasan</h4><p>Cacah sel minimal; rangka-0 dan rangka-1; cek jumlah sel total.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu ruang topologi yang sama dapat memiliki banyak struktur sel CW berbeda, namun seluruhnya menghasilkan grup homologi yang isomorfik (Munkres, 1984, Bab 5, §39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan ruang sebagai gabungan titik (sel-0), busur terbuka (sel-1), dan permukaan terbuka (sel-2) yang saling lepas lalu cacah masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Figur delapan S¹ ∨ S¹: c₀ = 1, c₁ = 2 (total 3 sel). Silinder S¹ × [0, 1]: dapat memakai c₀ = 2, c₁ = 3, c₂ = 1 (dua lingkaran ujung dihubungkan 1 rusuk dan 1 lembar segiempat). Latihan: Sebutkan (c₀, c₁, c₂) untuk pita Möbius dan bola pejal D².</p>
  <h4>Batas Cakupan</h4><p>Latihan pengamatan struktur sel awal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menghitung sisi bersama yang ditempel dua kali sebagai dua sel-1 berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Batas cakupan terhadap Buku 35 dan rumus Euler elementer</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Batas cakupan terhadap Buku 35 dan rumus Euler elementer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas peran Buku 33 (homologi CW, Euler umum, derajat, Lefschetz) terhadap Buku 35 (kompleks simplicial dan triangulasi).</p>
  <h4>Poin bahasan</h4><p>Buku 33: CW, Euler, derajat, Lefschetz; Buku 35: kompleks simplicial dan triangulasi; Buku 32: Mayer-Vietoris.</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 33 memadukan homologi seluler dengan derajat pemetaan serta teorema titik tetap Lefschetz, sedangkan triangulasi simplicial menjadi milik Buku 35 (Hatcher, 2002, Bab 2, §2.2–§2.C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih pendekatan sesuai kebutuhan: bila ruang mudah dipotong sebagai sedikit sel CW → Buku 33; bila menuntut syarat segitiga simplicial ketat → Buku 35.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: torus T² cukup 4 sel CW di Buku 33 (bandingkan 14 segitiga (7 simpul, 21 rusuk) sebagai triangulasi simplicial minimum di Buku 35!). Latihan: Klasifikasikan mana yang termasuk Buku 33: (a) menghitung derajat f(z) = z³, (b) membuktikan tiap permukaan bisa ditriangulasi.</p>
  <h4>Batas Cakupan</h4><p>Penjaga batas cakupan lintas buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 menautkan Buku 32 → 33 → 35.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguraikan triangulasi poliedron secara penuh di dalam Buku 33.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Struktur sel pada bola dan lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun struktur CW paling ringkas untuk bola Sⁿ, torus T², botol Klein K, dan ruang proyektif nyata ℝPⁿ sebagai bahan perhitungan Bab 3.</p>
  <details>
  <summary><h3>A. Struktur sel minimal bola Sⁿ (c₀ = 1, c_n = 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Struktur sel minimal bola Sⁿ (c₀ = 1, c_n = 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk bola Sⁿ untuk semua n ≥ 1 hanya dari satu sel-0 dan satu sel-n tanpa sel di dimensi antara.</p>
  <h4>Poin bahasan</h4><p>Sⁿ = e⁰ ∪ eⁿ; peta tempel konstan ∂Dⁿ → {e⁰}; akibat H_k(Sⁿ) instan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bola Sⁿ (n ≥ 1) memiliki struktur CW minimal dengan tepat satu sel berdimensi 0 dan satu sel berdimensi n (Hatcher, 2002, Bab 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu titik e⁰ sebagai X⁰, lalu tempelkan seluruh batas ∂Dⁿ = S^{n−1} dari satu cakram Dⁿ ke titik tunggal e⁰ (identik dengan Dⁿ/∂Dⁿ ≅ Sⁿ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S³: hanya ada 1 sel-0 dan 1 sel-3; kompleks rantai selulernya adalah 0 → ℤ → 0 → 0 → ℤ → 0 sehingga tanpa satu hitungan pun kita tahu H₀ = ℤ, H₃ = ℤ, dan lainnya 0! Latihan: Tuliskan kompleks rantai seluler bagi S⁵.</p>
  <h4>Batas Cakupan</h4><p>Struktur CW paling sederhana di seluruh topologi.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan di Bab 3 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira Sⁿ wajib diberi sel di setiap dimensi 0, 1, 2, ..., n.</p>
  </details>
  <details>
  <summary><h3>B. Struktur sel alternatif bola Sⁿ (dua sel di tiap dimensi)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Struktur sel alternatif bola Sⁿ (dua sel di tiap dimensi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan struktur minimal (2 sel) dengan struktur ekuator (2 sel per dimensi k = 0, ..., n) yang sangat cocok untuk peta antipodal.</p>
  <h4>Poin bahasan</h4><p>e_k⁺ dan e_k⁻ pada tiap dimensi k; hubungan simetri dengan ℝPⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan membelah Sⁿ oleh ekuator S^{n−1}, diperoleh struktur CW simetris yang memiliki tepat dua sel di setiap dimensi 0 ≤ k ≤ n (Hatcher, 2002, Bab 2, Contoh 2.41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari dua titik (±1, 0, ...) pada S⁰; tempelkan belahan atas dan bawah busur membentuk S¹; lanjutkan secara induktif untuk tiap dimensi hingga n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S²: 2 titik kutub e₀±, 2 busur ekuator e₁±, dan 2 belahan e₂± (total 6 sel!). Struktur ini langsung turun ke ruang proyektif ℝPⁿ melalui peta 2-ke-1! Latihan: Hitung karakteristik Euler S² memakai struktur minimal (2 sel) dan struktur ekuator (6 sel) lalu bandingkan.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan bahwa jumlah sel bergantung pada pilihan struktur CW, tetapi Euler dan homologi tidak.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi ℝPⁿ di 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya ada satu struktur sel sah untuk setiap ruang.</p>
  </details>
  <details>
  <summary><h3>C. Struktur sel permukaan klasik: torus T², botol Klein K, dan Σ_g</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Struktur sel permukaan klasik: torus T², botol Klein K, dan Σ_g.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun struktur CW minimal bagi T², K, dan Σ_g dari poligon berbatas identifikasi sisi.</p>
  <h4>Poin bahasan</h4><p>T²: 1 sel-0, 2 sel-1, 1 sel-2 (kata aba⁻¹b⁻¹); K: 1, 2, 1 (abab⁻¹); Σ_g: 1, 2g, 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap permukaan kompak terhubung tertutup orientabel bergenus g ≥ 1 memiliki struktur CW minimal dengan 1 sel-0, 2g sel-1, dan 1 sel-2 (Hatcher, 2002, Bab 0 dan Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi semua titik sudut poligon 4g-gon menjadi satu sel-0, pasangkan tepi menjadi 2g sel-1, lalu jadikan bagian dalam poligon satu sel-2.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus T² dari persegi dengan kata batas aba⁻¹b⁻¹: d₂(e²) = a + b − a − b = 0! Pada botol Klein K dengan kata batas abab⁻¹: d₂(e²) = a + b + a − b = 2a! Latihan: Tuliskan kata batas dan d₂(e²) untuk ℝP² dari poligon 2-gon (kata aa).</p>
  <h4>Batas Cakupan</h4><p>Cara tercepat menghitung homologi semua permukaan kompak.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 29 langsung ke Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda menjadi minus saat menelusuri tepi yang berlawanan arah panah.</p>
  </details>
  <details>
  <summary><h3>D. Struktur sel ruang proyektif nyata ℝPⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Struktur sel ruang proyektif nyata ℝPⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ℝPⁿ memiliki tepat satu sel di setiap dimensi 0, 1, 2, ..., n dengan peta tempel antipodal.</p>
  <h4>Poin bahasan</h4><p>ℝPⁿ = e⁰ ∪ e¹ ∪ ... ∪ eⁿ; d_k = 0 untuk k ganjil dan ×2 untuk k genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang proyektif nyata ℝPⁿ memiliki struktur CW dengan tepat satu sel berdimensi k untuk setiap 0 ≤ k ≤ n, di mana d_k(e^k) = (1 + (−1)^k) e^{k−1} (Hatcher, 2002, Bab 2, Contoh 2.42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk ℝPⁿ dari ℝP^{n−1} dengan menempel satu sel-n melalui peta kuotient 2-ke-1 S^{n−1} → ℝP^{n−1}.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ℝP³: kompleks rantai selulernya adalah 0 → ℤ →^{0} ℤ →^{×2} ℤ →^{0} ℤ → 0! Maka H₀ = ℤ, H₁ = ℤ₂, H₂ = 0, dan H₃ = ℤ! Latihan: Tuliskan kompleks rantai seluler bagi ℝP⁴ dan hitung seluruh grup homologinya.</p>
  <h4>Batas Cakupan</h4><p>Contoh paling terkenal kekuatan luar biasa homologi seluler.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa ℝPⁿ orientabel tepat saat n ganjil.</p>
  <h4>Kesalahan umum</h4><p>Menukar aturan genap/ganjil sehingga mengira d₃ = ×2 pada ℝP³.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membangun sel bagi kompleks produk S¹ × S²</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Latihan membangun sel bagi kompleks produk S¹ × S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan struktur sel produk (e^i × e^j) untuk mencacah sel ruang hasil kali S¹ × S² dan menghitung batasnya.</p>
  <h4>Poin bahasan</h4><p>S¹ × S² = (e⁰ ∪ e¹) × (e⁰ ∪ e²); total 4 sel (dimensi 0, 1, 2, 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Produk dua kompleks CW berhingga adalah kompleks CW yang sel-selnya berbentuk produk e_α^i × e_β^j berdimensi i + j (Hatcher, 2002, Bab 0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan daftar dimensi sel X dengan daftar dimensi sel Y: jumlahkan tiap pasangan (i, j) untuk memperoleh banyaknya sel di setiap dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>S¹ × S² mempunyai sel berdimensi: 0+0=0 (1 buah), 1+0=1 (1 buah), 0+2=2 (1 buah), 1+2=3 (1 buah). Kompleks rantainya 0 → ℤ →^{0} ℤ →^{0} ℤ →^{0} ℤ → 0 sehingga H_k = ℤ untuk k = 0, 1, 2, 3! Latihan: Cacah banyaknya sel di tiap dimensi untuk T³ = S¹ × S¹ × S¹.</p>
  <h4>Batas Cakupan</h4><p>Alat hitung kilat untuk ruang produk sederhana.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 3 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan banyaknya sel alih-alih mengalikannya saat membentuk kompleks CW produk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Menghitung homologi dari banyak sel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan perhitungan penuh H_k(X) = ker(d_k) / im(d_{k+1}) dari kompleks rantai seluler untuk beragam ruang klasik.</p>
  <details>
  <summary><h3>A. Aturan emas: bila tak ada sel berurutan, seluruh peta batas nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Aturan emas: bila tak ada sel berurutan, seluruh peta batas nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa jika ruang CW hanya memiliki sel di dimensi genap (seperti ℂPⁿ dan S²ⁿ), seluruh peta batas d_k otomatis nol!</p>
  <h4>Poin bahasan</h4><p>ℂPⁿ = e⁰ ∪ e² ∪ ... ∪ e^{2n}; d_k = 0 semua; H_{2j} = ℤ, H_{2j+1} = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika sebuah kompleks CW tidak memiliki dua sel pada dimensi yang berurutan, maka seluruh operator batas d_k = 0 sehingga H_k(X) ≅ C_k^{CW}(X) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar dimensi sel yang terisi; bila tak ada pasangan (k, k + 1) yang keduanya tak kosong, langsung baca H_k = ℤ^{c_k}!</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang proyektif kompleks ℂP² memiliki 1 sel-0, 1 sel-2, dan 1 sel-4 (dimensi 1 dan 3 kosong!). Maka tanpa menghitung satu pun batas, langsung diperoleh H₀ = H₂ = H₄ = ℤ dan H₁ = H₃ = 0! Latihan: Tentukan seluruh grup homologi bagi ℂP³ dan S² × S⁴.</p>
  <h4>Batas Cakupan</h4><p>Aturan pemotong jalan tercepat di seluruh homologi seluler.</p>
  <h4>Keterkaitan</h4><p>Menjadi aplikasi favorit ujian topologi aljabar.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℂP² mempunyai torsi ℤ₂ seperti ℝP².</p>
  </details>
  <details>
  <summary><h3>B. Menghitung homologi permukaan orientabel dan non-orientabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Menghitung homologi permukaan orientabel dan non-orientabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan ker(d_k)/im(d_{k+1}) untuk Σ_g dan N_h (jumlah terhubung h buah ℝP²).</p>
  <h4>Poin bahasan</h4><p>Σ_g: d₂ = 0 → H₁ = ℤ²ᵍ, H₂ = ℤ; N_h: d₂(e²) = 2(a₁ + ... + a_h) → H₁ = ℤ^{h−1} ⊕ ℤ₂, H₂ = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk permukaan tertutup non-orientabel N_h = #_h ℝP² (1 sel-0, h sel-1, 1 sel-2), peta d₂(e²) = 2(a₁ + ... + a_h) menghasilkan H₁ = ℤ^{h−1} ⊕ ℤ₂ dan H₂ = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 0 → ℤ →^{d₂} ℤ^h →^{0} ℤ → 0; gunakan penggantian basis dengan menjadikan v₁ = a₁ + ... + a_h sebagai vektor basis pertama untuk membaca hasil bagi ℤ^h / ⟨2v₁⟩.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada N₃ = ℝP² # ℝP² # ℝP²: d₂(e²) = 2(a₁ + a₂ + a₃) = 2v₁ sehingga H₁ = ℤ² ⊕ ℤ₂ dan H₂ = 0! Latihan: Cek kembali bahwa rumus N_h tepat cocok untuk h = 1 (ℝP²) dan h = 2 (botol Klein K).</p>
  <h4>Batas Cakupan</h4><p>Menghitung tuntas seluruh klasifikasi permukaan Buku 29.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi ulang hasil Mayer-Vietoris Buku 32 Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis hasil bagi ℤ^h / ⟨2(a₁ + ... + a_h)⟩ menjadi ℤ^{h−1} (melupakan torsi ℤ₂!).</p>
  </details>
  <details>
  <summary><h3>C. Menghitung homologi matriks d₂ saat sel-2 lebih dari satu</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Menghitung homologi matriks d₂ saat sel-2 lebih dari satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan reduksi baris-kolom dasar (bentuk normal Smith) pada matriks batas integer saat c₂ ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Matriks batas integer M; operasi baris dan kolom elementer atas ℤ; faktor invarian d₁ | d₂ | ... .</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kompleks CW dengan banyak sel, grup homologi H_k dihitung dari matriks batas integer melalui operasi baris-kolom atas ℤ untuk mencari faktor invarian (Munkres, 1984, Bab 1, §11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kolom d_k sebagai citra tiap sel-k; terapkan pertukaran, negasi, dan penjumlahan kelipatan integer baris/kolom hingga menjadi matriks diagonal dengan entri tak negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika matriks d₂ berukuran 2×2 mereduksi menjadi diag(1, 3), maka ker(d₂) = 0 (sehingga H₂ = 0) dan coker(d₂) = ℤ/1ℤ ⊕ ℤ/3ℤ ≅ ℤ₃ (torsi ℤ₃ di H₁!). Latihan: Tentukan ker dan coker dari matriks d₂ = [[2, 0], [0, 4]].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma Smith lengkap untuk matriks raksasa.</p>
  <h4>Keterkaitan</h4><p>Alat hitung serbaguna bila jumlah sel ≥ 2 di satu dimensi.</p>
  <h4>Kesalahan umum</h4><p>Membagi baris oleh bilangan bulat (seperti 1/2) saat mereduksi matriks atas ℤ.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung homologi baji dan produk memakai banyak sel</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Menghitung homologi baji dan produk memakai banyak sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek konsistensi hasil baji S¹ ∨ S² dan ruang kompleks dengan menumpuk sel pada satu sel-0 tunggal.</p>
  <h4>Poin bahasan</h4><p>S¹ ∨ S²: (c₀, c₁, c₂) = (1, 1, 1); peta batas nol semua.</p>
  <h4>Definisi &amp; notasi</h4><p>Baji bola dengan lingkaran S¹ ∨ S² mempunyai struktur CW dengan satu sel di dimensi 0, 1, dan 2 serta seluruh operator batas d_k = 0 sehingga H₀ = H₁ = H₂ = ℤ (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis jumlah sel tiap dimensi, pastikan batas sel-2 ditempel ke titik dasar e⁰ (sehingga d₂ = 0), lalu baca homologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan dua ruang dengan daftar sel sama (1, 1, 1): S¹ ∨ S² memiliki d₂ = 0 (H₁ = ℤ, H₂ = ℤ), sedangkan ℝP² memiliki d₂ = ×2 (H₁ = ℤ₂, H₂ = 0)! Latihan: Jelaskan mengapa struktur sel (1, 1, 1) saja tidak cukup untuk menentukan homologi tanpa mengetahui peta tempel.</p>
  <h4>Batas Cakupan</h4><p>Pelajaran krusial: jumlah sel menentukan Euler, tapi peta tempel menentukan homologi!</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 4 (Karakteristik Euler).</p>
  <h4>Kesalahan umum</h4><p>Mengira dua ruang dengan angka (c₀, c₁, c₂) sama pasti mempunyai grup homologi sama.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menghitung homologi penuh untuk ℝP⁴ dan ruang lensa sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Latihan menghitung homologi penuh untuk ℝP⁴ dan ruang lensa sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan penuh dari kompleks rantai seluler bagi ℝP⁴ serta ruang 2-sel dengan peta tempel derajat m.</p>
  <h4>Poin bahasan</h4><p>ℝP⁴: 0 → ℤ →^{2} ℤ →^{0} ℤ →^{2} ℤ →^{0} ℤ → 0; ruang Moore M(ℤ_m, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang Moore M(ℤ_m, 1) dibentuk dari 1 sel-0, 1 sel-1, dan 1 sel-2 dengan peta tempel derajat m, sehingga H₁ = ℤ_m dan H₂ = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis seluruh grup rantai C_k^{CW}, cantumkan peta di atas panah, lalu hitung ker(d_k)/im(d_{k+1}) satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝP⁴: H₀ = ℤ, H₁ = ℤ₂, H₂ = 0, H₃ = ℤ₂, H₄ = 0! Pada M(ℤ₅, 1): H₀ = ℤ, H₁ = ℤ₅, H₂ = 0! Latihan: Hitung seluruh grup homologi bagi M(ℤ₇, 2) (1 sel-0, 1 sel-2, 1 sel-3 dengan peta tempel derajat 7).</p>
  <h4>Batas Cakupan</h4><p>Latihan standar kompleks sel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis H₃(ℝP⁴) = ℤ karena lupa bahwa d₄(e⁴) = 2e³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Karakteristik Euler dari banyak sel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan karakteristik Euler χ(X) = Σ (−1)ⁿ c_n melalui cacah sel CW dan mengamati sifat aditifnya pada gabungan ruang.</p>
  <details>
  <summary><h3>A. Definisi χ(X) = Σ (−1)ⁿ c_n pada kompleks CW berhingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Definisi χ(X) = Σ (−1)ⁿ c_n pada kompleks CW berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan rumus jumlah bergantian banyaknya sel berdimensi n untuk sembarang kompleks CW berhingga.</p>
  <h4>Poin bahasan</h4><p>χ(X) = c₀ − c₁ + c₂ − c₃ + ...; contoh graf V − E; contoh permukaan V − E + F.</p>
  <h4>Definisi &amp; notasi</h4><p>Karakteristik Euler dari sebuah kompleks CW berhingga X didefinisikan sebagai jumlah bergantian χ(X) = Σ_{n≥0} (−1)ⁿ c_n dengan c_n banyaknya sel berdimensi n (Hatcher, 2002, Bab 2, Teorema 2.44).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah sel di tiap dimensi (c₀, c₁, c₂, ...), beri tanda + untuk dimensi genap dan − untuk dimensi ganjil, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus T² (1, 2, 1): χ(T²) = 1 − 2 + 1 = 0! Pada bola S² (1, 0, 1): χ(S²) = 1 − 0 + 1 = 2! Pada ℝP² (1, 1, 1): χ(ℝP²) = 1 − 1 + 1 = 1! Latihan: Hitung χ(ℂPⁿ) untuk n = 1, 2, 3, 4.</p>
  <h4>Batas Cakupan</h4><p>Perumuman besar dari rumus poliedron Euler elementer V − E + F = 2.</p>
  <h4>Keterkaitan</h4><p>Langsung dihubungkan dengan homologi pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengganti tanda menjadi minus untuk sel-1 dan sel-3.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa χ(X) tidak bergantung pada cara memotong sel</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Mengapa χ(X) tidak bergantung pada cara memotong sel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa membagi satu sisi menjadi dua atau memotong wajah menjadi segitiga selalu menjaga nilai χ tetap konstan.</p>
  <h4>Poin bahasan</h4><p>Subdivisi sisi (+1 sel-0, +1 sel-1); subdivisi muka (+1 sel-1, +1 sel-2); bukti melalui homologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karakteristik Euler χ(X) adalah invarian homotopi (sehingga tidak bergantung pada pilihan struktur CW) karena tepat sama dengan Σ (−1)ⁿ rank H_n(X) (Hatcher, 2002, Bab 2, Teorema 2.44).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap subdivisi lokal menambahkan pasangan (+1, +1) pada dua dimensi berurutan sehingga selisih bergantiannya (+1 − 1 = 0) tak berubah.</p>
  <h4>Contoh &amp; latihan</h4><p>Memotong persegi (4, 4, 1 → χ = 1) di sepanjang satu diagonal menghasilkan 2 segitiga (4, 5, 2 → χ = 4 − 5 + 2 = 1)! Latihan: Cek χ(S²) pada kubus (8, 12, 6), oktahedron (6, 12, 8), dan ikosahedron (12, 30, 20).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan ketangguhan χ sebagai invarian topologis.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan bukti utama di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah titik sudut di tengah rusuk mengubah karakteristik Euler.</p>
  </details>
  <details>
  <summary><h3>C. Rumus aditif inklusi-eksklusi χ(A ∪ B) = χ(A) + χ(B) − χ(A ∩ B)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Rumus aditif inklusi-eksklusi χ(A ∪ B) = χ(A) + χ(B) − χ(A ∩ B).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sifat cacah sel untuk menghitung χ dari ruang gabungan tanpa harus membangun struktur CW baru dari awal.</p>
  <h4>Poin bahasan</h4><p>χ(A ∪ B) = χ(A) + χ(B) − χ(A ∩ B); kasus khusus gabungan lepas dan baji.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk subkompleks CW berhingga A dan B, berlaku rumus aditif χ(A ∪ B) = χ(A) + χ(B) − χ(A ∩ B) (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah χ(A), χ(B), dan χ(A ∩ B) secara terpisah lalu terapkan inklusi-eksklusi di tingkat karakter Euler.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk jumlah terhubung M₁ # M₂ (membuang dua cakram terbuka χ = 1 dan menempel di S¹ yang χ = 0): χ(M₁ # M₂) = χ(M₁) + χ(M₂) − 2! Maka χ(T² # T²) = 0 + 0 − 2 = −2! Latihan: Hitung χ(T² ∨ S²) memakai rumus inklusi-eksklusi.</p>
  <h4>Batas Cakupan</h4><p>Alat hitung kilat untuk permukaan majemuk.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada Bab 6 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan 2 saat menghitung χ jumlah terhubung M₁ # M₂ (karena masing-masing kehilangan 1 sel-2 cakram).</p>
  </details>
  <details>
  <summary><h3>D. Rumus perkalian χ(X × Y) = χ(X) · χ(Y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Rumus perkalian χ(X × Y) = χ(X) · χ(Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat multiplikatif χ pada produk dua kompleks CW berhingga.</p>
  <h4>Poin bahasan</h4><p>Sel produk e^i × e^j; tanda (−1)^{i+j} = (−1)ⁱ(−1)ʲ; pemfaktoran jumlah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua kompleks CW berhingga X dan Y, karakteristik Euler ruang hasil kali memenuhi χ(X × Y) = χ(X) · χ(Y) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ(X) dan χ(Y) secara terpisah lalu kalikan langsung untuk memperoleh χ(X × Y).</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T² = S¹ × S¹: χ(T²) = χ(S¹)·χ(S¹) = 0 × 0 = 0! Ruang S² × S²: χ = 2 × 2 = 4! Silinder S¹ × [0, 1]: χ = 0 × 1 = 0! Latihan: Hitung χ(ℝP² × S²) dan χ(S¹ × ℝP³).</p>
  <h4>Batas Cakupan</h4><p>Rumus pendek yang sangat kuat untuk ruang berdimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan struktur sel produk Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan χ(X) + χ(Y) alih-alih mengalikannya pada ruang hasil kali.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menghitung χ pada lima kompleks sel berbeda</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Latihan menghitung χ pada lima kompleks sel berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan cepat χ(X) memakai cacah sel, inklusi-eksklusi, dan perkalian.</p>
  <h4>Poin bahasan</h4><p>Lima objek: S³, Σ₃, N₄, T² × S², dan S¹ ∨ S¹ ∨ S².</p>
  <h4>Definisi &amp; notasi</h4><p>Kesesuaian nilai χ yang dihitung lewat tiga metode berbeda menjadi alat audit kuat terhadap kesalahan hitung sel (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ untuk tiap ruang dan sebutkan rumus mana yang paling cepat dipakai (langsung, aditif, atau perkalian).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci ringkas: S³ → 0; Σ₃ → 2 − 2(3) = −4; N₄ → 2 − 4 = −2; T² × S² → 0 × 2 = 0; S¹ ∨ S¹ ∨ S² → 0 + 0 + 2 − 2 = 0! Latihan: Hitung χ(ℝP² × ℝP²) dan χ(Σ₂ × Σ₂).</p>
  <h4>Batas Cakupan</h4><p>Latihan kecepatan perhitungan.</p>
  <h4>Keterkaitan</h4><p>Siap masuk pembuktian hubungan Euler dan homologi Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan (k − 1) untuk titik tempel bersama saat menghitung χ baji k ruang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Hubungan Euler dan homologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan teorema jembatan paling indah dalam Buku 33: Σ (−1)ⁿ c_n = Σ (−1)ⁿ rank H_n(X), sehingga χ bebas torsi dan murni invarian homotopi.</p>
  <details>
  <summary><h3>A. Bukti aljabar Σ (−1)ⁿ c_n = Σ (−1)ⁿ β_n</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Bukti aljabar Σ (−1)ⁿ c_n = Σ (−1)ⁿ β_n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesamaan jumlah bergantian cacah sel dan jumlah bergantian bilangan Betti memakai teorema rank-nulitas.</p>
  <h4>Poin bahasan</h4><p>c_n = rank(ker d_n) + rank(im d_n); β_n = rank(ker d_n) − rank(im d_{n+1}); teleskop saling meniadakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap kompleks rantai grup abelian bebas terhingga-pembangkit 0 → C_d → ... → C₀ → 0, berlaku Σ (−1)ⁿ rank(C_n) = Σ (−1)ⁿ rank(H_n) (Hatcher, 2002, Bab 2, Teorema 2.44).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi c_n = z_n + b_n dan β_n = z_n − b_{n+1} (z_n = rank ker d_n, b_n = rank im d_n), lalu amati suku b_n saling menghapus secara teleskop!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompleks ℝP² (0 → ℤ →^{×2} ℤ → 0 → ℤ → 0): Σ(−1)ⁿ c_n = 1 − 1 + 1 = 1, dan bilangan Betti (β₀, β₁, β₂) = (1, 0, 0) juga memberi 1 − 0 + 0 = 1! Latihan: Verifikasi kesamaan teleskop serupa pada ℝP³ dan botol Klein K.</p>
  <h4>Batas Cakupan</h4><p>Bukti 4 baris yang berlaku bagi semua dimensi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara penuh hasil Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bagian torsi ℤ₂ ke dalam perhitungan β_1 = rank H₁ (torsi tidak memengaruhi rank!).</p>
  </details>
  <details>
  <summary><h3>B. Mengapa bagian torsi tidak terlihat oleh karakteristik Euler</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Mengapa bagian torsi tidak terlihat oleh karakteristik Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ruang yang berbeda torsi (seperti ℝP² dan pt) dapat mempunyai nilai χ yang tepat sama.</p>
  <h4>Poin bahasan</h4><p>χ(ℝP²) = 1 = χ(pt); χ(K) = 0 = χ(T²); batas informasi χ.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena rank grup torsi berhingga selalu 0, karakteristik Euler tidak dapat membedakan pasangan ruang seperti T² dan botol Klein K yang sama-sama memiliki χ = 0 (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua daftar (χ, H₁, H₂): χ sama tidak menjamin homologi sama, tetapi χ berbeda menjamin keduanya pasti tidak homotopi ekuivalen!</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T² (H₁ = ℤ², H₂ = ℤ) dan botol Klein K (H₁ = ℤ ⊕ ℤ₂, H₂ = 0) sama-sama mempunyai χ = 0; namun homologi langsung membedakannya! Latihan: Cari dua ruang berdimensi berbeda yang keduanya mempunyai χ = 0 (misal S¹ dan S³).</p>
  <h4>Batas Cakupan</h4><p>Pelajaran penting tentang kekuatan vs batas invarian Euler.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12 (kesalahan umum).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dua permukaan pasti homeomorfik hanya karena karakteristik Euler keduanya sama.</p>
  </details>
  <details>
  <summary><h3>C. Membaca nilai χ dari ruang dengan hanya satu dimensi homologi tak nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Membaca nilai χ dari ruang dengan hanya satu dimensi homologi tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dengan sekejap χ(Sⁿ) = 1 + (−1)ⁿ dan χ(graf terhubung) = 1 − β₁.</p>
  <h4>Poin bahasan</h4><p>S^{genap}: χ = 2; S^{ganjil}: χ = 0; pohon: χ = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang Sⁿ, nilai χ(Sⁿ) = 1 + (−1)ⁿ bernilai 2 untuk n genap dan 0 untuk n ganjil (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan bilangan Betti β₀ = 1 dan β_n = 1 ke dalam rumus Σ (−1)ᵏ β_k untuk langsung memperoleh 1 + (−1)ⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada setiap graf terhubung dengan c₀ titik dan c₁ sisi, karena β₀ = 1 dan β_k = 0 (k ≥ 2), berlaku V − E = 1 − β₁ → β₁ = E − V + 1! Latihan: Hitung jumlah siklus bebas sebuah pohon dengan 100 simpul memakai rumus ini.</p>
  <h4>Batas Cakupan</h4><p>Hubungan paling elegan antara teori graf dan topologi aljabar.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi ulang Bab 15.A Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bola berdimensi berapa pun selalu memiliki karakteristik Euler 2.</p>
  </details>
  <details>
  <summary><h3>D. Akibat pada ruang berpenutup d-lembar (d-sheeted covering)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Akibat pada ruang berpenutup d-lembar (d-sheeted covering).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui rumus perkalian χ(X̃) = d · χ(X) saat X̃ adalah ruang penutup berlembar-d dari kompleks CW berhingga X.</p>
  <h4>Poin bahasan</h4><p>Angkat struktur sel ke X̃; tiap sel terangkat jadi d sel; χ(X̃) = d · χ(X).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p: X̃ → X adalah ruang penutup berhingga berlembar-d atas kompleks CW berhingga X, maka χ(X̃) = d · χ(X) (Hatcher, 2002, Bab 1, §1.3 dan Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Angkat setiap sel-n di X menjadi tepat d buah sel-n terpisah di X̃, lalu faktorkan konstanta d keluar dari jumlah bergantian Σ (−1)ⁿ c_n.</p>
  <h4>Contoh &amp; latihan</h4><p>S² adalah penutup 2-lembar dari ℝP², sehingga χ(S²) = 2 · χ(ℝP²) → 2 = 2 × 1! Torus T² adalah penutup 2-lembar dari botol Klein K, sehingga 0 = 2 × 0! Latihan: Gunakan rumus ini untuk membuktikan bahwa bola S² tidak mungkin menutupi torus T².</p>
  <h4>Batas Cakupan</h4><p>Alat eliminasi sangat tajam untuk ruang penutup.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke materi ruang berkover Buku 27–28.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai χ(X̃) = d · χ(X) untuk membatasi d saat χ(X) = 0 (tidak informatif karena 0 = d · 0!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan mencocokkan χ dari sel dan dari bilangan Betti</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Latihan mencocokkan χ dari sel dan dari bilangan Betti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi tiga ruang klasik (Σ₂, ℝP³, ℂP²) dengan menghitung χ memakai dua rumus berbeda secara berdampingan.</p>
  <h4>Poin bahasan</h4><p>Σ₂: sel (1, 4, 1) vs Betti (1, 4, 1); ℝP³: sel (1, 1, 1, 1) vs Betti (1, 0, 0, 1); ℂP²: sel (1, 0, 1, 0, 1) vs Betti.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan silang Σ(−1)ⁿ c_n = Σ(−1)ⁿ β_n berfungsi sebagai pengaman ganda terhadap kesalahan perhitungan matriks batas (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ_sel dari tabel sel dan χ_hom dari tabel homologi; bila keduanya tidak sama, periksa ulang peta batas d_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝP³: χ_sel = 1 − 1 + 1 − 1 = 0; dari homologi (ℤ, ℤ₂, 0, ℤ) diperoleh β = (1, 0, 0, 1) → χ_hom = 1 − 0 + 0 − 1 = 0! Cocok! Latihan: Lakukan verifikasi silang serupa untuk ℝP⁴ dan botol Klein K.</p>
  <h4>Batas Cakupan</h4><p>Audit ketepatan perhitungan standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 6 (contoh bangun ruang).</p>
  <h4>Kesalahan umum</h4><p>Menyatakan χ_hom ℝP³ = 1 − 1 + 0 − 1 = −1 karena salah memasukkan torsi ℤ₂ sebagai β₁ = 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Contoh Euler pada bangun ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan karakteristik Euler pada lima bangun ruang ikonik: lima benda Platonis, permukaan genus g, bola berlubang, dan bola sepak (buckyball).</p>
  <details>
  <summary><h3>A. Rumus V − E + F = 2 pada lima bangun Platonis</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Rumus V − E + F = 2 pada lima bangun Platonis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi V − E + F = 2 pada tetrahedron, kubus, oktahedron, dodekahedron, dan ikosahedron sekaligus melihat hubungan dualitasnya.</p>
  <h4>Poin bahasan</h4><p>Sifat dual (V ↔ F, E tetap); p·F = 2E = q·V.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh lima bangun Platonis cembung homeomorfik dengan bola S², sehingga memenuhi V − E + F = 2 (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi p (banyak sisi per muka) dan q (banyak sisi per sudut) ke hubungan pF = 2E = qV dan V − E + F = 2 untuk memperoleh (V, E, F).</p>
  <h4>Contoh &amp; latihan</h4><p>Ikosahedron (p = 3, q = 5): V = 12, E = 30, F = 20 → 12 − 30 + 20 = 2! Dodekahedron (dualnya, p = 5, q = 3): V = 20, E = 30, F = 12 → 20 − 30 + 12 = 2! Latihan: Buktikan memakai 1/p + 1/q lebih dari 1/2 bahwa tidak ada bangun Platonis ke-6.</p>
  <h4>Batas Cakupan</h4><p>Penerapan geometris paling terkenal dari χ(S²) = 2.</p>
  <h4>Keterkaitan</h4><p>Meneruskan intuisi klasik ke ruang umum.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa rumus V − E + F = 2 hanya berlaku pada bangun cembung/homeomorfik S², bukan torus berlubang!</p>
  </details>
  <details>
  <summary><h3>B. Mengapa bola sepak klasik wajib memiliki tepat 12 segi lima</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Mengapa bola sepak klasik wajib memiliki tepat 12 segi lima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan aljabar Euler bahwa setiap bola cembung tersusun dari segi lima dan segi enam (3 sisi bertemu tiap simpul) pasti punya tepat 12 segi lima.</p>
  <h4>Poin bahasan</h4><p>V = (5P + 6H)/3; E = (5P + 6H)/2; F = P + H; eliminasi H menghasilkan P = 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap polihedron cembung ber-muka segi lima (P) dan segi enam (H) dengan derajat setiap titik sudut tepat 3, rumus Euler memaksa P = 12 tanpa bergantung pada H (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 3V = 2E = 5P + 6H dan F = P + H, lalu substitusikan ke V − E + F = 2 untuk mengeliminasi H sepenuhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Hitung: (5P + 6H)/3 − (5P + 6H)/2 + (P + H) = 2 → −(5P + 6H)/6 + P + H = 2 → (1/6)P = 2 → P = 12! Pada bola sepak klasik, H = 20! Latihan: Berapa banyak segi lima jika sebuah permukaan berbentuk torus (χ = 0) dilapisi segi lima dan segi enam berderajat 3?</p>
  <h4>Batas Cakupan</h4><p>Contoh memukau kekuatan topologi pada desain nyata dan kimia fullerene C₆₀.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dari Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah lebih banyak segi enam H menaikkan jumlah segi lima P yang dibutuhkan.</p>
  </details>
  <details>
  <summary><h3>C. Euler pada polihedron berlubang (torus V − E + F = 0)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Euler pada polihedron berlubang (torus V − E + F = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kubus biasa (χ = 2) dengan bingkai kubus berlubang tembus 1 (χ = 0) dan genus 2 (χ = −2).</p>
  <h4>Poin bahasan</h4><p>Torus poligonal: V − E + F = 2 − 2g; setiap terowongan mengurangi χ sebesar 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap polihedron tertutup orientabel bergenus g memenuhi V − E + F = 2 − 2g (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung V, E, F pada permukaan luar lalu cocokkan dengan 2 − 2g untuk membaca langsung jumlah terowongan g = (2 − χ)/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Model torus dari kisi persegi 3 × 3 yang kedua pasang tepinya ditempel: V = 9, E = 18, F = 9 → 9 − 18 + 9 = 0 (g = 1)! Latihan: Jika suatu cangkang polihedron mempunyai V = 16, E = 36, dan F = 18, berapa jumlah lubang terowongannya (genus g)?</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan mengapa kita butuh χ bukan hanya untuk S².</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 14 dan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai rumus V − E + F = 2 pada bangun ruang yang memiliki lubang tembus.</p>
  </details>
  <details>
  <summary><h3>D. Euler pada bangun ruang 3D pejal (V − E + F − C = 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Euler pada bangun ruang 3D pejal (V − E + F − C = 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambah sel berdimensi 3 (ruang/volume C) sehingga bola pejal D³ memiliki karakteristik Euler χ(D³) = 1.</p>
  <h4>Poin bahasan</h4><p>Kubus pejal: V = 8, E = 12, F = 6, C = 1 → 8 − 12 + 6 − 1 = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dekomposisi sel dari sebuah bola pejal D³ yang kontraktibel, jumlah bergantian memenuhi V − E + F − C = χ(D³) = 1 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan banyaknya blok 3-dimensi C dengan tanda negatif (−C) karena berdimensi ganjil 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kubus pejal menempel di satu sisi muka persegi: V = 12, E = 20, F = 11, C = 2 → 12 − 20 + 11 − 2 = 1! Latihan: Hitung nilai V − E + F − C untuk prisma segitiga pejal dan sebuah donat pejal D² × S¹.</p>
  <h4>Batas Cakupan</h4><p>Mencegah kebingungan antara cangkang permukaan vs isi pejal.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus Euler ke dimensi 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis V − E + F + C = 1 (salah tanda pada sel-3!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan memeriksa keabsahan jaring permukaan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Latihan memeriksa keabsahan jaring permukaan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga data (V, E, F) calon permukaan tertutup orientabel untuk menentukan apakah sah, genus berapa, atau mustahil.</p>
  <h4>Poin bahasan</h4><p>Cek χ = V − E + F genap dan ≤ 2; cek 3F ≤ 2E untuk muka minimal segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada permukaan tertutup orientabel dengan semua muka memiliki ≥ 3 sisi, harus terpenuhi χ = 2 − 2g (genap ≤ 2) dan 3F ≤ 2E (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ = V − E + F: bila ganjil maka tak mungkin orientabel (bisa non-orientabel seperti ℝP²); bila genap ≤ 2 hitung g = (2 − χ)/2 dan cek 3F ≤ 2E.</p>
  <h4>Contoh &amp; latihan</h4><p>Data (V = 10, E = 20, F = 11): χ = 1 (ganjil → bukan orientabel, cocok dengan ℝP²!). Data (V = 5, E = 10, F = 8): χ = 3 lebih besar dari 2 → mustahil bagi permukaan terhubung tertutup! Latihan: Evaluasi data (V = 7, E = 21, F = 14) (model torus Császár!).</p>
  <h4>Batas Cakupan</h4><p>Latihan diagnostik cepat sebelum masuk derajat pemetaan.</p>
  <h4>Keterkaitan</h4><p>Menutup blok Euler Bab 4–6.</p>
  <h4>Kesalahan umum</h4><p>Menerima data dengan χ ganjil sebagai permukaan orientabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Gagasan derajat pemetaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan derajat (degree) suatu peta kontinu f: Sⁿ → Sⁿ sebagai bilangan bulat yang mengukur berapa kali f membungkus bola ke dirinya sendiri.</p>
  <details>
  <summary><h3>A. Definisi derajat deg(f) melalui peta induksi f_*: H_n(Sⁿ) → H_n(Sⁿ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Definisi derajat deg(f) melalui peta induksi f_*: H_n(Sⁿ) → H_n(Sⁿ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan derajat secara presisi dan bebas koordinat sebagai bilangan bulat d sedemikian sehingga f_*(α) = d·α.</p>
  <h4>Poin bahasan</h4><p>f_*: ℤ → ℤ; f_*(1) = d; sifat invarian homotopi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang peta kontinu f: Sⁿ → Sⁿ (n ≥ 1), peta induksi f_*: H_n(Sⁿ) → H_n(Sⁿ) adalah perkalian dengan bilangan bulat tunggal yang disebut derajat f, ditulis deg(f) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih generator α ∈ H_n(Sⁿ) ≅ ℤ, hitung f_*(α) = d·α, lalu baca koefisien d (nilainya tidak bergantung pada pilihan α maupun −α!).</p>
  <h4>Contoh &amp; latihan</h4><p>Peta identitas id: Sⁿ → Sⁿ selalu memiliki deg(id) = 1; peta konstan selalu memiliki deg(const) = 0; peta f(z) = z³ pada S¹ (di ℂ) membungkus lingkaran 3 kali sehingga deg(f) = 3! Latihan: Jelaskan mengapa mengganti generator α dengan −α tidak mengubah nilai deg(f).</p>
  <h4>Batas Cakupan</h4><p>Fondasi bagi perhitungan derajat Bab 8 dan aplikasi Bab 10.</p>
  <h4>Keterkaitan</h4><p>Digunakan kembali pada perhitungan koefisien insidensi seluler di Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira derajat peta kontinu pada Sⁿ dapat berupa pecahan atau bilangan irasional.</p>
  </details>
  <details>
  <summary><h3>B. Arti geometris pada lingkaran S¹: bilangan lilitan (winding number)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Arti geometris pada lingkaran S¹: bilangan lilitan (winding number).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan deg(f) untuk f: S¹ → S¹ dengan jumlah putaran berarah berlawanan jarum jam saat θ berjalan dari 0 ke 2π.</p>
  <h4>Poin bahasan</h4><p>f(z) = z^k ⇒ deg(f) = k; f(z) = z̄ ⇒ deg(f) = −1; kaitan dengan π₁(S¹).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada lingkaran S¹, derajat peta f: S¹ → S¹ tepat sama dengan bilangan lilitan berarahnya dan bersesuaian dengan peta induksi pada π₁(S¹) ≅ ℤ (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Angkat f(e^{iθ}) ke garis real sebagai e^{i·φ(θ)}; lalu hitung deg(f) = (φ(2π) − φ(0)) / (2π).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(e^{iθ}) = e^{−2iθ}: φ(θ) = −2θ sehingga (φ(2π) − φ(0))/(2π) = −4π/(2π) = −2! Jadi deg(f) = −2 (berputar 2 kali searah jarum jam). Latihan: Hitung derajat peta f(z) = z⁵/z̄ pada S¹.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi paling mudah dari derajat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kajian kasus penuh Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda menjadi negatif untuk putaran searah jarum jam (seperti z̄).</p>
  </details>
  <details>
  <summary><h3>C. Derajat refleksi r: Sⁿ → Sⁿ bernilai −1</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Derajat refleksi r: Sⁿ → Sⁿ bernilai −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa mencerminkan satu koordinat pada Sⁿ ⊂ ℝ^{n+1} selalu membalik orientasi sehingga deg(r) = −1.</p>
  <h4>Poin bahasan</h4><p>r(x₀, x₁, ..., x_n) = (−x₀, x₁, ..., x_n); pembalikan orientasi lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah refleksi yang membalik tanda satu koordinat pada Sⁿ ⊂ ℝ^{n+1} selalu memiliki derajat −1 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat multiplikatif derajat atau pembalikan tanda generator di H̃₀(S⁰) diikuti induksi suspensi H̃_k(Sᵏ) ≅ H̃_{k−1}(S^{k−1}).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹: refleksi r(x, y) = (x, −y) sama dengan konjugasi kompleks z̄ yang memiliki deg = −1! Pada S²: refleksi terhadap bidang ekuator (x, y, z) ↦ (x, y, −z) juga memiliki deg = −1! Latihan: Tentukan derajat dari peta (x, y, z) ↦ (−x, −y, z) pada S² (komposisi 2 refleksi = rotasi 180°!).</p>
  <h4>Batas Cakupan</h4><p>Bahan dasar untuk menghitung derajat peta antipodal.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan di Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap peta isometri Sⁿ → Sⁿ memiliki derajat +1.</p>
  </details>
  <details>
  <summary><h3>D. Derajat peta antipodal a(x) = −x bernilai (−1)^{n+1}</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Derajat peta antipodal a(x) = −x bernilai (−1)^{n+1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus deg(a) = (−1)^{n+1} pada Sⁿ dengan menulis peta antipodal sebagai komposisi n + 1 refleksi koordinat.</p>
  <h4>Poin bahasan</h4><p>a = r₀ ∘ r₁ ∘ ... ∘ r_n; n genap ⇒ deg(a) = −1; n ganjil ⇒ deg(a) = +1.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta antipodal a: Sⁿ → Sⁿ, a(x) = −x, merupakan komposisi n + 1 refleksi sehingga memiliki deg(a) = (−1)^{n+1} (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya koordinat pada ℝ^{n+1} (yakni n + 1), lalu pangkatkan (−1) dengan n + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹ (n = 1): a(x, y) = (−x, −y) adalah rotasi 180° sehingga deg = (−1)² = +1! Pada S² (n = 2): a(x, y, z) = (−x, −y, −z) memiliki deg = (−1)³ = −1! Latihan: Tentukan derajat peta antipodal pada S³, S⁴, dan S⁵.</p>
  <h4>Batas Cakupan</h4><p>Hasil paling penting untuk membuktikan Teorema Bola Berbulu (Bab 10.A).</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang di Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Menulis (−1)ⁿ alih-alih (−1)^{n+1} karena lupa bahwa Sⁿ berada di dalam ℝ^{n+1}.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menebak derajat empat peta sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan menebak derajat empat peta sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan derajat bagi peta konstan, rotasi, refleksi ganda, dan peta tak surjektif pada Sⁿ.</p>
  <h4>Poin bahasan</h4><p>Rotasi 90° di S¹; refleksi 3 sumbu di S²; peta konstan; peta non-surjektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap peta f: Sⁿ → Sⁿ yang tidak surjektif selalu homotopi ke peta konstan sehingga memiliki deg(f) = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dulu apakah f surjektif (jika ada 1 titik terlewat → langsung 0!), lalu cek apakah f homotopi ke identitas (→ +1) atau refleksi (→ −1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹: rotasi 90° homotopi ke identitas (via rotasi θ) → deg = +1! Peta f(x, y) = (|x|, |y|) gagal surjektif (hanya di kuadran I) → deg = 0! Latihan: Tentukan derajat peta f(x, y, z) = (x, y, |z|) pada S².</p>
  <h4>Batas Cakupan</h4><p>Latihan pengenalan awal derajat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode hitung lokal di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira rotasi 90° mengubah derajat karena tidak mengembalikan titik ke posisi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Menghitung derajat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode utama menghitung derajat peta kontinu Sⁿ → Sⁿ: penjumlahan derajat lokal di atas prapeta titik regular y serta melalui suspensi.</p>
  <details>
  <summary><h3>A. Rumus derajat lokal: deg(f) = Σ_{x ∈ f⁻¹(y)} deg_x(f)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Rumus derajat lokal: deg(f) = Σ_{x ∈ f⁻¹(y)} deg_x(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan indeks orientasi lokal (+1 atau −1) pada semua titik prapeta x ∈ f⁻¹(y) yang berjumlah berhingga.</p>
  <h4>Poin bahasan</h4><p>Homologi lokal H_n(U_x, U_x \ {x}) → H_n(V, V \ {y}); jumlah berhingga deg_x(f).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f⁻¹(y) berhingga untuk suatu titik y ∈ Sⁿ, maka deg(f) = Σ_{x ∈ f⁻¹(y)} deg_x(f), di mana deg_x(f) adalah derajat lokal di sekitar x (Hatcher, 2002, Bab 2, Proposisi 2.30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu titik target y yang prapetanya f⁻¹(y) sedikit dan berhingga; hitung tanda (+1 mempertahankan orientasi, −1 membalik orientasi) di tiap x ∈ f⁻¹(y); lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada peta f(z) = z³ di S¹: pilih y = 1; prapetanya adalah {1, e^{2πi/3}, e^{4πi/3}} (3 titik!). Di ketiganya, sudut bertambah 3 kali searah positif sehingga deg_x = +1 → deg(f) = 1 + 1 + 1 = 3! Latihan: Hitung deg(f) untuk f(z) = z⁴ dengan metode jumlah lokal.</p>
  <h4>Batas Cakupan</h4><p>Alat hitung derajat paling kuat dan paling praktis.</p>
  <h4>Keterkaitan</h4><p>Memakai homologi lokal eksisi dari Buku 32 Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai rumus pada titik y yang prapetanya f⁻¹(y) berupa busur tak hingga.</p>
  </details>
  <details>
  <summary><h3>B. Menghitung derajat lokal memakai tanda determinan Jacobian</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Menghitung derajat lokal memakai tanda determinan Jacobian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada peta mulus f: Sⁿ → Sⁿ, menggunakan tanda det(Df(x)) (positif → +1, negatif → −1) di titik regular.</p>
  <h4>Poin bahasan</h4><p>Nilai regular y; tanda det(Df(x)); aplikasi pada peta polinom kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila f mulus dan x ∈ f⁻¹(y) adalah titik regular (det Df(x) ≠ 0), maka derajat lokalnya adalah +1 bila det Df(x) positif dan −1 bila det Df(x) negatif (Bredon, 1993, Bab IV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek det Df(x) ≠ 0 di tiap prapeta x; bila positif sumbang +1, bila negatif sumbang −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk peta z ↦ z² + z pada ℂ (diperluas ke S² = ℂ̂): prapeta y = 10 ada 2 titik distinct dengan turunan f&#x27;(z) = 2z + 1 ≠ 0; peta holomorfik selalu ber-determinan |f&#x27;(z)|² positif → deg = 1 + 1 = 2! Latihan: Mengapa setiap polinom kompleks derajat d diperluas ke S² selalu memiliki derajat tepat d?</p>
  <h4>Batas Cakupan</h4><p>Jembatan indah ke Teorema Dasar Aljabar (Bab 10.C).</p>
  <h4>Keterkaitan</h4><p>Sangat berguna untuk menghitung derajat peta eksplisit.</p>
  <h4>Kesalahan umum</h4><p>Mengira det Df(x) = 3 berarti derajat lokalnya +3 (sebenarnya hanya +1 karena hanya tandanya yang dihitung!).</p>
  </details>
  <details>
  <summary><h3>C. Derajat peta suspensi: deg(Sf) = deg(f)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Derajat peta suspensi: deg(Sf) = deg(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa mensuspensi peta f: Sⁿ → Sⁿ menjadi Sf: S^{n+1} → S^{n+1} selalu mempertahankan nilai derajatnya.</p>
  <h4>Poin bahasan</h4><p>Diagram komutatif Mayer-Vietoris suspensi; ∂ ∘ (Sf)_* = f_* ∘ ∂.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap peta kontinu f: Sⁿ → Sⁿ, peta suspensinya Sf: S^{n+1} → S^{n+1} memenuhi deg(Sf) = deg(f) (Hatcher, 2002, Bab 2, Proposisi 2.33).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pakai kealamian isomorfisma suspensi ∂: H̃_{n+1}(S^{n+1}) → H̃_n(Sⁿ) untuk langsung memindahkan bilangan d tanpa menghitung ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari f(z) = z^k pada S¹ (deg = k), suspensi berulangnya langsung membangun peta kontinu g: Sⁿ → Sⁿ berderajat k untuk sembarang dimensi n ≥ 1 dan sembarang k ∈ ℤ! Latihan: Jelaskan bagaimana membangun peta S³ → S³ berderajat −5.</p>
  <h4>Batas Cakupan</h4><p>Membuktikan keberadaan peta berderajat k di semua dimensi n ≥ 1.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9.A Buku 32 dengan derajat.</p>
  <h4>Kesalahan umum</h4><p>Mengira mensuspensi peta S¹ → S¹ mengalikan derajatnya dengan 2.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung derajat pada ruang proyektif dan penutup S² → ℝP²</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Menghitung derajat pada ruang proyektif dan penutup S² → ℝP².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi derajat komposisi peta kuotient q: S² → ℝP² dan mengaitkannya dengan paritas.</p>
  <h4>Poin bahasan</h4><p>Dua titik antipodal; pengaruh tanda (−1)^{n+1} dari Bab 7.D.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kontinu f: Sⁿ → Sⁿ yang bersifat genap (f(−x) = f(x)) memiliki derajat genap bila n genap, sedangkan peta ganjil (f(−x) = −f(x)) memiliki derajat ganjil (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta q(x) = q(−x) untuk menjumlahkan derajat lokal secara berpasangan atas {x, −x} di dalam Sⁿ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹, setiap peta f(−z) = −f(z) (seperti f(z) = z³ atau z⁵) selalu memiliki derajat ganjil, sedangkan f(−z) = f(z) (seperti z² atau z⁴) selalu memiliki derajat genap! Latihan: Cek paritas derajat f(z) = z⁶ dan g(z) = z⁻³ pada S¹.</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju Teorema Borsuk-Ulam.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7.D dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan sifat paritas saat f adalah peta ganjil di dimensi genap.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menghitung derajat empat peta S¹ → S¹ dan S² → S²</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan menghitung derajat empat peta S¹ → S¹ dan S² → S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan derajat empat peta eksplisit menggunakan jumlah lokal, suspensi, atau komposisi.</p>
  <h4>Poin bahasan</h4><p>f₁(z) = z⁻⁴; f₂(z) = z³·z̄; f₃ = S(z²) pada S²; f₄ = refleksi pada ℝ³ dibatasi ke S².</p>
  <h4>Definisi &amp; notasi</h4><p>Penggabungan aturan komposisi, sifat suspensi, dan derajat lokal memungkinkan perhitungan derajat hampir semua peta standar secara cepat (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis metode yang dipilih (winding number / jumlah lokal / komposisi) sebelum menyimpulkan bilangan bulat d.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci cepat: f₁(z) = z⁻⁴ → −4; f₂(z) = z³·z̄ = z² → +2; f₃ = S(z²) → +2; f₄(x, y, z) = (x, −y, z) → −1! Latihan: Hitung derajat dari f₅(z) = (z²·z̄³) pada S¹.</p>
  <h4>Batas Cakupan</h4><p>Latihan keterampilan inti Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan sifat aljabar derajat di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan z³·z̄ menjadi z⁴ alih-alih z² (ingat z·z̄ = 1 pada S¹!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Sifat derajat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tujuh sifat aljabar dan homotopi dari deg(f), yang mengubah banyak persoalan topologi menjadi aritmetika bilangan bulat sederhana.</p>
  <details>
  <summary><h3>A. Invariansi homotopi: f ≃ g ⇒ deg(f) = deg(g)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Invariansi homotopi: f ≃ g ⇒ deg(f) = deg(g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa dua peta Sⁿ → Sⁿ yang homotopi pasti memiliki derajat sama (dan sebaliknya menurut Teorema Hopf).</p>
  <h4>Poin bahasan</h4><p>f ≃ g ⇒ f_* = g_* ⇒ deg(f) = deg(g); penolakan homotopi via beda derajat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f, g: Sⁿ → Sⁿ homotopi, maka deg(f) = deg(g); akibatnya peta berderajat berbeda mustahil homotopi (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan dua peta f dan g tidak homotopi, cukup hitung deg(f) dan deg(g) lalu tunjukkan keduanya berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta identitas (deg = 1) dan peta antipodal pada S² (deg = −1) tidak mungkin homotopi! Sebaliknya pada S¹ (deg = 1 dan deg = 1) keduanya memang homotopi melalui rotasi kontinu! Latihan: Tunjukkan bahwa f(z) = z² dan g(z) = z̄ tidak homotopi pada S¹.</p>
  <h4>Batas Cakupan</h4><p>Sifat dasar dari fungtorialitas homologi.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam seluruh aplikasi Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira deg(f) = deg(g) hanya membuktikan f ≃ g di S¹ (di Sⁿ juga benar oleh Hopf, tapi tak berlaku untuk domain sembarang!).</p>
  </details>
  <details>
  <summary><h3>B. Sifat multiplikatif komposisi: deg(g ∘ f) = deg(g) · deg(f)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Sifat multiplikatif komposisi: deg(g ∘ f) = deg(g) · deg(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan aturan perkalian derajat langsung dari (g ∘ f)_* = g_* ∘ f_* pada ℤ.</p>
  <h4>Poin bahasan</h4><p>deg(g ∘ f) = deg(g)·deg(f); akibat jika f ekuivalensi homotopi maka deg(f) = ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua peta kontinu f, g: Sⁿ → Sⁿ, berlaku deg(g ∘ f) = deg(g) · deg(f) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung masing-masing derajat secara terpisah lalu kalikan kedua bilangan bulatnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f(z) = z³ dan g(z) = z̄², maka deg(g ∘ f) = (−2) × 3 = −6! Akibat penting: setiap homeomorfisma Sⁿ → Sⁿ wajib punya derajat +1 atau −1 karena d·d&#x27; = 1 di ℤ! Latihan: Buktikan tidak ada peta kontinu f, g: S² → S² dengan g ∘ f = id apabila deg(f) = 2.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara aljabar mengapa hanya ±1 yang dapat terbalikkan.</p>
  <h4>Keterkaitan</h4><p>Digunakan pada Bab 10.D (grup bekerja bebas pada S²ⁿ).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan deg(g) + deg(f) alih-alih mengalikannya pada komposisi peta.</p>
  </details>
  <details>
  <summary><h3>C. Jika f tidak memiliki titik tetap, maka deg(f) = (−1)^{n+1}</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Jika f tidak memiliki titik tetap, maka deg(f) = (−1)^{n+1}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dengan homotopi garis lurus bahwa peta tanpa titik tetap wajib homotopi ke peta antipodal a(x) = −x.</p>
  <h4>Poin bahasan</h4><p>H(x, t) = ((1−t)f(x) − tx) / ‖(1−t)f(x) − tx‖; penyebut tak nol sebab f(x) ≠ x.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f: Sⁿ → Sⁿ tidak memiliki titik tetap (f(x) ≠ x untuk semua x ∈ Sⁿ), maka f homotopi ke peta antipodal sehingga deg(f) = (−1)^{n+1} (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa penyebut (1 − t)f(x) − tx = 0: hanya bisa terjadi saat f(x) = x (mustahil sebab tak ada titik tetap!); sehingga homotopi menuju −x sah!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika f: S¹ → S¹ tidak punya titik tetap, pasti deg(f) = +1 (seperti rotasi!). Jika f: S² → S² tidak punya titik tetap, pasti deg(f) = −1! Latihan: Akibat langsung: mengapa setiap peta f: S² → S² berderajat 2 pasti memiliki minimal satu titik tetap?</p>
  <h4>Batas Cakupan</h4><p>Lemma kunci menuju Teorema Bola Berbulu dan titik tetap bola.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan pada Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda: bila f(x) ≠ −x (tidak memetakan ke antipodal), maka f homotopi ke +id (deg = +1)!</p>
  </details>
  <details>
  <summary><h3>D. Jika f tidak surjektif, maka deg(f) = 0</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Jika f tidak surjektif, maka deg(f) = 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa melewatkan satu titik p ∈ Sⁿ memaksa peta f memfaktorkan lewat Sⁿ \ {p} ≅ ℝⁿ yang kontraktibel.</p>
  <h4>Poin bahasan</h4><p>f: Sⁿ → Sⁿ \ {p} ↪ Sⁿ; H_n(ℝⁿ) = 0 ⇒ f_* = 0 ⇒ deg(f) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f: Sⁿ → Sⁿ tidak surjektif, maka f_* memfaktorkan melalui H_n(Sⁿ \ {p}) = 0 sehingga deg(f) = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu titik p ∉ f(Sⁿ); tulis f sebagai komposisi ke ruang kontraktibel ℝⁿ diikuti inklusi, lalu simpulkan f_* = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Akibat kontrapositifnya sangat kuat: setiap peta kontinu f: Sⁿ → Sⁿ dengan deg(f) ≠ 0 PASTI surjektif! Latihan: Gunakan fakta ini untuk menunjukkan bahwa setiap peta kontinu f: S¹ → S¹ berderajat −3 pasti melewati setiap titik di lingkaran minimal 3 kali (secara umum minimal 1 kali).</p>
  <h4>Batas Cakupan</h4><p>Digunakan dalam bukti Teorema Dasar Aljabar (Bab 10.C).</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat aljabar dasar Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan deg(f) = 0 memaksa f tidak surjektif (salah: bisa surjektif lalu ditarik mundur!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menggunakan empat sifat derajat untuk menolak klaim</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan menggunakan empat sifat derajat untuk menolak klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan empat soal pendek dengan mengombinasikan sifat (A)–(D) tanpa satu pun perhitungan rantai.</p>
  <h4>Poin bahasan</h4><p>Cek homotopi; cek titik tetap; cek surjektivitas; cek invers homotopi.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat sifat inti derajat (homotopi, multiplikatif, tanpa titik tetap, tak surjektif) bekerja sebagai satu paket argumen kilat di seluruh topologi aljabar (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan pernyataan soal dengan salah satu dari empat sifat (A)–(D) untuk menghasilkan bukti 2 baris.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: &#x27;Apakah peta f: S² → S² berderajat 0 bisa tidak memiliki titik tetap?&#x27; Jawab: Tidak, karena tanpa titik tetap memaksa deg(f) = (−1)³ = −1 ≠ 0! Latihan: Buktikan bahwa setiap peta kontinu f: S⁴ → S⁴ dengan f(x) ≠ x dan f(x) ≠ −x tidak mungkin ada.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis penutup Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan empat aplikasi besar di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari contoh eksplisit ketika kontradiksi sifat derajat langsung menggugurkan keberadaan peta.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemakaian derajat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan empat aplikasi mahakarya dari derajat pemetaan: Teorema Bola Berbulu, grup yang bekerja bebas pada S²ⁿ, Teorema Dasar Aljabar, serta pengantar Teorema Titik Tetap Lefschetz.</p>
  <details>
  <summary><h3>A. Teorema Bola Berbulu (Hairy Ball Theorem)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Teorema Bola Berbulu (Hairy Ball Theorem).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bola Sⁿ memiliki medan vektor singgung tak nol di mana-mana jika dan hanya jika n ganjil.</p>
  <h4>Poin bahasan</h4><p>S²ⁿ tak punya medan vektor tak nol; kontradiksi deg(id) = 1 vs deg(a) = −1; contoh n ganjil: (−y, x).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Bola Berbulu: Sⁿ mengakui medan vektor kontinu tak nol di mana-mana jika dan hanya jika n ganjil (Hatcher, 2002, Bab 2, Teorema 2.28).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk n genap, andaikan ada medan vektor satuan v(x) ⊥ x; bentuk homotopi H(x, t) = cos(πt)x + sin(πt)v(x) dari id ke antipodal (−id) → kontradiksi 1 = deg(id) = deg(−id) = (−1)^{n+1} = −1!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S¹ (n = 1, ganjil): v(x, y) = (−y, x) tidak pernah nol! Pada S² (n = 2, genap): tidak mungkin menyisir seluruh bulu bola tanpa menyisakan minimal satu pusaran (titik nol)! Latihan: Tuliskan medan vektor satuan tak nol eksplisit pada S³ ⊂ ℝ⁴.</p>
  <h4>Batas Cakupan</h4><p>Salah satu teorema paling terkenal bagi masyarakat umum.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 7.D dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa v(x) wajib tegak lurus terhadap x agar ‖cos(πt)x + sin(πt)v(x)‖ = 1.</p>
  </details>
  <details>
  <summary><h3>B. Hanya ℤ₂ (atau grup trivial) yang bekerja bebas pada S²ⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Hanya ℤ₂ (atau grup trivial) yang bekerja bebas pada S²ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa satu-satunya grup nontrivial yang dapat bertindak bebas secara homeomorfisma pada bola berdimensi genap S²ⁿ adalah ℤ₂.</p>
  <h4>Poin bahasan</h4><p>g ≠ e bebas ⇒ tak ada titik tetap ⇒ deg(g) = −1; homomorfisma deg: G → {±1} injektif!</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap grup yang bekerja bebas secara kontinu pada S²ⁿ harus isomorfik terhadap grup trivial atau ℤ₂ karena peta derajat G → {±1} bersifat injektif (Hatcher, 2002, Bab 2, Proposisi 2.29).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap g ∈ G \ {e} tidak punya titik tetap pada S²ⁿ sehingga deg(g) = (−1)^{2n+1} = −1; akibatnya kernel homomorfisma deg: G → {±1} hanya {e}!</p>
  <h4>Contoh &amp; latihan</h4><p>Karena {±1} hanya beranggotakan 2 elemen, |G| ≤ 2! Contoh nyata untuk |G| = 2 adalah peta antipodal yang menghasilkan ℝP²ⁿ! Latihan: Mengapa bukti yang sama tidak melarang grup siklik ℤ_m (m ≥ 3) bekerja bebas pada S¹ maupun S³?</p>
  <h4>Batas Cakupan</h4><p>Bukti sangat pendek namun berdaya jangkau besar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 9.B dan Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira hal ini juga berlaku bagi bola berdimensi ganjil S³ (salah: S³ memuat ruang lensa L(p, q)!).</p>
  </details>
  <details>
  <summary><h3>C. Bukti topologis Teorema Dasar Aljabar (via derajat S¹)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Bukti topologis Teorema Dasar Aljabar (via derajat S¹).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap polinom monik kompleks p(z) berderajat n ≥ 1 wajib mempunyai minimal satu akar kompleks.</p>
  <h4>Poin bahasan</h4><p>Andaikan p(z) ≠ 0; lingkaran jari-jari R besar → homotopi p(Rz)/|p(Rz)| ke zⁿ (deg = n); R = 0 → konstan (deg = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika polinom monik kompleks p(z) berderajat n ≥ 1 tidak memiliki akar di ℂ, maka peta S¹ → S¹ dari lingkaran R besar memberi deg = n sementara dari R = 0 memberi deg = 0, kontradiksi (Hatcher, 2002, Bab 1 &amp; Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis homotopi H(z, t) = p(Rz) / |p(Rz)| saat R turun kontinu dari R₀ besar (suku zⁿ mendominasi → deg = n) ke R = 0 (konstan p(0)/|p(0)| → deg = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p(z) = z³ + 2z + 1: pada R = 10, |z³| = 1000 mendominasi |2z + 1| = 21 sehingga peta pada S¹ memiliki bilangan lilitan 3; kontradiksi dengan derajat 0 bila tak ada akar! Latihan: Mengapa pembuktian ini membutuhkan derajat n ≥ 1 (di mana tepatnya n ≥ 1 dipakai)?</p>
  <h4>Batas Cakupan</h4><p>Alternatif elegan bukti Gauss memakai derajat S¹.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7.B dan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi syarat R cukup besar agar |zⁿ| lebih besar dari jumlah semua suku berderajat lebih rendah.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar angka Lefschetz dan Teorema Titik Tetap Lefschetz</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Pengantar angka Lefschetz dan Teorema Titik Tetap Lefschetz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan angka Lefschetz τ(f) = Σ (−1)ⁿ tr(f_*: H_n → H_n) sebagai generalisasi besar dari karakteristik Euler (saat f = id).</p>
  <h4>Poin bahasan</h4><p>τ(f) = Σ (−1)ⁿ tr(f_*); τ(id) = χ(X); τ(f) ≠ 0 ⇒ f punya titik tetap!</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Titik Tetap Lefschetz: jika X kompleks CW berhingga dan f: X → X kontinu memenuhi τ(f) = Σ (−1)ⁿ tr(f_{*,n}) ≠ 0, maka f wajib memiliki minimal satu titik tetap (Hatcher, 2002, Bab 2, §2.C, Teorema 2C.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jejak (trace) peta linear f_* pada bagian bebas H_n(X) untuk tiap dimensi n, beri tanda (−1)ⁿ, jumlahkan; bila hasilnya ≠ 0 langsung simpulkan ada titik tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S²: untuk peta f berderajat d, f_* = 1 di H₀ dan f_* = d di H₂ sehingga τ(f) = 1 + d! Maka setiap peta f: S² → S² dengan d ≠ −1 wajib memiliki titik tetap! Pada ℝP² (H₀ = ℤ, H₁ = ℤ₂, H₂ = 0): τ(f) = 1 ≠ 0 untuk SEMUA f, sehingga setiap peta kontinu ℝP² → ℝP² selalu punya titik tetap! Latihan: Hitung τ(f) untuk peta antipodal pada S²ⁿ dan S^{2n+1}.</p>
  <h4>Batas Cakupan</h4><p>Pengantar puncak sesuai Batas Cakupan Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Buku 33 (homologi sel + Euler + derajat) dalam satu teorema besar.</p>
  <h4>Kesalahan umum</h4><p>Mengira τ(f) = 0 membuktikan f pasti tidak memiliki titik tetap (hanya syarat cukup, bukan perlu!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan menerapkan Lefschetz pada ℝP²ⁿ dan ℂP²ⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan menerapkan Lefschetz pada ℝP²ⁿ dan ℂP²ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung angka Lefschetz bagi sembarang peta kontinu pada ℝP²ⁿ dan ℂP²ⁿ untuk menyimpulkan sifat titik tetap wajib.</p>
  <h4>Poin bahasan</h4><p>ℝP²ⁿ: semua H_{k≥1} ber-rank 0 → τ(f) = 1; ℂP²ⁿ: f_*(α) = dα, f_*(α²) = d²α² → τ(f) = 1 + d + d² positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap bilangan real memenuhi 1 + d + d² + ... + d²ⁿ positif (tak pernah nol untuk d ∈ ℤ), setiap peta kontinu ℂP²ⁿ → ℂP²ⁿ wajib memiliki titik tetap (Hatcher, 2002, Bab 2, §2.C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan rank H_k, hitung tr(f_*) di tiap dimensi genap/ganjil, lalu uji apakah τ(f) dapat bernilai 0 untuk suatu integer d.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℂP²: H₀ = ℤ, H₂ = ℤ, H₄ = ℤ; peta f_* pada generator α adalah d, dan pada α² adalah d² (dari struktur cincin kohomologi!). Maka τ(f) = 1 + d + d² = (d + 0,5)² + 0,75 positif untuk SEMUA d ∈ ℤ! Latihan: Tunjukkan mengapa τ(f) untuk ℂP¹ = S² masih bisa bernilai 0 (ambil d = −1!).</p>
  <h4>Batas Cakupan</h4><p>Latihan pengayaan penutup blok teori Bab 1–10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel rujukan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasukkan torsi ℤ₂ dari H₁(ℝP²ⁿ) ke dalam perhitungan trace τ(f).</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel bangun dan Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh data struktur sel minimal (c₀, c₁, c₂, ...), homologi, karakteristik Euler, dan sifat titik tetap wajib dalam satu tabel rujukan utama.</p>
  <details>
  <summary><h3>A. Merumuskan kolom ruang, sel minimal, homologi, dan Euler</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Merumuskan kolom ruang, sel minimal, homologi, dan Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan header lima kolom baku: Ruang X, Sel Minimal (c_k), Homologi H_k, Euler χ(X), dan Catatan Derajat/Lefschetz.</p>
  <h4>Poin bahasan</h4><p>Header 5 kolom baku; konsistensi antara χ_sel dan χ_hom.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian tabular memudahkan audit cepat atas kesesuaian Σ(−1)ⁿ c_n dengan Σ(−1)ⁿ rank H_n (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun lima judul kolom tetap dan selalu tuliskan syarat dimensi n atau genus g pada tiap baris keluarga ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris acuan: S² | (1, 0, 1) | (ℤ, 0, ℤ) | 2 | τ(f) = 1 + deg(f). Latihan: Susun baris kerangka serupa untuk S³ dan torus T².</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan data V, E, F bangun Platonis dengan struktur sel minimal tanpa memberi keterangan.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris ruang bola dan permukaan klasik</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris ruang bola dan permukaan klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi tabel untuk S¹, S², Sⁿ, T², K, ℝP², dan Σ_g.</p>
  <h4>Poin bahasan</h4><p>Tujuh ruang utama; nilai χ tepat; penanda torsi ℤ₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai karakteristik Euler membedakan langsung seluruh permukaan orientabel Σ_g (χ = 2 − 2g) serta memisahkan S² (χ = 2) dari ℝP² (χ = 1) dan T² (χ = 0) (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh hasil terverifikasi dari Bab 2–6 dan periksa kembali rumus χ = 2 − 2g untuk Σ_g.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris ℝP²: (1, 1, 1) | (ℤ, ℤ₂, 0) | χ = 1 | τ(f) = 1 (punya titik tetap!). Baris Σ₂: (1, 4, 1) | (ℤ, ℤ⁴, ℤ) | χ = −2 | orientabel. Latihan: Tambahkan baris ke-8 untuk permukaan non-orientabel N₃ = #₃ ℝP².</p>
  <h4>Batas Cakupan</h4><p>Bank referensi utama Buku 33.</p>
  <h4>Keterkaitan</h4><p>Dipakai untuk mengecek latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menulis χ(K) = −1 (salah: botol Klein punya χ = 1 − 2 + 1 = 0!).</p>
  </details>
  <details>
  <summary><h3>C. Mengisi baris ruang berdimensi tinggi: ℝP³, ℝP⁴, ℂP², S¹ × S²</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Mengisi baris ruang berdimensi tinggi: ℝP³, ℝP⁴, ℂP², S¹ × S².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi baris bagi ruang dimensi 3 dan 4 guna melihat perbedaan jelas torsi dan jumlah sel.</p>
  <h4>Poin bahasan</h4><p>ℝP³ (χ = 0), ℝP⁴ (χ = 1), ℂP² (χ = 3), S¹ × S² (χ = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang proyektif nyata ℝPⁿ, nilai χ = 1 untuk n genap dan χ = 0 untuk n ganjil; sementara χ(ℂPⁿ) = n + 1 untuk semua n (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi keempat baris dengan urutan lengkap mulai dari c₀ hingga dimensi tertinggi masing-masing ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris ℂP²: (1, 0, 1, 0, 1) | (ℤ, 0, ℤ, 0, ℤ) | χ = 3 | tiap peta punya titik tetap! Baris ℝP³: (1, 1, 1, 1) | (ℤ, ℤ₂, 0, ℤ) | χ = 0 | orientabel. Latihan: Tambahkan baris untuk ℂP³ (χ = 4).</p>
  <h4>Batas Cakupan</h4><p>Memperluas cakupan tabel di atas permukaan 2D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 16 (estimasi cepat Euler).</p>
  <h4>Kesalahan umum</h4><p>Mengira ℝP³ bersifat non-orientabel seperti ℝP² (salah: ℝPⁿ orientabel saat n ganjil!).</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris dengan χ_sel = χ_hom</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris dengan χ_sel = χ_hom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit seluruh baris tabel memakai tes kesamaan ganda Σ(−1)ⁿ c_n = Σ(−1)ⁿ β_n.</p>
  <h4>Poin bahasan</h4><p>Daftar cek per baris; mengabaikan torsi saat menghitung β_n; cek paritas χ.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris valid dalam tabel homologi seluler wajib menghasilkan χ_sel tepat sama dengan χ_hom (Hatcher, 2002, Bab 2, Teorema 2.44).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap baris, hitung kedua angka secara terpisah dari kolom 2 (sel) dan kolom 3 (Betti), lalu tandai tanda cocok (=).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baris N₃: sel (1, 3, 1) → 1 − 3 + 1 = −1; homologi (ℤ, ℤ² ⊕ ℤ₂, 0) → Betti (1, 2, 0) → 1 − 2 + 0 = −1 → COCOK! Latihan: Jalankan cek ganda pada baris ℝP⁴ dan baris S¹ × S².</p>
  <h4>Batas Cakupan</h4><p>Disiplin audit ketepatan tabel.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah ketik data referensi.</p>
  <h4>Kesalahan umum</h4><p>Menghitung β₁(N₃) = 3 karena ikut menghitung suku torsi ℤ₂.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membaca tabel untuk menyangkal klaim</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan membaca tabel untuk menyangkal klaim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan tabel 11.B–11.C guna mematahkan tiga klaim salah tentang Euler, torsi, dan titik tetap.</p>
  <h4>Poin bahasan</h4><p>Klaim &#x27;χ = 0 ⇒ homologi sama&#x27;; &#x27;dimensi 2 tanpa sel-1&#x27;; &#x27;χ = 1 ⇒ kontraktibel&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemindaian baris tabel dengan premis sama namun konklusi berbeda langsung memberikan contoh penyangkal instan (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebut dua baris berbeda dari tabel untuk membantah klaim penyamaan (misal T² dan K sama-sama χ = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim: &#x27;Setiap ruang kompleks CW berhingga dengan χ = 1 pasti kontraktibel.&#x27; Patahkan dengan ℝP² (χ = 1, tetapi H₁ = ℤ₂ ≠ 0 sehingga tidak kontraktibel!)! Latihan: Patahkan klaim &#x27;Setiap bola Sⁿ memiliki peta kontinu tanpa titik tetap&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan penalaran berbasis tabel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira nilai χ = 1 cukup untuk menyimpulkan ruang homotopi ke satu titik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum homologi sel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima jebakan paling sering muncul pada homologi seluler, karakteristik Euler, derajat, dan Lefschetz beserta saksi koreksinya.</p>
  <details>
  <summary><h3>A. Memasukkan bagian torsi ke dalam perhitungan χ atau τ(f)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Memasukkan bagian torsi ke dalam perhitungan χ atau τ(f).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan aljabar yang ikut menghitung ℤ_m sebagai rank 1 pada rumus Euler atau jejak Lefschetz.</p>
  <h4>Poin bahasan</h4><p>Hanya rank bebas β_n yang dihitung; saksi ℝP² (H₁ = ℤ₂ tetapi β₁ = 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Baik karakteristik Euler χ maupun angka Lefschetz τ(f) didefinisikan murni dari bagian bebas (H_n / Torsi), sehingga grup torsi berhingga selalu menyumbang 0 (Hatcher, 2002, Bab 2, Teorema 2.44).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menghitung β_n atau tr(f_*), coret terlebih dahulu seluruh faktor torsi ℤ_m dari ekspresi grup homologi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝP² (ℤ, ℤ₂, 0): β = (1, 0, 0) sehingga χ = 1 (bukan 1 − 1 = 0!), dan τ(f) = 1 untuk setiap peta kontinu (bukan bergantung pada H₁!). Latihan: Hitung χ(ℝP² # ℝP²) dari (ℤ, ℤ ⊕ ℤ₂, 0) setelah mencoret torsi.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan nomor satu pada homologi seluler dan Lefschetz.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 5.A dan Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis rank(ℤ ⊕ ℤ₂) = 2 alih-alih 1.</p>
  </details>
  <details>
  <summary><h3>B. Salah menempelkan tanda orientasi pada operator batas d₂</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Salah menempelkan tanda orientasi pada operator batas d₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan beda hasil antara menulis d₂(e²) = a + b + a − b = 2a (botol Klein) vs a + b − a − b = 0 (torus).</p>
  <h4>Poin bahasan</h4><p>Arah jarum jam pada batas poligon; a⁻¹ menjadi −a; pengecekan ulang lewat χ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan satu tanda minus saat membaca kata batas poligon permukaan langsung mengubah hasil homologi dari orientabel (T²) menjadi non-orientabel (K) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri batas poligon satu arah penuh (berlawanan jarum jam), tulis +a bila searah panah tepi dan −a bila berlawanan panah, lalu jumlahkan suku sejenis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada persegi torus (aba⁻¹b⁻¹): d₂ = a + b − a − b = 0 → H₁ = ℤ², H₂ = ℤ. Pada persegi botol Klein (abab⁻¹): d₂ = a + b + a − b = 2a → H₁ = ℤ ⊕ ℤ₂, H₂ = 0! Latihan: Tuliskan d₂ untuk poligon persegi bertuliskan kata aabb (jumlah terhubung ℝP² # ℝP²).</p>
  <h4>Batas Cakupan</h4><p>Melindungi akurasi perhitungan poligon permukaan.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.C dan Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis semua sisi poligon bertanda positif tanpa melihat arah panah tepinya.</p>
  </details>
  <details>
  <summary><h3>C. Mengira derajat peta antipodal pada Sⁿ adalah (−1)ⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Mengira derajat peta antipodal pada Sⁿ adalah (−1)ⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan indeks dimensi saat menghitung derajat a(x) = −x.</p>
  <h4>Poin bahasan</h4><p>Sⁿ hidup di ℝ^{n+1}; n + 1 refleksi koordinat; cek S¹ (rotasi 180° = +1).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena bola Sⁿ tertanam di dalam ℝ^{n+1}, peta antipodal a(x) = −x adalah komposisi n + 1 refleksi sehingga deg(a) = (−1)^{n+1} (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu uji rumus ingatan pada S¹: rotasi 180° pada lingkaran jelas homotopi ke identitas (deg = +1), memaksa eksponen harus genap (1 + 1 = 2)!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika salah memakai (−1)ⁿ pada S², akan didapat deg(a) = +1 = deg(id) yang membatalkan seluruh bukti Teorema Bola Berbulu! Latihan: Uji apakah rumus (−1)^{n+1} cocok untuk S⁰ = {−1, 1}.</p>
  <h4>Batas Cakupan</h4><p>Menjaga ketepatan tanda pada seluruh Bab 7–10.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;a pada S² berderajat +1 karena n = 2 genap&#x27;.</p>
  </details>
  <details>
  <summary><h3>D. Mengira τ(f) = 0 berarti f tidak memiliki titik tetap</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Mengira τ(f) = 0 berarti f tidak memiliki titik tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan logika satu arah Teorema Titik Tetap Lefschetz dengan contoh nyata pada S² dan T².</p>
  <h4>Poin bahasan</h4><p>τ(f) ≠ 0 ⇒ ada titik tetap; kontrapositif: tak ada titik tetap ⇒ τ(f) = 0; saksi peta f = id di T².</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Titik Tetap Lefschetz bersifat satu arah: τ(f) = 0 tetap mengizinkan adanya titik tetap (contoh paling mencolok: identitas T² → T² memiliki τ(id) = χ(T²) = 0!) (Hatcher, 2002, Bab 2, §2.C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Lefschetz hanya untuk menyimpulkan &#x27;ada titik tetap&#x27; saat τ(f) ≠ 0, atau &#x27;bila tak ada titik tetap maka τ(f) wajib 0&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus T², peta identitas id(x) = x jelas memiliki tak hingga banyak titik tetap (seluruh torus!), padahal τ(id) = χ(T²) = 0! Latihan: Beri satu contoh peta kontinu S² → S² dengan τ(f) = 0 yang tetap mempunyai titik tetap.</p>
  <h4>Batas Cakupan</h4><p>Menjaga logika implikasi Lefschetz.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;karena τ(f) = 0 pada T², maka f tidak punya titik tetap&#x27;.</p>
  </details>
  <details>
  <summary><h3>E. Menganggap rumus V − E + F = 2 berlaku untuk semua bangun ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Menganggap rumus V − E + F = 2 berlaku untuk semua bangun ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dua pelanggaran sekaligus: bangun berlubang (torus, χ = 0) dan bangun berongga tak terhubung (dua bola lepas, χ = 4).</p>
  <h4>Poin bahasan</h4><p>Syarat terhubung + homeomorfik S²; rumus umum V − E + F = 2 − 2g.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus V − E + F = 2 hanya berlaku pada permukaan polihedron yang homeomorfik dengan S²; bagi permukaan orientabel bergenus g berlaku V − E + F = 2 − 2g (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa topologi bangun terlebih dahulu (apakah terhubung? ada lubang tembus? cangkang atau pejal?) sebelum menulis konstanta di ruas kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kubus terpisah membentuk ruang V = 16, E = 24, F = 12 → 16 − 24 + 12 = 4 (bukan 2!). Satu bingkai kubus berlubang 1 membentuk χ = 0! Latihan: Hitung V − E + F untuk cangkang prisma segi-4 yang ditembus satu lubang persegi dari muka depan ke belakang.</p>
  <h4>Batas Cakupan</h4><p>Menguatkan Bab 6.A dan 6.C.</p>
  <h4>Keterkaitan</h4><p>Sering diuji dalam soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai angka kanan 2 secara otomatis tanpa memeriksa jumlah komponen dan lubang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan banyak sel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan untuk mencacah sel CW, menuliskan operator batas d_k, dan menghitung grup homologi seluler dari ruang-ruang baru.</p>
  <details>
  <summary><h3>A. Soal mencacah sel minimal pada empat ruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal mencacah sel minimal pada empat ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan (c₀, c₁, c₂, c₃) bagi pita Möbius, S¹ ∨ S², T² \ {pt}, dan S² dengan satu sekat cakram.</p>
  <h4>Poin bahasan</h4><p>Pita Möbius: (1, 2, 1); S¹ ∨ S²: (1, 1, 1); T² \ {pt}: (1, 2, 0); S² ∪ D²: (1, 1, 3).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada T² \ {pt}, torus berlubang satu berdeformasi retrak ke rangka-1 nya S¹ ∨ S¹ sehingga hanya butuh 1 sel-0 dan 2 sel-1 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cobalah terlebih dahulu menyederhanakan ruang dengan retraksi deformasi (bila boleh) untuk meminimalkan banyaknya sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada S² ∪ D² (bola dengan sekat ekuator): pakai 1 titik di ekuator (e⁰), 1 lingkaran ekuator (e¹), dan 3 cakram (belahan atas, belahan bawah, sekat tengah → 3 sel-2) → (1, 1, 3) → χ = 1 − 1 + 3 = 3! (Cek Betti: S² ∨ S² punya 1 − 0 + 2 = 3!). Latihan: Tentukan struktur sel minimal bagi ℝP² \ {pt} (pita Möbius).</p>
  <h4>Batas Cakupan</h4><p>Latihan penting merancang struktur CW.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 1 dan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan lingkaran ekuator e¹ saat menempelkan 3 cakram pada S² ∪ D².</p>
  </details>
  <details>
  <summary><h3>B. Soal menyusun matriks d₂ dari kata batas poligon</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal menyusun matriks d₂ dari kata batas poligon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis rumus d₂ dan menghitung H₁, H₂ untuk poligon 6-sisi dengan dua identifikasi berbeda.</p>
  <h4>Poin bahasan</h4><p>Kata abc a⁻¹b⁻¹c⁻¹ vs kata a²b²c²; perubahan torsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kata batas pada poligon ber-sisi genap langsung memberikan satu kolom vektor integer d₂(e²) pada grup bebas C₁^{CW} (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan eksponen tiap huruf (a, b, c) di dalam kata batas untuk memperoleh koefisien masing-masing generator sel-1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kata a²b²c² (N₃): d₂(e²) = 2a + 2b + 2c = 2(a + b + c) → H₁ = ℤ² ⊕ ℤ₂, H₂ = 0! Untuk kata a b a⁻¹ b⁻¹ c d c⁻¹ d⁻¹ (Σ₂): d₂(e²) = 0 → H₁ = ℤ⁴, H₂ = ℤ! Latihan: Hitung d₂, H₁, dan H₂ untuk kata a b c a b⁻¹ c⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Melatih keterampilan membaca peta tempel permukaan.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 2.C dan Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggabungkan dua kemunculan huruf a di tempat terpisah dalam kata batas.</p>
  </details>
  <details>
  <summary><h3>C. Soal ruang seluler dengan peta tempel derajat m</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal ruang seluler dengan peta tempel derajat m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung homologi ruang M(ℤ_m, n) yang dibangun dari Sⁿ dengan menempel satu sel-(n+1) melalui peta berderajat m.</p>
  <h4>Poin bahasan</h4><p>0 → ℤ →^{×m} ℤ → 0; hasil H_n = ℤ_m, H_{n+1} = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Menempelkan satu sel-(n+1) pada bola Sⁿ melalui peta berderajat m ≥ 2 menghasilkan ruang Moore M(ℤ_m, n) dengan H̃_n = ℤ_m dan semua H̃_k lain nol (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kompleks rantai seluler yang hanya memiliki tiga sel (0, n, n + 1) dengan peta batas d_{n+1} = ×m.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk S² ditempel 1 sel-3 berderajat 4: H₀ = ℤ, H₁ = 0, H₂ = ℤ₄, H₃ = 0! (Cek Euler: sel 1 + 1 − 1 = 1; Betti 1 + 0 − 0 = 1!). Latihan: Hitung seluruh grup homologi bila kita menempelkan satu sel-3 berderajat 6 pada S² dan satu sel-4 berderajat 0.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan cara membangun ruang ber-torsi apa pun di dimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira H₃ = ℤ meski peta d₃ = ×4 bersifat injektif.</p>
  </details>
  <details>
  <summary><h3>D. Soal homologi seluler ruang produk S¹ × ℝP²</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Soal homologi seluler ruang produk S¹ × ℝP².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan struktur sel produk (1, 1) × (1, 1, 1) untuk mencacah sel S¹ × ℝP² dan membaca batas d_k.</p>
  <h4>Poin bahasan</h4><p>c₀ = 1, c₁ = 2, c₂ = 2, c₃ = 1; χ = 1 − 2 + 2 − 1 = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur sel produk S¹ × ℝP² memiliki tepat 6 sel total (1 sel-0, 2 sel-1, 2 sel-2, 1 sel-3) dengan χ = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya sel memakai perkalian polinomial (1 + t)(1 + t + t²) = 1 + 2t + 2t² + t³, lalu terapkan aturan batas Leibniz d(e × f) = (de) × f + (−1)^{dim e} e × (df).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan d(e¹) = 0, d(a¹) = 0, d(a²) = 2a¹: diperoleh d₂(a²) = 2a¹, d₂(e¹×a¹) = 0, dan d₃(e¹×a²) = −2(e¹×a¹)! Sehingga H₀ = ℤ, H₁ = ℤ ⊕ ℤ₂, H₂ = ℤ₂, H₃ = 0! Latihan: Verifikasi bahwa χ_hom = 1 − 1 + 0 − 0 = 0 cocok dengan χ_sel!</p>
  <h4>Batas Cakupan</h4><p>Contoh bagus penggunaan aturan batas Leibniz pada kompleks produk.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan dengan Künneth di tingkat lanjut.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor tanda (−1)^{dim e} pada rumus batas produk.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan kunci verifikasi silang Euler</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Pembahasan dan kunci verifikasi silang Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format kunci 4 baris untuk setiap soal homologi seluler: daftar sel, matriks/rumus d_k, hasil H_k, dan cek χ_sel = χ_hom.</p>
  <h4>Poin bahasan</h4><p>Empat baris baku; wajib menyertakan uji silang Euler.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan silang χ_sel = χ_hom adalah verifikasi paling murah dan efektif untuk menangkap salah hitung torsi atau rank (Hatcher, 2002, Bab 2, Teorema 2.44).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis berurutan: (1) (c_k); (2) peta d_k; (3) H_k; (4) χ_sel vs χ_hom.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;S¹ × ℝP²: (1, 2, 2, 1); d₂(a²)=2a¹, d₃(e¹×a²)=−2e¹×a¹; H=(ℤ, ℤ⊕ℤ₂, ℤ₂, 0); χ_sel=0=1−1+0−0=χ_hom.&#x27; Latihan: Lengkapi kunci 4 baris serupa untuk ℝP⁵.</p>
  <h4>Batas Cakupan</h4><p>Standar jawaban mandiri.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan perhitungan H_k tanpa pernah menjalankan cek akhir χ_sel = χ_hom.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Euler</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada perhitungan cepat karakteristik Euler memakai cacah sel, inklusi-eksklusi, produk, ruang penutup, dan hubungan V − E + F = 2 − 2g.</p>
  <details>
  <summary><h3>A. Soal menghitung (V, E, F) dari syarat sisi dan derajat</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal menghitung (V, E, F) dari syarat sisi dan derajat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan sistem persamaan pF = 2E = qV bersama V − E + F = 2 untuk bangun ruang beraturan dan campuran.</p>
  <h4>Poin bahasan</h4><p>Buckyball; prismatoid; limas segi-n; antiprisma.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap polihedron cembung yang seluruh mukanya segi-p dan tiap sudut berderajat q, rumus Euler memberi F = 4q / (2p + 2q − pq) (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi V = 2E/q dan F = 2E/p ke dalam V − E + F = 2, lalu selesaikan untuk E lebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Limas segi-n memiliki V = n + 1, E = 2n, dan F = n + 1. Cek Euler: (n + 1) − 2n + (n + 1) = 2 (selalu benar untuk semua n ≥ 3!). Latihan: Tentukan (V, E, F) untuk prisma segi-n dan buktikan V − E + F = 2.</p>
  <h4>Batas Cakupan</h4><p>Latihan aljabar poliedron klasik.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 6.A–6.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah sisi limas segi-n sebagai n + 1 (seharusnya 2n: n alas + n rusuk tegak!).</p>
  </details>
  <details>
  <summary><h3>B. Soal menghitung χ ruang majemuk dengan inklusi-eksklusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal menghitung χ ruang majemuk dengan inklusi-eksklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan χ dari ruang gabungan seperti T² # K, Σ₂ ∪_{S¹} S², dan tiga bola beririsan di satu titik.</p>
  <h4>Poin bahasan</h4><p>Rumus aditif χ(A∪B) = χ(A)+χ(B)−χ(A∩B); rumus jumlah terhubung χ(M₁#M₂) = χ(M₁)+χ(M₂)−2.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat aditif karakteristik Euler memampukan kita menghitung χ gabungan ruang majemuk tanpa merakit satu pun peta batas (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah ruang menjadi bagian yang nilai χ-nya sudah diketahui (seperti T², K, S², S¹), lalu terapkan inklusi-eksklusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: χ(T² # K) = χ(T²) + χ(K) − 2 = 0 + 0 − 2 = −2! (Cocok dengan N₄ sebab T² # K ≅ ℝP² # ℝP² # ℝP² # ℝP² dengan χ = 2 − 4 = −2!). Latihan: Hitung χ(Σ₃ # ℝP²) dan χ(S² ∨ T² ∨ ℝP²).</p>
  <h4>Batas Cakupan</h4><p>Latihan kecepatan kombinasi.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis χ(M₁ # M₂) = χ(M₁) + χ(M₂) tanpa pengurangan 2 cakram.</p>
  </details>
  <details>
  <summary><h3>C. Soal ruang penutup dan batasan kemungkinan lembar d</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal ruang penutup dan batasan kemungkinan lembar d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan χ(X̃) = d · χ(X) untuk menentukan apakah ruang A dapat menjadi penutup berlembar-d dari ruang B.</p>
  <h4>Poin bahasan</h4><p>Cek keterbagian χ(X̃) / χ(X) = d ∈ ℕ; contoh Σ₂ → ℝP² (tidak mungkin karena χ negatif vs positif!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X̃ penutup berlembar-d dari X, maka χ(X̃) dan χ(X) harus memiliki tanda sama (atau keduanya nol) dan χ(X̃) harus habis dibagi χ(X) (Hatcher, 2002, Bab 1 &amp; Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ(X̃) dan χ(X), lalu periksa apakah rasio d = χ(X̃)/χ(X) berupa bilangan bulat positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Dapatkah Σ₃ (χ = −4) menutupi Σ₂ (χ = −2)? Cek d = (−4)/(−2) = 2 (bulat positif → MUNGKIN secara Euler!). Dapatkah Σ₄ (χ = −6) menutupi Σ₃ (χ = −4)? Rasio 3/2 bukan bulat → MUSTAHIL! Latihan: Tentukan semua genus h sehingga Σ_h dapat menutupi Σ₂ secara berlembar-d (untuk d = 1, 2, 3, 4).</p>
  <h4>Batas Cakupan</h4><p>Penerapan luar biasa indah dari χ.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek tanda negatif/positif ketika menghitung d = χ(X̃)/χ(X).</p>
  </details>
  <details>
  <summary><h3>D. Soal Euler pada ruang hasil kali berdimensi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Soal Euler pada ruang hasil kali berdimensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung χ bagi produk seperti S² × S⁴ × T², ℂP² × ℝP², dan (S²)ⁿ.</p>
  <h4>Poin bahasan</h4><p>Perkalian berantai χ(X₁ × ... × X_k) = Π χ(X_i); kasus S¹ memaksa hasil nol.</p>
  <h4>Definisi &amp; notasi</h4><p>Kehadiran satu saja faktor ber-karakteristik Euler nol (seperti S¹, S³, T², atau K) langsung memaksa seluruh hasil kali memiliki χ = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pindai faktor satu per satu; jika ada satu faktor dengan χ = 0 segera tulis 0, selainnya kalikan seluruh angka.</p>
  <h4>Contoh &amp; latihan</h4><p>χ(ℂP² × ℝP² × S²) = 3 × 1 × 2 = 6! χ(S² × S⁴ × S³) = 2 × 2 × 0 = 0! Latihan: Hitung χ((S²)³) dan χ((ℂP¹)⁵).</p>
  <h4>Batas Cakupan</h4><p>Latihan cepat ruang dimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira produk lima bola berdimensi 2 memiliki χ = 2 × 5 = 10 alih-alih 2⁵ = 32.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit kesalahan perhitungan Euler</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan audit kesalahan perhitungan Euler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kekeliruan pada tiga perhitungan Euler palsu (torsi masuk β₁, rumus V−E+F=2 di torus, salah tanda sel-3).</p>
  <h4>Poin bahasan</h4><p>Tiga audit singkat; koreksi nilai eksak beserta aturan yang dilanggar.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit kesalahan Euler mengasah kepekaan terhadap perbedaan antara cacah sel, bilangan Betti, dan grup torsi (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai yang dilaporkan terhadap nilai acuan tabel Bab 11, lalu sebut satu kesalahan spesifik.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim palsu: &#x27;χ(K) = −1 karena H₁ = ℤ ⊕ ℤ₂ memberi β₁ = 2.&#x27; Koreksi: rank(ℤ ⊕ ℤ₂) = 1 (torsi tak dihitung!), sehingga χ(K) = 1 − 1 + 0 = 0! Latihan: Audit klaim &#x27;χ(S³) = 2 sebab H₀ = H₃ = ℤ&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Mengasah ketelitian perhitungan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penjumlahan β₀ + β₁ + β₂ tanpa tanda bergantian (−1)ⁿ.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita memeriksa rumus bangun ruang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah nyata seperti struktur kubah geodesik, jaring bola sepak, dan papan jaringan simpul menjadi verifikasi karakteristik Euler.</p>
  <details>
  <summary><h3>A. Kasus kubah geodesik segitiga (χ = 2 atau 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Kasus kubah geodesik segitiga (χ = 2 atau 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelengkapan data baut (V), batang baja (E), dan panel segitiga (F) pada desain kubah setengah bola.</p>
  <h4>Poin bahasan</h4><p>Kubah terbuka = cakram D² (χ = 1); bola penuh = S² (χ = 2); cek konsistensi baut-batang-panel.</p>
  <h4>Definisi &amp; notasi</h4><p>Kubah geodesik terbuka pada lantai datar homeomorfik terhadap cakram D² sehingga jumlah baut V, batang E, dan panel F wajib memenuhi V − E + F = 1 (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan dulu apakah kubah berupa bola tertutup penuh (χ = 2) atau kubah terbuka tanpa lantai (χ = 1), lalu uji V − E + F.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kubah geodesik setengah bola memiliki 26 baut (simpul), 60 batang (rusuk), dan 35 panel segitiga: cek 26 − 60 + 35 = 1 → SAH secara topologi! Latihan: Jika seorang desainer merencanakan kubah serupa dengan 30 baut dan 40 panel segitiga, berapa banyak batang baja yang wajib disiapkan?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi langsung topologi pada arsitektur.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.A dengan desain nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai V − E + F = 2 pada kubah tanpa lantai (lupa lantai terbuka bukan panel muka!).</p>
  </details>
  <details>
  <summary><h3>B. Kasus molekul karbon fullerene C₆₀ dan C₇₀</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Kasus molekul karbon fullerene C₆₀ dan C₇₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa mengapa molekul karbon berbentuk kurungan ber-segi lima dan enam selalu memiliki tepat 12 cincin segi lima berapa pun jumlah atom karbonnya.</p>
  <h4>Poin bahasan</h4><p>Setiap atom terikat 3 ikatan (derajat 3); 3V = 2E; P = 12 dan H = (V − 20)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap fullerene C_V (V genap ≥ 20), rumus Euler dan derajat-3 memaksa tepat P = 12 segi lima dan H = (V − 20)/2 segi enam (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari V atom karbon, hitung E = 3V/2, cari F = 2 + E − V = 2 + V/2, lalu substitusi P = 12 untuk memperoleh H = F − 12.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fullerene C₇₀: V = 70 → E = 105 → F = 37 muka → P = 12 segi lima dan H = 25 segi enam! Latihan: Hitung banyaknya ikatan (E), segi lima (P), dan segi enam (H) pada molekul C₈₀.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi kimia struktur terkenal dari Euler.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah segi enam pada C₆₀ adalah 30 (seharusnya (60 − 20)/2 = 20).</p>
  </details>
  <details>
  <summary><h3>C. Kasus desain graf sirkuit planar (menghindari persilangan)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Kasus desain graf sirkuit planar (menghindari persilangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai akibat Euler E ≤ 3V − 6 untuk membuktikan kapan sebuah papan sirkuit tak dapat digambar rata tanpa kawat bersilangan.</p>
  <h4>Poin bahasan</h4><p>K₅ (V = 5, E = 10 lebih besar dari 9); K₃,₃ (bipartit: E ≤ 2V − 4 → 9 lebih besar dari 8).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap graf sederhana planar terhubung dengan V ≥ 3, berlaku E ≤ 3V − 6; bila tanpa segitiga berlaku E ≤ 2V − 4 (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah komponen papan V dan jalur kawat E; bila E melampaui 3V − 6, nyatakan mustahil dicetak satu lapis tanpa persilangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Lima stasiun yang semuanya saling terhubung langsung (K₅) mempunyai V = 5 dan E = 10, melampaui batas 3(5) − 6 = 9 → pasti ada jalur bersilangan di bidang datar! Latihan: Apakah graf jaringan 6 komponen dengan 14 jalur mungkin dicetak satu lapis tanpa persilangan?</p>
  <h4>Batas Cakupan</h4><p>Jembatan praktis ke teori graf planar.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 4.A dan Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan apakah graf memuat segitiga saat memilih batas 3V − 6 vs 2V − 4.</p>
  </details>
  <details>
  <summary><h3>D. Kasus jaring peta negara pada permukaan bola vs torus</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Kasus jaring peta negara pada permukaan bola vs torus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa jumlah sisi dan titik pada peta wilayah dunia (termasuk lautan!) selalu memenuhi rumus Euler permukaan.</p>
  <h4>Poin bahasan</h4><p>Batas dua wilayah = rusuk; simpang tiga = simpul; negara = muka.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta politis tertutup yang melapisi seluruh bola bumi S² memenuhi V − E + F = 2, sedangkan peta yang melapisi permukaan torus memenuhi V − E + F = 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah seluruh wilayah tertutup (termasuk samudra) sebagai F, garis batas sebagai E, dan titik temu batas sebagai V, lalu cocokkan dengan χ.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta sederhana di permukaan bumi yang membagi planet menjadi 3 buah zona vertikal (utara ke selatan) dan 1 garis ekuator memiliki 2 kutub + 3 titik ekuator = V = 5 simpul, E = 9 rusuk, dan F = 6 muka → 5 − 9 + 6 = 2! Latihan: Hitung V, E, F bila bumi hanya dibagi menjadi 4 juring vertikal bertemu di dua kutub.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi klasik Euler pada bola bumi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.A dan 6.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghitung lautan/bagian luar sebagai salah satu muka F saat menerapkan Euler pada peta planar.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat verifikasi bangun ruang dalam ringkasan empat baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat verifikasi bangun ruang dalam ringkasan empat baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil audit topologis satu struktur nyata dalam empat baris padat.</p>
  <h4>Poin bahasan</h4><p>Objek &amp; Topologi, Data (V, E, F), Nilai χ &amp; Batas, Putusan Sah/Tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan empat baris memastikan setiap pemeriksaan desain bangun ruang memiliki verifikasi angka dan acuan topologi yang jelas (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis: (1) Bentuk topologis (S²/D²/T²); (2) Data V, E, F; (3) Hitungan V − E + F; (4) Putusan kelayakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Molekul C₇₀ (S²) | V = 70, E = 105, F = 37 | 70 − 105 + 37 = 2; P = 12, H = 25 | Sah secara topologi. Latihan: Tulis ringkasan 4 baris serupa untuk desain kubah D² dengan 20 baut dan 32 batang.</p>
  <h4>Batas Cakupan</h4><p>Standar komunikasi teknis ringkas.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;desain sah&#x27; tanpa menyebut apakah objek dimodelkan sebagai S², D², atau T².</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir Euler sebelum menghitung</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi untuk menaksir nilai dan tanda karakteristik Euler χ suatu ruang dalam hitungan detik sebelum merinci struktur selnya.</p>
  <details>
  <summary><h3>A. Menaksir tanda χ: positif (bola/ℂPⁿ), nol (S¹/T²/K), atau negatif (Σ_g)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Menaksir tanda χ: positif (bola/ℂPⁿ), nol (S¹/T²/K), atau negatif (Σ_g).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca tanda χ langsung dari sifat geometri kasar ruang (banyak pegangan, faktor lingkaran, atau bola).</p>
  <h4>Poin bahasan</h4><p>χ positif: S²ⁿ, ℂPⁿ, ruang kontraktibel; χ = 0: S^{ganjil}, T², K, manifold ganjil tertutup; χ negatif: Σ_{g≥2}.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap manifold kompak tertutup berdimensi ganjil selalu memiliki χ = 0 sebagai akibat dualitas Poincaré (Hatcher, 2002, Bab 3, §3.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa cepat: (1) dimensi ganjil tertutup? → langsung 0! (2) punya faktor S¹? → langsung 0! (3) permukaan bergenus ≥ 2? → negatif (2 − 2g)!</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝP⁵ (manifold tertutup dimensi 5 ganjil) langsung tertebak χ = 0! Ruang Σ₄ (genus 4) langsung tertebak χ = 2 − 8 = −6! Latihan: Taksir tanda χ untuk S¹ × ℂP³, T³ = (S¹)³, dan ℝP⁶.</p>
  <h4>Batas Cakupan</h4><p>Heuristik tercepat pada topologi aljabar.</p>
  <h4>Keterkaitan</h4><p>Dikonfirmasi ulang dengan tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang berdimensi tinggi memiliki χ bernilai besar.</p>
  </details>
  <details>
  <summary><h3>B. Mengamati efek menambah 1 sel-k pada nilai χ</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Mengamati efek menambah 1 sel-k pada nilai χ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan aturan +1 (k genap) dan −1 (k ganjil) untuk memperbarui nilai χ secara mental tiap kali ruang dimodifikasi.</p>
  <h4>Poin bahasan</h4><p>Tempel 1 titik (+1); tempel 1 busur jembatan (−1); tempel 1 cakram tambal (+1); tambah 1 pegangan (−2).</p>
  <h4>Definisi &amp; notasi</h4><p>Menambahkan satu sel berdimensi genap selalu menaikkan χ sebesar 1, sedangkan menambahkan satu sel berdimensi ganjil selalu menurunkan χ sebesar 1 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari ruang asal yang diketahui nilai χ-nya, lalu tambahkan (+1) atau (−1) untuk tiap modifikasi sel.</p>
  <h4>Contoh &amp; latihan</h4><p>Mulai dari bola S² (χ = 2): pasang 1 busur jembatan antara dua titik (−1 → χ = 1), lalu tambah 1 cakram tambalan (+1 → χ = 2)! Latihan: Jika kita memulai dari torus T² (χ = 0) lalu menempel 2 busur jembatan dan 1 sekat cakram, berapa χ barunya?</p>
  <h4>Batas Cakupan</h4><p>Cara sangat cepat mengestimasi modifikasi kompleks.</p>
  <h4>Keterkaitan</h4><p>Selaras dengan Bab 4.A dan 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira memasang 1 pegangan pada permukaan hanya menurunkan χ sebesar 1 (seharusnya 2!).</p>
  </details>
  <details>
  <summary><h3>C. Menaksir χ melalui pemotongan lubang cakram terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Menaksir χ melalui pemotongan lubang cakram terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa melubangi satu cakram terbuka pada permukaan menurunkan χ sebesar 1.</p>
  <h4>Poin bahasan</h4><p>S² \ 1 cakram = D² (χ = 2 − 1 = 1); S² \ 2 cakram = silinder (χ = 0); T² \ 1 cakram (χ = −1).</p>
  <h4>Definisi &amp; notasi</h4><p>Membuang k buah cakram terbuka saling lepas dari sebuah permukaan kompak tertutup M selalu menghasilkan ruang dengan χ = χ(M) − k (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung χ(M) tertutup lalu kurangkan k (jumlah lubang cakram terbuka yang dibuat).</p>
  <h4>Contoh &amp; latihan</h4><p>Torus berlubang 3 cakram (T² \ 3D²) langsung tertebak χ = 0 − 3 = −3! (Cek: homotopi ke baji 4 lingkaran S¹ → 1 − 4 = −3!). Latihan: Taksir χ untuk botol Klein berlubang 2 cakram terbuka.</p>
  <h4>Batas Cakupan</h4><p>Sangat praktis saat memotong permukaan untuk Mayer-Vietoris.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 32 dan Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mengira melubangi 1 cakram terbuka sama dengan membuang 1 titik tanpa penebalan (sebenarnya efek χ-nya sama!).</p>
  </details>
  <details>
  <summary><h3>D. Menggunakan taksiran χ untuk mendeteksi kemungkinan derajat peta</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Menggunakan taksiran χ untuk mendeteksi kemungkinan derajat peta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan cepat χ(X) dengan kemungkinan eksistensi medan vektor tak nol (Poincaré-Hopf) pada permukaan.</p>
  <h4>Poin bahasan</h4><p>χ = 0 ⇒ bisa punya medan vektor tak nol (T², S¹); χ ≠ 0 ⇒ wajib ada titik nol (S², ℝP², Σ₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada permukaan tertutup orientabel, eksistensi medan vektor singgung kontinu yang tidak pernah nol hanya dimungkinkan saat χ = 0, yakni pada torus T² (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai χ permukaan: hanya jika χ = 0 maka ruang dapat &#x27;disisir rapi&#x27; tanpa satu pun titik pusaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengapa torus T² (χ = 0) dapat disisir rapi tanpa pusaran sedangkan bola S² (χ = 2) dan genus dua Σ₂ (χ = −2) selalu wajib memiliki titik nol? Karena hanya χ(T²) = 0! Latihan: Prediksikan apakah botol Klein K (χ = 0) bisa memiliki medan vektor tak nol di mana-mana.</p>
  <h4>Batas Cakupan</h4><p>Wawasan geometris mendalam dari χ.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10.A (Teorema Bola Berbulu).</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap permukaan bergenus tinggi punya cukup banyak ruang untuk menghindari pusaran vektor.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menaksir cepat χ lima ruang sebelum verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan menaksir cepat χ lima ruang sebelum verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menebak χ bagi lima ruang (D² × S¹, ℝP³ × S², Σ₂ \ D², S² ∪_{2pt} S², dan C_60) lalu memverifikasi memakai rumus tepat.</p>
  <h4>Poin bahasan</h4><p>Lima tebakan cepat; cek silang; waktu verifikasi singkat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kemampuan menaksir χ dalam beberapa detik mencegah kesalahan fatal sebelum memulai perhitungan aljabar panjang (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tebakan nilai χ terlebih dahulu dengan alasan 5 kata, lalu konfirmasi dengan satu rumus Bab 4–5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci: D² × S¹ → 1 × 0 = 0; ℝP³ × S² → 0 × 2 = 0; Σ₂ \ D² → −2 − 1 = −3; S² ∪_{2pt} S² → 2 + 2 − 2 = 2; C_60 → 2! Latihan: Taksir cepat χ bagi Σ₃ \ 2D² dan S⁴ ∨ ℂP².</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis penaksiran.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah menebak χ(S² ∪_{2pt} S²) = 3 karena hanya mengurangkan 1 titik (lupa dua titik!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Euler dan pemodelan bangun</h2></summary>
<p><strong>Catatan:</strong> Bab ini memosisikan Euler dan derajat dalam pemodelan komputer grafis, pengolahan citra, dan analisis sistem, sekaligus menyiapkan kajian kasus Bab 18.</p>
  <details>
  <summary><h3>A. Peran Euler dalam mesh 3D dan validasi geometri komputer</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Peran Euler dalam mesh 3D dan validasi geometri komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana perangkat lunak CAD/grafis 3D memakai V − E + F = 2 − 2g untuk memastikan mesh tertutup tidak bocor atau robek.</p>
  <h4>Poin bahasan</h4><p>Mesh manifold tertutup (airtight); deteksi tepi terbuka atau duplikat rusuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam pemodelan geometri 3D, ketidaksesuaian nilai V − E + F dengan 2 − 2g merupakan indikator cepat adanya retakan, lubang tak terduga, atau rusuk ganda pada mesh permukaan (Munkres, 1984, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cacah simpul (vertices), rusuk (edges), dan segitiga (faces) mesh, lalu bandingkan V − E + F terhadap 2 − 2g target.</p>
  <h4>Contoh &amp; latihan</h4><p>Model bola 3D yang punya 1 segitiga hilang berubah dari χ = 2 menjadi χ = 1 (menjadi cakram D²!) sehingga langsung terdeteksi oleh skrip validasi! Latihan: Mengapa satu lubang segitiga kecil pada model torus mengubah χ dari 0 menjadi −1?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi industri nyata dari Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori dengan rekayasa perangkat lunak 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengecek jumlah segitiga F saja sudah cukup untuk menjamin mesh kedap air.</p>
  </details>
  <details>
  <summary><h3>B. Mengenal bilangan Euler pada pengolahan citra biner 2D</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Mengenal bilangan Euler pada pengolahan citra biner 2D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami definisi bilangan Euler citra = (banyaknya objek) − (banyaknya lubang) untuk membedakan huruf B, A, dan C.</p>
  <h4>Poin bahasan</h4><p>Huruf C: 1 − 0 = 1; Huruf A/O: 1 − 1 = 0; Huruf B/8: 1 − 2 = −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada citra biner 2D, bilangan Euler β₀ − β₁ langsung memisahkan kelas karakter menurut banyaknya lubang dalam (seperti O berlubang satu vs B berlubang dua) (Hatcher, 2002, Bab 2, §2.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyaknya komponen terhubung (β₀) dan kurangkan dengan banyaknya lubang tertutup di dalamnya (β₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Huruf &#x27;C&#x27; memiliki χ = 1 − 0 = 1; huruf &#x27;O&#x27; memiliki χ = 1 − 1 = 0; huruf &#x27;8&#x27; memiliki χ = 1 − 2 = −1! Perhatikan angka ini tetap sama meski huruf diputar, diperbesar, atau dibengkokkan! Latihan: Tentukan bilangan Euler untuk citra huruf &#x27;P&#x27;, &#x27;i&#x27;, dan &#x27;E&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi sangat mudah dipahami dari invarian topologi.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan β₀ − β₁ dengan analisis bentuk.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa titik terpisah pada huruf &#x27;i&#x27; menaikkan komponen β₀ menjadi 2 (sehingga χ(&#x27;i&#x27;) = 2!).</p>
  </details>
  <details>
  <summary><h3>C. Peran bilangan lilitan (derajat S¹) dalam algoritma &#x27;titik di dalam poligon&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Peran bilangan lilitan (derajat S¹) dalam algoritma &#x27;titik di dalam poligon&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa algoritma winding number menentukan apakah suatu titik p berada di dalam atau di luar kurva tertutup tanpa mempedulikan kerumitan kurva.</p>
  <h4>Poin bahasan</h4><p>p di luar kurva ⇒ winding number 0; p di dalam kurva sederhana ⇒ ±1.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan lilitan (derajat peta S¹ → S¹) yang dihitung terhadap titik uji p bernilai 0 bila p berada di luar kurva dan ±1 bila p berada di dalam kurva sederhana tertutup (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan vektor satuan (γ(t) − p) / ‖γ(t) − p‖ dari titik uji p ke kurva tertutup γ, lalu hitung total perubahan sudut dibagi 2π.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah kurva membentuk spiral ganda mengelilingi titik pusat p berlawanan arah jarum jam, bilangan lilitannya bernilai +2 (tetap terdeteksi di dalam!), sedangkan titik jauh di luar bernilai 0! Latihan: Mengapa metode winding number tetap aman meski titik uji segaris dengan simpul poligon?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi langsung derajat lingkaran di grafika komputer.</p>
  <h4>Keterkaitan</h4><p>Jembatan kuat menuju kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan hasil winding number (−1 vs +1) untuk arah kurva searah vs berlawanan jarum jam.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpan jembatan menuju Buku 35 (Kompleks Simplicial)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Menyimpan jembatan menuju Buku 35 (Kompleks Simplicial).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara singkat perbedaan kompleks CW umum (Buku 33) dengan kompleks simplicial kaku berbasis segitiga/tetrahedron (Buku 35).</p>
  <h4>Poin bahasan</h4><p>CW: peta tempel bebas; simplicial: irisan dua simpleks kosong atau tepat satu sisi muka.</p>
  <h4>Definisi &amp; notasi</h4><p>Homologi simplicial pada Buku 35 memberikan versi kombinatorial paling konkret dari homologi seluler Buku 33 untuk ruang yang dapat ditriangulasi (Munkres, 1984, Bab 1, §1–§11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dua modal utama dari Buku 33 ke Buku 35: perhitungan matriks batas integer dan rumus Euler Σ (−1)ⁿ c_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada torus T², kompleks CW cukup 1 sel-2 (persegi), sedangkan kompleks simplicial menuntut minimal 14 segitiga (7 simpul dan 21 rusuk) agar tak ada dua segitiga berbagi dua rusuk! Latihan: Sebutkan satu keuntungan kompleks CW dibanding simplicial.</p>
  <h4>Batas Cakupan</h4><p>Transisi halus menuju Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan lintas buku.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menganggap setiap poligon CW persegi otomatis merupakan kompleks simplicial.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus derajat peta lingkaran Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus derajat peta lingkaran Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan empat peta uji f: S¹ → S¹ (z³, z̄², z³ + 0,5z, dan peta tak surjektif) beserta lima aspek audit untuk Bab 18.</p>
  <h4>Poin bahasan</h4><p>f₁(z) = z³; f₂(z) = z̄²; f₃(z) = (z³ + 0,5z)/|z³ + 0,5z|; f₄(e^{iθ}) = e^{i·sin θ}.</p>
  <h4>Definisi &amp; notasi</h4><p>Kajian kasus keempat peta lingkaran ini merangkum seluruh teknik Buku 33 (bilangan lilitan, derajat lokal, homotopi dominasi, dan sifat non-surjektif) dalam satu perbandingan lengkap (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan lima kolom evaluasi: (1) Rumus f; (2) Metode hitung terbaik; (3) Nilai deg(f); (4) Surjektif/titik tetap; (5) Homotopi ke peta baku z^k.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji awal cepat: pada f₃, karena |0,5z| = 0,5 kurang dari 1 = |z³|, suku z³ mendominasi sehingga f₃ homotopi ke z³! Latihan: Prediksikan apakah f₄(e^{iθ}) = e^{i·sin θ} bersifat surjektif pada S¹.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Agenda penutup terukur Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghitung sudut f₃ secara aljabar rumit alih-alih memakai homotopi garis lurus ke z³.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus derajat peta lingkaran</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menghitung dan membandingkan secara tuntas derajat empat peta kontinu S¹ → S¹ (f₁, f₂, f₃, dan f₄) menggunakan seluruh teknik Buku 33.</p>
  <details>
  <summary><h3>A. Audit f₁(z) = z³ dan f₂(z) = z̄² memakai bilangan lilitan &amp; lokal</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Audit f₁(z) = z³ dan f₂(z) = z̄² memakai bilangan lilitan &amp; lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan deg(f₁) = 3 dan deg(f₂) = −2 baik melalui sudut angkat φ(θ) maupun penjumlahan derajat lokal di atas y = 1.</p>
  <h4>Poin bahasan</h4><p>f₁: φ(θ) = 3θ → +3; f₂: φ(θ) = −2θ → −2; prapeta f⁻¹(1).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada lingkaran S¹, metode sudut angkat φ(θ) dan metode jumlah derajat lokal di atas titik y = 1 selalu menghasilkan bilangan bulat yang tepat sama (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (φ(2π) − φ(0))/(2π) lalu konfirmasi ulang dengan mendaftar seluruh prapeta x ∈ f⁻¹(1) beserta tanda arah gerak lokalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>f₁(z) = z³: prapeta 1 ada 3 titik {1, ω, ω²}, ketiganya lokal +1 → deg = 3! f₂(z) = z̄²: prapeta 1 ada 2 titik {1, −1}, keduanya berputar searah jarum jam (−1) → deg = −2! Latihan: Cek apakah kedua peta tersebut masing-masing memiliki titik tetap (petunjuk: z³ = z dan z̄² = z).</p>
  <h4>Batas Cakupan</h4><p>Tahap 1 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7.B dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah prapeta |f₂⁻¹(1)| = 2 sebagai derajat +2 (lupa tanda orientasi negatif!).</p>
  </details>
  <details>
  <summary><h3>B. Audit f₃(z) = (z³ + 0,5z)/|z³ + 0,5z| memakai homotopi dominasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Audit f₃(z) = (z³ + 0,5z)/|z³ + 0,5z| memakai homotopi dominasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa f₃ homotopi ke f₁(z) = z³ sehingga deg(f₃) = 3 tanpa perlu memecahkan akar trigonometri rumit.</p>
  <h4>Poin bahasan</h4><p>H(z, t) = (z³ + 0,5tz)/|z³ + 0,5tz|; ketaksamaan segitiga |z³ + 0,5tz| ≥ 1 − 0,5 = 0,5 positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika dua peta f, g: S¹ → S¹ memenuhi |f(z) − g(z)| kurang dari 2 (atau lebih kuat kurang dari |f(z)|), maka homotopi garis lurus yang dinormalisasi membuktikan deg(f) = deg(g) (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis H(z, t) = (z³ + 0,5tz)/|z³ + 0,5tz| untuk t ∈ [0, 1], buktikan penyebut ≥ 0,5 positif untuk semua (z, t), lalu simpulkan f₃ ≃ f₁ → deg(f₃) = 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena |z³| = 1 dan |0,5tz| ≤ 0,5, berlaku |z³ + 0,5tz| ≥ 1 − 0,5 = 0,5 positif sehingga homotopi terdefinisi baik dan kontinu di seluruh S¹ × [0, 1]! Latihan: Apakah homotopi serupa masih sah bila 0,5 diganti 0,99? Bagaimana bila diganti 1?</p>
  <h4>Batas Cakupan</h4><p>Tahap 2 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9.A dan Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi penyebut |z³ + 0,5tz| tidak pernah bernilai nol saat menulis homotopi.</p>
  </details>
  <details>
  <summary><h3>C. Audit f₄(e^{iθ}) = e^{i·sin θ} memakai non-surjektivitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Audit f₄(e^{iθ}) = e^{i·sin θ} memakai non-surjektivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa citra sudut sin(θ) ∈ [−1, 1] tidak pernah mencapai π sehingga f₄ gagal surjektif dan memiliki deg(f₄) = 0.</p>
  <h4>Poin bahasan</h4><p>sin(θ) ∈ [−1, 1] ⊂ (−π, π); −1 = e^{iπ} ∉ f₄(S¹); deg(f₄) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta f₄(e^{iθ}) = e^{i·sin θ} tidak pernah melewati titik antipodal −1 ∈ S¹ sehingga memfaktorkan lewat S¹ \ {−1} ≅ ℝ dan langsung memiliki derajat 0 (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek rentang sudut keluaran: karena |sin θ| ≤ 1 kurang dari π ≈ 3,1416, titik e^{iπ} = −1 terlewat; sekaligus cek metode sudut angkat (φ(2π) − φ(0))/(2π) = (0 − 0)/(2π) = 0!</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan: pada θ = 0..π/2 sudut naik dari 0 ke 1, lalu turun kembali dari 1 ke −1 dan balik lagi ke 0! Lilitan bersih = 0 → deg(f₄) = 0 dan homotopi ke peta konstan 1! Latihan: Hitung derajat bagi f₅(e^{iθ}) = e^{i·(θ + 0,5·sin θ)}.</p>
  <h4>Batas Cakupan</h4><p>Tahap 3 kajian kasus penuh.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 7.B dan Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap peta yang menggunakan fungsi periodik sin θ pasti memiliki derajat tak nol.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan perbandingan akhir satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Menyusun laporan perbandingan akhir satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum keempat peta f₁–f₄ (metode, derajat, surjektif, titik tetap, kelas homotopi) dalam satu tabel lima kolom lengkap.</p>
  <h4>Poin bahasan</h4><p>Tabel 4 baris × 5 kolom; verifikasi konsistensi seluruh sifat Bab 9.</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis tabular menyatukan tiga metode perhitungan berbeda (sudut angkat, homotopi dominasi, dan non-surjektivitas) ke dalam satu pandangan utuh (Hatcher, 2002, Bab 2, §2.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh nilai terverifikasi dari 18.A–18.C lalu periksa konsistensi sifat: deg ≠ 0 ⇒ surjektif; deg ≠ +1 ⇒ punya titik tetap (pada S¹).</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci tabel: f₁ → +3 (surjektif, ada titik tetap z = 1, ≃ z³); f₂ → −2 (surjektif, ada titik tetap z = 1, ≃ z⁻²); f₃ → +3 (surjektif, ada titik tetap, ≃ z³); f₄ → 0 (tidak surjektif, ada titik tetap z = 1, ≃ konstan)! Latihan: Cek mengapa keempat peta tersebut kebetulan semuanya memiliki titik tetap z = 1.</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Buku 33.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyimpulkan fakta &#x27;f₃ homotopi ke f₁&#x27; dari kesamaan derajat pada lingkaran S¹.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir dan jembatan ke Buku 34</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Verifikasi akhir dan jembatan ke Buku 34.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh kompetensi homologi sel, karakteristik Euler, derajat, dan Lefschetz telah tuntas sebelum melangkah ke manifold topologis (Buku 34).</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; rangkuman CW + χ + deg + τ(f); pratinjau manifold topologis.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan homologi lokal, karakteristik Euler, dan invariansi dimensi memberi fondasi kokoh untuk mempelajari manifold topologis beserta batasnya pada Buku 34 (Munkres, 1984, Bab 3, §35–§36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa penutup: (1) bangun kompleks CW dan hitung H_k dengan cek χ_sel = χ_hom; (2) kuasai rumus Euler permukaan dan bangun ruang; (3) terapkan sifat derajat dan Lefschetz.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan ke Buku 34: saat memasuki Pengantar Manifold Topologis, kita akan memakai homologi lokal untuk membedakan titik dalam (H_n = ℤ) dari titik batas (H_k = 0) serta menjaga invariansi dimensi! Latihan: Sebutkan mengapa χ(S²) = 2 dan χ(T²) = 0 menjamin bola dan torus tidak mungkin homeomorfik.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun 07 (Homologi) langsung ke rumpun 08 (Manifold Topologis — Buku 34).</p>
  <h4>Kesalahan umum</h4><p>Masuk ke Buku 34 tanpa mengingat kembali makna homologi lokal pada titik interior dan titik batas.</p>
  </details>
</details>
