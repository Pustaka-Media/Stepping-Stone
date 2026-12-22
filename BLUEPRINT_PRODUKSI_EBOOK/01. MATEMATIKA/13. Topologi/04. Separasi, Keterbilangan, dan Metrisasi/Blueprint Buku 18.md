<h1>Teorema Metrisasi dan Parakompak</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika — Cabang 13. Topologi — Kelompok 04. Separasi, Keterbilangan, dan Metrisasi — Blueprint Buku 18 (18 bab, 91 subbab).</p>

<p><strong>Batas Cakupan:</strong> kriteria metrisasi Nagata-Smirnov dan Smirnov beserta peran penutup lokal-hingga serta sifat parakompak; contoh ruang metrik beserta kelengkapan menjadi milik rumpun 01, dan pemakaian partisi kesatuan menjadi milik Buku 14.</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Armstrong, M. A. (1983). <em>Basic Topology</em>. Springer.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
<li>Steen, L. A., &amp; Seebach, J. A. (1995). <em>Counterexamples in Topology</em>. Dover Publications.</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (Ed. 2). Oxford University Press.</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications.</li>
</ul>

<h2>Daftar Bab Buku 18</h2>

<details>
<summary><h2>Bab 1: Gagasan metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka persoalan utama Buku 18: kapan sebuah ruang topologi (X, τ) dapat diinduksi oleh suatu fungsi jarak metrik d pada X.</p>
  <details>
  <summary><h3>A. Pertanyaan inti kapan sebuah ruang bersifat metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A. Pertanyaan inti kapan sebuah ruang bersifat metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah metrisasi sebagai pencarian metrik d yang menghasilkan koleksi himpunan terbuka tepat sama dengan τ.</p>
  <h4>Poin bahasan</h4><p>Definisi metrisabel; kesamaan τ(d) = τ; sifat topologis invarian homeomorfisma.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang topologi (X, τ) disebut metrisabel jika terdapat metrik d pada X sedemikian sehingga topologi yang diinduksi d berimpit dengan τ (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan metrisabel, konstruksikan metrik d eksplisit lalu tunjukkan dua arah inklusi τ(d) ⊆ τ dan τ ⊆ τ(d); untuk menolak, cari satu sifat wajib ruang metrik yang gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang diskrit (X, P(X)) metrisabel melalui metrik diskrit d(x, y) = 1 untuk x ≠ y, sedangkan ruang Sierpiński {a, b} gagal metrisabel karena tidak memenuhi sifat Hausdorff. Latihan: Tentukan apakah ruang tak diskrit beranggotakan 3 titik metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelengkapan ruang metrik maupun teorema Baire (rumpun 01).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembagian separasi dan keterbilangan dari Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup menemukan sembarang metrik pada X tanpa memverifikasi τ(d) = τ.</p>
  </details>
  <details>
  <summary><h3>B. Mengingat kembali syarat perlu ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — B. Mengingat kembali syarat perlu ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa cepat syarat wajib yang otomatis dipenuhi setiap ruang metrisabel: T₁, Hausdorff, regular, normal, dan first-countable.</p>
  <h4>Poin bahasan</h4><p>Keluarga aksioma separasi wajib; first-countable via bola B(x, 1/n); pemakaian untuk eliminasi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang metrik bersifat normal (T₄), Hausdorff (T₂), dan terhitung pertama (first-countable) karena {B(x, 1/n) : n ≥ 1} adalah basis lokal terhitung di x (Munkres, 2000, Bab 4, §32).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji berturut-turut dari sifat paling mudah: (1) apakah setiap singleton tertutup (T₁)? (2) apakah T₂? (3) apakah setiap titik punya basis lokal terhitung?</p>
  <h4>Contoh &amp; latihan</h4><p>Topologi kofinit pada ℝ memenuhi T₁ tetapi gagal T₂ (dua terbuka tak kosong selalu beririsan), sehingga langsung gugur sebagai ruang metrisabel. Latihan: Tunjukkan sifat wajib ruang metrik mana yang pertama kali gagal pada garis Sorgenfrey ℝ_l (metrisabel atau tidak?).</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai penyaring negatif; kecukupan dibahas di Bab 5–6.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat separasi Buku 17 dengan kriteria cukup Nagata-Smirnov.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan sifat normal dan first-countable sudah otomatis cukup untuk metrisasi.</p>
  </details>
  <details>
  <summary><h3>C. Kilas balik teorema metrisasi Urysohn</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — C. Kilas balik teorema metrisasi Urysohn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingat bahwa syarat second-countable + regular sudah cukup untuk metrisasi, sekaligus melihat batasnya untuk ruang besar tak separabel.</p>
  <h4>Poin bahasan</h4><p>Bunyi teorema Urysohn: regular + T₁ + second-countable ⇒ metrisabel; batas pada ruang diskrit tak terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema metrisasi Urysohn menyatakan bahwa setiap ruang regular (T₃) yang memiliki basis terhitung (second-countable) bersifat metrisabel (Munkres, 2000, Bab 4, §34).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga premis Urysohn (T₁, regular, basis terhitung); bila gagal hanya pada &#x27;basis terhitung&#x27;, beralihlah ke kriteria σ-lokal-hingga Nagata-Smirnov.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang diskrit (ℝ, P(ℝ)) jelas metrisabel oleh metrik diskrit, namun tidak memiliki basis terhitung (karena setiap {x} harus termuat dalam basis!), sehingga luput dari jangkauan Urysohn. Latihan: Periksa apakah garis real ℝ_baku tercakup oleh teorema Urysohn.</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh lemma Urysohn berada di buku separasi sebelumnya (Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi langsung bagi Bab 2 (penutup lokal hingga) dan Bab 5 (Nagata-Smirnov).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu ruang gagal metrisabel hanya karena gagal memenuhi hipotesis Urysohn.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa basis terhitung perlu diganti σ-lokal-hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — D. Mengapa basis terhitung perlu diganti σ-lokal-hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami intuisi bahwa pada ruang metrik umum, basis selalu dapat dipecah menjadi gabungan terhitung koleksi yang tersebar rapi secara lokal.</p>
  <h4>Poin bahasan</h4><p>Koleksi diskrit vs lokal hingga; sifat σ-lokal-hingga; pengaitan bola jari-jari 1/n.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi 𝒜 disebut σ-lokal-hingga jika merupakan gabungan terhitung ⋃_{n=1}^∞ 𝒜_n dengan setiap 𝒜_n lokal hingga (Munkres, 2000, Bab 6, §39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menangkap struktur basis ruang metrik umum, indeks keluarga penutup berdasarkan jari-jari 1/n lalu haluskan tiap tingkat menjadi koleksi lokal hingga 𝒜_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang diskrit tak terhitung (ℝ, P(ℝ)), basis {{x} : x ∈ ℝ} tak terhitung, tetapi ia sendiri sudah lokal hingga (setiap lingkungan {x} hanya memotong dirinya sendiri!), sehingga otomatis σ-lokal-hingga. Latihan: Berikan contoh koleksi lokal hingga pada ℝ baku yang bukan koleksi berhingga.</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi motivasi konseptual; definisi ketat dikupas di Bab 2.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju definisi penutup lokal hingga dan ruang parakompak.</p>
  <h4>Kesalahan umum</h4><p>Mengira koleksi σ-lokal-hingga harus memiliki jumlah anggota terhitung.</p>
  </details>
  <details>
  <summary><h3>E. Posisi ruang parakompak dalam peta metrisasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — E. Posisi ruang parakompak dalam peta metrisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan parakompak sebagai generalisasi kekompakan yang selalu dimiliki setiap ruang metrik (teorema Stone).</p>
  <h4>Poin bahasan</h4><p>Hubungan kompak ⇒ parakompak; teorema Stone (metrisabel ⇒ parakompak); hubungan dengan partisi kesatuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema A. H. Stone menyatakan bahwa setiap ruang metrisabel bersifat parakompak (Munkres, 2000, Bab 6, §41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun diagram implikasi: kompak + T₂ ⇒ parakompak + T₂ ⇒ normal (T₄), serta metrisabel ⇒ parakompak + T₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝ_baku tidak kompak, tetapi tetap parakompak karena setiap liputan terbuka dapat dihaluskan oleh selang-selang berujung bulat yang hanya bertumpang tindih lokal. Latihan: Sebutkan satu ruang normal yang bukan parakompak (misal ordinal pertama tak terhitung [0, ω₁)).</p>
  <h4>Batas Cakupan</h4><p>Penerapan partisi kesatuan secara penuh menjadi bagian Buku 14.</p>
  <h4>Keterkaitan</h4><p>Mengantar Bab 3 (ruang parakompak) dan Bab 4 (sifat parakompak).</p>
  <h4>Kesalahan umum</h4><p>Menganggap parakompak ekuivalen dengan metrisabel (salah: ℝ_l parakompak namun tak metrisabel).</p>
  </details>
  <details>
  <summary><h3>F. Peta alur buku dan batas terhadap rumpun lain</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — F. Peta alur buku dan batas terhadap rumpun lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan struktur 18 bab Buku 18 dari penutup lokal hingga, teorema Nagata-Smirnov dan Smirnov, hingga kajian kasus ruang hasil kali.</p>
  <h4>Poin bahasan</h4><p>Rangkaian definisi → teorema inti → latihan → aplikasi; batas terhadap Buku 01–04 dan Buku 14.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria Nagata-Smirnov (global) dan Smirnov (metrisabel lokal + parakompak) melengkapi karakterisasi metrisabilitas ruang topologi umum (Willard, 2004, Bab 7, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta tiga tahap: (1) pahami lokal-hingga dan parakompak (Bab 2–4); (2) kuasai kriteria perlu-cukup metrisasi (Bab 5–10); (3) terapkan pada latihan dan kajian kasus (Bab 13–18).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh lintasan: untuk menguji ruang hasil kali ℝ × S¹ di Bab 18, kita memakai penghalusan lokal hingga, sifat parakompak, dan teorema Nagata-Smirnov. Latihan: Identifikasi topik mana yang termasuk Buku 18 vs Buku 14 (partisi kesatuan halus).</p>
  <h4>Batas Cakupan</h4><p>Orientasi pembuka Buku 18.</p>
  <h4>Keterkaitan</h4><p>Mengikat keterkaitan lintas bab 1–18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menghafal bukti Nagata-Smirnov sebelum memahami konsep dasar penghalusan lokal hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Penutup lokal hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas definisi koleksi lokal hingga, sifat penutupnya, koleksi σ-lokal-hingga, serta penghalusan (refinement) liputan terbuka.</p>
  <details>
  <summary><h3>A. Definisi koleksi lokal hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — A. Definisi koleksi lokal hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat tepat agar koleksi subhimpunan 𝒜 pada (X, τ) bersifat lokal hingga di sekitar setiap titik ruang.</p>
  <h4>Poin bahasan</h4><p>Lingkungan terbuka U di tiap x; himpunan {A ∈ 𝒜 : A ∩ U ≠ ∅} berhingga; lokal hingga ⇒ titik hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi 𝒜 subhimpunan X disebut lokal hingga bila setiap x ∈ X memiliki lingkungan terbuka U yang hanya memotong berhingga banyak anggota 𝒜 (Munkres, 2000, Bab 6, §39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menguji 𝒜 lokal hingga: ambil sembarang x ∈ X, konstruksikan satu lingkungan terbuka U_x, lalu hitung banyaknya A ∈ 𝒜 dengan A ∩ U_x ≠ ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ baku, 𝒜 = {(n, n + 2) : n ∈ ℤ} lokal hingga karena lingkungan (x − 0,5; x + 0,5) memotong paling banyak 3 selang! Sebaliknya ℬ = {(0, 1/n) : n ≥ 1} tidak lokal hingga sebab setiap (−ε, ε) memotong tak hingga banyak anggota. Latihan: Cek apakah 𝒞 = {[n, n + 1] : n ∈ ℤ} lokal hingga di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metrik Riemannian atau liputan pada manifold (Buku 14).</p>
  <h4>Keterkaitan</h4><p>Menjadi definisi paling mendasar untuk Bab 3, Bab 5, dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira koleksi lokal hingga berarti setiap titik hanya berada di berhingga banyak anggota (itu point-finite, lebih lemah!).</p>
  </details>
  <details>
  <summary><h3>B. Sifat penutup dari koleksi lokal hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — B. Sifat penutup dari koleksi lokal hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika 𝒜 lokal hingga, maka koleksi penutupnya 𝒜̄ = {cl(A) : A ∈ 𝒜} juga lokal hingga dan penutup gabungannya sama dengan gabungan penutupnya.</p>
  <h4>Poin bahasan</h4><p>U ∩ A = ∅ ⇔ U ∩ cl(A) = ∅ untuk U terbuka; rumus cl(⋃𝒜) = ⋃cl(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 𝒜 adalah koleksi lokal hingga di X, maka {cl(A) : A ∈ 𝒜} lokal hingga dan cl(⋃_{A∈𝒜} A) = ⋃_{A∈𝒜} cl(A) (Munkres, 2000, Bab 6, Lemma 39.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih lingkungan terbuka U dari x yang hanya memotong berhingga banyak A ∈ 𝒜; gunakan fakta U terbuka memotong cl(A) iff U memotong A untuk menyimpulkan hal sama pada {cl(A)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, koleksi terbuka {(n, n+1) : n ∈ ℤ} lokal hingga, sehingga gabungan penutupnya ⋃[n, n+1] = ℝ tepat sama dengan penutup gabungannya. Sebaliknya {(1/n, 1) : n ≥ 1} gagal lokal hingga, dan cl(⋃) = [0, 1] ≠ (0, 1] = ⋃cl! Latihan: Beri contoh koleksi tak lokal hingga lain di mana ⋃cl(A) ⊊ cl(⋃A).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada sembarang ruang topologi tanpa syarat separasi.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk membuktikan sifat tertutup dan normalitas ruang parakompak di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus cl(⋃A_α) = ⋃cl(A_α) berlaku untuk sembarang gabungan tak hingga tanpa syarat lokal hingga.</p>
  </details>
  <details>
  <summary><h3>C. Penghalusan (refinement) dan penutup terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — C. Penghalusan (refinement) dan penutup terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami kapan suatu liputan ℬ disebut penghalusan dari liputan 𝒜 sehingga kita dapat mengganti liputan kasar menjadi lokal hingga.</p>
  <h4>Poin bahasan</h4><p>Definisi penghalusan: ∀B ∈ ℬ, ∃A ∈ 𝒜 dengan B ⊆ A; penghalusan terbuka dan tertutup; peran pada parakompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi ℬ merupakan penghalusan (refinement) dari 𝒜 bila setiap B ∈ ℬ termuat dalam sedikitnya satu anggota A ∈ 𝒜 (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memverifikasi ℬ menghaluskan 𝒜: (1) pastikan ℬ meliput X bila disyaratkan liputan; (2) untuk tiap B ∈ ℬ, tunjukkan satu saksi A ∈ 𝒜 sehingga B ⊆ A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, liputan 𝒜 = {(−n, n) : n ∈ ℕ} dihaluskan oleh ℬ = {(k − 1, k + 1) : k ∈ ℤ} karena setiap (k − 1, k + 1) termuat dalam (−(|k| + 2), |k| + 2). Latihan: Tentukan apakah 𝒞 = {(−∞, 1), (0, ∞)} menghaluskan 𝒜 = {(−n, n) : n ≥ 1}.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penghalusan liputan terbuka dan tertutup.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat utama definisi parakompak di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira penghalusan ℬ wajib berupa subkoleksi (subset) dari 𝒜.</p>
  </details>
  <details>
  <summary><h3>D. Koleksi σ-lokal-hingga dan σ-diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — D. Koleksi σ-lokal-hingga dan σ-diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koleksi diskrit, lokal hingga, σ-lokal-hingga, serta melihat ekuivalensinya sebagai pembangun kriteria metrisasi.</p>
  <h4>Poin bahasan</h4><p>Definisi koleksi diskrit; implikasi diskrit ⇒ lokal hingga ⇒ point-finite; σ-diskrit ⇒ σ-lokal-hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi 𝒜 disebut diskrit jika setiap x ∈ X punya lingkungan terbuka yang memotong paling banyak satu anggota 𝒜; setiap koleksi σ-diskrit otomatis σ-lokal-hingga (Willard, 2004, Bab 7, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sifat diskrit dengan memeriksa maksimal 1 perpotongan di tiap U_x; bila gagal tetapi masih berhingga, klasifikasikan sebagai lokal hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, 𝒟 = {(n, n + 0,5) : n ∈ ℤ} diskrit (setiap U berjari-jari 0,2 memotong paling banyak 1 selang), sedangkan {(n, n + 1,5) : n ∈ ℤ} lokal hingga namun tidak diskrit karena tumpang tindih. Latihan: Tunjukkan bahwa pada ℝ, himpunan {2ℤ} dan {2ℤ + 1} membentuk koleksi diskrit.</p>
  <h4>Batas Cakupan</h4><p>Menyiapkan perbandingan teorema Bing (σ-diskrit) dengan Nagata-Smirnov (σ-lokal-hingga).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan definisi &#x27;koleksi diskrit&#x27; dengan &#x27;ruang diskrit&#x27;.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menguji sifat lokal hingga pada garis dan bidang</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — E. Latihan menguji sifat lokal hingga pada garis dan bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji berbagai keluarga selang di ℝ dan persegi/cakram di ℝ² untuk membedakan lokal hingga, point-finite, dan tak lokal hingga.</p>
  <h4>Poin bahasan</h4><p>Tiga kategori uji: lokal hingga, point-finite saja, atau bukan keduanya; titik akumulasi bermasalah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ, koleksi terbuka 𝒜 = {(1/(n+1), 1/n) : n ≥ 1} bersifat point-finite (bahkan saling lepas!) tetapi gagal lokal hingga di titik x = 0 (Munkres, 2000, Bab 6, §39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu titik batas atau titik akumulasi dari ujung-ujung anggota koleksi (seperti x = 0) karena di sanalah sifat lokal hingga paling sering runtuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 𝒜 = {(1/(n+1), 1/n) : n ≥ 1}, titik x = 0 tidak masuk dalam satu pun anggota (sehingga point-finite!), tetapi setiap (−ε, ε) memotong tak hingga banyak anggota (gagal lokal hingga!). Latihan: Uji koleksi {(n − 1/2, n + 1/2) : n ∈ ℤ} dan {(−∞, n) : n ∈ ℕ} pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Latihan konkret satu dan dua dimensi.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira koleksi yang saling lepas (pairwise disjoint) pasti otomatis bersifat lokal hingga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Ruang parakompak</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan ruang parakompak melalui penghalusan terbuka lokal hingga, membandingkannya dengan kompak, serta menampilkan contoh dan bukan contoh klasik.</p>
  <details>
  <summary><h3>A. Definisi ruang parakompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — A. Definisi ruang parakompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat penuh ruang parakompak dan memahami perbedaan konvensi Hausdorff antar buku rujukan.</p>
  <h4>Poin bahasan</h4><p>Setiap liputan terbuka punya penghalusan terbuka lokal hingga; catatan konvensi Munkres vs Willard.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut konvensi Munkres, ruang X parakompak jika setiap liputan terbuka dari X mempunyai penghalusan terbuka lokal hingga yang meliput X (Munkres, 2000, Bab 6, §41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diberikan sembarang liputan terbuka 𝒜 dari X: (1) bangun koleksi terbuka ℬ yang meliput X; (2) pastikan tiap B ∈ ℬ termuat di suatu A ∈ 𝒜; (3) pastikan ℬ lokal hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap ruang kompak otomatis parakompak sebab subliputan berhingga dari 𝒜 sudah merupakan penghalusan terbuka lokal hingga. Latihan: Tunjukkan bahwa setiap ruang diskrit (X, P(X)) juga parakompak melalui penghalusan {{x} : x ∈ X}.</p>
  <h4>Batas Cakupan</h4><p>Catatan: beberapa penulis seperti Willard mewajibkan Hausdorff dalam definisi parakompak; buku ini menyebut &#x27;parakompak + Hausdorff&#x27; secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Landasan bagi Bab 4 dan Teorema Smirnov Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira penghalusan pada definisi parakompak hanya harus bersifat lokal hingga tanpa harus berupa himpunan terbuka.</p>
  </details>
  <details>
  <summary><h3>B. Contoh standar: ruang Euclidean ℝⁿ dan ruang diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — B. Contoh standar: ruang Euclidean ℝⁿ dan ruang diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara eksplisit bahwa ℝⁿ dan ruang diskrit tak terhitung bersifat parakompak.</p>
  <h4>Poin bahasan</h4><p>Potongan anulus/cincin konsentris pada ℝⁿ; sifat σ-kompak + lokal kompak; kasus diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang Hausdorff yang bersifat σ-kompak dan lokal kompak selalu parakompak (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah ℝⁿ menjadi cincin tertutup C_k = {x : k − 1 ≤ ‖x‖ ≤ k}, tutupi tiap C_k dengan berhingga banyak anggota 𝒜 yang dipotong dengan anulus terbuka (k − 2, k + 1), lalu gabungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, anulus terbuka I_k = (k − 2, k + 1) hanya memotong maksimal 3 cincin tertutup bertetangga; subliputan berhingga untuk tiap [k − 1, k] di dalam I_k membentuk penghalusan terbuka lokal hingga dari sembarang liputan 𝒜! Latihan: Tuliskan skema penghalusan serupa untuk ℝ² dengan cakram berjari-jari integer.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi dasar ruang standar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.E dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengambil subliputan berhingga per [k − 1, k] tanpa memotong anggota agar tidak meluber ke semua cincin.</p>
  </details>
  <details>
  <summary><h3>C. Ruang tak parakompak klasik: ordinal [0, ω₁)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — C. Ruang tak parakompak klasik: ordinal [0, ω₁).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa ruang urutan [0, ω₁) bersifat normal dan terhitung lokal tetapi gagal parakompak.</p>
  <h4>Poin bahasan</h4><p>Pressing down lemma (intuisi); ketiadaan penghalusan lokal hingga bagi {[0, α) : α kurang dari ω₁}; kaitan dengan tak metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang ordinal pertama tak terhitung [0, ω₁) dengan topologi urutan bersifat normal tetapi tidak parakompak (Steen dan Seebach, 1995, Bagian II, Contoh 42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tinjau liputan terbuka 𝒜 = {[0, α) : α lebih awal dari ω₁} dan gunakan sifat bahwa setiap fungsi regresif tak terbatas pada ω₁ tetap konstan pada himpunan tak terbatas untuk menolak penghalusan lokal hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Liputan {[0, α)} tidak memiliki subliputan berhingga, dan setiap penghalusan terbuka lokal hingga memaksa ada titik α₀ yang dipotong tak hingga banyak anggota (kontradiksi!). Latihan: Sebutkan dua sifat kuat yang tetap dipenuhi oleh [0, ω₁) (normal, countably compact).</p>
  <h4>Batas Cakupan</h4><p>Disajikan secara konseptual tanpa pembuktian penuh lemma Fodor.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa normal tidak cukup untuk parakompak maupun metrisabel.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang urutan yang normal pasti bersifat parakompak.</p>
  </details>
  <details>
  <summary><h3>D. Garis Sorgenfrey ℝ_l: parakompak tetapi bukan metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — D. Garis Sorgenfrey ℝ_l: parakompak tetapi bukan metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat contoh penting bahwa parakompak + Hausdorff tetap tidak menjamin sebuah ruang bersifat metrisabel.</p>
  <h4>Poin bahasan</h4><p>ℝ_l parakompak; ℝ_l tidak second-countable dan tak metrisabel; produk ℝ_l × ℝ_l gagal normal (sehingga gagal parakompak!).</p>
  <h4>Definisi &amp; notasi</h4><p>Garis Sorgenfrey ℝ_l bersifat parakompak dan Hausdorff namun tidak metrisabel, sedangkan bidang Sorgenfrey ℝ_l × ℝ_l bahkan gagal normal sehingga gagal parakompak (Steen dan Seebach, 1995, Bagian II, Contoh 51 dan 84).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua ruang berdekatan: catat bahwa sifat parakompak tidak lestari di bawah operasi produk dua ruang!</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ℝ_l × ℝ_l tidak normal (dua himpunan tertutup { (x, −x) : x ∈ ℚ } dan { (x, −x) : x ∉ ℚ } tak terpisah oleh terbuka lepas), maka akibat Bab 4.A, ℝ_l × ℝ_l mustahil parakompak! Latihan: Mengapa contoh ini membuktikan parakompak tidak lestari terhadap produk berhingga?</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai contoh penyangkal strategis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 4.D dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil kali dua ruang parakompak pasti kembali parakompak.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengenali ruang parakompak dari sifat global</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — E. Latihan mengenali ruang parakompak dari sifat global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan teorema cepat (kompak, Lindelöf + regular, diskrit, σ-kompak lokal kompak) untuk memutuskan keparakompakan ruang uji.</p>
  <h4>Poin bahasan</h4><p>Tiga jalan pintas: kompak, regular + Lindelöf, atau metrisabel; uji penyangkal.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang regular yang bersifat Lindelöf (setiap liputan terbuka punya subliputan terhitung) selalu parakompak (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: (1) apakah kompak? (2) apakah diskrit atau metrisabel? (3) apakah regular + Lindelöf? Bila salah satu Ya, simpulkan parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang garis real ℝ_baku memenuhi ketiganya (metrisabel, σ-kompak lokal kompak, regular Lindelöf). Ruang bilangan irasional 𝕀 metrisabel sehingga otomatis parakompak meski tak lokal kompak! Latihan: Tentukan apakah ruang Cantor dan ruang ℚ bersifat parakompak.</p>
  <h4>Batas Cakupan</h4><p>Latihan klasifikasi cepat.</p>
  <h4>Keterkaitan</h4><p>Mengantar sifat-sifat struktural parakompak di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu ruang gagal parakompak hanya karena tidak lokal kompak (contoh tandingan: ℚ dan ℓ²).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Sifat ruang parakompak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat-sifat utama yang diwarisi ruang parakompak Hausdorff, termasuk normalitas, pewarisan ke subruang tertutup, serta kegagalannya pada subruang umum.</p>
  <details>
  <summary><h3>A. Setiap ruang parakompak Hausdorff bersifat normal</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — A. Setiap ruang parakompak Hausdorff bersifat normal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara bertahap bahwa parakompak + Hausdorff ⇒ regular ⇒ normal (T₄).</p>
  <h4>Poin bahasan</h4><p>Tahap 1: T₂ + parakompak ⇒ regular; Tahap 2: regular + parakompak ⇒ normal; pemakaian sifat penutup lokal hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X parakompak dan Hausdorff, maka X bersifat normal (T₄) (Munkres, 2000, Bab 6, Teorema 41.4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua tertutup saling lepas A dan B: untuk tiap x ∈ A pilih terbuka U_x dengan cl(U_x) ∩ B = ∅; lengkapi liputan dengan X \ A; haluskan menjadi lokal hingga ℬ; ambil gabungan semua B ∈ ℬ yang memotong A.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ℬ lokal hingga, penutup gabungan V = ⋃{B ∈ ℬ : B ∩ A ≠ ∅} sama dengan gabungan penutup cl(B), yang semuanya lepas dari B! Maka V dan X \ cl(V) memisahkan A dan B. Latihan: Tunjukkan di langkah mana sifat lokal hingga dari Bab 2.B mutlak diperlukan.</p>
  <h4>Batas Cakupan</h4><p>Disajikan dengan alur dua langkah utama.</p>
  <h4>Keterkaitan</h4><p>Alasan utama mengapa ℝ_l × ℝ_l yang gagal normal langsung gagal parakompak.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan cl(V) ∩ B = ∅ tanpa menggunakan Lemma penutup lokal hingga.</p>
  </details>
  <details>
  <summary><h3>B. Pewarisan sifat parakompak ke subruang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — B. Pewarisan sifat parakompak ke subruang tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap subruang tertutup A ⊆ X dari ruang parakompak X selalu parakompak.</p>
  <h4>Poin bahasan</h4><p>Melengkapi liputan A dengan X \ A; menghaluskan di X; memotong kembali dengan A.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap subruang tertutup dari ruang parakompak bersifat parakompak (Munkres, 2000, Bab 6, Teorema 41.5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil liputan terbuka {U_α ∩ A} di A; bentuk liputan {U_α} ∪ {X \ A} di X; haluskan menjadi ℬ lokal hingga di X; lalu bentuk {B ∩ A : B ∈ ℬ} di A.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena setiap x ∈ A punya lingkungan V di X yang hanya memotong berhingga banyak B ∈ ℬ, lingkungan V ∩ A di A hanya memotong berhingga banyak B ∩ A. Latihan: Tunjukkan apakah sumbu-x di ℝ² mewarisi sifat parakompak dari ℝ².</p>
  <h4>Batas Cakupan</h4><p>Khusus subruang tertutup; subruang terbuka belum tentu.</p>
  <h4>Keterkaitan</h4><p>Digunakan dalam uji parakompak di Bab 15 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap subruang sembarang (terbuka maupun tertutup) dari ruang parakompak pasti parakompak.</p>
  </details>
  <details>
  <summary><h3>C. Ruang parakompak tidak diwariskan ke subruang terbuka sembarang</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — C. Ruang parakompak tidak diwariskan ke subruang terbuka sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati contoh klasik papan Tychonoff [0, ω₁] × [0, ω] minus titik sudut (ω₁, ω).</p>
  <h4>Poin bahasan</h4><p>X = [0, ω₁] × [0, ω] kompak sehingga parakompak; subruang terbuka A = X \ {(ω₁, ω)} gagal normal sehingga gagal parakompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang terbuka dari ruang parakompak tidak selalu parakompak, seperti papan Tychonoff yang terpotong sudutnya (Steen dan Seebach, 1995, Bagian II, Contoh 86).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari ruang kompak Hausdorff X (otomatis parakompak), buang satu titik kritis untuk memperoleh subruang terbuka A, lalu tunjukkan A gagal normal sehingga gagal parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Papan Tychonoff [0, ω₁] × [0, ω] adalah produk dua kompak sehingga kompak dan parakompak; namun saat titik sudut (ω₁, ω) dibuang, dua sisi tepi tak lagi dapat dipisahkan oleh himpunan terbuka lepas! Latihan: Mengapa pada ruang metrisabel, subruang terbuka justru tetap parakompak?</p>
  <h4>Batas Cakupan</h4><p>Disajikan secara struktural untuk memperjelas batas teorema pewarisan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kontras terhadap Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap parakompak bersifat herediter (turun ke semua subruang) seperti halnya Hausdorff atau metrisabel.</p>
  </details>
  <details>
  <summary><h3>D. Parakompak tidak selalu lestari pada hasil kali</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — D. Parakompak tidak selalu lestari pada hasil kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menekankan perbedaan antara produk dua ruang parakompak (bisa gagal) vs produk parakompak dengan kompak (selalu parakompak).</p>
  <h4>Poin bahasan</h4><p>Contoh gagal: ℝ_l × ℝ_l; teorema positif: X parakompak × K kompak ⇒ parakompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil kali dua ruang parakompak tidak selalu parakompak (contoh: bidang Sorgenfrey ℝ_l²), tetapi produk ruang parakompak dengan ruang kompak Hausdorff selalu parakompak (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa faktor kedua pada produk X × Y: jika Y kompak (seperti [0, 1] atau S¹), simpulkan X × Y parakompak; jika keduanya hanya parakompak non-kompak, uji normalitas lebih dulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk ℝ_l × [0, 1] tetap parakompak (karena [0, 1] kompak!), berbeda tajam dengan ℝ_l × ℝ_l yang gagal normal dan gagal parakompak. Latihan: Tentukan apakah ℝ × S¹ dan ℚ × [0, 1] bersifat parakompak.</p>
  <h4>Batas Cakupan</h4><p>Teorema produk penuh tidak dibuktikan; hanya dipakai sebagai kriteria cepat.</p>
  <h4>Keterkaitan</h4><p>Langsung digunakan pada kajian kasus hasil kali di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggeneralisasi sifat produk kompak (Tychonoff) menjadi sifat produk parakompak.</p>
  </details>
  <details>
  <summary><h3>E. Latihan merangkum pewarisan sifat parakompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — E. Latihan merangkum pewarisan sifat parakompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kebenaran empat pernyataan pewarisan (ke subruang tertutup, subruang terbuka, produk dengan kompak, produk umum) dengan satu alasan atau penyangkal.</p>
  <h4>Poin bahasan</h4><p>Tabel 4 baris uji; pembeda T₂ + parakompak vs metrisabel; saksi penyangkal konkret.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan sifat parakompak dengan lokal-metrisabel atau σ-lokal-hingga barulah mengunci metrisabilitas penuh (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap pernyataan pewarisan, tulis label Ya/Tidak diikuti nama teorema (bila Ya) atau tepat satu ruang penyangkal standar (bila Tidak).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;Apakah X parakompak ⇒ X × X parakompak?&#x27; → Tidak, saksi X = ℝ_l. &#x27;Apakah X parakompak ⇒ X × [0, 1] parakompak?&#x27; → Ya (produk dengan ruang kompak). Latihan: Jawab apakah citra kontinu ruang parakompak selalu parakompak.</p>
  <h4>Batas Cakupan</h4><p>Sintesis singkat sebelum masuk teorema inti Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3–4 ke Bab 5–6.</p>
  <h4>Kesalahan umum</h4><p>Menjawab &#x27;Ya&#x27; untuk pewarisan produk parakompak tanpa syarat kekompakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Nagata-Smirnov</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teorema metrisasi Nagata-Smirnov yang memberikan syarat perlu sekaligus cukup bagi sembarang ruang topologi untuk bersifat metrisabel.</p>
  <details>
  <summary><h3>A. Pernyataan resmi teorema Nagata-Smirnov</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — A. Pernyataan resmi teorema Nagata-Smirnov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan secara tepat bunyi teorema Nagata-Smirnov dan membandingkannya dengan teorema Urysohn.</p>
  <h4>Poin bahasan</h4><p>Dua arah: metrisabel ⇔ regular (T₁) + punya basis σ-lokal-hingga; kasus khusus Urysohn.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Metrisasi Nagata-Smirnov: Ruang topologi X metrisabel jika dan hanya jika X regular (termasuk T₁) dan mempunyai basis yang σ-lokal-hingga (Munkres, 2000, Bab 6, Teorema 40.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiga butir sekaligus: (1) X memenuhi T₁; (2) X regular; (3) tulis basis ℬ = ⋃_{n=1}^∞ ℬ_n dengan setiap ℬ_n lokal hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang diskrit tak terhitung (ℝ, P(ℝ)), T₁ dan regular terpenuhi, serta ℬ₁ = {{x} : x ∈ ℝ} sudah lokal hingga; maka menurut Nagata-Smirnov ruang ini langsung terjamin metrisabel! Latihan: Tunjukkan mengapa teorema Urysohn otomatis menjadi kasus khusus Nagata-Smirnov.</p>
  <h4>Batas Cakupan</h4><p>Catatan: T₁ wajib disertakan dalam syarat &#x27;regular&#x27; menurut konvensi Munkres.</p>
  <h4>Keterkaitan</h4><p>Teorema pusat seluruh Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat T₁/regular saat hanya mengecek keberadaan basis σ-lokal-hingga.</p>
  </details>
  <details>
  <summary><h3>B. Gagasan arah (⇒): membangun basis σ-lokal-hingga dari metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — B. Gagasan arah (⇒): membangun basis σ-lokal-hingga dari metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami alur konstruksi bahwa setiap ruang metrik memiliki basis σ-lokal-hingga memakai teorema Stone/penghalusan.</p>
  <h4>Poin bahasan</h4><p>Liputan bola ℬ_n = {B(x, 1/n)}; penghalusan lokal hingga; gabungan ⋃ℬ_n menjadi basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ruang metrik (X, d), untuk tiap n ≥ 1 liputan bola B(x, 1/n) mempunyai penghalusan terbuka lokal hingga 𝒜_n, sehingga ⋃_{n=1}^∞ 𝒜_n membentuk basis σ-lokal-hingga (Munkres, 2000, Bab 6, Lemma 40.2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan n ∈ ℕ, bangun liputan bola jari-jari 1/n, haluskan menjadi koleksi lokal hingga 𝒜_n, lalu cek bahwa untuk setiap U terbuka dan x ∈ U terdapat n dengan 2/n kurang dari ε sehingga ada A ∈ 𝒜_n dengan x ∈ A ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ baku, untuk tiap n ≥ 1 koleksi 𝒜_n = {(k/n − 1/n, k/n + 1/n) : k ∈ ℤ} jelas lokal hingga (memotong maksimal 3 selang!), dan gabungannya ⋃_{n≥1} 𝒜_n memuat selang sekecil apa pun di sekitar tiap x. Latihan: Tuliskan 𝒜_n lokal hingga serupa untuk bidang ℝ² menggunakan persegi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gagasan pembuktian tanpa mengulang seluruh detail teknis Stone.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dengan Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira koleksi seluruh bola B(x, 1/n) tanpa penghalusan sudah lokal hingga di ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Gagasan arah (⇐): konstruksi metrik melalui fungsi Urysohn</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — C. Gagasan arah (⇐): konstruksi metrik melalui fungsi Urysohn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap strategi pembuktian kecukupan: mengubah basis σ-lokal-hingga menjadi keluarga terhitung fungsi kontinu ke [0, 1] lalu mendefinisikan metrik.</p>
  <h4>Poin bahasan</h4><p>Normalitas dari regular + basis σ-lokal-hingga; fungsi Urysohn f_{n,m,B}; penanaman ke ruang metrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan mengaitkan pasangan tingkat indeks (n, m) dan anggota basis B ∈ ℬ_n melalui lemma Urysohn, dibangun keluarga fungsi kontinu pemisah titik dan tertutup yang menginduksi metrik (Munkres, 2000, Bab 6, Teorema 40.3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun metrik d(x, y) = sup_n min(1/n, d_n(x, y)) di mana tiap d_n memisahkan himpunan tertutup dan terbuka menggunakan fungsi Urysohn pada koleksi lokal hingga ℬ_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua titik berbeda x ≠ y, karena X regular dan ℬ basis, ada B ∈ ℬ_n dan V ∈ ℬ_m yang mengapit x di dalam B sehingga fungsi pemisah bernilai f(x) lebih besar dari 0 dan f(y) = 0, menjamin d(x, y) positif! Latihan: Mengapa faktor 1/n → 0 pada sup_n min(1/n, d_n(x, y)) penting agar metrik d menginduksi topologi yang sama dengan τ?</p>
  <h4>Batas Cakupan</h4><p>Ringkasan arsitektur bukti.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari Urysohn yang hanya memetakan ke kubus Hilbert [0, 1]^ω.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah anggota basis yang tak terhitung merusak pembentukan metrik terdefinisi baik.</p>
  </details>
  <details>
  <summary><h3>D. Varian Teorema Bing (basis σ-diskrit)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — D. Varian Teorema Bing (basis σ-diskrit).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal padanan terdekat Nagata-Smirnov yang mengganti kata &#x27;σ-lokal-hingga&#x27; menjadi &#x27;σ-diskrit&#x27;.</p>
  <h4>Poin bahasan</h4><p>Bunyi teorema Bing; hubungan σ-diskrit ⇔ σ-lokal-hingga pada ruang regular; kegunaan praktis.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Metrisasi Bing menyatakan bahwa ruang X metrisabel jika dan hanya jika X regular (T₁) dan mempunyai basis σ-diskrit (Willard, 2004, Bab 7, Teorema 23.9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan sifat basis yang diketahui: bila mudah menunjukkan tiap subkoleksi saling lepas terpisah oleh lingkungan (diskrit), gunakan Bing; bila ada sedikit tumpang tindih lokal, gunakan Nagata-Smirnov.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ baku, tiap tingkat dapat dipecah menjadi dua koleksi diskrit genap dan ganjil: {(2k/n, (2k+1)/n)} dan {((2k+1)/n, (2k+2)/n)} (dengan geseran kecil untuk menutup ujung bulat). Latihan: Sebutkan apakah setiap basis σ-diskrit otomatis σ-lokal-hingga.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan varian pendamping; tidak membangun teori penuh terpisah.</p>
  <h4>Keterkaitan</h4><p>Menambah fleksibilitas uji di Bab 7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap teorema Bing dan Nagata-Smirnov berlaku untuk kelas ruang yang berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengecek hipotesis Nagata-Smirnov pada ruang uji</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — E. Latihan mengecek hipotesis Nagata-Smirnov pada ruang uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketiga syarat Nagata-Smirnov pada garis ℝ_baku, diskrit tak terhitung, dan garis Sorgenfrey ℝ_l.</p>
  <h4>Poin bahasan</h4><p>Uji T₁, regular, σ-lokal-hingga; identifikasi syarat yang gagal pada ℝ_l.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis Sorgenfrey ℝ_l bersifat regular dan T₁, sehingga kegagalan metrisabilitasnya memaksa ia tidak mempunyai basis σ-lokal-hingga (Munkres, 2000, Bab 6, §40).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel 3 baris ruang × 3 kolom syarat (T₁, regular, basis σ-lokal-hingga) lalu isi Ya/Tidak beserta bukti 1 kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_l: T₁ = Ya, regular = Ya (setiap [a, b) clopen!), tetapi basis σ-lokal-hingga = Tidak (karena ℝ_l separabel; bila punya basis σ-lokal-hingga maka ia wajib punya basis terhitung — kontradiksi!). Latihan: Jelaskan mengapa pada ruang separabel, &#x27;punya basis σ-lokal-hingga&#x27; memaksa &#x27;punya basis terhitung&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan integratif penting.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan kriteria metrisasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyimpulkan ℝ_l tak metrisabel dari sifat regularitasnya (padahal ℝ_l justru normal!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Teorema Smirnov</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas teorema metrisasi Smirnov yang mereduksi metrisasi global menjadi gabungan dua syarat: metrisabel lokal dan parakompak Hausdorff.</p>
  <details>
  <summary><h3>A. Konsep ruang metrisabel lokal</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — A. Konsep ruang metrisabel lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan ruang yang di sekitar setiap titiknya tampak seperti ruang metrik meskipun belum tentu metrisabel secara global.</p>
  <h4>Poin bahasan</h4><p>Setiap x punya lingkungan terbuka U yang metrisabel sebagai subruang; contoh manifold.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang topologi X disebut metrisabel lokal jika setiap titik x ∈ X memiliki lingkungan terbuka U yang bersifat metrisabel dalam topologi subruangnya (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap x ∈ X, temukan satu himpunan terbuka U memuat x lalu berikan metrik lokal d_U yang menginduksi topologi subruang pada U.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap manifold topologi (seperti lingkaran S¹, torus T², maupun permukaan tak terhitung seperti garis panjang) bersifat metrisabel lokal karena tiap titik punya lingkungan homeomorfik dengan ℝⁿ. Latihan: Tunjukkan bahwa ruang diskrit otomatis metrisabel lokal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kelengkapan lokal atau metrik Riemannian.</p>
  <h4>Keterkaitan</h4><p>Menjadi satu dari dua bahan baku Teorema Smirnov.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang metrisabel lokal pasti metrisabel secara global (salah: garis panjang!).</p>
  </details>
  <details>
  <summary><h3>B. Pernyataan resmi teorema metrisasi Smirnov</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — B. Pernyataan resmi teorema metrisasi Smirnov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat perlu dan cukup Smirnov serta memahami mengapa ia sangat praktis untuk ruang geometris.</p>
  <h4>Poin bahasan</h4><p>Metrisabel ⇔ parakompak + Hausdorff + metrisabel lokal; sifat global vs lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Metrisasi Smirnov: Ruang topologi X metrisabel jika dan hanya jika X bersifat parakompak, Hausdorff, dan metrisabel lokal (Munkres, 2000, Bab 6, Teorema 42.1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiga blok terpisah: (1) sifat T₂; (2) sifat parakompak; (3) sifat metrisabel lokal (biasanya cukup via lingkungan Euclidean).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena setiap ruang metrik parakompak (Stone) dan jelas metrisabel lokal serta T₂, arah (⇒) langsung selesai; untuk arah (⇐) gunakan penghalusan lokal hingga dari liputan lingkungan metrisabel untuk membentuk basis σ-lokal-hingga! Latihan: Mengapa garis panjang gagal memenuhi hipotesis Smirnov?</p>
  <h4>Batas Cakupan</h4><p>Bukti inti merujuk langsung ke Nagata-Smirnov.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5 dengan sudut pandang parakompak.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat Hausdorff saat menerapkan pernyataan Smirnov.</p>
  </details>
  <details>
  <summary><h3>C. Sketsa bukti Smirnov memakai Nagata-Smirnov</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — C. Sketsa bukti Smirnov memakai Nagata-Smirnov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana dua syarat Smirnov (parakompak + metrisabel lokal) secara tepat melahirkan basis σ-lokal-hingga.</p>
  <h4>Poin bahasan</h4><p>Liputan lingkungan metrisabel; penghalusan lokal hingga 𝒜; penyatuan basis lokal hingga tiap A ∈ 𝒜.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan memotong basis σ-lokal-hingga dari tiap subruang terbuka metrisabel ke anggota penghalusan lokal hingga 𝒜, diperoleh basis σ-lokal-hingga global bagi X (Willard, 2004, Bab 7, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Bentuk liputan 𝒰 oleh terbuka metrisabel. Langkah 2: Haluskan menjadi 𝒜 lokal hingga (pakai parakompak). Langkah 3: Ambil ℬ_n = ⋃_{A∈𝒜} ℬ_{A,n} lalu cek lokal hingganya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiap titik x ∈ X, ada lingkungan V yang hanya memotong berhingga banyak A₁, ..., A_k ∈ 𝒜; karena tiap ℬ_{A_i, n} lokal hingga pada A_i, irisan kecil sekitar x hanya memotong berhingga banyak anggota ℬ_n! Latihan: Di langkah mana regularitas global X diperoleh?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada alur penyatuan tingkat σ-lokal-hingga.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keindahan hubungan Bab 4, 5, dan 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan tak hingga koleksi lokal hingga otomatis tetap lokal hingga (itu hanya σ-lokal-hingga!).</p>
  </details>
  <details>
  <summary><h3>D. Akibat langsung untuk manifold topologi</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — D. Akibat langsung untuk manifold topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa setiap manifold Hausdorff yang second-countable (atau parakompak) langsung dijamin metrisabel.</p>
  <h4>Poin bahasan</h4><p>Lokal Euclidean ⇒ metrisabel lokal + lokal kompak; second-countable ⇒ Lindelöf ⇒ parakompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap manifold topologi Hausdorff yang terhitung kedua (second-countable) bersifat parakompak dan metrisabel berdasarkan teorema Smirnov maupun Urysohn (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: (1) lokal Euclidean ⇒ lokal metrisabel; (2) Hausdorff + second-countable ⇒ regular Lindelöf ⇒ parakompak; (3) terapkan Smirnov.</p>
  <h4>Contoh &amp; latihan</h4><p>Lingkaran S¹, bola S², dan pita Möbius seluruhnya Hausdorff, second-countable, dan lokal Euclidean, sehingga otomatis metrisabel tanpa harus menyematkan metrik manual. Latihan: Cek apakah ruang S¹ × ℝ memenuhi kriteria Smirnov.</p>
  <h4>Batas Cakupan</h4><p>Teori diferensiasi pada manifold berada di luar cakupan Buku 18.</p>
  <h4>Keterkaitan</h4><p>Aplikasi geometris paling populer dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira manifold harus ditanamkan di ℝⁿ terlebih dahulu agar boleh disebut metrisabel.</p>
  </details>
  <details>
  <summary><h3>E. Membandingkan kapan memakai Urysohn, Nagata-Smirnov, atau Smirnov</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — E. Membandingkan kapan memakai Urysohn, Nagata-Smirnov, atau Smirnov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan teorema metrisasi paling hemat usaha sesuai data awal yang diberikan pada suatu soal.</p>
  <h4>Poin bahasan</h4><p>Urysohn untuk ruang terhitung kedua; Nagata-Smirnov untuk basis eksplisit; Smirnov untuk ruang lokal metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga teorema metrisasi saling melengkapi: Urysohn paling cepat pada ruang separabel/second-countable, Smirnov pada ruang lokal Euclidean, dan Nagata-Smirnov sebagai kriteria umum (Willard, 2004, Bab 7, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih teorema lewat tiga pertanyaan cepat: (1) Apakah ada basis terhitung? → Urysohn. (2) Apakah lokal metrisabel + parakompak? → Smirnov. (3) Apakah ada konstruksi basis σ-lokal-hingga? → Nagata-Smirnov.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk bola S²: pakai Urysohn (punya basis terhitung). Untuk manifold tak terhitung terhubung-komponen banyak (misal gabungan tak terhitung salinan ℝ): pakai Smirnov! Untuk ruang fungsi diskrit: pakai Nagata-Smirnov. Latihan: Pilih teorema terbaik untuk membuktikan metrisabilitas ruang Cantor dan ruang diskrit ℝ.</p>
  <h4>Batas Cakupan</h4><p>Panduan keputusan praktis lintas teorema.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan kembali dalam Bab 7, Bab 11, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Selalu memaksa memakai Nagata-Smirnov saat hipotesis Urysohn sudah jelas terpenuhi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Menerapkan kriteria metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerapan langsung kriteria Urysohn, Nagata-Smirnov, dan Smirnov pada berbagai konstruksi ruang topologi konkret.</p>
  <details>
  <summary><h3>A. Uji metrisasi pada ruang hasil bagi sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — A. Uji metrisasi pada ruang hasil bagi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati kapan ruang kuotient seperti lingkaran S¹ = [0, 1]/{0, 1} tetap metrisabel dan kapan kehilangan sifat T₂.</p>
  <h4>Poin bahasan</h4><p>S¹ tetap kompak Hausdorff + second-countable; ℝ/ℤ tetap metrisabel; ℝ/ℚ gagal T₁/T₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Citra kuotient dari ruang metrisabel bisa gagal metrisabel bila kelas ekuivalensi tidak tertutup atau gagal mempertahankan sifat Hausdorff (Munkres, 2000, Bab 2, §22).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa terlebih dahulu apakah titik-titik pada ruang kuotient masih tertutup (T₁) dan terpisah (T₂) sebelum mencoba menerapkan teorema metrisasi apa pun.</p>
  <h4>Contoh &amp; latihan</h4><p>Lingkaran S¹ = [0, 1]/{0, 1} tetap kompak, T₂, dan memiliki basis terhitung → metrisabel via Urysohn. Sebaliknya ℝ/ℚ memiliki topologi tak diskrit (karena ℚ padat di ℝ!) → langsung gugur. Latihan: Tentukan apakah ℝ / [0, 1] (menciutkan [0, 1] jadi satu titik) metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi metrisasi, bukan definisi dasar kuotient (Buku 08).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 08 dengan uji metrisasi Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hasil bagi dari dua ruang metrik selalu berupa ruang metrik.</p>
  </details>
  <details>
  <summary><h3>B. Uji metrisasi pada produk terbilang vs tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — B. Uji metrisasi pada produk terbilang vs tak terhitung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan produk terbilang ℝ^ω (metrisabel) dengan produk tak terhitung ℝ^I (gagal first-countable).</p>
  <h4>Poin bahasan</h4><p>ℝ^ω second-countable dan regular; ℝ^I (I tak terhitung) gagal first-countable; akibat tak metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Produk terbilang ruang metrisabel selalu metrisabel, sedangkan produk tak terhitung ruang dengan minimal dua titik selalu gagal first-countable sehingga tak metrisabel (Munkres, 2000, Bab 2, §20 dan Bab 4, §30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kardinalitas indeks I: bila I terbilang gunakan pewarisan second-countable/metrik produk; bila I tak terhitung tunjukkan tak ada basis lokal terhitung di titik asal 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝ^ℝ (semua fungsi ℝ → ℝ dengan topologi titik-demi-titik) merupakan produk tak terhitung dari ℝ, sehingga gagal first-countable dan mustahil metrisabel! Latihan: Tentukan status metrisabilitas bagi {0, 1}^ℕ (ruang Cantor) dan {0, 1}^ℝ.</p>
  <h4>Batas Cakupan</h4><p>Jembatan penting menuju topologi titik-demi-titik di Buku 19.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 18 (kajian kasus ruang hasil kali).</p>
  <h4>Kesalahan umum</h4><p>Mengira produk dari ruang-ruang metrisabel pasti tetap metrisabel untuk indeks sebesar apa pun.</p>
  </details>
  <details>
  <summary><h3>C. Uji metrisasi pada topologi urutan non-baku</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — C. Uji metrisasi pada topologi urutan non-baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek metrisabilitas pada garis panjang (long line) dan persegi satuan leksikografis [0, 1] × [0, 1].</p>
  <h4>Poin bahasan</h4><p>Persegi leksikografis: kompak T₂ namun tak second-countable/tak metrisabel; alasan separabilitas gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi satuan dengan urutan leksikografis [0, 1]² bersifat kompak Hausdorff dan first-countable tetapi tidak separabel sehingga gagal metrisabel (Steen dan Seebach, 1995, Bagian II, Contoh 48).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rantai implikasi untuk ruang kompak: kompak + metrisabel ⇒ second-countable ⇒ separabel; tunjukkan ada tak terhitung banyak terbuka saling lepas {x} × (0, 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, 1]² leksikografis, keluarga {{x} × (0, 1) : x ∈ [0, 1]} berisi tak terhitung banyak himpunan terbuka saling lepas; tidak ada subhimpunan terhitung yang bisa memotong semuanya, sehingga tak separabel dan gagal metrisabel! Latihan: Gunakan argumen serupa untuk memeriksa apakah [0, 1] × {0, 1} leksikografis metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Membongkar batas metrisasi ruang kompak.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan contoh urutan leksikografis dari Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat kompak + Hausdorff + first-countable sudah otomatis cukup untuk menjamin metrisabel.</p>
  </details>
  <details>
  <summary><h3>D. Menangani ruang gabungan lepas (disjoint union)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — D. Menangani ruang gabungan lepas (disjoint union).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa gabungan lepas tak terhitung dari ruang-ruang metrisabel tetap metrisabel.</p>
  <h4>Poin bahasan</h4><p>Gabungan lepas ⨆ X_α; tiap X_α terbuka dan metrisabel; syarat Smirnov terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Gabungan lepas sebarang koleksi ruang metrisabel selalu metrisabel karena bersifat Hausdorff, parakompak, dan lokal metrisabel (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk koleksi terbuka ℬ = ⋃_α ℬ_α; gunakan fakta bahwa tiap X_α terbuka saling lepas untuk memverifikasi parakompak (dan basis σ-lokal-hingga) secara langsung.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan lepas tak terhitung salinan ℝ (yaitu ℝ × ℝ_diskrit) tidak punya basis terhitung (luput dari Urysohn), namun langsung lulus kriteria Smirnov! Latihan: Berikan metrik eksplisit pada gabungan lepas dua ruang metrik (X₁, d₁) dan (X₂, d₂) yang terbatas oleh 1.</p>
  <h4>Batas Cakupan</h4><p>Memperlihatkan keunggulan Smirnov dibanding Urysohn.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan gabungan lepas tak terhitung dari ℝ gagal metrisabel karena tidak separabel.</p>
  </details>
  <details>
  <summary><h3>E. Latihan menulis bukti metrisasi singkat 5 baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — E. Latihan menulis bukti metrisasi singkat 5 baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membiasakan penulisan argumen keputusan metrisabel atau tak metrisabel yang padat, lengkap, dan merujuk tepat satu teorema.</p>
  <h4>Poin bahasan</h4><p>Format 5 baris: ruang, sifat kunci, teorema acuan, verifikasi premis, kesimpulan tegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti metrisasi yang kuat mencantumkan secara eksplisit nama teorema (Urysohn, Nagata-Smirnov, atau Smirnov) dan memverifikasi tiap hipotesisnya tanpa lompatan (Willard, 2004, Bab 7, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dalam urutan baku: (1) sebut ruang X; (2) pilih teorema; (3) verifikasi tiap premis dengan 1 alasan; (4) tarik kesimpulan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;X = ℝ × S¹ metrisabel sebab (1) T₂, (2) second-countable (produk dua ruang second-countable), dan (3) regular (produk dua ruang metrisabel); menurut teorema Urysohn, X metrisabel.&#x27; Latihan: Tulis bukti 5 baris serupa untuk menyatakan bahwa ruang ℝ^ℝ tidak metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Standar penyajian jawaban latihan.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Bab 14 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;jelas metrisabel karena mirip ℝ&#x27; tanpa memverifikasi premis teorema.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Metrisasi dan aksioma separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara presisi sejauh mana aksioma separasi T₀, T₁, T₂, regular (T₃), normal (T₄), dan normal sempurna berperan dalam metrisabilitas.</p>
  <details>
  <summary><h3>A. Mengapa T₁ dan regular wajib, tetapi tidak cukup</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — A. Mengapa T₁ dan regular wajib, tetapi tidak cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperjelas posisi T₃ dalam teorema metrisasi sekaligus menampilkan ruang T₃ yang gagal metrisabel.</p>
  <h4>Poin bahasan</h4><p>T₃ = regular + T₁; contoh penyangkal: garis Sorgenfrey ℝ_l; apa yang hilang dari T₃.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang metrisabel memenuhi T₃ dan T₄, namun bahkan sifat normal (T₄) tidak cukup menjamin metrisabilitas (Munkres, 2000, Bab 4, §31–§32).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan saksi standar untuk memutus implikasi terbalik: tunjukkan ℝ_l lulus T₃ dan T₄ tetapi gagal mempunyai basis σ-lokal-hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝ_l memenuhi T₁, T₂, T₃, dan T₄ secara penuh, tetapi gagal metrisabel karena tak memiliki basis terhitung walau separabel. Latihan: Mengapa ruang {0, 1}^ℝ yang kompak Hausdorff (sehingga T₄!) juga tetap gagal metrisabel?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas regularitas mutlak lanjut (Urysohn lengkap).</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.B dan Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;T₄ sudah cukup untuk metrisasi&#x27; (tercampur dengan Urysohn yang butuh second-countable!).</p>
  </details>
  <details>
  <summary><h3>B. Menguji metrisabilitas dengan sifat T₄ dan normalitas sempurna</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — B. Menguji metrisabilitas dengan sifat T₄ dan normalitas sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa dalam ruang metrik setiap himpunan tertutup merupakan irisan terhitung himpunan terbuka (G_δ).</p>
  <h4>Poin bahasan</h4><p>Himpunan tertutup F = ⋂_{n≥1} U_n dengan U_n = {x : d(x, F) kurang dari 1/n}; sifat perfectly normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ruang metrik (X, d), setiap himpunan tertutup F merupakan himpunan G_δ karena F = ⋂_{n=1}^∞ {x ∈ X : d(x, F) kurang dari 1/n} (Munkres, 2000, Bab 4, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menolak metrisabilitas suatu ruang normal, periksa apakah ada satu singleton atau himpunan tertutup F yang gagal ditulis sebagai irisan terhitung himpunan terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang [0, ω₁] dengan topologi urutan, titik {ω₁} tertutup namun bukan G_δ (irisan terhitung selang terbuka di sekitar ω₁ masih memuat titik α lebih awal dari ω₁!); akibatnya [0, ω₁] langsung terbukti tak metrisabel! Latihan: Tunjukkan bahwa {0} pada ℝ baku merupakan himpunan G_δ.</p>
  <h4>Batas Cakupan</h4><p>Sifat G_δ digunakan sebagai alat eliminasi negatif.</p>
  <h4>Keterkaitan</h4><p>Memperkaya daftar alat uji pada Bab 11 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang kompak Hausdorff otomatis memiliki setiap singleton berbentuk G_δ.</p>
  </details>
  <details>
  <summary><h3>C. Ruang Moore dan batas normalitas (pengenalan)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — C. Ruang Moore dan batas normalitas (pengenalan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui sekilas mengapa syarat normalitas tidak bisa dibuang begitu saja dalam karakterisasi metrisasi.</p>
  <h4>Poin bahasan</h4><p>Ruang Moore: developable + regular; kaitan normal + Moore; intuisi bidang gelembung.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah ruang regular disebut metrisabel jika dan hanya jika bersifat normal dan memiliki basis khusus tertentu (koleksi σ-lokal-hingga), sedangkan bidang Nemytskii (bubble plane) regular namun gagal normal (Steen dan Seebach, 1995, Bagian II, Contoh 82).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan catatan batas: sifat regular + first-countable + separabel sekalipun tidak menjamin normalitas maupun metrisabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang Nemytskii (setengah bidang atas tertutup dengan bola menyinggung sumbu-x) bersifat regular, first-countable, dan separabel, tetapi gagal normal karena sumbu-x diskrit tertutup berukuran c! Latihan: Bandingkan sifat separabel + first-countable pada ℝ_l vs bidang Nemytskii.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengenalan konseptual tanpa teori aksioma himpunan lanjut.</p>
  <h4>Keterkaitan</h4><p>Memberi konteks mengapa syarat separasi dan basis harus berpasangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira separabilitas + regularitas sudah cukup untuk menghasilkan ruang normal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Hausdorff pada parakompak (Teorema Smirnov)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — D. Peran Hausdorff pada parakompak (Teorema Smirnov).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan mengapa syarat Hausdorff pada Teorema Smirnov tak boleh dihilangkan.</p>
  <h4>Poin bahasan</h4><p>Ruang tak-T₂ bisa lokal metrisabel dan parakompak; contoh garis dengan dua titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis real dengan dua titik asal bersifat lokal Euclidean (sehingga lokal metrisabel) dan mempunyai basis terhitung, tetapi gagal Hausdorff sehingga gagal metrisabel (Munkres, 2000, Bab 5, §36).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap titik pada ruang lokal Euclidean, cek apakah dua titik berbeda tetap terpisah oleh terbuka lepas; jika ada sepasang titik kembar tak terpisah, tolak metrisabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis dengan dua titik asal 0_a dan 0_b, setiap lingkungan terbuka 0_a selalu beririsan dengan setiap lingkungan terbuka 0_b di sekitar titik positif/negatif kecil; jadi T₂ dan metrisasi gagal! Latihan: Mengapa ruang ini tetap memenuhi syarat T₁ meskipun gagal T₂?</p>
  <h4>Batas Cakupan</h4><p>Penekanan khusus pada syarat T₂ di Smirnov.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6.B dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat &#x27;lokal Euclidean&#x27; otomatis membuat seluruh ruang menjadi Hausdorff.</p>
  </details>
  <details>
  <summary><h3>E. Latihan meranking kekuatan sifat pemisahan untuk metrisasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — E. Latihan meranking kekuatan sifat pemisahan untuk metrisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan implikasi dari sifat terlemah (T₀) hingga terkuat (metrisabel) sambil menempatkan contoh penyangkal di tiap celah.</p>
  <h4>Poin bahasan</h4><p>Rantai T₀ ← T₁ ← T₂ ← T₃ ← T₄ ← metrisabel; satu saksi penyangkal per panah balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap panah pada rantai Metrisabel ⇒ T₄ ⇒ T₃ ⇒ T₂ ⇒ T₁ ⇒ T₀ bersifat satu arah tegas tanpa ekuivalensi balik (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap celah antara tingkat k dan tingkat k + 1, tuliskan tepat satu nama ruang yang memenuhi tingkat k namun menggagalkan tingkat k + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh celah T₃ vs T₄: bidang Sorgenfrey ℝ_l² (regular tapi tak normal); celah T₄ vs metrisabel: [0, ω₁] (kompak normal tapi bukan G_δ di ω₁). Latihan: Lengkapi saksi penyangkal untuk celah T₀ vs T₁ dan T₁ vs T₂.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan diagram pemisahan tanpa masuk T₃½ lanjut.</p>
  <h4>Keterkaitan</h4><p>Mengikat materi Buku 17 ke dalam konteks metrisasi Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menukar arah implikasi sehingga mengira T₄ menyiratkan metrisabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Metrisasi dan aksioma keterbilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan antara first-countable, second-countable, separabel, Lindelöf, dan basis σ-lokal-hingga dalam konteks ruang metrisabel.</p>
  <details>
  <summary><h3>A. Ekuivalensi tiga sifat keterbilangan pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — A. Ekuivalensi tiga sifat keterbilangan pada ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hasil klasik bahwa di ruang metrik, second-countable, separabel, dan Lindelöf saling ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Second-countable ⇔ separabel ⇔ Lindelöf di ruang metrik; gagal di ruang non-metrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap ruang metrisabel, sifat terhitung kedua (second-countable), separabel, dan Lindelöf seluruhnya ekuivalen (Willard, 2004, Bab 5, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk arah separabel ⇒ second-countable: ambil himpunan padat terhitung D lalu bentuk koleksi terhitung {B(d, 1/n) : d ∈ D, n ∈ ℕ} dan buktikan membentuk basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ baku, ℚ padat terhitung sehingga bola berpusat di ℚ dengan jari-jari 1/n membentuk basis terhitung. Pada ruang diskrit tak terhitung (ℝ, P(ℝ)), ketiganya gagal secara serentak! Latihan: Mengapa pada ℝ_l sifat separabel tetap Ya tetapi second-countable bernilai Tidak?</p>
  <h4>Batas Cakupan</h4><p>Hanya membutuhkan definisi metrik dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi penyaring terkuat bagi ruang separabel non-metrisabel seperti ℝ_l.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan ekuivalensi &#x27;separabel ⇔ second-countable&#x27; di luar kelas ruang metrik.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa ruang separabel dengan basis σ-lokal-hingga wajib second-countable</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — B. Mengapa ruang separabel dengan basis σ-lokal-hingga wajib second-countable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika X separabel dan punya basis ℬ = ⋃ℬ_n σ-lokal-hingga, maka setiap ℬ_n wajib terhitung.</p>
  <h4>Poin bahasan</h4><p>Himpunan padat terhitung D; tiap B ∈ ℬ_n tak kosong memuat d ∈ D; tiap d hanya di berhingga B ∈ ℬ_n.</p>
  <h4>Definisi &amp; notasi</h4><p>Di ruang separabel dengan himpunan padat terhitung D, setiap koleksi lokal hingga himpunan terbuka tak kosong paling banyak beranggotakan terhitung banyak himpunan (Munkres, 2000, Bab 6, §40).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan tiap B ∈ ℬ_n tak kosong ke satu titik d ∈ D ∩ B; karena ℬ_n lokal hingga, setiap d ∈ D paling banyak memiliki berhingga banyak prapeta, sehingga |ℬ_n| terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ℚ padat terhitung di ℝ_l, maka bila ℝ_l punya basis σ-lokal-hingga, basis tersebut pasti terhitung — mustahil! Jadi ℝ_l gagal Nagata-Smirnov dalam dua baris bukti! Latihan: Gunakan langkah serupa untuk membuktikan bahwa ruang diskrit tak terhitung tidak separabel.</p>
  <h4>Batas Cakupan</h4><p>Bukti sangat ringkas namun berdampak besar.</p>
  <h4>Keterkaitan</h4><p>Digunakan berulang pada Bab 5.E, Bab 14, dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan syarat &#x27;himpunan terbuka tak kosong&#x27; (karena ∅ tidak memuat elemen D).</p>
  </details>
  <details>
  <summary><h3>C. Peran first-countable sebagai syarat perlu minimal</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — C. Peran first-countable sebagai syarat perlu minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana ketiadaan basis lokal terhitung di satu titik saja sudah menggugurkan metrisabilitas.</p>
  <h4>Poin bahasan</h4><p>Bola {B(x, 1/n)} adalah basis lokal terhitung; uji produk tak terhitung ℝ^I; uji titik ω₁.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang metrisabel bersifat terhitung pertama (first-countable); maka ketiadaan basis lokal terhitung di satu titik langsung menolak metrisabilitas (Munkres, 2000, Bab 4, §30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih satu titik khusus x₀, andaikan ada basis lokal terhitung {U_n}, lalu konstruksikan satu lingkungan terbuka W memuat x₀ yang gagal memuat semua U_n (argumen diagonal).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ^ℝ (titik-demi-titik), andaikan fungsi nol 0 punya basis lokal terhitung {U_n}; tiap U_n hanya membatasi berhingga koordinat F_n ⊂ ℝ, maka pilih t ∉ ⋃F_n dan lingkungan W = {f : |f(t)| kurang dari 1} tak memuat satu pun U_n! Latihan: Terapkan argumen sama pada titik ω₁ di ruang [0, ω₁].</p>
  <h4>Batas Cakupan</h4><p>Argumen diagonal paling efektif menolak metrisasi.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Buku 19 (konvergensi titik-demi-titik).</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang yang gagal second-countable pasti otomatis gagal first-countable (salah: ℝ_d dan ℝ_l!).</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan Lindelöf + regular vs Nagata-Smirnov</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — D. Perbandingan Lindelöf + regular vs Nagata-Smirnov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dua kesimpulan kuat dari sifat Lindelöf + regular (menghasilkan parakompak) vs second-countable + regular (menghasilkan metrisabel).</p>
  <h4>Poin bahasan</h4><p>Lindelöf + regular ⇒ parakompak (belum tentu metrisabel); contoh ℝ_l.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis Sorgenfrey ℝ_l bersifat regular dan Lindelöf (sehingga parakompak), namun tetap tidak metrisabel karena gagal second-countable (Steen dan Seebach, 1995, Bagian II, Contoh 51).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah ruang memiliki basis terhitung (kuat → metrisabel) atau hanya sifat subliputan terhitung (lebih lemah → parakompak saja).</p>
  <h4>Contoh &amp; latihan</h4><p>Garis real ℝ_baku memenuhi keduanya; ℝ_l hanya memenuhi Lindelöf tanpa second-countable, sehingga berhenti di tingkat parakompak saja. Latihan: Tentukan status (Lindelöf, second-countable, metrisabel) bagi ruang ℝ dengan topologi kofinit.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas halus antara Lindelöf dan second-countable.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 3.E dan Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang Lindelöf yang regular pasti bersifat metrisabel.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memilah ruang melalui tabel keterbilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — E. Latihan memilah ruang melalui tabel keterbilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan latihan penyaringan empat ruang uji berdasarkan kombinasi first-countable, second-countable, separabel, dan Lindelöf.</p>
  <h4>Poin bahasan</h4><p>Empat ruang uji: ℝ_baku, ℝ_d, ℝ_l, dan ℝ^ℝ; prediksi langsung metrisabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi &#x27;separabel = Ya&#x27; dan &#x27;second-countable = Tidak&#x27; secara otomatis menjamin ruang tersebut tidak metrisabel (Willard, 2004, Bab 5, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi matriks 4 ruang × 4 sifat keterbilangan, lalu tandai baris mana yang gagal memenuhi ekuivalensi Bab 9.A untuk langsung divonis tak metrisabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris ℝ_l: first=Ya, second=Tidak, separabel=Ya, Lindelöf=Ya → langsung tak metrisabel! Baris ℝ^ℝ: first=Tidak → langsung tak metrisabel! Latihan: Tambahkan baris ke-5 untuk ruang ℓ² dan baris ke-6 untuk [0, 1]² leksikografis.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis bab keterbilangan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tabel lengkap Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menilai ℝ_d tak metrisabel hanya karena keempat sifat keterbilangannya bernilai Tidak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Parakompak dan partisi kesatuan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberi pengantar ringan tentang hubungan antara sifat parakompak dan eksistensi partisi kesatuan (tanpa mengambil alih penerapan geometris Buku 14).</p>
  <details>
  <summary><h3>A. Definisi partisi kesatuan yang tunduk pada liputan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — A. Definisi partisi kesatuan yang tunduk pada liputan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan syarat tiga butir partisi kesatuan {φ_α} yang terikat pada liputan terbuka 𝒰 = {U_α}.</p>
  <h4>Poin bahasan</h4><p>Nilai 0 ≤ φ_α(x) ≤ 1; supp(φ_α) ⊆ U_α; lokal hingga dan Σ φ_α(x) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi kesatuan kontinu yang tunduk pada liputan terbuka {U_α} dari X adalah keluarga fungsi kontinu φ_α: X → [0, 1] dengan supp(φ_α) ⊆ U_α, koleksi dukungan lokal hingga, dan Σ_α φ_α(x) = 1 (Munkres, 2000, Bab 6, §41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi empat butir secara berurutan: (1) kontinuitas dan rentang [0, 1]; (2) inklusi dukungan cl{x : φ_α(x) positif} ⊆ U_α; (3) sifat lokal hingga dukungan; (4) jumlah titik demi titik tepat 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, dua fungsi linear sepotong-sepotong φ₁(x) = max(0, min(1, 1 − x)) dan φ₂(x) = 1 − φ₁(x) membentuk partisi kesatuan halus untuk liputan U₁ = (−∞, 1) dan U₂ = (0, ∞)! Latihan: Hitung nilai φ₁(0,3) + φ₂(0,3) dan periksa dukungan masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Penerapan pada integral dan manifold diferensial adalah milik Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat struktural terpenting dari sifat parakompak.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa penutup dukungan (closure of support), bukan hanya {φ_α positif}, harus termuat di U_α.</p>
  </details>
  <details>
  <summary><h3>B. Teorema penyetaraan parakompak dengan partisi kesatuan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — B. Teorema penyetaraan parakompak dengan partisi kesatuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa keberadaan partisi kesatuan untuk setiap liputan terbuka menjadi ciri khas ruang parakompak Hausdorff.</p>
  <h4>Poin bahasan</h4><p>Parakompak + T₂ ⇒ ada partisi kesatuan; penyusunan lewat penyusutan liputan (shrinking lemma).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika X adalah ruang parakompak Hausdorff, maka untuk setiap liputan terbuka {U_α} dari X terdapat partisi kesatuan kontinu yang tunduk padanya (Munkres, 2000, Bab 6, Teorema 41.7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur konstruksi: haluskan {U_α} menjadi {V_α} lokal hingga; susutkan menjadi {W_α} dengan cl(W_α) ⊆ V_α; bentuk fungsi Urysohn ψ_α bernilai 1 di W_α dan 0 di luar V_α; lalu bagi dengan jumlah lokal hingga Σ ψ_β.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena {V_α} lokal hingga, di sekitar tiap titik x hanya berhingga banyak ψ_β(x) yang tak nol, sehingga penyebut Σ ψ_β(x) kontinu dan bernilai positif (≥ 1)! Latihan: Mengapa penjumlahan Σ ψ_β tidak mungkin divergen di ruang parakompak?</p>
  <h4>Batas Cakupan</h4><p>Hanya memaparkan gagasan pembuktian; aplikasi lanjut ada di Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4.A (normalitas) dengan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi ψ_α sudah langsung berjumlah 1 tanpa proses normalisasi pembagian.</p>
  </details>
  <details>
  <summary><h3>C. Membentuk fungsi penjumlahan lokal hingga di ruang parakompak</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — C. Membentuk fungsi penjumlahan lokal hingga di ruang parakompak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa sifat lokal hingga menjamin bahwa penjumlahan fungsi kontinu tetap berupa fungsi kontinu.</p>
  <h4>Poin bahasan</h4><p>Penjumlahan berhingga lokal; tidak perlu uji konvergensi seragam Weierstrass; contoh pada ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika {f_α} adalah keluarga fungsi kontinu real pada X dengan dukungan lokal hingga, maka jumlah f(x) = Σ_α f_α(x) terdefinisi baik dan kontinu di seluruh X (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan f kontinu di x₀, ambil lingkungan terbuka U yang hanya memotong berhingga banyak dukungan supp(f_α); pada U, f tepat sama dengan jumlah berhingga fungsi kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, jika f_n(x) adalah fungsi segitiga tinggi 1 di [n − 1, n + 1], di sekitar x = 2,5 hanya f₂ dan f₃ yang aktif sehingga f(x) = f₂(x) + f₃(x) otomatis kontinu! Latihan: Cek nilai Σ f_n(2,5) jika f_n(x) = max(0, 1 − |x − n|).</p>
  <h4>Batas Cakupan</h4><p>Dasar teknis mengapa partisi kesatuan bekerja di ruang parakompak.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan ringan bagi Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah tak hingga fungsi kontinu selalu membutuhkan uji deret seragam.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan singkat menuju pemakaian di Buku 14</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — D. Jembatan singkat menuju pemakaian di Buku 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara jelas batas materi antara definisi topologis partisi kesatuan di Buku 18 dan penggunaannya pada manifold di Buku 14.</p>
  <h4>Poin bahasan</h4><p>Buku 18: keberadaan kontinu pada parakompak; Buku 14: partisi mulus C^∞ dan integral global.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada manifold diferensial, partisi kesatuan mulus dipakai untuk menambal struktur lokal (seperti metrik Riemannian) menjadi struktur global (Munkres, 2000, Bab 6, §41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai dua tingkat: cukup buktikan keberadaan kontinu lewat Urysohn dan parakompak di Buku 18; serahkan kelancaran C^∞ dan integrasi ke Buku 14.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh jembatan: untuk menyusun jarak Riemannian di S¹ atau T², kita menambal metrik lokal memakai partisi kesatuan yang dijamin ada oleh sifat parakompak. Latihan: Sebutkan satu alasan mengapa sifat Hausdorff dan lokal hingga tetap dibutuhkan di Buku 14.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas cakupan eksplisit terhadap Buku 14.</p>
  <h4>Keterkaitan</h4><p>Menutup benang merah antara Bab 3, 6, dan Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan teorema Stokes atau integrasi manifold secara panjang di dalam Buku 18.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membangun partisi kesatuan dua fungsi pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — E. Latihan membangun partisi kesatuan dua fungsi pada ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan eksplisit dua atau tiga fungsi segitiga/trapesium yang membentuk partisi kesatuan pada selang atau garis ℝ.</p>
  <h4>Poin bahasan</h4><p>Liputan {(−∞, 2), (0, ∞)}; rumus fungsi φ₁, φ₂; cek dukungan dan jumlah = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua himpunan terbuka U₁, U₂ yang meliput [a, b], konstruksi φ₁(x) = d(x, U₁ᶜ) / (d(x, U₁ᶜ) + d(x, U₂ᶜ)) selalu menghasilkan partisi kesatuan kontinu (Munkres, 2000, Bab 6, §41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak ke masing-masing komplemen U₁ᶜ dan U₂ᶜ, jumlahkan di penyebut, lalu verifikasi nilai di batas dan di tengah daerah tumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk U₁ = (−∞, 2) dan U₂ = (0, ∞), pada [0, 2] diperoleh φ₁(x) = (2 − x)/2 dan φ₂(x) = x/2; di x = 0,5 bernilai 0,75 dan 0,25 (jumlah 1!). Latihan: Susun partisi kesatuan tiga fungsi untuk liputan {(−∞, 1), (0, 2), (1, ∞)} di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Contoh berhitung sederhana satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Membuat konsep abstrak Bab 10.A terasa konkret.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi penyebut tidak pernah bernilai nol di mana pun pada X.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel syarat metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum seluruh kriteria metrisasi dan ruang uji klasik dalam satu tabel keputusan yang mudah dipindai.</p>
  <details>
  <summary><h3>A. Merumuskan kolom kriteria, separasi, keterbilangan, dan status</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — A. Merumuskan kolom kriteria, separasi, keterbilangan, dan status.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan lima kolom tabel: Ruang/Teorema, Separasi, Keterbilangan/Basis, Parakompak, dan Metrisabel.</p>
  <h4>Poin bahasan</h4><p>Struktur 5 kolom baku; label tegas Ya/Tidak; keterangan syarat khusus.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyajian tabular memetakan tepat kombinasi premis mana yang cukup untuk menyimpulkan metrisabilitas dan mana yang gagal (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun header 5 kolom konsisten dan wajibkan setiap baris mengisi keterangan kondisi ukuran/indeks bila relevan (seperti |I| terbilang vs tak terhitung).</p>
  <h4>Contoh &amp; latihan</h4><p>Baris acuan: Urysohn | T₁ + regular | Second-countable | Ya (otomatis) | Ya. Latihan: Susun baris kerangka serupa untuk teorema Nagata-Smirnov dan teorema Smirnov.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Berlanjut langsung ke pengisian baris di 11.B–11.C.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kolom Parakompak sehingga perbedaan Smirnov vs Urysohn menjadi kabur.</p>
  </details>
  <details>
  <summary><h3>B. Mengisi baris tiga teorema metrisasi utama</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — B. Mengisi baris tiga teorema metrisasi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melengkapi baris perbandingan antara Urysohn, Nagata-Smirnov, Bing, dan Smirnov.</p>
  <h4>Poin bahasan</h4><p>Urysohn (T₃ + C₂), Nagata-Smirnov (T₃ + σ-lokal-hingga), Bing (T₃ + σ-diskrit), Smirnov (T₂ + parakompak + lokal metrisabel).</p>
  <h4>Definisi &amp; notasi</h4><p>Keempat teorema metrisasi klasik ini seluruhnya memberikan syarat cukup, sementara tiga terakhir juga bersifat perlu (Munkres, 2000, Bab 6, §40–§42; Willard, 2004, Bab 7, §23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Beri tanda &#x27;(⇔)&#x27; untuk kriteria perlu-cukup dan tanda &#x27;(⇒)&#x27; untuk Urysohn agar arah implikasi terbaca dalam sekejap.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Smirnov (⇔): T₂ | lokal metrisabel | parakompak = Ya | Metrisabel = Ya. Baris Urysohn (⇒): T₁ + regular | second-countable | otomatis Ya | Metrisabel = Ya. Latihan: Tandai teorema mana yang dapat membuktikan ruang diskrit ℝ metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Hanya empat teorema standar buku teks.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat mengerjakan Bab 14–16.</p>
  <h4>Kesalahan umum</h4><p>Menulis tanda (⇔) pada teorema Urysohn padahal ruang diskrit tak terhitung menyangkal arah sebaliknya.</p>
  </details>
  <details>
  <summary><h3>C. Mengisi baris enam ruang uji klasik</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — C. Mengisi baris enam ruang uji klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan ℝ_baku, ℝ_d (tak terhitung), ℝ_l, ℝ_l², [0, ω₁], dan ℝ^ℝ dalam satu tabel seragam.</p>
  <h4>Poin bahasan</h4><p>Enam baris ruang terkenal; status T₃/T₄, keterbilangan, parakompak, dan metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Enam ruang uji klasik ini meliputi seluruh kombinasi utama keberhasilan dan kegagalan kriteria metrisasi (Steen dan Seebach, 1995, Bagian II).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi keenam baris memakai hasil Bab 3–9 lalu cek konsistensi terhadap implikasi Metrisabel ⇒ Parakompak T₂ ⇒ T₄ ⇒ T₃.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris ℝ_l: T₄ = Ya | first + separabel (bukan C₂) | Parakompak = Ya | Metrisabel = Tidak. Baris ℝ_l²: T₃ = Ya, T₄ = Tidak | separabel | Parakompak = Tidak | Metrisabel = Tidak. Latihan: Lengkapi baris untuk [0, 1]² leksikografis.</p>
  <h4>Batas Cakupan</h4><p>Memadatkan hasil separasi dan keterbilangan ke satu halaman.</p>
  <h4>Keterkaitan</h4><p>Menjadi bank saksi penyangkal utama di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis ℝ_l² sebagai parakompak karena menyangka sifat parakompak turun ke produk.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi konsistensi baris dengan implikasi umum</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — D. Verifikasi konsistensi baris dengan implikasi umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit setiap baris tabel agar mematuhi aturan logis seperti Metrisabel ⇒ T₄, Metrisabel ⇒ Parakompak, dan Separabel + σ-lokal-hingga ⇒ C₂.</p>
  <h4>Poin bahasan</h4><p>Daftar cek 4 implikasi; deteksi cepat kesalahan ketik tabel; validasi akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris tabel sah wajib mematuhi rantai Metrisabel ⇒ Parakompak Hausdorff ⇒ Normal ⇒ Regular ⇒ Hausdorff (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tiap baris dari kolom paling kanan (Metrisabel): bila tertulis Ya, pastikan T₂, Parakompak, T₄, dan Lokal Metrisabel semuanya Ya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ada baris menulis &#x27;Metrisabel = Ya, Parakompak = Tidak&#x27;, pemeriksaan langsung menolak karena melanggar teorema Stone. Latihan: Cek konsistensi implikasi pada baris ℝ^ℝ (separabel = Ya, first-countable = Tidak).</p>
  <h4>Batas Cakupan</h4><p>Prosedur audit konsistensi tabel.</p>
  <h4>Keterkaitan</h4><p>Menjaga keakuratan seluruh rujukan Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Mengisi kolom secara independen tanpa mengecek keterkaitan antar kolom.</p>
  </details>
  <details>
  <summary><h3>E. Latihan memakai tabel untuk mematahkan dugaan salah</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — E. Latihan memakai tabel untuk mematahkan dugaan salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan satu pemindaian baris tabel guna menolak dugaan umum tentang metrisasi dan parakompak.</p>
  <h4>Poin bahasan</h4><p>Dugaan &#x27;normal + separabel ⇒ metrisabel&#x27;; &#x27;parakompak + lokal kompak ⇒ metrisabel&#x27;; cari saksi di tabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemindaian tabel premis=Ya dan konklusi=Tidak adalah cara tercepat menemukan contoh penyangkal sah dalam topologi umum (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis premis P dan konklusi Q dari pernyataan, lalu cari baris di 11.C yang memiliki P = Ya dan Q = Tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dugaan: &#x27;Setiap ruang normal, first-countable, Lindelöf, dan separabel bersifat metrisabel.&#x27; Baris ℝ_l langsung mematahkannya! Latihan: Cari baris penyangkal untuk dugaan &#x27;Setiap ruang kompak Hausdorff bersifat metrisabel&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Latihan penalaran berbasis tabel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan Bab 12 dan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan waktu mencoba membuktikan dugaan yang sebenarnya punya contoh penyangkal di tabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima kekeliruan paling sering muncul saat mempelajari teorema metrisasi dan ruang parakompak beserta cara meluruskannya.</p>
  <details>
  <summary><h3>A. Menganggap gagal syarat Urysohn berarti tak metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — A. Menganggap gagal syarat Urysohn berarti tak metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kekeliruan logika yang memperlakukan hipotesis Urysohn sebagai syarat perlu.</p>
  <h4>Poin bahasan</h4><p>Urysohn hanya satu arah (⇒); contoh tandingan (ℝ, P(ℝ)) metrisabel tak separabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan sifat second-countable tidak membatalkan metrisabilitas; contoh utamanya adalah ruang diskrit tak terhitung (Munkres, 2000, Bab 4, §34).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila basis terhitung gagal, jangan langsung menulis &#x27;tak metrisabel&#x27; — beralihlah menguji basis σ-lokal-hingga (Nagata-Smirnov) atau sifat parakompak + lokal metrisabel (Smirnov).</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝ × [0, 1] dengan topologi diskrit pada faktor pertama tidak punya basis terhitung, namun jelas metrisabel lewat d((x, s), (y, t)) = min(1, |s − t|) bila x = y dan 1 bila x ≠ y. Latihan: Jelaskan perbedaan logika antara &#x27;(A ⇒ B) gagal A&#x27; dengan &#x27;(A ⇔ B) gagal A&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Meluruskan miskonsepsi logika implikasi paling populer.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.C dan Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;karena X tidak second-countable maka X tidak metrisabel&#x27;.</p>
  </details>
  <details>
  <summary><h3>B. Mengira parakompak selalu tahan terhadap produk atau subruang</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — B. Mengira parakompak selalu tahan terhadap produk atau subruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan perilaku parakompak yang kuat (subruang tertutup, produk dengan kompak) dari yang gagal (subruang terbuka, produk umum).</p>
  <h4>Poin bahasan</h4><p>Saksi gagal produk: ℝ_l × ℝ_l; saksi gagal subruang terbuka: papan Tychonoff terpotong.</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari kekompakan dan metrisabilitas, sifat parakompak gagal bertahan pada hasil kali dua ruang parakompak maupun pada subruang terbuka umum (Steen dan Seebach, 1995, Bagian II, Contoh 84 dan 86).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum mewariskan status parakompak, cek selalu apakah subruangnya tertutup atau faktor produknya kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bidang Sorgenfrey ℝ_l × ℝ_l dibangun dari dua garis parakompak namun tidak lagi parakompak karena gagal normal. Latihan: Sebutkan satu perubahan kecil pada faktor kedua agar produk bersama ℝ_l kembali parakompak.</p>
  <h4>Batas Cakupan</h4><p>Penekanan khusus pada batasan pewarisan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan Bab 4.B–4.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira parakompak berperilaku persis sama seperti kompak di bawah operasi produk.</p>
  </details>
  <details>
  <summary><h3>C. Mencampuradukkan lokal hingga dan point-finite</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — C. Mencampuradukkan lokal hingga dan point-finite.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara tajam perbedaan antara memotong berhingga di satu lingkungan U vs hanya memuat titik x di berhingga anggota.</p>
  <h4>Poin bahasan</h4><p>Point-finite lebih lemah; contoh penyangkal {(1/(n+1), 1/n)}; kegagalan rumus cl(⋃A) = ⋃cl(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap koleksi lokal hingga pasti point-finite, tetapi koleksi saling lepas {(1/(n+1), 1/n) : n ≥ 1} di ℝ bersifat point-finite tanpa lokal hingga (Munkres, 2000, Bab 6, §39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sifat lokal hingga wajib mencari satu lingkungan terbuka U_x di sekitar x (bukan sekadar mengecek titik x saja).</p>
  <h4>Contoh &amp; latihan</h4><p>Titik x = 0 tidak berada di satu pun selang terbuka (1/(n+1), 1/n), tetapi setiap lingkungan terbuka (−ε, ε) memotong tak hingga banyak selang tersebut! Latihan: Beri satu contoh koleksi terbuka pada ℝ yang meliput seluruh ℝ, point-finite, namun gagal lokal hingga.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan kuantifikasi lingkungan terbuka.</p>
  <h4>Keterkaitan</h4><p>Melindungi bukti Bab 2 dan Bab 4.A dari cacat logika.</p>
  <h4>Kesalahan umum</h4><p>Mengira bukti &#x27;x hanya ada di dua selang&#x27; sudah membuktikan koleksi lokal hingga.</p>
  </details>
  <details>
  <summary><h3>D. Mengira lokal metrisabel tanpa T₂ atau parakompak sudah cukup</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — D. Mengira lokal metrisabel tanpa T₂ atau parakompak sudah cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan sepasang saksi terpisah: garis dua titik asal (gagal T₂) dan garis panjang (gagal parakompak).</p>
  <h4>Poin bahasan</h4><p>Dua syarat global wajib pada Smirnov; peran masing-masing dalam mencegah patologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Smirnov membutuhkan kedua syarat global — Hausdorff dan parakompak — karena garis dua titik asal gagal T₂ sementara garis panjang gagal parakompak (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketika mengklaim ruang lokal Euclidean metrisabel, selalu lampirkan bukti terpisah untuk (1) sifat Hausdorff dan (2) sifat parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Garis panjang lokal homeomorfik ke ℝ di setiap titiknya dan bahkan bersifat normal Hausdorff, tetapi gagal parakompak sehingga tidak mungkin diberi satu metrik global. Latihan: Tentukan syarat mana dari Smirnov yang gagal pada garis dengan dua titik asal.</p>
  <h4>Batas Cakupan</h4><p>Memastikan penggunaan Smirnov tidak pincang.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.B dan Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap ruang yang &#x27;di mana-mana mirip ℝⁿ&#x27; otomatis metrisabel.</p>
  </details>
  <details>
  <summary><h3>E. Mengira metrik pada ruang separabel tak harus konsisten dengan G_δ</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — E. Mengira metrik pada ruang separabel tak harus konsisten dengan G_δ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan saat mengklaim ruang kompak non-metrisabel seperti [0, ω₁] bisa dimetrisasi hanya karena T₄ dan terhubung.</p>
  <h4>Poin bahasan</h4><p>Cek G_δ untuk himpunan tertutup; cek first-countable; eliminasi cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ruang metrik setiap himpunan tertutup adalah G_δ; karena {ω₁} di [0, ω₁] bukan G_δ, ia langsung terbukti tak metrisabel (Munkres, 2000, Bab 4, §31).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap titik punya basis lokal terhitung dan apakah tiap singleton tertutup merupakan irisan terhitung himpunan terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Di [0, ω₁], jika ⋂(α_n, ω₁] = {ω₁} maka sup(α_n) = β masih lebih awal dari ω₁ (sebab gabungan terhitung ordinal terhitung tetap terhitung!), sehingga β + 1 ikut termuat — kontradiksi! Latihan: Tunjukkan bahwa {0} pada ℝ^ℝ juga gagal menjadi himpunan G_δ.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi senjata eliminasi cepat Bab 8.B.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengkonstruksi metrik pada ruang yang memuat titik dengan karakter tak terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan penutup lokal hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan paket latihan bertingkat untuk menguji sifat lokal hingga, σ-lokal-hingga, koleksi diskrit, dan penghalusan liputan.</p>
  <details>
  <summary><h3>A. Soal koleksi selang pada garis ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — A. Soal koleksi selang pada garis ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji berbagai keluarga selang terbuka dan tertutup di ℝ untuk mengklasifikasikan lokal hingga, diskrit, atau gagal.</p>
  <h4>Poin bahasan</h4><p>Selang seragam, selang menyusut ke 0, selang bersarang, selang bergeser.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan lokal hingga pada ℝ selalu berpusat pada apakah terdapat titik akumulasi dari ujung-ujung selang (Munkres, 2000, Bab 6, §39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap koleksi 𝒜, cari titik kritis x₀; bila tak ada, bangun U_x berjari-jari konstan δ dan hitung jumlah perpotongan maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Uji 𝒜₁ = {(n, n + 3) : n ∈ ℤ} dan 𝒜₂ = {(−1/n, 1/n) : n ≥ 1}. Kunci: 𝒜₁ lokal hingga (U = (x−0,5; x+0,5) memotong maks 4 selang), bukan diskrit; 𝒜₂ gagal lokal hingga di x = 0. Latihan: Uji 𝒜₃ = {(1/(n+1), 1/n) : n ≥ 1} pada ruang bagian X = (0, 1].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan satu dimensi.</p>
  <h4>Keterkaitan</h4><p>Menguji langsung materi Bab 2.A dan 2.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa bahwa membuang titik kritis 0 dari ruang mengubah 𝒜₃ menjadi lokal hingga!</p>
  </details>
  <details>
  <summary><h3>B. Soal koleksi terbuka pada bidang ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — B. Soal koleksi terbuka pada bidang ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai sifat lokal hingga dan penghalusan pada kisi persegi, cakram konsentris, dan strip vertikal.</p>
  <h4>Poin bahasan</h4><p>Kisi persegi terbuka; anulus konsentris; liputan bergantung dua koordinat.</p>
  <h4>Definisi &amp; notasi</h4><p>Di ℝ², penghalusan liputan bola terbuka sering dibentuk dari persegi terbuka berpusat pada kisi terhitung ((1/n)ℤ)² (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan persegi pusat (i, j) dengan setengah sisi r tetap; hitung berapa banyak persegi tetangga yang memotong persegi kecil di sekitar (x, y).</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Koleksi persegi Q_{i,j} = (i − 0,6; i + 0,6) × (j − 0,6; j + 0,6) untuk (i, j) ∈ ℤ². Setiap bola berjari-jari 0,1 memotong paling banyak 2 × 2 = 4 persegi! Jadi lokal hingga. Latihan: Uji apakah koleksi semua cakram berpusat di titik asal {(x, y) : x² + y² kurang dari n²} (n ∈ ℕ) lokal hingga di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi kisi standar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan metrisasi ℝⁿ di Bab 14 dan 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira liputan konsentris tak terbatas (−∞, n) atau cakram jari-jari n bisa lokal hingga.</p>
  </details>
  <details>
  <summary><h3>C. Soal membangun penghalusan terbuka lokal hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — C. Soal membangun penghalusan terbuka lokal hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih keterampilan memotong anggota liputan kasar menjadi penghalusan lokal hingga pada ℝ dan (0, 1).</p>
  <h4>Poin bahasan</h4><p>Memotong dengan anulus terbuka; memanfaatkan keutuhan interval; cek dua syarat penghalusan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk liputan terbuka {U_α} pada ℝ, setiap selang kompak [k, k + 1] dapat ditutupi berhingga banyak anggota yang dipotong dengan (k − 1, k + 2) (Munkres, 2000, Bab 6, §41).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah 1: Pilih dekomposisi kompak lokal hingga {C_k}. Langkah 2: Untuk tiap k, pilih berhingga banyak anggota liputan asli yang menutupi C_k. Langkah 3: Potong tiap anggota dengan pembungkus terbuka I_k.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Haluskan liputan {(−n, n) : n ∈ ℕ} di ℝ. Ambil I_k = (k − 1, k + 2) untuk tiap k ∈ ℤ; setiap I_k termuat dalam (−(|k| + 3), |k| + 3), meliput ℝ, dan lokal hingga (memotong maks 3). Latihan: Bangun penghalusan terbuka lokal hingga untuk liputan {(0, 1 − 1/n) : n ≥ 2} pada ruang (0, 1).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi eksplisit tanpa teorema abstrak.</p>
  <h4>Keterkaitan</h4><p>Memantapkan definisi parakompak Bab 3.A–3.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya memotong interval menjadi berhingga tanpa mengecek apakah tiap potongan termuat dalam anggota liputan asli.</p>
  </details>
  <details>
  <summary><h3>D. Soal membedakan σ-lokal-hingga dan lokal hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — D. Soal membedakan σ-lokal-hingga dan lokal hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan memecah koleksi tak lokal hingga menjadi gabungan terhitung lapisan lokal hingga.</p>
  <h4>Poin bahasan</h4><p>Lapisan 𝒜_n berindeks n ∈ ℕ; verifikasi ⋃𝒜_n = 𝒜; cek sifat lokal hingga per lapisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi seluruh bola terbuka berjari-jari rasional dan berpusat rasional di ℝ tidak lokal hingga, namun menjadi σ-lokal-hingga bila dikelompokkan berdasarkan jari-jari q ∈ ℚ⁺ (Munkres, 2000, Bab 6, §40).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan indeks parameter diskrit (misal jari-jari r = 1/n atau skala kisi 2⁻ⁿ), kelompokkan anggota sesuai indeks, lalu buktikan tiap kelompok sendiri lokal hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Pecah koleksi ℬ = {(k/2ⁿ − 1/2ⁿ, k/2ⁿ + 1/2ⁿ) : k ∈ ℤ, n ∈ ℕ} menjadi lapisan lokal hingga. Tetapkan ℬ_n = {(k/2ⁿ − 1/2ⁿ, k/2ⁿ + 1/2ⁿ) : k ∈ ℤ}; tiap titik hanya dipotong maks 3 selang di ℬ_n! Latihan: Tunjukkan apakah koleksi ℬ tersebut membentuk basis σ-lokal-hingga untuk ℝ baku.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan secara langsung dengan inti bukti Nagata-Smirnov.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.D dan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan dua skala berbeda 2⁻ⁿ dan 2⁻ᵐ ke dalam satu lapisan yang sama sehingga merusak lokal hingga.</p>
  </details>
  <details>
  <summary><h3>E. Pembahasan dan kunci verifikasi lokal hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — E. Pembahasan dan kunci verifikasi lokal hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan format kunci jawaban 3 baris agar uji lokal hingga dan penghalusan selalu terverifikasi lengkap.</p>
  <h4>Poin bahasan</h4><p>Format putusan + saksi lingkungan U_x + batas hitung N (atau titik akumulasi gagal).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim lokal hingga wajib menyebut lingkungan terbuka U_x yang bergantung pada x beserta batas atas berhingga banyaknya perpotongan (Willard, 2004, Bab 7, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 3 baris: (1) Ya/Tidak; (2) bila Ya, rumuskan U_x dan batas atas N; (3) bila Tidak, sebut satu titik gagal x₀ beserta alasan setiap U memuat tak hingga anggota.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci: &#x27;ℬ = {[n, n+1] : n ∈ ℤ} lokal hingga di ℝ sebab untuk tiap x, U_x = (x−0,2; x+0,2) memotong paling banyak 2 selang.&#x27; Latihan: Tuliskan kunci 3 baris serupa untuk menolak lokal hingganya koleksi {[0, 1/n] : n ≥ 1} di [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Standar format jawaban mandiri.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;Ya, lokal hingga&#x27; tanpa merumuskan bentuk lingkungan terbuka U_x.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan kriteria metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan latihan pada pemilihan dan penerapan tepat teorema Urysohn, Nagata-Smirnov, dan Smirnov untuk beragam ruang topologi.</p>
  <details>
  <summary><h3>A. Soal metrisasi memakai Urysohn (ruang separabel)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — A. Soal metrisasi memakai Urysohn (ruang separabel).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kelengkapan verifikasi premis T₁, regular, dan second-countable pada ruang geometris standar.</p>
  <h4>Poin bahasan</h4><p>Tabung S¹ × ℝ; silinder kompak S¹ × [0, 1]; subruang ℚ dan irasional 𝕀.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap subruang dari ruang metrisabel selalu mewarisi sifat T₁, regular, dan second-countable bila ruang induknya second-countable (Munkres, 2000, Bab 4, §30 dan §34).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ketiga premis Urysohn (T₁, regular, basis terhitung) secara terpisah dan sebutkan mengapa masing-masing terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: Buktikan pita Möbius metrisabel. Karena pita Möbius merupakan manifold Hausdorff second-countable (atau tertutup lokal kompak yang diliput dua peta terbuka homeomorfik ke ℝ²), ia memenuhi T₁, regular, dan second-countable → metrisabel via Urysohn! Latihan: Tunjukkan bahwa ruang bilangan irasional 𝕀 metrisabel memakai Urysohn.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ruang second-countable.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1.C dan Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi basis terhitung saat memakai nama teorema Urysohn.</p>
  </details>
  <details>
  <summary><h3>B. Soal metrisasi memakai Nagata-Smirnov dan Bing</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — B. Soal metrisasi memakai Nagata-Smirnov dan Bing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konstruksi basis σ-lokal-hingga atau σ-diskrit pada ruang yang tidak memiliki basis terhitung.</p>
  <h4>Poin bahasan</h4><p>Gabungan lepas tak terhitung [0, 1]; ruang metrik landak (hedgehog space); diskrit tak terhitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang landak (hedgehog) dengan I duri tak terhitung metrisabel melalui metrik lintas pusat maupun kriteria Nagata-Smirnov karena mempunyai basis σ-lokal-hingga (Steen dan Seebach, 1995, Bagian II, Contoh 109).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah basis menjadi lapisan ℬ_n menurut jarak dari titik pusat 0 (mulai r lebih besar dari 1/n agar menjauhi titik temu 0), lalu tambahkan bola berpusat di 0 sebagai lapisan tersendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang landak dengan I duri [0, 1], bola B(0, 1/m) membentuk koleksi terhitung ℬ₀ di sekitar titik temu; pada tiap duri di luar [0, 1/m), pakai basis terhitung selang lokal yang saling lepas antar duri sehingga lokal hingga! Latihan: Tunjukkan bahwa basis landak tersebut juga σ-diskrit (kriteria Bing).</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik ruang tak separabel yang tetap metrisabel.</p>
  <h4>Keterkaitan</h4><p>Menguji kekuatan penuh Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan bola di sekitar pusat 0 dengan selang dari semua duri dalam skala nol yang merusak sifat lokal hingga.</p>
  </details>
  <details>
  <summary><h3>C. Soal metrisasi memakai Smirnov</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — C. Soal metrisasi memakai Smirnov.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan metrisabilitas melalui tiga cek cepat: Hausdorff, parakompak, dan lokal metrisabel.</p>
  <h4>Poin bahasan</h4><p>Ruang hasil kali dengan diskrit ℝ × I_d; permukaan silinder; ruang lokal Euclidean.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang produk ℝ × I_d (I_d diskrit tak terhitung), setiap irisan ℝ × {α} terbuka dan metrisabel sehingga kriteria Smirnov langsung memberi kepastian metrisabel (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: (1) T₂ dari sifat produk; (2) lokal metrisabel lewat irisan terbuka ℝ × {α}; (3) parakompak karena gabungan lepas ruang parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ × ℝ_diskrit, meskipun tak separabel, setiap (x, α) memiliki lingkungan ℝ × {α} yang homeomorfik dengan ℝ (metrisabel &amp; parakompak) dan seluruh irisan saling lepas! Latihan: Uji kriteria Smirnov pada ruang S¹ × ℝ_diskrit.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis Teorema Smirnov.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.B dan Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi sifat parakompak global saat hanya memeriksa lokal metrisabel.</p>
  </details>
  <details>
  <summary><h3>D. Soal menolak metrisabilitas dengan saksi paling ringkas</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — D. Soal menolak metrisabilitas dengan saksi paling ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun bukti penolakan metrisabilitas terpendek untuk lima ruang klasik non-metrisabel.</p>
  <h4>Poin bahasan</h4><p>Kofinit di ℝ; Sorgenfrey ℝ_l; ℝ^ℝ; [0, ω₁]; garis dua titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi penolakan metrisabilitas paling cepat adalah mematahkan satu syarat wajib: T₂, first-countable, G_δ, atau ekuivalensi separabel ⇔ second-countable (Willard, 2004, Bab 5, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap ruang, pilih tepat satu sifat wajib termudah yang gagal dan tuliskan saksi kegagalannya dalam maksimal 2 kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: (1) ℝ kofinit → gagal T₂; (2) garis dua titik asal → gagal T₂; (3) ℝ^ℝ → gagal first-countable; (4) ℝ_l → separabel tetapi bukan second-countable; (5) [0, ω₁] → {ω₁} bukan G_δ. Latihan: Tulis penolakan 2 kalimat untuk ruang {0, 1}^ℝ dan persegi leksikografis [0, 1]².</p>
  <h4>Batas Cakupan</h4><p>Melatih refleks diagnostik negatif.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 8–9 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menulis argumen panjang tentang kegagalan basis σ-lokal-hingga padahal ruangnya bahkan gagal T₂.</p>
  </details>
  <details>
  <summary><h3>E. Latihan audit bukti metrisasi yang cacat</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — E. Latihan audit bukti metrisasi yang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan dan memperbaiki kesalahan logika dalam potongan bukti mahasiswa yang salah menerapkan teorema metrisasi.</p>
  <h4>Poin bahasan</h4><p>Bukti palsu pakai Urysohn tanpa regular; Smirnov tanpa T₂; klaim produk parakompak selalu parakompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Keabsahan penerapan teorema metrisasi bergantung pada terpenuhinya seluruh premis tanpa pengecualian (Munkres, 2000, Bab 6, §40–§42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca potongan argumen baris demi baris, tandai premis yang terlewat atau arah implikasi yang terbalik, lalu tulis versi perbaikan yang sah.</p>
  <h4>Contoh &amp; latihan</h4><p>Argumen cacat: &#x27;Garis dua titik asal lokal Euclidean, jadi oleh Smirnov ia metrisabel.&#x27; Perbaikan: Premis Hausdorff dan parakompak belum dicek; ternyata garis dua titik asal gagal T₂ sehingga tidak metrisabel! Latihan: Audit klaim &#x27;ℝ_l normal dan separabel, maka menurut Nagata-Smirnov ℝ_l metrisabel&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Mengasah ketelitian pembuktian.</p>
  <h4>Keterkaitan</h4><p>Persiapan langsung bagi soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetujui klaim akhir benar tanpa mengoreksi premis yang salah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita memutuskan ruang bermetrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan deskripsi sistem, peta lokal, dan ruang konfigurasi menjadi keputusan apakah model tersebut dapat dilengkapi fungsi jarak metrik global.</p>
  <details>
  <summary><h3>A. Membaca data aturan kedekatan dari teks soal</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — A. Membaca data aturan kedekatan dari teks soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengekstrak apakah sebuah skenario hanya menyediakan peta lokal (Smirnov), basis aturan terhitung (Urysohn), atau pemetaan konfigurasi tak terhitung (uji negatif).</p>
  <h4>Poin bahasan</h4><p>Kata kunci &#x27;di sekitar tiap titik mirip ℝ²&#x27;; &#x27;daftar sensor tak terhitung&#x27;; &#x27;titik tak terpisahkan&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Model konfigurasi fisik memerlukan sifat metrisabel agar jarak dan konvergensi galat dapat didefinisikan secara tunggal dan bermakna (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan deskripsi cerita ke 3 pertanyaan: (1) dapatkah dua keadaan berbeda selalu dipisahkan (T₂)? (2) seberapa banyak koordinat/parameter independen? (3) apakah ruang memiliki struktur lokal Euclidean + parakompak?</p>
  <h4>Contoh &amp; latihan</h4><p>Skenario: Ruang posisi robot dengan dua sendi putar penuh dimodelkan sebagai T² = S¹ × S¹. Karena T² kompak Hausdorff dan lokal Euclidean (basis terhitung), jarak global selalu terjamin ada! Latihan: Tentukan apakah model &#x27;seluruh fungsi waktu kontinu pada ℝ dengan uji titik-demi-titik&#x27; memiliki metrik global.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan konseptual tanpa simulasi numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Buku 18 dengan konteks rekayasa/pemodelan.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap ruang konfigurasi otomatis boleh dilengkapi jarak Euclidean tanpa cek T₂/first-countable.</p>
  </details>
  <details>
  <summary><h3>B. Kasus penambalan peta lokal menjadi peta jarak global</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — B. Kasus penambalan peta lokal menjadi peta jarak global.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kapan himpunan potongan peta wilayah lokal (atlas) dapat disatukan menjadi ruang bermetrik global.</p>
  <h4>Poin bahasan</h4><p>Syarat tumpang tindih Hausdorff; syarat cakupan parakompak; analogi Smirnov.</p>
  <h4>Definisi &amp; notasi</h4><p>Penyatuan peta lokal menjadi ruang metrisabel global menuntut kondisi pemisahan Hausdorff dan keteraturan global parakompak (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah batas dua peta yang saling menempel masih memisahkan titik-titik berbeda (cegah garis dua titik asal) dan apakah liputan atlas bersifat terhitung atau parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Peta jalan bumi berbentuk bola S² memakai 2 peta proyeksi stereografis yang saling tumpang tindih halus → T₂ + second-countable + lokal Euclidean → metrisabel via Smirnov! Latihan: Jelaskan masalah topologis bila sebuah peta menggabungkan dua titik batas berbeda tanpa memisahkannya secara Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Intuisi geografis dan pemodelan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Teorema Smirnov Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira menempelkan berapapun jumlah peta lokal pasti menghasilkan ruang bermetrik global.</p>
  </details>
  <details>
  <summary><h3>C. Kasus ruang parameter tak terhitung pada pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — C. Kasus ruang parameter tak terhitung pada pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali jebakan konvergensi titik-demi-titik ketika model melibatkan tak terhitung banyak sensor atau parameter.</p>
  <h4>Poin bahasan</h4><p>Model f: I → ℝ dengan I tak terhitung; gagal first-countable; solusi: ganti topologi seragam/metrik norma.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang semua fungsi ℝ^I untuk indeks tak terhitung I tidak metrisabel dalam topologi produk, sehingga pemodelan praktis biasanya membatasi domain atau memakai norma supremum/L² (Willard, 2004, Bab 5, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi ukuran indeks parameter; jika tak terhitung dan memakai kedekatan titik-demi-titik, nyatakan gagal metrisabel lalu sarankan beralih ke norma terbatas atau fungsi kontinu kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal kontinu f(t) pada [0, 1]: bila diberi topologi titik-demi-titik (ℝ^[0,1]), gagal first-countable dan tak metrisabel; bila dibatasi ke C[0, 1] dengan norma supremum, langsung menjadi ruang metrik! Latihan: Mengapa sistem dengan hanya ℕ (terbilang) sensor diskrit tetap metrisabel di topologi titik-demi-titik?</p>
  <h4>Batas Cakupan</h4><p>Jembatan kuat menuju Buku 19 (ruang fungsi).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7.B dan Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksa mendefinisikan galat metrik ε–δ tunggal pada topologi titik-demi-titik di ℝ^[0,1].</p>
  </details>
  <details>
  <summary><h3>D. Memeriksa konsistensi alasan pemilihan metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — D. Memeriksa konsistensi alasan pemilihan metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek apakah keputusan &#x27;ruang ini metrisabel&#x27; atau &#x27;tidak metrisabel&#x27; sudah didasarkan pada premis topologis yang tepat dan bukan intuisi semata.</p>
  <h4>Poin bahasan</h4><p>Cek T₂, cek first-countable, cek basis/parakompak; kesimpulan selaras.</p>
  <h4>Definisi &amp; notasi</h4><p>Penentuan metrisabilitas dalam pemodelan menuntut pemisahan tegas antara keberadaan metrik (topologi) dan pemilihan metrik terbaik (analisis/geometri) (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik kesimpulan cerita dengan menanyakan: teorema mana yang menjamin keberadaan metrik, atau sifat wajib mana yang runtuh?</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah tim menyatakan &#x27;ruang keadaan tak bisa dimetrisasi karena tidak terbatas&#x27;, keputusan itu cacat (ℝ tak terbatas namun metrisabel!). Perbaikan: cek apakah sifat T₂ atau first-countable yang benar-benar gagal. Latihan: Koreksi pernyataan &#x27;ruang ini metrisabel karena punya banyak titik&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Disiplin logika pemodelan.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 14.E.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan ketidakterbatasan ukuran ruang dengan ketidakmetrisabilitas.</p>
  </details>
  <details>
  <summary><h3>E. Mencatat keputusan akhir dalam ringkasan empat baris</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — E. Mencatat keputusan akhir dalam ringkasan empat baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil audit kelayakan metrisasi suatu skenario dalam satu blok ringkas yang mudah dibaca pemangku kepentingan.</p>
  <h4>Poin bahasan</h4><p>Format 4 baris: Model X, Sifat Kunci, Teorema/Saksi, Keputusan + Rekomendasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan keputusan terstruktur menjaga keterlacakan antara asumsi model dan status metrisabilitas ruang (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 4 baris tetap: (1) Ruang keadaan X; (2) Dua sifat utama yang terverifikasi; (3) Teorema/saksi penyangkal; (4) Keputusan metrisabel Ya/Tidak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: X = konfigurasi lengan 3 sendi (T³) | T₂, kompak, second-countable | Urysohn/Smirnov | Metrisabel (Ya) — aman memakai metrik jarak sudut. Latihan: Susun ringkasan 4 baris untuk ruang sinyal f: [0, 1] → ℝ dalam topologi titik-demi-titik.</p>
  <h4>Batas Cakupan</h4><p>Format komunikasi teknis ringkas.</p>
  <h4>Keterkaitan</h4><p>Penutup bagian pemodelan cerita sebelum Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memberikan keputusan &#x27;Ya&#x27; atau &#x27;Tidak&#x27; tanpa menyebut teorema maupun saksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir kelayakan metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun alur penyaringan cepat (diagnostic triage) untuk menaksir kelayakan metrisasi sebuah ruang baru dalam hitungan menit.</p>
  <details>
  <summary><h3>A. Penyaring tahap 1: uji cepat T₁, T₂, dan first-countable</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — A. Penyaring tahap 1: uji cepat T₁, T₂, dan first-countable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan tiga saringan paling murah untuk segera menyingkirkan ruang yang jelas mustahil metrisabel.</p>
  <h4>Poin bahasan</h4><p>Saringan negatif murah; eliminasi instan kofinit, Sierpiński, ℝ^ℝ, garis dua titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan berurutan T₁ ⇒ T₂ ⇒ first-countable langsung mengeliminasi sebagian besar ruang non-metrisabel tanpa perlu analisis basis yang berat (Munkres, 2000, Bab 4, §30).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek (1) singleton tertutup? (2) dua titik terpisah terbuka lepas? (3) setiap titik punya basis lokal terhitung? Begitu satu gagal, hentikan uji dan nyatakan tak metrisabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ dengan topologi koterbilang τ_cc: T₁ lulus, namun dua terbuka tak kosong selalu beririsan sehingga T₂ langsung gagal di tahap pertama! Latihan: Jalankan penyaring tahap 1 pada ruang [0, 1] dengan topologi kofinit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada efisiensi diagnostik awal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan tahap 2 dan 3 di Bab 16.B–16.C.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencoba membangun basis σ-lokal-hingga sebelum mengecek sifat T₂.</p>
  </details>
  <details>
  <summary><h3>B. Penyaring tahap 2: uji silang separabel vs second-countable</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — B. Penyaring tahap 2: uji silang separabel vs second-countable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring ruang yang lulus tahap 1 (seperti ℝ_l dan [0, 1]² leksikografis) memakai ekuivalensi keterbilangan.</p>
  <h4>Poin bahasan</h4><p>Jika separabel = Ya dan C₂ = Tidak → gugur; jika keduanya Ya → lanjut ke regularitas/Urysohn.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang yang lulus tahap 1, ketidakcocokan antara sifat separabel dan second-countable adalah tanda pasti kegagalan metrisabilitas (Willard, 2004, Bab 5, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah ada subhimpunan padat terhitung D; bila ada, periksa apakah ada keluarga tak terhitung himpunan terbuka saling lepas atau argumen gagalnya basis terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis Sorgenfrey ℝ_l: lulus tahap 1 (T₂ dan first-countable!), tetapi masuk tahap 2 diketahui ℚ padat terhitung sementara tak ada basis terhitung → gugur! Latihan: Jalankan tahap 2 pada produk ℝ_l × ℝ_l.</p>
  <h4>Batas Cakupan</h4><p>Menangkap kelas ruang penyangkal yang paling licin.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 9.A–9.B.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan uji pada tahap 1 lalu menganggap ruang first-countable Hausdorff pasti metrisabel.</p>
  </details>
  <details>
  <summary><h3>C. Penyaring tahap 3: uji G_δ dan normalitas (T₄)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — C. Penyaring tahap 3: uji G_δ dan normalitas (T₄).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah setiap himpunan tertutup merupakan G_δ dan apakah ruang bersifat regular/normal.</p>
  <h4>Poin bahasan</h4><p>Pengujian titik batas tertutup; eliminasi [0, ω₁]; cek syarat perlu sebelum konstruksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ruang metrisabel, setiap himpunan tertutup F wajib berupa G_δ dan ruang wajib normal; kegagalan salah satunya menghentikan uji secara definitif (Munkres, 2000, Bab 4, §31–§32).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari titik atau himpunan tertutup ekstrem (seperti titik maksimum ω₁ atau sumbu-x pada Nemytskii), lalu uji keterpisahan dengan terbuka dan keterwakilan G_δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang Nemytskii, tahap 1 dan 2 belum menjatuhkan (separabel, first-countable, T₂); barulah uji normalitas menggugurkannya karena sumbu-x gagal dipisahkan! Latihan: Mengapa ruang diskrit tak terhitung tetap lulus ketiga tahap penyaringan ini?</p>
  <h4>Batas Cakupan</h4><p>Tahap penyaringan negatif terakhir.</p>
  <h4>Keterkaitan</h4><p>Menjembatani menuju keputusan positif Bab 16.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek normalitas pada ruang yang regular dan first-countable.</p>
  </details>
  <details>
  <summary><h3>D. Alur konfirmasi positif: pilih jalur Urysohn, Smirnov, atau Bing</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — D. Alur konfirmasi positif: pilih jalur Urysohn, Smirnov, atau Bing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Beralih dari penyaring negatif ke pembuktian positif yang paling pendek begitu ruang lolos ketiga tahap awal.</p>
  <h4>Poin bahasan</h4><p>Pohon keputusan positif: C₂ ⇒ Urysohn; lokal metrisabel + parakompak ⇒ Smirnov; basis ⇒ Nagata-Smirnov/Bing.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembuktian positif metrisabilitas cukup menuntaskan tepat satu dari tiga teorema kecukupan: Urysohn, Smirnov, atau Nagata-Smirnov/Bing (Munkres, 2000, Bab 6, §40–§42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti urutan prioritas: (1) jika punya basis terhitung, pakai Urysohn; (2) jika lokal metrisabel dan parakompak, pakai Smirnov; (3) selainnya, konstruksikan basis σ-lokal-hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk torus T²: langsung jalur (1) Urysohn. Untuk manifold tak terhitung salinan ℝ²: langsung jalur (2) Smirnov. Untuk ruang landak: jalur (3) Nagata-Smirnov. Latihan: Tentukan jalur positif tercepat untuk ℚ × S¹.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi alur diagnostik dua arah.</p>
  <h4>Keterkaitan</h4><p>Sintesis praktis Bab 5, 6, dan 11.</p>
  <h4>Kesalahan umum</h4><p>Tetap menguji G_δ dan normalitas secara terpisah padahal ruangnya sudah memenuhi Urysohn.</p>
  </details>
  <details>
  <summary><h3>E. Latihan triase cepat enam ruang campuran</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — E. Latihan triase cepat enam ruang campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih eksekusi seluruh pohon keputusan tahap 1–3 dan jalur positif pada enam ruang yang dicampur acak.</p>
  <h4>Poin bahasan</h4><p>Enam ruang uji: ℝ/ℚ, ℝ_l, ℓ², S¹ × ℝ_d, [0, 1]^[0,1], dan [0, ω₁].</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan triase cepat melatih intuisi untuk membedakan secara seketika ruang metrisabel dari ruang patologis (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat untuk masing-masing ruang: tahap berhenti (1, 2, 3, atau Positif) diikuti satu alasan 1 kalimat.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil kunci: ℝ/ℚ → gugur Tahap 1 (tak T₂); [0, 1]^[0,1] → gugur Tahap 1 (tak first-countable); ℝ_l → gugur Tahap 2 (separabel ≠ C₂); [0, ω₁] → gugur Tahap 3 (bukan G_δ); ℓ² → Positif (metrik langsung/Urysohn); S¹ × ℝ_d → Positif (Smirnov). Latihan: Lakukan triase serupa pada ℚ_baku dan garis dua titik asal.</p>
  <h4>Batas Cakupan</h4><p>Latihan kecepatan klasifikasi.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menjawab &#x27;Positif&#x27; hanya karena tidak menemukan kegagalan di Tahap 1 saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metrisasi dan pemodelan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menunjukkan cara memilih ruang metrisabel sebagai model kerja yang stabil serta menyiapkan kajian kasus uji metrisasi hasil kali di Bab 18.</p>
  <details>
  <summary><h3>A. Mengapa pemodelan numerik memilih ruang metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — A. Mengapa pemodelan numerik memilih ruang metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keuntungan praktis ruang metrisabel: ketunggalan limit, kontrol galat ε–δ, dan keterandalan metode iterasi.</p>
  <h4>Poin bahasan</h4><p>Limit tunggal (T₂); jarak galat terukur; jembatan ke iterasi titik tetap Buku 20.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam analisis dan komputasi, sifat metrisabel menjamin ketunggalan limit barisan dan memungkinkan pengukuran galat numerik secara kuantitatif (Sutherland, 2009, Bab 2–3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan kebutuhan algoritma ke sifat topologis: ketunggalan konvergensi → T₂; ukuran galat → metrik d; konvergensi iterasi → kelengkapan (Buku 04/20).</p>
  <h4>Contoh &amp; latihan</h4><p>Metode Newton maupun iterasi titik tetap Banach membutuhkan jarak d(x_{n+1}, x_n) untuk menghentikan perhitungan saat galat kurang dari toleransi ε = 10⁻⁶. Latihan: Mengapa ruang dengan topologi tak diskrit mustahil dipakai untuk menentukan kriteria berhenti iterasi?</p>
  <h4>Batas Cakupan</h4><p>Konteks pemodelan umum tanpa masuk algoritma spesifik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi konseptual ke Buku 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat T₀ saja sudah cukup untuk menjamin ketunggalan hasil konvergensi numerik.</p>
  </details>
  <details>
  <summary><h3>B. Teknik modifikasi ruang non-metrisabel agar menjadi metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — B. Teknik modifikasi ruang non-metrisabel agar menjadi metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati cara umum memperbaiki ruang model: membatasi domain, mengidentifikasi titik tak terpisah (Kolmogorov quotient), atau mengganti topologi.</p>
  <h4>Poin bahasan</h4><p>Kuotient Kolmogorov; pembatasan indeks ke terbilang; penggantian topologi produk ke supremum.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang pseudometrik yang gagal T₂ dapat dimetrisasi setelah mengidentifikasi pasangan titik berjarak nol ke dalam kelas ekuivalensi (Willard, 2004, Bab 1, §2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi penyebab kegagalan metrisasi (misal f dan g bernilai hampir sama di L²), lalu bentuk kelas ekuivalensi atau persempit ruang fungsi ke kelas kontinu/terbatas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada L²[0, 1], integral ∫|f − g|² = 0 tidak memaksa f = g di setiap titik (gagal T₂); setelah mengidentifikasi fungsi yang sama hampir di mana-mana, L² menjadi ruang metrik penuh! Latihan: Apa perbaikan paling sederhana agar ruang fungsi ℝ^ℝ berubah menjadi ruang metrik?</p>
  <h4>Batas Cakupan</h4><p>Hanya memberi gagasan perbaikan model secara topologis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori metrisasi abstrak dengan analisis fungsional.</p>
  <h4>Kesalahan umum</h4><p>Membuang data tanpa menyadari konsekuensi perubahan kelas ekuivalensi pada sifat fungsi.</p>
  </details>
  <details>
  <summary><h3>C. Peran parakompak dalam menggabungkan model lokal</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — C. Peran parakompak dalam menggabungkan model lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat mengapa model berlapis-lapis di teknik dan fisika tetap sah disatukan secara global selama memenuhi syarat parakompak.</p>
  <h4>Poin bahasan</h4><p>Tumpang tindih lokal berhingga; stabilitas gabungan patch; peran Smirnov.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika suatu ruang model terdiri dari potongan-potongan lokal yang masing-masing metrisabel dan tertutup lokal hingga, sifat parakompak memungkinkan penyatuan menjadi satu sistem global yang konsisten (Munkres, 2000, Bab 6, §42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap titik wilayah hanya berada di berhingga banyak potongan peta lokal (lokal hingga) dan perbatasan antar potongan bersifat Hausdorff.</p>
  <h4>Contoh &amp; latihan</h4><p>Model permukaan bumi untuk navigasi global menyatukan berhingga banyak peta koordinat lokal yang saling bertumpuk tanpa membuat jarak antar kota melompat diskontinu. Latihan: Sebutkan apa yang terjadi pada komputasi jarak bila satu titik jatuh di dalam tak hingga banyak peta lokal yang saling mengecil.</p>
  <h4>Batas Cakupan</h4><p>Ilustrasi konseptual aplikasi parakompak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira penggabungan lokal membutuhkan jumlah peta global yang terbatas untuk semua kasus.</p>
  </details>
  <details>
  <summary><h3>D. Batas metrisabilitas pada sistem tak hingga dimensi</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — D. Batas metrisabilitas pada sistem tak hingga dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau secara ringkas perbedaan perilaku produk terbilang ℝ^ω vs produk tak terhitung ℝ^I saat memodelkan deret waktu dan fungsi.</p>
  <h4>Poin bahasan</h4><p>Deret waktu (indeks ℕ) → metrisabel; fungsi kontinu (domain kompak) → metrisabel via sup; fungsi bebas → tidak.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi produk pada ruang barisan ℝ^ω metrisabel melalui metrik D(x, y) = sup_n min(|x_n − y_n|, 1)/n, sedangkan ℝ^ℝ tidak metrisabel (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bedakan tipe data model: jika indeks waktu diskrit t ∈ ℕ, topologi produk sudah metrisabel; jika indeks waktu kontinu t ∈ [0, 1], wajib memakai norma supremum atau kompak-terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Model deret suhu harian (x_1, x_2, ...) berada di ℝ^ω dan langsung metrisabel dengan bobot 1/n; sedangkan rekaman suhu kontinu tak terbatas di ℝ^[0,1] tak metrisabel di topologi titik-demi-titik. Latihan: Mengapa bobot 1/n penting dalam definisi metrik produk D(x, y)?</p>
  <h4>Batas Cakupan</h4><p>Pengantar langsung bagi kajian ruang hasil kali Bab 18.</p>
  <h4>Keterkaitan</h4><p>Jembatan kuat menuju Buku 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua ruang berdimensi tak hingga tidak mungkin metrisabel.</p>
  </details>
  <details>
  <summary><h3>E. Menyiapkan kajian kasus ruang hasil kali Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — E. Menyiapkan kajian kasus ruang hasil kali Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan empat ruang hasil kali uji yang akan diaudit penuh dari sisi separasi, keterbilangan, parakompak, dan metrisabilitas pada Bab 18.</p>
  <h4>Poin bahasan</h4><p>Empat ruang produk uji: ℝ × S¹, ℝ^ω, ℝ_l × ℝ_l, dan {0, 1}^ℝ; checklist 5 aspek.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan empat ruang hasil kali klasik memperlihatkan tepat kapan operasi produk mempertahankan dan kapan meruntuhkan sifat metrisabel dan parakompak (Munkres, 2000, Bab 6, §40–§42).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan empat indikator uji baku: (1) T₂; (2) first/second-countable; (3) parakompak; (4) metrisabel beserta teorema/saksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Prediksi awal: ℝ × S¹ dan ℝ^ω diharapkan Positif, sementara ℝ_l × ℝ_l dan {0, 1}^ℝ diharapkan Negatif karena masing-masing merusak normalitas dan first-countable. Latihan: Prediksikan status ruang hasil kali kelima, yaitu ℝ_l × [0, 1], sebelum masuk Bab 18.</p>
  <h4>Batas Cakupan</h4><p>Transisi langsung ke Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan agenda terukur.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan semua produk faktor metrisabel pasti memiliki hasil yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus uji metrisasi ruang hasil kali</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengaudit secara menyeluruh empat ruang hasil kali (ℝ × S¹, ℝ^ω, ℝ_l × ℝ_l, dan {0, 1}^ℝ) menggunakan seluruh kriteria Buku 18.</p>
  <details>
  <summary><h3>A. Audit ruang hasil kali terhingga dan berdimensi kecil: ℝ × S¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — A. Audit ruang hasil kali terhingga dan berdimensi kecil: ℝ × S¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan metrisabilitas tabung tak terbatas ℝ × S¹ melalui dua jalur berbeda: Urysohn dan Smirnov.</p>
  <h4>Poin bahasan</h4><p>Sifat T₂, second-countable, lokal Euclidean, parakompak; verifikasi kedua teorema.</p>
  <h4>Definisi &amp; notasi</h4><p>Produk dua ruang Hausdorff second-countable selalu Hausdorff second-countable; bila keduanya regular maka produknya juga regular sehingga metrisabel oleh Urysohn (Munkres, 2000, Bab 4, §34).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalur Urysohn: tunjukkan T₁, regular (produk dua ruang metrisabel), dan basis terhitung {U_i × V_j}. Jalur Smirnov: tunjukkan lokal Euclidean (ℝ²) dan parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena basis terhitung ℝ adalah {(p, q) : p, q ∈ ℚ} dan basis terhitung S¹ adalah busur berujung sudut rasional, produk Cartesian keduanya tetap terhitung → ℝ × S¹ metrisabel! Latihan: Tuliskan bukti bahwa produk ℝⁿ × S¹ tetap metrisabel untuk semua n ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Kasus positif pertama Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1.C, Bab 6.D, dan Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Hanya memverifikasi metrisabilitas faktor ℝ dan S¹ tanpa merujuk teorema pewarisan produk terhingga.</p>
  </details>
  <details>
  <summary><h3>B. Audit ruang hasil kali terbilang: ℝ^ω</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — B. Audit ruang hasil kali terbilang: ℝ^ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa produk terbilang ℝ^ω tetap second-countable, regular, parakompak, dan metrisabel.</p>
  <h4>Poin bahasan</h4><p>Basis terhitung silinder berujung rasional; metrik produk D(x, y); implikasi Nagata-Smirnov.</p>
  <h4>Definisi &amp; notasi</h4><p>Produk terbilang ruang metrisabel selalu second-countable bila tiap faktor second-countable, dan selalu metrisabel melalui metrik D(x, y) = sup_n min(|x_n − y_n|, 1)/n (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk basis silinder Π U_n dengan U_n = ℝ untuk semua kecuali berhingga indeks, dan U_k = (p_k, q_k) berujung rasional; buktikan himpunan indeks terhitung menghasilkan basis terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena gabungan terhitung (banyaknya pilihan berhingga indeks) dari himpunan terhitung (selang berujung rasional) tetap terhitung, ℝ^ω memiliki basis terhitung dan memenuhi Urysohn maupun Nagata-Smirnov! Latihan: Cek apakah ruang Cantor {0, 1}^ω juga memenuhi kedua alasan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Kasus positif tak hingga dimensi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7.B dan Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membentuk basis dari produk seluruh (p_n, q_n) tanpa syarat &#x27;seluruh sisanya sama dengan ℝ&#x27; (itu box topology, bukan product topology!).</p>
  </details>
  <details>
  <summary><h3>C. Audit ruang hasil kali non-metrisabel: ℝ_l × ℝ_l dan {0, 1}^ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — C. Audit ruang hasil kali non-metrisabel: ℝ_l × ℝ_l dan {0, 1}^ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kegagalan metrisabilitas dua produk klasik memakai dua alasan kegagalan yang berbeda.</p>
  <h4>Poin bahasan</h4><p>ℝ_l × ℝ_l: gagal normal &amp; parakompak (subruang anti-diagonal diskrit); {0, 1}^ℝ: gagal first-countable.</p>
  <h4>Definisi &amp; notasi</h4><p>Bidang Sorgenfrey ℝ_l × ℝ_l gagal normal sehingga gagal parakompak dan metrisabel, sedangkan kubus Cantor tak terhitung {0, 1}^ℝ kompak Hausdorff namun gagal first-countable (Steen dan Seebach, 1995, Bagian II, Contoh 84 dan 105).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk ℝ_l²: tunjukkan anti-diagonal L = {(x, −x) : x ∈ ℝ} tertutup diskrit tak terhitung meski ruang separabel (melanggar normalitas/Lemma Jones). Untuk {0, 1}^ℝ: jalankan argumen diagonal terhadap basis lokal terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_l², tiap titik (x, −x) terisolasi pada L karena [x, x+1) × [−x, −x+1) hanya memotong L di (x, −x)! Karena ℝ_l² separabel namun punya tertutup diskrit berukuran c, ia gagal normal dan tak metrisabel. Latihan: Tunjukkan bahwa {0, 1}^ℝ masih bersifat parakompak (sebab kompak!) walau tak metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Menyoroti dua mekanisme kegagalan berbeda.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3.D, Bab 4.D, dan Bab 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang kompak Hausdorff {0, 1}^ℝ gagal parakompak karena gagal metrisabel.</p>
  </details>
  <details>
  <summary><h3>D. Menyusun laporan perbandingan akhir satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — D. Menyusun laporan perbandingan akhir satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan seluruh hasil audit 18.A–18.C (ditambah pembanding ℝ_l × [0, 1]) dalam satu tabel lima kolom lengkap.</p>
  <h4>Poin bahasan</h4><p>Tabel 5 baris × 5 kolom: Ruang, T₄ (Normal), C₁/C₂, Parakompak, Metrisabel (Alasan).</p>
  <h4>Definisi &amp; notasi</h4><p>Sintesis tabular menutup audit hasil kali dengan memisahkan secara tegas kegagalan parakompak dari kegagalan keterbilangan pertama (Willard, 2004, Bab 7, §20–§23).</p>
  <h4>Rumus &amp; prosedur</h4><p>Salin seluruh status terverifikasi dari 18.A–18.C lalu lakukan cek konsistensi rantai Metrisabel ⇒ Parakompak T₂ ⇒ Normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris ℝ_l × [0, 1]: T₄ = Ya | C₁ saja (separabel bukan C₂) | Parakompak = Ya (produk kompak) | Metrisabel = Tidak (bukan C₂ padahal separabel). Latihan: Verifikasi seluruh 5 baris tabel mematuhi rantai implikasi Bab 11.D.</p>
  <h4>Batas Cakupan</h4><p>Laporan penutup satu halaman kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatukan baris ℝ_l × ℝ_l dan ℝ_l × [0, 1] seolah keduanya memiliki status parakompak sama.</p>
  </details>
  <details>
  <summary><h3>E. Verifikasi akhir dan jembatan ke Buku 19</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — E. Verifikasi akhir dan jembatan ke Buku 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh kompetensi metrisasi dan parakompak telah tuntas sebelum melangkah ke ruang fungsi (Buku 19).</p>
  <h4>Poin bahasan</h4><p>Checklist 3 butir akhir; rangkuman tiga teorema utama; pratinjau konvergensi titik-demi-titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemahaman tentang mengapa ruang produk tak terhitung ℝ^I gagal first-countable dan gagal metrisabel menjadi fondasi langsung bagi studi ruang fungsi pada Buku 19 (Munkres, 2000, Bab 7, §43–§46).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa akhir: (1) mampu memilih Urysohn, Nagata-Smirnov, atau Smirnov; (2) mampu memakai saksi gagal T₂, C₁, C₂≠separabel, G_δ; (3) memahami batas pewarisan parakompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Jembatan ke Buku 19: himpunan semua fungsi ℝ^X tepat merupakan ruang produk tak terhitung bila X tak terhitung; di sanalah kita akan membandingkan topologi titik-demi-titik (tak metrisabel!) dengan topologi konvergensi seragam (metrisabel!). Latihan: Sebutkan mengapa topologi titik-demi-titik pada ℝ^[0,1] sama dengan topologi produk dari Bab 18.C.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rumpun 04 (Separasi &amp; Metrisasi) langsung ke rumpun 05 (Ruang Fungsi, Baire, dan Dimensi).</p>
  <h4>Kesalahan umum</h4><p>Melangkah ke Buku 19 tanpa mengingat kembali mengapa produk tak terhitung gagal first-countable.</p>
  </details>
</details>
