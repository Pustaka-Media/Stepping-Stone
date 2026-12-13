<h1>Channel Coding: Kapasitas dan Shannon Limit</h1>
<h2>Daftar Bab Buku 21</h2>
<p><strong>Batas Cakupan:</strong> Channel coding (Shannon capacity, noisy channel, coding theorem, SNR, bandwidth efficiency); aplikasi (Wi-Fi, 5G, satelit); aplikasi telekomunikasi. TIDAK membahas teori informasi dasar (dibahas di Buku 17).</p>
<details>
<summary><h2>Bab 1: Peta Masalah Komunikasi Andal &amp; Model Kanal Diskret Tanpa Memori (DMC)</h2></summary>
<p><strong>Catatan:</strong> Merumuskan pertanyaan fundamental Shannon (1948) tentang transmisi andal di tengah derau serta memformalkan Kanal Diskret Tanpa Memori (DMC).</p>
<details>
<summary><h3>A. Paradigma Shannon (1948): Laju Positif dengan Peluang Galat Menuju Nol</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan perbedaan antara pengulangan naif (laju → 0) dan pengkodean blok Shannon (laju R &lt; C dengan P_e → 0).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model komunikasi dasar Shannon: sumber, pengkode kanal, kanal berderau, dekoder, dan tujuan.</li>
<li>Paradoks pra-1948: anggapan bahwa menekan galat pada kanal berderau memaksa laju transmisi menuju nol.</li>
<li>Pernyataan konseptual Teorema Pengkodean Kanal Berderau: eksistensi batas tajam C (kapasitas kanal).</li>
<li>Rujukan: Shannon (1948, A Mathematical Theory of Communication, Bell Syst. Tech. J. 27) §11–§13; Cover &amp; Thomas (2006, Elements of Information Theory, Ed. 2, ISBN 978-0471241959) Bab 7 §7.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah kanal berderau memiliki batas laju maksimum C (bit per penggunaan kanal). Selama laju transmisi R &lt; C, terdapat kode blok berpanjang n yang membuat peluang galat blok P_e^(n) → 0 saat n → ∞.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan pengulangan m kali pada BSC(p): galat turun eksponensial terhadap m, namun laju R = 1/m → 0. 2) Bandingkan dengan pengkodean blok (M, n): jumlah pesan M = 2^(nR) tumbuh eksponensial sambil menjaga R konstan &lt; C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(p = 0,11), pengulangan 3-kali menurunkan galat bit menjadi 3(0,11)²(0,89) + (0,11)³ ≈ 0,0336 dengan laju R = 1/3 ≈ 0,333. Dengan pengkodean blok panjang mendekati kapasitas C ≈ 0,500 bit/penggunaan, laju tetap 0,45 dapat dicapai dengan P_e &lt; 10⁻⁶. Latihan: Jelaskan mengapa pengulangan ganjil m-kali tidak pernah mencapai laju konstan positif saat P_e → 0.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kerangka konseptual masalah pengkodean kanal; pembuktian formal diberikan pada Bab 5 dan 6.</p>
<h4>Keterkaitan</h4>
<p>Menjadi pintu masuk Buku 21 setelah konstruksi kode diskret pada Buku 20 (Koreksi Galat).</p>
<h4>Kesalahan umum</h4>
<p>Mengira kapasitas kanal C adalah batas laju kode tertentu; C adalah sifat intrinsik kanal yang tak dapat dilampaui oleh kode apa pun.</p>
</details>
<details>
<summary><h3>B. Definisi Kanal Diskret Tanpa Memori (DMC) dan Matriks Transisi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan kanal diskret dalam matriks transisi P dan menghitung distribusi keluaran p(y) dari p(x).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Tripel DMC (X, p(y|x), Y) dengan alfabet berhingga X dan Y.</li>
<li>Sifat tanpa memori (memoryless): p(yⁿ | xⁿ) = ∏_{i=1..n} p(yᵢ | xᵢ).</li>
<li>Matriks stokastik baris P dengan P_{x,y} = p(y|x), P_{x,y} ≥ 0, dan ∑_y p(y|x) = 1.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.1; Gallager (1968, Information Theory and Reliable Communication, ISBN 978-0471290483) Bab 4 §4.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kanal Diskret Tanpa Memori (DMC) didefinisikan oleh alfabet masukan X, alfabet keluaran Y, dan matriks transisi p(y|x) yang tidak bergantung pada waktu maupun simbol sebelumnya: p(yⁿ|xⁿ) = ∏_{i=1..n} p(yᵢ|xᵢ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun matriks P berukuran |X| × |Y| dengan tiap baris berjumlah 1. 2) Untuk distribusi masukan p(x), hitung distribusi keluaran p(y) = ∑_x p(x)p(y|x). 3) Hitung distribusi bersama p(x,y) = p(x)p(y|x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan DMC biner dengan p(0|0) = 0,9, p(1|0) = 0,1, p(0|1) = 0,2, p(1|1) = 0,8 dan masukan p(X=0) = 0,4, p(X=1) = 0,6. Maka p(Y=0) = 0,4(0,9) + 0,6(0,2) = 0,48 dan p(Y=1) = 0,4(0,1) + 0,6(0,8) = 0,52. Latihan: Periksa apakah jumlah probabilitas pada setiap kolom matriks P harus sama dengan 1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada DMC stasioner tanpa umpan balik dan tanpa memori; kanal Markov ber-memori (Gilbert-Elliott) dibahas pada Buku 20 Bab 14.A.</p>
<h4>Keterkaitan</h4>
<p>Menjadi objek matematis utama untuk definisi kapasitas informasi pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Mengharuskan jumlah tiap kolom matriks transisi P sama dengan 1; hanya jumlah tiap baris (∑_y p(y|x)) yang wajib bernilai 1.</p>
</details>
<details>
<summary><h3>C. Katalog Kanal Klasik: Noiseless, Noisy Non-Overlapping, BSC, BEC, dan Z-Channel</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan struktur matriks transisi BSC, BEC, Z-Channel, serta kanal dengan keluaran tak tumpang-tindih.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kanal tanpa derau (noiseless) dan mesin ketik berderau (noisy typewriter).</li>
<li>Binary Symmetric Channel (BSC(p)) vs. Binary Erasure Channel (BEC(ε)).</li>
<li>Z-Channel asimetris (galat hanya pada transisi 1 → 0 dengan peluang e, sedangkan 0 → 0 pasti).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.1; MacKay (2003, ITILA, ISBN 978-0521642981) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>BSC(p) membalik bit dengan peluang p (Y ∈ {0,1}); BEC(ε) mengirim bit utuh dengan peluang 1 − ε atau menghapusnya menjadi simbol '?' dengan peluang ε (Y ∈ {0, 1, ?}); Z-Channel memiliki p(0|0) = 1 dan p(0|1) = e.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gambar graf bipartit transisi X → Y. 2) Identifikasi apakah galat dapat dikenali (BEC) atau tersamar sebagai bit valid lain (BSC). 3) Catat sifat simetri baris/kolom matriks P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal noisy typewriter dengan 26 huruf di mana tiap huruf dipetakan ke dirinya sendiri atau huruf berikutnya masing-masing berpeluang 1/2, pemakaian 13 huruf berjarak genap (A, C, E, ...) memisahkan keluaran menjadi 13 pasang himpunan saling lepas sehingga C = log₂(13) ≈ 3,700 bit/simbol tanpa galat! Latihan: Gambar graf bipartit dan matriks transisi 2 × 3 untuk BEC(ε = 0,2).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada taksonomi DMC dasar; penurunan rumus kapasitas eksak masing-masing kanal dibahas di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi contoh uji untuk teorema kapasitas Bab 2–3.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan BEC(ε) dengan BSC(p = ε); pada BEC penerima tahu persis posisi bit yang hilang sehingga kapasitasnya 1 − ε, jauh lebih besar daripada 1 − H₂(ε).</p>
</details>
<details>
<summary><h3>D. Tinjauan Ulang Informasi Timbal Balik I(X; Y) dan Sifat Dasar</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung I(X; Y) = H(Y) − H(Y|X) dari distribusi masukan p(x) dan matriks transisi p(y|x).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dua bentuk ekuivalen: I(X; Y) = H(Y) − H(Y|X) = H(X) − H(X|Y) = D_KL(p(x,y) || p(x)p(y)).</li>
<li>Interpretasi equivocation H(X|Y): ketidakpastian rata-rata tentang masukan setelah mengamati keluaran.</li>
<li>Sifat non-negatif I(X; Y) ≥ 0 (nol jika dan hanya jika X dan Y independen).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 2 §2.3–2.4; MacKay (2003, ITILA) Bab 8.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Informasi timbal balik I(X; Y) mengukur pengurangan ketidakpastian tentang X akibat mengamati Y: I(X; Y) = ∑_{x,y} p(x,y) log₂(p(x,y) / (p(x)p(y))) = H(Y) − ∑_x p(x) H(Y | X = x).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung distribusi keluaran p(y) = ∑_x p(x)p(y|x) dan entropinya H(Y). 2) Hitung entropi bersyarat tiap baris H(Y|X=x) lalu rata-ratakan dengan p(x) menjadi H(Y|X). 3) Kurangkan I(X; Y) = H(Y) − H(Y|X).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(p = 0,1) dengan masukan seragam p(0) = p(1) = 0,5: p(Y=0) = p(Y=1) = 0,5 sehingga H(Y) = 1 bit. Setiap baris P memiliki entropi H₂(0,1) ≈ 0,4690 bit, maka H(Y|X) = 0,4690 bit dan I(X; Y) = 1 − 0,4690 = 0,5310 bit. Latihan: Hitung I(X; Y) untuk BSC(0,1) yang sama bila p(X=0) = 0,2 dan p(X=1) = 0,8.</p>
<h4>Batas Cakupan</h4>
<p>Ringkasan operasional I(X; Y) untuk keperluan kanal; aksioma dan ketaksamaan entropi mendalam telah dibahas pada Buku 17.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fungsi objektif yang akan dimaksimalkan terhadap p(x) pada Bab 2.</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara H(Y|X) (entropi derau kanal per baris) dengan H(X|Y) (equivocation di penerima); I(X; Y) = H(Y) − H(Y|X) selalu jauh lebih mudah dihitung dari matriks P.</p>
</details>
<details>
<summary><h3>E. Peta Buku 21 dan Batas Cakupan terhadap Buku 17–20</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memetakan hubungan antara kapasitas teoretis (Buku 21), konstruksi kode aljabar/iteratif (Buku 20), dan kompresi (Buku 17–19).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alur Buku 21: Kapasitas DMC (Bab 1–3) → Bukti Shannon &amp; Eksponen (Bab 4–8) → Kanal Gaussian &amp; Batas Shannon (Bab 9–13) → Polar, TCM, Fading/MIMO, Jaringan, Finite Blocklength (Bab 14–18).</li>
<li>Batas tegas terhadap Buku 17 (dasar entropi), Buku 18–19 (kompresi), dan Buku 20 (Hamming, CRC, BCH, RS, Viterbi).</li>
<li>Peran unik Buku 21: menjawab batas fundamental seberapa dekat kode dapat beroperasi ke laju maksimum.</li>
<li>Rujukan: Shannon (1948, Bell Syst. Tech. J. 27) §1; Lin &amp; Costello (2004, Error Control Coding, Ed. 2, ISBN 978-0130426727) Bab 1 §1.1–1.6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas informasi C = max_{p(x)} I(X; Y) (konseptual) dan kapasitas operasional C_op (supremum laju R yang masih memungkinkan P_e → 0) terbukti identik oleh Teorema Pengkodean Kanal Berderau.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi model kanal (DMC, AWGN, paralel, atau fading). 2) Tentukan kendala (alfabet, daya P, lebar pita B, panjang blok n). 3) Pilih alat Buku 21 yang sesuai (kapasitas eksak, water-filling, atau aproksimasi normal).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk merancang tautan satelit 20 MHz dengan SNR = 14,91 dB, Buku 21 menentukan batas atas Shannon C = 100 Mbps dan target E_b/N₀ minimum, sedangkan Buku 20 menyediakan kode nyata LDPC + RS/CRC untuk mendekati batas tersebut. Latihan: Tentukan apakah analisis Berlekamp-Massey termasuk cakupan Buku 20 atau Buku 21.</p>
<h4>Batas Cakupan</h4>
<p>Berfungsi sebagai peta navigasi seluruh 18 bab Buku 21.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan penutup Buku 20 (Bab 18.E) dengan seluruh kerangka teoretis Buku 21.</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan efisiensi kompresi sumber H(S) (Buku 17–19) dengan kapasitas kanal C (Buku 21) tanpa melalui Teorema Pemisahan Sumber–Kanal.</p>
</details>
</details>
<details>
<summary><h2>Bab 2: Kapasitas Informasi Kanal Diskret (C = max I(X; Y))</h2></summary>
<p><strong>Catatan:</strong> Membahas definisi kapasitas informasi DMC, sifat kecekungan I(X; Y), syarat optimalitas Kuhn-Tucker, kanal simetris, dan algoritma Blahut-Arimoto.</p>
<details>
<summary><h3>A. Definisi Kapasitas Informasi dan Sifat Kecekungan I(X; Y) terhadap p(x)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan I(X; Y) cekung (concave) terhadap p(x) untuk p(y|x) tetap dan cembung (convex) terhadap p(y|x) untuk p(x) tetap.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi kapasitas informasi: C = max_{p(x) ∈ Δ} I(X; Y), dengan Δ simpleks probabilitas masukan.</li>
<li>Bukti kecekungan H(Y) terhadap p(y) dan sifat linear H(Y|X) terhadap p(x).</li>
<li>Implikasi kecekungan: setiap maksimum lokal adalah maksimum global (walau p*(x) belum tentu unik jika kolom bergantung linear).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 2 §2.7 &amp; Bab 7 §7.1; Gallager (1968) Bab 4 §4.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk matriks transisi p(y|x) tetap, I(X; Y) = H(Y) − ∑_x p(x)H(Y|X=x) adalah fungsi cekung (concave) terhadap vektor distribusi masukan p(x) pada simpleks Δ = {p(x) ≥ 0 : ∑_x p(x) = 1}.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis p(y) = ∑_x p(x)p(y|x) sebagai transformasi linear dari p(x). 2) Karena H(Y) cekung terhadap p(y) dan fungsi linear mempertahankan kecekungan, H(Y) cekung terhadap p(x). 3) Karena H(Y|X) linear terhadap p(x), selisihnya I(X; Y) cekung terhadap p(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal deterministik tanpa derau dengan |X| = 4 dan |Y| = 2 di mana x₁, x₂ → y₁ dan x₃, x₄ → y₂, nilai C = 1 bit tercapai oleh p = (0,5; 0; 0,5; 0) maupun p = (0,25; 0,25; 0,25; 0,25): nilai maksimum C tunggal (1 bit), meski himpunan p*(x) berbentuk segmen konveks. Latihan: Buktikan bahwa I(X; Y) cembung terhadap p(y|x) saat p(x) tetap menggunakan ketaksamaan log-sum.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat optimasi konveks kapasitas DMC; kasus kontinu (kendala daya) dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Menjamin bahwa syarat turunan pertama KKT (Subbab 2.B) dan Blahut-Arimoto (Subbab 2.E) konvergen ke kapasitas global.</p>
<h4>Kesalahan umum</h4>
<p>Mengira distribusi masukan optimal p*(x) selalu unik dan selalu seragam; p*(x) bisa tidak unik dan sering tak seragam pada kanal asimetris.</p>
</details>
<details>
<summary><h3>B. Syarat Perlu dan Cukup Kuhn-Tucker (KKT) untuk Distribusi Masukan Optimal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memeriksa apakah sebuah distribusi masukan p(x) memenuhi syarat KKT kapasitas kanal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi informasi timbal balik per simbol masukan: I(X = x; Y) = ∑_y p(y|x) log₂(p(y|x) / p(y)).</li>
<li>Syarat KKT (Gallager): I(X = x; Y) = C untuk semua x dengan p*(x) &gt; 0, dan I(X = x; Y) ≤ C untuk semua x dengan p*(x) = 0.</li>
<li>Interpretasi: setiap simbol aktif memberi informasi marjinal tepat sama dengan C.</li>
<li>Rujukan: Gallager (1968) Bab 4 Teorema 4.5.1; Cover &amp; Thomas (2006, Ed. 2) Bab 4 &amp; Bab 7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Distribusi p*(x) memaksimalkan I(X; Y) jika dan hanya jika terdapat konstanta C sedemikian sehingga D_KL(p(y|x) || p*(y)) = C untuk semua x dengan p*(x) &gt; 0, dan D_KL(p(y|x) || p*(y)) ≤ C untuk semua x dengan p*(x) = 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Dari kandidat p(x), hitung p(y) = ∑_x p(x)p(y|x). 2) Untuk tiap x ∈ X, hitung D_x = ∑_y p(y|x) log₂(p(y|x)/p(y)). 3) Verifikasi semua x aktif (p(x) &gt; 0) bernilai D_x sama (= C) dan x non-aktif memenuhi D_x ≤ C.</p>
<h4>Contoh &amp; latihan</h4>
<p>Uji p = (0,5; 0,5) pada Z-Channel(e = 0,5): p(Y=0) = 0,5(1) + 0,5(0,5) = 0,75 dan p(Y=1) = 0,25. Hitung D₀ = 1·log₂(1/0,75) ≈ 0,4150, sedangkan D₁ = 0,5·log₂(0,5/0,75) + 0,5·log₂(0,5/0,25) = 0,5(−0,5850 + 1) = 0,2075 ≠ D₀! Karena D₀ ≠ D₁, p = (0,5; 0,5) bukan optimal (optimalnya p*(1) = 0,4 memberi D₀ = D₁ = log₂(1,25) ≈ 0,3219). Latihan: Verifikasi syarat KKT pada BEC(ε = 0,3) dengan p = (0,5; 0,5).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada syarat KKT untuk DMC berhingga tanpa kendala biaya; kendala daya kontinu memakai pengali Lagrange pada Bab 10 &amp; 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi kriteria berhenti dan uji kebenaran untuk perhitungan analitik Bab 3 maupun algoritma Blahut-Arimoto (Subbab 2.E).</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengecek kesamaan D_x pada simbol aktif dan lupa mengecek apakah simbol yang dinolkan (p(x) = 0) memiliki D_x &gt; C.</p>
</details>
<details>
<summary><h3>C. Kanal Simetris Penuh dan Kanal Simetris Lemah (Weakly Symmetric)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menguji simetri matriks transisi P dan menghitung C secara tertutup untuk kanal simetris serta simetris lemah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kanal simetris: setiap baris P permutasi dari baris pertama dan setiap kolom P permutasi dari kolom pertama.</li>
<li>Kanal simetris lemah (weakly symmetric): setiap baris P permutasi baris pertama dan semua jumlah kolom sama (∑_x p(y|x) konstan).</li>
<li>Rumus tertutup: C = log₂|Y| − H(baris P).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.2; Gallager (1968) Bab 4 §4.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu DMC disebut simetris lemah jika setiap baris matriks P adalah permutasi dari baris lainnya dan semua jumlah kolom ∑_x p(y|x) bernilai sama. Kapasitasnya dicapai oleh masukan seragam p*(x) = 1/|X|, bernilai C = log₂|Y| − H(r), dengan r satu baris P.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah semua baris P memuat himpunan nilai peluang yang sama (permutasi). 2) Cek apakah setiap kolom memiliki jumlah yang sama (atau partisi submatriks simetris). 3) Jika ya, hitung C = log₂|Y| − H(baris P).</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan kanal 3 × 3 dengan baris P permutasi dari (1/2, 1/3, 1/6) berbentuk siklik. Semua baris permutasi sama dan tiap kolom berjumlah 1/2 + 1/3 + 1/6 = 1 (simetris!). Maka C = log₂(3) − H(1/2, 1/3, 1/6) = 1,5850 − 1,4591 = 0,1258 bit. Latihan: Periksa apakah BEC(ε) termasuk kanal simetris penuh atau quasi-symmetric (gabungan submatriks simetris).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada simetri matriks P; kanal quasi-symmetric (seperti BEC yang kolom '?' berbeda dari kolom {0,1}) dibahas pada Bab 3.B.</p>
<h4>Keterkaitan</h4>
<p>Menyederhanakan perhitungan kapasitas BSC dan banyak kanal modulasi simetris tanpa optimasi numerik.</p>
<h4>Kesalahan umum</h4>
<p>Langsung memakai rumus log₂|Y| − H(r) pada BEC(ε); pada BEC jumlah kolom tidak sama sehingga C ≠ log₂(3) − H(1−ε, ε).</p>
</details>
<details>
<summary><h3>D. Sifat Umum Kapasitas Kanal: Batas Atas, Penambahan Masukan, dan Invariansi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menentukan batas atas/bawah kapasitas DMC dan menilai dampak pemrosesan keluaran pada kapasitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas mendasar: 0 ≤ C ≤ min(log₂|X|, log₂|Y|).</li>
<li>Penambahan simbol masukan baru tidak pernah menurunkan C; menggabungkan dua keluaran tidak pernah menaikkan C.</li>
<li>Simbol masukan redundan (baris P yang merupakan kombinasi cembung baris lain atau duplikat) tidak menaikkan kapasitas.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.2; MacKay (2003, ITILA) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas setiap DMC memenuhi 0 ≤ C ≤ min(log₂|X|, log₂|Y|). Kuantisasi keluaran Y → g(Y) hanya menurunkan atau mempertahankan kapasitas: C(X → g(Y)) ≤ C(X → Y).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung batas atas instan log₂|X| dan log₂|Y|. 2) Eliminasi baris duplikat untuk menyederhanakan optimasi. 3) Cek apakah hard-decision (kuantisasi keluaran) mengorbankan kapasitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kanal dengan 4 masukan dan 3 keluaran mustahil memiliki kapasitas melebihi log₂(3) ≈ 1,5850 bit/penggunaan, berapapun besarnya |X|. Sebaliknya, pada noisy typewriter 26 huruf (|X|=26), membatasi ke 13 huruf cukup memberi 3,700 bit. Latihan: Jika dua baris pada matriks P identik, buktikan bahwa membuang salah satu baris tidak mengubah C.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat struktural DMC; implikasi kuantisasi hard vs. soft pada AWGN dibahas mendalam di Bab 12.B.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi alat analisis sebelum menghitung kapasitas eksak kanal-kanal khusus pada Bab 3.</p>
<h4>Kesalahan umum</h4>
<p>Mengira menambah jumlah simbol masukan |X| selalu meningkatkan kapasitas, padahal |Y| menjadi penyempit batas atas log₂|Y|.</p>
</details>
<details>
<summary><h3>E. Algoritma Blahut-Arimoto untuk Menghitung Kapasitas DMC Umum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menulis dan menjalankan satu iterasi pembaruan distribusi masukan Blahut-Arimoto hingga konvergen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Formulasi alternatif kapasitas sebagai maksimasi ganda: C = max_{p(x)} max_{q(x|y)} ∑_{x,y} p(x)p(y|x) log₂(q(x|y)/p(x)).</li>
<li>Langkah 1 (untuk p(x) tetap): q(x|y) = p(x)p(y|x) / ∑_{x'} p(x')p(y|x') (aturan Bayes).</li>
<li>Langkah 2 (untuk q(x|y) tetap): p_new(x) ∝ ∏_y q(x|y)^{p(y|x)} (atau p(x)·exp(D_KL)).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 10 §10.8; Arimoto (1972, IEEE Trans. Inf. Theory 18(1)) &amp; Blahut (1972, IEEE Trans. Inf. Theory 18(4)).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Algoritma Blahut-Arimoto memaksimalkan J(p, q) = ∑_{x,y} p(x)p(y|x) log₂(q(x|y)/p(x)) secara bergantian: memperbarui q(x|y) sebagai posterior Bayes dan memperbarui p(x) sebanding dengan exp(∑_y p(y|x) ln q(x|y)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Mulai dengan p⁽⁰⁾(x) seragam (&gt; 0 untuk semua x). 2) Hitung p(y) dan c(x) = exp(∑_y p(y|x) ln(p(y|x)/p(y))). 3) Perbarui p⁽ᵗ⁺¹⁾(x) = p⁽ᵗ⁾(x)·c(x) / ∑_{x'} p⁽ᵗ⁾(x')·c(x'). 4) Cek batas bawah ∑ p(x) log₂ c(x) dan batas atas max_x log₂ c(x) hingga selisih &lt; ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Z-Channel(e = 0,5), mulai dari p⁽⁰⁾ = (0,5; 0,5): D₀ = 0,4150 bit, D₁ = 0,2075 bit; batas bawah I = 0,3113 bit, batas atas max D_x = 0,4150 bit. Setelah satu pembaruan p⁽¹⁾(x) ∝ p⁽⁰⁾(x)·2^{D_x}, diperoleh p⁽¹⁾(0) ≈ 0,536, p⁽¹⁾(1) ≈ 0,464 dan dalam beberapa iterasi konvergen ke p*(1) = 0,4000, C = log₂(1,25) ≈ 0,32193 bit. Latihan: Jalankan 1 iterasi Blahut-Arimoto untuk kanal asimetris p(0|0)=0,8, p(1|1)=0,9 mulai dari p⁽⁰⁾=(0,5; 0,5).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada algoritma Blahut-Arimoto tanpa kendala biaya; varian dengan kendala biaya masukan rata-rata (constrained capacity) diulas singkat.</p>
<h4>Keterkaitan</h4>
<p>Menyelesaikan secara numerik kanal asimetris yang tidak tertutup oleh rumus simetri Subbab 2.C.</p>
<h4>Kesalahan umum</h4>
<p>Menginisialisasi salah satu komponen p⁽⁰⁾(x) = 0; karena pembaruan bersifat perkalian, komponen nol tidak akan pernah bangkit meski dibutuhkan pada solusi optimal.</p>
</details>
</details>
<details>
<summary><h2>Bab 3: Kapasitas Kanal Diskret Klasik: BSC, BEC, Z-Channel, dan Kanal Kaskade</h2></summary>
<p><strong>Catatan:</strong> Menurunkan kapasitas eksak untuk kanal-kanal acuan BSC, BEC, Z-Channel, serta menganalisis kaskade kanal dan kanal produk.</p>
<details>
<summary><h3>A. Penurunan Eksak Kapasitas Binary Symmetric Channel (BSC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan C_BSC(p) = 1 − H₂(p) dan menginterpretasikan kasus p &gt; 0,5 (pembalikan bit).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Matriks transisi BSC(p) simetris berukuran 2 × 2 dengan baris (1 − p, p) dan (p, 1 − p).</li>
<li>Bukti optimasi: I(X; Y) = H(Y) − H₂(p) ≤ 1 − H₂(p), kesamaan dicapai saat p(X=0) = p(X=1) = 0,5.</li>
<li>Simetri kurva kapasitas terhadap p = 0,5 (BSC(0,9) setara BSC(0,1) dengan membalik keluaran).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.1.4; MacKay (2003, ITILA) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Binary Symmetric Channel berpeluang crossover p ∈ [0, 1], entropi bersyaratnya selalu H(Y|X) = H₂(p) terlepas dari p(x). Maka C_BSC(p) = max_{p(x)} (H(Y) − H₂(p)) = 1 − H₂(p) bit per penggunaan kanal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung H₂(p) = −p log₂ p − (1−p) log₂(1−p). 2) Kurangkan C = 1 − H₂(p). 3) Jika p &gt; 0,5, penerima cukup membalik semua bit (ekuivalen dengan p' = 1 − p &lt; 0,5).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(p = 0,11), H₂(0,11) = −0,11 log₂(0,11) − 0,89 log₂(0,89) ≈ 0,49992 bit, sehingga C ≈ 0,50008 bit/penggunaan (hampir tepat 1/2 bit!). Pada p = 0,5 (lempar koin murni), H₂(0,5) = 1 sehingga C = 0. Latihan: Hitung C_BSC untuk p = 0,01 dan p = 0,99.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada BSC tanpa memori dan tanpa umpan balik; eksponen galat BSC dibahas pada Bab 7.E.</p>
<h4>Keterkaitan</h4>
<p>Menjadi tolok ukur utama untuk perbandingan hard-decision vs. soft-decision pada Bab 12.B.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kanal BSC dengan p = 0,9 berkapasitas lebih buruk daripada p = 0,5; BSC(0,9) memiliki C = 0,531 bit karena inversi sistematis di penerima memulihkan p' = 0,1.</p>
</details>
<details>
<summary><h3>B. Penurunan Eksak Kapasitas Binary Erasure Channel (BEC)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan C_BEC(ε) = 1 − ε secara aljabar menggunakan I(X; Y) = H(X) − H(X|Y).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi BEC(ε): p(0|0) = p(1|1) = 1 − ε dan p(?|0) = p(?|1) = ε.</li>
<li>Bukti: bila E = 1{Y = ?}, maka H(X|Y) = (1−ε)·0 + ε·H(X), sehingga I(X; Y) = (1 − ε)H(X) ≤ 1 − ε.</li>
<li>Perbandingan langsung: pada ε = 0,5, C_BEC = 0,5 bit sedangkan C_BSC(0,5) = 0 bit.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.1.5; MacKay (2003, ITILA) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada BEC(ε), jika Y ≠ ? maka X diketahui pasti (H(X|Y≠?) = 0), sedangkan jika Y = ? tidak ada informasi tentang X (H(X|Y=?) = H(X)). Jadi I(X; Y) = H(X) − ε·H(X) = (1 − ε)H(X), mencapai maksimum C_BEC(ε) = 1 − ε saat p(X=0) = 0,5.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung peluang non-erasure 1 − ε. 2) Tetapkan C = 1 − ε bit per penggunaan kanal. 3) Untuk mengirim k bit data dengan aman, panjang blok asimtotik minimum mendekati k/(1 − ε).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal BEC(ε = 0,2), kapasitasnya C = 0,8 bit/penggunaan. Bandingkan dengan BSC(0,2) yang hanya memiliki C = 1 − H₂(0,2) ≈ 1 − 0,7219 = 0,2781 bit/penggunaan! Hal ini selaras dengan fakta kode erasure (Buku 20 Bab 13) berkapasitas 2× lipat kode galat acak. Latihan: Tentukan nilai p sehingga C_BSC(p) = C_BEC(0,5).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kapasitas informasi BEC; konstruksi kode Polar pada BEC dibahas pada Bab 14.C.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas koreksi penghapusan pada Buku 20 Bab 13 dengan kapasitas kanal BEC.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus H(Y) − H(Y|X) secara terburu-buru lalu salah menghitung H(Y) karena lupa bahwa simbol '?' menerima peluang ε dari kedua masukan.</p>
</details>
<details>
<summary><h3>C. Kapasitas Kanal Asimetris (Z-Channel) melalui Optimasi Turunan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan kapasitas Z-Channel(e) dan menghitung distribusi masukan optimal p*(1).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Matriks Z-Channel(e): p(0|0) = 1, p(0|1) = e, p(1|1) = 1 − e.</li>
<li>Rumus fungsi objektif I(X; Y) = H₂(p₁(1 − e)) − p₁·H₂(e) terhadap p₁ = p(X=1).</li>
<li>Penyelesaian turunan dI/dp₁ = 0 menghasilkan p₁* &lt; 0,5 (simbol '0' yang bebas derau lebih sering dikirim).</li>
<li>Rujukan: MacKay (2003, ITILA) Bab 9 (Soal 9.10); Cover &amp; Thomas (2006, Ed. 2) Bab 7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk Z-Channel dengan p(0|1) = e dan p₁ = p(X=1), berlaku p(Y=1) = p₁(1 − e) dan I(X; Y) = H₂(p₁(1 − e)) − p₁ H₂(e). Memaksimalkan terhadap p₁ memberi p₁* = 1 / ((1 − e)(1 + 2^{H₂(e)/(1−e)})) dan C = log₂(1 + 2^{−H₂(e)/(1−e)}).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis I(p₁) = H₂(p₁(1−e)) − p₁H₂(e). 2) Turunkan dI/dp₁ = (1−e) log₂((1 − p₁(1−e))/(p₁(1−e))) − H₂(e) = 0. 3) Selesaikan p₁* dan substitusikan ke I(p₁*).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk Z-Channel dengan e = 0,5: H₂(0,5) = 1, sehingga 2^{H₂(e)/(1−e)} = 2^{1/0,5} = 4. Diperoleh p₁* = 1 / (0,5 × (1 + 4)) = 1 / 2,5 = 0,4000, dan kapasitasnya C = log₂(1 + 0,25) = log₂(1,25) ≈ 0,32193 bit (lebih tinggi daripada p₁ = 0,5 yang hanya memberi I(X; Y) = H₂(0,25) − 0,5 = 0,31128 bit!). Latihan: Gunakan notasi ε untuk peluang transisi salah pada Z-Channel, lalu hitung limit p₁* saat ε → 1 dan tunjukkan bahwa p₁* → 1/e_Euler ≈ 0,3679 (dengan e_Euler ≈ 2,71828).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada Z-Channel sebagai prototipe kanal asimetris (seperti komunikasi optik OOK atau memori Flash); kanal asimetris umum memakai Blahut-Arimoto (Bab 2.E).</p>
<h4>Keterkaitan</h4>
<p>Memberikan contoh analitik eksplisit mengapa masukan seragam bisa sub-optimal.</p>
<h4>Kesalahan umum</h4>
<p>Mengira p₁* = 0,5 optimal untuk semua kanal biner; pada Z-Channel, mengirim '0' lebih sering mengurangi peluang tumbukan di keluaran '0'.</p>
</details>
<details>
<summary><h3>D. Kanal Kaskade (Seri) dan Ketaksamaan Pengolahan Data (Data Processing Inequality)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kapasitas kaskade dua DMC dan membuktikan C_kaskade ≤ min(C₁, C₂).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rantai Markov X → Y → Z dengan matriks transisi gabungan P_tot = P₁ · P₂.</li>
<li>Ketaksamaan Pengolahan Data: I(X; Z) ≤ I(X; Y) dan I(X; Z) ≤ I(Y; Z).</li>
<li>Implikasi praktis: pemrosesan ulang di penerima (tanpa dekoding-ulang/regenerasi) selalu menurunkan atau mempertahankan kapasitas.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 2 §2.8 &amp; Bab 7; Gallager (1968) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Jika X → Y → Z membentuk rantai Markov dengan matriks transisi P₁ dan P₂, matriks transisi kaskadenya adalah P_tot = P₁·P₂. Berdasarkan Ketaksamaan Pengolahan Data, kapasitas kaskade memenuhi C_kaskade ≤ min(C₁, C₂).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kalikan matriks P_tot = P₁ · P₂. 2) Hitung kapasitas P_tot secara langsung. 3) Bandingkan dengan C₁ dan C₂ (jika relai melakukan decode-and-forward, laju efektif dibatasi min(C₁, C₂); jika amplify/pass-through tanpa dekoding, dibatasi C_kaskade).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua BSC(0,1) dirangkai seri tanpa dekoder di tengah: P_tot adalah BSC dengan p_eff = 0,1(0,9) + 0,9(0,1) = 0,18. Kapasitas tanpa regenerasi turun menjadi C_kaskade = 1 − H₂(0,18) ≈ 0,31992 bit, jauh di bawah C₁ = C₂ = 0,53100 bit! Sebaliknya, jika node tengah melakukan decode-and-forward (Bab 17.C), laju hingga 0,531 bit dapat dipertahankan. Latihan: Hitung kapasitas kaskade BSC(0,1) diikuti BEC(0,2).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kaskade seri DMC tunggal; arsitektur relai kooperatif dibahas pada Bab 17.C.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar pemahaman mengapa pengulangan sinyal analog menumpuk derau dibanding regenerasi digital.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kapasitas dua kanal seri adalah C₁ × C₂ atau rata-ratanya; kapasitas kaskade tidak pernah melebihi min(C₁, C₂) dan untuk BSC(0,1)+BSC(0,1) menjadi 0,3199 bit.</p>
</details>
<details>
<summary><h3>E. Kanal Gabungan Paralel (Product DMC) dan Aditivitas Kapasitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa kapasitas dua DMC paralel independen sama dengan C₁ + C₂.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi Product DMC: (X₁ × X₂, p₁(y₁|x₁)p₂(y₂|x₂), Y₁ × Y₂).</li>
<li>Bukti I(X₁, X₂; Y₁, Y₂) ≤ I(X₁; Y₁) + I(X₂; Y₂) dengan kesamaan saat X₁ dan X₂ independen.</li>
<li>Kesimpulan aditivitas: C_prod = C₁ + C₂ (tidak ada keuntungan menyilangkan masukan antar-DMC independen tanpa kendala bersama).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 (Soal 7.12); Gallager (1968) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk dua DMC independen yang digunakan paralel dengan p(y₁,y₂ | x₁,x₂) = p₁(y₁|x₁)p₂(y₂|x₂), berlaku I(X₁,X₂; Y₁,Y₂) ≤ I(X₁; Y₁) + I(X₂; Y₂). Karena batas atas dicapai oleh p(x₁,x₂) = p₁*(x₁)·p₂*(x₂), maka C_prod = C₁ + C₂.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Uraikan H(Y₁,Y₂|X₁,X₂) = H(Y₁|X₁) + H(Y₂|X₂) karena kanal independen. 2) Terapkan subaditivitas entropi H(Y₁,Y₂) ≤ H(Y₁) + H(Y₂). 3) Pilih masukan independen optimal p₁*·p₂* untuk mencapai C₁ + C₂.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mengoperasikan satu BSC(0,11) (C₁ ≈ 0,5001 bit) dan satu BEC(0,2) (C₂ = 0,8000 bit) secara paralel memberi kapasitas total tepat 0,5001 + 0,8000 = 1,3001 bit per penggunaan bersama. Latihan: Mengapa sifat aditif murni C₁ + C₂ berubah menjadi optimasi water-filling saat kedua kanal paralel berbagi anggaran daya total P₁ + P₂ ≤ P?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada DMC paralel tanpa kendala daya bersama; kanal Gaussian paralel dengan kendala daya bersama dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan dasar aljabar sebelum memperluas ke kanal Gaussian paralel (Bab 13) dan MIMO (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Mengira korelasi antara masukan X₁ dan X₂ dapat menaikkan kapasitas dua DMC independen; korelasi justru menurunkan atau mempertahankan H(Y₁,Y₂) ≤ H(Y₁) + H(Y₂).</p>
</details>
</details>
<details>
<summary><h2>Bab 4: Tipikalitas Gabungan (Joint AEP) dan Struktur Kode Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun perangkat matematis inti bagi pembuktian teorema pengkodean kanal: himpunan tipikal gabungan A_ε^(n) beserta pengkodean blok (M, n) dan metrik galat rata-rata versus galat maksimum.</p>
<details>
<summary><h3>A. Sifat Ekuipartisi Asimtotik Gabungan (Joint AEP)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan himpunan tipikal gabungan A_ε^(n) serta membuktikan tiga sifat utamanya (probabilitas mendekati 1, ukuran ~ 2^(n·H(X,Y)), dan peluang pasangan independen menjadi tipikal gabungan ~ 2^(−n·I(X;Y))).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi himpunan tipikal gabungan A_ε^(n) dengan tiga syarat entropi sampel: Xⁿ ∈ A_ε^(n)(X), Yⁿ ∈ A_ε^(n)(Y), dan |(−1/n)·log₂ p(xⁿ, yⁿ) − H(X, Y)| ≤ ε.</li>
<li>Batas kardinalitas |A_ε^(n)| ≤ 2^(n(H(X,Y)+ε)) dan batas bawah (1 − ε)·2^(n(H(X,Y)−ε)).</li>
<li>Peluang pasangan acak independen (X̃ⁿ, Ỹⁿ) ~ p(xⁿ)p(yⁿ) jatuh ke dalam A_ε^(n) sebesar ≈ 2^(−n(I(X;Y) ± 3ε)).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.6; Gallager (1968) Bab 5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pasangan peubah acak i.i.d. (X_i, Y_i) ~ p(x, y), himpunan tipikal gabungan A_ε^(n) memuat semua pasangan (xⁿ, yⁿ) yang masing-masing tipikal secara marjinal dan entropi empiris gabungannya berada dalam pita ε di sekitar H(X, Y). Jika X̃ⁿ dan Ỹⁿ diambil secara independen menurut marjinalnya, probabilitas P((X̃ⁿ, Ỹⁿ) ∈ A_ε^(n)) ≤ 2^(−n(I(X;Y)−3ε)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung H(X), H(Y), H(X, Y), dan I(X; Y) = H(X) + H(Y) − H(X, Y). 2) Taksir jumlah pasangan tipikal gabungan ~ 2^(n·H(X,Y)). 3) Kalikan dengan peluang pasangan independen 2^(−n(H(X)+H(Y))) untuk memperoleh probabilitas tumbukan palsu ~ 2^(−n·I(X;Y)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan BSC(0,11) dengan X ~ Bernoulli(0,5), maka H(X) = 1 bit, H(Y|X) = H₂(0,11) ≈ 0,49992 bit, H(X,Y) ≈ 1,49992 bit, H(Y) = 1 bit, dan I(X;Y) ≈ 0,50008 bit. Untuk blok n = 1000, peluang dua deret independen (X̃ⁿ, Ỹⁿ) tampak tipikal gabungan adalah ~ 2^(−1000 × 0,50008) ≈ 10^(−150,5). Latihan: Buktikan batas atas P((X̃ⁿ, Ỹⁿ) ∈ A_ε^(n)) ≤ 2^(−n(I(X;Y)−3ε)) dari jumlah himpunan tipikal gabungan.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada AEP lemah berbasis entropi; tipikalitas kuat (Letter-Typicality) dibahas pada Subbab 4.B.</p>
<h4>Keterkaitan</h4>
<p>Menjadi mesin hitung utama bagi pembuktian acak Shannon di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Mengira peluang pasangan independen jatuh ke A_ε^(n) berskala 2^(−n·H(X,Y)); yang benar skalanya 2^(−n·I(X;Y)) karena marjinal masing-masing menyumbang faktor 2^(−n·H(X)) dan 2^(−n·H(Y)).</p>
</details>
<details>
<summary><h3>B. Tipikalitas Kuat (Strong Typicality) dan Tipikalitas Bersyarat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan himpunan tipikal lemah dan tipikal kuat serta menerapkan Lemma Pengepakan (Packing Lemma) pada tipe empiris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi tipe empiris P_{xⁿ}(a) = N(a|xⁿ)/n dan kelas tipe T(P).</li>
<li>Himpunan tipikal kuat T_ε^(n)(X): |P_{xⁿ}(a) − p(a)| ≤ ε·p(a) (atau |N(a|xⁿ)/n − p(a)| ≤ δ) untuk setiap a ∈ X.</li>
<li>Tipikalitas bersyarat T_ε^(n)(Y|xⁿ): himpunan deret yⁿ yang memiliki frekuensi pasangan (a, b) dekat dengan P_{xⁿ}(a)·p(b|a).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 11 §11.1–11.2; Csiszár &amp; Körner (2011, Information Theory: Coding Theorems for Discrete Memoryless Systems, Ed. 2, ISBN 978-0521196819) Bab 2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu deret xⁿ dikatakan ε-tipikal kuat terhadap p(x) jika setiap simbol a ∈ X muncul dengan proporsi N(a|xⁿ)/n mendekati p(a), serta N(a|xⁿ) = 0 bila p(a) = 0. Jumlah kelas tipe pada alfabet berukuran |X| dibatasi oleh polinomial (n + 1)^|X|, bukan eksponensial.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jumlah kelas tipe ≤ (n + 1)^|X|. 2) Taksir ukuran satu kelas tipe: (n + 1)^(−|X|)·2^(n·H(P)) ≤ |T(P)| ≤ 2^(n·H(P)). 3) Gunakan Markov Lemma dan Packing Lemma untuk himpunan bersyarat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 100 dan alfabet biner (|X| = 2), terdapat paling banyak 101 tipe empiris berbeda (dibanding 2¹⁰⁰ ≈ 1,27×10³⁰ deret). Pada tipe P(1) = 0,3, jumlah deret tepatnya adalah C(100, 30) ≈ 2,94×10²⁵, sedangkan taksiran 2^(100·H₂(0,3)) ≈ 2^(88,13) ≈ 3,48×10²⁶ memenuhi batas atas tersebut. Latihan: Jelaskan mengapa setiap deret yang tipikal kuat pasti tipikal lemah, namun kebalikannya tidak selalu berlaku.</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada alfabet diskrit berhingga; tidak berlaku langsung untuk peubah kontinu.</p>
<h4>Keterkaitan</h4>
<p>Memperkuat Subbab 4.A dan mempersiapkan metode tipe untuk Bab 7 serta Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tipikalitas kuat hanya syarat teknis tambahan; pada kanal multi-terminal (Bab 17), tipikalitas kuat wajib dipakai agar Markov Lemma berlaku.</p>
</details>
<details>
<summary><h3>C. Definisi Formal Kode Blok (M, n), Laju R, dan Peta Dekoding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan definisi lengkap kode blok (M, n), laju kode R = (log₂ M)/n, serta daerah keputusan dekoder D_m di ruang keluaran Yⁿ.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Himpunan pesan W ∈ {1, 2, ..., M} dengan distribusi seragam.</li>
<li>Fungsi enkoder f: {1, ..., M} → Xⁿ yang membentuk buku kode C = {xⁿ(1), ..., xⁿ(M)}.</li>
<li>Fungsi dekoder g: Yⁿ → {1, ..., M} (atau {0, 1, ..., M} jika mengizinkan penghapusan/erasure) yang mempartisi Yⁿ menjadi daerah keputusan D_m = g⁻¹(m).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.5; Lin &amp; Costello (2004, Ed. 2) Bab 1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kode blok (M, n) untuk kanal (X, p(y|x), Y) terdiri atas himpunan indeks pesan {1, ..., M}, fungsi enkoder f: {1, ..., M} → Xⁿ, dan fungsi dekoder g: Yⁿ → {1, ..., M}. Laju informasi kode dalam bit per penggunaan kanal adalah R = (log₂ M)/n. Jika pesan dibentuk dari k bit biner, maka M = 2^k dan R = k/n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan panjang blok n dan jumlah pesan M = 2^(nR). 2) Bangun buku kode C berukuran M × n. 3) Definisikan aturan dekoding g(yⁿ) = m jika yⁿ ∈ D_m (misal aturan jarak Hamming minimum atau tipikalitas gabungan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode pengulangan (repetition code) panjang n = 3 untuk 1 bit informasi memiliki M = 2 kata kode {000, 111} dan laju R = (log₂ 2)/3 = 1/3 bit/penggunaan. Daerah keputusan dekoder mayoritas adalah D₁ = {000, 001, 010, 100} dan D₂ = {111, 110, 101, 011}. Pada BSC(0,1), probabilitas galat blok adalah 3(0,1)²(0,9) + (0,1)³ = 0,028. Latihan: Hitung laju R dalam bit/penggunaan jika M = 10⁶ pesan dikodekan dalam n = 40 penggunaan kanal.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada kode blok berpanjang tetap n; kode konvolusional berstruktur pohon/trellis dibahas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kerangka informasi (Bab 3) dengan konstruksi acak Shannon (Bab 5).</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan laju kode biner R = k/n dengan laju pada alfabet non-biner; untuk alfabet masukan berukuran |X| &gt; 2, R = (log₂ M)/n dapat melampaui 1 bit/penggunaan hingga log₂ |X|.</p>
</details>
<details>
<summary><h3>D. Galat Rata-Rata (P_e^(n)) vs Galat Maksimum (λ_max^(n)) dan Teknik Expurgation</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan λ_m, P_e^(n), dan λ_max^(n), serta membuktikan teknik pembuangan setengah buku kode (expurgation) untuk mengubah galat rata-rata menjadi galat maksimum.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Peluang galat bersyarat untuk pesan ke-m: λ_m = P(g(Yⁿ) ≠ m | Xⁿ = xⁿ(m)).</li>
<li>Galat rata-rata P_e^(n) = (1/M)·Σ_{m=1}^M λ_m dan galat maksimum λ_max^(n) = max_{1≤m≤M} λ_m.</li>
<li>Argumen Markov/Expurgation: membuang setengah kata kode terburuk memaksa setiap kata kode tersisa memiliki λ_m ≤ 2·P_e^(n) dengan penalti laju hanya (1/n) bit.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.5 &amp; §7.7; Gallager (1968) Bab 5 §5.7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Suatu laju R dikatakan tercapai (achievable) jika terdapat barisan kode (⌈2^(nR)⌉, n) sedemikian hingga λ_max^(n) → 0 saat n → ∞. Karena λ_max^(n) ≥ P_e^(n), syarat galat maksimum lebih ketat daripada galat rata-rata; namun jika P_e^(n) ≤ ε, sekurang-kurangnya separuh kata kode memenuhi λ_m ≤ 2ε.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Urutkan M kata kode berdasarkan λ_m dari terkecil ke terbesar. 2) Buang M/2 kata kode dengan λ_m terbesar. 3) Verifikasi λ_max baru ≤ 2·P_e^(n) (sebab jika ada yang &gt; 2·P_e^(n) di paruh bawah, rata-rata total pasti melebihi P_e^(n)). 4) Hitung laju baru R' = (log₂(M/2))/n = R − 1/n → R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Andaikan sebuah kode (2¹⁰⁰⁰, 2000) ber-laju R = 0,5 memiliki P_e^(2000) = 10⁻⁶. Dengan membuang 2⁹⁹⁹ kata kode terburuk, kode baru berjumlah M' = 2⁹⁹⁹ dijamin memiliki λ_max ≤ 2×10⁻⁶ untuk setiap pesan tanpa kecuali, dan lajunya hanya turun dari 0,5000 menjadi 999/2000 = 0,4995 bit/penggunaan. Latihan: Buktikan dengan ketaksamaan Markov bahwa paling banyak M/2 pesan dapat memiliki λ_m ≥ 2·P_e^(n).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk kanal tanpa memori tanpa kendala daya per kata kode yang ketat; pada kanal Gaussian dengan kendala daya rata-rata, expurgation juga harus menjaga kendala energi.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan penting dalam pembuktian Teorema Pencapaian Shannon di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap membuang setengah buku kode menurunkan kapasitas menjadi C/2; membagi M dengan 2 hanya mengurangi log₂ M sebesar 1 bit, yang dibagi n menjadi 1/n → 0.</p>
</details>
<details>
<summary><h3>E. Dekoder Kemungkinan Maksimum (ML), MAP, dan Jarak Minimum</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan dekoder MAP dan ML serta membuktikan ekuivalensi ML dengan jarak Hamming minimum pada BSC dan jarak Euclidean minimum pada AWGN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan MAP (Maximum A Posteriori): ĝ(yⁿ) = argmax_m P(W = m | Yⁿ = yⁿ) yang meminimalkan P_e^(n).</li>
<li>Reduksi ke ML (Maximum Likelihood) ketika pesan seragam: ĝ_ML(yⁿ) = argmax_m p(yⁿ | xⁿ(m)).</li>
<li>Reduksi ML pada BSC(p &lt; 0,5) menjadi jarak Hamming minimum d_H(xⁿ(m), yⁿ) dan pada AWGN menjadi jarak Euclidean kuadrat minimum ||yⁿ − xⁿ(m)||².</li>
<li>Rujukan: Gallager (1968) Bab 5 §5.1–5.2; MacKay (2003, Information Theory, Inference, and Learning Algorithms) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pesan seragam P(W = m) = 1/M, peluang galat rata-rata P_e^(n) diminimalkan secara eksak oleh dekoder ML: g_ML(yⁿ) = argmax_{m} p(yⁿ | xⁿ(m)). Pada BSC dengan p &lt; 0,5, log p(yⁿ|xⁿ) = d_H·log(p/(1−p)) + n·log(1−p), di mana koefisien log(p/(1−p)) bernilai negatif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis p(yⁿ | xⁿ(m)) = Π_{i=1}^n p(y_i | x_i(m)). 2) Ambil logaritma menjadi metrik aditif Σ_i log p(y_i | x_i(m)) (log-likelihood). 3) Pilih indeks m dengan metrik terbesar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,1), kata kode xⁿ(1) = 00000 dan xⁿ(2) = 11100 menerima yⁿ = 10000. Jarak Hamming d_H(xⁿ(1), yⁿ) = 1 memberi p(yⁿ|xⁿ(1)) = 0,1¹·0,9⁴ = 0,06561, sedangkan d_H(xⁿ(2), yⁿ) = 2 memberi p(yⁿ|xⁿ(2)) = 0,1²·0,9³ = 0,00729. Dekoder ML memilih pesan 1. Latihan: Tunjukkan apa yang terjadi pada aturan jarak Hamming jika p &gt; 0,5.</p>
<h4>Batas Cakupan</h4>
<p>Membahas dekoding optimal secara statistik; kompleksitas komputasi dekoder praktis (seperti BP pada LDPC atau SCL pada kode Polar) dibahas di Bab 14 dan Buku 22.</p>
<h4>Keterkaitan</h4>
<p>Memberi tolok ukur optimalitas yang menjadi pembanding bagi dekoder tipikalitas di Bab 5.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan aturan jarak Hamming minimum mentah-mentah pada kanal asimetris (seperti Z-channel) atau BSC dengan p &gt; 0,5; dekoder ML wajib mengikuti metrik log-likelihood kanal.</p>
</details>
</details>
<details>
<summary><h2>Bab 5: Teorema Pengkodean Kanal Shannon: Pembuktian Pencapaian (Achievability)</h2></summary>
<p><strong>Catatan:</strong> Bab inti yang membuktikan bagian langsung (achievability) Teorema Pengkodean Kanal Shannon: untuk setiap laju R &lt; C, terdapat barisan kode blok dengan galat mendekati nol. Bab ini sengaja memuat 6 subbab guna mengurai setiap langkah pembuktian acak secara tuntas.</p>
<details>
<summary><h3>A. Pernyataan Teorema Pengkodean Kanal (Direct Part) dan Strategi Buku Kode Acak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyatakan Teorema Pengkodean Kanal bagian langsung secara formal serta menjelaskan mekanisme generasi buku kode acak i.i.d. menurut p*(x).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan teorema: untuk setiap DMC dengan kapasitas C = max_{p(x)} I(X;Y) dan setiap R &lt; C, terdapat barisan kode (⌈2^(nR)⌉, n) sehingga λ_max^(n) → 0.</li>
<li>Konstruksi ansambel buku kode acak: bangkitkan M = ⌈2^(nR)⌉ kata kode secara independen, tiap simbol i.i.d. ~ p*(x) sehingga P(C) = Π_{m=1}^M Π_{i=1}^n p*(x_i(m)).</li>
<li>Prinsip probabilistik: jika E_C[P_e^(n)(C)] ≤ ε, maka pasti ada paling sedikit satu buku kode deterministik C* dengan P_e^(n)(C*) ≤ ε.</li>
<li>Rujukan: Shannon (1948, A Mathematical Theory of Communication, Bell Syst. Tech. J. 27:379–423) Teorema 11; Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alih-alih merancang buku kode terstruktur secara langsung, Shannon mendefinisikan distribusi atas ruang semua buku kode berukuran M × n di mana setiap entri x_i(m) dipilih bebas menurut distribusi optimal p*(x). Nilai harap galat E_C[P_e^(n)(C)] dihitung atas seluruh ansambel buku kode dan derau kanal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan distribusi masukan p*(x) yang memaksimalkan I(X;Y). 2) Bangkitkan buku kode C acak berukuran M = 2^(nR) kata kode. 3) Gunakan simetri pesan sehingga E_C[P_e^(n)] = E_C[λ₁] (cukup menganalisis saat pesan m = 1 dikirim).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) dengan C ≈ 0,50008 bit dan R = 0,4 bit, untuk n = 1000 terdapat M = 2⁴⁰⁰ ≈ 2,58×10¹²⁰ kata kode di dalam ruang 2¹⁰⁰⁰ deret biner. Mustahil menguji semua buku kode secara eksplisit, tetapi rata-rata galat atas seluruh ansambel p*(x) = Bernoulli(0,5) mudah dibatasi di bawah ε. Latihan: Mengapa simetri pembangkitan buku kode membuat P(galat | W = m) identik untuk seluruh m ∈ {1, ..., M}?</p>
<h4>Batas Cakupan</h4>
<p>Membahas eksistensi kode acak tanpa kendala kompleksitas enkoding/dekoding; konstruksi eksplisit berbiaya rendah dibahas di Bab 14–15.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan definisi kode blok dari Bab 4 dan menjadi pembuka argumen galat di Subbab 5.B–5.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira buku kode acak menghasilkan kode yang diacak ulang tiap pengiriman pesan; buku kode dipilih sekali secara acak lalu dibekukan sebagai kode deterministik untuk dipakai bersama oleh pengirim dan penerima.</p>
</details>
<details>
<summary><h3>B. Dekoder Tipikalitas Gabungan (Jointly Typical Decoding)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan aturan dekoder tipikalitas gabungan serta mendefinisikan himpunan peristiwa galat E_m = {(Xⁿ(m), Yⁿ) ∈ A_ε^(n)}.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan dekoder tipikalitas gabungan: pilih m̂ = m jika dan hanya jika (Xⁿ(m), Yⁿ) ∈ A_ε^(n) dan tidak ada m' ≠ m yang memenuhi (Xⁿ(m'), Yⁿ) ∈ A_ε^(n).</li>
<li>Perbandingan antara dekoder tipikalitas gabungan (suboptimal namun analitis) dan dekoder ML (optimal namun sulit dihitung langsung dengan AEP).</li>
<li>Definisi peristiwa E_m = {(Xⁿ(m), Yⁿ) ∈ A_ε^(n)} saat pesan 1 dikirim.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.7; El Gamal &amp; Kim (2011, Network Information Theory, ISBN 978-1107008731) Bab 3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setelah menerima Yⁿ, dekoder memeriksa seluruh M pasangan (Xⁿ(m), Yⁿ) terhadap himpunan tipikal gabungan A_ε^(n). Dekoder mendeklarasikan pesan m̂ jika m̂ adalah satu-satunya indeks yang tipikal gabungan dengan Yⁿ; jika nol atau lebih dari satu indeks yang lolos, dekoder menyatakan galat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek keanggotaan (Xⁿ(m), Yⁿ) ∈ A_ε^(n) untuk m = 1, ..., M. 2) Jika tepat satu m lolos, keluarkan m. 3) Jika 0 atau ≥ 2 indeks lolos, nyatakan peristiwa galat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BEC(0,2) dengan X ~ Bernoulli(0,5) dan n = 500, deret Yⁿ rata-rata memiliki 100 tanda hapus '?' dan 400 bit identik dengan Xⁿ(1). Kata kode benar Xⁿ(1) cocok di seluruh 400 posisi tak terhapus sehingga masuk ke A_ε^(500), sedangkan kata kode salah Xⁿ(m') rata-rata hanya cocok di 200 posisi dan ditolak dari A_ε^(500). Latihan: Mengapa dekoder yang mendeklarasikan galat saat ada ≥ 2 kandidat (tanpa menebak acak) hanya menghasilkan batas atas yang aman bagi dekoder ML?</p>
<h4>Batas Cakupan</h4>
<p>Terbatas sebagai alat bukti analitis; dekoder praktis memakai log-likelihood (ML/MAP) atau iterasi graf.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Joint AEP (Bab 4.A) dengan dekomposisi union bound di Subbab 5.C.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka dekoder tipikalitas gabungan selalu lebih baik dari ML; kenyataannya P_e(ML) ≤ P_e(Tipikalitas), sehingga jika tipikalitas berhasil mencapai galat → 0, ML pasti juga berhasil.</p>
</details>
<details>
<summary><h3>C. Analisis Galat Tipe I (E₁ᶜ) dan Galat Tipe II (Union Bound atas m ≥ 2)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa P(E₁ᶜ) → 0 dan Σ_{m=2}^M P(E_m) → 0 ketika R &lt; I(X;Y) − 3ε melalui Union Bound.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dekomposisi peristiwa galat saat W = 1 dikirim: Error ⊆ E₁ᶜ ∪ (∪_{m=2}^M E_m).</li>
<li>Galat Tipe I: P(E₁ᶜ) = P((Xⁿ(1), Yⁿ) ∉ A_ε^(n)) ≤ ε untuk n cukup besar berdasarkan Joint AEP.</li>
<li>Galat Tipe II dengan Union Bound: Σ_{m=2}^M P(E_m) ≤ (M − 1)·2^(−n(I(X;Y)−3ε)) ≤ 2^(nR)·2^(−n(I(X;Y)−3ε)) = 2^(−n(I(X;Y)−R−3ε)).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.7; MacKay (2003) Bab 10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena kata kode Xⁿ(m) untuk m ≥ 2 dibangkitkan secara independen dari Xⁿ(1) dan derau kanal, maka Xⁿ(m) independen terhadap Yⁿ. Akibatnya, probabilitas P(E_m) dibatasi oleh 2^(−n(I(X;Y)−3ε)) dari sifat ketiga Joint AEP. Penjumlahan atas M − 1 pesan pengganggu menghasilkan suku eksponensial 2^(−n(I(X;Y) − R − 3ε)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terapkan Union Bound: P(Error | W=1) ≤ P(E₁ᶜ) + Σ_{m=2}^M P(E_m). 2) Batasi suku pertama ≤ ε. 3) Pilih ε &lt; (I(X;Y) − R)/3 dan n cukup besar sehingga suku kedua ≤ ε. 4) Total P_e^(n) ≤ 2ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) dengan I(X;Y) = 0,50008 bit, misalkan R = 0,40 bit dan ε = 0,01. Eksponen pengurangan galat tipe II adalah I(X;Y) − R − 3ε = 0,07008. Untuk n = 500, batas atas Union Bound suku kedua adalah 2^(−500 × 0,07008) = 2^(−35,04) ≈ 2,84×10⁻¹¹. Latihan: Tunjukkan langkah penyederhanaan (M − 1) ≤ 2^(nR) ketika M = ⌈2^(nR)⌉.</p>
<h4>Batas Cakupan</h4>
<p>Union bound hanya menuntut independensi berpasangan (pairwise independence) antara Xⁿ(1) dan masing-masing Xⁿ(m), bukan independensi total seluruh buku kode.</p>
<h4>Keterkaitan</h4>
<p>Memanfaatkan langsung hasil Joint AEP Bab 4.A dan menjadi inti syarat R &lt; I(X;Y).</p>
<h4>Kesalahan umum</h4>
<p>Mengira Union Bound terlalu longgar sehingga tidak mampu mencapai kapasitas penuh; keajaiban batas asimtotik Shannon ialah Union Bound sudah cukup ketat untuk mencapai R = C − δ sekecil apa pun δ &gt; 0.</p>
</details>
<details>
<summary><h3>D. Dari Galat Ansambel ke Eksistensi Kode Deterministik, p*(x), dan Expurgation</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merangkaikan argumen eksistensi, optimasi distribusi masukan p*(x), serta penghapusan setengah buku kode guna menuntaskan bukti pencapaian C.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Dari rata-rata ke eksistensi: E_C[P_e^(n)(C)] ≤ 2ε menjamin wujud minimal satu buku kode C* dengan P_e^(n)(C*) ≤ 2ε.</li>
<li>Pemilihan distribusi masukan optimal p*(x) = argmax_{p(x)} I(X;Y) menaikkan batas laju dari I(X;Y) menjadi C.</li>
<li>Penerapan teknik expurgation (Bab 4.D): membuang separuh kata kode terburuk menjamin λ_max^(n) ≤ 4ε dengan laju R − 1/n.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.7; Gallager (1968) Bab 5 §5.6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena nilai harap atas distribusi probabilitas tidak mungkin lebih kecil daripada seluruh realisasinya, E_C[P_e^(n)(C)] ≤ 2ε memastikan adanya buku kode spesifik C* yang memenuhi P_e^(n)(C*) ≤ 2ε. Memilih p*(x) mencapai kapasitas dan membuang separuh kata kode terburuk mengamankan kriteria λ_max^(n) → 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan R &lt; C dan pilih R' ∈ (R, C). 2) Bangkitkan buku kode pada laju R' dengan p*(x) dan n cukup besar sehingga 1/n &lt; R' − R dan P_e^(n) ≤ ε/2. 3) Pilih C* terbaik lalu buang separuh kata kode terburuk sehingga laju ≥ R dan λ_max ≤ ε.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Z-channel(e = 0,5), distribusi seragam hanya memberi I(X;Y) = 0,31128 bit, sedangkan p*(1) = 0,4 memberi C = log₂(1,25) ≈ 0,32193 bit. Jika buku kode dibangkitkan secara seragam alih-alih p*(1) = 0,4, pembuktian acak gagal mencapai laju di antara 0,31128 dan 0,32193 bit. Latihan: Jelaskan urutan kuantifikasi ε, δ, dan n dalam bukti formal agar tidak melingkar.</p>
<h4>Batas Cakupan</h4>
<p>Bukti ini menjamin eksistensi, bukan memberi algoritma pencarian deterministik yang efisien untuk menemukan C*.</p>
<h4>Keterkaitan</h4>
<p>Menggabungkan hasil Subbab 4.D dan 5.C menjadi kesimpulan utuh bagian langsung Shannon.</p>
<h4>Kesalahan umum</h4>
<p>Menulis bukti bahwa 'hampir semua buku kode bagus' lalu berhenti di galat rata-rata P_e^(n); tanpa langkah expurgation, satu kata kode yang sangat buruk dapat merusak λ_max^(n).</p>
</details>
<details>
<summary><h3>E. Pengacakan Linier (Linear Random Coding) dan Kecukupan Pairwise Independence</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa ansambel kode linier acak G ∈ F_q^(k×n) (ditambah coset shift) tetap memiliki sifat pairwise independence dan mencapai kapasitas kanal simetris.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konstruksi kode linier acak: xⁿ = u^k·G + vⁿ (mod q) dengan matriks pembangkit G dan vektor geser vⁿ dipilih seragam.</li>
<li>Sifat pairwise independence: untuk u₁ ≠ u₂, xⁿ(u₁) dan xⁿ(u₂) saling independen dan berdistribusi seragam di F_qⁿ.</li>
<li>Pencapaian kapasitas kanal simetris (BSC, BEC, q-ary symmetric) oleh kode linier tanpa penalti laju.</li>
<li>Rujukan: Gallager (1968) Bab 6 §6.2; MacKay (2003) Bab 11.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada medan hingga F_q, buku kode acak umum membutuhkan penyimpanan eksponensial O(n·q^(nR)) bit, sedangkan kode linier acak hanya menyimpan matriks G berukuran k × n. Karena untuk setiap dua pesan berbeda u₁ ≠ u₂, pasangan (u₁·G + vⁿ, u₂·G + vⁿ) saling independen secara berpasangan (pairwise independent) dan seragam, batas Union Bound Shannon tetap berlaku persis sama.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bangkitkan matriks G ∈ F_2^(k×n) dan vektor vⁿ ∈ F_2ⁿ secara seragam. 2) Untuk u₁ ≠ u₂, buktikan (u₁ − u₂)·G seragam sehingga xⁿ(u₁) dan xⁿ(u₂) independen. 3) Terapkan Union Bound pada BSC untuk menyimpulkan eksistensi kode linier dengan P_e^(n) → 0 pada R &lt; C_BSC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) dengan n = 1000 dan k = 450 (R = 0,45 &lt; 0,50008), buku kode acak umum perlu menyimpan 2⁴⁵⁰ kata kode (mustahil disimpan di semesta fisik), sedangkan kode linier acak cukup menyimpan matriks G berukuran 450 × 1000 bit = 56,25 kilobyte! Latihan: Mengapa kode linier murni (yang selalu berdistribusi seragam) gagal mencapai kapasitas pada kanal asimetris seperti Z-channel?</p>
<h4>Batas Cakupan</h4>
<p>Kode linier biner standar hanya menghasilkan distribusi masukan seragam; untuk kanal asimetris diperlukan pembentuk distribusi (shaping) non-linier atau kode Gallager.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan bukti teoretis Shannon dengan dunia kode aljabar (Hamming, LDPC, dan Polar di Bab 14).</p>
<h4>Kesalahan umum</h4>
<p>Mengira kode linier tidak bisa mencapai kapasitas Shannon karena strukturnya terikat; kode linier mencapai kapasitas penuh setiap kanal simetris (dan dengan coset/shaping, kanal apa pun).</p>
</details>
<details>
<summary><h3>F. Tiga Cara Memandang Kapasitas: Geometris, Sphere-Packing, dan Bola Hamming</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan penumpukan bola derau (noise spheres) di ruang Hamming dan ruang Euclidean serta menurunkan batas atas kapasitas dari rasio volume.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Interpretasi geometris BSC: setiap kata kode xⁿ memancarkan bola Hamming berjari-jari np dengan sekitar 2^(n·H₂(p)) titik tipikal.</li>
<li>Pengepakan bola yang tak tumpang tindih di ruang {0, 1}ⁿ berukuran 2ⁿ memberi M ≤ 2ⁿ / 2^(n·H₂(p)) = 2^(n(1 − H₂(p))).</li>
<li>Pemisahan ruang lingkup: analisis analogi bola energi di ruang Euclidean Rⁿ untuk kanal AWGN dibahas lengkap di Bab 10.D.</li>
<li>Rujukan: Shannon (1948, Bell Syst. Tech. J. 27:379–423); Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.7 &amp; Bab 9 §9.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam ruang berdimensi tinggi n → ∞, seluruh probabilitas derau BSC terkonsentrasi di kulit tipis bola Hamming berjari-jari np yang memuat ~ 2^(n·H₂(p)) deret. Agar M kata kode dapat dibedakan nyaris tanpa galat, M bola derau tersebut harus dapat dikemas ke dalam ruang total 2ⁿ tanpa saling bertumpang tindih.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung ukuran ruang keluaran tipikal ~ 2^(n·H(Y)). 2) Hitung ukuran bola derau per kata kode ~ 2^(n·H(Y|X)). 3) Bagi ukuran total dengan ukuran satu bola derau: M_maks ≈ 2^(n(H(Y) − H(Y|X))) = 2^(n·I(X;Y)).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1000 pada BSC(0,11), ruang keluaran memiliki 2¹⁰⁰⁰ titik dan setiap bola derau berjari-jari 110 memiliki ~ 2^(1000·H₂(0,11)) ≈ 2^(499,92) titik. Maksimum bola derau yang muat adalah 2¹⁰⁰⁰ / 2^(499,92) = 2^(500,08), persis memberikan C ≈ 0,50008 bit/penggunaan! Latihan: Hitung rasio ukuran ruang total 2ⁿ terhadap ukuran bola Hamming pada BSC(0,25) untuk n = 1000 dan verifikasi kapasitasnya.</p>
<h4>Batas Cakupan</h4>
<p>Analisis geometris asimtotik mengabaikan faktor tepi polinomial pada dimensi n berhingga; batas pengepakan bola eksak untuk n berhingga dibahas pada Bab 7 dan Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan intuitif menuju pembuktian Converse (Bab 6) dan kanal Gaussian (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Membayangkan bola derau di dimensi tinggi seperti bola 3D yang isinya tersebar di tengah; pada dimensi tinggi hampir seluruh volume bola dan distribusi Gaussian terkonsentrasi pada kulit tipis (shell) di permukaan.</p>
</details>
</details>
<details>
<summary><h2>Bab 6: Teorema Converse (Batas Atas Kapasitas), Ketaksamaan Fano, dan Kanal dengan Umpan Balik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi Teorema Pengkodean Kanal dengan membuktikan batas sebaliknya (converse): tidak ada skema pengkodean dengan laju R &gt; C yang dapat mencapai galat nol, bahkan jika pengirim menerima umpan balik sempurna tanpa derau.</p>
<details>
<summary><h3>A. Ketaksamaan Fano dan Bentuk Lemah Converse (Weak Converse)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan Ketaksamaan Fano untuk kode blok serta menurunkan Weak Converse nR ≤ nC + 1 + n·P_e^(n)·log₂|X|.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Ketaksamaan Fano untuk pesan W ∈ {1, ..., M}: H(W | Ŵ) ≤ H₂(P_e^(n)) + P_e^(n)·log₂(M − 1) ≤ 1 + P_e^(n)·nR.</li>
<li>Rantai ketaksamaan Weak Converse: nR = H(W) = I(W; Ŵ) + H(W | Ŵ) ≤ I(Xⁿ; Yⁿ) + 1 + P_e^(n)·nR.</li>
<li>Batas atas aditif DMC tanpa umpan balik: I(Xⁿ; Yⁿ) ≤ Σ_{i=1}^n I(X_i; Y_i) ≤ nC, sehingga P_e^(n) ≥ 1 − (C + 1/n)/R.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.9; Gallager (1968) Bab 4 §4.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketaksamaan Fano mengaitkan entropi bersyarat pesan terhadap tebakan dekoder dengan peluang galat: H(W | Yⁿ) ≤ H(W | Ŵ) ≤ 1 + P_e^(n)·log₂ M. Dengan menerapkan Ketaksamaan Pengolahan Data pada rantai Markov W → Xⁿ → Yⁿ → Ŵ, diperoleh batas atas R ≤ C/(1 − P_e^(n)) + 1/(n(1 − P_e^(n))).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis nR = H(W) = I(W; Yⁿ) + H(W | Yⁿ). 2) Terapkan Ketaksamaan Pengolahan Data I(W; Yⁿ) ≤ I(Xⁿ; Yⁿ) dan aditivitas DMC I(Xⁿ; Yⁿ) ≤ nC. 3) Terapkan Fano H(W | Yⁿ) ≤ 1 + P_e^(n)·nR. 4) Atur ulang untuk mendapat P_e^(n) ≥ 1 − C/R − 1/(nR).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) dengan C ≈ 0,50008 bit, jika seseorang memaksakan transmisi pada laju R = 0,80 bit/penggunaan dengan panjang blok n = 1000, maka peluang galat blok P_e^(1000) pasti sekurang-kurangnya 1 − (0,50008/0,80) − 1/800 ≈ 0,37365 (lebih dari 37% blok pasti gagal!). Latihan: Buktikan langkah I(Xⁿ; Yⁿ) ≤ Σ_{i=1}^n I(X_i; Y_i) menggunakan definisi DMC p(yⁿ|xⁿ) = Π_i p(y_i|x_i).</p>
<h4>Batas Cakupan</h4>
<p>Weak converse hanya membuktikan P_e^(n) tidak dapat menuju 0 bila R &gt; C (masih membiarkan kemungkinan P_e^(n) mendekati batas 1 − C/R &lt; 1); batas yang lebih tajam dibahas pada Subbab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembuktian langsung di Bab 5 sehingga C benar-benar menjadi batas tajam (tight threshold).</p>
<h4>Kesalahan umum</h4>
<p>Mengira Weak Converse menyimpulkan P_e^(n) → 1 saat R &gt; C; Weak Converse hanya membuktikan P_e^(n) ≥ 1 − C/R &gt; 0, sedangkan P_e^(n) → 1 dibuktikan oleh Strong Converse.</p>
</details>
<details>
<summary><h3>B. Strong Converse (Wolfowitz &amp; Arimoto): P_e^(n) → 1 untuk Setiap R &gt; C</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan pernyataan Strong Converse serta metode pembuktian Arimoto berbasis fungsi Rényi/Gallager E₀(ρ, p).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan Strong Converse: untuk setiap DMC dan setiap barisan kode dengan R &gt; C, peluang galat memenuhi P_e^(n) → 1 saat n → ∞ (bahkan 1 − P_e^(n) ≤ 2^(−n·E_sc(R)) dengan E_sc(R) &gt; 0).</li>
<li>Konstruksi Arimoto (1973): membatasi probabilitas sukses P_c^(n) = 1 − P_e^(n) menggunakan parameter ρ ∈ (−1, 0) pada fungsi E₀(ρ, p).</li>
<li>Transisi fase tajam di R = C: kurva P_e^(∞)(R) berupa fungsi tangga 0 untuk R &lt; C dan 1 untuk R &gt; C.</li>
<li>Rujukan: Arimoto (1973, On the Converse to the Coding Theorem for Discrete Memoryless Channels, IEEE Trans. Inf. Theory 19(3):357–359); Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan Weak Converse, Strong Converse menyatakan bahwa untuk setiap R &gt; C, peluang dekoding benar P_c^(n) = 1 − P_e^(n) meluruh secara eksponensial menuju nol: P_c^(n) ≤ 2^(−n·E_sc(R)) dengan eksponen Strong Converse E_sc(R) &gt; 0.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung fungsi E₀(ρ, p) untuk ρ ∈ (−1, 0). 2) Gunakan batas Arimoto P_c^(n) ≤ exp(−n·sup_{−1&lt;ρ&lt;0} [−ρR + min_p E₀(ρ, p)]). 3) Tunjukkan bahwa untuk R &gt; C, turunan di ρ = 0 menjamin eksponen positif.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) (C ≈ 0,50008), jika R = 0,80 bit &gt; C, batas Arimoto pada ρ = −0,5 memberi E₀(−0,5) = −0,5 − 0,5·log₂(0,11² + 0,89²) ≈ −0,3428, sehingga eksponen Strong Converse E_sc(0,80) ≥ E₀(−0,5) − (−0,5)(0,80) = 0,0572 bit: pada n = 100, P_c ≤ 2^(−5,72) ≈ 0,0190 dan pada n = 500, P_c ≤ 2^(−28,6) ≈ 2,47 × 10⁻⁹ (meluruh eksponensial menuju nol!). Latihan: Bandingkan bentuk grafik asimtotik P_e^(∞)(R) menurut Weak Converse versus Strong Converse untuk 0 ≤ R ≤ 1.</p>
<h4>Batas Cakupan</h4>
<p>Strong Converse berlaku untuk DMC standar; tidak berlaku untuk kanal dengan memori non-ergodik (seperti kanal fading lambat/quasi-static pada Bab 16 yang tidak punya kapasitas Shannon tunggal positif).</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan Subbab 6.A dan berhubungan langsung dengan eksponen galat Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap Strong Converse berlaku untuk semua jenis kanal; pada kanal komposit atau slow-fading non-ergodik, galat tidak melompat langsung dari 0 ke 1 di satu titik R.</p>
</details>
<details>
<summary><h3>C. Kanal dengan Umpan Balik Tanpa Derau (Noiseless Feedback): Kapasitas Tidak Bertambah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan kode dengan umpan balik (feedback code) dan membuktikan bahwa C_FB = C untuk setiap DMC.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi kode dengan umpan balik (2^(nR), n): simbol masukan ke-i boleh bergantung pada pesan W dan seluruh keluaran lampau, X_i = f_i(W, Y^{i−1}).</li>
<li>Alasan kegagalan bukti naif: W → Xⁿ → Yⁿ bukan lagi rantai Markov karena Y^{i−1} memengaruhi X_i.</li>
<li>Bukti converse umpan balik: I(W; Yⁿ) = Σ_{i=1}^n [H(Y_i | Y^{i−1}) − H(Y_i | W, Y^{i−1}, X_i)] ≤ Σ_{i=1}^n I(X_i; Y_i) ≤ nC.</li>
<li>Rujukan: Shannon (1956, The Zero Error Capacity of a Noisy Channel, IRE Trans. Inf. Theory 2(3):8–19); Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.12.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Meskipun umpan balik kausal X_i = f_i(W, Y^{i−1}) memecah rantai Markov W → Xⁿ → Yⁿ, sifat tanpa memori kanal p(y_i | x_i, x^{i−1}, y^{i−1}, w) = p(y_i | x_i) tetap berlaku. Akibatnya, I(W; Yⁿ) ≤ Σ_{i=1}^n I(X_i; Y_i) ≤ nC, sehingga C_FB = C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan aturan rantai: I(W; Yⁿ) = Σ_i [H(Y_i | Y^{i−1}) − H(Y_i | W, Y^{i−1})]. 2) Substitusi X_i yang deterministik dari (W, Y^{i−1}) ke suku kedua. 3) Gunakan sifat DMC H(Y_i | W, Y^{i−1}, X_i) = H(Y_i | X_i). 4) Terapkan H(Y_i | Y^{i−1}) ≤ H(Y_i) untuk memperoleh ≤ nC.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BEC(e) dengan umpan balik sempurna, protokol ARQ (Automatic Repeat reQuest) cukup mengirim ulang bit yang terhapus '?' sampai diterima. Pada BEC(e = 0,25), rata-rata transmisi ARQ per bit adalah 1/(1 − 0,25) = 4/3 ≈ 1,333 penggunaan kanal/bit, sehingga laju bersihnya 1 − 0,25 = 0,75 bit/penggunaan = C_BEC(0,25)! Umpan balik memang membuat pengkodean sangat sederhana (tanpa kode blok rumit), tetapi lajunya tetap tidak melampaui C = 1 − e. Latihan: Buktikan bahwa langkah H(Y_i | W, Y^{i−1}, X_i) = H(Y_i | X_i) masih sah meskipun X_i fungsi acak dari (W, Y^{i−1}).</p>
<h4>Batas Cakupan</h4>
<p>Kesimpulan C_FB = C hanya berlaku untuk kanal tanpa memori titik-ke-titik; pada kanal dengan memori (inter-symbol interference) atau kanal multi-pengguna (MAC/Broadcast di Bab 17), umpan balik dapat menaikkan kapasitas.</p>
<h4>Keterkaitan</h4>
<p>Memperluas Weak Converse (6.A) dan mempersiapkan perbandingan dengan skema Schalkwijk-Kailath di Subbab 6.D.</p>
<h4>Kesalahan umum</h4>
<p>Menyangka umpan balik tidak berguna sama sekali hanya karena C_FB = C; umpan balik menyederhanakan kompleksitas enkoder/dekoder secara drastis dan memperbaiki eksponen galat.</p>
</details>
<details>
<summary><h3>D. Manfaat Nyata Umpan Balik: Eksponen Galat, Variabel-Length, dan Schalkwijk-Kailath</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan skema Schalkwijk-Kailath pada kanal AWGN dengan umpan balik serta pengaruh umpan balik terhadap eksponen galat kode berpanjang variabel.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kode berpanjang variabel dengan umpan balik (Burnashev exponent): peluruhan galat lebih cepat daripada eksponen bola-pengepakan tanpa umpan balik.</li>
<li>Skema Schalkwijk-Kailath (1966) pada AWGN: mengirim ulang selisih estimasi MMSE melalui umpan balik memberi peluruhan galat ganda-eksponensial (doubly exponential) terhadap n.</li>
<li>Kompromi skema umpan balik praktis: sensitivitas terhadap derau pada kanal balik dan batasan daya puncak.</li>
<li>Rujukan: Schalkwijk &amp; Kailath (1966, A Coding Scheme for Additive Noise Channels with Feedback, IEEE Trans. Inf. Theory 12(2):172–182); El Gamal &amp; Kim (2011) Bab 17 §17.2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada kanal AWGN berkapasitas C dengan umpan balik sempurna, skema Schalkwijk-Kailath memetakan pesan W ke titik PAM θ ∈ [−0,5, 0,5] lalu pada setiap langkah mengirimkan galat estimasi penerima yang diskalakan. Dengan n penggunaan kanal, peluang galat meluruh ganda-eksponensial ~ exp(−a·exp(b·n)), jauh lebih cepat daripada eksponensial tunggal exp(−n·E(R)) tanpa umpan balik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Petakan pesan M ke titik PAM berjarak 1/M. 2) Pada langkah i = 1, kirim X₁ = θ·√(12P). 3) Penerima memperbarui estimasi MMSE θ̂_i dan mengirimkannya balik; pengirim mengirim X_{i+1} = α_i(θ − θ̂_i). 4) Dekoder memilih titik PAM terdekat dengan θ̂_n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada AWGN dengan SNR = 3 (C = 1 bit) dan laju R = 0,5 bit, kode blok tetap tanpa umpan balik butuh n ribuan agar P_e &lt; 10⁻⁶, sedangkan skema Schalkwijk-Kailath (dengan umpan balik ideal tanpa derau dan tanpa batas daya puncak) mencapai P_e &lt; 10⁻⁶ hanya dalam puluhan penggunaan kanal. Latihan: Jelaskan mengapa pada implementasi nyata, derau sekecil apa pun pada kanal umpan balik menghancurkan peluruhan ganda-eksponensial menjadi eksponensial tunggal.</p>
<h4>Batas Cakupan</h4>
<p>Diasumsikan kanal balik seketika dan bebas derau; derau pada kanal umpan balik atau penundaan (delay) dibahas sebagai topik lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menyeimbangkan kesimpulan C_FB = C di Subbab 6.C dan mengaitkannya ke analisis eksponen galat Bab 7.</p>
<h4>Kesalahan umum</h4>
<p>Menggeneralisasi peluruhan ganda-eksponensial Schalkwijk-Kailath ke kode blok tetap; di AWGN berdaya rata-rata tetap, daya puncak yang tak terbatas pada beberapa langkah ikut menyumbang penguatan tersebut.</p>
</details>
<details>
<summary><h3>E. Kapasitas Kesalahan-Nol (Zero-Error Capacity C₀) dan Bilangan Shannon Graf</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan graf kebingungan (confusion graph) G, hasil kali kuat graf G^n, dan menghitung kapasitas kesalahan-nol C₀ untuk kanal contoh sederhana seperti pentagon C₅.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi C₀: supremum laju R yang memiliki kode blok dengan P_e^(n) = 0 tepat pada panjang blok berhingga n.</li>
<li>Graf kebingungan G = (X, E): dua simbol masukan dihubungkan sisi jika keduanya dapat menghasilkan keluaran y yang sama (Σ_y p(y|x)·p(y|x') &gt; 0).</li>
<li>Himpunan independen α(G^n) pada hasil kali kuat graf dan rumus C₀(G) = sup_n (1/n)·log₂ α(G^n) = lim_{n→∞} (1/n)·log₂ α(G^n).</li>
<li>Rujukan: Shannon (1956, The Zero Error Capacity of a Noisy Channel, IRE Trans. Inf. Theory 2(3):8–19); Lovász (1979, On the Shannon Capacity of a Graph, IEEE Trans. Inf. Theory 25(1):1–7).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kapasitas kesalahan-nol C₀ mengukur laju komunikasi dengan galat persis nol menggunakan bilangan independensi α(G^n) dari hasil kali kuat ke-n graf kebingungan G: C₀ = lim_{n→∞} (1/n)·log₂ α(G^n). Selalu berlaku 0 ≤ C₀ ≤ C, dan menentukan C₀ secara umum merupakan masalah terbuka yang sulit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bentuk graf kebingungan G: simpul adalah simbol X; hubungkan x dan x' jika ada y dengan p(y|x)p(y|x') &gt; 0. 2) Cari α(G) sebagai batas bawah C₀ ≥ log₂ α(G). 3) Cari himpunan independen lebih besar di G² (seperti di C₅) untuk menaikkan batas bawah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kanal mesin tik bising 5-simbol (simbol i ∈ {0..4} dipetakan ke i atau i+1 mod 5 dengan peluang 1/2) memiliki graf kebingungan pentagon C₅. Pada n = 1, α(C₅) = 2 memberi laju 1 bit; namun pada n = 2, kata kode {00, 12, 24, 31, 43} berjumlah 5 tidak saling membingungkan (α(C₅²) = 5), sehingga C₀ = (1/2)·log₂ 5 ≈ 1,16096 bit (dibuktikan optimal oleh Lovász 1979), sementara kapasitas Shannon biasa C = log₂ 5 − 1 ≈ 1,32193 bit. Latihan: Mengapa C₀ = 0 untuk BSC(0,11) dan BEC(0,2)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada definisi dasar, graf kecil seperti C₅, dan batas Lovász ϑ(G) secara konseptual; teori spektral penuh bilangan Lovász dibahas pada literatur kombinatorika.</p>
<h4>Keterkaitan</h4>
<p>Memperjelas perbedaan krusial antara galat mendekati nol (C) dan galat eksak nol (C₀).</p>
<h4>Kesalahan umum</h4>
<p>Mengira C₀ = log₂ α(G) selalu tercapai pada blok panjang n = 1; contoh C₅ membuktikan pengkodean blok panjang n ≥ 2 dapat memperbesar ukuran himpunan independen per simbol.</p>
</details>
</details>
<details>
<summary><h2>Bab 7: Eksponen Galat Gallager, Laju Kritis, dan Batas Pengepakan Bola</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis kecepatan peluruhan peluang galat terhadap panjang blok n untuk R &lt; C melalui fungsi E₀(ρ, p), batas pengkodean acak E_r(R), batas sphere-packing E_sp(R), dan laju kritis R_crit.</p>
<details>
<summary><h3>A. Fungsi Gallager E₀(ρ, p) dan Batas Pengkodean Acak E_r(R)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan fungsi E₀(ρ, p), membuktikan P_e^(n) ≤ exp(−n·E_r(R)), dan memaksimalkan atas ρ ∈ [0, 1].</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas Gallager (1968): P_e^(n) ≤ 2^(−n·E_r(R)) dengan E_r(R) = max_{p(x)} max_{0≤ρ≤1} [E₀(ρ, p) − ρ·R].</li>
<li>Definisi E₀(ρ, p) = −log₂ Σ_y (Σ_x p(x)·p(y|x)^(1/(1+ρ)))^(1+ρ).</li>
<li>Sifat dasar E₀(ρ, p): E₀(0, p) = 0, turunan di ρ = 0 sama dengan I(X;Y), dan cekung terhadap ρ.</li>
<li>Rujukan: Gallager (1968) Bab 5 §5.6; Csiszár &amp; Körner (2011, Ed. 2) Bab 10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan menaikkan rasio likelihood ke pangkat s = 1/(1 + ρ) untuk ρ ∈ [0, 1], Gallager memperoleh batas atas P_e^(n) ≤ (M − 1)^ρ · Σ_y (Σ_x p(x)·p(y|x)^(1/(1+ρ)))^(1+ρ) untuk n = 1, lalu menurunkannya ke blok n i.i.d. menjadi 2^(−n(E₀(ρ,p) − ρR)). Eksponen pengkodean acak E_r(R) bernilai positif tepat untuk semua 0 ≤ R &lt; C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung E₀(ρ, p) pada p*(x) untuk ρ ∈ [0, 1]. 2) Cari ρ* yang memenuhi ∂E₀/∂ρ = R (jika solusi ada di (0, 1)). 3) Jika ∂E₀/∂ρ|_{ρ=1} &gt; R, kunci ρ* = 1. 4) Hitung E_r(R) = E₀(ρ*, p*) − ρ*·R.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) dengan p(0) = p(1) = 0,5, diperoleh E₀(1) = −log₂(0,5 + √(0,11·0,89)) ≈ 0,2989 bit. Untuk R = 0,10 bit, ρ* terkunci di 1 sehingga E_r(0,10) = 0,2989 − 0,10 = 0,1989 bit/penggunaan. Untuk n = 100, P_e ≤ 2^(−19,89) ≈ 1,03×10⁻⁶. Latihan: Tunjukkan bahwa ∂E₀(ρ, p)/∂ρ|_{ρ=0} = I(X;Y).</p>
<h4>Batas Cakupan</h4>
<p>Terbatas pada DMC tanpa kendala biaya; perluasan untuk kanal kontinu dengan kendala daya dibahas di Gallager §7.3.</p>
<h4>Keterkaitan</h4>
<p>Menghaluskan hasil eksistensi Bab 5 menjadi kurva peluruhan galat kuantitatif.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ∂E₀/∂ρ selalu punya akar di dalam [0, 1]; untuk laju sangat rendah R &lt; R_crit, maksimum tercapai pada batas ρ = 1.</p>
</details>
<details>
<summary><h3>B. Laju Kritis (R_crit) dan Kurva Lurus vs Melengkung pada E_r(R)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung R_crit = ∂E₀(ρ, p*)/∂ρ|_{ρ=1} dan menjelaskan arti fisisnya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi R_crit = ∂E₀(ρ, p*)/∂ρ|_{ρ=1}.</li>
<li>Untuk 0 ≤ R ≤ R_crit: E_r(R) = E₀(1, p*) − R (garis lurus kemiringan −1).</li>
<li>Untuk R_crit &lt; R &lt; C: E_r(R) melengkung cembung menuju 0 di R = C dengan perilaku kuadratik ~ (C − R)².</li>
<li>Rujukan: Gallager (1968) Bab 5 §5.6; MacKay (2003) Bab 10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena E₀(ρ, p) cekung terhadap ρ, turunannya monoton turun dari I(X;Y) di ρ = 0 ke R_crit di ρ = 1. Untuk laju di bawah R_crit, nilai optimal ρ* jenuh pada 1 sehingga E_r(R) turun secara linear dengan kemiringan −1 dan memotong sumbu tegak di E₀(1, p*) (dikenal pula sebagai cut-off rate R₀ = E₀(1)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Turunkan E₀(ρ, p*) terhadap ρ pada ρ = 1 untuk mendapat R_crit. 2) Untuk BSC(p), gunakan distribusi p*(0) = p*(1) = 0,5 sehingga R_crit = 1 − H₂(√p / (√p + √(1−p))). 3) Bandingkan R terhadap R_crit sebelum memilih cabang rumus E_r(R).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11), parameter δ_crit = √0,11 / (√0,11 + √0,89) ≈ 0,2601 menghasilkan R_crit = 1 − H₂(0,2601) ≈ 0,1731 bit, dengan E_r(R_crit) = 0,2989 − 0,1731 ≈ 0,1258 bit. Sementara untuk R = 0,40 &gt; R_crit, E_r(0,40) melengkung mulus menuju 0 di C ≈ 0,5001. Latihan: Hitung R_crit dan E₀(1) untuk BEC(0,2).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada rata-rata ansambel buku kode acak i.i.d.; di bawah R_crit, teknik expurgation dapat menaikkan eksponen melampaui E_r(R).</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 7.A dan menentukan kapan batas bawah Sphere-Packing di 7.C cocok dengan batas atas.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan cut-off rate R₀ = E₀(1) dengan kapasitas C; R₀ adalah batas praktis dekoding sekuensial klasik dan selalu memenuhi R₀ ≤ C.</p>
</details>
<details>
<summary><h3>C. Batas Pengepakan Bola (Sphere-Packing Exponent E_sp(R))</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan E_sp(R) = sup_{ρ≥0} [E₀(ρ, p) − ρ·R] serta menentukan rentang R di mana E_r(R) = E_sp(R).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi E_sp(R) = max_{p(x)} sup_{ρ≥0} [E₀(ρ, p) − ρ·R] tanpa pembatasan ρ ≤ 1.</li>
<li>Hubungan ketepatan eksponen: untuk R_crit ≤ R &lt; C, berlaku E_r(R) = E_sp(R) sehingga eksponen keandalan E(R) diketahui secara eksak.</li>
<li>Untuk R &lt; R_crit, E_sp(R) terus tumbuh (bahkan bisa menuju ∞ untuk kanal dengan C₀ &gt; 0) sementara E_r(R) tetap berhingga.</li>
<li>Rujukan: Shannon, Gallager &amp; Berlekamp (1967, Lower Bounds to Error Probability for Coding on Discrete Memoryless Channels, Inf. Control 10:65–103); Gallager (1968) Bab 5 §5.8.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Fungsi keandalan kanal (channel reliability function) E(R) = lim sup_{n→∞} (−1/n)·log₂ P_e,min^(n)(R) selalu terjepit di antara E_r(R) ≤ E(R) ≤ E_sp(R). Ketika R berada pada interval [R_crit, C], solusi ρ* berada di [0, 1], sehingga batas bawah dan batas atas berimpit persis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari ρ* ≥ 0 yang memaksimalkan E₀(ρ, p*) − ρR. 2) Untuk BSC(p), hitung δ_ρ = p^(1/(1+ρ)) / (p^(1/(1+ρ)) + (1−p)^(1/(1+ρ))) sehingga R = 1 − H₂(δ_ρ) dan E_sp(R) = D(δ_ρ || p). 3) Cek apakah ρ* ≤ 1 (jika ya, E(R) eksak).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) dan R = 0,25 bit (&gt; R_crit = 0,1731), terdapat δ_ρ ≈ 0,2145 sehingga 1 − H₂(0,2145) = 0,25 dan E_sp(0,25) = E_r(0,25) = D(0,2145 || 0,11) ≈ 0,0651 bit. Artinya kode terbaik mana pun untuk laju 0,25 di BSC(0,11) pasti memiliki peluruhan galat asimtotik persis 2^(−0,0651·n). Latihan: Mengapa pada BEC(e), E_sp(R) bernilai ∞ untuk R &lt; 1 − e?</p>
<h4>Batas Cakupan</h4>
<p>Faktor sub-eksponensial (polinomial terhadap n) diabaikan dalam definisi E(R) asimtotik; analisis presisi hingga orde n⁻¹/² dibahas pada Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan batas atas dan batas bawah eksponen keandalan di antara 7.A–7.B dan 7.D.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap E_r(R) = E_sp(R) untuk semua R; di bawah R_crit keduanya berpisah karena tumbukan kata kode berjarak kecil mendominasi ansambel acak.</p>
</details>
<details>
<summary><h3>D. Eksponen Expurgated E_ex(R) untuk Laju Rendah (R &lt; R_crit)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan ide expurgated random coding dan menuliskan rumus E_ex(R) untuk memperbaiki E_r(R) di dekat R = 0.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Keterbatasan buku kode acak murni di R ≈ 0: dua kata kode acak memiliki peluang tak nol untuk kebetulan sama atau sangat dekat.</li>
<li>Definisi E_ex(R) = sup_{ρ≥1} [E_x(ρ, p) − ρ·R] dengan E_x(ρ, p) = −ρ·log₂ Σ_{x,x'} p(x)p(x')·(Σ_y √(p(y|x)p(y|x')))^(1/ρ).</li>
<li>Nilai di R → 0: untuk BSC(p), E_ex(0) = −(1/2)·log₂(4p(1−p)) ≥ E₀(1, p) = −log₂(1/2 + √(p(1−p))).</li>
<li>Rujukan: Gallager (1968) Bab 5 §5.7; Csiszár &amp; Körner (2011, Information Theory, Ed. 2) Bab 10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada laju rendah R &lt; R_ex, kata kode terburuk yang berjarak sangat dekat merusak rata-rata P_e^(n) buku kode acak. Dengan membuang separuh kata kode yang jarak Bhattacharyya-nya paling kecil sebelum menganalisis pasangan tersisa, eksponen keandalan naik dari E_r(R) ke E_ex(R), mendekati batas jarak minimum kode terbaik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jarak Bhattacharyya antara simbol x dan x': B(x, x') = Σ_y √(p(y|x)p(y|x')). 2) Evaluasi E_x(ρ, p) untuk ρ ≥ 1. 3) Maksimalkan E_x(ρ, p) − ρR atas ρ ≥ 1 dan p(x).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) saat R → 0, batas pengkodean acak hanya memberi E_r(0) = E₀(1) ≈ 0,2989 bit, sedangkan batas expurgated memberi E_ex(0) = −0,5·log₂(4 × 0,11 × 0,89) ≈ 0,6763 bit (lebih dari dua kali lipat!). Latihan: Jelaskan hubungan antara koefisien 1/2 pada −0,5·log₂(4p(1−p)) dengan batas Plotkin pada jarak Hamming minimum.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstruksi eksistensi teoretis untuk DMC; jarak minimum kode aljabar eksplisit (BCH, Reed-Solomon) dibahas pada buku terpisah.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi peta eksponen keandalan E(R) di seluruh rentang 0 ≤ R ≤ C bersama 7.A–7.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira expurgation hanya memengaruhi konstanta pengali 2 di depan P_e; expurgation sebelum pembatasan pasangan (Gallager §5.7) secara aktif memperbaiki eksponen di dalam pangkat 2^(−n·E).</p>
</details>
<details>
<summary><h3>E. Analisis Biaya-Manfaat Panjang Blok n untuk Target Galat Spesifik</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menaksir panjang blok n yang dibutuhkan dari P_e ≈ 2^(−n·E(R)) untuk selisih laju ΔR = C − R dan target galat tertentu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aproksimasi kuadratik di dekat kapasitas: E_r(R) ≈ (C − R)² / (2·V) dengan V varians informasi (dispersion, dibahas lanjut di Bab 18).</li>
<li>Trade-off mendasar: memperkecil selisih laju (C − R) menjadi setengahnya menuntut panjang blok n meningkat sekitar empat kali lipat untuk P_e yang sama.</li>
<li>Perbandingan latensi blok pendek (IoT/kontrol) versus blok panjang (video/penyimpanan).</li>
<li>Rujukan: Gallager (1968) Bab 5; Polyanskiy, Poor &amp; Verdú (2010, IEEE Trans. Inf. Theory 56(5):2307–2359).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk laju R dekat dengan C, lengkungan eksponen galat bersifat parabolik: E(R) ∝ (C − R)². Akibatnya, panjang blok minimum untuk menjaga peluang galat blok P_e ≤ ε berskala seperti n ∝ ln(1/ε) / (C − R)². Memeras efisiensi mendekati 95% kapasitas jauh lebih mahal dalam latensi daripada beroperasi di 70% kapasitas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung E_r(R) untuk laju target R &lt; C. 2) Taksir n_min ≈ −log₂(ε) / E_r(R). 3) Bandingkan n_min pada R₁ = 0,5C dan R₂ = 0,85C untuk target ε = 10⁻⁶.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BSC(0,11) (C ≈ 0,5001), untuk mencapai P_e ≈ 10⁻⁶ (−log₂(10⁻⁶) ≈ 19,93 bit) pada R = 0,25 (E ≈ 0,0651), dibutuhkan n ≈ 19,93 / 0,0651 ≈ 306 penggunaan kanal. Jika laju dinaikkan ke R = 0,40 (E_r = D(0,1461 || 0,11) ≈ 0,0088 bit), panjang blok melonjak menjadi n ≈ 19,93 / 0,0088 ≈ 2265 penggunaan kanal (~7,4× lebih panjang!). Latihan: Hitung rasio panjang blok jika target galat diperketat dari 10⁻⁴ ke 10⁻⁸ pada laju tetap.</p>
<h4>Batas Cakupan</h4>
<p>Taksiran ini mengabaikan koreksi orde pertama √n dari dispersi kanal yang penting saat n &lt; 1000 (akan disempurnakan di Bab 18).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori eksponen Bab 7 dengan realitas teknik latensi dan membuka jalan menuju Bab 18.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap n hanya tumbuh linear terhadap 1/(C − R); karena E(R) melandai secara kuadratik di sekitar C, pertumbuhan n bersifat kuadratik terhadap 1/(C − R).</p>
</details>
</details>
<details>
<summary><h2>Bab 8: Teorema Pemisahan Sumber-Kanal (Source-Channel Separation)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan teori kompresi data (Buku 18–19) dengan teori pengkodean kanal (Buku 21): membuktikan bahwa pemisahan menjadi enkoder sumber dan enkoder kanal optimal secara asimtotik untuk sistem titik-ke-titik, sekaligus menelaah kasus pengecualiannya.</p>
<details>
<summary><h3>A. Pernyataan dan Pembuktian Teorema Pemisahan Sumber-Kanal</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyatakan Teorema Pemisahan Sumber-Kanal (Joint Source-Channel Coding Theorem) serta membuktikan baik bagian langsung maupun converse-nya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pernyataan teorema: sumber V₁, ..., V_k berentropi laju H(V) dapat dikirim dengan P(V̂^k ≠ V^k) → 0 melalui n penggunaan kanal DMC berkapasitas C jika k·H(V) &lt; n·C (rasio κ = k/n &lt; C/H(V)).</li>
<li>Bagian langsung (dua tahap): (1) Kompresi sumber hingga k(H(V) + ε) bit dengan galat → 0; (2) Enkoding kanal pada laju R = (k/n)(H(V) + ε) &lt; C dengan galat → 0.</li>
<li>Bagian converse (Fano + DPI): H(V^k) = I(V^k; V̂^k) + H(V^k | V̂^k) ≤ I(Xⁿ; Yⁿ) + 1 + P_e·k·log|V| ≤ nC + o(k).</li>
<li>Rujukan: Shannon (1948, Bell Syst. Tech. J. 27:379–423) Teorema 21; Cover &amp; Thomas (2006, Ed. 2) Bab 7 §7.13.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Teorema Pemisahan Sumber-Kanal menjamin tidak ada kehilangan optimalitas asimtotik saat merancang kompresor sumber (tanpa mengetahui derau kanal) dan pengkode kanal (tanpa mengetahui statistik sumber) secara terpisah. Syarat perlu dan cukup keandalan titik-ke-titik adalah laju entropi sumber per penggunaan kanal lebih kecil daripada kapasitas: (k/n)·H(V) &lt; C.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entropi sumber H(V) per simbol sumber. 2) Hitung kapasitas kanal C per penggunaan kanal. 3) Tentukan laju transmisi simbol sumber maksimum per penggunaan kanal: κ_maks = C / H(V).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah sensor memproduksi V_i ~ Bernoulli(0,2) dengan entropi H₂(0,2) ≈ 0,72193 bit/simbol, dan dikirim lewat BSC(0,11) dengan C ≈ 0,50008 bit/penggunaan. Rasio maksimum simbol sumber per penggunaan kanal adalah 0,50008 / 0,72193 ≈ 0,6927 simbol/penggunaan (misal mengirim 690 simbol sensor tiap 1000 penggunaan kanal, setelah dikompresi dulu dari 690 simbol ke ~498 bit). Tanpa kompresi sumber (1 simbol langsung 1 bit), laju 0,6927 &gt; C akan gagal total! Latihan: Buktikan bahwa total peluang galat dua tahap memenuhi P_e,tot ≤ P_e,sumber + P_e,kanal.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk sumber ergodik stasioner dan DMC titik-ke-titik dengan blok tak terbatas (n → ∞).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan seluruh materi Buku 18–19 (kompresi) dengan Bab 3–7 Buku 21 (dan fondasi koreksi galat Buku 20).</p>
<h4>Kesalahan umum</h4>
<p>Mengira pemisahan sumber-kanal membuat desain terpadu (JSCC) tidak pernah berguna; pada panjang blok pendek, kanal multi-pengguna, atau latensi ketat, desain terpadu dapat mengungguli desain terpisah.</p>
</details>
<details>
<summary><h3>B. Pemisahan untuk Sumber dengan Distorsi (Rate-Distortion R(D) &lt; C)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan syarat kelayakan R(D) &lt; C untuk komunikasi sumber-kanal dengan distorsi dan menghitung distorsi minimum D_min dari C = R(D_min).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Fungsi laju-distorsi R(D) = min_{p(v̂|v): E[d(V,V̂)]≤D} I(V; V̂).</li>
<li>Teorema pemisahan lossy: distorsi rata-rata D dapat dicapai melalui n penggunaan kanal per simbol sumber (atau rasio κ = k/n) jika dan hanya jika κ·R(D) &lt; C.</li>
<li>Inversi batas distorsi: D_min = R⁻¹(C/κ).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 10 §10.4; Berger (1971, Rate Distortion Theory, ISBN 978-0137531035) Bab 2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk sumber Gaussian V ~ N(0, σ²) dengan distorsi kuadratik E[(V − V̂)²] ≤ D, fungsi laju-distorsi adalah R(D) = max(0, (1/2)·log₂(σ²/D)). Jika dikirim melalui kanal AWGN berkapasitas C = (1/2)·log₂(1 + SNR) dengan satu penggunaan kanal per sampel sumber (κ = 1), distorsi minimum yang tercapai adalah D_min = σ² / (1 + SNR).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan R(D) sumber dan kapasitas C kanal. 2) Samakan κ·R(D) = C. 3) Selesaikan untuk D_min guna memperoleh batas bawah distorsi mutlak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sumber Gaussian σ² = 4 dikirim lewat kanal AWGN dengan SNR = 15 (C = (1/2)·log₂(16) = 2 bit/penggunaan) pada laju 1 sampel per penggunaan kanal. Distorsi MSE minimum mutlaknya adalah D_min = 4 / (1 + 15) = 0,25 (SNR rekonstruksi maksimum 10·log₁₀(4/0,25) = 12,04 dB). Latihan: Menjadi berapakah D_min jika kita diberi 2 penggunaan kanal per 1 sampel sumber (κ = 0,5) pada SNR = 15?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sumber memori-nol dengan ukuran distorsi aditif per-simbol; penyandian video adaptif modern dibahas di tingkat aplikasi.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani Rate-Distortion (Buku 18–19) dengan kanal AWGN (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Mengira pengiriman analog langsung X = √(P/σ²)·V selalu suboptimal; untuk sumber Gaussian dan kanal AWGN dengan κ = 1 (bandwidth match), transmisi analog murni tanpa kode digital ternyata mencapai D_min = σ²/(1 + SNR) secara eksak!</p>
</details>
<details>
<summary><h3>C. Transmisi Uncoded yang Optimal vs Efek Tebing Digital (Cliff Effect)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan fenomena cliff effect pada arsitektur terpisah serta kondisi matematis kapan transmisi uncoded optimal (Gastpar, Rimoldi &amp; Vetterli).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kondisi pencocokan sumber-kanal (probabilistic matching): transmisi tanpa kode (uncoded) optimal apabila distribusi masukan optimal p*(x) dan aturan distorsi berimpit dengan struktur sumber.</li>
<li>Efek tebing (cliff effect) pada sistem digital terpisah: jika SNR aktual turun sedikit di bawah ambang desain, P_e melonjak drastis dan dekoder sumber rusak total.</li>
<li>Degradasi mulus (graceful degradation) pada sistem analog atau sistem hybrid digital-analog (HDA).</li>
<li>Rujukan: Gastpar, Rimoldi &amp; Vetterli (2003, To Code, or Not to Code: Lossy Source-Channel Communication Revisited, IEEE Trans. Inf. Theory 49(5):1147–1158); Cover &amp; Thomas (2006) Bab 10.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Arsitektur pemisahan digital menghasilkan kinerja datar sempurna sampai SNR jatuh di bawah batas R(D) = C, lalu runtuh seketika (cliff effect). Sebaliknya, pada sistem penyiaran ke banyak penerima dengan SNR berbeda-beda, sistem digital tunggal hanya optimal bagi satu nilai SNR.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi SNR_desain dari R(D) = C(SNR_desain). 2) Amati perilaku D(SNR) saat SNR aktual &lt; SNR_desain (digital runtuh vs analog melandai mulus σ²/(1+SNR)). 3) Evaluasi skema penskalaan linier X = αV bila κ = 1.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pemancar radio FM/TV analog, ketika penerima menjauh sehingga SNR turun 3 dB, kualitas gambar/suara berangsur berbintik namun masih dapat dipahami. Pada siaran digital murni DVB-T tanpa kode berlapis, penurunan SNR 1 dB di bawah ambang QAM+LDPC membuat layar membeku atau hitam total (cliff effect). Secara kuantitatif, untuk sumber Gaussian σ² = 1 (κ = 1) yang dirancang pada SNR_desain = 15 (D_min = 1/16 = 0,0625): bila SNR aktual turun 3 dB ke 7,5, transmisi analog melandai ke D = 1/(1 + 7,5) ≈ 0,1176, sedangkan sistem digital unlayered gagal dekoding sehingga distorsi melonjak ke D = σ² = 1,0000. Latihan: Mengapa transmisi uncoded linear X = αV tidak lagi optimal pada κ = 2 (dua sampel sumber per satu penggunaan kanal AWGN)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada analisis teoretis cliff effect dan perbandingan konseptual; perancangan kode berlapis HDA dibahas ringkas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Memberikan perspektif kritis terhadap Subbab 8.A–8.B sebelum membahas kanal Gaussian di Bab 9–13.</p>
<h4>Kesalahan umum</h4>
<p>Menyimpulkan bahwa digital selalu lebih baik dari analog di segala metrik; untuk κ = 1 sumber Gaussian-AWGN tanpa latensi, linear analog mencapai batas Shannon dengan latensi 1 sampel dan nol kompleksitas.</p>
</details>
<details>
<summary><h3>D. Kapan Pemisahan Gagal: Panjang Blok Pendek, Kompleksitas, dan Jaringan</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merinci kondisi kegagalan teorema pemisahan (non-asymptotic, non-ergodic, delay-constrained, dan multi-terminal/MAC/Broadcast).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rezim panjang blok berhingga (finite blocklength): eksponen galat gabungan JSCC E_JSCC dapat melampaui min(E_sumber, E_kanal) pada arsitektur terpisah.</li>
<li>Kanal non-ergodik (slow fading): tidak ada satu angka C tunggal untuk memisahkan kompresi dan kanal.</li>
<li>Jaringan multi-pengguna: pengiriman sumber berkorelasi (U, V) melalui Multiple Access Channel (MAC) memerlukan ketergantungan masukan X₁(U), X₂(V) untuk memaksimalkan laju.</li>
<li>Rujukan: Cover, El Gamal &amp; Salehi (1980, Multiple Access Channels with Arbitrarily Correlated Sources, IEEE Trans. Inf. Theory 26(6):648–657); El Gamal &amp; Kim (2011) Bab 14.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Meski kapasitas titik-ke-titik mengizinkan pemisahan tanpa rugi asimtotik, teorema pemisahan gagal pada: (1) kanal multi-terminal dengan sumber berkorelasi, (2) kanal non-ergodik dengan outage, dan (3) rezim panjang blok berhingga di mana penggabungan eksponen galat sumber-kanal menghemat panjang blok.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa 4 asumsi pemisahan: titik-ke-titik, stasioner ergodik, panjang blok n → ∞, sumber independen antar-pengirim. 2) Jika satu asumsi dilanggar, bandingkan kinerja JSCC dengan pemisahan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam contoh klasik Cover-El Gamal-Salehi (1980), dua pengirim mengamati bit berkorelasi (U, V) dengan P(U=V=0)=P(U=0,V=1)=P(U=1,V=0)=1/3, sehingga H(U,V) = log₂ 3 ≈ 1,585 bit, dan mengirim ke MAC biner penjumlah Y = X₁ + X₂ dengan batas kapasitas total hanya 1,5 bit. Arsitektur terpisah (Slepian-Wolf + MAC) gagal karena 1,585 &gt; 1,5, namun JSCC X₁ = U, X₂ = 1 − V memetakan (0,1) → Y = 0, (0,0) → Y = 1, dan (1,0) → Y = 2 secara satu-ke-satu sehingga terkirim tanpa galat! Latihan: Mengapa sumber berkorelasi pada MAC mematahkan pemisahan?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada identifikasi batas berlakunya teorema pemisahan; rincian daerah kapasitas MAC dan Slepian-Wolf dikupas pada Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan intuisi untuk Bab 16 (fading), Bab 17 (jaringan), dan Bab 18 (blok pendek).</p>
<h4>Kesalahan umum</h4>
<p>Menggeneralisasi teorema pemisahan Shannon ke jaringan multi-pengguna atau komunikasi IoT paket super-pendek tanpa memverifikasi syarat asimtotiknya.</p>
</details>
<details>
<summary><h3>E. Arsitektur Protokol Praktis: Unequal Error Protection dan Header-Payload Split</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang skema Unequal Error Protection (UEP) sederhana dan menjelaskan peran CRC/redundansi sisa di lapisan aplikasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Alasan rekayasa tetap memakai pemisahan modular (layering): interoperabilitas dan independensi evolusi codec (H.265/AV1) dari lapisan fisik (LDPC/Polar).</li>
<li>Unequal Error Protection (UEP): melindungi bit header/sinkronisasi/frame-I dengan laju kode lebih rendah daripada payload atau frame-B.</li>
<li>Residual redundancy dan pemanfaatan konteks header pada dekoding gabungan (Soft-Input Soft-Output JSCD).</li>
<li>Rujukan: Lin &amp; Costello (2004, Ed. 2) Bab 19; El Gamal &amp; Kim (2011) Bab 14.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam rekayasa sistem, prinsip pemisahan diwujudkan sebagai arsitektur berlapis (OSI/TCP-IP): codec sumber menyerahkan aliran bit terkompresi kepada lapisan fisik. Namun, karena beberapa bit sumber (misal header paket atau bit paling signifikan pada kuantizer) memiliki sensitivitas distorsi jauh lebih tinggi, skema UEP mengalokasikan laju kode kanal berbeda per kelas bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Klasifikasikan bit aliran sumber berdasarkan dampak distorsi ΔD_j jika bit j terbalik. 2) Alokasikan laju kode kanal R_j lebih rendah pada kelas bit paling kritis sambil menjaga R_rata-rata &lt; C. 3) Tambahkan CRC di lapisan tautan untuk mendeteksi kegagalan blok.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada siaran suara seluler AMR (Adaptive Multi-Rate), bit aliran suara dibagi menjadi Kelas A (paling sensitif, kegagalan merusak seluruh frame—dilindungi kode konvolusional laju 1/3 + CRC), Kelas B (sedang, laju 1/2), dan Kelas C (toleran galat, tanpa kode). Pada frame AMR 244 bit: 81 bit Kelas A (laju 1/3 + 12 bit CRC = 279 bit kanal), 103 bit Kelas B (laju 1/2 = 206 bit kanal), dan 60 bit Kelas C (tanpa kode = 60 bit kanal) menghasilkan total 545 bit kanal dengan laju efektif 244/545 ≈ 0,4477. Latihan: Jika paket 1000 bit terdiri dari 100 bit Kelas A (R_A = 1/3) dan 900 bit Kelas B (R_B = 3/4), hitung jumlah simbol kanal total (kunci: 300 + 1200 = 1500) dan laju efektifnya (2/3).</p>
<h4>Batas Cakupan</h4>
<p>Membahas prinsip arsitektur lapisan fisik-ke-tautan; detail standar protokol lapisan atas berada di luar cakupan buku ini.</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian DMC/pemisahan (Bab 3–8) sebelum beralih ke domain sinyal kontinu dan kanal Gaussian (Bab 9–13).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap lapisan aplikasi tidak pernah perlu mengetahui statistik lapisan fisik; meskipun pemisahan memudahkan desain, informasi lintas-lapisan (cross-layer adaptation seperti AMC di Bab 16) sangat menentukan efisiensi.</p>
</details>
</details>
<details>
<summary><h2>Bab 9: Entropi Diferensial dan Sifat Informasi Peubah Acak Kontinu</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun landasan matematis untuk kanal waktu-kontinu dan amplitudo-kontinu (seperti AWGN) dengan mendefinisikan entropi diferensial h(X), membandingkannya dengan entropi diskrit, serta membuktikan bahwa distribusi Gaussian memaksimalkan entropi untuk varians tetap.</p>
<details>
<summary><h3>A. Definisi Entropi Diferensial h(X) dan Hubungannya dengan Kuantisasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung h(X) = −∫ f(x) log₂ f(x) dx untuk distribusi seragam, eksponensial, dan Gaussian, serta menghubungkannya dengan entropi versi terkuantisasi H(X^Δ).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi entropi diferensial: h(X) = −∫_{S} f(x)·log₂ f(x) dx (dalam bit; atau ln untuk nat).</li>
<li>Perbedaan krusial terhadap H(X): h(X) dapat bernilai negatif, nol, maupun tak hingga, dan tidak invarian terhadap penskalaan linier: h(aX) = h(X) + log₂|a|.</li>
<li>Hubungan dengan kuantisasi langkah Δ: H(X^Δ) + log₂ Δ → h(X) saat Δ → 0.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 8 §8.1–8.3; Shannon (1948, Bell Syst. Tech. J. 27:623–656) Bagian III.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Entropi diferensial h(X) mengukur ukuran efektif (volume) himpunan tipikal peubah kontinu, bukan jumlah bit mutlak untuk merepresentasikan X secara eksak (yang tak hingga). Bila X dikuantisasi ke sel selebar Δ, entropi diskritnya memenuhi H(X^Δ) ≈ h(X) − log₂ Δ untuk Δ kecil.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan fungsi kepadatan peluang f(x) dan support S. 2) Integralkan −∫_S f(x) log₂ f(x) dx (atau gunakan ln lalu bagi ln 2). 3) Verifikasi perubahan skala dengan h(aX + b) = h(X) + log₂|a|.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk X ~ Uniform(0, a), f(x) = 1/a sehingga h(X) = log₂ a. Jika a = 1/8, maka h(X) = −3 bit (negatif!). Jika dikuantisasi dengan langkah Δ = 2⁻¹⁰, entropi diskritnya H(X^Δ) ≈ −3 − (−10) = 7 bit (positif!). Untuk X ~ Exp(λ), h(X) = log₂(e/λ). Latihan: Hitung h(X) untuk distribusi Laplace f(x) = (1/(2b))·exp(−|x|/b).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada peubah acak kontinu mutlak yang memiliki PDF f(x) terdiferensialkan; peubah campuran diskrit-kontinu berada di luar cakupan dasar.</p>
<h4>Keterkaitan</h4>
<p>Menjadi fondasi bagi perhitungan entropi diferensial Gaussian (Subbab 9.B) dan kapasitas kanal AWGN (Bab 10).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap h(X) negatif berarti 'informasi negatif' atau mustahil dikirim; h(X) hanyalah logaritma volume efektif sehingga himpunan bervolume &lt; 1 menghasilkan logaritma negatif.</p>
</details>
<details>
<summary><h3>B. Entropi Diferensial Gaussian Tunggal dan Vektor Gaussian Multivariat</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan h(N(μ, σ²)) = (1/2)·log₂(2πeσ²) dan h(N(μ, K)) = (1/2)·log₂((2πe)^n·|K|).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kasus skalar X ~ N(μ, σ²): h(X) = (1/2)·log₂(2πeσ²) bit (atau (1/2)·ln(2πeσ²) nat).</li>
<li>Kasus vektor Xⁿ ~ N(μ, K) berdimensi n dengan matriks kovariansi definit positif K: h(Xⁿ) = (1/2)·log₂((2πe)^n·det(K)).</li>
<li>Invariansi translasi: h(X + c) = h(X), sehingga rata-rata μ tidak memengaruhi entropi.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 8 §8.1 &amp; §8.4; Gallager (1968) Bab 7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk distribusi Gaussian f(x) = (2πσ²)⁻¹/² exp(−(x − μ)²/(2σ²)), nilai harap −E[log₂ f(X)] menghasilkan (1/2)log₂(2πσ²) + (1/(2σ² ln 2))·E[(X−μ)²] = (1/2)log₂(2πeσ²). Pada vektor Gaussian berdimensi n, substitusi kuadratik E[(X−μ)ᵀK⁻¹(X−μ)] = n menghasilkan faktor (2πe)^n·det(K).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung varians σ² (atau determinan matriks kovariansi det(K)). 2) Substitusi ke (1/2)·log₂(2πeσ²) atau (1/2)·log₂((2πe)^n·det(K)). 3) Jika σ² berubah menjadi k·σ², tambahkan (1/2)·log₂ k bit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk X ~ N(0, 1) (σ = 1), h(X) = (1/2)·log₂(2πe) ≈ 2,0471 bit. Jika σ = 2 (σ² = 4), h(X) = (1/2)·log₂(8πe) ≈ 3,0471 bit (naik tepat 1 bit). Untuk vektor bivariat dengan var(X₁) = var(X₂) = 1 dan korelasi ρ = 0,6, det(K) = 1 − 0,36 = 0,64, sehingga h(X₁, X₂) = 2(2,0471) + (1/2)log₂(0,64) ≈ 3,7722 bit. Latihan: Buktikan E[(X − μ)ᵀK⁻¹(X − μ)] = n menggunakan sifat jejak matriks (trace).</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk matriks kovariansi definit positif (det(K) &gt; 0); kasus kovariansi singular berdimensi efektif lebih rendah ditangani dengan membuang nilai eigen nol.</p>
<h4>Keterkaitan</h4>
<p>Dipakai langsung dalam penurunan kapasitas kanal AWGN (Bab 10) dan MIMO (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan faktor 2πe di dalam logaritma atau lupa mengalikan faktor eksponen dengan basis log₂ e (yaitu 1/ln 2) saat menghitung integral −∫ f ln f dx.</p>
</details>
<details>
<summary><h3>C. Teorema Entropi Maksimum: Gaussian Memaksimalkan Entropi pada Varians Tetap</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan h(X) ≤ (1/2)·log₂((2πe)^n·|K|) menggunakan non-negativitas divergensi KL D(f || φ).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Entropi Maksimum: jika E[XXᵀ] = K, maka h(X) ≤ (1/2)·log₂((2πe)^n·det(K)) dengan kesamaan jika dan hanya jika X ~ N(0, K).</li>
<li>Bukti singkat via Divergensi KL: 0 ≤ D(f || φ) = −h(f) − ∫ f(x) log₂ φ(x) dx = −h(f) + h(φ), karena log₂ φ(x) fungsi kuadratik dan E_f[X²] = E_φ[X²].</li>
<li>Implikasi bagi teori kanal: untuk daya sinyal tetap P, Gaussian memaksimalkan H(Y) jika derau adalah Gaussian, sekaligus menjadi derau terburuk bagi pengirim pada kondisi tertentu.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 8 §8.6 &amp; Bab 12; Shannon (1948, Bell Syst. Tech. J. 27:623–656) Teorema 16.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Misalkan f(x) sebarang kerapatan dengan mean 0 dan varians σ², serta φ(x) adalah PDF N(0, σ²). Karena log₂ φ(x) hanya bergantung pada x² secara linear, nilai harap ∫ f(x) log₂ φ(x) dx sama persis dengan ∫ φ(x) log₂ φ(x) dx = −h(φ). Oleh karena D(f || φ) ≥ 0, diperoleh h(f) ≤ h(φ).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan PDF referensi φ ~ N(0, K). 2) Tulis 0 ≤ D(f || φ) = ∫ f log₂(f/φ) dx = −h(f) − ∫ f log₂ φ dx. 3) Gunakan kesamaan momen orde kedua E_f[XXᵀ] = E_φ[XXᵀ] = K untuk mengganti f dengan φ di integral kedua. 4) Simpulkan h(f) ≤ h(φ).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bandingkan tiga distribusi dengan varians sama persis σ² = 1: (1) Gaussian N(0,1) memiliki h = 2,0471 bit; (2) Uniform(−√3, √3) memiliki h = log₂(2√3) ≈ 1,7925 bit; (3) Laplace(b = 1/√2) memiliki h = log₂(e√2) ≈ 1,9427 bit. Semuanya di bawah 2,0471 bit! Latihan: Buktikan dengan metode pengali Lagrange bahwa distribusi dengan batas support [a, b] tanpa kendala varians yang memaksimalkan h(X) adalah Uniform(a, b).</p>
<h4>Batas Cakupan</h4>
<p>Kendala yang diasumsikan adalah momen kedua E[X²] ≤ P; untuk kendala amplitudo puncak |X| ≤ A, distribusi pemaksimal entropi adalah seragam, bukan Gaussian.</p>
<h4>Keterkaitan</h4>
<p>Menjadi langkah kunci tunggal dalam pembuktian converse kapasitas kanal AWGN di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Mengira Gaussian selalu memaksimalkan entropi tanpa memedulikan jenis kendala; jika kendala berupa E[|X|] tetap (daya absolut) dan support X ≥ 0, pemaksimalnya adalah distribusi Eksponensial.</p>
</details>
<details>
<summary><h3>D. Informasi Bersama Kontinu, Divergensi KL Kontinu, dan Sifat Invariansi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung I(X; Y) kontinu dan membuktikan bahwa I(X; Y) selalu tak-negatif serta invarian terhadap transformasi satu-satu.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi informasi bersama kontinu: I(X; Y) = ∫∫ f(x, y)·log₂(f(x, y)/(f(x)f(y))) dx dy = h(X) − h(X | Y) = h(Y) − h(Y | X).</li>
<li>Sifat non-negatif dan invariansi: I(X; Y) ≥ 0 dan I(aX; bY) = I(X; Y) untuk a, b ≠ 0 (suku log₂|a| saling meniadakan antara h(X) dan h(X|Y)).</li>
<li>Hubungan aproksimasi kuantisasi: lim_{Δ→0} I(X^Δ; Y^Δ) = I(X; Y).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 8 §8.5; Pinsker (1964, Information and Information Stability of Random Variables and Processes) Bab 2.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan entropi diferensial h(X) yang berubah sebesar log₂|a| saat satuan diukur ulang, informasi bersama I(X; Y) = h(Y) − h(Y | X) bebas dari perubahan satuan karena penggeseran skala konstan muncul identik pada h(Y) dan h(Y | X) lalu saling hapus. Selain itu, I(X; Y) adalah batas atas eksak entropi bersama dari partisi kuantisasi halus mana pun.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jika Y = X + Z dengan Z independen X, nyatakan h(Y | X) = h(Z). 2) Hitung I(X; Y) = h(Y) − h(Z). 3) Verifikasi invariansi skala dengan mengalikan seluruh sinyal dengan faktor penguatan kanal g.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika X ~ N(0, P) dan Z ~ N(0, N) independen dengan Y = X + Z, maka Y ~ N(0, P + N). Dengan h(Y) = (1/2)log₂(2πe(P + N)) dan h(Z) = (1/2)log₂(2πeN), konstanta 2πe terhapus bersih menghasilkan I(X; Y) = (1/2)log₂(1 + P/N) bit! Jika tegangan diukur dalam milivolt alih-alih volt (skala ×1000), I(X; Y) tetap sama persis. Latihan: Tunjukkan bahwa I(X; Y) tidak berubah di bawah pemetaan bijektif mulus U = φ(X), V = ψ(Y).</p>
<h4>Batas Cakupan</h4>
<p>Dibatasi pada pasangan peubah dengan kepadatan gabungan atau yang didefinisikan lewat supremum atas partisi diskrit terhingga (definisi Gelfand-Yaglom-Perez).</p>
<h4>Keterkaitan</h4>
<p>Menghilangkan keanehan tanda negatif pada h(X) saat masuk ke perhitungan kapasitas C = sup I(X; Y) di Bab 10.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung I(X; Y) kontinu untuk X = Y lalu heran mengapa hasilnya +∞; dua peubah kontinu yang identik mengandung informasi tak berhingga karena presisi desimalnya tak terbatas.</p>
</details>
<details>
<summary><h3>E. AEP Kontinu, Himpunan Tipikal Kontinu, dan Ketaksamaan Daya Entropi (EPI)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendefinisikan volume himpunan tipikal kontinu ~ 2^(n·h(X)) serta menerapkan Ketaksamaan Daya Entropi (EPI) pada penjumlahan dua peubah acak independen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>AEP kontinu: Vol(A_ε^(n)) ≈ 2^(n·h(X)), di mana entropi diferensial mengukur logaritma volume geometris di Rⁿ.</li>
<li>Definisi Daya Entropi (Entropy Power) N(X) = (1/(2πe))·2^(2h(X)/n), yakni varians Gaussian yang entropinya sama dengan X.</li>
<li>Entropy Power Inequality (EPI): untuk X dan Y independen di Rⁿ, 2^(2h(X+Y)/n) ≥ 2^(2h(X)/n) + 2^(2h(Y)/n).</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 8 §8.2 &amp; Bab 17 §17.8; Shannon (1948, Bell Syst. Tech. J. 27:623–656) Teorema 15.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>AEP kontinu menyatakan bahwa deret i.i.d. Xⁿ berkerapatan f(x) terkonsentrasi pada himpunan tipikal A_ε^(n) ⊂ Rⁿ bervolume antara (1−ε)2^(n(h(X)−ε)) dan 2^(n(h(X)+ε)). Sementara itu, EPI memberikan batas bawah ketat bagi entropi diferensial penjumlahan dua peubah independen X + Y: daya entropi penjumlahannya minimal sama dengan jumlah daya entropi masing-masing.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung daya entropi N(X) = 2^(2h(X)) / (2πe) dan N(Y) = 2^(2h(Y)) / (2πe). 2) Terapkan EPI: N(X + Y) ≥ N(X) + N(Y). 3) Ambil logaritma untuk membatasi bawah h(X + Y) ≥ (1/2)log₂(2^(2h(X)) + 2^(2h(Y))).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan X ~ Uniform(−√3, √3) (varians 1, h(X) ≈ 1,7925 bit) dan Z ~ N(0, 1) (h(Z) ≈ 2,0471 bit) independen. Daya entropi X adalah N(X) = 12/(2πe) ≈ 0,7026, dan N(Z) = 1,0000. EPI menjamin N(X + Z) ≥ 1,7026, atau h(X + Z) ≥ (1/2)·log₂(2πe × 1,7026) ≈ 2,4310 bit (sedangkan batas atas maksimum variansnya = 2 adalah 2,5471 bit). Latihan: Kapan kesamaan tepat pada EPI tercapai?</p>
<h4>Batas Cakupan</h4>
<p>Bukti penuh EPI memakai fungsi Fisher Information dan de Bruijn identity; di sini difokuskan pada pemakaian EPI sebagai alat batas.</p>
<h4>Keterkaitan</h4>
<p>Menjembatani entropi diferensial (Bab 9) dengan pembuktian kapasitas kanal siaran Gaussian (Bab 17.B) dan kasus derau non-Gaussian (Bab 10.E).</p>
<h4>Kesalahan umum</h4>
<p>Mengira h(X + Y) ≥ h(X) + h(Y) seperti jumlah varians biasa; karena h berskala logaritmik, yang dijumlahkan adalah 2^(2h/n), bukan h secara langsung.</p>
</details>
</details>
<details>
<summary><h2>Bab 10: Kanal Gaussian (AWGN) dan Teorema Kapasitas Shannon-Hartley</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan kapasitas kanal berderau putih Gaussian aditif (AWGN) baik pada waktu-diskrit per penggunaan maupun waktu-kontinu berlebar pita W Hz hingga melahirkan hukum Shannon-Hartley C = W·log₂(1 + P/(N₀W)).</p>
<details>
<summary><h3>A. Model Kanal AWGN Waktu-Diskrit dengan Kendala Daya Rata-Rata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan masalah optimasi kapasitas AWGN waktu-diskrit dan membuktikan C = (1/2)·log₂(1 + P/N) bit per penggunaan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model kanal: Y_i = X_i + Z_i, Z_i ~ i.i.d. N(0, N), dengan kendala energi kata kode (1/n)·Σ_{i=1}^n x_i²(m) ≤ P.</li>
<li>Bukti converse: dari Teorema Entropi Maksimum, h(Y_i) ≤ (1/2)·log₂(2πe(P_i + N)), dan kecekungan log memberi C ≤ (1/2)·log₂(1 + P/N).</li>
<li>Bukti pencapaian: buku kode acak Gaussian X_i ~ i.i.d. N(0, P − δ) dan dekoder jarak Euclidean minimum / AEP kontinu.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.1–9.2; Gallager (1968) Bab 7 §7.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tanpa kendala daya, kapasitas AWGN akan tak hingga karena simbol bisa dibuat sangat berjauhan. Dengan kendala daya rata-rata E[X²] ≤ P, varians keluaran Y = X + Z dibatasi oleh P + N. Karena distribusi Gaussian memaksimalkan h(Y) untuk varians P + N, informasi bersama maksimum dicapai saat X ~ N(0, P), menghasilkan C = (1/2)·log₂(1 + P/N) bit per dimensi nyata.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rasio sinyal-terhadap-derau SNR = P/N (dalam skala linear, bukan dB). 2) Substitusi ke C = (1/2)·log₂(1 + SNR) untuk kanal riil (atau log₂(1 + SNR) untuk kanal kompleks dua dimensi).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal AWGN riil dengan SNR = 15 (11,76 dB), C = (1/2)·log₂(1 + 15) = 2,0 bit/penggunaan. Jika daya derau naik menjadi SNR = 7 (8,45 dB), C = (1/2)·log₂(8) = 1,5 bit/penggunaan. Untuk kanal kompleks I/Q (dua dimensi riil orthogonal per simbol) pada SNR = 15, kapasitasnya 2 × 2,0 = 4,0 bit/simbol kompleks. Latihan: Mengapa syarat kendala daya (1/n)Σ X_i² ≤ P lebih ketat dipenuhi jika membangkitkan buku kode dengan varians P − δ lalu membuang kata kode yang melanggar?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada AWGN stasioner tanpa memori dengan derau putih; kanal berderau berwarna dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Menjadi aplikasi langsung Teorema Entropi Maksimum (Bab 9.C) serta dasar bagi rumus waktu-kontinu (Subbab 10.B).</p>
<h4>Kesalahan umum</h4>
<p>Mencampurkan rumus kanal riil (1/2)·log₂(1 + SNR) dengan kanal kompleks pita dasar log₂(1 + SNR) yang memiliki dua derajat kebebasan (I dan Q) per simbol.</p>
</details>
<details>
<summary><h3>B. Dari Waktu-Diskrit ke Waktu-Kontinu: Teorema Sampling Nyquist &amp; Shannon-Hartley</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan C = W·log₂(1 + P/(N₀W)) bit/detik dari model waktu-diskrit dan interpretasi spektral N = N₀W.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Sampling Nyquist-Shannon: sinyal terbatas pita [−W, W] Hz berdurasi T memiliki 2WT derajat kebebasan riil orthogonal (fungsi sinc).</li>
<li>Daya derau putih berkerapatan spektral dua-sisi N₀/2 W/Hz pada pita W Hz: varians per dimensi adalah N₀/2, sehingga daya total derau di pita W adalah P_noise = N₀W.</li>
<li>Teorema Shannon-Hartley: C = 2W · (1/2)·log₂(1 + P/(N₀W)) = W·log₂(1 + P/(N₀W)) bit/detik.</li>
<li>Rujukan: Shannon (1949, Communication in the Presence of Noise, Proc. IRE 37(1):10–21); Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.3.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sebuah kanal pita-terbatas W Hz yang beroperasi selama T detik ekuivalen dengan 2WT penggunaan kanal AWGN waktu-diskrit independen. Energi per sampel sinyal adalah P·T/(2WT) = P/(2W), sedangkan energi derau per sampel (pada PSD dua-sisi N₀/2) adalah N₀/2. Rasio SNR per sampel menjadi (P/(2W))/(N₀/2) = P/(N₀W), menghasilkan laju bit/detik C = W·log₂(1 + P/(N₀W)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Konversi daya S/N dari dB ke linear: SNR = 10^(SNR_dB / 10). 2) Jika diketahui N₀ dan lebar pita W, hitung SNR = P / (N₀·W). 3) Hitung C = W·log₂(1 + SNR) dalam bps.</p>
<h4>Contoh &amp; latihan</h4>
<p>Saluran Wi-Fi selebar W = 20 MHz dengan SNR = 31 (≈ 14,91 dB) memiliki kapasitas Shannon-Hartley C = 20×10⁶ × log₂(1 + 31) = 20×10⁶ × 5 = 100,0 Mbps per aliran spasial. Jika SNR turun menjadi 7 (8,45 dB), kapasitasnya turun menjadi 20 × 3 = 60,0 Mbps. Latihan: Berapakah SNR minimum dalam dB yang dibutuhkan agar pita W = 10 MHz mampu mengalirkan 50 Mbps?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan kanal pita-terbatas ideal dengan respons datar sempurna; efek interferensi antar-simbol (ISI) dari filter tak ideal dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Melanjutkan Subbab 10.A dan menjadi titik tolak analisis rezim daya versus pita di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Salah memasukkan faktor 2 pada N₀W; dengan definisi standar PSD satu-sisi N₀ (atau dua-sisi N₀/2), daya derau total dalam lebar pita W Hz adalah N₀W (bukan 2N₀W atau N₀W/2).</p>
</details>
<details>
<summary><h3>C. Rezim Terbatas Pita vs Rezim Terbatas Daya dan Limit Pita Tak Terbatas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung limit C saat W → ∞ dan membedakan perilaku logaritmik (bandwidth-limited) versus linear (power-limited).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rezim terbatas pita (SNR ≫ 1): C ≈ W·log₂(P/(N₀W)); menggandakan daya P hanya menambah W bit/dtk, sedangkan menggandakan W menaikkan kapasitas hampir dua kali lipat.</li>
<li>Rezim terbatas daya (SNR ≪ 1): dengan ln(1 + x) ≈ x, C ≈ (P / (N₀ ln 2)) bit/dtk (independen dari W!).</li>
<li>Limit lebar pita tak terbatas: lim_{W→∞} W·log₂(1 + P/(N₀W)) = (P / N₀)·log₂ e ≈ 1,4427·(P/N₀) bps.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.3; Proakis &amp; Salehi (2008, Digital Communications, Ed. 5, ISBN 978-0072957167) Bab 6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika lebar pita W diperbesar tanpa batas dengan daya sinyal P tetap, daya derau total N₀W juga membesar sehingga SNR = P/(N₀W) → 0. Meski demikian, jumlah dimensi per detik meningkat dan tepat mengimbangi penurunan SNR: kapasitas tidak meledak ke ∞ maupun runtuh ke 0, melainkan konvergen ke batas asimtotik berhingga C_∞ = P / (N₀ ln 2).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung SNR = P/(N₀W). 2) Jika SNR &gt; 10, sistem berada di rezim terbatas pita (tambah W lebih efektif dari tambah P). 3) Jika SNR &lt; 0,1, sistem di rezim terbatas daya (tambah P menaikkan C secara linear, sedangkan tambah W hampir tidak berguna).</p>
<h4>Contoh &amp; latihan</h4>
<p>Wahana luar angkasa dalam (deep space) dengan P/N₀ = 1000 Hz hanya bisa mencapai kapasitas maksimum asimtotik C_∞ = 1000 / ln(2) ≈ 1442,7 bps bahkan dengan lebar pita tak terhingga. Pada W = 10 kHz (SNR = 0,1), C = 10000·log₂(1,1) ≈ 1375 bps (sudah 95,3% dari batas maksimum!). Latihan: Buktikan lim_{W→∞} W·log₂(1 + P/(N₀W)) = P/(N₀ ln 2) menggunakan deret Taylor atau aturan L'Hôpital.</p>
<h4>Batas Cakupan</h4>
<p>Mengabaikan rugi estimasi kanal non-koheren pada SNR sangat rendah (di kenyataan, menyebar energi ke pita ultra-lebar menuntut sinkronisasi fase yang mahal).</p>
<h4>Keterkaitan</h4>
<p>Mengantar langsung ke kurva efisiensi spektral η terhadap Eb/N0 di Bab 11.</p>
<h4>Kesalahan umum</h4>
<p>Mengira melebarkan pita W tanpa batas dapat menghasilkan kapasitas tak terbatas pada daya P tetap; derau putih N₀W ikut terakumulasi sehingga C mentok di P/(N₀ ln 2).</p>
</details>
<details>
<summary><h3>D. Interpretasi Geometris Sphere-Packing di Rⁿ untuk Kanal AWGN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan batas atas kapasitas AWGN dari rasio volume bola n-dimensi dan menjelaskan fenomena konsentrasi ukuran pada kulit bola.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konsentrasi energi di dimensi tinggi: vektor kata kode berjarak √(nP), vektor derau berjarak √(nN) dan hampir ortogonal terhadap kata kode, sehingga ||Yⁿ|| ≈ √(n(P + N)).</li>
<li>Volume bola n-dimensi berjari-jari r: V_n(r) = c_n · r^n.</li>
<li>Batas maksimum kata kode tak bertumpang tindih: M ≤ V_n(√(n(P+N))) / V_n(√(nN)) = (1 + P/N)^(n/2) = 2^(n·(1/2)·log₂(1+P/N)).</li>
<li>Rujukan: Shannon (1949, Communication in the Presence of Noise, Proc. IRE 37(1):10–21); Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di ruang Rⁿ berdimensi besar, Hukum Bilangan Besar memastikan panjang kuadrat vektor derau (1/n)Σ Z_i² mengumpul rapat di sekitar N dan vektor sinyal-plus-derau di sekitar P + N. Setiap kata kode dikelilingi bola ketidakpastian berjari-jari √(nN); agar dapat dibedakan, bola-bola tersebut harus muat di dalam bola total berjari-jari √(n(P + N)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis jari-jari bola total r_tot = √(n(P + N)) dan bola derau r_noise = √(nN). 2) Ambil rasio volume (r_tot / r_noise)^n. 3) Ambil (1/n)·log₂ untuk mendapatkan (1/2)·log₂(1 + P/N).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk n = 1000 dan SNR = 15, rasio jari-jari adalah √(16) = 4, sehingga perbandingan volume bola 1000-dimensi adalah 4¹⁰⁰⁰ = 2²⁰⁰⁰, memuat maksimal M ≈ 2²⁰⁰⁰ kata kode (laju C = 2,0 bit/penggunaan). Secara mengejutkan, dua vektor acak Gaussian independen di R¹⁰⁰⁰ memiliki kosinus sudut rata-rata hanya ~ 1/√1000 ≈ 0,032 (nyaris tegak lurus!). Latihan: Jelaskan mengapa pada dimensi tinggi, hampir seluruh volume bola jari-jari R berada pada kulit tipis [R(1−ε), R].</p>
<h4>Batas Cakupan</h4>
<p>Argumen geometris bola memberikan intuisi asimtotik; analisis presisi untuk n berhingga membandingkan volume kerucut bola (Shannon 1959).</p>
<h4>Keterkaitan</h4>
<p>Paralel geometris langsung dari Subbab 5.F (bola Hamming pada BSC) untuk ruang kontinu.</p>
<h4>Kesalahan umum</h4>
<p>Membayangkan kata kode terbaik disusun merata di dalam bola interior; pada dimensi tinggi, pembangkitan acak Gaussian otomatis menaruh kata kode di permukaan kulit bola √(nP).</p>
</details>
<details>
<summary><h3>E. Permainan Derau Terburuk (Worst-Case Noise) &amp; Batas Bawah untuk Derau Non-Gaussian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan bahwa pada daya derau tetap N, derau Gaussian adalah yang paling merusak bagi masukan Gaussian, serta menggunakan sinyal Gaussian untuk memperoleh kapasitas terjamin.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Teorema Saddle-Point (Lapidoth / Cover-Thomas): untuk setiap derau aditif Z berdaya E[Z²] = N dan masukan Gaussian X ~ N(0, P), berlaku C(Z) ≥ (1/2)·log₂(1 + P/N).</li>
<li>Konsekuensi desain: jika pengirim mengirim kode Gaussian, maka derau Gaussian N(0, N) adalah musuh terburuk (min-max saddle point).</li>
<li>Sebaliknya, jika derau non-Gaussian diketahui (misal seragam atau impulsif), pengirim dapat melampaui (1/2)·log₂(1 + P/N) dengan dekoder yang sesuai.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.4 (Soal 9.21); Lapidoth (1996, Nearest Neighbor Decoding for Additive Non-Gaussian Noise Channels, IEEE Trans. Inf. Theory 42(5):1520–1529).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam permainan zero-sum antara pengirim (memilih distribusi X dengan E[X²] ≤ P) dan alam/jammer (memilih distribusi derau Z dengan E[Z²] ≤ N), pasangan Gaussian (X*, Z*) membentuk titik pelana (saddle point): bila pengirim tetap menggunakan buku kode Gaussian dan dekoder jarak Euclidean terdekat, laju (1/2)·log₂(1 + P/N) selalu tercapai untuk derau aditif berkorelasi-nol apa pun dengan varians N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kapasitas terjamin dengan rumus AWGN standar (1/2)·log₂(1 + P/N) sebagai batas bawah jika hanya varians derau yang diketahui. 2) Jika PDF derau non-Gaussian f_Z diketahui (misal derau biner ±√N), hitung C_sebenarnya ≥ C_AWGN lewat h(X + Z) − h(Z).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika derau kanal sebenarnya adalah impulsif biner Z ∈ {−1, +1} masing-masing berpeluang 0,5 (varians N = 1), maka h(Z) = −∞ (atau diskrit), sehingga kapasitasnya dengan pengkodean yang tepat jauh melampaui batas AWGN (1/2)·log₂(1 + P). Bahkan bila pengirim memakai kode Gaussian standar dan dekoder jarak terdekat, ia tetap dijamin minimal (1/2)·log₂(1 + P) bit! Latihan: Mengapa derau seragam Uniform(−√3, √3) menghasilkan kapasitas lebih tinggi daripada N(0, 1) pada daya sinyal P yang sama?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan derau tak berkorelasi dengan sinyal dan memiliki momen kedua berhingga N.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi pembahasan entropi maksimum Gaussian (Bab 9.C) dan sifat AWGN (Bab 10.A).</p>
<h4>Kesalahan umum</h4>
<p>Mengira rumus Shannon-Hartley memberi batas atas kapasitas untuk semua jenis derau bervarians N; rumus itu adalah batas bawah (worst-case) di atas semua derau aditif bervarians N.</p>
</details>
</details>
<details>
<summary><h2>Bab 11: Efisiensi Spektral, Eb/N0, dan Batas Shannon −1,59 dB</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan Teorema Shannon-Hartley ke dalam bahasa insinyur sistem komunikasi: efisiensi spektral η = R/W (bps/Hz), energi per bit terhadap kerapatan derau Eb/N0, kurva batas Shannon pada bidang (Eb/N0, η), serta batas fundamental −1,59 dB.</p>
<details>
<summary><h3>A. Definisi Efisiensi Spektral η dan Energi per Bit Eb/N0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengonversi antara SNR (P/(N₀W)) dan Eb/N0 melalui hubungan identitas SNR = η·(Eb/N0).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Efisiensi spektral (bandwidth efficiency): η = R / W dalam satuan bit/detik/Hz (bps/Hz).</li>
<li>Energi per bit informasi: E_b = P / R (Joule/bit), sehingga E_b/N₀ = P / (R·N₀).</li>
<li>Identitas fundamental: P/(N₀W) = (P/(R·N₀))·(R/W) = η · (E_b/N₀).</li>
<li>Rujukan: Proakis &amp; Salehi (2008, Ed. 5) Bab 6; Cover &amp; Thomas (2006, Ed. 2) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Agar perbandingan dua skema modulasi dan pengkodean adil di antara sistem berkecepatan bit berbeda, daya sinyal dinormalisasi terhadap laju bit menjadi energi per bit E_b = P/R. Hubungan SNR = (R/W)·(E_b/N₀) = η·(E_b/N₀) memisahkan anggaran daya (E_b/N₀) dari anggaran spektrum (η).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung η = R / W. 2) Konversi E_b/N₀ dari dB ke linear: 10^((Eb/N0)_dB / 10). 3) Hitung SNR = η · (E_b/N₀), atau sebaliknya (E_b/N₀)_dB = SNR_dB − 10·log₁₀(η).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tautan 5G mengirim R = 120 Mbps pada lebar pita W = 20 MHz, menghasilkan η = 6 bps/Hz. Jika SNR di penerima adalah 20 dB (linear 100), maka E_b/N₀ = 100 / 6 ≈ 16,67 atau 12,22 dB. Sebaliknya, pada sistem ber-η rendah seperti LoRa dengan η = 0,1 bps/Hz dan SNR = −10 dB (linear 0,1), E_b/N₀ = 0,1 / 0,1 = 1 (0 dB). Latihan: Mengapa sistem spread-spectrum bisa bekerja pada SNR negatif (di bawah lantai derau) namun tetap memiliki E_b/N₀ positif (dalam dB)?</p>
<h4>Batas Cakupan</h4>
<p>Definisi E_b di sini mengacu pada bit informasi neto (bukan energi per bit berkode E_c = R_kode·E_b).</p>
<h4>Keterkaitan</h4>
<p>Menjadi jembatan bahasa dari rumus Shannon-Hartley (Bab 10) ke analisis kurva batas (Subbab 11.B–11.C).</p>
<h4>Kesalahan umum</h4>
<p>Tertukar antara E_b/N₀ (energi per bit informasi) dan E_s/N₀ atau E_c/N₀ (energi per simbol atau per bit berkode); pengkodean laju r memenuhi E_c = r·E_b.</p>
</details>
<details>
<summary><h3>B. Kurva Batas Shannon pada Bidang Efisiensi Spektral vs Eb/N0</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan persamaan batas Shannon E_b/N₀ ≥ (2^η − 1)/η serta memplot/membaca daerah tercapai (achievable) vs tak tercapai.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Substitusi R ≤ C ke dalam definisi η: η ≤ log₂(1 + η·(E_b/N₀)).</li>
<li>Inversi aljabar menjadi Batas Shannon: E_b/N₀ ≥ (2^η − 1) / η.</li>
<li>Pembagian bidang: wilayah di atas/kanan kurva (E_b/N₀ &gt; (2^η−1)/η) dapat dicapai; wilayah di bawah/kiri mustahil untuk kode apa pun.</li>
<li>Rujukan: Costello &amp; Forney (2007, Channel Coding: The Road to Channel Capacity, Proc. IEEE 95(6):1150–1177); MacKay (2003) Bab 11.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan menukar variabel P/(N₀W) menjadi η·(E_b/N₀) di dalam rumus Shannon-Hartley, syarat komunikasi andal η ≤ log₂(1 + η·E_b/N₀) dapat dibalik secara eksak menjadi (E_b/N₀)_min(η) = (2^η − 1)/η. Kurva ini naik secara eksponensial terhadap η: setiap kenaikan efisiensi spektral 1 bps/Hz pada η besar menuntut hampir dua kali lipat energi per bit (+3 dB).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan efisiensi spektral target η = R/W (bps/Hz). 2) Hitung (E_b/N₀)_min = (2^η − 1) / η. 3) Ubah ke dB: 10·log₁₀((2^η − 1)/η).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk η = 1 bps/Hz, (E_b/N₀)_min = (2¹ − 1)/1 = 1 = 0,00 dB. Untuk η = 2 bps/Hz, (E_b/N₀)_min = (4 − 1)/2 = 1,5 ≈ 1,76 dB. Untuk η = 4 bps/Hz, (E_b/N₀)_min = (16 − 1)/4 = 3,75 ≈ 5,74 dB. Artinya tidak ada sistem dengan modulasi+kode apa pun di alam semesta yang bisa mengirim 4 bps/Hz secara andal pada AWGN jika E_b/N₀ &lt; 5,74 dB! Latihan: Hitung (E_b/N₀)_min dalam dB untuk η = 6 bps/Hz dan η = 8 bps/Hz.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku untuk kanal AWGN tak berkode-pita-sempit (unconstrained input); kendala modulasi diskrit seperti BPSK/QPSK memperketat batas ini (dibahas di Bab 12).</p>
<h4>Keterkaitan</h4>
<p>Memetakan ruang desain sistem komunikasi sekaligus menetapkan tolok ukur jarak ke Shannon Limit (gap to capacity).</p>
<h4>Kesalahan umum</h4>
<p>Mengira E_b/N₀ = 0 dB adalah batas mutlak komunikasi digital; 0 dB hanyalah batas untuk η = 1 bps/Hz, sedangkan untuk η &lt; 1 bps/Hz batasnya bisa turun hingga −1,59 dB.</p>
</details>
<details>
<summary><h3>C. Penurunan Batas Shannon Ultimate −1,59 dB (η → 0)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan lim_{η→0} (2^η − 1)/η = ln(2) ≈ 0,69315 (−1,5917 dB) beserta interpretasi fisiknya.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Limit asimtotik saat lebar pita W → ∞ (η → 0): lim_{η→0} (2^η − 1)/η = ln(2) ≈ 0,693147.</li>
<li>Konversi ke desibel: 10·log₁₀(ln 2) ≈ −1,5917 dB.</li>
<li>Kesetaraan dengan Subbab 10.C: C_∞ = P/(N₀ ln 2) berarti energi minimum per bit adalah P/C_∞ = N₀ ln 2.</li>
<li>Rujukan: Shannon (1949, Communication in the Presence of Noise, Proc. IRE 37(1):10–21); Costello &amp; Forney (2007, Proc. IEEE 95(6):1150–1177).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Menggunakan ekspansi deret Maclaurin 2^η = e^(η ln 2) = 1 + η ln(2) + O(η²), diperoleh lim_{η→0} (2^η − 1)/η = ln(2) ≈ 0,69315. Nilai ini setara dengan −1,5917 dB dan merupakan batas bawah energi-per-bit mutlak di kanal AWGN bahkan bila pengirim diberi lebar pita tak terbatas.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tulis 2^η = exp(η·ln 2). 2) Ambil suku orde pertama untuk η → 0: (exp(η·ln 2) − 1)/η → ln 2. 3) Hitung 10·log₁₀(0,693147) = −1,5917 dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem komunikasi satelit ruang angkasa dalam yang memakai kode laju sangat rendah (misal kode Turbo/LDPC laju 1/6 atau kode Hadamard ortogonal), desainer berusaha mendekati −1,59 dB; kode Turbo klasik mencapai BER 10⁻⁵ di sekitar +0,7 dB (gap ~2,3 dB dari −1,59 dB karena masih beroperasi di η = 1/2, bukan η → 0), sedangkan kode Hadamard-LDPC ultra-rendah laju bisa menyentuh −1,2 dB. Latihan: Jika η = 0,1 bps/Hz, berapakah penalti energi per bit relatif terhadap −1,5917 dB?</p>
<h4>Batas Cakupan</h4>
<p>Batas −1,59 dB berlaku khusus untuk derau AWGN dengan deteksi koheren dan masukan tak terbatas; komunikasi optik foton atau kanal non-koheren memiliki batas energi berbeda.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan batas lebar pita tak terbatas (10.C) dengan grafik efisiensi spektral (11.B).</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan E_b/N₀ kode ber-laju R = 1/2 (η = 1 bps/Hz) secara langsung terhadap −1,59 dB dan mengklaim 'masih jauh 1,59 dB'; pada η = 1 batas sejatinya adalah 0 dB, bukan −1,59 dB!</p>
</details>
<details>
<summary><h3>D. Trade-off Daya vs Bandwidth dan Kurva Waterfall pada Kode Nyata</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca grafik BER/FER terhadap Eb/N0 (kurva waterfall dan error floor) dan menghitung selisih jarak terhadap batas Shannon (coding gain &amp; gap to capacity).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Anatomi kurva kinerja kode: wilayah waterfall (peluruhan curam mendekati ambang kode) dan wilayah error floor (pelandaian pada SNR tinggi akibat kata kode bobot rendah).</li>
<li>Pengertian Coding Gain: selisih E_b/N₀ (dB) yang dihemat dibanding transmisi uncoded BPSK pada BER target (misal 10⁻⁵ membutuhkan ~9,6 dB tanpa kode).</li>
<li>Gap to Shannon Limit: jarak dalam dB antara (E_b/N₀)_kode pada FER/BER target terhadap (E_b/N₀)_min(η).</li>
<li>Rujukan: Lin &amp; Costello (2004, Ed. 2) Bab 1 &amp; Bab 17; Costello &amp; Forney (2007, Proc. IEEE 95(6):1150–1177).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan sistem uncoded BPSK yang kurva BER-nya melandai lambat (butuh 9,6 dB untuk BER 10⁻⁵ dan 10,5 dB untuk 10⁻⁶), kode modern berpanjang blok besar memunculkan tebing curam (waterfall) tepat di kanan batas Shannon untuk efisiensi spektral η yang bersangkutan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung η kode: untuk modulasi M-QAM dan laju kode r, η = r·log₂ M (dengan pulsa Nyquist ideal). 2) Hitung batas Shannon (E_b/N₀)_min(η). 3) Kurangkan (E_b/N₀)_terukur − (E_b/N₀)_min untuk mendapatkan gap to capacity (dB).</p>
<h4>Contoh &amp; latihan</h4>
<p>Transmisi BPSK uncoded (η = 1) butuh E_b/N₀ ≈ 9,59 dB untuk BER = 10⁻⁵. Kode LDPC laju 1/2 panjang n = 64.800 (DVB-S2) dengan QPSK juga memiliki η = 2 × 0,5 = 1 bps/Hz dan mencapai FER = 10⁻⁵ di E_b/N₀ ≈ 0,8 dB: coding gain sebesar 8,8 dB dan gap ke batas Shannon (0,00 dB) hanya 0,8 dB! Latihan: Jika QPSK laju 3/4 (η = 1,5 bps/Hz) mencapai target pada E_b/N₀ = 2,1 dB, berapakah gap to capacity-nya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi kurva BER/FER sistem; teknik perancangan graf LDPC untuk menekan error floor dibahas pada buku kode aljabar/iteratif.</p>
<h4>Keterkaitan</h4>
<p>Menyiapkan analisis kapasitas modulasi diskrit di Bab 12.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur coding gain tanpa menjaga η (efisiensi spektral) atau laju informasi konstan; membandingkan QPSK laju 1/2 (η = 1) dengan uncoded BPSK (η = 1) adil, tetapi tidak dengan 16-QAM tanpa menyesuaikan η.</p>
</details>
<details>
<summary><h3>E. Penyusunan Link Budget RF dengan Batas Shannon sebagai Tolok Ukur</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung margin tautan (link margin) terhadap batas Shannon dari parameter EIRP, rugi lintasan bebas (FSPL), G/T penerima, dan laju bit target.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Persamaan dasar Link Budget dalam dB: (E_b/N₀)_terima = EIRP − L_path + (G/T)_rx − k_B(dBW/K/Hz) − 10·log₁₀(R_b), dengan konstanta Boltzmann 10·log₁₀(k_B) ≈ −228,6 dBW/K/Hz.</li>
<li>Perhitungan Margin terhadap Batas Shannon: Margin_Shannon = (E_b/N₀)_terima − (E_b/N₀)_min(η) − Rugi_Implementasi.</li>
<li>Validasi kelayakan fisik: bila Margin_Shannon &lt; 0 dB, tidak ada kode yang dapat menyelamatkan tautan tanpa menambah daya, antena, atau menurunkan laju.</li>
<li>Rujukan: Sklar (2021, Digital Communications: Fundamentals and Applications, Ed. 3, ISBN 978-0134588568) Bab 5; Proakis &amp; Salehi (2008) Bab 6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dalam rekayasa sistem RF/satelit, perhitungan link budget menjumlahkan penguatan pemancar (EIRP) dan kepekaan penerima (G/T), lalu menguranginya dengan rugi lintasan ruang bebas (FSPL), redaman atmosfer, dan kerapatan daya derau termal k_B·T·R_b untuk menghasilkan (E_b/N₀)_terima. Membandingkannya dengan (E_b/N₀)_min(η) memberi batas atas mutlak sebelum memilih skema modulasi dan pengkodean.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung C/N₀ = EIRP − L_tot + (G/T) + 228,6 dB-Hz. 2) Hitung (E_b/N₀)_terima = C/N₀ − 10·log₁₀(R_b). 3) Hitung η = R_b / W dan (E_b/N₀)_min(η). 4) Tentukan selisih margin fisik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah satelit memiliki C/N₀ = 70 dB-Hz dan harus mengirim R_b = 10 Mbps (10·log₁₀(10⁷) = 70 dB-Hz) di pita W = 5 MHz (η = 2 bps/Hz). Diperoleh (E_b/N₀)_terima = 70 − 70 = 0,0 dB. Karena batas Shannon untuk η = 2 bps/Hz adalah +1,76 dB, margin Shannon bernilai −1,76 dB: tautan ini mustahil secara fisika informasi! Agar layak dengan margin SNR +2 dB pada W = 5 MHz (SNR = 2 diturunkan oleh margin 2 dB menjadi 2/10^{0,2} ≈ 1,262), laju maksimum adalah 5·log₂(1 + 1,262) ≈ 5,89 Mbps (atau bila diturunkan ke R_b = 4,2 Mbps dengan η = 0,84 bps/Hz, batas Shannon turun ke −0,27 dB sehingga (E_b/N₀)_terima = 3,77 dB memberi margin ~4,04 dB). Latihan: Hitung laju maksimum teoretis (margin 0 dB) jika C/N₀ = 70 dB-Hz dan W = 5 MHz (kunci: C = 5·log₂(1 + 2) ≈ 7,92 Mbps).</p>
<h4>Batas Cakupan</h4>
<p>Menggunakan model kanal AWGN ruang bebas tanpa fading multipath; fading dan outage dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Mengaplikasikan seluruh Bab 10–11 ke perhitungan rekayasa konkret.</p>
<h4>Kesalahan umum</h4>
<p>Melupakan faktor −228,6 dBW/K/Hz atau membagi C/N₀ dengan lebar pita W alih-alih laju bit R_b saat mencari E_b/N₀.</p>
</details>
</details>
<details>
<summary><h2>Bab 12: Kapasitas Kanal Modulasi Diskrit (BI-AWGN, M-PSK, M-QAM) dan Shaping</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori Shannon murni (yang mengasumsikan masukan kontinu Gaussian) dengan dunia nyata yang memancarkan konstelasi berhingga seperti BPSK, QPSK, M-PSK, dan M-QAM—termasuk perbandingan Hard vs Soft Decision dan Constellation Shaping.</p>
<details>
<summary><h3>A. Kanal BI-AWGN (Binary-Input AWGN): Kapasitas Masukan Biner pada Derau Gaussian</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan ekspresi integral kapasitas BI-AWGN C_BI-AWGN(E_s/N₀) serta membandingkannya dengan kapasitas AWGN tak terbatas pada SNR rendah vs tinggi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model BI-AWGN: X ∈ {−√P, +√P} seragam, Y = X + Z dengan Z ~ N(0, N) dan SNR = P/N = 2·E_s/N₀ (untuk kanal nyata).</li>
<li>Rumus kapasitas BI-AWGN: C_BI(SNR) = 1 − ∫_{−∞}^{∞} φ(z − √SNR)·log₂(1 + exp(−2·z·√SNR)) dz (atau via integral Monte Carlo/Gauss-Hermite).</li>
<li>Perilaku asimtotik: pada SNR → 0, C_BI ≈ (SNR / (2 ln 2)) menempel rapat ke kapasitas AWGN; pada SNR → ∞, C_BI jenuh pada 1 bit/simbol.</li>
<li>Rujukan: MacKay (2003) Bab 11; Richardson &amp; Urbanke (2008, Modern Coding Theory, ISBN 978-0521852296) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengirim praktis jarang memancarkan amplitudo kontinu Gaussian; ia memancarkan titik konstelasi diskrit seperti BPSK (±A). Oleh simetri, distribusi masukan optimal BI-AWGN adalah seragam P(X = +A) = P(X = −A) = 0,5. Kapasitasnya I(X; Y) = h(Y) − h(Z) harus dievaluasi secara numerik karena Y merupakan campuran dua distribusi Gaussian.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan rasio amplitudo-terhadap-derau a = √SNR = √(2·E_s/N₀) untuk kanal riil. 2) Evaluasi C_BI = 1 − E_Z[log₂(1 + exp(−2a(a + Z)))] dengan Z ~ N(0, 1). 3) Bandingkan dengan batas AWGN (1/2)·log₂(1 + SNR).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada SNR = 1 (0 dB), kapasitas AWGN kontinu adalah (1/2)·log₂(2) = 0,5000 bit/penggunaan, sedangkan kapasitas BI-AWGN BPSK adalah C_BI ≈ 0,4858 bit/penggunaan (hanya rugi 2,8%). Namun pada SNR = 15 (11,76 dB), AWGN memberi 2,0000 bit, sedangkan BPSK mentok di 0,9999 bit karena plafon 1 bit per simbol biner! Latihan: Tunjukkan bahwa untuk E_s/N₀ sangat kecil, deret Taylor C_BI cocok hingga orde pertama dengan kapasitas AWGN, sehingga batas −1,59 dB tetap bisa dicapai dengan BPSK!</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan sinkronisasi fase koheren sempurna dan tanpa pemudaran kanal.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Bab 10 (AWGN kontinu) dan mengantar perbandingan keputusan keras vs lunak di Subbab 12.B.</p>
<h4>Kesalahan umum</h4>
<p>Mengira BPSK tidak bisa mendekati batas −1,59 dB; di rezim SNR sangat rendah (η → 0), rugi dari konstelasi biner lenyap sehingga BPSK ber-laju rendah tetap mendekati −1,59 dB.</p>
</details>
<details>
<summary><h3>B. Hard-Decision vs Soft-Decision Decoding: Rugi Kapasitas ~2 dB</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kapasitas BSC hasil keputusan keras p_hard = Q(√(2·E_s/N₀)) dan membuktikan selisih penalti daya ~2 dB dibanding BI-AWGN lunak pada SNR rendah.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kuantisasi keputusan keras (Hard Decision): penerima memutus Ŷ = sign(Y), mereduksi kanal BI-AWGN menjadi BSC dengan p = Q(√SNR).</li>
<li>Kapasitas Hard Decision: C_hard = 1 − H₂(Q(√SNR)) ≤ C_BI-AWGN.</li>
<li>Penalti asimtotik di SNR → 0: Q(x) ≈ 0,5 − x/√(2π) dan H₂(0,5 − δ) ≈ 1 − 2δ²/ln 2 memberi rasio C_hard / C_BI → 2/π ≈ 0,6366, setara rugi energi 10·log₁₀(π/2) ≈ 1,96 dB!</li>
<li>Rujukan: Proakis &amp; Salehi (2008, Ed. 5) Bab 7; Lin &amp; Costello (2004, Ed. 2) Bab 1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Membuang besarnya amplitudo sinyal Y dan hanya menyimpan tandanya (+/−) adalah pemrosesan tak-inversibel yang membuang informasi sesuai Ketaksamaan Pengolahan Data. Di rezim laju rendah-menengah, keputusan keras mengorbankan sekitar 2 dB daya pemancar (π/2 = 1,96 dB di limit SNR → 0), sedangkan di SNR tinggi selisihnya menyusut.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung probabilitas kesalahan bit mentah p = Q(√(2·E_s/N₀)) untuk BPSK atau QPSK. 2) Hitung C_hard = 1 − H₂(p). 3) Bandingkan dengan C_BI-AWGN pada E_s/N₀ yang sama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BPSK dengan E_s/N₀ = 0 dB (yakni E_s/N₀ = 1, sehingga p = Q(√(2·E_s/N₀)) = Q(√2) ≈ 0,07865), kapasitas keputusan kerasnya C_BSC(0,07865) = 1 − H₂(0,07865) ≈ 0,60260 bit/simbol, sedangkan kapasitas lunak BI-AWGN pada E_s/N₀ = 0 dB adalah ≈ 0,721 bit/simbol! Dengan LLR lunak (4–6 bit ADC), hampir seluruh 1,96 dB dapat diselamatkan. Latihan: Buktikan penurunan rasio 2/π saat SNR → 0 menggunakan ekspansi Q(√SNR) ≈ 1/2 − √(SNR/(2π)).</p>
<h4>Batas Cakupan</h4>
<p>Membahas kuantisasi biner 1-bit vs presisi tak terbatas; kuantisasi 3-bit atau 4-bit LLR praktis berada di antara keduanya (biasanya rugi &lt; 0,2 dB).</p>
<h4>Keterkaitan</h4>
<p>Menjadi alasan utama mengapa dekoder modern (LDPC, Turbo, Polar di Bab 14) wajib menerima input lunak (LLR).</p>
<h4>Kesalahan umum</h4>
<p>Menghitung kapasitas sistem komunikasi berkode modern dengan memasukkan BER uncoded Q(√(2·E_s/N₀)) ke rumus 1 − H₂(p); rumus itu hanya berlaku jika dekoder memakai hard-decision.</p>
</details>
<details>
<summary><h3>C. Kapasitas Modulasi Tingkat Tinggi: M-PSK dan M-QAM (BICM vs CM)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan kapasitas CM terhadap kapasitas BICM (penjumlahan kapasitas sub-kanal bit paralel) untuk konstelasi M-QAM.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kapasitas CM (Coded Modulation): C_CM = I(X; Y) dengan X seragam pada konstelasi kompleks ukuran M, dibatasi log₂ M.</li>
<li>Kapasitas BICM (Bit-Interleaved CM): memetakan m = log₂ M bit b₁, ..., b_m secara independen dengan Gray labeling sehingga C_BICM = Σ_{j=1}^m I(B_j; Y).</li>
<li>Ketaksamaan dasar: C_BICM ≤ C_CM ≤ log₂(1 + SNR), dengan celah antara C_BICM dan C_CM sangat kecil (sering &lt; 0,1 dB) bila menggunakan pemetaan Gray.</li>
<li>Rujukan: Caire, Taricco &amp; Biglieri (1998, Bit-Interleaved Coded Modulation, IEEE Trans. Inf. Theory 44(3):927–946); Ungerboeck (1982, IEEE Trans. Inf. Theory 28(1):55–67).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Untuk mengirim lebih dari 2 bit/simbol kompleks, pemancar memakai konstelasi 16-QAM atau 64-QAM. Secara teoretis, Coded Modulation (CM) langsung menghitung I(X; Y) atas simbol 2-D, sedangkan arsitektur industri dominan BICM memisahkan satu kode biner tunggal yang diinterleave ke m posisi bit paralel. Dengan pemetaan Gray, rugi kapasitas BICM terhadap CM nyaris terhapus di wilayah operasi normal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih konstelasi ukuran M = 2^m (misal 16-QAM, m = 4). 2) Untuk desain tautan pada target η, pilih M sehingga m = log₂ M &gt; η dengan laju kode r = η/m di rentang [0,4; 0,9]. 3) Evaluasi C_CM dan C_BICM pada SNR operasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada SNR = 12 dB (linear 15,85), kapasitas AWGN kompleks adalah log₂(16,85) ≈ 4,07 bit/simbol. Kapasitas QPSK (M=4) mentok di 2,0 bit/simbol (tidak cukup), 16-QAM mencapai C_CM ≈ 3,65 bit/simbol, dan 64-QAM mendekati 4,00 bit/simbol (masih ada selisih ~1,53 dB dari batas AWGN kontinu akibat bentuk bujur sangkar seragam!). Latihan: Mengapa 16-QAM tidak pernah dipakai dengan laju kode r = 1/6 (efisiensi η = 0,67 bps/Hz), alih-alih QPSK laju 1/3?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas kapasitas teoretis konstelasi M-ary pada AWGN; struktur trellis/interleaver praktis dibahas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Mengantar langsung kepada isu celah 1,53 dB pada Subbab 12.D dan arsitektur TCM/BICM di Bab 15.</p>
<h4>Kesalahan umum</h4>
<p>Memilih ukuran konstelasi M hanya berdasarkan log₂ M tanpa memikirkan shaping loss atau sensitivitas BICM non-Gray pada SNR rendah.</p>
</details>
<details>
<summary><h3>D. Celah Shaping 1,53 dB dan Probabilistic Constellation Shaping (PCS)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan shaping loss (πe/6 ≈ 1,53 dB) dari perbandingan entropi seragam vs Gaussian serta menjelaskan mekanisme PCS berbasis distribusi Maxwell-Boltzmann.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Shaping loss asimtotik pada dimensi tinggi: perbandingan daya sinyal seragam (persegi/kubus) vs sinyal Gaussian pada volume entropi yang sama adalah πe/6 ≈ 1,4232 = 1,533 dB.</li>
<li>Geometric Shaping (GS): menggeser koordinat titik konstelasi agar padat di tengah, jarang di tepi (tidak ramah implementasi QAM reguler).</li>
<li>Probabilistic Constellation Shaping (PCS): mempertahankan kisi M-QAM reguler namun memberi probabilitas lebih tinggi pada titik berenergi rendah menurut distribusi Maxwell-Boltzmann p(x) ∝ exp(−λ|x|²).</li>
<li>Rujukan: Forney &amp; Wei (1989, Multidimensional Constellations I, IEEE JSAC 7(6):877–892); Böcherer, Steiner &amp; Schulte (2015, Bandwidth Efficient and Rate-Matched Low-Density Parity-Check Coded Modulation, IEEE Trans. Commun. 63(12):4651–4665).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Konstelasi M-QAM standar memancarkan semua titik persegi dengan peluang sama, ekuivalen dengan distribusi seragam di bujur sangkar. Karena distribusi optimal AWGN adalah Gaussian (bulat memadat di pusat), distribusi seragam pada SNR tinggi menderita kerugian daya sebesar πe/6 (10·log₁₀(πe/6) ≈ 1,533 dB). Teknologi PCS (dipakai di serat optik koheren 400G/800G) menutup celah ini memakai Distribution Matcher (CCDM) + kode LDPC sistematis.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung entropi diferensial Uniform(−a, a) untuk varians σ² = a²/3: h_U = log₂(2√3·σ). 2) Bandingkan dengan h_G = (1/2)log₂(2πeσ²). 3) Selisih 2^(2(h_G − h_U)) = 2πe / 12 = πe / 6 ≈ 1,533 dB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 64-QAM standar (seragam), setiap titik dipilih berpeluang 1/64 sehingga laju maksimal 6 bit/simbol pada daya rata-rata E_s = 42 (untuk koordinat ±1, ±3, ±5, ±7). Dengan PCS Maxwell-Boltzmann agar entropi H(X) = 5,0 bit/simbol, titik terdalam (±1, ±1) dikirim jauh lebih sering daripada titik sudut (±7, ±7), menghemat daya rata-rata lebih dari 1 dB dibanding 32/64-QAM seragam pada efisiensi spektral yang sama! Latihan: Mengapa skema PAS (Probabilistic Amplitude Shaping) meletakkan bit paritas LDPC pada bit tanda (sign bits) yang tetap berpeluang 50:50?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip informasi-teoretis shaping loss dan distribusi Maxwell-Boltzmann; algoritma rinci Constant Composition Distribution Matcher (CCDM) berada di luar lingkup bab ini.</p>
<h4>Keterkaitan</h4>
<p>Menutup kesenjangan antara teori AWGN kontinu (Bab 10) dan konstelasi persegi dunia nyata (Bab 12.C).</p>
<h4>Kesalahan umum</h4>
<p>Mencampuradukkan coding gain (dari koreksi galat antar-simbol) dengan shaping gain (dari pembentukan distribusi amplitudo hingga maks 1,53 dB); keduanya saling aditif.</p>
</details>
<details>
<summary><h3>E. Pemilihan Skema Modulasi dan Pengkodean Adaptif (AMC) Berbasis Kapasitas</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang logika pemilihan MCS (kombinasi konstelasi M dan laju kode r) dari kurva kapasitas BI-AWGN/BICM serta menghitung throughput efektif.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi MCS: pasangan (M-QAM, r) dengan efisiensi spektral nominal η = r·log₂ M.</li>
<li>Aturan pemetaan SNR ke MCS: pilih MCS tertinggi yang memenuhi target BLER (misal ≤ 10%) dengan mempertimbangkan celah implementasi Δ_gap (1–3 dB).</li>
<li>Throughput efektif dengan retransmisi HARQ: T_eff = η · (1 − BLER) · W.</li>
<li>Rujukan: Goldsmith (2005, Wireless Communications, ISBN 978-0521837163) Bab 9; 3GPP TS 38.214 (NR Physical Layer Procedures for Data).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Alih-alih mengunci satu modulasi dan satu laju kode untuk semua jarak, pemancar adaptif (AMC) mengukur kualitas kanal (CQI/SNR) dari penerima lalu memilih indeks MCS yang paling dekat di bawah kurva kapasitas BICM setelah dikurangi margin implementasi kode berhingga.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ukur SNR efektif pada pita W. 2) Cari seluruh MCS yang ambang SNR-nya (termasuk margin Δ_gap) ≤ SNR_terukur. 3) Pilih MCS dengan η = r·log₂ M terbesar dan hitung T_eff = W·η·(1 − BLER).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada Wi-Fi 802.11 (lebar pita efektif sub-carrier setara W = 18 MHz) dengan SNR = 18 dB: QPSK 3/4 (η = 1,5) memberi 27 Mbps terlalu lambat; 16-QAM 3/4 (η = 3,0, butuh ~13 dB) memberi 54 Mbps aman dengan margin 5 dB; 64-QAM 5/6 (η = 5,0, butuh ~20 dB) gagal dengan BLER tinggi. Sistem memilih 16-QAM 3/4 atau 64-QAM 2/3 (η = 4,0, butuh ~17 dB → 72 Mbps). Latihan: Jika 64-QAM 3/4 (η = 4,5) memiliki BLER = 0,25 sedangkan 64-QAM 2/3 (η = 4,0) memiliki BLER = 0,02 pada SNR tertentu, mana yang menghasilkan throughput efektif lebih tinggi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip AMC berbasis kapasitas kanal statis per blok; adaptasi laju dan daya bersama di kanal fading dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori kapasitas konstelasi diskrit (12.A–12.D) ke pengoperasian tautan nirkabel nyata.</p>
<h4>Kesalahan umum</h4>
<p>Memilih MCS hanya berdasarkan BER mentah tanpa memperhitungkan retransmisi HARQ; terkadang beroperasi pada BLER awal 10% lalu mengandalkan penggabungan lunak HARQ menghasilkan throughput neto lebih tinggi daripada BLER 0,1%.</p>
</details>
</details>
<details>
<summary><h2>Bab 13: Kanal Gaussian Paralel, Derau Berwarna, dan Algoritma Water-Filling</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kapasitas AWGN tunggal ke kumpulan K kanal paralel independen dengan anggaran daya total P, menurunkan algoritma water-filling lewat syarat KKT, dan menerapkannya pada kanal berderau berwarna serta kanal ISI/OFDM.</p>
<details>
<summary><h3>A. Model K Kanal Gaussian Paralel dan Optimasi KKT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merumuskan masalah optimasi cembung Σ (1/2)·log₂(1 + P_i/N_i) dengan kendala Σ P_i ≤ P, P_i ≥ 0, dan menurunkan syarat KKT.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model kanal: Y_i = X_i + Z_i dengan Z_i ~ N(0, N_i) independen dan Σ_{i=1}^K P_i ≤ P, P_i ≥ 0.</li>
<li>Lagrangian L(P₁,...,P_K, ν) = Σ (1/2)·ln(1 + P_i/N_i) − λ(Σ P_i − P) + Σ μ_i·P_i.</li>
<li>Syarat KKT: P_i = (ν − N_i)^+ = max(0, ν − N_i), dengan ketinggian air ν ditentukan oleh Σ (ν − N_i)^+ = P.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.4; Gallager (1968) Bab 7 §7.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena fungsi logaritma cekung, mengalokasikan daya lebih besar ke sub-kanal yang berderau rendah menghasilkan imbal hasil informasi per Watt lebih tinggi hingga turunan marjinal 1/(N_i + P_i) sama di semua kanal aktif. Kanal yang deraunya melebihi permukaan air ν tidak diberi daya sama sekali (P_i = 0).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Susun N₁ ≤ N₂ ≤ ... ≤ N_K. 2) Tulis P_i(ν) = max(0, ν − N_i). 3) Cari ν* sedemikian hingga Σ P_i(ν*) = P.</p>
<h4>Contoh &amp; latihan</h4>
<p>Tiga kanal paralel dengan N = [1, 2, 5] dan anggaran daya total P = 4: jika semua aktif, ν = (4 + 1 + 2 + 5)/3 = 4, menghasilkan P₃ = 4 − 5 = −1 (tidak sah!). Matikan kanal 3 (P₃ = 0), hitung ulang untuk dua kanal pertama: ν = (4 + 1 + 2)/2 = 3,5. Maka P₁ = 2,5, P₂ = 1,5, P₃ = 0, dan C_tot = (1/2)[log₂(1+2,5) + log₂(1+0,75)] ≈ 1,30735 bit/penggunaan. Latihan: Bandingkan kapasitas ini dengan pembagian daya rata P_i = 4/3.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan seluruh K sub-kanal berderau independen tanpa interferensi silang (crosstalk); kanal dengan matriks penguatan umum dibahas via SVD di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Memperluas AWGN tunggal (Bab 10) ke alokasi spektral dan membentuk fondasi MIMO SVD (Bab 16).</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan solusi aljabar ν menghasilkan P_i negatif pada kanal terburuk lalu langsung memotongnya tanpa menghitung ulang ν untuk kanal tersisa.</p>
</details>
<details>
<summary><h3>B. Algoritma Eksak Water-Filling (Iterative Water-Filling)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengimplementasikan algoritma pengurutan water-filling dalam kompleksitas O(K log K) untuk sembarang vektor derau N₁, ..., N_K.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Langkah 1: Urutkan indeks sehingga N₁ ≤ N₂ ≤ ... ≤ N_K.</li>
<li>Langkah 2: Uji jumlah kanal aktif k = K turun ke 1 dengan kandidat ν_k = (P + Σ_{i=1}^k N_i)/k hingga ν_k &gt; N_k.</li>
<li>Interpretasi bejana berundak: dasar bejana setinggi N_i diisi volume air total P.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.4; Boyd &amp; Vandenberghe (2004, Convex Optimization, ISBN 978-0521833783) Bab 5 §5.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena jumlah kanal aktif k bersifat diskrit dari 1 hingga K setelah derau diurutkan naik, kandidat permukaan air ν_k = (P + Σ_{i=1}^k N_i)/k dapat diuji secara eksak. Nilai k terbesar yang memenuhi ν_k &gt; N_k menghasilkan solusi KKT tunggal yang unik.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Urutkan N_i menaik. 2) Hitung jumlah kumulatif S_k = Σ_{i=1}^k N_i. 3) Cari k terbesar dengan (P + S_k)/k &gt; N_k. 4) Tetapkan P_i = ν_k − N_i untuk i ≤ k dan 0 untuk i &gt; k.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk K = 4 dengan N = [0,5; 1,5; 4,0; 6,0] dan P = 3: uji k = 4 memberi ν₄ = (3 + 12)/4 = 3,75 &lt; 6,0 (gagal); uji k = 3 memberi ν₃ = (3 + 6)/3 = 3,0 &lt; 4,0 (gagal); uji k = 2 memberi ν₂ = (3 + 2)/2 = 2,5 &gt; 1,5 (lolos!). Jadi P = [2,0; 1,0; 0; 0]. Latihan: Pada SNR sangat tinggi (P ≫ Σ N_i), ke bentuk apa alokasi water-filling konvergen?</p>
<h4>Batas Cakupan</h4>
<p>Membahas water-filling satu pengguna dengan daya total P; untuk multi-pengguna terdistribusi (game theory), lihat Iterative Water-Filling pada literatur DSL.</p>
<h4>Keterkaitan</h4>
<p>Menyediakan algoritma hitung langsung bagi Subbab 13.A dan 13.C.</p>
<h4>Kesalahan umum</h4>
<p>Mengira pada SNR rendah water-filling membagi daya rata; saat P → 0, seluruh daya justru dipusatkan hanya ke satu kanal terbaik (N₁) saja.</p>
</details>
<details>
<summary><h3>C. Kanal Derau Berwarna (Colored Gaussian Noise) dan Water-Filling Spektral</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan rumus water-filling spektral C = ∫ max(0, (1/2)log₂(ν / S_Z(f))) df dengan kendala ∫ max(0, ν − S_Z(f)) df = P.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Diagonalisasi blok berderau K_Z = Q·Λ·Qᵀ mengubah derau berkorelasi menjadi n kanal paralel independen dengan varians λ_i.</li>
<li>Limit waktu-kontinu (Teorema Szegő): nilai eigen λ_i berkonvergensi ke kerapatan spektral daya derau S_Z(f).</li>
<li>Rumus kapasitas spektral: C = ∫_{B} (1/2)·log₂(max(1, ν / S_Z(f))) df dalam bit/detik.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 9 §9.5; Gallager (1968) Bab 8 §8.5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika derau aditif memiliki korelasi waktu (derau berwarna dengan PSD S_Z(f) tidak datar), transformasi Karhunen-Loève atau DFT pada blok panjang memisahkan spektrum menjadi pita-pita frekuensi sempit independen. Kapasitas dimaksimalkan dengan menuangkan daya sinyal S_X(f) = max(0, ν − S_Z(f)) sehingga PSD sinyal-plus-derau bernilai datar ν di seluruh pita aktif.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan PSD derau S_Z(f) pada pita [−W, W]. 2) Tetapkan spektrum sinyal S_X(f) = (ν − S_Z(f))^+. 3) Integralkan S_X(f) terhadap f agar sama dengan P untuk menemukan ν, lalu hitung integral kapasitas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika derau di pita [0, 10 MHz] berbentuk tangga: S_Z(f) = 1 untuk f ∈ [0, 5 MHz] dan S_Z(f) = 4 untuk f ∈ [5, 10 MHz], dengan daya total P = 10. Karena 10 &lt; 5×(4−1) = 15, seluruh daya dituangkan ke pita pertama [0, 5 MHz] setinggi S_X(f) = 2 (ν = 3 &lt; 4), sehingga pita atas tidak dipakai! Latihan: Hitung kapasitas total dalam bps pada contoh tangga tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan stasioneritas derau dan panjang blok cukup besar agar efek tepi Toeplitz-ke-Circulant dapat diabaikan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan alokasi daya diskrit (13.A–B) dengan pemrosesan sinyal pita lebar (13.D).</p>
<h4>Kesalahan umum</h4>
<p>Lupa memperhitungkan faktor 1/2 (dua-sisi vs satu-sisi spektrum) saat mengintegralkan PSD S_Z(f) terhadap frekuensi f dalam Hz.</p>
</details>
<details>
<summary><h3>D. Kanal dengan Inter-Symbol Interference (ISI) dan Dekomposisi OFDM</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan ekuivalensi kanal ISI linier Y = H·X + Z dengan OFDM sehingga tiap sub-carrier memiliki SNR efektif |H_k|²·P_k / N₀.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model kanal ISI diskrit: y[n] = Σ_{l=0}^{L−1} h[l]·x[n − l] + z[n].</li>
<li>Penyisipan Cyclic Prefix (CP) sepanjang ≥ L − 1 mengubah konvolusi linier menjadi konvolusi sirkular, sehingga matriks kanal H menjadi sirkulan.</li>
<li>Diagonalisasi sirkulan lewat DFT: H = F*·diag(H_0, ..., H_{K−1})·F, menghasilkan K sub-kanal skalar Y_k = H_k·X_k + Z_k dengan derau efektif N_eff,k = N₀/|H_k|².</li>
<li>Rujukan: Goldsmith (2005) Bab 12; Tse &amp; Viswanath (2005, Fundamentals of Wireless Communication, ISBN 978-0521845274) Bab 3 §3.4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada kanal selektif frekuensi (kabel tembaga DSL atau nirkabel multipath), simbol saling bertabrakan (ISI). Dengan menambahkan Cyclic Prefix sepanjang memori kanal dan menerapkan IDFT di pemancar serta DFT di penerima (arsitektur OFDM/DMT), kanal ISI terpecah menjadi K sub-carrier ortogonal dengan tingkat derau ternormalisasi N₀/|H_k|², sehingga water-filling langsung berlaku.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung respons frekuensi H_k = DFT(h)[k]. 2) Hitung derau ekuivalen N_eff,k = N₀ / |H_k|². 3) Terapkan algoritma water-filling pada {N_eff,k}. 4) Kalikan kapasitas total dengan faktor efisiensi CP: K/(K + L_CP).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah kanal dua-tap h = [0,8; 0,6] diproses dengan OFDM K = 64 dan L_CP = 1 (penalti CP = 64/65 ≈ 0,9846). Di frekuensi DC (k = 0), |H₀|² = 1,4² = 1,96 (penguatan bagus), sedangkan di frekuensi Nyquist (k = 32), |H₃₂|² = 0,2² = 0,04 (redaman 25× lebih parah!). Water-filling mengalokasikan daya dan bit terbanyak ke sekitar k = 0 dan mematikan sekitar k = 32. Latihan: Jelaskan mengapa ukuran FFT K jauh lebih besar daripada L_CP membuat penalti efisiensi spektral CP mendekati nol.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip informasi-teoretis OFDM dan efisiensi CP; isu PAPR (Peak-to-Average Power Ratio) dan sinkronisasi frekuensi merupakan topik teknik RF.</p>
<h4>Keterkaitan</h4>
<p>Menjadi aplikasi industri terbesar dari water-filling (Wi-Fi, 4G/5G, ADSL/VDSL).</p>
<h4>Kesalahan umum</h4>
<p>Mengira OFDM menghilangkan ISI tanpa biaya apa pun; Cyclic Prefix memakan energi dan waktu sebesar L_CP/(K + L_CP) dan harus dihitung dalam kapasitas neto.</p>
</details>
<details>
<summary><h3>E. Water-Filling vs Inversi Kanal (Channel Inversion) dalam Rekayasa Sistem</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan mengapa inversi kanal merusak kapasitas pada deep fade serta kapan bit-loading datar di atas pita aktif hampir menyamai water-filling.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Inversi kanal: P_k ∝ N_k / |H_k|² agar |H_k|²·P_k konstan di semua frekuensi; menghamburkan sebagian besar daya P untuk menambal lubang spektral (spectral nulls).</li>
<li>Sensitivitas kinerja: pada SNR menengah-tinggi, alokasi daya datar (uniform power) di atas sub-kanal ber-SNR di atas ambang sering hanya kalah &lt; 0,2 dB dari water-filling eksak.</li>
<li>Discrete Bit-Loading (algoritma Chow / Levin-Campello) pada DMT/DSL untuk konstelasi QAM bilangan bulat.</li>
<li>Rujukan: Tse &amp; Viswanath (2005) Bab 5; Goldsmith (2005) Bab 4 &amp; Bab 12.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Intuisi awal insinyur sering mencoba 'meratakan kanal' (channel inversion / zero-forcing equalizer di pemancar) dengan menyuntikkan daya besar ke frekuensi yang teredam parah. Water-filling membuktikan bahwa itu pemborosan fatal: semakin dalam redaman suatu frekuensi, semakin sedikit daya yang pantas ditanamkan di sana. Dalam praktik 5G/Wi-Fi, cukup menggunakan daya seragam di sub-kanal yang lolos ambang dan adaptasi laju (AMC).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kapasitas dengan water-filling P_WF. 2) Hitung kapasitas dengan daya seragam P/K (atau daya seragam hanya pada kanal dengan |H_k|² &gt; ambang). 3) Hitung kapasitas inversi kanal P_inv = c·N_eff,k dan bandingkan ketiganya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada dua kanal paralel dengan N₁ = 1, N₂ = 100, dan P = 10: water-filling menyalurkan seluruh P = 10 ke kanal 1, menghasilkan C_WF = (1/2)log₂(11) ≈ 1,730 bit. Sebaliknya, inversi kanal agar SNR sama membagi P₁ = 10/101 ≈ 0,099 dan P₂ = 9,901, menghasilkan SNR = 0,099 di tiap kanal dan total C_inv = log₂(1,099) ≈ 0,136 bit (hancur lebih dari 12× lipat!). Latihan: Mengapa di Wi-Fi/5G modern pemancar lebih sering memakai bit-loading/MCS per sub-band dengan daya datar daripada water-filling penuh?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan optimasi kapasitas titik-ke-titik; pengendalian daya untuk mengurangi interferensi antar-sel dibahas dalam optimasi jaringan.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 13 dan memberi konteks rekayasa sebelum masuk ke MIMO di Bab 16.</p>
<h4>Kesalahan umum</h4>
<p>Memasang zero-forcing pre-equalizer pada pemancar tanpa mengecek adanya spectral null; jika |H_k| → 0, daya yang dibutuhkan meledak tak terhingga.</p>
</details>
</details>
<details>
<summary><h2>Bab 14: Polarisasi Kanal dan Kode Polar Arıkan (Polar Codes)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas terobosan terbesar teori pengkodean modern oleh Erdal Arıkan (2009): konstruksi kode eksplisit berstruktur rekursif yang terbukti secara matematis mencapai kapasitas setiap B-DMC simetris dengan kompleksitas O(N log N).</p>
<details>
<summary><h3>A. Transformasi Dasar 2×2 Arıkan: Pembelahan Kanal Menjadi W⁻ dan W⁺</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menuliskan peluang transisi kanal sintetis W⁻(y₁, y₂ | u₁) dan W⁺(y₁, y₂, u₁ | u₂) serta membuktikan konservasi informasi bersama I(W⁻) + I(W⁺) = 2·I(W).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Pengkodean inti G₂ = [[1, 0], [1, 1]]: X₁ = U₁ ⊕ U₂, X₂ = U₂ melalui dua penggunaan independen B-DMC W.</li>
<li>Kanal sintetis pertama (buruk): W⁻(y₁, y₂ | u₁) = (1/2)·Σ_{u₂∈{0,1}} W(y₁ | u₁⊕u₂)·W(y₂ | u₂).</li>
<li>Kanal sintetis kedua (baik, dengan u₁ diketahui): W⁺(y₁, y₂, u₁ | u₂) = (1/2)·W(y₁ | u₁⊕u₂)·W(y₂ | u₂).</li>
<li>Konservasi kapasitas dan polarisasi satu langkah: I(W⁻) + I(W⁺) = 2·I(W), dengan I(W⁻) ≤ I(W) ≤ I(W⁺).</li>
<li>Rujukan: Arıkan (2009, Channel Polarization: A Method for Constructing Capacity-Achieving Codes for Symmetric Binary-Input Memoryless Channels, IEEE Trans. Inf. Theory 55(7):3051–3073); Şaşoğlu (2012, Polarization and Polar Codes, Found. Trends Commun. Inf. Theory 8(4):259–381).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dengan aturan rantai informasi bersama pada bijeksi (U₁, U₂) ↔ (X₁, X₂), berlaku I(U₁, U₂; Y₁, Y₂) = I(U₁; Y₁, Y₂) + I(U₂; Y₁, Y₂, U₁) = I(W⁻) + I(W⁺) = 2·I(W). Transformasi ini tidak menciptakan maupun membuang kapasitas total, melainkan menggeser keandalan ke satu kanal lebih kuat (W⁺) dan satu lebih lemah (W⁻).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung I(W) kanal asli. 2) Evaluasi W⁻ dan W⁺ dari kombinasi y₁, y₂. 3) Untuk BEC(e), gunakan rumus eksak I(W⁻) = (1 − e)² dan I(W⁺) = 1 − e².</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BEC(0,5) dengan I(W) = 0,5 bit, satu langkah transformasi G₂ menghasilkan W⁻ yang ekuivalen BEC dengan peluang hapus e⁻ = 1 − (1−0,5)² = 0,75 sehingga I(W⁻) = 0,25 bit, dan W⁺ ekuivalen BEC dengan e⁺ = 0,5² = 0,25 sehingga I(W⁺) = 0,75 bit. Jumlahnya tetap 0,25 + 0,75 = 1,00 = 2 × 0,50! Latihan: Buktikan I(W⁻) = (1 − e)² untuk BEC(e) secara langsung dari definisi peluang penghapusan U₁ = X₁ ⊕ X₂.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada transformasi inti 2×2 biner Arıkan untuk B-DMC simetris; kernel non-biner dan ukuran l &gt; 2 merupakan perluasan tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Menjadi batu bata tunggal pembangun kode Polar pada Subbab 14.B–14.E.</p>
<h4>Kesalahan umum</h4>
<p>Mengira W⁺ lebih baik daripada W secara mutlak tanpa syarat; keandalan W⁺ bergantung pada asumsi dekoder sudah mengetahui (atau berhasil mendekode) U₁ sebelumnya.</p>
</details>
<details>
<summary><h3>B. Pelacakan Parameter Bhattacharyya Z(W) secara Rekursif</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan relasi rekursif Z(W⁺) = Z(W)² dan Z(W⁻) ≤ 2·Z(W) − Z(W)² (kesamaan pada BEC) untuk menaksir keandalan sub-kanal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Definisi parameter Bhattacharyya B-DMC simetris: Z(W) = Σ_{y∈Y} √(W(y|0)·W(y|1)) ∈ [0, 1].</li>
<li>Hubungan invers dengan keandalan: Z(W) ≈ 0 berarti kanal nyaris tanpa galat (I(W) ≈ 1); Z(W) ≈ 1 berarti kanal nyaris murni derau (I(W) ≈ 0).</li>
<li>Relasi rekursif Arıkan: Z(W⁺) = Z(W)² (eksak untuk semua B-DMC) dan Z(W)√(2−Z(W)²) ≤ Z(W⁻) ≤ 2·Z(W) − Z(W)² (kesamaan tepat di BEC).</li>
<li>Rujukan: Arıkan (2009, IEEE Trans. Inf. Theory 55(7):3051–3073) Proposisi 5; Tal &amp; Vardy (2013, How to Construct Polar Codes, IEEE Trans. Inf. Theory 59(10):6562–6582).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Menghitung kapasitas eksak I(W_N^(i)) untuk N = 2ⁿ besar pada BSC atau BI-AWGN mahal secara komputasi karena ukuran alfabet keluaran membengkak kuadratik di setiap langkah. Arıkan memantau batas atas Bhattacharyya Z(W) secara efisien melalui pohon biner kedalaman n = log₂ N dengan pembaruan dua baris Z⁺ = Z² dan Z⁻ ≈ 2Z − Z².</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung Z(W) awal: Z(BEC(e)) = e; Z(BSC(p)) = 2√(p(1−p)); Z(BI-AWGN) = exp(−E_s/N₀). 2) Terapkan cabang kiri Z⁻ ← 2Z − Z² dan kanan Z⁺ ← Z² secara rekursif sebanyak n tingkat. 3) Urutkan N nilai Z_N^(i) dari terkecil ke terbesar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Mulai dari BEC(0,5) dengan Z = 0,5: kedalaman 1 memberi Z⁻ = 2(0,5) − 0,25 = 0,75 dan Z⁺ = 0,25. Kedalaman 2 (N = 4) memberi empat sub-kanal: Z^{−−} = 2(0,75) − 0,75² = 0,9375; Z^{−+} = 0,75² = 0,5625; Z^{+−} = 2(0,25) − 0,25² = 0,4375; Z^{++} = 0,25² = 0,0625! Pada N = 4 untuk laju R = 1/2 (k = 2 bit), kita memilih 2 sub-kanal terkuat ber-Z terkecil (indeks 3 dan 4). Latihan: Hitung empat nilai Z pada N = 4 jika dimulai dari BSC(0,1) menggunakan aproksimasi batas atas Bhattacharyya.</p>
<h4>Batas Cakupan</h4>
<p>Aproksimasi Bhattacharyya murni (Z⁻ = 2Z − Z²) sedikit pesimis pada BI-AWGN/BSC sehingga di 5G NR sering digantikan Gaussian Approximation (GA) atau tabel urutan tetap.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan Subbab 14.A dengan pembuktian polarisasi asimtotik (14.C) dan pemilihan frozen bits (14.D).</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus Z⁻ = 2Z − Z² sebagai kesamaan mutlak pada BSC/AWGN; kesamaan tersebut hanya eksak pada BEC, sedangkan pada kanal lain nilainya merupakan batas atas.</p>
</details>
<details>
<summary><h3>C. Teorema Polarisasi Kanal Asimtotik pada B-DMC Simetris</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyatakan Teorema Polarisasi Arıkan beserta laju peluruhan galat blok sub-eksponensial ~ 2^(−N^β) untuk β &lt; 1/2.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Konvergensi martingale: proses I_n = I(W_N^(i)) merupakan martingale terbatas di [0, 1] sehingga konvergen hampir pasti ke {0, 1}.</li>
<li>Teorema Polarisasi: untuk setiap δ ∈ (0, 1), fraksi sub-kanal dengan I(W_N^(i)) ∈ (1 − δ, 1] mendekati I(W), dan fraksi dengan I ∈ [0, δ) mendekati 1 − I(W).</li>
<li>Kecepatan polarisasi (Arıkan &amp; Telatar 2009): untuk setiap R &lt; I(W) dan β &lt; 1/2, peluang galat blok dekoder SC memenuhi P_e ≤ O(2^(−N^β)).</li>
<li>Rujukan: Arıkan (2009, IEEE Trans. Inf. Theory 55(7):3051–3073) Teorema 1–2; Arıkan &amp; Telatar (2009, On the Rate of Channel Polarization, Proc. IEEE ISIT 2009:1493–1495).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transformasi polar rekursif G_N = B_N · G₂^(⊗n) memecah N penggunaan B-DMC simetris menjadi N sub-kanal terurut. Saat N membesar, proporsi kanal di daerah tengah (abu-abu, 0 &lt; I &lt; 1) menyusut menuju nol. Sebanyak ~ N·I(W) sub-kanal menjadi hampir tanpa derau (Z_N^(i) &lt; 2^(−N^β)), sehingga mengirim bit informasi langsung di sana tanpa pengkodean lagi mencapai kapasitas penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Modelkan lintasan biner acak B₁, B₂, ... ∈ {−, +} dengan peluang 1/2. 2) Amati E[I_{n+1} | I_n] = I_n (martingale). 3) Karena varians langkah menuju nol, I_∞ hanya bisa berada di titik tetap {0, 1}. 4) Gunakan E[I_∞] = I₀ = I(W) untuk membuktikan fraksi sub-kanal baik tepat I(W).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada BEC(0,5), ketika N = 1024 (n = 10), sekitar 512 sub-kanal memiliki Z &lt; 0,05, sekitar 450 memiliki Z &gt; 0,95, dan hanya tersisa kurang dari 7% di daerah transisi. Saat N = 2²⁰ ≈ 10⁶, proporsi daerah abu-abu menyusut drastis di bawah 1%, sehingga laju informasi R = k/N makin rapat mendekati C = 0,5. Latihan: Jelaskan mengapa laju peluruhan galat kode Polar adalah O(2^(−√N)) (sub-eksponensial dalam N), berbeda dengan O(2^(−N·E)) pada kode acak Bab 7.</p>
<h4>Batas Cakupan</h4>
<p>Teorema polarisasi standar untuk kernel G₂ berlaku pada B-DMC simetris; untuk kanal asimetris diperlukan aturan frozen-bit dinamis (Honda-Yamamoto 2013).</p>
<h4>Keterkaitan</h4>
<p>Memberikan jaminan matematis pertama atas pencapaian kapasitas secara konstruktif setelah penantian 61 tahun sejak makalah Shannon (1948).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kode Polar langsung unggul di semua panjang N; dengan dekoder SC murni pada N pendek (misal N = 128), daerah abu-abu masih lebar sehingga kinerjanya tertinggal sampai dibantu SCL+CRC.</p>
</details>
<details>
<summary><h3>D. Konstruksi Kode Polar: Himpunan Informasi A, Frozen Bits Aᶜ, dan Enkoding O(N log N)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang vektor masukan u^N dan menghitung kata kode x^N = u^N·G₂^(⊗n) mod 2 dengan diagram kupu-kupu (butterfly) berbiaya O(N log N).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Partisi indeks {1, ..., N} menjadi himpunan informasi A (berisi k indeks dengan Z_N^(i) terkecil) dan himpunan beku Aᶜ (berisi N − k indeks terburuk yang diisi u_i = 0).</li>
<li>Matriks pembangkit Polar: x^N = u^N · B_N · F^(⊗n) (mod 2), dengan F = [[1, 0], [1, 1]] dan B_N permutasi pembalik bit (bit-reversal).</li>
<li>Kompleksitas enkoding: hanya (N/2)·log₂ N operasi XOR.</li>
<li>Rujukan: Arıkan (2009, IEEE Trans. Inf. Theory 55(7):3051–3073) §IV–V; 3GPP TS 38.212 §5.3.1 (Polar Coding in 5G NR).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Setelah mengurutkan N sub-kanal dari yang paling andal ke paling berderau, enkoder menempatkan k bit pesan di posisi A dan menetapkan bit beku (frozen bits) bernilai tetap 0 di posisi Aᶜ (diketahui pengirim dan penerima). Perkalian x^N = u^N·G_N dieksekusi dengan graf kupu-kupu identik FFT dalam log₂ N tahap tanpa perlu menyimpan matriks ukuran N × N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih panjang N = 2ⁿ dan jumlah bit informasi k (laju R = k/N). 2) Hitung keandalan N sub-kanal (Z_N^(i) atau GA) dan pilih k indeks terbaik sebagai A. 3) Isi u_A = pesan, u_{Aᶜ} = 0. 4) Lakukan log₂ N tahap XOR berpasangan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk kode Polar (N=4, k=2) pada BEC(0,5) dari contoh 14.B, dua indeks terbaik (0-indeks) adalah {2, 3} (yaitu u₂, u₃ bebas; u₀ = u₁ = 0 beku). Jika pesan adalah (1, 0), maka u = (0, 0, 1, 0). Menggunakan G₄ = F^(⊗2) tanpa bit-reversal (aturan kupu-kupu (a, b) ↦ (a ⊕ b, b)): tahap 1 memberi (0,0,1,0), tahap 2 memberi x = (1,0,1,0) — hanya 4 operasi XOR (atau jika memakai bit-reversal B₄·F^(⊗2), u·B₄ = (0,1,0,0) menghasilkan x = (1,1,0,0)). Latihan: Gambarkan sirkuit kupu-kupu untuk N = 8 dan hitung jumlah gerbang XOR totalnya.</p>
<h4>Batas Cakupan</h4>
<p>Kode Polar alami berpanjang N = 2ⁿ; teknik rate-matching (puncturing/shortening) untuk panjang N sembarang seperti di 5G NR dibahas secara ringkas.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan teori polarisasi (14.C) ke mesin dekoding SC/SCL di Subbab 14.E.</p>
<h4>Kesalahan umum</h4>
<p>Lupa menyertakan atau meniadakan permutasi bit-reversal B_N secara konsisten antara enkoder dan dekoder, sehingga indeks u_i tidak cocok dengan sub-kanal W_N^(i).</p>
</details>
<details>
<summary><h3>E. Dekoding Successive Cancellation (SC) dan SC-List + CRC pada 5G NR</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjalankan pembaruan LLR fungsi f dan g pada dekoder SC serta menjelaskan mengapa SCL dengan L = 8 + CRC mengalahkan LDPC pada blok pendek.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aturan pembaruan LLR dekoder SC: L⁻ = f(L₁, L₂) ≈ sign(L₁)sign(L₂)·min(|L₁|, |L₂|) (min-sum) dan L⁺ = g(L₁, L₂, û₁) = (1 − 2û₁)·L₁ + L₂.</li>
<li>Keputusan bit: jika i ∈ Aᶜ, paksa û_i = 0; jika i ∈ A, pilih û_i = 0 bila L_N^(i) ≥ 0 dan 1 bila &lt; 0.</li>
<li>Dekoder SCL (Tal &amp; Vardy 2015): mempertahankan L kandidat jalur paling mungkin di setiap langkah, lalu memakai CRC-11/24 sebagai pemilih jalur valid akhir.</li>
<li>Rujukan: Tal &amp; Vardy (2015, List Decoding of Polar Codes, IEEE Trans. Inf. Theory 61(5):2213–2226); 3GPP TS 38.212 (5G NR Control Channel Polar Codes).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Dekoder SC menelusuri pohon biner secara berurutan dari u₁ hingga u_N: setiap keputusan keras û_i langsung memicu pembaruan LLR g(L₁, L₂, û_i) bagi bit berikutnya. Kelemahan SC ialah satu kesalahan dini tak bisa diperbaiki (error propagation). Tal &amp; Vardy mengatasinya lewat SCL yang membelah dan memangkas hingga L jalur terbaik, ditambah deteksi CRC untuk memilih jalur benar—kombinasi yang resmi diadopsi sebagai kode kanal kontrol 5G NR (PDCCH/PUCCH).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung LLR awal tiap bit terima y_i. 2) Pada simpul dalam pohon SC, turunkan L⁻ ke anak kiri, dapatkan keputusan kiri û_kiri, lalu hitung L⁺ ke anak kanan. 3) Untuk SCL ukuran daftar L, gandakan jalur di setiap bit informasi dan pangkas menjadi L jalur bermetrik terkecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diberikan L₁ = +2,5 dan L₂ = −1,2 untuk satu pasangan G₂: cabang atas (W⁻) mendapat L⁻ ≈ (+1)(−1)·min(2,5; 1,2) = −1,2 (cenderung memilih û₁ = 1). Jika û₁ = 1 dipilih, cabang bawah (W⁺) mendapat L⁺ = (1 − 2(1))(2,5) + (−1,2) = −3,7 (kepercayaan sangat kuat pada û₂ = 1!). Pada panjang blok kontrol 5G NR k = 64, N = 256, SCL (L = 8) + CRC-11 memotong selisih ke batas finite-blocklength hingga ~0,2 dB. Latihan: Mengapa bit CRC tidak mengurangi kompleksitas pohon SCL secara langsung, namun memulihkan jarak minimum efektif?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada prinsip f/g SC dan mekanisme pruning SCL; optimasi perangkat keras seperti Fast-SSC tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan realisasi praktis pembuktian Shannon sejak Bab 5 hingga standar seluler 5G.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan SCL berdaftar besar tanpa CRC pada blok pendek; tanpa CRC untuk memfilter jalur akhir, jarak minimum kode Polar murni kecil sehingga jalur salah berjarak dekat masih lolos.</p>
</details>
</details>
<details>
<summary><h2>Bab 15: Modulasi Terkode (Coded Modulation): TCM Ungerboeck dan BICM</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana pengkodean kanal dan modulasi tingkat tinggi digabungkan agar meraih coding gain besar tanpa mengorbankan efisiensi spektral—dimulai dari Trellis-Coded Modulation (TCM) Ungerboeck hingga BICM dan peta evolusi Turbo/LDPC.</p>
<details>
<summary><h3>A. Gagasan Set Partitioning dan Ekspansi Konstelasi Tanpa Melebarkan Pita</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menjelaskan prinsip ekspansi konstelasi (M → 2M) dan melakukan Set Partitioning hingga memaksimalkan jarak Euclidean kuadrat minimum antar-cabang.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Paradoks klasik pra-1982: mengkodekan sinyal menuntut bit redundan yang memakan lebar pita ekstra.</li>
<li>Solusi Ungerboeck (1982): untuk mengirim k bit/simbol, perluas konstelasi dari 2^k menjadi 2^(k+1) titik (misal 4-PSK → 8-PSK) dengan laju simbol tetap sama!</li>
<li>Set Partitioning: mempartisi konstelasi berulang kali menjadi sub-himpunan yang jarak Euclidean kuadrat minimumnya membesar di tiap level (Δ₀² &lt; Δ₁² &lt; Δ₂²).</li>
<li>Rujukan: Ungerboeck (1982, Channel Coding with Multilevel/Phase Signals, IEEE Trans. Inf. Theory 28(1):55–67); Lin &amp; Costello (2004, Ed. 2) Bab 18.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika konstelasi diperluas dari QPSK (4 titik, 2 bit/simbol) ke 8-PSK (8 titik, 3 bit/simbol), laju simbol dan lebar pita tetap konstan untuk mengangkut 2 bit informasi/simbol plus 1 bit paritas. Memang jarak antartitik terdekat di 8-PSK menyusut dari d² = 2 menjadi 2 − √2 ≈ 0,586, namun lewat Set Partitioning terstruktur ke dalam trellis, jarak Euclidean kuadrat antar-urutan kata kode (d_free²) justru melompat jauh melampaui QPSK uncoded.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung jarak kuadrat awal Δ₀² di konstelasi 2^(k+1). 2) Bagi dua menjadi subset berselang-seling sehingga Δ₁² &gt; Δ₀². 3) Ulangi partisi ke subset berikutnya sampai jarak cabang paralel cukup besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 8-PSK berjari-jari 1 (energi E_s = 1): level 0 punya 8 titik dengan Δ₀² = 4·sin²(π/8) ≈ 0,586; partisi ke dua himpunan QPSK (genap vs ganjil) menaikkan jarak minimum ke Δ₁² = 2,000; partisi sekali lagi ke empat pasangan antipodal menaikkan ke Δ₂² = 4,000! Transisi paralel dalam pasangan antipodal otomatis aman dengan jarak kuadrat 4,0 (3 dB di atas QPSK!). Latihan: Lakukan Set Partitioning serupa untuk konstelasi 16-QAM hingga level Δ₂².</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada konstelasi simetris 2-D standar (M-PSK dan M-QAM); konstelasi berdimensi lebih tinggi (4-D/8-D untuk modem V.34) dibahas di Forney &amp; Wei.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan materi konstelasi Bab 12 dengan struktur trellis pada Subbab 15.B.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan pemetaan Gray pada TCM Ungerboeck; TCM sengaja memakai pemetaan Set Partitioning (bukan Gray) agar bit paling rentan berjarak Euclidean paling besar.</p>
</details>
<details>
<summary><h3>B. Trellis-Coded Modulation (TCM) dan Dekoder Viterbi Euclidean</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung Asymptotic Coding Gain TCM berbasis d_free² dan menjalankan prinsip cabang paralel pada diagram trellis.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur TCM Ungerboeck: k₁ bit masuk ke enkoder konvolusional laju k₁/(k₁+1) untuk memilih subset partisi, sedangkan k₂ = k − k₁ bit sisanya (uncoded bits) memilih titik di dalam subset tersebut.</li>
<li>Aturan Ungerboeck: transisi yang meninggalkan atau masuk ke state yang sama berasal dari subset level 1 (Δ₁²); cabang paralel masuk ke subset level 2 (Δ₂²).</li>
<li>Asymptotic Coding Gain (ACG) terhadap sistem referensi uncoded pada η sama: ACG = 10·log₁₀((d_free² / E_s,TCM) / (d_min² / E_s,ref)).</li>
<li>Rujukan: Ungerboeck (1982, IEEE Trans. Inf. Theory 28(1):55–67); Proakis &amp; Salehi (2008, Ed. 5) Bab 8.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Diagram trellis memaksa jalur pesan yang berpisah dari suatu state hanya bisa bertemu kembali setelah menempuh minimal beberapa cabang. Dengan memetakan subset berjarak Δ₁² pada cabang yang berpisah/bertemu dan Δ₂² pada cabang paralel, jarak Euclidean bebas kuadrat d_free² = min(Δ₂², jumlah cabang trellis) mencapai 4,0 atau lebih di 8-PSK—memberi coding gain 3 hingga 6 dB tanpa menambah lebar pita.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan jumlah state trellis (misal 4-state atau 8-state). 2) Evaluasi jarak jalur terpendek d_free² = min(d_paralel², d_lintasan_non_paralel²). 3) Hitung ACG terhadap konstelasi uncoded referensi ber-η sama (misal QPSK dengan d_min² = 2).</p>
<h4>Contoh &amp; latihan</h4>
<p>TCM 4-state 8-PSK untuk η = 2 bps/Hz: 1 bit uncoded memilih pasangan antipodal (Δ₂² = 4,0), dan 1 bit dikodekan laju 1/2 menjadi 2 bit pemilih subset. Lintasan non-paralel terpendek punya jarak kuadrat Δ₁² + Δ₀² + Δ₁² = 2,0 + 0,586 + 2,0 = 4,586. Jadi d_free² = min(4,0; 4,586) = 4,0. Dibanding QPSK uncoded (d_min² = 2,0), ACG = 10·log₁₀(4,0 / 2,0) = 3,01 dB secara gratis tanpa pelebaran pita! Latihan: Jika digunakan TCM 8-state yang menghilangkan cabang paralel sehingga d_free² = 4,586, berapakah ACG-nya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada analisis jarak bebas asimtotik AWGN dan prinsip Viterbi Euclidean; implementasi perangkat keras traceback Viterbi tidak dibahas rinci.</p>
<h4>Keterkaitan</h4>
<p>Menunjukkan kemenangan besar pertama penggabungan kode-modulasi pada era 1980-an (modem V.32/V.34) sebelum kemunculan BICM.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan jarak Hamming untuk menghitung metrik cabang di dekoder Viterbi TCM; pada TCM, metrik cabang wajib berupa jarak Euclidean kuadrat ||y − s||².</p>
</details>
<details>
<summary><h3>C. Bit-Interleaved Coded Modulation (BICM) dan Demapper LLR Lunak</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menurunkan LLR marginal tiap bit dari konstelasi M-QAM dan menjelaskan fungsi bit-interleaver dalam mengubah kanal fading/simbol menjadi kanal bit independen.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Arsitektur BICM: Enkoder Biner (LDPC/Turbo/Polar) → Bit Interleaver Π → Pemetaan Gray ke konstelasi M-QAM/M-PSK.</li>
<li>Perhitungan LLR bit ke-j di penerima (Demapper): L(b_j | y) = ln [ Σ_{x∈X_j⁰} exp(−|y−x|²/N₀) / Σ_{x∈X_j¹} exp(−|y−x|²/N₀) ].</li>
<li>Aproksimasi Max-Log-MAP: L(b_j | y) ≈ (1/N₀)·(min_{x∈X_j¹} |y−x|² − min_{x∈X_j⁰} |y−x|²).</li>
<li>Rujukan: Caire, Taricco &amp; Biglieri (1998, IEEE Trans. Inf. Theory 44(3):927–946); Zehavi (1992, 8-PSK Trellis Codes for a Rayleigh Channel, IEEE Trans. Commun. 40(5):873–884).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan TCM yang menyatukan enkoder dan modulasi erat-erat (optimal di AWGN, namun rapuh saat satu simbol terhapus di kanal fading), BICM menyisipkan pengacak tingkat bit (bit interleaver) di antara satu kode biner standar dan pemeta konstelasi Gray. Di penerima, demapper mengekstrak LLR lunak per bit untuk diserahkan ke dekoder biner, menyederhanakan desain perangkat keras lintas semua urutan modulasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kelompokkan titik konstelasi menjadi himpunan X_j⁰ (bit j bernilai 0) dan X_j¹ (bit j bernilai 1). 2) Hitung jarak kuadrat terdekat ke masing-masing himpunan. 3) Hitung selisihnya dengan Max-Log-MAP lalu kirim ke dekoder LDPC/Polar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 16-QAM komponen I (titik s ∈ {−3, −1, +1, +3} berlabel Gray b₀b₁: 00, 01, 11, 10): untuk bit MSB b₀ (kiri = 0, kanan = 1), batas keputusannya di 0 sehingga LLR mendekati linear terhadap y_I. Untuk bit LSB b₁ (luar = 0, dalam = 1), batas keputusannya di ±2 sehingga L(b₁) ≈ (|y_I| − 2) berskala jarak terdekat! Hal ini menunjukkan bit LSB kurang terlindungi di luar, tetapi interleaver menyebarkan bit LSB dan MSB secara merata ke kata kode LDPC. Latihan: Mengapa Gray labeling krusial pada BICM tanpa iterasi (non-iterative demapping)?</p>
<h4>Batas Cakupan</h4>
<p>Membahas BICM tanpa iterasi umpan balik dari dekoder ke demapper; BICM-ID (Iterative Decoding) dibahas singkat sebagai varian lanjutan.</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan kapasitas BICM (Bab 12.C) dengan implementasi praktis kode biner modern.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pemetaan Set Partitioning (ala TCM) pada BICM non-iteratif; tanpa umpan balik iteratif, pemetaan non-Gray justru menjatuhkan kapasitas BICM di SNR menengah.</p>
</details>
<details>
<summary><h3>D. Perbandingan Kinerja TCM vs BICM di Kanal AWGN dan Fading</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan TCM dan BICM dalam hal keragaman waktu/fading (code diversity), kompleksitas adaptasi laju (AMC), dan jarak ke kapasitas.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Kinerja di AWGN: TCM lebih unggul untuk kode konvolusional sederhana (mengawetkan jarak Euclidean langsung), sementara BICM + LDPC unggul di panjang blok besar.</li>
<li>Kinerja di kanal Rayleigh fading: keragaman (diversity order) TCM dibatasi panjang cabang minimum antar-simbol (biasanya 1–2 jika ada cabang paralel), sedangkan BICM mencapai diversity sebesar jarak Hamming minimum kode biner (d_min bisa 10+).</li>
<li>Fleksibilitas MCS: BICM mengizinkan satu arsitektur dekoder LDPC/Polar melayani QPSK, 16-QAM, 64-QAM, dan 256-QAM secara seragam.</li>
<li>Rujukan: Zehavi (1992, IEEE Trans. Commun. 40(5):873–884); Caire, Taricco &amp; Biglieri (1998, IEEE Trans. Inf. Theory 44(3):927–946).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di kanal fading cepat, hilangnya satu simbol QAM/PSK langsung menghancurkan seluruh bit di simbol itu. Pada TCM yang mengandalkan cabang paralel antar-simbol, satu simbol terhapus membuat dua kata kode tak dapat dibedakan (diversity order = 1). Sebaliknya, bit-interleaver pada BICM menyebar bit dari satu simbol ke banyak simbol berbeda sehingga setiap bit mendapat fading independen dan memperoleh diversity penuh.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi metrik desain utama: di AWGN maksimalkan d_free² Euclidean; di Rayleigh fading maksimalkan keragaman simbol (jumlah simbol berbeda antar kata kode). 2) Evaluasi kebutuhan adaptasi laju multi-konstelasi untuk menentukan pilihan arsitektur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk laju η = 2 bps/Hz pada 8-PSK, TCM 4-state unggul ~1 dB atas kode konvolusional BICM 4-state di AWGN, tetapi pada Rayleigh fading untuk target BER = 10⁻⁴, BICM 8-PSK mampu menghemat 4–6 dB karena diversity order-nya naik dari 2 menjadi 5! Selain itu, menambahkan modulasi 256-QAM pada 5G NR cukup mengubah tabel demapper BICM tanpa mendesain ulang trellis. Latihan: Jelaskan mengapa cabang paralel pada TCM menghancurkan diversity di kanal fading.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan konseptual AWGN vs ergodic fading; kasus quasi-static fading dibahas pada Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Memberi rasionalisasi penuh atas pilihan teknologi standar komunikasi abad ke-21.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap TCM selalu usang di segala skenario; pada tautan kabel/serat atau gelombang mikro titik-ke-titik berderau AWGN murni dengan persyaratan latensi rendah tanpa fading, TCM atau varian multi-level coding masih relevan.</p>
</details>
<details>
<summary><h3>E. Peta Evolusi Kode Modern (Turbo, LDPC, Polar) Menuju Batas Shannon</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan karakteristik utama (kompleksitas dekoding, error floor, panjang blok, adopsi standar) antara kode Turbo, LDPC, dan Polar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Era Aljabar Klasik (1950–1980): Hamming, Golay, BCH, Reed-Solomon (dekoding berbatas jarak d_min, berjarak &gt; 3–4 dB dari kapasitas).</li>
<li>Revolusi Iteratif (1993–2000): Kode Turbo (Berrou et al., 1993, standar 3G/4G LTE) dan kebangkitan LDPC (Gallager 1962 / MacKay 1996, dekoding Belief Propagation, standar Wi-Fi, DVB-S2, 5G eMBB).</li>
<li>Era Polarisasi (2009–kini): Kode Polar (Arıkan 2009, terbukti matematis mencapai kapasitas, standar kanal kontrol 5G NR).</li>
<li>Rujukan: Costello &amp; Forney (2007, Channel Coding: The Road to Channel Capacity, Proc. IEEE 95(6):1150–1177); Richardson &amp; Urbanke (2008) Bab 1.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Sejarah pengkodean kanal bergerak dari mengoptimalkan jarak minimum deterministik (kode aljabar) menuju meniru sifat buku kode acak Shannon melalui graf jarang yang dapat didekode secara iteratif (LDPC &amp; Turbo) dan polarisasi rekursif (Polar). Dengan desain LDPC tak-beraturan (irregular LDPC) panjang 10⁶ bit, Chung et al. (2001) berhasil mendekati batas Shannon hingga selisih hanya 0,0045 dB!</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Posisikan tiap keluarga kode pada bidang (panjang blok n, gap to capacity dB, throughput dekoder). 2) Pilih keluarga kode sesuai skenario: LDPC untuk throughput tinggi/blok besar (5G Data), Polar untuk blok pendek/keandalan kontrol (5G Control), Reed-Solomon/BCH sebagai outer code penekan error floor.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada standar 5G NR (3GPP Release 15), arsitektur kode terpecah sesuai rezim fisiknya: kanal data eMBB (panjang ribuan bit, target Gbps) memakai Quasi-Cyclic LDPC karena paralelisme tinggi dan tanpa error floor berarti; sedangkan kanal kontrol PDCCH/PUCCH (panjang puluhan hingga ratusan bit) memakai Polar + CRC karena SCL tidak memiliki error floor dan unggul di blok pendek! Secara konkret pada blok pendek N = 1024, k = 512, dekoder Polar SCL (L = 8) hanya memerlukan ~ L·N·log₂ N = 8 × 1024 × 10 = 81.920 operasi dasar, sedangkan untuk blok data eMBB besar (k = 8448) LDPC QC memproses puluhan ribu bit secara paralel per iterasi tanpa error floor berarti. Latihan: Mengapa kode Turbo pada LTE mulai digantikan LDPC di 5G NR untuk kecepatan multi-Gbps?</p>
<h4>Batas Cakupan</h4>
<p>Berfokus pada peta besar dan perbandingan arsitektural tingkat sistem; algoritma rinci Belief Propagation LDPC dan BCJR Turbo dibahas di buku pengkodean aljabar/iteratif khusus.</p>
<h4>Keterkaitan</h4>
<p>Menutup bagian pengkodean praktis (Bab 14–15) sebelum melangkah ke kanal nirkabel nyata (Bab 16), jaringan multi-pengguna (Bab 17), dan teori panjang blok berhingga (Bab 18).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap satu jenis kode terbaik untuk semua ukuran blok; di bawah 500 bit kode Polar/BCH/PAC unggul, di ribuan bit hingga Mbps/Gbps LDPC mendominasi.</p>
</details>
</details>
<details>
<summary><h2>Bab 16: Kanal Fading Nirkabel, Kapasitas Outage, dan Sistem MIMO</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas kapasitas AWGN ke kanal nirkabel berpenguatan acak H (Rayleigh/Rician), membedakan kapasitas ergodik dan outage, serta menurunkan kapasitas MIMO via SVD.</p>
<details>
<summary><h3>A. Model Kanal Fading dan Kapasitas Ergodik (CSIR vs CSIT)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan kapasitas ergodik C_erg = E_H[log₂(1 + |H|²·SNR)] pada kanal Rayleigh dan membandingkannya dengan AWGN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model Rayleigh fading: Y_i = H_i·X_i + Z_i dengan H_i ~ CN(0, 1), Z_i ~ CN(0, N₀).</li>
<li>Kapasitas ergodik dengan CSIR: C_erg = E[log₂(1 + |H|²·P/N₀)] ≤ log₂(1 + E[|H|²]·P/N₀) (Ketaksamaan Jensen).</li>
<li>Rujukan: Tse &amp; Viswanath (2005) Bab 5 §5.4; Goldsmith (2005) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Ketika kata kode melampaui banyak waktu koherensi kanal (fast fading), laju jangka panjang mendekati nilai harap E_H[log₂(1 + |H|²·SNR)]. Karena log₂(1 + x) cekung, fluktuasi |H|² menurunkan kapasitas rata-rata di bawah AWGN statis tanpa CSIT.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan distribusi |H|² (Rayleigh: Exp(1)). 2) Evaluasi integral E[log₂(1 + |H|²·SNR)]. 3) Bandingkan dengan log₂(1 + SNR).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada SNR = 10 (10 dB), AWGN kompleks memberi log₂(11) ≈ 3,459 bps/Hz, sedangkan Rayleigh fading CSIR memberi ∫₀^∞ e^(−g)·log₂(1 + 10g) dg ≈ 2,906 bps/Hz (rugi ~0,55 bps/Hz). Latihan: Mengapa di SNR → 0, C_erg mendekati C_AWGN?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada flat fading; fading selektif frekuensi ditangani oleh OFDM (Bab 13.D).</p>
<h4>Keterkaitan</h4>
<p>Menghubungkan AWGN (Bab 10) ke kanal nirkabel sebelum kasus slow fading (16.B).</p>
<h4>Kesalahan umum</h4>
<p>Mengira kapasitas ergodik berlaku untuk paket pendek di dalam satu periode deep fade.</p>
</details>
<details>
<summary><h3>B. Slow Fading dan Kapasitas Outage (P_out dan C_ε)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung peluang outage P_out(R) = P(log₂(1 + |H|²·SNR) &lt; R) serta kapasitas ε-outage C_ε.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Slow fading: H konstan sepanjang satu blok kode.</li>
<li>Peluang outage Rayleigh: P_out(R) = 1 − exp(−(2^R − 1)/SNR); C_ε = log₂(1 − SNR·ln(1 − ε)).</li>
<li>Rujukan: Tse &amp; Viswanath (2005) Bab 5 §5.4.1; Goldsmith (2005) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada fading lambat tanpa CSIT, untuk setiap R &gt; 0 selalu ada peluang |H|² jatuh di bawah ambang sehingga kapasitas Shannon adalah 0. Sebagai gantinya, kapasitas ε-outage C_ε menjamin P_out ≤ ε.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung g_th = (2^R − 1)/SNR. 2) Evaluasi P_out = F_{|H|²}(g_th). 3) Pada SNR tinggi Rayleigh, P_out ≈ g_th.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk SNR = 20 dB (linear 100) dan R = 2 bps/Hz (g_th = 0,03), P_out = 1 − e^(−0,03) ≈ 2,96% (hampir 3% paket gagal total). Latihan: Hitung SNR agar P_out(2 bps/Hz) ≤ 10⁻³ pada Rayleigh 1×1.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada antena tunggal tanpa retransmisi; keragaman MIMO dibahas di 16.E.</p>
<h4>Keterkaitan</h4>
<p>Contoh nyata kanal non-ergodik di mana Strong Converse (Bab 6.B) tidak berlaku.</p>
<h4>Kesalahan umum</h4>
<p>Mencampurkan peluang outage (deep fade) dengan BER derau termal AWGN pada H tetap.</p>
</details>
<details>
<summary><h3>C. Alokasi Daya Adaptif (Water-Filling dalam Waktu) dengan CSIT</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan water-filling waktu P*(g)/N₀ = (1/g₀ − 1/g)^+ dan membandingkannya dengan inversi kanal berpotongan.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Optimasi CSIT+CSIR: max E_g[log₂(1 + g·P(g)/N₀)] dengan kendala E_g[P(g)] ≤ P̄ (g = |H|²).</li>
<li>Solusi KKT: P*(g)/N₀ = (1/g₀ − 1/g)^+; diam saat g &lt; g₀, memancar lebih kuat saat g &gt; g₀.</li>
<li>Rujukan: Goldsmith &amp; Varaiya (1997, IEEE Trans. Inf. Theory 43(6):1986–1992); Tse &amp; Viswanath (2005) Bab 5 §5.4.6.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Water-filling waktu mematikan transmisi ketika gain g di bawah ambang potong g₀ dan menyalurkan daya ekstra saat kanal sangat cerah. Pada SNR rendah, strategi oportunistik ini bahkan melampaui kapasitas AWGN.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan P̄/N₀. 2) Cari ambang g₀ dari ∫_{g₀}^∞ (1/g₀ − 1/g)f(g) dg = P̄/N₀. 3) Hitung C = E_{g≥g₀}[log₂(g/g₀)].</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal kompleks Rayleigh dengan SNR rata-rata 0 dB (SNR = 1), solusi KKT e^(−g₀)/g₀ − E₁(g₀) = 1 memberi ambang g₀ ≈ 0,394 dengan kapasitas C_WF = E₁(0,394)/ln 2 ≈ 1,029 bps/Hz, mengalahkan CSIR-only (e·E₁(1)/ln 2 ≈ 0,860 bps/Hz) bahkan melampaui kanal AWGN pada SNR yang sama (1,000 bps/Hz). Latihan: Mengapa keuntungan water-filling waktu menyusut di SNR tinggi?</p>
<h4>Batas Cakupan</h4>
<p>Mengasumsikan CSIT sempurna tanpa jeda umpan balik dan buffer tak terbatas.</p>
<h4>Keterkaitan</h4>
<p>Versi domain-waktu langsung dari water-filling frekuensi Bab 13.</p>
<h4>Kesalahan umum</h4>
<p>Memakai water-filling waktu pada layanan suara real-time yang tak bisa menunggu deep fade.</p>
</details>
<details>
<summary><h3>D. Kapasitas Kanal MIMO melalui Dekomposisi Nilai Singular (SVD)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mendiagonalisasi kanal MIMO y = Hx + z menjadi min(N_t, N_r) kanal paralel dan menghitung kapasitas Telatar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model MIMO: y = Hx + z, H ∈ C^(N_r×N_t), E[x*x] ≤ P, z ~ CN(0, N₀I).</li>
<li>SVD H = UΣV* memecah kanal menjadi ỹ_i = σ_i·x̃_i + z̃_i; kapasitas tanpa CSIT: C = log₂ det(I + (P/(N_t·N₀))·H·H*).</li>
<li>Rujukan: Telatar (1999, Eur. Trans. Telecommun. 10(6):585–595); Tse &amp; Viswanath (2005) Bab 7–8.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Precoding V di pemancar dan kombinasi U* di penerima mengurai matriks H menjadi r_H = rank(H) sub-kanal bebas interferensi berpenguatan σ_i², menumbuhkan kapasitas secara linear terhadap min(N_t, N_r) di SNR tinggi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung nilai eigen λ_i = σ_i² dari H·H*. 2) Dengan CSIT, water-filling atas N₀/λ_i. 3) Tanpa CSIT, jumlahkan Σ log₂(1 + (P/(N_t·N₀))λ_i).</p>
<h4>Contoh &amp; latihan</h4>
<p>MIMO 2×2 dengan λ₁ = 4, λ₂ = 1, N₀ = 1, P = 5: tanpa CSIT (P₁=P₂=2,5) memberi C = log₂(11) + log₂(3,5) ≈ 5,2668 bps/Hz; dengan CSIT water-filling (P₁=2,875, P₂=2,125) memberi 5,2877 bps/Hz. Latihan: Hitung kapasitas 4×4 jika H = I₄ dan P/N₀ = 15.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada MIMO titik-ke-titik; MU-MIMO beririsan dengan MAC/BC di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan water-filling Bab 13 dengan arsitektur antena jamak 5G/Wi-Fi.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kapasitas MIMO naik N_t× di lingkungan Line-of-Sight murni ber-rank 1 (hanya memberi beamforming gain, bukan multiplexing).</p>
</details>
<details>
<summary><h3>E. Trade-off Keragaman (Diversity) vs Multiplexing Spasial (Zheng-Tse)</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan kurva Zheng-Tse d*(r) = (N_t − r)(N_r − r) dan memilih antara STBC (Alamouti) dan multiplexing spasial.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Multiplexing gain r: laju R(SNR) ~ r·log₂(SNR); Diversity gain d: P_out(SNR) ~ SNR^(−d).</li>
<li>Kurva Zheng-Tse (2003): d*(r) = (N_t − r)(N_r − r) untuk r bilangan bulat, linier di antaranya.</li>
<li>Rujukan: Zheng &amp; Tse (2003, IEEE Trans. Inf. Theory 49(5):1073–1096); Tse &amp; Viswanath (2005) Bab 9.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>MIMO N_t×N_r memiliki N_t·N_r lintasan independen. Kode ruang-waktu (Alamouti) memaksimalkan diversity d = N_t·N_r pada r = 0, sedangkan pengiriman aliran bebas mengejar r = min(N_t, N_r) dengan mengorbankan diversity.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Plot titik (r, (N_t−r)(N_r−r)). 2) Hubungkan segmen garis lurus. 3) Baca sisa diversity d*(r) pada target r.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada MIMO 2×2 Rayleigh, titik sudutnya (r=0, d=4), (r=1, d=1), (r=2, d=0). Mengirim 1 aliran berkode penuh menekan outage ~ SNR⁻⁴, sedangkan r = 1,5 menyisakan d = 0,5. Latihan: Gambarkan kurva d*(r) untuk MIMO 4×4.</p>
<h4>Batas Cakupan</h4>
<p>Berlaku pada SNR tinggi dengan matriks H Rayleigh i.i.d. tanpa korelasi spasial.</p>
<h4>Keterkaitan</h4>
<p>Menutup Bab 16 dengan kompromi kecepatan vs keandalan nirkabel.</p>
<h4>Kesalahan umum</h4>
<p>Memakai V-BLAST tanpa pengkodean antar-antena sambil mengharapkan diversity order penuh N_t·N_r.</p>
</details>
</details>
<details>
<summary><h2>Bab 17: Teori Informasi Jaringan: MAC, Broadcast, Relay, dan Slepian-Wolf</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas teori Shannon titik-ke-titik ke jaringan multi-pengguna: Multiple Access Channel (MAC), Broadcast Channel (BC), Relay, Interferensi, dan Slepian-Wolf.</p>
<details>
<summary><h3>A. Multiple Access Channel (MAC): Daerah Kapasitas Pentagon dan SIC</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan tiga batas kapasitas MAC dan mencapainya lewat Successive Interference Cancellation (SIC).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Daerah MAC: R₁ ≤ I(X₁; Y|X₂), R₂ ≤ I(X₂; Y|X₁), R₁ + R₂ ≤ I(X₁, X₂; Y).</li>
<li>Gaussian MAC: R₁ ≤ C(P₁/N), R₂ ≤ C(P₂/N), R₁ + R₂ ≤ C((P₁+P₂)/N) dengan C(x) = (1/2)·log₂(1+x).</li>
<li>Rujukan: Cover &amp; Thomas (2006) Bab 15 §15.3; El Gamal &amp; Kim (2011) Bab 4.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Transmisi serentak non-ortogonal (MAC/NOMA) plus SIC mencapai seluruh sisi datar atas pentagon kapasitas di mana R₁ + R₂ = C((P₁+P₂)/N), melampaui TDMA berdaya rata-rata tetap.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung C(P₁/N), C(P₂/N), dan C((P₁+P₂)/N). 2) Tentukan dua titik sudut SIC. 3) Gunakan time-sharing di antara keduanya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Gaussian MAC P₁ = P₂ = 3, N = 1: batas tunggal 1,0 bit, batas jumlah (1/2)log₂(7) ≈ 1,4037 bit. Dua titik sudutnya (0,4037; 1,0) dan (1,0; 0,4037); time-sharing memberi (0,7018; 0,7018) &gt; TDMA (0,5; 0,5). Latihan: Hitung laju TDMA jika daya puncak boleh dinaikkan 2× saat giliran aktif.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada MAC dua pengguna tanpa umpan balik.</p>
<h4>Keterkaitan</h4>
<p>Menjadi dasar teoretis NOMA uplink di jaringan seluler.</p>
<h4>Kesalahan umum</h4>
<p>Mengira TDMA selalu optimal pada MAC; tanpa alokasi daya puncak adaptif, TDMA kalah di sum-rate.</p>
</details>
<details>
<summary><h3>B. Broadcast Channel (BC) Degradasi dan Superposition Coding</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merumuskan daerah kapasitas Gaussian BC via Superposition Coding dan membuktikan keunggulannya atas TDMA.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gaussian BC (N₁ &lt; N₂): X = X₁ + X₂ berdaya αP dan (1−α)P.</li>
<li>Kapasitas: R₁ ≤ C(αP/N₁), R₂ ≤ C((1−α)P/(αP+N₂)) (converse via EPI Bab 9.E).</li>
<li>Rujukan: Cover &amp; Thomas (2006) Bab 15 §15.6; El Gamal &amp; Kim (2011) Bab 5.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pengguna lemah mendekode pesannya dengan menganggap sinyal pengguna kuat sebagai derau ringan, sedangkan pengguna kuat mendekode pesan lemah lebih dulu, mengurangkannya (SIC), lalu mendekode pesannya sendiri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih α ∈ [0, 1]. 2) Hitung R₂ = C((1−α)P/(αP+N₂)). 3) Hitung R₁ = C(αP/N₁).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan P = 10, N₁ = 1, N₂ = 10, dan α = 0,2: R₂ = (1/2)log₂(1 + 8/12) ≈ 0,368 bit dan R₁ = (1/2)log₂(3) ≈ 0,792 bit, jauh mengungguli TDMA pada R₂ sama. Latihan: Mengapa pengguna kuat pasti sanggup mendekode pesan pengguna lemah terlebih dulu?</p>
<h4>Batas Cakupan</h4>
<p>Berlaku eksak pada kelas Degraded BC; BC umum non-degradasi masih terbuka.</p>
<h4>Keterkaitan</h4>
<p>Memperlihatkan dualitas matematis dengan MAC (17.A).</p>
<h4>Kesalahan umum</h4>
<p>Mengira power-domain NOMA di pemancar bekerja tanpa SIC di penerima kuat.</p>
</details>
<details>
<summary><h3>C. Kanal Relai (Relay Channel): Decode-and-Forward vs Amplify-and-Forward</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menuliskan batas Cut-Set dan memilih antara Decode-and-Forward (DF), Compress-and-Forward (CF), atau Amplify-and-Forward (AF).</p>
<h4>Poin bahasan</h4>
<ul>
<li>Batas Cut-Set: C_relay ≤ max_{p(x₁,x₂)} min(I(X₁, X₂; Y), I(X₁; Y, Y₁ | X₂)).</li>
<li>DF unggul saat tautan Sumber→Relai kuat; CF/AF unggul saat Relai lebih dekat ke Tujuan.</li>
<li>Rujukan: Cover &amp; El Gamal (1979, IEEE Trans. Inf. Theory 25(5):572–584); El Gamal &amp; Kim (2011) Bab 16.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Batas Cut-Set membatasi aliran informasi melalui potongan penyiaran sumber dan potongan akses tujuan. DF mencapai batas Cut-Set pada relai terdegradasi fisik, tetapi menjadi bottleneck jika tautan Sumber→Relai lemah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan gain tautan Sumber-Relai dan Relai-Tujuan. 2) Gunakan DF jika Sumber-Relai kuat. 3) Gunakan CF/AF jika Relai dekat Tujuan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kanal relai Gaussian (P₁ = P₂ = 10, N₁ = N = 1, SNR_SD = 10 → C_langsung = 0,5·log₂(11) ≈ 1,730 bit/penggunaan, dan SNR_RD = 40): jika tautan SR kuat (SNR_SR = 160), DF non-koheren mencapai min(0,5·log₂(161), 0,5·log₂(51)) ≈ 2,836 bit/penggunaan, mengalahkan AF (0,5·log₂(1 + 10 + 160×40/201) ≈ 2,711) dan transmisi langsung; sebaliknya jika SR lemah (SNR_SR = 5), DF tercekik di 0,5·log₂(6) ≈ 1,292 (lebih buruk dari langsung!), sedangkan AF/CF menghindari dekoding penuh di relai dan mencapai 0,5·log₂(1 + 10 + 5×40/46) ≈ 1,970 bit/penggunaan (bandingkan kasus kaskade BSC pada Bab 3.D). Latihan: Mengapa CF tidak dibatasi kapasitas tautan Sumber→Relai?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada relai full-duplex dasar dan prinsip AF/DF/CF.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan analisis kaskade Bab 3.D dan mengantar ke interferensi (17.D).</p>
<h4>Kesalahan umum</h4>
<p>Mengira DF selalu lebih baik dari AF/CF di semua posisi relai.</p>
</details>
<details>
<summary><h3>D. Kanal Interferensi (IC): Rezim TIN, Han-Kobayashi, dan Batas 1-Bit</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi rezim optimalitas TIN (interferensi lemah), dekode interferensi (sangat kuat), dan ide Han-Kobayashi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Model Gaussian IC: Y₁ = X₁ + aX₂ + Z₁, Y₂ = bX₁ + X₂ + Z₂.</li>
<li>Interferensi sangat kuat: dekode interferensi dulu tanpa rugi; interferensi sangat lemah: Treat-Interference-as-Noise (TIN) optimal; umum: Han-Kobayashi (dalam 1 bit dari kapasitas, Etkin-Tse-Wang 2008).</li>
<li>Rujukan: El Gamal &amp; Kim (2011) Bab 6; Etkin, Tse &amp; Wang (2008, IEEE Trans. Inf. Theory 54(12):5534–5562).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Di kanal interferensi, TIN optimal saat INR cukup kecil, dekode-dan-kurangkan optimal saat interferensi lebih kuat dari sinyal sendiri, dan skema Han-Kobayashi memecah pesan menjadi bagian privat dan publik untuk mendekati kapasitas umum dalam jarak 1 bit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung SNR dan INR tiap penerima. 2) Jika INR kecil, evaluasi TIN: log₂(1 + SNR/(1 + INR)). 3) Jika INR sangat besar, cek syarat dekode interferensi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua tautan SNR = 100: pada INR = 0,2, TIN memberi log₂(1 + 100/1,2) ≈ 6,40 bps/Hz per tautan (mengalahkan TDMA 3,33 bps/Hz); pada INR = 100, TIN runtuh ke 0,99 bps/Hz. Latihan: Mengapa interferensi sangat kuat lebih mudah ditangani daripada interferensi sedang?</p>
<h4>Batas Cakupan</h4>
<p>Kapasitas eksak IC umum masih terbuka; fokus pada rezim ekstrem dan batas 1-bit.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi peta saluran multi-pengguna sebelum pengkodean terdistribusi (17.E).</p>
<h4>Kesalahan umum</h4>
<p>Menganggap TIN selalu suboptimal; pada interferensi lemah, TIN terbukti mencapai sum-capacity.</p>
</details>
<details>
<summary><h3>E. Pengkodean Sumber Terdistribusi: Teorema Slepian-Wolf dan Wyner-Ziv</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menyatakan daerah laju Slepian-Wolf dan menjelaskan realisasinya memakai sindrom kode linier kanal.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Slepian-Wolf (1973): R₁ ≥ H(X|Y), R₂ ≥ H(Y|X), R₁ + R₂ ≥ H(X, Y) tanpa komunikasi antar-enkoder.</li>
<li>Realisasi sindrom (Wyner): enkoder X mengirim sindrom H·xⁿ dari kode kanal linier; dekoder memakai yⁿ sebagai informasi sisi.</li>
<li>Rujukan: Cover &amp; Thomas (2006) Bab 15 §15.4 &amp; §15.9; Slepian &amp; Wolf (1973, IEEE Trans. Inf. Theory 19(4):471–480).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Meski sensor X tidak melihat data Y, X cukup mengirim pada laju H(X|Y) dan tetap mencapai laju gabungan optimal H(X, Y) di dekoder bersama. Secara konstruktif, Y dipandang sebagai versi berderau dari X, sehingga X hanya perlu mengirim sindrom paritas kode LDPC/Turbo.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung H(X|Y), H(Y|X), dan H(X, Y). 2) Tentukan pasangan laju di daerah pentagon Slepian-Wolf. 3) Pilih kode kanal linier ber-laju kompresi H(X|Y).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dua sensor terhubung oleh BSC(0,11) (H(X) = 1, H(X|Y) = H₂(0,11) ≈ 0,49992 bit): jika Y dikirim pada R₂ = 1 bit, X cukup mengirim sindrom ber-laju 0,50 bit (hemat 50% tanpa komunikasi antar-sensor!). Latihan: Bandingkan bentuk daerah Slepian-Wolf dengan daerah MAC (17.A).</p>
<h4>Batas Cakupan</h4>
<p>Membahas Slepian-Wolf diskrit dan konsep Wyner-Ziv lossy secara ringkas.</p>
<h4>Keterkaitan</h4>
<p>Menutup teori jaringan dan memperlihatkan kesatuan sindrom kompresi-pengkodean.</p>
<h4>Kesalahan umum</h4>
<p>Mengira kompresi terdistribusi membutuhkan komunikasi antar-sensor untuk mencapai laju H(X, Y).</p>
</details>
</details>
<details>
<summary><h2>Bab 18: Rezim Panjang Blok Berhingga (Finite Blocklength) dan Sintesis Sistem Modern</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini membawa teori Shannon ke panjang blok berhingga n = 100–2000 melalui dispersi kanal Polyanskiy-Poor-Verdú (2010), lalu menyintesiskan aplikasi 5G URLLC, satelit, dan serat optik—ditutup peta transisi ke Teori Komputasi.</p>
<details>
<summary><h3>A. Aproksimasi Normal Polyanskiy-Poor-Verdú (2010) dan Dispersi Kanal V</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menerapkan rumus aproksimasi normal R*(n, ε) ≈ C − √(V/n)·Q⁻¹(ε) pada BEC, BSC, dan AWGN.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Aproksimasi Normal (PPV 2010): R*(n, ε) = C − √(V/n)·Q⁻¹(ε) + O((log n)/n).</li>
<li>Dispersi V_BEC = e(1−e); V_BSC = p(1−p)[log₂((1−p)/p)]²; V_AWGN = (P(P+2N)/(2(P+N)²))·(log₂ e)².</li>
<li>Rujukan: Polyanskiy, Poor &amp; Verdú (2010, IEEE Trans. Inf. Theory 56(5):2307–2359); Tan (2014, Asymptotic Estimates in Information Theory with Non-Vanishing Error Probabilities, Found. Trends Commun. Inf. Theory 11(1–2):1–184).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Pada panjang blok berhingga n, varians kerapatan informasi i(X; Y) menghasilkan penalti laju sebesar √(V/n)·Q⁻¹(ε) di bawah kapasitas asimtotik C (ditambah suku kecil O((log n)/n)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung C dan V. 2) Ambil Q⁻¹(ε) (untuk ε = 10⁻³, Q⁻¹ ≈ 3,0902; ε = 10⁻⁵, Q⁻¹ ≈ 4,2649). 3) Hitung R*(n, ε) ≈ C − √(V/n)·Q⁻¹(ε).</p>
<h4>Contoh &amp; latihan</h4>
<p>AWGN riil SNR = 3 (C = 1,0000): V = (15/32)·(log₂ e)² ≈ 0,9756 bit²; pada n = 1000, ε = 10⁻³, R* ≈ 1,0000 − √(0,9756/1000)×3,0902 ≈ 0,9035 bit (rugi ~10%). Pada BEC(0,5) (V = 0,25), n = 400, ε = 10⁻³ memberi R* ≈ 0,4227 bit. Latihan: Hitung n agar R*(n, 10⁻⁵) ≥ 0,95 pada AWGN(SNR = 3).</p>
<h4>Batas Cakupan</h4>
<p>Aproksimasi normal akurat untuk n ≥ 100; untuk n &lt; 50 gunakan batas RCU dan Meta-Converse.</p>
<h4>Keterkaitan</h4>
<p>Menyempurnakan Bab 7.E dan memberi tolok ukur sejati untuk kode Polar blok pendek.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur kode blok pendek n = 128 terhadap C (n → ∞) lalu menganggap selisih ~1,5 dB sebagai cacat kode, padahal itu hukum dispersi √(V/n).</p>
</details>
<details>
<summary><h3>B. Perbandingan Perilaku Blok Pendek pada BEC, BSC, dan AWGN</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membandingkan rasio efisiensi R*(n, ε)/C dan menggunakan batas Meta-Converse sebagai tolok ukur desain kode.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Limit SNR tinggi AWGN: V_AWGN → (1/2)(log₂ e)² ≈ 1,0407 bit², sementara C → ∞.</li>
<li>Pada SNR rendah atau target ε sangat kecil (10⁻⁵), blok pendek n = 128 kehilangan 1–2 dB E_b/N₀ dibanding batas asimtotik.</li>
<li>Rujukan: Polyanskiy, Poor &amp; Verdú (2010) §III–IV; Coskun et al. (2019, Phys. Commun. 34:66–79).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio kerugian relatif (C − R*)/C membesar saat n mengecil, ε diperketat, atau SNR rendah. Membandingkan kandidat kode terhadap kurva Meta-Converse memisahkan penalti fisik dari kekurangan dekoder.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung η_FBL = R*(n, ε)/C. 2) Konversi selisih laju ke selisih dB pada kurva C(SNR). 3) Bandingkan kinerja Polar SCL/BCH terhadap R*(n, ε).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk k = 64, n = 128 (R = 0,5) pada BI-AWGN target BLER 10⁻⁴: batas Shannon (n→∞) 0,19 dB, batas Meta-Converse n = 128 adalah ~2,1 dB, dan kode Polar+CRC8 (SCL L=16) mencapai ~2,4 dB (hanya 0,3 dB dari batas fisik!). Latihan: Hitung kerugian persentase pada BEC(0,5) untuk n = 100, ε = 10⁻² (Q⁻¹ = 2,3263).</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada interpretasi efisiensi blok pendek tanpa evaluasi numerik Meta-Converse penuh.</p>
<h4>Keterkaitan</h4>
<p>Melengkapi Subbab 18.A dan mengantar desain 5G URLLC di 18.C.</p>
<h4>Kesalahan umum</h4>
<p>Membandingkan E_b/N₀ kode n = 128 secara langsung dengan kurva waterfall LDPC n = 64.800.</p>
</details>
<details>
<summary><h3>C. Desain Komunikasi 5G URLLC dan IoT Berlatensi Ultra-Rendah</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merancang anggaran tautan paket pendek URLLC menggunakan Polar/BCH, mini-slot OFDM, dan keragaman antena/frekuensi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Target 5G URLLC: k ~ 256 bit, BLER ≤ 10⁻⁵, latensi ≤ 1 ms.</li>
<li>Mitigasi outage fading: slow fading 1×1 butuh &gt; 44 dB pada BLER 10⁻⁵; MIMO + keragaman frekuensi menurunkannya puluhan dB.</li>
<li>Rujukan: Durisi, Koch &amp; Popovski (2016, Proc. IEEE 104(9):1711–1726); 3GPP TS 38.212 / TS 38.214.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Karena latensi ≤ 1 ms melarang blok panjang atau banyak retransmisi HARQ, URLLC menanggung penalti dispersi blok pendek (~0,3–1,5 dB) dan wajib memakai keragaman spasial/frekuensi tinggi untuk menekan outage.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung n dari durasi mini-slot. 2) Evaluasi R*(n, 10⁻⁵). 3) Pastikan diversity order ≥ 4 pada kanal fading.</p>
<h4>Contoh &amp; latihan</h4>
<p>Paket 256 bit di mini-slot 0,25 ms (n = 512 simbol QPSK, R_kode = 1/4): di AWGN rugi dispersi hanya ~0,3 dB, namun di Rayleigh 1×1 butuh &gt; 44 dB! Dengan MIMO 4×2 dan 2-band diversity, kebutuhan SNR turun ke ~10 dB. Latihan: Mengapa HARQ tradisional berisiko melanggar batas 1 ms URLLC?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada lapisan fisik; penjadwalan grant-free MAC berada di luar cakupan.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan dispersi (18.A), Polar (Bab 14), dan MIMO (Bab 16) dalam satu kasus nyata.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung anggaran URLLC hanya memakai rumus AWGN asimtotik tanpa memperhitungkan outage fading dan dispersi.</p>
</details>
<details>
<summary><h3>D. Sintesis Rekayasa Lintas Domain: Deep-Space, Satelit, dan Serat Optik Koheren</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Memilih kombinasi konstelasi dan kode sesuai rezim operasi (terbatas daya vs terbatas pita) pada deep-space, DVB-S2X, dan optik 800G.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Deep-Space (CCSDS): rezim terbatas daya (SNR &lt; 0 dB), BPSK/QPSK + LDPC/Turbo laju rendah mengejar −1,59 dB.</li>
<li>Satelit (DVB-S2X): 8/16/32-APSK + BCH outer + LDPC panjang 64.800; Optik 400G/800G: 64-QAM + PCS (tutup celah 1,53 dB) + LDPC/Staircase.</li>
<li>Rujukan: Costello &amp; Forney (2007, Proc. IEEE 95(6):1150–1177); Böcherer, Steiner &amp; Schulte (2015, IEEE Trans. Commun. 63(12):4651–4665).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Meski medium fisiknya berbeda jauh, misi luar angkasa dalam, penyiaran satelit, dan serat optik koheren tunduk pada bidang (E_b/N₀, η) yang sama dan memilih pasangan konstelasi-kode sesuai hambatan utamanya.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan η target. 2) Identifikasi hambatan (daya vs shaping 1,53 dB vs non-linearitas). 3) Pilih modulasi dan kode.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada sistem optik 800G (100 Gbaud × 2 polarisasi × target 4 bit bersih/simbol = 800 Gbps), mengaktifkan PCS Maxwell-Boltzmann pada 64-QAM menutup celah shaping ~1 dB (dari total batas asimtotik 1,53 dB) dan memperpanjang jarak kabel bawah laut ~25–30%; sebaliknya di wahana antariksa (SNR &lt; 0 dB), PCS tak berguna karena BPSK hanya punya satu tingkat amplitudo. Latihan: Mengapa DVB-S2X memilih APSK melingkar ketimbang QAM persegi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perbandingan arsitektur sistem di bidang efisiensi spektral.</p>
<h4>Keterkaitan</h4>
<p>Menyatukan Bab 11 (batas −1,59 dB), Bab 12 (PCS 1,53 dB), dan Bab 15 (peta kode).</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan PCS pada BPSK/QPSK yang semua titiknya berenergi sama.</p>
</details>
<details>
<summary><h3>E. Penutup Rumpun Teori Informasi dan Peta Transisi Menuju Teori Komputasi</h3></summary>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Merangkum kesatuan Hukum Sumber H(S) dan Kapasitas C serta menghubungkan kompleksitas dekoding ke kelas kompleksitas P vs NP.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Sintesis Buku 18–21: Entropi H(S) membatasi kompresi (Buku 18–19), kode koreksi galat nyata dibangun di Buku 20, sedangkan Kapasitas C membatasi transmisi andal (Buku 21) dengan H(S) &lt; C menyatukan keduanya.</li>
<li>Jembatan ke Teori Komputasi: dekoding kode linier umum adalah NP-complete (Berlekamp-McEliece-van Tilborg 1978), sehingga kode modern (Polar O(N log N), LDPC BP) hadir untuk menaklukkan kompleksitas waktu polinomial.</li>
<li>Rujukan: Cover &amp; Thomas (2006, Ed. 2) Bab 14 (Kolmogorov Complexity); Sipser (2012, Introduction to the Theory of Computation, Ed. 3, ISBN 978-1133187790) Bab 1 &amp; Bab 7.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Seluruh perjalanan dari entropi hingga kapasitas AWGN, Water-Filling, Polar, MIMO, Jaringan, dan Blok Berhingga kini tuntas. Tantangan berikutnya—bagaimana menjalankan komputasi dekoding dalam waktu polinomial—membuka gerbang menuju Rumpun Teori Komputasi dan Kompleksitas (Buku 12).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tinjau 4 pilar teori informasi: H(X), I(X;Y), C, dan R(D). 2) Hubungkan kompleksitas dekoding ML eksponensial dengan batas NP-completeness menuju studi automata dan mesin Turing.</p>
<h4>Contoh &amp; latihan</h4>
<p>Masalah Bounded Distance Decoding pada kode linier acak terbukti NP-complete (Berlekamp et al., 1978), menjelaskan mengapa riset pengkodean selama 60 tahun berfokus menurunkan kompleksitas dari O(2^(nR))—misalnya pada n = 100, R = 0,5, dekoding brute-force ML membutuhkan 2⁵⁰ ≈ 1,13 × 10¹⁵ perbandingan kata kode—menjadi O(n log n) pada kode Polar (pada N = 128 hanya 128 × 7 = 896 langkah operasi!). Latihan: Susun peta hubungan antara entropi Shannon, jarak minimum, dan kompleksitas waktu polinomial.</p>
<h4>Batas Cakupan</h4>
<p>Berperan sebagai penutup Buku 21 dan jembatan resmi ke Buku 12 (Teori Komputasi dan Kompleksitas).</p>
<h4>Keterkaitan</h4>
<p>Menuntaskan Rumpun Teori Informasi dan Kompresi Data dalam cabang Algoritma dan Struktur Data.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap teori informasi hanya soal fisika sinyal tanpa kaitan dengan ilmu komputer teoretis.</p>
</details>
</details>
