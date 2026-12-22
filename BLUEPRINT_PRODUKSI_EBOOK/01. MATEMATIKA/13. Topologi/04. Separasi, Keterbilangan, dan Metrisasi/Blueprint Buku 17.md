<h1>Aksioma Keterbilangan dan Keterpisahan</h1>

<h2>Identitas dan Ruang Lingkup Buku</h2>
<p><strong>Identitas:</strong> Bidang <code>01. MATEMATIKA</code> &middot; Cabang <code>Topologi</code> &middot; Rumpun <code>04. Separasi, Keterbilangan, dan Metrisasi</code> &middot; Berkas <code>Blueprint Buku 17.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Blueprint ini memetakan aksioma keterbilangan pertama (C₁) dan kedua (C₂), ruang terhitung-terpisahkan (separable), ruang Lindelöf, kondisi rantai terhitung (ccc), implikasi serta contoh tandingannya (ℝ_ℓ, ℝ_ℓ², bidang Moore Γ, ruang ordinal [0, ω₁), [0, ω₁], topologi kofinit/koterhitung, kotak ℝ^ω, kuosien ℝ/ℤ), interaksi dengan kekompakan dan separasi, taksiran kardinalitas basis (w, d, c, χ), keterkaitannya dengan Teorema Metrisasi Urysohn, serta kajian kasus topologi urutan linear (termasuk garis panjang dan garis Suslin). Kardinalitas himpunan tak-hingga lanjut menjadi milik cabang Logika Matematika, topologi khusus bilangan real menjadi milik cabang Analisis/Kalkulus, dan pembuktian penuh Teorema Metrisasi Nagata–Smirnov berada di Buku 18.</p>
<p><strong>Daftar Pustaka Utama:</strong></p>
<ul>
<li>Munkres, J. R. (2000). <em>Topology</em> (ed. ke-2). Prentice Hall. ISBN <code>0-13-181629-2</code> (978-0-13-181629-9).</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications (reprint ed. asli Addison-Wesley, 1970). ISBN <code>0-486-43479-6</code> (978-0-486-43479-7).</li>
<li>Steen, L. A., &amp; Seebach, J. A., Jr. (1995). <em>Counterexamples in Topology</em>. Dover Publications (reprint ed. ke-2, 1978). ISBN <code>0-486-68735-X</code> (978-0-486-68735-3).</li>
<li>Engelking, R. (1989). <em>General Topology</em> (rev. and completed ed.). Heldermann Verlag. ISBN <code>3-88538-006-4</code> (978-3-88538-006-1).</li>
</ul>

<h2>Daftar Bab Buku 17</h2>
<ol>
<li>Bab 1: Gagasan keterbilangan (5 subbab)</li>
<li>Bab 2: Aksioma keterbilangan pertama (5 subbab)</li>
<li>Bab 3: Aksioma keterbilangan kedua (5 subbab)</li>
<li>Bab 4: Hubungan dua aksioma (6 subbab)</li>
<li>Bab 5: Ruang terhitung-terpisahkan (5 subbab)</li>
<li>Bab 6: Ruang Lindelöf (5 subbab)</li>
<li>Bab 7: Contoh ruang dengan aksioma terpenuhi (5 subbab)</li>
<li>Bab 8: Contoh ruang yang gagal (5 subbab)</li>
<li>Bab 9: Interaksi dengan kekompakan (5 subbab)</li>
<li>Bab 10: Interaksi dengan separasi (5 subbab)</li>
<li>Bab 11: Tabel aksioma dan sifat (6 subbab)</li>
<li>Bab 12: Kesalahan umum keterbilangan (5 subbab)</li>
<li>Bab 13: Latihan keterbilangan pertama (5 subbab)</li>
<li>Bab 14: Latihan keterbilangan kedua (5 subbab)</li>
<li>Bab 15: Soal cerita memilih basis hemat (5 subbab)</li>
<li>Bab 16: Menaksir ukuran basis (5 subbab)</li>
<li>Bab 17: Keterbilangan dan metrisasi (5 subbab)</li>
<li>Bab 18: Kajian kasus aksioma pada topologi urutan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan keterbilangan</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun intuisi mengenai ukuran keluarga himpunan terbuka dalam ruang topologi, mengapa keterbilangan memudahkan konstruksi barisan dan liputan, serta perbedaan antara keterbilangan lokal, global, keterpisahan, dan sifat Lindelöf. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16.</p>
  <details>
  <summary><h3>A. Seberapa kecil keluarga himpunan yang diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1A adalah Seberapa kecil keluarga himpunan yang diperlukan dalam kerangka gagasan keterbilangan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan motivasi teoretis dan praktis di balik pembatasan kardinalitas keluarga himpunan terbuka pada ruang topologi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan antara keluarga terbuka penuh τ yang dapat berukuran sangat besar dengan keluarga penentu seperti basis lokal, basis global, himpunan padat, dan subliputan terhitung. Peran indeks ℕ dalam mengkonstruksi argumen diagonal dan induksi matematika.</p>
  <h4>Definisi &amp; notasi</h4><p>Kardinalitas |A| ≤ ℵ₀ menyatakan himpunan A paling banyak terhitung (berhingga atau terhitung tak hingga). Basis lokal di x dinotasikan 𝒩_x atau ℬ_x; basis global ℬ; himpunan padat D dengan cl(D) = X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah identifikasi ukuran ruang: (1) periksa basis lokal di setiap x ∈ X; (2) periksa apakah gabungan basis lokal dapat dipangkas menjadi basis global terhitung; (3) uji keberadaan himpunan padat terhitung D; (4) uji setiap liputan terbuka untuk subliputan terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis real biasa ℝ dengan topologi standar, keluarga interval (a, b) dengan a, b ∈ ℝ berukuran kontinu 𝔠, tetapi subkeluarga {(p, q) : p, q ∈ ℚ, p &lt; q} sudah cukup menjadi basis dan berukuran ℵ₀. Latihan: hitung kardinalitas basis {(p, q) : p, q ∈ ℚ, p &lt; q} dan buktikan ia membangun setiap interval terbuka (a, b).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi kardinalitas tak hingga umum (bilangan kardinal λ, κ dan aritmetik kardinal) diserahkan ke cabang Logika Matematika. Buku ini memfokuskan diri pada kasus terhitung (≤ ℵ₀) dan kontras langsungnya dengan tak terhitung (≥ ℵ₁ atau 𝔠).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual untuk aksioma keterbilangan pertama (Bab 2) dan kedua (Bab 3). Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh himpunan terbuka τ itu sendiri harus terhitung agar ruang bersifat terhitung; padahal bahkan ℝ standar memiliki |τ| = 𝔠 meskipun memiliki basis terhitung.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan antara sifat lokal dan sifat global</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1B adalah Perbedaan antara sifat lokal dan sifat global dalam kerangka gagasan keterbilangan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kendali ukuran keluarga terbuka yang bekerja titik-demi-titik (lokal) dari yang bekerja serentak di seluruh ruang (global).</p>
  <h4>Poin bahasan</h4><p>Sifat lokal memungkinkan basis lokal berbeda pada setiap titik x tanpa syarat penyatuan terhitung. Sifat global menuntut satu keluarga terhitung yang melayani seluruh titik sekaligus. Pengaruh banyaknya titik X terhadap lompatan lokal ke global.</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga lokal ℬ_x hanya diwajibkan memenuhi: ∀U ∈ τ dengan x ∈ U, ∃B ∈ ℬ_x sehingga x ∈ B ⊆ U. Keluarga global ℬ memenuhi hal yang sama secara seragam untuk semua x ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji pemisahan lokal-global: jika |X| ≤ ℵ₀ dan setiap x ∈ X memiliki ℬ_x terhitung, maka ℬ = ⋃_{x∈X} ℬ_x adalah basis global terhitung. Jika |X| &gt; ℵ₀, gabungan tersebut belum tentu terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang diskrit (ℝ, τ_d) memiliki basis lokal tunggal {{x}} di setiap titik x (ukuran 1, jadi sangat kecil secara lokal), namun setiap basis global harus memuat semua {x} untuk x ∈ ℝ sehingga berukuran kontinu 𝔠. Latihan: tunjukkan bahwa ruang diskrit (X, τ_d) memiliki basis terhitung jika dan hanya jika X terhitung.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat lokal lain seperti kompak lokal atau terhubung lokal; fokus murni pada keterbilangan lokal versus global.</p>
  <h4>Keterkaitan</h4><p>Mengantar definisi formal aksioma pertama (Bab 2) dan kedua (Bab 3), serta contoh gagal di Bab 8. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa karena setiap titik punya basis lokal terhitung, gabungan semua basis lokal otomatis terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Empat pilar keterbilangan dalam topologi umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1C adalah Empat pilar keterbilangan dalam topologi umum dalam kerangka gagasan keterbilangan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan empat sifat utama buku ini: C₁ (terhitung pertama), C₂ (terhitung kedua), separable (terpisahkan), dan Lindelöf.</p>
  <h4>Poin bahasan</h4><p>Definisi ringkas keempat sifat dalam satu kerangka perbandingan. Perbedaan peran: C₁ mengendalikan barisan lokal, C₂ mengendalikan seluruh topologi dan pembenaman, separabilitas mengendalikan pendekatan dari subhimpunan padat, dan Lindelöf mengendalikan pemangkasan liputan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi baku: C₁ (first-countable), C₂ (second-countable), separable (∃D ⊆ X terhitung, cl(D) = X), Lindelöf (setiap liputan terbuka 𝒰 memiliki subliputan terhitung 𝒰₀ ⊆ 𝒰).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks klasifikasi cepat untuk suatu ruang (X, τ): tentukan nilai benar/salah keempat sifat secara terpisah sebelum menarik kesimpulan implikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ruang (ℝ, τ_std), keempat sifat bernilai benar. Untuk ruang diskrit tak terhitung (ℝ, τ_d), hanya C₁ yang benar, sedangkan C₂, separable, dan Lindelöf salah. Latihan: tentukan nilai keempat sifat untuk ruang Sierpiński S = {0, 1} dengan τ = {∅, {1}, {0, 1}}.</p>
  <h4>Batas Cakupan</h4><p>Detail pembuktian tiap implikasi dan contoh tandingannya dibahas secara sistematis pada Bab 4, 5, 6, dan 8.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai peta navigasi seluruh Bab 2 sampai Bab 11. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan istilah 'separable' (memiliki subhimpunan padat terhitung) dengan sifat 'separasi' (aksioma T₀–T₄ pada Buku 15).</p>
  </details>
  <details>
  <summary><h3>D. Hubungan dengan analisis real dan kalkulus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1D adalah Hubungan dengan analisis real dan kalkulus dalam kerangka gagasan keterbilangan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan keterbilangan topologi dengan argumen standar barisan, kepadatan ℚ di ℝ, dan liputan interval di kalkulus.</p>
  <h4>Poin bahasan</h4><p>Mengapa di analisis real kita boleh menyatakan titik batas, kekontinuan, dan kekompakan menggunakan barisan. Mengapa ℚ yang terhitung dapat mendekati setiap bilangan irasional. Peran Teorema Lindelöf klasik di ℝⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang metrik (X, d), bola terbuka B(x, 1/n) untuk n ∈ ℕ membentuk basis lokal terhitung di x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terjemahan topologis: (1) B(x, 1/n) → C₁; (2) ℚⁿ padat di ℝⁿ → separable; (3) bola berpusat di ℚⁿ berjari-jari 1/n → C₂; (4) sifat Borel–Lebesgue/Lindelöf di ℝⁿ → Lindelöf.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ², himpunan ℬ = {B((p, q), r) : p, q, r ∈ ℚ, r &gt; 0} merupakan basis terhitung bagi topologi Euklides. Latihan: buktikan bahwa jika (x, y) ∈ U terbuka di ℝ², terdapat (p, q) ∈ ℚ² dan r ∈ ℚ⁺ sehingga (x, y) ∈ B((p, q), r) ⊆ U.</p>
  <h4>Batas Cakupan</h4><p>Topologi khusus pada ℝ untuk teori ukuran dan diferensiasi dibahas di cabang Analisis/Kalkulus; di sini hanya digunakan sebagai model uji.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pembaca dari analisis real ke abstraksi ruang topologi umum di Bab 2–6. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa karakterisasi barisan (x ∈ cl(A) ⇔ ∃ barisan di A menuju x) selalu berlaku pada semua ruang topologi tanpa syarat C₁.</p>
  </details>
  <details>
  <summary><h3>E. Prasyarat notasi dan peta bacaan buku</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 1E adalah Prasyarat notasi dan peta bacaan buku dalam kerangka gagasan keterbilangan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan konvensi notasi himpunan, fungsi, topologi produk, dan subruang yang dipakai di seluruh bab Buku 17.</p>
  <h4>Poin bahasan</h4><p>Konvensi ℕ = {1, 2, 3, …}, penutupan cl(A), interior int(A), topologi subruang τ_Y, topologi produk ∏ X_α, serta penggunaan kurung sudut untuk basis atau pasangan terurut.</p>
  <h4>Definisi &amp; notasi</h4><p>Aksioma T₀–T₄ mengikuti konvensi Munkres (regular/normal belum tentu T₁; T₃ = regular ∧ T₁; T₄ = normal ∧ T₁). Semua rujukan pasal mengarah ke Munkres (2000), Willard (2004), Steen &amp; Seebach (1995), dan Engelking (1989).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konvensi pengecekan contoh: setiap klaim sifat pada ruang uji wajib disertai (1) definisi topologi/basis, (2) pemeriksaan langsung syarat sifat, dan (3) penyebutan nomor contoh pada Steen &amp; Seebach bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Simbol ℝ_ℓ menyatakan garis Sorgenfrey (basis {[a, b) : a &lt; b}), ℝ_K menyatakan garis dengan topologi K (Munkres §13), dan [0, ω₁) menyatakan ruang ordinal terhitung pertama dengan topologi urutan. Latihan: tuliskan definisi formal basis lokal untuk titik x = 0 di ℝ_ℓ dan ℝ_K.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang pembuktian dasar subruang, produk, atau kekompakan yang sudah ada di Buku 1–14; bagian ini hanya menyelaraskan notasi.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan kerangka terminologi yang konsisten untuk Bab 2–18 dan mencegah ambiguitas notasi lintas buku dalam rumpun 04. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simbol C₁ atau C₂ tanpa menegaskan bahwa konteksnya adalah aksioma keterbilangan (bukan kelas fungsi kontinu terdiferensialkan).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Aksioma keterbilangan pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi formal ruang terhitung pertama (C₁), konstruksi basis lokal bersarang, karakterisasi ketertutupan dan kekontinuan dengan barisan, serta sifat kestabilannya terhadap subruang dan produk terhitung. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16.</p>
  <details>
  <summary><h3>A. Definisi formal dan basis lokal bersarang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2A adalah Definisi formal dan basis lokal bersarang dalam kerangka aksioma keterbilangan pertama. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan aksioma keterbilangan pertama (C₁) dan mengubah sembarang basis lokal terhitung menjadi basis lokal bersarang yang menurun.</p>
  <h4>Poin bahasan</h4><p>Definisi basis lokal (neighborhood basis) di x ∈ X. Keekuivalenan antara basis persekitaran (tidak wajib terbuka) dan basis persekitaran terbuka. Konstruksi berantai B_n = ⋂_{k=1}^n U_k.</p>
  <h4>Definisi &amp; notasi</h4><p>X memenuhi C₁ bila ∀x ∈ X, terdapat keluarga terhitung ℬ_x = {U_n : n ∈ ℕ} ⊆ τ dengan x ∈ U_n dan ∀V ∈ τ (x ∈ V), ∃n ∈ ℕ sehingga U_n ⊆ V. Basis bersarang memenuhi B₁ ⊇ B₂ ⊇ B₃ ⊇ ⋯.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyarangan: dari {U₁, U₂, …} di x, definisikan B₁ = U₁ dan B_n = B_{n-1} ∩ U_n untuk n ≥ 2. Setiap B_n terbuka, memuat x, dan untuk sembarang V terbuka memuat x, pilih U_k ⊆ V maka B_k ⊆ U_k ⊆ V.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ_ℓ, untuk setiap x ∈ ℝ, keluarga {[x, x + 1/n) : n ∈ ℕ} sudah berupa basis lokal terbuka bersarang dan terhitung. Latihan: buktikan bahwa keluarga tersebut tetap memenuhi definisi basis lokal di x = 0 walaupun tidak memuat interval (-ε, ε).</p>
  <h4>Batas Cakupan</h4><p>Tidak mensyaratkan agar basis lokal di dua titik berbeda memiliki hubungan satu sama lain; hal itu adalah lingkup C₂ (Bab 3).</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada karakterisasi barisan (2B–2C) dan analisis ruang metrik (2D). Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jika ℬ_x adalah basis lokal bersarang, maka ⋂_{n=1}^∞ B_n harus sama dengan {x}; sifat tersebut hanya dijamin bila ruang juga T₁.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi ketertutupan dengan barisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2B adalah Karakterisasi ketertutupan dengan barisan dalam kerangka aksioma keterbilangan pertama. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa di ruang C₁, titik penutupan suatu himpunan selalu dapat didekati oleh barisan dari himpunan tersebut.</p>
  <h4>Poin bahasan</h4><p>Lemma Barisan (Munkres §30, Teorema 30.1(a)): x ∈ cl(A) ⇔ terdapat barisan (a_n) di A yang konvergen ke x. Arah (⇐) berlaku di semua ruang topologi; arah (⇒) memerlukan C₁ (atau ruang sekuensial).</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan (a_n) konvergen ke x (ditulis a_n → x) bila ∀U ∈ τ dengan x ∈ U, ∃N ∈ ℕ sehingga ∀n ≥ N, a_n ∈ U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti (⇒): ambil basis lokal bersarang B₁ ⊇ B₂ ⊇ ⋯ di x. Karena x ∈ cl(A), setiap B_n ∩ A ≠ ∅. Dengan Aksioma Pilihan Terhitung, pilih a_n ∈ B_n ∩ A. Untuk sembarang terbuka U memuat x, ada N dengan B_N ⊆ U; untuk n ≥ N, a_n ∈ B_n ⊆ B_N ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ_ℓ, titik 0 bukan merupakan limit barisan (-1/n) karena [0, 1) memuat 0 tetapi tidak memuat -1/n. Namun untuk A = (0, 1), barisan a_n = 1/n ∈ A memenuhi a_n → 0 di ℝ_ℓ. Latihan: tentukan semua titik x ∈ ℝ yang berada di cl_ℓ((0, 1)).</p>
  <h4>Batas Cakupan</h4><p>Kelas ruang yang lebih umum di mana ketertutupan ditentukan barisan (ruang Fréchet–Urysohn dan ruang sekuensial) tidak dibahas secara mendalam di buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar karakterisasi kekontinuan dengan barisan (2C) dan perbedaan ruang C₁ vs non-C₁ pada Bab 8. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan arah (⇒) pada ruang non-C₁ seperti [0, ω₁] di mana ω₁ ∈ cl([0, ω₁)) tetapi tidak ada barisan di [0, ω₁) yang konvergen ke ω₁.</p>
  </details>
  <details>
  <summary><h3>C. Kekontinuan dan keterbukaan melalui barisan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2C adalah Kekontinuan dan keterbukaan melalui barisan dalam kerangka aksioma keterbilangan pertama. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi kekontinuan fungsi dengan kekontinuan sekuensial pada domain C₁ serta syarat himpunan tertutup/terbuka sekuensial.</p>
  <h4>Poin bahasan</h4><p>Teorema: bila f: X → Y dan X memenuhi C₁, maka f kontinu ⇔ (x_n → x di X ⇒ f(x_n) → f(x) di Y). Himpunan F ⊆ X tertutup di ruang C₁ ⇔ limit setiap barisan konvergen di F berada di F.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat sekuensial kontinu (sequentially continuous): ∀(x_n) ⊆ X, x_n → x ⇒ f(x_n) → f(x).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti (⇐): gunakan kriteria ketertutupan f(cl(A)) ⊆ cl(f(A)). Jika x ∈ cl(A) dan X adalah C₁, pilih barisan a_n ∈ A dengan a_n → x. Dengan hipotesis, f(a_n) → f(x). Karena f(a_n) ∈ f(A), maka f(x) ∈ cl(f(A)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_ℓ, fungsi identitas f: ℝ_ℓ → ℝ_std kontinu karena setiap barisan konvergen di ℝ_ℓ juga konvergen di ℝ_std. Sebaliknya, fungsi identitas g: ℝ_std → ℝ_ℓ tidak kontinu karena barisan x_n = -1/n konvergen ke 0 di ℝ_std, tetapi g(x_n) = -1/n tidak konvergen ke 0 di ℝ_ℓ (persekitaran [0, 1) tidak memuat suku mana pun). Latihan: gunakan argumen barisan untuk memeriksa kekontinuan fungsi tangga di ℝ_ℓ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup teori jaring (nets) dan filter secara penuh; untuk ruang non-C₁ rujukan diberikan ke Willard (2004) §11–12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dengan pembahasan kekompakan sekuensial pada Bab 9. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya barisan dari satu sisi (misalnya x_n = 1/n) saat menyangkal kekontinuan fungsi pada topologi urutan atau batas bawah.</p>
  </details>
  <details>
  <summary><h3>D. Setiap ruang metrik memenuhi C₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2D adalah Setiap ruang metrik memenuhi C₁ dalam kerangka aksioma keterbilangan pertama. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa struktur metrik secara otomatis menjamin keterbilangan pertama dengan bola terbuka berjari-jari rasional/satuan.</p>
  <h4>Poin bahasan</h4><p>Bola terbuka B_d(x, 1/n) untuk n ∈ ℕ selalu membentuk basis lokal bersarang dan terhitung di setiap x ∈ X. Konsekuensi bagi karakterisasi metrisabilitas: ruang yang gagal C₁ tidak mungkin metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>B_d(x, r) = {y ∈ X : d(x, y) &lt; r}, dengan r &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: (1) setiap B_d(x, 1/n) terbuka dan memuat x; (2) B_d(x, 1/(n+1)) ⊆ B_d(x, 1/n); (3) bila x ∈ U terbuka, ∃ε &gt; 0 sehingga B_d(x, ε) ⊆ U; pilih n ∈ ℕ dengan 1/n &lt; ε (sifat Archimedes), maka B_d(x, 1/n) ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan pada ruang metrik diskrit tak terhitung (ℝ, d_diskrit) dengan d(x, y) = 1 untuk x ≠ y, bola B_d(x, 1/2) = {x} memberikan basis lokal tunggal, sehingga tetap C₁. Latihan: tunjukkan bahwa ruang fungsional C([0,1]) dengan metrik supremum memenuhi C₁ tetapi jelaskan secara intuitif mengapa perlu diperiksa ulang untuk C₂.</p>
  <h4>Batas Cakupan</h4><p>Teorema metrisasi lengkap dibahas di Buku 18 dan diringkas kaitannya pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menyediakan uji cepat penolakan metrisabilitas yang dipakai pada Bab 8 dan Bab 17. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap ruang C₁ pasti metrisabel; contoh tandingan klasik adalah ℝ_ℓ (C₁ namun tidak C₂, padahal metrik+separable harus C₂) dan garis dua asal (C₁ namun non-Hausdorff).</p>
  </details>
  <details>
  <summary><h3>E. Stabilitas C₁ terhadap subruang, produk, dan kuosien</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 2E adalah Stabilitas C₁ terhadap subruang, produk, dan kuosien dalam kerangka aksioma keterbilangan pertama. Rujukan utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan operasi topologi mana yang melestarikan aksioma keterbilangan pertama dan mana yang merusaknya.</p>
  <h4>Poin bahasan</h4><p>Sifat herediter penuh (sembarang subruang Y ⊆ X dari ruang C₁ adalah C₁). Produk terhitung ∏_{n=1}^∞ X_n dari ruang C₁ tetap C₁. Produk tak terhitung dari ruang nontrivial T₁ gagal C₁. Peta kuosien belum tentu melestarikan C₁.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℬ_x basis lokal di x dalam X, maka ℬ_x^Y = {U ∩ Y : U ∈ ℬ_x} adalah basis lokal di x dalam subruang Y.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti produk terhitung X = ∏_{n=1}^∞ X_n: untuk x = (x_n), misal ℬ_{x_n} basis lokal terhitung di X_n. Keluarga himpunan terbuka dasar berbentuk ∏_{n=1}^∞ U_n di mana U_n ∈ ℬ_{x_n} untuk n dalam subhimpunan berhingga F ⊆ ℕ dan U_n = X_n untuk n ∉ F. Karena koleksi subhimpunan berhingga dari ℕ terhitung dan tiap produk terhitung dari keluarga terhitung tetap terhitung, basis lokal ini terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝ^ℝ (produk tak terhitung salinan ℝ dengan topologi produk) tidak memenuhi C₁: misal {U_k} keluarga terhitung persekitaran fungsi nol f ≡ 0; tiap U_k hanya membatasi himpunan berhingga koordinat F_k. Gabungan F = ⋃_k F_k masih terhitung, jadi ada t₀ ∈ ℝ \ F. Persekitaran V = {g : |g(t₀)| &lt; 1} tidak memuat satupun U_k. Latihan: buktikan bahwa ruang hasil bagi ℝ/ℤ (dengan ℤ diciutkan ke satu titik) gagal C₁ di kelas [ℤ].</p>
  <h4>Batas Cakupan</h4><p>Sifat ruang C₁ di bawah peta tertutup atau terbuka dibahas singkat sebagai latihan di Bab 13, bukan teori peta sempurna penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung saat membandingkan tabel stabilitas di Bab 11. Sumber utama: Munkres (2000) §30; Willard (2004) §16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat C₁ selalu lestari di bawah hasil bagi kontinu atau produk tak terhitung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Aksioma keterbilangan kedua</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji ruang terhitung kedua (C₂), penyederhanaan basis sebarang menjadi basis terhitung, implikasi terhadap himpunan terbuka yang saling asing, serta kestabilannya pada subruang dan produk terhitung. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <details>
  <summary><h3>A. Definisi formal ruang terhitung kedua (C₂)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3A adalah Definisi formal ruang terhitung kedua (C₂) dalam kerangka aksioma keterbilangan kedua. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan definisi aksioma keterbilangan kedua dan membedakannya dari keberadaan subbasis terhitung.</p>
  <h4>Poin bahasan</h4><p>Basis global terhitung ℬ = {B_n : n ∈ ℕ}. Ekuivalensi antara memiliki basis terhitung dan memiliki subbasis terhitung 𝒮 (karena koleksi irisan berhingga dari himpunan terhitung tetap terhitung).</p>
  <h4>Definisi &amp; notasi</h4><p>X memenuhi C₂ bila terdapat keluarga terhitung ℬ ⊆ τ sehingga ∀U ∈ τ, U = ⋃{B ∈ ℬ : B ⊆ U}. Kardinalitas bobot ruang (weight) dinotasikan w(X) ≤ ℵ₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari subbasis terhitung 𝒮 ke basis terhitung ℬ: definisikan ℬ = {S₁ ∩ ⋯ ∩ S_k : k ∈ ℕ, S_i ∈ 𝒮}. Karena |𝒮^{&lt;ω}| ≤ ℵ₀, maka |ℬ| ≤ ℵ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_std, subbasis 𝒮 = {(−∞, q) : q ∈ ℚ} ∪ {(p, ∞) : p ∈ ℚ} berukuran terhitung dan menghasilkan basis interval terbuka berujung rasional {(p, q) : p, q ∈ ℚ, p &lt; q}. Latihan: tunjukkan bahwa ruang (ℝ, τ_upper) dengan basis {(−∞, a) : a ∈ ℝ} memenuhi C₂ melalui subbasis terhitung {(−∞, q) : q ∈ ℚ}.</p>
  <h4>Batas Cakupan</h4><p>Konsep bobot tak terhitung w(X) = κ dibahas sebatas pengantar pada Bab 16 (menaksir ukuran basis).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk pembuktian C₂ ⇒ separable dan C₂ ⇒ Lindelöf di Bab 4. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah himpunan terbuka di τ menjadi terhitung; untuk ℝ_std, |ℬ| = ℵ₀ tetapi |τ| = 2^{ℵ₀} = 𝔠.</p>
  </details>
  <details>
  <summary><h3>B. Mengurangi basis sembarang menjadi basis terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3B adalah Mengurangi basis sembarang menjadi basis terhitung dalam kerangka aksioma keterbilangan kedua. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan Teorema Pengurangan Basis: pada ruang C₂, setiap basis 𝒜 (sebesar apa pun) memuat subkeluarga terhitung 𝒜₀ ⊆ 𝒜 yang tetap menjadi basis.</p>
  <h4>Poin bahasan</h4><p>Langkah bukti menggunakan sifat Lindelöf dari setiap himpunan terbuka di ruang C₂ (atau pemilihan berpasangan melalui basis terhitung ℬ). Perbedaan dengan hanya mengatakan ada basis terhitung lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℬ basis terhitung dan 𝒜 sembarang basis bagi τ, maka ∃𝒜₀ ⊆ 𝒜 dengan |𝒜₀| ≤ ℵ₀ yang juga menjadi basis bagi τ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti langsung tanpa memanggil Lindelöf: untuk setiap pasangan (B_m, B_n) ∈ ℬ × ℬ sedemikian rupa sehingga terdapat A ∈ 𝒜 dengan B_m ⊆ A ⊆ B_n, pilih tepat satu A_{m,n} ∈ 𝒜 tersebut. Kumpulan 𝒜₀ = {A_{m,n}} terhitung karena ℬ × ℬ terhitung. Untuk sembarang x ∈ U ∈ τ, pilih B_n ∈ ℬ dengan x ∈ B_n ⊆ U, lalu pilih A ∈ 𝒜 dengan x ∈ A ⊆ B_n, lalu pilih B_m ∈ ℬ dengan x ∈ B_m ⊆ A. Maka B_m ⊆ A_{m,n} ⊆ B_n ⊆ U sehingga x ∈ A_{m,n} ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ_std, misal 𝒜 adalah seluruh koleksi interval terbuka berujung irasional. Meskipun 𝒜 berukuran kontinu 𝔠, selalu ada subkeluarga terhitung dari interval berujung irasional yang tetap menjadi basis ℝ_std. Latihan: bangun secara eksplisit subbasis terhitung di ℝ_std yang semua ujungnya berupa bilangan irasional √2 + q (q ∈ ℚ).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema pemangkasan subbasis minimal tanpa keterbilangan.</p>
  <h4>Keterkaitan</h4><p>Berguna saat membangun fungsi pemisah pada Teorema Metrisasi Urysohn (Bab 17) dan menaksir ukuran basis (Bab 16). Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyimpulkan bahwa setiap basis di ruang C₂ pasti terhitung; yang benar adalah setiap basis memuat subbasis terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Batas kardinalitas himpunan terbuka saling asing dan topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3C adalah Batas kardinalitas himpunan terbuka saling asing dan topologi dalam kerangka aksioma keterbilangan kedua. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan konsekuensi kardinalitas utama C₂: kondisi rantai terhitung (ccc) dan batas atas |τ| ≤ 𝔠 serta |X| ≤ 𝔠 bila T₀.</p>
  <h4>Poin bahasan</h4><p>Setiap keluarga himpunan terbuka tak kosong yang saling asing berpasangan paling banyak terhitung. Setiap himpunan terbuka adalah gabungan subkeluarga ℬ sehingga |τ| ≤ 2^{ℵ₀} = 𝔠. Jika X adalah T₀ dan C₂, maka |X| ≤ 𝔠.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi rantai terhitung (ccc, countable chain condition): setiap keluarga 𝒰 ⊆ τ \ {∅} yang saling asing berpasangan (U ∩ V = ∅ untuk U ≠ V) memenuhi |𝒰| ≤ ℵ₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ccc: dari setiap U ∈ 𝒰, pilih satu B_U ∈ ℬ dengan ∅ ≠ B_U ⊆ U. Karena himpunan-himpunan U saling asing, pemetaan U ↦ B_U injektif ke dalam ℬ. Maka |𝒰| ≤ |ℬ| ≤ ℵ₀. Bukti |X| ≤ 𝔠 untuk T₀: pemetaan x ↦ {B ∈ ℬ : x ∈ B} ∈ 𝒫(ℬ) injektif.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika X memiliki tak terhitung banyaknya komponen terbuka (misalnya ruang diskrit ℝ), maka X langsung gagal C₂. Latihan: buktikan bahwa jika X adalah T₁ dan |X| &gt; 𝔠, maka X tidak mungkin memenuhi C₂.</p>
  <h4>Batas Cakupan</h4><p>Sifat ccc secara mandiri tanpa C₂ (seperti masalah Suslin pada garis terurut) hanya disinggung sepintas di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat diagnostik cepat untuk menolak C₂ pada Bab 8 dan Bab 14. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menghapus syarat T₀ saat mengklaim |X| ≤ 𝔠; ruang indiscreet pada himpunan berdaya kuasa 2^𝔠 tetap memenuhi C₂ dengan basis {∅, X}.</p>
  </details>
  <details>
  <summary><h3>D. Subruang, produk terhitung, dan peta terbuka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3D adalah Subruang, produk terhitung, dan peta terbuka dalam kerangka aksioma keterbilangan kedua. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah bagaimana sifat C₂ diwariskan ke sembarang subruang, produk terhitung, dan citra oleh peta terbuka kontinu surjektif.</p>
  <h4>Poin bahasan</h4><p>Sifat herediter penuh C₂. Produk terhitung ∏_{n=1}^∞ X_n dari ruang C₂ tetap C₂. Peta kontinu surjektif terbuka f: X → Y melestarikan C₂ (karena {f(B) : B ∈ ℬ} adalah basis terhitung bagi Y). Peta kontinu tertutup belum tentu melestarikan C₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f: X → Y kontinu, surjektif, dan terbuka (open map), maka f(B) terbuka di Y dan untuk setiap V terbuka di Y serta y = f(x) ∈ V, ada B ∈ ℬ dengan x ∈ B ⊆ f⁻¹(V) sehingga y ∈ f(B) ⊆ V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti produk terhitung: untuk X_n dengan basis terhitung ℬ_n (asumsikan X_n ∈ ℬ_n), basis produk memuat himpunan silinder ∏ U_n di mana hanya berhingga banyaknya koordinat yang U_n ≠ X_n dan U_n ∈ ℬ_n. Karena himpunan semua pilihan berhingga itu terhitung, produk terhitung adalah C₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder S¹ × ℕ, kubus Hilbert [0, 1]^ℕ, dan ruang Cantor {0, 1}^ℕ semuanya merupakan ruang C₂ karena merupakan produk terhitung ruang C₂. Latihan: buktikan bahwa ℝ/ℤ (dengan ℤ diciutkan menjadi satu titik) tidak memenuhi C₂ meskipun merupakan citra kuosien kontinu dari ℝ yang C₂.</p>
  <h4>Batas Cakupan</h4><p>Teorema lanjutan tentang peta sempurna (perfect maps) yang melestarikan bobot ruang dibahas pada Engelking (1989) §3.7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel sifat operasional C₁–C₂–separable–Lindelöf pada Bab 11. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap citra kontinu surjektif dari ruang C₂ pasti C₂; contoh tandingan adalah hasil bagi ℝ/ℤ (gagal C₁ sehingga pasti gagal C₂).</p>
  </details>
  <details>
  <summary><h3>E. C₂ sebagai fondasi metrisasi dan pembenaman</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 3E adalah C₂ sebagai fondasi metrisasi dan pembenaman dalam kerangka aksioma keterbilangan kedua. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan pratinjau peran strategis C₂ dalam topologi lanjut: ruang Polak, pembenaman Urysohn, dan manifold topologi.</p>
  <h4>Poin bahasan</h4><p>Mengapa definisi manifold topologi mewajibkan Hausdorff dan C₂ (mencegah garis panjang ω₁). Peran C₂ dalam Teorema Metrisasi Urysohn dan Teorema Pembenaman ke kubus Hilbert [0, 1]^ℕ.</p>
  <h4>Definisi &amp; notasi</h4><p>Manifold topologi berdimensi n: ruang Hausdorff, C₂, dan lokal Euklides terhadap ℝⁿ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur pembenaman (pratinjau): bila X regular, T₁, dan C₂, pasangan basis (B_m, B_n) dengan cl(B_m) ⊆ B_n berjumlah terhitung; tiap pasangan menghasilkan fungsi Urysohn f_{m,n}: X → [0, 1]; pemetaan diagonal F(x) = (f_{m,n}(x)) membenamkan X ke dalam [0, 1]^ℕ.</p>
  <h4>Contoh &amp; latihan</h4><p>Garis panjang (long line) bersifat Hausdorff dan lokal Euklides 1-dimensi, namun tidak C₂ sehingga bukan manifold standar. Latihan: jelaskan mengapa komponen terbuka tak terhitung dari garis diskrit ℝ juga tidak diizinkan dalam definisi manifold standar.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian penuh Teorema Metrisasi Urysohn dan Nagata–Smirnov berada di Buku 18 dan diringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memberi motivasi jangka panjang atas pentingnya Bab 3 bagi keseluruhan cabang Topologi. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lokal Euklides dan Hausdorff saja sudah menjamin keberadaan partisi kesatuan terhitung dan metrisabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hubungan dua aksioma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan struktur lengkap implikasi dan non-implikasi antara C₁, C₂, separabilitas, dan sifat Lindelöf, termasuk kasus khusus pada ruang metrik di mana tiga sifat global saling ekuivalen. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Implikasi langsung dari C₂ ke C₁, separable, dan Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4A adalah Implikasi langsung dari C₂ ke C₁, separable, dan Lindelöf dalam kerangka hubungan dua aksioma. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan tiga implikasi dasar yang menjadikan C₂ sifat paling kuat di antara keempat aksioma keterbilangan.</p>
  <h4>Poin bahasan</h4><p>C₂ ⇒ C₁ (pembatasan basis global ke titik x). C₂ ⇒ separable (pilih satu titik x_B ∈ B untuk tiap B ∈ ℬ tak kosong). C₂ ⇒ Lindelöf (setiap liputan terbuka 𝒰 diringkas lewat subkeluarga basis ℬ₀).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℬ basis terhitung: ℬ_x = {B ∈ ℬ : x ∈ B}; D = {x_B : B ∈ ℬ, B ≠ ∅}; ℬ₀ = {B ∈ ℬ : ∃U ∈ 𝒰, B ⊆ U}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti C₂ ⇒ Lindelöf: misal 𝒰 liputan terbuka X. Bentuk ℬ₀ = {B ∈ ℬ : ∃U ∈ 𝒰 sehingga B ⊆ U}. Karena ℬ₀ ⊆ ℬ, maka ℬ₀ terhitung. Untuk setiap x ∈ X, ada U ∈ 𝒰 dengan x ∈ U dan ada B ∈ ℬ dengan x ∈ B ⊆ U, sehingga B ∈ ℬ₀. Jadi ℬ₀ meliput X. Untuk tiap B ∈ ℬ₀, pilih satu U_B ∈ 𝒰 dengan B ⊆ U_B. Maka {U_B : B ∈ ℬ₀} adalah subliputan terhitung dari 𝒰.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_std dengan basis interval rasional ℬ, pemilihan titik tengah (p+q)/2 ∈ (p, q) menghasilkan himpunan padat D = ℚ. Latihan: tuliskan bukti lengkap C₂ ⇒ separable dengan memilih D = {x_B : B ∈ ℬ \ {∅}} dan tunjukkan ∀U ∈ τ \ {∅}, U ∩ D ≠ ∅.</p>
  <h4>Batas Cakupan</h4><p>Belum membahas arah sebaliknya; contoh gagal disediakan pada 4B dan Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka utama untuk seluruh diagram implikasi pada 4E dan Bab 11. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyusun subliputan pada bukti C₂ ⇒ Lindelöf tanpa menunjukkan bahwa ⋃ ℬ₀ benar-benar sama dengan X.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa C₁ tidak mengimplikasikan C₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4B adalah Mengapa C₁ tidak mengimplikasikan C₂ dalam kerangka hubungan dua aksioma. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan secara formal bahwa keterbilangan pertama jauh lebih lemah dari keterbilangan kedua melalui dua contoh tandingan berbeda.</p>
  <h4>Poin bahasan</h4><p>Contoh 1: ruang diskrit tak terhitung (ℝ, τ_d), C₁ tetapi gagal separable dan gagal Lindelöf. Contoh 2: garis Sorgenfrey ℝ_ℓ, C₁, separable, dan Lindelöf, tetapi tetap gagal C₂!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ_ℓ, basis ℬ_ℓ = {[a, b) : a &lt; b}. Bila ℬ sembarang basis ℝ_ℓ dan x ∈ ℝ, harus ada B_x ∈ ℬ dengan x ∈ B_x ⊆ [x, x+1), sehingga inf(B_x) = x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ℝ_ℓ tidak C₂: untuk tiap x ∈ ℝ, pilih B_x ∈ ℬ dengan x ∈ B_x ⊆ [x, x+1). Perhatikan bahwa x adalah elemen terkecil dari B_x. Maka untuk x ≠ y, elemen terkecil B_x dan B_y berbeda sehingga B_x ≠ B_y. Jadi pemetaan x ↦ B_x injektif dari ℝ ke ℬ, sehingga |ℬ| ≥ 𝔠 &gt; ℵ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan sifat: (ℝ, τ_d) gagal C₂ karena terlalu banyak titik terisolasi; ℝ_ℓ gagal C₂ walaupun ia separable, Lindelöf, dan bahkan T₄! Latihan: buktikan bahwa setiap keluarga basis untuk ruang diskrit (ℝ, τ_d) memuat semua singleton {{x} : x ∈ ℝ} sehingga berukuran ≥ 𝔠.</p>
  <h4>Batas Cakupan</h4><p>Kajian lebih luas mengenai contoh gagal lain seperti papan Moore dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menegaskan bahwa gabungan C₁ + separable + Lindelöf sekalipun tetap belum cukup untuk menjamin C₂. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa bukti ℝ_ℓ tidak C₂ cukup hanya dengan menyebut 'basis {[a, b)} berukuran tak terhitung', padahal ℝ_std juga bisa didefinisikan dengan basis {(a, b)} yang tak terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi C₂, separable, dan Lindelöf pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4C adalah Ekuivalensi C₂, separable, dan Lindelöf pada ruang metrik dalam kerangka hubungan dua aksioma. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema klasik bahwa pada sembarang ruang metrik (X, d), ketiga sifat global C₂, separable, dan Lindelöf saling ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Alur siklus bukti: C₂ ⇒ separable ⇒ C₂, dan C₂ ⇒ Lindelöf ⇒ C₂. (C₂ ⇒ separable dan C₂ ⇒ Lindelöf sudah terbukti untuk semua ruang topologi; kita hanya perlu dua arah balik memakai metrik d.)</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk separable: ℬ = {B_d(a, 1/n) : a ∈ D, n ∈ ℕ}. Untuk Lindelöf: untuk tiap n ∈ ℕ, ambil subliputan terhitung 𝒰_n dari liputan {B_d(x, 1/n) : x ∈ X}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti separable ⇒ C₂ (metrik): misal D terhitung padat di (X, d). Bentuk ℬ = {B_d(a, 1/n) : a ∈ D, n ∈ ℕ}; jelas |ℬ| ≤ ℵ₀. Untuk sembarang x ∈ U terbuka, pilih ε &gt; 0 sehingga B_d(x, ε) ⊆ U. Pilih n ∈ ℕ dengan 2/n &lt; ε. Karena D padat, ada a ∈ D ∩ B_d(x, 1/n). Maka x ∈ B_d(a, 1/n) dan untuk y ∈ B_d(a, 1/n), d(y, x) ≤ d(y, a) + d(a, x) &lt; 1/n + 1/n = 2/n &lt; ε, sehingga B_d(a, 1/n) ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti Lindelöf ⇒ C₂ (metrik): untuk tiap n ∈ ℕ, liputan {B_d(x, 1/n) : x ∈ X} memiliki subliputan terhitung {B_d(x_{n,k}, 1/n) : k ∈ ℕ}. Himpunan D = {x_{n,k} : n, k ∈ ℕ} terhitung dan padat (untuk sembarang x ∈ X dan r &gt; 0, pilih 1/n &lt; r; ada k dengan x ∈ B_d(x_{n,k}, 1/n), maka d(x, x_{n,k}) &lt; r), sehingga X separable dan lalu C₂. Latihan: gunakan teorema ini untuk membuktikan bahwa ruang barisan ℓ^∞ tidak separable (temukan himpunan diskrit tak terhitung berjarak 1).</p>
  <h4>Batas Cakupan</h4><p>Ekuivalensi ini berlaku pula untuk ruang pseudometrik, tetapi gagal pada ruang topologi umum (lihat 4D dan Bab 8).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada uji metrisasi di Bab 17: ruang separable non-C₂ (seperti ℝ_ℓ atau ℝ_ℓ²) pasti tidak metrisabel. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 pada ketaksamaan segitiga (memilih 1/n &lt; ε alih-alih 2/n &lt; ε) saat membuktikan separable ⇒ C₂ pada ruang metrik.</p>
  </details>
  <details>
  <summary><h3>D. Pemisahan antara separable dan Lindelöf di luar ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4D adalah Pemisahan antara separable dan Lindelöf di luar ruang metrik dalam kerangka hubungan dua aksioma. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa tanpa struktur metrik, separabilitas dan sifat Lindelöf bersifat independen satu sama lain.</p>
  <h4>Poin bahasan</h4><p>Separable ⇏ Lindelöf: bidang Sorgenfrey ℝ_ℓ² (padat terhitung ℚ², tetapi anti-diagonal {(x, -x)} tertutup dan diskrit berdaya kuasa 𝔠). Lindelöf ⇏ separable: topologi koterhitung (ℝ, τ_cc) (setiap liputan terbuka menyisakan paling banyak terhitung titik, tetapi setiap himpunan terhitung tertutup).</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-diagonal L = {(x, -x) : x ∈ ℝ} ⊆ ℝ_ℓ². Topologi koterhitung τ_cc = {∅} ∪ {U ⊆ ℝ : ℝ \ U terhitung}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji anti-diagonal di ℝ_ℓ²: untuk (x, -x) ∈ L, himpunan terbuka [x, x+1) × [-x, -x+1) memotong L hanya di {(x, -x)}. Jika (a, b) ∉ L, maka a + b ≠ 0; bila a+b &gt; 0 ambil [a, a+1)×[b, b+1) yang seluruh titiknya punya jumlah koordinat &gt; 0; bila a+b &lt; 0 ambil [a, a+|a+b|/2)×[b, b+|a+b|/2) yang seluruh titiknya punya jumlah koordinat &lt; 0. Jadi L tertutup dan diskrit tak terhitung; liputan terbuka {{ℝ_ℓ² \ L}} ∪ {[x, x+1)×[-x, -x+1) : x ∈ ℝ} tidak punya subliputan terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (ℝ, τ_cc), bila 𝒰 liputan terbuka tak kosong, pilih U₀ ∈ 𝒰 tak kosong. Maka ℝ \ U₀ terhitung; untuk setiap y ∈ ℝ \ U₀ pilih satu U_y ∈ 𝒰 memuat y. Maka {U₀} ∪ {U_y} adalah subliputan terhitung. Namun untuk D ⊆ ℝ terhitung, D tertutup sehingga cl(D) = D ≠ ℝ. Latihan: buktikan bahwa (ℝ, τ_cf) (kofinit) bersifat kompak (sehingga Lindelöf) dan separable sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Pendalaman mengenai ruang Lindelöf dan produk ruang Lindelöf dibahas penuh di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mengungkap struktur lengkap ketidakbergantungan sifat global pada ruang non-metrik. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa karena ℝ_ℓ Lindelöf dan separable, maka hasil kalinya ℝ_ℓ × ℝ_ℓ otomatis Lindelöf.</p>
  </details>
  <details>
  <summary><h3>E. Diagram implikasi umum dan kasus khusus</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4E adalah Diagram implikasi umum dan kasus khusus dalam kerangka hubungan dua aksioma. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum seluruh hubungan logika C₁, C₂, separable, Lindelöf, kompak, dan metrik dalam satu peta keputusan terpadu.</p>
  <h4>Poin bahasan</h4><p>Peta panah satu arah pada ruang umum; keruntuhan menjadi kelas ekuivalen pada ruang metrik; penambahan syarat kompak (kompak ⇒ Lindelöf); dan penambahan syarat T₁/T₀ pada beberapa pernyataan kardinalitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi diagram: A → B berarti A selalu mengimplikasikan B; A ↛ B berarti terdapat contoh tandingan di Steen &amp; Seebach (1995).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan membaca diagram: sebelum mengaktifkan panah balik (misalnya separable ⇒ C₂), periksa apakah hipotesis tambahan (seperti metrisabilitas atau |X| ≤ ℵ₀) benar-benar terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh rantai verifikasi: ℝ_ℓ² separable (ℚ² padat) tetapi tidak Lindelöf (anti-diagonal) ⇒ pasti tidak C₂ ⇒ pasti tidak metrisabel! Latihan: gambarkan diagram panah lengkap untuk enam sifat {C₂, C₁, separable, Lindelöf, ccc, kompak} dan tuliskan satu contoh tandingan untuk setiap panah yang tidak berlaku.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan aksioma keterbilangan kardinal lebih tinggi (seperti metacompact atau paracompact penuh) dalam diagram inti.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi Bab 11 (Tabel aksioma dan sifat) dan latihan Bab 13–14. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Memakai implikasi kompak ⇒ C₁ atau kompak ⇒ separable; keduanya salah (contoh: [0, ω₁] dan {0, 1}^{ℝ}).</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan struktur pembuktian dan peran Aksioma Pilihan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 4F adalah Ringkasan struktur pembuktian dan peran Aksioma Pilihan dalam kerangka hubungan dua aksioma. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat di mana Aksioma Pilihan Terhitung (CC) digunakan secara esensial dalam teori keterbilangan dasar.</p>
  <h4>Poin bahasan</h4><p>Bukti Lemma Barisan (C₁ ⇒ sekuensial), C₂ ⇒ separable (memilih satu titik per elemen basis), C₂ ⇒ Lindelöf (memilih satu U_B per B ∈ ℬ₀), serta sifat terhitung dari gabungan terhitung himpunan terhitung semuanya memakai bentuk lemah Aksioma Pilihan.</p>
  <h4>Definisi &amp; notasi</h4><p>AC_ω (Countable Choice): setiap keluarga terhitung himpunan tak kosong memiliki fungsi pilihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi posisi AC dalam bukti: (1) tandai langkah 'pilih satu elemen x_n ∈ A_n untuk tiap n ∈ ℕ'; (2) catat apakah konstruksi dapat dibuat kanonik (seperti memilih titik tengah interval rasional di ℝ_std) atau memerlukan AC_ω.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_std, pemilihan x_B = (p+q)/2 untuk B = (p, q) tidak memerlukan AC sama sekali. Pada ruang C₂ abstrak, tidak ada titik tengah kanonik sehingga pemilihan satu x_B ∈ B membutuhkan AC_ω. Latihan: periksa apakah bukti C₂ ⇒ C₁ memerlukan Aksioma Pilihan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model ZF tanpa AC (seperti model Cohen/Feferman); catatan ini hanya menandai transparansi logis dalam kerangka ZFC baku.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman metodologis pembuktian di Bab 2–4 sebelum masuk ke separabilitas lanjut di Bab 5. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bukti 'gabungan terhitung dari himpunan terhitung adalah terhitung' sepenuhnya bebas dari Aksioma Pilihan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Ruang terhitung-terpisahkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji ruang separable (memiliki subhimpunan padat terhitung) secara mandiri, teknik konstruksi himpunan padat, kondisi rantai terhitung, perilaku pada produk tak terhitung (Teorema Hewitt–Marczewski–Pondiczery), dan kegagalan sifat herediter. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Definisi himpunan padat dan ruang separable</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5A adalah Definisi himpunan padat dan ruang separable dalam kerangka ruang terhitung-terpisahkan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan sifat separabilitas secara ekuivalen melalui penutupan himpunan padat maupun perpotongan dengan setiap himpunan terbuka tak kosong.</p>
  <h4>Poin bahasan</h4><p>Ekuivalensi: D padat di X ⇔ cl(D) = X ⇔ ∀U ∈ τ \ {∅}, U ∩ D ≠ ∅ ⇔ ∀B ∈ ℬ \ {∅}, B ∩ D ≠ ∅ (untuk sembarang basis ℬ).</p>
  <h4>Definisi &amp; notasi</h4><p>D ⊆ X disebut padat (dense) bila cl(D) = X. X disebut separable bila ∃D ⊆ X padat dengan |D| ≤ ℵ₀. Kepadatan (density) ruang dinotasikan d(X) = min{|D| : cl(D) = X}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji separabilitas praktis: pilih satu basis ℬ yang sederhana, usulkan kandidat D terhitung, lalu buktikan setiap elemen basis tak kosong B ∈ ℬ memuat minimal satu elemen D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang fungsional C([0, 1]) dengan metrik supremum, Teorema Aproksimasi Weierstrass menjamin himpunan polinomial berkoefisien rasional ℚ[x] padat dan terhitung, sehingga C([0, 1]) separable. Latihan: buktikan bahwa himpunan barisan real yang hanya memiliki berhingga entri tak nol (semuanya rasional) padat di ruang ℓ^p untuk 1 ≤ p &lt; ∞.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang fungsional L^p dengan teori ukuran penuh; contoh ℓ^p dan C([0,1]) cukup sebagai ilustrasi metrik.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembahasan batas kardinalitas dan kestabilan di 5B–5E. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan himpunan padat (cl(D) = X) dengan ruang terpisah/Hausdorff (T₂) atau terputus.</p>
  </details>
  <details>
  <summary><h3>B. Kardinalitas ruang separable dan kondisi rantai terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5B adalah Kardinalitas ruang separable dan kondisi rantai terhitung dalam kerangka ruang terhitung-terpisahkan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan batas atas kardinalitas ruang Hausdorff separable (|X| ≤ 2^𝔠) dan implikasi separable ⇒ ccc.</p>
  <h4>Poin bahasan</h4><p>Jika X separable maka X memenuhi ccc. Jika X Hausdorff dan separable, maka |X| ≤ 2^{2^{ℵ₀}} = 2^𝔠 (karena pemetaan x ↦ {U ∩ D : x ∈ U ∈ τ} injektif ke 𝒫(𝒫(D))).</p>
  <h4>Definisi &amp; notasi</h4><p>d(X) ≤ ℵ₀ ⇒ c(X) ≤ ℵ₀ (cellularity), di mana c(X) = sup{|𝒰| : 𝒰 keluarga terbuka tak kosong saling asing}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti injektivitas untuk |X| ≤ 2^𝔠 (Hausdorff + separable): misal x ≠ y di X. Karena Hausdorff, ada terbuka U, V saling asing dengan x ∈ U dan y ∈ V. Tunjukkan bahwa cl(U ∩ D) ∩ V = ∅, padahal y ∈ V = int(V) dan y ∈ cl(V ∩ D), sehingga V ∩ D ∉ {W ∩ D : x ∈ W ∈ τ}. Dengan kata lain, koleksi jejak 𝒩_D(x) = {U ∩ D : x ∈ U ∈ τ} membedakan titik; karena |D| ≤ ℵ₀, maka |𝒫(𝒫(D))| ≤ 2^{2^{ℵ₀}} = 2^𝔠.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebaliknya, ruang dengan |X| &gt; 2^𝔠 dan Hausdorff pasti tidak separable (contoh: produk {0, 1}^I dengan |I| &gt; 𝔠). Latihan: tunjukkan bahwa pada ruang metrik separable, batas atas ini menajam menjadi |X| ≤ 𝔠.</p>
  <h4>Batas Cakupan</h4><p>Masalah Suslin dan contoh ccc non-separable berbasis aksioma himpunan lanjut tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Memberi uji kardinalitas yang melengkapi batas C₂ (|X| ≤ 𝔠) dari Bab 3. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ruang Hausdorff separable paling banyak berukuran kontinu 𝔠; contoh βℕ (kompaktifikasi Stone–Čech dari ℕ) bersifat kompak Hausdorff separable dengan |βℕ| = 2^𝔠!</p>
  </details>
  <details>
  <summary><h3>C. Citra kontinu dan kegagalan sifat herediter</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5C adalah Citra kontinu dan kegagalan sifat herediter dalam kerangka ruang terhitung-terpisahkan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa separabilitas lestari di bawah peta kontinu surjektif namun gagal diwariskan ke sembarang subruang bahkan subruang tertutup.</p>
  <h4>Poin bahasan</h4><p>Jika f: X → Y kontinu dan surjektif serta X separable, maka f(D) padat dan terhitung di Y. Sebaliknya, subruang terbuka dari ruang separable selalu separable (karena D ∩ U padat di U), tetapi subruang tertutup belum tentu separable!</p>
  <h4>Definisi &amp; notasi</h4><p>Jika U terbuka di X dan cl(D) = X, maka cl_U(D ∩ U) = U. Untuk subruang tertutup F ⊆ X, bisa terjadi F ∩ D = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti subruang terbuka: bila V tak kosong terbuka di U, maka V terbuka di X karena U terbuka di X. Karena D padat di X, V ∩ D ≠ ∅; karena V ⊆ U, maka V ∩ (D ∩ U) ≠ ∅. Bukti peta kontinu surjektif: untuk setiap V terbuka tak kosong di Y, f⁻¹(V) terbuka tak kosong di X sehingga memotong D, artinya V memotong f(D).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh klasik kegagalan herediter tertutup: bidang Sorgenfrey ℝ_ℓ² separable (ℚ² padat), tetapi anti-diagonal L = {(x, -x)} adalah subruang tertutup diskrit berukuran 𝔠 sehingga tidak separable. Demikian pula garis y = 0 pada bidang Moore (Niemytzki) tertutup dan diskrit berukuran 𝔠. Latihan: buktikan secara langsung bahwa jika X separable dan U terbuka di X, maka U separable.</p>
  <h4>Batas Cakupan</h4><p>Ruang hereditarily separable (HS) dan hubungannya dengan S-space/L-space berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara tajam perbedaan perilaku subruang separable dengan C₁ dan C₂ (Bab 2–3). Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan anggapan keliru 'subruang tertutup dari ruang separable pasti separable' di luar ruang metrik.</p>
  </details>
  <details>
  <summary><h3>D. Produk ruang separable dan Teorema Hewitt–Marczewski–Pondiczery</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5D adalah Produk ruang separable dan Teorema Hewitt–Marczewski–Pondiczery dalam kerangka ruang terhitung-terpisahkan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa produk hingga, terhitung, bahkan produk hingga 𝔠 banyaknya ruang separable tetap separable.</p>
  <h4>Poin bahasan</h4><p>Pernyataan Teorema Hewitt–Marczewski–Pondiczery (HMP): jika |I| ≤ 𝔠 dan setiap X_i (i ∈ I) separable, maka ∏_{i ∈ I} X_i dengan topologi produk adalah separable. Kontras dengan produk {0, 1}^I untuk |I| lebih dari 𝔠 yang tidak separable.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan HMP, cukup memetakan indeks I secara injektif ke dalam [0, 1] dan menggunakan fungsi tangga berujung rasional yang bernilai di himpunan padat D_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sketsa konstruksi padat terhitung di ∏_{t ∈ [0,1]} X_t (misal tiap X_t = {0,1} untuk kejernihan): ambil koleksi ℱ semua partisi hingga dari [0, 1] ke dalam interval dengan ujung rasional (p_0 = 0 &lt; p_1 &lt; ⋯ &lt; p_k = 1, p_j ∈ ℚ). Untuk setiap partisi dan setiap penugasan nilai b_j ∈ {0, 1} pada interval ke-j, bentuk fungsi tangga f(t) = b_j. Kumpulan semua fungsi tangga ini terhitung dan memotong setiap himpunan silinder terbuka dasar di mana hingga banyaknya koordinat t_1, …, t_m ditentukan!</p>
  <h4>Contoh &amp; latihan</h4><p>Produk {0, 1}^ℝ memiliki 𝔠 koordinat namun tetap separable (oleh HMP), walaupun tidak C₁ dan tidak C₂! Sebaliknya, {0, 1}^{𝒫(ℝ)} memiliki 2^𝔠 koordinat dan bersifat kompak Hausdorff dengan |X| = 2^{2^𝔠} &gt; 2^𝔠 sehingga gagal separable. Latihan: buktikan bahwa produk hingga X × Y dari dua ruang separable adalah separable dengan D_X × D_Y.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian versi kardinal penuh (d(∏ X_i) ≤ κ untuk |I| ≤ 2^κ) cukup disebutkan sebagai perluasan di Engelking (1989) §2.3.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus yang sangat kontras dengan perilaku C₁ pada produk tak terhitung (Bab 2E). Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa produk tak terhitung ruang separable tidak pernah bisa separable; faktanya ia masih separable hingga 𝔠 faktor!</p>
  </details>
  <details>
  <summary><h3>E. Aplikasi separabilitas pada ruang fungsi dan komputasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 5E adalah Aplikasi separabilitas pada ruang fungsi dan komputasi dalam kerangka ruang terhitung-terpisahkan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan separabilitas dengan representasi numerik kontinu oleh objek diskrit terhitung.</p>
  <h4>Poin bahasan</h4><p>Dua fungsi kontinu f, g: X → Y (dengan Y Hausdorff) yang sama pada himpunan padat D harus identik pada seluruh X. Sehingga pada ruang separable, setiap fungsi kontinu ditentukan sepenuhnya oleh nilainya pada paling banyak ℵ₀ titik!</p>
  <h4>Definisi &amp; notasi</h4><p>Ekualizer E = {x ∈ X : f(x) = g(x)} bersifat tertutup di X apabila Y adalah Hausdorff.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ketunggalan: karena Y Hausdorff dan f, g kontinu, himpunan E tertutup. Bila D ⊆ E dan cl(D) = X, maka X = cl(D) ⊆ cl(E) = E, sehingga f = g di semua X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, setiap fungsi kontinu f: ℝ → ℝ ditentukan oleh pembatasannya f|_ℚ; ini menjelaskan mengapa jumlah fungsi kontinu ℝ → ℝ tidak lebih dari |ℝ^ℚ| = 𝔠^{ℵ₀} = 𝔠 (jauh lebih kecil dari 2^𝔠). Latihan: gunakan fakta ini untuk menghitung batas atas jumlah fungsi kontinu dari ℝ_ℓ² ke ℝ.</p>
  <h4>Batas Cakupan</h4><p>Topologi kompak-terbuka pada ruang fungsi C(X, Y) dibahas di cabang Topologi lanjut, tidak di buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberi motivasi terapan yang kuat bagi konsep himpunan padat terhitung di luar topologi murni. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Melupakan syarat Y Hausdorff saat menyatakan bahwa f|_D = g|_D ⇒ f = g.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Ruang Lindelöf</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan sifat Lindelöf sebagai perumuman terhitung dari kekompakan, sifat herediter tertutup, stabilitas terhadap gabungan terhitung dan peta kontinu, serta masalah terkenal produk dua ruang Lindelöf. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Definisi ruang Lindelöf dan perbandingan dengan kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6A adalah Definisi ruang Lindelöf dan perbandingan dengan kekompakan dalam kerangka ruang lindelöf. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan sifat Lindelöf melalui liputan terbuka dan padanan dualnya menggunakan keluarga himpunan tertutup.</p>
  <h4>Poin bahasan</h4><p>Definisi liputan terbuka → subliputan terhitung. Ekuivalensi sifat irisan terhitung (Countable Intersection Property, CIP): setiap keluarga tertutup dengan setiap irisan terhitung tak kosong memiliki irisan total tak kosong. Implikasi kompak ⇒ Lindelöf dan σ-kompak ⇒ Lindelöf.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang X disebut Lindelöf bila ∀𝒰 ⊆ τ dengan ⋃𝒰 = X, ∃𝒰₀ ⊆ 𝒰 terhitung sehingga ⋃𝒰₀ = X. Ruang σ-kompak bila X = ⋃_{n=1}^∞ K_n dengan K_n kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti σ-kompak ⇒ Lindelöf: misal 𝒰 liputan terbuka X = ⋃ K_n. Untuk tiap n, 𝒰 juga meliput K_n yang kompak sehingga punya subliputan hingga 𝒰_n. Gabungan 𝒰₀ = ⋃_{n=1}^∞ 𝒰_n adalah subliputan terhitung bagi X.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ℝⁿ bersifat σ-kompak (gabungan bola tertutup B[0, n]) sehingga otomatis Lindelöf. Sebaliknya, ℝ_ℓ adalah ruang Lindelöf yang tidak σ-kompak karena setiap himpunan kompak di ℝ_ℓ berinterior kosong sehingga ℝ_ℓ tidak dapat ditulis sebagai gabungan terhitung himpunan kompak (Steen &amp; Seebach No. 51). Latihan: buktikan ekuivalensi sifat Lindelöf dengan sifat perpotongan terhitung untuk keluarga himpunan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Teori ruang σ-kompak lokal dan kompaktifikasi satu titik tidak dikembangkan penuh di sini.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis stabilitas (6B–6D) dan interaksi dengan kekompakan (Bab 9). Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang σ-kompak dan ruang Lindelöf adalah sama; contoh tandingan klasik adalah ℝ_ℓ (Lindelöf, tidak σ-kompak) dan ruang bilangan irasional ℝ \ ℚ (C₂ jadi Lindelöf, tidak σ-kompak).</p>
  </details>
  <details>
  <summary><h3>B. Sifat herediter tertutup dan gabungan terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6B adalah Sifat herediter tertutup dan gabungan terhitung dalam kerangka ruang lindelöf. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap subruang tertutup dari ruang Lindelöf bersifat Lindelöf serta gabungan terhitung ruang Lindelöf tetap Lindelöf.</p>
  <h4>Poin bahasan</h4><p>Bukti F tertutup di Lindelöf X ⇒ F Lindelöf (tambahkan X \ F ke liputan). Bukti gabungan terhitung X = ⋃_{n=1}^∞ A_n dengan tiap A_n Lindelöf ⇒ X Lindelöf. Peringatan: subruang terbuka tidak selalu Lindelöf.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 𝒰 liputan terbuka F dalam topologi subruang, tulis U = V_U ∩ F dengan V_U ∈ τ; liputan X adalah {V_U} ∪ {X \ F}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti F tertutup: bentuk liputan terbuka 𝒱 = {V_U : U ∈ 𝒰} ∪ {X \ F} dari X. Karena X Lindelöf, ada subliputan terhitung 𝒱₀ ⊆ 𝒱. Himpunan X \ F tidak memuat titik F, sehingga {V_U ∩ F : V_U ∈ 𝒱₀ \ {X \ F}} adalah subliputan terhitung dari 𝒰 bagi F.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh subruang terbuka non-Lindelöf dari ruang Lindelöf: ruang ordinal [0, ω₁] adalah kompak (sehingga Lindelöf), sedangkan subruang terbukanya [0, ω₁) tidak Lindelöf karena liputan {[0, α) : α &lt; ω₁} tidak memiliki subliputan terhitung (supremum himpunan terhitung ordinal terhitung masih terhitung!). Latihan: buktikan bahwa jika X Lindelöf dan setiap subruang terbukanya Lindelöf, maka seluruh subruang X Lindelöf (hereditarily Lindelöf).</p>
  <h4>Batas Cakupan</h4><p>Ruang hereditarily Lindelöf secara lanjut diulas dalam Engelking (1989) §3.8.</p>
  <h4>Keterkaitan</h4><p>Menjadi kontras langsung terhadap sifat separable yang justru herediter terbuka tetapi gagal herediter tertutup (Bab 5C). Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa subruang terbuka selalu mewarisi sifat Lindelöf.</p>
  </details>
  <details>
  <summary><h3>C. Bukti bahwa garis Sorgenfrey ℝ_ℓ adalah Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6C adalah Bukti bahwa garis Sorgenfrey ℝ_ℓ adalah Lindelöf dalam kerangka ruang lindelöf. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan pembuktian lengkap dan hati-hati bahwa garis Sorgenfrey ℝ_ℓ bersifat Lindelöf meskipun tidak C₂.</p>
  <h4>Poin bahasan</h4><p>Ide pembuktian (Willard §16 / Steen &amp; Seebach No. 51): liputan oleh interval [a, b). Interior Euklides U₀ = ⋃ (a, b) bersifat Lindelöf karena ℝ_std adalah C₂. Sisa titik S = ℝ \ U₀ paling banyak terhitung karena tiap titik s ∈ S adalah ujung kiri interval (a_s, b_s) yang saling asing.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi Euklides τ_std ⊆ τ_ℓ. Untuk setiap himpunan basis [a, b), bagian dalamnya di τ_std adalah (a, b).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) perhalus sembarang liputan terbuka 𝒰 ke dalam basis {[a_i, b_i) : i ∈ I}; (2) bentuk W = ⋃_{i ∈ I} (a_i, b_i) yang terbuka di ℝ_std; (3) karena ℝ_std adalah C₂ (jadi hereditarily Lindelöf), pilih subkeluarga terhitung I₀ ⊆ I sehingga W = ⋃_{i ∈ I₀} (a_i, b_i); (4) periksa himpunan sisa S = ℝ \ W: untuk tiap s ∈ S, ada i_s ∈ I dengan s ∈ [a_{i_s}, b_{i_s}); karena s ∉ (a_{i_s}, b_{i_s}), wajib s = a_{i_s}; (5) maka untuk s ≠ t di S, interval terbuka (s, b_{i_s}) dan (t, b_{i_t}) saling asing (sebab jika t ∈ (s, b_{i_s}) maka t ∈ W, kontradiksi); (6) karena tiap interval terbuka memuat satu bilangan rasional berbeda, S paling banyak terhitung; (7) gabungan I₀ ∪ {i_s : s ∈ S} menghasilkan subliputan terhitung!</p>
  <h4>Contoh &amp; latihan</h4><p>Latihan: modifikasi argumen di atas untuk membuktikan bahwa ruang ℝ_ℓ memiliki setiap subruang yang juga Lindelöf (hereditarily Lindelöf), namun perhatikan mengapa argumen tidak lagi berhasil di ℝ_ℓ².</p>
  <h4>Batas Cakupan</h4><p>Pembuktian versi ruang produk tidak berlaku; hal tersebut menjadi pokok bahasan 6D.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman tentang ℝ_ℓ yang telah dimulai di Bab 2 dan Bab 4. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap S = ℝ \ W otomatis berhingga atau kosong tanpa membuktikan saling asingnya interval (s, b_{i_s}).</p>
  </details>
  <details>
  <summary><h3>D. Produk ruang Lindelöf: sukses dan kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6D adalah Produk ruang Lindelöf: sukses dan kegagalan dalam kerangka ruang lindelöf. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan produk yang melestarikan sifat Lindelöf (Lindelöf × kompak) dari produk dua ruang Lindelöf yang gagal (ℝ_ℓ × ℝ_ℓ).</p>
  <h4>Poin bahasan</h4><p>Teorema: jika X Lindelöf dan K kompak, maka X × K Lindelöf (perumuman Tube Lemma untuk liputan terhitung). Contoh gagal klasik: ℝ_ℓ × ℝ_ℓ tidak Lindelöf akibat anti-diagonal tertutup diskrit L = {(x, -x)}.</p>
  <h4>Definisi &amp; notasi</h4><p>Tube Lemma: jika N ⊆ X × K terbuka dan memuat {x} × K dengan K kompak, maka ∃U ∈ τ_X dengan x ∈ U sehingga U × K ⊆ N.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti X × K Lindelöf: misal 𝒰 liputan terbuka X × K. Untuk tiap x ∈ X, karena {x} × K kompak, pilih subkeluarga hingga 𝒰_x ⊆ 𝒰 yang meliput {x} × K. Definisikan W_x = ⋃ 𝒰_x; oleh Tube Lemma ada terbuka V_x memuat x dengan V_x × K ⊆ W_x. Liputan {V_x : x ∈ X} dari X memiliki subliputan terhitung {V_{x_n} : n ∈ ℕ}. Maka ⋃_{n=1}^∞ 𝒰_{x_n} adalah subliputan terhitung dari 𝒰 untuk X × K.</p>
  <h4>Contoh &amp; latihan</h4><p>Produk ℝ_ℓ × [0, 1] bersifat Lindelöf (karena [0, 1] kompak), sedangkan ℝ_ℓ × ℝ_ℓ tidak Lindelöf. Latihan: buktikan bahwa pada produk ℝ_ℓ × ℝ_ℓ, himpunan L = {(x, -x) : x ∈ ℝ} tertutup dan tidak memiliki subliputan terhitung.</p>
  <h4>Batas Cakupan</h4><p>Kriteria umum tentang ruang P-spaces (di mana produk dengan Lindelöf tetap Lindelöf) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menegaskan bahwa pada tabel stabilitas (Bab 11), kolom 'Produk hingga' untuk Lindelöf bernilai 'Tidak'. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa karena sifat kompak tertutup terhadap produk sembarang (Tychonoff), maka sifat Lindelöf setidaknya tertutup terhadap produk dua ruang.</p>
  </details>
  <details>
  <summary><h3>E. Citra kontinu dan peta sempurna</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 6E adalah Citra kontinu dan peta sempurna dalam kerangka ruang lindelöf. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kelestarian sifat Lindelöf di bawah peta kontinu surjektif serta sifat baliknya di bawah peta sempurna (perfect map).</p>
  <h4>Poin bahasan</h4><p>Sifat Lindelöf lestari oleh peta kontinu surjektif f: X → Y. Jika f: X → Y adalah peta tertutup surjektif dengan setiap serat f⁻¹(y) kompak (peta sempurna), maka Y Lindelöf ⇒ X Lindelöf.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta sempurna (perfect map): kontinu, surjektif, tertutup, dan ∀y ∈ Y, serat f⁻¹(y) kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti Y Lindelöf ⇒ X Lindelöf untuk peta sempurna f: misal 𝒰 liputan terbuka X. Untuk tiap y ∈ Y, serat f⁻¹(y) kompak sehingga terliput oleh subkeluarga hingga 𝒰_y ⊆ 𝒰. Tulis W_y = ⋃ 𝒰_y; karena f tertutup, V_y = Y \ f(X \ W_y) terbuka memuat y dengan f⁻¹(V_y) ⊆ W_y. Liputan {V_y} punya subliputan terhitung {V_{y_n}}, sehingga ⋃ 𝒰_{y_n} adalah subliputan terhitung dari 𝒰 untuk X.</p>
  <h4>Contoh &amp; latihan</h4><p>Proyeksi π₁: X × K → X (dengan K kompak) adalah peta sempurna (oleh Tube Lemma); hal ini memberikan bukti alternatif yang sangat singkat bahwa X Lindelöf ⇒ X × K Lindelöf. Latihan: tunjukkan bahwa proyeksi π₁: ℝ × ℝ → ℝ bukan peta tertutup dan tidak memiliki serat kompak.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian versi peta quasi-perfect (serat Lindelöf) tidak dijamin umum dan berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat Lindelöf dengan sifat kompak di Bab 9 dan tabel stabilitas Bab 11. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap peta kontinu tertutup surjektif melestarikan invers Lindelöf tanpa syarat serat kompak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Contoh ruang dengan aksioma terpenuhi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun ruang-ruang baku yang memenuhi satu atau lebih aksioma keterbilangan sekaligus, lengkap dengan konstruksi eksplisit basis terhitung atau himpunan padat terhitungnya. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Ruang Euklides ℝⁿ, ruang rasional ℚ, dan irasional ℝ \ ℚ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7A adalah Ruang Euklides ℝⁿ, ruang rasional ℚ, dan irasional ℝ \ ℚ dalam kerangka contoh ruang dengan aksioma terpenuhi. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi seluruh keempat sifat (C₁, C₂, separable, Lindelöf) pada subruang-subruang standar ℝⁿ.</p>
  <h4>Poin bahasan</h4><p>Konstruksi eksplisit basis bola atau kotak terbuka berujung rasional di ℝⁿ. Sifat herediter C₂ menurunkan seluruh sifat tersebut ke ℚ, ℝ \ ℚ, bola Sⁿ, dan himpunan Cantor C.</p>
  <h4>Definisi &amp; notasi</h4><p>Kotak rasional di ℝⁿ: ∏_{i=1}^n (p_i, q_i) dengan p_i, q_i ∈ ℚ, p_i &lt; q_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ℚ dan ℝ \ ℚ adalah C₂: ambil basis terhitung ℬ = {(p, q) : p, q ∈ ℚ, p &lt; q} pada ℝ_std; pembatasan ℬ_ℚ = {(p, q) ∩ ℚ} dan ℬ_{ℝ\ℚ} = {(p, q) ∩ (ℝ\ℚ)} langsung berupa basis terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan Cantor C tertutup dan termuat di [0, 1] sehingga kompak, C₂, separable, dan Lindelöf. Latihan: buktikan bahwa ruang irasional ℝ \ ℚ tidak σ-kompak meskipun C₂ (petunjuk: gunakan Teorema Kategori Baire).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang konstruksi ukuran Lebesgue himpunan Cantor yang menjadi milik analisis real.</p>
  <h4>Keterkaitan</h4><p>Memberi referensi dasar bagi seluruh contoh pembanding di Bab 8. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ℚ tidak C₂ atau tidak Lindelöf karena ia tidak kompak secara lokal.</p>
  </details>
  <details>
  <summary><h3>B. Ruang barisan ℓ^p (1 ≤ p &lt; ∞) dan ruang c₀</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7B adalah Ruang barisan ℓ^p (1 ≤ p &lt; ∞) dan ruang c₀ dalam kerangka contoh ruang dengan aksioma terpenuhi. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan separabilitas (sekaligus C₂, C₁, Lindelöf) pada ruang barisan Banach standar dengan p berhingga serta ruang c₀.</p>
  <h4>Poin bahasan</h4><p>Konstruksi himpunan padat terhitung D berupa barisan berentri rasional yang bernilai nol setelah indeks tertentu. Kontras dengan ℓ^∞ yang gagal separable.</p>
  <h4>Definisi &amp; notasi</h4><p>‖x‖_p = (∑_{n=1}^∞ |x_n|^p)^{1/p}; c₀ = {(x_n) : x_n → 0} dengan ‖x‖_∞ = sup_n |x_n|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti kepadatan D di ℓ^p (1 ≤ p &lt; ∞): diberikan x = (x_n) ∈ ℓ^p dan ε &gt; 0, karena ∑ |x_n|^p konvergen, pilih N sehingga ∑_{n=N+1}^∞ |x_n|^p &lt; (ε/2)^p. Untuk setiap 1 ≤ n ≤ N, pilih q_n ∈ ℚ sehingga |x_n - q_n| &lt; ε / (2 N^{1/p}). Tetapkan q_n = 0 untuk n &gt; N. Maka q ∈ D dan ‖x - q‖_p &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan D terhitung karena D = ⋃_{N=1}^∞ (ℚ^N × {0}^∞). Karena ℓ^p ruang metrik, separabilitas langsung mengimplikasikan C₂ dan Lindelöf. Latihan: adaptasikan argumen di atas untuk membuktikan c₀ separable dengan norm supremum.</p>
  <h4>Batas Cakupan</h4><p>Hanya memverifikasi sifat keterbilangan topologis; kelengkapan Banach dan ruang dual berada di cabang Analisis Fungsional.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ekuivalensi metrik di Bab 4C dengan contoh nyata berdimensi tak hingga. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai D yang sama untuk membuktikan ℓ^∞ separable; hal itu gagal pada barisan konstan (1, 1, 1, …) karena jaraknya selalu 1 dari setiap anggota D.</p>
  </details>
  <details>
  <summary><h3>C. Ruang fungsional C([0, 1]) dan kubus Hilbert [0, 1]^ℕ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7C adalah Ruang fungsional C([0, 1]) dan kubus Hilbert [0, 1]^ℕ dalam kerangka contoh ruang dengan aksioma terpenuhi. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keempat sifat keterbilangan pada dua ruang berdimensi tak hingga terpenting dalam topologi dan analisis.</p>
  <h4>Poin bahasan</h4><p>Pada C([0, 1]), polinomial berkoefisien rasional padat (Weierstrass). Pada kubus Hilbert [0, 1]^ℕ, topologi produk sama dengan topologi metrik d(x, y) = ∑ 2^{-n} |x_n - y_n| dan memenuhi C₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Kubus Hilbert Q = ∏_{n=1}^∞ [0, 1]; polinomial ℚ[x] = {∑_{k=0}^m q_k x^k : q_k ∈ ℚ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ℚ[x] padat di C([0, 1]): diberikan f ∈ C([0,1]) dan ε &gt; 0, oleh Weierstrass ada polinomial real P(x) = ∑_{k=0}^m a_k x^k dengan ‖f - P‖_∞ &lt; ε/2. Pilih q_k ∈ ℚ dengan |a_k - q_k| &lt; ε / (2(m+1)). Karena 0 ≤ x ≤ 1, |P(x) - Q(x)| ≤ ∑ |a_k - q_k| &lt; ε/2, sehingga ‖f - Q‖_∞ &lt; ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena Q = [0, 1]^ℕ adalah produk terhitung ruang C₂, ia juga C₂ (Bab 3D) dan kompak (Tychonoff). Latihan: tuliskan satu basis terhitung eksplisit bagi kubus Hilbert dengan interval terbuka rasional pada berhingga koordinat.</p>
  <h4>Batas Cakupan</h4><p>Pembenaman ruang metrik separable ke dalam Q dibahas pada Bab 17 sebagai aplikasi Teorema Metrisasi Urysohn.</p>
  <h4>Keterkaitan</h4><p>Menjadi target utama pembenaman untuk seluruh ruang regular T₁ C₂. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa topologi kotak (box topology) pada [0, 1]^ℕ juga C₂; topologi kotak bahkan gagal C₁.</p>
  </details>
  <details>
  <summary><h3>D. Ruang diskrit terhitung ℕ dan ruang kofinit (ℝ, τ_cf)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7D adalah Ruang diskrit terhitung ℕ dan ruang kofinit (ℝ, τ_cf) dalam kerangka contoh ruang dengan aksioma terpenuhi. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dua ruang yang kontras sifat separasinya (Hausdorff vs non-Hausdorff) namun tetap memenuhi syarat keterbilangan tertentu.</p>
  <h4>Poin bahasan</h4><p>Ruang (ℕ, τ_d) memenuhi keempat sifat (C₁, C₂, separable, Lindelöf). Ruang kofinit (ℝ, τ_cf) bersifat kompak (sehingga Lindelöf) dan separable (setiap himpunan tak hingga padat!), tetapi gagal C₁ dan C₂.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_cf = {∅} ∪ {U ⊆ ℝ : ℝ \ U berhingga}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji (ℝ, τ_cf): (1) separable: ℕ ⊆ ℝ terhitung dan setiap U ∈ τ_cf \ {∅} hanya meninggalkan berhingga titik, jadi U ∩ ℕ ≠ ∅; (2) Lindelöf: bahkan kompak; (3) gagal C₁: andaikan {U_n} basis lokal terhitung di 0; himpunan F = ⋃ (ℝ \ U_n) terhitung, jadi ada x ≠ 0 dengan x ∉ F; persekitaran V = ℝ \ {x} tidak memuat satupun U_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (ℝ, τ_cf) memperlihatkan secara tajam bahwa kombinasi 'kompak + separable' belum cukup menjamin C₁ ataupun C₂. Latihan: tentukan nilai keempat sifat untuk ruang kofinit pada himpunan terhitung (ℕ, τ_cf).</p>
  <h4>Batas Cakupan</h4><p>Sifat separasi T₁ non-T₂ dari τ_cf dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 7 dengan daftar kegagalan pada Bab 8. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ruang kompak + separable pasti memiliki basis lokal terhitung.</p>
  </details>
  <details>
  <summary><h3>E. Manifold topologi dan kompleks CW terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 7E adalah Manifold topologi dan kompleks CW terhitung dalam kerangka contoh ruang dengan aksioma terpenuhi. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan contoh geometris ruang yang memenuhi C₁, C₂, separable, dan Lindelöf melalui liputan terhitung peta koordinat.</p>
  <h4>Poin bahasan</h4><p>Manifold topologi terhubung atau dengan paling banyak terhitung komponen: bola Sⁿ, torus Tⁿ, bidang proyektif ℝPⁿ, serta graf terhubung terhitung (setiap simpul berderajat paling banyak terhitung).</p>
  <h4>Definisi &amp; notasi</h4><p>Atlas terhitung {(U_n, φ_n) : n ∈ ℕ} dengan φ_n: U_n → V_n ⊆ ℝⁿ homeomorfisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti atlas terhitung ⇒ C₂: tiap V_n ⊆ ℝⁿ memiliki basis terhitung ℬ_n. Maka ℬ = {φ_n⁻¹(B) : n ∈ ℕ, B ∈ ℬ_n} adalah gabungan terhitung dari keluarga terhitung sehingga menjadi basis terhitung bagi manifold M.</p>
  <h4>Contoh &amp; latihan</h4><p>Torus T² = S¹ × S¹ adalah produk hingga ruang C₂ sekaligus kompak. Latihan: buktikan bahwa setiap ruang graf dengan ℵ₀ simpul dan maksimal ℵ₀ sisi (dengan topologi metrik lintasan) bersifat C₂.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi permukaan dan teori homologi manifold dibahas pada cabang Topologi Aljabar/Geometri.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kegunaan langsung aksioma keterbilangan pada cabang geometri modern. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa setiap ruang lokal Euklides otomatis memiliki atlas terhitung tanpa mensyaratkan C₂ atau parakompak terhubung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Contoh ruang yang gagal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun katalog terverifikasi ruang-ruang yang gagal memenuhi satu atau lebih aksioma keterbilangan (diskrit tak terhitung, koterhitung, Sorgenfrey, bidang Moore, ordinal [0, ω₁), dan kuosien ℝ/ℤ). Rujukan utama bab: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <details>
  <summary><h3>A. Ruang diskrit tak terhitung dan topologi koterhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8A adalah Ruang diskrit tak terhitung dan topologi koterhitung dalam kerangka contoh ruang yang gagal. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kegagalan menyeluruh pada (ℝ, τ_d) dengan kegagalan C₁–C₂–separable pada (ℝ, τ_cc).</p>
  <h4>Poin bahasan</h4><p>Pada (ℝ, τ_d): C₁ ya, C₂ tidak, separable tidak, Lindelöf tidak. Pada (ℝ, τ_cc): C₁ tidak, C₂ tidak, separable tidak, Lindelöf ya (bahkan ccc ya!).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_cc = {∅} ∪ {U ⊆ ℝ : ℝ \ U terhitung}. Steen &amp; Seebach No. 3 (diskrit) dan No. 20 (koterhitung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti (ℝ, τ_cc) gagal C₁: misal {U_n} keluarga terhitung persekitaran 0. Karena tiap ℝ \ U_n terhitung, gabungannya F = ⋃ (ℝ \ U_n) juga terhitung sehingga ⋂ U_n = ℝ \ F tak terhitung. Pilih x ∈ (⋂ U_n) \ {0}. Persekitaran terbuka V = ℝ \ {x} memuat 0 tetapi tidak memuat satupun U_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Uniknya (ℝ, τ_cc) memenuhi ccc (setiap dua terbuka tak kosong berpotongan karena gabungan komplemennya masih terhitung) dan Lindelöf, tetapi gagal separable! Latihan: tunjukkan bahwa pada (ℝ, τ_cc), setiap barisan konvergen harus akhirnya konstan (eventually constant).</p>
  <h4>Batas Cakupan</h4><p>Detail sejarah konstruksi topologi koterhitung tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan dengan (ℝ, τ_cf) pada Bab 7D. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang yang memenuhi ccc pasti separable.</p>
  </details>
  <details>
  <summary><h3>B. Garis Sorgenfrey ℝ_ℓ dan bidang Sorgenfrey ℝ_ℓ²</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8B adalah Garis Sorgenfrey ℝ_ℓ dan bidang Sorgenfrey ℝ_ℓ² dalam kerangka contoh ruang yang gagal. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan perbedaan tajam antara ℝ_ℓ (Lindelöf) dan kuadratnya ℝ_ℓ² (tidak Lindelöf) meskipun keduanya C₁ dan separable.</p>
  <h4>Poin bahasan</h4><p>ℝ_ℓ: C₁ ya, separable ya, Lindelöf ya, C₂ tidak. ℝ_ℓ²: C₁ ya, separable ya, Lindelöf tidak, C₂ tidak. (Steen &amp; Seebach No. 51 dan No. 84.)</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-diagonal L = {(x, -x) : x ∈ ℝ} di ℝ_ℓ² memiliki ukuran 𝔠, tertutup, dan diskrit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kegagalan Lindelöf ℝ_ℓ²: bentuk liputan terbuka 𝒰 = {ℝ_ℓ² \ L} ∪ {[x, x+1) × [-x, -x+1) : x ∈ ℝ}. Setiap elemen liputan memuat paling banyak satu titik dari L; karena |L| = 𝔠, tidak ada subliputan terhitung yang dapat menutupi seluruh L.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun gagal C₂ dan Lindelöf, ℝ_ℓ² tetap C₁ (basis lokal [x, x+1/n) × [y, y+1/n)) dan separable (ℚ² padat). Latihan: buktikan bahwa pada ℝ_ℓ², setiap terbuka [a, b) × [c, d) memuat titik dari ℚ².</p>
  <h4>Batas Cakupan</h4><p>Sifat normalitas ℝ_ℓ² (gagal normal) sudah dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh tandingan utama pada diagram Bab 4E dan Bab 6D. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <h4>Kesalahan umum</h4><p>Menganggap karena ℚ² padat di ℝ_ℓ², maka ℝ_ℓ² juga memiliki sifat Lindelöf atau C₂.</p>
  </details>
  <details>
  <summary><h3>C. Bidang Moore (Niemytzki) Γ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8C adalah Bidang Moore (Niemytzki) Γ dalam kerangka contoh ruang yang gagal. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bidang setengah atas tertutup dengan basis cakram bersinggungan pada sumbu-x sebagai contoh C₁, separable, Tychonoff, tetapi non-Lindelöf dan non-C₂.</p>
  <h4>Poin bahasan</h4><p>Konstruksi basis: cakram terbuka di y lebih dari 0; untuk (x, 0), {(x, 0)} ∪ D_r(x, r) di mana D_r(x, r) cakram terbuka berpusat di (x, r) berjari-jari r. (Steen &amp; Seebach No. 82.)</p>
  <h4>Definisi &amp; notasi</h4><p>Γ = {(x, y) ∈ ℝ² : y ≥ 0}; L = {(x, 0) : x ∈ ℝ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi sifat keterbilangan: (1) C₁: ambil r = 1/n; (2) separable: himpunan padat terhitung D = {(p, q) ∈ ℚ² : q &gt; 0}; (3) gagal Lindelöf dan C₂: sumbu-x L tertutup dan diskrit (setiap persekitaran cakram singgung di (x, 0) memotong L hanya di {(x, 0)}) berukuran 𝔠.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan kesamaan pola antara bidang Moore dan bidang Sorgenfrey: keduanya memiliki subhimpunan tertutup diskrit berukuran 𝔠 yang menghancurkan sifat Lindelöf dan C₂. Latihan: buktikan bahwa untuk setiap titik (x, 0) dan r &gt; 0, cakram terbuka D_r(x, r) memuat titik rasional (p, q) dengan q &gt; 0.</p>
  <h4>Batas Cakupan</h4><p>Bukti non-normalitas Γ menggunakan lemma kardinalitas Jones (Buku 15); di sini difokuskan pada sifat keterbilangan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat daftar contoh tandingan untuk separable ⇏ C₂ dan separable ⇏ Lindelöf. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa sumbu-x pada bidang Moore tidak tertutup karena titik-titiknya dapat didekati dari atas.</p>
  </details>
  <details>
  <summary><h3>D. Ruang ordinal [0, ω₁) dan [0, ω₁]</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8D adalah Ruang ordinal [0, ω₁) dan [0, ω₁] dalam kerangka contoh ruang yang gagal. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah kegagalan C₁ pada ω₁ di [0, ω₁] serta kegagalan Lindelöf, separable, dan C₂ pada kedua ruang ordinal tak terhitung pertama.</p>
  <h4>Poin bahasan</h4><p>Pada [0, ω₁): C₁ ya, separable tidak, Lindelöf tidak, C₂ tidak. Pada [0, ω₁]: C₁ tidak (gagal di titik ω₁), kompak ya (sehingga Lindelöf ya), separable tidak, C₂ tidak. (Steen &amp; Seebach No. 42 dan No. 43.)</p>
  <h4>Definisi &amp; notasi</h4><p>ω₁ adalah ordinal tak terhitung pertama; ∀α &lt; ω₁, himpunan [0, α] terhitung. Setiap himpunan terhitung A ⊆ [0, ω₁) memiliki supremum sup(A) &lt; ω₁.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti gagal C₁ di ω₁ ∈ [0, ω₁]: misal {(α_n, ω₁] : n ∈ ℕ} basis lokal terhitung di ω₁. Tetapkan β = sup{α_n : n ∈ ℕ}. Karena setiap α_n &lt; ω₁ dan himpunannya terhitung, maka β &lt; ω₁. Persekitaran terbuka (β, ω₁] memuat ω₁ tetapi tidak memuat satupun (α_n, ω₁] (atau tunggu: jika β = α_k maka sama; ambil β + 1 &lt; ω₁, maka (β + 1, ω₁] tidak memuat satupun (α_n, ω₁]!).</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua ruang ordinal gagal separable karena setiap himpunan terhitung D ⊆ [0, ω₁) terbatas di atas oleh γ = sup(D) &lt; ω₁, sehingga terbuka (γ, ω₁) tidak memotong D. Latihan: buktikan bahwa [0, ω₁) memenuhi C₁ di setiap titik α &lt; ω₁ (tinjau kasus α = 0, ordinal penerus, dan ordinal limit).</p>
  <h4>Batas Cakupan</h4><p>Aritmetik ordinal transfinite lengkap menjadi milik cabang Logika Matematika dan Teori Himpunan.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh sentral perbedaan kekompakan vs keterbilangan pertama dan kekompakan sekuensial pada Bab 9. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <h4>Kesalahan umum</h4><p>Menulis β = sup{α_n} lalu langsung mengklaim (β, ω₁] tidak memuat (α_n, ω₁], selalu ambil (β+1, ω₁] untuk menghindari kasus β = α_k!</p>
  </details>
  <details>
  <summary><h3>E. Topologi kotak ℝ^ω dan ruang kuosien ℝ/ℤ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 8E adalah Topologi kotak ℝ^ω dan ruang kuosien ℝ/ℤ dalam kerangka contoh ruang yang gagal. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dua contoh konstruksi aljabar/produk standar yang merusak sifat C₁ (dan otomatis merusak C₂).</p>
  <h4>Poin bahasan</h4><p>Topologi kotak ℝ^ω_box gagal C₁ (argumen diagonal Cantor!). Ruang kuosien ℝ/ℤ (seluruh ℤ diciutkan ke satu titik p) gagal C₁ di titik p (argumen diagonal pada persekitaran tiap bilangan bulat n ∈ ℤ).</p>
  <h4>Definisi &amp; notasi</h4><p>Di ℝ^ω_box, basis berupa ∏_{n=1}^∞ (a_n, b_n) tanpa syarat hampir semua faktor sama dengan ℝ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti ℝ/ℤ gagal C₁ di p = [ℤ]: andaikan {U_k : k ∈ ℕ} basis lokal terhitung di p. Maka q⁻¹(U_k) terbuka di ℝ dan memuat ℤ. Untuk tiap k ∈ ℕ, pilih ε_k &gt; 0 sehingga (k - ε_k, k + ε_k) ⊆ q⁻¹(U_k) (tanpa kehilangan keumuman ε_k &lt; 1/2). Definisikan W = ⋃_{k=1}^∞ (k - ε_k/2, k + ε_k/2) ∪ ⋃_{m ≤ 0} (m - 1/2, m + 1/2). Maka W terbuka, jenuh (memuat ℤ), sehingga q(W) terbuka memuat p. Namun untuk setiap k, titik k + 3ε_k/4 berada di q⁻¹(U_k) \ W sehingga U_k ⊈ q(W).</p>
  <h4>Contoh &amp; latihan</h4><p>Argumen diagonal serupa berlaku untuk membuktikan ℝ^ω_box gagal C₁ di titik 0 = (0, 0, …): bila {U_k} basis lokal, U_k memuat ∏_{n=1}^∞ (-ε_{k,n}, ε_{k,n}); bentuk W = ∏_{n=1}^∞ (-ε_{n,n}/2, ε_{n,n}/2) yang terbuka memuat 0 tetapi tidak memuat satupun U_k. Latihan: periksa apakah ℝ/ℤ tetap separable dan Lindelöf (petunjuk: ingat peta kuosien kontinu dan surjektif!).</p>
  <h4>Batas Cakupan</h4><p>Topologi hasil bagi lebih umum (CW-kompleks tak terhitung) hanya disinggung sebagai catatan.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan daftar kegagalan operasional yang dirangkum di Bab 11. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16; Munkres (2000) §30.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa karena ℝ C₂ dan ℤ tertutup terhitung, maka hasil baginya ℝ/ℤ juga otomatis C₂ atau metrisabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Interaksi dengan kekompakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji hubungan erat antara aksioma keterbilangan dengan berbagai versi kekompakan (kompak, kompak terhitung, kompak titik limit, dan kompak sekuensial) serta implikasinya terhadap metrisabilitas ruang kompak. Rujukan utama bab: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <details>
  <summary><h3>A. Kompak, kompak terhitung, dan titik limit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9A adalah Kompak, kompak terhitung, dan titik limit dalam kerangka interaksi dengan kekompakan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ketiga bentuk kekompakan dasar dan menunjukkan bagaimana aksioma Lindelöf mengikat kompak terhitung menjadi kompak penuh.</p>
  <h4>Poin bahasan</h4><p>Definisi: kompak (setiap liputan terbuka punya subliputan hingga); kompak terhitung (setiap liputan terbuka terhitung punya subliputan hingga); kompak titik limit (setiap himpunan tak hingga punya titik limit). Teorema: Lindelöf + kompak terhitung ⇒ kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>CC = countably compact; LP = limit point compact (Bolzano–Weierstrass). Hubungan umum: kompak ⇒ CC ⇒ LP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti Lindelöf + CC ⇒ kompak: diberikan liputan terbuka 𝒰 dari X, karena X Lindelöf ambil subliputan terhitung 𝒰₀ ⊆ 𝒰. Karena X kompak terhitung, 𝒰₀ punya subliputan hingga 𝒰_f ⊆ 𝒰₀ ⊆ 𝒰. Jadi X kompak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang C₂ (yang otomatis Lindelöf), sifat kompak dan kompak terhitung sepenuhnya ekuivalen! Latihan: buktikan bahwa [0, ω₁) bersifat kompak terhitung tetapi tidak kompak (sehingga tidak mungkin Lindelöf).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompak relatif atau kompak lemah di ruang Banach.</p>
  <h4>Keterkaitan</h4><p>Mendasari ekuivalensi kekompakan sekuensial pada 9B. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap ruang kompak terhitung pasti kompak tanpa syarat Lindelöf (gagal pada [0, ω₁)).</p>
  </details>
  <details>
  <summary><h3>B. Kekompakan sekuensial pada ruang C₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9B adalah Kekompakan sekuensial pada ruang C₁ dalam kerangka interaksi dengan kekompakan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa di ruang C₁, kompak terhitung ekuivalen dengan kompak sekuensial, sehingga kompak + C₁ ⇒ kompak sekuensial.</p>
  <h4>Poin bahasan</h4><p>Pada sembarang ruang topologi: kompak sekuensial ⇒ CC. Sebaliknya, pada ruang C₁: CC ⇒ kompak sekuensial (karena setiap titik akumulasi barisan dapat didekati oleh subbarisan melalui basis lokal bersarang!).</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang X kompak sekuensial bila setiap barisan (x_n) di X memiliki subbarisan (x_{n_k}) yang konvergen ke suatu titik x ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti CC + C₁ ⇒ kompak sekuensial: diberikan barisan (x_n), misal S = {x_n : n ∈ ℕ}. Jika S berhingga, ada satu nilai muncul tak hingga kali (subbarisan konstan). Jika S tak hingga, oleh LP (akibat CC) ada titik limit x ∈ X. Ambil basis lokal bersarang B₁ ⊇ B₂ ⊇ ⋯ di x. Setiap B_k memuat tak hingga banyak elemen S, sehingga dapat dipilih indeks n₁ &lt; n₂ &lt; ⋯ secara induktif dengan x_{n_k} ∈ B_k. Maka x_{n_k} → x.</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang ordinal [0, ω₁] adalah kompak dan kompak sekuensial (setiap barisan di [0, ω₁) memiliki titik limit di [0, ω₁) karena supremumnya &lt; ω₁!), meskipun ia tidak C₁! Sementara {0, 1}^{[0,1]} adalah kompak (Tychonoff) namun gagal kompak sekuensial. Latihan: buktikan langsung (tanpa memanggil Teorema 28.2 Munkres) bahwa kompak sekuensial ⇒ kompak terhitung.</p>
  <h4>Batas Cakupan</h4><p>Teorema kompak sekuensial ruang produk terhitung (diagonalisasi) diulas ringkas pada 9C.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 (barisan di C₁) dengan teori kekompakan. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa ruang kompak selalu kompak sekuensial; salah untuk produk tak terhitung seperti [0, 1]^ℝ.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Bolzano–Weierstrass dan produk terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9C adalah Teorema Bolzano–Weierstrass dan produk terhitung dalam kerangka interaksi dengan kekompakan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan ekuivalensi keempat jenis kekompakan pada ruang metrik serta proses diagonalisasi pada produk terhitung ruang kompak C₁.</p>
  <h4>Poin bahasan</h4><p>Pada ruang metrik: kompak ⇔ kompak terhitung ⇔ kompak titik limit ⇔ kompak sekuensial (Munkres §28). Produk terhitung dari ruang kompak sekuensial tetap kompak sekuensial melalui ekstraksi subbarisan diagonal.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks bersarang: (n^{(k)}_j)_{j=1}^∞ adalah subbarisan dari (n^{(k-1)}_j)_{j=1}^∞; barisan diagonal d_k = n^{(k)}_k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagonalisasi Cantor untuk produk terhitung X = ∏_{m=1}^∞ X_m: mulai dari barisan x^{(j)} = (x^{(j)}_m). Ekstrak subbarisan S₁ sehingga koordinat ke-1 konvergen; dari S₁ ekstrak S₂ sehingga koordinat ke-2 konvergen; lanjutkan induktif. Barisan diagonal d_k (elemen ke-k dari S_k) konvergen di semua koordinat m ∈ ℕ sehingga konvergen di topologi produk.</p>
  <h4>Contoh &amp; latihan</h4><p>Kubus Hilbert [0, 1]^ℕ bersifat kompak sekaligus kompak sekuensial (dan C₂!). Latihan: terapkan argumen diagonal pada barisan fungsi f_k(t) = sin(k t) di ruang produk [−1, 1]^ℚ untuk memperoleh subbarisan yang konvergen titik-demi-titik di ℚ.</p>
  <h4>Batas Cakupan</h4><p>Teorema Arzelà–Ascoli dan kekompakan pada topologi lemah* berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menyediakan teknik penting untuk pembuktian kekompakan di analisis fungsional. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa ekstraksi subbarisan berantai dapat dilanjutkan untuk tak terhitung banyak koordinat.</p>
  </details>
  <details>
  <summary><h3>D. Ruang kompak Hausdorff dan sifat C₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9D adalah Ruang kompak Hausdorff dan sifat C₂ dalam kerangka interaksi dengan kekompakan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa ruang kompak Hausdorff bersifat metrisabel jika dan hanya jika ia memenuhi C₂ (dan setiap ruang kompak metrik pasti C₂ dan separable).</p>
  <h4>Poin bahasan</h4><p>Jika (X, d) kompak metrik: untuk tiap n ∈ ℕ, liputan {B_d(x, 1/n) : x ∈ X} punya subliputan hingga berpusat di F_n; maka D = ⋃_{n=1}^∞ F_n terhitung dan padat ⇒ separable ⇒ C₂. Sebaliknya, kompak Hausdorff + C₂ ⇒ normal + T₁ + C₂ ⇒ metrisabel (Urysohn).</p>
  <h4>Definisi &amp; notasi</h4><p>Keterbatasan total (totally bounded): ∀ε &gt; 0, terdapat F_ε berhingga dengan X = ⋃_{x ∈ F_ε} B_d(x, ε).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kompak metrik ⇒ C₂: (1) setiap kompak metrik totally bounded; (2) ambil D = ⋃_{n=1}^∞ F_{1/n}; (3) D terhitung karena gabungan terhitung himpunan hingga; (4) untuk sembarang x ∈ X dan r &gt; 0, pilih 1/n &lt; r sehingga ada a ∈ F_{1/n} dengan d(x, a) &lt; 1/n &lt; r; (5) jadi D padat ⇒ separable ⇒ C₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Kubus {0, 1}^ℕ kompak Hausdorff dan C₂ ⇒ metrisabel. Ruang ordinal [0, ω₁] kompak Hausdorff namun gagal C₁ (jadi gagal C₂) ⇒ tidak metrisabel! Latihan: gunakan fakta ini untuk membuktikan bahwa tidak ada metrik yang membangkitkan topologi urutan pada [0, ω₁].</p>
  <h4>Batas Cakupan</h4><p>Bukti penuh metrisasi Urysohn berada di Buku 18 dan diringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan materi Bab 4C, Bab 9A, dan separasi Bab 10. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ruang kompak Hausdorff + separable (seperti βℕ atau [0, 1]^ℝ) otomatis C₂ dan metrisabel.</p>
  </details>
  <details>
  <summary><h3>E. Kompaktifikasi satu titik dan keterbilangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 9E adalah Kompaktifikasi satu titik dan keterbilangan dalam kerangka interaksi dengan kekompakan. Rujukan utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah kapan kompaktifikasi satu titik Alexandroff X* = X ∪ {∞} mewarisi sifat C₁ atau C₂ dari ruang Hausdorff lokal kompak X.</p>
  <h4>Poin bahasan</h4><p>Teorema: bila X lokal kompak Hausdorff, X* bersifat C₂ (equivalently metrisabel) ⇔ X bersifat C₂. Bukti arah (⇐): setiap titik x ∈ X punya basis lokal terhitung prapadat; X Lindelöf + lokal kompak ⇒ punya penumpukan kompak X = ⋃_{n=1}^∞ K_n dengan K_n ⊆ int(K_{n+1}); maka {X* \ K_n : n ∈ ℕ} adalah basis lokal terhitung di ∞.</p>
  <h4>Definisi &amp; notasi</h4><p>X* = X ∪ {∞}; U terbuka di X* bila U ∈ τ_X atau X* \ U adalah kompak dan tertutup di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstruksi exhaustion by compact sets (K_n): dari liputan terbuka prapadat {V_i} di X, karena X Lindelöf pilih subliputan terhitung {V_1, V_2, …}. Definisikan K₁ = cl(V₁); secara induktif karena K_n kompak, ia terliput oleh berhingga V_j sehingga ada m_n dengan K_n ⊆ ⋃_{j=1}^{m_n} V_j; tetapkan K_{n+1} = ⋃_{j=1}^{m_n} cl(V_j) (dengan memilih m_n ≥ n+1 agar ⋃ K_n = X).</p>
  <h4>Contoh &amp; latihan</h4><p>Kompaktifikasi satu titik dari ℝⁿ adalah bola Sⁿ yang C₂ dan metrisabel. Sebaliknya, kompaktifikasi satu titik dari ruang diskrit tak terhitung (ℝ, τ_d) bersifat kompak Hausdorff tetapi gagal C₁ di titik ∞ karena komplemen setiap persekitaran ∞ adalah himpunan berhingga, sehingga irisan terhitung persekitaran ∞ masih memiliki komplemen paling banyak terhitung. Latihan: buktikan secara rinci bahwa (ℝ, τ_d)* gagal C₁ di ∞.</p>
  <h4>Batas Cakupan</h4><p>Kompaktifikasi Stone–Čech βX dibahas sekilas sebagai contoh ruang kompak Hausdorff separable non-metrisabel.</p>
  <h4>Keterkaitan</h4><p>Menyatukan konsep lokal kompak, Lindelöf, dan C₂ pada konstruksi klasik topologi. Sumber utama: Munkres (2000) §30; Willard (2004) §16; Engelking (1989) §1.5 &amp; §3.8.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap kompaktifikasi satu titik dari ruang C₁ (seperti ruang diskrit tak terhitung) tetap C₁ di titik tak hingga ∞.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Interaksi dengan separasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teorema kunci yang menaikkan kelas separasi akibat syarat keterbilangan: regular + Lindelöf ⇒ normal, C₂ + regular ⇒ normal (sehingga T₃ + C₂ ⇒ T₄), dan batas penguatan pada ruang non-regular. Rujukan utama bab: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <details>
  <summary><h3>A. Teorema Regular + Lindelöf ⇒ Normal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10A adalah Teorema Regular + Lindelöf ⇒ Normal dalam kerangka interaksi dengan separasi. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan teorema fundamental Munkres §32 (Teorema 32.1) bahwa setiap ruang regular yang Lindelöf otomatis bersifat normal.</p>
  <h4>Poin bahasan</h4><p>Ide inti: diberikan dua himpunan tertutup saling asing A dan B, bangun dua liputan terbuka terhitung {U_n} bagi A dan {V_n} bagi B dengan cl(U_n) ∩ B = ∅ dan cl(V_n) ∩ A = ∅. Lakukan pemangkasan diagonal U'_n = U_n \ ⋃_{k=1}^n cl(V_k) dan V'_n = V_n \ ⋃_{k=1}^n cl(U_k).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi Munkres: regular berarti titik dan himpunan tertutup terpisah oleh terbuka saling asing; normal berarti dua himpunan tertutup saling asing terpisah oleh terbuka saling asing (belum wajib T₁).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah bukti: (1) untuk tiap a ∈ A, karena X regular dan a ∉ B, ada U_a terbuka memuat a dengan cl(U_a) ∩ B = ∅; (2) karena A tertutup di ruang Lindelöf, A Lindelöf sehingga {U_a} punya subliputan terhitung {U_n : n ∈ ℕ}; (3) simetris untuk B didapat {V_n : n ∈ ℕ} dengan cl(V_n) ∩ A = ∅; (4) bentuk U'_n = U_n \ ⋃_{k=1}^n cl(V_k) dan V'_n = V_n \ ⋃_{k=1}^n cl(U_k); (5) tetapkan U = ⋃ U'_n dan V = ⋃ V'_n; (6) periksa A ⊆ U, B ⊆ V, keduanya terbuka, dan U ∩ V = ∅ (karena jika x ∈ U'_m ∩ V'_n dengan m ≤ n, x ∈ U_m ⊆ cl(U_m) melanggar definisi V'_n).</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi langsung: garis Sorgenfrey ℝ_ℓ bersifat regular (karena setiap [a, b) adalah clopen!) dan Lindelöf (Bab 6C) ⇒ otomatis normal (dan karena T₁, maka T₄!). Latihan: periksa apakah bidang Sorgenfrey ℝ_ℓ² memenuhi hipotesis teorema ini (petunjuk: ℝ_ℓ² regular namun tidak Lindelöf).</p>
  <h4>Batas Cakupan</h4><p>Aksioma T₀–T₄ secara lengkap dibahas di Buku 15; bab ini hanya fokus pada lonjakan akibat Lindelöf/C₂.</p>
  <h4>Keterkaitan</h4><p>Mendasari pembuktian T₃ + C₂ ⇒ T₄ (10B) dan Teorema Metrisasi Urysohn (Bab 17). Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Menganggap {U_n} dan {V_n} saja sudah saling asing tanpa langkah pengurangan terhingga ⋃_{k=1}^n cl(V_k).</p>
  </details>
  <details>
  <summary><h3>B. Konsekuensi C₂ + regular ⇒ normal (dan T₃ + C₂ ⇒ T₄)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10B adalah Konsekuensi C₂ + regular ⇒ normal (dan T₃ + C₂ ⇒ T₄) dalam kerangka interaksi dengan separasi. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik akibat langsung dari 10A bahwa setiap ruang terhitung kedua yang regular pasti normal, dan bahkan T₄ bila T₁.</p>
  <h4>Poin bahasan</h4><p>Karena C₂ ⇒ Lindelöf (Bab 4A), maka C₂ + regular ⇒ Lindelöf + regular ⇒ normal. Akibatnya, untuk ruang C₂, tidak ada celah antara kelas T₃ dan T₄ (semua contoh T₃ non-T₄ harus gagal C₂!).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kelas C₂: T₃ ⇔ T₄; bahkan oleh Teorema Urysohn (Bab 17), T₃ + C₂ ⇔ separable metrisabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur penalaran cepat: untuk membuktikan ruang X bersifat T₄, cukup periksa (1) X adalah T₁, (2) setiap titik punya basis lokal berisi himpunan tertutup (ekuivalen regular), dan (3) X memiliki basis terhitung ℬ.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh T₃ non-T₄ seperti papan Moore Γ atau bidang Sorgenfrey ℝ_ℓ² wajib gagal C₂ dan gagal Lindelöf. Latihan: gunakan teorema ini untuk menunjukkan bahwa setiap ruang topologi dengan basis terhitung berisi himpunan clopen (zero-dimensional C₂) pasti normal.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian metrisabilitas dari T₃ + C₂ menggunakan Lemma Urysohn (Buku 16) dan dirangkum pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan erat rumpun Buku 15 (separasi), Buku 16 (Urysohn), dan Buku 17 (keterbilangan). Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa C₂ saja tanpa regular sudah cukup untuk menjamin T₂ atau normal (contoh tandingan: garis dua asal dan ruang Sierpiński).</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan tanpa regularitas: contoh C₂ yang tidak Hausdorff</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10C adalah Kegagalan tanpa regularitas: contoh C₂ yang tidak Hausdorff dalam kerangka interaksi dengan separasi. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa keterbilangan kedua yang paling kuat pun tidak memaksa separasi T₂ atau regularitas.</p>
  <h4>Poin bahasan</h4><p>Contoh 1: ruang Sierpiński S = {0, 1} (C₂, T₀, bukan T₁). Contoh 2: garis dua asal L (C₂, T₁, lokal Euklides 1D, bukan T₂). Contoh 3: topologi K pada ℝ (ℝ_K: C₂, T₂, namun bukan regular!).</p>
  <h4>Definisi &amp; notasi</h4><p>ℝ_K memiliki basis {(a, b) : a &lt; b} ∪ {(a, b) \ K : a &lt; b} dengan K = {1/n : n ∈ ℕ}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi ℝ_K adalah C₂ namun non-regular: (1) basis terhitung adalah {(p, q) : p, q ∈ ℚ} ∪ {(p, q) \ K : p, q ∈ ℚ}; (2) Hausdorff karena τ_std ⊆ τ_K; (3) non-regular karena 0 dan himpunan tertutup K tidak dapat dipisahkan oleh terbuka saling asing (setiap terbuka memuat 0 memuat (-ε, ε) \ K yang titik-titik akhirnya bersinggungan dengan persekitaran 1/n ∈ K).</p>
  <h4>Contoh &amp; latihan</h4><p>Garis dua asal juga C₂ karena memiliki basis terhitung dari interval rasional standar ditambah {(−1/n, 0) ∪ {0_i} ∪ (0, 1/n)} untuk i = 1, 2. Latihan: buktikan bahwa topologi K pada ℝ bersifat Lindelöf dan separable.</p>
  <h4>Batas Cakupan</h4><p>Rincian perbandingan seluruh aksioma T₀–T₄ dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan logika bahwa sifat ukuran basis dapat menggantikan sifat separasi. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa lokal Euklides + C₂ otomatis Hausdorff (terbantahkan oleh garis dua asal).</p>
  </details>
  <details>
  <summary><h3>D. Kekuatan C₁ pada ruang T₁ dan ruang T₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10D adalah Kekuatan C₁ pada ruang T₁ dan ruang T₂ dalam kerangka interaksi dengan separasi. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menelaah sifat tambahan yang muncul ketika C₁ digabung dengan T₁ atau T₂, khususnya ketunggalan limit barisan dan keterisoliran himpunan.</p>
  <h4>Poin bahasan</h4><p>Di ruang T₁ + C₁, setiap singleton {x} adalah himpunan G_δ ({x} = ⋂_{n=1}^∞ B_n). Di ruang T₂ + C₁, setiap barisan konvergen memiliki limit tunggal dan ketunggalan limit mencirikan T₂ (di ruang C₁, X Hausdorff ⇔ setiap barisan konvergen memiliki paling banyak satu limit!).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan G_δ: irisan terhitung dari himpunan-himpunan terbuka.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti (⇐) di ruang C₁: andaikan X bukan Hausdorff. Maka ada x ≠ y sehingga untuk setiap pasangan persekitaran terbuka U ∋ x dan V ∋ y, U ∩ V ≠ ∅. Ambil basis lokal bersarang {B_n} di x dan {C_n} di y. Pilih z_n ∈ B_n ∩ C_n untuk tiap n ∈ ℕ. Maka barisan (z_n) konvergen ke x sekaligus konvergen ke y, kontradiksi!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh ruang T₁ non-T₂ yang setiap barisan konvergennya punya limit tunggal: topologi koterhitung (ℝ, τ_cc) (gagal C₁!), sebab setiap barisan konvergennya akhirnya konstan sehingga punya satu limit saja. Latihan: buktikan bahwa di ruang T₁ + C₁, setiap titik tunggal {x} adalah himpunan G_δ.</p>
  <h4>Batas Cakupan</h4><p>Perumuman karakterisasi T₂ menggunakan jaring (nets) untuk ruang non-C₁ dibahas di Willard (2004) §13.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh elegan mengapa C₁ mengubah teorema umum (jaring) menjadi teorema barisan. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kriteria 'limit barisan tunggal ⇒ Hausdorff' tanpa memeriksa syarat C₁ terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>E. Batas atas separasi untuk ruang separable</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 10E adalah Batas atas separasi untuk ruang separable dalam kerangka interaksi dengan separasi. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meninjau mengapa separable + T₃ (seperti bidang Moore dan ℝ_ℓ²) tetap tidak menjamin T₄, dan bagaimana Lemma Jones membatasi ukuran subhimpunan tertutup diskrit.</p>
  <h4>Poin bahasan</h4><p>Lemma Jones (1937): pada ruang normal (T₄) dan separable, tidak boleh ada subhimpunan tertutup diskrit berukuran kontinu 𝔠 apabila 2^{ℵ₀} kurang dari 2^{ℵ₁} (khususnya bila CH berlaku; secara umum 2^{|L|} ≤ 2^{|D|} = 𝔠).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika L tertutup diskrit di ruang normal X, setiap subhimpunan S ⊆ L tertutup dan saling asing dengan L \ S; melalui Lemma Urysohn ada fungsi kontinu f_S: X → [0, 1] bernilai 0 di S dan 1 di L \ S.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti Lemma Jones: pemetaan S ↦ f_S|_D injektif dari 𝒫(L) ke [0, 1]^D (karena jika S₁ ≠ S₂, f_{S₁} dan f_{S₂} berbeda pada L, sehingga karena kontinu dan D padat, keduanya berbeda pada D!). Oleh karena itu 2^{|L|} ≤ |[0, 1]^D| = 𝔠^{ℵ₀} = 2^{ℵ₀}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bidang Moore Γ maupun bidang Sorgenfrey ℝ_ℓ², ada subhimpunan tertutup diskrit L berukuran 𝔠 = 2^{ℵ₀}. Maka 2^{|L|} = 2^{2^{ℵ₀}} &gt; 2^{ℵ₀} (Teorema Cantor!), yang langsung membuktikan Γ dan ℝ_ℓ² tidak normal, bahkan tanpa perlu mengasumsikan Hipotesis Kontinum! Latihan: tuliskan ulang langkah Lemma Jones untuk menolak normalitas ℝ_ℓ².</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tentang normal Moore space conjecture (melibatkan aksioma set theory lanjutan seperti MA + ¬CH) hanya disinggung sebagai batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan sinergi kuat antara separabilitas (Buku 17) dan Lemma Urysohn (Buku 16). Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa Lemma Jones memerlukan Hipotesis Kontinum; untuk |L| = 𝔠 cukup ketaksamaan Cantor 2^𝔠 &gt; 𝔠!</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel aksioma dan sifat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis seluruh fakta teoretis dari Bab 2–10 menjadi tabel perbandingan komprehensif: kestabilan terhadap operasi topologi, kekuatan implikasi, contoh penentu, dan rujukan bukti utama. Rujukan utama bab: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <details>
  <summary><h3>A. Tabel induk kestabilan operasi topologi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11A adalah Tabel induk kestabilan operasi topologi dalam kerangka tabel aksioma dan sifat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan matriks kebenaran (Ya/Tidak) untuk lima sifat {C₁, C₂, separable, Lindelöf, ccc} terhadap tujuh operasi topologi.</p>
  <h4>Poin bahasan</h4><p>Tujuh operasi: subruang terbuka, sembarang subruang, subruang tertutup, produk hingga, produk terhitung, produk tak terhitung (≤ 𝔠), dan citra kontinu surjektif. Setiap sel 'Tidak' dilengkapi satu contoh tandingan terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks sifat × operasi: Ya = selalu lestari; Tidak = terdapat contoh tandingan di Bab 8.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan verifikasi sel: periksa (1) C₁: ya, ya, ya, ya, ya, tidak (ℝ^ℝ), tidak (ℝ/ℤ); (2) C₂: ya, ya, ya, ya, ya, tidak (ℝ^ℝ), tidak (ℝ/ℤ); (3) separable: ya, tidak (ℝ_ℓ²), tidak (ℝ_ℓ²), ya, ya, ya (HMP), ya; (4) Lindelöf: tidak ([0,ω₁)), tidak, ya, tidak (ℝ_ℓ²), tidak, tidak, ya; (5) ccc: ya, tidak, tidak, tidak (Garis Suslin*), tidak, tidak (Garis Suslin*; menjadi ya bila semua faktor separable), ya.</p>
  <h4>Contoh &amp; latihan</h4><p>Gunakan tabel ini untuk memverifikasi dengan cepat apakah suatu konstruksi produk atau subruang masih mewarisi sifat yang dibutuhkan. Latihan: lengkapi satu contoh tandingan untuk setiap sel bernilai 'Tidak' di kolom separable dan Lindelöf.</p>
  <h4>Batas Cakupan</h4><p>Catatan bintang (*) pada produk ccc adalah independen dari ZFC (terkait Hipotesis Suslin); cukup dicantumkan sebagai peringatan batas ZFC.</p>
  <h4>Keterkaitan</h4><p>Merangkum secara presisi isi Bab 2E, 3D, 5C–5D, dan 6B–6E. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sifat ccc selalu tertutup terhadap produk dua ruang dalam ZFC tanpa memeriksa ketergantungan pada aksioma himpunan.</p>
  </details>
  <details>
  <summary><h3>B. Matriks profil contoh standar dan contoh tandingan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11B adalah Matriks profil contoh standar dan contoh tandingan dalam kerangka tabel aksioma dan sifat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkonsolidasikan delapan ruang uji utama dalam satu matriks untuk memudahkan pembaca melihat pola pemisahan antar-aksioma.</p>
  <h4>Poin bahasan</h4><p>Delapan ruang: ℝ_std, (ℝ, τ_d), (ℝ, τ_cf), (ℝ, τ_cc), ℝ_ℓ, ℝ_ℓ², bidang Moore Γ, dan ruang ordinal [0, ω₁) serta [0, ω₁].</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom uji: C₁, C₂, Separable, Lindelöf, ccc, Kompak, T₂, T₄.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isian terverifikasi: (1) ℝ_std: Y,Y,Y,Y,Y,T,Y,Y; (2) (ℝ, τ_d): Y,T,T,T,T,T,Y,Y; (3) (ℝ, τ_cf): T,T,Y,Y,Y,Y,T,T; (4) (ℝ, τ_cc): T,T,T,Y,Y,T,T,T; (5) ℝ_ℓ: Y,T,Y,Y,Y,T,Y,Y; (6) ℝ_ℓ²: Y,T,Y,T,Y,T,Y,T; (7) Γ: Y,T,Y,T,Y,T,Y,T; (8) [0, ω₁): Y,T,T,T,T,T,Y,Y (gagal ccc karena keluarga {(α, α+2) : α ordinal limit &lt; ω₁} berisi ℵ₁ himpunan terbuka tak kosong yang saling asing); (9) [0, ω₁]: T,T,T,Y,T,Y,Y,Y (gagal C₁ di ω₁ dan gagal ccc dengan keluarga terbuka saling asing yang sama, namun kompak sehingga Lindelöf dan T₄).</p>
  <h4>Contoh &amp; latihan</h4><p>Periksa baris [0, ω₁) pada contoh di atas: untuk setiap ordinal limit λ &lt; ω₁, singleton {λ+1} = (λ, λ+2) terbuka dan saling asing berjumlah ℵ₁, jadi [0, ω₁) GAGAL ccc! Latihan: verifikasi bahwa (λ, λ+2) = {λ+1} benar-benar terbuka dan saling asing untuk dua ordinal limit berbeda λ₁ &lt; λ₂.</p>
  <h4>Batas Cakupan</h4><p>Sel T₄ mengikuti konvensi Munkres (normal ∧ T₁).</p>
  <h4>Keterkaitan</h4><p>Menjadi referensi silang utama bagi soal latihan Bab 13–14 dan Bab 18. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mencatat [0, ω₁) sebagai ruang ccc hanya karena ia kompak terhitung; nyatanya ia punya ℵ₁ titik terisolasi (ordinal penerus)!</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan implikasi dengan syarat tambahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11C adalah Tabel perbandingan implikasi dengan syarat tambahan dalam kerangka tabel aksioma dan sifat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum teorema-teorema jembatan yang hanya aktif bila ditambahkan hipotesis ekstra (metrik, kompak, regular, atau T₁).</p>
  <h4>Poin bahasan</h4><p>Daftar pasangan (hipotesis dasar + syarat ekstra ⇒ kesimpulan): metrik+separable ⇒ C₂; metrik+Lindelöf ⇒ C₂; Lindelöf+regular ⇒ normal; C₁+kompak ⇒ kompak sekuensial; C₂+kompak Hausdorff ⇒ metrisabel; C₁+T₁ ⇒ singleton G_δ; C₁+ccc (gagal sebagai implikasi; contohnya ℝ_ℓ memenuhi C₁ dan ccc namun bukan C₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi: H₁ + H₂ ⇒ K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa penerapan teorema jembatan: sebelum menerapkan kesimpulan K, tandai bukti masing-masing H₁ dan H₂ secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh penerapan: untuk membuktikan ℓ² bersifat Lindelöf, cukup buktikan ℓ² metrik (H₁) dan separable (H₂) ⇒ C₂ ⇒ Lindelöf. Latihan: cari satu contoh ruang yang memenuhi H₁ tetapi gagal H₂ sehingga K juga gagal, untuk setiap aturan jembatan di atas.</p>
  <h4>Batas Cakupan</h4><p>Teorema metrisasi umum (Nagata–Smirnov, Bing) berada di Buku 18 dan dibahas ringkas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Mencegah pemakaian teorema bersyarat di luar domain berlakunya. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat 'metrik' pada jembatan separable ⇒ C₂ atau syarat 'regular' pada jembatan Lindelöf ⇒ normal.</p>
  </details>
  <details>
  <summary><h3>D. Tabel kardinalitas dasar (bobot, kepadatan, dan ukuran ruang)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11D adalah Tabel kardinalitas dasar (bobot, kepadatan, dan ukuran ruang) dalam kerangka tabel aksioma dan sifat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum tiga fungsi kardinal utama w(X), d(X), c(X) serta batas atas kardinalitas |X| dan |τ| untuk ruang berkarakteristik terhitung.</p>
  <h4>Poin bahasan</h4><p>Hubungan ketaksamaan umum: c(X) ≤ d(X) ≤ w(X). Batas atas: bila w(X) ≤ ℵ₀ dan T₀ maka |X| ≤ 𝔠 dan |τ| ≤ 𝔠; bila d(X) ≤ ℵ₀ dan T₂ maka |X| ≤ 2^𝔠.</p>
  <h4>Definisi &amp; notasi</h4><p>w(X) = bobot (basis terkecil), d(X) = kepadatan (padat terkecil), c(X) = selularitas (keluarga terbuka saling asing terbesar), χ(X) = karakter (basis lokal terbesar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan penaksiran: selalu mulai dari χ(X) dan c(X) (batas bawah), kemudian d(X), dan terakhir w(X) (batas atas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {0, 1}^ℝ: χ(X) = 𝔠, c(X) = ℵ₀, d(X) = ℵ₀, w(X) = 𝔠, dan |X| = 2^𝔠. Latihan: hitung nilai tepat atau batas atas χ, c, d, dan w untuk ruang ℝ_ℓ dan ℝ_K.</p>
  <h4>Batas Cakupan</h4><p>Teori fungsi kardinal umum (Juhász) tidak dibahas; hanya empat fungsi pokok yang dipakai.</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar langsung untuk Bab 16 (menaksir ukuran basis). Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap χ(X) ≤ d(X) selalu benar (padahal untuk {0, 1}^ℝ, χ = 𝔠 &gt; ℵ₀ = d).</p>
  </details>
  <details>
  <summary><h3>E. Panduan cepat memilih alat bukti sesuai jenis soal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11E adalah Panduan cepat memilih alat bukti sesuai jenis soal dalam kerangka tabel aksioma dan sifat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan pohon keputusan praktis untuk menentukan apakah harus membuktikan sifat langsung, memakai implikasi, atau membangun contoh tandingan.</p>
  <h4>Poin bahasan</h4><p>Alur: (1) jika ruang metrik, selalu uji separabilitas dahulu; (2) jika ruang T₃ atau kompak, cek Lindelöf/C₂; (3) jika ruang punya subhimpunan tertutup diskrit tak terhitung, langsung gugurkan Lindelöf dan C₂; (4) jika ruang gagal C₁, langsung gugurkan C₂ dan metrisabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan berurutan 4 langkah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat membantah C₂: cek berurutan (a) |X| &gt; 𝔠 pada T₀? (b) ada &gt; ℵ₀ terbuka saling asing? (c) gagal C₁? (d) gagal separable? (e) gagal Lindelöf? Satu jawaban 'Ya' langsung cukup membantah C₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membantah C₂ pada ruang ordinal [0, ω₁], cukup langkah (c): gagal C₁ di ω₁ (meskipun [0, ω₁] Lindelöf dan |X| = ℵ₁ ≤ 𝔠). Latihan: pilih langkah tercepat untuk membantah C₂ pada (i) ℝ_ℓ², (ii) ℝ^ℝ, dan (iii) ruang diskrit ℝ.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup metode topologi aljabar (seperti grup fundamental).</p>
  <h4>Keterkaitan</h4><p>Menjembatani bab rangkuman teoretis (Bab 1–11) dengan bab kesalahan umum dan latihan (Bab 12–16). Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Selalu langsung mencoba membantah C₂ dengan kardinalitas |X| tanpa memeriksa uji cepat lain seperti gagal C₁ atau gagal ccc.</p>
  </details>
  <details>
  <summary><h3>F. Daftar cek konsistensi rujukan antar-sumber primer</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 11F adalah Daftar cek konsistensi rujukan antar-sumber primer dalam kerangka tabel aksioma dan sifat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelaraskan perbedaan penamaan istilah (misalnya 'separable', 'completely separable', 'regular/T₃') antara Munkres, Willard, Steen &amp; Seebach, dan Engelking.</p>
  <h4>Poin bahasan</h4><p>Engelking memakai istilah 'weight' dan 'density'; literatur lama (seperti Kuratowski) kadang menyebut C₂ sebagai 'completely separable'. Konvensi T₃/T₄ di Munkres berbeda dengan Willard dan Engelking.</p>
  <h4>Definisi &amp; notasi</h4><p>Padanan istilah baku Bahasa Indonesia: first-countable = terhitung pertama (C₁), second-countable = terhitung kedua (C₂), separable = terpisahkan (memiliki subhimpunan padat terhitung), Lindelöf = Lindelöf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencocokan pustaka: sebelum mengutip teorema dari sumber kedua, periksa apakah definisi T₃/T₄ mensyaratkan T₁ dan apakah istilah 'terhitung' berarti ≤ ℵ₀ atau tepat ℵ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada buku ini, 'terhitung' selalu berarti paling banyak terhitung (|A| ≤ ℵ₀, termasuk berhingga dan kosong). Latihan: periksa konvensi istilah 'countable' pada Munkres (2000) §7 dan Willard (2004) §1.</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan setiap buku teks topologi yang ada; dibatasi pada empat sumber primer utama.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketepatan istilah pada seluruh bab penulisan naskah akhir. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995); Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menyalin pernyataan teorema dari literatur yang berbeda konvensi tanpa menyesuaikan syarat T₁.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum keterbilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkatalogkan miskonsepsi paling sering muncul saat membuktikan sifat C₁, C₂, separable, dan Lindelöf beserta diagnosis penyebab dan koreksi formalnya. Rujukan utama bab: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Mengira basis lokal terhitung otomatis memberi basis global terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12A adalah Mengira basis lokal terhitung otomatis memberi basis global terhitung dalam kerangka kesalahan umum keterbilangan. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kekeliruan lompatan kuantifikasi ∀x ∃ℬ_x menjadi ∃ℬ ∀x pada himpunan tak terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengapa gabungan ⋃_{x∈X} ℬ_x tetap bisa tak terhitung apabila |X| lebih dari ℵ₀. Contoh tandingan paling tajam: ℝ_ℓ (bahkan separable + Lindelöf pun gagal) dan ruang diskrit ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan logika: menukar urutan kuantor ∀x ∈ X ∃ℬ_x terhitung dengan ∃ℬ terhitung ∀x ∈ X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji koreksi: setiap kali mengambil gabungan basis lokal ⋃_{x∈A} ℬ_x, wajib dibuktikan secara terpisah bahwa himpunan indeks A paling banyak terhitung!</p>
  <h4>Contoh &amp; latihan</h4><p>Argumen valid untuk A = ℚ: ⋃_{q∈ℚ} ℬ_q terhitung; argumen cacat untuk A = ℝ: ⋃_{x∈ℝ} {[x, x+1/n)} tetap berukuran 𝔠. Latihan: temukan kalimat tersembunyi yang menukar kuantor dalam bukti palsu 'setiap ruang C₁ adalah C₂'.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kuantifikasi urutan kedua dalam logika formal.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti pembedaan lokal-global dari Bab 1B dan Bab 4B. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan alasan 'karena setiap titik punya basis lokal terhitung, maka ada basis terhitung untuk seluruh ruang'.</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan sifat separable dengan sifat separasi T₀–T₄</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12B adalah Menyamakan sifat separable dengan sifat separasi T₀–T₄ dalam kerangka kesalahan umum keterbilangan. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kebingungan terminologi antara 'separable' (keberadaan padat terhitung) dan 'separation axioms' (pemisahan titik/himpunan tertutup).</p>
  <h4>Poin bahasan</h4><p>Kontras definisi: separable adalah sifat kardinalitas subhimpunan padat D; separasi adalah sifat pemisahan titik/himpunan tertutup oleh himpunan terbuka. Contoh ruang separable non-T₁ dan ruang T₄ non-separable.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang indiscreet pada ℝ: separable (setiap singleton padat!), namun bukan T₀.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji verifikasi cepat: sebelum mengerjakan soal, tanyakan apakah soal meminta membangun himpunan padat terhitung D (separable) atau membangun dua himpunan terbuka saling asing U, V (separasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang diskrit (ℝ, τ_d) bersifat T₅ (sangat terpisah!) namun tidak separable. Sebaliknya, ruang Sierpiński {0, 1} bersifat separable namun bukan T₁. Latihan: berikan satu contoh ruang Hausdorff yang tidak separable dan satu contoh ruang separable yang tidak Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Aksioma separasi penuh dibahas di Buku 15.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah tafsir judul buku 'Aksioma Keterbilangan dan Keterpisahan'. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menerjemahkan 'separable space' sebagai 'ruang yang titik-titiknya dapat dipisahkan oleh himpunan terbuka'.</p>
  </details>
  <details>
  <summary><h3>C. Menganggap separable dan Lindelöf selalu ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12C adalah Menganggap separable dan Lindelöf selalu ekuivalen dalam kerangka kesalahan umum keterbilangan. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kekeliruan menerapkan intuisi ruang metrik ke dalam ruang topologi umum.</p>
  <h4>Poin bahasan</h4><p>Mengapa banyak bukti mahasiswa gagal karena diam-diam memakai bola terbuka B(x, ε) yang hanya ada di ruang metrik. Dua arah pemisah: ℝ_ℓ² (separable, non-Lindelöf) dan (ℝ, τ_cc) (Lindelöf, non-separable).</p>
  <h4>Definisi &amp; notasi</h4><p>Gejala kesalahan: menulis 'ambil ε &gt; 0 sehingga bola B(x, ε) ⊆ U' pada ruang tanpa metrik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji koreksi: setiap kali memakai kata 'jari-jari', 'jarak', atau 'bola terbuka', pastikan ruang memang diberikan sebagai ruang metrik atau telah dibuktikan metrisabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh bukti gagal yang sering muncul: mencoba membuktikan (ℝ, τ_cc) separable dengan mengambil satu titik dari setiap anggota liputan terbuka, padahal anggota liputan (ℝ, τ_cc) bisa memiliki irisan tanpa titik bersama yang baru untuk membedakan himpunan terbuka tertentu. Latihan: periksa langkah mana dalam bukti separable ⇒ C₂ (Bab 4C) yang secara mutlak membutuhkan ketaksamaan segitiga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang uniform yang sebagian mempertahankan struktur bola.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali Bab 4C dan Bab 4D. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan separabilitas langsung dari sifat Lindelöf pada ruang non-metrik.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan urutan pada pembuktian barisan di ruang non-C₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12D adalah Kesalahan urutan pada pembuktian barisan di ruang non-C₁ dalam kerangka kesalahan umum keterbilangan. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan mengapa argumen barisan gagal di ruang non-C₁ seperti [0, ω₁] dan (ℝ, τ_cc).</p>
  <h4>Poin bahasan</h4><p>Analisis kegagalan Lemma Barisan ketika basis lokal tidak dapat disusun menjadi barisan bersarang B₁ ⊇ B₂ ⊇ ⋯. Contoh: di [0, ω₁], ω₁ ∈ cl([0, ω₁)) tetapi setiap barisan di [0, ω₁) memiliki supremum kurang dari ω₁.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan (x_n) di ruang (ℝ, τ_cc) konvergen ke x ⇔ ∃N ∀n ≥ N, x_n = x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kegagalan: untuk membuktikan suatu fungsi f: X → Y kontinu atau x ∈ cl(A) di ruang non-C₁, gunakan definisi topologi murni (himpunan terbuka atau jaring/filter), bukan barisan!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (ℝ, τ_cc), fungsi identitas f: (ℝ, τ_cc) → (ℝ, τ_d) bersifat sekuensial kontinu (setiap barisan konvergen di domain akhirnya konstan, jadi juga konvergen di kodomain!), namun f sama sekali tidak kontinu karena {0} terbuka di τ_d tetapi tidak di τ_cc. Latihan: buktikan bahwa f: [0, ω₁] → {0, 1} dengan f(ω₁) = 1 dan f(α) = 0 untuk α &lt; ω₁ bersifat sekuensial kontinu namun tidak kontinu!</p>
  <h4>Batas Cakupan</h4><p>Teori jaring dan filter dibahas di Willard (2004) §11–12.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kehati-hatian penerapan Bab 2B–2C. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap kekontinuan sekuensial selalu ekuivalen dengan kekontinuan topologis di semua ruang.</p>
  </details>
  <details>
  <summary><h3>E. Salah memakai bukti non-keterbilangan berbasis 'basis yang terlihat besar'</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 12E adalah Salah memakai bukti non-keterbilangan berbasis 'basis yang terlihat besar' dalam kerangka kesalahan umum keterbilangan. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan umum saat menyangkal C₂ hanya dengan menunjukkan satu basis tertentu berukuran tak terhitung.</p>
  <h4>Poin bahasan</h4><p>Mengapa menunjuk bahwa {(a, b) : a kurang dari b} tak terhitung tidak membuktikan ℝ_std gagal C₂. Yang wajib dibuktikan adalah bahwa SETIAP basis ℬ bagi τ berukuran tak terhitung (∀ℬ, |ℬ| lebih dari ℵ₀).</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk bukti penyangkalan C₂ yang sah: mulai dengan 'Misalkan ℬ adalah sembarang basis bagi (X, τ)', lalu bangun injeksi dari himpunan tak terhitung I ke ℬ (atau tunjukkan ℬ gagal mencakup titik/terbuka tertentu bila |ℬ| ≤ ℵ₀).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek penyangkalan C₂: (1) pastikan ℬ bersifat sembarang; (2) pergunakan sifat khusus ruang (misal inf(B_x) = x di ℝ_ℓ, atau elemen {x} harus berada di ℬ di ruang diskrit); (3) buktikan injektivitas pemetaan x ↦ B_x secara ketat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti sah ℝ_ℓ gagal C₂ (Bab 4B) vs bukti cacat 'basis {[a, b)} tak terhitung'. Latihan: koreksi bukti cacat 'ruang [0, ω₁) gagal C₂ karena himpunan {(α, β)} tak terhitung' menjadi bukti formal yang ketat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian berbasis aksioma himpunan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penilaian latihan pada Bab 14 dan Bab 16. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan suatu ruang tidak C₂ hanya karena definisi basis awalnya menggunakan parameter bilangan real.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan keterbilangan pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur tingkat dasar hingga lanjut untuk membuktikan, menyangkal, dan memanfaatkan aksioma keterbilangan pertama (C₁) beserta karakterisasi barisannya. Rujukan utama bab: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Membangun basis lokal terhitung secara eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13A adalah Membangun basis lokal terhitung secara eksplisit dalam kerangka latihan keterbilangan pertama. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih keterampilan merumuskan keluarga basis lokal terhitung dan memverifikasi kedua syarat basis lokal pada beragam ruang.</p>
  <h4>Poin bahasan</h4><p>Ruang uji: garis dua asal, ℝ_K, topologi sinar kanan {[a, ∞)}, bidang setengah atas tertutup (Moore), dan ruang metrik diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi wajib: (i) x ∈ B_n ∈ τ; (ii) ∀U ∈ τ (x ∈ U), ∃n ∈ ℕ dengan B_n ⊆ U.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola jawaban baku: tuliskan ℬ_x secara eksplisit menggunakan indeks n ∈ ℕ, periksa keterbukaan setiap anggota, lalu berikan rumus eksplisit n(U) atau argumen Archimedes.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh latihan terpecahkan: di ℝ_K, untuk x = 0, ambil ℬ₀ = {(-1/n, 1/n) \ K : n ∈ ℕ} ∪ {(-1/n, 1/n) : n ∈ ℕ} (bahkan cukup {(-1/n, 1/n) \ K : n ∈ ℕ} saja!). Latihan: buktikan bahwa {(-1/n, 1/n) \ K : n ∈ ℕ} sudah cukup menjadi basis lokal di 0 pada ℝ_K, lalu tentukan basis lokal terhitung di x = 1/5.</p>
  <h4>Batas Cakupan</h4><p>Tidak meminta konstruksi basis global (itu materi Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2A dan 2D. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa titik x ∈ K secara terpisah dari titik x = 0 di ruang ℝ_K.</p>
  </details>
  <details>
  <summary><h3>B. Uji ketertutupan dan batas dengan barisan di ruang C₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13B adalah Uji ketertutupan dan batas dengan barisan di ruang C₁ dalam kerangka latihan keterbilangan pertama. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penggunaan Lemma Barisan untuk menentukan penutupan cl(A) dan titik limit di ruang C₁ non-standar.</p>
  <h4>Poin bahasan</h4><p>Penentuan cl_ℓ(A) untuk interval terbuka (a, b), setengah terbuka (a, b], himpunan ℚ, dan {-1/n : n ∈ ℕ} di ℝ_ℓ. Penentuan cl(L) di bidang Moore Γ.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan pendekatan dari kanan di ℝ_ℓ: x_n → x di ℝ_ℓ ⇔ x_n → x di ℝ_std dan ∃N ∀n ≥ N, x_n ≥ x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: untuk setiap titik kandidat x, (1) bila x ∈ cl(A) berikan rumus eksplisit barisan a_n ∈ A yang menuju x; (2) bila x ∉ cl(A) berikan persekitaran terbuka U memuat x dengan U ∩ A = ∅.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk A = {-1/n : n ∈ ℕ} di ℝ_ℓ, titik 0 ∉ cl_ℓ(A) karena [0, 1) ∩ A = ∅; jadi A tertutup di ℝ_ℓ! Latihan: tentukan cl_ℓ((−∞, 0)), cl_ℓ((0, 1)), dan cl_K(K) pada ℝ_K.</p>
  <h4>Batas Cakupan</h4><p>Analisis barisan di ruang non-C₁ dibahas di 13D.</p>
  <h4>Keterkaitan</h4><p>Memperkuat penguasaan Bab 2B pada ruang selain ℝ_std. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap 0 tetap menjadi titik limit barisan (-1/n) pada topologi batas bawah ℝ_ℓ.</p>
  </details>
  <details>
  <summary><h3>C. Latihan kekontinuan sekuensial pada ruang C₁</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13C adalah Latihan kekontinuan sekuensial pada ruang C₁ dalam kerangka latihan keterbilangan pertama. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan membuktikan atau menyangkal kekontinuan fungsi antar-ruang C₁ dengan teknik barisan.</p>
  <h4>Poin bahasan</h4><p>Fungsi f(x) = -x dari ℝ_ℓ ke ℝ_ℓ (tidak kontinu!), fungsi lantai ⌊x⌋ dari ℝ_ℓ ke ℝ_std (kontinu!), dan fungsi f(x) = x² dari ℝ_ℓ ke ℝ_ℓ (tidak kontinu di x kurang dari 0!).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji kegagalan di x₀: temukan barisan x_n → x₀ di domain sedemikian rupa sehingga f(x_n) tidak menuju f(x₀) di kodomain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah cepat: periksa tanda turunan/arah monoton fungsi terhadap pendekatan dari kanan x_n ↓ x₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk f(x) = x² dari ℝ_ℓ ke ℝ_ℓ di x₀ = -1, ambil x_n = -1 + 1/n → -1 di ℝ_ℓ. Tetapi f(x_n) = (-1 + 1/n)² = 1 - 2/n + 1/n² &lt; 1 untuk n &gt; 2, sehingga f(x_n) ∉ [1, 2) dan gagal konvergen ke f(-1) = 1 di ℝ_ℓ! Latihan: selidiki kekontinuan f(x) = e^x dan f(x) = e^{-x} dari ℝ_ℓ ke ℝ_ℓ.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan domain C₁ agar ekuivalensi kekontinuan sekuensial sah.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2C secara langsung. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menguji fungsi f(x) = x² hanya di x₀ = 0 atau x₀ &gt; 0 lalu keliru menyimpulkan f kontinu di seluruh ℝ_ℓ.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menyangkal C₁ dengan argumen diagonal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13D adalah Latihan menyangkal C₁ dengan argumen diagonal dalam kerangka latihan keterbilangan pertama. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembuktian formal bahwa suatu ruang gagal C₁ (tidak memiliki basis lokal terhitung di titik tertentu).</p>
  <h4>Poin bahasan</h4><p>Target: titik 0 di ℝ^ℝ, titik 0 di topologi kotak ℝ^ω_box, titik [ℤ] di ℝ/ℤ, titik ω₁ di [0, ω₁], dan titik 0 di ruang koterhitung (ℝ, τ_cc).</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi kontradiksi: andaikan {U_n : n ∈ ℕ} basis lokal terhitung di x₀, bangun satu terbuka V memuat x₀ sedemikian rupa sehingga ∀n, U_n ⊈ V.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola tiga baris: (1) ekstrak data penghalang dari tiap U_n (indeks koordinat terbatas, ε_n, atau himpunan terhitung komplemen); (2) gunakan diagonalisasi atau supremum terhitung untuk merakit V; (3) tunjukkan titik saksi y_n ∈ U_n \ V.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ^ℕ_box, untuk tiap U_n memuat ∏_k (-ε_{n,k}, ε_{n,k}), pilih V = ∏_k (-ε_{k,k}/2, ε_{k,k}/2); titik saksi untuk U_n punya koordinat ke-n sebesar 3ε_{n,n}/4 sehingga tidak di V. Latihan: adaptasikan argumen diagonal untuk membuktikan bahwa ruang ℝ/ℝ_&gt;0 (seluruh (0, ∞) diciutkan ke satu titik) gagal C₁ di titik hasil ciut.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyangkalan C₁, bukan C₂ secara langsung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Bab 2E dan Bab 8D–8E. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Membangun V yang justru bergantung pada satu n tertentu saja, bukannya menyilang seluruh n ∈ ℕ secara serentak.</p>
  </details>
  <details>
  <summary><h3>E. Soal integrasi C₁ dengan subruang dan produk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 13E adalah Soal integrasi C₁ dengan subruang dan produk dalam kerangka latihan keterbilangan pertama. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penentuan status C₁ dari ruang gabungan, subruang, dan produk yang disusun dari komponen baku.</p>
  <h4>Poin bahasan</h4><p>Uji C₁ untuk: (i) ℝ_ℓ × [0, 1]^ℕ, (ii) ℝ_ℓ × {0, 1}^ℝ, (iii) subruang ℚ dari (ℝ, τ_cc), dan (iv) [0, ω₁) × ℕ.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip cepat: produk terhitung ruang C₁ tetap C₁; jika ada satu faktor gagal C₁ maka seluruh produk gagal C₁ (karena faktor dapat dibenamkan sebagai subruang!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Strategi: periksa tiap faktor; untuk hasil negatif, benamkan subruang gagal (misalnya satu koordinat tetap) dan gunakan sifat herediter C₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada (iii), subruang ℚ dari (ℝ, τ_cc) mewarisi topologi koterhitung pada ℚ. Untuk setiap x ∈ ℚ, komplemen ℚ \ {x} adalah himpunan terhitung sehingga setiap singleton {x} bersifat terbuka; akibatnya (ℚ, τ_cc) merupakan ruang diskrit terhitung yang memenuhi sifat C₁ dan C₂ sekaligus. Latihan: periksa status C₁ untuk (i), (ii), dan (iv).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ruang hasil bagi tak terhitung yang lebih rumit.</p>
  <h4>Keterkaitan</h4><p>Menguji penerapan aturan stabilitas Bab 11A. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan subruang terhitung dari (ℝ, τ_cc) gagal C₁ tanpa menyadari bahwa (ℚ, τ_cc) menjadi topologi diskrit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan keterbilangan kedua</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi latihan terstruktur untuk mengkonstruksi basis terhitung, memverifikasi separabilitas dan sifat Lindelöf, membantah C₂ pada ruang non-standar, serta menerapkan ekuivalensi metrik. Rujukan utama bab: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Konstruksi basis terhitung eksplisit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14A adalah Konstruksi basis terhitung eksplisit dalam kerangka latihan keterbilangan kedua. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembangunan basis terhitung ℬ yang dapat dibuktikan benar-benar membangun seluruh himpunan terbuka.</p>
  <h4>Poin bahasan</h4><p>Target: ℝ_std dengan ujung dyadik k/2^n, bidang ℝ² dengan persegi rasional, setengah bidang terbuka, dan garis dua asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan dyadik: {k/2^n : k ∈ ℤ, n ∈ ℕ₀} padat di ℝ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi dua langkah: (1) pastikan ℬ terhitung dan ℬ ⊆ τ; (2) untuk sembarang x ∈ U ∈ τ, konstruksi elemen B ∈ ℬ dengan x ∈ B ⊆ U.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di ℝ_std, diberikan (a, b) memuat x, pilih n sehingga 2^{1-n} &lt; min(x-a, b-x) (yakni 2/2^n &lt; min(x-a, b-x)) lalu pilih k = ⌊2^n x⌋; maka x ∈ ((k-1)/2^n, (k+2)/2^n) ⊆ (a, b). Latihan: bangun basis terhitung eksplisit bagi bola S² ⊆ ℝ³ dengan proyeksi stereografis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuntut pencarian basis dengan bobot kardinal minimal berhingga.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3A secara operasional. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menulis 'pilih interval rasional' tanpa benar-benar membuktikan ia termuat di dalam U dan memuat x.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menguji separabilitas dan kepadatan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14B adalah Latihan menguji separabilitas dan kepadatan dalam kerangka latihan keterbilangan kedua. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pencarian himpunan padat terhitung D atau pembuktian bahwa tidak ada himpunan padat terhitung.</p>
  <h4>Poin bahasan</h4><p>Target positif: c₀, ℓ¹, ℝ_ℓ, {0, 1}^ℕ, dan subruang terbuka di ℝ_ℓ². Target negatif: ℓ^∞, [0, ω₁), (ℝ, τ_d), dan (ℝ, τ_cc).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk membantah separable: mulai 'Andaikan D ⊆ X terhitung padat', lalu bangun U ∈ τ \ {∅} dengan U ∩ D = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola untuk ruang metrik non-separable (seperti ℓ^∞): bangun keluarga tak terhitung {B_d(x_i, r) : i ∈ I} bola terbuka saling asing; satu himpunan padat D harus memuat minimal satu titik di tiap bola sehingga |D| ≥ |I|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh di ℓ^∞: untuk setiap subhimpunan S ⊆ ℕ, definisikan indikator χ_S ∈ ℓ^∞. Untuk S₁ ≠ S₂, ‖χ_{S₁} - χ_{S₂}‖_∞ = 1 sehingga bola terbuka B(χ_S, 1/2) saling asing berjumlah 2^{ℵ₀} = 𝔠. Jadi ℓ^∞ tidak separable! Latihan: gunakan argumen serupa untuk membuktikan ruang fungsi terbatas B([0, 1]) tidak separable.</p>
  <h4>Batas Cakupan</h4><p>Teorema aproksimasi lanjutan pada ruang Sobolev berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5A–5B dan Bab 4C. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap ℓ^∞ separable karena ℕ terhitung.</p>
  </details>
  <details>
  <summary><h3>C. Latihan membuktikan dan menyangkal sifat Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14C adalah Latihan membuktikan dan menyangkal sifat Lindelöf dalam kerangka latihan keterbilangan kedua. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pemanfaatan sifat herediter tertutup, gabungan terhitung, dan subliputan terhitung pada liputan khusus.</p>
  <h4>Poin bahasan</h4><p>Target positif: ruang ℝ \ ℚ, ℝ_ℓ × [0, 1], dan topologi kofinit/koterhitung. Target negatif: ℝ_ℓ × ℝ_ℓ, bidang Moore Γ, dan ruang ordinal [0, ω₁).</p>
  <h4>Definisi &amp; notasi</h4><p>Penyangkalan Lindelöf: berikan satu liputan terbuka eksplisit 𝒰 dan buktikan tidak ada subliputan terhitungnya yang mampu menutupi seluruh X (biasanya menggunakan subhimpunan tertutup diskrit tak terhitung).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pola pembuktian positif: (i) nyatakan sebagai gabungan terhitung ruang kompak/Lindelöf; (ii) atau citra kontinu ruang Lindelöf; (iii) atau tutup di ruang Lindelöf.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: periksa apakah (ℝ, τ_std) ∪ {∞} (dengan basis sekitar ∞ berupa komplemen himpunan tertutup terbatas) Lindelöf, ya, karena merupakan kompaktifikasi satu titik S¹! Latihan: buktikan bahwa ruang topologi sinar kanan tertutup (ℝ, τ_ray) dengan basis {[a, ∞) : a ∈ ℝ} bersifat Lindelöf tetapi gagal C₂ (karena setiap basis wajib memuat elemen dengan minimum a untuk tiap a ∈ ℝ; bandingkan dengan topologi sinar kanan terbuka dengan basis {(a, ∞) : a ∈ ℝ} yang bersifat C₂ dengan basis terhitung {(q, ∞) : q ∈ ℚ}).</p>
  <h4>Batas Cakupan</h4><p>Catatan pembuktian: pada topologi yang dibangkitkan oleh interval [a, ∞), keluarga {[q, ∞) : q ∈ ℚ} bukan merupakan basis karena untuk himpunan terbuka [√2, ∞) tidak terdapat bilangan rasional q yang memenuhi √2 ∈ [q, ∞) ⊆ [√2, ∞).</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 6 dan Bab 8. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa setiap ruang dengan basis sinar {[a, ∞)} otomatis C₂ hanya karena ℝ terhubung dengan ℚ.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membuktikan kegagalan C₂ secara menyeluruh</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14D adalah Latihan membuktikan kegagalan C₂ secara menyeluruh dalam kerangka latihan keterbilangan kedua. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penggunaan keempat metode standar untuk menolak C₂ (injeksi basis, gagal C₁, gagal ccc, gagal separable/Lindelöf).</p>
  <h4>Poin bahasan</h4><p>Target: ℝ_ℓ, (ℝ, τ_ray) dengan basis {[a, ∞)}, ruang persegi leksikografis [0, 1]²_lex, dan ruang diskrit ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Persegi leksikografis [0, 1]²_lex: (a, b) &lt; (c, d) ⇔ a &lt; c atau (a = c ∧ b &lt; d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti [0, 1]²_lex gagal C₂: untuk setiap x ∈ [0, 1], interval terbuka vertikal I_x = {x} × (0, 1) adalah terbuka tak kosong di topologi urutan leksikografis. Untuk x ≠ y, I_x ∩ I_y = ∅. Karena |[0, 1]| = 𝔠, ruang ini gagal ccc sehingga pasti gagal C₂ (dan gagal separable!).</p>
  <h4>Contoh &amp; latihan</h4><p>Menariknya, [0, 1]²_lex bersifat kompak (sehingga Lindelöf) dan C₁, namun gagal separable dan gagal C₂. Latihan: buktikan bahwa [0, 1]²_lex memenuhi C₁ di setiap titik (x, y) termasuk titik batas (x, 0) dan (x, 1).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai topologi urutan disimpan di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menerapkan pohon keputusan cepat Bab 11E. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa titik batas y = 0 dan y = 1 saat membuktikan C₁ pada [0, 1]²_lex.</p>
  </details>
  <details>
  <summary><h3>E. Latihan terpadu siklus C₁–C₂–separable–Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 14E adalah Latihan terpadu siklus C₁–C₂–separable–Lindelöf dalam kerangka latihan keterbilangan kedua. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan paket soal identifikasi status keempat aksioma untuk ruang-ruang baru yang belum muncul di Bab 7–8.</p>
  <h4>Poin bahasan</h4><p>Ruang uji baru: (i) topologi titik tertentu (ℝ, τ_p) dengan U terbuka ⇔ U = ∅ atau p ∈ U; (ii) topologi titik terkecuali (ℝ, τ_\p) dengan U terbuka ⇔ U = ℝ atau p ∉ U; (iii) topologi K pada ℝ (ℝ_K); (iv) topologi genap-ganjil pada ℕ.</p>
  <h4>Definisi &amp; notasi</h4><p>τ_p = {∅} ∪ {U ⊆ ℝ : p ∈ U}; τ_\p = {ℝ} ∪ {U ⊆ ℝ : p ∉ U}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah sistematis: isi kolom (C₁, C₂, separable, Lindelöf) satu per satu disertai bukti 2–3 baris untuk setiap 'Ya' dan contoh tandingan eksplisit untuk setiap 'Tidak'.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh (i) (ℝ, τ_p): C₁ ya (basis lokal di x adalah {p, x}), separable ya (D = {p} padat!), Lindelöf tidak (liputan {{p, x} : x ∈ ℝ} tanpa subliputan terhitung!), C₂ tidak (karena tidak Lindelöf). Latihan: tentukan nilai keempat sifat untuk (ii) (ℝ, τ_\p), (iii) ℝ_K, dan (iv) topologi genap-ganjil pada ℕ.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan uji aksioma separasi penuh selain bila diminta.</p>
  <h4>Keterkaitan</h4><p>Mensintesis seluruh materi Bab 2–11 dalam bentuk evaluasi menyeluruh. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan (ℝ, τ_p) Lindelöf hanya karena ia memiliki satu titik padat {p}.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita memilih basis hemat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan pemodelan kontekstual mengenai efisiensi representasi data topologis: memilih basis dan himpunan padat terkecil untuk menghemat memori, bandwidth aproksimasi, dan jumlah sensor. Rujukan utama bab: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <details>
  <summary><h3>A. Diskritisasi sensor suhu kontinu pada sebuah batang logam</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15A adalah Diskritisasi sensor suhu kontinu pada sebuah batang logam dalam kerangka soal cerita memilih basis hemat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan pemilihan titik ukur rasional sebagai himpunan padat terhitung D pada domain kontinu [0, L].</p>
  <h4>Poin bahasan</h4><p>Interpretasi fisik: karena profil suhu T: [0, L] → ℝ kontinu dan ℝ Hausdorff, nilai suhu di seluruh batang ditentukan oleh nilainya di himpunan padat D (Bab 5E). Perbandingan antara pendekatan teoretis (D = ℚ ∩ [0, L]) dengan pendekatan hingga (ε-jaring pada ruang kompak).</p>
  <h4>Definisi &amp; notasi</h4><p>ε-jaring (ε-net): himpunan hingga F ⊆ X sehingga ∀x ∈ X, ∃a ∈ F dengan d(x, a) &lt; ε.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan hemat titik: jika T adalah fungsi Lipschitz dengan konstanta K (|T(x) - T(y)| ≤ K|x - y|) dan toleransi galat suhu δ, maka dibutuhkan jarak antar-sensor maksimum h = 2δ/K, sehingga jumlah sensor hingga N = ⌈L K / (2δ)⌉.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal L = 10 m, K = 5 °C/m, dan toleransi δ = 0,25 °C. Maka h = 0,1 m dan cukup N = 100 sensor (jauh dari tak hingga, dan bila δ diperkecil terus maka gabungan seluruh jaringan untuk δ = 1/n membentuk himpunan padat terhitung). Latihan: hitung ulang N bila profil suhu diukur pada pelat persegi [0, 4] × [0, 3] dengan metrik Euklides.</p>
  <h4>Batas Cakupan</h4><p>Ini adalah analogi pemodelan yang menghubungkan kepadatan dan kekompakan total; sensor fisik selalu berhingga, bukan benar-benar ℵ₀.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 5E dan Bab 9D dengan aplikasi fisika/rekayasa. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas kisi persegi tanpa memperhatikan bahwa diagonal kisi memiliki jarak maksimum h√2/2 ke titik tengah sel.</p>
  </details>
  <details>
  <summary><h3>B. Pengkodean peta wilayah dengan basis persegi dyadik (Quadtree)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15B adalah Pengkodean peta wilayah dengan basis persegi dyadik (Quadtree) dalam kerangka soal cerita memilih basis hemat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur pohon quadtree sebagai realisasi algoritmik dari basis terhitung kotak dyadik di ℝ².</p>
  <h4>Poin bahasan</h4><p>Hubungan antara refinement sel quadtree pada kedalaman n dan basis terhitung ℬ = {(k/2^n, (k+1)/2^n) × (m/2^n, (m+1)/2^n)}. Mengapa setiap wilayah terbuka dapat diaproksimasi dari dalam oleh gabungan terhitung kotak dyadik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedalaman n membagi persegi satuan [0, 1]² menjadi 4^n subpersegi berukuran sisi 2^{-n}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penaksiran ukuran basis: untuk resolusi minimum 2^{-N}, jumlah total sel pada tingkat N adalah 4^N, dan jumlah seluruh node pohon hingga tingkat N adalah (4^{N+1} - 1) / 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 8 (resolusi sisi 1/256), dibutuhkan paling banyak 65.536 sel daun. Seluruh himpunan kotak terbuka dyadik lintas semua n ∈ ℕ tetap terhitung sehingga membangun basis C₂ bagi ℝ². Latihan: tentukan batas kedalaman N yang dibutuhkan agar diameter setiap sel dyadik &lt; 0,01.</p>
  <h4>Batas Cakupan</h4><p>Aspek implementasi struktur data dan kompresi citra berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 14A (basis dyadik) dengan aplikasi pemetaan digital. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa kotak dyadik tertutup saling berbagi sisi sehingga perlu perhatian terhadap himpunan batas saat membentuk basis terbuka.</p>
  </details>
  <details>
  <summary><h3>C. Pencarian jadwal/frekuensi dengan liputan Lindelöf</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15C adalah Pencarian jadwal/frekuensi dengan liputan Lindelöf dalam kerangka soal cerita memilih basis hemat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan penghematan jumlah pemancar atau jadwal pengujian untuk menutup domain operasi tak terbatas dengan subliputan terhitung.</p>
  <h4>Poin bahasan</h4><p>Jika domain kerja D ⊆ ℝⁿ bersifat tak kompak tetapi σ-kompak (misalnya lintasan tak berhingga waktu [0, ∞)), tidak mungkin ditutup oleh berhingga jendela uji, tetapi masih bisa ditutup oleh terhitung jendela uji (sifat Lindelöf).</p>
  <h4>Definisi &amp; notasi</h4><p>Liputan jendela waktu {I_t : t ∈ [0, ∞)} dengan I_t = (t - r(t), t + r(t)) dan r(t) &gt; 0.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemangkasan: terapkan Teorema Lindelöf pada [0, ∞) untuk memilih barisan terhitung titik pusat {t_n} sehingga ⋃ I_{t_n} = [0, ∞). Pada setiap segmen kompak [0, T], potong lagi menjadi subliputan hingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal jendela pemantauan memiliki radius r(t) = 1/(1 + t) yang menyusut seiring waktu (tidak ada radius seragam positif!). Pada [0, 5], kita tetap dapat menutup seluruh interval dengan berhingga jendela karena kompak; pada [0, ∞), kita wajib memakai terhitung jendela. Latihan: bangun secara eksplisit barisan titik t_n untuk r(t) = 1/2 sehingga setiap titik di [0, ∞) terliput dengan tumpang tindih minimal.</p>
  <h4>Batas Cakupan</h4><p>Optimasi penjadwalan nyata (mixed-integer programming) berada di cabang Riset Operasi.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan peran operasional sifat Lindelöf dari Bab 6A. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa bila radius r(t) menyusut mendekati 0, maka interval kompak [0, T] tidak lagi dapat ditutup berhingga jendela.</p>
  </details>
  <details>
  <summary><h3>D. Aproksimasi sinyal kontinu dengan polinomial dan deret Fourier</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15D adalah Aproksimasi sinyal kontinu dengan polinomial dan deret Fourier dalam kerangka soal cerita memilih basis hemat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan separabilitas C([0, 1]) dan L²([0, 2π]) untuk mereduksi sinyal tak berhingga dimensi menjadi daftar koefisien terhitung.</p>
  <h4>Poin bahasan</h4><p>Perbandingan basis kontinu dengan basis terhitung ℚ[x] di C([0, 1]) dan basis ortonormal {e^{inx} : n ∈ ℤ} di L²([0, 2π]). Alasan mengapa sinyal di B([0, 1]) (hanya terbatas, tidak kontinu) tidak bisa dikodekan dengan skema yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien Fourier rasional-kompleks: a_n + i b_n dengan a_n, b_n ∈ ℚ; jumlah berhingga suku menghasilkan himpunan padat terhitung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi error: pada C([0, 1]), galat seragam ‖f - P_N‖_∞ → 0 untuk polinomial terhitung; pada ruang ℓ^∞ atau B([0, 1]), gagalnya separabilitas (Bab 14B) menghalangi adanya kamus sinyal terhitung yang mampu mendekati semua sinyal dalam toleransi ε &lt; 1/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila 100 parameter koefisien dipilih dari ℚ dengan presisi 16 bit, jumlah sinyal representatif berhingga namun kerapatannya menjamin setiap sinyal kontinu dalam kelas Lipschitz tertentu teraproksimasi dengan akurat. Latihan: jelaskan secara topologis mengapa separabilitas ℓ² memungkinkan kompresi sinyal berenergi hingga.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teorema sampling Nyquist–Shannon secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7B–7C dengan rekayasa sinyal digital. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap kelas fungsi terbatas di [0, 1] bersifat separable terhadap norm supremum.</p>
  </details>
  <details>
  <summary><h3>E. Batas desain: kapan model menuntut parameter tak terhitung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 15E adalah Batas desain: kapan model menuntut parameter tak terhitung dalam kerangka soal cerita memilih basis hemat. Rujukan utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis skenario pemodelan (seperti pemilihan strategi kontinu atau topologi arah batas bawah) di mana basis hemat terhitung tidak mungkin eksis.</p>
  <h4>Poin bahasan</h4><p>Contoh: ruang fungsi sembarang ℝ^{[0,1]} dengan topologi konvergensi titik (tidak C₁) atau ruang strategi dengan perubahan diskrit sensitif kiri-kanan (mirip ℝ_ℓ, tidak C₂). Penjelasan kapan desainer harus melonggarkan toleransi atau mempersempit domain.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghalang: |ℬ| ≥ 𝔠 pada ℝ_ℓ atau kegagalan C₁ pada ℝ^{[0,1]}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnosis desain: (1) uji apakah domain/ruang keadaan bersifat metrik separable; (2) bila tidak, identifikasi sifat mana yang gagal (C₁, separable, atau Lindelöf); (3) persempit ruang fungsi (misalnya ke fungsi kontinu atau Lipschitz) agar separabilitas pulih.</p>
  <h4>Contoh &amp; latihan</h4><p>Pengguna ingin membuat tabel lookup terhitung untuk mendekati semua fungsi indikator χ_{[t, 1]} (t ∈ [0, 1]) dalam norm supremum. Karena ‖χ_{[t₁,1]} - χ_{[t₂,1]}‖_∞ = 1 untuk t₁ ≠ t₂, ruang tersebut gagal separable dan tabel lookup tersebut mustahil dibuat! Latihan: usulkan modifikasi norm (misalnya L¹ atau L²) agar keluarga fungsi indikator tersebut menjadi separable.</p>
  <h4>Batas Cakupan</h4><p>Analisis masalah optimasi tak hingga dimensi penuh berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan batas tegas antara yang mungkin dan mustahil diaproksimasi. Sumber utama: Munkres (2000) §30 &amp; §32; Willard (2004) §16 &amp; §23.</p>
  <h4>Kesalahan umum</h4><p>Mencari perbaikan algoritma untuk membuat tabel aproksimasi terhitung pada ruang yang secara teoretis memang non-separable.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir ukuran basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan cara menaksir kardinalitas basis terkecil (bobot w(X)), kepadatan d(X), dan karakter lokal χ(X) secara kuantitatif, termasuk kasus bobot tak terhitung ℵ₁ dan 𝔠. Rujukan utama bab: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <details>
  <summary><h3>A. Definisi bobot, kepadatan, karakter, dan selularitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16A adalah Definisi bobot, kepadatan, karakter, dan selularitas dalam kerangka menaksir ukuran basis. Rujukan utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memformalkan empat fungsi kardinal utama ruang topologi dan relasi ketaksamaan dasarnya.</p>
  <h4>Poin bahasan</h4><p>Definisi: w(X) = min{|ℬ| : ℬ basis X}, d(X) = min{|D| : cl(D) = X}, c(X) = sup{|𝒰| : 𝒰 terbuka tak kosong saling asing}, χ(x, X) = min{|ℬ_x| : ℬ_x basis lokal di x}, χ(X) = sup_{x∈X} χ(x, X).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi infimum/minimum: dalam literatur cardinals topologi, sering diambil nilai minimum ≥ ℵ₀ (bila ruang tak berhingga) agar ketaksamaan kardinal tidak terganggu kasus berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketaksamaan baku: (1) χ(X) ≤ w(X); (2) c(X) ≤ d(X) ≤ w(X); (3) pada ruang metrik, c(X) = d(X) = w(X) dan χ(X) ≤ ℵ₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_std: χ = d = c = w = ℵ₀. Pada (ℝ, τ_d): χ = ℵ₀ (atau 1), tetapi c = d = w = 𝔠. Latihan: hitung keempat fungsi kardinal tersebut untuk ruang diskrit dengan kardinalitas ℵ₁.</p>
  <h4>Batas Cakupan</h4><p>Fungsi kardinal lanjutan seperti pseudocharacter ψ(X), tightness t(X), dan network weight nw(X) tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Memperluas diskusi ringkas dari Bab 11D menjadi prosedur taksiran formal. Sumber utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menganggap χ(X) selalu menjadi batas atas bagi d(X).</p>
  </details>
  <details>
  <summary><h3>B. Teknik membuktikan batas atas w(X) ≤ κ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16B adalah Teknik membuktikan batas atas w(X) ≤ κ dalam kerangka menaksir ukuran basis. Rujukan utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih konstruksi satu basis eksplisit ℬ dan menghitung batas atas kardinalitasnya.</p>
  <h4>Poin bahasan</h4><p>Aturan aritmetik kardinal tak hingga dalam ZFC: κ + λ = max(κ, λ), κ · λ = max(κ, λ), dan |κ^{kurang dari ω}| = κ untuk κ ≥ ℵ₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ruang metrik dengan d(X) = κ, basis ℬ = {B_d(a, 1/n) : a ∈ D, n ∈ ℕ} memberi w(X) ≤ κ · ℵ₀ = κ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur batas atas produk: untuk X = ∏_{i ∈ I} X_i dengan |I| = λ dan w(X_i) ≤ κ (κ, λ ≥ ℵ₀), jumlah pilihan berhingga koordinat adalah λ, tiap koordinat memiliki ≤ κ pilihan basis, sehingga w(X) ≤ λ · κ = max(λ, κ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang {0, 1}^ℝ: |I| = 𝔠 dan w({0,1}) = 2, sehingga w({0, 1}^ℝ) ≤ 𝔠. Pada ℝ_ℓ: basis {[a, b) : a &lt; b} punya kardinalitas 𝔠 · 𝔠 = 𝔠, sehingga w(ℝ_ℓ) ≤ 𝔠. Latihan: tentukan batas atas w(X) untuk produk tak terhitung [0, 1]^{[0,1]}.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus kardinal singular atau aksioma di luar ZFC.</p>
  <h4>Keterkaitan</h4><p>Menjadi separuh pertama (batas atas) dalam penentuan nilai tepat w(X). Sumber utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa jumlah subhimpunan berhingga dari himpunan berukuran 𝔠 lebih besar dari 𝔠.</p>
  </details>
  <details>
  <summary><h3>C. Teknik membuktikan batas bawah w(X) ≥ κ</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16C adalah Teknik membuktikan batas bawah w(X) ≥ κ dalam kerangka menaksir ukuran basis. Rujukan utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih pembuktian batas bawah bobot melalui selularitas c(X), kepadatan d(X), jumlah titik |X|, atau pemetaan injektif ke sembarang basis.</p>
  <h4>Poin bahasan</h4><p>Empat alat batas bawah: (1) w(X) ≥ c(X); (2) w(X) ≥ d(X); (3) untuk T₀, |X| ≤ 2^{w(X)} sehingga w(X) ≥ log|X|; (4) argumen elemen terkecil/terisolasi langsung terhadap sembarang basis ℬ.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila w(X) = κ dan X Hausdorff, maka |X| ≤ 2^κ dan |τ| ≤ 2^κ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kombinasi batas atas dan bawah (teorema apit kardinal): bila kita berhasil menunjukkan w(X) ≤ κ dan w(X) ≥ κ, maka nilai tepat w(X) = κ terbukti.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ_ℓ: batas atas w(ℝ_ℓ) ≤ 𝔠 (16B) dan batas bawah w(ℝ_ℓ) ≥ 𝔠 (Bab 4B, injeksi x ↦ B_x) ⇒ w(ℝ_ℓ) = 𝔠. Pada ruang ordinal [0, ω₁): himpunan interval penerus {(λ, λ+2)} berjumlah ℵ₁ saling asing memberi c([0, ω₁)) ≥ ℵ₁ ⇒ w([0, ω₁)) ≥ ℵ₁; karena basis {(α, β) : α &lt; β &lt; ω₁} berukuran ℵ₁, maka w([0, ω₁)) = ℵ₁. Latihan: buktikan nilai tepat w(ℓ^∞) = 𝔠.</p>
  <h4>Batas Cakupan</h4><p>Batas bawah menggunakan sifat ruang khusus seperti cardinal invariants pada βℕ tidak dibahas penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi 16B untuk menghasilkan nilai eksak fungsi kardinal. Sumber utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Hanya membuktikan w(X) ≤ 𝔠 lalu mengklaim w(X) = 𝔠 tanpa memberikan argumen batas bawah.</p>
  </details>
  <details>
  <summary><h3>D. Taksiran ukuran basis untuk ruang hasil kali dan subruang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16D adalah Taksiran ukuran basis untuk ruang hasil kali dan subruang dalam kerangka menaksir ukuran basis. Rujukan utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aritmetik bobot pada gabungan, subruang, dan produk ruang topologi.</p>
  <h4>Poin bahasan</h4><p>Sifat monoton: Y ⊆ X ⇒ w(Y) ≤ w(X). Gabungan: w(⋃_{i ∈ I} A_i) ≤ |I| · sup w(A_i) (ketika ruang sudah terkomposisi secara terbuka/lokal baik; untuk gabungan biasa, ketaksamaan w(⋃_{i ∈ I} A_i) ≤ |I| · sup_{i ∈ I} w(A_i) tidak selalu berlaku secara umum, tetapi berlaku untuk bobot jaringan: nw(⋃_{i ∈ I} A_i) ≤ |I| · sup_{i ∈ I} nw(A_i)). Produk: w(∏_{i ∈ I} X_i) = max(|I|, sup_{i ∈ I} w(X_i)) apabila tiap X_i non-indiscreet (memuat minimal satu terbuka nontrivial).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tiap X_i memuat terbuka tak kosong nontrivial U_i ≠ X_i, maka setiap silinder π_i⁻¹(U_i) memaksa basis produk berukuran ≥ |I|.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi w(∏ X_i) ≥ |I|: anggap X_i adalah T₀ dengan minimal 2 titik (memuat U_i, V_i berbeda). Untuk tiap i ∈ I, himpunan terbuka π_i⁻¹(U_i) berbeda dari yang lain dan tak bisa dibangun tanpa elemen basis yang membatasi koordinat i; karena tiap elemen basis hanya membatasi berhingga koordinat, dibutuhkan ≥ |I| elemen basis (untuk |I| ≥ ℵ₀).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan rumus produk ini, w({0, 1}^ℝ) = max(𝔠, 2) = 𝔠 dan w(ℝ^ℝ) = max(𝔠, ℵ₀) = 𝔠. Latihan: hitung nilai tepat w(X) untuk X = ℝ_ℓ × [0, 1]^ℕ dan X = [0, ω₁) × ℝ_std.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas untuk topologi produk Tychonoff baku, bukan topologi kotak.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif mengapa produk tak terhitung memaksa bobot ruang naik. Sumber utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menulis w(X × Y) = w(X) · w(Y) tanpa memperhatikan apakah keduanya berhingga atau tak terhitung.</p>
  </details>
  <details>
  <summary><h3>E. Studi perbandingan: kapan bobot ℵ₁ berbeda dari 𝔠</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 16E adalah Studi perbandingan: kapan bobot ℵ₁ berbeda dari 𝔠 dalam kerangka menaksir ukuran basis. Rujukan utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan ketelitian kardinal saat bekerja pada ruang yang memiliki bobot ℵ₁ (seperti [0, ω₁)) dibandingkan bobot 𝔠 (seperti ℝ_ℓ), tanpa mengasumsikan Hipotesis Kontinum.</p>
  <h4>Poin bahasan</h4><p>Perbedaan antara ℵ₁ (ordinal tak terhitung pertama) dan 𝔠 = 2^{ℵ₀} (kardinalitas garis real). Dalam ZFC saja, ℵ₁ ≤ 𝔠 tetapi kesamaan ℵ₁ = 𝔠 (CH) bersifat independen.</p>
  <h4>Definisi &amp; notasi</h4><p>w([0, ω₁)) = ℵ₁; w(ℝ_ℓ) = 𝔠; w((ℝ, τ_d)) = 𝔠.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penulisan aman ZFC: jangan pernah menulis 'tak terhitung ⇒ berukuran 𝔠'. Gunakan ℵ₁ untuk [0, ω₁) dan 𝔠 untuk ℝ atau 𝒫(ℕ).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang [0, ω₁), setiap himpunan terbuka terbatas dan setiap basis lokal di α &lt; ω₁ berukuran terhitung, namun bobot global tepat ℵ₁. Pada ℝ_ℓ, bobot global tepat 𝔠. Jika ¬CH berlaku, maka w([0, ω₁)) = ℵ₁ &lt; 𝔠 = w(ℝ_ℓ). Latihan: tentukan fungsi kardinal w, d, c untuk ruang ordinal [0, ω₁].</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aksioma Martin (MA) atau teknik forcing.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian logis ZFC yang telah ditekankan sejak Bab 1A. Sumber utama: Engelking (1989) §1.5, §3.8 &amp; §4.1; Willard (2004) §16 &amp; §23; Steen &amp; Seebach (1995).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ukuran himpunan tak terhitung pertama ℵ₁ dengan kardinalitas kontinu 𝔠 secara otomatis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Keterbilangan dan metrisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani aksioma keterbilangan dengan teori metrisabilitas: membuktikan bahwa T₃ + C₂ cukup untuk metrisasi (Teorema Urysohn), membandingkannya dengan kondisi metrisasi umum (Nagata–Smirnov), dan menunjukkan ruang metrik non-separable. Rujukan utama bab: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <details>
  <summary><h3>A. Peran keterbilangan dalam Teorema Metrisasi Urysohn</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17A adalah Peran keterbilangan dalam Teorema Metrisasi Urysohn dalam kerangka keterbilangan dan metrisasi. Rujukan utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan kerangka bukti Teorema Metrisasi Urysohn: setiap ruang regular, T₁, dan C₂ bersifat metrisabel.</p>
  <h4>Poin bahasan</h4><p>Rangkaian tiga bab buku rumpun 04: T₃ + C₂ ⇒ T₄ (Bab 10B) ⇒ keluarga terhitung fungsi Urysohn {f_n: X → [0, 1]} (Buku 16) ⇒ pembenaman ke kubus Hilbert [0, 1]^ℕ (Bab 7C) ⇒ metrisabel!</p>
  <h4>Definisi &amp; notasi</h4><p>Pembenaman Urysohn: F: X → [0, 1]^ℕ, F(x) = (f₁(x), f₂(x), f₃(x), …).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ringkas pembuktian: (1) pilih semua pasangan (B_n, B_m) dari basis terhitung ℬ yang memenuhi cl(B_n) ⊆ B_m; jumlah pasangan ini terhitung; (2) karena X normal (T₄), untuk tiap pasangan terapkan Lemma Urysohn guna menghasilkan fungsi kontinu f_{n,m}: X → [0, 1] bernilai 1 pada cl(B_n) dan 0 di luar B_m; (3) definisikan F(x) = (f_{n,m}(x)); (4) buktikan keluarga {f_{n,m}} memisahkan titik dari himpunan tertutup; (5) oleh Teorema Pembenaman Munkres §34, F adalah pembenaman homeomorfik ke subruang metrik [0, 1]^ℕ.</p>
  <h4>Contoh &amp; latihan</h4><p>Aplikasi cepat: setiap manifold topologi (Hausdorff, lokal Euklides, C₂) bersifat lokal kompak Hausdorff ⇒ regular ⇒ T₃ + C₂ ⇒ otomatis metrisabel! Latihan: tunjukkan bagaimana metrik d(x, y) = ∑_{k=1}^∞ 2^{-k} |f_k(x) - f_k(y)| langsung didefinisikan dari keluarga fungsi Urysohn tersebut.</p>
  <h4>Batas Cakupan</h4><p>Teorema lengkap metrisasi non-separable (Nagata–Smirnov dan Bing) dibahas penuh di Buku 18.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh rangkaian Buku 15, 16, dan 17 menjadi satu teorema puncak topologi umum. Sumber utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Melupakan langkah bahwa setiap titik x ∈ U ∈ τ harus punya B_n, B_m ∈ ℬ dengan x ∈ B_n ⊆ cl(B_n) ⊆ B_m ⊆ U (di sinilah regularitas dipakai secara esensial!).</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi ruang metrik separable</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17B adalah Karakterisasi ruang metrik separable dalam kerangka keterbilangan dan metrisasi. Rujukan utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ekuivalensi penuh: ruang topologi X bersifat metrisabel dan separable jika dan hanya jika X adalah T₃ dan C₂.</p>
  <h4>Poin bahasan</h4><p>Arah (⇒): metrisabel ⇒ T₃; metrisabel + separable ⇒ C₂ (Bab 4C). Arah (⇐): T₃ + C₂ ⇒ metrisabel (Urysohn) dan C₂ ⇒ separable (Bab 4A).</p>
  <h4>Definisi &amp; notasi</h4><p>Metrisabel separable ⇔ T₃ ∧ C₂ ⇔ dapat dibenamkan ke kubus Hilbert [0, 1]^ℕ.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek diagnostik: untuk memeriksa apakah X merupakan ruang metrik separable, cukup cek T₁, regular, dan keberadaan basis terhitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Garis Sorgenfrey ℝ_ℓ adalah T₃ dan separable tetapi gagal C₂ ⇒ bukan ruang metrik separable (sehingga tidak metrisabel sama sekali!). Latihan: buktikan bahwa setiap subruang dari ruang metrik separable tetap metrik separable.</p>
  <h4>Batas Cakupan</h4><p>Konsep ruang Polak (metrisabel separable lengkap) dibahas sebagai penutup di 17E.</p>
  <h4>Keterkaitan</h4><p>Menjadi akibat langsung yang paling sering digunakan dari Teorema Metrisasi Urysohn. Sumber utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa T₃ + separable sudah cukup untuk metrisasi (terbantahkan oleh ℝ_ℓ dan bidang Moore Γ).</p>
  </details>
  <details>
  <summary><h3>C. Ruang metrik non-separable dan kegagalan syarat C₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17C adalah Ruang metrik non-separable dan kegagalan syarat C₂ dalam kerangka keterbilangan dan metrisasi. Rujukan utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa C₂ hanya syarat CUKUP (bukan perlu) bagi metrisabilitas, melalui contoh ruang metrik yang tidak C₂.</p>
  <h4>Poin bahasan</h4><p>Contoh: ruang diskrit tak terhitung (ℝ, d_diskrit), ruang barisan ℓ^∞, dan ruang landak (hedgehog space) J(κ) untuk κ lebih dari ℵ₀. Semuanya metrisabel namun gagal C₂, gagal separable, dan gagal Lindelöf.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang landak J(κ): gabungan κ salinan [0, 1] yang titik nolnya disatukan, dengan metrik d((t, α), (s, α)) = |t - s| dan d((t, α), (s, β)) = t + s untuk α ≠ β.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi J(κ) metrisabel namun tidak C₂ untuk κ &gt; ℵ₀: (1) periksa ketaksamaan segitiga pada tiga titik di jari-jari berbeda; (2) himpunan bola terbuka B((1, α), 1/2) = (1/2, 1] × {α} berjumlah κ saling asing sehingga gagal ccc ⇒ gagal C₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Bahkan pada ruang metrik, kita tidak pernah boleh memakai kegagalan C₂ untuk menolak metrisabilitas! Yang boleh dipakai untuk menolak metrisabilitas adalah kegagalan C₁, kegagalan T₄, atau separable namun gagal C₂. Latihan: buktikan bahwa setiap ruang metrik (bahkan yang tak separable) tetap bersifat C₁ dan normal (T₄).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi penuh Nagata–Smirnov untuk metrisasi ruang non-separable diserahkan ke Buku 18.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan logika paling umum saat menerapkan Teorema Metrisasi Urysohn. Sumber utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Menulis 'karena ruang ini tidak C₂, maka ruang ini tidak metrisabel' tanpa terlebih dahulu membuktikan ia separable!</p>
  </details>
  <details>
  <summary><h3>D. Peran basis σ-lokal berhingga sebagai generalisasi C₂</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17D adalah Peran basis σ-lokal berhingga sebagai generalisasi C₂ dalam kerangka keterbilangan dan metrisasi. Rujukan utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan pratinjau konseptual bagaimana C₂ diperlemah menjadi basis σ-lokal berhingga untuk menghasilkan syarat perlu dan cukup metrisasi (Teorema Nagata–Smirnov).</p>
  <h4>Poin bahasan</h4><p>Perbandingan definisi: basis terhitung ℬ = ⋃_{n=1}^∞ {B_n} (tiap lapisan hanya satu himpunan) vs basis σ-lokal berhingga ℬ = ⋃_{n=1}^∞ ℬ_n (tiap lapisan ℬ_n bersifat lokal berhingga).</p>
  <h4>Definisi &amp; notasi</h4><p>Keluarga 𝒜 disebut lokal berhingga (locally finite) bila ∀x ∈ X, ∃U ∈ τ memuat x sehingga {A ∈ 𝒜 : A ∩ U ≠ ∅} berhingga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji banding cepat: setiap basis terhitung jelas σ-lokal berhingga (tetapkan ℬ_n = {B_n}). Untuk ruang diskrit tak terhitung (ℝ, τ_d), ℬ₁ = {{x} : x ∈ ℝ} sudah lokal berhingga sehingga punya basis σ-lokal berhingga meski tidak C₂!</p>
  <h4>Contoh &amp; latihan</h4><p>Teorema Nagata–Smirnov menyatakan: X metrisabel ⇔ X regular, T₁, dan memiliki basis σ-lokal berhingga. Latihan: buktikan secara langsung bahwa ruang diskrit tak terhitung memiliki basis σ-lokal berhingga.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian lengkap Nagata–Smirnov dan Teorema Metrisasi Bing merupakan fokus utama Buku 18.</p>
  <h4>Keterkaitan</h4><p>Berfungsi sebagai jembatan langsung dari Buku 17 ke Buku 18 dalam rumpun 04. Sumber utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap basis yang merupakan gabungan terhitung dari keluarga saling asing otomatis memenuhi syarat lokal berhingga.</p>
  </details>
  <details>
  <summary><h3>E. Pratinjau ruang Polak dan teorema kategori Baire</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 17E adalah Pratinjau ruang Polak dan teorema kategori Baire dalam kerangka keterbilangan dan metrisasi. Rujukan utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan sifat metrisabel separable lengkap (ruang Polak) dengan kegunaannya dalam analisis, probabilitas, dan teori ukuran.</p>
  <h4>Poin bahasan</h4><p>Definisi ruang Polak (completely metrizable dan separable). Contoh: ℝⁿ, ℓ^p (1 ≤ p kurang dari ∞), C([0, 1]), kubus Hilbert [0, 1]^ℕ, dan ruang irasional ℝ \ ℚ (yang homeomorfik ke ℕ^ℕ!).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Alexandroff: subruang Y dari ruang metrik lengkap X bersifat completely metrizable ⇔ Y adalah himpunan G_δ di X.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi cepat ℝ \ ℚ Polak: karena ℝ \ ℚ = ⋂_{q ∈ ℚ} (ℝ \ {q}), ia adalah irisan terhitung himpunan terbuka di ruang lengkap ℝ, sehingga completely metrizable dan separable (karena subruang ruang C₂ tetap C₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebaliknya, ruang rasional ℚ tidak completely metrizable (sebab oleh Teorema Kategori Baire, gabungan terhitung singleton tertutup berinterior kosong tidak dapat menutup ruang metrik lengkap!). Latihan: buktikan bahwa ℚ bukan himpunan G_δ di ℝ menggunakan Teorema Kategori Baire.</p>
  <h4>Batas Cakupan</h4><p>Teori ukuran Borel pada ruang Polak dan teori himpunan deskriptif berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan prospek keterbilangan dalam matematika modern. Sumber utama: Munkres (2000) §34; Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa himpunan ℝ \ ℚ tidak dapat diberi metrik lengkap hanya karena metrik standar |x - y| padanya tidak lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus aksioma pada topologi urutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh perangkat Bab 1–17 pada kelas ruang topologi urutan linear (LOTS): memetakan sifat C₁, C₂, separable, Lindelöf, dan metrisabilitas pada garis real, garis panjang, ordinal, persegi leksikografis, dan garis Suslin. Rujukan utama bab: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <details>
  <summary><h3>A. Ciri umum topologi urutan linear (LOTS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18A adalah Ciri umum topologi urutan linear (LOTS) dalam kerangka kajian kasus aksioma pada topologi urutan. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan sifat separasi dan keterbilangan dasar yang otomatis dimiliki setiap ruang topologi urutan linear (X, &lt;).</p>
  <h4>Poin bahasan</h4><p>Semua LOTS bersifat Hausdorff (bahkan T₄/T₅!). Karakterisasi C₁: x memenuhi C₁ bila tidak ada urutan monoton tak terhitung menuju x dari kiri atau kanan (misalnya tidak ber-kofinalitas ω₁). Peran himpunan lompatan (gaps/jumps).</p>
  <h4>Definisi &amp; notasi</h4><p>Interval terbuka urutan: (a, b) = {x ∈ X : a &lt; x &lt; b}, serta sinar (a, →) dan (←, b). Lompatan (jump): pasangan a &lt; b dengan (a, b) = ∅.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji lompatan untuk separabilitas: dalam LOTS yang separable dengan padat D, setiap pasangan lompatan (a, b) yang berjenis tertentu harus memuat a atau b dalam D. Lebih tepat: jumlah lompatan paling banyak terhitung!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada [0, ω₁], setiap titik α &lt; ω₁ memiliki basis lokal terhitung (memenuhi C₁), sedangkan ω₁ gagal C₁ karena kofinalitasnya adalah ω₁ &gt; ℵ₀. Latihan: buktikan bahwa setiap LOTS selalu Hausdorff menggunakan kasus ada/tidaknya titik di antara x &lt; y.</p>
  <h4>Batas Cakupan</h4><p>Teori umum GO-space (generalized ordered spaces, seperti ℝ_ℓ) cukup dibandingkan seperlunya.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan untuk studi kasus spesifik pada 18B–18E. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ℝ_ℓ adalah LOTS; sebenarnya ℝ_ℓ adalah GO-space (subruang dari LOTS ℝ × {0, 1}_lex).</p>
  </details>
  <details>
  <summary><h3>B. Kasus 1: Persegi leksikografis [0, 1]²_lex</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18B adalah Kasus 1: Persegi leksikografis [0, 1]²_lex dalam kerangka kajian kasus aksioma pada topologi urutan. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis secara menyeluruh ruang urutan kompak, Hausdorff, terhubung, dan C₁ yang gagal separable dan gagal C₂.</p>
  <h4>Poin bahasan</h4><p>Daftar sifat: kompak (sehingga Lindelöf), terhubung, T₅, C₁, gagal ccc, gagal separable, gagal C₂, gagal metrisabel. Pembuktian batas atas bobot w = 𝔠 dan batas bawah c = 𝔠.</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan leksikografis: (a, b) &lt;_lex (c, d) ⇔ a &lt; c ∨ (a = c ∧ b &lt; d).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi C₁ di tiga kasus titik: (1) titik tengah (x, y) dengan 0 &lt; y &lt; 1 memakai {(x, y - 1/n) &lt; · &lt; (x, y + 1/n)}; (2) titik dasar (x, 0) dengan x &gt; 0 memakai {(x - 1/n, 1) &lt; · &lt; (x, 1/n)}; (3) titik puncak (x, 1) dengan x &lt; 1 memakai {(x, 1 - 1/n) &lt; · &lt; (x + 1/n, 0)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Taksiran kardinal: himpunan I_x = {x} × (0, 1) menghasilkan 𝔠 terbuka saling asing ⇒ c = 𝔠 ⇒ d = 𝔠 ⇒ w = 𝔠 (karena |X| = 𝔠 dan w ≤ 𝔠). Latihan: buktikan bahwa [0, 1]²_lex memiliki supremum untuk setiap subhimpunan tak kosong (sehingga kompak menurut teorema kekompakan LOTS).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas versi kubus leksikografis [0, 1]^n_lex untuk n ≥ 3 secara rinci.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 14D dan Bab 16 dalam satu studi kasus lengkap. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa kompak + C₁ + terhubung pada topologi urutan sudah cukup untuk menjamin metrisabilitas.</p>
  </details>
  <details>
  <summary><h3>C. Kasus 2: Garis panjang tertutup L⁺ dan terbuka L</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18C adalah Kasus 2: Garis panjang tertutup L⁺ dan terbuka L dalam kerangka kajian kasus aksioma pada topologi urutan. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis garis panjang sebagai manifold lokal Euklides 1-dimensi yang gagal C₂, gagal Lindelöf, dan gagal separable.</p>
  <h4>Poin bahasan</h4><p>Konstruksi: L⁺ = ([0, ω₁) × [0, 1)) ∪ {(ω₁, 0)} dengan urutan leksikografis (tanpa titik awal bila terbuka). Sifat L: lokal Euklides 1D, Hausdorff, T₅, C₁, kompak terhitung, gagal Lindelöf, gagal separable, gagal C₂, gagal metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap segmen awal [0, (α, t)) untuk α &lt; ω₁ homeomorfik dengan [0, 1) sehingga terukur dan metrisabel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti L gagal Lindelöf: bentuk liputan terbuka {U_α : α &lt; ω₁} dengan U_α = [0, (α, 0)). Karena setiap himpunan terhitung ordinal terhitung terbatas di atas oleh β &lt; ω₁, tidak ada subliputan terhitung yang dapat menutupi seluruh L.</p>
  <h4>Contoh &amp; latihan</h4><p>Perhatikan kontras: L lokal Euklides 1D dan C₁ (bahkan kompak terhitung!), tetapi tidak Lindelöf dan tidak C₂, inilah alasan utama definisi manifold standar mewajibkan C₂! Latihan: periksa apakah L memenuhi ccc (petunjuk: perhatikan himpunan {(α, 0) &lt; · &lt; (α, 1)} untuk tiap α &lt; ω₁!).</p>
  <h4>Batas Cakupan</h4><p>Struktur diferensial (smooth structures) pada garis panjang berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Mempertegas pratinjau manifold di Bab 3E dan interaksi ordinal di Bab 8D. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa setiap ruang yang lokal homeomorfik dengan ℝ dapat dipisahkan dengan basis terhitung.</p>
  </details>
  <details>
  <summary><h3>D. Kasus 3: Produk dan subruang urutan (ℝ_ℓ sebagai GO-space)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18D adalah Kasus 3: Produk dan subruang urutan (ℝ_ℓ sebagai GO-space) dalam kerangka kajian kasus aksioma pada topologi urutan. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterkaitan antara garis Sorgenfrey ℝ_ℓ dengan LOTS dua-salinan ℝ × {0, 1}_lex untuk memahami mengapa ℝ_ℓ mewarisi banyak sifat baik namun gagal C₂.</p>
  <h4>Poin bahasan</h4><p>LOTS X = ℝ × {0, 1}_lex (Alexandroff double arrow bila dibatasi ke [0, 1] × {0, 1}): himpunan A = ℝ × {1} dengan topologi subruang dari X adalah homeomorfik dengan ℝ_ℓ!</p>
  <h4>Definisi &amp; notasi</h4><p>Subruang ℝ × {1} dalam urutan leksikografis ℝ × {0, 1}_lex: interval terbuka ((x, 0), (y, 0)) ∩ (ℝ × {1}) = [x, y) × {1}.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemanfaatan pembungkusan: setiap ruang LOTS bersifat T₅ (completely normal), sehingga karena T₅ adalah sifat herediter penuh, ℝ_ℓ sebagai subruang LOTS langsung mewarisi sifat T₅ (dan otomatis T₄)! Sementara sifat kompak pada double arrow [0, 1] × {0, 1}_lex tidak turun ke subruang [0, 1)_ℓ, tetapi separabilitas dan C₁ turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Double arrow space [0, 1] × {0, 1}_lex adalah kompak Hausdorff, C₁, separable, namun gagal C₂ (dan gagal metrisabel). Latihan: verifikasi bahwa pemetaan x ↦ (x, 1) dari ℝ_ℓ ke subruang ℝ × {1} ⊆ ℝ × {0, 1}_lex adalah homeomorfisme.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian umum bahwa semua LOTS adalah T₅ dapat dirujuk ke Steen &amp; Seebach (1995) atau Engelking (1989) §1.5.</p>
  <h4>Keterkaitan</h4><p>Menyatukan kajian ℝ_ℓ (Bab 4, 6, 8, 10) dalam payung teori urutan yang elegan. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <h4>Kesalahan umum</h4><p>Menganggap subruang ℝ × {1} gagal Lindelöf karena ia bukan subruang tertutup dari double arrow space; padahal ia tetap hereditarily Lindelöf.</p>
  </details>
  <details>
  <summary><h3>E. Kasus 4: Garis Suslin dan batas independensi ZFC</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab 18E adalah Kasus 4: Garis Suslin dan batas independensi ZFC dalam kerangka kajian kasus aksioma pada topologi urutan. Rujukan utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup buku dengan pandangan luas tentang Masalah Suslin: apakah LOTS terhubung tanpa ujung yang memenuhi ccc pasti homeomorfik dengan ℝ?</p>
  <h4>Poin bahasan</h4><p>Pernyataan Masalah Suslin (1920): jika LOTS (X, kurang dari ) tak kosong, tanpa titik awal/akhir, terhubung, dan memenuhi ccc, apakah X wajib separable (sehingga oleh teorema Cantor isomorfik urutan dengan ℝ)?</p>
  <h4>Definisi &amp; notasi</h4><p>Hipotesis Suslin (SH): tidak ada garis Suslin. Status ZFC (Solovay–Tennenbaum 1971, Jensen 1972): SH independen dari ZFC!</p>
  <h4>Rumus &amp; prosedur</h4><p>Ringkasan posisi teoretis: (1) bila X separable + terhubung + tanpa ujung ⇒ isomorfik dengan ℝ (teorema Cantor); (2) bila X adalah LOTS + terhubung + tanpa ujung + ccc, apakah ia separable? Dalam ZFC, hal ini tidak dapat dibuktikan maupun dibantah!</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai penutup perjalanan buku: kita telah melihat bahwa di ruang metrik, ccc = separable = Lindelöf = C₂; di ruang topologi umum, semuanya terpisah; bahkan di kelas LOTS terhubung yang sangat teratur sekalipun, implikasi ccc ⇒ separable menabrak batas aksioma ZFC itu sendiri! Latihan sintesis: tuliskan esai 1 halaman yang membandingkan peran syarat 'separable' versus 'ccc' pada karakterisasi garis real ℝ.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian independensi (forcing dan pohon Suslin di bawah ◊) berada di cabang Logika Matematika tingkat pascasarjana.</p>
  <h4>Keterkaitan</h4><p>Memberi cakrawala penutup yang utuh bagi seluruh buku 'Aksioma Keterbilangan dan Keterpisahan'. Sumber utama: Steen &amp; Seebach (1995); Willard (2004) §16 &amp; §23; Engelking (1989) §1.5, §3.8 &amp; §4.1; Munkres (2000) §30 &amp; §32.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa garis Suslin telah terbukti eksis atau terbukti mustahil di dalam ZFC baku.</p>
  </details>
</details>
