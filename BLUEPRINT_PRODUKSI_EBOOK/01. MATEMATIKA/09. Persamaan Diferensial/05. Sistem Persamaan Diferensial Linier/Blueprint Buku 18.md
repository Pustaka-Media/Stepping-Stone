<h1>Metode Eigen dan Bentuk Kanonik Sistem</h1>
<p>Cetak biru ini merancang buku <strong>Metode Eigen dan Bentuk Kanonik Sistem</strong> (Buku 18, Rumpun 05 Sistem Persamaan Diferensial Linier) yang berfokus pada nilai eigen, vektor eigen, diagonalisasi, bentuk kanonik real dan Jordan, penanganan akar kembar lengkap maupun defektif, konstruksi eksponensial matriks, analisis arah solusi dominan, serta kajian kasus sistem tiga reaktor dan matriks simetris.</p>
<h2>Daftar Bab Buku 18</h2>
<ol>
<li>Bab 1: Gagasan metode eigen</li>
<li>Bab 2: Nilai eigen dan persamaan ciri</li>
<li>Bab 3: Vektor eigen</li>
<li>Bab 4: Solusi untuk eigen nyata berbeda</li>
<li>Bab 5: Diagonalisasi matriks koefisien</li>
<li>Bab 6: Menyelesaikan pada koordinat baru</li>
<li>Bab 7: Bentuk kanonik sistem</li>
<li>Bab 8: Eigen kembar dengan dua vektor bebas</li>
<li>Bab 9: Eigen kembar dengan satu vektor</li>
<li>Bab 10: Solusi berbentuk polinom kali eksponen</li>
<li>Bab 11: Menyusun matriks fundamental dari eigen</li>
<li>Bab 12: Tabel eigen dan bentuk solusi</li>
<li>Bab 13: Kesalahan umum metode eigen</li>
<li>Bab 14: Latihan eigen berbeda</li>
<li>Bab 15: Latihan eigen kembar</li>
<li>Bab 16: Soal cerita sistem tiga reaktor</li>
<li>Bab 17: Menaksir arah solusi dominan</li>
<li>Bab 18: Kajian kasus sistem dengan koefisien simetris</li>
</ol>
<details>
<summary><h2>Bab 1: Gagasan metode eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan mengapa substitusi eksponensial x(t) = ve<sup>λt</sup> mengubah sistem PDB berkoefisien konstan menjadi masalah aljabar linear.</p>
<details>
<summary><h3>A. Ansatz eksponensial x(t) = ve<sup>λt</sup></h3></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan karakteristik (A − λI)v = 0 dari substitusi langsung ke sistem x′ = Ax.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan masalah nilai eigen dari sistem PDB homogen berkoefisien konstan.</p>
<h4>Poin bahasan</h4><p>Tebakan solusi x(t) = ve<sup>λt</sup>; syarat v ≠ 0 agar solusi tak trivial; konversi turunan ke perkalian skalar λ.</p>
<h4>Definisi &amp; notasi</h4><p>v ∈ ℝⁿ (atau ℂⁿ) adalah vektor konstan tak nol dan λ skalar. Substitusi menghasilkan λve<sup>λt</sup> = Ave<sup>λt</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena e<sup>λt</sup> ≠ 0 untuk semua t, bagi kedua ruas dengan e<sup>λt</sup> sehingga diperoleh Av = λv atau (A − λI)v = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[4, 1], [2, 3]], substitusi x(t) = ve<sup>λt</sup> memberi [[4−λ, 1], [2, 3−λ]]v = 0. Vektor v = [1, 1]ᵀ memenuhi Av = [5, 5]ᵀ = 5v, sehingga x(t) = [e<sup>5t</sup>, e<sup>5t</sup>]ᵀ adalah solusi. Latihan: uji apakah v = [1, −2]ᵀ menghasilkan solusi dengan λ = 2.</p>
<h4>Batas Cakupan</h4><p>Metode eigen klasik hanya berlaku untuk matriks koefisien konstan A; sistem A(t) dibahas pada Buku 17 Bab 9.</p>
<h4>Keterkaitan</h4><p>Melanjutkan kerangka matriks fundamental dari Buku 17 ke metode konstruktif utama Rumpun 05 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Memasukkan v = 0 sebagai solusi berguna, padahal v = 0 selalu memenuhi Av = λv untuk setiap λ dan hanya memberi solusi trivial.</p>
</details>
<details>
<summary><h3>B. Arti geometris arah tetap sepanjang lintasan</h3></summary>
<p><strong>Catatan:</strong> Menafsirkan solusi eigen sebagai lintasan garis lurus melalui titik asal pada ruang keadaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan pertumbuhan, peluruhan, dan rotasi berdasarkan tanda serta jenis λ.</p>
<h4>Poin bahasan</h4><p>Garis eigen (eigenspace); gerak menjauhi titik asal (λ > 0) vs menuju titik asal (λ < 0); kestabilan arah.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk solusi x(t) = e<sup>λt</sup>v dengan λ ∈ ℝ, posisi x(t) selalu berada pada garis span{v} untuk semua t ∈ ℝ.</p>
<h4>Rumus &amp; prosedur</h4><p>Amati tanda λ: jika λ > 0 arah menjauhi 0; jika λ < 0 arah mendekati 0; jika λ = 0 setiap titik di garis eigen menjadi titik setimbang.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [1, 2]], garis y = x (λ₁ = 3) dan garis y = −x (λ₂ = 1) keduanya bergerak menjauhi titik asal, dengan laju 3× lipat lebih cepat di sepanjang y = x. Latihan: gambarkan arah panah pada garis eigen A = [[−3, 0], [0, −1]].</p>
<h4>Batas Cakupan</h4><p>Untuk nilai eigen kompleks tidak ada garis lurus real invarian; lintasan membentuk elips atau spiral.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi analisis arah solusi dominan di Bab 17 dan bidang fase di Rumpun 06 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira seluruh solusi sistem selalu bergerak lurus mengikuti vektor eigen, padahal itu hanya berlaku bila syarat awal tepat berada di garis eigen.</p>
</details>
<details>
<summary><h3>C. Kaitan metode eigen dengan basis solusi Buku 17</h3></summary>
<p><strong>Catatan:</strong> Menghubungkan n pasangan eigen bebas linear dengan pembentukan matriks fundamental Φ(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan kumpulan solusi vᵢe<sup>λᵢt</sup> langsung ke ruang solusi berdimensi n.</p>
<h4>Poin bahasan</h4><p>Syarat kebebasan linear vektor eigen v₁, …, vₙ; nilai Wronskian pada t = 0: W(0) = det[v₁, …, vₙ].</p>
<h4>Definisi &amp; notasi</h4><p>Jika {v₁, …, vₙ} bebas linear di ℝⁿ (atau ℂⁿ), maka {v₁e<sup>λ₁t</sup>, …, vₙe<sup>λₙt</sup>} adalah basis solusi sistem x′ = Ax.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji kebebasan linear cukup dilakukan pada t = 0 dengan memeriksa det[v₁, …, vₙ] ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[3, −2], [1, 0]], pasangan (λ₁=2, v₁=[2, 1]ᵀ) dan (λ₂=1, v₂=[1, 1]ᵀ) memberi W(0) = det[[2, 1], [1, 1]] = 1 ≠ 0, sehingga Φ(t) = [[2e<sup>2t</sup>, e<sup>t</sup>], [e<sup>2t</sup>, e<sup>t</sup>]] fundamental. Latihan: hitung W(t) dan cocokkan dengan tr A = 3.</p>
<h4>Batas Cakupan</h4><p>Bila jumlah vektor eigen bebas kurang dari n (kasus defektif), diperlukan vektor eigen tergeneralisasi di Bab 9–10.</p>
<h4>Keterkaitan</h4><p>Menggunakan langsung teorema dimensi dan uji Abel dari Buku 17 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi kebebasan linear vektor eigen saat menangani nilai eigen kembar.</p>
</details>
<details>
<summary><h3>D. Klasifikasi tiga jenis utama nilai eigen</h3></summary>
<p><strong>Catatan:</strong> Memetakan skenario akar persamaan karakteristik ke struktur solusi yang akan muncul sepanjang buku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan akar menjadi real berbeda, kompleks konjugat, atau real kembar (diagonalizable vs defektif).</p>
<h4>Poin bahasan</h4><p>Multiplisitas aljabar m_a; multiplisitas geometris m_g; syarat m_g ≤ m_a.</p>
<h4>Definisi &amp; notasi</h4><p>m_a(λ) adalah pangkat faktor (λ − λ₀) pada polinomial karakteristik; m_g(λ) = dim ker(A − λ₀I) = n − rank(A − λ₀I).</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan m_g dan m_a: jika m_g = m_a untuk semua λ maka matriks dapat didiagonalisasi (Bab 5); jika m_g < m_a maka perlu bentuk kanonik Jordan (Bab 7–10).</p>
<h4>Contoh &amp; latihan</h4><p>Matriks A = [[2, 0], [0, 2]] memiliki λ = 2 dengan m_a = 2, m_g = 2 (lengkap). Matriks B = [[2, 1], [0, 2]] memiliki λ = 2 dengan m_a = 2, m_g = 1 (defektif). Latihan: tentukan m_a dan m_g untuk [[3, 0, 0], [0, 3, 1], [0, 0, 3]].</p>
<h4>Batas Cakupan</h4><p>Fokus utama buku pada nilai eigen real berbeda, kembar, dan bentuk kanonik; osilator kompleks disajikan ringkas sebagai pelengkap tabel.</p>
<h4>Keterkaitan</h4><p>Menjadi peta navigasi untuk Bab 4, 8, 9, dan 12 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap setiap nilai eigen kembar pasti hanya memiliki satu vektor eigen bebas.</p>
</details>
<details>
<summary><h3>E. Prasyarat ruang eigen dan sifat dasar determinan</h3></summary>
<p><strong>Catatan:</strong> Menyegarkan keterampilan ruang nol (nullspace), determinan, dan jejak sebelum masuk ke Bab 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung ker(M) dan memverifikasi identitas Σλᵢ = tr A serta Πλᵢ = det A.</p>
<h4>Poin bahasan</h4><p>Ruang nol ker(M); reduksi baris eselon; identitas jejak dan determinan.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks n×n A atas ℂ: λ₁ + … + λₙ = tr A dan λ₁·…·λₙ = det A (dihitung sesuai multiplisitas aljabar).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan kedua identitas tersebut sebagai audit instan setiap kali selesai mencari nilai eigen.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[4, 1], [2, 3]], tr A = 7 dan det A = 10. Nilai eigen λ₁ = 5, λ₂ = 2 memenuhi 5 + 2 = 7 dan 5 × 2 = 10. Latihan: gunakan jejak dan determinan untuk mencari nilai eigen kedua bila satu nilai eigen [[−1, 4], [2, 1]] adalah 3.</p>
<h4>Batas Cakupan</h4><p>Identitas jumlah dan hasil kali ini tidak menggantikan perhitungan faktorisasi lengkap untuk n ≥ 3.</p>
<h4>Keterkaitan</h4><p>Menjadi alat verifikasi utama di seluruh latihan Bab 2, 14, dan 15 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa menghitung nilai eigen kembar sebanyak multiplisitasnya saat memeriksa jumlah λᵢ = tr A.</p>
</details>
<details>
<summary><h3>F. Ringkasan prasyarat aljabar linier dan notasi eigen</h3></summary>
<p><strong>Catatan:</strong> Subbab penutup bab ini menyelaraskan notasi nilai eigen, vektor eigen, ruang nol, dan multiplisitas sebelum masuk ke Bab 2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan penguasaan istilah dan notasi aljabar linier yang dipakai berulang sepanjang buku.</p>
<h4>Poin bahasan</h4><p>Notasi λ, v, I, tr A, det A, ker(M), rank(M), m<sub>a</sub>, m<sub>g</sub>, dan matriks modal P.</p>
<h4>Definisi &amp; notasi</h4><p>λ menyatakan nilai eigen, v ≠ 0 vektor eigen, P matriks modal kolom eigen, dan Q matriks ortogonal dengan Q<sup>−1</sup> = Q<sup>T</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan rank(M) + nullity(M) = n untuk menghitung dimensi ruang eigen m<sub>g</sub>(λ) = n − rank(A − λI).</p>
<h4>Contoh &amp; latihan</h4><p>Jika n = 3 dan rank(A − 2I) = 1, maka m<sub>g</sub>(2) = 2. Latihan: tentukan m<sub>g</sub> bagi matriks 3×3 dengan rank(A − λI) = 2.</p>
<h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian teorema rank–nullity dari mata kuliah Aljabar Linier.</p>
<h4>Keterkaitan</h4><p>Menjadi kamus notasi seragam bagi Bab 2 hingga Bab 18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menyamakan nullity(A − λI) dengan rank(A − λI) saat menentukan jumlah vektor eigen bebas.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Nilai eigen dan persamaan ciri</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan penurunan, pemfaktoran, dan audit akar polinomial karakteristik det(A − λI) = 0.</p>
<details>
<summary><h3>A. Penurunan persamaan karakteristik det(A − λI) = 0</h3></summary>
<p><strong>Catatan:</strong> Membuktikan kesetaraan keberadaan vektor eigen tak nol dengan singularitas matriks (A − λI).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun polinomial karakteristik p(λ) = det(A − λI) untuk matriks 2×2 dan 3×3.</p>
<h4>Poin bahasan</h4><p>Polinomial karakteristik berderajat n; syarat det(A − λI) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Sistem homogen (A − λI)v = 0 memiliki solusi v ≠ 0 jika dan hanya jika det(A − λI) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Kurangi setiap entri diagonal utama A dengan λ, biarkan entri luar diagonal tetap, lalu hitung determinannya.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[3, −2], [1, 0]], det[[3−λ, −2], [1, −λ]] = −λ(3−λ) + 2 = λ² − 3λ + 2 = (λ − 2)(λ − 1) = 0, sehingga λ₁ = 2, λ₂ = 1. Latihan: turunkan persamaan ciri untuk A = [[1, 4], [2, −1]].</p>
<h4>Batas Cakupan</h4><p>Berfokus pada perhitungan analitik n = 2 dan n = 3; metode numerik QR untuk n besar di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4><p>Menjadi langkah pertama seluruh metode eigen Bab 3–18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengurangi λ pada seluruh entri matriks, bukan hanya entri diagonal utama.</p>
</details>
<details>
<summary><h3>B. Rumus cepat 2×2 melalui jejak dan determinan</h3></summary>
<p><strong>Catatan:</strong> Menyusun persamaan ciri 2×2 langsung sebagai λ² − (tr A)λ + det A = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari nilai eigen 2×2 dengan rumus kuadrat dan diskriminan Δ = (tr A)² − 4 det A.</p>
<h4>Poin bahasan</h4><p>Persamaan kuadrat karakteristik; diskriminan Δ; klasifikasi tiga kasus berdasarkan tanda Δ.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A = [[a, b], [c, d]], berlaku p(λ) = λ² − (a+d)λ + (ad−bc) = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T = tr A dan D = det A, lalu λ = (T ± √(T² − 4D))/2. Jika Δ > 0: real berbeda; Δ = 0: real kembar; Δ < 0: kompleks konjugat.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 2], [−2, −1]], T = −2 dan D = 5, sehingga Δ = 4 − 20 = −16 < 0 dan λ = −1 ± 2i. Latihan: hitung nilai eigen A = [[5, −3], [2, 0]] memakai T dan D.</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk matriks berukuran 2×2.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi klasifikasi bidang T–D pada Bab 17 dan Rumpun 06 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis tanda + pada suku tengah λ² + Tλ + D = 0 sehingga seluruh nilai eigen berubah tanda.</p>
</details>
<details>
<summary><h3>C. Faktorisasi persamaan ciri 3×3</h3></summary>
<p><strong>Catatan:</strong> Melatih ekspansi kofaktor dan teorema akar rasional untuk matriks 3×3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memfaktorkan polinomial karakteristik kubik menjadi faktor linear dan kuadrat.</p>
<h4>Poin bahasan</h4><p>Ekspansi kofaktor; teorema akar rasional; pembagian sintetis Horner.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks 3×3, p(λ) = −λ³ + (tr A)λ² − c₁λ + det A.</p>
<h4>Rumus &amp; prosedur</h4><p>Cari satu akar bulat λ₁ dari pembagi det A (atau dari baris/kolom dengan dua nol), lalu bagi p(λ) dengan (λ − λ₁) untuk memperoleh kuadrat sisa.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 0, 0], [1, 3, 1], [0, 1, 3]], ekspansi baris 1 langsung memberi (2−λ)[(3−λ)² − 1] = (2−λ)(λ−2)(λ−4) = 0, sehingga λ = 2 (kembar 2) dan λ = 4. Latihan: faktorkan polinomial ciri bagi [[1, 1, 0], [0, 2, 1], [0, 0, −3]].</p>
<h4>Batas Cakupan</h4><p>Tidak membahas rumus Cardano untuk polinomial kubik tak terfaktorkan rasional.</p>
<h4>Keterkaitan</h4><p>Langsung digunakan pada soal tiga reaktor Bab 16 dan kasus 3×3 Bab 14–15 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa tanda negatif ketika mengekspansi elemen (1,2) pada determinan 3×3.</p>
</details>
<details>
<summary><h3>D. Nilai eigen matriks segitiga, simetris, dan singular</h3></summary>
<p><strong>Catatan:</strong> Mengenali sifat khusus nilai eigen untuk mempercepat identifikasi tanpa ekspansi panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca nilai eigen matriks segitiga dari diagonalnya dan mengenali λ = 0 dari det A = 0.</p>
<h4>Poin bahasan</h4><p>Matriks segitiga (diagonal = nilai eigen); matriks simetris real (semua λ real); matriks singular (λ = 0).</p>
<h4>Definisi &amp; notasi</h4><p>Teorema Spektral: setiap matriks simetris real A = Aᵀ hanya memiliki nilai eigen real dan dapat didiagonalisasi secara ortogonal.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa struktur sebelum menghitung: jika segitiga → baca diagonal; jika ada dua baris/kolom sejajar → det A = 0 sehingga λ = 0 pasti akar; jika simetris → semua λ pasti real.</p>
<h4>Contoh &amp; latihan</h4><p>Matriks A = [[2, 4], [1, 2]] memiliki baris 1 = 2× baris 2 sehingga det A = 0 ⇒ λ₁ = 0; dari tr A = 4 langsung diperoleh λ₂ = 4 tanpa rumus kuadrat! Latihan: cari nilai eigen [[3, 1, 0], [0, −2, 5], [0, 0, 7]] dalam satu langkah.</p>
<h4>Batas Cakupan</h4><p>Matriks simetris kompleks (Hermitian vs simetris biasa) dibahas pada aljabar linier lanjut.</p>
<h4>Keterkaitan</h4><p>Menjadi dasar utama kajian kasus matriks simetris Bab 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira matriks bukan simetris pasti memiliki nilai eigen kompleks.</p>
</details>
<details>
<summary><h3>E. Audit cepat hasil nilai eigen</h3></summary>
<p><strong>Catatan:</strong> Memastikan setiap akar λᵢ benar dengan tiga pemeriksaan aritmatika sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelengkapan dan ketepatan himpunan nilai eigen sebelum mencari vektor eigen.</p>
<h4>Poin bahasan</h4><p>Cek jumlah λᵢ = tr A; cek hasil kali λᵢ = det A; cek substitusi det(A − λᵢI) = 0.</p>
<h4>Definisi &amp; notasi</h4><p>Kesalahan pada satu nilai eigen akan merusak seluruh proses pencarian vektor eigen berikutnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Wajib jalankan cek tr A dan det A setiap kali memperoleh daftar λᵢ.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A = [[1, 3], [2, 2]] (tr = 3, det = −4), kandidat λ = {4, −1} lulus karena 4 + (−1) = 3 dan 4×(−1) = −4. Kandidat {4, 1} gagal langsung karena jumlah ≠ 3. Latihan: audit kandidat {−2, 1, 3} untuk [[2, 1, 0], [0, −1, 2], [0, 1, 1]].</p>
<h4>Batas Cakupan</h4><p>Jika terdapat λ = 0, cek det A = 0 dan cek bahwa tr A sama dengan jumlah akar lainnya.</p>
<h4>Keterkaitan</h4><p>Menjadi langkah wajib sebelum masuk ke Bab 3 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Langsung memecahkan (A − λI)v = 0 tanpa mengecek apakah λ tersebut benar-benar membuat det(A − λI) = 0.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Vektor eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan perhitungan ruang nol ker(A − λI), pemilihan wakil vektor sederhana, dan sifat ortogonalitas pada matriks simetris.</p>
<details>
<summary><h3>A. Menyelesaikan sistem homogen (A − λI)v = 0</h3></summary>
<p><strong>Catatan:</strong> Menerapkan eliminasi baris untuk memperoleh basis ruang eigen E_λ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung vektor eigen untuk ukuran 2×2 dan 3×3 secara rapi tanpa membagi nol.</p>
<h4>Poin bahasan</h4><p>Matriks singular (A − λI); variabel bebas; penulisan parametrik v.</p>
<h4>Definisi &amp; notasi</h4><p>Karena det(A − λI) = 0, selalu terdapat minimal satu variabel bebas pada sistem (A − λI)v = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) bentuk A − λI; (2) lakukan reduksi baris (untuk 2×2 kedua baris harus saling berkelipatan!); (3) tetapkan variabel bebas = 1 (atau penyebut agar bulat); (4) tulis vektor v.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[4, 1], [2, 3]] dan λ = 5, A − 5I = [[−1, 1], [2, −2]]. Baris 1 memberi −v₁ + v₂ = 0 ⇒ v₂ = v₁, sehingga v₁ = [1, 1]ᵀ. Untuk λ = 2, A − 2I = [[2, 1], [2, 1]] memberi 2v₁ + v₂ = 0 ⇒ v₂ = [1, −2]ᵀ. Latihan: hitung vektor eigen A = [[1, 3], [2, 2]].</p>
<h4>Batas Cakupan</h4><p>Tidak membahas perhitungan numerik vektor eigen dengan metode iterasi daya.</p>
<h4>Keterkaitan</h4><p>Menjadi bahan baku langsung Bab 4, 5, dan 11 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Jika kedua baris matriks 2×2 (A − λI) tidak saling berkelipatan, pasti terjadi kesalahan pada nilai λ atau pengurangan diagonal.</p>
</details>
<details>
<summary><h3>B. Ketidaktunggalan skala dan pemilihan wakil bilangan bulat</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa setiap kelipatan skalar tak nol kv tetap merupakan vektor eigen yang sah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyederhanakan vektor eigen berpecahan menjadi vektor bilangan bulat terkecil tanpa mengubah arahnya.</p>
<h4>Poin bahasan</h4><p>Ekuivalensi v ~ kv (k ≠ 0); normalisasi panjang satuan ‖v‖ = 1.</p>
<h4>Definisi &amp; notasi</h4><p>Ruang eigen E_λ = ker(A − λI) tertutup terhadap perkalian skalar.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan vektor dengan KPK penyebut agar semua entri bulat, atau bagi dengan ‖v‖ jika dibutuhkan basis ortonormal.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk v = [1, −½]ᵀ, memilih k = 2 memberi wakil bulat [2, −1]ᵀ. Bentuk ternormalisasi satuannya adalah (1/√5)[2, −1]ᵀ. Latihan: sederhanakan [⅓, −½, 1]ᵀ menjadi vektor bulat dan hitung vektor satuannya.</p>
<h4>Batas Cakupan</h4><p>Konstanta k yang berbeda hanya terserap ke dalam konstanta integrasi cᵢ pada solusi umum.</p>
<h4>Keterkaitan</h4><p>Mempermudah pembacaan kolom matriks P pada Bab 5 dan Bab 18 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira jawaban [2, −1]ᵀ berbeda dari [−2, 1]ᵀ dalam menyatakan basis ruang eigen satu dimensi.</p>
</details>
<details>
<summary><h3>C. Kebebasan linear vektor eigen untuk nilai eigen berbeda</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa vektor eigen dari nilai eigen yang saling berbeda selalu bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu merekonstruksi bukti dua kasus dan menggunakan teorema ini untuk menjamin basis lengkap.</p>
<h4>Poin bahasan</h4><p>Bukti induksi/kontradiksi; syarat λᵢ ≠ λⱼ untuk i ≠ j.</p>
<h4>Definisi &amp; notasi</h4><p>Jika λ₁, …, λₖ saling berbeda dengan Avᵢ = λᵢvᵢ (vᵢ ≠ 0), maka {v₁, …, vₖ} bebas linear.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk dua vektor: misal c₁v₁ + c₂v₂ = 0. Kalikan dengan A: c₁λ₁v₁ + c₂λ₂v₂ = 0. Kurangi λ₁ kali persamaan awal: c₂(λ₂ − λ₁)v₂ = 0. Karena λ₂ ≠ λ₁ dan v₂ ≠ 0, maka c₂ = 0 dan c₁ = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[3, −2], [1, 0]], λ₁ = 2 ≠ λ₂ = 1 langsung menjamin v₁ = [2, 1]ᵀ dan v₂ = [1, 1]ᵀ bebas linear. Latihan: buktikan analog untuk tiga vektor eigen dengan λ₁, λ₂, λ₃ berbeda.</p>
<h4>Batas Cakupan</h4><p>Teorema ini tidak menjamin kebebasan linear bila dua vektor berasal dari nilai eigen kembar tanpa cek tambahan.</p>
<h4>Keterkaitan</h4><p>Menjamin diagonalisasi matriks bernilai eigen berbeda pada Bab 5 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menerapkan pembatalan (λ₂ − λ₁)v₂ = 0 untuk menyimpulkan c₂ = 0 pada kasus akar kembar λ₁ = λ₂.</p>
</details>
<details>
<summary><h3>D. Vektor eigen kompleks konjugat untuk matriks real</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan pasangan konjugat (λ, v) dan (λ̄, v̄) beserta pemisahan bagian real dan imajinernya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung satu vektor eigen kompleks v = p + iq lalu membentuk dua solusi real bebas linear.</p>
<h4>Poin bahasan</h4><p>Bilangan kompleks konjugat; rumus Euler e<sup>(α+iβ)t</sup> = e<sup>αt</sup>(cos βt + i sin βt).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks real A, jika Av = λv maka Av̄ = λ̄v̄. Satu pasangan kompleks menghasilkan dua solusi real: Re(ve<sup>λt</sup>) dan Im(ve<sup>λt</sup>).</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) ambil λ = α + iβ (β > 0); (2) cari satu v = p + iq dari (A − λI)v = 0; (3) tulis x⁽¹⁾(t) = e<sup>αt</sup>(p cos βt − q sin βt) dan x⁽²⁾(t) = e<sup>αt</sup>(p sin βt + q cos βt).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−1, 2], [−2, −1]] dan λ = −1 + 2i, (A − λI) = [[−2i, 2], [−2, −2i]] memberi v = [1, i]ᵀ = [1, 0]ᵀ + i[0, 1]ᵀ. Hasil realnya x⁽¹⁾ = e<sup>−t</sup>[cos 2t, −sin 2t]ᵀ dan x⁽²⁾ = e<sup>−t</sup>[sin 2t, cos 2t]ᵀ. Latihan: hitung solusi real untuk A = [[0, 1], [−9, 0]].</p>
<h4>Batas Cakupan</h4><p>Rincian bentuk kanonik real 2×2 dan spiral bidang fase diulas lanjut pada Bab 7 dan Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Melengkapi tabel Bab 12 agar tidak ada kasus nilai eigen matriks real 2×2 yang terlewat (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis tanda + pada q sin βt di bagian real, padahal i·i = −1 sehingga hasilnya −q sin βt.</p>
</details>
<details>
<summary><h3>E. Ortogonalitas vektor eigen matriks simetris</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa vektor eigen dari dua nilai eigen berbeda pada matriks simetris real selalu saling tegak lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan hasil kali dalam v₁ᵀv₂ = 0 untuk memverifikasi dan mempercepat pencarian basis matriks simetris.</p>
<h4>Poin bahasan</h4><p>Hasil kali dalam Euclidean; sifat A = Aᵀ; matriks ortogonal Q⁻¹ = Qᵀ.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A = Aᵀ dan Av₁ = λ₁v₁, Av₂ = λ₂v₂ dengan λ₁ ≠ λ₂, maka v₁ᵀv₂ = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Bukti: λ₁(v₁ᵀv₂) = (Av₁)ᵀv₂ = v₁ᵀAᵀv₂ = v₁ᵀAv₂ = λ₂(v₁ᵀv₂), sehingga (λ₁ − λ₂)(v₁ᵀv₂) = 0 ⇒ v₁ᵀv₂ = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [1, 2]], v₁ = [1, 1]ᵀ dan v₂ = [1, −1]ᵀ memenuhi v₁ᵀv₂ = 1 − 1 = 0. Latihan: gunakan ortogonalitas untuk langsung menentukan v₂ pada A = [[5, 2], [2, 2]] setelah menemukan v₁ = [2, 1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku untuk matriks tak simetris (contoh: [[4, 1], [2, 3]] memiliki v₁ = [1, 1]ᵀ, v₂ = [1, −2]ᵀ dengan v₁ᵀv₂ = −1 ≠ 0).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung dalam penyusunan solusi Bab 18 (<em>Kajian kasus sistem dengan koefisien simetris</em>) (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Memakai asumsi v₁ᵀv₂ = 0 pada matriks umum yang tidak simetris.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Solusi untuk eigen nyata berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini merakit pasangan eigen real berbeda menjadi solusi umum, matriks fundamental, dan solusi MNA.</p>
<details>
<summary><h3>A. Menyusun solusi umum x(t) = Σ cᵢvᵢe<sup>λᵢt</sup></h3></summary>
<p><strong>Catatan:</strong> Menggabungkan n solusi eigen berbeda menjadi solusi umum lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan solusi umum sistem homogen 2×2 dan 3×3 dengan nilai eigen real berbeda.</p>
<h4>Poin bahasan</h4><p>Kombinasi linear c₁v₁e<sup>λ₁t</sup> + … + cₙvₙe<sup>λₙt</sup>; keunikan ruang solusi.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A memiliki n nilai eigen real berbeda λ₁, …, λₙ dengan vektor eigen v₁, …, vₙ, maka setiap solusi berbentuk Σ cᵢvᵢe<sup>λᵢt</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung pasangan (λᵢ, vᵢ), cek tr A dan det A, verifikasi Avᵢ = λᵢvᵢ, lalu jumlahkan dengan skalar cᵢ.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[4, 1], [2, 3]] diperoleh x(t) = c₁[1, 1]ᵀe<sup>5t</sup> + c₂[1, −2]ᵀe<sup>2t</sup>. Latihan: uraikan x₁(t) dan x₂(t) untuk A = [[1, 2], [2, 1]].</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup kasus semua λ real dan berbeda.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung hasil Bab 2 dan 3 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Memasangkan λ₁ dengan vektor eigen milik λ₂ (tertukar!).</p>
</details>
<details>
<summary><h3>B. Menentukan konstanta MNA dari syarat awal</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem linear Φ(t₀)c = x₀ untuk memperoleh solusi tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari c₁, c₂ (atau c₁, c₂, c₃) dari syarat awal x(t₀) = x₀.</p>
<h4>Poin bahasan</h4><p>Matriks modal P = [v₁ | … | vₙ]; syarat awal x(0) = Pc.</p>
<h4>Definisi &amp; notasi</h4><p>Pada t₀ = 0, vektor konstanta memenuhi Pc = x₀ sehingga c = P⁻¹x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk t₀ = 0, selesaikan sistem aljabar P·c = x₀; untuk t₀ ≠ 0, gunakan pergeseran waktu x(t) = Σ cᵢvᵢe<sup>λᵢ(t−t₀)</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[4, 1], [2, 3]] dengan x(0) = [3, 0]ᵀ, sistem c₁ + c₂ = 3 dan c₁ − 2c₂ = 0 memberi c₁ = 2, c₂ = 1, sehingga x(t) = [2e<sup>5t</sup> + e<sup>2t</sup>, 2e<sup>5t</sup> − 2e<sup>2t</sup>]ᵀ. Latihan: selesaikan bila x(1) = [0, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas syarat batas dua titik.</p>
<h4>Keterkaitan</h4><p>Menghubungkan rumus MNA Buku 17 Bab 8 dengan representasi eigen (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan e<sup>λᵢt</sup> tanpa mengurangi t₀ ketika waktu awal t₀ ≠ 0.</p>
</details>
<details>
<summary><h3>C. Uji substitusi dan konsistensi komponen</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi kedua komponen solusi x′(t) = Ax(t) setelah penulisan solusi umum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa jawaban akhir dengan tepat satu kali substitusi balik.</p>
<h4>Poin bahasan</h4><p>Turunan komponen; perkalian matriks Ax(t); cek MNA.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi sah jika x′(t) − Ax(t) ≡ 0 dan x(t₀) = x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan koefisien e<sup>λᵢt</sup> di ruas kiri dan kanan secara terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = [2e<sup>5t</sup> + e<sup>2t</sup>, 2e<sup>5t</sup> − 2e<sup>2t</sup>]ᵀ: x₁′ = 10e<sup>5t</sup> + 2e<sup>2t</sup> dan 4x₁ + x₂ = 10e<sup>5t</sup> + 2e<sup>2t</sup> (cocok!). Latihan: periksa x₂′ = 2x₁ + 3x₂.</p>
<h4>Batas Cakupan</h4><p>Fokus pada verifikasi analitik sistem 2×2 dan 3×3.</p>
<h4>Keterkaitan</h4><p>Standar pemeriksaan wajib bagi Bab 14 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek komponen pertama x₁′ tanpa memverifikasi komponen sisanya.</p>
</details>
<details>
<summary><h3>D. Menafsirkan perilaku titik asal: simpul stabil, tak stabil, dan pelana</h3></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan geometri lokal lintasan berdasarkan tanda λ₁ dan λ₂.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan simpul penarik, simpul penolak, dan titik pelana hanya dari pasangan (λ₁, λ₂).</p>
<h4>Poin bahasan</h4><p>Simpul stabil (λ₁ < λ₂ < 0); simpul tak stabil (0 < λ₁ < λ₂); pelana (λ₁ < 0 < λ₂).</p>
<h4>Definisi &amp; notasi</h4><p>Arah mode dominan saat t → ∞ ditentukan oleh nilai eigen dengan nilai paling besar (paling positif / paling dekat nol dari kiri).</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan λ₁ < λ₂: periksa apakah keduanya negatif, keduanya positif, atau berbeda tanda.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[4, 1], [2, 3]] (λ = 2, 5 > 0), titik asal adalah simpul tak stabil dengan seluruh lintasan menjauh sejajar v₁ = [1, 1]ᵀ saat t → ∞. Untuk λ = −3 dan 1, titik asal adalah pelana. Latihan: klasifikasikan titik asal untuk [[−4, 1], [2, −3]].</p>
<h4>Batas Cakupan</h4><p>Diagram fase nonlinier dan separatris melengkung dibahas di Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan awal menuju Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan sistem dengan satu akar negatif dan satu akar positif bersifat stabil.</p>
</details>
<details>
<summary><h3>E. Memperluas konstruksi ke sistem 3×3 berbeda</h3></summary>
<p><strong>Catatan:</strong> Menyusun solusi umum tiga komponen dengan tiga nilai eigen real berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA 3×3 dengan tiga nilai eigen berbeda secara sistematis.</p>
<h4>Poin bahasan</h4><p>Tiga pasangan (λᵢ, vᵢ); eliminasi Gauss 3×3 untuk c₁, c₂, c₃.</p>
<h4>Definisi &amp; notasi</h4><p>Solusi umum x(t) = c₁v₁e<sup>λ₁t</sup> + c₂v₂e<sup>λ₂t</sup> + c₃v₃e<sup>λ₃t</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan polinomial kubik, hitung tiga vektor eigen, cek W(0) = det[v₁, v₂, v₃] ≠ 0, lalu selesaikan Pc = x₀.</p>
<h4>Contoh &amp; latihan</h4><p>Jika A = diag(−2, 1, 3) dengan P = [[1, 0, 1], [0, 1, 0], [0, 0, 1]] (sistem serupa), solusi mengikuti tiga eksponensial berbeda. Latihan: cari solusi umum bagi A = [[1, 0, 0], [1, 2, 0], [1, 0, 3]].</p>
<h4>Batas Cakupan</h4><p>Sistem 3×3 dengan akar kembar ditangani pada Bab 8–10.</p>
<h4>Keterkaitan</h4><p>Mempersiapkan blok latihan 3×3 pada Bab 14 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Tidak mengecek det[v₁, v₂, v₃] ≠ 0 sebelum menyatakan tiga vektor membentuk basis.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Diagonalisasi matriks koefisien</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan faktorisasi A = PDP⁻¹ sebagai kunci perubahan koordinat dan perhitungan cepat pangkat/eksponensial matriks.</p>
<details>
<summary><h3>A. Matriks modal P dan matriks diagonal D</h3></summary>
<p><strong>Catatan:</strong> Menyusun faktorisasi keserupaan A = PDP⁻¹ dari n vektor eigen bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk P dan D serta memverifikasi AP = PD tanpa menghitung invers terlebih dahulu.</p>
<h4>Poin bahasan</h4><p>Matriks modal P = [v₁ | … | vₙ]; matriks diagonal D = diag(λ₁, …, λₙ); urutan kolom selaras.</p>
<h4>Definisi &amp; notasi</h4><p>A dapat didiagonalisasi jika dan hanya jika terdapat matriks inversibel P sehingga P⁻¹AP = D diagonal.</p>
<h4>Rumus &amp; prosedur</h4><p>Letakkan vᵢ pada kolom ke-i dari P dan λᵢ pada posisi diagonal (i, i) dari D; cek AP = PD.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[4, 1], [2, 3]], P = [[1, 1], [1, −2]] dan D = [[5, 0], [0, 2]]. Cek kolom 1: A[1,1]ᵀ = [5,5]ᵀ = 5[1,1]ᵀ. Cek kolom 2: A[1,−2]ᵀ = [2,−4]ᵀ = 2[1,−2]ᵀ. Latihan: susun P dan D untuk A = [[2, 1], [1, 2]].</p>
<h4>Batas Cakupan</h4><p>Matriks defektif tidak dapat didiagonalisasi dan memerlukan bentuk Jordan (Bab 7–9).</p>
<h4>Keterkaitan</h4><p>Menyediakan alat aljabar utama bagi Bab 6 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Meletakkan λ₂ di (1,1) sementara v₁ tetap di kolom 1 sehingga urutan P dan D tidak selaras.</p>
</details>
<details>
<summary><h3>B. Menghitung P⁻¹ dan memverifikasi P⁻¹AP = D</h3></summary>
<p><strong>Catatan:</strong> Memastikan kebenaran faktorisasi dengan perkalian penuh P⁻¹AP.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung P⁻¹ dan mengaudit kesamaan P⁻¹AP = D.</p>
<h4>Poin bahasan</h4><p>Invers matriks 2×2 dan 3×3; verifikasi dua arah P·P⁻¹ = I.</p>
<h4>Definisi &amp; notasi</h4><p>P⁻¹AP = D setara dengan A = PDP⁻¹.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P⁻¹ dari P, uji P·P⁻¹ = I, lalu kalikan P⁻¹(AP) dan pastikan semua entri luar diagonal tepat nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk P = [[1, 1], [1, −2]], det P = −3 sehingga P⁻¹ = (−1/3)[[−2, −1], [−1, 1]] = (1/3)[[2, 1], [1, −1]]. Verifikasi: P⁻¹AP = [[5, 0], [0, 2]]. Latihan: verifikasi P⁻¹AP untuk A = [[3, −2], [1, 0]].</p>
<h4>Batas Cakupan</h4><p>Untuk ukuran besar n ≥ 4 gunakan komputasi numerik dengan pengecekan bilangan kondisi κ(P).</p>
<h4>Keterkaitan</h4><p>Melatih disiplin verifikasi aljabar sebelum memakai P pada Bab 6 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik urutan menjadi PAP⁻¹ (tidak sama dengan P⁻¹AP).</p>
</details>
<details>
<summary><h3>C. Diagonalisasi ortogonal QᵀAQ = D untuk matriks simetris</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan ortogonalitas vektor eigen matriks simetris agar invers P cukup berupa transpos Qᵀ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun matriks ortogonal Q dengan menormalisasi vektor eigen matriks simetris.</p>
<h4>Poin bahasan</h4><p>Matriks ortogonal Q (QᵀQ = I, Q⁻¹ = Qᵀ); normalisasi qᵢ = vᵢ/‖vᵢ‖.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap matriks simetris real A = Aᵀ memiliki dekomposisi spektral A = QDQᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cari nilai eigen dan vektor eigen; (2) bila ada λ kembar, ortonormalkan dengan Gram–Schmidt; (3) bagi tiap vektor dengan panjangnya; (4) bentuk Q dan cek QᵀQ = I.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [1, 2]], v₁ = [1, 1]ᵀ dan v₂ = [1, −1]ᵀ memberi Q = (1/√2)[[1, 1], [1, −1]] dan QᵀAQ = [[3, 0], [0, 1]]. Latihan: diagonalisasi ortogonal A = [[1, 2], [2, 1]].</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku untuk matriks simetris real (atau normal atas ℂ).</p>
<h4>Keterkaitan</h4><p>Digunakan langsung pada kajian kasus Bab 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Memakai transpos Pᵀ sebagai invers ketika vektor eigen belum dinormalisasi menjadi panjang satu.</p>
</details>
<details>
<summary><h3>D. Menghitung eksponensial matriks e<sup>At</sup> = Pe<sup>Dt</sup>P⁻¹</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan cara paling efisien menghitung matriks fundamental utama e<sup>At</sup> untuk matriks diagonalizable.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menurunkan bentuk tertutup e<sup>At</sup> melalui P, e<sup>Dt</sup>, dan P⁻¹.</p>
<h4>Poin bahasan</h4><p>Matriks eksponensial diagonal e<sup>Dt</sup> = diag(e<sup>λ₁t</sup>, …, e<sup>λₙt</sup>); sifat keserupaan.</p>
<h4>Definisi &amp; notasi</h4><p>Dari Aᵏ = PDᵏP⁻¹, penjumlahan deret daya memberi e<sup>At</sup> = P·diag(e<sup>λ₁t</sup>, …, e<sup>λₙt</sup>)·P⁻¹.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung D, bentuk e<sup>Dt</sup>, kalikan Pe<sup>Dt</sup>, lalu kalikan hasilnya dengan P⁻¹ di sebelah kanan. Cek e<sup>A·0</sup> = I.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [1, 2]], e<sup>At</sup> = ½[[1, 1], [1, −1]][[e<sup>3t</sup>, 0], [0, e<sup>t</sup>]][[1, 1], [1, −1]] = ½[[e<sup>3t</sup>+e<sup>t</sup>, e<sup>3t</sup>−e<sup>t</sup>], [e<sup>3t</sup>−e<sup>t</sup>, e<sup>3t</sup>+e<sup>t</sup>]]. Latihan: hitung e<sup>At</sup> untuk A = [[4, 1], [2, 3]].</p>
<h4>Batas Cakupan</h4><p>Perhitungan e<sup>At</sup> untuk matriks defektif disajikan pada Bab 9 dan Buku 19 Bab 9.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 17 Bab 6.C dengan Buku 19 Bab 8 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengeksponensialkan setiap entri matriks A satu per satu (keliru!).</p>
</details>
<details>
<summary><h3>E. Kapan sebuah matriks tidak dapat didiagonalisasi?</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan kriteria tepat kapan diagonalisasi gagal dan perlunya bentuk kanonik Jordan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji diagonalizabilitas dengan membandingkan m_g dan m_a tiap nilai eigen.</p>
<h4>Poin bahasan</h4><p>Syarat perlu dan cukup: Σ m_g(λᵢ) = n; matriks defektif.</p>
<h4>Definisi &amp; notasi</h4><p>A tidak dapat didiagonalisasi jika terdapat minimal satu nilai eigen λ₀ dengan m_g(λ₀) < m_a(λ₀).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung seluruh akar karakteristik; bagi tiap akar kembar, hitung rank(A − λ₀I) dan periksa apakah n − rank = m_a.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[5, 1], [0, 5]], λ = 5 memiliki m_a = 2, tetapi A − 5I = [[0, 1], [0, 0]] ber-rank 1 sehingga m_g = 2 − 1 = 1 < 2 (tidak dapat didiagonalisasi). Latihan: uji apakah [[3, 0, 0], [0, 3, 0], [0, 1, 3]] dapat didiagonalisasi.</p>
<h4>Batas Cakupan</h4><p>Penyelesaian matriks defektif ditangani khusus di Bab 9 dan 10.</p>
<h4>Keterkaitan</h4><p>Menyiapkan transisi mulus menuju Bab 7–9 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan matriks berakar kembar otomatis tidak dapat didiagonalisasi (padahal matriks identitas 2I berakar kembar dan sudah diagonal!).</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Menyelesaikan pada koordinat baru</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan substitusi x = Py untuk memutus kopling sistem, menyelesaikan PDB skalar terpisah, lalu memetakan kembali ke peubah asli.</p>
<details>
<summary><h3>A. Substitusi x = Py dan pemutusan kopling (decoupling)</h3></summary>
<p><strong>Catatan:</strong> Mengonversi sistem terkopel x′ = Ax menjadi n PDB skalar bebas yᵢ′ = λᵢyᵢ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem melalui koordinat eigen y dan mengembalikannya ke x(t).</p>
<h4>Poin bahasan</h4><p>Koordinat eigen y = P⁻¹x; sistem tak terkopel y′ = Dy; solusi yᵢ(t) = yᵢ(0)e<sup>λᵢt</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Jika x(t) = Py(t) dan P⁻¹AP = D, maka setiap komponen yᵢ memenuhi yᵢ′ = λᵢyᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah: (1) cari P dan P⁻¹; (2) transformasikan syarat awal y(0) = P⁻¹x(0); (3) tulis yᵢ(t) = yᵢ(0)e<sup>λᵢt</sup>; (4) kalikan x(t) = Py(t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [1, 2]] dan x(0) = [4, 2]ᵀ: y(0) = ½[[1, 1], [1, −1]][4, 2]ᵀ = [3, 1]ᵀ. Maka y₁ = 3e<sup>3t</sup>, y₂ = e<sup>t</sup>, sehingga x(t) = [3e<sup>3t</sup> + e<sup>t</sup>, 3e<sup>3t</sup> − e<sup>t</sup>]ᵀ. Latihan: selesaikan bila x(0) = [0, 6]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Perluasan ke sistem tak homogen y′ = Dy + P⁻¹g dibahas pada Buku 19.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Buku 17 Bab 2.D dengan diagonalisasi Bab 5 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa mentransformasikan syarat awal x(0) ke y(0) = P⁻¹x(0) sehingga memakai x(0) langsung sebagai y(0).</p>
</details>
<details>
<summary><h3>B. Transformasi syarat awal pada koordinat baru</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan y(t₀) = P⁻¹x(t₀) pada waktu awal t₀ = 0 maupun t₀ ≠ 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan pencampuran basis saat menetapkan nilai awal pada koordinat y.</p>
<h4>Poin bahasan</h4><p>Proyeksi ke basis eigen; kombinasi linear awal.</p>
<h4>Definisi &amp; notasi</h4><p>x₀ = c₁v₁ + … + cₙvₙ tepat sama dengan menyatakan bahwa koordinat awal y(t₀) = [c₁, …, cₙ]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung y(t₀) = P⁻¹x(t₀), lalu bentuk yᵢ(t) = yᵢ(t₀)e<sup>λᵢ(t−t₀)</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[4, 1], [2, 3]], P = [[1, 1], [1, −2]] dan x(2) = [3, 0]ᵀ memberi y(2) = [2, 1]ᵀ, sehingga y₁(t) = 2e<sup>5(t−2)</sup>, y₂(t) = e<sup>2(t−2)</sup>. Latihan: kembalikan ke x(t) dan cek x(2) = [3, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bila P bergantung pada waktu t.</p>
<h4>Keterkaitan</h4><p>Memastikan akurasi MNA di Bab 14 dan 16 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan P alih-alih P⁻¹ saat mengubah x₀ menjadi y₀.</p>
</details>
<details>
<summary><h3>C. Mengembalikan solusi x(t) = Py(t)</h3></summary>
<p><strong>Catatan:</strong> Melatih ekspansi matriks–vektor akhir dan memeriksa hasilnya langsung pada persamaan asli.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguraikan Py(t) ke bentuk skalar x₁(t), …, xₙ(t) tanpa galat tanda.</p>
<h4>Poin bahasan</h4><p>Perkalian kanan kolom P dengan skalar yᵢ(t); verifikasi langsung x′ = Ax.</p>
<h4>Definisi &amp; notasi</h4><p>x(t) = y₁(t)v₁ + … + yₙ(t)vₙ.</p>
<h4>Rumus &amp; prosedur</h4><p>Kalikan setiap vektor eigen vᵢ dengan fungsi skalar yᵢ(t), lalu jumlahkan komponen demi komponen.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan v₁ = [1, 1]ᵀ, v₂ = [1, −2]ᵀ, y₁ = 2e<sup>5t</sup>, y₂ = e<sup>2t</sup>, langsung diperoleh x₁ = 2e<sup>5t</sup> + e<sup>2t</sup> dan x₂ = 2e<sup>5t</sup> − 2e<sup>2t</sup>. Latihan: hitung x(t) untuk v₁ = [1, 0, 1]ᵀ, v₂ = [0, 1, 0]ᵀ, v₃ = [1, 0, −1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Hanya mencakup pemetaan balik linear konstan.</p>
<h4>Keterkaitan</h4><p>Menutup siklus penuh diagonalisasi untuk sistem homogen (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Berhenti pada y(t) sebagai jawaban akhir tanpa mengembalikannya ke peubah asli x(t).</p>
</details>
<details>
<summary><h3>D. Interpretasi geometris sumbu miring pada bidang</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bagaimana sumbu y₁ dan y₂ membentuk sistem koordinat miring di sepanjang garis eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca arah gerak solusi dalam koordinat y sebagai hiperbola atau kurva daya sederhana.</p>
<h4>Poin bahasan</h4><p>Sumbu eigen miring; kurva y₂ = C|y₁|<sup>λ₂/λ₁</sup>; pelengkungan lintasan.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam koordinat eigen (y₁, y₂), eliminasi t antara y₁ = c₁e<sup>λ₁t</sup> dan y₂ = c₂e<sup>λ₂t</sup> memberi kurva aljabar sederhana.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk λ₁, λ₂ > 0 dengan λ₁ > λ₂, saat t → ∞ rasio y₂/y₁ → 0 sehingga kurva mendekati sumbu y₁ (mode lambat dekat asal, mode cepat jauh dari asal).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[4, 1], [2, 3]] (λ₁=5, λ₂=2), y₁ = c₁e<sup>5t</sup> dan y₂ = c₂e<sup>2t</sup> menghasilkan y₁ = C|y₂|<sup>5/2</sup>. Latihan: identifikasi arah singgung lintasan saat t → −∞.</p>
<h4>Batas Cakupan</h4><p>Hanya untuk 2×2 real berbeda; potret fase nonlinier dibahas di Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Memberikan intuisi geometris untuk Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggambar sumbu y₁ dan y₂ selalu tegak lurus padahal matriks A tidak simetris.</p>
</details>
<details>
<summary><h3>E. Efisiensi koordinat baru untuk banyak syarat awal</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan penghematan kerja ketika satu sistem harus diuji dengan banyak data awal x₀ berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggunakan P dan P⁻¹ yang sudah dihitung sekali untuk menyelesaikan serangkaian MNA.</p>
<h4>Poin bahasan</h4><p>Penggunaan ulang P dan P⁻¹; perbandingan biaya komputasi.</p>
<h4>Definisi &amp; notasi</h4><p>P dan P⁻¹ hanya bergantung pada A, bukan pada x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P dan P⁻¹ satu kali; untuk setiap x₀ baru cukup hitung y₀ = P⁻¹x₀ dan x(t) = Pe<sup>Dt</sup>y₀.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [1, 2]], begitu P dan P⁻¹ diketahui, menyelesaikan MNA untuk [1, 0]ᵀ, [0, 1]ᵀ, dan [3, −5]ᵀ masing-masing hanya memerlukan satu perkalian matriks sederhana. Latihan: gunakan P yang sama untuk menghitung respons terhadap x₀ = [2, −2]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak efisien jika hanya ada satu syarat awal pada sistem berukuran 2×2 kecil (metode Bab 4.B lebih cepat).</p>
<h4>Keterkaitan</h4><p>Menyiapkan mentalitas komputasi modern bagi sistem berulang Bab 16–18 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengulangi seluruh proses eliminasi dari awal setiap kali vektor syarat awal berubah.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Bentuk kanonik sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum tiga bentuk kanonik real 2×2 (diagonal, Jordan, rotasi–skala) serta gambaran bentuk blok Jordan n×n.</p>
<details>
<summary><h3>A. Tiga bentuk kanonik real untuk matriks 2×2</h3></summary>
<p><strong>Catatan:</strong> Mengklasifikasikan setiap matriks real 2×2 ke salah satu dari tiga bentuk normal baku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi bentuk kanonik 2×2 mana yang dimiliki suatu matriks A dan menulis solusinya.</p>
<h4>Poin bahasan</h4><p>Diagonal diag(λ₁, λ₂); Jordan [[λ, 1], [0, λ]]; rotasi–skala [[α, β], [−β, α]].</p>
<h4>Definisi &amp; notasi</h4><p>Setiap matriks real 2×2 serupa atas ℝ dengan tepat salah satu dari tiga bentuk kanonik tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Uji Δ = (tr A)² − 4 det A: Δ > 0 → diagonal; Δ < 0 → [[α, β], [−β, α]]; Δ = 0 dan A ≠ λI → [[λ, 1], [0, λ]].</p>
<h4>Contoh &amp; latihan</h4><p>Matriks [[3, 0], [0, −1]] sudah diagonal; [[−2, 1], [0, −2]] sudah Jordan; [[−1, 4], [−4, −1]] sudah rotasi–skala. Latihan: klasifikasikan [[0, 1], [−5, −2]] berdasarkan nilai Δ.</p>
<h4>Batas Cakupan</h4><p>Bukti teorema klasifikasi lengkap untuk n umum berada di aljabar linier lanjut.</p>
<h4>Keterkaitan</h4><p>Menyatukan seluruh kasus 2×2 sebelum pembahasan kasus kembar Bab 8–10 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menganggap matriks dengan Δ = 0 pasti berbentuk [[λ, 1], [0, λ]], padahal A = λI sudah diagonal.</p>
</details>
<details>
<summary><h3>B. Bentuk kanonik real untuk nilai eigen kompleks</h3></summary>
<p><strong>Catatan:</strong> Mengubah pasangan vektor eigen kompleks v = p + iq menjadi matriks transformasi real P = [p | q].</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membentuk P = [p | q] dan memverifikasi P⁻¹AP = [[α, β], [−β, α]].</p>
<h4>Poin bahasan</h4><p>Basis real {p, q}; sifat Ap = αp − βq dan Aq = βp + αq.</p>
<h4>Definisi &amp; notasi</h4><p>Jika A(p + iq) = (α + iβ)(p + iq), penyamaan bagian real dan imajiner memberi Ap = αp − βq dan Aq = βp + αq.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun P = [p | q] (p kolom 1, q kolom 2); maka P⁻¹AP = [[α, β], [−β, α]] (sedangkan urutan P = [q | p] menghasilkan [[α, −β], [β, α]]).</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 2], [−2, −1]] dengan λ = −1 + 2i dan v = [1, i]ᵀ, p = [1, 0]ᵀ, q = [0, 1]ᵀ memberi P = I dan P⁻¹AP = [[−1, 2], [−2, −1]]! (Cocok: Ap = [−1, −2]ᵀ = −p − 2q ⇒ posisi (2,1) adalah −β = −2.) Latihan: susun P = [q | p] untuk A = [[0, 1], [−4, 0]].</p>
<h4>Batas Cakupan</h4><p>Pembahasan detail spiral dan pusat juga dirujuk ke Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Menjembatani Bab 3.D dengan bentuk matriks eksponensial real (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa membalik urutan kolom [q | p] sehingga tanda luar diagonal β tertukar dengan −β.</p>
</details>
<details>
<summary><h3>C. Blok Jordan 2×2 dan 3×3</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan struktur blok Jordan J_k(λ) sebagai bentuk paling sederhana bagi matriks defektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membaca ukuran blok, nilai eigen, dan eksponensial matriks langsung dari blok Jordan.</p>
<h4>Poin bahasan</h4><p>Blok Jordan J_k(λ); superdiagonal 1; partisi ukuran blok.</p>
<h4>Definisi &amp; notasi</h4><p>J₂(λ) = [[λ, 1], [0, λ]], J₃(λ) = [[λ, 1, 0], [0, λ, 1], [0, 0, λ]].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membentuk A = PJP⁻¹, gunakan rantai vektor eigen tergeneralisasi (A − λI)v₁ = 0 dan (A − λI)v₂ = v₁.</p>
<h4>Contoh &amp; latihan</h4><p>Matriks J₃(−1) = [[−1, 1, 0], [0, −1, 1], [0, 0, −1]] memiliki satu nilai eigen λ = −1 bermultiplisitas aljabar 3 dan geometris 1, dengan e<sup>Jt</sup> = e<sup>−t</sup>[[1, t, t²/2], [0, 1, t], [0, 0, 1]]. Latihan: tuliskan e<sup>Jt</sup> untuk diag(J₂(2), [−3]).</p>
<h4>Batas Cakupan</h4><p>Algoritma rantai Jordan penuh untuk n ≥ 4 di luar cakupan buku pengantar.</p>
<h4>Keterkaitan</h4><p>Menjadi landasan formal bagi Bab 9 dan 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Meletakkan angka 1 pada subdiagonal tetapi memakai rumus eksponensial superdiagonal tanpa mentranspos.</p>
</details>
<details>
<summary><h3>D. Kekekalan bentuk kanonik terhadap keserupaan</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bahwa dua matriks serupa A dan B = P⁻¹AP memiliki nilai eigen, jejak, determinan, dan bentuk kanonik yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menguji apakah dua sistem linier setara secara aljabar melalui invarian keserupaan.</p>
<h4>Poin bahasan</h4><p>Invarian keserupaan: polinomial ciri, tr A, det A, m_a, m_g.</p>
<h4>Definisi &amp; notasi</h4><p>B = P⁻¹AP ⇒ det(B − λI) = det(A − λI) dan rank(B − λI) = rank(A − λI).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa polinomial ciri dahulu; jika sama tetapi ada akar kembar, bandingkan m_g(λ) keduanya.</p>
<h4>Contoh &amp; latihan</h4><p>A = [[2, 0], [0, 2]] dan B = [[2, 1], [0, 2]] memiliki polinomial ciri sama (λ−2)², tr sama 4, det sama 4, tetapi TIDAK serupa karena m_g(A) = 2 ≠ m_g(B) = 1. Latihan: uji apakah [[1, 3], [0, 1]] dan [[1, 0], [5, 1]] serupa.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas bentuk rasional Frobenius.</p>
<h4>Keterkaitan</h4><p>Menjelaskan mengapa sistem dalam koordinat asli dan koordinat kanonik memiliki perilaku stabilitas identik (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira tr A, det A, dan polinomial ciri sama otomatis membuktikan dua matriks serupa.</p>
</details>
<details>
<summary><h3>E. Peta memilih bentuk kanonik yang tepat</h3></summary>
<p><strong>Catatan:</strong> Merangkum pohon keputusan praktis memilih metode solusi sistem homogen x′ = Ax.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan rute penyelesaian paling cepat untuk sembarang matriks 2×2 atau 3×3.</p>
<h4>Poin bahasan</h4><p>Pohon keputusan: akar berbeda → diagonal; kompleks → rotasi–skala; kembar m_g = m_a → diagonal; kembar m_g < m_a → Jordan.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap sistem berkoefisien konstan jatuh tepat ke satu cabang pohon keputusan.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung polinomial ciri → periksa apakah semua akar berbeda → bila kembar hitung m_g → susun P sesuai cabang yang cocok.</p>
<h4>Contoh &amp; latihan</h4><p>Diberikan A = [[0, 1], [−4, −4]]: tr = −4, det = 4, Δ = 0, A ≠ −2I ⇒ cabang Jordan 2×2 dengan λ = −2. Latihan: tentukan cabang pohon untuk [[3, 0], [0, 3]], [[2, 5], [−1, −2]], dan [[1, 2], [2, 1]].</p>
<h4>Batas Cakupan</h4><p>Khusus sistem homogen konstan; suku pemaksa ditambahkan di Buku 19.</p>
<h4>Keterkaitan</h4><p>Mengarahkan pembaca memasuki Bab 8, 9, dan 10 secara terstruktur (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Memulai pencarian vektor eigen tergeneralisasi sebelum mengecek apakah m_g sudah sama dengan m_a.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Eigen kembar dengan dua vektor bebas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kasus nilai eigen kembar yang tetap lengkap (tidak defektif) sehingga solusi tidak memuat suku t·e<sup>λt</sup>.</p>
<details>
<summary><h3>A. Ciri matriks bernilai eigen kembar lengkap</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan kondisi tepat kapan akar kembar menghasilkan m_g = m_a vektor eigen bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali matriks 2×2 dan 3×3 yang memiliki akar kembar namun tetap dapat didiagonalisasi.</p>
<h4>Poin bahasan</h4><p>Kasus 2×2: A − λI = 0 ⇔ A = λI; kasus 3×3: rank(A − λI) = 1 untuk m_a = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A berukuran 2×2 dengan akar kembar λ₀, m_g = 2 jika dan hanya jika A = λ₀I.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi A − λ₀I. Jika seluruh entri nol (2×2) atau hanya satu baris bebas (3×3 dengan m_a = 2), maka matriks lengkap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[3, 0, 0], [0, 3, 0], [1, 0, 2]], λ = 3 (m_a = 2) memberi A − 3I = [[0, 0, 0], [0, 0, 0], [1, 0, −1]] ber-rank 1, sehingga m_g = 3 − 1 = 2 (lengkap!). Latihan: cari dua vektor eigen bebas untuk λ = 3 tersebut.</p>
<h4>Batas Cakupan</h4><p>Kasus m_g < m_a dibahas khusus pada Bab 9 dan 10.</p>
<h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 5.E dan mempersiapkan kontras Bab 9 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Memaksa menyertakan suku te<sup>λt</sup> pada matriks 3×3 simetris yang berakar kembar padahal sudah memiliki dua vektor eigen bebas.</p>
</details>
<details>
<summary><h3>B. Menyusun solusi umum tanpa suku polinomial t</h3></summary>
<p><strong>Catatan:</strong> Menulis solusi umum x(t) = (c₁v₁ + c₂v₂)e<sup>λ₀t</sup> (2×2) atau dengan tambahan mode ketiga (3×3).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun basis solusi lengkap bagi matriks akar kembar yang dapat didiagonalisasi.</p>
<h4>Poin bahasan</h4><p>Kombinasi linear dalam satu ruang eigen E<sub>λ₀</sub>; tidak ada suku sekuler t.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap vektor v ∈ E<sub>λ₀</sub> menghasilkan solusi x(t) = ve<sup>λ₀t</sup> tanpa faktor tambahan t.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih dua vektor bebas linear v₁, v₂ ∈ ker(A − λ₀I), tambahkan vektor eigen lain jika n = 3, lalu bentuk Φ(t).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−4, 0], [0, −4]], basisnya e₁, e₂ dan x(t) = [c₁e<sup>−4t</sup>, c₂e<sup>−4t</sup>]ᵀ. Setiap lintasan menuju titik asal mengikuti garis lurus radial (simpul bintang!). Latihan: tulis solusi umum bagi matriks 3×3 pada Subbab A.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas matriks dengan blok Jordan orde ≥ 2.</p>
<h4>Keterkaitan</h4><p>Menunjukkan kontras tajam terhadap Bab 9 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis x(t) = (c₁ + c₂t)e<sup>−4t</sup> untuk A = −4I, padahal itu hanya solusi untuk blok Jordan.</p>
</details>
<details>
<summary><h3>C. Uji kebebasan linear dua vektor di ruang eigen sama</h3></summary>
<p><strong>Catatan:</strong> Memastikan kedua vektor v₁, v₂ yang dipilih dari ruang solusi homogen (A − λ₀I)v = 0 tidak saling berkelipatan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih basis parametrik standar dari dua variabel bebas.</p>
<h4>Poin bahasan</h4><p>Dua variabel bebas s dan t pada reduksi baris; penetapan (s, t) = (1, 0) dan (0, 1).</p>
<h4>Definisi &amp; notasi</h4><p>Dua vektor v₁, v₂ bebas linear bila tidak ada skalar k sehingga v₂ = kv₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah reduksi baris (A − λ₀I), tetapkan variabel bebas pertama = 1, kedua = 0 untuk v₁; balik menjadi 0 dan 1 untuk v₂.</p>
<h4>Contoh &amp; latihan</h4><p>Dari persamaan x₁ − x₃ = 0 (3 variabel x₁, x₂, x₃), variabel bebas x₂ dan x₃ memberi v₁ = [0, 1, 0]ᵀ dan v₂ = [1, 0, 1]ᵀ yang jelas tak sejajar. Latihan: uji kebebasan linear [1, 1, 1]ᵀ dan [2, 2, 2]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Untuk n > 3, cek rank matriks [v₁, …, v_k] = k.</p>
<h4>Keterkaitan</h4><p>Mencegah cacat basis saat menyelesaikan sistem simetris berakar kembar di Bab 18 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Memilih nilai variabel bebas yang berbeda tetapi proporsional seperti (1, 1) dan (2, 2).</p>
</details>
<details>
<summary><h3>D. Geometri simpul bintang (star node)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bentuk potret fase 2×2 saat A = λ₀I dengan λ₀ ≠ 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengenali simpul bintang stabil (λ₀ < 0) dan tak stabil (λ₀ > 0).</p>
<h4>Poin bahasan</h4><p>Simpul bintang (proper node); lintasan lurus ke segala arah.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A = λ₀I, x(t) = e<sup>λ₀t</sup>x₀ selalu sejajar x₀.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa tanda λ₀: negatif → seluruh sinar masuk menuju 0; positif → seluruh sinar keluar dari 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−0,5, 0], [0, −0,5]] dan x(0) = [4, 3]ᵀ, rasio x₂(t)/x₁(t) = 3/4 konstan selamanya saat titik meluncur lurus menuju (0, 0). Latihan: bandingkan dengan perilaku blok Jordan [[−0,5, 1], [0, −0,5]].</p>
<h4>Batas Cakupan</h4><p>Khusus sistem 2×2 real.</p>
<h4>Keterkaitan</h4><p>Memperkaya pemahaman visual Bab 17 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira setiap akar kembar menghasilkan bentuk S melengkung (simpul tak wajar / improper node).</p>
</details>
<details>
<summary><h3>E. Verifikasi ortonormalisasi basis ruang eigen kembar</h3></summary>
<p><strong>Catatan:</strong> Menerapkan Gram–Schmidt bila dua vektor eigen dari ruang eigen sama pada matriks simetris belum tegak lurus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengortonormalkan {v₁, v₂} menjadi {q₁, q₂} sehingga QᵀQ = I.</p>
<h4>Poin bahasan</h4><p>Proyeksi Gram–Schmidt: w₂ = v₂ − ((v₂ᵀq₁)/(q₁ᵀq₁))q₁.</p>
<h4>Definisi &amp; notasi</h4><p>Pada matriks simetris, vektor eigen dari nilai eigen berbeda otomatis ortogonal, tetapi dari nilai eigen kembar yang sama harus diortogonalisasi bila perlu.</p>
<h4>Rumus &amp; prosedur</h4><p>Normalisasi v₁ → q₁; proyeksikan dan kurangi v₂ terhadap q₁; normalisasi hasilnya menjadi q₂.</p>
<h4>Contoh &amp; latihan</h4><p>Pada v₁ = [1, 0, 1]ᵀ dan v₂ = [1, 1, 0]ᵀ di ruang eigen yang sama, q₁ = (1/√2)[1, 0, 1]ᵀ, proyeksi memberi w₂ = [½, 1, −½]ᵀ, dan q₂ = (1/√6)[1, 2, −1]ᵀ dengan q₁ᵀq₂ = 0. Latihan: verifikasi q₁ dan q₂ tetap berada di span{v₁, v₂}.</p>
<h4>Batas Cakupan</h4><p>Hanya diperlukan saat menyusun basis ortonormal Q pada matriks simetris berakar kembar.</p>
<h4>Keterkaitan</h4><p>Langsung dipakai pada Bab 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira sifat ortogonal otomatis berlaku di antara dua vektor yang berasal dari nilai eigen kembar yang sama.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Eigen kembar dengan satu vektor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani matriks defektif 2×2 dan 3×3 (m_g = 1 < m_a) melalui rantai vektor eigen tergeneralisasi.</p>
<details>
<summary><h3>A. Mendiagnosis matriks defektif (m_g = 1)</h3></summary>
<p><strong>Catatan:</strong> Memastikan sebuah matriks berakar kembar benar-benar kekurangan vektor eigen bebas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi rank(A − λ₀I) = n − 1 dan memastikan hanya ada satu arah eigen.</p>
<h4>Poin bahasan</h4><p>Matriks defektif; rank nol; ruang eigen satu dimensi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk matriks 2×2 dengan akar kembar λ₀ dan A ≠ λ₀I, pasti berlaku m_g = 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung A − λ₀I; pastikan tidak seluruhnya nol (2×2) atau ber-rank 2 (3×3), lalu temukan satu vektor eigen v₁.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [−1, 4]], tr = 6, det = 9 ⇒ λ = 3 (kembar 2). A − 3I = [[−1, 1], [−1, 1]] ≠ 0 ber-rank 1 ⇒ defektif dengan satu vektor eigen v₁ = [1, 1]ᵀ. Latihan: diagnosis A = [[1, −1], [1, 3]].</p>
<h4>Batas Cakupan</h4><p>Kasus 3×3 dengan m_a = 3, m_g = 2 (satu blok 2×2 dan satu blok 1×1) disinggung di Bab 10.</p>
<h4>Keterkaitan</h4><p>Melengkapi Bab 5.E dan kontras Bab 8 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Berhenti pada satu solusi v₁e<sup>λ₀t</sup> tanpa mencari solusi kedua yang bebas linear.</p>
</details>
<details>
<summary><h3>B. Menurunkan sistem (A − λ₀I)v₂ = v₁</h3></summary>
<p><strong>Catatan:</strong> Menurunkan bentuk solusi kedua x⁽²⁾(t) = (v₁t + v₂)e<sup>λ₀t</sup> dari substitusi langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan dua syarat: (A − λ₀I)v₁ = 0 dan (A − λ₀I)v₂ = v₁.</p>
<h4>Poin bahasan</h4><p>Vektor eigen tergeneralisasi v₂; substitusi x⁽²⁾(t) = v₁te<sup>λ₀t</sup> + v₂e<sup>λ₀t</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Turunan x⁽²⁾′ = [v₁ + λ₀(v₁t + v₂)]e<sup>λ₀t</sup> harus sama dengan A(v₁t + v₂)e<sup>λ₀t</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Samakan koefisien te<sup>λ₀t</sup> → (A − λ₀I)v₁ = 0. Samakan koefisien e<sup>λ₀t</sup> → (A − λ₀I)v₂ = v₁.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [−1, 4]] (λ₀ = 3, v₁ = [1, 1]ᵀ), selesaikan [[−1, 1], [−1, 1]]v₂ = [1, 1]ᵀ ⇒ −v₂₁ + v₂₂ = 1. Pilih v₂₁ = 0 ⇒ v₂ = [0, 1]ᵀ! Latihan: selesaikan v₂ untuk A = [[1, −1], [1, 3]].</p>
<h4>Batas Cakupan</h4><p>Harus menggunakan v₁ yang sama di ruas kanan; bila v₁ dikali konstanta k, v₂ juga ikut terskala k.</p>
<h4>Keterkaitan</h4><p>Menjadi fondasi Bab 10 dan konstruksi matriks Jordan (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis (A − λ₀I)v₂ = 0 alih-alih (A − λ₀I)v₂ = v₁ sehingga hanya mendapat kelipatan v₁.</p>
</details>
<details>
<summary><h3>C. Alternatif cepat: mulai dari (A − λ₀I)²v₂ = 0</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahwa setiap vektor v₂ ∉ ker(A − λ₀I) pada 2×2 memenuhi (A − λ₀I)²v₂ = 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih v₂ sederhana terlebih dahulu lalu menghitung v₁ = (A − λ₀I)v₂.</p>
<h4>Poin bahasan</h4><p>Matriks nilpoten (A − λ₀I)² = 0 (Teorema Cayley–Hamilton 2×2).</p>
<h4>Definisi &amp; notasi</h4><p>Pada matriks 2×2 defektif berakar kembar λ₀, selalu berlaku (A − λ₀I)² = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih sebarang vektor sederhana v₂ yang bukan vektor eigen (mis. [1, 0]ᵀ atau [0, 1]ᵀ), lalu langsung hitung v₁ = (A − λ₀I)v₂!</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [−1, 4]] (A − 3I = [[−1, 1], [−1, 1]]), pilih v₂ = [0, 1]ᵀ ⇒ v₁ = (A − 3I)[0, 1]ᵀ = [1, 1]ᵀ — tepat sama dalam satu perkalian! Latihan: gunakan trik ini dengan v₂ = [1, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Khusus 2×2 (atau blok nilpoten berindeks 2); untuk 3×3 periksa (A − λ₀I)²v₂ = 0 dahulu.</p>
<h4>Keterkaitan</h4><p>Mempercepat perhitungan latihan Bab 15 dan 12 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Memilih v₂ yang ternyata adalah vektor eigen sehingga v₁ = (A − λ₀I)v₂ menghasilkan vektor nol.</p>
</details>
<details>
<summary><h3>D. Verifikasi Wronskian pasangan (v₁, v₂)</h3></summary>
<p><strong>Catatan:</strong> Membuktikan bahwa vektor eigen v₁ dan vektor tergeneralisasi v₂ selalu bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa det[v₁, v₂] ≠ 0 dan W(t) = det[v₁, v₂]e<sup>2λ₀t</sup>.</p>
<h4>Poin bahasan</h4><p>Kebebasan linear rantai Jordan; pengecekan Abel.</p>
<h4>Definisi &amp; notasi</h4><p>Jika v₂ ≠ 0 dan (A − λ₀I)v₂ = v₁ ≠ 0, maka v₁ dan v₂ tidak mungkin sejajar.</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi Φ(t) = [v₁e<sup>λ₀t</sup> | (v₁t + v₂)e<sup>λ₀t</sup>] pada t = 0: Φ(0) = [v₁ | v₂]. Cek det[v₁ | v₂] ≠ 0.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [−1, 4]] dengan v₁ = [1, 1]ᵀ, v₂ = [0, 1]ᵀ, W(0) = det[[1, 0], [1, 1]] = 1 ≠ 0, sehingga W(t) = e<sup>6t</sup> (cocok dengan tr A = 6!). Latihan: verifikasi W(t) bagi hasil latihan Subbab B.</p>
<h4>Batas Cakupan</h4><p>Khusus solusi homogen defektif 2×2.</p>
<h4>Keterkaitan</h4><p>Memanfaatkan langsung Teorema Abel Buku 17 Bab 7 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Melewatkan pengecekan bahwa suku t hanya menempel pada v₁ (bukan pada v₂).</p>
</details>
<details>
<summary><h3>E. Geometri simpul tak wajar (improper node)</h3></summary>
<p><strong>Catatan:</strong> Menjelaskan bentuk lintasan melengkung yang seluruhnya bersinggungan dengan satu garis eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan simpul tak wajar dari simpul bintang dan spiral.</p>
<h4>Poin bahasan</h4><p>Simpul tak wajar; satu garis singgung v₁ saat t → ±∞.</p>
<h4>Definisi &amp; notasi</h4><p>Karena suku v₁t mendominasi v₂ saat |t| besar, seluruh lintasan mendekati arah ±v₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan tanda λ₀ (stabil bila < 0, tak stabil bila > 0) dan gambar garis v₁ sebagai sumbu singgung.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [−1, 4]] (λ₀ = 3 > 0), seluruh lintasan menjauhi titik asal sambil semakin sejajar garis y = x. Latihan: deskripsikan perilaku t → ∞ bagi A = [[−3, 1], [0, −3]].</p>
<h4>Batas Cakupan</h4><p>Klasifikasi bidang fase nonlinier dibahas pada Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Menyiapkan intuisi visual Bab 17 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menggambar dua sumbu eigen terpisah untuk matriks defektif 2×2.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Solusi berbentuk polinom kali eksponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan rantai vektor eigen tergeneralisasi hingga panjang 3 untuk membangun suku (v₁t²/2 + v₂t + v₃)e<sup>λ₀t</sup>.</p>
<details>
<summary><h3>A. Bentuk umum solusi rantai berpanjang k</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan pola faktorial 1/j! pada koefisien polinomial waktu t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menuliskan k solusi bebas linear dari satu rantai Jordan {v₁, …, v_k}.</p>
<h4>Poin bahasan</h4><p>Rantai Jordan (A − λ₀I)v₁ = 0, (A − λ₀I)vⱼ = vⱼ₋₁; faktor tʲ/j!.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk j = 1, …, k berlaku x⁽ʲ⁾(t) = e<sup>λ₀t</sup>[vⱼ + tvⱼ₋₁ + (t²/2!)vⱼ₋₂ + … + (tʲ⁻¹/(j−1)!)v₁].</p>
<h4>Rumus &amp; prosedur</h4><p>Tulis rantai mulai dari v₁ (vektor eigen) lalu turun menuju v_k. Substitusi selalu menghasilkan x⁽ʲ⁾′ = Ax⁽ʲ⁾.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk k = 3: x⁽¹⁾ = e<sup>λt</sup>v₁, x⁽²⁾ = e<sup>λt</sup>(tv₁ + v₂), x⁽³⁾ = e<sup>λt</sup>(½t²v₁ + tv₂ + v₃). Latihan: verifikasi x⁽³⁾′ = Ax⁽³⁾ secara langsung.</p>
<h4>Batas Cakupan</h4><p>Rantai berpanjang k ≥ 4 mengikuti pola serupa namun jarang muncul pada perhitungan manual.</p>
<h4>Keterkaitan</h4><p>Memperluas hasil Bab 9.B ke orde tiga (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi suku t² dengan 2! sehingga koefisien turunan menghasilkan 2tv₁ alih-alih tv₁.</p>
</details>
<details>
<summary><h3>B. Membangun rantai panjang 3 pada sistem 3×3</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan (A − λ₀I)v₁ = 0, (A − λ₀I)v₂ = v₁, (A − λ₀I)v₃ = v₂ secara berurutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung tiga vektor rantai Jordan untuk matriks 3×3 dengan m_a = 3, m_g = 1.</p>
<h4>Poin bahasan</h4><p>Metode maju (v₁ → v₂ → v₃) vs metode mundur (pilih v₃ sehingga N²v₃ ≠ 0, lalu v₂ = Nv₃, v₁ = Nv₂).</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan N = A − λ₀I dengan N³ = 0 dan N² ≠ 0. Pilih v₃ sehingga N²v₃ ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Metode mundur jauh lebih cepat: pilih v₃ sederhana (mis. e₃), hitung v₂ = Nv₃, lalu v₁ = Nv₂. Cek v₁ ≠ 0 dan Nv₁ = 0.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1, 0], [0, 2, 1], [0, 0, 2]], N = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]. Pilih v₃ = [0, 0, 1]ᵀ ⇒ v₂ = Nv₃ = [0, 1, 0]ᵀ ⇒ v₁ = Nv₂ = [1, 0, 0]ᵀ. Latihan: gunakan metode mundur untuk A = [[−1, 2, 0], [0, −1, 3], [0, 0, −1]].</p>
<h4>Batas Cakupan</h4><p>Hanya berlaku jika N³ = 0 dan N² ≠ 0.</p>
<h4>Keterkaitan</h4><p>Memberikan prosedur komputasi paling ringkas untuk Bab 15 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Memilih v₃ di dalam ker(N²) sehingga v₁ = N²v₃ = 0.</p>
</details>
<details>
<summary><h3>C. Kasus 3×3 campuran: m_a = 3 dan m_g = 2</h3></summary>
<p><strong>Catatan:</strong> Menangani kasus satu blok Jordan 2×2 berdampingan dengan satu blok 1×1 pada nilai eigen yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memilih v₁ di dalam im(A − λ₀I) agar persamaan (A − λ₀I)v₂ = v₁ tetap konsisten.</p>
<h4>Poin bahasan</h4><p>Syarat konsistensi v₁ ∈ im(N) ∩ ker(N); satu vektor eigen bebas lain v₃ ∈ ker(N).</p>
<h4>Definisi &amp; notasi</h4><p>Ketika rank(N) = 1 dan m_a = 3, N² = 0 sehingga setiap kolom tak nol N dapat dipakai sebagai v₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih v₂ ∉ ker(N), hitung v₁ = Nv₂ (dijamin ∈ im(N) ∩ ker(N)!), lalu cari satu vektor eigen bebas lain v₃ ∈ ker(N) yang tidak sejajar v₁.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[3, 1, 0], [0, 3, 0], [0, 0, 3]], N = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]. Pilih v₂ = [0, 1, 0]ᵀ ⇒ v₁ = [1, 0, 0]ᵀ; vektor eigen kedua bebas adalah v₃ = [0, 0, 1]ᵀ. Latihan: susun solusi umum lengkapnya.</p>
<h4>Batas Cakupan</h4><p>Jangan menggabungkan blok 2×2 dan 1×1 menjadi rantai panjang 3.</p>
<h4>Keterkaitan</h4><p>Menutup seluruh kasus 3×3 berakar kembar (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Memilih v₁ = [0, 0, 1]ᵀ secara acak lalu bingung karena (A − λ₀I)v₂ = v₁ tidak punya solusi.</p>
</details>
<details>
<summary><h3>D. Menentukan konstanta MNA pada solusi polinom–eksponen</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi solusi umum pada t₀ = 0 atau t₀ ≠ 0 dengan rapi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA sistem defektif tanpa tersandung suku t yang bernilai 0 di t = 0.</p>
<h4>Poin bahasan</h4><p>Evaluasi x(0) = c₁v₁ + c₂v₂ + c₃v₃; pergeseran waktu t − t₀.</p>
<h4>Definisi &amp; notasi</h4><p>Pada t₀ = 0 semua suku t dan t² hilang sehingga x(0) = Pc dengan P = [v₁ | v₂ | v₃].</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk t₀ ≠ 0, ganti seluruh t menjadi τ = t − t₀ sejak awal sehingga x(t₀) = c₁v₁ + c₂v₂ + c₃v₃ tetap berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Pada blok A = [[2, 1], [0, 2]] dengan x(0) = [5, 3]ᵀ: v₁ = [1, 0]ᵀ, v₂ = [0, 1]ᵀ ⇒ c₁ = 5, c₂ = 3, sehingga x(t) = e<sup>2t</sup>[(5 + 3t), 3]ᵀ. Latihan: selesaikan MNA x(1) = [5, 3]ᵀ untuk sistem yang sama.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem konstan.</p>
<h4>Keterkaitan</h4><p>Menerapkan rumus MNA Buku 17 Bab 8 ke sistem defektif (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengganti t dengan 0 sebelum menulis turunan pada cek x′ = Ax.</p>
</details>
<details>
<summary><h3>E. Perilaku jangka panjang suku tᵏe<sup>λt</sup></h3></summary>
<p><strong>Catatan:</strong> Menjelaskan dominasi eksponensial terhadap polinomial saat λ < 0 dan penguatan transien awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membuktikan lim<sub>t→∞</sub> tᵏe<sup>λt</sup> = 0 untuk setiap λ < 0 dan memprediksi lonjakan sesaat.</p>
<h4>Poin bahasan</h4><p>Aturan L'Hôpital; puncak sementara (overshoot); stabilitas asimtotik.</p>
<h4>Definisi &amp; notasi</h4><p>Fungsi eksponensial meluruh selalu mengalahkan polinomial berderajat berhingga mana pun saat t → ∞.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menilai waktu puncak suku te<sup>−αt</sup>, turunkan terhadap t: d/dt(te<sup>−αt</sup>) = (1 − αt)e<sup>−αt</sup> = 0 ⇒ t* = 1/α.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x₁(t) = (1 + 3t)e<sup>−t</sup>, nilai awal x₁(0) = 1 naik terlebih dahulu mencapai puncak di t = 2/3 sebesar 3e<sup>−2/3</sup> ≈ 1,54 sebelum meluruh ke 0. Latihan: hitung waktu puncak bagi x(t) = (2 + 5t)e<sup>−2t</sup>.</p>
<h4>Batas Cakupan</h4><p>Jika λ = 0, suku polinomial tᵏ membuat solusi tumbuh tak terbatas (tidak stabil!).</p>
<h4>Keterkaitan</h4><p>Menjadi catatan penting bagi Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan matriks defektif dengan λ < 0 bersifat tidak stabil hanya karena muncul faktor t.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Menyusun matriks fundamental dari eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara menyatukan seluruh solusi eigen dan tergeneralisasi menjadi Φ(t) dan e<sup>At</sup>.</p>
<details>
<summary><h3>A. Matriks fundamental Φ(t) untuk eigen berbeda dan kompleks</h3></summary>
<p><strong>Catatan:</strong> Mengemas kolom solusi real ke dalam satu matriks persegi Φ(t).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menulis Φ(t) untuk kasus real berbeda maupun kompleks konjugat.</p>
<h4>Poin bahasan</h4><p>Kolom vᵢe<sup>λᵢt</sup>; kolom real Re/Im untuk λ kompleks.</p>
<h4>Definisi &amp; notasi</h4><p>Φ(t) = [x⁽¹⁾(t) | … | x⁽ⁿ⁾(t)] memenuhi Φ′ = AΦ dan det Φ(0) ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun kolom satu per satu, lalu uji Φ(0) memiliki determinan tak nol.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−1, 2], [−2, −1]], Φ(t) = e<sup>−t</sup>[[cos 2t, sin 2t], [−sin 2t, cos 2t]] dengan det Φ(0) = 1. Latihan: susun Φ(t) untuk A = [[4, 1], [2, 3]].</p>
<h4>Batas Cakupan</h4><p>Normalisasi Φ(0) = I dibahas pada Subbab C.</p>
<h4>Keterkaitan</h4><p>Menyambung langsung ke Buku 17 Bab 5 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menyimpan kolom kompleks i langsung ke Φ(t) padahal soal meminta solusi real.</p>
</details>
<details>
<summary><h3>B. Matriks fundamental Φ(t) untuk eigen kembar</h3></summary>
<p><strong>Catatan:</strong> Menyusun Φ(t) dari basis ruang eigen lengkap maupun rantai tergeneralisasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa kecocokan det Φ(t) terhadap rumus Abel untuk kasus akar kembar.</p>
<h4>Poin bahasan</h4><p>Kolom rantai Jordan; determinan W(t) = det P·e<sup>nλ₀t</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>P = [v₁ | v₂ | … | vₙ] tepat sama dengan Φ(0).</p>
<h4>Rumus &amp; prosedur</h4><p>Evaluasi Φ(0) dan bandingkan det Φ(t) terhadap det(P)·e<sup>tr(A)t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[2, 1], [−1, 4]], Φ(t) = e<sup>3t</sup>[[1, t], [1, t+1]]. Determinannya e<sup>6t</sup>(t+1−t) = e<sup>6t</sup>, cocok dengan tr A = 6. Latihan: susun Φ(t) bagi blok Jordan 3×3 di Bab 10.B.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup variasi parameter tak homogen (Buku 19).</p>
<h4>Keterkaitan</h4><p>Menjadi input langsung invers Φ⁻¹(t) pada Buku 19 Bab 3 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Melupakan faktor e<sup>λ₀t</sup> pada salah satu kolom Φ(t).</p>
</details>
<details>
<summary><h3>C. Mengonversi Φ(t) menjadi e<sup>At</sup> = Φ(t)Φ(0)⁻¹</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan normalisasi di t = 0 untuk mendapatkan eksponensial matriks universal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung e<sup>At</sup> bagi matriks diagonalizable maupun defektif menggunakan Φ(t)Φ(0)⁻¹.</p>
<h4>Poin bahasan</h4><p>Normalisasi Φ(0)⁻¹; sifat e<sup>At</sup> = P e<sup>Jt</sup> P⁻¹.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk setiap matriks fundamental Φ(t) dari x′ = Ax, berlaku e<sup>At</sup> = Φ(t)Φ(0)⁻¹.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Φ(0)⁻¹, kalikan di kanan Φ(t), lalu cek e<sup>A·0</sup> = I dan (e<sup>At</sup>)′|₀ = A.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [−1, 4]], Φ(0) = [[1, 0], [1, 1]], Φ(0)⁻¹ = [[1, 0], [−1, 1]], sehingga e<sup>At</sup> = e<sup>3t</sup>[[1−t, t], [−t, 1+t]]. Cek turunan di 0: [[2, 1], [−1, 4]] = A! Latihan: hitung e<sup>At</sup> untuk A = [[1, −1], [1, 3]].</p>
<h4>Batas Cakupan</h4><p>Untuk ukuran besar gunakan metode komputasi numerik Padé.</p>
<h4>Keterkaitan</h4><p>Menjadi jembatan utama menuju Buku 19 Bab 8–10 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengalikan Φ(0)⁻¹ dari kiri alih-alih kanan.</p>
</details>
<details>
<summary><h3>D. Perhitungan e<sup>At</sup> menggunakan Teorema Putzer 2×2</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan rumus alternatif tertutup e<sup>At</sup> = r₁(t)I + r₂(t)(A − λ₁I) tanpa perlu mencari vektor eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menerapkan algoritma Putzer untuk matriks 2×2 dengan akar berbeda maupun kembar.</p>
<h4>Poin bahasan</h4><p>Polinomial minimal / Cayley–Hamilton; fungsi skalar r₁(t) = e<sup>λ₁t</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A berukuran 2×2: jika λ₁ = λ₂, maka e<sup>At</sup> = e<sup>λ₁t</sup>[I + t(A − λ₁I)]. Jika λ₁ ≠ λ₂, e<sup>At</sup> = e<sup>λ₁t</sup>I + [(e<sup>λ₂t</sup> − e<sup>λ₁t</sup>)/(λ₂ − λ₁)](A − λ₁I).</p>
<h4>Rumus &amp; prosedur</h4><p>Cukup hitung nilai eigen λ₁, λ₂; tidak perlu memecahkan (A − λI)v = 0 sama sekali!</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[2, 1], [−1, 4]] (λ₁ = λ₂ = 3), langsung diperoleh e<sup>At</sup> = e<sup>3t</sup>(I + t[[−1, 1], [−1, 1]]) = e<sup>3t</sup>[[1−t, t], [−t, 1+t]] — tepat sama dengan Subbab C! Latihan: gunakan Putzer untuk A = [[4, 1], [2, 3]].</p>
<h4>Batas Cakupan</h4><p>Paling praktis untuk ukuran 2×2 (di Buku 19 dibahas kembali sebagai alat variasi parameter).</p>
<h4>Keterkaitan</h4><p>Menyediakan metode cek silang independen terhadap Bab 5.D dan Bab 11.C (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi (e<sup>λ₂t</sup> − e<sup>λ₁t</sup>) dengan (λ₂ − λ₁) pada kasus λ₁ ≠ λ₂.</p>
</details>
<details>
<summary><h3>E. Checklist kualitas matriks fundamental Φ(t)</h3></summary>
<p><strong>Catatan:</strong> Menetapkan empat syarat wajib sebelum Φ(t) diteruskan ke tahap aplikasi atau Buku 19.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi kelayakan Φ(t) secara menyeluruh.</p>
<h4>Poin bahasan</h4><p>Empat cek: ukuran n×n, Φ′ = AΦ, W(t) sesuai Abel, dan realitas entri (bila A real).</p>
<h4>Definisi &amp; notasi</h4><p>Φ(t) siap digunakan untuk MNA dan variasi parameter hanya jika keempat cek lolos.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan uji turunan entri-demi-entri dan uji determinan pada t = 0 sebelum menutup perhitungan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada e<sup>At</sup> = e<sup>3t</sup>[[1−t, t], [−t, 1+t]] (Subbab C): ukuran 2×2, e<sup>0</sup> = I, turunan di 0 = A, det = e<sup>6t</sup>(1 − t² + t²) = e<sup>6t</sup> = e<sup>tr(A)t</sup>. Latihan: jalankan checklist pada hasil latihan Subbab C.</p>
<h4>Batas Cakupan</h4><p>Berlaku pada seluruh sistem homogen linier konstan.</p>
<h4>Keterkaitan</h4><p>Menutup blok konstruksi sebelum masuk ke tabel referensi Bab 12 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek Φ(0) = I tanpa memverifikasi Φ′(0) = A.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Tabel eigen dan bentuk solusi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan referensi ringkas pemetaan jenis nilai eigen ke bentuk solusi, matriks kanonik, dan geometri bidang fase.</p>
<details>
<summary><h3>A. Ringkasan kasus real berbeda</h3></summary>
<p><strong>Catatan:</strong> Merangkum pola solusi dan geometri untuk λ₁ ≠ λ₂ real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu melihat cepat perbedaan simpul stabil, tak stabil, dan pelana.</p>
<h4>Poin bahasan</h4><p>Tanda λ₁, λ₂; arah dominan; bentuk solusi Σ cᵢvᵢe<sup>λᵢt</sup>.</p>
<h4>Definisi &amp; notasi</h4><p>Δ > 0 pada persamaan ciri 2×2 menjamin dua akar real berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tanda λ₁, λ₂ untuk menentukan stabilitas dan garis v₁, v₂ untuk kerangka grafik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh acuan: λ = −2, −5 (simpul stabil); λ = 2, 5 (simpul tak stabil); λ = −2, 3 (pelana). Latihan: isi baris tabel untuk A = [[0, 1], [6, −1]].</p>
<h4>Batas Cakupan</h4><p>Khusus 2×2 real; prinsip yang sama berlaku pada n ≥ 3 untuk setiap pasangan mode.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 4 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menukar tanda kestabilan ketika kedua akar negatif dianggap tak stabil.</p>
</details>
<details>
<summary><h3>B. Ringkasan kasus kompleks konjugat</h3></summary>
<p><strong>Catatan:</strong> Merangkum pola osilasi harmonik dan spiral berdasarkan tanda α = Re(λ).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan arah spiral (stabil/pusat/tak stabil) dan frekuensi sudut β.</p>
<h4>Poin bahasan</h4><p>Bagian real α; frekuensi sudut β = |Im(λ)|; periode T = 2π/β.</p>
<h4>Definisi &amp; notasi</h4><p>α < 0 → spiral stabil; α = 0 → pusat (center); α > 0 → spiral tak stabil.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan arah putar (searah vs berlawanan jarum jam) dari satu vektor kecepatan Ax(p) di titik uji, misalnya p = [1, 0]ᵀ.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 2], [−2, −1]], α = −1 < 0, β = 2, T = π. Pada p = [1, 0]ᵀ, Ap = [−1, −2]ᵀ mengarah ke kuadran IV (putaran searah jarum jam masuk ke asal). Latihan: isi tabel untuk A = [[0, −3], [3, 0]].</p>
<h4>Batas Cakupan</h4><p>Arah putar ditentukan dari satu titik uji, bukan hanya dari tanda α.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 3.D dan 7.B (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyamakan frekuensi osilasi dengan |λ| = √(α² + β²) alih-alih β = |Im(λ)|.</p>
</details>
<details>
<summary><h3>C. Ringkasan kasus kembar lengkap vs defektif</h3></summary>
<p><strong>Catatan:</strong> Menyandingkan langsung dua cabang nilai eigen kembar agar tidak tertukar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan tabel simpul bintang (m_g = m_a) dan simpul tak wajar (m_g < m_a).</p>
<h4>Poin bahasan</h4><p>Multiplisitas geometris m_g; kemunculan faktor t.</p>
<h4>Definisi &amp; notasi</h4><p>m_g = 2 → A = λ₀I (tanpa t); m_g = 1 → blok Jordan (memuat t).</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa apakah A − λ₀I = 0 sebelum memilih baris tabel.</p>
<h4>Contoh &amp; latihan</h4><p>A = [[−3, 0], [0, −3]] → simpul bintang stabil; B = [[−3, 1], [0, −3]] → simpul tak wajar stabil. Latihan: tentukan baris tabel bagi [[2, 0], [0, 2]] dan [[2, 0], [−1, 2]].</p>
<h4>Batas Cakupan</h4><p>Khusus blok 2×2; blok 3×3 dilihat pada Bab 10.B–C.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 8 dan 9 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mencampuradukkan syarat kembar lengkap dan defektif pada satu baris.</p>
</details>
<details>
<summary><h3>D. Ringkasan kasus nilai eigen nol (det A = 0)</h3></summary>
<p><strong>Catatan:</strong> Menangani kasus khusus saat salah satu atau lebih nilai eigen bernilai 0.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi garis titik setimbang saat λ = 0 dan perilaku solusi lain menuju garis tersebut.</p>
<h4>Poin bahasan</h4><p>Kernel ker(A) sebagai garis keseimbangan; tidak stabil asimtotik.</p>
<h4>Definisi &amp; notasi</h4><p>Jika det A = 0, terdapat himpunan titik setimbang non-terisolasi berupa ruang nol ker(A).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk 2×2 dengan λ₁ = 0, λ₂ ≠ 0: x(t) = c₁v₁ + c₂v₂e<sup>λ₂t</sup>. Semua lintasan bergerak sejajar v₂ menuju/menjauhi garis span{v₁}.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−1, 1], [1, −1]], λ₁ = 0 (v₁ = [1, 1]ᵀ) dan λ₂ = −2 (v₂ = [1, −1]ᵀ). Solusi x(t) = c₁[1, 1]ᵀ + c₂[1, −1]ᵀe<sup>−2t</sup> mendekati garis y = x secara sejajar y = −x. Latihan: deskripsikan solusi bagi [[2, 4], [1, 2]].</p>
<h4>Batas Cakupan</h4><p>Kasus λ₁ = λ₂ = 0 (nilpoten penuh [[0, 1], [0, 0]]) menghasilkan gerak linear x(t) = [c₁ + c₂t, c₂]ᵀ.</p>
<h4>Keterkaitan</h4><p>Menyiapkan analisis sistem tertutup berkolom nol pada Bab 16 dan 18 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira det A = 0 berarti sistem tidak memiliki solusi PDB, padahal justru memiliki tak hingga banyak titik setimbang.</p>
</details>
<details>
<summary><h3>E. Peta cepat bidang jejak–determinan (T–D)</h3></summary>
<p><strong>Catatan:</strong> Menyajikan satu diagram konseptual parameter T = tr A dan D = det A dengan parabola pemisah T² = 4D.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan setiap matriks real 2×2 hanya dari lokasi titik (T, D).</p>
<h4>Poin bahasan</h4><p>Parabola D = T²/4; sumbu D < 0 (pelana); kuadran II (stabil).</p>
<h4>Definisi &amp; notasi</h4><p>T = λ₁ + λ₂ dan D = λ₁λ₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Plot titik (T, D): D < 0 → pelana; D > T²/4 → spiral/pusat; 0 < D < T²/4 → simpul; D = T²/4 → kembar.</p>
<h4>Contoh &amp; latihan</h4><p>Matriks A = [[−3, 1], [0, −2]] memiliki T = −5, D = 6, T²/4 = 6,25. Karena 0 < 6 < 6,25 dan T < 0 → simpul stabil! Latihan: klasifikasikan (T, D) untuk [[−1, 2], [−2, −1]] dan [[2, 1], [1, 2]].</p>
<h4>Batas Cakupan</h4><p>Khusus sistem 2×2 berkoefisien real.</p>
<h4>Keterkaitan</h4><p>Rujukan visual utama sebelum masuk ke Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi T² dengan 4 saat membandingkan dengan D.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kesalahan umum metode eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendiagnosis jebakan klasik saat menghitung nilai eigen, vektor eigen, diagonalisasi, dan rantai Jordan.</p>
<details>
<summary><h3>A. Salah tanda saat menyusun (A − λI) atau polinomial ciri</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kesalahan aritmatika paling umum pada langkah pertama metode eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mendeteksi segera kesalahan tanda sebelum berlanjut ke vektor eigen.</p>
<h4>Poin bahasan</h4><p>Cek tr A = Σλᵢ; cek det A = Πλᵢ.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap perubahan tanda pada tr A otomatis membalik seluruh tanda λᵢ.</p>
<h4>Rumus &amp; prosedur</h4><p>Biasakan menulis det(A − λI) = λ² − (tr A)λ + det A untuk 2×2 dan cek kembali jumlah serta hasil kali akar.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[−2, 3], [1, 0]], T = −2 dan D = −3 ⇒ λ² + 2λ − 3 = 0 ⇒ λ = −3, 1. Salah tulis menjadi λ² − 2λ − 3 memberi λ = 3, −1 (jumlah 2 ≠ −2!). Latihan: deteksi kesalahan pada polinomial ciri λ² − 5λ − 6 untuk [[2, 1], [4, 3]].</p>
<h4>Batas Cakupan</h4><p>Fokus pada pencegahan kesalahan aljabar.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 2.E (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menghitung akar dengan rumus kuadrat tanpa mengecek kembali terhadap T dan D.</p>
</details>
<details>
<summary><h3>B. Menukar pasangan nilai eigen dan vektor eigen</h3></summary>
<p><strong>Catatan:</strong> Menunjukkan bahaya memasangkan λ₁ dengan v₂ dan λ₂ dengan v₁.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencegah kesalahan pasangan dengan menulis tabel (λᵢ, vᵢ) eksplisit dan mengecek Avᵢ = λᵢvᵢ.</p>
<h4>Poin bahasan</h4><p>Uji langsung Avᵢ = λᵢvᵢ; keselarasan kolom P dan diagonal D.</p>
<h4>Definisi &amp; notasi</h4><p>Satu vektor eigen vᵢ hanya sah dipasangkan dengan λᵢ tempat ia diturunkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu tulis Avᵢ dan bandingkan dengan λᵢvᵢ secara langsung sebelum menulis solusi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Jika P = [v₁, v₂] dan D = diag(λ₂, λ₁), maka PD ≠ AP meskipun semua angka benar! Latihan: perbaiki solusi x = c₁[1, −2]ᵀe<sup>5t</sup> + c₂[1, 1]ᵀe<sup>2t</sup> untuk A = [[4, 1], [2, 3]].</p>
<h4>Batas Cakupan</h4><p>Berlaku untuk seluruh ukuran matriks n×n.</p>
<h4>Keterkaitan</h4><p>Mencegah cacat fatal pada Bab 4 dan 5 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menyusun ulang urutan λ agar menaik tanpa ikut menukar urutan kolom vektor eigen.</p>
</details>
<details>
<summary><h3>C. Menganggap matriks kembar tak bisa punya dua vektor bebas</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi kekeliruan umum yang menyamaratakan semua akar kembar menjadi kasus defektif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membedakan kasus m_g = m_a dari m_g < m_a sebelum menulis rumus solusi.</p>
<h4>Poin bahasan</h4><p>Pemeriksaan rank(A − λ₀I).</p>
<h4>Definisi &amp; notasi</h4><p>Suku t hanya muncul jika ukuran blok Jordan ≥ 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu hitung dimensi ker(A − λ₀I) sebelum memilih antara rumus Bab 8 atau Bab 9.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[5, 0, 0], [0, 5, 0], [0, 0, 1]], λ = 5 punya dua vektor bebas [1, 0, 0]ᵀ dan [0, 1, 0]ᵀ; tidak ada suku t. Latihan: identifikasi apakah [[2, 0, 0], [0, 2, 0], [1, 0, 2]] memerlukan suku t.</p>
<h4>Batas Cakupan</h4><p>Lihat Bab 8 dan 9 untuk contoh penuh.</p>
<h4>Keterkaitan</h4><p>Meningkatkan ketelitian pada latihan Bab 15 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Langsung memecahkan (A − λ₀I)v₂ = v₁ ketika A − λ₀I = 0.</p>
</details>
<details>
<summary><h3>D. Salah tanda pada solusi real dari eigen kompleks</h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan tanda pada pemisahan Re(ve<sup>λt</sup>) dan Im(ve<sup>λt</sup>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa tanda koefisien sin βt dan cos βt dengan substitusi x′(0) = Ax(0).</p>
<h4>Poin bahasan</h4><p>Uji x′(0) = Ax(0) untuk setiap kolom solusi real.</p>
<h4>Definisi &amp; notasi</h4><p>Karena i² = −1, Re[(p+iq)(cos βt + i sin βt)] = p cos βt − q sin βt.</p>
<h4>Rumus &amp; prosedur</h4><p>Setelah menulis x⁽¹⁾(t) dan x⁽²⁾(t), evaluasi turunannya di t = 0 dan bandingkan dengan A·x⁽ⁱ⁾(0).</p>
<h4>Contoh &amp; latihan</h4><p>Jika x⁽¹⁾(t) = e<sup>−t</sup>[cos 2t, +sin 2t]ᵀ untuk A = [[−1, 2], [−2, −1]], maka x⁽¹⁾′(0) = [−1, +2]ᵀ padahal Ax⁽¹⁾(0) = [−1, −2]ᵀ — tanda sin salah! Latihan: perbaiki tanda sin untuk A = [[0, 3], [−3, 0]].</p>
<h4>Batas Cakupan</h4><p>Fokus pada sistem real 2×2.</p>
<h4>Keterkaitan</h4><p>Merujuk Bab 3.D dan 12.B (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Melupakan tanda minus dari perkalian (iq)(i sin βt) = −q sin βt.</p>
</details>
<details>
<summary><h3>E. Mengabaikan rantai vektor saat menyusun (v₁t + v₂)e<sup>λt</sup></h3></summary>
<p><strong>Catatan:</strong> Memperbaiki kesalahan menukar posisi v₁ dan v₂ di dalam tanda kurung solusi kedua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengingat bahwa vektor eigen asli v₁ selalu menempel pada pangkat t tertinggi.</p>
<h4>Poin bahasan</h4><p>Aturan v₁t + v₂ (bukan v₂t + v₁); verifikasi substitusi.</p>
<h4>Definisi &amp; notasi</h4><p>Turunan dari (v₁t + v₂)e<sup>λt</sup> di t = 0 memberi v₁ + λv₂, yang harus sama dengan Av₂ ⇔ (A − λI)v₂ = v₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa koefisien t terbesar: ia harus merupakan vektor eigen sejati yang memenuhi Av = λv.</p>
<h4>Contoh &amp; latihan</h4><p>Menulis (v₂t + v₁)e<sup>λt</sup> gagal karena Av₂ ≠ λv₂. Pastikan urutan benar: v₁ (eigen) dikali t, v₂ (tergeneralisasi) berdiri sendiri. Latihan: uji kedua versi pada A = [[2, 1], [0, 2]] dengan v₁ = [1, 0]ᵀ, v₂ = [0, 1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Untuk blok 3×3, v₁ menempel pada t²/2, v₂ pada t, dan v₃ sendiri.</p>
<h4>Keterkaitan</h4><p>Mencegah kesalahan paling sering di Bab 9, 10, dan 15 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menempatkan vektor eigen v₁ di konstanta tetap dan vektor tergeneralisasi v₂ di depan t.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Latihan eigen berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan kumpulan latihan terstruktur khusus nilai eigen real berbeda (dan satu perbandingan kompleks) berukuran 2×2 dan 3×3.</p>
<details>
<summary><h3>A. Latihan 2×2 homogen eigen real berbeda</h3></summary>
<p><strong>Catatan:</strong> Melatih pencarian pasangan eigen dan penulisan solusi umum 2×2.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dan memverifikasi tiga soal 2×2 bernilai eigen real berbeda.</p>
<h4>Poin bahasan</h4><p>Faktorisasi kuadrat; ruang nol 2×2; cek Wronskian.</p>
<h4>Definisi &amp; notasi</h4><p>Setiap sistem menghasilkan Φ(t) dengan det Φ(t) = det P·e<sup>tr(A)t</sup>.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung T, D, λ₁, λ₂, cari v₁, v₂, lalu susun solusi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: A = [[1, 2], [2, 1]] memberi λ = 3, −1 dengan v₁ = [1, 1]ᵀ, v₂ = [1, −1]ᵀ. Soal 2: A = [[5, −1], [3, 1]] (T = 6, D = 8) memberi λ = 4, 2 dengan v₁ = [1, 1]ᵀ, v₂ = [1, 3]ᵀ. Latihan mandiri: selesaikan A = [[−2, 1], [4, 1]].</p>
<h4>Batas Cakupan</h4><p>Hanya nilai eigen real berbeda.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 2–4 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Melewatkan cek Avᵢ = λᵢvᵢ pada setiap pasangan eigen.</p>
</details>
<details>
<summary><h3>B. Latihan MNA 2×2 eigen berbeda</h3></summary>
<p><strong>Catatan:</strong> Melatih penentuan konstanta c₁, c₂ dari syarat awal x(0) dan x(t₀).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan MNA 2×2 dan memeriksa kecocokan nilai awal.</p>
<h4>Poin bahasan</h4><p>Sistem aljabar Pc = x₀; pergeseran waktu t − t₀.</p>
<h4>Definisi &amp; notasi</h4><p>Jawaban akhir tidak menyisakan parameter bebas.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan c dari Pc = x₀, lalu substitusikan kembali ke persamaan diferensial.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[5, −1], [3, 1]] dengan x(0) = [4, 8]ᵀ: c₁ + c₂ = 4, c₁ + 3c₂ = 8 ⇒ c₁ = 2, c₂ = 2, sehingga x(t) = [2e<sup>4t</sup> + 2e<sup>2t</sup>, 2e<sup>4t</sup> + 6e<sup>2t</sup>]ᵀ. Latihan: selesaikan untuk x(1) = [0, 2]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak mencakup suku pemaksa luar.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Bab 4.B dan 6.B (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Salah tanda saat memecahkan eliminasi 2×2 untuk c₁ dan c₂.</p>
</details>
<details>
<summary><h3>C. Latihan 3×3 eigen real berbeda</h3></summary>
<p><strong>Catatan:</strong> Melatih pemfaktoran kubik dan pencarian tiga vektor eigen bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan sistem 3×3 dengan tiga nilai eigen real berbeda.</p>
<h4>Poin bahasan</h4><p>Ekspansi kofaktor; tiga vektor eigen; matriks modal 3×3.</p>
<h4>Definisi &amp; notasi</h4><p>det[v₁, v₂, v₃] ≠ 0 dijamin oleh λ₁ ≠ λ₂ ≠ λ₃.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan p(λ), hitung ketiga vektor eigen, cek Avᵢ = λᵢvᵢ, lalu tulis solusi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk A = [[1, 0, 0], [1, 2, 0], [1, 0, 3]] (segitiga bawah), λ = 1, 2, 3. Untuk λ = 2: v₂ = [0, 1, 0]ᵀ; untuk λ = 3: v₃ = [0, 0, 1]ᵀ; untuk λ = 1: v₁ = [2, −2, −1]ᵀ. Latihan: cek Av₁ = v₁ dan cari solusi untuk x(0) = [2, −1, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Sistem 3×3 tak segitiga penuh dianjurkan menggunakan alat komputasi sebagai cek.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 2.C dan 4.E (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Salah menyalin tanda entri diagonal saat menghitung (A − λᵢI).</p>
</details>
<details>
<summary><h3>D. Latihan perbandingan dengan diagonalisasi dan e<sup>At</sup></h3></summary>
<p><strong>Catatan:</strong> Membandingkan solusi melalui kombinasi eigen langsung vs Pe<sup>Dt</sup>P⁻¹.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menunjukkan bahwa kedua metode menghasilkan vektor x(t) identik.</p>
<h4>Poin bahasan</h4><p>Faktorisasi P⁻¹AP = D; eksponensial matriks.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>At</sup> = Pe<sup>Dt</sup>P⁻¹ memberi solusi langsung untuk x₀ sembarang.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung P⁻¹, bentuk e<sup>At</sup>, lalu kalikan dengan x₀ dan bandingkan terhadap jawaban Subbab B.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[5, −1], [3, 1]], P = [[1, 1], [1, 3]] dan P⁻¹ = ½[[3, −1], [−1, 1]] memberi e<sup>At</sup> = ½[[3e<sup>4t</sup>−e<sup>2t</sup>, −e<sup>4t</sup>+e<sup>2t</sup>], [3e<sup>4t</sup>−3e<sup>2t</sup>, −e<sup>4t</sup>+3e<sup>2t</sup>]]. Dikalikan [4, 8]ᵀ tepat memberi [2e<sup>4t</sup>+2e<sup>2t</sup>, 2e<sup>4t</sup>+6e<sup>2t</sup>]ᵀ! Latihan: cek e<sup>A·0</sup> = I.</p>
<h4>Batas Cakupan</h4><p>Fokus pada matriks diagonalizable.</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 5.D dengan Bab 11.C (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi hasil invers 2×2 dengan determinan det P = 2.</p>
</details>
<details>
<summary><h3>E. Pembahasan rubrik audit latihan eigen berbeda</h3></summary>
<p><strong>Catatan:</strong> Menyediakan standar pemeriksaan mandiri untuk seluruh soal Bab 14.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memeriksa setiap hasil latihan dengan empat parameter baku.</p>
<h4>Poin bahasan</h4><p>Audit tr/det, Avᵢ = λᵢvᵢ, W(t) = det P·e<sup>tr(A)t</sup>, dan MNA.</p>
<h4>Definisi &amp; notasi</h4><p>Keempat uji harus lolos serentak.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat hasil tiap uji untuk mendeteksi galat lebih awal.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[1, 2], [2, 1]] dengan λ = 3, −1: tr = 2 (cocok), det = −3 (cocok), v₁ᵀv₂ = 0 (simetris, cocok!), W(t) = −2e<sup>2t</sup> (cocok!). Latihan: terapkan rubrik audit pada latihan Subbab C.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem eigen real berbeda.</p>
<h4>Keterkaitan</h4><p>Menyiapkan transisi ke latihan eigen kembar Bab 15 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Hanya memverifikasi tr A tanpa memverifikasi det A.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Latihan eigen kembar</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguasaan matriks eigen kembar lengkap maupun defektif pada ukuran 2×2 dan 3×3.</p>
<details>
<summary><h3>A. Latihan 2×2 defektif dan solusi umum</h3></summary>
<p><strong>Catatan:</strong> Melatih pembentukan rantai (v₁, v₂) dan penulisan solusi umum dengan suku t.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyelesaikan dua matriks 2×2 defektif secara cepat dan akurat.</p>
<h4>Poin bahasan</h4><p>Persamaan (A − λ₀I)v₂ = v₁; trik cepat Nv₂ = v₁.</p>
<h4>Definisi &amp; notasi</h4><p>x(t) = e<sup>λ₀t</sup>[c₁v₁ + c₂(v₁t + v₂)].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung λ₀, pastikan A ≠ λ₀I, pilih v₂ sederhana ∉ ker(N), hitung v₁ = Nv₂, lalu tulis solusi umum.</p>
<h4>Contoh &amp; latihan</h4><p>Soal 1: A = [[1, −1], [1, 3]] (tr = 4, det = 4, λ₀ = 2), N = [[−1, −1], [1, 1]]. Pilih v₂ = [1, 0]ᵀ ⇒ v₁ = [−1, 1]ᵀ. Solusi: e<sup>2t</sup>(c₁[−1, 1]ᵀ + c₂[t(−1)+1, t]ᵀ). Latihan: selesaikan A = [[−5, 1], [−4, −1]] (λ₀ = −3).</p>
<h4>Batas Cakupan</h4><p>Untuk matriks lengkap A = λ₀I tidak ada suku t.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 9.B dan 9.C (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi Nv₁ = 0 setelah memperoleh v₁ = Nv₂.</p>
</details>
<details>
<summary><h3>B. Latihan MNA 2×2 defektif dan e<sup>At</sup></h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan MNA dengan Putzer dan matriks fundamental utama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membandingkan solusi MNA dari rantai Jordan terhadap rumus Putzer e<sup>λ₀t</sup>(I + tN).</p>
<h4>Poin bahasan</h4><p>Rumus Putzer kembar; evaluasi MNA.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk 2×2 defektif, e<sup>At</sup> = e<sup>λ₀t</sup>(I + t(A − λ₀I)).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung x(t) = e<sup>At</sup>x₀ langsung untuk t₀ = 0, atau gunakan pergeseran t − t₀.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[1, −1], [1, 3]] dengan x(0) = [2, 1]ᵀ: e<sup>At</sup> = e<sup>2t</sup>[[1−t, −t], [t, 1+t]], sehingga x(t) = e<sup>2t</sup>[2−3t, 1+3t]ᵀ. Cek: x(0) = [2, 1]ᵀ, x′(0) = [1, 5]ᵀ = A[2, 1]ᵀ! Latihan: selesaikan bila x(0) = [1, −1]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Rumus e<sup>λ₀t</sup>(I + tN) berlaku tepat untuk 2×2 (atau N² = 0).</p>
<h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dan Bab 11.D (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Menulis e<sup>λ₀t</sup>(I + tA) alih-alih e<sup>λ₀t</sup>(I + t(A − λ₀I)).</p>
</details>
<details>
<summary><h3>C. Latihan 3×3 kembar lengkap vs blok campuran</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua matriks 3×3 berakar kembar yang memiliki m_g berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan apakah matriks 3×3 berakar kembar membutuhkan suku t atau tidak.</p>
<h4>Poin bahasan</h4><p>Rank matriks N = A − λ₀I; pemilihan basis ruang eigen.</p>
<h4>Definisi &amp; notasi</h4><p>Jika rank(N) = 1 dan m_a = 2 ⇒ lengkap; jika rank(N) = 2 dan m_a = 3 ⇒ rantai panjang 3.</p>
<h4>Rumus &amp; prosedur</h4><p>Selalu hitung rank(A − λ₀I) sebelum memilih konstruksi basis.</p>
<h4>Contoh &amp; latihan</h4><p>A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]] memiliki λ = 4 (m_a=1) dan λ = 1 (m_a=2). N = A − I adalah matriks semua 1 ber-rank 1 ⇒ m_g = 2 (lengkap, tanpa suku t!). Sebaliknya [[1, 1, 0], [0, 1, 1], [0, 0, 1]] ber-rank 2 ⇒ butuh t dan t²/2. Latihan: tuliskan solusi umum kedua matriks tersebut.</p>
<h4>Batas Cakupan</h4><p>Lihat Bab 8 dan 10 untuk teori pendukung.</p>
<h4>Keterkaitan</h4><p>Menegaskan pembedaan kritis antara Bab 8 dan 10 (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menggunakan satu prosedur yang sama untuk semua matriks 3×3 berakar kembar.</p>
</details>
<details>
<summary><h3>D. Latihan 3×3 rantai panjang 3</h3></summary>
<p><strong>Catatan:</strong> Melatih perhitungan e<sup>At</sup> = e<sup>λ₀t</sup>(I + tN + ½t²N²) untuk matriks nilpoten indeks 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung N² dan menjumlahkan deret terpotong secara presisi.</p>
<h4>Poin bahasan</h4><p>Matriks N = A − λ₀I; perhitungan N² dan cek N³ = 0.</p>
<h4>Definisi &amp; notasi</h4><p>e<sup>At</sup> = e<sup>λ₀t</sup>(I + tN + ½t²N²) untuk setiap matriks 3×3 dengan (A − λ₀I)³ = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung N = A − λ₀I, kalikan N², pastikan N³ = 0, lalu jumlahkan I + tN + ½t²N².</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 2, 0], [0, −1, 3], [0, 0, −1]], N = [[0, 2, 0], [0, 0, 3], [0, 0, 0]], N² = [[0, 0, 6], [0, 0, 0], [0, 0, 0]]. Maka e<sup>At</sup> = e<sup>−t</sup>[[1, 2t, 3t²], [0, 1, 3t], [0, 0, 1]]. Latihan: cek turunan di t = 0 tepat sama dengan A!</p>
<h4>Batas Cakupan</h4><p>Khusus indeks nilpoten ≤ 3.</p>
<h4>Keterkaitan</h4><p>Memperkuat Bab 10.B dan Buku 17 Bab 6.C (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi koefisien 6 pada N² dengan 2! sehingga salah menulis 6t² alih-alih 3t².</p>
</details>
<details>
<summary><h3>E. Pembahasan audit latihan eigen kembar</h3></summary>
<p><strong>Catatan:</strong> Mengaudit konsistensi Wronskian, syarat awal, dan turunan pada solusi polinom–eksponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memverifikasi solusi kembar lengkap maupun defektif secara cepat.</p>
<h4>Poin bahasan</h4><p>Uji Nv₁ = 0; uji Nv₂ = v₁; uji W(t) = det P·e<sup>tr(A)t</sup>; uji x′(0) = Ax(0).</p>
<h4>Definisi &amp; notasi</h4><p>Seluruh suku t wajib saling meniadakan saat mengevaluasi x′ − Ax.</p>
<h4>Rumus &amp; prosedur</h4><p>Cek terlebih dahulu koefisien pangkat t tertinggi, lalu turun ke suku tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = e<sup>2t</sup>[2−3t, 1+3t]ᵀ (Subbab B), x′ = e<sup>2t</sup>[1−6t, 5+6t]ᵀ dan Ax = e<sup>2t</sup>[(2−3t)−(1+3t), (2−3t)+3(1+3t)]ᵀ = e<sup>2t</sup>[1−6t, 5+6t]ᵀ (identik!). Latihan: audit hasil latihan Subbab D.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem homogen konstan.</p>
<h4>Keterkaitan</h4><p>Menutup blok latihan murni sebelum masuk ke aplikasi tiga reaktor Bab 16 (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Hanya mengecek kecocokan suku konstan tanpa mengecek koefisien suku t.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Soal cerita sistem tiga reaktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan metode eigen pada model kaskade tiga reaktor kimia berpengaduk berurutan tanpa resirkulasi balik.</p>
<details>
<summary><h3>A. Membaca skema kaskade tiga reaktor</h3></summary>
<p><strong>Catatan:</strong> Mengekstrak volume, debit aliran, dan konsentrasi awal reaktor R₁ → R₂ → R₃.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun neraca massa tiga reaktor seri.</p>
<h4>Poin bahasan</h4><p>Debit aliran q; volume V₁, V₂, V₃; konsentrasi awal C₁(0), C₂(0), C₃(0).</p>
<h4>Definisi &amp; notasi</h4><p>Tiga reaktor seri dialiri fluida pembawa bersih (tanpa zat) sebesar q = 10 L/menit; volume V₁ = 50 L, V₂ = 100/3 L (laju k₂ = 0,3), V₃ = 20 L (laju k₃ = 0,5).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung laju pengurasan kᵢ = q/Vᵢ untuk setiap reaktor: k₁ = 0,2, k₂ = 0,3, k₃ = 0,5 menit⁻¹.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan massa zat x₁, x₂, x₃ (kg), persamaannya: x₁′ = −0,2x₁, x₂′ = 0,2x₁ − 0,3x₂, x₃′ = 0,3x₂ − 0,5x₃. Latihan: periksa satuan seluruh suku dalam kg/menit.</p>
<h4>Batas Cakupan</h4><p>Reaksi kimia samping atau penguapan diabaikan; aliran resirkulasi dibahas terpisah.</p>
<h4>Keterkaitan</h4><p>Memperluas model dua kolam Buku 17 Bab 15 ke tiga reaktor seri (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menulis laju masuk ke R₂ memakai k₂ alih-alih k₁ (asal massa zat adalah R₁!).</p>
</details>
<details>
<summary><h3>B. Menyusun matriks A dan membaca nilai eigen</h3></summary>
<p><strong>Catatan:</strong> Menulis matriks segitiga bawah dan langsung mengidentifikasi tiga nilai eigen berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memanfaatkan bentuk segitiga bawah untuk mendapatkan λ₁, λ₂, λ₃ tanpa ekspansi panjang.</p>
<h4>Poin bahasan</h4><p>Matriks segitiga bawah; nilai eigen pada diagonal utama.</p>
<h4>Definisi &amp; notasi</h4><p>A = [[−0,2, 0, 0], [0,2, −0,3, 0], [0, 0,3, −0,5]].</p>
<h4>Rumus &amp; prosedur</h4><p>Baca diagonal: λ₁ = −0,2, λ₂ = −0,3, λ₃ = −0,5 menit⁻¹. Cek tr A = −1,0 dan det A = −0,03.</p>
<h4>Contoh &amp; latihan</h4><p>Karena ketiga nilai eigen berbeda dan negatif, matriks dapat didiagonalisasi dan seluruh zat pasti terkuras menuju nol saat t → ∞. Latihan: ubah volume V₂ menjadi 50 L sehingga k₂ = k₁ = 0,2 (muncul akar kembar!).</p>
<h4>Batas Cakupan</h4><p>Jika dua reaktor memiliki rasio q/V identik, gunakan metode rantai Jordan Bab 9–10.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 2.D pada pemodelan industri nyata (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengekstrak tanda positif (+0,2; +0,3; +0,5) dari matriks dan lupa tanda negatif peluruhan.</p>
</details>
<details>
<summary><h3>C. Menghitung ketiga vektor eigen</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan (A − λᵢI)vᵢ = 0 untuk masing-masing laju.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mencari basis vektor eigen segitiga bawah secara cepat.</p>
<h4>Poin bahasan</h4><p>Substitusi maju 3 baris.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk tiap λᵢ, cari komponen pertama tak nol lalu hitung berurutan ke bawah.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk λ₃ = −0,5: v₃ = [0, 0, 1]ᵀ. Untuk λ₂ = −0,3: baris 1 memberi 0,1v₂₁ = 0 ⇒ v₂₁ = 0, baris 3 memberi 0,3v₂₂ − 0,2v₂₃ = 0 ⇒ v₂ = [0, 2, 3]ᵀ. Untuk λ₁ = −0,2: baris 2 memberi 0,2v₁₁ − 0,1v₁₂ = 0 ⇒ v₁₂ = 2v₁₁, baris 3 memberi 0,3v₁₂ − 0,3v₁₃ = 0 ⇒ v₁₃ = v₁₂, jadi v₁ = [1, 2, 2]ᵀ.</p>
<h4>Contoh &amp; latihan</h4><p>Cek Av₁: baris 1 = −0,2; baris 2 = 0,2−0,6 = −0,4 = −0,2(2); baris 3 = 0,6−1,0 = −0,4 = −0,2(2) (exact!). Latihan: cek Av₂ = −0,3v₂ dan Av₃ = −0,5v₃.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem dengan k₁, k₂, k₃ saling berbeda.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Bab 3.A dan 4.E pada parameter riil (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Membuat kesalahan perbandingan tanda pada substitusi baris ketiga.</p>
</details>
<details>
<summary><h3>D. Menyelesaikan MNA saat seluruh zat awalnya di R₁</h3></summary>
<p><strong>Catatan:</strong> Menentukan x₁(t), x₂(t), x₃(t) untuk syarat awal x(0) = [10, 0, 0]ᵀ kg.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung c₁, c₂, c₃ dan menafsirkan profil gelombang konsentrasi melewati R₁ → R₂ → R₃.</p>
<h4>Poin bahasan</h4><p>Penyelesaian Pc = [10, 0, 0]ᵀ dengan P = [v₁ | v₂ | v₃].</p>
<h4>Definisi &amp; notasi</h4><p>c₁ = 10, 2c₁ + 2c₂ = 0 ⇒ c₂ = −10, 2c₁ + 3c₂ + c₃ = 0 ⇒ c₃ = 10.</p>
<h4>Rumus &amp; prosedur</h4><p>Substitusikan c₁, c₂, c₃ ke solusi umum: x₁ = 10e<sup>−0,2t</sup>, x₂ = 20(e<sup>−0,2t</sup> − e<sup>−0,3t</sup>), x₃ = 20e<sup>−0,2t</sup> − 30e<sup>−0,3t</sup> + 10e<sup>−0,5t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Cek t = 0: x₁(0) = 10, x₂(0) = 0, x₃(0) = 20 − 30 + 10 = 0 (exact!). Latihan: hitung laju awal x₁′(0), x₂′(0), x₃′(0) dan pastikan cocok dengan [−2, 2, 0]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Tidak membahas optimasi waktu tinggal reaktor secara analitik penuh.</p>
<h4>Keterkaitan</h4><p>Menghubungkan seluruh teori Bab 4 dengan aplikasi rekayasa kimia (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Lupa memverifikasi x₃(0) = 0 dan x₃′(0) = 0 pada model seri tiga tahap.</p>
</details>
<details>
<summary><h3>E. Menafsirkan waktu puncak dan pengurasan total</h3></summary>
<p><strong>Catatan:</strong> Menghitung kapan konsentrasi maksimum muncul di R₂ dan membandingkan skala waktu R₁–R₃.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi pergeseran puncak dari R₁ ke R₂ ke R₃.</p>
<h4>Poin bahasan</h4><p>Turunan x₂′(t) = 0; mode paling lambat λ₁ = −0,2 (τ₁ = 5 menit).</p>
<h4>Definisi &amp; notasi</h4><p>R₂ memuncak saat x₂′(t) = 0 ⇔ −0,2e<sup>−0,2t</sup> + 0,3e<sup>−0,3t</sup> = 0 ⇔ e<sup>0,1t</sup> = 1,5.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung t₂* = (ln 1,5)/0,1 ≈ 4,05 menit dan nilai maksimum x₂(4,05) ≈ 20(0,444 − 0,296) ≈ 2,96 kg.</p>
<h4>Contoh &amp; latihan</h4><p>Mode lambat τ₁ = 5 menit mendominasi ekor waktu besar; setelah t ≈ 4τ₁ = 20 menit, lebih dari 98% zat awal sudah keluar dari ketiga reaktor. Latihan: evaluasi x₁, x₂, x₃ pada t = 10 menit.</p>
<h4>Batas Cakupan</h4><p>Perhitungan analitik t₃* bersifat transendental dan diselesaikan numerik.</p>
<h4>Keterkaitan</h4><p>Menerapkan konsep mode dominan menuju Bab 17 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengira reaktor ketiga mencapai puncak paling tinggi dan paling cepat dibanding reaktor kedua.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Menaksir arah solusi dominan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih pembacaan perilaku asimtotik arah vektor x(t)/‖x(t)‖ saat t → ∞ maupun t → −∞.</p>
<details>
<summary><h3>A. Nilai eigen dominan dan garis asimtotik</h3></summary>
<p><strong>Catatan:</strong> Menentukan mode eksponensial mana yang mendominasi rasio antar komponen saat t membesar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memprediksi arah batas vektor x(t)/‖x(t)‖ hanya dari urutan bagian real nilai eigen.</p>
<h4>Poin bahasan</h4><p>Re(λ₁) > Re(λ₂) > … > Re(λₙ); proyeksi c₁ ≠ 0.</p>
<h4>Definisi &amp; notasi</h4><p>Jika λ₁ adalah nilai eigen real tunggal dengan Re(λ₁) > Re(λᵢ) untuk semua i ≥ 2, maka untuk hampir semua syarat awal (c₁ ≠ 0), arah x(t) mendekati garis span{v₁} saat t → ∞.</p>
<h4>Rumus &amp; prosedur</h4><p>Urutkan bagian real dari TERBESAR (paling kanan pada garis bilangan) ke terkecil; jangan mengurutkan berdasarkan nilai mutlak |λ|!</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 0], [0, −5]], nilai eigen terbesar adalah λ₁ = −1 (bukan −5!), sehingga saat t → ∞ seluruh lintasan masuk menuju (0, 0) sambil semakin sejajar sumbu x₁! Latihan: tentukan arah dominan t → ∞ dan t → −∞ untuk A = [[4, 1], [2, 3]].</p>
<h4>Batas Cakupan</h4><p>Bila syarat awal tepat berada pada span{v₂, …, vₙ} (c₁ = 0), lintasan mengikuti mode berikutnya.</p>
<h4>Keterkaitan</h4><p>Melanjutkan geometri Bab 4.D dan 6.D (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Memilih λ = −5 sebagai nilai eigen dominan saat t → ∞ karena |−5| > |−1| (padahal e<sup>−5t</sup> mati jauh lebih cepat dari e<sup>−t</sup>!).</p>
</details>
<details>
<summary><h3>B. Arah dominan pada sistem pelana</h3></summary>
<p><strong>Catatan:</strong> Memisahkan arah stabil (masuk ke 0) dan arah tak stabil (keluar dari 0) pada titik pelana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memetakan sumbu stabil dan sumbu tak stabil pada sistem dengan λ₁ < 0 < λ₂.</p>
<h4>Poin bahasan</h4><p>Subruang stabil Eˢ (λ < 0); subruang tak stabil Eᵘ (λ > 0).</p>
<h4>Definisi &amp; notasi</h4><p>Hampir semua lintasan sistem pelana mengikuti kurva mendekati Eˢ lalu berbelok menjauh sejajar Eᵘ saat t → ∞.</p>
<h4>Rumus &amp; prosedur</h4><p>Gambar dua garis eigen melalui (0, 0), beri panah menuju asal pada Eˢ dan menjauhi asal pada Eᵘ.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[1, 2], [2, 1]] (λ = 3, −1), Eᵘ = span{[1, 1]ᵀ} (garis y = x) dan Eˢ = span{[1, −1]ᵀ} (garis y = −x). Hampir semua lintasan menjauh sejajar y = x saat t → ∞. Latihan: tentukan Eˢ dan Eᵘ bagi A = [[0, 1], [4, 0]].</p>
<h4>Batas Cakupan</h4><p>Pembahasan manifold stabil/tak stabil lengkung nonlinier dibahas di Rumpun 06.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung hasil Bab 4.D (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menggambar arah panah kedua garis pelana sama-sama keluar atau sama-sama masuk.</p>
</details>
<details>
<summary><h3>C. Arah dominan saat t → −∞ (mundur waktu)</h3></summary>
<p><strong>Catatan:</strong> Membalik urutan dominasi untuk mengetahui arah asal lintasan pada waktu sangat negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menentukan arah x(t) saat t → −∞ dari nilai eigen dengan bagian real paling kecil.</p>
<h4>Poin bahasan</h4><p>Substitusi t = −s; dominasi Re(λ) terkecil.</p>
<h4>Definisi &amp; notasi</h4><p>Saat t → −∞, suku dengan λ paling kecil (paling negatif) justru tumbuh paling cepat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk t → −∞, ambil v_n milik λ dengan Re(λ) paling kiri di garis bilangan.</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 0], [0, −5]], saat t → −∞ mode e<sup>−5t</sup> mendominasi sehingga lintasan datang dari arah sumbu x₂. Saat t → +∞, lintasan mendekati asal sejajar sumbu x₁. Latihan: gambarkan lintasan khas di kuadran I.</p>
<h4>Batas Cakupan</h4><p>Khusus sistem berkoefisien konstan yang eksis untuk seluruh t ∈ ℝ.</p>
<h4>Keterkaitan</h4><p>Menjelaskan bentuk kelengkungan parabola/daya pada potret fase simpul (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Mengira arah singgung t → +∞ dan t → −∞ sama.</p>
</details>
<details>
<summary><h3>D. Menaksir rasio komponen jangka panjang</h3></summary>
<p><strong>Catatan:</strong> Memanfaatkan perbandingan komponen vektor eigen dominan v₁ untuk menaksir nisbah steady-state relatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung lim<sub>t→∞</sub> x₂(t)/x₁(t) langsung dari v₁₂/v₁₁ tanpa menghitung konstanta cᵢ.</p>
<h4>Poin bahasan</h4><p>Rasio komponen eigen v₁₂/v₁₁; bebas dari besar syarat awal (selama c₁ ≠ 0).</p>
<h4>Definisi &amp; notasi</h4><p>Jika λ₁ tunggal terbesar dan c₁ ≠ 0, lim<sub>t→∞</sub> x₂(t)/x₁(t) = v₁₂/v₁₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Cukup bagi komponen kedua dengan komponen pertama dari vektor eigen dominan v₁.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tiga reaktor Bab 16 (λ₁ = −0,2 dominan, v₁ = [1, 2, 2]ᵀ), rasio massa zat jangka panjang R₁ : R₂ : R₃ selalu mendekati 1 : 2 : 2 meskipun awalnya semua zat hanya ada di R₁! Latihan: cek rasio x₂(10)/x₁(10) dari solusi eksak Bab 16.D.</p>
<h4>Batas Cakupan</h4><p>Tidak berlaku bila λ₁ adalah pasangan kompleks (rasio berosilasi terus).</p>
<h4>Keterkaitan</h4><p>Menghubungkan vektor eigen dengan perilaku makro sistem nyata (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Menghitung rasio menggunakan vektor eigen mode cepat yang justru cepat hilang.</p>
</details>
<details>
<summary><h3>E. Ringkasan diagnostik cepat tanpa hitung konstanta</h3></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh alat estimasi arah dan stabilitas dalam satu lembar periksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menggambarkan perilaku kualitatif lengkap suatu sistem linier dalam dua menit.</p>
<h4>Poin bahasan</h4><p>Peta kualitatif: stabilitas (T, D) → jenis (simpul/spiral/pelana) → arah dominan v₁ → rasio komponen.</p>
<h4>Definisi &amp; notasi</h4><p>Sebagian besar informasi fisis sistem sudah tertanam pada pasangan (λ₁, v₁).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan tiga pertanyaan: stabil atau tidak? berosilasi atau monoton? ke arah mana saat t → ∞?</p>
<h4>Contoh &amp; latihan</h4><p>Pada A = [[−1, 2], [0, −4]], T = −5 < 0, D = 4 > 0 ⇒ stabil; λ = −1, −4 ⇒ simpul; dominan λ = −1 dengan v₁ = [1, 0]ᵀ ⇒ rasio x₂/x₁ → 0. Latihan: buat peta kualitatif lengkap untuk [[−2, 3], [0, −5]].</p>
<h4>Batas Cakupan</h4><p>Untuk nilai kuantitatif tepat pada waktu tertentu tetap diperlukan MNA.</p>
<h4>Keterkaitan</h4><p>Menyiapkan pembaca ke kajian kasus penutup Bab 18 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Mengabaikan kemungkinan c₁ = 0 ketika syarat awal dipilih tepat sepanjang v₂.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Kajian kasus sistem dengan koefisien simetris</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memandu penyelesaian menyeluruh sistem 3×3 simetris real menggunakan dekomposisi ortogonal spektral A = QDQᵀ.</p>
<details>
<summary><h3>A. Mengenali simetri dan menjamin nilai eigen real</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi sifat A = Aᵀ dan menerapkan Teorema Spektral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu memastikan sejak awal bahwa seluruh solusi tidak akan berosilasi dan matriks pasti dapat didiagonalisasi secara ortogonal.</p>
<h4>Poin bahasan</h4><p>Matriks simetris A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]; Teorema Spektral.</p>
<h4>Definisi &amp; notasi</h4><p>Karena A = Aᵀ, seluruh nilai eigen real dan terdapat basis ortonormal eigen di ℝ³.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa aᵢⱼ = aⱼᵢ untuk seluruh pasangan (i, j) sebelum menghitung.</p>
<h4>Contoh &amp; latihan</h4><p>Sistem x′ = [[2, 1, 1], [1, 2, 1], [1, 1, 2]]x bersifat simetris penuh dengan tr A = 6. Seluruh nilai eigen dijamin real dan matriks pasti diagonalizable meski ada akar kembar! Latihan: periksa apakah [[2, 1, 0], [1, 2, −1], [0, 1, 2]] simetris.</p>
<h4>Batas Cakupan</h4><p>Simetri memerlukan A = Aᵀ secara eksak.</p>
<h4>Keterkaitan</h4><p>Menerapkan teori Bab 2.D dan 3.E pada kasus 3×3 nyata (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Menghitung suku t secara sia-sia ketika melihat nilai eigen kembar pada matriks simetris.</p>
</details>
<details>
<summary><h3>B. Mencari nilai eigen dan basis ruang eigen</h3></summary>
<p><strong>Catatan:</strong> Menghitung akar polinomial ciri λ = 4 dan λ = 1 (kembar 2) serta tiga vektor eigennya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu membangun basis lengkap dari dua ruang eigen E₄ dan E₁.</p>
<h4>Poin bahasan</h4><p>A − 4I dan A − I; dua variabel bebas pada E₁.</p>
<h4>Definisi &amp; notasi</h4><p>A − I adalah matriks semua entri 1, ber-rank 1, sehingga m_g(1) = 3 − 1 = 2 = m_a(1).</p>
<h4>Rumus &amp; prosedur</h4><p>Selesaikan x₁ + x₂ + x₃ = 0 untuk memperoleh dua vektor bebas di E₁, dan v₁ = [1, 1, 1]ᵀ di E₄.</p>
<h4>Contoh &amp; latihan</h4><p>Diperoleh v₁ = [1, 1, 1]ᵀ (λ = 4), serta v₂ = [1, −1, 0]ᵀ dan v₃ = [1, 0, −1]ᵀ (λ = 1). Cek tr = 4 + 1 + 1 = 6 (cocok!). Latihan: buktikan v₁ ⊥ v₂ dan v₁ ⊥ v₃.</p>
<h4>Batas Cakupan</h4><p>Perhatikan v₂ᵀv₃ = 1 ≠ 0 sehingga perlu ortogonalisasi di Subbab C.</p>
<h4>Keterkaitan</h4><p>Mempraktikkan Bab 8.A dan 8.C (Boyce, DiPrima, &amp; Meade, 2017).</p>
<h4>Kesalahan umum</h4><p>Mengira v₂ dan v₃ otomatis saling tegak lurus karena A simetris.</p>
</details>
<details>
<summary><h3>C. Ortonormalisasi Gram–Schmidt dan matriks ortogonal Q</h3></summary>
<p><strong>Catatan:</strong> Mengubah {v₁, v₂, v₃} menjadi basis ortonormal {q₁, q₂, q₃} sehingga Q⁻¹ = Qᵀ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menyusun matriks ortogonal Q dan memverifikasi QᵀQ = I dan QᵀAQ = D.</p>
<h4>Poin bahasan</h4><p>Gram–Schmidt pada E₁; normalisasi panjang satuan.</p>
<h4>Definisi &amp; notasi</h4><p>q₁ = (1/√3)[1, 1, 1]ᵀ, q₂ = (1/√2)[1, −1, 0]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4><p>Proyeksikan v₃ ke q₂: w₃ = v₃ − ((v₃ᵀq₂)/(q₂ᵀq₂))q₂ = [1, 0, −1]ᵀ − ½[1, −1, 0]ᵀ = [½, ½, −1]ᵀ. Normalisasi memberi q₃ = (1/√6)[1, 1, −2]ᵀ.</p>
<h4>Contoh &amp; latihan</h4><p>Verifikasi: q₂ᵀq₃ = (1 − 1 + 0)/√12 = 0, q₁ᵀq₃ = (1 + 1 − 2)/√18 = 0, dan ‖q₃‖² = (1 + 1 + 4)/6 = 1! Latihan: hitung QᵀAQ dan pastikan tepat sama dengan diag(4, 1, 1).</p>
<h4>Batas Cakupan</h4><p>Proses Gram–Schmidt hanya diperlukan di dalam ruang eigen berdimensi ≥ 2.</p>
<h4>Keterkaitan</h4><p>Menerapkan langsung Bab 5.C dan 8.E (Teschl, 2012).</p>
<h4>Kesalahan umum</h4><p>Lupa membagi vektor qᵢ dengan panjangnya sehingga QᵀQ menjadi diagonal bukan I.</p>
</details>
<details>
<summary><h3>D. Menyusun e<sup>At</sup> = Qe<sup>Dt</sup>Qᵀ dan menyelesaikan MNA</h3></summary>
<p><strong>Catatan:</strong> Menghitung solusi sistem dengan Qᵀ sebagai invers tanpa eliminasi baris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu menghitung solusi untuk sebarang syarat awal x(0) = x₀ dalam satu perkalian vektor.</p>
<h4>Poin bahasan</h4><p>Dekomposisi spektral e<sup>At</sup> = e<sup>4t</sup>q₁q₁ᵀ + e<sup>t</sup>(q₂q₂ᵀ + q₃q₃ᵀ).</p>
<h4>Definisi &amp; notasi</h4><p>Karena q₂q₂ᵀ + q₃q₃ᵀ = I − q₁q₁ᵀ, diperoleh bentuk ultra-ringkas e<sup>At</sup> = e<sup>t</sup>I + (e<sup>4t</sup> − e<sup>t</sup>)q₁q₁ᵀ!</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan proyektor P₁ = q₁q₁ᵀ = (1/3)J (matriks semua 1) agar tidak perlu mengalikan q₂ dan q₃ satu per satu.</p>
<h4>Contoh &amp; latihan</h4><p>Untuk x(0) = [3, 0, 0]ᵀ: q₁q₁ᵀx(0) = [1, 1, 1]ᵀ, sehingga x(t) = e<sup>t</sup>[3, 0, 0]ᵀ + (e<sup>4t</sup> − e<sup>t</sup>)[1, 1, 1]ᵀ = [e<sup>4t</sup> + 2e<sup>t</sup>, e<sup>4t</sup> − e<sup>t</sup>, e<sup>4t</sup> − e<sup>t</sup>]ᵀ! Cek x(0) = [3, 0, 0]ᵀ. Latihan: selesaikan bila x(0) = [1, 2, 3]ᵀ.</p>
<h4>Batas Cakupan</h4><p>Trik proyektor I − q₁q₁ᵀ berlaku khusus bila ada tepat dua nilai eigen berbeda.</p>
<h4>Keterkaitan</h4><p>Menyatukan kekuatan Bab 5, 6, 8, dan 11 (Hirsch, Smale, &amp; Devaney, 2013).</p>
<h4>Kesalahan umum</h4><p>Menggunakan e<sup>At</sup> tanpa menormalisasi q₁ sehingga q₁q₁ᵀ menjadi 3× terlalu besar.</p>
</details>
<details>
<summary><h3>E. Evaluasi solusi, audit akhir, dan jembatan ke Buku 19</h3></summary>
<p><strong>Catatan:</strong> Memverifikasi penuh solusi simetris dan memetakan langkah lanjut ke sistem tak homogen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Pembaca mampu mengaudit solusi 3×3 simetris dan memahami kebutuhan metode variasi parameter bila muncul suku pemaksa g(t).</p>
<h4>Poin bahasan</h4><p>Verifikasi x′ = Ax; rasio arah dominan [1, 1, 1]ᵀ; jembatan ke Buku 19.</p>
<h4>Definisi &amp; notasi</h4><p>Karena λ = 4 dominan terhadap λ = 1, saat t → ∞ komponen x₁, x₂, x₃ menyatu dalam rasio 1 : 1 : 1.</p>
<h4>Rumus &amp; prosedur</h4><p>Audit: cek x(0) = [3, 0, 0]ᵀ, x′(t) = Ax(t), dan e<sup>tr(A)t</sup> = e<sup>6t</sup>.</p>
<h4>Contoh &amp; latihan</h4><p>Pada x(t) = [e<sup>4t</sup> + 2e<sup>t</sup>, e<sup>4t</sup> − e<sup>t</sup>, e<sup>4t</sup> − e<sup>t</sup>]ᵀ: x₁′ = 4e<sup>4t</sup> + 2e<sup>t</sup> dan 2x₁ + x₂ + x₃ = 4e<sup>4t</sup> + 2e<sup>t</sup> (identik!). Latihan penutup: tuliskan bentuk sistem bila ditambahkan gaya luar g(t) = [1, 0, 0]ᵀ (topik Buku 19).</p>
<h4>Batas Cakupan</h4><p>Penambahan suku pemaksa g(t) ≠ 0 merupakan cakupan utama Buku 19 (<em>Sistem Tak Homogen dan Metode Variasi Parameter</em>).</p>
<h4>Keterkaitan</h4><p>Menutup Blueprint Buku 18 dan menghubungkan ke Buku 19 dalam Rumpun 05 (Trench, 2013).</p>
<h4>Kesalahan umum</h4><p>Berhenti pada dekomposisi spektral tanpa memverifikasi kesamaan x′(t) = Ax(t) secara komponen.</p>
</details>
</details>
<h2>Daftar Pustaka Utama</h2>
<ol>
<li>Boyce, W. E., DiPrima, R. C., &amp; Meade, D. B. (2017). <em>Elementary Differential Equations and Boundary Value Problems</em> (Edisi ke-11). Hoboken, NJ: John Wiley &amp; Sons.</li>
<li>Hirsch, M. W., Smale, S., &amp; Devaney, R. L. (2013). <em>Differential Equations, Dynamical Systems, and an Introduction to Chaos</em> (Edisi ke-3). Amsterdam: Academic Press / Elsevier.</li>
<li>Teschl, G. (2012). <em>Ordinary Differential Equations and Dynamical Systems</em> (Graduate Studies in Mathematics, Vol. 140). Providence, RI: American Mathematical Society.</li>
<li>Trench, W. F. (2013). <em>Elementary Differential Equations with Boundary Value Problems</em>. San Antonio, TX: Trinity University.</li>
</ol>
