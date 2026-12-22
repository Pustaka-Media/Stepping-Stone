<h1>Bilangan Gauss dan Gelanggang Z[i]</h1>

<h2>Daftar Bab Buku 29</h2>

<p><strong>Batas Cakupan:</strong> bilangan Gauss, gelanggang Z[i], keunikan faktorisasinya, serta penerapan pada jumlah dua kuadrat; bilangan kuadrat ganjilnya menjadi milik Buku 31, teori gelanggang bilangan umumnya menjadi milik Buku 30, faktorisasi elemen bilangan bulatnya menjadi milik Buku 02.</p>

<details>
<summary><h2>Bab 1: Gagasan bilangan Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan bilangan bulat kompleks berbentuk a + bi dengan a, b ∈ ℤ beserta letaknya sebagai titik kisi di bidang kompleks.</p>

  <details>
  <summary><h3>A. Bilangan berbentuk a + bi dengan a, b ∈ ℤ</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Bilangan berbentuk a + bi dengan a, b ∈ ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan himpunan bilangan Gauss ℤ[i] = {a + bi : a, b ∈ ℤ, i² = −1}.</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan himpunan bilangan Gauss ℤ[i] = {a + bi : a, b ∈ ℤ, i² = −1}; Tandai bagian real Re(z) = a dan bagian imajiner Im(z) = b; waspadai: Mengira 3 + 0i bukan bilangan Gauss (faktanya ℤ ⊂ ℤ[i]!).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Gauss merupakan perluasan alami bilangan bulat biasa ℤ ke bidang kompleks sebagai titik kisi berkoordinat bulat (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai bagian real Re(z) = a dan bagian imajiner Im(z) = b.</p>
  <h4>Contoh &amp; latihan</h4><p>3 + 2i, −4 + i, 5 (= 5 + 0i), dan −7i (= 0 − 7i) semuanya anggota ℤ[i]; sebaliknya 1/2 + i bukan anggota ℤ[i]. Latihan: Tentukan mana yang termasuk ℤ[i] di antara 2 − 3i, 0, 1,5 + i, dan √2·i.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ℤ[i]; gelanggang bilangan aljabar umum menjadi milik Buku 30.</p>
  <h4>Keterkaitan</h4><p>Membuka kajian bilangan kuadrat kompleks sesudah Buku 27–28.</p>
  <h4>Kesalahan umum</h4><p>Mengira 3 + 0i bukan bilangan Gauss (faktanya ℤ ⊂ ℤ[i]!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus visualisasi kisi di bidang Gauss</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Contoh kasus visualisasi kisi di bidang Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bilangan Gauss sebagai pasangan titik (a, b) pada sistem koordinat Kartesius.</p>
  <h4>Poin bahasan</h4><p>Memetakan bilangan Gauss sebagai pasangan titik (a, b) pada sistem koordinat Kartesius; Gambarkan a pada sumbu mendatar (real) dan b pada sumbu tegak (imajiner); waspadai: Tertukar menempatkan bagian imajiner di sumbu mendatar.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak titik a + bi dari titik asal (0, 0) tepat sama dengan √(a² + b²) = √N(a + bi) (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan a pada sumbu mendatar (real) dan b pada sumbu tegak (imajiner).</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan 3 + 4i terletak di titik (3, 4) dengan jarak 5 dari titik asal; konjugatnya 3 − 4i adalah cerminannya terhadap sumbu real di (3, −4). Latihan: Plot dan tentukan jarak dari (0, 0) untuk −1 + 2i dan 2 − 2i.</p>
  <h4>Batas Cakupan</h4><p>Visualisasi dasar untuk memahami sisa pembagian Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menguatkan intuisi geometri pada algoritma pembagian Gauss.</p>
  <h4>Kesalahan umum</h4><p>Tertukar menempatkan bagian imajiner di sumbu mendatar.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil kesamaan dan konjugat z̅ = a − bi</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Memeriksa hasil kesamaan dan konjugat z̅ = a − bi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kapan dua bilangan Gauss sama dan mendefinisikan konjugat kompleksnya.</p>
  <h4>Poin bahasan</h4><p>Menentukan kapan dua bilangan Gauss sama dan mendefinisikan konjugat kompleksnya; Gunakan sifat z + z̅ = 2a ∈ ℤ dan z·z̅ = a² + b² ∈ ℤ≥0; waspadai: Mengubah tanda bagian real sekaligus imajiner saat mencari konjugat (itu −z̅, bukan z̅!).</p>
  <h4>Definisi &amp; notasi</h4><p>a + bi = c + di jika dan hanya jika a = c dan b = d; konjugat dari z = a + bi adalah z̅ = a − bi (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat z + z̅ = 2a ∈ ℤ dan z·z̅ = a² + b² ∈ ℤ≥0.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika (x + 2i) = (5 − yi), maka x = 5 dan y = −2. Konjugat dari 4 − 3i adalah 4 + 3i, dengan hasil kali (4−3i)(4+3i) = 16 + 9 = 25. Latihan: Tentukan konjugat dan hasil kali z·z̅ untuk z = −2 + 5i.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sifat aljabar dasar konjugat.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung definisi norma Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengubah tanda bagian real sekaligus imajiner saat mencari konjugat (itu −z̅, bukan z̅!).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan sifat ketertutupan ℤ[i] sebagai gelanggang</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan sifat ketertutupan ℤ[i] sebagai gelanggang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jumlah, selisih, dan hasil kali dua anggota ℤ[i] tetap berupa anggota ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Memastikan jumlah, selisih, dan hasil kali dua anggota ℤ[i] tetap berupa anggota ℤ[i]; Cek bahwa i² = −1 selalu mengembalikan suku ber-i² menjadi bilangan bulat biasa; waspadai: Menyangka ℤ[i] tertutup terhadap pembagian (itu sifat lapangan ℚ[i], bukan gelanggang ℤ[i]).</p>
  <h4>Definisi &amp; notasi</h4><p>ℤ[i] membentuk gelanggang komutatif dengan identitas 1 dan tanpa pembagi nol (domain integral) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek bahwa i² = −1 selalu mengembalikan suku ber-i² menjadi bilangan bulat biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>(2 + 3i) + (1 − 5i) = 3 − 2i ∈ ℤ[i] dan (2 + 3i)(1 − 5i) = 17 − 7i ∈ ℤ[i]. Latihan: Jelaskan mengapa hasil bagi dua bilangan Gauss belum tentu berada di ℤ[i] (uji (1 + i)/2).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan elementer tanpa bahasa teori modul lanjut.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan definisi operasi penuh di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyangka ℤ[i] tertutup terhadap pembagian (itu sifat lapangan ℚ[i], bukan gelanggang ℤ[i]).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung norma awal N(a + bi) = a² + b²</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan menghitung norma awal N(a + bi) = a² + b².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai bilangan bulat tak negatif N(z) = a² + b² dari berbagai bilangan Gauss.</p>
  <h4>Poin bahasan</h4><p>Menghitung nilai bilangan bulat tak negatif N(z) = a² + b² dari berbagai bilangan Gauss; Kuadratkan masing-masing a dan b lalu jumlahkan (tanpa menyertakan i!); waspadai: Menulis N(3 + 2i) = 9 − 4 = 5 (salah memasukkan i² = −1 ke dalam norma).</p>
  <h4>Definisi &amp; notasi</h4><p>Norma didefinisikan sebagai N(a + bi) = (a + bi)(a − bi) = a² + b² (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kuadratkan masing-masing a dan b lalu jumlahkan (tanpa menyertakan i!).</p>
  <h4>Contoh &amp; latihan</h4><p>N(3 + 2i) = 9 + 4 = 13; N(1 − i) = 1 + 1 = 2; N(5) = 25; N(0) = 0. Latihan: Hitung norma dari 4 + i, −3 + 3i, dan 2 − 5i.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan dasar yang dipakai di seluruh buku.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung ke sifat hasil kali norma di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menulis N(3 + 2i) = 9 − 4 = 5 (salah memasukkan i² = −1 ke dalam norma).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kaitan awal faktorisasi bilangan bulat dengan ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa kaitan awal faktorisasi bilangan bulat dengan ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa sebagian bilangan prima biasa (seperti 2 dan 5) tidak lagi tak teruraikan di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa sebagian bilangan prima biasa (seperti 2 dan 5) tidak lagi tak teruraikan di ℤ[i]; Uji balik hasil kali (a + bi)(a − bi) = a² + b² untuk melihat bilangan bulat terpecah; waspadai: Menganggap setiap bilangan prima di ℤ otomatis tetap prima di ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan 2 = (1 + i)(1 − i) dan 5 = (2 + i)(2 − i) memperlihatkan pemecahan prima biasa menjadi faktor Gauss (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji balik hasil kali (a + bi)(a − bi) = a² + b² untuk melihat bilangan bulat terpecah.</p>
  <h4>Contoh &amp; latihan</h4><p>Prima 13 = (3 + 2i)(3 − 2i) terpecah di ℤ[i], sedangkan 3 dan 7 tetap tak teruraikan! Latihan: Tunjukkan bahwa 17 dan 29 juga dapat dipecah sebagai hasil kali dua bilangan Gauss konjugat.</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif menuju klasifikasi prima Gauss Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan membangkitkan minat sebelum Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap bilangan prima di ℤ otomatis tetap prima di ℤ[i].</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Operasi pada bilangan Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan operasi penjumlahan, pengurangan, perkalian, dan penyederhanaan pangkat satuan imajiner i di dalam ℤ[i].</p>

  <details>
  <summary><h3>A. Penjumlahan dan pengurangan komponen demi komponen</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Penjumlahan dan pengurangan komponen demi komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung (a + bi) ± (c + di) = (a ± c) + (b ± d)i secara teliti.</p>
  <h4>Poin bahasan</h4><p>Menghitung (a + bi) ± (c + di) = (a ± c) + (b ± d)i secara teliti; Kelompokkan bagian real bersama real, dan bagian imajiner bersama imajiner; waspadai: Salah tanda saat mendistribusikan minus ke suku −(−2 + 7i).</p>
  <h4>Definisi &amp; notasi</h4><p>Penjumlahan dan pengurangan di ℤ[i] bersifat komutatif dan asosiatif dengan elemen nol 0 + 0i (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan bagian real bersama real, dan bagian imajiner bersama imajiner.</p>
  <h4>Contoh &amp; latihan</h4><p>(5 − 3i) + (−2 + 7i) = 3 + 4i; (5 − 3i) − (−2 + 7i) = 7 − 10i. Latihan: Hitung (4 + 6i) − (9 − 2i) dan (−3 + i) + (3 − i).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketelitian tanda negatif.</p>
  <h4>Keterkaitan</h4><p>Dasar perhitungan sisa pembagian Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mendistribusikan minus ke suku −(−2 + 7i).</p>
  </details>

  <details>
  <summary><h3>B. Perkalian dua bilangan Gauss dan sifat i² = −1</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Perkalian dua bilangan Gauss dan sifat i² = −1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan rumus (a + bi)(c + di) = (ac − bd) + (ad + bc)i.</p>
  <h4>Poin bahasan</h4><p>Menerapkan rumus (a + bi)(c + di) = (ac − bd) + (ad + bc)i; Jabarkan keempat suku lalu ganti i² dengan −1; waspadai: Lupa membalik tanda bd·i² menjadi −bd.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian di ℤ[i] bersifat komutatif, asosiatif, distributif, dan memiliki identitas 1 + 0i (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jabarkan keempat suku lalu ganti i² dengan −1.</p>
  <h4>Contoh &amp; latihan</h4><p>(3 + 2i)(1 − 4i) = 3 − 12i + 2i − 8i² = 3 − 10i + 8 = 11 − 10i. Cek norma: 13 × 17 = 221 = 11² + 10²! Latihan: Hitung (2 + 3i)(4 + i) dan cek memakai norma.</p>
  <h4>Batas Cakupan</h4><p>Gunakan cek norma pada setiap hasil perkalian.</p>
  <h4>Keterkaitan</h4><p>Diterapkan terus pada faktorisasi dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda bd·i² menjadi −bd.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kasus perkalian dengan pangkat i dan bilangan bulat murni</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Contoh kasus perkalian dengan pangkat i dan bilangan bulat murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguasai siklus empat pangkat i: i¹ = i, i² = −1, i³ = −i, i⁴ = 1.</p>
  <h4>Poin bahasan</h4><p>Menguasai siklus empat pangkat i: i¹ = i, i² = −1, i³ = −i, i⁴ = 1; Sederhanakan iⁿ dengan mencari sisa bagi n oleh 4; waspadai: Salah memutar tanda sehingga menulis i·(3 + 2i) = 2 + 3i.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengalikan a + bi dengan i setara dengan memutar titik 90° berlawanan arah jarum jam menjadi −b + ai (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sederhanakan iⁿ dengan mencari sisa bagi n oleh 4.</p>
  <h4>Contoh &amp; latihan</h4><p>i·(3 + 2i) = −2 + 3i; (−i)·(3 + 2i) = 2 − 3i; i²⁰²⁵ = i¹ = i. Latihan: Hitung i·(−4 + 5i) dan (−1)·(2 − 7i).</p>
  <h4>Batas Cakupan</h4><p>Dasar untuk memahami elemen asosiat di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara visual keempat unit {1, −1, i, −i}.</p>
  <h4>Kesalahan umum</h4><p>Salah memutar tanda sehingga menulis i·(3 + 2i) = 2 + 3i.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil perkalian memakai sifat konjugat</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Memeriksa hasil perkalian memakai sifat konjugat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa konjugat hasil kali sama dengan hasil kali konjugat: (z·w)̅ = z̅·w̅.</p>
  <h4>Poin bahasan</h4><p>Memastikan bahwa konjugat hasil kali sama dengan hasil kali konjugat: (z·w)̅ = z̅·w̅; Cek dua sisi secara independen saat mengaudit perkalian kompleks; waspadai: Mengira konjugat jumlah tidak sama dengan jumlah konjugat.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas (z·w)̅ = z̅·w̅ berlaku bagi seluruh z, w ∈ ℤ[i] (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek dua sisi secara independen saat mengaudit perkalian kompleks.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk z = 2 + i, w = 1 + 3i: z·w = −1 + 7i → konjugat −1 − 7i; z̅·w̅ = (2−i)(1−3i) = −1 − 7i (cocok!). Latihan: Verifikasi (z·w)̅ = z̅·w̅ untuk z = 3 − i dan w = 2 + 2i.</p>
  <h4>Batas Cakupan</h4><p>Standar cek ganda aljabar kompleks.</p>
  <h4>Keterkaitan</h4><p>Menguatkan ketepatan sebelum menghitung norma Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Mengira konjugat jumlah tidak sama dengan jumlah konjugat.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa faktorisasi sederhana dengan perkalian balik</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Memeriksa faktorisasi sederhana dengan perkalian balik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji klaim z = w₁·w₂ dengan mengalikan ulang w₁ dan w₂ serta mengecek N(z) = N(w₁)·N(w₂).</p>
  <h4>Poin bahasan</h4><p>Menguji klaim z = w₁·w₂ dengan mengalikan ulang w₁ dan w₂ serta mengecek N(z) = N(w₁)·N(w₂); Cek tiga angka: Re, Im, dan Norma; waspadai: Mengecek bagian real saja tanpa memeriksa bagian imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian balik wajib mengembalikan persis bagian real sekaligus imajiner (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek tiga angka: Re, Im, dan Norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim 5i = (1 + 2i)(2 + i): hitung (1+2i)(2+i) = (2−2) + (1+4)i = 5i (benar!). Cek norma: 5 × 5 = 25 = N(5i). Latihan: Cek klaim 10 = (1 + i)(1 − i)(2 + i)(2 − i).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 sebelum sifat lengkap norma di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Disiplin cek wajib bagi Bab 7–14.</p>
  <h4>Kesalahan umum</h4><p>Mengecek bagian real saja tanpa memeriksa bagian imajiner.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Norma dan sifatnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan sifat multiplikatif norma N(z·w) = N(z)·N(w) yang mengubah soal keterbagian di ℤ[i] menjadi soal bilangan bulat biasa ℤ.</p>

  <details>
  <summary><h3>A. Hasil kali norma N(z·w) = N(z)·N(w)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Hasil kali norma N(z·w) = N(z)·N(w).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan sifat multiplikatif norma melalui identitas konjugat.</p>
  <h4>Poin bahasan</h4><p>Membuktikan sifat multiplikatif norma melalui identitas konjugat; Secara real, ini identik dengan identitas Brahmagupta–Fibonacci: (a²+b²)(c²+d²) = (ac−bd)² + (ad+bc)²; waspadai: Mengira norma bersifat aditif N(z + w) = N(z) + N(w) (salah pada N(1 + 1) = 4 ≠ 2!).</p>
  <h4>Definisi &amp; notasi</h4><p>N(z·w) = (z·w)(z̅·w̅) = (z·z̅)(w·w̅) = N(z)·N(w) untuk semua z, w ∈ ℤ[i] (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara real, ini identik dengan identitas Brahmagupta–Fibonacci: (a²+b²)(c²+d²) = (ac−bd)² + (ad+bc)².</p>
  <h4>Contoh &amp; latihan</h4><p>Dari z = 2 + i (N = 5) dan w = 3 + 2i (N = 13), z·w = 4 + 7i memiliki N = 16 + 49 = 65 = 5·13! Latihan: Verifikasi identitas Brahmagupta–Fibonacci untuk (1² + 2²)(1² + 3²) = 50.</p>
  <h4>Batas Cakupan</h4><p>Alat terkuat dalam seluruh teori ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung untuk membuktikan ketertutupan jumlah dua kuadrat di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira norma bersifat aditif N(z + w) = N(z) + N(w) (salah pada N(1 + 1) = 4 ≠ 2!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus syarat perlu keterbagian: α | β ⇒ N(α) | N(β)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Contoh kasus syarat perlu keterbagian: α | β ⇒ N(α) | N(β).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa jika β = α·γ di ℤ[i], maka N(α) membagi habis N(β) di ℤ.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa jika β = α·γ di ℤ[i], maka N(α) membagi habis N(β) di ℤ; Gunakan uji cepat N(α) ∤ N(β) untuk langsung menolak keterbagian di ℤ[i]; waspadai: Menyimpulkan α | β hanya karena N(α) | N(β) (terbantahkan oleh (2+i) ∤ (3+i)!).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambil norma pada kedua ruas β = α·γ menjadi N(β) = N(α)·N(γ) dengan N(γ) ∈ ℤ (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji cepat N(α) ∤ N(β) untuk langsung menolak keterbagian di ℤ[i].</p>
  <h4>Contoh &amp; latihan</h4><p>Apakah (2 + i) membagi (3 + i)? N(2+i) = 5 dan N(3+i) = 10 (5 | 10 → mungkin, cek: (3+i)/(2+i) = (7−i)/5 bukan bulat → tidak!). Apakah (2 + i) membagi (3 + 2i)? N = 5 ∤ 13 → langsung pasti tidak! Latihan: Tolak keterbagian (1 + i) | (2 + i) memakai norma.</p>
  <h4>Batas Cakupan</h4><p>Syarat perlu saja, bukan syarat cukup.</p>
  <h4>Keterkaitan</h4><p>Mencegah perhitungan pecahan sia-sia pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan α | β hanya karena N(α) | N(β) (terbantahkan oleh (2+i) ∤ (3+i)!).</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa sifat N(z) = 0 ⇔ z = 0 dan N(z) ≥ 1 untuk z ≠ 0</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Memeriksa sifat N(z) = 0 ⇔ z = 0 dan N(z) ≥ 1 untuk z ≠ 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan norma bilangan Gauss tak nol selalu berupa bilangan bulat positif.</p>
  <h4>Poin bahasan</h4><p>Memastikan norma bilangan Gauss tak nol selalu berupa bilangan bulat positif; Akibat langsung: ℤ[i] tidak memiliki pembagi nol (bila z·w = 0, maka N(z)·N(w) = 0 ⇒ z = 0 atau w = 0); waspadai: Mengira N(z) = 1 hanya dipenuhi oleh z = 1 dan z = −1.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena a² ≥ 0 dan b² ≥ 0 untuk a, b ∈ ℤ, a² + b² = 0 memaksa a = b = 0 (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Akibat langsung: ℤ[i] tidak memiliki pembagi nol (bila z·w = 0, maka N(z)·N(w) = 0 ⇒ z = 0 atau w = 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk z = 0 − i, N(−i) = 0² + (−1)² = 1 ≥ 1. Latihan: Tentukan semua bilangan Gauss yang memenuhi N(z) = 2.</p>
  <h4>Batas Cakupan</h4><p>Berbeda tajam dari norma real ℤ[√D] yang bisa bernilai negatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar bukti berhentinya algoritma Euclid Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira N(z) = 1 hanya dipenuhi oleh z = 1 dan z = −1.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan nilai norma yang mustahil (≡ 3 mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Menyimpulkan nilai norma yang mustahil (≡ 3 mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa tidak ada bilangan Gauss yang memiliki norma ber-sisa 3 ketika dibagi 4.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa tidak ada bilangan Gauss yang memiliki norma ber-sisa 3 ketika dibagi 4; Gunakan cek mod 4 pada N(z) sebagai alat audit cepat; waspadai: Mencoba memfaktorkan prima 7 atau 11 menjadi a² + b².</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadrat bulat a² hanya bersisa 0 atau 1 mod 4, sehingga a² + b² hanya dapat bersisa 0, 1, atau 2 mod 4 (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cek mod 4 pada N(z) sebagai alat audit cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai 3, 7, 11, 15, 19, dan 23 mustahil menjadi norma bilangan Gauss! Latihan: Tanpa mencoba pasangan (a, b), jelaskan mengapa N(z) = 43 tidak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4><p>Kunci pembeda bilangan prima inersia di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan syarat jumlah dua kuadrat di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memfaktorkan prima 7 atau 11 menjadi a² + b².</p>
  </details>

  <details>
  <summary><h3>E. Mencatat tabel norma kecil untuk 1 ≤ a, b ≤ 3</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Mencatat tabel norma kecil untuk 1 ≤ a, b ≤ 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta kecil nilai N(a + bi) guna mengenali norma 1, 2, 4, 5, 8, 9, 10, 13, 18.</p>
  <h4>Poin bahasan</h4><p>Menyusun peta kecil nilai N(a + bi) guna mengenali norma 1, 2, 4, 5, 8, 9, 10, 13, 18; Susun pasangan (a, b) terurut berdasarkan nilai a² + b²; waspadai: Lupa menyertakan kasus b = 0 sehingga norma kuadrat sempurna 4 dan 9 hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengingat norma kecil mempercepat uji faktorisasi manual di ℤ[i] (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun pasangan (a, b) terurut berdasarkan nilai a² + b².</p>
  <h4>Contoh &amp; latihan</h4><p>N=1: (1,0); N=2: (1,1); N=4: (2,0); N=5: (2,1); N=8: (2,2); N=9: (3,0); N=10: (3,1); N=13: (3,2). Latihan: Tambahkan nilai N untuk (4,1) dan (4,2).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3 sebelum membahas unit di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Tabel rujukan praktis bagi Bab 7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan kasus b = 0 sehingga norma kuadrat sempurna 4 dan 9 hilang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Unit pada gelanggang Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini menentukan tepat empat elemen satuan (unit) di ℤ[i] yaitu {1, −1, i, −i} serta definisi elemen asosiat.</p>

  <details>
  <summary><h3>A. Empat satuan: u ∈ ℤ[i] ⇔ N(u) = 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Empat satuan: u ∈ ℤ[i] ⇔ N(u) = 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa ℤ[i] hanya memiliki tepat empat elemen yang memiliki invers perkalian di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa ℤ[i] hanya memiliki tepat empat elemen yang memiliki invers perkalian di ℤ[i]; Selesaikan a² + b² = 1 dalam ℤ: hanya (a, b) ∈ {(1,0), (−1,0), (0,1), (0,−1)}; waspadai: Mengira 1 + i adalah unit karena tampak sederhana (padahal N(1 + i) = 2 ≠ 1!).</p>
  <h4>Definisi &amp; notasi</h4><p>Elemen u = a + bi ∈ ℤ[i] adalah unit ⇔ ada v ∈ ℤ[i] sehingga u·v = 1 ⇔ N(u)·N(v) = 1 ⇔ N(u) = 1 ⇔ a² + b² = 1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan a² + b² = 1 dalam ℤ: hanya (a, b) ∈ {(1,0), (−1,0), (0,1), (0,−1)}.</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat unit tersebut adalah {1, −1, i, −i} dengan invers masing-masing: 1⁻¹ = 1, (−1)⁻¹ = −1, i⁻¹ = −i, (−i)⁻¹ = i. Latihan: Verifikasi bahwa (−i)·i = 1.</p>
  <h4>Batas Cakupan</h4><p>Kontras tajam terhadap ℤ (2 unit) dan ℤ[√D] (tak hingga unit).</p>
  <h4>Keterkaitan</h4><p>Melengkapi catatan Buku 28 Bab 9.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira 1 + i adalah unit karena tampak sederhana (padahal N(1 + i) = 2 ≠ 1!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus empat elemen asosiat dari z</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Contoh kasus empat elemen asosiat dari z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menuliskan keempat asosiat {z, −z, iz, −iz} yang memiliki jarak dan norma sama.</p>
  <h4>Poin bahasan</h4><p>Menuliskan keempat asosiat {z, −z, iz, −iz} yang memiliki jarak dan norma sama; Kalikan z dengan 1, −1, i, dan −i untuk memperoleh empat titik simetris rotasi 90°; waspadai: Menganggap 2 + i dan 1 − 2i sebagai dua bilangan prima Gauss yang sama sekali berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua bilangan Gauss z dan w disebut asosiat (z ~ w) bila w = u·z untuk suatu unit u ∈ {1, −1, i, −i} (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan z dengan 1, −1, i, dan −i untuk memperoleh empat titik simetris rotasi 90°.</p>
  <h4>Contoh &amp; latihan</h4><p>Keempat asosiat dari 2 + i adalah {2 + i, −2 − i, −1 + 2i, 1 − 2i}; semuanya memiliki norma tepat 5. Latihan: Daftar keempat asosiat dari 3 − 2i.</p>
  <h4>Batas Cakupan</h4><p>Kunci memahami arti &#x27;ketunggalan hingga urutan dan unit&#x27; di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan Bab 12.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap 2 + i dan 1 − 2i sebagai dua bilangan prima Gauss yang sama sekali berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil asosiat pada sumbu koordinat</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Memeriksa hasil asosiat pada sumbu koordinat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa bilangan bulat biasa a memiliki asosiat {a, −a, ai, −ai}.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa bilangan bulat biasa a memiliki asosiat {a, −a, ai, −ai}; Untuk memilih wakil standar (kuadran pertama), gunakan syarat a lebih dari 0 dan b ≥ 0; waspadai: Memilih wakil −i·(1 + i) = 1 − i alih-alih 1 + i di kuadran pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Meskipun 3 dan 3i terlihat berbeda di bidang kompleks, keduanya adalah asosiat di ℤ[i] (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memilih wakil standar (kuadran pertama), gunakan syarat a lebih dari 0 dan b ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari {−1 + 2i, 1 − 2i, 2 + i, −2 − i}, wakil unik di kuadran pertama (Re lebih dari 0, Im ≥ 0) adalah 2 + i. Latihan: Pilih wakil kuadran pertama dari {−3 + i, 3 − i, −1 − 3i, 1 + 3i}.</p>
  <h4>Batas Cakupan</h4><p>Konvensi memilih wakil unik asosiat.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan penulisan tabel faktorisasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih wakil −i·(1 + i) = 1 − i alih-alih 1 + i di kuadran pertama.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan asosiat dari 1 + i</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Menyimpulkan asosiat dari 1 + i.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperhatikan sifat istimewa bahwa (1 + i) dan (1 − i) adalah asosiat!</p>
  <h4>Poin bahasan</h4><p>Memperhatikan sifat istimewa bahwa (1 + i) dan (1 − i) adalah asosiat!; Periksa rasio dua faktor prima ber-norma 2 untuk melihat keduanya berbeda hanya satu faktor unit −i; waspadai: Mengira 1 + i dan 1 − i adalah dua prima Gauss tak saling asosiat seperti 2 + i dan 2 − i.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena −i·(1 + i) = 1 − i, faktorisasi 2 = (1 + i)(1 − i) dapat ditulis 2 = −i·(1 + i)² (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa rasio dua faktor prima ber-norma 2 untuk melihat keduanya berbeda hanya satu faktor unit −i.</p>
  <h4>Contoh &amp; latihan</h4><p>2 = −i·(1 + i)² menunjukkan prima 2 disebut bercabang (ramified) di ℤ[i]! Latihan: Cek ulang apakah (−i)·(1 + i)² tepat sama dengan 2.</p>
  <h4>Batas Cakupan</h4><p>Contoh paling terkenal dari prima bercabang.</p>
  <h4>Keterkaitan</h4><p>Penting pada klasifikasi prima Gauss Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira 1 + i dan 1 − i adalah dua prima Gauss tak saling asosiat seperti 2 + i dan 2 − i.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung invers unit dan asosiat norma 5</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan menghitung invers unit dan asosiat norma 5.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan apakah dua bilangan Gauss ber-norma sama selalu asosiat (peringatan: belum tentu!).</p>
  <h4>Poin bahasan</h4><p>Memastikan apakah dua bilangan Gauss ber-norma sama selalu asosiat (peringatan: belum tentu!); Hitung (w/z) = (w·z̅)/N(z) dan cek apakah hasilnya termasuk {±1, ±i}; waspadai: Menyimpulkan z ~ w hanya karena N(z) = N(w).</p>
  <h4>Definisi &amp; notasi</h4><p>Ber-norma sama hanya syarat perlu untuk asosiat; untuk 2 + i dan 2 − i (keduanya ber-norma 5), rasionya bukan unit (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung (w/z) = (w·z̅)/N(z) dan cek apakah hasilnya termasuk {±1, ±i}.</p>
  <h4>Contoh &amp; latihan</h4><p>(2 − i)/(2 + i) = (2−i)²/5 = (3−4i)/5 ∉ ℤ[i], sehingga 2 + i dan 2 − i TIDAK asosiat! Latihan: Uji apakah 1 + 3i dan 3 − i asosiat.</p>
  <h4>Batas Cakupan</h4><p>Meluruskan salah kaprah umum tentang norma sama.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan metode pembagian di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan z ~ w hanya karena N(z) = N(w).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa faktorisasi dengan unit tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa faktorisasi dengan unit tersembunyi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan penulisan faktorisasi agar faktor unit dikumpulkan di bagian depan.</p>
  <h4>Poin bahasan</h4><p>Menyederhanakan penulisan faktorisasi agar faktor unit dikumpulkan di bagian depan; Tulis z = u·π₁^(e₁)·π₂^(e₂)·… dengan setiap πᵢ wakil kuadran pertama; waspadai: Melupakan faktor unit −i sehingga perkalian balik memberi 5i bukannya 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam bentuk kanonik Gauss, seluruh faktor unit digabung menjadi satu pengali u ∈ {±1, ±i} di depan (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis z = u·π₁^(e₁)·π₂^(e₂)·… dengan setiap πᵢ wakil kuadran pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>5 = (2+i)(2−i) = −i·(2+i)·(1+2i) dengan 2+i dan 1+2i keduanya berada di kuadran pertama! Latihan: Ubah 13 = (3+2i)(3−2i) menjadi bentuk wakil kuadran pertama dengan faktor unit di depan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum algoritma pembagian Bab 5.</p>
  <h4>Keterkaitan</h4><p>Standar penulisan rapi di Bab 8 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor unit −i sehingga perkalian balik memberi 5i bukannya 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pembagian dengan sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa ℤ[i] adalah domain Euclidean: setiap pembagian α oleh β ≠ 0 memiliki hasil bagi q dan sisa r dengan N(r) kurang dari N(β).</p>

  <details>
  <summary><h3>A. Algoritma pembagian di ℤ[i] dengan pembulatan terdekat</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Algoritma pembagian di ℤ[i] dengan pembulatan terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan q, r ∈ ℤ[i] sehingga α = β·q + r dan N(r) kurang dari N(β).</p>
  <h4>Poin bahasan</h4><p>Menemukan q, r ∈ ℤ[i] sehingga α = β·q + r dan N(r) kurang dari N(β); Karena |u − q₁| ≤ 1/2 dan |v − q₂| ≤ 1/2, maka N(α/β − q) ≤ (1/2)² + (1/2)² = 1/2, sehingga N(r) ≤ (1/2)·N(β) kurang dari N(β)!; waspadai: Membulatkan ke bawah (floor) alih-alih ke bilangan bulat terdekat sehingga N(r) bisa ≥ N(β)!.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung bilangan kompleks α/β = (α·β̅)/N(β) = u + vi ∈ ℚ[i], bulatkan u dan v masing-masing ke bilangan bulat terdekat untuk membentuk q = q₁ + q₂i, lalu hitung r = α − β·q (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena |u − q₁| ≤ 1/2 dan |v − q₂| ≤ 1/2, maka N(α/β − q) ≤ (1/2)² + (1/2)² = 1/2, sehingga N(r) ≤ (1/2)·N(β) kurang dari N(β)!</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi α = 7 + 5i oleh β = 2 + i (N=5): α/β = (19 + 3i)/5 = 3,8 + 0,6i → bulatkan menjadi q = 4 + 1i; maka r = α − β·q = 0 + (-1)i dengan N(r) = 1 kurang dari 5! Latihan: Bagi 11 + 3i oleh 1 + 2i lalu cek N(r) kurang dari 5.</p>
  <h4>Batas Cakupan</h4><p>Bukti batas N(r) ≤ ½·N(β) jauh lebih kuat dari syarat dasar N(r) kurang dari N(β).</p>
  <h4>Keterkaitan</h4><p>Landasan langsung algoritma Euclid Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan ke bawah (floor) alih-alih ke bilangan bulat terdekat sehingga N(r) bisa ≥ N(β)!</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa ketidak-tunggalan hasil bagi q dan sisa r</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Memeriksa ketidak-tunggalan hasil bagi q dan sisa r.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa bila bagian pecahan tepat 0,5, ada lebih dari satu pilihan pembulatan yang sah.</p>
  <h4>Poin bahasan</h4><p>Menyadari bahwa bila bagian pecahan tepat 0,5, ada lebih dari satu pilihan pembulatan yang sah; Pilih salah satu pembulatan ke bulat terdekat selama N(r) kurang dari N(β) tetap terpenuhi; waspadai: Panik mengira salah hitung karena jawaban teman memberi (q, r) berbeda yang sama-sama ber-N(r) kurang dari N(β).</p>
  <h4>Definisi &amp; notasi</h4><p>Berbeda dari ℤ, pasangan (q, r) di ℤ[i] tidak selalu tunggal karena titik bisa berjarak sama dari dua titik kisi (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih salah satu pembulatan ke bulat terdekat selama N(r) kurang dari N(β) tetap terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α/β = 1,5 + 0,5i, keempat titik sudut {1, 2, 1+i, 2+i} sama-sama berjarak √(1/2) sehingga keempatnya memberi N(r) = ½·N(β) kurang dari N(β)! Latihan: Tentukan dua pilihan q yang sah untuk α = 2 + 2i dibagi β = 2.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan penting antara ℤ dan ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman ketunggalan Buku 01 Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Panik mengira salah hitung karena jawaban teman memberi (q, r) berbeda yang sama-sama ber-N(r) kurang dari N(β).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kapan β membagi habis α (r = 0)</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Menyimpulkan kapan β membagi habis α (r = 0).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa β | α terjadi tepat ketika pembagian menghasilkan sisa r = 0.</p>
  <h4>Poin bahasan</h4><p>Memastikan bahwa β | α terjadi tepat ketika pembagian menghasilkan sisa r = 0; Cek apakah N(β) habis membagi sekaligus Re(α·β̅) dan Im(α·β̅); waspadai: Mengira cukup satu komponen habis dibagi N(β).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika hasil pecahan (α·β̅)/N(β) sudah berupa bilangan bulat pada kedua komponennya, maka r = 0 dan β | α (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah N(β) habis membagi sekaligus Re(α·β̅) dan Im(α·β̅).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 11 + 3i, β = 2 + i (N = 5): α·β̅ = (11+3i)(2−i) = 25 − 5i; keduanya habis dibagi 5 → q = 5 − i dan r = 0! Latihan: Uji apakah (1 + 2i) membagi habis (4 + 3i).</p>
  <h4>Batas Cakupan</h4><p>Uji keterbagian eksak di ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Memperbaiki syarat perlu norma Bab 3.B menjadi uji pasti.</p>
  <h4>Kesalahan umum</h4><p>Mengira cukup satu komponen habis dibagi N(β).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat makna geometris pembulatan kisi terdekat</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Mencatat makna geometris pembulatan kisi terdekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat setiap titik kompleks α/β jatuh di dalam persegi satuan berukuran 1×1 berpusat di titik kisi q.</p>
  <h4>Poin bahasan</h4><p>Melihat setiap titik kompleks α/β jatuh di dalam persegi satuan berukuran 1×1 berpusat di titik kisi q; Alasan batas 0,707 kurang dari 1 inilah yang membuat ℤ[i] menjadi domain Euclidean; waspadai: Salah membulatkan titik (3,8; 0,2) menjadi (3, 1) padahal terdekatnya (4, 0).</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak maksimum sudut persegi ke pusat adalah √((1/2)² + (1/2)²) = √2/2 ≈ 0,707 kurang dari 1 (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alasan batas 0,707 kurang dari 1 inilah yang membuat ℤ[i] menjadi domain Euclidean.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ℤ[√−3] jarak maksimum dapat melebihi 1 sehingga pembagian Euclid gagal! Latihan: Hitung jarak dari (0,5; 0,5) ke keempat titik kisi terdekatnya.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan intuitif kekuatan geometri ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Membuka jalan ke teori gelanggang kuadratik Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Salah membulatkan titik (3,8; 0,2) menjadi (3, 1) padahal terdekatnya (4, 0).</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengaudit hasil pembagian sisa</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Latihan mengaudit hasil pembagian sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan dua cek wajib: α = β·q + r dan N(r) kurang dari N(β).</p>
  <h4>Poin bahasan</h4><p>Melakukan dua cek wajib: α = β·q + r dan N(r) kurang dari N(β); Hitung β·q + r secara eksplisit lalu bandingkan N(r) terhadap N(β); waspadai: Lupa membandingkan N(r) terhadap N(β) sehingga meloloskan sisa terlalu besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap klaim (q, r) valid hanya jika dua syarat tersebut terpenuhi serentak (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung β·q + r secara eksplisit lalu bandingkan N(r) terhadap N(β).</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (q = 4 + i, r = −i) untuk (7+5i) ÷ (2+i): (2+i)(4+i) − i = 7 + 6i − i = 7 + 5i ✓ dan N(−i) = 1 kurang dari 5 ✓. Latihan: Audit klaim q = 3 + i, r = 2 untuk (7 + 5i) ÷ (2 + i).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum algoritma Euclid Bab 6.</p>
  <h4>Keterkaitan</h4><p>Disiplin cek wajib sebelum melangkah ke Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa membandingkan N(r) terhadap N(β) sehingga meloloskan sisa terlalu besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Algoritma Euclid pada bilangan Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjalankan pembagian bersisa berulang untuk menghitung FPB(α, β) di dalam gelanggang ℤ[i].</p>

  <details>
  <summary><h3>A. Langkah pembagian berulang di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Langkah pembagian berulang di ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari sisa tak nol terakhir melalui penurunan norma N(β) lebih dari N(r₁) lebih dari N(r₂) lebih dari … ≥ 0.</p>
  <h4>Poin bahasan</h4><p>Mencari sisa tak nol terakhir melalui penurunan norma N(β) lebih dari N(r₁) lebih dari N(r₂) lebih dari … ≥ 0; Ulangi pembagian α = β·q + r lalu ganti (α, β) menjadi (β, r) hingga r = 0; waspadai: Lupa menormalkan sisa terakhir menjadi wakil kuadran pertama (misal −i ditulis asosiatnya 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena norma bilangan bulat tak negatif selalu turun ketat, algoritma Euclid di ℤ[i] pasti berhenti dalam langkah berhingga (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ulangi pembagian α = β·q + r lalu ganti (α, β) menjadi (β, r) hingga r = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>FPB(5, 1 + 2i): 5 = (1+2i)(1−2i) + 0 → berhenti di 1 + 2i! FPB(7 + 5i, 2 + i): (7+5i) = (2+i)(4+i) + (−i), lalu (2+i) = (−i)(−1+2i) + 0 → sisa terakhir −i ~ 1 (koprima!). Latihan: Hitung FPB(11 + 3i, 3 − i) di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Analogi langsung algoritma Euclid ℤ (Buku 01 Bab 5.B).</p>
  <h4>Keterkaitan</h4><p>Menerapkan pembagian Bab 5 secara berulang.</p>
  <h4>Kesalahan umum</h4><p>Lupa menormalkan sisa terakhir menjadi wakil kuadran pertama (misal −i ditulis asosiatnya 1).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa keunikan FPB hingga faktor unit</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Memeriksa keunikan FPB hingga faktor unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa hasil FPB di ℤ[i] selalu tunggal hingga perkalian dengan {1, −1, i, −i}.</p>
  <h4>Poin bahasan</h4><p>Memastikan bahwa hasil FPB di ℤ[i] selalu tunggal hingga perkalian dengan {1, −1, i, −i}; Untuk konsistensi jawaban, ubah hasil akhir menjadi wakil kuadran pertama (a lebih dari 0, b ≥ 0); waspadai: Mengira dua siswa yang mendapat 1 + i dan 1 − i menemukan FPB berbeda (padahal 1 − i = −i·(1 + i)!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d dan d&#x27; keduanya FPB(α, β), maka d | d&#x27; dan d&#x27; | d sehingga d&#x27; = u·d untuk suatu unit u (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk konsistensi jawaban, ubah hasil akhir menjadi wakil kuadran pertama (a lebih dari 0, b ≥ 0).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila satu jalur memberi −1 + 2i dan jalur lain memberi 2 + i, keduanya benar karena i·(−1 + 2i) = −2 − i = −(2 + i)! Latihan: Satukan hasil −2 − 3i dan 3 − 2i menjadi satu wakil kuadran pertama.</p>
  <h4>Batas Cakupan</h4><p>Menghindari kebingungan akibat 4 unit di ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua siswa yang mendapat 1 + i dan 1 − i menemukan FPB berbeda (padahal 1 − i = −i·(1 + i)!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan identitas Bézout di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Menyimpulkan identitas Bézout di ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan terdapat σ, τ ∈ ℤ[i] sehingga α·σ + β·τ = FPB(α, β).</p>
  <h4>Poin bahasan</h4><p>Memastikan terdapat σ, τ ∈ ℤ[i] sehingga α·σ + β·τ = FPB(α, β); Substitusi mundur mulai dari sisa tak nol terakhir hingga membentuk kombinasi α dan β; waspadai: Salah tanda saat mengalikan kedua ruas dengan unit pengembali (misal i atau −1).</p>
  <h4>Definisi &amp; notasi</h4><p>Substitusi balik pada langkah Euclid Gauss menghasilkan identitas Bézout persis seperti di ℤ (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusi mundur mulai dari sisa tak nol terakhir hingga membentuk kombinasi α dan β.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari FPB(7 + 5i, 2 + i) = −i: (7+5i) − (2+i)(4+i) = −i; kalikan i untuk mendapat 1: i(7+5i) + (−i)(4+i)(2+i) = 1. Latihan: Cek balik nilai i(7+5i) + (1−4i)(2+i) = 1.</p>
  <h4>Batas Cakupan</h4><p>Prasyarat mutlak Lemma Euclid Gauss di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Fondasi bukti ketunggalan faktorisasi ℤ[i].</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat mengalikan kedua ruas dengan unit pengembali (misal i atau −1).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan FPB di ℤ[i] vs FPB di ℤ</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Mencatat hubungan FPB di ℤ[i] vs FPB di ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa dua bilangan bulat koprima di ℤ tetap koprima di ℤ[i], tetapi dua bilangan tidak selalu sama untuk norma.</p>
  <h4>Poin bahasan</h4><p>Mengetahui bahwa dua bilangan bulat koprima di ℤ tetap koprima di ℤ[i], tetapi dua bilangan tidak selalu sama untuk norma; Gunakan sifat ini untuk mempercepat pemeriksaan pasangan bilangan bulat biasa; waspadai: Menyangka FPB_ℤ[i](5, 2 + i) harus sama dengan 1 karena 5 bilangan prima di ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a, b ∈ ℤ memenuhi FPB_ℤ(a, b) = 1, maka terdapat ax + by = 1 di ℤ ⊂ ℤ[i] sehingga FPB_ℤ[i](a, b) = 1 pula (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat ini untuk mempercepat pemeriksaan pasangan bilangan bulat biasa.</p>
  <h4>Contoh &amp; latihan</h4><p>FPB(5, 13) = 1 di ℤ dan juga 1 di ℤ[i]. Sebaliknya 5 dan 2 + i punya FPB = 2 + i di ℤ[i] meski N(5) = 25 dan N(2+i) = 5. Latihan: Tentukan FPB_ℤ[i](2, 1 + i).</p>
  <h4>Batas Cakupan</h4><p>Kaitan rapi antara ℤ dan ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Mengantar bahasan Bab 17 (Gauss dan keterbagian biasa).</p>
  <h4>Kesalahan umum</h4><p>Menyangka FPB_ℤ[i](5, 2 + i) harus sama dengan 1 karena 5 bilangan prima di ℤ.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari FPB(3 + 4i, 5)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Latihan mencari FPB(3 + 4i, 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempraktikkan pembagian berulang pada bilangan ber-norma 25.</p>
  <h4>Poin bahasan</h4><p>Mempraktikkan pembagian berulang pada bilangan ber-norma 25; Lakukan pembagian langsung 3 + 4i oleh 5 dan lihat normanya turun; waspadai: Mengira 3 + 4i dan 5 koprima di ℤ[i] karena keduanya tidak saling membagi di ℤ.</p>
  <h4>Definisi &amp; notasi</h4><p>5 = (2+i)(2−i) dan 3 + 4i = (2+i)²; maka faktor bersama terbesarnya adalah 2 + i (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan pembagian langsung 3 + 4i oleh 5 dan lihat normanya turun.</p>
  <h4>Contoh &amp; latihan</h4><p>5 = (3+4i)·1 + (2−4i) [N=20]; bagi 3+4i oleh 2−4i → sisa? Cek mudah: (3+4i)/(2+i) = 2+i (habis) dan 5/(2+i) = 2−i (habis) ⇒ FPB = 2 + i! Latihan: Cek ulang apakah 2 + i membagi 3 + 4i dan 5.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 sebelum membahas faktor tak teruraikan Bab 7.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan FPB di ℤ[i] bisa menangkap faktor tersembunyi bilangan bulat.</p>
  <h4>Kesalahan umum</h4><p>Mengira 3 + 4i dan 5 koprima di ℤ[i] karena keduanya tidak saling membagi di ℤ.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Faktor tak teruraikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendefinisikan elemen tak teruraikan (irreducible) di ℤ[i] dan menunjukkan bahwa setiap bilangan ber-norma prima pasti tak teruraikan.</p>

  <details>
  <summary><h3>A. Pengertian elemen tak teruraikan di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Pengertian elemen tak teruraikan di ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kapan π ∈ ℤ[i] bukan nol dan bukan unit tidak dapat dipecah menjadi dua faktor bukan unit.</p>
  <h4>Poin bahasan</h4><p>Merumuskan kapan π ∈ ℤ[i] bukan nol dan bukan unit tidak dapat dipecah menjadi dua faktor bukan unit; Di domain Euclidean ℤ[i], konsep tak teruraikan setara persis dengan konsep bilangan prima Gauss; waspadai: Mengira semua bilangan Gauss dengan b ≠ 0 otomatis tak teruraikan (contoh tandingan: 1 + 3i = (1+i)(2+i)!).</p>
  <h4>Definisi &amp; notasi</h4><p>π tak teruraikan jika setiap kali π = α·β di ℤ[i], salah satu dari α atau β pasti merupakan unit (N(α) = 1 atau N(β) = 1) (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Di domain Euclidean ℤ[i], konsep tak teruraikan setara persis dengan konsep bilangan prima Gauss.</p>
  <h4>Contoh &amp; latihan</h4><p>1 + i tidak dapat dipecah karena N(1+i) = 2 hanya bisa ditulis 1·2 sehingga satu faktor selalu unit! Latihan: Jelaskan dengan norma mengapa 2 + i dan 3 + 2i tak teruraikan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ℤ[i] tanpa membahas pembedaan prime vs irreducible di gelanggang non-UFD.</p>
  <h4>Keterkaitan</h4><p>Fondasi Bab 8 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan Gauss dengan b ≠ 0 otomatis tak teruraikan (contoh tandingan: 1 + 3i = (1+i)(2+i)!).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kriteria norma prima (N(z) prima ⇒ z tak teruraikan)</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Memeriksa kriteria norma prima (N(z) prima ⇒ z tak teruraikan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan uji tercepat keprimaan Gauss melalui nilai norma.</p>
  <h4>Poin bahasan</h4><p>Membuktikan uji tercepat keprimaan Gauss melalui nilai norma; Hitung a² + b²; jika hasilnya prima di ℤ (2, 5, 13, 17, 29, …), langsung simpulkan tak teruraikan; waspadai: Mengira konversnya selalu berlaku: prima 3 ∈ ℤ[i] punya N(3) = 9 (bukan prima di ℤ!) namun tetap tak teruraikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N(z) adalah bilangan prima biasa di ℤ, maka z pasti tak teruraikan (prima Gauss) (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a² + b²; jika hasilnya prima di ℤ (2, 5, 13, 17, 29, …), langsung simpulkan tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4><p>N(4 + i) = 17 (prima) ⇒ 4 + i prima Gauss! N(5 + 2i) = 29 (prima) ⇒ 5 + 2i prima Gauss! Latihan: Uji apakah 4 + 3i (N=25) dan 3 + 2i (N=13) prima Gauss.</p>
  <h4>Batas Cakupan</h4><p>Syarat cukup paling ampuh (tidak perlu memeriksa pembagi kompleks).</p>
  <h4>Keterkaitan</h4><p>Dipakai luas di Bab 9 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira konversnya selalu berlaku: prima 3 ∈ ℤ[i] punya N(3) = 9 (bukan prima di ℤ!) namun tetap tak teruraikan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kasus prima p ≡ 3 (mod 4) tetap tak teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Menyimpulkan kasus prima p ≡ 3 (mod 4) tetap tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bilangan bulat prima 3, 7, 11, 19, 23 tetap tak teruraikan di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa bilangan bulat prima 3, 7, 11, 19, 23 tetap tak teruraikan di ℤ[i]; Gunakan sifat mustahil a² + b² ≡ 3 (mod 4) dari Bab 3.D; waspadai: Mencoba memecah 7 atau 11 di ℤ[i] karena lupa cek mod 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p = α·β bukan unit, maka N(α)·N(β) = p² memaksa N(α) = p = a² + b², mustahil karena p ≡ 3 (mod 4) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat mustahil a² + b² ≡ 3 (mod 4) dari Bab 3.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 7: N(7) = 49; agar terpecah butuh faktor ber-norma 7, namun tak ada a² + b² = 7 → 7 tetap prima Gauss! Latihan: Buktikan bahwa 11 dan 19 tetap tak teruraikan di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Prima jenis ini disebut prima inersia.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria norma prima subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memecah 7 atau 11 di ℤ[i] karena lupa cek mod 4.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat keberadaan prima Gauss ber-norma kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Mencatat keberadaan prima Gauss ber-norma kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar cepat pembagi uji prima Gauss ber-norma ≤ 13.</p>
  <h4>Poin bahasan</h4><p>Menyusun daftar cepat pembagi uji prima Gauss ber-norma ≤ 13; Gunakan daftar ini sebagai pembagi uji untuk memfaktorkan bilangan Gauss kecil; waspadai: Memasukkan 2 atau 5 ke dalam daftar prima Gauss (keduanya komposit di ℤ[i]!).</p>
  <h4>Definisi &amp; notasi</h4><p>Wakil kuadran pertama prima Gauss ber-norma ≤ 13 adalah: 1+i (N=2), 2+i &amp; 1+2i (N=5), 3 (N=9), 3+2i &amp; 2+3i (N=13) (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar ini sebagai pembagi uji untuk memfaktorkan bilangan Gauss kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memfaktorkan 1 + 3i (N = 10 = 2·5), langsung uji 1+i: (1+3i)/(1+i) = 2 + i → jadi 1 + 3i = (1+i)(2+i)! Latihan: Faktorkan 4 + 2i (N = 20 = 2²·5) memakai daftar ini.</p>
  <h4>Batas Cakupan</h4><p>Sangat praktis untuk latihan manual Bab 14.</p>
  <h4>Keterkaitan</h4><p>Analogi daftar prima kecil Buku 01 Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan 2 atau 5 ke dalam daftar prima Gauss (keduanya komposit di ℤ[i]!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan membedakan z teruraikan vs tak teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan membedakan z teruraikan vs tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji empat bilangan Gauss menggunakan dua uji cepat: N(z) prima atau z = p ≡ 3 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Menguji empat bilangan Gauss menggunakan dua uji cepat: N(z) prima atau z = p ≡ 3 (mod 4); Faktorkan N(z) di ℤ terlebih dahulu untuk mencari calon norma faktor; waspadai: Mengira 3 + 4i tak teruraikan hanya karena FPB(3, 4) = 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N(z) komposit dan bukan p² dengan p ≡ 3 (mod 4), hampir pasti z dapat dipecah di ℤ[i] (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan N(z) di ℤ terlebih dahulu untuk mencari calon norma faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>3 + 4i (N = 25 = 5²): dapat dipecah menjadi (2+i)²! 2 + 2i (N = 8 = 2³): dapat dipecah menjadi −i·(1+i)³! Latihan: Tentukan apakah 1 + 4i (N = 17) dan 2 + 4i (N = 20) teruraikan.</p>
  <h4>Batas Cakupan</h4><p>Latihan klasifikasi langsung.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bukti ketunggalan faktorisasi Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira 3 + 4i tak teruraikan hanya karena FPB(3, 4) = 1.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas norma maksimum faktor tak teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa batas norma maksimum faktor tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi pencarian faktor tak teruraikan dari z hanya sampai N(π) ≤ √N(z).</p>
  <h4>Poin bahasan</h4><p>Membatasi pencarian faktor tak teruraikan dari z hanya sampai N(π) ≤ √N(z); Hitung ⌊√N(z)⌋ dan uji hanya prima Gauss yang normanya ≤ batas tersebut; waspadai: Menguji pembagi hingga N(z) tanpa mengambil akar kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika z = α·β bukan unit dengan N(α) ≤ N(β), maka N(α)² ≤ N(z) sehingga N(α) ≤ √N(z) (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ⌊√N(z)⌋ dan uji hanya prima Gauss yang normanya ≤ batas tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk z = 5 + 3i (N = 34, √34 ≈ 5,8): cukup uji N = 2 (1+i) dan N = 5 (2±i). Ternyata (5+3i)/(1+i) = 4 − i (N=17 prima) ⇒ 5+3i = (1+i)(4−i)! Latihan: Tentukan batas norma uji maksimum untuk z = 6 + 5i (N = 61).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum Teorema Faktorisasi Unik Bab 8.</p>
  <h4>Keterkaitan</h4><p>Analogi uji akar kuadrat Buku 02 Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menguji pembagi hingga N(z) tanpa mengambil akar kuadrat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Keunikan faktorisasi Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa ℤ[i] merupakan Domain Faktorisasi Unik (UFD): setiap z tak nol bukan unit terfaktor secara tunggal menjadi prima Gauss (hingga urutan dan unit).</p>

  <details>
  <summary><h3>A. Lemma Euclid pada gelanggang Gauss ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Lemma Euclid pada gelanggang Gauss ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bila prima Gauss π membagi α·β, maka π | α atau π | β.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa bila prima Gauss π membagi α·β, maka π | α atau π | β; Gunakan identitas Bézout dari Bab 6.C; waspadai: Menerapkan Lemma Euclid pada faktor komposit 5 = (2+i)(2−i).</p>
  <h4>Definisi &amp; notasi</h4><p>Bukti persis meniru ℤ: jika π ∤ α maka FPB(π, α) = 1; oleh Bézout π·σ + α·τ = 1, kalikan β untuk menyimpulkan π | β (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas Bézout dari Bab 6.C.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena (1+i) | (2·3) dan (1+i) prima Gauss, pasti ia membagi 2 (nyatanya 2 = −i(1+i)²). Latihan: Mengapa sifat π prima Gauss wajib pada Lemma Euclid?</p>
  <h4>Batas Cakupan</h4><p>Kunci mutlak ketunggalan faktorisasi di ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 02 Bab 4 ke ℤ[i].</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Lemma Euclid pada faktor komposit 5 = (2+i)(2−i).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bukti keberadaan faktorisasi prima Gauss</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Memeriksa bukti keberadaan faktorisasi prima Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan lewat induksi kuat pada norma N(z) bahwa setiap z dengan N(z) ≥ 2 dapat difaktorkan menjadi prima Gauss.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan lewat induksi kuat pada norma N(z) bahwa setiap z dengan N(z) ≥ 2 dapat difaktorkan menjadi prima Gauss; Pecah terus faktor yang belum prima hingga seluruh norma faktor minimal (prima di ℤ atau p² untuk p ≡ 3 mod 4); waspadai: Mengira faktorisasi di ℤ[i] bisa bercabang tanpa henti.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika z teruraikan sebagai z = α·β bukan unit, maka 1 kurang dari N(α), N(β) kurang dari N(z), sehingga proses pasti berhenti (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah terus faktor yang belum prima hingga seluruh norma faktor minimal (prima di ℤ atau p² untuk p ≡ 3 mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 10 = 2·5: dipecah menjadi −i·(1+i)²·(2+i)·(2−i) dengan norma 1·2²·5·5 = 100 = N(10). Latihan: Buktikan bahwa faktorisasi 6 = 2·3 di ℤ[i] pasti selesai dalam ≤ 3 langkah.</p>
  <h4>Batas Cakupan</h4><p>Analogi tepat Teorema Dasar Aritmatika Buku 02 Bab 5.A.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Lemma Euclid subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktorisasi di ℤ[i] bisa bercabang tanpa henti.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan ketunggalan hingga urutan dan unit</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menyimpulkan ketunggalan hingga urutan dan unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghapus kebingungan ketika dua cara faktorisasi berbeda oleh faktor unit {±1, ±i}.</p>
  <h4>Poin bahasan</h4><p>Menghapus kebingungan ketika dua cara faktorisasi berbeda oleh faktor unit {±1, ±i}; Bandingkan wakil kuadran pertama dari kedua faktorisasi untuk memastikan keduanya identik; waspadai: Mengklaim ℤ[i] gagal unik karena 5 = (2+i)(2−i) = (1+2i)(1−2i).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika z = π₁·…·πᵣ = ρ₁·…·ρₛ, Lemma Euclid memaksa r = s dan setiap πᵢ asosiat dengan tepat satu ρⱼ (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan wakil kuadran pertama dari kedua faktorisasi untuk memastikan keduanya identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Baik ditulis 5 = (2+i)(2−i) maupun 5 = (1+2i)(1−2i), keduanya setara karena 1+2i = i(2−i) dan 1−2i = −i(2+i) dengan i·(−i) = 1! Latihan: Tunjukkan bahwa 2 = (1+i)(1−i) dan 2 = −i(1+i)² adalah faktorisasi sama.</p>
  <h4>Batas Cakupan</h4><p>Puncak teori utama Buku 29.</p>
  <h4>Keterkaitan</h4><p>Menjawab tuntas perbedaan dengan faktorisasi non-unik seperti ℤ[√−5].</p>
  <h4>Kesalahan umum</h4><p>Mengklaim ℤ[i] gagal unik karena 5 = (2+i)(2−i) = (1+2i)(1−2i).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat contoh tandingan non-unik di ℤ[√−5]</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Mencatat contoh tandingan non-unik di ℤ[√−5].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat secara singkat bahwa keunikan ℤ[i] adalah keistimewaan, bukan sesuatu yang otomatis terjadi di semua gelanggang.</p>
  <h4>Poin bahasan</h4><p>Melihat secara singkat bahwa keunikan ℤ[i] adalah keistimewaan, bukan sesuatu yang otomatis terjadi di semua gelanggang; Gunakan norma N(a+b√−5) = a² + 5b²: tidak ada elemen ber-norma 2 atau 3; waspadai: Mengira setiap gelanggang ℤ[√−d] otomatis punya faktorisasi unik seperti ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada ℤ[√−5], bilangan 6 = 2·3 = (1 + √−5)(1 − √−5) memiliki dua faktorisasi tak setara karena ℤ[√−5] bukan domain Euclidean (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan norma N(a+b√−5) = a² + 5b²: tidak ada elemen ber-norma 2 atau 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena tak ada elemen ber-norma 2 maupun 3 di ℤ[√−5], keempat faktor {2, 3, 1+√−5, 1−√−5} semuanya tak teruraikan dan tak saling asosiat! Latihan: Bandingkan ℤ[i] vs ℤ[√−5] dalam 1 kalimat.</p>
  <h4>Batas Cakupan</h4><p>Pengayaan penting menuju Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan alasan mengapa Bab 5–6 mutlak dibutuhkan.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap gelanggang ℤ[√−d] otomatis punya faktorisasi unik seperti ℤ[i].</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa hasil faktorisasi 13 dalam dua penulisan asosiat</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa hasil faktorisasi 13 dalam dua penulisan asosiat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatukan bentuk konjugat (3+2i)(3−2i) ke bentuk kanonik berfaktor unit di depan.</p>
  <h4>Poin bahasan</h4><p>Menyatukan bentuk konjugat (3+2i)(3−2i) ke bentuk kanonik berfaktor unit di depan; Kalikan 3−2i dengan i menjadi 2+3i (di kuadran pertama), lalu imbangi dengan −i di depan; waspadai: Lupa membalik tanda kompensasi unit sehingga hasil kali berbeda faktor i.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik standar selalu menempatkan semua faktor prima pada kuadran pertama (Re lebih dari 0, Im ≥ 0) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan 3−2i dengan i menjadi 2+3i (di kuadran pertama), lalu imbangi dengan −i di depan.</p>
  <h4>Contoh &amp; latihan</h4><p>13 = (3+2i)(3−2i) = −i·(3+2i)·(2+3i). Cek: (3+2i)(2+3i) = 13i; dikali −i memberi 13! Latihan: Ubah 25 = (3+4i)(3−4i) ke bentuk kanonik kuadran pertama.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum klasifikasi lengkap prima Gauss Bab 9.</p>
  <h4>Keterkaitan</h4><p>Standar penulisan untuk Bab 11 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa membalik tanda kompensasi unit sehingga hasil kali berbeda faktor i.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bilangan prima Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan klasifikasi tuntas ketiga jenis bilangan prima Gauss yang dikaitkan dengan prima biasa p ∈ ℤ modulo 4.</p>

  <details>
  <summary><h3>A. Klasifikasi lengkap tiga jenis prima Gauss</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Klasifikasi lengkap tiga jenis prima Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan seluruh prima Gauss (hingga asosiat) menjadi tipe p = 2, tipe p ≡ 1 (mod 4), dan tipe p ≡ 3 (mod 4).</p>
  <h4>Poin bahasan</h4><p>Memisahkan seluruh prima Gauss (hingga asosiat) menjadi tipe p = 2, tipe p ≡ 1 (mod 4), dan tipe p ≡ 3 (mod 4); Untuk menentukan status prima Gauss π, cukup periksa faktor prima biasa yang membagi N(π); waspadai: Memasukkan angka 5 atau 13 sebagai prima Gauss tipe 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi prima Gauss: (1) 1 + i (N = 2, bercabang); (2) a + bi dan a − bi dengan a² + b² = p untuk p ≡ 1 (mod 4) (terbelah); (3) p sendiri dengan N = p² untuk p ≡ 3 (mod 4) (inersia) (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menentukan status prima Gauss π, cukup periksa faktor prima biasa yang membagi N(π).</p>
  <h4>Contoh &amp; latihan</h4><p>Tipe 1: 1+i (2 = −i(1+i)²); Tipe 2: 2±i (5), 3±2i (13), 4±i (17); Tipe 3: 3, 7, 11, 19. Latihan: Klasifikasikan 5 + 2i, 11, dan −1 + i ke dalam tiga tipe di atas.</p>
  <h4>Batas Cakupan</h4><p>Teorema klasifikasi puncak prima Gauss.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 1.F, 4.D, dan 7.B–C.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan angka 5 atau 13 sebagai prima Gauss tipe 3.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa prima terbelah p ≡ 1 (mod 4) dengan p = a² + b²</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Memeriksa prima terbelah p ≡ 1 (mod 4) dengan p = a² + b².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa setiap prima p ≡ 1 (mod 4) selalu terpecah menjadi dua prima Gauss tak saling asosiat.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa setiap prima p ≡ 1 (mod 4) selalu terpecah menjadi dua prima Gauss tak saling asosiat; Cari pasangan (a, b) positif sehingga a² + b² = p, maka faktornya pasti a + bi dan a − bi; waspadai: Mengira 2 + i dan 2 − i saling asosiat padahal berbeda (keduanya prima berbeda!).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Dua Kuadrat Fermat menjamin p = a² + b² = (a + bi)(a − bi) untuk setiap prima p ≡ 1 (mod 4) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari pasangan (a, b) positif sehingga a² + b² = p, maka faktornya pasti a + bi dan a − bi.</p>
  <h4>Contoh &amp; latihan</h4><p>p=5: 2²+1² → (2+i)(2−i); p=13: 3²+2² → (3+2i)(3−2i); p=17: 4²+1² → (4+i)(4−i); p=29: 5²+2² → (5+2i)(5−2i). Latihan: Pecahkan prima p = 37 dan p = 41 di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Tipe terbelah (split primes).</p>
  <h4>Keterkaitan</h4><p>Pintu masuk langsung ke penerapan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira 2 + i dan 2 − i saling asosiat padahal berbeda (keduanya prima berbeda!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan mengapa p = 2 bercabang sedangkan p ≡ 1 terbelah</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Menyimpulkan mengapa p = 2 bercabang sedangkan p ≡ 1 terbelah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami perbedaan unik antara dua faktor asosiat (1+i, 1−i) vs dua faktor tak asosiat (a+bi, a−bi).</p>
  <h4>Poin bahasan</h4><p>Memahami perbedaan unik antara dua faktor asosiat (1+i, 1−i) vs dua faktor tak asosiat (a+bi, a−bi); Bandingkan nilai a dan b: kesamaan a = b hanya terjadi pada p = 2 (1² + 1²); waspadai: Menulis p = (a+bi)² untuk prima ganjil p ≡ 1 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a lebih dari b lebih dari 0, (a+bi) dan (a−bi) tidak pernah asosiat karena rasio (a−bi)/(a+bi) bukan ±1 maupun ±i (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai a dan b: kesamaan a = b hanya terjadi pada p = 2 (1² + 1²).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 2: a = b = 1 sehingga −i(1+i) = 1−i (hanya 1 prima kuadrat!). Pada p = 5: a = 2 ≠ b = 1 sehingga 2+i dan 1+2i terpisah. Latihan: Mengapa bilangan prima ganjil p tidak pernah berbentuk 2a²?</p>
  <h4>Batas Cakupan</h4><p>Penjelasan aljabar jernih tentang ramifikasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman Bab 4.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis p = (a+bi)² untuk prima ganjil p ≡ 1 (mod 4).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat daftar prima Gauss ber-norma ≤ 50</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Mencatat daftar prima Gauss ber-norma ≤ 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghimpun wakil kuadran pertama dari seluruh prima Gauss dengan N(π) ≤ 50.</p>
  <h4>Poin bahasan</h4><p>Menghimpun wakil kuadran pertama dari seluruh prima Gauss dengan N(π) ≤ 50; Urutkan dari norma terkecil 2, 5, 9, 13, 17, 25(komp?), 29, 37, 41, 49; waspadai: Lupa bahwa 9 (= 3²) dan 49 (= 7²) lebih kecil dari 50 sehingga ikut terlewat.</p>
  <h4>Definisi &amp; notasi</h4><p>Di rentang N ≤ 50, prima terbelah berasal dari 5, 13, 17, 29, 37, 41, sedangkan prima inersia berasal dari 3 (N=9), 7 (N=49) (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan dari norma terkecil 2, 5, 9, 13, 17, 25(komp?), 29, 37, 41, 49.</p>
  <h4>Contoh &amp; latihan</h4><p>Norma 25 bukan prima Gauss karena 25 = 5² = (2+i)²(2−i)². Hanya p² dengan p ≡ 3 (mod 4) seperti 9 dan 49 yang menjadi norma prima Gauss. Latihan: Sebutkan semua wakil kuadran pertama prima Gauss ber-norma 37.</p>
  <h4>Batas Cakupan</h4><p>Tabel cepat untuk cek keprimaan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada faktorisasi Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa 9 (= 3²) dan 49 (= 7²) lebih kecil dari 50 sehingga ikut terlewat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menguji keprimaan 7 + 4i dan 19</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Latihan menguji keprimaan 7 + 4i dan 19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan klasifikasi tiga tipe secara langsung pada dua contoh berbeda.</p>
  <h4>Poin bahasan</h4><p>Menerapkan klasifikasi tiga tipe secara langsung pada dua contoh berbeda; Untuk 7 + 4i hitung N = 49 + 16 = 65 = 5·13 (komposit!); waspadai: Berhenti menguji 2+i lalu langsung mengira 7+4i prima (lupa menguji konjugatnya 2−i!).</p>
  <h4>Definisi &amp; notasi</h4><p>Cek norma terlebih dahulu sebelum memilih jalur tipe 1, 2, atau 3 (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk 7 + 4i hitung N = 49 + 16 = 65 = 5·13 (komposit!).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena N(7+4i) = 65 = 5·13, ia bukan prima Gauss: coba (2+i) → (7+4i)/(2+i) = (18+i)/5 gagal; coba (2−i) → (7+4i)/(2−i) = (10+15i)/5 = 2+3i ⇒ 7+4i = (2−i)(2+3i)! Sebaliknya 19 adalah prima ≡ 3 (mod 4) sehingga prima Gauss! Latihan: Uji apakah 6 + 5i (N=61) prima Gauss.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 sebelum penerapan jumlah dua kuadrat Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan uji norma Bab 7.B dan klasifikasi Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Berhenti menguji 2+i lalu langsung mengira 7+4i prima (lupa menguji konjugatnya 2−i!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Penerapan pada jumlah dua kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan Teorema Jumlah Dua Kuadrat Fermat menggunakan keunikan faktorisasi bilangan Gauss ℤ[i].</p>

  <details>
  <summary><h3>A. Syarat perlu dan cukup n = a² + b²</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Syarat perlu dan cukup n = a² + b².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kriteria eksak kapan bilangan bulat positif n dapat ditulis sebagai jumlah dua kuadrat.</p>
  <h4>Poin bahasan</h4><p>Merumuskan kriteria eksak kapan bilangan bulat positif n dapat ditulis sebagai jumlah dua kuadrat; Faktorkan n terlebih dahulu lalu periksa eksponen seluruh prima berbentuk 4k + 3; waspadai: Mengira bilangan kelipatan 3 tidak pernah bisa menjadi jumlah dua kuadrat (contoh tandingan: 9 = 3² + 0² dan 18 = 3² + 3²!).</p>
  <h4>Definisi &amp; notasi</h4><p>Teorema Jumlah Dua Kuadrat: n ∈ ℤ⁺ dapat ditulis n = a² + b² jika dan hanya jika setiap faktor prima p ≡ 3 (mod 4) dalam faktorisasi n memiliki eksponen genap (Hardy dan Wright, 2008, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan n terlebih dahulu lalu periksa eksponen seluruh prima berbentuk 4k + 3.</p>
  <h4>Contoh &amp; latihan</h4><p>n = 45 = 3²·5: eksponen prima 3 adalah 2 (genap!) → bisa (45 = 6² + 3²)! n = 21 = 3¹·7¹: eksponen ganjil → mustahil! Latihan: Tentukan mana yang dapat ditulis sebagai a² + b² di antara 18, 27, 50, dan 63.</p>
  <h4>Batas Cakupan</h4><p>Puncak aplikasi paling terkenal dari bilangan Gauss.</p>
  <h4>Keterkaitan</h4><p>Memadukan faktorisasi prima Buku 02 dan klasifikasi prima Gauss Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan kelipatan 3 tidak pernah bisa menjadi jumlah dua kuadrat (contoh tandingan: 9 = 3² + 0² dan 18 = 3² + 3²!).</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa konstruksi a² + b² lewat perkalian identitas</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa konstruksi a² + b² lewat perkalian identitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan pasangan (a, b) untuk n besar dengan mengalikan faktor-faktor prima Gauss-nya.</p>
  <h4>Poin bahasan</h4><p>Menemukan pasangan (a, b) untuk n besar dengan mengalikan faktor-faktor prima Gauss-nya; Kalikan satu pilihan faktor (aᵢ + bᵢi) dari tiap prima terbelah untuk mendapatkan solusi (a, b); waspadai: Salah mengira hanya ada satu cara menulis 65 sebagai jumlah dua kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p = (u + vi)(u − vi) dan q = (r + si)(r − si), maka p·q = |(u+vi)(r+si)|² (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan satu pilihan faktor (aᵢ + bᵢi) dari tiap prima terbelah untuk mendapatkan solusi (a, b).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 65 = 5·13: pilih (2+i)(3+2i) = 4 + 7i ⇒ 65 = 4² + 7²; pilih konjugatnya (2+i)(3−2i) = 8 − i ⇒ 65 = 8² + 1²! Latihan: Gunakan metode sama untuk menemukan dua cara menulis 85 = 5·17 sebagai a² + b².</p>
  <h4>Batas Cakupan</h4><p>Metode konstruktif sekaligus menghasilkan semua representasi.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung identitas norma Bab 3.A.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira hanya ada satu cara menulis 65 sebagai jumlah dua kuadrat.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan banyaknya representasi r₂(n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan banyaknya representasi r₂(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa banyak pasangan bertanda/terurut (a, b) sehingga a² + b² = n.</p>
  <h4>Poin bahasan</h4><p>Menghitung berapa banyak pasangan bertanda/terurut (a, b) sehingga a² + b² = n; Untuk representasi positif tak terurut, cukup gunakan kombinasi faktor prima p ≡ 1 (mod 4); waspadai: Lupa faktor 4 (unit ℤ[i]) saat menghitung pasangan bertanda.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus Jacobi menyatakan r₂(n) = 4·(d₁(n) − d₃(n)), di mana d₁ dan d₃ adalah banyak pembagi positif n yang ≡ 1 dan ≡ 3 (mod 4) (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk representasi positif tak terurut, cukup gunakan kombinasi faktor prima p ≡ 1 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 65 = 5·13: pembagi ≡ 1 mod 4 ada {1, 5, 13, 65} (4 buah), ≡ 3 mod 4 (0 buah), sehingga r₂(65) = 16 (yaitu 2 pasang positif berbeda {1,8} dan {4,7} dikali 8 tanda/urutan!). Latihan: Hitung r₂(25) dan r₂(9).</p>
  <h4>Batas Cakupan</h4><p>Pengantar rumus r₂(n) tanpa bukti deret theta penuh.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Lupa faktor 4 (unit ℤ[i]) saat menghitung pasangan bertanda.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat peran faktor p ≡ 3 (mod 4) berpangkat genap</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat peran faktor p ≡ 3 (mod 4) berpangkat genap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa p^(2k) = (pᵏ)² + 0² selalu keluar sebagai faktor bersama a dan b.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa p^(2k) = (pᵏ)² + 0² selalu keluar sebagai faktor bersama a dan b; Pisahkan pᵏ di luar kurung lalu pecahkan sisanya saja menjadi u² + v²; waspadai: Mencoba mencari solusi coprime FPB(a, b) = 1 ketika n habis dibagi 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p ≡ 3 (mod 4) membagi a² + b², maka p | a dan p | b sekaligus sehingga p² | (a² + b²) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan pᵏ di luar kurung lalu pecahkan sisanya saja menjadi u² + v².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 90 = 3²·2·5: tulis 2·5 = 10 = 3² + 1², lalu kalikan 3 ke dalam → 90 = (3·3)² + (3·1)² = 9² + 3²! Latihan: Tulis 117 = 3²·13 sebagai jumlah dua kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Mempermudah pencarian (a, b) untuk n kelipatan 9 atau 49.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar syarat eksponen genap subbab A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mencari solusi coprime FPB(a, b) = 1 ketika n habis dibagi 3.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mengubah 2·5·13 = 130 menjadi dua cara a² + b²</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan mengubah 2·5·13 = 130 menjadi dua cara a² + b².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan faktorisasi 2 = (1+i)(1−i), 5 = (2+i)(2−i), dan 13 = (3+2i)(3−2i).</p>
  <h4>Poin bahasan</h4><p>Menggabungkan faktorisasi 2 = (1+i)(1−i), 5 = (2+i)(2−i), dan 13 = (3+2i)(3−2i); Kalikan (1+i) dengan (2+i)(3+2i) dan dengan (2+i)(3−2i); waspadai: Mengalikan dua faktor konjugat dari prima yang sama sehingga menghasilkan 5·(a+bi) alih-alih prima berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu faktor prima 2 (bercabang) hanya menyumbang 1 cara; dua prima terbelah berbeda menyumbang 2 cara (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan (1+i) dengan (2+i)(3+2i) dan dengan (2+i)(3−2i).</p>
  <h4>Contoh &amp; latihan</h4><p>(1+i)(4+7i) = −3 + 11i ⇒ 130 = 3² + 11² (9+121=130); (1+i)(8−i) = 9 + 7i ⇒ 130 = 9² + 7² (81+49=130)! Latihan: Verifikasi kedua representasi dan cari dua cara untuk 170 = 2·5·17.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis tiga jenis faktor.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan soal cerita Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dua faktor konjugat dari prima yang sama sehingga menghasilkan 5·(a+bi) alih-alih prima berbeda.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa batas cakupan terhadap Buku 31</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa batas cakupan terhadap Buku 31.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan bahwa jumlah dua kuadrat umum x² + y² = n dikaji di Buku 29 melalui ℤ[i], sementara bentuk kuadratik biner lanjutan menjadi milik Buku 31.</p>
  <h4>Poin bahasan</h4><p>Menegaskan bahwa jumlah dua kuadrat umum x² + y² = n dikaji di Buku 29 melalui ℤ[i], sementara bentuk kuadratik biner lanjutan menjadi milik Buku 31; Tetap tautkan tiap representasi a² + b² ke faktorisasi a + bi di ℤ[i]; waspadai: Membahas bentuk a² + 2b² atau a² + 3b² secara penuh di bab ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas kurikulum menjaga fokus Buku 29 pada gelanggang ℤ[i] dan norma a² + b² (Hardy dan Wright, 2008, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetap tautkan tiap representasi a² + b² ke faktorisasi a + bi di ℤ[i].</p>
  <h4>Contoh &amp; latihan</h4><p>Setiap persamaan a² + b² = n dibaca sebagai N(a + bi) = n. Latihan: Mengapa persamaan a² + 3b² = n membutuhkan gelanggang berbeda dari ℤ[i]?</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum tabel faktorisasi Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan resmi kurikulum.</p>
  <h4>Kesalahan umum</h4><p>Membahas bentuk a² + 2b² atau a² + 3b² secara penuh di bab ini.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Tabel faktorisasi Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun tabel referensi faktorisasi prima di ℤ[i] untuk bilangan bulat positif 2 sampai 20.</p>

  <details>
  <summary><h3>A. Merumuskan kolom bilangan, norma, dan faktor kanonik</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Merumuskan kolom bilangan, norma, dan faktor kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur tabel acuan yang jelas agar mudah dicari dan dicek silang.</p>
  <h4>Poin bahasan</h4><p>Menyusun struktur tabel acuan yang jelas agar mudah dicari dan dicek silang; Susun 4 kolom inti: n | Faktor di ℤ | Faktorisasi di ℤ[i] | Catatan; waspadai: Menghilangkan faktor unit saat menulis wakil kuadran pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel operasional memuat bilangan n, N(n) = n², faktorisasi prima biasa, faktorisasi prima Gauss kanonik, dan status (terbelah/inersia/bercabang) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 4 kolom inti: n | Faktor di ℤ | Faktorisasi di ℤ[i] | Catatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Baris contoh: 5 | 5 | (2+i)(2−i) | terbelah (5 ≡ 1 mod 4). Latihan: Rancang header tabel serupa untuk bilangan Gauss kompleks murni a + bi.</p>
  <h4>Batas Cakupan</h4><p>Kerangka rujukan satu halaman.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh hasil Bab 4 sampai Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan faktor unit saat menulis wakil kuadran pertama.</p>
  </details>

  <details>
  <summary><h3>B. Menuliskan kolom faktor dalam pasangan konjugat rapi</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Menuliskan kolom faktor dalam pasangan konjugat rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bilangan bulat positif n selalu menampilkan faktor konjugat berpasangan simetris.</p>
  <h4>Poin bahasan</h4><p>Memastikan bilangan bulat positif n selalu menampilkan faktor konjugat berpasangan simetris; Tulis pasangan (a+bi)(a−bi) untuk kejelasan cek cepat a² + b²; waspadai: Lupa menyertakan faktor konjugat sehingga hasil kali mengandung bagian imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena n ∈ ℤ bersifat real (n̅ = n), tiap faktor prima Gauss kompleks non-real selalu muncul bersama konjugatnya (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis pasangan (a+bi)(a−bi) untuk kejelasan cek cepat a² + b².</p>
  <h4>Contoh &amp; latihan</h4><p>13 = (3+2i)(3−2i); 17 = (4+i)(4−i); 10 = (1+i)(1−i)(2+i)(2−i). Latihan: Tulis faktorisasi pasangan konjugat untuk 26 dan 34.</p>
  <h4>Batas Cakupan</h4><p>Standar penyajian mudah dibaca.</p>
  <h4>Keterkaitan</h4><p>Mempermudah cek balik N = n².</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor konjugat sehingga hasil kali mengandung bagian imajiner.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lengkap n = 2 sampai n = 10</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Contoh pengisian lengkap n = 2 sampai n = 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menampilkan sembilan baris pertama bilangan bulat positif secara utuh di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Menampilkan sembilan baris pertama bilangan bulat positif secara utuh di ℤ[i]; Verifikasi perkalian balik norma tiap baris tepat sama dengan n²; waspadai: Salah tanda unit di depan (1+i)⁶ (tulis i(1+i)⁶ = 8, bukan −i(1+i)⁶!).</p>
  <h4>Definisi &amp; notasi</h4><p>Blok ini langsung memperlihatkan contoh bercabang (2), inersia (3, 7), terbelah (5), dan komposit campuran (6, 8, 9, 10) (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi perkalian balik norma tiap baris tepat sama dengan n².</p>
  <h4>Contoh &amp; latihan</h4><p>2=(1+i)(1−i); 3=3; 4=−(1+i)⁴; 5=(2+i)(2−i); 6=(1+i)(1−i)·3; 7=7; 8 = i(1+i)⁶ (cek: (1+i)² = 2i ⇒ (1+i)⁶ = −8i ⇒ i(1+i)⁶ = 8); 9=3²; 10=(1+i)(1−i)(2+i)(2−i). Latihan: Lengkapi baris n = 11 sampai n = 15.</p>
  <h4>Batas Cakupan</h4><p>Tabel rujukan utama.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada kajian kasus 15 di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda unit di depan (1+i)⁶ (tulis i(1+i)⁶ = 8, bukan −i(1+i)⁶!).</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel memakai perkalian norma</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Memeriksa hasil tabel memakai perkalian norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaudit seluruh baris tabel secara cepat menggunakan N(n) = n².</p>
  <h4>Poin bahasan</h4><p>Mengaudit seluruh baris tabel secara cepat menggunakan N(n) = n²; Hitung ∏ N(πᵢ) dan cocokkan dengan n²; waspadai: Mengira hasil kali norma faktor dari bilangan n sama dengan n (padahal sama dengan n²!).</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil kali norma semua faktor pada suatu baris wajib tepat sama dengan n² (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ∏ N(πᵢ) dan cocokkan dengan n².</p>
  <h4>Contoh &amp; latihan</h4><p>Pada baris 10: N(1+i)·N(1−i)·N(2+i)·N(2−i) = 2·2·5·5 = 100 = 10². Tepat! Latihan: Audit norma untuk baris 18 = 2·3².</p>
  <h4>Batas Cakupan</h4><p>Standar kendali mutu tabel.</p>
  <h4>Keterkaitan</h4><p>Mencegah hilangnya faktor eksponen.</p>
  <h4>Kesalahan umum</h4><p>Mengira hasil kali norma faktor dari bilangan n sama dengan n (padahal sama dengan n²!).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa faktorisasi baris 12, 14, 15, dan 18</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa faktorisasi baris 12, 14, 15, dan 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi empat contoh komposit dua digit yang menggabungkan prima inersia dan terbelah.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi empat contoh komposit dua digit yang menggabungkan prima inersia dan terbelah; Faktorkan di ℤ dahulu, lalu pecah masing-masing faktor di ℤ[i]; waspadai: Salah memecah angka 3 pada 15 menjadi faktor kompleks.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan prima inersia (3, 7) dari prima terbelah (5) terlihat tegas pada baris 15 (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan di ℤ dahulu, lalu pecah masing-masing faktor di ℤ[i].</p>
  <h4>Contoh &amp; latihan</h4><p>12 = 2²·3 → −(1+i)⁴·3; 14 = 2·7 → (1+i)(1−i)·7; 15 = 3·5 → 3·(2+i)(2−i); 18 = 2·3² → (1+i)(1−i)·3². Latihan: Faktorkan 20 dan 21 di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum bedah kesalahan umum Bab 12.</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung kajian kasus 15 di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Salah memecah angka 3 pada 15 menjadi faktor kompleks.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum bilangan Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun kekeliruan paling sering saat menghitung norma, unit, dan faktorisasi di ℤ[i] beserta langkah perbaikannya.</p>

  <details>
  <summary><h3>A. Lupa satuan (unit) sebagai faktor penyesuai tanda</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Lupa satuan (unit) sebagai faktor penyesuai tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan kesalahan penulisan seperti 2 = (1 + i)² (padahal (1 + i)² = 2i!).</p>
  <h4>Poin bahasan</h4><p>Meluruskan kesalahan penulisan seperti 2 = (1 + i)² (padahal (1 + i)² = 2i!); Selalu kalikan balik seluruh faktor dan tambahkan unit penyesuai bila hasil meleset faktor −1, i, atau −i; waspadai: Menulis kesamaan dua bilangan asosiat seolah-olah persis sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengabaikan faktor unit {−1, i, −i} membuat hasil kali berbeda rotasi 90° atau 180° (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu kalikan balik seluruh faktor dan tambahkan unit penyesuai bila hasil meleset faktor −1, i, atau −i.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah: 2 = (1+i)² (= 2i). Benar: 2 = −i·(1+i)². Latihan: Temukan faktor unit yang hilang pada klaim salah 8 = (1 + i)⁶.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan paling klasik pada bilangan Gauss.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.A dan 4.F.</p>
  <h4>Kesalahan umum</h4><p>Menulis kesamaan dua bilangan asosiat seolah-olah persis sama.</p>
  </details>

  <details>
  <summary><h3>B. Salah menghitung norma sebagai a² − b²</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Salah menghitung norma sebagai a² − b².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan norma positif Gauss (a² + b²) dari norma kuadratik real (a² − Dy²).</p>
  <h4>Poin bahasan</h4><p>Membedakan norma positif Gauss (a² + b²) dari norma kuadratik real (a² − Dy²); Gunakan pengingat visual: norma adalah kuadrat jarak Pythagoras di bidang koordinat; waspadai: Membawa tanda minus dari persamaan Pell x² − Dy² ke dalam norma Gauss.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena i² = −1, perkalian (a + bi)(a − bi) = a² − b²·i² = a² + b² (selalu bertanda tambah!) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pengingat visual: norma adalah kuadrat jarak Pythagoras di bidang koordinat.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah: N(3 + 4i) = 9 − 16 = −7. Benar: N(3 + 4i) = 9 + 16 = 25! Latihan: Hitung norma benar dari 5 − 12i.</p>
  <h4>Batas Cakupan</h4><p>Menghindari percampuran rumus dengan Buku 28.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali ke Bab 1.E dan Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membawa tanda minus dari persamaan Pell x² − Dy² ke dalam norma Gauss.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap semua bilangan Gauss teruraikan (atau semua prima ℤ tetap prima)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Menganggap semua bilangan Gauss teruraikan (atau semua prima ℤ tetap prima).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan dua ekstrem salah kaprah tentang keprimaan di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Meluruskan dua ekstrem salah kaprah tentang keprimaan di ℤ[i]; Gunakan selalu klasifikasi tiga tipe Bab 9.A sebelum mengambil keputusan; waspadai: Tidak memeriksa sisa pembagian oleh 4 pada prima ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan prima p ≡ 3 (mod 4) tetap tak teruraikan, sedangkan p = 2 dan p ≡ 1 (mod 4) terpecah (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu klasifikasi tiga tipe Bab 9.A sebelum mengambil keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah: &#x27;5 prima jadi tidak terfaktor.&#x27; Benar: 5 = (2+i)(2−i). Salah: &#x27;7 bisa dipecah.&#x27; Benar: 7 ≡ 3 (mod 4) tetap prima Gauss. Latihan: Koreksi klaim bahwa 13 dan 19 sama-sama terbelah.</p>
  <h4>Batas Cakupan</h4><p>Pencegahan salah klasifikasi.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa sisa pembagian oleh 4 pada prima ganjil.</p>
  </details>

  <details>
  <summary><h3>D. Cara sistematis memperbaiki faktorisasi Gauss yang cacat</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Cara sistematis memperbaiki faktorisasi Gauss yang cacat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan audit tiga tahap: cek norma total, cek keprimaan tiap faktor, dan cek perkalian balik lengkap.</p>
  <h4>Poin bahasan</h4><p>Menjalankan audit tiga tahap: cek norma total, cek keprimaan tiap faktor, dan cek perkalian balik lengkap; Perbaiki satu faktor pada satu waktu hingga ketiga cek lulus bersamaan; waspadai: Langsung mengganti semua faktor saat hanya kurang satu faktor unit i.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit norma menangkap faktor yang hilang, sedangkan perkalian balik menangkap unit yang kurang (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbaiki satu faktor pada satu waktu hingga ketiga cek lulus bersamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Klaim 10 = (1+i)(5): norma cocok? N(1+i)·N(5) = 2·25 = 50 ≠ 100! Kurang satu faktor (1−i), lalu pecah 5 = (2+i)(2−i) → (1+i)(1−i)(2+i)(2−i). Latihan: Audit dan perbaiki klaim 26 = (1+i)²·13.</p>
  <h4>Batas Cakupan</h4><p>Panduan debugging mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup celah error sebelum latihan Bab 13–14.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti semua faktor saat hanya kurang satu faktor unit i.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat log kesalahan pembulatan pada pembagian sisa</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat log kesalahan pembulatan pada pembagian sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengingatkan penggunaan pembulatan ke bilangan bulat terdekat (round), bukan floor.</p>
  <h4>Poin bahasan</h4><p>Mengingatkan penggunaan pembulatan ke bilangan bulat terdekat (round), bukan floor; Pastikan selisih komponen hasil bagi q dengan pecahan eksak selalu berada di [−0,5; +0,5]; waspadai: Meniru otomatis aturan floor Buku 01 saat mengerjakan pembagian ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pembulatan floor, jarak titik ke sudut terjauh dapat mencapai √2 sehingga N(r) bisa ≥ N(β) (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan selisih komponen hasil bagi q dengan pecahan eksak selalu berada di [−0,5; +0,5].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 3,8 + 0,6i: floor memberi 3 + 0i (jarak² = 0,64+0,36 = 1,00 ≥ 1, gagal!); round memberi 4 + i (jarak² = 0,04+0,16 = 0,20 kurang dari 1, sukses!). Latihan: Bulatkan 2,7 − 1,8i dengan benar.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 sebelum latihan intensif Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan algoritma Euclid Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Meniru otomatis aturan floor Buku 01 saat mengerjakan pembagian ℤ[i].</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan operasi dan norma</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah untuk perkalian bilangan Gauss, perhitungan norma, serta cek sifat multiplikatif.</p>

  <details>
  <summary><h3>A. Soal perkalian dan perpangkatan di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal perkalian dan perpangkatan di ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih ketepatan menghitung hasil kali dan kuadrat bilangan Gauss.</p>
  <h4>Poin bahasan</h4><p>Melatih ketepatan menghitung hasil kali dan kuadrat bilangan Gauss; Selalu periksa balik norma hasil kali terhadap perkalian norma; waspadai: Lupa suku tengah 2abi atau salah tanda pada b²i².</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan rumus (a + bi)² = (a² − b²) + 2abi untuk pengkuadratan cepat (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu periksa balik norma hasil kali terhadap perkalian norma.</p>
  <h4>Contoh &amp; latihan</h4><p>(3 + 2i)² = (9 − 4) + 12i = 5 + 12i (cek: 5²+12² = 169 = 13²!). Latihan: Hitung (2 + 3i)², (4 − i)(2 + i), dan (1 + i)⁴.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kelancaran aljabar kompleks.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa suku tengah 2abi atau salah tanda pada b²i².</p>
  </details>

  <details>
  <summary><h3>B. Soal norma dan identifikasi tripel Pythagoras</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal norma dan identifikasi tripel Pythagoras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa mengkuadratkan z = a + bi langsung menghasilkan tripel Pythagoras (|a²−b²|, 2ab, a²+b²)!</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa mengkuadratkan z = a + bi langsung menghasilkan tripel Pythagoras (|a²−b²|, 2ab, a²+b²)!; Substitusikan nilai a lebih dari b lebih dari 0 untuk membangkitkan tripel Pythagoras; waspadai: Menulis z² = 2ab + (a² − b²)i terbalik tanpa memeriksa nilai mutlaknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena N(z²) = N(z)², maka (a² − b²)² + (2ab)² = (a² + b²)² (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan nilai a lebih dari b lebih dari 0 untuk membangkitkan tripel Pythagoras.</p>
  <h4>Contoh &amp; latihan</h4><p>z = 2 + i memberi z² = 3 + 4i → (3, 4, 5)! z = 3 + 2i memberi z² = 5 + 12i → (5, 12, 13)! Latihan: Gunakan z = 4 + i dan z = 3 + i untuk membangkitkan dua tripel Pythagoras.</p>
  <h4>Batas Cakupan</h4><p>Kaitan indah antara bilangan Gauss dan segitiga siku-siku.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan tak terduga sifat multiplikatif norma.</p>
  <h4>Kesalahan umum</h4><p>Menulis z² = 2ab + (a² − b²)i terbalik tanpa memeriksa nilai mutlaknya.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran pembagian bersisa dan cek FPB</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran pembagian bersisa dan cek FPB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggabungkan pembagian bulat terdekat dengan uji keterbagian eksak.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan pembagian bulat terdekat dengan uji keterbagian eksak; Verifikasi α = β·q + r dan N(r) kurang dari N(β); waspadai: Berhenti di pecahan desimal tanpa menghitung sisa bulat r.</p>
  <h4>Definisi &amp; notasi</h4><p>Jalankan α·β̅ / N(β) lalu bulatkan tiap komponen ke bulat terdekat (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi α = β·q + r dan N(r) kurang dari N(β).</p>
  <h4>Contoh &amp; latihan</h4><p>Bagi 8 + 3i oleh 3 + i (N=10): (8+3i)(3−i)/10 = (27 + i)/10 = 2,7 + 0,1i → q = 3 + 0i, r = -1 + 0i (N(r) = 1 kurang dari 10!). Latihan: Bagi 9 + 7i oleh 2 + 3i.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada variasi pembagian.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di pecahan desimal tanpa menghitung sisa bulat r.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci cek norma</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan kunci cek norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan kunci verifikasi numerik lengkap untuk soal A–C.</p>
  <h4>Poin bahasan</h4><p>Menyediakan kunci verifikasi numerik lengkap untuk soal A–C; Cek (a²−b²)² + (2ab)² = (a²+b²)² untuk soal B; waspadai: Hanya mengecek norma tanpa memverifikasi tanda bagian imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil operasi dinyatakan benar bila Re, Im, dan Norma cocok serentak (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek (a²−b²)² + (2ab)² = (a²+b²)² untuk soal B.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek (1+i)⁴ = (2i)² = −4 (norma = 16 = 2⁴). Cek 4 + i → (15, 8, 17): 225 + 64 = 289 = 17². Latihan: Audit hasil perkalian (4 − i)(2 + i) = 9 + 2i memakai norma.</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek norma tanpa memverifikasi tanda bagian imajiner.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung norma dari konjugat dan unit</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan menghitung norma dari konjugat dan unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan N(u·z) = N(z) dan N(z̅) = N(z) untuk setiap unit u.</p>
  <h4>Poin bahasan</h4><p>Memastikan N(u·z) = N(z) dan N(z̅) = N(z) untuk setiap unit u; Hitung langsung untuk keempat asosiat dan konjugat sebagai latihan kecepatan; waspadai: Mengira N(iz) bernilai negatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian dengan {±1, ±i} maupun konjugasi tidak mengubah jarak titik dari pusat (0, 0) (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung langsung untuk keempat asosiat dan konjugat sebagai latihan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk z = 1 − 4i: N(z) = N(z̅) = N(iz) = N(−z) = 17. Latihan: Cek N(−2 + 5i), N(5 + 2i), dan N(2 + 5i).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada invarian geometri.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira N(iz) bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa faktorisasi 25 dalam ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa faktorisasi 25 dalam ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan 25 = (2+i)²(2−i)² tidak tertukar dengan (3+4i)(3−4i) (yang belum selesai!).</p>
  <h4>Poin bahasan</h4><p>Memastikan 25 = (2+i)²(2−i)² tidak tertukar dengan (3+4i)(3−4i) (yang belum selesai!); Selalu faktorkan prima bulatnya dahulu sebelum menguraikan ke prima Gauss; waspadai: Berhenti di 25 = (3+4i)(3−4i) karena lupa memeriksa apakah N = 25 prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Meski 3 + 4i dan 3 − 4i berjumlah kuadrat 25, keduanya masih dapat dipecah menjadi (2+i)² dan (2−i)² (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu faktorkan prima bulatnya dahulu sebelum menguraikan ke prima Gauss.</p>
  <h4>Contoh &amp; latihan</h4><p>25 = 5² = [(2+i)(2−i)]² = (2+i)²(2−i)². Latihan: Bandingkan bentuk akhir dari 25 = (3+4i)(3−4i) setelah 3+4i dan 3−4i dipecah tuntas.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 sebelum latihan faktorisasi Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan bilangan sedang Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di 25 = (3+4i)(3−4i) karena lupa memeriksa apakah N = 25 prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah memfaktorkan bilangan Gauss kecil, bilangan sedang, serta audit kelengkapan prima.</p>

  <details>
  <summary><h3>A. Soal faktorisasi bilangan Gauss kecil (N ≤ 25)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Soal faktorisasi bilangan Gauss kecil (N ≤ 25).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan contoh klasik seperti 1+3i, 4+2i, dan 3+4i sampai seluruh faktornya prima Gauss.</p>
  <h4>Poin bahasan</h4><p>Memfaktorkan contoh klasik seperti 1+3i, 4+2i, dan 3+4i sampai seluruh faktornya prima Gauss; Uji faktor prima Gauss dari norma terkecil (2, 5, 9, 13); waspadai: Melupakan faktor unit saat menulis pangkat (1+i)².</p>
  <h4>Definisi &amp; notasi</h4><p>Faktorkan norma N(z) di ℤ dahulu untuk memetakan norma faktor-faktor primanya (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji faktor prima Gauss dari norma terkecil (2, 5, 9, 13).</p>
  <h4>Contoh &amp; latihan</h4><p>1+3i (N=10=2·5) = (1+i)(2+i); 4+2i (N=20=2²·5) = −i(1+i)²(2+i); 3+4i (N=25=5²) = (2+i)². Latihan: Faktorkan 1+5i (N=26) dan 4+4i (N=32).</p>
  <h4>Batas Cakupan</h4><p>Rentang norma kecil N ≤ 25.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor unit saat menulis pangkat (1+i)².</p>
  </details>

  <details>
  <summary><h3>B. Soal faktorisasi bilangan Gauss sedang (26 ≤ N ≤ 100)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Soal faktorisasi bilangan Gauss sedang (26 ≤ N ≤ 100).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah bilangan seperti 5 + 5i (N = 50) dan 6 + 8i (N = 100).</p>
  <h4>Poin bahasan</h4><p>Memecah bilangan seperti 5 + 5i (N = 50) dan 6 + 8i (N = 100); Faktorkan bagian bulat biasa dan sisa kompleks secara terpisah lalu gabungkan; waspadai: Langsung menguji (1+i) berulang kali padahal faktor 5 atau 3 jelas terlihat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pisahkan faktor bulat biasa yang tampak jelas (seperti 2, 3, atau 5) terlebih dahulu untuk menyusutkan norma seketika (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan bagian bulat biasa dan sisa kompleks secara terpisah lalu gabungkan.</p>
  <h4>Contoh &amp; latihan</h4><p>5 + 5i = 5·(1+i) = (2+i)(2−i)(1+i); 6 + 8i = 2·(3+4i) = −i(1+i)²(2+i)². Latihan: Faktorkan 9 + 3i (N=90) dan 10 + 5i (N=125).</p>
  <h4>Batas Cakupan</h4><p>Trik efisiensi untuk bilangan berfaktor bulat.</p>
  <h4>Keterkaitan</h4><p>Mempercepat pemfaktoran dibanding uji acak.</p>
  <h4>Kesalahan umum</h4><p>Langsung menguji (1+i) berulang kali padahal faktor 5 atau 3 jelas terlihat.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran termasuk faktor prima inersia 3 dan 7</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Soal campuran termasuk faktor prima inersia 3 dan 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari kapan faktor bulat 3 atau 7 tidak boleh dipecah lebih lanjut.</p>
  <h4>Poin bahasan</h4><p>Menyadari kapan faktor bulat 3 atau 7 tidak boleh dipecah lebih lanjut; Bagi kedua komponen dengan p terlebih dahulu sebelum memfaktorkan sisanya; waspadai: Lupa memfaktorkan 3 keluar sehingga salah mengira 6 + 9i prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N(z) memiliki faktor p² (p ≡ 3 mod 4), periksa langsung apakah p membagi sekaligus Re(z) dan Im(z) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kedua komponen dengan p terlebih dahulu sebelum memfaktorkan sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>6 + 9i = 3·(2 + 3i) (cek: N(2+3i) = 13 prima, dan 3 prima inersia ⇒ selesai!). 14 + 7i = 7·(2 + i) (selesai!). Latihan: Faktorkan 9 + 6i dan 7 + 21i di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Latihan penggabungan prima inersia dan terbelah.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa memfaktorkan 3 keluar sehingga salah mengira 6 + 9i prima.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan cek tiga syarat kanonik Gauss</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Pembahasan dan cek tiga syarat kanonik Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa jawaban A–C memakai hasil kali balik, keprimaan tiap faktor, dan kesesuaian norma.</p>
  <h4>Poin bahasan</h4><p>Memeriksa jawaban A–C memakai hasil kali balik, keprimaan tiap faktor, dan kesesuaian norma; Bandingkan ∏ N(πᵢ) terhadap N(z) lalu cek Re dan Im hasil kali; waspadai: Hanya mengecek norma tanpa memeriksa arah tanda imajiner.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap faktorisasi lulus bila ketiga syarat terpenuhi serentak (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ∏ N(πᵢ) terhadap N(z) lalu cek Re dan Im hasil kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 6 + 8i = −i(1+i)²(2+i)²: (1+i)² = 2i, (2+i)² = 3+4i, (−i)(2i) = 2, 2(3+4i) = 6+8i ✓! Norma: 1·4·25 = 100 = N(6+8i) ✓! Latihan: Lakukan cek penuh untuk 9 + 3i = 3·(3+i) = 3·(1+i)(2−i).</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 14.A–C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek norma tanpa memeriksa arah tanda imajiner.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan sisa terbesar setelah pemfaktoran</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Memeriksa keprimaan sisa terbesar setelah pemfaktoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan faktor sisa ber-norma besar benar-benar prima Gauss.</p>
  <h4>Poin bahasan</h4><p>Memastikan faktor sisa ber-norma besar benar-benar prima Gauss; Bila norma sisa masih komposit dan bukan p², lanjutkan pembagian; waspadai: Berhenti di N = 65 karena lupa menguji prima 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Periksa apakah norma sisa prima di ℤ atau berupa p² dengan p ≡ 3 (mod 4) (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila norma sisa masih komposit dan bukan p², lanjutkan pembagian.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1 + 8i (N = 65 = 5·13): bagi oleh 2−i → (1+8i)/(2−i) = (−6+17i)/5 gagal; bagi oleh 2+i → (1+8i)/(2+i) = (10+15i)/5 = 2+3i (N=13 prima!) ⇒ selesai. Latihan: Faktorkan tuntas 4 + 7i (N=65).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum soal cerita Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghindari faktor komposit tersembunyi.</p>
  <h4>Kesalahan umum</h4><p>Berhenti di N = 65 karena lupa menguji prima 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita menyatakan bilangan sebagai jumlah dua kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan teori bilangan Gauss pada soal kontekstual menyusun dua persegi dari sejumlah ubin bulat.</p>

  <details>
  <summary><h3>A. Membaca data masalah dua lantai persegi</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membaca data masalah dua lantai persegi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan &#x27;n ubin dibagi tepat menjadi dua persegi berbeda a² + b²&#x27; ke persamaan norma di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan &#x27;n ubin dibagi tepat menjadi dua persegi berbeda a² + b²&#x27; ke persamaan norma di ℤ[i]; Faktorkan n di ℤ terlebih dahulu sebelum mencari sisi persegi a dan b; waspadai: Mencoba-coba panjang sisi pada 99 ubin tanpa menyadari 11 ≡ 3 (mod 4) ber-pangkat ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Soal eksistensi dua persegi setara persis dengan menguji syarat eksponen genap bagi setiap faktor prima p ≡ 3 (mod 4) pada n (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan n di ℤ terlebih dahulu sebelum mencari sisi persegi a dan b.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang tukang memiliki 100 ubin vs 99 ubin: 100 = 2²·5² (tidak ada prima 4k+3 ganjil → bisa: 6²+8² = 100 dan 10²+0²); 99 = 3²·11 (eksponen 11 ganjil → mustahil!). Latihan: Cek apakah 52 dan 75 ubin dapat disusun menjadi dua persegi bulat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi geometri diskrit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba-coba panjang sisi pada 99 ubin tanpa menyadari 11 ≡ 3 (mod 4) ber-pangkat ganjil.</p>
  </details>

  <details>
  <summary><h3>B. Memfaktorkan di ℤ[i] untuk menemukan semua pasangan sisi</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memfaktorkan di ℤ[i] untuk menemukan semua pasangan sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan seluruh pasangan positif (a, b) bagi n = 50 dan n = 85.</p>
  <h4>Poin bahasan</h4><p>Menurunkan seluruh pasangan positif (a, b) bagi n = 50 dan n = 85; Ambil satu faktor dari masing-masing prima terbelah dan kalikan semua kombinasi tanda konjugat; waspadai: Berhenti pada 5² + 5² dan melewatkan solusi tak sama sisi 1² + 7².</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian variasi konjugat faktor prima terbelah menghasilkan seluruh pasangan (a, b) tanpa terlewat (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil satu faktor dari masing-masing prima terbelah dan kalikan semua kombinasi tanda konjugat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 50 = 2·5²: (1+i)(2+i)² = (1+i)(3+4i) = −1 + 7i ⇒ 1² + 7² = 50; (1+i)(2+i)(2−i) = 5 + 5i ⇒ 5² + 5² = 50! Latihan: Temukan dua cara menyatakan 85 = 5·17 sebagai jumlah dua kuadrat.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi lengkap seluruh solusi.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 10.B dan Bab 10.E.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada 5² + 5² dan melewatkan solusi tak sama sisi 1² + 7².</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan jika soal meminta dua persegi tak nol berbeda</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menyimpulkan jika soal meminta dua persegi tak nol berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyaring pasangan yang memenuhi syarat a lebih dari b lebih dari 0.</p>
  <h4>Poin bahasan</h4><p>Menyaring pasangan yang memenuhi syarat a lebih dari b lebih dari 0; Tulis semua pasangan lalu centang yang memenuhi a lebih dari b lebih dari 0; waspadai: Mengikutkan 10² + 0² sebagai &#x27;dua persegi&#x27; fisik.</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi a = b atau b = 0 sah secara aljabar tetapi ditolak jika soal mewajibkan dua persegi berukuran berbeda positif (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis semua pasangan lalu centang yang memenuhi a lebih dari b lebih dari 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 50: {5, 5} gugur (sama besar), {7, 1} diterima (49 + 1 = 50). Pada n = 65: {8, 1} dan {7, 4} keduanya diterima. Latihan: Tentukan pasangan yang diterima untuk n = 100 bila diminta dua persegi positif berbeda.</p>
  <h4>Batas Cakupan</h4><p>Ketelitian membaca syarat batas soal cerita.</p>
  <h4>Keterkaitan</h4><p>Analogi pemeriksaan konteks Buku 01 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengikutkan 10² + 0² sebagai &#x27;dua persegi&#x27; fisik.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa ulang dengan hitung balik a² + b²</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Memeriksa ulang dengan hitung balik a² + b².</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan jumlah kuadrat kedua sisi kembali tepat ke jumlah ubin n.</p>
  <h4>Poin bahasan</h4><p>Memastikan jumlah kuadrat kedua sisi kembali tepat ke jumlah ubin n; Hitung a² dan b² secara terpisah lalu jumlahkan; waspadai: Hanya memfaktorkan tanpa menjumlahkan kembali a² + b².</p>
  <h4>Definisi &amp; notasi</h4><p>Cek aritmetika balik a² + b² = n wajib dilakukan sebelum menyimpulkan (Hardy dan Wright, 2008, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung a² dan b² secara terpisah lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada n = 85: 9² + 2² = 81 + 4 = 85 ✓ dan 7² + 6² = 49 + 36 = 85 ✓. Latihan: Cek ulang 11² + 2² dan 10² + 5² untuk n = 125.</p>
  <h4>Batas Cakupan</h4><p>Standar cek akhir sederhana.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah salin angka.</p>
  <h4>Kesalahan umum</h4><p>Hanya memfaktorkan tanpa menjumlahkan kembali a² + b².</p>
  </details>

  <details>
  <summary><h3>E. Mencatat ringkasan kemungkinan solusi</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Mencatat ringkasan kemungkinan solusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum status (mungkin/mustahil), faktorisasi, dan pasangan sisi akhir dalam satu kalimat.</p>
  <h4>Poin bahasan</h4><p>Merangkum status (mungkin/mustahil), faktorisasi, dan pasangan sisi akhir dalam satu kalimat; Format: &#x27;n = ... (dapat/tidak dapat) disusun menjadi dua persegi karena ...&#x27;; waspadai: Menjawab &#x27;tidak ketemu&#x27; tanpa menyebut akar penyebab faktor prima 4k + 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Catatan penutup menyebut alasan keprimaan mod 4 apabila jawabannya &#x27;tidak mungkin&#x27; (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Format: &#x27;n = ... (dapat/tidak dapat) disusun menjadi dua persegi karena ...&#x27;</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: &#x27;n = 99 tidak dapat disusun menjadi dua persegi bulat karena faktor prima 11 ≡ 3 (mod 4) berpangkat ganjil (1).&#x27; Latihan: Tulis kesimpulan serupa untuk n = 130.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 sebelum menaksir banyak faktor Bab 16.</p>
  <h4>Keterkaitan</h4><p>Kebiasaan komunikasi matematis yang tegas.</p>
  <h4>Kesalahan umum</h4><p>Menjawab &#x27;tidak ketemu&#x27; tanpa menyebut akar penyebab faktor prima 4k + 3.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir banyak faktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung jumlah faktor prima Gauss dan jumlah pembagi di ℤ[i] menggunakan rumus eksponen yang sejajar dengan ℤ.</p>

  <details>
  <summary><h3>A. Contoh pembanding banyak pembagi di ℤ vs di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Contoh pembanding banyak pembagi di ℤ vs di ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bagaimana prima 5 (2 pembagi positif di ℤ) melompat memiliki 4 kelas asosiat pembagi di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Melihat bagaimana prima 5 (2 pembagi positif di ℤ) melompat memiliki 4 kelas asosiat pembagi di ℤ[i]; Kalikan (eᵢ + 1) dari faktorisasi prima Gauss — lalu kalikan 4 jika menghitung semua pembagi bertanda/unit; waspadai: Mengira banyak pembagi 5 di ℤ[i] tetap sama dengan 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk z = u·∏ πᵢ^(eᵢ) di ℤ[i], banyak pembagi (hingga asosiat) adalah τ_G(z) = ∏ (eᵢ + 1) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan (eᵢ + 1) dari faktorisasi prima Gauss — lalu kalikan 4 jika menghitung semua pembagi bertanda/unit.</p>
  <h4>Contoh &amp; latihan</h4><p>5 = (2+i)(2−i) memiliki τ_G(5) = (1+1)(1+1) = 4 pembagi (hingga asosiat): {1, 2+i, 2−i, 5}, atau 16 pembagi total termasuk unit! Sebaliknya 3 tetap prima dengan τ_G(3) = 2. Latihan: Hitung τ_G(13) dan τ_G(7).</p>
  <h4>Batas Cakupan</h4><p>Perluasan fungsi τ(n) Buku 02 Bab 8.B ke ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak pemecahan prima terbelah terhadap cacah faktor.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak pembagi 5 di ℤ[i] tetap sama dengan 2.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran τ_G untuk p = 2, p ≡ 1, dan p ≡ 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Memeriksa kewajaran τ_G untuk p = 2, p ≡ 1, dan p ≡ 3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan pertumbuhan pembagi ketiga tipe prima saat dipangkatkan k.</p>
  <h4>Poin bahasan</h4><p>Membandingkan pertumbuhan pembagi ketiga tipe prima saat dipangkatkan k; Gunakan rumus per tipe prima sebelum mengalikan hasilnya; waspadai: Memakai rumus (k+1)² pada p = 2 (salah, karena 1+i dan 1−i asosiat!).</p>
  <h4>Definisi &amp; notasi</h4><p>τ_G(2ᵏ) = 2k + 1 (karena 2 = −i(1+i)²); τ_G(pᵏ) = (k+1)² (p ≡ 1 mod 4); τ_G(pᵏ) = k + 1 (p ≡ 3 mod 4) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus per tipe prima sebelum mengalikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk p = 5, k = 2 (n = 25): τ_G(25) = (2+1)² = 9 (hingga asosiat). Untuk p = 2, k = 2 (n = 4): τ_G(4) = 2(2) + 1 = 5. Untuk p = 3, k = 2 (n = 9): τ_G(9) = 3. Latihan: Hitung τ_G(12) dan τ_G(18).</p>
  <h4>Batas Cakupan</h4><p>Sangat akurat dan mudah diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menyatukan klasifikasi Bab 9 dengan cacah pembagi.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus (k+1)² pada p = 2 (salah, karena 1+i dan 1−i asosiat!).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan hubungan τ_G(n) dengan r₂(n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Menyimpulkan hubungan τ_G(n) dengan r₂(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati kemunculan faktor 4 saat beralih dari pembagi hingga asosiat ke semua pembagi Gauss.</p>
  <h4>Poin bahasan</h4><p>Mengamati kemunculan faktor 4 saat beralih dari pembagi hingga asosiat ke semua pembagi Gauss; Selalu nyatakan jelas apakah hitungan bersifat &#x27;hingga asosiat&#x27; atau &#x27;semua elemen termasuk 4 unit&#x27;; waspadai: Mencampuradukkan angka &#x27;2 pembagi&#x27; dan &#x27;8 pembagi&#x27; tanpa keterangan asosiat.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap kelas asosiat berisi tepat 4 bilangan Gauss, total pembagi tak nol termasuk unit selalu 4·τ_G(z) (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu nyatakan jelas apakah hitungan bersifat &#x27;hingga asosiat&#x27; atau &#x27;semua elemen termasuk 4 unit&#x27;.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk z = 2 + i (prima Gauss): 2 pembagi hingga asosiat ({1, 2+i}), atau 8 pembagi total termasuk unit. Latihan: Hitung total pembagi termasuk unit untuk 1 + i.</p>
  <h4>Batas Cakupan</h4><p>Mencegah ambiguitas jumlah pembagi.</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian notasi di Bab 17–18.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan angka &#x27;2 pembagi&#x27; dan &#x27;8 pembagi&#x27; tanpa keterangan asosiat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat lonjakan faktor pada bilangan bulat kaya prima 4k + 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Mencatat lonjakan faktor pada bilangan bulat kaya prima 4k + 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa n = 65 = 5·13 memiliki 4 prima Gauss berbeda sehingga τ_G(65) = 16!</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa n = 65 = 5·13 memiliki 4 prima Gauss berbeda sehingga τ_G(65) = 16!; Hitung τ_G(5·13) = 4·4 = 16; waspadai: Mengira 65 dan 77 memiliki jumlah pembagi Gauss sama karena sama-sama perkalian 2 prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap faktor prima p ≡ 1 (mod 4) berbeda menyumbang dua prima Gauss baru sehingga melipatgandakan τ_G sebanyak 4× lipat (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ_G(5·13) = 4·4 = 16.</p>
  <h4>Contoh &amp; latihan</h4><p>Bandingkan 65 = 5·13 (τ_G = 16) terhadap 77 = 7·11 (keduanya ≡ 3 mod 4, τ_G hanya 4!). Latihan: Hitung τ_G(85) dan bandingkan dengan τ_G(33).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan kontras tajam efek mod 4.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira 65 dan 77 memiliki jumlah pembagi Gauss sama karena sama-sama perkalian 2 prima.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menaksir τ_G(15) dan τ_G(30)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan menaksir τ_G(15) dan τ_G(30).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung cacah pembagi hingga asosiat pada dua kelipatan 15.</p>
  <h4>Poin bahasan</h4><p>Menghitung cacah pembagi hingga asosiat pada dua kelipatan 15; Pecah ke tiga tipe prima (2, ≡3, ≡1) lalu kalikan nilai τ_G masing-masing; waspadai: Menghitung faktor 2 di ℤ[i] menyumbang 2 (padahal 2 = −i(1+i)² menyumbang 3!).</p>
  <h4>Definisi &amp; notasi</h4><p>15 = 3·5 memiliki τ_G = 2·4 = 8; 30 = 2·3·5 memiliki τ_G = 3·2·4 = 24 (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pecah ke tiga tipe prima (2, ≡3, ≡1) lalu kalikan nilai τ_G masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 30 = 2·3·5: 2 menyumbang (2+1)=3, 3 menyumbang 2, dan 5 menyumbang 4 ⇒ total 24 kelas asosiat pembagi! Latihan: Hitung τ_G(10) dan τ_G(20).</p>
  <h4>Batas Cakupan</h4><p>Persiapan langsung kajian kasus 15 Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menguji penguasaan rumus per tipe prima.</p>
  <h4>Kesalahan umum</h4><p>Menghitung faktor 2 di ℤ[i] menyumbang 2 (padahal 2 = −i(1+i)² menyumbang 3!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran τ_G melalui batas N(π) ≤ N(z)</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa kewajaran τ_G melalui batas N(π) ≤ N(z).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap pembagi yang dihitung tetap memiliki norma bulat yang membagi N(z).</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap pembagi yang dihitung tetap memiliki norma bulat yang membagi N(z); Gunakan cek cepat apakah τ_G(z) ≤ τ_ℤ(N(z)) (hanya tepat sama untuk tipe tertentu); waspadai: Menyimpulkan τ_G(n) selalu kurang dari atau sama dengan τ_ℤ(n²).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika z = n ∈ ℤ, norma setiap pembagi Gauss wajib membagi n² di ℤ (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan cek cepat apakah τ_G(z) ≤ τ_ℤ(N(z)) (hanya tepat sama untuk tipe tertentu).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 5 (N = 25, τ_ℤ(25) = 3): perhatikan τ_G(5) = 4 bisa lebih besar dari τ_ℤ(25) karena norma 5 terbagi dua prima berbeda (2+i dan 2−i)! Latihan: Cek ulang semua pembagi hingga asosiat dari 5 yaitu {1, 2+i, 2−i, 5}.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum perbandingan dengan keterbagian biasa Bab 17.</p>
  <h4>Keterkaitan</h4><p>Meluruskan asumsi keliru membandingkan τ_G langsung dengan τ(N).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan τ_G(n) selalu kurang dari atau sama dengan τ_ℤ(n²).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gauss dan keterbagian biasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan langsung konsep keterbagian, FPB, dan faktorisasi di dalam ℤ terhadap perluasannya di dalam ℤ[i].</p>

  <details>
  <summary><h3>A. Contoh pembanding: bila α | β di ℤ apakah berlaku di ℤ[i]?</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Contoh pembanding: bila α | β di ℤ apakah berlaku di ℤ[i]?.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap keterbagian di ℤ otomatis tetap benar di ℤ[i], dan konversnya benar untuk operand bulat.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa setiap keterbagian di ℤ otomatis tetap benar di ℤ[i], dan konversnya benar untuk operand bulat; Alasannya: jika b = a·(u + vi) dengan a, b ∈ ℤ, maka a·v = 0 memaksa v = 0 sehingga hasil baginya u ∈ ℤ; waspadai: Mengira munculnya i memungkinkan 3 membagi habis 5 di ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk a, b ∈ ℤ tak nol: a | b di ℤ ⇔ a | b di ℤ[i] (Hardy dan Wright, 2008, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alasannya: jika b = a·(u + vi) dengan a, b ∈ ℤ, maka a·v = 0 memaksa v = 0 sehingga hasil baginya u ∈ ℤ.</p>
  <h4>Contoh &amp; latihan</h4><p>Apakah 3 | 12 di ℤ[i]? Ya, 12/3 = 4 ∈ ℤ. Apakah 3 | 5 di ℤ[i]? Tidak, 5/3 bukan bulat di ℤ[i]. Latihan: Jelaskan mengapa hasil bagi dua bilangan bulat murni di ℤ[i] tak mungkin memiliki bagian imajiner tak nol.</p>
  <h4>Batas Cakupan</h4><p>Sifat konservatif keterbagian ℤ ⊂ ℤ[i].</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi Buku 01 saat berpindah ke Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Mengira munculnya i memungkinkan 3 membagi habis 5 di ℤ[i].</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa perbandingan sifat prima biasa vs prima Gauss</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa perbandingan sifat prima biasa vs prima Gauss.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum mengapa bilangan prima p di ℤ dapat tetap prima, bercabang, atau terbelah di ℤ[i].</p>
  <h4>Poin bahasan</h4><p>Merangkum mengapa bilangan prima p di ℤ dapat tetap prima, bercabang, atau terbelah di ℤ[i]; Buat tabel 3 baris: p = 2 | p ≡ 1 (mod 4) | p ≡ 3 (mod 4); waspadai: Mengira semua bilangan ganjil prima berperilaku sama di ℤ[i].</p>
  <h4>Definisi &amp; notasi</h4><p>Ketiga nasib prima rasional ditentukan tepat oleh nilai p mod 4 (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel 3 baris: p = 2 | p ≡ 1 (mod 4) | p ≡ 3 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>p = 2 → −i(1+i)² (bercabang); p = 5 → (2+i)(2−i) (terbelah); p = 7 → 7 (inersia). Latihan: Sebutkan nasib bilangan prima 23, 29, dan 31 di ℤ[i].</p>
  <h4>Batas Cakupan</h4><p>Ringkasan perbandingan utama Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemisahan prima bercabang, terbelah, dan inersia di ℤ[i] dengan teori dekomposisi ideal prima pada Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua bilangan ganjil prima berperilaku sama di ℤ[i].</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan ketertutupan jumlah dua kuadrat lewat ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Menyimpulkan ketertutupan jumlah dua kuadrat lewat ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan betapa sulitnya membuktikan identitas (a²+b²)(c²+d²) secara manual vs satu baris N(z·w) = N(z)·N(w).</p>
  <h4>Poin bahasan</h4><p>Membandingkan betapa sulitnya membuktikan identitas (a²+b²)(c²+d²) secara manual vs satu baris N(z·w) = N(z)·N(w); Tulis m = |z|² dan n = |w|², maka m·n = |z·w|² langsung berupa jumlah dua kuadrat; waspadai: Lupa memverifikasi kembali kuadrat akhir terhadap hasil kali m·n.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat multiplikatif norma ℤ[i] memberi bukti paling ringkas bahwa himpunan jumlah dua kuadrat tertutup terhadap perkalian (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis m = |z|² dan n = |w|², maka m·n = |z·w|² langsung berupa jumlah dua kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>5 = 2²+1² dan 13 = 3²+2² → 65 = |(2+i)(3+2i)|² = |4+7i|² = 4² + 7². Latihan: Hitung 5·29 = 145 sebagai jumlah dua kuadrat memakai perkalian (2+i)(5+2i).</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan manfaat nyata bekerja di ℤ[i] bahkan untuk menjawab soal murni ℤ.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Bab 3.A dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memverifikasi kembali kuadrat akhir terhadap hasil kali m·n.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hubungan FPB_ℤ(a, b) vs FPB_ℤ[i](a, b)</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat hubungan FPB_ℤ(a, b) vs FPB_ℤ[i](a, b).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan bahwa untuk dua bilangan bulat biasa a, b ∈ ℤ, FPB-nya di ℤ dan di ℤ[i] selalu berasosiat!</p>
  <h4>Poin bahasan</h4><p>Memastikan bahwa untuk dua bilangan bulat biasa a, b ∈ ℤ, FPB-nya di ℤ dan di ℤ[i] selalu berasosiat!; Hitung FPB dua bilangan bulat biasa memakai Euclidean standar Buku 01; waspadai: Mengira memecah 5 menjadi (2+i)(2−i) mengubah nilai FPB(15, 25).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena Bézout ax + by = d berlaku di ℤ ⊂ ℤ[i] dan d membagi keduanya di ℤ[i], maka FPB_ℤ[i](a, b) ~ FPB_ℤ(a, b) (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung FPB dua bilangan bulat biasa memakai Euclidean standar Buku 01.</p>
  <h4>Contoh &amp; latihan</h4><p>FPB(15, 25) = 5 di ℤ maupun di ℤ[i] (meskipun di ℤ[i] faktor 5 dipecah menjadi (2+i)(2−i), keduanya tetap bersama di 15 maupun 25!). Latihan: Tentukan FPB_ℤ[i](10, 26) dan cek apakah berasosiat dengan 2.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika kedua masukan a dan b berupa bilangan bulat biasa.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 01 Bab 5 dengan Buku 29 Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira memecah 5 menjadi (2+i)(2−i) mengubah nilai FPB(15, 25).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa persiapan kajian kasus 15</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Memeriksa persiapan kajian kasus 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan penguasaan tiga tipe prima dan faktorisasi pasangan sebelum membedah angka 15 di Bab 18.</p>
  <h4>Poin bahasan</h4><p>Memastikan penguasaan tiga tipe prima dan faktorisasi pasangan sebelum membedah angka 15 di Bab 18; Pastikan faktorisasi 15 = 3·(2+i)(2−i) siap diaudit norma dan cacah pembaginya; waspadai: Menyangka 15 bisa ditulis sebagai a² + b² karena memuat faktor prima 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Angka 15 = 3·5 adalah bilangan terkecil yang menggabungkan satu prima inersia (3) dan satu prima terbelah (5) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan faktorisasi 15 = 3·(2+i)(2−i) siap diaudit norma dan cacah pembaginya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 15, tidak ada faktor 2 sehingga tidak muncul 1+i. Latihan: Prediksi apakah 15 dapat ditulis sebagai jumlah dua kuadrat sebelum membaca Bab 18.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum kajian kasus penutup Bab 18.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyangka 15 bisa ditulis sebagai a² + b² karena memuat faktor prima 5.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus faktorisasi lima belas pada bilangan Gauss</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membedah secara utuh bilangan 15 di dalam ℤ[i]: faktorisasi prima, norma, banyak pembagi, serta bukti ketiadaan solusi a² + b² = 15.</p>

  <details>
  <summary><h3>A. Membaca data 15 dan faktorisasinya di ℤ</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data 15 dan faktorisasinya di ℤ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memulai analisis dari faktorisasi biasa 15 = 3·5 dan klasifikasi mod 4 tiap faktornya.</p>
  <h4>Poin bahasan</h4><p>Memulai analisis dari faktorisasi biasa 15 = 3·5 dan klasifikasi mod 4 tiap faktornya; Catat nilai norma target: N(15) = 15² = 225; waspadai: Langsung menganggap 15 prima di ℤ[i] atau bisa ditulis sebagai jumlah dua kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor 3 ≡ 3 (mod 4) (inersia) dan faktor 5 ≡ 1 (mod 4) (terbelah) (Rosen, 2011, Bab 11).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat nilai norma target: N(15) = 15² = 225.</p>
  <h4>Contoh &amp; latihan</h4><p>Berbeda dari 10 (= 2·5) atau 13 (prima ≡ 1 mod 4), bilangan 15 memadukan dua sifat prima ganjil yang bertolak belakang. Latihan: Bandingkan klasifikasi faktor dari 15 dengan 21 (= 3·7).</p>
  <h4>Batas Cakupan</h4><p>Lingkup tetap kajian kasus tunggal n = 15.</p>
  <h4>Keterkaitan</h4><p>Penerapan terpadu Bab 9, 10, 11, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap 15 prima di ℤ[i] atau bisa ditulis sebagai jumlah dua kuadrat.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung faktorisasi kanonik dan seluruh pembagi 15 di ℤ[i]</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Menghitung faktorisasi kanonik dan seluruh pembagi 15 di ℤ[i].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan 15 = 3·(2+i)(2−i) beserta 8 kelas asosiat pembaginya.</p>
  <h4>Poin bahasan</h4><p>Menurunkan 15 = 3·(2+i)(2−i) beserta 8 kelas asosiat pembaginya; Daftar seluruh 8 pembagi hingga asosiat memakai kombinasi eksponen {0, 1}³; waspadai: Menghitung hanya 4 pembagi (pembagi di ℤ: {1, 3, 5, 15}) dan melupakan 2±i serta 6±3i.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan e₁ = 1 (untuk 3), e₂ = 1 (untuk 2+i), dan e₃ = 1 (untuk 2−i), diperoleh τ_G(15) = 2·2·2 = 8 (hingga asosiat) (Burton, 2011, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh 8 pembagi hingga asosiat memakai kombinasi eksponen {0, 1}³.</p>
  <h4>Contoh &amp; latihan</h4><p>Delapan kelas asosiat pembagi 15 adalah: {1, 3, 2+i, 2−i, 6+3i, 6−3i, 5, 15} (total 32 pembagi jika termasuk 4 unit!). Cek bentuk kanonik kuadran pertama: 15 = −i·3·(2+i)·(1+2i). Latihan: Verifikasi perkalian balik −i·3·(2+i)·(1+2i) tepat sama dengan 15.</p>
  <h4>Batas Cakupan</h4><p>Seluruh 8 kelas asosiat dan norma diverifikasi eksak.</p>
  <h4>Keterkaitan</h4><p>Puncak penerapan Bab 4, 8, 9, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung hanya 4 pembagi (pembagi di ℤ: {1, 3, 5, 15}) dan melupakan 2±i serta 6±3i.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan bukti 15 bukan jumlah dua kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan bukti 15 bukan jumlah dua kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa tak ada satu pun dari 8 kelas pembagi yang ber-norma 15.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa tak ada satu pun dari 8 kelas pembagi yang ber-norma 15; Bandingkan pula secara modular: 15 ≡ 3 (mod 4), sedangkan a² + b² tidak pernah ≡ 3 (mod 4); waspadai: Mencoba-coba pasangan a, b lebih dari 3 meski 15 ≡ 3 (mod 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai norma kedelapan pembagi adalah {1, 9, 5, 5, 45, 45, 25, 225}; karena 15 tak tercantum (dan 3 ≡ 3 mod 4 berpangkat ganjil), persamaan a² + b² = 15 mustahil (Hardy dan Wright, 2008, Bab 15).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pula secara modular: 15 ≡ 3 (mod 4), sedangkan a² + b² tidak pernah ≡ 3 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua bukti terpisah—eksponen ganjil 3 dan kongruensi mod 4—sama-sama mengonfirmasi 15 ≠ a² + b². Latihan: Terapkan dua argumen yang sama pada n = 35.</p>
  <h4>Batas Cakupan</h4><p>Integrasi indah dua sudut pandang berbeda.</p>
  <h4>Keterkaitan</h4><p>Menguatkan Bab 3.D dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Mencoba-coba pasangan a, b lebih dari 3 meski 15 ≡ 3 (mod 4).</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas faktorisasi 15</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan ringkas faktorisasi 15.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengemas hasil norma, faktorisasi, daftar 8 pembagi, dan kesimpulan a²+b² dalam satu ringkasan padat.</p>
  <h4>Poin bahasan</h4><p>Mengemas hasil norma, faktorisasi, daftar 8 pembagi, dan kesimpulan a²+b² dalam satu ringkasan padat; Pastikan setiap angka sudah dicek ulang terhadap perkalian balik dan norma; waspadai: Menyajikan daftar faktor tanpa menuliskan bentuk wakil kuadran pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan penutup memuat 5 poin kunci: N(15) = 225, faktorisasi 3(2+i)(2−i), τ_G = 8 (32 total), FPB dengan 5 = 5, dan status bukan jumlah dua kuadrat (Niven, Zuckerman, dan Montgomery, 1991, Bab 9).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap angka sudah dicek ulang terhadap perkalian balik dan norma.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: &#x27;15 = 3·(2+i)(2−i) = −i·3·(2+i)(1+2i) memiliki 8 kelas asosiat pembagi (N ∈ {1,5,9,25,45,225}) dan tidak dapat dinyatakan sebagai a² + b².&#x27; Latihan: Tulis laporan ringkas serupa untuk n = 20.</p>
  <h4>Batas Cakupan</h4><p>Keluaran rujukan akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menutup dokumentasi kajian kasus Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan daftar faktor tanpa menuliskan bentuk wakil kuadran pertama.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi akhir dan jembatan ke Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi akhir dan jembatan ke Buku 30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 29 serta mengarahkan kelanjutan ke Buku 30 (teori gelanggang bilangan aljabar umum).</p>
  <h4>Poin bahasan</h4><p>Menutup Buku 29 serta mengarahkan kelanjutan ke Buku 30 (teori gelanggang bilangan aljabar umum); Jalankan audit akhir 3 butir: (1) N(3)·N(2+i)·N(2−i) = 9·5·5 = 225 = N(15), (2) seluruh faktor prima Gauss, (3) 15 ≡ 3 (mod 4); waspadai: Mengira seluruh metode Euclidean ℤ[i] otomatis berlaku untuk semua ℤ[√−d].</p>
  <h4>Definisi &amp; notasi</h4><p>Setelah menguasai gelanggang unik ℤ[i], kajian berikutnya meluas ke gelanggang kuadratik umum dan ideal pada Buku 30 (Silverman, 2012, Bab 25).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit akhir 3 butir: (1) N(3)·N(2+i)·N(2−i) = 9·5·5 = 225 = N(15), (2) seluruh faktor prima Gauss, (3) 15 ≡ 3 (mod 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga butir terverifikasi tepat tanpa celah. Buku 29 tuntas dan estafet berlanjut ke Buku 30 (gelanggang bilangan aljabar umum). Latihan: Sebutkan satu sifat utama ℤ[i] yang mungkin gagal di gelanggang kuadratik lain seperti ℤ[√−5].</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 29; teori gelanggang bilangan umum dibahas di Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 29 (Bilangan Gauss dan Gelanggang Z[i]) menuju Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh metode Euclidean ℤ[i] otomatis berlaku untuk semua ℤ[√−d].</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Ed. 7). McGraw-Hill.</li>
<li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Ed. 6). Oxford University Press.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Ed. 5). Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Ed. 6). Addison-Wesley. https://openlibrary.org/books/OL26384760M/Elementary_number_theory_and_its_applications_-_6._ed.</li>
<li>Silverman, J. H. (2012). <em>A Friendly Introduction to Number Theory</em> (Ed. 4). Pearson.</li>
</ul>
