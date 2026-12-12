<h1>Grup Siklik dan Grup Permutasi: Orde, Dekomposisi Siklus, dan Tanda Permutasi</h1>

<h2>Daftar Bab Buku 13</h2>

<details>
<summary><h2>Bab 1: Satu generator dan seluruh grup</h2></summary>

<p><strong>Catatan:</strong> Siklik menyatakan keberadaan satu generator, bukan bentuk penulisan unsur.</p>

<details>
<summary><h3>A. Definisi siklik</h3></summary>

<p><strong>Catatan:</strong> Memuat satu unsur berorde besar belum otomatis membuktikan seluruh grup tercapai.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah suatu grup berhingga atau tak berhingga merupakan grup siklik dengan memeriksa apakah seluruh anggotanya dapat ditulis sebagai pangkat dari satu generator.</p>

<h4>Poin bahasan</h4>
<p>Suatu grup disebut siklik apabila terdapat minimal satu unsur yang pangkat-pangkat bulatnya menghasilkan seluruh anggota grup tersebut. Keberadaan satu unsur pembangkit ini tidak mengharuskan setiap unsur lain menjadi generator, dan bentuk penulisannya dapat berupa perkalian maupun penjumlahan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Grup G disebut siklik jika terdapat g ∈ G sehingga G = ⟨g⟩ = {gᵏ : k ∈ ℤ}. Unsur g tersebut dinamakan generator atau pembangkit dari G.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih kandidat generator g ∈ G, lalu daftarkan semua pangkat gᵏ untuk k ∈ ℤ sampai tidak ada unsur baru yang muncul. Bandingkan himpunan ⟨g⟩ yang terbentuk dengan seluruh anggota G.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau grup aditif ℤ₆ = {0, 1, 2, 3, 4, 5} dengan kandidat generator 5. Langkah 1: Hitung kelipatan 5 modulo 6, yaitu 1·5 ≡ 5, 2·5 ≡ 4, 3·5 ≡ 3, 4·5 ≡ 2, 5·5 ≡ 1, dan 6·5 ≡ 0. Langkah 2: Himpunan ⟨5⟩ = {0, 1, 2, 3, 4, 5} memuat seluruh enam unsur ℤ₆. Hasil akhir: ℤ₆ adalah grup siklik dengan salah satu generatornya 5. Verifikasi: Tidak ada unsur ℤ₆ yang tertinggal dari daftar kelipatan 5, sedangkan ⟨2⟩ = {0, 2, 4} hanya memuat tiga unsur. Latihan: Tunjukkan bahwa 3 adalah generator pada grup aditif ℤ₈.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan aksioma grup, identitas, dan pangkat unsur dari Buku 12 tanpa mengulang pembuktian aksioma dasar. Klasifikasi lengkap semua subgrup siklik dibahas pada Bab 5.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperluas konsep pangkat unsur dari Buku 12 menjadi pembangkitan seluruh grup dan menjadi dasar bagi notasi aditif pada subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>B. Notasi aditif generator</h3></summary>

<p><strong>Catatan:</strong> Pangkat multiplikatif tidak boleh diterapkan mentah-mentah pada operasi penjumlahan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan notasi pangkat multiplikatif gᵏ menjadi kelipatan bilangan bulat kg pada grup siklik yang menggunakan operasi penjumlahan.</p>

<h4>Poin bahasan</h4>
<p>Dalam penulisan abstrak, grup siklik sering ditulis secara multiplikatif sebagai pangkat gᵏ. Namun, pada grup bilangan bulat atau kelas residu aditif, operasi berulang adalah penjumlahan sehingga pangkat gᵏ berubah arti menjadi kelipatan kg dan identitasnya adalah 0, bukan 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pada grup aditif (G, +), subgrup yang dibangkitkan oleh a ∈ G ditulis ⟨a⟩ = {ka : k ∈ ℤ}, dengan 0a = 0 dan (−k)a = k(−a) untuk k &gt; 0.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tetapkan operasi grup terlebih dahulu sebelum menghitung. Jika operasinya penjumlahan, ganti aⁿ dengan na dan ganti a⁻¹ dengan −a.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan anggota ⟨4⟩ dalam grup aditif ℤ₁₂. Langkah 1: Hitung kelipatan 4 modulo 12, dimulai dari 0·4 = 0, 1·4 = 4, 2·4 = 8, dan 3·4 = 12 ≡ 0. Langkah 2: Kelipatan berikutnya 4·4 ≡ 4 dan (−1)·4 = −4 ≡ 8 kembali mengulang unsur yang sama. Hasil akhir: ⟨4⟩ = {0, 4, 8}. Verifikasi: Setiap kelipatan 4k modulo 12 hanya menghasilkan sisa 0, 4, atau 8 karena 4 membagi 12 dengan hasil bagi 3. Latihan: Tentukan semua anggota ⟨6⟩ dalam grup aditif ℤ₁₅.</p>

<h4>Batas Cakupan</h4>
<p>Fokus hanya pada penerjemahan notasi aditif versus multiplikatif. Sifat orde pangkat dan rumus pembagi bersama terbesar dibahas pada Bab 3.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menerjemahkan definisi pada subbab A ke dalam konteks aditif dan menyiapkan pemahaman sifat abelian pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>C. Siklik mengimplikasikan abelian</h3></summary>

<p><strong>Catatan:</strong> Implikasi balik tidak berlaku secara umum dan memerlukan contoh tandingan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap grup siklik pasti bersifat abelian dengan menuliskan dua unsur sebarang sebagai pangkat dari satu generator yang sama.</p>

<h4>Poin bahasan</h4>
<p>Apabila suatu grup dibangkitkan oleh satu unsur g, maka dua unsur sebarang di dalamnya dapat dinyatakan sebagai gᵐ dan gⁿ. Karena penjumlahan bilangan bulat bersifat komutatif, urutan eksponen dapat ditukar sehingga kedua unsur tersebut pasti saling komutatif.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema: Jika G = ⟨g⟩ grup siklik, maka untuk setiap x, y ∈ G berlaku xy = yx, sehingga G abelian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Misalkan x = gᵐ dan y = gⁿ untuk suatu m, n ∈ ℤ. Hitung xy = gᵐgⁿ = gᵐ⁺ⁿ = gⁿ⁺ᵐ = gⁿgᵐ = yx menggunakan hukum eksponen pada satu basis.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan bahwa pasangan unsur a³ dan a⁵ pada grup siklik G = ⟨a⟩ saling komutatif. Langkah 1: Kalikan dari kiri ke kanan, a³·a⁵ = a³⁺⁵ = a⁸. Langkah 2: Kalikan dalam urutan terbalik, a⁵·a³ = a⁵⁺³ = a⁸. Hasil akhir: a³·a⁵ = a⁵·a³ = a⁸, dan argumen yang sama berlaku untuk sebarang pasangan eksponen m, n ∈ ℤ. Verifikasi: Pada ℤ₉ aditif dengan generator 1, pasangan 3·1 + 5·1 = 8 = 5·1 + 3·1. Latihan: Buktikan pernyataan yang sama dalam notasi aditif untuk unsur ma dan na pada grup siklik ⟨a⟩.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian ini menggunakan hukum pangkat dari Buku 12 dan tidak mengasumsikan bahwa G berhingga. Contoh grup abelian yang tidak siklik ditangani terpisah pada subbab D.</p>

<h4>Keterkaitan</h4>
<p>Hasil ini menjembatani definisi subbab A dengan kontraposisinya pada subbab D bahwa grup nonabelian mustahil siklik. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>D. Abelian belum siklik</h3></summary>

<p><strong>Catatan:</strong> Sifat komutatif tidak menjamin adanya satu unsur yang membangkitkan seluruh grup.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menolak anggapan bahwa setiap grup abelian adalah siklik dengan menunjukkan grup empat Klein V₄ sebagai contoh tandingan.</p>

<h4>Poin bahasan</h4>
<p>Kontraposisi dari subbab C menyatakan bahwa grup yang tidak abelian tidak mungkin siklik, tetapi kebalikannya salah. Jika suatu grup abelian berorde n tidak memiliki satu pun unsur berorde n, grup tersebut tidak mempunyai generator tunggal sehingga bukan grup siklik.</p>

<h4>Definisi &amp; notasi</h4>
<p>Grup empat Klein V₄ = {e, a, b, ab} dengan a² = b² = (ab)² = e dan ab = ba adalah grup abelian berorde 4 yang tidak siklik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa sifat komutatif untuk memastikan grup abelian, lalu hitung orde setiap unsur. Jika orde maksimum unsur lebih kecil dari |G|, maka tidak ada generator tunggal.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Periksa apakah U(8) = {1, 3, 5, 7} dengan perkalian modulo 8 merupakan grup siklik. Langkah 1: U(8) abelian karena perkalian modulo 8 komutatif; hitung kuadrat tiap unsur: 1² ≡ 1, 3² = 9 ≡ 1, 5² = 25 ≡ 1, dan 7² = 49 ≡ 1 (mod 8). Langkah 2: Subgrup siklik yang dibangkitkan masing-masing unsur adalah ⟨1⟩ = {1}, ⟨3⟩ = {1, 3}, ⟨5⟩ = {1, 5}, dan ⟨7⟩ = {1, 7}, tidak ada yang berukuran 4. Hasil akhir: U(8) grup abelian berorde 4 yang tidak siklik. Verifikasi: Orde maksimum unsur di U(8) adalah 2, lebih kecil dari |U(8)| = 4. Latihan: Tunjukkan bahwa grup aditif ℤ₂ × ℤ₂ juga abelian tetapi bukan siklik.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada penyangkalan konvers melalui inspeksi orde unsur. Uji siklik umum untuk produk langsung Cₘ × Cₙ dibahas pada Bab 7.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi subbab C dan menjadi dasar bagi pembedaan grup siklik dan non-siklik pada Bab 7 serta Buku 14. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>E. Membuktikan grup dibangkitkan</h3></summary>

<p><strong>Catatan:</strong> Untuk membuktikan G = ⟨g⟩ pada grup berhingga, cukup tunjukkan |⟨g⟩| = |G| atau tampilkan semua anggota.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa grup perkalian unit tertentu seperti U(5) atau U(10) merupakan grup siklik dengan menemukan generatornya.</p>

<h4>Poin bahasan</h4>
<p>Pada grup berhingga yang operasinya berupa perkalian modulo n, menemukan generator berarti mencari satu unit yang pangkat-pangkatnya mencakup seluruh anggota himpunan unit. Pendekatan sistematis mengharuskan perhitungan pangkat berturut-turut hingga kembali ke identitas 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk grup berhingga G berorde n, unsur g ∈ G membangkitkan G jika dan hanya jika ord(g) = n, karena ⟨g⟩ ⊆ G dan |⟨g⟩| = ord(g).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung |G|, lalu uji kandidat g ∈ G dengan menghitung g¹, g², g³, dan seterusnya sampai mencapai e. Jika eksponen terkecil tersebut sama dengan |G|, maka G = ⟨g⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Buktikan bahwa U(10) = {1, 3, 7, 9} adalah grup siklik. Langkah 1: Pilih kandidat g = 3; hitung pangkatnya modulo 10, yaitu 3¹ = 3, 3² = 9, 3³ = 27 ≡ 7, dan 3⁴ = 81 ≡ 1. Langkah 2: Diperoleh ⟨3⟩ = {1, 3, 7, 9} = U(10) dengan |⟨3⟩| = 4 = |U(10)|. Hasil akhir: U(10) siklik dengan generator 3 (dan juga 7). Verifikasi: 7¹ ≡ 7, 7² ≡ 9, 7³ ≡ 3, dan 7⁴ ≡ 1 (mod 10), sedangkan ⟨9⟩ = {1, 9} hanya berorde 2. Latihan: Buktikan bahwa U(7) = {1, 2, 3, 4, 5, 6} siklik dengan menguji unsur 3 sebagai generator.</p>

<h4>Batas Cakupan</h4>
<p>Metode dibatasi pada verifikasi langsung grup berhingga kecil tanpa memakai teorema akar primitif dari teori bilangan.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini mempraktikkan definisi subbab A pada grup unit dari Buku 12 dan mengantar pembahasan panjang periode pada Bab 2. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

</details>

<details>
<summary><h2>Bab 2: Siklik hingga dan tak hingga</h2></summary>

<p><strong>Catatan:</strong> Pangkat pada generator berorde tak hingga unik, sedangkan pada generator berorde hingga berulang secara periodik.</p>

<details>
<summary><h3>A. Pangkat pada generator tak hingga</h3></summary>

<p><strong>Catatan:</strong> Tidak ada dua eksponen berbeda yang menghasilkan unsur sama pada grup siklik tak hingga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa pada grup siklik tak hingga G = ⟨a⟩, berlaku aᵐ = aⁿ jika dan hanya jika m = n.</p>

<h4>Poin bahasan</h4>
<p>Ketika generator a memiliki orde tak hingga, tidak ada pangkat positif yang sama dengan identitas. Akibatnya, setiap bilangan bulat k menghasilkan unsur aᵏ yang benar-benar berbeda, sehingga representasi setiap anggota grup sebagai pangkat generator bersifat tunggal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(a) = ∞ dan aᵐ = aⁿ untuk m, n ∈ ℤ, maka m = n; akibatnya terdapat korespondensi satu-satu antara ℤ dan ⟨a⟩.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Andaikan aᵐ = aⁿ dengan m ≥ n. Kalikan kedua sisi dengan a⁻ⁿ untuk memperoleh aᵐ⁻ⁿ = e; karena ord(a) = ∞ dan m − n ≥ 0, haruslah m − n = 0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada grup aditif (ℤ, +) dengan generator 1, periksa apakah dua kelipatan k·1 dan ℓ·1 dapat sama untuk k ≠ ℓ. Langkah 1: Persamaan k·1 = ℓ·1 memberi (k − ℓ)·1 = 0. Langkah 2: Karena 1 berorde tak hingga di ℤ, tidak ada bilangan bulat tak nol m yang memenuhi m·1 = 0, sehingga k − ℓ = 0. Hasil akhir: k = ℓ, sehingga setiap unsur di ℤ mempunyai indeks kelipatan tunggal terhadap generator 1. Verifikasi: Misalnya 5·1 = 5 berbeda dari (−5)·1 = −5 dan semua kelipatan lainnya. Latihan: Buktikan bahwa dalam grup perkalian ⟨2⟩ ⊆ ℚ⁺, persamaan 2ᵐ = 2ⁿ memaksa m = n.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian tidak menggunakan konsep isomorfisma formal dari Buku 14, melainkan cukup sifat pembatalan dan definisi orde tak hingga dari Buku 12.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menjadi pembeda utama antara kasus tak hingga dan kasus berorde n berhingga pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>B. Pangkat pada generator berorde n</h3></summary>

<p><strong>Catatan:</strong> Kesamaan dua pangkat pada grup siklik berorde n diukur oleh kongruensi modulo n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dan menggunakan kriteria aᵐ = aᵏ jika dan hanya jika m ≡ k (mod n) ketika ord(a) = n berhingga.</p>

<h4>Poin bahasan</h4>
<p>Pada grup siklik berhingga berorde n, pangkat generator berulang setiap n langkah. Oleh sebab itu, dua eksponen yang berbeda tidak lagi menghasilkan unsur berbeda, melainkan menghasilkan unsur yang sama tepat ketika selisih kedua eksponen habis dibagi n.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(a) = n &lt; ∞, maka untuk sebarang m, k ∈ ℤ berlaku aᵐ = aᵏ jika dan hanya jika n | (m − k), yaitu m ≡ k (mod n).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyederhanakan aᵐ saat ord(a) = n, bagi m dengan n menggunakan algoritma pembagian m = qn + r dengan 0 ≤ r &lt; n, sehingga aᵐ = aʳ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam grup siklik C₈ = ⟨a⟩ berorde 8, sederhanakan a²⁷ dan periksa kesamaan a¹¹ = a³. Langkah 1: Bagi 27 dengan 8: 27 = 3·8 + 3, sehingga a²⁷ = (a⁸)³·a³ = e³·a³ = a³. Langkah 2: Untuk a¹¹ dan a³, selisih eksponennya adalah 11 − 3 = 8 = 1·8, yang habis dibagi 8. Hasil akhir: a²⁷ = a¹¹ = a³ di C₈. Verifikasi: 27 ≡ 11 ≡ 3 (mod 8) karena ketiganya bersisa 3 saat dibagi 8. Latihan: Dalam C₉ = ⟨a⟩, tentukan nilai r ∈ {0, 1, …, 8} sehingga a⁴¹ = aʳ.</p>

<h4>Batas Cakupan</h4>
<p>Keterbagian eksponen memakai hasil dasar orde dari Buku 12 tanpa membahas kelas residu sebagai gelanggang.</p>

<h4>Keterkaitan</h4>
<p>Kriteria kongruensi ini menjadi alat utama untuk mereduksi eksponen pada subbab C dan menghitung orde pangkat pada Bab 3. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>C. Bentuk baku anggota hingga</h3></summary>

<p><strong>Catatan:</strong> Setiap unsur grup siklik berorde n dapat ditulis tepat satu kali dengan eksponen antara 0 dan n − 1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendaftarkan seluruh anggota grup siklik berorde n dalam bentuk baku {e, a, a², …, aⁿ⁻¹} dan membuktikan keunikan daftarnya.</p>

<h4>Poin bahasan</h4>
<p>Setelah mereduksi sebarang pangkat ke sisa pembagian non-negatif modulo n, seluruh grup siklik berorde n terwakili oleh tepat n unsur pertama mulai dari pangkat nol hingga pangkat n − 1. Minimalitas orde n memastikan tidak ada dua unsur dalam daftar baku tersebut yang bernilai sama.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika G = ⟨a⟩ dengan |G| = n, maka G = {e, a, a², …, aⁿ⁻¹} dan semua n unsur tersebut berbeda satu sama lain.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis sebarang unsur sebagai aᵐ, reduksi m menjadi sisa r dengan 0 ≤ r &lt; n, lalu gunakan minimalitas n untuk menjamin tidak ada pengulangan sebelum indeks n.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Daftarkan seluruh anggota C₅ = ⟨a⟩ dan nyatakan produk a³·a⁴ dalam bentuk baku. Langkah 1: Karena ord(a) = 5, bentuk bakunya adalah {e, a, a², a³, a⁴}. Langkah 2: Hitung a³·a⁴ = a⁷; karena 7 = 1·5 + 2, diperoleh a⁷ = a². Hasil akhir: Bentuk baku C₅ adalah {e, a, a², a³, a⁴} dan a³·a⁴ = a². Verifikasi: Tidak ada 0 ≤ r &lt; s &lt; 5 yang memenuhi 5 | (s − r), sehingga kelima unsur berbeda. Latihan: Pada C₆ = ⟨a⟩, sederhanakan a⁴·a⁵ dan (a²)⁴ ke dalam bentuk baku.</p>

<h4>Batas Cakupan</h4>
<p>Bentuk baku hanya berlaku bagi grup siklik berhingga dan tidak diterapkan pada grup siklik tak hingga.</p>

<h4>Keterkaitan</h4>
<p>Daftar baku ini digunakan pada subbab E untuk menangani eksponen negatif dan pada Bab 4 untuk menguji kandidat generator. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>D. Generator Z</h3></summary>

<p><strong>Catatan:</strong> Grup siklik tak hingga (ℤ, +) hanya memiliki tepat dua generator, yaitu 1 dan −1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa ⟨k⟩ = ℤ jika dan hanya jika k = 1 atau k = −1, dengan membandingkan ⟨2⟩ dan ⟨−1⟩.</p>

<h4>Poin bahasan</h4>
<p>Pada grup siklik berhingga, banyak generator bergantung pada nilai fungsi Euler. Sebaliknya, pada grup siklik tak hingga (ℤ, +), syarat bahwa kelipatan k harus mencakup bilangan 1 memaksa k membagi 1, sehingga pilihan generatornya hanya dua unsur saja.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam (ℤ, +), subgrup ⟨k⟩ = kℤ sama dengan ℤ jika dan hanya jika 1 ∈ kℤ, yang ekuivalen dengan k ∈ {1, −1}.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji apakah k generator ℤ, periksa apakah terdapat m ∈ ℤ sehingga mk = 1. Jika tidak ada, ⟨k⟩ merupakan subgrup sejati dari ℤ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan ⟨2⟩ dan ⟨−1⟩ dalam grup aditif ℤ. Langkah 1: Setiap unsur di ⟨2⟩ berbentuk 2m (bilangan genap), sehingga 1 ∉ ⟨2⟩ dan ⟨2⟩ ≠ ℤ. Langkah 2: Untuk k = −1, setiap bilangan bulat n ∈ ℤ dapat ditulis sebagai (−n)·(−1), sehingga 1 = (−1)(−1) ∈ ⟨−1⟩ dan ⟨−1⟩ = ℤ. Hasil akhir: −1 adalah generator ℤ, sedangkan 2 bukan generator ℤ. Verifikasi: Persamaan 2m = 1 tidak memiliki solusi bulat, sedangkan (−1)m = 1 dipenuhi oleh m = −1. Latihan: Tentukan apakah ⟨−3⟩ sama dengan ℤ dan sebutkan satu unsur ℤ yang tidak berada di ⟨−3⟩.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan khusus pada grup (ℤ, +) sebagai model grup siklik tak hingga; struktur subgrup kℤ secara umum diperdalam pada Bab 5.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperjelas perbedaan jumlah generator pada grup tak hingga dibandingkan grup berhingga yang dibahas pada Bab 4. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>E. Urutan pangkat dan periode</h3></summary>

<p><strong>Catatan:</strong> Eksponen negatif pada grup siklik berorde n direduksi ke sisa positif terkecil dengan menambahkan kelipatan n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyederhanakan pangkat berindeks negatif seperti a⁻¹⁰ ke bentuk baku berindeks non-negatif menggunakan periode n.</p>

<h4>Poin bahasan</h4>
<p>Invers dari aᵐ adalah a⁻ᵐ, dan pada grup berorde n, mengalikan dengan aⁿ = e tidak mengubah nilai unsur. Dengan menambahkan kelipatan positif n yang cukup besar pada eksponen negatif, kita langsung memperoleh eksponen baku di antara 0 hingga n − 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(a) = n, maka a⁻ᵐ = aⁿ⁻ʳ dengan r adalah sisa pembagian m oleh n, atau cukup cari t ∈ {0, 1, …, n − 1} sehingga t ≡ −m (mod n).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bagi nilai mutlak eksponen negatif dengan n atau tambahkan kelipatan n terdekat sehingga hasilnya masuk ke rentang {0, 1, …, n − 1}.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Jika ord(a) = 7, nyatakan a⁻¹⁰ dan invers dari a⁴ dalam bentuk baku. Langkah 1: Tambahkan kelipatan 7 pada −10: −10 + 2·7 = 4, sehingga a⁻¹⁰ = (a⁷)²·a⁻¹⁰ = a⁴. Langkah 2: Invers dari a⁴ adalah a⁻⁴; dengan menambahkan 7 diperoleh −4 + 7 = 3, sehingga (a⁴)⁻¹ = a³. Hasil akhir: a⁻¹⁰ = a⁴ dan (a⁴)⁻¹ = a³. Verifikasi: a⁴·a³ = a⁷ = e dan a¹⁰·a⁴ = a¹⁴ = (a⁷)² = e. Latihan: Jika ord(b) = 11, sederhanakan b⁻²⁵ dan tentukan invers b⁸ dalam bentuk baku.</p>

<h4>Batas Cakupan</h4>
<p>Prosedur ini berlaku pada grup siklik berorde hingga; untuk ord(a) = ∞, eksponen negatif tidak dapat direduksi ke eksponen positif.</p>

<h4>Keterkaitan</h4>
<p>Kemampuan mereduksi eksponen negatif diperlukan langsung dalam Bab 3 subbab C saat menghitung orde pangkat negatif. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

</details>

<details>
<summary><h2>Bab 3: Orde pangkat melalui pembagi bersama</h2></summary>

<p><strong>Catatan:</strong> Orde suatu pangkat bergantung pada pembagi bersama terbesar dengan orde induknya, bukan pembagian langsung.</p>

<details>
<summary><h3>A. Persamaan identitas pangkat</h3></summary>

<p><strong>Catatan:</strong> Menentukan orde aᵏ berarti mencari bilangan bulat positif m terkecil sehingga km merupakan kelipatan n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengubah syarat (aᵏ)ᵐ = e menjadi kondisi keterbagian n | km dan mencari nilai m positif terkecilnya.</p>

<h4>Poin bahasan</h4>
<p>Ketika ord(a) = n, pangkat (aᵏ)ᵐ sama dengan aᵏᵐ. Berdasarkan sifat keterbagian periode pada Buku 12 dan Bab 2, aᵏᵐ = e terjadi tepat saat n membagi km, sehingga persoalan mencari orde aᵏ berubah menjadi persoalan bilangan bulat mencari kelipatan km terkecil yang habis dibagi n.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(a) = n, maka (aᵏ)ᵐ = e jika dan hanya jika n | km. Akibatnya ord(aᵏ) adalah bilangan bulat positif m terkecil yang memenuhi n | km.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis syarat (aᵏ)ᵐ = aᵏᵐ = e menjadi km ≡ 0 (mod n), lalu bagi n dengan faktor bersama terbesar antara n dan k untuk melihat kelipatan terkecilnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada grup siklik dengan ord(a) = 18 dan k = 6, tentukan bilangan bulat positif m terkecil sehingga (a⁶)ᵐ = e. Langkah 1: Syarat a⁶ᵐ = e ekuivalen dengan 18 | 6m, yang setelah dibagi 6 menjadi 3 | m. Langkah 2: Bilangan bulat positif terkecil yang habis dibagi 3 adalah m = 3. Hasil akhir: ord(a⁶) = 3. Verifikasi: (a⁶)¹ = a⁶ ≠ e, (a⁶)² = a¹² ≠ e, dan (a⁶)³ = a¹⁸ = e. Latihan: Untuk ord(a) = 20 dan k = 8, ubah syarat (a⁸)ᵐ = e menjadi syarat keterbagian pada m dan temukan nilai m terkecilnya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menerjemahkan masalah orde ke kondisi keterbagian dan belum menurunkan rumus umum gcd(n, k) yang dibuktikan pada subbab B.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini merupakan langkah persiapan langsung menuju pembuktian rumus ord(aᵏ) = n / gcd(n, k) pada subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>B. Reduksi dengan gcd</h3></summary>

<p><strong>Catatan:</strong> Faktor persekutuan terbesar antara n dan k menyederhanakan syarat keterbagian n | km.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dan menerapkan rumus ord(aᵏ) = n / gcd(n, k) untuk sebarang bilangan bulat k.</p>

<h4>Poin bahasan</h4>
<p>Jika d = gcd(n, k), maka n/d dan k/d saling koprima. Oleh karena itu, dalam persamaan (n/d) | (k/d)m, faktor k/d tidak menyumbang pembagi bagi n/d sehingga n/d wajib membagi m, yang menetapkan nilai positif terkecil m tepat sama dengan n/d.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema: Jika ord(a) = n &lt; ∞ dan k ∈ ℤ, maka ord(aᵏ) = n / gcd(n, k).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung d = gcd(n, k) menggunakan algoritma Euklides, lalu bagi n dengan d untuk memperoleh orde aᵏ tanpa mendaftarkan seluruh pangkat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diketahui ord(a) = 30; hitung ord(a¹²) dan buktikan rumusnya pada kasus ini. Langkah 1: Hitung d = gcd(30, 12) = 6, sehingga 30/6 = 5 dan 12/6 = 2 dengan gcd(5, 2) = 1. Langkah 2: Syarat 30 | 12m setara dengan 5 | 2m; karena 5 dan 2 koprima, maka 5 | m, sehingga m positif terkecil adalah 5. Hasil akhir: ord(a¹²) = 30 / 6 = 5. Verifikasi: (a¹²)⁵ = a⁶⁰ = (a³⁰)² = e, sedangkan (a¹²)¹ = a¹², (a¹²)² = a²⁴, (a¹²)³ = a⁶, dan (a¹²)⁴ = a¹⁸ bukan e. Latihan: Jika ord(b) = 42, tentukan ord(b¹⁸) dan ord(b²⁵) dengan rumus gcd.</p>

<h4>Batas Cakupan</h4>
<p>Rumus ini hanya berlaku bila ord(a) = n berhingga; kasus tak hingga dibahas pada subbab E.</p>

<h4>Keterkaitan</h4>
<p>Rumus gcd ini adalah jantung dari Bab 3 dan dipakai berulang pada subbab C, D, serta Bab 4 untuk menghitung jumlah generator. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>C. Eksponen negatif dan nol</h3></summary>

<p><strong>Catatan:</strong> Tanda negatif tidak mengubah orde unsur dan eksponen nol selalu menghasilkan orde satu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung orde aᵏ untuk k ≤ 0, termasuk memahami bahwa ord(a⁻ᵏ) = ord(aᵏ) dan ord(a⁰) = 1.</p>

<h4>Poin bahasan</h4>
<p>Pada grup, invers suatu unsur selalu memiliki orde yang sama dengan unsur asalnya karena (a⁻¹)ᵐ = (aᵐ)⁻¹ = e tepat ketika aᵐ = e. Selain itu, gcd(n, −k) = gcd(n, k), sedangkan untuk k = 0 berlaku gcd(n, 0) = n sehingga rumus gcd tetap konsisten memberi orde 1 bagi identitas.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk ord(a) = n: ord(a⁻ᵏ) = ord(aᵏ) = n / gcd(n, k), dan untuk k = 0 berlaku a⁰ = e dengan ord(e) = n / gcd(n, 0) = n / n = 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika k &lt; 0, gunakan gcd(n, |k|) pada rumus orde atau reduksi lebih dahulu ke eksponen positif modulo n. Untuk k = 0, langsung nyatakan ordenya 1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₁₂ = ⟨a⟩, hitung orde a⁻⁸ dan a⁰. Langkah 1: Untuk a⁻⁸, hitung gcd(12, −8) = gcd(12, 8) = 4, sehingga ord(a⁻⁸) = 12 / 4 = 3. Langkah 2: Untuk a⁰ = e, hitung gcd(12, 0) = 12, sehingga ord(a⁰) = 12 / 12 = 1. Hasil akhir: ord(a⁻⁸) = 3 dan ord(a⁰) = 1. Verifikasi: Secara langsung a⁻⁸ = a⁴ di C₁₂ dan (a⁴)³ = a¹² = e dengan a⁴ ≠ e, a⁸ ≠ e. Latihan: Dalam C₁₅ = ⟨a⟩, hitung ord(a⁻¹⁰) dan ord(a⁻¹²).</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian tetap berada pada lingkup grup siklik berhingga dan tidak membahas grup dengan orde tak hingga.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperluas rumus subbab B ke seluruh bilangan bulat ℤ dan menyiapkan penyederhanaan pangkat bertingkat pada subbab D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>D. Orde pangkat bertingkat</h3></summary>

<p><strong>Catatan:</strong> Hukum eksponen (aʳ)ˢ = aʳˢ memungkinkan penyederhanaan pangkat bertingkat sebelum menghitung gcd.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung orde pangkat bertingkat (aʳ)ˢ dalam grup siklik berorde n tanpa keliru mengalikan orde secara langsung.</p>

<h4>Poin bahasan</h4>
<p>Ketika unsur pembangkit dipangkatkan dua kali secara berurutan, hukum pangkat grup mengubah (aʳ)ˢ menjadi aʳˢ. Langkah paling efisien dan bebas galat adalah mereduksi produk eksponen rs modulo n jika perlu, lalu menerapkan rumus gcd satu kali terhadap rs.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(a) = n, maka (aʳ)ˢ = aʳˢ sehingga ord((aʳ)ˢ) = n / gcd(n, rs).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Kalikan kedua eksponen menjadi k = rs (boleh direduksi mod n jika besar), hitung d = gcd(n, k), lalu tentukan n / d.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada C₂₄ = ⟨a⟩, tentukan orde (a⁴)³ dan bandingkan dengan (a³)⁴. Langkah 1: Gunakan hukum pangkat: (a⁴)³ = a⁴·³ = a¹². Langkah 2: Hitung gcd(24, 12) = 12, sehingga ord((a⁴)³) = 24 / 12 = 2. Hasil akhir: ord((a⁴)³) = 2 (dan sama dengan ord((a³)⁴) = ord(a¹²) = 2). Verifikasi: (a¹²)¹ = a¹² ≠ e, sedangkan (a¹²)² = a²⁴ = e; perhatikan juga ord(a⁴) = 6 dan 6 / gcd(6, 3) = 2. Latihan: Pada C₃₆ = ⟨a⟩, tentukan orde (a⁶)⁵ dan (a⁹)⁶.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan memanfaatkan hukum pangkat dari Buku 12 dan rumus gcd dari subbab B tanpa membahas automorfisma grup siklik.</p>

<h4>Keterkaitan</h4>
<p>Penguasaan pangkat bertingkat ini penting untuk memahami bagaimana satu subgrup siklik berada di dalam subgrup siklik lain pada Bab 5. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>E. Orde pada siklik tak hingga</h3></summary>

<p><strong>Catatan:</strong> Pada grup siklik tak hingga, setiap pangkat tak nol tetap berorde tak hingga.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan orde a⁰ = e (orde 1) dari orde aᵏ untuk k ≠ 0 (orde tak hingga) pada grup siklik tak hingga.</p>

<h4>Poin bahasan</h4>
<p>Rumus n / gcd(n, k) tidak boleh diterapkan ketika ord(a) = ∞ karena tidak ada pembagian oleh tak hingga. Pada grup siklik tak hingga, jika k ≠ 0, maka kelipatan mk tidak pernah menjadi nol untuk bilangan bulat positif m mana pun, sehingga hanya identitas yang berorde hingga.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(a) = ∞, maka ord(a⁰) = 1 dan untuk setiap bilangan bulat k ≠ 0 berlaku ord(aᵏ) = ∞.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah k = 0; jika ya, ordenya 1. Jika k ≠ 0, ambil sebarang m &gt; 0 dan tunjukkan mk ≠ 0 sehingga (aᵏ)ᵐ = aᵐᵏ ≠ e.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada grup aditif (ℤ, +), tentukan orde unsur 6 dan unsur 0. Langkah 1: Untuk 6 ≠ 0 dan sebarang bilangan bulat positif m, kelipatan m·6 ≥ 6 &gt; 0, sehingga m·6 ≠ 0 (identitas ℤ). Langkah 2: Untuk unsur 0, kelipatan pertama 1·0 = 0, sehingga ord(0) = 1. Hasil akhir: ord(6) = ∞ dan ord(0) = 1. Verifikasi: Untuk m = 1, 2, 3, nilai m·6 adalah 6, 12, 18 yang tidak satu pun bernilai 0. Latihan: Dalam grup perkalian ⟨3⟩ ⊆ ℚ⁺, tentukan orde 3⁻⁴ dan jelaskan alasannya.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 3 dengan menegaskan batas berlakunya rumus pembagian gcd hanya untuk orde berhingga.</p>

<h4>Keterkaitan</h4>
<p>Kontras antara unsur berorde tak hingga dan berorde hingga ini melengkapi Bab 2 subbab A dan menjadi dasar Bab 5 subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

</details>

<details>
<summary><h2>Bab 4: Generator dan fungsi Euler</h2></summary>

<p><strong>Catatan:</strong> Jumlah generator grup siklik berorde n tepat sama dengan banyaknya bilangan koprima terhadap n.</p>

<details>
<summary><h3>A. Kriteria generator</h3></summary>

<p><strong>Catatan:</strong> Unsur aᵏ membangkitkan Cₙ tepat ketika k koprima terhadap n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menguji apakah suatu pangkat aᵏ merupakan generator grup siklik Cₙ dengan memeriksa syarat gcd(n, k) = 1.</p>

<h4>Poin bahasan</h4>
<p>Sebuah unsur dalam grup siklik berorde n menjadi generator jika dan hanya jika ordenya tepat sama dengan n. Dari rumus Bab 3, ord(aᵏ) = n / gcd(n, k) bernilai n tepat ketika penyebutnya gcd(n, k) bernilai 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pada grup siklik G = ⟨a⟩ berorde n, unsur aᵏ merupakan generator G jika dan hanya jika gcd(n, k) = 1.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji kandidat aᵏ, cukup hitung gcd(n, k). Jika hasilnya 1, maka aᵏ generator; jika lebih besar dari 1, maka aᵏ hanya membangkitkan subgrup sejati berorde n / gcd(n, k).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₁₈ = ⟨a⟩, uji apakah a⁵ dan a⁶ merupakan generator. Langkah 1: Hitung gcd(18, 5) = 1, sehingga ord(a⁵) = 18 / 1 = 18 = |C₁₈|. Langkah 2: Hitung gcd(18, 6) = 6 &gt; 1, sehingga ord(a⁶) = 18 / 6 = 3 &lt; 18. Hasil akhir: a⁵ adalah generator C₁₈, sedangkan a⁶ bukan generator. Verifikasi: (a⁶)³ = a¹⁸ = e sehingga ⟨a⁶⟩ = {e, a⁶, a¹²} hanya berisi 3 unsur. Latihan: Dalam grup aditif ℤ₂₀, tentukan apakah 7 dan 12 merupakan generator.</p>

<h4>Batas Cakupan</h4>
<p>Kriteria ini berlaku untuk grup siklik berhingga sebarang, baik ditulis multiplikatif maupun aditif, tanpa membahas grup non-siklik.</p>

<h4>Keterkaitan</h4>
<p>Kriteria gcd = 1 ini merupakan penerapan langsung rumus Bab 3 subbab B dan menjadi dasar pendaftaran seluruh generator pada subbab B. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>B. Daftar unit eksponen</h3></summary>

<p><strong>Catatan:</strong> Himpunan eksponen generator pada Cₙ berkorespondensi tepat dengan anggota grup unit U(n).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendaftarkan seluruh generator grup siklik berorde n dengan mencari semua bilangan 1 ≤ k ≤ n yang koprima terhadap n.</p>

<h4>Poin bahasan</h4>
<p>Karena seluruh anggota Cₙ terwakili secara baku oleh eksponen 0 ≤ k &lt; n, mencari semua generator berarti menyaring eksponen dalam rentang tersebut yang memenuhi gcd(n, k) = 1. Untuk n &gt; 1, indeks 0 selalu gagal karena gcd(n, 0) = n &gt; 1, sehingga himpunan eksponennya identik dengan U(n).</p>

<h4>Definisi &amp; notasi</h4>
<p>Himpunan semua generator dari Cₙ = ⟨a⟩ (untuk n &gt; 1) adalah {aᵏ : 1 ≤ k &lt; n dan gcd(n, k) = 1}.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan bilangan bulat dari 1 hingga n − 1, coret kelipatan faktor prima dari n, lalu tuliskan aᵏ untuk setiap bilangan k yang tersisa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Daftarkan seluruh generator grup siklik C₁₈ = ⟨a⟩. Langkah 1: Faktor prima dari 18 adalah 2 dan 3; dari 1 sampai 17, coret semua bilangan genap dan kelipatan 3. Langkah 2: Bilangan yang tersisa dengan gcd(18, k) = 1 adalah 1, 5, 7, 11, 13, dan 17. Hasil akhir: C₁₈ memiliki 6 generator, yaitu a, a⁵, a⁷, a¹¹, a¹³, dan a¹⁷. Verifikasi: Tidak satu pun dari {1, 5, 7, 11, 13, 17} yang habis dibagi 2 atau 3, sedangkan 9, 15, dan bilangan genap lainnya berbagi faktor dengan 18. Latihan: Daftarkan seluruh generator pada grup aditif ℤ₁₅.</p>

<h4>Batas Cakupan</h4>
<p>Fokus hanya pada pendaftaran eksponen generator tanpa membahas struktur perkalian grup U(n) sebagai grup tersendiri yang sudah dibahas di Buku 12.</p>

<h4>Keterkaitan</h4>
<p>Daftar eksponen pada subbab B ini langsung menjelaskan cara menghitung jumlah total generator memakai fungsi totien Euler pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>C. Jumlah generator</h3></summary>

<p><strong>Catatan:</strong> Banyaknya generator grup siklik berorde n selalu sama dengan nilai fungsi Euler φ(n).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung banyaknya generator Cₙ menggunakan fungsi totien Euler φ(n) tanpa harus mendaftarkan seluruh unsurnya.</p>

<h4>Poin bahasan</h4>
<p>Fungsi totien Euler φ(n) didefinisikan sebagai banyaknya bilangan bulat positif yang kurang dari atau sama dengan n dan koprima dengan n. Karena setiap eksponen demikian menghasilkan satu generator unik di Cₙ, jumlah generator Cₙ tepat sama dengan φ(n), yang mudah dihitung lewat faktorisasi prima n.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk Cₙ berorde n ≥ 1, banyaknya generator adalah φ(n). Jika n = p₁ᵉ¹ · p₂ᵉ² · … · pᵣᵉʳ, maka φ(n) = n · ∏ (1 − 1/pᵢ).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan n menjadi perkalian bilangan prima berbeda, lalu gunakan rumus perkalian φ(n) untuk memperoleh jumlah generator secara langsung.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung banyaknya generator grup siklik C₁₂ dan C₃₆. Langkah 1: Untuk n = 12 = 2²·3, diperoleh φ(12) = 12·(1 − 1/2)·(1 − 1/3) = 12·(1/2)·(2/3) = 4. Langkah 2: Untuk n = 36 = 2²·3², diperoleh φ(36) = 36·(1 − 1/2)·(1 − 1/3) = 12. Hasil akhir: C₁₂ memiliki 4 generator dan C₃₆ memiliki 12 generator. Verifikasi: Pada C₁₂, keempat eksponen koprima kurang dari 12 adalah 1, 5, 7, dan 11. Latihan: Hitung banyaknya generator dari C₂₅ dan C₃₀ menggunakan rumus φ(n).</p>

<h4>Batas Cakupan</h4>
<p>Rumus φ(n) disajikan sebagai alat pencacahan generator grup siklik, bukan pembuktian mendalam sifat multiplikatif fungsi teori bilangan.</p>

<h4>Keterkaitan</h4>
<p>Penghitungan jumlah generator ini melengkapi subbab B dan berguna pada Bab 5 subbab D untuk menghitung banyaknya unsur pada setiap orde pembagi. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>D. Generator dari generator lain</h3></summary>

<p><strong>Catatan:</strong> Setiap generator pada Cₙ dapat dinyatakan sebagai pangkat dari generator lainnya melalui invers modulo n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan generator awal a sebagai pangkat dari generator baru b = aᵏ dengan mencari invers perkalian k modulo n.</p>

<h4>Poin bahasan</h4>
<p>Apabila b = aᵏ adalah generator lain dari grup siklik Cₙ = ⟨a⟩, maka b sendiri membangkitkan seluruh grup sehingga unsur a pasti merupakan salah satu pangkat bᵐ. Nilai m tersebut memenuhi km ≡ 1 (mod n), yang dijamin ada karena gcd(n, k) = 1.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika Cₙ = ⟨a⟩ dan b = aᵏ dengan gcd(n, k) = 1, maka a = bᵐ untuk m ∈ ℤ yang memenuhi km ≡ 1 (mod n).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Selesaikan kekongruenan linear km ≡ 1 (mod n) dengan coba-coba sistematis atau algoritma Euklides diperluas, lalu pastikan bᵐ = aᵏᵐ = a.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₇ = ⟨a⟩, misalkan b = a³; nyatakan a sebagai pangkat dari b. Langkah 1: Karena gcd(7, 3) = 1, cari m ∈ {1, …, 6} sehingga 3m ≡ 1 (mod 7). Langkah 2: Uji m = 5: 3·5 = 15 = 2·7 + 1 ≡ 1 (mod 7), sehingga b⁵ = (a³)⁵ = a¹⁵ = (a⁷)²·a = a. Hasil akhir: a = b⁵. Verifikasi: Pangkat-pangkat b adalah b¹ = a³, b² = a⁶, b³ = a², b⁴ = a⁵, b⁵ = a, b⁶ = a⁴, dan b⁷ = e. Latihan: Dalam C₁₁ = ⟨a⟩ dengan b = a⁴, tentukan m sehingga a = bᵐ.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan kekongruenan linear sederhana modulo n tanpa memerlukan struktur gelanggang hasil bagi dari buku lanjut.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memperdalam arti kesetaraan antar-generator yang disiapkan pada subbab A dan dipakai pada Bab 6 subbab A. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>E. Kesalahan pembagian orde</h3></summary>

<p><strong>Catatan:</strong> Membagi n dengan k secara langsung salah ketika k tidak membagi n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendeteksi dan memperbaiki kesalahan umum yang mengira ord(aᵏ) = n/k saat k tidak membagi n.</p>

<h4>Poin bahasan</h4>
<p>Kesalahan paling sering dalam menghitung orde pangkat adalah menganggap ord(aᵏ) = n/k. Rumus itu hanya kebetulan benar bila k membagi n karena saat itulah gcd(n, k) = k; jika k tidak membagi n, hasil n/k bahkan bukan bilangan bulat dan harus diganti dengan n / gcd(n, k).</p>

<h4>Definisi &amp; notasi</h4>
<p>Salah: ord(aᵏ) = n/k. Benar: ord(aᵏ) = n / gcd(n, k) untuk semua k ∈ ℤ ketika ord(a) = n.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah penyebut yang digunakan adalah gcd(n, k) dan bukan k semata; pastikan hasil akhir selalu berupa bilangan bulat positif pembagi n.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diagnosis klaim keliru bahwa dalam C₁₂ = ⟨a⟩ berlaku ord(a⁸) = 12/8 = 1,5. Langkah 1: Kesalahan muncul karena 8 tidak membagi 12, sedangkan orde unsur dalam grup berhingga wajib bilangan bulat positif. Langkah 2: Hitung nilai benar dengan gcd(12, 8) = 4, sehingga ord(a⁸) = 12 / 4 = 3. Hasil akhir: Klaim 1,5 salah; orde sebenarnya adalah ord(a⁸) = 3. Verifikasi: (a⁸)¹ = a⁸ ≠ e, (a⁸)² = a¹⁶ = a⁴ ≠ e, dan (a⁸)³ = a²⁴ = (a¹²)² = e. Latihan: Koreksi klaim bahwa dalam C₁₅ = ⟨a⟩ berlaku ord(a¹⁰) = 15/10 = 1,5 dan hitung nilai sebenarnya.</p>

<h4>Batas Cakupan</h4>
<p>Fokus pada diagnosis kekeliruan perhitungan orde pangkat dalam Cₙ; teorema Lagrange secara umum sudah dibahas di Buku 12.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 4 dengan mengokohkan perbedaan antara k dan gcd(n, k) sebelum masuk ke klasifikasi subgrup pada Bab 5. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

</details>

<details>
<summary><h2>Bab 5: Semua subgrup grup siklik</h2></summary>

<p><strong>Catatan:</strong> Setiap subgrup dari grup siklik juga siklik, dan untuk grup berorde n ada tepat satu subgrup untuk tiap pembagi.</p>

<details>
<summary><h3>A. Subgrup trivial siklik</h3></summary>

<p><strong>Catatan:</strong> Subgrup identitas {e} juga merupakan subgrup siklik yang dibangkitkan oleh e.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa subgrup trivial {e} dan grup induk G sendiri keduanya memenuhi definisi subgrup siklik dari G = ⟨a⟩.</p>

<h4>Poin bahasan</h4>
<p>Sebelum membuktikan sifat umum bahwa setiap subgrup dari grup siklik adalah siklik, kasus batas {e} harus ditangani tersendiri. Hal ini penting karena pembuktian umum menggunakan eksponen positif terkecil dari unsur tak identitas, sedangkan {e} tidak memuat pangkat positif nonidentitas pada grup tak hingga.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam G = ⟨a⟩, subgrup trivial H = {e} = ⟨e⟩ adalah siklik berorde 1, sedangkan G = ⟨a⟩ sendiri merupakan subgrup tak sejati yang siklik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa kasus H = {e} secara terpisah dengan mengambil e sebagai generatornya sebelum menerapkan argumen eksponen positif minimum.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau subgrup trivial pada C₁₂ = ⟨a⟩ dan (ℤ, +). Langkah 1: Dalam C₁₂, subgrup {e} dibangkitkan oleh a⁰ = e karena ⟨e⟩ = {eᵏ : k ∈ ℤ} = {e}, dan C₁₂ sendiri dibangkitkan oleh a. Langkah 2: Dalam (ℤ, +), subgrup {0} dibangkitkan oleh 0 karena ⟨0⟩ = {k·0 : k ∈ ℤ} = {0}. Hasil akhir: {e} dan {0} masing-masing merupakan subgrup siklik berorde 1. Verifikasi: Tidak ada unsur lain di luar e pada ⟨e⟩ sehingga syarat satu generator terpenuhi. Latihan: Sebutkan generator bagi kedua subgrup trivial dalam grup perkalian U(5).</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini memisahkan kasus trivial agar bukti eksponen positif minimum pada subbab B berjalan rapi tanpa celah pembagian nol.</p>

<h4>Keterkaitan</h4>
<p>Kasus trivial ini menjadi langkah pembuka dari Teorema Fundamental Grup Siklik yang dibuktikan pada subbab B–E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>B. Eksponen positif minimum</h3></summary>

<p><strong>Catatan:</strong> Prinsip urutan baik bilangan bulat menjamin setiap subgrup tak trivial dari grup siklik bersifat siklik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap subgrup H dari grup siklik G = ⟨a⟩ adalah siklik dengan memilih eksponen positif terkecil d sehingga aᵈ ∈ H.</p>

<h4>Poin bahasan</h4>
<p>Jika H memuat suatu unsur selain identitas, maka H pasti memuat pangkat dengan eksponen positif karena subgrup tertutup terhadap invers. Berdasarkan prinsip urutan baik, ada eksponen positif terkecil d dengan aᵈ ∈ H, dan algoritma pembagian memaksa setiap unsur lain di H merupakan pangkat dari aᵈ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema: Jika G = ⟨a⟩ dan H ≤ G dengan H ≠ {e}, maka H = ⟨aᵈ⟩ dengan d = min{k ∈ ℤ⁺ : aᵏ ∈ H}.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih d positif terkecil dengan aᵈ ∈ H. Ambil sebarang aᵐ ∈ H, bagi m = qd + r (0 ≤ r &lt; d), lalu tunjukkan aʳ = aᵐ(aᵈ)⁻ᑫ ∈ H sehingga minimalitas d memaksa r = 0.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₁₈ = ⟨a⟩, misalkan subgrup H memuat a⁶ dan a¹⁵; tentukan generator H lewat eksponen positif minimum. Langkah 1: Karena H tertutup terhadap operasi dan invers, a¹⁵·(a⁶)⁻² = a¹⁵⁻¹² = a³ ∈ H. Langkah 2: Apakah ada eksponen positif lebih kecil dari 3 di H? Jika a¹ atau a² berada di H, maka H akan berbeda dari kelipatan 3; karena 6 = 2·3 dan 15 = 5·3, eksponen positif terkecil yang terbentuk adalah d = 3. Hasil akhir: H = ⟨a³⟩ = {e, a³, a⁶, a⁹, a¹², a¹⁵}. Verifikasi: Setiap eksponen di H adalah kelipatan 3, dan 3 adalah pembagi 18. Latihan: Dalam C₂₀ = ⟨a⟩, tentukan generator subgrup H yang dibentuk oleh unsur a⁸ dan a¹² menggunakan eksponen positif terkecil.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian berlaku untuk grup siklik berhingga maupun tak hingga, tetapi belum membahas ketunggalan untuk tiap pembagi.</p>

<h4>Keterkaitan</h4>
<p>Teorema inti subbab B ini menjadi pondasi bagi subbab C (kasus ℤ) serta subbab D dan E (kasus Cₙ). Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>C. Subgrup siklik tak hingga</h3></summary>

<p><strong>Catatan:</strong> Setiap subgrup dari (ℤ, +) berbentuk dℤ untuk tepat satu bilangan bulat non-negatif d.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa setiap subgrup dari (ℤ, +) berbentuk dℤ untuk tepat satu bilangan bulat non-negatif d ≥ 0 serta menentukan generator tunggal d dari suatu himpunan kelipatan.</p>

<h4>Poin bahasan</h4>
<p>Menerapkan teorema eksponen positif minimum pada (ℤ, +) menunjukkan bahwa setiap subgrup tak nol H ≤ ℤ adalah himpunan semua kelipatan bilangan bulat positif terkecil d di dalamnya, yakni dℤ. Jika H = {0}, maka d = 0 dan H = 0ℤ. Keunikan d ≥ 0 terjamin karena jika d₁ℤ = d₂ℤ dengan d₁, d₂ ≥ 0, maka d₁ | d₂ dan d₂ | d₁ sehingga d₁ = d₂.</p>

<h4>Definisi &amp; notasi</h4>
<p>Setiap subgrup H ≤ (ℤ, +) berbentuk dℤ = {dk : k ∈ ℤ} untuk tepat satu bilangan bulat non-negatif d ≥ 0, di mana d = min(H ∩ ℤ⁺) jika H ≠ {0} dan d = 0 jika H = {0}.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk mengidentifikasi bentuk dℤ dari suatu subgrup tak nol H ≤ (ℤ, +), temukan elemen positif terkecil d ∈ H ∩ ℤ⁺, lalu buktikan setiap x ∈ H habis dibagi d karena sisa pembagian x oleh d harus bernilai 0 ∈ H.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan generator non-negatif tunggal d sehingga himpunan H = {x ∈ ℤ : 4 | x dan 6 | x} berbentuk dℤ, lalu buktikan keunikan d. Langkah 1: Karena 4 | x dan 6 | x ekuivalen dengan lcm(4, 6) | x, yakni 12 | x, elemen positif terkecil di H adalah d = 12, sehingga setiap unsur H merupakan kelipatan 12 (H = 12ℤ). Langkah 2: Andaikan 12ℤ = d'ℤ untuk suatu d' ≥ 0; maka 12 ∈ d'ℤ (sehingga d' | 12) dan d' ∈ 12ℤ (sehingga 12 | d'), yang memaksa d' = 12. Hasil akhir: H = 12ℤ dengan generator non-negatif tunggal d = 12. Verifikasi: Bilangan positif di H dimulai dari 12, 24, 36, … dan tidak ada bilangan bulat positif &lt; 12 yang habis dibagi 4 sekaligus 6. Latihan: Tentukan bilangan bulat d ≥ 0 sehingga subgrup K = {…, −15, −10, −5, 0, 5, 10, 15, …} berbentuk dℤ dan verifikasi bahwa K ≠ 10ℤ.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada bentuk tunggal dℤ dan keunikan d ≥ 0 tanpa membahas subgrup yang dibangkitkan oleh dua bilangan bulat ⟨m, n⟩ = gcd(m, n)ℤ (yang dibahas khusus pada Bab 6D) maupun teori ideal gelanggang utama dari Buku 17.</p>

<h4>Keterkaitan</h4>
<p>Hasil dℤ ini melengkapi Bab 2 subbab D dan dipakai pada Bab 6 subbab B–D untuk membandingkan inklusi dan irisan di ℤ. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>D. Subgrup orde pembagi</h3></summary>

<p><strong>Catatan:</strong> Untuk setiap pembagi positif k dari n, grup Cₙ selalu memiliki subgrup siklik berorde k.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengonstruksi subgrup berorde k dari Cₙ = ⟨a⟩ untuk sebarang pembagi positif k | n menggunakan generator aⁿ/ᵏ.</p>

<h4>Poin bahasan</h4>
<p>Teorema Lagrange dari Buku 12 membatasi orde subgrup menjadi pembagi orde grup, tetapi tidak menjamin keberadaannya untuk setiap pembagi pada grup umum. Khusus untuk grup siklik Cₙ, keberadaan itu dijamin penuh: jika k membagi n, unsur aⁿ/ᵏ berorde tepat k sehingga membangkitkan subgrup berorde k.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika G = ⟨a⟩ berorde n dan k | n dengan k &gt; 0, maka H = ⟨aⁿ/ᵏ⟩ adalah subgrup dari G dengan |H| = k.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membangun subgrup berorde k di Cₙ (dengan k | n), hitung m = n / k dan nyatakan subgrupnya sebagai ⟨aᵐ⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada C₁₂ = ⟨a⟩, bangun subgrup yang berorde 3 dan subgrup yang berorde 4. Langkah 1: Untuk k = 3, hitung m = 12 / 3 = 4, sehingga subgrupnya adalah ⟨a⁴⟩ = {e, a⁴, a⁸} dengan ord(a⁴) = 12 / gcd(12, 4) = 3. Langkah 2: Untuk k = 4, hitung m = 12 / 4 = 3, sehingga subgrupnya adalah ⟨a³⟩ = {e, a³, a⁶, a⁹} dengan ord(a³) = 12 / gcd(12, 3) = 4. Hasil akhir: Subgrup berorde 3 adalah ⟨a⁴⟩ dan subgrup berorde 4 adalah ⟨a³⟩. Verifikasi: Banyaknya anggota kedua himpunan masing-masing tepat 3 dan 4, sesuai pembagi 12. Latihan: Pada C₂₄ = ⟨a⟩, tentukan generator subgrup berorde 6 dan daftarkan seluruh anggotanya.</p>

<h4>Batas Cakupan</h4>
<p>Konstruksi ini membuktikan eksistensi subgrup untuk setiap pembagi n; ketunggalannya dibuktikan pada subbab E.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memanfaatkan rumus orde pangkat Bab 3 dan menjadi bagian eksistensi dari Teorema Fundamental Grup Siklik. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>E. Keunikan subgrup tiap orde</h3></summary>

<p><strong>Catatan:</strong> Grup siklik berorde n memiliki tepat satu subgrup untuk setiap pembagi positif n, tidak pernah dua.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa jika H dan K keduanya subgrup dari Cₙ berorde k, maka H = K = ⟨aⁿ/ᵏ⟩.</p>

<h4>Poin bahasan</h4>
<p>Berbeda dengan grup non-siklik seperti U(8) yang memiliki tiga subgrup berorde 2, grup siklik berorde n hanya memiliki satu subgrup untuk tiap orde pembagi k. Alasannya adalah eksponen positif minimum d dari subgrup berorde k wajib memenuhi n/d = k, sehingga d terkunci tunggal pada n/k.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema Fundamental Grup Siklik (Ketunggalan): Dalam Cₙ = ⟨a⟩, jika H ≤ Cₙ dan |H| = k, maka H = ⟨aⁿ/ᵏ⟩. Jadi ada korespondensi satu-satu antara pembagi positif n dan subgrup Cₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Misalkan H ≤ Cₙ berorde k. Menurut subbab B, H = ⟨aᵈ⟩ untuk pembagi d dari n, sehingga k = |H| = ord(aᵈ) = n/d, yang memaksa d = n/k.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan mengapa C₁₂ = ⟨a⟩ hanya memiliki satu subgrup berorde 4, lalu hitung banyaknya unsur di C₁₂ yang berorde 4. Langkah 1: Setiap subgrup H ≤ C₁₂ berorde 4 harus berbentuk ⟨aᵈ⟩ dengan d = 12 / 4 = 3, sehingga H = ⟨a³⟩ = {e, a³, a⁶, a⁹} tunggal. Langkah 2: Setiap unsur berorde 4 di C₁₂ harus membangkitkan subgrup berorde 4 yang sama ini, sehingga banyaknya unsur berorde 4 di C₁₂ sama dengan jumlah generator ⟨a³⟩, yaitu φ(4) = 2 (yaitu a³ dan a⁹). Hasil akhir: C₁₂ memiliki tepat satu subgrup berorde 4, yakni ⟨a³⟩, dengan 2 unsur berorde 4. Verifikasi: Pembagi positif 12 ada enam (1, 2, 3, 4, 6, 12), jadi C₁₂ memiliki tepat 6 subgrup. Latihan: Tentukan seluruh subgrup C₁₅ dan banyaknya unsur berorde 5 di dalam C₁₅.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 5 dan tidak membahas kekisi subgrup pada grup non-siklik (yang membutuhkan analisis generator ganda di Buku 16).</p>

<h4>Keterkaitan</h4>
<p>Ketunggalan subgrup tiap orde ini digunakan pada Bab 6 subbab A dan E untuk menguji kesamaan dan irisan dua subgrup siklik. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

</details>

<details>
<summary><h2>Bab 6: Inklusi, irisan dan pembangkitan siklik</h2></summary>

<p><strong>Catatan:</strong> Relasi himpunan antar-subgrup siklik di ℤ dan Cₙ sepenuhnya dikendalikan oleh keterbagian, gcd, dan lcm.</p>

<details>
<summary><h3>A. Kapan dua generator memberi subgrup sama</h3></summary>

<p><strong>Catatan:</strong> Dua pangkat aʳ dan aˢ membangkitkan subgrup sama tepat ketika gcd dengan n bernilai sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan apakah ⟨aʳ⟩ = ⟨aˢ⟩ di Cₙ dengan membandingkan gcd(n, r) dan gcd(n, s).</p>

<h4>Poin bahasan</h4>
<p>Karena hanya ada satu subgrup untuk setiap orde di Cₙ, dua subgrup ⟨aʳ⟩ dan ⟨aˢ⟩ sama tepat ketika keduanya memiliki orde yang sama. Dengan rumus Bab 3, kesamaan ord(aʳ) = ord(aˢ) berarti n / gcd(n, r) = n / gcd(n, s), yang langsung menyederhanakan uji kesamaan menjadi perbandingan gcd.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam Cₙ = ⟨a⟩, berlaku ⟨aʳ⟩ = ⟨aˢ⟩ jika dan hanya jika gcd(n, r) = gcd(n, s).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung gcd(n, r) dan gcd(n, s). Jika keduanya sama, kedua subgrup identik; jika berbeda, subgrupnya berbeda.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₁₂ = ⟨a⟩, periksa apakah ⟨a⁴⟩ = ⟨a⁸⟩ dan apakah ⟨a⁴⟩ = ⟨a⁶⟩. Langkah 1: Hitung gcd(12, 4) = 4 dan gcd(12, 8) = 4; karena sama, keduanya berorde 12/4 = 3 dan sama-sama menghasilkan {e, a⁴, a⁸}. Langkah 2: Hitung gcd(12, 6) = 6 ≠ 4, sehingga ord(a⁶) = 2 ≠ 3. Hasil akhir: ⟨a⁴⟩ = ⟨a⁸⟩, sedangkan ⟨a⁴⟩ ≠ ⟨a⁶⟩. Verifikasi: ⟨a⁸⟩ = {e, a⁸, a¹⁶ = a⁴} persis sama dengan ⟨a⁴⟩. Latihan: Dalam C₂₀ = ⟨a⟩, tentukan pangkat lain aˢ (dengan 0 ≤ s &lt; 20) yang membangkitkan subgrup yang sama dengan ⟨a⁶⟩.</p>

<h4>Batas Cakupan</h4>
<p>Uji kesamaan berdasarkan gcd ini khusus berlaku pada grup siklik berhingga; untuk grup siklik tak hingga ℤ, ⟨r⟩ = ⟨s⟩ terjadi hanya jika r = ±s.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memanfaatkan ketunggalan subgrup pada Bab 5 subbab E dan menjadi dasar relasi inklusi pada subbab B dan E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>B. Inklusi pada Z</h3></summary>

<p><strong>Catatan:</strong> Arah inklusi subgrup di (ℤ, +) berlawanan dengan arah keterbagian generatornya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa mℤ ⊆ nℤ jika dan hanya jika n membagi m untuk sebarang bilangan bulat m dan n.</p>

<h4>Poin bahasan</h4>
<p>Pada grup siklik tak hingga (ℤ, +), semakin besar pembaginya justru semakin kecil himpunan kelipatannya. Subgrup mℤ termuat di dalam nℤ tepat ketika generator m itu sendiri merupakan anggota nℤ, yaitu ketika n membagi m.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk m, n ∈ ℤ, berlaku mℤ ⊆ nℤ jika dan hanya jika n | m.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji mℤ ⊆ nℤ, periksa apakah m habis dibagi oleh n. Jangan terbalik menguji apakah m membagi n.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan relasi inklusi antara 6ℤ, 2ℤ, dan 3ℤ di (ℤ, +). Langkah 1: Karena 2 | 6 (6 = 3·2) dan 3 | 6 (6 = 2·3), maka 6 ∈ 2ℤ dan 6 ∈ 3ℤ, sehingga setiap kelipatan 6 pasti kelipatan 2 dan 3. Langkah 2: Sebaliknya, 2 ∉ 6ℤ dan 3 ∉ 6ℤ karena 6 tidak membagi 2 maupun 3. Hasil akhir: 6ℤ ⊂ 2ℤ dan 6ℤ ⊂ 3ℤ (inklusi sejati). Verifikasi: 6ℤ = {…, −6, 0, 6, 12, …} seluruhnya termuat di 2ℤ = {…, −2, 0, 2, 4, 6, …}. Latihan: Tentukan apakah 12ℤ ⊆ 4ℤ dan apakah 8ℤ ⊆ 12ℤ.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada subgrup tak hingga (ℤ, +); kondisi inklusi pada grup siklik berhingga Cₙ memiliki prinsip kebalikan yang sama terhadap d = gcd(n, k).</p>

<h4>Keterkaitan</h4>
<p>Relasi inklusi ini digunakan langsung untuk menurunkan rumus irisan pada subbab C dan pembangkitan gabungan pada subbab D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>C. Irisan subgrup integer</h3></summary>

<p><strong>Catatan:</strong> Irisan dua subgrup bilangan bulat mℤ ∩ nℤ dibangkitkan oleh kelipatan persekutuan terkecil lcm(m, n).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan irisan mℤ ∩ nℤ sebagai lcm(m, n)ℤ dengan memadukan syarat keterbagian.</p>

<h4>Poin bahasan</h4>
<p>Suatu bilangan bulat x berada dalam irisan mℤ ∩ nℤ jika dan hanya jika x merupakan kelipatan m dan sekaligus kelipatan n. Berdasarkan definisi teori bilangan, kelipatan bersama positif terkecil dari m dan n adalah lcm(m, n), sehingga himpunan semua kelipatan bersama itu tepat sama dengan lcm(m, n)ℤ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk m, n &gt; 0, berlaku mℤ ∩ nℤ = lcm(m, n)ℤ, dengan lcm(m, n) = (m·n) / gcd(m, n).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung d = gcd(m, n), lalu hitung L = (m·n) / d. Irisan kedua subgrup adalah Lℤ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan irisan 4ℤ ∩ 6ℤ dan 9ℤ ∩ 15ℤ dalam (ℤ, +). Langkah 1: Untuk 4 dan 6, gcd(4, 6) = 2, sehingga lcm(4, 6) = (4·6) / 2 = 12. Langkah 2: Untuk 9 dan 15, gcd(9, 15) = 3, sehingga lcm(9, 15) = (9·15) / 3 = 45. Hasil akhir: 4ℤ ∩ 6ℤ = 12ℤ dan 9ℤ ∩ 15ℤ = 45ℤ. Verifikasi: Bilangan positif terkecil yang habis dibagi 4 dan 6 adalah 12 (bukan 24), karena 12 = 3·4 = 2·6. Latihan: Tentukan generator positif untuk irisan 8ℤ ∩ 12ℤ dan 10ℤ ∩ 14ℤ.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan definisi kelipatan bersama terkecil pada ℤ tanpa memasuki struktur gelanggang modulo.</p>

<h4>Keterkaitan</h4>
<p>Irisan melalui lcm ini berpasangan dengan pembangkitan gabungan melalui gcd pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>D. Pembangkitan gabungan integer</h3></summary>

<p><strong>Catatan:</strong> Subgrup terkecil yang memuat mℤ dan nℤ adalah mℤ + nℤ = gcd(m, n)ℤ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan subgrup terkecil di ℤ yang memuat m dan n sebagai gcd(m, n)ℤ dan menuliskan generatornya sebagai kombinasi linear m dan n.</p>

<h4>Poin bahasan</h4>
<p>Gabungan himpunan mℤ ∪ nℤ umumnya bukan subgrup karena tidak tertutup terhadap penjumlahan. Subgrup terkecil yang memuat keduanya, yakni ⟨m, n⟩, terdiri atas semua kombinasi linear mx + ny, yang menurut identitas Bezout tepat sama dengan himpunan kelipatan gcd(m, n).</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk m, n ∈ ℤ tidak keduanya nol, berlaku ⟨m, n⟩ = mℤ + nℤ = gcd(m, n)ℤ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung d = gcd(m, n) menggunakan algoritma Euklides, lalu telusuri balik algoritma tersebut untuk menyatakan d = mx + ny sebagai bukti keanggotaan d ∈ ⟨m, n⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan subgrup ⟨6, 10⟩ di (ℤ, +) dan buktikan bahwa 2 ∈ ⟨6, 10⟩. Langkah 1: Hitung gcd(6, 10) = 2, sehingga kandidat subgrup adalah 2ℤ. Langkah 2: Nyatakan 2 = 2·6 + (−1)·10, sehingga 2 memang dapat dibentuk dari penjumlahan kelipatan 6 dan 10, sementara setiap 6x + 10y = 2(3x + 5y) ∈ 2ℤ. Hasil akhir: ⟨6, 10⟩ = 2ℤ. Verifikasi: 6 = 3·2 ∈ 2ℤ dan 10 = 5·2 ∈ 2ℤ, dan 2 = 12 − 10. Latihan: Tentukan subgrup ⟨15, 21⟩ di ℤ dan nyatakan generator positifnya sebagai kombinasi linear 15 dan 21.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan terbatas pada pembangkitan dua unsur di (ℤ, +) sebagai kelanjutan Buku 12 Bab 13 tentang subgrup yang dibangkitkan.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi subbab C tentang irisan dan memperlihatkan dualitas gcd–lcm sebelum diterapkan pada grup berhingga Cₙ di subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.4; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1.</p>

</details>

<details>
<summary><h3>E. Irisan pada Cn</h3></summary>

<p><strong>Catatan:</strong> Irisan dua subgrup Cₙ berorde d₁ dan d₂ adalah subgrup tunggal berorde gcd(d₁, d₂).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan orde dan generator dari irisan dua subgrup berorde d₁ dan d₂ dalam grup siklik berhingga Cₙ.</p>

<h4>Poin bahasan</h4>
<p>Dalam grup siklik berorde n, inklusi subgrup sejalan dengan keterbagian orde subgrup: subgrup berorde k termuat dalam subgrup berorde d₁ jika dan hanya jika k membagi d₁. Oleh sebab itu, subgrup terbesar yang termuat sekaligus dalam subgrup berorde d₁ dan d₂ berorde tepat gcd(d₁, d₂).</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika H, K ≤ Cₙ dengan |H| = d₁ dan |K| = d₂, maka |H ∩ K| = gcd(d₁, d₂) dan H ∩ K = ⟨aⁿ/gcd(d₁,d₂)⟩.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan orde masing-masing subgrup H dan K, hitung g = gcd(|H|, |K|), lalu ambil subgrup tunggal berorde g di Cₙ yaitu ⟨aⁿ/ᵍ⟩.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada C₂₄ = ⟨a⟩, tentukan irisan subgrup H berorde 8 dan K berorde 12. Langkah 1: Subgrup H = ⟨a²⁴/⁸⟩ = ⟨a³⟩ dan K = ⟨a²⁴/¹²⟩ = ⟨a²⟩; hitung g = gcd(8, 12) = 4. Langkah 2: Subgrup berorde 4 di C₂₄ adalah ⟨a²⁴/⁴⟩ = ⟨a⁶⟩ = {e, a⁶, a¹², a¹⁸}. Hasil akhir: H ∩ K = ⟨a⁶⟩ yang berorde 4. Verifikasi: a⁶ = (a³)² ∈ H dan a⁶ = (a²)³ ∈ K, sedangkan unsur berorde 8 di H (seperti a³) tidak berada di K karena K hanya berisi pangkat genap a. Latihan: Pada C₃₆ = ⟨a⟩, tentukan orde dan generator dari irisan subgrup berorde 12 dan subgrup berorde 18.</p>

<h4>Batas Cakupan</h4>
<p>Perhitungan memanfaatkan ketunggalan subgrup di Cₙ (Bab 5E) dan tidak membahas irisan pada grup non-siklik.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini menutup Bab 6 dengan menggabungkan teori orde subgrup Cₙ dan konsep irisan subgrup dari Buku 12. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

</details>

<details>
<summary><h2>Bab 7: Produk koordinat dan uji siklik</h2></summary>

<p><strong>Catatan:</strong> Produk langsung Cₘ × Cₙ bersifat siklik jika dan hanya jika m dan n saling koprima.</p>

<details>
<summary><h3>A. Orde pasangan finite</h3></summary>

<p><strong>Catatan:</strong> Orde pasangan terurut (x, y) dalam produk langsung sama dengan kelipatan persekutuan terkecil orde komponennya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung orde unsur (x, y) ∈ G × H sebagai lcm(ord(x), ord(y)).</p>

<h4>Poin bahasan</h4>
<p>Dalam produk langsung dua grup, operasi dilakukan komponen demi komponen secara independen, dengan identitas berupa pasangan (e_G, e_H). Agar pangkat (x, y)ᵏ = (xᵏ, yᵏ) sama dengan identitas di kedua koordinat sekaligus, k harus merupakan kelipatan ord(x) sekaligus kelipatan ord(y).</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk unsur berorde hingga x ∈ G dan y ∈ H dalam grup produk G × H, berlaku ord(x, y) = lcm(ord(x), ord(y)).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung ord(x) di G dan ord(y) di H secara terpisah, lalu hitung kelipatan persekutuan terkecilnya menggunakan lcm(r, s) = (r·s) / gcd(r, s).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₄ × C₆ dengan C₄ = ⟨a⟩ dan C₆ = ⟨b⟩, hitung orde pasangan (a, b). Langkah 1: Di masing-masing komponen, ord(a) = 4 dan ord(b) = 6. Langkah 2: Hitung lcm(4, 6) = (4·6) / gcd(4, 6) = 24 / 2 = 12. Hasil akhir: ord(a, b) = 12, yang lebih kecil dari |C₄ × C₆| = 24. Verifikasi: (a, b)¹² = (a¹², b¹²) = ((a⁴)³, (b⁶)²) = (e, e), sedangkan pada pangkat 4 koordinat kedua b⁴ ≠ e dan pada pangkat 6 koordinat pertama a⁶ = a² ≠ e. Latihan: Dalam C₆ × C₉ = ⟨a⟩ × ⟨b⟩, hitung orde dari (a², b³) dan (a, b).</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan dibatasi pada produk langsung dua grup berhingga dan tidak membahas sifat universal produk kategoris.</p>

<h4>Keterkaitan</h4>
<p>Rumus lcm ini merupakan alat utama bagi uji ke-siklikan produk langsung pada subbab B dan C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 8; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1.</p>

</details>

<details>
<summary><h3>B. Produk coprime</h3></summary>

<p><strong>Catatan:</strong> Jika m dan n saling koprima, pasangan dua generator menghasilkan unsur berorde mn sehingga Cₘ × Cₙ siklik.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa Cₘ × Cₙ siklik apabila gcd(m, n) = 1 dengan menunjukkan generatornya.</p>

<h4>Poin bahasan</h4>
<p>Ketika gcd(m, n) = 1, kelipatan persekutuan terkecil dari m dan n tepat sama dengan hasil kalinya mn. Oleh karena itu, pasangan (a, b) yang masing-masing merupakan generator Cₘ dan Cₙ akan memiliki orde mn yang sama persis dengan kardinalitas Cₘ × Cₙ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema: Jika gcd(m, n) = 1, maka Cₘ × Cₙ = ⟨(a, b)⟩ adalah grup siklik berorde mn, dengan a generator Cₘ dan b generator Cₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah gcd(m, n) = 1. Jika ya, ambil generator masing-masing komponen untuk langsung membentuk generator (a, b) bagi seluruh grup produk.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Buktikan bahwa C₃ × C₄ = ⟨a⟩ × ⟨b⟩ adalah grup siklik dan tentukan satu generatornya. Langkah 1: Karena gcd(3, 4) = 1, pasangannya (a, b) memiliki orde lcm(3, 4) = 3·4 = 12. Langkah 2: Karena |C₃ × C₄| = 3·4 = 12, maka |⟨(a, b)⟩| = 12 = |C₃ × C₄|. Hasil akhir: C₃ × C₄ siklik dengan salah satu generatornya (a, b). Verifikasi: Pangkat-pangkat (a, b) menghasilkan 12 pasangan berbeda karena pada k = 1, 2, …, 11 tidak mungkin k habis dibagi 3 dan 4 sekaligus. Latihan: Tunjukkan bahwa ℤ₄ × ℤ₅ siklik dan sebutkan dua generatornya.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian cukup menggunakan orde unsur tanpa membahas Teorema Sisa Tiongkok dalam konteks gelanggang.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini membuktikan arah kecukupan dari kriteria siklik grup produk, yang diuji batas kegagalannya pada subbab C. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 8; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>C. Produk tidak coprime</h3></summary>

<p><strong>Catatan:</strong> Jika gcd(m, n) &gt; 1, tidak ada satu pun pasangan di Cₘ × Cₙ yang berorde mn.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa Cₘ × Cₙ bukan grup siklik apabila gcd(m, n) &gt; 1 dengan menghitung batas atas orde semua unsurnya.</p>

<h4>Poin bahasan</h4>
<p>Jika m dan n memiliki pembagi bersama d &gt; 1, maka L = lcm(m, n) = mn/d bernilai lebih kecil dari mn. Karena orde setiap unsur x ∈ Cₘ membagi m dan orde y ∈ Cₙ membagi n, maka (x, y)ᴸ = (xᴸ, yᴸ) = (e, e) untuk setiap pasangan, sehingga mustahil ada unsur berorde mn.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika d = gcd(m, n) &gt; 1, maka untuk setiap (x, y) ∈ Cₘ × Cₙ berlaku ord(x, y) ≤ mn/d &lt; mn, sehingga Cₘ × Cₙ tidak siklik.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung L = lcm(m, n). Jika L &lt; mn, tunjukkan bahwa (x, y)ᴸ = (e, e) bagi semua pasangan (x, y), yang meniadakan generator.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Buktikan bahwa C₄ × C₂ tidak siklik. Langkah 1: Hitung d = gcd(4, 2) = 2 &gt; 1, sehingga L = lcm(4, 2) = 4 &lt; |C₄ × C₂| = 8. Langkah 2: Untuk sebarang (x, y) ∈ C₄ × C₂, karena ord(x) | 4 dan ord(y) | 2 | 4, maka (x, y)⁴ = (x⁴, y⁴) = (e, e), sehingga ord(x, y) ≤ 4 &lt; 8. Hasil akhir: C₄ × C₂ tidak memiliki unsur berorde 8 sehingga bukan grup siklik. Verifikasi: Orde maksimum unsur di C₄ × C₂ adalah 4, yang dicapai oleh (a, e) dan (a, b). Latihan: Buktikan bahwa ℤ₆ × ℤ₁₀ bukan grup siklik dengan menentukan pangkat terkecil L yang memusnahkan seluruh unsurnya.</p>

<h4>Batas Cakupan</h4>
<p>Kriteria ini berlaku untuk produk dua grup siklik berhingga; generalisasi ke banyak faktor membutuhkan uji koprima berpasangan di Buku 16.</p>

<h4>Keterkaitan</h4>
<p>Subbab ini melengkapi subbab B sehingga memberi syarat perlu dan cukup Cₘ × Cₙ siklik iff gcd(m, n) = 1. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 8; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1.</p>

</details>

<details>
<summary><h3>D. Koordinat dengan identitas</h3></summary>

<p><strong>Catatan:</strong> Jika satu koordinat adalah identitas, orde pasangan hanya ditentukan oleh koordinat yang lain.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung orde pasangan berbentuk (g, e) atau (e, h) dan mengenali subgrup salinan Cₘ × {e} serta {e} × Cₙ.</p>

<h4>Poin bahasan</h4>
<p>Karena identitas memiliki orde 1 dan lcm(r, 1) = r, meletakkan identitas pada salah satu koordinat membuat koordinat tersebut tidak menambah periode. Akibatnya, himpunan pasangan dengan satu koordinat tetap pada identitas membentuk subgrup yang mempertahankan orde penuh dari komponen aktifnya.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dalam G × H, berlaku ord(g, e_H) = ord(g) dan ord(e_G, h) = ord(h).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Abaikan koordinat identitas (orde 1) saat menghitung lcm, lalu hitung orde unsur pada koordinat yang tidak tetap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Dalam C₆ × C₄ = ⟨a⟩ × ⟨b⟩, tentukan orde pasangan (a, e) dan (e, b²). Langkah 1: Untuk (a, e), ord(a) = 6 dan ord(e) = 1, sehingga ord(a, e) = lcm(6, 1) = 6. Langkah 2: Untuk (e, b²), ord(e) = 1 dan ord(b²) = 4 / gcd(4, 2) = 2, sehingga ord(e, b²) = lcm(1, 2) = 2. Hasil akhir: ord(a, e) = 6 dan ord(e, b²) = 2. Verifikasi: (a, e)⁶ = (a⁶, e⁶) = (e, e) dan tidak ada eksponen 1..5 yang membuat aᵏ = e. Latihan: Dalam ℤ₈ × ℤ₁₂, tentukan orde pasangan (2, 0) dan (0, 3).</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada perhitungan orde dan tidak membahas isomorfisma formal ke faktor langsung yang dipelajari pada Buku 14.</p>

<h4>Keterkaitan</h4>
<p>Pengamatan koordinat identitas ini membantu membedakan subgrup komponen dari subgrup diagonal yang lebih kompleks pada subbab E. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 8; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>E. Pencarian generator produk</h3></summary>

<p><strong>Catatan:</strong> Semua pasangan (x, y) dengan x generator Cₘ dan y generator Cₙ menjadi generator Cₘ × Cₙ saat gcd(m, n) = 1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenumerasi dan memverifikasi seluruh generator pada produk siklik kecil seperti ℤ₂ × ℤ₃.</p>

<h4>Poin bahasan</h4>
<p>Ketika gcd(m, n) = 1, pasangan (x, y) berorde lcm(ord(x), ord(y)) = mn jika dan hanya jika ord(x) = m dan ord(y) = n sekaligus. Dengan demikian, banyaknya generator Cₘ × Cₙ tepat sama dengan φ(m)·φ(n), yang juga cocok dengan φ(mn) karena m dan n saling koprima.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk gcd(m, n) = 1, pasangan (x, y) ∈ Cₘ × Cₙ adalah generator jika dan hanya jika x generator Cₘ dan y generator Cₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan semua pasangan Cₘ × Cₙ, hitung orde setiap pasangan dengan lcm, lalu cocokkan hasilnya dengan φ(m)·φ(n).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan seluruh generator grup aditif ℤ₂ × ℤ₃ dengan enumerasi keenam unsurnya. Langkah 1: Keenam unsur dan ordenya adalah: (0, 0) berorde 1; (1, 0) berorde 2; (0, 1) dan (0, 2) masing-masing berorde lcm(1, 3) = 3; (1, 1) dan (1, 2) masing-masing berorde lcm(2, 3) = 6. Langkah 2: Hanya (1, 1) dan (1, 2) yang mencapai orde 6 = |ℤ₂ × ℤ₃|. Hasil akhir: Generator ℤ₂ × ℤ₃ adalah (1, 1) dan (1, 2), sebanyak 2 = φ(2)·φ(3). Verifikasi: Kelipatan (1, 1) berturut-turut adalah (1, 1), (0, 2), (1, 0), (0, 1), (1, 2), (0, 0), mencakup keenam unsur. Latihan: Tentukan seluruh generator grup aditif ℤ₂ × ℤ₅ dengan mendaftarkan semua pasangan yang komponen pertamanya 1 dan komponen keduanya koprima dengan 5.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup bagian pertama buku (Bab 1–7 tentang grup siklik) sebelum memasuki grup permutasi pada Bab 8.</p>

<h4>Keterkaitan</h4>
<p>Enumerasi generator produk ini merangkum konsep fungsi Euler (Bab 4) dan uji koprima (Bab 7B) sebelum beralih ke struktur nonabelian Sₙ. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 8; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 8: Permutasi sebagai bijeksi himpunan finite</h2></summary>

<p><strong>Catatan:</strong> Permutasi adalah fungsi bijektif dari himpunan ke dirinya sendiri, bukan sekadar susunan angka.</p>

<details>
<summary><h3>A. Definisi permutasi</h3></summary>

<p><strong>Catatan:</strong> Suatu pemetaan pada himpunan berhingga merupakan permutasi hanya jika setiap nilai muncul tepat satu kali.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan permutasi sebagai bijeksi pada himpunan berhingga dan menguji apakah suatu daftar citra merupakan permutasi yang sah.</p>

<h4>Poin bahasan</h4>
<p>Pada himpunan berhingga dengan n unsur, fungsi injektif otomatis surjektif dan sebaliknya. Oleh karena itu, menguji apakah aturan f : {1, …, n} → {1, …, n} adalah permutasi cukup dengan memastikan tidak ada dua masukan berbeda yang dipetakan ke keluaran sama dan seluruh keluaran berada dalam himpunan tersebut.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk himpunan berhingga X = {1, 2, …, n}, permutasi adalah bijeksi σ : X → X. Himpunan semua permutasi pada X bersama operasi komposisi fungsi membentuk grup simetri Sₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah setiap elemen domain memiliki tepat satu citra dalam X dan tidak ada elemen kodomain yang terulang atau terlewat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan apakah daftar citra f = (2, 3, 1) dan g = (2, 3, 2) pada X = {1, 2, 3} merupakan permutasi. Langkah 1: Pada f, pemetaannya adalah 1 ↦ 2, 2 ↦ 3, 3 ↦ 1; seluruh himpunan citra {2, 3, 1} = {1, 2, 3} tanpa duplikasi. Langkah 2: Pada g, pemetaannya adalah 1 ↦ 2, 2 ↦ 3, 3 ↦ 2; nilai 2 muncul dua kali (g(1) = g(3)) dan nilai 1 tidak muncul. Hasil akhir: f adalah permutasi di S₃, sedangkan g bukan permutasi. Verifikasi: f memiliki invers f⁻¹ = (3, 1, 2), sedangkan g tidak dapat dibalik karena tidak injektif. Latihan: Tentukan apakah daftar citra (4, 1, 3, 2) dan (4, 2, 3, 2) merupakan permutasi pada {1, 2, 3, 4}.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan konsep fungsi bijektif dari Buku 12 dan dibatasi pada himpunan berhingga X = {1, …, n} tanpa membahas permutasi himpunan tak hingga.</p>

<h4>Keterkaitan</h4>
<p>Definisi bijeksi ini menjadi dasar bagi notasi dua baris pada subbab B dan seluruh operasi komposisi pada Bab 9. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>B. Notasi dua baris sebagai senarai</h3></summary>

<p><strong>Catatan:</strong> Baris atas pada notasi dua baris mencatat masukan, sedangkan baris bawah mencatat citranya secara berpasangan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menerjemahkan aturan pemetaan σ(i) menjadi notasi dua baris serta senarai satu baris (σ(1), σ(2), …, σ(n)).</p>

<h4>Poin bahasan</h4>
<p>Untuk membaca atau menuliskan permutasi secara lengkap tanpa mereduksinya ke siklus terlebih dahulu, notasi dua baris meletakkan elemen domain di baris atas dan bayangannya tepat di bawahnya. Apabila baris atas diurutkan baku 1, 2, …, n, baris bawahnya saja sudah cukup sebagai senarai satu baris.</p>

<h4>Definisi &amp; notasi</h4>
<p>Notasi dua baris untuk σ ∈ Sₙ ditulis sebagai matriks dua baris dengan baris atas (1, 2, …, n) dan baris bawah (σ(1), σ(2), …, σ(n)); urutan kolom dapat ditukar selama pasangan vertikal (i, σ(i)) terjaga.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis angka 1 hingga n pada baris atas, lalu isi setiap posisi di bawah i dengan nilai σ(i). Untuk membaca citra, cari angka masukan di baris atas dan lihat angka tepat di bawahnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Nyatakan pemetaan σ : {1, 2, 3, 4} → {1, 2, 3, 4} dengan 1 ↦ 3, 2 ↦ 4, 3 ↦ 2, 4 ↦ 1 dalam notasi dua baris dan senarai citra. Langkah 1: Pasangkan tiap masukan dengan citranya: di bawah 1 tulis 3, di bawah 2 tulis 4, di bawah 3 tulis 2, dan di bawah 4 tulis 1. Langkah 2: Susun baris atas 1 2 3 4 dan baris bawah 3 4 2 1, sehingga senarai citranya adalah (3, 4, 2, 1). Hasil akhir: Notasi dua barisnya memiliki baris atas (1, 2, 3, 4) dan baris bawah (3, 4, 2, 1). Verifikasi: Himpunan entri baris bawah adalah {3, 4, 2, 1} = {1, 2, 3, 4}, semua tepat satu kali. Latihan: Ubah pemetaan 1 ↦ 2, 2 ↦ 1, 3 ↦ 4, 4 ↦ 3 menjadi notasi dua baris dan senarai citra.</p>

<h4>Batas Cakupan</h4>
<p>Notasi dua baris dan senarai citra digunakan sebagai jembatan sebelum memperkenalkan notasi siklus pada Bab 10; jangan tertukar antara senarai (3, 1, 2) dan siklus (3 1 2).</p>

<h4>Keterkaitan</h4>
<p>Representasi tabel ini dipakai langsung pada Bab 9 subbab A dan C untuk menghitung komposisi dan invers sebelum beralih ke dekomposisi siklus. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>C. Identitas permutasi</h3></summary>

<p><strong>Catatan:</strong> Identitas Sₙ memetakan setiap label ke dirinya sendiri dan menjadi elemen netral komposisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan permutasi identitas ε pada Sₙ dalam notasi dua baris dan menunjukkan perannya saat dikomposisikan dengan permutasi lain.</p>

<h4>Poin bahasan</h4>
<p>Dalam grup simetri Sₙ, operasi grup adalah komposisi fungsi. Unsur identitas yang tidak mengubah hasil komposisi dari kiri maupun kanan adalah pemetaan identitas yang menetapkan setiap elemen {1, …, n} pada posisinya semula.</p>

<h4>Definisi &amp; notasi</h4>
<p>Permutasi identitas ε ∈ Sₙ didefinisikan oleh ε(i) = i untuk semua i ∈ {1, …, n}, sehingga σ ∘ ε = ε ∘ σ = σ bagi setiap σ ∈ Sₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memeriksa apakah suatu permutasi adalah identitas, verifikasi bahwa setiap i pada baris atas memiliki nilai i yang sama pada baris bawah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Pada S₄, tuliskan identitas ε dan uji komposisi ε ∘ σ dengan σ = (2, 4, 1, 3). Langkah 1: Identitas ε memiliki senarai citra (1, 2, 3, 4), yakni 1 ↦ 1, 2 ↦ 2, 3 ↦ 3, 4 ↦ 4. Langkah 2: Hitung (ε ∘ σ)(i) = ε(σ(i)): untuk i = 1 diperoleh ε(2) = 2; untuk i = 2 diperoleh ε(4) = 4; untuk i = 3 diperoleh ε(1) = 1; dan untuk i = 4 diperoleh ε(3) = 3. Hasil akhir: ε ∘ σ = (2, 4, 1, 3) = σ. Verifikasi: Demikian pula (σ ∘ ε)(i) = σ(ε(i)) = σ(i) untuk semua i ∈ {1, 2, 3, 4}. Latihan: Tuliskan identitas S₅ dalam notasi dua baris dan periksa σ ∘ ε untuk σ = (5, 3, 1, 4, 2).</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian aksioma grup Sₙ secara penuh mengikuti sifat komposisi bijeksi tanpa mengulang teori himpunan dasar dari Buku 12.</p>

<h4>Keterkaitan</h4>
<p>Identitas permutasi ini dibutuhkan sebagai patokan penentuan invers pada Bab 9 dan titik awal penghitungan orde pada Bab 12. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>D. Banyak permutasi</h3></summary>

<p><strong>Catatan:</strong> Banyaknya permutasi berbeda pada n label tumbuh secara faktorial sebagai n!, bukan linear.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung kardinalitas |Sₙ| = n! menggunakan kaidah pencacahan pilihan citra bertahap.</p>

<h4>Poin bahasan</h4>
<p>Untuk membangun bijeksi dari {1, …, n} ke dirinya sendiri, kita bebas memilih n nilai untuk citra 1, kemudian tersisa n − 1 nilai untuk citra 2 karena sifat injektif, dan seterusnya hingga tersisa 1 pilihan untuk citra n. Perkalian pilihan ini menghasilkan n! unsur berbeda di Sₙ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Orde grup simetri pada n label adalah |Sₙ| = n! = n · (n − 1) · … · 2 · 1. Untuk n ≥ 3, Sₙ bukan grup abelian.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan jumlah label n yang dipermutasikan, lalu kalikan seluruh bilangan bulat positif dari n turun hingga 1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung |S₃| dan |S₄|, lalu daftarkan keenam unsur S₃ dalam bentuk senarai citra. Langkah 1: Untuk S₃, pilihan citra berjumlah 3 × 2 × 1 = 6; keenam senarainya adalah (1, 2, 3), (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), dan (3, 2, 1). Langkah 2: Untuk S₄, banyaknya unsur adalah 4 × 3 × 2 × 1 = 24. Hasil akhir: |S₃| = 6 dan |S₄| = 24. Verifikasi: Keenam senarai S₃ tersebut berpasangan berbeda dan tidak ada permutasi 3 angka lain yang mungkin dibuat. Latihan: Hitung banyaknya unsur pada S₅ dan S₆, serta bandingkan rasionya.</p>

<h4>Batas Cakupan</h4>
<p>Fokus hanya pada pencacahan total |Sₙ|; pencacahan menurut tipe siklus dibahas secara khusus pada Bab 16.</p>

<h4>Keterkaitan</h4>
<p>Kardinalitas |Sₙ| = n! ini menjadi pembanding utama saat membuktikan bahwa Aₙ berorde n!/2 pada Bab 15 dan memeriksa pembagi orde pada Bab 12E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Permutasi pada subset label</h3></summary>

<p><strong>Catatan:</strong> Setiap permutasi pada himpunan kecil dapat ditanamkan ke himpunan lebih besar dengan membiarkan label tambahan tetap.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menafsirkan notasi siklus yang hanya menyebut sebagian label di dalam Sₙ yang lebih besar dengan memahami bahwa label tak tertulis dipetakan ke dirinya sendiri.</p>

<h4>Poin bahasan</h4>
<p>Dalam penulisan permutasi, elemen yang tetap pada posisinya (titik tetap) lazim tidak ditulis. Konvensi ini memungkinkan siklus yang sama, misalnya (1 2), dibaca sebagai anggota S₃ (dengan 3 tetap) sekaligus anggota S₅ (dengan 3, 4, dan 5 tetap), sehingga konvensi n induk harus selalu dinyatakan jelas.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika k &lt; n, setiap σ ∈ Sₖ dipandang sebagai unsur Sₙ dengan mendefinisikan σ(i) = i untuk semua k &lt; i ≤ n.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi n dari grup induk Sₙ terlebih dahulu, baca aksi siklus pada label yang tertulis, lalu tetapkan semua label lain yang tidak muncul sebagai titik tetap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tafsirkan siklus (1 2) sebagai anggota S₃ dan sebagai anggota S₅ dalam senarai citra. Langkah 1: Di S₃ = {1, 2, 3}, (1 2) menukar 1 dan 2 serta menetapkan 3 ↦ 3, menghasilkan senarai (2, 1, 3). Langkah 2: Di S₅ = {1, 2, 3, 4, 5}, (1 2) menukar 1 dan 2 serta menetapkan 3 ↦ 3, 4 ↦ 4, 5 ↦ 5, menghasilkan senarai (2, 1, 3, 4, 5). Hasil akhir: Siklus (1 2) mewakili (2, 1, 3) di S₃ dan (2, 1, 3, 4, 5) di S₅. Verifikasi: Pada kedua grup, komposisi (1 2)(1 2) menghasilkan identitas masing-masing sehingga ordenya tetap 2. Latihan: Tuliskan senarai citra dari permutasi (2 4) di dalam S₄ dan di dalam S₆.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan sebatas konvensi penyematan label tetap dan tidak membahas homomorfisma penyematan formal dari Buku 14.</p>

<h4>Keterkaitan</h4>
<p>Konvensi titik tetap ini sangat penting agar tidak terjadi salah baca saat mendekomposisi siklus pada Bab 10 dan Bab 11. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

</details>

<details>
<summary><h2>Bab 9: Komposisi dan invers permutasi</h2></summary>

<p><strong>Catatan:</strong> Komposisi permutasi mengikuti konvensi evaluasi fungsi kanan ke kiri dan pada umumnya tidak komutatif.</p>

<details>
<summary><h3>A. Komposisi kanan dahulu</h3></summary>

<p><strong>Catatan:</strong> Konvensi evaluasi kanan dahulu berarti faktor paling kanan bekerja lebih awal pada masukan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung hasil kali dua permutasi σ ∘ τ secara konsisten dengan menerapkan τ terlebih dahulu baru kemudian σ.</p>

<h4>Poin bahasan</h4>
<p>Karena permutasi adalah fungsi, penulisan produk στ mengikuti notasi komposisi fungsi (σ ∘ τ)(x) = σ(τ(x)). Artinya, setiap label x dipetakan oleh permutasi di sebelah kanan lebih dahulu, baru hasilnya dimasukkan ke permutasi di sebelah kiri; membalik konvensi ini di tengah perhitungan akan menghasilkan permutasi yang keliru.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk σ, τ ∈ Sₙ, hasil kali στ didefinisikan oleh (στ)(i) = σ(τ(i)) untuk setiap i ∈ {1, …, n} (konvensi kanan dahulu).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil setiap label i dari 1 hingga n, cari y = τ(i) pada permutasi kanan, lalu cari z = σ(y) pada permutasi kiri untuk mendapatkan (στ)(i) = z.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung produk (1 2)(2 3) di S₃ dengan komposisi kanan dahulu. Langkah 1: Terapkan (2 3) lalu (1 2) pada tiap label: 1 →(2 3) 1 →(1 2) 2; 2 →(2 3) 3 →(1 2) 3; 3 →(2 3) 2 →(1 2) 1. Langkah 2: Catat pasangan (i, hasil): 1 ↦ 2, 2 ↦ 3, 3 ↦ 1, yang membentuk siklus (1 2 3). Hasil akhir: (1 2)(2 3) = (1 2 3). Verifikasi: Senarai citra (1 2)(2 3) adalah (2, 3, 1), sedangkan jika dibalik urutannya menjadi (2 3)(1 2) hasilnya (3, 1, 2) = (1 3 2) ≠ (1 2 3). Latihan: Hitung produk (1 3 2)(1 2) di S₃ menggunakan konvensi kanan dahulu.</p>

<h4>Batas Cakupan</h4>
<p>Buku ini menggunakan konvensi kanan dahulu secara konsisten di seluruh bab. Beberapa buku teks (seperti edisi lama tertentu) memakai kiri dahulu, sehingga pembaca harus selalu menjaga satu konvensi tunggal.</p>

<h4>Keterkaitan</h4>
<p>Aturan evaluasi kanan dahulu ini dipakai langsung pada subbab B untuk membuktikan ketidaksamaan στ ≠ τσ dan pada Bab 11E untuk mengurai siklus bertumpang tindih. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>B. Komposisi tidak komutatif</h3></summary>

<p><strong>Catatan:</strong> Sₙ untuk n ≥ 3 bersifat nonabelian karena terdapat pasangan siklus yang tidak saling komutatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa Sₙ tidak abelian untuk n ≥ 3 dengan menunjukkan bahwa (1 2)(2 3) ≠ (2 3)(1 2).</p>

<h4>Poin bahasan</h4>
<p>Berbeda dengan grup siklik pada Bab 1–7 yang semuanya abelian, grup permutasi pada tiga atau lebih label umumnya gagal komutatif ketika dua permutasi berbagi setidaknya satu label yang digerakkan. Menunjukkan satu pasangan permutasi dengan hasil komposisi berbeda sudah cukup untuk menyimpulkan Sₙ nonabelian.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap n ≥ 3, Sₙ nonabelian karena terdapat σ, τ ∈ Sₙ sehingga στ ≠ τσ (khususnya σ = (1 2) dan τ = (2 3)).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih dua permutasi yang menggerakkan satu label bersama, hitung στ(i) dan τσ(i) dengan aturan kanan dahulu, lalu temukan minimal satu label i yang citranya berbeda.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan στ dan τσ di S₃ dengan σ = (1 2) dan τ = (2 3). Langkah 1: Untuk στ = (1 2)(2 3), lacak label 1: 1 →(2 3) 1 →(1 2) 2, sehingga (στ)(1) = 2. Langkah 2: Untuk τσ = (2 3)(1 2), lacak label 1: 1 →(1 2) 2 →(2 3) 3, sehingga (τσ)(1) = 3. Hasil akhir: στ = (1 2 3) ≠ (1 3 2) = τσ, sehingga S₃ (dan setiap Sₙ dengan n ≥ 3) tidak abelian. Verifikasi: Pada label 2 juga berbeda: (στ)(2) = 3 sedangkan (τσ)(2) = 1. Latihan: Uji apakah α = (1 3) dan β = (2 3 4) di S₄ saling komutatif.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya menunjukkan kegagalan komutativitas untuk n ≥ 3; kondisi kapan dua siklus saling komutatif (yakni saat saling lepas) dibahas pada Bab 11B.</p>

<h4>Keterkaitan</h4>
<p>Hasil ini memisahkan dunia grup permutasi dari grup siklik Bab 1–7 dan mengaitkan kembali dengan contoh matriks nonkomutatif pada Buku 12. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>C. Invers dari daftar citra</h3></summary>

<p><strong>Catatan:</strong> Invers permutasi diperoleh dengan membalik arah panah pasangan masukan dan keluaran.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mencari invers σ⁻¹ dari notasi dua baris atau senarai citra dengan menukar kedua baris lalu mengurutkan kembali baris atas.</p>

<h4>Poin bahasan</h4>
<p>Jika σ memetakan i ke j, maka inversnya σ⁻¹ harus mengembalikan j ke i. Pada notasi dua baris, membalik seluruh pasangan masukan-keluaran berarti menukar posisi baris atas dan baris bawah, lalu menyusun ulang kolom agar baris atas kembali berurutan 1, 2, …, n.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika σ(i) = j, maka σ⁻¹(j) = i. Pada notasi dua baris, σ⁻¹ diperoleh dengan membalik kedua baris dan mengurutkan kolom menurut baris atas baru.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Dari senarai σ, tulis pasangan i ↦ σ(i), balik menjadi σ(i) ↦ i, lalu baca nilai keluaran baru untuk masukan 1, 2, …, n secara berurutan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan invers dari permutasi σ dengan senarai citra (2, 4, 1, 3) di S₄. Langkah 1: Pasangan pada σ adalah 1 ↦ 2, 2 ↦ 4, 3 ↦ 1, 4 ↦ 3; membalik panah memberi 2 ↦ 1, 4 ↦ 2, 1 ↦ 3, 3 ↦ 4. Langkah 2: Urutkan berdasarkan masukan 1, 2, 3, 4: 1 ↦ 3, 2 ↦ 1, 3 ↦ 4, 4 ↦ 2, sehingga senarai σ⁻¹ adalah (3, 1, 4, 2). Hasil akhir: σ⁻¹ = (3, 1, 4, 2). Verifikasi: Hitung (σ ∘ σ⁻¹)(1) = σ(3) = 1, (σ ∘ σ⁻¹)(2) = σ(1) = 2, (σ ∘ σ⁻¹)(3) = σ(4) = 3, dan (σ ∘ σ⁻¹)(4) = σ(2) = 4. Latihan: Tentukan invers dari permutasi dengan senarai citra (3, 5, 1, 4, 2) di S₅.</p>

<h4>Batas Cakupan</h4>
<p>Metode ini berlaku untuk permutasi apa pun yang disajikan dalam bentuk senarai; metode yang lebih cepat untuk bentuk siklus dibahas pada subbab D.</p>

<h4>Keterkaitan</h4>
<p>Pembalikan tabel citra ini memperkuat pemahaman fungsi bijektif dan menyiapkan rumus pembalikan siklus pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>D. Invers sebuah siklus</h3></summary>

<p><strong>Catatan:</strong> Invers sebuah k-siklus diperoleh cukup dengan membalik urutan daftar labelnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menuliskan invers dari suatu k-siklus (a₁ a₂ … aₖ) secara langsung sebagai (aₖ … a₂ a₁) atau (a₁ aₖ … a₂).</p>

<h4>Poin bahasan</h4>
<p>Karena siklus (a₁ a₂ … aₖ) memindahkan setiap label satu langkah maju sepanjang lingkaran dan membawa aₖ kembali ke a₁, maka membatalkan geraknya berarti melangkah satu langkah mundur. Dengan membalik urutan daftar di dalam kurung, setiap panah berbalik arah dengan tepat.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk siklus σ = (a₁ a₂ … aₖ), inversnya adalah σ⁻¹ = (aₖ aₖ₋₁ … a₂ a₁) = (a₁ aₖ aₖ₋₁ … a₂).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis ulang label pertama tetap di depan (atau balik seluruh daftar), lalu tuliskan label-label sisanya dalam urutan terbalik dari belakang ke depan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan invers dari 4-siklus σ = (1 2 3 4) dan 5-siklus τ = (2 5 1 4 3). Langkah 1: Balik urutan σ = (1 2 3 4) menjadi (4 3 2 1), yang dengan rotasi penulisan diawali 1 menjadi (1 4 3 2). Langkah 2: Balik urutan τ = (2 5 1 4 3) menjadi (3 4 1 5 2) atau (2 3 4 1 5). Hasil akhir: σ⁻¹ = (1 4 3 2) dan τ⁻¹ = (2 3 4 1 5). Verifikasi: Untuk σ, komposisi (1 2 3 4)(1 4 3 2) mengirim 1 → 4 → 1, 2 → 1 → 2, 3 → 2 → 3, 4 → 3 → 4, tepat menghasilkan identitas ε. Latihan: Tentukan invers dari siklus (1 5 3 2 6) di S₆ dan verifikasi hasilnya dengan komposisi.</p>

<h4>Batas Cakupan</h4>
<p>Aturan pembalikan langsung ini berlaku untuk satu siklus tunggal; untuk hasil kali beberapa siklus yang tidak saling lepas, wajib menggunakan aturan pembalikan urutan produk pada subbab E.</p>

<h4>Keterkaitan</h4>
<p>Rumus invers siklus ini dipakai pada Bab 11 untuk membalik dekomposisi siklus saling lepas dan pada Bab 17D untuk membuktikan invers memiliki tipe siklus sama. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>E. Invers produk permutasi</h3></summary>

<p><strong>Catatan:</strong> Invers hasil kali permutasi membalik urutan faktornya mengikuti aturan kaus kaki dan sepatu.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung invers hasil kali dua permutasi atau lebih menggunakan identitas (στ)⁻¹ = τ⁻¹σ⁻¹ dan mengeceknya lewat perkalian.</p>

<h4>Poin bahasan</h4>
<p>Karena komposisi permutasi pada umumnya tidak komutatif, mengambil invers dari produk στ tidak sama dengan σ⁻¹τ⁻¹. Mengikuti sifat invers grup dari Buku 12, faktor yang terakhir bekerja (yang di sebelah kiri) harus dibatalkan lebih dahulu oleh inversnya sehingga urutannya berbalik menjadi τ⁻¹σ⁻¹.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk sebarang σ, τ ∈ Sₙ, berlaku (στ)⁻¹ = τ⁻¹σ⁻¹. Secara umum, (σ₁σ₂…σₘ)⁻¹ = σₘ⁻¹…σ₂⁻¹σ₁⁻¹.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Balikkan urutan seluruh faktor dalam produk, ganti setiap faktor dengan inversnya masing-masing, lalu komposisikan hasilnya dari kanan ke kiri.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung invers dari produk π = (1 2 3)(2 4) di S₄ melalui rumus invers produk, lalu nyatakan dalam siklus saling lepas. Langkah 1: Dengan σ = (1 2 3) dan τ = (2 4), diperoleh σ⁻¹ = (1 3 2) dan τ⁻¹ = (2 4), sehingga π⁻¹ = τ⁻¹σ⁻¹ = (2 4)(1 3 2). Langkah 2: Hitung (2 4)(1 3 2) kanan dahulu: 1 ↦ 3 ↦ 3, 3 ↦ 2 ↦ 4, 4 ↦ 4 ↦ 2, 2 ↦ 1 ↦ 1, menghasilkan (1 3 4 2). Hasil akhir: π⁻¹ = (2 4)(1 3 2) = (1 3 4 2). Verifikasi: Awalnya π = (1 2 3)(2 4) = (1 2 4 3), dan invers (1 2 4 3) memang (1 3 4 2); sebaliknya jika urutan tidak dibalik, σ⁻¹τ⁻¹ = (1 3 2)(2 4) menghasilkan 1 ↦ 1 ↦ 3, 3 ↦ 3 ↦ 2, 2 ↦ 4 ↦ 4, 4 ↦ 2 ↦ 1 yaitu (1 3 2 4) ≠ (1 3 4 2). Latihan: Tentukan invers dari (1 4 2)(3 5 1) di S₅ menggunakan aturan pembalikan urutan.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 9 dan menegaskan kembali aturan invers produk dari Buku 12 dalam konteks Sₙ.</p>

<h4>Keterkaitan</h4>
<p>Penggunaan aturan (στ)⁻¹ = τ⁻¹σ⁻¹ sangat krusial saat membalik ekspansi transposisi pada Bab 13 dan menghitung konjugasi pada Bab 17. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

</details>

<details>
<summary><h2>Bab 10: Siklus dari iterasi satu permutasi</h2></summary>

<p><strong>Catatan:</strong> Mengiterasi satu permutasi pada satu titik selalu membentuk lintasan tertutup berupa siklus yang saling mengunci.</p>

<details>
<summary><h3>A. Lintasan mulai satu titik</h3></summary>

<p><strong>Catatan:</strong> Menerapkan permutasi σ berulang kali pada satu titik x pasti kembali ke x membentuk satu siklus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menelusuri orbit berulang x, σ(x), σ²(x), … pada suatu permutasi berhingga untuk mengekstrak siklus yang memuat x.</p>

<h4>Poin bahasan</h4>
<p>Karena himpunan {1, …, n} berhingga, barisan iterasi x, σ(x), σ²(x), … tidak dapat terus menghasilkan angka baru selamanya dan harus berulang. Sifat injektif σ menjamin titik pertama yang diulang pasti titik awalnya sendiri, x, sehingga barisan itu menutup sempurna menjadi satu siklus.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk σ ∈ Sₙ dan x ∈ {1, …, n}, lintasan atau orbit x di bawah σ adalah daftar (x, σ(x), σ²(x), …, σᵏ⁻¹(x)) dengan k positif terkecil sehingga σᵏ(x) = x.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari titik x, hitung y₁ = σ(x), lalu y₂ = σ(y₁), dan lanjutkan sampai hasilnya kembali ke x. Tulis barisan angka tersebut di dalam tanda kurung sebagai satu siklus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diberikan permutasi σ dengan senarai citra (2, 4, 3, 1) di S₄; tentukan siklus yang memuat titik 1. Langkah 1: Mulai dari 1: σ(1) = 2, σ(2) = 4, dan σ(4) = 1. Langkah 2: Karena sudah kembali ke 1, penelusuran berhenti dengan daftar berurut 1, 2, 4. Hasil akhir: Siklus yang memuat 1 adalah (1 2 4). Verifikasi: Nilai σ pada 1, 2, dan 4 berturut-turut 2, 4, 1, cocok dengan posisi ke-1, ke-2, dan ke-4 pada senarai (2, 4, 3, 1). Latihan: Untuk permutasi σ dengan senarai (3, 5, 4, 1, 2) di S₅, tentukan siklus yang memuat titik 1 dan titik 2.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan berfokus pada ekstraksi satu siklus dari iterasi; algoritma untuk memecah seluruh permutasi ke banyak siklus dibahas pada Bab 11A.</p>

<h4>Keterkaitan</h4>
<p>Metode penelusuran lintasan ini menjadi langkah dasar dalam algoritma dekomposisi siklus saling lepas pada Bab 11. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>B. Titik tetap</h3></summary>

<p><strong>Catatan:</strong> Label yang dipetakan ke dirinya sendiri membentuk siklus berpanjang satu dan boleh dihilangkan dari penulisan siklus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali titik tetap σ(x) = x, menuliskannya sebagai 1-siklus (x), dan memahami konvensi penghilangannya.</p>

<h4>Poin bahasan</h4>
<p>Ketika suatu label tidak berubah posisi di bawah aksi permutasi, lintasannya langsung kembali ke dirinya sendiri dalam satu langkah. Siklus berpanjang satu ini bertindak seperti identitas pada label tersebut, sehingga boleh disembunyikan kecuali ketika permutasi identitas penuh perlu ditulis sebagai (1).</p>

<h4>Definisi &amp; notasi</h4>
<p>Titik x adalah titik tetap dari σ jika σ(x) = x, yang bersesuaian dengan 1-siklus (x). Konvensi standar menghilangkan semua 1-siklus dalam penulisan produk siklus nonidentitas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa apakah σ(x) = x; jika ya, jangan sertakan x ke dalam siklus berpanjang ≥ 2 dan ingat bahwa x tetap diam saat membaca notasi ringkas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan semua titik tetap dari permutasi σ = (1 2 3) dalam S₅, dan tuliskan senarai citranya. Langkah 1: Siklus (1 2 3) hanya menggerakkan 1 ↦ 2 ↦ 3 ↦ 1; label 4 dan 5 tidak muncul sehingga masing-masing merupakan 1-siklus (4) dan (5). Langkah 2: Dengan 4 ↦ 4 dan 5 ↦ 5, senarai citra σ pada {1, 2, 3, 4, 5} adalah (2, 3, 1, 4, 5). Hasil akhir: Titik tetap σ di S₅ adalah 4 dan 5. Verifikasi: Tidak ada label pada posisi 4 dan 5 yang bergeser pada senarai (2, 3, 1, 4, 5). Latihan: Tentukan semua titik tetap dari permutasi (2 5 4) di S₆ dan tuliskan senarai citranya.</p>

<h4>Batas Cakupan</h4>
<p>Penghilangan 1-siklus berlaku untuk penulisan ringkas permutasi, tetapi 1-siklus tetap dihitung dalam penulisan tipe siklus (partisi) pada Bab 16.</p>

<h4>Keterkaitan</h4>
<p>Pemahaman titik tetap ini menjaga konsistensi antara penyematan label Bab 8E dan pencatatan partisi lengkap pada Bab 16A. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>C. Rotasi notasi siklus</h3></summary>

<p><strong>Catatan:</strong> Menggeser urutan label secara siklik tidak mengubah permutasi yang diwakili oleh sebuah siklus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengenali bahwa (a₁ a₂ … aₖ) = (a₂ … aₖ a₁) dan memilih bentuk baku dengan label terkecil di depan.</p>

<h4>Poin bahasan</h4>
<p>Sebuah siklus menggambarkan lingkaran panah, bukan baris lurus dengan awal dan akhir tetap. Karena itu, memulai penulisan dari titik mana pun di sepanjang lingkaran akan memetakan setiap label ke penerus yang persis sama, dan konvensi baku biasanya meletakkan label terkecil di posisi paling kiri.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk k-siklus sebarang, (a₁ a₂ … aₖ) = (a₂ a₃ … aₖ a₁) = … = (aₖ a₁ … aₖ₋₁). Terdapat k cara penulisan siklik yang setara untuk satu k-siklus.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji apakah dua k-siklus sama, putar siklus kedua sampai label awalnya cocok dengan label awal siklus pertama, lalu bandingkan urutan seluruh labelnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tuliskan tiga notasi berbeda untuk siklus σ = (2 5 3 4) di S₅, dan tentukan bentuk bakunya. Langkah 1: Geser awal siklus ke kanan: memulai dari 5 memberi (5 3 4 2), dari 3 memberi (3 4 2 5), dan dari 4 memberi (4 2 5 3). Langkah 2: Keempatnya sama-sama memetakan 2 ↦ 5, 5 ↦ 3, 3 ↦ 4, dan 4 ↦ 2; bentuk baku dengan angka terkecil di depan adalah (2 5 3 4). Hasil akhir: (2 5 3 4) = (5 3 4 2) = (3 4 2 5) = (4 2 5 3). Verifikasi: Perhatikan bahwa (2 4 3 5) bukan rotasi dari (2 5 3 4) karena memetakan 2 ↦ 4, bukan 2 ↦ 5. Latihan: Tentukan apakah (4 1 5 2) dan (5 2 4 1) menyatakan siklus yang sama.</p>

<h4>Batas Cakupan</h4>
<p>Rotasi siklik mempertahankan urutan relatif maju; membalik urutan menghasilkan invers siklus (Bab 9D), bukan siklus yang sama kecuali untuk transposisi.</p>

<h4>Keterkaitan</h4>
<p>Konvensi rotasi ini diperlukan pada Bab 11C saat membuktikan keunikan dekomposisi siklus saling lepas hingga urutan faktor dan rotasi tiap siklus. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>D. Panjang siklus</h3></summary>

<p><strong>Catatan:</strong> Panjang sebuah siklus selalu sama dengan orde siklus tersebut sebagai unsur grup Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa suatu k-siklus memiliki orde tepat k dengan melacak perpindahan langkah demi langkah setiap label di dalamnya.</p>

<h4>Poin bahasan</h4>
<p>Jika sebuah siklus memuat k label berbeda, menerapkan siklus tersebut sebanyak r kali menggeser setiap label sejauh r langkah pada lingkaran. Label baru kembali ke posisi awal untuk pertama kalinya tepat setelah k langkah, sehingga panjang siklus sekaligus menentukan orde siklus tunggal itu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sebuah k-siklus σ = (a₁ a₂ … aₖ) memiliki panjang k dan orde ord(σ) = k, yakni k positif terkecil sehingga σᵏ = ε.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung banyaknya label di dalam kurung satu siklus tunggal. Jumlah label tersebut sekaligus merupakan panjang siklus dan orde permutasinya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan panjang dan orde siklus σ = (1 3 5 2 4) di S₅ dengan melacak perpindahan label 1. Langkah 1: Hitung posisi label 1 di bawah pangkat berturut-turut: σ¹(1) = 3, σ²(1) = 5, σ³(1) = 2, σ⁴(1) = 4, dan σ⁵(1) = 1. Langkah 2: Karena untuk 1 ≤ r ≤ 4 berlaku σʳ(1) ≠ 1, maka σʳ ≠ ε; pada r = 5, setiap label di {1, 3, 5, 2, 4} bergeser 5 langkah kembali ke posisinya semula. Hasil akhir: Panjang σ adalah 5 dan ord(σ) = 5. Verifikasi: Misalnya σ⁵(3) = 3 karena 3 → 5 → 2 → 4 → 1 → 3. Latihan: Tentukan panjang dan orde dari siklus (2 6 4 7) di S₇ serta hitung posisi label 2 di bawah pangkat ke-3.</p>

<h4>Batas Cakupan</h4>
<p>Kesamaan panjang = orde hanya berlaku untuk satu siklus tunggal; untuk hasil kali beberapa siklus saling lepas, ordenya adalah lcm dari panjang-panjang siklus (Bab 12A).</p>

<h4>Keterkaitan</h4>
<p>Fakta bahwa ord(k-siklus) = k menjadi batu pijakan langsung bagi rumus orde permutasi umum pada Bab 12. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>E. Siklus berbeda berbagi titik</h3></summary>

<p><strong>Catatan:</strong> Dua lintasan berbeda dari satu permutasi σ tidak pernah berbagi titik, karena σ bijektif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan mengapa dua orbit berbeda dari permutasi yang sama harus saling lepas tanpa irisan.</p>

<h4>Poin bahasan</h4>
<p>Andaikan satu titik x muncul di dalam dua siklus dari dekomposisi σ. Karena penerus x ditentukan secara tunggal oleh σ(x) dan pendahulunya ditentukan secara tunggal oleh σ⁻¹(x), seluruh rangkaian label sebelum dan sesudah x di kedua siklus terpaksa identik.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika x berada dalam orbit O₁ dan orbit O₂ dari permutasi σ yang sama, maka O₁ = O₂. Akibatnya, orbit-orbit dari σ mempartisi {1, …, n} menjadi himpunan saling lepas.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Jika dua siklus yang muncul berasal dari satu permutasi, cek apakah ada label bersama; jika ada, keduanya pasti siklus yang sama. Jika berasal dari produk dua faktor berbeda, komposisikan dahulu sebelum mencari siklus saling lepas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Jelaskan mengapa dalam dekomposisi satu permutasi σ ∈ S₅ tidak mungkin muncul dua siklus berbeda (1 2 3) dan (2 4 5) yang berbagi titik 2. Langkah 1: Jika kedua siklus berasal dari σ yang sama, siklus pertama menyatakan σ(2) = 3 sedangkan siklus kedua menyatakan σ(2) = 4. Langkah 2: Karena σ adalah fungsi, tidak mungkin satu masukan 2 memiliki dua keluaran berbeda 3 ≠ 4; adapun jika ditulis sebagai produk (1 2 3)(2 4 5), itu belum didekomposisi. Hasil akhir: Dua siklus dari partisi satu permutasi tidak pernah berbagi titik; produk (1 2 3)(2 4 5) sebenarnya menyederhana menjadi satu 5-siklus (1 2 4 5 3). Verifikasi: Cek (1 2 3)(2 4 5) kanan dahulu: 1 ↦ 2, 2 ↦ 4, 4 ↦ 5, 5 ↦ 2 ↦ 3, 3 ↦ 1. Latihan: Tunjukkan mengapa (1 3 4) dan (3 5) bukan dekomposisi saling lepas, lalu ubah produknya menjadi siklus saling lepas.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menjelaskan mengapa lintasan σ membentuk partisi sebelum merangkainya menjadi algoritma penuh di Bab 11.</p>

<h4>Keterkaitan</h4>
<p>Sifat saling lepas antar-orbit ini merupakan bukti eksistensi dari Teorema Dekomposisi Siklus Saling Lepas pada Bab 11A. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

</details>

<details>
<summary><h2>Bab 11: Dekomposisi siklus disjoint</h2></summary>

<p><strong>Catatan:</strong> Setiap permutasi pada himpunan berhingga terurai secara tunggal menjadi hasil kali siklus-siklus yang saling lepas.</p>

<details>
<summary><h3>A. Algoritma titik belum terpakai</h3></summary>

<p><strong>Catatan:</strong> Setiap label diproses tepat satu kali dengan selalu memilih angka terkecil yang belum masuk siklus mana pun.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menguraikan sebarang permutasi dari notasi dua baris atau senarai citra menjadi hasil kali siklus saling lepas.</p>

<h4>Poin bahasan</h4>
<p>Untuk mengubah daftar citra menjadi produk siklus saling lepas, kita menelusuri lintasan mulai dari label terkecil (biasanya 1). Setelah satu siklus menutup, kita memilih label terkecil berikutnya yang belum pernah dikunjungi dan mengulang proses sampai seluruh {1, …, n} habis terpartisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema Dekomposisi: Setiap σ ∈ Sₙ (selain identitas) dapat ditulis sebagai hasil kali siklus-siklus yang saling lepas (tidak memiliki label bersama).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari label 1, bentuk siklusnya; pilih label terkecil yang belum dipakai, bentuk siklusnya; ulangi hingga semua n label selesai, lalu buang 1-siklus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uraikan permutasi σ dengan senarai citra (2, 1, 4, 5, 3) di S₅ menjadi hasil kali siklus saling lepas. Langkah 1: Mulai dari 1: σ(1) = 2 dan σ(2) = 1, menghasilkan siklus (1 2). Langkah 2: Label terkecil yang belum terpakai adalah 3: σ(3) = 4, σ(4) = 5, dan σ(5) = 3, menghasilkan siklus (3 4 5). Hasil akhir: σ = (1 2)(3 4 5). Verifikasi: Semua 5 label {1, 2, 3, 4, 5} terpakai tepat sekali dalam dua himpunan saling lepas {1, 2} dan {3, 4, 5}. Latihan: Uraikan permutasi dengan senarai citra (4, 5, 1, 3, 2, 6) di S₆ menjadi produk siklus saling lepas.</p>

<h4>Batas Cakupan</h4>
<p>Algoritma ini menghasilkan faktorisasi siklus saling lepas, bukan faktorisasi transposisi yang dibahas pada Bab 13.</p>

<h4>Keterkaitan</h4>
<p>Dekomposisi ini menjadi bentuk standar penyajian permutasi untuk menghitung orde (Bab 12), tanda (Bab 14), dan tipe siklus (Bab 16). Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>B. Siklus disjoint commute</h3></summary>

<p><strong>Catatan:</strong> Dua siklus yang himpunan labelnya saling lepas selalu saling komutatif saat dikomposisikan.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dan memanfaatkan fakta bahwa siklus saling lepas α dan β memenuhi αβ = βα.</p>

<h4>Poin bahasan</h4>
<p>Apabila dua siklus α dan β menggerakkan himpunan label yang sama sekali terpisah, maka setiap label yang digerakkan oleh α dibiarkan tetap oleh β, dan sebaliknya. Karena aksi masing-masing siklus tidak saling mengganggu domain kerja siklus lainnya, urutan penulisan kedua faktor dapat dipertukarkan secara bebas.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema: Jika α, β ∈ Sₙ adalah siklus-siklus yang saling lepas (himpunan labelnya beririsan kosong), maka αβ = βα.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Ambil sebarang label i ∈ {1, …, n}. Bagi menjadi tiga kasus: i hanya di α, i hanya di β, atau i tidak di keduanya; tunjukkan (αβ)(i) = (βα)(i) pada ketiga kasus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan bahwa α = (1 2) dan β = (3 4 5) di S₅ saling komutatif. Langkah 1: Untuk i ∈ {1, 2}, β(i) = i dan β(α(i)) = α(i) karena α(i) ∈ {1, 2}; jadi (αβ)(i) = α(i) = (βα)(i). Langkah 2: Untuk i ∈ {3, 4, 5}, α(i) = i dan α(β(i)) = β(i) karena β(i) ∈ {3, 4, 5}; jadi (αβ)(i) = β(i) = (βα)(i). Hasil akhir: (1 2)(3 4 5) = (3 4 5)(1 2). Verifikasi: Kedua produk sama-sama memetakan 1 ↦ 2, 2 ↦ 1, 3 ↦ 4, 4 ↦ 5, 5 ↦ 3. Latihan: Periksa apakah (1 4) dan (2 5 3) saling komutatif, lalu jelaskan mengapa (1 4) dan (1 2) tidak komutatif.</p>

<h4>Batas Cakupan</h4>
<p>Sifat komutatif hanya berlaku untuk siklus yang benar-benar saling lepas; siklus yang berbagi satu titik saja umumnya tidak komutatif.</p>

<h4>Keterkaitan</h4>
<p>Sifat komutatif siklus saling lepas ini menjadi kunci pembuktian rumus pangkat dan orde permutasi pada Bab 12 serta keunikan pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>C. Keunikan dekomposisi</h3></summary>

<p><strong>Catatan:</strong> Faktorisasi ke siklus saling lepas bersifat tunggal hingga urutan penulisan faktor dan rotasi siklik tiap siklus.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan dalam arti apa dekomposisi siklus saling lepas itu unik dan mengenali dua ekspresi yang mewakili permutasi sama.</p>

<h4>Poin bahasan</h4>
<p>Karena siklus saling lepas saling komutatif, kita bebas menukar urutan faktornya, dan setiap siklus bebas diputar posisi awalnya (Bab 10C). Namun, himpunan orbit dan pemetaan penerus di setiap orbit ditentukan secara mutlak oleh permutasi asalnya, sehingga tidak ada partisi siklus saling lepas lain yang berbeda.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dekomposisi siklus saling lepas suatu σ ∈ Sₙ unik hingga urutan faktor-faktornya dan rotasi siklik masing-masing siklus.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membandingkan dua dekomposisi saling lepas, putar setiap siklus ke label terkecilnya dan urutkan siklus-siklusnya berdasarkan label terkecil tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan dua ekspresi σ₁ = (3 5)(1 4 2) dan σ₂ = (4 2 1)(5 3) di S₅. Langkah 1: Putar siklus pertama dan kedua pada σ₁ sehingga berawal dari label terkecil masing-masing, lalu urutkan: (1 4 2)(3 5). Langkah 2: Pada σ₂, putar (4 2 1) menjadi (1 4 2) dan (5 3) menjadi (3 5), lalu tukar urutan karena saling lepas: (1 4 2)(3 5). Hasil akhir: σ₁ dan σ₂ adalah dekomposisi yang sama untuk permutasi (4, 1, 5, 2, 3). Verifikasi: Keduanya menghasilkan senarai citra yang persis sama pada semua lima label. Latihan: Tentukan apakah (2 6)(3 1 5) dan (5 3 1)(6 2) mewakili permutasi yang sama di S₆.</p>

<h4>Batas Cakupan</h4>
<p>Keunikan ini khusus untuk dekomposisi siklus saling lepas; ekspansi menjadi transposisi (Bab 13) sama sekali tidak unik.</p>

<h4>Keterkaitan</h4>
<p>Keunikan ini membenarkan pendefinisian tipe siklus sebagai invarian sejati permutasi pada Bab 16 dan Bab 17. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>D. Rekonstruksi dari siklus</h3></summary>

<p><strong>Catatan:</strong> Mengubah notasi siklus kembali ke senarai citra memastikan setiap label termasuk titik tetap terbaca utuh.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu merekonstruksi notasi dua baris dan senarai citra dari hasil kali siklus saling lepas di Sₙ.</p>

<h4>Poin bahasan</h4>
<p>Ketika membaca siklus saling lepas, setiap label di dalam kurung dipetakan ke label tepat di sebelah kanannya (dan label terakhir kembali ke label pertama). Semua label dari 1 hingga n yang tidak tercantum di siklus mana pun dipetakan ke dirinya sendiri.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk produk siklus saling lepas σ ∈ Sₙ, nilai σ(i) dibaca langsung sebagai penerus kanan i dalam siklus yang memuat i, atau i sendiri jika i tidak tercantum.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Siapkan senarai kosong berpanjang n untuk posisi 1 sampai n. Isi tiap posisi berdasarkan penerus dalam siklus, lalu isi posisi yang masih kosong dengan angkanya sendiri.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Rekonstruksi senarai citra dari σ = (1 4)(2 3 5) dalam grup simetri S₆. Langkah 1: Baca siklus (1 4): σ(1) = 4 dan σ(4) = 1; baca siklus (2 3 5): σ(2) = 3, σ(3) = 5, dan σ(5) = 2. Langkah 2: Label 6 tidak tertulis di siklus mana pun di S₆, sehingga σ(6) = 6. Hasil akhir: Senarai citra σ adalah (4, 3, 5, 1, 2, 6). Verifikasi: Memeriksa balik (4, 3, 5, 1, 2, 6) dengan algoritma subbab A menghasilkan 1 ↦ 4 ↦ 1, 2 ↦ 3 ↦ 5 ↦ 2, dan 6 tetap. Latihan: Rekonstruksi notasi dua baris dari permutasi (2 6 3)(4 5) di S₆.</p>

<h4>Batas Cakupan</h4>
<p>Prosedur ini mengasumsikan siklus-siklus sudah saling lepas; jika belum saling lepas, harus dikomposisikan terlebih dahulu sesuai subbab E.</p>

<h4>Keterkaitan</h4>
<p>Kemampuan bolak-balik antara siklus dan senarai citra dipakai pada Bab 14A untuk menghitung inversi dan pada Bab 19E untuk menguji jawaban. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Komposisi siklus bertumpang tindih</h3></summary>

<p><strong>Catatan:</strong> Produk siklus yang masih berbagi label harus dikomposisikan kanan dahulu sebelum diurai menjadi siklus saling lepas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyederhanakan komposisi siklus yang bertumpang tindih menjadi produk siklus saling lepas.</p>

<h4>Poin bahasan</h4>
<p>Sering kali suatu permutasi diberikan sebagai hasil kali siklus yang berbagi angka, seperti hasil penyusunan transposisi atau perkalian dua permutasi. Rumus orde (Bab 12) dan tipe siklus (Bab 16) tidak boleh diterapkan sebelum produk tersebut disederhanakan menjadi siklus saling lepas melalui pelacakan berantai kanan dahulu.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk menyederhanakan produk siklus α₁α₂…αₘ yang bertumpang tindih, lacak citra tiap label x secara berantai dari αₘ menuju α₁.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih label terkecil belum terpakai, jalankan melalui semua faktor dari paling kanan ke paling kiri untuk menemukan citra akhirnya, ulangi pada citra tersebut hingga kembali ke label awal, lalu lanjutkan ke label terkecil berikutnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Sederhanakan produk σ = (1 2 3)(2 3 4) di S₄ ke dalam siklus saling lepas dengan aturan kanan dahulu. Langkah 1: Mulai dari 1: 1 →(2 3 4) 1 →(1 2 3) 2; lanjutkan dari 2: 2 →(2 3 4) 3 →(1 2 3) 1, jadi siklus pertama (1 2). Langkah 2: Label terkecil berikutnya adalah 3: 3 →(2 3 4) 4 →(1 2 3) 4, dan dari 4: 4 →(2 3 4) 2 →(1 2 3) 3, membentuk siklus (3 4). Hasil akhir: (1 2 3)(2 3 4) = (1 2)(3 4). Verifikasi: Orde sebenarnya adalah lcm(2, 2) = 2 (bukan lcm(3, 3) = 3!), dan σ² = ε. Latihan: Uraikan produk (1 3 5)(2 4 3)(1 2) di S₅ menjadi siklus saling lepas.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 11 dengan menegaskan bahaya membaca panjang siklus sebelum produk siklus benar-benar saling lepas.</p>

<h4>Keterkaitan</h4>
<p>Prosedur pelacakan kanan dahulu ini dipakai terus-menerus pada Bab 12 hingga Bab 19 sebelum menghitung orde, tanda, dan konjugasi. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

</details>

<details>
<summary><h2>Bab 12: Orde dan pangkat permutasi</h2></summary>

<p><strong>Catatan:</strong> Orde permutasi adalah kelipatan persekutuan terkecil panjang siklus-siklusnya setelah ditulis saling lepas.</p>

<details>
<summary><h3>A. Rumus KPK panjang siklus</h3></summary>

<p><strong>Catatan:</strong> Orde produk siklus saling lepas sama dengan lcm panjang setiap siklusnya, bukan hasil kali maupun jumlahnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan dan menghitung orde permutasi dalam Sₙ menggunakan kelipatan persekutuan terkecil dari panjang siklus-siklus saling lepasnya.</p>

<h4>Poin bahasan</h4>
<p>Karena siklus saling lepas α₁, …, αᵣ saling komutatif, pangkat ke-m dari produknya adalah α₁ᵐ … αᵣᵐ. Produk siklus saling lepas sama dengan identitas jika dan hanya jika setiap faktornya masing-masing sama dengan identitas, yakni ketika m merupakan kelipatan panjang tiap siklus sekaligus.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika σ = α₁α₂…αᵣ adalah dekomposisi siklus saling lepas dengan panjang masing-masing k₁, …, kᵣ, maka ord(σ) = lcm(k₁, k₂, …, kᵣ).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan siklus sudah saling lepas (bila belum, sederhanakan dahulu dengan Bab 11E), catat panjang tiap siklus, lalu hitung kelipatan persekutuan terkecilnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan orde permutasi σ = (1 2 3)(4 5 6 7) dan τ = (1 2 3 4)(5 6) di S₇. Langkah 1: Untuk σ, panjang siklus saling lepasnya 3 dan 4, sehingga ord(σ) = lcm(3, 4) = 12. Langkah 2: Untuk τ, panjang siklus saling lepasnya 4 dan 2, sehingga ord(τ) = lcm(4, 2) = 4 (bukan 4·2 = 8). Hasil akhir: ord(σ) = 12 dan ord(τ) = 4. Verifikasi: τ⁴ = (1 2 3 4)⁴(5 6)⁴ = ε·ε = ε, sedangkan τ² = (1 3)(2 4) ≠ ε. Latihan: Tentukan orde dari (1 5 2 8)(3 7 4 6 9 10) dan (1 2)(3 4 5)(6 7 8 9) di S₁₀.</p>

<h4>Batas Cakupan</h4>
<p>Rumus lcm ini hanya sah apabila siklus-siklus penyusunnya benar-benar saling lepas; penerapan pada siklus bertumpang tindih menghasilkan jawaban salah.</p>

<h4>Keterkaitan</h4>
<p>Rumus orde permutasi ini menjadi alat dasar pada subbab D, E, Bab 18, dan Bab 19 untuk mengklasifikasi unsur Sₙ. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>B. Pangkat satu siklus</h3></summary>

<p><strong>Catatan:</strong> Memangkatkan k-siklus sebanyak m kali melompat m posisi setiap langkah dan dapat memecah siklus menjadi lebih pendek.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung hasil eksplisit σᵐ untuk sebuah k-siklus σ dengan melacak lompatan indeks sejauh m langkah.</p>

<h4>Poin bahasan</h4>
<p>Jika σ = (a₁ a₂ … aₖ), maka σᵐ memetakan setiap label aᵢ ke label yang berjarak m langkah di sebelah kanannya secara siklik (indeks diambil modulo k). Bila m dan k saling koprima, σᵐ tetap berupa satu k-siklus; bila gcd(k, m) &gt; 1, siklus tersebut terpecah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk k-siklus σ = (a₁ a₂ … aₖ), berlaku σᵐ(aᵢ) = a_((i + m − 1) mod k + 1). Orde hasilnya adalah k / gcd(k, m).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Mulai dari a₁, catat elemen yang berjarak m posisi ke kanan (melingkar kembali ke awal bila melewati aₖ) hingga kembali ke a₁; jika masih ada label belum terpakai, mulai siklus baru.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung pangkat kuadrat σ² dan pangkat kelima σ⁵ dari 6-siklus σ = (1 2 3 4 5 6). Langkah 1: Untuk σ², lompat 2 langkah: 1 ↦ 3 ↦ 5 ↦ 1 memberi (1 3 5), dan label sisa 2 ↦ 4 ↦ 6 ↦ 2 memberi (2 4 6). Langkah 2: Untuk σ⁵, lompat 5 langkah (sama dengan mundur 1 langkah): 1 ↦ 6 ↦ 5 ↦ 4 ↦ 3 ↦ 2 ↦ 1 memberi (1 6 5 4 3 2). Hasil akhir: σ² = (1 3 5)(2 4 6) dan σ⁵ = (1 6 5 4 3 2) = σ⁻¹. Verifikasi: Panjang tiap siklus di σ² adalah 3 = 6 / gcd(6, 2), sedangkan σ⁵ tetap 6-siklus karena gcd(6, 5) = 1. Latihan: Hitung σ² dan σ⁴ untuk 8-siklus σ = (1 2 3 4 5 6 7 8).</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan fokus pada pangkat satu siklus tunggal; kombinasi beberapa siklus dibahas pada subbab D.</p>

<h4>Keterkaitan</h4>
<p>Aturan lompatan m langkah ini menjelaskan secara konkret mekanisme pemecahan siklus pada subbab C dan perhitungan pangkat produk pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>C. Banyak siklus setelah dipangkatkan</h3></summary>

<p><strong>Catatan:</strong> Pangkat ke-m dari k-siklus terpecah tepat menjadi gcd(k, m) buah siklus yang masing-masing berpanjang k / gcd(k, m).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memprediksi banyaknya siklus dan panjang masing-masing siklus dari σᵐ untuk sebuah k-siklus σ menggunakan d = gcd(k, m).</p>

<h4>Poin bahasan</h4>
<p>Setiap siklus pecahan dari σᵐ memiliki panjang tepat sama dengan ord(σᵐ) = k / gcd(k, m) karena sifat siklik dari ⟨σ⟩. Karena semua k label pada siklus awal terbagi rata ke dalam siklus-siklus sama panjang yang saling lepas, jumlah siklus yang terbentuk pasti d = k / (k/d) = gcd(k, m).</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika σ adalah k-siklus dan d = gcd(k, m), maka σᵐ merupakan hasil kali dari tepat d buah siklus saling lepas yang masing-masing berpanjang k/d.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung d = gcd(k, m), lalu bagi k dengan d untuk mengetahui panjang setiap siklus pecahan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Analisis struktur siklus dari σ³ dan σ⁴ untuk 6-siklus σ = (1 2 3 4 5 6). Langkah 1: Untuk σ³, d = gcd(6, 3) = 3, sehingga terbentuk 3 siklus masing-masing berpanjang 6/3 = 2, yakni (1 4)(2 5)(3 6). Langkah 2: Untuk σ⁴, d = gcd(6, 4) = 2, sehingga terbentuk 2 siklus masing-masing berpanjang 6/2 = 3, yakni (1 5 3)(2 6 4). Hasil akhir: σ³ adalah produk tiga transposisi (panjang 2), dan σ⁴ adalah produk dua 3-siklus. Verifikasi: Jumlah label terpakai pada σ³ adalah 3·2 = 6 dan pada σ⁴ adalah 2·3 = 6. Latihan: Tentukan banyaknya siklus dan panjang masing-masing siklus untuk α⁴ dan α⁶ apabila α adalah 12-siklus.</p>

<h4>Batas Cakupan</h4>
<p>Rumus pemecahan ini memadukan rumus orde pangkat grup siklik (Bab 3B) dengan struktur siklus dan tidak berlaku langsung bila σ bukan siklus tunggal.</p>

<h4>Keterkaitan</h4>
<p>Hasil ini menjembatani teori grup siklik (Bab 3) dengan pangkat permutasi umum pada subbab D dan Bab 19D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>D. Pangkat produk disjoint</h3></summary>

<p><strong>Catatan:</strong> Memangkatkan produk siklus saling lepas cukup dilakukan dengan memangkatkan masing-masing faktornya secara terpisah.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung σᵐ dan ord(σᵐ) untuk σ berbentuk produk siklus saling lepas.</p>

<h4>Poin bahasan</h4>
<p>Karena siklus saling lepas saling komutatif, hukum eksponen (αβ)ᵐ = αᵐβᵐ berlaku penuh. Tiap faktor αᵢᵐ hanya menggerakkan himpunan labelnya sendiri, sehingga pemangkatan tiap siklus terpisah otomatis tetap menghasilkan himpunan siklus yang saling lepas, lalu ordenya dihitung lewat rumus gcd atau lcm.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika σ = α₁α₂…αᵣ saling lepas, maka σᵐ = α₁ᵐα₂ᵐ…αᵣᵐ, dan ord(σᵐ) = ord(σ) / gcd(ord(σ), m).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pangkatkan masing-masing siklus αᵢ secara terpisah (atau buang siklus yang panjangnya membagi m karena menjadi identitas), lalu hitung lcm panjang siklus yang tersisa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diberikan σ = (1 2 3)(4 5 6 7) di S₇; hitung σ² dan ord(σ²). Langkah 1: Pangkatkan tiap faktor: (1 2 3)² = (1 3 2) dan (4 5 6 7)² = (4 6)(5 7), sehingga σ² = (1 3 2)(4 6)(5 7). Langkah 2: Hitung ordenya dari panjang siklus tersisa: lcm(3, 2, 2) = 6, yang cocok dengan ord(σ) / gcd(ord(σ), 2) = 12 / gcd(12, 2) = 6. Hasil akhir: σ² = (1 3 2)(4 6)(5 7) dengan ord(σ²) = 6. Verifikasi: σ⁶ = ((1 2 3)³)²·(4 5 6 7)⁶ = ε·(4 6)(5 7) ≠ ε, sedangkan (σ²)⁶ = σ¹² = ε. Latihan: Untuk τ = (1 2 3 4)(5 6 7 8 9), hitung τ⁴ dan ord(τ⁴).</p>

<h4>Batas Cakupan</h4>
<p>Sifat distributif pangkat (αβ)ᵐ = αᵐβᵐ di sini hanya sah karena α dan β saling lepas (komutatif); gagal bila bertumpang tindih.</p>

<h4>Keterkaitan</h4>
<p>Teknik ini dipakai langsung pada sertifikat permutasi Bab 18E dan pemecahan masalah terpadu Bab 19. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Orde mungkin dan mustahil</h3></summary>

<p><strong>Catatan:</strong> Tidak semua pembagi |Sₙ| = n! muncul sebagai orde unsur di dalam Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan daftar semua orde unsur yang mungkin dalam Sₙ dengan memeriksa partisi bilangan n sebagai jumlah panjang siklus.</p>

<h4>Poin bahasan</h4>
<p>Meskipun Teorema Lagrange menyatakan orde unsur wajib membagi n!, konversnya tidak berlaku bagi grup nonabelian Sₙ. Suatu bilangan m dapat menjadi orde unsur di Sₙ hanya jika terdapat dekomposisi siklus saling lepas dengan jumlah panjang siklus ≤ n yang kelipatan persekutuan terkecilnya tepat m.</p>

<h4>Definisi &amp; notasi</h4>
<p>Bilangan m muncul sebagai ord(σ) untuk suatu σ ∈ Sₙ jika dan hanya jika ada bilangan bulat positif k₁, …, kᵣ dengan ∑ kᵢ ≤ n sehingga lcm(k₁, …, kᵣ) = m.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan kandidat orde m menjadi pangkat-pangkat prima saling koprima pᵢᵉⁱ. Jumlah minimum label yang dibutuhkan untuk mencapai orde m adalah ∑ pᵢᵉⁱ; jika jumlah ini ≤ n, maka m mungkin, jika &gt; n maka mustahil.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan semua orde unsur yang mungkin di S₄ dan buktikan bahwa tidak ada unsur berorde 6 di S₄ meskipun 6 | 24. Langkah 1: Partisi panjang siklus untuk 4 adalah (1,1,1,1) → orde 1; (2,1,1) → orde 2; (2,2) → orde 2; (3,1) → orde 3; dan (4) → orde 4. Langkah 2: Untuk mencapai lcm = 6 = 2·3, diperlukan minimal satu 2-siklus dan satu 3-siklus saling lepas (atau 6-siklus), yang menuntut 2 + 3 = 5 &gt; 4 label. Hasil akhir: Orde unsur yang mungkin di S₄ hanyalah 1, 2, 3, dan 4; orde 6 mustahil di S₄. Verifikasi: Seluruh 24 unsur S₄ terhabiskan oleh kelima partisi tersebut (1 + 6 + 3 + 8 + 6 = 24). Latihan: Tentukan apakah S₅ mempunyai unsur berorde 6 dan unsur berorde 8.</p>

<h4>Batas Cakupan</h4>
<p>Analisis ini menggabungkan panjang siklus dengan batas jumlah label n, tanpa memerlukan Teorema Cauchy dari Buku 16.</p>

<h4>Keterkaitan</h4>
<p>Kemampuan menyaring orde berdasarkan jumlah label ini menjadi teknik inti pada Bab 18C saat mencari tipe siklus dari target orde. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

</details>

<details>
<summary><h2>Bab 13: Transposisi sebagai pembangkit</h2></summary>

<p><strong>Catatan:</strong> Setiap permutasi di Sₙ dapat diuraikan menjadi hasil kali 2-siklus (transposisi), meskipun caranya tidak tunggal.</p>

<details>
<summary><h3>A. Definisi transposisi</h3></summary>

<p><strong>Catatan:</strong> Transposisi adalah siklus paling sederhana yang hanya menukar tepat dua label dan menetapkan sisanya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan transposisi (2-siklus), memverifikasi bahwa setiap transposisi berorde dua, dan menyatakan inversnya sendiri.</p>

<h4>Poin bahasan</h4>
<p>Transposisi merupakan blok pembangun terkecil yang bukan identitas di grup simetri Sₙ. Karena hanya menukar dua angka a dan b, menerapkannya dua kali langsung mengembalikan kedua angka ke posisi awal, sehingga setiap transposisi sama dengan inversnya sendiri.</p>

<h4>Definisi &amp; notasi</h4>
<p>Transposisi (atau 2-siklus) adalah siklus berbentuk (a b) dengan a ≠ b, yang memetakan a ↦ b, b ↦ a, dan menetapkan label lain tetap. Berlaku (a b)² = ε dan (a b)⁻¹ = (a b).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pastikan hanya ada dua label berbeda di dalam siklus yang diperiksa. Untuk menghitung aksinya pada Sₙ, tukar kedua posisi tersebut dan biarkan n − 2 posisi lainnya tetap.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau transposisi τ = (2 4) di dalam S₅; tuliskan senarai citranya dan verifikasi τ² = ε. Langkah 1: Label 2 dan 4 saling bertukar (2 ↦ 4, 4 ↦ 2), sedangkan 1, 3, dan 5 tetap, sehingga senarai citranya adalah (1, 4, 3, 2, 5). Langkah 2: Terapkan τ dua kali: 2 ↦ 4 ↦ 2, 4 ↦ 2 ↦ 4, dan label lain tetap. Hasil akhir: τ = (1, 4, 3, 2, 5) berorde 2 dan τ⁻¹ = (2 4) = τ. Verifikasi: Hanya dua entri yang berbeda dari senarai identitas (1, 2, 3, 4, 5). Latihan: Tuliskan semua transposisi yang ada di S₃ dan S₄, lalu hitung jumlahnya.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan khusus pada definisi 2-siklus; dekomposisi siklus lebih panjang ke dalam transposisi dibahas pada subbab B dan C.</p>

<h4>Keterkaitan</h4>
<p>Transposisi menjadi pembangkit seluruh Sₙ pada subbab C dan menjadi satuan ukuran paritas permutasi pada Bab 14. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5.</p>

</details>

<details>
<summary><h3>B. Siklus menjadi transposisi</h3></summary>

<p><strong>Catatan:</strong> Setiap k-siklus dapat difaktorkan menjadi hasil kali k − 1 buah transposisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memfaktorkan sebarang k-siklus menjadi k − 1 transposisi menggunakan rumus baku dan mengujinya kembali dengan komposisi kanan dahulu.</p>

<h4>Poin bahasan</h4>
<p>Suatu rantai perpindahan siklik berpanjang k dapat dibangun dari pertukaran berantai yang melibatkan elemen pertamanya. Untuk k-siklus (a₁ a₂ … aₖ), komposisi kanan dahulu (a₁ aₖ)(a₁ aₖ₋₁)…(a₁ a₂) memindahkan setiap label tepat satu langkah maju sesuai siklus asal.</p>

<h4>Definisi &amp; notasi</h4>
<p>Rumus pemecahan k-siklus (kanan dahulu): (a₁ a₂ … aₖ) = (a₁ aₖ)(a₁ aₖ₋₁)…(a₁ a₃)(a₁ a₂), yang menggunakan tepat k − 1 transposisi.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tahan label pertama a₁, pasangkan secara mundur mulai dari aₖ turun hingga a₂ dalam kurung transposisi terpisah, lalu periksa hasilnya dari kanan ke kiri.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Faktorkan 4-siklus σ = (1 2 3 4) menjadi produk transposisi dan periksa hasilnya dengan komposisi kanan dahulu. Langkah 1: Dengan a₁ = 1 dan pasangan mundur 4, 3, 2, diperoleh kandidat (1 4)(1 3)(1 2). Langkah 2: Lacak kanan dahulu: 1 →(1 2) 2 →(1 3) 2 →(1 4) 2; 2 →(1 2) 1 →(1 3) 3 →(1 4) 3; 3 →(1 2) 3 →(1 3) 1 →(1 4) 4; 4 →(1 2) 4 →(1 3) 4 →(1 4) 1. Hasil akhir: (1 2 3 4) = (1 4)(1 3)(1 2) (terdiri atas 4 − 1 = 3 transposisi). Verifikasi: Menulis kebalikannya (1 2)(1 3)(1 4) menghasilkan (1 4 3 2) ≠ (1 2 3 4), yang menunjukkan pentingnya urutan kanan dahulu. Latihan: Faktorkan 5-siklus (2 5 1 4 3) menjadi 4 transposisi dan verifikasi semua lima label.</p>

<h4>Batas Cakupan</h4>
<p>Rumus (a₁ aₖ)…(a₁ a₂) bergantung pada konvensi kanan dahulu; ia tidak sama dengan (a₁ a₂)…(a₁ aₖ).</p>

<h4>Keterkaitan</h4>
<p>Rumus k − 1 transposisi ini langsung menjelaskan paritas sebuah k-siklus pada Bab 14D dan memungkinkan pembangkitan seluruh Sₙ pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>C. Semua Sn dibangkitkan transposisi</h3></summary>

<p><strong>Catatan:</strong> Karena setiap permutasi adalah produk siklus dan setiap siklus adalah produk transposisi, transposisi membangkitkan seluruh Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa Sₙ dibangkitkan oleh himpunan semua transposisi (untuk n ≥ 2) dengan menguraikan sebarang permutasi.</p>

<h4>Poin bahasan</h4>
<p>Menggabungkan Teorema Dekomposisi Siklus (Bab 11A) dengan rumus pemecahan k-siklus (subbab B) membuktikan bahwa setiap permutasi bukan identitas adalah produk berhingga dari transposisi. Identitas sendiri untuk n ≥ 2 dapat ditulis sebagai produk dua transposisi yang sama, misalnya (1 2)(1 2).</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk n ≥ 2, himpunan semua transposisi membangkitkan grup simetri Sₙ secara penuh.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uraikan permutasi menjadi siklus-siklus saling lepas terlebih dahulu, lalu pecahkan tiap k-siklus dengan panjang k ≥ 2 menjadi k − 1 transposisi. Untuk ε, tulis (1 2)(1 2).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Ekspansikan permutasi σ = (1 2 3)(4 5) ∈ S₅ menjadi hasil kali transposisi. Langkah 1: Pecahkan 3-siklus (1 2 3) menggunakan subbab B menjadi (1 3)(1 2). Langkah 2: Faktor kedua (4 5) sudah berupa transposisi sehingga dipertahankan tetap. Hasil akhir: σ = (1 3)(1 2)(4 5), terdiri atas 3 transposisi. Verifikasi: Karena (1 3)(1 2) = (1 2 3) dan hanya menyentuh {1, 2, 3}, produknya dengan (4 5) memberi citra 1 ↦ 2, 2 ↦ 3, 3 ↦ 1, 4 ↦ 5, 5 ↦ 4. Latihan: Nyatakan permutasi dengan senarai (3, 1, 2, 5, 4) di S₅ dan identitas ε di S₄ sebagai hasil kali transposisi.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian ini menunjukkan Sₙ dibangkitkan oleh transposisi, tetapi belum membahas apakah himpunan transposisi bersebelahan saja sudah cukup (dibahas pada subbab D).</p>

<h4>Keterkaitan</h4>
<p>Sifat pembangkitan ini menjadi fondasi bagi definisi paritas permutasi pada Bab 14 dan sifat transposisi konjugat pada Bab 17. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>D. Pertukaran bersebelahan</h3></summary>

<p><strong>Catatan:</strong> Bahkan himpunan n − 1 transposisi bersebelahan (i, i+1) saja sudah cukup membangkitkan seluruh Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyatakan transposisi jarak jauh (a b) sebagai hasil kali transposisi bersebelahan (i, i+1).</p>

<h4>Poin bahasan</h4>
<p>Tidak semua n(n − 1)/2 transposisi diperlukan untuk membangkitkan Sₙ. Sebarang pertukaran (a b) dengan a &lt; b dapat diwujudkan dengan menggeser a ke kanan secara bertahap hingga tepat di sebelah b, menukarnya dengan b, lalu mengembalikan elemen lain ke posisi semula lewat pertukaran bersebelahan secara simetris.</p>

<h4>Definisi &amp; notasi</h4>
<p>Transposisi bersebelahan sᵢ = (i, i+1) untuk 1 ≤ i ≤ n − 1 membangkitkan Sₙ. Khususnya, untuk b − a = 2, (a, a+2) = (a, a+1)(a+1, a+2)(a, a+1).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menyatakan (a b) dengan a &lt; b memakai pertukaran bersebelahan, rangkai sₐ sₐ₊₁ … s_b₋₁ … sₐ₊₁ sₐ secara simetris (palindromik) dengan panjang 2(b − a) − 1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Nyatakan transposisi (1 3) dan (1 4) dalam bentuk produk transposisi bersebelahan di S₄. Langkah 1: Untuk (1 3), gunakan (1 2)(2 3)(1 2); cek kanan dahulu: 1 ↦ 2 ↦ 3 ↦ 3, 3 ↦ 3 ↦ 2 ↦ 1, dan 2 ↦ 1 ↦ 1 ↦ 2. Langkah 2: Untuk (1 4), konjugasikan (2 4) atau gunakan pola palindromik (1 2)(2 3)(3 4)(2 3)(1 2); cek 1 ↦ 2 ↦ 3 ↦ 4 ↦ 4 ↦ 4 dan 4 ↦ 4 ↦ 4 ↦ 3 ↦ 2 ↦ 1 (sedangkan 2 ↦ 1 ↦ 1 ↦ 1 ↦ 1 ↦ 2 dan 3 tetap). Hasil akhir: (1 3) = (1 2)(2 3)(1 2) dan (1 4) = (1 2)(2 3)(3 4)(2 3)(1 2). Verifikasi: Banyaknya faktor masing-masing 3 dan 5 (keduanya ganjil, konsisten dengan paritas satu transposisi). Latihan: Nyatakan transposisi (2 5) di S₅ menggunakan hanya pertukaran bersebelahan (2 3), (3 4), dan (4 5).</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan fokus pada konstruksi eksplisit dari sᵢ tanpa membahas presentasi Coxeter abstrak dari grup simetri.</p>

<h4>Keterkaitan</h4>
<p>Konstruksi ini memperlihatkan cara memperpendek daftar pembangkit Sₙ sekaligus menyiapkan pengamatan panjang ekspansi pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Panjang ekspansi tidak unik</h3></summary>

<p><strong>Catatan:</strong> Satu permutasi dapat ditulis sebagai produk transposisi dengan panjang berbeda-beda, namun selisih panjangnya selalu genap.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memberi dua ekspansi transposisi dengan jumlah faktor berbeda untuk permutasi yang sama dan menyadari adanya invarian paritas.</p>

<h4>Poin bahasan</h4>
<p>Berbeda dengan dekomposisi siklus saling lepas yang panjangnya tetap, ekspansi menjadi transposisi dapat diperpanjang semaunya dengan menyisipkan pasangan transposisi kembar seperti (1 2)(1 2) = ε atau mengganti sebuah transposisi dengan rangkaian pertukaran bersebelahan. Oleh sebab itu, bukan panjangnya yang unik, melainkan genap-ganjilnya jumlah transposisi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika suatu σ ∈ Sₙ memiliki dua ekspansi transposisi berpanjang r dan s, nilai r dan s dapat berbeda (misalnya r ≠ s), tetapi paritasnya (r mod 2 dan s mod 2) selalu sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk memvariasikan panjang ekspansi tanpa mengubah permutasi, sisipkan faktor ε = (a b)(a b) atau ubah satu faktor menggunakan identitas seperti (1 3) = (1 2)(2 3)(1 2).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan dua ekspansi transposisi dengan panjang berbeda untuk σ = (1 2 3) di S₃. Langkah 1: Ekspansi minimal memakai subbab B adalah σ = (1 3)(1 2) dengan panjang 2. Langkah 2: Ganti (1 3) dengan ekspansi bersebelahan (1 2)(2 3)(1 2) (atau sisipkan (2 3)(2 3)): σ = (1 2)(2 3)(1 2)(1 2) = (1 2)(2 3), atau dengan menyisipkan (1 2)(1 2) di kanan menjadi (1 3)(1 2)(1 2)(1 2) dengan panjang 4. Hasil akhir: (1 3)(1 2) berpanjang 2 dan (1 2)(2 3)(1 2)(1 2) berpanjang 4 keduanya sama-sama menghasilkan (1 2 3). Verifikasi: Selisih panjangnya 4 − 2 = 2 (genap), dan kedua ekspansi berjumlah transposisi genap. Latihan: Berikan ekspansi transposisi berpanjang 3 dan berpanjang 5 untuk transposisi (1 4) di S₄.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya memperlihatkan ketidakunikan panjang ekspansi; bukti ketat bahwa paritasnya tidak pernah berubah dibahas di Bab 14.</p>

<h4>Keterkaitan</h4>
<p>Pengamatan empiris bahwa paritas jumlah transposisi tetap terjaga menjadi motivasi utama pembuktian invarian tanda melalui inversi pada Bab 14. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5.</p>

</details>

</details>

<details>
<summary><h2>Bab 14: Paritas yang bebas ekspresi</h2></summary>

<p><strong>Catatan:</strong> Paritas permutasi dapat ditentukan secara intrinsik dari banyaknya inversi tanpa bergantung pada cara pemfaktoran transposisi.</p>

<details>
<summary><h3>A. Inversi pada daftar citra</h3></summary>

<p><strong>Catatan:</strong> Banyaknya inversi menghitung pasangan terurut yang urutannya terbalik oleh permutasi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jumlah inversi inv(σ) dari daftar citra permutasi σ ∈ Sₙ secara sistematis tanpa melewatkan satu pasangan pun.</p>

<h4>Poin bahasan</h4>
<p>Untuk membuktikan bahwa genap atau ganjilnya jumlah transposisi adalah sifat asli permutasi dan bukan kebetulan ekspansi, kita membutuhkan ukuran intrinsik yang hanya bergantung pada fungsi σ. Ukuran tersebut adalah inversi, yaitu setiap pasangan indeks i &lt; j yang citranya justru terbalik menjadi σ(i) &gt; σ(j).</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk σ ∈ Sₙ, pasangan (i, j) dengan 1 ≤ i &lt; j ≤ n disebut inversi jika σ(i) &gt; σ(j). Total inversi dinotasikan inv(σ).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis senarai citra (σ(1), σ(2), …, σ(n)). Untuk tiap posisi i dari 1 hingga n − 1, hitung berapa banyak angka di sebelah kanannya yang lebih kecil daripada σ(i), lalu jumlahkan seluruhnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung jumlah inversi dari permutasi dengan senarai citra σ = (3, 1, 2) di S₃ dan τ = (4, 2, 1, 3) di S₄. Langkah 1: Pada σ = (3, 1, 2): di kanan 3 ada dua angka lebih kecil (1 dan 2); di kanan 1 ada 0 angka lebih kecil; sehingga inv(σ) = 2 + 0 = 2. Langkah 2: Pada τ = (4, 2, 1, 3): di kanan 4 ada tiga angka lebih kecil (2, 1, 3); di kanan 2 ada satu (1); di kanan 1 ada 0; sehingga inv(τ) = 3 + 1 + 0 = 4. Hasil akhir: inv(3, 1, 2) = 2 dan inv(4, 2, 1, 3) = 4. Verifikasi: Pasangan inversi pada (3, 1, 2) tepat (1, 2) karena 3 &gt; 1 dan (1, 3) karena 3 &gt; 2; identitas (1, 2, 3) berinversi 0. Latihan: Hitung jumlah inversi dari senarai citra (2, 4, 1, 3) di S₄.</p>

<h4>Batas Cakupan</h4>
<p>Penghitungan inversi pada subbab ini digunakan sebagai alat bukti paritas; metode ini tidak mengasumsikan dekomposisi transposisi.</p>

<h4>Keterkaitan</h4>
<p>Konsep inv(σ) ini menjadi bahan langsung bagi pembuktian perubahan paritas oleh transposisi pada subbab B dan definisi tanda pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>B. Transposisi mengubah paritas inversi</h3></summary>

<p><strong>Catatan:</strong> Mengalikan permutasi dengan satu transposisi selalu mengubah jumlah inversi sebanyak bilangan ganjil.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa komposisi dengan transposisi bersebelahan mengubah inv(σ) sebesar ±1 dan memperluasnya ke sebarang transposisi (a b).</p>

<h4>Poin bahasan</h4>
<p>Jika dua entri bersebelahan dalam senarai citra ditukar oleh transposisi posisi, hanya pasangan kedua entri itu sendiri yang urutannya terbalik sementara posisi relatifnya terhadap entri lain tetap sama, sehingga inv berubah tepat +1 atau −1. Karena sebarang transposisi adalah hasil kali bilangan ganjil pertukaran bersebelahan (Bab 13D), sebarang transposisi selalu membalik paritas inversi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk sebarang σ ∈ Sₙ dan transposisi τ = (a b), berlaku inv(τσ) ≡ inv(σ) + 1 (mod 2) (demikian juga untuk perkalian kanan στ).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk bukti pertukaran bersebelahan, bandingkan pasangan (i, i+1) sebelum dan sesudah ditukar. Untuk kasus umum (a b) dengan jarak d = b − a, nyatakan sebagai 2d − 1 pertukaran bersebelahan, yang mengubah paritas sebanyak bilangan ganjil kali.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tinjau σ = (2, 3, 1) di S₃ dengan inv(σ) = 2 (pasangan 2&gt;1 dan 3&gt;1), lalu kalikan kiri dengan (1 2) dan (1 3). Langkah 1: Pertukaran nilai 1 dan 2 memberi (1 2)σ = (1, 3, 2) (yaitu menukar 1 dan 2 pada senarai); di sini inv(1, 3, 2) = 1 (hanya 3&gt;2), berubah dari genap 2 menjadi ganjil 1. Langkah 2: Pada posisi bersebelahan lain, menukar dua angka berjarak k = 2 memakan 2·2 − 1 = 3 langkah perubahan ±1, yang total perubahannya ganjil. Hasil akhir: Paritas inv(τσ) selalu berlawanan dengan paritas inv(σ). Verifikasi: (1 3)σ = (2, 1, 3) mempunyai inv = 1 (ganjil, berubah dari 2). Latihan: Mulai dari σ = (1, 3, 2, 4) di S₄, hitung inv(σ) dan inv((2 4)σ) untuk memverifikasi perubahan paritasnya.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menggunakan argumen kombinatorial inversi (atau polinomial Vandermonde) tanpa membahas determinan matriks permutasi dari Buku 11.</p>

<h4>Keterkaitan</h4>
<p>Perubahan paritas inversi inilah yang membuktikan bahwa tanda permutasi terdefinisi dengan baik pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>C. Tanda dari inversi</h3></summary>

<p><strong>Catatan:</strong> Identitas memiliki nol inversi (genap), sehingga tidak mungkin ditulis sebagai hasil kali ganjil transposisi.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan Teorema Paritas bahwa setiap ekspansi transposisi dari satu permutasi selalu berjumlah genap saja atau ganjil saja, dan mendefinisikan tanda sgn(σ).</p>

<h4>Poin bahasan</h4>
<p>Setiap transposisi membalik paritas inversi sebanyak 1 modulo 2. Jika sebuah permutasi σ ditulis sebagai produk r transposisi bekerja pada identitas ε (yang mempunyai inv(ε) = 0), maka r ≡ inv(σ) (mod 2). Karena inv(σ) tidak bergantung pada cara memfaktorkan σ, paritas r tidak pernah bisa berubah.</p>

<h4>Definisi &amp; notasi</h4>
<p>Tanda (sign) permutasi didefinisikan oleh sgn(σ) = (−1)^inv(σ) = (−1)ʳ untuk setiap ekspansi σ = τ₁τ₂…τᵣ ke dalam r transposisi. Nilai +1 disebut permutasi genap dan −1 disebut permutasi ganjil.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan identitas ε tidak mungkin produk ganjil transposisi, periksa inv(ε) = 0 (genap) sedangkan produk ganjil transposisi dari ε menghasilkan inv ganjil, kontradiksi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Buktikan bahwa ε ∈ S₄ tidak dapat ditulis sebagai hasil kali 3 transposisi, dan tentukan sgn(σ) untuk σ = (3, 1, 4, 2). Langkah 1: Karena inv(ε) = 0 genap, setiap produk r transposisi yang menghasilkan ε wajib memenuhi 0 ≡ inv(ε) ≡ r (mod 2), sehingga r harus genap dan mustahil r = 3. Langkah 2: Untuk senarai citra σ = (3, 1, 4, 2) = (1 3 4 2) = (1 2)(1 4)(1 3), pasangan terbalik adalah (3, 1), (3, 2), dan (4, 2) sehingga inv(σ) = 3 dan jumlah transposisinya r = 3; diperoleh sgn(σ) = (−1)³ = −1. Hasil akhir: ε selalu genap, dan sgn(3, 1, 4, 2) = −1 (permutasi ganjil). Verifikasi: Ekspansi lain seperti (1 2)(1 4)(1 3)(2 3)(2 3) juga berjumlah ganjil (5 transposisi). Latihan: Tentukan tanda permutasi dengan senarai citra (4, 1, 3, 2) di S₄ melalui perhitungan inv(σ).</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian keterdefinisian baik sgn(σ) lengkap dengan metode inversi dan tidak mengulangi konstruksi polinomial simetris.</p>

<h4>Keterkaitan</h4>
<p>Terdefinisinya sgn(σ) secara tunggal memungkinkan aturan cepat tanda siklus pada subbab D dan pendefinisian subgrup Aₙ pada Bab 15. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>D. Tanda siklus</h3></summary>

<p><strong>Catatan:</strong> Sebuah k-siklus berparitas berlawanan dengan panjangnya: siklus berpanjang ganjil bertanda genap, dan sebaliknya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan tanda suatu permutasi langsung dari panjang siklus-siklusnya tanpa menghitung inversi atau memfaktorkan transposisi secara eksplisit.</p>

<h4>Poin bahasan</h4>
<p>Menurut Bab 13B, sebuah k-siklus terpecah menjadi k − 1 transposisi. Oleh karena itu, tandanya adalah (−1)^(k−1): siklus berpanjang ganjil (seperti 3-siklus atau 5-siklus) tersusun atas bilangan genap transposisi sehingga genap (+1), sedangkan siklus berpanjang genap (seperti 2-siklus atau 4-siklus) tersusun atas bilangan ganjil transposisi sehingga ganjil (−1).</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk k-siklus α berlaku sgn(α) = (−1)ᵏ⁻¹. Untuk produk siklus α₁α₂…αᵣ dengan panjang k₁, …, kᵣ berlaku sgn(σ) = (−1)^∑(kᵢ−1).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung panjang kᵢ tiap siklus (tidak perlu mengikutkan 1-siklus karena 1 − 1 = 0), jumlahkan (kᵢ − 1) untuk semua siklus; jika jumlahnya genap maka sgn = +1, jika ganjil maka sgn = −1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan tanda permutasi σ = (1 2 3)(4 5 6 7) di S₇ menggunakan panjang siklusnya. Langkah 1: Siklus (1 2 3) berpanjang 3, sehingga membutuhkan 3 − 1 = 2 transposisi dan bertanda (−1)² = +1. Langkah 2: Siklus (4 5 6 7) berpanjang 4, sehingga membutuhkan 4 − 1 = 3 transposisi dan bertanda (−1)³ = −1; total transposisi adalah 2 + 3 = 5. Hasil akhir: sgn(σ) = (+1)(−1) = (−1)⁵ = −1 (permutasi ganjil). Verifikasi: Ekspansi langsungnya (1 3)(1 2)(4 7)(4 6)(4 5) memang memuat 5 transposisi (ganjil). Latihan: Tentukan tanda dari τ = (1 4 2)(3 5)(6 7 8 9) di S₉.</p>

<h4>Batas Cakupan</h4>
<p>Rumus jumlah (kᵢ − 1) berlaku bahkan untuk produk siklus yang bertumpang tindih, karena setiap faktor kᵢ-siklus selalu menyumbang kᵢ − 1 transposisi.</p>

<h4>Keterkaitan</h4>
<p>Aturan cepat (−1)ᵏ⁻¹ ini dipakai pada subbab E, Bab 15 dalam pencirian Aₙ, serta Bab 18 untuk memisahkan tanda dan orde. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Tanda produk</h3></summary>

<p><strong>Catatan:</strong> Tanda hasil kali dua permutasi sama dengan hasil kali tanda masing-masing faktornya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menerapkan sifat multiplikatif sgn(στ) = sgn(σ)·sgn(τ) untuk menentukan paritas produk tanpa menyederhanakannya terlebih dahulu.</p>

<h4>Poin bahasan</h4>
<p>Jika σ tersusun atas r transposisi dan τ tersusun atas s transposisi, maka produk στ tersusun atas r + s transposisi. Dengan sifat pangkat (−1)ʳ⁺ˢ = (−1)ʳ·(−1)ˢ, fungsi tanda berperilaku seperti aturan perkalian bilangan bertanda: genap × genap = genap, ganjil × ganjil = genap, dan genap × ganjil = ganjil.</p>

<h4>Definisi &amp; notasi</h4>
<p>Pemetaan sgn : Sₙ → {+1, −1} memenuhi sifat sgn(στ) = sgn(σ)·sgn(τ) dan sgn(σ⁻¹) = sgn(σ) untuk semua σ, τ ∈ Sₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan tanda masing-masing faktor sgn(σ) dan sgn(τ) secara terpisah, lalu kalikan kedua tanda (+1 atau −1) tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diberikan σ = (1 2) dan τ = (1 3) di S₃; uji sifat multiplikatif sgn(στ) = sgn(σ)·sgn(τ). Langkah 1: Masing-masing σ dan τ adalah 2-siklus sehingga sgn(σ) = −1 dan sgn(τ) = −1, yang perkaliannya (−1)(−1) = +1. Langkah 2: Hitung produk kanan dahulu: στ = (1 2)(1 3) = (1 3 2), yakni sebuah 3-siklus dengan sgn(1 3 2) = (−1)³⁻¹ = +1. Hasil akhir: sgn(στ) = +1 = sgn(σ)·sgn(τ). Verifikasi: Produk dua permutasi ganjil menghasilkan permutasi genap, selaras dengan 2 transposisi. Latihan: Jika α = (1 2 3 4) dan β = (2 5 3) di S₅, tentukan sgn(αβ) dan sgn(α⁻¹βα) tanpa menghitung produknya.</p>

<h4>Batas Cakupan</h4>
<p>Sifat sgn(στ) = sgn(σ)sgn(τ) dibuktikan lewat penyambungan daftar transposisi; istilah homomorfisme grup formal dibahas di Buku 14.</p>

<h4>Keterkaitan</h4>
<p>Sifat multiplikatif tanda ini menjadi bukti langsung bahwa permutasi genap tertutup terhadap perkalian dan invers pada Bab 15B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>F. Kasus σ²</h3></summary>

<p><strong>Catatan:</strong> Kuadrat dari sebarang permutasi σ ∈ Sₙ selalu berupa permutasi genap.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa sgn(σ²) = +1 untuk semua σ ∈ Sₙ dan menggunakan fakta ini untuk menyaring kandidat akar kuadrat permutasi.</p>

<h4>Poin bahasan</h4>
<p>Apa pun paritas permutasi σ (entah +1 atau −1), mengalikannya dengan dirinya sendiri selalu menghasilkan (+1)² = +1 atau (−1)² = +1. Akibat langsung yang sangat berguna adalah tidak ada permutasi ganjil di Sₙ yang dapat ditulis sebagai kuadrat σ² dari permutasi mana pun.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap σ ∈ Sₙ, berlaku sgn(σ²) = (sgn(σ))² = +1, sehingga σ² selalu termasuk permutasi genap.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji apakah persamaan x² = π memiliki solusi di Sₙ, periksa sgn(π) terlebih dahulu; jika sgn(π) = −1, langsung simpulkan tidak ada solusi.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan tanda σ² untuk σ = (1 2 3) dan τ = (1 2 3 4), lalu uji apakah x² = (1 2 3 4) punya solusi di S₄. Langkah 1: Untuk σ = (1 2 3), sgn(σ) = +1 sehingga sgn(σ²) = (+1)² = +1 (σ² = (1 3 2)); untuk τ = (1 2 3 4), sgn(τ) = −1 sehingga sgn(τ²) = (−1)² = +1 (τ² = (1 3)(2 4)). Langkah 2: Karena (1 2 3 4) berpanjang 4 sehingga sgn(1 2 3 4) = −1, tidak mungkin ada x ∈ S₄ yang memenuhi x² = (1 2 3 4). Hasil akhir: sgn(σ²) = sgn(τ²) = +1, dan persamaan x² = (1 2 3 4) tidak memiliki solusi di S₄. Verifikasi: Kuadrat seluruh 24 unsur S₄ semuanya bertanda +1 sehingga berada di A₄. Latihan: Tunjukkan bahwa persamaan x² = (1 2)(3 4 5) tidak memiliki solusi di S₅.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini hanya membahas syarat perlu paritas untuk kuadrat permutasi; syarat cukup berbasis panjang siklus genap-ganjil berada di latihan lanjutan.</p>

<h4>Keterkaitan</h4>
<p>Sifat paritas kuadrat ini melengkapi Bab 14 dan langsung terhubung dengan keanggotaan Aₙ pada Bab 15 serta penyaringan syarat di Bab 18. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5.</p>

</details>

</details>

<details>
<summary><h2>Bab 15: Grup alternating dan batas sederhana</h2></summary>

<p><strong>Catatan:</strong> Himpunan semua permutasi genap di Sₙ membentuk subgrup berindeks dua bernama grup alternating Aₙ.</p>

<details>
<summary><h3>A. Definisi An</h3></summary>

<p><strong>Catatan:</strong> Grup alternating Aₙ memuat tepat permutasi-permutasi yang bertanda +1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendefinisikan himpunan Aₙ dan menguji keanggotaan suatu permutasi di dalamnya berdasarkan paritas siklusnya.</p>

<h4>Poin bahasan</h4>
<p>Di antara semua permutasi di Sₙ, himpunan yang dibentuk oleh produk genap banyak transposisi memainkan peran struktural terpenting. Perlu diperhatikan bahwa untuk siklus tunggal, syarat masuk ke Aₙ adalah panjang siklusnya ganjil (seperti 3-siklus), bukan genap.</p>

<h4>Definisi &amp; notasi</h4>
<p>Grup alternating berderajat n didefinisikan sebagai Aₙ = {σ ∈ Sₙ : sgn(σ) = +1}, yaitu himpunan semua permutasi genap pada n label.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uraikan permutasi menjadi siklus (atau hitung inv(σ)), tentukan sgn(σ) melalui jumlah (kᵢ − 1); permutasi berada di Aₙ jika dan hanya jika sgn(σ) = +1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Periksa apakah σ = (1 2 3) dan τ = (1 2) di S₃ berada dalam A₃, serta uji π = (1 2)(3 4) di S₄. Langkah 1: Untuk σ = (1 2 3), panjangnya 3 sehingga sgn(σ) = (−1)³⁻¹ = +1, maka σ ∈ A₃; untuk τ = (1 2), panjangnya 2 sehingga sgn(τ) = (−1)²⁻¹ = −1, maka τ ∉ A₃. Langkah 2: Untuk π = (1 2)(3 4), jumlah (kᵢ − 1) = (2 − 1) + (2 − 1) = 2 (genap), sehingga sgn(π) = +1 dan π ∈ A₄. Hasil akhir: (1 2 3) ∈ A₃, (1 2) ∉ A₃, dan (1 2)(3 4) ∈ A₄. Verifikasi: Seluruh ketiga unsur A₃ adalah {ε, (1 2 3), (1 3 2)}, tepat 3!/2 = 3 unsur. Latihan: Tentukan mana saja di antara (1 4 2 3), (1 2 3 4 5), dan (1 2)(3 4 5) yang merupakan anggota A₅.</p>

<h4>Batas Cakupan</h4>
<p>Definisi Aₙ sebagai himpunan permutasi genap belum membuktikan bahwa Aₙ adalah subgrup (dibuktikan di subbab B) maupun sifat kesederhanaannya.</p>

<h4>Keterkaitan</h4>
<p>Definisi Aₙ ini menjadi objek kajian utama sepanjang Bab 15 dan dipakai dalam pencirian tipe siklus pada Bab 17E dan 18D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5.</p>

</details>

<details>
<summary><h3>B. Ketertutupan dan invers An</h3></summary>

<p><strong>Catatan:</strong> Sifat multiplikatif tanda menjamin Aₙ memenuhi uji subgrup di dalam Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa Aₙ ≤ Sₙ dengan memverifikasi keberadaan identitas, ketertutupan produk, dan ketertutupan invers.</p>

<h4>Poin bahasan</h4>
<p>Untuk memastikan Aₙ layak disebut grup alternating, kita harus membuktikan bahwa himpunan permutasi genap tertutup terhadap komposisi dan invers. Karena sgn(ε) = +1, sgn(στ) = sgn(σ)sgn(τ), dan sgn(σ⁻¹) = sgn(σ), ketiga syarat uji subgrup dari Buku 12 terpenuhi seketika.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk n ≥ 1, Aₙ adalah subgrup dari Sₙ (Aₙ ≤ Sₙ) karena ε ∈ Aₙ, serta jika σ, τ ∈ Aₙ maka στ ∈ Aₙ dan σ⁻¹ ∈ Aₙ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Gunakan sifat tanda Bab 14E: tunjukkan sgn(ε) = +1, sgn(στ) = (+1)(+1) = +1, dan sgn(σ⁻¹) = sgn(σ) = +1.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Uji ketertutupan produk dan invers pada α = (1 2 3) dan β = (2 3 4) dalam A₄. Langkah 1: Invers dari α adalah α⁻¹ = (1 3 2), yang tetap berupa 3-siklus dengan sgn(α⁻¹) = +1 ∈ A₄. Langkah 2: Hitung produk kanan dahulu αβ = (1 2 3)(2 3 4) = (1 2)(3 4), yang terdiri atas dua transposisi sehingga sgn(αβ) = +1 ∈ A₄. Hasil akhir: Baik α⁻¹ = (1 3 2) maupun αβ = (1 2)(3 4) tetap berada dalam A₄. Verifikasi: Selain itu, H = {σ ∈ Sₙ : sgn(σ) = −1} bukan subgrup karena ε ∉ H dan produk dua unsur ganjil menghasilkan unsur genap. Latihan: Untuk γ = (1 3)(2 4) dan δ = (1 4 2) di A₄, hitung γδ dan δ⁻¹, lalu verifikasi keduanya tetap di A₄.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian di sini menunjukkan Aₙ ≤ Sₙ; pembuktian bahwa Aₙ merupakan subgrup normal dibahas pada Buku 14 setelah definisi normalitas.</p>

<h4>Keterkaitan</h4>
<p>Terbuktinya Aₙ ≤ Sₙ memungkinkan penerapan teorema koset dan Lagrange dari Buku 12 untuk menentukan |Aₙ| pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>C. Separuh permutasi genap</h3></summary>

<p><strong>Catatan:</strong> Untuk n ≥ 2, jumlah permutasi genap dan ganjil sama persis, sehingga |Aₙ| = n!/2.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa |Aₙ| = n!/2 untuk n ≥ 2 dengan membangun bijeksi antara himpunan permutasi genap dan himpunan permutasi ganjil.</p>

<h4>Poin bahasan</h4>
<p>Untuk membagi dua Sₙ secara adil antara genap dan ganjil, ambil satu transposisi tetap τ = (1 2) (yang ada saat n ≥ 2). Mengalikan kiri setiap permutasi genap σ ∈ Aₙ dengan τ menghasilkan permutasi ganjil τσ secara bijektif, sehingga kedua kelas berukuran tepat sama dan jumlahnya masing-masing setengah dari n!.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk n ≥ 2, banyaknya permutasi genap sama dengan banyaknya permutasi ganjil, yaitu |Aₙ| = |Sₙ|/2 = n!/2 (dan indeks [Sₙ : Aₙ] = 2).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Definisikan pemetaan f : Aₙ → (Sₙ \ Aₙ) oleh f(σ) = (1 2)σ. Tunjukkan f bijektif dengan invers g(π) = (1 2)π karena (1 2)² = ε.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung |A₄| dan |A₅| serta verifikasi bijeksi pengali (1 2) pada S₃. Langkah 1: Pada S₃, A₃ = {ε, (1 2 3), (1 3 2)}; kalikan kiri dengan (1 2) memberi (1 2)ε = (1 2), (1 2)(1 2 3) = (2 3), dan (1 2)(1 3 2) = (1 3), tepat menghasilkan seluruh 3 permutasi ganjil S₃. Langkah 2: Untuk n = 4, |A₄| = 4!/2 = 24/2 = 12; untuk n = 5, |A₅| = 5!/2 = 120/2 = 60. Hasil akhir: |A₃| = 3, |A₄| = 12, dan |A₅| = 60. Verifikasi: Untuk n = 1, S₁ = {ε} hanya punya satu permutasi genap (|A₁| = 1) sehingga rumus n!/2 mulai berlaku tepat dari n ≥ 2. Latihan: Hitung |A₆| dan buktikan bahwa f(σ) = (1 2)σ bersifat injektif dan surjektif dari Aₙ ke himpunan permutasi ganjil.</p>

<h4>Batas Cakupan</h4>
<p>Pembuktian menggunakan bijeksi eksplisit (atau koset kiri dari Buku 12) dan belum menyentuh teorema hasil bagi Sₙ/Aₙ ≅ ℤ₂ di Buku 14.</p>

<h4>Keterkaitan</h4>
<p>Hasil |A₄| = 12 langsung diperinci menurut bentuk siklusnya pada subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>D. Unsur A4 menurut bentuk siklus</h3></summary>

<p><strong>Catatan:</strong> Kedua belas unsur A₄ terbagi menjadi identitas, delapan 3-siklus, dan tiga produk dua transposisi saling lepas.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendaftarkan dan mencacah seluruh 12 unsur grup alternating A₄ menurut struktur siklusnya.</p>

<h4>Poin bahasan</h4>
<p>Memerinci unsur-unsur A₄ adalah latihan paling penting dalam teori grup awal karena A₄ menjadi contoh standar batas Teorema Lagrange. Dari lima kemungkinan tipe siklus di S₄, hanya tiga tipe yang bertanda +1: tipe identitas (1,1,1,1), tipe 3-siklus (3,1), dan tipe transposisi ganda (2,2).</p>

<h4>Definisi &amp; notasi</h4>
<p>Partisi unsur A₄: 1 identitas ε (orde 1), 8 buah 3-siklus (orde 3), dan 3 buah produk dua transposisi saling lepas (orde 2), dengan total 1 + 8 + 3 = 12.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa tanda tiap tipe siklus di S₄, buang tipe 2-siklus dan 4-siklus (tanda −1), lalu hitung banyaknya unsur pada tiga tipe tersisa.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Daftarkan dan hitung seluruh 12 unsur A₄ menurut panjang siklusnya. Langkah 1: Identitas berjumlah 1: ε; 3-siklus berjumlah C(4,3)·2! = 8: (1 2 3), (1 3 2), (1 2 4), (1 4 2), (1 3 4), (1 4 3), (2 3 4), (2 4 3). Langkah 2: Produk dua transposisi saling lepas berjumlah 3: (1 2)(3 4), (1 3)(2 4), (1 4)(2 3). Hasil akhir: Jumlah unsur A₄ adalah 1 + 8 + 3 = 12 = 4!/2. Verifikasi: Tidak ada unsur berorde 4 maupun berorde 6 di A₄ karena 4-siklus bertanda −1 dan 6 mustahil di S₄ (Bab 12E). Latihan: Sebutkan semua subgrup berorde 2 dan subgrup berorde 3 di dalam A₄ (dan perhatikan mengapa tidak ada subgrup berorde 6 di A₄).</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini fokus pada pencacahan unsur A₄; penyangkalan konvers Lagrange pada A₄ (tidak adanya subgrup orde 6) merupakan terapan langsung yang menonjol.</p>

<h4>Keterkaitan</h4>
<p>Daftar lengkap A₄ ini menjadi pijakan untuk memahami kegagalan kesederhanaan A₄ pada subbab E dan metode pencacahan umum pada Bab 16. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Simplicity bukan akibat definisi An</h3></summary>

<p><strong>Catatan:</strong> Definisi Aₙ sebagai grup permutasi genap tidak otomatis menjadikan Aₙ grup sederhana untuk semua n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan definisi Aₙ dari sifat kesederhanaan grup dengan menunjukkan bahwa A₄ memiliki subgrup normal sejati tak trivial V₄.</p>

<h4>Poin bahasan</h4>
<p>Banyak pembaca mengira grup alternating selalu sederhana, padahal A₄ justru tidak sederhana karena keempat unsurnya yang berorde ≤ 2—yakni ε, (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)—membentuk subgrup normal sejati berorde 4. Teorema kesederhanaan Aₙ baru berlaku untuk n ≥ 5 dan pembuktiannya berada pada tahap lanjut.</p>

<h4>Definisi &amp; notasi</h4>
<p>Subgrup V₄ = {ε, (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} ≤ A₄ berorde 4 dan tetap invarian di bawah pelabelan ulang (konjugasi) oleh unsur A₄ mana pun, sehingga A₄ bukan grup sederhana.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Periksa bahwa V₄ tertutup terhadap komposisi dan memuat seluruh produk dua transposisi saling lepas di A₄ sehingga konjugasinya tidak mungkin keluar dari V₄.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan bahwa V₄ = {ε, (1 2)(3 4), (1 3)(2 4), (1 4)(2 3)} adalah subgrup di A₄ dan tertutup terhadap pelabelan ulang. Langkah 1: Hitung (1 2)(3 4) ∘ (1 3)(2 4): 1 ↦ 3 ↦ 4, 4 ↦ 2 ↦ 1, 2 ↦ 4 ↦ 3, 3 ↦ 1 ↦ 2, menghasilkan (1 4)(2 3) ∈ V₄, dan setiap unsur bukan identitas berorde 2. Langkah 2: Konjugasi tipe (2,2) oleh permutasi mana pun tetap bertipe (2,2) (Bab 17B), dan karena hanya ada tiga unsur bertipe (2,2) di A₄, seluruh V₄ tetap invarian. Hasil akhir: V₄ adalah subgrup berorde 4 yang invarian di A₄, membuktikan A₄ tidak sederhana. Verifikasi: |V₄| = 4 membagi |A₄| = 12 dengan 1 &lt; 4 &lt; 12, sedangkan pembuktian Aₙ sederhana untuk n ≥ 5 ditunda ke Buku 14/16. Latihan: Verifikasi bahwa [(1 2)(3 4)]·[(1 4)(2 3)] = (1 3)(2 4) di dalam V₄.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 15 dengan batas tegas: teori grup sederhana untuk Aₙ (n ≥ 5) dan subgrup normal formal dibahas di Buku 14 dan Buku 16.</p>

<h4>Keterkaitan</h4>
<p>Pengamatan invarian tipe (2,2) di V₄ menghubungkan Bab 15 dengan pencacahan tipe siklus pada Bab 16 dan konjugasi pada Bab 17. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

</details>

<details>
<summary><h2>Bab 16: Tipe siklus dan pencacahan</h2></summary>

<p><strong>Catatan:</strong> Setiap dekomposisi siklus saling lepas di Sₙ menghasilkan satu partisi bilangan n dan rumus kombinatorial jumlah unsurnya.</p>

<details>
<summary><h3>A. Partisi sebagai cycle type</h3></summary>

<p><strong>Catatan:</strong> Tipe siklus mencatat panjang semua siklus termasuk 1-siklus sehingga jumlah seluruhnya tepat sama dengan n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan tipe siklus (cycle type) dari sebarang σ ∈ Sₙ sebagai partisi bilangan bulat n.</p>

<h4>Poin bahasan</h4>
<p>Apabila titik tetap (1-siklus) ikut dituliskan secara eksplisit dalam dekomposisi siklus saling lepas, maka seluruh n label pada {1, …, n} tercakup tepat satu kali. Daftar terurut panjang-panjang siklus tersebut membentuk partisi dari n yang disebut tipe siklus.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk σ ∈ Sₙ, tipe siklusnya adalah daftar panjang siklus (k₁, k₂, …, kₘ) (biasanya diurutkan menurun atau dengan format 1^(c₁) 2^(c₂) … n^(cₙ)) dengan ∑ kᵢ = n.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uraikan σ menjadi siklus saling lepas, tambahkan satu buah 1-siklus untuk setiap label yang tidak muncul sampai n, lalu catat semua panjang siklusnya dan periksa jumlahnya sama dengan n.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan tipe siklus dari permutasi σ = (1 2)(3 4 5) di dalam grup simetri S₆ dan di dalam S₇. Langkah 1: Di S₆, label yang tidak bergerak adalah 6, sehingga dekomposisi lengkapnya (1 2)(3 4 5)(6) dengan panjang siklus 3, 2, dan 1 (jumlah 3 + 2 + 1 = 6). Langkah 2: Di S₇, titik tetapnya ada dua (6 dan 7), sehingga dekomposisi lengkapnya (1 2)(3 4 5)(6)(7) dengan panjang siklus 3, 2, 1, 1 (jumlah 3 + 2 + 1 + 1 = 7). Hasil akhir: Tipe siklus σ di S₆ adalah (3, 2, 1) (atau 1¹·2¹·3¹) dan di S₇ adalah (3, 2, 1, 1) (atau 1²·2¹·3¹). Verifikasi: Jumlah panjang siklus pada kedua kasus tepat cocok dengan derajat n induknya. Latihan: Tentukan tipe siklus dari permutasi (1 4 2)(5 6) di dalam S₆ dan S₈.</p>

<h4>Batas Cakupan</h4>
<p>Tipe siklus harus selalu menyertakan titik tetap agar jumlah panjangnya tepat n; kelupaan menyertakan 1-siklus akan mengacaukan rumus pencacahan di subbab D.</p>

<h4>Keterkaitan</h4>
<p>Representasi partisi tipe siklus ini menjadi dasar bagi pencacahan jumlah unsur tiap tipe pada subbab B–D dan invarian konjugasi pada Bab 17. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>B. Menghitung k-siklus</h3></summary>

<p><strong>Catatan:</strong> Banyaknya k-siklus tunggal di Sₙ sama dengan C(n, k)·(k − 1)! = n! / (k·(n − k)!).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung banyaknya k-siklus berbeda pada himpunan n label dengan memperhitungkan rotasi siklik yang ekuivalen.</p>

<h4>Poin bahasan</h4>
<p>Untuk membentuk sebuah k-siklus dari n label, pertama kita memilih k label dan menyusunnya dalam satu baris sebanyak P(n, k) = n!/(n − k)! cara. Namun, karena setiap k-siklus memiliki k rotasi awal yang identik (Bab 10C), kita harus membagi hasilnya dengan k.</p>

<h4>Definisi &amp; notasi</h4>
<p>Banyaknya k-siklus berbeda (untuk k ≥ 2) di dalam Sₙ adalah P(n, k)/k = C(n, k)·(k − 1)! = n! / [k · (n − k)!].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Pilih k label dari n dengan C(n, k), lalu kalikan dengan (k − 1)! untuk banyaknya urutan siklik yang berbeda dari k label tersebut.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung banyaknya 3-siklus dan 4-siklus yang berbeda di dalam S₄, serta 3-siklus di dalam S₅. Langkah 1: Di S₄, banyaknya 3-siklus adalah C(4, 3)·(3 − 1)! = 4·2 = 8, dan banyaknya 4-siklus adalah C(4, 4)·(4 − 1)! = 1·6 = 6. Langkah 2: Di S₅, banyaknya 3-siklus adalah C(5, 3)·(3 − 1)! = 10·2 = 20. Hasil akhir: S₄ mempunyai 8 buah 3-siklus dan 6 buah 4-siklus; S₅ mempunyai 20 buah 3-siklus. Verifikasi: Ke-8 3-siklus di S₄ tepat sesuai dengan daftar pada Bab 15D. Latihan: Hitung banyaknya 2-siklus (transposisi) dan 5-siklus di dalam S₅.</p>

<h4>Batas Cakupan</h4>
<p>Rumus ini berlaku untuk satu siklus tunggal berpanjang k ≥ 2; bila ada beberapa siklus sama panjang secara bersamaan, diperlukan pembagi simetri tambahan pada subbab C.</p>

<h4>Keterkaitan</h4>
<p>Rumus dasar C(n, k)·(k − 1)! ini menjadi batu bata penyusun rumus umum tipe siklus pada subbab C dan D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>C. Menghitung siklus sama panjang</h3></summary>

<p><strong>Catatan:</strong> Jika terdapat c buah siklus berpanjang k yang saling lepas, hasil pencacahan harus dibagi c! karena siklus saling lepas komutatif.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghindari penghitungan ganda ketika menghitung permutasi yang memiliki dua atau lebih siklus berpanjang sama.</p>

<h4>Poin bahasan</h4>
<p>Ketika menyusun produk c buah k-siklus saling lepas seperti (a b)(c d), urutan penulisan kedua transposisi itu tidak menghasilkan permutasi baru karena (a b)(c d) = (c d)(a b). Karena ada c! cara menukar urutan c siklus berpanjang sama tersebut tanpa mengubah permutasinya, hasil pemilihan bertahap wajib dibagi c!.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk c buah k-siklus saling lepas yang dipilih dari total c·k label (atau bagian dari n label), faktor pembagi simetri urutan antar-siklus adalah c!.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung cara memilih dan menyusun tiap siklus secara berurutan, lalu bagi dengan c! untuk setiap kelompok c siklus yang panjangnya sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung banyaknya permutasi di S₄ yang berbentuk produk dua transposisi saling lepas (tipe (2, 2)). Langkah 1: Pilih 2 label untuk transposisi pertama dalam C(4, 2) = 6 cara, sisanya 2 label membentuk transposisi kedua dalam C(2, 2) = 1 cara; hasil sementara 6·1 = 6. Langkah 2: Karena (a b)(c d) = (c d)(a b), tiap permutasi terhitung 2! = 2 kali, sehingga dibagi 2!: 6 / 2 = 3. Hasil akhir: Terdapat tepat 3 buah permutasi bertipe (2, 2) di S₄, yaitu (1 2)(3 4), (1 3)(2 4), dan (1 4)(2 3). Verifikasi: Memilih pasangan untuk label 1 hanya memberi 3 pilihan (dengan 2, 3, atau 4), yang langsung mengunci pasangan sisanya. Latihan: Hitung banyaknya permutasi bertipe (2, 2, 1, 1) di dalam S₆.</p>

<h4>Batas Cakupan</h4>
<p>Pembagi c! hanya diterapkan untuk siklus-siklus berpanjang sama yang berjumlah c; untuk dua siklus berpanjang berbeda seperti (3, 2), urutannya dibedakan oleh panjangnya sehingga tidak dibagi 2!.</p>

<h4>Keterkaitan</h4>
<p>Pemahaman pembagi c! mencegah kesalahan pencacahan ganda pada rumus tipe siklus umum di subbab D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>D. Rumus jumlah suatu tipe</h3></summary>

<p><strong>Catatan:</strong> Jumlah permutasi bertipe 1^(c₁) 2^(c₂) … n^(cₙ) di Sₙ dirangkum oleh satu rumus tertutup n! / ∏ (k^(cₖ) · cₖ!).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung jumlah unsur Sₙ untuk sebarang tipe siklus menggunakan rumus pencacahan partisi umum.</p>

<h4>Poin bahasan</h4>
<p>Menggabungkan pembagi panjang k untuk setiap k-siklus (subbab B) dan pembagi cₖ! untuk cₖ siklus sama panjang (subbab C) ke dalam penataan semua n label memberi rumus universal yang elegan. Setiap tipe siklus dengan eksponen cₖ pada panjang k memiliki tepat n! / ∏ (k^(cₖ) · cₖ!) anggota di Sₙ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika tipe siklus di Sₙ memiliki cₖ siklus berpanjang k untuk k = 1, …, n (dengan ∑ k·cₖ = n), maka jumlah unsurnya adalah n! / [∏ (k^(cₖ) · cₖ!)].</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tuliskan partisi dalam bentuk 1^(c₁) 2^(c₂) … (termasuk titik tetap dengan k = 1), hitung penyebut k^(cₖ)·cₖ! untuk tiap panjang k yang muncul, lalu bagi n! oleh hasil kali penyebutnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung banyaknya permutasi bertipe (3, 2) di S₅ dan bertipe (2, 2, 1) di S₅ dengan rumus umum. Langkah 1: Untuk tipe (3, 2) (c₂ = 1, c₃ = 1), penyebutnya adalah (2¹·1!)·(3¹·1!) = 2·3 = 6, sehingga jumlahnya 5! / 6 = 120 / 6 = 20. Langkah 2: Untuk tipe (2, 2, 1) (c₁ = 1, c₂ = 2), penyebutnya adalah (1¹·1!)·(2²·2!) = 1·8 = 8, sehingga jumlahnya 5! / 8 = 120 / 8 = 15. Hasil akhir: Di S₅ terdapat 20 unsur bertipe (3, 2) dan 15 unsur bertipe (2, 2, 1). Verifikasi: Cek tipe (3, 2) secara langsung: C(5, 3)·2! · C(2, 2)·1! = 10·2·1 = 20. Latihan: Hitung banyaknya permutasi bertipe (3, 3) dan bertipe (4, 2) di dalam S₆.</p>

<h4>Batas Cakupan</h4>
<p>Rumus ini menghitung ukuran kelas konjugasi di Sₙ; di dalam Aₙ, satu kelas bertipe tertentu terkadang terbelah dua seperti dijelaskan pada Bab 17E.</p>

<h4>Keterkaitan</h4>
<p>Rumus pencacahan tertutup ini digunakan pada subbab E untuk memverifikasi keseluruhan Sₙ dan pada Bab 17 untuk menganalisis kelas konjugasi. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>E. Konsistensi seluruh tipe</h3></summary>

<p><strong>Catatan:</strong> Penjumlahan banyaknya permutasi di semua partisi bilangan n harus selalu tepat sama dengan |Sₙ| = n!.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu memverifikasi kelengkapan pencacahan partisi Sₙ dengan menjumlahkan ukuran semua tipe siklusnya dan mencocokkannya dengan n!.</p>

<h4>Poin bahasan</h4>
<p>Karena tipe siklus mendefinisikan partisi lengkap atas seluruh grup Sₙ, tidak ada unsur yang terlewat atau terhitung ganda. Menjumlahkan hasil rumus subbab D untuk semua partisi bilangan bulat n merupakan uji konsistensi diri yang sangat ampuh untuk mendeteksi partisi yang terlupa atau salah hitung.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap n ≥ 1, ∑_{λ ⊢ n} |Kelas(λ)| = n!, di mana penjumlahan berjalan atas semua partisi λ dari n.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan semua partisi dari n dari yang panjang bagiannya terbesar hingga (1, 1, …, 1), hitung jumlah unsur tiap partisi dengan rumus subbab D, lalu jumlahkan totalnya dan cocokkan dengan n!.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Verifikasi konsistensi seluruh tipe siklus pada S₄ (|S₄| = 24) dan S₅ (|S₅| = 120). Langkah 1: Kelima partisi 4 dan jumlahnya di S₄: (1,1,1,1) → 24/(1⁴·4!) = 1; (2,1,1) → 24/(2¹·1!·1²·2!) = 6; (2,2) → 24/(2²·2!) = 3; (3,1) → 24/(3¹·1!·1¹·1!) = 8; (4) → 24/4 = 6. Total = 1 + 6 + 3 + 8 + 6 = 24 = 4!. Langkah 2: Ketujuh partisi 5 di S₅: (1⁵) → 1; (2,1³) → 10; (2²,1) → 15; (3,1²) → 20; (3,2) → 20; (4,1) → 30; (5) → 24. Total = 1 + 10 + 15 + 20 + 20 + 30 + 24 = 120 = 5!. Hasil akhir: Kedua penjumlahan tepat cocok dengan 4! = 24 dan 5! = 120. Verifikasi: Pada S₅, permutasi genap adalah (1⁵) + (2²,1) + (3,1²) + (5) = 1 + 15 + 20 + 24 = 60 = |A₅|. Latihan: Daftarkan seluruh 11 partisi dari S₆, hitung ukuran masing-masing tipe, dan pastikan jumlahnya 720.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 16 dengan validasi penuh atas partisi Sₙ sebelum menghubungkan tipe siklus dengan konjugasi di Bab 17.</p>

<h4>Keterkaitan</h4>
<p>Identitas penjumlahan ∑ |Kelas(λ)| = n! ini menjadi fondasi persamaan kelas Sₙ pada Bab 17 dan Buku 15. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

</details>

<details>
<summary><h2>Bab 17: Pelabelan ulang dan konjugasi konkret</h2></summary>

<p><strong>Catatan:</strong> Konjugasi di Sₙ bekerja secara langsung sebagai penggantian nama setiap label dalam dekomposisi siklusnya.</p>

<details>
<summary><h3>A. Mengganti label siklus</h3></summary>

<p><strong>Catatan:</strong> Hasil konjugasi τστ⁻¹ diperoleh seketika dengan mengganti setiap label aᵢ di dalam siklus σ menjadi τ(aᵢ).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung konjugasi τστ⁻¹ di Sₙ secara langsung melalui aturan pelabelan ulang tanpa melakukan perkalian tiga faktor penuh.</p>

<h4>Poin bahasan</h4>
<p>Jika permutasi σ memindahkan aᵢ ke aⱼ, maka τστ⁻¹ memetakan τ(aᵢ) ke τ(aⱼ) karena τ⁻¹ mengembalikan τ(aᵢ) ke aᵢ, σ memindahkannya ke aⱼ, lalu τ membawanya ke τ(aⱼ). Oleh sebab itu, struktur panah siklus tidak berubah sama sekali—hanya angka-angka di dalam tanda kurung yang diganti oleh citranya di bawah τ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Aturan Pelabelan Ulang: Jika σ = (a₁ a₂ … aₖ)(b₁ … bₘ)… dan τ ∈ Sₙ, maka τστ⁻¹ = (τ(a₁) τ(a₂) … τ(aₖ))(τ(b₁) … τ(bₘ))….</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis siklus-siklus σ, lalu ganti setiap angka x di dalam kurung σ dengan τ(x); biarkan susunan tanda kurung tetap persis sama.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Hitung konjugasi τστ⁻¹ di S₄ untuk σ = (1 2 3) dan τ = (1 4). Langkah 1: Terapkan aturan pelabelan ulang dengan mengganti setiap label x di σ menjadi τ(x): τ(1) = 4, τ(2) = 2, τ(3) = 3. Langkah 2: Substitusi ke dalam (1 2 3) memberi (4 2 3), yang berotasi baku menjadi (2 3 4). Hasil akhir: (1 4)(1 2 3)(1 4)⁻¹ = (2 3 4). Verifikasi: Hitung langsung kanan dahulu pada (1 4)(1 2 3)(1 4): 1 ↦ 4 ↦ 4 ↦ 1, 2 ↦ 2 ↦ 3 ↦ 3, 3 ↦ 3 ↦ 1 ↦ 4, 4 ↦ 1 ↦ 2 ↦ 2, tepat sama dengan (2 3 4). Latihan: Hitung τστ⁻¹ untuk σ = (1 3)(2 4 5) dan τ = (1 2 5) di S₅ menggunakan pelabelan ulang dan verifikasi satu label.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan fokus pada mekanika konjugasi konkret di Sₙ; teori abstrak aksi konjugasi grup secara umum dipelajari di Buku 15.</p>

<h4>Keterkaitan</h4>
<p>Aturan pelabelan ulang ini menjadi bukti seketika bahwa tipe siklus terpelihara oleh konjugasi pada subbab B. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>B. Cycle type terpelihara</h3></summary>

<p><strong>Catatan:</strong> Konjugasi mempertahankan panjang setiap siklus, sehingga dua permutasi dengan tipe siklus berbeda mustahil konjugat di Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa konjugasi τστ⁻¹ selalu memiliki tipe siklus, orde, dan tanda yang sama dengan σ.</p>

<h4>Poin bahasan</h4>
<p>Karena aturan pelabelan ulang hanya mengganti tiap angka aᵢ dengan τ(aᵢ) secara bijektif tanpa memutus atau menggabungkan tanda kurung, jumlah siklus dan panjang setiap siklus tetap identik. Akibat langsungnya, jika dua permutasi memiliki tipe siklus berbeda, tidak mungkin ada τ ∈ Sₙ yang mengonjugasikan satu ke yang lain.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk semua σ, τ ∈ Sₙ, permutasi τστ⁻¹ memiliki tipe siklus yang persis sama dengan σ (akibatnya ord(τστ⁻¹) = ord(σ) dan sgn(τστ⁻¹) = sgn(σ)).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membuktikan dua permutasi σ dan π tidak konjugat di Sₙ, bandingkan tipe siklus keduanya; jika berbeda, langsung simpulkan bukan konjugat.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan bahwa transposisi (1 2) dan 3-siklus (1 2 3) tidak konjugat di S₄, demikian juga (1 2)(3 4) dan (1 2) di S₄. Langkah 1: Di S₄, tipe siklus (1 2) adalah (2, 1, 1), sedangkan tipe siklus (1 2 3) adalah (3, 1); keduanya berbeda. Langkah 2: Tipe siklus (1 2)(3 4) adalah (2, 2), yang meskipun sama-sama berorde 2 dengan (1 2), berbeda tipe siklusnya dari (2, 1, 1). Hasil akhir: Tidak ada τ ∈ S₄ sehingga τ(1 2)τ⁻¹ = (1 2 3) ataupun τ(1 2)τ⁻¹ = (1 2)(3 4). Verifikasi: Selain berbeda tipe, (1 2) dan (1 2 3) juga berbeda orde (2 ≠ 3) dan berbeda tanda (−1 ≠ +1). Latihan: Tentukan apakah (1 2 3 4) dan (1 2)(3 4) konjugat di S₄ dan jelaskan dua alasan singkat.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini membahas arah perlu (konjugat ⇒ tipe sama); arah sebaliknya di Sₙ dibuktikan pada subbab C.</p>

<h4>Keterkaitan</h4>
<p>Invariansi tipe siklus di bawah konjugasi ini menjadi alasan mengapa V₄ tetap normal di A₄ (Bab 15E) dan mengantar bukti konversnya di subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>C. Tipe sama memberi relabeling</h3></summary>

<p><strong>Catatan:</strong> Dua permutasi di Sₙ adalah konjugat di Sₙ jika dan hanya jika keduanya memiliki tipe siklus yang sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mengonstruksi permutasi pengonjugasi τ ∈ Sₙ secara eksplisit yang membawa σ₁ menjadi σ₂ ketika tipe siklusnya sama.</p>

<h4>Poin bahasan</h4>
<p>Apabila σ₁ dan σ₂ memiliki tipe siklus sama, kita dapat menyejajarkan siklus-siklus keduanya berurutan menurut panjangnya (termasuk 1-siklus). Dengan mendefinisikan τ untuk memetakan tiap label di σ₁ ke label pada posisi bersesuaian di σ₂, aturan pelabelan ulang otomatis menjamin τσ₁τ⁻¹ = σ₂.</p>

<h4>Definisi &amp; notasi</h4>
<p>Teorema: Dua unsur σ₁, σ₂ ∈ Sₙ konjugat dalam Sₙ jika dan hanya jika keduanya mempunyai tipe siklus yang sama.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tulis dekomposisi siklus lengkap σ₁ dan σ₂ secara sejajar menurut panjang siklus yang sama (sertakan 1-siklus!), lalu baca pemetaan τ dari atas ke bawah.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Temukan τ ∈ S₄ sehingga τσ₁τ⁻¹ = σ₂ untuk σ₁ = (1 2)(3 4) dan σ₂ = (1 3)(2 4). Langkah 1: Sejajarkan kedua dekomposisi (keduanya bertipe (2, 2)): baris atas σ₁ = (1 2)(3 4) dan baris bawah σ₂ = (1 3)(2 4). Langkah 2: Baca pemetaan vertikal posisi ke posisi: 1 ↦ 1, 2 ↦ 3, 3 ↦ 2, 4 ↦ 4, yang memberikan transposisi τ = (2 3). Hasil akhir: τ = (2 3) memenuhi (2 3)(1 2)(3 4)(2 3)⁻¹ = (1 3)(2 4). Verifikasi: Pelabelan ulang oleh τ = (2 3) mengganti 2 ↔ 3 di (1 2)(3 4) menjadi (1 3)(2 4) secara tepat. Latihan: Temukan satu permutasi τ ∈ S₅ sehingga τ(1 3 4)(2 5)τ⁻¹ = (2 1 5)(3 4).</p>

<h4>Batas Cakupan</h4>
<p>Konstruksi τ ini selalu berhasil di dalam grup penuh Sₙ; apabila τ dibatasi harus berada di dalam Aₙ, syarat tambahannya dibahas pada subbab E.</p>

<h4>Keterkaitan</h4>
<p>Kriteria konjugasi berbasis tipe siklus ini melengkapi Bab 16 dengan makna aljabar bahwa setiap tipe siklus adalah tepat satu kelas konjugasi di Sₙ. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>D. Invers memiliki tipe sama</h3></summary>

<p><strong>Catatan:</strong> Setiap permutasi dan inversnya memiliki tipe siklus yang persis sama, sehingga σ selalu konjugat dengan σ⁻¹ di Sₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membuktikan bahwa σ⁻¹ memiliki tipe siklus sama dengan σ dan mengonstruksi τ ∈ Sₙ sehingga τστ⁻¹ = σ⁻¹.</p>

<h4>Poin bahasan</h4>
<p>Mengambil invers dari produk siklus saling lepas cukup membalik urutan di dalam tiap siklus (Bab 9D) tanpa mengubah panjang siklus mana pun. Karena tipe siklus σ dan σ⁻¹ selalu identik, subbab C langsung menjamin bahwa setiap permutasi di Sₙ selalu konjugat dengan inversnya sendiri.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap σ ∈ Sₙ, tipe siklus σ⁻¹ sama dengan tipe siklus σ, sehingga terdapat τ ∈ Sₙ dengan τστ⁻¹ = σ⁻¹.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uraikan σ ke siklus saling lepas, balikkan urutan tiap siklus untuk memperoleh σ⁻¹, lalu sejajarkan σ dengan σ⁻¹ sesuai subbab C untuk mendapatkan τ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tunjukkan bahwa σ = (1 2 3 4 5) ∈ S₅ dan inversnya σ⁻¹ = (1 5 4 3 2) bertipe sama, lalu cari τ ∈ S₅ dengan τστ⁻¹ = σ⁻¹. Langkah 1: Keduanya adalah 5-siklus sehingga bertipe (5). Langkah 2: Sejajarkan (1 2 3 4 5) dengan (1 5 4 3 2): 1 ↦ 1, 2 ↦ 5, 3 ↦ 4, 4 ↦ 3, 5 ↦ 2, yang membentuk τ = (2 5)(3 4). Hasil akhir: σ dan σ⁻¹ bertipe (5) dan dihubungkan oleh τ = (2 5)(3 4). Verifikasi: Pelabelan ulang (1 2 3 4 5) oleh τ = (2 5)(3 4) menghasilkan (1 5 4 3 2) = σ⁻¹. Latihan: Cari satu permutasi τ ∈ S₄ sehingga τ(1 2 3)τ⁻¹ = (1 2 3)⁻¹ = (1 3 2).</p>

<h4>Batas Cakupan</h4>
<p>Fakta bahwa σ selalu konjugat dengan σ⁻¹ berlaku di Sₙ, tetapi belum tentu berlaku di dalam Aₙ (contohnya 3-siklus di A₃ atau A₄).</p>

<h4>Keterkaitan</h4>
<p>Sifat simetri invers ini memperlihatkan kekhasan grup simetri Sₙ dan menyiapkan peringatan penting mengenai Aₙ pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>E. Tipe dalam subgroup alternating</h3></summary>

<p><strong>Catatan:</strong> Satu tipe siklus permutasi genap di Sₙ dapat terpecah menjadi dua kelas konjugasi terpisah di dalam Aₙ.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menjelaskan mengapa tipe siklus sama belum tentu konjugat di dalam Aₙ dengan menggunakan 3-siklus di A₄ sebagai contoh tandingan.</p>

<h4>Poin bahasan</h4>
<p>Di dalam Sₙ, konjugasi bebas memakai pengonjugasi τ baik genap maupun ganjil. Namun, di dalam Aₙ kita hanya boleh mengonjugasikan dengan unsur τ ∈ Aₙ (permutasi genap); jika suatu permutasi σ hanya komutatif dengan permutasi genap (tidak ada permutasi ganjil yang mengomutatikannya), maka kelas konjugasinya di Sₙ akan terbelah menjadi dua kelas terpisah di Aₙ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dua unsur bertipe siklus sama di Aₙ belum tentu konjugat di dalam Aₙ. Pemecahan kelas terjadi tepat ketika tidak ada permutasi ganjil yang komutatif dengan σ (ekuivalen: semua panjang siklusnya ganjil dan berbeda).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk menguji apakah σ₁ dan σ₂ konjugat di Aₙ, cari satu τ ∈ Sₙ dengan τσ₁τ⁻¹ = σ₂; jika τ ganjil, periksa apakah ada permutasi ganjil γ yang komutatif dengan σ₁ (lalu pakai τγ ∈ Aₙ); jika tidak ada, keduanya tidak konjugat di Aₙ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Buktikan bahwa (1 2 3) dan (1 3 2) bertipe sama di A₄ tetapi tidak konjugat di dalam A₄. Langkah 1: Setiap τ ∈ S₄ yang membawa (1 2 3) ke (1 3 2) harus memetakan {1, 2, 3} ke {1, 2, 3} dan 4 ke 4, dengan τ = (2 3), (1 2), atau (1 3) (ketiganya adalah transposisi, bertanda −1). Langkah 2: Tidak ada permutasi genap τ ∈ A₄ yang membawa (1 2 3) ke (1 3 2), karena semua τ yang komutatif dengan (1 2 3) adalah pangkat-pangkat (1 2 3) yang semuanya genap. Hasil akhir: Kelas konjugasi 8 buah 3-siklus di S₄ terbelah menjadi dua kelas berukuran 4 di A₄, yaitu kelas (1 2 3) dan kelas (1 3 2). Verifikasi: Di S₄ ada 8 buah 3-siklus, sedangkan di A₄ hanya 4 unsur A₄ yang konjugat dengan (1 2 3) karena ukuran sentralisernya di A₄ adalah 3 (yaitu ⟨(1 2 3)⟩), sehingga ukuran kelas konjugasinya adalah 12/3 = 4. Latihan: Periksa apakah (1 2 3 4 5) dan (1 5 4 3 2) konjugat di dalam A₅.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup Bab 17 dengan peringatan batas antara Sₙ dan Aₙ; rumus ukuran sentraliser lengkap dibahas di Buku 15.</p>

<h4>Keterkaitan</h4>
<p>Peringatan pemecahan kelas di Aₙ ini melengkapi analisis Bab 16–17 dan menyiapkan penggunaan invarian secara hati-hati pada Bab 18. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §4.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

</details>

<details>
<summary><h2>Bab 18: Invariant orde dan tanda sebagai alat keputusan</h2></summary>

<p><strong>Catatan:</strong> Orde, tanda, dan tipe siklus adalah tiga invarian berbeda yang saling melengkapi untuk menyaring atau membangun permutasi.</p>

<details>
<summary><h3>A. Sama orde berbeda tipe</h3></summary>

<p><strong>Catatan:</strong> Orde yang sama tidak memaksa tipe siklus sama ataupun tanda yang sama.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu membedakan dua permutasi yang berorde sama tetapi memiliki tipe siklus dan paritas berbeda di Sₙ.</p>

<h4>Poin bahasan</h4>
<p>Orde permutasi hanya bergantung pada lcm dari panjang siklus-siklusnya, bukan pada jumlah pengulangan siklus atau titik tetapnya. Akibatnya, dua permutasi dapat memiliki orde tepat sama (misalnya sama-sama orde 2 atau orde 6) meskipun tipe siklus dan tandanya berlainan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(σ) = ord(π), belum tentu tipe siklus σ sama dengan tipe siklus π, dan belum tentu sgn(σ) = sgn(π).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan dekomposisi siklus lengkap keduanya untuk membedakan tipe siklus dan hitung tanda masing-masing dengan (−1)^∑(kᵢ−1).</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan σ = (1 2) dan π = (1 2)(3 4) di S₆ dalam hal orde, tipe siklus, dan tanda. Langkah 1: Hitung orde: ord(σ) = 2 dan ord(π) = lcm(2, 2) = 2, sehingga keduanya berorde 2. Langkah 2: Tipe siklus σ di S₆ adalah (2, 1, 1, 1, 1) dengan sgn(σ) = −1 (ganjil), sedangkan tipe siklus π adalah (2, 2, 1, 1) dengan sgn(π) = (−1)·(−1) = +1 (genap). Hasil akhir: σ dan π sama-sama berorde 2, tetapi berbeda tipe siklus dan berbeda tanda (π ∈ A₆, sedangkan σ ∉ A₆). Verifikasi: (1 2)² = ε dan ((1 2)(3 4))² = ε, tetapi jumlah titik tetapnya masing-masing 4 dan 2. Latihan: Berikan contoh dua permutasi di S₆ yang sama-sama berorde 3 tetapi berbeda tipe siklus.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan fokus pada ketidakcukupannya orde untuk menentukan tipe/tanda; kasus khusus di mana orde menentukan tipe unik (seperti orde 5 di S₅) menjadi bagian latihan.</p>

<h4>Keterkaitan</h4>
<p>Pemisahan antara orde dan tipe siklus ini dipakai langsung pada subbab C saat mencari semua tipe siklus untuk orde target. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

<details>
<summary><h3>B. Sama tanda berbeda orde</h3></summary>

<p><strong>Catatan:</strong> Tanda yang sama hanya mengelompokkan paritas tanpa membatasi orde atau panjang siklusnya.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menunjukkan bahwa dua permutasi dengan tanda sama dapat memiliki orde berbeda jauh di dalam Sₙ atau Aₙ.</p>

<h4>Poin bahasan</h4>
<p>Fungsi tanda sgn hanya bernilai +1 atau −1, sehingga membagi grup Sₙ menjadi dua himpunan besar saja. Di dalam himpunan bertanda +1 (Aₙ), terdapat identitas berorde 1, produk transposisi berorde 2, 3-siklus berorde 3, hingga kombinasi berorde jauh lebih tinggi.</p>

<h4>Definisi &amp; notasi</h4>
<p>Kesamaan sgn(σ) = sgn(π) tidak menyiratkan ord(σ) = ord(π) maupun kesamaan tipe siklus.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Untuk membedakan unsur bertanda sama, hitung dekomposisi siklus saling lepas masing-masing lalu gunakan rumus lcm untuk ordenya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Bandingkan tanda dan orde dari ε, α = (1 2 3), dan β = (1 2 3)(4 5)(6 7) di dalam A₇. Langkah 1: Hitung tanda: sgn(ε) = +1, sgn(α) = (−1)³⁻¹ = +1, dan sgn(β) = (+1)(−1)(−1) = +1, jadi ketiganya anggota A₇. Langkah 2: Hitung orde: ord(ε) = 1, ord(α) = 3, dan ord(β) = lcm(3, 2, 2) = 6. Hasil akhir: Ketiganya bertanda +1 (sama-sama genap), tetapi memiliki orde berbeda (1, 3, dan 6). Verifikasi: α³ = ε sedangkan β³ = (4 5)(6 7) ≠ ε dan β⁶ = ε. Latihan: Berikan contoh dua permutasi ganjil di S₆ (bertanda −1) yang memiliki orde berbeda.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini mempertegas bahwa tanda tidak menentukan orde, melengkapi kebalikannya pada subbab A.</p>

<h4>Keterkaitan</h4>
<p>Pemahaman keterbatasan masing-masing invarian ini mengantar pada strategi penggabungan syarat di subbab C dan D. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5; Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1.</p>

</details>

<details>
<summary><h3>C. Mencari tipe dari orde target</h3></summary>

<p><strong>Catatan:</strong> Untuk mencari permutasi berorde target m di Sₙ, pecah m ke pangkat prima yang jumlahnya tidak melebihi n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menemukan semua tipe siklus di Sₙ yang menghasilkan orde target m dengan membatasi jumlah panjang siklusnya ≤ n.</p>

<h4>Poin bahasan</h4>
<p>Masalah terbalik yang sering muncul adalah mencari unsur berorde tertentu di Sₙ atau Aₙ. Dengan memfaktorkan m menjadi pangkat-pangkat prima berbeda dan menguji partisi n yang kelipatan persekutuan terkecilnya tepat m, kita dapat mendaftarkan semua kandidat tipe siklus yang sah secara sistematis.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk target orde m di Sₙ, cari semua partisi (k₁, …, kᵣ) dengan ∑ kᵢ = n sehingga lcm(k₁, …, kᵣ) = m.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Faktorkan m ke pangkat prima saling koprima; alokasikan panjang siklus yang mencukupi tiap faktor pangkat prima tersebut, lalu isi sisa label dengan titik tetap atau siklus pembagi m lainnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Cari semua tipe siklus permutasi berorde 6 di dalam S₅, dan tentukan paritasnya. Langkah 1: Karena 6 = 2·3, untuk mendapat lcm = 6 dibutuhkan panjang siklus kelipatan 2 dan kelipatan 3 (atau panjang 6 yang mustahil di S₅). Dengan batas jumlah label 5, satu-satunya cara adalah satu 3-siklus dan satu 2-siklus. Langkah 2: Tipe siklus tersebut adalah (3, 2) (jumlah 3 + 2 = 5 ≤ 5), dan tandanya sgn = (+1)(−1) = −1 (ganjil). Hasil akhir: Di S₅ hanya ada satu tipe siklus berorde 6, yakni (3, 2), dan seluruhnya bertanda negatif (tidak ada di A₅). Verifikasi: Jumlah unsur berorde 6 di S₅ tepat sama dengan jumlah tipe (3, 2), yaitu 20 (Bab 16D). Latihan: Cari semua tipe siklus berorde 6 di dalam S₆ dan tentukan mana yang masuk ke A₆.</p>

<h4>Batas Cakupan</h4>
<p>Metode ini memanfaatkan syarat perlu dari Bab 12E untuk menyaring tipe secara lengkap dalam grup simetri kecil hingga menengah.</p>

<h4>Keterkaitan</h4>
<p>Pencarian tipe dari orde target ini langsung dipadukan dengan syarat paritas dan dukungan label pada subbab D. Rujukan: Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §1.3.</p>

</details>

<details>
<summary><h3>D. Menggabungkan syarat paritas dan dukungan</h3></summary>

<p><strong>Catatan:</strong> Menggabungkan orde target, tanda (+1 atau −1), dan batas dukungan label mempersempit kandidat permutasi dengan tajam.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyelesaikan soal keberadaan permutasi yang harus memenuhi syarat orde, keanggotaan di Aₙ, dan jumlah label aktif secara bersamaan.</p>

<h4>Poin bahasan</h4>
<p>Banyak soal struktur permutasi memadukan tiga pembatas sekaligus: misalnya harus berada di Aₙ (tanda +1), memiliki orde tertentu, dan hanya menggerakkan paling banyak k label (dukungan). Memeriksa tanda setiap tipe siklus terlebih dahulu sering langsung mengeliminasi kandidat sebelum konstruksi dilakukan.</p>

<h4>Definisi &amp; notasi</h4>
<p>Dukungan (support) dari σ ∈ Sₙ adalah himpunan {i : σ(i) ≠ i}. Setiap kendala: (1) ukuran dukungan ≤ n, (2) lcm panjang siklus = target orde, dan (3) sgn(σ) = +1 (untuk Aₙ) harus dipenuhi serempak.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Daftarkan tipe siklus yang memenuhi target orde dan ukuran dukungan, lalu hitung sgn untuk menyaring tipe yang cocok dengan syarat paritas.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan apakah di A₅ terdapat unsur berorde 4, dan apakah di A₆ terdapat unsur berorde 6. Langkah 1: Untuk orde 4 di S₅, satu-satunya tipe siklus yang memuat 4-siklus adalah (4, 1) (dengan tanda (−1)³ = −1 ∉ A₅), sedangkan tipe lain berorde ≤ 3 atau ≥ 5; khususnya tipe (2, 2, 1) hanya berorde 2. Jadi tidak ada unsur berorde 4 di A₅. Langkah 2: Untuk orde 6 di S₆, tipe (3, 2, 1) bertanda −1 ∉ A₆, sedangkan tipe (6) bertanda −1 ∉ A₆; tidak ada ruang untuk (3, 2, 2) karena 3 + 2 + 2 = 7 &gt; 6. Hasil akhir: Baik orde 4 di A₅ maupun orde 6 di A₆ tidak ada (keduanya mustahil karena melanggar paritas + dukungan). Verifikasi: Pada A₅, orde unsur yang ada hanyalah 1, 2, 3, dan 5; pada A₆ baru muncul orde 4 melalui tipe (4, 2) yang bertanda (−1)(−1) = +1. Latihan: Tentukan orde maksimum unsur di dalam A₆ dan berikan satu contoh permutasinya.</p>

<h4>Batas Cakupan</h4>
<p>Analisis kendala gabungan ini berhenti pada pencirian unsur tunggal; struktur subgrup penuh di Aₙ dipelajari di Buku 16.</p>

<h4>Keterkaitan</h4>
<p>Keterampilan menyaring kendala paritas, orde, dan dukungan ini dirangkum dalam pembuatan sertifikat lengkap permutasi pada subbab E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §3.5.</p>

</details>

<details>
<summary><h3>E. Sertifikat akhir permutasi</h3></summary>

<p><strong>Catatan:</strong> Sertifikat lengkap satu permutasi memuat dekomposisi saling lepas, tipe, orde, pangkat utama, dan tandanya secara konsisten.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menyusun verifikasi lengkap (sertifikat) bagi satu permutasi σ ∈ Sₙ yang mencakup tipe siklus, orde, tanda, invers, dan pangkat pentingnya.</p>

<h4>Poin bahasan</h4>
<p>Sebagai penutup kajian sifat struktural permutasi, pembaca dilatih menyusun ringkasan terpadu atas satu objek permutasi tunggal. Setiap komponen sertifikat saling menguji satu sama lain: tipe siklus mengunci orde dan tanda, sedangkan pangkat ke-ord(σ) wajib kembali ke identitas.</p>

<h4>Definisi &amp; notasi</h4>
<p>Sertifikat permutasi σ ∈ Sₙ mencakup: (1) dekomposisi siklus saling lepas, (2) tipe siklus dengan jumlah n, (3) ord(σ), (4) sgn(σ) dan keanggotaan Aₙ, serta (5) σ⁻¹ dan pangkat σᵐ.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Sederhanakan σ ke siklus saling lepas terlebih dahulu, lalu turunkan tipe siklus, lcm orde, tanda (−1)^∑(kᵢ−1), invers dengan membalik siklus, dan pangkat σᵐ per faktor.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Susun sertifikat lengkap untuk σ = (1 2 3 4 5)(6 7) di dalam S₇ (menggunakan rumus Bab 12A, 12D, dan 14D). Langkah 1: Siklus sudah saling lepas dengan panjang 5 dan 2 (jumlah 5 + 2 = 7), sehingga tipe siklusnya (5, 2), ord(σ) = lcm(5, 2) = 10, dan sgn(σ) = (−1)⁴·(−1)¹ = −1 (ganjil, σ ∉ A₇). Langkah 2: Inversnya σ⁻¹ = (1 5 4 3 2)(6 7); pangkat pentingnya adalah σ² = (1 3 5 2 4) (berorde 5, genap) dan σ⁵ = (6 7) (berorde 2, ganjil). Hasil akhir: σ ∈ S₇ \ A₇ berorde 10, tipe (5, 2), dengan σ² = (1 3 5 2 4) dan σ⁵ = (6 7). Verifikasi: σ¹⁰ = (σ⁵)² = (6 7)² = ε, dan ord(σ²) = 10/gcd(10, 2) = 5. Latihan: Susun sertifikat lengkap untuk τ = (1 4 2)(3 5 6 7) di dalam S₈.</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini merupakan sintesis seluruh teknik Bab 11–18 pada satu objek permutasi sebelum digabungkan dengan teori grup siklik di Bab 19.</p>

<h4>Keterkaitan</h4>
<p>Format sertifikat ini melatih ketelitian verifikasi silang yang akan digunakan untuk mengevaluasi dan mendiagnosis klaim pada Bab 19E. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 5.</p>

</details>

</details>

<details>
<summary><h2>Bab 19: Pemecahan masalah siklik dan permutasi terpadu</h2></summary>

<p><strong>Catatan:</strong> Subgrup yang dibangkitkan oleh satu permutasi ⟨σ⟩ adalah grup siklik berorde ord(σ), sehingga seluruh teorema Bab 1–7 langsung berlaku.</p>

<details>
<summary><h3>A. Subgrup dari satu permutasi</h3></summary>

<p><strong>Catatan:</strong> Subgrup ⟨σ⟩ di dalam Sₙ merupakan grup siklik berhingga yang ordenya tepat sama dengan ord(σ).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan orde subgrup ⟨σ⟩ dan mendaftarkan seluruh anggotanya dengan menggabungkan rumus orde permutasi dan sifat grup siklik.</p>

<h4>Poin bahasan</h4>
<p>Meskipun Sₙ secara keseluruhan tidak siklik untuk n ≥ 3, setiap unsur tunggal σ ∈ Sₙ selalu membangkitkan subgrup siklik ⟨σ⟩ ≤ Sₙ. Berbekal orde m = ord(σ) dari rumus lcm (Bab 12A), kita langsung mengetahui bahwa ⟨σ⟩ = {ε, σ, σ², …, σᵐ⁻¹} berisi tepat m unsur berbeda.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk setiap σ ∈ Sₙ dengan ord(σ) = m, himpunan ⟨σ⟩ = {σᵏ : 0 ≤ k &lt; m} adalah subgrup siklik dari Sₙ berorde m.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Uraikan σ menjadi siklus saling lepas, hitung m = ord(σ) = lcm(k₁, …, kᵣ), lalu pangkatkan σ dari k = 0 hingga m − 1 secara terpisah pada tiap siklusnya.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Tentukan orde dan daftarkan seluruh anggota subgrup siklik ⟨σ⟩ untuk σ = (1 2)(3 4 5) di S₅. Langkah 1: Kedua siklus saling lepas berpanjang 2 dan 3, sehingga ord(σ) = lcm(2, 3) = 6 dan |⟨σ⟩| = 6. Langkah 2: Hitung pangkatnya: σ⁰ = ε, σ¹ = (1 2)(3 4 5), σ² = (3 5 4), σ³ = (1 2), σ⁴ = (3 4 5), dan σ⁵ = (1 2)(3 5 4). Hasil akhir: ⟨σ⟩ berorde 6 dengan keenam unsur tersebut. Verifikasi: σ⁶ = (1 2)⁶(3 4 5)⁶ = ε·ε = ε, dan keenam permutasi di atas berbeda satu sama lain. Latihan: Tentukan orde ⟨τ⟩ dan daftarkan seluruh anggotanya untuk τ = (1 3)(2 4 5 6) di S₆.</p>

<h4>Batas Cakupan</h4>
<p>Pembahasan menghubungkan langsung Bab 1–2 (grup siklik) dengan Bab 11–12 (permutasi) tanpa memperkenalkan isomorfisma abstrak ke C₆ dari Buku 14.</p>

<h4>Keterkaitan</h4>
<p>Identifikasi bahwa ⟨σ⟩ ≅ grup siklik berorde ord(σ) ini menjadi dasar penentuan generator pada subbab B dan penyederhanaan pangkat pada subbab C. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1 dan §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4 dan Bab 5.</p>

</details>

<details>
<summary><h3>B. Generator pangkat suatu permutasi</h3></summary>

<p><strong>Catatan:</strong> Pangkat σᵏ membangkitkan subgrup siklik ⟨σ⟩ yang sama jika dan hanya jika gcd(ord(σ), k) = 1.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan semua pangkat σᵏ yang membangkitkan kembali seluruh subgrup ⟨σ⟩ untuk suatu permutasi σ ∈ Sₙ.</p>

<h4>Poin bahasan</h4>
<p>Setelah mengetahui bahwa ⟨σ⟩ adalah grup siklik berorde m = ord(σ), seluruh teori generator fungsi Euler dari Bab 4 berlaku tanpa perubahan sedikit pun. Unsur σᵏ membangkitkan seluruh ⟨σ⟩ jika dan hanya jika k koprima terhadap m, dan banyaknya generator ⟨σ⟩ tepat φ(m).</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(σ) = m, maka ⟨σᵏ⟩ = ⟨σ⟩ jika dan hanya jika gcd(m, k) = 1. Banyaknya generator ⟨σ⟩ adalah φ(m).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung m = ord(σ), lalu pilih semua 1 ≤ k &lt; m yang memenuhi gcd(m, k) = 1 untuk mendaftarkan generator σᵏ.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk permutasi σ = (1 2 3)(4 5 6 7) ∈ S₇ dengan ord(σ) = 12, tentukan semua pangkat σᵏ (0 ≤ k &lt; 12) yang juga membangkitkan ⟨σ⟩. Langkah 1: Karena |⟨σ⟩| = ord(σ) = 12, kriteria generator adalah gcd(12, k) = 1. Langkah 2: Bilangan bulat antara 0 dan 11 yang koprima dengan 12 adalah k = 1, 5, 7, 11 (sebanyak φ(12) = 4). Hasil akhir: Keempat generator ⟨σ⟩ adalah σ, σ⁵ = (1 3 2)(4 5 6 7), σ⁷ = (1 2 3)(4 7 6 5), dan σ¹¹ = (1 3 2)(4 7 6 5) = σ⁻¹. Verifikasi: Misalnya ord(σ⁵) = 12/gcd(12, 5) = 12, sedangkan ord(σ⁴) = 12/4 = 3 &lt; 12. Latihan: Untuk τ = (1 2 3 4 5)(6 7 8) ∈ S₈, hitung jumlah generator ⟨τ⟩ dan sebutkan eksponen k terkecil setelah 1 yang menjadi generator.</p>

<h4>Batas Cakupan</h4>
<p>Kriteria gcd(m, k) = 1 di sini mencari generator bagi subgrup ⟨σ⟩, bukan seluruh Sₙ (karena Sₙ untuk n ≥ 3 tidak siklik).</p>

<h4>Keterkaitan</h4>
<p>Subbab ini memadukan Bab 4A–C dengan Bab 12A dan menjadi pengantar bagi penyederhanaan pangkat besar pada subbab C. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3 dan §1.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4.</p>

</details>

<details>
<summary><h3>C. Pangkat sama melalui residu</h3></summary>

<p><strong>Catatan:</strong> Pangkat besar permutasi τᵐ langsung disederhanakan dengan mereduksi eksponen m modulo ord(τ).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menghitung pangkat tinggi permutasi seperti τ⁶³ atau τ⁻²³ dengan mereduksi eksponen modulo m = ord(τ).</p>

<h4>Poin bahasan</h4>
<p>Menghitung τ⁶³ dengan mengalikan τ berulang 63 kali tidak efisien dan rawan salah hitung. Karena ⟨τ⟩ berperiode m = ord(τ), pangkat τʳ dan τˢ sama tepat ketika r ≡ s (mod m) (Bab 2B), sehingga eksponen besar atau negatif cukup diganti dengan sisa pembagiannya oleh m.</p>

<h4>Definisi &amp; notasi</h4>
<p>Jika ord(τ) = m, maka τʳ = τˢ jika dan hanya jika r ≡ s (mod m); khususnya τʳ = τ^(r mod m).</p>

<h4>Rumus &amp; prosedur</h4>
<p>Hitung m = ord(τ) lewat lcm panjang siklus, cari r mod m ∈ {0, 1, …, m − 1}, lalu hitung τ^(r mod m) per siklus.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diketahui τ = (1 2 3 4)(5 6 7 8 9) ∈ S₉ dengan ord(τ) = lcm(4, 5) = 20; hitung τ⁶³ dan periksa apakah τ⁶³ = τ³. Langkah 1: Bagi 63 dengan 20: 63 = 3·20 + 3, sehingga 63 ≡ 3 (mod 20) dan τ⁶³ = (τ²⁰)³·τ³ = τ³. Langkah 2: Hitung τ³ per siklus: (1 2 3 4)³ = (1 4 3 2) dan (5 6 7 8 9)³ = (5 8 6 9 7). Hasil akhir: τ⁶³ = τ³ = (1 4 3 2)(5 8 6 9 7). Verifikasi: Selisih eksponen 63 − 3 = 60 habis dibagi 20, dan pada masing-masing siklus 63 ≡ 3 (mod 4) serta 63 ≡ 3 (mod 5). Latihan: Untuk π = (1 2 3 4 5)(6 7) ∈ S₇, hitung π⁴⁷ dan π⁻¹³.</p>

<h4>Batas Cakupan</h4>
<p>Reduksi eksponen modulo m berlaku untuk eksponen bulat sebarang, tetapi tidak menggantikan syarat bahwa siklus τ harus saling lepas saat menghitung m.</p>

<h4>Keterkaitan</h4>
<p>Teknik reduksi residu ini merupakan terapan langsung Bab 2B dan 2E pada objek permutasi dan digunakan dalam analisis subgrup pangkat pada subbab D. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1 dan §5.1; David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3.</p>

</details>

<details>
<summary><h3>D. Subgrup pangkat dan orde</h3></summary>

<p><strong>Catatan:</strong> Semua subgrup dari ⟨ρ⟩ beserta ordenya mengikuti Teorema Fundamental Grup Siklik (Bab 5).</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu menentukan orde dan struktur siklus dari subgrup ⟨ρᵏ⟩ untuk sebarang ρ ∈ Sₙ dan mengklasifikasikan semua subgrup dari ⟨ρ⟩.</p>

<h4>Poin bahasan</h4>
<p>Karena ⟨ρ⟩ adalah grup siklik berorde m = ord(ρ), ia memiliki tepat satu subgrup untuk tiap pembagi positif d dari m, yaitu ⟨ρᵐ/ᵈ⟩. Lebih jauh, menggabungkan ini dengan Bab 12D memungkinkan kita membaca bentuk siklus aktual pembangkit subgrup tersebut dan memeriksa apakah ia berada dalam Aₙ.</p>

<h4>Definisi &amp; notasi</h4>
<p>Untuk ρ ∈ Sₙ berorde m, subgrup ⟨ρᵏ⟩ berorde m / gcd(m, k). Untuk setiap d | m, satu-satunya subgrup ⟨ρ⟩ berorde d adalah ⟨ρᵐ/ᵈ⟩.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Tentukan m = ord(ρ), hitung orde ⟨ρᵏ⟩ sebagai m / gcd(m, k), dan hitung pangkat ρᵏ secara eksplisit pada tiap siklus jika bentuk siklusnya ditanyakan.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Untuk ρ = (1 2)(3 4 5 6 7 8) ∈ S₈ berorde lcm(2, 6) = 6, tentukan orde ⟨ρ²⟩, bentuk siklus pembangkitnya, dan jumlah semua subgrup ⟨ρ⟩. Langkah 1: Hitung ord(ρ²) = 6 / gcd(6, 2) = 6 / 2 = 3, sehingga |⟨ρ²⟩| = 3. Langkah 2: Hitung ρ² = (1 2)²(3 4 5 6 7 8)² = ε·(3 5 7)(4 6 8) = (3 5 7)(4 6 8), sehingga ⟨ρ²⟩ = {ε, (3 5 7)(4 6 8), (3 7 5)(4 8 6)} ⊆ A₈; adapun banyaknya subgrup ⟨ρ⟩ sama dengan banyaknya pembagi positif 6 (1, 2, 3, 6), yaitu 4 subgrup. Hasil akhir: ⟨ρ²⟩ = ⟨(3 5 7)(4 6 8)⟩ berorde 3, dan ⟨ρ⟩ memiliki 4 subgrup. Verifikasi: Pembangkit (3 5 7)(4 6 8) merupakan produk dua 3-siklus sehingga bertanda (+1)(+1) = +1 dan seluruh anggota ⟨ρ²⟩ masuk A₈. Latihan: Untuk τ = (1 2 3 4 5 6)(7 8) ∈ S₈, tentukan orde dan pembangkit subgrup tunggal berorde 2 dan berorde 3 di dalam ⟨τ⟩.</p>

<h4>Batas Cakupan</h4>
<p>Klasifikasi ini hanya mencakup subgrup yang berada di dalam ⟨ρ⟩, bukan seluruh subgrup dari Sₙ.</p>

<h4>Keterkaitan</h4>
<p>Sintesis antara Bab 5D–E (subgrup siklik) dan Bab 12D (pangkat permutasi) ini menjadi persiapan terakhir sebelum latihan diagnosis pada subbab E. Rujukan: David S. Dummit dan Richard M. Foote, <em>Abstract Algebra</em>, edisi ke-3 (2004), §2.3 dan §1.3; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4 dan Bab 5.</p>

</details>

<details>
<summary><h3>E. Menguji jawaban dengan label</h3></summary>

<p><strong>Catatan:</strong> Setiap klaim permutasi dapat diuji secara objektif dengan melacak aksi langsungnya pada label 1 sampai n.</p>

<p><strong>Brief:</strong></p>

<h4>Tujuan</h4>
<p>Pembaca mampu mendiagnosis dan memperbaiki klaim salah tentang orde, tanda, komposisi, atau pangkat permutasi dengan menguji perpindahan label secara konkret.</p>

<h4>Poin bahasan</h4>
<p>Kesalahan aljabar seperti mengira siklus bertumpang tindih komutatif, lupa urutan kanan dahulu, salah menghitung tanda siklus genap, atau keliru memakai n/k sebagai orde sering terjadi jika hanya mengandalkan hafalan rumus. Menguji klaim pada label konkret 1, 2, …, n dan mengecek silang dengan sertifikat Bab 18E selalu membongkar galat tersebut seketika.</p>

<h4>Definisi &amp; notasi</h4>
<p>Uji kebenaran klaim permutasi dilakukan melalui tiga cek silang: (1) pelacakan label 1..n untuk kesamaan fungsi, (2) dekomposisi saling lepas untuk orde lcm, dan (3) paritas ∑(kᵢ − 1) untuk tanda.</p>

<h4>Rumus &amp; prosedur</h4>
<p>Identifikasi rumus mana yang dilanggar oleh klaim yang salah, beri bukti penyangkal lewat pelacakan satu label atau satu sifat (orde/tanda), lalu hitung jawaban yang benar.</p>

<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Diagnosis klaim keliru (pengingat metode Bab 12A, 12D, dan 14D): "Permutasi α = (1 2 3)(2 4) di S₄ berorde lcm(3, 2) = 6 dan bertanda (−1)²·(−1)¹ = −1, sehingga α² berorde 3 dan α berada di S₄ \ A₄." Langkah 1: Tanda memang benar −1 karena α adalah produk 3-siklus (+1) dan 2-siklus (−1), tetapi rumus orde lcm(3, 2) = 6 salah diterapkan karena (1 2 3) dan (2 4) berbagi label 2 (tidak saling lepas!). Langkah 2: Sederhanakan kanan dahulu: 1 ↦ 1 ↦ 2, 2 ↦ 4 ↦ 4, 4 ↦ 2 ↦ 3, 3 ↦ 3 ↦ 1, sehingga α = (1 2 4 3) (sebuah 4-siklus). Hasil akhir: Orde sebenarnya adalah ord(α) = 4 (bukan 6) dan ord(α²) = 4/gcd(4, 2) = 2 (bukan 3), sedangkan sgn(α) = −1 tetap benar. Verifikasi: Hitung α² = (1 4)(2 3), dan (α²)² = ε, sedangkan α⁶ = α² ≠ ε. Latihan: Koreksi klaim berikut dengan pelacakan label dan rumus yang sah: "Dalam S₅, untuk σ = (1 2 3 4 5), subgrup ⟨σ²⟩ berorde 5/2 dan σ² ganjil."</p>

<h4>Batas Cakupan</h4>
<p>Subbab ini menutup seluruh Buku 13 dengan menguji ketelitian prosedural pada objek permutasi konkret sebelum melangkah ke homomorfisme dan grup hasil bagi di Buku 14.</p>

<h4>Keterkaitan</h4>
<p>Latihan diagnosis ini merangkum seluruh aturan Buku 13 (Bab 1–19) sebagai bekal siap pakai menuju Buku 14 tentang subgrup normal dan homomorfisme grup. Rujukan: Thomas W. Judson, <em>Abstract Algebra: Theory and Applications</em>, edisi 2024, §4.1 dan §5.1; Joseph A. Gallian, <em>Contemporary Abstract Algebra</em>, edisi ke-10 (2021), Bab 4 dan Bab 5.</p>

</details>

</details>
