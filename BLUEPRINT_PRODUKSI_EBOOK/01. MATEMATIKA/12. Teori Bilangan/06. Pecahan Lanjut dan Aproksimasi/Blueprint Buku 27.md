<h1>Pecahan Lanjut Periodik dan Karakter Bilangan Kuadrat</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> pecahan lanjut murni-periode, karakter keperiodikan bilangan kuadrat, serta dualitas kuadrat-pecahan lanjut; penyelesaian persamaan Pell menjadi milik Buku 28, konvergen serta aproksimasi dasarnya menjadi milik Buku 24-26, bilangan kuadrat kompleksnya menjadi milik Buku 29.</p>

<details>
<summary><h2>Bab 1: Gagasan pecahan lanjut periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pecahan lanjut tak berhingga yang suku-sukunya berulang secara periodik sebagai penanda bilangan irasional kuadratik.</p>

  <details>
  <summary><h3>A. Pola berulang pada suku pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Pola berulang pada suku pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna notasi pecahan lanjut periodik [a₀; a₁, …, aₖ, (b₁, …, bₚ)].</p>
  <h4>Poin bahasan</h4><p>Menjelaskan makna notasi pecahan lanjut periodik [a₀; a₁, …, aₖ, (b₁, …, bₚ)]; Tulis blok berulang di dalam tanda kurung atau diberi garis atas; p disebut panjang periode minimum; waspadai: Mengira pecahan lanjut berulang menandakan bilangan rasional (justru rasional memiliki pecahan lanjut berhingga).</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut sederhana disebut akhirnya periodik (eventually periodic) bila setelah sejumlah suku awal, suatu blok berpanjang p ≥ 1 berulang tanpa henti (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis blok berulang di dalam tanda kurung atau diberi garis atas; p disebut panjang periode minimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Notasi [1; (2)] menyatakan 1 + 1/(2 + 1/(2 + …)) yang bernilai √2, dengan suku awal a₀ = 1 dan periode (2) berpanjang p = 1. Latihan: Tuliskan tiga suku pertama setelah a₀ dari pecahan lanjut [2; (1, 3)].</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pecahan lanjut sederhana (semua pembilang bernilai 1).</p>
  <h4>Keterkaitan</h4><p>Pembuka seluruh kajian Buku 27 sebelum membahas bentuk umum akar kuadrat di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira pecahan lanjut berulang menandakan bilangan rasional (justru rasional memiliki pecahan lanjut berhingga).</p>
  </details>

  <details>
  <summary><h3>B. Membedakan pecahan lanjut berhingga vs periodik</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Membedakan pecahan lanjut berhingga vs periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan bilangan rasional (ekspansi berhingga) dari irasional kuadratik (ekspansi periodik).</p>
  <h4>Poin bahasan</h4><p>Memisahkan bilangan rasional (ekspansi berhingga) dari irasional kuadratik (ekspansi periodik); Periksa apakah sisa algoritma Euclidean bernilai 0 (rasional) atau muncul pasangan (mᵢ, dᵢ) yang pernah muncul sebelumnya (periodik); waspadai: Menyamakan ekspansi desimal berulang (rasional) dengan pecahan lanjut berulang (irasional kuadratik).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan real α rasional jika dan hanya jika ekspansi pecahan lanjutnya berhenti; ia irasional kuadratik jika dan hanya jika akhirnya periodik (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah sisa algoritma Euclidean bernilai 0 (rasional) atau muncul pasangan (mᵢ, dᵢ) yang pernah muncul sebelumnya (periodik).</p>
  <h4>Contoh &amp; latihan</h4><p>Pecahan 19/7 = [2; 1, 2, 2] berhenti karena rasional, sedangkan √3 = [1; (1, 2)] terus berulang tak berhingga. Latihan: Ekspansikan 13/5 sebagai pecahan lanjut berhingga dan cek panjangnya.</p>
  <h4>Batas Cakupan</h4><p>Bilangan transenden seperti π atau e tidak termasuk kasus periodik.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan klasifikasi Teorema Lagrange pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ekspansi desimal berulang (rasional) dengan pecahan lanjut berulang (irasional kuadratik).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa nilai satu pecahan lanjut periodik murni</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa nilai satu pecahan lanjut periodik murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah notasi periodik x = [(a₁, …, aₚ)] menjadi persamaan kuadrat untuk mencari nilai eksaknya.</p>
  <h4>Poin bahasan</h4><p>Mengubah notasi periodik x = [(a₁, …, aₚ)] menjadi persamaan kuadrat untuk mencari nilai eksaknya; Tetapkan x sebagai keseluruhan pecahan berulang, substitusi balik bagian ekor yang identik dengan x, lalu selesaikan persamaan kuadrat; waspadai: Mengambil akar negatif dari rumus kuadrat padahal semua suku aᵢ ≥ 1 sehingga x positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena x = a₁ + 1/(a₂ + … + 1/(aₚ + 1/x)), penyederhanaan menghasilkan persamaan kuadrat dengan akar positif tunggal (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan x sebagai keseluruhan pecahan berulang, substitusi balik bagian ekor yang identik dengan x, lalu selesaikan persamaan kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk φ = [(1)], tulis φ = 1 + 1/φ ⇒ φ² − φ − 1 = 0, sehingga akar positifnya φ = (1 + √5)/2 ≈ 1,618. Latihan: Tentukan nilai eksak dari x = [(2)].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pecahan lanjut murni periodik berpanjang 1–2.</p>
  <h4>Keterkaitan</h4><p>Penerapan aljabar balik yang diperdalam di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengambil akar negatif dari rumus kuadrat padahal semua suku aᵢ ≥ 1 sehingga x positif.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan akar irasional dari blok berulang</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan akar irasional dari blok berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai eksak pecahan lanjut akhirnya periodik dengan memisahkan bagian ekor periodik.</p>
  <h4>Poin bahasan</h4><p>Menghitung nilai eksak pecahan lanjut akhirnya periodik dengan memisahkan bagian ekor periodik; Selesaikan persamaan kuadrat untuk y positif terlebih dahulu, kemudian rasionalkan penyebut pada a₀ + 1/y; waspadai: Lupa membalik ekor y menjadi 1/y saat menggabungkannya dengan suku awal a₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika α = [a₀; (b₁, …, bₚ)], definisikan ekor y = [(b₁, …, bₚ)] lalu hitung α = a₀ + 1/y (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan kuadrat untuk y positif terlebih dahulu, kemudian rasionalkan penyebut pada a₀ + 1/y.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada α = [1; (1, 2)]: ekor y = [(1, 2)] memenuhi y = 1 + 1/(2 + 1/y) = 1 + y/(2y+1), memberi y = (3y + 1)/(2y + 1), sehingga (2y + 1)y = 3y + 1 ⇒ 2y² − 2y − 1 = 0 ⇒ y = (1 + √3)/2; maka α = 1 + 2/(1 + √3) = 1 + (√3 − 1) = √3. Latihan: Hitung nilai eksak dari [2; (4)].</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup periode berpanjang 1–2.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode verifikasi balik di seluruh Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik ekor y menjadi 1/y saat menggabungkannya dengan suku awal a₀.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengenali periode terpendek</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan mengenali periode terpendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan penulisan periode berulang ganda seperti [(2, 2)] menjadi [(2)].</p>
  <h4>Poin bahasan</h4><p>Menyederhanakan penulisan periode berulang ganda seperti [(2, 2)] menjadi [(2)]; Periksa apakah blok dapat dibagi menjadi sub-blok identik yang lebih pendek; waspadai: Mencatat periode 2 kali lebih panjang dari periode terkecilnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang periode minimum p adalah bilangan bulat positif terkecil sehingga a_(n+p) = aₙ untuk semua n cukup besar (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah blok dapat dibagi menjadi sub-blok identik yang lebih pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>Deretan [1; 2, 2, 2, 2, …] memiliki periode minimum p = 1 yaitu [1; (2)], bukan [1; (2, 2)]. Latihan: Tentukan panjang periode minimum dari [3; 1, 2, 1, 2, 1, 2, …].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyederhanaan notasi periode.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah tanda awal pengulangan di Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mencatat periode 2 kali lebih panjang dari periode terkecilnya.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa pengulangan pasangan keadaan (m, d)</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa pengulangan pasangan keadaan (m, d).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai pengulangan pasangan (mₖ, dₖ) sebagai bukti matematis berhentinya pencarian periode.</p>
  <h4>Poin bahasan</h4><p>Memakai pengulangan pasangan (mₖ, dₖ) sebagai bukti matematis berhentinya pencarian periode; Catat tabel 4 kolom: indeks k | mₖ | dₖ | aₖ pada tiap langkah; waspadai: Berhenti hanya karena angka aₖ sama meski pasangan (mₖ, dₖ) belum berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam algoritma standar √D = (√D + mₖ)/dₖ, begitu (mⱼ, dⱼ) = (mᵢ, dᵢ) untuk j lebih besar dari i, seluruh suku berikutnya pasti berulang persis (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat tabel 4 kolom: indeks k | mₖ | dₖ | aₖ pada tiap langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √2: k=0 (m=0, d=1, a=1); k=1 (m=1, d=1, a=2); k=2 (m=1, d=1, a=2) — pasangan (1, 1) kembali muncul sehingga periode tepat p = 1! Latihan: Mengapa mengecek aₖ saja tanpa mengecek (mₖ, dₖ) tidak cukup?</p>
  <h4>Batas Cakupan</h4><p>Menjadi standar algoritma sepanjang Bab 2–6.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan langsung melandasi algoritma formal Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Berhenti hanya karena angka aₖ sama meski pasangan (mₖ, dₖ) belum berulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Bentuk periodik akar kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan algoritma bilangan bulat eksak untuk mengekspansi √D (D bukan kuadrat sempurna) tanpa galat pembulatan desimal.</p>

  <details>
  <summary><h3>A. Algoritma bilangan bulat (mₖ, dₖ, aₖ) untuk √D</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Algoritma bilangan bulat (mₖ, dₖ, aₖ) untuk √D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rekursi eksak untuk menghitung suku-suku pecahan lanjut √D.</p>
  <h4>Poin bahasan</h4><p>Menurunkan rekursi eksak untuk menghitung suku-suku pecahan lanjut √D; Pastikan dₖ selalu membagi habis (D − m_(k+1)²) pada setiap langkah sebagai uji bebas salah hitung; waspadai: Menggunakan aproksimasi desimal kalkulator yang cepat kehilangan presisi setelah 5–6 suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Mulai dari m₀ = 0, d₀ = 1, a₀ = ⌊√D⌋; lalu hitung m_(k+1) = dₖ·aₖ − mₖ, d_(k+1) = (D − m_(k+1)²)/dₖ, dan a_(k+1) = ⌊(a₀ + m_(k+1))/d_(k+1)⌋ (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan dₖ selalu membagi habis (D − m_(k+1)²) pada setiap langkah sebagai uji bebas salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 6 (a₀ = 2): k=1 → m=2, d=(6−4)/1=2, a=⌊(2+2)/2⌋=2; k=2 → m=2·2−2=2, d=(6−4)/2=1, a=⌊(2+2)/1⌋=4 = 2a₀ → periode [2, 4]. Latihan: Hitung langkah k = 1 dan k = 2 untuk D = 11.</p>
  <h4>Batas Cakupan</h4><p>Khusus D ∈ ℤ⁺ yang bukan kuadrat sempurna.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip keadaan (mₖ, dₖ) dari Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aproksimasi desimal kalkulator yang cepat kehilangan presisi setelah 5–6 suku.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa syarat berhenti aₖ = 2·a₀</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Memeriksa syarat berhenti aₖ = 2·a₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan teorema klasik bahwa periode √D selalu berhenti tepat pada kemunculan pertama aₚ = 2·a₀.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan teorema klasik bahwa periode √D selalu berhenti tepat pada kemunculan pertama aₚ = 2·a₀; Periksa setelah setiap langkah apakah aₖ tepat sama dengan 2·a₀ dan dₖ = 1; waspadai: Melanjutkan iterasi setelah aₚ = 2a₀ sehingga periode menjadi ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat positif D bukan kuadrat, ekspansi √D berbentuk [a₀; (a₁, …, a_(p−1), 2a₀)] (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa setelah setiap langkah apakah aₖ tepat sama dengan 2·a₀ dan dₖ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 7 (a₀ = 2, 2a₀ = 4): suku periode adalah [1, 1, 1, 4] dan langsung berhenti saat muncul 4. Latihan: Tentukan nilai penghenti 2·a₀ untuk D = 13, 19, dan 26.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus untuk √D murni tanpa suku rasional awal.</p>
  <h4>Keterkaitan</h4><p>Menghemat pengecekan panjang selama perhitungan Bab 3–6.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan iterasi setelah aₚ = 2a₀ sehingga periode menjadi ganda.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan alasan keterbatasan nilai mₖ dan dₖ</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Menyimpulkan alasan keterbatasan nilai mₖ dan dₖ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa pasangan (mₖ, dₖ) pasti berulang dalam jumlah langkah berhingga.</p>
  <h4>Poin bahasan</h4><p>Memahami mengapa pasangan (mₖ, dₖ) pasti berulang dalam jumlah langkah berhingga; Gunakan batas 0 kurang dari mₖ ≤ a₀ dan 0 kurang dari dₖ ≤ 2a₀ sebagai audit cepat kesalahan aritmetika; waspadai: Menerima nilai mₖ negatif atau dₖ pecahan saat menghitung manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam ekspansi √D selalu berlaku 0 kurang dari mₖ ≤ a₀ dan 0 kurang dari dₖ ≤ 2a₀, sehingga jumlah pasangan berbeda paling banyak 2a₀² (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas 0 kurang dari mₖ ≤ a₀ dan 0 kurang dari dₖ ≤ 2a₀ sebagai audit cepat kesalahan aritmetika.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 10 (a₀ = 3), setiap mₖ harus berada di {1, 2, 3} dan setiap dₖ di {1, …, 6}. Bila suatu langkah menghasilkan dₖ = 8, pasti ada salah hitung. Latihan: Tentukan batas atas mₖ dan dₖ untuk D = 19.</p>
  <h4>Batas Cakupan</h4><p>Batas kasar untuk pembuktian keperiodikan.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung terselubung pada periode panjang.</p>
  <h4>Kesalahan umum</h4><p>Menerima nilai mₖ negatif atau dₖ pecahan saat menghitung manual.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil ekspansi dalam tabel empat kolom</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Mencatat hasil ekspansi dalam tabel empat kolom.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format catatan baku (k, mₖ, dₖ, aₖ) agar mudah diaudit ulang.</p>
  <h4>Poin bahasan</h4><p>Menyusun format catatan baku (k, mₖ, dₖ, aₖ) agar mudah diaudit ulang; Tulis satu baris per indeks k mulai dari k = 0 hingga munculnya aₚ = 2a₀; waspadai: Lupa memisahkan a₀ dari dalam blok periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Dokumentasi empat kolom memperlihatkan kapan dₖ kembali bernilai 1 dan aₖ = 2a₀ (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis satu baris per indeks k mulai dari k = 0 hingga munculnya aₚ = 2a₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 5 (a₀ = 2): baris k=0 (0, 1, 2); baris k=1 (2, 1, 4) → berhenti, hasil [2; (4)]. Latihan: Buat tabel empat kolom lengkap untuk √10.</p>
  <h4>Batas Cakupan</h4><p>Format kerja standar untuk Bab 3, 4, dan 13.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan pengisian tabel rujukan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan a₀ dari dalam blok periode.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengulangan dₖ = 1 sebagai penanda akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa pengulangan dₖ = 1 sebagai penanda akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kesesuaian nilai mₚ = a₀ dan dₚ = 1 tepat saat aₚ = 2a₀.</p>
  <h4>Poin bahasan</h4><p>Menguji kesesuaian nilai mₚ = a₀ dan dₚ = 1 tepat saat aₚ = 2a₀; Periksa apakah pada akhir blok berlaku mₚ = a₀ dan dₚ = 1 secara serentak; waspadai: Menghentikan pencarian saat dₖ = 1 sebelum mengecek apakah aₖ = 2a₀ (contoh: langkah k = 0 punya d₀ = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Suku penutup periode √D selalu terjadi bersama dₚ = 1 dan mₚ = a₀ (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah pada akhir blok berlaku mₚ = a₀ dan dₚ = 1 secara serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 6 (a₀ = 2), saat k = 2 diperoleh m₂ = 2 = a₀, d₂ = 1, dan a₂ = 4 = 2a₀. Latihan: Periksa apakah pasangan (m, d) = (1, 2) bisa menjadi penutup periode √D.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi akhir algoritma.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum contoh rinci √2 di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan pencarian saat dₖ = 1 sebelum mengecek apakah aₖ = 2a₀ (contoh: langkah k = 0 punya d₀ = 1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Menemukan periode akar dua</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh ekspansi √2 = [1; (2)], konvergen awalnya, dan sifat hampiran rasional terbaiknya.</p>

  <details>
  <summary><h3>A. Menurunkan √2 = [1; (2)] secara aljabar</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Menurunkan √2 = [1; (2)] secara aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan √2 = 1 + 1/(2 + 1/(2 + …)) lewat substitusi identitas (√2 − 1)(√2 + 1) = 1.</p>
  <h4>Poin bahasan</h4><p>Membuktikan √2 = 1 + 1/(2 + 1/(2 + …)) lewat substitusi identitas (√2 − 1)(√2 + 1) = 1; Gunakan langkah rasionalisasi sekawan tanpa perlu rumus rekursi panjang; waspadai: Menulis √2 = [1; 1, 2, …] akibat salah menambahkan 1 pada 1 + √2.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari √2 − 1 = 1/(√2 + 1) = 1/(2 + (√2 − 1)), pengulangan substitusi langsung menghasilkan [1; (2)] (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langkah rasionalisasi sekawan tanpa perlu rumus rekursi panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>√2 = 1 + (√2 − 1) = 1 + 1/(1 + √2) = 1 + 1/(2 + (√2 − 1)) = [1; 2, 2, 2, …]. Latihan: Terapkan trik sekawan yang sama untuk menurunkan ekspansi √5 = [2; (4)].</p>
  <h4>Batas Cakupan</h4><p>Khusus bentuk √(a² + 1) berpanjang periode 1.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan algoritma Bab 2 pada contoh paling sederhana.</p>
  <h4>Kesalahan umum</h4><p>Menulis √2 = [1; 1, 2, …] akibat salah menambahkan 1 pada 1 + √2.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung lima konvergen awal √2</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Menghitung lima konvergen awal √2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek seberapa cepat pecahan hampiran pₖ/qₖ mendekati nilai 1,41421356….</p>
  <h4>Poin bahasan</h4><p>Mengecek seberapa cepat pecahan hampiran pₖ/qₖ mendekati nilai 1,41421356…; Hitung selisih kuadrat pₖ² − 2qₖ² untuk mengamati pola bergantian −1 dan +1; waspadai: Lupa membalik tanda (−1 dan +1) saat memeriksa galat pₖ/qₖ − √2.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen memenuhi rekursi pₖ = aₖ·p_(k−1) + p_(k−2) dan qₖ = aₖ·q_(k−1) + q_(k−2) (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih kuadrat pₖ² − 2qₖ² untuk mengamati pola bergantian −1 dan +1.</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen √2: 1/1 (1²−2·1²=−1), 3/2 (9−8=+1), 7/5 (49−50=−1), 17/12 (289−288=+1), 41/29 (1681−1682=−1). Latihan: Hitung konvergen ke-6 (p₅/q₅) dan nilai p₅² − 2q₅².</p>
  <h4>Batas Cakupan</h4><p>Jembatan awal menuju persamaan Pell Bab 7 dan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa konvergen √2 langsung memberi solusi x² − 2y² = ±1.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda (−1 dan +1) saat memeriksa galat pₖ/qₖ − √2.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan pola galat bergantian pada √2</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Menyimpulkan pola galat bergantian pada √2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa konvergen indeks genap kurang dari √2 dan indeks ganjil lebih dari √2.</p>
  <h4>Poin bahasan</h4><p>Mengamati bahwa konvergen indeks genap kurang dari √2 dan indeks ganjil lebih dari √2; Gunakan batas |pₖ/qₖ − √2| kurang dari 1/qₖ² sebagai cek cepat akurasi; waspadai: Mengira konvergen selalu mendekati √2 dari satu arah saja.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap konvergen sederhana memenuhi p_(2n)/q_(2n) kurang dari α kurang dari p_(2n+1)/q_(2n+1) dengan jarak kurang dari 1/(qₖ·q_(k+1)) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas |pₖ/qₖ − √2| kurang dari 1/qₖ² sebagai cek cepat akurasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 17/12 ≈ 1,41667 (vs √2 ≈ 1,41421), galat aktual 0,00245 berada jauh di bawah batas atas 1/12² = 0,00694. Latihan: Tentukan batas atas galat bagi konvergen 41/29.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teori ketaksamaan Hurwitz penuh.</p>
  <h4>Keterkaitan</h4><p>Mendukung analisis hampiran di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira konvergen selalu mendekati √2 dari satu arah saja.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat tabel konvergen √2 beserta nilai pₖ² − 2qₖ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Mencatat tabel konvergen √2 beserta nilai pₖ² − 2qₖ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendokumentasikan barisan (pₖ, qₖ, pₖ/qₖ, pₖ² − 2qₖ²) secara rapi.</p>
  <h4>Poin bahasan</h4><p>Mendokumentasikan barisan (pₖ, qₖ, pₖ/qₖ, pₖ² − 2qₖ²) secara rapi; Susun 5 kolom: k | aₖ | pₖ/qₖ | pₖ² − 2qₖ² | galat ≈; waspadai: Menulis nilai pₖ² − 2qₖ² selalu positif tanpa memperhatikan tanda −1 pada k genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai |pₖ² − 2qₖ²| = 1 selalu muncul pada akhir setiap periode √2 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 5 kolom: k | aₖ | pₖ/qₖ | pₖ² − 2qₖ² | galat ≈.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris k=3: a₃=2 | 17/12 | +1 | +0,00245. Latihan: Tambahkan baris k = 5 dan k = 6 ke dalam tabel.</p>
  <h4>Batas Cakupan</h4><p>Tabel rujukan ringkas untuk √2.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang secara langsung pada Buku 28 Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai pₖ² − 2qₖ² selalu positif tanpa memperhatikan tanda −1 pada k genap.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menemukan ekspansi keluarga √(m² + 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Latihan menemukan ekspansi keluarga √(m² + 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas pola √2 = [1; (2)] ke √5 = [2; (4)], √10 = [3; (6)], dan √17 = [4; (8)].</p>
  <h4>Poin bahasan</h4><p>Memperluas pola √2 = [1; (2)] ke √5 = [2; (4)], √10 = [3; (6)], dan √17 = [4; (8)]; Gunakan identitas √(m² + 1) − m = 1 / (√(m² + 1) + m) = 1 / (2m + (√(m² + 1) − m)); waspadai: Menerapkan rumus [m; (2m)] pada √(m² + 2) yang sebenarnya memiliki periode p = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat m ≥ 1, berlaku √(m² + 1) = [m; (2m)] dengan panjang periode p = 1 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas √(m² + 1) − m = 1 / (√(m² + 1) + m) = 1 / (2m + (√(m² + 1) − m)).</p>
  <h4>Contoh &amp; latihan</h4><p>m=1: √2 = [1; (2)]; m=2: √5 = [2; (4)]; m=3: √10 = [3; (6)]; m=4: √17 = [4; (8)]. Latihan: Tentukan ekspansi √26 dan √37 memakai rumus keluarga ini.</p>
  <h4>Batas Cakupan</h4><p>Khusus bentuk m² + 1.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman panjang periode p = 1 sebelum Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus [m; (2m)] pada √(m² + 2) yang sebenarnya memiliki periode p = 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Menemukan periode akar tiga</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah ekspansi √3 = [1; (1, 2)] berpanjang periode 2 serta keluarga √(m² + 2) dan konvergennya.</p>

  <details>
  <summary><h3>A. Menurunkan √3 = [1; (1, 2)] lewat algoritma (mₖ, dₖ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Menurunkan √3 = [1; (1, 2)] lewat algoritma (mₖ, dₖ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung langkah demi langkah hingga muncul a₂ = 2a₀ = 2.</p>
  <h4>Poin bahasan</h4><p>Menghitung langkah demi langkah hingga muncul a₂ = 2a₀ = 2; Catat (m, d, a) hingga berhenti di a₂ = 2; waspadai: Salah membagi 3 − 1 = 2 sehingga menulis d₁ = 1 dan mengira √3 = [1; (2)].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk D = 3, a₀ = 1: langkah 1 memberi m₁=1, d₁=2, a₁=1; langkah 2 memberi m₂=1, d₂=1, a₂=2 = 2a₀ (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat (m, d, a) hingga berhenti di a₂ = 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil: √3 = [1; (1, 2)] dengan blok periode (1, 2) berpanjang p = 2. Latihan: Cek ulang dengan mensubstitusikan y = [(1, 2)] ke 1 + 1/y untuk memastikan hasilnya √3.</p>
  <h4>Batas Cakupan</h4><p>Contoh utama periode genap p = 2.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan contoh p = 1 dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Salah membagi 3 − 1 = 2 sehingga menulis d₁ = 1 dan mengira √3 = [1; (2)].</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa konvergen √3 dan nilai pₖ² − 3qₖ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Memeriksa konvergen √3 dan nilai pₖ² − 3qₖ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung enam konvergen awal √3 dan memantau pola pₖ² − 3qₖ².</p>
  <h4>Poin bahasan</h4><p>Menghitung enam konvergen awal √3 dan memantau pola pₖ² − 3qₖ²; Gunakan rekursi pₖ = aₖ·p_(k−1) + p_(k−2) dan qₖ = aₖ·q_(k−1) + q_(k−2); waspadai: Menyangka semua akar kuadrat memiliki konvergen yang menghasilkan p² − Dq² = −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk √3, nilai pₖ² − 3qₖ² bergantian antara −2 dan +1 (tidak pernah −1!) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rekursi pₖ = aₖ·p_(k−1) + p_(k−2) dan qₖ = aₖ·q_(k−1) + q_(k−2).</p>
  <h4>Contoh &amp; latihan</h4><p>Konvergen √3: 1/1 (−2), 2/1 (+1), 5/3 (−2), 7/4 (+1), 19/11 (−2), 26/15 (+1). Latihan: Hitung konvergen ke-7 (p₆/q₆) dan cek nilai p₆² − 3q₆².</p>
  <h4>Batas Cakupan</h4><p>Bukti awal bahwa persamaan x² − 3y² = −1 tidak punya solusi bulat.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh kunci hubungan periode genap dan Pell di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menyangka semua akar kuadrat memiliki konvergen yang menghasilkan p² − Dq² = −1.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan alasan ketiadaan solusi x² − 3y² = −1</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Menyimpulkan alasan ketiadaan solusi x² − 3y² = −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat hubungan antara panjang periode genap (p = 2) dengan tiadanya nilai −1 pada pₖ² − 3qₖ².</p>
  <h4>Poin bahasan</h4><p>Melihat hubungan antara panjang periode genap (p = 2) dengan tiadanya nilai −1 pada pₖ² − 3qₖ²; Cek juga secara modular: x² − 3y² ≡ x² (mod 3) tidak mungkin ≡ −1 ≡ 2 (mod 3); waspadai: Terus mencari solusi x² − 3y² = −1 lewat konvergen √3.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai p_(p−1)² − D·q_(p−1)² bernilai (−1)^p; karena p = 2 genap, konvergen ujung periode hanya menghasilkan +1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek juga secara modular: x² − 3y² ≡ x² (mod 3) tidak mungkin ≡ −1 ≡ 2 (mod 3).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada konvergen √3 di indeks akhir periode k = 1, 3, 5 diperoleh 2²−3·1²=+1, 7²−3·4²=+1, 26²−3·15²=+1. Latihan: Gunakan sisa pembagian oleh 3 untuk membuktikan x² − 3y² = −1 mustahil di ℤ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kasus D = 3.</p>
  <h4>Keterkaitan</h4><p>Mengantar hubungan umum periode–Pell pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Terus mencari solusi x² − 3y² = −1 lewat konvergen √3.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat keluarga √(m² + 2) = [m; (m, 2m)]</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Mencatat keluarga √(m² + 2) = [m; (m, 2m)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan √3 = [1; (1, 2)], √6 = [2; (2, 4)], dan √11 = [3; (3, 6)].</p>
  <h4>Poin bahasan</h4><p>Membandingkan √3 = [1; (1, 2)], √6 = [2; (2, 4)], dan √11 = [3; (3, 6)]; Bentuk d₁ = (m²+2−m²)/1 = 2, a₁ = ⌊2m/2⌋ = m, lalu d₂ = 1 dan a₂ = 2m; waspadai: Tertukar menulis [m; (2m, m)] padahal suku terakhir wajib 2m.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap bilangan bulat m ≥ 1, berlaku √(m² + 2) = [m; (m, 2m)] dengan panjang periode p = 2 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk d₁ = (m²+2−m²)/1 = 2, a₁ = ⌊2m/2⌋ = m, lalu d₂ = 1 dan a₂ = 2m.</p>
  <h4>Contoh &amp; latihan</h4><p>m=1: √3 = [1; (1, 2)]; m=2: √6 = [2; (2, 4)]; m=3: √11 = [3; (3, 6)]; m=4: √18 = [4; (4, 8)]. Latihan: Tulis ekspansi √27 menggunakan rumus keluarga ini.</p>
  <h4>Batas Cakupan</h4><p>Khusus bentuk m² + 2.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pola teratur di balik panjang periode kecil.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menulis [m; (2m, m)] padahal suku terakhir wajib 2m.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari nilai desimal hampiran dari 26/15</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan mencari nilai desimal hampiran dari 26/15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur akurasi konvergen ke-6 √3 terhadap √3 ≈ 1,7320508.</p>
  <h4>Poin bahasan</h4><p>Mengukur akurasi konvergen ke-6 √3 terhadap √3 ≈ 1,7320508; Bandingkan |26/15 − √3| terhadap batas atas 1/(15·q₆); waspadai: Menganggap 1,73 (penyebut 100) lebih efisien daripada 26/15 (penyebut 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen ke-k selalu merupakan pecahan rasional paling akurat untuk penyebut ≤ qₖ (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan |26/15 − √3| terhadap batas atas 1/(15·q₆).</p>
  <h4>Contoh &amp; latihan</h4><p>26/15 = 1,733333… sehingga selisihnya hanya +0,00128 dibanding √3 ≈ 1,732051. Latihan: Bandingkan 19/11 dengan 26/15 dalam hal kedekatan ke √3.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ketepatan numerik hampiran.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan evaluasi akurasi di Bab 3.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 1,73 (penyebut 100) lebih efisien daripada 26/15 (penyebut 15).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa pengulangan langkah k = 0 sampai k = 4 untuk √3</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa pengulangan langkah k = 0 sampai k = 4 untuk √3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati dua putaran penuh periode (1, 2, 1, 2) guna memastikan tidak ada pergeseran angka.</p>
  <h4>Poin bahasan</h4><p>Mengamati dua putaran penuh periode (1, 2, 1, 2) guna memastikan tidak ada pergeseran angka; Verifikasi m₃ = m₁ = 1, d₃ = d₁ = 2, dan m₄ = m₂ = 1, d₄ = d₂ = 1; waspadai: Mengira suku a₀ = 1 ikut termasuk ke dalam blok periode (1, 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap dua langkah berturut-turut, pasangan (mₖ, dₖ) kembali tepat ke (1, 2) dan (1, 1) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi m₃ = m₁ = 1, d₃ = d₁ = 2, dan m₄ = m₂ = 1, d₄ = d₂ = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Suku lengkap √3 adalah [1; 1, 2, 1, 2, 1, 2, …] dengan p = 2 tanpa suku pra-periode. Latihan: Lakukan pengecekan dua putaran serupa untuk √6 = [2; (2, 4)].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum membahas sifat simetri palindrom di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pengamatan palindrom pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira suku a₀ = 1 ikut termasuk ke dalam blok periode (1, 2).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Sifat simetri periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan sifat palindrom pada bagian dalam blok periode √D: (a₁, a₂, …, a_(p−1)) selalu simetris dibaca dari depan maupun belakang.</p>

  <details>
  <summary><h3>A. Pola palindrom (a₁, a₂, …, a_(p−1))</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Pola palindrom (a₁, a₂, …, a_(p−1)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa bahwa seluruh suku periode kecuali suku penutup 2a₀ selalu membentuk palindrom.</p>
  <h4>Poin bahasan</h4><p>Memeriksa bahwa seluruh suku periode kecuali suku penutup 2a₀ selalu membentuk palindrom; Buang suku terakhir 2a₀, lalu baca sisa blok maju dan mundur untuk menguji kesamaan; waspadai: Memasukkan suku penutup 2a₀ ke dalam pengujian palindrom.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada √D = [a₀; (a₁, a₂, …, a_(p−1), 2a₀)], selalu berlaku aᵢ = a_(p−i) untuk 1 ≤ i ≤ p − 1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang suku terakhir 2a₀, lalu baca sisa blok maju dan mundur untuk menguji kesamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √7 = [2; (1, 1, 1, 4)], bagian dalam (1, 1, 1) palindrom. Untuk √13 = [3; (1, 1, 1, 1, 6)], (1, 1, 1, 1) palindrom. Untuk √14 = [3; (1, 2, 1, 6)], (1, 2, 1) palindrom! Latihan: Cek sifat palindrom pada √19 = [4; (2, 1, 3, 1, 2, 8)].</p>
  <h4>Batas Cakupan</h4><p>Khusus ekspansi √D murni.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pola hasil dari Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suku penutup 2a₀ ke dalam pengujian palindrom.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa simetri pada barisan dₖ</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Memeriksa simetri pada barisan dₖ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa tidak hanya aₖ, barisan pembagi dₖ juga simetris di dalam periode √D.</p>
  <h4>Poin bahasan</h4><p>Mengamati bahwa tidak hanya aₖ, barisan pembagi dₖ juga simetris di dalam periode √D; Cek nilai dₖ dan mₖ pada separuh awal vs separuh akhir periode sebagai deteksi cepat salah hitung; waspadai: Hanya mengecek palindrom pada aₖ tanpa mengecek simetri dₖ.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema simetri menyatakan dₖ = d_(p−k) dan mₖ = m_(p+1−k) untuk 1 ≤ k ≤ p − 1 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek nilai dₖ dan mₖ pada separuh awal vs separuh akhir periode sebagai deteksi cepat salah hitung.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 14 (a₀ = 3, p = 4): nilai d₁..d₄ = (5, 2, 5, 1) — bagian dalam (5, 2, 5) persis simetris! Latihan: Jika sebuah periode p = 6 menghasilkan d₁..d₅ = (3, 5, 4, 2, 3), pada indeks mana terjadi salah hitung?</p>
  <h4>Batas Cakupan</h4><p>Alat audit ampuh untuk periode panjang p ≥ 6.</p>
  <h4>Keterkaitan</h4><p>Membantu mencegah kesalahan hitung suku tengah di Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek palindrom pada aₖ tanpa mengecek simetri dₖ.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan suku tengah pada periode genap vs ganjil</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Menyimpulkan suku tengah pada periode genap vs ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali ciri periode genap (ada 1 suku tengah tunggal) vs periode ganjil (dua suku tengah identik).</p>
  <h4>Poin bahasan</h4><p>Mengenali ciri periode genap (ada 1 suku tengah tunggal) vs periode ganjil (dua suku tengah identik); Begitu terlihat dₖ = d_(k+1) atau mₖ = m_(k+1), periode langsung dapat dicerminkan tanpa menghitung mundur panjang; waspadai: Menghitung panjang periode hanya dari jumlah suku bagian dalam dan lupa menambahkan +1 untuk 2a₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila p genap, indeks tengah adalah k = p/2 (muncul sekali); bila p ganjil, indeks (p−1)/2 dan (p+1)/2 membentuk pasangan identik (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Begitu terlihat dₖ = d_(k+1) atau mₖ = m_(k+1), periode langsung dapat dicerminkan tanpa menghitung mundur panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √13 (p = 5 ganjil): a₁=1, a₂=1, a₃=1, a₄=1, a₅=6 — terlihat pasangan tengah (a₂, a₃) = (1, 1) dan d₂ = d₃ = 3. Pada √14 (p = 4 genap): a₂ = 2 berdiri tunggal di tengah dengan d₂ = 2. Latihan: Tentukan paritas panjang periode dari bagian dalam (2, 1, 3, 1, 2).</p>
  <h4>Batas Cakupan</h4><p>Trik mempercepat ekspansi manual periode panjang.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kemampuan Bab 16 (Menaksir panjang periode).</p>
  <h4>Kesalahan umum</h4><p>Menghitung panjang periode hanya dari jumlah suku bagian dalam dan lupa menambahkan +1 untuk 2a₀.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan palindrom dengan konjugat kuadratik</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Mencatat hubungan palindrom dengan konjugat kuadratik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami sekilas bahwa membalik periode berkaitan dengan akar konjugat −α&#x27; = [0; (a_(p−1), …, a₁, 2a₀)].</p>
  <h4>Poin bahasan</h4><p>Memahami sekilas bahwa membalik periode berkaitan dengan akar konjugat −α&#x27; = [0; (a_(p−1), …, a₁, 2a₀)]; Fakta ini menjadi dasar bukti formal sifat palindrom pada Teorema Galois; waspadai: Membalik ikut suku pra-periode a₀ ke ujung kanan blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan α = a₀ + √D memiliki invers dari konjugat negatifnya 1/(−α&#x27;) = [(a_(p−1), …, a₁, 2a₀)] yang membalik urutan periode (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fakta ini menjadi dasar bukti formal sifat palindrom pada Teorema Galois.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √14 = [3; (1, 2, 1, 6)], balikkan blok (1, 2, 1, 6) menjadi (6, 1, 2, 1); karena (1, 2, 1) palindrom, struktur periode tetap terpantul utuh. Latihan: Cek apakah bagian dalam [4; (2, 3, 2, 8)] memenuhi syarat cermin.</p>
  <h4>Batas Cakupan</h4><p>Disajikan secara ringkas tanpa penurunan Teorema Galois penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan simetri Bab 5 ke dualitas kuadrat Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membalik ikut suku pra-periode a₀ ke ujung kanan blok.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil palindrom pada D = 21 dan D = 22</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa hasil palindrom pada D = 21 dan D = 22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan cek palindrom pada dua akar kuadrat berperiode panjang p = 6.</p>
  <h4>Poin bahasan</h4><p>Menerapkan cek palindrom pada dua akar kuadrat berperiode panjang p = 6; Bandingkan blok bagian dalam kedua ekspansi terhadap sifat aᵢ = a_(6−i); waspadai: Salah menulis salah satu angka tepi sehingga merusak simetri blok.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode √21 dan √22 sama-sama memiliki panjang p = 6 sehingga sangat baik untuk menguji cek simetri (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan blok bagian dalam kedua ekspansi terhadap sifat aᵢ = a_(6−i).</p>
  <h4>Contoh &amp; latihan</h4><p>√21 = [4; (1, 1, 2, 1, 1, 8)] (bagian dalam 1,1,2,1,1 palindrom!); √22 = [4; (1, 2, 4, 2, 1, 8)] (bagian dalam 1,2,4,2,1 palindrom!). Latihan: Sebutkan suku tengah tunggal pada masing-masing blok √21 dan √22.</p>
  <h4>Batas Cakupan</h4><p>Contoh verifikasi lanjutan p = 6.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum membahas panjang periode di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis salah satu angka tepi sehingga merusak simetri blok.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Panjang periode dan bilangan kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan panjang periode p(√D) untuk berbagai nilai D serta mengenali keluarga berperiode pendek p = 1, 2, 3, dan 4.</p>

  <details>
  <summary><h3>A. Membandingkan p(√D) dari D = 2 hingga D = 15</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Membandingkan p(√D) dari D = 2 hingga D = 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bahwa panjang periode tidak naik secara mulus mengikuti besar D.</p>
  <h4>Poin bahasan</h4><p>Mengamati bahwa panjang periode tidak naik secara mulus mengikuti besar D; Hitung p(√D) untuk beberapa D berurutan lalu catat nilai minimum dan maksimum lokalnya; waspadai: Mengira semakin besar D maka panjang periode p(√D) pasti semakin panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai p(√D) berfluktuasi tajam: bisa 1 pada D = 10, tetapi 4 pada D = 7 dan 5 pada D = 13 (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p(√D) untuk beberapa D berurutan lalu catat nilai minimum dan maksimum lokalnya.</p>
  <h4>Contoh &amp; latihan</h4><p>D=2(p=1), D=3(p=2), D=5(p=1), D=6(p=2), D=7(p=4), D=8(p=2), D=10(p=1), D=11(p=2), D=12(p=2), D=13(p=5), D=14(p=4), D=15(p=2). Latihan: Sebutkan dua bilangan bukan kuadrat di bawah 15 dengan p paling panjang.</p>
  <h4>Batas Cakupan</h4><p>Pengamatan empiris dasar.</p>
  <h4>Keterkaitan</h4><p>Dasar pembuatan tabel periode Bab 11 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin besar D maka panjang periode p(√D) pasti semakin panjang.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa syarat D untuk panjang periode p = 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Memeriksa syarat D untuk panjang periode p = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa p(√D) = 1 terjadi jika dan hanya jika D = m² + 1 untuk suatu m ≥ 1.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa p(√D) = 1 terjadi jika dan hanya jika D = m² + 1 untuk suatu m ≥ 1; Cek apakah D − 1 berupa bilangan kuadrat sempurna; waspadai: Menganggap semua bilangan ganjil di dekat kuadrat memiliki p = 1 (contoh: √15 = [3; (1, 6)] ber-p = 2).</p>
  <h4>Definisi &amp; notasi</h4><p>Agar a₁ = 2a₀, haruslah d₁ = D − a₀² = 1 sehingga D = a₀² + 1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah D − 1 berupa bilangan kuadrat sempurna.</p>
  <h4>Contoh &amp; latihan</h4><p>17 − 1 = 16 = 4² ⇒ p(√17) = 1; 26 − 1 = 25 = 5² ⇒ p(√26) = 1; 20 − 1 = 19 bukan kuadrat ⇒ p(√20) lebih dari 1. Latihan: Tentukan tiga nilai D berikutnya setelah 26 yang memiliki p(√D) = 1.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi eksak p = 1.</p>
  <h4>Keterkaitan</h4><p>Memperkuat temuan keluarga Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua bilangan ganjil di dekat kuadrat memiliki p = 1 (contoh: √15 = [3; (1, 6)] ber-p = 2).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan pola keluarga D = m² − 1 berperiode p = 2</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Menyimpulkan pola keluarga D = m² − 1 berperiode p = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa ekspansi √(m² − 1) = [m − 1; (1, 2m − 2)] untuk m ≥ 2.</p>
  <h4>Poin bahasan</h4><p>Memeriksa ekspansi √(m² − 1) = [m − 1; (1, 2m − 2)] untuk m ≥ 2; Periksa cepat apakah D + 1 berupa kuadrat sempurna m²; waspadai: Menerapkan rumus pada m = 1 (D = 0) yang tidak valid.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk m ≥ 2, √8 = [2; (1, 4)], √15 = [3; (1, 6)], dan √24 = [4; (1, 8)] semuanya berpanjang periode p = 2 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa cepat apakah D + 1 berupa kuadrat sempurna m².</p>
  <h4>Contoh &amp; latihan</h4><p>m=2: √3=[1; (1, 2)]; m=3: √8=[2; (1, 4)]; m=4: √15=[3; (1, 6)]; m=5: √24=[4; (1, 8)]. Latihan: Tentukan ekspansi √35 dan √48 dengan pola ini.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi keluarga m² + 2 dari Bab 4.D.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk pengisian cepat tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus pada m = 1 (D = 0) yang tidak valid.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat fenomena lonjakan panjang periode pada bilangan tertentu</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Mencatat fenomena lonjakan panjang periode pada bilangan tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa beberapa D relatif kecil seperti 13, 19, dan 29 memiliki periode p = 5 atau p = 6.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa beberapa D relatif kecil seperti 13, 19, dan 29 memiliki periode p = 5 atau p = 6; Bandingkan D = 19 (p = 6) dan D = 26 (p = 1) untuk menghargai sensitivitas faktorisasi D; waspadai: Mengira D bilangan prima selalu menghasilkan periode genap atau selalu ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum berlaku batas atas klasik p(√D) kurang dari 2√D · ln(D) (lebih ketat: O(√D·ln D)), meski fluktuasinya besar (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan D = 19 (p = 6) dan D = 26 (p = 1) untuk menghargai sensitivitas faktorisasi D.</p>
  <h4>Contoh &amp; latihan</h4><p>√19 = [4; (2, 1, 3, 1, 2, 8)] (p=6), √29 = [5; (2, 1, 1, 2, 10)] (p=5), sedangkan √26 = [5; (10)] (p=1). Latihan: Bandingkan jumlah suku dalam √13 dan √16 (kuadrat sempurna).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan sifat tak monoton p(√D).</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penaksiran panjang periode di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira D bilangan prima selalu menghasilkan periode genap atau selalu ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengelompokkan D berdasarkan nilai p = 1, 2, 4, 5</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan mengelompokkan D berdasarkan nilai p = 1, 2, 4, 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun klasifikasi ringkas bagi nilai D di rentang 2 hingga 20.</p>
  <h4>Poin bahasan</h4><p>Menyusun klasifikasi ringkas bagi nilai D di rentang 2 hingga 20; Pisahkan empat kelompok: p = 1, p = 2, p = 4, dan p ≥ 5; waspadai: Memasukkan bilangan kuadrat 4, 9, 16 ke kelompok p = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan menonjolkan pola D = m² ± 1 dan D = m² + 2 dibanding bilangan lainnya (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan empat kelompok: p = 1, p = 2, p = 4, dan p ≥ 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Di rentang 2–20: p=1 {2,5,10,17}; p=2 {3,6,8,11,12,15,18,20}; p=4 {7,14}; p≥5 {13 (p=5), 19 (p=6)}. Latihan: Tambahkan D = 21 sampai D = 26 ke kelompok masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Rentang kecil 2 ≤ D ≤ 26.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum menghubungkan periode dengan persamaan Pell di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan bilangan kuadrat 4, 9, 16 ke kelompok p = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Hubungan periode dengan persamaan Pell</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan secara konkret bagaimana paritas panjang periode p(√D) menentukan ada tidaknya solusi x² − Dy² = −1.</p>

  <details>
  <summary><h3>A. Konvergen ujung periode p_(p−1)/q_(p−1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Konvergen ujung periode p_(p−1)/q_(p−1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa nilai p_(k−1)² − D·q_(k−1)² tepat sebelum suku 2a₀ muncul.</p>
  <h4>Poin bahasan</h4><p>Memeriksa nilai p_(k−1)² − D·q_(k−1)² tepat sebelum suku 2a₀ muncul; Gunakan indeks 0 untuk a₀, sehingga ujung periode pertama berada pada indeks k = p − 1; waspadai: Mengambil indeks p (termasuk 2a₀) alih-alih p − 1 sehingga nilai kuadrat meleset jauh.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap D bukan kuadrat, konvergen tepat di akhir blok periode pertama memenuhi p_(p−1)² − D·q_(p−1)² = (−1)^p (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan indeks 0 untuk a₀, sehingga ujung periode pertama berada pada indeks k = p − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √2 (p = 1), indeks p−1 = 0 memberi p₀/q₀ = 1/1 dengan 1² − 2·1² = −1. Pada √3 (p = 2), indeks p−1 = 1 memberi 2/1 dengan 2² − 3·1² = +1. Latihan: Cek nilai pada indeks p−1 = 3 untuk √7 (p = 4, p₃/q₃ = 8/3).</p>
  <h4>Batas Cakupan</h4><p>Pengantar langsung Buku 28 (Persamaan Pell).</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengamatan Bab 3.B dan Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil indeks p (termasuk 2a₀) alih-alih p − 1 sehingga nilai kuadrat meleset jauh.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa aturan paritas periode untuk Pell negatif (x² − Dy² = −1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Memeriksa aturan paritas periode untuk Pell negatif (x² − Dy² = −1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan syarat perlu dan cukup keberadaan solusi bulat x² − Dy² = −1.</p>
  <h4>Poin bahasan</h4><p>Menyimpulkan syarat perlu dan cukup keberadaan solusi bulat x² − Dy² = −1; Cek paritas p(√D): ganjil → solusi negatif ada; genap → hanya solusi +1; waspadai: Mencoba menyelesaikan x² − 7y² = −1 meski p(√7) = 4 genap.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Pell negatif x² − Dy² = −1 memiliki solusi bulat jika dan hanya jika panjang periode p(√D) ganjil (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek paritas p(√D): ganjil → solusi negatif ada; genap → hanya solusi +1.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 2 (p=1 ganjil): 1²−2·1² = −1; D = 5 (p=1 ganjil): 2²−5·1² = −1; D = 13 (p=5 ganjil): 18²−13·5² = 324−325 = −1! Latihan: Tentukan apakah x² − 14y² = −1 punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kriteria paritas periode tanpa penurunan rumus solusi umum Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan panjang periode Bab 6 langsung ke solvabilitas persamaan.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan x² − 7y² = −1 meski p(√7) = 4 genap.</p>
  </details>

  <details>
  <summary><h3>C. Menemukan solusi fundamental Pell positif dari periode ganjil</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Menemukan solusi fundamental Pell positif dari periode ganjil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa ketika p ganjil, solusi fundamental x² − Dy² = +1 berada di ujung periode kedua (indeks 2p − 1).</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa ketika p ganjil, solusi fundamental x² − Dy² = +1 berada di ujung periode kedua (indeks 2p − 1); Atau kuadratkan bilangan (x₁ + y₁√D)² untuk memperoleh solusi positif (x₁² + Dy₁², 2x₁y₁); waspadai: Mengira solusi (2, 1) pada D = 5 sudah merupakan solusi x² − 5y² = +1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p ganjil, p_(p−1)/q_(p−1) memberi solusi −1, sedangkan p_(2p−1)/q_(2p−1) memberi solusi positif fundamental +1 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Atau kuadratkan bilangan (x₁ + y₁√D)² untuk memperoleh solusi positif (x₁² + Dy₁², 2x₁y₁).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 5 (p = 1): solusi −1 adalah (2, 1); dikuadratkan menjadi (2+√5)² = 9 + 4√5 ⇒ 9² − 5·4² = 81 − 80 = +1. Latihan: Cari solusi positif (x, y) untuk x² − 10y² = 1 dari solusi −1 (3, 1).</p>
  <h4>Batas Cakupan</h4><p>Jembatan praktis menuju Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan kenapa dua putaran periode dibutuhkan saat p ganjil.</p>
  <h4>Kesalahan umum</h4><p>Mengira solusi (2, 1) pada D = 5 sudah merupakan solusi x² − 5y² = +1.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan dₖ dengan nilai |p_(k−1)² − D·q_(k−1)²|</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Mencatat hubungan dₖ dengan nilai |p_(k−1)² − D·q_(k−1)²|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan fakta bahwa nilai dₖ dalam algoritma tepat sama dengan |p_(k−1)² − D·q_(k−1)²|.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan fakta bahwa nilai dₖ dalam algoritma tepat sama dengan |p_(k−1)² − D·q_(k−1)²|; Gunakan identitas ini untuk memverifikasi konvergen tanpa mengalikan bilangan besar; waspadai: Lupa menyertakan tanda (−1)^k sehingga seluruh nilai dₖ tertulis positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas klasik menyatakan p_(k−1)² − D·q_(k−1)² = (−1)^k · dₖ untuk setiap k ≥ 1 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas ini untuk memverifikasi konvergen tanpa mengalikan bilangan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √7 (p = 4), nilai d₁..d₄ = (3, 2, 3, 1); akibatnya nilai p_(k−1)² − 7q_(k−1)² berturut-turut adalah −3, +2, −3, +1! Latihan: Prediksi nilai p₂² − 7q₂² dan cek memakai p₂/q₂ = 5/2.</p>
  <h4>Batas Cakupan</h4><p>Identitas ampuh untuk cek silang dua arah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tabel Bab 2 langsung ke tabel solusi Pell Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan tanda (−1)^k sehingga seluruh nilai dₖ tertulis positif.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari solusi +1 dan −1 dari tabel √13</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan mencari solusi +1 dan −1 dari tabel √13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan seluruh sifat Bab 7 pada D = 13 (p = 5 ganjil).</p>
  <h4>Poin bahasan</h4><p>Menerapkan seluruh sifat Bab 7 pada D = 13 (p = 5 ganjil); Hitung konvergen hingga indeks k = 4 (p₄/q₄ = 18/5) lalu cek 18² − 13·5²; waspadai: Menggunakan 11/3 (indeks 3) alih-alih 18/5 (indeks 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada D = 13, nilai p = 5 tergolong ganjil terkecil setelah {2, 5, 10} dengan solusi lebih besar dari angka satu digit (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konvergen hingga indeks k = 4 (p₄/q₄ = 18/5) lalu cek 18² − 13·5².</p>
  <h4>Contoh &amp; latihan</h4><p>18² = 324 dan 13·25 = 325, jadi 18² − 13·5² = −1! Dikuadratkan memberi (649, 180) dengan 649² − 13·180² = +1. Latihan: Verifikasi 649² − 13·180² dengan digit akhir terlebih dahulu.</p>
  <h4>Batas Cakupan</h4><p>Persiapan nyata sebelum solusi umum Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menguji ketelitian aritmetika pada periode p = 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan 11/3 (indeks 3) alih-alih 18/5 (indeks 4).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas cakupan Pell terhadap Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa batas cakupan Pell terhadap Buku 28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa Buku 27 fokus pada sifat periode, sedangkan rekursi solusi tak hingga menjadi milik Buku 28.</p>
  <h4>Poin bahasan</h4><p>Menegaskan bahwa Buku 27 fokus pada sifat periode, sedangkan rekursi solusi tak hingga menjadi milik Buku 28; Tandai setiap hasil di Buku 27 berhenti pada konvergen fundamental pertama; waspadai: Menuliskan rumus rekursi Pell penuh di dalam bab ini tanpa konteks periode.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan peran kurikulum menjaga agar pembahasan periode √D tetap mendalam tanpa mengulang teori rekursi Pell penuh (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai setiap hasil di Buku 27 berhenti pada konvergen fundamental pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Solusi lanjutan (xₙ, yₙ) untuk n ≥ 2 dari D = 13 dilanjutkan secara sistematis di Buku 28. Latihan: Sebutkan perbedaan utama peran tabel periode (Buku 27) dan tabel solusi Pell (Buku 28).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sesuai batas cakupan resmi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 27 secara rapi dengan Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan rumus rekursi Pell penuh di dalam bab ini tanpa konteks periode.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Pecahan lanjut murni periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas Teorema Galois: kapan suatu bilangan irasional kuadratik memiliki pecahan lanjut murni periodik tanpa suku pra-periode.</p>

  <details>
  <summary><h3>A. Pengertian irasional kuadratik tereduksi (reduced)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Pengertian irasional kuadratik tereduksi (reduced).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat agar α memiliki ekspansi [(a₀, a₁, …, a_(p−1))] sejak suku pertama.</p>
  <h4>Poin bahasan</h4><p>Merumuskan syarat agar α memiliki ekspansi [(a₀, a₁, …, a_(p−1))] sejak suku pertama; Cek dua pertidaksamaan: (1) α lebih dari 1, (2) −1 kurang dari α&#x27; kurang dari 0; waspadai: Mengira √2 sudah murni periodik padahal konjugatnya −√2 ≈ −1,414 kurang dari −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Galois menyatakan α irasional kuadratik punya pecahan lanjut murni periodik jika dan hanya jika α tereduksi: α lebih dari 1 dan konjugatnya memenuhi −1 kurang dari α&#x27; kurang dari 0 (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua pertidaksamaan: (1) α lebih dari 1, (2) −1 kurang dari α&#x27; kurang dari 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 1 + √2 ≈ 2,414: konjugatnya α&#x27; = 1 − √2 ≈ −0,414 berada di (−1, 0) → tereduksi! Ekspansinya murni periodik [(2)]. Latihan: Cek apakah 2 + √3 tereduksi.</p>
  <h4>Batas Cakupan</h4><p>Teorema inti pembeda murni periodik vs akhirnya periodik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi definisi awal Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira √2 sudah murni periodik padahal konjugatnya −√2 ≈ −1,414 kurang dari −1.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa transformasi a₀ + √D menjadi tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Memeriksa transformasi a₀ + √D menjadi tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa menambahkan a₀ = ⌊√D⌋ mengubah √D menjadi bilangan murni periodik.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan mengapa menambahkan a₀ = ⌊√D⌋ mengubah √D menjadi bilangan murni periodik; Geser √D ke kanan sebesar a₀ untuk menarik konjugat negatifnya masuk ke selang (−1, 0); waspadai: Menulis 1 + √3 = [(1, 2)] alih-alih [(2, 1)].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap D bukan kuadrat, α = ⌊√D⌋ + √D memenuhi α lebih dari 1 dan α&#x27; = ⌊√D⌋ − √D ∈ (−1, 0), sehingga selalu murni periodik (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser √D ke kanan sebesar a₀ untuk menarik konjugat negatifnya masuk ke selang (−1, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>√3 = [1; (1, 2)] tidak murni periodik, tetapi 1 + √3 = [(2, 1)] tepat murni periodik! Latihan: Tulis bentuk murni periodik dari 2 + √6 dan 3 + √10.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan secara aljabar asal suku penutup 2a₀.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat simetri Bab 5.D dengan Teorema Galois.</p>
  <h4>Kesalahan umum</h4><p>Menulis 1 + √3 = [(1, 2)] alih-alih [(2, 1)].</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kasus bilangan positif kurang dari 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menyimpulkan kasus bilangan positif kurang dari 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa jika 0 kurang dari β kurang dari 1 dan β&#x27; lebih dari 1, maka 1/β bersifat tereduksi.</p>
  <h4>Poin bahasan</h4><p>Mengetahui bahwa jika 0 kurang dari β kurang dari 1 dan β&#x27; lebih dari 1, maka 1/β bersifat tereduksi; Untuk α = √D − a₀ ∈ (0, 1), ambil 1/α yang lebih dari 1 dan memiliki konjugat di (−1, 0); waspadai: Mengira suku awal 0 membatalkan sifat murni periodik ekornya.</p>
  <h4>Definisi &amp; notasi</h4><p>Resiprokal 1/β menghasilkan pecahan lanjut murni periodik yang diawali 0 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk α = √D − a₀ ∈ (0, 1), ambil 1/α yang lebih dari 1 dan memiliki konjugat di (−1, 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = √2 − 1 ≈ 0,414, kebalikannya 1/α = √2 + 1 = [(2)] tepat murni periodik. Latihan: Periksa apakah α = √5 − 2 memiliki kebalikan tereduksi.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus pergeseran indeks satu langkah.</p>
  <h4>Keterkaitan</h4><p>Membantu memahami mengapa periode √D selalu mulai tepat pada indeks 1 (a₁).</p>
  <h4>Kesalahan umum</h4><p>Mengira suku awal 0 membatalkan sifat murni periodik ekornya.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan invers konjugat dan periode terbalik</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Mencatat hubungan invers konjugat dan periode terbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat rumus indah Galois: −1/α&#x27; = [(a_(p−1), …, a₁, a₀)].</p>
  <h4>Poin bahasan</h4><p>Melihat rumus indah Galois: −1/α&#x27; = [(a_(p−1), …, a₁, a₀)]; Gunakan fakta ini untuk menguji ulang apakah ekspansi murni periodik Anda konsisten; waspadai: Lupa menyertakan tanda minus pada −1/α&#x27; sehingga hasilnya negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika α = [(a₀, a₁, …, a_(p−1))] tereduksi, maka −1/α&#x27; juga tereduksi dan memiliki urutan periode persis terbalik (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta ini untuk menguji ulang apakah ekspansi murni periodik Anda konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 1 + √3 = [(2, 1)], konjugat α&#x27; = 1 − √3, maka −1/α&#x27; = 1/(√3 − 1) = (√3 + 1)/2 = [(1, 2)] — tepat kebalikan dari (2, 1)! Latihan: Hitung −1/α&#x27; untuk α = [(3, 1)].</p>
  <h4>Batas Cakupan</h4><p>Rumus elegan teori pecahan lanjut klasik.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 5.D secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan tanda minus pada −1/α&#x27; sehingga hasilnya negatif.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengulangan murni periodik pada contoh (√13 + 3)/2</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa pengulangan murni periodik pada contoh (√13 + 3)/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji sifat tereduksi pada pecahan kuadratik berpenyebut 2.</p>
  <h4>Poin bahasan</h4><p>Menguji sifat tereduksi pada pecahan kuadratik berpenyebut 2; Hitung nilai desimal kasar β dan β&#x27; untuk memverifikasi kedua pertidaksamaan Galois; waspadai: Menyederhanakan tanda konjugat secara salah menjadi (−3 − √13)/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan β = (a + √D)/b tereduksi tepat saat β lebih dari 1 dan −1 kurang dari (a − √D)/b kurang dari 0 (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai desimal kasar β dan β&#x27; untuk memverifikasi kedua pertidaksamaan Galois.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk β = (√13 + 3)/2 ≈ 3,303: konjugatnya β&#x27; = (3 − √13)/2 ≈ −0,303 ∈ (−1, 0) → tereduksi! Ekspansinya adalah [(3)] (periode minimum p = 1). Latihan: Cek apakah (√5 + 1)/2 dan (√7 + 2)/3 tereduksi.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum membahas dualitas kuadrat Bab 9.</p>
  <h4>Keterkaitan</h4><p>Memperluas contoh melampaui √D murni.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan tanda konjugat secara salah menjadi (−3 − √13)/2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tafsiran dualitas kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum Teorema Lagrange: himpunan bilangan irasional kuadratik berkorespondensi tepat satu-satu dengan himpunan pecahan lanjut akhirnya periodik.</p>

  <details>
  <summary><h3>A. Dua arah Teorema Lagrange</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Dua arah Teorema Lagrange.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami arah mudah (periodik ⇒ akar kuadrat) dan arah lanjut (akar kuadrat ⇒ periodik).</p>
  <h4>Poin bahasan</h4><p>Memahami arah mudah (periodik ⇒ akar kuadrat) dan arah lanjut (akar kuadrat ⇒ periodik); Arah balik selalu memakai substitusi ekor y = [(b₁, …, bₚ)] membentuk persamaan kuadrat; waspadai: Mengira akar pangkat tiga seperti ∛2 juga memiliki pecahan lanjut akhirnya periodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Lagrange menyatakan α adalah irasional kuadratik atas ℚ jika dan hanya jika ekspansi pecahan lanjut sederhananya akhirnya periodik (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Arah balik selalu memakai substitusi ekor y = [(b₁, …, bₚ)] membentuk persamaan kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>α = [1; (1, 2)] memenuhi α² − 3 = 0 (derajat 2 atas ℚ). Sebaliknya setiap akar positif persamaan ax² + bx + c = 0 (a,b,c ∈ ℤ, diskriminan bukan kuadrat) pasti menghasilkan ekspansi akhirnya periodik. Latihan: Bentuk persamaan kuadrat berkoefisien bulat untuk α = [2; (1, 3)].</p>
  <h4>Batas Cakupan</h4><p>Pengantar konseptual; bukti arah penuh mengandalkan batas diskriminan.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh hasil Bab 1 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira akar pangkat tiga seperti ∛2 juga memiliki pecahan lanjut akhirnya periodik.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa mengapa ∛2 bukan periodik</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Memeriksa mengapa ∛2 bukan periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kontraposisi Teorema Lagrange untuk membuktikan ekspansi ∛2 tidak pernah berulang.</p>
  <h4>Poin bahasan</h4><p>Menggunakan kontraposisi Teorema Lagrange untuk membuktikan ekspansi ∛2 tidak pernah berulang; Tunjukkan bahwa ekspansi akhirnya periodik selalu menghasilkan polinomial berderajat ≤ 2 atas ℚ; waspadai: Berharap menemukan blok berulang ∛2 hanya dengan memperpanjang perhitungan hingga 100 suku.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena ∛2 berderajat aljabar 3 atas ℚ (bukan derajat 2), ekspansi pecahan lanjutnya mustahil akhirnya periodik (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan bahwa ekspansi akhirnya periodik selalu menghasilkan polinomial berderajat ≤ 2 atas ℚ.</p>
  <h4>Contoh &amp; latihan</h4><p>Andai ∛2 akhirnya periodik, maka ia akar persamaan kuadrat rasional — bertentangan dengan fakta polinomial minimal x³ − 2 tak tereduksi berderajat 3. Latihan: Gunakan argumen sama untuk menyimpulkan π tidak akhirnya periodik.</p>
  <h4>Batas Cakupan</h4><p>Contoh kontraposisi elegan.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas kuasa Teorema Lagrange.</p>
  <h4>Kesalahan umum</h4><p>Berharap menemukan blok berulang ∛2 hanya dengan memperpanjang perhitungan hingga 100 suku.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan diskriminan tetap sepanjang ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Menyimpulkan diskriminan tetap sepanjang ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa seluruh ekor αₖ = (√D + mₖ)/dₖ memiliki nilai diskriminan D yang persis sama.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa seluruh ekor αₖ = (√D + mₖ)/dₖ memiliki nilai diskriminan D yang persis sama; Periksa apakah setiap pecahan antara αₖ tetap berbentuk (√D + mₖ)/dₖ dengan D konstan; waspadai: Mengira D ikut berubah saat menyederhanakan penyebut rasional.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam transformasi pecahan lanjut kuadratik, bentuk kuadratik berubah tetapi diskriminannya bersifat invarian (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap pecahan antara αₖ tetap berbentuk (√D + mₖ)/dₖ dengan D konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √7, seluruh ekor α₁=(√7+2)/3, α₂=(√7+1)/2, α₃=(√7+2)/3 mempertahankan D = 7. Latihan: Tulis α₁ dan α₂ untuk √11 dan cek kesamaan D.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan dualitas struktur kuadrat tanpa bahasa bentuk biner penuh.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas (mₖ, dₖ) di Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira D ikut berubah saat menyederhanakan penyebut rasional.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat korespondensi suku awal vs ekor</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Mencatat korespondensi suku awal vs ekor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan jumlah suku pra-periode (bagian tak berulang) dari panjang periode (bagian berulang).</p>
  <h4>Poin bahasan</h4><p>Membedakan jumlah suku pra-periode (bagian tak berulang) dari panjang periode (bagian berulang); Tandai secara visual garis pemisah antara suku pra-periode dan tanda kurung periode; waspadai: Menggeser titik mulai periode terlalu cepat atau terlalu lambat.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang pra-periode bernilai 0 tepat untuk bilangan tereduksi (Bab 8); untuk √D murni panjang pra-periode selalu 1 (yaitu a₀) (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai secara visual garis pemisah antara suku pra-periode dan tanda kurung periode.</p>
  <h4>Contoh &amp; latihan</h4><p>√14 = [3; (1, 2, 1, 6)] memiliki pra-periode [3] (panjang 1) dan periode (1, 2, 1, 6) (panjang 4). Latihan: Sebutkan pra-periode dan periode dari 5 + √14.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan pembacaan struktur.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 12.A–B.</p>
  <h4>Kesalahan umum</h4><p>Menggeser titik mulai periode terlalu cepat atau terlalu lambat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengubah persamaan kuadrat ke bentuk periodik</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan mengubah persamaan kuadrat ke bentuk periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah akar positif persamaan kuadrat sederhana x² − 4x − 1 = 0 menjadi pecahan lanjut periodik.</p>
  <h4>Poin bahasan</h4><p>Mengubah akar positif persamaan kuadrat sederhana x² − 4x − 1 = 0 menjadi pecahan lanjut periodik; Sederhanakan akar positifnya terlebih dahulu sebelum memulai langkah m₀, d₀, a₀; waspadai: Salah mengambil akar negatif yang tidak memenuhi kondisi suku positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Selesaikan memakai rumus ABC untuk memperoleh bentuk (a + √D)/b, lalu terapkan algoritma integer Bab 2 (Silverman, 2012, Bab 39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan akar positifnya terlebih dahulu sebelum memulai langkah m₀, d₀, a₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Akar positif x² − 4x − 1 = 0 adalah 2 + √5 = [(4)] (langsung tereduksi karena konjugat 2 − √5 ≈ −0,236 ∈ (−1, 0)!). Latihan: Cari ekspansi periodik akar positif dari x² − 6x + 2 = 0.</p>
  <h4>Batas Cakupan</h4><p>Contoh terpadu derajat 2 umum.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum pemisahan kuadrat vs bukan kuadrat di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah mengambil akar negatif yang tidak memenuhi kondisi suku positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Membedakan kuadrat dan bukan kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai panjang dan sifat ekspansi pecahan lanjut untuk membedakan bilangan kuadrat sempurna dari bukan kuadrat.</p>

  <details>
  <summary><h3>A. Ekspansi √D ketika D merupakan kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Ekspansi √D ketika D merupakan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa algoritma langsung berhenti pada langkah k = 0 dengan ekspansi [a₀].</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa algoritma langsung berhenti pada langkah k = 0 dengan ekspansi [a₀]; Selalu periksa a₀² = D sebelum memulai langkah iterasi k = 1; waspadai: Memasukkan D kuadrat sempurna ke rumus rekursi sehingga memicu d₁ = (D − a₀²) = 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika D = m², maka √D = m rasional sehingga sisanya tepat 0 dan tidak ada periode berulang (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa a₀² = D sebelum memulai langkah iterasi k = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 49: a₀ = ⌊√49⌋ = 7, lalu 49 − 7² = 0 → berhenti, hasil [7]. Latihan: Uji D = 121, 144, dan 150 sebelum memulai rekursi.</p>
  <h4>Batas Cakupan</h4><p>Cek awal wajib agar tidak terjadi pembagian oleh nol (d₁ = 0).</p>
  <h4>Keterkaitan</h4><p>Menjaga keamanan algoritma Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan D kuadrat sempurna ke rumus rekursi sehingga memicu d₁ = (D − a₀²) = 0.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa gejala pembagian oleh nol saat D kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa gejala pembagian oleh nol saat D kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa D − m₁² = 0 menjadi penanda otomatis bahwa √D adalah bilangan bulat.</p>
  <h4>Poin bahasan</h4><p>Menyadari bahwa D − m₁² = 0 menjadi penanda otomatis bahwa √D adalah bilangan bulat; Gunakan cek &#x27;if a₀·a₀ == D: stop&#x27; pada alur kerja manual maupun skrip; waspadai: Mengira munculnya sisa 0 menandakan periode berpanjang 0 tanpa menyimpulkan D kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan D − mₖ² = 0 hanya mungkin terjadi jika D = mₖ² berupa kuadrat sempurna (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cek &#x27;if a₀·a₀ == D: stop&#x27; pada alur kerja manual maupun skrip.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 64, a₀ = 8 dan D − a₀² = 0 langsung menghentikan perhitungan di [8]. Latihan: Berapa nilai pembagi d₁ jika Anda lupa menghentikan algoritma pada D = 81?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan error algoritma.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan umum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira munculnya sisa 0 menandakan periode berpanjang 0 tanpa menyimpulkan D kuadrat.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan rasionalitas √D lewat periode</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan rasionalitas √D lewat periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai Teorema Lagrange untuk menyimpulkan bahwa √D irasional tepat ketika D bukan kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Memakai Teorema Lagrange untuk menyimpulkan bahwa √D irasional tepat ketika D bukan kuadrat sempurna; Cukup tunjukkan D terjepit di antara dua kuadrat berurutan: m² kurang dari D kurang dari (m+1)²; waspadai: Mengira bilangan bukan kuadrat seperti √12 bisa disederhanakan menjadi bilangan rasional karena memuat faktor 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika D bukan kuadrat, algoritma (mₖ, dₖ) selalu memiliki dₖ ≥ 1 dan berakhir pada siklus periodik sehingga √D pasti irasional (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup tunjukkan D terjepit di antara dua kuadrat berurutan: m² kurang dari D kurang dari (m+1)².</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 4² = 16 kurang dari 19 kurang dari 25 = 5², √19 bukan bilangan bulat sehingga ekspansinya periodik (p = 6) dan √19 irasional. Latihan: Tentukan m sehingga m² kurang dari D kurang dari (m+1)² untuk D = 50 dan D = 77.</p>
  <h4>Batas Cakupan</h4><p>Hubungan langsung dengan irasionalitas Buku 02 Bab 17.A.</p>
  <h4>Keterkaitan</h4><p>Menjembatani sudut pandang faktorisasi prima dan pecahan lanjut.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan bukan kuadrat seperti √12 bisa disederhanakan menjadi bilangan rasional karena memuat faktor 4.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan sifat faktor kuadrat di dalam D</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat hubungan sifat faktor kuadrat di dalam D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa meski √12 = 2√3, bentuk pecahan lanjut √12 tetap berbeda dari 2× pecahan lanjut √3.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa meski √12 = 2√3, bentuk pecahan lanjut √12 tetap berbeda dari 2× pecahan lanjut √3; Bandingkan langsung ekspansi √3 dan √12 (jangan mengalikan suku!); waspadai: Mengalikan seluruh suku pecahan lanjut dengan k untuk menaksir k√D.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian dengan bilangan bulat tidak sekadar mengalikan suku-suku pecahan lanjut, melainkan membentuk periode baru yang masih memenuhi sifat simetri (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan langsung ekspansi √3 dan √12 (jangan mengalikan suku!).</p>
  <h4>Contoh &amp; latihan</h4><p>√3 = [1; (1, 2)], sedangkan √12 = [3; (2, 6)] (bukan [2; (2, 4)]!). Latihan: Bandingkan √2 = [1; (2)] dengan √8 = [2; (1, 4)].</p>
  <h4>Batas Cakupan</h4><p>Meluruskan salah kaprah linearitas pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengamatan keluarga Bab 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh suku pecahan lanjut dengan k untuk menaksir k√D.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyaring bilangan kuadrat di antara D = 20..40</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan menyaring bilangan kuadrat di antara D = 20..40.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji cepat 21 bilangan untuk memisahkan yang berhenti di [a₀] vs yang berperiode.</p>
  <h4>Poin bahasan</h4><p>Menguji cepat 21 bilangan untuk memisahkan yang berhenti di [a₀] vs yang berperiode; Tandai kuadrat sempurna terlebih dahulu sebelum menyusun tabel ekspansi; waspadai: Melupakan 25 atau 36 sehingga menghitung rekursi yang terhenti oleh 0.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rentang 20–40 terdapat tepat dua kuadrat sempurna yaitu 25 = 5² dan 36 = 6² (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai kuadrat sempurna terlebih dahulu sebelum menyusun tabel ekspansi.</p>
  <h4>Contoh &amp; latihan</h4><p>25 → [5]; 36 → [6]; sementara 26 → [5; (10)] dan 37 → [6; (12)]. Latihan: Tentukan kuadrat sempurna di antara 41 dan 70.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyaringan cepat.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan tabel periode Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan 25 atau 36 sehingga menghitung rekursi yang terhenti oleh 0.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran batas a₀ untuk D besar</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa kewajaran batas a₀ untuk D besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan nilai awal a₀ = ⌊√D⌋ selalu memenuhi a₀² ≤ D kurang dari (a₀ + 1)².</p>
  <h4>Poin bahasan</h4><p>Memastikan nilai awal a₀ = ⌊√D⌋ selalu memenuhi a₀² ≤ D kurang dari (a₀ + 1)²; Uji balik dua kuadrat: a₀² ≤ D dan (a₀+1)² lebih dari D; waspadai: Membulatkan √95 ≈ 9,75 ke atas menjadi a₀ = 10 alih-alih lantai 9.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu kesalahan memilih a₀ membuat seluruh barisan (mₖ, dₖ, aₖ) melenceng sejak langkah pertama (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik dua kuadrat: a₀² ≤ D dan (a₀+1)² lebih dari D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk D = 95: 9² = 81 ≤ 95 kurang dari 100 = 10², jadi a₀ = 9 (bukan 10). Latihan: Tentukan a₀ yang sah untuk D = 120 dan D = 195.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum menyusun tabel referensi Bab 11.</p>
  <h4>Keterkaitan</h4><p>Prosedur cek wajib sebelum Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan √95 ≈ 9,75 ke atas menjadi a₀ = 10 alih-alih lantai 9.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel periode akar kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun tabel referensi ringkas bentuk pecahan lanjut periodik dan panjang periode p(√D) untuk D = 2 hingga D = 20.</p>

  <details>
  <summary><h3>A. Merumuskan kolom bilangan, a₀, periode, dan p</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Merumuskan kolom bilangan, a₀, periode, dan p.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan struktur tabel acuan yang jelas agar mudah dicari dan dicek silang.</p>
  <h4>Poin bahasan</h4><p>Menyiapkan struktur tabel acuan yang jelas agar mudah dicari dan dicek silang; Susun 5 kolom: D | a₀ | Bentuk Periodik | p | Pell −1?; waspadai: Menghilangkan kolom a₀ sehingga nilai 2a₀ penutup periode sulit dicek.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel operasional memuat nilai D, suku awal a₀, blok periode lengkap hingga 2a₀, panjang periode p, serta paritas p (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 5 kolom: D | a₀ | Bentuk Periodik | p | Pell −1?.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: 7 | 2 | [2; (1, 1, 1, 4)] | 4 | Tidak. Latihan: Rancang baris kosong serupa untuk D = 21 sampai D = 23.</p>
  <h4>Batas Cakupan</h4><p>Kerangka referensi satu halaman.</p>
  <h4>Keterkaitan</h4><p>Merangkum hasil Bab 2 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan kolom a₀ sehingga nilai 2a₀ penutup periode sulit dicek.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan bentuk periode dengan notasi kurung konsisten</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Menuliskan bentuk periode dengan notasi kurung konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan seluruh baris memakai pemisah koma dan tanda kurung seragam.</p>
  <h4>Poin bahasan</h4><p>Memastikan seluruh baris memakai pemisah koma dan tanda kurung seragam; Tutup selalu blok periode tepat pada angka 2a₀; waspadai: Menulis titik-titik tanpa kurung atau mengulang blok dua kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi [a₀; (a₁, …, aₚ)] memisahkan suku pra-periode dari blok berulang tanpa keraguan (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup selalu blok periode tepat pada angka 2a₀.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh blok D = 11–14: 11 → [3; (3, 6)]; 12 → [3; (2, 6)]; 13 → [3; (1, 1, 1, 1, 6)]; 14 → [3; (1, 2, 1, 6)]. Latihan: Tulis dalam notasi baku ekspansi D = 15 dan D = 17.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keseragaman notasi.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah baca awal pengulangan di Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menulis titik-titik tanpa kurung atau mengulang blok dua kali.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lengkap D = 2 sampai D = 10</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian lengkap D = 2 sampai D = 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan delapan baris non-kuadrat pertama secara utuh beserta paritas periode.</p>
  <h4>Poin bahasan</h4><p>Menampilkan delapan baris non-kuadrat pertama secara utuh beserta paritas periode; Lewati kuadrat sempurna 4 dan 9 (ditandai &#x27;[2]&#x27; dan &#x27;[3]&#x27; bila disertakan); waspadai: Menulis panjang periode D = 7 sebagai 3 karena lupa menghitung suku penutup 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengecekan tiga sifat langsung terlihat: akhir 2a₀, palindrom dalam, dan paritas p (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lewati kuadrat sempurna 4 dan 9 (ditandai &#x27;[2]&#x27; dan &#x27;[3]&#x27; bila disertakan).</p>
  <h4>Contoh &amp; latihan</h4><p>2→[1; (2)](p=1); 3→[1; (1, 2)](p=2); 5→[2; (4)](p=1); 6→[2; (2, 4)](p=2); 7→[2; (1, 1, 1, 4)](p=4); 8→[2; (1, 4)](p=2); 10→[3; (6)](p=1). Latihan: Lengkapi baris D = 18 dan D = 19.</p>
  <h4>Batas Cakupan</h4><p>Acuan utama seluruh latihan buku.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis panjang periode D = 7 sebagai 3 karena lupa menghitung suku penutup 4.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel memakai uji palindrom dan 2a₀</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa hasil tabel memakai uji palindrom dan 2a₀.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi keakuratan seluruh baris tabel dengan dua cek visual cepat.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi keakuratan seluruh baris tabel dengan dua cek visual cepat; Cek satu per satu baris dari atas ke bawah sebelum dipakai untuk menghitung Pell; waspadai: Tidak mencocokkan apakah suku terakhir tepat sama dengan dua kali suku pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris √D wajib berakhir 2a₀ dan bagian dalamnya harus palindrom (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek satu per satu baris dari atas ke bawah sebelum dipakai untuk menghitung Pell.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris √14 = [3; (1, 2, 1, 6)]: akhir = 6 = 2·3 (lolos), dalam = (1, 2, 1) palindrom (lolos). Latihan: Audit klaim baris √19 = [4; (2, 1, 3, 2, 1, 8)].</p>
  <h4>Batas Cakupan</h4><p>Standar kendali mutu tabel.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah salin sebelum Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencocokkan apakah suku terakhir tepat sama dengan dua kali suku pertama.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengulangan tabel untuk D = 17, 18, 19, 20</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa pengulangan tabel untuk D = 17, 18, 19, 20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperpanjang tabel referensi hingga batas D = 20 dengan cek lengkap.</p>
  <h4>Poin bahasan</h4><p>Memperpanjang tabel referensi hingga batas D = 20 dengan cek lengkap; Gunakan rumus keluarga m²+1 untuk 17, m²+2 untuk 18, dan algoritma (m, d) untuk 19 serta 20; waspadai: Mengira √20 memiliki p = 1 karena dekat dengan 16.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat baris ini memuat sekaligus contoh p = 1 (17), p = 2 (18 dan 20), dan p = 6 (19) (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus keluarga m²+1 untuk 17, m²+2 untuk 18, dan algoritma (m, d) untuk 19 serta 20.</p>
  <h4>Contoh &amp; latihan</h4><p>17→[4; (8)](p=1); 18→[4; (4, 8)](p=2); 19→[4; (2, 1, 3, 1, 2, 8)](p=6); 20→[4; (2, 8)](p=2). Latihan: Periksa apakah ada solusi x² − Dy² = −1 untuk keempat nilai D tersebut.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum bedah kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju latihan panjang Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira √20 memiliki p = 1 karena dekat dengan 16.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling sering saat mencari, membaca, dan menulis periode pecahan lanjut beserta cara memperbaikinya.</p>

  <details>
  <summary><h3>A. Salah menandai awal pengulangan periode</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Salah menandai awal pengulangan periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan risiko memasukkan a₀ ke dalam blok periode atau memulai periode di a₂.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan risiko memasukkan a₀ ke dalam blok periode atau memulai periode di a₂; Periksa posisi tanda kurung buka &#x27;(&#x27; harus berada tepat setelah titik koma &#x27;;&#x27;; waspadai: Mengecek pengulangan angka aₖ tanpa memantau pasangan keadaan (mₖ, dₖ).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk √D murni, blok periode selalu dimulai tepat di indeks 1 (suku a₁) dan berakhir tepat di aₚ = 2a₀ (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa posisi tanda kurung buka &#x27;(&#x27; harus berada tepat setelah titik koma &#x27;;&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Benar: √3 = [1; (1, 2)]. Salah: [(1, 1, 2)] atau [1; 1, (2, 1)]. Latihan: Perbaiki penulisan salah √7 = [2; 1, (1, 1, 4, 1)].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan posisi mulai periode.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin notasi Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mengecek pengulangan angka aₖ tanpa memantau pasangan keadaan (mₖ, dₖ).</p>
  </details>

  <details>
  <summary><h3>B. Mengabaikan suku awal sebelum periode</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Mengabaikan suku awal sebelum periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan dampak fatal menghilangkan pra-periode a₀ saat mengubah ekspansi kembali ke nilai numerik.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan dampak fatal menghilangkan pra-periode a₀ saat mengubah ekspansi kembali ke nilai numerik; Periksa nilai taksiran awal: harus sama dengan a₀ + 1/a₁; waspadai: Menyamakan nilai ekor murni periodik dengan nilai bilangan awal.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk √D, suku a₀ adalah bagian bulat ⌊√D⌋ yang wajib berada di luar kurung periode (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai taksiran awal: harus sama dengan a₀ + 1/a₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika menulis [(2)] untuk √2, nilainya menjadi 1 + √2 ≈ 2,414 (meleset tepat +1 dari √2!). Latihan: Hitung selisih nilai jika suku awal 3 pada √10 = [3; (6)] dihilangkan.</p>
  <h4>Batas Cakupan</h4><p>Khusus kesalahan transkripsi pra-periode.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketepatan konversi balik Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan nilai ekor murni periodik dengan nilai bilangan awal.</p>
  </details>

  <details>
  <summary><h3>C. Salah menghitung suku tengah pada algoritma (mₖ, dₖ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Salah menghitung suku tengah pada algoritma (mₖ, dₖ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi kesalahan aritmetika seperti lupa mengurangi mₖ pada m_(k+1) = dₖ·aₖ − mₖ.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi kesalahan aritmetika seperti lupa mengurangi mₖ pada m_(k+1) = dₖ·aₖ − mₖ; Jadikan syarat keterbagian dₖ | (D − m_(k+1)²) sebagai alarm wajib pada tiap baris tabel; waspadai: Melanjutkan pembulatan pecahan dₖ ke bilangan bulat terdekat saat dₖ tidak habis membagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Salah satu ciri khas salah hitung tengah adalah d_(k+1) tidak habis membagi (D − m_(k+1)²) (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jadikan syarat keterbagian dₖ | (D − m_(k+1)²) sebagai alarm wajib pada tiap baris tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 13 (a₀ = 3), setelah k=1 (m=3, d=4, a=1), jika lupa mengurangi m₁=3 dan menulis m₂=4, maka (13 − 16)/4 = −3/4 (pecahan → langsung ketahuan salah!). Nilai benar m₂ = 4·1 − 3 = 1, d₂ = (13−1)/4 = 3. Latihan: Perbaiki baris salah m₂ = 5 pada D = 14.</p>
  <h4>Batas Cakupan</h4><p>Prosedur deteksi error instan.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi ekspansi panjang di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan pembulatan pecahan dₖ ke bilangan bulat terdekat saat dₖ tidak habis membagi.</p>
  </details>

  <details>
  <summary><h3>D. Protokol tiga langkah memperbaiki ekspansi yang rusak</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Protokol tiga langkah memperbaiki ekspansi yang rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun urutan perbaikan: cek D bukan kuadrat, cek keterbagian dₖ, dan cek palindrom + akhir 2a₀.</p>
  <h4>Poin bahasan</h4><p>Menyusun urutan perbaikan: cek D bukan kuadrat, cek keterbagian dₖ, dan cek palindrom + akhir 2a₀; Telusuri baris dari k = 1 sampai menemukan baris pertama yang melanggar dₖ | (D − m_(k+1)²); waspadai: Menghapus seluruh pekerjaan dan mulai ulang tanpa mengecek baris mana yang salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit sistematis menangkap 99% salah hitung manual tanpa harus mengulang seluruh tabel dari awal (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri baris dari k = 1 sampai menemukan baris pertama yang melanggar dₖ | (D − m_(k+1)²).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika hasil √14 keluar [3; (1, 2, 2, 6)], uji palindrom langsung gagal di indeks 3 (2 ≠ 1); lacak ulang k = 3 untuk mengembalikannya menjadi (1, 2, 1, 6). Latihan: Audit klaim √11 = [3; (2, 6)].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada debugging manual.</p>
  <h4>Keterkaitan</h4><p>Menutup celah error sebelum latihan intensif Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Menghapus seluruh pekerjaan dan mulai ulang tanpa mengecek baris mana yang salah.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat log kesalahan berulang pada buku kerja</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat log kesalahan berulang pada buku kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpan catatan kecil jenis kekeliruan yang paling sering terjadi saat menghitung periode panjang.</p>
  <h4>Poin bahasan</h4><p>Menyimpan catatan kecil jenis kekeliruan yang paling sering terjadi saat menghitung periode panjang; Catat 3 butir: nilai D, indeks k salah, dan penyebab (misal salah tanda minus); waspadai: Menyalin hasil akhir teman tanpa menguji balik dₖ | (D − m²).</p>
  <h4>Definisi &amp; notasi</h4><p>Refleksi singkat atas pola salah hitung mempercepat ketelitian di periode p ≥ 6 (Silverman, 2012, Bab 39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat 3 butir: nilai D, indeks k salah, dan penyebab (misal salah tanda minus).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh catatan: &#x27;D = 13, k = 2: lupa kurangi m₁ pada rumus d·a − m; solusi: tulis rumus di atas kolom.&#x27; Latihan: Catat satu cek cepat pribadi untuk mencegah lupa nilai a₀.</p>
  <h4>Batas Cakupan</h4><p>Kebiasaan kendali mutu belajar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum latihan intensif Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil akhir teman tanpa menguji balik dₖ | (D − m²).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan periode akar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah untuk menghitung ekspansi periodik √5, √6, √13, √14, serta soal campuran.</p>

  <details>
  <summary><h3>A. Soal periode akar lima dan keluarga m² + 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal periode akar lima dan keluarga m² + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantapkan ekspansi √5 = [2; (4)] beserta uji dua suku awal dan nilai konvergen.</p>
  <h4>Poin bahasan</h4><p>Memantapkan ekspansi √5 = [2; (4)] beserta uji dua suku awal dan nilai konvergen; Hitung tabel (m, d, a) serta 3 konvergen pertama p₀/q₀, p₁/q₁, p₂/q₂; waspadai: Menulis nilai 9² − 5·4² sebagai −1 karena lupa tanda bergantian.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan a₀ = 2 dan d₁ = 5 − 4 = 1, diperoleh a₁ = ⌊(2+2)/1⌋ = 4 = 2a₀ (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tabel (m, d, a) serta 3 konvergen pertama p₀/q₀, p₁/q₁, p₂/q₂.</p>
  <h4>Contoh &amp; latihan</h4><p>√5 = [2; (4)] dengan konvergen awal 2/1 (4−5=−1), 9/4 (81−80=+1), 38/17 (1444−1445=−1). Latihan: Lakukan hal sama untuk √10 dan √17.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada periode p = 1.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 3.E secara mandiri.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai 9² − 5·4² sebagai −1 karena lupa tanda bergantian.</p>
  </details>

  <details>
  <summary><h3>B. Soal periode akar enam dan keluarga m² + 2</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal periode akar enam dan keluarga m² + 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memantapkan ekspansi √6 = [2; (2, 4)] berpanjang periode 2.</p>
  <h4>Poin bahasan</h4><p>Memantapkan ekspansi √6 = [2; (2, 4)] berpanjang periode 2; Susun tabel (m, d, a) lengkap lalu uji balik nilai ekor y = [(2, 4)]; waspadai: Lupa membagi 6 − 4 = 2 oleh d₀ = 1 lalu salah menulis a₁ = 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk D = 6, m₁=2, d₁=2, a₁=2, lalu m₂=2, d₂=1, a₂=4 = 2a₀ (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel (m, d, a) lengkap lalu uji balik nilai ekor y = [(2, 4)].</p>
  <h4>Contoh &amp; latihan</h4><p>√6 = [2; (2, 4)]; konvergen awal: 2/1 (−2), 5/2 (+1), 22/9 (−2), 49/20 (+1). Latihan: Hitung ekspansi dan 3 konvergen pertama untuk √11.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada periode p = 2.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4.D secara mandiri.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi 6 − 4 = 2 oleh d₀ = 1 lalu salah menulis a₁ = 4.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran akar tujuh, tiga belas, dan empat belas</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran akar tujuh, tiga belas, dan empat belas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan periode menengah (p = 4 dan p = 5) menggunakan tabel empat kolom.</p>
  <h4>Poin bahasan</h4><p>Melatih perhitungan periode menengah (p = 4 dan p = 5) menggunakan tabel empat kolom; Catat mₖ, dₖ, aₖ di tiap langkah dan pastikan dₖ selalu bulat; waspadai: Melewatkan langkah ketika aₖ bernilai 1 berulang empat kali pada √13.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga bilangan ini masing-masing melatih uji palindrom genap (p = 4) dan ganjil (p = 5) (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat mₖ, dₖ, aₖ di tiap langkah dan pastikan dₖ selalu bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Hasil acuan: √7 = [2; (1, 1, 1, 4)] (p=4); √13 = [3; (1, 1, 1, 1, 6)] (p=5); √14 = [3; (1, 2, 1, 6)] (p=4). Latihan: Susun tabel empat kolom penuh untuk √13 dan √14.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada periode panjang menengah.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa menghadapi latihan pemeriksaan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan langkah ketika aₖ bernilai 1 berulang empat kali pada √13.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan cek silang nilai dₖ</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan cek silang nilai dₖ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kunci verifikasi berupa barisan (mₖ, dₖ) lengkap untuk soal C.</p>
  <h4>Poin bahasan</h4><p>Menyediakan kunci verifikasi berupa barisan (mₖ, dₖ) lengkap untuk soal C; Bandingkan barisan dₖ Anda terhadap pola simetris Bab 5.B; waspadai: Hanya mencocokkan daftar angka aₖ tanpa memeriksa baris dₖ.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek barisan dₖ memastikan tidak ada lompatan atau salah hitung tersembunyi di tengah periode (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan barisan dₖ Anda terhadap pola simetris Bab 5.B.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √13: d₁..d₅ = (4, 3, 3, 4, 1) — simetris sempurna! Untuk √14: d₁..d₄ = (5, 2, 5, 1) — simetris sempurna! Latihan: Tulis barisan d₁..d₄ untuk √7.</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan daftar angka aₖ tanpa memeriksa baris dₖ.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menemukan periode dari D = 19 (p = 6)</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan menemukan periode dari D = 19 (p = 6).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menantang ketelitian perhitungan manual pada periode terpanjang di bawah D = 20.</p>
  <h4>Poin bahasan</h4><p>Menantang ketelitian perhitungan manual pada periode terpanjang di bawah D = 20; Jalankan algoritma sampai a₆ = 8 = 2·4, lalu cek palindrom bagian dalam; waspadai: Berhenti di a₃ = 3 karena salah mengira suku tengah sebagai penutup periode.</p>
  <h4>Definisi &amp; notasi</h4><p>√19 memiliki a₀ = 4 dan periode berpanjang 6 dengan suku dalam bervariasi (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan algoritma sampai a₆ = 8 = 2·4, lalu cek palindrom bagian dalam.</p>
  <h4>Contoh &amp; latihan</h4><p>√19 = [4; (2, 1, 3, 1, 2, 8)]; bagian dalam (2, 1, 3, 1, 2) simetris terhadap suku tengah tunggal 3! Latihan: Verifikasi nilai d₁..d₆ untuk √19.</p>
  <h4>Batas Cakupan</h4><p>Latihan tingkat lanjut dalam rentang D ≤ 20.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketahanan hitung pada periode p = 6.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di a₃ = 3 karena salah mengira suku tengah sebagai penutup periode.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa pengulangan terhadap nilai desimal √D</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa pengulangan terhadap nilai desimal √D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa konvergen akhir periode pertama sudah mendekati √D hingga minimal 2–3 desimal.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi bahwa konvergen akhir periode pertama sudah mendekati √D hingga minimal 2–3 desimal; Hitung rasio pₖ/qₖ lalu bandingkan dengan nilai desimal √D yang dikenal; waspadai: Mengabaikan uji desimal sehingga tidak sadar nilai konvergen melenceng jauh dari √D.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji numerik cepat menangkap kesalahan tanda atau salah indeks yang lolos dari mata (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio pₖ/qₖ lalu bandingkan dengan nilai desimal √D yang dikenal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada √7 = [2; (1,1,1,4)], konvergen akhir periode 8/3 = 2,667 sudah sangat dekat ke √7 ≈ 2,646 (selisih +0,021). Latihan: Cek kedekatan 18/5 terhadap √13 ≈ 3,606.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 sebelum latihan audit Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan metode aljabar dan verifikasi numerik.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji desimal sehingga tidak sadar nilai konvergen melenceng jauh dari √D.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan memeriksa pengulangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan mengaudit klaim ekspansi periodik — membedakan blok yang benar dari blok palsu atau berperiode ganda.</p>

  <details>
  <summary><h3>A. Soal sederhana: mendeteksi periode ganda dan salah kurung</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal sederhana: mendeteksi periode ganda dan salah kurung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan ketidaktepatan notasi pada ekspansi berpanjang 1–2.</p>
  <h4>Poin bahasan</h4><p>Menemukan ketidaktepatan notasi pada ekspansi berpanjang 1–2; Periksa apakah blok dapat dibagi menjadi dua paruh identik; waspadai: Menerima [2; (4, 4)] sebagai periode berpanjang 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Periode yang ditulis berulang dua kali tetap menghasilkan nilai sama namun melanggar syarat panjang minimum p (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah blok dapat dibagi menjadi dua paruh identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim [2; (4, 4)] untuk √5 harus diperingkas menjadi [2; (4)] (p = 1); klaim [1; (2, 1)] untuk √3 salah karena harus diakhiri 2a₀ = 2 → [1; (1, 2)]. Latihan: Perbaiki [3; (6, 6)] dan [2; (4, 2)].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit ekspansi pendek.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.E dan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menerima [2; (4, 4)] sebagai periode berpanjang 2.</p>
  </details>

  <details>
  <summary><h3>B. Soal panjang: mengaudit klaim periode p ≥ 4</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal panjang: mengaudit klaim periode p ≥ 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi satu angka yang meleset pada bagian dalam blok periode panjang.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi satu angka yang meleset pada bagian dalam blok periode panjang; Bandingkan pasangan (a₁, a_(p−1)), (a₂, a_(p−2)), dan seterusnya; waspadai: Langsung percaya daftar angka panjang karena diakhiri angka 2a₀ yang tampak benar.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji palindrom (aᵢ = a_(p−i)) dan syarat akhir 2a₀ langsung menangkap salah ketik di satu posisi mana pun (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pasangan (a₁, a_(p−1)), (a₂, a_(p−2)), dan seterusnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim [4; (2, 1, 3, 2, 2, 8)]: a₂ = 1 ≠ a₄ = 2 → langsung gagal uji palindrom! Perbaikan yang benar adalah [4; (2, 1, 3, 1, 2, 8)] (√19). Latihan: Audit klaim [3; (1, 2, 1, 1, 6)].</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit periode menengah-panjang.</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat simetri Bab 5.A secara praktis.</p>
  <h4>Kesalahan umum</h4><p>Langsung percaya daftar angka panjang karena diakhiri angka 2a₀ yang tampak benar.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran: memeriksa nilai eksak dari klaim periodik</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran: memeriksa nilai eksak dari klaim periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung balik bilangan kuadratik dari blok periodik yang diberikan untuk mengecek kebenarannya.</p>
  <h4>Poin bahasan</h4><p>Menghitung balik bilangan kuadratik dari blok periodik yang diberikan untuk mengecek kebenarannya; Selesaikan persamaan kuadrat ekor y lalu cek kesamaannya dengan √D; waspadai: Hanya membandingkan 2 angka pertama desimal yang bisa kebetulan sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi balik x = a₀ + 1/y menguji apakah nilai numerik benar-benar sama dengan √D yang diklaim (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan persamaan kuadrat ekor y lalu cek kesamaannya dengan √D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji klaim √6 = [2; (2, 4)], hitung y = [(2, 4)] = 2 + 1/(4 + 1/y) → 2y² − 4y − 1 = 0 → y = (2 + √6)/2; maka 2 + 1/y = 2 + (√6 − 2) = √6 (terbukti benar!). Latihan: Lakukan uji balik untuk klaim √8 = [2; (1, 4)].</p>
  <h4>Batas Cakupan</h4><p>Paling efektif untuk periode p = 1 atau p = 2.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji palindrom dengan bukti aljabar eksak.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan 2 angka pertama desimal yang bisa kebetulan sama.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan rubrik verifikasi lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan dan rubrik verifikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum hasil audit soal A–C dalam format status Lulus / Perlu Revisi.</p>
  <h4>Poin bahasan</h4><p>Merangkum hasil audit soal A–C dalam format status Lulus / Perlu Revisi; Gunakan daftar centang empat kotak untuk setiap ekspansi yang diuji; waspadai: Meloloskan ekspansi hanya karena dua kotak pertama terpenuhi.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit lengkap memeriksa empat hal sekaligus: akhir = 2a₀, palindrom bagian dalam, periode minimum, dan nilai balik cocok (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar centang empat kotak untuk setiap ekspansi yang diuji.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk [3; (1, 2, 1, 6)] (√14): akhir=6 ✓, palindrom (1,2,1) ✓, minimum (p=4) ✓, konvergen 15/4=3,75 ≈ √14=3,742 ✓. Latihan: Isi empat kotak audit untuk [5; (10)].</p>
  <h4>Batas Cakupan</h4><p>Standar pemeriksaan mutu akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 14.A–C.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan ekspansi hanya karena dua kotak pertama terpenuhi.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengulangan pada ekspansi rasional sebagai pembanding</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa pengulangan pada ekspansi rasional sebagai pembanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan perilaku ekspansi rasional (berhenti) vs √D (berulang).</p>
  <h4>Poin bahasan</h4><p>Membedakan perilaku ekspansi rasional (berhenti) vs √D (berulang); Pastikan tidak mengira bentuk berhingga […, 2, 1] sebagai tanda awal pengulangan; waspadai: Menganggap munculnya angka 1 di akhir pecahan rasional menandakan periode berulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pecahan rasional p/q memiliki representasi berhingga yang dapat ditulis dalam dua bentuk terakhir ([…, aₖ] dan […, aₖ − 1, 1]) (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak mengira bentuk berhingga […, 2, 1] sebagai tanda awal pengulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>22/7 = [3; 7] = [3; 6, 1] sama-sama berhingga dan rasional, jauh berbeda dari √10 = [3; (6)] yang berulang tak henti. Latihan: Tulis dua bentuk pecahan lanjut berhingga untuk 17/5.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum soal cerita hampiran Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali pembedaan Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap munculnya angka 1 di akhir pecahan rasional menandakan periode berulang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita pola berulang pada hampiran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan pecahan lanjut periodik pada masalah kontekstual rasio gigi roda, skala kertas, dan rasio layar mendekati √2.</p>

  <details>
  <summary><h3>A. Membaca data masalah rasio mendekati √2 (kertas seri A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca data masalah rasio mendekati √2 (kertas seri A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa rasio panjang:lebar kertas seri A (A4, A3) dirancang mendekati √2 ≈ 1,4142.</p>
  <h4>Poin bahasan</h4><p>Memahami mengapa rasio panjang:lebar kertas seri A (A4, A3) dirancang mendekati √2 ≈ 1,4142; Cari pasangan bilangan bulat kecil (p, q) dengan p/q sedekat mungkin ke √2 memakai konvergen [1; (2)]; waspadai: Mengira 99/70 dipilih secara acak tanpa kaitan dengan pecahan lanjut √2.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio √2 mempertahankan proporsi bentuk yang sama persis ketika lembaran dilipat menjadi dua bagian sama besar (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari pasangan bilangan bulat kecil (p, q) dengan p/q sedekat mungkin ke √2 memakai konvergen [1; (2)].</p>
  <h4>Contoh &amp; latihan</h4><p>Standar A4 berukuran 297 × 210 mm memiliki rasio 297/210 = 99/70 = 1,414286 — persis merupakan konvergen ke-6 (p₅/q₅) dari √2 = [1; (2)]! Latihan: Hitung selisih |99/70 − √2|.</p>
  <h4>Batas Cakupan</h4><p>Contoh terapan nyata dari pecahan lanjut √2.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konvergen Bab 3.B ke desain sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Mengira 99/70 dipilih secara acak tanpa kaitan dengan pecahan lanjut √2.</p>
  </details>

  <details>
  <summary><h3>B. Menemukan periode dan konvergen sesuai batas penyebut</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Menemukan periode dan konvergen sesuai batas penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih konvergen √2 atau √3 terbaik yang ukuran bilangan bulatnya tidak melebihi batas alat/mesin.</p>
  <h4>Poin bahasan</h4><p>Memilih konvergen √2 atau √3 terbaik yang ukuran bilangan bulatnya tidak melebihi batas alat/mesin; Hitung barisan konvergen hingga penyebut melewati batas maksimum, lalu pilih satu langkah sebelumnya; waspadai: Langsung membulatkan 1,732 × 20 = 35/20 tanpa sadar 26/15 lebih akurat meski penyebutnya lebih kecil!.</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema hampiran terbaik menjamin tidak ada pecahan p&#x27;/q&#x27; dengan q&#x27; ≤ qₖ yang lebih dekat ke α daripada konvergen pₖ/qₖ (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung barisan konvergen hingga penyebut melewati batas maksimum, lalu pilih satu langkah sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk rasio gigi roda mendekati √3 dengan maksimal 20 gigi pada roda kecil: konvergen √3 adalah 2/1, 5/3, 7/4, 19/11, 26/15 (q = 15 ≤ 20!). Pilihan terbaik adalah 26 gigi dan 15 gigi. Latihan: Pilih pasangan gigi terbaik mendekati √2 dengan batas q ≤ 30.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada aplikasi rasio bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kekuatan praktis konvergen Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung membulatkan 1,732 × 20 = 35/20 tanpa sadar 26/15 lebih akurat meski penyebutnya lebih kecil!</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan akurasi hampiran dan galat absolut</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan akurasi hampiran dan galat absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung galat relatif (%) dari pasangan bilangan bulat terpilih terhadap nilai sejati.</p>
  <h4>Poin bahasan</h4><p>Menghitung galat relatif (%) dari pasangan bilangan bulat terpilih terhadap nilai sejati; Hitung |p/q − √D| / √D × 100% dan terjemahkan ke satuan milimeter bila relevan; waspadai: Hanya melaporkan &#x27;sangat dekat&#x27; tanpa menyebut angka galat.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat absolut kurang dari 1/(qₖ·q_(k+1)) membantu memprediksi akurasi sebelum merakit alat (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung |p/q − √D| / √D × 100% dan terjemahkan ke satuan milimeter bila relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada A4 (99/70 = 1,414286), galat relatif terhadap √2 hanya 0,0051% (sekitar 0,015 mm pada sisi 297 mm!). Latihan: Hitung galat relatif rasio 26/15 terhadap √3 ≈ 1,732051.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi kuantitatif praktis.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan budaya cek kewajaran angka.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan &#x27;sangat dekat&#x27; tanpa menyebut angka galat.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa ulang alternatif pembulatan sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Memeriksa ulang alternatif pembulatan sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan akurasi pecahan konvergen terhadap pembulatan desimal biasa berpenyebut 10 atau 100.</p>
  <h4>Poin bahasan</h4><p>Membandingkan akurasi pecahan konvergen terhadap pembulatan desimal biasa berpenyebut 10 atau 100; Bandingkan galat pₖ/qₖ terhadap pembulatan satu desimal (penyebut 10) dan dua desimal (penyebut 100); waspadai: Selalu memakai 141/100 untuk rasio teknis padahal 17/12 lebih akurat dan lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvergen pecahan lanjut memberi presisi jauh lebih tinggi dibanding penyebut desimal seukuran (Silverman, 2012, Bab 39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan galat pₖ/qₖ terhadap pembulatan satu desimal (penyebut 10) dan dua desimal (penyebut 100).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √2: 14/10 (q=10) punya galat 0,0142, sementara 17/12 (q=12) hanya 0,0025 (hampir 6× lebih akurat!). Latihan: Bandingkan akurasi 17/10 vs 26/15 untuk mendekati √3.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan langsung keuntungan pecahan lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup celah intuisi di Bab 4.E.</p>
  <h4>Kesalahan umum</h4><p>Selalu memakai 141/100 untuk rasio teknis padahal 17/12 lebih akurat dan lebih kecil.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat keputusan pemilihan rasio akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat keputusan pemilihan rasio akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum pasangan bilangan terpilih, batas syarat penyebut, dan galat akhir dalam satu kalimat jelas.</p>
  <h4>Poin bahasan</h4><p>Merangkum pasangan bilangan terpilih, batas syarat penyebut, dan galat akhir dalam satu kalimat jelas; Format: &#x27;Rasio p/q dipilih karena q ≤ batas dan galat hanya ...%.&#x27;; waspadai: Tidak mencantumkan batas q sehingga pembaca tidak tahu mengapa 26/15 dipilih.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan singkat memudahkan teknisi atau pembaca memverifikasi bahwa pilihan sudah memenuhi kendala alat (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format: &#x27;Rasio p/q dipilih karena q ≤ batas dan galat hanya ...%.&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan contoh: &#x27;Untuk batas roda kecil ≤ 20 gigi, pasangan 26/15 optimal mendekati √3 dengan galat 0,074%.&#x27; Latihan: Tulis kalimat keputusan serupa untuk rasio √5 dengan batas q ≤ 10.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum menaksir panjang periode di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan pelaporan ringkas.</p>
  <h4>Kesalahan umum</h4><p>Tidak mencantumkan batas q sehingga pembaca tidak tahu mengapa 26/15 dipilih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir panjang periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batas atas klasik panjang periode p(√D), pengaruh ukuran D, dan pengenalan cepat pola pendek vs panjang.</p>

  <details>
  <summary><h3>A. Membandingkan p(√D) untuk keluarga D dekat kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Membandingkan p(√D) untuk keluarga D dekat kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa bilangan tepat di sekitar m² (seperti m² − 1, m² + 1, m² + 2) memiliki periode sangat pendek.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa bilangan tepat di sekitar m² (seperti m² − 1, m² + 1, m² + 2) memiliki periode sangat pendek; Periksa nilai |D − m²| terlebih dahulu saat menebak apakah p(√D) pendek; waspadai: Mengira aturan jarak kecil selalu menjamin p ≤ 2 untuk jarak +3 atau +4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak D dari kuadrat terdekat m² sering memicu pembagi d₁ = |D − m²| kecil sehingga memperpendek periode (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa nilai |D − m²| terlebih dahulu saat menebak apakah p(√D) pendek.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 26 (jarak +1 dari 25): p = 1; D = 24 (jarak −1 dari 25): p = 2; D = 27 (jarak +2 dari 25): p = 2; sementara D = 29 (jarak +4 dari 25): p = 5. Latihan: Prediksi mana yang lebih pendek periodenya antara √35 dan √31.</p>
  <h4>Batas Cakupan</h4><p>Heuristik praktis untuk penaksiran awal.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pola keluarga Bab 3.E, 4.D, dan 6.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira aturan jarak kecil selalu menjamin p ≤ 2 untuk jarak +3 atau +4.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran panjang periode terhadap batas √D</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran panjang periode terhadap batas √D.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pedoman kasar bahwa untuk D kecil, p(√D) umumnya berada jauh di bawah 2·√D.</p>
  <h4>Poin bahasan</h4><p>Menggunakan pedoman kasar bahwa untuk D kecil, p(√D) umumnya berada jauh di bawah 2·√D; Untuk D ≤ 100, curigai salah hitung bila pencarian manual sudah melewati 2·⌊√D⌋ langkah tanpa tanda pengulangan; waspadai: Menyatakan p(√D) selalu ketat kurang dari √D (terbantahkan oleh D = 13 dengan p = 5 lebih dari 3,6!).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara teoritis, terdapat konstanta C sehingga p(√D) kurang dari C·√D·ln(D) (batas klasik sekitar 0,72·√D·ln D untuk D besar) (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk D ≤ 100, curigai salah hitung bila pencarian manual sudah melewati 2·⌊√D⌋ langkah tanpa tanda pengulangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 19 (√19 ≈ 4,4), batas 2·4 = 8 dan periode aktualnya p = 6 ≤ 8. Pada D = 13 (√13 ≈ 3,6), p = 5 sedikit di atas √13. Latihan: Cek kewajaran klaim p(√10) = 9.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemeriksaan kewajaran praktis.</p>
  <h4>Keterkaitan</h4><p>Membantu menangkap salah hitung yang menyebabkan loop terlalu panjang.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan p(√D) selalu ketat kurang dari √D (terbantahkan oleh D = 13 dengan p = 5 lebih dari 3,6!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan perbedaan periode ganjil vs genap pada D tertentu</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menyimpulkan perbedaan periode ganjil vs genap pada D tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa jika D memiliki faktor prima p ≡ 3 (mod 4), maka p(√D) pasti genap.</p>
  <h4>Poin bahasan</h4><p>Mengetahui bahwa jika D memiliki faktor prima p ≡ 3 (mod 4), maka p(√D) pasti genap; Cek faktor prima ganjil D terlebih dahulu: bila ada yang ≡ 3 (mod 4), periode pasti genap!; waspadai: Mengira konversnya berlaku: tidak semua D berfaktor prima ≡ 1 (mod 4) memiliki p ganjil (contoh: D = 34 ber-p = 4 genap!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika x² − Dy² = −1 punya solusi, maka x² ≡ −1 (mod q) untuk setiap faktor prima ganjil q | D, sehingga semua faktor prima ganjil D wajib ≡ 1 (mod 4) (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek faktor prima ganjil D terlebih dahulu: bila ada yang ≡ 3 (mod 4), periode pasti genap!</p>
  <h4>Contoh &amp; latihan</h4><p>D = 6 = 2·3 (3 ≡ 3 mod 4) → pasti periode genap (p = 2); D = 14 = 2·7 (7 ≡ 3 mod 4) → pasti periode genap (p = 4); D = 19 (≡ 3 mod 4) → pasti genap (p = 6). Latihan: Tanpa menghitung ekspansi, tentukan apakah p(√21) dan p(√23) wajib genap.</p>
  <h4>Batas Cakupan</h4><p>Kriteria cepat berbasis residu kuadratik.</p>
  <h4>Keterkaitan</h4><p>Jembatan indah antara faktorisasi prima dan panjang periode.</p>
  <h4>Kesalahan umum</h4><p>Mengira konversnya berlaku: tidak semua D berfaktor prima ≡ 1 (mod 4) memiliki p ganjil (contoh: D = 34 ber-p = 4 genap!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan paritas p dengan D = 21 dan D = 29</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat hubungan paritas p dengan D = 21 dan D = 29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi aturan faktor prima mod 4 pada dua contoh nyata.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi aturan faktor prima mod 4 pada dua contoh nyata; Bandingkan prediksi mod 4 terhadap panjang periode aktualnya; waspadai: Melupakan faktor 2 pada D = 2·p seperti D = 14 atau D = 22 (yang mengikat paritas tetap ditentukan oleh p mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>D = 21 = 3·7 memiliki faktor 3 dan 7 (≡ 3 mod 4), sehingga periodenya wajib genap; D = 29 prima ≡ 1 (mod 4) berperiode ganjil (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan prediksi mod 4 terhadap panjang periode aktualnya.</p>
  <h4>Contoh &amp; latihan</h4><p>√21 = [4; (1, 1, 2, 1, 1, 8)] (p = 6 genap, cocok!); √29 = [5; (2, 1, 1, 2, 10)] (p = 5 ganjil, cocok!). Latihan: Cek prediksi mod 4 dan panjang periode aktual untuk D = 15 dan D = 17.</p>
  <h4>Batas Cakupan</h4><p>Uji silang empiris singkat.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman subbab C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor 2 pada D = 2·p seperti D = 14 atau D = 22 (yang mengikat paritas tetap ditentukan oleh p mod 4).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menaksir p pada rentang D = 22..28</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan menaksir p pada rentang D = 22..28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai gabungan kriteria jarak m² dan aturan faktor prima mod 4 untuk menebak periode.</p>
  <h4>Poin bahasan</h4><p>Memakai gabungan kriteria jarak m² dan aturan faktor prima mod 4 untuk menebak periode; Tandai apakah p = 1, p = 2, atau p ≥ 4 beserta status wajib genap; waspadai: Menebak D = 25 punya periode 1 (padahal 25 kuadrat sempurna!).</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi dua aturan cepat memberi tebakan tajam sebelum memulai perhitungan tabel (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai apakah p = 1, p = 2, atau p ≥ 4 beserta status wajib genap.</p>
  <h4>Contoh &amp; latihan</h4><p>22(2·11→genap, p=6), 23(≡3 mod 4→genap, p=4), 24(5²−1→p=2), 26(5²+1→p=1), 27(5²+2→p=2), 28(2²·7→genap, p=4). Latihan: Terapkan tebakan yang sama untuk D = 30.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada intuisi sebelum menghitung.</p>
  <h4>Keterkaitan</h4><p>Mengantar tinjauan struktur kuadrat Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menebak D = 25 punya periode 1 (padahal 25 kuadrat sempurna!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa pengulangan D = 23 dan D = 29 secara singkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa pengulangan D = 23 dan D = 29 secara singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek sifat palindrom dan akhir 2a₀ pada dua bilangan prima baru.</p>
  <h4>Poin bahasan</h4><p>Mengecek sifat palindrom dan akhir 2a₀ pada dua bilangan prima baru; Pastikan bagian dalam blok periode simetris dan diakhiri tepat 2a₀; waspadai: Salah menulis suku penutup √29 sebagai 8 akibat masih terbawa a₀ = 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua bilangan prima ini menguji ketelitian saat a₀ = 4 dan a₀ = 5 (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan bagian dalam blok periode simetris dan diakhiri tepat 2a₀.</p>
  <h4>Contoh &amp; latihan</h4><p>√23 = [4; (1, 3, 1, 8)] (akhir=8, dalam 1,3,1 palindrom!); √29 = [5; (2, 1, 1, 2, 10)] (akhir=10, dalam 2,1,1,2 palindrom!). Latihan: Sebutkan nilai m dan d penutup pada kedua ekspansi.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memperkaya daftar referensi di luar Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis suku penutup √29 sebagai 8 akibat masih terbawa a₀ = 4.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Periode dan struktur kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kaitan erat antara pecahan lanjut periodik, nilai akar kuadratik, dan struktur bilangan bulat kuadratik Z[√D].</p>

  <details>
  <summary><h3>A. Menulis ulang √D sebagai titik tetap transformasi pecahan linear</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Menulis ulang √D sebagai titik tetap transformasi pecahan linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa satu periode penuh [a₁, …, aₚ] mendefinisikan matriks 2×2 penentu ±1.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa satu periode penuh [a₁, …, aₚ] mendefinisikan matriks 2×2 penentu ±1; Susun matriks 2×2 untuk periode pendek guna melihat munculnya nilai (p_(p−1), q_(p−1)); waspadai: Salah mengalikan urutan matriks (perkalian matriks tidak komutatif!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika M = ∏ [[aᵢ, 1], [1, 0]] dari i = 1 sampai p, maka det(M) = (−1)^p dan nilai ekor y memenuhi transformasi Möbius y = M(y) (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks 2×2 untuk periode pendek guna melihat munculnya nilai (p_(p−1), q_(p−1)).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √2 ([1; (2)]), M = [[2, 1], [1, 0]] ber-det = −1; untuk √3 ([1; (1, 2)]), M = [[1, 1], [1, 0]]·[[2, 1], [1, 0]] = [[3, 1], [2, 1]] ber-det = +1! Latihan: Hitung matriks M untuk √5 = [2; (4)].</p>
  <h4>Batas Cakupan</h4><p>Pengantar ringan sudut pandang matriks.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat periode ke struktur aljabar Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Salah mengalikan urutan matriks (perkalian matriks tidak komutatif!).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kaitan periode dengan satuan di ℤ[√D]</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa kaitan periode dengan satuan di ℤ[√D].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa x₁ + y₁√D dari akhir periode memiliki norma x₁² − Dy₁² = ±1.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa x₁ + y₁√D dari akhir periode memiliki norma x₁² − Dy₁² = ±1; Cek norma N(x + y√D) = (x + y√D)(x − y√D) = x² − Dy²; waspadai: Mengira unit hanya berupa +1 dan −1 seperti di bilangan bulat biasa ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen u = x₁ + y₁√D yang memenuhi N(u) = ±1 disebut unit (satuan) pada gelanggang kuadratik ℤ[√D] (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek norma N(x + y√D) = (x + y√D)(x − y√D) = x² − Dy².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk √2, unit fundamentalnya 1 + √2 dengan N(1 + √2) = 1 − 2 = −1; untuk √3, unit fundamentalnya 2 + √3 dengan N(2 + √3) = 4 − 3 = +1. Latihan: Hitung norma dari 3 + √10 dan 8 + 3√7.</p>
  <h4>Batas Cakupan</h4><p>Pengantar jembatan menuju Buku 29 (Bilangan Gauss) dan Buku 30.</p>
  <h4>Keterkaitan</h4><p>Memperjelas makna aljabar di balik konvergen ujung periode Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira unit hanya berupa +1 dan −1 seperti di bilangan bulat biasa ℤ.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan hubungan dualitas kuadrat–pecahan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan hubungan dualitas kuadrat–pecahan lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengikat kembali ketiga konsep utama buku: periodisitas, palindrom, dan solusi ±1.</p>
  <h4>Poin bahasan</h4><p>Mengikat kembali ketiga konsep utama buku: periodisitas, palindrom, dan solusi ±1; Buat peta hubungan 3 simpul: [√D] → [periode simetris] → [unit x₁ + y₁√D]; waspadai: Menyimpulkan tanpa bukti bahwa p(√D) selalu memberi norma +1 (terbantahkan pada p ganjil).</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga sifat besar √D—berakhir 2a₀, bagian dalam palindrom, dan memberi unit ±1—saling menopang dalam teori kuadratik real (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat peta hubungan 3 simpul: [√D] → [periode simetris] → [unit x₁ + y₁√D].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada D = 7: √7 → [2; (1, 1, 1, 4)] (p = 4 genap) → unit 8 + 3√7 ber-norma 64 − 63 = +1. Latihan: Buat peta hubungan serupa untuk D = 13.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan konseptual akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menutup benang merah teori Bab 1 sampai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan tanpa bukti bahwa p(√D) selalu memberi norma +1 (terbantahkan pada p ganjil).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat peralihan ke gelanggang kuadrat kompleks di Buku 29</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat peralihan ke gelanggang kuadrat kompleks di Buku 29.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan medan kuadrat real (√D, D lebih dari 0, periodik) dari kuadrat kompleks (i = √−1, Buku 29).</p>
  <h4>Poin bahasan</h4><p>Membedakan medan kuadrat real (√D, D lebih dari 0, periodik) dari kuadrat kompleks (i = √−1, Buku 29); Ingat perbedaan tanda norma: x² − Dy² (bisa negatif) vs a² + b² (selalu ≥ 0); waspadai: Mencampuradukkan rumus norma real dan norma kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan lanjut real hanya mengkaji akar bilangan positif D lebih dari 0; struktur kuadrat imajiner seperti ℤ[i] memakai norma positif a² + b² (Silverman, 2012, Bab 39).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat perbedaan tanda norma: x² − Dy² (bisa negatif) vs a² + b² (selalu ≥ 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℤ[√2], norma 1 + √2 bernilai −1; di ℤ[i], norma 1 + i bernilai 1² + 1² = 2. Latihan: Sebutkan satu perbedaan utama unit di ℤ[√2] (tak hingga) vs di ℤ[i] (hanya 4 buah).</p>
  <h4>Batas Cakupan</h4><p>Penegas batas cakupan Buku 27 terhadap Buku 29.</p>
  <h4>Keterkaitan</h4><p>Mengarahkan peta baca ke Buku 28 dan Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan rumus norma real dan norma kompleks.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengulangan konsep utama untuk persiapan Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa pengulangan konsep utama untuk persiapan Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penguasaan algoritma (m, d, a), cek palindrom, dan paritas p sebelum menyusun kajian kasus penuh.</p>
  <h4>Poin bahasan</h4><p>Memastikan penguasaan algoritma (m, d, a), cek palindrom, dan paritas p sebelum menyusun kajian kasus penuh; Cek 3 keterampilan inti: hitung (m, d, a), tentukan p, dan tentukan status solusi Pell −1; waspadai: Lupa memisahkan 4 dan 9 saat mengklasifikasikan D = 2..10.</p>
  <h4>Definisi &amp; notasi</h4><p>Kajian kasus Bab 18 menyatukan seluruh bilangan D = 2 sampai D = 10 dalam satu tabel analitik terverifikasi (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek 3 keterampilan inti: hitung (m, d, a), tentukan p, dan tentukan status solusi Pell −1.</p>
  <h4>Contoh &amp; latihan</h4><p>D = 2..10 mencakup 7 nilai bukan kuadrat (2, 3, 5, 6, 7, 8, 10) dan 2 nilai kuadrat (4, 9). Latihan: Sebutkan nilai mana di antara {2..10} yang berperiode ganjil.</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung kajian kasus penutup.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan 4 dan 9 saat mengklasifikasikan D = 2..10.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus tabel periode akar dua sampai sepuluh</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyusun, memverifikasi, dan melaporkan tabel periode lengkap √2 sampai √10 beserta status solusi Pell negatifnya.</p>

  <details>
  <summary><h3>A. Membaca data rentang D = 2 sampai D = 10</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data rentang D = 2 sampai D = 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan sembilan bilangan menjadi dua kuadrat sempurna dan tujuh bukan kuadrat.</p>
  <h4>Poin bahasan</h4><p>Mengelompokkan sembilan bilangan menjadi dua kuadrat sempurna dan tujuh bukan kuadrat; Tandai 4 = 2² → [2] dan 9 = 3² → [3]; sisakan D ∈ {2, 3, 5, 6, 7, 8, 10}; waspadai: Mencoba mencari periode √4 atau √9.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan awal mencegah pembagian nol pada algoritma integer (Rosen, 2011, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai 4 = 2² → [2] dan 9 = 3² → [3]; sisakan D ∈ {2, 3, 5, 6, 7, 8, 10}.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 9 bilangan yang dikaji, 7 bilangan menghasilkan pecahan lanjut periodik dan 2 bilangan berhenti di satu suku bulat. Latihan: Sebutkan nilai a₀ = ⌊√D⌋ untuk masing-masing D = 2..10.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup tetap D = 2 sampai D = 10.</p>
  <h4>Keterkaitan</h4><p>Menerapkan penyaringan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari periode √4 atau √9.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung seluruh ekspansi dan konvergen akhir periode</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Menghitung seluruh ekspansi dan konvergen akhir periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan blok periode lengkap serta pasangan (p_(p−1), q_(p−1)) bagi ketujuh bilangan bukan kuadrat.</p>
  <h4>Poin bahasan</h4><p>Menurunkan blok periode lengkap serta pasangan (p_(p−1), q_(p−1)) bagi ketujuh bilangan bukan kuadrat; Uji ulang tiap baris menggunakan persamaan kuadrat balik atau cek norma; waspadai: Salah menulis konvergen √7 menjadi 5/2 alih-alih 8/3.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ujung periode wajib memenuhi p_(p−1)² − D·q_(p−1)² = (−1)^p (Niven, Zuckerman, dan Montgomery, 1991, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ulang tiap baris menggunakan persamaan kuadrat balik atau cek norma.</p>
  <h4>Contoh &amp; latihan</h4><p>2: [1; (2)] (p=1, 1²−2·1²=−1); 3: [1; (1, 2)] (p=2, 2²−3·1²=+1); 5: [2; (4)] (p=1, 2²−5·1²=−1); 6: [2; (2, 4)] (p=2, 5²−6·2²=+1); 7: [2; (1, 1, 1, 4)] (p=4, 8²−7·3²=+1); 8: [2; (1, 4)] (p=2, 3²−8·1²=+1); 10: [3; (6)] (p=1, 3²−10·1²=−1). Latihan: Verifikasi 8² − 7·3² dan 5² − 6·2².</p>
  <h4>Batas Cakupan</h4><p>Seluruh 7 kasus diverifikasi eksak.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan Bab 2, 3, 4, 5, dan 7.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis konvergen √7 menjadi 5/2 alih-alih 8/3.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan distribusi panjang periode dan Pell negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan distribusi panjang periode dan Pell negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis pola p = 1, 2, 4 serta keterkaitannya dengan faktor prima mod 4.</p>
  <h4>Poin bahasan</h4><p>Menganalisis pola p = 1, 2, 4 serta keterkaitannya dengan faktor prima mod 4; Kelompokkan hasil menjadi: p=1 (3 buah), p=2 (3 buah), p=4 (1 buah); waspadai: Menyimpulkan p hanya bisa bernilai 1, 2, atau 4 (terbantahkan oleh D = 13 ber-p = 5).</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga bilangan berperiode ganjil {2, 5, 10} semuanya berujung pada solusi x² − Dy² = −1; keempat bilangan berperiode genap {3, 6, 7, 8} tidak memilikinya (Burton, 2011, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan hasil menjadi: p=1 (3 buah), p=2 (3 buah), p=4 (1 buah).</p>
  <h4>Contoh &amp; latihan</h4><p>Seluruh bilangan berperiode ganjil {2, 5, 10} tepat berbentuk m² + 1 dan tidak memiliki faktor prima ≡ 3 (mod 4). Latihan: Jelaskan mengapa D = 7 memiliki p = 4 (genap) terbesar di rentang 2..10.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sintesis temuan rentang kecil.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6 dan Bab 16.C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan p hanya bisa bernilai 1, 2, atau 4 (terbantahkan oleh D = 13 ber-p = 5).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan tabel periode akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan tabel periode akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas seluruh data D = 2..10 ke dalam satu tabel rapi siap rujuk bagi Buku 28.</p>
  <h4>Poin bahasan</h4><p>Mengemas seluruh data D = 2..10 ke dalam satu tabel rapi siap rujuk bagi Buku 28; Pastikan setiap baris lolos uji palindrom, akhir 2a₀, dan cek norma kuadrat; waspadai: Menyajikan blok periode tanpa menyertakan nilai konvergen dan cek norma.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan penutup memuat 6 kolom: D | a₀ | Ekspansi | p | Solusi Ujung | Norma (−1)^p (Hardy dan Wright, 2008, Bab 10).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap baris lolos uji palindrom, akhir 2a₀, dan cek norma kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris penutup: 7 | 2 | [2; (1, 1, 1, 4)] | 4 | (8, 3) | +1. Latihan: Tulis baris laporan serupa untuk D = 10.</p>
  <h4>Batas Cakupan</h4><p>Keluaran rujukan langsung bagi Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahan awal Buku 28 (Persamaan Pell).</p>
  <h4>Kesalahan umum</h4><p>Menyajikan blok periode tanpa menyertakan nilai konvergen dan cek norma.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 28</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi akhir dan jembatan ke Buku 28.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan audit kualitas seluruh Buku 27 dan mengarahkan langkah lanjut ke Buku 28.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan audit kualitas seluruh Buku 27 dan mengarahkan langkah lanjut ke Buku 28; Jalankan tiga cek terakhir: (1) kuadrat 4 &amp; 9 terpisah, (2) semua palindrom valid, (3) ketujuh norma (±1) cocok; waspadai: Berhenti pada D = 10 dan mengira seluruh bilangan lain memiliki periode ≤ 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan tabel D = 2..10 telah terverifikasi penuh, teori pecahan lanjut periodik siap dipakai untuk menyelesaikan persamaan Pell umum di Buku 28 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan tiga cek terakhir: (1) kuadrat 4 &amp; 9 terpisah, (2) semua palindrom valid, (3) ketujuh norma (±1) cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga cek lulus tanpa selisih. Buku 27 tuntas dan estafet berlanjut ke Buku 28 (Persamaan Pell dan Penyelesaian melalui Pecahan Lanjut). Latihan: Rangkum perbedaan peran konvergen p_(p−1)/q_(p−1) ketika p ganjil vs p genap.</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 27; solusi rekursi tak berhingga Pell dibahas di Buku 28.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 27 menuju Buku 28.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada D = 10 dan mengira seluruh bilangan lain memiliki periode ≤ 4.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Ed. 7). McGraw-Hill.</li>
<li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Ed. 6). Oxford University Press.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Ed. 5). Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Ed. 6). Addison-Wesley. https://openlibrary.org/books/OL26384760M/Elementary_number_theory_and_its_applications_-_6._ed.</li>
<li>Silverman, J. H. (2012). <em>A Friendly Introduction to Number Theory</em> (Ed. 4). Pearson.</li>
</ul>
