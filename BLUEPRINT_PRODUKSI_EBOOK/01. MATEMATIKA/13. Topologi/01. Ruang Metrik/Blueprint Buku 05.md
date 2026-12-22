<h1>Metrik Ekuivalen, Ruang Bagian, dan Ruang Euclidean</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> kesetaraan metrik yang menghasilkan topologi sama, metrik hasil-batas pada ruang bagian, serta jarak standar ruang Euclidean beserta contoh berdimensi-tak-hingga; kalkulus serta geometri vektor pada R^n menjadi milik cabang Calculus Buku 15 dan cabang Geometri Buku 17.</p>

<details>
<summary><h2>Bab 1: Gagasan metrik ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan kapan dua fungsi jarak berbeda pada himpunan X yang sama tetap menghasilkan himpunan terbuka dan topologi yang identik.</p>

  <details>
  <summary><h3>A. Dua metrik memberi topologi sama</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Dua metrik memberi topologi sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kesetaraan topologis dua metrik d₁ dan d₂ pada himpunan X.</p>
  <h4>Poin bahasan</h4><p>Kesamaan keluarga himpunan terbuka; peran bola terbuka bersarang; makna τ(d₁) = τ(d₂).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua metrik d₁ dan d₂ pada X disebut ekuivalen secara topologis jika menghasilkan topologi yang sama: setiap bola terbuka d₁ memuat bola terbuka d₂ berpusat sama, dan sebaliknya (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tiap x ∈ X dan ε lebih dari 0, tunjukkan ada δ₁ lebih dari 0 sehingga B_(d₂)(x, δ₁) ⊆ B_(d₁)(x, ε) serta ada δ₂ lebih dari 0 sehingga B_(d₁)(x, δ₂) ⊆ B_(d₂)(x, ε).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ², bola d_∞ (persegi) sisi 2ε memuat bola Euclidean d₂ berjari-jari ε, dan bola d₂ berjari-jari ε memuat bola d_∞ setengah-sisi ε/√2. Latihan: Tentukan jari-jari bola persegi terbesar yang muat di dalam bola Euclidean B₂((0,0), 5).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kesetaraan topologis metrik pada himpunan X yang sama.</p>
  <h4>Keterkaitan</h4><p>Pembuka seluruh kajian Buku 05 sebelum membedakan kesetaraan kuat dan lemah di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua metrik ekuivalen harus menghasilkan nilai jarak d₁(x, y) = d₂(x, y) yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus pada garis bilangan ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Contoh kasus pada garis bilangan ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan metrik baku d(x, y) = |x − y| dengan metrik terpotong d*(x, y) = min(|x − y|, 1).</p>
  <h4>Poin bahasan</h4><p>Definisi metrik terpotong; perbandingan bola kecil berjari-jari kurang dari 1; keidentikan himpunan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik terpotong d*(x, y) = min(d(x, y), 1) selalu memenuhi aksioma metrik dan menghasilkan topologi yang identik dengan d (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ε&#x27; = min(ε, 1): bila x, y ∈ ℝ maka B_(d*)(x, ε&#x27;) = B_d(x, ε&#x27;). Untuk ε = 0,4 kurang dari 1, kedua bola identik berupa (x − 0,4; x + 0,4).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d(2, 5) = 3 sedangkan d*(2, 5) = 1 (nilai jarak berbeda!), namun pada ε = 0,25 keduanya memberi selang terbuka tepat (1,75; 2,25). Latihan: Tentukan himpunan B_(d*)(3, 1) dan bandingkan dengan B_(d*)(3, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Contoh utama metrik terbatas yang tetap ekuivalen topologis dengan metrik tak terbatas.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh penyangkal penting pada Bab 2 (tidak ekuivalen secara kuat/Lipschitz).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan d* tidak ekuivalen dengan d hanya karena d*(0, 100) = 1 ≠ 100.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil kesetaraan melalui barisan konvergen</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil kesetaraan melalui barisan konvergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kekonvergenan barisan sebagai uji praktis kesetaraan dua metrik.</p>
  <h4>Poin bahasan</h4><p>Syarat perlu dan cukup barisan; kesamaan titik limit; pencegahan salah simpulan dari satu barisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang metrik, τ(d₁) = τ(d₂) jika dan hanya jika setiap barisan (xₙ) konvergen ke x di d₁ tepat saat ia konvergen ke x di d₂ (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan d₁(xₙ, x) → 0 ⇒ d₂(xₙ, x) → 0 dan arah sebaliknya d₂(xₙ, x) → 0 ⇒ d₁(xₙ, x) → 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ, barisan xₙ = 1/n menuju 0 pada d(x, y) = |x − y| maupun d*(x, y) = min(|x − y|, 1). Sebaliknya pada metrik diskrit d₀, d₀(1/n, 0) = 1 tidak menuju 0 sehingga d₀ tidak ekuivalen dengan d. Latihan: Uji apakah xₙ = 1/n konvergen ke 0 pada metrik d₃(x, y) = |x³ − y³|.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada ruang metrik (ruang topologi umum memerlukan jaring/filter).</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria inklusi bola subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menguji hanya satu barisan konvergen lalu langsung mengklaim kedua metrik ekuivalen.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan ketidaksetaraan lewat satu himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan ketidaksetaraan lewat satu himpunan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menolak kesetaraan dua metrik dengan menunjukkan satu himpunan yang terbuka di satu metrik tetapi tidak di metrik lain.</p>
  <h4>Poin bahasan</h4><p>Strategi contoh tandingan; analisis titik tunggal {x}; sifat keterbukaan metrik diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup temukan satu himpunan U ⊆ X sehingga U ∈ τ(d₁) tetapi U ∉ τ(d₂) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil bola kecil B_(d₁)(x, r) lalu periksa apakah ada δ lebih dari 0 sehingga B_(d₂)(x, δ) ⊆ B_(d₁)(x, r).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, himpunan singleton {0} terbuka di metrik diskrit d₀ (sebab B_(d₀)(0, 1/2) = {0}), namun tidak terbuka di metrik baku |x − y| karena setiap selang (−δ, δ) memuat titik selain 0. Latihan: Buktikan metrik diskrit di ℝ² tidak ekuivalen dengan metrik Euclidean.</p>
  <h4>Batas Cakupan</h4><p>Alat penolakan cepat dua metrik tak ekuivalen.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua metrik yang sama-sama memenuhi aksioma metrik otomatis memberi topologi sama.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan metrik penskalaan c·d</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan membandingkan metrik penskalaan c·d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bahwa mengalikan metrik dengan konstanta positif c selalu mempertahankan topologi.</p>
  <h4>Poin bahasan</h4><p>Penskalaan konstan; sifat B_(c·d)(x, r) = B_d(x, r/c); contoh konversi satuan meter ke sentimeter.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap c lebih dari 0, fungsi d&#x27;(x, y) = c·d(x, y) adalah metrik yang ekuivalen dengan d (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan relasi c·d(x, y) kurang dari ε ⇔ d(x, y) kurang dari ε/c untuk mencocokkan bola terbuka kedua metrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila jarak diukur dalam meter (d) dan sentimeter (d&#x27; = 100·d), bola B_(d&#x27;)(0, 200) persis sama dengan B_d(0, 2). Latihan: Tentukan nilai δ sehingga B_(5d)(x, δ) ⊆ B_d(x, 3).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstanta positif c lebih dari 0 (c = 0 bukan metrik).</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung menuju kesetaraan kuat Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira c negatif atau nol tetap menghasilkan metrik valid.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa pelestarian ruang bagian saat metrik diganti</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa pelestarian ruang bagian saat metrik diganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa dua metrik ekuivalen pada X tetap ekuivalen bila dibatasi ke himpunan bagian A ⊆ X.</p>
  <h4>Poin bahasan</h4><p>Pembatasan metrik ke A; interseksi bola dengan A; kestabilan kesetaraan topologis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d₁ ~ d₂ pada X, maka batasan d₁|_A dan d₂|_A otomatis ekuivalen pada A untuk setiap A ⊆ X (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Iris kedua sisi inklusi bola B_(d₂)(x, δ) ⊆ B_(d₁)(x, ε) dengan himpunan A untuk setiap x ∈ A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lingkaran satuan S¹ ⊂ ℝ², metrik Euclidean d₂ dan metrik Manhattan d₁ tetap memberi topologi lingkaran yang sama persis meski jarak tali berbeda. Latihan: Mengapa inklusi B_(d₂)(x, δ) ∩ A ⊆ B_(d₁)(x, ε) ∩ A selalu langsung berlaku?</p>
  <h4>Batas Cakupan</h4><p>Jembatan awal menuju metrik hasil-batas Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebelum klasifikasi kuat vs lemah di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi pusat bola x harus berasal dari A saat memeriksa ruang bagian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Kesetaraan kuat dan lemah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan kesetaraan kuat (bi-Lipschitz: c·d₁ ≤ d₂ ≤ C·d₁) dari kesetaraan lemah (topologis) beserta contoh pemisahnya.</p>

  <details>
  <summary><h3>A. Definisi kesetaraan kuat (bi-Lipschitz)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Definisi kesetaraan kuat (bi-Lipschitz).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat dua konstanta positif c, C sehingga c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y).</p>
  <h4>Poin bahasan</h4><p>Konstanta pengapit c dan C; sifat pelestarian kelengkapan dan keterbatasan; implikasi satu arah ke topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua metrik disebut ekuivalen kuat (Lipschitz ekuivalen) bila ada c, C lebih dari 0 sehingga c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y) untuk semua x, y ∈ X (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan batas bawah c dan batas atas C berlaku serentak secara global bagi seluruh pasangan (x, y) ∈ X × X.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ², metrik d_∞ dan d₂ memenuhi d_∞ ≤ d₂ ≤ √2·d_∞ (c = 1, C = √2), sehingga keduanya ekuivalen kuat! Latihan: Tentukan konstanta c dan C yang mengapit d₂ dan d₁ pada ℝ².</p>
  <h4>Batas Cakupan</h4><p>Kesetaraan kuat selalu menyiratkan kesetaraan topologis (lemah), tetapi tidak sebaliknya.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep kesetaraan Bab 1 ke bentuk ketaksamaan global.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konstanta c atau C yang masih bergantung pada titik x atau y.</p>
  </details>

  <details>
  <summary><h3>B. Contoh metrik ekuivalen lemah tetapi tidak kuat</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Contoh metrik ekuivalen lemah tetapi tidak kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan d(x, y) = |x − y| dan d*(x, y) = min(|x − y|, 1) pada ℝ tidak ekuivalen kuat.</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan batas atas vs bawah; uji rasio d/d* menuju tak hingga; perbedaan sifat terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua metrik yang satu terbatas dan satunya tak terbatas tidak mungkin ekuivalen kuat karena melanggar d ≤ C·d* (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji rasio d(x, y) / d*(x, y) saat |x − y| → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = 0, y = n: d(0, n) = n dan d*(0, n) = 1 sehingga rasio n/1 = n tidak berbatas atas; tidak ada konstanta C yang memenuhi n ≤ C·1 untuk semua n! Latihan: Buktikan d(x, y) = |x − y| dan d_arctan(x, y) = |arctan x − arctan y| ekuivalen lemah namun tidak kuat.</p>
  <h4>Batas Cakupan</h4><p>Contoh penyangkal utama pemisah kuat vs lemah.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah kaprah Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka d* ekuivalen kuat dengan d hanya karena keduanya memberi topologi ℝ yang sama.</p>
  </details>

  <details>
  <summary><h3>C. Dampak kesetaraan kuat terhadap barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Dampak kesetaraan kuat terhadap barisan Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa kesetaraan kuat mempertahankan sifat barisan Cauchy dan ruang metrik lengkap.</p>
  <h4>Poin bahasan</h4><p>Definisi barisan Cauchy; pelestarian kekonvergenan seragam; contoh kegagalan pada metrik arctan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d₁ dan d₂ ekuivalen kuat, maka (xₙ) Cauchy di d₁ jika dan hanya jika ia Cauchy di d₂ (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari d₂(xₙ, xₘ) ≤ C·d₁(xₙ, xₘ), pilih N sehingga d₁(xₙ, xₘ) kurang dari ε/C.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan xₙ = n pada ℝ bukan Cauchy di d biasa, namun menjadi Cauchy di d_arctan karena |arctan(n) − arctan(m)| → 0 (padahal tak punya limit di ℝ sehingga (ℝ, d_arctan) tidak lengkap!). Latihan: Jelaskan mengapa (ℝ, d*) tetap lengkap meski tidak ekuivalen kuat dengan d.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan manfaat praktis memilih metrik ekuivalen kuat dalam analisis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman kekonvergenan Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang metrik lengkap selalu tetap lengkap bila metriknya diganti metrik ekuivalen lemah.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat perbandingan sifat dalam tabel dua kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Mencatat perbandingan sifat dalam tabel dua kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum ciri mana yang lestari pada kesetaraan kuat vs kesetaraan lemah.</p>
  <h4>Poin bahasan</h4><p>Sifat topologis (terbuka, tutup, kontinu, kompak, terhubung) vs sifat metrik (terbatas, Cauchy, lengkap).</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan daftar cek: sifat topologis lestari pada keduanya; keterbatasan dan kekonvergenan seragam hanya lestari pada kuat (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasikan setiap sifat: (1) uji apakah sifat hanya bergantung pada koleksi himpunan terbuka τ(d) (sifat topologis); (2) jika ya, tandai lestari pada ekuivalen kuat maupun lemah; (3) jika bergantung pada jarak atau ε seragam (seperti Cauchy atau keterbatasan), tandai hanya lestari pada kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Buat baris tabel: Himpunan terbuka (kuat: ya, lemah: ya) | Sifat terbatas (kuat: ya, lemah: belum tentu) | Barisan Cauchy (kuat: ya, lemah: belum tentu). Latihan: Tambahkan baris untuk sifat &#x27;kekompakan&#x27; dan &#x27;kontinuitas fungsi&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Peta perbandingan cepat yang sering diuji.</p>
  <h4>Keterkaitan</h4><p>Dasar pengisian tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan sifat &#x27;himpunan terbatas&#x27; sebagai sifat topologis murni.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pelestarian ketaksamaan kuat pada ruang bagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa pelestarian ketaksamaan kuat pada ruang bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan batas c·d₁ ≤ d₂ ≤ C·d₁ di X tetap sah secara langsung bagi setiap subruang A ⊆ X.</p>
  <h4>Poin bahasan</h4><p>Penurunan konstanta c, C ke A; kemungkinan konstanta lebih tajam pada A terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika c·d₁ ≤ d₂ ≤ C·d₁ berlaku di semua pasangan X, maka otomatis berlaku di semua pasangan A ⊆ X (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan x, y ∈ A ke ketaksamaan global X tanpa perlu mengubah c dan C.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada selang terbatas [0, 1] ⊂ ℝ, metrik d dan d* = min(d, 1) bahkan tepat sama (c = C = 1), sehingga keduanya ekuivalen kuat pada [0, 1]! Latihan: Tentukan nilai konstanta c dan C bagi d dan d* pada selang [0, 4].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 sebelum perbandingan metrik bidang ℝ² di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas himpunan bagian Bab 5 dengan kesetaraan kuat.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa metrik yang hanya ekuivalen lemah di X bisa berubah menjadi ekuivalen kuat di ruang bagian terbatas A.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Membandingkan metrik pada bidang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tiga metrik klasik pada ℝ²: Euclidean (d₂), Manhattan/taxicab (d₁), dan maksimum/supremum (d_∞).</p>

  <details>
  <summary><h3>A. Definisi dan hitungan d₂, d₁, dan d_∞ pada ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Definisi dan hitungan d₂, d₁, dan d_∞ pada ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ketiga jarak untuk pasangan titik sama guna melihat perbedaannya secara konkret.</p>
  <h4>Poin bahasan</h4><p>Rumus d₁, d₂, dan d_∞; interpretasi gerak kisi kota vs garis lurus; contoh titik (1, 2) dan (4, 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p = (x₁, y₁) dan q = (x₂, y₂): d₁ = |x₁−x₂| + |y₁−y₂|, d₂ = √((x₁−x₂)² + (y₁−y₂)²), dan d_∞ = max(|x₁−x₂|, |y₁−y₂|) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih Δx = |x₁ − x₂| dan Δy = |y₁ − y₂|, lalu terapkan ketiga rumus secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara p = (1, 2) dan q = (4, 6) (Δx = 3, Δy = 4): d_∞ = 4, d₂ = 5, dan d₁ = 7. Perhatikan selalu d_∞ ≤ d₂ ≤ d₁! Latihan: Hitung d_∞, d₂, dan d₁ antara (−2, 1) dan (3, 13).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dimensi dua ℝ² sebelum perluasan ℝⁿ di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep perbandingan Bab 1–2 pada bidang.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan ukuran selalu acak alih-alih selalu d_∞ ≤ d₂ ≤ d₁.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bentuk geometris bola satuan ketiga metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Memeriksa bentuk geometris bola satuan ketiga metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar dan membandingkan bentuk lingkaran (d₂), belah ketupat (d₁), dan persegi (d_∞).</p>
  <h4>Poin bahasan</h4><p>Bola satuan berpusat di (0, 0) berjari-jari 1; persamaan batas masing-masing bentuk; hubungan inklusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola d_∞: |x| kurang dari 1 dan |y| kurang dari 1 (persegi); bola d₂: x² + y² kurang dari 1 (cakram); bola d₁: |x| + |y| kurang dari 1 (belah ketupat) (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji empat titik sudut (±1, 0), (0, ±1) serta titik diagonal (±1/√2, ±1/√2) dan (±1/2, ±1/2).</p>
  <h4>Contoh &amp; latihan</h4><p>Titik (0,6; 0,6) berada di dalam bola satuan d_∞ (max = 0,6 kurang dari 1) dan d₂ (√0,72 ≈ 0,85 kurang dari 1), namun di luar bola satuan d₁ (0,6 + 0,6 = 1,2 lebih dari 1)! Latihan: Cek keanggotaan titik (0,8; 0,5) pada ketiga bola satuan.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi kunci untuk membuktikan inklusi bola bersarang.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung dalam kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bola metrik wajib berbentuk lingkaran bundar.</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan ketaksamaan tajam d_∞ ≤ d₂ ≤ d₁ ≤ 2·d_∞</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Membuktikan ketaksamaan tajam d_∞ ≤ d₂ ≤ d₁ ≤ 2·d_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rantai konstanta pengapit terbaik antara ketiga metrik pada ℝ².</p>
  <h4>Poin bahasan</h4><p>Batas √2 pada d₂ vs d_∞; batas √2 pada d₁ vs d₂; bukti kesetaraan kuat ketiganya.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝ² berlaku d_∞ ≤ d₂ ≤ √2·d_∞, d₂ ≤ d₁ ≤ √2·d₂, dan d_∞ ≤ d₁ ≤ 2·d_∞ (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan (a + b)² = a² + b² + 2ab ≤ 2(a² + b²) untuk menurunkan d₁ ≤ √2·d₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Δx = 5, Δy = 5 (kasus batas tajam): d_∞ = 5, d₂ = 5√2 ≈ 7,071, d₁ = 10 = 2·d_∞. Latihan: Tunjukkan pada titik mana ketaksamaan d_∞ = d₂ = d₁ tepat menjadi kesamaan.</p>
  <h4>Batas Cakupan</h4><p>Menjamin ketiganya ekuivalen kuat dan menghasilkan topologi baku ℝ².</p>
  <h4>Keterkaitan</h4><p>Menerapkan definisi Bab 2.A secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menulis batas terbalik seperti d₂ ≤ d_∞.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat inklusi bola satuan B₁(0, 1) ⊆ B₂(0, 1) ⊆ B_∞(0, 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Mencatat inklusi bola satuan B₁(0, 1) ⊆ B₂(0, 1) ⊆ B_∞(0, 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvisualisasikan susunan belah ketupat di dalam lingkaran di dalam persegi.</p>
  <h4>Poin bahasan</h4><p>Inklusi bersarang B₁ ⊆ B₂ ⊆ B_∞; faktor pengecilan 1/2 untuk membalik arah inklusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena d_∞ ≤ d₂ ≤ d₁, arah inklusi bola menjadi terbalik: B₁(x, r) ⊆ B₂(x, r) ⊆ B_∞(x, r) ⊆ B₁(x, 2r) (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa bola metrik yang nilainya lebih besar selalu memiliki ukuran bola yang lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola belah ketupat B₁(0, 1) pas menyentuh tepi cakram B₂(0, 1) di keempat titik sumbu, sedangkan cakram B₂(0, 1) menyentuh persegi B_∞(0, 1) di titik sama; persegi B_∞(0, 1/2) muat tepat di dalam B₁(0, 1). Latihan: Cek jari-jari maksimum bola d₂ yang muat di dalam B₁(0, 1).</p>
  <h4>Batas Cakupan</h4><p>Konsep penting arah inklusi terbalik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan saat membuktikan inklusi di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis arah inklusi sama dengan arah ketaksamaan metrik (salah arah!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan metrik kantor pos (post-office metric)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Latihan membandingkan metrik kantor pos (post-office metric).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal metrik non-standar pada ℝ² yang tidak ekuivalen dengan metrik Euclidean.</p>
  <h4>Poin bahasan</h4><p>Definisi metrik kantor pos; bola terbuka di luar pusat asal; pembuktian tak ekuivalen.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik kantor pos d_p(x, y) = 0 jika x = y, dan ‖x‖ + ‖y‖ jika x ≠ y (Steen dan Seebach, 1995, Bagian II).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keterbukaan titik tunggal x ≠ (0, 0) dengan mengambil bola berjari-jari ‖x‖/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = (3, 4) (‖x‖ = 5), setiap titik y ≠ x memiliki d_p(x, y) = 5 + ‖y‖ ≥ 5, sehingga B_(d_p)(x, 1) = {x} (terbuka!). Di Euclidean {x} tidak terbuka, jadi d_p tidak ekuivalen dengan d₂. Latihan: Tentukan apakah titik asal (0, 0) juga terbuka di metrik kantor pos.</p>
  <h4>Batas Cakupan</h4><p>Contoh penyangkal kontras terhadap tiga metrik ekuivalen sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman ruang bagian dan sifat diskrit.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik (0, 0) juga menjadi titik terisolasi di metrik kantor pos (padahal bola kecil di (0, 0) tepat berupa bola Euclidean!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Bukti kesetaraan metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan template bukti dua arah untuk membuktikan kesetaraan dua metrik menggunakan bola bersarang maupun konstanta Lipschitz.</p>

  <details>
  <summary><h3>A. Strategi bukti dua arah melalui bola bersarang</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Strategi bukti dua arah melalui bola bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan logis membuktikan τ(d₁) ⊆ τ(d₂) dan τ(d₂) ⊆ τ(d₁).</p>
  <h4>Poin bahasan</h4><p>Dua arah inklusi; pemilihan δ bergantung pada (x, ε); pembedaan ketaksamaan seragam vs titik demi titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Arah 1: ambil U ∈ τ(d₁), x ∈ U, cari ε agar B₁(x, ε) ⊆ U, lalu cari δ₁ agar B₂(x, δ₁) ⊆ B₁(x, ε); ulangi untuk arah 2 (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis secara eksplisit rumus δ₁(x, ε) dan buktikan bahwa d₂(x, y) kurang dari δ₁ berimplikasi d₁(x, y) kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ² untuk membuktikan τ(d₂) = τ(d_∞): arah 1 pilih δ₁ = ε/√2; arah 2 pilih δ₂ = ε. Latihan: Tulis kedua pilihan δ untuk membuktikan τ(d₁) = τ(d₂) pada ℝ².</p>
  <h4>Batas Cakupan</h4><p>Metode paling umum dan paling fleksibel (bekerja untuk kuat maupun lemah).</p>
  <h4>Keterkaitan</h4><p>Diterapkan langsung pada soal latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Hanya membuktikan satu arah τ(d₁) ⊆ τ(d₂) lalu langsung menyimpulkan keduanya sama.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bukti kesetaraan lewat fungsi identitas kontinu</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Memeriksa bukti kesetaraan lewat fungsi identitas kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memandang kesetaraan metrik sebagai kekontinuan dua arah peta identitas id: (X, d₁) ↔ (X, d₂).</p>
  <h4>Poin bahasan</h4><p>Kriteria kontinuitas ε–δ; ekuivalensi id homeomorfisma; keuntungan memakai teorema komposisi.</p>
  <h4>Definisi &amp; notasi</h4><p>τ(d₁) = τ(d₂) jika dan hanya jika id: (X, d₁) → (X, d₂) dan id⁻¹: (X, d₂) → (X, d₁) keduanya kontinu (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji definisi ε–δ untuk f(x) = x pada kedua arah domain–kodomain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, id: (ℝ, |x−y|) → (ℝ, min(|x−y|, 1)) kontinu dengan δ = ε; inversnya kontinu dengan δ = min(ε, 1)/2 (atau langsung δ = ε bila ε ≤ 1, δ = 0,5 bila ε lebih dari 1). Latihan: Tentukan nilai δ untuk kontinuitas id: (ℝ, d) → (ℝ, 3d).</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan konsep metrik ekuivalen dengan bahasa homeomorfisma.</p>
  <h4>Keterkaitan</h4><p>Memperkaya cara pandang bukti topologis.</p>
  <h4>Kesalahan umum</h4><p>Tertukar arah domain dan kodomain saat menuliskan δ.</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan kesetaraan d(x, y) = |x − y| dengan d_k(x, y) = |x³ − y³|</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Membuktikan kesetaraan d(x, y) = |x − y| dengan d_k(x, y) = |x³ − y³|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan contoh non-trivial bahwa dua metrik tak sebanding Lipschitz tetap ekuivalen topologis.</p>
  <h4>Poin bahasan</h4><p>Pemfaktoran x³ − y³; pemilihan δ bergantung pada titik x; analisis sekitar x = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi φ(x) = x³ adalah homeomorfisma ℝ → ℝ sehingga metrik terinduksi d_φ(x, y) = |φ(x) − φ(y)| selalu ekuivalen dengan d (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa untuk tiap x, xₙ³ → x³ ⇔ xₙ → x karena akar pangkat tiga kontinu di seluruh ℝ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada x = 0, |y³| kurang dari ε ⇔ |y| kurang dari ∛ε; pada x = 10, jarak 0,01 di d biasa melompat jadi |10,01³ − 10³| ≈ 3,00 di d₃! Latihan: Buktikan tidak ada konstanta C sehingga |x³ − y³| ≤ C|x − y| untuk semua x, y ∈ ℝ.</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik kesetaraan lemah berbasis homeomorfisma.</p>
  <h4>Keterkaitan</h4><p>Menguatkan contoh Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan kasus x = 0 (tidak ada batas bawah linear) saat mencari konstanta.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat pola bukti langsung dari ketaksamaan bi-Lipschitz</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Mencatat pola bukti langsung dari ketaksamaan bi-Lipschitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan bukti dua arah saat c·d₁ ≤ d₂ ≤ C·d₁ sudah diketahui.</p>
  <h4>Poin bahasan</h4><p>Pemilihan seragam δ₁ = c·ε dan δ₂ = ε/C; efisiensi dua baris bukti.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika c·d₁(x, y) ≤ d₂(x, y) ≤ C·d₁(x, y), langsung pilih δ₁ = c·ε (sebab d₂ kurang dari c·ε ⇒ d₁ kurang dari ε) dan δ₂ = ε/C (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tanda c dan C keduanya positif agar pertidaksamaan tidak berbalik arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d_∞ ≤ d₂ ≤ √2·d_∞ pada ℝ²: arah 1 ambil δ₁ = ε (sebab d₂ kurang dari ε ⇒ d_∞ kurang dari ε); arah 2 ambil δ₂ = ε/√2 (sebab d_∞ kurang dari ε/√2 ⇒ d₂ kurang dari ε). Latihan: Tentukan δ₁ dan δ₂ dari 2d₁ ≤ d₂ ≤ 5d₁.</p>
  <h4>Batas Cakupan</h4><p>Pola bukti tercepat dan paling bersih untuk kesetaraan kuat.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan kunci pada latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menempatkan c dan C sehingga inklusi bola meleset.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membuktikan kesetaraan d₁(x, y) dengan d₂(x, y) = d₁/(1 + d₁)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan membuktikan kesetaraan d₁(x, y) dengan d₂(x, y) = d₁/(1 + d₁).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan transformasi standar yang membatasi sembarang metrik ke rentang [0, 1).</p>
  <h4>Poin bahasan</h4><p>Sifat fungsi monoton naik t/(1 + t); ketaksamaan segitiga fungsi cekung; bukti inklusi bola dua arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang metrik d, fungsi ρ(x, y) = d(x, y) / (1 + d(x, y)) adalah metrik terbatas kurang dari 1 yang ekuivalen topologis dengan d (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan invers t = ρ/(1 − ρ) untuk ε ∈ (0, 1): d kurang dari ε/(1−ε) ⇔ ρ kurang dari ε.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ε = 0,25 pada ρ, maka d kurang dari 0,25/0,75 = 1/3 memberi bola persis sama B_ρ(x, 0,25) = B_d(x, 1/3)! Latihan: Tentukan jari-jari bola d yang tepat sama dengan B_ρ(x, 0,5).</p>
  <h4>Batas Cakupan</h4><p>Konstruksi penting dalam pembuktian metrisasi ruang produk terbilang.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada ruang barisan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa membatasi ε kurang dari 1 saat menyelesaikan pertidaksamaan ρ kurang dari ε (untuk ε ≥ 1, B_ρ(x, ε) = seluruh X!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas berlaku bukti pada ruang bagian tak kosong</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa batas berlaku bukti pada ruang bagian tak kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh konstanta dan inklusi tetap berlaku bila domain diperkecil menjadi A ⊆ X.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan domain kuantor ∀x, y ∈ A; larangan memakai titik luar A sebagai saksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat membuktikan kesetaraan di ruang bagian A, pastikan seluruh titik uji dan bola tetap diiris dengan A (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis B_A(x, r) = B_X(x, r) ∩ A secara konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = (0, 1), d(x, y) = |x − y| dan ρ = d/(1+d) bahkan memenuhi ½·d ≤ ρ ≤ d (ekuivalen kuat di A meski hanya lemah di ℝ!). Latihan: Jelaskan mengapa faktor ½ muncul dari 1/(1 + d) saat d ≤ 1.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum membahas metrik hasil-batas Bab 5.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung menuju Bab 5 (Metrik hasil-batas).</p>
  <h4>Kesalahan umum</h4><p>Mengambil titik x di luar A ketika membuat contoh tandingan untuk ruang bagian A.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Metrik hasil-batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membatasi metrik d pada himpunan X menjadi metrik d_A pada himpunan bagian A ⊆ X beserta bentuk bola terbukanya.</p>

  <details>
  <summary><h3>A. Pembatasan metrik ke himpunan bagian A ⊆ X</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Pembatasan metrik ke himpunan bagian A ⊆ X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa batasan d_A(x, y) = d(x, y) untuk x, y ∈ A otomatis memenuhi seluruh aksioma metrik.</p>
  <h4>Poin bahasan</h4><p>Definisi d_A = d|_(A×A); pewarisan aksioma positif, simetri, dan segitiga; notasi bola B_A.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap ruang metrik (X, d) dan himpunan bagian A ⊆ X, fungsi d_A = d|_(A×A) adalah metrik pada A yang disebut metrik hasil-batas (subspace metric) (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak dua titik di A menggunakan rumus d yang sama, namun batasi pusat dan anggota bola hanya dari A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = [0, 1] ⊂ ℝ, bola terbuka B_A(0; 0,3) = (−0,3; 0,3) ∩ [0, 1] = [0, 0,3). Perhatikan himpunan [0, 0,3) terbuka di A meski tidak terbuka di ℝ! Latihan: Tentukan B_A(1; 0,25) untuk A = [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Konsep dasar topologi subruang metrik.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti catatan ruang bagian Bab 1.F dan Bab 4.F.</p>
  <h4>Kesalahan umum</h4><p>Mengira himpunan terbuka di ruang bagian A selalu harus terbuka di ruang induk X.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus bola terbuka pada garis dan lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Contoh kasus bola terbuka pada garis dan lingkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambarkan bola terbuka hasil-batas pada himpunan diskrit ℤ dan lingkaran S¹.</p>
  <h4>Poin bahasan</h4><p>Bola di (ℤ, d) berupa titik tunggal; busur terbuka di (S¹, d₂); perbandingan jari-jari besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Bola terbuka di (A, d_A) selalu berbentuk B_A(x, r) = B_X(x, r) ∩ A (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Iris bola ruang induk dengan A lalu tentukan apakah titik batas A ikut termuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = ℤ ⊂ ℝ: B_ℤ(3, 0,8) = {3} sehingga topologi subruang ℤ bersifat diskrit! Pada S¹ ⊂ ℝ²: B_(S¹)((1,0), 1) berupa busur terbuka tanpa titik ujung. Latihan: Tentukan B_A(0; 1,5) untuk A = {−2, 0, 1, 3} ⊂ ℝ.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan bahwa ruang bagian ruang kontinu bisa bersifat diskrit.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal latihan ruang bagian Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa memotong bagian bola yang keluar dari lingkaran atau selang A.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa himpunan terbuka dan tertutup relatif di A</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Memeriksa himpunan terbuka dan tertutup relatif di A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan suatu himpunan U ⊆ A terbuka (atau tertutup) di dalam (A, d_A).</p>
  <h4>Poin bahasan</h4><p>Teorema karakterisasi: U terbuka di A ⇔ U = V ∩ A untuk suatu V terbuka di X.</p>
  <h4>Definisi &amp; notasi</h4><p>U terbuka relatif di A jika dan hanya jika ada V terbuka di X sehingga U = V ∩ A; hal serupa berlaku bagi himpunan tertutup (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari saksi V terbuka di X (biasanya selang atau bola terbuka) lalu periksa V ∩ A = U.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = [0, 1) ∪ {2} ⊂ ℝ, singleton {2} sekaligus terbuka dan tertutup (clopen) di A karena {2} = (1,5; 2,5) ∩ A dan {2} = [2, 3] ∩ A! Latihan: Tunjukkan [0,5; 1) tertutup relatif di A = [0, 1) tetapi tidak tertutup di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Kriteria penting yang terus dipakai pada seluruh topologi umum.</p>
  <h4>Keterkaitan</h4><p>Melengkapi definisi bola subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menyebut [0, 0,3) &#x27;tidak terbuka karena mengandung titik ujung 0&#x27;.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan pelestarian sifat topologi hasil-batas</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Menyimpulkan pelestarian sifat topologi hasil-batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa topologi yang diinduksi metrik d_A persis sama dengan topologi subruang dari τ(d).</p>
  <h4>Poin bahasan</h4><p>Komutativitas konstruksi: τ(d_A) = τ(d)|_A; kesetaraan dua jalur definisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagram metrik → topologi dan pembatasan → subruang bersifat komutatif (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan setiap bola B_A(x, r) terbuka di topologi subruang dan setiap V ∩ A terbuka di τ(d_A).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = (0, 2) ⊂ ℝ, baik membatasi metrik dulu maupun mengambil topologi subruang dulu sama-sama menghasilkan himpunan terbuka selang biasa di dalam (0, 2). Latihan: Mengapa hal ini menjamin bahwa jika U terbuka di A dan A terbuka di X, maka U terbuka di X?</p>
  <h4>Batas Cakupan</h4><p>Menyatukan sudut pandang metrik dan topologi umum.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 05 ke Buku 06 (Ruang Topologi).</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi subruang dari metrik berbeda dari topologi metrik hasil-batas.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa sifat tertutup A terhadap kelengkapan d_A</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa sifat tertutup A terhadap kelengkapan d_A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat bahwa sifat ruang metrik lengkap diwariskan ke subruang A jika dan hanya jika A tertutup di X.</p>
  <h4>Poin bahasan</h4><p>Hubungan subruang lengkap dan himpunan tertutup; contoh tandingan selang terbuka (0, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila (X, d) lengkap, maka (A, d_A) lengkap ⇔ A tertutup di X (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dengan barisan Cauchy xₙ di A yang berlimit x ∈ X: apakah x wajib berada di A?</p>
  <h4>Contoh &amp; latihan</h4><p>A = [0, 1] tertutup di ℝ sehingga lengkap; sebaliknya A = (0, 1) tidak tertutup sehingga barisan Cauchy xₙ = 1/(n+1) menuju 0 ∉ (0, 1) (tidak lengkap!). Latihan: Tentukan apakah ℤ dan ℚ sebagai subruang ℝ bersifat lengkap.</p>
  <h4>Batas Cakupan</h4><p>Catatan penting perbedaan sifat topologis vs metrik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum sifat turunan ruang bagian Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap subruang dari ruang lengkap pasti otomatis lengkap.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Sifat ruang bagian metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sifat apa saja yang diwariskan oleh setiap ruang bagian metrik (sifat herediter) serta mana yang tidak.</p>

  <details>
  <summary><h3>A. Sifat keterpisahan dan Hausdorff pada ruang bagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Sifat keterpisahan dan Hausdorff pada ruang bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa setiap subruang metrik selalu terpisah Hausdorff dan keterbilangan pertama.</p>
  <h4>Poin bahasan</h4><p>Pewarisan sifat Hausdorff; pemisahan dua titik berbeda dengan bola disjoint; sifat herediter.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua titik berbeda x, y ∈ A, ambil r = d(x, y)/2; maka B_A(x, r) dan B_A(y, r) saling lepas di A (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan B_A(x, r) ∩ B_A(y, r) = ∅ memakai ketaksamaan segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = {1/n : n ∈ ℤ⁺} ∪ {0} ⊂ ℝ, titik 1 dan 1/2 berjarak 1/2 sehingga dipisahkan bola berjari-jari 1/4 yang saling lepas. Latihan: Tentukan jari-jari pemisah maksimum untuk titik 0 dan 1/10 di A.</p>
  <h4>Batas Cakupan</h4><p>Sifat dasar yang selalu lestari di setiap ruang bagian.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5 ke sifat ruang bagian lebih umum.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua jarak d(x, y) sehingga dua bola pemisah masih beririsan.</p>
  </details>

  <details>
  <summary><h3>B. Contoh pewarisan ketaksamaan dan diameter himpunan bagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Contoh pewarisan ketaksamaan dan diameter himpunan bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung diameter diam(A) = sup {d(x, y) : x, y ∈ A} dan melihat batas diam(B) ≤ diam(A) untuk B ⊆ A.</p>
  <h4>Poin bahasan</h4><p>Definisi diameter himpunan; sifat monoton B ⊆ A ⇒ diam(B) ≤ diam(A); kasus tak berbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan A disebut terbatas jika diam(A) kurang dari ∞ (setara: termuat dalam satu bola B(x₀, R)) (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil supremum jarak seluruh pasangan titik di dalam A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bola satuan cakram B₂(0, 1) di ℝ², diameter tepat 2 (bukan 1!); pada persegi B_∞(0, 1) sisi 2, diameter Euclidean adalah 2√2 ≈ 2,83. Latihan: Hitung diameter Euclidean dan Manhattan dari segmen garis yang menghubungkan (0, 0) ke (3, 4).</p>
  <h4>Batas Cakupan</h4><p>Menghindari kesalahan umum diameter = jari-jari.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penaksiran jarak Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan diameter bola B(x, r) dengan r (padahal diam ≤ 2r!).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa sifat yang tidak diwariskan (keterhubungan &amp; kekompakan)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Memeriksa sifat yang tidak diwariskan (keterhubungan &amp; kekompakan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan contoh subruang tak terhubung dan tak kompak di dalam ruang induk ℝ atau [0, 1].</p>
  <h4>Poin bahasan</h4><p>Sifat bukan herediter; contoh tandingan (0, 1) ∪ (2, 3); contoh (0, 1) di dalam [0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Keterhubungan, kekompakan, dan kelengkapan bukan sifat herediter: ruang bagian dari ruang terhubung/kompak bisa gagal mewarisinya (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup sajikan satu subruang A ⊆ X yang memecah sifat ruang induk.</p>
  <h4>Contoh &amp; latihan</h4><p>ℝ terhubung tetapi A = ℝ \ {0} terputus menjadi (−∞, 0) ∪ (0, ∞). Selang [0, 1] kompak tetapi A = (0, 1) tidak kompak. Latihan: Berikan satu subruang dari cakram satuan tertutup ℝ² yang tidak terhubung.</p>
  <h4>Batas Cakupan</h4><p>Pembedaan penting sifat herediter vs non-herediter.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan subruang dari ruang kompak pasti selalu kompak tanpa mengecek ketertutupan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan penutup (closure) di ruang bagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Mencatat hubungan penutup (closure) di ruang bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai rumus Cl_A(E) = Cl_X(E) ∩ A untuk menghitung penutup himpunan E ⊆ A.</p>
  <h4>Poin bahasan</h4><p>Rumus penutup relatif; contoh titik batas yang keluar dari A; pembedaan interior.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap E ⊆ A ⊆ X, penutup E di dalam A adalah Cl_A(E) = Cl_X(E) ∩ A (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penutup E di ruang induk X dahulu, lalu iris hasilnya dengan A.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil X = ℝ, A = (0, 1), E = (0, 0,5]: Cl_ℝ(E) = [0, 0,5], sehingga Cl_A(E) = [0, 0,5] ∩ (0, 1) = (0, 0,5]! Latihan: Tentukan Cl_A(E) untuk X = ℝ, A = ℚ, dan E = (0, √2) ∩ ℚ.</p>
  <h4>Batas Cakupan</h4><p>Rumus cepat yang sering dipakai dalam pembuktian topologi.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada kajian subruang Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan titik 0 ke dalam Cl_A(E) padahal 0 bukan anggota ruang bagian A.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan metrik pada ruang bagian tak trivial</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan membandingkan metrik pada ruang bagian tak trivial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesetaraan d₁ dan d₂ saat dibatasi ke himpunan parabola y = x².</p>
  <h4>Poin bahasan</h4><p>Pembatasan metrik ke kurva; ketaksamaan d_∞ ≤ d₂ ≤ d₁ tetap lestari; contoh jarak pasangan titik.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena d_∞ ≤ d₂ ≤ d₁ ≤ 2d_∞ di ℝ², ketiga metrik tetap ekuivalen kuat pada parabola P = {(x, x²) : x ∈ ℝ} (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ketiga jarak antara (0, 0) dan (2, 4) di P lalu cek rantai ketaksamaannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara (0, 0) dan (2, 4): d_∞ = 4, d₂ = √20 ≈ 4,47, d₁ = 6 → memenuhi 4 ≤ 4,47 ≤ 6 ≤ 8! Latihan: Hitung ketiga jarak antara (−1, 1) dan (1, 1) di parabola P.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum mendalami ruang Euclidean ℝⁿ di Bab 7.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kembali Bab 3 ke kurva subruang.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak terpendek pada kurva (jarak geodesik) sama dengan metrik hasil-batas Euclidean.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Jarak standar Euclidean</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jarak standar Euclidean d₂ pada ℝⁿ untuk dimensi umum n, ketaksamaan Cauchy–Schwarz, dan sifat invarian isometri.</p>

  <details>
  <summary><h3>A. Rumus jarak Euclidean pada ℝⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Rumus jarak Euclidean pada ℝⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas rumus Pythagoras dari bidang ℝ² ke ruang berdimensi berhingga n.</p>
  <h4>Poin bahasan</h4><p>Norma Euclidean ‖x‖₂; fungsi jarak d₂(x, y) = ‖x − y‖₂; syarat positif dan simetri.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk x = (x₁,…,xₙ) dan y = (y₁,…,yₙ) di ℝⁿ, d₂(x, y) = √(Σ (xᵢ − yᵢ)²) untuk i = 1 sampai n (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih tiap koordinat, kuadratkan, jumlahkan seluruhnya, lalu ambil akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ³ antara (1, 0, −1) dan (3, 2, 1): Δ = (2, 2, 2) ⇒ d₂ = √(4 + 4 + 4) = √12 = 2√3 ≈ 3,464. Latihan: Hitung jarak Euclidean di ℝ⁴ antara (1, 2, 0, −1) dan (2, 0, 2, 1).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat metrik dan topologi (kalkulus vektor menjadi milik Calculus Buku 15).</p>
  <h4>Keterkaitan</h4><p>Memperluas perbandingan Bab 3 ke dimensi umum n.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengkuadratkan komponen negatif sehingga tanda minus terbuang keliru atau masuk ke dalam akar.</p>
  </details>

  <details>
  <summary><h3>B. Ketaksamaan Cauchy–Schwarz sebagai kunci ketaksamaan segitiga</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Ketaksamaan Cauchy–Schwarz sebagai kunci ketaksamaan segitiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan |⟨x, y⟩| ≤ ‖x‖₂·‖y‖₂ dan menurunkannya ke ketaksamaan segitiga ‖x + y‖₂ ≤ ‖x‖₂ + ‖y‖₂.</p>
  <h4>Poin bahasan</h4><p>Hasil kali dalam standar; bukti diskriminan kuadrat ≥ 0; penurunan segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari ‖x + y‖₂² = ‖x‖₂² + 2⟨x, y⟩ + ‖y‖₂² ≤ ‖x‖₂² + 2‖x‖₂‖y‖₂ + ‖y‖₂² = (‖x‖₂ + ‖y‖₂)² diperoleh ‖x + y‖₂ ≤ ‖x‖₂ + ‖y‖₂ (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta ‖x + t·y‖₂² ≥ 0 untuk semua t ∈ ℝ guna membuktikan Cauchy–Schwarz.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ³ untuk x = (1, 2, 2) (‖x‖=3) dan y = (2, −1, 2) (‖y‖=3): ⟨x, y⟩ = 2 − 2 + 4 = 4 ≤ 3·3 = 9! Latihan: Uji Cauchy–Schwarz untuk x = (1, 1, 1, 1) dan y = (1, −1, 1, −1).</p>
  <h4>Batas Cakupan</h4><p>Inti pembuktian bahwa d₂ benar-benar metrik untuk semua n ≥ 1.</p>
  <h4>Keterkaitan</h4><p>Memperkuat rigor aljabar metrik ℝⁿ.</p>
  <h4>Kesalahan umum</h4><p>Mengira Cauchy–Schwarz hanya berlaku pada dimensi 2 dan 3.</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan d_∞, d₂, dan d₁ pada ℝⁿ</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Membandingkan d_∞, d₂, dan d₁ pada ℝⁿ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat ketergantungan konstanta pengapit pada dimensi n: √n dan n.</p>
  <h4>Poin bahasan</h4><p>Rantai ketaksamaan d_∞ ≤ d₂ ≤ √n·d_∞ dan d_∞ ≤ d₁ ≤ n·d_∞; kesetaraan kuat setiap n tetap.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x, y ∈ ℝⁿ tetap, berlaku d_∞ ≤ d₂ ≤ √n·d_∞ dan d₂ ≤ d₁ ≤ √n·d₂ (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan faktor √n terjadi tepat saat seluruh |xᵢ − yᵢ| sama besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ⁴ untuk Δ = (1, 1, 1, 1): d_∞ = 1, d₂ = √4 = 2 = √4·d_∞, d₁ = 4 = 4·d_∞! Latihan: Tentukan nilai d_∞, d₂, dan d₁ untuk Δ = (2, 2, 2, 2, 2, 2, 2, 2, 2) di ℝ⁹.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan konstanta √n tumbuh tak berbatas saat n → ∞ (petunjuk penting Bab 9!).</p>
  <h4>Keterkaitan</h4><p>Landasan langsung memahami mengapa kesetaraan bisa pecah di dimensi tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan konstanta √2 dari ℝ² untuk ℝⁿ berdimensi tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat invarian translasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Menyimpulkan sifat invarian translasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jarak Euclidean tidak berubah jika kedua titik digeser oleh vektor v yang sama.</p>
  <h4>Poin bahasan</h4><p>Sifat d₂(x + v, y + v) = d₂(x, y); bentuk bola sama di mana pun pusatnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Translasi T_v(x) = x + v adalah isometri sehingga memetakan B(x, r) tepat ke B(x + v, r) (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan (x + v) − (y + v) = x − y sebelum menghitung norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggeser titik (1, 2) dan (4, 6) dengan v = (100, −50) menghasilkan (101, −48) dan (104, −44) yang tetap berjarak 5. Latihan: Tunjukkan bahwa d₁ dan d_∞ juga invarian terhadap translasi.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada translasi sederhana (rotasi/geometri vektor penuh di Geometri Buku 17).</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan pembuktian topologi bola ke pusat (0, 0).</p>
  <h4>Kesalahan umum</h4><p>Mengira translasi mengubah jari-jari atau bentuk bola terbuka.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung jarak titik ke himpunan d(x, A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan menghitung jarak titik ke himpunan d(x, A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan rumus jarak titik ke himpunan d(x, A) = inf {d₂(x, a) : a ∈ A}.</p>
  <h4>Poin bahasan</h4><p>Definisi infimum jarak; kasus x ∈ A memberi jarak 0; kaitan dengan penutup Cl(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk himpunan tak kosong A ⊆ X, berlaku d(x, A) = 0 jika dan hanya jika x ∈ Cl(A) (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari titik a ∈ A terdekat atau hitung limit barisan titik di A yang mendekati x.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ² untuk A = {(t, 0) : t ∈ ℝ} (sumbu-x) dan x = (3, 4), jaraknya adalah inf √((3−t)² + 16) = 4 (dicapai di t = 3). Latihan: Tentukan jarak dari x = 0 ke himpunan terbuka A = (2, 5) di ℝ.</p>
  <h4>Batas Cakupan</h4><p>Konsep jarak penting sebelum penaksiran jarak Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan jarak metrik dengan definisi penutup Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;d(x, A) = 0 ⇒ x ∈ A&#x27; (salah pada himpunan terbuka seperti A = (2, 5) dan x = 2!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas cakupan terhadap Calculus dan Geometri</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa batas cakupan terhadap Calculus dan Geometri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa turunan, gradien, dan geometri vektor penuh di ℝⁿ menjadi milik Calculus Buku 15 dan Geometri Buku 17.</p>
  <h4>Poin bahasan</h4><p>Fokus Buku 05 terbatas pada sifat metrik dan topologi ruang Euclidean.</p>
  <h4>Definisi &amp; notasi</h4><p>Tandai setiap analisis di sini berfokus pada bola terbuka, kesetaraan metrik, dan himpunan bagian (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilah setiap masalah: (1) cek apakah hanya memakai fungsi jarak d₂(x, y) dan bola terbuka B₂(x, r); (2) jika membutuhkan turunan parsial atau gradien, alihkan ke Calculus (Buku 15); (3) jika membutuhkan sudut, rotasi, atau hasil kali silang, alihkan ke Geometri (Buku 17).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada ℝ², menentukan apakah (1, 1) berada di dalam bola terbuka B₂((0, 0), 2) cukup dengan menghitung d₂((1, 1), (0, 0)) = √2 &lt; 2 (ranah Buku 05), sedangkan menghitung luas cakram dengan integral lipat atau sudut vektor diserahkan ke Buku 15/17. Latihan: Klasifikasikan mana yang termasuk kajian Buku 05: (a) membuktikan B₂(x, r) terbuka, (b) menghitung ∇f(x, y).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum mengkaji bola pada dimensi berbeda di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan resmi kurikulum.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan topik diferensiasi parsial atau determinan matriks ke dalam bab metrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bola pada dimensi berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengamati perubahan volume, diameter, dan geometri bola satuan B₂, B₁, dan B_∞ saat dimensi n naik dari 1 ke 2, 3, dan n besar.</p>

  <details>
  <summary><h3>A. Bola satuan pada ℝ¹, ℝ², dan ℝ³</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Bola satuan pada ℝ¹, ℝ², dan ℝ³.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan wujud bola terbuka berjari-jari r untuk n = 1, 2, dan 3.</p>
  <h4>Poin bahasan</h4><p>Selang terbuka di ℝ¹; cakram di ℝ²; bola pejal tanpa kulit di ℝ³; perbedaan bola vs kulit bola.</p>
  <h4>Definisi &amp; notasi</h4><p>B_2(0, r) = {x ∈ ℝⁿ : Σ xᵢ² kurang dari r²}; batas luarnya adalah sphere Sⁿ⁻¹ = {x : Σ xᵢ² = r²} (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membedakan tanda &#x27;&lt;&#x27; (bola terbuka), &#x27;≤&#x27; (bola tertutup), dan &#x27;=&#x27; (kulit/sphere).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 1: B(0, 1) = (−1, 1) dan batasnya {−1, 1}. Pada n = 2: cakram x²+y² kurang dari 1 dan batasnya lingkaran S¹. Pada n = 3: bagian dalam bola dan batasnya S². Latihan: Tuliskan persamaan bola terbuka dan batasnya pada n = 4.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi transisi dimensi rendah.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat ℝⁿ dari Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyebut himpunan titik x² + y² = 1 sebagai &#x27;bola terbuka&#x27; (itu kulit lingkaran!).</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan inklusi sudut bola d_∞ vs bola d₂ saat n membesar</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Membandingkan inklusi sudut bola d_∞ vs bola d₂ saat n membesar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa sudut kubus satuan (1, 1, …, 1) menjauh sebesar √n dari pusat bola d₂.</p>
  <h4>Poin bahasan</h4><p>Jarak sudut kubus (1,…,1) ke pusat; penyusutan relatif bola d₂ di dalam kubus [−1, 1]ⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak sudut (1,…,1) ∈ [−1, 1]ⁿ ke pusat adalah √n, sedangkan jari-jari bola dalam terbesar tetap 1 (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio jarak sudut terhadap jari-jari bola dalam: √n / 1 = √n.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ²: jarak sudut √2 ≈ 1,41; di ℝ³: √3 ≈ 1,73; di ℝ⁴: √4 = 2,00 (dua kali jari-jari bola!); di ℝ¹⁰⁰: √100 = 10! Latihan: Pada dimensi berapa jarak sudut kubus tepat sama dengan 5 kali jari-jari bola?</p>
  <h4>Batas Cakupan</h4><p>Intuisi geometris paling mengejutkan di dimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara visual alasan konstanta √n di Bab 7.C.</p>
  <h4>Kesalahan umum</h4><p>Membayangkan bola dalam ℝ¹⁰⁰ tetap mengisi sebagian besar volume kubus pembungkusnya.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan paradoks volume bola satuan di dimensi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menyimpulkan paradoks volume bola satuan di dimensi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa perbandingan volume bola d₂ terhadap volume kubus [−1, 1]ⁿ menyusut menuju 0 saat n → ∞.</p>
  <h4>Poin bahasan</h4><p>Volume kubus 2ⁿ; volume bola n = 1, 2, 3, 4; rasio V_bola / V_kubus.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume kubus sisi 2 adalah 2ⁿ; volume bola satuan V₁=2, V₂=π≈3,14, V₃=4π/3≈4,19, V₄=π²/2≈4,93 (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio Vₙ / 2ⁿ untuk n = 1, 2, 3, 4 guna melihat tren penurunan tajam.</p>
  <h4>Contoh &amp; latihan</h4><p>n=1: 2/2 = 100%; n=2: 3,14/4 = 78,5%; n=3: 4,19/8 = 52,4%; n=4: 4,93/16 = 30,8%! Latihan: Perkirakan apakah rasio pada n = 5 lebih besar atau lebih kecil dari 20%.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif &#x27;kutukan dimensi&#x27; tanpa fungsi Gamma penuh.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi geometri ruang dimensi tinggi sebelum Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira bola satuan selalu mencakup lebih dari separuh kubus di semua dimensi.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan diameter bola di metrik d₁, d₂, dan d_∞</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Mencatat hubungan diameter bola di metrik d₁, d₂, dan d_∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan diameter ketiga bola satuan di ℝⁿ.</p>
  <h4>Poin bahasan</h4><p>Seluruh bola satuan B(0, 1) berdiameter tepat 2 pada metriknya sendiri, tetapi berbeda jika diukur metrik lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℝⁿ, diam_(d₂)(B_∞(0, 1)) = 2√n, sedangkan diam_(d₂)(B₁(0, 1)) = 2 (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil dua titik diagonal berlawanan (−1,…,−1) dan (1,…,1) untuk kubus B_∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ³: kubus B_∞(0, 1) memiliki diameter Euclidean 2√3 ≈ 3,46, sedangkan belah ketupat/oktahedron B₁(0, 1) tetap berdiameter Euclidean 2. Latihan: Hitung diameter Euclidean kubus B_∞(0, 1) pada ℝ⁴.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterukuran metrik lintas pasangan bola.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan diameter Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira diameter Euclidean dari bola satuan B_∞ selalu sama dengan 2 di semua dimensi.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bola terbuka yang sama untuk dua dimensi bersarang</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa bola terbuka yang sama untuk dua dimensi bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa irisan bola ℝ³ dengan bidang z = 0 tepat menghasilkan bola berjari-jari sama di ℝ².</p>
  <h4>Poin bahasan</h4><p>Irisan B³((0,0,0), r) ∩ {z = 0} = B²((0,0), r); perwujudan konkret metrik hasil-batas.</p>
  <h4>Definisi &amp; notasi</h4><p>Memandang ℝ² sebagai subruang {(x, y, 0)} ⊂ ℝ³ mengembalikan tepat bola cakram d₂ (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan z = 0 ke x² + y² + z² kurang dari r².</p>
  <h4>Contoh &amp; latihan</h4><p>Irisan bola berjari-jari 5 dengan bidang z = 3 menghasilkan cakram x² + y² kurang dari 16 berjari-jari √(25 − 9) = 4! Latihan: Tentukan jari-jari cakram irisan B³((0,0,0), 10) dengan bidang z = 6.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum melompat ke dimensi tak hingga di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri dimensi dengan ruang bagian Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi z² dari r² ketika pusat bola tidak terletak di bidang potong.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Contoh berdimensi tak hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan fenomena baru di ruang berdimensi tak hingga (seperti ℓ¹ dan ℓ^∞ atau C[0, 1]): dua metrik yang ekuivalen di ℝⁿ bisa menjadi tidak ekuivalen!</p>

  <details>
  <summary><h3>A. Ruang fungsi kontinu C[0, 1] dengan metrik sup vs metrik L¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Ruang fungsi kontinu C[0, 1] dengan metrik sup vs metrik L¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan d_∞(f, g) = sup |f(x) − g(x)| dan d₁(f, g) = ∫₀¹ |f(x) − g(x)| dx pada C[0, 1].</p>
  <h4>Poin bahasan</h4><p>Rumus d_∞ dan d₁ pada fungsi; batas satu arah d₁ ≤ d_∞; contoh fungsi puncak segitiga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap f, g ∈ C[0, 1], selalu berlaku d₁(f, g) ≤ d_∞(f, g), sehingga setiap himpunan terbuka di d₁ juga terbuka di d_∞ (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa integral fungsi kontinu kurang dari atau sama dengan maksimumnya pada selang panjang 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk f(x) = x dan g(x) = 0: d_∞(f, g) = 1 dan d₁(f, g) = ∫₀¹ x dx = 1/2 ≤ 1. Latihan: Hitung d_∞(f, 0) dan d₁(f, 0) untuk f(x) = x² pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Contoh paling terkenal pemisahan metrik di dimensi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menerapkan peringatan konstanta √n Bab 7.C ke ruang fungsi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua metrik standar yang ekuivalen di ℝⁿ tetap ekuivalen di C[0, 1].</p>
  </details>

  <details>
  <summary><h3>B. Membuktikan d₁ dan d_∞ tidak ekuivalen di C[0, 1]</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Membuktikan d₁ dan d_∞ tidak ekuivalen di C[0, 1].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai barisan fungsi runcing tinggi 1 dan alas menyempit 2/n sebagai contoh tandingan.</p>
  <h4>Poin bahasan</h4><p>Barisan fungsi tenda fₙ; nilai d₁(fₙ, 0) → 0; nilai d_∞(fₙ, 0) = 1 konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila ada barisan fₙ dengan d₁(fₙ, 0) → 0 tetapi d_∞(fₙ, 0) ↛ 0, maka kedua metrik tidak ekuivalen (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur luas segitiga tinggi 1 dan alas 1/n: luas = 1/(2n) → 0 sementara tinggi puncak tetap 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil fungsi kontinu fₙ(x) = xⁿ pada [0, 1]: d₁(xⁿ, 0) = ∫₀¹ xⁿ dx = 1/(n+1) → 0, tetapi d_∞(xⁿ, 0) = max xⁿ = 1 untuk semua n! Jadi τ(d₁) ⊊ τ(d_∞) (ketat!). Latihan: Jelaskan mengapa bukti ini tidak memerlukan gambar segitiga bercabang.</p>
  <h4>Batas Cakupan</h4><p>Bukti sangat ringkas dan elegan memakai xⁿ.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan uji barisan Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira d₁ ≤ d_∞ membuat kedua metrik otomatis ekuivalen.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan hubungan kehalusan topologi τ(d₁) ⊊ τ(d_∞)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Menyimpulkan hubungan kehalusan topologi τ(d₁) ⊊ τ(d_∞).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan topologi lebih halus (d_∞) dari topologi lebih kasar (d₁).</p>
  <h4>Poin bahasan</h4><p>Inklusi bola B_(d_∞)(0, 1) ⊆ B_(d₁)(0, 1); himpunan terbuka di d_∞ yang gagal di d₁.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena d₁ ≤ d_∞, setiap bola d₁ memuat bola d_∞ sehingga τ(d₁) lebih kasar daripada τ(d_∞) (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bola B_(d_∞)(0, 1/2) tidak memuat satu pun bola B_(d₁)(0, δ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sembarang δ lebih dari 0, pilih n besar sehingga 1/(n+1) kurang dari δ: fungsi xⁿ berada di B_(d₁)(0, δ) tetapi di luar B_(d_∞)(0, 1/2) sebab d_∞ = 1! Latihan: Tentukan nilai n minimum agar xⁿ ∈ B_(d₁)(0, 0,05).</p>
  <h4>Batas Cakupan</h4><p>Konsep lebih halus vs lebih kasar yang dilanjutkan di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 05 dengan perbandingan topologi Buku 06 Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menulis τ(d_∞) ⊆ τ(d₁) terbalik dari arah sebenarnya.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat kegagalan bola tertutup kompak di dimensi tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Mencatat kegagalan bola tertutup kompak di dimensi tak hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati barisan vektor satuan e₁, e₂, e₃, … di ruang barisan ℓ².</p>
  <h4>Poin bahasan</h4><p>Barisan ortonormal eₙ; jarak antar-titik konstan √2; tiada subbarisan konvergen.</p>
  <h4>Definisi &amp; notasi</h4><p>Di ruang barisan ℓ² = {x : Σ xᵢ² kurang dari ∞}, vektor satuan baku eₙ memenuhi ‖eₙ‖₂ = 1 dan ‖eₙ − eₘ‖₂ = √2 untuk n ≠ m (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena seluruh jarak berpasangan tetap √2, tidak ada subbarisan Cauchy yang bisa diekstrak.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola tertutup berjari-jari 1 di ℓ² memuat seluruh barisan {eₙ}, sehingga tertutup dan terbatas namun TIDAK kompak! Latihan: Berapa jarak ‖eₙ − eₘ‖ pada metrik sup ℓ^∞ dan metrik ℓ¹?</p>
  <h4>Batas Cakupan</h4><p>Kontras mencolok terhadap Teorema Heine–Borel di ℝⁿ.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan ruang barisan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira &#x27;tertutup dan terbatas&#x27; selalu berarti kompak di semua ruang metrik.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan metrik pada ruang polinomial</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan membandingkan metrik pada ruang polinomial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek perbedaan d_∞ vs d₁ pada polinomial P = ℝ[x] di selang [0, 1].</p>
  <h4>Poin bahasan</h4><p>Ruang bagian polinomial dari C[0, 1]; pewarisan ketidaksetaraan xⁿ.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena contoh tandingan fₙ(x) = xⁿ merupakan polinomial, ketidaksetaraan τ(d₁) ⊊ τ(d_∞) tetap berlaku di ruang polinomial! (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan langsung perhitungan ∫₀¹ xⁿ dx = 1/(n+1) dan sup xⁿ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ruang polinomial berderajat ≤ 10 (dimensi berhingga!), d₁ dan d_∞ tetap ekuivalen; begitu derajat tak dibatasi (dimensi tak hingga), kesetaraan langsung pecah! Latihan: Mengapa membatasi derajat polinomial ≤ k memulihkan kesetaraan?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum mengkaji metrik padanan ruang barisan Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan batas tajam antara dimensi berhingga vs tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa himpunan polinomial berderajat ≤ k adalah ruang berdimensi k + 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Metrik padanan pada ruang barisan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ruang barisan ℓ¹, ℓ², ℓ^∞ serta metrik produk terbilang D(x, y) = sup min(|xₙ − yₙ|, 1)/n pada ℝ^ω.</p>

  <details>
  <summary><h3>A. Ruang barisan ℓ¹, ℓ², dan ℓ^∞</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Ruang barisan ℓ¹, ℓ², dan ℓ^∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan tiga norma barisan paling penting dan inklusi himpunannya.</p>
  <h4>Poin bahasan</h4><p>Syarat kekonvergenan deret; inklusi ketat ℓ¹ ⊂ ℓ² ⊂ ℓ^∞; contoh barisan harmonik 1/n.</p>
  <h4>Definisi &amp; notasi</h4><p>x = (xₙ) ada di ℓ¹ bila Σ|xₙ| kurang dari ∞; di ℓ² bila Σ xₙ² kurang dari ∞; di ℓ^∞ bila sup|xₙ| kurang dari ∞ (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek konvergensi deret p untuk p = 1 vs p = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan xₙ = 1/n berada di ℓ² (sebab Σ 1/n² = π²/6 kurang dari ∞) dan di ℓ^∞ (sup = 1), tetapi TIDAK berada di ℓ¹ (deret harmonik divergen!). Latihan: Tentukan ruang mana saja yang memuat barisan xₙ = 1/n² dan xₙ = (−1)ⁿ.</p>
  <h4>Batas Cakupan</h4><p>Fondasi analisis fungsional pengantar.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan contoh ℓ² dari Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira barisan yang menuju 0 pasti berada di ℓ¹.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa ketaksamaan d_∞ ≤ d₂ ≤ d₁ pada ℓ¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa ketaksamaan d_∞ ≤ d₂ ≤ d₁ pada ℓ¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa urutan ketaksamaan tiga metrik klasik tetap bertahan di ℓ¹.</p>
  <h4>Poin bahasan</h4><p>Bukti ketaksamaan |xₙ| ≤ √(Σ xₖ²) ≤ Σ|xₖ|; tidak adanya konstanta balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x, y ∈ ℓ¹, berlaku d_∞(x, y) ≤ d₂(x, y) ≤ d₁(x, y) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan (Σ |aₖ|)² = Σ aₖ² + 2 Σ_(i&lt;j) |aᵢ||aⱼ| ≥ Σ aₖ².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = (1, 1/2, 1/4, 1/8, …): d_∞ = 1, d₂ = √(4/3) ≈ 1,155, d₁ = 2 — tepat memenuhi 1 ≤ 1,155 ≤ 2! Latihan: Uji ketiga jarak dari 0 ke barisan (1, 1/4, 1/9, …) (tiga suku pertama).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada domain bersama ℓ¹.</p>
  <h4>Keterkaitan</h4><p>Perluasan langsung Bab 3.C ke barisan tak hingga.</p>
  <h4>Kesalahan umum</h4><p>Menyangka d₁ ≤ C·d_∞ berlaku di ℓ¹.</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan ketidaksamaan d_∞, d₂, d₁ tidak ekuivalen di ℓ¹</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Membuktikan ketidaksamaan d_∞, d₂, d₁ tidak ekuivalen di ℓ¹.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai barisan rata-rata n suku pertama vₙ = (1/n, …, 1/n, 0, …) sebagai contoh tandingan.</p>
  <h4>Poin bahasan</h4><p>Perhitungan norma vₙ; batas nol vs batas konstan 1; pembedaan tiga topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan vₙ berpanjang n elemen bernilai 1/n memenuhi d_∞(vₙ, 0) = 1/n → 0, d₂(vₙ, 0) = 1/√n → 0, tetapi d₁(vₙ, 0) = n·(1/n) = 1! (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga nilai norma saat n → ∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 100: d_∞ = 0,01, d₂ = 0,10, sedangkan d₁ = 1,00! Jadi vₙ → 0 di d_∞ dan d₂ tetapi tidak di d₁. Latihan: Cari barisan wₙ yang menuju 0 di d_∞ tetapi tetap berjarak d₂(wₙ, 0) = 1.</p>
  <h4>Batas Cakupan</h4><p>Bukti ringkas pembeda ketiga topologi ruang barisan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi contoh xⁿ pada Bab 9.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergensi koordinat demi koordinat (vₙ(k) → 0) memaksa d₁(vₙ, 0) → 0.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat metrik produk terbilang D(x, y) pada ℝ^ω</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat metrik produk terbilang D(x, y) pada ℝ^ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal metrik Munkres yang menginduksi topologi produk (konvergensi titik demi titik) pada semua barisan real ℝ^ω.</p>
  <h4>Poin bahasan</h4><p>Rumus D(x, y) = sup_n [min(|xₙ − yₙ|, 1) / n]; peran pembobot 1/n.</p>
  <h4>Definisi &amp; notasi</h4><p>D(x, y) = sup_{n ≥ 1} (d*(xₙ, yₙ) / n) dengan d*(a, b) = min(|a − b|, 1) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bahwa D(x⁽ᵏ⁾, x) → 0 jika dan hanya jika untuk setiap indeks n tetap, x⁽ᵏ⁾ₙ → xₙ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk barisan basis eₙ (bernilai 1 di indeks ke-n dan 0 di selainnya): D(eₙ, 0) = 1/n → 0! Sebaliknya di metrik sup seragam d_∞, d_∞(eₙ, 0) = 1 (tidak konvergen). Latihan: Hitung nilai D(x, 0) untuk x = (2, 0, 3, 0, 0, …).</p>
  <h4>Batas Cakupan</h4><p>Contoh puncak metrik berbobot untuk ruang produk tak hingga.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju konstruksi topologi produk Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan n sehingga hasilnya kembali menjadi topologi seragam (bukan produk!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung jarak berbobot D(x, y) dan ρ(x, y) = Σ 2⁻ⁿ d*(xₙ, yₙ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan menghitung jarak berbobot D(x, y) dan ρ(x, y) = Σ 2⁻ⁿ d*(xₙ, yₙ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan dua metrik berbeda yang sama-sama menginduksi topologi produk pada ℝ^ω.</p>
  <h4>Poin bahasan</h4><p>Rumus deret geometris Σ 2⁻ⁿ d*(xₙ, yₙ); batas maksimum 1; kesetaraan topologis dengan D.</p>
  <h4>Definisi &amp; notasi</h4><p>Baik D(x, y) = sup d*(xₙ, yₙ)/n maupun ρ(x, y) = Σ 2⁻ⁿ d*(xₙ, yₙ) menghasilkan topologi produk yang persis sama pada ℝ^ω (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta ekor deret Σ_(n&gt;N) 2⁻ⁿ = 2⁻ᴺ untuk mengecilkan ekor tak hingga kurang dari ε/2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = (1, 1, 1, …) dan y = (0, 0, 0, …): D(x, y) = max(1/1, 1/2, …) = 1 dan ρ(x, y) = Σ 2⁻ⁿ = 1/2 + 1/4 + … = 1. Untuk e₃: D(e₃, 0) = 1/3 sedangkan ρ(e₃, 0) = 1/8. Latihan: Hitung D(e₄, 0) dan ρ(e₄, 0).</p>
  <h4>Batas Cakupan</h4><p>Contoh nyata dua metrik sangat berbeda namun ekuivalen topologis di dimensi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian contoh tak hingga sebelum tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pembobot 1/n dan 2⁻ⁿ menghasilkan topologi yang berbeda pada ℝ^ω.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas inklusi ruang bagian ℓ¹ ⊂ ℓ² ⊂ ℓ^∞ ⊂ ℝ^ω</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa batas inklusi ruang bagian ℓ¹ ⊂ ℓ² ⊂ ℓ^∞ ⊂ ℝ^ω.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sifat metrik hasil-batas saat membatasi D atau d_∞ ke himpunan bagian kecil.</p>
  <h4>Poin bahasan</h4><p>Hierarki ruang barisan; sifat non-identik metrik hasil-batas vs metrik alami ruang.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik alami ℓ¹ (d₁) berbeda topologinya dari metrik hasil-batas d_∞ maupun D yang diturunkan dari ℝ^ω (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat selalu contoh vₙ Bab 10.C dan eₙ Bab 10.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada barisan eₙ ∈ ℓ¹: d₁(eₙ, 0) = 1, d_∞(eₙ, 0) = 1, tetapi D(eₙ, 0) = 1/n → 0! Latihan: Mengapa himpunan ℓ¹ tidak tertutup di dalam (ℓ², d₂)?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum tabel ringkasan Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menegaskan perlunya selalu menyebut metrik mana yang sedang dipakai.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ruang bagian ℓ¹ otomatis memakai metrik d_∞ dari ruang induknya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel metrik dan topologinya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun tabel referensi ringkas yang memetakan berbagai pasangan metrik terhadap status kesetaraan kuat, lemah, atau tidak ekuivalen.</p>

  <details>
  <summary><h3>A. Merumuskan kolom ruang, pasangan metrik, dan status</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Merumuskan kolom ruang, pasangan metrik, dan status.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan struktur tabel acuan yang jelas agar mudah dipindai.</p>
  <h4>Poin bahasan</h4><p>Kolom inti: ruang X, metrik (d₁, d₂), status kesetaraan, dan konstanta/contoh penyangkal.</p>
  <h4>Definisi &amp; notasi</h4><p>Susun 4 kolom: Ruang | Pasangan Metrik | Status | Bukti/Konstanta (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun header tabel empat kolom baku: Ruang X, Pasangan Metrik (d₁, d₂), Status Kesetaraan, dan Saksi/Konstanta; syarat minimum setiap baris adalah memuat nilai konstanta pengapit (c, C) atau satu contoh pembeda konkret.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: ℝ² | (d₂, d_∞) | Ekuivalen Kuat | d_∞ ≤ d₂ ≤ √2·d_∞. Latihan: Rancang header baris untuk kasus ruang bagian terbatas [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menulis status &#x27;ekuivalen&#x27; saja tanpa membedakan kuat vs lemah.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan kolom kesetaraan dengan label tegas</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Menuliskan kolom kesetaraan dengan label tegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan tiga label baku: Ekuivalen Kuat, Ekuivalen Lemah (saja), dan Tidak Ekuivalen.</p>
  <h4>Poin bahasan</h4><p>Hierarki tiga kelas kesetaraan; larangan label ambigu.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan label &#x27;Ekuivalen Lemah (bukan kuat)&#x27; jika topologi sama tetapi konstanta bi-Lipschitz tak ada (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan algoritma dua tahap: (1) uji apakah τ(d₁) = τ(d₂); jika tidak, beri label Tidak Ekuivalen; (2) jika ya, periksa apakah sup d₁/d₂ < ∞ dan sup d₂/d₁ < ∞ untuk membedakan Ekuivalen Kuat dari Ekuivalen Lemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh label: (|x−y|, min(|x−y|, 1)) di ℝ → Ekuivalen Lemah (bukan kuat); (|x−y|, diskrit) di ℝ → Tidak Ekuivalen. Latihan: Berikan label tegas untuk pasangan (d₂, 5d₂) pada ℝ² dan (d₁, d_∞) pada C[0, 1].</p>
  <h4>Batas Cakupan</h4><p>Standar klasifikasi konsisten.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah baca di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melabeli metrik terbatas dan tak terbatas di ℝ sebagai ekuivalen kuat.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lima baris utama lintas dimensi</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian lima baris utama lintas dimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan lima pasangan representatif dari ℝ, ℝ², ℝⁿ, C[0, 1], dan ℝ^ω.</p>
  <h4>Poin bahasan</h4><p>Perbandingan lintas ruang; peralihan dari kuat → lemah → tidak ekuivalen.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi tiap baris terhadap konstanta atau contoh tandingan barisan (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiap baris tabel lintas dimensi dengan memasukkan dua titik uji atau satu barisan uji, menghitung rasio d₂(x, y)/d₁(x, y), dan mencatat batas bawah c serta batas atas C bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>1) ℝ: d vs 3d (Kuat); 2) ℝ: d vs d* (Lemah); 3) ℝ²: d₁ vs d₂ (Kuat, √2); 4) C[0,1]: d₁ vs d_∞ (Tidak ekuivalen, xⁿ); 5) ℝ^ω: D vs ρ (Lemah/Topologi Produk). Latihan: Tambahkan baris ke-6 untuk (ℝ, d) vs (ℝ, diskrit).</p>
  <h4>Batas Cakupan</h4><p>Tabel rujukan utama buku.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan konstanta √2 pada baris C[0, 1] (tidak berlaku!).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel memakai uji simetri dan transitivitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa hasil tabel memakai uji simetri dan transitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa bila d₁ ~ d₂ dan d₂ ~ d₃, maka baris (d₁, d₃) wajib sejalan.</p>
  <h4>Poin bahasan</h4><p>Sifat relasi ekuivalensi (refleksif, simetris, transitif) untuk kesetaraan kuat maupun lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan transitivitas untuk mengisi sel baru tanpa mengulang bukti dari nol (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sifat simetri dan transitivitas: jika c₁d₁ ≤ d₂ ≤ C₁d₁ dan c₂d₂ ≤ d₃ ≤ C₂d₂, kalikan konstanta pengapit menjadi c₁c₂d₁ ≤ d₃ ≤ C₁C₂d₁; untuk arah balik gunakan (1/C₁)d₂ ≤ d₁ ≤ (1/c₁)d₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena d_∞ ~ d₂ (kuat) dan d₂ ~ d₁ (kuat) di ℝ², langsung disimpulkan d_∞ ~ d₁ (kuat) dengan konstanta 1 dan 2. Latihan: Jika d_a ~ d_b (kuat) dan d_b ~ d_c (lemah), apa status pasti dari (d_a, d_c)?</p>
  <h4>Batas Cakupan</h4><p>Standar audit konsistensi tabel.</p>
  <h4>Keterkaitan</h4><p>Mencegah kontradiksi internal antar-baris.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan d₁ ekuivalen dengan d₂ tetapi menolak d₂ ekuivalen dengan d₁.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa dampak pembatasan ke ruang bagian pada tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa dampak pembatasan ke ruang bagian pada tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat baris mana yang dapat naik kelas dari &#x27;Lemah&#x27; menjadi &#x27;Kuat&#x27; saat dibatasi ke himpunan kompak/terbatas.</p>
  <h4>Poin bahasan</h4><p>Kenaikan kelas pada subruang kompak; contoh [0, 1] pada d vs d*.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek ulang semua baris berlabel &#x27;Lemah&#x27; bila ruang induk diganti himpunan terbatas (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat membatasi ruang ke subhimpunan terbatas/kompak A ⊂ X, hitung ulang inf d₂/d₁ dan sup d₂/d₁ pada pasangan titik berbeda di A untuk mengecek apakah status Lemah naik kelas menjadi Kuat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada X = ℝ, metrik d(x, y) = |x − y| dan d₃(x, y) = |x³ − y³| hanya Ekuivalen Lemah (rasio x² + xy + y² tak terbatas di ℝ), tetapi saat dibatasi ke A = [1, 2] naik kelas menjadi Ekuivalen Kuat dengan c = 3 dan C = 12. Latihan: Cek konstanta pengapit (c, C) untuk (d, d₃) pada selang [0,5; 1,5].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum bedah kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tabel Bab 11 dengan ruang bagian Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira status &#x27;Lemah&#x27; di ℝ tak mungkin berubah di subruang [0, 1].</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum metrik ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling sering saat menguji kesetaraan metrik dan ruang bagian beserta langkah perbaikannya.</p>

  <details>
  <summary><h3>A. Menganggap nilai jarak harus sama persis</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Menganggap nilai jarak harus sama persis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan salah kaprah bahwa d₁ ~ d₂ menuntut d₁(x, y) = d₂(x, y).</p>
  <h4>Poin bahasan</h4><p>Perbedaan nilai jarak vs kesamaan himpunan terbuka; contoh penskalaan 5·d.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan metrik hanya menuntut kesamaan keluarga himpunan terbuka τ(d₁) = τ(d₂), bukan kesamaan angka jarak (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan contoh sederhana d dan 2d: jarak selalu ganda, namun bola B_(2d)(x, 2r) persis sama dengan B_d(x, r).</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ², jarak (0,0) ke (1,1) adalah 1 (d_∞), √2 (d₂), dan 2 (d₁) — ketiga angkanya berbeda tetapi ketiga topologinya identik! Latihan: Koreksi klaim &#x27;d₁ ≠ d₂ maka ruang topologinya pasti berbeda&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan konseptual paling awal dalam Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kesetaraan topologis dengan isometri (jarak persis sama).</p>
  </details>

  <details>
  <summary><h3>B. Menyimpulkan kesetaraan dari satu himpunan uji saja</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Menyimpulkan kesetaraan dari satu himpunan uji saja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan risiko mengklaim τ(d₁) = τ(d₂) hanya karena satu bola terbuka kebetulan sama.</p>
  <h4>Poin bahasan</h4><p>Kuantor universal ∀x ∀ε; contoh tandingan metrik kantor pos di titik asal.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu himpunan terbuka yang sama hanya menguji kasus lokal; bukti wajib berlaku untuk SEMUA pusat x ∈ X dan SEMUA ε lebih dari 0 (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bola di titik asal (0, 0) vs titik x = (1, 0) ≠ (0, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Metrik kantor pos dan metrik Euclidean memiliki bola terbuka identik di pusat (0, 0), tetapi di titik (1, 0) bola kecil kantor pos hanya berupa titik tunggal {(1, 0)}! Latihan: Beri satu contoh lain dua metrik berbeda yang kebetulan ber-bola sama di satu titik.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan generalisasi terburu-buru.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.E dan Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek B_(d₁)(0, 1) = B_(d₂)(0, 1) lalu berhenti.</p>
  </details>

  <details>
  <summary><h3>C. Lupa memeriksa kedua arah inklusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Lupa memeriksa kedua arah inklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan kasus τ(d₁) ⊆ τ(d₂) benar tetapi τ(d₂) ⊆ τ(d₁) salah.</p>
  <h4>Poin bahasan</h4><p>Ketidaksamaan satu arah d₁ ≤ d₂; kasus metrik diskrit vs metrik baku; kasus C[0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Membuktikan τ(d₁) ⊆ τ(d₂) saja baru membuktikan d₂ lebih halus dari d₁, belum membuktikan kesetaraan (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa dua panah terpisah: arah (1) setiap terbuka d₁ terbuka di d₂, arah (2) setiap terbuka d₂ terbuka di d₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ, metrik baku d memenuhi τ(d) ⊆ τ(d_diskrit), namun arah sebaliknya gagal karena {0} terbuka di diskrit tetapi tidak di d! Latihan: Tunjukkan arah mana yang benar dan mana yang gagal antara (C[0, 1], d₁) dan (C[0, 1], d_∞).</p>
  <h4>Batas Cakupan</h4><p>Kesalahan bukti paling sering pada ujian topologi.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke strategi dua arah Bab 4.A.</p>
  <h4>Kesalahan umum</h4><p>Berhenti tepat setelah menemukan satu konstanta satu arah d₁ ≤ C·d₂.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki bukti kesetaraan yang cacat</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Cara memperbaiki bukti kesetaraan yang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit tiga langkah: cek kuantor (∀x, ε), cek kedua arah, dan cek ketergantungan konstanta.</p>
  <h4>Poin bahasan</h4><p>Urutan audit bukti; isolasi baris cacat; perbaikan contoh δ.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa apakah δ hanya bergantung pada (x, ε) yang diperbolehkan dan tidak bergantung pada titik y yang sedang diuji (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis ulang δ secara eksplisit lalu substitusikan kembali ke ketaksamaan tujuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bukti salah &#x27;pilih δ = d₁(x, y)/2&#x27;, δ bergantung pada y yang tak bebas (ilegal!). Perbaikan pada kasus bi-Lipschitz: pilih δ = c·ε yang bersih dari y. Latihan: Perbaiki bukti salah kesetaraan d dan 4d yang hanya menulis satu arah.</p>
  <h4>Batas Cakupan</h4><p>Panduan debugging bukti mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup celah error sebelum latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Mengganti seluruh bukti tanpa menandai letak kesalahan logis aslinya.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat kesalahan lupa membedakan kuat vs lemah pada barisan Cauchy</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat kesalahan lupa membedakan kuat vs lemah pada barisan Cauchy.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan bahwa barisan Cauchy bisa rusak saat mengganti metrik ke metrik ekuivalen lemah.</p>
  <h4>Poin bahasan</h4><p>Daftar periksa sifat metrik vs topologis; contoh d vs d_arctan.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa apakah soal menanyakan sifat topologis (kontinu, kompak) atau sifat metrik (Cauchy, lengkap) sebelum mengganti metrik (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tambahkan catatan &#x27;ekuivalen kuat&#x27; bila ingin mempertahankan sifat Cauchy.</p>
  <h4>Contoh &amp; latihan</h4><p>Barisan xₙ = n di ℝ tidak Cauchy di |x − y| tetapi berubah menjadi Cauchy di |arctan x − arctan y| meski topologinya identik! Latihan: Sebutkan 2 sifat yang aman dan 2 sifat yang rawan berubah di bawah kesetaraan lemah.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum latihan intensif Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menguatkan tabel Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan teorema kelengkapan (X, d₁) untuk menyimpulkan (X, d₂) lengkap hanya dari τ(d₁) = τ(d₂).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan kesetaraan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah membuktikan kesetaraan atau ketidaksetaraan metrik pada garis ℝ, bidang ℝ², dan soal campuran.</p>

  <details>
  <summary><h3>A. Soal metrik pada garis ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal metrik pada garis ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesetaraan |x − y| terhadap 7|x − y|, min(|x − y|, 2), dan |eˣ − eʸ|.</p>
  <h4>Poin bahasan</h4><p>Klasifikasi kuat vs lemah di ℝ; perhitungan δ eksplisit; uji fungsi monoton eˣ.</p>
  <h4>Definisi &amp; notasi</h4><p>Buktikan masing-masing memakai definisi bi-Lipschitz atau kriteria homeomorfisma (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ℝ, uji rasio |f(x) − f(y)|/|x − y| saat x, y → ∞ untuk menguji atau menolak ekuivalen kuat; untuk ekuivalen lemah, buktikan kontinuitas dua arah melalui invers f⁻¹ seperti ln x untuk eˣ.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil acuan: 7|x−y| ekuivalen kuat (c=C=7); min(|x−y|, 2) ekuivalen lemah (tak kuat); |eˣ − eʸ| ekuivalen lemah sebab eˣ homeomorfisma ℝ → (0, ∞)! Latihan: Buktikan tidak ada C sehingga |eˣ − eʸ| ≤ C|x − y| untuk semua x, y ∈ ℝ.</p>
  <h4>Batas Cakupan</h4><p>Rentang satu dimensi ℝ.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1, 2, dan 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira |eˣ − eʸ| tidak ekuivalen topologis karena eˣ tidak menyentuh 0 (yang penting eˣ bijektif kontinu dengan invers ln x kontinu pada citranya!).</p>
  </details>

  <details>
  <summary><h3>B. Soal metrik pada bidang ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal metrik pada bidang ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kesetaraan metrik berbobot d_w = 2|x₁ − x₂| + 3|y₁ − y₂| terhadap metrik Manhattan d₁.</p>
  <h4>Poin bahasan</h4><p>Konstanta pengapit bobot positif; penentuan c = min bobot dan C = max bobot.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan pertidaksamaan 2·d₁(p, q) ≤ d_w(p, q) ≤ 3·d₁(p, q) (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metrik berbobot d_w = a|x₁ − x₂| + b|y₁ − y₂| dengan a, b > 0, tetapkan konstanta pengapit c = min(a, b) dan C = max(a, b) sehingga c·d₁ ≤ d_w ≤ C·d₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 2 ≤ 2, 3 ≤ 3, langsung didapat c = 2 dan C = 3 sehingga d_w ekuivalen kuat dengan d₁ (dan otomatis dengan d₂ serta d_∞!). Latihan: Tentukan c dan C untuk d_w&#x27; = 0,5|x₁ − x₂| + 4|y₁ − y₂| terhadap d₁.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada variasi bobot positif di ℝ².</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Salah memilih c = 3 dan C = 2 terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran termasuk metrik diskrit dan kantor pos</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran termasuk metrik diskrit dan kantor pos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan metrik yang ekuivalen kuat, lemah, dan tidak ekuivalen dalam satu paket soal.</p>
  <h4>Poin bahasan</h4><p>Penyaringan cepat memakai singleton terbuka dan rasio jarak tak terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai dari cek singleton terbuka di titik x ≠ 0, lalu cek keterbatasan rasio (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan penyaringan tiga tahap: (1) periksa apakah singleton {x} terbuka di salah satu metrik; (2) jika tidak, cek keterbatasan rasio d₂/d₁; (3) uji inklusi bola B₁(x, δ) ⊆ B₂(x, ε) untuk kedua arah.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ²: (d₁, d_∞) → Kuat; (d₂, min(d₂, 1)) → Lemah; (d₂, diskrit) → Tidak ekuivalen; (d₂, kantor pos) → Tidak ekuivalen. Latihan: Tentukan status pasangan (d_diskrit, d_kantor pos) di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Latihan pengenalan pola cepat.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan seluruh kriteria Bab 1–4.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua metrik yang keduanya tidak ekuivalen dengan d₂ (diskrit dan kantor pos) otomatis saling ekuivalen.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci verifikasi dua arah</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan kunci verifikasi dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan rubrik pemeriksaan jawaban lengkap untuk soal A–C.</p>
  <h4>Poin bahasan</h4><p>Cek kelengkapan: dua arah inklusi, ketiadaan ketergantungan pada y, serta contoh tandingan konkret.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan setiap klaim &#x27;Tidak ekuivalen&#x27; menyertakan minimal satu himpunan terbuka pembeda (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar periksa tiga butir: (1) kedua arah inklusi bola terbuka tertulis eksplisit; (2) pilihan δ bebas dari titik y saat mengklaim kuat; (3) satu himpunan terbuka atau barisan pembeda diberikan saat menolak ekuivalen.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci (d_diskrit, d_kantor pos) di ℝ²: TIDAK ekuivalen karena {(0, 0)} terbuka di diskrit tetapi tidak terbuka di kantor pos! Latihan: Cek ulang apakah ada himpunan pembeda selain {(0, 0)}.</p>
  <h4>Batas Cakupan</h4><p>Rubrik evaluasi mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;tidak ekuivalen&#x27; tanpa menyebutkan himpunan pembedanya.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun metrik baru ekuivalen lemah dari d₂</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan menyusun metrik baru ekuivalen lemah dari d₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membentuk variasi metrik terbatas memakai fungsi logaritma ln(1 + d₂).</p>
  <h4>Poin bahasan</h4><p>Sifat subaditif ln(1 + a + b) ≤ ln(1 + a) + ln(1 + b); verifikasi kekontinuan dua arah di 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi ρ_log(x, y) = ln(1 + d₂(x, y)) selalu ekuivalen lemah dengan d₂ (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metrik teredam d_ln = ln(1 + d₂), pecah pertidaksamaan ln(1 + d₂) < ε menjadi d₂ < e^ε − 1 sehingga δ = e^ε − 1; untuk arah balik, dari d₂ < δ diperoleh ln(1 + d₂) < ln(1 + δ) sehingga cukup ambil δ = e^ε − 1 dan ε' = ln(1 + δ).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena ln(1 + t) kurang dari ε ⇔ t kurang dari e^ε − 1, bola B_(ρ_log)(x, ε) tepat sama dengan B₂(x, e^ε − 1)! Latihan: Tentukan jari-jari bola Euclidean yang sama dengan B_(ρ_log)(x, ln 3).</p>
  <h4>Batas Cakupan</h4><p>Pengayaan transformasi metrik monoton cekung.</p>
  <h4>Keterkaitan</h4><p>Sejajar dengan Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira ρ_log terbatas (faktanya ln(1 + t) tetap tak terbatas saat t → ∞, namun rasio ln(1+t)/t → 0 sehingga tetap tidak ekuivalen kuat!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa ruang bagian pada seluruh soal latihan A–B</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa ruang bagian pada seluruh soal latihan A–B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonfirmasi bahwa pembatasan seluruh pasangan metrik A–B ke cakram tertutup tetap menjaga statusnya.</p>
  <h4>Poin bahasan</h4><p>Penerapan teorema kestabilan ruang bagian; kemungkinan kenaikan kelas dari lemah ke kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa apakah himpunan bagian A terbatas sehingga rasio d₁/d₂ kembali terkendali (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk metrik yang diinduksi fungsi terdiferensial mulus f pada selang tutup [a, b], terapkan Teorema Nilai Rata-Rata |f(x) − f(y)| = |f'(ξ)|·|x − y| untuk memperoleh c = min_{[a,b]} |f'| dan C = max_{[a,b]} |f'|.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = [−2, 2] ⊂ ℝ, metrik |eˣ − eʸ| naik kelas menjadi ekuivalen kuat dengan |x − y| dengan c = e⁻² dan C = e² (turunan eˣ pada [−2, 2])! Latihan: Tentukan konstanta c dan C bagi |eˣ − eʸ| pada [0, 1].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 sebelum latihan ruang bagian Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teori nilai rata-rata dengan konstanta bi-Lipschitz.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan turunan e⁰ = 1 sebagai batas atas di [−2, 2] (seharusnya e²!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan ruang bagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penentuan bola terbuka, himpunan terbuka relatif, dan penutup relatif pada berbagai subruang garis dan bidang.</p>

  <details>
  <summary><h3>A. Soal subruang garis (selang setengah terbuka dan gabungan)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal subruang garis (selang setengah terbuka dan gabungan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung bola terbuka dan menentukan status terbuka/tertutup relatif pada A = [0, 1) ∪ (2, 3].</p>
  <h4>Poin bahasan</h4><p>Irisan selang terbuka dengan A; identifikasi himpunan clopen di A; perhitungan Cl_A.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis U = V ∩ A untuk membuktikan keterbukaan relatif di A (Munkres, 2000, Bab 2, §16).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk subruang garis A ⊂ ℝ, tuliskan bola relatif sebagai B_A(x, r) = (x − r, x + r) ∩ A, lalu periksa apakah titik ujung selang A ikut teriris atau terpotong.</p>
  <h4>Contoh &amp; latihan</h4><p>Di A = [0, 1) ∪ (2, 3]: komponen [0, 1) = (−1, 1,5) ∩ A terbuka, dan (2, 3] = (1,5; 4) ∩ A juga terbuka! Jadi keduanya clopen di A. Latihan: Tentukan B_A(0; 0,5) dan Cl_A((0, 0,5)).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada subruang satu dimensi tak terhubung.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira [0, 1) tertutup di ℝ hanya karena ia tertutup relatif di A.</p>
  </details>

  <details>
  <summary><h3>B. Soal subruang bidang (lingkaran, sumbu, dan persegi)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal subruang bidang (lingkaran, sumbu, dan persegi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan wujud bola terbuka hasil-batas pada sumbu-x dan kuadran pertama tertutup.</p>
  <h4>Poin bahasan</h4><p>Irisan cakram terbuka dengan sumbu dan kuadran; sifat tepi inklusi.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk A = {(x, y) : x ≥ 0, y ≥ 0}, hitung B₂(p, r) ∩ A pada titik sudut (0, 0) dan titik tepi (2, 0) (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk subruang bidang A ⊂ ℝ², bentuk bola penuh B₂(p, r) di ℝ² lalu iris dengan himpunan pertidaksamaan atau persamaan pembentuk A (seperti lingkaran, sumbu, atau persegi).</p>
  <h4>Contoh &amp; latihan</h4><p>B_A((0, 0), 1) berupa seperempat cakram memuat kedua segmen sumbu [0, 1); B_A((2, 0), 1) berupa setengah cakram memuat segmen (1, 3) pada sumbu-x. Latihan: Gambarkan dan nyatakan B_A((0, 0), 2) untuk A = {(x, y) : y ≥ x}.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi ruang bagian dua dimensi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi contoh lingkaran Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan titik tepi (0, 0) saat menulis seperempat cakram terbuka relatif.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran pada subruang bilangan rasional ℚ ⊂ ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran pada subruang bilangan rasional ℚ ⊂ ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati sifat keterbukaan, penutup, dan ketakterhubungan pada ℚ sebagai ruang bagian ℝ.</p>
  <h4>Poin bahasan</h4><p>Himpunan clopen di ℚ; selang berujung irasional; kepadatan ℚ di ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan (0, √2) ∩ ℚ sekaligus terbuka dan tertutup di ℚ karena (0, √2) ∩ ℚ = [0, √2] ∩ ℚ (sebab 0 sudah dikecualikan atau gunakan (−∞, √2) ∩ ℚ = (−∞, √2] ∩ ℚ) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada subruang rasional ℚ ⊂ ℝ, pilih dua bilangan irasional a < b yang mengapit x ∈ ℚ sehingga (a, b) ∩ ℚ = [a, b] ∩ ℚ menjadi himpunan sekaligus terbuka dan tertutup relatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena √2 ∉ ℚ, irisan (−∞, √2) ∩ ℚ tepat sama dengan (−∞, √2] ∩ ℚ, sehingga bersifat clopen di ℚ! Latihan: Tunjukkan bahwa {q ∈ ℚ : q² kurang dari 2} adalah himpunan clopen di ℚ.</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik ruang metrik terputus total.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat herediter Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selang terbuka di ℚ tidak mungkin sekaligus tertutup relatif di ℚ.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan cek balik definisi irisan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan dan cek balik definisi irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap saksi V pada U = V ∩ A benar-benar himpunan terbuka di ruang induk X.</p>
  <h4>Poin bahasan</h4><p>Cek keabsahan saksi V; verifikasi kesamaan himpunan dua arah U ⊆ V ∩ A dan V ∩ A ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan memakai himpunan tertutup atau setengah terbuka di X sebagai saksi keterbukaan V (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi saksi terbuka relatif U ⊆ A dengan dua syarat: (1) V merupakan himpunan terbuka di ruang induk X; (2) irisan V ∩ A tepat sama dengan U.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk U = [0, 0,5) di A = [0, 1): saksi sah adalah V = (−1, 0,5) (terbuka di ℝ), bukan V = [0, 0,5) (bukan terbuka di ℝ). Latihan: Sebutkan saksi terbuka V di ℝ² yang membuktikan [0, 1) × {0} terbuka di [0, 2) × {0}.</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 14.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menulis V = [0, 0,5) sebagai saksi terbuka di ℝ.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ketertutupan barisan limit pada ruang bagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa ketertutupan barisan limit pada ruang bagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah barisan konvergen di A tetap memiliki limit di dalam A.</p>
  <h4>Poin bahasan</h4><p>Hubungan limit subruang vs ruang induk; contoh barisan 1/n di A = (0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika xₙ ∈ A dan xₙ → x di X, maka xₙ konvergen di (A, d_A) jika dan hanya jika x ∈ A (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil barisan Cauchy (x_n) di A, hitung limitnya L = lim_{n→∞} x_n di ruang induk X, lalu periksa apakah L ∈ A untuk menentukan ketertutupan dan kelengkapan ruang bagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A = (0, 1], barisan 1/n tidak konvergen di A karena limitnya 0 berada di luar A; sebaliknya pada A = [0, 1], 1/n konvergen ke 0 ∈ A. Latihan: Cek kekonvergenan xₙ = (1 + 1/n) di A = (1, 2].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum soal cerita pemilihan metrik kota Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali sifat kelengkapan Bab 5.E.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;limit xₙ = 0 di (0, 1]&#x27; meski 0 tidak ada di dalam ruang tersebut.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pemilihan ukuran jarak kota</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan perbandingan metrik d₁ (Manhattan), d₂ (Euclidean), dan d_∞ (Chebyshev) pada pemodelan jarak jalan raya, penerbangan, dan pergerakan derek/catur.</p>

  <details>
  <summary><h3>A. Membaca data grid kota dan rute fisik</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca data grid kota dan rute fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi dua lokasi (blok A ke blok B) menjadi koordinat kartesius (x, y).</p>
  <h4>Poin bahasan</h4><p>Jarak tempuh kendaraan grid vs garis lurus udara vs gerak diagonal bebas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih metrik sesuai kendala gerak: d₁ untuk jalan siku-siku, d₂ untuk udara/drone, d_∞ untuk gerak diagonal+lurus berkecepatan sama (seperti raja catur atau derek gantry) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih koordinat Δx = |x₁ − x₂| dan Δy = |y₁ − y₂| dari data grid kota, lalu petakan ke d₁ (gerak ortogonal), d₂ (garis lurus), atau d_∞ (gerak diagonal bebas).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari depot (2, 1) ke gudang (7, 13) (Δx = 5, Δy = 12): d_∞ = 12 langkah, d₂ = 13 unit, d₁ = 17 blok! Latihan: Tentukan metrik paling tepat untuk masing-masing kurir motor, drone paket, dan kepala printer 2-sumbu.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesesuaian model fisik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 3.A ke konteks nyata.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus Pythagoras d₂ untuk memperkirakan jarak taksi di kota berpola grid ketat.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan efisiensi rute ketiga metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Membandingkan efisiensi rute ketiga metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rasio kelebihan jarak jalan kota d₁ terhadap garis lurus d₂.</p>
  <h4>Poin bahasan</h4><p>Rasio d₁ / d₂ berada di rentang [1, √2]; kasus terburuk diagonal 45° (+41,4%).</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung persentase selisih ((d₁ − d₂) / d₂) × 100% untuk menilai biaya tambahan akibat belokan siku-siku (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap pasangan titik rute, hitung rasio efisiensi d₁/d₂ serta persentase selisih ((d₁ − d₂)/d₂) × 100% guna membandingkan jalur jalan raya terhadap garis lurus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perjalanan (Δx = 5, Δy = 12): selisihnya (17 − 13)/13 = 30,8%; pada diagonal murni (Δx = 10, Δy = 10): d₁ = 20 vs d₂ = 14,14 (+41,4% maksimal!). Latihan: Hitung persentase kelebihan d₁ terhadap d₂ untuk rute (Δx = 6, Δy = 8).</p>
  <h4>Batas Cakupan</h4><p>Analisis kuantitatif langsung dari ketaksamaan Bab 3.C.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan makna nyata konstanta √2.</p>
  <h4>Kesalahan umum</h4><p>Mengira rute grid selalu 2 kali lebih panjang daripada garis lurus.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kesetaraan topologis meski biaya rute berbeda</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan kesetaraan topologis meski biaya rute berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa konsep &#x27;titik semakin dekat ke target&#x27; tetap identik di ketiga ukuran jarak.</p>
  <h4>Poin bahasan</h4><p>Perbedaan angka biaya vs kesamaan kekonvergenan; peran kesetaraan kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena d_∞ ≤ d₂ ≤ d₁ ≤ 2d_∞, kurir yang mendekati gudang dalam d₁ pasti juga mendekat dalam d₂ dan d_∞ (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila jarak d₁ berkurang menjadi kurang dari 0,1 blok, maka d₂ otomatis juga kurang dari 0,1 unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Tiga tim memakai metrik berbeda tetap sepakat 100% tentang apakah suatu titik lokasi berada &#x27;dalam radius kedekatan&#x27; konvergen menuju gudang. Latihan: Jika sensor drone mendeteksi d₂ kurang dari 50 m, berapa jarak d₁ maksimum yang mungkin ditempuh taksi?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan teori abstrak ke intuisi operasional.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara praktis mengapa kesetaraan kuat penting.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model taksi salah topologi karena angka jaraknya lebih besar.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kewajaran hasil jarak terhadap batas fisik</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Memeriksa kewajaran hasil jarak terhadap batas fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jarak rute taksi selalu ≥ garis lurus dan ≤ √2 × garis lurus.</p>
  <h4>Poin bahasan</h4><p>Audit kewajaran memakai rantai d_∞ ≤ d₂ ≤ d₁ ≤ √2·d₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Tolak laporan jarak bila d₁ kurang dari d₂ atau d₁ lebih dari √2·d₂ pada sistem grid murni tanpa hambatan (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kewajaran hasil jarak terhadap ketaksamaan batas fisik pada ℝ²: pastikan d_∞ ≤ d₂ ≤ d₁ dan 1 ≤ d₁/d₂ ≤ √2 ≈ 1,414 untuk semua pasangan titik berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika laporan menyebut jarak udara 10 km tetapi jarak grid murni 18 km (rasio 1,8 lebih dari 1,414), pasti ada salah baca peta atau adanya sungai/jalan satu arah. Latihan: Cek kewajaran klaim d₂ = 10 km, d₁ = 9 km.</p>
  <h4>Batas Cakupan</h4><p>Prosedur cek cepat pemodelan.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan budaya verifikasi numerik.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka rute grid lebih pendek dari garis lurus udara.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat keputusan pemilihan metrik dalam ringkasan singkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat keputusan pemilihan metrik dalam ringkasan singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum model terpilih, koordinat, nilai ketiga jarak, dan alasan teknis dalam satu kalimat.</p>
  <h4>Poin bahasan</h4><p>Catatan keputusan menyebut kendala gerak nyata dan rasio d₁/d₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Format: &#x27;Metrik ... dipilih karena ... dengan jarak ... (pembanding ...).&#x27; (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun ringkasan empat komponen: skenario pergerakan fisik → metrik yang dipilih → nilai jarak terhitung → perbandingan relatif terhadap metrik Euclidean d₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: &#x27;Untuk pengiriman grid dari (2,1) ke (7,13), metrik d₁ memberi 17 blok (+30,8% dari d₂ = 13 unit).&#x27; Latihan: Tulis ringkasan serupa untuk lengan robot dua motor independen.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum menaksir jarak hasil-batas Bab 16.</p>
  <h4>Keterkaitan</h4><p>Keterampilan komunikasi terapan.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencantumkan satu angka jarak tanpa satuan atau nama metrik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir jarak hasil-batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat jarak titik ke himpunan, diameter ruang bagian, dan perbandingan jarak lurus vs jarak tempuh di dalam subruang.</p>

  <details>
  <summary><h3>A. Menaksir jarak titik ke subruang A memakai batas atas dan bawah</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Menaksir jarak titik ke subruang A memakai batas atas dan bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurung d(x, A) di antara dua angka mudah tanpa menghitung kalkulus optimasi.</p>
  <h4>Poin bahasan</h4><p>Prinsip d(x, A) ≤ d(x, a) untuk sembarang a ∈ A; batas bawah memakai bola kosong di sekitar x.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilih satu titik a ∈ A untuk batas atas; cari r terbesar sehingga B(x, r) ∩ A = ∅ untuk batas bawah (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksir jarak d(x, A) dari dua sisi: pilih satu titik uji a ∈ A untuk batas atas d(x, A) ≤ d(x, a), dan cari r > 0 dengan B(x, r) ∩ A = ∅ untuk batas bawah d(x, A) ≥ r.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = (0, 0) dan garis A: x + y = 2: titik (1, 1) ∈ A memberi batas atas d ≤ √2 ≈ 1,414; cek tegak lurus ternyata tepat d = √2! Latihan: Taksir lalu hitung eksak jarak (0, 0) ke garis x + y = 6.</p>
  <h4>Batas Cakupan</h4><p>Estimasi geometris langsung tanpa turunan.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan konsep d(x, A) Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira d(x, a) untuk satu titik sembarang sudah sama dengan nilai infimum.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran diameter subruang lewat kotak pembungkus</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran diameter subruang lewat kotak pembungkus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir batas atas diam(A) menggunakan ukuran persegi/kubus pembungkus [a, b] × [c, d].</p>
  <h4>Poin bahasan</h4><p>Inklusi A ⊆ R ⇒ diam(A) ≤ diam(R); rumus diagonal kotak √((b−a)² + (d−c)²).</p>
  <h4>Definisi &amp; notasi</h4><p>Kurung himpunan A ke dalam kotak pembungkus terkecil lalu hitung diagonalnya (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan nilai ekstrem min x, max x, min y, dan max y dari A guna membentuk kotak pembungkus [a, b] × [c, d], lalu hitung panjang diagonalnya √((b − a)² + (d − c)²) sebagai batas atas diameter.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu daerah A termuat di [1, 4] × [2, 6] (lebar 3, tinggi 4), maka dijamin diam₂(A) ≤ √(9 + 16) = 5! Latihan: Tentukan batas atas diam₂ dan diam₁ bagi himpunan A ⊆ [−1, 2] × [0, 4].</p>
  <h4>Batas Cakupan</h4><p>Cara sangat cepat membuktikan suatu subruang terbatas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap diam(A) tepat sama dengan diagonal kotak meski sudut kotak kosong.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan perbedaan jarak hasil-batas vs jarak dalam kurva</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menyimpulkan perbedaan jarak hasil-batas vs jarak dalam kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan panjang tali busur (d_A hasil-batas) terhadap panjang busur melingkar pada lingkaran satuan S¹.</p>
  <h4>Poin bahasan</h4><p>Perbandingan d_tali = 2·sin(θ/2) vs d_busur = θ; rasio mendekati 1 saat θ kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada S¹, jarak hasil-batas Euclidean selalu ≤ jarak busur; untuk sudut θ = π (berseberangan), d_tali = 2 sedangkan d_busur = π ≈ 3,14 (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio d_tali / d_busur untuk θ = π/2: √2 / (π/2) ≈ 0,900 (selisih ~10%).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk dua titik berdekatan θ = 0,2 rad: d_busur = 0,200 dan d_tali = 2·sin(0,1) ≈ 0,1997 (hampir identik!). Latihan: Bandingkan jarak tali dan jarak busur untuk dua titik berjarak sudut 180° pada lingkaran berjari-jari 5.</p>
  <h4>Batas Cakupan</h4><p>Pembedaan penting antara metrik terinduksi dan metrik intrinsik.</p>
  <h4>Keterkaitan</h4><p>Menjawab kebingungan umum dari Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kedua metrik S¹ tersebut tidak ekuivalen topologis (faktanya ekuivalen kuat dengan c = 2/π dan C = 1!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat ketaksamaan Lipschitz |d(x, A) − d(y, A)| ≤ d(x, y)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat ketaksamaan Lipschitz |d(x, A) − d(y, A)| ≤ d(x, y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa fungsi jarak ke himpunan f(x) = d(x, A) selalu kontinu seragam.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan 1-Lipschitz; bukti segitiga satu baris; jaminan kekontinuan otomatis.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap x, y ∈ X dan a ∈ A: d(x, A) ≤ d(x, a) ≤ d(x, y) + d(y, a); ambil infimum atas a menghasilkan d(x, A) − d(y, A) ≤ d(x, y) (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tukar peran x dan y untuk memperoleh nilai mutlak |d(x, A) − d(y, A)| ≤ d(x, y).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak titik x ke taman adalah 120 m dan y berjarak 30 m dari x, maka jarak y ke taman pasti berada di rentang [90 m, 150 m]! Latihan: Tentukan rentang jarak yang mungkin bagi y jika d(x, A) = 50 dan d(x, y) = 12.</p>
  <h4>Batas Cakupan</h4><p>Salah satu sifat paling sering dipakai pada analisis metrik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti keterpisahan tertutup pada Buku 06–15.</p>
  <h4>Kesalahan umum</h4><p>Mengira fungsi jarak ke himpunan tidak bisa kontinu di titik batas A.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan taksiran jarak di ruang bagian berlubang</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan membandingkan taksiran jarak di ruang bagian berlubang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi jarak antara (−1, 0) dan (1, 0) di subruang ℝ² \ B₂(0, 1).</p>
  <h4>Poin bahasan</h4><p>Jarak hasil-batas tetap 2; jarak jalur menghindari lubang menjadi π ≈ 3,14.</p>
  <h4>Definisi &amp; notasi</h4><p>Ingat bahwa metrik hasil-batas d_A selalu &#x27;menembus&#x27; lurus ruang induk X tanpa memutar menghindari lubang (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak hasil-batas Euclidean d_A(x, y) = ‖x − y‖ langsung di ℝ², lalu hitung panjang jalur terpendek γ di dalam A yang memutari batas lubang B₂(0, 1) sebagai pembanding fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada A = ℝ² \ B₂(0, 1), jarak hasil-batas dari (−1, 0) ke (1, 0) adalah d_A = 2, sedangkan panjang jalur terpendek di dalam A mengelilingi tepi lubang bernilai π ≈ 3,14. Latihan: Hitung jarak hasil-batas Euclidean d_A antara (−2, 0) dan (2, 0) pada A = ℝ² \ B₂(0, 1), lalu bandingkan dengan panjang jalur terpendek di dalam A.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan konsep ruang bagian secara tajam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan metrik hasil-batas dengan panjang kurva terpendek.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran rasio diameter terhadap jari-jari bola terkecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa kewajaran rasio diameter terhadap jari-jari bola terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan diam(A) ≤ 2·R bila A termuat di dalam bola berjari-jari R.</p>
  <h4>Poin bahasan</h4><p>Ketaksamaan segitiga d(x, y) ≤ d(x, c) + d(c, y) ≤ R + R = 2R.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan batas 2R sebagai cek cepat anti salah hitung (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pusat c dan jari-jari R terkecil sehingga A ⊆ B̄(c, R), lalu verifikasi batas diam(A) ≤ 2R memakai ketaksamaan segitiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila semua titik A berjarak ≤ 3 dari pusat, diameter A tak mungkin melebihi 6! Latihan: Cek kewajaran klaim &#x27;A termuat di B(0, 4) dan diam(A) = 9&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum pemodelan jarak Bab 17.</p>
  <h4>Keterkaitan</h4><p>Disiplin cek kewajaran kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 2 sehingga mengira diam(A) ≤ R.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Metrik dan pemodelan jarak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemilihan metrik yang sesuai di berbagai bidang terapan: klastering data, penyuntingan teks (Hamming), dan pemetaan graf.</p>

  <details>
  <summary><h3>A. Metrik Hamming pada string biner berpanjang sama</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Metrik Hamming pada string biner berpanjang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal contoh metrik non-Euclidean untuk mengukur banyak posisi bit yang berbeda.</p>
  <h4>Poin bahasan</h4><p>Definisi jarak Hamming d_H(u, v); verifikasi tiga aksioma metrik; sifat diskrit ruang berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk u, v ∈ {0, 1}ⁿ, d_H(u, v) = banyak indeks i sehingga uᵢ ≠ vᵢ (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan posisi demi posisi dari kiri ke kanan lalu hitung yang tidak cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara u = 10110 dan v = 10011, posisi berbeda adalah indeks 3 dan 5 sehingga d_H(u, v) = 2! Latihan: Hitung d_H(010110, 110010).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan bahwa konsep metrik melampaui ruang geometris ℝⁿ.</p>
  <h4>Keterkaitan</h4><p>Perluasan pemodelan jarak sesudah Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak Hamming hanya berlaku pada string panjang 2 atau 3.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bahwa semua metrik pada himpunan berhingga ekuivalen</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa bahwa semua metrik pada himpunan berhingga ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat luar biasa: seluruh metrik apa pun pada himpunan berhingga X menghasilkan topologi diskrit yang identik!</p>
  <h4>Poin bahasan</h4><p>Penentuan jarak minimum m = min d(x, y) untuk x ≠ y; bola kecil B(x, m/2) = {x}.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena X berhingga, nilai minimum m lebih dari 0 selalu ada sehingga setiap {x} terbuka pada setiap metrik (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil m = min {d(x, y) : x, y ∈ X, x ≠ y}; maka B(x, m) = {x}.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {0, 1}ⁿ, baik jarak Hamming maupun jarak Euclidean sama-sama menginduksi topologi diskrit! Latihan: Jelaskan mengapa argumen &#x27;ambil nilai minimum m lebih dari 0&#x27; gagal pada himpunan tak berhingga seperti ℝ.</p>
  <h4>Batas Cakupan</h4><p>Teorema ringkas dan kuat untuk ruang diskrit berhingga.</p>
  <h4>Keterkaitan</h4><p>Kontras menarik terhadap dimensi tak hingga Bab 9–10.</p>
  <h4>Kesalahan umum</h4><p>Mencari dua metrik tak ekuivalen pada himpunan beranggotakan 5 titik (mustahil!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kriteria memilih d₁ vs d₂ vs d_∞ pada data numerik</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan kriteria memilih d₁ vs d₂ vs d_∞ pada data numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kepekaan ketiga metrik terhadap satu fitur yang melenceng jauh (pencilan).</p>
  <h4>Poin bahasan</h4><p>Pengaruh kuadrat di d₂; pengaruh dominan maksimum di d_∞; kestabilan linear di d₁.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk Δ = (0, 0, 10): d₁ = d₂ = d_∞ = 10; untuk Δ = (1, 1, 1, 1): d_∞ = 1, d₂ = 2, d₁ = 4 (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih d_∞ jika hanya penyimpangan terbesar yang menentukan; pilih d₁ jika galat tiap sumbu dijumlahkan independen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sensor keselamatan 3 parameter, batas &#x27;tiada satu pun parameter menyimpang lebih dari τ&#x27; tepat berupa bola d_∞(target, τ)! Latihan: Metrik mana paling tepat untuk syarat &#x27;total kesalahan semua tes ≤ 5&#x27;?</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan geometri bola Bab 3.B ke keputusan praktis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kajian kasus perbandingan tiga metrik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Selalu memakai d₂ tanpa memeriksa makna fisik kombinasi koordinat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat peran metrik terhadap kekontinuan fungsi pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat peran metrik terhadap kekontinuan fungsi pemodelan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa jika model kontinu pada d₂, ia otomatis kontinu pada setiap metrik yang ekuivalen dengan d₂.</p>
  <h4>Poin bahasan</h4><p>Invariansi kekontinuan di bawah kesetaraan topologis; perbedaan dengan kontinuitas seragam.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekontinuan f: (X, d₁) → Y tetap berlaku bila d₁ diganti d₂ yang ekuivalen lemah; kontinuitas seragam menuntut kesetaraan kuat (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi jenis klaim: kontinu titik demi titik vs kontinu seragam.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ², fungsi f(x, y) = x² + y² kontinu terhadap d₁, d₂, maupun d_∞ sekaligus! Latihan: Mengapa fungsi f: (X, d) → ℝ tetap kontinu jika d diganti min(d, 1)?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi konsep kesetaraan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum kajian kasus penutup Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan sifat Lipschitz tetap lestari saat mengganti metrik ke metrik ekuivalen lemah.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa persiapan kajian kasus Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa persiapan kajian kasus Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penguasaan tiga rumus d₁, d₂, d_∞, inklusi bola, dan konstanta bi-Lipschitz di ℝ².</p>
  <h4>Poin bahasan</h4><p>Tinjauan cepat pasangan (0, 0) dan (3, 4); cek urutan d_∞ ≤ d₂ ≤ d₁ ≤ √2·d₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Siapkan ketiga bola satuan dan ketiga konstanta pengapit untuk laporan terpadu (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi nilai d_∞, d₂, dan d₁ pada vektor uji (5, 12), lalu substitusikan ketiga angka tersebut ke rantai ketaksamaan d_∞ ≤ d₂ ≤ d₁ ≤ √2·d₂ dan d₁ ≤ 2·d_∞.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada vektor (5, 12), nilai d_∞ = 12, d₂ = 13, dan d₁ = 17 memenuhi 12 ≤ 13 ≤ 17 ≤ 13√2 ≈ 18,38 dan 17 ≤ 2·12 = 24. Latihan: Verifikasi keempat ketaksamaan tersebut untuk vektor (6, 8).</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menulis konstanta d₁ ≤ 2·d₂ di ℝ² (konstanta tajamnya √2, bukan 2!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus tiga metrik pada bidang yang sama</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membandingkan secara utuh metrik d₁ (Manhattan), d₂ (Euclidean), dan d_∞ (maksimum) pada bidang ℝ²: jarak, bola, konstanta kuat, serta kesetaraan topologisnya.</p>

  <details>
  <summary><h3>A. Membaca data pasangan uji dan ketiga rumus pada ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data pasangan uji dan ketiga rumus pada ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan tiga pasangan titik uji wakil sumbu, diagonal 45°, dan segitiga 3–4–5.</p>
  <h4>Poin bahasan</h4><p>Data uji: A=(0,0) ke B=(4,0); A ke C=(3,3); A ke D=(3,4); cakupan seluruh kasus ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung ketiga metrik untuk ketiga pasangan tersebut agar rentang rasio terpetakan jelas (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung Δx dan Δy untuk ketiga pasangan uji (4, 0), (3, 3), dan (3, 4) terhadap titik asal (0, 0), lalu susun tabel evaluasi d_∞, d₂, dan d₁.</p>
  <h4>Contoh &amp; latihan</h4><p>A–B (sumbu): (4, 4, 4); A–C (diagonal): d_∞=3, d₂=3√2≈4,243, d₁=6; A–D (3-4-5): d_∞=4, d₂=5, d₁=7. Latihan: Tambahkan titik uji E = (1, 1) ke dalam daftar.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup tetap ℝ².</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir Bab 3, 4, dan 15.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji titik di sumbu sehingga semua metrik tampak bernilai sama.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan ketaksamaan pengapit dan bola bersarang</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Membandingkan ketaksamaan pengapit dan bola bersarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun enam ketaksamaan pengapit antar-tiga pasangan metrik beserta bukti inklusi bola.</p>
  <h4>Poin bahasan</h4><p>Pasangan (d_∞, d₂), (d₂, d₁), dan (d_∞, d₁); arah inklusi bola satuan terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>d_∞ ≤ d₂ ≤ √2·d_∞; d₂ ≤ d₁ ≤ √2·d₂; d_∞ ≤ d₁ ≤ 2·d_∞ (Sutherland, 2009, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Balik arah ketaksamaan d_∞ ≤ d₂ ≤ d₁ ≤ 2d_∞ untuk menulis rantai inklusi bola terbuka berpusat di (0, 0): B₁(0, r) ⊆ B₂(0, r) ⊆ B_∞(0, r) ⊆ B₁(0, 2r).</p>
  <h4>Contoh &amp; latihan</h4><p>Inklusi bola satuan di (0, 0): B_∞(0, 1/2) ⊆ B₁(0, 1) ⊆ B₂(0, 1) ⊆ B_∞(0, 1). Latihan: Verifikasi titik (0,4; 0,4) berada di keempat bola tersebut.</p>
  <h4>Batas Cakupan</h4><p>Seluruh 6 batas pengapit terverifikasi tajam pada titik sumbu dan diagonal.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan Bab 2, 3, dan 4.</p>
  <h4>Kesalahan umum</h4><p>Salah membalik arah inklusi bola.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kesetaraan kuat dan pelestarian sifat</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan kesetaraan kuat dan pelestarian sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menarik kesimpulan bahwa ketiga metrik ekuivalen kuat sehingga berbagi topologi, kekonvergenan, barisan Cauchy, dan kelengkapan.</p>
  <h4>Poin bahasan</h4><p>Kesamaan τ(d₁) = τ(d₂) = τ(d_∞); kesamaan himpunan terbuka/tutup; kesamaan kelengkapan ℝ².</p>
  <h4>Definisi &amp; notasi</h4><p>Karena ketiganya ekuivalen kuat pada ℝ², seluruh sifat topologis dan metrik seragam identik (Willard, 2004, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan teorema kesetaraan kuat (c·d_i ≤ d_j ≤ C·d_i) untuk menarik kesimpulan langsung atas kesamaan topologi τ, kesamaan barisan Cauchy, dan kelengkapan ruang ℝ².</p>
  <h4>Contoh &amp; latihan</h4><p>Satu himpunan U ⊆ ℝ² terbuka di salah satu metrik maka otomatis terbuka di dua metrik lainnya; ℝ² tetap lengkap di ketiganya. Latihan: Jelaskan apakah kesimpulan yang sama berlaku pada ℝ¹⁰⁰.</p>
  <h4>Batas Cakupan</h4><p>Sintesis penuh Buku 05.</p>
  <h4>Keterkaitan</h4><p>Menutup benang merah kesetaraan kuat vs lemah.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan ketiga metrik memiliki panjang kurva dan sudut yang sama (isometrik).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan perbandingan akhir satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan perbandingan akhir satu tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas definisi, bentuk bola satuan, jarak (3, 4), diameter B_∞(0,1), dan status kesetaraan dalam satu tabel ringkas.</p>
  <h4>Poin bahasan</h4><p>Kolom laporan: Metrik | Rumus | Bola Satuan | d((0,0),(3,4)) | Konstanta vs d₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan setiap angka di tabel terverifikasi konsisten (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi empat kolom tabel perbandingan akhir untuk d₁, d₂, dan d_∞: rumus eksplisit, geometri bola satuan, nilai uji pada (3, 4), dan interval konstanta pengapit terhadap d₂.</p>
  <h4>Contoh &amp; latihan</h4><p>d_∞: max | persegi | 4 | [1/√2, 1] · d₂; d₂: √(Δx²+Δy²) | cakram | 5 | 1; d₁: |Δx|+|Δy| | belah ketupat | 7 | [1, √2]. Latihan: Tambahkan kolom &#x27;Status Kelengkapan ℝ²&#x27; pada tabel tersebut.</p>
  <h4>Batas Cakupan</h4><p>Keluaran rujukan akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menutup dokumentasi kajian kasus Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Menulis konstanta d_∞ terhadap d₂ sebagai [1, √2] atau [1/2, 1] alih-alih batas tajam [1/√2, 1] (atau menulis konstanta d₁ terhadap d₂ sebagai [1, 2] alih-alih batas tajam [1, √2]).</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 06</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi akhir dan jembatan ke Buku 06.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan audit kualitas Buku 05 dan membuka jalan menuju abstraksi ruang topologi umum di Buku 06.</p>
  <h4>Poin bahasan</h4><p>Pergeseran dari metrik ke aksioma himpunan terbuka murni; kesiapan memahami basis dan subbasis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan tiga butir terverifikasi: (1) seluruh metrik lolos aksioma, (2) konstanta kuat teruji tajam, (3) batas ruang tak hingga jelas (Munkres, 2000, Bab 2, §12 &amp; §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan daftar periksa tiga butir penutup: (1) validitas aksioma metrik; (2) ketajaman konstanta kuat pada ℝ²; (3) catatan bahwa kesetaraan kuat gagal di dimensi tak hingga sebagai jembatan ke Buku 06.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga butir terverifikasi tepat. Buku 05 menutup rumpun Ruang Metrik dan estafet berlanjut ke Buku 06 (Ruang Topologi: Definisi, Basis, dan Subbasis). Latihan: Sebutkan satu sifat ruang metrik yang tidak lagi otomatis tersedia pada ruang topologi umum.</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 05; aksioma topologi abstrak dibahas di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 05 (rumpun 01 Ruang Metrik) menuju Buku 06 (rumpun 02).</p>
  <h4>Kesalahan umum</h4><p>Membawa anggapan bahwa setiap ruang topologi pasti berasal dari suatu metrik.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Armstrong, M. A. (1983). <em>Basic Topology</em>. Springer.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
<li>Steen, L. A., &amp; Seebach, J. A. (1995). <em>Counterexamples in Topology</em>. Dover Publications.</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (Ed. 2). Oxford University Press.</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications.</li>
</ul>
