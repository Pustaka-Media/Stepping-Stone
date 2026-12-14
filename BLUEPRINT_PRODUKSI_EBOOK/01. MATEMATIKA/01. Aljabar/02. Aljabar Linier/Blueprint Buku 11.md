<h1>Nilai Eigen dan Diagonalisasi: Spektrum Matriks dan Bentuk Kanonik</h1>
<h2>Daftar Bab Buku 11</h2>
<p><strong>Batas Cakupan buku:</strong> Buku ini membahas nilai eigen, polinomial karakteristik, ruang eigen, keserupaan, diagonalisasi, spektrum real dan kompleks, pangkat matriks, subruang invariant, operator nilpoten, vektor eigen tergeneralisasi, bentuk kanonik Jordan, teorema Cayley–Hamilton, polinomial minimal, hasil kali dalam kompleks dan adjoint, teorema spektral simetris/Hermitian, serta bentuk kuadrat. Dasar matriks/determinan (Buku 08), ruang vektor dan transformasi linear (Buku 09), serta bilangan kompleks (Buku 10) menjadi prasyarat.</p>
<details>
<summary><h2>Bab 1: Nilai eigen sebagai arah yang dipertahankan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai konsep kernel dan peta dari Buku 09 untuk merumuskan pertanyaan spektral. Fokusnya adalah mengenali vektor yang arah garisnya dipertahankan oleh suatu operator, memahami ruang eigen, dan membedakan sifat operator dari pilihan koordinatnya. Nilai eigen dapat bernilai nol, dan vektor eigen dapat dikalikan skalar tak nol tanpa mengubah nilai eigennya.</p>
<details>
<summary><h3>A. Definisi nilai dan vektor eigen</h3></summary>
<p><strong>Catatan:</strong> Syarat v ≠ 0 wajib karena v = 0 memenuhi Av = λv untuk setiap skalar λ, sehingga tidak dapat menentukan nilai eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa apakah suatu skalar dan vektor tak nol memenuhi persamaan eigen.</p>
<h4>Poin bahasan</h4>
<p>Nilai eigen mengukur faktor skala pada vektor yang arahnya dipertahankan operator. Vektor eigen harus tak nol dan berada pada ruang yang menjadi domain sekaligus kodomain operator.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk T: V → V, λ ∈ 𝔽 adalah nilai eigen jika T(v) = λv untuk suatu v ∈ V dengan v ≠ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih v tak nol dan dugaan λ, hitung T(v), lalu bandingkan dengan λv. Pasangan tersebut memenuhi persamaan eigen tepat ketika kedua hasil sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1,2],[0,4]], v = (1,0)ᵀ, dan λ = 1. Langkah 1: Hitung Av = (1,0)ᵀ. Langkah 2: Hitung λv = (1,0)ᵀ. Hasil akhir: Av = λv dan v ≠ 0, jadi λ nilai eigen. Verifikasi: kedua komponen sama. Latihan: uji apakah (0,1)ᵀ vektor eigen A.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan ini mencakup operator pada ruang yang sama dan medan skalar yang dinyatakan; tidak membahas pencarian semua nilai eigen.</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar untuk menulis ruang eigen sebagai kernel pada subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1.</p>
</details>
<details>
<summary><h3>B. Kernel bergeser sebagai ruang eigen</h3></summary>
<p><strong>Catatan:</strong> Himpunan semua vektor eigen untuk λ saja tidak memuat nol, sehingga bukan ruang vektor. Ruang eigen memasukkan nol melalui kernel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ruang eigen sebagai kernel dan membedakannya dari vektor eigen.</p>
<h4>Poin bahasan</h4>
<p>Persamaan eigen dapat ditulis ulang sebagai sistem homogen dengan menggeser operator sebesar λI. Kernel hasil pergeseran memuat nol, sedangkan vektor eigen adalah anggota kernel yang tak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang eigen untuk λ ialah Eλ = ker(T − λI); λ nilai eigen tepat ketika Eλ ≠ {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk matriks T − λI, selesaikan sistem homogen (T − λI)v = 0, lalu nyatakan kernel dengan basis. Vektor eigennya ialah semua anggota kernel selain nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[3,0],[1,3]] dan λ = 3. Langkah 1: A − 3I = [[0,0],[1,0]]. Langkah 2: Sistemnya memberi x = 0, sedangkan y bebas. Hasil akhir: E₃ = span{(0,1)ᵀ}. Verifikasi: A(0,1)ᵀ = 3(0,1)ᵀ. Latihan: tentukan E₄ untuk matriks yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menentukan ruang eigen untuk λ yang diberikan; penghitungan akar polinom karakteristik dibahas pada bab berikutnya.</p>
<h4>Keterkaitan</h4>
<p>Deskripsi kernel memberi prosedur untuk mencari basis ruang eigen pada Bab 3A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>C. Nol sebagai nilai eigen</h3></summary>
<p><strong>Catatan:</strong> Nilai eigen nol sah dan dapat memiliki ruang eigen tak nol. Keberadaannya menunjukkan bahwa operator persegi tidak dapat dibalik, tetapi tidak dengan sendirinya menentukan apakah operator dapat didiagonalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan kesetaraan nilai eigen nol dan ketakterbalikan matriks persegi.</p>
<h4>Poin bahasan</h4>
<p>Persamaan untuk nilai eigen nol menyatakan bahwa suatu vektor tak nol dipetakan ke nol. Hal itu setara dengan kernel tak trivial dan, untuk matriks persegi, setara pula dengan determinan nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ 𝔽ⁿˣⁿ, 0 nilai eigen ⇔ ker A ≠ {0} ⇔ det A = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan Av = 0 dengan v ≠ 0 untuk menguji nilai eigen nol. Hubungkan kernel tak trivial dengan ketakterbalikan dan determinan matriks persegi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[0,0],[0,5]]. Langkah 1: A(1,0)ᵀ = (0,0)ᵀ, sehingga 0 nilai eigen. Langkah 2: det A = 0 × 5 = 0. Hasil akhir: A singular dan ker A = span{(1,0)ᵀ}. Verifikasi: tidak ada invers karena kernel tak trivial. Latihan: tentukan kernel dan nilai eigen dari B = [[0,3],[0,0]].</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan ini berlaku bagi matriks persegi berukuran hingga; tidak menyatakan bahwa setiap matriks singular dapat didiagonalkan.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini menghubungkan spektrum dengan sifat dapat dibalik yang digunakan pada Bab 6E. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1.</p>
</details>
<details>
<summary><h3>D. Operator dan matriks representasi</h3></summary>
<p><strong>Catatan:</strong> Nilai dan vektor eigen adalah sifat operator. Matriks representasi bergantung pada basis, tetapi perubahan koordinat yang konsisten mempertahankan persamaan eigen dan spektrum.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan persamaan eigen operator ke koordinat pada basis yang sama.</p>
<h4>Poin bahasan</h4>
<p>Koordinat vektor dan matriks operator harus memakai basis yang konsisten. Peta koordinat yang bijektif mempertahankan kesetaraan antara T(v) = λv dan persamaan matriksnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk basis B, [T(v)]B = [T]B[v]B; maka T(v) = λv ⇔ [T]B[v]B = λ[v]B.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan peta koordinat pada kedua sisi persamaan eigen, lalu gunakan linearitasnya. Karena peta itu bijektif, v ≠ 0 setara dengan [v]B ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pada P₁, tetapkan T(a + bt) = 4a + 2bt dan B = (1,t). Langkah 1: T(1) = 4 dan T(t) = 2t. Langkah 2: [T]B = [[4,0],[0,2]]. Hasil akhir: 1 dan t adalah vektor eigen dengan nilai 4 dan 2. Verifikasi: masing-masing memenuhi persamaan koordinat. Latihan: untuk S(a + bt) = 3a + (a − 2b)t pada basis B = (1,t), tulis [S]B dan uji vektor eigennya.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan koordinat memakai basis yang sama untuk domain dan kodomain; perubahan basis pada dua ruang berbeda tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Kesetaraan matriks representasi melalui perubahan basis mendasari keserupaan pada Bab 5B. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.4; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1.</p>
</details>
<details>
<summary><h3>E. Skala vektor eigen dan makna arah</h3></summary>
<p><strong>Catatan:</strong> Setiap kelipatan skalar tak nol dari vektor eigen tetap merupakan vektor eigen untuk nilai yang sama. Banyaknya vektor eigen karena itu tidak sama dengan banyaknya arah atau banyaknya vektor bebas linear.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa skala tak nol mengubah vektor, tetapi tidak mengubah nilai eigennya.</p>
<h4>Poin bahasan</h4>
<p>Linearitas operator menjamin bahwa kelipatan tak nol dari vektor eigen tetap menjadi vektor eigen. Penjumlahan vektor eigen tidak selalu mempertahankan sifat itu, terutama jika nilai eigennya berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Av = λv dan c ∈ 𝔽 dengan c ≠ 0, maka A(cv) = λ(cv); semua kelipatan itu berada dalam Eλ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalikan persamaan Av = λv dengan c, gunakan linearitas A, lalu pastikan cv tetap tak nol. Hasilnya menunjukkan nilai eigen yang sama tanpa mengubah arah garis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[4,1],[0,4]], v = (1,0)ᵀ, dan c = −3. Langkah 1: Av = (4,0)ᵀ = 4v. Langkah 2: A(cv) = A(−3,0)ᵀ = (−12,0)ᵀ. Hasil akhir: cv vektor eigen untuk λ = 4. Verifikasi: 4cv = (−12,0)ᵀ. Latihan: uji apakah (0,1)ᵀ eigen A.</p>
<h4>Batas Cakupan</h4>
<p>Skala harus tak nol; jumlah vektor eigen dan independensi antar-ruang eigen tidak ditentukan hanya oleh aturan ini.</p>
<h4>Keterkaitan</h4>
<p>Sifat skala ini membantu memahami ruang eigen dan menjadi dasar kajian independensi pada Bab 4B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Polinomial karakteristik dan pencarian spektrum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan determinan dengan pencarian nilai eigen, sambil menjaga konsistensi medan skalar, konvensi tanda, dan multiplisitas akar. Polinomial karakteristik memberikan spektrum beserta banyaknya akar, tetapi tidak dengan sendirinya menentukan dimensi ruang eigen atau menjamin diagonalisasi.</p>
<details>
<summary><h3>A. Konvensi monik det(tI−A)</h3></summary>
<p><strong>Catatan:</strong> Gunakan konvensi monik det(tI−A) secara konsisten saat membandingkan polinomial karakteristik dan polinomial minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung polinomial karakteristik monik dan memeriksa tanda koefisiennya secara konsisten.</p>
<h4>Poin bahasan</h4>
<p>Polinomial karakteristik mengodekan akar yang menjadi nilai eigen dan berderajat sama dengan ukuran matriks. Konvensi det(tI−A) menghasilkan polinomial monik, sehingga tanda koefisiennya perlu dijaga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ 𝔽ⁿˣⁿ, polinomial karakteristiknya ialah χ_A(t)=det(tI−A); polinomial ini monik berderajat n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk tI−A terlebih dahulu, hitung determinannya dengan ekspansi atau aturan yang sesuai, lalu periksa bahwa koefisien tⁿ adalah 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[1,2;0,4]. Langkah 1: tI−A=[t−1,−2;0,t−4]. Langkah 2: χ_A(t)=(t−1)(t−4)=t²−5t+4. Hasil akhir: polinomial karakteristik monik itu berakar 1 dan 4. Verifikasi: koefisien t² adalah 1 dan χ_A(0)=det(−A)=4. Latihan: hitung χ_B(t) untuk B=[2,1;0,−3] dengan konvensi yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Konvensi det(A−tI) memberi faktor (−1)ⁿ; akar tetap sama, tetapi koefisiennya tidak boleh dicampur.</p>
<h4>Keterkaitan</h4>
<p>Konvensi ini menjadi dasar pencarian spektrum pada subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2.</p>
</details>
<details>
<summary><h3>B. Akar karakteristik tepat nilai eigen</h3></summary>
<p><strong>Catatan:</strong> Persamaan determinan menentukan kandidat nilai eigen; vektor eigen harus dicari dari kernel matriks yang bergeser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa akar karakteristik tepat merupakan nilai eigen pada medan yang dipilih.</p>
<h4>Poin bahasan</h4>
<p>Nilai λ menjadi nilai eigen tepat ketika matriks λI−A singular. Kesetaraan ini menghubungkan determinan nol dengan adanya vektor tak nol di kernel.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk λ ∈ 𝔽, λ nilai eigen A jika dan hanya jika det(λI−A)=0, setara dengan ker(λI−A) ≠ {0}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uji χ_A(λ)=0, gunakan kesetaraan determinan nol dan kesingularan, lalu cari ker(A−λI) untuk memperoleh vektor eigen tak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[0,1;−2,3]. Langkah 1: χ_A(t)=det([t,−1;2,t−3])=t²−3t+2. Langkah 2: χ_A(1)=0 dan (A−I)[1,1]ᵀ=[0,0]ᵀ. Hasil akhir: 1 nilai eigen dengan vektor eigen [1,1]ᵀ. Verifikasi: vektor itu tak nol. Latihan: tentukan nilai eigen dan satu vektor eigen untuk λ=2.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan berlaku pada medan skalar yang dipilih; akar di ekstensi medan belum tentu nilai eigen di 𝔽.</p>
<h4>Keterkaitan</h4>
<p>Setelah nilai eigen ditemukan, kernel terkait menentukan ruang eigennya. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.A; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1.</p>
</details>
<details>
<summary><h3>C. Koefisien trace dan determinan</h3></summary>
<p><strong>Catatan:</strong> Trace dan determinan memberi informasi penting tentang nilai eigen, tetapi umumnya tidak cukup untuk menentukan matriks hingga keserupaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghubungkan koefisien polinomial karakteristik dengan trace dan determinan beserta multiplisitasnya.</p>
<h4>Poin bahasan</h4>
<p>Koefisien utama setelah suku monik berkaitan dengan trace, sedangkan suku konstanta berkaitan dengan determinan. Hubungan nilai eigen berlaku dengan menghitung setiap akar sesuai multiplisitas aljabarnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika χ_A terurai di ℂ dengan akar λ₁,…,λₙ, maka Σλⱼ=tr(A) dan Πλⱼ=det(A), termasuk multiplisitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan χ_A secara lengkap, hitung jumlah dan hasil kali akar dengan pengulangan, lalu cocokkan hasilnya dengan trace dan determinan matriks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: C=[1,0,0;0,2,0;0,0,4]. Langkah 1: χ_C(t)=(t−1)(t−2)(t−4). Langkah 2: jumlah akar 1+2+4=7 dan hasil kalinya 1·2·4=8. Hasil akhir: tr(C)=7 dan det(C)=8. Verifikasi: jumlah entri diagonal 7, sedangkan determinan matriks diagonal ialah 8. Latihan: periksa kedua hubungan untuk diag(−1,3,5).</p>
<h4>Batas Cakupan</h4>
<p>Hubungan ini tidak menentukan vektor eigen atau keserupaan; jumlah akar dihitung di medan pemisah dengan multiplisitas.</p>
<h4>Keterkaitan</h4>
<p>Koefisien tersebut membantu memeriksa hasil faktorisasi, tetapi diagonalisasi memerlukan pemeriksaan tambahan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1.</p>
</details>
<details>
<summary><h3>D. Matriks segitiga dan diagonal</h3></summary>
<p><strong>Catatan:</strong> Bentuk segitiga mempermudah pembacaan akar, tetapi tidak serta-merta menjamin bahwa matriks memiliki basis eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan nilai eigen matriks segitiga dari entri diagonalnya dan menghitung pengulangannya.</p>
<h4>Poin bahasan</h4>
<p>Determinan matriks segitiga adalah hasil kali entri diagonalnya, sehingga χ_A dapat langsung difaktorkan. Entri di luar diagonal tidak mengubah akar tersebut, tetapi dapat memengaruhi banyaknya vektor eigen bebas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A segitiga dengan entri diagonal aⱼⱼ, maka χ_A(t)=Πⱼ(t−aⱼⱼ); setiap entri dihitung sesuai pengulangannya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa matriks segitiga, tulis faktor t−aⱼⱼ untuk setiap entri diagonal, lalu baca nilai eigen dan multiplisitas aljabarnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: D=[3,1,0;0,−1,2;0,0,3]. Langkah 1: D segitiga atas, sehingga χ_D(t)=(t−3)(t+1)(t−3). Langkah 2: baca akar 3, −1, dan 3. Hasil akhir: nilai eigen 3 bermultiplisitas aljabar 2, sedangkan −1 bermultiplisitas 1. Verifikasi: derajat faktorisasi berjumlah 3. Latihan: tentukan polinomial karakteristik diag(2,2,−4).</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan dari diagonal berlaku untuk matriks segitiga; entri diagonal matriks umum bukan otomatis nilai eigen.</p>
<h4>Keterkaitan</h4>
<p>Multiplisitas aljabar yang ditemukan perlu dibandingkan dengan dimensi ruang eigen. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.C; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2.</p>
</details>
<details>
<summary><h3>E. Medan split dan teorema dasar aljabar</h3></summary>
<p><strong>Catatan:</strong> Keberadaan semua akar di ℂ tidak menjamin adanya cukup vektor eigen untuk mendiagonalkan matriks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan akar yang tersedia di ℝ dan ℂ serta menyatakan akibatnya bagi spektrum.</p>
<h4>Poin bahasan</h4>
<p>Polinomial karakteristik matriks real dapat memiliki akar nonreal, sedangkan setiap polinomial kompleks terurai menjadi faktor linear di ℂ. Medan tempat akar dicari harus dinyatakan sebelum spektrum dibahas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial terurai di 𝔽 jika semua faktornya linear atas 𝔽; χ_A berderajat n memiliki n akar di ℂ dengan multiplisitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan medan skalar, faktorkan χ_A di medan itu atau ekstensi yang dinyatakan, lalu bedakan akar real dari pasangan akar kompleks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: E=[0,−2;2,0]. Langkah 1: χ_E(t)=det([t,2;−2,t])=t²+4. Langkah 2: di ℝ, persamaan t²+4=0 tidak memiliki akar; di ℂ, akarnya 2i dan −2i. Hasil akhir: E tidak memiliki nilai eigen real, tetapi memiliki dua nilai eigen kompleks. Verifikasi: (2i)²+4=(−2i)²+4=0. Latihan: tentukan di medan mana t²+9 terurai.</p>
<h4>Batas Cakupan</h4>
<p>Teorema dasar aljabar menjamin akar kompleks, bukan diagonalisasi; pembuktian teorema itu berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan medan menentukan spektrum yang tersedia sebelum eigenbasis diperiksa. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.5; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.C.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Menghitung basis ruang eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun ruang eigen dengan menyelesaikan sistem homogen, memeriksa kandidat nilai, dan menghimpun basis yang diperoleh. Setiap vektor yang dipilih harus tidak nol dan memenuhi persamaan eigen secara langsung.</p>
<details>
<summary><h3>A. Eliminasi pada A−λI</h3></summary>
<p><strong>Catatan:</strong> Langkah akhir substitusi Av=λv menguji kesalahan geser tanda dan memastikan setiap vektor basis benar-benar merupakan vektor eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan basis ruang eigen dengan eliminasi pada sistem homogen yang sesuai.</p>
<h4>Poin bahasan</h4>
<p>Ruang eigen diperoleh sebagai kernel matriks A−λI, bukan sebagai ruang baris hasil reduksi. Variabel bebas pada sistem homogen menghasilkan vektor basis ruang solusi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk λ∈𝔽, ruang eigen Eλ=ker(A−λI)={v∈𝔽ⁿ:(A−λI)v=0}; hanya nilai eigen yang memberi vektor tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk A−λI dengan mengurangkan λ pada diagonal. Reduksi sistem homogen, parameterkan variabel bebas, lalu tulis vektor basis dan uji setiap vektor dengan Av=λv.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4,2],[0,1]], λ=1. Langkah 1: A−I=[[3,2],[0,0]], sehingga 3x+2y=0. Langkah 2: pilih y=3s, maka x=−2s. Hasil akhir: E₁=span{(−2,3)}. Verifikasi: A(−2,3)ᵀ=(−2,3)ᵀ. Latihan: tentukan basis E₄ dan verifikasi dengan substitusi.</p>
<h4>Batas Cakupan</h4>
<p>Nilai λ dianggap sudah diketahui; pembahasan ini tidak mencari akar polinom karakteristik atau mendiagonalkan A.</p>
<h4>Keterkaitan</h4>
<p>Hasil eliminasi menyediakan kolom calon vektor eigen untuk pemeriksaan kebebasan linear. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>B. Mendeteksi kandidat nilai yang salah</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan kernel menolak kandidat yang keliru sebelum vektor eigen dihimpun atau matriks perubahan basis dibentuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menolak kandidat λ ketika sistem homogen hanya memiliki solusi nol.</p>
<h4>Poin bahasan</h4>
<p>Kernel trivial menunjukkan bahwa tidak ada vektor eigen untuk kandidat tersebut. Reduksi baris membedakan matriks singular dari matriks berperingkat penuh secara langsung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A berukuran n×n, rank(A−λI)=n setara dengan ker(A−λI)={0}; jadi λ bukan nilai eigen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun A−λI, reduksi hingga bentuk eselon, lalu periksa pivot pada setiap kolom. Jika rank=n, simpulkan kernel trivial dan tolak λ sebagai nilai eigen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,2],[3,4]], λ=0. Langkah 1: A−0I=A dan determinannya 1·4−2·3=−2≠0. Langkah 2: matriks berperingkat 2, sehingga sistem Av=0 hanya memiliki solusi nol. Hasil akhir: 0 bukan nilai eigen A. Verifikasi: polinom karakteristik det(A−tI)=t²−5t−2 tidak bernilai nol saat t=0. Latihan: uji λ=1 untuk matriks yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria ini hanya menguji kandidat tertentu; pencarian seluruh nilai eigen melalui determinan dibahas terpisah.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan kernel melengkapi persamaan karakteristik yang menghasilkan kandidat nilai eigen. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1.</p>
</details>
<details>
<summary><h3>C. Ruang eigen untuk nilai berulang</h3></summary>
<p><strong>Catatan:</strong> Akar berulang tidak otomatis menghasilkan banyak vektor eigen bebas linear; dimensi ruang eigen harus dihitung dari kernel.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung dimensi ruang eigen ketika nilai eigen muncul berulang.</p>
<h4>Poin bahasan</h4>
<p>Dimensi ruang eigen ditentukan oleh banyaknya variabel bebas pada sistem homogen. Nilai eigen berulang dapat memiliki satu atau lebih arah eigen yang bebas linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai eigen λ, multiplisitas geometrisnya ialah dim Eλ=dim ker(A−λI), yang tidak melebihi multiplisitas aljabarnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kurangkan λI dari A, lakukan reduksi baris, lalu hitung variabel bebas. Bentuk basis kernel dan bandingkan dimensinya dengan banyak pengulangan λ pada polinom karakteristik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[5,0,0],[0,5,0],[0,0,2]], λ=5. Langkah 1: A−5I=diag(0,0,−3), sehingga z=0. Langkah 2: x dan y bebas. Hasil akhir: E₅=span{(1,0,0),(0,1,0)}, berdimensi 2. Verifikasi: kedua vektor basis dikalikan A menjadi lima kali dirinya. Latihan: cari dim E₂ dan bandingkan dengan pengulangan akar.</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan ini hanya menentukan dimensi ruang eigen; bentuk kanonik bagi kasus yang gagal diagonalisasi dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Dimensi ruang eigen menjadi syarat penting untuk menilai kemungkinan diagonalisasi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3.</p>
</details>
<details>
<summary><h3>D. Gabungan basis ruang eigen</h3></summary>
<p><strong>Catatan:</strong> Label nilai eigen pada setiap kolom menjaga urutan vektor tetap konsisten ketika daftar calon basis disusun.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghimpun basis tiap ruang eigen menjadi daftar vektor berlabel.</p>
<h4>Poin bahasan</h4>
<p>Setiap basis ruang eigen dihitung untuk satu nilai eigen tertentu. Penggabungan vektor berlabel memudahkan pemeriksaan jumlah kolom dan kebebasan linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai eigen berbeda λᵢ, pilih basis Bᵢ bagi Eλᵢ; gabungan daftar Bᵢ memuat calon kolom matriks eigen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung basis setiap Eλ secara terpisah, lalu catat nilai eigen pada tiap vektor. Susun kolom sesuai label dan uji apakah jumlahnya n serta bebas linear.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[6,0],[0,−2]]. Langkah 1: E₆=span{(1,0)} dan E₋₂=span{(0,1)}. Langkah 2: gabungkan vektor dengan label 6 dan −2. Hasil akhir: daftar kolom (1,0)ᵀ untuk 6 serta (0,1)ᵀ untuk −2; jumlahnya 2 dan bebas linear. Verifikasi: A mengalikan tiap kolom sesuai labelnya. Latihan: susun daftar berlabel untuk matriks diagonal dengan entri 3,3,−1.</p>
<h4>Batas Cakupan</h4>
<p>Penggabungan belum membuktikan bahwa jumlah kolom selalu n; diagonalisasi dibahas pada subbab tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Daftar berlabel menjadi bahan pembentukan matriks P pada proses diagonalisasi. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3.</p>
</details>
<details>
<summary><h3>E. Eigen pada ruang polinomial kecil</h3></summary>
<p><strong>Catatan:</strong> Operator pada polinomial dapat dianalisis melalui basis, tanpa menganggap vektornya harus berupa tuple sejak awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mencari nilai dan vektor eigen operator pada ruang polinomial berdimensi kecil.</p>
<h4>Poin bahasan</h4>
<p>Polinomial dipandang sebagai vektor dalam ruang berdimensi hingga. Representasi pada basis monomial mengubah persamaan operator menjadi sistem koordinat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk operator T:P₂→P₂, polinomial p≠0 ialah vektor eigen jika T(p)=λp untuk suatu λ∈𝔽.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Terapkan operator pada polinomial umum, samakan koefisien untuk membentuk sistem homogen, lalu cari kernel dan nyatakan basisnya sebagai polinomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pada P₂, tetapkan T(a+bt+ct²)=a+4bt+7ct². Langkah 1: T(1)=1, T(t)=4t, T(t²)=7t². Langkah 2: tiap monomial tak nol memenuhi persamaan eigen. Hasil akhir: nilai eigen 1, 4, 7 dengan ruang eigen masing-masing span{1}, span{t}, span{t²}. Verifikasi: substitusi setiap polinomial menghasilkan nilai yang sama kali polinomial itu. Latihan: tentukan T(t−t²) dan apakah polinomial itu vektor eigen.</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada operator diagonal dalam basis monomial; operator diferensial dan ruang polinomial berdimensi lebih tinggi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Representasi operator pada basis menghubungkan persamaan abstrak dengan matriks yang telah dipelajari. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Multiplisitas dan independensi spektral</h2></summary>
<p><strong>Catatan:</strong> Memisahkan hitungan akar dari dimensi arah dan membuktikan alasan penggabungan ruang eigen sah.</p>
<details>
<summary><h3>A. Multiplisitas aljabar dan geometrik</h3></summary>
<p><strong>Catatan:</strong> Istilah multiplisitas tanpa penjelasan jenisnya mudah menyembunyikan kesimpulan salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung multiplisitas aljabar dan geometrik suatu nilai eigen dengan membedakan keduanya.</p>
<h4>Poin bahasan</h4>
<p>Multiplisitas aljabar menghitung pengulangan akar polinom karakteristik, sedangkan multiplisitas geometrik mengukur banyaknya arah eigen bebas. Kedua ukuran ini dapat berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai eigen λ, m_alg(λ) ialah orde akarnya pada χ_A(t), sedangkan m_geo(λ)=dim E_λ dengan E_λ=ker(A−λI).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan χ_A(t) untuk menemukan orde akar λ. Setelah itu, selesaikan (A−λI)v=0 dan hitung dimensi ruang solusi untuk memperoleh m_geo(λ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4,1],[0,4]]. Langkah 1: χ_A(t)=(t−4)², sehingga m_alg(4)=2. Langkah 2: (A−4I)v=0 memberi y=0, sehingga E₄ dibentang oleh (1,0) dan berdimensi satu. Hasil akhir: m_geo(4)=1&lt;2. Verifikasi: (1,0) memang memenuhi Av=4v. Latihan: hitung kedua multiplisitas untuk diag(6,6,6).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku untuk λ yang benar-benar merupakan nilai eigen; karena itu m_geo(λ)≥1.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan ukuran ini menjadi dasar kriteria diagonalisasi pada Bab 6. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>B. Independensi vektor eigen untuk nilai berbeda</h3></summary>
<p><strong>Catatan:</strong> Faktor λ_j−λ_k yang tidak nol adalah alasan relasi dapat diperkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan dan menerapkan kebebasan linear vektor-vektor eigen dengan nilai eigen berbeda.</p>
<h4>Poin bahasan</h4>
<p>Vektor eigen yang dipilih dari nilai eigen berbeda membentuk himpunan bebas linear. Pembuktiannya memakai relasi terpendek dan operator yang mengurangi satu suku.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika λ₁,…,λₖ berbeda dan Avᵢ=λᵢvᵢ dengan vᵢ≠0, maka v₁,…,vₖ bebas linear.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan ada relasi taktrivial dan pilih yang sukunya paling sedikit. Terapkan A−λₖI; suku vₖ hilang, sedangkan koefisien lain dikali λᵢ−λₖ≠0, menghasilkan kontradiksi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(1,3). Langkah 1: Ae₁=e₁ dan Ae₂=3e₂, jadi e₁ dan e₂ berasal dari nilai eigen berbeda. Langkah 2: Jika ae₁+be₂=0, komponen-komponennya memberi a=0 dan b=0. Hasil akhir: kedua vektor bebas linear. Verifikasi: determinan matriks kolomnya bernilai 1≠0. Latihan: buktikan kebebasan vektor eigen untuk nilai 2 dan 5.</p>
<h4>Batas Cakupan</h4>
<p>Teorema ini memilih satu vektor taknol per nilai eigen; teorema tidak menyatakan semua vektor eigen bebas.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini membenarkan penggabungan vektor dari ruang eigen berbeda. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.A; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1.</p>
</details>
<details>
<summary><h3>C. Batas geometrik oleh aljabar</h3></summary>
<p><strong>Catatan:</strong> Pertidaksamaan harus dibuktikan dari struktur, bukan banyak contoh.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa multiplisitas geometrik tidak melebihi multiplisitas aljabar.</p>
<h4>Poin bahasan</h4>
<p>Basis ruang eigen dapat diperluas menjadi basis seluruh ruang. Bentuk blok matriks dalam basis itu menunjukkan bahwa χ_A memuat faktor yang sesuai dengan dimensi ruang eigen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika r=dim E_λ, maka r≤m_alg(λ), sebab χ_A(t) memiliki faktor (t−λ)ʳ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih basis E_λ, lalu perluas menjadi basis ruang. Matriks A berbentuk blok segitiga dengan blok λI_r; determinannya memberi χ_A(t)=(t−λ)ʳχ_C(t).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[5,1,0],[0,5,0],[0,0,2]]. Langkah 1: χ_A(t)=(t−5)²(t−2), jadi m_alg(5)=2. Langkah 2: Persamaan (A−5I)v=0 memaksa komponen kedua dan ketiga nol. Hasil akhir: E₅ dibentang oleh (1,0,0), sehingga m_geo(5)=1≤2. Verifikasi: A(1,0,0)=5(1,0,0). Latihan: tentukan kedua multiplisitas untuk diag(3,3,1).</p>
<h4>Batas Cakupan</h4>
<p>Bukti menggunakan basis ruang eigen dan sifat determinan blok segitiga; rincian dasar tersebut diasumsikan telah dipahami.</p>
<h4>Keterkaitan</h4>
<p>Batas ini membantu menghitung jumlah arah eigen yang diperlukan untuk diagonalisasi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>D. Nilai berbeda cukup tetapi bukan perlu</h3></summary>
<p><strong>Catatan:</strong> Keberhasilan eigenbasis ditentukan jumlah arah, bukan banyak nilai berbeda saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan syarat cukup dari syarat perlu untuk keberadaan basis eigen.</p>
<h4>Poin bahasan</h4>
<p>Matriks berukuran n dengan n nilai eigen berbeda memiliki n vektor eigen bebas. Namun, pengulangan nilai eigen tidak menghalangi diagonalisasi jika arah eigennya mencukupi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A dapat didiagonalkan jika memiliki basis yang terdiri atas vektor eigen; nilai eigen berbeda merupakan syarat cukup, bukan syarat perlu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk n nilai eigen berbeda, pilih satu vektor eigen taknol bagi setiap nilai dan gunakan teorema kebebasan. Untuk nilai berulang, hitung dimensi semua ruang eigen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: bandingkan A=I₃ dan B=diag(2,2,5). Langkah 1: A hanya memiliki nilai eigen 1, tetapi E₁=ℝ³. Langkah 2: B memiliki nilai 2 berulang dan nilai 5; vektor standar membentuk basis eigen. Hasil akhir: keduanya dapat didiagonalkan tanpa tiga nilai berbeda. Verifikasi: keduanya sudah diagonal. Latihan: jelaskan mengapa diag(1,1,1,4) memiliki basis eigen.</p>
<h4>Batas Cakupan</h4>
<p>Contoh dan argumen ini tidak menggantikan kriteria lengkap yang memeriksa dimensi setiap ruang eigen.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan syarat cukup dan perlu menyiapkan kriteria lengkap pada Bab 6A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>E. Defective dan kekurangan arah</h3></summary>
<p><strong>Catatan:</strong> Kekurangan arah menjadi motivasi tergeneralisasi vektor eigen, bukan bukti bentuk kanonik sudah ditemukan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali matriks yang gagal didiagonalkan karena jumlah arah eigen tidak mencukupi.</p>
<h4>Poin bahasan</h4>
<p>Pada medan yang memuat semua akar karakteristik, jumlah dimensi ruang eigen menentukan banyak vektor dalam gabungan basis eigen. Kekurangan dari ukuran matriks berarti matriks defective.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A defective jika tidak memiliki basis eigen; bila polinom karakteristik terurai, hal ini terjadi saat Σ dim E_λ&lt;n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan semua nilai eigen dan hitung dimensi ruang masing-masing. Jumlahkan dimensi tersebut; jika hasilnya kurang dari n, simpulkan bahwa A tidak dapat didiagonalkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[0,1],[0,0]]. Langkah 1: χ_A(t)=t², sehingga nilai eigen 0 bermultiplisitas aljabar 2. Langkah 2: Av=0 memberi y=0, jadi E₀ dibentang oleh (1,0). Hasil akhir: jumlah arah eigen 1&lt;2, maka A defective. Verifikasi: satu vektor bebas tidak dapat menjadi basis ℝ². Latihan: hitung dimensi E₀ untuk [[0,0],[0,0]].</p>
<h4>Batas Cakupan</h4>
<p>Istilah defective di sini menyatakan ketiadaan basis eigen; bentuk Jordan dan vektor eigen tergeneralisasi dibahas kemudian.</p>
<h4>Keterkaitan</h4>
<p>Kekurangan arah memotivasi pembahasan rantai Jordan pada Bab 13. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>F. Jumlah dua vektor eigen dan kapan tetap eigen</h3></summary>
<p><strong>Catatan:</strong> Ketertutupan berlaku pada ruang eigen termasuk nol, bukan pada semua vektor eigen berbagai nilai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan kapan jumlah dua vektor eigen tetap merupakan vektor eigen.</p>
<h4>Poin bahasan</h4>
<p>Vektor dalam ruang eigen yang sama tetap berada di ruang itu setelah dijumlahkan. Untuk nilai eigen berbeda, jumlah dua vektor eigen taknol bukan vektor eigen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Av=λv dan Aw=μw, maka A(v+w)=λv+μw; hasilnya bergantung pada kesamaan λ dan μ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Jika λ=μ, gunakan linearitas untuk memperoleh A(v+w)=λ(v+w). Jika λ≠μ, gunakan kebebasan v dan w untuk menguji kemungkinan nilai eigen bagi jumlahnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(4,7), v=e₁, dan w=e₂. Langkah 1: Av=4e₁ dan Aw=7e₂. Langkah 2: A(v+w)=(4,7), yang bukan kelipatan (1,1). Hasil akhir: v+w bukan vektor eigen. Verifikasi: kesamaan (4,7)=c(1,1) menuntut c=4 dan c=7 sekaligus. Latihan: periksa jumlah dua vektor pada E₄.</p>
<h4>Batas Cakupan</h4>
<p>Jika v+w=0, hasilnya nol dan bukan vektor eigen; kesimpulan untuk nilai berbeda mengandaikan v,w taknol.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menerapkan linearitas dan kebebasan vektor eigen untuk nilai berbeda. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.A; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Keserupaan dan invariant representasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan pergantian basis dari eliminasi baris, menelusuri invariant yang dipertahankan oleh keserupaan, dan menunjukkan alasan beberapa invariant saja belum cukup untuk mengklasifikasikan matriks. Hasilnya menjadi landasan untuk memilih bentuk representasi yang sesuai tanpa menganggap bahwa setiap matriks dengan data spektral sama pasti memiliki struktur yang sama.</p>
<details>
<summary><h3>A. Keserupaan (similarity) berasal dari satu operator</h3></summary>
<p><strong>Catatan:</strong> Rumus pergantian basis dari Buku 09 digunakan sebagai prasyarat, bukan dibangun ulang sepanjang bab. Perhatian utama subbab ini ialah arah perubahan koordinat dan makna keserupaan sebagai dua representasi dari satu operator yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menurunkan B=P⁻¹AP dengan menjelaskan arah perubahan koordinat secara tepat.</p>
<h4>Poin bahasan</h4>
<p>Matriks A dan B mewakili operator yang sama pada basis berbeda, bukan dua operator yang kebetulan berkaitan. Matriks P mengubah koordinat dari basis baru ke basis lama, sehingga arah transformasi menentukan urutan perkalian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika [v]lama=P[v]baru, maka B=P⁻¹AP; P dapat dibalik dan kedua matriks mewakili satu operator pada ruang yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan arah koordinat lebih dahulu, tulis [Tv]lama=A[v]lama, lalu substitusikan [v]lama=P[v]baru. Kalikan dengan P⁻¹ untuk memperoleh B=P⁻¹AP dan AP=PB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2,1],[0,3]] dan P=[[1,1],[0,1]]. Langkah 1: P⁻¹=[[1,−1],[0,1]] dan AP=[[2,3],[0,3]]. Langkah 2: kalikan dari kiri, sehingga P⁻¹AP=[[2,0],[0,3]]. Hasil akhir: B=diag(2,3). Verifikasi: AP=PB=[[2,3],[0,3]]. Latihan: hitung P⁻¹AP untuk A=[[1,0],[2,4]] dan P=[[1,0],[1,1]].</p>
<h4>Batas Cakupan</h4>
<p>P harus dapat dibalik dan mewakili perubahan basis pada ruang yang sama; perubahan basis berbeda antara domain dan kodomain tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Gagasan ini memakai perubahan basis Buku 09 Bab 14C–D untuk endomorfisme, lalu menjadi dasar memilih eigenbasis pada Bab 6. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>B. Karakteristik dan ruang eigen di bawah keserupaan</h3></summary>
<p><strong>Catatan:</strong> Keserupaan mempertahankan karakteristik dan dimensi ruang eigen, tetapi koordinat vektor eigen bergantung pada basis. Karena itu, perbandingan spektrum harus dipisahkan dari perbandingan koordinat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa keserupaan mempertahankan nilai eigen dan dimensi ruang eigennya.</p>
<h4>Poin bahasan</h4>
<p>Determinan B−λI dapat dihubungkan dengan determinan A−λI melalui perkalian oleh P dan P⁻¹. Pemetaan P⁻¹ juga membawa setiap ruang eigen A ke ruang eigen B untuk nilai λ yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika B=P⁻¹AP, maka χB(t)=χA(t) dan Eλ(B)=P⁻¹Eλ(A); akibatnya dimensi kedua ruang eigen sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis B−λI=P⁻¹(A−λI)P, lalu gunakan invariansi determinan terhadap keserupaan. Untuk ruang eigen, terapkan P⁻¹ pada persamaan (A−λI)v=0 dan periksa arah pemetaannya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(4,1), P=[[0,1],[1,0]], dan B=P⁻¹AP. Langkah 1: P⁻¹=P, sehingga B=diag(1,4). Langkah 2: E₄(A)=span(e₁), sedangkan E₄(B)=span(e₂), dan P⁻¹e₁=e₂. Hasil akhir: nilai eigen dan dimensi ruang eigen tetap. Verifikasi: χA(t)=χB(t)=(t−4)(t−1). Latihan: tentukan P⁻¹E₁(A).</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku untuk B=P⁻¹AP dengan P dapat dibalik; kesamaan karakteristik saja tidak membuktikan keserupaan.</p>
<h4>Keterkaitan</h4>
<p>Invariansi spektrum membantu menyaring kandidat keserupa, sedangkan kesamaan spektrum belum menetapkan bentuk representasi. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1.</p>
</details>
<details>
<summary><h3>C. Row equivalence bukan keserupaan</h3></summary>
<p><strong>Catatan:</strong> Operasi baris elementer berguna untuk menyelesaikan sistem dan menentukan kernel, tetapi tidak dengan sendirinya mempertahankan spektrum. Subbab ini membedakan perkalian dari kiri dari perubahan basis yang menggunakan perkalian di kedua sisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menolak penggunaan bentuk eselon baris tereduksi untuk menentukan spektrum matriks semula.</p>
<h4>Poin bahasan</h4>
<p>Operasi baris pada matriks A menghasilkan EA, sedangkan keserupaan menghasilkan P⁻¹AP. Kedua operasi memiliki tujuan berbeda, sehingga nilai eigen matriks hasil eliminasi tidak boleh dianggap sebagai nilai eigen A.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kesetaraan baris menghubungkan A dengan EA; keserupaan menghubungkan A dengan P⁻¹AP untuk matriks P yang dapat dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan operasi yang dilakukan, hitung nilai eigen sebelum dan sesudahnya, lalu periksa apakah transformasinya berbentuk keserupaan. Gunakan eliminasi hanya untuk menghitung kernel A−λI.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(2,3) dan E=diag(1/2,1/3). Langkah 1: EA=I₂, sehingga matriks hasil perkalian kiri memiliki nilai eigen 1 dan 1. Langkah 2: A sendiri memiliki nilai eigen 2 dan 3. Hasil akhir: EA bukan matriks yang serupa dengan A. Verifikasi: χA(t)=(t−2)(t−3), sedangkan χEA(t)=(t−1)². Latihan: jelaskan mengapa RREF(A−λI) tetap berguna untuk mencari kernel.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas perbedaan kesetaraan baris dan keserupaan, bukan algoritme eliminasi atau metode numerik untuk menghitung spektrum.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini mengarahkan pembaca menggunakan eliminasi pada persamaan eigen tanpa mengganti matriks yang spektrumnya sedang dikaji. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1.</p>
</details>
<details>
<summary><h3>D. Invariant sama belum berarti similar</h3></summary>
<p><strong>Catatan:</strong> Trace, determinan, dan polinomial karakteristik merupakan invariant yang berguna, tetapi kesamaan ketiganya belum selalu cukup untuk menyimpulkan keserupaan. Dimensi kernel dan struktur ruang eigen dapat membedakan matriks dengan akar karakteristik berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa kesamaan trace, determinan, dan polinomial karakteristik belum cukup untuk keserupaan.</p>
<h4>Poin bahasan</h4>
<p>Keserupaan mempertahankan trace, determinan, dan polinomial karakteristik, tetapi invariant tersebut dapat kehilangan informasi tentang ruang eigen. Untuk akar berulang, dimensi kernel A−λI memberi pembeda tambahan yang penting.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dimensi Eλ(A)=ker(A−λI) adalah multiplisitas geometris λ; nilainya tidak melebihi multiplisitas aljabar λ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan trace, determinan, dan χ terlebih dahulu. Jika nilainya sama, hitung dimensi ker(A−λI) untuk akar berulang; ketidakcocokan dimensi menolak keserupaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=2I₂ dan J=[[2,1],[0,2]]. Langkah 1: keduanya memiliki trace 4, determinan 4, dan χ(t)=(t−2)². Langkah 2: A−2I₂=0, sehingga dimensi ker A−2I₂ adalah 2; J−2I₂ memiliki kernel berdimensi 1. Hasil akhir: A dan J tidak serupa. Verifikasi: keserupaan harus mempertahankan dimensi ruang eigen. Latihan: hitung dimensi kernel J−2I₂ secara langsung.</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan invariant dasar hanya menjadi syarat perlu; klasifikasi lengkap keserupaan melalui bentuk kanonik tidak diturunkan di sini.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan dimensi ruang eigen menyiapkan pembaca untuk memahami bentuk Jordan dan informasi yang tidak tercatat dalam χ. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>E. Nonkeunikan basis versus keunikan struktur</h3></summary>
<p><strong>Catatan:</strong> Satu operator dapat memiliki banyak basis yang menghasilkan bentuk matriks yang sama atau bentuk setara dengan urutan berbeda. Karena itu, keunikan data struktural tidak berarti matriks perubahan basisnya tunggal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan ketidakunikan matriks perubahan basis dari data struktur yang dipertahankan.</p>
<h4>Poin bahasan</h4>
<p>Vektor eigen dapat dikalikan skalar tak nol tanpa mengubah arah eigennya, dan urutan basis dapat ditukar. Perubahan tersebut mengubah matriks P, tetapi tidak menghilangkan struktur diagonal atau data spektral yang diwakilinya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A=PDP⁻¹, penskalaan kolom P dengan matriks diagonal dapat dibalik menghasilkan basis lain dengan D yang sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih beberapa basis eigen, susun vektor sebagai kolom P, lalu periksa AP=PD. Bandingkan matriks P dan data D; jika urutan kolom berubah, urutan entri diagonal harus ikut berubah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(5,2), P=I₂, dan Q=diag(2,3). Langkah 1: karena A dan Q diagonal, AQ=QA. Langkah 2: AP=PA dan AQ=QA, sehingga kedua basis menghasilkan D=A. Hasil akhir: P dan Q berbeda, tetapi keduanya mendiagonalkan A dengan urutan nilai eigen yang sama. Verifikasi: Q⁻¹AQ=A. Latihan: jelaskan mengapa menukar kolom P mengharuskan pertukaran entri diagonal D.</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada diagonalisisasi; keunikan bentuk Jordan dan klasifikasi blok kanonik dibahas pada bagian lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan antara pilihan basis dan struktur matriks membantu membaca bentuk kanonik tanpa menganggap basis penyusunnya unik. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Diagonalisasi dan sertifikat AP=PD</h2></summary>
<p><strong>Catatan:</strong> Membuat keputusan dapat didiagonalkan disertai bukti kolom dan pemeriksaan dua arah yang cukup.</p>
<details>
<summary><h3>A. Teorema eigenbasis iff dapat didiagonalkan</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan kolom memberi bukti lebih transparan daripada hanya mencetak hasil inverse.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa suatu matriks dapat didiagonalkan tepat ketika ruangnya memiliki basis vektor eigen.</p>
<h4>Poin bahasan</h4>
<p>Kolom-kolom matriks perubahan basis harus bebas linear dan merupakan vektor eigen. Nilai eigen yang bersesuaian ditempatkan pada diagonal dengan urutan yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A berukuran n×n dapat didiagonalkan jika A=PDP⁻¹ untuk P dapat dibalik dan D diagonal; setara dengan AP=PD.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun basis eigen sebagai kolom P dan nilai eigennya pada D; lalu gunakan AP=PD. Sebaliknya, baca setiap kolom dari persamaan tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[1,1],[0,2]], v₁=(1,0)ᵀ dan v₂=(1,1)ᵀ. Langkah 1: Av₁=v₁ dan Av₂=2v₂. Langkah 2: P=[v₁ v₂], D=diag(1,2), serta det P=1. Hasil akhir: AP=PD dan A=PDP⁻¹. Verifikasi: kedua kolom P bebas linear dan memenuhi persamaan eigen. Latihan: temukan basis eigen untuk [[3,0],[1,1]].</p>
<h4>Batas Cakupan</h4>
<p>Teorema berlaku untuk matriks persegi atas medan yang sama; nilai eigen dan vektornya harus berada di medan itu.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menghubungkan basis eigen dengan keserupaan matriks dan menjadi landasan prosedur pada subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>B. Prosedur diagonalisasi lengkap</h3></summary>
<p><strong>Catatan:</strong> Output gagal adalah kesimpulan sah bila disertai dimensi yang kurang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan matriks P dan D yang mendiagonalkan A atau menjelaskan dengan bukti mengapa hal itu gagal.</p>
<h4>Poin bahasan</h4>
<p>Prosedur dimulai dari polinomial karakteristik dan nilai eigen, lalu mencari basis tiap ruang eigen. Banyaknya vektor eigen bebas menentukan keberhasilan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap λ, E_λ=ker(A−λI); diagonalisasi memerlukan n vektor eigen bebas linear yang dikumpulkan sebagai kolom P.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung det(A−λI), cari basis E_λ, lalu jumlahkan dimensinya. Jika jumlahnya n, susun P,D dan verifikasi AP=PD serta det P≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4,0],[1,2]]. Langkah 1: nilai eigen 4 dan 2; vektor eigen yang sesuai dapat dipilih v₁=(2,1)ᵀ dan v₂=(0,1)ᵀ. Langkah 2: P=[[2,0],[1,1]], D=diag(4,2), dan AP=[[8,0],[4,2]]=PD. Hasil akhir: A=PDP⁻¹. Verifikasi: det P=2≠0. Latihan: lakukan prosedur untuk [[5,2],[0,1]].</p>
<h4>Batas Cakupan</h4>
<p>Prosedur ini tidak menjamin diagonalisasi; bila jumlah dimensi ruang eigen kurang dari n, P yang memenuhi syarat tidak ada.</p>
<h4>Keterkaitan</h4>
<p>Prosedur memakai determinan dan kernel dari bab terdahulu, kemudian menyiapkan pengujian multiplisitas pada subbab C. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2.</p>
</details>
<details>
<summary><h3>C. Kriteria multiplisitas pada polinomial split</h3></summary>
<p><strong>Catatan:</strong> Kriteria ini menutup celah antara hitungan akar dan hitungan arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menggunakan multiplisitas aljabar dan geometri untuk memutuskan diagonalisasi ketika polinomial karakteristik terurai.</p>
<h4>Poin bahasan</h4>
<p>Multiplisitas aljabar menghitung kemunculan nilai eigen sebagai akar polinomial karakteristik. Multiplisitas geometri menghitung dimensi ruang eigen yang bersesuaian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika χ_A terurai atas 𝔽, m_alg(λ) adalah multiplisitas akar dan m_geo(λ)=dim E_λ; selalu 1≤m_geo(λ)≤m_alg(λ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan χ_A, hitung dimensi setiap E_λ, lalu bandingkan kedua multiplisitas. A dapat didiagonalkan tepat ketika semuanya sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(2,2,3) atas ℝ. Langkah 1: χ_A(t)=(t−2)²(t−3), sehingga m_alg(2)=2 dan m_alg(3)=1. Langkah 2: dim E₂=2 dan dim E₃=1. Hasil akhir: kedua multiplisitas sama, jadi A dapat didiagonalkan. Verifikasi: dim E₂+dim E₃=3. Latihan: bandingkan multiplisitas untuk [[2,1,0],[0,2,0],[0,0,3]].</p>
<h4>Batas Cakupan</h4>
<p>Kriteria ini mensyaratkan χ_A terurai atas medan yang digunakan; akar yang tidak berada di medan tidak dihitung sebagai nilai eigen di sana.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini mempertajam prosedur subbab B dan mengantar pembahasan vektor eigen tergeneralisasi. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2–§5.3; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>D. Permutasi dan normalisasi kolom</h3></summary>
<p><strong>Catatan:</strong> Unit vektor eigen tidak otomatis saling ortogonal pada matriks nonsimetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengubah skala dan urutan kolom sertifikat tanpa mengubah kesesuaian vektor eigen dengan nilai eigennya.</p>
<h4>Poin bahasan</h4>
<p>Vektor eigen boleh dikalikan skalar tak nol tanpa kehilangan sifat eigen. Jika kolom dipertukarkan, entri diagonal D harus dipertukarkan dengan urutan yang sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk C diagonal dapat dibalik, P′=PC mempertahankan D; untuk matriks permutasi Q, P′=PQ memerlukan D′=QᵀDQ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Skalakan kolom dengan faktor tak nol atau tentukan permutasi Q. Bentuk P′ dan D′ secara serasi, lalu periksa A P′=P′D′.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(6,1), P=I₂, D=diag(6,1). Langkah 1: tukar kolom menggunakan Q=[[0,1],[1,0]], sehingga P′=Q. Langkah 2: tukar entri diagonal, D′=diag(1,6). Hasil akhir: AP′=P′D′. Verifikasi: kolom pertama P′ adalah vektor eigen bernilai 1 dan kolom kedua bernilai 6. Latihan: skala kolom-kolom P′ masing-masing dengan 2 dan −1.</p>
<h4>Batas Cakupan</h4>
<p>Normalisasi panjang tidak diperlukan dan tidak menjamin ortogonalitas; penskalaan yang dipakai harus selalu tak nol.</p>
<h4>Keterkaitan</h4>
<p>Aturan ini membantu membandingkan sertifikat yang berbeda dan membedakan diagonalisasi umum dari diagonalisasi ortogonal. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3.</p>
</details>
<details>
<summary><h3>E. Dapat dibalik dan dapat didiagonalkan adalah dua pertanyaan</h3></summary>
<p><strong>Catatan:</strong> Sifat invers tidak mengukur kelengkapan arah eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memisahkan uji dapat dibalik dari uji ketersediaan basis eigen melalui contoh untuk keempat kemungkinan.</p>
<h4>Poin bahasan</h4>
<p>Matriks dapat dibalik tepat ketika nol bukan nilai eigennya. Diagonalisasi, sebaliknya, menuntut basis eigen dan tidak ditentukan oleh ada atau tidaknya nilai eigen nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>A dapat dibalik jika ker(A)={0}; A dapat didiagonalkan jika terdapat basis ruang yang terdiri atas vektor eigen A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah 0 nilai eigen untuk menguji kebalikan. Secara terpisah, hitung jumlah dimensi ruang eigen untuk menguji diagonalisasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pertimbangkan B=diag(0,4), C=[[1,1],[0,1]], dan F=[[0,1],[0,0]]. Langkah 1: B diagonal tetapi singular; C dapat dibalik sebab det C=1, tetapi hanya memiliki satu arah eigen bebas. Langkah 2: F singular dan nilpoten, dengan satu arah eigen bebas. Hasil akhir: sifat dapat dibalik dan dapat didiagonalkan merupakan pertanyaan berbeda. Verifikasi: nilai eigen B ialah 0,4; C ialah 1; F ialah 0. Latihan: klasifikasikan I₂ dan diag(2,5).</p>
<h4>Batas Cakupan</h4>
<p>Contoh dan kriteria berlaku atas ℝ; untuk medan lain, nilai eigen harus ditafsirkan di medan yang sedang digunakan.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan dua sifat ini merangkum uji kernel dan eigenbasis serta berguna dalam pemeriksaan akhir diagonalisasi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1 dan §5.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Spektrum real dan kompleks</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pengaruh medan dan pasangan konjugat tanpa memasuki teori fungsi kompleks Buku 10.</p>
<details>
<summary><h3>A. Eigen kompleks dari sistem homogen</h3></summary>
<p><strong>Catatan:</strong> Medan perlu ditulis pada basis agar hasil tidak disalahartikan sebagai basis real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan nilai dan vektor eigen kompleks dengan menyelesaikan sistem homogen.</p>
<h4>Poin bahasan</h4>
<p>Nilai eigen kompleks dicari dengan menguji kernel A−λI. Vektor eigen harus tak nol dan memenuhi persamaan Av=λv pada medan yang dinyatakan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A∈𝔽ⁿˣⁿ, Eλ=ker(A−λI); λ eigen jika Eλ memuat vektor tak nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih λ, susun A−λI, lalu selesaikan (A−λI)v=0. Pastikan solusinya tak nol dan substitusikan kembali ke Av=λv.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[1,−2;2,1] dan λ=1+2i. Langkah 1: A−(1+2i)I memberi persamaan −2ix−2y=0. Langkah 2: ambil y=−i dan x=1. Hasil akhir: v=(1,−i) dan Av=(1+2i)v. Verifikasi: Av=(1+2i,2−i)=(1+2i)(1,−i). Latihan: tentukan kernel A−(1−2i)I.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada aljabar kompleks dan kernel; teori fungsi kompleks serta holomorfi tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menyiapkan pembahasan pasangan konjugat pada subbab B. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.C.</p>
</details>
<details>
<summary><h3>B. Pasangan konjugat untuk matriks real</h3></summary>
<p><strong>Catatan:</strong> Konjugat kompleks perlu ditulis lengkap agar hubungan antara kedua pasangan eigen tidak kabur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa nilai eigen nonreal matriks real hadir berpasangan konjugat.</p>
<h4>Poin bahasan</h4>
<p>Konjugasi mempertahankan persamaan eigen ketika semua entri matriks real. Karena itu, konjugat nilai dan vektor eigen juga membentuk pasangan eigen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A real dan Av=λv, maka A v̄=λ̄ v̄; akibatnya λ̄ juga nilai eigen A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konjugasikan kedua sisi Av=λv. Gunakan Ā=A, lalu periksa A v̄=λ̄ v̄ dan v̄≠0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[1,−4;1,1], λ=1+2i, dan v=(2i,1). Langkah 1: Av=(−4+2i,2i+1). Langkah 2: (1+2i)v=(−4+2i,1+2i). Hasil akhir: Av=λv, sehingga λ̄=1−2i dan v̄=(−2i,1) juga pasangan eigen. Verifikasi: A real, jadi konjugasi persamaan sah. Latihan: uji pasangan tersebut langsung.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan ini mensyaratkan A real; untuk matriks kompleks umum, Ā dapat berbeda dari A.</p>
<h4>Keterkaitan</h4>
<p>Pasangan konjugat menjadi dasar pembentukan blok real pada subbab D. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.5; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1.</p>
</details>
<details>
<summary><h3>C. Dapat didiagonalkan di ℂ tetapi tidak di ℝ</h3></summary>
<p><strong>Catatan:</strong> Perluasan medan menyediakan nilai eigen yang sebelumnya tidak ada di ℝ, tetapi tidak menjamin semua matriks dapat didiagonalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan diagonalisasi atas ℝ dan ℂ melalui basis eigen dan medan skalar.</p>
<h4>Poin bahasan</h4>
<p>Matriks real dapat kekurangan nilai eigen real, tetapi memiliki nilai eigen kompleks. Diagonalisasi bergantung pada medan dan kecukupan vektor eigen bebas linear.</p>
<h4>Definisi &amp; notasi</h4>
<p>A dapat didiagonalkan di 𝔽 jika ada basis eigen di 𝔽ⁿ; kesamaan karakteristik saja tidak cukup.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung polinom karakteristik, uji akar pada medan yang diminta, lalu bentuk matriks kolom eigen dan periksa kebebasan linearnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[0,−3;3,0] memiliki polinom t²+9. Langkah 1: polinom itu tidak berakar di ℝ, jadi A tak dapat didiagonalkan di ℝ. Langkah 2: di ℂ, v₁=(1,−i), v₂=(1,i) berpasangan dengan 3i,−3i. Hasil akhir: P=[1,1;−i,i] dan D=diag(3i,−3i). Verifikasi: det P=2i≠0 dan AP=PD. Latihan: hitung eigen kedua secara langsung.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini tidak menyatakan semua matriks real dapat didiagonalkan di ℂ; matriks cacat tetap mungkin.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan medan ini mengantar pembahasan bentuk blok real pada subbab D. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>D. Blok real dari sepasang eigen kompleks</h3></summary>
<p><strong>Catatan:</strong> Tanda blok bergantung pada urutan basis dan pilihan bagian imajiner, sehingga persamaan kolom perlu diperiksa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun blok real dari bagian real dan imajiner suatu vektor eigen kompleks.</p>
<h4>Poin bahasan</h4>
<p>Untuk λ=a+bi dan v=u+iw, persamaan eigen memisahkan bagian real dan imajiner. Pasangan u,w menghasilkan representasi real berukuran dua.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Av=λv, maka Au=au−bw dan Aw=bu+aw; kolom (u,w) memberi blok [a,b;−b,a].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pisahkan bagian real dan imajiner Av=λv, susun persamaan Au dan Aw, lalu gunakan kolom u,w untuk memeriksa blok melalui perkalian matriks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[4,−2;2,4], λ=4+2i, v=(1,−i). Langkah 1: u=(1,0), w=(0,−1), sehingga Av=(4+2i,2−4i)=λv. Langkah 2: Au=4u−2w dan Aw=2u+4w. Hasil akhir: pada basis (u,w), bloknya [4,2;−2,4]. Verifikasi: kedua persamaan tepat. Latihan: hitung blok untuk basis (u,−w).</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk pasangan eigen nonreal matriks real; pembahasan tidak menggolongkan seluruh bentuk kanonik real.</p>
<h4>Keterkaitan</h4>
<p>Blok ini menggantikan pasangan eigen kompleks dalam representasi real. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.5; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>E. Matriks kompleks belum tentu Hermitian</h3></summary>
<p><strong>Catatan:</strong> Sifat Hermitian memberi struktur spektral tambahan; keberadaan entri kompleks saja tidak memberikan sifat tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan matriks kompleks umum dari matriks Hermitian melalui adjoint dan perilaku eigen.</p>
<h4>Poin bahasan</h4>
<p>Polinom karakteristik yang terurai tidak menjamin basis eigen. Matriks kompleks umum dapat cacat, sedangkan syarat Hermitian merupakan asumsi tambahan yang kuat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Adjoint A* adalah transpos konjugat A; A Hermitian jika A*=A, sedangkan matriks kompleks umum tidak wajib memenuhinya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai eigen, tentukan kernel A−λI, dan bandingkan dimensinya dengan multiplisitas aljabar. Uji A*=A secara terpisah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: J=[2,1;0,2]. Langkah 1: polinom karakteristiknya (t−2)², jadi hanya λ=2. Langkah 2: J−2I=[0,1;0,0], sehingga y=0 dan kernel berdimensi satu. Hasil akhir: J tidak dapat didiagonalkan. Verifikasi: multiplisitas aljabar 2 melebihi dimensi ruang eigen 1; J*≠J. Latihan: tentukan kernel J−2I.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menunjukkan kegagalan diagonalisasi dan menguji adjoint; teorema spektral Hermitian dibahas terpisah.</p>
<h4>Keterkaitan</h4>
<p>Contoh cacat ini membedakan matriks umum dari kelas dengan teorema spektral. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Pangkat matriks dan rekursi diskret</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai eigenbasis untuk memperoleh rumus eksak bagi pangkat matriks dan orbit rekursi diskret. Diagonalisasi merupakan prasyarat untuk rumus yang menggunakannya; kasus yang tidak dapat didiagonalkan dibahas melalui bentuk Jordan pada bab lain. Perhitungan berfokus pada struktur aljabar, bukan algoritme numerik produksi.</p>
<details>
<summary><h3>A. Pangkat nonnegatif dari diagonalisasi</h3></summary>
<p><strong>Catatan:</strong> Pembatalan P⁻¹P menjelaskan rumus ini; pangkat matriks tidak bekerja dengan mendistribusikan pangkat ke setiap entri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pangkat nonnegatif matriks yang dapat didiagonalkan melalui pangkat matriks diagonal.</p>
<h4>Poin bahasan</h4>
<p>Diagonalisasi mengubah perkalian matriks berulang menjadi pemangkatan nilai eigen pada diagonal. Pembatalan faktor yang berurutan membuktikan rumus untuk setiap bilangan bulat nonnegatif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A = PDP⁻¹, dengan D diagonal, maka Aᵏ = PDᵏP⁻¹ untuk k ≥ 0 dan A⁰ = I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan P dan D sehingga A = PDP⁻¹. Pangkatkan setiap entri diagonal D, lalu hitung PDᵏP⁻¹ dengan urutan perkalian yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[1, 2], [0, 4]] = PDP⁻¹, dengan P = [[1, 2], [0, 3]] dan D = diag(1, 4). Langkah 1: Untuk k = 2, D² = diag(1, 16). Langkah 2: P D² P⁻¹ = [[1, 10], [0, 16]]. Hasil akhir: A² = [[1, 10], [0, 16]]. Verifikasi: perkalian langsung A·A memberi matriks yang sama. Latihan: hitung A³ dengan faktorisasi tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk k ≥ 0 dan matriks yang dapat didiagonalkan; rumus ini tidak memangkatkan tiap entri A.</p>
<h4>Keterkaitan</h4>
<p>Rumus ini menerapkan diagonalisasi untuk menghitung polinomial A, dengan pangkat sebagai kasus khusus. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>B. Rumus umum untuk matriks segitiga yang dapat didiagonalkan</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan k = 0 menguji konstanta dan posisi entri sebelum rumus pangkat digunakan untuk nilai k yang lebih besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh rumus pangkat umum bagi contoh matriks segitiga atas yang dapat didiagonalkan.</p>
<h4>Poin bahasan</h4>
<p>Entri diagonal matriks contoh adalah nilai eigen, sedangkan entri di atas diagonal dipengaruhi kedua nilai eigen. Rumus diperiksa pada pangkat nol dan satu sebelum diterapkan lebih lanjut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk T = [[2, 1], [0, 3]], berlaku Tᵏ = [[2ᵏ, 3ᵏ − 2ᵏ], [0, 3ᵏ]] bagi k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Carilah matriks P dan D yang mendiagonalkan T. Hitung PDᵏP⁻¹ secara simbolik, sederhanakan entri, lalu periksa hasil pada k = 0 dan k = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: T = [[2, 1], [0, 3]] dan k = 3. Langkah 1: Gunakan rumus umum, dengan 2³ = 8 dan 3³ = 27. Langkah 2: Substitusi menghasilkan [[8, 27 − 8], [0, 27]]. Hasil akhir: T³ = [[8, 19], [0, 27]]. Verifikasi: T² = [[4, 5], [0, 9]], sehingga T²T = [[8, 19], [0, 27]]. Latihan: gunakan rumus untuk menentukan T⁴.</p>
<h4>Batas Cakupan</h4>
<p>Rumus khusus ini berlaku untuk T tersebut dan k ≥ 0; tidak setiap matriks segitiga memiliki bentuk pangkat yang sama.</p>
<h4>Keterkaitan</h4>
<p>Rumus ini merupakan penerapan konkret kriteria diagonalisasi pada matriks segitiga. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2.</p>
</details>
<details>
<summary><h3>C. Pangkat negatif ketika dapat dibalik</h3></summary>
<p><strong>Catatan:</strong> Diagonalisasi tidak menghilangkan syarat bahwa matriks harus dapat dibalik untuk mendefinisikan pangkat negatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pangkat negatif matriks diagonalizable yang dapat dibalik dan memeriksa syarat keberlakuannya.</p>
<h4>Poin bahasan</h4>
<p>Pangkat negatif didefinisikan melalui pangkat positif dari invers matriks. Syaratnya setara dengan tidak adanya nilai eigen nol, sehingga setiap entri diagonal dapat dipangkatkan negatif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A = PDP⁻¹ dan semua nilai eigen D tidak nol, maka A⁻ᵏ = PD⁻ᵏP⁻¹ untuk k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa setiap nilai eigen tidak nol. Ganti setiap entri diagonal D dengan pangkat negatifnya, lalu hitung PD⁻ᵏP⁻¹.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: B = diag(5, 2) dan k = 2. Langkah 1: Kedua nilai eigen tidak nol, sehingga B dapat dibalik. Langkah 2: B⁻² = diag(5⁻², 2⁻²). Hasil akhir: B⁻² = diag(1/25, 1/4). Verifikasi: B²B⁻² = diag(25, 4)diag(1/25, 1/4) = I. Latihan: tentukan B⁻³ dan periksa hasilnya dengan mengalikan B³.</p>
<h4>Batas Cakupan</h4>
<p>Pangkat negatif hanya dibahas untuk matriks yang dapat dibalik; matriks singular tidak memiliki invers untuk mendefinisikannya.</p>
<h4>Keterkaitan</h4>
<p>Syarat nilai eigen tak nol menghubungkan pangkat negatif dengan kriteria matriks dapat dibalik. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2.</p>
</details>
<details>
<summary><h3>D. Rekursi diskret dua komponen</h3></summary>
<p><strong>Catatan:</strong> Kondisi awal menentukan orbit tertentu; spektrum matriks saja tidak menentukan keadaan yang dihasilkan oleh rekursi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan rekursi vektor dua komponen dengan mengubah kondisi awal ke koordinat eigen.</p>
<h4>Poin bahasan</h4>
<p>Setiap langkah rekursi mengalikan keadaan dengan matriks A, sehingga langkah ke-k memberi Aᵏx₀. Di basis eigen, tiap komponen berkembang menurut pangkat nilai eigennya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk xₖ₊₁ = Axₖ dan A = PDP⁻¹, keadaan pada langkah k ialah xₖ = PDᵏP⁻¹x₀.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan x₀ dalam basis eigen dengan menghitung P⁻¹x₀. Kalikan setiap koordinat dengan nilai eigen berpangkat k, lalu ubah kembali melalui P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: C = diag(2, 5), x₀ = (3, −1)ᵀ, dan k = 2. Langkah 1: C² = diag(4, 25). Langkah 2: C²x₀ = (4·3, 25·(−1))ᵀ. Hasil akhir: x₂ = (12, −25)ᵀ. Verifikasi: x₁ = (6, −5)ᵀ dan Cx₁ = (12, −25)ᵀ. Latihan: tentukan x₃ dan tuliskan rumus umum xₖ.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya ialah rekursi linear waktu-diskret dengan matriks tetap yang dapat didiagonalkan, bukan sistem diferensial.</p>
<h4>Keterkaitan</h4>
<p>Penerapan ini menunjukkan bagaimana nilai eigen menentukan setiap mode pada sistem diskret. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.6; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.3.</p>
</details>
<details>
<summary><h3>E. Batas dinamika dan nilai eigen satu</h3></summary>
<p><strong>Catatan:</strong> Arah eigen tergeneralisasi dapat tumbuh meskipun semua nilai eigen bernilai satu; besar nilai eigen saja belum cukup untuk menyimpulkan kestabilan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa nilai eigen bermodulus paling besar satu belum menjamin orbit rekursi tetap terbatas.</p>
<h4>Poin bahasan</h4>
<p>Blok Jordan dapat menghasilkan faktor yang tumbuh menurut k meskipun nilai eigennya satu. Vektor kondisi awal tertentu menunjukkan bahwa kontribusi tersebut dapat membuat orbit tidak terbatas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk J = [[1, 1], [0, 1]], berlaku Jᵏ = [[1, k], [0, 1]] bagi k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan J = I + N dengan N² = 0. Gunakan teorema binomial untuk memperoleh Jᵏ = I + kN, lalu uji pada vektor kondisi awal e₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: J = [[1, 1], [0, 1]] dan x₀ = e₂ = (0, 1)ᵀ. Langkah 1: Tulis J = I + N, dengan N = [[0, 1], [0, 0]] dan N² = 0. Langkah 2: Maka Jᵏ = I + kN. Hasil akhir: xₖ = Jᵏe₂ = (k, 1)ᵀ. Verifikasi: Jxₖ = (k + 1, 1)ᵀ. Latihan: tentukan orbit untuk x₀ = e₁ dan bandingkan perilakunya.</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini memperlihatkan satu blok Jordan; pembuktian dan klasifikasi umum bentuk Jordan dibahas pada bab lain.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini memotivasi vektor eigen tergeneralisasi untuk menganalisis pertumbuhan pangkat matriks. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1–§7.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Subruang invariant dan representasi blok</h2></summary>
<p><strong>Catatan:</strong> Menambah syarat invariant pada pelengkap aljabar agar pembagian ruang sesuai aksi operator.</p>
<details>
<summary><h3>A. Definisi invariant dan restriksi operator</h3></summary>
<p><strong>Catatan:</strong> Cukup menguji basis setelah alasan linearitas disebut, bukan mencoba beberapa titik acak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji invariansi subruang melalui citra basis dan menentukan restriksi operatornya.</p>
<h4>Poin bahasan</h4>
<p>Subruang invariant tetap berada di dalam dirinya setelah dikenai operator. Linearitas memungkinkan pengujian cukup dilakukan pada setiap vektor basis subruang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A:V→V, U≤V invariant jika A(U)⊆U; restriksi A|U memetakan U ke U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih basis U, hitung citra setiap vektor basis, lalu nyatakan citra itu sebagai kombinasi basis U. Jika semuanya berada di U, tetapkan restriksi A|U.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A pada ℝ² memiliki matriks [[4,2],[0,−1]], dan U=span((1,0)). Langkah 1: A(1,0)=(4,0)=4(1,0). Langkah 2: setiap u=t(1,0) memenuhi A(u)=4t(1,0)∈U. Hasil akhir: U invariant dan A|U mengalikan dengan 4. Verifikasi: citra basis U berada di U. Latihan: uji apakah span((0,1)) invariant.</p>
<h4>Batas Cakupan</h4>
<p>Bahasan ini mencakup operator linear pada ruang berdimensi hingga, bukan pengujian numerik atau galat pembulatan.</p>
<h4>Keterkaitan</h4>
<p>Restriksi menjadi dasar pembentukan blok pada subbab B. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>B. Basis diawali subruang invariant</h3></summary>
<p><strong>Catatan:</strong> Nol di satu blok tidak otomatis berarti dekomposisi jumlah langsung invariant.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh bentuk matriks blok segitiga dengan menempatkan basis subruang invariant lebih dahulu.</p>
<h4>Poin bahasan</h4>
<p>Basis U dapat diperluas menjadi basis V dengan menambahkan vektor pelengkap. Invariansi U memaksa blok koordinat tertentu bernilai nol, tetapi blok silang lainnya boleh tidak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika basis U mendahului pelengkapnya, bentuk matriks A ialah [[B,C],[0,D]], dengan B mewakili A|U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulai dengan basis U, perluas hingga menjadi basis V, lalu susun citra semua vektor dalam koordinat tersebut. Invariansi meniadakan komponen luar U pada citra basis U.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A memiliki matriks [[1,3],[0,5]] pada basis e₁,e₂, dengan U=span(e₁). Langkah 1: A(e₁)=e₁, sehingga U invariant. Langkah 2: A(e₂)=3e₁+5e₂. Hasil akhir: bentuk bloknya [[1,3],[0,5]], dengan blok silang 3. Verifikasi: kolom pertama tidak memiliki komponen e₂. Latihan: tentukan bentuk blok jika U diganti span(e₂).</p>
<h4>Batas Cakupan</h4>
<p>Bentuk segitiga ini hanya menjamin invariansi subruang awal; belum menyatakan pelengkapnya invariant.</p>
<h4>Keterkaitan</h4>
<p>Bentuk blok ini menjelaskan mengapa pelengkap perlu diuji tersendiri pada subbab C. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.C; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>C. Pelengkap aljabar tidak otomatis invariant</h3></summary>
<p><strong>Catatan:</strong> Titik gagal ada pada citra komponen, bukan pada keunikan dekomposisi vektornya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan pelengkap aljabar dari pelengkap invariant dengan memeriksa citra vektor basisnya.</p>
<h4>Poin bahasan</h4>
<p>Jumlah langsung menjamin setiap vektor memiliki dekomposisi yang unik, tetapi tidak menjamin tiap komponen tetap pada subruangnya. Blok silang menunjukkan kemungkinan kegagalan tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>U⊕W=V menyatakan pelengkap aljabar; W invariant hanya jika A(W)⊆W, syarat yang terpisah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan dahulu U⊕W=V, lalu hitung citra basis W. Jika ada citra dengan komponen tak nol di U, W bukan invariant.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A pada ℝ² memiliki matriks [[2,1],[0,2]], dengan U=span(e₁) dan W=span(e₂). Langkah 1: e₁,e₂ membentuk basis, jadi ℝ²=U⊕W. Langkah 2: A(e₂)=e₁+2e₂∉W. Hasil akhir: W bukan invariant. Verifikasi: koefisien e₁ pada citra bernilai 1. Latihan: periksa apakah span(e₁+e₂) invariant.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menguji invariansi pelengkap aljabar, bukan mencari seluruh pelengkap invariant suatu subruang.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini menjelaskan syarat dua blok nol pada subbab D. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>D. Jumlah langsung invariant dan blok diagonal</h3></summary>
<p><strong>Catatan:</strong> Dua blok nol mencerminkan dua klaim pelestarian yang berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa dua restriksi pada jumlah langsung invariant menghasilkan matriks blok diagonal.</p>
<h4>Poin bahasan</h4>
<p>Jika V=U⊕W, setiap vektor terurai unik menjadi komponen U dan W. Invariansi kedua komponen menghilangkan kedua blok silang dalam basis gabungan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk V=U⊕W dengan U dan W invariant, [A] pada basis gabungan ialah diag([A|U],[A|W]).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil basis U dan W, gabungkan keduanya, lalu hitung citra tiap vektor basis. Periksa bahwa citra tetap pada subruang asal untuk memperoleh dua blok nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A pada ℝ² memiliki matriks [[6,0],[0,−2]], U=span(e₁), dan W=span(e₂). Langkah 1: A(e₁)=6e₁ dan A(e₂)=−2e₂. Langkah 2: kedua sumbu invariant dan ℝ²=U⊕W. Hasil akhir: blok diagonalnya (6) dan (−2). Verifikasi: kedua citra tidak memiliki komponen silang. Latihan: tentukan restriksi pada tiap sumbu.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku bila kedua subruang invariant dan jumlahnya langsung mencakup seluruh ruang V.</p>
<h4>Keterkaitan</h4>
<p>Gagasan ini mendasari dekomposisi ruang menjadi subruang invariant. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>E. Kernel dan image polinomial A invariant</h3></summary>
<p><strong>Catatan:</strong> Komutasi menyediakan alasan invariansi tanpa harus mencari basis eksplisit lebih dulu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan kernel dan image polinomial operator sebagai subruang invariant.</p>
<h4>Poin bahasan</h4>
<p>Operator A komutatif dengan setiap polinomial p(A) yang dibentuk darinya. Sifat ini membuktikan invariansi kernel dan image p(A) secara langsung.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p(t) polinomial, p(A)=Σ aᵢAⁱ dan A p(A)=p(A)A; kernel dan image merujuk pada p(A).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan komutasi A dengan p(A). Jika p(A)v=0, tunjukkan p(A)Av=0; jika w=p(A)v, tuliskan Aw=p(A)Av agar Aw tetap di image p(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A pada ℝ² memiliki matriks [[0,−3],[3,0]] dan p(t)=t²+9. Langkah 1: A²=−9I, sehingga p(A)=0. Langkah 2: ker p(A)=ℝ² dan image p(A)={0}. Hasil akhir: keduanya invariant terhadap A. Verifikasi: A menjaga ℝ² dan {0}. Latihan: hitung (A−3I)² untuk matriks ini.</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku bagi polinomial dalam A; hasil serupa tidak otomatis berlaku bagi operator lain yang tidak komutatif dengan A.</p>
<h4>Keterkaitan</h4>
<p>Konstruksi ini berguna dalam pemisahan subruang dan teorema Cayley–Hamilton. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>F. Subruang siklik dari orbit satu vektor</h3></summary>
<p><strong>Catatan:</strong> Pilihan v menentukan seberapa banyak ruang dapat dijangkau oleh satu chain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun subruang invariant dengan merentangkan orbit aljabar dari satu vektor.</p>
<h4>Poin bahasan</h4>
<p>Orbit aljabar memuat vektor dan semua iterasi operatornya. Dimensi ruang hingga memaksa ketergantungan linear, sehingga rentangan orbit dapat ditutup oleh sejumlah pangkat terbatas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Subruang siklik yang dibangkitkan v ialah U=span(v,Av,A²v,…); semua pangkat dihitung sebagai iterasi operator.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun v, Av, A²v, dan seterusnya sampai muncul ketergantungan linear. Gunakan hubungan itu untuk menyatakan pangkat berikutnya dalam rentangan sebelumnya, lalu simpulkan AU⊆U.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A pada ℝ³ memiliki matriks [[0,0,0],[1,0,0],[0,1,0]] dan v=e₁. Langkah 1: Av=e₂ dan A²v=e₃. Langkah 2: A³v=0. Hasil akhir: U=span(e₁,e₂,e₃)=ℝ³, sehingga U invariant. Verifikasi: citra basis U berturut-turut e₂, e₃, 0. Latihan: tentukan subruang siklik yang dibangkitkan e₃.</p>
<h4>Batas Cakupan</h4>
<p>Orbit yang dibahas bersifat aljabar eksak; metode Krylov numerik dan analisis kestabilan berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Subruang siklik menghubungkan orbit operator dengan vektor eigen tergeneralisasi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Operator nilpoten dan ukuran kehilangan arah</h2></summary>
<p><strong>Catatan:</strong> Memahami operator nilpoten melalui pangkat, kernel, dan image sebelum mengaitkannya dengan nilai eigen serta diagonalisasi.</p>
<details>
<summary><h3>A. Definisi dan indeks nilpotensi</h3></summary>
<p><strong>Catatan:</strong> Menemukan satu pangkat nol memberi batas atas indeks, tetapi indeks nilpotensi ialah pangkat nol terkecil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji kenilpotenan operator dan menentukan indeks nilpotensi terkecilnya.</p>
<h4>Poin bahasan</h4>
<p>Operator nilpoten menjadi nol setelah dipangkatkan dengan bilangan bulat positif tertentu. Indeksnya adalah pangkat terkecil yang menghasilkan operator nol, bukan sembarang pangkat yang lebih besar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Operator N nilpoten jika Nʳ=0 untuk suatu r≥1; indeksnya ialah r terkecil dengan Nʳ=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung N, N², dan pangkat berikutnya secara berurutan sampai diperoleh nol. Pastikan pangkat sebelumnya bukan nol agar indeks minimal terbukti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: N=[[0,0,1],[0,0,0],[0,0,0]]. Langkah 1: perkalian langsung memberi N²=0. Langkah 2: N≠0, sebab entri baris 1 kolom 3 bernilai 1. Hasil akhir: N nilpoten berindeks 2. Verifikasi: N²=0 dan N¹≠0. Latihan: tentukan indeks operator [[0,1],[0,0]].</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan ini menentukan indeks melalui pangkat operator, belum menguraikan struktur rantai atau bentuk Jordan.</p>
<h4>Keterkaitan</h4>
<p>Indeks memberi batas panjang rantai vektor tergeneralisasi yang dibahas kemudian. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>B. Kernel pangkat yang naik</h3></summary>
<p><strong>Catatan:</strong> Urutan kernel menyimpan lebih banyak informasi daripada kernel pertama saja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa kernel pangkat operator nilpoten tersusun meningkat.</p>
<h4>Poin bahasan</h4>
<p>Setiap vektor yang dimatikan oleh Nᵏ juga dimatikan oleh Nᵏ⁺¹. Karena itu, kernel pangkat membentuk rangkaian ruang bagian yang meningkat dan akhirnya stabil.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ker Nᵏ={v:Nᵏv=0}; untuk k≥0 berlaku Ker Nᵏ⊆Ker Nᵏ⁺¹.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil v∈Ker Nᵏ, lalu terapkan Nᵏ⁺¹=N∘Nᵏ pada v. Hasilnya nol, sehingga v∈Ker Nᵏ⁺¹ dan inklusi terbukti.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: N=[[0,1,0],[0,0,1],[0,0,0]]. Langkah 1: N²=[[0,0,1],[0,0,0],[0,0,0]] dan N³=0. Langkah 2: Ker N direntang e₁, Ker N² direntang e₁,e₂, sedangkan Ker N³=ℝ³. Hasil akhir: dimensinya 1,2,3. Verifikasi: tiap kernel termuat dalam kernel berikutnya. Latihan: hitung dim Ker N pada contoh ini.</p>
<h4>Batas Cakupan</h4>
<p>Inklusi berlaku untuk operator pada ruang yang sama; uraian ini tidak mengklasifikasikan perubahan dimensi setiap langkah.</p>
<h4>Keterkaitan</h4>
<p>Rangkaian kernel membantu mengurai ruang eigen tergeneralisasi pada operator umum. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>C. Image pangkat yang turun</h3></summary>
<p><strong>Catatan:</strong> Ruang hasil yang menyusut memberi cara kedua membaca hilangnya informasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa image pangkat operator nilpoten tersusun menurun.</p>
<h4>Poin bahasan</h4>
<p>Setiap hasil Nᵏ⁺¹v juga merupakan hasil Nᵏ, karena Nᵏ⁺¹=Nᵏ∘N. Di ruang berdimensi hingga, penyusutan image berkaitan dengan kenaikan dimensi kernel melalui teorema rank–nullity.</p>
<h4>Definisi &amp; notasi</h4>
<p>Im Nᵏ={Nᵏv:v∈V}; untuk k≥0 berlaku Im Nᵏ⁺¹⊆Im Nᵏ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis Nᵏ⁺¹v=Nᵏ(Nv) untuk memperoleh inklusi image. Selanjutnya, hitung rank dan nullitas tiap pangkat dengan jumlah yang sama dengan dimensi ruang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: N=[[0,0,0,1],[0,0,0,0],[0,0,0,0],[0,0,0,0]]. Langkah 1: N²=0 karena keluaran N selalu kelipatan e₁ dan Ne₁=0. Langkah 2: rank N=1, rank N²=0. Hasil akhir: Im N²⊆Im N dan dimensinya turun dari 1 ke 0. Verifikasi: rank N+nullitas N=1+3=4. Latihan: tentukan nullitas N².</p>
<h4>Batas Cakupan</h4>
<p>Hubungan dimensi menggunakan ruang berdimensi hingga; pembahasan ini tidak membahas stabilisasi image pada ruang berdimensi tak hingga.</p>
<h4>Keterkaitan</h4>
<p>Rank dan nullitas menunjukkan dua sisi penyusutan informasi oleh pangkat operator. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>D. Nilpoten hanya memiliki nilai eigen nol</h3></summary>
<p><strong>Catatan:</strong> Nilpoten nonnol adalah contoh dasar spektrum yang tidak menentukan operator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap nilai eigen operator nilpoten adalah nol.</p>
<h4>Poin bahasan</h4>
<p>Penerapan pangkat operator pada vektor eigen menghasilkan pangkat nilai eigennya. Jika suatu pangkat operator adalah nol, persamaan tersebut memaksa nilai eigen menjadi nol, sebab vektor eigen tidak nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Nv=λv dan v≠0, maka Nʳv=λʳv; untuk Nʳ=0 harus berlaku λ=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil pasangan eigen (λ,v) dengan v≠0. Gunakan Nʳv=λʳv dan Nʳ=0, lalu simpulkan λʳ=0 sehingga λ=0 atas medan ℝ atau ℂ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: N=[[0,2,0],[0,0,0],[0,0,0]]. Langkah 1: N²=0, jadi setiap nilai eigen λ memenuhi λ²v=0. Langkah 2: karena v≠0, λ²=0 dan λ=0. Hasil akhir: spektrum N hanya {0}; N tetap bukan operator nol. Verifikasi: Ne₂=2e₁≠0. Latihan: buktikan hasil yang sama jika N³=0.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku atas ℝ atau ℂ; perhitungan ini tidak menentukan banyaknya vektor eigen maupun diagonalisasi.</p>
<h4>Keterkaitan</h4>
<p>Spektrum nol saja belum cukup untuk menyimpulkan diagonalisasi, sebagaimana dibuktikan pada subbab berikut. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1.</p>
</details>
<details>
<summary><h3>E. Nilpoten dapat didiagonalkan tepat operator nol</h3></summary>
<p><strong>Catatan:</strong> Bukti ini memberi keputusan cepat tanpa mencari semua vektor eigen lagi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa operator nilpoten dapat didiagonalkan hanya jika nol.</p>
<h4>Poin bahasan</h4>
<p>Jika operator nilpoten dapat didiagonalkan, semua elemen diagonalnya merupakan nilai eigen nol. Matriks diagonalnya lalu nol, sehingga operator asal juga nol karena keserupaan mempertahankan matriks nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>N=PDP⁻¹ dan N nilpoten mengakibatkan D nilpoten; untuk D diagonal, hal ini memaksa D=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan basis eigen untuk menulis N=PDP⁻¹. Setiap entri diagonal D bernilai nol menurut subbab D, sehingga D=0 dan N=P0P⁻¹=0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: N=[[1,1],[−1,−1]]. Langkah 1: N²=0, tetapi Ne₁=(1,−1)≠0. Langkah 2: jika N dapat didiagonalkan, nilai eigen yang seluruhnya nol memberi D=diag(0,0). Hasil akhir: N=PDP⁻¹=0 akan bertentangan dengan Ne₁≠0. Verifikasi: N tidak dapat didiagonalkan. Latihan: tentukan apakah operator nol pada ℝ² dapat didiagonalkan.</p>
<h4>Batas Cakupan</h4>
<p>Kesetaraan ini khusus untuk operator nilpoten pada ruang berdimensi hingga; operator umum memerlukan syarat diagonalisasi lain.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini memotivasi rantai vektor tergeneralisasi ketika operator nilpoten tidak nol. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Vektor eigen tergeneralisasi dan stabilisasi kernel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan gagasan vektor eigen untuk menangani operator yang tidak selalu dapat didiagonalkan. Fokusnya ialah kernel pangkat operator bergeser, kestabilannya pada ruang berdimensi hingga, dan peran ruang tergeneralisasi dalam mengisolasi perilaku nilpoten. Hasil-hasil ini menjadi dasar untuk menyusun rantai vektor dan memahami bentuk Jordan pada bab-bab berikutnya.</p>
<details>
<summary><h3>A. Vektor eigen tergeneralisasi dan ruang eigen biasa</h3></summary>
<p><strong>Catatan:</strong> Relasi pangkat memungkinkan suatu vektor baru dimatikan setelah beberapa kali operator bergeser diterapkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan vektor eigen biasa dari vektor eigen tergeneralisasi melalui pangkat operator bergeser.</p>
<h4>Poin bahasan</h4>
<p>Operator bergeser K=A−λI mengukur kegagalan vektor menjadi vektor eigen untuk λ. Pangkat K dapat mematikan vektor meskipun K sendiri belum mematikannya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk λ∈𝔽, v≠0 disebut vektor eigen tergeneralisasi jika (A−λI)ᵏv=0 untuk suatu bilangan bulat k≥1.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung Kv, lalu pangkat berikutnya sampai v dimatikan; pangkat terkecil menentukan tingkatnya. Jika Kv=0, v ialah vektor eigen biasa.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil J=[[2,1],[0,2]] dan v=(0,1)ᵀ. Langkah 1: (J−2I)v=(1,0)ᵀ≠0. Langkah 2: (J−2I)²v=0. Hasil akhir: v tergeneralisasi tingkat 2, bukan vektor eigen biasa. Verifikasi: (J−2I)(1,0)ᵀ=0. Latihan: tentukan tingkat (1,1)ᵀ untuk matriks yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Ruang ker pangkat memuat nol, tetapi istilah vektor eigen tergeneralisasi di sini hanya berlaku bagi vektor tak nol.</p>
<h4>Keterkaitan</h4>
<p>Rantai vektor tergeneralisasi dibahas lebih lanjut pada bab tentang bentuk Jordan. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A.</p>
</details>
<details>
<summary><h3>B. Kesamaan dua kernel berurutan memaksa stabil</h3></summary>
<p><strong>Catatan:</strong> Kenaikan dimensi yang berhenti pada satu tahap tidak cukup sebagai alasan; kesamaan kernel harus dipakai untuk membuktikan kestabilan semua tahap selanjutnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa kesamaan dua kernel berurutan memaksa seluruh kernel pangkat berikutnya tetap sama.</p>
<h4>Poin bahasan</h4>
<p>Kernel pangkat K tersusun sebagai rantai ruang yang inklusif. Kesamaan pada dua tahap berturutan dapat diteruskan dengan menarik keanggotaan melalui K.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika ker Kʳ=ker Kʳ⁺¹, maka ker Kʳ⁺ᵐ=ker Kʳ untuk setiap bilangan bulat m≥0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan Kʳ⁺²v=0; maka Kv∈ker Kʳ⁺¹=ker Kʳ, sehingga v∈ker Kʳ⁺¹. Ulangi argumen itu untuk pangkat selanjutnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil N=[[0,2,1],[0,0,3],[0,0,0]]. Langkah 1: N²=[[0,0,6],[0,0,0],[0,0,0]], sehingga ker N² terdiri atas v dengan koordinat ketiga nol. Langkah 2: ker N³=ℝ³. Hasil akhir: ker N²≠ker N³, tetapi ker N³=ker N⁴. Verifikasi: N³=0, jadi semua pangkat sesudahnya juga nol. Latihan: hitung ker N.</p>
<h4>Batas Cakupan</h4>
<p>Argumen berlaku bagi setiap operator linear pada ruang yang sama; tidak menyatakan kapan kesamaan awal terjadi.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini membantu menetapkan pangkat yang cukup untuk membentuk ruang tergeneralisasi. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
<details>
<summary><h3>C. Batas stabilisasi oleh dimensi</h3></summary>
<p><strong>Catatan:</strong> Dimensi ruang memberi batas seragam untuk pangkat yang perlu diperiksa, bukan jawaban tentang pangkat terkecil bagi setiap operator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan ruang eigen tergeneralisasi dengan pangkat yang dibatasi oleh dimensi ruang.</p>
<h4>Poin bahasan</h4>
<p>Kernel Kᵏ membentuk rantai yang terus membesar atau tetap. Setiap inklusi ketat menaikkan dimensi, sehingga banyaknya kenaikan dibatasi dimensi ruang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika dim V=n, ruang eigen tergeneralisasi untuk λ dapat ditulis Gλ=ker(A−λI)ⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung kernel berurutan sampai dua tahap sama; rantainya lalu stabil. Pangkat n selalu cukup, sebab tidak mungkin ada lebih dari n kenaikan dimensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil B=[[4,1,0],[0,4,1],[0,0,4]] pada ℝ³. Langkah 1: K=B−4I memiliki K³=0 dan K²≠0. Langkah 2: ker K³=ℝ³. Hasil akhir: G₄=ker K³=ℝ³. Verifikasi: setiap v memenuhi K³v=0. Latihan: tentukan dimensi ker K dan ker K².</p>
<h4>Batas Cakupan</h4>
<p>Untuk λ yang bukan nilai eigen, Gλ={0}; batas pangkat n tidak menentukan ukuran ruang itu sebelumnya.</p>
<h4>Keterkaitan</h4>
<p>Ruang-ruang ini menjadi komponen dalam dekomposisi ruang berdasarkan nilai eigen. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
<details>
<summary><h3>D. Tergeneralisasi space invariant dan restriksi nilpoten</h3></summary>
<p><strong>Catatan:</strong> Pada ruang tergeneralisasi untuk satu nilai eigen, bagian yang tersisa setelah λI dikurangkan bersifat nilpoten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa ruang eigen tergeneralisasi invariant dan restriksi operator bergeser nilpoten.</p>
<h4>Poin bahasan</h4>
<p>Operator A komutatif dengan A−λI, sehingga kernel pangkatnya invariant terhadap A. Pada ruang tersebut, operator bergeser memiliki pangkat yang mematikan semua vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Gλ=ker(A−λI)ⁿ, tetapkan N=(A−λI)|Gλ; maka Nⁿ=0 dan A|Gλ=λI+N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil v∈Gλ dan gunakan (A−λI)ⁿAv=A(A−λI)ⁿv=0 untuk membuktikan invariansi. Setelah itu batasi operator bergeser ke Gλ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil C=[[5,0],[1,5]] dan λ=5. Langkah 1: G₅=ℝ² karena (C−5I)²=0. Langkah 2: N=C−5I=[[0,0],[1,0]] dan N²=0. Hasil akhir: C|G₅=5I+N. Verifikasi: N≠0, tetapi N²=0. Latihan: tentukan ker N.</p>
<h4>Batas Cakupan</h4>
<p>Restriksi nilpoten ini berlaku pada Gλ, bukan dengan sendirinya pada seluruh ruang V untuk setiap λ.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan ini mengubah kajian operator pada Gλ menjadi kajian operator nilpoten. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A.</p>
</details>
<details>
<summary><h3>E. Memastikan tergeneralisasi vectors bukan campuran nilai</h3></summary>
<p><strong>Catatan:</strong> Keberadaan basis yang tersusun dari vektor tergeneralisasi tidak menjadikan setiap vektor sebagai vektor tergeneralisasi untuk satu nilai eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah komponen dari nilai eigen berbeda menghalangi sifat tergeneralisasi untuk satu nilai.</p>
<h4>Poin bahasan</h4>
<p>Operator bergeser mematikan komponen yang sesuai dengan nilai eigen terpilih. Komponen dari nilai eigen lain tetap bertahan setelah setiap pangkat diterapkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A diagonal, komponen v pada nilai μ≠λ tidak dapat dimatikan oleh pangkat A−λI, kecuali komponen itu nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uraikan v menurut ruang eigen, lalu terapkan A−λI pada setiap komponen. Periksa apakah komponen bagi μ≠λ tetap tak nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil D=diag(1,4) dan w=(1,1)ᵀ. Langkah 1: (D−I)w=(0,3)ᵀ. Langkah 2: (D−I)ᵏw=(0,3ᵏ)ᵀ untuk k≥1. Hasil akhir: w bukan vektor eigen tergeneralisasi untuk λ=1. Verifikasi: 3ᵏ≠0 untuk semua k. Latihan: uji w untuk λ=4.</p>
<h4>Batas Cakupan</h4>
<p>Argumen ini langsung berlaku bagi operator diagonal; untuk operator umum, uraikan vektor melalui dekomposisi ruang invariant.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan komponen ini selaras dengan dekomposisi ruang menurut nilai eigen. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Dekomposisi ruang menurut nilai eigen</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun dekomposisi ruang berdasarkan nilai eigen tergeneralisasi, membedakannya dari dekomposisi ruang eigen biasa, dan menjelaskan syarat medan serta kaitannya dengan bentuk kanonik.</p>
<details>
<summary><h3>A. Teorema dekomposisi ruang eigen tergeneralisasi</h3></summary>
<p><strong>Catatan:</strong> Ruang eigen tergeneralisasi mengisi bagian yang mungkin hilang jika hanya ruang eigen biasa yang digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menyatakan dan menerapkan dekomposisi V sebagai jumlah langsung ruang eigen tergeneralisasi.</p>
<h4>Poin bahasan</h4>
<p>Dekomposisi berlaku pada ruang berdimensi hingga jika polinomial karakteristik terurai atas medan yang digunakan. Setiap nilai eigen menyumbang satu ruang tergeneralisasi yang invariant.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk nilai eigen berbeda λⱼ, tetapkan G_λⱼ=ker(A−λⱼI)ⁿ; teorema menyatakan V=⊕ⱼG_λⱼ jika polinomial karakteristik split.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa polinomial karakteristik terurai atas 𝔽, tentukan nilai eigen berbeda, lalu bentuk kernel pangkat n. Gabungkan ruang-ruang itu sebagai jumlah langsung.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[4,1,0;0,4,0;0,0,−1] pada ℂ³. Langkah 1: nilai eigennya 4 dan −1. Langkah 2: (A−4I)² mematikan e₁,e₂, sedangkan (A+I)e₃=0. Hasil akhir: G₄=span(e₁,e₂), G₋₁=span(e₃), sehingga ℂ³=G₄⊕G₋₁. Verifikasi: dimensi bagian berjumlah 3 dan irisannya {0}. Latihan: tentukan ruang eigen biasa untuk tiap nilai eigen.</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini mengandaikan dimensi hingga dan polinomial karakteristik terurai atas medan; diagonalizabilitas tidak disyaratkan.</p>
<h4>Keterkaitan</h4>
<p>Dekomposisi ini memakai subruang invariant dan menjadi dasar penguraian Jordan. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>B. Mengapa jumlah tergeneralisasi bersifat langsung</h3></summary>
<p><strong>Catatan:</strong> Irisan nol untuk setiap pasangan belum cukup sebagai bukti jumlah langsung; pemisahan semua komponen menggunakan polinomial relatif prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat membuktikan keunikan penguraian vektor dengan polinomial relatif prima dan identitas Bézout.</p>
<h4>Poin bahasan</h4>
<p>Faktor yang bersesuaian dengan nilai eigen berbeda saling relatif prima. Identitas Bézout menghasilkan operator yang memisahkan komponen dalam suatu jumlah nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk λⱼ≠λₖ, polinomial (t−λⱼ)ⁿ dan (t−λₖ)ⁿ relatif prima; Gⱼ=ker(A−λⱼI)ⁿ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan Σvⱼ=0 dengan vⱼ∈Gⱼ. Untuk tiap j, terapkan qⱼ(A), dengan qⱼ(t)=∏ₖ≠ⱼ(t−λₖ)ⁿ; komponen lain lenyap, sedangkan Bézout memastikan qⱼ(A) dapat dibalik pada Gⱼ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(1,3,5) pada 𝔽³. Langkah 1: G₁,G₃,G₅ masing-masing dibentang e₁,e₂,e₃. Langkah 2: jika v₁+v₃+v₅=0, koordinat pertama, kedua, dan ketiga memberi v₁=v₃=v₅=0. Hasil akhir: jumlah ketiga ruang itu langsung. Verifikasi: setiap v=(a,b,c) memiliki penguraian unik ae₁+be₂+ce₃. Latihan: buktikan sifat langsung untuk diag(−2,0,7).</p>
<h4>Batas Cakupan</h4>
<p>Pembuktian memakai identitas Bézout untuk polinomial, tanpa membahas teori ideal atau generalisasi ke modul.</p>
<h4>Keterkaitan</h4>
<p>Keunikan komponen ini melandasi dekomposisi ruang tergeneralisasi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>C. Dimensi G_λ sama dengan multiplisitas aljabar</h3></summary>
<p><strong>Catatan:</strong> Kesamaan dimensi dengan multiplisitas aljabar berlaku bagi ruang eigen tergeneralisasi, bukan selalu bagi ruang eigen biasa.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghubungkan dimensi ruang eigen tergeneralisasi dengan multiplisitas aljabar nilai eigen.</p>
<h4>Poin bahasan</h4>
<p>Restriksi operator pada tiap bagian tergeneralisasi hanya memiliki satu nilai eigen. Polinomial karakteristik restriksi itu menentukan dimensi bagian tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Multiplisitas aljabar mₐ(λ) ialah pangkat faktor (t−λ) pada polinomial karakteristik; pada dekomposisi split, dim G_λ=mₐ(λ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Batasi A pada G_λ dan tulis restriksi sebagai λI+N dengan N nilpoten. Polinomial karakteristik restriksi adalah (t−λ) pangkat dim G_λ; bandingkan faktor tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[6,1,0;0,6,0;0,0,−2]. Langkah 1: χₐ(t)=(t−6)²(t+2). Langkah 2: G₆=span(e₁,e₂), sebab (A−6I)² mematikan kedua vektor itu; G₋₂=span(e₃). Hasil akhir: dim G₆=2 dan dim G₋₂=1. Verifikasi: jumlah dimensi 3 dan pangkat faktor cocok dengan χₐ. Latihan: hitung dimensi ruang eigen biasa untuk λ=6.</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan berlaku pada dimensi hingga dengan polinomial karakteristik terurai; perhitungan ukuran blok Jordan tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Dimensi ini memberi jumlah total ukuran blok bagi setiap nilai eigen. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
<details>
<summary><h3>D. Contoh primary decomposition kecil</h3></summary>
<p><strong>Catatan:</strong> Untuk memeriksa dekomposisi, tunjukkan bahwa ruang-ruang yang diperoleh membentang seluruh ruang dan jumlahnya langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat menghitung basis tiap ruang tergeneralisasi dan menguraikan vektor secara unik.</p>
<h4>Poin bahasan</h4>
<p>Pangkat operator A−λI menentukan kernel tergeneralisasi. Basis komponen lalu digunakan untuk memeriksa bentangan dan keunikan penguraian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A=[2,1,0;0,2,0;0,0,3], gunakan G₂=ker(A−2I)³ dan G₃=ker(A−3I)³.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kurangkan λI dari A, cari kernel pangkat n untuk setiap λ, lalu tulis basisnya. Periksa jumlah dimensi dan nyatakan penguraian koordinat umum.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[2,1,0;0,2,0;0,0,3]. Langkah 1: A−2I=[0,1,0;0,0,0;0,0,1], sehingga (A−2I)³ memiliki kernel span(e₁,e₂). Langkah 2: ker(A−3I)³=span(e₃). Hasil akhir: (x,y,z)=(x,y,0)+(0,0,z). Verifikasi: kedua komponen berada di ruang yang sesuai dan perpotongannya nol. Latihan: cari dim ker(A−2I).</p>
<h4>Batas Cakupan</h4>
<p>Contoh dibatasi pada matriks 3×3 yang terurai atas ℝ; bentuk kanonik dan algoritme umum tidak diturunkan.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini memperlihatkan perbedaan kernel biasa dan kernel pangkat. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
<details>
<summary><h3>E. Spektrum tidak split dan batas dekomposisi real</h3></summary>
<p><strong>Catatan:</strong> Medan menentukan nilai eigen yang tersedia; matriks real tidak selalu terurai menjadi ruang eigen tergeneralisasi real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca dapat mengenali kegagalan dekomposisi real dan menjelaskan pemakaian medan kompleks.</p>
<h4>Poin bahasan</h4>
<p>Polinomial karakteristik yang tidak split dapat menghilangkan nilai eigen dalam medan dasar. Perluasan ke ℂ dapat memulihkan dekomposisi, tetapi mengubah medan ruang vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk R=[2,−1;1,2] atas ℝ, χᵣ(t)=t²−4t+5 tidak memiliki akar real; atas ℂ, nilainya 2+i dan 2−i.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung polinomial karakteristik dan periksa akar dalam medan dasar. Jika tidak split, jangan klaim dekomposisi real menurut nilai eigen; perluas ke ℂ atau gunakan blok real.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: R=[2,−1;1,2] atas ℂ². Langkah 1: χᵣ(t)=t²−4t+5=(t−2−i)(t−2+i). Langkah 2: v₁=(1,−i) memenuhi Rv₁=(2+i)v₁, dan v₂=(1,i) memenuhi Rv₂=(2−i)v₂. Hasil akhir: ℂ²=E₂₊ᵢ⊕E₂₋ᵢ. Verifikasi: v₁ dan v₂ bebas linear karena determinan matriks kolomnya 2i≠0. Latihan: tunjukkan R tidak memiliki nilai eigen real.</p>
<h4>Batas Cakupan</h4>
<p>Perluasan medan hanya dibahas untuk menjelaskan dekomposisi; klasifikasi lengkap bentuk kanonik real berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan medan ini menjadi dasar pemahaman spektrum kompleks dan blok real. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.5; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Rantai Jordan dan pemilihan basis</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara membentuk rantai Jordan, membuktikan kebebasan rantai, membaca matriks restriksi, dan memilih beberapa rantai yang bersama-sama menjadi basis ruang eigen umum. Konvensi yang digunakan menempatkan angka 1 pada superdiagonal blok Jordan.</p>
<details>
<summary><h3>A. Definisi rantai dengan kepala eigen</h3></summary>
<p><strong>Catatan:</strong> Kepala rantai harus nonnol agar panjang rantai tidak semu. Urutan vektor ditulis dari eigenvektor menuju vektor yang dipetakan berulang kali kepadanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan dan memeriksa rantai Jordan untuk nilai eigen tertentu.</p>
<h4>Poin bahasan</h4>
<p>Rantai dibentuk dari vektor eigen dan vektor umum eigen yang saling terkait oleh operator K=A−λI. Urutan vektor menentukan letak angka 1 pada blok Jordan yang bersesuaian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk K=A−λI, rantai v₁,…,vₛ memenuhi Kv₁=0, Kvⱼ=vⱼ₋₁ untuk 2≤j≤s, dan v₁≠0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan nilai eigen λ dan bentuk K=A−λI. Pilih vektor eigen taknol v₁, lalu cari preimage berturut-turut agar Kvⱼ=vⱼ₋₁ berlaku hingga panjang rantai yang diinginkan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk A=[4,1,0;0,4,1;0,0,4], ambil λ=4 dan v₁=e₁, v₂=e₂, v₃=e₃. Langkah 1: K=A−4I=[0,1,0;0,0,1;0,0,0]. Langkah 2: Ke₁=0, Ke₂=e₁, dan Ke₃=e₂. Hasil akhir: (e₁,e₂,e₃) adalah rantai panjang 3. Verifikasi: v₁≠0 dan semua relasi rantai terpenuhi. Latihan: Tentukan panjang rantai yang dibentuk e₁,e₂ untuk blok berukuran 2.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menetapkan definisi dan urutan rantai, bukan membuktikan keberadaan basis Jordan untuk setiap operator.</p>
<h4>Keterkaitan</h4>
<p>Relasi rantai digunakan untuk menyusun kolom pada subbab C. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>B. Independensi dalam satu rantai</h3></summary>
<p><strong>Catatan:</strong> Kebebasan linear satu rantai tidak dengan sendirinya membuktikan kebebasan gabungan beberapa rantai. Untuk itu diperlukan pemeriksaan tambahan pada subbab E.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa semua vektor dalam satu rantai bebas linear.</p>
<h4>Poin bahasan</h4>
<p>Bukti menggunakan pangkat K untuk mengisolasi koefisien vektor paling akhir. Setelah koefisien itu nol, proses diulang pada kombinasi yang tersisa hingga semua koefisien hilang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Vektor v₁,…,vₛ bebas jika Σaⱼvⱼ=0 hanya mungkin ketika aⱼ=0 untuk setiap 1≤j≤s.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan Σaⱼvⱼ=0. Terapkan K pangkat s−1 untuk memperoleh aₛv₁=0, simpulkan aₛ=0, lalu ulangi dengan pangkat yang lebih rendah sampai semua koefisien nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada ℝ³, definisikan K=[0,0,0;1,0,0;0,1,0] dan rantai v₁=e₃, v₂=e₂, v₃=e₁. Langkah 1: Kv₁=0, Kv₂=v₁, dan Kv₃=v₂. Langkah 2: Dari a₁v₁+a₂v₂+a₃v₃=0, terapkan K² untuk memperoleh a₃v₁=0, sehingga a₃=0. Hasil akhir: K lalu memberi a₂=0 dan a₁=0. Verifikasi: v₁=e₃≠0. Latihan: Buktikan kebebasan rantai panjang 2 dengan cara serupa.</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini berlaku untuk satu rantai; kebebasan gabungan beberapa rantai harus diperiksa secara terpisah.</p>
<h4>Keterkaitan</h4>
<p>Kebebasan tiap rantai menjadi langkah awal menguji basis gabungan pada subbab E. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>C. Matriks restriksi dalam basis rantai</h3></summary>
<p><strong>Catatan:</strong> Relasi citra setiap vektor rantai langsung menentukan kolom matriks restriksi. Dengan urutan rantai yang telah ditetapkan, konvensi superdiagonal dapat diperiksa tanpa menebak bentuk blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun matriks restriksi operator dari relasi vektor rantai.</p>
<h4>Poin bahasan</h4>
<p>Kolom matriks menyatakan koordinat citra setiap vektor basis terhadap basis rantai yang sama. Relasi rantai menghasilkan λ pada diagonal dan 1 pada superdiagonal blok.</p>
<h4>Definisi &amp; notasi</h4>
<p>Blok Jordan Jₛ(λ) berukuran s memiliki λ pada diagonal dan 1 pada superdiagonal, dengan semua entri lainnya nol.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk setiap vⱼ, tulis Avⱼ=λvⱼ+vⱼ₋₁ dengan v₀=0. Nyatakan hasilnya dalam koordinat basis rantai, lalu tempatkan koordinat tersebut sebagai kolom ke-j.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ambil rantai (v₁,v₂) dengan Av₁=−v₁ dan Av₂=v₁−v₂. Langkah 1: Koordinat Av₁ terhadap rantai ialah (−1,0). Langkah 2: Koordinat Av₂ ialah (1,−1). Hasil akhir: Matriks restriksi ialah [−1,1;0,−1]=J₂(−1). Verifikasi: Kolom pertama dan kedua mereproduksi kedua relasi citra. Latihan: Susun matriks rantai panjang 2 jika nilai eigennya 3.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini membahas matriks pada satu rantai, bukan penggabungan blok untuk seluruh ruang.</p>
<h4>Keterkaitan</h4>
<p>Bentuk blok yang diperoleh menjadi dasar persamaan keserupaan pada pembahasan bentuk Jordan. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D.</p>
</details>
<details>
<summary><h3>D. Mencari satu top vector melalui preimage</h3></summary>
<p><strong>Catatan:</strong> Persamaan preimage menguji apakah rantai dapat diperpanjang. Keanggotaan vektor dalam kernel saja tidak menentukan panjang rantai maksimal yang dapat dibentuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji perpanjangan rantai dengan menyelesaikan persamaan linear.</p>
<h4>Poin bahasan</h4>
<p>Rantai dapat diperpanjang apabila vektor terakhirnya memiliki preimage di ruang yang sedang dikaji. Konsistensi persamaan K w=vₛ menentukan apakah vektor baru dapat ditambahkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk K=A−λI, rantai v₁,…,vₛ dapat diperpanjang jika terdapat w dengan Kw=vₛ pada ruang eigen umum terkait.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bentuk persamaan K w=vₛ dan uji konsistensinya. Jika konsisten, ambil vₛ₊₁=w dan periksa kembali seluruh relasi; jika tidak, rantai itu tidak dapat diperpanjang.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada ℝ², ambil A=[6,1;0,6], λ=6, dan v₁=e₁. Langkah 1: K=A−6I=[0,1;0,0], sehingga K(a,b)=(b,0). Langkah 2: Persamaan Kw=v₁ mensyaratkan b=1 dan 0=0, maka w=e₂ adalah solusi. Hasil akhir: (e₁,e₂) merupakan rantai panjang 2. Verifikasi: Ke₂=e₁ dan Ke₁=0. Latihan: Uji apakah e₂ memiliki preimage untuk K yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini menentukan perpanjangan untuk vektor tertentu, bukan panjang maksimum semua rantai operator.</p>
<h4>Keterkaitan</h4>
<p>Penyelesaian persamaan preimage memanfaatkan sistem linear dan kernel dari operator terkait. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>E. Beberapa rantai yang bersama-sama membangun ruang</h3></summary>
<p><strong>Catatan:</strong> Beberapa rantai harus dipilih agar gabungan vektornya bebas dan mencakup ruang yang dituju. Rantai yang masing-masing benar belum tentu bersama-sama membentuk basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa apakah beberapa rantai bersama-sama membentuk basis ruang.</p>
<h4>Poin bahasan</h4>
<p>Rantai-rantai yang dipilih harus bebas satu sama lain dan jumlah vektornya sama dengan dimensi ruang sasaran. Pemeriksaan rank matriks kolom memberi uji komputasional untuk syarat tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gabungan rantai menjadi basis ruang berdimensi n jika memiliki n vektor dan matriks kolomnya ber-rank n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih rantai untuk nilai eigen yang dikaji, susun semua vektornya sebagai kolom matriks P, lalu hitung rank P. Gabungan itu menjadi basis ruang sasaran jika rank P sama dengan dimensinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada ℝ³, ambil A=diag(J₂(5),[5])=[5,1,0;0,5,0;0,0,5]. Langkah 1: K=A−5I=[0,1,0;0,0,0;0,0,0], sehingga Ke₁=0, Ke₂=e₁, dan Ke₃=0. Langkah 2: Pilih rantai (e₁,e₂) serta (e₃). Hasil akhir: Gabungan memiliki tiga vektor. Verifikasi: Matriks kolom [e₁,e₂,e₃]=I₃ ber-rank 3. Latihan: Tuliskan blok restriksi pada basis ini.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini memberi uji basis dan contoh, bukan bukti umum teorema keberadaan bentuk Jordan.</p>
<h4>Keterkaitan</h4>
<p>Basis dari beberapa rantai menghubungkan konstruksi lokal dengan bentuk kanonik Jordan. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B dan §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Bentuk kanonik Jordan dan sertifikat keserupaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan dekomposisi primary dan basis rantai nilpoten menjadi bentuk kanonik Jordan, dengan menyatakan secara tegas syarat medan dan cara memverifikasi keserupaan. Bentuk kanonik bersifat teoretis; pembahasan ini tidak mengklaim bahwa algoritme numerik untuk menghitung Jordan stabil.</p>
<details>
<summary><h3>A. Teorema keberadaan Jordan pada polinomial split</h3></summary>
<p><strong>Catatan:</strong> Keberadaan bentuk kanonik memerlukan polinomial karakteristik yang terurai menjadi faktor linear di medan yang dipakai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyebutkan syarat medan yang menjamin matriks serupa dengan jumlah langsung blok Jordan.</p>
<h4>Poin bahasan</h4>
<p>Bentuk Jordan berlaku bagi operator pada ruang berdimensi hingga apabila polinomial karakteristiknya terurai menjadi faktor linear di medan dasar. Setiap nilai eigen menyumbang blok Jordan yang ukuran dan banyaknya mencakup seluruh dimensi ruang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial karakteristik χₐ(t) split di 𝔽 jika semua faktornya linear; bentuk Jordan ialah J=⊕Jₖ(λ) dengan λ∈𝔽.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan χₐ di 𝔽, uraikan ruang menjadi subruang primer, lalu pilih rantai vektor umum pada tiap subruang. Gabungkan rantai itu sebagai basis untuk memperoleh J.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[0,−1,0],[1,0,0],[0,0,3]] memiliki χₐ(t)=(t²+1)(t−3). Langkah 1: Di ℂ, faktorkan χₐ=(t−i)(t+i)(t−3), sehingga nilai eigennya i, −i, dan 3. Langkah 2: Ketiga nilai eigen berbeda, jadi bloknya J₁(i), J₁(−i), dan J₁(3). Hasil akhir: A serupa di ℂ dengan diag(i,−i,3). Verifikasi: polinom karakteristik J sama dengan χₐ. Latihan: tentukan nilai eigen A pada ℝ.</p>
<h4>Batas Cakupan</h4>
<p>Teorema ini tidak menjamin blok skalar Jordan atas medan yang tidak memuat semua akar polinomial karakteristik.</p>
<h4>Keterkaitan</h4>
<p>Dekomposisi primer menyediakan subruang yang kemudian diberi basis rantai. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>B. Dari basis chain ke matriks gabungan</h3></summary>
<p><strong>Catatan:</strong> Urutan blok boleh diubah selama kolom basis disusun ulang dengan urutan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun kolom basis rantai dan mencocokkannya dengan urutan blok Jordan yang tepat.</p>
<h4>Poin bahasan</h4>
<p>Setiap rantai untuk λ menghasilkan satu blok Jordan, dan urutan vektor dalam rantai menentukan posisi entri satu pada superdiagonal. Blok dari nilai eigen berbeda dapat ditempatkan berurutan secara bebas asalkan basis dan matriks disusun konsisten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Rantai v₁,…,vₖ memenuhi (A−λI)v₁=0 dan (A−λI)vⱼ=vⱼ₋₁; kolomnya menghasilkan Jₖ(λ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis vektor setiap rantai menurut urutan yang memenuhi relasi, gabungkan semuanya sebagai kolom P, lalu susun blok terkait dalam J. Periksa setiap rantai dan dimensinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil A=[[4,1],[0,4]], v₁=(1,0)ᵀ dan v₂=(0,1)ᵀ. Langkah 1: (A−4I)v₁=0 dan (A−4I)v₂=v₁. Langkah 2: P=[v₁ v₂]=I₂, sedangkan J₂(4)=[[4,1],[0,4]]. Hasil akhir: rantai itu menghasilkan satu blok berukuran dua. Verifikasi: AP=PJ₂(4). Latihan: tuliskan rantai untuk J₃(−1).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan membangun matriks dari rantai yang diketahui; pencarian rantai dan bukti keunikannya dibahas terpisah.</p>
<h4>Keterkaitan</h4>
<p>Penyusunan basis ini menyiapkan sertifikat keserupaan pada subbab berikutnya. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.2.</p>
</details>
<details>
<summary><h3>C. Sertifikat AP=PJ dan rank penuh</h3></summary>
<p><strong>Catatan:</strong> Persamaan AP=PJ hanya menjadi sertifikat keserupaan apabila P mempunyai rank penuh dan karenanya dapat dibalik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji persamaan keserupaan dan memastikan matriks perubahan basis dapat dibalik.</p>
<h4>Poin bahasan</h4>
<p>Persamaan AP=PJ menyatakan bahwa aksi A pada kolom-kolom P mengikuti aturan blok J. Syarat rank P=n memastikan kolom tersebut merupakan basis, sehingga persamaan setara dengan keserupaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A,J∈𝔽ⁿˣⁿ, jika AP=PJ dan rank P=n, maka P dapat dibalik dan A=PJP⁻¹.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kalikan A dengan tiap kolom P dan cocokkan dengan kolom PJ, lalu hitung rank P. Hanya jika rank P=n, simpulkan bahwa J serupa dengan A.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2,1],[0,2]], P=[[1,1],[0,1]], dan J=[[2,0],[0,2]]. Langkah 1: AP=[[2,3],[0,2]]. Langkah 2: PJ=[[2,2],[0,2]]—tidak sama; klaim sertifikat gagal. Hasil akhir: data ini tidak membuktikan keserupaan. Verifikasi: rank P=2, tetapi AP≠PJ. Latihan: cari J sehingga AP=PJ.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan AP=PJ dengan P singular tidak cukup; subbab ini tidak membahas cara menemukan semua kandidat P.</p>
<h4>Keterkaitan</h4>
<p>Sertifikat ini mengubah dugaan bentuk menjadi pemeriksaan keserupaan yang dapat diuji. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
<details>
<summary><h3>D. Bentuk real saat pasangan kompleks hadir</h3></summary>
<p><strong>Catatan:</strong> Bentuk kanonik bergantung pada medan; blok Jordan skalar dengan nilai eigen nonreal tidak membentuk matriks real.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan bentuk Jordan kompleks dari representasi blok real untuk pasangan nilai eigen konjugat.</p>
<h4>Poin bahasan</h4>
<p>Matriks real dapat memiliki nilai eigen nonreal yang muncul berpasangan sebagai z dan z̄. Di ℂ, pasangan itu memberi blok Jordan skalar, sedangkan di ℝ digunakan blok real berukuran dua, beserta perluasannya untuk rantai.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk z=a+bi, pasangan konjugatnya ialah z̄=a−bi; blok real dasar ialah C(z)=[[a,−b],[b,a]].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan medan terlebih dahulu; jika bekerja di ℂ, gunakan nilai eigen dan blok Jordan skalar. Jika bekerja di ℝ, pasangkan nilai eigen konjugat dan gunakan representasi real yang sesuai.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: R=[[3,−2],[2,3]] bekerja di ℝ. Langkah 1: det(tI−R)=t²−6t+13, sehingga nilai eigennya 3+2i dan 3−2i di ℂ. Langkah 2: R sendiri sama dengan C(3+2i), dengan a=3 dan b=2. Hasil akhir: bentuk realnya satu blok berukuran dua, bukan diagonal real. Verifikasi: C(3+2i) memiliki polinom t²−6t+13. Latihan: tentukan nilai eigennya di ℝ dan ℂ.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak mengembangkan bentuk kanonik real lengkap atau bentuk rasional untuk medan yang tidak split.</p>
<h4>Keterkaitan</h4>
<p>Pemilihan medan menentukan apakah nilai eigen konjugat ditulis sebagai blok skalar atau blok real. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.5; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D.</p>
</details>
<details>
<summary><h3>E. Keunikan blok bukan keunikan P</h3></summary>
<p><strong>Catatan:</strong> Urutan blok dapat berubah tanpa mengubah tipe Jordan, tetapi ukuran blok untuk setiap nilai eigen merupakan data yang menentukan tipe tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan keunikan tipe blok Jordan dari ketidakunikan basis perubahan P.</p>
<h4>Poin bahasan</h4>
<p>Untuk setiap nilai eigen, multiset ukuran blok Jordan ditentukan oleh operator dan tidak bergantung pada pilihan basis rantai. Matriks P dapat berbeda, dan urutan blok dapat berubah, tetapi perubahan itu tidak mengubah tipe keserupaan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tipe Jordan mencatat nilai eigen serta multiset ukuran bloknya; permutasi blok tidak mengubah tipe tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan blok menurut nilai eigen, bandingkan ukuran blok pada setiap kelompok, lalu abaikan urutan penyajiannya. Tipe berbeda menolak kemungkinan keserupaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: J=J₂(1)⊕[3] dan K=[3]⊕J₂(1). Langkah 1: J memiliki blok berukuran dua untuk 1 dan blok berukuran satu untuk 3. Langkah 2: K memuat blok yang sama, hanya urutannya berbeda. Hasil akhir: J dan K serupa melalui permutasi blok. Verifikasi: keduanya memiliki polinomial karakteristik (t−1)²(t−3). Latihan: bandingkan J₂(1)⊕[3] dengan [1]⊕J₂(3).</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini menyatakan keunikan tipe, bukan membuktikan rumus nullitas atau menentukan semua matriks P yang sah.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan tipe blok menyiapkan klasifikasi keserupaan melalui invariannya. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.2.</p>
</details>
<details>
<summary><h3>F. Kasus scalar matrix dan ukuran satu</h3></summary>
<p><strong>Catatan:</strong> Nilai eigen berulang tidak dengan sendirinya menghasilkan satu blok panjang; entri di luar diagonal menentukan struktur rantai.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengenali matriks skalar sebagai jumlah blok Jordan berukuran satu.</p>
<h4>Poin bahasan</h4>
<p>Pada A=λIₙ, setiap vektor tak nol merupakan vektor eigen dan tidak ada rantai umum yang lebih panjang. Karena itu, bentuk Jordan memuat n blok berukuran satu, meskipun semua nilai eigen sama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks skalar λIₙ memenuhi A−λIₙ=0; bentuk Jordannya ialah ⊕₁ⁿJ₁(λ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung A−λI dan kernel-nya. Jika A=λIₙ, kernel berdimensi n dan nilpoten terkait bernilai nol, sehingga setiap blok berukuran satu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=−3I₄. Langkah 1: A+3I₄=0, sehingga kernel-nya berdimensi empat. Langkah 2: Setiap basis menghasilkan empat vektor eigen bebas dan tidak ada rantai umum yang lebih panjang. Hasil akhir: J=J₁(−3)⊕J₁(−3)⊕J₁(−3)⊕J₁(−3). Verifikasi: J=−3I₄=A. Latihan: tentukan ukuran blok untuk 5I₂.</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan ini khusus untuk matriks skalar; nilai eigen berulang pada matriks lain tidak menentukan ukuran blok.</p>
<h4>Keterkaitan</h4>
<p>Kasus skalar menjadi pembanding dasar bagi matriks dengan rantai Jordan lebih panjang. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Membaca ukuran blok dari kernel pangkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan informasi tentang bentuk Jordan dari nullitas pangkat A−λI. Dengan menghitung perubahan nullitas secara bertahap, pembaca dapat menentukan banyak blok, ukuran setiap blok, multiplisitas eigen, dan keserupaan matriks yang dapat didiagonalkan ke bentuk Jordan pada medan yang sesuai.</p>
<details>
<summary><h3>A. Kontribusi satu blok pada nullitas</h3></summary>
<p><strong>Catatan:</strong> Rumus untuk satu blok Jordan menjelaskan bagaimana panjang rantai membatasi pertumbuhan kernel pangkat. Pemahaman lokal ini diperlukan sebelum kontribusi beberapa blok dijumlahkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa nullitas pangkat ke-k dari satu blok berukuran s ialah min(k,s).</p>
<h4>Poin bahasan</h4>
<p>Setelah dikurangi λI, satu blok Jordan menjadi matriks nilpoten dengan satu rantai basis. Pangkat ke-k menggeser vektor sepanjang rantai sejauh k tempat.</p>
<h4>Definisi &amp; notasi</h4>
<p>J_s(λ) ialah blok Jordan berukuran s; d_k=dim ker(J_s(λ)−λI)ᵏ, dengan k bilangan bulat tak negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kurangi λI untuk memperoleh bagian nilpoten N, lalu hitung Nᵏ pada basis rantai. Tentukan vektor basis yang menjadi nol dan hitung dimensinya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: J₃(5)−5I=N, dengan satu rantai e₁→0, e₂→e₁, e₃→e₂. Langkah 1: N memiliki kernel ⟨e₁⟩. Langkah 2: N² mematikan e₁,e₂. Hasil akhir: d₁=1, d₂=2, d₃=3. Verifikasi: N³=0. Latihan: hitung d₁,…,d₄ untuk J₄(−1).</p>
<h4>Batas Cakupan</h4>
<p>Hasil berlaku untuk k≥0; blok dengan eigenvalue lain μ≠λ tidak menambah kernel pangkat J_s(μ)−λI.</p>
<h4>Keterkaitan</h4>
<p>Hasil lokal ini menjadi dasar penjumlahan kontribusi pada subbab B dan memakai rantai Jordan yang dibahas sebelumnya. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>B. Kenaikan nullitas menghitung blok panjang minimal</h3></summary>
<p><strong>Catatan:</strong> Selisih dua nullitas berurutan mengukur jumlah blok yang belum habis oleh pangkat sebelumnya. Rumus ini mengikuti langsung dari kontribusi setiap blok dan sifat penjumlahan kernel pada bentuk Jordan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan jumlah blok Jordan berukuran sekurang-kurangnya k dari kenaikan nullitas.</p>
<h4>Poin bahasan</h4>
<p>Nullitas pada jumlah langsung merupakan jumlah nullitas tiap blok. Selisih berurutan dari jumlah tersebut menghitung blok yang panjangnya mencapai k.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A−λI, tetapkan d₀=0 dan b_≥k=d_k−dₖ₋₁; b_≥k menyatakan banyak blok berukuran sekurang-kurangnya k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung d_k dan dₖ₋₁, lalu ambil selisihnya. Ulangi untuk setiap k; hasilnya harus bilangan bulat tak negatif dan tidak meningkat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: pada A=J₃(0)⊕J₁(0), hitung nullitas bertahap. Langkah 1: d₀=0, d₁=2, d₂=3. Langkah 2: d₃=4. Hasil akhir: kenaikannya 2,1,1, sehingga ada dua blok dengan panjang minimal 1, satu dengan panjang minimal 2 dan 3. Verifikasi: jumlah ukuran blok 3+1=4. Latihan: tentukan kenaikan untuk J₂(4)⊕J₄(4).</p>
<h4>Batas Cakupan</h4>
<p>d_k dihitung pada seluruh ruang untuk A−λI; komponen dengan eigenvalue berbeda tidak menyumbang nullitas.</p>
<h4>Keterkaitan</h4>
<p>Kenaikan ini menjadi data awal untuk merekonstruksi ukuran tepat setiap blok pada subbab C. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>C. Merekonstruksi multiset ukuran blok</h3></summary>
<p><strong>Catatan:</strong> Selisih kenaikan nullitas menghasilkan banyak blok dengan panjang tepat tertentu. Karena itu, urutan nullitas bukan hanya membatasi kemungkinan bentuk Jordan, tetapi menentukan seluruh multiset ukuran blok untuk suatu eigenvalue.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi banyak blok Jordan dengan setiap ukuran tepat dari urutan nullitas.</p>
<h4>Poin bahasan</h4>
<p>Selisih pertama menghitung blok sepanjang ambang tertentu atau lebih panjang. Selisih kedua menghitung blok yang panjangnya tepat pada ambang tersebut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Banyak blok berukuran tepat k ialah b₌k=b_≥k−b_≥k₊₁=2d_k−dₖ₋₁−dₖ₊₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun d₀,d₁,… hingga nilainya stabil. Hitung kenaikan berurutan, lalu selisihkan kenaikan bertetangga dan periksa jumlah ukuran seluruh blok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: untuk A=J₄(2)⊕J₂(2), nullitasnya d₀,…,d₄=0,2,4,5,6. Langkah 1: kenaikan d_k−dₖ₋₁ ialah 2,2,1,1. Langkah 2: selisih kenaikan memberi 0,1,0,1 blok tepat ukuran 1–4. Hasil akhir: satu blok ukuran 2 dan satu ukuran 4. Verifikasi: 2+4=6. Latihan: rekonstruksi blok dari d=(0,3,5,6,6).</p>
<h4>Batas Cakupan</h4>
<p>Data sah harus berupa bilangan bulat tak negatif dengan kenaikan tak meningkat dan akhirnya nol.</p>
<h4>Keterkaitan</h4>
<p>Rekonstruksi ini menyediakan uji konsistensi sebelum bentuk Jordan digunakan untuk klasifikasi. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.2.</p>
</details>
<details>
<summary><h3>D. Dua multiplisitas dan blok terbesar</h3></summary>
<p><strong>Catatan:</strong> Nullitas kernel pertama, nilai stabil nullitas, dan titik saat urutan nullitas berhenti bertambah memuat tiga informasi berbeda. Ketiganya menghubungkan struktur blok dengan multiplisitas eigen dan derajat faktor terkait dalam polinomial minimal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memperoleh multiplisitas geometrik, aljabar, dan ukuran blok terbesar dari data nullitas.</p>
<h4>Poin bahasan</h4>
<p>Kernel pertama menghitung banyak blok, sedangkan nullitas stabil menghitung dimensi ruang eigen tergeneralisasi. Pangkat pertama yang stabil menunjukkan ukuran blok maksimum.</p>
<h4>Definisi &amp; notasi</h4>
<p>m_geo(λ)=d₁; m_alg(λ)=d stabil; ukuran blok terbesar ialah k pertama dengan d_k=dₖ₊₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung d₁ untuk memperoleh m_geo, lalu teruskan pangkat sampai nullitas stabil. Selisih indeks awal stabil menunjukkan ukuran blok terbesar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: misalkan A=J₃(−2)⊕J₂(−2)⊕[1]. Langkah 1: untuk λ=−2, d₁=2 karena ada dua blok. Langkah 2: d₂=4 dan d₃=5, lalu stabil. Hasil akhir: m_geo=2, m_alg=5, dan blok terbesar berukuran 3. Verifikasi: dimensinya 3+2=5. Latihan: tentukan ketiga data bagi J₄(0)⊕J₁(0).</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan berlaku per eigenvalue; kaitan ukuran blok terbesar dengan polinomial minimal memerlukan definisi polinomial minimal.</p>
<h4>Keterkaitan</h4>
<p>Data ini melengkapi multiplisitas yang diperkenalkan sebelumnya dan menyiapkan pembahasan polinomial minimal. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.B.</p>
</details>
<details>
<summary><h3>E. Klasifikasi keserupaan menggunakan data semua nilai</h3></summary>
<p><strong>Catatan:</strong> Kesamaan polinomial karakteristik saja tidak menjamin keserupaan, sebab polinomial itu tidak selalu menentukan ukuran blok. Untuk matriks yang memiliki bentuk Jordan pada medan yang digunakan, data blok bagi setiap eigenvalue menentukan kelas keserupaannya secara lengkap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membandingkan dua matriks melalui spektrum dan urutan nullitas untuk menguji keserupaan.</p>
<h4>Poin bahasan</h4>
<p>Setiap eigenvalue memiliki urutan nullitas yang mencatat ukuran blok terkait. Kesamaan semua urutan tersebut setara dengan kesamaan multiset blok Jordan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua bentuk Jordan serupa tepat ketika, untuk setiap λ, multiset blok J_s(λ) keduanya sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan eigenvalue dan multiplisitas aljabarnya, kemudian cocokkan d_k untuk setiap λ hingga stabil. Nyatakan serupa hanya jika seluruh data cocok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: bandingkan A=J₃(1)⊕[1] dan B=J₂(1)⊕J₂(1). Langkah 1: keduanya berdimensi 4 dan memiliki polinomial karakteristik (t−1)⁴. Langkah 2: d₁(A)=2, sedangkan d₁(B)=2, tetapi d₂(A)=3 dan d₂(B)=4. Hasil akhir: keduanya tidak serupa. Verifikasi: urutan nullitas berbeda. Latihan: bandingkan J₂(0)⊕[3] dengan [0]⊕[0]⊕[3].</p>
<h4>Batas Cakupan</h4>
<p>Gunakan medan tempat polinomial karakteristik terurai dan bentuk Jordan tersedia; kesamaan ukuran total saja tidak cukup.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini menyempurnakan perbandingan spektrum dengan seluruh informasi ukuran blok dan menutup rangkaian pembacaan nullitas. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Cayley–Hamilton melalui struktur Jordan</h2></summary>
<p><strong>Catatan:</strong> Identitas polinomial operator dibuktikan melalui struktur blok, bukan dengan substitusi yang tidak sah ke dalam determinan.</p>
<details>
<summary><h3>A. Evaluasi polinomial pada matriks</h3></summary>
<p><strong>Catatan:</strong> Suku konstanta polinomial dikalikan dengan matriks identitas, bukan ditambahkan pada setiap entri matriks.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengevaluasi polinomial pada matriks persegi dengan koefisien skalar.</p>
<h4>Poin bahasan</h4>
<p>Evaluasi polinomial menggunakan pangkat matriks dan matriks identitas sebagai pengganti skalar satu. Suku konstanta dikalikan dengan identitas agar semua suku dapat dijumlahkan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk p(t)=Σaₖtᵏ dan A∈𝔽ⁿˣⁿ, p(A)=ΣaₖAᵏ, dengan A⁰=I dan a₀ berarti a₀I.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Urutkan suku p(t), hitung setiap pangkat A yang diperlukan, kalikan dengan koefisiennya, lalu jumlahkan matriks berukuran sama, termasuk suku a₀I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil A=[[1,2],[0,1]] dan p(t)=t²−2t+1. Langkah 1: tulis N=A−I=[[0,2],[0,0]], sehingga N²=0 dan A²=[[1,4],[0,1]]. Langkah 2: hitung p(A)=A²−2A+I. Hasil akhir: p(A)=[[0,0],[0,0]]. Verifikasi: setiap entri hasil penjumlahan bernilai nol. Latihan: hitung q(A) untuk q(t)=t−1.</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan berlaku untuk matriks persegi; evaluasi polinomial bukan penerapan polinomial secara terpisah pada tiap entri.</p>
<h4>Keterkaitan</h4>
<p>Evaluasi ini menjadi dasar identitas Cayley–Hamilton pada subbab B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B.</p>
</details>
<details>
<summary><h3>B. Bukti Cayley–Hamilton dari blok</h3></summary>
<p><strong>Catatan:</strong> Urutan teorema harus dijaga agar bukti tidak menggunakan hasil tentang bentuk Jordan secara melingkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan bukti Cayley–Hamilton melalui blok Jordan dan keserupaan.</p>
<h4>Poin bahasan</h4>
<p>Setiap blok Jordan memiliki bagian nilpoten yang pangkatnya akhirnya nol. Faktor karakteristik blok tersebut memusnahkan blok, lalu keserupaan memindahkan identitas ke matriks asal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Blok Jₛ(λ)=λI+N dengan Nˢ=0 memiliki polinomial karakteristik (t−λ)ˢ, sehingga Jₛ(λ) dimusnahkan oleh faktor itu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Uraikan A menjadi blok Jordan di atas ℂ, gunakan faktor karakteristik tiap blok untuk memusnahkannya, lalu gabungkan faktor dan kembalikan hasil melalui keserupaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil B=J₂(2)=[[2,1],[0,2]]. Langkah 1: hitung B−2I=[[0,1],[0,0]]. Langkah 2: kuadratkan matriks itu untuk memperoleh matriks nol. Hasil akhir: (B−2I)²=0, sesuai χ_B(t)=(t−2)². Verifikasi: χ_B(B)=0. Latihan: tentukan pangkat nilpoten B−2I dan faktor karakteristik blok J₃(−1).</p>
<h4>Batas Cakupan</h4>
<p>Bukti memakai keberadaan bentuk Jordan di atas ℂ; untuk matriks real, identitas yang diperoleh tetap berlaku atas ℝ.</p>
<h4>Keterkaitan</h4>
<p>Argumen ini menghubungkan blok Jordan dengan teorema Cayley–Hamilton tanpa mengandaikan teorema tersebut. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1–§7.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D.</p>
</details>
<details>
<summary><h3>C. Pemeriksaan CH pada matriks kecil</h3></summary>
<p><strong>Catatan:</strong> Pemeriksaan identitas mencakup semua entri matriks, termasuk entri di luar diagonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memeriksa identitas Cayley–Hamilton dengan perhitungan matriks lengkap.</p>
<h4>Poin bahasan</h4>
<p>Polinomial karakteristik menentukan kombinasi pangkat matriks yang harus bernilai nol. Perhitungan setiap entri memastikan bahwa hasilnya benar-benar matriks nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk matriks persegi A, χ_A(t)=det(tI−A); teorema menyatakan χ_A(A)=0, dengan 0 matriks nol berukuran sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung χ_A(t) dari determinan, ganti t dengan A menggunakan evaluasi polinomial, lalu hitung jumlah matriks dan periksa setiap entri hasilnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil C=[[0,1],[-2,3]]. Langkah 1: χ_C(t)=det(tI−C)=t²−3t+2. Langkah 2: C²=[[−2,3],[-6,7]], sehingga C²−3C+2I=[[0,0],[0,0]]. Hasil akhir: χ_C(C)=0. Verifikasi: entri diagonal dan di luar diagonal semuanya nol. Latihan: hitung χ_D dan periksa identitas Cayley–Hamilton secara langsung untuk D = [[1,2],[3,4]].</p>
<h4>Batas Cakupan</h4>
<p>Contoh berukuran dua hanya memeriksa satu kasus; perhitungan ini bukan pengganti bukti teorema untuk semua matriks persegi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan evaluasi polinomial dari subbab A dan mengilustrasikan hasil subbab B. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1.</p>
</details>
<details>
<summary><h3>D. Mengurangi pangkat tinggi</h3></summary>
<p><strong>Catatan:</strong> Reduksi pangkat melalui polinomial karakteristik sering lebih ringkas daripada menghitung pangkat matriks berulang kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mereduksi pangkat tinggi matriks menggunakan sisa pembagian polinomial karakteristik.</p>
<h4>Poin bahasan</h4>
<p>Teorema Cayley–Hamilton memungkinkan penggantian polinomial oleh sisanya modulo polinomial karakteristik. Akibatnya, pangkat tinggi dapat ditulis menggunakan pangkat yang lebih rendah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika p=qχ_A+r, maka p(A)=r(A), sebab χ_A(A)=0; sisa r berderajat kurang dari derajat χ_A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bagi polinomial yang akan dievaluasi dengan χ_A, tentukan sisanya, evaluasi sisa pada A, lalu periksa hasil dengan relasi pangkat yang diberikan χ_A(A)=0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil D=diag(0,3), sehingga χ_D(t)=t²−3t. Langkah 1: dari χ_D(D)=0 diperoleh D²=3D. Langkah 2: kalikan relasi itu untuk memperoleh D⁵=3⁴D. Hasil akhir: D⁵=81D=diag(0,243). Verifikasi: pangkat kelima elemen diagonal 0 dan 3 masing-masing adalah 0 dan 243. Latihan: reduksi t⁶ modulo t²−3t.</p>
<h4>Batas Cakupan</h4>
<p>Polinomial karakteristik selalu dapat digunakan; polinomial minimal dapat memberi reduksi lebih tajam, tetapi tidak dibahas di sini.</p>
<h4>Keterkaitan</h4>
<p>Reduksi ini menjadi lebih ringkas jika memakai polinomial minimal, yang dibahas pada bab berikutnya. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B.</p>
</details>
<details>
<summary><h3>E. Menolak bukti substitusi determinan yang keliru</h3></summary>
<p><strong>Catatan:</strong> Audit bukti harus membedakan jenis objek yang muncul, bukan sekadar menerima kesimpulan yang ditulis sebagai nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan kesalahan substitusi matriks langsung ke dalam definisi determinan.</p>
<h4>Poin bahasan</h4>
<p>Determinannya membentuk polinomial skalar dengan variabel skalar, sedangkan evaluasi polinomial menghasilkan matriks. Mencampurkan kedua operasi tanpa pembenaran tidak membuktikan identitas Cayley–Hamilton.</p>
<h4>Definisi &amp; notasi</h4>
<p>χ_A(t)=det(tI−A) adalah polinomial skalar dalam t; χ_A(A) didefinisikan dengan evaluasi polinomial, bukan determinan bermasukan matriks.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa dahulu jenis variabel pada determinan, bedakan determinan dari evaluasi polinomial, lalu gunakan bukti blok Jordan atau teorema yang telah dibuktikan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil R=[[0,−1],[1,0]]. Langkah 1: χ_R(t)=det(tI−R)=t²+1, polinomial skalar. Langkah 2: evaluasi yang sah memberi χ_R(R)=R²+I. Hasil akhir: R²=−I, jadi χ_R(R)=0. Verifikasi: hasil evaluasi adalah matriks nol, bukan nilai determinan skalar. Latihan: jelaskan perbedaan jenis objek antara det(0) dan χ_R(R).</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengaudit satu kekeliruan pembuktian; pembahasan tidak mencakup teori umum determinan bermasukan operator.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan ini mengarahkan pembaca kembali ke evaluasi yang sah pada subbab A dan bukti pada subbab B. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.1.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Polinomial minimal dan kriteria diagonalisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menentukan pemusnah monik terkecil suatu operator dan menggunakan faktor serta eksponennya untuk menguji diagonalisasi. Pembahasan berfokus pada ruang berdimensi hingga atas medan, dengan perhatian khusus pada syarat pemfaktoran di medan yang dipakai.</p>
<details>
<summary><h3>A. Keberadaan dan definisi polinomial minimal</h3></summary>
<p><strong>Catatan:</strong> Syarat monik menghapus ketidakunikan akibat perkalian dengan skalar taknol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan dan menjelaskan keberadaan polinomial minimal monik suatu matriks.</p>
<h4>Poin bahasan</h4>
<p>Setiap matriks persegi memiliki polinomial taknol yang memusnahkannya, sebagaimana dijamin teorema Cayley–Hamilton. Polinomial minimal dipilih dengan derajat terkecil, lalu dibuat monik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ 𝔽ⁿˣⁿ, m_A ialah polinomial monik berderajat terkecil dengan m_A(A)=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung polinomial karakteristik χ_A, lalu gunakan χ_A(A)=0 untuk menjamin keberadaan. Pilih pemusnah taknol berderajat terkecil dan bagi dengan koefisien utamanya agar monik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(3,3,−1). Langkah 1: Untuk p(t)=t−3, p(A)=diag(0,0,−4), jadi p bukan pemusnah. Langkah 2: Untuk q(t)=(t−3)(t+1), q(A)=0. Hasil akhir: m_A(t)=(t−3)(t+1), sebab kedua nilai diagonal harus menjadi akar setiap pemusnah. Verifikasi: m_A monik dan berderajat terkecil. Latihan: tentukan m_A untuk A=4I₂.</p>
<h4>Batas Cakupan</h4>
<p>Keberadaan dibahas untuk matriks berdimensi hingga atas medan; bentuk Jordan belum diperlukan pada bagian ini.</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar argumen divisibilitas pada subbab berikutnya dan melengkapi penggunaan Cayley–Hamilton. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4 dan §7.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B.</p>
</details>
<details>
<summary><h3>B. Divisibilitas dan keunikan polinomial minimal</h3></summary>
<p><strong>Catatan:</strong> Minimalitas merujuk pada derajat terkecil, bukan pada ukuran koefisien.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan polinomial minimal membagi setiap pemusnah polinomial.</p>
<h4>Poin bahasan</h4>
<p>Algoritma pembagian polinomial menghasilkan hasil bagi dan sisa berderajat lebih rendah. Evaluasi pada A serta minimalitas memaksa sisa itu nol, sehingga pembagian tepat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika p(A)=0, tulis p=qm_A+r dengan r=0 atau deg r&lt;deg m_A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bagi p dengan m_A, lalu evaluasi identitasnya pada A. Karena p(A)=m_A(A)=0, diperoleh r(A)=0; minimalitas meniadakan sisa taknol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(1,−2,1). Langkah 1: m_A(t)=(t−1)(t+2). Langkah 2: χ_A(t)=(t−1)²(t+2)=m_A(t)(t−1). Hasil akhir: m_A membagi χ_A, sedangkan χ_A bukan polinomial minimal karena derajatnya lebih besar. Verifikasi: m_A(A)=0 dan tidak satu pun faktor linear dapat dihilangkan. Latihan: tulis hasil bagi χ_A oleh m_A.</p>
<h4>Batas Cakupan</h4>
<p>Argumen memakai pembagian polinomial atas medan dan tidak mengasumsikan bahwa polinomial terfaktorkan linear.</p>
<h4>Keterkaitan</h4>
<p>Divisibilitas ini memberi hubungan penting antara m_A dan χ_A, yang akan dipakai untuk membandingkan akar serta derajatnya. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.4.</p>
</details>
<details>
<summary><h3>C. Polinomial minimal versus karakteristik</h3></summary>
<p><strong>Catatan:</strong> Polinomial minimal dan karakteristik dapat memiliki akar yang sama, tetapi eksponen faktornya tidak selalu sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan informasi akar dan eksponen pada kedua polinomial.</p>
<h4>Poin bahasan</h4>
<p>Polinomial minimal membagi polinomial karakteristik, sehingga derajatnya tidak melebihi dimensi matriks. Pada medan pemisah, keduanya memiliki akar yang sama sebagai nilai eigen, tetapi kelipatannya dapat berbeda.</p>
<h4>Definisi &amp; notasi</h4>
<p>χ_A(t)=det(tI−A); m_A|χ_A dan akar keduanya sama pada medan pemisah χ_A.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan m_A|χ_A untuk membandingkan faktor. Setiap nilai eigen λ memenuhi m_A(λ)=0; sebaliknya, setiap akar m_A membatalkan χ_A dan karena itu merupakan nilai eigen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: B=diag(5,5,5). Langkah 1: χ_B(t)=(t−5)³ dari hasil kali faktor diagonal. Langkah 2: (B−5I)=0, sehingga polinomial t−5 memusnahkan B. Hasil akhir: m_B(t)=t−5, berbeda dari χ_B dalam eksponen, tetapi berakar sama. Verifikasi: m_B|χ_B. Latihan: bandingkan akar dan derajat kedua polinomial untuk C=diag(0,0,7).</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan akar dinyatakan pada medan pemisah; kesamaan akar tidak menyatakan kesamaan kelipatan atau polinomial.</p>
<h4>Keterkaitan</h4>
<p>Perbandingan ini menyiapkan pembacaan eksponen dari bentuk blok pada subbab berikutnya. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B.</p>
</details>
<details>
<summary><h3>D. Eksponen minimal dari blok terbesar</h3></summary>
<p><strong>Catatan:</strong> Untuk setiap nilai eigen, eksponen dalam polinomial minimal ditentukan oleh blok Jordan terbesar, bukan jumlah ukuran semua bloknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membaca eksponen faktor minimal dari ukuran blok Jordan terbesar.</p>
<h4>Poin bahasan</h4>
<p>Pada blok Jordan J_s(λ), bagian nilpotennya berindeks s. Faktor (t−λ) harus berpangkat s agar memusnahkan blok tersebut, sedangkan pangkat yang lebih kecil tidak cukup.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika ukuran terbesar blok bagi λ ialah s_λ, faktor minimalnya ialah (t−λ)ˢλ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan blok menurut nilai eigen, cari ukuran terbesar tiap kelompok, lalu pasangkan dengan faktor terkait. Kalikan faktor-faktor untuk nilai eigen berbeda.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: M memiliki blok J₃(0) dan J₁(0), serta blok J₂(4). Langkah 1: Untuk λ=0, ukuran terbesar ialah 3, sehingga diperlukan faktor t³. Langkah 2: Untuk λ=4, ukuran terbesar ialah 2, sehingga diperlukan faktor (t−4)². Hasil akhir: m_M(t)=t³(t−4)². Verifikasi: setiap blok dimusnahkan dan mengurangi salah satu eksponen membuat blok terbesar terkait tidak termusnahkan. Latihan: tentukan derajat m_M.</p>
<h4>Batas Cakupan</h4>
<p>Rumus digunakan saat matriks memiliki bentuk Jordan atas medan yang memuat semua nilai eigennya.</p>
<h4>Keterkaitan</h4>
<p>Ukuran blok terbesar menjelaskan mengapa pangkat faktor membedakan matriks yang akarnya sama. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1–§7.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D.</p>
</details>
<details>
<summary><h3>E. Dapat didiagonalkan iff minimal split tanpa pengulangan</h3></summary>
<p><strong>Catatan:</strong> Kriteria ini mensyaratkan faktor linear atas medan yang sedang dipakai sekaligus tidak adanya faktor berulang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji diagonalisasi dengan pemfaktoran polinomial minimal.</p>
<h4>Poin bahasan</h4>
<p>Matriks dapat didiagonalkan atas 𝔽 tepat ketika polinomial minimal terurai menjadi faktor linear berbeda di 𝔽. Syarat tanpa pengulangan saja belum cukup jika medan tidak memuat semua akarnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>A dapat didiagonalkan atas 𝔽 iff m_A(t)=∏(t−λᵢ) dengan λᵢ berbeda dan λᵢ∈𝔽.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan m_A di medan yang dimaksud, lalu periksa apakah semua faktor linear dan berbeda. Jika ya, A dapat didiagonalkan; jika tidak, A tidak dapat didiagonalkan di medan itu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: R=[[0,−1],[1,0]]. Langkah 1: R²=−I, jadi m_R(t)=t²+1. Langkah 2: Di ℝ, t²+1 tidak terurai menjadi faktor linear; di ℂ, faktornya (t−i)(t+i), dengan akar berbeda. Hasil akhir: R tidak dapat didiagonalkan atas ℝ, tetapi dapat didiagonalkan atas ℂ. Verifikasi: syarat medan mengubah kesimpulan. Latihan: uji diagonalisasi atas ℂ untuk diag(2,−3).</p>
<h4>Batas Cakupan</h4>
<p>Kriteria berlaku untuk ruang berdimensi hingga; pengujian selalu dilakukan relatif terhadap medan yang dinyatakan.</p>
<h4>Keterkaitan</h4>
<p>Kriteria ini merangkum hubungan polinomial minimal, medan, dan keberadaan basis eigen. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Fungsi polinomial dan pangkat pada blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengembangkan cara menggunakan bentuk kanonik untuk menghitung polinomial matriks dan pangkat blok secara eksak. Fokusnya ialah memindahkan perhitungan melalui keserupaan, membaca perubahan spektrum, memanfaatkan interpolasi pada matriks yang dapat didiagonalkan, serta mengenali pengaruh bagian nilpoten. Pembahasan dibatasi pada polinomial dan pangkat bulat tak negatif; kalkulus matriks dan metode produksi numerik tidak dibahas.</p>
<details>
<summary><h3>A. Evaluasi polinomial memelihara keserupaan</h3></summary>
<p><strong>Catatan:</strong> Keserupaan memudahkan evaluasi polinomial dengan memindahkan perhitungan ke bentuk yang lebih sederhana, tanpa mengubah hasil melalui operasi per entri.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dan memakai identitas evaluasi polinomial pada matriks-matriks yang serupa.</p>
<h4>Poin bahasan</h4>
<p>Evaluasi polinomial menghormati penjumlahan, perkalian skalar, dan perkalian matriks berulang. Suku konstanta harus diperlakukan sebagai kelipatan matriks identitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A=PJP⁻¹ dan p(t)=Σaᵢtⁱ, maka p(A)=Pp(J)P⁻¹, dengan P dapat dibalik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Mulailah dengan membuktikan Aⁱ=PJⁱP⁻¹ melalui induksi. Kalikan tiap identitas dengan koefisien aᵢ, jumlahkan, lalu gunakan PP⁻¹=I pada suku konstanta.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: P=[[1,1],[0,1]], J=[[2,0],[0,4]], dan p(t)=t²+1. Langkah 1: P⁻¹=[[1,−1],[0,1]], sehingga A=PJP⁻¹=[[2,2],[0,4]]. Langkah 2: A²+I=[[5,12],[0,17]], sedangkan P(J²+I)P⁻¹ menghasilkan matriks yang sama. Hasil akhir: p(A)=Pp(J)P⁻¹=[[5,12],[0,17]]. Verifikasi: J²+I=diag(5,17). Latihan: ulangi untuk q(t)=2t−3.</p>
<h4>Batas Cakupan</h4>
<p>Identitas ini berlaku untuk polinomial berkoefisien dalam medan yang memuat entri matriks; seri tak hingga memerlukan syarat konvergensi.</p>
<h4>Keterkaitan</h4>
<p>Identitas ini menjadi dasar evaluasi pada bentuk Jordan di bagian berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3.</p>
</details>
<details>
<summary><h3>B. Pemetaan spektral untuk polinomial</h3></summary>
<p><strong>Catatan:</strong> Pemetaan nilai eigen melalui p tidak selalu mempertahankan jumlah nilai berbeda atau ukuran blok Jordan. Nilai yang berbeda dapat dipetakan ke bilangan yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan spektrum p(A) dan memahami pengaruh nilai eigen yang bertabrakan.</p>
<h4>Poin bahasan</h4>
<p>Segitiga atas memperlihatkan nilai p(λ) pada diagonal p(A). Pemetaan spektral menentukan himpunan nilai eigen, tetapi multiplisitas perlu dibaca dari bentuk matriks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk matriks kompleks A dan polinomial p, σ(p(A))={p(λ): λ∈σ(A)}; σ menyatakan himpunan nilai eigen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah A ke bentuk segitiga atas atau Jordan. Terapkan p pada bentuk tersebut, baca diagonalnya, lalu hitung multiplisitas dari karakteristik p(A).</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(−1,2,5) dan p(t)=t²−4t. Langkah 1: nilai diagonal p(A) diperoleh dari p(−1)=5, p(2)=−4, dan p(5)=5. Langkah 2: p(A)=diag(5,−4,5). Hasil akhir: σ(p(A))={5,−4}; multiplisitas aljabar 5 ialah 2 dan −4 ialah 1. Verifikasi: χp(A)(t)=(t−5)²(t+4). Latihan: tentukan σ(q(A)) untuk q(t)=t+1.</p>
<h4>Batas Cakupan</h4>
<p>Pemetaan spektral tidak menentukan ukuran blok Jordan p(A) hanya dari nilai eigen; tabrakan nilai dapat mengubah struktur blok.</p>
<h4>Keterkaitan</h4>
<p>Bagian ini menerapkan persamaan karakteristik dan bentuk Jordan untuk membaca spektrum hasil evaluasi. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.D.</p>
</details>
<details>
<summary><h3>C. Interpolasi polinomial pada matriks dapat didiagonalkan</h3></summary>
<p><strong>Catatan:</strong> Pada matriks yang dapat didiagonalkan, nilai polinomial di setiap nilai eigen sudah menentukan polinomial matriks. Kesimpulan ini tidak berlaku begitu saja pada blok Jordan nontrivial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun p(A) dari nilai p pada nilai eigen berbeda saat A dapat didiagonalkan.</p>
<h4>Poin bahasan</h4>
<p>Polinomial Lagrange membangun proyektor-proyektor pada ruang eigen yang berbeda. Dengan proyektor itu, evaluasi p(A) hanya memerlukan nilai p(λⱼ).</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk λⱼ berbeda, Πⱼ=∏ₖ≠ⱼ(A−λₖI)/(λⱼ−λₖ), dan p(A)=Σⱼp(λⱼ)Πⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan nilai eigen berbeda dan bentuk Πⱼ dengan polinomial Lagrange. Kalikan tiap proyektor dengan p(λⱼ), jumlahkan, lalu periksa aksi pada basis eigen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(0,3,6) dan p(t)=t²+2. Langkah 1: proyektor Lagrange untuk tiga nilai eigen adalah Π₀=(A−3I)(A−6I)/18, Π₃=−A(A−6I)/9, dan Π₆=A(A−3I)/18. Langkah 2: p(0)=2, p(3)=11, p(6)=38. Hasil akhir: p(A)=2Π₀+11Π₃+38Π₆=diag(2,11,38). Verifikasi: hasil sama dengan A²+2I. Latihan: bentuk proyektor spektral A.</p>
<h4>Batas Cakupan</h4>
<p>Rumus memerlukan A dapat didiagonalkan dan nilai eigen berbeda pada daftar proyektor; blok Jordan panjang memerlukan data turunan.</p>
<h4>Keterkaitan</h4>
<p>Interpolasi ini memberi bentuk eksplisit bagi fungsi polinomial pada matriks yang dapat didiagonalkan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.D.</p>
</details>
<details>
<summary><h3>D. Pangkat blok Jordan dengan binomial hingga</h3></summary>
<p><strong>Catatan:</strong> Pangkat blok Jordan mengandung kontribusi nilpoten yang tidak tampak dari nilai eigen saja. Kontribusi tersebut dapat menghasilkan faktor yang bergantung pada pangkat k.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pangkat blok Jordan dengan rumus binomial hingga dan memeriksa kasus khusus.</p>
<h4>Poin bahasan</h4>
<p>Bagian skalar λI dan bagian nilpoten N saling komutatif, sehingga teorema binomial berlaku. Karena N berpangkat tertentu bernilai nol, jumlahnya berhenti.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Jₛ(λ)=λI+N dengan Nˢ=0, Jₛ(λ)ᵏ=Σⱼ₌₀^min(k,s−1) C(k,j)λᵏ⁻ʲNʲ, k≥0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis blok sebagai λI+N, lalu kembangkan dengan teorema binomial. Hapus suku dengan Nʲ=0, hitung koefisien yang tersisa, dan periksa k=0 atau k=1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: J=[[3,1,0],[0,3,1],[0,0,3]]=3I+N, dengan N³=0. Langkah 1: untuk k=2, J²=9I+6N+N². Langkah 2: 6N memiliki entri pertama dan kedua di atas diagonal sebesar 6, sedangkan N² memiliki entri (1,3) sebesar 1. Hasil akhir: J²=[[9,6,1],[0,9,6],[0,0,9]]. Verifikasi: perkalian J dengan dirinya memberi entri yang sama. Latihan: hitung J³ dengan rumus hingga.</p>
<h4>Batas Cakupan</h4>
<p>Rumus berlaku untuk pangkat bulat tak negatif. Jika λ=0, gunakan langsung Nᵏ agar tidak muncul tafsir 0⁰.</p>
<h4>Keterkaitan</h4>
<p>Rumus ini menjelaskan bagaimana blok Jordan memengaruhi iterasi dan pertumbuhan pangkat matriks. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1–§7.2.</p>
</details>
<details>
<summary><h3>E. Reduksi polinomial melalui minimal dan saksi kegagalan</h3></summary>
<p><strong>Catatan:</strong> Nilai p(λ) pada spektrum memberi gambaran awal, tetapi tidak selalu menentukan p(A). Bagian nilpoten pada blok Jordan dapat membuat p(A) tidak nol meskipun p bernilai nol pada nilai eigen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memakai polinomial minimal untuk memeriksa pemusnahan matriks dan mengenali kegagalan uji spektral.</p>
<h4>Poin bahasan</h4>
<p>Polinomial minimal mencatat faktor dan pangkat yang diperlukan untuk memusnahkan matriks. Pada blok tak diagonal, turunan polinomial di nilai eigen turut menentukan bagian nilpoten.</p>
<h4>Definisi &amp; notasi</h4>
<p>Polinomial minimal m_A ialah polinomial monik berderajat terkecil dengan m_A(A)=0; polinomial p memusnahkan A tepat saat m_A membagi p.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan m_A, lalu bandingkan faktor dan pangkatnya dengan p. Untuk blok Jordan, evaluasi p pada λ dan periksa suku nilpoten sebelum menyimpulkan p(A)=0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: B=[[−1,1],[0,−1]]=−I+N, dengan N²=0 dan N≠0. Langkah 1: p(t)=t+1 bernilai nol pada satu-satunya nilai eigen −1. Langkah 2: p(B)=B+I=N=[[0,1],[0,0]], bukan matriks nol. Hasil akhir: m_B(t)=(t+1)², sehingga p tidak memusnahkan B. Verifikasi: (B+I)²=N²=0. Latihan: tentukan polinomial berderajat terkecil yang memusnahkan B.</p>
<h4>Batas Cakupan</h4>
<p>Uji nilai p(λ)=0 saja cukup untuk matriks yang dapat didiagonalkan, tetapi tidak cukup untuk blok Jordan berukuran lebih dari satu.</p>
<h4>Keterkaitan</h4>
<p>Polinomial minimal melengkapi pemetaan spektral dengan informasi tentang ukuran blok dan pemusnahan matriks. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §5.B.</p>
</details>
</details>
<details>
<summary><h2>Bab 19: Hasil kali dalam kompleks dan adjoint</h2></summary>
<p><strong>Catatan:</strong> Menambahkan konjugasi yang diperlukan spektral Hermitian dengan merujuk bekal real Buku 09.</p>
<details>
<summary><h3>A. Konvensi inner product kompleks</h3></summary>
<p><strong>Catatan:</strong> Memasukkan konjugasi merupakan perubahan struktural, bukan sekadar mengganti ℝ dengan ℂ pada rumus real. Konvensi linearitas slot harus dinyatakan dan dipertahankan agar identitas adjoint serta perhitungan selanjutnya konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji konjugasi simetris dan membedakan linearitas pada kedua slot.</p>
<h4>Poin bahasan</h4>
<p>Hasil kali dalam kompleks bersifat linear pada slot pertama dan konjugat-linear pada slot kedua. Konjugasi menjamin nilai ⟨u,u⟩ real dan positif untuk u ≠ 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk u,v ∈ ℂⁿ, ⟨u,v⟩ = Σⱼ uⱼv̄ⱼ, dengan v̄ⱼ menyatakan konjugat vⱼ; ⟨v,u⟩ = overline(⟨u,v⟩).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Substitusikan skalar pada setiap slot secara terpisah, gunakan konjugasi saat skalar berada di slot kedua, lalu periksa simetri konjugat dan positivitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil u = (1+i, 2) dan v = (i, 1−i) di ℂ². Langkah 1: ⟨u,v⟩ = (1+i)(−i) + 2(1+i) = 3+i. Langkah 2: ⟨v,u⟩ = i(1−i) + 2(1−i) = 3−i. Hasil akhir: ⟨v,u⟩ = overline(⟨u,v⟩). Verifikasi: ⟨u,u⟩ = 6. Latihan: hitung ⟨v,v⟩.</p>
<h4>Batas Cakupan</h4>
<p>Konvensi ini bukan bentuk bilinear kompleks; seluruh bab memakai linearitas pada slot pertama dan konjugat pada slot kedua.</p>
<h4>Keterkaitan</h4>
<p>Konvensi ini mendasari norma kompleks dan definisi adjoint pada subbab berikutnya. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.A.</p>
</details>
<details>
<summary><h3>B. Norma dan ortonormalitas kompleks</h3></summary>
<p><strong>Catatan:</strong> Hasil kali titik tanpa konjugasi dapat memberi panjang kuadrat nol bagi vektor taknol, misalnya (1,i). Karena itu, panjang dan ortogonalitas di ruang kompleks harus dihitung menggunakan hasil kali dalam yang konjugat simetris.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung norma dan memeriksa ortogonalitas serta ortonormalitas vektor kompleks.</p>
<h4>Poin bahasan</h4>
<p>Norma diperoleh dari akar hasil kali dalam suatu vektor dengan dirinya sendiri. Vektor-vektor ortonormal memiliki norma satu dan hasil kali dalam silang nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Norma v ialah ‖v‖ = √⟨v,v⟩; keluarga (qⱼ) ortonormal bila ⟨qᵢ,qⱼ⟩ = δᵢⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung ⟨v,v⟩ dan akarnya untuk memperoleh norma, bagi v taknol dengan normanya, lalu uji seluruh hasil kali dalam antarvektor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil p = (1,1) dan q = (1,−1) di ℂ². Langkah 1: ‖p‖ = ‖q‖ = √2. Langkah 2: ⟨p,q⟩ = 1−1 = 0. Hasil akhir: p/√2 dan q/√2 ortonormal. Verifikasi: norma masing-masing satu dan hasil kali silang nol. Latihan: tentukan norma (2i,1).</p>
<h4>Batas Cakupan</h4>
<p>Normalisasi hanya berlaku bagi vektor taknol; pembahasan ini tidak mencakup norma yang berasal dari hasil kali dalam berbobot.</p>
<h4>Keterkaitan</h4>
<p>Ortonormalitas kolom menjadi kriteria utama untuk matriks uniter pada subbab D. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.1; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.2.</p>
</details>
<details>
<summary><h3>C. Adjoint dan conjugate transpose</h3></summary>
<p><strong>Catatan:</strong> Adjoint Hermitian bukan transpose aljabar semata. Pada basis koordinat ortonormal, konjugasi entri diperlukan bersama transpose agar identitas perpindahan operator antar-slot tetap berlaku.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan adjoint matriks dan memverifikasi identitas hasil kali dalamnya.</p>
<h4>Poin bahasan</h4>
<p>Adjoint memindahkan operator dari slot pertama ke slot kedua hasil kali dalam. Untuk matriks dalam basis ortonormal, operasinya adalah transpose disertai konjugasi setiap entri.</p>
<h4>Definisi &amp; notasi</h4>
<p>Adjoint A* memenuhi ⟨Au,v⟩ = ⟨u,A*v⟩; dalam koordinat standar, A* = overline(A)ᵀ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Konjugasikan setiap entri matriks, transpose hasilnya, pastikan ukuran sesuai, lalu substitusikan vektor untuk memeriksa identitas adjoint.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [2, 1+i; i, 3] dan u = (1,i), v = (i,1). Langkah 1: A* = [2, −i; 1−i, 3] dan Au = (1+i, 4i), sehingga ⟨Au,v⟩ = (1+i)(−i)+4i(1) = 1+3i. Langkah 2: A*v = (i, 4+i). Hasil akhir: ⟨u,A*v⟩ = 1(−i)+i(4−i) = 1+3i. Verifikasi: kedua ruas bernilai 1+3i. Latihan: hitung A*A.</p>
<h4>Batas Cakupan</h4>
<p>Rumus matriks ini menggunakan basis koordinat ortonormal dan hasil kali dalam standar; basis atau hasil kali dalam lain memerlukan perumusan tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Adjoint menjadi dasar pendefinisian operator Hermitian dan uniter. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.3; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.A.</p>
</details>
<details>
<summary><h3>D. Matriks uniter dan inverse</h3></summary>
<p><strong>Catatan:</strong> Syarat persegi diperlukan sebelum menyimpulkan bahwa inverse dua sisi adalah adjoint. Pada matriks persegi panjang, kolom ortonormal hanya memberi identitas U*U = I, bukan UU* = I.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji keuniteran matriks persegi dan menentukan inversenya.</p>
<h4>Poin bahasan</h4>
<p>Kolom matriks uniter membentuk keluarga ortonormal dalam hasil kali dalam kompleks standar. Untuk matriks persegi, kondisi U*U = I juga memastikan UU* = I.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks persegi U uniter bila U*U = UU* = I; akibatnya U⁻¹ = U*.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung U*, kalikan U*U, lalu gunakan sifat matriks persegi untuk menyimpulkan invertibilitas dan memeriksa UU* = I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: U = (1/√2)[1, i; i, 1]. Langkah 1: U* = (1/√2)[1, −i; −i, 1]. Langkah 2: U*U = (1/2)[2, 0; 0, 2] = I. Hasil akhir: U uniter dan U⁻¹ = U*. Verifikasi: UU* = I. Latihan: uji keuniteran diag(1,−i).</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan inverse dua sisi berlaku untuk matriks persegi; matriks persegi panjang dengan U*U = I belum tentu memenuhi UU* = I.</p>
<h4>Keterkaitan</h4>
<p>Matriks uniter mempertahankan hasil kali dalam dan menjadi alat perubahan basis ortonormal. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.5; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.D.</p>
</details>
<details>
<summary><h3>E. Real ortogonal sebagai kasus khusus</h3></summary>
<p><strong>Catatan:</strong> Matriks ortogonal adalah kasus real dari matriks uniter, sebab konjugasi tidak mengubah entri real. Basis yang saling ortogonal belum ortonormal sebelum setiap vektor dibagi dengan normanya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan hubungan matriks ortogonal dan preservasi hasil kali dalam real.</p>
<h4>Poin bahasan</h4>
<p>Untuk matriks real, adjoint sama dengan transpose, sehingga syarat uniter menjadi syarat ortogonal. Transformasi ortogonal mempertahankan hasil kali dalam, norma, dan sudut.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks real persegi Q ortogonal bila QᵀQ = QQᵀ = I; karenanya Q⁻¹ = Qᵀ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan QᵀQ = I pada ⟨Qu,Qv⟩ = uᵀQᵀQv, lalu simpulkan bahwa hasil kali dalam dan norma dipertahankan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Q = (1/5)[3, −4; 4, 3]. Langkah 1: QᵀQ = (1/25)[25, 0; 0, 25] = I. Langkah 2: untuk x = (1,2), Qx = (−5,10)/5 = (−1,2). Hasil akhir: ‖Qx‖² = (−1)²+2² = 5 = ‖x‖². Verifikasi: Q mempertahankan norma. Latihan: periksa Q untuk x = (2,−1).</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan Q⁻¹ = Qᵀ memerlukan ortogonalitas; transpose matriks real umum tidak otomatis merupakan inversenya.</p>
<h4>Keterkaitan</h4>
<p>Kasus real ini menghubungkan perubahan basis ortogonal dengan uniter pada ruang kompleks. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §6.2.</p>
</details>
<details>
<summary><h3>F. Gram–Schmidt kompleks dengan konvensi slot</h3></summary>
<p><strong>Catatan:</strong> Dalam Gram–Schmidt kompleks, urutan slot pada koefisien proyeksi penting karena slot kedua konjugat-linear. Rumus real tidak boleh diterapkan tanpa memeriksa konvensi hasil kali dalam yang digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun vektor ortogonal dengan koefisien proyeksi kompleks yang tepat.</p>
<h4>Poin bahasan</h4>
<p>Setiap vektor baru dikurangi proyeksinya pada vektor-vektor ortogonal yang telah dibangun. Koefisien harus mengikuti konvensi linearitas slot pertama agar residu ortogonal.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk u ≠ 0, proyeksi v pada u ialah (⟨v,u⟩/⟨u,u⟩)u; residunya ortogonal terhadap u.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil vektor pertama, normalkan bila perlu, hitung koefisien ⟨v,u⟩/⟨u,u⟩, kurangi proyeksi, lalu uji ortogonalitas residu.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: ambil v₁ = (1,i) dan v₂ = (1,0) di ℂ². Langkah 1: ⟨v₂,v₁⟩ = 1 dan ⟨v₁,v₁⟩ = 2, sehingga koefisien proyeksinya 1/2 dan w₂ = v₂ − (1/2)v₁ = (1/2, −i/2). Langkah 2: normalisasi memberi u₁ = (1,i)/√2 dan u₂ = (1,−i)/√2. Hasil akhir: {u₁, u₂} ortonormal. Verifikasi: ⟨u₂,u₁⟩ = 0 dan ‖u₁‖ = ‖u₂‖ = 1. Latihan: ortogonalkan (1,1) dan (i,0).</p>
<h4>Batas Cakupan</h4>
<p>Prosedur memerlukan vektor masukan bebas linear agar residu berikutnya tidak nol; pembahasan dibatasi pada ruang berdimensi hingga.</p>
<h4>Keterkaitan</h4>
<p>Prosedur ini menyediakan basis ortonormal yang berguna untuk merepresentasikan operator dan adjoint. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §6.B.</p>
</details>
</details>
<details>
<summary><h2>Bab 20: Teorema spektral matriks simetris real</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun teorema spektral untuk matriks simetris real: nilai eigennya real dan tersedia basis eigen ortonormal. Hasil itu memberi bentuk diagonalisasi ortogonal serta dekomposisi matriks sebagai jumlah proyektor pada ruang-ruang eigennya.</p>
<details>
<summary><h3>A. Simetri dan realitas nilai eigen</h3></summary>
<p><strong>Catatan:</strong> Entri matriks yang real saja tidak menjamin nilai eigennya real; matriks rotasi menjadi penyangkal. Simetri memastikan realitas tersebut, bahkan ketika vektor eigen mula-mula dipilih di ℂⁿ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap nilai eigen matriks simetris real merupakan bilangan real.</p>
<h4>Poin bahasan</h4>
<p>Persamaan eigen dapat dipandang di ℂⁿ meskipun matriksnya real. Simetri, melalui hasil kali dalam kompleks, memaksa nilai eigennya sama dengan konjugatnya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Av=λv dan v≠0, maka λ=⟨Av,v⟩/⟨v,v⟩; untuk Aᵀ=A, hasil bagi ini real.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih pasangan eigen λ,v di ℂⁿ, v≠0. Gunakan A*=A untuk menunjukkan ⟨Av,v⟩ real, lalu bagi dengan ⟨v,v⟩&gt;0 agar diperoleh λ∈ℝ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[6,2],[2,3]], cari polinom karakteristik. Langkah 1: det(A−λI)=(6−λ)(3−λ)−4=λ²−9λ+14. Langkah 2: faktorkan menjadi (λ−7)(λ−2). Hasil akhir: nilai eigen 7 dan 2, keduanya real. Verifikasi: jumlahnya 9=tr(A), hasil kalinya 14=det(A). Latihan: tentukan vektor eigen untuk tiap nilai eigen.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini membuktikan realitas nilai eigen, bukan keberadaan basis eigen atau keortogonalan antarruang eigen.</p>
<h4>Keterkaitan</h4>
<p>Realitas nilai eigen menjadi dasar pembahasan keortogonalan pada subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §7.1.</p>
</details>
<details>
<summary><h3>B. Ortogonalitas vektor eigen dengan nilai berbeda</h3></summary>
<p><strong>Catatan:</strong> Untuk matriks simetris, vektor eigen yang bersesuaian dengan nilai eigen berbeda saling ortogonal. Kesimpulan ini tidak menyatakan bahwa semua pasangan vektor eigen, termasuk yang berasal dari nilai eigen sama, otomatis ortogonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa vektor eigen bernilai eigen berbeda saling ortogonal.</p>
<h4>Poin bahasan</h4>
<p>Kesimetrian memindahkan matriks dari satu sisi hasil kali dalam ke sisi lain. Persamaan eigen lalu menghasilkan faktor selisih nilai eigen yang memaksa hasil kali dalam bernilai nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Aᵀ=A dan Av=λv, Aw=μw, dengan λ≠μ, berlaku ⟨v,w⟩=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis ⟨Av,w⟩=⟨v,Aw⟩. Substitusikan persamaan eigen dengan λ,μ real, lalu susun menjadi (λ−μ)⟨v,w⟩=0 dan gunakan λ≠μ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[5,2],[2,5]], v=(1,1), w=(1,−1). Langkah 1: Av=(7,7)=7v dan Aw=(3,−3)=3w. Langkah 2: ⟨v,w⟩=1−1=0. Hasil akhir: v dan w ortogonal karena nilai eigennya berbeda. Verifikasi: A simetris dan 7≠3. Latihan: normalkan kedua vektor tersebut dan periksa panjangnya.</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku untuk nilai eigen berbeda; ortonormalisasi dalam satu ruang eigen perlu dilakukan secara terpisah.</p>
<h4>Keterkaitan</h4>
<p>Ortogonalitas antarruang eigen memungkinkan penyusunan basis ortonormal pada teorema spektral. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.4.</p>
</details>
<details>
<summary><h3>C. Pernyataan teorema dan arah QDQᵀ</h3></summary>
<p><strong>Catatan:</strong> Teorema spektral menyatakan kesetaraan antara kesimetrian matriks real dan adanya diagonalisasi ortogonal. Urutan kolom Q menentukan urutan entri diagonal D; setiap kolom harus merupakan vektor eigen satuan yang cocok dengan nilai eigen terkait.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu merumuskan dan memeriksa bentuk diagonalisasi ortogonal A=QDQᵀ.</p>
<h4>Poin bahasan</h4>
<p>Matriks Q ortogonal mengumpulkan vektor eigen satuan sebagai kolom. Matriks diagonal D mencatat nilai eigen dalam urutan yang sama, sehingga A direkonstruksi oleh QDQᵀ.</p>
<h4>Definisi &amp; notasi</h4>
<p>Aᵀ=A jika dan hanya jika A=QDQᵀ untuk QᵀQ=I dan D diagonal real.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk arah maju, susun basis eigen ortonormal sebagai kolom Q dan letakkan nilai eigennya pada D. Untuk arah balik, transpose QDQᵀ dan gunakan Dᵀ=D serta QᵀQ=I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4,0],[0,−2]]. Langkah 1: pilih Q=I, yang ortogonal karena QᵀQ=I. Langkah 2: tetapkan D=diag(4,−2), sehingga QDQᵀ=A. Hasil akhir: A memiliki diagonalisasi ortogonal. Verifikasi: Aᵀ=A dan kolom Q adalah vektor eigen satuan. Latihan: tentukan diagonalisasi ortogonal bagi matriks diagonal diag(1,6).</p>
<h4>Batas Cakupan</h4>
<p>Teorema ini khusus untuk matriks persegi real yang simetris; diagonalisasi biasa tidak selalu memiliki Q ortogonal.</p>
<h4>Keterkaitan</h4>
<p>Bentuk ini menjadi sasaran konstruksi basis eigen pada subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2 dan §6.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §7.1.</p>
</details>
<details>
<summary><h3>D. Membangun Q pada nilai eigen berulang</h3></summary>
<p><strong>Catatan:</strong> Nilai eigen berulang tidak menghambat pembentukan basis eigen ortonormal. Ortonormalisasi dilakukan di dalam setiap ruang eigen, sebab kombinasi linear vektor-vektor dengan nilai eigen sama tetap berada di ruang eigen tersebut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun kolom Q ortonormal tanpa mencampur ruang eigen berbeda.</p>
<h4>Poin bahasan</h4>
<p>Ruang eigen untuk nilai berbeda saling ortogonal pada matriks simetris. Di setiap ruang, Gram–Schmidt menghasilkan basis ortonormal yang dapat digabungkan tanpa mengubah label nilai eigennya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ruang eigen E_λ=ker(A−λI); basis-basis ortonormal E_λ untuk semua λ membentuk kolom Q.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan tiap nilai eigen dan ruang eigennya. Terapkan Gram–Schmidt hanya pada basis di satu ruang, normalkan hasilnya, lalu gabungkan seluruh basis dan susun D dengan urutan yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(4,4,1). Langkah 1: E₄=span{e₁,e₂} dan E₁=span{e₃}. Langkah 2: e₁,e₂,e₃ sudah ortonormal, jadi Q=I. Hasil akhir: D=diag(4,4,1) dan A=QDQᵀ. Verifikasi: Ae₁=4e₁, Ae₂=4e₂, Ae₃=e₃. Latihan: gunakan basis ortonormal berbeda pada E₄ dan tuliskan Q serta D.</p>
<h4>Batas Cakupan</h4>
<p>Ortonormalisasi dilakukan dalam setiap ruang eigen, bukan dengan menggabungkan vektor dari nilai eigen berbeda.</p>
<h4>Keterkaitan</h4>
<p>Basis yang dibangun di sini mengisi kolom Q dalam teorema spektral. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2 dan §6.4; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.4 dan §6.6.</p>
</details>
<details>
<summary><h3>E. Dekomposisi spektral sebagai jumlah proyektor</h3></summary>
<p><strong>Catatan:</strong> Pengelompokan kolom Q menurut nilai eigen menghasilkan proyektor ortogonal pada ruang-ruang eigen. Dekomposisi ini menyatakan aksi A pada setiap komponen vektor, bukan sekadar penyajian alternatif dari perkalian QDQᵀ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan dekomposisi spektral sebagai jumlah nilai eigen dikali proyektor.</p>
<h4>Poin bahasan</h4>
<p>Setiap proyektor mengambil komponen vektor pada satu ruang eigen. Proyektor-proyektor itu saling ortogonal, jumlahnya identitas, dan bersama nilai eigen menyusun kembali matriks.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk proyektor P_λ pada E_λ, berlaku A=ΣλP_λ, ΣP_λ=I, dan P_λP_μ=0 jika λ≠μ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Kelompokkan kolom eigen ortonormal menurut nilai eigen. Bentuk P_λ=Q_λQ_λᵀ, periksa jumlah proyektor sama dengan I, lalu hitung ΣλP_λ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(3,−1). Langkah 1: untuk E₃ bentukkan P₃=[[1,0],[0,0]], dan untuk E₋₁ bentukkan P₋₁=[[0,0],[0,1]]. Langkah 2: hitung 3P₃−P₋₁. Hasil akhir: [[3,0],[0,−1]]=A. Verifikasi: P₃+P₋₁=I dan P₃P₋₁=0. Latihan: terapkan dekomposisi ini pada vektor (2,5).</p>
<h4>Batas Cakupan</h4>
<p>Jumlah tersebut mengindeks nilai eigen berbeda; tiap proyektor dapat memetakan ke ruang eigen berdimensi lebih dari satu.</p>
<h4>Keterkaitan</h4>
<p>Dekomposisi ini mendukung penghitungan fungsi matriks serta pemahaman bentuk kuadrat pada pembahasan lanjutan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.6.</p>
</details>
</details>
<details>
<summary><h2>Bab 21: Hermitian dan batas teorema normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas gagasan simetri melalui transpose konjugat dan menjelaskan syarat medan dalam teorema spektral untuk matriks normal.</p>
<details>
<summary><h3>A. Definisi Hermitian dan contoh nonreal</h3></summary>
<p><strong>Catatan:</strong> Perbedaan transpose dan adjoint menentukan kelas matriks yang memenuhi teorema spektral.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah matriks kompleks memenuhi H*=H, termasuk ketika entri-entri nonreal.</p>
<h4>Poin bahasan</h4>
<p>Subbab ini membedakan matriks Hermitian dari matriks simetris kompleks dengan membandingkan transpose dan transpose konjugat. Pembaca memeriksa pasangan entri di luar diagonal serta memastikan entri diagonal bernilai real.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks H persegi atas ℂ disebut Hermitian jika H*=H, dengan H* transpose konjugat; akibatnya hᵢⱼ=z̄ jika hⱼᵢ=z.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil transpose konjugat H untuk memperoleh H*, lalu bandingkan setiap entri dengan H. Periksa bahwa pasangan di luar diagonal saling berkonjugat dan semua entri diagonal real.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: H=[[1,2i],[-2i,1]]. Langkah 1: Transposisikan H sehingga entri di luar diagonal bertukar tempat. Langkah 2: Konjugasikan entri, menghasilkan H*=[[1,2i],[-2i,1]]=H. Hasil akhir: H Hermitian, tetapi bukan matriks real. Verifikasi: diagonalnya real dan pasangan 2i serta −2i saling berkonjugat. Latihan: Uji apakah [[0,1+i],[1−i,3]] Hermitian.</p>
<h4>Batas Cakupan</h4>
<p>Fokusnya matriks persegi atas ℂ; simetri Aᵀ=A saja tidak cukup untuk menyimpulkan bahwa A Hermitian.</p>
<h4>Keterkaitan</h4>
<p>Konsep adjoint dari Bab 19C menjadi dasar untuk mempelajari sifat spektral pada Bab 21B. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §9.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.A.</p>
</details>
<details>
<summary><h3>B. Realitas dan ortogonalitas untuk Hermitian</h3></summary>
<p><strong>Catatan:</strong> Bukti sifat spektral menggunakan adjoint dan hasil kali dalam kompleks, termasuk konjugasi pada salah satu slot.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa nilai eigen Hermitian real dan eigenvektor berbeda nilai eigen saling ortogonal.</p>
<h4>Poin bahasan</h4>
<p>Kesamaan H*=H membuat ⟨Hv,v⟩ real dan mengendalikan nilai eigen melalui norma positif. Untuk dua nilai eigen berbeda, identitas adjoint memaksa hasil kali dalam kedua eigenvektor bernilai nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika Hv=λv dengan v≠0, maka λ∈ℝ; jika Hw=μw dan λ≠μ, maka ⟨v,w⟩=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Gunakan ⟨Hv,v⟩=⟨v,Hv⟩ untuk membuktikan realitas λ. Kemudian terapkan identitas adjoint pada dua eigenvektor dan sederhanakan menggunakan λ≠μ.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: H=[[2,−i],[i,2]]. Langkah 1: Untuk v=[−i,1]ᵀ, diperoleh Hv=3v; untuk w=[i,1]ᵀ, Hw=w. Langkah 2: ⟨v,w⟩=(−i)(−i)+1(1)=−1+1=0, sesuai konvensi konjugat pada slot kedua. Hasil akhir: nilai eigennya 3 dan 1, keduanya real, dan v tegak lurus w. Verifikasi: kedua persamaan eigen terpenuhi langsung. Latihan: Buktikan kedua vektor tetap ortogonal setelah dinormalisasi.</p>
<h4>Batas Cakupan</h4>
<p>Pernyataan berlaku untuk H Hermitian dan vektor eigen tak nol dengan hasil kali dalam kompleks standar.</p>
<h4>Keterkaitan</h4>
<p>Realitas nilai eigen dan ortogonalitas ini mendasari diagonal real pada Bab 21C. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.4; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §9.2.</p>
</details>
<details>
<summary><h3>C. Diagonalisasi uniter matriks Hermitian</h3></summary>
<p><strong>Catatan:</strong> Ortonormalitas basis dan hubungan aksi matriks merupakan dua pemeriksaan berbeda bagi diagonalisasi uniter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menyusun diagonalisasi uniter H=UDU* dengan D diagonal real dan kolom U ortonormal.</p>
<h4>Poin bahasan</h4>
<p>Teorema spektral menyatakan bahwa matriks Hermitian memiliki basis eigen ortonormal. Matriks kolom basis itu uniter, sedangkan nilai eigen real membentuk diagonal D.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk H*=H, berlaku H=UDU*, dengan U*U=I dan D diagonal berentri real; U* adalah invers U.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung nilai eigen dan ruang eigennya, lalu pilih basis ortonormal pada tiap ruang eigen. Susun basis sebagai kolom U dan periksa HU=UD serta U*U=I.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: H=[[3,2i],[-2i,3]]. Langkah 1: Vektor u₁=[i,1]ᵀ/√2 dan u₂=[i,−1]ᵀ/√2 memiliki nilai eigen 5 dan 1. Langkah 2: Bentuk U=[u₁ u₂] dan D=diag(5,1). Hasil akhir: H=UDU*. Verifikasi: U*U=I dan HU=UD. Latihan: Periksa bahwa entri di luar diagonal hasil UDU* adalah 2i dan −2i.</p>
<h4>Batas Cakupan</h4>
<p>Teorema berlaku bagi matriks Hermitian persegi atas ℂ; invers U adalah U*, bukan Uᵀ pada umumnya.</p>
<h4>Keterkaitan</h4>
<p>Basis ortonormal dari Bab 19D dan sifat Bab 21B menghasilkan bentuk diagonal yang diperlukan. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §9.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.B.</p>
</details>
<details>
<summary><h3>D. Mengapa Hermitian tidak memiliki rantai panjang</h3></summary>
<p><strong>Catatan:</strong> Argumen ini menghubungkan sifat spektral Hermitian dengan struktur Jordan tanpa menganggap semua matriks dapat didiagonalkan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa ruang eigen tergeneralisasi Hermitian tidak lebih besar daripada ruang eigennya.</p>
<h4>Poin bahasan</h4>
<p>Setelah nilai eigen λ diketahui real, K=H−λI tetap Hermitian. Positivitas norma menunjukkan bahwa K²w=0 mengharuskan Kw=0, sehingga rantai Jordan tak dapat memanjang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk K=H−λI Hermitian, ⟨K²w,w⟩=⟨Kw,Kw⟩; karena itu K²w=0 mengakibatkan Kw=0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan K=H−λI dan gunakan λ∈ℝ agar K Hermitian. Terapkan identitas adjoint serta norma positif pada K²w=0, lalu simpulkan bahwa semua rantai tergeneralisasi menyusut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: J=[[2,1],[0,2]] memiliki K=J−2I=[[0,1],[0,0]]. Langkah 1: Untuk e₂=[0,1]ᵀ, Ke₂=e₁≠0. Langkah 2: K²e₂=0, sehingga e₂ tergeneralisasi tetapi bukan vektor eigen. Hasil akhir: J memiliki rantai Jordan panjang dua. Verifikasi: J bukan Hermitian karena J*=[[2,0],[1,2]]≠J. Latihan: Hitung kernel K dan kernel K².</p>
<h4>Batas Cakupan</h4>
<p>Argumen menggunakan λ real, K Hermitian, dan norma positif; kesimpulan tidak berlaku untuk matriks sembarang.</p>
<h4>Keterkaitan</h4>
<p>Hasil ini menutup pembahasan rantai tergeneralisasi dari Bab 11–14 melalui teorema spektral. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1.</p>
</details>
<details>
<summary><h3>E. Normal kompleks dan penyangkal normal real</h3></summary>
<p><strong>Catatan:</strong> Teorema untuk matriks normal bergantung pada medan; kesimpulan diagonal real tidak berlaku umum atas ℝ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan teorema normal atas ℂ dari klaim diagonalisasi real yang keliru.</p>
<h4>Poin bahasan</h4>
<p>Matriks normal memenuhi AA*=A*A dan dapat didiagonalkan secara uniter atas ℂ. Matriks normal real belum tentu memiliki nilai eigen real atau diagonal real.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks A normal jika AA*=A*A; atas ℂ, normal setara dengan diagonalisasi uniter, tetapi tidak demikian atas ℝ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa AA*=A*A menggunakan adjoint yang sesuai dengan medan. Nyatakan teorema kompleks secara terpisah, lalu uji klaim real dengan mencari matriks normal tanpa nilai eigen real.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: R=[[1,−3],[3,1]]. Langkah 1: Rᵀ=[[1,3],[−3,1]], sehingga diperoleh RRᵀ=RᵀR=10I. Langkah 2: Polinom karakteristiknya λ²−2λ+10, yang tidak memiliki akar real. Hasil akhir: R normal atas ℝ, tetapi tidak dapat didiagonalkan atas ℝ. Verifikasi: matriks diagonal real hanya memiliki nilai eigen real. Latihan: Tentukan nilai eigen R atas ℂ dan matriks diagonal kompleks yang bersesuaian.</p>
<h4>Batas Cakupan</h4>
<p>Uraian membatasi diri pada perbedaan medan dan contoh; pembuktian penuh teorema normal serta algoritme numerik tidak dibahas.</p>
<h4>Keterkaitan</h4>
<p>Perbedaan medan ini melengkapi konvensi adjoint Bab 19 dan memperjelas cakupan Bab 21C. Sumber: Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.A; Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §6.4.</p>
</details>
</details>
<details>
<summary><h2>Bab 22: Bentuk kuadrat dan aplikasi spektral kecil</h2></summary>
<p><strong>Catatan:</strong> Membaca tanda bentuk kuadrat dari nilai eigen pada kelas simetris, tanpa mengambil optimisasi atau statistika penuh.</p>
<details>
<summary><h3>A. Perubahan koordinat bentuk kuadrat</h3></summary>
<p><strong>Catatan:</strong> Transformasi bentuk kuadrat adalah congruence; keserupaan cocok di sini karena ortogonal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengubah bentuk kuadrat simetris menjadi jumlah kuadrat berbobot melalui koordinat ortonormal.</p>
<h4>Poin bahasan</h4>
<p>Perubahan koordinat ortogonal mempertahankan panjang dan sudut, tetapi menuliskan bentuk kuadrat dalam sumbu eigen. Koefisien pada bentuk diagonal adalah nilai eigen matriks simetris.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A=QDQᵀ simetris dan QᵀQ=I, substitusi x=Qy memberi xᵀAx=yᵀDy=Σλⱼyⱼ².</p>
<h4>Rumus &amp; prosedur</h4>
<p>Diagonaliskan A secara ortogonal dan susun kolom Q dari vektor eigen satuan. Substitusikan x=Qy, gunakan QᵀQ=I, lalu baca koefisien diagonal D.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[4,1],[1,4]], dengan q₁=(1,1)/√2 dan q₂=(1,−1)/√2. Langkah 1: Q=[q₁ q₂] ortogonal dan D=diag(5,3). Langkah 2: x=Qy menghasilkan xᵀAx=5y₁²+3y₂². Hasil akhir: bentuk diagonal berbobot 5 dan 3. Verifikasi: Aq₁=5q₁ dan Aq₂=3q₂. Latihan: diagonaliskan bentuk dengan matriks [[6,2],[2,6]].</p>
<h4>Batas Cakupan</h4>
<p>Hasil ini berlaku untuk matriks simetris real dengan diagonalisis ortogonal, bukan untuk sembarang perubahan basis.</p>
<h4>Keterkaitan</h4>
<p>Perubahan koordinat ini mendasari klasifikasi tanda pada subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §7.1.</p>
</details>
<details>
<summary><h3>B. Positif definit dan semidefinit</h3></summary>
<p><strong>Catatan:</strong> Vektor nonnol dalam ruang eigen nol menggagalkan positif definit meski nilai lain positif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengklasifikasikan bentuk kuadrat simetris melalui tanda seluruh nilai eigennya.</p>
<h4>Poin bahasan</h4>
<p>Positif definit berarti bentuk bernilai positif pada setiap vektor taknol. Semidefinit positif mengizinkan nilai nol, sehingga ruang eigen nol harus diperiksa.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks simetris A positif definit jika xᵀAx&gt;0 untuk x≠0; semidefinit positif jika xᵀAx≥0 untuk semua x.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Diagonaliskan A secara ortogonal, lalu tulis xᵀAx=Σλⱼyⱼ². Periksa tanda semua λⱼ; untuk definit, pastikan semuanya positif dan tidak ada nilai nol.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(0,3), sehingga xᵀAx=3x₂². Langkah 1: nilai eigennya 0 dan 3, keduanya taknegatif. Langkah 2: untuk x=(1,0), bentuk bernilai 0 meski x≠0. Hasil akhir: A semidefinit positif, bukan positif definit. Verifikasi: A memiliki kernel yang memuat (1,0). Latihan: klasifikasikan diag(2,5) dengan definisi bentuk kuadrat.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria nilai eigen di sini hanya digunakan untuk matriks simetris real, bukan matriks umum yang tidak simetris.</p>
<h4>Keterkaitan</h4>
<p>Kriteria tanda ini memakai diagonalisis ortogonal dari subbab A dan menjadi dasar pembacaan arah saksi pada subbab C. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.5; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §7.2.</p>
</details>
<details>
<summary><h3>C. Indefinit dan arah saksi</h3></summary>
<p><strong>Catatan:</strong> Dua arah saksi cukup menolak semua-nonnegatif sekaligus semua-nonpositif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan keindefinitan dengan memilih vektor yang menghasilkan nilai bertanda berlawanan.</p>
<h4>Poin bahasan</h4>
<p>Nilai eigen positif dan negatif menghasilkan arah dengan nilai bentuk kuadrat yang tandanya berlawanan. Vektor eigen terkait menyediakan saksi langsung tanpa menguji semua vektor.</p>
<h4>Definisi &amp; notasi</h4>
<p>Bentuk kuadrat simetris A disebut indefinit jika terdapat u dan v dengan uᵀAu&gt;0 serta vᵀAv&lt;0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Temukan nilai eigen positif dan negatif beserta vektor eigennya. Gunakan vektor tersebut sebagai arah saksi, evaluasi bentuk kuadrat, lalu simpulkan bahwa bentuknya indefinit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(4,−2). Langkah 1: untuk u=(1,0), uᵀAu=4&gt;0. Langkah 2: untuk v=(0,1), vᵀAv=−2&lt;0. Hasil akhir: bentuk kuadrat A indefinit. Verifikasi: Au=4u dan Av=−2v, sehingga kedua arah adalah vektor eigen. Latihan: temukan dua arah saksi bagi diag(5,−3) dan hitung nilai bentuknya.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini membahas matriks simetris real; satu tanda saja tidak membuktikan keindefinitan dan perlu klasifikasi lain.</p>
<h4>Keterkaitan</h4>
<p>Arah saksi melengkapi kriteria definit pada subbab B dan membantu membedakan tanda bentuk secara langsung. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §7.2.</p>
</details>
<details>
<summary><h3>D. Mengapa eigen positif matriks umum belum cukup</h3></summary>
<p><strong>Catatan:</strong> Hipotesis simetri mencegah transfer kesimpulan yang salah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa nilai eigen positif saja tidak menjamin bentuk kuadrat positif untuk matriks umum.</p>
<h4>Poin bahasan</h4>
<p>Teorema spektral ortogonal memerlukan simetri, sehingga kesimpulan bentuk kuadratnya tidak otomatis berlaku untuk matriks umum. Bagian simetris menentukan nilai xᵀAx.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A real, xᵀAx=xᵀ((A+Aᵀ)/2)x; bagian antisimetri tidak berpengaruh pada bentuk tersebut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pilih matriks tidak simetris dengan nilai eigen positif. Cari vektor yang memberi nilai bentuk negatif, lalu bandingkan hasil itu dengan klaim yang hendak diuji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[2,6],[0,2]] memiliki nilai eigen 2 dan 2. Langkah 1: ambil x=(1,−1), maka Ax=(−4,−2). Langkah 2: hitung xᵀAx=−4+2=−2. Hasil akhir: nilai eigen positif tidak menjamin xᵀAx&gt;0 untuk matriks umum. Verifikasi: A tidak simetris. Latihan: uji matriks [[3,4],[0,3]] pada x=(1,−1).</p>
<h4>Batas Cakupan</h4>
<p>Contoh ini menyangkal klaim untuk matriks umum; kriteria positif definit tetap dinyatakan bagi bentuk simetrisnya.</p>
<h4>Keterkaitan</h4>
<p>Pengecualian ini menjelaskan mengapa hipotesis simetri pada subbab B dan C tidak boleh dihilangkan. Sumber: David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1; Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4.</p>
</details>
<details>
<summary><h3>E. Penerapan polinomial melalui proyektor spektral</h3></summary>
<p><strong>Catatan:</strong> Proyektor menyederhanakan operasi dengan tetap memperlihatkan syarat yang gagal pada nol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung polinomial matriks dan invers melalui proyektor spektral pada kasus simetris.</p>
<h4>Poin bahasan</h4>
<p>Proyektor ortogonal memisahkan ruang menurut nilai eigen dan mengubah polinomial matriks menjadi perhitungan skalar. Invers ada hanya jika tidak ada nilai eigen nol.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika A=ΣλⱼPⱼ simetris, maka p(A)=Σp(λⱼ)Pⱼ; jika semua λⱼ≠0, A⁻¹=Σλⱼ⁻¹Pⱼ.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan nilai eigen dan proyektor ortogonalnya. Evaluasi p pada setiap nilai eigen, atau ambil kebalikannya jika semuanya taknol; verifikasi hasil dengan perkalian matriks.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(3,6), dengan P₁=diag(1,0) dan P₂=diag(0,1). Langkah 1: untuk p(t)=t², p(A)=9P₁+36P₂=diag(9,36). Langkah 2: A⁻¹=(1/3)P₁+(1/6)P₂. Hasil akhir: p(A)=diag(9,36) dan A⁻¹=diag(1/3,1/6). Verifikasi: AA⁻¹=I. Latihan: hitung A² dan A⁻¹ untuk diag(2,7).</p>
<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada matriks simetris yang dapat didiagonalkan ortogonal; nilai eigen nol tidak menghasilkan invers.</p>
<h4>Keterkaitan</h4>
<p>Proyektor menghubungkan diagonalisis dengan operasi matriks yang dibahas dalam subbab A. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3.</p>
</details>
</details>
<details>
<summary><h2>Bab 23: Tugas integratif dan audit klaim spektral</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji sertifikat spektral, ketergantungan pada medan, struktur blok, dan batas penerapan melalui kasus-kasus yang saling membedakan.</p>
<details>
<summary><h3>A. Empat kombinasi sifat dan sertifikat</h3></summary>
<p><strong>Catatan:</strong> Keempat kasus diperiksa dengan kriteria yang sama agar perbedaan antara keterbalikan dan diagonalisasi tampak jelas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu mengklasifikasikan keterbalikan dan diagonalisasi dengan sertifikat yang tepat.</p>
<h4>Poin bahasan</h4>
<p>Empat kuadran klasifikasi memadukan uji keterbalikan (nilai eigen nol) dan uji diagonalisasi (basis eigen). Audit terpadu mengharuskan dua sertifikat terpisah agar singularitas dan defektivitas tidak tertukar.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A ∈ 𝔽ⁿˣⁿ, A dapat dibalik jika 0 bukan nilai eigen; A dapat didiagonalkan jika memiliki basis eigen.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung χ_A dan kernel A−λI untuk setiap λ. Uji apakah 0 termasuk spektrum, lalu hitung dimensi ruang eigen dan bandingkan jumlahnya dengan n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A = [[0,1],[0,2]] atas ℝ. Langkah 1: χ_A(t)=t(t−2), jadi A singular. Langkah 2: E₀ dan E₂ masing-masing berdimensi 1, sehingga dua vektor eigen bebas membentuk basis. Hasil akhir: A tidak dapat dibalik, tetapi dapat didiagonalkan. Verifikasi: kedua nilai eigen berbeda. Latihan: ulangi klasifikasi untuk [[1,1],[0,1]].</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengklasifikasikan sifat melalui spektrum dan ruang eigen, bukan membahas metode numerik.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini memperluas pemisahan konsep dari Bab 6E menjadi protokol audit empat kuadran bagi subbab berikutnya. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.1–§6.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.1 dan §5.3.</p>
</details>
<details>
<summary><h3>B. Peta polinomial dengan nilai eigen berbeda</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan harus berupa polinomial hasil penerapan operator, bukan hanya koordinatnya terhadap suatu basis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pangkat operator pada polinomial melalui basis eigen.</p>
<h4>Poin bahasan</h4>
<p>Representasi operator pada P₂ ditentukan oleh citra setiap unsur basis. Nilai eigen berbeda menghasilkan basis eigen yang memudahkan perhitungan pangkat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ambil T : P₂ → P₂ dengan T(1)=1, T(t)=2t, dan T(t²)=3t²; pangkat k adalah bilangan bulat k ≥ 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tulis polinomial dalam basis eigen (1,t,t²), kalikan tiap koefisien dengan nilai eigen terkait berpangkat k, lalu susun kembali hasilnya sebagai polinomial.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: hitung T³(2−t+4t²). Langkah 1: 1, t, dan t² merupakan vektor eigen dengan nilai eigen 1, 2, dan 3. Langkah 2: pangkat tiga mengalikan koefisiennya dengan 1, 8, dan 27. Hasil akhir: T³(2−t+4t²)=2−8t+108t². Verifikasi: terapkan T tiga kali pada setiap suku. Latihan: hitung T²(1+3t−t²).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dibatasi pada operator diagonal pada basis yang dinyatakan; turunan dan integral polinomial tidak digunakan.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini menghubungkan representasi operator dengan penggunaan diagonalisasi untuk menghitung pangkat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3–§5.4.</p>
</details>
<details>
<summary><h3>C. Jordan dengan pengubah basis bukan identitas</h3></summary>
<p><strong>Catatan:</strong> Membangun dan memeriksa rantai eigen umum pada koordinat semula memberi sertifikat lebih kuat daripada sekadar mengenali bentuk blok.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membangun sertifikat kesebangunan Jordan dari rantai eigen umum.</p>
<h4>Poin bahasan</h4>
<p>Vektor eigen umum memperluas ruang eigen ketika dimensinya kurang dari ukuran blok. Matriks pengubah basis harus dapat dibalik agar kesebangunan tersebut sah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk A = [[3,1],[−1,1]], tetapkan K=A−2I, v₁=(1,−1), v₂=(1,0), dan P=[v₁ v₂].</p>
<h4>Rumus &amp; prosedur</h4>
<p>Periksa Kv₁=0 dan Kv₂=v₁. Bentuk P dari kolom rantai, hitung AP dan PJ₂(2), lalu pastikan det P ≠ 0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: gunakan A dan rantai yang dinyatakan di atas. Langkah 1: Kv₁=(0,0) dan Kv₂=(1,−1)=v₁. Langkah 2: P=[[1,1],[−1,0]], det P=1, serta AP=[[2,3],[−2,−1]]=PJ₂(2). Hasil akhir: P⁻¹AP=J₂(2). Verifikasi: χ_A(t)=(t−2)² dan dim E₂=1. Latihan: tunjukkan A tidak dapat didiagonalkan.</p>
<h4>Batas Cakupan</h4>
<p>Sertifikat bentuk Jordan memerlukan rantai lengkap dan matriks P dapat dibalik; polinom karakteristik saja tidak cukup.</p>
<h4>Keterkaitan</h4>
<p>Rantai eigen umum memperluas analisis ruang eigen dan mengantar pembaca kepada bentuk kanonik Jordan. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §5.2 dan §7.1–§7.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A dan §8.D.</p>
</details>
<details>
<summary><h3>D. Audit data nullitas yang mungkin dan mustahil</h3></summary>
<p><strong>Catatan:</strong> Kenaikan dimensi kernel yang tidak menurun saja belum cukup untuk membuktikan bahwa suatu data berasal dari dekomposisi Jordan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu menguji konsistensi data dimensi kernel dan merekonstruksi ukuran blok Jordan.</p>
<h4>Poin bahasan</h4>
<p>Dimensi kernel pangkat bertambah hingga mencapai dimensi ruang eigen umum. Kenaikan berturut-turut menghitung banyak blok berukuran sekurang-kurangnya sebesar pangkat terkait.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tulis dₖ=dim ker Nᵏ untuk N nilpoten; d₀=0 dan selisih dₖ−dₖ₋₁ tidak boleh meningkat terhadap k.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Hitung selisih berurutan pada data dₖ. Tolak data jika selisih meningkat; jika tidak, tafsirkan selisih sebagai jumlah blok dengan ukuran minimal k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: data (0,1,3,4,4) untuk d₀ hingga d₄. Langkah 1: selisihnya 1,2,1,0, yang meningkat dari 1 ke 2. Langkah 2: untuk kernel pangkat operator nilpoten, selisih harus tidak meningkat. Hasil akhir: data mustahil berasal dari dekomposisi Jordan nilpoten. Verifikasi: jumlah blok tidak dapat bertambah pada kenaikan pangkat. Latihan: audit (0,2,3,3).</p>
<h4>Batas Cakupan</h4>
<p>Audit ini memeriksa data satu operator nilpoten; klasifikasi lengkap matriks memerlukan pemeriksaan setiap nilai eigen.</p>
<h4>Keterkaitan</h4>
<p>Uji selisih mengubah informasi kernel menjadi batasan konkret bagi ukuran blok Jordan. Sumber: Stephen H. Friedberg, Arnold J. Insel, dan Lawrence E. Spence, <em>Linear Algebra</em>, edisi ke-5 (2019), §7.1–§7.2; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §8.A–§8.B.</p>
</details>
<details>
<summary><h3>E. Audit spektral dan bentuk kuadrat</h3></summary>
<p><strong>Catatan:</strong> Contoh real dan kompleks membedakan syarat teorema spektral dari sifat positif suatu bentuk kuadrat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu memilih teorema spektral berdasarkan medan dan memeriksa tanda bentuk kuadrat.</p>
<h4>Poin bahasan</h4>
<p>Matriks simetris real dan matriks Hermitian kompleks memiliki basis eigen ortonormal. Sifat itu tidak berlaku bagi matriks umum, sekalipun semua nilai eigennya positif.</p>
<h4>Definisi &amp; notasi</h4>
<p>Matriks real simetris memenuhi Aᵀ=A; matriks kompleks Hermitian memenuhi A*=A, dengan A* transpose konjugat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan medan dan uji simetri atau sifat Hermitian. Gunakan teorema spektral hanya jika syaratnya terpenuhi, lalu uji tanda xᵀAx atau z*Az.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=[[3,5],[0,1]] atas ℝ. Langkah 1: A tidak simetris, sedangkan χ_A(t)=(t−3)(t−1) dengan semua nilai eigen positif. Langkah 2: untuk x=(1,−2), Ax=(−7,−2) sehingga xᵀAx=−3. Hasil akhir: nilai eigen positif tidak menjamin bentuk kuadrat positif, dan teorema spektral simetris tidak berlaku. Verifikasi: xᵀAx=3(1)²+5(1)(−2)+1(−2)²=−3. Latihan: uji tanda z*Hz untuk H=[[2,−i],[i,2]] pada z=(1,i).</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini mengaudit hipotesis simetri dan tanda bentuk; klasifikasi definit positif secara umum tidak dikembangkan.</p>
<h4>Keterkaitan</h4>
<p>Pemeriksaan ini membedakan diagonalisisasi ortogonal dari klaim tanda bentuk kuadrat. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.4–§6.5; Sheldon Axler, <em>Linear Algebra Done Right</em>, edisi ke-4 (2024), §7.A–§7.B.</p>
</details>
<details>
<summary><h3>F. Batas pemakaian dan rujukan lintas rumpun</h3></summary>
<p><strong>Catatan:</strong> Kelengkapan bahasan bentuk kanonik ditentukan oleh ketepatan hasil dan batasnya, bukan oleh banyaknya aplikasi dari rumpun lain.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Pembaca mampu membedakan hasil spektral yang dibahas dari aplikasi yang memerlukan teori lanjutan.</p>
<h4>Poin bahasan</h4>
<p>Diagonalisasi memberi rumus pangkat operator ketika basis eigen tersedia. Persamaan diferensial dan metode numerik memerlukan asumsi serta perangkat tambahan di luar cakupan ini.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk xₖ₊₁=Axₖ, iterasi k memberi xₖ=Aᵏx₀; pembahasan berfokus pada perhitungan eksak melalui struktur spektral.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Nyatakan hasil spektral yang digunakan, periksa prasyaratnya, lalu batasi contoh pada operator berukuran kecil yang dapat dihitung secara eksak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A=diag(2,−1) dan x₀=(1,3). Langkah 1: Aᵏ=diag(2ᵏ,(−1)ᵏ). Langkah 2: kalikan matriks itu dengan x₀. Hasil akhir: xₖ=(2ᵏ,3(−1)ᵏ). Verifikasi: x₁=(2,−3)=Ax₀. Latihan: hitung x₃ dan jelaskan pola tandanya.</p>
<h4>Batas Cakupan</h4>
<p>Tidak dibahas penyelesaian persamaan diferensial, SVD, PCA, kuadrat terkecil, pengondisian, atau implementasi produksi.</p>
<h4>Keterkaitan</h4>
<p>Penutup ini menempatkan hasil spektral sebagai bekal bagi pembahasan aplikasi yang sesuai pada rumpun lain. Sumber: Gilbert Strang, <em>Introduction to Linear Algebra</em>, edisi ke-5 (2016), §6.2–§6.3; David C. Lay, Steven R. Lay, dan Judi J. McDonald, <em>Linear Algebra and Its Applications</em>, edisi ke-5 (2016), §5.3 dan §5.6.</p>
</details>
</details>
