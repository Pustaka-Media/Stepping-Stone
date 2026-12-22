<h1>Ruang Topologi: Definisi, Basis, dan Subbasis</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> definisi ruang topologi lewat aksioma terbuka, pembangunan basis dan subbasis, serta keterbatasan bangun hasil-basis; teori himpunan pendukung menjadi milik cabang Logika Matematika Buku 19–25, dan contoh topologi khusus termasuk urutan menjadi milik Buku 07.</p>

<details>
<summary><h2>Bab 1: Gagasan ruang topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan peralihan dari jarak metrik menuju keluarga himpunan terbuka abstrak τ yang memenuhi tiga aksioma topologi.</p>

  <details>
  <summary><h3>A. Keluarga himpunan terbuka yang diakui</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Keluarga himpunan terbuka yang diakui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep topologi τ sebagai subkeluarga pilihan dari himpunan kuasa P(X).</p>
  <h4>Poin bahasan</h4><p>Definisi pasangan (X, τ); peran himpunan terbuka abstrak; perbedaan τ vs P(X).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah topologi pada himpunan X adalah keluarga τ ⊆ P(X) yang memuat ∅ dan X serta tertutup terhadap gabungan sembarang dan irisan berhingga (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan (X, τ) dan sebut setiap U ∈ τ sebagai himpunan terbuka di dalam ruang tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b}, keluarga τ = {∅, {a}, {a, b}} adalah topologi sah (dikenal sebagai ruang Sierpiński), sedangkan {∅, {a}} gagal karena tidak memuat X. Latihan: Cek apakah {∅, {b}, {a, b}} juga merupakan topologi pada X = {a, b}.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas aksioma terbuka (teori himpunan pendukung ada di Logika Matematika Buku 19–25).</p>
  <h4>Keterkaitan</h4><p>Pembuka resmi Buku 06 melanjutkan abstraksi ruang metrik Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Mengira sembarang koleksi subhimpunan X otomatis membentuk topologi.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus pada tiga titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Contoh kasus pada tiga titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bagaimana himpunan sama X = {a, b, c} dapat memikul berbagai topologi berbeda.</p>
  <h4>Poin bahasan</h4><p>Contoh τ₁ = {∅, {a}, {a, b, c}}; τ₂ = {∅, {a}, {b, c}, {a, b, c}}; sifat ruang topologi tak tunggal.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu himpunan X tak kosong dengan |X| ≥ 2 selalu memiliki lebih dari satu struktur topologi berbeda (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keempat pasangan aksioma (∅, X, gabungan, irisan) pada tiap kandidat koleksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X = {a, b, c}, τ = {∅, {a}, {b, c}, X} sah karena {a} ∪ {b, c} = X dan {a} ∩ {b, c} = ∅. Sebaliknya {∅, {a}, {b}, X} gagal karena {a} ∪ {b} = {a, b} tidak ada! Latihan: Lengkapi {∅, {a}, {b}, X} agar menjadi topologi sah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada himpunan berhingga kecil untuk intuisi aksioma.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan aksioma Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan gabungan dua himpunan {a} ∪ {b} saat merancang topologi.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan sifat himpunan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil dengan sifat himpunan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali himpunan tertutup sebagai komplemen X \ U dari himpunan terbuka U ∈ τ.</p>
  <h4>Poin bahasan</h4><p>Definisi tertutup F = X \ U; hukum De Morgan; sifat irisan sembarang dan gabungan berhingga tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>F ⊆ X disebut tertutup bila X \ F ∈ τ; keluarga himpunan tertutup selalu memuat ∅, X, tertutup terhadap gabungan berhingga dan irisan sembarang (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung komplemen tiap anggota τ terhadap X untuk memperoleh daftar seluruh himpunan tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang Sierpiński X = {a, b}, τ = {∅, {a}, X}: himpunan tertutupnya adalah {X, {b}, ∅}. Jadi {a} terbuka tidak tertutup, {b} tertutup tidak terbuka! Latihan: Tentukan semua himpunan tertutup untuk τ = {∅, {a}, {b, c}, X}.</p>
  <h4>Batas Cakupan</h4><p>Dualisme langsung terbuka vs tertutup.</p>
  <h4>Keterkaitan</h4><p>Berguna pada pemeriksaan sifat topologi Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira &#x27;tidak terbuka&#x27; otomatis berarti &#x27;tertutup&#x27; (contoh yang benar: pada X = {a, b, c} dengan τ = {∅, {a}, {a, b}, X}, himpunan {b} tidak terbuka sekaligus tidak tertutup karena {a, c} ∉ τ).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan bahwa struktur topologi lebih umum dari metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan bahwa struktur topologi lebih umum dari metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa tidak semua ruang topologi berasal dari suatu fungsi jarak metrik.</p>
  <h4>Poin bahasan</h4><p>Contoh ruang Sierpiński gagal sifat Hausdorff; pembeda topologi umum vs metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap ruang metrik selalu Hausdorff (dua titik berbeda punya bola disjoint), sehingga ruang tak-Hausdorff tak mungkin metrisabel (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah setiap pasangan titik berbeda x ≠ y dapat dipisahkan dua anggota τ yang saling lepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b}, τ = {∅, {a}, X}: satu-satunya himpunan terbuka yang memuat titik b adalah X itu sendiri, yang pasti ikut memuat a! Jadi tak ada metrik yang menginduksi ruang Sierpiński. Latihan: Jelaskan apakah topologi tak diskrit pada 2 titik bisa berasal dari metrik.</p>
  <h4>Batas Cakupan</h4><p>Menjawab jembatan Buku 05 Bab 18.E.</p>
  <h4>Keterkaitan</h4><p>Mengantar perbandingan topologi dan metrik di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mendefinisikan fungsi jarak d(a, b) yang menghasilkan topologi Sierpiński.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa aksioma pada koleksi sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan memeriksa aksioma pada koleksi sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga kandidat koleksi pada X = {1, 2, 3} untuk menentukan mana yang sah.</p>
  <h4>Poin bahasan</h4><p>Uji tiga aksioma berurutan; pencatatan satu alasan penolakan konkret.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi gagal jika melanggar salah satu dari: (1) ∅, X ∈ τ, (2) gabungan, atau (3) irisan (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai satu saksi pelanggaran konkret bila gagal (misal &#x27;irisan U₁ ∩ U₂ ∉ τ&#x27;).</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat K₁ = {∅, {1}, {1, 2}, {1, 3}, X} SAH karena memuat ∅ dan X, tertutup terhadap irisan ({1, 2} ∩ {1, 3} = {1} ∈ K₁), serta tertutup terhadap gabungan ({1, 2} ∪ {1, 3} = X ∈ K₁). Kandidat K₂ = {∅, {1, 2}, {2, 3}, X} gagal sebab {1, 2} ∩ {2, 3} = {2} tidak ada! Latihan: Uji K₃ = {∅, {1}, {2}, {1, 2}, {2, 3}, X}.</p>
  <h4>Batas Cakupan</h4><p>Latihan dasar audit aksioma.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan Bab 2 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pengecekan irisan dua himpunan besar seperti {1, 2} ∩ {2, 3}.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa basis awal dari himpunan kuasa</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa basis awal dari himpunan kuasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa pada himpunan berhingga, setiap himpunan terbuka dapat dibangun dari himpunan terbuka terkecil yang memuat tiap titik.</p>
  <h4>Poin bahasan</h4><p>Himpunan terbuka minimal N_x; peran pembangkit koleksi; pengantar awal basis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang topologi berhingga, irisan semua himpunan terbuka yang memuat x tetap terbuka sehingga membentuk basis terkecil (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung N_x = ⋂ {U ∈ τ : x ∈ U} untuk tiap titik x ∈ X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada τ = {∅, {1}, {1, 2}, {1, 3}, X}: N₁ = {1}, N₂ = {1, 2}, N₃ = {1, 3}. Setiap anggota τ adalah gabungan sebagian dari {N₁, N₂, N₃}! Latihan: Hitung N₁, N₂, N₃ untuk τ = {∅, {1}, {2, 3}, X}.</p>
  <h4>Batas Cakupan</h4><p>Intuisi awal sebelum definisi formal basis Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 sebelum bedah rinci ketiga aksioma di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengiris tak berhingga banyak terbuka pada ruang ℝ (di sana ⋂ (−1/n, 1/n) = {0} tidak terbuka!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Aksioma topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara teliti ketiga aksioma topologi: keberadaan ∅ dan X, ketertutupan terhadap gabungan sembarang, serta ketertutupan terhadap irisan berhingga.</p>

  <details>
  <summary><h3>A. Himpunan kosong ∅ dan seluruh ruang X wajib termuat</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Himpunan kosong ∅ dan seluruh ruang X wajib termuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan alasan aksioma pertama dan peran keduanya sebagai identitas irisan serta gabungan kosong.</p>
  <h4>Poin bahasan</h4><p>Aksioma (O1) (∅, X ∈ τ); contoh kegagalan tanpa ∅ atau tanpa X; konvensi gabungan kosong.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap ruang topologi (X, τ), wajib berlaku ∅ ∈ τ dan X ∈ τ (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keberadaan ∅ dan X sebagai langkah pertama sebelum memeriksa gabungan maupun irisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga {U ⊆ ℝ : U = gabungan selang terbuka} memuat ∅ (gabungan kosong) dan ℝ = ⋃ (−n, n). Sebaliknya keluarga semua selang terbuka saja tanpa ∅ dan ℝ tidak lolos karena gabungan dua selang lepas bukan satu selang! Latihan: Cek apakah keluarga semua subhimpunan tak hingga dari ℝ memuat ∅.</p>
  <h4>Batas Cakupan</h4><p>Langkah audit nomor satu pada setiap soal aksioma.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan himpunan kosong ∅ dalam topologi kofinit (komplemen berhingga).</p>
  </details>

  <details>
  <summary><h3>B. Ketertutupan terhadap gabungan sembarang</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Ketertutupan terhadap gabungan sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa gabungan berhingga, terbilang, maupun tak terbilang dari himpunan terbuka wajib tetap terbuka.</p>
  <h4>Poin bahasan</h4><p>Notasi ⋃_(α ∈ I) U_α ∈ τ; perbedaan gabungan berhingga vs sembarang; contoh penyangkal polinomial.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sebarang indeks I (termasuk tak berhingga tak terbilang) dan setiap U_α ∈ τ, wajib ⋃_(α ∈ I) U_α ∈ τ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji baik gabungan dua himpunan maupun gabungan deret tak berhingga seperti ⋃ [1/n, 1].</p>
  <h4>Contoh &amp; latihan</h4><p>Cek keluarga C = {∅} ∪ {[a, b] : a ≤ b}: gabungan ⋃_(n≥1) [1/n, 1] = (0, 1] tidak lagi tertutup sehingga gagal! Latihan: Uji apakah keluarga subhimpunan ℝ yang berhingga bersama ℝ tertutup terhadap gabungan tak berhingga.</p>
  <h4>Batas Cakupan</h4><p>Contoh kegagalan klasik topologi &#x27;berhingga&#x27;.</p>
  <h4>Keterkaitan</h4><p>Membedakan topologi kofinit dari keluarga himpunan berhingga.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek gabungan dua himpunan U₁ ∪ U₂ lalu mengira sudah memenuhi gabungan tak hingga.</p>
  </details>

  <details>
  <summary><h3>C. Ketertutupan terhadap irisan berhingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Ketertutupan terhadap irisan berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa aksioma ketiga dibatasi hanya untuk irisan BERHINGGA (bukan tak berhingga).</p>
  <h4>Poin bahasan</h4><p>Induksi dari 2 himpunan ke n berhingga; contoh tandingan ⋂ (−1/n, 1/n) = {0} di ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika U₁, U₂, …, Uₙ ∈ τ, maka U₁ ∩ U₂ ∩ … ∩ Uₙ ∈ τ; secara induksi cukup membuktikan U₁ ∩ U₂ ∈ τ (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan induksi sederhana setelah memastikan ∅, X ∈ τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Di topologi baku ℝ, irisan tak berhingga ⋂_(n=1)^∞ (−1/n, 1/n) = {0} bukan himpunan terbuka! Karena itu aksioma topologi sengaja membatasi irisan hanya untuk koleksi berhingga. Latihan: Tentukan hasil irisan tak berhingga ⋂_(n=1)^∞ (0, 1 + 1/n) di ℝ dan cek apakah terbuka.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan titik batas paling penting ketiga aksioma.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menolak topologi baku ℝ memakai irisan tak berhingga ⋂ (−1/n, 1/n).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil dengan contoh topologi kofinit τ_cf</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Memeriksa hasil dengan contoh topologi kofinit τ_cf.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketiga aksioma sekaligus pada topologi komplemen berhingga di himpunan tak hingga X.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_cf = {∅} ∪ {U ⊆ X : X \ U berhingga}; bukti memakai hukum De Morgan.</p>
  <h4>Definisi &amp; notasi</h4><p>U ∈ τ_cf bila U = ∅ atau X \ U berhingga (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungan: X \ (⋃ U_α) = ⋂ (X \ U_α) ⊆ X \ U_α₀ (berhingga!). Irisan berhingga: X \ (⋂ Uᵢ) = ⋃ (X \ Uᵢ) (gabungan berhingga dari berhingga = berhingga!).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ dengan τ_cf, himpunan ℝ \ {1, 2, 3} terbuka karena komplemennya {1, 2, 3} berhingga; sebaliknya selang (0, 1) tidak terbuka sebab komplemennya tak hingga. Latihan: Buktikan pada himpunan berhingga X, τ_cf tepat sama dengan topologi diskrit P(X).</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik topologi non-metrisabel pada ℝ.</p>
  <h4>Keterkaitan</h4><p>Terus dipakai sebagai contoh penyangkal di Bab 4, 10, dan Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan ∅ secara terpisah ke τ_cf ketika X tak berhingga (karena X \ ∅ = X tak hingga!).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa basis awal topologi koterbilang τ_cc</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa basis awal topologi koterbilang τ_cc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan topologi komplemen berhingga vs komplemen terbilang pada ℝ.</p>
  <h4>Poin bahasan</h4><p>Definisi τ_cc = {∅} ∪ {U ⊆ X : X \ U terbilang}; bukti gabungan berhingga/sembarang dan irisan berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi koterhitung didefinisikan sebagai τ_cc = {∅} ∪ {U ⊆ X : X \ U terbilang (berhingga atau terhitung)} (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa gabungan berhingga dari himpunan terbilang tetap terbilang untuk aksioma irisan, dan subhimpunan dari himpunan terbilang tetap terbilang untuk aksioma gabungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, ℝ \ ℚ (bilangan irasional) terbuka di τ_cc karena komplemennya ℚ terbilang! Sebaliknya ℝ \ ℚ tidak terbuka di τ_cf karena ℚ tak berhingga. Latihan: Tunjukkan bahwa τ_cf ⊂ τ_cc (ketat) pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 sebelum contoh sistematis himpunan kecil Bab 3.</p>
  <h4>Keterkaitan</h4><p>Contoh langsung hubungan lebih halus vs lebih kasar Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan tak terbilang dari himpunan terbilang tetap terbilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Contoh topologi pada himpunan kecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendaftar dan mengklasifikasikan seluruh topologi yang mungkin pada himpunan dua titik dan contoh utama pada tiga titik.</p>

  <details>
  <summary><h3>A. Seluruh empat topologi pada himpunan dua titik X = {a, b}</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Seluruh empat topologi pada himpunan dua titik X = {a, b}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencacah lengkap semua kemungkinan topologi pada X beranggotakan dua elemen.</p>
  <h4>Poin bahasan</h4><p>Himpunan kuasa P(X) berisi 4 elemen; pencacahan seluruh subkeluarga sah; klasifikasi 4 topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada X = {a, b}, tepat ada 4 topologi: tak diskrit {∅, X}, dua Sierpiński {∅, {a}, X} dan {∅, {b}, X}, serta diskrit {∅, {a}, {b}, X} (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh kemungkinan memasukkan/tidak memasukkan {a} dan {b} (2² = 4 kombinasi).</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat kombinasi {a} dan {b} semuanya lolos aksioma gabungan dan irisan! Secara homeomorfisma hanya ada 3 kelas unik karena kedua ruang Sierpiński saling homeomorfik. Latihan: Tentukan mana di antara keempat topologi tersebut yang bersifat Hausdorff.</p>
  <h4>Batas Cakupan</h4><p>Satu-satunya ukuran n lebih dari 1 yang seluruh topologinya mudah dicacah tanpa komputer.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan banyak topologi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa membedakan hitungan &#x27;4 topologi berlabel&#x27; vs &#x27;3 kelas homeomorfisma&#x27;.</p>
  </details>

  <details>
  <summary><h3>B. Contoh utama topologi pada himpunan tiga titik X = {a, b, c}</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Contoh utama topologi pada himpunan tiga titik X = {a, b, c}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis ragam topologi pada X = {a, b, c} mulai dari 2 anggota hingga 8 anggota.</p>
  <h4>Poin bahasan</h4><p>Tak diskrit (2 terbuka); rantai {∅, {a}, {a,b}, X} (4 terbuka); terpisah {∅, {a}, {b,c}, X} (4 terbuka); diskrit (8 terbuka).</p>
  <h4>Definisi &amp; notasi</h4><p>Total terdapat 29 topologi berlabel pada himpunan tiga titik yang terbagi menjadi 9 kelas homeomorfisma (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji koleksi berdasarkan jumlah anggota: 2, 3, 4, 5, 6, 8 anggota.</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga {∅, {a}, {b}, {a, b}, X} memiliki 5 anggota dan lolos ketiga aksioma. Latihan: Tunjukkan satu topologi pada {a, b, c} yang tepat memiliki 6 anggota.</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan kekayaan struktur topologi bahkan pada himpunan kecil.</p>
  <h4>Kesalahan umum</h4><p>Mengira jumlah anggota topologi selalu berupa pangkat dua.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan menguji kandidat cacat 3 titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Memeriksa hasil dengan menguji kandidat cacat 3 titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dua koleksi 3 titik yang tampak rapi namun gagal aksioma.</p>
  <h4>Poin bahasan</h4><p>Deteksi kegagalan gabungan dan kegagalan irisan pada X = {a, b, c}.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa seluruh pasangan dua himpunan non-trivial U₁, U₂: pastikan U₁ ∪ U₂ dan U₁ ∩ U₂ keduanya ada di koleksi (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis tabel pasangan kecil untuk setiap kandidat beranggota ≤ 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat {∅, {a}, {b}, X} gagal gabungan ({a, b} hilang); kandidat {∅, {a, b}, {b, c}, X} gagal irisan ({b} hilang). Latihan: Tentukan minimal berapa himpunan tambahan agar {∅, {a, b}, {b, c}, X} menjadi topologi sah.</p>
  <h4>Batas Cakupan</h4><p>Latihan cepat mengasah intuisi aksioma.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap koleksi {∅, {a, b}, {b, c}, {a, c}, X} sah padahal kehilangan semua singleton {a}, {b}, {c}.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan peran topologi pada himpunan 1 titik dan ∅</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Menyimpulkan peran topologi pada himpunan 1 titik dan ∅.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kasus ekstrem |X| = 0 dan |X| = 1 masing-masing memiliki tepat satu topologi.</p>
  <h4>Poin bahasan</h4><p>Pada X = ∅ hanya τ = {∅}; pada X = {a} hanya τ = {∅, {a}}.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi diskrit dan tak diskrit tepat berimpit ketika |X| ≤ 1 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa himpunan kuasa P(X) tidak memuat himpunan tambahan selain ∅ dan X.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk X = {a}, P(X) = {∅, {a}} sehingga tidak ada pilihan selain menyertakan keduanya. Latihan: Mengapa himpunan 2 titik adalah ukuran terkecil di mana diskrit ≠ tak diskrit?</p>
  <h4>Batas Cakupan</h4><p>Penutup kasus batas himpunan sangat kecil.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tabel pencacahan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira pada X = {a} topologi diskrit berbeda dari tak diskrit.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat empat topologi X = {a, b} dalam diagram Hasse inklusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Mencatat empat topologi X = {a, b} dalam diagram Hasse inklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan keempat topologi dua titik dari yang paling kasar hingga paling halus.</p>
  <h4>Poin bahasan</h4><p>Diagram inklusi τ_tak-diskrit ⊂ τ_S1, τ_S2 ⊂ τ_diskrit; konsep tak terbandingkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua topologi τ₁ dan τ₂ tidak selalu bisa dibandingkan (contoh: dua ruang Sierpiński saling tak sebanding!) (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar panah ke atas dari τ₁ ke τ₂ bila τ₁ ⊆ τ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>{∅, {a}, X} dan {∅, {b}, X} tidak saling memuat satu sama lain sehingga keduanya berada sejajar di tengah diagram Hasse. Latihan: Gambarkan diagram inklusi untuk keempat topologi pada X = {a, b}.</p>
  <h4>Batas Cakupan</h4><p>Pengantar visual langsung menuju perbandingan kehalusan Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebelum Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua pasangan topologi pada X yang sama pasti salah satunya lebih halus dari lainnya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Membandingkan topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan relasi urutan parsial &#x27;lebih halus&#x27; (finer) dan &#x27;lebih kasar&#x27; (coarser) antar-topologi pada himpunan X yang sama.</p>

  <details>
  <summary><h3>A. Lebih halus (finer) dan lebih kasar (coarser)</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Lebih halus (finer) dan lebih kasar (coarser).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan τ₁ ⊆ τ₂ (τ₂ lebih halus dari τ₁; τ₁ lebih kasar dari τ₂) beserta versi ketatnya.</p>
  <h4>Poin bahasan</h4><p>Istilah finer/larger/stronger vs coarser/smaller/weaker; notasi ⊆ dan ⊊.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika τ₁ ⊆ τ₂ pada X, dikatakan τ₂ lebih halus (finer) dari τ₁ dan τ₁ lebih kasar (coarser) dari τ₂; jika τ₁ ⊊ τ₂ disebut lebih halus ketat (strictly finer) (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat arah: makin BANYAK himpunan terbuka → makin HALUS topologinya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada setiap himpunan X, berlaku τ_indiskrit ⊆ τ ⊆ τ_diskrit untuk setiap topologi τ lain pada X! Latihan: Tentukan mana yang lebih halus di antara τ_cf dan τ_cc pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Konvensi terminologi baku topologi modern.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan diagram inklusi Bab 3.E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar mengira &#x27;lebih halus&#x27; berarti lebih sedikit himpunan terbuka.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus perbandingan topologi baku ℝ, K-topologi, dan batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Contoh kasus perbandingan topologi baku ℝ, K-topologi, dan batas bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan topologi baku ℝ dengan topologi batas bawah ℝ_l (basis [a, b)).</p>
  <h4>Poin bahasan</h4><p>Selang [a, b) sebagai basis; pembuktian τ_baku ⊊ τ_batas-bawah; saksi [0, 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi batas bawah ℝ_l (Sorgenfrey) dibangkitkan basis {[a, b) : a kurang dari b} dan lebih halus ketat dari topologi baku ℝ (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tunjukkan tiap (a, b) = ⋃_(n) [a + 1/n, b) terbuka di ℝ_l, sementara [0, 1) tak terbuka di ℝ baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena (0, 1) = ⋃_(n≥2) [1/n, 1), setiap selang terbuka biasa adalah terbuka di ℝ_l. Sebaliknya [0, 1) tidak memuat satu pun selang terbuka (−δ, δ) di sekitar 0, sehingga τ_baku ⊊ τ_l! Latihan: Bandingkan pula ℝ_l dengan topologi diskrit pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Contoh perbandingan klasik pada garis real.</p>
  <h4>Keterkaitan</h4><p>Akan terus muncul sebagai contoh di Buku 07 dan 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℝ_l dan ℝ baku menghasilkan topologi yang sama karena keduanya berbasis selang.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan kriteria irisan dan basis</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Memeriksa hasil dengan kriteria irisan dan basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan basis untuk membandingkan dua topologi tanpa mendaftar seluruh himpunan terbuka.</p>
  <h4>Poin bahasan</h4><p>Lemma 13.3 Munkres: τ ⊆ τ&#x27; ⇔ untuk tiap x ∈ B ∈ ℬ ada B&#x27; ∈ ℬ&#x27; dengan x ∈ B&#x27; ⊆ B.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika ℬ dan ℬ&#x27; masing-masing basis bagi τ dan τ&#x27;, maka τ&#x27; lebih halus dari τ ⇔ tiap x ∈ B ∈ ℬ dapat diapit B&#x27; ∈ ℬ&#x27; sehingga x ∈ B&#x27; ⊆ B (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji inklusi elemen basis satu arah, lalu uji arah balik untuk memeriksa kesamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membuktikan ℝ_l lebih halus dari ℝ: ambil x ∈ (a, b); pilih B&#x27; = [x, b) ∈ ℬ_l sehingga x ∈ [x, b) ⊆ (a, b)! (satu baris!). Latihan: Gunakan Lemma ini untuk membuktikan topologi bola d₁ dan d₂ di ℝ² sama.</p>
  <h4>Batas Cakupan</h4><p>Teknik tercepat membandingkan dua topologi tak hingga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbandingan Bab 4 langsung ke basis Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menguji seluruh U ∈ τ secara langsung saat sudah memiliki basis sederhana.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat irisan dua topologi τ₁ ∩ τ₂</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Menyimpulkan sifat irisan dua topologi τ₁ ∩ τ₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa irisan dua (bahkan sembarang) topologi pada X selalu kembali berupa topologi.</p>
  <h4>Poin bahasan</h4><p>Ketertutupan irisan koleksi topologi; topologi terbesar di bawah τ₁ dan τ₂; kegagalan gabungan τ₁ ∪ τ₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap keluarga topologi {τ_α}, irisan ⋂_α τ_α selalu merupakan topologi pada X (topologi paling halus yang lebih kasar dari semua τ_α) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji ketiga aksioma langsung pada ⋂_α τ_α dengan memverifikasi keanggotaan di tiap τ_α.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b}, irisan dua ruang Sierpiński {∅, {a}, X} ∩ {∅, {b}, X} = {∅, X} (topologi tak diskrit!). Sebaliknya gabungannya {∅, {a}, {b}, X} BUKAN topologi karena {a, b} hilang! Latihan: Hitung irisan dan cek gabungan dari {∅, {a}, X} dan {∅, {b, c}, X} pada {a, b, c}.</p>
  <h4>Batas Cakupan</h4><p>Dasar konstruksi topologi hasil bangun subbasis Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar makna &#x27;topologi terkecil yang memuat 𝒮&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan τ₁ ∪ τ₂ dua topologi juga selalu menjadi topologi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa aksioma dan keterbandingan tiga topologi</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan memeriksa aksioma dan keterbandingan tiga topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan τ_indiskrit, τ_cf, τ_cc, τ_baku, dan τ_diskrit pada himpunan ℝ.</p>
  <h4>Poin bahasan</h4><p>Rantai inklusi τ_ind ⊂ τ_cf ⊂ τ_cc; sifat tak sebanding antara τ_cf/τ_cc dan τ_baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Tentukan satu himpunan saksi untuk tiap pasangan inklusi ketat maupun tak sebanding (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap koleksi kandidat pada tiga titik, periksa secara berurutan: (1) ∅ dan X termuat; (2) tertutup terhadap irisan berhingga; (3) tertutup terhadap gabungan sebarang; lalu bandingkan inklusi τ₁ ⊆ τ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ: τ_cf ⊊ τ_baku sebab setiap komplemen berhingga terbuka di ℝ baku (sedangkan (0, 1) tak terbuka di τ_cf!). Sebaliknya τ_cc dan τ_baku tak sebanding: ℝ \ ℚ terbuka di τ_cc bukan di τ_baku, dan (0, 1) terbuka di τ_baku bukan di τ_cc! Latihan: Verifikasi mana di antara keempat pasangan ini yang saling sebanding.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan peta posisi lima topologi terkenal pada ℝ.</p>
  <h4>Keterkaitan</h4><p>Menutup celah kebingungan sebelum Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Mengira τ_cc ⊆ τ_baku (padahal ℝ \ ℚ tidak terbuka di τ_baku!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa basis untuk membedakan perbandingan ketat vs setara</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa basis untuk membedakan perbandingan ketat vs setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa τ₁ = τ₂ membutuhkan dua arah Lemma 13.3 secara bersamaan.</p>
  <h4>Poin bahasan</h4><p>Dua arah inklusi τ₁ ⊆ τ₂ dan τ₂ ⊆ τ₁; contoh penyangkal satu arah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila satu arah gagal (ada x ∈ B ∈ ℬ tanpa B&#x27; ∈ ℬ&#x27; di dalamnya), maka inklusi ketat atau tak sebanding (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji kedua arah secara terpisah dan beri tanda ✓/✗ masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Antara ℝ_baku dan ℝ_l: arah ℝ_baku ⊆ ℝ_l (✓), arah ℝ_l ⊆ ℝ_baku (✗ pada x = 0 ∈ [0, 1)) → kesimpulan lebih halus ketat. Latihan: Terapkan uji dua arah pada basis selang (a, b) vs selang (a, b) berujung rasional.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum definisi penuh basis topologi Bab 5.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan τ₁ = τ₂ hanya karena ℬ₁ ≠ ℬ₂ (dua basis berbeda bisa membangkitkan topologi yang persis sama!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Basis topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan basis ℬ untuk sebuah topologi pada X: syarat penutupan X dan syarat irisan di sekitar setiap titik.</p>

  <details>
  <summary><h3>A. Keluarga pembangkit terbuka (definisi basis ℬ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Keluarga pembangkit terbuka (definisi basis ℬ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan dua syarat aksioma agar koleksi ℬ ⊆ P(X) menjadi basis bagi sebuah topologi pada X.</p>
  <h4>Poin bahasan</h4><p>Syarat cakupan (B1) ⋃ ℬ = X; syarat irisan (B2) ∀x ∈ B₁ ∩ B₂ ∃B₃ dengan x ∈ B₃ ⊆ B₁ ∩ B₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi ℬ ⊆ P(X) adalah basis topologi pada X bila: (B1) tiap x ∈ X ada di suatu B ∈ ℬ, dan (B2) bila x ∈ B₁ ∩ B₂ (B₁, B₂ ∈ ℬ), ada B₃ ∈ ℬ sehingga x ∈ B₃ ⊆ B₁ ∩ B₂ (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi (B1) dan (B2) secara berurutan pada setiap pasangan elemen basis.</p>
  <h4>Contoh &amp; latihan</h4><p>Koleksi semua selang terbuka (a, b) di ℝ memenuhi (B1) (setiap x ∈ (x−1, x+1)) dan (B2) (irisan dua selang terbuka sudah berupa selang terbuka!). Latihan: Cek (B1) dan (B2) untuk keluarga semua bola terbuka di ruang metrik (X, d).</p>
  <h4>Batas Cakupan</h4><p>Konsep paling fundamental dalam membangun topologi tak berhingga.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengantar awal Bab 1.F dan Bab 4.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira B₁ ∩ B₂ sendiri harus berupa anggota ℬ (padahal cukup MEMUAT suatu B₃ ∈ ℬ di sekitar x!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus basis berbeda untuk topologi yang sama</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Contoh kasus basis berbeda untuk topologi yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa topologi baku ℝ dapat dibangkitkan oleh selang terbuka umum maupun selang berujung rasional.</p>
  <h4>Poin bahasan</h4><p>Basis tak terbilang {(a, b)} vs basis terbilang {(p, q) : p, q ∈ ℚ}; keterbilangan kedua ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua basis berbeda ℬ₁ dan ℬ₂ membangkitkan topologi sama tepat saat memenuhi Lemma 13.3 dua arah (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kepadatan ℚ di ℝ untuk menyelipkan selang rasional (p, q) di antara a kurang dari p kurang dari x kurang dari q kurang dari b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk x = √2 ∈ (1, 2), selalu ada selang rasional (1,4; 1,5) dengan √2 ∈ (1,4; 1,5) ⊆ (1, 2). Maka ℬ_ℚ membangkitkan topologi baku ℝ yang persis sama! Latihan: Tunjukkan pula bahwa basis {(a, b) : b − a kurang dari 1} tetap membangkitkan topologi baku ℝ.</p>
  <h4>Batas Cakupan</h4><p>Contoh kunci untuk sifat keterbilangan kedua (second-countable).</p>
  <h4>Keterkaitan</h4><p>Menghindari salah kaprah Bab 12.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang topologi hanya memiliki satu basis unik.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil: B₁ ∩ B₂ cukup memuat B₃ ∈ ℬ</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Memeriksa hasil: B₁ ∩ B₂ cukup memuat B₃ ∈ ℬ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara visual pada ℝ² mengapa bola terbuka Euclidean memenuhi (B2) meski irisan dua cakram bukan cakram.</p>
  <h4>Poin bahasan</h4><p>Irisan dua cakram berbentuk lensa (bukan cakram); cakram kecil B₃ di dalam lensa.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan dua bola terbuka B(x₁, r₁) ∩ B(x₂, r₂) bukan berbentuk bola, namun untuk tiap x di dalamnya selalu muat bola kecil B(x, δ) dengan δ = min(r₁ − d(x, x₁), r₂ − d(x, x₂)) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak dari x ke tepi masing-masing bola, lalu ambil nilai minimumnya sebagai δ.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil dua cakram satuan berpusat (0, 0) dan (1, 0), dan titik x = (0,5; 0) di irisannya: jarak ke kedua tepi adalah 0,5, sehingga cakram B((0,5; 0), 0,5) muat utuh di dalam irisan! Latihan: Hitung δ maksimum untuk x = (0,8; 0) di dalam irisan kedua cakram tersebut.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi terbaik makna syarat (B2).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada latihan basis Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menolak keluarga bola terbuka ℝ² sebagai basis hanya karena irisan dua cakram berbentuk lensa.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kapan koleksi subhimpunan terbuka menjadi basis τ</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Menyimpulkan kapan koleksi subhimpunan terbuka menjadi basis τ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kriteria cepat memeriksa apakah 𝒞 ⊆ τ merupakan basis dari topologi τ yang sudah diketahui.</p>
  <h4>Poin bahasan</h4><p>Teorema 13.2 Munkres: 𝒞 ⊆ τ adalah basis τ ⇔ ∀x ∈ U ∈ τ ∃C ∈ 𝒞 dengan x ∈ C ⊆ U.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila τ sudah ada, cukup cek bahwa tiap titik x di tiap U ∈ τ dapat diapit anggota 𝒞 di dalam U (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji syarat titik-dalam-lingkungan tanpa perlu memverifikasi ulang (B2).</p>
  <h4>Contoh &amp; latihan</h4><p>Di topologi diskrit P(X), keluarga semua singleton 𝒞 = {{x} : x ∈ X} adalah basis terkecilnya karena untuk sembarang x ∈ U selalu x ∈ {x} ⊆ U! Latihan: Tentukan basis terkecil untuk ruang Sierpiński {∅, {a}, {a, b}}.</p>
  <h4>Batas Cakupan</h4><p>Versi praktis untuk mengidentifikasi basis ruang yang sudah ada.</p>
  <h4>Keterkaitan</h4><p>Dasar pengisian tabel basis Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasukkan himpunan tak terbuka ke dalam kandidat basis 𝒞 bagi τ.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa bahwa basis tidak wajib memuat ∅ atau X</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa bahwa basis tidak wajib memuat ∅ atau X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa himpunan kosong ∅ muncul otomatis sebagai gabungan kosong anggota basis.</p>
  <h4>Poin bahasan</h4><p>Ketidakeksistensian syarat ∅ ∈ ℬ; kemunculan X = ⋃ ℬ; contoh basis selang terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis selang terbuka {(a, b) : a kurang dari b} tidak memuat ∅ maupun ℝ, namun topologi yang dibangkitkannya tetap memuat keduanya (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menolak kandidat basis hanya karena tidak memuat ∅ atau X.</p>
  <h4>Contoh &amp; latihan</h4><p>Koleksi singleton {{a}, {b}} pada X = {a, b} tidak memuat ∅ maupun {a, b}, tetapi sah sebagai basis topologi diskrit! Latihan: Sebutkan gabungan anggota basis mana yang menghasilkan ∅ dan mana yang menghasilkan X.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum latihan uji basis Bab 6.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan Bab 12.B.</p>
  <h4>Kesalahan umum</h4><p>Menyaratkan ∅ ∈ ℬ dan X ∈ ℬ saat memeriksa aksioma basis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Uji keluarga sebagai basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan uji dua syarat (B1) dan (B2) untuk menyaring kandidat keluarga ℬ yang sah vs gagal menjadi basis topologi.</p>

  <details>
  <summary><h3>A. Contoh kasus gagal (B2): selang tertutup berpotongan di satu titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Contoh kasus gagal (B2): selang tertutup berpotongan di satu titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan keluarga semua selang tertutup {[a, b] : a kurang dari b} di ℝ bukan basis.</p>
  <h4>Poin bahasan</h4><p>Saksi irisan [0, 1] ∩ [1, 2] = {1}; tiada selang [c, d] dengan c kurang dari d yang muat di {1}.</p>
  <h4>Definisi &amp; notasi</h4><p>Meski {[a, b] : a kurang dari b} mencakup seluruh ℝ (B1 ✓), irisan [0, 1] ∩ [1, 2] = {1} tidak memuat satu pun [c, d] dengan c kurang dari d sehingga gagal (B2) (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari dua anggota yang bersinggungan tepat di satu titik x sehingga irisannya hanya {x}.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil x = 1 ∈ [0, 1] ∩ [1, 2] = {1}; setiap [c, d] dengan c kurang dari d berisi tak hingga titik sehingga tak mungkin ⊆ {1}! Latihan: Periksa apa yang terjadi bila kita membolehkan a ≤ b (termasuk singleton [a, a]).</p>
  <h4>Batas Cakupan</h4><p>Contoh penyangkal klasik syarat (B2).</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan beda tajam selang terbuka vs tertutup.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua koleksi selang otomatis memenuhi (B2).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus gagal (B1): selang di (0, 1) tidak mencakup ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Contoh kasus gagal (B1): selang di (0, 1) tidak mencakup ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan keluarga yang memenuhi (B2) tetapi gagal menutupi seluruh himpunan X.</p>
  <h4>Poin bahasan</h4><p>Cakupan X gagal; titik saksi luar gabungan; perbaikan dengan membatasi X.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi ℬ = {(a, b) : 0 kurang dari a kurang dari b kurang dari 1} gagal menjadi basis pada ℝ karena titik x = 2 tidak berada di anggota mana pun (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gabungan ⋃ ℬ dan bandingkan apakah persis sama dengan X.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan seluruh anggota ℬ hanya (0, 1) ≠ ℝ, sehingga gagal (B1). Namun bila X diperkecil menjadi (0, 1), ℬ langsung sah menjadi basis! Latihan: Tentukan gabungan ℬ = {[n, n+1) : n ∈ ℤ} dan cek (B1) serta (B2) pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Pentingnya selalu memperhatikan himpunan induk X.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian syarat (B1).</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji irisan (B2) dan lupa memeriksa apakah seluruh titik X tercakup.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil pada keluarga garis lurus di bidang ℝ²</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Memeriksa hasil pada keluarga garis lurus di bidang ℝ².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji koleksi semua garis mendatar vs semua garis lurus umum di ℝ².</p>
  <h4>Poin bahasan</h4><p>Garis mendatar saling sejajar/identik (basis sah!); garis umum berpotongan di satu titik (gagal!).</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi semua garis mendatar ℝ × {c} memenuhi (B1) dan (B2) karena irisan dua garis mendatar berbeda adalah kosong! (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan irisan dua anggota berbeda: kosong vs satu titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada garis lurus umum, y = 0 dan y = x berpotongan di {(0, 0)} yang tidak memuat satu pun garis penuh → gagal (B2)! Sebaliknya garis mendatar saja sah menjadi basis (menghasilkan topologi diskrit di sumbu-y × baku di sumbu-x!). Latihan: Cek apakah koleksi semua persegi terbuka sumbu-sejajar di ℝ² memenuhi (B1) dan (B2).</p>
  <h4>Batas Cakupan</h4><p>Contoh geometri memikat perbedaan dua koleksi mirip.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada latihan basis Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira koleksi garis mendatar gagal (B2) karena dua garis berbeda tidak pernah beririsan.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan perbaikan keluarga gagal lewat penutupan irisan</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Menyimpulkan perbaikan keluarga gagal lewat penutupan irisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa menambahkan semua irisan berhingga anggota 𝒞 selalu mengubahnya menjadi basis (persis ide subbasis!).</p>
  <h4>Poin bahasan</h4><p>Dari gagal (B2) menjadi sah; pengantar alami menuju subbasis Bab 8.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 𝒮 menutupi X, maka keluarga semua irisan berhingga anggota 𝒮 selalu memenuhi (B1) dan (B2) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan singleton {x} sebagai irisan [a, x] ∩ [x, b] pada kasus subbab A.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika {[a, b] : a kurang dari b} di ℝ dilengkapi semua singleton {x} (yakni jadi {[a, b] : a ≤ b}), maka (B2) langsung terpenuhi dan membangkitkan topologi diskrit pada ℝ! Latihan: Apa irisan berhingga yang perlu ditambahkan pada garis lurus umum ℝ² agar lolos (B2)?</p>
  <h4>Batas Cakupan</h4><p>Jembatan konseptual sangat halus menuju subbasis Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa menambah singleton pada {[a, b]} melompatkan topologi menjadi diskrit penuh.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa aksioma basis pada himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan memeriksa aksioma basis pada himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga kandidat basis pada X = {1, 2, 3, 4}.</p>
  <h4>Poin bahasan</h4><p>Pengecekan cepat (B1) dan (B2) dengan tabel pasangan irisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa cakupan 1..4 lalu uji setiap pasangan B₁ ∩ B₂ ≠ ∅ (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan satu saksi x ∈ B₁ ∩ B₂ tanpa B₃ bila kandidat ditolak.</p>
  <h4>Contoh &amp; latihan</h4><p>ℬ₁ = {{1, 2}, {2, 3}, {3, 4}} gagal (B2) karena {1, 2} ∩ {2, 3} = {2} tak memuat anggota ℬ₁. Menambahkan {2} dan {3} membuat ℬ₂ = {{1, 2}, {2, 3}, {3, 4}, {2}, {3}} menjadi basis sah! Latihan: Uji kandidat ℬ₃ = {{1, 2}, {3, 4}, {1, 3, 4}} pada X = {1, 2, 3, 4}.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum membangun topologi dari basis Bab 7.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira ℬ₁ sudah cukup sebagai basis hanya karena mencakup {1, 2, 3, 4}.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Membangun topologi dari basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara membentuk seluruh himpunan terbuka τ(ℬ) dari sebuah basis ℬ menggunakan dua definisi setara: ε-δ lokal dan gabungan anggota basis.</p>

  <details>
  <summary><h3>A. Definisi lokal (∀x ∈ U ∃B ∈ ℬ : x ∈ B ⊆ U)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Definisi lokal (∀x ∈ U ∃B ∈ ℬ : x ∈ B ⊆ U).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa keterbukaan himpunan U langsung dari basis tanpa membangun daftar semua gabungan.</p>
  <h4>Poin bahasan</h4><p>Definisi Munkres untuk τ(ℬ); bukti bahwa τ(ℬ) memenuhi ketiga aksioma topologi.</p>
  <h4>Definisi &amp; notasi</h4><p>U ⊆ X disebut terbuka di τ(ℬ) jika untuk setiap x ∈ U terdapat B ∈ ℬ sehingga x ∈ B ⊆ U (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiap titik x ∈ U: apakah tersedia satu lingkungan B ∈ ℬ yang muat utuh di dalam U?</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℬ = {(a, b)} di ℝ, U = (0, 1) ∪ (2, 3) terbuka karena titik di (0, 1) punya B = (0, 1) dan titik di (2, 3) punya B = (2, 3); sebaliknya [0, 1) gagal pada x = 0. Latihan: Gunakan definisi lokal untuk membuktikan ℝ \ {0} terbuka di topologi baku ℝ.</p>
  <h4>Batas Cakupan</h4><p>Definisi paling mudah dipakai saat membuktikan suatu himpunan terbuka.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung dengan bola ε pada ruang metrik Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu himpunan B yang sama untuk seluruh titik x ∈ U (padahal B boleh berbeda tiap x!).</p>
  </details>

  <details>
  <summary><h3>B. Definisi setara: gabungan semua subkoleksi basis</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Definisi setara: gabungan semua subkoleksi basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa τ(ℬ) tepat sama dengan keluarga semua gabungan anggota ℬ.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan definisi lokal vs ⋃ ℬ&#x27;; gabungan kosong menghasilkan ∅.</p>
  <h4>Definisi &amp; notasi</h4><p>Lemma 13.1 Munkres: topologi yang dibangkitkan oleh basis ℬ tepat sama dengan koleksi semua gabungan elemen ℬ (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis U = ⋃_{x ∈ U} B_x untuk satu arah, dan pakai definisi lokal pada tiap x ∈ B_α untuk arah sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada basis diskrit ℬ = {{1}, {2}, {3}}, gabungan dua elemen menghasilkan {1, 2}, {1, 3}, {2, 3}; gabungan tiga elemen menghasilkan {1, 2, 3}; gabungan kosong menghasilkan ∅. Latihan: Daftarkan seluruh anggota τ(ℬ) untuk basis ℬ = {{1}, {1, 2}, {3}} pada X = {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4><p>Definisi konstruktif untuk mendaftar seluruh τ pada himpunan kecil.</p>
  <h4>Keterkaitan</h4><p>Dasar pengisian tabel Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan gabungan kosong ∅ ketika mendaftar semua gabungan.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa bahwa irisan dua elemen τ(ℬ) tetap di τ(ℬ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Memeriksa bahwa irisan dua elemen τ(ℬ) tetap di τ(ℬ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaksikan di mana tepatnya syarat (B2) bekerja dalam pembuktian aksioma irisan.</p>
  <h4>Poin bahasan</h4><p>Bukti U₁ ∩ U₂ ∈ τ(ℬ) menggunakan (B2); peran B₃ ∈ ℬ.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil x ∈ U₁ ∩ U₂; ada B₁, B₂ ∈ ℬ dengan x ∈ B₁ ⊆ U₁ dan x ∈ B₂ ⊆ U₂; oleh (B2) ada B₃ dengan x ∈ B₃ ⊆ B₁ ∩ B₂ ⊆ U₁ ∩ U₂ (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti rantai inklusi tiga lapis: x ∈ B₃ ⊆ B₁ ∩ B₂ ⊆ U₁ ∩ U₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ dengan ℬ = {(a, b)}, jika x ∈ (0, 3) ∩ (2, 5) maka ada B₁ = (0, 3), B₂ = (2, 5), dan B₃ = (2, 3) yang memuat x. Latihan: Lakukan langkah sama untuk x = 2 pada ℝ_l dengan U₁ = [0, 3) dan U₂ = [2, 4).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan alasan keberadaan (B2) dalam definisi basis.</p>
  <h4>Keterkaitan</h4><p>Memperkuat rigor teori Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyimpulkan B₃ ⊆ U₁ ∩ U₂ dari B₁ ⊆ U₁ dan B₂ ⊆ U₂.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat sifat topologi K pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Mencatat sifat topologi K pada ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal contoh terkenal K-topologi ℝ_K dari Munkres memakai himpunan K = {1/n : n ∈ ℤ⁺}.</p>
  <h4>Poin bahasan</h4><p>Basis ℬ_K = {(a, b)} ∪ {(a, b) \ K}; bukti lebih halus ketat dari ℝ baku.</p>
  <h4>Definisi &amp; notasi</h4><p>K-topologi dibangkitkan oleh semua selang terbuka (a, b) bersama himpunan (a, b) \ K di mana K = {1/n : n ∈ ℤ⁺} (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bahwa (−1, 1) \ K terbuka di ℝ_K tetapi tidak terbuka di ℝ baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Titik 0 berada di (−1, 1) \ K, namun setiap selang baku (−δ, δ) memuat 1/n ∈ K untuk n lebih dari 1/δ! Jadi τ_baku ⊊ τ_K. Latihan: Jelaskan mengapa ℝ_K dan ℝ_l tidak saling sebanding (cek [0, 1) vs (−1, 1) \ K).</p>
  <h4>Batas Cakupan</h4><p>Contoh klasik pemisah topologi halus di ℝ.</p>
  <h4>Keterkaitan</h4><p>Melengkapi contoh ℝ_l Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira K = {1/n} adalah himpunan terbuka di ℝ_K (justru komplemennya terhadap selang yang terbuka, sehingga K tertutup!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan membangun τ(ℬ) lengkap dari basis beranggota 4</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan membangun τ(ℬ) lengkap dari basis beranggota 4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung semua gabungan unik dari basis kecil ℬ = {{a}, {b}, {a, b}, {b, c}} yang memenuhi aksioma (B1) dan (B2).</p>
  <h4>Poin bahasan</h4><p>Audit syarat (B2) dulu sebelum membentuk gabungan; penghapusan himpunan ganda.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada X = {a, b, c}, pastikan ℬ lolos (B1) dan (B2) sebelum membentuk τ(ℬ) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil ℬ = {{a}, {b}, {a, b}, {b, c}} (cek {a,b}∩{b,c} = {b} ∈ ℬ ✓) lalu gabungkan semua subkoleksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungan yang terbentuk: ∅, {a}, {b}, {a, b}, {b, c}, {a, b, c} (total 6 himpunan terbuka!). Latihan: Cek apakah {∅, {a}, {b}, {a, b}, {b, c}, X} lulus ketiga aksioma topologi.</p>
  <h4>Batas Cakupan</h4><p>Latihan utuh dari basis ke topologi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung membentuk gabungan dari keluarga yang belum lolos (B2) sehingga hasilnya gagal aksioma irisan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa bahwa basis terpendek tidak menghilangkan titik</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa bahwa basis terpendek tidak menghilangkan titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa gabungan seluruh anggota τ(ℬ) tetap X.</p>
  <h4>Poin bahasan</h4><p>Cek kembali U ∈ τ(ℬ) memuat ∅, X, dan semua anggota ℬ.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu berlaku ℬ ⊆ τ(ℬ) sehingga setiap elemen basis otomatis menjadi himpunan terbuka (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi tiap B ∈ ℬ berada di dalam daftar τ(ℬ).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ℬ = {{a}, {b, c}}, didapat τ(ℬ) = {∅, {a}, {b, c}, X} yang tepat memuat kedua elemen basis, ∅, dan X. Latihan: Tentukan apakah basis ℬ = {{1, 2}, {2, 3}, {2}} pada {1, 2, 3} menghasilkan topologi 5 atau 6 anggota.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum membahas subbasis Bab 8.</p>
  <h4>Keterkaitan</h4><p>Langkah audit akhir pembangkitan topologi.</p>
  <h4>Kesalahan umum</h4><p>Menghapus elemen basis yang besar (seperti {a, b}) dari daftar hasil τ(ℬ).</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Subbasis topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan subbasis 𝒮 sebagai syarat minimal pembangkit topologi: cukup menutupi X tanpa syarat irisan (B2)!</p>

  <details>
  <summary><h3>A. Irisan berhingga anggota subbasis membentuk basis</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Irisan berhingga anggota subbasis membentuk basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan cara mengubah sembarang keluarga penutup 𝒮 menjadi basis ℬ lewat irisan berhingga.</p>
  <h4>Poin bahasan</h4><p>Definisi subbasis (cukup syarat cakupan ⋃ 𝒮 = X); konstruksi ℬ = semua irisan berhingga 𝒮.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah subbasis 𝒮 untuk topologi pada X adalah koleksi subhimpunan X yang gabungannya sama dengan X; koleksi semua irisan berhingga elemen 𝒮 membentuk basis ℬ bagi topologi τ(𝒮) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: (1) pastikan ⋃ 𝒮 = X; (2) ambil semua irisan S₁ ∩ … ∩ Sₙ (termasuk n = 1, dan n = 0 memberi X); (3) bentuk semua gabungan elemen ℬ.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, koleksi sinar terbuka 𝒮 = {(−∞, b) : b ∈ ℝ} ∪ {(a, ∞) : a ∈ ℝ} adalah subbasis! Irisan dua sinar (−∞, b) ∩ (a, ∞) tepat menghasilkan seluruh selang terbuka (a, b) sebagai basis topologi baku ℝ! Latihan: Tentukan irisan berhingga dari {(−∞, 2), (0, ∞), (1, ∞)}.</p>
  <h4>Batas Cakupan</h4><p>Cara paling ringan membangun topologi baru.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pengamatan Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira elemen subbasis sendiri sudah wajib membentuk basis (gagal pada sinar terbuka atau garis lurus!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus subbasis bidang ℝ² (pita vertikal dan horizontal)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Contoh kasus subbasis bidang ℝ² (pita vertikal dan horizontal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangkitkan seluruh persegi terbuka ℝ² dari pita tak hingga searah sumbu-x dan sumbu-y.</p>
  <h4>Poin bahasan</h4><p>Pita vertikal (a, b) × ℝ; pita horizontal ℝ × (c, d); irisan menghasilkan persegi panjang terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi semua pita vertikal dan horizontal pada ℝ² merupakan subbasis bagi topologi baku ℝ² (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Iris satu pita vertikal dengan satu pita horizontal untuk memperoleh persegi panjang terbuka (a, b) × (c, d).</p>
  <h4>Contoh &amp; latihan</h4><p>((1, 3) × ℝ) ∩ (ℝ × (2, 5)) = (1, 3) × (2, 5) — persis elemen basis produk ℝ². Latihan: Tuliskan dua elemen subbasis yang irisannya menghasilkan kotak (−2, 2) × (0, 4).</p>
  <h4>Batas Cakupan</h4><p>Dasar langsung konstruksi topologi produk pada Buku 08.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 06 dengan Buku 08.</p>
  <h4>Kesalahan umum</h4><p>Menulis gabungan dua pita alih-alih irisannya saat membentuk kotak persegi panjang.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil: mengapa syarat (B2) otomatis terpenuhi</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Memeriksa hasil: mengapa syarat (B2) otomatis terpenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa keluarga ℬ = {irisan berhingga dari 𝒮} selalu otomatis memenuhi aksioma basis (B2).</p>
  <h4>Poin bahasan</h4><p>Sifat asosiatif irisan; irisan dua irisan berhingga tetap berupa irisan berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika B₁ = S₁ ∩ … ∩ Sₘ dan B₂ = T₁ ∩ … ∩ Tₙ, maka B₁ ∩ B₂ = S₁ ∩ … ∩ Sₘ ∩ T₁ ∩ … ∩ Tₙ ∈ ℬ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup ambil B₃ = B₁ ∩ B₂ itu sendiri!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 𝒮 = {{1, 2}, {2, 3}} pada X = {1, 2, 3}, maka ℬ = {X, {1, 2}, {2, 3}, {2}} otomatis memenuhi (B2)! Latihan: Bentuk basis ℬ lengkap dari subbasis 𝒮 = {{1, 2, 3}, {2, 3, 4}, {3, 4}} pada X = {1, 2, 3, 4}.</p>
  <h4>Batas Cakupan</h4><p>Bukti sangat pendek dan elegan.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa subbasis bekerja tanpa syarat (B2).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan irisan 3 himpunan saat membangun ℬ dari 𝒮.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat topologi terkecil yang memuat 𝒮</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Menyimpulkan sifat topologi terkecil yang memuat 𝒮.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami karakterisasi τ(𝒮) sebagai irisan semua topologi pada X yang memuat 𝒮.</p>
  <h4>Poin bahasan</h4><p>Karakterisasi &#x27;topologi terkasar yang memuat 𝒮&#x27;; kaitan dengan Bab 4.D.</p>
  <h4>Definisi &amp; notasi</h4><p>τ(𝒮) tepat sama dengan irisan seluruh topologi pada X yang memuat koleksi 𝒮 (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap topologi yang memuat 𝒮 wajib memuat semua irisan berhingganya (ℬ) lalu semua gabungannya (τ(𝒮)).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b, c}, subbasis 𝒮 = {{a, b}, {b, c}} menghasilkan basis ℬ = {X, {a, b}, {b, c}, {b}} dan topologi 5 anggota {∅, {b}, {a, b}, {b, c}, X}. Tak ada topologi lebih kecil yang memuat keduanya! Latihan: Tentukan topologi terkecil yang memuat {{1, 2}, {1, 3}} pada {1, 2, 3}.</p>
  <h4>Batas Cakupan</h4><p>Sifat universal terpenting konsep subbasis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 4.D dan Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka irisan berhingga kosong tidak perlu menghasilkan X.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa apakah setiap basis juga otomatis subbasis</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa apakah setiap basis juga otomatis subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa setiap basis ℬ sekaligus merupakan subbasis untuk topologi yang sama.</p>
  <h4>Poin bahasan</h4><p>Inklusi ℬ ⊆ ℬ_sub; tiadanya perubahan topologi; efisiensi penyederhanaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap B₁ ∩ … ∩ Bₙ ∈ τ(ℬ), menambahkan irisan berhingga pada basis ℬ tidak menambah himpunan terbuka baru di τ(ℬ) (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kesetaraan τ_sub(ℬ) = τ(ℬ).</p>
  <h4>Contoh &amp; latihan</h4><p>Selang terbuka {(a, b)} adalah basis sekaligus subbasis bagi ℝ baku; namun sinar terbuka {(−∞, b), (a, ∞)} hanya subbasis (bukan basis!). Latihan: Jelaskan perbedaan utama peran basis vs subbasis dalam 1 kalimat.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum mendalami topologi hasil bangun subbasis Bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta hubungan 𝒮 → ℬ → τ.</p>
  <h4>Kesalahan umum</h4><p>Mengira &#x27;subbasis&#x27; berarti tidak boleh memenuhi syarat basis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Topologi hasil bangun subbasis</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan pembangunan topologi baru dari berbagai subbasis non-standar pada ℝ, ℝ², dan himpunan berhingga.</p>

  <details>
  <summary><h3>A. Subbasis sinar tertutup kiri [a, ∞) pada ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Subbasis sinar tertutup kiri [a, ∞) pada ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan topologi yang dibangkitkan oleh koleksi semua sinar tertutup [a, ∞).</p>
  <h4>Poin bahasan</h4><p>Irisan dua sinar tertutup tetap berupa sinar tertutup; bentuk himpunan terbuka non-baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena [a, ∞) ∩ [b, ∞) = [max(a, b), ∞), koleksi {[a, ∞) : a ∈ ℝ} sudah merupakan basis! (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan sembarang subkoleksi [a_α, ∞): hasilnya [inf a_α, ∞) atau (inf a_α, ∞).</p>
  <h4>Contoh &amp; latihan</h4><p>Himpunan (0, ∞) = ⋃_(n≥1) [1/n, ∞) terbuka di topologi ini, tetapi (0, 1) tidak terbuka! Latihan: Tentukan apakah titik tunggal {0} tertutup atau terbuka di topologi ini.</p>
  <h4>Batas Cakupan</h4><p>Contoh topologi tak-Hausdorff tak-metrisabel di ℝ.</p>
  <h4>Keterkaitan</h4><p>Melengkapi contoh subbasis sinar terbuka Bab 8.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambahkan [a, ∞) dengan (−∞, b] menghasilkan selang terbuka (seharusnya menghasilkan [a, b] dan singleton {a}, jadi topologi diskrit!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus subbasis yang langsung menghasilkan topologi diskrit</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Contoh kasus subbasis yang langsung menghasilkan topologi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa subbasis sinar tertutup dua arah {[a, ∞), (−∞, b]} membangkitkan topologi diskrit pada ℝ.</p>
  <h4>Poin bahasan</h4><p>Irisan [x, ∞) ∩ (−∞, x] = {x}; kemunculan semua singleton; lonjakan ke diskrit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika setiap {x} dapat ditulis sebagai irisan berhingga anggota 𝒮, maka τ(𝒮) pasti berupa topologi diskrit P(X) (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup periksa apakah setiap titik x adalah perpotongan dua anggota 𝒮.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk setiap x ∈ ℝ, {x} = [x, ∞) ∩ (−∞, x] ∈ ℬ(𝒮), sehingga seluruh subhimpunan ℝ menjadi terbuka! Latihan: Apa topologi yang dibangkitkan oleh subbasis {[a, b) : a kurang dari b} ∪ {(a, b] : a kurang dari b} pada ℝ?</p>
  <h4>Batas Cakupan</h4><p>Peringatan penting saat menggabungkan dua arah setengah-terbuka.</p>
  <h4>Keterkaitan</h4><p>Menjawab latihan subbab B dengan kejutan indah: diskrit!</p>
  <h4>Kesalahan umum</h4><p>Mengira menggabungkan basis batas-bawah ℝ_l dan batas-atas ℝ_u memberi topologi baku ℝ.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil subbasis dari komplemen himpunan hingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Memeriksa hasil subbasis dari komplemen himpunan hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa koleksi 𝒮 = {X \ {x} : x ∈ X} membangkitkan topologi kofinit τ_cf.</p>
  <h4>Poin bahasan</h4><p>Irisan berhingga X \ {x₁} ∩ … ∩ X \ {xₙ} = X \ {x₁, …, xₙ}; kesamaan penuh dengan τ_cf.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan X beranggota ≥ 2, subbasis semua komplemen singleton {X \ {x} : x ∈ X} selalu membangkitkan topologi kofinit τ_cf (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil irisan berhingga untuk mendapat semua komplemen berhingga, lalu tambahkan ∅ dan X.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, irisan (ℝ \ {1}) ∩ (ℝ \ {2}) ∩ (ℝ \ {3}) = ℝ \ {1, 2, 3} ∈ ℬ(𝒮). Jadi 𝒮 jauh lebih ringkas daripada menuliskan seluruh τ_cf! Latihan: Periksa apakah 𝒮 = {X \ {x} : x ∈ X} menutupi X saat |X| = 1 (kasus khusus!).</p>
  <h4>Batas Cakupan</h4><p>Contoh sangat elegan efisiensi subbasis.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengecek syarat cakupan (B1) pada kasus |X| = 1 (di mana X \ {a} = ∅ gagal menutupi X!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat subbasis dari dua topologi τ₁ ∪ τ₂</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Mencatat subbasis dari dua topologi τ₁ ∪ τ₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangkitkan topologi terkecil yang sekaligus memuat dua topologi τ₁ dan τ₂.</p>
  <h4>Poin bahasan</h4><p>Supremum (join) dua topologi τ₁ ∨ τ₂ = τ(τ₁ ∪ τ₂); konstruksi basis {U ∩ V : U ∈ τ₁, V ∈ τ₂}.</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun τ₁ ∪ τ₂ jarang menjadi topologi, ia selalu menjadi subbasis bagi topologi join τ₁ ∨ τ₂ (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena τ₁ dan τ₂ tertutup terhadap irisan berhingga, basis join cukup berupa semua pasangan tunggal U ∩ V (U ∈ τ₁, V ∈ τ₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b}, join dua Sierpiński {∅, {a}, X} dan {∅, {b}, X} memiliki basis {∅, {a}, {b}, X} yang tepat menjadi topologi diskrit! Latihan: Tentukan join dari ℝ_l (batas bawah) dan ℝ_u (batas atas) pada ℝ.</p>
  <h4>Batas Cakupan</h4><p>Menutup teka-teki dari Bab 4.D.</p>
  <h4>Keterkaitan</h4><p>Dualitas sempurna terhadap irisan τ₁ ∩ τ₂.</p>
  <h4>Kesalahan umum</h4><p>Mengira τ₁ ∪ τ₂ langsung merupakan τ₁ ∨ τ₂ tanpa mengambil irisan U ∩ V.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa aksioma dan menghitung |τ(𝒮)|</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan memeriksa aksioma dan menghitung |τ(𝒮)|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung semua elemen topologi yang dibangkitkan oleh 𝒮 = {{1, 2}, {2, 3}, {3, 4}} pada X = {1, 2, 3, 4}.</p>
  <h4>Poin bahasan</h4><p>Langkah terurut 𝒮 → ℬ → τ(𝒮); pencacahan anggota akhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar dahulu semua irisan berhingga (ℬ), lalu gabungkan semua subkoleksi uniknya (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai singleton yang muncul sebagai hasil irisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Basis ℬ = {X, {1,2}, {2,3}, {3,4}, {2}, {3}}. Gabungan menghasilkan ∅, {2}, {3}, {2,3}, {1,2}, {3,4}, {1,2,3}, {2,3,4}, {1,2,3,4} (9 himpunan terbuka!). Latihan: Cek apakah {1} atau {4} terbuka di τ(𝒮).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum mengkaji hubungan topologi dan metrik Bab 10.</p>
  <h4>Keterkaitan</h4><p>Latihan sintesis penuh alur 𝒮 → ℬ → τ.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan {1, 2, 3} = {1, 2} ∪ {2, 3} dalam hasil akhir.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Topologi dan metrik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan topologi yang berasal dari metrik (metrisabel) terhadap ruang topologi abstrak yang gagal memiliki metrik.</p>

  <details>
  <summary><h3>A. Contoh pembanding ruang metrisabel vs tak metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Contoh pembanding ruang metrisabel vs tak metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menempatkan ruang Euclidean dan diskrit di sisi metrisabel serta Sierpiński dan kofinit tak hingga di sisi tak metrisabel.</p>
  <h4>Poin bahasan</h4><p>Pengertian ruang metrisabel; uji sifat Hausdorff; daftar contoh pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang topologi (X, τ) disebut metrisabel bila ada metrik d pada X sehingga τ = τ(d) (Munkres, 2000, Bab 2, §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat wajib ruang metrik (misal Hausdorff) untuk membuktikan suatu ruang TIDAK metrisabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Topologi diskrit selalu metrisabel (lewat metrik diskrit d₀(x, y) = 1 untuk x ≠ y). Sebaliknya topologi tak diskrit pada |X| ≥ 2 dan kofinit pada ℝ tidak Hausdorff sehingga tidak metrisabel! Latihan: Buktikan dua himpunan terbuka tak kosong di (ℝ, τ_cf) selalu beririsan.</p>
  <h4>Batas Cakupan</h4><p>Pengantar awal masalah metrisasi (didalami di Buku 15–18).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Buku 05 dan Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap topologi yang tertutup dan rapi seperti τ_cf pasti berasal dari sebuah metrik.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil: basis bola terbuka pada ruang metrik</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa hasil: basis bola terbuka pada ruang metrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa koleksi semua bola terbuka {B_d(x, r) : x ∈ X, r lebih dari 0} selalu memenuhi syarat basis.</p>
  <h4>Poin bahasan</h4><p>Verifikasi (B1) lewat x ∈ B(x, 1); verifikasi (B2) lewat δ = min(r₁ − d(x, x₁), r₂ − d(x, x₂)).</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi metrik τ(d) adalah topologi yang dibangkitkan oleh basis semua bola terbuka B_d(x, r) (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan ketaksamaan segitiga untuk membuktikan B(x, δ) ⊆ B(x₁, r₁) ∩ B(x₂, r₂).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, bola terbuka B(x, r) tepat berupa selang (x − r, x + r), sehingga topologi metrik Baku ℝ sama persis dengan topologi basis selang terbuka! Latihan: Tunjukkan bahwa bola berjari-jari rasional {B_d(x, q) : x ∈ X, q ∈ ℚ⁺} juga merupakan basis τ(d).</p>
  <h4>Batas Cakupan</h4><p>Menyatukan definisi terbuka Buku 05 dengan definisi basis Buku 06.</p>
  <h4>Keterkaitan</h4><p>Landasan semua contoh ruang metrisabel.</p>
  <h4>Kesalahan umum</h4><p>Mengira bola tertutup {y : d(x, y) ≤ r} juga membangkitkan topologi metrik yang sama (gagal sebab B_tutup(0, 1) tidak terbuka di ℝ!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan sifat T₂ (Hausdorff) sebagai saringan cepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan sifat T₂ (Hausdorff) sebagai saringan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan setiap ruang metrik selalu Hausdorff sehingga ruang non-Hausdorff otomatis tak metrisabel.</p>
  <h4>Poin bahasan</h4><p>Pemisahan dua titik x ≠ y dengan r = d(x, y)/2; sifat tak-Hausdorff pada τ_cf tak hingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang disebut Hausdorff jika untuk setiap x ≠ y ada U, V ∈ τ dengan x ∈ U, y ∈ V, dan U ∩ V = ∅ (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menolak metrisabilitas, tunjukkan dua titik x ≠ y yang setiap lingkungannya selalu bertabrakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (ℝ, τ_cf), bila U, V ≠ ∅ terbuka, maka ℝ \ (U ∩ V) = (ℝ \ U) ∪ (ℝ \ V) berhingga, sementara ℝ tak hingga ⇒ U ∩ V ≠ ∅! Jadi (ℝ, τ_cf) tidak Hausdorff dan tidak metrisabel. Latihan: Cek sifat Hausdorff pada ruang Sierpiński {∅, {a}, {a, b}}.</p>
  <h4>Batas Cakupan</h4><p>Saringan negatif paling ampuh di topologi umum.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada kajian Buku 07 dan Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat Hausdorff sudah cukup untuk menjamin metrisabel (contoh tandingan: ℝ_l Hausdorff tetapi tidak metrisabel!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat peran metrik sama pada dua basis berbeda</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat peran metrik sama pada dua basis berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa basis bola d₁ dan basis bola d₂ membangkitkan τ yang sama jika d₁ ~ d₂.</p>
  <h4>Poin bahasan</h4><p>Kesetaraan dua basis bola; hubungan langsung ke Lemma 13.3.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua metrik ekuivalen topologis pada X tepat menghasilkan dua basis yang setara menurut Lemma 13.3 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bola satuan persegi B_∞ dan bola cakram B₂ memakai inklusi bersarang Buku 05 Bab 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ², basis persegi terbuka {(a, b) × (c, d)} dan basis cakram terbuka {B₂(p, r)} membangkitkan topologi yang identik meski bentuk elemen basisnya berbeda! Latihan: Tentukan apakah basis belah ketupat terbuka {B₁(p, r)} juga membangkitkan topologi sama.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan Buku 05 secara mulus dengan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi ℝ² berubah jika basis cakram diganti basis persegi panjang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa apakah topologi kecil 2 dan 3 titik metrisabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan memeriksa apakah topologi kecil 2 dan 3 titik metrisabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji mana dari topologi pada |X| = 2 dan |X| = 3 yang metrisabel.</p>
  <h4>Poin bahasan</h4><p>Akibat Bab 17.B Buku 05: satu-satunya topologi metrisabel pada himpunan berhingga adalah topologi diskrit!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan berhingga X, hanya topologi diskrit P(X) yang Hausdorff dan metrisabel (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek langsung apakah seluruh singleton {x} terbuka di τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 topologi pada X = {a, b}, hanya 1 (diskrit) yang metrisabel; dari 29 topologi pada X = {a, b, c}, hanya 1 (diskrit) yang metrisabel! Latihan: Jelaskan dalam 1 kalimat mengapa 28 topologi lain pada 3 titik tidak metrisabel.</p>
  <h4>Batas Cakupan</h4><p>Fakta mengejutkan yang sangat mudah dibuktikan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 05 Bab 17.B ke Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Mengira ruang Sierpiński dapat diberi metrik khusus.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa basis untuk membedakan topologi tak metrisabel di ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa basis untuk membedakan topologi tak metrisabel di ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati dua ruang Hausdorff pada ℝ: ℝ_baku (metrisabel) vs ℝ_l (tidak metrisabel).</p>
  <h4>Poin bahasan</h4><p>Keterbilangan kedua vs gagal terbilang kedua; sinyal awal separabilitas.</p>
  <h4>Definisi &amp; notasi</h4><p>Basis ℝ_l selalu tak terbilang karena setiap titik x membutuhkan satu elemen [x, b_x) dengan ujung kiri tepat di x (Munkres, 2000, Bab 2, §16 &amp; §20).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta: setiap ruang metrik separabel selalu punya basis terbilang, sedangkan ℝ_l separabel (ℚ padat) tetapi tak punya basis terbilang!</p>
  <h4>Contoh &amp; latihan</h4><p>Ujung kiri setiap anggota basis ℝ_l yang menutupi x harus tepat x agar tiada titik kiri ikut masuk, sehingga jumlah minimum anggota basis ℝ_l minimal |ℝ| (tak terbilang!). Latihan: Jelaskan mengapa ℚ tetap padat di ℝ_l.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum tabel basis Bab 11.</p>
  <h4>Keterkaitan</h4><p>Membuka rasa ingin tahu menuju Buku 15–18.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap ruang topologi yang Hausdorff dan separabel otomatis metrisabel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel basis pada beberapa topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun tabel referensi ringkas yang memasangkan topologi terkenal dengan salah satu basis dan subbasis paling ringkasnya.</p>

  <details>
  <summary><h3>A. Merumuskan kolom topologi, basis, dan subbasis</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Merumuskan kolom topologi, basis, dan subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan format tabel acuan yang jelas agar mudah dibandingkan lintas ruang.</p>
  <h4>Poin bahasan</h4><p>Kolom inti: nama topologi, ruang X, basis ringkas ℬ, subbasis 𝒮, dan sifat metrisabel.</p>
  <h4>Definisi &amp; notasi</h4><p>Susun 5 kolom: Ruang X | Topologi τ | Basis ℬ | Subbasis 𝒮 | Metrisabel? (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun header tabel lima kolom baku: Ruang X, Topologi τ, Basis ℬ, Subbasis 𝒮, dan Metrisabel?; pastikan setiap baris menyebutkan anggota pembentuk secara eksplisit.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: ℝ | τ_baku | {(a, b)} | {(−∞, b), (a, ∞)} | Ya.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan kolom ruang X sehingga sifat metrisabel menjadi ambigu.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan kolom basisnya secara baku</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Menuliskan kolom basisnya secara baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap baris basis mencantumkan syarat domain parameter seperti a kurang dari b atau q ∈ ℚ⁺.</p>
  <h4>Poin bahasan</h4><p>Ketepatan notasi himpunan pembangun; pencegahan selang kosong tak sengaja.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis tegas syarat a kurang dari b untuk selang terbuka (a, b) dan [a, b) (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan basis ℬ secara baku tanpa mengulang anggota redundant: urutkan himpunan menurut kardinalitas dan tandai dengan jelas apakah ℬ minimal terhadap inklusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Baku: {(p, q) : p, q ∈ ℚ, p kurang dari q} untuk basis terbilang ℝ.</p>
  <h4>Batas Cakupan</h4><p>Standar notasi seragam.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah ketik parameter pada tabel.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat a kurang dari b sehingga (2, 1) ikut tertulis tanpa keterangan.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian enam topologi terkenal</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian enam topologi terkenal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengisi lengkap baris diskrit, tak diskrit, ℝ baku, ℝ_l, ℝ², dan τ_cf.</p>
  <h4>Poin bahasan</h4><p>Enam ruang paling sering ditemui pada mata kuliah Topologi S1.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi setiap basis memenuhi (B1) dan (B2) pada ruang masing-masing (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi enam baris topologi terkenal (indiskrit, diskrit, Sierpiński, kofinit, ℝ_baku, ℝ_l) dengan mendaftarkan bentuk umum anggota ℬ dan subbasis 𝒮 yang paling ringkas.</p>
  <h4>Contoh &amp; latihan</h4><p>1) Diskrit: {{x}}; 2) Tak diskrit: {X}; 3) ℝ baku: {(a, b)}; 4) ℝ_l: {[a, b)}; 5) ℝ² baku: {(a, b)×(c, d)}; 6) τ_cf pada X tak hingga: τ_cf sendiri (subbasis: {X\{x}}). Latihan: Tambahkan baris ke-7 untuk ruang Sierpiński {a, b}.</p>
  <h4>Batas Cakupan</h4><p>Tabel rujukan inti sepanjang studi topologi.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali pada Buku 07 dan 08.</p>
  <h4>Kesalahan umum</h4><p>Menulis basis ℝ² hanya memakai garis sejajar tanpa irisan kedua arah.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel memakai syarat (B1) dan (B2)</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa hasil tabel memakai syarat (B1) dan (B2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit seluruh baris tabel terhadap dua aksioma basis tanpa harus menurunkan semua elemen τ.</p>
  <h4>Poin bahasan</h4><p>Uji cepat cakupan X dan irisan pasangan anggota.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiap baris, cek satu titik umum x ∈ X dan satu irisan B₁ ∩ B₂ ≠ ∅ (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji setiap baris tabel terhadap dua syarat basis: (B1) ⋃ℬ = X; (B2) untuk setiap B₁, B₂ ∈ ℬ dan x ∈ B₁ ∩ B₂, ada B₃ ∈ ℬ sehingga x ∈ B₃ ⊆ B₁ ∩ B₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baris ℝ_l: [a, b) ∩ [c, d) = [max(a, c), min(b, d)) ∈ ℬ bila tak kosong (lolos!). Latihan: Audit baris ℝ² dengan basis persegi terbuka.</p>
  <h4>Batas Cakupan</h4><p>Standar kendali mutu tabel.</p>
  <h4>Keterkaitan</h4><p>Mencegah lolosnya subbasis di kolom basis.</p>
  <h4>Kesalahan umum</h4><p>Menaruh koleksi sinar terbuka {(−∞, b), (a, ∞)} di kolom basis (seharusnya di kolom subbasis!).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa basis terkecil pada contoh berhingga</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa basis terkecil pada contoh berhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat ukuran basis minimum pada ruang diskrit, tak diskrit, dan Sierpiński.</p>
  <h4>Poin bahasan</h4><p>Perbandingan |ℬ_min| terhadap |τ|; penghematan ruang penulisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ruang topologi berhingga, basis terkecil selalu berupa kumpulan N_x = ⋂ {U ∈ τ : x ∈ U} (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada ruang berhingga X, bentuk himpunan terkecil U_x = ⋂{U ∈ τ : x ∈ U} untuk tiap x ∈ X; kumpulkan {U_x : x ∈ X} dan buang duplikat untuk memperoleh basis minimal tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {1, 2, 3} diskrit: |τ| = 8 tetapi |ℬ_min| = 3 ({{1}, {2}, {3}}). Latihan: Hitung |τ| dan |ℬ_min| untuk topologi {∅, {1}, {2, 3}, X}.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum bedah kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat praktis konsep basis.</p>
  <h4>Kesalahan umum</h4><p>Menghitung ∅ ke dalam basis terkecil sehingga angkanya lebih besar satu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ruang topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling lazim dalam memeriksa aksioma topologi, basis, dan subbasis beserta langkah perbaikan langsung.</p>

  <details>
  <summary><h3>A. Memakai irisan tak berhingga saat menolak topologi</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Memakai irisan tak berhingga saat menolak topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan salah kaprah bahwa topologi harus tertutup terhadap irisan tak berhingga.</p>
  <h4>Poin bahasan</h4><p>Aksioma irisan berhingga saja; contoh tandingan ⋂ (−1/n, 1/n) = {0} di ℝ.</p>
  <h4>Definisi &amp; notasi</h4><p>Aksioma ketiga hanya mewajibkan irisan BERHINGGA (U₁ ∩ … ∩ Uₙ ∈ τ), bukan irisan tak berhingga (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap contoh penyangkal aksioma irisan hanya memakai 2 himpunan (atau n berhingga).</p>
  <h4>Contoh &amp; latihan</h4><p>Menolak topologi baku ℝ dengan alasan ⋂ (−1/n, 1/n) = {0} tidak terbuka adalah keliru! Latihan: Koreksi argumen penolakan tersebut agar benar.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan nomor satu pada ujian awal topologi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira gabungan juga hanya disyaratkan berhingga (terbalik dari yang benar!).</p>
  </details>

  <details>
  <summary><h3>B. Lupa himpunan kosong ∅ dan seluruh ruang X</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Lupa himpunan kosong ∅ dan seluruh ruang X.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan dampak melewatkan ∅ atau X dalam memeriksa aksioma topologi.</p>
  <h4>Poin bahasan</h4><p>Contoh τ_cf tanpa ∅; contoh koleksi {∅, {a}} tanpa X.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu periksa ∅ ∈ τ dan X ∈ τ paling awal sebelum menghitung gabungan dan irisan (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat khusus pada τ_cf: X \ ∅ = X tak hingga, sehingga ∅ wajib ditambahkan secara eksplisit!</p>
  <h4>Contoh &amp; latihan</h4><p>Koleksi K = {U ⊆ ℝ : ℝ \ U berhingga} bukan topologi karena ∅ ∉ K. Latihan: Apa yang kurang pada {U ⊆ {1, 2, 3} : |U| ≥ 2} agar menjadi topologi?</p>
  <h4>Batas Cakupan</h4><p>Pencegahan kesalahan paling sepele namun fatal.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Sebaliknya, menolak sebuah BASIS hanya karena ∅ tidak ada di dalam basis (lihat Bab 5.E!).</p>
  </details>

  <details>
  <summary><h3>C. Salah menyebut keluarga gagal (B2) sebagai basis</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Salah menyebut keluarga gagal (B2) sebagai basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan risiko menyebut subbasis (seperti sinar terbuka atau selang tertutup [a, b]) sebagai basis.</p>
  <h4>Poin bahasan</h4><p>Uji saksi x ∈ B₁ ∩ B₂; perbedaan basis vs subbasis.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebelum melabeli keluarga sebagai basis, wajib menguji apakah tiap irisan B₁ ∩ B₂ memuat B₃ ∈ ℬ di sekitar setiap titik x di dalamnya (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari dua anggota yang bersinggungan kecil (di satu titik atau satu segmen pendek).</p>
  <h4>Contoh &amp; latihan</h4><p>Keluarga semua lingkaran (kulit S¹) di ℝ² bukan basis sebab dua lingkaran berpotongan di 2 titik saja. Latihan: Selidiki apakah keluarga semua daerah segitiga sama sisi terbuka di ℝ² memenuhi (B1) dan (B2).</p>
  <h4>Batas Cakupan</h4><p>Memperkuat pembedaan tajam basis vs subbasis.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira karena ℬ menghasilkan topologi lewat irisan berhingga maka ℬ adalah basis.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki bukti aksioma yang belum tuntas</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Cara memperbaiki bukti aksioma yang belum tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar periksa empat langkah: cek ∅ &amp; X, cek gabungan sembarang, cek irisan berhingga, dan cek notasi.</p>
  <h4>Poin bahasan</h4><p>Audit langkah demi langkah; ketepatan bukti umum vs contoh.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat membuktikan τ adalah topologi, larang penggunaan hanya dua contoh angka — gunakan notasi keluarga indeks {U_α} (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan jelas blok bukti (1), (2), dan (3) dengan tanda penutup masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti gabungan pada τ_cf harus menulis X \ (⋃_α U_α) = ⋂_α (X \ U_α), bukan hanya X \ (U₁ ∪ U₂). Latihan: Perbaiki bukti gabungan dua himpunan pada τ_cc menjadi bukti gabungan sembarang.</p>
  <h4>Batas Cakupan</h4><p>Panduan audit bukti mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup celah error sebelum latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Membuktikan irisan tak hingga pada gabungan dan terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat perbedaan &#x27;bukan terbuka&#x27; vs &#x27;tertutup&#x27;</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat perbedaan &#x27;bukan terbuka&#x27; vs &#x27;tertutup&#x27;.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan logika menganggap komplemen sifat &#x27;terbuka&#x27; adalah &#x27;tertutup&#x27;.</p>
  <h4>Poin bahasan</h4><p>Empat status himpunan: terbuka saja, tertutup saja, clopen, dan bukan keduanya.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebuah himpunan bagian E ⊆ X dapat berupa: (1) terbuka saja, (2) tertutup saja, (3) keduanya sekaligus (clopen), atau (4) bukan keduanya (Munkres, 2000, Bab 2, §17).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji keanggotaan E ∈ τ dan (X \ E) ∈ τ secara terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ baku, selang setengah terbuka [0, 1) tidak terbuka sekaligus tidak tertutup! Latihan: Tentukan status keempat kategori untuk ∅, ℝ, [0, 1], dan [0, 1) di ℝ baku.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum latihan aksioma Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 1.C.</p>
  <h4>Kesalahan umum</h4><p>Menyebut [0, 1) tertutup hanya karena ia tidak terbuka.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan aksioma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah memeriksa aksioma topologi pada himpunan tiga titik, empat titik, serta soal campuran.</p>

  <details>
  <summary><h3>A. Soal tiga titik X = {a, b, c}</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal tiga titik X = {a, b, c}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji tiga kandidat koleksi pada tiga titik untuk menentukan status sah atau gagal.</p>
  <h4>Poin bahasan</h4><p>Audit lengkap ketiga aksioma; pencatatan saksi kegagalan spesifik.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa ∅, X, semua pasangan gabungan, dan semua pasangan irisan (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada X = {a, b, c}, tetapkan kandidat koleksi lalu uji semua pasangan irisan U₁ ∩ U₂ dan gabungan U₁ ∪ U₂ di luar ∅ dan X untuk memutuskan sah atau gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kandidat 1: {∅, {a}, {b, c}, X} (SAH). Kandidat 2: {∅, {a}, {b}, {a, b, c}} (GAGAL: {a, b} hilang). Kandidat 3: {∅, {a, b}, {b, c}, {a, c}, X} (GAGAL: {a}, {b}, {c} hilang!). Latihan: Tentukan semua himpunan tertutup untuk Kandidat 1.</p>
  <h4>Batas Cakupan</h4><p>Latihan pemanasan himpunan 3 titik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Berhenti mengecek setelah melihat ∅ dan X sudah ada.</p>
  </details>

  <details>
  <summary><h3>B. Soal empat titik X = {1, 2, 3, 4}</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal empat titik X = {1, 2, 3, 4}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa koleksi yang lebih besar seperti {∅, {1}, {2}, {1, 2}, {3, 4}, {1, 3, 4}, {2, 3, 4}, X}.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan gabungan terstruktur; cek irisan pasangan dua himpunan 3-elemen.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji irisan semua pasangan U₁, U₂ yang keduanya ≠ ∅, X (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada X = {1, 2, 3, 4}, gunakan daftar pasangan irisan biner dan gabungan tak-trivial; segera catat satu contoh penyangkal begitu ada hasil operasi yang jatuh di luar koleksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada koleksi di atas: {1, 3, 4} ∩ {2, 3, 4} = {3, 4} (ada!), {1} ∪ {3, 4} = {1, 3, 4} (ada!), {2} ∪ {3, 4} = {2, 3, 4} (ada!), {1, 2} ∪ {3, 4} = X (ada!) → SAH (total 8 anggota)! Latihan: Cek apakah menghapus {3, 4} merusak koleksi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Latihan ketelitian pada n = 4.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan topologi non-diskrit ber-8 anggota.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan irisan dua himpunan 3-elemen seperti {1, 3, 4} ∩ {2, 3, 4}.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran pada himpunan tak hingga ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran pada himpunan tak hingga ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah keluarga semua himpunan memuat titik 0 (ditambah ∅) adalah topologi.</p>
  <h4>Poin bahasan</h4><p>Contoh topologi titik khusus (particular point topology) τ_p.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk titik tetap p ∈ X, koleksi τ_p = {∅} ∪ {U ⊆ X : p ∈ U} selalu merupakan topologi pada X! (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek: p ada di X; gabungan tak kosong memuat p; irisan berhingga tak kosong dari himpunan yang memuat p tetap memuat p!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ dengan p = 0, {0} terbuka (memuat 0!), tetapi {1} tidak terbuka. Topologi ini akan muncul lagi pada nama &#x27;topologi titik khusus/kolom&#x27; di Buku 07! Latihan: Cek apakah koleksi semua himpunan yang TIDAK memuat 0 (ditambah ℝ) juga topologi (topologi titik terkecuali!).</p>
  <h4>Batas Cakupan</h4><p>Jembatan menawan menuju Buku 07 (Topologi Kolom).</p>
  <h4>Keterkaitan</h4><p>Menguji kemampuan bukti umum indeks α.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan ∅ pada topologi titik khusus sehingga gagal aksioma 1.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci verifikasi lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan kunci verifikasi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kunci serta saksi pelanggaran untuk seluruh soal A–C.</p>
  <h4>Poin bahasan</h4><p>Setiap status GAGAL menyertakan tepat satu operasi yang melanggar aksioma.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis tegas: aksioma mana yang gagal beserta hasil himpunannya (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan kunci verifikasi dengan tiga bagian per soal: status (sah/gagal), saksi aksioma yang gagal (bila ada), atau daftar lengkap semua anggota yang wajib ditambahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk soal C latihan (excluded point): {U ⊆ ℝ : 0 ∉ U} ∪ {ℝ} SAH karena gabungan himpunan tanpa 0 tetap tak memuat 0, dan irisan berhingga tetap tak memuat 0! Latihan: Sebutkan semua himpunan tertutup pada topologi titik khusus p = 0.</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;tidak memenuhi aksioma&#x27; tanpa menunjuk aksioma ke berapa.</p>
  </details>

  <details>
  <summary><h3>E. Latihan melengkapi koleksi menjadi topologi terkecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan melengkapi koleksi menjadi topologi terkecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan seluruh himpunan wajib yang harus ditambahkan agar {{a}, {b, c}} pada {a, b, c} menjadi topologi.</p>
  <h4>Poin bahasan</h4><p>Menutup terhadap irisan, gabungan, dan ∅, X.</p>
  <h4>Definisi &amp; notasi</h4><p>Proses penutupan = memperlakukan koleksi awal sebagai subbasis 𝒮 lalu membentuk τ(𝒮) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membangun topologi terkecil τ(𝒞) yang memuat koleksi 𝒞: (1) tambahkan ∅ dan X; (2) tutup terhadap irisan berhingga membentuk basis ℬ; (3) ambil semua gabungan dari anggota ℬ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari {{a}, {b, c}}: irisan keduanya ∅, gabungannya X → didapat {∅, {a}, {b, c}, X} (4 anggota). Latihan: Lengkapi koleksi {{1, 2}, {2, 3, 4}} pada X = {1, 2, 3, 4} menjadi topologi terkecil.</p>
  <h4>Batas Cakupan</h4><p>Menghubungkan aksioma Bab 2 dengan subbasis Bab 8.</p>
  <h4>Keterkaitan</h4><p>Persiapan latihan basis Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan himpunan berlebih (seperti {b} dan {c}) yang sebenarnya tidak dipaksa aksioma.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa basis terkecil untuk seluruh topologi sah di A–C</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa basis terkecil untuk seluruh topologi sah di A–C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari basis minimum ℬ_min bagi topologi sah yang sudah diperoleh.</p>
  <h4>Poin bahasan</h4><p>Hitung N_x = ⋂ {U ∈ τ : x ∈ U} untuk tiap titik x.</p>
  <h4>Definisi &amp; notasi</h4><p>Koleksi {N_x : x ∈ X} selalu menjadi basis pada topologi titik khusus τ_p (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap topologi sah di paket soal A–C, hitung himpunan terbuka terkecil U_x bagi setiap elemen x ∈ X, lalu susun {U_x} sebagai basis minimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada topologi titik khusus p = 0 di ℝ: N₀ = {0} dan N_x = {0, x} untuk x ≠ 0, sehingga basis terkecilnya tepat {{0}} ∪ {{0, x} : x ≠ 0}! Latihan: Tentukan N₁, N₂, N₃, N₄ pada topologi 8 anggota di subbab B.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 sebelum latihan basis Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi penguasaan hubungan τ ↔ ℬ.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan {0} dari basis topologi titik khusus p = 0.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penentuan keabsahan basis serta perbandingan dua basis berbeda yang membangkitkan topologi yang sama.</p>

  <details>
  <summary><h3>A. Soal basis sah pada garis dan bidang</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal basis sah pada garis dan bidang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan koleksi setengah-cakram, persegi terbuka, dan bola berpusat rasional sah sebagai basis.</p>
  <h4>Poin bahasan</h4><p>Uji (B1) dan (B2); kepadatan ℚ² di ℝ²; konstruksi radius kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk membuktikan ℬ basis ℝ², cukup verifikasi (B1) dan (B2) (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan koleksi ℬ merupakan basis pada garis atau bidang dengan memverifikasi (B1) setiap titik termuat dalam suatu anggota ℬ dan (B2) irisan dua anggota memuat anggota ℬ di sekitar tiap titik irisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Koleksi persegi terbuka {(a, b) × (c, d) : a kurang dari b, c kurang dari d} memenuhi (B2) dengan mudah karena irisan dua persegi terbuka yang tak kosong persis berupa persegi terbuka baru! Latihan: Buktikan koleksi bola terbuka berpusat titik rasional ℚ² dan berjari-jari rasional ℚ⁺ adalah basis terbilang bagi ℝ².</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan bahwa topologi baku ℝ² juga terbilang kedua.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi apakah pusat rasional cukup dekat dengan titik irasional x ∈ ℝ².</p>
  </details>

  <details>
  <summary><h3>B. Soal basis tak sah dan contoh tandingan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal basis tak sah dan contoh tandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan koleksi {(a, b] : a kurang dari b} yang sah sebagai basis dari {[a, b] : a kurang dari b} yang gagal memenuhi (B2).</p>
  <h4>Poin bahasan</h4><p>Pembedaan teliti setengah terbuka vs tertutup; pencari saksi x ∈ B₁ ∩ B₂.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu hitung irisan dua anggota berbatasan tepat sebelum menilai gagal/sah (Sutherland, 2009, Bab 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tolak kandidat basis tak sah dengan mencari satu pasangan B₁, B₂ ∈ ℬ dan satu titik x ∈ B₁ ∩ B₂ sedemikian sehingga tidak ada B₃ ∈ ℬ yang memenuhi x ∈ B₃ ⊆ B₁ ∩ B₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada {[a, b] : a kurang dari b}: [2, 5] ∩ [5, 8] = {5} gagal (B2). Pada {(a, b] : a kurang dari b}: (0, 1] ∩ (1, 2] = ∅ (kosong → lolos!), sedangkan (0, 2] ∩ (1, 3] = (1, 2] ∈ ℬ (sah — topologi batas atas ℝ_u!). Latihan: Tolak koleksi semua cakram tertutup di ℝ².</p>
  <h4>Batas Cakupan</h4><p>Ujian ketajaman logika irisan ujung.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka (a, b] gagal (B2) karena disamakan dengan [a, b].</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran kesetaraan dua basis di ℝ</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran kesetaraan dua basis di ℝ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah basis selang terbuka berpanjang ≤ 1/10 dan basis selang (a, b) membangkitkan topologi yang sama.</p>
  <h4>Poin bahasan</h4><p>Lemma 13.3 dua arah; pemilihan selang kecil di dalam B.</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan kedua arah inklusi menggunakan jari-jari ε&#x27; = min(ε, 1/20) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan dua basis ℬ₁ dan ℬ₂ menghasilkan topologi sama di ℝ, buktikan dua arah inklusi: untuk tiap x ∈ B₁ ada B₂ dengan x ∈ B₂ ⊆ B₁, dan sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk tiap x ∈ (a, b), ambil δ = min(x − a, b − x, 1/20), maka (x − δ, x + δ) berpanjang 2δ ≤ 1/10 termuat di (a, b)! Arah balik trivial karena setiap selang pendek sudah berupa (a, b). Latihan: Apakah basis selang berpanjang ≥ 1 membangkitkan topologi baku ℝ? Gunakan aksioma (B2) untuk memverifikasi..</p>
  <h4>Batas Cakupan</h4><p>Penerapan Lemma 13.3 yang elegan.</p>
  <h4>Keterkaitan</h4><p>Menjawab tuntas perbedaan &#x27;kecil&#x27; vs &#x27;besar&#x27; pada panjang basis.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas panjang ≥ 1 masih lolos (B2) (padahal (0; 1,5) ∩ (1; 2,5) = (1; 1,5) berpanjang 0,5 kurang dari 1!).</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi arah inklusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan dan verifikasi arah inklusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kunci verifikasi untuk soal A–C lengkap dengan batas δ dan saksi gagal.</p>
  <h4>Poin bahasan</h4><p>Checklist: (B1) tertulis, (B2) tertulis, dan dua arah Lemma 13.3 terpisah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada setiap bukti kesetaraan basis, tunjukkan secara eksplisit inklusi x ∈ B&#x27; ⊆ B (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun verifikasi dua arah dalam dua langkah berurutan: arah (⇒) pilih x ∈ B₁ lalu konstruksikan parameter B₂; arah (⇐) pilih x ∈ B₂ lalu konstruksikan parameter B₁.</p>
  <h4>Contoh &amp; latihan</h4><p>Kunci C latihan: basis selang berpanjang ≥ 1 gagal (B2) karena irisan (0; 1,5) ∩ (1; 2,5) = (1; 1,5) berpanjang 0,5 tidak memuat selang berpanjang ≥ 1! Latihan: Tulis saksi serupa untuk batas panjang ≥ 10.</p>
  <h4>Batas Cakupan</h4><p>Rubrik evaluasi mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 14.A–C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyatakan &#x27;jelas lebih kecil&#x27; tanpa menuliskan δ eksplisit.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa basis topologi batas atas ℝ_u vs basis ℝ_baku</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa basis topologi ℝ_u vs basis ℝ_baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan mengapa {(a, b]} membangkitkan lebih banyak himpunan terbuka daripada {(a, b)}.</p>
  <h4>Poin bahasan</h4><p>Perbandingan satu arah; ketiadaan selang terbuka di dalam (0, 1].</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan fakta 1 ∈ (0, 1] tidak dapat diapit oleh satu pun (a, b) ⊆ (0, 1] (Munkres, 2000, Bab 2, §13).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ℝ_u dengan ℝ_baku: (1) tunjukkan setiap (a, b) merupakan gabungan (a, b − 1/n] sehingga τ_baku ⊆ τ_u; (2) tunjukkan (0, 1] tidak memuat (a, b) di sekitar 1 sehingga τ_u ⊄ τ_baku.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebaliknya setiap x ∈ (a, b) selalu dapat diapit (a, x] ⊆ (a, b) sehingga τ_baku ⊆ τ_u; digabungkan dengan (0, 1] ∉ τ_baku maka ℝ_u lebih halus ketat dari ℝ baku. Latihan: Mengapa himpunan (0, 1] tidak tertutup di ℝ baku, tetapi tertutup di ℝ_u?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum soal cerita memilih keluarga terbuka Bab 15.</p>
  <h4>Keterkaitan</h4><p>Mengingatkan bahwa (0, 1] bahkan clopen di ℝ_u!</p>
  <h4>Kesalahan umum</h4><p>Mengira (0, 1] hanya terbuka di ℝ_u (komplemennya (−∞, 0] ∪ (1, ∞) juga terbuka di ℝ_u!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita memilih keluarga terbuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan aturan praktis (seperti izin akses sistem berjenjang atau syarat ketepatan sensor) ke dalam konstruksi keluarga himpunan terbuka.</p>

  <details>
  <summary><h3>A. Membaca aturan hierarki kelompok/folder sebagai himpunan terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca aturan hierarki kelompok/folder sebagai himpunan terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan aturan &#x27;jika syarat gabungan terpenuhi maka izin tetap sah&#x27; ke dalam aksioma topologi.</p>
  <h4>Poin bahasan</h4><p>Analogi himpunan terbuka sebagai wilayah kendali terverifikasi; pengecekan ∅ dan X.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggap himpunan pengguna/status sebagai X, lalu terjemahkan setiap aturan penggabungan dan irisan menjadi uji aksioma τ (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan struktur folder/kelompok menjadi himpunan terbuka: jadikan folder akar sebagai X, tambahkan ∅, lalu periksa apakah gabungan subfolder dan irisan izin akses tetap berada dalam koleksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal X = {tamu, staf, admin} dengan aturan paket akses {∅, {tamu}, {tamu, staf}, X}. Ini membentuk rantai topologi sah! Latihan: Tambahkan paket {admin} saja dan cek paket apa lagi yang wajib ikut ada.</p>
  <h4>Batas Cakupan</h4><p>Model ilustratif untuk melatih intuisi aksioma di luar geometri.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 1 dan Bab 2 secara kreatif.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kasus &#x27;tanpa akses&#x27; (∅) atau &#x27;akses penuh&#x27; (X) dalam daftar aturan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa aksioma pada aturan toleransi rentang sensor</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memeriksa aksioma pada aturan toleransi rentang sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah rentang suhu terbuka (T₀ − ε, T₀ + ε) memenuhi aksioma topologi pada garis ℝ.</p>
  <h4>Poin bahasan</h4><p>Gabungan rentang sensor; irisan dua toleransi berbeda; keamanan batas terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Irisan dua rentang suhu (a, b) ∩ (c, d) yang tak kosong tetap berupa rentang terbuka aman (max(a, c), min(b, d)) (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasikan toleransi sensor sebagai selang terbuka (t − δ, t + δ), lalu uji apakah irisan dua pembacaan bertumpang tindih masih dapat ditulis sebagai gabungan selang terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil dua aturan: Sensor A menerima (18, 26)°C, Sensor B menerima (22, 30)°C → irisan keduanya (22, 26)°C tetap berupa rentang terbuka sah! Latihan: Mengapa rentang suhu tertutup [18, 22] dan [22, 26] bisa gagal (B2) bila dipakai sebagai basis?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi intuisi basis terbuka pada kontrol suhu/mutu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6.A ke kehidupan nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira titik batas tepat 22°C aman dipakai tanpa menyertakan toleransi di kiri-kanan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan jika sebuah koleksi aturan perlu dilengkapi subbasis</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan jika sebuah koleksi aturan perlu dilengkapi subbasis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah daftar aturan awal yang belum lengkap menjadi basis/topologi konsisten.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan 𝒮 → ℬ → τ; perhitungan minimal paket aturan baru.</p>
  <h4>Definisi &amp; notasi</h4><p>Tambahkan seluruh irisan berhingga lalu seluruh gabungan aturan awal untuk mencegah celah logika (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika koleksi aturan awal tidak tertutup terhadap irisan berhingga, perlakukan koleksi tersebut sebagai subbasis 𝒮 dan bentuk basis ℬ berisi seluruh irisan berhingga anggotanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila hanya ada aturan A = {1, 2} dan B = {2, 3} pada 3 status {1, 2, 3}, aturan irisan {2} wajib didefinisikan tegas agar tidak ada konflik! Latihan: Berapa banyak total kombinasi terbuka sah dari aturan {1, 2} dan {2, 3} pada {1, 2, 3}?</p>
  <h4>Batas Cakupan</h4><p>Aplikasi praktis sifat subbasis Bab 8.</p>
  <h4>Keterkaitan</h4><p>Mencegah aturan sistem yang saling bertentangan.</p>
  <h4>Kesalahan umum</h4><p>Menambah aturan gabungan tanpa menambah aturan irisan.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kewajaran dengan kasus batas kosong</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Memeriksa kewajaran dengan kasus batas kosong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan aturan &#x27;tidak ada sinyal&#x27; (∅) dan &#x27;semua kondisi&#x27; (X) ditangani secara tegas.</p>
  <h4>Poin bahasan</h4><p>Peran ∅ dan X dalam sistem berbasis logika himpunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap model himpunan terbuka wajib memeriksa dua titik ujung: ∅ dan X (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kasus batas kosong: pastikan irisan kosong (diinterpretasikan sebagai X) dan gabungan kosong (∅) konsisten dengan definisi topologi yang dibangkitkan oleh subbasis.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sensor tidak mendeteksi rentang mana pun, himpunan keluaran adalah ∅ (tetap valid sebagai terbuka). Latihan: Sebutkan satu risiko desain jika kondisi &#x27;kosong&#x27; ∅ tidak diakui dalam aturan.</p>
  <h4>Batas Cakupan</h4><p>Kebiasaan cek lengkap pada pemodelan.</p>
  <h4>Keterkaitan</h4><p>Sejalan dengan Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menghapus ∅ karena dianggap &#x27;tidak berguna&#x27;.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat keputusan pemilihan keluarga terbuka</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat keputusan pemilihan keluarga terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum himpunan X, koleksi aturan awal, status (topologi/basis/subbasis), dan topologi akhir.</p>
  <h4>Poin bahasan</h4><p>Laporan ringkas pemodelan aturan himpunan terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Format: &#x27;Aturan awal pada X ... berstatus ... dan membangkitkan ... himpunan terbuka.&#x27; (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rangkum keputusan pemilihan keluarga terbuka dalam tiga baris: objek dasar X, alasan pemilihan topologi/basis, dan satu batasan implementasi nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;Aturan pita sensor {(18, 26), (22, 30)} berstatus basis lokal dengan irisan aman (22, 26).&#x27; Latihan: Tulis satu kalimat ringkasan serupa untuk paket akses {tamu, staf, admin}.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum menaksir banyak topologi Bab 16.</p>
  <h4>Keterkaitan</h4><p>Keterampilan komunikasi konseptual.</p>
  <h4>Kesalahan umum</h4><p>Menyebut himpunan aturan awal sebagai &#x27;topologi&#x27; tanpa memverifikasi gabungan/irisan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak topologi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas lonjakan ekstrem jumlah topologi T(n) pada himpunan berhingga berukuran n serta hubungan dengan pre-order (relasi refleksif dan transitif).</p>

  <details>
  <summary><h3>A. Contoh pembanding T(1), T(2), T(3), dan T(4)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Contoh pembanding T(1), T(2), T(3), dan T(4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati pertumbuhan sangat cepat jumlah topologi berlabel saat n bertambah 1 elemen.</p>
  <h4>Poin bahasan</h4><p>Nilai eksak T(1) = 1, T(2) = 4, T(3) = 29, T(4) = 355; perbandingan dengan 2^(2ⁿ).</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah topologi berlabel pada n titik (OEIS A000798) dimulai dari T(0)=1, T(1)=1, T(2)=4, T(3)=29, T(4)=355 (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai T(n) terhadap batas atas kasar jumlah seluruh subkoleksi P(P(X)) yang memuat ∅ dan X: 2^(2ⁿ − 2).</p>
  <h4>Contoh &amp; latihan</h4><p>n=2: T(2)=4 vs batas 2²=4 (100%!); n=3: T(3)=29 vs batas 2⁶=64 (45,3%); n=4: T(4)=355 vs batas 2¹⁴=16.384 (2,2%!). Latihan: Hitung batas atas kasar 2^(2ⁿ − 2) untuk n = 5.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemahaman pertumbuhan kombinatorial tanpa rumus tertutup (rumus tertutup umum belum diketahui!).</p>
  <h4>Keterkaitan</h4><p>Memperluas pencacahan Bab 3.A–B.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua 2⁶ = 64 subkoleksi pada 3 titik memenuhi aksioma topologi.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran batas bawah jumlah topologi dari 2ⁿ − 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran batas bawah jumlah topologi dari 2ⁿ − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan batas bawah sederhana T(n) ≥ 2ⁿ − 1 hanya dari topologi rantai atau titik tunggal.</p>
  <h4>Poin bahasan</h4><p>Topologi 3-anggota {∅, A, X} untuk tiap ∅ ≠ A ⊊ X; kontribusi 2ⁿ − 2 + 1 = 2ⁿ − 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap himpunan bagian sejati tak kosong A ⊂ X, koleksi {∅, A, X} pasti berupa topologi sah (jumlahnya 2ⁿ − 2), ditambah tak diskrit memberi ≥ 2ⁿ − 1 (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas bawah ini untuk mengecek kewajaran angka T(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 3: 2³ − 1 = 7 ≤ 29 (benar!). Pada n = 4: 2⁴ − 1 = 15 ≤ 355 (benar!). Latihan: Sebutkan 6 topologi ber-3-anggota pada X = {a, b, c}.</p>
  <h4>Batas Cakupan</h4><p>Batas bawah sangat mudah dibuktikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas atas subbab A.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi 2 (kasus A = ∅ dan A = X) dari 2ⁿ.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan korespondensi topologi berhingga ↔ pre-order</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menyimpulkan korespondensi topologi berhingga ↔ pre-order.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa pada himpunan berhingga X, satu topologi tepat berkorespondensi satu-satu dengan satu relasi pre-order.</p>
  <h4>Poin bahasan</h4><p>Definisi x ≤ y ⇔ x ∈ Cl({y}); sifat refleksif dan transitif; contoh rantai.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada himpunan berhingga X, himpunan terbuka terkecil N_x = {y : x ≤ y} memetakan topologi secara bijektif ke himpunan relasi pre-order pada X (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji korespondensi pada X = {a, b}: 4 pre-order tepat sesuai 4 topologi!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada X = {a, b}: (1) tanpa panah antar a, b → diskrit; (2) a→b → {∅, {b}, X}; (3) b→a → {∅, {a}, X}; (4) a↔b → tak diskrit. Latihan: Mengapa pada n = 1 hanya ada 1 pre-order?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan elegan alasan T(n) sama dengan jumlah pre-order.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori relasi Logika Matematika ke Topologi.</p>
  <h4>Kesalahan umum</h4><p>Mengira topologi berhingga hanya berkaitan dengan urutan parsial (antisimetri hanya berlaku bagi ruang T₀!).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat jumlah kelas homeomorfisma U(n) vs berlabel T(n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat jumlah kelas homeomorfisma U(n) vs berlabel T(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan topologi berbeda label (T(n)) dari topologi berbeda bentuk (U(n)).</p>
  <h4>Poin bahasan</h4><p>Nilai U(1)=1, U(2)=3, U(3)=9, U(4)=33; peran permutasi label.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada n = 2: 2 ruang Sierpiński saling homeomorfik sehingga T(2) = 4 terkelompok jadi U(2) = 3; pada n = 3: T(3) = 29 terkelompok jadi U(3) = 9 (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi jumlah orbit simetri Sₙ untuk memahami selisih T(n) dan U(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Topologi {∅, {a}, X} dan {∅, {b}, X} dihitung dua kali di T(2) tetapi satu kali di U(2). Latihan: Mengapa topologi diskrit dan tak diskrit masing-masing hanya menyumbang 1 ke T(n) sekaligus 1 ke U(n)?</p>
  <h4>Batas Cakupan</h4><p>Menjawab tuntas perbedaan angka 4 vs 3 dan 29 vs 9.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 3.A–B.</p>
  <h4>Kesalahan umum</h4><p>Menulis jumlah topologi pada 3 titik adalah 9 tanpa menyebut &#x27;hingga homeomorfisma&#x27;.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencacah topologi ber-3 dan 4 anggota pada n = 3</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan mencacah topologi ber-3 dan 4 anggota pada n = 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendaftar sebagian keluarga dari 29 topologi X = {a, b, c} secara sistematis.</p>
  <h4>Poin bahasan</h4><p>Kasus 2 anggota (1 buah), 3 anggota (6 buah), 4 anggota tipe terpisah (3 buah) dan tipe rantai (6 buah).</p>
  <h4>Definisi &amp; notasi</h4><p>Kelompokkan berdasarkan jumlah himpunan terbuka |τ| untuk mencegah pengulangan (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada X = {a, b, c}, cacah topologi ber-3 anggota ({∅, U, X}) berdasarkan ukuran |U| ∈ {1, 2}, lalu cacah topologi ber-4 anggota ({∅, U, V, X}) dengan mengecek syarat rantai atau pasangan komplemen terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>|τ|=2: 1 buah; |τ|=3: 6 buah (3 singleton + 3 pasangan); |τ|=4 tipe {∅, {x}, {y,z}, X}: 3 buah; tipe rantai {∅, {x}, {x,y}, X}: 6 buah → sudah 16 dari 29! Latihan: Hitung berapa banyak topologi beranggotakan 5 himpunan (|τ|=5) berbentuk {∅, {x}, {y}, {x, y}, X} pada X = {a, b, c}.</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Melatih ketelitian kombinatorial.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rantai {∅, {a}, {a, b}, X} dua kali.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran jumlah topologi T₀ vs semua topologi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa kewajaran jumlah topologi T₀ vs semua topologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa jika mensyaratkan T₀ (setiap dua titik dapat dibedakan minimal satu terbuka), jumlahnya jauh lebih kecil.</p>
  <h4>Poin bahasan</h4><p>Pada n = 2: 3 topologi T₀ (hanya tak diskrit yang gugur); pada n = 3: 19 topologi T₀.</p>
  <h4>Definisi &amp; notasi</h4><p>Topologi T₀ pada himpunan berhingga tepat berkorespondensi dengan urutan parsial (poset) (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buang setiap topologi yang memiliki dua titik x ≠ y selalu bersama di semua U ∈ τ.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 4 topologi di X = {a, b}, hanya 1 (tak diskrit) yang gagal T₀, menyisakan 3 topologi T₀. Latihan: Mengapa topologi diskrit selalu memenuhi T₀?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum tinjauan kehalusan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Pengantar ringan aksioma separasi Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Mengira pada n = 2 hanya ada 1 topologi T₀ (diskrit); ruang Sierpiński juga T₀!</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Topologi dan kehalusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana menaikkan kehalusan topologi memengaruhi himpunan tertutup, sifat Hausdorff, dan kontinuitas fungsi.</p>

  <details>
  <summary><h3>A. Dampak memperhalus topologi terhadap himpunan tertutup</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Dampak memperhalus topologi terhadap himpunan tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa jika τ₁ ⊆ τ₂ maka seluruh himpunan tertutup τ₁ juga tertutup di τ₂.</p>
  <h4>Poin bahasan</h4><p>Pewarisan tertutup F ∈ ℱ₁ ⇒ F ∈ ℱ₂; penambahan himpunan terbuka = penambahan himpunan tertutup.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika τ₁ ⊆ τ₂, maka komplemennya memenuhi ℱ₁ ⊆ ℱ₂ (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil F tertutup di τ₁ ⇒ X \ F ∈ τ₁ ⊆ τ₂ ⇒ F tertutup di τ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ℝ_l (lebih halus dari ℝ baku), seluruh selang tertutup [a, b] tetap tertutup, ditambah himpunan baru seperti [0, 1) yang ikut menjadi tertutup (sekaligus terbuka!). Latihan: Jika sebuah ruang (X, τ₁) sudah Hausdorff dan τ₁ ⊆ τ₂, apakah (X, τ₂) pasti Hausdorff?</p>
  <h4>Batas Cakupan</h4><p>Sifat monoton sangat sering dipakai di seluruh topologi.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 4 secara mendalam.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperhalus topologi bisa menghilangkan himpunan tertutup lama.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa efek kehalusan pada kekontinuan fungsi</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa efek kehalusan pada kekontinuan fungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui arah aman: memperhalus domain atau memperkasar kodomain selalu menjaga kekontinuan.</p>
  <h4>Poin bahasan</h4><p>Dua arah aman kekontinuan f: (X, τ_X) → (Y, τ_Y); bahaya arah sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika f: (X, τ₁) → (Y, σ₁) kontinu dan τ₁ ⊆ τ₂ serta σ₂ ⊆ σ₁, maka f: (X, τ₂) → (Y, σ₂) tetap kontinu (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek prapeta f⁻¹(V): V ∈ σ₂ ⊆ σ₁ ⇒ f⁻¹(V) ∈ τ₁ ⊆ τ₂.</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap fungsi kontinu f: ℝ_baku → ℝ_baku otomatis tetap kontinu sebagai f: ℝ_l → ℝ_baku (dan setiap fungsi dari ruang diskrit pasti selalu kontinu!). Latihan: Jelaskan apakah fungsi kontinu ke ruang tak diskrit selalu kontinu.</p>
  <h4>Batas Cakupan</h4><p>Aturan emas penguji kekontinuan lintas topologi.</p>
  <h4>Keterkaitan</h4><p>Menjawab secara aljabar mengapa sifat diskrit domain / tak diskrit kodomain &#x27;selalu kontinu&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Membalik arah: mengira memperhalus kodomain tetap menjaga kekontinuan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan trade-off antara Hausdorff dan kekompakan</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan trade-off antara Hausdorff dan kekompakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa memperhalus topologi membantu sifat Hausdorff tetapi mempersulit kekompakan.</p>
  <h4>Poin bahasan</h4><p>Sifat lebih halus ⇒ makin banyak selimut terbuka ⇒ makin sulit punya subselimut berhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila (X, τ₂) kompak dan τ₁ ⊆ τ₂, maka (X, τ₁) pasti kompak; sebaliknya bila (X, τ₁) Hausdorff dan τ₁ ⊆ τ₂, maka (X, τ₂) pasti Hausdorff (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat prinsip tarik-menarik: Hausdorff naik seiring kehalusan, kekompakan turun seiring kehalusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ tak hingga: τ_cf sangat kasar sehingga kompak tetapi gagal Hausdorff; τ_diskrit sangat halus sehingga Hausdorff tetapi gagal kompak! Latihan: Mengapa tak ada satu topologi pun pada X yang sekaligus lebih kasar dari τ_A tetapi kompak bila τ_A sendiri sudah tak kompak?</p>
  <h4>Batas Cakupan</h4><p>Wawasan puncak hubungan kehalusan dan sifat global.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi untuk Buku 11–14 (Kekompakan).</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah himpunan terbuka membuat ruang makin mudah kompak.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan sifat penutup Cl_(τ₂)(A) ⊆ Cl_(τ₁)(A)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat hubungan sifat penutup Cl_(τ₂)(A) ⊆ Cl_(τ₁)(A).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa memperhalus topologi selalu mengecilkan (atau mempertahankan) penutup himpunan A.</p>
  <h4>Poin bahasan</h4><p>Arah inklusi terbalik untuk penutup dan searah untuk interior: Int_(τ₁)(A) ⊆ Int_(τ₂)(A).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika τ₁ ⊆ τ₂, maka Int_(τ₁)(A) ⊆ Int_(τ₂)(A) ⊆ A ⊆ Cl_(τ₂)(A) ⊆ Cl_(τ₁)(A) (Armstrong, 1983, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan definisi Cl(A) sebagai irisan semua himpunan tertutup yang memuat A.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℝ, untuk A = (0, 1): di τ_baku, Cl(A) = [0, 1]; di τ_diskrit (lebih halus!), Cl(A) mengecil menjadi (0, 1) itu sendiri! Latihan: Tentukan Cl((0, 1)) pada topologi kofinit τ_cf.</p>
  <h4>Batas Cakupan</h4><p>Rantai inklusi klasik sangat rapi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat subruang Bab 6.D Buku 05.</p>
  <h4>Kesalahan umum</h4><p>Menulis Cl_(τ₁)(A) ⊆ Cl_(τ₂)(A) terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa persiapan kajian kasus tiga titik Bab 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa persiapan kajian kasus tiga titik Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan kesiapan membedah seluruh aksioma, basis, tertutup, dan sifat T₀/T₂ pada satu contoh lengkap X = {a, b, c}.</p>
  <h4>Poin bahasan</h4><p>Pemilihan satu topologi representatif τ* = {∅, {a}, {b, c}, X} dan satu rantai pembanding.</p>
  <h4>Definisi &amp; notasi</h4><p>Siapkan daftar terbuka, tertutup, basis terkecil, dan status Hausdorff (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan tabel verifikasi tiga titik sebelum masuk Bab 18: daftarkan semua 2³ = 8 subhimpunan X = {a, b, c}, tentukan syarat U_x, dan siapkan klasifikasi berdasarkan jumlah anggota terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada τ* = {∅, {a}, {b, c}, X}: setiap himpunan terbukanya kebetulan sekaligus tertutup (clopen!). Latihan: Sebutkan berapa himpunan terbuka di τ* yang bukan tertutup.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum kajian kasus penutup Bab 18.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira hanya topologi diskrit dan tak diskrit yang seluruh himpunannya clopen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus keluarga terbuka pada tiga titik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menganalisis secara menyeluruh dua keluarga terbuka pada X = {a, b, c}: satu sah (τ*) dan satu gagal (K*), lengkap dengan basis, tertutup, dan sifat kehalusannya.</p>

  <details>
  <summary><h3>A. Membaca data dua kandidat pada X = {a, b, c}</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data dua kandidat pada X = {a, b, c}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan τ* = {∅, {a}, {b, c}, X} dan K* = {∅, {a, b}, {b, c}, X} sebagai bahan kajian.</p>
  <h4>Poin bahasan</h4><p>Pengelompokan anggota tiap koleksi; perbandingan jumlah elemen sama (4 buah).</p>
  <h4>Definisi &amp; notasi</h4><p>Kedua kandidat sama-sama memuat ∅ dan X serta tepat berisi 4 himpunan (Munkres, 2000, Bab 2, §12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kedua daftar sejajar sebelum menjalankan uji aksioma.</p>
  <h4>Contoh &amp; latihan</h4><p>τ* = {∅, {a}, {b, c}, X}; K* = {∅, {a, b}, {b, c}, X}. Latihan: Sebutkan pasangan himpunan tak trivial yang ada pada masing-masing kandidat.</p>
  <h4>Batas Cakupan</h4><p>Lingkup tetap dua kandidat representatif pada tiga titik.</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir Bab 1, 2, 3, 5, dan 12.</p>
  <h4>Kesalahan umum</h4><p>Langsung menilai K* sah karena sama-sama berjumlah 4 anggota.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa ketiga aksioma secara lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Memeriksa ketiga aksioma secara lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan τ* lulus ketiga aksioma sementara K* gagal aksioma irisan.</p>
  <h4>Poin bahasan</h4><p>Verifikasi ∅, X; tabel gabungan; tabel irisan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada τ*: {a} ∪ {b, c} = X ∈ τ* dan {a} ∩ {b, c} = ∅ ∈ τ* (SAH!). Pada K*: {a, b} ∩ {b, c} = {b} ∉ K* (GAGAL!) (Sutherland, 2009, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lengkapi K* dengan menambahkan {b} (dan cek gabungan {a, b} ∪ {b, c} = X) agar menjadi topologi sah 5 anggota τ(K*) = {∅, {b}, {a, b}, {b, c}, X}.</p>
  <h4>Contoh &amp; latihan</h4><p>Saksi gagal tunggal {a, b} ∩ {b, c} = {b} sudah cukup menolak K*! Latihan: Buktikan τ(K*) = {∅, {b}, {a, b}, {b, c}, X} lolos seluruh aksioma.</p>
  <h4>Batas Cakupan</h4><p>Peragaan audit lengkap dari gagal menjadi sah.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan Bab 2 dan Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Melompati uji irisan sehingga meloloskan K*.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan himpunan tertutup, basis terkecil, dan sifat T₂</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan himpunan tertutup, basis terkecil, dan sifat T₂.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan daftar tertutup, basis ℬ_min, dan status Hausdorff/metrisabel untuk τ* dan τ(K*).</p>
  <h4>Poin bahasan</h4><p>Komplemen tiap terbuka; N_x terkecil; uji pemisahan b vs c.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada τ*: tertutup = {X, {b, c}, {a}, ∅} (semua clopen!), ℬ_min = {{a}, {b, c}}, gagal Hausdorff (b dan c tak terpisahkan!). Pada τ(K*): ℬ_min = {{b}, {a, b}, {b, c}}, memenuhi T₀ (titik b terpisah oleh {b}, pasangan a dan c dipisahkan oleh {a, b} dan {b, c}), tetapi gagal T₂ karena {a, b} dan {b, c} selalu beririsan di b (Willard, 2004, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa seluruh pasangan titik berbeda (a, b), (a, c), dan (b, c).</p>
  <h4>Contoh &amp; latihan</h4><p>Kedua ruang τ* dan τ(K*) tidak metrisabel karena keduanya gagal sifat Hausdorff pada X berhingga. Latihan: Tentukan semua himpunan tertutup pada τ(K*).</p>
  <h4>Batas Cakupan</h4><p>Analisis menyeluruh satu halaman.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 1.C, 5.D, 10.C, dan 16.F.</p>
  <h4>Kesalahan umum</h4><p>Menyebut τ* bersifat T₀ (padahal b dan c selalu berada di himpunan terbuka yang persis sama!).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan perbandingan akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan perbandingan akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas hasil audit τ* dan τ(K*) ke dalam satu tabel perbandingan rapi.</p>
  <h4>Poin bahasan</h4><p>Kolom laporan: Ruang | |τ| | ℬ_min | T₀? | T₂? | Metrisabel?.</p>
  <h4>Definisi &amp; notasi</h4><p>Pastikan setiap sel sesuai dengan bukti di subbab B dan C (Steen dan Seebach, 1995, Bagian I).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun laporan perbandingan akhir pada satu tabel: kelas homeomorfisma topologi pada X = {a, b, c}, jumlah pelabelannya, jumlah anggota |τ|, basis minimal, dan sifat pemisahan dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>τ*: 4 terbuka | {{a}, {b,c}} | Tidak | Tidak | Tidak. τ(K*): 5 terbuka | {{b}, {a,b}, {b,c}} | Ya | Tidak | Tidak. Latihan: Tambahkan baris ketiga untuk topologi diskrit pada {a, b, c}.</p>
  <h4>Batas Cakupan</h4><p>Keluaran rujukan penutup buku.</p>
  <h4>Keterkaitan</h4><p>Menutup dokumentasi kajian kasus Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;Ya&#x27; pada kolom Metrisabel bagi τ(K*) hanya karena ia sudah T₀.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi akhir dan jembatan ke Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan audit kualitas Buku 06 dan mengarahkan langkah lanjut ke Buku 07 (Topologi Diskrit, Kolom, dan Topologi Urutan).</p>
  <h4>Poin bahasan</h4><p>Penguasaan aksioma, basis, subbasis, dan perbandingan kehalusan siap dipakai membedah tiga keluarga topologi baku di Buku 07.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga cek akhir: (1) τ* dan τ(K*) lolos aksioma, (2) basis terkecil diverifikasi, (3) batas dengan Buku 07 jelas (Munkres, 2000, Bab 2, §14).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan verifikasi penutup tiga butir: (1) total seluruh pelabelan topologi pada 3 titik sama dengan 29; (2) setiap kelas memiliki basis minimal valid; (3) arahkan ke Buku 07 untuk topologi diskrit, kolom, dan urutan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga cek terverifikasi tepat. Buku 06 tuntas dan estafet berlanjut ke Buku 07 (Topologi Diskrit, Kolom, dan Topologi Urutan). Latihan: Rangkum perbedaan utama definisi basis vs subbasis sebelum membuka Buku 07.</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 06; keluarga topologi khusus dibahas penuh di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 06 menuju Buku 07.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sudah tidak perlu menguji syarat (B2) saat bekerja dengan topologi urutan.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Armstrong, M. A. (1983). <em>Basic Topology</em>. Springer.</li>
<li>Munkres, J. R. (2000). <em>Topology</em> (Ed. 2). Prentice Hall.</li>
<li>Steen, L. A., &amp; Seebach, J. A. (1995). <em>Counterexamples in Topology</em>. Dover Publications.</li>
<li>Sutherland, W. A. (2009). <em>Introduction to Metric and Topological Spaces</em> (Ed. 2). Oxford University Press.</li>
<li>Willard, S. (2004). <em>General Topology</em>. Dover Publications.</li>
</ul>
