<h1>Grup Abelian dan Pengantar Klasifikasi Grup Sederhana: Teorema Dasar dan Teorema Kunci</h1>

<h2>Daftar Bab Buku 16</h2>

<details>
<summary><h2>Bab 1: Produk langsung grup abelian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas produk langsung grup abelian melalui operasi koordinat, produk internal, orde unsur, eksponen, dan faktor trivial. Notasi Cₙ menyatakan grup siklik berorde n dengan operasi aditif.</p>

<details>
<summary><h3>A. Operasi koordinat</h3></summary>
<p><strong>Catatan:</strong> Produk langsung menggabungkan grup menjadi grup baru dengan operasi pada tiap koordinat. C₄ × C₂ memiliki delapan pasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami produk langsung berhingga, operasi koordinat, unsur netral, dan invers, serta menghitung orde produk dari banyaknya koordinat.</p>
<h4>Poin bahasan</h4><p>Untuk grup G dan H, produk langsung eksternal G × H adalah himpunan pasangan terurut (g,h), dengan g ∈ G dan h ∈ H. Operasi dilakukan terpisah pada tiap koordinat. Unsur netralnya adalah pasangan unsur netral, sedangkan invers diperoleh dengan mengambil invers di tiap grup. Untuk grup berhingga, banyak unsur produk adalah hasil kali banyak unsur faktor.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk (g₁,h₁),(g₂,h₂) ∈ G × H, tetapkan (g₁,h₁) · (g₂,h₂) = (g₁g₂,h₁h₂). Unsur netralnya (e_G,e_H), dan (g,h)⁻¹ = (g⁻¹,h⁻¹). Jika G dan H abelian, G × H juga abelian karena operasi pada tiap koordinat memenuhi sifat komutatif. Pada C₄ × C₂, koordinat pertama dijumlahkan modulo 4 dan koordinat kedua modulo 2.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk grup berhingga, |G × H| = |G||H|. Hitung operasi pada tiap koordinat, lalu gunakan sifat grup pada faktor. Asosiativitas mengikuti (g₁g₂)g₃ = g₁(g₂g₃) dan kesamaan serupa di H; unsur netral dan invers juga mengikuti rumus koordinat. Untuk beberapa faktor, terapkan prosedur yang sama pada tiap koordinat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₄ = {0,1,2,3} dan C₂ = {0,1}, sehingga C₄ × C₂ memiliki 4 · 2 = 8 pasangan. Misalnya, (3,1) + (2,1) = (1,0), sebab 3 + 2 ≡ 1 modulo 4 dan 1 + 1 ≡ 0 modulo 2. Invers (3,1) adalah (1,1). Hasil akhir: produk ini grup abelian berorde 8. Verifikasi: (0,0) adalah unsur netral dan setiap pasangan memiliki invers koordinat. Latihan: Hitung (2,1) + (3,1) dan tentukan invers (1,0).</p>
<h4>Batas Cakupan</h4><p>Bagian ini memperkenalkan produk dua grup dan contoh berhingga. Produk tak berhingga, topologi produk, dan klasifikasi umum grup abelian berhingga tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Operasi koordinat menjadi dasar untuk memahami faktor internal dan menghitung orde pada bagian berikutnya. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 8.</p>
</details>

<details>
<summary><h3>B. Produk internal</h3></summary>
<p><strong>Catatan:</strong> Produk internal menyatakan grup sebagai gabungan terstruktur dari subgrup di dalamnya. Dalam C₆, subgrup berorde 2 dan 3 menghasilkan produk internal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali syarat dasar produk internal dua subgrup dan menerapkannya pada C₆. Menghubungkan irisan trivial dan hasil kali orde dengan representasi unik.</p>
<h4>Poin bahasan</h4><p>Misalkan A dan B subgrup G. Jika A dan B normal, irisan A ∩ B adalah subgrup dan setiap unsur AB dapat ditulis sebagai ab. Jika A ∩ B = {e} serta AB = G, setiap unsur G mempunyai representasi unik sebagai hasil kali unsur A dan B; G disebut produk internal A dan B. Dalam grup abelian, semua subgrup normal, sehingga syarat normalitas otomatis terpenuhi.</p>
<h4>Definisi &amp; notasi</h4><p>Produk himpunan AB berarti {ab : a ∈ A, b ∈ B}. Untuk subgrup berhingga A dan B, |AB| = |A||B|/|A ∩ B|. Jika A ∩ B = {e}, maka |AB| = |A||B|; syarat AB = G lalu memberikan |G| = |A||B|. Dalam grup abelian, unsur A dan B saling komutatif, sehingga pemetaan A × B → G yang mengirim (a,b) ke ab merupakan homomorfisme.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan G = AB sebagai produk internal, periksa bahwa A dan B normal, A ∩ B = {e}, dan AB = G. Setelah irisan trivial terbukti, syarat terakhir dapat diperiksa dengan menunjukkan |A||B| = |G|. Jika ab = a′b′, maka a′⁻¹a = b′b⁻¹ berada di A ∩ B. Karena irisan itu {e}, diperoleh a = a′ dan b = b′, sehingga representasi unik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: tulis C₆ = ⟨1⟩ dengan penjumlahan modulo 6. Ambil A = ⟨3⟩ = {0,3} berorde 2 dan B = ⟨2⟩ = {0,2,4} berorde 3. Irisannya {0}, dan A + B memuat 2 · 3 = 6 unsur, sehingga A + B = C₆. Unsur 1 = 3 + 4, dengan 3 ∈ A dan 4 ∈ B. Hasil akhir: C₆ adalah produk internal A dan B, serta C₂ × C₃ ≅ C₆. Verifikasi: setiap unsur mempunyai representasi unik karena irisannya trivial. Latihan: Nyatakan 5 sebagai jumlah unsur A dan B.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas dua subgrup dan grup berhingga. Produk semid langsung, syarat komutativitas umum, dan produk keluarga subgrup yang lebih besar tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Produk internal menjembatani subgrup konkret dan produk langsung eksternal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 9.</p>
</details>

<details>
<summary><h3>C. Orde pasangan</h3></summary>
<p><strong>Catatan:</strong> Orde unsur dalam produk langsung ditentukan oleh orde koordinatnya. Pada C₄ × C₂, pasangan generator faktor berorde 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung orde pasangan dalam produk langsung grup berhingga dan memahami bahwa orde pasangan adalah kelipatan bersama terkecil orde koordinat.</p>
<h4>Poin bahasan</h4><p>Dalam notasi aditif, kelipatan k(g,h) adalah (kg,kh). Pasangan menjadi unsur netral tepat ketika kedua koordinat menjadi unsur netral secara bersamaan. Jadi, bilangan bulat positif terkecil yang mematikan pasangan adalah kelipatan bersama terkecil orde g dan orde h. Kesimpulan ini berlaku untuk dua grup dan meluas ke produk berhingga banyak faktor.</p>
<h4>Definisi &amp; notasi</h4><p>Orde unsur x, ditulis |x|, adalah bilangan bulat positif terkecil k dengan kx = 0 dalam notasi aditif. Untuk unsur berorde berhingga, ord(g,h) = lcm(ord(g),ord(h)), dengan lcm berarti kelipatan bersama terkecil. Jika satu koordinat unsur netral, ord(e,h) = ord(h). Orde setiap unsur membagi orde grup berhingga yang memuatnya.</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan orde tiap koordinat, lalu hitung kelipatan bersama terkecilnya. Sebagai pemeriksaan, kalikan pasangan dengan hasil tersebut dan pastikan semua koordinat menjadi unsur netral; uji pula pembagi positif yang lebih kecil. Dalam Cₙ, orde kelas k adalah n/gcd(n,k), dengan gcd menyatakan pembagi bersama terbesar.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: dalam C₄ × C₂, unsur 1 pada C₄ berorde 4 dan unsur 1 pada C₂ berorde 2. Maka ord(1,1) = lcm(4,2) = 4. Perhitungannya, 2(1,1) = (2,0) ≠ (0,0), sedangkan 4(1,1) = (0,0). Hasil akhir: (1,1) berorde 4. Verifikasi: kelipatan 1 dan 2 belum menghasilkan unsur netral, sedangkan kelipatan 4 menghasilkan unsur netral. Latihan: Tentukan orde (2,1) dalam C₄ × C₂.</p>
<h4>Batas Cakupan</h4><p>Rumus ini berlaku untuk produk langsung dan unsur berorde berhingga. Orde pada produk tak berhingga atau unsur berorde tak berhingga tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Perhitungan orde membantu menentukan eksponen grup dan menguji apakah suatu unsur membangkitkan grup. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 8.</p>
</details>

<details>
<summary><h3>D. Eksponen grup abelian berhingga</h3></summary>
<p><strong>Catatan:</strong> Eksponen mengukur kelipatan seragam terkecil yang mematikan semua unsur grup. Eksponen C₄ × C₂ adalah 4, meskipun ordonya 8.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan eksponen grup berhingga dan menghitungnya untuk produk langsung grup siklik. Membedakan eksponen dari orde grup dan orde unsur tertentu.</p>
<h4>Poin bahasan</h4><p>Eksponen grup berhingga adalah kelipatan bersama terkecil orde semua unsurnya, yakni bilangan positif terkecil m sehingga mx = 0 untuk setiap x dalam notasi aditif. Pada produk langsung, orde pasangan menunjukkan bahwa eksponen produk adalah kelipatan bersama terkecil eksponen faktor. Untuk grup abelian berhingga, eksponen membagi orde grup, tetapi keduanya tidak harus sama.</p>
<h4>Definisi &amp; notasi</h4><p>Eksponen G ditulis exp(G). Untuk grup berhingga, exp(G) = lcm{|g| : g ∈ G}. Jika G = G₁ × ⋯ × Gᵣ, maka exp(G) = lcm(exp(G₁),…,exp(Gᵣ)). Grup Cₙ ber-eksponen n, sebab unsur 1 berorde n dan setiap unsur dimatikan oleh kelipatan n. Untuk produk grup siklik Cₙᵢ, eksponennya lcm(n₁,…,nᵣ).</p>
<h4>Rumus &amp; prosedur</h4><p>Tentukan eksponen tiap faktor, lalu ambil kelipatan bersama terkecilnya. Periksa dengan mengalikan setiap unsur dengan hasil tersebut. Jika ada unsur berorde sama dengan hasil itu, eksponen tercapai dan tidak mungkin lebih kecil. Jika tidak, gunakan definisi sebagai kelipatan bersama terkecil semua orde unsur.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: exp(C₄ × C₂) = lcm(4,2) = 4. Grup ini berorde 4 · 2 = 8. Unsur (1,1) berorde 4, dan setiap pasangan dimatikan oleh 4 karena 4 membagi 4 dan 2. Hasil akhir: eksponen 4 dan orde grup 8. Verifikasi: 4(1,1) = (0,0), tetapi 2(1,1) = (2,0) ≠ (0,0); jadi eksponen bukan 1 atau 2. Latihan: Tentukan orde dan eksponen C₆ × C₄.</p>
<h4>Batas Cakupan</h4><p>Pembahasan mencakup grup abelian berhingga dan produk berhingga. Klasifikasi seluruh grup abelian berhingga berdasarkan faktor invarian atau pembagi elementer tidak diberikan.</p>
<h4>Keterkaitan</h4><p>Eksponen berkaitan dengan orde unsur dan klasifikasi grup abelian berhingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>E. Produk trivial dan faktor satu</h3></summary>
<p><strong>Catatan:</strong> Faktor grup trivial tidak menambah struktur pada produk langsung. Karena itu, C₁ × C₅ isomorfik dengan C₅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami grup trivial sebagai unsur identitas untuk produk langsung. Mengonstruksi isomorfisme yang menghapus faktor trivial dan memeriksa bahwa isomorfisme mempertahankan operasi.</p>
<h4>Poin bahasan</h4><p>Grup trivial hanya memiliki satu unsur, yaitu unsur netral. Jika T = {e}, maka G × T memiliki pasangan (g,e) untuk setiap g ∈ G. Proyeksi ke koordinat pertama mempertahankan operasi dan bijektif, sehingga G × T ≅ G. Demikian pula, T × G ≅ G melalui proyeksi ke koordinat kedua. Faktor satu dalam notasi siklik berarti C₁ = T.</p>
<h4>Definisi &amp; notasi</h4><p>Isomorfisme grup adalah homomorfisme bijektif. Pemetaan φ : G × T → G dengan φ(g,e) = g merupakan isomorfisme karena mempertahankan operasi, injektif, dan surjektif. Pemetaan inversnya mengirim g ke (g,e). Untuk C₁, unsur tunggalnya 0 dan operasinya memenuhi 0 + 0 = 0.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menghapus faktor trivial, gunakan proyeksi dari produk ke faktor yang tidak trivial. Buktikan bahwa hasil operasi dipetakan menjadi hasil operasi, lalu tunjukkan pemetaan itu bijektif. Pemeriksaan kardinalitas memberi |G × T| = |G||T| = |G| · 1 = |G|. Namun, kesamaan kardinalitas saja belum membuktikan isomorfisme; sifat homomorfisme dan bijektivitas tetap harus dinyatakan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₁ = {0} dan C₅ = {0,1,2,3,4}. Produk C₁ × C₅ terdiri atas (0,0),(0,1),(0,2),(0,3),(0,4), sehingga berorde 1 · 5 = 5. Pemetaan φ(0,k) = k memenuhi φ((0,a) + (0,b)) = a + b modulo 5. Hasil akhir: C₁ × C₅ ≅ C₅. Verifikasi: pemetaan itu bijektif dan (0,0) dipetakan ke unsur netral 0. Latihan: Tuliskan isomorfisme C₇ × C₁ → C₇ beserta pemetaan inversnya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya membahas penghapusan faktor trivial dalam produk langsung. Produk kosong, kategori grup, dan sifat universal produk tidak dibahas.</p>
<h4>Keterkaitan</h4><p>Faktor trivial melengkapi pemahaman tentang produk langsung dan menyederhanakan penulisan dekomposisi grup. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 8.</p>
</details>
</details>

<details>
<summary><h2>Bab 2: Komponen primer dan pemisahan prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemisahan grup abelian berhingga menjadi komponen yang ordonya berpangkat prima. Semua contoh memakai notasi aditif.</p>

<details>
<summary><h3>A. Komponen p-primer</h3></summary>
<p><strong>Catatan:</strong> Komponen p-primer memuat unsur yang ordonya berpangkat prima p. Pada grup siklik, komponen ini merupakan subgrup berorde pangkat terbesar p yang membagi orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan komponen p-primer grup abelian berhingga dan membedakannya dari subgrup lain yang hanya berorde pangkat prima.</p>
<h4>Poin bahasan</h4><p>Untuk prima p, komponen p-primer memuat unsur yang dimusnahkan oleh suatu pangkat p. Komponen ini adalah subgrup, sebab jumlah dan invers unsur yang dimusnahkan oleh pⁿ juga dimusnahkan oleh pⁿ. Dalam grup abelian berhingga, komponen ini tidak bergantung pada penyajian grup.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk grup abelian berhingga G dan prima p, definisikan Gₚ = {x ∈ G : pⁿx = 0 untuk suatu bilangan bulat n ≥ 0}. Jika G = C₁₂ ditulis aditif sebagai ℤ/12ℤ, unsur-unsurnya adalah kelas 0 sampai 11. Komponen dua-primer ialah ⟨3⟩ = {0, 3, 6, 9}, sedangkan komponen tiga-primer ialah ⟨4⟩ = {0, 4, 8}. Orde keduanya 4 dan 3.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam Cₘ, komponen p-primer adalah subgrup berorde pangkat terbesar p yang membagi m. Faktorkan m dan ambil pᵃ dengan pᵃ | m, tetapi pᵃ⁺¹ ∤ m; komponen tersebut berorde pᵃ. Dalam Cₘ, subgrup berorde d, dengan d | m, dibangkitkan oleh m/d. Unsur komponen itu berorde yang membagi pᵃ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 12 = 4 · 3. Komponen dua-primer C₁₂ adalah ⟨12/4⟩ = ⟨3⟩ = {0, 3, 6, 9}; unsur 3 berorde 4. Komponen tiga-primer adalah ⟨12/3⟩ = ⟨4⟩ = {0, 4, 8}; unsur 4 berorde 3. Jadi, orde kedua komponen itu 4 dan 3. Verifikasi: 4 · 3 = 12. Latihan: tentukan komponen dua-primer dan lima-primer C₄₀.</p>
<h4>Batas Cakupan</h4><p>Uraian ini membatasi pembahasan pada grup abelian berhingga dan komponen yang ditentukan oleh orde unsur. Pembuktian bahwa seluruh grup merupakan hasil kali langsung komponen dibahas pada subbab D.</p>
<h4>Keterkaitan</h4><p>Komponen p-primer menjadi dasar pemisahan menurut prima dan penerapan teorema dasar grup abelian berhingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>B. Irisan komponen prima berbeda</h3></summary>
<p><strong>Catatan:</strong> Komponen yang terkait dengan prima berbeda tidak memiliki unsur tak nol yang sama. Karena itu, pemisahan menjadi komponen prima tidak menghitung unsur tak nol secara ganda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa irisan dua komponen p-primer terkait dengan prima berbeda hanya memuat unsur identitas.</p>
<h4>Poin bahasan</h4><p>Jika x berada pada komponen p-primer dan q-primer, ordonya membagi suatu pangkat p sekaligus pangkat q. Untuk p dan q berbeda, kedua pangkat itu koprima. Satu-satunya bilangan positif yang membagi keduanya adalah 1, sehingga orde x adalah 1 dan x merupakan unsur identitas. Argumen ini berlaku pada grup abelian berhingga, bahkan pada grup mana pun untuk unsur berorde berhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk subgrup H dan K, H ∩ K adalah himpunan unsur yang terdapat pada keduanya. Unsur identitas ditulis 0 dalam notasi aditif. Jika H = Gₚ dan K = G_q dengan p ≠ q, maka Gₚ ∩ G_q = {0}. Keterkoprimaan merujuk pada pangkat prima yang membatasi orde unsur, bukan pada operasi grup.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil x ∈ Gₚ ∩ G_q. Ada bilangan bulat a,b ≥ 0 sehingga pᵃx = 0 dan qᵇx = 0. Orde x membagi pᵃ dan qᵇ. Karena gcd(pᵃ, qᵇ) = 1, orde x membagi 1, sehingga x = 0. Jika a = 0 atau b = 0, kesimpulan x = 0 langsung diperoleh.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam C₁₂, G₂ = {0, 3, 6, 9} dan G₃ = {0, 4, 8}. Hanya 0 terdapat pada kedua himpunan. Jadi, G₂ ∩ G₃ = {0}. Verifikasi: unsur tak nol G₂ berorde 2 atau 4, sedangkan unsur tak nol G₃ berorde 3; ordonya berbeda. Latihan: tentukan irisan komponen dua-primer dan tiga-primer dalam C₃₆.</p>
<h4>Batas Cakupan</h4><p>Irisan trivial berlaku untuk komponen yang terkait dengan prima berbeda. Komponen terkait dengan prima sama dapat beririsan tak trivial, bahkan sama dengan seluruh grup.</p>
<h4>Keterkaitan</h4><p>Irisan trivial mendukung ketunggalan penulisan unsur sebagai jumlah komponen setelah keberadaan dekomposisi dibuktikan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 9, 2017), Bab 9.</p>
</details>

<details>
<summary><h3>C. Membangun komponen unsur</h3></summary>
<p><strong>Catatan:</strong> Setiap unsur grup abelian berhingga dapat diuraikan menjadi jumlah unsur yang masing-masing berada pada komponen primer. Dalam grup siklik, koefisien pemisah diperoleh dari identitas Bézout.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan unsur menjadi komponen prima dan memeriksa orde setiap bagian secara langsung.</p>
<h4>Poin bahasan</h4><p>Untuk C₁₂, kelas 1 dapat ditulis sebagai jumlah kelas 9 dan 4. Kelas 9 berada dalam komponen dua-primer, sedangkan kelas 4 berada dalam komponen tiga-primer. Penjumlahan dilakukan modulo 12. Koefisien pemisah bagian tersebut diperoleh dari faktor 4 dan 3 pada orde 12.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam ℤ/12ℤ, n berarti kelas kongruensi n modulo 12. Orde aditif x adalah bilangan bulat positif terkecil k yang memenuhi kx = 0. Subgrup ⟨3⟩ berorde 4 dan ⟨4⟩ berorde 3. Pernyataan 1 = 9 + 4 modulo 12 berarti kedua ruas merupakan kelas yang sama dalam ℤ/12ℤ.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk m = ab dengan gcd(a,b) = 1, identitas Bézout memberi bilangan u,v sehingga ua + vb = 1. Pada kelas x modulo m, tuliskan x = vb x + ua x. Tiap suku dimusnahkan oleh faktor yang sesuai; periksa faktor pemusnah sebelum menentukan suku yang ditempatkan pada tiap komponen. Untuk m = 12, 9 + 4 = 13 ≡ 1 modulo 12 langsung memberikan bagian yang diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 1 = 9 + 4 modulo 12 karena 9 + 4 = 13 ≡ 1. Orde 9 adalah 12/gcd(9,12) = 4; orde 4 adalah 12/gcd(4,12) = 3. Jadi, 1 merupakan jumlah unsur dari komponen dua-primer dan tiga-primer. Verifikasi: 4 · 9 ≡ 0 dan 3 · 4 ≡ 0 modulo 12. Latihan: uraikan kelas 5 di C₁₂ dengan kedua komponen tersebut.</p>
<h4>Batas Cakupan</h4><p>Contoh memakai perhitungan langsung pada grup siklik. Untuk grup abelian berhingga umum, keberadaan dekomposisi mengikuti pemisahan dengan pangkat prima dan identitas Bézout, bukan hanya rumus orde dalam Cₘ.</p>
<h4>Keterkaitan</h4><p>Pemisahan unsur menjelaskan bagaimana penjumlahan komponen membangun seluruh grup dan mengantar pada hasil kali langsung. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 9, 2017), Bab 8.</p>
</details>

<details>
<summary><h3>D. Produk semua komponen</h3></summary>
<p><strong>Catatan:</strong> Grup abelian berhingga merupakan hasil kali langsung komponen p-primer untuk semua prima yang membagi ordonya. Pada C₆₀, faktor berorde 4, 3, dan 5 bersama-sama memulihkan seluruh grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan dekomposisi grup abelian berhingga sebagai hasil kali langsung komponen primer dan menghitung contoh siklik.</p>
<h4>Poin bahasan</h4><p>Jika orde G merupakan hasil kali pangkat-pangkat prima, setiap unsur G dapat ditulis secara tunggal sebagai jumlah unsur dari komponen berbeda. Komponen-komponen itu beririsan trivial secara berpasangan. Penjumlahan internalnya bersesuaian dengan hasil kali langsung eksternal. Untuk grup siklik, hasil kali langsung faktor siklik berorde saling koprima juga siklik.</p>
<h4>Definisi &amp; notasi</h4><p>Hasil kali langsung Gₚ untuk prima p yang membagi |G| ditulis ∏ₚ Gₚ. Pemetaan penjumlahan mengirim tupel (xₚ) ke ∑ₚxₚ. Dekomposisi berlaku bagi grup abelian berhingga; secara internal, G adalah jumlah langsung komponen-komponen tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Cₘ, faktorkan m = ∏ₚ pᵃᵖ. Komponen p-primer berorde pᵃᵖ dan dibangkitkan oleh m/pᵃᵖ. Periksa bahwa hasil kali orde faktor sama dengan m, irisan antarkomponen trivial, dan setiap faktor berada dalam Cₘ. Teorema sisa Tiongkok juga memberi isomorfisme Cₘ ≅ ∏ₚ Cₚᵃᵖ jika faktor-faktornya saling koprima.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 60 = 4 · 3 · 5. Dalam C₆₀, komponen berorde 4, 3, dan 5 dibangkitkan berturut-turut oleh 15, 20, dan 12. Orde pembangkit itu masing-masing 60/gcd(15,60) = 4, 60/gcd(20,60) = 3, dan 60/gcd(12,60) = 5. Jadi, C₆₀ ≅ C₄ × C₃ × C₅. Verifikasi: 4 · 3 · 5 = 60. Latihan: tentukan tiga pembangkit komponen C₉₀.</p>
<h4>Batas Cakupan</h4><p>Hasil kali langsung ini menggunakan komutativitas grup. Faktor siklik berorde saling koprima menghasilkan grup siklik, tetapi hal itu tidak boleh diterapkan begitu saja pada faktor yang ordonya tidak saling koprima.</p>
<h4>Keterkaitan</h4><p>Dekomposisi primer merupakan langkah awal klasifikasi grup abelian berhingga, yang kemudian menguraikan tiap komponen berdasarkan pangkat prima. Sumber: Judson (2024), §13.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 9, 2017), Bab 8.</p>
</details>

<details>
<summary><h3>E. Keunikan komponen primer</h3></summary>
<p><strong>Catatan:</strong> Komponen p-primer ditentukan secara intrinsik oleh unsur berorde pangkat p, bukan oleh pilihan koordinat. Karena itu, model koordinat berbeda untuk grup yang sama tetap memberikan komponen primer yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami ketunggalan komponen primer dan membedakan ketunggalan subgrup dari ketunggalan cara penulisan koordinat.</p>
<h4>Poin bahasan</h4><p>Komponen Gₚ dapat dikenali tanpa memilih pembangkit atau isomorfisme: komponen ini memuat semua unsur yang dimusnahkan oleh suatu pangkat p. Setiap automorfisme mempertahankan orde unsur, sehingga membawa Gₚ ke dirinya sendiri. Dalam penyajian G sebagai hasil kali langsung komponen primer, setiap koordinat p-primer harus tepat merupakan Gₚ.</p>
<h4>Definisi &amp; notasi</h4><p>Isomorfisme φ: G → H mempertahankan operasi dan bersifat bijektif. Isomorfisme ini mempertahankan orde unsur, sehingga x dan φ(x) memiliki orde sama. Dalam C₁₂, model koordinat C₄ × C₃ dapat dipetakan ke C₁₂ melalui φ(a,b) = 9a + 4b modulo 12. Komponen berorde 4 dan 3 dikenali dari orde unsur, bukan nama koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk memeriksa ketunggalan, ambil dua pemisahan G = ∑ₚ Hₚ = ∑ₚ Kₚ yang komponennya p-primer. Setiap unsur Hₚ berorde pangkat p, sehingga termasuk Gₚ; maka Hₚ ⊆ Gₚ. Sebaliknya, dekomposisi kedua menempatkan unsur Gₚ hanya pada komponen p-primer Kₚ, sebab komponen untuk prima lain beririsan trivial dengannya. Jadi, Hₚ = Gₚ = Kₚ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk φ(a,b) = 9a + 4b modulo 12, φ(1,0) = 9 dan φ(0,1) = 4. Unsur 9 berorde 4, sedangkan 4 berorde 3. Pemetaan ini injektif: jika 9a + 4b ≡ 0, reduksi modulo 4 memberi b ≡ 0 modulo 3, dan reduksi modulo 3 memberi a ≡ 0 modulo 4. Jadi, φ merupakan isomorfisme C₄ × C₃ ke C₁₂. Verifikasi: kedua grup berorde 12. Latihan: tentukan komponen primer C₂₀ tanpa memilih koordinat hasil kali.</p>
<h4>Batas Cakupan</h4><p>Ketunggalan yang dibuktikan berlaku bagi komponen primer sebagai subgrup yang ditentukan oleh unsur. Ketunggalan ini tidak menyatakan bahwa semua pilihan pembangkit, koordinat, atau pemetaan isomorfisme bersifat tunggal.</p>
<h4>Keterkaitan</h4><p>Ketunggalan komponen primer memisahkan dekomposisi menurut prima dari klasifikasi lebih terperinci atas setiap komponen. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>
</details>

<details>
<summary><h2>Bab 3: Grup abelian berpangkat prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji grup abelian berhingga yang ordonya merupakan pangkat suatu bilangan prima. Perhatian utama diberikan pada unsur berorde maksimal, subgrup siklik, dan keberadaan komplemen internal.</p>

<details>
<summary><h3>A. Grup berpangkat prima berhingga</h3></summary>
<p><strong>Catatan:</strong> Orde grup dan orde unsur menentukan struktur dasar grup berpangkat prima. Untuk grup abelian berhingga, seluruh unsur memiliki orde berupa pangkat dari prima yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan pengertian grup berpangkat prima berhingga dan menghubungkan orde grup dengan orde unsur-unsurnya.</p>
<h4>Poin bahasan</h4><p>Orde grup, orde unsur, teorema Lagrange, dan contoh grup berorde 8. Kata “berhingga” berarti grup memiliki banyak unsur berhingga; bilangan prima p tetap untuk seluruh pembahasan.</p>
<h4>Definisi &amp; notasi</h4><p>Grup berhingga G disebut grup berpangkat prima p jika |G| = pⁿ untuk suatu bilangan prima p dan bilangan bulat n ≥ 0. Orde unsur x, ditulis |x|, adalah orde subgrup siklik ⟨x⟩. Jika G abelian, operasi ditulis secara aditif atau multiplikatif sesuai konteks.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema Lagrange menyatakan |⟨x⟩| membagi |G|. Karena setiap pembagi positif pⁿ berbentuk pʲ untuk suatu 0 ≤ j ≤ n, setiap unsur grup berorde pⁿ memiliki orde berupa pangkat p. Ini tidak mengharuskan semua unsur berorde sama. Untuk memeriksa contoh, hitung orde grup, lalu tentukan orde setiap unsur melalui pangkat atau kelipatan terkecil yang menghasilkan identitas.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam grup siklik C₈ = ⟨a⟩, |aʲ| = 8 dibagi faktor persekutuan terbesar 8 dan j. Maka a, a³, a⁵, a⁷ berorde 8; a² dan a⁶ berorde 4; a⁴ berorde 2; identitas berorde 1. Hasil akhir: Semua orde unsur merupakan pangkat 2 dan membagi 8. Verifikasi: ⟨a²⟩ berisi empat unsur, sedangkan ⟨a⁴⟩ berisi dua unsur. Latihan: Tentukan orde setiap unsur C₉.</p>
<h4>Batas Cakupan</h4><p>Bagian ini hanya menetapkan sifat orde dan belum mengklasifikasikan grup abelian berpangkat prima. Teorema Lagrange tidak menyatakan bahwa setiap pembagi |G| mesti menjadi orde suatu unsur.</p>
<h4>Keterkaitan</h4><p>Gagasan ini menjadi dasar pemilihan unsur berorde maksimal dan pembuktian hasil penguraian. Sumber: Judson (2024), §13.1; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>B. Unsur berorde maksimal</h3></summary>
<p><strong>Catatan:</strong> Unsur berorde maksimal menghasilkan subgrup siklik yang menjadi titik pangkal penguraian. Maksimalitas orde tidak berarti subgrup tersebut selalu merupakan faktor langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan orde maksimal unsur dalam contoh dan memahami peran subgrup siklik yang dibangkitkannya.</p>
<h4>Poin bahasan</h4><p>Orde maksimum, subgrup siklik, produk langsung eksternal, serta pembedaan antara faktor siklik dan komplemen internal. Dalam grup abelian berhingga, suatu unsur berorde maksimal selalu ada karena himpunan unsur berhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Orde maksimal G adalah nilai terbesar di antara |x| untuk x ∈ G. Jika g mencapai nilai itu, ⟨g⟩ disebut subgrup siklik berorde maksimal. Cₘ menandai grup siklik berorde m. Produk Cₘ × Cₙ memiliki pasangan sebagai unsur dan operasi per komponen.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam Cₘ × Cₙ, orde (u,v) adalah kelipatan persekutuan terkecil dari |u| dan |v|. Untuk mencari orde maksimal, hitung orde unsur pada tiap faktor, lalu ambil kelipatan persekutuan terkecilnya. Jika m dan n merupakan pangkat dari prima p, orde tersebut tetap pangkat p. Memilih g berorde terbesar memberi subgrup ⟨g⟩; langkah berikutnya adalah menguji apakah subgrup itu memiliki komplemen.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam C₈ × C₂, unsur (1,0) berorde 8 dan unsur (0,1) berorde 2. Orde (i,j) membagi 8, sehingga tidak ada unsur berorde melebihi 8. Hasil akhir: Orde maksimal adalah 8 dan (1,0) mencapainya. Verifikasi: ⟨(1,0)⟩ = {(i,0): i ∈ C₈}, berisi 8 unsur. Latihan: Hitung orde (2,1) dalam C₈ × C₂.</p>
<h4>Batas Cakupan</h4><p>Bagian ini tidak membuktikan bahwa setiap unsur di luar ⟨g⟩ dapat langsung digunakan sebagai generator komplemen. Pemilihan unsur tambahan memerlukan argumen tentang irisan dan orde.</p>
<h4>Keterkaitan</h4><p>Subgrup siklik berorde maksimal digunakan pada konstruksi komplemen faktor dan pada teorema penguraian grup abelian berhingga. Sumber: Dummit dan Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 8.</p>
</details>

<details>
<summary><h3>C. Unsur di luar faktor siklik</h3></summary>
<p><strong>Catatan:</strong> Untuk membangun faktor lain, diperlukan unsur di luar subgrup siklik yang berorde kecil dan beririsan trivial dengannya. Komutativitas memungkinkan unsur tersebut diperoleh dengan mengoreksi suatu wakil.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan konstruksi unsur berorde p di luar subgrup siklik maksimal, termasuk alasan identitas kᵖ = e.</p>
<h4>Poin bahasan</h4><p>Ambil A abelian berhingga berpangkat prima p dan g berorde maksimal pⁿ. Dalam hasil bagi A/⟨g⟩, pilih koset takidentitas berorde p, lalu wakili koset itu dengan h. Unsur h tidak berada di ⟨g⟩.</p>
<h4>Definisi &amp; notasi</h4><p>Koset h⟨g⟩ berorde p berarti hᵖ ∈ ⟨g⟩, sedangkan h ∉ ⟨g⟩. Maka hᵖ = gʳ untuk suatu bilangan bulat r. Karena orde setiap unsur A membagi pⁿ, berlaku hᵖⁿ = e; akibatnya gʳᵖⁿ⁻¹ = e.</p>
<h4>Rumus &amp; prosedur</h4><p>Orde g adalah pⁿ, sehingga pⁿ membagi r pⁿ⁻¹ dan p membagi r. Tulis r = ps, lalu tetapkan k = h g⁻ˢ. Karena A abelian, kᵖ = hᵖg⁻ᵖˢ = gʳg⁻ʳ = e. Selain itu, k ∉ ⟨g⟩: jika k berada di ⟨g⟩, maka h = kgˢ juga berada di ⟨g⟩, bertentangan dengan pilihan h. Jadi k berorde tepat p dan ⟨k⟩ ∩ ⟨g⟩ = {e}.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A = C₄ × C₂, g = (1,0), h = (0,1). Di sini h² = e = g⁰, jadi r = 0 dan s = 0. Maka k = h, |k| = 2, serta ⟨k⟩ ∩ ⟨g⟩ = {(0,0)}. Hasil akhir: K = ⟨(0,1)⟩ berorde 2 dan berada di luar ⟨g⟩ selain identitas. Verifikasi: Unsur K selain identitas memiliki koordinat kedua 1, sedangkan unsur ⟨g⟩ memiliki koordinat kedua 0. Latihan: Jelaskan mengapa kᵖ = e mengikuti k = h·g^(−r/p) pada grup abelian.</p>
<h4>Batas Cakupan</h4><p>Pemilihan koset berorde p menggunakan fakta bahwa hasil bagi A/⟨g⟩ adalah grup berpangkat prima berhingga yang taktrivial. Argumen ini tidak berlaku tanpa komutativitas dalam bentuk yang diberikan.</p>
<h4>Keterkaitan</h4><p>Konstruksi ini menghasilkan subgrup berorde p yang dapat dipakai untuk memperbesar bagian komplemen. Sumber: Dummit dan Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §5.1; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>D. Komplemen faktor maksimal</h3></summary>
<p><strong>Catatan:</strong> Komplemen internal mengubah penguraian menjadi produk langsung di dalam grup semula. Ukuran subgrup dan irisan trivial memberi kriteria verifikasi yang mudah dihitung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memeriksa bahwa subgrup tertentu merupakan komplemen internal bagi faktor siklik maksimal dan memahami langkah ukuran dalam hasil bagi.</p>
<h4>Poin bahasan</h4><p>Untuk subgrup H dan ⟨g⟩ dalam A, cukup verifikasi ⟨g⟩H = A dan ⟨g⟩ ∩ H = {e}. Dalam grup abelian, kedua syarat itu memberi A = ⟨g⟩ × H. Rumus ukuran produk adalah |⟨g⟩H| = |⟨g⟩||H|/|⟨g⟩ ∩ H|.</p>
<h4>Definisi &amp; notasi</h4><p>H disebut komplemen internal bagi ⟨g⟩ jika setiap unsur A dapat ditulis sebagai hasil kali unsur ⟨g⟩ dan unsur H, serta irisan keduanya hanya memuat identitas. Simbol ⟨g⟩ × H menyatakan produk langsung internal, bukan sekadar produk eksternal.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan penguraian, hitung orde kedua subgrup dan irisannya. Jika |⟨g⟩||H| = |A| serta irisan trivial, rumus ukuran memberi |⟨g⟩H| = |A|; karena ⟨g⟩H ⊆ A, kesamaan ukuran membuktikan ⟨g⟩H = A. Dalam pembuktian umum, analisis hasil bagi membantu menemukan subgrup calon komplemen; pemilihan wakil dan pemeriksaan irisan tetap diperlukan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A = C₄ × C₂, g = (1,0), K = ⟨(0,1)⟩. Ambil H = K. Maka |A/K| = 4, |⟨g⟩| = 4, |H| = 2, dan ⟨g⟩ ∩ H = {e}. Hasil akhir: |⟨g⟩||H| = 4·2 = 8 = |A|, sehingga A = ⟨g⟩ × H. Verifikasi: Setiap (i,j) = (i,0)(0,j) dengan i ∈ C₄ dan j ∈ C₂. Latihan: Untuk A = C₉ × C₃, ikuti ukuran dan irisan pada tahap hasil bagi: pilih g = (1,0), K = ⟨(0,1)⟩, dan hitung |A/K|, |⟨g⟩|, |K|, serta irisannya.</p>
<h4>Batas Cakupan</h4><p>Contoh menunjukkan bahwa subgrup yang dipilih memang komplemen, bukan bahwa setiap subgrup K menjadi komplemen bagi faktor maksimal. Konstruksi umum memerlukan pemilihan subgrup yang tepat.</p>
<h4>Keterkaitan</h4><p>Penguraian internal berkaitan dengan produk langsung eksternal melalui isomorfisme (x,y) ↦ xy. Sumber: Dummit dan Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 9.</p>
</details>

<details>
<summary><h3>E. Tandingan komplemen sebarang</h3></summary>
<p><strong>Catatan:</strong> Tidak setiap subgrup memiliki komplemen internal, bahkan dalam grup abelian siklik. Contoh terkecil yang relevan memperlihatkan bahwa syarat ukuran saja belum cukup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membantah anggapan bahwa setiap subgrup dari grup abelian berhingga memiliki komplemen internal.</p>
<h4>Poin bahasan</h4><p>Periksa subgrup ⟨2⟩ dalam C₄, dengan operasi penjumlahan modulo 4. Jika H komplemen internal, harus berlaku C₄ = ⟨2⟩ + H dan ⟨2⟩ ∩ H = {0}. Ukuran faktor memaksa |H| = 2.</p>
<h4>Definisi &amp; notasi</h4><p>Dalam notasi aditif, komplemen internal H bagi K memenuhi K + H = A dan K ∩ H = {0}. Grup C₄ memiliki unsur 0, 1, 2, 3, sedangkan ⟨2⟩ = {0,2}. Komplemen tidak dimaksudkan sebagai komplemen himpunan; syaratnya melibatkan operasi grup dan irisan subgrup.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika K ∩ H = {0} dan K + H = A, rumus ukuran memberi |A| = |K||H|. Untuk K = ⟨2⟩, diperoleh |H| = 4/2 = 2. Namun C₄ hanya mempunyai satu subgrup berorde 2. Memang, setiap subgrup berorde 2 harus dibangkitkan oleh unsur berorde 2, dan satu-satunya unsur demikian adalah 2. Jadi H harus sama dengan ⟨2⟩, yang membuat irisan K ∩ H = K, bukan {0}.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: |C₄| = 4 dan |⟨2⟩| = 2. Calon H harus berorde 2, tetapi satu-satunya calon ialah {0,2}. Hasil akhir: ⟨2⟩ tidak mempunyai komplemen internal di C₄. Verifikasi: Irisan calon itu dengan ⟨2⟩ berukuran 2, bukan 1; jumlah kedua subgrup tetap {0,2}, bukan C₄. Latihan: Tentukan apakah ⟨2⟩ dalam C₆ mempunyai komplemen internal, dan buktikan jawaban dengan menghitung orde serta irisan.</p>
<h4>Batas Cakupan</h4><p>Contoh ini hanya membantah keberadaan komplemen untuk subgrup tertentu. Contoh ini tidak membantah teorema penguraian grup abelian berhingga menjadi produk langsung faktor siklik, karena teorema tersebut memilih faktor yang sesuai dan tidak menjanjikan komplemen bagi setiap subgrup.</p>
<h4>Keterkaitan</h4><p>Pembedaan antara “ada suatu penguraian” dan “setiap subgrup mempunyai komplemen” penting dalam studi struktur grup abelian berhingga. Sumber: Dummit dan Foote, <em>Abstract Algebra</em> (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 9.</p>
</details>
</details>

<details>
<summary><h2>Bab 4: Teorema Dasar Grup Abelian Berhingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan keberadaan dan dua bentuk penguraian grup abelian berhingga. Perhatikan perbedaan antara pemisahan menurut prima dan ketunggalan bentuk penguraian.</p>

<details>
<summary><h3>A. Pernyataan Keberadaan</h3></summary>
<p><strong>Catatan:</strong> Teorema dasar menyatakan bahwa setiap grup abelian berhingga dapat diuraikan menjadi produk langsung grup siklik berorde pangkat prima. Penguraian ini tidak memerlukan satu bentuk notasi tertentu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami pernyataan keberadaan penguraian bagi grup abelian berhingga dan makna produk langsung dalam teorema tersebut.</p>
<h4>Poin bahasan</h4><p>Jika G abelian dan berhingga, maka G ≅ Cₚ₁ᵃ¹ × ⋯ × Cₚₖᵃᵏ, dengan setiap pᵢ prima dan aᵢ bilangan bulat positif. Prima-prima pada daftar ini tidak harus berbeda. Bentuk lain mengelompokkan faktor menjadi faktor invarian, dengan setiap faktor membagi faktor berikutnya. Kedua bentuk menyatakan keberadaan penguraian, bukan kebebasan memilih daftar faktor.</p>
<h4>Definisi &amp; notasi</h4><p>Cₙ menyatakan grup siklik berorde n. Produk langsung G₁ × ⋯ × Gₖ beroperasi per komponen dan berorde hasil kali orde faktor-faktornya. Isomorfisme G ≅ H berarti terdapat pemetaan bijektif yang mempertahankan operasi. Penguraian mengidentifikasi struktur grup, bukan kesamaan unsur.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema dasar: Setiap grup abelian berhingga G isomorfik dengan produk langsung faktor siklik berorde pangkat prima. Untuk memperoleh bentuk faktor invarian, kelompokkan komponen prima, tambahkan faktor trivial jika diperlukan, lalu kalikan faktor berindeks sama. Setiap faktor yang dihasilkan membagi faktor berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₁₂ berorde 12 = 4·3, sedangkan C₄ × C₃ berorde 4·3 = 12. Karena 4 dan 3 koprima, hasil kali unsur pembangkitnya berorde 12, sehingga C₄ × C₃ ≅ C₁₂. Hasil akhir: C₁₂ ≅ C₄ × C₃. Verifikasi: kedua grup siklik berorde 12. Latihan: Tuliskan C₁₈ sebagai produk grup siklik berorde pangkat prima.</p>
<h4>Batas Cakupan</h4><p>Pernyataan ini hanya membahas grup abelian berhingga. Bukti penguraian tidak mengikuti dari kesamaan orde saja; diperlukan pemisahan komponen prima dan argumen untuk grup berorde pangkat prima.</p>
<h4>Keterkaitan</h4><p>Subbab B membuktikan penguraian komponen berorde pangkat prima, sedangkan subbab C menjelaskan penggabungan komponen berbeda prima. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>B. Induksi pada Ukuran Grup Berorde Pangkat Prima</h3></summary>
<p><strong>Catatan:</strong> Komponen berorde pangkat prima diuraikan dengan induksi pada kardinalitas. Langkah induksi menggunakan unsur berorde maksimum dan lemma pemisahan faktor siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan kerangka induksi untuk menguraikan grup abelian berorde pangkat prima menjadi produk grup siklik.</p>
<h4>Poin bahasan</h4><p>Misalkan |P| = pⁿ, dengan P abelian. Jika P tidak trivial, pilih unsur x berorde maksimum pᵐ. Lemma standar untuk grup abelian berhingga berorde pangkat prima menyatakan ⟨x⟩ dapat dipisahkan sebagai faktor langsung: P ≅ ⟨x⟩ × K. Subgrup K berorde pⁿ⁻ᵐ, lebih kecil daripada P, sehingga induksi dapat diterapkan pada K. Kasus dasar adalah grup trivial.</p>
<h4>Definisi &amp; notasi</h4><p>Grup berorde pangkat prima memiliki orde pⁿ untuk suatu prima p dan n ≥ 0. Orde unsur x adalah bilangan positif terkecil r sehingga xʳ = e. Faktor langsung K memenuhi P = ⟨x⟩K dan ⟨x⟩ ∩ K = {e}; kondisi ini memberikan isomorfisme P ≅ ⟨x⟩ × K.</p>
<h4>Rumus &amp; prosedur</h4><p>Dengan lemma pemisahan, P ≅ Cₚᵐ × K dan |K| = pⁿ⁻ᵐ. Karena m ≥ 1, berlaku pⁿ⁻ᵐ &lt; pⁿ. Induksi menguraikan K menjadi produk grup siklik berorde pangkat p; penambahan Cₚᵐ menghasilkan penguraian P. Kardinalitas turun pada setiap langkah, sehingga proses berhenti ketika faktor tersisa trivial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk P = C₈ × C₂, orde P adalah 8·2 = 16. Ambil x sebagai pembangkit faktor C₈; faktor sisanya K ≅ C₂ berorde 2, lebih kecil daripada 16. Hasil akhir: P ≅ C₈ × C₂. Verifikasi: kedua faktor berorde pangkat 2 dan hasil kali ordonya 16. Latihan: Pada C₄ × C₂, pilih faktor C₄ dan hitung orde faktor sisanya.</p>
<h4>Batas Cakupan</h4><p>Lemma pemisahan faktor langsung merupakan bagian penting, bukan akibat otomatis dari pemilihan unsur berorde maksimum. Induksi ini hanya menangani satu prima; penggabungan prima berbeda dijelaskan pada subbab C.</p>
<h4>Keterkaitan</h4><p>Penguraian komponen berorde pangkat prima menjadi bahan bagi bentuk pembagi elementer. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>C. Penggabungan Komponen Berbeda Prima</h3></summary>
<p><strong>Catatan:</strong> Setiap grup abelian berhingga terurai menjadi komponen berorde pangkat prima. Komponen-komponen itu dapat dianalisis terpisah, lalu digabungkan menggunakan koprimalitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan orde komponen prima dan memahami penggabungan faktor siklik berorde koprima menjadi faktor siklik.</p>
<h4>Poin bahasan</h4><p>Untuk G abelian berhingga, komponen-p terdiri atas unsur yang ordonya merupakan pangkat p. Grup G merupakan produk langsung komponen-p untuk semua prima p yang membagi |G|. Jika r dan s koprima, maka Cᵣ × Cₛ ≅ Cᵣₛ. Karena itu, faktor dari prima berbeda dapat dipadukan tanpa mengubah struktur produk langsung.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen-p ditulis Gₚ. Jika |G| = ∏ pᵢⁿⁱ, maka |Gₚᵢ| = pᵢⁿⁱ. Bilangan r dan s koprima jika gcd(r,s) = 1. Dalam Cᵣ × Cₛ, pasangan pembangkit kedua faktor berorde kelipatan persekutuan terkecil r dan s. Jika keduanya koprima, orde itu rs.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan |G| menjadi pangkat-pangkat prima. Tetapkan orde setiap komponen-p berdasarkan eksponennya, uraikan tiap komponen dengan hasil subbab B, lalu gabungkan faktor siklik berorde koprima. Rumus kunci: Cᵣ × Cₛ ≅ Cᵣₛ apabila gcd(r,s) = 1.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 72 = 2³·3². Komponen-2 berorde 8 dan komponen-3 berorde 9. Ambil tipe komponen C₈ dan C₉. Karena gcd(8,9) = 1, C₈ × C₉ ≅ C₇₂; orde hasil kali adalah 8·9 = 72. Hasil akhir: penguraian contoh adalah C₈ × C₉ ≅ C₇₂. Verifikasi: pembangkit pasangan berorde kelipatan persekutuan terkecil 8 dan 9, yaitu 72. Latihan: Untuk orde 360 = 2³·3²·5, tentukan orde komponen-2, komponen-3, dan komponen-5.</p>
<h4>Batas Cakupan</h4><p>Orde komponen tidak menentukan strukturnya secara tunggal jika komponen berorde pangkat prima memiliki lebih dari satu tipe. Contoh ini memilih tipe siklik tertentu untuk menunjukkan penggabungan, bukan mengklasifikasikan semua grup berorde 72.</p>
<h4>Keterkaitan</h4><p>Pemisahan prima mendasari pembagi elementer dan membantu membangun faktor invarian. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>D. Pembagi Elementer</h3></summary>
<p><strong>Catatan:</strong> Bentuk pembagi elementer menyatakan grup sebagai produk faktor siklik berorde pangkat prima. Setiap faktor mempertahankan label prima yang menentukan komponen asalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membaca dan menyusun penguraian ke dalam pembagi elementer serta membedakannya dari bentuk faktor invarian.</p>
<h4>Poin bahasan</h4><p>Pembagi elementer adalah orde faktor siklik berupa pangkat prima, misalnya 2, 4, atau 9. Dalam satu daftar, pangkat prima yang sama dapat muncul berulang. Faktor dari prima berbeda digabungkan dengan aturan koprimalitas untuk memperoleh faktor siklik lebih besar; penyusunan ini menghasilkan bentuk faktor invarian.</p>
<h4>Definisi &amp; notasi</h4><p>Penguraian pembagi elementer ditulis sebagai produk faktor Cₚᵃ. Untuk G = C₄ × C₂ × C₉, daftar pembagi elementernya adalah 4, 2, dan 9. Faktor-faktor itu masing-masing berpangkat prima, yakni 2², 2, dan 3². Urutan penulisan tidak mengubah produk langsung.</p>
<h4>Rumus &amp; prosedur</h4><p>Kelompokkan pembagi elementer menurut prima. Untuk memperoleh faktor invarian, susun tiap daftar prima menurut pembagian, tambahkan faktor 1 di depan daftar yang lebih pendek hingga panjangnya sama, lalu kalikan entri sejajar. Susun hasilnya agar setiap faktor membagi faktor sesudahnya. Faktor 1 tidak berkontribusi pada produk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₄ × C₂ × C₉ berorde 4·2·9 = 72 dan memiliki pembagi elementer 4, 2, 9. Komponen 2 mempunyai daftar 2, 4; komponen 3 mempunyai daftar 9. Penjajaran menghasilkan 2·1 = 2 dan 4·9 = 36. Hasil akhir: C₄ × C₂ × C₉ ≅ C₂ × C₃₆. Verifikasi: 2 membagi 36 dan kedua sisi berorde 72. Latihan: Tuliskan pembagi elementer C₄ × C₉.</p>
<h4>Batas Cakupan</h4><p>Daftar pembagi elementer memuat orde faktor-faktor, bukan unsur tertentu dari grup. Untuk memperoleh ketunggalan klasifikasi, bentuk standar harus dibandingkan hingga faktor-faktornya sama, terlepas dari urutannya.</p>
<h4>Keterkaitan</h4><p>Bentuk ini terkait langsung dengan komponen prima dan dapat diubah menjadi faktor invarian. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>E. Keberadaan Berbeda dari Ketunggalan</h3></summary>
<p><strong>Catatan:</strong> Keberadaan menyatakan bahwa penguraian dapat dibuat, sedangkan ketunggalan menyatakan bahwa bentuk standar ditentukan oleh grup hingga isomorfisme. Kesamaan orde saja tidak menjamin isomorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan klaim keberadaan penguraian dari klasifikasi tunggal dan menguji perbedaan struktur grup berorde sama.</p>
<h4>Poin bahasan</h4><p>Teorema keberadaan menghasilkan faktor siklik berorde pangkat prima. Urutan penulisannya bebas, dan pilihan faktor tidak unik hanya karena hasil kali ordonya sama. Ketunggalan menyatakan bahwa daftar pembagi elementer atau faktor invarian dalam bentuk standar ditentukan oleh kelas isomorfisme grup.</p>
<h4>Definisi &amp; notasi</h4><p>Grup G dan H isomorfik jika terdapat pemetaan bijektif yang mempertahankan operasi. Orde sama adalah syarat perlu bagi isomorfisme grup berhingga, tetapi bukan syarat cukup. Grup siklik C₈ dan produk C₄ × C₂ sama-sama berorde 8, tetapi strukturnya berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membedakan calon penguraian, hitung orde faktor dan periksa invarian yang dipertahankan oleh isomorfisme, seperti orde unsur. C₈ memiliki unsur berorde 8. Pada C₄ × C₂, orde setiap unsur membagi 4, sehingga tidak ada unsur berorde 8. Jadi, kedua grup tidak isomorfik. Bentuk standar menghindari kekeliruan dengan menetapkan daftar faktor yang tertata.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Daftar penguraian abelian berorde 8 mencakup C₈, C₄ × C₂, dan C₂ × C₂ × C₂. Orde masing-masing adalah 8, 4·2 = 8, dan 2·2·2 = 8. Hasil akhir: ketiganya berbeda hingga isomorfisme. Verifikasi: C₈ memiliki unsur berorde 8; C₄ × C₂ tidak, dan setiap unsur taktrivial pada C₂ × C₂ × C₂ berorde 2. Latihan: Jelaskan mengapa kesamaan orde tidak membuktikan bahwa dua grup berorde 8 isomorfik.</p>
<h4>Batas Cakupan</h4><p>Daftar contoh tidak menggantikan pembuktian umum teorema ketunggalan. Untuk grup abelian berhingga, ketunggalan berlaku bagi bentuk standar pembagi elementer dan faktor invarian, bukan susunan faktor yang belum dinormalisasi.</p>
<h4>Keterkaitan</h4><p>Pembedaan ini menutup pembahasan bentuk penguraian dan menjadi dasar klasifikasi grup abelian berhingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>
</details>

<details>
<summary><h2>Bab 5: Filtrasi Invarian dan Ketunggalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji bagaimana subgrup dan kernel yang ditentukan oleh perkalian skalar merekam tipe grup abelian berhingga. Ukurannya memungkinkan kita merekonstruksi eksponen dan membuktikan ketunggalan dekomposisi hingga urutan faktor.</p>

<details>
<summary><h3>A. Subgrup pʲA</h3></summary>
<p><strong>Catatan:</strong> Filtrasi kelipatan pangkat prima hanya bergantung pada grup, bukan pada pilihan dekomposisinya. Ukuran tiap tahap dapat memeriksa eksponen faktor siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami subgrup pʲA pada grup abelian berhingga berpangkat prima dan menghubungkan ukurannya dengan faktor siklik.</p>
<h4>Poin bahasan</h4><p>Untuk grup abelian A dan prima p, pʲA adalah citra perkalian pʲ. Subgrup ini membentuk rantai menurun A ⊇ pA ⊇ p²A ⊇ ⋯, yang akhirnya mencapai nol jika A berhingga dan berpangkat prima. Setiap tahap ditentukan oleh operasi grup; isomorfisme membawa pʲA ke subgrup yang bersesuaian. Pada Cₚᵉ, citra pʲ berorde pᵐᵃˣ⁽ᵉ⁻ʲ,⁰⁾. Pada produk langsung, citra dihitung di setiap faktor.</p>
<h4>Definisi &amp; notasi</h4><p>Gunakan pʲA = {pʲa : a ∈ A}, dengan pʲa menyatakan penjumlahan a sebanyak pʲ kali. Jika A ≅ ∏ᵢ Cₚᵉⁱ, maka pʲA ≅ ∏ᵢ Cₚᵐᵃˣ⁽ᵉⁱ⁻ʲ,⁰⁾, dengan faktor trivial diabaikan. Ukurannya adalah p pangkat jumlah eksponen faktor tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menghitung |pʲA|, tulis A sebagai produk siklik dan ganti setiap Cₚᵉⁱ dengan citranya yang berorde pᵐᵃˣ⁽ᵉⁱ⁻ʲ,⁰⁾. Jika eᵢ ≤ j, citranya trivial. Karena ukuran produk langsung merupakan hasil kali ukuran faktor, logₚ|pʲA| = ∑ᵢ maks(eᵢ − j, 0). Cara ini juga menguji konsistensi kandidat dekomposisi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk A = C₈ × C₂ dan p = 2, penggandaan memetakan C₈ ke C₄ dan C₂ ke nol. Jadi 2A ≅ C₄ × 0 dan |2A| = 4. Selanjutnya, 4A ≅ C₂ × 0 berorde 2, lalu 8A = 0. Hasil akhir: ukuran tahap-tahapnya 8, 4, 2, 1. Verifikasi: |2A| = 2³⁻¹ · 2ᵐᵃˣ⁽¹⁻¹,⁰⁾ = 4. Latihan: Hitung |4A| dan |8A| untuk A = C₁₆ × C₄.</p>
<h4>Batas Cakupan</h4><p>Di sini A berhingga dan berpangkat prima. Untuk kasus umum yang tidak berpangkat prima, kriteria klasifikasi digunakan setelah komponen primer dipisahkan. Pernyataan ukuran bergantung pada struktur abelian dan tidak langsung berlaku untuk grup nonabelian.</p>
<h4>Keterkaitan</h4><p>Filtrasi pʲA memberi data citra perkalian yang melengkapi data kernel A[pʲ]. Gabungannya membantu mengenali eksponen faktor dan mengarah pada klasifikasi grup abelian berhingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>B. Kernel Skalar pʲ</h3></summary>
<p><strong>Catatan:</strong> Kernel perkalian pʲ mencatat unsur yang dimusnahkan oleh skalar itu. Pertumbuhannya merekam jumlah faktor yang eksponennya cukup besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kernel perkalian pʲ dan menghubungkan ukurannya dengan faktor siklik dalam grup abelian berhingga berpangkat prima.</p>
<h4>Poin bahasan</h4><p>Homomorfisme perkalian pʲ mengirim a ke pʲa. Kernel-nya, yaitu unsur a yang memenuhi pʲa = 0, ditulis A[pʲ] dan membentuk rantai menaik A[p] ⊆ A[p²] ⊆ ⋯. Pada Cₚᵉ, banyak unsur yang dimusnahkan pʲ adalah pᵐᵢₙ⁽ʲ,ᵉ⁾. Untuk produk langsung, ukuran kernel merupakan hasil kali ukuran kernel tiap faktor.</p>
<h4>Definisi &amp; notasi</h4><p>A[pʲ] = {a ∈ A : pʲa = 0}. Untuk j = 0, tetapkan A[p⁰] = {0}, sehingga ukurannya 1. Jika A ≅ ∏ᵢ Cₚᵉⁱ, maka |A[pʲ]| = p^∑ᵢ min(j,eᵢ). Notasi ini menyatakan kernel homomorfisme, bukan subgrup unsur yang ordonya tepat pʲ.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada setiap Cₚᵉ, kernel perkalian pʲ berorde pᵐⁱⁿ⁽ʲ,ᵉ⁾. Jumlahkan min(j,eᵢ) untuk memperoleh logaritma berbasis p dari ukuran kernel. Untuk A = C₈ × C₂, pada j = 1 kernel tiap faktor berorde 2 dan 2; pada j = 2, berorde 4 dan 2; pada j = 3, berorde 8 dan 2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk A = C₈ × C₂, unsur C₈ yang dimusnahkan oleh 2 membentuk subgrup berorde 2, sedangkan seluruh C₂ berada dalam kernel. Jadi |A[2]| = 2 · 2 = 4. Untuk 4, kernel pada C₈ berorde 4 dan pada C₂ berorde 2, sehingga |A[4]| = 8. Hasil akhir: |A[2]| = 4, |A[4]| = 8, dan |A[8]| = 16. Verifikasi: Karena 8A = 0, setiap unsur A dimusnahkan oleh 8. Latihan: Hitung |A[2]| dan |A[4]| untuk A = C₄ × C₄.</p>
<h4>Batas Cakupan</h4><p>Rumus ukuran berlaku untuk dekomposisi grup abelian berhingga berpangkat prima. Ukuran kernel tidak menyebutkan unsur-unsur di dalamnya; kesimpulan struktural diperoleh dengan membandingkan seluruh tahap atau selisih ukuran logaritmik.</p>
<h4>Keterkaitan</h4><p>Kernel A[pʲ] digunakan untuk membentuk barisan tⱼ. Selisih berturutan menghitung faktor bereksponen sekurang-kurangnya j, sehingga filtrasi kernel mengarah langsung pada rekonstruksi partisi eksponen. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>C. Selisih Log Ukuran</h3></summary>
<p><strong>Catatan:</strong> Logaritma ukuran kernel mengubah hasil kali menjadi jumlah. Selisih nilai berturutan mengisolasi jumlah faktor siklik yang eksponennya belum terlampaui.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan selisih logaritmik tⱼ dan membuktikan maknanya sebagai jumlah faktor bereksponen sekurang-kurangnya j.</p>
<h4>Poin bahasan</h4><p>Untuk A ≅ ∏ᵢ Cₚᵉⁱ, tetapkan tⱼ = logₚ|A[pʲ]| dan t₀ = 0. Rumus kernel memberi tⱼ = ∑ᵢ min(j,eᵢ). Maka δⱼ = tⱼ − tⱼ₋₁ bernilai 1 untuk tiap faktor dengan eᵢ ≥ j dan 0 untuk faktor dengan eᵢ &lt; j. Jadi δⱼ menghitung faktor siklik yang eksponennya sekurang-kurangnya j. Barisan δⱼ tidak menaik dan akhirnya nol.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk j ≥ 1, tulis δⱼ = tⱼ − tⱼ₋₁. Dalam rekonstruksi, besaran yang sama ditulis rⱼ. Jika eksponen disusun menurun, δⱼ menghitung eksponen yang mencapai j atau lebih. Ini berbeda dari banyaknya faktor bereksponen tepat j, yaitu δⱼ − δⱼ₊₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung |A[pʲ]| untuk tiap j, ambil logaritma berbasis p, lalu kurangi nilai tahap sebelumnya. Secara langsung, tⱼ − tⱼ₋₁ = ∑ᵢ (min(j,eᵢ) − min(j−1,eᵢ)); setiap suku bernilai 1 jika eᵢ ≥ j dan 0 jika tidak. Pemeriksaan konsistensi: tⱼ tidak menurun, sedangkan δⱼ tidak menaik dan merupakan bilangan bulat taknegatif.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk A = C₈ × C₂ dengan p = 2, |A[2]| = 4, |A[4]| = 8, dan |A[8]| = 16. Maka t₁ = 2, t₂ = 3, t₃ = 4, dengan t₀ = 0. Selisihnya δ₁ = 2, δ₂ = 1, δ₃ = 1, δ₄ = 0. Hasil akhir: dua faktor bereksponen sekurang-kurangnya 1, satu bereksponen sekurang-kurangnya 2, dan satu bereksponen sekurang-kurangnya 3. Verifikasi: C₂ menyumbang hanya pada δ₁, sedangkan C₈ menyumbang pada δ₁, δ₂, dan δ₃. Latihan: Tentukan tⱼ dan δⱼ untuk C₄ × C₄.</p>
<h4>Batas Cakupan</h4><p>Nilai tⱼ merupakan bilangan bulat karena |A[pʲ]| adalah pangkat p. Selisih menentukan banyaknya faktor pada setiap ambang eksponen; banyaknya faktor bereksponen tepat j memerlukan selisih berikutnya.</p>
<h4>Keterkaitan</h4><p>Barisan δⱼ mengubah data kernel menjadi diagram eksponen tanpa mengetahui unsur individual. Selisih berturutan barisan ini menghasilkan multiplicitas setiap eksponen dan tipe faktor siklik yang tunggal. Sumber: Judson (2024), §13.1; Dummit &amp; Foote (ed. 3, 2004), §5.2.</p>
</details>

<details>
<summary><h3>D. Rekonstruksi Partisi Eksponen</h3></summary>
<p><strong>Catatan:</strong> Barisan selisih menentukan partisi eksponen secara lengkap. Rekonstruksi ini mengubah ukuran kernel menjadi daftar faktor siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merekonstruksi eksponen faktor siklik dari barisan selisih rⱼ dan menguji hasilnya melalui ukuran grup serta kernel.</p>
<h4>Poin bahasan</h4><p>Jika A ≅ ∏ᵢ Cₚᵉⁱ, maka rⱼ = tⱼ − tⱼ₋₁ menghitung eksponen eᵢ yang memenuhi eᵢ ≥ j. Banyaknya faktor bereksponen tepat j ialah mⱼ = rⱼ − rⱼ₊₁. Karena itu, seluruh multiplicitas mⱼ dapat ditemukan dari rⱼ. Eksponen besar menyumbang pada lebih banyak ambang, sehingga rⱼ tidak menaik dan akhirnya nol. Informasi ini menentukan multihimpunan eksponen hingga urutan.</p>
<h4>Definisi &amp; notasi</h4><p>Partisi eksponen adalah daftar e₁ ≥ e₂ ≥ ⋯ ≥ eₖ ≥ 1 dalam dekomposisi A ≅ Cₚᵉ¹ × ⋯ × Cₚᵉᵏ. Tetapkan rⱼ = tⱼ − tⱼ₋₁ dan rⱼ = 0 setelah semua eksponen terlampaui. Multiplicitas eksponen j adalah mⱼ = rⱼ − rⱼ₊₁. Orde grup memenuhi |A| = p^∑ⱼ j mⱼ.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari ukuran kernel, hitung tⱼ = logₚ|A[pʲ]|, lalu rⱼ = tⱼ − tⱼ₋₁ dan mⱼ = rⱼ − rⱼ₊₁ hingga rⱼ nol. Tuliskan mⱼ salinan faktor Cₚʲ. Sebagai pemeriksaan, jumlah eksponen harus sama dengan logₚ|A|, yaitu ∑ⱼ j mⱼ; jumlah faktor adalah r₁.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk A = C₄ × C₄ dan p = 2, diperoleh |A[2]| = 4, |A[4]| = 16, dan |A[8]| = 16. Maka t₁ = 2, t₂ = 4, t₃ = 4, sehingga r₁ = 2, r₂ = 2, r₃ = 0. Jadi m₁ = r₁ − r₂ = 0 dan m₂ = r₂ − r₃ = 2. Hasil akhir: partisi eksponennya (2, 2), sehingga A ≅ C₄ × C₄. Verifikasi: jumlah eksponen 2 + 2 = 4, maka orde grup 2⁴ = 16. Latihan: Rekonstruksi partisi eksponen jika r₁ = 3, r₂ = 2, r₃ = 1, dan r₄ = 0.</p>
<h4>Batas Cakupan</h4><p>Rekonstruksi berlaku untuk grup abelian berhingga berpangkat prima. Partisi yang diperoleh mengklasifikasikan bagian p-grup; jika orde grup memiliki beberapa prima, tentukan bagian primer secara terpisah lalu gabungkan.</p>
<h4>Keterkaitan</h4><p>Prosedur ini memulihkan tipe grup melalui filtrasi kernel. Karena rⱼ menghitung kolom diagram eksponen yang tingginya sekurang-kurangnya j, selisih kedua menghitung kolom dengan tinggi tepat j. Sumber: Gallian (ed. 10, 2021), Bab 11; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>E. Ketunggalan Pembagi Elementer</h3></summary>
<p><strong>Catatan:</strong> Dekomposisi menjadi faktor siklik berpangkat prima disebut dekomposisi pembagi elementer. Urutan faktor dapat berubah, tetapi data intrinsik filtrasi membuktikan bahwa tipe faktornya tetap.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan ketunggalan tipe pembagi elementer dan membedakannya dari ketunggalan urutan penulisan faktor.</p>
<h4>Poin bahasan</h4><p>Teorema dasar menyatakan bahwa setiap grup abelian berhingga merupakan produk langsung faktor siklik berorde pangkat prima. Pilihan dekomposisi tidak menghasilkan daftar faktor yang berbeda secara hakiki. Untuk setiap prima p yang membagi orde grup, subgrup A[pʲ] ditentukan oleh operasi pada A dan terjaga oleh setiap isomorfisme. Ukuran kernel menentukan tⱼ, selisihnya menentukan rⱼ, dan selisih kedua menentukan multiplicitas tiap Cₚʲ. Jadi isomorfisme mempertahankan seluruh daftar pembagi elementer.</p>
<h4>Definisi &amp; notasi</h4><p>Pembagi elementer adalah faktor siklik Cₚʲ dengan p prima dan j ≥ 1 dalam dekomposisi grup abelian berhingga. Tipe pembagi elementer ialah multihimpunan semua faktor, termasuk multiplicitasnya, tanpa memperhatikan urutan. Ketunggalan tipe berarti setiap dua dekomposisi memiliki multihimpunan faktor sama setelah urutan diabaikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap p, hitung tⱼ = logₚ|A[pʲ]|, lalu rⱼ = tⱼ − tⱼ₋₁ dan mⱼ = rⱼ − rⱼ₊₁. Nilai mⱼ menentukan banyaknya faktor Cₚʲ. Karena |A[pʲ]| ditentukan oleh A, semua mⱼ juga ditentukan oleh A. Terapkan prosedur pada setiap prima pembagi |A|. Perubahan urutan faktor tidak mengubah produk langsung atau ukuran kernel, sehingga tidak mengubah tipe.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₈ × C₂ dapat ditulis sebagai C₂ × C₈ tanpa mengubah grup. Data kernel berukuran 4, 8, dan 16 untuk pangkat 2, 4, dan 8; jadi t₁ = 2, t₂ = 3, t₃ = 4. Selisihnya r₁ = 2, r₂ = 1, r₃ = 1, r₄ = 0, sehingga m₁ = 1, m₂ = 0, dan m₃ = 1. Hasil akhir: tepat satu faktor C₂ dan satu faktor C₈, apa pun urutannya. Verifikasi: orde produk adalah 2 · 8 = 16 dan kernelnya sesuai dengan data tersebut. Latihan: Gunakan barisan r₁ = 2, r₂ = 2, r₃ = 0 untuk menentukan tipe pembagi elementer.</p>
<h4>Batas Cakupan</h4><p>Argumen ini membuktikan ketunggalan tipe pembagi elementer untuk grup abelian berhingga; argumen ini tidak menyatakan bahwa setiap pilihan generator atau isomorfisme bersifat unik. Dekomposisi dengan faktor invarian merupakan pengelompokan lain yang memiliki syarat pembagian tersendiri.</p>
<h4>Keterkaitan</h4><p>Ketunggalan pembagi elementer mengikuti invariansi kernel skalar dan rekonstruksi multiplicitas. Teorema yang sama menjadi landasan bentuk faktor invarian serta klasifikasi lengkap grup abelian berhingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>
</details>

<details>
<summary><h2>Bab 6: Bentuk faktor invarian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk faktor invarian grup abelian berhingga, cara memperolehnya dari komponen prima, dan alasan bentuk ini mencegah penghitungan tipe isomorfisme yang sama lebih dari sekali.</p>

<details>
<summary><h3>A. Faktor invarian</h3></summary>
<p><strong>Catatan:</strong> Faktor invarian menyatakan grup abelian berhingga sebagai hasil kali grup siklik dengan orde dalam rantai keterbagian. Rantai ini memberi bentuk baku untuk membandingkan grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan faktor invarian dari hasil kali grup siklik dan memeriksa keterbagian antarfaktor.</p>
<h4>Poin bahasan</h4><p>Setiap grup abelian berhingga dapat dinyatakan sebagai hasil kali langsung grup siklik berhingga. Bentuk faktor invarian ditulis Cₙ₁ × Cₙ₂ × ⋯ × Cₙₖ, dengan 1 &lt; n₁ dan nᵢ membagi nᵢ₊₁ untuk setiap i dari 1 sampai k−1. Faktor berorde 1 biasanya dihilangkan. Tidak seperti pemisahan menurut prima, orde faktor di sini tersusun dalam satu rantai keterbagian.</p>
<h4>Definisi &amp; notasi</h4><p>Cₙ menyatakan grup siklik berorde n. Bilangan n₁, …, nₖ disebut faktor invarian jika nᵢ membagi nᵢ₊₁. Untuk grup abelian berhingga, daftar faktor invarian tak sepele ditentukan secara tunggal hingga isomorfisme. Orde hasil kalinya adalah n₁n₂⋯nₖ.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk mengubah Cₐ × Cᵦ menjadi satu faktor, gunakan isomorfisme Cₐ × Cᵦ ≅ Cₐᵦ tepat ketika a dan b koprima. Secara umum, selaraskan pangkat prima setiap komponen agar diperoleh faktor-faktor dalam rantai keterbagian. Pastikan hasil kali semua orde faktor sama dengan orde grup semula.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada C₂ × C₁₂, 2 membagi 12 sehingga bentuknya sudah merupakan bentuk faktor invarian. Orde grupnya 2 × 12 sama dengan 24. Hasil akhir: Faktor invarian adalah 2 dan 12, yakni C₂ × C₁₂. Verifikasi: 2 membagi 12 dan hasil kali ordenya 24. Latihan: Tentukan faktor invarian C₃ × C₁₈ dan periksa rantai divisibilitasnya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas grup abelian berhingga dan faktor tak sepele. Pembuktian lengkap teorema klasifikasi grup abelian berhingga tidak diuraikan; pembahasan berfokus pada penggunaan dan pemeriksaan bentuk bakunya.</p>
<h4>Keterkaitan</h4><p>Bentuk faktor invarian menjadi dasar perbandingan grup abelian berhingga dan berkaitan erat dengan pemisahan grup menjadi komponen prima. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>B. Menyelaraskan eksponen tiap prima</h3></summary>
<p><strong>Catatan:</strong> Penyelarasan eksponen prima mengubah pemisahan menurut prima menjadi rantai faktor invarian. Samakan banyak faktor dengan menambahkan faktor berorde 1 sebelum mengalikan komponen yang sejajar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung faktor invarian dengan mengurutkan pangkat prima dan menyelaraskan daftar eksponen.</p>
<h4>Poin bahasan</h4><p>Setiap grup siklik berorde n terurai sebagai hasil kali langsung komponen siklik berorde pangkat prima, satu untuk setiap prima pembagi n. Untuk memperoleh faktor invarian, kumpulkan eksponen setiap prima, urutkan dari yang terkecil, lalu selaraskan daftar di sebelah kanan. Jika suatu prima muncul dalam lebih sedikit faktor, tambahkan pangkat nol di sebelah kiri. Hasil kali komponen pada posisi yang sama membentuk faktor invarian.</p>
<h4>Definisi &amp; notasi</h4><p>Jika p prima dan pᵃ membagi orde, Cₚᵃ menyatakan komponen siklik berorde pᵃ. Pangkat nol berarti faktor C₁, yaitu grup trivial, dan hanya digunakan sementara dalam penyelarasan. Untuk setiap prima, urutkan daftar eksponen dan sejajarkan di sebelah kanan; setiap kolom menghasilkan satu orde faktor.</p>
<h4>Rumus &amp; prosedur</h4><p>Tuliskan tiap komponen siklik sebagai hasil kali komponen berorde pangkat prima. Tentukan panjang daftar maksimum k. Tambahkan pangkat nol di sebelah kiri daftar yang lebih pendek, urutkan eksponen tak menurun, lalu kalikan pangkat prima pada posisi yang sama. Karena setiap daftar eksponen tak menurun, orde hasil tiap kolom membagi orde kolom berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₄ × C₂ × C₉ memiliki komponen 2-prima berorde 4 dan 2, serta komponen 3-prima berorde 9. Daftar eksponen 2 adalah 1, 2; daftar eksponen 3 yang diselaraskan adalah 0, 2. Perkalian per kolom memberi 2¹3⁰ sama dengan 2 dan 2²3² sama dengan 36. Hasil akhir: C₄ × C₂ × C₉ ≅ C₂ × C₃₆. Verifikasi: 2 membagi 36 dan kedua sisi berorde 72. Latihan: Ulangi prosedur untuk C₄ × C₃ × C₉.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini berlaku pada hasil kali langsung grup siklik berhingga. Penyelarasan pangkat prima tidak menyatakan bahwa komponen dari prima berbeda memiliki orde sama; komponen itu hanya dikalikan menurut posisi daftar yang diselaraskan.</p>
<h4>Keterkaitan</h4><p>Penyelarasan menjelaskan hubungan penguraian menurut prima dengan bentuk faktor invarian serta memberi cara komputasional untuk menerapkan teorema klasifikasi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10), Bab 11.</p>
</details>

<details>
<summary><h3>C. Memecah faktor invarian</h3></summary>
<p><strong>Catatan:</strong> Setiap faktor invarian dapat dipecah menjadi komponen siklik berorde pangkat prima. Sebaliknya, komponen itu dapat dikumpulkan kembali melalui penyelarasan eksponen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan faktor invarian menjadi komponen prima dan memastikan orde setiap komponen.</p>
<h4>Poin bahasan</h4><p>Jika faktorisasi prima n adalah hasil kali pᵢᵃⁱ, maka Cₙ isomorfik dengan hasil kali Cₚᵢᵃⁱ untuk semua prima berbeda yang membagi n. Isomorfisme ini berlaku karena orde pangkat prima tersebut saling koprima. Untuk grup dengan beberapa faktor invarian, uraikan setiap faktor secara terpisah, lalu kumpulkan komponen yang berasal dari prima sama.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen p-prima suatu grup abelian berhingga adalah subgrup yang unsurnya berorde pangkat p. Notasi Cₚᵃ menunjukkan grup siklik berorde pᵃ. Penguraian ke komponen p-prima merupakan penguraian sebagai hasil kali langsung; orde komponen dari prima berbeda saling koprima.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan orde setiap Cₙ menjadi pangkat prima, lalu ganti Cₙ dengan hasil kali grup siklik berorde pangkat prima tersebut. Untuk mengekstrak komponen prima dari grup hasil kali, kumpulkan semua faktor yang berorde pangkat prima bersangkutan. Periksa bahwa hasil kali orde komponen sama dengan orde grup awal.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₆ × C₁₂ memiliki C₆ ≅ C₂ × C₃ dan C₁₂ ≅ C₄ × C₃, sebab 2 dan 3 koprima, demikian pula 4 dan 3. Komponen 2-prima ialah C₂ × C₄; komponen 3-prima ialah C₃ × C₃. Hasil akhir: C₆ × C₁₂ ≅ (C₂ × C₄) × (C₃ × C₃). Verifikasi: orde komponen 2 adalah 8, orde komponen 3 adalah 9, dan 8 × 9 sama dengan 72, yaitu 6 × 12. Latihan: Pecahkan C₄ × C₁₈ menjadi komponen 2-prima dan 3-primanya.</p>
<h4>Batas Cakupan</h4><p>Bagian ini menguraikan grup abelian berhingga yang sudah dinyatakan sebagai hasil kali grup siklik. Penguraian tersebut tidak mengubah orde grup dan tidak dengan sendirinya menyatakan bahwa setiap komponen prima siklik.</p>
<h4>Keterkaitan</h4><p>Pemecahan faktor invarian memperlihatkan komponen prima yang tersembunyi dalam bentuk rantai dan menyediakan pemeriksaan silang bagi penyelarasan eksponen. Sumber: Judson (2024), §13.1; Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10), Bab 11.</p>
</details>

<details>
<summary><h3>D. Menghindari duplikasi bentuk</h3></summary>
<p><strong>Catatan:</strong> Dua penulisan hasil kali siklik belum tentu mewakili tipe isomorfisme berbeda. Bentuk faktor invarian mencegah duplikasi dengan memberikan satu susunan baku untuk setiap grup abelian berhingga hingga isomorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali hasil kali siklik yang isomorfik dan membandingkan bentuknya dengan kriteria yang tepat.</p>
<h4>Poin bahasan</h4><p>Jika dua orde siklik koprima, hasil kali langsung kedua grup itu isomorfik dengan satu grup siklik yang ordenya merupakan hasil kali kedua orde. Karena itu, C₃ × C₄ dan C₁₂ bukan dua tipe berbeda. Sebaliknya, hasil kali dengan orde tidak koprima tidak boleh digabung begitu saja. Untuk membandingkan grup abelian berhingga, ubah keduanya ke bentuk faktor invarian, lalu bandingkan daftar orde faktor.</p>
<h4>Definisi &amp; notasi</h4><p>Dua grup disebut isomorfik jika terdapat bijeksi yang mempertahankan operasi grup. Simbol ≅ menyatakan isomorfisme. Bentuk faktor invarian adalah daftar orde siklik tak sepele yang memenuhi rantai keterbagian; daftar ini tunggal bagi grup abelian berhingga hingga isomorfisme.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan Cₐ × Cᵦ ≅ Cₐᵦ apabila a dan b koprima. Untuk membandingkan hasil kali yang lebih panjang, uraikan orde menjadi pangkat prima, selaraskan eksponen, lalu susun faktor invarian. Daftar faktor invarian yang sama memberikan grup abelian berhingga yang isomorfik; daftar berbeda menunjukkan grup-grup itu tidak isomorfik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 3 dan 4 koprima karena faktor primanya, 3 dan 2, berbeda. Maka C₃ × C₄ ≅ C₁₂. Kedua grup berorde 12 dan memiliki faktor invarian tunggal 12. Hasil akhir: Keduanya satu tipe isomorfisme, bukan dua tipe. Verifikasi: C₁₂ siklik, dan unsur yang merupakan pasangan pembangkit pada C₃ serta C₄ berorde kelipatan persekutuan terkecil 3 dan 4, yaitu 12. Latihan: Tentukan apakah C₂ × C₆ dan C₁₂ isomorfik dengan membandingkan bentuk faktor invarian.</p>
<h4>Batas Cakupan</h4><p>Kriteria daftar faktor invarian ini membandingkan grup abelian berhingga. Kesamaan orde saja tidak cukup untuk menyimpulkan isomorfisme, dan penggabungan faktor siklik mensyaratkan orde yang koprima.</p>
<h4>Keterkaitan</h4><p>Penghindaran duplikasi merupakan manfaat langsung ketunggalan bentuk faktor invarian. Kriteria ini melengkapi pemisahan komponen prima dan pemeriksaan orde. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>E. Siklik dalam bentuk faktor invarian</h3></summary>
<p><strong>Catatan:</strong> Orde grup yang besar tidak menjamin grup itu siklik. Dalam bentuk faktor invarian, kesiklikan dapat diperiksa dengan melihat banyaknya faktor tak sepele.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kapan grup abelian berhingga siklik menggunakan faktor invarian dan orde unsur.</p>
<h4>Poin bahasan</h4><p>Grup siklik berhingga Cₙ mempunyai bentuk faktor invarian dengan satu faktor tak sepele. Sebaliknya, jika bentuk faktor invarian grup hanya memiliki satu faktor tak sepele, grup itu siklik. Jika terdapat sekurang-kurangnya dua faktor dalam rantai, grup tersebut tidak siklik. Pada hasil kali langsung, orde unsur merupakan kelipatan persekutuan terkecil orde komponen unsurnya, sehingga tidak dapat melebihi eksponen grup.</p>
<h4>Definisi &amp; notasi</h4><p>Orde unsur g adalah bilangan bulat positif terkecil m sehingga gᵐ sama dengan unsur identitas. Eksponen grup berhingga adalah bilangan bulat positif terkecil e sehingga gᵉ sama dengan identitas untuk setiap unsur g. Grup siklik berorde n mempunyai unsur berorde n; karena itu, orde unsur terbesar sama dengan orde grup.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk Cₙ₁ × ⋯ × Cₙₖ, orde unsur (g₁, …, gₖ) adalah kelipatan persekutuan terkecil dari orde g₁, …, gₖ. Maka eksponen grup adalah kelipatan persekutuan terkecil n₁, …, nₖ. Bandingkan eksponen dengan orde grup: jika eksponen lebih kecil, tidak ada unsur yang dapat membangkitkan seluruh grup.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₂ × C₃₆ memiliki orde 2 × 36 sama dengan 72. Karena 2 membagi 36, eksponen grup adalah kelipatan persekutuan terkecil 2 dan 36, yaitu 36. Maka orde setiap unsur membagi 36, sehingga tidak ada unsur berorde 72. Hasil akhir: C₂ × C₃₆ tidak siklik meskipun berorde 72. Verifikasi: Bentuk faktor invariannya memiliki dua faktor tak sepele dan tidak ada unsur berorde sama dengan orde grup. Latihan: Tentukan apakah C₃ × C₁₅ siklik; gunakan bentuk faktor invarian atau eksponen.</p>
<h4>Batas Cakupan</h4><p>Kriteria ini berlaku bagi grup abelian berhingga dalam bentuk faktor invarian. Banyak faktor tak sepele menghalangi kesiklikan; alasannya diberikan oleh rantai keterbagian dan orde unsur, bukan oleh orde grup saja.</p>
<h4>Keterkaitan</h4><p>Kesiklikan menjadi uji sederhana bagi ketepatan bentuk faktor invarian dan menghubungkan struktur grup dengan orde unsur. Sumber: Gallian, <em>Contemporary Abstract Algebra</em> (ed. 10), Bab 11; Dummit &amp; Foote (ed. 3, 2004), §5.2.</p>
</details>
</details>

<details>
<summary><h2>Bab 7: Menghitung Tipe Abelian Orde Tertentu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung tipe isomorfisme grup abelian berhingga melalui partisi eksponen prima. Tipe-tipe berorde sama dibedakan dari bentuk faktor dan sifat unsurnya.</p>

<details>
<summary><h3>A. Partisi Eksponen</h3></summary>
<p><strong>Catatan:</strong> Tipe grup abelian berhingga ditentukan oleh pilihan komponen prima. Untuk setiap prima, pilihan itu berkaitan dengan partisi eksponen prima dalam orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan cara partisi eksponen menghasilkan tipe grup abelian berhingga dan menghitung tipe untuk orde 8.</p>
<h4>Poin bahasan</h4><p>Teorema dasar grup abelian berhingga menyatakan bahwa grup abelian berhingga merupakan hasil kali langsung grup siklik berorde prima pangkat, dengan bentuk tunggal hingga urutan faktor. Untuk orde prima pangkat pᵃ, partisi a mengindeks bentuk tersebut: setiap bagian λᵢ memberi faktor siklik Cₚ^λⁱ. Bagian biasanya ditulis menurun.</p>
<h4>Definisi &amp; notasi</h4><p>Partisi a ialah barisan bilangan bulat positif λ₁ ≥ λ₂ ≥ ⋯ ≥ λₖ dengan jumlah λ₁ + ⋯ + λₖ = a. Cₙ menyatakan grup siklik berorde n. Untuk orde 8 = 2³, partisi 3 ialah (3), (2,1), dan (1,1,1). Partisi itu masing-masing memberi C₈, C₄ × C₂, dan C₂ × C₂ × C₂.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk orde pᵃ, tulis semua partisi a, lalu ganti setiap bagian λ dengan faktor Cₚ^λ dan ambil hasil kali langsungnya. Untuk orde dengan beberapa prima, lakukan langkah tersebut bagi setiap eksponen prima dan gabungkan pilihannya. Teorema dasar menjamin tipe yang berbeda tanpa pengulangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 8 = 2³ mempunyai partisi (3), (2,1), (1,1,1), sehingga tipenya C₈, C₄ × C₂, dan C₂ × C₂ × C₂. Hasil akhir: terdapat tiga tipe abelian berorde 8. Verifikasi: ketiganya berorde 8 dan bereksponen 8, 4, dan 2, sehingga tidak isomorfik. Latihan: tuliskan partisi 4 dan bentuk grup terkait.</p>
<h4>Batas Cakupan</h4><p>Bagian ini membahas penghitungan tipe, bukan pembuktian lengkap teorema klasifikasi. Notasi hasil kali langsung digunakan hingga isomorfisme.</p>
<h4>Keterkaitan</h4><p>Partisi eksponen menjadi dasar penghitungan tipe berorde dengan beberapa faktor prima dan penyusunan bentuk normal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>B. Tiga Tipe Orde Delapan</h3></summary>
<p><strong>Catatan:</strong> Tiga partisi eksponen 3 menghasilkan tepat tiga tipe grup abelian berorde 8. Banyak unsur berorde tepat 2 membedakannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengidentifikasi tiga tipe abelian berorde 8 dan memeriksanya melalui jumlah unsur berorde tepat 2.</p>
<h4>Poin bahasan</h4><p>Partisi (3), (2,1), dan (1,1,1) memberi C₈, C₄ × C₂, dan C₂ × C₂ × C₂. Unsur berorde tepat 2 memenuhi 2x = 0, tetapi x ≠ 0, dalam notasi aditif. Banyak unsur yang memenuhi 2x = 0 diperoleh dari kernel perkalian dengan 2, kemudian dikurangi unsur identitas.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk grup abelian G, G[2] = {x ∈ G : 2x = 0} adalah subgrup unsur yang dimatikan oleh 2. Unsur bukan nol di G[2] berorde tepat 2. Banyak unsur berorde tertentu merupakan invarian isomorfisme karena isomorfisme mempertahankan orde unsur.</p>
<h4>Rumus &amp; prosedur</h4><p>Pada Cₙ, persamaan 2x = 0 mempunyai gcd(2,n) penyelesaian. Pada hasil kali langsung, banyak penyelesaian ialah hasil kali banyak penyelesaian tiap faktor. Kurangi satu untuk membuang identitas. Untuk C₈, C₄ × C₂, dan C₂³, banyak unsur di G[2] berturut-turut 2, 4, dan 8.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₄ × C₂ mempunyai 2 × 2 = 4 unsur yang memenuhi 2x = 0; setelah identitas dikeluarkan, ada 3 unsur berorde tepat 2. Hasil akhir: jumlah untuk C₈, C₄ × C₂, dan C₂³ berturut-turut 1, 3, dan 7. Verifikasi: nilainya |G[2]| − 1, yakni 2 − 1, 4 − 1, dan 8 − 1. Latihan: hitung |G[2]| untuk C₂ × C₂.</p>
<h4>Batas Cakupan</h4><p>Penghitungan ini membedakan ketiga tipe berorde 8, tetapi tidak menggeneralisasi rumus jumlah unsur berorde tertentu untuk semua grup abelian. Perhitungan memakai representasi hasil kali langsung dari klasifikasi.</p>
<h4>Keterkaitan</h4><p>Jumlah unsur berorde 2 menjadi uji sederhana untuk membedakan grup berorde sama. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>C. Tipe Orde Tujuh Puluh Dua</h3></summary>
<p><strong>Catatan:</strong> Komponen prima grup abelian berhingga dapat dipilih bebas. Karena itu, banyak tipe berorde 72 diperoleh dengan mengalikan banyak partisi bagi eksponen prima 2 dan 3.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung banyak tipe abelian berorde 72 dengan memisahkan komponen 2-prima dan 3-prima.</p>
<h4>Poin bahasan</h4><p>Faktorisasi prima 72 ialah 2³ · 3². Komponen 2-prima memiliki tiga kemungkinan, sesuai partisi 3: (3), (2,1), dan (1,1,1). Komponen 3-prima memiliki dua kemungkinan, sesuai partisi 2: (2) dan (1,1). Setiap pilihan komponen 2-prima dapat dipasangkan dengan setiap pilihan komponen 3-prima.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen p-prima Gₚ dari grup abelian berhingga G terdiri atas unsur yang ordonya merupakan pangkat p. Grup G adalah hasil kali langsung semua komponen Gₚ. Cₚᵏ menyatakan grup siklik berorde pᵏ; faktor siklik untuk dua prima berbeda dapat digabungkan jika ordonya koprima.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika |G| = ∏ pᵃᵖ, banyak tipe abelian berorde |G| ialah ∏ P(aₚ), dengan P(a) banyaknya partisi a. Di sini P(3) = 3 dan P(2) = 2, sehingga jumlahnya 3 × 2 = 6. Setiap pasangan pilihan memberi tepat satu tipe menurut ketunggalan komponen prima.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 72 = 2³ · 3²; eksponen 3 bagi prima 2 memiliki tiga partisi, yaitu (3), (2,1), (1,1,1), sedangkan eksponen 2 bagi prima 3 memiliki dua, yaitu (2), (1,1). Hasil akhir: 3 × 2 = 6 tipe abelian berorde 72. Verifikasi: komponen 2-prima dan 3-prima dapat dipilih bebas. Latihan: hitung banyak tipe untuk 108 = 2² · 3³ dengan cara sama. Kunci: 2 × 3 = 6.</p>
<h4>Batas Cakupan</h4><p>Rumus ini menghitung tipe isomorfisme, bukan banyak grup abelian pada himpunan tertentu. Hasil kali jumlah partisi bergantung pada klasifikasi grup abelian berhingga.</p>
<h4>Keterkaitan</h4><p>Pemisahan komponen prima memungkinkan penghitungan sistematis sebelum tipe ditulis dalam bentuk faktor invarian. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>D. Daftar Bentuk Normal Orde 72</h3></summary>
<p><strong>Catatan:</strong> Enam tipe berorde 72 dapat ditulis dalam bentuk faktor invarian. Bentuk ini diperoleh dengan menyelaraskan faktor prima dan menggabungkan faktor berorde koprima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun daftar lengkap bentuk faktor invarian grup abelian berorde 72.</p>
<h4>Poin bahasan</h4><p>Pasangkan tiga partisi eksponen 3 bagi prima 2 dengan dua partisi eksponen 2 bagi prima 3. Komponennya ialah C₈, C₄ × C₂, atau C₂³, serta C₉ atau C₃². Setelah dipasangkan, gabungkan faktor dengan Cₘ × Cₙ ≅ Cₘₙ apabila gcd(m,n) = 1. Urutkan faktor agar setiap orde membagi orde berikutnya.</p>
<h4>Definisi &amp; notasi</h4><p>Bentuk faktor invarian grup abelian berhingga ialah Cₙ₁ × ⋯ × Cₙᵣ dengan n₁ | n₂ | ⋯ | nᵣ. Faktor bernilai 1 boleh dihilangkan. Bentuk ini tunggal hingga isomorfisme, sehingga daftar lengkap tanpa pengulangan mengklasifikasikan semua tipe berorde tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menyelaraskan faktor, buat daftar setiap komponen prima dengan jumlah tempat sama, tambahkan faktor 1 di depan bila perlu, lalu kalikan orde pada posisi bersesuaian. Contoh: C₄ × C₂ × C₉ diselaraskan sebagai (1,2,4) dan (1,1,9), sehingga hasilnya C₂ × C₃₆. Periksa bahwa faktor pertama membagi faktor berikutnya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₈ × C₉ ≅ C₇₂ karena gcd(8,9) = 1. Hasil akhir: keenam bentuk ialah C₇₂, C₃ × C₂₄, C₂ × C₃₆, C₆ × C₁₂, C₂ × C₁₈, dan C₆ × C₆. Verifikasi: setiap bentuk berorde 72 dan faktor-faktornya memenuhi syarat pembagian; keenamnya berasal dari pasangan komponen prima berbeda. Latihan: ubah C₄ × C₂ × C₃² ke bentuk faktor invarian.</p>
<h4>Batas Cakupan</h4><p>Daftar ini terbatas pada grup abelian berorde 72. Kesamaan orde tidak cukup untuk menyimpulkan isomorfisme; bandingkan bentuk faktor invariannya.</p>
<h4>Keterkaitan</h4><p>Bentuk faktor invarian menyajikan hasil klasifikasi secara baku dan memeriksa ketunggalan tipe. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>E. Pemeriksaan Daftar Tipe</h3></summary>
<p><strong>Catatan:</strong> Invarian unsur dapat memastikan bahwa dua bentuk berorde sama tidak isomorfik. Banyak unsur yang dimatikan oleh 3 membedakan C₆ × C₁₂ dari C₂ × C₃₆.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguji perbedaan dua tipe berorde 72 dengan menghitung kernel perkalian dengan 3.</p>
<h4>Poin bahasan</h4><p>Untuk grup abelian aditif G, unsur yang dimatikan oleh 3 memenuhi 3x = 0. Himpunan ini adalah kernel homomorfisme x ↦ 3x. Isomorfisme membawa kernel tersebut ke kernel yang bersesuaian, sehingga banyak unsurnya merupakan invarian isomorfisme. Hitung faktor demi faktor pada hasil kali langsung.</p>
<h4>Definisi &amp; notasi</h4><p>G[3] = {x ∈ G : 3x = 0} menyatakan kernel perkalian dengan 3. Pada Cₙ, persamaan 3x = 0 mempunyai gcd(3,n) penyelesaian. Karena itu, pada hasil kali langsung, banyak unsur di G[3] ialah hasil kali banyak penyelesaian tiap faktor.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung gcd(3,n) untuk setiap faktor Cₙ, lalu kalikan hasilnya. Untuk C₆ × C₁₂, nilainya 3 × 3 = 9. Untuk C₂ × C₃₆, nilainya 1 × 3 = 3. Perbedaan ini membuktikan kedua grup tidak isomorfik, meskipun ordonya sama.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: pada C₆ × C₁₂, terdapat 3 unsur pada C₆ dan 3 unsur pada C₁₂ yang dimatikan oleh 3. Hasil akhir: |(C₆ × C₁₂)[3]| = 9, sedangkan |(C₂ × C₃₆)[3]| = 3. Verifikasi: banyak penyelesaian pada C₂ ialah gcd(3,2) = 1 dan pada C₃₆ ialah gcd(3,36) = 3. Latihan: hitung banyak unsur yang dimatikan oleh 2 pada C₄ × C₂.</p>
<h4>Batas Cakupan</h4><p>Invarian ini membedakan pasangan tersebut, tetapi satu perhitungan kernel belum tentu membedakan setiap pasangan grup. Daftar lengkap tetap bertumpu pada ketunggalan bentuk faktor invarian.</p>
<h4>Keterkaitan</h4><p>Kernel perkalian dengan prima menghubungkan bentuk faktor dengan jumlah unsur berorde yang membagi prima tersebut. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>
</details>

<details><summary><h2>Bab 8: Generator Minimum dan Torsi Abelian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembangkitan grup abelian, batas jumlah generator, dan unsur berorde hingga.</p>

<details>
<summary><h3>A. Generator dari faktor koordinat</h3></summary>
<p><strong>Catatan:</strong> Generator tiap faktor memberi cara langsung membangun produk langsung.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan generator produk langsung dari generator tiap faktor, serta membedakan keberadaan himpunan generator dari ketunggalannya.</p>
<h4>Poin bahasan</h4><p>Untuk grup abelian A dan B, operasi pada A × B dilakukan per koordinat. Jika A dibangkitkan oleh a₁, …, aₘ dan B oleh b₁, …, bₙ, maka (aᵢ, 0) dan (0, bⱼ) membangkitkan A × B. Koordinat nol membuat generator satu faktor tidak mengubah koordinat faktor lain. Himpunan ini belum tentu minimum: satu pasangan dapat membangkitkan beberapa koordinat sekaligus jika ordonya memungkinkan.</p>
<h4>Definisi &amp; notasi</h4><p>Cₙ menyatakan grup siklik aditif ℤ/nℤ, sedangkan 0 adalah identitas faktor bersangkutan. Himpunan S membangkitkan G jika setiap unsur G merupakan kombinasi linear berkoefisien bilangan bulat dari unsur S. Operasi produk langsung ialah (a, b) + (a′, b′) = (a + a′, b + b′).</p>
<h4>Rumus &amp; prosedur</h4><p>Jika A = ⟨a₁, …, aₘ⟩ dan B = ⟨b₁, …, bₙ⟩, maka A × B = ⟨(a₁, 0), …, (aₘ, 0), (0, b₁), …, (0, bₙ)⟩. Tulis unsur umum (a, b) = (a, 0) + (0, b), lalu uraikan tiap koordinat menggunakan generator faktor. Ini membuktikan keberadaan generator, bukan jumlah minimum.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam C₄ × C₂, ambil u = (1, 0) dan v = (0, 1). Unsur ku = (k mod 4, 0), sedangkan ℓv = (0, ℓ mod 2). Jadi (a, b) = au + bv untuk setiap a ∈ C₄ dan b ∈ C₂. Hasil akhir: ⟨u, v⟩ = C₄ × C₂. Verifikasi: ada 4 × 2 = 8 pasangan, semuanya tercakup. Latihan: Buktikan bahwa (1, 0) dan (0, 1) membangkitkan C₃ × C₆.</p>
<h4>Batas Cakupan</h4><p>Hasil ini berlaku bagi produk langsung dua grup dan dapat diterapkan berulang kali pada produk berhingga. Jumlah generator minimum belum ditentukan dan dapat lebih kecil daripada jumlah generator faktor.</p>
<h4>Keterkaitan</h4><p>Produk langsung menjadi dasar pemecahan grup abelian berhingga menjadi komponen siklik. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.1; Gallian (ed. 10, 2021), Bab 8.</p>
</details>

<details>
<summary><h3>B. Batas bawah lewat A/pA</h3></summary>
<p><strong>Catatan:</strong> Pemetaan ke A/pA memberi batas bawah jumlah generator.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan hasil bagi A/pA untuk membuktikan bahwa grup abelian tidak dapat dibangkitkan oleh terlalu sedikit unsur.</p>
<h4>Poin bahasan</h4><p>Untuk grup abelian A dan prima p, pA adalah subgrup semua kelipatan p dari unsur A. Hasil bagi A/pA menghilangkan informasi kelipatan p dan, dalam contoh yang sesuai, menjadi ruang vektor atas medan ℤ/pℤ. Jika A dibangkitkan oleh k unsur, bayangan unsur itu membangkitkan A/pA. Maka dimensi ruang hasil bagi memberi batas bawah bagi k. Tidak disyaratkan bahwa setiap generator A menghasilkan vektor bebas.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk A abelian dalam notasi aditif, pA = {pa : a ∈ A}. Kelas a + pA adalah bayangan a di A/pA. Jika A/pA adalah ruang vektor berdimensi d atas ℤ/pℤ, setiap himpunan pembangkitnya memiliki sekurang-kurangnya d unsur. Dalam grup berhingga berorde pangkat p, perkalian oleh p pada hasil bagi bernilai nol, sehingga hasil bagi itu merupakan ruang vektor atas ℤ/pℤ.</p>
<h4>Rumus &amp; prosedur</h4><p>Misalkan A = ⟨a₁, …, aₖ⟩. Setiap kelas dalam A/pA merupakan kombinasi linear kelas a₁ + pA, …, aₖ + pA dengan koefisien modulo p. Maka k ≥ dim(A/pA), jika hasil bagi itu ruang vektor berdimensi hingga. Untuk memperoleh batas, hitung pA, tentukan kelas bebas dalam hasil bagi, lalu hitung dimensinya.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil A = C₂ × C₂ × C₂ dan p = 2. Karena 2A = {0}, A/2A ≅ C₂³, ruang vektor berdimensi 3 atas ℤ/2ℤ. Hasil akhir: A memerlukan sekurang-kurangnya tiga generator; tiga generator koordinat cukup, jadi jumlah minimumnya tiga. Verifikasi: hasil bagi berdimensi 3 tidak dapat dibangkitkan oleh dua vektor. Latihan: Hitung dimensi A/2A untuk A = C₄ × C₂.</p>
<h4>Batas Cakupan</h4><p>Batas bawah ini tidak membuktikan bahwa d unsur membangkitkan A. Untuk memastikan batas tercapai, diperlukan informasi tambahan tentang struktur grup.</p>
<h4>Keterkaitan</h4><p>Metode hasil bagi melengkapi pemecahan grup abelian berhingga menjadi faktor siklik dan membantu mengenali jumlah faktor yang diperlukan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>C. Jumlah generator minimum berhingga</h3></summary>
<p><strong>Catatan:</strong> Komponen p-primer menentukan jumlah minimum generator grup abelian berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan jumlah minimum generator grup abelian berhingga melalui dekomposisi komponen p-primer.</p>
<h4>Poin bahasan</h4><p>Setiap grup abelian berhingga taktrivial dapat ditulis sebagai produk langsung grup siklik berorde pangkat prima. Untuk setiap prima p yang membagi orde grup, komponen p-primer dapat disusun sebagai produk Cₚᵃⁱ dengan eksponen positif aᵢ. Banyak faktornya memberi batas bawah jumlah generator, sebagaimana terlihat melalui hasil bagi oleh pA. Jumlah minimum generator seluruh grup sama dengan nilai terbesar banyak faktor p-primer, bukan jumlah faktor dari semua prima.</p>
<h4>Definisi &amp; notasi</h4><p>Komponen p-primer Aₚ terdiri atas unsur A yang ordonya merupakan pangkat p. Tuliskan Aₚ ≅ Cₚᵃ¹ × ··· × Cₚᵃʳₚ dengan setiap aᵢ ≥ 1. Bilangan rₚ adalah banyak faktor siklik dalam dekomposisi itu. Untuk grup trivial, jumlah minimum generator ditetapkan nol.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk grup abelian berhingga taktrivial A, jumlah generator minimum d(A) = maxₚ rₚ, dengan p merentang prima yang membagi |A|. Uraikan A menjadi faktor siklik, pisahkan tiap orde menjadi komponen p-primer, hitung rₚ, lalu ambil nilai terbesar. Generator komponen pada posisi sejajar dapat dipasangkan untuk membangun A dengan sebanyak nilai maksimum itu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A = C₂ × C₃₆. Komponen 2-primer ialah C₂ × C₄, sehingga r₂ = 2; komponen 3-primer ialah C₉, sehingga r₃ = 1. Maka d(A) = max(2, 1) = 2. Hasil akhir: dua generator cukup dan satu tidak cukup. Verifikasi: (1, 1) dan (1, 0) membangkitkan A, sebab selisihnya menghasilkan (0, 1), lalu keduanya menghasilkan generator kedua koordinat; batas bawah dua mengikuti r₂ = 2. Latihan: Tentukan d(C₄ × C₁₂).</p>
<h4>Batas Cakupan</h4><p>Rumus ini berlaku untuk grup abelian berhingga. Untuk grup abelian tak berhingga, jumlah generator minimum tidak ditentukan hanya dengan menghitung komponen p-primer berhingga.</p>
<h4>Keterkaitan</h4><p>Teorema struktur grup abelian berhingga menyediakan dekomposisi yang diperlukan, sedangkan hasil bagi A/pA memberi batas bawah. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>D. Subgrup torsi umum</h3></summary>
<p><strong>Catatan:</strong> Unsur torsi grup abelian membentuk subgrup, termasuk saat grupnya tak berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mendefinisikan subgrup torsi dan menentukan unsur-unsurnya pada produk grup abelian dengan faktor siklik berhingga.</p>
<h4>Poin bahasan</h4><p>Unsur torsi memiliki orde berhingga. Dalam grup abelian, jumlah dua unsur torsi tetap bertorsi: jika ma = 0 dan nb = 0 untuk bilangan bulat positif m dan n, maka mn(a + b) = 0. Lawan unsur torsi juga bertorsi, sehingga semua unsur torsi membentuk subgrup. Produk unsur berorde tak berhingga dengan unsur berorde berhingga dapat berorde tak berhingga; periksa setiap koordinat.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk grup abelian A dalam notasi aditif, subgrup torsi ditulis Tor(A) = {a ∈ A : na = 0 untuk suatu bilangan bulat positif n}. Grup disebut bebas torsi jika Tor(A) = {0}. Pada produk langsung, unsur nol memiliki semua koordinat nol dan kelipatan pasangan dihitung per koordinat.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam A × B, unsur (a, b) bertorsi jika dan hanya jika a dan b masing-masing bertorsi. Jika n(a, b) = (0, 0), maka na = 0 dan nb = 0. Sebaliknya, jika ma = 0 dan nb = 0, maka mn(a, b) = (0, 0). Gunakan kriteria ini untuk menguji setiap koordinat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada ℤ × C₆, unsur (m, c) bertorsi jika n(m, c) = (0, 0) untuk suatu n positif. Persamaan nm = 0 di ℤ memaksa m = 0, sedangkan setiap c ∈ C₆ memenuhi 6c = 0. Hasil akhir: Tor(ℤ × C₆) = {0} × C₆. Verifikasi: setiap (0, c) dimatikan oleh 6, dan unsur dengan m ≠ 0 tidak dapat dimatikan oleh bilangan positif. Latihan: Tentukan Tor(ℤ² × C₄).</p>
<h4>Batas Cakupan</h4><p>Kesimpulan bahwa unsur torsi membentuk subgrup menggunakan komutativitas. Dalam grup tak abelian, unsur berorde berhingga tidak selalu membentuk subgrup.</p>
<h4>Keterkaitan</h4><p>Subgrup torsi memisahkan bagian berorde hingga dari struktur grup abelian, termasuk grup yang dibangkitkan hingga. Sumber: Judson (2024), §13.1; Dummit &amp; Foote (ed. 3, 2004), §5.2.</p>
</details>

<details>
<summary><h3>E. Bebas torsi tidak selalu siklik</h3></summary>
<p><strong>Catatan:</strong> Bebas torsi tidak berarti siklik, sebagaimana ditunjukkan oleh ℤ².</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan bebas torsi dari siklik dengan memeriksa grup hasil kali ℤ × ℤ.</p>
<h4>Poin bahasan</h4><p>Grup bebas torsi tidak memiliki unsur taknol berorde berhingga, tetapi sifat itu tidak menjamin adanya satu generator. Dalam ℤ², penjumlahan dilakukan per koordinat; unsur (1, 0) dan (0, 1) tidak dapat diperoleh sebagai kelipatan bilangan bulat dari satu pasangan tetap. Jadi, ketiadaan torsi dan kesiklikan adalah sifat berbeda.</p>
<h4>Definisi &amp; notasi</h4><p>Grup abelian A bebas torsi jika na = 0, dengan n bilangan bulat positif, hanya mungkin untuk a = 0. Grup siklik memiliki g ∈ A sehingga A = ⟨g⟩ = {kg : k ∈ ℤ}. Grup ℤ² terdiri atas pasangan bilangan bulat dengan operasi (a, b) + (c, d) = (a + c, b + d).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan ℤ² bebas torsi, andaikan n(a, b) = (0, 0) dengan n positif. Maka na = nb = 0 di ℤ, sehingga a = b = 0. Untuk membuktikan ℤ² tidak siklik, andaikan satu pasangan (a, b) membangkitkan seluruh grup. Harus ada bilangan bulat r dan s sehingga r(a, b) = (1, 0) dan s(a, b) = (0, 1). Persamaan itu menghasilkan pertentangan.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika g = (a, b) membangkitkan ℤ², maka rg = (1, 0) memberi ra = 1 dan rb = 0, sehingga b = 0. Persamaan sg = (0, 1) memberi sa = 0 dan sb = 1, sehingga a = 0. Ini bertentangan dengan ra = 1. Hasil akhir: ℤ² tidak siklik. Verifikasi: n(a, b) = (0, 0) dengan n positif memaksa a = b = 0. Latihan: Buktikan bahwa ℤ³ bebas torsi dan tidak siklik.</p>
<h4>Batas Cakupan</h4><p>Contoh ini tidak menyatakan bahwa setiap grup bebas torsi tidak siklik; ℤ bebas torsi sekaligus siklik. Pembahasan dibatasi pada grup abelian dan contoh kisi bilangan bulat.</p>
<h4>Keterkaitan</h4><p>Contoh ini membedakan generator minimum dari torsi dan memberi konteks bagi klasifikasi grup abelian yang dibangkitkan hingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>
</details>

<details><summary><h2>Bab 9: Grup Abelian Dibangkitkan Hingga dan Peringkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas struktur grup abelian yang dibangkitkan oleh berhingga banyak unsur, peringkat bebas, dan batas penerapan teorema klasifikasi.</p>

<details>
<summary><h3>A. Pernyataan Dibangkitkan Hingga</h3></summary>
<p><strong>Catatan:</strong> Generator berhingga tidak berarti grupnya berhingga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami hipotesis “dibangkitkan hingga” dalam teorema klasifikasi grup abelian dan membedakannya dari syarat berhingga.</p>
<h4>Poin bahasan</h4><p>Grup abelian A dibangkitkan hingga jika terdapat unsur a₁, …, aₙ sehingga setiap unsur A merupakan kombinasi linear bulat unsur-unsur itu. Teorema struktur menyatakan bahwa A berbentuk ℤʳ × Cₙ₁ × ··· × Cₙₖ, dengan berhingga banyak faktor siklik berhingga. A tidak harus berhingga, sebab faktor ℤ dapat membuatnya tak berhingga. Jika tidak ada faktor ℤ, semua faktornya berhingga dan hasil kali tersebut berhingga.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk grup abelian A dan unsur a₁, …, aₙ, ⟨a₁, …, aₙ⟩ adalah subgrup semua jumlah k₁a₁ + ··· + kₙaₙ, dengan kᵢ ∈ ℤ. A dibangkitkan hingga jika A = ⟨a₁, …, aₙ⟩ untuk suatu n berhingga. Grup berhingga memiliki berhingga banyak unsur; kedua istilah itu menyatakan sifat berbeda.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah suatu daftar membangkitkan A, nyatakan unsur umum A sebagai kombinasi linear bulat dari daftar tersebut. Untuk menunjukkan ketakterhinggaan, cukup temukan subgrup siklik tak berhingga atau faktor ℤ. Bentuk klasifikasinya A ≅ ℤʳ × Cₙ₁ × ··· × Cₙₖ, dengan r ≥ 0 dan nᵢ ≥ 2; jika k = 0, tidak ada faktor berhingga.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil A = ℤ × C₆, dengan C₆ = ℤ/6ℤ. Unsur (1, 0) dan (0, 1) membangkitkan A, sebab (m, j) = m(1, 0) + j(0, 1), dengan j dibaca modulo 6. Hasil akhir: A dibangkitkan dua unsur, tetapi tak berhingga karena (m, 0) berbeda untuk setiap m ∈ ℤ. Verifikasi: (1, 0) berorde tak berhingga. Latihan: Tunjukkan bahwa ℤ × C₄ dibangkitkan oleh dua unsur dan tak berhingga.</p>
<h4>Batas Cakupan</h4><p>Pernyataan struktur memerlukan sifat abelian dan pembangkitan hingga. Banyaknya unsur dalam suatu daftar belum tentu jumlah minimum; pembahasan itu memerlukan konsep peringkat. Tidak semua grup abelian, khususnya grup aditif ℚ, memenuhi hipotesis pembangkitan hingga.</p>
<h4>Keterkaitan</h4><p>Subbab ini menyiapkan pemisahan bagian bebas dan bagian torsi dalam teorema struktur. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>B. Peringkat Bebas</h3></summary>
<p><strong>Catatan:</strong> Peringkat bebas mengukur banyaknya arah tak berhingga yang independen.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan faktor bebas ℤʳ dalam klasifikasi dan menghitung peringkat pada contoh dasar.</p>
<h4>Poin bahasan</h4><p>Grup ℤʳ adalah grup penjumlahan vektor bilangan bulat dengan r koordinat. Basis standar e₁, …, eᵣ membangkitkan ℤʳ dan independen atas ℤ: jika k₁e₁ + ··· + kᵣeᵣ = 0, semua kᵢ sama dengan nol. Untuk grup abelian dibangkitkan hingga, teorema struktur memberikan A ≅ ℤʳ × T, dengan T berhingga. Bilangan r disebut peringkat bebas; r tidak menghitung generator yang diperlukan untuk bagian torsi.</p>
<h4>Definisi &amp; notasi</h4><p>Peringkat bebas A adalah bilangan bulat r dalam dekomposisi A ≅ ℤʳ × T, dengan T grup berhingga. Untuk grup abelian dibangkitkan hingga, r ditentukan secara unik. Bagian bebas ℤʳ tak berhingga jika r &gt; 0; jika r = 0, A seluruhnya berhingga. Notasi ℤ⁰ berarti grup trivial.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam bentuk struktur A ≅ ℤʳ × Cₙ₁ × ··· × Cₙₖ, r adalah peringkat bebas. Alternatifnya, ruang vektor ℚ ⊗ℤ A memiliki dimensi r jika A dibangkitkan hingga. Untuk ℤʳ, r juga merupakan banyaknya unsur dalam basis bebas, bukan orde grup.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam ℤ², e₁ = (1, 0) dan e₂ = (0, 1) membangkitkan semua (a, b), sebab (a, b) = ae₁ + be₂. Jika ae₁ + be₂ = (0, 0), kesamaan koordinat memberi a = b = 0. Hasil akhir: ℤ² memiliki peringkat bebas 2 dan berorde tak berhingga. Verifikasi: Unsur (m, 0), untuk m ∈ ℤ, semuanya berbeda. Latihan: Tentukan peringkat bebas ℤ³ × C₈.</p>
<h4>Batas Cakupan</h4><p>Kesamaan banyaknya generator dengan peringkat tidak berlaku untuk sembarang grup atau daftar pembangkit. Peringkat di sini adalah peringkat bebas grup abelian dibangkitkan hingga. Teknik ruang vektor tersebut tidak menggantikan bukti teorema struktur atas ℤ.</p>
<h4>Keterkaitan</h4><p>Peringkat bebas adalah bagian tak berhingga dalam dekomposisi, sedangkan faktor siklik berhingga menyusun bagian torsi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>

<details>
<summary><h3>C. Bagian Torsi Ditentukan Secara Kanonis</h3></summary>
<p><strong>Catatan:</strong> Bagian torsi ditentukan oleh grup itu sendiri, walaupun suatu dekomposisi dapat memerlukan pilihan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bahwa unsur berorde berhingga membentuk subgrup yang dipertahankan oleh setiap isomorfisme.</p>
<h4>Poin bahasan</h4><p>Dalam grup abelian A, unsur torsi adalah unsur a yang memiliki kelipatan bulat positif sama dengan nol. Semua unsur torsi membentuk subgrup T(A). Jika φ: A → B adalah isomorfisme dan na = 0, maka nφ(a) = 0; φ mempertahankan orde unsur. Penerapan yang sama pada φ⁻¹ menunjukkan φ(T(A)) = T(B). Karena itu, struktur subgrup torsi yang berbeda membuktikan bahwa dua grup tidak isomorfik.</p>
<h4>Definisi &amp; notasi</h4><p>T(A) = {a ∈ A : na = 0 untuk suatu bilangan bulat n &gt; 0}. Untuk grup abelian dibangkitkan hingga, teorema struktur memberikan A ≅ ℤʳ × T(A), dengan T(A) berhingga. “Kanonis” berarti T(A) ditentukan melalui sifat intrinsik grup, bukan bahwa setiap pilihan faktor dalam dekomposisi harus sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membandingkan dua grup abelian dibangkitkan hingga, tentukan T(A), lalu bandingkan strukturnya sebagai grup. Isomorfisme membawa unsur berorde n ke unsur berorde n. Orde total T(A) saja tidak cukup sebagai pembeda; periksa, misalnya, eksponen atau banyaknya unsur pada setiap orde.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk A = ℤ × C₄, unsur (m, j) bertorsi tepat ketika m = 0, sehingga T(A) = {(0, 0), (0, 1), (0, 2), (0, 3)} ≅ C₄. Untuk B = ℤ × C₂ × C₂, T(B) = {0} × C₂ × C₂, berorde 4. Hasil akhir: A dan B tidak isomorfik. Verifikasi: T(A) memiliki unsur berorde 4, sedangkan setiap unsur tak nol T(B) berorde 2. Latihan: Tentukan T(ℤ² × C₆).</p>
<h4>Batas Cakupan</h4><p>Argumen ini membedakan kedua contoh tanpa mengandalkan ketunggalan seluruh daftar faktor siklik. Untuk grup abelian yang tidak dibangkitkan hingga, subgrup torsi tetap terdefinisi, tetapi teorema struktur di sini tidak otomatis berlaku.</p>
<h4>Keterkaitan</h4><p>Bagian torsi melengkapi faktor bebas dan menjadi invarian penting dalam klasifikasi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>D. Mengapa ℚ Bukan Grup Abelian Dibangkitkan Hingga</h3></summary>
<p><strong>Catatan:</strong> Setiap daftar hingga bilangan rasional hanya membangkitkan penyebut yang terkendali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan bahwa grup aditif ℚ tidak dibangkitkan oleh berhingga banyak unsur.</p>
<h4>Poin bahasan</h4><p>Operasi pada ℚ di sini adalah penjumlahan. Andaikan q₁, …, qₙ membangkitkan ℚ. Penyebutnya berhingga banyak, sehingga memiliki kelipatan persekutuan positif D. Tulis setiap qᵢ sebagai aᵢ/D, dengan aᵢ ∈ ℤ. Semua kombinasi linear bulat qᵢ berada dalam (1/D)ℤ. Namun, ℚ memuat rasional di luar himpunan itu, sehingga timbul kontradiksi. Pembuktian ini berlaku untuk setiap daftar pembangkit.</p>
<h4>Definisi &amp; notasi</h4><p>Grup aditif ℚ adalah himpunan bilangan rasional dengan operasi penjumlahan dan unsur nol 0. Subgrup yang dibangkitkan q₁, …, qₙ terdiri atas k₁q₁ + ··· + kₙqₙ, dengan kᵢ ∈ ℤ. Untuk D bilangan bulat positif, (1/D)ℤ = {m/D : m ∈ ℤ} merupakan subgrup aditif ℚ.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih D sebagai kelipatan persekutuan positif penyebut qᵢ dalam bentuk pecahan tereduksi. Maka Dqᵢ ∈ ℤ untuk setiap i, sehingga D kali setiap kombinasi bulat generator merupakan bilangan bulat. Jadi, subgrup yang dibangkitkan berada di dalam (1/D)ℤ. Bilangan 1/(2D) tidak berada di dalamnya, sebab 1/(2D) = m/D mengharuskan m = 1/2, yang bukan bilangan bulat.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk daftar 1/2 dan 1/3, ambil D = 6. Setiap kombinasi bulat berada dalam (1/6)ℤ; khususnya, 1/12 tidak berada di sana. Hasil akhir: daftar tersebut tidak membangkitkan ℚ. Verifikasi: Jika 1/12 = m/6, maka m = 1/2, bertentangan dengan m ∈ ℤ. Latihan: Buktikan bahwa ⟨1/4, 1/10⟩ tidak sama dengan ℚ.</p>
<h4>Batas Cakupan</h4><p>Argumen penyebut ini membahas pembangkitan sebagai grup aditif atas ℤ. Argumen tersebut tidak menyatakan bahwa ℚ tidak dibangkitkan oleh satu unsur sebagai ruang vektor atas ℚ; dalam konteks itu, 1 membangkitkan ℚ. Struktur skalar yang digunakan mengubah pertanyaannya.</p>
<h4>Keterkaitan</h4><p>Contoh ℚ memperlihatkan bahwa sifat abelian saja tidak cukup untuk menerapkan teorema klasifikasi grup abelian dibangkitkan hingga. Sumber: Judson (2024), §13.1; Dummit &amp; Foote (ed. 3, 2004), §5.2.</p>
</details>

<details>
<summary><h3>E. Batas Pembuktian Dekomposisi Menurut Peringkat</h3></summary>
<p><strong>Catatan:</strong> Teorema struktur tidak dapat diterapkan sebelum hipotesis pembangkitan hingga dibuktikan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan contoh yang memenuhi hipotesis dekomposisi dari contoh yang gagal memenuhi syaratnya.</p>
<h4>Poin bahasan</h4><p>Untuk grup abelian dibangkitkan hingga, teorema struktur menyatakan A ≅ ℤʳ × Cₙ₁ × ··· × Cₙₖ, dengan faktor siklik berhingga yang dapat disusun dalam bentuk faktor invarian. Sebelum menerapkannya, pastikan A abelian dan dibangkitkan hingga. A = ℤ × C₆ memenuhi kedua syarat, sedangkan ℚ aditif abelian tetapi tidak dibangkitkan hingga. Jadi, pada ℚ, syarat gagal sebelum penentuan r atau faktor torsinya.</p>
<h4>Definisi &amp; notasi</h4><p>Hipotesis teorema struktur adalah bahwa A merupakan grup abelian dan dibangkitkan oleh berhingga banyak unsur. Peringkat bebas r dan bagian torsi T(A) merupakan keluaran dekomposisi bagi grup yang memenuhi hipotesis. Kesimpulan teorema tidak boleh digunakan untuk menentukan bentuk ℚ sebelum pembangkitan hingganya dibuktikan.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa berurutan: pastikan operasi membentuk grup abelian, buktikan adanya daftar pembangkit berhingga, lalu gunakan teorema struktur untuk memperoleh ℤʳ × T(A). Jika langkah kedua gagal, prosedur berhenti. Untuk ℚ, pembuktian subbab D menolak adanya daftar tersebut; karena itu, tidak sah menuliskan dekomposisi teorema untuk ℚ atau menafsirkan parameter r dari teorema itu.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A = ℤ × C₆ dibangkitkan oleh (1, 0) dan (0, 1); selain itu, A ≅ ℤ × C₆, sehingga r = 1 dan bagian torsinya C₆. Untuk ℚ, andaikan ada n generator dan ambil D sebagai kelipatan persekutuan penyebutnya. Semua kombinasi berada dalam (1/D)ℤ, tetapi 1/(2D) tidak berada di dalamnya. Hasil akhir: teorema berlaku pada A, tetapi tidak dapat diterapkan pada ℚ. Verifikasi: ℚ tidak memenuhi hipotesis pembangkitan hingga. Latihan: Nyatakan hipotesis mana yang gagal untuk ℚ.</p>
<h4>Batas Cakupan</h4><p>Ketidakberlakuan teorema pada ℚ bukan bukti bahwa ℚ tidak memiliki struktur, melainkan bahwa klasifikasi tersebut memiliki domain penerapan terbatas. Klaim tentang bentuk lain atau invarian grup abelian yang tidak dibangkitkan hingga memerlukan teorema tersendiri.</p>
<h4>Keterkaitan</h4><p>Perbandingan ini merangkum peran hipotesis, peringkat bebas, dan bagian torsi dalam teorema struktur. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Judson (2024), §13.1.</p>
</details>
</details>

<details><summary><h2>Bab 10: Teorema Cauchy dan Unsur Berorde Prima</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa setiap bilangan prima yang membagi orde grup berhingga menjadi orde suatu unsur, lalu menghubungkan unsur itu dengan subgrup siklik.</p>

<details>
<summary><h3>A. Pernyataan Teorema Cauchy</h3></summary>
<p><strong>Catatan:</strong> Teorema Cauchy menghubungkan keterbagian orde grup dengan keberadaan unsur berorde prima.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami Teorema Cauchy, syarat bilangan prima, dan penerapannya pada grup berhingga berorde 30.</p>
<h4>Poin bahasan</h4><p>Jika G grup berhingga dan p bilangan prima yang membagi |G|, terdapat g ∈ G berorde p. Syarat prima penting: teorema tidak menyatakan bahwa setiap pembagi komposit orde G menjadi orde unsur. Untuk |G| sama dengan 30, pembagi prima yang relevan adalah 2, 3, dan 5. Teorema diterapkan terpisah pada tiap prima, sehingga menjamin unsur berorde 2, 3, dan 5, yang tidak harus sama.</p>
<h4>Definisi &amp; notasi</h4><p>Orde grup berhingga G ditulis |G|; orde unsur g adalah bilangan positif terkecil n dengan gⁿ sama dengan e, ditulis |g|. Bilangan prima p membagi |G| berarti |G| sama dengan pk untuk suatu bilangan bulat k. Teorema Cauchy menyatakan bahwa setiap prima p yang membagi orde grup berhingga G adalah orde suatu g ∈ G. Unsur e berorde 1, sehingga bukan unsur yang dijamin teorema.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan orde grup, pilih faktor prima p, pastikan p membagi |G|, lalu simpulkan adanya g berorde p. Jika |G| sama dengan 30, faktornya 2 · 3 · 5. Karena ketiganya prima dan membagi 30, Cauchy memberi unsur berorde 2, 3, dan 5. Angka 6 juga membagi 30, tetapi bukan prima sehingga tidak memenuhi hipotesis. Ini tidak membuktikan bahwa unsur berorde 6 tidak ada: pada grup siklik berorde 30, unsur itu ada.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk |G| sama dengan 30, 30 sama dengan 2 · 15, 3 · 10, dan 5 · 6. Hasil akhir: Ada unsur berorde 2, 3, dan 5. Verifikasi: Ketiganya prima dan membagi 30; 6 komposit sehingga bukan masukan langsung teorema. Latihan: Sebutkan orde unsur yang dijamin Cauchy jika |G| sama dengan 42, dan jelaskan mengapa 6 tidak termasuk kesimpulan langsung.</p>
<h4>Batas Cakupan</h4><p>Teorema menjamin setidaknya satu unsur untuk setiap prima yang membagi orde grup. Teorema tidak menentukan banyaknya atau keunikannya, maupun menjamin unsur berorde setiap pembagi komposit.</p>
<h4>Keterkaitan</h4><p>Penghitungan tuple yang diputar pada subbab berikutnya memberikan bukti Teorema Cauchy. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>B. Tupel berproduk identitas</h3></summary>
<p><strong>Catatan:</strong> Tuple berhasil kali identitas membentuk objek berhingga yang dapat dihitung dan dipermutasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun himpunan tuple dalam bukti Cauchy dan menghitung kardinalitasnya dengan memilih p − 1 komponen secara bebas.</p>
<h4>Poin bahasan</h4><p>Ambil grup berhingga G dan prima p yang membagi |G|. Pertimbangkan p-tuple berurutan (g₁, …, gₚ) yang hasil kali komponennya sama dengan e. Periksa banyaknya tuple dan kestabilan syarat ketika komponen diputar. Dalam grup yang tidak komutatif, urutan perkalian tidak boleh diubah. Setelah g₁ sampai gₚ₋₁ dipilih, persamaan hasil kali identitas menentukan gₚ secara tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Tetapkan X sebagai himpunan semua (g₁, …, gₚ) ∈ Gᵖ dengan g₁g₂ ··· gₚ sama dengan e. Gᵖ adalah himpunan p-tuple dengan komponen di G. Untuk pilihan bebas g₁, …, gₚ₋₁, komponen terakhir harus gₚ sama dengan (g₁g₂ ··· gₚ₋₁)⁻¹. Invers ini ada dan tunggal karena G grup; pilihan awal menentukan tepat satu anggota X.</p>
<h4>Rumus &amp; prosedur</h4><p>Masing-masing p − 1 komponen awal memiliki |G| pilihan, sehingga |X| sama dengan |G|ᵖ⁻¹. Untuk membentuk anggota X, pilih g₁, …, gₚ₋₁, hitung a sama dengan g₁g₂ ··· gₚ₋₁ menurut urutan, lalu tetapkan gₚ sama dengan a⁻¹. Hasil kali seluruh komponen adalah aa⁻¹ sama dengan e. Jika p membagi |G|, p juga membagi |G|ᵖ⁻¹ dan |X|. Perhitungan ini digunakan untuk membandingkan ukuran orbit rotasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil p sama dengan 3 dan G sama dengan grup siklik {e, a, a²}, dengan a³ sama dengan e. Pilih g₁ sama dengan a dan g₂ sama dengan a²; hasil kalinya e, sehingga g₃ harus e. Hasil akhir: (a, a², e) ∈ X dan |X| sama dengan 3² sama dengan 9. Verifikasi: a · a² · e sama dengan e. Latihan: Untuk p sama dengan 2 dan |G| sama dengan 6, nyatakan |X| dan rumuskan komponen kedua setelah g₁ dipilih.</p>
<h4>Batas Cakupan</h4><p>Perhitungan berlaku untuk grup berhingga dan tuple berurutan. Rumus komponen terakhir memakai invers hasil kali dalam urutan yang ditetapkan; komutativitas tidak diasumsikan. Keberadaan unsur berorde p belum disimpulkan.</p>
<h4>Keterkaitan</h4><p>Rotasi tuple membagi X menjadi orbit berukuran satu atau p. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>C. Rotasi tupel mempertahankan X</h3></summary>
<p><strong>Catatan:</strong> Rotasi siklik mempertahankan syarat hasil kali identitas, sekalipun grup tidak komutatif.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memverifikasi bahwa rotasi mendefinisikan pemetaan pada X dan memahami mengapa bukti tidak memerlukan komutativitas.</p>
<h4>Poin bahasan</h4><p>Definisikan T(g₁, …, gₚ) sama dengan (g₂, …, gₚ, g₁). Jika hasil kali awal e, hasil kali g₂ ··· gₚ sama dengan g₁⁻¹. Maka hasil kali setelah rotasi adalah g₁⁻¹g₁, yakni e. Jadi T(X) ⊆ X. Setelah p rotasi, tuple kembali ke susunan awal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk p-tuple, T adalah rotasi kiri satu posisi; Tᵖ adalah komposisi T sebanyak p kali. Orbit tuple terdiri atas hasil penerapan T berulang kali. Syarat X adalah hasil kali komponen berurutan sama dengan e. Identitas yang mendasari pemeriksaan ialah g₁⁻¹(g₁g₂ ··· gₚ)g₁ sama dengan g₂ ··· gₚg₁.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika g₁g₂ ··· gₚ sama dengan e, maka g₁⁻¹(g₁g₂ ··· gₚ)g₁ sama dengan g₁⁻¹eg₁ sama dengan e. Penyederhanaan ruas kiri memberi g₂ ··· gₚg₁ sama dengan e. Jadi T memetakan X ke X dan Tᵖ adalah pemetaan identitas. Karena p prima, panjang orbit membagi p, sehingga hanya 1 atau p. Orbit berukuran satu tepat ketika tuple tidak berubah setelah satu rotasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk p sama dengan 3 dan tuple (a, b, c) dengan abc sama dengan e, diperoleh bc sama dengan a⁻¹. Hasil kali rotasinya bca sama dengan a⁻¹a sama dengan e. Hasil akhir: (b, c, a) ∈ X. Verifikasi: Identitas umum di atas berlaku tanpa menukar urutan faktor. Latihan: Untuk p sama dengan 5, tuliskan rumus rotasi satu langkah dan jelaskan mengapa lima rotasi mengembalikan tuple semula.</p>
<h4>Batas Cakupan</h4><p>Argumen membuktikan kestabilan X dan batas ukuran orbit, tetapi belum menghitung banyaknya titik tetap. Keanggotaan X bergantung pada hasil kali berurutan, bukan pada asumsi komutatif.</p>
<h4>Keterkaitan</h4><p>Orbit berukuran p tidak memengaruhi keterbagian jumlah titik tetap; titik tetap menjadi sumber unsur yang dicari. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>D. Titik tetap rotasi</h3></summary>
<p><strong>Catatan:</strong> Titik tetap rotasi adalah tuple konstan, dan tuple konstan di X menyandikan akar p dari identitas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan titik tetap rotasi dengan persamaan gᵖ sama dengan e dan menyimpulkan adanya unsur nonidentitas berorde p.</p>
<h4>Poin bahasan</h4><p>Tuple yang tetap oleh satu rotasi memiliki semua komponen sama, sehingga berbentuk (g, …, g). Tuple itu berada di X tepat ketika gᵖ sama dengan e. Jadi titik tetap berkorespondensi satu-satu dengan unsur g ∈ G yang memenuhi persamaan tersebut. Banyak titik tetap kongruen dengan |X| modulo p karena orbit lain berukuran p. Karena p membagi |X|, banyak titik tetap juga habis dibagi p. Tuple konstan (e, …, e) adalah titik tetap; keterbagian itu memaksa adanya titik tetap lain.</p>
<h4>Definisi &amp; notasi</h4><p>Titik tetap T adalah x ∈ X dengan T(x) sama dengan x. Orde g sama dengan p jika gᵖ sama dengan e dan g ≠ e, sebab p prima. Misalkan F banyaknya titik tetap. X terurai menjadi orbit berukuran satu atau p, sehingga |X| sama dengan F ditambah kelipatan p. Karena p membagi |X|, p membagi F.</p>
<h4>Rumus &amp; prosedur</h4><p>Dari |X| sama dengan |G|ᵖ⁻¹ dan p membagi |G|, diperoleh p membagi |X|. Orbit titik tetap menyumbang satu anggota, sedangkan orbit lain menyumbang p anggota. Maka F kongruen dengan |X| modulo p, sehingga p membagi F. Karena F ≥ p, ada titik tetap selain (e, …, e). Titik itu berbentuk (g, …, g), dengan gᵖ sama dengan e dan g ≠ e. Orde g bukan 1; karena membagi p dan p prima, |g| sama dengan p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk p sama dengan 3 dan |G| sama dengan 6, |X| sama dengan 6² sama dengan 36. Jika F titik tetap, penguraian orbit memberi 36 sama dengan F ditambah 3k untuk suatu bilangan bulat k; jadi 3 membagi F. Hasil akhir: F sekurang-kurangnya 3, sehingga selain tuple identitas ada tuple tetap nonidentitas. Verifikasi: Tuple itu memberi g³ sama dengan e dan g ≠ e, sehingga |g| sama dengan 3. Latihan: Jelaskan mengapa F sama dengan 1 bertentangan dengan 3 membagi F.</p>
<h4>Batas Cakupan</h4><p>Bukti memakai p prima untuk pembagian ukuran orbit dan penentuan orde g. Kesimpulannya adalah keberadaan, bukan jumlah pasti unsur berorde p; titik tetap dapat memuat lebih dari p tuple.</p>
<h4>Keterkaitan</h4><p>Langkah ini menuntaskan Teorema Cauchy melalui penghitungan orbit, lalu menghasilkan subgrup siklik yang dibangkitkan oleh g. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>E. Subgrup dari Teorema Cauchy</h3></summary>
<p><strong>Catatan:</strong> Unsur berorde prima menghasilkan subgrup siklik dengan orde yang sama.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan Teorema Cauchy untuk memastikan adanya subgrup berorde 5 dalam setiap grup berorde 20.</p>
<h4>Poin bahasan</h4><p>Misalkan G grup dengan |G| sama dengan 20. Bilangan 5 prima dan membagi 20, sehingga Teorema Cauchy memberi g ∈ G berorde 5. Subgrup ⟨g⟩ terdiri atas e dan pangkat g sampai g⁴. Semua unsur itu berbeda karena orde g adalah 5, sehingga ⟨g⟩ memiliki tepat lima unsur. Kesimpulan tidak memerlukan G siklik atau abelian, dan tidak menyatakan subgrup itu tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>⟨g⟩ sama dengan {e, g, g², …}, yaitu subgrup siklik yang dibangkitkan g. Jika |g| sama dengan 5, g⁵ sama dengan e dan pangkat g⁰, g¹, g², g³, g⁴ berbeda. Maka ⟨g⟩ sama dengan {e, g, g², g³, g⁴} dan |⟨g⟩| sama dengan 5. Teorema Lagrange juga memastikan orde subgrup membagi orde grup; 5 membagi 20.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa bahwa 5 prima dan membagi |G|. Terapkan Cauchy untuk memperoleh g dengan |g| sama dengan 5. Bentuk ⟨g⟩ dan hitung elemennya: e, g, g², g³, g⁴. Pangkat kelima kembali ke e, sedangkan pangkat bereksponen 1 sampai 4 tidak sama dengan e, sebab bertentangan dengan |g| sama dengan 5. Jadi subgrup berorde 5 terbentuk.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk grup mana pun G dengan |G| sama dengan 20, 20 sama dengan 5 · 4. Cauchy memberi g berorde 5, lalu ⟨g⟩ sama dengan {e, g, g², g³, g⁴}. Hasil akhir: G memiliki subgrup berorde 5. Verifikasi: Lima pangkat yang ditampilkan berbeda dan tertutup terhadap operasi karena g⁵ sama dengan e. Latihan: Jika |G| sama dengan 35, tentukan orde subgrup siklik yang dijamin Cauchy melalui prima 7.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan hanya menjamin setidaknya satu subgrup berorde 5. Bukti tidak menentukan banyaknya subgrup, apakah subgrup itu normal, atau hubungannya dengan subgrup lain dalam G.</p>
<h4>Keterkaitan</h4><p>Teorema Cauchy menjadi langkah awal mempelajari subgrup berorde prima; teorema Sylow memberi informasi lebih terperinci tentang subgrup berorde pangkat prima tertinggi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Gallian (ed. 10, 2021), Bab 23.</p>
</details>
</details>

<details><summary><h2>Bab 11: Sylow: Keberadaan Subgrup p Maksimal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan keberadaan subgrup Sylow melalui aksi grup pada himpunan bagian berukuran pangkat p.</p>

<details>
<summary><h3>A. Definisi subgrup p-Sylow</h3></summary>
<p><strong>Catatan:</strong> Orde subgrup Sylow ditentukan oleh pangkat tertinggi p yang membagi orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menetapkan arti subgrup Sylow p dan membedakannya dari subgrup p yang lebih kecil. Menghitung orde target dari faktorisasi orde grup, lalu menerapkannya pada grup berorde 72.</p>
<h4>Poin bahasan</h4><p>Subgrup p adalah subgrup yang ordonya berupa pangkat p. Jika |G| = pᵃm dengan p ∤ m, subgrup Sylow p berorde pᵃ. Teorema Sylow menjamin keberadaannya. Istilah maksimal merujuk pada orde terbesar di antara subgrup p, bukan pada keunikan atau kenormalan. Subgrup Sylow p tidak harus tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk bilangan prima p, tulis |G| = pᵃm dengan a ≥ 0 dan p ∤ m. Subgrup P ≤ G disebut subgrup Sylow p jika |P| = pᵃ. Menurut teorema Lagrange, setiap subgrup p dari G berorde paling besar pᵃ. Notasi nₚ menyatakan banyaknya subgrup Sylow p dalam G.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan |G|, ambil pangkat tertinggi p yang membagi |G|, lalu tentukan orde target pᵃ. Untuk |G| = 72 = 2³·3², orde Sylow 2 adalah 8 dan orde Sylow 3 adalah 9. Kedua orde membagi 72; faktor sisanya berturut-turut 9 dan 8.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: 72 = 2³·3², sehingga target Sylow 2 ialah 2³ = 8 dan target Sylow 3 ialah 3² = 9. Hasil akhir: Orde kedua jenis subgrup Sylow itu berturut-turut 8 dan 9. Verifikasi: 8 dan 9 membagi 72. Tidak ada subgrup 2 berorde 16 atau subgrup 3 berorde 27 karena ordonya tidak membagi 72. Latihan: Tentukan orde Sylow 2 dan Sylow 5 jika |G| = 100.</p>
<h4>Batas Cakupan</h4><p>Bagian ini mendefinisikan orde Sylow, tetapi belum membuktikan keberadaan atau menghitung nₚ. Definisi saja tidak menyimpulkan bahwa subgrup Sylow normal. Pembuktian keberadaan dan pembahasan stabilizer menyusul.</p>
<h4>Keterkaitan</h4><p>Penguraian orde menjadi pᵃm menjadi masukan bagi pembuktian keberadaan Sylow dan penghitungan aksi pada himpunan bagian. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>B. Pernyataan keberadaan Sylow</h3></summary>
<p><strong>Catatan:</strong> Teorema keberadaan diperoleh dengan mencari orbit yang ukurannya tidak habis dibagi p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Merumuskan teorema keberadaan subgrup Sylow dan memahami cara memperoleh stabilizer berorde tepat pᵃ. Menafsirkan target Sylow 2 untuk grup berorde 20 sebagai 4.</p>
<h4>Poin bahasan</h4><p>Jika |G| = pᵃm dan p ∤ m, G memiliki subgrup berorde pᵃ. Salah satu pembuktiannya menggunakan himpunan bagian G yang berukuran pᵃ, dengan aksi perkalian kiri oleh G. Lemma penghitungan menunjukkan bahwa banyak himpunan bagian tersebut tidak habis dibagi p. Jadi ada orbit yang ukurannya tidak habis dibagi p. Stabilizer anggota orbit itu memiliki orde yang habis dibagi pᵃ, sedangkan aksinya pada himpunan bagian membatasi ordonya hingga pᵃ.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk X = {S ⊆ G : |S| = pᵃ}, aksi kiri G didefinisikan oleh g·S = {gs : s ∈ S}. Stabilizer S ialah Gₛ = {g ∈ G : gS = S}. Teorema orbit-stabilizer memberi |Gₛ| = |G|/|G·S|. Lemma yang digunakan menyatakan bahwa koefisien binomial C(pᵃm, pᵃ) kongruen dengan m modulo p.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena p ∤ m, lemma memberi p ∤ |X|. Jika semua orbit berukuran kelipatan p, jumlah ukuran orbit, sehingga |X|, juga kelipatan p. Ini bertentangan dengan lemma. Maka ada S dengan p ∤ |G·S|. Dari |G| = pᵃm dan rumus orbit-stabilizer, pᵃ membagi |Gₛ|. Di sisi lain, Gₛ bertindak bebas pada S melalui perkalian kiri, sehingga |Gₛ| membagi |S| = pᵃ. Jadi |Gₛ| = pᵃ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk |G| = 20 = 2²·5, pangkat tertinggi 2 yang membagi 20 ialah 2². Hasil akhir: Teorema menjamin subgrup Sylow 2 berorde 4. Verifikasi: 4 membagi 20 dan 2 ∤ 5. Latihan: Tentukan orde subgrup Sylow 5 yang dijamin teorema jika |G| = 20.</p>
<h4>Batas Cakupan</h4><p>Pembuktian ini menetapkan keberadaan, bukan jumlah atau keunikan subgrup Sylow. Kongruensi koefisien binomial dalam lemma dijelaskan pada pembahasan aksi. Stabilizer yang diperoleh tidak harus normal.</p>
<h4>Keterkaitan</h4><p>Teorema keberadaan menjadi dasar untuk menamai stabilizer berorde pᵃ sebagai subgrup Sylow. Sumber: Judson (2024), §15.1; Gallian (ed. 10, 2021), Bab 23.</p>
</details>

<details>
<summary><h3>C. Aksi pada subhimpunan berukuran pᵃ</h3></summary>
<p><strong>Catatan:</strong> Penghitungan himpunan bagian mendahului kesimpulan tentang ukuran stabilizer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan aksi G pada himpunan bagian berukuran pᵃ dan membuktikan lemma penghitungan untuk argumen keberadaan. Tidak menganggap tanpa bukti bahwa stabilizer suatu himpunan bagian langsung berorde pᵃ.</p>
<h4>Poin bahasan</h4><p>G bertindak pada X = {S ⊆ G : |S| = pᵃ} melalui g·S = gS. Ukuran X adalah C(pᵃm, pᵃ). Untuk menunjukkan bahwa ukuran ini tidak habis dibagi p, gunakan aritmetika polinom modulo p. Dalam medan berkarakteristik p, (1 + x)ᵖᵃ = 1 + xᵖᵃ. Karena itu, koefisien xᵖᵃ dalam (1 + x)ᵖᵃᵐ sama dengan koefisien xᵖᵃ dalam (1 + xᵖᵃ)ᵐ.</p>
<h4>Definisi &amp; notasi</h4><p>C(N, k) menyatakan banyaknya himpunan bagian berukuran k dari himpunan berukuran N. Dalam kongruensi modulo p, identitas polinom tadi memberi C(pᵃm, pᵃ) ≡ C(m, 1) ≡ m (mod p). Karena p ∤ m, diperoleh p ∤ |X|. Semua himpunan bagian dalam X berukuran tepat pᵃ.</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung |X| = C(pᵃm, pᵃ), lalu reduksi modulo p dengan identitas (1 + x)ᵖᵃᵐ = (1 + xᵖᵃ)ᵐ. Perbandingan koefisien xᵖᵃ memberi |X| ≡ m (mod p). Uraikan X menjadi orbit-orbit G. Jika semua orbit berukuran kelipatan p, jumlah ukurannya juga kelipatan p, padahal |X| bukan kelipatan p. Jadi ada orbit yang ukurannya tidak habis dibagi p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk p = 2, a = 1, dan m = 3, |G| = 6 dan banyak subset dua unsur ialah C(6, 2) = 15. Hasil akhir: 15 ≡ 1 (mod 2), sesuai dengan m = 3 ≡ 1 (mod 2). Verifikasi: 15 tidak habis dibagi 2. Latihan: Periksa kongruensi C(12, 4) ≡ 3 (mod 2) dengan p = 2, a = 2, dan m = 3.</p>
<h4>Batas Cakupan</h4><p>Lemma menjamin adanya orbit yang ukurannya tidak habis dibagi p, tetapi belum menentukan orde stabilizer secara lengkap. Langkah itu memerlukan orbit-stabilizer dan pembagian yang berasal dari aksi stabilizer pada subset. Aksi G pada X tidak diasumsikan transitif.</p>
<h4>Keterkaitan</h4><p>Lemma ini menghubungkan koefisien binomial dengan aksi grup dan menyediakan orbit yang diperlukan dalam pembuktian Sylow. Sumber: Judson (2024), §15.1; Gallian (ed. 10, 2021), Bab 23.</p>
</details>

<details>
<summary><h3>D. Batas ukuran stabilizer subhimpunan</h3></summary>
<p><strong>Catatan:</strong> Dua pembagian berbeda memaksa orde stabilizer sama dengan pᵃ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan batas atas dan bawah bagi orde stabilizer S dari orbit yang ukurannya tidak habis dibagi p. Kesamaan kedua batas menghasilkan subgrup Sylow.</p>
<h4>Poin bahasan</h4><p>Ambil S ⊆ G dengan |S| = pᵃ dan p ∤ |G·S|. Stabilizer H = Gₛ memenuhi |H| = |G|/|G·S|, sehingga pᵃ membagi |H|. Untuk batas lainnya, H bertindak pada S melalui perkalian kiri. Aksi ini bebas: jika hs = s untuk h ∈ H dan s ∈ S, pembatalan di G memberi h = 1. Karena S invariant di bawah H, setiap orbit H pada S berukuran |H|. Maka |H| membagi |S| = pᵃ.</p>
<h4>Definisi &amp; notasi</h4><p>Orbit G·S = {gS : g ∈ G}; stabilizer H = {g ∈ G : gS = S}. Aksi bebas berarti hanya unsur identitas yang menetapkan suatu titik. Dalam aksi bebas H pada S, semua orbit berukuran |H|, sehingga S terurai menjadi orbit-orbit yang masing-masing memiliki |H| unsur.</p>
<h4>Rumus &amp; prosedur</h4><p>Pembagian pertama: |G·S| membagi |G| dan tidak habis dibagi p, maka seluruh faktor pᵃ pada |G| terdapat dalam |H| = |G|/|G·S|. Jadi pᵃ membagi |H|. Pembagian kedua: aksi bebas H pada S memberi |H| membagi |S| = pᵃ. Kedua fakta ini memaksa |H| = pᵃ. Karena H ≤ G, H adalah subgrup Sylow p.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Misalkan |G| = 20 = 2²·5 dan suatu subset S berukuran 4 memiliki orbit berukuran 5. Hasil akhir: Orbit-stabilizer memberi |H| = 20/5 = 4. Verifikasi: Orde 4 membagi |S| = 4 dan memuat faktor 2² yang diwajibkan karena ukuran orbit tidak habis dibagi 2. Latihan: Jika |G| = 72 dan orbit subset berukuran 8 mempunyai ukuran 9, hitung orde stabilizernya.</p>
<h4>Batas Cakupan</h4><p>Contoh numerik memeriksa konsekuensi kedua pembagian dengan ukuran orbit yang diberikan. Contoh itu tidak menyatakan bahwa setiap subset berukuran 4 pada grup berorde 20 memiliki orbit berukuran 5. Keberadaan orbit yang sesuai berasal dari lemma penghitungan sebelumnya. Kesimpulan hanya mengenai orde stabilizer.</p>
<h4>Keterkaitan</h4><p>Argumen stabilizer menyelesaikan pembuktian keberadaan dan menjelaskan peran aksi bebas pada subset. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>E. Kasus grup-p seluruhnya</h3></summary>
<p><strong>Catatan:</strong> Jika orde grup merupakan pangkat p, seluruh grup adalah satu-satunya subgrup Sylow p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan definisi Sylow secara langsung untuk grup berorde pangkat p. Menentukan n₃ bagi grup berorde 27 dan membedakan kepastian ini dari kasus orde yang memiliki faktor lain.</p>
<h4>Poin bahasan</h4><p>Jika |G| = pᵃ, pangkat tertinggi p yang membagi |G| ialah pᵃ. Orde G sama dengan orde Sylow p yang disyaratkan. Karena subgrup berorde |G| harus sama dengan G, hanya G yang menjadi subgrup Sylow p. Kesimpulan ini tidak memerlukan teorema keberadaan umum atau klasifikasi grup p.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk grup berhingga G, nₚ adalah banyaknya subgrup G berorde pangkat tertinggi p yang membagi |G|. Jika |G| = 27 = 3³, orde Sylow 3 ialah 3³ = 27. Subgrup Sylow 3 adalah subgrup berorde 27, dan G sendiri jelas merupakan subgrup dari G.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan |G| = pᵃ. Orde target Sylow p adalah pᵃ = |G|. Setiap subgrup H ≤ G dengan |H| = |G| memenuhi [G : H] = |G|/|H| = 1, sehingga H = G. Karena itu nₚ = 1. Untuk |G| = 27, ambil p = 3 dan a = 3.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika |G| = 27 = 3³, target Sylow 3 ialah 27. Hasil akhir: Subgrup Sylow 3 tunggal, yaitu G, sehingga n₃ = 1. Verifikasi: Indeks [G : G] = 27/27 = 1; setiap subgrup lain yang tepat di dalam G berorde kurang dari 27. Latihan: Tentukan n₃ bagi grup berorde 81, menggunakan definisi subgrup Sylow.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan nₚ = 1 khusus untuk |G| = pᵃ. Jika |G| memiliki faktor selain p, orde Sylow p lebih kecil daripada |G| dan dapat ada beberapa subgrup dengan orde tersebut. Pembahasan umum tentang jumlah dan konjugasi subgrup Sylow berada di luar cakupan bagian ini.</p>
<h4>Keterkaitan</h4><p>Kasus grup p seluruhnya memberi contoh langsung definisi dan menunjukkan bahwa keberadaan tidak selalu memerlukan konstruksi aksi. Sumber: Judson (2024), §15.1; Dummit &amp; Foote (ed. 3, 2004), §4.5.</p>
</details>
</details>

<details><summary><h2>Bab 12: Sylow: Pemuatan dan Konjugasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan aksi grup pada koset untuk membuktikan pemuatan subgrup berorde pangkat prima ke dalam subgrup Sylow, serta konsekuensi-konsekuensi konjugasinya.</p>

<details>
<summary><h3>A. Aksi Q pada G/P</h3></summary>
<p><strong>Catatan:</strong> Jika P adalah subgrup Sylow p di G, aksi p-subgrup Q pada koset kiri G/P menghasilkan koset tetap yang berguna.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami bagaimana aksi Q pada himpunan koset kiri G/P mengubah informasi tentang indeks [G:P] menjadi keberadaan koset tetap. Teknik ini menjadi dasar bukti bahwa setiap p-subgrup termuat dalam suatu konjugat P.</p>
<h4>Poin bahasan</h4><p>Grup G bekerja pada G/P melalui perkalian kiri. Pembatasan aksi kepada Q membagi G/P menjadi orbit-orbit yang ukurannya merupakan pangkat p. Koset tetap berhubungan dengan pemuatan konjugat Q ke dalam P.</p>
<h4>Definisi &amp; notasi</h4><p>Misalkan G grup berhingga dan |G| = pᵃm, dengan p ∤ m. Subgrup P disebut Sylow p jika |P| = pᵃ. Himpunan G/P berisi koset kiri gP dan memiliki kardinalitas m. Aksi Q pada G/P diberikan oleh q · gP = qgP.</p>
<h4>Rumus &amp; prosedur</h4><p>Ukuran setiap orbit Q membagi |Q|, sehingga merupakan pangkat p. Jika tidak ada titik tetap, setiap orbit memiliki ukuran yang habis dibagi p, sehingga p membagi |G/P| = m. Ini bertentangan dengan p ∤ m. Maka terdapat sedikitnya satu koset tetap. Untuk koset gP, syarat tetap ialah qgP = gP untuk setiap q ∈ Q; syarat ini setara dengan g⁻¹Qg ⊆ P.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Ambil |G| = 12, p = 2, dan |P| = 4. Maka |G/P| = 3. Untuk setiap 2-subgrup Q, orbit pada tiga koset memiliki ukuran 1 atau 2; jumlah koset tetap ganjil, jadi sedikitnya satu. Hasil akhir: Ada g dengan g⁻¹Qg ⊆ P. Verifikasi: Jika semua orbit berukuran 2, jumlah koset akan genap, bertentangan dengan 3. Latihan: Uraikan argumen yang sama untuk |G| = 45 dan p = 3.</p>
<h4>Batas Cakupan</h4><p>Argumen ini memerlukan G berhingga dan P Sylow p, agar indeks [G:P] tidak habis dibagi p. Bukti tidak mengasumsikan Q normal ataupun siklik.</p>
<h4>Keterkaitan</h4><p>Hasil aksi koset ini menjadi alat utama untuk pemuatan dan konjugasi Sylow pada subbab berikutnya. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>B. Titik Tetap Koset Memberi Pemuatan</h3></summary>
<p><strong>Catatan:</strong> Setiap p-subgrup dalam grup berhingga termuat dalam suatu konjugat subgrup Sylow p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan titik tetap dari aksi koset untuk memperoleh pernyataan pemuatan bagi setiap p-subgrup, tanpa mengharuskan subgrup tersebut maksimal sebelumnya.</p>
<h4>Poin bahasan</h4><p>Ambil P Sylow p dan biarkan p-subgrup Q bekerja pada G/P. Karena indeks P tidak habis dibagi p, terdapat koset tetap. Persamaan titik tetap lalu diterjemahkan menjadi pemuatan Q ke dalam konjugat P.</p>
<h4>Definisi &amp; notasi</h4><p>Konjugat P oleh g ialah gPg⁻¹. Titik gP pada G/P tetap oleh seluruh unsur Q tepat ketika qgP = gP untuk setiap q ∈ Q. Subgrup Q disebut p-subgrup jika ordonya merupakan pangkat p.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk koset tetap, qgP = gP setara dengan g⁻¹qg ∈ P. Berlaku untuk setiap q ∈ Q, sehingga g⁻¹Qg ⊆ P. Dengan mengalikan kedua sisi melalui konjugasi oleh g, diperoleh Q ⊆ gPg⁻¹. Prosedurnya: pilih P Sylow, hitung [G:P], gunakan orbit Q, lalu pilih koset tetap.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Misalkan |G| = 24 dan |P| = 8, sehingga [G:P] = 3. Jika |Q| = 4, aksi Q pada tiga koset memiliki titik tetap karena orbit tanpa titik tetap berukuran 2 dan tidak dapat membagi tiga koset. Hasil akhir: Q termuat dalam suatu konjugat P. Verifikasi: Koset tetap gP memberi g⁻¹Qg ⊆ P, jadi Q ⊆ gPg⁻¹. Latihan: Terapkan hasil ini saat |G| = 28, |P| = 7, dan |Q| = 2.</p>
<h4>Batas Cakupan</h4><p>Pemuatan tidak menyatakan bahwa Q termuat dalam P yang telah ditentukan; konjugatnya dapat bergantung pada Q. Kesamaan Q = gPg⁻¹ hanya dapat disimpulkan bila |Q| = |P|.</p>
<h4>Keterkaitan</h4><p>Dengan mengambil Q sebagai subgrup Sylow lain yang ordonya sama dengan P, pemuatan langsung memberi konjugasi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>C. Dua Subgrup Sylow Saling Konjugat</h3></summary>
<p><strong>Catatan:</strong> Semua subgrup Sylow p dalam suatu grup berhingga saling konjugat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan hasil pemuatan dengan kesamaan orde untuk membuktikan konjugasi semua subgrup Sylow sejenis, lalu menerapkannya pada grup berorde 20.</p>
<h4>Poin bahasan</h4><p>Jika P dan P′ keduanya Sylow p, hasil pemuatan menempatkan P′ dalam suatu konjugat P. Karena kedua subgrup memiliki orde pᵃ, pemuatan tersebut harus berupa kesamaan. Contoh orde 20 juga memperlihatkan bahwa dalam kasus ini Sylow 5 bahkan tunggal.</p>
<h4>Definisi &amp; notasi</h4><p>Dua subgrup H dan K konjugat jika terdapat g ∈ G sehingga K = gHg⁻¹. Untuk |G| = 20 = 2² · 5, subgrup Sylow 5 berorde 5. Banyaknya subgrup Sylow 5 ditulis n₅.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk P′ Sylow p, pemuatan memberi P′ ⊆ gPg⁻¹. Kedua sisi berorde pᵃ, maka P′ = gPg⁻¹. Selain itu, teorema Sylow menyatakan n₅ ∣ 4 dan n₅ ≡ 1 mod 5. Pembagi positif 4 ialah 1, 2, dan 4; hanya 1 kongruen dengan 1 modulo 5.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk grup G berorde 20, n₅ membagi 4 dan kongruen dengan 1 modulo 5. Hasil akhir: n₅ = 1, jadi subgrup Sylow 5 tunggal dan semua Sylow 5 saling konjugat. Verifikasi: Pembagi 2 dan 4 masing-masing kongruen dengan 2 dan 4 modulo 5, bukan 1. Latihan: Tentukan kemungkinan n₃ jika |G| = 12, dengan syarat n₃ membagi 4 dan kongruen dengan 1 modulo 3.</p>
<h4>Batas Cakupan</h4><p>Konjugasi berlaku bagi semua Sylow p untuk prima p yang sama, bukan secara umum bagi subgrup dengan orde berbeda. Perhitungan n₅ = 1 menggunakan kedua syarat teorema Sylow, bukan konjugasi saja.</p>
<h4>Keterkaitan</h4><p>Konjugasi memungkinkan banyaknya Sylow dihitung sebagai ukuran orbit aksi konjugasi, sebagaimana dibahas pada subbab berikutnya. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Gallian (ed. 10, 2021), Bab 23.</p>
</details>

<details>
<summary><h3>D. Normalizer dan Orbit Sylow</h3></summary>
<p><strong>Catatan:</strong> Aksi konjugasi pada himpunan Sylow mengukur banyaknya Sylow melalui indeks normalizer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung orbit subgrup Sylow di bawah aksi konjugasi dan mengaitkan ukuran orbit dengan normalizer. Grup S₃ memberi contoh konkret untuk Sylow 2.</p>
<h4>Poin bahasan</h4><p>G bertindak pada subgrup-subgrup Sylow melalui konjugasi. Orbit suatu Sylow mencakup semua Sylow sejenis, karena semuanya saling konjugat. Penstabil P dalam aksi ini adalah normalizer N_G(P), sehingga rumus orbit-penstabil memberi indeks normalizer.</p>
<h4>Definisi &amp; notasi</h4><p>Normalizer P ialah N_G(P) = {g ∈ G : gPg⁻¹ = P}. Banyaknya Sylow p ditulis nₚ. Untuk subgrup berhingga G, [G:N_G(P)] sama dengan ukuran orbit P di bawah konjugasi.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema orbit-penstabil menyatakan nₚ = [G:N_G(P)] = |G|/|N_G(P)|. Dalam S₃, ambil P = ⟨(12)⟩. Konjugasi memetakan P ke subgrup yang dibangkitkan oleh transposisi konjugat. Ketiga transposisi menghasilkan tiga Sylow 2, sedangkan N_G(P) terdiri atas identitas dan (12).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: |S₃| = 6 dan |N_S₃(⟨(12)⟩)| = 2. Maka n₂ = 6/2 = 3. Sylow 2 ialah ⟨(12)⟩, ⟨(13)⟩, dan ⟨(23)⟩, masing-masing berorde 2. Hasil akhir: n₂ = 3 dan normalizer P berorde 2. Verifikasi: Setiap transposisi berbeda membangkitkan subgrup berbeda; hanya identitas dan (12) mempertahankan P melalui konjugasi. Latihan: Gunakan aksi konjugasi untuk menjelaskan mengapa semua Sylow 2 dalam grup berhingga berada pada satu orbit.</p>
<h4>Batas Cakupan</h4><p>Rumus indeks berlaku untuk orbit konjugasi P, dan kesamaan orbit dengan himpunan seluruh Sylow p menggunakan teorema konjugasi Sylow. Jangan menyamakan centralizer dengan normalizer tanpa pembuktian.</p>
<h4>Keterkaitan</h4><p>Indeks normalizer memberi cara menghitung nₚ dan membantu menguji apakah Sylow p tunggal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.2.</p>
</details>

<details>
<summary><h3>E. Ketunggalan Jika dan Hanya Jika Normal</h3></summary>
<p><strong>Catatan:</strong> Subgrup Sylow p tunggal tepat ketika subgrup tersebut normal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan kesetaraan antara ketunggalan Sylow p dan kenormalannya, lalu memeriksanya pada subgrup Sylow 3 dalam S₃.</p>
<h4>Poin bahasan</h4><p>Konjugat setiap Sylow p juga Sylow p. Jika hanya ada satu, semua konjugat harus sama dengannya, sehingga subgrup itu normal. Sebaliknya, jika Sylow p normal, setiap konjugatnya sama dengan dirinya; karena semua Sylow p konjugat, tidak ada Sylow lain.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup P normal di G, ditulis P ⊴ G, jika gPg⁻¹ = P untuk setiap g ∈ G. Ketunggalan Sylow p berarti nₚ = 1. Teorema Sylow memberi konjugasi semua subgrup Sylow p.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika nₚ = 1, maka untuk setiap g ∈ G, gPg⁻¹ adalah Sylow p dan karena itu sama dengan P; jadi P ⊴ G. Jika P ⊴ G, semua konjugatnya sama dengan P. Karena setiap Sylow p konjugat dengan P, P adalah satu-satunya Sylow p. Maka nₚ = 1 jika dan hanya jika P ⊴ G.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam S₃, n₃ membagi 2 dan n₃ ≡ 1 modulo 3, sehingga n₃ = 1. Sylow 3 ialah P = ⟨(123)⟩ = {e, (123), (132)}, berorde 3. Hasil akhir: P normal di S₃. Verifikasi: Indeksnya 2, dan ketunggalan Sylow 3 memastikan setiap konjugat P sama dengan P. Latihan: Tentukan apakah subgrup Sylow 2 dalam S₃ normal dengan menggunakan n₂.</p>
<h4>Batas Cakupan</h4><p>Kesetaraan ini berlaku untuk Sylow p dalam grup berhingga. Ketunggalan satu jenis Sylow tidak menyatakan bahwa semua subgrup Sylow untuk prima lain juga tunggal.</p>
<h4>Keterkaitan</h4><p>Normalitas Sylow tunggal sering menjadi langkah awal untuk menguraikan struktur grup berhingga dan mempelajari hasil bagi. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Gallian (ed. 10, 2021), Bab 23.</p>
</details>
</details>

<details><summary><h2>Bab 13: Sylow: Kongruensi dan Batas Jumlah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan dua pembatas bagi banyaknya subgrup Sylow: pembagian oleh indeks dan kongruensi modulo bilangan prima.</p>

<details>
<summary><h3>A. Keterbagian jumlah Sylow</h3></summary>
<p><strong>Catatan:</strong> Teorema Sylow membatasi banyaknya subgrup Sylow untuk suatu bilangan prima melalui pembagi orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan batas pembagian bagi banyaknya subgrup Sylow dan menerapkannya pada grup berorde 12.</p>
<h4>Poin bahasan</h4><p>Jika |G| = pᵃm dengan p ∤ m, teorema Sylow menyatakan bahwa banyaknya subgrup Sylow-p membagi m. Batas ini berlaku sebelum syarat kongruensi digunakan. Perhatikan bahwa m adalah indeks subgrup Sylow-p, bukan orde subgrup itu.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup Sylow-p adalah subgrup berorde pᵃ, dengan pᵃ pangkat terbesar p yang membagi |G|. Lambangkan banyaknya subgrup Sylow-p dengan nₚ. Teorema Sylow memberi nₚ | m, dengan tanda | berarti “membagi”.</p>
<h4>Rumus &amp; prosedur</h4><p>Faktorkan |G| = pᵃm, lalu tuliskan semua pembagi positif m sebagai kandidat awal nₚ. Setelah itu, gunakan syarat tambahan nₚ ≡ 1 (mod p). Kedua syarat perlu dipenuhi serentak; syarat pembagian saja umumnya belum menentukan nilai nₚ.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika |G| = 12 = 3·4, maka subgrup Sylow-3 berorde 3 dan n₃ membagi 4, sehingga kandidat awalnya 1, 2, atau 4. Hasil akhir: n₃ ∈ {1, 2, 4} dari syarat pembagian saja. Verifikasi: Setiap kandidat membagi 4. Syarat kongruensi akan menghapus kandidat 2. Latihan: Tentukan kandidat awal n₂ untuk grup berorde 12.</p>
<h4>Batas Cakupan</h4><p>Bagian ini belum menentukan apakah setiap kandidat diwujudkan oleh suatu grup, dan belum memakai aksi konjugasi untuk membuktikan syarat kongruensi.</p>
<h4>Keterkaitan</h4><p>Batas pembagian menyediakan daftar awal, sedangkan subbab berikutnya menjelaskan kongruensi yang mempersempitnya. Sumber: Dummit &amp; Foote, <em>Abstract Algebra</em>, edisi 3, 2004, §4.5; Judson, <em>Abstract Algebra: Theory and Applications</em>, 2024, §15.1.</p>
</details>

<details>
<summary><h3>B. Kongruensi jumlah Sylow</h3></summary>
<p><strong>Catatan:</strong> Kongruensi nₚ ≡ 1 (mod p) berasal dari aksi konjugasi grup pada himpunan subgrup Sylow-p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa banyaknya subgrup Sylow-p kongruen dengan 1 modulo p.</p>
<h4>Poin bahasan</h4><p>Grup G bertindak pada himpunan subgrup Sylow-p melalui konjugasi. Subgrup yang tetap oleh seluruh aksi adalah satu-satunya subgrup Sylow-p yang normal. Orbit lain berukuran kelipatan p, sehingga jumlah semua unsur himpunan tersebut kongruen dengan banyaknya titik tetap modulo p.</p>
<h4>Definisi &amp; notasi</h4><p>Aksi konjugasi diberikan oleh g · P = gPg⁻¹. Untuk aksi subgrup Sylow-p P sendiri, titik tetap pada himpunan subgrup Sylow-p adalah subgrup Q yang memenuhi xQx⁻¹ = Q untuk setiap x ∈ P. Titik tetap itu tepat satu, yaitu Q = P.</p>
<h4>Rumus &amp; prosedur</h4><p>Di bawah aksi P, ukuran setiap orbit membagi |P|, jadi merupakan pangkat p. Orbit yang bukan titik tetap memiliki ukuran lebih dari satu dan karena itu habis dibagi p. Maka nₚ = 1 + kp untuk suatu bilangan bulat k, atau setara dengan nₚ ≡ 1 (mod p).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk |G| = 12 dan p = 3, syarat pembagian memberi n₃ ∈ {1, 2, 4}. Kongruensi modulo 3 menyisakan 1 dan 4. Hasil akhir: n₃ ∈ {1, 4}. Verifikasi: 1 ≡ 1 (mod 3) dan 4 ≡ 1 (mod 3), sedangkan 2 ≠ 1 (mod 3). Latihan: Tentukan nilai yang lolos untuk p = 2 jika kandidat n₂ adalah 1, 2, 3, dan 6.</p>
<h4>Batas Cakupan</h4><p>Argumen ini menentukan syarat perlu, bukan selalu keberadaan grup dengan setiap nilai yang lolos. Penentuan titik tetap bergantung pada aksi konjugasi pada subgrup Sylow-p.</p>
<h4>Keterkaitan</h4><p>Orbit menjelaskan sumber kongruensi, yang bersama syarat pembagian menghasilkan daftar kandidat. Sumber: Dummit &amp; Foote, <em>Abstract Algebra</em>, edisi 3, 2004, §4.5; Gallian, <em>Contemporary Abstract Algebra</em>, edisi 10, 2021, Bab 23.</p>
</details>

<details>
<summary><h3>C. Daftar kandidat angka</h3></summary>
<p><strong>Catatan:</strong> Menggabungkan pembagian dan kongruensi menghasilkan kandidat yang lebih sedikit, tetapi belum tentu menentukan jumlah sebenarnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun daftar kandidat nₚ secara sistematis dan membedakan batas teoretis dari nilai yang benar-benar terjadi.</p>
<h4>Poin bahasan</h4><p>Untuk |G| = 12, banyaknya subgrup Sylow-3 membagi 4 dan kongruen dengan 1 modulo 3. Kedua syarat itu memberikan n₃ ∈ {1, 4}. Kandidat 1 berarti subgrup Sylow-3 tunggal; kandidat 4 berarti terdapat empat subgrup tersebut. Data orde saja tidak memastikan kandidat mana yang berlaku.</p>
<h4>Definisi &amp; notasi</h4><p>Bilangan nₚ adalah jumlah seluruh subgrup berorde pᵃ, bukan jumlah unsur berorde p. Subgrup-subgrup tersebut saling konjugat. Jika nₚ = 1, subgrup tunggal itu tetap oleh konjugasi setiap unsur G dan karenanya normal.</p>
<h4>Rumus &amp; prosedur</h4><p>Langkah kerja: faktorkan |G| = pᵃm; buat daftar pembagi positif m; buang setiap bilangan yang tidak kongruen dengan 1 modulo p; lalu gunakan informasi struktur grup untuk menguji kandidat yang tersisa. Jangan menyimpulkan keberadaan kandidat hanya dari lolosnya dua syarat numerik.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk |G| = 12 dan p = 3, m = 4 memiliki pembagi 1, 2, dan 4; yang kongruen dengan 1 modulo 3 hanya 1 dan 4. Hasil akhir: n₃ = 1 atau n₃ = 4 sebagai kandidat. Verifikasi: Keduanya membagi 4 dan bersisa 1 saat dibagi 3. Latihan: Untuk |G| = 20 dan p = 5, tentukan pembagi 4 yang kongruen dengan 1 modulo 5.</p>
<h4>Batas Cakupan</h4><p>Daftar kandidat tidak membuktikan bahwa semua nilainya dapat terjadi pada grup yang sedang dikaji. Informasi tambahan, misalnya aksi grup atau struktur subgrup, dapat menyingkirkan kandidat.</p>
<h4>Keterkaitan</h4><p>Kasus kandidat tunggal menghasilkan normalitas dan dapat langsung memberi kesimpulan tentang kesederhanaan. Sumber: Judson, <em>Abstract Algebra: Theory and Applications</em>, 2024, §15.1; Gallian, <em>Contemporary Abstract Algebra</em>, edisi 10, 2021, Bab 23.</p>
</details>

<details>
<summary><h3>D. Normalitas dari kandidat tunggal</h3></summary>
<p><strong>Catatan:</strong> Jika hanya ada satu subgrup Sylow-p, subgrup itu normal; bila orde subgrupnya bukan 1 atau |G|, grup tidak sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kandidat tunggal untuk membuktikan normalitas subgrup dan menolak kesederhanaan.</p>
<h4>Poin bahasan</h4><p>Konjugasi oleh unsur G memetakan subgrup Sylow-p ke subgrup Sylow-p. Jika jumlahnya satu, setiap konjugasi harus mempertahankan subgrup itu, sehingga subgrup tersebut normal. Subgrup normal yang bukan subgrup trivial dan bukan seluruh grup bertentangan dengan definisi grup sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Grup G disebut sederhana jika subgrup normalnya hanya {e} dan G. Subgrup Sylow-p berorde pᵃ; subgrup itu proper dan nontrivial apabila 1 &lt; pᵃ &lt; |G|. Simbol P ⊴ G menyatakan bahwa P normal di G.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan G tidak sederhana, cukup temukan P ⊴ G dengan 1 &lt; |P| &lt; |G|. Salah satu prosedur ialah menghitung kandidat nₚ, membuktikan nₚ = 1, lalu menyimpulkan P ⊴ G. Periksa secara terpisah bahwa orde P berada di antara 1 dan |G|.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika |G| = 20 dan p = 5, maka n₅ membagi 4 serta n₅ ≡ 1 (mod 5). Pembagi 4 ialah 1, 2, dan 4; hanya 1 yang memenuhi kongruensi. Hasil akhir: P normal, berorde 5, dan G tidak sederhana. Verifikasi: 1 &lt; 5 &lt; 20. Latihan: Untuk orde 12, tunjukkan bahwa n₃ = 1 juga memberi subgrup normal proper berorde 3.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan ini menolak kesederhanaan, tetapi tidak dengan sendirinya menentukan seluruh struktur G ataupun membuktikan bahwa G memiliki subgrup normal lain.</p>
<h4>Keterkaitan</h4><p>Metode ini memanfaatkan hubungan antara konjugasi, keunikan, dan normalitas. Sumber: Dummit &amp; Foote, <em>Abstract Algebra</em>, edisi 3, 2004, §4.5; Judson, <em>Abstract Algebra: Theory and Applications</em>, 2024, §15.2.</p>
</details>

<details>
<summary><h3>E. Kandidat tak trivial belum tentu sederhana</h3></summary>
<p><strong>Catatan:</strong> Kandidat nₚ yang bukan satu tidak membuktikan kesederhanaan karena subgrup normal lain mungkin tetap ada.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan kegagalan menemukan subgrup Sylow normal dari bukti bahwa grup sederhana.</p>
<h4>Poin bahasan</h4><p>Jika nₚ lebih dari satu, teorema Sylow tidak menyatakan bahwa tidak ada subgrup normal. Subgrup normal dapat dibentuk dari unsur-unsur lain atau dari gabungan beberapa subgrup Sylow. Karena itu, menghitung nₚ hanya menguji normalitas subgrup Sylow-p, bukan semua subgrup grup.</p>
<h4>Definisi &amp; notasi</h4><p>Grup Klein V₄ = {e, (12)(34), (13)(24), (14)(23)} adalah subgrup normal A₄. Di A₄, terdapat tiga subgrup Sylow-2 berorde 4, sementara V₄ sendiri terdiri atas identitas dan ketiga unsur hasil kali dua transposisi saling lepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk membuktikan kesederhanaan, perlu memeriksa ketiadaan semua subgrup normal proper nontrivial, bukan hanya memastikan nₚ ≠ 1 untuk suatu p. Untuk membantah kesederhanaan, satu subgrup normal proper nontrivial sudah cukup. Orde dan banyaknya subgrup Sylow harus diverifikasi terpisah.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: |A₄| = 12. Subgrup Sylow-2 berorde 4 dan jumlahnya n₂ = 3; sebab 3 membagi 3 dan 3 ≡ 1 (mod 2). Namun V₄ ⊴ A₄ dan 1 &lt; 4 &lt; 12. Hasil akhir: A₄ tidak sederhana, meskipun n₂ bukan satu. Verifikasi: V₄ terdiri atas e serta tiga unsur hasil kali dua transposisi, dan konjugasi di A₄ mempertahankan himpunan itu. Latihan: Jelaskan mengapa n₂ = 3 tidak meniadakan keberadaan V₄ normal.</p>
<h4>Batas Cakupan</h4><p>Contoh ini membantah kesimpulan bahwa kandidat nontrivial menjamin kesederhanaan. Pembuktian kesederhanaan grup lain memerlukan argumen yang menyingkirkan seluruh kemungkinan subgrup normal proper nontrivial.</p>
<h4>Keterkaitan</h4><p>Contoh A₄ menegaskan batas penggunaan teorema Sylow dalam pengujian kesederhanaan. Sumber: Gallian, <em>Contemporary Abstract Algebra</em>, edisi 10, 2021, Bab 24; Dummit &amp; Foote, <em>Abstract Algebra</em>, edisi 3, 2004, §4.6.</p>
</details>
</details>

<details><summary><h2>Bab 14: Penerapan Sylow pada orde kecil</h2></summary>
<p><strong>Catatan:</strong> Teorema Sylow membatasi banyaknya subgrup Sylow dan sering memaksa keberadaan subgrup normal pada grup berorde kecil.</p>

<details>
<summary><h3>A. Grup berorde pq dengan p lebih kecil dari q</h3></summary>
<p><strong>Catatan:</strong> Untuk orde pq dengan p lebih kecil daripada q, banyaknya subgrup Sylow-q langsung menentukan kenormalannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan subgrup Sylow yang normal dalam grup G berorde pq, dengan p dan q prima serta p &lt; q.</p>
<h4>Poin bahasan</h4><p>Banyaknya subgrup Sylow-q, pembagian oleh q, kongruensi modulo q, dan penerapan pada orde 15.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup Sylow-r ialah subgrup berorde pangkat terbesar r yang membagi |G|. Banyaknya subgrup Sylow-r ditulis nᵣ. Teorema Sylow menyatakan nᵣ membagi |G|/rᵃ dan nᵣ ≡ 1 modulo r, dengan rᵃ pangkat terbesar r yang membagi |G|.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk r = q, diperoleh n_q | p dan n_q ≡ 1 modulo q. Karena p &lt; q, satu-satunya pembagi positif p yang kongruen dengan 1 modulo q ialah 1. Jadi n_q = 1. Subgrup Sylow-q tunggal tersebut normal di G. Argumen ini tidak mensyaratkan G abelian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika |G| = 15, ambil p = 3 dan q = 5. Maka n₅ | 3 dan n₅ ≡ 1 modulo 5, sehingga n₅ = 1. Hasil akhir: G mempunyai subgrup normal berorde 5. Verifikasi: Satu-satunya pembagi 3 yang kongruen dengan 1 modulo 5 adalah 1. Latihan: Tentukan n₇ jika |G| = 28.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan menjamin kenormalan Sylow-q, tetapi belum menentukan struktur seluruh G atau kenormalan subgrup Sylow-p.</p>
<h4>Keterkaitan</h4><p>Hasil ini menjadi langkah awal dalam menentukan apakah G siklik. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>B. Kapan grup berorde pq bersifat siklik</h3></summary>
<p><strong>Catatan:</strong> Keberadaan Sylow-q normal tidak dengan sendirinya membuat grup berorde pq siklik.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan syarat tepat agar grup berorde pq, dengan p &lt; q prima, bersifat siklik.</p>
<h4>Poin bahasan</h4><p>Kenormalan kedua subgrup Sylow, aksi konjugasi, dan kemungkinan hasil kali semid langsung.</p>
<h4>Definisi &amp; notasi</h4><p>Grup siklik dibangkitkan oleh satu unsur. Aut(C_q) adalah grup automorfisme dari grup siklik C_q dan berorde q − 1. Aksi konjugasi pada subgrup normal C_q menghasilkan homomorfisme G → Aut(C_q).</p>
<h4>Rumus &amp; prosedur</h4><p>Dari subbab sebelumnya, C_q normal. Banyaknya Sylow-p memenuhi n_p | q serta n_p ≡ 1 modulo p. Jika p ∤ (q − 1), pilihan n_p = q mustahil; maka n_p = 1. Kedua Sylow normal, beririsan trivial, dan G ≅ C_p × C_q ≅ C_pq. Sebaliknya, jika p | (q − 1), Aut(C_q) mempunyai unsur berorde p; hasil kali semid langsung tak trivial C_q ⋊ C_p memberi contoh grup orde pq yang tidak siklik. Jadi semua grup berorde pq siklik tepat ketika p ∤ (q − 1).</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Untuk orde 15, p = 3 dan q = 5, sedangkan 3 ∤ 4. Hasil akhir: setiap grup berorde 15 siklik. Verifikasi: Kedua Sylow normal dan berorde koprima, sehingga hasil kalinya berorde 15. Latihan: Tentukan apakah setiap grup berorde 21 siklik.</p>
<h4>Batas Cakupan</h4><p>Untuk p | (q − 1), grup siklik tetap ada, tetapi terdapat pula grup tidak siklik; syarat tersebut bukan larangan bagi keberadaan grup siklik.</p>
<h4>Keterkaitan</h4><p>Kesimpulan memakai produk langsung internal dan aksi konjugasi. Sumber: Gallian (ed. 10, 2021), Bab 9; Dummit &amp; Foote (ed. 3, 2004), §5.1.</p>
</details>

<details>
<summary><h3>C. Grup berorde dua puluh</h3></summary>
<p><strong>Catatan:</strong> Dalam grup berorde 20, Sylow-5 normal dan hasil bagi olehnya berorde 4.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan subgrup normal berorde 5 untuk memperoleh informasi struktural dari grup G berorde 20.</p>
<h4>Poin bahasan</h4><p>Kernel, proyeksi ke grup hasil bagi, kemungkinan struktur hasil bagi, dan aksi pada subgrup normal.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk homomorfisme φ, kernel ker φ adalah unsur yang dipetakan ke identitas. Jika N ⊴ G, proyeksi kanonik π: G → G/N mempunyai kernel N dan surjektif.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema Sylow memberi n₅ | 4 dan n₅ ≡ 1 modulo 5, sehingga n₅ = 1. Ambil N sebagai Sylow-5. Maka |N| = 5, N ≅ C₅, dan |G/N| = 4. Grup berorde 4 isomorfik dengan C₄ atau C₂ × C₂. Konjugasi G pada N memberi homomorfisme G → Aut(N) ≅ C₄; N terletak dalam kernel, sehingga aksi itu turun ke G/N. Informasi ini membatasi kemungkinan struktur G, tetapi tidak menyatakan bahwa G selalu produk langsung.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Pada G = C₂₀, ambil N = ⟨4⟩, yang berorde 5. Proyeksi π: C₂₀ → C₂₀/N mempunyai kernel N dan hasil bagi berorde 4. Hasil akhir: |ker π| = 5 dan |C₂₀/N| = 4. Verifikasi: Teorema homomorfisme memberi 20/5 = 4. Latihan: Ulangi perhitungan untuk N = ⟨4⟩ dalam C₄ × C₅.</p>
<h4>Batas Cakupan</h4><p>Mengetahui hasil bagi berorde 4 tidak menentukan ekstensi secara tunggal. Untuk klasifikasi lengkap, diperlukan informasi tentang aksi dan kemungkinan pemisahan ekstensi.</p>
<h4>Keterkaitan</h4><p>Penggunaan proyeksi menghubungkan subgrup normal dengan grup hasil bagi. Sumber: Gallian (ed. 10, 2021), Bab 9; Dummit &amp; Foote (ed. 3, 2004), §5.1.</p>
</details>

<details>
<summary><h3>D. Grup berorde lima puluh enam</h3></summary>
<p><strong>Catatan:</strong> Pembuktian ketidaksederhanaan pada orde 56 dapat memakai aksi konjugasi pada subgrup Sylow-7.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami cara memperoleh subgrup normal taktrivial dalam grup berorde 56.</p>
<h4>Poin bahasan</h4><p>Nilai yang mungkin bagi n₇, aksi pada himpunan Sylow-7, kernel aksi, dan batas cakupan argumen.</p>
<h4>Definisi &amp; notasi</h4><p>Grup sederhana tidak mempunyai subgrup normal selain grup identitas dan dirinya sendiri. Aksi konjugasi pada himpunan subgrup Sylow-7 menghasilkan homomorfisme ke grup permutasi himpunan tersebut.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk |G| = 56 = 2³ · 7, teorema Sylow memberi n₇ | 8 dan n₇ ≡ 1 modulo 7. Jadi n₇ = 1 atau 8. Jika n₇ = 1, Sylow-7 normal dan G tidak sederhana. Jika n₇ = 8, konjugasi memberi homomorfisme G → S₈ dengan aksi transitif. Kernel homomorfisme ini normal di G. Untuk menyimpulkan ketidaksederhanaan pada kasus tersebut diperlukan argumen tambahan: lemma permutasi menyatakan bahwa aksi konjugasi Sylow pada grup berorde 56 tidak dapat setia jika G sederhana. Karena itu kernel taktrivial; kernel juga tidak mungkin seluruh G, sebab aksi transitif pada delapan subgrup. Maka G tidak sederhana. Langkah tambahan ini penting: hitungan n₇ saja tidak menyingkirkan nilai 8.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika n₇ = 8, stabilisator satu Sylow-7 berorde 56/8 = 7. Hasil akhir: aksi konjugasi transitif pada delapan subgrup memiliki stabilisator berorde 7. Verifikasi: Rumus orbit-stabilisator memberi 8 · 7 = 56. Latihan: Tentukan kemungkinan n₇ bagi grup berorde 56.</p>
<h4>Batas Cakupan</h4><p>Argumen untuk n₇ = 8 memakai lemma permutasi tambahan; tidak tepat menyatakan bahwa n₇ = 8 sendiri menghasilkan subgrup Sylow normal. Pembuktian lemma tersebut berada di luar uraian ringkas ini.</p>
<h4>Keterkaitan</h4><p>Aksi konjugasi mengubah pertanyaan tentang kenormalan menjadi pertanyaan tentang homomorfisme ke grup permutasi. Sumber: Judson (2024), §15.1; Gallian (ed. 10, 2021), Bab 23.</p>
</details>

<details>
<summary><h3>E. Grup berorde tiga puluh</h3></summary>
<p><strong>Catatan:</strong> Pada orde 30, hasil Sylow dan teorema keberadaan subgrup normal memberi kesimpulan ketidaksederhanaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa grup berorde 30 tidak sederhana dan menilai batas kesimpulan hitungan Sylow langsung.</p>
<h4>Poin bahasan</h4><p>Kemungkinan banyaknya Sylow-3 dan Sylow-5, hitungan unsur, serta penggunaan teorema umum untuk menutup pembuktian.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk |G| = 30, subgrup Sylow-3 berorde 3 dan Sylow-5 berorde 5. Kesederhanaan berarti tidak ada subgrup normal sejati taktrivial.</p>
<h4>Rumus &amp; prosedur</h4><p>Teorema Sylow memberi n₃ | 10 dan n₃ ≡ 1 modulo 3, sehingga n₃ = 1 atau 10. Demikian pula n₅ | 6 dan n₅ ≡ 1 modulo 5, sehingga n₅ = 1 atau 6. Jika salah satunya bernilai 1, subgrup Sylow terkait normal. Jika keduanya bukan 1, terdapat 10 subgrup berorde 3 dan 6 subgrup berorde 5. Masing-masing menyumbang 2 dan 4 unsur takidentitas; karena orde unsur berbeda, himpunan unsur tersebut saling lepas. Hitungan menghasilkan 20 + 24 = 44 unsur takidentitas. Hitungan ini belum merupakan kontradiksi, sebab masih ada 15 unsur, termasuk identitas. Ketidaksederhanaan kasus terakhir mengikuti teorema Burnside bahwa setiap grup berorde pᵃqᵇ, untuk prima p dan q, bersifat solvabel; grup sederhana solvabel harus berorde prima.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika n₃ = 10 dan n₅ = 6, banyak unsur berorde 3 dan 5 masing-masing 10(3 − 1) = 20 dan 6(5 − 1) = 24. Hasil akhir: Ada 44 unsur berbeda yang terhitung. Verifikasi: Unsur berorde 3 tidak mungkin berorde 5. Latihan: Tentukan semua kemungkinan n₃ dan n₅.</p>
<h4>Batas Cakupan</h4><p>Perhitungan Sylow saja tidak membuktikan kontradiksi ketika n₃ = 10 dan n₅ = 6. Kesimpulan lengkap pada kasus itu memakai teorema Burnside, bukan hitungan tersebut saja.</p>
<h4>Keterkaitan</h4><p>Contoh ini membedakan akibat langsung teorema Sylow dari teorema solvabilitas yang lebih kuat. Sumber: Judson (2024), §15.1; Gallian (ed. 10, 2021), Bab 23.</p>
</details>
</details>

<details><summary><h2>Bab 15: Kesederhanaan dan Subgrup Normal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan kesederhanaan grup melalui subgrup normal, kernel homomorfisme, dan kelas konjugasi.</p>

<details>
<summary><h3>A. Definisi grup sederhana</h3></summary>
<p><strong>Catatan:</strong> Kesederhanaan ditentukan oleh subgrup normal, bukan banyaknya subgrup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan kesederhanaan dengan memeriksa subgrup normal dan membedakan subgrup trivial dari subgrup proper nontrivial.</p>
<h4>Poin bahasan</h4><p>Grup sederhana tidak memiliki subgrup normal selain subgrup trivial dan grup itu sendiri. Subgrup trivial selalu ada dan tidak menggagalkan kesederhanaan. Jadi, yang diperiksa hanya subgrup normal, bukan semua subgrup biasa. Grup siklik berorde prima sederhana, sedangkan grup dengan subgrup normal proper nontrivial tidak sederhana.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup N dari G normal jika gNg⁻¹ sama dengan N untuk setiap g ∈ G, ditulis N ⊴ G. Grup G sederhana jika N ⊴ G mengakibatkan N sama dengan {e} atau G, dengan e unsur identitas. Proper berarti tidak sama dengan seluruh grup; nontrivial berarti tidak sama dengan {e}.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji kesederhanaan, cari subgrup normal N dan periksa apakah {e} ⊊ N ⊊ G. Jika ada, G tidak sederhana; jika tidak ada, G sederhana. N dapat dicari melalui pusat, kernel homomorfisme, atau subgrup yang invarian terhadap semua konjugasi.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₅ = ⟨a⟩ memiliki subgrup {e} dan C₅ karena ordonya prima. Setiap subgrup normal merupakan subgrup, sehingga tidak ada pilihan lain. Hasil akhir: C₅ sederhana meskipun mempunyai subgrup trivial. Verifikasi: |C₅| = 5 dan pembagi positifnya hanya 1 dan 5. Latihan: Tentukan apakah C₆ sederhana dengan memeriksa subgrup yang dibangkitkan oleh a².</p>
<h4>Batas Cakupan</h4><p>Bagian ini memperkenalkan definisi dan uji dasar, bukan klasifikasi grup sederhana berhingga. Grup trivial bukan pokok contoh.</p>
<h4>Keterkaitan</h4><p>Konsep ini mendasari pembahasan kernel dan kelas konjugasi berikutnya. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>B. Abelian sederhana jika dan hanya jika berorde prima</h3></summary>
<p><strong>Catatan:</strong> Grup abelian berhingga sederhana tepat ketika ordonya prima, sedangkan grup abelian tak berhingga tidak sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membuktikan karakterisasi grup abelian sederhana dan menerapkannya pada grup siklik serta grup bilangan bulat.</p>
<h4>Poin bahasan</h4><p>Dalam grup abelian, setiap subgrup normal karena konjugasi tidak mengubah unsur. Kesederhanaan berarti tidak ada subgrup proper nontrivial. Jika orde grup berhingga komposit, teorema Lagrange atau pembangkitan unsur memberi subgrup proper nontrivial. Grup berorde prima tidak memiliki subgrup berorde di antara 1 dan ordonya. Grup abelian tak berhingga juga memiliki subgrup proper nontrivial.</p>
<h4>Definisi &amp; notasi</h4><p>Grup G abelian jika xy sama dengan yx untuk semua x,y ∈ G. Orde grup berhingga, yakni banyaknya unsur, ditulis |G|. Grup siklik berorde p ditulis Cₚ atau ℤ/pℤ, dengan p bilangan prima. Subgrup ⟨a⟩ memuat semua pangkat a.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika |G| = p prima, orde setiap subgrup membagi p, sehingga hanya mungkin 1 atau p. Sebaliknya, grup abelian berorde berhingga komposit memiliki unsur berorde prima yang menghasilkan subgrup proper nontrivial. Jika G abelian tak berhingga, pilih a ≠ e. Jika ⟨a⟩ proper, subgrup itu memenuhi syarat. Jika ⟨a⟩ = G, G siklik tak berhingga dan ⟨a²⟩ merupakan subgrup proper nontrivial.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: ℤ di bawah penjumlahan memiliki 2ℤ = {…,-4,-2,0,2,4,…}. Subgrup ini bukan {0} ataupun ℤ, serta normal karena ℤ abelian. Hasil akhir: ℤ tidak sederhana. Verifikasi: 1 ∉ 2ℤ dan 2 ∈ 2ℤ. Latihan: Buktikan bahwa C₇ sederhana dan C₉ tidak sederhana.</p>
<h4>Batas Cakupan</h4><p>Karakterisasi ini berlaku untuk grup abelian. Bukti bagi grup tak berhingga dapat memakai subgrup siklik, tanpa klasifikasi grup abelian.</p>
<h4>Keterkaitan</h4><p>Hasil ini membedakan kesederhanaan berhingga dari struktur grup abelian yang lebih umum. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>

<details>
<summary><h3>C. Kernel pemetaan dari grup sederhana</h3></summary>
<p><strong>Catatan:</strong> Kernel peta dari grup sederhana hanya dapat berupa subgrup trivial atau seluruh grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan kesederhanaan domain untuk menentukan apakah homomorfisme injektif atau trivial.</p>
<h4>Poin bahasan</h4><p>Kernel homomorfisme selalu subgrup normal. Jika domain sederhana, kernel hanya memiliki dua kemungkinan. Kernel trivial mengakibatkan homomorfisme injektif; kernel seluruh domain menjadikan homomorfisme trivial. Jadi, setiap homomorfisme nontrivial dari grup sederhana injektif. Kesimpulan ini tidak menjamin peta surjektif; diperlukan informasi tambahan tentang kodomain atau citra.</p>
<h4>Definisi &amp; notasi</h4><p>Homomorfisme φ: G → H memenuhi φ(xy) = φ(x)φ(y). Kernelnya ker φ = {g ∈ G : φ(g) = e_H}, dengan e_H identitas H. Peta trivial memetakan semua unsur G ke e_H; peta injektif memiliki kernel {e_G}.</p>
<h4>Rumus &amp; prosedur</h4><p>Karena ker φ ⊴ G, kesederhanaan G mengakibatkan ker φ = {e_G} atau ker φ = G. Kemungkinan pertama memberi injektivitas menurut teorema kernel. Pada kemungkinan kedua, φ(g) = e_H untuk setiap g ∈ G. Maka, untuk memeriksa peta nontrivial, cukup menyingkirkan kernel seluruh domain.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: A₅ sederhana dan berorde 60. Ambil homomorfisme nontrivial φ: A₅ → H. Ker φ tidak mungkin A₅ karena itu membuat φ trivial; maka ker φ = {e}. Hasil akhir: φ injektif dan |im φ| = 60. Verifikasi: setiap serat peta injektif memuat paling banyak satu unsur, sehingga citranya memiliki 60 unsur. Latihan: Tunjukkan bahwa tidak ada homomorfisme injektif A₅ → C₁₂.</p>
<h4>Batas Cakupan</h4><p>Kesederhanaan A₅ dipakai sebagai fakta, bukan dibuktikan. Citra tidak dianggap sama dengan H kecuali orde H tepat.</p>
<h4>Keterkaitan</h4><p>Hubungan kernel dan kesederhanaan menjelaskan batasan peta keluar dari grup sederhana. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>D. Subgrup normal sebagai gabungan kelas konjugasi</h3></summary>
<p><strong>Catatan:</strong> Ukuran kelas konjugasi dalam A₅ membatasi orde subgrup normalnya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menggunakan dekomposisi kelas konjugasi untuk menunjukkan bahwa A₅ tidak memiliki subgrup normal proper nontrivial.</p>
<h4>Poin bahasan</h4><p>Subgrup normal merupakan gabungan kelas konjugasi. A₅ memiliki kelas identitas berukuran 1, kelas berukuran 15 untuk hasil kali dua transposisi, kelas berukuran 20 untuk siklus tiga, serta dua kelas berukuran 12 untuk siklus lima. Orde subgrup normal adalah 1 ditambah ukuran sejumlah kelas lain dan harus membagi 60 menurut teorema Lagrange.</p>
<h4>Definisi &amp; notasi</h4><p>Kelas konjugasi x ∈ G ialah {gxg⁻¹ : g ∈ G}. Pemusat C_G(x) = {g ∈ G : gx = xg}; ukuran kelas x sama dengan [G : C_G(x)]. Jika N ⊴ G dan x ∈ N, seluruh kelas konjugasi x berada dalam N.</p>
<h4>Rumus &amp; prosedur</h4><p>Jumlahkan 1 dengan pilihan ukuran kelas 15, 20, 12, 12. Hasil selain 1 dan 60 yang mungkin ialah 13, 16, 21, 25, 28, 33, 36, 40, 45, 48, dan 60; nilai proper tersebut tidak membagi 60. Jadi, orde subgrup normal hanya 1 atau 60. Ukuran kelas diperoleh dari pemusat atau penguraian siklus di A₅.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: kelas berukuran 12 berasal dari siklus lima seperti (1 2 3 4 5); kelas lain berukuran 15 dan 20. Jika N memuat kelas berukuran 15 bersama identitas, |N| = 16. Hasil akhir: pilihan ini mustahil karena 16 tidak membagi 60. Verifikasi: 60 = 2²·3·5. Latihan: Uji jumlah 1 + 12 + 12 + 15.</p>
<h4>Batas Cakupan</h4><p>Argumen mengandaikan daftar kelas konjugasi A₅ yang telah dihitung. Pembuktian daftar itu memerlukan analisis tipe siklus dan pemusat.</p>
<h4>Keterkaitan</h4><p>Kelas konjugasi merupakan alat umum untuk menguji normalitas pada grup berhingga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>E. Kesederhanaan berbeda dari keterpecahan</h3></summary>
<p><strong>Catatan:</strong> Kesederhanaan dan keterpecahan mengukur sifat berbeda, seperti terlihat pada C₅ dan A₅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membedakan grup sederhana dari grup solvabel melalui deret normal dan faktor abelian.</p>
<h4>Poin bahasan</h4><p>Grup solvabel memiliki deret subgrup normal dengan faktor abelian. Grup sederhana nonabelian tidak solvabel karena deretnya tidak dapat memecah grup menjadi faktor abelian nontrivial. Sebaliknya, grup sederhana abelian adalah siklik berorde prima dan solvabel. Jadi, kesederhanaan tidak berarti solvabilitas; keduanya beririsan pada grup sederhana abelian.</p>
<h4>Definisi &amp; notasi</h4><p>Deret normal ialah G = G₀ ⊵ G₁ ⊵ … ⊵ Gₙ = {e}, dengan Gᵢ₊₁ ⊴ Gᵢ. Grup solvabel jika deret itu memiliki faktor Gᵢ/Gᵢ₊₁ yang semuanya abelian. Grup sederhana tidak memiliki subgrup normal proper nontrivial.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk C₅, deret {e} ⊴ C₅ memiliki faktor C₅ yang abelian, jadi C₅ solvabel dan sederhana. Untuk grup sederhana nonabelian G, deret normal tidak dapat turun ke subgrup normal proper nontrivial; faktor pertama tidak dapat menjadi abelian nontrivial. Maka G tidak solvabel. A₅ sederhana nonabelian.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₅ memiliki deret {e} ⊴ C₅ dengan faktor berorde 5. A₅ berorde 60, sederhana, dan nonabelian; deret normal tidak dapat memecahnya melalui subgrup normal proper. Hasil akhir: C₅ sederhana sekaligus solvabel, sedangkan A₅ sederhana tetapi tidak solvabel. Verifikasi: C₅ abelian; A₅ memuat siklus yang tidak saling komutatif. Latihan: Jelaskan mengapa grup sederhana abelian selalu solvabel.</p>
<h4>Batas Cakupan</h4><p>Perbandingan ini tidak membahas kriteria solvabilitas melalui deret komutator atau kaitannya dengan persamaan polinomial.</p>
<h4>Keterkaitan</h4><p>Deret normal menghubungkan faktor sederhana dengan struktur grup solvabel. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
</details>
</details>

<details><summary><h2>Bab 16: A₄ dan A₅ sebagai Studi Kesederhanaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memakai struktur permutasi dan ukuran kelas konjugasi untuk membuktikan kesederhanaan A₅ serta membatasi kesimpulan tentang A₄.</p>

<details>
<summary><h3>A. A₄ tanpa subgrup berorde enam</h3></summary>
<p><strong>Catatan:</strong> Argumen subgrup berindeks dua di A₄ menggunakan citra 3-siklus dalam grup hasil bagi berorde dua.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan A₄ tidak memiliki subgrup berorde enam, dengan memakai fakta bahwa setiap subgrup berindeks dua adalah normal.</p>
<h4>Poin bahasan</h4>
<p>A₄ berorde 12. Jika H ≤ A₄ berorde enam, indeksnya dua dan A₄/H berorde dua. Setiap unsur berorde tiga dipetakan ke identitas dalam grup hasil bagi. Karena A₄ memiliki delapan 3-siklus, H harus memuat semuanya beserta identitas. Jadi |H| sekurang-kurangnya sembilan, bertentangan dengan |H| = 6.</p>
<h4>Definisi &amp; notasi</h4>
<p>Indeks [G:H] adalah banyak koset kiri H dalam G. Jika indeksnya dua, aksi G pada dua koset menghasilkan homomorfisme ke S₂ dengan kernel H; karena itu H normal. Dalam A₄/H, setiap unsur berorde yang membagi dua, sehingga unsur berorde tiga hanya dapat dipetakan ke identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Andaikan |H| = 6. Maka [A₄:H] = 12/6 = 2 dan A₄/H ≅ C₂. Untuk setiap 3-siklus x, orde xH membagi tiga dan juga membagi orde A₄/H, yaitu dua. Maka xH = H. Jadi H memuat delapan 3-siklus dan e, sedikitnya sembilan unsur. Ini bertentangan dengan |H| = 6.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Di A₄, banyak 3-siklus adalah 4 × 2 = 8, karena ada empat pilihan himpunan tiga huruf dan dua siklus untuk tiap pilihan. Hasil akhir: Tidak ada subgrup berorde enam. Verifikasi: Delapan siklus dan e sudah berjumlah sembilan unsur. Latihan: Tunjukkan bahwa citra unsur berorde tiga pada homomorfisme ke C₂ adalah identitas.</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini hanya meniadakan subgrup berorde enam di A₄, bukan membuktikan A₄ sederhana. A₄ memiliki subgrup normal V₄ = {e, (12)(34), (13)(24), (14)(23)}. Selain itu, subgrup berorde enam menjadi calon subgrup normal karena indeksnya dua.</p>
<h4>Keterkaitan</h4>
<p>Argumen ini menerapkan hasil bagi, kernel, dan indeks subgrup, serta menjadi pembanding bagi analisis kelas konjugasi A₅. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 9.</p>
</details>

<details>
<summary><h3>B. Tipe unsur A₅</h3></summary>
<p><strong>Catatan:</strong> Penguraian permutasi menjadi siklus saling lepas menentukan tipe dan banyak unsur A₅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung orde A₅ dan mengelompokkan unsurnya menurut tipe siklus sebagai persiapan menghitung kelas konjugasi.</p>
<h4>Poin bahasan</h4>
<p>Permutasi genap pada lima huruf bertipe 1, 2², 3, atau 5, dengan notasi yang mengabaikan titik tetap. Tipe 2 dan 2·3 tidak muncul karena permutasinya ganjil. Banyak unsur bertipe 1, 2², 3, dan 5 berturut-turut adalah 1, 15, 20, dan 24.</p>
<h4>Definisi &amp; notasi</h4>
<p>Tipe siklus mencatat panjang siklus saling lepas suatu permutasi. Siklus panjang m berparitas (−1)ᵐ⁻¹; permutasi genap jika jumlah siklus genap dalam penguraiannya genap. A₅ terdiri atas permutasi genap pada lima huruf; |A₅| = 5!/2 = 60.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Identitas menyumbang satu unsur. Banyak 3-siklus ialah C(5,3) × 2 = 20: pilih tiga huruf dan salah satu dari dua arah. Banyak 5-siklus ialah (5−1)! = 24. Untuk tipe 2², pilih huruf tetap dalam lima cara, lalu pasangkan empat huruf lainnya menjadi dua transposisi dalam tiga cara; hasilnya 5 × 3 = 15. Jumlahnya 1 + 20 + 24 + 15 = 60.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: (1 2 3)(4 5) ganjil karena 3-siklus genap dan transposisi ganjil; jadi permutasi itu bukan anggota A₅. Sebaliknya, (1 2)(3 4) genap. Hasil akhir: Banyak unsur bertipe 1, 2², 3, dan 5 adalah 1, 15, 20, dan 24. Verifikasi: Jumlahnya 60. Latihan: Tentukan paritas (1 2 3 4 5) dari penguraiannya menjadi transposisi.</p>
<h4>Batas Cakupan</h4>
<p>Penghitungan ini mengelompokkan unsur menurut tipe siklus, bukan kelas konjugasi di A₅. Tipe yang sama dapat membentuk lebih dari satu kelas, seperti terjadi pada 5-siklus. Karena itu, banyak unsur bertipe tertentu belum menentukan ukuran satu kelas konjugasi.</p>
<h4>Keterkaitan</h4>
<p>Penghitungan tipe siklus menyediakan data untuk memakai rumus kelas konjugasi dan membuktikan kesederhanaan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>C. Pemisahan kelas 5-siklus</h3></summary>
<p><strong>Catatan:</strong> Kelas 5-siklus di A₅ terbelah karena centralizer setiap 5-siklus seluruhnya berada di A₅.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menurunkan ukuran kelas konjugasi 5-siklus di A₅ dan menjelaskan mengapa ada dua kelas, masing-masing berukuran 12.</p>
<h4>Poin bahasan</h4>
<p>Di S₅, centralizer suatu 5-siklus dibentuk oleh pangkat siklus itu dan berorde lima. Semua pangkatnya genap, sehingga centralizer tersebut berada di A₅. Dengan |A₅| = 60, kelas A₅ berukuran 60/5 = 12. Karena ada 24 buah 5-siklus, semuanya terbagi menjadi dua kelas berukuran 12.</p>
<h4>Definisi &amp; notasi</h4>
<p>Centralizer C_G(x) = {g ∈ G : gx = xg}. Teorema orbit untuk aksi konjugasi menyatakan banyak konjugat x dalam G sama dengan [G:C_G(x)]. Jika centralizer di Sₙ tidak mendapat unsur ganjil tambahan di luar Aₙ, kelas Sₙ terbelah menjadi dua kelas Aₙ yang sama besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ambil x = (1 2 3 4 5). Di S₅, permutasi yang komutatif dengan x ditentukan oleh citra 1, sehingga C_S₅(x) = ⟨x⟩ dan berorde lima. Karena x genap, semua pangkat xʲ juga genap; jadi C_A₅(x) = C_S₅(x). Ukuran kelas A₅ ialah [A₅:C_A₅(x)] = 60/5 = 12. Banyak 5-siklus ialah (5−1)! = 24, sehingga ada 24/12 = 2 kelas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Orde (1 2 3 4 5) adalah lima, dan centralizer-nya di A₅ berorde lima. Hasil akhir: Kelas konjugasinya berukuran 12; seluruh 5-siklus membentuk dua kelas berukuran 12. Verifikasi: 12 + 12 = 24. Latihan: Hitung ukuran kelas 3-siklus dengan menentukan ordonya dan centralizer yang sesuai.</p>
<h4>Batas Cakupan</h4>
<p>Pemisahan ini khusus untuk 5-siklus dalam A₅. Tidak setiap tipe siklus dalam Aₙ selalu terbelah. Untuk tipe lain, ukuran centralizer dan keberadaan permutasi ganjil di dalamnya harus diperiksa tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Pemisahan kelas penting dalam daftar kelas konjugasi A₅ dan uji ukuran subgrup normal. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>D. Uji normalitas dengan ukuran kelas</h3></summary>
<p><strong>Catatan:</strong> Subgrup normal A₅ harus merupakan gabungan kelas konjugasi yang memuat identitas dan ukurannya membagi 60.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membuktikan subgrup normal A₅ hanya {e} dan A₅ dengan membatasi ukurannya melalui jumlah ukuran kelas konjugasi.</p>
<h4>Poin bahasan</h4>
<p>Kelas konjugasi A₅ berukuran 1, 15, 20, 12, dan 12. Setiap subgrup normal merupakan gabungan kelas-kelas tersebut. Karena kelas identitas harus termasuk, ukurannya berbentuk 1 ditambah suatu jumlah dari 15, 20, 12, dan 12. Ukuran itu juga harus membagi 60.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika N ⊴ G dan x ∈ N, maka gxg⁻¹ ∈ N untuk setiap g ∈ G; dengan demikian N merupakan gabungan kelas konjugasi. Teorema Lagrange menyatakan |N| membagi |G|. Grup sederhana tidak memiliki subgrup normal sejati selain subgrup identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Semua kemungkinan ukuran N berbentuk 1 + 15a + 20b + 12c, dengan a,b ∈ {0,1} dan c ∈ {0,1,2}. Nilai yang muncul ialah 1, 13, 16, 21, 25, 28, 33, 36, 40, 45, 48, dan 60. Hanya 1 dan 60 yang membagi 60. Maka N berukuran 1 atau 60; dalam kasus terakhir N = A₅.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: Memilih kelas ukuran 15 dan satu kelas ukuran 12 memberi calon jumlah 1 + 15 + 12 = 28. Hasil akhir: Ukuran 28 tidak mungkin menjadi ukuran subgrup A₅ karena 28 tidak membagi 60. Verifikasi: 60 = 2² × 3 × 5, sedangkan 28 = 2² × 7. Latihan: Periksa seluruh nilai dari 1 + 15a + 20b + 12c.</p>
<h4>Batas Cakupan</h4>
<p>Uji ini memakai fakta bahwa subgrup normal merupakan gabungan kelas konjugasi; jumlah kelas saja tidak cukup untuk menguji subgrup sembarang. Perhitungan juga bergantung pada daftar kelas A₅ yang telah dibuktikan, termasuk pemisahan kelas 5-siklus.</p>
<h4>Keterkaitan</h4>
<p>Argumen ukuran kelas membuktikan langsung bahwa A₅ sederhana dan menghubungkan konjugasi, normalitas, serta teorema Lagrange. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>E. Rangkuman batas grup alternating</h3></summary>
<p><strong>Catatan:</strong> Kesimpulan tentang A₄ tidak boleh diperluas ke semua grup alternating Aₙ tanpa pemeriksaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum perbedaan struktural A₄ dan A₅ serta membatasi generalisasi tentang kesederhanaan grup alternating.</p>
<h4>Poin bahasan</h4>
<p>A₄ memiliki subgrup normal V₄ dan tidak memiliki subgrup berorde enam, sedangkan A₅ sederhana. Ini menunjukkan bahwa ketiadaan subgrup normal tertentu tidak membuktikan kesederhanaan. Klaim untuk Aₙ harus didukung argumen yang sesuai dengan n dan struktur kelas konjugasinya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup Aₙ adalah subgrup permutasi genap di Sₙ dan berorde n!/2 untuk n ≥ 2. Grup tidak sederhana jika memiliki subgrup normal sejati selain subgrup identitas. Pada A₄, V₄ terdiri atas identitas dan tiga hasil kali dua transposisi saling lepas; pada A₅, tidak ada subgrup normal sejati bukan identitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menilai kesederhanaan Aₙ, tentukan kelas-kelas konjugasinya, termasuk kemungkinan kelas terbelah. Lalu uji apakah gabungan yang memuat identitas dapat berukuran pembagi |Aₙ| selain 1 dan |Aₙ|. Cari juga subgrup normal yang tampak dari struktur grup. Jangan menyimpulkan kesederhanaan atau ketidaksederhanaan hanya dari hasil tentang orde enam di A₄.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: |A₄| = 4!/2 = 12 dan |V₄| = 4, sehingga V₄ merupakan subgrup sejati. Karena konjugasi mempertahankan tipe hasil kali dua transposisi, V₄ normal. Hasil akhir: A₄ tidak sederhana, tetapi tidak memiliki subgrup berorde enam. Verifikasi: Orde V₄ membagi 12 dan berbeda dari 1 serta 12. Latihan: Jelaskan mengapa bukti ketiadaan subgrup berorde enam tidak meniadakan V₄.</p>
<h4>Batas Cakupan</h4>
<p>Bab ini tidak membuktikan teorema umum tentang kesederhanaan semua Aₙ. Kesimpulan yang dibuktikan terbatas pada A₄ dan A₅. Untuk nilai n lain, gunakan hasil dan hipotesis yang tepat, bukan analogi yang belum dibuktikan.</p>
<h4>Keterkaitan</h4>
<p>Rangkuman ini menyiapkan kajian grup sederhana, kelas konjugasi, dan teorema Sylow, serta membedakan bukti khusus dari teorema umum. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.5 dan §4.6; Gallian (ed. 10, 2021), Bab 23 dan Bab 24.</p>
</details>
</details>

<details><summary><h2>Bab 17: Kesederhanaan Aₙ dan Batas Bukti</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan bahwa Aₙ sederhana untuk n ≥ 5 melalui pembangkitan oleh 3-siklus dan analisis subgrup normal.</p>

<details>
<summary><h3>A. Aₙ dibangkitkan oleh 3-siklus</h3></summary>
<p><strong>Catatan:</strong> Setiap permutasi genap dapat ditulis sebagai hasil kali 3-siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana transposisi berpasangan menghasilkan 3-siklus, sehingga 3-siklus membangkitkan Aₙ.</p>
<h4>Poin bahasan</h4><p>Permutasi genap memiliki pemfaktoran menjadi jumlah genap transposisi. Pasangkan transposisi-transposisi itu. Jika sepasang sama, hasilnya identitas; jika beririsan, hasilnya satu 3-siklus; jika saling lepas, hasilnya dua 3-siklus.</p>
<h4>Definisi &amp; notasi</h4><p>Aₙ adalah subgrup Sₙ yang terdiri atas permutasi genap. Komposisi dibaca dengan menerapkan faktor paling kanan dahulu. Siklus (a b c) memetakan a ke b, b ke c, dan c ke a.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk a, b, c berbeda, (a b)(b c)=(a b c). Untuk empat label berbeda, (a b)(c d)=(a c b)(a c d). Maka setiap pasangan transposisi adalah hasil kali paling banyak dua 3-siklus. Pemfaktoran transposisi bagi unsur Aₙ berisi bilangan genap faktor; mengelompokkan faktor berpasangan memberi pemfaktoran oleh 3-siklus.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dengan komposisi kanan dahulu, (132)(134) memetakan 1 ke 2, 2 ke 1, 3 ke 4, dan 4 ke 3. Hasilnya (12)(34). Hasil akhir: (12)(34)=(132)(134). Verifikasi: Kedua permutasi menukar 1 dengan 2 dan 3 dengan 4. Latihan: Nyatakan (12)(23) sebagai satu 3-siklus. Jawaban: (123).</p>
<h4>Batas Cakupan</h4><p>Bukti ini menunjukkan pembangkitan, bukan kesederhanaan Aₙ; pembangkitan oleh unsur tertentu saja tidak meniadakan subgrup normal sejati.</p>
<h4>Keterkaitan</h4><p>Hasil ini menyediakan unsur-unsur yang perlu dikendalikan dalam pembuktian kesederhanaan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>B. Subgrup normal yang memuat satu 3-siklus</h3></summary>
<p><strong>Catatan:</strong> Dalam Aₙ untuk n ≥ 5, satu 3-siklus di subgrup normal memaksa subgrup itu sama dengan Aₙ.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghubungkan keberadaan satu 3-siklus dalam subgrup normal dengan pembangkitan seluruh Aₙ.</p>
<h4>Poin bahasan</h4><p>Konjugasi mengubah label suatu siklus. Untuk menunjukkan semua 3-siklus berada dalam subgrup normal, perlu memastikan bahwa pemetaan label dapat dilakukan oleh unsur genap. Dua label tambahan memungkinkan koreksi paritas tanpa mengubah tiga label sasaran.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup N ⊴ Aₙ normal jika g⁻¹Ng=N untuk setiap g ∈ Aₙ. Untuk suatu 3-siklus c dan g ∈ Aₙ, berlaku g⁻¹cg=(g⁻¹(a) g⁻¹(b) g⁻¹(c)) bila c=(a b c).</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil 3-siklus sasaran dan pemetaan label yang membawanya ke siklus tersebut. Jika pemetaan itu ganjil, tukarkan dua label di luar dukungan siklus sasaran. Pertukaran itu membalik paritas, tetapi tidak mengubah tiga label sasaran. Langkah ini memerlukan setidaknya dua label di luar tiga label siklus, sehingga n ≥ 5. Akibatnya semua konjugat yang diperlukan berada di N.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Jika N ⊴ A₅ memuat (123), permutasi genap (12)(45) memberi konjugat (213)=(132), sedangkan konjugasi dengan unsur-unsur A₅ menghasilkan 3-siklus lain. Hasil akhir: N memuat semua 3-siklus. Verifikasi: Setiap konjugat berada di N karena N normal. Latihan: Mengapa argumen koreksi paritas tidak langsung berlaku di A₄? Jawaban: Hanya ada satu label di luar dukungan 3-siklus.</p>
<h4>Batas Cakupan</h4><p>Kesimpulan memerlukan N normal dalam Aₙ dan n ≥ 5; keberadaan 3-siklus dalam subgrup sembarang tidak cukup.</p>
<h4>Keterkaitan</h4><p>Dengan subbab A, diperoleh N=Aₙ. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>C. Lemma bahwa subgrup normal taktrivial memuat 3-siklus</h3></summary>
<p><strong>Catatan:</strong> Komutator yang dibentuk dari unsur takidentitas dalam subgrup normal dapat menghasilkan 3-siklus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami mekanisme yang membawa unsur takidentitas N ⊴ Aₙ menuju suatu 3-siklus dalam N.</p>
<h4>Poin bahasan</h4><p>Karena N normal, konjugat unsur N dan hasil kali dengan inversnya tetap berada di N. Pilih label yang digerakkan oleh unsur tersebut, lalu gunakan konjugasi untuk membatasi dukungan permutasi. Label kelima dalam perhitungan contoh memungkinkan 3-siklus muncul secara terpisah.</p>
<h4>Definisi &amp; notasi</h4><p>Untuk σ ∈ N dan τ ∈ Aₙ, unsur σ⁻¹τσ τ⁻¹ disebut komutator dalam urutan faktor yang ditampilkan. Normalitas memastikan σ⁻¹τσ ∈ N, tetapi τ tidak harus berada di N.</p>
<h4>Rumus &amp; prosedur</h4><p>Contoh langkah awal: Dalam A₅, ambil σ=(12)(34) dan τ=(123). Maka δ=σ⁻¹τσ τ⁻¹=(13)(24). Selanjutnya ambil μ=(135). Perhitungan dengan komposisi kanan dahulu memberi μ⁻¹δμδ=(135). Karena δ ∈ N dan N normal, μ⁻¹δμ ∈ N; akibatnya μ⁻¹δμδ ∈ N.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: δ=(13)(24) dan μ=(135), sehingga μ⁻¹δμδ memetakan 1 ke 3, 3 ke 5, dan 5 ke 1; label 2 dan 4 tetap. Hasil akhir: μ⁻¹δμδ=(135). Verifikasi: Hasilnya memiliki dukungan tepat {1,3,5} dan berorde 3. Verifikasi tambahan: (135) genap, maka ia berada di A₅. Latihan: Sebutkan label yang tetap. Jawaban: 2 dan 4.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini memperlihatkan mekanisme untuk unsur dengan bentuk tertentu, bukan seluruh bukti lemma bagi setiap σ takidentitas. Kasus-kasus bentuk siklus lain harus ditangani agar kesimpulan umum berlaku.</p>
<h4>Keterkaitan</h4><p>Lemma ini, bersama hasil pembangkitan pada subbab A, menjadi jalur menuju kesederhanaan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>D. Teorema kesederhanaan grup alternating</h3></summary>
<p><strong>Catatan:</strong> Untuk setiap n ≥ 5, Aₙ adalah grup sederhana takabelian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun pembangkitan oleh 3-siklus dan lemma subgrup normal menjadi bukti kesederhanaan Aₙ.</p>
<h4>Poin bahasan</h4><p>Kesederhanaan berarti grup tidak memiliki subgrup normal selain subgrup identitas dan grup itu sendiri. Bukti memakai dua tahap: setiap subgrup normal taktrivial memuat 3-siklus, lalu satu 3-siklus dalam subgrup normal memaksa seluruh 3-siklus masuk.</p>
<h4>Definisi &amp; notasi</h4><p>Grup sederhana adalah grup taktrivial tanpa subgrup normal sejati taktrivial. Aₙ memiliki orde n!/2 untuk n ≥ 2, sebab tanda permutasi membagi Sₙ menjadi dua kelas berukuran sama.</p>
<h4>Rumus &amp; prosedur</h4><p>Ambil N ⊴ Aₙ dengan N ≠ {e}. Lemma memberi 3-siklus dalam N. Subbab B menunjukkan N memuat semua 3-siklus. Subbab A menyatakan bahwa 3-siklus membangkitkan Aₙ. Jadi N=Aₙ. Untuk ketakabelian, misalnya dalam A₅, (123) dan (124) tidak saling komutatif; karena itu Aₙ takabelian untuk n ≥ 5.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Orde A₅ adalah 5!/2=60, sedangkan orde A₆ adalah 6!/2=360. Hasil akhir: Keduanya sederhana menurut teorema, meskipun ordonya berbeda. Verifikasi: Kedua nilai mengikuti rumus n!/2 dan n ≥ 5. Latihan: Berapa orde A₇? Jawaban: 7!/2=2520.</p>
<h4>Batas Cakupan</h4><p>Teorema berlaku untuk n ≥ 5. A₃ bersifat siklik berorde 3 dan sederhana sebagai grup, tetapi abelian; A₄ tidak sederhana karena memiliki subgrup normal sejati yang berorde 4.</p>
<h4>Keterkaitan</h4><p>Perbedaan orde A₅ dan A₆ tidak memengaruhi pemenuhan syarat n ≥ 5. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>E. Grup alternating dan klasifikasi grup sederhana berhingga</h3></summary>
<p><strong>Catatan:</strong> Grup alternating memberi keluarga penting grup sederhana takabelian, tetapi bukan satu-satunya keluarga.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menempatkan teorema kesederhanaan Aₙ dalam gambaran klasifikasi grup sederhana berhingga tanpa menyamakan semua grup sederhana dengan grup alternating.</p>
<h4>Poin bahasan</h4><p>Untuk setiap n ≥ 5, Aₙ merupakan grup sederhana takabelian. Namun, ada grup sederhana berhingga yang tidak isomorfik dengan Aₙ mana pun. Klasifikasi grup sederhana berhingga menyatakan bahwa grup-grup tersebut terbagi dalam keluarga siklik berorde prima, keluarga alternating, keluarga grup sederhana tipe Lie, dan 26 grup sporadik.</p>
<h4>Definisi &amp; notasi</h4><p>Dua grup isomorfik jika ada pemetaan bijektif yang mempertahankan operasi. Keluarga alternating terdiri atas grup Aₙ dengan n ≥ 5. Grup sederhana berhingga selain grup siklik berorde prima bersifat takabelian.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk menguji apakah suatu grup sederhana berhingga termasuk keluarga alternating, bandingkan strukturnya dengan Aₙ; kesamaan orde saja tidak membuktikan isomorfisme. Klasifikasi menyatakan keberadaan keluarga-keluarga lain, bukan bahwa setiap grup sederhana takabelian adalah Aₙ. Contoh pembanding dapat diambil dari PSL(2,7), grup sederhana berorde 168, sedangkan orde Aₙ untuk n=5, 6, 7 berturut-turut 60, 360, dan 2520.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: PSL(2,7) berorde 168, yang berbeda dari 60, 360, dan 2520. Hasil akhir: PSL(2,7) bukan isomorfik dengan A₅, A₆, atau A₇. Verifikasi: Grup isomorfik harus memiliki orde sama; perbandingan ini tidak sendirinya menyingkirkan semua Aₙ. Latihan: Apa yang dapat disimpulkan jika orde dua grup berbeda? Jawaban: Keduanya tidak isomorfik.</p>
<h4>Batas Cakupan</h4><p>Bab ini membuktikan kesederhanaan Aₙ, bukan teorema klasifikasi. Uraian keluarga lain hanya menunjukkan batas kesimpulan dan tidak mengembangkan konstruksi atau pembuktiannya.</p>
<h4>Keterkaitan</h4><p>Teorema Aₙ merupakan satu bagian dari teori grup sederhana berhingga; kesederhanaan tidak berarti semua grup sederhana takabelian adalah alternating. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>
</details>

<details><summary><h2>Bab 18: Peta klasifikasi grup sederhana hingga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan empat kelompok besar dalam klasifikasi grup sederhana berhingga, batas bukti, dan perannya.</p>

<details>
<summary><h3>A. Empat kelompok besar</h3></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan empat kelompok besar, membedakan keluarga tak berhingga dari contoh sporadik, dan menjelaskan batas kesimpulan dari perangkat lunak.</p>

<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mengenali empat kelompok besar grup sederhana hingga dan menggolongkan contoh dasar. Mahasiswa juga membedakan nama struktural, deskripsi berbeda bagi grup yang sama, dan bukti matematis dari keluaran perangkat lunak.</p>
<h4>Poin bahasan</h4>
<p>Empat kelompok itu ialah grup siklik berorde prima, grup alternating Aₙ untuk n ≥ 5, grup sederhana tipe Lie, dan 26 grup sporadik. Ini merupakan peta klasifikasi, bukan daftar nama tanpa tumpang tindih. Satu grup dapat memiliki beberapa deskripsi; karena itu, penghitungan dilakukan berdasarkan kelas isomorfisme, bukan banyaknya nama.</p>
<h4>Definisi &amp; notasi</h4>
<p>Grup G sederhana berarti G tidak trivial dan tidak memiliki subgrup normal selain {e} dan G. Grup sederhana hingga dipahami hingga isomorfisme. Cₚ menyatakan grup siklik berorde prima p, sedangkan Aₙ menyatakan grup alternating pada n huruf. “Tipe Lie” mengacu pada keluarga yang dibangun secara struktural dari objek linear atas medan hingga; beberapa kasus kecil memerlukan penanganan khusus dalam klasifikasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk menggolongkan contoh, pastikan kesederhanaannya, lalu tentukan apakah contoh itu siklik berorde prima, alternating, berasal dari konstruksi tipe Lie, atau sporadik. Periksa pula kemungkinan isomorfisme dengan contoh lain. Orde berguna sebagai pemeriksaan awal: grup isomorfik mesti berorde sama, tetapi kesamaan orde tidak membuktikan isomorfisme.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: C₅ berorde 5 dan sederhana karena 5 prima; A₅ berorde 5!/2 = 60 dan termasuk keluarga alternating; PSL(2,7) berorde 168 dan termasuk tipe Lie; M₁₁ termasuk sporadik. Hasil akhir: keempat contoh mewakili empat kelompok besar. Verifikasi: orde C₅ prima, sedangkan tiga contoh lain memiliki deskripsi keluarga tersebut. Latihan: sebutkan keluarga bagi C₇ dan A₆ beserta alasannya.</p>
<h4>Batas Cakupan</h4>
<p>Bagian ini memberi kerangka pengenalan, bukan bukti lengkap teorema klasifikasi. Keanggotaan dalam suatu keluarga tidak membuktikan bahwa setiap objek di dalamnya sederhana; parameter dan kasus kecil dapat memerlukan pemeriksaan tersendiri.</p>
<h4>Keterkaitan</h4>
<p>Peta klasifikasi menjadi kerangka untuk mempelajari konstruksi dan sifat tiap keluarga. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>B. Keluarga tipe Lie sebagai nama struktural</h3></summary>
<p><strong>Catatan:</strong> Nama keluarga tipe Lie menunjukkan sumber konstruksi dan parameternya, bukan sekadar orde grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa membaca nama PSL(2,7) sebagai penanda struktural dan menjelaskan peran medan serta ukuran matriks dalam nama keluarga Lie.</p>
<h4>Poin bahasan</h4>
<p>Grup linear khusus dibentuk dari matriks berdeterminan satu. Konstruksi projektif mengidentifikasi unsur pusat tertentu sehingga bertindak efektif pada struktur projektif. Dalam PSL(2,7), angka 2 menunjukkan ukuran matriks dan 7 menunjukkan medan dengan tujuh unsur. Notasi ini memuat informasi konstruksi yang tidak tercermin hanya dalam orde grup.</p>
<h4>Definisi &amp; notasi</h4>
<p>SL(2,7) ialah grup matriks 2 × 2 berdeterminan satu dengan entri di ℤ/7ℤ. PSL(2,7) diperoleh dengan membagi SL(2,7) oleh pusatnya. Karena medan berkarakter ganjil, pusat SL(2,7) terdiri atas I dan −I, sehingga |PSL(2,7)| = |SL(2,7)|/2. Istilah “projektif” merujuk pada penghilangan tindakan skalar pusat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk medan berhingga berorde q, |SL(2,q)| = q(q² − 1). Jika pusat yang dibagi berorde d, maka |PSL(2,q)| = q(q² − 1)/d. Untuk q = 7 dan d = 2, |PSL(2,7)| = 7(49 − 1)/2 = 168. Perhitungan orde memeriksa konsistensi parameter, tetapi bukan pengganti definisi konstruksi atau bukti kesederhanaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: |SL(2,7)| = 7(7² − 1) = 336; membagi pusat berorde 2 menghasilkan orde 168. Hasil akhir: PSL(2,7) berorde 168. Verifikasi: 336/2 = 168. Latihan: jelaskan mengapa nama ini menyebut lapangan dan ukuran matriks, bukan parameter orde semata.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini tidak menguraikan semua keluarga tipe Lie, kelompok pusat, atau pengecualian pada parameter kecil. Notasi PSL(2,7) juga tidak menyatakan bahwa setiap grup berorde 168 isomorfik dengannya.</p>
<h4>Keterkaitan</h4>
<p>Bahasan ini menghubungkan aritmetika medan hingga dengan grup sederhana. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Judson (2024), §15.1.</p>
</details>

<details>
<summary><h3>C. Pengecualian dan nama ganda</h3></summary>
<p><strong>Catatan:</strong> Beberapa nama bagi satu grup harus diputuskan melalui isomorfisme, bukan dihitung sebagai objek berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa mengenali A₅, PSL(2,4), dan PSL(2,5) sebagai tiga deskripsi bagi satu kelas isomorfisme serta membedakan pemeriksaan perlu dari bukti cukup.</p>
<h4>Poin bahasan</h4>
<p>Nama alternating menekankan permutasi genap, sedangkan nama PSL menekankan konstruksi matriks atas medan tertentu. Perbedaan asal deskripsi tidak menghalangi grup-grup itu untuk isomorfik. Orde sama merupakan syarat perlu bagi isomorfisme, tetapi grup tak isomorfik dapat memiliki orde sama. Identifikasi memerlukan pemetaan yang mempertahankan operasi atau argumen struktural yang sah.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua grup G dan H isomorfik jika terdapat bijeksi φ: G → H dengan φ(xy) = φ(x)φ(y) untuk setiap x dan y di G. Isomorfisme mempertahankan invarian seperti orde grup, orde unsur, dan struktur kelas konjugasi. Invarian yang cocok membantu menguji kemungkinan isomorfisme, tetapi kecocokan beberapa invarian umumnya tidak menjaminnya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk PSL(2,4), orde SL(2,4) adalah 4(4² − 1) = 60; pusatnya trivial, sehingga orde PSL(2,4) juga 60. Untuk PSL(2,5), orde SL(2,5) adalah 5(5² − 1) = 120; pusatnya berorde 2, sehingga orde PSL(2,5) adalah 60. A₅ berorde 5!/2 = 60. Kesamaan ini lolos uji orde, tetapi isomorfisme memerlukan bukti tambahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: |A₅| = 60, |PSL(2,4)| = 60, dan |PSL(2,5)| = 60. Hasil akhir: ketiganya berorde sama; identifikasi yang dikenal adalah A₅ ≅ PSL(2,4) ≅ PSL(2,5). Verifikasi: orde konsisten, dan kesetaraan grup dibuktikan dengan argumen isomorfisme, bukan hitungan orde saja. Latihan: jelaskan invarian yang dipakai untuk memastikan ketiga nama itu menunjuk grup yang sama.</p>
<h4>Batas Cakupan</h4>
<p>Kesamaan orde, kesederhanaan, atau beberapa nilai invarian tidak cukup sebagai bukti umum isomorfisme. Kesetaraan tersebut dinyatakan sebagai fakta struktural; pembuktian konstruktif lengkap berada di luar cakupan subbab.</p>
<h4>Keterkaitan</h4>
<p>Contoh ini memperlihatkan perlunya membedakan grup dari cara grup itu dideskripsikan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>D. Dua puluh enam grup sporadik</h3></summary>
<p><strong>Catatan:</strong> Grup sporadik melengkapi peta klasifikasi sebagai 26 contoh terpisah, bukan keluarga tak berhingga berparameter.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa menjelaskan arti “sporadik” dalam klasifikasi grup sederhana hingga dan membedakannya dari keluarga alternating yang memiliki anggota untuk setiap n ≥ 5.</p>
<h4>Poin bahasan</h4>
<p>M₁₁, M₁₂, dan J₁ adalah contoh grup sporadik. Secara keseluruhan terdapat 26 grup sederhana sporadik hingga isomorfisme. Berbeda dari Aₙ, yang indeks n-nya menghasilkan keluarga berparameter, grup sporadik tidak membentuk deret tak berhingga dengan parameter berjalan. Nama dan notasi setiap anggota merujuk pada objek tertentu, bukan rumus umum yang menghasilkan anggota baru tanpa batas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dalam peta klasifikasi, “sporadik” menamai grup sederhana hingga yang bukan anggota keluarga siklik berorde prima, alternating, atau tipe Lie. Istilah ini bersifat klasifikatoris: ia menunjukkan posisi grup dalam daftar lengkap, bukan bahwa grup itu tidak memiliki pola atau hubungan matematis. M₁₁ dan M₁₂ adalah nama standar grup sporadik, demikian pula J₁.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk memilah contoh, periksa dahulu apakah grup termasuk keluarga berparameter yang dikenal. Jika tidak, identifikasi terhadap daftar sporadik harus didukung informasi struktural yang memadai. Jumlah 26 menghitung kelas isomorfisme sporadik, bukan banyaknya cara menulis nama grup. Gunakan isomorfisme untuk menentukan apakah dua nama merujuk objek yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A₅ adalah grup alternating dengan n = 5 dan berorde 5!/2 = 60; M₁₁ adalah anggota keluarga sporadik dan berorde 7920. Hasil akhir: A₅ berada dalam keluarga alternating, sedangkan M₁₁ termasuk sporadik. Verifikasi: deskripsi keluarga keduanya berbeda dan ordonya juga berbeda, sehingga keduanya tidak isomorfik. Latihan: bedakan penamaan sporadik dari keluarga alternating dengan A₅ dan M₁₁.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menyajikan daftar lengkap 26 grup, pembuktian keberadaan masing-masing, ataupun bukti kelengkapan daftar. Keanggotaan M₁₁, M₁₂, dan J₁ dinyatakan sebagai fakta klasifikasi.</p>
<h4>Keterkaitan</h4>
<p>Kelompok sporadik menunjukkan bahwa klasifikasi memerlukan keluarga umum sekaligus daftar pengecualian terbatas. Sumber: Dummit &amp; Foote (ed. 3, 2004), §4.6; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>E. Status teorema versus konstruksi perangkat lunak</h3></summary>
<p><strong>Catatan:</strong> Keluaran perangkat lunak yang menggolongkan grup tidak dengan sendirinya membuktikan hipotesis yang dipakai ataupun teorema klasifikasi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mahasiswa menulis kesimpulan yang tepat dari fungsi GAP IsomorphismTypeInfoFiniteSimpleGroup saat diterapkan pada A₅, dengan membedakan informasi komputasi dari bukti kesederhanaan.</p>
<h4>Poin bahasan</h4>
<p>Fungsi tersebut mengembalikan informasi tipe isomorfisme untuk grup sederhana hingga yang menjadi masukan, sesuai cakupan fungsi. Penggunaan fungsi mengandaikan bahwa masukan memenuhi prasyarat kesederhanaan; keluaran taksonomi bukan bukti prasyarat itu. Satu hasil komputasi juga tidak membuktikan Teorema Klasifikasi Grup Sederhana Hingga, yaitu pernyataan umum tentang seluruh grup sederhana hingga.</p>
<h4>Definisi &amp; notasi</h4>
<p>Uji kesederhanaan adalah argumen yang menetapkan bahwa suatu grup tidak memiliki subgrup normal tak trivial dan sejati. Tipe isomorfisme mengidentifikasi kelas grup yang saling isomorfik. Hasil fungsi perangkat lunak harus dibaca menurut dokumentasi, versi, format keluaran, dan prasyaratnya; hasil itu bukan pengganti penjelasan matematis tentang asumsi masukan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>Pastikan objek masukan dan prasyarat fungsi, jalankan fungsi pada representasi grup yang tepat, lalu laporkan keluaran sebagai klasifikasi komputasional bersyarat. Jika kesederhanaan perlu diklaim, berikan bukti terpisah atau rujuk teorema yang berlaku. Jangan menyimpulkan kelengkapan klasifikasi dari pemeriksaan satu atau beberapa grup.</p>
<h4>Contoh &amp; latihan</h4>
<p>Contoh terhitung: A₅ berorde 60 dan dikenal sebagai grup sederhana hingga; fungsi GAP tersebut mengembalikan informasi tipe untuk grup sederhana hingga itu. Hasil akhir: keluaran dapat dilaporkan sebagai identifikasi tipe isomorfisme A₅ menurut fungsi dan versi yang digunakan. Verifikasi: cocokkan nilai keluaran dengan dokumentasi; orde 60 saja tidak membuktikan kesederhanaan. Latihan: tuliskan kalimat status yang sah untuk hasil fungsi pada A₅.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan format keluaran untuk setiap versi GAP, menjalankan perangkat lunak, atau membuktikan kesederhanaan A₅ dan teorema klasifikasi. Klaim komputasi harus menyebut prasyarat dan tidak boleh melampaui hasil yang benar-benar diberikan.</p>
<h4>Keterkaitan</h4>
<p>Pembedaan penghitungan komputasional dari pembuktian berlaku luas dalam aljabar hingga. Sumber: Judson (2024), §15.1; Dummit &amp; Foote (ed. 3, 2004), §4.6.</p>
</details>
</details>

<details><summary><h2>Bab 19: Deret komposisi dan arti faktor sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas deret komposisi, Teorema Jordan–Hölder, dan sertifikat klasifikasi grup abelian berhingga.</p>

<details>
<summary><h3>A. Deret normal dan subnormal</h3></summary>
<p><strong>Catatan:</strong> Deret normal mengurai grup menjadi faktor sederhana. Faktor-faktor deret komposisi tidak bergantung pada pilihan deret, tetapi tidak selalu menentukan grup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memahami deret subnormal, deret komposisi, faktor sederhana, dan kesimpulan Jordan–Hölder; menyusun contoh grup berhingga; serta membedakan klasifikasi faktor dari klasifikasi grup.</p>
<h4>Poin bahasan</h4><p>Urutan subgrup normal, keberadaan deret komposisi, keunikan faktor hingga urutan, grup dengan faktor sama tetapi struktur berbeda, dan penerapan pada grup abelian berorde 72.</p>
<h4>Definisi &amp; notasi</h4><p>Ditulis H ⊴ K jika H subgrup normal di K. Deret subnormal bagi G adalah rantai {e} = G₀ ⊴ G₁ ⊴ ⋯ ⊴ Gₙ = G. Faktornya ialah Gᵢ₊₁/Gᵢ. Faktor sederhana adalah grup taktrivial tanpa subgrup normal sejati taktrivial.</p>
<h4>Rumus &amp; prosedur</h4><p>Periksa normalitas setiap tingkat berturut-turut, bukan hanya terhadap G, lalu bentuk hasil bagi dua suku berurutan. Deret komposisi adalah deret subnormal dengan setiap faktor sederhana. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam C₄ = ⟨a⟩, rantai {e} ⊴ ⟨a²⟩ ⊴ C₄ memiliki indeks 2 dan 2. Hasil akhir: Setiap inklusi normal dan setiap faktor berorde 2. Verifikasi: ⟨a²⟩ memiliki dua unsur dan merupakan subgrup C₄. Latihan: Periksa rantai analog dalam C₈.</p>
<h4>Batas Cakupan</h4><p>Subbab ini memperkenalkan definisi dan pemeriksaan deret; keberadaan serta ketunggalan faktor dibahas berikutnya. Tidak semua tingkat harus normal di G.</p>
<h4>Keterkaitan</h4><p>Deret subnormal menjadi kerangka deret komposisi dan teorema Jordan–Hölder. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
</details>

<details>
<summary><h3>B. Deret komposisi</h3></summary>
<p><strong>Catatan:</strong> Deret komposisi mengakhiri penguraian ketika setiap faktor hasil bagi sederhana.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan apakah deret subnormal merupakan deret komposisi dan menafsirkan faktor-faktornya sebagai bagian sederhana penyusun grup.</p>
<h4>Poin bahasan</h4><p>Kesederhanaan faktor, panjang deret, pemeriksaan hasil bagi, dan perbedaan deret komposisi dari rantai normal sebarang.</p>
<h4>Definisi &amp; notasi</h4><p>Deret komposisi bagi G ialah deret subnormal {e} = G₀ ⊴ G₁ ⊴ ⋯ ⊴ Gₙ = G dengan setiap faktor Gᵢ₊₁/Gᵢ sederhana. Faktor-faktor itu disebut faktor komposisi; n adalah panjang deret.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk grup berhingga, hitung setiap hasil bagi dan periksa subgrup normalnya. Grup berorde prima sederhana. Untuk orde komposit, ukuran saja tidak cukup: faktor berorde komposit mungkin sederhana, tetapi normalitas harus diperiksa. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Rantai {e} ⊴ C₂ ⊴ C₄ memiliki faktor C₂/{e} ≅ C₂ dan C₄/C₂ ≅ C₂. Hasil akhir: Rantai itu deret komposisi dengan panjang 2. Verifikasi: C₂ berorde prima sehingga sederhana. Latihan: Tunjukkan bahwa faktor-faktor rantai {e} ⊴ C₃ ⊴ C₉ sederhana.</p>
<h4>Batas Cakupan</h4><p>Deret komposisi tidak menyatakan bahwa G adalah hasil kali langsung faktor-faktornya. Faktor adalah hasil bagi bertingkat; penyatuan faktor dapat memuat informasi tambahan.</p>
<h4>Keterkaitan</h4><p>Deret komposisi ada untuk grup berhingga melalui pemecahan berulang; teorema Jordan–Hölder mengatur ketunggalan faktornya. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
</details>

<details>
<summary><h3>C. Keberadaan pada grup berhingga</h3></summary>
<p><strong>Catatan:</strong> Setiap grup berhingga taktrivial mempunyai deret komposisi, yang dapat dibangun dengan memilih subgrup normal maksimal berulang kali.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonstruksi deret komposisi grup berhingga melalui subgrup normal dan memahami mengapa proses berhenti.</p>
<h4>Poin bahasan</h4><p>Subgrup normal maksimal, hasil bagi sederhana, pengulangan pada subgrup, dan penurunan orde.</p>
<h4>Definisi &amp; notasi</h4><p>Subgrup N ⊴ G disebut maksimal normal jika N ≠ G dan tidak ada subgrup normal G di antara N dan G. Jika N maksimal normal, G/N sederhana: subgrup normal G/N berkorespondensi dengan subgrup normal G yang memuat N.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih N maksimal normal di G, susun deret komposisi N secara rekursif, lalu tambahkan G sebagai tingkat terakhir. Karena |N| &lt; |G|, induksi pada orde memastikan proses berakhir. Untuk grup trivial, deretnya kosong dan panjangnya nol. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam S₃, A₃ = {e, (123), (132)} normal dan berorde 3. Rantai {e} ⊴ A₃ ⊴ S₃ memiliki faktor A₃ ≅ C₃ dan S₃/A₃ ≅ C₂. Hasil akhir: Deret komposisi dengan panjang 2. Verifikasi: Kedua faktor berorde prima sehingga sederhana. Latihan: Buktikan A₃ ⊴ S₃ menggunakan indeks 2.</p>
<h4>Batas Cakupan</h4><p>Konstruksi ini menjamin keberadaan, bukan keunikan rantai atau urutan faktor. Ketunggalan memerlukan teorema Jordan–Hölder; deret berbeda dapat memiliki subgrup perantara berbeda.</p>
<h4>Keterkaitan</h4><p>Contoh S₃ memperlihatkan faktor sederhana siklik berorde prima. Teorema Sylow dapat membantu menemukan subgrup pada contoh lain, tetapi tidak diperlukan dalam konstruksi umum. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
</details>

<details>
<summary><h3>D. Pernyataan Teorema Jordan–Hölder</h3></summary>
<p><strong>Catatan:</strong> Teorema Jordan–Hölder menyatakan bahwa deret komposisi grup berhingga memiliki faktor sama hingga urutan dan isomorfisme.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan ketunggalan faktor komposisi dan membedakannya dari ketunggalan deret subgrup.</p>
<h4>Poin bahasan</h4><p>Kesetaraan multihimpunan faktor, perubahan urutan, isomorfisme faktor, dan batas kesimpulan teorema.</p>
<h4>Definisi &amp; notasi</h4><p>Dua grup isomorfik jika ada pemetaan bijektif yang mempertahankan operasi. Multihimpunan faktor komposisi mencatat kelas isomorfisme beserta banyak kemunculannya, tanpa mencatat urutan.</p>
<h4>Rumus &amp; prosedur</h4><p>Jika G berhingga memiliki dua deret komposisi dengan faktor A₁,…,Aₙ dan B₁,…,Bₘ, maka n = m dan ada pengurutan ulang sehingga Aᵢ ≅ Bᵢ untuk setiap i. Rantai subgrupnya tidak harus identik. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Dalam C₆ = ⟨a⟩, rantai {e} ⊴ ⟨a³⟩ ⊴ C₆ memberi faktor C₂ lalu C₃; rantai {e} ⊴ ⟨a²⟩ ⊴ C₆ memberi faktor C₃ lalu C₂. Hasil akhir: Kedua deret memiliki faktor C₂ dan C₃. Verifikasi: ⟨a³⟩ berorde 2 dan ⟨a²⟩ berorde 3, sehingga indeksnya 2 dan 3 dalam urutan berbeda. Latihan: Tuliskan hasil bagi setiap tingkat secara eksplisit.</p>
<h4>Batas Cakupan</h4><p>Teorema berlaku bagi deret komposisi dan menjamin faktor sama hingga urutan, bukan bahwa faktor menentukan grup. Teorema tidak mengidentifikasi subgrup perantara.</p>
<h4>Keterkaitan</h4><p>Multihimpunan faktor komposisi adalah invarian grup, tetapi bukan data klasifikasi lengkap. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Judson (2024), §13.2.</p>
</details>

<details>
<summary><h3>E. Faktor sama belum berarti grup sama</h3></summary>
<p><strong>Catatan:</strong> Faktor komposisi sama tidak mengakibatkan dua grup isomorfik karena faktor tidak menyimpan seluruh aturan perkalian.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membatasi penafsiran faktor komposisi melalui contoh konkret dan menunjukkan bahwa faktor sama belum menentukan struktur grup.</p>
<h4>Poin bahasan</h4><p>Perbandingan C₄ dengan C₂ × C₂, faktor sederhana yang sama, orde unsur, dan eksponen sebagai invarian pembeda.</p>
<h4>Definisi &amp; notasi</h4><p>Eksponen grup berhingga adalah bilangan bulat positif terkecil m sehingga xᵐ = e untuk setiap unsur x. Isomorfisme mempertahankan orde unsur dan eksponen; eksponen berbeda membuktikan grup tidak isomorfik.</p>
<h4>Rumus &amp; prosedur</h4><p>Bangun deret komposisi masing-masing grup, bandingkan faktornya menurut Jordan–Hölder, lalu uji isomorfisme dengan invarian lain. Faktor mencatat lapisan hasil bagi, bukan seluruh hubungan perkalian antarlapisan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Gallian (ed. 10, 2021), Bab 24.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: C₄ memiliki rantai {e} ⊴ ⟨a²⟩ ⊴ C₄ dengan dua faktor C₂. C₂ × C₂ memiliki rantai {e} ⊴ C₂ × {e} ⊴ C₂ × C₂, juga dengan dua faktor C₂. Hasil akhir: Kedua grup tidak isomorfik. Verifikasi: C₄ memiliki unsur berorde 4, sedangkan setiap unsur takidentitas C₂ × C₂ berorde 2; eksponennya masing-masing 4 dan 2. Latihan: Hitung banyak unsur berorde 2 pada kedua grup.</p>
<h4>Batas Cakupan</h4><p>Kesamaan faktor perlu dipenuhi oleh grup berhingga yang isomorfik, tetapi tidak cukup. Klasifikasi memerlukan invarian dan struktur tambahan yang sesuai.</p>
<h4>Keterkaitan</h4><p>Contoh ini membedakan teorema Jordan–Hölder dari klasifikasi grup. Untuk grup abelian berhingga, teorema struktur memberi deskripsi lebih rinci melalui faktor siklik berorde pangkat prima. Sumber: Dummit &amp; Foote (ed. 3, 2004), §3.4; Gallian (ed. 10, 2021), Bab 24.</p>
</details>

<details>
<summary><h3>F. Sertifikat klasifikasi abelian akhir</h3></summary>
<p><strong>Catatan:</strong> Enam tipe grup abelian berorde 72 dapat ditentukan dengan memisahkan komponen 2-primer dan 3-primer.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun enam tipe grup abelian berorde 72 dan memilih invarian untuk membedakan pasangan dengan faktor komposisi sama.</p>
<h4>Poin bahasan</h4><p>Faktorisasi 72 = 2³ · 3², dekomposisi komponen primer, partisi eksponen, daftar tipe, dan eksponen grup sebagai pembeda.</p>
<h4>Definisi &amp; notasi</h4><p>Grup abelian berhingga merupakan hasil kali langsung komponen primernya. Bagian 2-primer berorde 2³ bertipe C₈, C₄ × C₂, atau C₂³. Bagian 3-primer berorde 3² bertipe C₉ atau C₃².</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih satu tipe dari setiap bagian primer. Enam hasil kali langsungnya ialah C₈ × C₉, C₈ × C₃², C₄ × C₂ × C₉, C₄ × C₂ × C₃², C₂³ × C₉, dan C₂³ × C₃². Eksponen hasil kali adalah kelipatan persekutuan terkecil eksponen faktor. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
<h4>Contoh &amp; latihan</h4><p>Contoh terhitung: Bandingkan C₈ × C₉ dengan C₄ × C₂ × C₉. Hasil akhir: Keduanya berorde 72 dan memiliki faktor komposisi C₂ tiga kali serta C₃ dua kali, tetapi tidak isomorfik. Verifikasi: Eksponen pertama lcm(8, 9) = 72, sedangkan eksponen kedua lcm(4, 2, 9) = 36; eksponennya berbeda. Latihan: Tentukan eksponen keenam tipe dan pilih invarian pembeda untuk setiap pasangan.</p>
<h4>Batas Cakupan</h4><p>Daftar ini hanya mencakup grup abelian. Kesimpulannya mengikuti teorema struktur grup abelian berhingga; faktor komposisi saja tidak memberi daftar lengkap grup berorde 72 yang tidak abelian.</p>
<h4>Keterkaitan</h4><p>Teorema struktur menentukan komponen siklik, sedangkan teorema Jordan–Hölder hanya menetapkan faktor sederhana hingga urutan. Sumber: Dummit &amp; Foote (ed. 3, 2004), §5.2; Gallian (ed. 10, 2021), Bab 11.</p>
</details>
</details>
