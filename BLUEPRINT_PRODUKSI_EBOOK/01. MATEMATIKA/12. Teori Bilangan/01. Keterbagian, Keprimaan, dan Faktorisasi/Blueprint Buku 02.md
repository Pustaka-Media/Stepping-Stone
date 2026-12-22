<h1>Keprimaan dan Teorema Dasar Aritmatika</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> keprimaan, Teorema Dasar Aritmatika, Lemma Euclid, uji bagi hingga akar kuadrat, serta banyak pembagi; pohon faktor hitungan sekolahnya menjadi milik cabang Aritmatika Buku 12, distribusi prima lanjutan menjadi milik Buku 04, dan faktorisasi algoritmik komputasionalnya menjadi milik cabang Ilmu Komputer.</p>

<details>
<summary><h2>Bab 1: Gagasan bilangan prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun definisi formal bilangan prima dan komposit serta menjelaskan mengapa angka 1 tidak termasuk keduanya.</p>

  <details>
  <summary><h3>A. Hanya dua pembagi positif</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.1 — Hanya dua pembagi positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat keprimaan sebagai bilangan bulat p lebih dari 1 yang tepat memiliki pembagi positif {1, p}.</p>
  <h4>Poin bahasan</h4><p>Merumuskan syarat keprimaan sebagai bilangan bulat p lebih dari 1 yang tepat memiliki pembagi positif {1, p}; Hitung banyak pembagi positif τ(n): prima jika τ(n) = 2, komposit jika τ(n) ≥ 3; waspadai: Mengira setiap bilangan ganjil lebih dari 1 pasti prima (mengabaikan 9, 15, 21).</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan bulat p ≥ 2 disebut prima jika pembagi positifnya tepat dua buah, yaitu 1 dan p; selain itu bilangan bulat n ≥ 2 disebut komposit (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung banyak pembagi positif τ(n): prima jika τ(n) = 2, komposit jika τ(n) ≥ 3.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 13, pembagi positifnya hanya {1, 13} (τ = 2, prima); untuk n = 15, pembagi positifnya {1, 3, 5, 15} (τ = 4, komposit). Latihan: Tentukan banyak pembagi positif untuk 17, 19, dan 21 lalu klasifikasikan.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau bilangan bulat positif n ≥ 1.</p>
  <h4>Keterkaitan</h4><p>Meneruskan pengenalan awal Buku 01 Bab 8 ke studi keprimaan penuh Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap bilangan ganjil lebih dari 1 pasti prima (mengabaikan 9, 15, 21).</p>
  </details>

  <details>
  <summary><h3>B. Peran khusus angka 1 (unit) dan angka 2</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.2 — Peran khusus angka 1 (unit) dan angka 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa 1 bukan prima dan 2 menjadi satu-satunya bilangan prima genap.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa 1 bukan prima dan 2 menjadi satu-satunya bilangan prima genap; Periksa cepat n = 1 (unit), n = 2 (prima genap tunggal), dan n ≥ 4 genap (komposit); waspadai: Menulis 1 sebagai faktor prima pertama pada pohon faktor.</p>
  <h4>Definisi &amp; notasi</h4><p>Angka 1 dikecualikan dari bilangan prima agar faktorisasi prima bersifat tunggal; setiap bilangan genap lebih dari 2 habis dibagi 2 sehingga komposit (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa cepat n = 1 (unit), n = 2 (prima genap tunggal), dan n ≥ 4 genap (komposit).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 1 dianggap prima, maka 6 = 2·3 = 1·2·3 = 1²·2·3 memiliki tak berhingga banyak faktorisasi prima. Latihan: Jelaskan dalam dua kalimat mengapa tidak ada bilangan prima genap selain 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konsep unit pada gelanggang umum selain ℤ.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi wajib sebelum membuktikan Teorema Dasar Aritmatika di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menulis 1 sebagai faktor prima pertama pada pohon faktor.</p>
  </details>

  <details>
  <summary><h3>C. Menemukan pembagi sejati sebagai bukti komposit</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.3 — Menemukan pembagi sejati sebagai bukti komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa satu pasangan faktor n = a·b dengan 1 kurang dari a, b kurang dari n cukup untuk memastikan n komposit.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa satu pasangan faktor n = a·b dengan 1 kurang dari a, b kurang dari n cukup untuk memastikan n komposit; Cari satu faktor bulat a di antara 2 dan n − 1 yang membagi habis n; waspadai: Mencoba seluruh pembagi hingga n − 1 padahal sudah menemukan satu faktor sejati.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan n lebih dari 1 adalah komposit jika dan hanya jika dapat ditulis sebagai n = a·b dengan 1 kurang dari a ≤ b kurang dari n (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari satu faktor bulat a di antara 2 dan n − 1 yang membagi habis n.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 91 = 7·13 dengan 1 kurang dari 7, 13 kurang dari 91, bilangan 91 terbukti komposit tanpa perlu mendaftar semua pembaginya. Latihan: Buktikan bahwa 51, 57, dan 87 semuanya komposit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan bulat dua–tiga digit.</p>
  <h4>Keterkaitan</h4><p>Mengantar efisiensi uji akar kuadrat di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mencoba seluruh pembagi hingga n − 1 padahal sudah menemukan satu faktor sejati.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan status bilangan dari himpunan faktor</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.4 — Menyimpulkan status bilangan dari himpunan faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum ciri pembagi positif untuk memisahkan 1, prima, kuadrat prima, dan komposit umum.</p>
  <h4>Poin bahasan</h4><p>Merangkum ciri pembagi positif untuk memisahkan 1, prima, kuadrat prima, dan komposit umum; Gunakan klasifikasi: τ = 1 (unit 1), τ = 2 (prima), τ = 3 (kuadrat prima), τ ≥ 4 (komposit lainnya); waspadai: Menyangka 49 atau 121 prima karena tidak habis dibagi 2, 3, atau 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadrat bilangan prima p² tepat memiliki 3 pembagi positif: {1, p, p²} (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan klasifikasi: τ = 1 (unit 1), τ = 2 (prima), τ = 3 (kuadrat prima), τ ≥ 4 (komposit lainnya).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 49, pembaginya {1, 7, 49} (τ = 3) karena 49 = 7²; untuk n = 25, τ = 3. Latihan: Tentukan tiga bilangan pertama yang tepat memiliki 3 pembagi positif.</p>
  <h4>Batas Cakupan</h4><p>Pengantar klasifikasi jumlah pembagi τ(n) pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Membantu pengenalan pola pembagi sebelum Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka 49 atau 121 prima karena tidak habis dibagi 2, 3, atau 5.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memfaktorkan awal bilangan dua digit</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.5 — Latihan memfaktorkan awal bilangan dua digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan bilangan komposit kecil menjadi hasil kali faktor-faktor prima.</p>
  <h4>Poin bahasan</h4><p>Menguraikan bilangan komposit kecil menjadi hasil kali faktor-faktor prima; Bagi berulang oleh pembagi prima terkecil yang cocok sampai hasil bagi bernilai prima; waspadai: Berhenti memfaktorkan pada angka komposit seperti 9 atau 15 (misal 60 = 4·15).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bilangan komposit n ≥ 4 dapat dipecah menjadi faktor lebih kecil hingga seluruhnya prima (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi berulang oleh pembagi prima terkecil yang cocok sampai hasil bagi bernilai prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 60: 60 = 2·30 = 2·2·15 = 2²·3·5; cek balik 4·3·5 = 60. Latihan: Faktorkan 42, 54, dan 72 menjadi hasil kali prima.</p>
  <h4>Batas Cakupan</h4><p>Persiapan praktis sebelum bukti keberadaan di Bab 5.A.</p>
  <h4>Keterkaitan</h4><p>Menjembatani definisi prima dengan praktik pohon faktor Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Berhenti memfaktorkan pada angka komposit seperti 9 atau 15 (misal 60 = 4·15).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan melalui pembagi prima kecil</h3></summary>
  <p><strong>Catatan:</strong> Unit 1.6 — Memeriksa keprimaan melalui pembagi prima kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek keprimaan bilangan di bawah 100 menggunakan daftar prima kecil 2, 3, 5, 7.</p>
  <h4>Poin bahasan</h4><p>Mengecek keprimaan bilangan di bawah 100 menggunakan daftar prima kecil 2, 3, 5, 7; Uji berturut-turut keterbagian oleh 2, 3, 5, dan 7; waspadai: Lupa menguji angka 7 sehingga keliru melabeli 77 atau 91 sebagai prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n kurang dari 121, setiap bilangan komposit wajib memiliki setidaknya satu faktor prima ≤ 7 (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji berturut-turut keterbagian oleh 2, 3, 5, dan 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 97: tidak genap, 9+7 = 16 (bukan kelipatan 3), tidak berakhir 5, dan 97 = 7·13 + 6 (tidak habis dibagi 7) → 97 prima. Latihan: Tentukan mana yang prima di antara 89, 93, 95, dan 99.</p>
  <h4>Batas Cakupan</h4><p>Khusus rentang n kurang dari 121 (= 11²).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan langsung memicu pembuktian umum batas √n di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguji angka 7 sehingga keliru melabeli 77 atau 91 sebagai prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Uji keprimaan sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan batas uji pembagi ⌊√n⌋ dan mempraktikkan saringan Eratosthenes untuk bilangan kecil-sedang.</p>

  <details>
  <summary><h3>A. Mencoba pembagi hanya sampai ⌊√n⌋</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.1 — Mencoba pembagi hanya sampai ⌊√n⌋.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa tidak perlu menguji pembagi prima yang melampaui akar kuadrat n.</p>
  <h4>Poin bahasan</h4><p>Membuktikan mengapa tidak perlu menguji pembagi prima yang melampaui akar kuadrat n; Hitung batas k = ⌊√n⌋ lalu uji seluruh prima p ≤ k saja; waspadai: Berhenti sebelum ⌊√n⌋ (misal menguji 121 hanya sampai 7 dan melewatkan 11).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n komposit, maka n memiliki faktor prima p yang memenuhi p ≤ √n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung batas k = ⌊√n⌋ lalu uji seluruh prima p ≤ k saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 167, karena 12² = 144 ≤ 167 kurang dari 169 = 13², batas uji k = 12 (prima 2, 3, 5, 7, 11). Karena tak satu pun membagi 167, maka 167 prima. Latihan: Tentukan batas prima maksimum yang perlu diuji untuk n = 211 dan n = 349.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada uji bagi deterministik manual untuk n kecil-sedang.</p>
  <h4>Keterkaitan</h4><p>Memperluas pengamatan n kurang dari 121 dari Bab 1.F ke semua n.</p>
  <h4>Kesalahan umum</h4><p>Berhenti sebelum ⌊√n⌋ (misal menguji 121 hanya sampai 7 dan melewatkan 11).</p>
  </details>

  <details>
  <summary><h3>B. Menguji bilangan tiga digit secara sistematis</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.2 — Menguji bilangan tiga digit secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan saringan cepat digit (2, 3, 5) sebelum pembagian manual 7, 11, 13, 17.</p>
  <h4>Poin bahasan</h4><p>Menerapkan saringan cepat digit (2, 3, 5) sebelum pembagian manual 7, 11, 13, 17; Urutkan uji: 2 → 3 → 5 → 7 → 11 → 13 → … berhenti saat p² lebih dari n; waspadai: Mengira 143, 169, atau 221 prima karena lupa menguji prima dua digit 11 dan 13.</p>
  <h4>Definisi &amp; notasi</h4><p>Menguji hanya pembagi prima (bukan komposit seperti 4, 6, 9) memangkas langkah hitung secara tajam (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan uji: 2 → 3 → 5 → 7 → 11 → 13 → … berhenti saat p² lebih dari n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 221 (√221 ≈ 14,9): gagal 2, 3, 5, 7, 11; tepat di 13 ditemukan 221 = 13·17 (komposit!). Latihan: Uji keprimaan 203, 223, dan 247.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji probabilistik Miller-Rabin.</p>
  <h4>Keterkaitan</h4><p>Menjadi bekal latihan uji prima di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira 143, 169, atau 221 prima karena lupa menguji prima dua digit 11 dan 13.</p>
  </details>

  <details>
  <summary><h3>C. Saringan Eratosthenes untuk daftar prima hingga N</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.3 — Saringan Eratosthenes untuk daftar prima hingga N.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun seluruh bilangan prima ≤ N sekaligus dengan mencoret kelipatan tiap prima ≤ √N.</p>
  <h4>Poin bahasan</h4><p>Menyusun seluruh bilangan prima ≤ N sekaligus dengan mencoret kelipatan tiap prima ≤ √N; Tulis 2..N; untuk tiap p tak tercoret dengan p² ≤ N, coret p², p²+p, p²+2p, …; waspadai: Mencoret bilangan prima p itu sendiri alih-alih hanya kelipatan sejatinya mulai p².</p>
  <h4>Definisi &amp; notasi</h4><p>Saringan Eratosthenes mencoret kelipatan p mulai dari p² karena kelipatan lebih kecil sudah tercoret oleh prima di bawah p (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis 2..N; untuk tiap p tak tercoret dengan p² ≤ N, coret p², p²+p, p²+2p, …</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk N = 50 (√50 ≈ 7,1), cukup coret kelipatan 2, 3, 5, dan 7; yang tersisa tepat 15 bilangan prima hingga 47. Latihan: Gunakan saringan untuk mencari semua prima di antara 50 dan 80.</p>
  <h4>Batas Cakupan</h4><p>Praktis untuk rentang N ≤ 1.000 manual.</p>
  <h4>Keterkaitan</h4><p>Menyediakan daftar pembagi uji untuk faktorisasi Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mencoret bilangan prima p itu sendiri alih-alih hanya kelipatan sejatinya mulai p².</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa batas p² ≤ n saat berhenti menguji</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.4 — Memeriksa batas p² ≤ n saat berhenti menguji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti perhitungan akar kuadrat dengan uji kuadrat p² lebih dari n agar bebas salah bulatan.</p>
  <h4>Poin bahasan</h4><p>Mengganti perhitungan akar kuadrat dengan uji kuadrat p² lebih dari n agar bebas salah bulatan; Setiap kali hendak mencoba prima p baru, cek dahulu apakah p·p masih ≤ n; waspadai: Memakai tanda &#x27;&lt;&#x27; alih-alih &#x27;≤&#x27; sehingga melewatkan faktor tepat pada n = p².</p>
  <h4>Definisi &amp; notasi</h4><p>Pertidaksamaan p ≤ √n setara persis dengan p² ≤ n untuk p, n ∈ ℤ⁺ (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setiap kali hendak mencoba prima p baru, cek dahulu apakah p·p masih ≤ n.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 169: 11² = 121 ≤ 169 (masih lanjut), 13² = 169 ≤ 169 (wajib diuji!) dan ternyata 13 | 169 → komposit. Latihan: Mengapa syarat p² lebih dari n lebih aman daripada memakai aproksimasi akar kuadrat desimal?</p>
  <h4>Batas Cakupan</h4><p>Menghindari galat pembulatan saat n tepat berupa kuadrat bilangan prima.</p>
  <h4>Keterkaitan</h4><p>Menguatkan ketelitian uji batas pada Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai tanda &#x27;&lt;&#x27; alih-alih &#x27;≤&#x27; sehingga melewatkan faktor tepat pada n = p².</p>
  </details>

  <details>
  <summary><h3>E. Menguji ulang bilangan hasil faktorisasi penuh</h3></summary>
  <p><strong>Catatan:</strong> Unit 2.5 — Menguji ulang bilangan hasil faktorisasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap faktor akhir benar-benar prima menggunakan uji akar kuadrat.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap faktor akhir benar-benar prima menggunakan uji akar kuadrat; Periksa hasil kali seluruh faktor serta uji keprimaan tiap faktor terbesar; waspadai: Membiarkan faktor komposit bersembunyi seperti 91, 143, atau 253 (= 11·23).</p>
  <h4>Definisi &amp; notasi</h4><p>Faktorisasi prima hanya dianggap selesai bila seluruh faktornya lolos uji keprimaan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa hasil kali seluruh faktor serta uji keprimaan tiap faktor terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 442 = 2·221, faktor 221 masih komposit (13·17), sehingga faktorisasi akhir adalah 2·13·17. Latihan: Cek apakah 506 = 2·253 sudah selesai difaktorkan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada audit hasil faktorisasi manual.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 sebelum bahasan pasangan pembagi di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan faktor komposit bersembunyi seperti 91, 143, atau 253 (= 11·23).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Banyaknya pembagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pasangan pembagi (d, n/d), hubungan simetri terhadap √n, serta alasan mengapa hanya kuadrat sempurna yang memiliki banyak pembagi ganjil.</p>

  <details>
  <summary><h3>A. Pasangan pembagi simetris terhadap √n</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.1 — Pasangan pembagi simetris terhadap √n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa setiap pembagi d kurang dari √n selalu berpasangan unik dengan n/d lebih dari √n.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa setiap pembagi d kurang dari √n selalu berpasangan unik dengan n/d lebih dari √n; Daftar seluruh d ≤ ⌊√n⌋ yang membagi n, lalu tulis pasangannya n/d; waspadai: Menghitung pembagi tengah √n dua kali pada bilangan kuadrat sempurna.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika d | n maka n/d | n; tepat satu anggota pasangan berada di ≤ √n dan lainnya di ≥ √n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar seluruh d ≤ ⌊√n⌋ yang membagi n, lalu tulis pasangannya n/d.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 36 (√36 = 6): pasangan adalah (1, 36), (2, 18), (3, 12), (4, 9), dan (6, 6) → total 9 pembagi positif. Latihan: Susun semua pasangan pembagi untuk n = 48 dan n = 64.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pembagi positif.</p>
  <h4>Keterkaitan</h4><p>Memperjelas kembali argumen akar kuadrat Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung pembagi tengah √n dua kali pada bilangan kuadrat sempurna.</p>
  </details>

  <details>
  <summary><h3>B. Contoh pencacahan pembagi pada bilangan kuadrat vs bukan kuadrat</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.2 — Contoh pencacahan pembagi pada bilangan kuadrat vs bukan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan paritas (genap/ganjil) banyak pembagi τ(n) pada kedua jenis bilangan.</p>
  <h4>Poin bahasan</h4><p>Membandingkan paritas (genap/ganjil) banyak pembagi τ(n) pada kedua jenis bilangan; Cek apakah ada faktor kembar d = n/d; bila ada, banyak pembagi pasti ganjil; waspadai: Mengira bilangan besar pasti punya pembagi lebih banyak dari bilangan kecil (bandingkan prima 97 ber-τ = 2 vs 12 ber-τ = 6).</p>
  <h4>Definisi &amp; notasi</h4><p>τ(n) bernilai ganjil jika dan hanya jika n merupakan bilangan kuadrat sempurna (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah ada faktor kembar d = n/d; bila ada, banyak pembagi pasti ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>n = 24 bukan kuadrat → pasangan (1,24),(2,12),(3,8),(4,6) memberi τ(24) = 8 (genap); n = 25 kuadrat → (1,25),(5,5) memberi τ(25) = 3 (ganjil). Latihan: Tentukan tanpa mendaftar semua faktor apakah τ(144) dan τ(150) genap atau ganjil.</p>
  <h4>Batas Cakupan</h4><p>Pengantar awal fungsi τ(n) sebelum rumus pangkat prima di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi simetri pembagi.</p>
  <h4>Kesalahan umum</h4><p>Mengira bilangan besar pasti punya pembagi lebih banyak dari bilangan kecil (bandingkan prima 97 ber-τ = 2 vs 12 ber-τ = 6).</p>
  </details>

  <details>
  <summary><h3>C. Membatasi ukuran pasangan untuk menghindari pengulangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.3 — Membatasi ukuran pasangan untuk menghindari pengulangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan berhenti ketika d melampaui ⌊√n⌋.</p>
  <h4>Poin bahasan</h4><p>Menetapkan aturan berhenti ketika d melampaui ⌊√n⌋; Gunakan dua kolom sejajar: kolom kiri (d naik) dan kolom kanan (n/d turun); waspadai: Melompati nilai d yang kecil lalu lupa mencari pasangan besarnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pasangan pembagi sudah tercatat tepat satu kali ketika pencarian berhenti pada d = ⌊√n⌋ (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua kolom sejajar: kolom kiri (d naik) dan kolom kanan (n/d turun).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 40 (⌊√40⌋ = 6): d = 1→40, 2→20, 4→10, 5→8 (3 dan 6 tidak membagi) → 8 pembagi {1, 2, 4, 5, 8, 10, 20, 40}. Latihan: Gunakan metode dua kolom untuk n = 56.</p>
  <h4>Batas Cakupan</h4><p>Penerapan praktis untuk bilangan kecil.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi langsung sebelum Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melompati nilai d yang kecil lalu lupa mencari pasangan besarnya.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan batas maksimum τ(n) sederhana</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.4 — Menyimpulkan batas maksimum τ(n) sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bahwa bilangan komposit n selalu memiliki τ(n) ≥ 3 dan paling banyak 2·⌊√n⌋.</p>
  <h4>Poin bahasan</h4><p>Memahami bahwa bilangan komposit n selalu memiliki τ(n) ≥ 3 dan paling banyak 2·⌊√n⌋; Gunakan batas kasar 2·⌊√n⌋ untuk memeriksa kewajaran hasil cacah τ(n); waspadai: Menerima klaim τ(36) = 15 tanpa menyadari batas atas 2√36 = 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena setiap d ∈ {1, …, ⌊√n⌋} paling banyak menyumbang 2 pembagi (d dan n/d), berlaku τ(n) ≤ 2·√n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan batas kasar 2·⌊√n⌋ untuk memeriksa kewajaran hasil cacah τ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 36, batas atas 2·6 = 12 dan nilai aktual τ(36) = 9 ≤ 12. Latihan: Cek batas atas 2·⌊√n⌋ untuk n = 100 dan hitung nilai aktual τ(100).</p>
  <h4>Batas Cakupan</h4><p>Batas elementer tanpa teori orde asimtotik.</p>
  <h4>Keterkaitan</h4><p>Membantu pemeriksaan kewajaran pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerima klaim τ(36) = 15 tanpa menyadari batas atas 2√36 = 12.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hubungan awal dengan faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 3.5 — Mencatat hubungan awal dengan faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati bagaimana pangkat dalam faktorisasi prima menentukan nilai τ(n).</p>
  <h4>Poin bahasan</h4><p>Mengamati bagaimana pangkat dalam faktorisasi prima menentukan nilai τ(n); Hitung τ untuk beberapa pangkat prima (2¹, 2², 2³, 3²) guna melihat pola k + 1; waspadai: Mengira τ(pᵏ) = k dan lupa menghitung pembagi 1 (= p⁰).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk p prima, pembagi pᵏ adalah {1, p, p², …, pᵏ} sehingga τ(pᵏ) = k + 1 (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung τ untuk beberapa pangkat prima (2¹, 2², 2³, 3²) guna melihat pola k + 1.</p>
  <h4>Contoh &amp; latihan</h4><p>τ(2³) = τ(8) = 4 ({1,2,4,8}); τ(3²) = τ(9) = 3 ({1,3,9}); τ(2³·3²) = τ(72) = 4·3 = 12. Latihan: Prediksi τ(5³) dan τ(2²·5¹).</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju rumus umum τ(n) di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 sebelum pembuktian Lemma Euclid di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira τ(pᵏ) = k dan lupa menghitung pembagi 1 (= p⁰).</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Lemma Euclid</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan Lemma Euclid—bila p prima membagi a·b maka p | a atau p | b—yang menjadi kunci mutlak ketunggalan faktorisasi.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti Lemma Euclid</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.1 — Pernyataan dan bukti Lemma Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa bilangan prima p yang membagi hasil kali a·b wajib membagi sedikitnya satu faktornya.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa bilangan prima p yang membagi hasil kali a·b wajib membagi sedikitnya satu faktornya; Bukti: andaikan p ∤ a; karena p prima maka FPB(p, a) = 1; oleh Bézout p·x + a·y = 1, kalikan b menjadi p·b·x + (a·b)·y = b; karena p | p·b·x dan p | a·b, maka p | b; waspadai: Menerapkan Lemma Euclid pada pembagi komposit (misal 6 | 4·9 ⇒ 6 | 4 atau 6 | 9 — salah!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p prima dan p | a·b, maka p | a atau p | b (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bukti: andaikan p ∤ a; karena p prima maka FPB(p, a) = 1; oleh Bézout p·x + a·y = 1, kalikan b menjadi p·b·x + (a·b)·y = b; karena p | p·b·x dan p | a·b, maka p | b.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 7 | (14·19) dan 7 prima, pasti 7 | 14 atau 7 | 19 (nyatanya 7 | 14). Latihan: Gunakan bukti yang sama untuk menyimpulkan 11 | c jika 11 | (25·c).</p>
  <h4>Batas Cakupan</h4><p>Berlaku tepat untuk p bilangan prima.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung identitas Bézout dari Buku 01 Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan Lemma Euclid pada pembagi komposit (misal 6 | 4·9 ⇒ 6 | 4 atau 6 | 9 — salah!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh perluasan pada hasil kali tiga faktor atau lebih</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.2 — Contoh perluasan pada hasil kali tiga faktor atau lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan lewat pengulangan langkah bahwa bila p | a₁·a₂·…·aₖ maka p membagi salah satu aᵢ.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan lewat pengulangan langkah bahwa bila p | a₁·a₂·…·aₖ maka p membagi salah satu aᵢ; Kelompokkan menjadi p | a₁·(a₂·…·aₖ), lalu terapkan Lemma Euclid berulang; waspadai: Mengira p harus membagi tepat satu faktor saja (padahal bisa lebih dari satu, misal 3 | 6·9).</p>
  <h4>Definisi &amp; notasi</h4><p>Perluasan Lemma Euclid berlaku untuk setiap hasil kali terhingga faktor bulat (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan menjadi p | a₁·(a₂·…·aₖ), lalu terapkan Lemma Euclid berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika prima 5 | (7·12·15·8), karena 5 ∤ 7, 5 ∤ 12, dan 5 ∤ 8, maka 5 wajib membagi 15. Latihan: Tunjukkan bahwa jika p | aᵏ (p prima, k ≥ 1), maka p | a.</p>
  <h4>Batas Cakupan</h4><p>Prasyarat langsung pembuktian ketunggalan faktorisasi Bab 5.B.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kasus 2 faktor dengan hasil kali umum.</p>
  <h4>Kesalahan umum</h4><p>Mengira p harus membagi tepat satu faktor saja (padahal bisa lebih dari satu, misal 3 | 6·9).</p>
  </details>

  <details>
  <summary><h3>C. Akibat khusus bila prima p membagi hasil kali prima q₁·…·qᵣ</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.3 — Akibat khusus bila prima p membagi hasil kali prima q₁·…·qᵣ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan p harus sama persis dengan salah satu qⱼ.</p>
  <h4>Poin bahasan</h4><p>Menyimpulkan p harus sama persis dengan salah satu qⱼ; Dari p | qⱼ dan keduanya prima (pembagi positif qⱼ hanya 1 dan qⱼ), p dipaksa sama dengan qⱼ; waspadai: Lupa syarat qⱼ harus prima saat menyimpulkan p = qⱼ.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p, q₁, …, qᵣ semuanya prima dan p | q₁·…·qᵣ, maka p = qⱼ untuk suatu j (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari p | qⱼ dan keduanya prima (pembagi positif qⱼ hanya 1 dan qⱼ), p dipaksa sama dengan qⱼ.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika prima p membagi 3·5·11, satu-satunya nilai p yang mungkin adalah 3, 5, atau 11. Latihan: Tentukan semua bilangan prima p yang membagi 2³·7².</p>
  <h4>Batas Cakupan</h4><p>Langkah inti yang langsung dipakai dalam pembuktian Teorema Dasar Aritmatika.</p>
  <h4>Keterkaitan</h4><p>Jembatan paling penting menuju Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat qⱼ harus prima saat menyimpulkan p = qⱼ.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan kasus gagal ketika pembagi bukan prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.4 — Membandingkan kasus gagal ketika pembagi bukan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan contoh tandingan untuk menegaskan bahwa sifat keprimaan p tidak bisa dihapus.</p>
  <h4>Poin bahasan</h4><p>Memperlihatkan contoh tandingan untuk menegaskan bahwa sifat keprimaan p tidak bisa dihapus; Pilih faktor sejati m = r·s sebagai contoh tandingan instan; waspadai: Menyamakan &#x27;p prima&#x27; dengan &#x27;p ganjil&#x27; (contoh tandingan: 9 ganjil tetapi 9 | 3·6).</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap bilangan komposit m = r·s (1 kurang dari r, s kurang dari m) menyangkal sifat Lemma Euclid karena m | r·s tetapi m ∤ r dan m ∤ s (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih faktor sejati m = r·s sebagai contoh tandingan instan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk m = 12 = 3·4: jelas 12 | (3·4), tetapi 12 ∤ 3 dan 12 ∤ 4. Latihan: Buat contoh tandingan serupa untuk m = 10 dan m = 15.</p>
  <h4>Batas Cakupan</h4><p>Memperkuat pembedaan tajam antara prima dan komposit.</p>
  <h4>Keterkaitan</h4><p>Melengkapi bahasan kesalahan umum Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan &#x27;p prima&#x27; dengan &#x27;p ganjil&#x27; (contoh tandingan: 9 ganjil tetapi 9 | 3·6).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menggunakan Lemma Euclid untuk menyederhanakan bukti</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.5 — Latihan menggunakan Lemma Euclid untuk menyederhanakan bukti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan akibat p | aᵏ ⇒ p | a untuk membuktikan irasionalitas √2 atau √p.</p>
  <h4>Poin bahasan</h4><p>Menerapkan akibat p | aᵏ ⇒ p | a untuk membuktikan irasionalitas √2 atau √p; Gunakan kontradiksi pada pecahan paling sederhana a/b; waspadai: Lupa menyatakan asumsi awal pecahan sudah disederhanakan (FPB(a, b) = 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika √p = a/b (FPB(a, b) = 1), maka a² = p·b² ⇒ p | a² ⇒ p | a ⇒ p | b, bertentangan dengan FPB(a, b) = 1 (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kontradiksi pada pecahan paling sederhana a/b.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada p = 3: a² = 3b² → 3 | a → a = 3k → 9k² = 3b² → b² = 3k² → 3 | b (kontradiksi). Latihan: Buktikan dengan alur yang sama bahwa √5 tidak rasional.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi klasik elegan dari Lemma Euclid.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan teori keterbagian pada bilangan real.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyatakan asumsi awal pecahan sudah disederhanakan (FPB(a, b) = 1).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa syarat sebelum menerapkan pencoretan faktor</h3></summary>
  <p><strong>Catatan:</strong> Unit 4.6 — Memeriksa syarat sebelum menerapkan pencoretan faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kembali syarat FPB(p, a) = 1 pada setiap penggunaan Lemma Euclid.</p>
  <h4>Poin bahasan</h4><p>Menguji kembali syarat FPB(p, a) = 1 pada setiap penggunaan Lemma Euclid; Pastikan salah satu kondisi terpenuhi: c prima dan c ∤ a, ATAU FPB(c, a) = 1; waspadai: Menolak menyimpulkan 8 | b dari 8 | 21b hanya karena 8 bukan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Versi umum Lemma Euclid berbunyi: jika c | a·b dan FPB(c, a) = 1, maka c | b (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan salah satu kondisi terpenuhi: c prima dan c ∤ a, ATAU FPB(c, a) = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 8 | (21·b), karena FPB(8, 21) = 1 maka pasti 8 | b meskipun 8 komposit! Latihan: Tentukan nilai terkecil b positif sehingga 9 | (15·b).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 4 sebelum merumuskan Teorema Dasar Aritmatika di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aturan pembatalan koprima Buku 01 Bab 7.F dengan Lemma Euclid.</p>
  <h4>Kesalahan umum</h4><p>Menolak menyimpulkan 8 | b dari 8 | 21b hanya karena 8 bukan prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Teorema dasar aritmatika</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan dua bagian Teorema Dasar Aritmatika: keberadaan faktorisasi prima dan ketunggalan susunan faktor prima (hingga urutan).</p>

  <details>
  <summary><h3>A. Bukti keberadaan faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.1 — Bukti keberadaan faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap bilangan bulat n ≥ 2 dapat ditulis sebagai hasil kali satu atau lebih bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa setiap bilangan bulat n ≥ 2 dapat ditulis sebagai hasil kali satu atau lebih bilangan prima; Catatan: bila n sendiri prima, ia dianggap hasil kali 1 bilangan prima; waspadai: Mengira faktorisasi berarti selalu minimal harus ada 2 faktor berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan prinsip bilangan terkecil (well-ordering), jika ada n ≥ 2 yang tidak bisa difaktorkan menjadi prima, ambil yang terkecil m; m pasti komposit m = a·b dengan 1 kurang dari a, b kurang dari m, kontradiksi (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catatan: bila n sendiri prima, ia dianggap hasil kali 1 bilangan prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 120: 120 = 8·15 = 2³·3·5; untuk n = 17: 17 sendiri prima. Latihan: Tuliskan langkah pemecahan rekursif dari 90 hingga seluruh faktornya prima.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau bilangan bulat n ≥ 2.</p>
  <h4>Keterkaitan</h4><p>Memakai konsep komposit Bab 1.C secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktorisasi berarti selalu minimal harus ada 2 faktor berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Bukti ketunggalan faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.2 — Bukti ketunggalan faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa dua faktorisasi prima dari bilangan n yang sama wajib memiliki himpunan prima dan pangkat yang identik.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa dua faktorisasi prima dari bilangan n yang sama wajib memiliki himpunan prima dan pangkat yang identik; Gunakan penulisan kanonik n = p₁^(e₁)·p₂^(e₂)·…·pₖ^(eₖ) dengan p₁ kurang dari p₂ kurang dari … kurang dari pₖ; waspadai: Mencampuradukkan perbedaan urutan (2·3 vs 3·2) sebagai dua faktorisasi berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n = p₁·…·pᵣ = q₁·…·qₛ (keduanya diurutkan naik), Lemma Euclid memaksa p₁ = qⱼ; dengan membatalkan keduanya secara berulang diperoleh r = s dan pᵢ = qᵢ (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan penulisan kanonik n = p₁^(e₁)·p₂^(e₂)·…·pₖ^(eₖ) dengan p₁ kurang dari p₂ kurang dari … kurang dari pₖ.</p>
  <h4>Contoh &amp; latihan</h4><p>Baik dipecah lewat 36 = 4·9 maupun 36 = 6·6, keduanya berujung tepat ke bentuk kanonik 2²·3². Latihan: Tunjukkan dua cara pohon faktor berbeda untuk 72 yang menghasilkan bentuk kanonik sama.</p>
  <h4>Batas Cakupan</h4><p>Ketunggalan berlaku di ℤ⁺; domain lain seperti ℤ[√−5] tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Puncak penggunaan Lemma Euclid dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan perbedaan urutan (2·3 vs 3·2) sebagai dua faktorisasi berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Menuliskan bentuk kanonik berpangkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.3 — Menuliskan bentuk kanonik berpangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan hasil faktorisasi prima dalam urutan prima menaik dengan eksponen positif.</p>
  <h4>Poin bahasan</h4><p>Menyajikan hasil faktorisasi prima dalam urutan prima menaik dengan eksponen positif; Urutkan prima dari terkecil ke terbesar dan gabungkan faktor kembar; waspadai: Menulis pangkat nol seperti 2²·3⁰·5¹ di dalam bentuk kanonik baku.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik merangkum seluruh faktor prima sama ke dalam notasi eksponen pᵢ^(eᵢ) (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan prima dari terkecil ke terbesar dan gabungkan faktor kembar.</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk kanonik 360 = 2^3·3^2·5; 420 = 2^2·3·5·7; 1.000 = 2^3·5^3. Latihan: Ubah 2·5·2·3·5·2 menjadi bentuk kanonik rapi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada standar penulisan seragam.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh Bab 6, 7, 8, dan 16.</p>
  <h4>Kesalahan umum</h4><p>Menulis pangkat nol seperti 2²·3⁰·5¹ di dalam bentuk kanonik baku.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa keabsahan klaim faktorisasi ganda</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.4 — Memeriksa keabsahan klaim faktorisasi ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji apakah dua representasi yang terlihat berbeda sebenarnya menyembunyikan faktor komposit.</p>
  <h4>Poin bahasan</h4><p>Menguji apakah dua representasi yang terlihat berbeda sebenarnya menyembunyikan faktor komposit; Periksa keprimaan setiap faktor pada kedua sisi; waspadai: Menganggap hasil kali dua bilangan koprima sudah merupakan faktorisasi prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua uraian berbeda dari bilangan n yang sama pasti setidaknya satu memuat faktor bukan prima (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa keprimaan setiap faktor pada kedua sisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila seseorang menulis 30 = 2·15 dan 30 = 6·5, keduanya bukan faktorisasi prima karena 15 dan 6 masih komposit; saat dipecah tuntas keduanya menjadi 2·3·5. Latihan: Periksa klaim 100 = 4·25 vs 100 = 2·50.</p>
  <h4>Batas Cakupan</h4><p>Latihan cepat memahami makna ketunggalan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan dua faktorisasi pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil kali dua bilangan koprima sudah merupakan faktorisasi prima.</p>
  </details>

  <details>
  <summary><h3>E. Menguji ulang keprimaan seluruh basis kanonik</h3></summary>
  <p><strong>Catatan:</strong> Unit 5.5 — Menguji ulang keprimaan seluruh basis kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada basis komposit yang tertinggal di bentuk p₁^(e₁)·…·pₖ^(eₖ).</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada basis komposit yang tertinggal di bentuk p₁^(e₁)·…·pₖ^(eₖ); Lakukan uji 3 syarat tersebut setiap selesai memfaktorkan bilangan besar; waspadai: Lupa menyederhanakan 4² menjadi 2⁴ atau 9² menjadi 3⁴.</p>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kanonik sah hanya bila (1) hasil kalinya tepat sama dengan n, (2) semua pᵢ prima berbeda, dan (3) semua eᵢ ≥ 1 (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji 3 syarat tersebut setiap selesai memfaktorkan bilangan besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Bentuk 3·11² = 363 memenuhi 3 syarat (3 dan 11 prima, hasil kali 3·121 = 363). Sebaliknya 3·9² tidak sah karena 9 komposit (seharusnya 3⁵). Latihan: Audit klaim 2·9·13 = 234.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 sebelum praktik faktorisasi Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kendali mutu seluruh soal Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyederhanakan 4² menjadi 2⁴ atau 9² menjadi 3⁴.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Faktorisasi contoh bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis memfaktorkan bilangan kecil, sedang, serta pemeriksaan silang hasil perkalian balik.</p>

  <details>
  <summary><h3>A. Faktorisasi bilangan kecil (kurang dari 100)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.1 — Faktorisasi bilangan kecil (kurang dari 100).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih dekomposisi cepat bilangan dua digit menjadi bentuk kanonik.</p>
  <h4>Poin bahasan</h4><p>Melatih dekomposisi cepat bilangan dua digit menjadi bentuk kanonik; Bagi berulang oleh 2 sampai ganjil, lalu oleh 3, 5, dan 7; waspadai: Berhenti pada 9 atau 25 tanpa memecahnya menjadi 3² atau 5².</p>
  <h4>Definisi &amp; notasi</h4><p>Memulai dari prima terkecil (2, 3, 5, 7) menghasilkan urutan kanonik langsung tanpa perlu mengurutkan ulang (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi berulang oleh 2 sampai ganjil, lalu oleh 3, 5, dan 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 48 = 2^4·3; 63 = 3^2·7; 84 = 2^2·3·7; 96 = 2^5·3. Latihan: Faktorkan 56, 75, 78, dan 98.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan bulat positif di bawah 100.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 5.C.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada 9 atau 25 tanpa memecahnya menjadi 3² atau 5².</p>
  </details>

  <details>
  <summary><h3>B. Faktorisasi bilangan sedang (100 hingga 1.000)</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.2 — Faktorisasi bilangan sedang (100 hingga 1.000).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan bilangan tiga digit menggunakan uji pembagi hingga ⌊√sisa⌋.</p>
  <h4>Poin bahasan</h4><p>Memfaktorkan bilangan tiga digit menggunakan uji pembagi hingga ⌊√sisa⌋; Perbarui nilai n menjadi n/p setelah tiap pembagian berhasil dan lanjutkan dari prima p terakhir; waspadai: Mengulang kembali pengujian dari 2 setelah bilangan sisa sudah jelas ganjil.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap kali faktor prima p ditemukan, batas akar kuadrat langsung menyusut ke √(n/p) sehingga langkah menjadi jauh lebih pendek (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui nilai n menjadi n/p setelah tiap pembagian berhasil dan lanjutkan dari prima p terakhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh 396: ÷2→198, ÷2→99, ÷3→33, ÷3→11 (prima) ⇒ 396 = 2^2·3^2·11. Contoh 525: ÷3→175, ÷5→35, ÷5→7 ⇒ 525 = 3·5^2·7. Latihan: Faktorkan 280, 450, dan 630.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk faktorisasi manual 3–4 digit.</p>
  <h4>Keterkaitan</h4><p>Menggunakan efisiensi batas √n dari Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Mengulang kembali pengujian dari 2 setelah bilangan sisa sudah jelas ganjil.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan perkalian balik bertahap</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.3 — Memeriksa hasil dengan perkalian balik bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi akurasi bentuk kanonik dengan mengalikan kembali seluruh faktor berpangkat.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi akurasi bentuk kanonik dengan mengalikan kembali seluruh faktor berpangkat; Hitung nilai tiap pᵢ^(eᵢ) dahulu, lalu kalikan berpasangan agar mudah dicek; waspadai: Salah menjumlahkan pangkat saat mengalikan balik (misal menghitung 2³ sebagai 6).</p>
  <h4>Definisi &amp; notasi</h4><p>Perkalian balik wajib mengembalikan persis bilangan asal n tanpa selisih (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai tiap pᵢ^(eᵢ) dahulu, lalu kalikan berpasangan agar mudah dicek.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 396 = 2²·3²·11: 2² = 4, 3² = 9, 4·9 = 36, 36·11 = 396. Tepat! Latihan: Verifikasi apakah 2³·3·7² sama dengan 1.176.</p>
  <h4>Batas Cakupan</h4><p>Standar cek akhir untuk setiap soal faktorisasi.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada pengisian tabel Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Salah menjumlahkan pangkat saat mengalikan balik (misal menghitung 2³ sebagai 6).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan pola faktorisasi bilangan berujung nol</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.4 — Menyimpulkan pola faktorisasi bilangan berujung nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan faktor 10 = 2·5 untuk mempercepat faktorisasi kelipatan 10, 100, dan 1.000.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan faktor 10 = 2·5 untuk mempercepat faktorisasi kelipatan 10, 100, dan 1.000; Pisahkan 10ᵏ = 2ᵏ·5ᵏ terlebih dahulu, lalu faktorkan bagian depannya saja; waspadai: Lupa menggabungkan pangkat 2 dari bagian depan dengan 2ᵏ dari faktor 10ᵏ.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap angka nol di akhir bilangan desimal menyumbang tepat satu faktor 2 dan satu faktor 5 (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan 10ᵏ = 2ᵏ·5ᵏ terlebih dahulu, lalu faktorkan bagian depannya saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 1.200 = 12·100 = (2²·3)·(2²·5²) = 2^4·3·5^2. Latihan: Faktorkan cepat 700, 1.500, dan 2.400 memakai pemisahan 10ᵏ.</p>
  <h4>Batas Cakupan</h4><p>Trik khusus kelipatan 10.</p>
  <h4>Keterkaitan</h4><p>Membantu mengerjakan latihan bilangan besar di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggabungkan pangkat 2 dari bagian depan dengan 2ᵏ dari faktor 10ᵏ.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat langkah pembagian berulang dalam tabel vertikal</h3></summary>
  <p><strong>Catatan:</strong> Unit 6.5 — Mencatat langkah pembagian berulang dalam tabel vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata letak pembagian berulang dua kolom agar rapi dan mudah ditelusuri.</p>
  <h4>Poin bahasan</h4><p>Menyusun tata letak pembagian berulang dua kolom agar rapi dan mudah ditelusuri; Kolom kiri berisi prima pembagi; kolom kanan berisi hasil bagi hingga tepat menyisakan 1; waspadai: Lupa menuliskan faktor prima terakhir saat hasil bagi menyisakan bilangan prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Format tangga/tabel vertikal meminimalkan kesalahan kehilangan satu faktor saat menyalin ulang (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kolom kiri berisi prima pembagi; kolom kanan berisi hasil bagi hingga tepat menyisakan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangga 180: 180|2 → 90|2 → 45|3 → 15|3 → 5|5 → 1 ⇒ 2^2·3^2·5. Latihan: Buat tangga pembagian untuk 252 dan 315.</p>
  <h4>Batas Cakupan</h4><p>Alternatif visual bersih selain pohon faktor Bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 sebelum pembandingan dua faktorisasi Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa menuliskan faktor prima terakhir saat hasil bagi menyisakan bilangan prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Membandingkan dua faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan ketunggalan Teorema Dasar Aritmatika untuk membandingkan pangkat prima, menguji keterbagian, dan menghitung FPB/KPK.</p>

  <details>
  <summary><h3>A. Menentukan syarat keterbagian a | b dari pangkat prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.1 — Menentukan syarat keterbagian a | b dari pangkat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa a | b jika dan hanya jika pangkat tiap prima di a tidak melebihi pangkatnya di b.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa a | b jika dan hanya jika pangkat tiap prima di a tidak melebihi pangkatnya di b; Bandingkan eksponen tiap bilangan prima satu per satu; waspadai: Mengira satu pangkat yang lebih besar (3³ lebih dari 3²) menutupi pangkat prima lain yang kurang (2² kurang dari 2³).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a = ∏ pᵢ^(αᵢ) dan b = ∏ pᵢ^(βᵢ) (dengan eksponen 0 diizinkan), maka a | b ⇔ αᵢ ≤ βᵢ untuk semua i (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan eksponen tiap bilangan prima satu per satu.</p>
  <h4>Contoh &amp; latihan</h4><p>a = 2²·3·5 = 60 dan b = 2³·3²·5·7 = 2.520: karena 2≤3, 1≤2, 1≤1, 0≤1, maka 60 | 2.520 benar! Latihan: Uji apakah 2³·3² membagi 2²·3³·5.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung ketunggalan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu pangkat yang lebih besar (3³ lebih dari 3²) menutupi pangkat prima lain yang kurang (2² kurang dari 2³).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung FPB dan KPK lewat eksponen min dan max</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.2 — Menghitung FPB dan KPK lewat eksponen min dan max.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan FPB dan KPK secara instan dari bentuk kanonik dua bilangan.</p>
  <h4>Poin bahasan</h4><p>Menemukan FPB dan KPK secara instan dari bentuk kanonik dua bilangan; Ambil eksponen terkecil untuk FPB dan eksponen terbesar untuk KPK di setiap prima yang muncul; waspadai: Tertukar memakai max untuk FPB dan min untuk KPK.</p>
  <h4>Definisi &amp; notasi</h4><p>FPB(a, b) = ∏ pᵢ^(min(αᵢ, βᵢ)) dan KPK(a, b) = ∏ pᵢ^(max(αᵢ, βᵢ)) (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil eksponen terkecil untuk FPB dan eksponen terbesar untuk KPK di setiap prima yang muncul.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 360 = 2^3·3^2·5 dan 540 = 2^2·3^3·5: FPB = 2²·3²·5 = 180; KPK = 2³·3³·5 = 1.080. Latihan: Tentukan FPB dan KPK dari 2³·3·7 dan 2·3²·5.</p>
  <h4>Batas Cakupan</h4><p>Langsung bekerja pula untuk tiga bilangan atau lebih.</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode Euclidean Buku 01 Bab 5–6 dan menjadi dasar kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tertukar memakai max untuk FPB dan min untuk KPK.</p>
  </details>

  <details>
  <summary><h3>C. Menyamakan eksponen untuk mencari variabel pangkat</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.3 — Menyamakan eksponen untuk mencari variabel pangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan soal seperti &#x27;tentukan nilai k terkecil agar 72·k merupakan kuadrat sempurna&#x27;.</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan soal seperti &#x27;tentukan nilai k terkecil agar 72·k merupakan kuadrat sempurna&#x27;; Faktorkan n lalu lengkapi setiap eksponen ganjil dengan +1 (untuk kuadrat) atau kelipatan 3 (untuk kubik); waspadai: Mengira harus mengalikan seluruh bilangan 72 dengan 72 lagi agar jadi kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan n adalah kuadrat sempurna jika dan hanya jika seluruh eksponen primanya genap (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan n lalu lengkapi setiap eksponen ganjil dengan +1 (untuk kuadrat) atau kelipatan 3 (untuk kubik).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena 72 = 2^3·3^2, eksponen 2 ganjil (3) sedangkan 3 genap (2); cukup kalikan k = 2 sehingga 72·2 = 144 = 12². Latihan: Tentukan k positif terkecil agar 180·k menjadi kuadrat sempurna dan m terkecil agar 180·m menjadi kubik sempurna.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan langsung ketunggalan pangkat prima.</p>
  <h4>Kesalahan umum</h4><p>Mengira harus mengalikan seluruh bilangan 72 dengan 72 lagi agar jadi kuadrat.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil kesamaan pangkat prima dua ruas</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.4 — Memeriksa hasil kesamaan pangkat prima dua ruas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa bila a² = b² (a, b ∈ ℤ⁺) maka seluruh eksponen prima a dan b identik.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa bila a² = b² (a, b ∈ ℤ⁺) maka seluruh eksponen prima a dan b identik; Sama-ratakan eksponen tiap bilangan prima di sisi kiri dan sisi kanan persamaan; waspadai: Menyamakan eksponen ketika basisnya belum prima (misal 4ˣ = 2⁴ memberi x = 2, bukan x = 4).</p>
  <h4>Definisi &amp; notasi</h4><p>Dari p₁^(2α₁)… = p₁^(2β₁)…, ketunggalan faktorisasi memaksa 2αᵢ = 2βᵢ ⇒ αᵢ = βᵢ sehingga a = b (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sama-ratakan eksponen tiap bilangan prima di sisi kiri dan sisi kanan persamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 2ˣ·3ʸ = 2³·3⁵, maka pasti x = 3 dan y = 5. Latihan: Tentukan x, y, z jika 2ˣ·3ʸ·5ᶻ = 360.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila basis di kedua sisi sudah berupa prima berbeda.</p>
  <h4>Keterkaitan</h4><p>Dasar pembuktian ketidakadaan solusi bulat pada beberapa persamaan pangkat.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan eksponen ketika basisnya belum prima (misal 4ˣ = 2⁴ memberi x = 2, bukan x = 4).</p>
  </details>

  <details>
  <summary><h3>E. Latihan menghitung banyak nol di akhir n!</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.5 — Latihan menghitung banyak nol di akhir n!.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan perbandingan pangkat 2 dan 5 pada faktorial untuk menemukan jumlah nol di ekor n!.</p>
  <h4>Poin bahasan</h4><p>Menggunakan perbandingan pangkat 2 dan 5 pada faktorial untuk menemukan jumlah nol di ekor n!; Hitung e₅(n!) = ⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + … hingga hasil bagi 0; waspadai: Lupa menambahkan suku ⌊n/25⌋ ketika n ≥ 25 (contoh: 25 = 5² menyumbang dua faktor 5!).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena faktor 2 selalu lebih banyak daripada faktor 5 dalam n!, jumlah nol akhir ditentukan tepat oleh pangkat prima 5 (Rumus Legendre) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung e₅(n!) = ⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + … hingga hasil bagi 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 30!: ⌊30/5⌋ + ⌊30/25⌋ = 6 + 1 = 7 buah nol di akhir 30!. Latihan: Hitung jumlah nol di akhir 50! dan 100!.</p>
  <h4>Batas Cakupan</h4><p>Aplikasi klasik perbandingan pangkat prima.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman faktor 10 = 2·5 dari Bab 6.D.</p>
  <h4>Kesalahan umum</h4><p>Lupa menambahkan suku ⌊n/25⌋ ketika n ≥ 25 (contoh: 25 = 5² menyumbang dua faktor 5!).</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan pasangan koprima lewat faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 7.6 — Memeriksa keprimaan pasangan koprima lewat faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan FPB(a, b) = 1 secara visual dengan memeriksa tidak adanya prima yang sama.</p>
  <h4>Poin bahasan</h4><p>Menentukan FPB(a, b) = 1 secara visual dengan memeriksa tidak adanya prima yang sama; Bandingkan daftar basis prima a dan b; jika irisannya kosong maka keduanya koprima; waspadai: Mengira dua bilangan ganjil selalu memiliki himpunan faktor prima saling lepas.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua bilangan bulat positif koprima jika dan hanya jika himpunan faktor prima keduanya saling lepas (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daftar basis prima a dan b; jika irisannya kosong maka keduanya koprima.</p>
  <h4>Contoh &amp; latihan</h4><p>a = 2³·5 = 40 dan b = 3²·7 = 63 tidak berbagi satu pun prima → FPB(40, 63) = 1. Latihan: Cek apakah 2²·11 dan 3·7·11 koprima.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 sebelum menghitung semua pembagi di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali konsep koprima Buku 01 Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua bilangan ganjil selalu memiliki himpunan faktor prima saling lepas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bentuk faktorisasi dan pembagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus umum banyak pembagi τ(n) dan jumlah pembagi σ(n) langsung dari bentuk kanonik prima.</p>

  <details>
  <summary><h3>A. Menyusun semua pembagi dari kombinasi eksponen</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.1 — Menyusun semua pembagi dari kombinasi eksponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangkitkan seluruh pembagi positif n tanpa satu pun terlewat.</p>
  <h4>Poin bahasan</h4><p>Membangkitkan seluruh pembagi positif n tanpa satu pun terlewat; Pilih tiap eksponen aᵢ secara bebas dari {0, 1, …, eᵢ} menggunakan tabel atau diagram pohon; waspadai: Melewatkan pilihan eksponen aᵢ = 0 sehingga pembagi 1 atau kelipatan murni prima lain hilang.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap pembagi positif dari n = p₁^(e₁)·…·pₖ^(eₖ) berbentuk d = p₁^(a₁)·…·pₖ^(aₖ) dengan 0 ≤ aᵢ ≤ eᵢ (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tiap eksponen aᵢ secara bebas dari {0, 1, …, eᵢ} menggunakan tabel atau diagram pohon.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 12 = 2²·3¹: pilih a₁ ∈ {0,1,2} dan a₂ ∈ {0,1} → 2⁰3⁰=1, 2¹3⁰=2, 2²3⁰=4, 2⁰3¹=3, 2¹3¹=6, 2²3¹=12. Latihan: Bangkitkan seluruh pembagi positif dari 18 = 2¹·3².</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan dengan 2–3 faktor prima.</p>
  <h4>Keterkaitan</h4><p>Memperluas daftar pasangan pembagi Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pilihan eksponen aᵢ = 0 sehingga pembagi 1 atau kelipatan murni prima lain hilang.</p>
  </details>

  <details>
  <summary><h3>B. Rumus banyak pembagi τ(n) = (e₁ + 1)(e₂ + 1)…(eₖ + 1)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.2 — Rumus banyak pembagi τ(n) = (e₁ + 1)(e₂ + 1)…(eₖ + 1).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah pembagi positif langsung dari eksponen kanonik tanpa mendaftar satu per satu.</p>
  <h4>Poin bahasan</h4><p>Menghitung jumlah pembagi positif langsung dari eksponen kanonik tanpa mendaftar satu per satu; Tambahkan 1 ke setiap eksponen prima lalu kalikan seluruhnya; waspadai: Mengalikan langsung e₁·e₂·… tanpa menambah 1 pada tiap eksponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena tiap pᵢ menyediakan (eᵢ + 1) pilihan eksponen, aturan perkalian memberi τ(n) = ∏ (eᵢ + 1) (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan 1 ke setiap eksponen prima lalu kalikan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 360 = 2^3·3^2·5: τ(360) = (3+1)(2+1)(1+1) = 4·3·2 = 24 pembagi. Latihan: Hitung τ(720) dan τ(1.000).</p>
  <h4>Batas Cakupan</h4><p>Sangat akurat selama faktorisasi sudah dalam bentuk kanonik prima.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada latihan menaksir banyak pembagi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan langsung e₁·e₂·… tanpa menambah 1 pada tiap eksponen.</p>
  </details>

  <details>
  <summary><h3>C. Menjumlahkan semua pembagi positif σ(n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.3 — Menjumlahkan semua pembagi positif σ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan rumus deret geometri untuk jumlah seluruh pembagi σ(n).</p>
  <h4>Poin bahasan</h4><p>Mengenalkan rumus deret geometri untuk jumlah seluruh pembagi σ(n); Hitung jumlah pangkat untuk tiap prima secara terpisah lalu kalikan hasilnya; waspadai: Mengira σ(n) sama dengan jumlah faktor prima berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>σ(pᵏ) = 1 + p + … + pᵏ = (p^(k+1) − 1)/(p − 1) dan bersifat multiplikatif pada bilangan koprima (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah pangkat untuk tiap prima secara terpisah lalu kalikan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 28 = 2²·7¹: σ(28) = (1+2+4)(1+7) = 7·8 = 56 (tepat 2×28 sehingga 28 disebut bilangan sempurna!). Latihan: Hitung σ(12) dan cek apakah 6 bilangan sempurna.</p>
  <h4>Batas Cakupan</h4><p>Pengantar awal fungsi aritmetika σ(n).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan tambahan bentuk kanonik.</p>
  <h4>Kesalahan umum</h4><p>Mengira σ(n) sama dengan jumlah faktor prima berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan bilangan terkecil dengan τ(n) tertentu</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.4 — Menyimpulkan bilangan terkecil dengan τ(n) tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan bilangan bulat positif terkecil yang tepat memiliki k buah pembagi.</p>
  <h4>Poin bahasan</h4><p>Menentukan bilangan bulat positif terkecil yang tepat memiliki k buah pembagi; Faktorkan k menjadi perkalian faktor lebih dari 1, urutkan turun, lalu pasangkan ke 2, 3, 5, …; waspadai: Langsung memilih 2^(k−1) tanpa memeriksa pemfaktoran k seperti 2²·3 = 12.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk memperkecil nilai n dengan τ(n) tetap, berikan eksponen terbesar pada bilangan prima terkecil (2, 3, 5, …) (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan k menjadi perkalian faktor lebih dari 1, urutkan turun, lalu pasangkan ke 2, 3, 5, …</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ(n) = 6: bisa 6 = 5+1 (2⁵ = 32) atau 6 = 3·2 = (2+1)(1+1) (2²·3 = 12). Terkecil adalah 12! Latihan: Cari bilangan positif terkecil dengan τ(n) = 8.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada nilai k kecil (≤ 12).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan invers fungsi τ(n) dengan ketunggalan.</p>
  <h4>Kesalahan umum</h4><p>Langsung memilih 2^(k−1) tanpa memeriksa pemfaktoran k seperti 2²·3 = 12.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ulang nilai τ(n) pada kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Unit 8.5 — Memeriksa ulang nilai τ(n) pada kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa semua faktor (eᵢ + 1) bernilai ganjil tepat saat semua eᵢ genap.</p>
  <h4>Poin bahasan</h4><p>Memvalidasi bahwa semua faktor (eᵢ + 1) bernilai ganjil tepat saat semua eᵢ genap; Cek keselarasan hasil rumus τ(n) dengan aturan paritas Bab 3.B; waspadai: Salah menyimpulkan bilangan kubik sempurna selalu memiliki τ(n) ganjil (padahal 2³ = 8 punya τ = 4 genap).</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil kali beberapa bilangan bulat bernilai ganjil jika dan hanya jika seluruh faktornya ganjil (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek keselarasan hasil rumus τ(n) dengan aturan paritas Bab 3.B.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 144 = 2^4·3^2: τ(144) = (4+1)(2+1) = 5·3 = 15 (ganjil, cocok dengan 144 = 12²!). Latihan: Cek τ(180) dan pastikan genap.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 sebelum pembuktian ketakberhinggaan prima di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyatukan pengamatan paritas Bab 3.B dengan rumus Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Salah menyimpulkan bilangan kubik sempurna selalu memiliki τ(n) ganjil (padahal 2³ = 8 punya τ = 4 genap).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Bilangan prima tak berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bukti klasik Euclid bahwa himpunan bilangan prima tidak berhingga beserta beberapa contoh konstruksi N = p₁·…·pₖ + 1.</p>

  <details>
  <summary><h3>A. Bukti klasik Euclid dengan kontradiksi</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.1 — Bukti klasik Euclid dengan kontradiksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa tidak ada daftar terbatas yang memuat seluruh bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Membuktikan bahwa tidak ada daftar terbatas yang memuat seluruh bilangan prima; Tuliskan 4 tahap: asumsi hingga → bentuk N → ambil faktor prima q | N → tunjukkan q ∤ setiap pᵢ; waspadai: Salah menulis bukti bahwa N = p₁·…·pₖ + 1 pasti selalu prima (padahal tidak selalu!).</p>
  <h4>Definisi &amp; notasi</h4><p>Andaikan prima hanya ada sebanyak k yaitu p₁, …, pₖ; bentuk N = p₁·p₂·…·pₖ + 1; karena N ≥ 2, N punya pembagi prima q; q tak mungkin sama dengan salah satu pᵢ sebab sisa N dibagi pᵢ adalah 1 — kontradiksi (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tuliskan 4 tahap: asumsi hingga → bentuk N → ambil faktor prima q | N → tunjukkan q ∤ setiap pᵢ.</p>
  <h4>Contoh &amp; latihan</h4><p>Konstruksi dimulai dari daftar {2, 3, 5}: N = 2·3·5 + 1 = 31 (prima baru di luar daftar). Latihan: Mengapa bilangan q yang kita cari adalah &#x27;pembagi prima dari N&#x27;, bukan wajib &#x27;N itu sendiri&#x27;?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bukti Euclid klasik; tidak membahas bukti Euler analitik.</p>
  <h4>Keterkaitan</h4><p>Memakai langsung keberadaan pembagi prima Bab 5.A.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis bukti bahwa N = p₁·…·pₖ + 1 pasti selalu prima (padahal tidak selalu!).</p>
  </details>

  <details>
  <summary><h3>B. Contoh gagasan N = p₁·…·pₖ + 1 yang ternyata komposit</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.2 — Contoh gagasan N = p₁·…·pₖ + 1 yang ternyata komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa nilai N konstruksi Euclid dapat berupa komposit namun tetap melahirkan prima baru.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa nilai N konstruksi Euclid dapat berupa komposit namun tetap melahirkan prima baru; Buktikan bahwa faktor prima terkecil dari N selalu lebih besar dari pₖ; waspadai: Mengira munculnya N = 30.031 komposit menggugurkan bukti Euclid.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada daftar enam prima pertama {2, 3, 5, 7, 11, 13}, N = 30.031 = 59·509 adalah komposit, tetapi 59 dan 509 tetap prima baru (Hardy dan Wright, 2008, Bab 2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Buktikan bahwa faktor prima terkecil dari N selalu lebih besar dari pₖ.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk {2, 3}: 2·3+1 = 7 (prima); {2, 3, 5}: 31 (prima); {2, 3, 5, 7}: 211 (prima); {2, 3, 5, 7, 11}: 2.311 (prima); {2, 3, 5, 7, 11, 13}: 30.031 = 59·509 (komposit!). Latihan: Periksa apakah 2·3·5·7·11 + 1 = 2.311 prima atau komposit.</p>
  <h4>Batas Cakupan</h4><p>Meluruskan salah kaprah terbesar tentang bukti Euclid.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ketepatan logika pada Bab 9.A.</p>
  <h4>Kesalahan umum</h4><p>Mengira munculnya N = 30.031 komposit menggugurkan bukti Euclid.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa celah prima dan pola distribusi awal</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.3 — Memeriksa celah prima dan pola distribusi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyadari bahwa meski prima tak berhingga, jarak antar-prima berurutan bisa menjadi sangat panjang.</p>
  <h4>Poin bahasan</h4><p>Menyadari bahwa meski prima tak berhingga, jarak antar-prima berurutan bisa menjadi sangat panjang; Gunakan fakta j | ((k+1)! + j) untuk setiap 2 ≤ j ≤ k+1; waspadai: Mengira jarak antar-prima selalu mengecil atau tetap sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk sembarang k ≥ 1, barisan (k+1)! + 2, (k+1)! + 3, …, (k+1)! + (k+1) semuanya komposit (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta j | ((k+1)! + j) untuk setiap 2 ≤ j ≤ k+1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk k = 4 (5! = 120): bilangan 122, 123, 124, 125 membentuk 4 bilangan komposit berurutan di antara prima 113 dan 127. Latihan: Tunjukkan 5 bilangan komposit berurutan menggunakan 6! = 720.</p>
  <h4>Batas Cakupan</h4><p>Pengantar awal distribusi prima sebelum Buku 04.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan bahwa prima melimpah namun tidak berjarak seragam.</p>
  <h4>Kesalahan umum</h4><p>Mengira jarak antar-prima selalu mengecil atau tetap sama.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan implikasi terhadap keterbatasan daftar prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.4 — Menyimpulkan implikasi terhadap keterbatasan daftar prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa tidak ada rumus sederhana pembuat semua prima namun selalu ada prima lebih besar.</p>
  <h4>Poin bahasan</h4><p>Memahami mengapa tidak ada rumus sederhana pembuat semua prima namun selalu ada prima lebih besar; Gunakan daftar kecil prima awal untuk membuktikan eksistensi prima baru di antara (pₖ + 1) dan N; waspadai: Mengira p_(k+1) tepat sama dengan p₁·…·pₖ + 1.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi Euclid memberi batas atas konstruktif bagi prima berikutnya: p_(k+1) ≤ p₁·…·pₖ + 1 (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar kecil prima awal untuk membuktikan eksistensi prima baru di antara (pₖ + 1) dan N.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari {2, 3}, batas atas adalah 7, sehingga dijamin ada prima di antara 4 dan 7 (nyatanya 5 dan 7). Latihan: Terapkan batas atas Euclid pada daftar {2, 3, 5}.</p>
  <h4>Batas Cakupan</h4><p>Batas sangat longgar dibanding Teorema Bertrand.</p>
  <h4>Keterkaitan</h4><p>Menguatkan makna konstruktif bukti Euclid.</p>
  <h4>Kesalahan umum</h4><p>Mengira p_(k+1) tepat sama dengan p₁·…·pₖ + 1.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat variasi bukti dengan N = p₁·…·pₖ − 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 9.5 — Mencatat variasi bukti dengan N = p₁·…·pₖ − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa bentuk −1 pun sah selama daftar memuat minimal prima 2.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa bentuk −1 pun sah selama daftar memuat minimal prima 2; Cek terlebih dahulu bahwa N ≥ 2 (mulai dari {2, 3}: N = 5 ≥ 2); waspadai: Mencoba daftar {2} saja sehingga N = 2 − 1 = 1 yang tidak punya pembagi prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika N = p₁·…·pₖ − 1 ≥ 2, setiap faktor prima q | N tidak membagi p₁·…·pₖ karena bersisa −1 (≡ pᵢ − 1 ≠ 0) (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek terlebih dahulu bahwa N ≥ 2 (mulai dari {2, 3}: N = 5 ≥ 2).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk {2, 3, 5}: N = 30 − 1 = 29 (prima baru); untuk {2, 3, 5, 7}: N = 210 − 1 = 209 = 11·19 (dua prima baru!). Latihan: Hitung N = p₁·…·pₖ − 1 untuk {2, 3, 5, 7, 11} dan jelaskan mengapa faktor primanya lebih dari 11.</p>
  <h4>Batas Cakupan</h4><p>Variasi pengayaan pendek bukti Euclid.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum teknik visual pohon faktor Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencoba daftar {2} saja sehingga N = 2 − 1 = 1 yang tidak punya pembagi prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pohon faktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai pohon faktor sebagai alat bantu visual untuk memecah bilangan komposit hingga seluruh daunnya berupa bilangan prima.</p>

  <details>
  <summary><h3>A. Membangun pohon faktor dari sembarang pasangan awal</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.1 — Membangun pohon faktor dari sembarang pasangan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperlihatkan bahwa memecah 60 lewat 6×10 maupun 4×15 sama-sama berujung pada daun prima identik.</p>
  <h4>Poin bahasan</h4><p>Memperlihatkan bahwa memecah 60 lewat 6×10 maupun 4×15 sama-sama berujung pada daun prima identik; Tulis n di puncak, pecah menjadi dua faktor sejati, ulangi tiap cabang komposit, lalu kumpulkan seluruh daun; waspadai: Menempatkan faktor 1 dalam cabang pohon sehingga pohon tidak pernah berhenti.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon faktor menghentikan percabangan suatu simpul tepat saat nilainya berupa bilangan prima (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis n di puncak, pecah menjadi dua faktor sejati, ulangi tiap cabang komposit, lalu kumpulkan seluruh daun.</p>
  <h4>Contoh &amp; latihan</h4><p>Cabang 1: 60 → (6, 10) → (2, 3) dan (2, 5) = 2²·3·5. Cabang 2: 60 → (4, 15) → (2, 2) dan (3, 5) = 2²·3·5. Latihan: Gambar dua pohon faktor berbeda untuk 120.</p>
  <h4>Batas Cakupan</h4><p>Alat visual pengantar faktorisasi.</p>
  <h4>Keterkaitan</h4><p>Mengilustrasikan ketunggalan Teorema Dasar Aritmatika Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan faktor 1 dalam cabang pohon sehingga pohon tidak pernah berhenti.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa bahwa semua daun sudah benar-benar prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.2 — Memeriksa bahwa semua daun sudah benar-benar prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan tidak ada bilangan komposit (seperti 9, 15, 21, 91) yang terhenti di ujung cabang.</p>
  <h4>Poin bahasan</h4><p>Memastikan tidak ada bilangan komposit (seperti 9, 15, 21, 91) yang terhenti di ujung cabang; Lingkari tiap daun lalu cek satu per satu dengan uji akar kuadrat; waspadai: Lupa memecah angka ganjil komposit seperti 49 atau 27.</p>
  <h4>Definisi &amp; notasi</h4><p>Hasil pembacaan pohon faktor hanya sah bila setiap daun memenuhi definisi prima Bab 1.A (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lingkari tiap daun lalu cek satu per satu dengan uji akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pohon 108 → (12, 9) → (4, 3, 9), angka 4 dan 9 belum prima sehingga wajib dipecah lanjut menjadi (2, 2, 3, 3, 3) = 2²·3³. Latihan: Temukan daun komposit pada pohon 196 → (4, 49) dan selesaikan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur audit visual cepat.</p>
  <h4>Keterkaitan</h4><p>Menguatkan disiplin cek keprimaan Bab 2.E.</p>
  <h4>Kesalahan umum</h4><p>Lupa memecah angka ganjil komposit seperti 49 atau 27.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan bentuk kanonik dengan mengelompokkan daun sama</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.3 — Menyimpulkan bentuk kanonik dengan mengelompokkan daun sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daun-daun prima terurut naik dengan eksponen sesuai kemunculannya.</p>
  <h4>Poin bahasan</h4><p>Menyusun daun-daun prima terurut naik dengan eksponen sesuai kemunculannya; Coret daun satu per satu saat memindahkannya ke dalam bentuk p₁^(e₁)·p₂^(e₂)·…; waspadai: Salah menghitung satu daun yang tersembunyi di tengah cabang rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kemunculan suatu daun prima p di ujung pohon menjadi eksponen e pada bentuk kanonik (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Coret daun satu per satu saat memindahkannya ke dalam bentuk p₁^(e₁)·p₂^(e₂)·…</p>
  <h4>Contoh &amp; latihan</h4><p>Daun {2, 3, 2, 5, 3, 2} dikelompokkan menjadi 2³·3²·5 = 360. Latihan: Ubah daftar daun {3, 7, 2, 3, 2, 2} ke bentuk kanonik lalu hitung nilai bilangannya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kerapian penyalinan.</p>
  <h4>Keterkaitan</h4><p>Pelengkap visual bagi tabel vertikal Bab 6.E.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung satu daun yang tersembunyi di tengah cabang rapat.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dalam pemeriksaan hasil kali akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.4 — Mencatat hasil dalam pemeriksaan hasil kali akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil kali seluruh daun terhadap angka puncak pohon.</p>
  <h4>Poin bahasan</h4><p>Membandingkan hasil kali seluruh daun terhadap angka puncak pohon; Kalikan ulang nilai kanonik lalu cocokkan tepat dengan puncak pohon; waspadai: Mengkalikan simpul tengah bersama daunnya sehingga hasilnya melebihi puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika hasil kali daun berbeda dari puncak, pasti ada cabang salah hitung atau daun yang terlewat (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan ulang nilai kanonik lalu cocokkan tepat dengan puncak pohon.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk puncak 252 dengan hasil 2²·3²·7 = 4·9·7 = 252 (cocok!). Latihan: Cek ulang pohon yang menghasilkan daun {2, 2, 3, 7} untuk puncak 168 (ada faktor yang kurang?).</p>
  <h4>Batas Cakupan</h4><p>Langkah verifikasi akhir wajib.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengkalikan simpul tengah bersama daunnya sehingga hasilnya melebihi puncak.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan efisiensi pohon faktor vs tangga pembagian</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.5 — Latihan membandingkan efisiensi pohon faktor vs tangga pembagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih metode yang paling nyaman untuk bilangan berfaktor besar vs berfaktor 2 banyak.</p>
  <h4>Poin bahasan</h4><p>Memilih metode yang paling nyaman untuk bilangan berfaktor besar vs berfaktor 2 banyak; Gunakan pohon faktor untuk memecah kelipatan bulat 10/100 di langkah pertama, lalu lanjutkan dengan pembagian prima; waspadai: Memaksakan pohon faktor panjang ke bawah pada bilangan seperti 1.024 = 2¹⁰.</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon faktor unggul untuk bilangan seperti 1.200 (= 12×100), sedangkan tangga vertikal unggul untuk bilangan dengan banyak faktor prima kecil berulang seperti 128 = 2⁷ (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pohon faktor untuk memecah kelipatan bulat 10/100 di langkah pertama, lalu lanjutkan dengan pembagian prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 600 = 6·100, pohon faktor langsung memisahkan 2·3 dan 2²·5² dalam 2 langkah menjadi 2³·3·5². Latihan: Pilih metode terbaik dan faktorkan 512 dan 900.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan taktik kerja praktis.</p>
  <h4>Keterkaitan</h4><p>Menyatukan teknik Bab 6.E dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan pohon faktor panjang ke bawah pada bilangan seperti 1.024 = 2¹⁰.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan cabang terbesar sebelum berhenti</h3></summary>
  <p><strong>Catatan:</strong> Unit 10.6 — Memeriksa keprimaan cabang terbesar sebelum berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai batas √n pada cabang terbesar pohon untuk memastikan pohon benar-benar selesai.</p>
  <h4>Poin bahasan</h4><p>Memakai batas √n pada cabang terbesar pohon untuk memastikan pohon benar-benar selesai; Fokuskan uji akar kuadrat pada daun dengan nilai numerik terbesar; waspadai: Mengira daun tiga digit ganjil yang tidak habis dibagi 2, 3, 5 pasti sudah prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap daun terbesar d pada pohon harus lolos uji tidak ada prima ≤ ⌊√d⌋ yang membaginya (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fokuskan uji akar kuadrat pada daun dengan nilai numerik terbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 286 = 2·143, daun terbesar 143 dicek hingga √143 ≈ 11,9 → 11 | 143 (143 = 11·13), sehingga pohon berlanjut menjadi 2·11·13. Latihan: Periksa apakah daun terbesar 133 pada 266 = 2·133 sudah prima.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 sebelum kesalahan umum Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan uji Bab 2.A ke dalam evaluasi pohon faktor.</p>
  <h4>Kesalahan umum</h4><p>Mengira daun tiga digit ganjil yang tidak habis dibagi 2, 3, 5 pasti sudah prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum keprimaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kesalahan paling lazim dalam topik keprimaan dan faktorisasi beserta langkah perbaikan langsungnya.</p>

  <details>
  <summary><h3>A. Menganggap 1 sebagai bilangan prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.1 — Menganggap 1 sebagai bilangan prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meluruskan definisi bahwa 1 hanya memiliki 1 pembagi positif sehingga bukan prima.</p>
  <h4>Poin bahasan</h4><p>Meluruskan definisi bahwa 1 hanya memiliki 1 pembagi positif sehingga bukan prima; Mulai selalu daftar bilangan prima dari 2, bukan 1; waspadai: Menjawab &#x27;1, 2, 3, 5, 7&#x27; saat diminta 5 bilangan prima pertama.</p>
  <h4>Definisi &amp; notasi</h4><p>Memasukkan 1 ke dalam himpunan prima merusak ketunggalan Teorema Dasar Aritmatika (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai selalu daftar bilangan prima dari 2, bukan 1.</p>
  <h4>Contoh &amp; latihan</h4><p>1 bukan prima dan bukan komposit; 2 adalah bilangan prima pertama sekaligus satu-satunya prima genap. Latihan: Sebutkan akibat pada rumus τ(n) jika 1 ikut ditulis sebagai 1⁵ dalam faktorisasi prima.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketepatan definisi dasar.</p>
  <h4>Keterkaitan</h4><p>Menguatkan kembali Bab 1.B.</p>
  <h4>Kesalahan umum</h4><p>Menjawab &#x27;1, 2, 3, 5, 7&#x27; saat diminta 5 bilangan prima pertama.</p>
  </details>

  <details>
  <summary><h3>B. Berhenti menguji pembagi terlalu cepat</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.2 — Berhenti menguji pembagi terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan risiko salah melabeli bilangan seperti 49, 91, 121, 143, dan 221 sebagai prima.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan risiko salah melabeli bilangan seperti 49, 91, 121, 143, dan 221 sebagai prima; Sebelum menulis &#x27;n prima&#x27;, catat nilai ⌊√n⌋ dan centang semua prima hingga angka tersebut; waspadai: Hanya mengecek habis dibagi 2, 3, dan 5 untuk bilangan di atas 49.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas uji minimum mutlak adalah seluruh bilangan prima p dengan p² ≤ n (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sebelum menulis &#x27;n prima&#x27;, catat nilai ⌊√n⌋ dan centang semua prima hingga angka tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>n = 169 memiliki √169 = 13; berhenti di 11 akan keliru menyebut 169 prima padahal 169 = 13². Latihan: Tentukan faktor prima dari 119, 133, dan 187.</p>
  <h4>Batas Cakupan</h4><p>Menjaga ketelitian uji keprimaan manual.</p>
  <h4>Keterkaitan</h4><p>Merujuk kembali pada Bab 2.A dan Bab 2.D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengecek habis dibagi 2, 3, dan 5 untuk bilangan di atas 49.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan ketunggalan tanpa Lemma Euclid</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.3 — Menyimpulkan ketunggalan tanpa Lemma Euclid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa ketunggalan faktorisasi tidak &#x27;jelas dengan sendirinya&#x27; tanpa bukti.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan mengapa ketunggalan faktorisasi tidak &#x27;jelas dengan sendirinya&#x27; tanpa bukti; Selalu landaskan ketunggalan pada langkah pembatalan berbasis Lemma Euclid; waspadai: Menulis &#x27;jelas setiap bilangan punya satu faktorisasi karena memang begitu aturannya&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam sistem bilangan lain (misal bilangan genap 2ℤ atau ℤ[√−5]), faktorisasi menjadi elemen tak tereduksi bisa tidak tunggal (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu landaskan ketunggalan pada langkah pembatalan berbasis Lemma Euclid.</p>
  <h4>Contoh &amp; latihan</h4><p>Di himpunan bilangan genap 2ℤ, angka 36 dapat ditulis 6·6 atau 2·18 di mana 2, 6, dan 18 semuanya tidak bisa dipecah lagi dalam 2ℤ! Latihan: Mengapa contoh 36 = 6·6 tidak melanggar ketunggalan di ℤ?</p>
  <h4>Batas Cakupan</h4><p>Wawasan singkat untuk mencegah argumen melingkar.</p>
  <h4>Keterkaitan</h4><p>Menegaskan peran mutlak Bab 4 sebelum Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;jelas setiap bilangan punya satu faktorisasi karena memang begitu aturannya&#x27;.</p>
  </details>

  <details>
  <summary><h3>D. Cara memperbaiki faktorisasi yang belum tuntas</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.4 — Cara memperbaiki faktorisasi yang belum tuntas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun protokol tiga langkah audit: cek hasil kali, cek keprimaan tiap basis, gabungkan pangkat kembar.</p>
  <h4>Poin bahasan</h4><p>Menyusun protokol tiga langkah audit: cek hasil kali, cek keprimaan tiap basis, gabungkan pangkat kembar; Jika menemukan basis komposit, pecah langsung lalu gabungkan eksponennya ke basis prima yang sudah ada; waspadai: Menyimpan dua basis sama secara terpisah seperti 2²·3·2 = 24.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktorisasi prima valid jika memenuhi tiga syarat sekaligus: perkalian tepat, semua basis prima, urutan rapi (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika menemukan basis komposit, pecah langsung lalu gabungkan eksponennya ke basis prima yang sudah ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Perbaikan 2²·9·5 = 180 → pecah 9 = 3² → hasil akhir 2²·3²·5. Latihan: Perbaiki tiga klaim faktorisasi berikut: 4·3·5 = 60, 2·21 = 42, dan 3·25·2 = 150.</p>
  <h4>Batas Cakupan</h4><p>Panduan audit praktis untuk pelajar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeriksaan pohon faktor Bab 10.B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan dua basis sama secara terpisah seperti 2²·3·2 = 24.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa keprimaan bilangan berakhiran 1, 3, 7, 9</h3></summary>
  <p><strong>Catatan:</strong> Unit 11.5 — Memeriksa keprimaan bilangan berakhiran 1, 3, 7, 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mematahkan mitos bahwa semua bilangan ganjil tak berakhiran 5 adalah prima.</p>
  <h4>Poin bahasan</h4><p>Mematahkan mitos bahwa semua bilangan ganjil tak berakhiran 5 adalah prima; Gunakan sifat &#x27;berakhiran 1, 3, 7, 9&#x27; hanya sebagai syarat perlu (untuk n lebih dari 5), bukan syarat cukup; waspadai: Menyangka 51 atau 87 prima karena terlihat &#x27;ganjil aneh&#x27;.</p>
  <h4>Definisi &amp; notasi</h4><p>Hampir semua bilangan prima lebih dari 5 berakhiran 1, 3, 7, atau 9, tetapi konversnya salah (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat &#x27;berakhiran 1, 3, 7, 9&#x27; hanya sebagai syarat perlu (untuk n lebih dari 5), bukan syarat cukup.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh komposit: 21, 33, 27, 39, 49, 51, 57, 63, 77, 81, 87, 91, 93, 99. Latihan: Berikan satu bilangan komposit dua digit untuk masing-masing akhiran 1, 3, 7, dan 9.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 sebelum blok latihan intensif Bab 12–14.</p>
  <h4>Keterkaitan</h4><p>Mencegah kekeliruan logika syarat perlu vs cukup.</p>
  <h4>Kesalahan umum</h4><p>Menyangka 51 atau 87 prima karena terlihat &#x27;ganjil aneh&#x27;.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan uji prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan bertahap untuk menguji keprimaan bilangan kecil, sedang, dan campuran lengkap dengan pembahasan.</p>

  <details>
  <summary><h3>A. Soal uji prima bilangan kecil (di bawah 100)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.1 — Soal uji prima bilangan kecil (di bawah 100).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih klasifikasi cepat bilangan dua digit memakai pembagi prima hingga 7.</p>
  <h4>Poin bahasan</h4><p>Melatih klasifikasi cepat bilangan dua digit memakai pembagi prima hingga 7; Catat hasil sisa tiap pembagian sebelum menyimpulkan; waspadai: Lupa menguji angka 3 pada 57, 69, atau 87.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk n kurang dari 121, cukup uji 2, 3, 5, dan 7 (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil sisa tiap pembagian sebelum menyimpulkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 79: ganjil, 7+9=16 (3∤79), tidak berakhir 5, 79=7·11+2 → prima. Uji 87: 8+7=15 (3|87) → komposit (3·29). Latihan: Klasifikasikan 53, 61, 69, 73, dan 91.</p>
  <h4>Batas Cakupan</h4><p>Rentang n kurang dari 100.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Bab 1.F dan Bab 2.A.</p>
  <h4>Kesalahan umum</h4><p>Lupa menguji angka 3 pada 57, 69, atau 87.</p>
  </details>

  <details>
  <summary><h3>B. Soal uji prima bilangan sedang (100 hingga 300)</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.2 — Soal uji prima bilangan sedang (100 hingga 300).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas daftar pembagi prima uji menjadi 2, 3, 5, 7, 11, 13, dan 17.</p>
  <h4>Poin bahasan</h4><p>Memperluas daftar pembagi prima uji menjadi 2, 3, 5, 7, 11, 13, dan 17; Hitung p² sebelum menguji agar tahu persis kapan berhenti; waspadai: Melewatkan pembagi 13 pada 221 (= 13·17) atau 299 (= 13·23).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena 17² = 289 ≤ 300 kurang dari 361 = 19², seluruh bilangan hingga 300 cukup diuji sampai prima 17 (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung p² sebelum menguji agar tahu persis kapan berhenti.</p>
  <h4>Contoh &amp; latihan</h4><p>Uji 253: lolos 2, 3, 5, 7; tepat di 11 didapat 253 = 11·23 → komposit. Uji 257 (batas 13 karena 17² = 289 lebih dari 257): lolos semua → prima. Latihan: Uji keprimaan 161, 199, 247, dan 299.</p>
  <h4>Batas Cakupan</h4><p>Rentang n antara 100 dan 300.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 2.B secara mandiri.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pembagi 13 pada 221 (= 13·17) atau 299 (= 13·23).</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran dengan bilangan kuadrat prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.3 — Soal campuran dengan bilangan kuadrat prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kewaspadaan khusus terhadap n = p² seperti 121, 169, dan 289.</p>
  <h4>Poin bahasan</h4><p>Melatih kewaspadaan khusus terhadap n = p² seperti 121, 169, dan 289; Selalu sertakan pengujian tanda sama dengan pada p² = n; waspadai: Menggunakan batas ketat p kurang dari √n alih-alih p ≤ √n.</p>
  <h4>Definisi &amp; notasi</h4><p>Kuadrat prima p² lolos semua pembagi prima yang lebih kecil dari p sehingga menjadi jebakan paling umum (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sertakan pengujian tanda sama dengan pada p² = n.</p>
  <h4>Contoh &amp; latihan</h4><p>289 tampak prima bila berhenti di 13, namun 17² = 289 sehingga 289 komposit. Latihan: Uji mana yang prima dari {121, 127, 169, 173, 289, 293}.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ketajaman batas uji akar kuadrat.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan Bab 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan batas ketat p kurang dari √n alih-alih p ≤ √n.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.4 — Pembahasan dan kunci verifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyediakan jawaban beserta faktor pembuktian bagi setiap bilangan komposit.</p>
  <h4>Poin bahasan</h4><p>Menyediakan jawaban beserta faktor pembuktian bagi setiap bilangan komposit; Cocokkan jawaban menggunakan tabel 3 kolom: Bilangan | Status | Bukti Faktor / Batas Prima; waspadai: Menulis &#x27;komposit&#x27; tanpa menyebutkan satu faktor pembaginya.</p>
  <h4>Definisi &amp; notasi</h4><p>Klaim komposit wajib menyertakan minimal satu pasangan faktor a·b = n; klaim prima menyertakan batas p_maks (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan jawaban menggunakan tabel 3 kolom: Bilangan | Status | Bukti Faktor / Batas Prima.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kunci: 161 | komposit | 7·23; 199 | prima | lolos 2,3,5,7,11,13 (17²=289&gt;199); 299 | komposit | 13·23. Latihan: Lengkapi baris kunci untuk 247.</p>
  <h4>Batas Cakupan</h4><p>Standar rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 12.A–C.</p>
  <h4>Kesalahan umum</h4><p>Menulis &#x27;komposit&#x27; tanpa menyebutkan satu faktor pembaginya.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat daftar prima baru di rentang 100–200</h3></summary>
  <p><strong>Catatan:</strong> Unit 12.5 — Mencatat daftar prima baru di rentang 100–200.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan 21 bilangan prima antara 100 dan 200 untuk referensi cepat.</p>
  <h4>Poin bahasan</h4><p>Menyusun ringkasan 21 bilangan prima antara 100 dan 200 untuk referensi cepat; Gunakan hasil saringan untuk memverifikasi kelengkapan daftar (101, 103, 107, 109, 113, …); waspadai: Menyelipkan angka 119 (= 7·17) atau 143 (= 11·13) ke dalam daftar prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengetahui prima kecil hingga 200 membantu pemeriksaan manual bilangan hingga 40.000 (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil saringan untuk memverifikasi kelengkapan daftar (101, 103, 107, 109, 113, …).</p>
  <h4>Contoh &amp; latihan</h4><p>Lima prima pertama di atas 100 adalah 101, 103, 107, 109, 113. Latihan: Sebutkan 3 bilangan prima terakhir di bawah 200.</p>
  <h4>Batas Cakupan</h4><p>Tabel rujukan praktis singkat.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum latihan faktorisasi Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menyelipkan angka 119 (= 7·17) atau 143 (= 11·13) ke dalam daftar prima.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan paket latihan terarah untuk memfaktorkan bilangan majemuk, menyederhanakan bentuk pangkat, dan memverifikasi hasil.</p>

  <details>
  <summary><h3>A. Soal faktorisasi bilangan majemuk</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.1 — Soal faktorisasi bilangan majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memfaktorkan bilangan tiga digit dengan 3–4 faktor prima berbeda.</p>
  <h4>Poin bahasan</h4><p>Memfaktorkan bilangan tiga digit dengan 3–4 faktor prima berbeda; Gunakan tangga vertikal atau pohon faktor lalu uji perkalian balik; waspadai: Salah menyalin satu prima sehingga perkalian balik meleset.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap hasil akhir ditulis dalam bentuk kanonik terurut naik (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tangga vertikal atau pohon faktor lalu uji perkalian balik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: 462 = 2·3·7·11 (2·3·7·11); 660 = 2^2·3·5·11. Latihan: Faktorkan 330, 420, dan 546.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan bulat positif ≤ 1.000.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode Bab 6 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah menyalin satu prima sehingga perkalian balik meleset.</p>
  </details>

  <details>
  <summary><h3>B. Soal penyederhanaan bentuk pangkat ke faktorisasi prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.2 — Soal penyederhanaan bentuk pangkat ke faktorisasi prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah perkalian pangkat bilangan komposit (seperti 12³·15²) menjadi bentuk kanonik prima.</p>
  <h4>Poin bahasan</h4><p>Mengubah perkalian pangkat bilangan komposit (seperti 12³·15²) menjadi bentuk kanonik prima; Faktorkan tiap basis komposit dahulu, kalikan eksponen, lalu jumlahkan pangkat basis sama; waspadai: Menjumlahkan eksponen pada basis berbeda atau mengalikan eksponen saat seharusnya menjumlahkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan hukum eksponen (a·b)ᵐ = aᵐ·bᵐ dan aᵐ·aⁿ = aᵐ⁺ⁿ sebelum menggabungkan basis (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan tiap basis komposit dahulu, kalikan eksponen, lalu jumlahkan pangkat basis sama.</p>
  <h4>Contoh &amp; latihan</h4><p>12³·15² = (2²·3)³·(3·5)² = 2⁶·3³·3²·5² = 2⁶·3⁵·5². Latihan: Sederhanakan 18²·20³ dan 24²·45 ke bentuk kanonik prima.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup eksponen bulat positif.</p>
  <h4>Keterkaitan</h4><p>Melatih keterampilan aljabar eksponen dengan ketunggalan.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan eksponen pada basis berbeda atau mengalikan eksponen saat seharusnya menjumlahkan.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran dengan faktor kuadrat/kubik</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.3 — Soal campuran dengan faktor kuadrat/kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pangkat tertinggi pembagi prima dari bilangan berpola.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi pangkat tertinggi pembagi prima dari bilangan berpola; Kelompokkan faktor yang jelas terlebih dahulu baru pecahkan sisanya; waspadai: Lupa menyatukan faktor 2 dari 18 dan 100.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan faktor 10ᵏ atau 6ᵏ mempercepat pemfaktoran soal campuran (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan faktor yang jelas terlebih dahulu baru pecahkan sisanya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 1.800 = 18·100 = (2·3²)·(2²·5²) = 2^3·3^2·5^2. Latihan: Faktorkan 2.700 dan 3.600 dengan cara serupa.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada bilangan mudah dipecah.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan trik Bab 6.D dan Bab 13.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyatukan faktor 2 dari 18 dan 100.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi tiga syarat kanonik</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.4 — Pembahasan dan verifikasi tiga syarat kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa seluruh jawaban latihan memakai 3 uji wajib: hasil kali, keprimaan basis, dan urutan naik.</p>
  <h4>Poin bahasan</h4><p>Memeriksa seluruh jawaban latihan memakai 3 uji wajib: hasil kali, keprimaan basis, dan urutan naik; Cek masing-masing jawaban pada kertas kerja terpisah; waspadai: Melupakan salah satu dari tiga syarat kanonik saat memeriksa.</p>
  <h4>Definisi &amp; notasi</h4><p>Kunci dianggap sah bila lulus tiga uji tanpa pengecualian (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek masing-masing jawaban pada kertas kerja terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Cek 1.800 = 2³·3²·5²: 8·9·25 = 72·25 = 1.800; basis 2, 3, 5 semuanya prima dan terurut naik. Latihan: Audit hasil 660 = 2·3·10·11.</p>
  <h4>Batas Cakupan</h4><p>Rubrik pemeriksaan mandiri.</p>
  <h4>Keterkaitan</h4><p>Menutup evaluasi Bab 13.A–C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan salah satu dari tiga syarat kanonik saat memeriksa.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari faktorisasi dari hasil kali dua bilangan</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.5 — Latihan mencari faktorisasi dari hasil kali dua bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan faktorisasi a dan b untuk langsung memperoleh faktorisasi a·b dan KPK(a, b).</p>
  <h4>Poin bahasan</h4><p>Menggunakan faktorisasi a dan b untuk langsung memperoleh faktorisasi a·b dan KPK(a, b); Jumlahkan pangkat tiap prima untuk hasil kali; ambil max untuk KPK; ambil min untuk FPB; waspadai: Mengalikan dulu kedua bilangan menjadi angka raksasa sebelum memfaktorkannya ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika a = ∏ pᵢ^(αᵢ) dan b = ∏ pᵢ^(βᵢ), maka a·b = ∏ pᵢ^(αᵢ+βᵢ) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan pangkat tiap prima untuk hasil kali; ambil max untuk KPK; ambil min untuk FPB.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a = 2²·3 dan b = 2·3²·5, maka a·b = 2³·3³·5, FPB = 2·3 = 6, dan KPK = 2²·3²·5 = 180. Latihan: Lakukan hal sama untuk a = 2³·5² dan b = 2·3·5.</p>
  <h4>Batas Cakupan</h4><p>Jembatan efisien menuju perhitungan kajian kasus Bab 18.</p>
  <h4>Keterkaitan</h4><p>Memperkuat Bab 7.B.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan dulu kedua bilangan menjadi angka raksasa sebelum memfaktorkannya ulang.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa keprimaan pada hasil kali bentuk n² − 1</h3></summary>
  <p><strong>Catatan:</strong> Unit 13.6 — Memeriksa keprimaan pada hasil kali bentuk n² − 1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan selisih kuadrat n² − 1 = (n−1)(n+1) untuk memfaktorkan bilangan dekat kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan selisih kuadrat n² − 1 = (n−1)(n+1) untuk memfaktorkan bilangan dekat kuadrat sempurna; Periksa apakah n dekat dengan m² sehingga n = m² − k² = (m−k)(m+k); waspadai: Mengira 899 prima karena sulit dibagi 2, 3, 5, 7, 11, 13.</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas aljabar mempermudah pemecahan bilangan besar seperti 399 = 20² − 1 = 19·21 = 3·7·19 (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah n dekat dengan m² sehingga n = m² − k² = (m−k)(m+k).</p>
  <h4>Contoh &amp; latihan</h4><p>899 = 900 − 1 = 30² − 1² = 29·31 (keduanya prima!). Latihan: Faktorkan 391 (= 20² − 3²) dan 1.599 (= 40² − 1²).</p>
  <h4>Batas Cakupan</h4><p>Pengantar intuitif ide faktorisasi Fermat tanpa algoritma lanjut.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 sebelum soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira 899 prima karena sulit dibagi 2, 3, 5, 7, 11, 13.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita pengelompokan barang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan faktorisasi prima dan perhitungan banyak pembagi τ(n) pada masalah nyata menyusun baris, kotak, dan kelompok barang.</p>

  <details>
  <summary><h3>A. Membaca data jumlah barang dan syarat susunan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.1 — Membaca data jumlah barang dan syarat susunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan soal &#x27;berapa cara menyusun n barang dalam persegi panjang sama banyak&#x27; ke banyak pembagi τ(n).</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan soal &#x27;berapa cara menyusun n barang dalam persegi panjang sama banyak&#x27; ke banyak pembagi τ(n); Perhatikan apakah susunan (3×8) dan (8×3) dianggap sama atau berbeda; waspadai: Tidak membaca apakah soal mengecualikan susunan 1 baris.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap susunan r baris × c kolom tanpa sisa tepat berkorespondensi dengan pasangan pembagi (r, c) dari n (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan apakah susunan (3×8) dan (8×3) dianggap sama atau berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebanyak 24 kursi dapat disusun menjadi 8 susunan terurut (1×24 sampai 24×1) atau 4 susunan tak terurut. Latihan: Tentukan berapa banyak susunan persegi panjang berbeda dari 30 ubin.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada soal cerita bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung konsep pembagi Bab 3 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Tidak membaca apakah soal mengecualikan susunan 1 baris.</p>
  </details>

  <details>
  <summary><h3>B. Memfaktorkan jumlah barang untuk mencari semua kemungkinan</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.2 — Memfaktorkan jumlah barang untuk mencari semua kemungkinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan bentuk kanonik guna memastikan seluruh ukuran kelompok terdata lengkap.</p>
  <h4>Poin bahasan</h4><p>Menggunakan bentuk kanonik guna memastikan seluruh ukuran kelompok terdata lengkap; Faktorkan n, hitung τ(n) sebagai target jumlah baris, lalu daftar semua pembaginya; waspadai: Lupa mengurangi 2 saat soal melarang kelompok berisi 1 atau seluruh n barang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila n = p₁^(e₁)·…·pₖ^(eₖ), maka jumlah kemungkinan ukuran kelompok sama rata adalah τ(n) = ∏ (eᵢ + 1) (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan n, hitung τ(n) sebagai target jumlah baris, lalu daftar semua pembaginya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 36 siswa: 36 = 2^2·3^2, sehingga τ(36) = 9 ukuran kelompok {1,2,3,4,6,9,12,18,36}. Jika tiap kelompok wajib lebih dari 1 dan kurang dari 36 siswa, tersisa 7 pilihan. Latihan: Tentukan semua ukuran kelompok valid (minimal 2 orang) untuk 45 peserta.</p>
  <h4>Batas Cakupan</h4><p>Membantu menghindari terlewatnya satu faktor.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus Bab 8.B ke konteks sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangi 2 saat soal melarang kelompok berisi 1 atau seluruh n barang.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan susunan paling seimbang (mendekati √n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.3 — Menyimpulkan susunan paling seimbang (mendekati √n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pasangan pembagi (d, n/d) yang selisihnya paling kecil untuk bentuk persegi paling kompak.</p>
  <h4>Poin bahasan</h4><p>Memilih pasangan pembagi (d, n/d) yang selisihnya paling kecil untuk bentuk persegi paling kompak; Cari pembagi terbesar d yang memenuhi d ≤ ⌊√n⌋; waspadai: Langsung mengambil ⌊√n⌋ = 6 meski kebetulan pada soal lain angka itu belum tentu membagi n.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan pembagi terbesar ≤ √n selalu memberi ukuran baris dan kolom paling dekat satu sama lain (Silverman, 2012, Bab 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari pembagi terbesar d yang memenuhi d ≤ ⌊√n⌋.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 48 ubin (√48 ≈ 6,9), pasangan terdekat adalah 6×8 (selisih hanya 2, dibanding 4×12 atau 2×24). Latihan: Tentukan susunan paling mendekati persegi untuk 60 kursi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada optimasi diskrit sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas akar kuadrat Bab 2 ke masalah desain.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengambil ⌊√n⌋ = 6 meski kebetulan pada soal lain angka itu belum tentu membagi n.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil dengan perkalian balik dan syarat batas</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.4 — Memeriksa hasil dengan perkalian balik dan syarat batas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap pasangan memenuhi r·c = n serta mematuhi semua syarat soal.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap pasangan memenuhi r·c = n serta mematuhi semua syarat soal; Cek satu per satu: r·c = n, r ≥ batas bawah, c ≤ batas atas; waspadai: Menyertakan angka 3 atau 20 yang sebenarnya di luar rentang syarat soal.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi akhir mencegah masuknya ukuran yang melanggar kendala minimum/maksimum (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek satu per satu: r·c = n, r ≥ batas bawah, c ≤ batas atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tiap kotak minimal berisi 4 kue dan maksimal 15 kue dari 60 kue: pasangan sah adalah 4, 5, 6, 10, 12, dan 15 kue/kotak (6 opsi). Latihan: Cek ulang berapa opsi untuk 72 kue dengan kapasitas 5–20 kue/kotak.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada soal bersyarat rentang.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan analisis teliti di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan angka 3 atau 20 yang sebenarnya di luar rentang syarat soal.</p>
  </details>

  <details>
  <summary><h3>E. Menghubungkan pengelompokan dua jenis barang ke FPB</h3></summary>
  <p><strong>Catatan:</strong> Unit 14.5 — Menghubungkan pengelompokan dua jenis barang ke FPB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa ukuran paket maksimal untuk dua jenis barang ditentukan oleh irisan faktor prima keduanya.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa ukuran paket maksimal untuk dua jenis barang ditentukan oleh irisan faktor prima keduanya; Faktorkan kedua tumpukan, lalu ambil pangkat minimum tiap prima bersama; waspadai: Mengambil pangkat maksimum (KPK) alih-alih pangkat minimum (FPB).</p>
  <h4>Definisi &amp; notasi</h4><p>FPB dari faktorisasi prima memberi ukuran terbesar yang sekaligus membagi dua tumpukan barang (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Faktorkan kedua tumpukan, lalu ambil pangkat minimum tiap prima bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 36 buku (2²·3²) dan 54 pensil (2·3³): FPB = 2·3² = 18 paket (masing-masing 2 buku dan 3 pensil). Latihan: Gunakan faktorisasi prima untuk membagi 40 roti dan 60 air mineral menjadi paket terbanyak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 sebelum menaksir banyak pembagi di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju kajian kasus pembagi persekutuan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengambil pangkat maksimum (KPK) alih-alih pangkat minimum (FPB).</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir banyak pembagi</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih intuisi bahwa banyak pembagi τ(n) bergantung pada keragaman pangkat faktor prima, bukan sekadar besarnya nilai n.</p>

  <details>
  <summary><h3>A. Membandingkan bilangan kaya faktor vs prima besar</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.1 — Membandingkan bilangan kaya faktor vs prima besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melihat bahwa 60 memiliki 12 pembagi sementara prima 97 hanya memiliki 2 pembagi.</p>
  <h4>Poin bahasan</h4><p>Melihat bahwa 60 memiliki 12 pembagi sementara prima 97 hanya memiliki 2 pembagi; Bandingkan nilai τ(n) beberapa pasangan bilangan berdekatan ukuran; waspadai: Menebak bilangan yang lebih besar selalu memiliki lebih banyak pembagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan sangat komposit (highly composite) memiliki banyak faktor prima kecil berpangkat sedang (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai τ(n) beberapa pasangan bilangan berdekatan ukuran.</p>
  <h4>Contoh &amp; latihan</h4><p>60 = 2^2·3·5 → τ(60) = 12; 61 (prima) → τ(61) = 2; 64 = 2⁶ → τ(64) = 7. Latihan: Bandingkan τ(48), τ(49), dan τ(50).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pemahaman konseptual.</p>
  <h4>Keterkaitan</h4><p>Memperkuat rumus τ(n) Bab 8.B.</p>
  <h4>Kesalahan umum</h4><p>Menebak bilangan yang lebih besar selalu memiliki lebih banyak pembagi.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran taksiran τ(n) memakai batas 2·⌊√n⌋</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.2 — Memeriksa kewajaran taksiran τ(n) memakai batas 2·⌊√n⌋.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangkap hasil hitung τ(n) yang mustahil lewat batas atas akar kuadrat.</p>
  <h4>Poin bahasan</h4><p>Menangkap hasil hitung τ(n) yang mustahil lewat batas atas akar kuadrat; Cek apakah jawaban berada di dalam [2, 2·⌊√n⌋] untuk setiap n ≥ 2; waspadai: Menerima hasil perkalian eksponen salah tanpa mengecek batas atas 2√n.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk semua n ∈ ℤ⁺, selalu berlaku 1 ≤ τ(n) ≤ 2·√n (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah jawaban berada di dalam [2, 2·⌊√n⌋] untuk setiap n ≥ 2.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 100, batas atas adalah 2·10 = 20; nilai sebenarnya τ(100) = τ(2²·5²) = 9 ≤ 20 (wajar). Klaim τ(100) = 25 pasti salah! Latihan: Cek kewajaran klaim τ(81) = 12 dan τ(120) = 16.</p>
  <h4>Batas Cakupan</h4><p>Batas cepat bebas faktorisasi penuh.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan sifat batas Bab 3.D.</p>
  <h4>Kesalahan umum</h4><p>Menerima hasil perkalian eksponen salah tanpa mengecek batas atas 2√n.</p>
  </details>

  <details>
  <summary><h3>C. Menaksir perubahan τ(n) saat dikalikan prima baru</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.3 — Menaksir perubahan τ(n) saat dikalikan prima baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengetahui bahwa mengalikan n dengan prima q yang belum muncul tepat menggandakan τ(n).</p>
  <h4>Poin bahasan</h4><p>Mengetahui bahwa mengalikan n dengan prima q yang belum muncul tepat menggandakan τ(n); Bandingkan efek mengalikan 12 dengan prima baru (5) vs prima lama (2); waspadai: Mengira τ(n·p) selalu 2·τ(n) meskipun p sudah ada di dalam n.</p>
  <h4>Definisi &amp; notasi</h4><p>Bila q prima dan q ∤ n, maka τ(n·q) = 2·τ(n) (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan efek mengalikan 12 dengan prima baru (5) vs prima lama (2).</p>
  <h4>Contoh &amp; latihan</h4><p>τ(12) = 6; dikali prima baru 5 menjadi τ(60) = 2·6 = 12; dikali prima lama 2 hanya menjadi τ(24) = (3+1)(1+1) = 8! Latihan: Jika τ(18) = 6, tentukan τ(18·7) dan τ(18·3).</p>
  <h4>Batas Cakupan</h4><p>Sifat multiplikatif praktis fungsi τ(n).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara aljabar mengapa prima berbeda cepat memperbanyak pembagi.</p>
  <h4>Kesalahan umum</h4><p>Mengira τ(n·p) selalu 2·τ(n) meskipun p sudah ada di dalam n.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat tabel perbandingan bilangan 1 sampai 30</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.4 — Mencatat tabel perbandingan bilangan 1 sampai 30.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengamati titik puncak pembagi di bilangan kecil (12, 18, 20, 24, 30).</p>
  <h4>Poin bahasan</h4><p>Mengamati titik puncak pembagi di bilangan kecil (12, 18, 20, 24, 30); Kelompokkan berdasarkan nilai τ: τ=1 (1), τ=2 (prima), τ=3 (4,9,25), τ=4, τ=6, τ=8; waspadai: Menghitung 16 (= 2⁴, τ = 5) memiliki 6 pembagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rentang 1–30, bilangan 24 adalah pemegang rekor pembagi terbanyak dengan τ(24) = 8 (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kelompokkan berdasarkan nilai τ: τ=1 (1), τ=2 (prima), τ=3 (4,9,25), τ=4, τ=6, τ=8.</p>
  <h4>Contoh &amp; latihan</h4><p>Bilangan dengan τ = 6 di bawah 30 adalah 12, 18, 20, 28. Latihan: Temukan seluruh bilangan antara 31 dan 40 yang memiliki τ = 8.</p>
  <h4>Batas Cakupan</h4><p>Membantu kepekaan numerik cepat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pengisian tabel faktorisasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghitung 16 (= 2⁴, τ = 5) memiliki 6 pembagi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memperkirakan faktorisasi dari nilai τ(n)</h3></summary>
  <p><strong>Catatan:</strong> Unit 15.5 — Latihan memperkirakan faktorisasi dari nilai τ(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menebak struktur eksponen n ketika hanya diketahui nilai τ(n) berupa bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Menebak struktur eksponen n ketika hanya diketahui nilai τ(n) berupa bilangan prima; Uji kemungkinan perkalian eksponen (e₁+1)(e₂+1)… = τ(n); waspadai: Mencari dua prima berbeda untuk menghasilkan τ(n) = 5 (mustahil karena 5 tak bisa dipecah jadi dua faktor lebih dari 1).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika τ(n) = q (bilangan prima), maka n wajib berupa pangkat murni p^(q−1) (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kemungkinan perkalian eksponen (e₁+1)(e₂+1)… = τ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika τ(n) = 5 (prima), satu-satunya bentuk adalah n = p⁴ (misal 16, 81, 625). Jika τ(n) = 4, bentuknya bisa p³ atau p·q. Latihan: Sebutkan dua bilangan terkecil yang memiliki tepat 5 pembagi positif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penalaran balik dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum tabel referensi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencari dua prima berbeda untuk menghasilkan τ(n) = 5 (mustahil karena 5 tak bisa dipecah jadi dua faktor lebih dari 1).</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Tabel faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun tabel referensi faktorisasi prima lengkap beserta kolom banyak pembagi τ(n) untuk keperluan belajar dan verifikasi cepat.</p>

  <details>
  <summary><h3>A. Merumuskan kolom bilangan, status, dan batas √n</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.1 — Merumuskan kolom bilangan, status, dan batas √n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan struktur tabel acuan yang jelas sebelum mengisi faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Menyiapkan struktur tabel acuan yang jelas sebelum mengisi faktorisasi; Susun 4 kolom inti: n | Status | Faktorisasi Prima | τ(n); waspadai: Mengosongkan kolom status sehingga prima dan komposit sulit dipindai sekilas.</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel rapi memisahkan bilangan asli, klasifikasi (unit/prima/komposit), faktorisasi kanonik, dan nilai τ(n) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun 4 kolom inti: n | Status | Faktorisasi Prima | τ(n).</p>
  <h4>Contoh &amp; latihan</h4><p>Header contoh: 24 | Komposit | 2³·3 | 8; 29 | Prima | 29 | 2. Latihan: Rancang baris kosong untuk bilangan 36 sampai 40.</p>
  <h4>Batas Cakupan</h4><p>Berupa kerangka referensi cetak.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 1 sampai Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengosongkan kolom status sehingga prima dan komposit sulit dipindai sekilas.</p>
  </details>

  <details>
  <summary><h3>B. Menulis kolom faktorisasi prima dalam bentuk kanonik baku</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.2 — Menulis kolom faktorisasi prima dalam bentuk kanonik baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap baris konsisten memakai urutan prima menaik dan notasi pangkat.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap baris konsisten memakai urutan prima menaik dan notasi pangkat; Selalu urutkan basis dari prima terkecil ke terbesar tanpa menyertakan pangkat 0; waspadai: Menulis 2·2·3·3 di satu baris lalu 2²·3² di baris lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Penulisan baku ∏ pᵢ^(eᵢ) mencegah duplikasi atau ketidakteraturan seperti 3·2² vs 2²·3 (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu urutkan basis dari prima terkecil ke terbesar tanpa menyertakan pangkat 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh baris 36–40: 36 = 2^2·3^2, 37 = 37, 38 = 2·19, 39 = 3·13, 40 = 2^3·5. Latihan: Tulis bentuk kanonik baku untuk 42 sampai 46.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keseragaman notasi.</p>
  <h4>Keterkaitan</h4><p>Menghindari kesalahan Bab 11.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis 2·2·3·3 di satu baris lalu 2²·3² di baris lain.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian lengkap blok bilangan 45 sampai 50</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.3 — Contoh pengisian lengkap blok bilangan 45 sampai 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan hasil pengisian penuh enam baris berturut-turut beserta nilai τ(n).</p>
  <h4>Poin bahasan</h4><p>Menunjukkan hasil pengisian penuh enam baris berturut-turut beserta nilai τ(n); Gunakan fakta 2 | n pada tiap baris genap dan 3 | n tiap lompatan 3 baris; waspadai: Lupa memperbarui τ(49) menjadi 3 (ganjil) padahal 49 = 7².</p>
  <h4>Definisi &amp; notasi</h4><p>Pengisian berurutan memudahkan pengecekan silang paritas (genap selalu memuat faktor 2) dan kelipatan 3/5 (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta 2 | n pada tiap baris genap dan 3 | n tiap lompatan 3 baris.</p>
  <h4>Contoh &amp; latihan</h4><p>45=3^2·5 (τ=6); 46=2·23 (τ=4); 47=47 (τ=2); 48=2^4·3 (τ=10); 49=7^2 (τ=3); 50=2·5^2 (τ=6). Latihan: Lengkapi blok 51 sampai 55.</p>
  <h4>Batas Cakupan</h4><p>Contoh acuan verifikasi.</p>
  <h4>Keterkaitan</h4><p>Membantu mempercepat latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui τ(49) menjadi 3 (ganjil) padahal 49 = 7².</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel memakai perkalian balik dan paritas</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.4 — Memeriksa hasil tabel memakai perkalian balik dan paritas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek keakuratan seluruh baris tanpa harus memfaktorkan ulang dari awal.</p>
  <h4>Poin bahasan</h4><p>Mengecek keakuratan seluruh baris tanpa harus memfaktorkan ulang dari awal; Tandai baris kuadrat sempurna terlebih dahulu (1, 4, 9, 16, 25, 36, 49, …) dan pastikan τ-nya ganjil; waspadai: Tidak memeriksa apakah semua basis prima di dalam tabel benar-benar prima.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua cek cepat per baris: hasil kali kanonik = n dan τ(n) ganjil khusus untuk kuadrat sempurna (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tandai baris kuadrat sempurna terlebih dahulu (1, 4, 9, 16, 25, 36, 49, …) dan pastikan τ-nya ganjil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada blok 45–50, hanya 49 yang kuadrat sempurna dan memang hanya τ(49) = 3 yang ganjil! Latihan: Audit blok 60–65 memakai cek paritas τ(n).</p>
  <h4>Batas Cakupan</h4><p>Standar kendali mutu tabel.</p>
  <h4>Keterkaitan</h4><p>Mencegah salah hitung terselubung.</p>
  <h4>Kesalahan umum</h4><p>Tidak memeriksa apakah semua basis prima di dalam tabel benar-benar prima.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mencari FPB dan KPK langsung dari dua baris tabel</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.5 — Latihan mencari FPB dan KPK langsung dari dua baris tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan tabel faktorisasi sebagai alat hitung cepat FPB dan KPK.</p>
  <h4>Poin bahasan</h4><p>Memanfaatkan tabel faktorisasi sebagai alat hitung cepat FPB dan KPK; Jangan mengkalikan ulang ke bilangan asli sampai hasil pangkat selesai ditentukan; waspadai: Tertukar mengambil eksponen maksimum saat mencari FPB.</p>
  <h4>Definisi &amp; notasi</h4><p>Cukup baca dua baris tabel dan ambil eksponen min (FPB) serta max (KPK) tiap prima (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan mengkalikan ulang ke bilangan asli sampai hasil pangkat selesai ditentukan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari baris 36 (2^2·3^2) dan 48 (2^4·3): FPB = 2²·3 = 12; KPK = 2⁴·3² = 144. Latihan: Baca baris 40 dan 50 untuk menentukan FPB dan KPK-nya.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan manfaat praktis tabel.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan latihan kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Tertukar mengambil eksponen maksimum saat mencari FPB.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kelengkapan daftar prima dari baris bertanda τ = 2</h3></summary>
  <p><strong>Catatan:</strong> Unit 16.6 — Memeriksa kelengkapan daftar prima dari baris bertanda τ = 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi bahwa baris dengan τ(n) = 2 persis membentuk daftar bilangan prima.</p>
  <h4>Poin bahasan</h4><p>Memverifikasi bahwa baris dengan τ(n) = 2 persis membentuk daftar bilangan prima; Kumpulkan semua n ber-τ = 2 dan cocokkan terhadap saringan Eratosthenes Bab 2.C; waspadai: Salah menandai baris 49 atau 51 sebagai τ = 2.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap baris tabel ber-τ(n) = 2 menjadi bukti daftar prima tanpa celah dalam rentang tabel (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan semua n ber-τ = 2 dan cocokkan terhadap saringan Eratosthenes Bab 2.C.</p>
  <h4>Contoh &amp; latihan</h4><p>Di rentang 45–50, hanya baris 47 yang memiliki τ = 2 — cocok dengan daftar prima Bab 2.C. Latihan: Sebutkan seluruh n ber-τ = 2 pada rentang 51–65.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sebelum pendalaman pembuktian Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke saringan Bab 2.C.</p>
  <h4>Kesalahan umum</h4><p>Salah menandai baris 49 atau 51 sebagai τ = 2.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Ketunggalan dan pembuktian</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan ketunggalan Teorema Dasar Aritmatika dalam pembuktian matematis klasik seperti irasionalitas akar dan persamaan pangkat.</p>

  <details>
  <summary><h3>A. Membuktikan bahwa √n irasional bila n bukan kuadrat sempurna</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.1 — Membuktikan bahwa √n irasional bila n bukan kuadrat sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas bukti irasionalitas √2 ke semua bilangan bulat positif bukan kuadrat.</p>
  <h4>Poin bahasan</h4><p>Memperluas bukti irasionalitas √2 ke semua bilangan bulat positif bukan kuadrat; Cukup bandingkan paritas eksponen satu bilangan prima p di kiri dan kanan persamaan a² = n·b²; waspadai: Lupa syarat &#x27;bukan kuadrat sempurna&#x27; sehingga mencoba menerapkan bukti pada √9.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika n bukan kuadrat sempurna, ada prima p dengan pangkat ganjil pada n; pada a² = n·b², pangkat p di ruas kiri genap sedangkan di kanan ganjil — kontradiksi ketunggalan (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cukup bandingkan paritas eksponen satu bilangan prima p di kiri dan kanan persamaan a² = n·b².</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk n = 12 = 2²·3¹, eksponen 3 adalah ganjil (1). Pada a² = 12·b², eksponen 3 di kiri selalu genap (2α) sementara di kanan ganjil (2β + 1), mustahil sama! Latihan: Buktikan bahwa √18 dan ∛12 keduanya irasional.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian elegan tanpa memerlukan konsep pecahan berlanjut.</p>
  <h4>Keterkaitan</h4><p>Memperluas bukti Bab 4.E secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Lupa syarat &#x27;bukan kuadrat sempurna&#x27; sehingga mencoba menerapkan bukti pada √9.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa implikasi logis pada persamaan pangkat bulat</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.2 — Memeriksa implikasi logis pada persamaan pangkat bulat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyimpulkan bahwa bila a·b = c² dan FPB(a, b) = 1, maka a dan b masing-masing kuadrat sempurna.</p>
  <h4>Poin bahasan</h4><p>Menyimpulkan bahwa bila a·b = c² dan FPB(a, b) = 1, maka a dan b masing-masing kuadrat sempurna; Periksa dahulu FPB(a, b) = 1 sebelum memisahkan sifat kuadrat ke masing-masing faktor; waspadai: Menyimpulkan dari a·b = c² bahwa a dan b pasti kuadrat tanpa mengecek FPB(a, b) = 1 (salah pada 2·18 = 36).</p>
  <h4>Definisi &amp; notasi</h4><p>Karena faktor prima a dan b saling lepas, setiap eksponen prima pada a dan b wajib genap agar jumlahnya pada a·b genap (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa dahulu FPB(a, b) = 1 sebelum memisahkan sifat kuadrat ke masing-masing faktor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika a·b = 36 = 6² dengan a, b koprima, maka pasangan yang mungkin adalah (1, 36) atau (4, 9), yang keduanya kuadrat sempurna. Latihan: Mengapa syarat FPB(a, b) = 1 wajib? Beri contoh tandingan dengan a·b = 36.</p>
  <h4>Batas Cakupan</h4><p>Sering dipakai dalam soal olimpiade dan teori bilangan dasar.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan sifat koprima Bab 7.F dengan ketunggalan Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan dari a·b = c² bahwa a dan b pasti kuadrat tanpa mengecek FPB(a, b) = 1 (salah pada 2·18 = 36).</p>
  </details>

  <details>
  <summary><h3>C. Membuktikan ketunggalan representasi pecahan tereduksi</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.3 — Membuktikan ketunggalan representasi pecahan tereduksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa setiap bilangan rasional positif punya tepat satu penulisan p/q dengan FPB(p, q) = 1.</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa setiap bilangan rasional positif punya tepat satu penulisan p/q dengan FPB(p, q) = 1; Gunakan sifat koprima dan batas tanda positif untuk memaksa kesamaan; waspadai: Mengabaikan syarat q, s lebih dari 0 sehingga muncul bentuk (−2)/(−3).</p>
  <h4>Definisi &amp; notasi</h4><p>Jika p/q = r/s dengan keduanya tereduksi, maka p·s = q·r; karena FPB(p, q) = 1, Lemma Euclid memaksa p | r dan r | p sehingga p = r dan q = s (Burton, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat koprima dan batas tanda positif untuk memaksa kesamaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 2/3 = r/s dengan FPB(r, s) = 1: didapat 2s = 3r → 2 | r dan r | 2 (karena FPB(r, s) = 1), sehingga r = 2 dan s = 3. Latihan: Jelaskan bagaimana membagi pembilang dan penyebut oleh FPB menghasilkan bentuk tereduksi unik.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada bilangan rasional positif.</p>
  <h4>Keterkaitan</h4><p>Memperkuat kepastian penyederhanaan pecahan Buku 01 Bab 5.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat q, s lebih dari 0 sehingga muncul bentuk (−2)/(−3).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat pola pembuktian kontradiksi berbasis eksponen prima</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.4 — Mencatat pola pembuktian kontradiksi berbasis eksponen prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum template logis: tulis persamaan → pilih satu prima p → bandingkan eksponen kiri dan kanan.</p>
  <h4>Poin bahasan</h4><p>Merangkum template logis: tulis persamaan → pilih satu prima p → bandingkan eksponen kiri dan kanan; Gunakan fakta vₚ(a·b) = vₚ(a) + vₚ(b) dan vₚ(aᵏ) = k·vₚ(a); waspadai: Salah menulis vₚ(a + b) = vₚ(a) + vₚ(b) (sifat penjumlahan tidak berlaku seperti itu!).</p>
  <h4>Definisi &amp; notasi</h4><p>Analisis valuasi p-adik vₚ(n) (eksponen tertinggi p yang membagi n) merubah persoalan perkalian menjadi penjumlahan eksponen sederhana (Niven, Zuckerman, dan Montgomery, 1991, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta vₚ(a·b) = vₚ(a) + vₚ(b) dan vₚ(aᵏ) = k·vₚ(a).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membuktikan 2ˣ = 3ʸ hanya punya solusi x = y = 0 di ℤ≥0, tinjau v₂: kiri bernilai x, kanan bernilai 0, memaksa x = 0 dan y = 0. Latihan: Gunakan v₅ untuk membuktikan 5ˣ ≠ 10ʸ untuk semua x, y ≥ 1.</p>
  <h4>Batas Cakupan</h4><p>Pengantar notasi ringan vₚ tanpa masuk analisis p-adik.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan pembuktian Bab 17.A–B.</p>
  <h4>Kesalahan umum</h4><p>Salah menulis vₚ(a + b) = vₚ(a) + vₚ(b) (sifat penjumlahan tidak berlaku seperti itu!).</p>
  </details>

  <details>
  <summary><h3>E. Menguji ulang seluruh argumen sebelum kajian kasus akhir</h3></summary>
  <p><strong>Catatan:</strong> Unit 17.5 — Menguji ulang seluruh argumen sebelum kajian kasus akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan setiap klaim eksponen pada pembuktian merujuk tegas ke ketunggalan Teorema Dasar Aritmatika.</p>
  <h4>Poin bahasan</h4><p>Memastikan setiap klaim eksponen pada pembuktian merujuk tegas ke ketunggalan Teorema Dasar Aritmatika; Periksa ulang tiap baris: apakah p benar prima? apakah nol/negatif sudah dikecualikan?; waspadai: Menggunakan vₚ pada bilangan 0 tanpa mencatat bahwa vₚ(0) tidak terhingga.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketelitian merujuk hipotesis (a, b ∈ ℤ⁺, p prima, FPB = 1) menjaga seluruh pembuktian tetap sah (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ulang tiap baris: apakah p benar prima? apakah nol/negatif sudah dikecualikan?</p>
  <h4>Contoh &amp; latihan</h4><p>Bukti √n irasional bekerja tepat karena n ≥ 1 tidak berupa kuadrat dan p memiliki eksponen ganjil. Latihan: Tulis satu kalimat merangkum peran sentral Teorema Dasar Aritmatika dalam Buku 02.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum kajian kasus terpadu Bab 18.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penerapan akhir di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan vₚ pada bilangan 0 tanpa mencatat bahwa vₚ(0) tidak terhingga.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus pembagi persekutuan dari faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menerapkan faktorisasi prima penuh untuk membedah pembagi persekutuan, FPB, KPK, dan banyak pembagi persekutuan dari dua bilangan besar.</p>

  <details>
  <summary><h3>A. Membaca data dan memfaktorkan kedua bilangan secara kanonik</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.1 — Membaca data dan memfaktorkan kedua bilangan secara kanonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah pasangan (360, 540) menjadi bentuk kanonik prima rapi sebagai langkah awal kajian.</p>
  <h4>Poin bahasan</h4><p>Memecah pasangan (360, 540) menjadi bentuk kanonik prima rapi sebagai langkah awal kajian; Tulis kedua faktorisasi dalam kolom sejajar agar setiap prima yang sama mudah dibandingkan; waspadai: Lupa menyertakan faktor 5 karena terburu-buru menghentikan pemfaktoran di angka 10.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembagi persekutuan dari dua bilangan a dan b tepat sama dengan himpunan semua pembagi dari FPB(a, b) (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis kedua faktorisasi dalam kolom sejajar agar setiap prima yang sama mudah dibandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Data kasus: 360 = 2^3·3^2·5 dan 540 = 2^2·3^3·5. Prima yang muncul pada keduanya adalah 2, 3, dan 5. Latihan: Siapkan bentuk kanonik sejajar untuk pasangan (420, 630).</p>
  <h4>Batas Cakupan</h4><p>Studi kasus ilustratif bilangan tiga digit.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik Bab 6 dan Bab 16 secara langsung.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor 5 karena terburu-buru menghentikan pemfaktoran di angka 10.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung FPB, KPK, dan banyak pembagi persekutuan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.2 — Menghitung FPB, KPK, dan banyak pembagi persekutuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan nilai FPB, KPK, serta τ(FPB) tanpa mendaftar semua pembagi satu per satu.</p>
  <h4>Poin bahasan</h4><p>Menentukan nilai FPB, KPK, serta τ(FPB) tanpa mendaftar semua pembagi satu per satu; Ambil eksponen min tiap prima untuk FPB, max untuk KPK, lalu hitung ∏ (min(αᵢ, βᵢ) + 1); waspadai: Mengira banyak pembagi persekutuan adalah τ(a) + τ(b) atau FPB/2.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak pembagi persekutuan positif dari a dan b tepat sama dengan τ(FPB(a, b)) (Burton, 2011, Bab 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil eksponen min tiap prima untuk FPB, max untuk KPK, lalu hitung ∏ (min(αᵢ, βᵢ) + 1).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk (360, 540): FPB = 2²·3²·5 = 180; KPK = 2³·3³·5 = 1.080; banyak pembagi persekutuan positif = τ(180) = (2+1)(2+1)(1+1) = 18 buah. Latihan: Hitung FPB, KPK, dan banyak pembagi persekutuan positif untuk (420, 630).</p>
  <h4>Batas Cakupan</h4><p>Mencakup pasangan dua bilangan bulat positif.</p>
  <h4>Keterkaitan</h4><p>Memadukan Bab 7.B dan Bab 8.B dalam satu contoh lengkap.</p>
  <h4>Kesalahan umum</h4><p>Mengira banyak pembagi persekutuan adalah τ(a) + τ(b) atau FPB/2.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan daftar pembagi persekutuan dan cek silang Euclidean</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.3 — Menyimpulkan daftar pembagi persekutuan dan cek silang Euclidean.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan FPB dari faktorisasi terhadap algoritma Euclidean sebagai uji independen.</p>
  <h4>Poin bahasan</h4><p>Membandingkan FPB dari faktorisasi terhadap algoritma Euclidean sebagai uji independen; Jalankan Euclidean: 540 = 360·1 + 180 → 360 = 180·2 + 0 ⇒ FPB = 180 (cocok 100%!); waspadai: Hanya mempercayai satu jalur hitung tanpa cek perkalian balik.</p>
  <h4>Definisi &amp; notasi</h4><p>Validasi silang dua metode berbeda memastikan tidak ada kesalahan faktorisasi maupun salah bagi (Silverman, 2012, Bab 12).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan Euclidean: 540 = 360·1 + 180 → 360 = 180·2 + 0 ⇒ FPB = 180 (cocok 100%!).</p>
  <h4>Contoh &amp; latihan</h4><p>Identitas FPB·KPK juga cocok: 180 × 1.080 = 194.400 = 360 × 540. Seluruh 18 pembagi persekutuan adalah pembagi dari 180: {1,2,3,4,5,6,9,10,12,15,18,20,30,36,45,60,90,180}. Latihan: Lakukan cek silang Euclidean dan identitas FPB·KPK untuk (420, 630).</p>
  <h4>Batas Cakupan</h4><p>Prosedur validasi ganda akhir buku.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 02 kembali ke algoritma Euclidean Buku 01 Bab 5.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya mempercayai satu jalur hitung tanpa cek perkalian balik.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas analisis pembagi persekutuan</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.4 — Menyusun laporan ringkas analisis pembagi persekutuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum data, faktorisasi kanonik, FPB, KPK, jumlah pembagi bersama, dan bukti cek silang dalam satu tabel.</p>
  <h4>Poin bahasan</h4><p>Merangkum data, faktorisasi kanonik, FPB, KPK, jumlah pembagi bersama, dan bukti cek silang dalam satu tabel; Cantumkan baris: Pasangan | Kanonik a &amp;amp; b | FPB | KPK | τ(FPB) | Cek FPB·KPK; waspadai: Menampilkan angka 180 dan 1.080 tanpa menyertakan τ(FPB) yang diminta kajian kasus.</p>
  <h4>Definisi &amp; notasi</h4><p>Laporan ringkas yang terstruktur memudahkan pembaca memverifikasi seluruh angka kunci dalam sekali lihat (Rosen, 2011, Bab 3).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cantumkan baris: Pasangan | Kanonik a &amp;amp; b | FPB | KPK | τ(FPB) | Cek FPB·KPK.</p>
  <h4>Contoh &amp; latihan</h4><p>Ringkasan: &#x27;(360, 540) → FPB=180, KPK=1.080, 18 pembagi bersama; terverifikasi Euclidean &amp;amp; hasil kali 194.400.&#x27; Latihan: Tulis ringkasan satu kalimat serupa untuk pasangan (252, 378).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyajian hasil akhir yang jelas.</p>
  <h4>Keterkaitan</h4><p>Menerapkan disiplin dokumentasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menampilkan angka 180 dan 1.080 tanpa menyertakan τ(FPB) yang diminta kajian kasus.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat verifikasi penutup dan jembatan ke Buku 03</h3></summary>
  <p><strong>Catatan:</strong> Unit 18.5 — Mencatat verifikasi penutup dan jembatan ke Buku 03.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menutup Buku 02 sekaligus mengarahkan kelanjutan belajar pada rumpun Keterbagian, Keprimaan, dan Faktorisasi.</p>
  <h4>Poin bahasan</h4><p>Menutup Buku 02 sekaligus mengarahkan kelanjutan belajar pada rumpun Keterbagian, Keprimaan, dan Faktorisasi; Lakukan daftar periksa akhir 3 butir: (1) p ≠ 1 pada semua faktor, (2) semua eksponen kanonik benar, (3) hasil cek silang cocok; waspadai: Mengira faktorisasi prima lebih cepat daripada Euclidean untuk bilangan sangat besar ratusan digit.</p>
  <h4>Definisi &amp; notasi</h4><p>Penguasaan keprimaan, Lemma Euclid, Teorema Dasar Aritmatika, dan fungsi τ(n) membuka jalan ke kajian faktorisasi lanjutan dan sifat prima berikutnya (Hardy dan Wright, 2008, Bab 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan daftar periksa akhir 3 butir: (1) p ≠ 1 pada semua faktor, (2) semua eksponen kanonik benar, (3) hasil cek silang cocok.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketiga butir terverifikasi tepat pada kasus (360, 540). Kajian Buku 02 tuntas dan berlanjut ke Buku 03 (Keterbagian, Keprimaan, dan Faktorisasi). Latihan: Rangkum perbedaan utama peran algoritma Euclidean (Buku 01) vs faktorisasi prima (Buku 02).</p>
  <h4>Batas Cakupan</h4><p>Penutup Buku 02; distribusi prima asimtotik lanjutan dibahas di Buku 04 dan faktorisasi algoritmik cepat menjadi milik Ilmu Komputer.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 02 (Keprimaan dan Teorema Dasar Aritmatika) menuju Buku 03.</p>
  <h4>Kesalahan umum</h4><p>Mengira faktorisasi prima lebih cepat daripada Euclidean untuk bilangan sangat besar ratusan digit.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2><ul>
<li>Burton, D. M. (2011). <em>Elementary Number Theory</em> (Ed. 7). McGraw-Hill.</li>
<li>Hardy, G. H., &amp; Wright, E. M. (2008). <em>An Introduction to the Theory of Numbers</em> (Ed. 6). Oxford University Press.</li>
<li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Ed. 5). Wiley.</li>
<li>Rosen, K. H. (2011). <em>Elementary Number Theory and Its Applications</em> (Ed. 6). Addison-Wesley. https://openlibrary.org/books/OL26384760M/Elementary_number_theory_and_its_applications_-_6._ed.</li>
<li>Silverman, J. H. (2012). <em>A Friendly Introduction to Number Theory</em> (Ed. 4). Pearson.</li>
</ul>
