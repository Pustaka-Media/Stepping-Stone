<h1>Matriks dan Determinan: Operasi, Invers, dan Penyelesaian Sistem</h1>

<h2>Daftar Bab Buku 08</h2>

<details>
<summary><h2>Bab 1: Entri, ukuran, dan identitas matriks</h2></summary>

<p><strong>Catatan:</strong> Matriks adalah objek berindeks; ukuran dan posisi entri menentukan makna serta operasi yang dapat diterapkan. Semua entri dalam bab ini real.</p>

<details>
<summary><h3>A. Indeks baris dan kolom</h3></summary>

<p><strong>Catatan:</strong> Indeks pertama menunjukkan baris, indeks kedua kolom. Urutan ini menentukan posisi entri.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membaca posisi entri, menentukan ukuran matriks, dan menggunakan batas indeks dengan benar.</p>

<h4>Poin bahasan</h4>
<p>Untuk A berukuran m×n, indeks baris i memenuhi 1≤i≤m dan kolom j memenuhi 1≤j≤n. Entri aᵢⱼ berada pada baris ke-i, kolom ke-j. Ukuran ditulis dengan jumlah baris terlebih dahulu; aᵢⱼ tidak dapat ditukar menjadi aⱼᵢ tanpa mengubah posisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Matriks A=(aᵢⱼ) berukuran m×n memiliki m baris, n kolom, dan aᵢⱼ∈ℝ untuk indeks yang sah; m,n bilangan bulat positif. Jika A=[[a, b, c], [d, e, f]], maka a₂₃=f.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menentukan aᵢⱼ, pastikan ukuran dan batas kedua indeks, lalu pilih baris ke-i dan kolom ke-j. Indeks di luar batas tidak terdefinisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4, −2, 7], [0, 5, 3], [8, 1, −6]]. Langkah 1: Tiga baris dan tiga kolom berarti ukuran 3×3. Langkah 2: Baris kedua kolom ketiga bernilai 3, jadi a₂₃=3. Langkah 3: Baris ketiga kolom pertama bernilai 8, jadi a₃₁=8. Hasil akhir: ukuran A 3×3, a₂₃=3, a₃₁=8. Verifikasi: kedua indeks berada dalam rentang 1–3 dan dibaca menurut urutan baris, lalu kolom. Latihan: Untuk B=[[6, 2], [−3, 9], [4, 0], [7, −1]], tentukan ukuran B, b₄₂, dan b₂₁.</p>

<h4>Batas Cakupan</h4>
<p>Indeks hanya merujuk entri yang ada; susunan dibaca per baris dan semua entri dianggap real.</p>

<h4>Keterkaitan</h4>
<p>Indeks menjadi dasar penjumlahan entri dan aturan baris-kolom dalam perkalian matriks. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>B. Kesamaan matriks dan ukuran</h3></summary>

<p><strong>Catatan:</strong> Periksa ukuran sebelum membandingkan entri. Matriks sama jika bentuk dan semua entri berpadanannya sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menguji kesamaan dua matriks dan menentukan variabel yang memenuhi persamaan matriks.</p>

<h4>Poin bahasan</h4>
<p>Kesamaan mensyaratkan ukuran sama serta kesamaan semua entri pada posisi berpadanan. Persamaan matriks dapat diuraikan menjadi persamaan skalar; satu entri berbeda cukup untuk menyimpulkan matriks tidak sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>A=B jika dan hanya jika ukurannya sama dan aᵢⱼ=bᵢⱼ untuk setiap indeks sah. Jika ukuran berbeda, A≠B. Kesamaan ukuran dan entri merupakan syarat perlu sekaligus cukup.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan ukuran kedua matriks. Jika berbeda, keduanya tidak sama; jika sama, bandingkan semua posisi. Untuk mencari variabel, samakan entri berpadanan, selesaikan persamaan, lalu substitusikan hasilnya ke seluruh entri terkait.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan x dan y agar [[2x, 3], [−1, y−2]]=[[8, 3], [−1, 5]]. Langkah 1: Ukuran kedua ruas 2×2. Langkah 2: 2x=8, sehingga x=4. Langkah 3: y−2=5, sehingga y=7. Langkah 4: Entri lain cocok, 3=3 dan −1=−1. Hasil akhir: x=4 dan y=7. Verifikasi: substitusi memberi [[8, 3], [−1, 5]] pada kedua ruas. Latihan: Tentukan p dan q agar [[p+1, −4], [6, 2q]]=[[9, −4], [6, 10]].</p>

<h4>Batas Cakupan</h4>
<p>Daftar bilangan yang sama tidak menjamin kesamaan; ukuran dan posisi entri harus cocok.</p>

<h4>Keterkaitan</h4>
<p>Kesamaan per entri digunakan untuk membuktikan hukum operasi dan membaca persamaan matriks. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>C. Matriks baris dan matriks kolom</h3></summary>

<p><strong>Catatan:</strong> Orientasi komponen menentukan ukuran dan kemungkinan operasi; daftar angka yang sama dapat membentuk matriks berbeda.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan matriks baris dan kolom serta memeriksa ukuran hasil perkalian.</p>

<h4>Poin bahasan</h4>
<p>Matriks baris berukuran 1×n, matriks kolom n×1. AB terdefinisi jika jumlah kolom A sama dengan jumlah baris B. Hasil kali baris 1×n dengan kolom n×1 berukuran 1×1; urutan sebaliknya menghasilkan matriks n×n.</p>

<h4>Definisi &amp; notasi</h4>
<p>r=[[r₁, r₂, …, rₙ]] berukuran 1×n dan c=[[c₁], [c₂], …, [cₙ]] berukuran n×1. Entri rc adalah Σᵢ₌₁ⁿ rᵢcᵢ; entri ke-(i,j) pada cr adalah cᵢrⱼ, sehingga cr berukuran n×n.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika A berukuran m×n dan B berukuran p×q, AB terdefinisi tepat ketika n=p dan hasilnya m×q. Untuk rc, kalikan entri berpadanan lalu jumlahkan; untuk cr, susun hasil kali tiap entri c dengan tiap entri r. Jangan menukar urutan tanpa memeriksa ukuran.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: r=[[2, −1, 4]] dan c=[[3], [5], [−2]]. Langkah 1: Ukuran r 1×3 dan c 3×1, maka rc berukuran 1×1. Langkah 2: rc=[[2·3+(−1)·5+4·(−2)]]=[[6−5−8]]=[[-7]]. Langkah 3: cr berukuran 3×3; barisnya berturut-turut 3r=[[6, −3, 12]], 5r=[[10, −5, 20]], dan −2r=[[-4, 2, −8]]. Hasil akhir: rc=[[-7]] dan cr=[[6, −3, 12], [10, −5, 20], [−4, 2, −8]]. Verifikasi: ukuran hasil 1×1 dan 3×3 sesuai aturan perkalian. Latihan: Untuk u=[[1, 3]] dan v=[[−2], [4]], tentukan uv dan vu beserta ukurannya.</p>

<h4>Batas Cakupan</h4>
<p>Matriks 1×1 dapat ditulis sebagai satu bilangan, tetapi ukurannya tetap berguna untuk memeriksa operasi. Perkalian tidak terdefinisi jika ukuran dalam tidak cocok.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan ukuran menjadi dasar perkalian matriks dan membedakan hasil skalar dari matriks persegi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>D. Matriks nol dan identitas yang sesuai</h3></summary>

<p><strong>Catatan:</strong> Ukuran matriks nol dan identitas harus sesuai dengan faktor. Untuk matriks persegi panjang, identitas kiri dan kanan dapat berbeda ukuran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali matriks nol dan identitas serta memilih ukuran agar operasi terdefinisi.</p>

<h4>Poin bahasan</h4>
<p>Matriks nol Oₘₙ berukuran m×n dengan semua entri nol, tidak harus persegi. Iₙ berukuran n×n, dengan satu pada diagonal utama dan nol di luar diagonal. Untuk A berukuran m×n, IₘA=A dan AIₙ=A. Penjumlahan A+O memerlukan ukuran O yang sama dengan A.</p>

<h4>Definisi &amp; notasi</h4>
<p>(Iₙ)ᵢⱼ=1 jika i=j dan 0 jika i≠j. Oₘₙ adalah unsur netral penjumlahan bagi A berukuran m×n; identitas kiri dan kanan yang sesuai adalah Iₘ dan Iₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk A berukuran m×n, gunakan Oₘₙ pada penjumlahan, Iₘ untuk perkalian dari kiri dan Iₙ dari kanan. Periksa bahwa hasil tetap berukuran m×n. Iₖ berukuran k×k untuk k bilangan bulat positif.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, −1, 0], [4, 3, 5]] berukuran 2×3. Langkah 1: I₂=[[1, 0], [0, 1]] dan I₂A=[[1·2+0·4, 1·(−1)+0·3, 1·0+0·5], [0·2+1·4, 0·(−1)+1·3, 0·0+1·5]]=[[2, −1, 0], [4, 3, 5]]. Langkah 2: I₃=[[1, 0, 0], [0, 1, 0], [0, 0, 1]]; AI₃ mempertahankan setiap kolom, sehingga AI₃=[[2, −1, 0], [4, 3, 5]]. Hasil akhir: I₂A=A=AI₃. Verifikasi: kedua hasil berukuran 2×3, sama dengan A. Latihan: Untuk C=[[-2, 6], [1, 0], [3, 8]], tentukan ukuran identitas kiri dan kanan yang sesuai, lalu tuliskan kesamaan perkaliannya.</p>

<h4>Batas Cakupan</h4>
<p>Identitas selalu persegi, sedangkan matriks nol dapat persegi panjang. Identitas dengan ukuran yang tidak cocok tidak dapat dikalikan dalam urutan yang diminta.</p>

<h4>Keterkaitan</h4>
<p>Pemeriksaan ukuran mencegah penggantian faktor yang tidak sah dalam persamaan matriks. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>E. Persegi, diagonal, dan submatriks</h3></summary>

<p><strong>Catatan:</strong> Kenali bentuk matriks sebelum menggunakan determinan, yang hanya didefinisikan untuk matriks persegi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali matriks persegi dan diagonal serta membentuk submatriks dengan urutan indeks yang benar.</p>

<h4>Poin bahasan</h4>
<p>Matriks n×n disebut persegi; diagonal utamanya a₁₁, a₂₂, …, aₙₙ. Matriks diagonal adalah matriks persegi dengan semua entri di luar diagonal nol. Submatriks dibentuk dengan memilih baris dan kolom; urutan pilihan menentukan susunan entri.</p>

<h4>Definisi &amp; notasi</h4>
<p>A berukuran m×n persegi jika m=n. Entri aᵢᵢ berada pada diagonal utama untuk 1≤i≤min(m,n). Memilih baris i₁,…,iᵣ dan kolom j₁,…,jₛ menghasilkan submatriks r×s; submatriks tidak harus persegi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung m dan n untuk menentukan apakah A persegi; jika persegi, periksa semua entri di luar diagonal untuk menguji apakah diagonal. Untuk submatriks, pilih indeks baris dan kolom yang sah, ambil dalam urutan tertera, lalu catat ukuran r×s. Indeks berulang tidak digunakan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: M=[[5, 0, 0], [0, −2, 0], [0, 0, 7]] dan N=[[1, 4, 6], [2, 5, 8], [3, 7, 9], [0, −1, 2]]. Klasifikasikan M dan pilih dari N baris 2 dan 4 serta kolom 1 dan 3. Langkah 1: M berukuran 3×3, jadi persegi. Langkah 2: Semua entri di luar diagonal nol; M diagonal dengan diagonal utama 5, −2, 7. Langkah 3: Baris kedua N setelah memilih kolom 1 dan 3 menjadi [2, 8]. Langkah 4: Baris keempat menjadi [0, 2]. Hasil akhir: submatriks [[2, 8], [0, 2]], berukuran 2×2. Verifikasi: dua baris dan dua kolom dipilih dalam urutan yang diminta. Latihan: Untuk P=[[3, 1, 4, 2], [0, 6, −1, 5], [7, 2, 8, 9]], tentukan ukuran P, apakah P persegi, dan submatriks dari baris 3 dan 1 serta kolom 4 dan 2 dalam urutan tersebut.</p>

<h4>Batas Cakupan</h4>
<p>Submatriks umum berbeda dari minor dan kofaktor bertanda. Submatriks dapat berbentuk persegi panjang; determinan, minor, dan kofaktor dibahas dalam konteks berikutnya.</p>

<h4>Keterkaitan</h4>
<p>Matriks diagonal berguna untuk mempelajari struktur, sedangkan pemilihan baris dan kolom menjadi dasar pembentukan minor. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

</details>
<details>
<summary><h2>Bab 2: Penjumlahan, skalar, dan persamaan entri</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas operasi per entri pada matriks berukuran sama dan membedakannya dari perkalian matriks, yang memasangkan baris dan kolom.</p>

<details>
<summary><h3>A. Penjumlahan pada ukuran yang sama</h3></summary>

<p><strong>Catatan:</strong> Penjumlahan memakai entri pada posisi berpadanan, sehingga kedua matriks harus memiliki jumlah baris dan kolom yang sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan apakah dua matriks dapat dijumlahkan, menghitung jumlahnya, dan menggunakan sifat dasar penjumlahan.</p>

<h4>Poin bahasan</h4>
<p>Jika A,B ∈ ℝᵐˣⁿ, maka A+B terdefinisi dan berukuran m×n. Penjumlahan dilakukan per entri, bersifat komutatif dan asosiatif, serta matriks nol berukuran sama adalah identitas aditif.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A=[aᵢⱼ] dan B=[bᵢⱼ] berukuran sama, A+B=[aᵢⱼ+bᵢⱼ], yakni (A+B)ᵢⱼ=aᵢⱼ+bᵢⱼ. Jika ukurannya berbeda, A+B tidak terdefinisi. Matriks nol 0 berukuran m×n memenuhi A+0=0+A=A.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan ukuran A dan B sama, lalu hitung cᵢⱼ=aᵢⱼ+bᵢⱼ untuk setiap posisi dan susun hasil pada posisi semula. Ukuran hasil tetap m×n. Periksa bahwa tiap penjumlahan memakai entri berpadanan; menukar urutan matriks tidak mengubah hasil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung A+B untuk A=[[3, −2], [5, 1]] dan B=[[−1, 4], [2, 6]]. Keduanya 2×2, maka penjumlahan terdefinisi.<br>Baris pertama: 3+(−1)=2 dan −2+4=2. Baris kedua: 5+2=7 dan 1+6=7.<br>Jadi A+B=[[2, 2], [7, 7]]. Verifikasi: entri baris kedua kolom pertama ialah 5+2=7; pertukaran urutan juga memberi hasil sama.<br>Latihan: Hitung C+D untuk C=[[−3, 2], [4, 0]] dan D=[[5, −1], [−2, 8]], serta nyatakan ukuran hasil.</p>

<h4>Batas Cakupan</h4>
<p>Penjumlahan matriks berbeda ukuran tidak terdefinisi; jumlah entri yang sama saja tidak cukup, susunan baris dan kolom juga harus sama. Perkalian matriks tidak dibahas di sini.</p>

<h4>Keterkaitan</h4>
<p>Penjumlahan per entri adalah operasi dasar pada ruang matriks dan digunakan bersama perkalian skalar. Perkalian matriks pada Bab 3A memiliki syarat ukuran berbeda. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>B. Kelipatan skalar seluruh matriks</h3></summary>

<p><strong>Catatan:</strong> Perkalian skalar mengalikan setiap entri, bukan matriks dengan matriks. Ini berbeda dari operasi baris atau pembahasan determinan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung kelipatan skalar, termasuk skalar nol dan negatif, serta membedakan skalar dari matriks pengali.</p>

<h4>Poin bahasan</h4>
<p>Untuk c∈ℝ dan A∈ℝᵐˣⁿ, cA tetap berukuran m×n. Setiap entri, termasuk nol, dikalikan c; skalar negatif membalik tanda entri tak nol. Perkalian skalar distributif terhadap penjumlahan matriks.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika A=[aᵢⱼ], maka cA=[caᵢⱼ], atau (cA)ᵢⱼ=caᵢⱼ. Secara khusus, 0A adalah matriks nol seukuran A, 1A=A, dan (−1)A=−A, lawan aditif A.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan faktor adalah skalar c dan catat ukuran A. Kalikan setiap entri dengan c tanpa mengubah posisinya; ukuran hasil tetap sama. Jika c&lt;0, periksa tanda, dan jika c=0, semua entri hasil harus nol. cA bukan perkalian dua matriks.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung −3A untuk A=[[2, −1, 0], [−4, 3, 5]].<br>Baris pertama: (−3)·2=−6, (−3)·(−1)=3, (−3)·0=0. Baris kedua: (−3)·(−4)=12, (−3)·3=−9, (−3)·5=−15.<br>Jadi −3A=[[−6, 3, 0], [12, −9, −15]]. Verifikasi: tiap entri dikalikan −3 pada posisi yang sama; ukuran tetap 2×3.<br>Latihan: Hitung 4B untuk B=[[−2, 7], [0, −3], [5, 1]].</p>

<h4>Batas Cakupan</h4>
<p>Perkalian skalar seluruh matriks berbeda dari mengalikan satu baris atau kolom. Akibatnya pada determinan, termasuk det(cA)=cⁿdet(A) untuk A persegi berukuran n×n, dibahas pada bab determinan.</p>

<h4>Keterkaitan</h4>
<p>Perkalian skalar dan penjumlahan merupakan operasi dasar matriks. Efek mengalikan satu baris pada determinan berbeda dari mengalikan seluruh matriks dengan skalar. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>C. Pengurangan dan lawan aditif</h3></summary>

<p><strong>Catatan:</strong> Pengurangan didefinisikan sebagai penjumlahan dengan lawan aditif. Menambahkan kembali matriks pengurang membantu memeriksa tanda.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung A−B, mengenali syarat ukuran, dan menjelaskan bahwa pengurangan umumnya tidak komutatif.</p>

<h4>Poin bahasan</h4>
<p>A−B terdefinisi hanya jika ukuran A dan B sama. Lawan aditif −B diperoleh dengan mengalikan entri B dengan −1, sehingga A−B=A+(−B). Umumnya A−B≠B−A; keduanya sama pada keadaan khusus seperti A=B.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A,B∈ℝᵐˣⁿ, A−B=A+(−1)B dan (A−B)ᵢⱼ=aᵢⱼ−bᵢⱼ. Matriks nol memenuhi A−A=0, dan B−A=−(A−B).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A dan B berukuran m×n sama. Bentuk −B dengan mengganti bᵢⱼ menjadi −bᵢⱼ, lalu hitung A+(−B), atau langsung kurangkan entri berpadanan. Verifikasi bahwa (A−B)+B=A.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung A−B untuk A=[[6, −3], [2, 8]] dan B=[[4, 5], [−1, 3]].<br>−B=[[−4, −5], [1, −3]]. Maka baris pertama: 6+(−4)=2 dan −3+(−5)=−8; baris kedua: 2+1=3 dan 8+(−3)=5.<br>Jadi A−B=[[2, −8], [3, 5]]. Verifikasi: [[2, −8], [3, 5]]+[[4, 5], [−1, 3]]=[[6, −3], [2, 8]]=A.<br>Latihan: Hitung P−Q untuk P=[[−2, 9], [7, 1]] dan Q=[[3, −4], [5, 6]], lalu periksa dengan menambahkan Q kembali.</p>

<h4>Batas Cakupan</h4>
<p>Pengurangan matriks berbeda ukuran tidak terdefinisi dan urutannya harus dijaga: umumnya B−A bukan A−B. Pembagian oleh matriks tidak dibahas.</p>

<h4>Keterkaitan</h4>
<p>Lawan aditif memungkinkan persamaan penjumlahan disusun ulang tanpa mengubah kesetaraan. Pemindahan suku dalam persamaan matriks dibahas pada Bab 11A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>D. Persamaan linear dalam entri matriks</h3></summary>

<p><strong>Catatan:</strong> Jika matriks tak diketahui muncul melalui operasi per entri dan perkalian skalar, persamaan dapat diselesaikan pada setiap posisi seperti persamaan skalar. Ini berbeda dari AX=B yang melibatkan perkalian matriks.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan matriks tak diketahui dalam persamaan linear per entri serta memeriksa ukuran dan keunikan solusi.</p>

<h4>Poin bahasan</h4>
<p>Pada cX+A=B, semua matriks harus berukuran sama dan tiap posisi memenuhi cxᵢⱼ+aᵢⱼ=bᵢⱼ. Jika c≠0, solusi unik; jika c=0, solusi ada hanya jika A=B, dan saat itu setiap X yang sesuai memenuhi persamaan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A,B,X∈ℝᵐˣⁿ dan c∈ℝ, cX+A=B berarti cxᵢⱼ+aᵢⱼ=bᵢⱼ untuk semua indeks. Jika c≠0, X=(B−A)/c, dengan xᵢⱼ=(bᵢⱼ−aᵢⱼ)/c.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan semua ukuran sama. Kurangi A dari kedua sisi untuk memperoleh cX=B−A. Jika c≠0, kalikan dengan 1/c sehingga X=(1/c)(B−A), lalu substitusikan dan periksa tiap entri. Jika c=0, A=B berarti setiap X sesuai solusi; jika tidak, tidak ada solusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan X jika 3X+A=B, dengan A=[[1, 4], [−2, 0]] dan B=[[7, −2], [4, 9]].<br>B−A=[[7−1, −2−4], [4−(−2), 9−0]]=[[6, −6], [6, 9]]. Bagi setiap entri dengan 3: X=[[2, −2], [2, 3]].<br>Verifikasi: 3X=[[6, −6], [6, 9]], sehingga 3X+A=[[7, −2], [4, 9]]=B. Karena 3≠0, solusi ini unik.<br>Latihan: Tentukan Y dari 2Y+C=D, dengan C=[[3, −1], [5, 2]] dan D=[[1, 7], [−3, 8]], lalu verifikasi dengan substitusi.</p>

<h4>Batas Cakupan</h4>
<p>Persamaan di sini memakai penjumlahan, pengurangan, dan perkalian skalar. Pembagian hanya oleh skalar tak nol, bukan matriks. Persamaan dengan pengali matriks di kiri atau kanan memerlukan pembahasan tersendiri.</p>

<h4>Keterkaitan</h4>
<p>Penyelesaian per entri menjadi pembanding untuk AX=B dan persamaan yang melibatkan invers matriks. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3, §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>E. Pembuktian distributivitas skalar melalui entri</h3></summary>

<p><strong>Catatan:</strong> Dua matriks berukuran sama setara jika semua entri berpadanan sama. Bukti per entri menerapkan kriteria ini secara umum.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan c(A+B)=cA+cB dengan indeks sembarang dan sifat distributif bilangan real.</p>

<h4>Poin bahasan</h4>
<p>A dan B harus berukuran sama, misalnya m×n, dan c∈ℝ. Buktikan kesamaan untuk setiap indeks i,j yang sah; kesamaan seluruh entri menyimpulkan kesamaan matriks.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A,B∈ℝᵐˣⁿ dan c∈ℝ, entri (i,j) ruas kiri ialah [c(A+B)]ᵢⱼ=c(aᵢⱼ+bᵢⱼ), sedangkan ruas kanan ialah (cA+cB)ᵢⱼ=caᵢⱼ+cbᵢⱼ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih sembarang i,j dengan 1≤i≤m dan 1≤j≤n. Maka [c(A+B)]ᵢⱼ=c(aᵢⱼ+bᵢⱼ)=caᵢⱼ+cbᵢⱼ=(cA+cB)ᵢⱼ, menggunakan distributivitas di ℝ. Karena berlaku untuk semua i,j, c(A+B)=cA+cB. Ukuran dan domain tersebut memastikan operasi terdefinisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji identitas untuk c=−2, A=[[1, 3], [−2, 4]], dan B=[[5, −1], [6, 0]].<br>A+B=[[6, 2], [4, 4]], sehingga −2(A+B)=[[−12, −4], [−8, −8]].<br>−2A=[[−2, −6], [4, −8]] dan −2B=[[−10, 2], [−12, 0]], maka −2A+(−2B)=[[−12, −4], [−8, −8]].<br>Kedua ruas sama. Secara umum, untuk setiap i,j, −2(aᵢⱼ+bᵢⱼ)=−2aᵢⱼ−2bᵢⱼ.<br>Latihan: Buktikan per entri bahwa 4(P−Q)=4P−4Q untuk P,Q∈ℝ²ˣ³, lalu uji dengan P=[[2, −1, 3], [0, 5, −2]] dan Q=[[1, 4, −3], [6, −2, 7]].</p>

<h4>Batas Cakupan</h4>
<p>Contoh numerik hanya menguji satu skalar dan pasangan matriks, bukan membuktikan pernyataan umum. Bukti umum memakai distributivitas di ℝ dan kriteria kesamaan matriks berdasarkan semua entri.</p>

<h4>Keterkaitan</h4>
<p>Argumen per entri dapat membuktikan identitas operasi matriks lain jika ukuran dan domain dinyatakan tepat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §1.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

</details>
<details>
<summary><h2>Bab 3: Perkalian matriks yang terdefinisi</h2></summary>
<p><strong>Catatan:</strong> Periksa kecocokan dimensi dalam sebelum menghitung; tafsirkan hasil lewat baris, kolom, dan masukan.</p>
<details>
<summary><h3>A. Syarat ukuran produk dan bentuk hasil</h3></summary>
<p><strong>Catatan:</strong> Tentukan keterdefinisian dan ukuran AB; periksa BA terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan keterdefinisian AB dan BA serta ukuran hasil.</p>
<h4>Poin bahasan</h4><p>• Jika A berukuran m×n dan B n×p, dimensi dalam cocok.<br>• AB berukuran m×p, yaitu dimensi luar.<br>• BA memiliki syarat dan ukuran tersendiri.<br>• Matriks persegi tidak menjamin AB = BA.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝᵐˣⁿ dan B ∈ ℝⁿˣᵖ, AB terdefinisi dan berukuran m×p. Jika B berukuran p×m, BA terdefinisi bila p = m dan berukuran p×n.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat A = m×n dan B = q×p. AB terdefinisi jika n = q, berukuran m×p. Untuk BA, bandingkan p dengan m; jika cocok, ukurannya q×n.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[1, 2, 0], [−1, 3, 2]] (2×3), B = [[2, 1], [0, −2], [1, 4]] (3×2). Dimensi dalam cocok, jadi AB berukuran 2×2. Entri baris-kolom: 1×2 + 2×0 + 0×1 = 2; 1×1 + 2×(−2) + 0×4 = −3; (−1)×2 + 3×0 + 2×1 = 0; (−1)×1 + 3×(−2) + 2×4 = 1. Jadi AB = [[2, −3], [0, 1]]. <strong>Verifikasi:</strong> ukuran 2×2 sesuai dimensi luar, dan tiap entri memakai baris A serta kolom B. BA juga terdefinisi karena dimensi dalamnya 2, dengan ukuran 3×3.<br><strong>Latihan:</strong> Untuk A = [[2, 0, 1, −1], [3, 2, 0, 4]] dan B = [[1, 2], [0, −1], [3, 1], [2, 0]], tentukan keterdefinisian dan ukuran AB serta BA; hitung satu entri AB.</p>
<h4>Batas Cakupan</h4><p>AB terdefinisi tidak menjamin BA terdefinisi atau sama dengan AB. Aturan ukuran belum menghitung entri.</p>
<h4>Keterkaitan</h4><p>Pemeriksaan ukuran mendahului aturan baris-kolom pada Bab 3B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
<details>
<summary><h3>B. Aturan baris-kolom dan penjumlahan indeks</h3></summary>
<p><strong>Catatan:</strong> Tiap entri menjumlahkan hasil kali satu baris faktor kiri dan satu kolom faktor kanan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung entri dengan baris-kolom dan indeks yang tepat.</p>
<h4>Poin bahasan</h4><p>• Entri (i,j) memakai baris ke-i A dan kolom ke-j B.<br>• Indeks k melintasi dimensi dalam.<br>• Kalikan pasangan lalu jumlahkan; posisi faktor tidak dipasangkan langsung.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝᵐˣⁿ dan B ∈ ℝⁿˣᵖ, (AB)ᵢⱼ = Σₖ₌₁ⁿ aᵢₖbₖⱼ, dengan 1 ≤ i ≤ m dan 1 ≤ j ≤ p.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan ukuran cocok. Pilih (i,j), kalikan pasangan pada baris A dan kolom B untuk k = 1,…,n, lalu jumlahkan. Ulangi untuk m×p entri.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[2, −1, 3], [1, 0, 2]], B = [[1, 2], [−1, 3], [2, 0]]. Ukuran 2×3 dan 3×2 cocok. (AB)₁₁ = 2×1 + (−1)×(−1) + 3×2 = 9; (AB)₁₂ = 2×2 + (−1)×3 + 3×0 = 1; (AB)₂₁ = 1×1 + 0×(−1) + 2×2 = 5; (AB)₂₂ = 1×2 + 0×3 + 2×0 = 2. Jadi AB = [[9, 1], [5, 2]]. <strong>Verifikasi:</strong> entri (2,1) memakai baris kedua A dan kolom pertama B; hasil berukuran 2×2.<br><strong>Latihan:</strong> Hitung AB untuk A = [[0, 2, 1], [3, −1, 2]] dan B = [[2, 1], [1, 0], [−1, 3]]; tuliskan keempat entri.</p>
<h4>Batas Cakupan</h4><p>Jangan mengalikan posisi yang sama; jumlahkan atas indeks penghubung k.</p>
<h4>Keterkaitan</h4><p>Aturan ini mendasari tafsir kolom pada Bab 3C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
<details>
<summary><h3>C. Produk sebagai kumpulan aksi pada kolom</h3></summary>
<p><strong>Catatan:</strong> Kolom ke-j AB adalah A yang diterapkan pada kolom ke-j B.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menafsirkan dan menghitung kolom AB, termasuk beberapa masukan.</p>
<h4>Poin bahasan</h4><p>• Jika B = [b₁,…,bₚ], kolom ke-j AB ialah Abⱼ.<br>• A bekerja pada tiap kolom tanpa mengubah urutannya.<br>• Untuk A berukuran m×n, tiap kolom B harus punya n entri; aturannya sama.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk B = [b₁,…,bₚ] ∈ ℝⁿˣᵖ dan A ∈ ℝᵐˣⁿ, AB = [Ab₁,…,Abₚ] ∈ ℝᵐˣᵖ.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan B punya n baris. Hitung Abⱼ dengan aturan baris-kolom (atau kombinasi kolom A berbobot entri bⱼ), lalu tempatkan sebagai kolom ke-j dan ulangi sesuai urutan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[1, 2], [−2, 1]], B = [[2, 0, 1], [1, −1, 3]]. Kolom B: [2; 1], [0; −1], [1; 3]. Hasilnya Ab₁ = [1×2 + 2×1; (−2)×2 + 1×1] = [4; −3]; Ab₂ = [1×0 + 2×(−1); (−2)×0 + 1×(−1)] = [−2; −1]; Ab₃ = [1×1 + 2×3; (−2)×1 + 1×3] = [7; 1]. Jadi AB = [[4, −2, 7], [−3, −1, 1]]. <strong>Verifikasi:</strong> kolom kedua adalah Ab₂; tiap kolom berisi dua entri.<br><strong>Latihan:</strong> Untuk A = [[2, −1], [1, 3]] dan B = [[1, 2], [−2, 0]], hitung Ab₁ dan Ab₂, lalu susun AB.</p>
<h4>Batas Cakupan</h4><p>Jumlah entri kolom B harus sama dengan jumlah kolom A; bahasan ini tidak membangun teori transformasi abstrak.</p>
<h4>Keterkaitan</h4><p>Kolom identitas membantu menyusun kolom invers pada Bab 10B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
<details>
<summary><h3>D. Perbedaan produk biasa dan produk per entri</h3></summary>
<p><strong>Catatan:</strong> Ukuran sama tidak membuat produk baris-kolom sama dengan perkalian per entri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kedua operasi dan menunjukkan perbedaan hasilnya.</p>
<h4>Poin bahasan</h4><p>• AB memakai baris, kolom, dan penjumlahan indeks penghubung.<br>• Produk per entri mengalikan posisi sama.<br>• Produk per entri mensyaratkan ukuran sama; AB mensyaratkan dimensi dalam cocok.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk ukuran sama, (A∘B)ᵢⱼ = aᵢⱼbᵢⱼ. Sebaliknya, (AB)ᵢⱼ = Σₖ aᵢₖbₖⱼ. A∘B bukan nama lain AB.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk AB, cocokkan dimensi dalam dan gunakan baris-kolom. Untuk A∘B, pastikan ukuran sama lalu kalikan posisi yang sama. Operasi yang syarat ukurannya gagal tidak terdefinisi.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[2, 1], [0, 3]], B = [[1, 4], [2, −1]]. Keduanya 2×2. Entri AB: 2×1 + 1×2 = 4; 2×4 + 1×(−1) = 7; 0×1 + 3×2 = 6; 0×4 + 3×(−1) = −3. Jadi AB = [[4, 7], [6, −3]]. A∘B = [[2×1, 1×4], [0×2, 3×(−1)]] = [[2, 4], [0, −3]]. <strong>Verifikasi:</strong> posisi (1,1) bernilai 4 pada AB karena menjumlahkan dua hasil kali, tetapi 2 pada A∘B karena hanya mengalikan posisi sama.<br><strong>Latihan:</strong> Hitung AB dan A∘B untuk A = [[−1, 2], [3, 1]] dan B = [[4, 0], [−2, 5]]; bandingkan posisi (1,2).</p>
<h4>Batas Cakupan</h4><p>Produk per entri hanya pembanding, bukan pengganti produk biasa. Ukuran sama wajib untuk A∘B, bukan AB.</p>
<h4>Keterkaitan</h4><p>Pembedaan ini menguatkan aturan baris-kolom sebelum hukum produk pada Bab 4. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
<details>
<summary><h3>E. Perkalian berurutan pada masukan</h3></summary>
<p><strong>Catatan:</strong> Pada A(Bx), hitung faktor paling kanan dahulu; pertukaran urutan mengubah operasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung A(Bx) dan (AB)x serta memeriksa kesamaan saat ukuran cocok.</p>
<h4>Poin bahasan</h4><p>• Jika B berukuran n×p, x harus p×1 dan Bx berukuran n×1.<br>• Jika A berukuran m×n, A(Bx) berukuran m×1.<br>• AB berukuran m×p, maka (AB)x juga m×1.<br>• Hasil sama karena asosiativitas, bukan karena faktor dapat ditukar.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝᵐˣⁿ, B ∈ ℝⁿˣᵖ, x ∈ ℝᵖ, (AB)x = A(Bx) ∈ ℝᵐ.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan ukuran cocok; hitung y = Bx, lalu Ay. Sebagai pemeriksaan, hitung AB lalu (AB)x dan bandingkan.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[1, 3], [−1, 2]], B = [[2, 0], [1, 1]], x = [1; 1]. Bx = [2×1 + 0×1; 1×1 + 1×1] = [2; 2]. Maka A(Bx) = [1×2 + 3×2; (−1)×2 + 2×2] = [8; 2]. Pemeriksaan: AB = [[5, 3], [0, 2]], sehingga (AB)x = [5 + 3; 0 + 2] = [8; 2]. <strong>Verifikasi:</strong> kedua urutan menghasilkan [8; 2], sesuai asosiativitas dan kecocokan ukuran.<br><strong>Latihan:</strong> Untuk A = [[2, −1], [1, 2]], B = [[1, 1], [0, 2]], x = [2; −1], hitung Bx lalu A(Bx); periksa dengan (AB)x.</p>
<h4>Batas Cakupan</h4><p>Asosiativitas tidak mengizinkan pertukaran faktor: A(Bx) tidak otomatis sama dengan B(Ax).</p>
<h4>Keterkaitan</h4><p>Urutan operasi menjelaskan pembalikan urutan faktor invers pada Bab 9D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
<details>
<summary><h3>F. Pemeriksa satu entri dan satu kolom</h3></summary>
<p><strong>Catatan:</strong> Audit lokal dapat menemukan kesalahan, tetapi satu entri atau kolom benar tidak membuktikan seluruh produk benar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaudit ukuran, satu entri, dan satu kolom produk.</p>
<h4>Poin bahasan</h4><p>• Ukuran menguji keterdefinisian dan bentuk hasil.<br>• Uji entri dengan baris A dan kolom B yang sesuai.<br>• Uji kolom ke-j dengan Abⱼ.<br>• Audit lokal hanya mengesahkan bagian yang diperiksa.</p>
<h4>Definisi &amp; notasi</h4><p>Jika C diklaim AB, cᵢⱼ harus sama dengan hasil kali baris ke-i A dan kolom ke-j B; kolom ke-j C harus sama dengan Abⱼ.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan AB terdefinisi dan C berukuran benar. Hitung ulang entri pilihan; untuk kolom, hitung Abⱼ lalu bandingkan semua komponennya dengan C. Ketidakcocokan membantah klaim, tetapi kecocokan lokal belum membuktikannya.</p>
<h4>Contoh &amp; latihan</h4><p><strong>Contoh terhitung:</strong> A = [[1, 2, 1], [3, 0, −1]] (2×3), B = [[2, 1], [1, 4], [0, 2]] (3×2), maka AB harus 2×2. Entri: (AB)₁₁ = 1×2 + 2×1 + 1×0 = 4; (AB)₁₂ = 1×1 + 2×4 + 1×2 = 11; (AB)₂₁ = 3×2 + 0×1 + (−1)×0 = 6; (AB)₂₂ = 3×1 + 0×4 + (−1)×2 = 1. Jadi AB = [[4, 11], [6, 1]]. Klaim C = [[4, 11], [5, 1]] salah: c₂₁ seharusnya 6, bukan 5. Kolom pertama juga A[2; 1] = [4; 6], bukan [4; 5]. <strong>Verifikasi:</strong> satu ketidakcocokan entri atau komponen kolom cukup membantah klaim.<br><strong>Latihan:</strong> Uji klaim C = [[5, 2], [1, 8]] untuk A = [[2, 1, 0], [−1, 3, 2]] dan B = [[1, 2], [2, 0], [1, −1]]. Audit ukuran, c₂₁, dan kolom kedua.</p>
<h4>Batas Cakupan</h4><p>Satu entri atau kolom dapat membantah hasil, tetapi tidak membuktikan semua entri benar. Verifikasi lengkap memerlukan semua entri atau prosedur terverifikasi.</p>
<h4>Keterkaitan</h4><p>Audit ini berguna untuk produk berantai pada Bab 20A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Hukum produk dan kegagalan aturan skalar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan hukum perkalian matriks dan memberi contoh tandingan untuk komutativitas, pembatalan, serta hasil kali nol. Periksa ukuran dan urutan faktor; aturan skalar tidak berlaku otomatis.</p>

<details>
<summary><h3>A. Asosiativitas tanpa pertukaran faktor</h3></summary>
<p><strong>Catatan:</strong> Bukti berlaku untuk semua matriks berukuran kompatibel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan (AB)C=A(BC), memeriksa ukuran, dan membedakan pengelompokan dari pertukaran faktor.</p>
<h4>Poin bahasan</h4>
<p>Untuk A berukuran m×n, B n×p, dan C p×q, kedua hasil berukuran m×q. Asosiativitas mengubah tanda kurung, bukan urutan A, B, C; penataan ulang jumlah berhingga sah.</p>
<h4>Definisi &amp; notasi</h4>
<p>[(AB)C]ᵢⱼ=Σₗ₌₁ᵖΣₖ₌₁ⁿaᵢₖbₖₗcₗⱼ=[A(BC)]ᵢⱼ, untuk 1≤i≤m dan 1≤j≤q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa kecocokan ukuran. Kembangkan tiap entri: kedua pengelompokan menjumlahkan aᵢₖbₖₗcₗⱼ atas k=1,…,n dan l=1,…,p. Karena jumlahnya identik, semua entri sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2,1],[1,1]], B=[[1,2],[0,1]], C=[[1,1],[0,2]]. AB=[[2·1+1·0,2·2+1·1],[1·1+1·0,1·2+1·1]]=[[2,5],[1,3]]. Maka (AB)C=[[2·1+5·0,2·1+5·2],[1·1+3·0,1·1+3·2]]=[[2,12],[1,7]]. Sementara BC=[[1·1+2·0,1·1+2·2],[0·1+1·0,0·1+1·2]]=[[1,5],[0,2]], sehingga A(BC)=[[2·1+1·0,2·5+1·2],[1·1+1·0,1·5+1·2]]=[[2,12],[1,7]]. Verifikasi: hasil kedua pengelompokan sama. Latihan: Untuk D=[[1,0,2],[2,1,0]], E=[[1,1],[0,2],[1,0]], F=[[2,1],[1,0]], hitung (DE)F dan D(EF).</p>
<h4>Batas Cakupan</h4>
<p>Perlu ukuran kompatibel dan operasi bilangan real. Asosiativitas tidak menyatakan AB=BA.</p>
<h4>Keterkaitan</h4>
<p>Asosiativitas membantu pengelompokan produk dan rumus invers tanpa mengubah urutan faktor. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>B. Distributivitas kiri dan kanan</h3></summary>
<p><strong>Catatan:</strong> Kedua hukum distributif berbeda posisi; faktor tidak boleh dipindahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan distributivitas dengan ukuran tepat dan urutan faktor tetap.</p>
<h4>Poin bahasan</h4>
<p>A(B+C)=AB+AC dan (A+B)C=AC+BC. Matriks yang dijumlahkan harus berukuran sama; faktor yang tidak dibagikan tetap pada posisinya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A ∈ ℝᵐˣⁿ dan B,C ∈ ℝⁿˣᵖ, A(B+C)=AB+AC. Jika A,B ∈ ℝᵐˣⁿ dan C ∈ ℝⁿˣᵖ, (A+B)C=AC+BC.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan ukuran jumlah dan setiap produk cocok. Hitung produk dengan urutan faktor semula, lalu jumlahkan; jangan mengganti AC dengan CA tanpa bukti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2],[0,1]], B=[[2,0],[1,1]], C=[[0,1],[3,2]]. B+C=[[2,1],[4,3]], maka A(B+C)=[[1·2+2·4,1·1+2·3],[0·2+1·4,0·1+1·3]]=[[10,7],[4,3]]. AB=[[4,2],[1,1]] dan AC=[[6,5],[3,2]], jadi AB+AC=[[10,7],[4,3]]. Untuk hukum kanan, A+B=[[3,2],[1,2]], sehingga (A+B)C=[[6,7],[6,5]]. Juga BC=[[0,2],[3,3]], maka AC+BC=[[6,7],[6,5]]. Verifikasi: kedua hukum cocok entri demi entri. Latihan: Untuk P=[[2,1],[1,0]], Q=[[1,3],[0,2]], R=[[2,0],[1,1]], hitung P(Q+R), PQ+PR, (P+Q)R, dan PR+QR.</p>
<h4>Batas Cakupan</h4>
<p>Distributivitas tidak menukar faktor atau membuat produk tak kompatibel menjadi terdefinisi.</p>
<h4>Keterkaitan</h4>
<p>Distributivitas mendasari pengembangan kuadrat jumlah pada subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>C. Nonkomutativitas pada ukuran sama</h3></summary>
<p><strong>Catatan:</strong> Contoh memakai matriks persegi sama ukuran, sehingga AB dan BA terdefinisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan ketidakkomutatifan dengan menghitung dan membandingkan AB serta BA.</p>
<h4>Poin bahasan</h4>
<p>AB memakai baris A dan kolom B; BA memakai baris B dan kolom A. Urutan dapat mengubah hasil. Komutator AB−BA tidak selalu nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>A dan B komutatif jika AB=BA. Jika satu entri pada posisi sama berbeda, AB≠BA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan kedua produk terdefinisi dan berukuran sama. Hitung dengan aturan baris-kolom; satu entri berbeda cukup untuk membuktikan ketidaksetaraan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2],[0,1]], B=[[2,1],[1,0]]. AB=[[1·2+2·1,1·1+2·0],[0·2+1·1,0·1+1·0]]=[[4,1],[1,0]]. BA=[[2·1+1·0,2·2+1·1],[1·1+0·0,1·2+0·1]]=[[2,5],[1,2]]. Entri (1,1) berbeda: 4≠2, jadi AB≠BA. Verifikasi: AB−BA=[[2,−4],[0,−2]]≠O. Latihan: Untuk U=[[1,0],[2,1]] dan V=[[0,1],[1,1]], hitung UV dan VU; tentukan apakah komutatif.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menunjukkan hukum AB=BA tidak berlaku umum, bukan bahwa setiap pasangan tidak komutatif. Identitas komutatif dengan matriks persegi.</p>
<h4>Keterkaitan</h4>
<p>Urutan faktor juga penting pada transpose dan invers produk. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>D. Kuadrat jumlah dengan dua suku silang</h3></summary>
<p><strong>Catatan:</strong> Kuadrat jumlah memiliki dua suku silang berurutan berbeda; keduanya tidak otomatis dapat digabung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengembangkan (A+B)² dan mengenali syarat untuk merangkumnya menjadi A²+2AB+B².</p>
<h4>Poin bahasan</h4>
<p>(A+B)²=(A+B)(A+B)=A²+AB+BA+B². Suku silang menjadi 2AB hanya jika AB=BA.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A,B ∈ ℝⁿˣⁿ, A²=AA dan B²=BB. 2AB berarti AB+AB; menggantikan AB+BA sah jika AB=BA.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Distribusikan (A+B)(A+B), pertahankan A²+AB+BA+B², dan gabungkan suku silang hanya setelah membuktikan komutativitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,0],[0,0]], B=[[0,1],[1,0]]. A+B=[[1,1],[1,0]], maka (A+B)²=[[1·1+1·1,1·1+1·0],[1·1+0·1,1·1+0·0]]=[[2,1],[1,1]]. A²=[[1,0],[0,0]], AB=[[0,1],[0,0]], BA=[[0,0],[1,0]], B²=[[1,0],[0,1]]; jumlahnya [[2,1],[1,1]]. Karena AB≠BA, A²+2AB+B²=[[2,2],[0,1]] bukan hasil kuadrat. Verifikasi: pengembangan dua suku silang sama dengan perkalian langsung. Latihan: Untuk M=[[1,2],[0,1]] dan N=[[0,0],[1,0]], hitung (M+N)² dan M²+MN+NM+N²; periksa apakah MN=NM.</p>
<h4>Batas Cakupan</h4>
<p>Rumus binomial skalar hanya berlaku bila AB=BA; selain itu gunakan A²+AB+BA+B².</p>
<h4>Keterkaitan</h4>
<p>Pengembangan ini menerapkan distributivitas pada polinomial matriks dengan urutan produk tetap. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>E. Hasil kali nol dengan faktor tidak nol</h3></summary>
<p><strong>Catatan:</strong> Satu contoh faktor tak nol dengan hasil kali nol menyangkal aturan universal, bukan pembatalan dengan hipotesis tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memberi A≠O dan B≠O dengan AB=O serta membedakannya dari pembatalan untuk faktor invertibel.</p>
<h4>Poin bahasan</h4>
<p>Matriks singular dapat memetakan vektor tak nol ke nol. Kolom faktor kanan dapat berada dalam ruang nol faktor kiri.</p>
<h4>Definisi &amp; notasi</h4>
<p>Oₙ matriks nol n×n. Pembagi nol di sini berarti A≠Oₙ, B≠Oₙ, AB=Oₙ. Matriks singular tidak invertibel dan memiliki ruang nol tak trivial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih A yang menghapus komponen tertentu dan B tak nol dengan kolom dalam ruang nol A. Hitung AB dan pastikan A serta B sendiri tak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,1],[1,1]], B=[[1,−1],[−1,1]]. Keduanya tak nol. Baris pertama AB memberi (1·1+1·(−1),1·(−1)+1·1)=(0,0); baris kedua sama. Jadi AB=[[0,0],[0,0]]=O₂. Verifikasi: A≠O₂, B≠O₂, dan AB=O₂. Latihan: Temukan pasangan matriks tak nol 2×2 lain yang hasil kalinya O₂, lalu verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menyangkal “AB=O berarti A=O atau B=O” untuk semua matriks; tidak menyatakan setiap pasangan tak nol berproduk nol.</p>
<h4>Keterkaitan</h4>
<p>Contoh menegaskan perbedaan matriks singular dan invertibel; invers memungkinkan pembatalan dengan syarat tepat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>F. Pembatalan yang gagal tanpa hipotesis</h3></summary>
<p><strong>Catatan:</strong> AB=AC tidak selalu berarti B=C; A invertibel merupakan syarat cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun AB=AC dengan B≠C dan mengenali perlunya hipotesis pembatalan.</p>
<h4>Poin bahasan</h4>
<p>AB=AC setara dengan A(B−C)=O. Jika A singular, kolom B−C dapat berada dalam ruang nol A. Jika A invertibel, kalikan kiri dengan A⁻¹ untuk memperoleh B=C.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pembatalan kiri ialah AB=AC ⇒ B=C. Untuk A ∈ ℝᵐˣⁿ dan B,C ∈ ℝⁿˣᵖ, AB−AC=A(B−C). Jika A invertibel, A persegi dan A⁻¹A=I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk contoh kegagalan, pilih A singular dan B−C tak nol dengan kolom dalam ruang nol A; hitung AB dan AC. Untuk pembatalan sah, nyatakan A invertibel dan kalikan kedua ruas dengan A⁻¹ di kiri.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2],[2,4]], B=[[1,0],[0,1]], C=[[−1,0],[1,1]]. B≠C karena entri (1,1) berbeda. AB memiliki kolom (1,2) dan (2,4), jadi AB=[[1,2],[2,4]]. AC memiliki kolom (−1+2,−2+4)=(1,2) dan (2,4), jadi AC=[[1,2],[2,4]]. Verifikasi: AB=AC meski B≠C; B−C=[[2,0],[−1,0]] dan A(B−C)=O₂. Latihan: Ambil P=[[1,1],[1,1]] dan Q=I₂. Tentukan R≠Q dengan PQ=PR, lalu verifikasi kedua produk.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menunjukkan kegagalan tanpa invertibilitas. Jika A invertibel, AB=AC mengakibatkan B=C; pembatalan kanan memerlukan syarat sesuai pada faktor kanan.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi contoh hasil kali nol dan menyiapkan penggunaan invers pada persamaan matriks. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Transpose, simetri, dan jejak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas pertukaran indeks melalui transpose, sifat simetri, dan jejak. Transpose mengubah susunan serta ukuran matriks, bukan membalik operasi seperti invers. Sifat dibuktikan dari definisi entri dan ukuran; teorema spektral tidak dibahas.</p>

<details>
<summary><h3>A. Transpose dan ukuran hasil</h3></summary>

<p><strong>Catatan:</strong> Transpose menukar indeks; tuliskan ukuran hasil agar baris dan kolom tidak tertukar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membentuk transpose matriks persegi atau persegi panjang, menentukan ukurannya, dan memeriksa transpose ganda.</p>

<h4>Poin bahasan</h4>
<p>• Jika A berukuran m×n, Aᵀ berukuran n×m.<br>• (Aᵀ)ᵢⱼ=aⱼᵢ untuk 1 ≤ i ≤ n dan 1 ≤ j ≤ m.<br>• (Aᵀ)ᵀ=A.<br>• Transpose berlaku untuk semua ukuran matriks.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A=[aᵢⱼ] berukuran m×n, Aᵀ adalah matriks n×m dengan (Aᵀ)ᵢⱼ=aⱼᵢ. Contoh: [[a, b, c], [d, e, f]]ᵀ=[[a, d], [b, e], [c, f]].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bentuk Aᵀ dengan ukuran n×m, lalu tempatkan aⱼᵢ pada posisi (i,j). Susun entri menurut baris hasil; verifikasi dengan transpose ulang. Prosedur berlaku atas ℝ maupun himpunan skalar lain.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, −1, 4], [0, 3, 5]] berukuran 2×3, maka Aᵀ berukuran 3×2. Baris-baris A menjadi kolom-kolom hasil: Aᵀ=[[2, 0], [−1, 3], [4, 5]]. Verifikasi: (Aᵀ)ᵀ=[[2, −1, 4], [0, 3, 5]]=A. Latihan: Transposelah [[1, 6], [−2, 0], [3, 4]], tuliskan ukurannya, lalu periksa transpose gandanya.</p>

<h4>Batas Cakupan</h4>
<p>Transpose bukan invers. Aᵀ menukar indeks; A⁻¹, jika ada, memenuhi AA⁻¹=A⁻¹A=I dan invers biasa hanya berlaku untuk matriks persegi yang dapat dibalik. Matriks persegi panjang tetap memiliki transpose.</p>

<h4>Keterkaitan</h4>
<p>Ukuran dan pertukaran indeks menjadi dasar transpose hasil kali pada Bab 5C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>B. Transpose jumlah dan kelipatan skalar</h3></summary>

<p><strong>Catatan:</strong> Bukti per entri menjelaskan sifat transpose; penjumlahan memerlukan ukuran matriks yang sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan dan membuktikan linearitas transpose terhadap penjumlahan dan perkalian skalar real.</p>

<h4>Poin bahasan</h4>
<p>• Untuk A,B berukuran sama, (A+B)ᵀ=Aᵀ+Bᵀ.<br>• Untuk c ∈ ℝ, (cA)ᵀ=cAᵀ.<br>• Maka (A−B)ᵀ=Aᵀ−Bᵀ, jika ukuran cocok.<br>• Jika ukuran A dan B berbeda, A+B tidak terdefinisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika A=[aᵢⱼ] dan B=[bᵢⱼ] berukuran m×n, maka (A+B)ᵀ=Aᵀ+Bᵀ dan (cA)ᵀ=cAᵀ. Pada posisi (i,j), kedua sisi identitas pertama bernilai aⱼᵢ+bⱼᵢ; identitas kedua bernilai caⱼᵢ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan ukuran A dan B sama. Untuk tiap (i,j), [(A+B)ᵀ]ᵢⱼ=(A+B)ⱼᵢ=aⱼᵢ+bⱼᵢ=[Aᵀ+Bᵀ]ᵢⱼ. Untuk skalar, [(cA)ᵀ]ᵢⱼ=caⱼᵢ=c(Aᵀ)ᵢⱼ. Sifat ini berlaku atas ℝ maupun medan skalar lain.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 4], [−2, 3]] dan B=[[5, 0], [2, −1]]. A+B=[[6, 4], [0, 2]], sehingga (A+B)ᵀ=[[6, 0], [4, 2]]. Di sisi lain, Aᵀ=[[1, −2], [4, 3]] dan Bᵀ=[[5, 2], [0, −1]], jadi Aᵀ+Bᵀ=[[6, 0], [4, 2]]; kedua sisi sama. Untuk c=−2, (cA)ᵀ=[ [−2, 4], [8, −6] ]=−2Aᵀ. Latihan: Hitung (C−D)ᵀ dan Cᵀ−Dᵀ untuk C=[[2, −3], [1, 5]] dan D=[[0, 4], [−2, 6]], lalu bandingkan.</p>

<h4>Batas Cakupan</h4>
<p>Sifat ini tidak mempertahankan urutan faktor pada transpose produk; urutannya berbalik seperti pada Bab 5C.</p>

<h4>Keterkaitan</h4>
<p>Bukti per entri menggunakan definisi jumlah dan kelipatan skalar; transpose produk memerlukan argumen terpisah. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>C. Transpose hasil kali membalik urutan</h3></summary>

<p><strong>Catatan:</strong> Periksa ukuran dan nilai bersamaan; matriks persegi dapat menyamarkan kesalahan urutan. Rumus berlaku untuk matriks persegi maupun persegi panjang selama produk terdefinisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan dan menerapkan (AB)ᵀ=BᵀAᵀ dengan memperhatikan ukuran.</p>

<h4>Poin bahasan</h4>
<p>• Jika A berukuran m×n dan B berukuran n×p, AB berukuran m×p.<br>• (AB)ᵀ dan BᵀAᵀ sama-sama berukuran p×m.<br>• Entri (i,j) kedua sisi adalah Σₖ₌₁ⁿ aⱼₖbₖᵢ.<br>• Urutan faktor harus dibalik; AᵀBᵀ umumnya tidak terdefinisi atau tidak sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A berukuran m×n dan B berukuran n×p, [(AB)ᵀ]ᵢⱼ=Σₖ₌₁ⁿaⱼₖbₖᵢ. Sementara [BᵀAᵀ]ᵢⱼ=Σₖ₌₁ⁿbₖᵢaⱼₖ. Perkalian real komutatif, sehingga (AB)ᵀ=BᵀAᵀ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan kolom A sama dengan baris B; tentukan ukuran AB dan (AB)ᵀ; bentuk BᵀAᵀ dengan urutan terbalik, lalu cocokkan ukurannya. Untuk beberapa faktor, (A₁A₂…Aₖ)ᵀ=Aₖᵀ…A₂ᵀA₁ᵀ jika produk berurutan terdefinisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 2, −1], [3, 0, 2]] (2×3), B=[[2, 1], [−1, 4], [0, 3]] (3×2). Maka AB berukuran 2×2. Entri baris-kolomnya: 1·2+2·(−1)+(−1)·0=0; 1·1+2·4+(−1)·3=6; 3·2+0·(−1)+2·0=6; 3·1+0·4+2·3=9. Jadi AB=[[0, 6], [6, 9]] dan (AB)ᵀ=[[0, 6], [6, 9]]. Bᵀ=[[2, −1, 0], [1, 4, 3]] dan Aᵀ=[[1, 3], [2, 0], [−1, 2]]. Hasil BᵀAᵀ memiliki baris [2−2+0, 6+0+0]=[0, 6] dan [1+8−3, 3+0+6]=[6, 9]. Jadi BᵀAᵀ=(AB)ᵀ; keduanya berukuran 2×2. Latihan: Untuk P=[[2, 1], [−1, 3], [4, 0]] dan Q=[[1, 2, 0], [3, −2, 5]], hitung (PQ)ᵀ dan QᵀPᵀ, lalu cocokkan ukurannya.</p>

<h4>Batas Cakupan</h4>
<p>Rumus yang benar adalah BᵀAᵀ, bukan AᵀBᵀ. Ukuran yang cocok saja tidak membuktikan kesamaan nilai.</p>

<h4>Keterkaitan</h4>
<p>Pembalikan urutan juga muncul pada transpose invers produk; ukuran dan keterdefinisian tetap harus diperiksa. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>D. Simetris dan antisimetris real</h3></summary>

<p><strong>Catatan:</strong> Setiap matriks persegi real dapat diuraikan menjadi bagian simetris dan antisimetris dengan pembagian skalar biasa.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengenali matriks simetris dan antisimetris serta menguraikan matriks persegi real menjadi keduanya.</p>

<h4>Poin bahasan</h4>
<p>• S simetris jika Sᵀ=S, setara dengan sᵢⱼ=sⱼᵢ.<br>• K antisimetris jika Kᵀ=−K; diagonalnya nol karena kᵢᵢ=−kᵢᵢ.<br>• Untuk A ∈ ℝⁿˣⁿ, S=(A+Aᵀ)/2 simetris dan K=(A−Aᵀ)/2 antisimetris.<br>• A=S+K dan penguraiannya tunggal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sᵀ=S mendefinisikan matriks simetris; Kᵀ=−K mendefinisikan matriks antisimetris. Untuk A ∈ ℝⁿˣⁿ, tetapkan S=(A+Aᵀ)/2 dan K=(A−Aᵀ)/2. Karena 2 ≠ 0 di ℝ, pembagian sah, dan S+K=A.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung Aᵀ, lalu S dan K. Transpose memberi Sᵀ=(Aᵀ+A)/2=S dan Kᵀ=(Aᵀ−A)/2=−K. Pastikan S+K=A; dari Kᵀ=−K, diagonalnya memenuhi kᵢᵢ=−kᵢᵢ, jadi kᵢᵢ=0. Untuk keunikan, jika A=S₁+K₁, maka Aᵀ=S₁−K₁, sehingga S₁=(A+Aᵀ)/2 dan K₁=(A−Aᵀ)/2.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4, 7], [1, −2]], sehingga Aᵀ=[[4, 1], [7, −2]]. A+Aᵀ=[[8, 8], [8, −4]], jadi S=[[4, 4], [4, −2]]. A−Aᵀ=[[0, 6], [−6, 0]], jadi K=[[0, 3], [−3, 0]]. Verifikasi: Sᵀ=S, Kᵀ=[[0, −3], [3, 0]]=−K, dan S+K=[[4, 7], [1, −2]]=A; diagonal K nol. Latihan: Uraikan C=[[2, −5], [3, 6]] dan periksa Sᵀ=S, Kᵀ=−K, serta S+K=C.</p>

<h4>Batas Cakupan</h4>
<p>Konstruksi dibahas untuk matriks persegi real, bukan transpose konjugat, matriks Hermitian kompleks, atau teorema diagonal spektral.</p>

<h4>Keterkaitan</h4>
<p>Simetri menjadi hipotesis penting dalam pembahasan lanjutan; sifat spektralnya tidak dibuktikan di sini. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

<details>
<summary><h3>E. Jejak dan siklus dua faktor</h3></summary>

<p><strong>Catatan:</strong> Jejak menjumlahkan entri diagonal matriks persegi. Nilainya berguna untuk membandingkan produk, tetapi tidak menentukan seluruh matriks.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung tr(A), menggunakan linearitas jejak, dan membuktikan tr(AB)=tr(BA) saat kedua produk terdefinisi.</p>

<h4>Poin bahasan</h4>
<p>• Jejak matriks persegi adalah jumlah entri diagonalnya.<br>• Untuk matriks persegi seukuran, tr(A+B)=tr(A)+tr(B) dan tr(cA)=c tr(A).<br>• Jika A berukuran m×n dan B berukuran n×m, AB dan BA memiliki jejak sama.<br>• Kesamaan jejak tidak berarti AB=BA; ukurannya bahkan dapat berbeda.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A=[aᵢⱼ] ∈ ℝⁿˣⁿ, tr(A)=Σᵢ₌₁ⁿaᵢᵢ. Jika A ∈ ℝᵐˣⁿ dan B ∈ ℝⁿˣᵐ, tr(AB)=Σᵢ₌₁ᵐΣⱼ₌₁ⁿaᵢⱼbⱼᵢ, sedangkan tr(BA)=Σⱼ₌₁ⁿΣᵢ₌₁ᵐbⱼᵢaᵢⱼ. Kedua jumlah sama karena perkalian dan penjumlahan real komutatif.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menghitung jejak, pastikan matriks persegi lalu jumlahkan a₁₁,…,aₙₙ. Untuk siklus dua faktor, pastikan A berukuran m×n dan B berukuran n×m; hitung diagonal AB dan BA, lalu cocokkan suku aᵢⱼbⱼᵢ dengan bⱼᵢaᵢⱼ. Kesimpulannya kesamaan jejak, bukan kesamaan produk. Jika salah satu produk tak terdefinisi, rumus tidak berlaku.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: r=[[2, −1, 3]] berukuran 1×3 dan c=[[4], [0], [−2]] berukuran 3×1. rc=[[2·4+(−1)·0+3·(−2)]]=[[2]], jadi tr(rc)=2. cr=[[8, −4, 12], [0, 0, 0], [−4, 2, −6]], sehingga tr(cr)=8+0+(−6)=2. Verifikasi: 2·4+(−1)·0+3·(−2)=8+0−6=2; kedua jejak sama. Latihan: Untuk u=[[1, 3, −2]] dan v=[[2], [−1], [4]], hitung uv, vu, dan masing-masing jejak; verifikasi kesamaannya.</p>

<h4>Batas Cakupan</h4>
<p>Jejak hanya berlaku untuk matriks persegi. tr(AB)=tr(BA) tidak berarti AB=BA dan tidak mengizinkan pertukaran urutan faktor secara umum.</p>

<h4>Keterkaitan</h4>
<p>Jejak merangkum diagonal dan berbeda dari determinan, yang dibahas pada bab tersendiri; sifat spektrum tidak disimpulkan di sini. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>

</details>

</details>
<details>
<summary><h2>Bab 6: Matriks terstruktur dan pangkat eksak</h2></summary>
<p><strong>Catatan:</strong> Struktur diagonal, segitiga, nilpoten, dan idempoten menyederhanakan hasil kali serta pangkat. Perhatikan ukuran dan urutan faktor.</p>

<details>
<summary><h3>A. Perkalian diagonal kiri dan kanan</h3></summary>
<p><strong>Catatan:</strong> Diagonal kiri menskalakan baris; diagonal kanan menskalakan kolom. Urutan faktor penting karena perkalian matriks umumnya tidak komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan ukuran perkalian diagonal dan membedakan penskalaan baris dari kolom.</p>
<h4>Poin bahasan</h4>
<p>Untuk D=diag(d₁,…,dₘ), A berukuran m × n, dan E=diag(e₁,…,eₙ), berlaku (DA)ᵢⱼ=dᵢaᵢⱼ dan (AE)ᵢⱼ=aᵢⱼeⱼ. D berukuran m × m, E berukuran n × n; diagonal nol menghapus baris atau kolom terkait.</p>
<h4>Definisi &amp; notasi</h4>
<p>D=diag(d₁,…,dₘ) adalah matriks m × m dengan entri luar diagonal nol. Untuk A∈ℝᵐˣⁿ, ukuran pengali harus sesuai; ℝᵐˣⁿ menyatakan matriks real m × n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa ukuran. Pada DA, kalikan baris ke-i dengan dᵢ; pada AE, kalikan kolom ke-j dengan eⱼ. Periksa entri dan jangan tukar faktor: umumnya DA ≠ AD.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: D=diag(3,−1), E=diag(2,4), A=[[1, 2], [−2, 3]]. Untuk DA, baris [1, 2] dikali 3 menjadi [3, 6], dan [−2, 3] dikali −1 menjadi [2, −3]; jadi DA=[[3, 6], [2, −3]]. Untuk AE, kolom [1, −2]ᵀ dikali 2 menjadi [2, −4]ᵀ dan [2, 3]ᵀ dikali 4 menjadi [8, 12]ᵀ; jadi AE=[[2, 8], [−4, 12]]. Verifikasi: (DA)₂₁=(−1)(−2)=2 dan (AE)₁₂=2·4=8.</p>
<p>Latihan: Untuk A=[[2, −1, 3], [0, 4, −2]], hitung DA dengan D=diag(−2, 5) dan AE dengan E=diag(1, 3, −1).</p>
<h4>Batas Cakupan</h4>
<p>Ukuran pengali harus sesuai; pada A persegi panjang, pengali kiri dan kanan dapat berbeda ukuran. Transformasi umum yang mencampur baris atau kolom tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Penskalaan baris mendasari matriks elementer pada Bab 8B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4 dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>B. Penutupan produk segitiga</h3></summary>
<p><strong>Catatan:</strong> Struktur nol membuktikan bentuk hasil kali tanpa menghitung semua entri; urutan indeks menentukan argumen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan hasil kali matriks segitiga atas tetap segitiga atas dan menentukan diagonalnya.</p>
<h4>Poin bahasan</h4>
<p>Untuk U,V segitiga atas n × n, uᵢₖ=0 jika i&gt;k dan vₖⱼ=0 jika k&gt;j. Jika i&gt;j, tiap uᵢₖvₖⱼ nol; pada diagonal, hanya k=i yang mungkin tak nol, sehingga (UV)ᵢᵢ=uᵢᵢvᵢᵢ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks persegi segitiga atas bernilai nol di bawah diagonal. Karena (UV)ᵢⱼ=Σₖ₌₁ⁿuᵢₖvₖⱼ, untuk i&gt;j suku k&lt;i memiliki uᵢₖ=0, sedangkan k≥i&gt;j memberi vₖⱼ=0. Jadi (UV)ᵢⱼ=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan kedua matriks segitiga atas dan berukuran sama. Untuk i&gt;j, suku k&lt;i nol karena uᵢₖ=0; k≥i memberi k&gt;j sehingga vₖⱼ=0. Untuk i=j, hanya k=i mungkin tak nol, maka diagonal hasil kali uᵢᵢvᵢᵢ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: U=[[1, 2, −1], [0, 3, 4], [0, 0, 2]], V=[[2, 0, 1], [0, −1, 5], [0, 0, 3]]. Baris pertama UV: 1·2+2·0−1·0=2; 1·0+2·(−1)−1·0=−2; 1·1+2·5−1·3=8. Baris kedua: 0, 3·(−1)+4·0=−3, 3·5+4·3=27. Baris ketiga: 0, 0, 2·3=6. Jadi UV=[[2, −2, 8], [0, −3, 27], [0, 0, 6]]. Verifikasi: hasil tetap segitiga atas; diagonalnya 1·2=2, 3·(−1)=−3, 2·3=6.</p>
<p>Latihan: Hitung [[2, −1], [0, 4]][[−3, 5], [0, 2]] dan periksa bentuk serta diagonalnya.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk dua matriks persegi segitiga atas berukuran sama. Hasil kali matriks segitiga atas dan bawah umumnya tidak harus segitiga.</p>
<h4>Keterkaitan</h4>
<p>Diagonal hasil kali segitiga terkait aturan determinan matriks segitiga pada Bab 13D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4 dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>C. Pangkat nol dan pangkat positif</h3></summary>
<p><strong>Catatan:</strong> Pangkat matriks didefinisikan untuk matriks persegi. Hukum penjumlahan eksponen memakai matriks yang sama dan asosiativitas, bukan pertukaran matriks berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendefinisikan pangkat matriks persegi nonnegatif dan menghitung pangkat kecil secara teratur.</p>
<h4>Poin bahasan</h4>
<p>Untuk A∈ℝⁿˣⁿ, A⁰=Iₙ dan Aᵏ adalah hasil kali k faktor A untuk k≥1. Jika p,q≥0, AᵖAᵠ=Aᵖ⁺ᵠ. Pangkat negatif memerlukan A invertibel.</p>
<h4>Definisi &amp; notasi</h4>
<p>A¹=A, Aᵏ⁺¹=AᵏA untuk k≥1, dan A⁰=Iₙ, termasuk jika A matriks nol. IₙA=AIₙ=A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A berukuran n × n. Eksponen 0 memberi Iₙ; eksponen k≥1 berarti k faktor A. Gunakan Aᵏ⁺¹=AᵏA dan periksa ukuran hasil; AᵖAᵠ=Aᵖ⁺ᵠ berlaku untuk matriks yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 1], [0, 2]]. A²=AA=[[1·1+1·0, 1·1+1·2], [0·1+2·0, 0·1+2·2]]=[[1, 3], [0, 4]]. A³=A²A=[[1·1+3·0, 1·1+3·2], [0·1+4·0, 0·1+4·2]]=[[1, 7], [0, 8]]. Verifikasi: AA² memberi hasil sama, sesuai asosiativitas dan hukum pangkat.</p>
<p>Latihan: Untuk B=[[2, 0], [1, 1]], hitung B⁰, B², B³; tuliskan perkalian dan periksa ukuran hasil.</p>
<h4>Batas Cakupan</h4>
<p>Pangkat negatif memerlukan invers dan dibahas pada Bab 9E. Pangkat memakai perkalian matriks biasa, bukan perkalian entri demi entri.</p>
<h4>Keterkaitan</h4>
<p>Definisi pangkat mendukung Bab 9E dan hubungan determinan dengan pangkat pada Bab 15D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4 dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>D. Nilpoten dan berakhirnya pangkat</h3></summary>
<p><strong>Catatan:</strong> Matriks nilpoten dapat bukan nol, tetapi suatu pangkat positifnya nol; sifat ini memungkinkan perhitungan berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengenali nilpotensi melalui pangkat, membedakannya dari matriks nol, dan memeriksa identitas berhingga.</p>
<h4>Poin bahasan</h4>
<p>N persegi nilpoten jika Nʳ=O untuk suatu bilangan bulat positif r; indeksnya r terkecil. N≠O mungkin. Jika Nʳ=O, maka (I+N)(I−N+N²−…+(−1)ʳ⁻¹Nʳ⁻¹)=I.</p>
<h4>Definisi &amp; notasi</h4>
<p>O adalah matriks nol berukuran sesuai. Untuk N∈ℝⁿˣⁿ, Nʳ=O (r≥1) berarti N nilpoten. Identitas invers berhingga diperoleh dari pembatalan suku berurutan dan Nʳ=O.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan N persegi; hitung pangkat hingga Nʳ=O dengan r terkecil dan periksa terpisah apakah N=O. Untuk invers I+N, gunakan I−N+N²−…+(−1)ʳ⁻¹Nʳ⁻¹ lalu verifikasi perkalian.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: N=[[0, 1, 0], [0, 0, 2], [0, 0, 0]]. Dalam N², entri (1,3)=0·0+1·2+0·0=2; entri lain nol. Maka N²=[[0, 0, 2], [0, 0, 0], [0, 0, 0]]≠O, sedangkan N³=O. Jadi N tidak nol dan indeksnya 3. I−N+N²=[[1, −1, 2], [0, 1, −2], [0, 0, 1]]. Verifikasi: (I+N)(I−N+N²)=I−N+N²+N−N²+N³=I, sehingga (I+N)⁻¹=I−N+N².</p>
<p>Latihan: Untuk M=[[0, 0, 0], [3, 0, 0], [1, −2, 0]], hitung M² dan M³; tentukan nilpotensi dan indeksnya jika ada.</p>
<h4>Batas Cakupan</h4>
<p>Dibahas definisi, pangkat, dan identitas berhingga; bentuk Jordan dan klasifikasi umum tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Identitas invers I+N dapat diperiksa dengan definisi invers pada Bab 10E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4 dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>E. Idempoten dan pangkat yang menetap</h3></summary>
<p><strong>Catatan:</strong> Jika P²=P, semua pangkat positifnya P. Ini tidak berarti P invertibel atau P=I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan dengan induksi bahwa Pᵏ=P untuk k≥1 dan membedakan idempoten dari identitas maupun matriks invertibel.</p>
<h4>Poin bahasan</h4>
<p>P idempoten jika P²=P. Basis P¹=P; jika Pᵏ=P, maka Pᵏ⁺¹=PᵏP=PP=P. Idempoten tidak harus I. Jika ada x≠0 dengan Px=0, P singular dan tidak invertibel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk P∈ℝⁿˣⁿ, P²=P mengakibatkan Pᵏ=P untuk setiap k≥1. Iₙ idempoten, tetapi bukan satu-satunya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung P² dan bandingkan dengan P. Induksi: basis k=1; langkah Pᵏ⁺¹=PᵏP=PP=P. Untuk membuktikan tidak invertibel, cari x≠0 dengan Px=0; jika P punya invers, x=0, kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: P=[[1, 2], [0, 0]]. P² memiliki entri baris pertama 1·1+2·0=1 dan 1·2+2·0=2; baris kedua nol. Jadi P²=P dan P³=P²P=P. P bukan I karena entri (2,2)=0. Untuk x=[−2, 1]ᵀ≠0, Px=[−2+2, 0]ᵀ=[0, 0]ᵀ; maka P tidak invertibel. Verifikasi: matriks invertibel tidak mengirim vektor tak nol ke nol.</p>
<p>Latihan: Untuk Q=[[1, −1], [2, −2]], hitung Q² dan tentukan apakah Q idempoten; jika ya, tentukan Q⁴.</p>
<h4>Batas Cakupan</h4>
<p>Proyeksi ortogonal, hasil kali dalam, dan klasifikasi idempoten tidak dibahas. Ketidak-invertibelan berlaku pada contoh dengan vektor tak nol di inti; Iₙ idempoten dan invertibel.</p>
<h4>Keterkaitan</h4>
<p>Contoh idempoten membedakan pangkat menetap dari invertibilitas, terkait Bab 4E dan 9C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4 dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>

<details>
<summary><h3>F. Evaluasi polinomial pada satu matriks</h3></summary>
<p><strong>Catatan:</strong> Suku konstanta polinomial matriks menjadi kelipatan identitas; semua suku harus berukuran sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung p(A) dari koefisien dan pangkat; konstanta menjadi c₀Iₙ, bukan ditambahkan ke tiap entri.</p>
<h4>Poin bahasan</h4>
<p>Untuk p(t)=c₀+c₁t+…+cₖtᵏ dan A∈ℝⁿˣⁿ, p(A)=c₀Iₙ+c₁A+…+cₖAᵏ. Semua suku berukuran n × n; relasi pangkat dapat menyederhanakan hitungan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika p(t)=Σᵢ₌₀ᵏcᵢtⁱ, maka p(A)=Σᵢ₌₀ᵏcᵢAⁱ dengan A⁰=Iₙ. Suku konstanta c₀ berarti c₀Iₙ; semua suku harus seukuran.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A persegi dan catat koefisien. Hitung pangkat dari Iₙ, kalikan dengan koefisien, lalu jumlahkan entri bersesuaian. Verifikasi melalui perkalian atau relasi pangkat yang telah dibuktikan. Berlaku untuk polinomial berderajat berhingga.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[0, 1], [−1, 0]], p(t)=t²+2t+3. Perkalian AA memberi entri −1, 0, 0, −1, sehingga A²=[[-1, 0], [0, −1]]=−I₂. Maka p(A)=A²+2A+3I₂=2I₂+2A=[[2, 2], [−2, 2]]. Verifikasi: suku konstanta 3I₂; penjumlahan −I₂+3I₂ menghasilkan diagonal 2, sedangkan 2A memberi entri luar diagonal 2 dan −2.</p>
<p>Latihan: Untuk B=[[1, 2], [0, −1]] dan q(t)=2t²−t+4, hitung q(B), tuliskan B² dan gunakan 4I₂ sebagai suku konstanta.</p>
<h4>Batas Cakupan</h4>
<p>Hanya evaluasi polinomial pada satu matriks persegi dibahas; teorema Cayley–Hamilton, faktorisasi, dan kesimpulan umum dari satu contoh tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi polinomial memakai pangkat pada Bab 6C; hubungan lanjutan dibahas dalam materi eigen pada Buku 11. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4 dan §2.7; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Partisi dan aritmetika blok</h2></summary>

<p><strong>Catatan:</strong> Partisi merangkum operasi pada blok yang kompatibel. Blok tetap matriks: urutan perkalian dipertahankan dan penjumlahan hanya sah untuk ukuran yang sama.</p>

<details>
<summary><h3>A. Memilih partisi yang kompatibel</h3></summary>

<p><strong>Catatan:</strong> Partisi yang tepat menonjolkan struktur; partisi yang tidak cocok dapat membuat operasi tidak terdefinisi. Garis partisi hanya mengelompokkan entri.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menetapkan batas blok sesuai ukuran baris dan kolom serta memeriksa kompatibilitas partisi untuk perkalian.</p>

<h4>Poin bahasan</h4>
<p>• Partisi mengelompokkan baris atau kolom berturutan; ukuran kelompok boleh berbeda.<br>• Untuk M berukuran m × n, jumlah kelompok baris harus m dan kolom harus n.<br>• Perkalian blok mensyaratkan lebar blok kiri sama dengan tinggi blok kanan terkait.<br>• Blok persegi panjang dan nol tetap harus memenuhi ukuran operasi.</p>

<h4>Definisi &amp; notasi</h4>
<p>M=[[A, B], [C, D]] menyatakan empat blok. Jika M berukuran 3 × 4, dipartisi baris 2+1 dan kolom 1+3, maka A berukuran 2 × 1, B 2 × 3, C 1 × 1, dan D 1 × 3. Ukuran blok tidak harus sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Catat ukuran m × n; pilih kelompok baris berjumlah m dan kolom berjumlah n; gunakan batas yang sama pada matriks yang dioperasikan. Untuk perkalian, cocokkan lebar blok kiri dengan tinggi blok kanan serta ukuran blok yang dijumlahkan. Jika tidak cocok, perkalian blok tidak sah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Partisikan M=[[2, 1, 0, 4], [3, 5, 6, 1], [7, 2, 8, 9]] dengan baris 2+1 dan kolom 1+3. Maka A=[[2], [3]], B=[[1, 0, 4], [5, 6, 1]], C=[[7]], dan D=[[2, 8, 9]]. Ukurannya berturut-turut 2 × 1, 2 × 3, 1 × 1, dan 1 × 3. Verifikasi: tinggi blok 2+1=3 dan lebar 1+3=4, sesuai ukuran M.<br>Latihan: Partisikan N=[[4, 2, 1], [0, 3, 5], [6, 7, 8], [9, 1, 2]] dengan baris 1+3 dan kolom 2+1; nyatakan blok dan ukurannya, lalu periksa susunannya.</p>

<h4>Batas Cakupan</h4>
<p>Garis partisi bukan entri baru. Partisi boleh dipilih sesuai tujuan, tetapi operasi memerlukan batas yang cocok. Pemangkatan blok tersendiri mensyaratkan blok persegi.</p>

<h4>Keterkaitan</h4>
<p>Ukuran blok mengikuti syarat perkalian matriks Bab 3A dan mendasari aturan produk Bab 7B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>

</details>

<details>
<summary><h3>B. Aturan produk dua kali dua blok</h3></summary>

<p><strong>Catatan:</strong> Ukuran suku mendasari aturan produk. Blok adalah matriks, bukan skalar komutatif; urutan faktor tidak boleh ditukar.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung hasil kali dua matriks berpartisi dua baris dan dua kolom blok dengan urutan faktor terjaga.</p>

<h4>Poin bahasan</h4>
<p>• Tiap blok hasil menjumlahkan dua hasil kali dengan ukuran dalam yang cocok.<br>• Untuk X=[[A, B], [C, D]] berukuran (r₁+r₂) × (s₁+s₂), ukuran blok berturut-turut r₁ × s₁, r₁ × s₂, r₂ × s₁, r₂ × s₂.<br>• Partisi baris Y=[[E, F], [G, H]] harus berukuran s₁ dan s₂.<br>• Blok nol tetap harus berukuran tepat; umumnya BG ≠ GB.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dengan partisi kompatibel, [[A, B], [C, D]][[E, F], [G, H]]=[[AE+BG, AF+BH], [CE+DG, CF+DH]]. Misalnya AE dan BG sama-sama r₁ × t₁ sehingga dapat dijumlahkan. Notasi mengikuti pengelompokan, bukan aturan bebas atas simbol blok.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk X berukuran (r₁+r₂) × (s₁+s₂) dan Y berukuran (s₁+s₂) × (t₁+t₂), samakan partisi dalam s₁ dan s₂; kalikan dengan urutan tetap; pastikan dua suku tiap blok keluaran sama ukuran; lalu jumlahkan dan susun blok rᵢ × tⱼ. Ukuran dalam yang tak cocok membuat hasil kali tidak terdefinisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: X=[[1, 2], [3, 1]] dan Y=[[2, 1], [1, 0]], setiap blok berukuran 1 × 1. Blok kiri atas: 1·2+2·1=4; kanan atas: 1·1+2·0=1; kiri bawah: 3·2+1·1=7; kanan bawah: 3·1+1·0=3. Jadi XY=[[4, 1], [7, 3]]. Verifikasi baris-kolom memberi baris hasil [4, 1] dan [7, 3].<br>Latihan: Hitung [[2, 3], [1, 4]][[0, 5], [2, 1]] dengan aturan blok satu entri; tulis keempat perhitungan dan verifikasi.</p>

<h4>Batas Cakupan</h4>
<p>Aturan mengikuti kompatibilitas partisi dan sifat distributif. Blok tidak dapat dipertukarkan; umumnya AE ≠ EA meski keduanya terdefinisi.</p>

<h4>Keterkaitan</h4>
<p>Aturan ini merangkum perkalian biasa dan membantu memeriksa faktorisasi blok, termasuk faktorisasi Schur Bab 18B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>

</details>

<details>
<summary><h3>C. Blok diagonal sebagai masalah terpisah</h3></summary>

<p><strong>Catatan:</strong> Jika kedua blok silang nol, blok diagonal tidak saling memengaruhi dalam perkalian. Kesimpulan ini bergantung pada struktur nol dan partisi yang cocok.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung produk dan pangkat matriks blok diagonal serta menjelaskan pemisahan perhitungannya.</p>

<h4>Poin bahasan</h4>
<p>• diag(A, D) memiliki blok silang nol; A dan D harus persegi agar matriks keseluruhan persegi.<br>• Dengan ukuran cocok, diag(A, D)diag(E, H)=diag(AE, DH).<br>• Untuk k ≥ 1, diag(A, D)ᵏ=diag(Aᵏ, Dᵏ); untuk k=0 hasilnya identitas berukuran sesuai.<br>• Invers ada tepat jika kedua blok diagonal persegi dan invertibel.</p>

<h4>Definisi &amp; notasi</h4>
<p>diag(A, D)=[[A, 0], [0, D]]; blok nol berukuran sesuai dengan A dan D. Jika E dan H masing-masing seukuran dengan A dan D, hasil kalinya diag(AE, DH). Blok boleh berbeda ukuran, misalnya A 2 × 2 dan D 3 × 3.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Cocokkan ukuran A dengan E dan D dengan H; hitung AE dan DH terpisah; pertahankan blok silang nol. Pangkat dihitung pada tiap blok. Invers ada tepat saat A dan D invertibel, dengan diag(A, D)⁻¹=diag(A⁻¹, D⁻¹).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: P=diag([[1, 2], [0, 1]], [[3]]). Kuadrat blok pertama: [[1, 2], [0, 1]][[1, 2], [0, 1]]=[[1·1+2·0, 1·2+2·1], [0·1+1·0, 0·2+1·1]]=[[1, 4], [0, 1]]. Blok kedua: [3][3]=[9]. Jadi P²=diag([[1, 4], [0, 1]], [[9]]). Verifikasi: blok silang tetap nol dan ukuran hasil 3 × 3, sama dengan P.<br>Latihan: Untuk Q=diag([[2, 1], [1, 1]], [[−2]]), hitung Q² per blok dan nyatakan ukuran hasil.</p>

<h4>Batas Cakupan</h4>
<p>Blok diagonal harus persegi untuk dipangkatkan. Blok silang tak nol menghilangkan pemisahan sederhana; jika salah satu blok tidak invertibel, invers keseluruhan tidak ada.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan ini membantu analisis invers dan determinan blok diagonal pada Bab 18A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>

</details>

<details>
<summary><h3>D. Blok segitiga dengan pengaruh searah</h3></summary>

<p><strong>Catatan:</strong> Satu blok silang nol membentuk matriks segitiga blok, tetapi blok silang lain tetap dapat memengaruhi hasil kali. Bentuk segitiga tidak memisahkan semua blok.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengalikan matriks segitiga blok serta mengenali perubahan dan ukuran blok hasil.</p>

<h4>Poin bahasan</h4>
<p>• [[A, B], [0, D]] segitiga atas; [[A, 0], [C, D]] segitiga bawah.<br>• Produk matriks segitiga atas dengan partisi cocok tetap memiliki blok kiri bawah nol.<br>• Blok kanan atas hasil bergantung pada blok diagonal dan silang.<br>• Untuk blok persegi, determinan matriks segitiga blok adalah hasil kali determinan blok diagonal; B tetap dapat memengaruhi hasil lain.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan U=[[A, B], [0, D]] dan V=[[E, F], [0, H]] dengan ukuran cocok. Maka UV=[[AE, AF+BH], [0, DH]]. Blok kiri bawah nol karena sukunya mengandung faktor nol; blok kanan atas menggabungkan AF dan BH.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan partisi cocok; hitung AE dan DH serta AF+BH dengan ukuran suku sama; tetapkan blok kiri bawah nol dan periksa ukuran hasil. Jangan abaikan B atau F.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: U=[[2, 3], [0, 4]] dan V=[[5, 1], [0, 2]]. Blok kiri atas 2·5=10; kanan atas 2·1+3·2=8; kiri bawah 0·5+4·0=0; kanan bawah 0·1+4·2=8. Jadi UV=[[10, 8], [0, 8]]. Verifikasi: hasil tetap segitiga atas; blok kanan atas berasal dari dua suku kontribusi.<br>Latihan: Kalikan R=[[3, 2], [0, 1]] dan S=[[2, 4], [0, 6]]; hitung tiap blok dan periksa blok kiri bawah.</p>

<h4>Batas Cakupan</h4>
<p>Struktur segitiga blok memerlukan nol pada satu sisi diagonal blok; satu blok silang nol saja tidak menjadikan matriks blok diagonal. Invers segitiga blok memerlukan blok diagonal invertibel.</p>

<h4>Keterkaitan</h4>
<p>Aturan produk ini mendasari invers matriks segitiga blok Bab 18C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>

</details>

<details>
<summary><h3>E. Mengapa rumus ad−bc tidak berlaku untuk blok sembarang</h3></summary>

<p><strong>Catatan:</strong> Rumus determinan ad−bc berlaku untuk entri skalar. Penggantian skalar dengan blok tanpa syarat tambahan dapat gagal karena perkalian blok umumnya tidak komutatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membedakan rumus determinan skalar dari operasi blok dan memakai contoh tandingan untuk menguji klaim umum.</p>

<h4>Poin bahasan</h4>
<p>• Untuk skalar, det([[a, b], [c, d]])=ad−bc; untuk blok, AD dan BC adalah matriks.<br>• det(M) skalar, sedangkan AD−BC matriks; det(AD−BC) pun bukan rumus umum.<br>• Blok tidak selalu komutatif: AD−BC dapat berbeda dari AD−CB.<br>• Identitas determinan blok memerlukan hipotesis dan urutan perkalian yang tepat.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk M=[[A, B], [C, D]] dengan blok persegi berukuran sama, det(M) adalah skalar, sedangkan AD−BC matriks. Karena blok tidak selalu komutatif, rumus skalar tidak berlaku dengan sekadar mengganti huruf menjadi blok.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan M persegi; hitung det(M) dari matriks keseluruhan atau identitas blok yang syaratnya terpenuhi. Hitung kandidat seperti det(AD−BC) secara terpisah untuk dibandingkan. Contoh dengan ukuran sesuai tetapi nilai berbeda membantah rumus umum, bukan identitas bersyarat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil A=I₂, B=[[0, 1], [0, 0]], C=[[0, 0], [1, 0]], D=[[2, 0], [0, 3]]. Matriks keseluruhan M=[[1, 0, 0, 1], [0, 1, 0, 0], [0, 0, 2, 0], [1, 0, 0, 3]]. Tukar baris pertama dan keempat: perubahan tanda memberi det(M)=−det([[1, 0, 0, 3], [0, 1, 0, 0], [0, 0, 2, 0], [1, 0, 0, 1]]). Kurangi baris pertama dari baris keempat; diagonal menjadi 1, 1, 2, −2, sehingga determinan matriks setelah pertukaran ialah −4. Maka det(M)=4. Di sisi lain, AD=[[2, 0], [0, 3]], BC=[[1, 0], [0, 0]], jadi AD−BC=[[1, 0], [0, 3]] dan det(AD−BC)=3. Karena 4 ≠ 3, rumus kandidat gagal untuk blok ini.<br>Latihan: Ambil A=I₂, B=[[0, 0], [1, 0]], C=[[0, 1], [0, 0]], D=[[4, 0], [0, 2]]. Hitung determinan matriks blok dan det(AD−BC); tentukan apakah contoh membantah rumus umum.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tandingan tidak meniadakan identitas determinan blok bersyarat. Eliminasi blok memerlukan invertibilitas; nyatakan syarat, urutan, dan bentuk identitasnya.</p>

<h4>Keterkaitan</h4>
<p>Rumus determinan blok bersyarat diturunkan melalui faktorisasi Schur pada Bab 18D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.4; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>

</details>

</details>
<details>
<summary><h2>Bab 8: Matriks elementer dan jejak operasi</h2></summary>
<p><strong>Catatan:</strong> Operasi baris Buku 07 dapat ditulis sebagai perkalian kiri oleh matriks elementer; perkalian kanan mengubah kolom. Urutan operasi menentukan urutan faktor, sementara operasi invertibel mempertahankan solusi sistem.</p>

<details>
<summary><h3>A. Pertukaran baris melalui matriks permutasi</h3></summary>
<p><strong>Catatan:</strong> Matriks permutasi yang dikalikan dari kiri menukar baris sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membangun matriks penukar baris, menerapkannya pada matriks atau matriks diperbesar, dan memeriksa bahwa pertukaran dua kali mengembalikan susunan semula.</p>
<h4>Poin bahasan</h4>
<p>Matriks permutasi berasal dari Iₙ dengan menukar dua baris. PA menukar baris A; AP menukar kolom. P invertibel dan pertukaran baliknya adalah P sendiri.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk menukar baris pertama dan kedua, P=[[0, 1], [1, 0]]. Untuk A berukuran 2 × m, PA menukar baris A dan P²=I₂, sehingga P⁻¹=P. Umumnya P dibentuk dengan menukar dua baris Iₙ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menukar baris i dan j pada A ∈ ℝⁿˣᵐ: mulai dari Iₙ, tukar baris i dan j untuk membentuk P, lalu hitung PA. Pastikan hanya baris tersebut yang bertukar. Terapkan P lagi: P(PA)=A. Untuk menukar kolom, gunakan AP dengan P berukuran sesuai jumlah kolom A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tukar baris A=[[3, −1, 2], [4, 0, 5]]. Dengan P=[[0, 1], [1, 0]], PA=[[0×3+1×4, 0×(−1)+1×0, 0×2+1×5], [1×3+0×4, 1×(−1)+0×0, 1×2+0×5]]=[[4, 0, 5], [3, −1, 2]]. Verifikasi: P(PA)=A karena P²=I₂. Latihan: Bentuk P yang menukar baris kedua dan ketiga pada [[1, 4], [−2, 3], [5, 0]], lalu hitung PA.</p>
<h4>Batas Cakupan</h4>
<p>AP menukar kolom, bukan baris. Pertukaran baris tidak berarti A=PA.</p>
<h4>Keterkaitan</h4>
<p>Jejak pertukaran dipakai pada PA=LU di Bab 17D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>B. Penskalaan baris sebagai perkalian kiri</h3></summary>
<p><strong>Catatan:</strong> Penskalaan berlaku pada seluruh baris, termasuk ruas kanan. Syarat c≠0 menjamin operasi dapat dibalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan penskalaan baris sebagai perkalian matriks elementer, menghitung hasilnya, dan menentukan inversnya.</p>
<h4>Poin bahasan</h4>
<p>Perkalian kiri oleh matriks diagonal menskalakan baris sasaran. Jika c≠0, invers membagi baris itu dengan c; baris lain tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mengalikan baris pertama dengan c, gunakan E=diag(c, 1)=[[c, 0], [0, 1]]. Jika c∈ℝ dan c≠0, E⁻¹=diag(1/c, 1). Jika c=0, baris menjadi nol dan operasi tak dapat dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengalikan baris i pada A ∈ ℝⁿˣᵐ dengan c, ganti entri diagonal ke-i pada Iₙ dengan c untuk membentuk E, lalu hitung EA. Periksa baris i dan pastikan baris lain tetap. Jika c≠0, E⁻¹ memiliki entri diagonal ke-i sebesar 1/c dan E⁻¹(EA)=A. Pada matriks diperbesar, ruas kanan ikut dikalikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Kalikan baris kedua B=[[1, 3], [−2, 4]] dengan −3. E=[[1, 0], [0, −3]], sehingga EB=[[1×1+0×(−2), 1×3+0×4], [0×1+(−3)×(−2), 0×3+(−3)×4]]=[[1, 3], [6, −12]]. Inversnya E⁻¹=[[1, 0], [0, −1/3]]. Verifikasi: E⁻¹(EB)=[[1, 3], [−2, 4]]=B. Latihan: Nyatakan perkalian baris pertama C=[[2, −1], [7, 3]] dengan 4 sebagai perkalian kiri, hitung hasilnya, dan tentukan invers pengalinya.</p>
<h4>Batas Cakupan</h4>
<p>Pengali nol bukan matriks elementer invertibel dan tidak memiliki operasi balik yang memulihkan baris semula.</p>
<h4>Keterkaitan</h4>
<p>Perubahan determinan akibat penskalaan dibahas pada Bab 13B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>C. Penambahan kelipatan baris sebagai matriks</h3></summary>
<p><strong>Catatan:</strong> Satu langkah eliminasi dapat dicatat sebagai matriks: kelipatan baris sumber ditambahkan hanya ke baris sasaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membentuk matriks elementer untuk R₂←R₂+kR₁, menerapkannya, dan membatalkannya dengan mengganti k menjadi −k.</p>
<h4>Poin bahasan</h4>
<p>Baris sumber dan sasaran berbeda; matriks pengali diperoleh dari Iₙ, diagonalnya tetap satu, dan invers memakai kelipatan berlawanan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk R₂←R₂+kR₁, E=[[1, 0], [k, 1]]. Perkalian kiri EA mengganti baris kedua dengan R₂+kR₁. Inversnya E⁻¹=[[1, 0], [−k, 1]], untuk setiap k∈ℝ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk Rᵢ←Rᵢ+kRⱼ, i≠j, masukkan k pada posisi (i,j) di Iₙ untuk membentuk E dan hitung EA. Baris i berubah; baris lain, termasuk j, tetap. Operasi balik memakai E⁻¹ dengan k diganti −k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Terapkan R₂←R₂+3R₁ pada C=[[−1, 2], [4, 1]]. E=[[1, 0], [3, 1]], sehingga EC=[[1×(−1)+0×4, 1×2+0×1], [3×(−1)+1×4, 3×2+1×1]]=[[−1, 2], [1, 7]]. E⁻¹=[[1, 0], [−3, 1]]. Verifikasi: [1, 7]−3[−1, 2]=[4, 1], jadi E⁻¹(EC)=C. Latihan: Bentuk E dan hitung hasil R₃←R₃−2R₁ pada [[2, 1], [0, 3], [5, −1]], lalu tuliskan operasi baliknya.</p>
<h4>Batas Cakupan</h4>
<p>Baris sumber dan sasaran harus berbeda. Pada perkalian kiri, indeks sasaran menentukan baris yang berubah.</p>
<h4>Keterkaitan</h4>
<p>Matriks pengali ini menyediakan faktor L pada Bab 17A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>D. Urutan produk operasi elementer</h3></summary>
<p><strong>Catatan:</strong> Produk merangkum jejak operasi; faktor ditulis berlawanan dengan urutan operasi pada A.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerjemahkan urutan operasi baris menjadi produk matriks elementer dengan urutan faktor yang benar.</p>
<h4>Poin bahasan</h4>
<p>Operasi pertama berada paling kanan: setelah E₁, E₂, …, Eₖ diterapkan, hasilnya Eₖ…E₂E₁A. Perkalian matriks umumnya tidak komutatif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika E₁ diterapkan dahulu, lalu E₂, maka E₂(E₁A)=(E₂E₁)A. Untuk E₁ hingga Eₖ, hasilnya EₖEₖ₋₁…E₁A. Setiap Eᵢ berukuran n × n jika A memiliki n baris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis E₁ untuk operasi pertama; tambahkan pengali operasi berikutnya di sebelah kiri; lanjutkan hingga Eₖ, lalu kalikan produk dengan A. Verifikasi dengan menerapkan operasi satu per satu. Umumnya E₂E₁≠E₁E₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada D=[[1, 2], [3, 1]], tukar baris, lalu kalikan baris pertama dengan 2. E₁=[[0, 1], [1, 0]] memberi E₁D=[[3, 1], [1, 2]]. E₂=[[2, 0], [0, 1]] memberi E₂(E₁D)=[[6, 2], [1, 2]]. Produk E₂E₁=[[0, 2], [1, 0]], dan (E₂E₁)D=[[6, 2], [1, 2]], sesuai hasil langkah. Latihan: Pada [[2, 0], [1, 3]], lakukan R₂←R₂−R₁ lalu tukar baris; tuliskan E₂E₁ dan hasilnya.</p>
<h4>Batas Cakupan</h4>
<p>Jika E₁ adalah operasi pertama dan E₂ kedua, hasilnya E₂E₁A, bukan E₁E₂A.</p>
<h4>Keterkaitan</h4>
<p>Jika hasilnya I, jejak memberikan invers pada Bab 10C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>E. Membedakan ekuivalensi baris dan kesamaan matriks</h3></summary>
<p><strong>Catatan:</strong> Operasi baris invertibel mempertahankan solusi jika diterapkan juga pada ruas kanan; tidak mempertahankan nilai setiap entri atau ruang kolom sebagai himpunan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan ekuivalensi baris dari kesamaan matriks dan menerapkan operasi yang sama pada koefisien serta ruas kanan.</p>
<h4>Poin bahasan</h4>
<p>Jika E invertibel, Ax=b setara dengan EAx=Eb; arah balik memakai E⁻¹. A dan EA umumnya berbeda, tetapi memiliki ruang nol yang sama. Ruang kolom EA umumnya merupakan transformasi ruang kolom A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua sistem ekuivalen jika himpunan solusinya sama. Untuk A ∈ ℝᵐˣⁿ, b ∈ ℝᵐ, dan E ∈ ℝᵐˣᵐ invertibel, Ax=b setara dengan EAx=Eb. Matriks diperbesar berubah sebagai E[A | b]=[EA | Eb]. Ekuivalensi baris berarti terhubung oleh operasi baris elementer invertibel.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan E berukuran m × m dan invertibel; kalikan Ax=b dengan E; untuk arah balik gunakan E⁻¹. Pada matriks diperbesar, operasikan seluruh baris termasuk ruas kanan. Simpulkan kesamaan himpunan solusi, bukan EA=A. Untuk Ax=0, ruang nol tetap sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 2], [3, 6]], b=[5, 15]ᵀ, E=[[1, 0], [−3, 1]]. Maka EA=[[1, 2], [0, 0]] dan Eb=[5, 0]ᵀ. Sistem awal memiliki persamaan x₁+2x₂=5 dan 3x₁+6x₂=15; sistem hasilnya x₁+2x₂=5 dan 0=0. Keduanya memberi x₁=5−2t, x₂=t untuk setiap t∈ℝ. Verifikasi: E⁻¹=[[1, 0], [3, 1]] mengembalikan EA ke A dan Eb ke b; EA≠A. Latihan: Untuk C=[[2, 1], [4, 3]], d=[7, 14]ᵀ, F=[[1, 0], [−2, 1]], hitung FC dan Fd, lalu jelaskan ekuivalensinya.</p>
<h4>Batas Cakupan</h4>
<p>Ekuivalensi bukan kesamaan matriks atau ruang kolom. Ketidakkonsistenan juga dipertahankan jika E invertibel dan diterapkan pada seluruh matriks diperbesar.</p>
<h4>Keterkaitan</h4>
<p>Menggunakan ekuivalensi Buku 07 Bab 3 dan mempersiapkan invers Bab 9. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Invers sebagai pembalik dua arah</h2></summary>

<p><strong>Catatan:</strong> Invers didefinisikan melalui perkalian matriks dan identitas, bukan determinan. Bab ini membahas matriks persegi n × n; inversnya, jika ada, juga berukuran n × n.</p>

<details>
<summary><h3>A. Definisi invers dan verifikasi dua produk</h3></summary>

<p><strong>Catatan:</strong> Verifikasi calon invers dilakukan dengan menghitung produk kedua arah. Untuk matriks persegi, satu produk yang sama dengan identitas cukup menyimpulkan produk lainnya juga identitas; memeriksa keduanya membuat verifikasi eksplisit.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memeriksa calon invers melalui kedua produk, mengenali identitas, dan menyatakan invertibilitas dengan tepat.</p>

<h4>Poin bahasan</h4>
<p>Untuk A ∈ ℝⁿˣⁿ, IₙA=AIₙ=A. Matriks B adalah invers A jika AB=BA=Iₙ. Invers bukan kebalikan tiap entri: perkalian matriks melibatkan hasil kali entri baris dan kolom yang dijumlahkan.</p>

<h4>Definisi &amp; notasi</h4>
<p>A⁻¹=B berarti AB=BA=Iₙ. Jika B memenuhi kedua persamaan, A invertibel atau nonsingular; jika tidak, A singular. Invers matriks persegi unik, sebagaimana dibuktikan pada subbab B.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa B: pastikan A dan B berukuran n × n; hitung AB dan BA dengan (AB)ᵢⱼ=Σₖ₌₁ⁿaᵢₖbₖⱼ; bandingkan keduanya dengan Iₙ (1 pada diagonal, 0 di luar diagonal). B=A⁻¹ jika keduanya Iₙ; jika salah satunya bukan Iₙ, B bukan invers A.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[3, 2], [1, 1]], B=[[1, −2], [−1, 3]]. AB=[[3−2, −6+6], [1−1, −2+3]]=[[1, 0], [0, 1]]=I₂. BA=[[3−2, 2−2], [−3+3, −2+3]]=[[1, 0], [0, 1]]=I₂. Jadi A⁻¹=B. Verifikasi: kedua urutan menghasilkan I₂.</p>
<p>Latihan: Periksa dari kedua arah apakah [[1, −1], [−1, 2]] invers [[2, 1], [1, 1]].</p>

<h4>Batas Cakupan</h4>
<p>Definisi berlaku untuk matriks persegi; tidak semua matriks persegi memiliki invers. Matriks tak persegi tidak memiliki invers dua sisi berbentuk identitas dalam pengertian ini. Determinan bukan definisi invertibilitas.</p>

<h4>Keterkaitan</h4>
<p>Metode memperoleh invers dibahas pada Bab 10A–C; definisi ini menjadi dasar verifikasi hasil eliminasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>

</details>

<details>
<summary><h3>B. Keunikan invers dengan asosiativitas</h3></summary>

<p><strong>Catatan:</strong> Bukti memakai asosiativitas, bukan komutativitas: faktor tidak ditukar, hanya pengelompokannya yang berubah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan bahwa dua calon invers matriks yang sama harus identik dengan ukuran dan urutan produk yang sesuai.</p>

<h4>Poin bahasan</h4>
<p>Misalkan BA=Iₙ dan AC=Iₙ. Maka B=B(AC)=(BA)C=C. Jadi invers kiri dan invers kanan, jika ada, sama dan menjadi invers dua sisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Invers kiri B memenuhi BA=Iₙ; invers kanan C memenuhi AC=Iₙ. Dengan ukuran cocok, B=B(AC)=(BA)C=C. Karena itu matriks persegi memiliki paling banyak satu invers, ditulis A⁻¹.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Asumsikan BA=Iₙ dan AC=Iₙ. Tulis B=B(AC) dan C=(BA)C; asosiativitas menyamakan keduanya tanpa mengubah urutan B, A, C. Simpulkan B=C. Semua matriks harus berukuran n × n.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 1], [3, 2]], B=C=[[2, −1], [−3, 2]]. BA=[[4−3, 2−2], [−6+6, −3+4]]=I₂. AC=[[4−3, −2+2], [6−6, −3+4]]=I₂. Maka B=B(AC)=(BA)C=C dan A⁻¹=B. Verifikasi: kedua produk asumsi adalah I₂.</p>
<p>Latihan: Untuk A=[[1, 2], [1, 3]], periksa BA dan AC bagi B=C=[[3, −2], [−1, 1]], lalu gunakan asosiativitas.</p>

<h4>Batas Cakupan</h4>
<p>Ukuran harus cocok agar produk terdefinisi. Bukti memerlukan BA=Iₙ dan AC=Iₙ; asosiativitas mengubah pengelompokan, bukan urutan faktor.</p>

<h4>Keterkaitan</h4>
<p>Keunikan menjamin metode reduksi pada Bab 10B dan adjugat pada Bab 16B menghasilkan invers yang sama bila berhasil. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>

</details>

<details>
<summary><h3>C. Saksi singular dari vektor tak nol</h3></summary>

<p><strong>Catatan:</strong> Vektor tak nol yang dimatikan matriks membuktikan ketidakmungkinan invers secara langsung, tanpa bergantung pada kegagalan algoritme.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan A tidak invertibel jika Av=0 untuk v ≠ 0, dengan kontradiksi.</p>

<h4>Poin bahasan</h4>
<p>Jika A invertibel dan Av=0, kalikan dari kiri dengan A⁻¹: v=A⁻¹Av=A⁻¹0=0, bertentangan dengan v ≠ 0. Maka A singular. Vektor tersebut juga menjadi saksi ketergantungan kolom.</p>

<h4>Definisi &amp; notasi</h4>
<p>Matriks persegi A singular jika tidak invertibel. Ukuran v harus cocok dengan A. Persamaan Av=0 untuk v ≠ 0 cukup membuktikan singularitas; arah sebaliknya memerlukan hasil tentang sistem linear atau kebebasan kolom.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Cari v ∈ ℝⁿ, v ≠ 0, lalu tunjukkan Av=0. Andaikan A invertibel; kalikan dengan A⁻¹ dan gunakan A⁻¹A=Iₙ serta A⁻¹0=0 untuk memperoleh v=0, suatu kontradiksi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 4], [1, 2]], v=[−2; 1] ≠ 0. Av=[2×(−2)+4×1; 1×(−2)+2×1]=[0; 0]. Jika A invertibel, v=A⁻¹Av=A⁻¹0=0, kontradiksi. Jadi A singular. Verifikasi: kedua komponen Av nol.</p>
<p>Latihan: Buktikan A=[[3, 6], [2, 4]] singular dengan mencari v ≠ 0 yang memenuhi Av=0.</p>

<h4>Batas Cakupan</h4>
<p>Argumen berlaku untuk matriks persegi dan memerlukan saksi tak nol; matriks singular tidak harus matriks nol. Hubungan lengkap dengan determinan dan ruang kernel dibahas di bab lain.</p>

<h4>Keterkaitan</h4>
<p>Kriteria determinan nol memberikan tes setara bagi matriks persegi pada Bab 15A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>

</details>

<details>
<summary><h3>D. Invers produk dan pembalikan urutan</h3></summary>

<p><strong>Catatan:</strong> Invers membatalkan tahap terakhir terlebih dahulu. Kedua faktor harus invertibel dan berukuran cocok; urutannya tidak boleh dipertukarkan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan dan menggunakan (AB)⁻¹=B⁻¹A⁻¹, serta memperluas pola ke beberapa faktor.</p>

<h4>Poin bahasan</h4>
<p>Untuk A dan B invertibel berukuran n × n, (AB)(B⁻¹A⁻¹)=A(BB⁻¹)A⁻¹=Iₙ dan (B⁻¹A⁻¹)(AB)=B⁻¹(A⁻¹A)B=Iₙ. Jadi (AB)⁻¹=B⁻¹A⁻¹; untuk tiga faktor, (ABC)⁻¹=C⁻¹B⁻¹A⁻¹.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika semua A₁,…,Aₘ ∈ ℝⁿˣⁿ invertibel, (A₁A₂…Aₘ)⁻¹=Aₘ⁻¹…A₂⁻¹A₁⁻¹: invers produk membalik seluruh urutan faktor.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ajukan B⁻¹A⁻¹, hitung produk dengan AB dari kedua arah, kelompokkan menggunakan asosiativitas hingga memperoleh Iₙ, lalu simpulkan berdasarkan definisi dan keunikan invers. Ulangi pola dengan urutan terbalik untuk lebih banyak faktor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 1], [0, 1]], B=[[2, 0], [1, 1]]. AB=[[3, 1], [1, 1]]. A⁻¹=[[1, −1], [0, 1]] dan B⁻¹=[[½, 0], [−½, 1]]; perkalian dua arah masing-masing dengan A dan B menghasilkan I₂. Maka B⁻¹A⁻¹=[[½, −½], [−½, 3/2]]. (AB)(B⁻¹A⁻¹)=[[3/2−1/2, −3/2+3/2], [1/2−1/2, −1/2+3/2]]=I₂. (B⁻¹A⁻¹)(AB)=[[3/2−1/2, 1/2−1/2], [−3/2+3/2, −1/2+3/2]]=I₂. Jadi (AB)⁻¹=B⁻¹A⁻¹. Verifikasi: kedua produk adalah I₂.</p>
<p>Latihan: Untuk A=[[1, 2], [0, 1]] dan B=[[1, 0], [2, 1]], tentukan invers masing-masing dan verifikasi B⁻¹A⁻¹ sebagai invers AB dari kedua arah.</p>

<h4>Batas Cakupan</h4>
<p>Rumus mensyaratkan matriks persegi berukuran sama dan invertibel. Jangan menukar faktor; pembalikan urutan adalah bagian rumus.</p>

<h4>Keterkaitan</h4>
<p>Aturan ini menyambung aksi berurutan pada Bab 3E dan membantu menyelesaikan AXB=C pada Bab 11C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>

</details>

<details>
<summary><h3>E. Transpose, skalar, dan pangkat invers</h3></summary>

<p><strong>Catatan:</strong> Identitas diturunkan dengan memeriksa pembalik dari kedua sisi. Invertibilitas A dan skalar tak nol menentukan kapan rumus berlaku.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menurunkan identitas invers transpose, skalar, dan pangkat serta mengenali syarat pangkat negatif.</p>

<h4>Poin bahasan</h4>
<p>Untuk A invertibel, (Aᵀ)⁻¹=(A⁻¹)ᵀ. Untuk c ≠ 0, (cA)⁻¹=c⁻¹A⁻¹. Untuk bilangan bulat k ≥ 1, A⁻ᵏ=(A⁻¹)ᵏ=(Aᵏ)⁻¹. Jika A singular, pangkat negatif tidak terdefinisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A invertibel dan c ∈ ℝ, c ≠ 0: (Aᵀ)⁻¹=(A⁻¹)ᵀ dan (cA)⁻¹=c⁻¹A⁻¹. Untuk k positif, A⁻ᵏ=(A⁻¹)ᵏ. c⁻¹ adalah kebalikan skalar, A⁻¹ invers matriks.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan (XY)ᵀ=YᵀXᵀ pada AA⁻¹=A⁻¹A=Iₙ untuk identitas transpose. Untuk skalar, (cA)(c⁻¹A⁻¹)=(c⁻¹A⁻¹)(cA)=Iₙ. Untuk pangkat, A⁻ᵏ adalah k salinan A⁻¹; aturan invers produk memberi AᵏA⁻ᵏ=A⁻ᵏAᵏ=Iₙ. Ukuran matriks harus cocok.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 2], [0, 1]], A⁻¹=[[1, −2], [0, 1]] karena AA⁻¹=A⁻¹A=[[1, 0], [0, 1]]=I₂. Untuk c=3, (3A)⁻¹=(1/3)A⁻¹=[[1/3, −2/3], [0, 1/3]]. Dengan 3A=[[3, 6], [0, 3]], produknya dari kiri ialah [[1, −2+2], [0, 1]]=I₂; produk dari kanan juga I₂. Selanjutnya Aᵀ=[[1, 0], [2, 1]] dan (A⁻¹)ᵀ=[[1, 0], [−2, 1]]; kedua produk menghasilkan [[1, 0], [0, 1]]=I₂. A⁻²=A⁻¹A⁻¹=[[1, −4], [0, 1]]. Karena A²=[[1, 4], [0, 1]], A²A⁻²=A⁻²A²=I₂. Verifikasi: seluruh identitas menghasilkan I₂.</p>
<p>Latihan: Untuk A=[[2, 1], [1, 1]] dan c=2, hitung A⁻¹, (Aᵀ)⁻¹, (2A)⁻¹, dan A⁻²; verifikasi satu identitas dari kedua arah.</p>

<h4>Batas Cakupan</h4>
<p>Identitas transpose dan pangkat mensyaratkan A invertibel; identitas skalar juga memerlukan c ≠ 0. A singular tidak memiliki A⁻¹ atau pangkat negatif. Di sini k bilangan bulat positif, bukan pangkat pecahan.</p>

<h4>Keterkaitan</h4>
<p>Identitas transpose menghubungkan invers dengan transpose pada Bab 5C; pangkat invers memakai aturan pangkat pada Bab 6C dan definisi Bab 9A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>

</details>

</details>
<details>
<summary><h2>Bab 10: Menghitung invers dan batasnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai eliminasi untuk memperoleh invers, bukan mengulang Gauss. Invers hanya untuk matriks persegi dan ada tepat ketika matriks dapat dibalik; keberhasilan beberapa operasi baris saja tidak cukup.</p>

<details>
<summary><h3>A. Rumus invers dua kali dua</h3></summary>
<p><strong>Catatan:</strong> Syarat penyebut harus diperiksa: determinan nol berarti matriks singular dan rumus invers tidak berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan ad−bc sebagai syarat keterbalikan dan penyebut rumus invers.</p>
<h4>Poin bahasan</h4><p>Untuk A=[[a, b], [c, d]], det(A)=ad−bc. Jika tak nol, tukar unsur diagonal, ubah tanda unsur luar diagonal, lalu kalikan dengan 1/det(A). Jika nol, A singular.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk a,b,c,d ∈ ℝ, A=[[a, b], [c, d]] invertibel tepat ketika ad−bc≠0; A⁻¹=(1/(ad−bc))[[d, −b], [−c, a]]. Skalar mengalikan setiap unsur.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung Δ=ad−bc. Jika Δ=0, A tidak memiliki invers. Jika tidak, bentuk [[d, −b], [−c, a]], kalikan dengan 1/Δ, lalu verifikasi AA⁻¹=A⁻¹A=I₂.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[4, 1], [2, 1]], Δ=4(1)−1(2)=2. Maka A⁻¹=(1/2)[[1, −1], [−2, 4]]=[[1/2, −1/2], [−1, 2]]. Verifikasi: AA⁻¹=[[1, 0], [0, 1]]=I₂. Latihan: tentukan invers [[3, 2], [5, 4]] dan verifikasi satu hasil kali.</p>
<h4>Batas Cakupan</h4><p>Rumus khusus ukuran 2 kali 2 dan tidak berlaku untuk matriks singular. Dasar determinan ukuran lebih besar dibahas pada Bab 12–14.</p>
<h4>Keterkaitan</h4><p>Rumus menunjukkan hubungan determinan tak nol dan keterbalikan; derivasi umum melalui adjugat dibahas pada Bab 16B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>B. Reduksi matriks diperbesar dengan identitas</h3></summary>
<p><strong>Catatan:</strong> Identitas memuat target kolom; setiap operasi baris harus diterapkan pada kedua blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung A⁻¹ melalui reduksi [A | Iₙ] untuk matriks persegi invertibel.</p>
<h4>Poin bahasan</h4><p>Blok kanan Iₙ memuat n ruas kanan sekaligus. Jika blok kiri menjadi Iₙ, blok kanan ialah A⁻¹. Jika tidak dapat menjadi Iₙ, A tidak invertibel.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝⁿˣⁿ, [A | Iₙ] → [Iₙ | A⁻¹] tepat ketika A invertibel; A berada di kiri dan identitas di kanan.</p>
<h4>Rumus &amp; prosedur</h4><p>Susun [A | Iₙ], lalu lakukan Gauss–Jordan pada seluruh matriks, termasuk pertukaran baris bila perlu. Jika kiri menjadi Iₙ, baca invers di kanan dan verifikasi kedua hasil kali. Jika kiri memiliki kurang dari n pivot, A tidak invertibel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 1, 0], [0, 1, 1], [0, 0, 2]]. Dari [A | I₃], R₃←(1/2)R₃ menghasilkan baris ketiga [0, 0, 1 | 0, 0, 1/2]. Lalu R₂←R₂−R₃ memberi [0, 1, 0 | 0, 1, −1/2]; R₁←R₁−R₂ memberi [1, 0, 0 | 1, −1, 1/2]. Jadi A⁻¹=[[1, −1, 1/2], [0, 1, −1/2], [0, 0, 1/2]]. Verifikasi: AA⁻¹=I₃; hasil kali baris kedua kolom ketiga ialah −1/2+1/2=0, dan baris pertama kolom ketiga ialah 1/2−1/2=0. Latihan: cari invers [[2, 1, 0], [0, 1, 1], [0, 0, 1]] dengan [A | I₃], lalu verifikasi.</p>
<h4>Batas Cakupan</h4><p>Prosedur menghasilkan invers dua sisi hanya untuk matriks persegi invertibel. Jangan membaca blok kanan sebagai invers sebelum blok kiri menjadi identitas.</p>
<h4>Keterkaitan</h4><p>Operasi baris diterapkan serentak pada banyak ruas kanan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>C. Jejak elementer yang menghasilkan invers</h3></summary>
<p><strong>Catatan:</strong> Setiap operasi baris adalah perkalian kiri oleh matriks elementer; ini menjelaskan metode membawa identitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa EA=Iₙ memberi E=A⁻¹ untuk A persegi, serta memahami kesamaan invers kiri dan kanan.</p>
<h4>Poin bahasan</h4><p>Jika operasi berturut-turut diwakili E₁,…,Eₖ, pengalinya E=Eₖ…E₁. Untuk A persegi, EA=Iₙ berarti A memiliki n pivot dan E=A⁻¹; akibatnya AE=Iₙ juga.</p>
<h4>Definisi &amp; notasi</h4><p>Matriks elementer Eᵢ diperoleh dengan satu operasi baris pada identitas. Jejak E=Eₖ…E₁ menghasilkan EA. Jika EA=Iₙ untuk A ∈ ℝⁿˣⁿ, E=A⁻¹ dan AE=Iₙ.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat operasi pada A dan terapkan pada Iₙ; pastikan sisi kiri menjadi Iₙ, lalu verifikasi AE=Iₙ. Urutan penting: operasi terakhir berada paling kiri dalam Eₖ…E₁.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 2], [3, 7]]. R₂←R₂−3R₁ memberi kiri [[1, 2], [0, 1]] dan kanan [[1, 0], [−3, 1]]. R₁←R₁−2R₂ memberi kiri I₂ dan E=[[7, −2], [−3, 1]]. Maka EA=I₂; AE=[[1, 0], [0, 1]]=I₂, sehingga E=A⁻¹. Latihan: untuk A=[[2, 1], [1, 1]], cari jejak ke I₂, tulis E, lalu periksa EA dan AE.</p>
<h4>Batas Cakupan</h4><p>Satu invers kiri cukup di sini karena A persegi. Jangan menukar urutan faktor atau menganggap perkalian matriks komutatif.</p>
<h4>Keterkaitan</h4><p>Perkalian kiri oleh matriks elementer memberi dasar aljabar metode matriks diperbesar. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>D. Kegagalan blok kiri menjadi identitas</h3></summary>
<p><strong>Catatan:</strong> Baris nol pada bentuk eselon menunjukkan ketergantungan baris dan menghalangi blok kiri menjadi identitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali singularitas saat reduksi dan menjelaskan akibat kurang dari n pivot.</p>
<h4>Poin bahasan</h4><p>A berukuran n kali n invertibel tepat ketika memiliki n pivot atau rank(A)=n. Jika rank(A)&lt;n, blok kiri [A | Iₙ] tidak dapat menjadi Iₙ dan A tidak memiliki invers.</p>
<h4>Definisi &amp; notasi</h4><p>rank(A)&lt;n berarti kolom A bergantung linear dan A singular. Baris nol pada blok koefisien bukan alasan untuk menafsirkan blok kanan sebagai invers.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi [A | Iₙ], hitung pivot pada kiri; jika kurang dari n, simpulkan A singular. Alternatifnya, temukan x≠0 dengan Ax=0, yang membuktikan A tidak injektif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[2, 1], [4, 2]]. R₂←R₂−2R₁ memberi kiri [[2, 1], [0, 0]] dan kanan [[1, 0], [−2, 1]]. Hanya ada satu pivot, jadi rank(A)=1&lt;2. Saksi: A[1, −2]ᵀ=[0, 0]ᵀ dengan [1, −2]ᵀ≠0. Citra A berada pada garis yang dibentang [1, 2]ᵀ; e₂=[0, 1]ᵀ bukan citra A. Latihan: tentukan rank [[1, 3], [2, 6]], apakah invertibel, dan berikan x≠0 dengan Ax=0.</p>
<h4>Batas Cakupan</h4><p>Singularitas disimpulkan dari kurang dari n pivot, bukan dari angka di blok kanan. Jangan membaca blok kanan sebagai invers setelah reduksi gagal.</p>
<h4>Keterkaitan</h4><p>Kurang dari n pivot juga berarti tidak semua ruas kanan b dapat dicapai dalam Ax=b. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>E. Invers dari identitas polinomial pendek</h3></summary>
<p><strong>Catatan:</strong> Syarat nilpoten membuat identitas berhingga; rumus dibuktikan lewat perkalian karena matriks umumnya tidak komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun invers tanpa reduksi dari relasi pangkat yang membuat polinomial matriks berakhir.</p>
<h4>Poin bahasan</h4><p>Jika N²=O, (I+N)(I−N)=I−N²=I; urutan terbalik juga sama. Jika Nᵐ=O, invers I+N ialah I−N+N²−…+(−1)ᵐ⁻¹Nᵐ⁻¹.</p>
<h4>Definisi &amp; notasi</h4><p>O ialah matriks nol seukuran N. Untuk N ∈ ℝⁿˣⁿ dengan N²=O, (Iₙ+N)⁻¹=Iₙ−N. Lebih umum, Nᵐ=O memberi rumus jumlah berhingga tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Buktikan Nᵐ=O, bentuk S=Iₙ−N+…+(−1)ᵐ⁻¹Nᵐ⁻¹, lalu hitung kedua hasil kali. Suku berpasangan saling meniadakan dan tersisa Iₙ+(−1)ᵐ⁻¹Nᵐ=Iₙ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: N=[[0, 0, 1], [0, 0, 0], [0, 0, 0]] memberi N²=O. Maka I₃−N=[[1, 0, −1], [0, 1, 0], [0, 0, 1]]. Dengan I₃+N=[[1, 0, 1], [0, 1, 0], [0, 0, 1]], kedua hasil kali ialah I₃ karena N²=O. Latihan: untuk M=[[0, 2], [0, 0]], tentukan invers I₂+M berbentuk I₂−M dan verifikasi kedua hasil kali.</p>
<h4>Batas Cakupan</h4><p>Ini identitas berhingga, bukan deret tak hingga. Jangan menyimpulkan (I−N)⁻¹=I+N jika N²≠O tanpa syarat atau bukti lain.</p>
<h4>Keterkaitan</h4><p>Identitas ini melengkapi eliminasi, bukan menggantikannya secara umum. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>

<details>
<summary><h3>F. Invers satu sisi pada matriks persegi panjang</h3></summary>
<p><strong>Catatan:</strong> Pada matriks persegi panjang, hasil kali satu sisi dapat menjadi identitas tanpa hasil kali sisi lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan invers kiri, kanan, dan dua sisi berdasarkan ukuran serta hasil kali.</p>
<h4>Poin bahasan</h4><p>Jika A berukuran m kali n dan B berukuran n kali m, AB berukuran m kali m dan BA berukuran n kali n. AB=Iₘ berarti B invers kanan A; BA=Iₙ berarti B invers kiri A. Untuk matriks persegi, invers satu sisi cukup menjamin invers dua sisi; hal itu tidak langsung berlaku pada matriks persegi panjang.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A ∈ ℝᵐˣⁿ dan B ∈ ℝⁿˣᵐ, AB=Iₘ dan BA=Iₙ berukuran berbeda jika m≠n. Invers dua sisi menuntut kedua kesamaan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat ukuran, hitung AB dan BA secara terpisah, lalu cocokkan dengan identitas yang ukurannya tepat. Nyatakan hanya jenis invers yang terbukti; jika m≠n, satu hasil kali identitas bukan invers dua sisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 0, 0], [0, 1, 0]] berukuran 2 kali 3 dan B=[[1, 0], [0, 1], [0, 0]] berukuran 3 kali 2. Perkalian memberi AB=I₂, sedangkan BA=[[1, 0, 0], [0, 1, 0], [0, 0, 0]]≠I₃. Jadi B invers kanan, bukan invers kiri atau dua sisi. Latihan: untuk C=[[1, 0], [0, 1], [0, 0]] dan D=[[1, 0, 0], [0, 1, 0]], hitung CD dan DC; tentukan hasil kali yang identitas.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membahas pseudoinvers atau dekomposisi nilai singular. Jangan gunakan teorema invers satu sisi menjadi dua sisi kecuali matriks persegi dan syaratnya terpenuhi.</p>
<h4>Keterkaitan</h4><p>Ukuran menegaskan bahwa pembatalan bergantung pada domain dan kodomain pemetaan linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2.</p>
</details>
</details>
<details><summary><h2>Bab 11: Persamaan matriks dan penyelesaian sistem</h2></summary>
<p><strong>Catatan:</strong> Periksa ukuran dan letak invers sebelum mengalikan: perkalian matriks umumnya tidak komutatif. Bedakan keberadaan, keunikan, dan kompatibilitas solusi.</p>
<details><summary><h3>A. Persamaan AX=B dengan pengali kiri</h3></summary>
<p><strong>Catatan:</strong> Untuk membatalkan A di kiri X, kalikan dengan A⁻¹ dari kiri.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan beberapa ruas kanan, memeriksa ukuran, dan memverifikasi AX=B.</p>
<h4>Poin bahasan</h4><p>Jika A∈ℝⁿˣⁿ invertibel dan B∈ℝⁿˣᵖ, maka X∈ℝⁿˣᵖ dan X=A⁻¹B. Tiap kolom B adalah sistem berkoefisien A. Jika A singular, uji kompatibilitas tiap kolom; rumus invers tidak berlaku.</p>
<h4>Definisi &amp; notasi</h4><p>AX=B, A∈ℝⁿˣⁿ dan X,B∈ℝⁿˣᵖ. Jika det(A)≠0, solusi tunggal X=A⁻¹B; Iₙ adalah identitas n×n.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran. Untuk AX+D=B, hitung B−D dahulu (D seukuran B). Jika A persegi invertibel, kalikan dari kiri dengan A⁻¹ sehingga X=A⁻¹B. Verifikasi AX=B. Jika A singular, uji konsistensi tiap kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 2], [3, 7]], B=[[2, 1], [5, 3]]. det(A)=1·7−2·3=1, jadi A⁻¹=[[7, −2], [−3, 1]]. Maka X=A⁻¹B=[[14−10, 7−6], [−6+5, −3+3]]=[[4, 1], [−1, 0]]. Verifikasi: AX=[[2, 1], [5, 3]]=B, jadi X=[[4, 1], [−1, 0]].<br />Latihan: Selesaikan AX=B untuk A=[[2, 1], [1, 1]] dan B=[[4, 3], [3, 2]]. Periksa invers, hitung X, lalu verifikasi AX=B.</p>
<h4>Batas Cakupan</h4><p>Jika A singular, solusi bisa tidak ada atau tidak tunggal. Uji tiap kolom; sistem linear dibahas di Buku 07.</p>
<h4>Keterkaitan</h4><p>Memakai invers Bab 10 dan menjadi kasus beberapa ruas kanan pada Bab 20B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>
</details>
<details><summary><h3>B. Persamaan XA=B dengan pengali kanan</h3></summary>
<p><strong>Catatan:</strong> Untuk membatalkan A di kanan X, kalikan dengan A⁻¹ dari kanan.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan ukuran X dan menyelesaikan persamaan dengan variabel di kiri faktor yang diketahui.</p>
<h4>Poin bahasan</h4><p>Jika A berukuran n×n dan B,X berukuran r×n, XA terdefinisi. Jika A invertibel, X=BA⁻¹, bukan A⁻¹B. Verifikasi dengan XA.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk XA=B, A∈ℝⁿˣⁿ invertibel dan B∈ℝʳˣⁿ, solusi X=BA⁻¹∈ℝʳˣⁿ. Urutan faktor wajib.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran dan det(A)≠0. Kalikan kedua ruas dari kanan: XAA⁻¹=BA⁻¹, sehingga X=BA⁻¹. Verifikasi XA=B; jangan gunakan A⁻¹B.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 2], [0, 1]], B=[[3, 1], [2, 0]]. det(A)=1 dan A⁻¹=[[1, −2], [0, 1]]. Maka X=BA⁻¹=[[3, −6+1], [2, −4]]=[[3, −5], [2, −4]]. Verifikasi: XA=[[3, 1], [2, 0]]=B, jadi X=[[3, −5], [2, −4]].<br />Latihan: Selesaikan XA=B untuk A=[[2, 1], [1, 1]] dan B=[[1, 4], [2, 5]]. Hitung A⁻¹, X, lalu verifikasi XA=B.</p>
<h4>Batas Cakupan</h4><p>Rumus perlu A persegi invertibel. Jika singular, periksa solusi langsung. Rumus A⁻¹B berlaku untuk AX=B, bukan XA=B.</p>
<h4>Keterkaitan</h4><p>Dibandingkan Bab 11A, sisi pengali mengikuti posisi A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>
</details>
<details><summary><h3>C. Persamaan dua sisi AXB=C</h3></summary>
<p><strong>Catatan:</strong> Batalkan faktor dari sisi yang sesuai; urutan invers mengikuti urutan operasi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengisolasi X, menetapkan ukuran, dan memeriksa hasil dengan substitusi.</p>
<h4>Poin bahasan</h4><p>Jika A∈ℝᵐˣᵐ dan B∈ℝⁿˣⁿ invertibel, serta C∈ℝᵐˣⁿ, maka X∈ℝᵐˣⁿ. A⁻¹ bekerja dari kiri dan B⁻¹ dari kanan: X=A⁻¹CB⁻¹. C tak perlu invertibel.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk AXB=C dengan A dan B persegi invertibel, X=A⁻¹CB⁻¹. C,X berukuran m×n; A m×m, B n×n.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran dan invertibilitas A,B. Kalikan kiri dengan A⁻¹: XB=A⁻¹C; lalu kanan dengan B⁻¹: X=A⁻¹CB⁻¹. Verifikasi A(A⁻¹CB⁻¹)B=C.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 1], [0, 1]], B=[[1, 0], [2, 1]], C=[[2, 1], [3, 2]]. A⁻¹=[[1, −1], [0, 1]] dan B⁻¹=[[1, 0], [−2, 1]]. CB⁻¹=[[0, 1], [−1, 2]], sehingga X=A⁻¹CB⁻¹=[[1, −1], [−1, 2]]. Verifikasi: AX=[[0, 1], [−1, 2]] dan (AX)B=[[2, 1], [3, 2]]=C. Jadi X=[[1, −1], [−1, 2]].<br />Latihan: Selesaikan AXB=C untuk A=[[2, 1], [1, 1]], B=[[1, 1], [0, 1]], dan C=[[3, 2], [2, 1]]. Hitung invers, X, dan verifikasi.</p>
<h4>Batas Cakupan</h4><p>A dan B harus invertibel, tetapi ukurannya boleh berbeda jika AXB cocok dengan C. Jika salah satunya singular, analisis sebagai sistem linear.</p>
<h4>Keterkaitan</h4><p>Memakai invers dan perkalian matriks Bab 9D, serta memperluas Bab 11A–B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>
</details>
<details><summary><h3>D. Pemulihan hukum pembatalan dengan invers</h3></summary>
<p><strong>Catatan:</strong> Matriks tak nol belum tentu dapat dibatalkan; syarat pentingnya invertibilitas.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan pembatalan pada sisi tepat dan membedakan matriks invertibel dari matriks singular tak nol.</p>
<h4>Poin bahasan</h4><p>Jika A invertibel, AB=AC memberi B=C dengan mengalikan kiri; BA=CA memberi B=C dengan mengalikan kanan. Posisi A menentukan sisi operasi; A≠0 saja tak cukup.</p>
<h4>Definisi &amp; notasi</h4><p>Pembatalan kiri: A invertibel dan AB=AC ⇒ B=C. Pembatalan kanan: A invertibel dan BA=CA ⇒ B=C. Ukuran harus cocok dan A⁻¹A=AA⁻¹=I.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan posisi A, pastikan A persegi invertibel, lalu kalikan dari sisi yang sesuai. Jika A singular, jangan membatalkan; periksa ruang nol atau gunakan contoh tandingan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 1], [1, 2]], B=C=[[2, 0], [1, 3]]. det(A)=1·2−1·1=1 dan A⁻¹=[[2, −1], [−1, 1]]. Dari AB=AC, kalikan kiri dengan A⁻¹ untuk memperoleh B=C. Verifikasi: AB=AC=[[3, 3], [4, 6]]. Sebaliknya, S=[[1, 0], [0, 0]], U=[[1, 0], [0, 0]], V=[[1, 0], [0, 1]] memenuhi SU=SV=[[1, 0], [0, 0]], padahal U≠V. Jadi matriks tak nol singular tidak selalu dapat dibatalkan.<br />Latihan: Untuk A=[[2, 1], [1, 1]], B=[[1, 2], [0, 1]], C=[[1, 1], [1, 0]], hitung det(A), periksa AB=AC, lalu tentukan kesimpulannya.</p>
<h4>Batas Cakupan</h4><p>Invertibilitas menjamin pembatalan dan diperlukan untuk membatalkan terhadap semua matriks berukuran sesuai. Pada persamaan tertentu, kesimpulan mungkin tetap benar meski A singular; buktikan dari persamaan.</p>
<h4>Keterkaitan</h4><p>Menjelaskan kegagalan pembatalan Bab 4F dan mendasari keunikan Bab 11E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>
</details>
<details><summary><h3>E. Keunikan Ax=b untuk semua ruas kanan</h3></summary>
<p><strong>Catatan:</strong> Solusi tunggal untuk satu b tidak membuktikan solusi tunggal untuk setiap b.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bahwa matriks persegi invertibel memberi tepat satu solusi untuk setiap ruas kanan.</p>
<h4>Poin bahasan</h4><p>Jika A∈ℝⁿˣⁿ invertibel, x=A⁻¹b memenuhi Ax=b. Jika x₁,x₂ solusi, A(x₁−x₂)=0; kalikan A⁻¹ agar x₁=x₂. Sebaliknya, solusi untuk setiap b berarti kolom A merentang ℝⁿ; dengan n kolom, A invertibel.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝⁿˣⁿ, A invertibel jika dan hanya jika Ax=b memiliki tepat satu solusi untuk setiap b∈ℝⁿ. Solusinya x=A⁻¹b; “tepat satu” mencakup keberadaan dan keunikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil sembarang b dan x=A⁻¹b; AA⁻¹b=b membuktikan keberadaan. Untuk keunikan, gunakan A(x₁−x₂)=0 lalu kalikan A⁻¹. Sebaliknya, setiap b di ruang kolom; n kolom A merentang ℝⁿ, bebas linear, dan memiliki n pivot, sehingga A invertibel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[1, 2], [3, 5]], b=[5; 13]. det(A)=1·5−2·3=−1≠0 dan A⁻¹=[[-5, 2], [3, −1]]. Maka x=A⁻¹b=[−25+26; 15−13]=[1; 2]. Verifikasi: Ax=[5; 13]=b. A invertibel, jadi solusi ini unik untuk b tersebut. Latihan: Untuk A=[[2, 1], [5, 3]] dan b=[4; 11], periksa invertibilitas, hitung solusi, lalu verifikasi.</p>
<h4>Batas Cakupan</h4><p>Ekuivalensi berlaku untuk A persegi. Sistem nonpersegi bisa memiliki solusi tunggal untuk b tertentu, tetapi belum tentu untuk semua b.</p>
<h4>Keterkaitan</h4><p>Kriteria determinan dibahas pada Bab 15A; sistem umum pada Buku 07. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>
</details>
<details><summary><h3>F. Persamaan singular dengan beberapa kolom target</h3></summary>
<p><strong>Catatan:</strong> Uji kompatibilitas tiap kolom B. Satu kolom tak kompatibel membuat AX=B tak memiliki solusi.</p><p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa persamaan dengan A singular dan menentukan apakah solusi tidak ada atau tidak tunggal.</p>
<h4>Poin bahasan</h4><p>AX=B setara dengan Axⱼ=bⱼ untuk tiap kolom. Jika satu bⱼ tak berada dalam ruang kolom A, solusi tidak ada. Jika semua kompatibel dan A singular, ada v≠0 dengan Av=0, sehingga solusi tak tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝᵐˣⁿ, B∈ℝᵐˣᵖ dan X∈ℝⁿˣᵖ, tulis B=[b₁,…,bₚ], X=[x₁,…,xₚ]. AX=B jika dan hanya jika Axⱼ=bⱼ tiap j. Kompatibel berarti setiap ruas kanan di ruang kolom A.</p>
<h4>Rumus &amp; prosedur</h4><p>Reduksi [A | B] dengan operasi baris yang sama. Baris koefisien nol dengan ruas kanan bukan nol menandakan kolom tak konsisten. Jika ada yang gagal, X tidak ada. Jika semua lolos, cari solusi tiap kolom beserta arah homogen, lalu susun X.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=[[2, 1], [4, 2]], B=[[1, 3], [2, 6]]. Baris kedua A dua kali baris pertama, jadi perlu b₂ⱼ=2b₁ⱼ. Kedua kolom memenuhi 2=2·1 dan 6=2·3. Solusi partikular kolomnya [0; 1] dan [0; 3], sehingga X=[[0, 0], [1, 3]]. Verifikasi: AX=[[1, 3], [2, 6]]=B. Solusi tidak tunggal karena v=[1; −2] memenuhi Av=0; kelipatan v dapat ditambahkan pada tiap kolom solusi. Untuk B′=[[1, 3], [2, 7]], kolom kedua menuntut 7=2·3, yang salah, sehingga tidak ada solusi.<br />Latihan: Untuk A=[[1, 3], [2, 6]] dan B=[[2, 1], [4, 3]], uji tiap kolom. Jika ada solusi, berikan satu X dan tentukan keunikannya.</p>
<h4>Batas Cakupan</h4><p>Eliminasi baris untuk sistem umum dibahas di Buku 07. Jika satu kolom tak kompatibel, X tidak ada; jika semua kompatibel tetapi A singular, solusi tak tunggal.</p>
<h4>Keterkaitan</h4><p>Memakai kompatibilitas pada Buku 07 Bab 13 dan membatasi rumus invers Bab 11A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Determinan ukuran kecil dan maknanya</h2></summary>

<p><strong>Catatan:</strong> Determinan matriks persegi kecil adalah skalar. Ukuran 1, 2, dan 3 memperkenalkan tanda, singularitas, dan perubahan luas. Determinan bukan matriks atau invers; sifat umum dan algoritme ukuran lebih besar dibahas kemudian.</p>

<details>
<summary><h3>A. Determinan sebagai skalar, bukan matriks</h3></summary>

<p><strong>Catatan:</strong> Determinan adalah bilangan real; invers, jika ada, berupa matriks seukuran matriks asal. Keduanya berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan A, det(A), dan A⁻¹, mengenali ukuran keluarannya, serta mengetahui bahwa determinan di sini didefinisikan untuk matriks persegi berentri real.</p>
<h4>Poin bahasan</h4>
<p>• Jika A ∈ ℝⁿˣⁿ, det(A) ∈ ℝ adalah skalar.<br>• det([a])=a dan det([[a, b], [c, d]])=ad−bc.<br>• Jika ada, invers memenuhi AA⁻¹=A⁻¹A=I dan terkait det(A)≠0; invers bukan determinan.<br>• det(A) dan |A| dapat menotasikan determinan; garis tegak di sini bukan nilai mutlak.</p>
<h4>Definisi &amp; notasi</h4>
<p>det([a])=a. Untuk A=[[a, b], [c, d]], det(A)=ad−bc. A ∈ ℝⁿˣⁿ berarti A memiliki n baris dan n kolom berentri real. Determinan biasa matriks persegi panjang tidak didefinisikan di sini. det(A) adalah bilangan; A⁻¹ adalah matriks jika ada.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan A persegi; selain itu, det(A) tidak didefinisikan di sini.<br>2. Ukuran 1: ambil entri tunggal. Ukuran 2: hitung ad−bc.<br>3. Tulis hasil sebagai skalar. Jika det(A)≠0 untuk matriks 2×2, A⁻¹=(1/det(A))[[d, −b], [−c, a]].<br>4. Bedakan keluaran: det(A) ∈ ℝ, sedangkan A⁻¹ ∈ ℝⁿˣⁿ. Rumus invers tidak berlaku jika det(A)=0.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tentukan determinan dan invers A=[[3, 1], [2, 1]].<br>Langkah 1: det(A)=3·1−1·2=1.<br>Langkah 2: Karena 1≠0, invers ada.<br>Langkah 3: A⁻¹=[[1, −1], [−2, 3]].<br>Langkah 4: AA⁻¹=[[1, 0], [0, 1]]=I; baris pertama memberi (3−2, −3+3), baris kedua (2−2, −2+3).<br>Jadi det(A)=1 adalah skalar dan A⁻¹ matriks; hasil kali terverifikasi.<br><strong>Latihan:</strong> Untuk B=[[4, 1], [3, 1]], hitung det(B), tentukan apakah invers ada, lalu cari dan verifikasi B⁻¹ jika ada.</p>
<h4>Batas Cakupan</h4>
<p>Mencakup definisi langsung ukuran 1 dan 2 serta rumus invers 2×2. Matriks persegi panjang dan metode ukuran lebih besar dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan determinan dan invers menyiapkan kriteria keterbalikan dan perhitungan sistem persamaan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>

<details>
<summary><h3>B. Determinan dua kali dua dan tanda</h3></summary>

<p><strong>Catatan:</strong> Urutan ad−bc penting: menukar suku mengubah tanda dan umumnya hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung determinan 2×2, membandingkan tanda setelah baris ditukar, dan membedakan determinan bertanda dari nilai mutlaknya.</p>
<h4>Poin bahasan</h4>
<p>• Untuk A=[[a, b], [c, d]], det(A)=ad−bc.<br>• Pertukaran dua baris mengubah tanda determinan.<br>• Determinan dapat positif, negatif, atau nol; jangan ubah hasil negatif tanpa alasan.<br>• |det(A)| menyatakan luas, sedangkan tandanya menyimpan orientasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A=[[a, b], [c, d]], det(A)=ad−bc. Jika A′=[[c, d], [a, b]], det(A′)=cb−da=−det(A). Bila det(A)&lt;0, |det(A)| berbeda dari determinan bertanda.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Susun matriks [[a, b], [c, d]].<br>2. Hitung ad dan bc terpisah.<br>3. Kurangi bc dari ad; jangan balik urutannya.<br>4. Setelah pertukaran baris, det(A′)=−det(A). Ambil nilai mutlak hanya untuk ukuran geometri.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Hitung det(A) untuk A=[[2, 5], [1, 3]], lalu tukar barisnya.<br>Langkah 1: det(A)=2·3−5·1=6−5=1.<br>Langkah 2: A′=[[1, 3], [2, 5]], sehingga det(A′)=1·5−3·2=5−6=−1.<br>Langkah 3: det(A′)=−det(A), sesuai perubahan tanda; hitungan langsung mengonfirmasi hasil.<br><strong>Latihan:</strong> Hitung det(C) untuk C=[[3, 2], [4, 1]], lalu tukar baris dan periksa perubahan tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Aturan ad−bc khusus untuk matriks 2×2. Contoh pertukaran baris bukan bukti sifat umum. Jangan ambil nilai mutlak kecuali diminta ukuran geometri.</p>
<h4>Keterkaitan</h4>
<p>Perubahan tanda menyiapkan pemahaman sifat pertukaran baris; nilai mutlak untuk luas dibahas pada bagian E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>

<details>
<summary><h3>C. Rumus enam suku dan Sarrus tiga kali tiga</h3></summary>

<p><strong>Catatan:</strong> Sarrus khusus untuk matriks 3×3; pola diagonalnya tidak berlaku untuk ukuran lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung determinan 3×3 dengan enam suku atau Sarrus dan memeriksa hasil lewat ekspansi kofaktor.</p>
<h4>Poin bahasan</h4>
<p>• Rumus 3×3 memuat tiga hasil kali positif dan tiga yang dikurangkan.<br>• Untuk A=[[a, b, c], [d, e, f], [g, h, i]], det(A)=aei+bfg+cdh−ceg−bdi−afh.<br>• Sarrus memakai tiga diagonal turun sebagai suku positif dan tiga diagonal naik sebagai suku pengurang.<br>• Rumus ini hanya untuk 3×3.</p>
<h4>Definisi &amp; notasi</h4>
<p>det(A)=aei+bfg+cdh−ceg−bdi−afh, atau det(A)=a₁₁a₂₂a₃₃+a₁₂a₂₃a₃₁+a₁₃a₂₁a₃₂−a₁₃a₂₂a₃₁−a₁₁a₂₃a₃₂−a₁₂a₂₁a₃₃.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan matriks 3×3.<br>2. Jumlahkan aei, bfg, dan cdh.<br>3. Kurangi ceg, bdi, dan afh.<br>4. Periksa dengan ekspansi baris pertama: a(ei−fh)−b(di−fg)+c(dh−eg).</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Hitung det(A) untuk A=[[2, 1, 0], [1, 0, 3], [4, 2, 1]].<br>Langkah 1: Suku positif: 2·0·1=0, 1·3·4=12, 0·1·2=0.<br>Langkah 2: Suku pengurang: 0·0·4=0, 1·1·1=1, 2·3·2=12.<br>Langkah 3: det(A)=0+12+0−0−1−12=−1.<br>Langkah 4: Ekspansi baris pertama memberi 2(0−6)−(1−12)+0=−12+11=−1. Kedua cara cocok.<br><strong>Latihan:</strong> Hitung det(B) untuk B=[[1, 2, 1], [0, 3, 4], [2, 1, 0]] dengan enam suku, lalu periksa lewat ekspansi baris pertama.</p>
<h4>Batas Cakupan</h4>
<p>Sarrus dan rumus enam suku hanya berlaku untuk 3×3. Menggandakan kolom bukan aturan umum atau metode untuk ukuran lain.</p>
<h4>Keterkaitan</h4>
<p>Enam suku memberi latihan awal ekspansi kofaktor dan pemeriksaan rumus, tanpa memperluas Sarrus ke ukuran lain. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>

<details>
<summary><h3>D. Determinan nol dan hilangnya informasi</h3></summary>

<p><strong>Catatan:</strong> Ketergantungan linear dapat membuat vektor tak nol dipetakan ke nol; pemetaan itu tidak dapat dibalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan determinan nol dengan ketergantungan linear, menemukan vektor tak nol dengan Av=0, dan menjelaskan kegagalan invers.</p>
<h4>Poin bahasan</h4>
<p>• Kolom proporsional pada matriks 2×2 menghasilkan det(A)=0.<br>• Jika v≠0 dan Av=0, v dan nol memiliki keluaran sama.<br>• Pemetaan tidak satu-ke-satu sehingga tidak memiliki invers.<br>• Contoh mengilustrasikan hubungan ini; ekuivalensi umum dibahas kemudian.</p>
<h4>Definisi &amp; notasi</h4>
<p>v disebut vektor tak nol yang dimatikan A jika v≠0 dan Av=0. Untuk A=[[1, 3], [2, 6]], det(A)=1·6−3·2=0 dan kolom kedua tiga kali kolom pertama. Jika A⁻¹ ada, A⁻¹Av=v=0, bertentangan dengan v≠0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Hitung det(A)=ad−bc untuk matriks 2×2.<br>2. Periksa kolom proporsional dan cari v≠0 dengan Av=0.<br>3. Verifikasi hasil kali baris demi baris.<br>4. Jika invers ada, A⁻¹Av=A⁻¹0 memberi v=0; kontradiksi membuktikan A tidak invertibel.<br>5. Satu contoh bukan bukti teorema umum det(A)=0 jika dan hanya jika A singular.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tinjau A=[[2, 4], [1, 2]] dan v=[−2; 1].<br>Langkah 1: det(A)=2·2−4·1=0.<br>Langkah 2: Av=[2(−2)+4, 1(−2)+2]=[0; 0].<br>Langkah 3: v≠[0; 0], tetapi Av=0.<br>Langkah 4: Invers mengharuskan v=A⁻¹0=0, kontradiksi. Jadi A tidak memiliki invers; informasi hilang.<br><strong>Latihan:</strong> Untuk B=[[3, 6], [2, 4]], hitung det(B), cari v≠0 dengan Bv=0, dan jelaskan akibatnya bagi B⁻¹.</p>
<h4>Batas Cakupan</h4>
<p>Contoh menghubungkan kolom proporsional, ruang nol, dan kegagalan invers. Pembuktian det(A)=0 jika dan hanya jika A singular untuk semua matriks persegi memerlukan hasil umum.</p>
<h4>Keterkaitan</h4>
<p>Vektor v dengan Av=0 menghubungkan determinan dengan ruang nol dan ketergantungan linear, serta mendahului kriteria umum keterbalikan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>

<details>
<summary><h3>E. Luas sebagai nilai mutlak determinan</h3></summary>

<p><strong>Catatan:</strong> Determinan bertanda menyimpan orientasi; luas paralelogram tak negatif dan sama dengan nilai mutlak determinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menafsirkan |det| sebagai luas paralelogram dan setengahnya sebagai luas segitiga dengan dua sisi berawal di titik sama.</p>
<h4>Poin bahasan</h4>
<p>• Susun u dan v sebagai kolom [u v]; pertukaran kolom dapat mengubah tanda, bukan luas.<br>• Luas paralelogram ialah |det([u v])|; determinan nol berarti luas nol.<br>• Luas segitiga ialah |det([u v])|/2.<br>• Luas tak negatif dan bersatuan kuadrat panjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk u=[u₁; u₂] dan v=[v₁; v₂], [u v]=[[u₁, v₁], [u₂, v₂]]. Luas paralelogram=|u₁v₂−v₁u₂|; luas segitiga=|u₁v₂−v₁u₂|/2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1. Pastikan u dan v di ℝ² serta merupakan dua sisi dengan titik awal sama.<br>2. Susun [u v] dan hitung det([u v])=u₁v₂−v₁u₂.<br>3. Ambil nilai mutlak untuk luas paralelogram; bagi dua untuk luas segitiga.<br>4. Pastikan hasil tak negatif. Determinan nol berarti kedua vektor segaris.</p>
<h4>Contoh &amp; latihan</h4>
<p><strong>Contoh terhitung:</strong> Tentukan luas paralelogram dan segitiga dari u=[2; 1] dan v=[1; 3].<br>Langkah 1: [u v]=[[2, 1], [1, 3]].<br>Langkah 2: det([u v])=2·3−1·1=5.<br>Langkah 3: Luas paralelogram=|5|=5 satuan luas.<br>Langkah 4: Luas segitiga=5/2=2,5 satuan luas.<br>Hasil tak negatif dan hitungan terverifikasi; nilai mutlak tetap diperlukan jika determinan negatif.<br><strong>Latihan:</strong> Untuk p=[1; 4] dan q=[3; 2], hitung det([p q]) serta luas paralelogram dan segitiga terkait.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dua vektor di ℝ²; rumus segitiga mengandaikan keduanya sisi dengan titik awal sama. Geometri lebih luas dan perubahan variabel integral tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Nilai mutlak memberi faktor skala luas, sedangkan tanda menyimpan orientasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>

</details>
<details>
<summary><h2>Bab 13: Determinan melalui operasi baris</h2></summary>

<p><strong>Catatan:</strong> Lacak determinan selama eliminasi: pertukaran mengubah tanda, penskalaan mengalikan nilai, dan penambahan kelipatan baris lain tidak mengubahnya.</p>

<details>
<summary><h3>A. Tiga sifat operasi dan normalisasi</h3></summary>

<p><strong>Catatan:</strong> Sifat dasar dinyatakan sebagai aksioma, bukan dibuktikan melingkar dari rumus yang belum diperkenalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menggunakan karakterisasi determinan matriks persegi dan membedakan perubahan determinan dari kesetaraan solusi sistem.</p>
<h4>Poin bahasan</h4>
<p>Untuk A berordo n, det(Iₙ)=1. Pertukaran baris mengubah tanda; penskalaan satu baris dengan c mengalikan determinan dengan c; penambahan kelipatan baris lain tidak mengubahnya. Aturan ini berlaku untuk entri real dan menentukan determinan secara unik.</p>
<h4>Definisi &amp; notasi</h4>
<p>det adalah fungsi pada matriks persegi yang memenuhi normalisasi pada Iₙ dan tiga aturan operasi, termasuk invariansi Rᵢ←Rᵢ+kRⱼ untuk i≠j. Operasi baris elementer mempertahankan kesetaraan sistem, tetapi tidak semuanya mempertahankan det(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari det(Iₙ)=1. Kalikan nilai dengan −1 untuk tiap pertukaran, dengan c untuk Rᵢ←cRᵢ, dan biarkan tetap untuk Rᵢ←Rᵢ+kRⱼ (i≠j). Catat urutan operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 1], [1, 1]] memiliki det(A)=2·1−1·1=1. Setelah baris ditukar, B=[[1, 1], [2, 1]] dan det(B)=1·1−1·2=−1=−det(A), sesuai aturan pertukaran. Latihan: Hitung det([[3, 2], [5, 4]]) dan determinan setelah kedua baris ditukar.</p>
<h4>Batas Cakupan</h4>
<p>Eksistensi dan keunikan dapat dibuktikan melalui permutasi atau ekspansi kofaktor Bab 14; sifat-sifat di sini tidak membuktikannya. Determinan hanya didefinisikan untuk matriks persegi.</p>
<h4>Keterkaitan</h4>
<p>Mengikuti operasi elementer Bab 8 dan mendahului konstruksi kofaktor Bab 14. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>
</details>

<details>
<summary><h3>B. Penskalaan satu baris dan pencatatan faktor</h3></summary>

<p><strong>Catatan:</strong> Buku besar faktor membantu memulihkan determinan awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Melacak determinan setelah penskalaan satu baris dan memulihkan nilai sebelum operasi.</p>
<h4>Poin bahasan</h4>
<p>Untuk Rᵢ←cRᵢ, determinan baru adalah c kali nilai lama. Jika c≠0, nilai lama dapat dipulihkan; jika c=0, baris menjadi nol sehingga nilai awal tak dapat dipulihkan dari hasil. Ini berbeda dari mengalikan seluruh matriks dengan c.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika U diperoleh dari A∈ℝⁿˣⁿ dengan Rᵢ←cRᵢ, maka det(U)=c det(A), untuk setiap c∈ℝ. Pembagian untuk memulihkan det(A) mensyaratkan c≠0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Catat baris dan faktor c: det(U)=c det(A), sehingga det(A)=det(U)/c jika c≠0. Untuk beberapa skala tak nol, gunakan q=c₁⋯cₖ; sertakan faktor pertukaran jika ada.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[3, 1], [2, 2]]. Dengan R₁←2R₁ diperoleh U=[[6, 2], [2, 2]] dan det(U)=6·2−2·2=8. Karena det(U)=2 det(A), det(A)=8/2=4. Verifikasi langsung: 3·2−1·2=4. Latihan: Untuk C=[[4, 1], [3, 2]], kalikan baris kedua dengan 3, hitung det hasil, lalu pulihkan det(C).</p>
<h4>Batas Cakupan</h4>
<p>Skala satu baris berbeda dari cA; untuk A berordo n, det(cA)=cⁿ det(A). Jika c=0, pembagian tak sah dan informasi determinan awal hilang.</p>
<h4>Keterkaitan</h4>
<p>Skala semua baris menghasilkan rumus Bab 15B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>
</details>

<details>
<summary><h3>C. Penambahan kelipatan baris tanpa perubahan</h3></summary>

<p><strong>Catatan:</strong> Operasi eliminasi umum ini tidak menambah faktor determinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyederhanakan matriks tanpa mengubah determinan dan menerapkan operasi penambahan baris dengan benar.</p>
<h4>Poin bahasan</h4>
<p>Rᵢ←Rᵢ+kRⱼ mempertahankan determinan jika i≠j. k boleh real; perbarui semua entri baris sasaran dan biarkan baris lain tetap.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika B diperoleh dari A∈ℝⁿˣⁿ dengan Rᵢ←Rᵢ+kRⱼ, i≠j, maka det(B)=det(A). Baris j tidak berubah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih baris sasaran i dan sumber j≠i; tentukan k agar entri sasaran nol, lalu hitung seluruh baris baru. Untuk menghapus aᵢₖ dengan pivot aⱼₖ≠0, gunakan k=−aᵢₖ/aⱼₖ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 1], [4, 5]]. Dengan R₂←R₂−2R₁, baris kedua menjadi [4−2·2, 5−2·1]=[0, 3], sehingga B=[[2, 1], [0, 3]]. det(B)=2·3−1·0=6; det(A)=2·5−1·4=6, jadi nilainya tetap. Latihan: Untuk C=[[3, 2], [6, 7]], lakukan R₂←R₂−2R₁ dan hitung determinan sebelum serta sesudahnya.</p>
<h4>Batas Cakupan</h4>
<p>Indeks baris harus berbeda. Mengganti baris dengan kelipatan dirinya sendiri atau kombinasi yang menghilangkan baris asal bukan operasi ini dan tidak otomatis mempertahankan determinan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan jejak operasi Bab 8C dan faktorisasi LU Bab 17A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>
</details>

<details>
<summary><h3>D. Determinan segitiga dan diagonal nol</h3></summary>

<p><strong>Catatan:</strong> Hasil kali diagonal berlaku setelah bentuk segitiga dipastikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung determinan matriks segitiga dan mengenali singularitas dari diagonal nol.</p>
<h4>Poin bahasan</h4>
<p>Matriks segitiga atas memiliki nol di bawah diagonal utama, sedangkan segitiga bawah memiliki nol di atasnya. Determinan keduanya adalah hasil kali diagonal; diagonal nol membuat determinan nol dan matriks tidak invertibel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk U∈ℝⁿˣⁿ segitiga atas atau bawah, det(U)=u₁₁u₂₂⋯uₙₙ=∏ᵢ₌₁ⁿuᵢᵢ. Rumus yang sama berlaku untuk matriks diagonal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan matriks persegi dan satu sisi diagonal berisi nol, lalu kalikan diagonal utama. Jika bentuk segitiga diperoleh lewat operasi baris, koreksi pertukaran dan penskalaan untuk memulihkan det(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: U=[[2, 5, 1], [0, −3, 4], [0, 0, 2]] segitiga atas, sehingga det(U)=2·(−3)·2=−12. Semua diagonal tak nol, maka U invertibel; hasil kali diagonal sesuai rumus segitiga. Latihan: Hitung determinan L=[[-2, 0, 0], [3, 4, 0], [1, 5, 3]] dan tentukan apakah L invertibel.</p>
<h4>Batas Cakupan</h4>
<p>Hasil kali diagonal tidak langsung berlaku untuk matriks umum; diagonal saja tidak menentukan determinan tanpa bentuk segitiga.</p>
<h4>Keterkaitan</h4>
<p>Dipakai untuk memulihkan determinan pada Bab 13E dan menghitung faktor U Bab 17E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>
</details>

<details>
<summary><h3>E. Eliminasi dengan pertukaran dan faktor gabungan</h3></summary>

<p><strong>Catatan:</strong> Contoh menggabungkan pertukaran dan penskalaan untuk melatih pencatatan faktor.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memulihkan determinan asal dari bentuk segitiga dengan mencatat tiap jenis operasi.</p>
<h4>Poin bahasan</h4>
<p>Setiap pertukaran memberi faktor −1, penskalaan memberi faktor c, dan penambahan kelipatan baris lain tidak memberi faktor. Dengan s pertukaran dan produk skala q, det(U)=(−1)ˢq det(A).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika operasi pada A∈ℝⁿˣⁿ menghasilkan U segitiga, dengan s pertukaran dan skala c₁,…,cₖ, maka q=c₁⋯cₖ. Untuk q≠0, det(A)=(−1)ˢ det(U)/q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan s=0, q=1. Tambah s untuk tiap pertukaran dan kalikan q dengan tiap faktor skala; penambahan kelipatan tidak mengubah keduanya. Setelah U segitiga, kalikan diagonal dan gunakan det(A)=(−1)ˢ det(U)/q. Semua skala harus tak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[0, 2], [3, 4]]. Tukar baris sekali, jadi s=1 dan matriks [[3, 4], [0, 2]]. Skala baris kedua dengan 1/2, sehingga U=[[3, 4], [0, 1]] dan q=1/2. det(U)=3·1=3, maka det(A)=(−1)¹·3/(1/2)=−6. Verifikasi langsung: 0·4−2·3=−6. Latihan: Untuk C=[[0, 5], [2, 7]], tukar baris, skala baris kedua dengan 1/5, lalu hitung det(C) dengan mencatat s dan q.</p>
<h4>Batas Cakupan</h4>
<p>Tanpa penskalaan, q=1. Pivot nol mungkin mengharuskan pertukaran; baris nol yang muncul membuat determinan nol. Jangan membagi dengan q=0.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pembanding bagi ekspansi kofaktor Bab 14 dan PA=LU Bab 17D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>
</details>

<details>
<summary><h3>F. Mendeteksi nol dari baris dependen</h3></summary>

<p><strong>Catatan:</strong> Hubungan antarbaris dapat menunjukkan determinan nol tanpa perhitungan panjang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyimpulkan determinan nol dari ketergantungan baris dan menghubungkannya dengan singularitas.</p>
<h4>Poin bahasan</h4>
<p>Dua baris sama memberi determinan nol: pertukarannya tidak mengubah matriks, tetapi seharusnya membalik tanda determinan. Baris sebanding atau kombinasi linear yang menghasilkan baris nol juga menunjukkan ketergantungan. Matriks persegi dengan baris dependen memiliki determinan nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Baris A∈ℝⁿˣⁿ dependen jika kombinasi linear dengan koefisien tak semua nol menghasilkan vektor nol. Maka det(A)=0; eliminasi dapat mengungkap baris nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa baris sama atau sebanding, lalu cari relasi linear lain bila perlu. Gunakan penambahan kelipatan untuk mengungkap baris nol; catat pertukaran dan skala jika digunakan. Untuk matriks persegi, det(A)=0 setara dengan baris dependen dan A tidak invertibel.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 2, 0], [3, 1, 4], [4, 3, 4]]. Baris ketiga sama dengan jumlah dua baris pertama: [1+3, 2+1, 0+4]=[4, 3, 4]. Terapkan R₃←R₃−R₁ lalu R₃←R₃−R₂; hasilnya [[1, 2, 0], [3, 1, 4], [0, 0, 0]]. Kedua operasi mempertahankan determinan, sehingga det(A)=0. Latihan: Tentukan apakah baris C=[[2, 1, 3], [1, 0, 2], [5, 2, 8]] dependen; jika ya, jelaskan mengapa det(C)=0 tanpa ekspansi kofaktor.</p>
<h4>Batas Cakupan</h4>
<p>Banyak entri tak nol tidak menjamin determinan tak nol; baris nol mungkin tidak tampak sejak awal. Ketergantungan harus dibuktikan, bukan ditebak dari pola angka.</p>
<h4>Keterkaitan</h4>
<p>Memakai redundansi Bab 7 dan kriteria invertibel Bab 15A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>
</details>

</details>
<details>
<summary><h2>Bab 14: Minor, kofaktor, dan ekspansi Laplace</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun determinan secara rekursif dari submatriks hasil penghapusan baris dan kolom. Ketelitian indeks dan tanda penting.</p>
<p><strong>Brief:</strong></p>
<p>Bab ini membahas minor, kofaktor, ekspansi Laplace pada baris dan kolom, penerapan pada matriks 4×4, serta konstruksi determinan.</p>
<details>
<summary><h3>A. Submatriks terhapus dan determinan minor</h3></summary>
<p><strong>Catatan:</strong> Bedakan submatriks tersisa dari determinan minornya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membentuk submatriks terhapus dengan urutan tepat dan menghitung minor.</p>
<h4>Poin bahasan</h4><p>1) Hapus baris i dan kolom j. 2) Pertahankan urutan entri. 3) Jika A berukuran n×n, submatriks berukuran (n−1)×(n−1), sedangkan minor berupa skalar. 4) Bedakan Âᵢⱼ dari Mᵢⱼ=det(Âᵢⱼ).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝⁿˣⁿ, Âᵢⱼ ialah matriks setelah baris i dan kolom j dihapus; Mᵢⱼ=det(Âᵢⱼ), dengan 1≤i,j≤n. Untuk n=1, det matriks kosong dikonvensikan 1 bila diperlukan.</p>
<h4>Rumus &amp; prosedur</h4><p>Catat i,j; hapus baris dan kolom terkait; salin entri tersisa menurut urutan semula; hitung determinannya. Untuk A real, minor juga real.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: G=[[1, 2, 3], [0, 4, 5], [1, 0, 6]]. Untuk M₁₂, hapus baris pertama dan kolom kedua: Ĝ₁₂=[[0, 5], [1, 6]]. Maka M₁₂=0·6−5·1=−5. Hasil akhir: M₁₂=−5. Verifikasi: ad−bc=0·6−5·1=−5. Latihan: Untuk H=[[2, −1, 4], [3, 5, 0], [−2, 1, 6]], bentuk Ĥ₂₃ dan hitung M₂₃.</p>
<h4>Batas Cakupan</h4><p>Minor berarti det(Âᵢⱼ), bukan matriksnya. Penghapusan mempertahankan urutan relatif entri.</p>
<h4>Keterkaitan</h4><p>Minor membentuk kofaktor (14B) dan ekspansi Laplace (14C–14D). Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>
<details>
<summary><h3>B. Pola tanda kofaktor dan matriks kofaktor</h3></summary>
<p><strong>Catatan:</strong> Kofaktor menggabungkan tanda posisi dan minor; minor negatif pada posisi bertanda negatif memberi kofaktor positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung Cᵢⱼ, menentukan pola tanda, dan menyusun matriks kofaktor.</p>
<h4>Poin bahasan</h4><p>1) Indeks mulai dari 1; tanda ditentukan i+j. 2) Tanda berselang-seling, mulai positif di (1,1). 3) Cᵢⱼ=(−1)ⁱ⁺ʲMᵢⱼ. 4) Matriks kofaktor menempatkan Cᵢⱼ di posisi yang sama, tanpa transpose.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝⁿˣⁿ, Cᵢⱼ=(−1)ⁱ⁺ʲMᵢⱼ dan C=[Cᵢⱼ]. Pola awal: [[+, −, +], [−, +, −], [+, −, +]].</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung minor, tentukan paritas i+j (genap positif, ganjil negatif), lalu letakkan hasil pada posisi (i,j). Jangan tukar baris dan kolom.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk G=[[1, 2, 3], [0, 4, 5], [1, 0, 6]], baris kedua: C₂₁ berasal dari [[2, 3], [0, 6]], M₂₁=12; tandanya negatif, jadi C₂₁=−12. C₂₂ berasal dari [[1, 3], [1, 6]], M₂₂=3; tandanya positif, jadi C₂₂=3. C₂₃ berasal dari [[1, 2], [1, 0]], M₂₃=−2; tandanya negatif, jadi C₂₃=2. Hasil akhir: baris kedua C ialah [−12, 3, 2]. Verifikasi: pola tanda [−, +, −] memberi [−12, 3, 2]. Latihan: Untuk J=[[3, 1, −2], [0, 4, 5], [2, −1, 1]], hitung C₁₃ dan C₃₂.</p>
<h4>Batas Cakupan</h4><p>Matriks kofaktor bukan adjugat: adj(A)=Cᵀ. Jangan transpose saat menghitung kofaktor.</p>
<h4>Keterkaitan</h4><p>Transpose C membentuk adjugat untuk rumus invers pada Bab 16A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>
<details>
<summary><h3>C. Ekspansi sepanjang satu baris</h3></summary>
<p><strong>Catatan:</strong> Ekspansi Laplace menjumlahkan hasil kali entri baris dan kofaktor seposisi; tiap kofaktor memakai determinan lebih kecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung determinan melalui baris, mencocokkan indeks, dan memanfaatkan entri nol.</p>
<h4>Poin bahasan</h4><p>1) Tetapkan baris i. 2) Tiap suku aᵢⱼCᵢⱼ memakai minor yang menghapus baris i dan kolom j. 3) Setiap baris matriks persegi dapat dipilih. 4) Entri nol memberi suku nol.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝⁿˣⁿ, det(A)=Σⱼ₌₁ⁿaᵢⱼCᵢⱼ=Σⱼ₌₁ⁿaᵢⱼ(−1)ⁱ⁺ʲdet(Âᵢⱼ), dengan i tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih baris, utamakan yang banyak nol. Abaikan entri nol; untuk sisanya hitung minor, kofaktor, dan aᵢⱼCᵢⱼ, lalu jumlahkan. A harus persegi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ekspansi baris pertama G=[[1, 2, 3], [0, 4, 5], [1, 0, 6]]. C₁₁=4·6−5·0=24. Minor C₁₂ bernilai 0·6−5·1=−5; tandanya negatif, jadi C₁₂=5. Minor C₁₃ bernilai 0·0−4·1=−4; tandanya positif, jadi C₁₃=−4. Maka det(G)=1·24+2·5+3·(−4)=22. Hasil akhir: det(G)=22. Verifikasi singkat: ekspansi kolom pertama pada subbab D juga memberi 22. Latihan: Hitung determinan K=[[2, 0, 1], [3, −1, 4], [1, 2, 0]] dengan ekspansi baris kedua.</p>
<h4>Batas Cakupan</h4><p>Jangan mencampur kofaktor dari baris berbeda. Baris mana pun sah jika tanda dan minor benar.</p>
<h4>Keterkaitan</h4><p>Rumus enam suku untuk 3×3 diperoleh dengan mengembangkan minor 2×2. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>
<details>
<summary><h3>D. Ekspansi sepanjang satu kolom</h3></summary>
<p><strong>Catatan:</strong> Ekspansi kolom mengikuti aturan baris; pilihan berbeda dapat menjadi pemeriksaan silang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan ekspansi kolom, memilih kolom efisien, dan memahami kesamaan hasil.</p>
<h4>Poin bahasan</h4><p>1) Tetapkan kolom j; i berjalan dari 1 sampai n. 2) Pasangkan aᵢⱼ dengan Cᵢⱼ. 3) Banyak nol mengurangi hitungan. 4) Tiap kolom menghasilkan det(A).</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝⁿˣⁿ dan kolom j, det(A)=Σᵢ₌₁ⁿaᵢⱼCᵢⱼ=Σᵢ₌₁ⁿaᵢⱼ(−1)ⁱ⁺ʲdet(Âᵢⱼ), dengan j tetap.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih kolom; abaikan nol. Untuk entri lain, hapus baris i dan kolom j, hitung minor dan tanda (−1)ⁱ⁺ʲ, kalikan dengan entri, lalu jumlahkan. Matriks harus persegi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ekspansi kolom pertama G=[[1, 2, 3], [0, 4, 5], [1, 0, 6]]. Pada (1,1), minor 4·6−5·0=24 dan C₁₁=24. Pada (2,1), a₂₁=0 sehingga sukunya nol. Pada (3,1), minor 2·5−3·4=−2; 3+1 genap, jadi C₃₁=−2. Maka det(G)=1·24+0·C₂₁+1·(−2)=22. Hasil akhir: det(G)=22. Verifikasi singkat: sama dengan ekspansi baris pertama. Latihan: Hitung det(L) dengan ekspansi kolom kedua, L=[[1, 0, 2], [3, 4, −1], [2, 0, 5]].</p>
<h4>Batas Cakupan</h4><p>Kesamaan hasil dijamin teorema Laplace. Tanda memakai indeks asli sebelum penghapusan.</p>
<h4>Keterkaitan</h4><p>Kesamaan determinan matriks dan transposenya menghubungkan ekspansi baris dan kolom; dibahas pada Bab 15E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>
<details>
<summary><h3>E. Ekspansi jarang untuk ukuran empat</h3></summary>
<p><strong>Catatan:</strong> Ekspansi 4×4 menghasilkan determinan 3×3. Banyak nol mengurangi hitungan, bukan mengubah hasil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan ekspansi Laplace pada 4×4 dan menghitung minor bertahap, bukan memperluas aturan Sarrus.</p>
<h4>Poin bahasan</h4><p>1) Minor berukuran 3×3. 2) Pasangkan entri dan kofaktor seposisi. 3) Pilih baris atau kolom dengan sedikit entri bukan nol. 4) Untuk blok diagonal terkait, determinan adalah hasil kali determinan blok.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A∈ℝ⁴ˣ⁴, det(A)=Σⱼ₌₁⁴aᵢⱼCᵢⱼ; kofaktor memakai minor 3×3 dan tanda posisi. Jika A=diag(B,d), B∈ℝ³ˣ³, maka det(A)=d det(B).</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih baris atau kolom dengan sedikit entri bukan nol. Untuk tiap entri bukan nol, hitung minor 3×3, kalikan dengan entri dan tanda (−1)ⁱ⁺ʲ, lalu jumlahkan. Untuk diag(B,d), ekspansi memberi faktor d.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A=diag(B,2), B=[[2, 1, 0], [1, 3, 1], [0, 2, 4]]. Ekspansi baris keempat A hanya memiliki suku kolom keempat; tandanya positif dan minornya B, jadi det(A)=2 det(B). Ekspansi B pada baris pertama: minor pertama [[3, 1], [2, 4]] bernilai 3·4−1·2=10; minor kedua [[1, 1], [0, 4]] bernilai 4, dengan kofaktor −4; suku ketiga nol. Maka det(B)=2·10+1·(−4)+0=16, sehingga det(A)=2·16=32. Hasil akhir: det(A)=32. Verifikasi: ekspansi baris keempat memberi 2·16. Latihan: Hitung determinan P=[[1, 0, 2, 0], [0, 3, 1, 0], [2, 0, 0, 1], [0, 0, 4, 2]] dengan baris atau kolom paling efisien.</p>
<h4>Batas Cakupan</h4><p>Aturan Sarrus hanya berlaku untuk 3×3. Identitas diag(B,d) ialah kasus blok diagonal; blok umum memerlukan syarat tersendiri.</p>
<h4>Keterkaitan</h4><p>Contoh blok diagonal menghubungkan ekspansi Laplace dengan aturan determinan blok pada Bab 18A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>
<details>
<summary><h3>F. Konstruksi dan keunikan fungsi determinan</h3></summary>
<p><strong>Catatan:</strong> Ekspansi Laplace mendefinisikan determinan secara rekursif. Keunikan mengikuti sifat determinan, bukan contoh hitungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan konstruksi rekursif dan keunikan berdasarkan multilinearitas, alternasi, dan normalisasi.</p>
<h4>Poin bahasan</h4><p>1) Basis det([a])=a; ekspansi menentukan ukuran lebih besar. 2) Determinan multilinear terhadap baris. 3) Nilainya nol jika dua baris sama; pertukaran baris mengubah tanda. 4) Bersama det(I)=1, sifat itu menentukan fungsi determinan secara unik.</p>
<h4>Definisi &amp; notasi</h4><p>Mulai dari det([a])=a untuk a∈ℝ. Untuk n≥2, det(A)=Σᵢ₌₁ⁿaᵢ₁(−1)ⁱ⁺¹det(Âᵢ₁). Keunikan berlaku bagi fungsi matriks persegi ke ℝ yang multilinear terhadap baris, nol jika dua baris sama, dan bernilai 1 pada I.</p>
<h4>Rumus &amp; prosedur</h4><p>Definisikan ukuran n dari ukuran n−1 melalui ekspansi. Buktikan sifat dengan induksi: periksa linearitas satu baris, bedakan baris yang dihapus dari yang tetap dalam minor, buktikan alternasi, lalu verifikasi det(I)=1. Untuk keunikan, kurangkan dua fungsi yang memenuhi sifat dan tunjukkan selisihnya nol pada semua matriks, misalnya melalui operasi baris atau ekspansi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ekspansi kolom pertama A=[[2, 3], [5, 7]]. Minor suku pertama [7], sehingga 2·det([7])=2·7=14. Minor suku kedua [3] bertanda negatif, sehingga 5·(−det([3]))=5·(−3)=−15. Jadi det(A)=14−15=−1. Hasil akhir: det([[2, 3], [5, 7]])=−1. Verifikasi: 2·7−3·5=14−15=−1. Untuk [[2, 3], [2, 3]], determinan 2·3−3·2=0 karena baris sama. Latihan: Ekspansi kolom pertama Q=[[4, −2], [3, 5]], lalu periksa dengan rumus 2×2.</p>
<h4>Batas Cakupan</h4><p>Contoh 2×2 bukan bukti umum multilinearitas atau keunikan. Dalam induksi, bedakan baris yang dihapus dari yang tetap dalam minor. Argumen berlaku untuk matriks persegi; generalisasi ke medan lain memerlukan domain skalar sesuai.</p>
<h4>Keterkaitan</h4><p>Konstruksi mendasari sifat determinan pada Bab 13A; multilinearitas mendukung aturan Cramer pada Bab 16D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.2; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Identitas determinan dan syarat invertibel</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan reduksi baris, rank, dan determinan. Periksa syarat tiap rumus: matriks harus persegi; rumus invers memerlukan matriks invertibel.</p>

<details>
<summary><h3>A. Determinan tak nol ekuivalen invertibel</h3></summary>

<p><strong>Catatan:</strong> Untuk matriks persegi, determinan tak nol, rank penuh, dan keberadaan invers ekuivalen.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan det(A) ≠ 0 ⇔ rank(A) = n ⇔ A invertibel untuk A ∈ ℝⁿˣⁿ.</p>

<h4>Poin bahasan</h4>
<p>• Operasi baris mempertahankan rank; pertukaran baris mengubah tanda determinan, skala baris mengalikannya dengan skala, dan penambahan kelipatan baris tidak mengubahnya.<br>• Determinan matriks segitiga ialah hasil kali diagonal.<br>• Rank(A) = n berarti n pivot dan solusi tunggal untuk setiap Ax = b.<br>• Jika rank(A) &lt; n, ada x ≠ 0 dengan Ax = 0; A singular dan tidak invertibel.</p>

<h4>Definisi &amp; notasi</h4>
<p>A ∈ ℝⁿˣⁿ berordo n; rank(A) ialah banyak pivot. A invertibel jika AA⁻¹ = A⁻¹A = I. Berlaku det(A) ≠ 0 ⇔ rank(A) = n ⇔ A invertibel.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Eliminasi A sambil mencatat pertukaran dan skala baris. n pivot berarti A invertibel dan det(A) ≠ 0; kurang dari n berarti singular dan det(A) = 0. Untuk menghitung determinan, sesuaikan faktor operasi baris atau gunakan matriks segitiga.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1, 2], [3, 5]]. Baris 2 → baris 2 − 3 baris 1 memberi [[1, 2], [0, −1]] tanpa mengubah determinan. Jadi det(A) = 1 · (−1) = −1 ≠ 0; rank(A) = 2 dan A invertibel. A⁻¹ = [[−5, 2], [3, −1]].<br>Verifikasi: AA⁻¹ = [[1, 0], [0, 1]].<br>Latihan: Tentukan determinan, rank, dan invertibilitas B = [[2, 4], [1, 2]].</p>

<h4>Batas Cakupan</h4>
<p>Kesetaraan ini untuk matriks persegi. Matriks singular mungkin menyelesaikan beberapa b, tetapi tidak memiliki solusi tunggal untuk setiap b. Matriks tak persegi tidak memiliki determinan atau invers dua sisi seperti di sini.</p>

<h4>Keterkaitan</h4>
<p>Karakterisasi ini menghubungkan reduksi baris, invers, dan solusi sistem linear. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2–§3.3.</p>

</details>

<details>
<summary><h3>B. Skala seluruh matriks dan homogenitas derajat n</h3></summary>

<p><strong>Catatan:</strong> Skala seluruh matriks berarti mengalikan setiap baris; berbeda dari skala satu baris karena faktor determinan muncul n kali.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menurunkan dan menggunakan det(cA) = cⁿ det(A) untuk A ∈ ℝⁿˣⁿ dan c ∈ ℝ.</p>

<h4>Poin bahasan</h4>
<p>• Determinan linear terhadap satu baris saat baris lain tetap.<br>• Pada cA, setiap dari n baris menyumbang faktor c, sehingga faktornya cⁿ.<br>• Jika c = 0 dan n ≥ 1, kedua ruas nol.<br>• Determinan homogen berderajat n terhadap skala matriks, bukan linear terhadap semua entri sekaligus.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝⁿˣⁿ, c ∈ ℝ, n ≥ 1, cA berarti semua entri dikalikan c. det(cA) = cⁿ det(A), termasuk saat c = 0.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A berordo n, lalu keluarkan faktor c dari setiap baris dengan linearitas per baris; hasilnya cⁿ det(A). Jika c = 0, determinan langsung nol. Jangan gunakan satu faktor c kecuali hanya satu baris diskalakan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1, 2, 0], [0, 1, 3], [2, 0, 1]]. Ekspansi baris pertama: det(A) = 1 · (1 · 1 − 3 · 0) − 2 · (0 · 1 − 3 · 2) = 1 + 12 = 13. Maka det(3A) = 3³ · 13 = 27 · 13 = 351.<br>Verifikasi: ketiga baris masing-masing menyumbang faktor 3, total 3 · 3 · 3 = 27.<br>Latihan: Hitung det(2C) untuk C = [[1, 0], [2, 3]].</p>

<h4>Batas Cakupan</h4>
<p>A harus persegi berordo n; pangkat n berasal dari banyaknya baris. Skala negatif memberi tanda sesuai paritas n.</p>

<h4>Keterkaitan</h4>
<p>Homogenitas mengikuti linearitas per baris dan melengkapi aturan skala satu baris. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>

</details>

<details>
<summary><h3>C. Determinan produk melalui matriks elementer</h3></summary>

<p><strong>Catatan:</strong> det(AB) = det(A) det(B) tetap berlaku jika salah satu faktor singular. Pisahkan kasus agar tidak membagi dengan determinan nol.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan dan menjelaskan det(AB) = det(A) det(B) untuk A, B ∈ ℝⁿˣⁿ.</p>

<h4>Poin bahasan</h4>
<p>• Jika B singular, ada x ≠ 0 dengan Bx = 0, sehingga ABx = 0 dan AB singular.<br>• Jika B invertibel, identitas mengikuti sifat determinan terhadap komposisi atau reduksi dengan matriks elementer.<br>• Kedua kasus menghasilkan identitas yang sama.<br>• Identitas ini tidak menyatakan AB = BA.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A dan B persegi berordo sama n, det(AB) = det(A) det(B). Matriks elementer berasal dari I melalui satu operasi baris; perkalian di kiri menerapkan operasi itu pada baris.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A, B ∈ ℝⁿˣⁿ; hitung det(A) det(B) atau det(AB). Dalam pembuktian, untuk B singular gunakan Bx = 0 dengan x ≠ 0; untuk B invertibel gunakan operasi elementer atau sifat komposisi. Jangan membagi dengan det(B) tanpa memastikan B invertibel.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1, 2], [3, 4]], B = [[2, 1], [1, 1]]. det(A) = 4 − 6 = −2; det(B) = 2 − 1 = 1. AB = [[4, 3], [10, 7]], sehingga det(AB) = 28 − 30 = −2 = det(A) det(B).<br>Verifikasi: kedua cara menghasilkan −2.<br>Latihan: Untuk P = [[1, 0], [2, 3]] dan Q = [[2, 1], [0, 1]], hitung det(PQ) dan det(P) det(Q).</p>

<h4>Batas Cakupan</h4>
<p>A dan B harus persegi berordo sama. Umumnya AB ≠ BA, meski det(AB) = det(BA). Jangan membagi dengan determinan faktor singular.</p>

<h4>Keterkaitan</h4>
<p>Identitas ini mendasari determinan invers dan pangkat, serta berguna untuk perubahan basis dan komposisi transformasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2–§3.3.</p>

</details>

<details>
<summary><h3>D. Determinan invers dan pangkat</h3></summary>

<p><strong>Catatan:</strong> Invers dan pangkat negatif mensyaratkan A invertibel. Pangkat nol menggunakan matriks identitas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan det(A⁻¹) dan det(Aᵏ), dengan syarat untuk eksponen positif, nol, dan negatif.</p>

<h4>Poin bahasan</h4>
<p>• Dari AA⁻¹ = I, det(A) det(A⁻¹) = 1.<br>• Maka det(A⁻¹) = 1/det(A) jika A invertibel dan det(A) ≠ 0.<br>• Untuk k &gt; 0, det(Aᵏ) = det(A)ᵏ; untuk k = 0, det(A⁰) = det(I) = 1.<br>• Untuk k &lt; 0, A harus invertibel dan det(Aᵏ) = det(A)ᵏ.</p>

<h4>Definisi &amp; notasi</h4>
<p>A⁰ = I bagi setiap matriks persegi. Aᵏ untuk k negatif hanya terdefinisi jika A invertibel. Dalam hal itu, det(A⁻¹) = 1/det(A) dan det(Aᵏ) = det(A)ᵏ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A persegi; untuk invers atau k &lt; 0, pastikan A invertibel. Gunakan det(AA⁻¹) = det(I) = 1. Untuk k &gt; 0 terapkan aturan produk berulang, untuk k = 0 gunakan I, dan untuk k &lt; 0 gunakan A⁻¹. Jika A singular, pangkat negatif tidak terdefinisi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: D = [[4, 0], [0, −1]], det(D) = −4. D⁻¹ = [[1/4, 0], [0, −1]], jadi det(D⁻¹) = −1/4 = 1/det(D). D² = [[16, 0], [0, 1]], jadi det(D²) = 16 = (−4)². D⁻² = [[1/16, 0], [0, 1]], jadi det(D⁻²) = 1/16 = (−4)⁻².<br>Verifikasi: DD⁻¹ = I dan semua determinan sesuai aturan pangkat.<br>Latihan: Untuk E = [[2, 0], [0, 5]], hitung det(E⁻¹) dan det(E³).</p>

<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk matriks persegi; invers dan pangkat negatif memerlukan A invertibel. Jika A singular, A⁰ tetap I; jangan gunakan 0⁰ untuk menentukan det(A⁰).</p>

<h4>Keterkaitan</h4>
<p>Rumus mengikuti identitas determinan produk serta definisi invers dan pangkat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>

</details>

<details>
<summary><h3>E. Determinan transpose dan operasi kolom</h3></summary>

<p><strong>Catatan:</strong> Transpose menukar baris dan kolom, sehingga aturan determinan kolom mengikuti aturan baris. Operasi kolom tidak otomatis mempertahankan sistem Ax = b.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan det(Aᵀ) = det(A) dan aturan determinan untuk operasi kolom.</p>

<h4>Poin bahasan</h4>
<p>• det(Aᵀ) = det(A).<br>• Menukar dua kolom mengubah tanda; mengalikan satu kolom dengan c mengalikan determinan dengan c.<br>• Penambahan kelipatan kolom lain tidak mengubah determinan.<br>• Operasi kolom sah untuk determinan, tetapi bukan operasi baris pada matriks diperbesar [A | b].</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝⁿˣⁿ, Aᵀ menukar baris dan kolom. det(Aᵀ) = det(A), sehingga aturan kolom mengikuti aturan baris.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan matriks persegi. Pertukaran kolom mengubah tanda; skala satu kolom mengalikan determinan dengan skalar; penambahan kelipatan kolom tidak mengubahnya. Catat perubahan sebelum menyederhanakan. Untuk Ax = b, jangan perlakukan operasi kolom sebagai operasi baris.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: H = [[1, 2, 0], [0, 3, 1], [2, 1, 4]]. Ekspansi baris pertama memberi det(H) = 1 · (12 − 1) − 2 · (0 − 2) = 11 + 4 = 15. Hᵀ = [[1, 0, 2], [2, 3, 1], [0, 1, 4]]. Ekspansi baris pertama memberi det(Hᵀ) = 1 · 11 + 2 · 2 = 15.<br>Verifikasi: det(Hᵀ) = det(H) = 15.<br>Latihan: Hitung det(K) dan det(Kᵀ) untuk K = [[2, 1, 0], [1, 2, 1], [0, 1, 3]].</p>

<h4>Batas Cakupan</h4>
<p>Identitas transpose dan aturan kolom berlaku untuk matriks persegi. Operasi kolom tidak mempertahankan sistem dengan variabel dan ruas kanan tetap; untuk menyelesaikannya, gunakan operasi baris pada [A | b].</p>

<h4>Keterkaitan</h4>
<p>Transpose menurunkan aturan kolom dari aturan baris dan memperluas teknik menghitung determinan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>

</details>

<details>
<summary><h3>F. Determinan jumlah bukan jumlah determinan</h3></summary>

<p><strong>Catatan:</strong> Determinan linear terhadap satu baris saat baris lain tetap, tetapi umumnya tidak linear terhadap penjumlahan matriks.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membantah det(A + B) = det(A) + det(B) dengan contoh dan mengaitkannya dengan multilinearitas per baris.</p>

<h4>Poin bahasan</h4>
<p>• Aditivitas berlaku saat satu baris dijumlahkan dan baris lain tetap.<br>• Pada A + B, beberapa baris berubah; ekspansi multilinear memuat suku silang.<br>• Skala seluruh matriks mengikuti derajat n, bukan linearitas global.<br>• Kesamaan mungkin terjadi pada pasangan tertentu, tetapi bukan identitas umum.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A dan B persegi berordo sama, umumnya det(A + B) ≠ det(A) + det(B). Multilinearitas berarti linearitas terhadap satu baris atau kolom saat yang lain tetap.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih matriks persegi berordo sama, hitung det(A + B), det(A), dan det(B), lalu bandingkan. Satu contoh dengan hasil berbeda membantah identitas umum; penyebabnya beberapa baris berubah sekaligus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[2, 0], [0, 1]] dan B = [[1, 0], [0, 3]]. A + B = [[3, 0], [0, 4]], jadi det(A + B) = 3 · 4 = 12. det(A) = 2; det(B) = 3; jumlahnya 5. Maka 12 ≠ 5.<br>Verifikasi: determinan matriks diagonal adalah hasil kali entri diagonal.<br>Latihan: Bandingkan det(U + V) dengan det(U) + det(V), untuk U = [[1, 0], [0, 2]] dan V = [[3, 0], [0, 1]].</p>

<h4>Batas Cakupan</h4>
<p>Contoh ini menolak aditivitas sebagai aturan umum, bukan untuk setiap pasangan. Linearitas satu baris tetap berlaku jika baris lain tidak berubah.</p>

<h4>Keterkaitan</h4>
<p>Contoh membedakan multilinearitas dari linearitas biasa dan selaras dengan homogenitas derajat n. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2.</p>

</details>

</details>
<details>
<summary><h2>Bab 16: Adjugat dan aturan Cramer</h2></summary>

<p><strong>Catatan:</strong> Kofaktor berguna untuk identitas teoretis dan sistem kecil, bukan sebagai algoritme numerik unggul. Untuk sistem besar, eliminasi biasanya lebih efisien.</p>

<details>
<summary><h3>A. Adjugat sebagai transpose kofaktor</h3></summary>

<p><strong>Catatan:</strong> Jangan melewatkan transpose: matriks kofaktor dan adjugat berbeda posisi pada entri luar diagonal.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membentuk adj(A) dengan indeks benar dan membedakannya dari matriks kofaktor.</p>

<h4>Poin bahasan</h4>
<p>Untuk A ∈ ℝⁿˣⁿ, minor Mᵢⱼ diperoleh dengan menghapus baris i dan kolom j; kofaktor Cᵢⱼ=(−1)ⁱ⁺ʲ det(Mᵢⱼ). Matriks kofaktor C menempatkan Cᵢⱼ di (i,j), sedangkan adj(A)=Cᵀ menempatkannya di (j,i). Tanda dimulai dengan + di (1,1) dan berselang-seling. Determinan matriks kosong untuk minor matriks 1 × 1 bernilai 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Minor Mᵢⱼ berukuran (n−1) × (n−1), Cᵢⱼ=(−1)ⁱ⁺ʲ det(Mᵢⱼ), C=[Cᵢⱼ], dan adj(A)=Cᵀ. Untuk A=[[a, b], [c, d]], adj(A)=[[d, −b], [−c, a]].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A persegi; hitung setiap minor dan kalikan dengan (−1)ⁱ⁺ʲ; susun C pada posisi asal kofaktor; lalu transpose C. Periksa bahwa entri luar diagonal bertukar posisi. Prosedur berlaku untuk matriks singular maupun nonsingular.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk A=[[3, 1], [2, 1]], minor M₁₁=1, M₁₂=2, M₂₁=1, M₂₂=3. Kofaktornya C₁₁=1, C₁₂=−2, C₂₁=−1, C₂₂=3, sehingga C=[[1, −2], [−1, 3]]. Transpose memberi hasil akhir adj(A)=[[1, −1], [−2, 3]]. Verifikasi singkat: det(A)=3(1)−1(2)=1 dan A adj(A)=[[1, 0], [0, 1]].<br />Latihan: Hitung matriks kofaktor dan adjugat B=[[4, 2], [1, 3]].</p>

<h4>Batas Cakupan</h4>
<p>Adjugat adalah transpose matriks kofaktor, bukan adjoint konjugat pada matriks kompleks. Menghitung banyak minor besar bukan cara efisien mencari invers matriks besar.</p>

<h4>Keterkaitan</h4>
<p>Memakai ekspansi kofaktor Bab 14B dan menyediakan numerator invers pada Bab 16B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.3.</p>

</details>

<details>
<summary><h3>B. Identitas adjugat termasuk kasus singular</h3></summary>

<p><strong>Catatan:</strong> Identitas produk berlaku untuk semua matriks persegi; rumus invers memerlukan determinan tak nol.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membuktikan A adj(A)=adj(A)A=det(A)I dan menjelaskan validitasnya saat A singular.</p>

<h4>Poin bahasan</h4>
<p>Entri diagonal A adj(A) adalah ekspansi determinan menurut baris terkait. Entri luar diagonal adalah determinan matriks dengan dua baris sama, sehingga nol. Ekspansi menurut kolom memberi adj(A)A=det(A)I. Hanya jika det(A)≠0 berlaku A⁻¹=adj(A)/det(A).</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝⁿˣⁿ, I berukuran n × n dan A adj(A)=adj(A)A=det(A)I. A invertibel tepat ketika det(A)≠0; jika det(A)=0, produk sama dengan matriks nol tidak menyatakan A memiliki invers.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Entri (i,j) A adj(A) adalah Σₖ aᵢₖCⱼₖ. Jika i=j, ini ekspansi det(A) menurut baris i. Jika i≠j, ini determinan dengan baris j diganti baris i, sehingga dua baris sama dan hasilnya nol. Argumen kolom serupa membuktikan adj(A)A. Bagi dengan det(A) hanya jika det(A)≠0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 2], [2, 4]]. det(A)=1(4)−2(2)=0. Matriks kofaktor C=[[4, −2], [−2, 1]], jadi adj(A)=[[4, −2], [−2, 1]]. Perkalian kiri memberi [[1(4)+2(−2), 1(−2)+2(1)], [2(4)+4(−2), 2(−2)+4(1)]]=[[0, 0], [0, 0]]. Perkalian kanan memberi [[4(1)+(−2)2, 4(2)+(−2)4], [(−2)1+1(2), (−2)2+1(4)]]=[[0, 0], [0, 0]]. Hasil akhir: kedua produk sama dengan det(A)I=O₂₂; A tidak memiliki invers. Verifikasi singkat: kedua produk memang matriks nol.<br />Latihan: Hitung adj(B), B adj(B), dan adj(B)B untuk B=[[2, 1], [4, 2]], tanpa membagi dengan det(B).</p>

<h4>Batas Cakupan</h4>
<p>Identitas adjugat tidak mensyaratkan A invertibel, tetapi A⁻¹=adj(A)/det(A) hanya sah jika det(A)≠0. Kasus singular tidak memberi invers atau solusi unik.</p>

<h4>Keterkaitan</h4>
<p>Menggabungkan ekspansi determinan Bab 13F, kofaktor Bab 14C, dan syarat invertibel Bab 15A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.3.</p>

</details>

<details>
<summary><h3>C. Cramer pada sistem dua dan tiga variabel</h3></summary>

<p><strong>Catatan:</strong> Penggantian satu kolom memilih koordinat solusi. Solusi tunggal diperoleh hanya untuk matriks koefisien persegi dengan determinan tak nol.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung solusi sistem persegi dengan mengganti satu kolom matriks koefisien oleh ruas kanan.</p>

<h4>Poin bahasan</h4>
<p>Untuk Ax=b, definisikan Aⱼ sebagai A dengan kolom ke-j diganti b. Jika det(A)≠0, solusi tunggal memenuhi xⱼ=det(Aⱼ)/det(A). Jika det(A)=0, rasio tidak berlaku dan Cramer tidak mengklasifikasi solusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika A=[a₁ … aₙ] ∈ ℝⁿˣⁿ, maka Aⱼ=[a₁ … aⱼ₋₁ b aⱼ₊₁ … aₙ]. Untuk det(A)≠0, xⱼ=det(Aⱼ)/det(A), j=1,…,n. Pada [A | b], penggantian dilakukan pada kolom A, bukan baris.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan A persegi dan hitung det(A). Jika nol, gunakan eliminasi atau rank, bukan rasio Cramer. Jika tak nol, ganti setiap kolom ke-j dengan b, hitung xⱼ=det(Aⱼ)/det(A), lalu verifikasi Ax=b. Untuk n=2 atau 3, determinan dapat dihitung dengan ekspansi kofaktor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 1], [1, 1]], b=[5; 3]. det(A)=2(1)−1(1)=1≠0. A₁=[[5, 1], [3, 1]], det(A₁)=5−3=2, jadi x₁=2. A₂=[[2, 5], [1, 3]], det(A₂)=6−5=1, jadi x₂=1. Hasil akhir: x=[2; 1]. Verifikasi singkat: Ax=[2(2)+1; 2+1]=[5; 3]=b.<br />Latihan: Selesaikan dengan Cramer untuk A=[[3, 1], [2, 2]] dan b=[7; 8]; tunjukkan determinan dan verifikasi substitusi.</p>

<h4>Batas Cakupan</h4>
<p>Cramer memberi solusi tunggal untuk sistem persegi dengan det(A)≠0. Menghitung banyak determinan tidak efisien untuk sistem besar. Jangan mengganti baris, atau menghitung rasio dengan penyebut nol.</p>

<h4>Keterkaitan</h4>
<p>Konsistensi dan verifikasi merujuk Bab 11E serta Buku 07. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.3.</p>

</details>

<details>
<summary><h3>D. Pembuktian Cramer melalui multilinear kolom</h3></summary>

<p><strong>Catatan:</strong> Sifat multilinear determinan menjelaskan rasio Cramer. Pembuktian mengasumsikan solusi tersedia dan det(A)≠0 untuk pembagian.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan mengapa det(Aⱼ) memilih tepat bobot xⱼ dalam b sebagai kombinasi kolom A.</p>

<h4>Poin bahasan</h4>
<p>Tulis b=Σₖ₌₁ⁿxₖaₖ. Mengganti kolom j oleh b dan menguraikan determinan secara linear menghasilkan suku-suku. Untuk k≠j, suku memiliki dua kolom sama dan determinannya nol; suku k=j adalah xⱼ det(A). Maka det(Aⱼ)=xⱼdet(A), dan pembagian sah jika det(A)≠0.</p>

<h4>Definisi &amp; notasi</h4>
<p>Misalkan A=[a₁ … aₙ] ∈ ℝⁿˣⁿ, Ax=b, dan Aⱼ=[a₁ … aⱼ₋₁ b aⱼ₊₁ … aₙ]. Dari b=Σₖ₌₁ⁿxₖaₖ, multilinearitas memberi det(Aⱼ)=xⱼdet(A). Untuk det(A)≠0, xⱼ=det(Aⱼ)/det(A).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan b=Σₖ₌₁ⁿxₖaₖ; masukkan jumlah itu pada kolom j Aⱼ; uraikan determinan menurut linearitas kolom. Suku k≠j nol karena kolom berulang, sedangkan suku k=j bernilai xⱼdet(A). Bagi hanya untuk det(A)≠0. Bukti ini menjelaskan rumus, bukan menganjurkan prosedur numerik.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4, 1], [1, 2]], x=[2; 3], sehingga a₁=[4; 1], a₂=[1; 2], dan b=2a₁+3a₂=[11; 8]. A₂=[[4, 11], [1, 8]]. Dengan multilinearitas, det(A₂)=det([a₁, 2a₁+3a₂])=2det([a₁, a₁])+3det([a₁, a₂])=0+3det(A). Karena det(A)=8−1=7, det(A₂)=21 dan x₂=21/7=3. Hasil akhir: det(A₂)=x₂det(A). Verifikasi singkat: A[2; 3]=[11; 8]=b.<br />Latihan: Untuk A=[[3, 2], [1, 4]] dan x=[1; 2], hitung b=Ax dan verifikasi det(A₁)=x₁det(A) melalui multilinearitas.</p>

<h4>Batas Cakupan</h4>
<p>Pembagian dalam rumus memerlukan det(A)≠0. Jika A singular, representasi b mungkin tidak ada atau tidak tunggal; bukti ini tidak mengklasifikasi solusi.</p>

<h4>Keterkaitan</h4>
<p>Memakai multilinearitas determinan Bab 14F, operasi kolom Bab 15E, dan batas pembagian Bab 15A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.3.</p>

</details>

<details>
<summary><h3>E. Mengapa Cramer tidak mengklasifikasi semua kasus singular</h3></summary>

<p><strong>Catatan:</strong> Jika det(A)=0, semua rasio Cramer tidak terdefinisi, termasuk 0/0.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menolak kesimpulan bahwa semua numerator nol menjamin tak hingga banyak solusi, serta memeriksa konsistensi melalui persamaan asal atau rank.</p>

<h4>Poin bahasan</h4>
<p>Pada sistem singular, rasio Cramer tidak menghasilkan koordinat. Semua determinan pengganti dapat nol untuk sistem konsisten maupun tidak konsisten. Contoh A=O₂₂ dan b=[1; 0] tidak memiliki solusi. Sistem konsisten tepat ketika rank(A)=rank([A | b]); jika konsisten, rank kurang dari jumlah peubah berarti ada tak hingga banyak solusi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika det(A)=0, det(Aⱼ)/det(A) tidak terdefinisi; 0/0 bukan bilangan. Untuk A ∈ ℝⁿˣⁿ, Ax=b konsisten tepat ketika rank(A)=rank([A | b]). Jika konsisten dan rank(A)<n, ada peubah bebas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jangan membagi dengan det(A). Bentuk [A | b] dan lakukan eliminasi. Baris [0 … 0 | c], c≠0, menunjukkan ketidakkonsistenan. Jika tidak ada, sistem konsisten; tentukan banyak solusi dari peubah bebas atau rank. Laporkan tidak ada solusi, satu solusi, atau tak hingga banyak solusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=O₂₂=[[0, 0], [0, 0]], b=[1; 0]. det(A)=0. A₁=[[1, 0], [0, 0]] dan det(A₁)=0; A₂=[[0, 1], [0, 0]] dan det(A₂)=0. Rasio keduanya 0/0, tidak terdefinisi. Baris pertama Ax=b menuntut 0=1. Hasil akhir: tidak ada solusi. Verifikasi singkat: [A | b]=[[0, 0, 1], [0, 0, 0]] memuat [0, 0 | 1].<br />Latihan: Untuk A=[[1, 2], [2, 4]] dan b=[3; 6], hitung det(A), det(A₁), det(A₂), lalu tentukan konsistensi dan banyak solusi dari persamaan asal.</p>

<h4>Batas Cakupan</h4>
<p>Cramer tidak mengklasifikasi sistem singular dari determinan pengganti. Sistem dapat tidak konsisten atau memiliki tak hingga banyak solusi; bedakan dengan eliminasi, rank, atau persamaan asal. Gunakan Buku 07 untuk pembahasan solusi sistem.</p>

<h4>Keterkaitan</h4>
<p>Melengkapi kompatibilitas Bab 11F dan kriteria rank Buku 07 Bab 10. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.3.</p>

</details>

</details>
<details>
<summary><h2>Bab 17: Faktorisasi segitiga secara aljabar eksak</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengubah jejak eliminasi menjadi LU atau PA=LU, lalu memakai faktor untuk menyelesaikan sistem dan menghitung determinan. Contoh eksak pada matriks kecil; ini bukan algoritme numerik produksi.</p>

<details>
<summary><h3>A. Membangun L dari satu pengali eliminasi</h3></summary>

<p><strong>Catatan:</strong> L menyimpan kebalikan eliminasi. Karena itu, pengali pengurangan baris muncul dengan tanda berlawanan dalam matriks elementer pembaliknya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Membentuk A=LU dari satu eliminasi tanpa pertukaran baris dan memeriksanya dengan perkalian matriks.</p>

<h4>Poin bahasan</h4>
<p>• Jika EA=U, maka A=E⁻¹U.<br>• Untuk R₂ → R₂−mR₁, L memuat m pada posisi (2,1).<br>• Dalam LU tanpa penskalaan baris, L segitiga bawah dengan diagonal satu.<br>• Pivot tak nol memungkinkan eliminasi tanpa pertukaran pada langkah itu.</p>

<h4>Definisi &amp; notasi</h4>
<p>E=[1, 0; −m, 1] melaksanakan R₂ → R₂−mR₁; E⁻¹=[1, 0; m, 1]. Jika EA=U, maka A=LU dengan L=E⁻¹. [[a, b], [c, d]] menyatakan matriks 2×2.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk A ∈ ℝⁿˣⁿ yang dapat dieliminasi tanpa pertukaran: pilih pivot tak nol; hitung mᵢₖ=aᵢₖ/aₖₖ; lakukan Rᵢ → Rᵢ−mᵢₖRₖ hingga diperoleh U; simpan mᵢₖ pada Lᵢₖ, dengan diagonal L satu dan entri bawah lainnya mula-mula nol; periksa A=LU. Satu langkah memberi EA=U dan L=E⁻¹.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Faktorkan A=[[3, 2], [6, 7]].<br>Langkah 1: Pivot 3 memberi m₂₁=6/3=2.<br>Langkah 2: R₂ → R₂−2R₁ menghasilkan [0, 3], jadi U=[[3, 2], [0, 3]].<br>Langkah 3: E=[[1, 0], [−2, 1]], sehingga L=E⁻¹=[[1, 0], [2, 1]].<br>Langkah 4: LU=[[3, 2], [6, 7]]=A.<br>Hasil: A=LU. Verifikasi perkalian menghasilkan kembali A.<br>Latihan: Faktorkan [[4, 1], [8, 5]] tanpa pertukaran dan verifikasi.</p>

<h4>Batas Cakupan</h4>
<p>Contoh memerlukan satu penghilangan saja. Tidak setiap matriks mempunyai LU dalam urutan baris semula; pivot yang gagal dapat mengharuskan PA=LU.</p>

<h4>Keterkaitan</h4>
<p>Menggunakan matriks elementer Bab 8C dan menjadi dasar sistem bertingkat pada Bab 17C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.5.</p>

</details>

<details>
<summary><h3>B. Urutan invers jejak dan faktor bawah</h3></summary>

<p><strong>Catatan:</strong> Invers produk membalik urutan faktor. Pengali berikutnya dihitung dari matriks yang sudah berubah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menjelaskan hubungan urutan eliminasi dengan L dan menyusun L dari eliminasi bertahap tanpa pertukaran.</p>

<h4>Poin bahasan</h4>
<p>• Eₖ⋯E₂E₁A=U memberi A=E₁⁻¹E₂⁻¹⋯Eₖ⁻¹U.<br>• Invers membalik urutan faktor eliminasi.<br>• Pengali tiap langkah masuk ke posisi terkait di bawah diagonal L.<br>• Pengali kolom berikutnya dihitung setelah eliminasi sebelumnya.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika Eₖ⋯E₁A=U, maka L=(Eₖ⋯E₁)⁻¹=E₁⁻¹⋯Eₖ⁻¹ dan A=LU. Pengali mᵢₖ=aᵢₖ/aₖₖ dihitung dari matriks aktif saat itu.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan L=Iₙ. Pada kolom k, pastikan pivot aktif tak nol; hitung mᵢₖ dari entri aktif untuk i&gt;k; lakukan Rᵢ → Rᵢ−mᵢₖRₖ dan simpan mᵢₖ pada Lᵢₖ. Lanjutkan ke kolom berikutnya, lalu periksa A=LU. Dalam invers produk, balik urutan faktor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Faktorkan A=[[2, 0, 0], [6, 3, 0], [4, 5, 1]].<br>Langkah 1: Kolom pertama memberi m₂₁=6/2=3 dan m₃₁=4/2=2. Setelah eliminasi, matriks aktif [[2, 0, 0], [0, 3, 0], [0, 5, 1]].<br>Langkah 2: Pivot kedua 3 memberi m₃₂=5/3; eliminasi menghasilkan U=[[2, 0, 0], [0, 3, 0], [0, 0, 1]].<br>Langkah 3: L=[[1, 0, 0], [3, 1, 0], [2, 5/3, 1]].<br>Langkah 4: LU memiliki baris [2, 0, 0], [6, 3, 0], [4, 5, 1], jadi LU=A.<br>Hasil: A=LU. Verifikasi menunjukkan m₃₂=5/3 dihitung dari entri 5 setelah eliminasi kolom pertama.<br>Latihan: Faktorkan [[1, 0, 0], [2, 2, 0], [3, 1, 1]] tanpa pertukaran; tuliskan urutan pengalinya.</p>

<h4>Batas Cakupan</h4>
<p>Jika pertukaran dilakukan di tengah proses, baris L yang telah terbentuk juga perlu ditata sesuai permutasi; pengali dari jejak yang mengabaikan perubahan tidak dapat disalin begitu saja.</p>

<h4>Keterkaitan</h4>
<p>Menggunakan pembalikan invers Bab 9D dan mengantar ke bentuk dengan pertukaran pada Bab 17D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.5.</p>

</details>

<details>
<summary><h3>C. Menyelesaikan Ly=b lalu Ux=y</h3></summary>

<p><strong>Catatan:</strong> Vektor perantara y bukan solusi x. Pisahkan kedua tahap agar ruas kanan digunakan pada sistem yang tepat.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menggunakan faktor yang sama untuk satu atau beberapa ruas kanan dan memeriksa solusi melalui Ax.</p>

<h4>Poin bahasan</h4>
<p>• A=LU dan Ax=b memberi LUx=b.<br>• Selesaikan Ly=b dengan substitusi maju.<br>• Selesaikan Ux=y dengan substitusi balik.<br>• Untuk b baru, L dan U tetap berlaku selama A tidak berubah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A=LU dan b ∈ ℝⁿ, tentukan y dari Ly=b, lalu x dari Ux=y. Jika diagonal U tak nol, tahap kedua mempunyai solusi tunggal.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan A=LU. Selesaikan Ly=b dari atas ke bawah: untuk L unit bawah, yᵢ=bᵢ−Σⱼ&lt;ᵢ Lᵢⱼyⱼ. Lalu selesaikan Ux=y dari bawah ke atas: xᵢ=(yᵢ−Σⱼ&gt;ᵢ Uᵢⱼxⱼ)/Uᵢᵢ. Periksa Ax=b. Solusi tunggal memerlukan diagonal U tak nol.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1, 2], [3, 8]], L=[[1, 0], [3, 1]], U=[[1, 2], [0, 2]], b=[5; 13].<br>Langkah 1: LU=[[1, 2], [3, 8]]=A.<br>Langkah 2: Ly=b memberi y₁=5 dan 3y₁+y₂=13, jadi y₂=−2; y=[5; −2].<br>Langkah 3: Ux=y memberi 2x₂=−2, jadi x₂=−1; x₁+2(−1)=5, jadi x₁=7.<br>Hasil: x=[7; −1]. Verifikasi: Ax=[5; 13]=b.<br>Latihan: Untuk A=[[2, 1], [4, 5]], L=[[1, 0], [2, 1]], U=[[2, 1], [0, 3]], selesaikan Ax=[7; 17] dengan dua tahap.</p>

<h4>Batas Cakupan</h4>
<p>Substitusi maju dan balik berlaku untuk sistem segitiga. Fokusnya penggunaan kembali faktor, bukan sistem tak persegi atau solusi tak tunggal.</p>

<h4>Keterkaitan</h4>
<p>Banyak ruas kanan dapat diselesaikan dengan L dan U yang sama selama A tetap, sejalan dengan penggunaan kembali perhitungan pada Buku 07 Bab 13. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.5.</p>

</details>

<details>
<summary><h3>D. Pertukaran dan bentuk PA=LU</h3></summary>

<p><strong>Catatan:</strong> Jika baris A ditukar, b harus ditukar dengan cara yang sama. Mengabaikan permutasi b mengubah sistem.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyertakan matriks permutasi dalam faktorisasi dan menerapkannya secara konsisten pada ruas kanan.</p>

<h4>Poin bahasan</h4>
<p>• P mengurutkan ulang baris melalui PA.<br>• PA=LU mengharuskan Ly=Pb, bukan Ly=b.<br>• Matriks permutasi ortogonal: P⁻¹=Pᵀ.<br>• Setelah Ux=y, periksa solusi pada Ax=b semula.</p>

<h4>Definisi &amp; notasi</h4>
<p>PA=LU memberi A=P⁻¹LU. Dari Ax=b diperoleh LUx=Pb; tentukan Ly=Pb lalu Ux=y. Pada [A | b], pertukaran berlaku pada kedua bagian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan pertukaran dan P; eliminasi PA untuk memperoleh U dan catat pengali dalam L; pastikan PA=LU; hitung Pb; selesaikan Ly=Pb lalu Ux=y; verifikasi Ax=b. P diperoleh dengan menerapkan pertukaran pada Iₙ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Selesaikan Ax=b untuk A=[[0, 2], [3, 6]] dan b=[4; 9].<br>Langkah 1: Tukar baris: P=[[0, 1], [1, 0]], PA=[[3, 6], [0, 2]].<br>Langkah 2: L=I₂ dan U=[[3, 6], [0, 2]], sehingga PA=LU.<br>Langkah 3: Pb=[9; 4], jadi Ly=Pb memberi y=[9; 4].<br>Langkah 4: Ux=y memberi x₂=2 dan 3x₁+12=9, jadi x₁=−1.<br>Hasil: x=[−1; 2]. Verifikasi: Ax=[4; 9]=b.<br>Latihan: Untuk A=[[0, 3], [2, 5]] dan b=[6; 9], tukar baris pertama dan kedua, bentuk PA=LU, lalu selesaikan dengan Pb.</p>

<h4>Batas Cakupan</h4>
<p>Contoh hanya memerlukan satu pertukaran awal; tidak merinci algoritme PLU umum, pemilihan pivot numerik, atau aritmetika mesin.</p>

<h4>Keterkaitan</h4>
<p>Menggabungkan pertukaran baris Bab 8A, matriks permutasi Bab 8E, dan penempatan ruas kanan dalam sistem pada Buku 07. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.5.</p>

</details>

<details>
<summary><h3>E. Determinan dari faktor segitiga dan permutasi</h3></summary>

<p><strong>Catatan:</strong> Rumus determinan memakai sifat perkalian determinan. Jangan hilangkan tanda permutasi, sebab det(P) dapat −1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menghitung det(A) dari PA=LU dengan memperhitungkan L, diagonal U, dan tanda permutasi.</p>

<h4>Poin bahasan</h4>
<p>• det(P)=1 atau −1, sesuai paritas pertukaran.<br>• Determinan matriks segitiga adalah hasil kali diagonal.<br>• Jika L unit bawah, det(L)=1.<br>• det(A)=det(P)det(L)det(U); det(P⁻¹)=det(P).</p>

<h4>Definisi &amp; notasi</h4>
<p>Dari PA=LU, det(A)=det(P)⁻¹det(L)det(U). Karena det(P)⁻¹=det(P) ∈ {−1, 1} dan det(U)=∏ᵢuᵢᵢ, jika L unit bawah maka det(A)=det(P)∏ᵢuᵢᵢ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk PA=LU, tentukan det(P) dari paritas pertukaran, det(L) dan det(U) dari diagonalnya, lalu gunakan det(A)=det(P)⁻¹det(L)det(U). Jika L unit bawah, sederhanakan menjadi det(A)=det(P)∏ᵢuᵢᵢ; periksa tandanya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung determinan A=[[0, 4], [5, 1]] dengan pertukaran.<br>Langkah 1: Tukar baris: P=[[0, 1], [1, 0]], PA=[[5, 1], [0, 4]].<br>Langkah 2: L=I₂ dan U=[[5, 1], [0, 4]], jadi PA=LU.<br>Langkah 3: Satu pertukaran memberi det(P)=−1; det(L)=1 dan det(U)=5·4=20.<br>Langkah 4: det(A)=det(P)⁻¹·20=−20.<br>Hasil: det(A)=−20. Verifikasi langsung: 0·1−4·5=−20.<br>Latihan: Untuk [[2, 7], [3, 1]], tukar baris pertama dan kedua, bentuk PA=LU, lalu hitung determinannya.</p>

<h4>Batas Cakupan</h4>
<p>Rumus det(A)=det(P)∏ᵢuᵢᵢ mensyaratkan L unit bawah; jika tidak, sertakan det(L). Jumlah pertukaran genap memberi det(P)=1, ganjil memberi −1.</p>

<h4>Keterkaitan</h4>
<p>Memakai sifat determinan Bab 13D dan determinan matriks segitiga Bab 15C; hasil dapat dibandingkan dengan perhitungan langsung pada Bab 13E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.5.</p>

</details>

</details>
<details><summary><h2>Bab 18: Invers blok dan komplemen Schur</h2></summary>
<p><strong>Catatan:</strong> Pengayaan blok dengan syarat invertibilitas pada setiap langkah pembagian.</p>
<details><summary><h3>A. Invers dan determinan blok diagonal</h3></summary>
<p><strong>Catatan:</strong> Syarat invers dan determinan dibedakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyelesaikan blok independen, menentukan invers bila ada, dan menghitung determinan dengan syarat yang tepat.</p>
<h4>Poin bahasan</h4><p>1. Untuk A ∈ ℝⁿˣⁿ dan D ∈ ℝᵐˣᵐ, diag(A,D) berukuran (n+m) × (n+m).<br>2. diag(A,D) invertibel jika dan hanya jika A dan D invertibel; inversnya membalik tiap blok.<br>3. det(diag(A,D)) = det(A)det(D), tanpa syarat invertibilitas.<br>4. Sistem diag(A,D)[x;y]=[f;g] terpisah menjadi Ax=f dan Dy=g.</p>
<h4>Definisi &amp; notasi</h4><p>diag(A,D)=[[A,0],[0,D]]. Jika A,D invertibel, diag(A,D)⁻¹=diag(A⁻¹,D⁻¹). Untuk semua A,D persegi, det(diag(A,D))=det(A)det(D). Blok dapat berupa matriks, bukan hanya skalar.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk invers, pastikan A,D persegi dan det(A),det(D) ≠ 0; hitung invers tiap blok lalu letakkan pada diagonal, dengan blok luar diagonal tetap nol. Untuk determinan, kalikan det(A) dan det(D), termasuk jika salah satunya nol.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tentukan invers dan determinan M=diag(A,D), A=[[2,0],[0,1]], D=[[1,0],[0,3]].<br>Langkah 1: det(A)=2×1=2 ≠ 0 dan det(D)=1×3=3 ≠ 0.<br>Langkah 2: A⁻¹=[[1/2,0],[0,1]], D⁻¹=[[1,0],[0,1/3]].<br>Langkah 3: M⁻¹=diag(A⁻¹,D⁻¹)=[[1/2,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1/3]].<br>Langkah 4: det(M)=2×3=6.<br>Verifikasi: tiap blok dikali inversnya menghasilkan identitas; hasil kali entri diagonal M juga 6.<br>Latihan: Untuk N=diag([[4,0],[0,2]],[[1,0],[0,5]]), tentukan N⁻¹, det(N), dan syarat keberadaan invers.</p>
<h4>Batas Cakupan</h4><p>Rumus determinan berlaku jika blok singular, tetapi rumus invers tidak. A,D harus persegi. Hasil ini bukan rumus invers untuk matriks blok umum.</p>
<h4>Keterkaitan</h4><p>Memperluas struktur blok Bab 7C dan identitas produk Bab 15C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>
</details>
<details><summary><h3>B. Eliminasi blok dan definisi Schur</h3></summary>
<p><strong>Catatan:</strong> Rumus diturunkan dari persamaan; ukuran dan urutan faktor dapat diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menurunkan S=D−CA⁻¹B, memeriksa ukuran hasil kali, dan mengenali syarat eliminasi.</p>
<h4>Poin bahasan</h4><p>1. Untuk A ∈ ℝⁿˣⁿ invertibel, B ∈ ℝⁿˣᵐ, C ∈ ℝᵐˣⁿ, D ∈ ℝᵐˣᵐ, S=D−CA⁻¹B berukuran m × m.<br>2. Ax+By=f memberi x=A⁻¹(f−By); urutan faktor tidak boleh ditukar.<br>3. Substitusi ke Cx+Dy=g menghasilkan Sy=g−CA⁻¹f; S disebut komplemen Schur D terhadap A.<br>4. A harus invertibel untuk eliminasi ini; D tidak harus invertibel. S harus invertibel agar y tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk Ax+By=f dan Cx+Dy=g, dengan ukuran sesuai dan A invertibel, S=D−CA⁻¹B serta Sy=g−CA⁻¹f. f,x ∈ ℝⁿ; g,y ∈ ℝᵐ. CA⁻¹B berukuran m × m.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran dan det(A) ≠ 0; hitung r=g−CA⁻¹f dan S=D−CA⁻¹B. Selesaikan Sy=r; jika S invertibel, y=S⁻¹r. Pulihkan x=A⁻¹(f−By). Jika S singular, jangan gunakan S⁻¹; uji konsistensi dengan metode lain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selesaikan 2x+3y=7 dan x+5y=10.<br>Langkah 1: A=[2], B=[3], C=[1], D=[5], f=[7], g=[10], A⁻¹=[1/2].<br>Langkah 2: S=[5]−[1][1/2][3]=[7/2].<br>Langkah 3: r=[10]−[1][1/2][7]=[13/2].<br>Langkah 4: (7/2)y=13/2, jadi y=13/7.<br>Langkah 5: x=(1/2)(7−3×13/7)=(1/2)(10/7)=5/7.<br>Verifikasi: 2(5/7)+3(13/7)=7 dan 5/7+5(13/7)=10.<br>Latihan: Untuk 3x+2y=8 dan 4x+7y=18, hitung S terhadap A=[3] dan selesaikan.</p>
<h4>Batas Cakupan</h4><p>A harus invertibel untuk definisi ini; D tidak. Jika A singular, eliminasi memakai A⁻¹ tidak berlaku, tetapi sistem asal mungkin tetap memiliki solusi. S singular berarti sistem tereduksi bisa tak konsisten atau memiliki banyak solusi.</p>
<h4>Keterkaitan</h4><p>Menggunakan Bab 7B dan persamaan pengali kiri Bab 11A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>
</details>
<details><summary><h3>C. Invers blok segitiga</h3></summary>
<p><strong>Catatan:</strong> Tanda dan urutan blok silang diturunkan dari persamaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun invers blok segitiga atas dan mengujinya lewat perkalian.</p>
<h4>Poin bahasan</h4><p>1. Untuk A ∈ ℝⁿˣⁿ, D ∈ ℝᵐˣᵐ invertibel, B ∈ ℝⁿˣᵐ, T=[[A,B],[0,D]] persegi.<br>2. Blok diagonal inversnya A⁻¹,D⁻¹; blok kanan atas −A⁻¹BD⁻¹.<br>3. Urutan faktor tidak boleh ditukar.<br>4. T invertibel jika dan hanya jika A,D invertibel; det(T)=det(A)det(D).</p>
<h4>Definisi &amp; notasi</h4><p>[[A,B],[0,D]]⁻¹=[[A⁻¹,−A⁻¹BD⁻¹],[0,D⁻¹]]. Blok 0 berukuran m × n; blok silang invers berukuran n × m.</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan A,D persegi dan determinannya tak nol. Ambil calon invers [[A⁻¹,X],[0,D⁻¹]]. Dari blok kanan atas TT⁻¹, AX+BD⁻¹=0, sehingga X=−A⁻¹BD⁻¹. Substitusi dan verifikasi TT⁻¹=T⁻¹T=I.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Tentukan invers T=[[2,3],[0,4]].<br>Langkah 1: A⁻¹=[1/2], D⁻¹=[1/4].<br>Langkah 2: Blok kanan atas =−(1/2)(3)(1/4)=−3/8.<br>Langkah 3: T⁻¹=[[1/2,−3/8],[0,1/4]].<br>Langkah 4: TT⁻¹=[[1,2(−3/8)+3(1/4)],[0,1]]=[[1,0],[0,1]].<br>Verifikasi tambahan: entri kanan atas T⁻¹T ialah (1/2)(3)+(−3/8)(4)=0; diagonalnya 1.<br>Latihan: Tentukan invers [[5,2],[0,3]] dan verifikasi perkalian dari kiri.</p>
<h4>Batas Cakupan</h4><p>A,D boleh berbeda ukuran persegi jika B sesuai. Keduanya harus invertibel; jika salah satunya singular, T singular.</p>
<h4>Keterkaitan</h4><p>Menerapkan Bab 7D dan menjadi kasus C=0 dalam faktorisasi Bab 18D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>
</details>
<details><summary><h3>D. Determinan blok melalui faktorisasi Schur</h3></summary>
<p><strong>Catatan:</strong> Faktorisasi membuktikan rumus sekaligus memperlihatkan syaratnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan det(M)=det(A)det(S) jika A invertibel dan membedakannya dari syarat invers.</p>
<h4>Poin bahasan</h4><p>1. Untuk M=[[A,B],[C,D]], A ∈ ℝⁿˣⁿ invertibel, S=D−CA⁻¹B seukuran D.<br>2. M difaktorkan memakai dua matriks blok segitiga dan diag(A,S).<br>3. Faktor segitiga berblok diagonal identitas berdeterminan 1; maka det(M)=det(A)det(S).<br>4. Rumus berlaku meski S singular; M invertibel tepat bila S juga invertibel.</p>
<h4>Definisi &amp; notasi</h4><p>Faktorisasi: M=[[I,0],[CA⁻¹,I]] diag(A,S) [[I,A⁻¹B],[0,I]]. Identitas berukuran sesuai; jadi det(M)=det(A)det(S).</p>
<h4>Rumus &amp; prosedur</h4><p>Pastikan A invertibel, lalu hitung S=D−CA⁻¹B. Perkalian faktor kiri dan tengah memberi [[A,0],[C,S]]; dikalikan faktor kanan menghasilkan [[A,B],[C,CA⁻¹B+S]]=[[A,B],[C,D]]. Gunakan perkalian determinan; periksa det(S) ≠ 0 hanya jika hendak menyimpulkan M invertibel.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Hitung det(M), M=[[3,2],[1,4]], memakai A=[3].<br>Langkah 1: A⁻¹=[1/3], S=[4]−[1][1/3][2]=[10/3].<br>Langkah 2: det(A)=3 dan det(S)=10/3.<br>Langkah 3: det(M)=3×10/3=10.<br>Verifikasi: determinan langsung 3×4−2×1=10.<br>Latihan: Untuk N=[[4,3],[2,5]], hitung komplemen Schur terhadap A=[4] dan det(N).</p>
<h4>Batas Cakupan</h4><p>S boleh singular. Jangan menulis det(AD−BC) tanpa syarat komutatif atau menukar urutan faktor. Jika A singular, faktorisasi ini tidak berlaku, meski metode lain dapat menghitung det(M).</p>
<h4>Keterkaitan</h4><p>Menjawab contoh tandingan Bab 7E dan memakai multiplicativity Bab 15C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>
</details>
<details><summary><h3>E. Menyelesaikan sistem blok dengan syarat tambahan</h3></summary>
<p><strong>Catatan:</strong> Menyelesaikan sistem memerlukan syarat tambahan dibanding menghitung determinan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan x,y saat A dan S invertibel, lalu memverifikasi kedua persamaan.</p>
<h4>Poin bahasan</h4><p>1. Eliminasi x memberi Sy=g−CA⁻¹f.<br>2. Jika S=D−CA⁻¹B invertibel, y=S⁻¹(g−CA⁻¹f).<br>3. Pulihkan x=A⁻¹(f−By); A dan S invertibel menjamin solusi tunggal untuk setiap f,g.<br>4. Jika S singular, jangan gunakan S⁻¹; uji konsistensi persamaan tereduksi.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk M=[[A,B],[C,D]], jika A dan S=D−CA⁻¹B invertibel, M[x;y]=[f;g] memiliki solusi tunggal: y=S⁻¹(g−CA⁻¹f), x=A⁻¹(f−By). f,x berukuran n; g,y berukuran m.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa ukuran dan det(A) ≠ 0; hitung S dan pastikan det(S) ≠ 0 sebelum memakai S⁻¹. Hitung r=g−CA⁻¹f, selesaikan Sy=r, lalu x=A⁻¹(f−By). Verifikasi Ax+By=f dan Cx+Dy=g. Jika S singular, uji konsistensi tanpa membagi dengan S.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Selesaikan 2x+y=5 dan 3x+5y=13.<br>Langkah 1: A=[2], B=[1], C=[3], D=[5], f=[5], g=[13], A⁻¹=[1/2].<br>Langkah 2: S=[5]−[3][1/2][1]=[7/2], invertibel.<br>Langkah 3: r=[13]−[3][1/2][5]=[11/2].<br>Langkah 4: (7/2)y=11/2, jadi y=11/7.<br>Langkah 5: x=(1/2)(5−11/7)=(1/2)(24/7)=12/7.<br>Verifikasi: 2(12/7)+11/7=5 dan 3(12/7)+5(11/7)=13.<br>Latihan: Selesaikan 3x+2y=11 dan 2x+5y=16 dengan komplemen Schur terhadap A=[3], lalu verifikasi.</p>
<h4>Batas Cakupan</h4><p>Jika A invertibel dan S singular, M singular; sistem bisa tak konsisten atau memiliki tak hingga solusi. Jika A,S invertibel, solusi tunggal untuk setiap ruas kanan sesuai ukuran. Ukuran dan urutan perkalian tetap harus diperiksa.</p>
<h4>Keterkaitan</h4><p>Menggabungkan Bab 18B–D dan kriteria solusi unik Bab 11E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.4.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Matriks berparameter dan kasus singular</h2></summary>

<p><strong>Catatan:</strong> Determinan menemukan nilai parameter singular, tetapi det(A)=0 tidak menentukan konsistensi. Periksa sistem asal atau matriks diperbesar.</p>

<details>
<summary><h3>A. Domain invers dari polinomial determinan</h3></summary>
<p><strong>Catatan:</strong> Tentukan domain sebelum membagi dengan polinomial parameter; nilai yang membuatnya nol dianalisis terpisah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menentukan parameter yang membuat matriks persegi invertibel dari determinannya.</p>
<h4>Poin bahasan</h4>
<p>A(t) invertibel tepat saat det(A(t)) ≠ 0; akar determinan adalah nilai kritis. Nilai acuan hanya memeriksa hitungan.</p>
<h4>Definisi &amp; notasi</h4>
<p>A(t)=[[t,1],[1,t]], t ∈ ℝ, memiliki det(A(t))=t²−1=(t−1)(t+1). Invertibel jika t ≠ ±1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan matriks persegi, hitung dan faktorkan determinan, lalu keluarkan akarnya dari domain invers. Catat kasus singular; matriks tak persegi tidak memiliki invers dua sisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan domain invers dan invers A(2), untuk A(t)=[[t,1],[1,t]].<br>1. det(A(t))=t²−1=(t−1)(t+1), sehingga t ≠ ±1.<br>2. A(2)=[[2,1],[1,2]], det(A(2))=3.<br>3. A(2)⁻¹=(1/3)[[2,−1],[−1,2]].<br>4. Verifikasi: A(2)A(2)⁻¹=(1/3)[[3,0],[0,3]]=I₂.<br>Latihan: Tentukan domain invers B(t)=[[t,2],[2,t]], lalu hitung dan verifikasi B(3)⁻¹.</p>
<h4>Batas Cakupan</h4>
<p>Parameter dianggap koefisien tetap; fokus pada domain invers, bukan polinomial karakteristik atau perilaku dekat nilai kritis.</p>
<h4>Keterkaitan</h4>
<p>Memakai determinan dan pembagian kasus; nilai kritis menjadi masukan analisis sistem. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.3, §3.2.</p>
</details>

<details>
<summary><h3>B. Rumus invers dengan pengecualian eksplisit</h3></summary>
<p><strong>Catatan:</strong> Identitas perkalian simbolik membuktikan rumus pada domainnya; substitusi satu nilai hanya pemeriksaan tambahan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyusun rumus invers berparameter, domainnya, dan verifikasi perkalian.</p>
<h4>Poin bahasan</h4>
<p>Invers 2 × 2 ialah adjugat dibagi determinan jika determinan tak nol; pada kasus singular, pembagian tak terdefinisi. Untuk keluarga ini, t ≠ ±1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A(t)=[[t,1],[1,t]], adjugatnya [[t,−1],[−1,t]], sehingga A(t)⁻¹=(1/(t²−1))[[t,−1],[−1,t]], hanya untuk t ∈ ℝ, t ≠ ±1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung determinan dan adjugat; pastikan hasil kali matriks dengan pembilang adalah det(A(t))I. Bagi hanya jika determinan tak nol dan nyatakan pengecualian. Identitas berlaku dari kedua arah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan dan verifikasi A(3)⁻¹.<br>1. det(A(t))=t²−1; domain rumus t ≠ ±1.<br>2. A(t)[[t,−1],[−1,t]]=[[t²−1,0],[0,t²−1]]=(t²−1)I₂.<br>3. det(A(3))=8, maka A(3)⁻¹=(1/8)[[3,−1],[−1,3]].<br>4. A(3)A(3)⁻¹=(1/8)[[8,0],[0,8]]=I₂; urutan sebaliknya memberi hasil sama.<br>Latihan: Turunkan rumus invers C(t)=[[t,2],[2,t]], nyatakan pengecualian, lalu verifikasi pada t=4.</p>
<h4>Batas Cakupan</h4>
<p>Jangan mengabaikan penyebut nol tanpa menganalisis matriks asal; rumus invers berlaku hanya saat determinan tak nol.</p>
<h4>Keterkaitan</h4>
<p>Memakai identitas adjugat dan domain determinan; pada nilai kritis, reduksi sistem. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.3, §3.2.</p>
</details>

<details>
<summary><h3>C. Sistem pada dua parameter kritis</h3></summary>
<p><strong>Catatan:</strong> Pada nilai singular, periksa ruas kanan: matriks sama dapat menghasilkan sistem konsisten atau tidak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengklasifikasi Ax=b pada nilai singular dengan matriks diperbesar.</p>
<h4>Poin bahasan</h4>
<p>Nilai kritis A(t)=[[t,1],[1,t]] ialah ±1. Saat t=1, kedua ruas kanan harus sama; saat t=−1, harus berlawanan. Sistem konsisten dengan variabel bebas punya tak hingga solusi; baris [0,0] dengan ruas kanan tak nol berarti tak konsisten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil x=[x,y]ᵀ, b=[1,1]ᵀ, dan [A(t) | b] sebagai matriks diperbesar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan nilai kritis dan reduksi [A(t) | b] tanpa membagi pivot nol. Baris [0,0 | c] dengan c ≠ 0 berarti tak ada solusi; jika konsisten dan ada variabel bebas, tulis solusi umum dan verifikasi. det(A)=0 saja tak cukup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Klasifikasikan A(t)[x,y]ᵀ=[1,1]ᵀ pada t=±1.<br>1. t=1: [A(1)|b]=[[1,1,1],[1,1,1]]. R₂←R₂−R₁ memberi [[1,1,1],[0,0,0]].<br>2. x+y=1; ambil y=s, maka (x,y)=(1−s,s), s ∈ ℝ. Verifikasi: (1−s)+s=1 pada kedua baris.<br>3. t=−1: [A(−1)|b]=[[-1,1,1],[1,−1,1]]. R₂←R₂+R₁ memberi [[−1,1,1],[0,0,2]].<br>4. Baris kedua menyatakan 0=2, jadi tak ada solusi.<br>Latihan: Untuk D(t)=[[t,1],[1,t]] dan ruas kanan [2,2]ᵀ, klasifikasikan sistem pada t=1 dan t=−1.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan hanya untuk b yang dinyatakan; ruas kanan lain perlu diuji tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan singularitas dengan konsistensi, rank, variabel bebas, dan batas aturan Cramer. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.3, §3.2.</p>
</details>

<details>
<summary><h3>D. Pengaruh ruas kanan pada parameter yang sama</h3></summary>
<p><strong>Catatan:</strong> Nyatakan apakah koefisien atau ruas kanan berubah. Konsistensi bergantung pada hubungan b dengan ruang kolom A, bukan determinan saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan ruas kanan untuk matriks singular yang sama dan menjelaskan perbedaan konsistensi.</p>
<h4>Poin bahasan</h4>
<p>Sistem konsisten tepat bila b merupakan kombinasi kolom A. Reduksi [A | b] menguji syarat itu; solusi umum ialah solusi partikular ditambah solusi homogen.</p>
<h4>Definisi &amp; notasi</h4>
<p>M=[[1,2],[2,4]] singular karena baris kedua dua kali baris pertama. Bandingkan b₁=[3,6]ᵀ dan b₂=[3,5]ᵀ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk dan reduksi matriks diperbesar untuk tiap ruas kanan. Baris koefisien nol dengan ruas kanan tak nol menandakan tak konsisten. Jika konsisten, cari solusi umum dan verifikasi; det(M)=0 hanya menyatakan singularitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan Mz=b₁ dan Mz=b₂, z=[x,y]ᵀ.<br>1. b₁: [[1,2,3],[2,4,6]] → (R₂←R₂−2R₁) [[1,2,3],[0,0,0]].<br>2. x+2y=3; y=s memberi (x,y)=(3−2s,s), s ∈ ℝ. Verifikasi: baris pertama bernilai 3 dan baris kedua 6.<br>3. b₂: [[1,2,3],[2,4,5]] → (R₂←R₂−2R₁) [[1,2,3],[0,0,−1]].<br>4. Baris kedua menyatakan 0=−1, jadi tak ada solusi.<br>Latihan: Untuk N=[[2,1],[4,2]], uji ruas kanan [5,10]ᵀ dan [5,9]ᵀ; nyatakan solusi untuk sistem yang konsisten.</p>
<h4>Batas Cakupan</h4>
<p>det(M) bergantung pada koefisien saja; konsistensi tiap ruas kanan diuji tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Memakai reduksi matriks diperbesar dan ruang kolom untuk menguji ruas kanan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.3, §3.2.</p>
</details>

<details>
<summary><h3>E. Parameter dalam struktur segitiga</h3></summary>
<p><strong>Catatan:</strong> Struktur segitiga memudahkan determinan, tetapi pivot diagonal nol harus dianalisis tanpa pembagian prematur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menemukan nilai kritis dan menghitung invers matriks segitiga pada domain yang sah.</p>
<h4>Poin bahasan</h4>
<p>Determinan matriks segitiga adalah hasil kali diagonal. Untuk U(t)=[[t,1],[0,t−2]], det=t(t−2), sehingga nilai kritis 0 dan 2.</p>
<h4>Definisi &amp; notasi</h4>
<p>U(t)=[[t,1],[0,t−2]], t ∈ ℝ, invertibel tepat saat t ≠ 0 dan t ≠ 2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalikan entri diagonal, cari akar dan nyatakan domain invers, lalu hitung serta verifikasi. Pada nilai kritis, jangan membagi diagonal nol; analisis sistem asal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung dan verifikasi U(3)⁻¹.<br>1. det(U(t))=t(t−2), jadi t ≠ 0,2.<br>2. U(3)=[[3,1],[0,1]], det=3.<br>3. U(3)⁻¹=(1/3)[[1,−1],[0,3]]=[[1/3,−1/3],[0,1]].<br>4. U(3)U(3)⁻¹=[[1,0],[0,1]]=I₂; perkalian sebaliknya juga I₂.<br>Latihan: Untuk V(t)=[[t−1,3],[0,t+2]], tentukan nilai kritis, domain invers, dan V(2)⁻¹; verifikasi.</p>
<h4>Batas Cakupan</h4>
<p>Diagonal nol membuat matriks segitiga tidak invertibel; pastikan domain sebelum membagi pivot.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan determinan segitiga, rumus invers, dan pemeriksaan domain. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.3, §3.2.</p>
</details>

<details>
<summary><h3>F. Determinan kecil tidak cukup mengukur kepekaan</h3></summary>
<p><strong>Catatan:</strong> Determinan dipengaruhi skala; nilai kecil saja tidak membuktikan sistem sensitif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan invertibilitas dari kepekaan dan menunjukkan keterbatasan besar determinan.</p>
<h4>Poin bahasan</h4>
<p>Untuk matriks n × n, det(εA)=εⁿdet(A). Skala seragam dapat mengecilkan determinan tanpa mengubah bentuk dasar hubungan; det satu pun tak menjamin skala seimbang. Kepekaan memerlukan ukuran seperti norma dan bilangan kondisi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk ε ≠ 0, det(εI₂)=ε² dan (εI₂)⁻¹=(1/ε)I₂. P=diag(ε,1/ε) memiliki det(P)=1 dan P⁻¹=diag(1/ε,ε).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan determinan dan invers pada skala berbeda. Bedakan perubahan satuan dari perubahan relatif data; determinan bukan ukuran kepekaan universal. Penilaian numerik memerlukan norma, skala data, dan ukuran kondisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan E dan F untuk ε=1/1000.<br>1. E=(1/1000)I₂; det(E)=1/1000000 dan E⁻¹=diag(1000,1000).<br>2. F=diag(1/1000,1000); det(F)=1 dan F⁻¹=diag(1000,1/1000).<br>3. Determinan E kecil dan F satu, tetapi invers keduanya menunjukkan faktor skala besar setidaknya pada satu arah. Jadi det saja tidak merangkum seluruh skala pengaruh.<br>Latihan: Untuk G=diag(1/100,100) dan H=(1/100)I₂, hitung determinan dan invers, lalu jelaskan keterbatasan perbandingan determinan.</p>
<h4>Batas Cakupan</h4>
<p>Tidak menetapkan ambang kepekaan atau menggantikan analisis galat, norma, dan bilangan kondisi. Kesimpulannya hanya bahwa determinan bukan ukuran universal.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan pembedaan invertibilitas dan perilaku solusi, serta membatasi tafsir numerik rumus invers. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5, §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.3, §3.2.</p>
</details>

</details>
<details>
<summary><h2>Bab 20: Tugas integratif dan pemilihan metode</h2></summary>

<p><strong>Catatan:</strong> Bab ini memadukan perkalian, invers, determinan, faktorisasi, dan penyelesaian sistem. Periksa ukuran serta syarat metode, lalu verifikasi hasil pada persamaan asal.</p>

<p><strong>Brief:</strong> Enam tugas berikut mengintegrasikan metode dan pemeriksaan hasil.</p>

<details>
<summary><h3>A. Rangkaian dua tahap dengan data persegi panjang</h3></summary>

<p><strong>Catatan:</strong> Urutan tahap penting karena perkalian matriks umumnya tidak komutatif.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menentukan hasil dua tahap, menerapkannya pada masukan, dan menghubungkannya dengan perkalian langsung.</p>

<h4>Poin bahasan</h4>
<p>Untuk R ∈ ℝ²ˣ³ dan Q ∈ ℝ³ˣ², RQ berukuran 2×2, sedangkan QR berukuran 3×3. Jika x ∈ ℝ², Qx ∈ ℝ³ dan R(Qx) ∈ ℝ². Asosiativitas memberi (RQ)x=R(Qx), bukan RQ=QR. Verifikasi dengan kedua cara.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan R=[[1, 0, 2], [0, 1, 1]], Q=[[1, 2], [0, 1], [1, 0]], dan x ∈ ℝ². Q adalah tahap pertama, R tahap kedua.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan kolom R cocok dengan baris Q; hitung RQ melalui hasil kali baris-kolom, lalu bandingkan (RQ)x dengan R(Qx). Jangan mengubah urutan faktor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk x=[2; 1], RQ=[[3, 2], [1, 1]], sehingga (RQ)x=[8; 3]. Secara bertahap, Qx=[4; 1; 2], lalu R(Qx)=[8; 3]. Verifikasi: kedua hasil sama dan ukurannya cocok.<br>Latihan: Dengan R=[[2, 1, 0], [1, 0, 1]], Q=[[1, 0], [2, 1], [0, 1]] dan x=[1; 3], hitung RQ dan verifikasi (RQ)x=R(Qx).</p>

<h4>Batas Cakupan</h4>
<p>Interpretasi terbatas pada transformasi atau agregasi linear, bukan data empiris atau hubungan sebab-akibat.</p>

<h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 3A–E dan audit lokal Bab 3F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5–§2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.5.</p>
</details>

<details>
<summary><h3>B. Beberapa target dengan satu invers yang disimpan</h3></summary>

<p><strong>Catatan:</strong> Periksa setiap kolom agar kesalahan pada satu target tidak tertutupi. Invers yang sama berlaku bagi semua kolom ruas kanan.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyelesaikan AX=B untuk beberapa ruas kanan dan memeriksa seluruh kolom.</p>

<h4>Poin bahasan</h4>
<p>Untuk A ∈ ℝⁿˣⁿ dan B ∈ ℝⁿˣᵐ, X berukuran n×m. A⁻¹ ada jika dan hanya jika det(A) ≠ 0. Jika ada, X=A⁻¹B adalah solusi tunggal; verifikasi AX−B=0 pada semua kolom.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan A=[[3, 1], [2, 1]] dan B=[[4, 1, 0], [3, 0, 1]]. Kolom B adalah tiga ruas kanan.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa ukuran dan det(A). Jika determinan tak nol, hitung A⁻¹ sekali, tetapkan X=A⁻¹B, lalu verifikasi AX=B. Jika determinan nol, jangan gunakan rumus invers. Untuk komputasi produksi, faktorisasi atau eliminasi biasanya lebih sesuai daripada membentuk invers.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: det(A)=3·1−2·1=1, sehingga A⁻¹=[[1, −1], [−2, 3]]. Maka X=A⁻¹B=[[1, 1, −1], [1, −2, 3]]. Verifikasi: AX=[[4, 1, 0], [3, 0, 1]]=B; solusi tunggal.<br>Latihan: Selesaikan AX=B untuk A=[[2, 1], [1, 1]], B=[[3, 1], [2, 0]], lalu verifikasi kedua kolom.</p>

<h4>Batas Cakupan</h4>
<p>Invers di sini merupakan alat aljabar untuk sistem kecil.</p>

<h4>Keterkaitan</h4>
<p>Memakai Bab 10A, Bab 11A dan sudut pandang kolom Bab 3C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5–§2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.5.</p>
</details>

<details>
<summary><h3>C. Audit hasil invers dan determinan yang saling terkait</h3></summary>

<p><strong>Catatan:</strong> Determinan menguji syarat perlu bagi calon invers, tetapi tidak menggantikan pemeriksaan produk.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menolak calon invers yang salah dan membedakan syarat perlu dari syarat cukup.</p>

<h4>Poin bahasan</h4>
<p>Jika B=A⁻¹, maka AB=I dan det(B)=1/det(A). Kesamaan determinan hanya syarat perlu; untuk matriks persegi, AB=I memastikan B=A⁻¹.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ ℝⁿˣⁿ dengan det(A) ≠ 0, calon B ∈ ℝⁿˣⁿ harus memenuhi AB=I. Identitas determinan mengikuti det(AB)=det(A)det(B).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika det(A)=0, A tidak invertibel. Jika tidak, bandingkan det(B) dengan 1/det(A); bila cocok, tetap hitung AB dan terima B hanya jika AB=I.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2, 1], [1, 1]], B=I₂. det(A)=1 dan det(B)=1, sehingga uji determinan cocok. Namun AB=A≠I₂, jadi B bukan invers. Memang A⁻¹=[[1, −1], [−1, 2]]. Verifikasi produk menggugurkan calon tersebut.<br>Latihan: Untuk A=[[3, 1], [1, 1]] dan B=[[1, −1], [−1, 3]], hitung determinan keduanya dan AB, lalu tentukan apakah B=A⁻¹.</p>

<h4>Batas Cakupan</h4>
<p>Kesamaan satu besaran invarian tidak membuktikan kesamaan matriks; kesimpulan bergantung pada ukuran persegi dan pemeriksaan produk.</p>

<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 9A, Bab 15D, dan sikap audit Bab 3F. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5–§2.6; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.5.</p>
</details>

<details>
<summary><h3>D. Model masukan internal tanpa deret tak hingga</h3></summary>

<p><strong>Catatan:</strong> Uji keluaran pada persamaan asal. Penyelesaian eksak ini tidak mengasumsikan konvergensi deret.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Mengubah x=Cx+d menjadi sistem linear dan menyelesaikannya melalui I−C jika invertibel.</p>

<h4>Poin bahasan</h4>
<p>(I−C)x=d. Solusi tunggal ada jika dan hanya jika I−C invertibel. Jika singular, gunakan eliminasi untuk menguji konsistensi dan jumlah solusi; substitusi memeriksa hasil, bukan kesesuaian empiris model.</p>

<h4>Definisi &amp; notasi</h4>
<p>x ∈ ℝⁿ adalah besaran total, C ∈ ℝⁿˣⁿ kontribusi internal, dan d ∈ ℝⁿ masukan luar.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bentuk I−C, uji invertibilitas, lalu selesaikan (I−C)x=d. Jika singular, jangan gunakan invers; tentukan konsistensi dan solusi homogen.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: C=[[1/2, 0], [0, 1/3]], d=[2; 2]. I−C=[[1/2, 0], [0, 2/3]] dan det(I−C)=1/3≠0. Persamaan memberi x₁=4, x₂=3. Verifikasi: Cx=[2; 1], sehingga Cx+d=[4; 3]=x.<br>Latihan: Selesaikan untuk C=[[1/4, 0], [0, 1/2]] dan d=[3; 4], lalu periksa persamaan awal.</p>

<h4>Batas Cakupan</h4>
<p>Contoh tidak menyatakan setiap C nonnegatif menghasilkan invers nonnegatif atau proses berulang selalu konvergen.</p>

<h4>Keterkaitan</h4>
<p>Memakai Bab 11E dan membedakan invers eksak dari deret terbatas Bab 10E. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.1; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2–§3.3.</p>
</details>

<details>
<summary><h3>E. Sistem terpartisi dengan pemeriksaan Schur</h3></summary>

<p><strong>Catatan:</strong> Pastikan ukuran blok cocok dan A invertibel sebelum memakai komplemen Schur.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Menyelesaikan sistem tiga variabel melalui blok, memulihkan variabel, dan memeriksa determinan serta persamaan asal.</p>

<h4>Poin bahasan</h4>
<p>Untuk M=[[A, u], [vᵀ, D]], komplemen Schur S=D−vᵀA⁻¹u berlaku jika A invertibel. Jika S≠0, det(M)=det(A)S. Untuk ruas kanan [f; g], Sy=g−vᵀA⁻¹f, lalu x=A⁻¹(f−uy).</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan M=[[2, 0, 1], [0, 2, 1], [1, 1, 2]], b=[3; 3; 4]. A=2I₂, u=v=[1; 1], D=2, f=[3; 3], g=4; z=[x; y].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uji A invertibel, hitung S dan pastikan S≠0; selesaikan y, pulihkan x, lalu periksa det(M) dan M[x; y]=[f; g]. Jika A singular, rumus ini tidak berlaku dalam bentuk tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A⁻¹=(1/2)I₂ dan det(A)=4. A⁻¹u=[1/2; 1/2], jadi S=2−1=1. A⁻¹f=[3/2; 3/2], maka y=(4−3)/1=1. Selanjutnya x=A⁻¹(f−uy)=[1; 1], sehingga z=[1; 1; 1]. Verifikasi: Mz=[3; 3; 4]=b dan det(M)=4·1=4.<br>Latihan: Selesaikan dengan partisi Schur untuk M=[[3, 0, 1], [0, 3, 1], [1, 1, 2]] dan b=[4; 4; 4].</p>

<h4>Batas Cakupan</h4>
<p>A invertibel tidak boleh diasumsikan berlaku bagi setiap partisi matriks invertibel; contoh ini bukan klaim efisiensi dibanding eliminasi biasa.</p>

<h4>Keterkaitan</h4>
<p>Mengintegrasikan Bab 7A, Bab 18B–E dan kriteria det Bab 15A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §3.2–§3.3.</p>
</details>

<details>
<summary><h3>F. Klasifikasi lengkap dan pembandingan metode</h3></summary>

<p><strong>Catatan:</strong> Pilih metode berdasarkan domain dan tujuan. Kasus singular harus dianalisis melalui persamaan, bukan rumus invers atau Cramer.</p>
<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Memilih invers, Cramer, faktorisasi, atau eliminasi dengan mempertimbangkan ukuran, invertibilitas, dan verifikasi.</p>

<h4>Poin bahasan</h4>
<p>Untuk AX=b persegi, invers dan Cramer memerlukan det(A)≠0 dan memberi solusi tunggal. Jika det(A)=0, sistem bisa tidak konsisten atau memiliki banyak solusi; eliminasi membedakannya. Cramer memberi rumus per komponen, tetapi biasanya tidak hemat untuk sistem besar. Verifikasi dengan substitusi merupakan langkah terpisah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Gunakan A(t)=[[1, t], [0, 1−t]], b=[2; 1], t ∈ ℝ, dan sistem A(t)[x; y]=b.</p>

<h4>Rumus &amp; prosedur</h4>
<p>det(A(t))=1−t. Jika t≠1, selesaikan baris kedua lalu pertama. Jika t=1, uji konsistensi tanpa membagi dengan 1−t. Verifikasi tiap kasus pada sistem asal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: det(A(t))=1−t. Untuk t≠1, baris kedua memberi y=1/(1−t), lalu x=2−t/(1−t). Verifikasi: (1−t)y=1 dan x+ty=2; solusi tunggal. Untuk t=1, baris kedua menjadi 0·y=1, yakni 0=1, sehingga sistem tidak konsisten. Rumus sebelumnya tidak berlaku pada t=1.<br>Latihan: Klasifikasikan dan selesaikan [[2, t], [0, 2−t]][x; y]=[5; 2] untuk semua t ∈ ℝ, lalu verifikasi.</p>

<h4>Batas Cakupan</h4>
<p>Contoh hanya membandingkan metode pada sistem kecil. Untuk matriks singular, gunakan eliminasi untuk menguji konsistensi dan menentukan solusi.</p>

<h4>Keterkaitan</h4>
<p>Menggabungkan Bab 11E, Bab 16C–E, Bab 17 dan pembagian kasus Bab 19. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §2.5–§2.6, §5.1, §5.3; David C. Lay, Steven R. Lay, Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §2.2–§2.5, §3.2–§3.3.</p>
</details>

</details>