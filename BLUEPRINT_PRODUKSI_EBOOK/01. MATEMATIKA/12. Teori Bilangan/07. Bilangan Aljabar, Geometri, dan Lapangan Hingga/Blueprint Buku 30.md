<h1>Gelanggang Bilangan dan Kegagalan Faktorisasi Unik</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 12. Teori Bilangan | Rumpun 07. Bilangan Aljabar, Geometri, dan Lapangan Hingga | Buku 30.</p>

<p><strong>Batas Cakupan:</strong> bilangan aljabar, gelanggang bilangan bulat kuadrat O_K, elemen tak teruraikan versus elemen prima, contoh konkret kegagalan faktorisasi unik, pengukuran kegagalan (panjang faktorisasi, elastisitas, dan bilangan kelas), dampak pada persamaan Diophantine, serta gagasan awal ideal sebagai penawar. Fondasi gelanggang abstrak menjadi milik cabang Aljabar; faktorisasi unik pada bilangan Gauss Z[i] menjadi milik Buku 29; teori unit dan persamaan Pell menjadi milik Buku 31; polinomial atas lapangan hingga menjadi milik Buku 32; geometri bilangan dan teorema Minkowski menjadi milik Buku 33.</p>

<h2>Daftar Bab Buku 30</h2>
<ol>
  <li>Bab 1: Gagasan gelanggang bilangan</li>
  <li>Bab 2: Contoh gelanggang kuadrat</li>
  <li>Bab 3: Elemen tak teruraikan</li>
  <li>Bab 4: Contoh kegagalan faktorisasi unik</li>
  <li>Bab 5: Memeriksa dua faktorisasi berbeda</li>
  <li>Bab 6: Peran norma dalam pemeriksaan</li>
  <li>Bab 7: Mengukur kegagalan</li>
  <li>Bab 8: Akibat kegagalan pada penyelesaian persamaan</li>
  <li>Bab 9: Gagasan ideal sebagai penawar</li>
  <li>Bab 10: Tafsiran kegagalan pada aritmetika</li>
  <li>Bab 11: Tabel gelanggang dan sifatnya</li>
  <li>Bab 12: Kesalahan umum gelanggang</li>
  <li>Bab 13: Latihan memeriksa tak teruraikan</li>
  <li>Bab 14: Latihan kegagalan faktorisasi</li>
  <li>Bab 15: Soal cerita dua cara memfaktorkan</li>
  <li>Bab 16: Menaksir akibat kegagalan</li>
  <li>Bab 17: Gelanggang dan persamaan Diophantine</li>
  <li>Bab 18: Kajian kasus kegagalan pada gelanggang akar lima negatif</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan gelanggang bilangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan gelanggang bilangan bulat aljabar sebagai perluasan alami dari Z untuk memodelkan faktorisasi di luar aritmetika elementer.</p>
  <details>
  <summary><h3>A. Motivasi perluasan himpunan bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa persamaan bulat tertentu membutuhkan aritmetika pada himpunan yang lebih luas daripada Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana persamaan Diophantine seperti y^2 + 2 = x^3 mendorong pembentukan himpunan a + b√(-2) beserta ketertutupan operasinya.</p>
  <h4>Poin bahasan</h4>
  <p>Pemfaktoran y^2 + c = (y + √(-c))(y - √(-c)); kebutuhan sistem bilangan yang tertutup terhadap tambah, kurang, dan kali; beda gelanggang dengan lapangan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gelanggang komutatif beridentitas (R, +, ·) memuat 0 dan 1; Z[√d] = {a + b√d : a, b ∈ Z} untuk d bebas kuadrat, d ≠ 0, 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uraikan sisi kiri sebagai perkalian konjugat; periksa ketertutupan hasil kali dan selisih dalam bentuk a + b√d; pastikan 1 ∈ R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y^2 + 2 = x^3 menjadi (y + √(-2))(y - √(-2)) = x^3 di Z[√(-2)], memberi solusi (3, ±5) karena (5 + √(-2))(5 - √(-2)) = 27 = 3^3. Latihan: hitung (2 + √(-5))(1 - 3√(-5)) di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma gelanggang abstrak penuh (cabang Aljabar) maupun keunikan faktorisasi Z[i] (Buku 29).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka landasan seluruh buku menuju gelanggang kuadrat konkret pada Subbab 1.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap himpunan yang memuat akar persamaan otomatis tertutup terhadap pembagian.</p>
  </details>
  <details>
  <summary><h3>B. Bilangan aljabar dan bilangan bulat aljabar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan akar polinomial berkoefisien Q dari akar polinomial monik berkoefisien Z.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengklasifikasikan bilangan kompleks ke dalam bilangan aljabar dan bilangan bulat aljabar lewat polinomial minimal moniknya.</p>
  <h4>Poin bahasan</h4>
  <p>Polinomial monik berkoefisien bulat; Teorema Akar Rasional; fakta bilangan bulat aljabar yang rasional selalu berada di Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>α ∈ C disebut bilangan aljabar bila f(α) = 0 untuk f ∈ Q[x] tak nol; disebut bilangan bulat aljabar bila f ∈ Z[x] monik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari polinomial minimal monik m_α(x) ∈ Q[x]; periksa apakah seluruh koefisien berada di Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ω = (1 + √(-3))/2 adalah bilangan bulat aljabar (akar x^2 - x + 1 = 0), sedangkan 1/2 bukan (m(x) = x - 1/2 ∉ Z[x]). Latihan: uji α = (1 + √(-5))/2 via x^2 - x + 3/2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi lapangan siklotomik derajat tinggi atau teori Galois umum.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 1.A dan menentukan bentuk gelanggang bilangan bulat O_K. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap bilangan berbentuk (a + b√d)/2 bukan bilangan bulat aljabar hanya karena memuat penyebut 2.</p>
  </details>
  <details>
  <summary><h3>C. Struktur gelanggang bilangan bulat O_K</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan himpunan semua bilangan bulat aljabar di lapangan bilangan K sebagai objek utama aritmetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketertutupan O_K terhadap operasi gelanggang serta perbedaannya dari order parsial Z[√d] saat d ≡ 1 (mod 4).</p>
  <h4>Poin bahasan</h4>
  <p>O_K = K ∩ A; bentuk O_{Q(√d)} menurut sisa d mod 4; konsep order (subgelanggang berindeks hingga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d bebas kuadrat: O_{Q(√d)} = Z[√d] bila d ≡ 2, 3 (mod 4), dan Z[(1 + √d)/2] bila d ≡ 1 (mod 4).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung d mod 4; pilih basis {1, √d} untuk d ≡ 2, 3 atau {1, (1 + √d)/2} untuk d ≡ 1 lalu cek kuadrat elemen basisnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d = -5 ≡ 3 (mod 4) memberi O_{Q(√(-5))} = Z[√(-5)]; d = -3 ≡ 1 (mod 4) memberi Z[(1 + √(-3))/2] yang memuat Z[√(-3)] dengan indeks 2. Latihan: tentukan O_{Q(√(-7))} dan hitung ((1 + √(-7))/2)^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan ketertutupan A memakai resultan atau matriks Sylvester.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 1.B ke klasifikasi gelanggang kuadrat Bab 2. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan Z[√d] dengan O_{Q(√d)} untuk d ≡ 1 (mod 4) seperti d = -3 atau d = -7.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan keterbagian di Z dan di O_K</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keterbagian, asosiasi, dan unit ketika keluar dari Z menuju gelanggang bilangan yang lebih umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi peran unit dan asosiasi dalam menilai apakah dua faktorisasi benar-benar berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbagian a | b di R; kelompok unit R^×; elemen asosiasi a = ub; pembandingan unit Z[√(-5)] versus Z[i].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a | b bila ∃ c ∈ R, b = ac; u ∈ R^× bila ∃ v ∈ R, uv = 1; a ~ b bila a = ub untuk u ∈ R^×.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk hasil bagi a/b di lapangan pecahan K; periksa apakah a/b ∈ R dan b/a ∈ R; hanya bila keduanya berlaku maka a ~ b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], R^× = {±1}, sehingga 2 dan 1 + √(-5) tidak asosiasi. Di Z[i], R^× = {±1, ±i} sehingga 1 + i ~ 1 - i via (-i). Latihan: uji asosiasi 3 dan 2 + √(-5) di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur unit lapangan kuadrat riil secara penuh (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pendefinisian elemen tak teruraikan dan prima pada Bab 3. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut dua faktorisasi berbeda hanya karena urutan faktor atau tanda unit berbeda.</p>
  </details>
  <details>
  <summary><h3>E. Peta ruang lingkup kegagalan faktorisasi unik</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan kegagalan faktorisasi unik sebagai gejala struktural yang terukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan posisi buku ini di antara domain Euclid Z[i], teori unit lapangan kuadrat, dan penawar berbasis ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Hierarki ED ⊂ PID ⊂ UFD ⊂ Dedekind; pada O_K berlaku PID ⇔ UFD; posisi Z[√(-5)] sebagai contoh kanonik Dedekind non-UFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Inklusi ketat ED ⊊ PID ⊊ UFD; pada gelanggang bulat O_K berlaku PID ⇔ UFD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa maksimalitas R = O_K; cek keberadaan algoritma Euclid; cari contoh faktorisasi ganda via norma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z[√(-2)] ∈ ED ⊂ UFD, sedangkan Z[√(-5)] = O_{Q(√(-5))} bukan UFD karena 6 = 2·3 = (1 + √(-5))(1 - √(-5)). Latihan: tempatkan Z[√(-3)] dan Z[(1 + √(-3))/2] pada hierarki domain integral.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan implikasi umum ED ⇒ PID ⇒ UFD secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan Bab 1 dan mengantar ke katalog gelanggang kuadrat Bab 2. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap gelanggang non-Euclid pasti non-UFD, padahal Z[(1 + √(-19))/2] adalah PID/UFD non-Euclid.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Contoh gelanggang kuadrat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan spektrum gelanggang kuadrat imajiner dan riil sebagai laboratorium pengujian faktorisasi.</p>
  <details>
  <summary><h3>A. Gelanggang kuadrat imajiner dengan d ≡ 2, 3 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji keluarga Z[√d] dengan d < 0 bebas kuadrat dan d ≡ 2, 3 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung operasi tambah, kali, dan konjugasi pada Z[√(-2)], Z[√(-5)], Z[√(-6)], dan Z[√(-10)].</p>
  <h4>Poin bahasan</h4>
  <p>Struktur aditif Z⊕Z√d; aturan kali binomial kuadrat; kepositifan norma N(a + b√d) = a^2 + |d|b^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>O_K = Z[√d]; konjugat ᾱ = a - b√d; norma N(α) = α·ᾱ = a^2 - db^2 ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan dua elemen seperti binomial; ganti (√d)^2 dengan d; cek N(αβ) = N(α)N(β).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-6)], (2 + √(-6))(2 - √(-6)) = 4 + 6 = 10 = N(2 + √(-6)). Latihan: hitung (1 + 2√(-5))(3 - √(-5)) dan verifikasi multiplikativitas normanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang algoritma pembagian Euclid di Z[i] (Buku 29) atau geometri kisi (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1.C dan menyediakan contoh kerja untuk Bab 3. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti (√(-5))^2 dengan -5 sehingga keliru menulis (1 + √(-5))(1 - √(-5)) = -4.</p>
  </details>
  <details>
  <summary><h3>B. Gelanggang kuadrat imajiner dengan d ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemunculan setengah bilangan bulat pada O_{Q(√d)} ketika d ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melakukan perkalian dan perhitungan norma pada elemen Z[ω] dengan ω = (1 + √d)/2 untuk d = -3, -7, -11, -15, -23.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan ω^2 - ω + (1 - d)/4 = 0; syarat (1 - d)/4 ∈ Z tepat saat d ≡ 1 (mod 4); bentuk (u + v√d)/2 dengan u ≡ v (mod 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ω = (1 + √d)/2; N((u + v√d)/2) = (u^2 - dv^2)/4 dengan u ≡ v (mod 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis elemen sebagai (u + v√d)/2; periksa paritas u dan v sama; hitung norma (u^2 - dv^2)/4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pada d = -7, ω = (1 + √(-7))/2 memenuhi ω^2 - ω + 2 = 0 dan N(ω) = (1 + 7)/4 = 2. Latihan: uji keanggotaan (3 + √(-15))/2 di O_{Q(√(-15))} dan hitung normanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konstruksi basis integral untuk ekstensi berderajat ≥ 3.</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan Z[√(-3)] dari Z[(1 + √(-3))/2] sebelum Subbab 2.C. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus a^2 - db^2 tanpa membagi 4 pada elemen setengah bulat.</p>
  </details>
  <details>
  <summary><h3>C. Gelanggang non-maksimal sebagai perbandingan</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana membuang elemen setengah bulat menimbulkan kegagalan buatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Z[√(-3)] terhadap Z[(1 + √(-3))/2] dan Z[√(-7)] terhadap Z[(1 + √(-7))/2].</p>
  <h4>Poin bahasan</h4>
  <p>Order non-maksimal R ⊊ O_K; hilangnya keutuhan integral; kegagalan akibat indeks [O_K : R] = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√(-3)]: 4 = 2·2 = (1 + √(-3))(1 - √(-3)), namun di O_K = Z[ω] faktorisasi runtuh karena 1 ± √(-3) = 2ω atau 2ω̄.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa d mod 4; jika d ≡ 1 (mod 4) dan faktorisasi memakai Z[√d], uji apakah kedua faktor terbagi 2 di Z[(1 + √d)/2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-7)], 8 = 2·4 = (1 + √(-7))(1 - √(-7)), tetapi di O_K berlaku 1 + √(-7) = 2·((1 + √(-7))/2). Latihan: buktikan 1 + √(-3) tak teruraikan di Z[√(-3)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori konduktor order atau grup kelas Picard non-maksimal.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.B dan mencegah klaim palsu di Bab 4. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut Q(√(-3)) gagal UFD hanya karena melihat faktorisasi 4 di subgelanggang Z[√(-3)].</p>
  </details>
  <details>
  <summary><h3>D. Gelanggang kuadrat riil sederhana Z[√d]</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan d > 0 yang normanya dapat bernilai negatif maupun positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung norma dan perkalian di Z[√2], Z[√10], dan Z[√15] serta mengenali dampak unit tak trivial.</p>
  <h4>Poin bahasan</h4>
  <p>Norma indefinit N(a + b√d) = a^2 - db^2; syarat unit N(ε) = ±1; keberadaan tak hingga elemen asosiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d > 0 bebas kuadrat dengan d ≡ 2, 3 (mod 4): ε ∈ Z[√d]^× ⇔ a^2 - db^2 = ±1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan |N(α)| saat membandingkan ukuran faktor; uji N(α) = ±1 untuk menentukan unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√10], N(3 + √10) = 9 - 10 = -1 sehingga 3 + √10 unit. Latihan: hitung |N(4 + √10)| dan cek (4 + √10)(4 - √10) = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pecahan berlanjut untuk persamaan Pell (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.A dengan kegagalan di gelanggang riil pada Bab 4.D. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan solusi N(ε) = -1 saat mencari unit gelanggang kuadrat riil.</p>
  </details>
  <details>
  <summary><h3>E. Contoh gelanggang kuadrat imajiner yang tetap UFD</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kontras bahwa sebagian gelanggang kuadrat tetap mempertahankan faktorisasi unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi lima d < 0 Euclidean dan sembilan bilangan Heegner sebagai pembanding.</p>
  <h4>Poin bahasan</h4>
  <p>Lima Euclidean: {-1, -2, -3, -7, -11}; sembilan Heegner (h = 1): {-1, -2, -3, -7, -11, -19, -43, -67, -163}; contoh PID non-Euclid d = -19.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kesembilan nilai d tersebut, O_{Q(√d)} adalah PID sekaligus UFD (h = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan d terhadap daftar Heegner; di luar daftar itu, O_{Q(√d)} pasti gagal UFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-2)], 3 = (1 + √(-2))(1 - √(-2)) adalah faktorisasi tunggal karena Z[√(-2)] Euclidean. Latihan: kelompokkan d ∈ {-2, -5, -6, -7, -10, -11, -19, -23} menjadi UFD dan non-UFD.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Baker–Heegner–Stark tentang kelengkapan daftar sembilan d.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur langsung bagi Bab 4 dan tabel Bab 11. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua d < 0 dengan |d| kecil pasti UFD, padahal d = -5 sudah gagal.</p>
  </details>
  <details>
  <summary><h3>F. Gelanggang siklotomik kecil sebagai konteks historis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan Z[ζ_p] secara ringkas untuk konteks historis Teorema Terakhir Fermat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan gagasan faktorisasi x^p + y^p = z^p di Z[ζ_p] dan mencatat p = 23 sebagai prima ganjil terkecil tempat UFD gagal.</p>
  <h4>Poin bahasan</h4>
  <p>Akar ke-p dari satu ζ_p = e^{2πi/p}; kesalahan asumsi Lamé (1847); perbaikan Kummer lewat bilangan ideal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x^p + y^p = ∏_{k=0}^{p-1} (x + ζ_p^k y) di Z[ζ_p], berderajat p - 1 atas Q.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis faktorisasi siklotomik; identifikasi asumsi tersembunyi bahwa setiap faktor koprima adalah pangkat ke-p elemen; tunjukkan peran kegagalan UFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z[ζ_3] = Z[(1 + √(-3))/2] masih UFD, tetapi Z[ζ_23] gagal UFD (h = 3). Latihan: tulis polinomial siklotomik minimal bagi ζ_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Terakhir Fermat kasus reguler Kummer secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2 ke motivasi ideal pada Bab 9 dan perspektif Bab 17.E. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Z[ζ_p] baru gagal untuk prima sangat besar, padahal sudah gagal pada p = 23.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Elemen tak teruraikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memisahkan dua pengertian yang menyatu di Z tetapi terpecah di gelanggang non-UFD: elemen tak teruraikan dan elemen prima.</p>
  <details>
  <summary><h3>A. Definisi elemen tak teruraikan pada domain integral</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sifat tak teruraikan secara presisi menggunakan unit dan faktor sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan definisi formal elemen tak teruraikan dan mengenali faktorisasi trivial.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat p ≠ 0 dan p ∉ R^×; implikasi p = ab ⇒ a unit atau b unit; perbedaan dari unit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p ∈ R (p ≠ 0, p ∉ R^×) tak teruraikan jika ∀ a, b ∈ R, p = ab ⇒ (a ∈ R^× atau b ∈ R^×).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Andaikan p = ab; terapkan fakta p bukan 0 dan bukan unit; tunjukkan tak ada pasangan faktor bukan unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], 2 = ab memberi 4 = N(a)N(b); tanpa norma 2, salah satu harus bernorma 1 (unit). Latihan: tulis syarat formal serupa untuk menguji 3 di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas gelanggang yang memuat pembagi nol.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi uji norma Subbab 3.B dan pemisahan dari prima pada Subbab 3.C. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat p ≠ 0 dan p ∉ R^× dalam definisi elemen tak teruraikan.</p>
  </details>
  <details>
  <summary><h3>B. Uji tak teruraikan melalui norma</h3></summary>
  <p><strong>Catatan:</strong> Mengubah uji pemfaktoran elemen menjadi uji keterpecahan bilangan bulat biasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketakteruraikan elemen di Z[√(-5)], Z[√(-6)], dan Z[√10] memakai fungsi norma.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat cukup |N(α)| prima ⇒ α tak teruraikan; pemeriksaan pembagi sejati dari |N(α)|; konvers tidak berlaku.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika α = βγ bukan trivial maka |N(β)|, |N(γ)| > 1 dan |N(α)| = |N(β)|·|N(γ)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung m = |N(α)|; jika prima langsung tak teruraikan; jika komposit uji semua pembagi sejati 1 < k < m terhadap persamaan |N(x)| = k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], N(1 + √(-5)) = 6; karena a^2 + 5b^2 ≠ 2, 3, maka 1 + √(-5) tak teruraikan. Latihan: uji 1 + 2√(-5) (norma 21) dengan pembagi 3 dan 7.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji ketakteruraikan gelanggang berderajat ≥ 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 3.A dan menjadi alat inti Bab 4–6. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira elemen tak teruraikan wajib memiliki norma berupa bilangan prima.</p>
  </details>
  <details>
  <summary><h3>C. Definisi elemen prima dan perbedaannya dari tak teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas bahwa sifat lema Euclid tidak selalu dimiliki elemen tak teruraikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan prima ⇒ tak teruraikan serta memberi contoh tandingan di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>p | ab ⇒ (p | a atau p | b); bukti prima ⇒ tak teruraikan; contoh tandingan 2, 3, 1 ± √(-5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p ∈ R (p ≠ 0, p ∉ R^×) prima jika ∀ a, b ∈ R, p | ab ⇒ (p | a atau p | b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari β, γ ∈ R sehingga α | βγ namun β/α ∉ R dan γ/α ∉ R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], 2 | (1 + √(-5))(1 - √(-5)) = 6, namun (1 ± √(-5))/2 ∉ Z[√(-5)]; jadi 2 tak teruraikan tetapi bukan prima. Latihan: buktikan 3 bukan prima di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi ideal prima (Bab 9.D).</p>
  <h4>Keterkaitan</h4>
  <p>Inti konseptual penyebab kegagalan faktorisasi unik pada Bab 4. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kata 'prima' dan 'tak teruraikan' sebagai sinonim di luar Z dan UFD.</p>
  </details>
  <details>
  <summary><h3>D. Keberadaan faktorisasi menjadi elemen tak teruraikan</h3></summary>
  <p><strong>Catatan:</strong> Menjamin proses pemecahan elemen di O_K selalu berhenti dalam langkah hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat pada |N(α)| bahwa setiap elemen tak nol bukan unit terfaktor menjadi tak teruraikan.</p>
  <h4>Poin bahasan</h4>
  <p>Domain atomik; peran induksi kuat pada nilai mutlak norma; beda eksistensi vs keunikan faktorisasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap α ∈ O_K (α ≠ 0, α ∉ O_K^×) mempunyai minimal satu faktorisasi α = π_1 ... π_r dengan π_i tak teruraikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika α tak teruraikan selesai; jika α = βγ bukan trivial maka 1 < |N(β)|, |N(γ)| < |N(α)| sehingga induksi kuat berhenti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], 21 memiliki N = 441; dipecah menjadi 3·7 bernorma 9 dan 49 yang langsung berhenti. Latihan: gambar pohon pemecahan berbasis norma bagi 18 di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas domain non-Noetherian tanpa norma bulat.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan Bab 4 meneliti kegagalan keunikan, bukan ketiadaan faktorisasi. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kegagalan faktorisasi unik berarti suatu bilangan bisa dipecah tanpa akhir.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria ekuivalensi UFD melalui sifat prima</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan status prima semua elemen tak teruraikan dengan keunikan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ekuivalensi UFD dengan syarat setiap elemen tak teruraikan adalah prima pada domain atomik.</p>
  <h4>Poin bahasan</h4>
  <p>Bukti dua arah: UFD ⇒ semua tak teruraikan prima; atomik + semua tak teruraikan prima ⇒ UFD via pencoretan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada domain atomik R: R adalah UFD ⇔ setiap elemen tak teruraikan di R adalah prima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Misalkan π_1 ... π_r = σ_1 ... σ_s; pakai sifat prima π_1 untuk mencocokkannya dengan suatu σ_j hingga asosiasi lalu coret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menemukan satu elemen 2 yang tak teruraikan tetapi gagal prima di Z[√(-5)] sudah meruntuhkan UFD. Latihan: tunjukkan bagaimana 3 | (2 + √(-5))(2 - √(-5)) langsung membuktikan non-UFD.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas karakterisasi UFD melalui teorema Nagata.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3 sebagai jembatan ke contoh-contoh kegagalan pada Bab 4. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pembuktian non-UFD memerlukan tak hingga contoh tandingan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Contoh kegagalan faktorisasi unik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun contoh-contoh konkret kegagalan faktorisasi unik pada gelanggang imajiner maupun riil.</p>
  <details>
  <summary><h3>A. Kasus klasik 6 di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Membedah contoh paling terkenal dalam teori bilangan aljabar langkah demi langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan 6 = 2·3 = (1 + √(-5))(1 - √(-5)) adalah dua faktorisasi berbeda di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi perkalian; ketiadaan norma 2 dan 3; ketiadaan asosiasi antar keempat faktor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N(2) = 4, N(3) = 9, N(1 ± √(-5)) = 6; persamaan a^2 + 5b^2 ∈ {2, 3} tak bersolusi bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua sisi; uji ketakteruraikan keempat faktor; bandingkan norma untuk menolak asosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena N(2) = 4 ≠ 6 = N(1 ± √(-5)), 2 tidak mungkin asosiasi dengan 1 ± √(-5). Latihan: verifikasi serupa bagi 9 = 3·3 = (2 + √(-5))(2 - √(-5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi ideal prima dari ⟨6⟩ (Bab 9.C dan Bab 18.B).</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 3.B dan 3.C pada contoh utama. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan ketiadaan asosiasi sehingga bukti kegagalan belum lengkap.</p>
  </details>
  <details>
  <summary><h3>B. Kasus ganda lainnya di Z[√(-5)]: 21 dan 49</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan berulang di Z[√(-5)] pada 21 (tiga cara) dan 49 (dua cara).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi tiga faktorisasi 21 dan dua faktorisasi 49 beserta ketiadaan asosiasinya.</p>
  <h4>Poin bahasan</h4>
  <p>21 = 3·7 = (1 + 2√(-5))(1 - 2√(-5)) = (4 + √(-5))(4 - √(-5)); 49 = 7·7 = (2 + 3√(-5))(2 - 3√(-5)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N(3) = 9, N(7) = 49, N(1 ± 2√(-5)) = N(4 ± √(-5)) = 21, N(2 ± 3√(-5)) = 49; a^2 + 5b^2 ∉ {2, 3, 7}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi hasil kali; tolak pembagi sejati 2, 3, 7; pastikan 1 + 2√(-5) ≠ ±(4 ± √(-5)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 + 2√(-5) dan 4 + √(-5) bernorma sama 21 namun bukan asosiasi karena R^× = {±1}. Latihan: uji asosiasi 1 + 2√(-5) dan 1 - 2√(-5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat half-factorial dari Z[√(-5)] (Bab 7.B).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 4.A menuju analisis norma sama non-asosiasi di Bab 5. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua elemen bernorma sama pasti saling asosiasi atau konjugat.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan di Z[√(-6)] dan Z[√(-10)]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kegagalan muncul sistemis pada gelanggang kuadrat imajiner lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kegagalan pada 6 dan 10 di Z[√(-6)] serta 14 di Z[√(-10)].</p>
  <h4>Poin bahasan</h4>
  <p>Z[√(-6)]: 6 = 2·3 = √(-6)(-√(-6)) dan 10 = 2·5 = (2 + √(-6))(2 - √(-6)); Z[√(-10)]: 14 = 2·7 = (2 + √(-10))(2 - √(-10)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a^2 + 6b^2 ∉ {2, 3, 5}; a^2 + 10b^2 ∉ {2, 5, 7}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari m = pq = a^2 + |d|b^2; buktikan p, q, dan a ± b√(-|d|) tak teruraikan lewat ketiadaan norma pembagi sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-6)], 6 = 2·3 = (√(-6))(-√(-6)) dengan N(2) = 4, N(3) = 9, N(±√(-6)) = 6. Latihan: selesaikan bukti lengkap bagi 10 di Z[√(-6)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklasifikasikan seluruh gelanggang dengan h = 2.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 4.A–4.B sebelum memasuki gelanggang riil pada Subbab 4.D. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menguji pembagi sejati 5 saat membuktikan ketakteruraikan 2 + √(-6) (norma 10).</p>
  </details>
  <details>
  <summary><h3>D. Kegagalan pada gelanggang kuadrat riil Z[√10] dan Z[√15]</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kegagalan juga terjadi pada d > 0 memakai kongruensi modulo prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kegagalan pada 6 di Z[√10] dan 10 di Z[√15] dengan meniadakan norma ±2, ±3, ±5.</p>
  <h4>Poin bahasan</h4>
  <p>Z[√10]: 6 = 2·3 = (4 + √10)(4 - √10); Z[√15]: 10 = 2·5 = (5 + √15)(5 - √15); residu kuadratik mod 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a^2 - 10b^2 ≡ a^2 (mod 5) ∈ {0, 1, 4}, sehingga ≠ ±2, ±3 (mod 5).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Reduksi |a^2 - db^2| = k modulo pembagi prima dari d; bandingkan dengan residu kuadratik mod p untuk menolak kedua tanda ±k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√10], N(2) = 4, N(3) = 9, N(4 ± √10) = 6; karena ±2, ±3 ∉ {0, 1, 4} mod 5, semua faktor tak teruraikan. Latihan: buktikan 2, 5, dan 5 ± √15 tak teruraikan di Z[√15].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan unit fundamental Z[√10] secara penuh (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2.D dengan contoh kegagalan dan menekankan tanda ±k. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menolak N = +2 dan lupa menolak N = -2 di gelanggang riil.</p>
  </details>
  <details>
  <summary><h3>E. Contoh berbeda panjang faktorisasi di O_{Q(√(-23))}</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan dua faktorisasi tak teruraikan yang bahkan berbeda jumlah faktornya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan 8 = 2·2·2 = ((3 + √(-23))/2)((3 - √(-23))/2) di O_{Q(√(-23))}.</p>
  <h4>Poin bahasan</h4>
  <p>Panjang 3 versus panjang 2; kaitan dengan bilangan kelas h = 3; pengujian ketiadaan norma 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N((u + v√(-23))/2) = (u^2 + 23v^2)/4; N(2) = 4; N((3 ± √(-23))/2) = 8; u^2 + 23v^2 = 8 tak bersolusi bulat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan 3 ≡ 1 (mod 2); verifikasi hasil kali = 8; tunjukkan tak ada elemen bernorma 2 sehingga (3 ± √(-23))/2 tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena tidak ada norma 2, faktorisasi tak trivial dari 8 menjadi dua faktor (norma 2 dan 4) mustahil; panjang faktorisasi menjadi 2 ≠ 3. Latihan: cek solusi bulat u^2 + 23v^2 = 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Carlitz (Bab 7.B).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju pengukuran kegagalan pada Bab 7. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kegagalan faktorisasi unik mempertahankan jumlah faktor seperti Z[√(-5)].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Memeriksa dua faktorisasi berbeda</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan protokol deterministik untuk memastikan dua dekomposisi bukan samaran permutasi atau unit.</p>
  <details>
  <summary><h3>A. Pengujian asosiasi secara langsung dan lewat rasio</h3></summary>
  <p><strong>Catatan:</strong> Memberi kriteria pasti untuk memutuskan apakah α ~ β di O_K.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji asosiasi α, β ∈ Z[√d] melalui perbandingan |N| dan rasio α/β ∈ O_K.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan α ~ β ⇔ (α | β dan β | α); unit berhingga pada d < 0 versus unit tak hingga pada d > 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d < 0: O_K^× = {±1} kecuali d = -1 ({±1, ±i}) dan d = -3 ({±1, ±ω, ±ω^2}).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan |N(α)| dan |N(β)|; jika sama, hitung rasio αβ̄/N(β) lalu periksa keanggotaannya di O_K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√10], (4 + √10)/(4 - √10) = (26 + 8√10)/6 = 13/3 + (4/3)√10 ∉ Z[√10], jadi tidak asosiasi. Latihan: uji apakah 2 + √(-5) ~ 2 - √(-5) di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pencarian unit fundamental untuk d > 0 besar (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Memperketat verifikasi contoh Bab 4 dan mencegah kesalahan di Bab 12. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan α ~ β hanya karena |N(α)| = |N(β)|.</p>
  </details>
  <details>
  <summary><h3>B. Menghindari jebakan permutasi dan pasangan tanda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan relasi ekuivalensi faktorisasi modulo urutan dan sisipan unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan penulisan perkalian ekuivalen dari faktorisasi yang benar-benar berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Permutasi tupel faktor; penyisipan u·u^{-1} = 1; pengurutan berdasarkan |N|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>π_1 ... π_r ekuivalen dengan σ_1 ... σ_s bila r = s dan ∃ τ ∈ S_r dengan π_i ~ σ_{τ(i)}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan r dan s; urutkan berdasarkan |N|; pasangkan dan uji asosiasi tiap pasangan memakai Subbab 5.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (-1 + √(-5))(-1 - √(-5)) ekuivalen dengan (1 + √(-5))(1 - √(-5)) karena perkalian dengan -1. Latihan: uji ekuivalensi (4 + √(-5))(4 - √(-5)) dan (1 + 2√(-5))(1 - 2√(-5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekuivalensi faktorisasi pada monoid non-komutatif.</p>
  <h4>Keterkaitan</h4>
  <p>Panduan langsung bagi latihan Bab 13 dan Bab 14. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (-2)(-3) = 6 sebagai bukti kegagalan faktorisasi unik di Z.</p>
  </details>
  <details>
  <summary><h3>C. Uji kepriman dan keterbagian silang</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan kegagalan keterbagian silang untuk memisahkan faktorisasi kiri dan kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan faktor sisi kiri tidak membagi faktor mana pun di sisi kanan pada 6, 14, dan 21.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria α | β ⇔ βᾱ/N(α) ∈ O_K; tabel keterbagian silang.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk α ≠ 0: α | β di O_K ⇔ (βᾱ)/N(α) ∈ O_K.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks rasio σ_j/π_i; satu baris penuh di luar O_K membuktikan π_i tak asosiasi dengan σ_j mana pun dan bukan prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-10)], (2 ± √(-10))/2 = 1 ± (1/2)√(-10) ∉ Z[√(-10)], sehingga 2 gagal membagi kedua faktor kanan dari 14. Latihan: buat tabel keterbagian bagi 21 di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji keterbagian menggunakan faktorisasi ideal prima.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 5.A–5.B dan mempertegas Bab 3.C. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan N(α) | N(β) sebagai bukti cukup bahwa α | β.</p>
  </details>
  <details>
  <summary><h3>D. Daftar periksa bukti ketakteruraikan lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua langkah agar bukti tidak melompati pembagi sejati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti ketakteruraikan tanpa celah baik untuk d < 0 maupun d > 0.</p>
  <h4>Poin bahasan</h4>
  <p>Pengecualian 0 dan unit; batas cukup 1 < k ≤ √|N(α)|; uji ±k untuk d > 0.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika α = βγ tak trivial, minimal satu faktor memenuhi 1 < |N(β)| ≤ √|N(α)|.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan |N(α)| > 1; faktorkan |N(α)| di Z; uji hanya k ≤ √|N(α)|; tutup dengan simpulan tegas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 4 + √(-5) bernorma 21, cukup uji k = 3 (√21 < 5) tanpa perlu menguji k = 7. Latihan: pakai batas √|N| untuk menguji 2 + 3√(-5) (norma 49).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma faktorisasi bilangan bulat besar.</p>
  <h4>Keterkaitan</h4>
  <p>SOP verifikasi untuk Bab 13. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa k = √|N(α)| saat |N(α)| berupa kuadrat sempurna.</p>
  </details>
  <details>
  <summary><h3>E. Rekonstruksi dua faktorisasi melalui tabel residu</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan contoh kegagalan secara sistematis memakai aritmetika modular.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencari elemen β = a + b√d bernorma p·q agar muncul dua faktorisasi berbeda dari p·q.</p>
  <h4>Poin bahasan</h4>
  <p>Pencarian p, q prima dengan p | (a^2 - db^2) namun ±p, ±q tak terwakili sebagai norma; konstruksi pq = ββ̄.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika N(β) = pq dan ±p, ±q bukan norma elemen di Z[√d], maka pq = ββ̄ adalah kegagalan faktorisasi unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih d dan pasangan (a, b) kecil koprima; hitung m = a^2 - db^2 = pq; uji ketiadaan norma p, q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-13)], (a, b) = (1, 1) memberi 14 = 2·7 = (1 + √(-13))(1 - √(-13)) dengan a^2 + 13b^2 ≠ 2, 7. Latihan: konstruksi contoh di Z[√(-17)] memakai (a, b) = (1, 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema pemisahan prima Dedekind–Kummer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 menuju pendalaman fungsi norma pada Bab 6. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih p yang ternyata bisa direpresentasikan sebagai norma sehingga faktorisasi dapat disamakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Peran norma dalam pemeriksaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memusatkan perhatian pada sifat aljabar, kekuatan, dan keterbatasan fungsi norma kuadrat.</p>
  <details>
  <summary><h3>A. Norma sebagai homomorfisme multiplikatif</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan N(αβ) = N(α)N(β) dari konjugasi pada lapangan kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan multiplikativitas norma dan memakainya sebagai syarat perlu keterbagian dan status unit.</p>
  <h4>Poin bahasan</h4>
  <p>Automorfisme konjugasi σ(a + b√d) = a - b√d; N(α) = α·σ(α); akibat α | β ⇒ N(α) | N(β).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N: O_K \ {0} → Z \ {0} memenuhi N(αβ) = N(α)N(β) dan α ∈ O_K^× ⇔ N(α) = ±1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis γ = αβ; pakai σ(αβ) = σ(α)σ(β); susun ulang γσ(γ) = (ασ(α))(βσ(β)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], (1 + √(-5))(2 + √(-5)) = -3 + 3√(-5) bernorma 9 + 45 = 54 = 6·9. Latihan: verifikasi N(α^3) = N(α)^3 untuk α = 1 + √(-6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas norma umum sebagai determinan matriks pada ekstensi derajat n.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat pemakaian norma di Bab 3–5 menuju Subbab 6.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira norma bersifat aditif N(α + β) = N(α) + N(β).</p>
  </details>
  <details>
  <summary><h3>B. Mengapa norma tidak cukup menentukan keterbagian</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara tajam bahwa konvers α | β ⇒ N(α) | N(β) gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberikan contoh tandingan ketika N(α) = N(β) namun α ∤ β.</p>
  <h4>Poin bahasan</h4>
  <p>Konjugat bernorma sama; kegagalan implikasi balik baik di gelanggang UFD maupun non-UFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terdapat α, β ∈ O_K dengan N(α) = N(β) tetapi α ∤ β.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan N(α) | N(β) hanya untuk menyaring; bila lulus, wajib cek rasio β/α ∈ O_K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-5)], N(1 + √(-5)) = N(1 - √(-5)) = 6 namun (1 - √(-5))/(1 + √(-5)) = -2/3 - (1/3)√(-5) ∉ Z[√(-5)]. Latihan: beri contoh serupa di Z[√(-2)] memakai 1 ± √(-2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemulihan informasi keterbagian lewat ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Berangkat dari Subbab 6.A dan mencegah kekeliruan di Bab 12. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan α | β hanya karena nilai bulat N(α) membagi N(β).</p>
  </details>
  <details>
  <summary><h3>C. Ketimpangan rentang norma untuk d < 0 versus d > 0</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kepastian berhingga pada d < 0 terhadap ketidakberhinggaan solusi pada d > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa uji keterpecahan norma imajiner selalu selesai dalam langkah hingga, sedangkan kasus riil butuh kongruensi.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk definit positif a^2 + |d|b^2 = k membatasi |b| ≤ √(k/|d|); bentuk indefinit a^2 - db^2 = ±k tak terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d < 0: |b| ≤ ⌊√(k/|d|)⌋. Untuk d > 0: perkalian oleh ε^n membangkitkan tak hingga solusi baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada d < 0, enumerasi b hingga ⌊√(k/|d|)⌋; pada d > 0, gunakan kongruensi modulo pembagi prima d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menguji a^2 + 14b^2 = 15 cukup mengecek b = 0 dan b = 1 (15 - 14 = 1^2). Latihan: uji k = 2, 3, 5 di Z[√(-14)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas dasar Minkowski untuk bentuk indefinit (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas perbedaan teknis Subbab 4.A–4.C versus 4.D. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan uji b = 5 untuk d = 10 lalu mengklaim tak ada solusi tanpa argumen modulo.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung elemen bernorma kecil secara sistematis</h3></summary>
  <p><strong>Catatan:</strong> Mengorganisasi pencarian seluruh representasi norma kecil m ≤ M di dalam Z[√d].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar nilai norma ≤ 30 di Z[√(-5)] dan mengenali nilai m awal penyebab kegagalan.</p>
  <h4>Poin bahasan</h4>
  <p>Sapuan b ∈ [0, ⌊√(M/|d|)⌋]; penandaan prima absen (2, 3, 7) dan komposit representable (6, 9, 14, 21).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daftar a^2 + 5b^2 ≤ 30: 0, 1, 4, 5, 6, 9, 14, 16, 20, 21, 24, 25, 29, 30.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan a^2 ≤ M untuk b = 0; tambahkan 5b^2 untuk b ≥ 1; urutkan dan tandai nilai k yang absen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: k = 2, 3, 7 absen, sedangkan 6, 9, 14, 21 muncul dengan b ≥ 1 dan memicu faktorisasi ganda. Latihan: susun daftar nilai a^2 + 6b^2 ≤ 25 untuk Z[√(-6)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cacah asimtotik titik kisi bernorma ≤ X (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Persiapan langsung menuju tabel Bab 11. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan kasus b = 0 (kuadrat biasa) saat mendata nilai norma kecil.</p>
  </details>
  <details>
  <summary><h3>E. Norma pada elemen setengah bulat Z[(1 + √d)/2]</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus dan teknik uji norma ke kasus d ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung dan menguji keterpecahan N((u + v√d)/2) = (u^2 - dv^2)/4 dengan syarat u ≡ v (mod 2).</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi 4k = u^2 + |d|v^2; kewajiban paritas sama u ≡ v (mod 2); contoh d = -15, -23.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d ≡ 1 (mod 4): N((u + v√d)/2) = (u^2 - dv^2)/4 ∈ Z dengan u ≡ v (mod 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan k dengan 4; enumerasi v sampai ⌊√(4k/|d|)⌋; cek apakah 4k - |d|v^2 kuadrat sempurna dengan paritas sama v.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di O_{Q(√(-15))}, N(α) = 6 memberi u^2 + 15v^2 = 24 ⇒ (u, v) = (3, 1), jadi (3 + √(-15))/2 bernorma 6. Latihan: uji N(α) = 2, 3, 5 di O_{Q(√(-23))}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diskriminan lapangan berderajat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 2.B dan mendukung contoh Bab 4.E. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa paritas u ≡ v (mod 2) atau gagal mengalikan k dengan 4.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Mengukur kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan ukuran kuantitatif untuk membedakan gelanggang yang dekat dari UFD versus yang jauh.</p>
  <details>
  <summary><h3>A. Panjang faktorisasi dan himpunan panjang L(α)</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan himpunan semua panjang faktorisasi tak teruraikan bagi elemen α.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung L(α) dan elastisitas lokal ρ(α) pada Z[√(-5)] dan O_{Q(√(-23))}.</p>
  <h4>Poin bahasan</h4>
  <p>L(α) = {r : α = π_1 ... π_r}; |L(α)| = 1 pada UFD dan HFD; ρ(α) = max L(α)/min L(α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>L(α) ⊆ Z_{>0} hingga dan tak kosong; ρ(α) = max L(α) / min L(α).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan faktorisasi tak teruraikan berbeda; catat panjang r; hitung rasio max/min.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di O_{Q(√(-23))}, 8 = 2^3 = ((3 + √(-23))/2)((3 - √(-23))/2) memberi L(8) = {2, 3} dan ρ(8) = 3/2. Di Z[√(-5)], L(6) = {2}. Latihan: tentukan L(21) dan ρ(21) di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat asimtotik elastisitas pada monoid Krull umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4.E ke konsep HFD pada Subbab 7.B. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira L(6) = {2} berarti faktorisasi 6 di Z[√(-5)] bersifat tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Domain setengah faktorial (HFD) dan batas Carlitz</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kegagalan di Z[√(-5)] tetap mempertahankan jumlah faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan Teorema Carlitz (1960) yang mengaitkan HFD dengan bilangan kelas h(K) ≤ 2.</p>
  <h4>Poin bahasan</h4>
  <p>HFD ⇔ |L(α)| = 1 untuk semua α; O_K HFD ⇔ h(K) ≤ 2; elastisitas gelanggang ρ(O_K) = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>O_K UFD ⇔ h(K) = 1; O_K HFD ⇔ h(K) ≤ 2 (ρ(O_K) = 1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Baca h(K); simpulkan status UFD (h = 1), HFD non-UFD (h = 2), atau non-HFD (h ≥ 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z[√(-5)] (h = 2) adalah HFD sehingga semua faktorisasi memiliki panjang sama; O_{Q(√(-23))} (h = 3) gagal HFD. Latihan: bandingkan h = 1, 2, 3 pada Z[√(-2)], Z[√(-5)], dan O_{Q(√(-23))}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Carlitz secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 7.A menuju makna bilangan kelas pada Subbab 7.C. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah faktor berbeda selalu terjadi pada setiap gelanggang non-UFD.</p>
  </details>
  <details>
  <summary><h3>C. Gagasan intuitif bilangan kelas h(K)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan h(K) sebagai indeks resmi penyimpangan O_K dari UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menafsirkan nilai h = 1, 2, 3, 4 dan mengaitkannya dengan tabel gelanggang imajiner kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Banyak kelas ideal pecahan modulo ideal utama; h = 1 berarti UFD; ketidakteraturan lokal h(|d|).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h = 1: d = -1, -2, -3, -7, -11, -19, -43, -67, -163; h = 2: d = -5, -6, -10, -13, -15, -22; h = 3: d = -23; h = 4: d = -14, -17, -21.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan d terhadap tabel h; pakai h untuk memprediksi sifat UFD dan HFD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Z[√(-14)] (h = 4) lebih jauh dari UFD dibanding Z[√(-5)] (h = 2). Latihan: urutkan d ∈ {-2, -5, -23, -14} menurut nilai h.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus bilangan kelas Dirichlet menggunakan fungsi L.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 7.B ke tabel Bab 11. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira h(K) meningkat monoton terhadap |d|, padahal h(-19) = 1 dan h(-5) = 2.</p>
  </details>
  <details>
  <summary><h3>D. Menghitung selisih dan rasio maksimum dari contoh konkret</h3></summary>
  <p><strong>Catatan:</strong> Melatih analisis pertumbuhan selisih panjang saat elemen dipangkatkan ke n.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan rasio max/min terhadap selisih mutlak nb - na pada pangkat elemen 8 di O_{Q(√(-23))}.</p>
  <h4>Poin bahasan</h4>
  <p>Jika α memiliki panjang a dan b (a < b), maka α^n memiliki faktorisasi sepanjang na dan nb.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada O_{Q(√(-23))}: 8^n = 2^{3n} = ((3 + √(-23))/2)^n ((3 - √(-23))/2)^n ⇒ min L ≤ 2n, max L ≥ 3n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkatkan identitas dasar ke n; hitung batas bawah selisih (b - a)n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk 8^4 = 4096 terdapat faktorisasi panjang 12 dan panjang 8 (selisih 4). Latihan: tentukan batas bawah selisih panjang bagi 8^{10}.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas atas Narkiewicz ρ(O_K) = max(h/2, 1).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 7.A menuju estimasi Bab 16.C. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih panjang faktorisasi selalu terbatas konstanta tetap.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan metrik kegagalan untuk perbandingan antar gelanggang</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tiga metrik utama: eksistensi contoh gagal, elastisitas ρ, dan bilangan kelas h.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan Z[√(-2)], Z[√(-5)], O_{Q(√(-23))}, dan Z[√(-14)] memakai ketiga metrik.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks pembandingan UFD/HFD/h/ρ; keunggulan h sebagai ukuran struktural yang stabil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[√(-2)]: h=1, ρ=1; Z[√(-5)]: h=2, ρ=1; O_{Q(√(-23))}: h=3, ρ=3/2; Z[√(-14)]: h=4, ρ=2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan d; pastikan O_K; catat h, status UFD/HFD, dan satu contoh konkret.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski 23 > 14, Z[√(-14)] (h = 4) lebih jauh dari UFD dibanding O_{Q(√(-23))} (h = 3). Latihan: tambahkan Z[√(-6)] dan Z[√(-10)] ke matriks.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Minkowski untuk menghitung h(K) (Buku 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 menuju dampak pada persamaan Diophantine di Bab 8. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai kegagalan hanya dari besar |d| tanpa memeriksa nilai h(K).</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Akibat kegagalan pada penyelesaian persamaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperlihatkan mengapa metode pemfaktoran berhasil di Z[√(-2)] namun tersandung di Z[√(-5)].</p>
  <details>
  <summary><h3>A. Keberhasilan metode pemfaktoran di UFD: y^2 + 2 = x^3</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan patokan sukses untuk melihat apa tepatnya yang dipakai UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan y^2 + 2 = x^3 dalam bilangan bulat memakai Z[√(-2)].</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi (y + √(-2))(y - √(-2)) = x^3; paritas y ganjil; koprima; pangkat tiga (a + b√(-2))^3.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi (a + b√(-2))^3 = (a^3 - 6ab^2) + (3a^2 b - 2b^3)√(-2); unit {±1} adalah pangkat tiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buktikan y ganjil lewat mod 4; buktikan faktor konjugat koprima; samakan y + √(-2) = (a + b√(-2))^3; selesaikan b(3a^2 - 2b^2) = 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b = 1, 3a^2 - 2 = 1 ⇒ a = ±1 ⇒ (x, y) = (3, ±5). Cek: 25 + 2 = 27 = 3^3. Latihan: periksa kasus b = -1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode kurva eliptik umum.</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung bagi kegagalan argumen serupa di Subbab 8.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan bukti y ganjil sehingga klaim koprima tidak berdasar.</p>
  </details>
  <details>
  <summary><h3>B. Di mana argumen runtuh untuk y^2 + 5 = x^3</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara presisi langkah yang patah saat pindah ke Z[√(-5)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi asumsi 'faktor koprima hasil kali pangkat tiga ⇒ masing-masing pangkat tiga' sebagai titik runtuh.</p>
  <h4>Poin bahasan</h4>
  <p>Pemfaktoran (y + √(-5))(y - √(-5)) = x^3; kegagalan sifat pangkat ke-n pada gelanggang non-UFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada non-UFD, gcd(α, β) = 1 dan αβ = γ^n tidak menjamin α = u·δ^n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis rantai implikasi; tandai panah yang memakai UFD; uji pada Z[√(-5)].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: menulis langsung y + √(-5) = (a + b√(-5))^3 adalah cacat logika meski kesimpulannya (tak bersolusi) kebetulan benar. Latihan: uji y^2 + 5 ≡ x^3 (mod 4) untuk y genap dan ganjil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyajikan bukti ideal penuh (diselesaikan di Bab 17.B).</p>
  <h4>Keterkaitan</h4>
  <p>Alasan langsung perlunya ideal pada Bab 9. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bukti sah hanya karena jawaban akhirnya kebetulan benar.</p>
  </details>
  <details>
  <summary><h3>C. Kehilangan solusi akibat asumsi UFD yang salah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahaya 'false negative' ketika melewatkan solusi sah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengilustrasikan dengan y^2 + 4 = x^3 dan y^2 + 23 = x^3 risiko asumsi naif.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor non-koprima pada y^2 + 4 = x^3; peran 3 | h(-23) pada O_{Q(√(-23))}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>y^2 + 4 = x^3 memiliki solusi bulat (2, ±2) dan (5, ±11).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji solusi kecil dahulu; cek maksimalitas O_K; periksa gcd(n, h(K)).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memaksa argumen naif pada (2 + 2i)(2 - 2i) = 2^3 tanpa memeriksa pembagi bersama 2 bisa menghilangkan (2, ±2). Latihan: uji solusi kecil y^2 + 11 = x^3 untuk x ≤ 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penuh grup kelas ideal pada y^2 + 23 = x^3.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 8.B dari sisi risiko kehilangan solusi. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gcd(α, β) = 1 otomatis berlaku tanpa mengecek prima pembagi selisihnya.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan dengan y^2 + 1 = x^3 di Z[i] versus y^2 + 6 = x^3</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan keberhasilan Z[i] dengan kendala di Z[√(-6)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan empat syarat sukses pada y^2 + 1 = x^3 dan bagian yang gagal pada y^2 + 6 = x^3.</p>
  <h4>Poin bahasan</h4>
  <p>Unit {±1, ±i} semuanya pangkat tiga (i = (-i)^3); h(-1) = 1 versus h(-6) = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>y^2 + 1 = x^3 memiliki solusi bulat tunggal (1, 0) di Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa (1) O_K maksimal, (2) UFD/h(K), (3) unit berupa pangkat tiga, (4) paritas y.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: b(3a^2 - b^2) = 1 pada Z[i] memberi b = -1, a = 0 (sebab (-1)(0 - 1) = 1 dan (0 - i)^3 = i) ⇒ (1, 0). Pada c = 6, UFD gagal (h = 2). Latihan: uji solusi kecil y^2 + 6 = x^3 untuk x ≤ 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas teorema dua kuadrat Fermat (Buku 29).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan batas antara Buku 29 dan Buku 30. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa bahwa i dan -i adalah pangkat tiga di Z[i].</p>
  </details>
  <details>
  <summary><h3>E. Dampak pada persamaan norma dan bentuk kuadrat biner</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kegagalan UFD dengan kemunculan beberapa kelas bentuk kuadrat biner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan prima p yang terwakili oleh x^2 + 5y^2 versus 2x^2 + 2xy + 3y^2.</p>
  <h4>Poin bahasan</h4>
  <p>Diskriminan -20: p ≡ 1, 9 (mod 20) oleh x^2 + 5y^2; p ≡ 3, 7 (mod 20) oleh 2x^2 + 2xy + 3y^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>29 = 3^2 + 5(2)^2; 3 = 2(0)^2 + 2(0)(1) + 3(1)^2; 7 = 2(1)^2 + 2(1)(1) + 3(1)^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p mod 20 lalu arahkan ke bentuk kuadrat utama atau non-utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3 dan 7 tak terwakili oleh x^2 + 5y^2, tetapi 21 = 3·7 terwakili sebagai 1^2 + 5(2)^2 = 4^2 + 5(1)^2. Latihan: nyatakan p = 23 dalam 2x^2 + 2xy + 3y^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori reduksi Gauss penuh atas bentuk kuadrat biner.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 4 ke ideal non-utama pada Bab 9. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap prima p dengan (-5/p) = 1 dapat ditulis sebagai x^2 + 5y^2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Gagasan ideal sebagai penawar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep ideal secara intuitif untuk memulihkan keunikan faktorisasi tanpa masuk ke teori Dedekind penuh.</p>
  <details>
  <summary><h3>A. Motivasi 'bilangan ideal' Kummer ke ideal Dedekind</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lompatan dari bilangan ideal Kummer ke himpunan bagian tertutup yang disebut ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguraikan bagaimana ⟨α, β⟩ berperan sebagai 'faktor persekutuan' yang hilang di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>Aksioma ideal I ⊆ R; ideal utama ⟨α⟩ versus ideal tak utama ⟨α, β⟩.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>⟨α_1, ..., α_k⟩ = {r_1 α_1 + ... + r_k α_k : r_i ∈ R}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji 0 ∈ I, ketertutupan x - y ∈ I, dan penyerapan rx ∈ I untuk semua r ∈ R.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: I = ⟨2, 1 + √(-5)⟩ di Z[√(-5)] memuat 2, 1 + √(-5), 6, dan 1 - √(-5). Latihan: buktikan 1 - √(-5) ∈ I dengan kombinasi eksplisit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ideal kiri/kanan pada gelanggang non-komutatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kebuntuan Bab 8 menuju perkalian ideal di Subbab 9.C. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ideal ⟨2, 1 + √(-5)⟩ dengan himpunan beranggota dua {2, 1 + √(-5)}.</p>
  </details>
  <details>
  <summary><h3>B. Ideal utama dan ideal tak utama di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara konkret bahwa ⟨2, 1 + √(-5)⟩ bukan ideal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan tak ada α ∈ Z[√(-5)] yang memenuhi ⟨2, 1 + √(-5)⟩ = ⟨α⟩.</p>
  <h4>Poin bahasan</h4>
  <p>N(α) | gcd(4, 6) = 2; menyingkirkan N(α) = 1 lewat fakta 1 ∉ I; tak ada norma 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika I = ⟨α⟩ maka N(α) ∈ {1, 2}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan gcd norma untuk membatasi N(α); tolak 1 dengan menunjukkan 1 ∉ I; tolak sisanya dengan ketiadaan norma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setiap elemen 2r + (1 + √(-5))s berbentuk a + b√(-5) dengan a ≡ b (mod 2), jadi 1 ∉ I. Karena tak ada norma 2, I tak utama. Latihan: buktikan ⟨3, 1 + √(-5)⟩ tak utama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan sifat 2-generator bagi seluruh ideal O_K.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.A menuju perkalian ideal di Subbab 9.C. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyingkirkan kasus N(α) = 1 (yaitu I = O_K).</p>
  </details>
  <details>
  <summary><h3>C. Perkalian ideal dan pemulihan faktorisasi (6)</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan peleburan dua faktorisasi berbeda dari 6 menjadi satu faktorisasi ideal prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung P_2^2 = ⟨2⟩, P_3 P_3' = ⟨3⟩, dan dekomposisi tunggal ⟨6⟩ = P_2^2 P_3 P_3'.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi IJ = ⟨{ab : a ∈ I, b ∈ J}⟩; pembangkit ⟨a, b⟩⟨c, d⟩ = ⟨ac, ad, bc, bd⟩.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>P_2 = ⟨2, 1 + √(-5)⟩, P_3 = ⟨3, 1 + √(-5)⟩, P_3' = ⟨3, 1 - √(-5)⟩; ⟨6⟩ = P_2^2 P_3 P_3'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keempat hasil kali pembangkit; temukan kombinasi bulat yang menghasilkan generator utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P_2^2 = ⟨4, 2 + 2√(-5), -4 + 2√(-5)⟩; karena (2 + 2√(-5)) - (-4 + 2√(-5)) - 4 = 2, maka P_2^2 = ⟨2⟩. Latihan: buktikan P_3 P_3' = ⟨3⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan teorema umum Dedekind tentang keunikan faktorisasi ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Inti penawar bagi Bab 4.A dan studi kasus Bab 18.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis IJ hanya sebagai {ab} tanpa mengambil jumlah berhingga dari hasil kali.</p>
  </details>
  <details>
  <summary><h3>D. Ideal prima dan indeks norma ideal</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ideal lewat banyak kelas residu di gelanggang hasil bagi O_K/I.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung N(P_2) = 2 dan N(P_3) = 3 memakai homomorfisme ke Z/mZ.</p>
  <h4>Poin bahasan</h4>
  <p>N(I) = |O_K/I|; N(⟨α⟩) = |N(α)|; N(IJ) = N(I)N(J); N(P) prima ⇒ P ideal prima.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[√(-5)] / P_2 ≅ Z/2Z (N = 2); Z[√(-5)] / P_3 ≅ Z/3Z (N = 3).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun homomorfisme surjektif φ: O_K → Z/mZ dengan ker(φ) = I; pakai Teorema Isomorfisme Pertama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: φ(a + b√(-5)) = (a + b) mod 2 adalah homomorfisme karena -5 ≡ 1 (mod 2), kernelnya tepat P_2, sehingga N(P_2) = 2. Latihan: bangun φ untuk P_3 (mod 3).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma domain Dedekind secara abstrak.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan 'norma 2' yang hilang sebagai elemen hadir kembali sebagai ideal. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira φ(a + b√(-5)) = a + b mod m berlaku untuk setiap m.</p>
  </details>
  <details>
  <summary><h3>E. Batas pengenalan ideal pada buku ini</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan agar Buku 30 tetap fokus pada kegagalan faktorisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memisahkan kompetensi dasar ideal di buku ini dari teori kelas ideal lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Masuk: definisi ideal, uji tak utama sederhana, ⟨6⟩ = P_2^2 P_3 P_3', N(I); Keluar: invers ideal pecahan, Cl(K), bukti finitness h(K).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rute lanjut: Buku 31 (unit) dan Buku 33 (Minkowski) sebelum grup kelas ideal penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan pembaca menguasai bukti elemen di Bab 3–5 sebelum mempelajari rekonsiliasi ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: memahami P_2^2 = ⟨2⟩ sudah cukup menyelesaikan misteri 6 di Z[√(-5)]. Latihan: buat peta tiga langkah rekonsiliasi ideal untuk 21 = 3·7 = (4 + √(-5))(4 - √(-5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema struktur grup abelian hingga bagi Cl(K).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 menuju tafsiran konseptual Bab 10. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke ideal pecahan tanpa menguasai bukti ketakteruraikan elemen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Tafsiran kegagalan pada aritmetika</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesiskan makna filosofis dan praktis kegagalan faktorisasi unik terhadap aritmetika dasar.</p>
  <details>
  <summary><h3>A. Mengapa Teorema Dasar Aritmetika di Z terasa istimewa</h3></summary>
  <p><strong>Catatan:</strong> Mengapresiasi sifat Z dan Z[i] setelah melihat apa yang runtuh di Z[√(-5)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan ketergantungan Teorema Dasar Aritmetika pada algoritma Euclid atau sifat PID.</p>
  <h4>Poin bahasan</h4>
  <p>Peran lema Euclid; perbedaan Z (⟨a, b⟩ = ⟨gcd(a, b)⟩) versus Z[√(-5)].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Norma |n| di Z menjamin pembagian bersisa |r| < |b| sehingga semua ideal utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan Z, Z[i], dan Z[√(-5)] dalam hal pembagian bersisa, gcd tunggal, dan ekuivalensi prima vs tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z, gcd(4, 6) = 2 = 6 - 4; di Z[√(-5)], ideal ⟨2, 1 + √(-5)⟩ tidak dapat disederhanakan ke satu generator. Latihan: tulis satu paragraf mengapa ketiadaan Bézout meruntuhkan lema Euclid.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksiomatisasi Peano bagi Z.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 1–9 kembali ke Teori Bilangan dasar. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sifat faktorisasi tunggal hanyalah akibat otomatis dari komutativitas perkalian.</p>
  </details>
  <details>
  <summary><h3>B. Konsep elemen prima versus elemen atom di dunia non-UFD</h3></summary>
  <p><strong>Catatan:</strong> Memperjelas pemisahan peran ketika sifat atomik dan sifat prima terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan elemen tak teruraikan sebagai pembangun dan ideal prima sebagai penyaring keterbagian.</p>
  <h4>Poin bahasan</h4>
  <p>Dua peran prima di Z: pembangun (atom) dan penyaring (prima); pemindahan peran kedua ke ideal di Z[√(-5)].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tak teruraikan ⇒ eksistensi faktorisasi; prima ⇒ keunikan faktorisasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali membaca istilah 'prima' di gelanggang baru, bedakan apakah maksudnya tak teruraikan, prima elemen, atau prima ideal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: angka 2 memegang peran atom di Z[√(-5)], sementara P_2 = ⟨2, 1 + √(-5)⟩ memegang peran penyaring ideal. Latihan: klasifikasikan 5 dan 1 + √(-5) menurut kedua peran tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi primer di gelanggang Noetherian umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 3.C dan Bab 9.D. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa intuisi pembagian Z secara otomatis ke gelanggang non-UFD.</p>
  </details>
  <details>
  <summary><h3>C. Ketidakberadaan FPB (gcd) di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dua elemen di Z[√(-5)] tidak selalu mempunyai gcd.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan pasangan 6 dan 2(1 + √(-5)) di Z[√(-5)] tidak memiliki gcd.</p>
  <h4>Poin bahasan</h4>
  <p>Beda pembagi persekutuan maksimal dan terbesar (gcd); pembagi bersama 2 dan 1 + √(-5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika gcd(6, 2 + 2√(-5)) = g ada, maka 4 | N(g), 6 | N(g), dan N(g) | gcd(36, 24) = 12 ⇒ N(g) = 12.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan dua pembagi bersama tak asosiasi; paksa N(g) membagi gcd norma namun habis dibagi lcm norma pembagi; dapatkan kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena a^2 + 5b^2 = 12 tak bersolusi bulat, tak ada elemen bernorma 12 sehingga gcd tidak ada. Latihan: buktikan secara ringkas a^2 + 5b^2 ≠ 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat domain GCD umum.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 10.A dan menjelaskan gagalnya algoritma Euclid. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap pasangan elemen tak nol di domain integral pasti memiliki gcd.</p>
  </details>
  <details>
  <summary><h3>D. Mengapa algoritma Euclid gagal di gelanggang non-PID</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara langsung mengapa tidak ada pembagian bersisa bernorma kecil di Z[√(-5)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan pasangan (1 + √(-5), 2) menggagalkan ketimpangan N(r) < N(β).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat Euclid N(r) < N(β); jarak kuadrat (1/2)^2 + 5(1/2)^2 = 3/2 > 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk α = 1 + √(-5) dan β = 2: N(α - 2q) = (1 - 2m)^2 + 5(1 - 2n)^2 ≥ 6 > 4 = N(β).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio α/β; cari titik kisi terdekat q; periksa apakah |u - m|^2 + |d|·|v - n|^2 ≥ 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk semua m, n ∈ Z, |1 - 2m| ≥ 1 dan |1 - 2n| ≥ 1 sehingga sisa terkecil bernorma 6 > 4. Latihan: uji rasio (1 + √(-3))/2 di Z[√(-3)] versus Z[(1 + √(-3))/2].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma norm-Euclidean untuk d > 0 (Buku 31 dan 33).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10.C dengan geometri kisi (Buku 33). Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kegagalan algoritma Euclid hanya karena fungsi norma standar belum diganti.</p>
  </details>
  <details>
  <summary><h3>E. Pelajaran metodologis untuk pemodelan matematika</h3></summary>
  <p><strong>Catatan:</strong> Menarik hikmah konseptual: selalu audit hipotesis struktur sebelum memakai teorema klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum tiga pertanyaan audit wajib setiap kali berpindah dari Z ke gelanggang baru.</p>
  <h4>Poin bahasan</h4>
  <p>Pertanyaan: (1) Apakah O_K maksimal? (2) Apa unitnya? (3) Apakah UFD atau h(K) > 1?</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada O_K berlaku: ED ⇒ PID ⇔ UFD ⇔ h(K) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ketiga pertanyaan di awal pembuktian dan siapkan alat pengganti (kongruensi/ideal) bila UFD gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pindah dari y^2 + 2 = x^3 ke y^2 + 5 = x^3 langsung memicu peringatan h = 2 pada pertanyaan ketiga. Latihan: terapkan tiga pertanyaan tersebut pada Z[√(-11)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas filsafat fondasi matematika secara umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian teoretis Bab 1–10 menuju tabel Bab 11. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan argumen Z secara refleks tanpa menuliskan asumsi struktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Tabel gelanggang dan sifatnya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan tabel acuan terverifikasi untuk gelanggang kuadrat imajiner dan riil kecil.</p>
  <details>
  <summary><h3>A. Tabel gelanggang kuadrat imajiner kecil (-25 ≤ d ≤ -1)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum bentuk O_K, unit, h(K), dan status faktorisasi untuk d bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca sifat d = -1, -2, -3, -5, -6, -7, -10, -11, -13, -14, -15, -17, -19, -21, -22, -23.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom d, d mod 4, bentuk O_K, h(K), dan status ED/PID/UFD/HFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>h=1: -1,-2,-3,-7,-11,-19; h=2: -5,-6,-10,-13,-15,-22; h=3: -23; h=4: -14,-17,-21.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan d bebas kuadrat; cek kolom O_K; baca status h sebelum menyusun bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d = -15 ≡ 1 (mod 4) memiliki O_K = Z[(1 + √(-15))/2] dan h = 2; d = -17 memiliki O_K = Z[√(-17)] dan h = 4. Latihan: daftar semua d ∈ [-20, -1] dengan h = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencantumkan daftar lengkap untuk |d| > 25.</p>
  <h4>Keterkaitan</h4>
  <p>Rujukan cepat bagi Bab 4, 7, 13, dan 14. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca d = -15 sebagai Z[√(-15)] alih-alih Z[(1 + √(-15))/2].</p>
  </details>
  <details>
  <summary><h3>B. Tabel pasangan contoh kegagalan terverifikasi</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan katalog contoh kegagalan ringkas pada delapan gelanggang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi identitas dan norma contoh kegagalan untuk d = -5, -6, -10, -13, -14, -17, -21, -23.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas: 6 (-5), 6 dan 10 (-6), 14 (-10), 14 (-13), 15 (-14), 18 (-17), 22 (-21), 8 (-23).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[√(-13)]: 14 = 2·7 = (1 + √(-13))(1 - √(-13)); Z[√(-14)]: 15 = 3·5 = (1 + √(-14))(1 - √(-14)); Z[√(-21)]: 22 = 2·11 = (1 + √(-21))(1 - √(-21)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan faktor kanan; pastikan sama dengan hasil kali kiri; tolak norma pembagi sejati.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-21)], 22 = 2·11 = (1 + √(-21))(1 - √(-21)) tak teruraikan karena a^2 + 21b^2 ≠ 2, 11. Latihan: verifikasi 25 = 5·5 = (2 + √(-21))(2 - √(-21)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan bukti tertulis lengkap di Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas koleksi contoh dari Bab 4. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin faktor komposit seperti 9 dalam 18 = 2·9 sebagai faktor tak teruraikan.</p>
  </details>
  <details>
  <summary><h3>C. Catatan kritis pada kasus 18 = 2·3·3 di Z[√(-17)]</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian menuliskan faktorisasi prima tak teruraikan, bukan parsial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengoreksi 18 = 2·9 menjadi 18 = 2·3·3 = (1 + √(-17))(1 - √(-17)) sehingga perbedaan panjang 3 vs 2 tampak jelas.</p>
  <h4>Poin bahasan</h4>
  <p>N(3) = 9 (tak teruraikan karena a^2 + 17b^2 ≠ 3), sedangkan 9 = 3·3 teruraikan; L(18) ⊇ {2, 3}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√(-17)]: 18 = 2·3·3 (panjang 3) = (1 + √(-17))(1 - √(-17)) (panjang 2), konsisten dengan h(-17) = 4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pecah setiap faktor bulat komposit menjadi prima rasional sebelum menguji ketakteruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: pembagi sejati 18 ≤ √18 < 5 adalah 2 dan 3; karena a^2 + 17b^2 ≠ 2, 3, maka 1 ± √(-17) tak teruraikan. Latihan: cek solusi bulat a^2 + 17b^2 = 9 dengan b ≠ 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas struktur lengkap ideal bernorma 2 atau 3 di Z[√(-17)].</p>
  <h4>Keterkaitan</h4>
  <p>Catatan penyempurnaan langsung bagi Subbab 11.B dan Bab 7.B. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut 2·9 sebagai faktorisasi tak teruraikan dari 18.</p>
  </details>
  <details>
  <summary><h3>D. Tabel perbandingan gelanggang kuadrat riil kecil</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pola UFD versus non-UFD untuk d > 0 bebas kuadrat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan d = 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk d ≤ 17: d = 10 dan d = 15 gagal UFD (h = 2), sementara d lainnya tetap UFD (h = 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Non-UFD riil terkecil: Z[√10] (N(ε) = -1, h = 2) dan Z[√15] (N(ε) = +1, h = 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek d mod 4 (d = 5, 13, 17 memakai Z[(1 + √d)/2]); catat nilai h dan tanda N(ε).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d = 10 dan d = 15 adalah dua nilai d > 0 terkecil yang gagal UFD. Latihan: tulis satu contoh kegagalan di Z[√10] dan satu di Z[√15].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konjektur Gauss tentang tak berhingganya d > 0 dengan h = 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 4.D ke Buku 31. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi gagal UFD di gelanggang riil sama tingginya dengan imajiner untuk |d| kecil.</p>
  </details>
  <details>
  <summary><h3>E. Panduan verifikasi manual untuk nilai d baru</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menyusun sendiri baris tabel bagi sembarang d bebas kuadrat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan alur 4 langkah diagnosis untuk d baru yang belum tercatat.</p>
  <h4>Poin bahasan</h4>
  <p>Reduksi kuadrat, cek d mod 4, cek daftar UFD, dan konstruksi contoh lewat Subbab 5.E.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Alat inti: sisa d mod 4 + persamaan norma + pembagi sejati + kongruensi mod p.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Keluarkan faktor kuadrat dari d; tetapkan O_K; periksa daftar h = 1; konstruksi contoh bila h > 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: d = -26 ≡ 2 (mod 4) ⇒ O_K = Z[√(-26)]; (1, 1) memberi N(1 + √(-26)) = 27 = 3^3 dengan panjang 3 ≠ 2. Latihan: jalankan alur untuk d = -30.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai perangkat lunak aljabar komputer seperti PARI/GP.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 menuju diagnosis kesalahan pada Bab 12. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuang faktor kuadrat sempurna dari d sebelum menganalisis O_K.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kesalahan umum gelanggang</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendokumentasikan kekeliruan konseptual dan teknis tersering saat bekerja di gelanggang bilangan.</p>
  <details>
  <summary><h3>A. Salah mengidentifikasi O_K pada d ≡ 1 (mod 4)</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti kekeliruan mengabaikan elemen setengah bulat ketika d ≡ 1 (mod 4).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi dan memperbaiki pemakaian Z[√d] untuk d = -3, -7, -15, -23.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan indeks 2; contoh palsu 4 = 2·2 = (1 + √(-3))(1 - √(-3)) di Z[√(-3)].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d ≡ 1 (mod 4), (1 + √d)/2 memenuhi x^2 - x + (1 - d)/4 = 0 ∈ Z[x].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu hitung d mod 4 di baris pertama; bila 1, wajib gunakan Z[(1 + √d)/2].</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: -3 ≡ 1 (mod 4), sehingga 1 + √(-3) = 2·((1 + √(-3))/2) di O_K. Latihan: periksa klaim palsu 'Z[√(-11)] gagal UFD karena 12 = 3·4 = (1 + √(-11))(1 - √(-11))'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat order dalam kurva eliptik CM.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 2.C dalam format diagnosis kesalahan. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis -3 mod 4 = -3 sehingga salah menganggap -3 ≢ 1 (mod 4).</p>
  </details>
  <details>
  <summary><h3>B. Menyamakan elemen tak teruraikan dengan elemen prima</h3></summary>
  <p><strong>Catatan:</strong> Menguji kebiasaan keliru memakai lema Euclid pada gelanggang non-UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan baris bukti yang diam-diam memakai sifat prima tanpa verifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kegagalan lema Euclid di Z[√(-5)]; audit kalimat 'karena p tak teruraikan dan p | xy maka p | x'.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sah: prima ⇒ tak teruraikan. Cacat (non-UFD): tak teruraikan ⇒ prima.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sorot setiap pemakaian sifat pembagian silang dan pastikan elemennya sudah terbukti prima.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: klaim '3 | (2 + √(-5))(2 - √(-5)) ⇒ 3 | (2 + √(-5))' salah di Z[√(-5)]. Latihan: audit klaim serupa untuk 5 di Z[√(-14)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas elemen primer di gelanggang non-domain.</p>
  <h4>Keterkaitan</h4>
  <p>Menautkan langsung ke Bab 3.C dan Bab 8.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap mencoret faktor tak teruraikan pada persamaan pangkat di Z[√(-5)].</p>
  </details>
  <details>
  <summary><h3>C. Lupa memeriksa nilai norma negatif pada gelanggang riil</h3></summary>
  <p><strong>Catatan:</strong> Mencegah bukti ketakteruraikan bolong ketika d > 0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memperbaiki bukti yang hanya menolak N = +k tetapi melewatkan N = -k.</p>
  <h4>Poin bahasan</h4>
  <p>Norma riil dapat negatif; faktor bernorma -2 tetap bukan unit karena |-2| = 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di Z[√10]: α = βγ ⇒ |N(α)| = |N(β)|·|N(γ)| ⇒ N(β) = ±k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu tuliskan simbol ±k atau pakai kongruensi mod p yang menolak kedua tanda sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mod 5 di Z[√10] menolak +2 ≡ 2 dan -2 ≡ 3 sekaligus karena kuadrat mod 5 hanya {0, 1, 4}. Latihan: perbaiki bukti ketakteruraikan 3 di Z[√15] untuk kedua tanda ±3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema keberadaan unit bernorma -1 (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Subbab 4.D dan Subbab 6.C. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira a^2 - db^2 = -2 mustahil karena ada tanda minus di sisi kanan.</p>
  </details>
  <details>
  <summary><h3>D. Mengira norma sama berarti saling asosiasi</h3></summary>
  <p><strong>Catatan:</strong> Membongkar asumsi salah N(α) = N(β) ⇒ α ~ β.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memberi contoh pasangan bernorma sama namun tak asosiasi di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan non-konjugat 1 + 2√(-5) dan 4 + √(-5) yang sama-sama bernorma 21.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sah: α ~ β ⇒ |N(α)| = |N(β)|. Salah: |N(α)| = |N(β)| ⇒ α ~ β.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji rasio α/β ∈ O_K (Subbab 5.A) sebelum menyatakan asosiasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (4 + √(-5))/(1 + 2√(-5)) = (14 - 7√(-5))/21 = 2/3 - (1/3)√(-5) ∉ Z[√(-5)]. Latihan: uji asosiasi 2 + √(-5) dan 2 - √(-5).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksi grup unit pada serat peta norma.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 5.A dan Subbab 6.B. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan asosiasi tanpa mengecek rasio di O_K.</p>
  </details>
  <details>
  <summary><h3>E. Menggeneralisasi satu contoh gagal menjadi klaim tanpa bukti</h3></summary>
  <p><strong>Catatan:</strong> Menjaga disiplin kuantifier saat menarik kesimpulan umum dari contoh tandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan kekuatan logis contoh tandingan (¬UFD) dari klaim universal.</p>
  <h4>Poin bahasan</h4>
  <p>Satu contoh cukup menggagalkan UFD, tetapi tak membuktikan tak ada elemen prima di Z[√(-5)].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(∃ x, ¬P(x)) ⇒ ¬(∀ x, P(x)), bukan (∀ x, ¬P(x)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kuantifier 'ada' versus 'semua' pada kalimat penutup setiap bukti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 11 tetap elemen prima di Z[√(-5)] karena (-5/11) = -1. Latihan: buktikan 11 prima di Z[√(-5)] memakai kongruensi kuadrat mod 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi lengkap semua prima split/inert/ramified.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 menuju latihan Bab 13–14. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Z[√(-5)] sama sekali tidak memuat elemen prima.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan memeriksa tak teruraikan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan rangkaian latihan bertahap menguji ketakteruraikan dan kepriman elemen.</p>
  <details>
  <summary><h3>A. Uji ketakteruraikan elemen di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Paket latihan terarah pada gelanggang acuan utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketakteruraikan 5, √(-5), 7, 1 + 2√(-5), 4 - √(-5), dan membandingkannya dengan 6 serta 10.</p>
  <h4>Poin bahasan</h4>
  <p>Norma a^2 + 5b^2; nilai terlarang 2, 3, 7; batas uji √N(α).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N(4 - √(-5)) = 21; N(2 + 3√(-5)) = 49; N(1 + 3√(-5)) = 46.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung N(α); uji hanya pembagi bulat 1 < k ≤ √N(α); faktorkan bila komposit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 + √(-5) tak teruraikan, sedangkan 10 = 2·5 teruraikan. Latihan: uji ketakteruraikan 2 + 3√(-5) (N = 49) dan 1 + 3√(-5) (N = 46).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan solusi panjang semua nomor.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Bab 3.B dan Subbab 5.D. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyebut 1 + 3√(-5) tak teruraikan tanpa menguji pembagi k = 2.</p>
  </details>
  <details>
  <summary><h3>B. Uji ketakteruraikan elemen di Z[√(-6)] dan Z[√(-14)]</h3></summary>
  <p><strong>Catatan:</strong> Memperluas ketangkasan uji norma ke d = -6 dan d = -14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji 2, 3, 5, √(-6), 2 + √(-6), dan 1 + √(-14).</p>
  <h4>Poin bahasan</h4>
  <p>Ketiadaan norma 2, 3, 5 di Z[√(-6)] dan 2, 3, 5, 7 di Z[√(-14)].</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N = a^2 + 6b^2 dan N = a^2 + 14b^2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar b dari 0 sampai ⌊√(k/|d|)⌋ untuk setiap k ≤ √N(α).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 1 + √(-14) bernorma 15 tak teruraikan karena a^2 + 14b^2 ≠ 3. Latihan: uji 2 + √(-6) (N = 10) dan 3 + √(-6) (N = 15) di Z[√(-6)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menguji gelanggang berderajat ≥ 3.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 4.C menuju latihan Bab 14. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencoba b = 1 saat menguji k = 6 atau 7 pada Z[√(-6)].</p>
  </details>
  <details>
  <summary><h3>C. Uji ketakteruraikan elemen di gelanggang riil Z[√10] dan Z[√15]</h3></summary>
  <p><strong>Catatan:</strong> Melatih argumen modulo prima untuk menolak ±k pada gelanggang riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketakteruraikan 2, 3, 4 ± √10 di Z[√10] dan 2, 5, 5 ± √15 di Z[√15].</p>
  <h4>Poin bahasan</h4>
  <p>Residu kuadratik mod 5; trik pembagian 5 pada a^2 - 15b^2 = ±5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika a^2 - 15b^2 = ±5 maka a = 5c ⇒ 5c^2 - 3b^2 = ±1 ⇒ 2b^2 ≡ ±1 (mod 5) ⇒ b^2 ≡ ±3 (mod 5), mustahil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan |N(α)|; uji k ≤ √|N(α)|; gunakan mod 5 atau turun faktor p.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: bukti ringkas di atas langsung membuktikan 5 tak teruraikan di Z[√15]. Latihan: lengkapi bukti ketakteruraikan 2 dan 5 + √15 di Z[√15].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pecahan berlanjut untuk unit fundamental.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 4.D dan Subbab 12.C. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada mod 3 yang masih meloloskan salah satu tanda dari ±5.</p>
  </details>
  <details>
  <summary><h3>D. Uji ketakteruraikan elemen setengah bulat</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketelitian paritas u ≡ v (mod 2) pada d = -15 dan d = -23.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji 2, 3, (1 + √(-15))/2, dan (3 + √(-23))/2.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan 4k = u^2 + |d|v^2 dengan u ≡ v (mod 2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N((1 + √(-15))/2) = 4; N((3 + √(-23))/2) = 8; N((1 + √(-23))/2) = 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan k dengan 4 agar perhitungan murni bulat di Z.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1 + √(-15))/2 (N = 4) tak teruraikan karena u^2 + 15v^2 = 8 tak bersolusi. Latihan: uji (3 + √(-23))/2 (N = 8) dan (1 + √(-23))/2 (N = 6).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus d > 0 kongruen 1 mod 4.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Subbab 6.E dan Bab 4.E. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pasangan (u, v) berbeda paritas ke dalam O_K.</p>
  </details>
  <details>
  <summary><h3>E. Latihan membedakan tak teruraikan yang prima vs bukan prima</h3></summary>
  <p><strong>Catatan:</strong> Menajamkan pembedaan konseptual lewat simbol Legendre (-5/p).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan status kepriman 2, 3, √(-5), 7, 11, dan 13 di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>(-5/p) = -1 ⇒ p prima di Z[√(-5)]; (-5/p) = 1 dan p tak terwakili ⇒ tak teruraikan namun bukan prima.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuadrat mod 11: {1, 3, 4, 5, 9}; -5 ≡ 6 (mod 11) bukan kuadrat ⇒ (-5/11) = -1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung (-5/p); bila -1 simpulkan prima; bila +1 cari a^2 ≡ -5 (mod p) untuk memisahkan faktor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 11 prima di Z[√(-5)], sedangkan 3 bukan prima karena (-5/3) = 1 dan 3 | (1 + √(-5))(1 - √(-5)). Latihan: uji p = 7 dan p = 13 di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan hukum resiprokusi kuadratik (lihat Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3.C dengan Rumpun 04. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan prima biasa otomatis prima di Z[√(-5)] bila (-5/p) ≠ 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan kegagalan faktorisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajak pembaca menyusun bukti lengkap kegagalan faktorisasi unik dari awal sampai akhir.</p>
  <details>
  <summary><h3>A. Membuktikan kegagalan ganda pada 14 dan 49 di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Melatih template bukti tiga tahap di luar angka 6.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan 14 = 2·7 = (3 + √(-5))(3 - √(-5)) dan 49 = 7·7 = (2 + 3√(-5))(2 - 3√(-5)).</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi hasil kali, ketakteruraikan faktor, dan ketiadaan asosiasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>N(3 ± √(-5)) = 14; N(2 ± 3√(-5)) = 49.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas √N(α) sehingga untuk 14 cukup uji k = 2 dan untuk 49 uji k = 7.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 3^2 + 5(1)^2 = 14 dan a^2 + 5b^2 ≠ 2. Latihan: lengkapi bukti penuh bagi 49 = 7·7 = (2 + 3√(-5))(2 - 3√(-5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup dekomposisi ideal prima.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan Bab 4.A–4.B dan Subbab 5.D. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'jelas berbeda' tanpa memeriksa unit {±1} dan norma.</p>
  </details>
  <details>
  <summary><h3>B. Menemukan kegagalan mandiri di Z[√(-13)] dan Z[√(-21)]</h3></summary>
  <p><strong>Catatan:</strong> Melatih konstruksi contoh dari nol memakai pasangan (a, b) kecil koprima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun contoh kegagalan di Z[√(-13)] dan Z[√(-21)].</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi (1, 1) dan (2, 1) ke a^2 + |d|b^2 lalu faktorkan di Z.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[√(-13)]: 14 = 2·7; Z[√(-21)]: 22 = 2·11 dan 25 = 5·5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih a, b koprima; hitung pq = a^2 + |d|b^2; uji ketiadaan norma p, q.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di Z[√(-21)], (2, 1) memberi 25 = 5·5 = (2 + √(-21))(2 - √(-21)) dengan a^2 + 21b^2 ≠ 5. Latihan: cari contoh kedua di Z[√(-13)] selain 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memakai perangkat lunak komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih Subbab 5.E dan Bab 11.B. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih a, b tidak koprima sehingga faktor persekutuan keluar di kedua sisi.</p>
  </details>
  <details>
  <summary><h3>C. Latihan membandingkan panjang faktorisasi pada h ≥ 3</h3></summary>
  <p><strong>Catatan:</strong> Memperdalam pemahaman non-HFD lewat perbandingan panjang r dan s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan perbedaan panjang 18 di Z[√(-17)] dan 8 di O_{Q(√(-23))}.</p>
  <h4>Poin bahasan</h4>
  <p>L(18) = {2, 3} di Z[√(-17)]; L(8) = {2, 3} di O_{Q(√(-23))}.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>18 = 2·3·3 = (1 + √(-17))(1 - √(-17)); 8 = 2·2·2 = ((3 + √(-23))/2)((3 - √(-23))/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan faktor bulat di sisi kiri berupa prima rasional; buktikan semua faktor kanan tak teruraikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: di O_{Q(√(-23))}, 6 = 2·3 punya panjang 2 vs 2, baru 8 = 2^3 memperlihatkan panjang 3 vs 2. Latihan: cari bilangan lain di O_{Q(√(-23))} berpanjang berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung elastisitas penuh supremum gelanggang.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 7.A–7.B dan Subbab 11.C. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira semua contoh kegagalan di h = 3 harus berbeda panjang.</p>
  </details>
  <details>
  <summary><h3>D. Latihan membuktikan kegagalan di Z[√10] dan Z[√15] secara lengkap</h3></summary>
  <p><strong>Catatan:</strong> Memastikan penguasaan bukti lengkap di gelanggang kuadrat riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti penuh untuk 6 di Z[√10] dan 10 di Z[√15].</p>
  <h4>Poin bahasan</h4>
  <p>Penolakan ±k lewat modulo; uji ketiadaan asosiasi lewat perbedaan |N|.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>|N(2)| = 4, |N(3)| = 9, |N(4 ± √10)| = 6 di Z[√10].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbedaan |N| untuk menolak asosiasi; pakai mod 5 untuk menolak ±2, ±3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena √6 < 3, cukup tolak ±2 mod 5 bagi 4 + √10. Latihan: lengkapi bukti untuk 10 = 2·5 = (5 + √15)(5 - √15) di Z[√15].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penulisan ulang dengan unit fundamental ε.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 4.D dan Subbab 12.C. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap 4 + √10 dan 4 - √10 asosiasi karena sama-sama bernorma 6.</p>
  </details>
  <details>
  <summary><h3>E. Latihan mengidentifikasi dan membatalkan contoh kegagalan palsu</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketajaman auditor memisahkan kegagalan asli dari semu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengaudit empat klaim campuran dan memberi putusan sah atau tidak sah.</p>
  <h4>Poin bahasan</h4>
  <p>Klaim Z[√(-3)] (4), Z[√(-5)] (12 = 2·6 = 3·4), Z[√(-5)] (9), Z[√(-7)] (8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Putusan wajib mencakup maksimalitas O_K, ketakteruraikan faktor, dan uji asosiasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek d mod 4; pecah faktor komposit; uji asosiasi via rasio/norma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 12 = 2·6 = 3·4 palsu karena 6 = 2·3 dan 4 = 2·2. Latihan: audit keempat klaim dan konversi d ≡ 1 (mod 4) ke O_K masing-masing.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengaudit gelanggang non-kuadrat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dengan keterampilan audit bukti. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima klaim kegagalan di Z[√(-3)] hanya karena perhitungannya benar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Soal cerita dua cara memfaktorkan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan kegagalan faktorisasi unik ke dalam masalah kontekstual dan dialog pemecahan soal.</p>
  <details>
  <summary><h3>A. Skenario dua tim memeriksa hasil perkalian 6 dan 21</h3></summary>
  <p><strong>Catatan:</strong> Menghadirkan konflik kognitif saat dua (atau tiga) pemecah masalah sama-sama benar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara jernih mengapa 21 = 3·7, (1 + 2√(-5))(1 - 2√(-5)), dan (4 + √(-5))(4 - √(-5)) semuanya sah.</p>
  <h4>Poin bahasan</h4>
  <p>Arbitrase tiga faktorisasi atomik; peran unit {±1}; absennya lema Euclid.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga pasangan memiliki hasil kali 21, faktor tak teruraikan, dan tak saling asosiasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Validasi perkalian; validasi ketakteruraikan; validasi ketiadaan asosiasi; simpulkan ketiganya benar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: tidak ada tim yang salah hitung pada faktorisasi 21 di Z[√(-5)]. Latihan: tulis penjelasan singkat ramah siswa SMA tentang ketiga jawaban 21.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menambahkan latar fiktif yang tidak mendukung logika matematika.</p>
  <h4>Keterkaitan</h4>
  <p>Menghidupkan contoh Bab 4.B dalam komunikasi matematis. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa salah satu tim mencari kesalahan hitung karena mengira jawaban harus tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Teka-teki pengkodean norma dan kehilangan kunci faktor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa nilai norma saja gagal memulihkan faktor asal secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendaftarkan semua kandidat elemen Z[√(-5)] yang memiliki norma 21 atau 49.</p>
  <h4>Poin bahasan</h4>
  <p>N = 441 = 21^2 = 3^2·7^2; empat pasang kandidat bernorma 21: ±(1 ± 2√(-5)) dan ±(4 ± √(-5)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan a^2 + 5b^2 = 21 memiliki 8 solusi bulat (a, b).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Faktorkan N di Z; bentuk partisi representable; enumerasi seluruh pasangan (a, b) bertanda ±.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: mengetahui N(α) = 21 tidak cukup memastikan apakah α berasal dari 1 ± 2√(-5) atau 4 ± √(-5). Latihan: daftar semua pasangan (a, b) dengan a^2 + 5b^2 = 49.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriptografi NTRU atau Ring-LWE nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 6.B dalam skenario pemecahan masalah. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan solusi dengan tanda negatif atau konjugat saat mendata kandidat.</p>
  </details>
  <details>
  <summary><h3>C. Studi kasus penyelesaian sengketa solusi persamaan Mordell</h3></summary>
  <p><strong>Catatan:</strong> Melatih penelaahan bukti y^2 + 5 = x^3 yang ditulis memakai asumsi UFD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyaring kasus y ganjil via mod 8 dan menandai celah bukti di kasus y genap.</p>
  <h4>Poin bahasan</h4>
  <p>y ganjil ⇒ y^2 + 5 ≡ 6 (mod 8) bukan kubik; y genap memerlukan gcd(3, h) = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kubik mod 8 hanya {0, 1, 3, 5, 7}, sehingga y^2 + 5 ≡ 6 (mod 8) mustahil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji mod 4 dan mod 8 terlebih dahulu sebelum melakukan pemfaktoran aljabar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: satu baris mod 8 langsung menggugurkan seluruh kasus y ganjil pada y^2 + 5 = x^3. Latihan: tentukan paritas wajib x dan y pada y^2 + 5 = x^3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyelesaikan penuh kasus y genap sebelum Bab 17.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 8.B dan menyiapkan penutup Bab 17.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memfaktorkan di Z[√(-5)] tanpa menyaring paritas lewat mod 8.</p>
  </details>
  <details>
  <summary><h3>D. Masalah pembagian berbasis 8 di O_{Q(√(-23))}</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan perbedaan banyak daun pohon faktor bagi 8.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara visual dua pohon faktor 8 yang berhenti di 3 daun dan 2 daun.</p>
  <h4>Poin bahasan</h4>
  <p>Cabang kiri 8 → 2·4 → 2·2·2 (3 daun bernorma 4); cabang kanan 8 → w·w̄ (2 daun bernorma 8).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil kali norma kedua pohon sama-sama 64 = N(8), namun cacah daun 3 ≠ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar kedua pohon berdampingan; cantumkan norma tiap daun; pastikan tak bisa dipecah lagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4·4·4 = 64 = 8·8 dengan jumlah daun berbeda. Latihan: gambar pohon faktor serupa bagi 18 di Z[√(-17)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim semua gelanggang kuadrat mempunyai pohon faktor berbeda daun.</p>
  <h4>Keterkaitan</h4>
  <p>Visualisasi konseptual dari Bab 4.E dan Bab 7.A. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jumlah daun pohon faktor selalu merupakan invarian.</p>
  </details>
  <details>
  <summary><h3>E. Merancang soal cerita orisinal tentang kegagalan UFD</h3></summary>
  <p><strong>Catatan:</strong> Membimbing pembaca menyusun soal mandiri dari gelanggang kuadrat pilihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang satu soal cerita lengkap beserta rubrik validasi tiga tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat soal baik: O_K maksimal eksplisit, angka ringkas, kunci lengkap tiga syarat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Struktur: konteks + gelanggang R + klaim + rubrik tiga langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih d bebas kuadrat di luar UFD; ambil identitas dari Bab 11.B; kemas dalam perbandingan dua solusi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: soal cerita memakai Z[√(-6)] dan 10 = 2·5 = (2 + √(-6))(2 - √(-6)). Latihan: rancang soal serupa memakai Z[√(-14)] dan 15 = 3·5 = (1 + √(-14))(1 - √(-14)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyusun perangkat ajar kurikulum sekolah penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 sebagai sintesis kreatif sebelum Bab 16. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyebutkan gelanggang mana yang berlaku sehingga soal menjadi ambigu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Menaksir akibat kegagalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi kuantitatif mengenai frekuensi dan pertumbuhan dampak kegagalan faktorisasi.</p>
  <details>
  <summary><h3>A. Menaksir kemunculan faktorisasi ganda di Z[√(-5)] hingga M</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelipatan generator kegagalan minimal 6, 9, 14, 21 di bawah 50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi bilangan bulat m ≤ 50 yang gagal tunggal di Z[√(-5)] dan mengecualikan kasus seperti 15.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat kelipatan k·m; pengecekan khusus 15 karena a^2 + 5b^2 = 15 tak bersolusi bulat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Generator awal: 6, 9, 14, 21; m = 15 tidak menghasilkan faktorisasi kedua di Z[√(-5)].</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan kelipatan generator ≤ M; uji angka campuran seperti 15 agar tak salah hitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 15 hanya memiliki satu faktorisasi atomik di Z[√(-5)], yaitu 15 = 3·√(-5)·(-√(-5)) (sebab 5 = -(√(-5))^2 teruraikan), karena a^2 + 5b^2 ≠ 15. Latihan: uji apakah 18, 20, dan 24 gagal tunggal di Z[√(-5)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan densitas asimtotik eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 6.D. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setiap kelipatan 3 di Z[√(-5)] pasti memiliki dua faktorisasi berbeda.</p>
  </details>
  <details>
  <summary><h3>B. Pertumbuhan bilangan kelas h(K) seiring |d| membesar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fakta klasik Heilbronn–Siegel bahwa h(Q(√d)) → ∞ saat d → -∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan jarangnya gelanggang UFD di antara lapangan kuadrat imajiner.</p>
  <h4>Poin bahasan</h4>
  <p>Batas maksimal h = 1 di |d| = 163 (9 lapangan) dan h = 2 di |d| = 427 (18 lapangan).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk d < -427 bebas kuadrat, O_{Q(√d)} dipastikan gagal UFD dan gagal HFD.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan batas 163 dan 427 untuk memperkirakan kegagalan tanpa menghitung dari nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk d = -503, dipastikan h ≥ 3 tanpa komputasi. Latihan: bandingkan kepastian kegagalan UFD pada d = -163 dan d = -167.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Heilbronn–Siegel.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas tabel Bab 11.A ke skala asimtotik. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira UFD hanya sesekali gagal untuk nilai d khusus.</p>
  </details>
  <details>
  <summary><h3>C. Menaksir rasio panjang maksimum pada pangkat elemen</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan jurang panjang faktorisasi saat elemen non-HFD dipangkatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung batas bawah selisih panjang dan rasio ρ(α^n) untuk n = 2, 5, 10 di O_{Q(√(-23))}.</p>
  <h4>Poin bahasan</h4>
  <p>Pertumbuhan linier (b - a)n versus kestabilan rasio b/a.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 8^n di O_{Q(√(-23))}: selisih panjang ≥ n, rasio ≥ 3/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan panjang terpendek (a) dan terpanjang (b) dengan n lalu kurangkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 8^6 memiliki faktorisasi panjang 12 dan 18 (selisih 6). Latihan: hitung batas bawah selisih panjang bagi 18^5 di Z[√(-17)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung seluruh nilai antara dalam L(8^n).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 7.D. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rasio ρ(8^n) ikut tumbuh tak terbatas seperti selisih mutlaknya.</p>
  </details>
  <details>
  <summary><h3>D. Perkiraan biaya verifikasi manual ketika d membesar</h3></summary>
  <p><strong>Catatan:</strong> Menilai batas kepraktisan enumerasi langsung terhadap penyaringan modulo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan jumlah iterasi b ∈ [0, ⌊√(k/|d|)⌋] terhadap penyaringan mod 5.</p>
  <h4>Poin bahasan</h4>
  <p>Beban O(√(k/|d|)); penyaringan mod 5 menghilangkan kasus k ≡ 2, 3 (mod 5) dalam 1 langkah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>k = 1000, d = -5 ⇒ 14 iterasi; k = 10^6, d = -5 ⇒ 447 iterasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ⌊√(k/|d|)⌋; saring dulu lewat kongruensi pembagi prima d sebelum enumerasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: k = 1002 ≡ 2 (mod 5) ditolak seketika di Z[√(-5)] tanpa satu pun iterasi b. Latihan: bandingkan iterasi mentah vs mod 5 untuk k = 1002.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma faktorisasi ideal sub-eksponensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6.C ke efisiensi hitung praktis. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan enumerasi b tanpa menyaring k modulo pembagi prima d.</p>
  </details>
  <details>
  <summary><h3>E. Menaksir proporsi prima rasional yang gagal tetap prima</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan simbol Legendre (-5/p) dengan nasib prima p ≤ 50 di Z[√(-5)].</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengelompokkan prima ganjil p ≤ 50 ke kelas inert, ramified, split-utama, dan split-tak utama.</p>
  <h4>Poin bahasan</h4>
  <p>p = 5 ramified; p ≡ 11, 13, 17, 19 (mod 20) inert; p ≡ 1, 9 split-utama; p ≡ 3, 7 split-tak utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari 14 prima ganjil ≤ 50: inert 6, split-utama 2, split-tak utama 5, ramified 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p mod 20 lalu kelompokkan dan hitung proporsi masing-masing kelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 dari 14 prima ganjil ≤ 50 (3, 7, 23, 43, 47) terpecah menjadi ideal tak utama. Latihan: klasifikasikan p = 53, 59, 61, 67 mod 20.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Densitas Chebotarev.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 13.E ke prediksi frekuensi kegagalan. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan p split di ideal dengan p terwakili oleh a^2 + 5b^2.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Gelanggang dan persamaan Diophantine</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan seluruh perangkat buku untuk menyelesaikan dan membandingkan persamaan Diophantine klasik.</p>
  <details>
  <summary><h3>A. Syarat aman pemakaian gcd(n, h(K)) = 1 pada grup kelas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kapan argumen pangkat ke-n pulih kembali lewat ideal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa gcd(3, 2) = 1 menyelamatkan argumen pangkat tiga di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>Di Cl(K), [I]^n = 1 dan gcd(n, h) = 1 memaksa [I] = 1 sehingga I utama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Z[√(-5)] (h = 2): aman untuk n = 3 (gcd = 1), gagal untuk n = 2 (gcd = 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat h(K) dan eksponen n; uji gcd(n, h(K)) sebelum menerapkan argumen ideal pangkat ke-n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: y^2 + 5 = x^3 aman (gcd(3, 2) = 1), sedangkan y^2 + 23 = x^3 berisiko (gcd(3, 3) = 3). Latihan: uji syarat ini untuk y^2 + 14 = x^3 dan y^2 + 14 = x^5 (h = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan Teorema Lagrange pada grup kelas ideal penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 8.B. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira h(K) > 1 otomatis melumpuhkan metode pemfaktoran untuk semua eksponen n.</p>
  </details>
  <details>
  <summary><h3>B. Menyelesaikan y^2 + 5 = x^3 dengan ideal dan kongruensi</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan bukti ketiadaan solusi bulat y^2 + 5 = x^3 yang tertunda sejak Bab 8.B.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggabungkan mod 8 (y ganjil) dan gcd(3, 2) = 1 (y genap) untuk membuktikan tak ada solusi bulat.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus y ganjil gugur via mod 8; y genap memberi y + √(-5) = ±(a + b√(-5))^3 ⇒ b(3a^2 - 5b^2) = 1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>b = 1 ⇒ 3a^2 = 6 (a^2 = 2, gagal); b = -1 ⇒ 3a^2 = 4 (gagal di Z).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Singkirkan y ganjil mod 8; pastikan ideal koprima untuk y genap; pakai gcd(3, 2) = 1; selesaikan bagian imajiner.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kedua kasus b = ±1 langsung gagal menghasilkan a bulat. Latihan: tulis alur serupa bagi y^2 + 13 = x^3 (h(-13) = 2).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas metode kurva eliptik untuk y^2 + 5 = x^3.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup masalah terbuka Bab 8.B dan Bab 15.C. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan kasus unit -1 saat menyamakan ideal utama pangkat tiga.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan y^2 + c = x^3 untuk c = 1, 2, 5, 6 dibandingkan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan keempat persamaan Mordell dalam satu peta perbandingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan O_K, h(K), unit, dan solusi bulat untuk c = 1, 2, 5, 6.</p>
  <h4>Poin bahasan</h4>
  <p>c = 1: (1, 0); c = 2: (3, ±5); c = 5: kosong; c = 6: kosong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk c = 6 (y ganjil): b(3a^2 - 6b^2) = 1 ⇒ 3 | 1 (kontradiksi langsung!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun matriks (c, O_K, h, gcd(3, h), persamaan b, solusi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: untuk c = 6, faktor 3 pada ruas kiri langsung menggugurkan persamaan b(3a^2 - 6b^2) = 1. Latihan: gugurkan y genap pada y^2 + 6 = x^3 memakai mod 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel solusi Mordell untuk c > 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 8 dan Subbab 17.A–17.B. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji apakah 2 atau 3 membagi x sebelum menyatakan ideal koprima.</p>
  </details>
  <details>
  <summary><h3>D. Hubungan ke persamaan Pell dan gelanggang kuadrat riil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana unit gelanggang kuadrat riil membangkitkan tak hingga solusi persamaan norma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun solusi baru x^2 - 10y^2 = 6 dari (4, 1) memakai ε = 3 + √10.</p>
  <h4>Poin bahasan</h4>
  <p>Perkalian dengan ε^{2k} mempertahankan tanda norma +6 karena N(ε^2) = (-1)^2 = +1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>(4 + √10)(3 + √10)^2 = 136 + 43√10; 136^2 - 10·43^2 = 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil solusi awal α_0; kalikan ε^2 (bila N(ε) = -1); baca pasangan (x, y) baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: dari (4, 1) diperoleh (136, 43) yang tetap bernorma 6. Latihan: kalikan (4 - √10) dengan ε^2 dan cek normanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma pecahan berlanjut untuk mencari ε (Buku 31).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan langsung dari Buku 30 ke Buku 31. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan solusi N = +6 dengan ε^1 sehingga tandanya berubah menjadi -6.</p>
  </details>
  <details>
  <summary><h3>E. Perspektif ke Teorema Terakhir Fermat dan kasus reguler Kummer</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kembali kegagalan UFD ke pemicu historis abad ke-19.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan gagal UFD di Z[ζ_p] (mulai p = 23) dari prima tak reguler (mulai p = 37).</p>
  <h4>Poin bahasan</h4>
  <p>Analogi gcd(3, h) = 1 dengan syarat Kummer p ∤ h(Q(ζ_p)).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>p = 23 masih reguler karena h(Q(ζ_23)) = 3 dan 23 ∤ 3; prima tak reguler pertama p = 37.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan syarat p ∤ h dengan prinsip Subbab 17.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: meski Z[ζ_23] bukan UFD, metode ideal Kummer tetap berhasil pada p = 23. Latihan: jelaskan perbedaan 'bukan UFD' dan 'tak reguler' untuk p = 23.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti Wiles–Taylor (1995).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 2.F dan Subbab 17.A menjadi busur historis utuh. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Keliru menyebut p = 23 sebagai prima tak reguler pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Kajian kasus kegagalan pada gelanggang akar lima negatif</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh perjalanan buku melalui monografi mini pada gelanggang Z[√(-5)].</p>
  <details>
  <summary><h3>A. Arsitektur lengkap gelanggang Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan semua profil dasar Z[√(-5)] dalam satu lembar terverifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum basis, unit, norma, h = 2, disc(K) = -20, dan status ED/PID/UFD/HFD.</p>
  <h4>Poin bahasan</h4>
  <p>O_K = Z[√(-5)]; unit {±1}; N = a^2 + 5b^2; bukan ED/PID/UFD, tetapi HFD.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>disc(K) = -20; O_K^× = {±1}; h(K) = 2; ρ(O_K) = 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel lima dimensi (basis, unit, norma, keterbagian, kelas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: seluruh contoh 6, 9, 14, 21, 49 di Z[√(-5)] tetap berpanjang 2. Latihan: buat profil lima dimensi serupa bagi Z[√(-6)].</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang bukti O_K untuk d ≡ 3 (mod 4).</p>
  <h4>Keterkaitan</h4>
  <p>Menarik bersama Bab 1, 2, 7, dan 11. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan parameter d = -5 dengan diskriminan lapangan disc(K) = -20.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi penuh faktorisasi 6 dan 21 di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan faktorisasi elemen dan ideal prima dari 6 dan 21.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendemonstrasikan ⟨6⟩ = P_2^2 P_3 P_3' dan ⟨21⟩ = P_3 P_3' P_7 P_7'.</p>
  <h4>Poin bahasan</h4>
  <p>P_2 = ⟨2, 1 + √(-5)⟩, P_3 = ⟨3, 1 + √(-5)⟩, P_3' = ⟨3, 1 - √(-5)⟩, P_7 = ⟨7, 3 + √(-5)⟩, P_7' = ⟨7, 3 - √(-5)⟩.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>⟨4 + √(-5)⟩ = P_3 P_7' dan ⟨1 + 2√(-5)⟩ = P_3' P_7'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kongruensi √(-5) modulo masing-masing ideal prima untuk menentukan pasangan tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: karena √(-5) ≡ 1 mod P_3' dan √(-5) ≡ 3 mod P_7', maka 1 + 2√(-5) ≡ 0 di keduanya sehingga ⟨1 + 2√(-5)⟩ = P_3' P_7'. Latihan: tentukan pasangan ideal prima bagi ⟨1 - 2√(-5)⟩.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung kelas ideal semua prima ≤ 100.</p>
  <h4>Keterkaitan</h4>
  <p>Menggenapkan Bab 4.A–4.B dan Bab 9.C. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis pasangan P_3 P_7 secara tebakan tanpa uji kongruensi pembangkit.</p>
  </details>
  <details>
  <summary><h3>C. Uji kegagalan algoritma Euclid dan gcd pada Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan bukti gagalnya pembagian bersisa dan gcd berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum pasangan (1 + √(-5), 2) dan (6, 2 + 2√(-5)) di Z[√(-5)].</p>
  <h4>Poin bahasan</h4>
  <p>min_q N(1 + √(-5) - 2q) = 6 > 4; tidak ada elemen bernorma 12 untuk gcd.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>a^2 + 5b^2 ≠ 12; |1 - 2m|^2 + 5|1 - 2n|^2 ≥ 1 + 5 = 6.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi dua baris aljabar untuk merangkum kedua kegagalan sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: kedua sifat paling mendasar Z (pembagian bersisa dan gcd) runtuh di Z[√(-5)]. Latihan: cari pasangan lain tanpa gcd memakai 21 dan 3(4 + √(-5)).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas norm-Euclidean untuk gelanggang lain.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 10 ke dalam studi kasus Z[√(-5)]. Sumber: Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991), An Introduction to the Theory of Numbers (Ed. 5), Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 1 - 2m dapat bernilai 0 untuk suatu m bulat.</p>
  </details>
  <details>
  <summary><h3>D. Perilaku prima rasional dan bentuk kuadrat di Z[√(-5)]</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan nasib prima mod 20 dengan dua kelas bentuk kuadrat diskriminan -20.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan prima p ≡ 1, 9 (mod 20) dengan x^2 + 5y^2 dan p ≡ 3, 7 (mod 20) dengan 2x^2 + 2xy + 3y^2.</p>
  <h4>Poin bahasan</h4>
  <p>p = 29 = 3^2 + 5·2^2; p = 41 = 6^2 + 5·1^2; p = 23 = 2(2)^2 + 2(2)(-3) + 3(-3)^2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>x^2 + 5y^2 (kelas utama) versus 2x^2 + 2xy + 3y^2 (kelas non-utama).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung p mod 20 lalu pilih bentuk kuadrat yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 23 ≡ 3 (mod 20) diwakili oleh 2(2)^2 + 2(2)(-3) + 3(-3)^2 = 8 - 12 + 27 = 23. Latihan: nyatakan p = 43 dalam 2x^2 + 2xy + 3y^2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan karakterisasi modulo 20 via hukum resiprokusi (Rumpun 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Subbab 8.E dan Subbab 16.E. Sumber: Ireland, K., &amp; Rosen, M. (1990), A Classical Introduction to Modern Number Theory (Ed. 2), Bab 1 &amp; Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda berlawanan x dan y saat menguji bentuk 2x^2 + 2xy + 3y^2.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi menyeluruh dan jembatan ke Buku 31–33</h3></summary>
  <p><strong>Catatan:</strong> Menutup Buku 30 dan menautkannya ke kelanjutan Rumpun 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum transisi dari kegagalan UFD menuju unit (Buku 31), F_q[x] (Buku 32), dan Minkowski (Buku 33).</p>
  <h4>Poin bahasan</h4>
  <p>Peta Rumpun 07: Z[i] (29) → kegagalan UFD (30) → lapangan kuadrat &amp; unit (31) → polinomial F_q[x] (32) → Minkowski (33).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesiapan lulus: mampu membuktikan satu kegagalan UFD lengkap dan menjelaskan ⟨6⟩ = P_2^2 P_3 P_3'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji diri pada tiga kompetensi inti sebelum berpindah ke Buku 31.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: setelah memahami kegagalan UFD di Z[√(-5)], tantangan berikutnya di Buku 31 adalah mengendalikan tak hingga unit pada Z[√10]. Latihan: tulis refleksi perbandingan peran norma di Buku 29, 30, dan 31.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang daftar bab Buku 31–33.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan seluruh Buku 30 secara utuh. Sumber: Stewart, I., &amp; Tall, D. (2016), Algebraic Number Theory and Fermat's Last Theorem (Ed. 4), Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat ke teori kelas lanjut tanpa menguasai pembedaan gagal UFD versus tak hingga unit.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Ireland, K., &amp; Rosen, M. (1990). <em>A Classical Introduction to Modern Number Theory</em> (Edisi ke-2, Graduate Texts in Mathematics Vol. 84). New York: Springer. ISBN 978-1-4419-3094-1. DOI: 10.1007/978-1-4757-2103-4.</li>
  <li>Niven, I., Zuckerman, H. S., &amp; Montgomery, H. L. (1991). <em>An Introduction to the Theory of Numbers</em> (Edisi ke-5). New York: Wiley.</li>
  <li>Stewart, I., &amp; Tall, D. (2016). <em>Algebraic Number Theory and Fermat's Last Theorem</em> (Edisi ke-4). Boca Raton: CRC Press. ISBN 978-1-4987-3839-2.</li>
</ul>
