<h1>Bilangan Bulat: Algoritma Pembagian dan Sifat Keterbagian</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> algoritma pembagian, teorema sisa, relasi keterbagian, FPB, KPK, serta identitas dasar bilangan bulat; penerapan KPK/FPB tingkat sekolahnya menjadi milik cabang Aritmatika Buku 11, dan langkah induksi serta definisi rekursifnya menjadi milik cabang Logika Matematika Buku 18–19.</p>

<details>
<summary><h2>Bab 1: Gagasan keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun definisi formal keterbagian bilangan bulat tanpa sisa beserta konvensi notasi dan kasus batas pembagi nol.</p>

  <details>
  <summary><h3>A. A membagi b tanpa sisa</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — A membagi b tanpa sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan bilangan bulat tak nol a membagi habis bilangan bulat b.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan kapan bilangan bulat tak nol a membagi habis bilangan bulat b; Uji apakah hasil bagi b/a berada di ℤ; waspadai: Menulis 0 | 5 atau menganggap pecahan desimal seperti 2 | 5 = 2,5 memenuhi keterbagian bulat.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ ℤ dengan a ≠ 0, ditulis a | b bila terdapat bilangan bulat k sehingga b = a·k (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah hasil bagi b/a berada di ℤ; bila ada sisa tak nol, tulis a ∤ b.</p>
  <h4>Contoh &amp; latihan</h4><p>6 | 42 benar karena 42 = 6·7; sebaliknya 5 ∤ 18 karena 18/5 = 3,6 bukan bilangan bulat. Latihan: Tentukan benar atau salah pernyataan 7 | (−49) dan 4 | 30.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas keterbagian dalam himpunan bilangan bulat ℤ.</p>
  <h4>Keterkaitan</h4><p>Pembuka seluruh kajian Buku 01 sebelum memasuki algoritma pembagian Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis 0 | 5 atau menganggap pecahan desimal seperti 2 | 5 = 2,5 memenuhi keterbagian bulat.</p>
  </details>

  <details>
  <summary><h3>B. Notasi dan kasus khusus 1, −1, serta 0</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Notasi dan kasus khusus 1, −1, serta 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peran 1, −1, dan 0 pada relasi keterbagian a | b.</p>
  <h4>Poin bahasan</h4><p>Membedakan peran 1, −1, dan 0 pada relasi keterbagian a | b; Periksa posisi nol: 0 boleh menjadi bilangan yang dibagi (kanan), tidak boleh menjadi pembagi (kiri); waspadai: Tertukar antara makna a | 0 (benar untuk a ≠ 0) dan 0 | a (dilarang).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bilangan bulat a memenuhi 1 | a, (−1) | a, dan untuk a ≠ 0 berlaku a | 0 karena 0 = a·0 (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa posisi nol: 0 boleh menjadi bilangan yang dibagi (kanan), tidak boleh menjadi pembagi (kiri).</p>
  <h4>Contoh &amp; latihan</h4><p>12 | 0 bernilai benar (0 = 12·0), tetapi 0 | 12 tidak terdefinisi sebagai pernyataan keterbagian baku. Latihan: Klasifikasikan mana yang benar di antara (−1) | 9, 9 | 0, dan 0 | 0.</p>
  <h4>Batas Cakupan</h4><p>Menghindari perdebatan konvensi 0 | 0 dengan syarat eksplisit a ≠ 0.</p>
  <h4>Keterkaitan</h4><p>Melengkapi notasi subbab A untuk seluruh pembuktian Bab 3 dan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara makna a | 0 (benar untuk a ≠ 0) dan 0 | a (dilarang).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil uji keterbagian dengan perkalian balik</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil uji keterbagian dengan perkalian balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi klaim a | b dengan mencari faktor pengali k ∈ ℤ lalu mengalikan ulang.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi klaim a | b dengan mencari faktor pengali k ∈ ℤ lalu mengalikan ulang; Susun bukti dua langkah: nyatakan k = b/a, lalu tunjukkan a·k = b; waspadai: Menerima jawaban kalkulator 7,0000 tanpa memeriksa adanya pembulatan layar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan b = a·k berlaku dua arah sehingga perkalian balik merupakan bukti paling langsung (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun bukti dua langkah: nyatakan k = b/a, lalu tunjukkan a·k = b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji 13 | 91, diperoleh k = 7 dan dicek balik 13·7 = 91; untuk 13 | 95, k di antara 7 dan 8 sehingga 13 ∤ 95. Latihan: Verifikasi dengan perkalian balik apakah 17 | 119 dan 19 | 150.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji habis dibagi berbasis digit desimal panjang.</p>
  <h4>Keterkaitan</h4><p>Menanamkan kebiasaan pembuktian dasar sebelum sifat aljabar Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menerima jawaban kalkulator 7,0000 tanpa memeriksa adanya pembulatan layar.</p>
  </details>

  <details>
  <summary><h3>D. Membedakan pembagi sejati dan pembagi tak sejati</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Membedakan pembagi sejati dan pembagi tak sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan pembagi positif suatu bilangan n menjadi trivial (1 dan n) serta pembagi sejati.</p>
  <h4>Poin bahasan</h4><p>Mengelompokkan pembagi positif suatu bilangan n menjadi trivial (1 dan n) serta pembagi sejati; Daftar pasangan faktor (d, n/d) dengan 1 ≤ d ≤ √n guna mencegah terlewatnya pembagi; waspadai: Lupa menyertakan 1 dan bilangan itu sendiri saat diminta seluruh pembagi positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagi sejati dari n lebih dari 1 adalah bilangan bulat d dengan 1 kurang dari d kurang dari n yang membagi n (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar pasangan faktor (d, n/d) dengan 1 ≤ d ≤ √n guna mencegah terlewatnya pembagi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan 18 memiliki pembagi positif {1, 2, 3, 6, 9, 18}; pembagi sejatinya adalah {2, 3, 6, 9}. Latihan: Tuliskan seluruh pembagi positif dan pembagi sejati dari 28.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagi positif bilangan bulat kecil-sedang.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal awal klasifikasi prima dan komposit di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan 1 dan bilangan itu sendiri saat diminta seluruh pembagi positif.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membagi bilangan bulat kecil secara sistematis</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan membagi bilangan bulat kecil secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan penulisan faktor k dan penyimpulan tanda a | b atau a ∤ b pada pasangan campuran.</p>
  <h4>Poin bahasan</h4><p>Mempraktikkan penulisan faktor k dan penyimpulan tanda a | b atau a ∤ b pada pasangan campuran; Gunakan fakta |a| | |b| ⇔ a | b untuk mempercepat pengecekan tanda; waspadai: Mengira keterbagian tidak berlaku bagi bilangan negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji keterbagian berlaku sama untuk bilangan negatif selama k ∈ ℤ (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta |a| | |b| ⇔ a | b untuk mempercepat pengecekan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan (−8, 56), karena 56 = (−8)·(−7), maka (−8) | 56 benar; untuk (8, −52), −52 = 8·(−6) − 4 sehingga 8 ∤ (−52). Latihan: Uji pasangan (−6, −42), (9, −63), dan (11, −75).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pasangan bilangan bulat dua digit.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan siswa menghadapi pembagian bersisa bilangan negatif di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira keterbagian tidak berlaku bagi bilangan negatif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas penarikan kesimpulan dari pembagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa batas penarikan kesimpulan dari pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga ketelitian bahwa a | b tidak sama dengan b | a kecuali |a| = |b|.</p>
  <h4>Poin bahasan</h4><p>Menjaga ketelitian bahwa a | b tidak sama dengan b | a kecuali |a| = |b|; Bila muncul klaim a | b dan b | a sekaligus pada bilangan bulat, simpulkan a = ±b; waspadai: Menulis notasi terbalik &#x27;3 membagi 12&#x27; sebagai 12 | 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Relasi keterbagian bersifat refleksif dan transitif, namun tidak simetris (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila muncul klaim a | b dan b | a sekaligus pada bilangan bulat, simpulkan a = ±b.</p>
  <h4>Contoh &amp; latihan</h4><p>3 | 12 benar tetapi 12 ∤ 3; hanya bila a = −5 dan b = 5 berlaku keduanya (−5 | 5 dan 5 | −5). Latihan: Berikan satu pasangan bilangan bulat positif berbeda yang menunjukkan sifat tidak simetris.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas sifat urutan relasi pada ℤ.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar algoritma pembagian di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis notasi terbalik &#x27;3 membagi 12&#x27; sebagai 12 | 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Algoritma pembagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Teorema Algoritma Pembagian a = b·q + r dengan 0 ≤ r kurang dari b beserta ketunggalan hasil bagi q dan sisa r.</p>

  <details>
  <summary><h3>A. Hasil bagi dan sisa pada bilangan positif</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Hasil bagi dan sisa pada bilangan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan q dan r secara tepat ketika bilangan bulat positif dibagi pembagi positif.</p>
  <h4>Poin bahasan</h4><p>Menentukan q dan r secara tepat ketika bilangan bulat positif dibagi pembagi positif; Ambil q = ⌊a/b⌋ lalu hitung r = a − b·q; waspadai: Berhenti dengan sisa r ≥ b (misal menulis 87 = 12·6 + 15).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ∈ ℤ dan b ∈ ℤ⁺, terdapat q, r ∈ ℤ sehingga a = b·q + r dengan 0 ≤ r kurang dari b (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil q = ⌊a/b⌋ lalu hitung r = a − b·q; pastikan 0 ≤ r kurang dari b.</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 87 oleh 12 memberi q = 7 dan r = 3 karena 87 = 12·7 + 3 dan 0 ≤ 3 kurang dari 12. Latihan: Tentukan q dan r untuk pembagian 143 oleh 11 serta 145 oleh 11.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas pembagi b lebih dari 0.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan gagasan sisa nol Bab 1 ke kasus umum bersisa.</p>
  <h4>Kesalahan umum</h4><p>Berhenti dengan sisa r ≥ b (misal menulis 87 = 12·6 + 15).</p>
  </details>

  <details>
  <summary><h3>B. Ketunggalan pasangan hasil bagi dan sisa</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Ketunggalan pasangan hasil bagi dan sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa tidak mungkin ada dua pasang (q₁, r₁) dan (q₂, r₂) berbeda yang sama-sama memenuhi syarat.</p>
  <h4>Poin bahasan</h4><p>Membuktikan mengapa tidak mungkin ada dua pasang (q₁, r₁) dan (q₂, r₂) berbeda yang sama-sama memenuhi syarat; Gunakan fakta bahwa satu-satunya kelipatan b yang terletak ketat di antara −b dan b adalah 0; waspadai: Mengira boleh memilih sisa bebas selama persamaan a = b·q + r masih benar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b·q₁ + r₁ = b·q₂ + r₂ maka b·(q₁ − q₂) = r₂ − r₁ dengan |r₂ − r₁| kurang dari b, sehingga memaksa q₁ = q₂ dan r₁ = r₂ (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa satu-satunya kelipatan b yang terletak ketat di antara −b dan b adalah 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Andai 25 = 7·q₁ + r₁ = 7·q₂ + r₂, selisih |r₂ − r₁| ≤ 6 tidak mungkin berupa kelipatan 7 tak nol, sehingga q₁ = q₂ = 3 dan r₁ = r₂ = 4. Latihan: Jelaskan mengapa bukti ketunggalan gagal bila syarat sisa diubah menjadi 0 ≤ r ≤ b.</p>
  <h4>Batas Cakupan</h4><p>Disajikan dengan bukti langsung pendek berbasis pertidaksamaan.</p>
  <h4>Keterkaitan</h4><p>Menjamin kejelasan nilai mod b pada seluruh bahasan berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengira boleh memilih sisa bebas selama persamaan a = b·q + r masih benar.</p>
  </details>

  <details>
  <summary><h3>C. Pembagian bersisa untuk bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Pembagian bersisa untuk bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung q dan r dengan benar saat bilangan yang dibagi a bernilai negatif.</p>
  <h4>Poin bahasan</h4><p>Menghitung q dan r dengan benar saat bilangan yang dibagi a bernilai negatif; Gunakan fungsi lantai q = ⌊a/b⌋ (bukan pemotongan menuju nol), lalu hitung r = a − b·q; waspadai: Menulis sisa negatif −5 sebagai nilai r pada algoritma pembagian baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat 0 ≤ r kurang dari b tetap wajib dipenuhi meski a negatif, sehingga q dibulatkan ke bawah menuju −∞ (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fungsi lantai q = ⌊a/b⌋ (bukan pemotongan menuju nol), lalu hitung r = a − b·q.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = −29 dan b = 6: karena −29/6 = −4,833, diambil q = −5 sehingga r = −29 − 6·(−5) = 1 (bukan q = −4, r = −5!). Latihan: Tentukan q dan r yang sah untuk (−47, 8) dan (−100, 9).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagi positif b lebih dari 0.</p>
  <h4>Keterkaitan</h4><p>Meluruskan kesalahan tanda yang paling umum dibahas di Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis sisa negatif −5 sebagai nilai r pada algoritma pembagian baku.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keabsahan pasangan (q, r)</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Memeriksa keabsahan pasangan (q, r).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan dua syarat verifikasi sekaligus: persamaan linier dan batas rentang sisa.</p>
  <h4>Poin bahasan</h4><p>Menjalankan dua syarat verifikasi sekaligus: persamaan linier dan batas rentang sisa; Periksa (1) substitusi balik b·q + r, (2) apakah r ≥ 0, (3) apakah r kurang dari b; waspadai: Hanya mengecek b·q + r = a sambil lupa mengecek syarat 0 ≤ r kurang dari b.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (q, r) valid jika dan hanya jika b·q + r = a dan 0 ≤ r kurang dari b (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa (1) substitusi balik b·q + r, (2) apakah r ≥ 0, (3) apakah r kurang dari b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = −14, b = 5: pasangan (−2, −4) gagal syarat r ≥ 0, pasangan (−4, 6) gagal syarat r kurang dari 5, dan hanya (−3, 1) yang sah. Latihan: Uji mana yang sah bagi (a = −31, b = 7): (−4, −3), (−5, 4), atau (−6, 11).</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk audit hitungan manual maupun keluaran program.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar cek pada seluruh soal latihan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek b·q + r = a sambil lupa mengecek syarat 0 ≤ r kurang dari b.</p>
  </details>

  <details>
  <summary><h3>E. Kasus sisa nol sebagai jembatan ke keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Kasus sisa nol sebagai jembatan ke keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan kembali r = 0 dengan pernyataan a = b·q sehingga b | a.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan kembali r = 0 dengan pernyataan a = b·q sehingga b | a; Uji b | a dengan memeriksa apakah a − b·⌊a/b⌋ bernilai tepat 0; waspadai: Memakai istilah &#x27;sisa bagi&#x27; untuk hasil desimal pecahan.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma pembagian menggeneralisasi keterbagian: b | a terjadi tepat saat sisa r = 0 (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji b | a dengan memeriksa apakah a − b·⌊a/b⌋ bernilai tepat 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 96, b = 12 diperoleh q = 8, r = 0 sehingga 12 | 96; untuk a = −72, b = 9 diperoleh q = −8, r = 0 sehingga 9 | (−72). Latihan: Gunakan algoritma pembagian untuk memastikan apakah 14 | 182 dan 14 | 185.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterkaitan konseptual Bab 1 dan Bab 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum masuk ke sifat aljabar keterbagian di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai istilah &#x27;sisa bagi&#x27; untuk hasil desimal pecahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Sifat dasar keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dan menerapkan sifat kelinieran, transitivitas, dan keterbagian hasil kali yang menjadi tulang punggung pembuktian teori bilangan.</p>

  <details>
  <summary><h3>A. Sifat kelinieran keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Sifat kelinieran keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila c | a dan c | b maka c membagi setiap kombinasi linear a·x + b·y.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa bila c | a dan c | b maka c membagi setiap kombinasi linear a·x + b·y; Tulis a = c·m dan b = c·n, substitusikan menjadi a·x + b·y = c·(m·x + n·y) dengan m·x + n·y ∈ ℤ; waspadai: Mengira konversnya berlaku: c | (a + b) tidak otomatis berarti c | a dan c | b.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b, c, x, y ∈ ℤ dengan c ≠ 0: jika c | a dan c | b, maka c | (a·x + b·y) (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis a = c·m dan b = c·n, substitusikan menjadi a·x + b·y = c·(m·x + n·y) dengan m·x + n·y ∈ ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 3 | 12 (12 = 3·4) dan 3 | 21 (21 = 3·7), maka 3 | (2·12 + 5·21) = 3 | 129 sebab 129 = 3·(8 + 35) = 3·43. Latihan: Buktikan bahwa jika d | (3n + 4) dan d | (n + 1), maka d | 1.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kombinasi linear dua suku dan perluasan langsungnya.</p>
  <h4>Keterkaitan</h4><p>Landasan utama pembuktian sifat FPB di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira konversnya berlaku: c | (a + b) tidak otomatis berarti c | a dan c | b.</p>
  </details>

  <details>
  <summary><h3>B. Keterbagian hasil kali dan pangkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Keterbagian hasil kali dan pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa a | b berimplikasi a | (b·c) dan aᵏ | bᵏ untuk setiap k ∈ ℤ⁺.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa a | b berimplikasi a | (b·c) dan aᵏ | bᵏ untuk setiap k ∈ ℤ⁺; Untuk pangkat, naikkan kedua ruas b = a·m ke pangkat k menjadi bᵏ = aᵏ·mᵏ; waspadai: Mengasumsikan a | b·c memaksa a | b atau a | c (itu hanya berlaku bila a prima — Lemma Euclid!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a | b maka ada m ∈ ℤ sehingga b = a·m, sehingga b·c = a·(m·c) yang berarti a | b·c (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pangkat, naikkan kedua ruas b = a·m ke pangkat k menjadi bᵏ = aᵏ·mᵏ.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 4 | 12, maka 4 | (12·7) = 84 dan 4² | 12² yaitu 16 | 144. Latihan: Tunjukkan bahwa jika 5 | x, maka 25 | (x² + 50x).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bilangan bulat positif dan negatif.</p>
  <h4>Keterkaitan</h4><p>Dipakai kembali saat menguji faktor persekutuan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan a | b·c memaksa a | b atau a | c (itu hanya berlaku bila a prima — Lemma Euclid!).</p>
  </details>

  <details>
  <summary><h3>C. Sifat transitif dan rantai keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Sifat transitif dan rantai keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan a | c dari rantai a | b dan b | c secara deduktif.</p>
  <h4>Poin bahasan</h4><p>Menyimpulkan a | c dari rantai a | b dan b | c secara deduktif; Gabungkan kedua faktor pengali menjadi satu bilangan bulat m·n; waspadai: Mencampuradukkan transitivitas dengan simetri ketika urutan pembagi terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b = a·m dan c = b·n dengan m, n ∈ ℤ, maka c = a·(m·n) sehingga a | c (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gabungkan kedua faktor pengali menjadi satu bilangan bulat m·n.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 3 | 15 (15 = 3·5) dan 15 | 90 (90 = 15·6), langsung disimpulkan 3 | 90 (90 = 3·30). Latihan: Buat rantai 3 langkah dari 2 | 10 hingga 2 | 200.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rantai terhingga bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan sifat dasar yang diperlukan untuk tabel ringkasan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan transitivitas dengan simetri ketika urutan pembagi terbalik.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa implikasi palsu dengan contoh tandingan</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Memeriksa implikasi palsu dengan contoh tandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketajaman menolak pernyataan keterbagian salah lewat satu contoh kecil.</p>
  <h4>Poin bahasan</h4><p>Melatih ketajaman menolak pernyataan keterbagian salah lewat satu contoh kecil; Uji klaim mencurigakan memakai nilai kecil seperti a = 2, 3, 4, 6; waspadai: Mencoba membantah klaim salah dengan berargumen panjang alih-alih memberi satu contoh tandingan.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu contoh tandingan (counterexample) sudah cukup menggugurkan klaim universal &#x27;untuk semua bilangan bulat&#x27; (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji klaim mencurigakan memakai nilai kecil seperti a = 2, 3, 4, 6.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim &#x27;bila 6 | ab maka 6 | a atau 6 | b&#x27; salah karena contoh tandingan a = 2, b = 3 memenuhi 6 | 6 tetapi 6 ∤ 2 dan 6 ∤ 3. Latihan: Cari satu contoh tandingan untuk klaim &#x27;bila a | (b + c) maka a | b atau a | c&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada logika penyangkalan dasar.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan generalisasi di Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membantah klaim salah dengan berargumen panjang alih-alih memberi satu contoh tandingan.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun ringkasan sifat aljabar keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Menyusun ringkasan sifat aljabar keterbagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat kelima sifat inti (refleksif, transitif, kelinieran, perkalian, pembatasan tanda) dalam satu tabel kerja.</p>
  <h4>Poin bahasan</h4><p>Mencatat kelima sifat inti (refleksif, transitif, kelinieran, perkalian, pembatasan tanda) dalam satu tabel kerja; Cantumkan kolom: Nama Sifat | Hipotesis | Kesimpulan; waspadai: Menghilangkan syarat b ≠ 0 pada sifat |a| ≤ |b|.</p>
  <h4>Definisi &amp; notasi</h4><p>Merangkum implikasi ke dalam tabel mempermudah identifikasi sifat mana yang sah saat mengerjakan bukti (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan kolom: Nama Sifat | Hipotesis | Kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: Kelinieran | c | a dan c | b | c | (ax + by). Latihan: Tambahkan baris untuk sifat &#x27;bila a | b dan b ≠ 0, maka |a| ≤ |b|&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sifat kongruensi modular.</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat saat memasuki ketaksamaan Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat b ≠ 0 pada sifat |a| ≤ |b|.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Keterbagian dan urutan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas hubungan antara keterbagian, nilai mutlak, tanda negatif, dan ketaksamaan |a| ≤ |b| saat b ≠ 0.</p>

  <details>
  <summary><h3>A. Pertidaksamaan dasar |a| ≤ |b| jika a | b dan b ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Pertidaksamaan dasar |a| ≤ |b| jika a | b dan b ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pembagi tak nol suatu bilangan tak nol tak pernah melampaui nilai mutlak bilangan yang dibagi.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa pembagi tak nol suatu bilangan tak nol tak pernah melampaui nilai mutlak bilangan yang dibagi; Gunakan sifat ketaksamaan ini untuk membatasi himpunan pembagi menjadi berhingga; waspadai: Lupa menyertakan pengecualian b = 0 (sebab 100 | 0 padahal 100 lebih dari 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila a | b dengan b ≠ 0, maka b = a·k dengan k ≠ 0 sehingga |k| ≥ 1 dan |b| = |a|·|k| ≥ |a| (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ketaksamaan ini untuk membatasi himpunan pembagi menjadi berhingga.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 7 | 42 dan 42 ≠ 0, maka 7 ≤ 42; sebaliknya tidak ada bilangan lebih besar dari 42 yang membagi 42. Latihan: Mengapa syarat b ≠ 0 wajib dalam sifat |a| ≤ |b|?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bilangan bulat tak nol.</p>
  <h4>Keterkaitan</h4><p>Meneruskan sifat aljabar Bab 3 ke batas ukuran pembagi.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan pengecualian b = 0 (sebab 100 | 0 padahal 100 lebih dari 0).</p>
  </details>

  <details>
  <summary><h3>B. Mengelola tanda pada keterbagian bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Mengelola tanda pada keterbagian bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan empat kombinasi tanda (±a) | (±b) selalu bernilai logika sama.</p>
  <h4>Poin bahasan</h4><p>Memastikan empat kombinasi tanda (±a) | (±b) selalu bernilai logika sama; Reduksi semua masalah keterbagian bertanda negatif ke pasangan positif (|a|, |b|); waspadai: Mengira tanda minus pada kedua sisi membalik status keterbagian.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a ≠ 0 berlaku a | b ⇔ (−a) | b ⇔ a | (−b) ⇔ (−a) | (−b) (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reduksi semua masalah keterbagian bertanda negatif ke pasangan positif (|a|, |b|).</p>
  <h4>Contoh &amp; latihan</h4><p>Uji (−9) | (−72) setara dengan 9 | 72 yang bernilai benar (k = 8). Latihan: Sederhanakan pengujian (−14) | 98 dan 14 | (−100) ke nilai mutlak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kesetaraan relasi tanda.</p>
  <h4>Keterkaitan</h4><p>Melengkapi teknik algoritma pembagian negatif di Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira tanda minus pada kedua sisi membalik status keterbagian.</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan kesetaraan a = ±b bila saling membagi</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Membuktikan kesetaraan a = ±b bila saling membagi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan akibat langsung sifat |a| ≤ |b| ketika a | b dan b | a.</p>
  <h4>Poin bahasan</h4><p>Menurunkan akibat langsung sifat |a| ≤ |b| ketika a | b dan b | a; Untuk bilangan bulat positif saja, a | b dan b | a memaksa a = b; waspadai: Menyimpulkan a = b tanpa memeriksa kemungkinan a = −b saat domain mencakup ℤ negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a | b dan b | a untuk a, b ∈ ℤ tak nol, maka |a| ≤ |b| sekaligus |b| ≤ |a|, sehingga |a| = |b| atau a = ±b (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk bilangan bulat positif saja, a | b dan b | a memaksa a = b.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua bilangan bulat memenuhi a | b dan b | a dengan a = −11 memaksa b = 11 atau b = −11. Latihan: Buktikan bahwa untuk a, b ∈ ℤ⁺, jika a | b dan b | a maka a = b.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konsep elemen asosiat pada gelanggang umum.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali sifat antisimetri pada ℤ⁺ dari Bab 1.F.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan a = b tanpa memeriksa kemungkinan a = −b saat domain mencakup ℤ negatif.</p>
  </details>

  <details>
  <summary><h3>D. Menggunakan batas urutan untuk membatasi variabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Menggunakan batas urutan untuk membatasi variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal mencari nilai n ∈ ℤ agar (n − 2) membagi 12.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan soal mencari nilai n ∈ ℤ agar (n − 2) membagi 12; Daftar seluruh pembagi bulat ±1, ±2, ±3, ±4, ±6, ±12, lalu selesaikan untuk n; waspadai: Melupakan pembagi negatif ketika soal meminta semua bilangan bulat n ∈ ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena (n − 2) | 12, maka (n − 2) harus berasal dari himpunan berhingga pembagi bulat 12 (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh pembagi bulat ±1, ±2, ±3, ±4, ±6, ±12, lalu selesaikan untuk n.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari n − 2 ∈ {±1, ±2, ±3, ±4, ±6, ±12} didapat n ∈ {−10, −4, −2, −1, 0, 1, 3, 4, 5, 6, 8, 14}. Latihan: Cari semua bilangan bulat n positif sehingga (n + 1) | 8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekspresi linear sederhana.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh pemecahan masalah terpadu di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pembagi negatif ketika soal meminta semua bilangan bulat n ∈ ℤ.</p>
  </details>

  <details>
  <summary><h3>E. Latihan ketaksamaan dan keterbagian kombinasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan ketaksamaan dan keterbagian kombinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan kelinieran Bab 3.A dan batas urutan |a| ≤ |b|.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan kelinieran Bab 3.A dan batas urutan |a| ≤ |b|; Cari bilangan pengali agar koefisien n saling meniadakan, lalu pakai d | konstanta; waspadai: Salah tanda saat mengalikan ekspresi kedua untuk mengeliminasi n.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d | (a·n + b) dan d | (c·n + e), hilangkan n memakai kelinieran untuk mengurung d dalam pembagi konstanta (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari bilangan pengali agar koefisien n saling meniadakan, lalu pakai d | konstanta.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika d | (2n + 5) dan d | (n + 1), maka d | [(2n + 5) − 2(n + 1)] = 3, sehingga d ∈ {±1, ±3}. Latihan: Tentukan nilai positif d yang mungkin jika d | (3n + 7) dan d | (n + 2).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kombinasi linear dua ekspresi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi untuk mencari FPB dua bilangan lewat selisih di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengalikan ekspresi kedua untuk mengeliminasi n.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas atas pada pembagi bersama</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa batas atas pada pembagi bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap pembagi bersama dari a dan b (tidak keduanya nol) tidak melebihi min(|a|, |b|).</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap pembagi bersama dari a dan b (tidak keduanya nol) tidak melebihi min(|a|, |b|); Bandingkan nilai d yang diperoleh terhadap bilangan positif terkecil di pasangan tersebut; waspadai: Mengira FPB dua bilangan bisa lebih besar dari salah satu bilangan aslinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor persekutuan positif dari dua bilangan tak nol selalu ≤ min(|a|, |b|) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai d yang diperoleh terhadap bilangan positif terkecil di pasangan tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembagi bersama 24 dan 36 paling besar adalah 24 (dan kenyataannya FPB = 12 ≤ 24). Latihan: Mengapa FPB(0, 15) = 15 tetap mematuhi sifat batas bila diukur terhadap bilangan tak nolnya?</p>
  <h4>Batas Cakupan</h4><p>Menjembatani Bab 4 ke definisi formal FPB di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung menuju Bab 5 (Faktor persekutuan terbesar).</p>
  <h4>Kesalahan umum</h4><p>Mengira FPB dua bilangan bisa lebih besar dari salah satu bilangan aslinya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Faktor persekutuan terbesar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi FPB(a, b), sifat koprima, algoritma Euclidean, serta identitas kombinasi linear Bézout.</p>

  <details>
  <summary><h3>A. Definisi formal FPB dan bilangan koprima</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Definisi formal FPB dan bilangan koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan FPB(a, b) sebagai pembagi persekutuan positif terbesar serta syarat koprima.</p>
  <h4>Poin bahasan</h4><p>Merumuskan FPB(a, b) sebagai pembagi persekutuan positif terbesar serta syarat koprima; Notasi baku: FPB(a, b) atau gcd(a, b); waspadai: Menyamakan bilangan koprima dengan dua bilangan yang keduanya harus prima (padahal 8 dan 15 keduanya komposit).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ ℤ tak keduanya nol, d = FPB(a, b) adalah bilangan bulat positif terbesar sehingga d | a dan d | b; jika d = 1 maka a dan b koprima (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Notasi baku: FPB(a, b) atau gcd(a, b); definisikan FPB(0, 0) tidak ditinjau atau dikecualikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembagi positif 18 adalah {1,2,3,6,9,18} dan 24 adalah {1,2,3,4,6,8,12,24}, sehingga FPB(18, 24) = 6. Pasangan (8, 15) koprima sebab FPB(8, 15) = 1. Latihan: Tentukan FPB(14, 21) dan cek apakah (9, 25) koprima.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pasangan dua bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Meneruskan sifat batas urutan dari Bab 4.F.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan bilangan koprima dengan dua bilangan yang keduanya harus prima (padahal 8 dan 15 keduanya komposit).</p>
  </details>

  <details>
  <summary><h3>B. Algoritma Euclidean dua bilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Algoritma Euclidean dua bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FPB secara cepat melalui pembagian bersisa berulang tanpa memfaktorkan.</p>
  <h4>Poin bahasan</h4><p>Menghitung FPB secara cepat melalui pembagian bersisa berulang tanpa memfaktorkan; Ulangi pembagian hingga sisa tepat 0; waspadai: Mengambil hasil bagi q terakhir sebagai FPB alih-alih sisa tak nol terakhir.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas kunci algoritma Euclidean adalah FPB(a, b) = FPB(b, r) untuk a = b·q + r (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi pembagian hingga sisa tepat 0; sisa tak nol terakhir adalah FPB.</p>
  <h4>Contoh &amp; latihan</h4><p>FPB(252, 105): 252 = 105·2 + 42 → 105 = 42·2 + 21 → 42 = 21·2 + 0, sehingga FPB(252, 105) = 21. Latihan: Hitung FPB(198, 126) menggunakan algoritma Euclidean.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kompleksitas Lamé secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menerapkan algoritma pembagian Bab 2 berulang kali.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hasil bagi q terakhir sebagai FPB alih-alih sisa tak nol terakhir.</p>
  </details>

  <details>
  <summary><h3>C. Identitas Bézout melalui substitusi balik</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Identitas Bézout melalui substitusi balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari pasangan bilangan bulat (x, y) sehingga a·x + b·y = FPB(a, b).</p>
  <h4>Poin bahasan</h4><p>Mencari pasangan bilangan bulat (x, y) sehingga a·x + b·y = FPB(a, b); Mulai dari baris sisa terakhir pada algoritma Euclidean, lalu substitusikan sisa-sisa sebelumnya mundur ke atas; waspadai: Lupa memeriksa ulang hasil substitusi balik a·x + b·y terhadap nilai FPB.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas Bézout menjamin terdapat x, y ∈ ℤ sehingga a·x + b·y = FPB(a, b) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari baris sisa terakhir pada algoritma Euclidean, lalu substitusikan sisa-sisa sebelumnya mundur ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari FPB(252, 105) = 21: 21 = 105 − 42·2 = 105 − (252 − 105·2)·2 = 252·(−2) + 105·5. Cek balik: −504 + 525 = 21. Latihan: Cari x dan y untuk 35x + 15y = FPB(35, 15).</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup substitusi balik 2–4 langkah manual.</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali pada latihan FPB Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa ulang hasil substitusi balik a·x + b·y terhadap nilai FPB.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat FPB saat dibagi oleh d</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Menyimpulkan sifat FPB saat dibagi oleh d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa setelah kedua bilangan dibagi FPB-nya, pasangan baru menjadi koprima.</p>
  <h4>Poin bahasan</h4><p>Memastikan bahwa setelah kedua bilangan dibagi FPB-nya, pasangan baru menjadi koprima; Bagi a dan b oleh d untuk menyederhanakan pecahan ke bentuk paling sederhana; waspadai: Berhenti membagi ketika masih ada faktor bersama seperti 12/18 → 6/9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d = FPB(a, b), maka FPB(a/d, b/d) = 1 (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi a dan b oleh d untuk menyederhanakan pecahan ke bentuk paling sederhana.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena FPB(24, 36) = 12, maka 24/12 = 2 dan 36/12 = 3 memiliki FPB(2, 3) = 1 sehingga pecahan 24/36 paling sederhana adalah 2/3. Latihan: Sederhanakan 48/72 memakai FPB.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyederhanaan pasangan dan pecahan bulat.</p>
  <h4>Keterkaitan</h4><p>Membantu perhitungan KPK di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Berhenti membagi ketika masih ada faktor bersama seperti 12/18 → 6/9.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil FPB dengan uji keterbagian dua arah</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Memeriksa hasil FPB dengan uji keterbagian dua arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan angka hasil d memenuhi dua hal: d membagi keduanya dan tidak ada kelipatan lebih besar.</p>
  <h4>Poin bahasan</h4><p>Memastikan angka hasil d memenuhi dua hal: d membagi keduanya dan tidak ada kelipatan lebih besar; Periksa cepat d | a, d | b, lalu pastikan FPB(a/d, b/d) = 1; waspadai: Puas dengan sembarang faktor persekutuan yang belum maksimal.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai d adalah FPB(a, b) bila d | a, d | b, dan setiap pembagi bersama lain membagi d (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa cepat d | a, d | b, lalu pastikan FPB(a/d, b/d) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk klaim FPB(48, 60) = 6: meski 6 | 48 dan 6 | 60, hasil bagi 8 dan 10 masih punya FPB = 2, sehingga d = 6 belum maksimal (seharusnya 12). Latihan: Verifikasi apakah klaim FPB(54, 90) = 18 sudah tepat.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai cek cepat anti-error.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 sebelum masuk ke KPK di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Puas dengan sembarang faktor persekutuan yang belum maksimal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kelipatan persekutuan terkecil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi KPK(a, b), hubungannya dengan FPB, serta penerapan pada kelipatan bersama.</p>

  <details>
  <summary><h3>A. Definisi formal KPK dua bilangan tak nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Definisi formal KPK dua bilangan tak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan KPK(a, b) sebagai kelipatan positif terkecil dari a dan b sekaligus.</p>
  <h4>Poin bahasan</h4><p>Merumuskan KPK(a, b) sebagai kelipatan positif terkecil dari a dan b sekaligus; Daftar kelipatan positif kelipatan terbesar hingga menemukan bilangan pertama yang habis dibagi bilangan kedua; waspadai: Mengambil hasil kali langsung a·b sebagai KPK meski keduanya punya faktor bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ ℤ tak nol, m = KPK(a, b) adalah bilangan bulat positif terkecil sehingga a | m dan b | m (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar kelipatan positif kelipatan terbesar hingga menemukan bilangan pertama yang habis dibagi bilangan kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelipatan positif 6: {6, 12, 18, 24, ...}; kelipatan positif 8: {8, 16, 24, ...}, sehingga KPK(6, 8) = 24. Latihan: Tentukan KPK(9, 12) dengan mendaftar kelipatan awal.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau bilangan bulat tak nol.</p>
  <h4>Keterkaitan</h4><p>Pelengkap langsung konsep FPB dari Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengambil hasil kali langsung a·b sebagai KPK meski keduanya punya faktor bersama.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan KPK dan FPB: KPK(a, b) = |a·b| / FPB(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Hubungan KPK dan FPB: KPK(a, b) = |a·b| / FPB(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung KPK lebih cepat menggunakan FPB yang sudah diperoleh dari algoritma Euclidean.</p>
  <h4>Poin bahasan</h4><p>Menghitung KPK lebih cepat menggunakan FPB yang sudah diperoleh dari algoritma Euclidean; Hitung d = FPB(a, b) dahulu, lalu hitung KPK(a, b) = (|a| / d) · |b| agar angka antara tidak terlalu besar; waspadai: Menerapkan rumus KPK(a, b, c) = abc / FPB(a, b, c) pada tiga bilangan (itu salah!).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua bilangan bulat tak nol a dan b, berlaku identitas FPB(a, b)·KPK(a, b) = |a·b| (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung d = FPB(a, b) dahulu, lalu hitung KPK(a, b) = (|a| / d) · |b| agar angka antara tidak terlalu besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (18, 24): FPB = 6, sehingga KPK(18, 24) = (18/6)·24 = 3·24 = 72. Latihan: Hitung KPK(45, 60) menggunakan identitas FPB·KPK.</p>
  <h4>Batas Cakupan</h4><p>Rumus perkalian tunggal ini khusus berlaku untuk 2 bilangan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan luas pada soal cerita penjadwalan Bab 14 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus KPK(a, b, c) = abc / FPB(a, b, c) pada tiga bilangan (itu salah!).</p>
  </details>

  <details>
  <summary><h3>C. Menghitung KPK dari dua bilangan koprima</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Menghitung KPK dari dua bilangan koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa ketika FPB(a, b) = 1, KPK tepat sama dengan |a·b|.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa ketika FPB(a, b) = 1, KPK tepat sama dengan |a·b|; Periksa cepat apakah FPB = 1 sebelum mengalikan kedua bilangan; waspadai: Mengira dua bilangan yang masing-masing genap bisa koprima.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila a dan b koprima, maka KPK(a, b) = |a·b| sebagai akibat langsung identitas subbab B (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa cepat apakah FPB = 1 sebelum mengalikan kedua bilangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena FPB(7, 15) = 1, maka KPK(7, 15) = 7·15 = 105. Latihan: Tentukan KPK(8, 21) dan KPK(11, 13).</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pasangan dua bilangan koprima.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat koprima Bab 5.A ke KPK.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua bilangan yang masing-masing genap bisa koprima.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil KPK lewat sifat kelipatan bersama</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Memeriksa hasil KPK lewat sifat kelipatan bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa setiap kelipatan persekutuan lain harus habis dibagi KPK.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi bahwa setiap kelipatan persekutuan lain harus habis dibagi KPK; Uji balik: (1) a | m, (2) b | m, (3) FPB(m/|a|, m/|b|) = 1; waspadai: Mengabaikan uji pembagian m/a dan m/b untuk mengecek masih adakah faktor bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a | M dan b | M, maka KPK(a, b) | M (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik: (1) a | m, (2) b | m, (3) FPB(m/|a|, m/|b|) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk klaim KPK(6, 8) = 48: 48/6 = 8 dan 48/8 = 6 masih punya FPB = 2, sehingga 48 bukan yang terkecil (48/2 = 24). Latihan: Cek apakah 90 merupakan KPK(15, 18).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada verifikasi dua bilangan.</p>
  <h4>Keterkaitan</h4><p>Dipakai sebagai cek mutu pada latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji pembagian m/a dan m/b untuk mengecek masih adakah faktor bersama.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat perbedaan peran FPB vs KPK</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Mencatat perbedaan peran FPB vs KPK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum ciri bahasa soal yang mengarah pada FPB (pembagian rata maksimal) vs KPK (bertemu ulang periodik).</p>
  <h4>Poin bahasan</h4><p>Merangkum ciri bahasa soal yang mengarah pada FPB (pembagian rata maksimal) vs KPK (bertemu ulang periodik); Catat: FPB ≤ min(|a|, |b|), sedangkan KPK ≥ max(|a|, |b|); waspadai: Tertukar memilih KPK ketika soal menanyakan pembagian paket sama rata.</p>
  <h4>Definisi &amp; notasi</h4><p>FPB mencari ukuran kelompok terbesar yang membagi rata; KPK mencari titik temu terkecil dari kelipatan berulang (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat: FPB ≤ min(|a|, |b|), sedangkan KPK ≥ max(|a|, |b|).</p>
  <h4>Contoh &amp; latihan</h4><p>Membagi 24 kue dan 36 air mineral ke paket identik terbanyak memakai FPB(24, 36) = 12; dua lampu berkedip setiap 24 detik dan 36 detik menyala bersama lagi tiap KPK(24, 36) = 72 detik. Latihan: Klasifikasikan dua skenario baru untuk FPB dan KPK.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pemilihan konsep sebelum menghitung.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan sifat gabungan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memilih KPK ketika soal menanyakan pembagian paket sama rata.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sifat FPB dan KPK</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperdalam sifat aljabar lanjutan dari FPB dan KPK, termasuk sifat asosiatif tiga bilangan dan aturan FPB(a, b) | KPK(a, b).</p>

  <details>
  <summary><h3>A. Bukti dan cek identitas hasil kali FPB(a, b)·KPK(a, b) = |a·b|</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Bukti dan cek identitas hasil kali FPB(a, b)·KPK(a, b) = |a·b|.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan sifat hasil kali FPB dan KPK berlaku pula untuk bilangan negatif lewat nilai mutlak.</p>
  <h4>Poin bahasan</h4><p>Memastikan sifat hasil kali FPB dan KPK berlaku pula untuk bilangan negatif lewat nilai mutlak; Uji identitas setelah mengganti tanda negatif menjadi nilai mutlak |a| dan |b|; waspadai: Menulis nilai hasil kali negatif saat salah satu bilangan bertanda minus.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil kali FPB dan KPK dua bilangan tak nol selalu sama dengan hasil kali nilai mutlaknya (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji identitas setelah mengganti tanda negatif menjadi nilai mutlak |a| dan |b|.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = −12, b = 18: FPB(−12, 18) = 6, KPK(−12, 18) = 36, dan 6·36 = 216 = |−12·18|. Latihan: Verifikasi identitas tersebut untuk pasangan (−15, −25).</p>
  <h4>Batas Cakupan</h4><p>Berlaku tepat untuk dua bilangan bulat tak nol.</p>
  <h4>Keterkaitan</h4><p>Memperkuat identitas Bab 6.B pada domain bertanda negatif.</p>
  <h4>Kesalahan umum</h4><p>Menulis nilai hasil kali negatif saat salah satu bilangan bertanda minus.</p>
  </details>

  <details>
  <summary><h3>B. Sifat asosiatif untuk tiga bilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Sifat asosiatif untuk tiga bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FPB(a, b, c) dan KPK(a, b, c) secara bertahap dua demi dua.</p>
  <h4>Poin bahasan</h4><p>Menghitung FPB(a, b, c) dan KPK(a, b, c) secara bertahap dua demi dua; Hitung pasangan pertama, lalu gabungkan hasilnya dengan bilangan ketiga; waspadai: Mengira hasil kali 12·18·30 = 6.480 dibagi FPB = 6 menghasilkan KPK (padahal 1.080 ≠ 180).</p>
  <h4>Definisi &amp; notasi</h4><p>Berlaku FPB(a, b, c) = FPB(FPB(a, b), c) dan KPK(a, b, c) = KPK(KPK(a, b), c) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pasangan pertama, lalu gabungkan hasilnya dengan bilangan ketiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (12, 18, 30): FPB(12, 18) = 6 → FPB(6, 30) = 6; KPK(12, 18) = 36 → KPK(36, 30) = 180. Latihan: Hitung FPB(24, 36, 60) dan KPK(24, 36, 60).</p>
  <h4>Batas Cakupan</h4><p>Dapat diperluas ke empat bilangan atau lebih.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal langsung soal tiga bilangan di Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil kali 12·18·30 = 6.480 dibagi FPB = 6 menghasilkan KPK (padahal 1.080 ≠ 180).</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan FPB(a, b) membagi KPK(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Membuktikan FPB(a, b) membagi KPK(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan rantai keterbagian d | a | m dan d | b | m.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan rantai keterbagian d | a | m dan d | b | m; Periksa rasio KPK(a, b) / FPB(a, b) yang selalu berupa bilangan bulat positif; waspadai: Mencari pasangan bilangan untuk soal FPB = 8 dan KPK = 50 tanpa mengecek 8 ∤ 50.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena FPB(a, b) | a dan a | KPK(a, b), sifat transitif menjamin FPB(a, b) | KPK(a, b) (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio KPK(a, b) / FPB(a, b) yang selalu berupa bilangan bulat positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pasangan (20, 30), FPB = 10, KPK = 60, dan 60/10 = 6 ∈ ℤ. Latihan: Mungkinkah ada dua bilangan bulat memiliki FPB = 8 dan KPK = 50?</p>
  <h4>Batas Cakupan</h4><p>Syarat perlu untuk keberadaan pasangan (a, b) dengan FPB dan KPK tertentu.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan sifat transitif Bab 3.C ke Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mencari pasangan bilangan untuk soal FPB = 8 dan KPK = 50 tanpa mengecek 8 ∤ 50.</p>
  </details>

  <details>
  <summary><h3>D. Sifat pergeseran linear FPB(a, b) = FPB(a, b + k·a)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Sifat pergeseran linear FPB(a, b) = FPB(a, b + k·a).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa menambah kelipatan bilangan pertama ke bilangan kedua tidak mengubah FPB.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa menambah kelipatan bilangan pertama ke bilangan kedua tidak mengubah FPB; Pilih k agar nilai b + k·a menjadi sekecil mungkin untuk mempercepat hitungan mental; waspadai: Mengira boleh mengalikan b dengan k sebelum mengambil FPB (itu dapat mengubah FPB).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan pembagi bersama (a, b) identik dengan himpunan pembagi bersama (a, b + k·a) untuk setiap k ∈ ℤ (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih k agar nilai b + k·a menjadi sekecil mungkin untuk mempercepat hitungan mental.</p>
  <h4>Contoh &amp; latihan</h4><p>FPB(100, 104) = FPB(100, 104 − 100) = FPB(100, 4) = 4. Latihan: Hitung mental FPB(2024, 2028) dan FPB(n, n + 1) memakai sifat ini.</p>
  <h4>Batas Cakupan</h4><p>Sifat dasar yang menopang algoritma Euclidean.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa algoritma Bab 5.B bekerja.</p>
  <h4>Kesalahan umum</h4><p>Mengira boleh mengalikan b dengan k sebelum mengambil FPB (itu dapat mengubah FPB).</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari pasangan bilangan dari FPB dan KPK</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan mencari pasangan bilangan dari FPB dan KPK.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan semua pasangan bilangan bulat positif (a, b) jika FPB = d dan KPK = m diketahui.</p>
  <h4>Poin bahasan</h4><p>Menentukan semua pasangan bilangan bulat positif (a, b) jika FPB = d dan KPK = m diketahui; Faktorkan m/d menjadi pasangan faktor koprima (u, v), lalu kalikan masing-masing dengan d; waspadai: Menerima pasangan (u, v) = (2, 6) padahal FPB(2, 6) = 2 ≠ 1 sehingga FPB asli berubah menjadi 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Tulis a = d·u, b = d·v dengan FPB(u, v) = 1 sehingga u·v = m/d (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan m/d menjadi pasangan faktor koprima (u, v), lalu kalikan masing-masing dengan d.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika FPB = 6 dan KPK = 72, maka u·v = 12. Pasangan koprima (u, v) adalah (1, 12) dan (3, 4), memberi pasangan {6, 72} dan {18, 24}. Latihan: Temukan semua pasangan positif dengan FPB = 4 dan KPK = 48.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada nilai m/d kecil yang mudah didaftar.</p>
  <h4>Keterkaitan</h4><p>Melatih penalaran balik pada sifat FPB–KPK.</p>
  <h4>Kesalahan umum</h4><p>Menerima pasangan (u, v) = (2, 6) padahal FPB(2, 6) = 2 ≠ 1 sehingga FPB asli berubah menjadi 12.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil dengan aturan pembatalan koprima</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa hasil dengan aturan pembatalan koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat: bila a | b·c dan FPB(a, b) = 1, maka a | c.</p>
  <h4>Poin bahasan</h4><p>Menerapkan sifat: bila a | b·c dan FPB(a, b) = 1, maka a | c; Periksa dahulu apakah FPB(a, b) = 1 sebelum membatalkan faktor b; waspadai: Membatalkan faktor b tanpa memverifikasi syarat koprima FPB(a, b) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Lema ini diturunkan langsung dari identitas Bézout a·x + b·y = 1 dikalikan c (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dahulu apakah FPB(a, b) = 1 sebelum membatalkan faktor b.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 7 | (15·c) dan FPB(7, 15) = 1, maka pasti 7 | c. Sebaliknya dari 6 | (4·c) tidak boleh disimpulkan 6 | c karena FPB(6, 4) = 2. Latihan: Tentukan nilai terkecil c positif agar 8 | (12·c).</p>
  <h4>Batas Cakupan</h4><p>Pengantar langsung menuju Lemma Euclid pada Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum pengenalan bilangan prima di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Membatalkan faktor b tanpa memverifikasi syarat koprima FPB(a, b) = 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bilangan prima dan komposit awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan pembedaan bilangan prima, bilangan komposit, dan unit 1 sebagai jembatan menuju Buku 02.</p>

  <details>
  <summary><h3>A. Ciri bilangan prima dan komposit</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Ciri bilangan prima dan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan bilangan bulat lebih dari 1 menjadi prima (tepat 2 pembagi positif) atau komposit.</p>
  <h4>Poin bahasan</h4><p>Mengklasifikasikan bilangan bulat lebih dari 1 menjadi prima (tepat 2 pembagi positif) atau komposit; Bilangan 1 bukan prima maupun komposit karena hanya memiliki 1 pembagi positif; waspadai: Memasukkan angka 1 ke dalam daftar bilangan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat p lebih dari 1 disebut prima bila pembagi positifnya hanya 1 dan p; selain itu disebut komposit (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bilangan 1 bukan prima maupun komposit karena hanya memiliki 1 pembagi positif.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan 2, 3, 5, 7, 11 adalah prima; 4 = 2·2, 6 = 2·3, dan 9 = 3·3 adalah komposit; 2 adalah satu-satunya bilangan prima genap. Latihan: Klasifikasikan 1, 13, 15, 21, dan 29.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengenalan awal sebelum bukti lengkap di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep pembagi sejati dari Bab 1.D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 1 ke dalam daftar bilangan prima.</p>
  </details>

  <details>
  <summary><h3>B. Uji pembagi hingga akar kuadrat √n</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Uji pembagi hingga akar kuadrat √n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan mengapa untuk mengecek keprimaan n cukup menguji pembagi prima sampai ⌊√n⌋.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan mengapa untuk mengecek keprimaan n cukup menguji pembagi prima sampai ⌊√n⌋; Hitung ⌊√n⌋ lalu uji apakah ada bilangan prima p ≤ ⌊√n⌋ yang membagi habis n; waspadai: Mengira bilangan ganjil berakhiran 1, 3, 7, atau 9 pasti prima (padahal 91 = 7·13 dan 119 = 7·17).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n = a·b adalah komposit dengan 1 kurang dari a ≤ b, maka a² ≤ a·b = n sehingga a ≤ √n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ⌊√n⌋ lalu uji apakah ada bilangan prima p ≤ ⌊√n⌋ yang membagi habis n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 91, ⌊√91⌋ = 9; uji prima 2, 3, 5, 7 → 7 | 91 (91 = 7·13), jadi 91 komposit! Untuk n = 97, tidak ada prima ≤ 9 membagi 97 sehingga 97 prima. Latihan: Uji keprimaan 83 dan 119.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada bilangan bulat 2–3 digit.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal dasar untuk uji keprimaan Buku 02 Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan ganjil berakhiran 1, 3, 7, atau 9 pasti prima (padahal 91 = 7·13 dan 119 = 7·17).</p>
  </details>

  <details>
  <summary><h3>C. Menemukan bilangan komposit lewat faktor kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menemukan bilangan komposit lewat faktor kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelipatan 2, 3, dan 5 secara cepat untuk menyaring sebagian besar bilangan komposit.</p>
  <h4>Poin bahasan</h4><p>Memeriksa kelipatan 2, 3, dan 5 secara cepat untuk menyaring sebagian besar bilangan komposit; Cek berturut-turut: genap? berakhiran 5? jumlah digit kelipatan 3? baru lanjut ke 7, 11, 13; waspadai: Langsung menganggap bilangan yang lolos uji 2, 3, dan 5 pasti prima tanpa menguji 7 dan seterusnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat digit akhir menangkap habis dibagi 2 atau 5, sedangkan jumlah digit menangkap habis dibagi 3 (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek berturut-turut: genap? berakhiran 5? jumlah digit kelipatan 3? baru lanjut ke 7, 11, 13.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 123, jumlah digit 1+2+3 = 6 (kelipatan 3), sehingga 123 = 3·41 komposit tanpa perlu pembagian panjang. Latihan: Saring bilangan 111, 113, dan 115.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penyaringan awal.</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji akar kuadrat di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap bilangan yang lolos uji 2, 3, dan 5 pasti prima tanpa menguji 7 dan seterusnya.</p>
  </details>

  <details>
  <summary><h3>D. Daftar prima di bawah 50 sebagai acuan cepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Daftar prima di bawah 50 sebagai acuan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghafal dan memeriksa 15 bilangan prima pertama hingga 47.</p>
  <h4>Poin bahasan</h4><p>Menghafal dan memeriksa 15 bilangan prima pertama hingga 47; Gunakan daftar ini sebagai pembagi uji untuk seluruh bilangan hingga 50² − 1 = 2.499; waspadai: Menyelipkan angka 27, 33, 39, atau 49 ke daftar prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Terdapat tepat 15 bilangan prima kurang dari 50: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47 (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar ini sebagai pembagi uji untuk seluruh bilangan hingga 50² − 1 = 2.499.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji n = 221 (√221 ≈ 14,8), cukup coba prima 2, 3, 5, 7, 11, 13 → 221 = 13·17 (komposit). Latihan: Sebutkan 3 bilangan prima berikutnya sesudah 47.</p>
  <h4>Batas Cakupan</h4><p>Hanya sebagai tabel rujukan dasar.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi latihan faktorisasi Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menyelipkan angka 27, 33, 39, atau 49 ke daftar prima.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hubungan FPB dua bilangan prima berbeda</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa hubungan FPB dua bilangan prima berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa dua bilangan prima berbeda p ≠ q selalu koprima.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa dua bilangan prima berbeda p ≠ q selalu koprima; Langsung simpulkan FPB(p, q) = 1 dan KPK(p, q) = p·q untuk p ≠ q prima; waspadai: Mengasumsikan FPB(p, p) = 1 (padahal FPB(p, p) = p).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagi positif p hanya {1, p} dan q hanya {1, q}; bila p ≠ q satu-satunya pembagi bersama adalah 1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langsung simpulkan FPB(p, q) = 1 dan KPK(p, q) = p·q untuk p ≠ q prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 11 dan q = 17: FPB(11, 17) = 1 dan KPK(11, 17) = 187. Latihan: Tentukan FPB(13, 13) dan KPK(13, 13) bila kedua bilangan prima tersebut sama.</p>
  <h4>Batas Cakupan</h4><p>Khusus untuk pasangan bilangan prima.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 sebelum masuk ke representasi basis bilangan di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan FPB(p, p) = 1 (padahal FPB(p, p) = p).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Representasi basis bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan algoritma pembagian berulang untuk mengonversi bilangan desimal ke basis biner (2), oktal (8), dan heksadesimal (16) beserta pemeriksaan baliknya.</p>

  <details>
  <summary><h3>A. Prinsip ekspansi basis b dan basis sepuluh</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Prinsip ekspansi basis b dan basis sepuluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis bilangan bulat positif sebagai jumlah kelipatan pangkat basis b.</p>
  <h4>Poin bahasan</h4><p>Menulis bilangan bulat positif sebagai jumlah kelipatan pangkat basis b; Untuk mengonversi dari basis b ke basis 10, kalikan setiap digit dengan bⁱ sesuai posisinya lalu jumlahkan; waspadai: Menulis digit bernilai ≥ b di dalam basis b (misal angka 2 pada biner).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk basis b ≥ 2, setiap n ∈ ℤ⁺ punya representasi unik n = aₖ·bᵏ + … + a₁·b + a₀ dengan 0 ≤ aᵢ kurang dari b (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengonversi dari basis b ke basis 10, kalikan setiap digit dengan bⁱ sesuai posisinya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan biner 101101₂ = 1·2⁵ + 0·2⁴ + 1·2³ + 1·2² + 0·2¹ + 1·2⁰ = 32 + 0 + 8 + 4 + 0 + 1 = 45₁₀. Latihan: Ubah 11011₂ dan 234₅ ke basis sepuluh.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan bulat positif basis 2, 5, 8, 10, dan 16.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung eksistensi dan ketunggalan algoritma pembagian Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menulis digit bernilai ≥ b di dalam basis b (misal angka 2 pada biner).</p>
  </details>

  <details>
  <summary><h3>B. Konversi desimal ke biner (basis 2) lewat pembagian berulang</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Konversi desimal ke biner (basis 2) lewat pembagian berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan urutan bit biner menggunakan sisa bagi oleh 2 dari bawah ke atas.</p>
  <h4>Poin bahasan</h4><p>Menemukan urutan bit biner menggunakan sisa bagi oleh 2 dari bawah ke atas; Bagi berulang oleh 2 hingga hasil bagi 0, lalu baca sisa dari langkah terakhir ke pertama; waspadai: Membaca urutan sisa dari atas ke bawah sehingga hasilnya terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap langkah n = 2·q + r menghasilkan digit biner r ∈ {0, 1} paling kanan dari hasil bagi yang tersisa (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi berulang oleh 2 hingga hasil bagi 0, lalu baca sisa dari langkah terakhir ke pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 45₁₀: 45 = 2·22 + 1; 22 = 2·11 + 0; 11 = 2·5 + 1; 5 = 2·2 + 1; 2 = 2·1 + 0; 1 = 2·0 + 1 → dibaca terbalik menjadi 101101₂. Latihan: Konversikan 58₁₀ dan 75₁₀ ke basis 2.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan desimal 2–3 digit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi konversi balik di subbab A.</p>
  <h4>Kesalahan umum</h4><p>Membaca urutan sisa dari atas ke bawah sehingga hasilnya terbalik.</p>
  </details>

  <details>
  <summary><h3>C. Konversi ke basis oktal (8) dan heksadesimal (16)</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Konversi ke basis oktal (8) dan heksadesimal (16).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan pembagian berulang oleh 8 dan 16 termasuk simbol A–F untuk sisa 10–15.</p>
  <h4>Poin bahasan</h4><p>Mempraktikkan pembagian berulang oleh 8 dan 16 termasuk simbol A–F untuk sisa 10–15; Bagi oleh 8 untuk oktal atau 16 untuk heksadesimal; waspadai: Menulis sisa 12 sebagai dua digit &#x27;12&#x27; alih-alih huruf tunggal &#x27;C&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada basis 16, sisa 10, 11, 12, 13, 14, 15 masing-masing ditulis A, B, C, D, E, F (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi oleh 8 untuk oktal atau 16 untuk heksadesimal; baca sisa dari bawah ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 202₁₀ ke basis 16: 202 = 16·12 + 10 (sisa A); 12 = 16·0 + 12 (sisa C) → CA₁₆. Cek balik: 12·16 + 10 = 202. Latihan: Ubah 175₁₀ ke basis 8 dan basis 16.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aritmetika komplemen dua.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan keseragaman algoritma pembagian lintas basis.</p>
  <h4>Kesalahan umum</h4><p>Menulis sisa 12 sebagai dua digit &#x27;12&#x27; alih-alih huruf tunggal &#x27;C&#x27;.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil konversi lewat ekspansi balik</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Memeriksa hasil konversi lewat ekspansi balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi keakuratan representasi basis dengan menjumlahkan kembali bobot pangkatnya.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi keakuratan representasi basis dengan menjumlahkan kembali bobot pangkatnya; Hitung jumlah digit × pangkat basis mulai dari indeks 0 di paling kanan; waspadai: Memulai pangkat basis dari b¹ alih-alih b⁰ pada digit paling kanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi basis b benar jika dan hanya jika Σ aᵢ·bⁱ tepat kembali ke nilai desimal awal (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah digit × pangkat basis mulai dari indeks 0 di paling kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 255₁₀ = 377₈: 3·64 + 7·8 + 7 = 192 + 56 + 7 = 255. Cek benar! Latihan: Verifikasi apakah 111001₂ benar sama dengan 57₁₀.</p>
  <h4>Batas Cakupan</h4><p>Berlaku sebagai prosedur audit wajib setiap kali mengonversi basis.</p>
  <h4>Keterkaitan</h4><p>Menjadi kebiasaan cek ulang sebelum Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memulai pangkat basis dari b¹ alih-alih b⁰ pada digit paling kanan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat pintasan pengelompokan bit biner ke oktal/heksa</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Mencatat pintasan pengelompokan bit biner ke oktal/heksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan fakta 8 = 2³ dan 16 = 2⁴ untuk konversi cepat tanpa melewati desimal.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan fakta 8 = 2³ dan 16 = 2⁴ untuk konversi cepat tanpa melewati desimal; Kelompokkan bit dari kanan menjadi blok 3 bit (oktal) atau 4 bit (heksa), tambah 0 di kiri bila kurang; waspadai: Mengelompokkan blok bit dari arah kiri sehingga nilai tempat berubah.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga bit biner tepat memetakan 1 digit oktal, dan empat bit biner tepat memetakan 1 digit heksadesimal (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan bit dari kanan menjadi blok 3 bit (oktal) atau 4 bit (heksa), tambah 0 di kiri bila kurang.</p>
  <h4>Contoh &amp; latihan</h4><p>11001010₂ dikelompokkan 4 bit menjadi 1100 1010 → C A → CA₁₆ (sama persis dengan hasil 202₁₀). Latihan: Ubah 101110₂ langsung ke oktal dengan blok 3 bit.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada basis yang merupakan pangkat dari 2.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar sifat jumlah/hasil kali Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengelompokkan blok bit dari arah kiri sehingga nilai tempat berubah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Jumlah dan hasil kali yang habis dibagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan keterbagian pada ekspresi aljabar bilangan berurutan, kuadrat, serta penjumlahan suku.</p>

  <details>
  <summary><h3>A. Hasil kali dua dan tiga bilangan bulat berurutan</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Hasil kali dua dan tiga bilangan bulat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa n(n+1) selalu genap dan n(n+1)(n+2) selalu habis dibagi 6.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa n(n+1) selalu genap dan n(n+1)(n+2) selalu habis dibagi 6; Gunakan pembagian kasus berdasarkan sisa pembagian n oleh 2 atau 3; waspadai: Membuktikan hanya dengan satu nilai n = 1 lalu langsung mengklaim berlaku umum.</p>
  <h4>Definisi &amp; notasi</h4><p>Di antara k bilangan bulat berurutan, tepat satu habis dibagi k (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pembagian kasus berdasarkan sisa pembagian n oleh 2 atau 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 5: 5·6 = 30 (habis dibagi 2) dan 5·6·7 = 210 (habis dibagi 6). Latihan: Buktikan bahwa n(n+1)(n+2)(n+3) selalu habis dibagi 24.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ekspresi polinomial sederhana.</p>
  <h4>Keterkaitan</h4><p>Menerapkan algoritma pembagian Bab 2 untuk klasifikasi sisa.</p>
  <h4>Kesalahan umum</h4><p>Membuktikan hanya dengan satu nilai n = 1 lalu langsung mengklaim berlaku umum.</p>
  </details>

  <details>
  <summary><h3>B. Keterbagian selisih pangkat (aⁿ − bⁿ)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Keterbagian selisih pangkat (aⁿ − bⁿ).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan pemfaktoran (a − b) membagi (aⁿ − bⁿ) untuk setiap n ∈ ℤ⁺.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan pemfaktoran (a − b) membagi (aⁿ − bⁿ) untuk setiap n ∈ ℤ⁺; Substitusikan b = 1 untuk menunjukkan (a − 1) | (aⁿ − 1); waspadai: Mengira (a + b) selalu membagi (aⁿ + bⁿ) untuk semua n (itu hanya berlaku untuk n ganjil!).</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas aljabar aⁿ − bⁿ = (a − b)(aⁿ⁻¹ + aⁿ⁻²b + … + bⁿ⁻¹) menjamin (a − b) | (aⁿ − bⁿ) (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan b = 1 untuk menunjukkan (a − 1) | (aⁿ − 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = 7, b = 3, n = 3: 7³ − 3³ = 343 − 27 = 316, dan 316 dibagi (7 − 3) = 4 menghasilkan 79 tanpa sisa. Latihan: Tunjukkan bahwa 6 | (7ⁿ − 1) untuk semua n ∈ ℤ⁺.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup pemfaktoran dasar pangkat bulat positif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sifat kelinieran dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira (a + b) selalu membagi (aⁿ + bⁿ) untuk semua n (itu hanya berlaku untuk n ganjil!).</p>
  </details>

  <details>
  <summary><h3>C. Jumlah bilangan ganjil dan pola n²</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Jumlah bilangan ganjil dan pola n².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat hubungan sisa pembagian bilangan kuadrat n² oleh 4.</p>
  <h4>Poin bahasan</h4><p>Melihat hubungan sisa pembagian bilangan kuadrat n² oleh 4; Bagi dua kasus: n = 2k ⇒ n² = 4k² (sisa 0); waspadai: Lupa memisahkan kasus genap dan ganjil saat menguji bentuk n².</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap n ∈ ℤ, n² hanya menyisakan 0 atau 1 ketika dibagi 4 (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi dua kasus: n = 2k ⇒ n² = 4k² (sisa 0); n = 2k+1 ⇒ n² = 4k(k+1) + 1 (sisa 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Kuadrat 6² = 36 = 4·9 + 0; kuadrat 7² = 49 = 4·12 + 1. Akibatnya tidak ada kuadrat sempurna yang berbentuk 4m + 2 atau 4m + 3. Latihan: Tentukan sisa yang mungkin dari n² bila dibagi 3.</p>
  <h4>Batas Cakupan</h4><p>Pengantar awal argumen residu kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan manfaat analisis sisa pembagian dalam pembuktian.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan kasus genap dan ganjil saat menguji bentuk n².</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil bukti kasus sisa</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Memeriksa hasil bukti kasus sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan pembagian kasus (exhaustive cases) mencakup seluruh bilangan bulat tanpa celah.</p>
  <h4>Poin bahasan</h4><p>Memastikan pembagian kasus (exhaustive cases) mencakup seluruh bilangan bulat tanpa celah; Cek ulang jumlah kasus harus persis sama dengan nilai pembagi d; waspadai: Hanya menguji n = 3k+1 dan lupa menguji kasus n = 3k+2.</p>
  <h4>Definisi &amp; notasi</h4><p>Partisi menurut sisa pembagi d wajib memuat semua r ∈ {0, 1, …, d − 1} (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ulang jumlah kasus harus persis sama dengan nilai pembagi d.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji 3 | n(n² + 2), uji tiga kasus: n = 3k, 3k+1, dan 3k+2. Ketiganya menghasilkan faktor 3 sehingga bukti lengkap. Latihan: Uji apakah 3 | (n³ − n) untuk ketiga kasus sisa modulo 3.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada argumen kasus berhingga kecil.</p>
  <h4>Keterkaitan</h4><p>Melatih struktur pembuktian lengkap.</p>
  <h4>Kesalahan umum</h4><p>Hanya menguji n = 3k+1 dan lupa menguji kasus n = 3k+2.</p>
  </details>

  <details>
  <summary><h3>E. Latihan ekspresi kombinasi pembagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan ekspresi kombinasi pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengerjakan pembuktian singkat pada jumlah beberapa suku berfaktor tetap.</p>
  <h4>Poin bahasan</h4><p>Mengerjakan pembuktian singkat pada jumlah beberapa suku berfaktor tetap; Sederhanakan dulu ekspresi aljabarnya lalu faktorkan pembagi yang dicari; waspadai: Salah memfaktorkan tanda negatif di dalam kurung.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan sifat kelinieran Bab 3.A untuk memisahkan suku kelipatan pembagi dari sisa tetapnya (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan dulu ekspresi aljabarnya lalu faktorkan pembagi yang dicari.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menunjukkan 4 | (5ⁿ + 3) tidak selalu berlaku? Cek n=1: 8 (habis), n=2: 28 (habis) karena 5ⁿ − 1 selalu kelipatan 4 sehingga 5ⁿ + 3 = (5ⁿ − 1) + 4 selalu kelipatan 4! Latihan: Buktikan bahwa 5 | (6ⁿ + 4) untuk semua n ∈ ℤ⁺.</p>
  <h4>Batas Cakupan</h4><p>Hanya memakai aljabar elementer.</p>
  <h4>Keterkaitan</h4><p>Menyatukan sifat Bab 3 dan Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Salah memfaktorkan tanda negatif di dalam kurung.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran bukti terhadap bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa kewajaran bukti terhadap bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah pernyataan yang terbukti untuk n ≥ 1 tetap sah untuk n = 0 atau n negatif.</p>
  <h4>Poin bahasan</h4><p>Menguji apakah pernyataan yang terbukti untuk n ≥ 1 tetap sah untuk n = 0 atau n negatif; Substitusikan n = 0 dan n = −1 untuk menguji apakah ekspresi tetap bulat dan memenuhi keterbagian; waspadai: Menyimpulkan rumus berlaku untuk &#x27;semua bilangan bulat&#x27; padahal bukti hanya untuk n ≥ 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Domain variabel n harus dinyatakan jelas sejak awal bukti (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan n = 0 dan n = −1 untuk menguji apakah ekspresi tetap bulat dan memenuhi keterbagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 6 | n(n+1)(n+2): pada n = −1 hasilnya 0 (6 | 0 benar), pada n = −4 hasilnya −24 (6 | −24 benar). Latihan: Cek apakah 6 | (7ⁿ − 1) berlaku saat n = 0.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada konsistensi domain.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum bedah kesalahan umum di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan rumus berlaku untuk &#x27;semua bilangan bulat&#x27; padahal bukti hanya untuk n ≥ 1.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling sering pada topik keterbagian dan algoritma pembagian beserta perbaikan praktisnya.</p>

  <details>
  <summary><h3>A. Menganggap pembagi boleh bernilai nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Menganggap pembagi boleh bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa notasi 0 | a ditolak dalam definisi keterbagian baku.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa notasi 0 | a ditolak dalam definisi keterbagian baku; Selalu periksa syarat penyebut atau pembagi ≠ 0 sebelum menulis langkah a | b; waspadai: Mencoret faktor (x − 2) di kedua sisi tanpa mengecek kemungkinan x = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan a = 0·k tidak memiliki solusi untuk a ≠ 0 dan tak tunggal untuk a = 0 sehingga pembagi wajib tak nol (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa syarat penyebut atau pembagi ≠ 0 sebelum menulis langkah a | b.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim &#x27;0 membagi 0 jadi 0/0 = 1&#x27; keliru karena 0·5 = 0 juga benar sehingga hasil bagi tidak tunggal. Latihan: Koreksi pernyataan &#x27;setiap bilangan bulat dibagi nol menghasilkan nol&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan definisi di ℤ.</p>
  <h4>Keterkaitan</h4><p>Menguatkan catatan kasus khusus dari Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Mencoret faktor (x − 2) di kedua sisi tanpa mengecek kemungkinan x = 2.</p>
  </details>

  <details>
  <summary><h3>B. Salah tanda pada sisa pembagian bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Salah tanda pada sisa pembagian bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi sisa negatif hasil pembulatan ke nol pada kalkulator atau bahasa pemrograman tertentu.</p>
  <h4>Poin bahasan</h4><p>Mendeteksi sisa negatif hasil pembulatan ke nol pada kalkulator atau bahasa pemrograman tertentu; Jika menemukan r negatif (dengan |r| kurang dari b), perbaiki dengan r_baru = r + b dan q_baru = q − 1; waspadai: Menyalin hasil sisa operator &#x27;%&#x27; dari beberapa bahasa pemrograman langsung tanpa penyesuaian tanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Algoritma pembagian baku mewajibkan 0 ≤ r kurang dari b untuk setiap a ∈ ℤ (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika menemukan r negatif (dengan |r| kurang dari b), perbaiki dengan r_baru = r + b dan q_baru = q − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada (−17, 5), hasil keliru q = −3, r = −2 diperbaiki menjadi q = −4, r = 3 sebab 5·(−4) + 3 = −17 dan 0 ≤ 3 kurang dari 5. Latihan: Perbaiki hasil keliru (−25, 4) → q = −6, r = −1 menjadi pasangan yang sah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagi positif b lebih dari 0.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali pada prosedur benar di Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menyalin hasil sisa operator &#x27;%&#x27; dari beberapa bahasa pemrograman langsung tanpa penyesuaian tanda.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kebenaran umum dari satu atau dua contoh</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Menyimpulkan kebenaran umum dari satu atau dua contoh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bukti deduktif umum dari pemeriksaan beberapa angka kecil.</p>
  <h4>Poin bahasan</h4><p>Membedakan bukti deduktif umum dari pemeriksaan beberapa angka kecil; Wajib gunakan variabel umum (misal n = 2k, n = 2k+1) atau sifat aljabar untuk klaim &#x27;setiap&#x27;; waspadai: Menulis &#x27;terlihat dari pola 3 contoh maka terbukti untuk semua n&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh numerik hanya membuktikan eksistensi atau menyangkal pernyataan universal, tidak membuktikan kebenaran semua n (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Wajib gunakan variabel umum (misal n = 2k, n = 2k+1) atau sifat aljabar untuk klaim &#x27;setiap&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Polinomial n² + n + 41 bernilai prima untuk n = 0 sampai n = 39, namun gagal pada n = 40 (40² + 40 + 41 = 41² komposit!). Latihan: Mengapa mengecek 10 nilai n saja belum cukup untuk mengklaim sifat berlaku umum?</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada disiplin penalaran matematis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi keterampilan contoh tandingan Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;terlihat dari pola 3 contoh maka terbukti untuk semua n&#x27;.</p>
  </details>

  <details>
  <summary><h3>D. Cara sistematis memperbaiki bukti keterbagian yang cacat</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Cara sistematis memperbaiki bukti keterbagian yang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan daftar periksa tiga langkah: cek definisi, cek arah implikasi, dan cek kasus batas.</p>
  <h4>Poin bahasan</h4><p>Menyediakan daftar periksa tiga langkah: cek definisi, cek arah implikasi, dan cek kasus batas; Baca ulang setiap baris bukti sambil menanyakan &#x27;sifat mana yang membenarkan baris ini?&#x27;; waspadai: Langsung mengganti bukti tanpa menemukan baris mana yang sebenarnya salah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan bukti paling sering timbul dari arah implikasi terbalik atau asumsi tersembunyi tanpa alasan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca ulang setiap baris bukti sambil menanyakan &#x27;sifat mana yang membenarkan baris ini?&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Baris cacat &#x27;karena 4 | ab maka 4 | a atau 4 | b&#x27; langsung tertangkap dengan uji contoh a = 2, b = 2. Latihan: Periksa dan perbaiki kalimat &#x27;FPB(a, b) selalu membagi a + b dan a − b, maka FPB(a, b) = FPB(a + b, a − b)&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit argumen dasar.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan siswa menghadapi soal campuran Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti bukti tanpa menemukan baris mana yang sebenarnya salah.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa kembali notasi a | b vs a / b</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa kembali notasi a | b vs a / b.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pernyataan logika &#x27;a | b&#x27; (bernilai benar/salah) dari bilangan pecahan &#x27;a / b&#x27;.</p>
  <h4>Poin bahasan</h4><p>Membedakan pernyataan logika &#x27;a | b&#x27; (bernilai benar/salah) dari bilangan pecahan &#x27;a / b&#x27;; Jangan menulis &#x27;3 | 12 = 4&#x27;; waspadai: Menggunakan garis miring &#x27;/&#x27; atau garis tegak &#x27;|&#x27; secara bergantian tanpa beda makna.</p>
  <h4>Definisi &amp; notasi</h4><p>Simbol garis tegak &#x27;|&#x27; menyatakan relasi biner, bukan operasi pembagian aritmetika (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menulis &#x27;3 | 12 = 4&#x27;; tulis &#x27;3 | 12 karena 12/3 = 4&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Benar: &#x27;5 | 20 dan 20/5 = 4&#x27;. Salah: &#x27;5 | 20 = 4&#x27;. Latihan: Perbaiki penulisan notasi pada kalimat &#x27;diketahui 7 | 42 = 6 sehingga 42 | 7 salah&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan penulisan matematika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum blok latihan intensif Bab 12–14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan garis miring &#x27;/&#x27; atau garis tegak &#x27;|&#x27; secara bergantian tanpa beda makna.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan algoritma pembagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertahap untuk memantapkan pencarian q dan r pada bilangan positif, negatif, serta campuran.</p>

  <details>
  <summary><h3>A. Soal pembagian bersisa bilangan positif</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Soal pembagian bersisa bilangan positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kecepatan dan ketepatan menghitung q dan r pada pasangan a, b positif.</p>
  <h4>Poin bahasan</h4><p>Melatih kecepatan dan ketepatan menghitung q dan r pada pasangan a, b positif; Hitung q dan r untuk tiap pasangan lalu cek balik b·q + r = a; waspadai: Lupa bahwa untuk (99, 100) hasilnya q = 0 dan r = 99.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua pasangan positif memenuhi 0 ≤ r kurang dari b dengan q = ⌊a/b⌋ (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung q dan r untuk tiap pasangan lalu cek balik b·q + r = a.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan (157, 12): 157 = 12·13 + 1 → q = 13, r = 1. Latihan: Tentukan (q, r) untuk (215, 14), (300, 17), dan (99, 100).</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pembagi dua digit kecil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa untuk (99, 100) hasilnya q = 0 dan r = 99.</p>
  </details>

  <details>
  <summary><h3>B. Soal pembagian bersisa bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Soal pembagian bersisa bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji ketelitian penentuan q dan r saat a negatif dan b positif.</p>
  <h4>Poin bahasan</h4><p>Menguji ketelitian penentuan q dan r saat a negatif dan b positif; Cek ketat bahwa r berada di antara 0 dan b − 1; waspadai: Menjawab q = −9 dan r = −2 pada pasangan (−83, 9).</p>
  <h4>Definisi &amp; notasi</h4><p>Pembulatan ke bawah pada bilangan negatif selalu memperkecil nilai q satu tingkat bila tidak habis dibagi (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek ketat bahwa r berada di antara 0 dan b − 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan (−83, 9): karena −9·9 = −81 (masih lebih besar dari −83), ambil q = −10 sehingga −83 = 9·(−10) + 7 (r = 7). Latihan: Hitung (q, r) untuk (−65, 8), (−120, 11), dan (−5, 12).</p>
  <h4>Batas Cakupan</h4><p>Khusus a negatif dan b positif.</p>
  <h4>Keterkaitan</h4><p>Memperkuat perbaikan kesalahan Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menjawab q = −9 dan r = −2 pada pasangan (−83, 9).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran dengan pembagi bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Soal campuran dengan pembagi bervariasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan soal habis dibagi, positif bersisa, negatif habis dibagi, dan negatif bersisa.</p>
  <h4>Poin bahasan</h4><p>Menyatukan soal habis dibagi, positif bersisa, negatif habis dibagi, dan negatif bersisa; Bentuk tabel 4 kolom: a | b | q | r | cek (b·q+r); waspadai: Menukar posisi a dan b saat a lebih kecil dari b.</p>
  <h4>Definisi &amp; notasi</h4><p>Latihan campuran melatih peralihan cepat aturan r = 0 dan penyesuaian tanda negatif (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk tabel 4 kolom: a | b | q | r | cek (b·q+r).</p>
  <h4>Contoh &amp; latihan</h4><p>Pasangan (−96, 12): r = 0 dan q = −8; pasangan (0, 7): q = 0 dan r = 0. Latihan: Lengkapi tabel untuk (72, 12), (−73, 12), dan (11, 15).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada variasi tanda.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan FPB/KPK di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi a dan b saat a lebih kecil dari b.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi langkah kunci</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Pembahasan dan verifikasi langkah kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kunci terukur untuk seluruh tipe soal A–C.</p>
  <h4>Poin bahasan</h4><p>Menyediakan kunci terukur untuk seluruh tipe soal A–C; Bandingkan langkah perantara terutama pada soal a negatif; waspadai: Hanya mencocokkan nilai q tanpa memeriksa r.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap jawaban dinyatakan benar bila dua uji (b·q + r = a dan 0 ≤ r kurang dari b) lolos bersamaan (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan langkah perantara terutama pada soal a negatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (−5, 12): 12·(−1) + 7 = −5 dan 0 ≤ 7 kurang dari 12, jadi q = −1, r = 7. Latihan: Periksa jawaban teman yang menulis q = 0, r = −5 untuk (−5, 12).</p>
  <h4>Batas Cakupan</h4><p>Berisi rubrik verifikasi cepat.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi mandiri Bab 12.A–C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan nilai q tanpa memeriksa r.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat pola sisa berulang untuk pembagi kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat pola sisa berulang untuk pembagi kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati siklus sisa {0, 1, …, b − 1} saat a naik berurutan satu demi satu.</p>
  <h4>Poin bahasan</h4><p>Mengamati siklus sisa {0, 1, …, b − 1} saat a naik berurutan satu demi satu; Catat sisa pembagian untuk 8 bilangan berurutan oleh b = 4; waspadai: Memutus siklus sisa di nol saat berpindah dari bilangan negatif ke positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Barisan sisa r dari pembagian berurutan oleh b membentuk pola periodik berpanjang b (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat sisa pembagian untuk 8 bilangan berurutan oleh b = 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk a = −2, −1, 0, 1, 2, 3, 4, 5 dibagi 4, sisanya berturut-turut: 2, 3, 0, 1, 2, 3, 0, 1. Latihan: Tulis pola sisa untuk a = −3..4 dibagi 5.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif aritmetika modular pada rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum latihan FPB/KPK Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memutus siklus sisa di nol saat berpindah dari bilangan negatif ke positif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan FPB dan KPK</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan latihan lengkap FPB, KPK, kombinasi linear Bézout, serta perhitungan untuk tiga bilangan bulat.</p>

  <details>
  <summary><h3>A. Soal FPB dan KPK dua bilangan dengan Euclidean</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal FPB dan KPK dua bilangan dengan Euclidean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung FPB melalui algoritma Euclidean lalu KPK memakai rumus hasil kali.</p>
  <h4>Poin bahasan</h4><p>Menghitung FPB melalui algoritma Euclidean lalu KPK memakai rumus hasil kali; Selesaikan pembagian bersisa berulang hingga r = 0, lalu hitung KPK; waspadai: Langsung mengalikan 119·544 sebelum membagi dengan FPB sehingga rawan salah hitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan (a, b) selalu memenuhi KPK(a, b) = (|a|/FPB)·|b| (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan pembagian bersisa berulang hingga r = 0, lalu hitung KPK.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (119, 544): 544 = 119·4 + 68 → 119 = 68·1 + 51 → 68 = 51·1 + 17 → 51 = 17·3 + 0; FPB = 17, KPK = (119/17)·544 = 3808. Latihan: Hitung FPB dan KPK dari (84, 126) serta (96, 160).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dua bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Bab 5.B dan Bab 6.B.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengalikan 119·544 sebelum membagi dengan FPB sehingga rawan salah hitung.</p>
  </details>

  <details>
  <summary><h3>B. Soal FPB dan KPK tiga bilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal FPB dan KPK tiga bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan sifat asosiatif dua tahap untuk mencari FPB(a, b, c) dan KPK(a, b, c).</p>
  <h4>Poin bahasan</h4><p>Menggunakan sifat asosiatif dua tahap untuk mencari FPB(a, b, c) dan KPK(a, b, c); Selesaikan pasangan pertama terlebih dahulu, baru proses hasilnya bersama bilangan ketiga; waspadai: Mengalikan ketiga bilangan lalu membaginya dengan FPB tiga bilangan.</p>
  <h4>Definisi &amp; notasi</h4><p>FPB(a, b, c) = FPB(FPB(a, b), c) dan KPK(a, b, c) = KPK(KPK(a, b), c) (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan pasangan pertama terlebih dahulu, baru proses hasilnya bersama bilangan ketiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (24, 36, 60): FPB(24, 36) = 12 → FPB(12, 60) = 12; KPK(24, 36) = 72 → KPK(72, 60) = 360. Latihan: Hitung FPB(18, 30, 42) dan KPK(18, 30, 42).</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai faktorisasi prima penuh (itu didalami Buku 02).</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat asosiatif Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan ketiga bilangan lalu membaginya dengan FPB tiga bilangan.</p>
  </details>

  <details>
  <summary><h3>C. Soal kombinasi linear Bézout ax + by = FPB(a, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal kombinasi linear Bézout ax + by = FPB(a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari koefisien bulat x dan y melalui substitusi balik langkah Euclidean.</p>
  <h4>Poin bahasan</h4><p>Mencari koefisien bulat x dan y melalui substitusi balik langkah Euclidean; Substitusi mundur tiap sisa mulai dari baris kedua terakhir, lalu uji hasil akhir a·x + b·y; waspadai: Salah menyalin tanda negatif saat menggabungkan dua suku serupa pada substitusi balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi Bézout tidak tunggal, tetapi selalu dapat diperoleh langsung dari baris sisa algoritma Euclidean (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi mundur tiap sisa mulai dari baris kedua terakhir, lalu uji hasil akhir a·x + b·y.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (252, 105), didapat 21 = 252·(-2) + 105·(5); untuk (119, 544), didapat 17 = 119·(-9) + 544·(2). Latihan: Tentukan (x, y) sehingga 45x + 28y = 1.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pasangan bilangan 2–3 digit.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 5.C secara praktis.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin tanda negatif saat menggabungkan dua suku serupa pada substitusi balik.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan cek silang jawaban</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan cek silang jawaban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan protokol verifikasi cepat untuk setiap tipe soal FPB, KPK, dan Bézout.</p>
  <h4>Poin bahasan</h4><p>Menyediakan protokol verifikasi cepat untuk setiap tipe soal FPB, KPK, dan Bézout; Uji balik pada akhir setiap soal tanpa melewatkan satu pun pemeriksaan tanda; waspadai: Menghentikan langkah begitu nilai d ditemukan padahal soal juga meminta (x, y).</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci cek: d | a, d | b, d | c; a, b, c | m; dan a·x + b·y tepat sama dengan d (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik pada akhir setiap soal tanpa melewatkan satu pun pemeriksaan tanda.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (119, 544): 119·(−9) + 544·2 = −1.071 + 1.088 = 17. Tepat! Latihan: Verifikasi apakah pasangan (x = 4, y = −3) memenuhi 14x + 19y = 1.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian audit mandiri.</p>
  <h4>Keterkaitan</h4><p>Memandu koreksi mandiri Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan langkah begitu nilai d ditemukan padahal soal juga meminta (x, y).</p>
  </details>

  <details>
  <summary><h3>E. Latihan hubungan pembagi persekutuan dan faktor selisih</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan hubungan pembagi persekutuan dan faktor selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai sifat FPB(a, b) | |a − b| untuk menebak FPB dua bilangan berdekatan dengan cepat.</p>
  <h4>Poin bahasan</h4><p>Memakai sifat FPB(a, b) | |a − b| untuk menebak FPB dua bilangan berdekatan dengan cepat; Hitung selisih kecil |a − b| lalu periksa faktor mana yang membagi a dan b; waspadai: Mengira |a − b| selalu tepat sama dengan FPB (contoh: selisih 12 dan 16 adalah 4, tapi selisih 12 dan 18 adalah 6; selisih 12 dan 20 adalah 8 padahal FPB-nya 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pembagi bersama a dan b pasti membagi selisihnya |a − b| (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih kecil |a − b| lalu periksa faktor mana yang membagi a dan b.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (1001, 1008), selisihnya 7; karena 7 | 1001 (1001 = 7·143), langsung diperoleh FPB(1001, 1008) = 7. Latihan: Cari FPB(2025, 2034) dan FPB(305, 310) dengan cara selisih.</p>
  <h4>Batas Cakupan</h4><p>Paling efektif untuk pasangan bilangan yang selisihnya kecil.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan sifat pergeseran linear Bab 7.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira |a − b| selalu tepat sama dengan FPB (contoh: selisih 12 dan 16 adalah 4, tapi selisih 12 dan 18 adalah 6; selisih 12 dan 20 adalah 8 padahal FPB-nya 4).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa hasil dengan tabel ringkasan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa hasil dengan tabel ringkasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghimpun semua hasil latihan Bab 13 dalam satu tabel rapi untuk pengecekan cepat rasio KPK/FPB.</p>
  <h4>Poin bahasan</h4><p>Menghimpun semua hasil latihan Bab 13 dalam satu tabel rapi untuk pengecekan cepat rasio KPK/FPB; Susun kolom: Pasangan | FPB | KPK | Cek FPB|KPK; waspadai: Melaporkan hasil KPK lebih kecil dari bilangan terbesar pada pasangan input.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek invarian wajib: KPK / FPB harus selalu berupa bilangan bulat positif (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun kolom: Pasangan | FPB | KPK | Cek FPB|KPK.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: (24, 36, 60) | 12 | 360 | 360/12 = 30 ∈ ℤ. Latihan: Tambahkan baris hasil Anda untuk (18, 30, 42).</p>
  <h4>Batas Cakupan</h4><p>Berupa format rekapitulasi sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum soal cerita kontekstual Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil KPK lebih kecil dari bilangan terbesar pada pasangan input.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita pembagian barang rata</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah kontekstual pembagian barang dan penjadwalan periodik menjadi model FPB atau KPK.</p>

  <details>
  <summary><h3>A. Membaca masalah dan mengidentifikasi besaran bulat</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Membaca masalah dan mengidentifikasi besaran bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencatat seluruh jumlah barang, satuan, serta kendala &#x27;sama banyak&#x27; atau &#x27;tanpa sisa&#x27;.</p>
  <h4>Poin bahasan</h4><p>Mencatat seluruh jumlah barang, satuan, serta kendala &#x27;sama banyak&#x27; atau &#x27;tanpa sisa&#x27;; Tulis daftar diketahui dan ditanyakan sebelum memilih rumus; waspadai: Langsung menjumlahkan 48 + 72 = 120 tanpa membaca tujuan soal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemodelan soal cerita teori bilangan memetakan kata kunci batas maksimal atau pertemuan ulang ke relasi keterbagian (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis daftar diketahui dan ditanyakan sebelum memilih rumus.</p>
  <h4>Contoh &amp; latihan</h4><p>Masalah: 48 buku tulis dan 72 pensil akan dimasukkan ke paket hadiah identik terbanyak tanpa sisa. Besaran diketahui: 48 dan 72; ditanyakan: jumlah paket maksimal. Latihan: Identifikasi data diketahui dari soal pembagian 60 jeruk dan 90 apel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada soal cerita bilangan bulat dasar.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 5–6 ke aplikasi sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjumlahkan 48 + 72 = 120 tanpa membaca tujuan soal.</p>
  </details>

  <details>
  <summary><h3>B. Memilih FPB atau KPK secara tepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Memilih FPB atau KPK secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan soal membagi kumpulan menjadi paket (FPB) vs menyamakan siklus kejadian (KPK).</p>
  <h4>Poin bahasan</h4><p>Membedakan soal membagi kumpulan menjadi paket (FPB) vs menyamakan siklus kejadian (KPK); Uji logika: &#x27;Mungkinkah paket lebih banyak dari jumlah barang?&#x27; Jika tidak, pilih FPB; waspadai: Tertukar memakai KPK untuk soal membagi paket hadiah.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila jawaban lebih kecil dari data awal (pembagian), gunakan FPB; bila lebih besar (kelipatan ulang), gunakan KPK (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji logika: &#x27;Mungkinkah paket lebih banyak dari jumlah barang?&#x27; Jika tidak, pilih FPB.</p>
  <h4>Contoh &amp; latihan</h4><p>48 buku dan 72 pensil → jumlah paket ≤ 48, jadi pakai FPB(48, 72). Dua bus berangkat tiap 12 menit dan 18 menit → bertemu kembali ≥ 18 menit, jadi pakai KPK(12, 18). Latihan: Tentukan FPB atau KPK untuk soal memotong dua pita menjadi potongan sama panjang terpanjang.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada soal satu tahap.</p>
  <h4>Keterkaitan</h4><p>Menguatkan tabel perbandingan Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai KPK untuk soal membagi paket hadiah.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung isi tiap paket atau titik temu</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Menghitung isi tiap paket atau titik temu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan perhitungan dan menjawab pertanyaan turunan (isi per paket).</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan perhitungan dan menjawab pertanyaan turunan (isi per paket); Jangan berhenti di angka d; waspadai: Menjawab 24 buku dan 24 pensil karena salah menafsirkan arti FPB.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak paket maksimal adalah d = FPB(a, b), sedangkan isi tiap paket adalah a/d dan b/d (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan berhenti di angka d; cek apakah soal menanyakan jumlah paket atau jumlah barang per paket.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari FPB(48, 72) = 24 paket, maka tiap paket berisi 48/24 = 2 buku dan 72/24 = 3 pensil. Latihan: Untuk 60 jeruk dan 90 apel, tentukan banyak kantong maksimal serta isi jeruk dan apel per kantong.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian membaca kalimat tanya terakhir.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat koprima a/d dan b/d Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Menjawab 24 buku dan 24 pensil karena salah menafsirkan arti FPB.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan dalam kalimat kontekstual lengkap</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Menyimpulkan dalam kalimat kontekstual lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan kembali hasil numerik ke satuan benda atau satuan waktu asli.</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan kembali hasil numerik ke satuan benda atau satuan waktu asli; Kalikan balik: (banyak paket) × (isi tiap paket) harus persis kembali ke jumlah barang awal; waspadai: Menulis angka &#x27;24&#x27; saja tanpa satuan &#x27;paket&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi konteks memastikan jawaban masuk akal secara fisik dan bebas sisa (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan balik: (banyak paket) × (isi tiap paket) harus persis kembali ke jumlah barang awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek balik: 24 × 2 = 48 buku dan 24 × 3 = 72 pensil (sisa 0). Jadi maksimal 24 paket dapat dibagikan. Latihan: Lakukan cek balik untuk kasus dua lampu berkedip setiap 15 detik dan 20 detik.</p>
  <h4>Batas Cakupan</h4><p>Menekankan kejelasan satuan jawaban akhir.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal penulisan laporan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menulis angka &#x27;24&#x27; saja tanpa satuan &#x27;paket&#x27;.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa alternatif variasi tiga jenis barang</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa alternatif variasi tiga jenis barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas soal cerita pembagian barang menjadi tiga jenis memakai FPB(a, b, c).</p>
  <h4>Poin bahasan</h4><p>Memperluas soal cerita pembagian barang menjadi tiga jenis memakai FPB(a, b, c); Hitung FPB dua barang pertama lalu gabungkan dengan barang ketiga; waspadai: Melakukan penjumlahan 48 + 72 + 36 lalu membagi 3.</p>
  <h4>Definisi &amp; notasi</h4><p>FPB(a, b, c) menghasilkan jumlah paket maksimal bagi tiga jenis barang berbeda tanpa sisa (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung FPB dua barang pertama lalu gabungkan dengan barang ketiga.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan tambahan 36 penghapus pada 48 buku dan 72 pensil: FPB(48, 72, 36) = FPB(24, 36) = 12 paket, berisi 4 buku, 6 pensil, dan 3 penghapus. Latihan: Tentukan banyak paket maksimal untuk 30, 45, dan 75 barang.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup tiga jenis barang.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum taksiran cepat Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melakukan penjumlahan 48 + 72 + 36 lalu membagi 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir hasil bagi dan sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih estimasi cepat hasil bagi dan pemeriksaan kewajaran sebelum menjalankan perhitungan panjang.</p>

  <details>
  <summary><h3>A. Menaksir hasil bagi memakai kelipatan mudah (benchmark)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Menaksir hasil bagi memakai kelipatan mudah (benchmark).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurung bilangan a di antara dua kelipatan mudah dari pembagi b (seperti ×10, ×20, ×50).</p>
  <h4>Poin bahasan</h4><p>Mengurung bilangan a di antara dua kelipatan mudah dari pembagi b (seperti ×10, ×20, ×50); Gunakan patokan 10b, 20b, 50b untuk mempersempit ruang tebakan q dengan cepat; waspadai: Menaksir terlalu jauh tanpa mengecek ulang selisih a − b·q.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika b·q₁ ≤ a kurang dari b·q₂, maka hasil bagi sejati terletak di [q₁, q₂ − 1] (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan patokan 10b, 20b, 50b untuk mempersempit ruang tebakan q dengan cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 487 ÷ 17: 17·20 = 340 dan 17·30 = 510, sehingga q pasti sedikit di bawah 30 (tepatnya 17·28 = 476, sisa 11). Latihan: Taksir lalu hitung eksak 623 ÷ 19.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada perhitungan mental cepat.</p>
  <h4>Keterkaitan</h4><p>Membantu mempercepat langkah algoritma pembagian Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menaksir terlalu jauh tanpa mengecek ulang selisih a − b·q.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran besar sisa r</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memeriksa kewajaran besar sisa r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap kekeliruan seketika bila r negatif atau lebih besar sama dengan b.</p>
  <h4>Poin bahasan</h4><p>Menangkap kekeliruan seketika bila r negatif atau lebih besar sama dengan b; Jika selisih a − b·q masih ≥ b, naikkan q sebesar ⌊(a − b·q)/b⌋; waspadai: Membiarkan sisa besar tanpa mengoreksi hasil bagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang sah sisa adalah tepat [0, b − 1] tanpa pengecualian (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika selisih a − b·q masih ≥ b, naikkan q sebesar ⌊(a − b·q)/b⌋.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika taksiran 487 ÷ 17 memberi q = 25, sisa = 487 − 425 = 62 (masih memuat tiga buah 17!), sehingga q dikoreksi menjadi 28 dan sisa 11. Latihan: Perbaiki taksiran q = 10 untuk 312 ÷ 24.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagi positif b.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian saat membagi bilangan 3–4 digit.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sisa besar tanpa mengoreksi hasil bagi.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir kelipatan b untuk bilangan negatif</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menaksir kelipatan b untuk bilangan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurung −a di antara dua kelipatan negatif berurutan dari b.</p>
  <h4>Poin bahasan</h4><p>Mengurung −a di antara dua kelipatan negatif berurutan dari b; Cek bahwa b·q ≤ a kurang dari b·(q + 1); waspadai: Menganggap −180 lebih kecil dari −185 karena terbalik membaca nilai mutlak.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a negatif, pilih q negatif yang membawa b·q tepat di sebelah kiri (lebih kecil atau sama dengan) a (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bahwa b·q ≤ a kurang dari b·(q + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk −185 ÷ 12: 12·(−15) = −180 (masih lebih besar dari −185), sehingga pilih 12·(−16) = −192 → q = −16, r = −185 − (−192) = 7. Latihan: Taksir lalu hitung eksak −250 ÷ 13.</p>
  <h4>Batas Cakupan</h4><p>Khusus pembagian bilangan negatif oleh positif.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi garis bilangan dari Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap −180 lebih kecil dari −185 karena terbalik membaca nilai mutlak.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat kesalahan taksiran dan koreksinya</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Mencatat kesalahan taksiran dan koreksinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan tebakan awal dengan nilai eksak untuk menajamkan kepekaan numerik.</p>
  <h4>Poin bahasan</h4><p>Membandingkan tebakan awal dengan nilai eksak untuk menajamkan kepekaan numerik; Tulis pasangan (taksiran awal, nilai eksak, selisih) pada setiap latihan; waspadai: Langsung menekan kalkulator tanpa melatih tebakan mental terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Evaluasi selisih |q_eksak − q_taksir| melatih estimasi yang semakin presisi (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan (taksiran awal, nilai eksak, selisih) pada setiap latihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari contoh 487 ÷ 17, taksiran awal 29 meleset −1 dari nilai eksak 28. Latihan: Lakukan estimasi cepat sebelum menghitung 790 ÷ 23.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada refleksi keterampilan hitung.</p>
  <h4>Keterkaitan</h4><p>Mendukung ketangkasan di Bab 13 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Langsung menekan kalkulator tanpa melatih tebakan mental terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pembagian cepat dengan pembagi 10, 100, dan 25</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Latihan pembagian cepat dengan pembagi 10, 100, dan 25.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan nilai tempat desimal dan faktor 4×25 = 100 untuk menghitung q dan r seketika.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan nilai tempat desimal dan faktor 4×25 = 100 untuk menghitung q dan r seketika; Untuk pembagi 25, bagi dua digit terakhir oleh 25 untuk menemukan sisa r secara instan; waspadai: Menerapkan trik dua digit terakhir ini pada pembagi yang tidak membagi 100 seperti 24.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua digit terakhir suatu bilangan positif langsung menjadi sisa bagi oleh 100 (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembagi 25, bagi dua digit terakhir oleh 25 untuk menemukan sisa r secara instan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3.482 ÷ 25: 3.482 = 3.400 + 82; karena 100 | 3.400 dan 82 = 25·3 + 7, maka sisanya pasti r = 7 dan q = 34·4 + 3 = 139. Latihan: Hitung cepat q dan r dari 1.268 ÷ 25.</p>
  <h4>Batas Cakupan</h4><p>Khusus pembagi kelipatan 2 dan 5 yang membagi pangkat 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum merangkum tabel sifat di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan trik dua digit terakhir ini pada pembagi yang tidak membagi 100 seperti 24.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tabel sifat keterbagian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun satu tabel referensi lengkap yang merangkum seluruh sifat keterbagian, algoritma pembagian, FPB, dan KPK dalam Buku 01.</p>

  <details>
  <summary><h3>A. Merumuskan kolom nama dan klasifikasi sifat</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Merumuskan kolom nama dan klasifikasi sifat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan sifat ke dalam empat kelompok: dasar keterbagian, urutan/tanda, FPB–KPK, dan pembagian bersisa.</p>
  <h4>Poin bahasan</h4><p>Mengelompokkan sifat ke dalam empat kelompok: dasar keterbagian, urutan/tanda, FPB–KPK, dan pembagian bersisa; Gunakan label singkat dan konsisten pada kolom pertama tabel; waspadai: Mencampuradukkan definisi dasar dengan teorema akibat tanpa pembedaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengelompokan tematik mempermudah pemilihan teorema yang tepat saat menulis bukti baru (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan label singkat dan konsisten pada kolom pertama tabel.</p>
  <h4>Contoh &amp; latihan</h4><p>Kelompok contoh: [Dasar] Kelinieran, [Urutan] Batas |a| ≤ |b|, [FPB] Identitas Bézout, [KPK] Hubungan FPB·KPK. Latihan: Tambahkan 2 nama sifat dari Bab 10 ke dalam kelompok yang sesuai.</p>
  <h4>Batas Cakupan</h4><p>Berupa skema ringkasan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 1 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan definisi dasar dengan teorema akibat tanpa pembedaan.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan kolom pernyataan formal dan syarat berlaku</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Menuliskan kolom pernyataan formal dan syarat berlaku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap sifat mencantumkan syarat mutlak seperti a ≠ 0 atau FPB(a, b) = 1.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap sifat mencantumkan syarat mutlak seperti a ≠ 0 atau FPB(a, b) = 1; Tulis dalam pola &#x27;Jika [syarat lengkap], maka [kesimpulan]&#x27;; waspadai: Menghilangkan syarat koprima pada aturan pembatalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pernyataan matematika kehilangan kebenarannya jika syarat domainnya dihilangkan (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis dalam pola &#x27;Jika [syarat lengkap], maka [kesimpulan]&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;Jika a | b·c dan FPB(a, b) = 1, maka a | c (a, b, c ∈ ℤ, a ≠ 0).&#x27; Latihan: Lengkapi syarat berlaku untuk pernyataan &#x27;KPK(a, b) = |a·b| / FPB(a, b)&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan kalimat matematis.</p>
  <h4>Keterkaitan</h4><p>Mencegah cacat pembuktian yang disorot Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan syarat koprima pada aturan pembatalan.</p>
  </details>

  <details>
  <summary><h3>C. Mengisi kolom contoh numerik verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Mengisi kolom contoh numerik verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberikan satu contoh angka kecil yang lolos cek untuk tiap baris tabel.</p>
  <h4>Poin bahasan</h4><p>Memberikan satu contoh angka kecil yang lolos cek untuk tiap baris tabel; Pilih bilangan kecil dua digit agar hasil perkalian mudah dicek di kepala; waspadai: Mengisi contoh yang sebenarnya tidak memenuhi hipotesis baris tersebut.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh konkret mendampingi pernyataan abstrak sehingga mudah diingat dan diuji (Silverman, 2012, Bab 5).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih bilangan kecil dua digit agar hasil perkalian mudah dicek di kepala.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris Kelinieran: &#x27;3 | 12 dan 3 | 21 ⇒ 3 | (2·12 + 5·21) = 129&#x27;. Latihan: Buat contoh numerik kecil untuk sifat FPB(a, b) = FPB(a, b + ka).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterbacaan tabel.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan cepat saat mengerjakan Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Mengisi contoh yang sebenarnya tidak memenuhi hipotesis baris tersebut.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa konsistensi tabel dan membuang duplikat</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Memeriksa konsistensi tabel dan membuang duplikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada sifat identik yang tertulis dua kali dengan simbol berbeda.</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada sifat identik yang tertulis dua kali dengan simbol berbeda; Periksa apakah setiap baris memberikan informasi logis baru dibanding baris sebelumnya; waspadai: Menumpuk 25 baris sifat yang sebagian besar hanya variasi sepele dari 5 sifat utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel ringkasan yang bersih tidak mengulang pernyataan yang sekadar ganti nama huruf dari a, b ke m, n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap baris memberikan informasi logis baru dibanding baris sebelumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Gabungkan pernyataan &#x27;a | b ⇒ a | −b&#x27; dan &#x27;a | b ⇒ −a | b&#x27; menjadi satu baris kesetaraan tanda. Latihan: Tinjau apakah sifat &#x27;a | b ⇒ a | b·c&#x27; sudah tercakup sebagai kasus khusus kelinieran.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kerapian struktur rujukan.</p>
  <h4>Keterkaitan</h4><p>Menjaga tabel tetap ringkas dan padat.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk 25 baris sifat yang sebagian besar hanya variasi sepele dari 5 sifat utama.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari sifat dari pernyataan bukti</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan mencari sifat dari pernyataan bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kemampuan merujuk nama sifat yang tepat di tiap langkah pembuktian singkat.</p>
  <h4>Poin bahasan</h4><p>Menguji kemampuan merujuk nama sifat yang tepat di tiap langkah pembuktian singkat; Tulis kode sifat tabel di sisi kanan tiap baris pembuktian; waspadai: Melompat dua langkah sekaligus tanpa menuliskan alasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Menyebutkan alasan eksplisit di tiap baris bukti melatih ketelitian deduksi formal (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kode sifat tabel di sisi kanan tiap baris pembuktian.</p>
  <h4>Contoh &amp; latihan</h4><p>Langkah &#x27;dari d | 2n+3 dan d | n+1 didapat d | 1&#x27; dijustifikasi dengan sifat Kelinieran. Latihan: Tentukan sifat mana yang membenarkan &#x27;dari 5 | 25 dan 25 | 100 maka 5 | 100&#x27;.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada latihan membaca bukti.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan siswa menuju pembuktian struktur Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melompat dua langkah sekaligus tanpa menuliskan alasan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kembali kelengkapan tabel terhadap Buku 01</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa kembali kelengkapan tabel terhadap Buku 01.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencocokkan baris tabel terhadap seluruh bab inti (Bab 1–10) agar tidak ada sifat terlewat.</p>
  <h4>Poin bahasan</h4><p>Mencocokkan baris tabel terhadap seluruh bab inti (Bab 1–10) agar tidak ada sifat terlewat; Tandai bab asal setiap baris tabel dan pastikan semua bab terwakili; waspadai: Melupakan identitas Bézout dari tabel sifat utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan silang kurikulum menjamin tabel siap dipakai sebagai kartu belajar akhir buku (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai bab asal setiap baris tabel dan pastikan semua bab terwakili.</p>
  <h4>Contoh &amp; latihan</h4><p>Pastikan minimal ada 1 baris untuk Algoritma Pembagian (Bab 2), Kelinieran (Bab 3), Batas Urutan (Bab 4), Euclidean &amp; Bézout (Bab 5), dan Hubungan KPK–FPB (Bab 6). Latihan: Sebutkan 1 sifat penting dari Bab 9 yang layak masuk catatan tambahan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kelengkapan ringkasan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum tinjauan struktur Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melupakan identitas Bézout dari tabel sifat utama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Keterbagian dan struktur bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan bagaimana sifat keterbagian membagi himpunan bilangan bulat menjadi kelas-kelas terstruktur (genap/ganjil, sisa mod m, dan kelipatan d).</p>

  <details>
  <summary><h3>A. Partisi bilangan bulat berdasarkan sisa pembagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Partisi bilangan bulat berdasarkan sisa pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan seluruh ℤ menjadi m himpunan saling lepas berdasarkan sisa bagi oleh m.</p>
  <h4>Poin bahasan</h4><p>Mengelompokkan seluruh ℤ menjadi m himpunan saling lepas berdasarkan sisa bagi oleh m; Susun baris contoh m = 3: sisa 0 (…,−3,0,3,6), sisa 1 (…,−2,1,4,7), sisa 2 (…,−1,2,5,8); waspadai: Mengira kelas sisa 1 hanya memuat bilangan positif.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap m ∈ ℤ⁺, setiap bilangan bulat masuk tepat ke satu kelas sisa {m·k + r} dengan r ∈ {0, 1, …, m − 1} (Rosen, 2011, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun baris contoh m = 3: sisa 0 (…,−3,0,3,6), sisa 1 (…,−2,1,4,7), sisa 2 (…,−1,2,5,8).</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan −5 berada pada kelas sisa 1 saat dibagi 3 karena −5 = 3·(−2) + 1. Latihan: Tentukan kelas sisa bagi −11 dan 26 ketika dibagi 4.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif menuju kongruensi rumpun 02.</p>
  <h4>Keterkaitan</h4><p>Mengembangkan pola sisa periodik dari Bab 12.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira kelas sisa 1 hanya memuat bilangan positif.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa struktur himpunan kelipatan dℤ</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa struktur himpunan kelipatan dℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa jumlah, selisih, dan kelipatan bulat dari anggota dℤ tetap berada di dalam dℤ.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa jumlah, selisih, dan kelipatan bulat dari anggota dℤ tetap berada di dalam dℤ; Gunakan sifat kelinieran: jika x, y ∈ dℤ maka x ± y ∈ dℤ; waspadai: Mengira hasil kali dua bilangan yang tidak berada di 6ℤ pasti tidak berada di 6ℤ (contoh tandingan: 2·3 = 6 ∈ 6ℤ!).</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan dℤ = {d·k : k ∈ ℤ} tertutup terhadap penjumlahan dan pengurangan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat kelinieran: jika x, y ∈ dℤ maka x ± y ∈ dℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk d = 5: 15 ∈ 5ℤ dan −35 ∈ 5ℤ memberi 15 + (−35) = −20 ∈ 5ℤ. Latihan: Buktikan bahwa himpunan bilangan ganjil tidak tertutup terhadap penjumlahan.</p>
  <h4>Batas Cakupan</h4><p>Disajikan secara konkret tanpa istilah ideal gelanggang lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyambungkan sifat kelinieran Bab 3.A dengan sudut pandang himpunan.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil kali dua bilangan yang tidak berada di 6ℤ pasti tidak berada di 6ℤ (contoh tandingan: 2·3 = 6 ∈ 6ℤ!).</p>
  </details>

  <details>
  <summary><h3>C. Irisan dua himpunan kelipatan aℤ ∩ bℤ = KPK(a, b)ℤ</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Irisan dua himpunan kelipatan aℤ ∩ bℤ = KPK(a, b)ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat makna struktural KPK sebagai generator himpunan kelipatan bersama.</p>
  <h4>Poin bahasan</h4><p>Melihat makna struktural KPK sebagai generator himpunan kelipatan bersama; Gunakan kesamaan aℤ ∩ bℤ = KPK(a, b)ℤ untuk menggambarkan seluruh titik temu periodik; waspadai: Menulis aℤ ∩ bℤ = (a·b)ℤ tanpa memperhitungkan faktor bersama.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat m merupakan anggota sekaligus aℤ dan bℤ jika dan hanya jika KPK(a, b) | m (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kesamaan aℤ ∩ bℤ = KPK(a, b)ℤ untuk menggambarkan seluruh titik temu periodik.</p>
  <h4>Contoh &amp; latihan</h4><p>Irisan kelipatan 6 (6ℤ) dan kelipatan 8 (8ℤ) adalah 24ℤ = {…, −24, 0, 24, 48, …}. Latihan: Tuliskan 4 anggota positif pertama dari 10ℤ ∩ 15ℤ.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi himpunan bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Memberikan sudut pandang baru bagi KPK Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menulis aℤ ∩ bℤ = (a·b)ℤ tanpa memperhitungkan faktor bersama.</p>
  </details>

  <details>
  <summary><h3>D. Kombinasi linear aℤ + bℤ = FPB(a, b)ℤ</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Kombinasi linear aℤ + bℤ = FPB(a, b)ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan identitas Bézout sebagai bilangan positif terkecil yang dapat dibentuk dari a·x + b·y.</p>
  <h4>Poin bahasan</h4><p>Menafsirkan identitas Bézout sebagai bilangan positif terkecil yang dapat dibentuk dari a·x + b·y; Cek apakah target c habis dibagi FPB(a, b) untuk tahu apakah a·x + b·y = c punya solusi bulat; waspadai: Mencoba mencari solusi bulat persamaan 14x + 21y = 50 tanpa mengecek FPB(14, 21) = 7.</p>
  <h4>Definisi &amp; notasi</h4><p>Himpunan semua kombinasi linear {a·x + b·y : x, y ∈ ℤ} tepat sama dengan himpunan semua kelipatan FPB(a, b) (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah target c habis dibagi FPB(a, b) untuk tahu apakah a·x + b·y = c punya solusi bulat.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari a = 12, b = 18 (FPB = 6), nilai 30 dapat dibentuk (12·1 + 18·1 = 30), sedangkan 25 mustahil dibentuk karena 6 ∤ 25. Latihan: Tentukan apakah persamaan 14x + 21y = 49 dan 14x + 21y = 50 punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Pengantar langsung bagi persamaan Diophantine linear.</p>
  <h4>Keterkaitan</h4><p>Menyatukan identitas Bézout Bab 5.C ke dalam bahasa himpunan.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari solusi bulat persamaan 14x + 21y = 50 tanpa mengecek FPB(14, 21) = 7.</p>
  </details>

  <details>
  <summary><h3>E. Menjaga konsistensi notasi sebelum kajian kasus akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Menjaga konsistensi notasi sebelum kajian kasus akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kembali pemahaman FPB, KPK, dan sifat kelas sisa untuk persiapan Bab 18.</p>
  <h4>Poin bahasan</h4><p>Memeriksa kembali pemahaman FPB, KPK, dan sifat kelas sisa untuk persiapan Bab 18; Gunakan tes cepat 2 pertanyaan: apakah nilai c kelipatan KPK? Apakah c kelipatan FPB?; waspadai: Tertukar antara generator irisan (KPK) dan generator kombinasi linear (FPB).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua identitas besar Bab 17 (aℤ ∩ bℤ = KPK·ℤ dan aℤ + bℤ = FPB·ℤ) merangkum dualitas FPB–KPK (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tes cepat 2 pertanyaan: apakah nilai c kelipatan KPK? Apakah c kelipatan FPB?</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pasangan (6, 10): semua kelipatan bersama adalah kelipatan 30 (KPK), sedangkan semua kombinasi linear adalah kelipatan 2 (FPB). Latihan: Tentukan generator himpunan irisan dan kombinasi linear untuk pasangan (9, 12).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rangkuman struktural tingkat pengantar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum kajian kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara generator irisan (KPK) dan generator kombinasi linear (FPB).</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagian jadwal dua kegiatan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alur kerja Buku 01—membaca data, menghitung KPK, memeriksa ulang, dan melapor—pada kasus nyata penjadwalan dua kegiatan periodik.</p>

  <details>
  <summary><h3>A. Membaca data jadwal dan menyamakan satuan waktu</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data jadwal dan menyamakan satuan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah periode dua kegiatan menjadi bilangan bulat dalam satuan hari yang seragam.</p>
  <h4>Poin bahasan</h4><p>Mengubah periode dua kegiatan menjadi bilangan bulat dalam satuan hari yang seragam; Catat hari mulai bersama (hari ke-0), periode kegiatan A, periode kegiatan B, dan batas horizon pengamatan; waspadai: Langsung menghitung KPK(2, 10) tanpa mengubah &#x27;2 minggu&#x27; menjadi 14 hari.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhitungan KPK hanya sah jika kedua periode dinyatakan dalam satuan waktu yang sama (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hari mulai bersama (hari ke-0), periode kegiatan A, periode kegiatan B, dan batas horizon pengamatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kegiatan A berlangsung setiap 12 hari dan kegiatan B setiap 18 hari; keduanya pertama kali berjalan bersama pada tanggal 1 Maret (hari ke-0). Latihan: Jika kegiatan C berjalan setiap 2 minggu dan D setiap 10 hari, samakan keduanya ke satuan hari.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif bilangan bulat.</p>
  <h4>Keterkaitan</h4><p>Menerapkan keterampilan membaca masalah Bab 14.A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menghitung KPK(2, 10) tanpa mengubah &#x27;2 minggu&#x27; menjadi 14 hari.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung titik temu berikutnya dan seluruh jadwal dalam 1 tahun</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Menghitung titik temu berikutnya dan seluruh jadwal dalam 1 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan KPK(12, 18) memakai FPB lalu mendaftar kelipatannya dalam rentang 180 hari.</p>
  <h4>Poin bahasan</h4><p>Menentukan KPK(12, 18) memakai FPB lalu mendaftar kelipatannya dalam rentang 180 hari; Hitung titik temu ke-k memakai hari ke-(k·36) untuk k = 1, 2, 3, …; waspadai: Menghitung 12·18 = 216 hari sebagai pertemuan pertama sehingga melewatkan 5 pertemuan sebelumnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan FPB(12, 18) = 6, maka KPK(12, 18) = (12/6)·18 = 36 hari (Burton, 2011, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik temu ke-k memakai hari ke-(k·36) untuk k = 1, 2, 3, …</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam horizon 180 hari sesudah hari ke-0, kedua kegiatan bertemu bersama pada hari ke-36, 72, 108, 144, dan 180 (total 5 kali pertemuan lanjutan). Latihan: Hitung berapa kali kegiatan berperiode 15 hari dan 20 hari bertemu bersama dalam 240 hari.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jadwal berjalan tepat periodik tanpa libur.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 6.B dan Bab 13.A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 12·18 = 216 hari sebagai pertemuan pertama sehingga melewatkan 5 pertemuan sebelumnya.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan implikasi bentrok jadwal dan solusi geser</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan implikasi bentrok jadwal dan solusi geser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi apakah menggeser hari mulai salah satu kegiatan menghilangkan bentrok permanen.</p>
  <h4>Poin bahasan</h4><p>Mengevaluasi apakah menggeser hari mulai salah satu kegiatan menghilangkan bentrok permanen; Periksa syarat FPB(a, b) ∤ s dari identitas himpunan Bab 17.D; waspadai: Mengira menggeser jadwal 6 hari akan menghilangkan bentrok (padahal 6 | 6 sehingga bentrok tetap terulang).</p>
  <h4>Definisi &amp; notasi</h4><p>Bila kegiatan B digeser mulai hari ke-s (dengan FPB(12, 18) = 6), bentrok hilang selamanya tepat saat 6 ∤ s (Silverman, 2012, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa syarat FPB(a, b) ∤ s dari identitas himpunan Bab 17.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kegiatan B dimulai hari ke-1 (s = 1), persamaan 12x − 18y = 1 tidak punya solusi bulat karena FPB(12, 18) = 6 tidak membagi 1 — artinya kedua kegiatan tidak akan pernah bentrok lagi! Latihan: Uji apakah menggeser B ke hari ke-3 atau ke hari ke-6 dapat menghilangkan bentrok.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup dua kegiatan periodik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil kajian kasus dengan identitas Bézout Bab 17.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira menggeser jadwal 6 hari akan menghilangkan bentrok (padahal 6 | 6 sehingga bentrok tetap terulang).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas jadwal gabungan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan ringkas jadwal gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas hasil perhitungan titik temu dan rekomendasi geser jadwal dalam ringkasan terstruktur.</p>
  <h4>Poin bahasan</h4><p>Mengemas hasil perhitungan titik temu dan rekomendasi geser jadwal dalam ringkasan terstruktur; Susun 4 butir: data periode, siklus temu KPK, daftar 5 tanggal temu, dan opsi penghindaran bentrok; waspadai: Hanya menulis angka &#x27;36&#x27; tanpa menjelaskan artinya bagi pengelola kegiatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan penutup menyajikan data awal, perhitungan terverifikasi, tabel tanggal temu, dan rekomendasi bebas istilah rumit (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 4 butir: data periode, siklus temu KPK, daftar 5 tanggal temu, dan opsi penghindaran bentrok.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: &#x27;Dengan siklus 12 hari dan 18 hari, pertemuan bersama berulang tiap 36 hari (hari ke-36, 72, 108, 144, 180). Menggeser salah satu jadwal 1 hari menghapus bentrok selamanya.&#x27; Latihan: Tulis ringkasan serupa untuk jadwal 8 hari dan 14 hari.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keterbacaan laporan praktis.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin cek balik dan pelaporan jelas.</p>
  <h4>Kesalahan umum</h4><p>Hanya menulis angka &#x27;36&#x27; tanpa menjelaskan artinya bagi pengelola kegiatan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 02</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi akhir dan jembatan ke Buku 02.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan cek silang akhir Buku 01 serta mengarahkan kelanjutan belajar ke Buku 02.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan cek silang akhir Buku 01 serta mengarahkan kelanjutan belajar ke Buku 02; Pastikan 3 cek lolos: (1) 12 | 36 dan 18 | 36, (2) FPB(36/12, 36/18) = FPB(3, 2) = 1, (3) 6 ∤ 1; waspadai: Langsung mempelajari Teorema Dasar Aritmatika tanpa menguasai sifat pembatalan koprima dan Bézout.</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh sifat keterbagian, algoritma pembagian, FPB, dan KPK Buku 01 menjadi prasyarat pembuktian keprimaan dan faktorisasi unik (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan 3 cek lolos: (1) 12 | 36 dan 18 | 36, (2) FPB(36/12, 36/18) = FPB(3, 2) = 1, (3) 6 ∤ 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga cek terverifikasi tepat. Kajian bilangan bulat Buku 01 selesai dan dilanjutkan ke Buku 02 (Keprimaan dan Teorema Dasar Aritmatika). Latihan: Rangkum 3 teorema dari Buku 01 yang paling penting sebelum mempelajari Lemma Euclid.</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 01; faktorisasi prima penuh dan Teorema Dasar Aritmatika dibahas di Buku 02.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 01 (Bilangan Bulat: Algoritma Pembagian dan Sifat Keterbagian) dan membuka jalan ke Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempelajari Teorema Dasar Aritmatika tanpa menguasai sifat pembatalan koprima dan Bézout.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Ed. 7). McGraw-Hill.</li>
<li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Ed. 6). Oxford University Press.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Ed. 5). Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Ed. 6). Addison-Wesley. https://openlibrary.org/books/OL26384760M/Elementary_number_theory_and_its_applications_-_6._ed.</li>
<li>Silverman, J. H. (2012). <em>A Friendly Introduction to Number Theory</em> (Ed. 4). Pearson.</li>
</ul>
