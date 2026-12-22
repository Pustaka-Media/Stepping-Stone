<h1>Metrik Ekuivalen, Ruang Bagian, dan Ruang Euclidean</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 13. Topologi | Rumpun 01. Ruang Metrik | Berkas: Blueprint Buku 05.md | Level: Sarjana Awal | Struktur: 18 Bab, 92 Subbab (variasi 5–6 subbab per bab).</p>

<p><strong>Tujuan Umum Buku:</strong> Membekali pembaca dengan penguasaan menyeluruh atas ekuivalensi metrik (kuat/bi-Lipschitz, seragam, dan topologis), perbandingan metrik di bidang (d₁, d₂, d_∞, pos Prancis, sungai) dan dimensi n umum, metrik hasil-batas (min(1, d) dan d/(1+d)), subruang metrik beserta sifat keterbukaan dan kelengkapan relatifnya, runtuhnya ekuivalensi norma di dimensi tak hingga (C[0, 1], ℓ¹, ℓ²), serta metrik produk pada ruang barisan R^ω.</p>

<p><strong>Batas Cakupan:</strong> Berfokus pada ekuivalensi metrik, subruang metrik, ruang Euclidean Rⁿ, dan transisi menuju topologi abstrak. Definisi aksioma ruang topologi umum, basis, dan subbasis diserahkan ke Buku 06; konstruksi produk/kuosien umum ke Buku 08; serta teori ruang Banach/Hilbert lengkap ke cabang Analisis Fungsional.</p>

<h2>Daftar Bab Buku 05</h2>
<ol>
  <li>Bab 1: Gagasan metrik ekuivalen (5 subbab)</li>
  <li>Bab 2: Kesetaraan kuat dan lemah (6 subbab)</li>
  <li>Bab 3: Membandingkan metrik pada bidang (5 subbab)</li>
  <li>Bab 4: Bukti kesetaraan metrik (6 subbab)</li>
  <li>Bab 5: Metrik hasil-batas (5 subbab)</li>
  <li>Bab 6: Sifat ruang bagian metrik (5 subbab)</li>
  <li>Bab 7: Jarak standar Euclidean (5 subbab)</li>
  <li>Bab 8: Bola pada dimensi berbeda (5 subbab)</li>
  <li>Bab 9: Contoh berdimensi tak hingga (5 subbab)</li>
  <li>Bab 10: Metrik padanan pada ruang barisan (5 subbab)</li>
  <li>Bab 11: Tabel metrik dan topologinya (5 subbab)</li>
  <li>Bab 12: Kesalahan umum metrik ekuivalen (5 subbab)</li>
  <li>Bab 13: Latihan kesetaraan (5 subbab)</li>
  <li>Bab 14: Latihan ruang bagian (5 subbab)</li>
  <li>Bab 15: Soal cerita pemilihan ukuran jarak kota (5 subbab)</li>
  <li>Bab 16: Menaksir jarak hasil-batas (5 subbab)</li>
  <li>Bab 17: Metrik dan pemodelan jarak (5 subbab)</li>
  <li>Bab 18: Kajian kasus tiga metrik pada bidang yang sama (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan metrik ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan alasan dua fungsi jarak berbeda pada himpunan X yang sama dapat menghasilkan himpunan terbuka, kekonvergenan, dan kekontinuan yang identik.</p>
  <details>
  <summary><h3>A. Motivasi membandingkan dua fungsi jarak berbeda pada X</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu himpunan X dapat diberi beberapa metrik berbeda yang perilaku kedekatannya sama atau bertolak belakang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana satu himpunan X dapat diberi beberapa metrik berbeda yang perilaku kedekatannya sama atau bertolak belakang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep ruang metrik (X, d₁) dan (X, d₂)</li>
    <li>Pertanyaan inti: apakah himpunan terbuka yang dihasilkan sama?</li>
    <li>Contoh kontras metrik Euclidean vs diskrit di R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua metrik d₁ dan d₂ pada himpunan X disebut ekuivalen secara topologis bila menghasilkan koleksi himpunan terbuka yang sama: τ(d₁) = τ(d₂) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan dua metrik d₁, d₂ pada X. 2. Bandingkan bola terbuka B_{d₁}(x, r) dan B_{d₂}(x, s) di sekitar titik x. 3. Periksa apakah setiap bola satu metrik selalu memuat bola metrik lainnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R², metrik Euclidean d₂ dan metrik taksi d₁ menghasilkan himpunan terbuka yang sama; sebaliknya pada R, metrik Euclidean d₂ dan metrik diskrit d_disc berbeda karena {0} terbuka di d_disc tetapi tidak di d₂. Latihan: jelaskan mengapa himpunan (0, 1) tetap terbuka pada d₂ dan d_disc, namun {0} tidak.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum aksioma topologi tanpa metrik ditunda ke Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi ruang metrik (Buku 01–04); menjadi landasan kesetaraan kuat dan lemah pada Bab 2 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua metrik yang memberikan angka jarak berbeda pasti memiliki himpunan terbuka berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Definisi ekuivalensi topologis melalui himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan τ(d₁) = τ(d₂) menggunakan penyertaan bola terbuka timbal-balik di setiap titik x ∈ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan τ(d₁) = τ(d₂) menggunakan penyertaan bola terbuka timbal-balik di setiap titik x ∈ X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi ∀ x ∈ X, ∀ ε > 0, ∃ δ > 0 sehingga B_{d₁}(x, δ) ⊆ B_{d₂}(x, ε)</li>
    <li>Kondisi sebaliknya B_{d₂}(x, δ') ⊆ B_{d₁}(x, ε')</li>
    <li>Peran δ yang boleh bergantung pada x dan ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d₁ ~ d₂ secara topologis ⇔ peta identitas id : (X, d₁) → (X, d₂) adalah homeomorfisme (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil titik x dan jari-jari ε > 0 sebarang. 2. Cari δ > 0 sehingga d₁(x, y) < δ ⇒ d₂(x, y) < ε. 3. Ulangi arah sebaliknya dari d₂ ke d₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d₂ dan d_∞ di R²: jika d_∞(x, y) < ε/√2, maka d₂(x, y) ≤ √2·d_∞(x, y) < ε; dan sebaliknya jika d₂(x, y) < ε, maka d_∞(x, y) ≤ d₂(x, y) < ε. Latihan: tuliskan penyertaan bola terbuka antara d₁ dan d_∞ di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membedakan sifat kelengkapan (completeness) dan ketertatasan.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada uji ekuivalensi Bab 2–4 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut satu nilai δ yang sama untuk semua x ∈ X (itu adalah kesetaraan seragam, bukan sekadar topologis).</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi lewat kekonvergenan barisan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dalam ruang metrik, τ(d₁) = τ(d₂) tepat setara dengan kesamaan semua barisan konvergen beserta limitnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam ruang metrik, τ(d₁) = τ(d₂) tepat setara dengan kesamaan semua barisan konvergen beserta limitnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>x_n → x di d₁ ⇔ d₁(x_n, x) → 0</li>
    <li>Kesetaraan x_n → x di d₁ ⇔ x_n → x di d₂</li>
    <li>Mengapa barisan cukup untuk menguji topologi ruang metrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ruang metrik, d₁ dan d₂ ekuivalen secara topologis ⇔ untuk setiap barisan (x_n) dan titik x, berlaku d₁(x_n, x) → 0 ⇔ d₂(x_n, x) → 0 (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk membuktikan ekuivalensi, tunjukkan d₁(x_n, x) → 0 memaksa d₂(x_n, x) → 0 dan sebaliknya. 2. Untuk menyangkal, cukup cari satu barisan yang konvergen di satu metrik tetapi tidak di metrik lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan x_n = 1/n di R konvergen ke 0 dalam metrik Euclidean d₂, tetapi TIDAK konvergen dalam metrik diskrit (jaraknya selalu 1 untuk semua n!). Jadi d₂ dan d_disc tidak ekuivalen. Latihan: periksa apakah d(x, y) = |e^x − e^y| dan |x − y| pada R ekuivalen secara topologis (karena x ↦ e^x adalah homeomorfisma dari R ke (0, ∞), keduanya ekuivalen secara topologis, tetapi tidak ekuivalen secara Lipschitz).</p>
  <h4>Batas Cakupan</h4>
  <p>Penggantian barisan oleh jaring/filter pada ruang non-metris tidak dibahas.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat berguna pada contoh tandingan Bab 12 dan latihan Bab 13 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ekuivalensi topologis juga menyamakan semua barisan Cauchy.</p>
  </details>
  <details>
  <summary><h3>D. Sifat relasi ekuivalensi: refleksif, simetris, dan transitif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa relasi ekuivalensi metrik mempartisi seluruh koleksi metrik pada X menjadi kelas-kelas ekuivalensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa relasi ekuivalensi metrik mempartisi seluruh koleksi metrik pada X menjadi kelas-kelas ekuivalensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d ~ d (refleksif)</li>
    <li>d₁ ~ d₂ ⇒ d₂ ~ d₁ (simetris)</li>
    <li>d₁ ~ d₂ dan d₂ ~ d₃ ⇒ d₁ ~ d₃ (transitif)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi kesetaraan topologis ~ adalah relasi ekuivalensi pada himpunan semua metrik di X (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Refleksif: pilih δ = ε. 2. Simetris: tukar peran d₁ dan d₂. 3. Transitif: komposisi dua penyertaan bola terbuka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Karena d₁ ~ d₂ dan d₂ ~ d_∞ di R², maka otomatis d₁ ~ d_∞ tanpa perlu bukti terpisah! Latihan: susun rantai transitivitas untuk d₁, d₂, d_∞, dan 5·d₂ pada R³.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku sama untuk kesetaraan kuat (Lipschitz).</p>
  <h4>Keterkaitan</h4>
  <p>Menghemat banyak pembuktian pada Bab 3 dan 4 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan d₁ ~ d_∞ dari nol dengan konstanta salah meski sudah memiliki dua rantai.</p>
  </details>
  <details>
  <summary><h3>E. Sifat yang diawetkan dan yang TIDAK diawetkan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan sifat topologis (terbuka, tertutup, kontinu, kompak, terhubung) dari sifat metris (kelengkapan, keterbatasan, isometri).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan sifat topologis (terbuka, tertutup, kontinu, kompak, terhubung) dari sifat metris (kelengkapan, keterbatasan, isometri).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat topologis: selalu sama di kedua metrik</li>
    <li>Sifat metris: bisa berubah drastis (misal R lengkap di |x−y|, tapi TIDAK lengkap di |arctan x − arctan y|)</li>
    <li>Pentingnya memilih metrik tepat sesuai tujuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi topologis mengawetkan himpunan terbuka, limit, kekontinuan, dan kekompakan, tetapi TIDAK mengawetkan keterbatasan atau kelengkapan Cauchy (Munkres, 2000, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kelompokkan sifat ke topologis vs metris. 2. Pastikan d₁ ~ d₂ sebelum menyimpulkan kesamaan sifat topologis. 3. Beri contoh penyangkal bila menyangkut kelengkapan/keterbatasan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, d₁(x, y) = |x − y| tidak terbatas &amp; lengkap; d₂(x, y) = |arctan x − arctan y| terbatas (< π) &amp; TIDAK lengkap (barisan x_n = n Cauchy di d₂ karena arctan n → π/2, tetapi tidak konvergen di R!), namun d₁ ~ d₂ secara topologis! Latihan: uji keterbatasan dan kelengkapan d(x, y) = |x − y|/(1 + |x − y|) pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Konsep ruang metris lengkap secara mendalam merujuk ke Buku 03–04.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengingat penting sepanjang Bab 2–5 dan Bab 12 (Munkres, 2000, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan suatu metrik lengkap hanya karena ekuivalen secara topologis dengan metrik lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Kesetaraan kuat dan lemah</h2></summary>
<p><strong>Catatan:</strong> Membedakan ekuivalensi kuat (Lipschitz: c·d₁ ≤ d₂ ≤ C·d₁), ekuivalensi seragam, dan ekuivalensi topologis biasa (lemah) beserta contoh pemisahnya.</p>
  <details>
  <summary><h3>A. Definisi ekuivalensi kuat (Lipschitz / bi-Lipschitz)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan eksistensi dua konstanta positif c, C > 0 sehingga c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y) untuk semua x, y ∈ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan eksistensi dua konstanta positif c, C > 0 sehingga c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y) untuk semua x, y ∈ X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta bebas titik x, y: c, C > 0</li>
    <li>Bola dalam bola global: B_{d₁}(x, ε/C) ⊆ B_{d₂}(x, ε) ⊆ B_{d₁}(x, ε/c)</li>
    <li>Sifat: mengawetkan barisan Cauchy, kelengkapan, dan keterbatasan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik d₁ dan d₂ ekuivalen kuat jika ∃ c, C > 0 sehingga c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y) ∀ x, y ∈ X (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari batas bawah c > 0 untuk rasio d₂(x, y)/d₁(x, y) (x ≠ y). 2. Cari batas atas C > 0. 3. Pastikan keduanya berlaku secara global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R², d_∞(x, y) ≤ d₂(x, y) ≤ √2·d_∞(x, y), sehingga d₂ dan d_∞ ekuivalen kuat dengan c = 1 dan C = √2. Latihan: tentukan konstanta (c, C) terbaik untuk d₁ dan d_∞ pada R³.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada dimensi tak hingga, norma-norma klasik umumnya TIDAK ekuivalen kuat (Bab 9).</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan sifat paling ketat dari ekuivalensi biasa Bab 1 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta c = 0 atau C = ∞ sebagai bukti kesetaraan kuat.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki implikasi: kuat ⇒ seragam ⇒ topologis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan arah implikasi satu arah dari ketiga tingkat ekuivalensi metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan arah implikasi satu arah dari ketiga tingkat ekuivalensi metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kuat (bi-Lipschitz) ⇒ seragam (id dan id⁻¹ kontinu seragam)</li>
    <li>Seragam ⇒ topologis (id homeomorfisme)</li>
    <li>Ketiadaan implikasi balik secara umum</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi kuat ⇒ ekuivalensi seragam ⇒ ekuivalensi topologis; kedua arah balik gagal (Willard, 2004, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Dari c·d₁ ≤ d₂ ≤ C·d₁, ambil δ = ε/C (tidak bergantung x!). 2. Jadi id kontinu seragam (begitu pula id⁻¹ dengan δ = cε). 3. Kekontinuan seragam langsung menurunkan kekontinuan biasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rantai pemisah pada R: |x − y| dan min(1, |x − y|) ekuivalen seragam tetapi TIDAK kuat; sedangkan |x − y| dan |x³ − y³| ekuivalen topologis tetapi TIDAK seragam! Latihan: jelaskan mengapa |x − y| dan min(1, |x − y|) tidak ekuivalen kuat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji struktur ruang seragam (uniform spaces) secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Peta konseptual inti seluruh Buku 05 (Willard, 2004, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ekuivalensi topologis otomatis mengawetkan sifat kontinu seragam suatu fungsi f : X → R.</p>
  </details>
  <details>
  <summary><h3>C. Contoh tandingan: ekuivalen seragam tapi TIDAK kuat</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis pasangan d(x, y) dan d*(x, y) = min(1, d(x, y)) serta d/(1 + d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis pasangan d(x, y) dan d*(x, y) = min(1, d(x, y)) serta d/(1 + d).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keduanya terbatas di atas oleh 1</li>
    <li>Ketika d → ∞, rasio d*/d → 0 (tidak ada c > 0!)</li>
    <li>Namun keduanya tetap mengawetkan barisan Cauchy dan kelengkapan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik d*(x, y) = d(x, y)/(1 + d(x, y)) selalu ekuivalen seragam (bahkan mengawetkan kelengkapan) dengan d, namun tidak ekuivalen kuat bila d tak terbatas (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk ε ∈ (0, 1), pilih δ = ε/(1 − ε) sehingga d < δ ⇒ d* < ε. 2. Untuk menyangkal kuat, ambil barisan dengan d(x_n, y_n) → ∞ dan tunjukkan d*/d → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan x_n = n, y_n = 0: d(x_n, y_n) = n, sedangkan d*(x_n, y_n) = n/(1+n) < 1. Rasio = 1/(1+n) → 0, mustahil ≥ c > 0! Latihan: buktikan bahwa barisan (x_n) Cauchy di d ⇔ Cauchy di min(1, d).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada sembarang ruang metrik tak terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan pada konstruksi metrik hasil-batas Bab 5 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan min(1, d) tidak ekuivalen dengan d hanya karena bolanya berbentuk seluruh ruang saat r > 1.</p>
  </details>
  <details>
  <summary><h3>D. Contoh tandingan: ekuivalen topologis tapi TIDAK seragam</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa d₁(x, y) = |x − y| dan d₂(x, y) = |arctan x − arctan y| pada R ekuivalen topologis tetapi tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa d₁(x, y) = |x − y| dan d₂(x, y) = |arctan x − arctan y| pada R ekuivalen topologis tetapi tidak seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat: arctan kontinu ketat dan naik monoton</li>
    <li>Pada x_n = n dan y_n = n + 1: d₁ = 1, tetapi d₂ → 0!</li>
    <li>Akibat: d₂ tidak mengawetkan kelengkapan Cauchy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f : R → R homeomorfisme (seperti f(x) = x³ atau arctan x), maka d_f(x, y) = |f(x) − f(y)| selalu ekuivalen topologis dengan |x − y| (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan d_f ~ d₁ lewat kekontinuan f dan f⁻¹. 2. Uji kekontinuan seragam dengan mencari pasangan x_n, y_n berjarak tetap 1 namun |f(x_n) − f(y_n)| → 0 (atau → ∞).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada d_f(x, y) = |x³ − y³| di R: ambil x_n = n dan y_n = n + 1/n. Jarak d₁ = 1/n → 0, tetapi |y_n³ − x_n³| = 3n + 3/n + 1/n³ → ∞! Jadi tidak ekuivalen seragam. Latihan: uji d(x, y) = |e^x − e^y| pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika X kompak, setiap ekuivalensi topologis otomatis menjadi seragam (Teorema Heine–Cantor).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan kapan celah antar-tiga ekuivalensi menutup (saat X kompak) (Munkres, 2000, Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(x) = x³ memberi metrik yang identik sifat Cauchy-nya dengan |x − y| di seluruh R.</p>
  </details>
  <details>
  <summary><h3>E. Kasus ruang terbatas atau kompak: kapan kuat = seragam = lemah?</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kondisi ketika metrik pada himpunan terbatas/kompak menjadi otomatis ekuivalen seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum kondisi ketika metrik pada himpunan terbatas/kompak menjadi otomatis ekuivalen seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ruang kompak: kontinu ⇔ kontinu seragam</li>
    <li>Pada ruang berdimensi hingga: seluruh norma ekuivalen kuat!</li>
    <li>Pada himpunan hingga: seluruh metrik ekuivalen kuat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap dua metrik pada himpunan berhingga X bersifat ekuivalen kuat (karena rasio d₂/d₁ diambil atas berhingga banyak pasangan tak nol) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pada X hingga (|X| ≥ 2), ambil c = min_{x≠y} d₂(x,y)/d₁(x,y) > 0 dan C = max_{x≠y} d₂(x,y)/d₁(x,y) < ∞. 2. Pada ruang kompak, ekuivalen topologis otomatis menjadi ekuivalen seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = {a, b, c}, seluruh metrik (apa pun angkanya!) menghasilkan topologi diskrit dan saling ekuivalen kuat. Latihan: berikan contoh dua metrik pada [0, 1] yang ekuivalen seragam tetapi tidak ekuivalen kuat (petunjuk: |x − y| dan √|x − y|).</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema ekuivalensi semua norma pada Rⁿ dibahas lebih dalam di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman penting sebelum Bab 3–4 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ekuivalen seragam di [0, 1] otomatis berarti ekuivalen kuat (contoh tandingan: √|x − y|!).</p>
  </details>
  <details>
  <summary><h3>F. Jarak antara dua himpunan dan diameter di bawah metrik ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa diam(A) dan d(A, B) berubah nilainya meski kedua metrik ekuivalen secara topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa diam(A) dan d(A, B) berubah nilainya meski kedua metrik ekuivalen secara topologis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi diam(A) = sup_{x, y ∈ A} d(x, y)</li>
    <li>Kaitan dengan ekuivalensi kuat: c·diam₁(A) ≤ diam₂(A) ≤ C·diam₁(A)</li>
    <li>Perubahan diam(R) dari ∞ menjadi 1 pada d* = min(1, d)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter dan keterbatasan bukan invarian topologis, melainkan hanya terawetkan rasio terhingga oleh ekuivalensi kuat (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung diam(A) pada d₁. 2. Hitung diam(A) pada d₂. 3. Bandingkan apakah keterbatasan berubah (∞ vs berhingga).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk persegi satuan A = [0, 1]² di R²: diam_{d_∞}(A) = 1, diam_{d₂}(A) = √2, dan diam_{d₁}(A) = 2 (tepat sesuai rasio 1 : √2 : 2!). Latihan: hitung diameter dari cakram tertutup B_{d₂}(0, 1) pada metrik d₁ dan d_∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk himpunan tak kosong A.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 2 subbab A–E (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan himpunan tertutup dan berdiameter 1 di d* = min(1, d) pasti kompak (salah: R sendiri berdiameter 1 di d*!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Membandingkan metrik pada bidang</h2></summary>
<p><strong>Catatan:</strong> Membandingkan secara visual dan aljabar tiga metrik paling terkenal di R²: Euclidean (d₂), taksi/Manhattan (d₁), dan Chebyshev/supremum (d_∞), plus metrik pos Prancis.</p>
  <details>
  <summary><h3>A. Bentuk geometris bola satuan pada d₁, d₂, dan d_∞</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan dan membandingkan himpunan {x ∈ R² : d(x, 0) < 1} untuk ketiga metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggambarkan dan membandingkan himpunan {x ∈ R² : d(x, 0) < 1} untuk ketiga metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bola d₂: cakram lingkaran x² + y² < 1</li>
    <li>Bola d₁: belah ketupat terbuka |x| + |y| < 1</li>
    <li>Bola d_∞: persegi terbuka max(|x|, |y|) < 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola terbuka satuan memenuhi B_{d₁}(0, 1) ⊂ B_{d₂}(0, 1) ⊂ B_{d_∞}(0, 1) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot batas d(x, 0) = 1. 2. Periksa urutan inklusi: titik (1,0), (0,1) menyentuh ketiganya; (1/√2, 1/√2) di batas d₂ dan dalam d_∞ tapi luar d₁.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Luas masing-masing bola satuan di R² adalah 2 (d₁), π ≈ 3,14 (d₂), dan 4 (d_∞). Latihan: uji di mana posisi titik (0,6, 0,6) terhadap ketiga bola satuan tersebut (d₁=1,2 luar; d₂≈0,849 dalam; d_∞=0,6 dalam).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk dimensi 2 (dimensi umum n di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi gambaran visual langsung dari ketaksamaan di subbab B (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar bola d₁ sebagai persegi sejajar sumbu alih-alih belah ketupat miring 45°.</p>
  </details>
  <details>
  <summary><h3>B. Ketaksamaan tajam: d_∞ ≤ d₂ ≤ d₁ ≤ √2·d₂ ≤ 2·d_∞</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan seluruh rantai ketaksamaan antar ketiga metrik di R² beserta titik-titik di mana kesamaan tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan seluruh rantai ketaksamaan antar ketiga metrik di R² beserta titik-titik di mana kesamaan tercapai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d_∞(u, v) ≤ d₂(u, v) karena max(a², b²) ≤ a² + b²</li>
    <li>d₂(u, v) ≤ d₁(u, v) karena a² + b² ≤ (|a| + |b|)²</li>
    <li>d₁(u, v) ≤ √2·d₂(u, v) dari Cauchy–Schwarz</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk semua u, v ∈ R², berlaku d_∞(u, v) ≤ d₂(u, v) ≤ d₁(u, v) ≤ √2·d₂(u, v) ≤ 2·d_∞(u, v) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misal a = |u₁ − v₁|, b = |u₂ − v₂|. 2. Buktikan tiap ruas memakai sifat kuadrat dan (a − b)² ≥ 0 ⇒ 2ab ≤ a² + b². 3. Ambil akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk u = (0, 0), v = (3, 4): d_∞ = 4, d₂ = 5, d₁ = 7, √2·d₂ ≈ 7,07, 2·d_∞ = 8. Urutan 4 ≤ 5 ≤ 7 ≤ 7,07 ≤ 8 tepat terpenuhi! Latihan: cari pasangan titik di mana d₁ = √2·d₂ = 2·d_∞ (petunjuk: v = (a, a)).</p>
  <h4>Batas Cakupan</h4>
  <p>Generalisasi ke Rⁿ dibahas di Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung membuktikan ekuivalensi kuat ketiga metrik bidang (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat sehingga menulis d₂² ≤ d₁ atau salah menukar posisi d₁ dan d_∞.</p>
  </details>
  <details>
  <summary><h3>C. Metrik p umum (ℓ_p) pada R² untuk 1 ≤ p < ∞</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan d_p(u, v) = (|u₁−v₁|^p + |u₂−v₂|^p)^{1/p} dan transisi mulus bentuk bolanya dari belah ketupat ke persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan d_p(u, v) = (|u₁−v₁|^p + |u₂−v₂|^p)^{1/p} dan transisi mulus bentuk bolanya dari belah ketupat ke persegi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan Minkowski menjamin ketaksamaan segitiga saat p ≥ 1</li>
    <li>Kegagalan ketaksamaan segitiga saat 0 < p < 1 (bintang cekung)</li>
    <li>Limit p → ∞ tepat menghasilkan d_∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap 1 ≤ p ≤ ∞, berlaku d_∞(u, v) ≤ d_p(u, v) ≤ 2^{1/p}·d_∞(u, v) di R² (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan p ≥ 1 agar bola satuan cembung. 2. Gunakan sifat a^p + b^p ≤ 2 max(a, b)^p. 3. Ambil akar ke-p untuk memperoleh batas atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk p = 1/2 (bukan metrik!): ambil u=(0,0), w=(1,0), v=(1,1). d_{1/2}(u, v) = (1+1)² = 4 > 1 + 1 = d_{1/2}(u, w) + d_{1/2}(w, v)! Latihan: hitung d₃((0, 0), (3, 4)) dan pastikan berada antara 4 dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti lengkap ketaksamaan Minkowski/Hölder diasumsikan dari analisis real.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas wawasan dari 3 metrik klasik ke keluarga kontinu metrik (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan p = 0,5 sebagai metrik padahal melanggar ketaksamaan segitiga.</p>
  </details>
  <details>
  <summary><h3>D. Metrik pos Prancis (SNCF / jungle river) yang TIDAK ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis metrik non-standar di R² di mana perjalanan antar-titik tak segaris wajib melewati titik asal (0, 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis metrik non-standar di R² di mana perjalanan antar-titik tak segaris wajib melewati titik asal (0, 0).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: d_F(u, v) = ||u − v||₂ bila u, v, 0 segaris; selain itu ||u||₂ + ||v||₂</li>
    <li>Perbedaan drastis di luar titik asal: setiap sinar terbuka di luar asal memiliki bola seperti interval 1D!</li>
    <li>Di sekitar asal: bola d_F(0, r) identik dengan cakram Euclidean</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik pos Prancis d_F pada R² TIDAK ekuivalen dengan d₂ karena lingkaran satuan berpusat di (0, 0) menjadi tertutup-dan-terpisah secara lokal dari titik di luar sinar yang sama (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil titik p = (1, 0) dan jari-jari ε = 0,5. 2. Bola B_{d_F}(p, 0,5) hanya berupa ruas garis terbuka (0,5, 1,5) pada sumbu x! 3. Jelas tidak memuat cakram Euclidean B_{d₂}(p, δ) mana pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan p_n = (1, 1/n) konvergen ke (1, 0) di d₂, tetapi di d_F jaraknya d_F(p_n, (1,0)) = √(1 + 1/n²) + 1 ≥ 2 (TIDAK konvergen!). Latihan: buktikan bahwa barisan q_n = (1/n, 1/n²) konvergen ke (0, 0) di kedua metrik d₂ dan d_F.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai contoh pembanding klasik di R².</p>
  <h4>Keterkaitan</h4>
  <p>Mengingatkan bahwa tidak semua metrik geometris di R² ekuivalen dengan Euclidean (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B_{d_F}((1, 0), 0,5) memuat titik (1, 0,1) (padahal jaraknya ke (1, 0) melewati asal adalah > 2).</p>
  </details>
  <details>
  <summary><h3>E. Metrik kereta api / sungai (river metric) pada R²</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metrik sungai (dua titik berbeda sumbu x wajib turun ke sumbu x: y=0) dengan d₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan metrik sungai (dua titik berbeda sumbu x wajib turun ke sumbu x: y=0) dengan d₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d_R((x₁, y₁), (x₂, y₂)) = |y₁ − y₂| jika x₁ = x₂; selain itu |y₁| + |x₁ − x₂| + |y₂|</li>
    <li>Bola kecil di atas sumbu x berbentuk segmen vertikal</li>
    <li>Bola di sumbu x berbentuk segitiga/berlian kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik sungai d_R lebih halus (strictly finer) daripada d₂: τ(d₂) ⊂ τ(d_R) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek d₂ ≤ d_R selalu berlaku (ketaksamaan segitiga lewat proyeksi ke sumbu x). 2. Jadi setiap himpunan terbuka d₂ tetap terbuka di d_R. 3. Ambil segmen vertikal terbuka {(0, y) : 0,5 < y < 1,5} yang terbuka di d_R tetapi tidak di d₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bola B_{d_R}((0, 1), 0,5) adalah segmen {(0, y) : 0,5 < y < 1,5} yang tidak memuat bola Euclidean apa pun. Latihan: uji kekonvergenan barisan (1/n, 1) menuju (0, 1) pada d_R dan d₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Digunakan sebagai pembanding metrik non-ekuivalen.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi subbab D sebelum teknik bukti Bab 4 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan d_R dan d₂ tidak dapat dibandingkan (faktanya d₂ ≤ d_R membuat τ(d₂) ⊆ τ(d_R)).</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Bukti kesetaraan metrik</h2></summary>
<p><strong>Catatan:</strong> Menguasai tiga teknik baku membuktikan dua metrik ekuivalen: penyertaan bola bersarang, rasio konstanta Lipschitz, dan perbandingan kekonvergenan barisan.</p>
  <details>
  <summary><h3>A. Teknik 1: penyertaan bola bersarang (bola-dalam-bola)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan template bukti formal B_{d₁}(x, δ) ⊆ B_{d₂}(x, ε) secara rapi dan kedap-celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan template bukti formal B_{d₁}(x, δ) ⊆ B_{d₂}(x, ε) secara rapi dan kedap-celah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: ambil x ∈ X dan ε > 0 sebarang</li>
    <li>Langkah 2: pilih δ = δ(x, ε) > 0</li>
    <li>Langkah 3: buktikan y ∈ B_{d₁}(x, δ) ⇒ d₂(x, y) < ε</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d₁ ~ d₂ jika dan hanya jika ∀ x ∈ X, ∀ ε > 0 terdapat δ₁, δ₂ > 0 sehingga B_{d₁}(x, δ₁) ⊆ B_{d₂}(x, ε) dan B_{d₂}(x, δ₂) ⊆ B_{d₁}(x, ε) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kerjakan satu arah dulu (d₁ ⇒ d₂). 2. Tulis rumus eksplisit δ dalam ε (dan x bila perlu). 3. Ulangi arah sebaliknya (d₂ ⇒ d₁).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Buktikan d_∞ ~ d₁ di R²: diberikan ε > 0, pilih δ = ε/2. Jika d_∞(x, y) < ε/2, maka d₁(x, y) = |x₁−y₁| + |x₂−y₂| < ε/2 + ε/2 = ε. Arah balik: pilih δ' = ε karena d_∞ ≤ d₁. Latihan: tulis bukti bola-dalam-bola penuh untuk d₂ dan d₁ di R³.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada bukti langsung di ruang metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Pola bukti paling fundamental untuk Bab 13 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan hanya satu arah (B_{d₁} ⊆ B_{d₂}) lalu mengklaim keduanya ekuivalen.</p>
  </details>
  <details>
  <summary><h3>B. Teknik 2: ketaksamaan global Lipschitz (c·d₁ ≤ d₂ ≤ C·d₁)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana satu pasang konstanta c, C langsung menyelesaikan kedua arah sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana satu pasang konstanta c, C langsung menyelesaikan kedua arah sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika d₂ ≤ C·d₁, maka B_{d₁}(x, ε/C) ⊆ B_{d₂}(x, ε)</li>
    <li>Jika c·d₁ ≤ d₂, maka B_{d₂}(x, cε) ⊆ B_{d₁}(x, ε)</li>
    <li>Keunggulan: otomatis memberi ekuivalensi kuat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Satu ketaksamaan ganda c·d₁ ≤ d₂ ≤ C·d₁ (0 < c ≤ C) cukup membuktikan ekuivalensi kuat, seragam, sekaligus topologis (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Carilah batas atas C untuk d₂/d₁. 2. Carilah batas atas K untuk d₁/d₂ (lalu c = 1/K). 3. Simpulkan ekuivalensi kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d₂ dan metrik bobot d_w(x, y) = √(4(x₁−y₁)² + 9(x₂−y₂)²) di R²: langsung terlihat 2·d₂ ≤ d_w ≤ 3·d₂! Latihan: cari (c, C) terbaik untuk d_w(x, y) = 2|x₁−y₁| + 5|x₂−y₂| terhadap d₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila salah satu metrik terbatas dan lainnya tak terbatas.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang untuk ruang berdimensi hingga Bab 8 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari batas atas hanya di satu titik uji (bukan secara aljabar untuk seluruh x, y ∈ X).</p>
  </details>
  <details>
  <summary><h3>C. Teknik 3: fungsi cekung naik f(d(x, y))</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika f : [0, ∞) → [0, ∞) kontinu di 0, f(0) = 0, naik ketat, dan subaditif (f(a+b) ≤ f(a)+f(b)), maka d_f = f ∘ d adalah metrik ekuivalen dengan d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika f : [0, ∞) → [0, ∞) kontinu di 0, f(0) = 0, naik ketat, dan subaditif (f(a+b) ≤ f(a)+f(b)), maka d_f = f ∘ d adalah metrik ekuivalen dengan d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat subaditif untuk ketaksamaan segitiga</li>
    <li>Contoh klasik: f(t) = √t, f(t) = min(1, t), f(t) = t/(1 + t), f(t) = ln(1 + t)</li>
    <li>Bukti cepat: d_f(x_n, x) → 0 ⇔ d(x_n, x) → 0</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f naik ketat, subaditif, f(0) = 0, dan kontinu di 0, maka f ∘ d adalah metrik yang ekuivalen seragam dengan d (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat f(0)=0, f>0 saat t>0, dan f(a+b) ≤ f(a)+f(b). 2. Cek limit f(t_n) → 0 ⇔ t_n → 0. 3. Simpulkan ekuivalensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(t) = ln(1 + t): ln(1 + a + b) ≤ ln((1+a)(1+b)) = ln(1+a) + ln(1+b) (subaditif!). Karena ln(1 + t) → 0 ⇔ t → 0, maka d_ln(x, y) = ln(1 + |x − y|) adalah metrik yang ekuivalen seragam dengan |x − y| di R! Latihan: buktikan syarat yang sama untuk f(t) = √t.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk f(t) = t² syarat subaditif gagal (ketaksamaan segitiga dilanggar).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari metrik hasil-batas Bab 5 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan f(t) = t² (seperti |x − y|²) yang bukan metrik karena (1+1)² = 4 > 1² + 1².</p>
  </details>
  <details>
  <summary><h3>D. Teknik 4: menyangkal ekuivalensi dengan barisan tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun bukti penyangkalan singkat: temukan satu barisan (x_n) dan titik x sehingga d₁(x_n, x) → 0 tetapi d₂(x_n, x) ↛ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti penyangkalan singkat: temukan satu barisan (x_n) dan titik x sehingga d₁(x_n, x) → 0 tetapi d₂(x_n, x) ↛ 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cukup satu arah saja untuk menggugurkan ekuivalensi</li>
    <li>Pemilihan barisan sederhana (seperti 1/n atau (1, 1/n))</li>
    <li>Penafsiran geometris bola terbuka yang gagal memuat bola lain</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d₁ dan d₂ tidak ekuivalen jika terdapat titik x dan barisan (x_n) di X yang konvergen ke x di salah satu metrik tetapi gagal di metrik lain (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Curigai di mana bentuk bola berbeda tajam. 2. Susun barisan (x_n) yang menuju x di metrik A. 3. Buktikan lim d_B(x_n, x) > 0 atau tidak ada.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R, d₁(x, y) = |x − y| dan d₂(x, y) = |x − y| + |sin(x) − sin(y)| ekuivalen secara Lipschitz karena d₁ ≤ d₂ ≤ 2 d₁ (akibat |sin x − sin y| ≤ |x − y|). Sebaliknya dengan d₃(x, y) = |⌊x⌋ − ⌊y⌋| + |x − y| (loncatan di bilangan bulat): ambil x_n = 1 − 1/n → 1 di d₁, tetapi d₃(x_n, 1) = |0 − 1| + 1/n > 1 (tidak konvergen!). Latihan: buktikan d_disc tidak ekuivalen dengan d₁ pada [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Cukup membuktikan satu metrik gagal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat tercepat dalam menjawab soal benar/salah di Bab 13 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gagalnya ekuivalensi kuat otomatis berarti gagalnya ekuivalensi topologis.</p>
  </details>
  <details>
  <summary><h3>E. Ekuivalensi satu arah: topologi lebih halus vs lebih kasar</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan τ(d₁) ⊆ τ(d₂) (d₂ lebih halus) bila setiap bola d₁ memuat suatu bola d₂, tetapi tidak sebaliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan τ(d₁) ⊆ τ(d₂) (d₂ lebih halus) bila setiap bola d₁ memuat suatu bola d₂, tetapi tidak sebaliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi: d₁ lebih kasar (coarser), d₂ lebih halus (finer)</li>
    <li>Contoh: τ(d_ind) ⊂ τ(d₂) ⊂ τ(d_R) ⊂ τ(d_disc)</li>
    <li>Konsekuensi kekontinuan: id : (X, d₂) → (X, d₁) kontinu</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>τ(d₁) ⊆ τ(d₂) jika dan hanya jika ∀ x ∈ X, ∀ ε > 0, ∃ δ > 0 sehingga B_{d₂}(x, δ) ⊆ B_{d₁}(x, ε) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji arah d₂ ⇒ d₁ (jika benar, τ(d₁) ⊆ τ(d₂)). 2. Uji arah sebaliknya d₁ ⇒ d₂. 3. Jika gagal, tulis penyertaan ketat τ(d₁) ⊊ τ(d₂).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R², metrik Euclidean d₂ lebih kasar dari metrik pos Prancis d_F, karena d₂(u, v) ≤ d_F(u, v) selalu berlaku (ketaksamaan segitiga!). Latihan: buktikan bahwa metrik diskrit d_disc lebih halus dari SETIAP metrik lain pada X.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan umum perbandingan topologi non-metrik dilanjutkan di Buku 06 Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan mulus menuju Bab 4 Buku 06 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik arah inklusi: mengira d₂ ≤ d₁ berarti τ(d₂) ⊇ τ(d₁) (yang benar justru τ(d₂) ⊆ τ(d₁)!).</p>
  </details>
  <details>
  <summary><h3>F. Menggunakan peta homeomorfisme untuk menghasilkan metrik baru</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan teknik umum membuat metrik ekuivalen d_f(x, y) = d(f(x), f(y)) dari sembarang bijeksi f yang kontinu timbal-balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperlihatkan teknik umum membuat metrik ekuivalen d_f(x, y) = d(f(x), f(y)) dari sembarang bijeksi f yang kontinu timbal-balik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat f : X → Y injektif agar d_f(x, y) = 0 ⇒ x = y</li>
    <li>Jaminan d_f adalah metrik langsung dari aksioma d pada Y</li>
    <li>Contoh f(x) = x³, f(x) = e^x, f(x) = arctan x</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika f : X → X adalah homeomorfisme pada ruang metrik (X, d), maka d_f(x, y) = d(f(x), f(y)) selalu menjadi metrik yang ekuivalen topologis dengan d (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan f injektif (untuk identitas tak terbedakan). 2. Cek kekontinuan f dan f⁻¹ terhadap d. 3. Simpulkan d_f ~ d secara topologis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R, f(x) = x³ adalah homeomorfisme R → R; maka d_f(x, y) = |x³ − y³| adalah metrik yang ekuivalen topologis dengan |x − y|. Sebaliknya f(x) = x² bukan injektif sehingga |x² − y²| bukan metrik! Latihan: buktikan d_f(x, y) = |sinh(x) − sinh(y)| adalah metrik yang ekuivalen topologis dengan |x − y| di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menjamin ekuivalensi seragam atau kuat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4 subbab A–E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memakai f(x) = x² atau f(x) = cos(x) di seluruh R yang gagal sifat injektif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metrik hasil-batas</h2></summary>
<p><strong>Catatan:</strong> Membangun dan menganalisis metrik terbatas standar d*(x, y) = min(1, d(x, y)) dan d_b(x, y) = d(x, y)/(1 + d(x, y)) beserta perannya dalam ruang metrik.</p>
  <details>
  <summary><h3>A. Konstruksi d*(x, y) = min(1, d(x, y)) dan bukti aksioma metrik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa pemotongan jarak pada angka 1 (atau konstanta M > 0) tetap memenuhi seluruh aksioma ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pemotongan jarak pada angka 1 (atau konstanta M > 0) tetap memenuhi seluruh aksioma ruang metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Non-negatif dan identitas tak terbedakan</li>
    <li>Simetri d*(x, y) = d*(y, x)</li>
    <li>Ketaksamaan segitiga dengan pemisahan kasus (≥ 1 vs < 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang ruang metrik (X, d), d*(x, y) = min(1, d(x, y)) adalah metrik terbatas yang ekuivalen seragam dengan d (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bila d(x, z) ≥ 1 atau d(z, y) ≥ 1, ruas kanan ≥ 1 ≥ min(1, d(x, y)). 2. Bila keduanya < 1, min(1, d(x,y)) ≤ d(x,y) ≤ d(x,z)+d(z,y) = d*(x,z)+d*(z,y).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d(x, y) = |x − y| pada R: d*(0, 0,4) = 0,4, d*(0, 5) = 1, dan d*(0, 100) = 1. Seluruh diameter ruang menjadi 1! Latihan: buktikan bahwa untuk M > 0 sembarang, min(M, d(x, y)) juga metrik terbatas ekuivalen.</p>
  <h4>Batas Cakupan</h4>
  <p>Dapat digeneralisasi untuk batas M > 0.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk metrik ruang produk tak hingga di Bab 9–10 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira max(1, d(x, y)) juga metrik (salah: max(1, d(x, x)) = 1 ≠ 0!).</p>
  </details>
  <details>
  <summary><h3>B. Konstruksi d_b(x, y) = d(x, y) / (1 + d(x, y))</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketaksamaan segitiga memakai sifat naik fungsi t ↦ t/(1 + t) yang selalu < 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketaksamaan segitiga memakai sifat naik fungsi t ↦ t/(1 + t) yang selalu < 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tegas 0 ≤ d_b(x, y) < 1 (tak pernah mencapai 1)</li>
    <li>Bukti subaditif: (a+b)/(1+a+b) ≤ a/(1+a) + b/(1+b)</li>
    <li>Kelebihan: fungsi mulus dan tegas monoton naik (tanpa sudut patah)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>d_b(x, y) = d(x, y)/(1 + d(x, y)) adalah metrik terbatas dengan nilai selalu dalam [0, 1) dan ekuivalen seragam dengan d (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis f(t) = 1 − 1/(1 + t) sehingga langsung tampak f naik ketat. 2. Gunakan ketaksamaan d(x,y) ≤ d(x,z)+d(z,y). 3. Pecah penyebut (a+b)/(1+a+b) = a/(1+a+b) + b/(1+a+b) ≤ a/(1+a) + b/(1+b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R: d_b(0, 1) = 1/2, d_b(0, 3) = 3/4, d_b(0, 99) = 99/100. Tidak seperti min(1, d), titik 99 tetap lebih jauh daripada titik 3! Latihan: tentukan jarak d_b(x, y) sehingga diperoleh d_b = 4/5 (jawab: d = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengawetkan jarak besar secara linier.</p>
  <h4>Keterkaitan</h4>
  <p>Amat sering digunakan pada metrik ruang barisan Bab 10 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa d_b tidak pernah mencapai nilai 1 meskipun diam(X) = 1.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan bola terbuka d, min(1, d), dan d/(1 + d)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana jari-jari bola terbuka r diubah di ketiga metrik tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan bagaimana jari-jari bola terbuka r diubah di ketiga metrik tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk r ∈ (0, 1): B_{d*}(x, r) = B_d(x, r)</li>
    <li>Untuk r ≥ 1: B_{d*}(x, r) = X (seluruh ruang!)</li>
    <li>Untuk r ∈ (0, 1): B_{d_b}(x, r) = B_d(x, r/(1 − r))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bola terbuka d_b berjari-jari r ∈ (0, 1) tepat identik dengan bola terbuka d berjari-jari r/(1 − r) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan d/(1 + d) < r untuk d ≥ 0. 2. Kalikan silang: d < r + rd ⇒ d(1 − r) < r ⇒ d < r/(1 − r). 3. Perhatikan r = 1 ⇒ seluruh ruang X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R, B_{d_b}(0, 0,5) = (−1, 1); B_{d_b}(0, 0,8) = (−4, 4); B_{d_b}(0, 0,99) = (−99, 99). Latihan: tentukan selang terbuka di R yang sama dengan B_{d_b}(2, 2/3).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk r > 0.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan latihan penaksiran jarak di Bab 16 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira B_{d_b}(0, 0,5) = (−0,5, 0,5) alih-alih (−1, 1).</p>
  </details>
  <details>
  <summary><h3>D. Kelengkapan Cauchy tetap awet pada metrik hasil-batas</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika (X, d) lengkap, maka (X, min(1, d)) dan (X, d/(1+d)) juga lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika (X, d) lengkap, maka (X, min(1, d)) dan (X, d/(1+d)) juga lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat Cauchy hanya melihat jarak sangat kecil ε → 0</li>
    <li>Untuk ε < 1/2, d* = d dan d_b ≈ d</li>
    <li>Bandingkan dengan |arctan x − arctan y| yang merusak kelengkapan!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Baik d* maupun d_b mengawetkan barisan Cauchy sehingga (X, d) lengkap ⇔ (X, d*) lengkap ⇔ (X, d_b) lengkap (Munkres, 2000, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil ε < 1/2. 2. Untuk d*(x_n, x_m) < ε (< 1), otomatis d(x_n, x_m) = d*(x_n, x_m) < ε. 3. Jadi barisan Cauchy di kedua metrik persis sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akibat besar: setiap ruang metrik lengkap (seperti R) dapat diubah menjadi ruang metrik lengkap DAN terbatas tanpa mengubah satu pun himpunan terbuka! Latihan: buktikan barisan x_n = n TIDAK Cauchy di d_b(x, y) = |x−y|/(1+|x−y|).</p>
  <h4>Batas Cakupan</h4>
  <p>Menggarisbawahi perbedaan tajam antara ekuivalensi seragam dan sekadar topologis.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan kesalahan umum Bab 1.E dan Bab 12 (Munkres, 2000, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira membatasi jarak selalu menghilangkan kelengkapan Cauchy.</p>
  </details>
  <details>
  <summary><h3>E. Kegunaan metrik hasil-batas pada ruang produk tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa deret Σ 2⁻ⁿ d(x_n, y_n) bisa divergen tetapi Σ 2⁻ⁿ d*(x_n, y_n) selalu konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa deret Σ 2⁻ⁿ d(x_n, y_n) bisa divergen tetapi Σ 2⁻ⁿ d*(x_n, y_n) selalu konvergen.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persyaratan konvergensi mutlak deret Σ 2⁻ⁿ · 1 = 1</li>
    <li>Persiapan langsung menuju metrik ruang barisan R^ω (Bab 9–10)</li>
    <li>Sifat: batas atas jarak maksimum = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian d oleh d* ≤ 1 menjamin deret Σ_{n=1}^∞ 2⁻ⁿ d*(x_n, y_n) selalu konvergen dan mendefinisikan metrik pada produk tak hingga ∏ X_n (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ganti tiap metrik komponen dengan d*_n = min(1, d_n) atau d_n/(1+d_n). 2. Kalikan bobot peluruh 2⁻ⁿ. 3. Jumlahkan seluruh suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = (0, 0, ...) dan y = (1, 10, 100, 1000, ...) di R^ω: Σ 2⁻ⁿ|x_n − y_n| = Σ 2⁻ⁿ·10ⁿ⁻¹ = ∞ (gagal!), sedangkan Σ 2⁻ⁿ d*(x_n, y_n) = Σ 2⁻ⁿ·1 = 1 (konvergen!). Latihan: hitung Σ 2⁻ⁿ d_b(0, 1) atas seluruh n ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian sifat topologi produk R^ω dilanjutkan di Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 langsung ke Bab 9 dan 10 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menjumlahkan Σ 2⁻ⁿ |x_n − y_n| tanpa membatasi jarak tiap koordinat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Sifat ruang bagian metrik</h2></summary>
<p><strong>Catatan:</strong> Mendefinisikan subruang metrik (A, d|_A), karakterisasi himpunan terbuka dan tertutup relatif terhadap A, serta perbedaan tajam antara sifat terbuka di A vs terbuka di X.</p>
  <details>
  <summary><h3>A. Definisi ruang bagian metrik (A, d|_A)</h3></summary>
  <p><strong>Catatan:</strong> Merestriksi metrik d : X × X → [0, ∞) ke himpunan bagian A ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merestriksi metrik d : X × X → [0, ∞) ke himpunan bagian A ⊆ X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi d_A = d|_{A×A}</li>
    <li>Seluruh aksioma metrik otomatis terwarisi ke A</li>
    <li>Bola terbuka relatif: B_A(a, r) = B_X(a, r) ∩ A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap A ⊆ X pada ruang metrik (X, d), pasangan (A, d|_{A×A}) adalah ruang metrik dengan bola terbuka B_A(a, r) = B_X(a, r) ∩ A (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil a ∈ A dan r > 0. 2. Bentuk bola di ruang induk X. 3. Iris hasilnya dengan A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = R dan A = [0, 1]: bola relatif B_A(0, 0,3) = (−0,3, 0,3) ∩ [0, 1] = [0, 0,3)! Latihan: tentukan bola terbuka relatif B_A(1, 0,4) dan B_A(0,5, 0,2) pada A = [0, 1].</p>
  <h4>Batas Cakupan</h4>
  <p>Topologi subruang umum (tanpa metrik) dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar seluruh latihan ruang bagian Bab 14 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap [0, 0,3) bukan himpunan terbuka di A = [0, 1] karena tidak terbuka di R.</p>
  </details>
  <details>
  <summary><h3>B. Karakterisasi himpunan terbuka dan tertutup relatif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa U terbuka di A ⇔ U = V ∩ A untuk suatu V terbuka di X (dan serupa untuk tertutup).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa U terbuka di A ⇔ U = V ∩ A untuk suatu V terbuka di X (dan serupa untuk tertutup).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>U terbuka di A ⇔ ∃ V terbuka di X sehingga U = V ∩ A</li>
    <li>F tertutup di A ⇔ ∃ K tertutup di X sehingga F = K ∩ A</li>
    <li>Sifat komplementer: A \ U tertutup di A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suatu himpunan bagian U ⊆ A terbuka pada subruang (A, d|_A) jika dan hanya jika U = V ∩ A untuk suatu himpunan terbuka V di (X, d) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk membuktikan U terbuka di A, cukup sebutkan satu himpunan terbuka V di X lalu tunjukkan U = V ∩ A. 2. Untuk tertutup, cari himpunan tertutup K di X dengan F = K ∩ A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = [0, 2) ⊂ R: himpunan [0, 1) terbuka di A karena [0, 1) = (−1, 1) ∩ A; himpunan [1, 2) tertutup di A karena [1, 2) = [1, 3] ∩ A! Latihan: pada A = [0, 1] ∪ [2, 3], buktikan [0, 1] sekaligus terbuka dan tertutup (clopen) di A.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat relatif bergantung penuh pada pilihan A.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk analisis kekontinuan dan keterhubungan (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan terbuka di A harus selalu berupa himpunan terbuka di X.</p>
  </details>
  <details>
  <summary><h3>C. Kapan terbuka di A berarti terbuka di X?</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa bila A sendiri adalah himpunan terbuka di X, maka setiap U terbuka di A otomatis terbuka di X (dan analog untuk tertutup).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa bila A sendiri adalah himpunan terbuka di X, maka setiap U terbuka di A otomatis terbuka di X (dan analog untuk tertutup).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika A terbuka di X dan U terbuka di A ⇒ U terbuka di X</li>
    <li>Jika A tertutup di X dan F tertutup di A ⇒ F tertutup di X</li>
    <li>Contoh penyangkal saat A tidak terbuka</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sifat transitivitas: jika U terbuka di A dan A terbuka di X, maka U terbuka di X (karena U = V ∩ A adalah irisan dua himpunan terbuka di X) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis U = V ∩ A dengan V terbuka di X. 2. Jika A juga terbuka di X, maka irisan V ∩ A terbuka di X. 3. Sebaliknya bila A = [0, 1] tertutup, U = [0, 1/2) tidak terbuka di R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = (0, 2) ⊂ R, setiap U terbuka di A otomatis terbuka di R. Sebaliknya pada A = [0, 2] ⊂ R, himpunan [0, 1) terbuka di A namun TIDAK terbuka di R. Latihan: pada A = Q ⊂ R, tentukan apakah Q ∩ (0, 1) terbuka di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berupa sifat dasar inklusi subruang.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan kesalahan umum Bab 12 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan [0, 1] terbuka di R karena [0, 1] terbuka di dalam dirinya sendiri.</p>
  </details>
  <details>
  <summary><h3>D. Penutupan (closure) dan batas relatif pada subruang A</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus cl_A(S) = cl_X(S) ∩ A untuk setiap S ⊆ A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus cl_A(S) = cl_X(S) ∩ A untuk setiap S ⊆ A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksak cl_A(S) = cl_X(S) ∩ A</li>
    <li>Contoh: pada A = (0, 1), penutupan (0, 1/2) di A adalah (0, 1/2], bukan [0, 1/2]</li>
    <li>Bandingkan dengan interior: int_X(S) ⊆ int_A(S) (bisa ketat!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap S ⊆ A ⊆ X, berlaku cl_A(S) = cl_X(S) ∩ A dan int_X(S) ⊆ int_A(S) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung penutupan S di ruang induk X dulu. 2. Potong (iris) hasilnya dengan A untuk memperoleh cl_A(S). 3. Hati-hati: interior di A tidak selalu sama dengan int_X(S) ∩ A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = R, A = Q, S = Q ∩ (0, 1): cl_R(S) = [0, 1], maka cl_Q(S) = Q ∩ [0, 1]. Sedangkan int_R(S) = ∅, tetapi int_Q(S) = S ≠ ∅! Latihan: hitung cl_A(S) dan int_A(S) untuk X = R, A = [0, 2], S = [0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada ruang metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi soal favorit pada Bab 14 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis int_A(S) = int_X(S) ∩ A (salah: contoh tandingan S = Q ∩ (0, 1) di A = Q).</p>
  </details>
  <details>
  <summary><h3>E. Pewarisan sifat ekuivalensi dan kelengkapan ke subruang</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa jika d₁ ~ d₂ pada X, maka d₁|_A ~ d₂|_A pada setiap A ⊆ X; serta syarat agar kelengkapan terwarisi (A tertutup!).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jika d₁ ~ d₂ pada X, maka d₁|_A ~ d₂|_A pada setiap A ⊆ X; serta syarat agar kelengkapan terwarisi (A tertutup!).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi (kuat, seragam, topologis) selalu terwarisi ke subruang A</li>
    <li>Kelengkapan: subruang A dari ruang lengkap X lengkap ⇔ A tertutup di X</li>
    <li>Subruang A dari X tertutup bisa berlainan ukuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika (X, d) lengkap dan A ⊆ X, maka (A, d|_A) lengkap jika dan hanya jika A tertutup di X (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika d₁ ~ d₂ di X, langsung restriksi semua bola dan pertidaksamaan ke A. 2. Untuk kelengkapan, periksa apakah setiap limit titik di X dari barisan dalam A masih berada di dalam A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>R lengkap; (0, 1) tidak tertutup sehingga tidak lengkap; [0, 1] dan Z tertutup sehingga keduanya lengkap! Latihan: tentukan apakah A = {1/n : n ∈ Z⁺} ⊂ R lengkap terhadap metrik Euclidean.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji penyelesaian ruang metrik (completion).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian ruang bagian sebelum memasuki Rⁿ di Bab 7 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua subruang dari ruang lengkap R pasti lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Jarak standar Euclidean</h2></summary>
<p><strong>Catatan:</strong> Mengkaji ruang Euclidean Rⁿ beserta sifat ketaksamaan Cauchy–Schwarz, ketaksamaan segitiga Euclidean, isometri (rotasi/translasi), dan bola terbuka.</p>
  <details>
  <summary><h3>A. Hasil kali dalam dan norma Euclidean ||x||₂ di Rⁿ</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan ⟨x, y⟩ = Σ x_i y_i dan ||x||₂ = √⟨x, x⟩ pada Rⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan ⟨x, y⟩ = Σ x_i y_i dan ||x||₂ = √⟨x, x⟩ pada Rⁿ.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat hasil kali dalam (bilinier, simetris, definit positif)</li>
    <li>Hubungan d₂(x, y) = ||x − y||₂</li>
    <li>Kasus n = 1 (nilai mutlak), n = 2 (Pythagoras), n = 3 (ruang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang Euclidean (Rⁿ, d₂) memiliki metrik d₂(x, y) = √(Σ_{i=1}^n (x_i − y_i)²) yang diinduksi oleh hasil kali dalam standar (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih koordinat demi koordinat. 2. Kuadratkan dan jumlahkan seluruh n suku. 3. Ambil akar kuadrat tak negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R⁴, jarak antara x = (1, 0, −2, 3) dan y = (2, 2, 0, 1) adalah √(1 + 4 + 4 + 4) = √13 ≈ 3,606. Latihan: hitung ||x||₂ dan ⟨x, y⟩ untuk x = (1, 2, 2) dan y = (2, −1, 0) di R³.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji ruang hasil kali dalam kompleks (unitary).</p>
  <h4>Keterkaitan</h4>
  <p>Landasan dimensi umum bagi Bab 8 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengambil akar kuadrat sehingga memperlakukan ||x − y||₂² sebagai metrik.</p>
  </details>
  <details>
  <summary><h3>B. Bukti Cauchy–Schwarz dan ketaksamaan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan |⟨x, y⟩| ≤ ||x||₂ ||y||₂ dan menggunakannya untuk menurunkan ||x + y||₂ ≤ ||x||₂ + ||y||₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan |⟨x, y⟩| ≤ ||x||₂ ||y||₂ dan menggunakannya untuk menurunkan ||x + y||₂ ≤ ||x||₂ + ||y||₂.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Trik diskriminan kuadrat ||x + ty||₂² ≥ 0 untuk semua t ∈ R</li>
    <li>Syarat kesamaan: y = c·x (searah/kolinear)</li>
    <li>Penurunan ketaksamaan segitiga terbalik |||x|| − ||y||| ≤ ||x − y||</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap x, y ∈ Rⁿ berlaku |⟨x, y⟩| ≤ ||x||₂ ||y||₂, yang langsung menurunkan ||x + y||₂ ≤ ||x||₂ + ||y||₂ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk y ≠ 0, ekspansi ||x + ty||₂² = ||x||² + 2t⟨x, y⟩ + t²||y||² ≥ 0. 2. Karena diskriminan ≤ 0, 4⟨x,y⟩² − 4||x||²||y||² ≤ 0. 3. Substitusikan ke ||x + y||² ≤ (||x|| + ||y||)².</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada x = (1, 2) dan y = (3, 4): ⟨x, y⟩ = 11 ≤ √5·√25 = 5√5 ≈ 11,18. Latihan: buktikan bahwa kesamaan pada d₂(x, z) + d₂(z, y) = d₂(x, y) terjadi hanya bila z terletak pada ruas garis dari x ke y.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya di Rⁿ (di d₁ atau d_∞ titik di luar ruas garis bisa mencapai kesamaan!).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara rigor mengapa bola Euclidean bulat mulus (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik z harus segaris dengan x dan y untuk mencapai kesamaan segitiga pada d₁ (contoh tandingan: (0,0), (1,0), (1,1) memberi 1+1 = 2 = d₁((0,0),(1,1))!).</p>
  </details>
  <details>
  <summary><h3>C. Invariansi Euclidean terhadap translasi dan rotasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa d₂ tetap sama di bawah pergeseran x ↦ x + a dan transformasi ortogonal x ↦ Qx (Q^T Q = I).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa d₂ tetap sama di bawah pergeseran x ↦ x + a dan transformasi ortogonal x ↦ Qx (Q^T Q = I).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat d₂(x + a, y + a) = d₂(x, y) (invarian translasi)</li>
    <li>Sifat d₂(Qx, Qy) = d₂(x, y) (invarian rotasi/refleksi)</li>
    <li>Perbandingan: d₁ dan d_∞ TIDAK invarian rotasi!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Grup isometri Euclidean Rⁿ adalah E(n) = Rⁿ ⋊ O(n) yang mempertahankan d₂ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek ||(x + a) − (y + a)|| = ||x − y||. 2. Cek ⟨Qx, Qy⟩ = x^T Q^T Q y = x^T y = ⟨x, y⟩. 3. Tunjukkan d₁ berubah bila diputar 45°.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Titik (1, 0) berjarak 1 dari asal di d₁, d₂, d_∞. Bila diputar 45° menjadi (1/√2, 1/√2): d₂ tetap 1, tetapi d₁ menjadi √2 ≈ 1,414 dan d_∞ menjadi 1/√2 ≈ 0,707! Latihan: verifikasi rotasi 90° tetap mengawetkan d₁ dan d_∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi lengkap grup isometri.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda praktis saat memilih model jarak di Bab 15 dan 17 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua transformasi ortogonal mengawetkan jarak Manhattan d₁.</p>
  </details>
  <details>
  <summary><h3>D. Basis topologi Euclidean: bola terbuka vs kotak terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa topologi Euclidean di Rⁿ sama persis dengan topologi yang dibangkitkan oleh produk kotak terbuka ∏ (a_i, b_i).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa topologi Euclidean di Rⁿ sama persis dengan topologi yang dibangkitkan oleh produk kotak terbuka ∏ (a_i, b_i).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap kotak terbuka ∏ (a_i, b_i) memuat bola d₂ di sekitar setiap titiknya</li>
    <li>Setiap bola d₂(x, ε) memuat kotak terbuka ∏ (x_i − ε/√n, x_i + ε/√n)</li>
    <li>Kaitan dengan topologi produk pada Buku 08</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi standar pada Rⁿ yang dibangkitkan d₂ identik dengan topologi produk dari n salinan R (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan rantai ketaksamaan d_∞ ≤ d₂ ≤ √n·d_∞. 2. Amati bahwa bola terbuka d_∞ tepat adalah kubus/kotak terbuka ∏ (x_i − r, x_i + r). 3. Simpulkan kedua basis menghasilkan topologi sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R², bola B_{d₂}((0, 0), 1) memuat persegi (−0,7, 0,7)² karena √(0,49 + 0,49) = √0,98 < 1. Latihan: cari jari-jari sisi s terbesar agar kubus terbuka (−s, s)³ seluruhnya termuat di dalam bola B_{d₂}(0, 1) di R³ (jawab: 1/√3).</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk produk tak hingga R^ω, perbandingan box vs product topology dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani ruang metrik Rⁿ ke topologi produk Buku 08 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sisi s = 1/2 tanpa memeriksa √n (di R⁵, √(5/4) > 1 sehingga sudut kubus keluar dari bola!).</p>
  </details>
  <details>
  <summary><h3>E. Sifat keterpisahan dan kepadatan Qⁿ di dalam Rⁿ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa himpunan titik rasional Qⁿ terhitung dan padat (dense) di dalam (Rⁿ, d₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa himpunan titik rasional Qⁿ terhitung dan padat (dense) di dalam (Rⁿ, d₂).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Himpunan Qⁿ terhitung karena produk berhingga himpunan terhitung</li>
    <li>Setiap bola terbuka d₂ memuat minimal satu titik Qⁿ</li>
    <li>Akibat: Rⁿ memiliki basis terhitung (second-countable)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koleksi bola terbuka {B_{d₂}(q, r) | q ∈ Qⁿ, r ∈ Q⁺} adalah basis terhitung untuk topologi Euclidean di Rⁿ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil titik x ∈ Rⁿ dan ε > 0. 2. Untuk tiap koordinat i, pilih bilangan rasional q_i dengan |x_i − q_i| < ε/√n. 3. Pastikan d₂(x, q) < ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk x = (π, √2) di R² dan ε = 0,1: pilih q_i berjarak < 0,07 dari tiap koordinat, misal q = (3,14, 1,41), sehingga d₂(x, q) ≈ √(0,0016² + 0,0042²) ≈ 0,0045 < 0,1! Latihan: cari titik Q³ berjarak d₂ < 0,2 dari (√2, √3, √5).</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan dengan sifat separable &amp; second-countable diperdalam di Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan penting menuju Bab 6–7 Buku 06 (basis terhitung) (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira himpunan bola berpusat rasional dan berjari-jari real terhitung (jari-jarinya harus rasional Q⁺!).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Bola pada dimensi berbeda</h2></summary>
<p><strong>Catatan:</strong> Membandingkan secara menyeluruh ketaksamaan d_∞ ≤ d₂ ≤ d₁ ≤ √n·d₂ ≤ n·d_∞ pada dimensi n = 1, 2, 3, ..., dan memperlihatkan bagaimana faktor √n dan n membesar tanpa batas.</p>
  <details>
  <summary><h3>A. Ketaksamaan penuh tiga metrik di Rⁿ</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan d_∞ ≤ d₂ ≤ d₁ ≤ √n·d₂ ≤ n·d_∞ untuk setiap dimensi n ≥ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan d_∞ ≤ d₂ ≤ d₁ ≤ √n·d₂ ≤ n·d_∞ untuk setiap dimensi n ≥ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta C(d₁, d_∞) = n</li>
    <li>Konstanta C(d₂, d_∞) = √n</li>
    <li>Konstanta C(d₁, d₂) = √n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada Rⁿ, untuk semua u, v ∈ Rⁿ berlaku d_∞(u, v) ≤ d₂(u, v) ≤ d₁(u, v) ≤ √n·d₂(u, v) ≤ n·d_∞(u, v) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil vektor beda z = u − v. 2. Gunakan max|z_i| ≤ √(Σ z_i²) ≤ Σ|z_i|. 3. Gunakan Cauchy–Schwarz pada (1,...,1) dan (|z_1|,...,|z_n|) untuk mendapat Σ|z_i| ≤ √n·||z||₂.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 4, u = (0,0,0,0), v = (1,1,1,1): d_∞ = 1, d₂ = 2, d₁ = 4, √4·d₂ = 4, 4·d_∞ = 4 (seluruh batas atas tercapai bersamaan!). Latihan: hitung kelima nilai tersebut untuk vektor z = (1, 1, 1, 1, 1, 1, 1, 1, 1) di R⁹.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus dimensi hingga n < ∞.</p>
  <h4>Keterkaitan</h4>
  <p>Alasan mengapa seluruh norma klasik pada Rⁿ ekuivalen kuat (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan konstanta √2 di R³ atau R⁴ (seharusnya √n).</p>
  </details>
  <details>
  <summary><h3>B. Evolusi bentuk bola satuan dari n = 1 ke n = 3</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan interval (n=1), poligon/cakram (n=2), dan oktahedron/bola/kubus (n=3).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan interval (n=1), poligon/cakram (n=2), dan oktahedron/bola/kubus (n=3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>n = 1: d₁, d₂, d_∞ semuanya identik menjadi |x − y|!</li>
    <li>n = 2: belah ketupat ⊂ cakram ⊂ persegi</li>
    <li>n = 3: oktahedron ⊂ bola ⊂ kubus</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di R¹, ketiga metrik d₁, d₂, dan d_∞ berimpit sempurna; pemisahan bentuk baru mulai muncul pada n ≥ 2 (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan n = 1 ke ketiga rumus metrik. 2. Pada n = 3, periksa titik sudut kubus (1,1,1): d_∞ = 1, d₂ = √3 ≈ 1,732, d₁ = 3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R³, volume bola satuan: oktahedron d₁ = 4/3 ≈ 1,333; bola d₂ = 4π/3 ≈ 4,189; kubus d_∞ = 8. Perhatikan rasio oktahedron terhadap kubus menyusut drastis dari 1/2 (n=2) menjadi 1/6 (n=3)! Latihan: hitung rasio volume bola d₁ terhadap kubus d_∞ di R⁴ (rumus (2ⁿ/n!) / 2ⁿ = 1/n!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengepakan bola.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara geometris mengapa konstanta ekuivalensi membesar saat n → ∞ (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sudut kubus satuan di Rⁿ selalu berada pada jarak Euclidean dekat dengan permukaan bola satuan.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalensi semua norma pada Rⁿ (dimensi hingga)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan dan merangkum bukti bahwa setiap dua norma ||·||_a dan ||·||_b pada Rⁿ selalu ekuivalen kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dan merangkum bukti bahwa setiap dua norma ||·||_a dan ||·||_b pada Rⁿ selalu ekuivalen kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Reduksi cukup ke membuktikan ||x|| ~ ||x||_∞</li>
    <li>Batas atas lewat ketaksamaan segitiga: ||x|| ≤ (Σ ||e_i||)·||x||_∞</li>
    <li>Batas bawah lewat nilai minimum positif ||x|| pada bola satuan kompak S^{n−1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh norma pada ruang vektor berdimensi hingga Rⁿ saling ekuivalen kuat sehingga menghasilkan topologi yang sama (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Buktikan f(x) = ||x|| kontinu terhadap ||·||_∞. 2. Karena bola satuan S_∞ = {x : ||x||_∞ = 1} kompak dan 0 ∉ S_∞, f mencapai minimum c > 0. 3. Skala x/||x||_∞ menghasilkan c·||x||_∞ ≤ ||x|| ≤ C·||x||_∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akibatnya pada Rⁿ, tidak ada norma "ajaib" yang dapat menghasilkan himpunan terbuka berbeda dari topologi Euclidean! Latihan: cari konstanta C dan c untuk norma ||(x, y)|| = 3|x| + 4|y| terhadap ||·||_∞ di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk dimensi hingga (teorema gagal di dimensi tak hingga, lihat Bab 9!).</p>
  <h4>Keterkaitan</h4>
  <p>Puncak teoretis perbandingan metrik di Rⁿ (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan teorema ini langsung pada ruang fungsi kontinu C[0, 1] yang berdimensi tak hingga.</p>
  </details>
  <details>
  <summary><h3>D. Geometri dimensi tinggi: fenomena pemusatan di sudut kubus</h3></summary>
  <p><strong>Catatan:</strong> Melihat mengapa ketika n membesar, rasio volume bola d₂ terhadap kubus d_∞ menuju nol dan diagonal kubus memanjang sebesar √n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melihat mengapa ketika n membesar, rasio volume bola d₂ terhadap kubus d_∞ menuju nol dan diagonal kubus memanjang sebesar √n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jarak pusat ke sudut kubus = √n</li>
    <li>Rasio Vol(B_2)/Vol(B_∞) = ω_n / 2ⁿ → 0</li>
    <li>Batas ekuivalensi √n dan n tidak seragam terhadap dimensi n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta ekuivalensi antara d₁, d₂, d_∞ tumbuh tak terbatas ketika n → ∞ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ω_n / 2ⁿ untuk n = 2, 3, 4, 10. 2. Amati bahwa di n = 10, bola satuan hanya mengisi ≈ 0,25% dari volume kubus satuan pembungkusnya! 3. Tarik kesimpulan untuk dimensi tak hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 100: jarak sisi kubus ke pusat tetap 1, sedangkan jarak sudut (1, ..., 1) ke pusat adalah √100 = 10! Ini memberi petunjuk kuat mengapa di n = ∞, d_∞ dan d₁ tidak lagi ekuivalen! Latihan: hitung rasio volume d₁/d_∞ = 1/n! untuk n = 3, 4, dan 5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji fenomena concentration of measure probabilistik secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi tajam menuju Bab 9 (dimensi tak hingga) (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena dua metrik ekuivalen di setiap Rⁿ, konstanta pengalinya bisa dipakai juga di R^∞.</p>
  </details>
  <details>
  <summary><h3>E. Tabel perbandingan cepat norma ℓ₁, ℓ₂, dan ℓ_∞ di Rⁿ</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan ringkasan rumus, bola satuan, konstanta terhadap d_∞, dan contoh aplikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyajikan ringkasan rumus, bola satuan, konstanta terhadap d_∞, dan contoh aplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan n = 1, 2, 3, dan n umum</li>
    <li>Kapan memakai d₁ (grid/robust outlier), d₂ (geometri fisik), d_∞ (toleransi maksimal)</li>
    <li>Pengecekan titik diagonal (1, ..., 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Rⁿ, rasio d₁/d_∞ mencapai maksimum n dan d₂/d_∞ mencapai maksimum √n tepat di vektor sudut (±1, ..., ±1) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan vektor (1, ..., 1) untuk mengecek ketajaman konstanta batas atas. 2. Gunakan vektor basis standar (1, 0, ..., 0) untuk mengecek batas bawah 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di R²⁵: d₁(0, 1⃗) = 25, d₂(0, 1⃗) = 5, d_∞(0, 1⃗) = 1. Latihan: pada R¹⁶, tentukan vektor v tak nol sehingga d₂(0, v) = 4 dan d_∞(0, v) = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum 3 metrik klasik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan dimensi hingga menuju Bab 9 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kedua vektor ekstrem (basis standar dan diagonal utama).</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Contoh berdimensi tak hingga</h2></summary>
<p><strong>Catatan:</strong> Memperlihatkan runtuhnya ekuivalensi metrik di ruang berdimensi tak hingga: C[0, 1] dengan metrik supremum vs integral (L¹), serta ruang barisan ℓ¹ vs ℓ² vs ℓ_∞.</p>
  <details>
  <summary><h3>A. Ruang fungsi kontinu C[0, 1]: metrik d_∞ versus d₁ (integral)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa d_∞(f, g) = sup|f − g| dan d₁(f, g) = ∫₀¹ |f(t) − g(t)| dt TIDAK ekuivalen pada C[0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa d_∞(f, g) = sup|f − g| dan d₁(f, g) = ∫₀¹ |f(t) − g(t)| dt TIDAK ekuivalen pada C[0, 1].</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaksamaan satu arah: d₁(f, g) ≤ d_∞(f, g)</li>
    <li>Akibat: τ(d₁) ⊆ τ(d_∞) (d_∞ lebih halus)</li>
    <li>Contoh pemisah: barisan fungsi tenda/segitiga atau f_n(t) = t^n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada C[0, 1], metrik supremum d_∞ strictly finer daripada metrik integral d₁: d₁(f, g) ≤ d_∞(f, g) namun keduanya tidak ekuivalen (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil f_n(t) = t^n dan g(t) = 0 pada [0, 1]. 2. Hitung d₁(f_n, 0) = ∫₀¹ t^n dt = 1/(n + 1) → 0! 3. Hitung d_∞(f_n, 0) = sup t^n = 1 (tidak menuju 0!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan f_n(t) = t^n, f_n konvergen ke 0 pada metrik integral d₁ (luas di bawah kurva menyusut ke 0), namun GAGAL konvergen pada metrik supremum d_∞ (puncak di t = 1 selalu tetap 1!). Latihan: buktikan hal yang sama memakai d₂(f, g) = √(∫₀¹ (f − g)² dt) (hitung ∫₀¹ t^{2n} dt = 1/(2n+1)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian bahwa (C[0, 1], d_∞) lengkap dan (C[0, 1], d₁) tidak lengkap merujuk ke Buku 03–04.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh tandingan paling terkenal atas runtuhnya Bab 8.C di dimensi tak hingga (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena ∫₀¹ |f_n − f| dt → 0 maka f_n(t) → f(t) di setiap titik.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan topologi pada ruang barisan ℓ¹ dan ℓ²</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan d₁(x, y) = Σ|x_k − y_k| dan d₂(x, y) = √(Σ(x_k − y_k)²) pada himpunan ℓ¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan d₁(x, y) = Σ|x_k − y_k| dan d₂(x, y) = √(Σ(x_k − y_k)²) pada himpunan ℓ¹.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Inklusi ruang: ℓ¹ ⊂ ℓ² ⊂ ℓ_∞</li>
    <li>Ketaksamaan: d_∞ ≤ d₂ ≤ d₁</li>
    <li>Barisan pemisah: x⁽ⁿ⁾ = (1/n, ..., 1/n, 0, ...) (n suku pertama)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada ℓ¹, berlaku d₂(x, y) ≤ d₁(x, y), namun tidak ada konstanta C sehingga d₁ ≤ C·d₂; bahkan secara topologis τ(d₂) ⊊ τ(d₁) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil vektor x⁽ⁿ⁾ dengan n suku pertama bernilai 1/n dan sisanya 0. 2. Hitung d₁(x⁽ⁿ⁾, 0) = n·(1/n) = 1 (tidak → 0!). 3. Hitung d₂(x⁽ⁿ⁾, 0) = √(n·1/n²) = 1/√n → 0!</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan x⁽ⁿ⁾ = (1/n, ..., 1/n, 0, ...) konvergen ke 0 dalam metrik ℓ², tetapi memiliki jarak ℓ¹ tetap 1! Ini sekaligus membuktikan ketidakekuivalenan topologisnya. Latihan: gunakan x⁽ⁿ⁾ yang sama untuk membuktikan d_∞ dan d₂ tidak ekuivalen pada ℓ².</p>
  <h4>Batas Cakupan</h4>
  <p>Teori ruang Banach dan Hilbert dipelajari pada Analisis Fungsional.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas contoh C[0, 1] ke ruang barisan diskrit (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap karena ℓ¹ ⊂ ℓ², kedua metriknya otomatis ekuivalen pada ℓ¹.</p>
  </details>
  <details>
  <summary><h3>C. Produk tak hingga R^ω: metrik produk vs topologi kotak (box)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan besar antara topologi yang dibangkitkan oleh metrik seragam d_u, metrik produk d_p, dan box topology (yang tak ter-metrisasi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan perbedaan besar antara topologi yang dibangkitkan oleh metrik seragam d_u, metrik produk d_p, dan box topology (yang tak ter-metrisasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik produk: d_p(x, y) = Σ 2⁻ⁿ min(1, |x_n − y_n|)</li>
    <li>Metrik seragam: d_u(x, y) = sup_n min(1, |x_n − y_n|)</li>
    <li>Bukti d_p dan d_u tidak ekuivalen pada R^ω</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R^ω, metrik produk d_p strictly coarser daripada metrik seragam d_u (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil barisan titik e⁽ⁿ⁾ yang bernilai 1 di koordinat ke-n dan 0 di koordinat lain. 2. Hitung d_p(e⁽ⁿ⁾, 0) = 2⁻ⁿ → 0. 3. Hitung d_u(e⁽ⁿ⁾, 0) = 1 (tidak → 0!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan e⁽ⁿ⁾ = (0,...,0,1,0,...) konvergen ke 0 di metrik produk d_p (karena tiap koordinat konvergen ke 0), namun gagal di metrik seragam d_u (jarak selalu 1!). Latihan: periksa apakah x⁽ⁿ⁾ = (1/n, 1/n, ...) konvergen ke 0 di kedua metrik d_p dan d_u.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian lengkap metrik pada R^ω dilanjutkan di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 05 ke topik besar topologi produk Buku 08 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan kekonvergenan koordinat-demi-koordinat dengan kekonvergenan seragam.</p>
  </details>
  <details>
  <summary><h3>D. Kekonvergenan titik-demi-titik vs seragam pada C[0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan perbedaan d₁ vs d_∞ vs d_pointwise secara geometris dengan menggambar grafik fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan perbedaan d₁ vs d_∞ vs d_pointwise secara geometris dengan menggambar grafik fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi d_∞: grafik masuk seluruhnya ke pita [f − ε, f + ε]</li>
    <li>Konvergensi d₁: luas daerah antara dua grafik menuju nol</li>
    <li>Mengapa metrik d_∞ jauh lebih ketat dan mengawetkan kekontinuan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kekonvergenan dalam (C[0, 1], d_∞) tepat adalah kekonvergenan seragam (uniform convergence) (Sutherland, 2009, Bab 16).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambarkan pita selebar 2ε di sekeliling grafik f. 2. Untuk d_∞, seluruh kurva g wajib berada di dalam pita. 3. Untuk d₁, lonjakan tinggi diizinkan asalkan alasnya sangat sempit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi tenda setinggi 100 dengan lebar alas 1/10000 memiliki d_∞ = 100 (jauh!) tetapi d₁ = (1/2)(1/10000)(100) = 0,005 (sangat dekat!). Latihan: hitung tinggi h maksimum fungsi tenda selebar alas 1/n agar d₁ = 1/n².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji konvergensi hampir di mana-mana (Teorema Lebesgue).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan ruang metrik dengan analisis real klasik (Sutherland, 2009, Bab 16).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan fungsi batas dalam (C[0, 1], d₁) pasti tetap kontinu.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa dimensi tak hingga merusak kekompakan bola satuan?</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara singkat kaitan antara gagalnya ekuivalensi metrik dan tidak kompaknya bola satuan tertutup (Lema Riesz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara singkat kaitan antara gagalnya ekuivalensi metrik dan tidak kompaknya bola satuan tertutup (Lema Riesz).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Di Rⁿ, bola satuan tertutup kompak (Heine–Borel)</li>
    <li>Di ℓ², barisan ortonormal e⁽ⁿ⁾ berada di bola satuan tertutup tapi ||e⁽ⁿ⁾ − e⁽ᵐ⁾||₂ = √2!</li>
    <li>Akibat: tidak ada subbarisan konvergen ⇒ bola satuan tidak kompak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah ruang bernorma berdimensi tak hingga tidak pernah memiliki bola satuan tertutup yang kompak (Sutherland, 2009, Bab 13).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil vektor basis e⁽¹⁾, e⁽²⁾, ... di bola satuan ℓ². 2. Hitung jarak antar-dua vektor berbeda: √(1² + 1²) = √2. 3. Tidak ada subbarisan Cauchy yang bisa diekstrak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di ℓ², bola satuan tertutup terbatas dan tertutup, namun TIDAK kompak (contoh penyangkal Heine–Borel di dimensi tak hingga!). Latihan: hitung jarak ||e⁽ⁿ⁾ − e⁽ᵐ⁾||₁ di ℓ¹ dan ||e⁽ⁿ⁾ − e⁽ᵐ⁾||_∞ di ℓ_∞.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada intuisi geometris.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar ke konsep kekompakan di Buku 11–14 (Sutherland, 2009, Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan teorema Heine–Borel (tertutup + terbatas ⇒ kompak) di ruang fungsi C[0, 1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Metrik padanan pada ruang barisan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis dua metrik standar ekuivalen pada ruang barisan R^ω (menggunakan min(1, |x_n − y_n|) vs |x_n − y_n|/(1 + |x_n − y_n|)) dan membuktikan keduanya membangkitkan kekonvergenan koordinat-demi-koordinat.</p>
  <details>
  <summary><h3>A. Metrik produk standar D₁(x, y) = Σ 2⁻ⁿ min(1, |x_n − y_n|)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa D₁ merupakan metrik terbatas pada R^ω dengan diameter 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa D₁ merupakan metrik terbatas pada R^ω dengan diameter 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konvergensi mutlak deret karena 0 ≤ suku ≤ 2⁻ⁿ</li>
    <li>Aksioma non-negatif, simetri, dan ketaksamaan segitiga suku demi suku</li>
    <li>Jaminan diameter(R^ω, D₁) = 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D₁(x, y) = Σ_{n=1}^∞ 2⁻ⁿ min(1, |x_n − y_n|) adalah metrik terbatas pada ruang seluruh barisan real R^ω (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan fakta d* = min(1, |a − b|) adalah metrik di R. 2. Jumlahkan dengan bobot positif 2⁻ⁿ. 3. Verifikasi Σ_{n=1}^∞ 2⁻ⁿ = 1 < ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jarak antara x = (0, 0, ...) dan y = (1, 1, 1, ...) adalah Σ 2⁻ⁿ = 1; sedangkan untuk z = (1/2, 1/2, ...) jaraknya Σ 2⁻ⁿ(1/2) = 1/2. Latihan: hitung D₁((1, 0, 1, 0, ...), (0, 0, 0, ...)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk produk terhitung R^ω.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 5 subbab E (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memulai penjumlahan dari n = 0 dengan bobot 2⁻ⁿ lalu mengklaim diameter = 1 (nilainya jadi 2!).</p>
  </details>
  <details>
  <summary><h3>B. Metrik alternatif D₂(x, y) = Σ 2⁻ⁿ |x_n − y_n|/(1 + |x_n − y_n|)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan D₁ dan D₂ serta membuktikan keduanya ekuivalen kuat pada seluruh R^ω!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan D₁ dan D₂ serta membuktikan keduanya ekuivalen kuat pada seluruh R^ω!</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketaksamaan dasar: (1/2) min(1, t) ≤ t/(1 + t) ≤ min(1, t) untuk semua t ≥ 0!</li>
    <li>Akibat langsung: (1/2) D₁(x, y) ≤ D₂(x, y) ≤ D₁(x, y)</li>
    <li>Keduanya menghasilkan topologi produk yang sama persis</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R^ω, berlaku (1/2) D₁(x, y) ≤ D₂(x, y) ≤ D₁(x, y), sehingga D₁ dan D₂ ekuivalen kuat (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek t ≤ 1: t/2 ≤ t/(1+t) ≤ t. 2. Cek t > 1: 1/2 < t/(1+t) < 1. 3. Kalikan tiap suku dengan 2⁻ⁿ lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi t = 1: (1/2)(1) = 1/2 ≤ 1/2 ≤ 1; t = 3: (1/2)(1) = 1/2 ≤ 3/4 ≤ 1! Latihan: cari jarak D₂ untuk x = (0, 0, ...) dan y = (1, 1, 1, ...).</p>
  <h4>Batas Cakupan</h4>
  <p>Bisa digeneralisasi ke bobot c_n > 0 mana pun asalkan Σ c_n < ∞.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh klasik ekuivalensi kuat di ruang berdimensi tak hingga (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dimensi tak hingga melarang adanya dua metrik yang ekuivalen kuat (yang gagal adalah norma-norma berbeda seperti ℓ¹ dan ℓ²!).</p>
  </details>
  <details>
  <summary><h3>C. Metrik ketiga D₃(x, y) = sup_n {min(1, |x_n − y_n|) / n}</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metrik berbasis supremum berbobot 1/n dari buku Munkres dan membuktikan kesetaraannya dengan topologi produk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan metrik berbasis supremum berbobot 1/n dari buku Munkres dan membuktikan kesetaraannya dengan topologi produk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi D₃(x, y) = sup_{n≥1} (d*(x_n, y_n) / n)</li>
    <li>Faktor peluruh 1/n menekan pengaruh ekor koordinat besar</li>
    <li>Bukti D₃ juga menginduksi konvergensi koordinat-demi-koordinat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>D₃(x, y) = sup_{n≥1} {min(1, |x_n − y_n|)/n} adalah metrik yang menginduksi topologi produk pada R^ω (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk membuktikan D₃(x⁽ᵏ⁾, x) → 0 ⇒ x⁽ᵏ⁾_n → x_n, amati |x⁽ᵏ⁾_n − x_n| ≤ n·D₃. 2. Untuk arah sebaliknya, pilih N sehingga 1/N < ε lalu buat N koordinat pertama < ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ε = 0,1: cukup perhatikan 10 koordinat pertama (karena untuk n > 10, d*/n ≤ 1/11 < 0,1 otomatis!). Latihan: buktikan bahwa D₃(e⁽ᵏ⁾, 0) = 1/k → 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan metrik seragam sup_n d*(x_n, y_n) yang tanpa pembagi 1/n!</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konstruksi populer pada Munkres (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi n sehingga kembali menjadi metrik seragam yang lebih halus.</p>
  </details>
  <details>
  <summary><h3>D. Bukti D₁, D₂, D₃ mengawetkan konvergensi koordinat-demi-koordinat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa dalam D₁, D₂, maupun D₃, barisan x⁽ᵏ⁾ → x ⇔ x⁽ᵏ⁾_n → x_n untuk setiap n ∈ Z⁺.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa dalam D₁, D₂, maupun D₃, barisan x⁽ᵏ⁾ → x ⇔ x⁽ᵏ⁾_n → x_n untuk setiap n ∈ Z⁺.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah (⇒): suku tunggal 2⁻ⁿ d*(x⁽ᵏ⁾_n, x_n) ≤ D₁(x⁽ᵏ⁾, x) → 0</li>
    <li>Arah (⇐): potong deret pada ekor N dengan Σ_{n>N} 2⁻ⁿ = 2⁻ᴺ < ε/2</li>
    <li>Kontrol terhingga pada N koordinat pertama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada R^ω, D₁(x⁽ᵏ⁾, x) → 0 jika dan hanya jika ∀ n ≥ 1, |x⁽ᵏ⁾_n − x_n| → 0 (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Diberikan ε > 0, pilih N sehingga 2⁻ᴺ < ε/2. 2. Karena N koordinat pertama masing-masing → 0, pilih K sehingga ∀ k ≥ K, Σ_{n=1}^N 2⁻ⁿ d* < ε/2. 3. Jumlahkan kepala + ekor < ε.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Barisan x⁽ᵏ⁾ = (1/k, 2/k, 3/k, ...) konvergen ke 0 di D₁ meski koordinat ke-k bernilai 1! Cek: setiap koordinat n tetap memenuhi n/k → 0 saat k → ∞. Latihan: pilih nilai N eksplisit untuk ekor D₁ agar < 0,01 (2⁻ᴺ < 0,01 ⇒ N = 7).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada topologi seragam atau kotak (box topology).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan sifat universal metrik produk (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai argumen konvergensi koordinat untuk menyimpulkan D_u(x⁽ᵏ⁾, 0) → 0.</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan dengan metrik bobot lain yang gagal (misal 2⁻ⁿ diganti 1/n)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa deret harmonik Σ (1/n) min(1, |x_n − y_n|) DIVERGEN sehingga gagal membentuk metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa deret harmonik Σ (1/n) min(1, |x_n − y_n|) DIVERGEN sehingga gagal membentuk metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat wajib bobot w_n > 0 agar Σ w_n < ∞</li>
    <li>Contoh bobot valid: 2⁻ⁿ, 3⁻ⁿ, 1/n², 1/(n(n+1))</li>
    <li>Contoh bobot gagal: 1/n, 1/√n</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Deret Σ w_n d*(x_n, y_n) terdefinisi di seluruh R^ω jika dan hanya jika Σ_{n=1}^∞ w_n < ∞ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek kekonvergenan deret positif Σ w_n. 2. Jika konvergen, seluruh metrik produk dengan bobot berbeda tersebut tetap ekuivalen secara topologis (sama-sama topologi produk!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk w_n = 1/n², Σ w_n = π²/6 < ∞ sehingga valid membentuk metrik produk. Sebaliknya w_n = 1/n memberi jarak ∞ antara (0, 0, ...) dan (1, 1, ...). Latihan: uji apakah bobot w_n = 1/(n(n+1)) menghasilkan metrik valid berdiameter 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk bobot positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian ruang barisan menuju Tabel Bab 11 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bobot yang berbeda (misal 2⁻ⁿ vs 3⁻ⁿ) menghasilkan topologi berbeda pada R^ω.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel metrik dan topologinya</h2></summary>
<p><strong>Catatan:</strong> Menyediakan tabel rujukan cepat berbagai pasangan metrik beserta status ekuivalensi kuat, seragam, topologis, kelengkapan, dan keterbatasannya.</p>
  <details>
  <summary><h3>A. Tabel perbandingan metrik pada R dan Rⁿ</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pasangan metrik di R dan Rⁿ: d₁, d₂, d_∞, d_w, d_p, d_F (pos Prancis), d_R (sungai), d_disc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pasangan metrik di R dan Rⁿ: d₁, d₂, d_∞, d_w, d_p, d_F (pos Prancis), d_R (sungai), d_disc.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Status ekuivalen kuat / seragam / topologis</li>
    <li>Keterbatasan dan kelengkapan</li>
    <li>Konstanta perbandingan (c, C)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh metrik norma pada Rⁿ saling ekuivalen kuat, sedangkan d_F, d_R, dan d_disc strictly finer daripada d₂ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan tabel sebagai cek cepat sebelum membuktikan. 2. Perhatikan perbedaan antara 'ekuivalen topologis' dan 'mengawetkan kelengkapan'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan baris kunci: d₁ vs d₂ di Rⁿ → kuat (c=1, C=√n); d₂ vs d_F di R² → tidak ekuivalen (τ(d₂) ⊊ τ(d_F)); d₂ vs d_disc di R → tidak ekuivalen. Latihan: tambahkan satu baris untuk metrik d_b = d₂/(1 + d₂) di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Merujuk ke pembuktian Bab 2–4.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan sebagai rujukan cepat Bab 13–14 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat 'tidak ekuivalen' ketika sebenarnya ekuivalen topologis (hanya gagal kuat).</p>
  </details>
  <details>
  <summary><h3>B. Tabel transformasi metrik d ↦ f(d)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fungsi f klasik (min(1, t), t/(1+t), √t, ln(1+t), arctan t, t²) beserta status aksioma metrik dan tingkat ekuivalensinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum fungsi f klasik (min(1, t), t/(1+t), √t, ln(1+t), arctan t, t²) beserta status aksioma metrik dan tingkat ekuivalensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mana yang selalu membentuk metrik (subaditif)</li>
    <li>Mana yang gagal (t²)</li>
    <li>Status ekuivalensi kuat vs seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh transformasi cekung naik f dengan f(0) = 0 dan kontinu di 0 menghasilkan metrik yang ekuivalen seragam dengan d (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat f(a+b) ≤ f(a) + f(b). 2. Cek apakah f(t)/t terbatas di bawah > 0 (untuk kuat). 3. Catat apakah f terbatas (membuat ruang jadi terbatas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>f(t) = min(1, t): metrik, terbatas, seragam, tidak kuat. f(t) = 5t: metrik, tak terbatas (bila d tak terbatas), kuat. f(t) = t²: BUKAN metrik. Latihan: klasifikasikan f(t) = t/(2 + t).</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus transformasi fungsi real atas nilai jarak d.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan latihan Bab 4.C dan Bab 13 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(t) = arctan(t) gagal menjadi metrik (faktanya subaditif dan kontinu naik sehingga metrik terbatas!).</p>
  </details>
  <details>
  <summary><h3>C. Tabel perbandingan metrik pada dimensi tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Merangkum C[0, 1] (d_∞ vs d₁ vs d₂), ℓ¹, ℓ², dan R^ω (D₁, D₂, D₃ vs d_u).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum C[0, 1] (d_∞ vs d₁ vs d₂), ℓ¹, ℓ², dan R^ω (D₁, D₂, D₃ vs d_u).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat inklusi topologi (lebih halus / lebih kasar)</li>
    <li>Kelengkapan masing-masing pasangan</li>
    <li>Barisan pemisah baku</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada dimensi tak hingga, kesamaan himpunan tidak menjamin ekuivalensi metrik (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek arah ketaksamaan antar-metrik. 2. Gunakan barisan pemisah baku (t^n, e⁽ⁿ⁾, (1/n,...,1/n)) untuk memverifikasi ketidakekuivalenan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>C[0, 1]: d_∞ (lengkap, halus) vs d₁ (tidak lengkap, kasar). R^ω: D₁ ~ D₂ (kuat) ~ D₃ (topologis), semuanya strictly coarser daripada d_u. Latihan: sebutkan barisan pemisah antara D₃ dan d_u di R^ω.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan dari Bab 9–10.</p>
  <h4>Keterkaitan</h4>
  <p>Membantu menghindari jebakan dimensi hingga di Bab 12 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar arah inklusi antara τ(d₁) dan τ(d_∞) pada C[0, 1].</p>
  </details>
  <details>
  <summary><h3>D. Tabel status sifat topologis vs sifat metris</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sifat yang invarian di bawah ekuivalensi topologis dari sifat yang bergantung pada metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan sifat yang invarian di bawah ekuivalensi topologis dari sifat yang bergantung pada metrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Invarian topologis: terbuka, tertutup, limit, kontinu, kompak, terhubung, separable</li>
    <li>Non-invarian (sifat metris): terbatas, Cauchy, lengkap, kontinu seragam, diameter</li>
    <li>Sifat yang awet di bawah kuat/seragam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi seragam mengawetkan barisan Cauchy dan kekontinuan seragam, tetapi tetap belum tentu mengawetkan keterbatasan (Munkres, 2000, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kolom sifat sebelum menarik kesimpulan dari ekuivalensi. 2. Pastikan memakai tingkat ekuivalensi yang cukup kuat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan A yang terbatas di d₁ belum tentu terbatas di d₂ = |x − y| (jika d₁ = d/(1+d)); namun jika d₁ dan d₂ ekuivalen kuat, keterbatasan pasti sama! Latihan: tentukan sifat mana yang awet di bawah d(x, y) = |arctan x − arctan y| pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan daftar taksonomi seluruh sifat topologi.</p>
  <h4>Keterkaitan</h4>
  <p>Rangkuman konseptual dari Bab 1.E dan Bab 2.B (Munkres, 2000, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa diameter atau jarak titik-ke-himpunan adalah sifat topologis.</p>
  </details>
  <details>
  <summary><h3>E. Checklist 4 langkah membandingkan dua metrik baru</h3></summary>
  <p><strong>Catatan:</strong> Prosedur operasional cepat saat menghadapi pasangan metrik asing di ujian atau soal riset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Prosedur operasional cepat saat menghadapi pasangan metrik asing di ujian atau soal riset.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: verifikasi keduanya benar-benar metrik</li>
    <li>Langkah 2: bandingkan bentuk bola atau cari ketaksamaan satu arah</li>
    <li>Langkah 3: coba buktikan kuat (c, C), bila gagal coba seragam, lalu topologis; Langkah 4: jika curiga berbeda, cari 1 barisan pemisah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutan pemeriksaan sistematis mencegah upaya sia-sia membuktikan ekuivalensi yang salah (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji contoh titik kecil. 2. Coba buktikan c·d₁ ≤ d₂ ≤ C·d₁. 3. Bila rasio menuju 0/∞, uji d₁(x_n, x) → 0 ⇔ d₂(x_n, x) → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d₁ = |x − y| dan d₂ = |x − y|/(1 + |x − y|) di R: rasio menuju 0 (bukan kuat), tetapi d₁ < ε ⇒ d₂ < ε dan d₂ < ε ⇒ d₁ < ε/(1−ε) (seragam!). Latihan: terapkan checklist pada |x − y| dan |x − y| + |x² − y²| di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan metodologis.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup bab referensi menuju Bab 12 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyerah saat konstanta Lipschitz global gagal tanpa mengecek ekuivalensi topologis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum metrik ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Mengumpulkan lima kesalahan konseptual dan pembuktian tersering terkait metrik ekuivalen, subruang, dan dimensi tak hingga.</p>
  <details>
  <summary><h3>A. Mengira 'ekuivalen' selalu berarti sama jarak atau sama kuat</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi kekeliruan menuntut c·d₁ ≤ d₂ ≤ C·d₁ saat soal hanya meminta ekuivalensi topologis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi kekeliruan menuntut c·d₁ ≤ d₂ ≤ C·d₁ saat soal hanya meminta ekuivalensi topologis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi topologis hanya menuntut τ(d₁) = τ(d₂)</li>
    <li>Peran δ(x, ε) yang boleh bergantung pada titik x</li>
    <li>Contoh |x − y| dan |x³ − y³| di R</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika penulis tidak menyebutkan 'kuat' atau 'seragam', istilah 'metrik ekuivalen' dalam topologi umumnya berarti ekuivalen secara topologis (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa dulu definisi yang diminta soal. 2. Bila hanya topologis, biarkan δ bergantung pada x (seperti δ = ε/(3x² + 3|x| + 1)). 3. Jangan membuang jawaban benar hanya karena gagal mencari konstanta global.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kesalahan: "|x − y| dan |x³ − y³| tidak ekuivalen karena rasio |x³−y³|/|x−y| tak terbatas". Benar: keduanya ekuivalen TOPOLOGIS, hanya tidak ekuivalen kuat/seragam! Latihan: cari δ(x, ε) yang menunjukkan |x − y| dan |x³ − y³| ekuivalen topologis di sekitar x = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada Bab 2 subbab B dan D.</p>
  <h4>Keterkaitan</h4>
  <p>Meluruskan salah paham paling umum pada Bab 1–4 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua metrik memiliki topologi berbeda dari rasio d₂/d₁ yang tak terbatas.</p>
  </details>
  <details>
  <summary><h3>B. Mengklaim himpunan terbuka di subruang A harus terbuka di X</h3></summary>
  <p><strong>Catatan:</strong> Membedah kesalahan melupakan kata 'relatif terhadap A' pada soal ruang bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah kesalahan melupakan kata 'relatif terhadap A' pada soal ruang bagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh [0, 1/2) terbuka di A = [0, 1] namun tidak terbuka di R</li>
    <li>Contoh {0} terbuka di Z ⊂ R namun tidak terbuka di R</li>
    <li>Solusi: selalu tulis B_A(a, r) = B_X(a, r) ∩ A</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbukaan adalah sifat relatif terhadap ruang tempatnya tinggal, bukan sifat bawaan himpunan semata (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek ruang induk yang sedang dibicarakan. 2. Bila bekerja di subruang A, selalu iriskan bola terbuka dengan A. 3. Nyatakan statusnya secara lengkap ('terbuka di A', 'tidak terbuka di R').</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Himpunan A = [0, 1] selalu terbuka dan tertutup di dalam dirinya sendiri! Latihan: pada A = {0} ∪ [1, 2] ⊂ R, sebutkan dua himpunan yang terbuka di A tetapi tidak terbuka di R.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada Bab 6 subbab B.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan di Bab 14 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan {0} tertutup tetapi tidak terbuka di subruang Z ⊂ R.</p>
  </details>
  <details>
  <summary><h3>C. Menerapkan ekuivalensi semua norma pada ruang berdimensi tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan kegagalan total teorema dimensi hingga pada C[0, 1], ℓ¹, dan ℓ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan kegagalan total teorema dimensi hingga pada C[0, 1], ℓ¹, dan ℓ².</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh gagal: d₁ vs d_∞ pada C[0, 1]</li>
    <li>Contoh gagal: d₁ vs d₂ pada ℓ¹</li>
    <li>Penyebab: bola satuan tertutup tak lagi kompak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema 'semua norma ekuivalen' hanya berlaku ketika dim(V) < ∞ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa dimensi ruang vektor terlebih dahulu. 2. Bila tak hingga, selalu cek dengan barisan pemisah (t^n, e⁽ⁿ⁾). 3. Jangan pernah mengutip teorema dimensi hingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Di C[0, 1], d_∞(t^n, 0) = 1 sedangkan d₁(t^n, 0) = 1/(n+1) → 0. Latihan: sebutkan mengapa bukti batas bawah minimum c > 0 di Bab 8.C gagal pada (C[0, 1], d_∞).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada Bab 8.C dan Bab 9.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah generalisasi ceroboh di analisis fungsional (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan integral dan supremum memberikan konsep kedekatan yang sama pada fungsi kontinu.</p>
  </details>
  <details>
  <summary><h3>D. Menyimpulkan kelengkapan Cauchy dari ekuivalensi topologis</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi anggapan bahwa ruang yang homeomorfik dengan R pasti lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengkoreksi anggapan bahwa ruang yang homeomorfik dengan R pasti lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>(0, 1) homeomorfik dengan R (lewat tan(π(x−1/2))), tapi (0, 1) TIDAK lengkap!</li>
    <li>Barisan 1/n Cauchy di (0, 1) tapi limit 0 ∉ (0, 1)</li>
    <li>Hanya ekuivalensi seragam yang mengawetkan sifat Cauchy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kelengkapan adalah sifat metris/seragam, bukan sifat topologis (Munkres, 2000, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan pertanyaan 'apakah homeomorfik/ekuivalen topologis?' dari 'apakah lengkap?'. 2. Uji kelengkapan langsung dengan barisan Cauchy pada metrik tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan d₂(x, y) = |arctan x − arctan y|, ruangnya tetap ekuivalen topologis dengan R, tetapi x_n = n Cauchy dan tidak konvergen! Latihan: berikan contoh metrik pada (0, ∞) yang ekuivalen topologis dengan Euclidean namun lengkap (petunjuk: |ln x − ln y|).</p>
  <h4>Batas Cakupan</h4>
  <p>Mengacu pada Bab 1.E dan Bab 5.D.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat krusial untuk analisis real (Munkres, 2000, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena d₁ ~ d₂ dan d₁ lengkap, maka d₂ lengkap' tanpa memeriksa kesetaraan seragam.</p>
  </details>
  <details>
  <summary><h3>E. Menggunakan bukti satu arah untuk mengklaim ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Memperingatkan bahwa membuktikan B_{d₁}(x, δ) ⊆ B_{d₂}(x, ε) hanya membuktikan τ(d₂) ⊆ τ(d₁), bukan kesamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperingatkan bahwa membuktikan B_{d₁}(x, δ) ⊆ B_{d₂}(x, ε) hanya membuktikan τ(d₂) ⊆ τ(d₁), bukan kesamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Butuh dua arah: d₁ ⇒ d₂ dan d₂ ⇒ d₁</li>
    <li>Contoh jebakan: d₂ ≤ d_disc selalu benar, tapi kebalikannya salah!</li>
    <li>Daftar periksa bukti dua arah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pembuktian ekuivalensi wajib menyertakan kedua arah inklusi himpunan terbuka (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri label jelas 'Arah (⇒)' dan 'Arah (⇐)' pada setiap bukti. 2. Pastikan kedua arah terbukti dengan konstanta δ yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada C[0, 1], d₁ ≤ d_∞ hanya membuktikan bahwa setiap himpunan terbuka d₁ juga terbuka d_∞ (τ(d₁) ⊆ τ(d_∞)), BUKAN bahwa keduanya sama! Latihan: identifikasi arah mana yang gagal saat mencoba membuktikan ekuivalensi antara d₂ dan d_R (metrik sungai) di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus trivially identical (d₁ = d₂).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin logika di Bab 13 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menulis bukti setelah menemukan satu ketaksamaan d₁ ≤ C·d₂.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan kesetaraan</h2></summary>
<p><strong>Catatan:</strong> Latihan berjenjang membuktikan atau menyangkal ekuivalensi kuat, seragam, dan topologis pada R, R², Rⁿ, dan ruang fungsi.</p>
  <details>
  <summary><h3>A. Latihan membuktikan ekuivalensi kuat di R² dan R³</h3></summary>
  <p><strong>Catatan:</strong> Mencari konstanta c, C > 0 terbaik untuk metrik berbobot dan kombinasi linier d₁, d₂, d_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari konstanta c, C > 0 terbaik untuk metrik berbobot dan kombinasi linier d₁, d₂, d_∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik d_w(x, y) = 3|x₁ − y₁| + |x₂ − y₂|</li>
    <li>Metrik d_m = d₁ + d_∞</li>
    <li>Metrik d_s = √(2(x₁−y₁)² + 5(x₂−y₂)² + 3(x₃−y₃)²)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan c·d_ref ≤ d ≤ C·d_ref berlaku untuk semua pasangan titik (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji vektor basis standar untuk batas awal. 2. Buktikan secara aljabar untuk seluruh titik. 3. Periksa kesamaan di kedua ujung batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d_m = d₁ + d_∞ terhadap d_∞ di R²: 2·d_∞ ≤ d_m ≤ 3·d_∞ (karena d_∞ ≤ d₁ ≤ 2·d_∞). Latihan: cari (c, C) terbaik untuk (a) 3|x₁−y₁| + |x₂−y₂| vs d₁, (b) d₂ + d_∞ vs d₂ di R³.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 2.A dan Bab 4.B (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa batas bawah c tercapai ketika salah satu koordinat beda bernilai 0.</p>
  </details>
  <details>
  <summary><h3>B. Latihan menguji metrik transformasi f(d)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah d_f adalah metrik dan apakah ekuivalen kuat, seragam, atau topologis dengan d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah d_f adalah metrik dan apakah ekuivalen kuat, seragam, atau topologis dengan d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>f(t) = 2t/(1 + t)</li>
    <li>f(t) = t^{1/3}</li>
    <li>f(t) = max(t, 1) (jebakan!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan uji subaditif f(a+b) ≤ f(a)+f(b) dan f(0) = 0 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa tiga aksioma metrik. 2. Cek rasio f(t)/t saat t → 0 dan t → ∞. 3. Tentukan tingkat ekuivalensi tertinggi yang terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: f(t) = 2t/(1+t) adalah metrik terbatas (< 2) yang ekuivalen seragam tetapi tidak kuat dengan d (saat t → ∞, f(t)/t → 0). Latihan: uji status (a) d_f = √(d) pada R, (b) d_f = d + min(1, d) pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus fungsi kontinu dari nilai jarak d.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.C dan Bab 5 (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira f(t) = t^{1/3} gagal memenuhi ketaksamaan segitiga (faktanya (a+b)^{1/3} ≤ a^{1/3} + b^{1/3} benar!).</p>
  </details>
  <details>
  <summary><h3>C. Latihan menyangkal ekuivalensi dengan barisan pemisah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu barisan konkret untuk menggugurkan klaim ekuivalensi pada metrik eksotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun satu barisan konkret untuk menggugurkan klaim ekuivalensi pada metrik eksotik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik loncatan/diskrit di sebagian titik</li>
    <li>Metrik pos Prancis di titik (2, 2)</li>
    <li>C[0, 1] dengan d₁ vs d_∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cukup satu titik x dan satu barisan (x_n) yang konvergen di satu metrik tetapi gagal di metrik lain (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan titik x yang bentuk bolanya berbeda. 2. Konstruksi x_n mendekati x di metrik A. 3. Buktikan d_B(x_n, x) tidak → 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada R dengan metrik d(x, y) = 0 jika x=y, 1+|x−y| jika x≠y (isolated diskrit): x_n = 1/n → 0 di d₂, tetapi d(x_n, 0) > 1 (tidak konvergen!). Latihan: buktikan d_F (pos Prancis) dan d₂ tidak ekuivalen di sekitar titik (0, 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 3.D.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 4.D (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik asal (0, 0) saat menyangkal metrik pos Prancis (di asal, bolanya justru sama dengan d₂!).</p>
  </details>
  <details>
  <summary><h3>D. Latihan membedakan kuat, seragam, dan topologis pada R</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan pasangan metrik pada R ke tingkat ekuivalensi yang paling tepat (hanya topologis, seragam non-kuat, atau kuat).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan pasangan metrik pada R ke tingkat ekuivalensi yang paling tepat (hanya topologis, seragam non-kuat, atau kuat).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>|x − y| vs |e^x − e^y|</li>
    <li>|x − y| vs |x − y| + |x² − y²|</li>
    <li>|x − y| vs 4|x − y|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu uji apakah f dan f⁻¹ kontinu seragam serta apakah |f'(x)| terbatas dari atas dan bawah > 0 (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk d_f(x, y) = |f(x) − f(y)|, gunakan Teorema Nilai Rata-Rata: d_f/d = |f'(c)|. 2. Bila 0 < m ≤ |f'| ≤ M < ∞, kuat! 3. Bila tak terbatas atau → 0, uji seragam dan topologis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: |e^x − e^y| di R: f'(x) = e^x tidak terbatas dari atas dan → 0 saat x → −∞, namun e^x homeomorfisme R → (0, ∞), sehingga hanya ekuivalen TOPOLOGIS (bukan seragam, bukan kuat!). Latihan: klasifikasikan (a) |x − y| vs |sin(x) − sin(y)| pada (−π/2, π/2), (b) |x − y| vs |2x + 3 − (2y + 3)| pada R.</p>
  <h4>Batas Cakupan</h4>
  <p>Gunakan kalkulus dasar pada fungsi mulus f.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan penuh Bab 2 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan |sin x − sin y| adalah metrik di seluruh R (gagal identitas: sin 0 = sin π = 0!).</p>
  </details>
  <details>
  <summary><h3>E. Latihan membandingkan kehalusan τ(d₁) ⊆ τ(d₂)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah satu metrik strictly finer, ekuivalen, atau tidak dapat dibandingkan (incomparable).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah satu metrik strictly finer, ekuivalen, atau tidak dapat dibandingkan (incomparable).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metrik d_R (sungai) vs d_disc</li>
    <li>Dua metrik 'pos Prancis' berpusat di titik berbeda: P₁ = (0, 0) dan P₂ = (1, 0)</li>
    <li>Metrik p-adik vs Euclidean (sekilas)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua metrik tak sebanding bila masing-masing memiliki satu himpunan terbuka yang tidak terbuka di metrik lainnya (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji τ(d₁) ⊆ τ(d₂). 2. Uji τ(d₂) ⊆ τ(d₁). 3. Bila keduanya gagal, nyatakan tak sebanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d_F₁ (berpusat di (0,0)) dan d_F₂ (berpusat di (1,0)) di R²: ruas garis vertikal melalui (0,0) terbuka di d_F₁ tetapi tidak di d_F₂, sedangkan ruas vertikal melalui (1,0) terbuka di d_F₂ tetapi tidak di d_F₁. Jadi keduanya tak sebanding! Latihan: bandingkan kehalusan τ(d₂), τ(d_R), dan τ(d_disc) di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi kisi lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan Bab 4 Buku 06 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua pasangan metrik pada X pasti bisa diurutkan salah satunya lebih halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan ruang bagian</h2></summary>
<p><strong>Catatan:</strong> Latihan mengidentifikasi bola relatif, himpunan terbuka/tertutup relatif, closure/interior relatif, dan status kelengkapan pada berbagai subruang A ⊆ X.</p>
  <details>
  <summary><h3>A. Latihan menentukan bola terbuka relatif B_A(a, r)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan menggambarkan B_A(a, r) = B_X(a, r) ∩ A untuk subruang interval, lingkaran, dan himpunan diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menggambarkan B_A(a, r) = B_X(a, r) ∩ A untuk subruang interval, lingkaran, dan himpunan diskrit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A = [0, 1] ∪ {2} ⊂ R</li>
    <li>A = S¹ (lingkaran satuan) ⊂ R²</li>
    <li>A = Z² ⊂ R² dengan d₁ dan d₂</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selalu hitung bola di X terlebih dahulu, kemudian ambil irisannya dengan A (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis definisi B_X(a, r). 2. Potong dengan syarat keanggotaan A. 3. Sederhanakan bentuk himpunan akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = [0, 1] ∪ {2} ⊂ R: B_A(2, 0,5) = (1,5, 2,5) ∩ A = {2} (titik terisolasi!), sedangkan B_A(2, 1,5) = (0,5, 1] ∪ {2}. Latihan: tentukan B_A(a, r) untuk A = S¹ di R² pada a = (1, 0), r = 1 dan r = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pada metrik standar R dan R².</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab A (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bagian {2} yang muncul kembali saat jari-jari r > 1.</p>
  </details>
  <details>
  <summary><h3>B. Latihan klasifikasi terbuka relatif, tertutup relatif, dan clopen</h3></summary>
  <p><strong>Catatan:</strong> Menentukan status setiap himpunan bagian U ⊆ A di dalam A maupun di dalam ruang induk X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan status setiap himpunan bagian U ⊆ A di dalam A maupun di dalam ruang induk X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>U = (0, 1] di dalam A = (0, 2]</li>
    <li>U = {2} di dalam A = [0, 1] ∪ {2}</li>
    <li>U = Q ∩ [0, 1] di dalam A = Q</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>U terbuka di A ⇔ ∃ V terbuka di X dengan U = V ∩ A; clopen = terbuka sekaligus tertutup di A (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari V terbuka di X sehingga U = V ∩ A. 2. Cari K tertutup di X sehingga U = K ∩ A. 3. Bandingkan dengan statusnya di X.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada A = [0, 1] ∪ {2}: {2} clopen di A (terbuka: (1,5, 2,5) ∩ A; tertutup: {2} tertutup di R!), namun di R {2} hanya tertutup dan TIDAK terbuka. Latihan: uji status (a) [1, 2) di A = [0, 2), (b) {1/n : n ≥ 1} di A = {1/n : n ≥ 1} ∪ {0}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang contoh Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab B–C (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa himpunan tidak mungkin sekaligus terbuka dan tertutup di A.</p>
  </details>
  <details>
  <summary><h3>C. Latihan menghitung cl_A(S) dan int_A(S) relatif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penutupan dan interior suatu himpunan S di dalam A versus di ruang induk X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan penutupan dan interior suatu himpunan S di dalam A versus di ruang induk X.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>X = R, A = (0, 2), S = (0, 1]</li>
    <li>X = R, A = [0, 1] ∪ [2, 3], S = [0, 1]</li>
    <li>X = R², A = sumbu x, S = {(x, 0) : 0 < x < 1}</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>cl_A(S) = cl_X(S) ∩ A, sedangkan int_A(S) bisa jauh lebih besar dari int_X(S) (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung cl_X(S) lalu iris dengan A. 2. Cari titik a ∈ S yang memiliki bola relatif B_A(a, r) ⊆ S untuk mendapatkan int_A(S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada X = R², A = sumbu x, S = (0, 1) × {0}: int_{R²}(S) = ∅, tetapi int_A(S) = S! Sedangkan cl_{R²}(S) = [0, 1] × {0} = cl_A(S). Latihan: hitung cl_A(S) dan int_A(S) untuk X = R, A = [0, ∞), S = [0, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada ketajaman batas.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab D (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan int_A(S) = ∅ setiap kali int_X(S) = ∅.</p>
  </details>
  <details>
  <summary><h3>D. Latihan menguji kelengkapan subruang A ⊂ R dan R²</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah subruang A lengkap terhadap metrik Euclidean dengan mengecek ketertutupan A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan apakah subruang A lengkap terhadap metrik Euclidean dengan mengecek ketertutupan A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>A = Z, Q, R \ Q, [0, ∞), (0, ∞), S¹</li>
    <li>A = {1/n : n ∈ Z⁺} vs {1/n : n ∈ Z⁺} ∪ {0}</li>
    <li>A = {(x, 1/x) : x > 0} (hiperbola tertutup di R²!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena Rⁿ lengkap, subruang A ⊆ Rⁿ lengkap ⇔ A tertutup di Rⁿ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah semua limit barisan konvergen di A tetap berada di A. 2. Bila tidak, tuliskan satu barisan Cauchy eksplisit yang gagal konvergen di A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: hiperbola H = {(x, 1/x) : x > 0} TIDAK terbatas di R², namun TERTUTUP di R², sehingga H lengkap! Latihan: tentukan status kelengkapan (a) A = {1/n : n ≥ 1} ∪ {0}, (b) A = Q ∩ [0, 1], (c) A = {(x, y) : xy ≥ 1} di R².</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus subruang dari ruang lengkap Rⁿ.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 6 subbab E (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan hiperbola xy = 1 tidak lengkap hanya karena tak terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Latihan pewarisan ekuivalensi pada subruang khusus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana dua metrik yang hanya topologis di X bisa naik menjadi ekuivalen kuat pada subruang kompak A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana dua metrik yang hanya topologis di X bisa naik menjadi ekuivalen kuat pada subruang kompak A.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada R: |x − y| vs |x³ − y³| (hanya topologis); di A = [1, 2] menjadi kuat (3 ≤ d₂/d₁ ≤ 12)!</li>
    <li>Pada R: |x − y| vs |arctan x − arctan y|; di A = [−1, 1] menjadi kuat (1/2 ≤ d₂/d₁ ≤ 1)!</li>
    <li>Perbandingan saat A tidak kompak (0, 1)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun tidak kuat secara global di X, metrik bisa menjadi ekuivalen kuat ketika dibatasi pada subruang kompak atau terbatas tertentu (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung batas bawah dan atas turunan |f'(x)| pada subruang A. 2. Pastikan keduanya positif berhingga. 3. Simpulkan ekuivalensi kuat pada A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = [−1, 1], turunan arctan adalah 1/(1 + x²) ∈ [1/2, 1], sehingga (1/2)|x − y| ≤ |arctan x − arctan y| ≤ |x − y| (ekuivalen kuat di [−1, 1]!). Latihan: cari konstanta (c, C) terbaik untuk |x − y| vs |e^x − e^y| pada subruang [0, 2].</p>
  <h4>Batas Cakupan</h4>
  <p>Kaitan langsung dengan Teorema Nilai Rata-Rata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup latihan ruang bagian menuju aplikasi Bab 15 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira batasan kuat pada [0, 2] tetap berlaku pada seluruh R.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita pemilihan ukuran jarak kota</h2></summary>
<p><strong>Catatan:</strong> Menerapkan pilihan metrik d₁, d₂, d_∞, dan metrik berbobot pada masalah pemodelan nyata: navigasi grid kota, gerakan robot/raja catur, pengiriman drone, dan jarak data.</p>
  <details>
  <summary><h3>A. Navigasi grid kota Manhattan (d₁) vs rute penerbangan drone (d₂)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan waktu tempuh kurir jalan raya grid kotak (d₁) dengan drone lurus (d₂).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan waktu tempuh kurir jalan raya grid kotak (d₁) dengan drone lurus (d₂).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio jarak maksimum d₁/d₂ = √2 ≈ 1,414 (ekstra 41,4%!)</li>
    <li>Rute berbeda dengan panjang d₁ yang sama</li>
    <li>Kapan menggunakan d₂ sebagai batas bawah</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada jaringan jalan persegi sempurna, jarak jalan raya d₁ selalu memenuhi d₂ ≤ d₁ ≤ √2·d₂ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δx dan Δy antar-lokasi. 2. Hitung jarak drone √(Δx² + Δy²). 3. Hitung jarak kurir |Δx| + |Δy| dan rasionya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dari (0, 0) ke (3, 4) km: drone menempuh 5 km, kurir menempuh 7 km (+40% lebih jauh!). Untuk (5, 5) km: drone ≈ 7,07 km, kurir 10 km (+41,4%, rasio maksimal!). Latihan: tentukan titik tujuan berjarak drone 10 km yang meminimalkan dan memaksimalkan jarak kurir.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan jalan satu arah atau kemacetan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan makna praktis Bab 3 subbab B (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua titik tujuan di lingkaran d₂ = 5 km berjarak sama bagi kurir kota.</p>
  </details>
  <details>
  <summary><h3>B. Pergerakan raja catur dan gantry crane CNC (metrik Chebyshev d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan gerak simultan dua sumbu independen (motor x dan motor y bergerak bersamaan) menggunakan d_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan gerak simultan dua sumbu independen (motor x dan motor y bergerak bersamaan) menggunakan d_∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Raja catur: 1 langkah boleh diagonal → banyak langkah minimal = max(|Δx|, |Δy|)</li>
    <li>Mesin CNC/plotter: waktu total ditentukan motor paling lambat</li>
    <li>Bola radius r = persegi (2r + 1) × (2r + 1) sel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika dua sumbu bergerak bebas dan simultan dengan kecepatan sama v, waktu tempuh minimal adalah d_∞(p, q) / v (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung Δx dan Δy. 2. Ambil nilai terbesar max(|Δx|, |Δy|). 3. Bagi dengan kecepatan sumbu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Raja catur di (1, 1) menuju (6, 4): Δx = 5, Δy = 3 → tepat 5 langkah (3 diagonal + 2 lurus)! Latihan: hitung perbandingan waktu tempuh mesin CNC dari (0, 0) ke (12, 5) cm bila motor bergerak serentak (d_∞) vs bergantian (d₁).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan percepatan/deselerasi motor.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi aplikasi konkret bagi d_∞ (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai jarak d₁ atau d₂ untuk gerak raja catur.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan metrik bobot saat kecepatan sumbu x dan y berbeda</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan kota dengan jalan raya utara-selatan lebih cepat (kecepatan v_y) daripada timur-barat (v_x).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan kota dengan jalan raya utara-selatan lebih cepat (kecepatan v_y) daripada timur-barat (v_x).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Waktu tempuh: d_w = |Δx|/v_x + |Δy|/v_y</li>
    <li>Bentuk bola waktu (isokron) berupa belah ketupat lonjong</li>
    <li>Ekuivalensi kuat dengan d₁ menggunakan c = 1/max(v_x, v_y), C = 1/min(v_x, v_y)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Metrik berbobot d_w(p, q) = w₁|p₁ − q₁| + w₂|p₂ − q₂| dengan w₁, w₂ > 0 selalu ekuivalen kuat dengan d₁ (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan bobot w₁ = 1/v_x dan w₂ = 1/v_y. 2. Hitung waktu tempuh d_w. 3. Gambarkan daerah jangkauan 10 menit (isokron).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika v_x = 30 km/jam dan v_y = 60 km/jam, dalam 1 jam jangkauan kurir berupa belah ketupat dengan sudut (±30, 0) dan (0, ±60). Latihan: tentukan konstanta (c, C) antara d_w dan d₁.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pemodelan linier statis.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 13.A ke dunia nyata (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bobot kecepatan v_x langsung alih-alih kebalikannya 1/v_x untuk menghitung waktu.</p>
  </details>
  <details>
  <summary><h3>D. Desain tata letak gudang: mencari titik tengah optimal</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan titik optimal yang meminimalkan jumlah jarak ke beberapa pelanggan di bawah d₁ (median) vs d₂ (geometric median) vs d_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan titik optimal yang meminimalkan jumlah jarak ke beberapa pelanggan di bawah d₁ (median) vs d₂ (geometric median) vs d_∞.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada d₁: meminimalkan Σ d₁ dipenuhi oleh (median x, median y)!</li>
    <li>Pada d₂²: meminimalkan Σ d₂² dipenuhi oleh rata-rata (mean x, mean y)</li>
    <li>Dampak langsung pilihan metrik terhadap keputusan lokasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penggantian metrik dapat memindahkan lokasi fasilitas optimal secara nyata meskipun data pelanggannya identik (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata koordinat (optimal d₂²). 2. Urutkan koordinat x dan y lalu ambil median (optimal d₁). 3. Bandingkan total jarak di kedua titik tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pelanggan di (0, 0), (1, 0), (10, 0): rata-rata di (3,67, 0) memberi total d₁ = 3,67 + 2,67 + 6,33 = 12,67; sedangkan median di (1, 0) memberi total d₁ = 1 + 0 + 9 = 10 (lebih hemat!). Latihan: cari titik median optimal d₁ untuk pelanggan (0, 2), (2, 10), (3, 3), (8, 4), (9, 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Weiszfeld untuk geometric median d₂.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan perbedaan substantif di balik metrik yang ekuivalen secara topologis (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira titik rata-rata meminimalkan jarak Manhattan total.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan metrik Hamming pada perbandingan kode biner</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metrik diskrit-jumlah pada {0, 1}ⁿ sebagai variasi d₁ untuk pesan digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperkenalkan metrik diskrit-jumlah pada {0, 1}ⁿ sebagai variasi d₁ untuk pesan digital.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi d_H(u, v) = banyak posisi berbeda</li>
    <li>Identik dengan d₁ pada {0, 1}ⁿ</li>
    <li>Sifat: seluruh himpunan terbatas, topologi diskrit, ekuivalen kuat dengan d_disc</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada himpunan hingga {0, 1}ⁿ, metrik Hamming d_H adalah metrik d₁ yang juga ekuivalen kuat dengan metrik diskrit d_disc (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung banyak bit berbeda antara dua string biner. 2. Bandingkan batas 1·d_disc ≤ d_H ≤ n·d_disc. 3. Pahami manfaatnya mengukur jarak galat (bukan sekadar sama/beda).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk u = 10110 dan v = 11100: d_H(u, v) = 2 (berbeda di bit ke-2 dan ke-4). Latihan: hitung batas atas/bawah rasio d_H terhadap d_disc pada string 8-bit.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori pengkodean koreksi galat berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep d₁ ke data diskrit (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa secara topologis {0, 1}ⁿ tetap diskrit meski memakai d_H.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir jarak hasil-batas</h2></summary>
<p><strong>Catatan:</strong> Menganalisis hubungan kuantitatif antara jarak asli d dengan jarak terbatas d* = min(1, d) dan d_b = d/(1+d), serta penaksiran ekor deret pada ruang barisan R^ω.</p>
  <details>
  <summary><h3>A. Menaksir nilai d_b = d/(1 + d) untuk d sangat kecil dan sangat besar</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pendekatan d_b ≈ d saat d ≪ 1 dan d_b ≈ 1 − 1/d saat d ≫ 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan pendekatan d_b ≈ d saat d ≪ 1 dan d_b ≈ 1 − 1/d saat d ≫ 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Saat d = 0,01: d_b = 0,009901 (galat relatif ≈ 1%)</li>
    <li>Saat d = 100: d_b = 0,9901 (selisih ke 1 adalah 1/101)</li>
    <li>Batas invers d = d_b / (1 − d_b)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap d ≥ 0, berlaku d − d² ≤ d_b ≤ d serta 1 − 1/d ≤ d_b < 1 (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika d kecil, gunakan d_b ≈ d. 2. Jika d besar, gunakan d_b ≈ 1 − 1/d. 3. Untuk membalikkan d_b ke d, gunakan d = d_b/(1 − d_b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk d = 0,05: d_b = 0,05/1,05 ≈ 0,04762 (di antara 0,0475 dan 0,05). Untuk d = 50: d_b = 50/51 ≈ 0,9804. Latihan: taksir lalu hitung eksak d_b untuk d = 0,02 dan d = 200.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengkaji analisis galat titik mengambang.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 5 subbab B (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan d_b ≈ d untuk d = 10.</p>
  </details>
  <details>
  <summary><h3>B. Menaksir ekor deret Σ_{n>N} 2⁻ⁿ d*(x_n, y_n)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas atas ketat bagi kontribusi semua koordinat setelah indeks ke-N pada metrik produk R^ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas atas ketat bagi kontribusi semua koordinat setelah indeks ke-N pada metrik produk R^ω.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekor maksimum = Σ_{n=N+1}^∞ 2⁻ⁿ = 2⁻ᴺ</li>
    <li>Pilihan N untuk toleransi ε: N ≥ ⌈log₂(1/ε)⌉</li>
    <li>Perbandingan N pada bobot 2⁻ⁿ vs 1/n²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada D₁(x, y) = Σ 2⁻ⁿ d*(x_n, y_n), memotong deret di suku ke-N menghasilkan galat paling besar 2⁻ᴺ (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan toleransi galat ε > 0. 2. Selesaikan 2⁻ᴺ < ε ⇒ N > log₂(1/ε). 3. Cukup hitung N suku pertama untuk memperoleh hampiran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk toleransi ε = 0,001: 2¹⁰ = 1024 > 1000, sehingga tepat cukup menghitung N = 10 koordinat pertama! Sebaliknya dengan bobot 1/n², ekor ≈ 1/N sehingga butuh N ≈ 1000 koordinat! Latihan: cari N minimal untuk ε = 10⁻⁶ pada bobot 2⁻ⁿ dan 3⁻ⁿ.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus deret berbobot positif.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan efisiensi numerik bobot geometris 2⁻ⁿ (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan +1 saat membulatkan ke atas dari log₂(1/ε).</p>
  </details>
  <details>
  <summary><h3>C. Menaksir jumlah koordinat penting untuk toleransi D₃</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan batas sup_{n>N} (1/n) = 1/(N+1) untuk menentukan N pada metrik Munkres D₃.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan batas sup_{n>N} (1/n) = 1/(N+1) untuk menentukan N pada metrik Munkres D₃.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika 1/(N+1) < ε, koordinat n > N tak pernah bisa melebihi ε</li>
    <li>Pilihan N = ⌊1/ε⌋</li>
    <li>Perbandingan N pada D₃ (O(1/ε)) vs D₁ (O(log(1/ε)))</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk D₃(x, y) = sup_n {d*(x_n, y_n)/n}, ekor n > N selalu bernilai < 1/N (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil toleransi ε > 0. 2. Tetapkan N = ⌊1/ε⌋. 3. Periksa hanya max_{1≤n≤N} {d*(x_n, y_n)/n}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ε = 0,02: N = 50 (pada D₁ cukup N = 6!). Ini menunjukkan D₁ jauh lebih cepat konvergen saat dihitung manual. Latihan: bandingkan jumlah suku N untuk ε = 0,005 antara D₁ dan D₃.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengubah sifat topologi (keduanya tetap topologi produk!).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10 subbab C (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira N lebih kecil pada D₁ membuat topologi D₁ berbeda dari D₃.</p>
  </details>
  <details>
  <summary><h3>D. Membandingkan perubahan radius bola δ terhadap ε</h3></summary>
  <p><strong>Catatan:</strong> Menghitung hubungan eksplisit δ(ε) pada metrik d₂, d₁, d_∞, d_b, dan d_ln.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung hubungan eksplisit δ(ε) pada metrik d₂, d₁, d_∞, d_b, dan d_ln.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada d_b: δ = ε/(1 − ε) (untuk ε < 1)</li>
    <li>Pada d_ln = ln(1+d): δ = e^ε − 1</li>
    <li>Pada d_sqrt = √d: δ = ε²</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap metrik transformasi d_f = f(d), bola B_{d_f}(x, ε) sama dengan B_d(x, f⁻¹(ε)) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis f(d) < ε. 2. Terapkan invers f⁻¹ (naik ketat) pada kedua ruas. 3. Peroleh δ = f⁻¹(ε).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada ε = 0,1: d_b memberi δ = 0,1/0,9 ≈ 0,111; d_ln memberi δ = e^{0,1} − 1 ≈ 0,105; d_sqrt memberi δ = 0,01! Latihan: hitung δ untuk ε = 0,5 pada ketiga metrik tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dalam rentang ε di dalam citra fungsi f.</p>
  <h4>Keterkaitan</h4>
  <p>Mempraktikkan Bab 5 subbab C dan Bab 4 subbab C (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Salah arah menerapkan f(ε) alih-alih f⁻¹(ε) saat mencari δ.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir rasio jarak terbesar/terkecil pada subruang terbatas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas konstanta (c, C) pada subruang kompak seperti [a, b] untuk metrik d_b atau d_f.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas konstanta (c, C) pada subruang kompak seperti [a, b] untuk metrik d_b atau d_f.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada [0, M]: t/(1 + M) ≤ t/(1 + t) ≤ t</li>
    <li>Pada [a, b]: min|f'| ≤ |f(x)−f(y)|/|x−y| ≤ max|f'|</li>
    <li>Melihat konstanta c memburuk saat M → ∞</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap subruang terbatas berdiameter M, berlaku (1/(1 + M))·d ≤ d_b ≤ d (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan diameter M = diam(A) di metrik d. 2. Substitusikan ke batas bawah c = 1/(1 + M). 3. Batas atas tetap C = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada A = [0, 9] (M = 9): 0,1·d ≤ d_b ≤ d (ekuivalen kuat dengan rasio 10). Pada A = [0, 99]: 0,01·d ≤ d_b ≤ d (rasio melebar jadi 100!). Latihan: cari konstanta (c, C) antara d dan d_ln = ln(1 + d) pada [0, 9].</p>
  <h4>Batas Cakupan</h4>
  <p>Menjelaskan secara kuantitatif hilangnya kesetaraan kuat saat M → ∞.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian penaksiran menuju Bab 17 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan nilai diameter maksimum M pada penyebut 1 + M.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Metrik dan pemodelan jarak</h2></summary>
<p><strong>Catatan:</strong> Merangkum bagaimana konsep metrik ekuivalen menghubungkan ruang metrik (Rumpun 01) ke abstraksi ruang topologi penuh (Buku 06 dan seterusnya).</p>
  <details>
  <summary><h3>A. Mengapa topologi lahir dari pembebasan ketergantungan metrik?</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa banyak teorema besar (nilai antara, nilai ekstrem, kekontinuan) hanya membutuhkan himpunan terbuka, bukan angka jarak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bahwa banyak teorema besar (nilai antara, nilai ekstrem, kekontinuan) hanya membutuhkan himpunan terbuka, bukan angka jarak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi metrik menunjukkan bahwa angka jarak bisa diganti tanpa mengubah kekontinuan</li>
    <li>Abstraksi ke aksioma terbuka (τ) di Buku 06</li>
    <li>Kaitan historis Fréchet (1906) dan Hausdorff (1914)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ruang topologi menangkap tepat informasi yang invarian di bawah seluruh ekuivalensi metrik (Sutherland, 2009, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan d₁, d₂, d_∞ pada R². 2. Catat bahwa himpunan terbuka, kekonvergenan, dan fungsi kontinu semuanya sama. 3. Lepaskan rumus jarak dan simpan hanya koleksi τ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi kontinu f : (R², d₁) → (R, |·|) tepat sama persis dengan f : (R², d₂) → (R, |·|). Jadi kekontinuan bergantung pada topologi τ, bukan pada pilihan metrik! Latihan: sebutkan dua sifat pada R² yang tetap hilang bila kita hanya menyimpan τ tanpa metrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Transisi konseptual ke Buku 06.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan resmi dari Rumpun 01 (Ruang Metrik) ke Rumpun 02 (Ruang Topologi) (Sutherland, 2009, Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap ruang topologi pasti berasal dari suatu metrik (metrisabilitas dibahas di Rumpun 04!).</p>
  </details>
  <details>
  <summary><h3>B. Pemodelan jarak pada ilmu data (d₁, d₂, d_∞, dan d_cos)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pilihan metrik secara praktis dengan masalah pengelompokan (clustering) dan pencocokan pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghubungkan pilihan metrik secara praktis dengan masalah pengelompokan (clustering) dan pencocokan pola.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d₁ tahan terhadap pencilan (outlier) dibanding d₂²</li>
    <li>d₂ mengasumsikan simetri rotasi antar-fitur</li>
    <li>d_∞ memfokuskan pada selisih terburuk satu fitur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Walaupun seluruh norma di Rⁿ ekuivalen secara topologis, algoritma klasifikasi/optimasi sangat sensitif terhadap pilihan metrik spesifik (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan apakah fitur seimbang dan boleh dirotasi (d₂). 2. Jika ada pencilan ekstrem, pertimbangkan d₁. 3. Jika butuh batas toleransi per dimensi, pilih d_∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dua vektor data berbeda hanya di satu fitur oleh angka 10: d₁ = 10, d₂ = 10, d_∞ = 10. Bila berbeda 1 di masing-masing dari 100 fitur: d₁ = 100, d₂ = 10, d_∞ = 1! Latihan: bandingkan dampak pencilan tunggal pada d₁ dan d₂.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi matematis (bukan coding ML).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 15 dengan wawasan modern (Willard, 2004, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira karena d₁ dan d₂ ekuivalen di Rⁿ, hasil k-NN selalu sama.</p>
  </details>
  <details>
  <summary><h3>C. Kapan metrik tak terbatas sebaiknya diganti metrik hasil-batas?</h3></summary>
  <p><strong>Catatan:</strong> Merangkum situasi pemodelan di mana d* = min(1, d) atau d_b = d/(1+d) wajib dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum situasi pemodelan di mana d* = min(1, d) atau d_b = d/(1+d) wajib dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan banyak koordinat (ruang produk tak hingga)</li>
    <li>Kebutuhan diameter ruang berhingga (= 1)</li>
    <li>Tetap menjaga kelengkapan Cauchy</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan d_b = d/(1+d) bila membutuhkan urutan jarak tetap tegas naik sambil membatasi nilai < 1 (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah ada penjumlahan tak hingga atau kebutuhan batas atas 1. 2. Pilih min(1, d) untuk kesederhanaan atau d/(1+d) untuk sifat naik ketat. 3. Verifikasi kelengkapan tetap terjaga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada perbandingan dua sinyal diskrit tak hingga x, y ∈ R^ω, memakai d_b menjamin kontribusi tiap koordinat tidak meledakkan deret. Latihan: sebutkan satu kerugian praktis menggunakan min(1, d) dibanding d/(1+d).</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan panduan desain metrik.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 5 dan Bab 10 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan min(1, d) ketika aplikasi masih perlu membedakan jarak 5 dari jarak 50.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar singkat ruang yang dapat dimetrisasi (metrizable)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep bahwa dua metrik ekuivalen mendefinisikan satu ruang metrisabel yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan konsep bahwa dua metrik ekuivalen mendefinisikan satu ruang metrisabel yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi metrisabel: terdapat minimal satu metrik d dengan τ = τ(d)</li>
    <li>Bukan keunikan: bila satu metrik ada, maka tak hingga banyak metrik ekuivalen juga ada (seperti 2d, d/(1+d))</li>
    <li>Pemberian metrik terbatas selalu memungkinkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ruang topologi metrisabel selalu dapat diberi suatu metrik terbatas (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Diberikan metrik d pada X, ganti menjadi d* = min(1, d). 2. Karena τ(d*) = τ(d), ruang tetap memiliki topologi yang sama dengan diameter ≤ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Akibatnya, sifat 'berdiameter hingga' tidak pernah bisa dipakai untuk membuktikan suatu ruang topologi tidak metrisabel! Latihan: berikan dua metrik berbeda yang menginduksi topologi diskrit pada Z.</p>
  <h4>Batas Cakupan</h4>
  <p>Teorema Metrisasi Urysohn dan Nagata–Smirnov berada di Rumpun 04.</p>
  <h4>Keterkaitan</h4>
  <p>menjelaskan gagasan lanjutan jangka panjang di cabang Topologi (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira suatu ruang metrisabel memiliki hanya satu metrik kanonik.</p>
  </details>
  <details>
  <summary><h3>E. Peta prasyarat menuju Buku 06 (Ruang Topologi)</h3></summary>
  <p><strong>Catatan:</strong> Menyiapkan daftar kompetensi akhir Rumpun 01 sebelum melompat ke Rumpun 02 (Buku 06–10).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyiapkan daftar kompetensi akhir Rumpun 01 sebelum melompat ke Rumpun 02 (Buku 06–10).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguasaan bola terbuka, tertutup, interior, closure, limit</li>
    <li>Penguasaan ekuivalensi metrik dan subruang</li>
    <li>Penguasaan Rⁿ dan ruang barisan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Topologi umum (Buku 06) mengambil sifat bola terbuka sebagai aksioma tanpa lagi memerlukan fungsi jarak d (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan mampu membuktikan d₁ ~ d₂ dengan bola-dalam-bola. 2. Pastikan paham perbedaan terbuka relatif di subruang A. 3. Lanjut ke Buku 06.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tiga sifat bola terbuka yang akan diangkat menjadi aksioma di Buku 06: ∅ dan X terbuka, gabungan sebarang terbuka, dan irisan berhingga terbuka! Latihan: tuliskan satu contoh bahwa irisan tak hingga bola terbuka di R tidak perlu terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup transisional Rumpun 01.</p>
  <h4>Keterkaitan</h4>
  <p>Penghubung resmi ke Blueprint Buku 06 (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aksioma ketiga topologi mengizinkan irisan tak hingga himpunan terbuka.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus tiga metrik pada bidang yang sama</h2></summary>
<p><strong>Catatan:</strong> Kajian kasus terpadu pada R² membandingkan secara tuntas metrik Euclidean d₂, Manhattan d₁, dan Chebyshev d_∞: bola terbuka, kekonvergenan, subruang, batas Lipschitz, dan sintesis Rumpun 01.</p>
  <details>
  <summary><h3>A. Analisis lengkap bola satuan dan bola berpusat p = (2, 3)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan geometri, titik sudut, titik singgung, dan luas dari B_{d₁}(p, 2), B_{d₂}(p, 2), dan B_{d_∞}(p, 2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan geometri, titik sudut, titik singgung, dan luas dari B_{d₁}(p, 2), B_{d₂}(p, 2), dan B_{d_∞}(p, 2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>B_{d₁}(p, 2): belah ketupat bersudut (4,3),(0,3),(2,5),(2,1), luas = 8</li>
    <li>B_{d₂}(p, 2): lingkaran berjari-jari 2, luas = 4π ≈ 12,57</li>
    <li>B_{d_∞}(p, 2): persegi [0, 4] × [1, 5], luas = 16</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga bola memenuhi B_{d₁}(p, r) ⊂ B_{d₂}(p, r) ⊂ B_{d_∞}(p, r) dengan rasio luas 2r² : πr² : 4r² (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Plot pusat p = (2, 3). 2. Gambar ketiga batas pada satu sistem sumbu. 3. Periksa titik uji (3, 4): d₁ = 2 (di batas!), d₂ = √2 (di dalam!), d_∞ = 1 (di dalam!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Periksa inklusi terbesar: untuk memuat bola d_∞(p, r), bola d₁ butuh jari-jari 2r (luas 8r²), dan bola d₂ butuh jari-jari r√2 (luas 2πr²). Latihan: uji status titik (3, 4,5) pada ketiga bola berjari-jari 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada satu kasus geometris utuh di R².</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 1, 3, dan 7 dalam satu gambar terpadu (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa titik (3, 4) berada di dalam bola terbuka d₁((2, 3), 2) (salah: jaraknya tepat 2 sehingga berada di batas!).</p>
  </details>
  <details>
  <summary><h3>B. Pembuktian tuntas ketidaksamaan rantai dan kekonvergenan</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan pembuktian penuh d_∞ ≤ d₂ ≤ d₁ ≤ √2·d₂ ≤ 2·d_∞ pada barisan uji p_n = (2 + 1/n, 3 − 1/n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pembuktian penuh d_∞ ≤ d₂ ≤ d₁ ≤ √2·d₂ ≤ 2·d_∞ pada barisan uji p_n = (2 + 1/n, 3 − 1/n).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>d_∞(p_n, p) = 1/n</li>
    <li>d₂(p_n, p) = √2 / n</li>
    <li>d₁(p_n, p) = 2 / n (rasio d₁/d_∞ tepat = 2 dan d₂/d_∞ tepat = √2!)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan diagonal p_n = p + (1/n, −1/n) memaksimalkan kedua konstanta batas atas sekaligus (Munkres, 2000, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ketiga jarak p_n ke p sebagai fungsi n. 2. Hitung rasio d₂/d_∞ dan d₁/d_∞. 3. Tunjukkan ketiganya → 0 saat n → ∞.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk n = 10: d_∞ = 0,100; d₂ ≈ 0,141; d₁ = 0,200. Rasio tepat 1 : √2 : 2 di seluruh n! Latihan: ulangi perhitungan untuk barisan sumbu q_n = (2 + 1/n, 3) dan amati bahwa seluruh rasio bernilai 1 : 1 : 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Satu contoh barisan penuh sebagai model.</p>
  <h4>Keterkaitan</h4>
  <p>Memperagakan secara nyata ketajaman Bab 3.B dan 4.B (Munkres, 2000, Bab 2).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa barisan diagonal memberi rasio terbesar sedangkan barisan sumbu memberi rasio terkecil.</p>
  </details>
  <details>
  <summary><h3>C. Membandingkan subruang A = garis miring y = x pada ketiga metrik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa ketika dibatasi pada garis A = {(t, t) : t ∈ R}, ketiga metrik menjadi kelipatan konstan satu sama lain!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa ketika dibatasi pada garis A = {(t, t) : t ∈ R}, ketiga metrik menjadi kelipatan konstan satu sama lain!</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada A: d_∞((t, t), (s, s)) = |t − s|</li>
    <li>d₂((t, t), (s, s)) = √2·|t − s|</li>
    <li>d₁((t, t), (s, s)) = 2·|t − s|</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada garis diagonal A = {(t, t)}, ketiga metrik bukan hanya ekuivalen kuat, melainkan saling berskala eksak dengan rasio tetap 1 : √2 : 2 (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan u = (t, t) dan v = (s, s) ke ketiga metrik. 2. Keluarkan |t − s| sebagai faktor bersama. 3. Bandingkan dengan subruang sumbu x (rasio 1 : 1 : 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebaliknya pada garis A' = {(t, 0)}, d_∞ = d₂ = d₁ = |t − s| (identik sempurna!). Latihan: hitung rasio ketiga metrik pada garis miring y = 3x.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus subruang garis lurus di R².</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep subruang Bab 6 dengan perbandingan metrik Bab 3 (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira garis y = x memiliki jarak sama di d₁, d₂, dan d_∞.</p>
  </details>
  <details>
  <summary><h3>D. Kontras dengan metrik keempat: pos Prancis d_F pada bidang sama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga metrik ekuivalen (d₁, d₂, d_∞) dengan metrik pos Prancis d_F pada titik p = (2, 3) yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan ketiga metrik ekuivalen (d₁, d₂, d_∞) dengan metrik pos Prancis d_F pada titik p = (2, 3) yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada p = (2, 3), ||p||₂ = √13 ≈ 3,606</li>
    <li>Untuk ε = 1, B_{d_F}(p, 1) hanya berupa segmen garis miring melalui (0, 0) dan (2, 3)</li>
    <li>Barisan r_n = (2, 3 + 1/n) → p di d₁, d₂, d_∞, namun d_F(r_n, p) > 7,21!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Di titik p = (2, 3), topologi d_F secara tegas lebih halus daripada topologi bersama τ(d₁) = τ(d₂) = τ(d_∞) (Sutherland, 2009, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah r_n dan p segaris dengan asal (tidak!). 2. Hitung d_F(r_n, p) = ||r_n||₂ + ||p||₂ > 2√13 ≈ 7,21. 3. Simpulkan d_F gagal konvergen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rasio luar biasa: d₁(r_n, p) = 1/n → 0, sedangkan d_F(r_n, p) > 7,21! Latihan: cari satu barisan tak konstan yang tetap konvergen ke (2, 3) di d_F.</p>
  <h4>Batas Cakupan</h4>
  <p>Menegaskan batas antara kelas ekuivalensi yang sama dan berbeda.</p>
  <h4>Keterkaitan</h4>
  <p>Penutup kontras tajam dari Bab 3.D dan 12.A (Sutherland, 2009, Bab 5).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa semua metrik yang terdefinisi pada bidang R² pasti berada dalam satu kelas ekuivalensi.</p>
  </details>
  <details>
  <summary><h3>E. Sintesis Rumpun 01 (Ruang Metrik) dan penutup Buku 05</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keseluruhan capaian Rumpun 01 (Buku 01–05) dan menandai kesiapan penuh melangkah ke Rumpun 02 (Buku 06: Ruang Topologi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum keseluruhan capaian Rumpun 01 (Buku 01–05) dan menandai kesiapan penuh melangkah ke Rumpun 02 (Buku 06: Ruang Topologi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekapitulasi: definisi metrik, bola terbuka, kelengkapan, ekuivalensi, subruang, dan Rⁿ</li>
    <li>Peta transisi langsung ke aksioma topologi (Buku 06)</li>
    <li>Daftar pustaka dan kesiapan soal mandiri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan tuntasnya Rumpun 01, pembaca telah memiliki bekal konkret penuh untuk mempelajari ruang topologi abstrak pada Rumpun 02 (Munkres, 2000; Sutherland, 2009; Willard, 2004).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan ketiga sifat ekuivalensi (kuat, seragam, topologis) dikuasai tanpa tertukar. 2. Pastikan paham beda sifat topologis vs metris. 3. Lanjut ke Blueprint Buku 06.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu fakta penutup: seluruh Rumpun 01 (d₁, d₂, d_∞, d_b, subruang A, dan R^ω) akan muncul kembali sebagai contoh utama dan uji kebenaran setiap aksioma baru di Buku 06–10! Latihan: tuliskan tiga sifat himpunan terbuka di (R², d₂) yang tidak memerlukan rumus akar kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi Blueprint Buku 05 dan Rumpun 01.</p>
  <h4>Keterkaitan</h4>
  <p>Transisi resmi ke Blueprint Buku 06 (Munkres, 2000; Sutherland, 2009; Willard, 2004).</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke Buku 06 tanpa membedakan antara bola terbuka ruang induk dan bola terbuka relatif subruang.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ol>
  <li>Munkres, J. R. (2000). <em>Topology</em> (2nd ed.). Prentice Hall / Pearson. ISBN 978-0-13-181629-9. URL: https://eu.pearson.com/products/9781292036786</li>
  <li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (2nd ed.). Oxford University Press. ISBN 978-0-19-956308-1. URL: https://global.oup.com/academic/product/introduction-to-metric-and-topological-spaces-9780199563081</li>
  <li>Willard, S. (2004). <em>General Topology</em> (reprint of 1970 ed.). Dover Publications. ISBN 978-0-486-43479-7. URL: https://store.doverpublications.com/products/9780486434797</li>
</ol>
