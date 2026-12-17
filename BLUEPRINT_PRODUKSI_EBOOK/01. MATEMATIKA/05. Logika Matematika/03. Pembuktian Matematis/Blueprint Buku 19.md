<h1>Induksi Kuat dan Definisi Rekursif</h1>

<p><strong>Catatan:</strong> Blueprint ini merancang struktur buku <em>Induksi Kuat dan Definisi Rekursif</em> (Bidang 01. MATEMATIKA — Cabang 05. Logika Matematika — Rumpun 03. Pembuktian Matematis). Cakupan buku meliputi keterbatasan induksi biasa, Prinsip Induksi Kuat, Prinsip Terurut Baik (Well-Ordering Principle), faktorisasi dan Teorema Dasar Aritmetika, barisan Fibonacci dan rekurensi linear, permainan kombinatorik dan Sprague-Grundy, fondasi definisi rekursif, himpunan dan bahasa formal rekursif, fungsi Euclid/Ackermann/Catalan, induksi struktural pada string/pohon/ekspresi, diagnosis kesalahan klasik, workshop pembuktian, perbandingan strategi induksi, pemodelan rekursif termasuk Teorema Lamé, serta kajian kasus tukar uang koin dan Teorema Frobenius.</p>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> induksi kuat, Prinsip Terurut Baik, definisi rekursif, induksi struktural, dan pembuktian sifat formula/objek rekursif; induksi matematis dasar menjadi milik Buku 18, implementasi algoritma rekursif lanjut dan struktur data memori menjadi milik cabang Ilmu Komputer, serta semantik tabel kebenaran formula proposisi menjadi milik Buku 07.</p>

<details>
<summary><h2>Bab 1: Batas Induksi Biasa dan Motivasi Asumsi Kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara presisi titik gagal induksi matematis biasa ketika langkah transisi menuntut lebih dari satu pendahulu, lalu memotivasi perluasan hipotesis induksi tanpa mengulang prosedur induksi dasar Buku 18.</p>

  <details>
  <summary><h3>A. Ketergantungan tunggal P(k) menuju P(k+1)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan kembali kontrak logis satu langkah pada induksi biasa sebagai patokan pembanding sebelum masuk ke kasus banyak pendahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan ketergantungan tunggal implikasi P(k) → P(k+1) pada suatu klaim aritmetika dan mengidentifikasi alasan rantai domino tersebut putus bila suku sebelumnya belum cukup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur implikasi lokal P(k) → P(k+1) yang hanya membuka satu kotak informasi.</li>
    <li>Perbedaan peran basis tunggal n0 dengan sifat tertutup operasi suksesor k ↦ k+1.</li>
    <li>Identifikasi predikat yang ekspresi langkah selanjutnya merujuk tepat pada indeks k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat P(n) berindeks n ∈ ℤ_{≥ n0}; hipotesis induksi lemah (HIL) mengasumsikan P(k) benar untuk satu bilangan bulat tetap k ≥ n0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang bentuk eksplisit P(k) dan P(k+1). 2. Tandai setiap suku dalam P(k+1) yang indeksnya lebih kecil dari k+1. 3. Periksa apakah seluruh indeks yang muncul hanya {k}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada identitas jumlah deret 1+3+…+(2n−1)=n², langkah k+1 hanya memerlukan satu suku sebelumnya yaitu P(k): (k²)+(2k+1)=(k+1)². Latihan: Periksa himpunan indeks pendahulu yang dibutuhkan untuk membuktikan 2^n &gt; n untuk n ≥ 1. Kunci: Hanya {k}, sebab 2^{k+1}=2·2^k &gt; 2k ≥ k+1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau struktur ketergantungan indeks satu titik; teknik pengerjaan lengkap induksi biasa sudah tuntas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung dari Buku 18 (Induksi Matematis Dasar) menuju keterbatasan pada Subbab 1.B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kegagalan induksi biasa berarti pernyataan target pasti salah, padahal sering kali hanya asumsi hipotesisnya yang terlalu sempit.</p>
  </details>

  <details>
  <summary><h3>B. Kebuntuan saat langkah bergantung pada dua kasus sebelumnya</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kegagalan struktural HIL pada relasi yang menuntut dua nilai pendahulu sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara eksplisit mengapa pembuktian klaim yang memuat relasi orde dua macet ketika hanya P(k) yang tersedia sebagai premis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Analisis barisan a_n = a_{n-1} + a_{n-2} dengan syarat awal a_0 = 1, a_1 = 2.</li>
    <li>Munculnya dua variabel tak diketahui (a_k dan a_{k-1}) saat menilai P(k+1).</li>
    <li>Kebutuhan minimum dua basis awal agar transisi pertama k=1 tidak melompat ke indeks negatif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketergantungan orde dua berarti evaluasi P(k+1) membutuhkan kebenaran pasangan berurutan (P(k−1) ∧ P(k)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan n = k+1 ke dalam rumus rekurensi. 2. Kelompokkan seluruh suku berindeks &lt; k+1. 3. Jika muncul k−1, nyatakan HIL tak mencukupi tanpa asumsi tambahan P(k−1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_0=1, a_1=2, a_n = 2a_{n-1} − a_{n-2}, klaim a_n = n+1 membutuhkan a_{k+1}=2a_k−a_{k-1}=2(k+1)−k=k+2; HIL saja tak memberi nilai a_{k-1}. Latihan: Tentukan pasangan indeks pendahulu untuk membuktikan b_n ganjil bila b_1=1, b_2=3, b_n = b_{n-1} + 2b_{n-2}. Kunci: {k, k−1}, dengan dua basis n=1 dan n=2.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas diagnosis kebutuhan dua kasus saja; bukti penuh rumus eksplisit barisan Fibonacci dibahas khusus di Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan analisis satu-titik Subbab 1.A dan menyiapkan konsep basis rentang pada Bab 2. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Diam-diam memakai P(k−1) di dalam langkah induksi padahal di awal langkah hanya menyatakan asumsi untuk P(k).</p>
  </details>

  <details>
  <summary><h3>C. Faktorisasi bilangan bulat yang melompat ke pembagi jauh lebih kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengilustrasikan situasi ketika indeks pendahulu tidak berjarak tetap (k−1 atau k−2), melainkan bergantung pada pembagi non-trivial bilangan komposit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi loncatan indeks dinamis a, b ∈ {2,…,k} pada pemecahan bilangan komposit k+1 = a·b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan jarak loncatan tetap (k−c) dengan loncatan bergantung-nilai (pembagi sejati).</li>
    <li>Pemecahan 12 = 3 × 4 yang tidak menyentuh 11 sama sekali.</li>
    <li>Ketidakmungkinan menetapkan jumlah basis tetap untuk menangkap semua lompatan faktorisasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan komposit m &gt; 1 memiliki pasangan faktor a, b ∈ ℤ dengan 1 &lt; a &lt; m dan 1 &lt; b &lt; m sehingga m = ab.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji apakah k+1 prima atau komposit. 2. Bila komposit, tulis k+1 = a·b dengan 2 ≤ a, b ≤ k. 3. Perhatikan bahwa a dan b dapat berjarak sangat jauh dari k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan m = 100 merupakan hasil kali prima, faktorisasi 100 = 4 × 25 melompat ke indeks 4 dan 25, melewati 74 nilai di antaranya. Latihan: Cari dua pemecahan non-trivial dari 36 dan tunjukkan bahwa keduanya tak pernah merujuk pada 35. Kunci: 36 = 4 × 9 dan 36 = 6 × 6; semua faktor berada pada rentang [2, 35] dan jauh di bawah 35.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membuktikan Teorema Dasar Aritmetika secara lengkap; pembuktian eksistensi dan ketunggalan diserahkan ke Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas motivasi Bab 1 dari loncatan tetap (1.B) ke loncatan variabel acak terbatas. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan setiap pembuktian sifat bilangan bulat cukup memeriksa faktorisasi n+1 lewat n.</p>
  </details>

  <details>
  <summary><h3>D. Permainan pengurangan dan indeks lompat tak tetap</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan analisis langkah permainan sebagai contoh intuitif lompatan mundur yang tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan pohon keadaan berukuran kecil dari suatu permainan pengurangan sederhana untuk melihat rentang lompatan mundur ke banyak posisi awal sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan pengurangan 1, 2, atau 3 batu per giliran dari tumpukan n batu.</li>
    <li>Keterhubungan posisi n dengan tiga posisi lebih kecil {n−1, n−2, n−3}.</li>
    <li>Penggunaan label Menang (M) dan Kalah (K) mundur menuju keadaan terminal n=0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Posisi kalah (P-position) adalah keadaan ketika pemain yang akan melangkah tidak punya opsi menuju posisi kalah lawan; posisi menang (N-position) memiliki minimal satu langkah ke posisi kalah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai n=0 sebagai K (bila pemain tak bisa melangkah kalah). 2. Untuk n ≥ 1, periksa apakah ada d ∈ {1,2,3} sehingga n−d ≥ 0 berstatus K. 3. Jika ada, n berstatus M; jika tidak, n berstatus K.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada permainan ambil 1–3 batu (yang mengambil terakhir menang), n=0→K, n=1,2,3→M, n=4→K, n=5,6,7→M, n=8→K. Latihan: Tentukan status n=9 dan n=12 serta himpunan indeks pendahulu yang dirujuk pada langkah n=12. Kunci: n=9 berstatus M (ambil 1 ke 8); n=12 berstatus K sebab 11, 10, 9 semuanya M.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau contoh motivasi skala kecil; teori invarian dan strategi pemenang dibahas sistematis pada Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan contoh aplikasi non-aljabar yang melengkapi faktorisasi (1.C). Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan posisi n=4 sebagai menang hanya karena n=1 dapat dikalahkan, tanpa memeriksa seluruh opsi {1,2,3}.</p>
  </details>

  <details>
  <summary><h3>E. Perbedaan logis implikasi satu-titik dan implikasi seluruh-pendahulu</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan logika predikat antara hipotesis lemah dan hipotesis kuat sebagai penutup bab motivasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan formula berkuantor untuk kedua bentuk implikasi induksi dan membandingkan kemudahan penurunan langkah induktifnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kuantor HIL: ∀k ≥ n0, P(k) → P(k+1).</li>
    <li>Bentuk kuantor HIK: ∀k ≥ n0, (∀j ∈ {n0,…,k}, P(j)) → P(k+1).</li>
    <li>Alasan mengapa memperluas anteseden mempermudah penurunan konsekuen tanpa melemahkan ketepatan logis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Anteseden konjungtif pada induksi kuat ditulis ⋀_{j=n0}^{k} P(j); implikasi A → B makin mudah dibuktikan ketika A semakin kuat (mengandung lebih banyak informasi benar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis implikasi HIL dan HIK berdampingan. 2. Bandingkan himpunan informasi yang tersedia di ruas kiri. 3. Pastikan himpunan kasus j selalu dibatasi di bawah oleh n0 agar tidak merujuk keluar domain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika P(k) benar dan kita juga tahu P(n0),…,P(k−1) benar, maka bukti P(k) → P(k+1) otomatis sah dipakai sebagai kasus khusus HIK. Latihan: Mengapa pernyataan HIK tidak berarti 'mengandaikan apa yang ingin dibuktikan' (circular reasoning)? Kunci: Karena untuk k+1, hipotesis hanya mencakup j ≤ k (strictly smaller), bukan j = k+1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ekuivalensi penuh kedua prinsip tidak dituntaskan di sini; dikerjakan di Bab 2 dan Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup motivasi Bab 1 dan langsung melandasi definisi formal di Bab 2. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan rentang kuantor j ≤ k+1 di dalam hipotesis induksi kuat sehingga jatuh ke penalaran melingkar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Prinsip Induksi Kuat dan Prinsip Terurut Baik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan Prinsip Induksi Kuat secara aksiomatis, menjelaskan kebutuhan basis rentang, serta membuktikan hubungannya dengan Prinsip Terurut Baik (Well-Ordering Principle) pada bilangan bulat nonnegatif.</p>

  <details>
  <summary><h3>A. Perumusan formal Prinsip Induksi Kuat (Second Principle)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan versi resmi induksi kuat lengkap untuk domain integer mulai dari titik awal sembarang n0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatakan dua syarat formal Prinsip Induksi Kuat beserta bentuk logisnya dan membedakan varian dengan basis eksplisit vs basis implisit (kosong).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan resmi (P(n0) ∧ ∀k≥n0 [(∀j, n0≤j≤k → P(j)) → P(k+1)]) → ∀n≥n0 P(n).</li>
    <li>Varian kompak tanpa basis eksplisit: ∀m≥n0 [(∀j, n0≤j&lt;m → P(j)) → P(m)].</li>
    <li>Penggunaan terminologi baku: induksi kuat, induksi lengkap, atau prinsip kedua.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk n0 ∈ ℤ tetap dan predikat P(n) atas domain ℤ_{≥ n0}, himpunan kebenaran T = {n ∈ ℤ_{≥ n0} : P(n) benar}.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan domain terurut baik dengan elemen minimum n0. 2. Buktikan basis P(n0). 3. Ambil k ≥ n0 sembarang, asumsikan P(j) benar untuk setiap n0 ≤ j ≤ k, lalu buktikan P(k+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada varian kompak, untuk m = n0 kondisi j &lt; n0 dalam ℤ_{≥ n0} adalah kosong (vacuously true), sehingga pembuktian implikasi langsung menuntut bukti P(n0) tanpa asumsi apa pun. Latihan: Tulis bentuk formal Prinsip Induksi Kuat untuk domain n ≥ 3. Kunci: [P(3) ∧ ∀k≥3 ((∀j, 3≤j≤k → P(j)) → P(k+1))] → ∀n≥3 P(n).</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada domain bilangan bulat dengan batas bawah n0; tidak berlaku untuk himpunan ℝ atau ℚ dengan urutan biasa.</p>
  <h4>Keterkaitan</h4>
  <p>Mengformalkan gagasan yang dimotivasi di Bab 1 dan dipakai sebagai template di Bab 3. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa Prinsip Induksi Kuat berlaku pada seluruh bilangan rasional positif karena setiap dua rasional masih bisa diurutkan.</p>
  </details>

  <details>
  <summary><h3>B. Peran basis ganda atau basis rentang [n0, n1]</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan langkah induksi membutuhkan lebih dari satu kasus basis berturut-turut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan secara tepat batas atas basis n1 berdasarkan selisih indeks terjauh pada langkah induktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan penentuan lebar basis: jika langkah k+1 mundur sejauh r (memakai k+1−r), maka perlu r basis berturut-turut.</li>
    <li>Verifikasi bahwa setiap k ≥ n1 menjamin k+1−r ≥ n0.</li>
    <li>Perbedaan basis wajib dengan verifikasi ekstra untuk tujuan pedagogis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis rentang [n0, n1] terdiri atas pembuktian langsung P(n0), P(n0+1), …, P(n1) sehingga langkah induktif dimulai dari k ≥ n1 (yakni m = k+1 ≥ n1+1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan langkah mundur maksimum r pada argumen induktif. 2. Setel n1 = n0 + r − 1. 3. Uji P(n) langsung untuk n = n0, n0+1, …, n1. 4. Jalankan langkah induktif untuk m ≥ n1 + 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menunjukkan setiap n ≥ 8 dapat dibentuk dari koin 3 dan 5, argumen P(m) ← P(m−3) memiliki r = 3, sehingga butuh basis n ∈ {8, 9, 10}. Latihan: Berapa banyak basis minimal jika langkah induktif menggunakan P(m−4)? Kunci: 4 basis berturut-turut (n0, n0+1, n0+2, n0+3).</p>
  <h4>Batas Cakupan</h4>
  <p>Contoh koin di sini hanya untuk menghitung lebar basis; kajian menyeluruh Frobenius dan koin ada di Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 2.A dengan ketelitian desain langkah induksi di Bab 3. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji n=8 dan n=9 lalu mengklaim P(m−3) sah untuk semua m ≥ 10, padahal saat m=10 nilai m−3=7 keluar dari domain.</p>
  </details>

  <details>
  <summary><h3>C. Prinsip Terurut Baik (Well-Ordering Principle) pada bilangan bulat nonnegatif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan WOP sebagai sifat dasar himpunan bilangan cacah ℕ = {0, 1, 2, …}.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengenali himpunan mana yang terurut baik dan memakai WOP untuk menyusun strategi bukti elemen terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: setiap himpunan bagian tak kosong S ⊆ ℕ mempunyai elemen terkecil m ∈ S.</li>
    <li>Contoh tandingan: ℤ, ℚ_{&gt;0}, dan interval terbuka (0, 1) tidak terurut baik terhadap ≤.</li>
    <li>Kaitan ketiadaan barisan turun tak hingga a_1 &gt; a_2 &gt; a_3 &gt; … di ℕ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen m ∈ S disebut elemen minimum (least element) bila ∀x ∈ S berlaku m ≤ x. Himpunan (A, ≤) terurut baik bila setiap subhimpunan tak kosongnya memiliki elemen minimum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan himpunan penyangkal S = {n ∈ ℕ : ¬P(n)}. 2. Andaikan S ≠ ∅. 3. Ambil elemen terkecil m = min(S). 4. Hasilkan elemen s ∈ S dengan s &lt; m untuk memperoleh kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Himpunan S = {3k + 1 : k ∈ ℕ, k ≥ 2} = {7, 10, 13, …} punya minimum 7. Sebaliknya, T = {1/n : n ∈ ℤ^+} ⊆ ℚ_{&gt;0} tak punya elemen minimum. Latihan: Buktikan tidak ada bilangan bulat positif x dengan 0 &lt; x &lt; 1 menggunakan WOP. Kunci: Misalkan S = {x ∈ ℤ^+ : 0 &lt; x &lt; 1} ≠ ∅ dan m = min(S). Maka 0 &lt; m² &lt; m &lt; 1, sehingga m² ∈ S namun m² &lt; m, kontradiksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas WOP pada bilangan bulat dengan urutan biasa ≤; pengurutan baik transfinit dan Aksioma Pilihan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat untuk pembuktian ekuivalensi pada Subbab 2.D. Sumber: Brilliant Math &amp; Science Wiki, 'The Well-ordering Principle' (https://brilliant.org/wiki/the-well-ordering-principle/).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan WOP pada himpunan S tanpa terlebih dahulu memastikan bahwa S ≠ ∅.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian ekuivalensi WOP dengan induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara formal bahwa WOP dan Prinsip Induksi Kuat sama-sama kuat secara logika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun bukti dua arah WOP ⇒ Induksi Kuat dan Induksi Kuat ⇒ WOP tanpa penalaran melingkar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah 1 (WOP ⇒ SPI): misalkan himpunan penyangkal S tak kosong, ambil minimum m, lalu pakai hipotesis j &lt; m.</li>
    <li>Arah 2 (SPI ⇒ WOP): ambil S ⊆ ℕ tanpa elemen minimum, buktikan ∀n ∈ ℕ, n ∉ S via induksi kuat.</li>
    <li>Implikasi filosofis: WOP, induksi biasa, dan induksi kuat mengekspresikan sifat struktural yang sama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua prinsip aksiomatis A dan B ekuivalen secara logis (A ⇔ B) bila A ⊢ B dan B ⊢ A sama-sama dapat diturunkan dalam logika predikat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. WOP ⇒ SPI: Asumsikan (1) P(0) dan (2) ∀k [(∀j≤k, P(j)) → P(k+1)]. Bentuk S={n:¬P(n)}; jika S≠∅, m=min(S)&gt;0; maka semua j&lt;m berada di luar S sehingga P(m) benar, kontradiksi. 2. SPI ⇒ WOP: Misalkan S tanpa minimum; definisikan P(n)≡(n∉S). Jika ∀j≤k, j∉S maka k+1 tak mungkin di S (bila ada, ia menjadi minimum), jadi ∀n, n∉S sehingga S=∅.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada langkah SPI ⇒ WOP untuk n=0, bila 0 ∈ S maka 0 otomatis menjadi elemen minimum S karena tidak ada anggota ℕ lebih kecil dari 0, bertentangan dengan asumsi S tak punya minimum. Latihan: Mengapa pada arah WOP ⇒ SPI, kita harus memeriksa m ≠ 0 sebelum menulis m = k + 1? Kunci: Agar k = m − 1 tetap berada dalam domain ℕ = {0, 1, 2, …}.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menuntaskan ekuivalensi dua arah WOP ↔ SPI; siklus segitiga lengkap dengan induksi lemah disatukan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Subbab 2.A dan 2.C; menjadi dasar pertukaran metode di Bab 16 dan 18. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai WOP secara tersirat ketika membuktikan arah SPI ⇒ WOP sehingga buktinya menjadi sirkular.</p>
  </details>

  <details>
  <summary><h3>E. Ilustrasi representasi biner melalui asumsi seluruh bilangan lebih kecil</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan kekuatan induksi kuat pada satu teorema nyata bilangan bulat sebelum masuk ke teknik penulisan Bab 3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan eksistensi penulisan setiap bilangan asli positif n sebagai jumlah pangkat dua berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus n = 1 = 2^0 sebagai titik awal.</li>
    <li>Pembagian paritas: n genap (m = 2t) vs n ganjil (m = 2t + 1) dengan t &lt; m.</li>
    <li>Penerapan hipotesis induksi kuat langsung pada t yang jauh lebih kecil dari m−1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Representasi biner n = ∑_{i=0}^{r} b_i 2^i dengan b_i ∈ {0, 1} dan b_r = 1; setara dengan menyatakan n sebagai jumlah bilangan pangkat dua berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=1: 1 = 2^0. 2. Langkah kuat: ambil m ≥ 2, asumsikan semua 1 ≤ j &lt; m punya representasi biner. 3. Jika m = 2t (1 ≤ t &lt; m), kalikan representasi t dengan 2 (semua pangkat naik 1 sehingga tetap berbeda). 4. Jika m = 2t+1, kalikan representasi t dengan 2 lalu tambahkan 2^0 (karena pangkat hasil kali minimal 2^1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 13 (ganjil), t = 6. Karena 6 = 2^2 + 2^1, maka 13 = 2(2^2 + 2^1) + 2^0 = 2^3 + 2^2 + 2^0. Latihan: Ulangi langkah induksi untuk m = 22. Kunci: 22 = 2·11; 11 = 2^3+2^1+2^0; maka 22 = 2^4+2^2+2^1.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas eksistensi representasi biner; pembuktian ketunggalan dan basis-b umum dikaji pada Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan bukti nyata pertama menggunakan Prinsip Induksi Kuat penuh. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membuktikan bahwa pangkat 2^0 tidak berbenturan dengan suku-suku pangkat dua hasil perkalian 2·t.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Struktur Penulisan Bukti Induksi Kuat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan anatomi bukti induksi kuat dari penetapan predikat, rentang hipotesis, pemisahan kasus batas bawah, hingga penutupan formal yang dapat diaudit pembaca.</p>

  <details>
  <summary><h3>A. Pemilihan predikat P(n) dan penentuan titik awal n0</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pernyataan matematis diterjemahkan secara tepat menjadi fungsi proposisi P(n).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan predikat P(n) secara eksplisit tanpa ambiguitas kuantor serta memilih nilai n0 terkecil yang membuat klaim bernilai benar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengubah kalimat verbal universal menjadi ∀n ≥ n0, P(n).</li>
    <li>Memeriksa apakah P(n) mengandung kuantor internal (seperti ∃x, y ∈ ℕ).</li>
    <li>Uji empiris beberapa bilangan bulat awal untuk menemukan batas bawah n0 sejati.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat P(n) adalah pernyataan terbuka atas variabel bulat n yang bernilai benar atau salah untuk tiap nilai n ≥ n0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isolasi variabel induksi utama n (bila ada dua variabel, tetapkan yang lain sebagai parameter tetap atau universal). 2. Tulis: 'Misalkan P(n) menyatakan bahwa …'. 3. Cek nilai kebenaran pada n = 0, 1, 2, … hingga klaim stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pernyataan 'setiap bilangan bulat lebih dari 1 merupakan hasil kali bilangan prima' diterjemahkan menjadi P(n): '∃ prima p_1,…,p_t (t≥1) sehingga n = p_1…p_t', dengan n0 = 2. Latihan: Tentukan P(n) dan n0 untuk klaim 'n² &gt; 2n + 1'. Kunci: n=2 gagal (4 &gt; 5 salah); n=3 benar (9 &gt; 7); jadi n0 = 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemilihan strategi induksi struktural pada himpunan tak linear (dibahas di Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti formalisme Bab 2 menjadi langkah pertama penulisan rapi. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'Misalkan P(n) = 2^n &gt; n' padahal P(n) adalah proposisi, bukan rumus bilangan; lebih baik gunakan tanda titik dua.</p>
  </details>

  <details>
  <summary><h3>B. Pernyataan hipotesis induksi kuat beserta rentang variabel j</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kekeliruan nama variabel yang sering membuat hipotesis terdengar seperti mengandaikan seluruh teorema.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan blok hipotesis induksi kuat dengan memisahkan variabel batas tetap k dari variabel indeks j.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan ketat peran n (kuantor teorema), k (batas sementara), dan j (indeks yang diasumsikan).</li>
    <li>Penulisan eksplisit kedua batas interval: n0 ≤ j ≤ k.</li>
    <li>Penandaan target pembuktian langsung sesudah hipotesis: 'Akan dibuktikan P(k+1)'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Hipotesis Induksi Kuat (HIK): 'Ambil sembarang k ∈ ℤ dengan k ≥ n1. Andaikan P(j) benar untuk seluruh bilangan bulat j yang memenuhi n0 ≤ j ≤ k.'</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deklarasikan variabel k sembarang di atas batas n1. 2. Nyatakan secara tegas himpunan {j ∈ ℤ : n0 ≤ j ≤ k}. 3. Hindari menulis 'Andaikan P(n) benar untuk semua n'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan klaim atas n ≥ 2, tulis: 'Ambil k ≥ 2 sembarang. Andaikan P(j) benar untuk setiap bilangan bulat j dengan 2 ≤ j ≤ k. Akan ditunjukkan P(k+1) benar.' Latihan: Koreksi kalimat cacat 'Andaikan P(n) benar untuk semua n ≤ k'. Kunci: Batas bawah hilang; perbaiki menjadi 'Andaikan P(j) benar untuk setiap bilangan bulat j dengan n0 ≤ j ≤ k'.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada sintaksis hipotesis bilangan bulat; hipotesis untuk sub-objek pohon/string dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung penetapan P(n) (3.A) ke tahap eksekusi deduktif (3.C). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan simbol yang sama (n) untuk parameter bebas di dalam HIK sekaligus kuantor global pada kesimpulan.</p>
  </details>

  <details>
  <summary><h3>C. Penyusunan langkah induktif dengan verifikasi syarat rentang j</h3></summary>
  <p><strong>Catatan:</strong> Memastikan setiap pemanggilan HIK sah secara batas bawah maupun batas atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi bahwa setiap argumen j* yang disubstitusikan ke HIK benar-benar memenuhi pertaksamaan n0 ≤ j* ≤ k.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kewajiban menulis justifikasi batas n0 ≤ j* ≤ k tepat sebelum mengutip HIK.</li>
    <li>Penanganan pemanggilan banyak indeks j_1, j_2 sekaligus.</li>
    <li>Pencegahan akses indeks negatif atau indeks k+1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pemanggilan HIK sah (valid invocation) pada argumen j* terjadi jika dan hanya jika dua syarat serentak terbukti: j* ∈ ℤ dan n0 ≤ j* ≤ k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi nilai j* yang ingin diberi label P(j*). 2. Buktikan j* ≥ n0 (pakai syarat k ≥ n1). 3. Buktikan j* ≤ k (atau j* &lt; k+1). 4. Baru terapkan kesimpulan dari P(j*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat membuktikan eksistensi faktorisasi prima untuk m = k+1 yang komposit, tulis m = a·b dengan a, b ∈ ℤ dan 1 &lt; a, b &lt; m; karena m ≥ 2 dan bulat, diperoleh 2 ≤ a ≤ k dan 2 ≤ b ≤ k, sehingga HIK sah dipakai pada a dan b. Latihan: Periksa sah atau tidaknya memanggil HIK pada j* = ⌊(k+1)/2⌋ bila n0 = 1 dan k ≥ 1. Kunci: Sah; karena k+1 ≥ 2 maka ⌊(k+1)/2⌋ ≥ 1 = n0, dan karena k+1 ≤ 2k untuk k ≥ 1 maka ⌊(k+1)/2⌋ ≤ k.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi batas dilakukan pada domain ℤ; tidak mencakup ketaksamaan asimtotik real.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Subbab 3.B dan mengantisipasi kesalahan celah basis di Bab 13. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil P(⌊m/2⌋) saat m = 2 dengan n0 = 2 tanpa menyadari bahwa ⌊2/2⌋ = 1 &lt; 2.</p>
  </details>

  <details>
  <summary><h3>D. Kasus terpisah ketika k+1 masih berada di dekat batas bawah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan teknik pemecahan kasus di dalam langkah induktif tunggal sebagai alternatif basis rentang panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang percabangan kasus (k+1 ≤ n1 lawan k+1 &gt; n1) di dalam langkah induksi tanpa meninggalkan lubang pembuktian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekuivalensi menaruh kasus kecil di Langkah Basis vs di awal Langkah Induktif.</li>
    <li>Penyatuan batas bawah pada masalah rekurensi yang tak beraturan.</li>
    <li>Kejelasan keterbacaan antara basis terpisah dan cabang di dalam langkah.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kasus transisi (boundary cases) adalah himpunan nilai m = k+1 tepat di atas n0 yang tidak memenuhi syarat mundur rumus utama sehingga harus ditangani manual.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis m = k+1 ≥ n0+1. 2. Bagi menjadi Kasus 1: m ∈ {n0+1,…,n1} (buktikan langsung). 3. Kasus 2: m ≥ n1+1 (buktikan memakai HIK). 4. Pastikan kedua kasus saling melengkapi seluruh domain m ≥ n0+1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bukti b_n ≥ (3/2)^{n-1} untuk b_1=1, b_2=2, b_n = b_{n-1}+b_{n-2}, bila memakai satu basis b_1, maka di langkah induktif kita pisahkan Kasus 1 (m=2: 2 ≥ 3/2) dan Kasus 2 (m≥3: pakai b_{m-1} dan b_{m-2}). Latihan: Mengapa lebih rapi menaruh m=2 langsung di Langkah Basis? Kunci: Agar pembaca segera melihat seluruh kondisi awal yang diperlukan sebelum membaca argumen aljabar.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembagian kasus menyeluruh sebagai metode umum sudah dibahas di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani pilihan desain antara basis rentang (2.B) dan verifikasi rentang (3.C). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menangani kasus m = 2 secara lisan tetapi lupa menuliskan kasus m = 3 ketika argumen membutuhkan dua pendahulu.</p>
  </details>

  <details>
  <summary><h3>E. Penutupan bukti formal dan verifikasi alur deduksi</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan standar penulisan paragraf penutup dan daftar periksa audit mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kalimat penutup yang mengacu pada Prinsip Induksi Kuat serta memeriksa lima item audit logis sebelum bukti dianggap tuntas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebutan eksplisit dasar pengimpulan ('Berdasarkan Prinsip Induksi Kuat…').</li>
    <li>Pengembalian simbol ke variabel asli dan domain lengkap ∀n ≥ n0.</li>
    <li>Pengujian balik setiap referensi silang antara basis, hipotesis, dan kasus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Checklist kelengkapan bukti induksi kuat: (1) definisi P(n) dan n0, (2) seluruh basis benar, (3) HIK menyatakan n0 ≤ j ≤ k, (4) semua pemanggilan HIK lolos cek rentang, (5) simpulan menutup ∀n ≥ n0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis kesimpulan langkah: 'Dengan demikian P(k+1) benar.' 2. Tutup dengan: 'Oleh karena langkah dasar dan langkah induktif telah terpenuhi, berdasarkan Prinsip Induksi Kuat berlaku P(n) untuk setiap bilangan bulat n ≥ n0.'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada akhir bukti representasi biner, kalimat penutup wajib kembali menyebut 'untuk setiap bilangan bulat n ≥ 1', bukan 'untuk k+1'. Latihan: Audit satu bukti pendek yang menguji n=1, n=2, memakai P(k−1), lalu menyimpulkan 'terbukti untuk semua n'. Kunci: Periksa apakah domain n ∈ ℤ_{≥ 1} dinyatakan dan apakah k ≥ 2 pada langkah induktif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas gaya bahasa bukti umum atau tata letak artikel (cakupan Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan kerangka penulisan Bab 3 untuk langsung diterapkan di Bab 4, 5, dan 6. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti tepat setelah memperoleh P(k+1) tanpa menutup dengan simpulan universal yang merujuk pada prinsip induksi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Induksi Kuat pada Faktorisasi dan Teori Bilangan Dasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan induksi kuat pada hasil fundamental teori bilangan: eksistensi dan ketunggalan faktorisasi prima, batas pembagi terkecil, serta representasi basis bilangan bulat positif.</p>

  <details>
  <summary><h3>A. Eksistensi pembagi prima untuk setiap bilangan bulat n ≥ 2</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan lema pembuka sebelum membangun faktorisasi penuh suatu bilangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa setiap bilangan bulat n ≥ 2 habis dibagi oleh sekurang-kurangnya satu bilangan prima melalui pembagian kasus prima-komposit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis n = 2 (2 prima dan 2 | 2).</li>
    <li>Pemisahan n = k+1 ke kasus prima (dirinya sendiri pembagi prima) dan komposit.</li>
    <li>Penerapan sifat transitivitas keterbagian p | a dan a | (k+1) ⇒ p | (k+1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat p &gt; 1 disebut prima bila pembagi positifnya tepat {1, p}. Notasi a | b berarti ∃c ∈ ℤ sehingga b = ac.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=2: 2 prima dan 2|2. 2. HIK: untuk semua 2 ≤ j ≤ k ada prima p sehingga p|j. 3. Jika k+1 prima, pilih p=k+1. 4. Jika k+1 komposit, k+1=ab dengan 2 ≤ a,b ≤ k; menurut HIK ∃ prima p dengan p|a; karena a|(k+1), maka p|(k+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 91, 91 = 7 × 13; karena 7 ∈ [2, 90] dan 7 prima, 7 | 91. Latihan: Mengapa bilangan n = 1 dikeluarkan dari pernyataan ini? Kunci: 1 bukan bilangan prima dan tidak memiliki pembagi prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menentukan jumlah faktor prima maupun ketunggalannya; hanya menjamin eksistensi minimal satu pembagi prima.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan langsung untuk Subbab 4.B dan batas pembagi di Subbab 4.D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.3 &amp; §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa setiap bilangan komposit k+1 harus memiliki pembagi ganjil, melupakan bilangan genap seperti 4 = 2×2.</p>
  </details>

  <details>
  <summary><h3>B. Teorema eksistensi faktorisasi prima (bagian awal Teorema Dasar Aritmetika)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan bukti lengkap eksistensi pemecahan setiap n ≥ 2 menjadi produk prima.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat bahwa setiap bilangan bulat n ≥ 2 dapat ditulis sebagai satu bilangan prima atau hasil kali beberapa bilangan prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi faktorisasi prima sebagai produk berhingga p_1 · p_2 · … · p_r (r ≥ 1).</li>
    <li>Pemecahan kasus k+1 komposit menjadi k+1 = a·b dengan 2 ≤ a ≤ k dan 2 ≤ b ≤ k.</li>
    <li>Penggabungan dua hasil kali prima menjadi satu hasil kali prima berhingga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk prima berurutan p_1 ≤ p_2 ≤ … ≤ p_r disebut representasi kanonik bila dikelompokkan sebagai p_1^{e_1} · … · p_s^{e_s} dengan e_i ∈ ℤ^+.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=2: 2 adalah prima tunggal (r=1). 2. HIK: setiap 2 ≤ j ≤ k adalah prima atau produk prima. 3. Untuk k+1: jika prima selesai; jika komposit, tulis k+1=a·b dengan 2 ≤ a,b ≤ k. 4. Substitusikan faktorisasi a dan b lalu gabungkan faktornya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 72 = 8 × 9; lewat HIK, 8 = 2·2·2 dan 9 = 3·3, sehingga 72 = 2³·3². Latihan: Susun alur induksi kuat untuk membuktikan 210 dapat ditulis sebagai hasil kali prima dari pemecahan awal 210 = 14 × 15. Kunci: 14 = 2·7 dan 15 = 3·5 (keduanya di [2, 209]), digabung menjadi 2·3·5·7.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan eksistensi (keberadaan); pembuktian ketunggalan hingga urutan faktor disajikan pada Subbab 4.C.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Subbab 4.A dan melengkapi pembuktian awal pada Buku 16. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyebut bahwa apabila k+1 = a·b, maka baik a maupun b keduanya wajib dikecilkan oleh batas k (tidak cukup hanya a ≤ k).</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian ketunggalan faktorisasi prima melalui lema Euclid dan induksi kuat</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan paruh kedua Teorema Dasar Aritmetika secara ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketunggalan (hingga urutan) faktorisasi prima suatu bilangan bulat n ≥ 2 dengan memadukan Lema Euclid dan induksi kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan Lema Euclid: jika p prima dan p | ab, maka p | a atau p | b.</li>
    <li>Perluasan Lema Euclid ke produk r faktor prima p | (q_1 q_2 … q_s).</li>
    <li>Pembatalan faktor prima bersama p_1 = q_j lalu penurunan ke bilangan lebih kecil m/p_1 &lt; m.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketunggalan hingga urutan (unique up to ordering) berarti bila n = p_1…p_r = q_1…q_s dengan p_i, q_j prima, maka r = s dan q_j merupakan permutasi dari p_i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=2: bila 2 = q_1…q_s dengan q_j ≥ 2, maka s=1 dan q_1=2. 2. HIK: ketunggalan berlaku untuk setiap 2 ≤ t ≤ k. 3. Ambil m=k+1 = p_1…p_r = q_1…q_s. Jika r=1 maka m prima sehingga s=1 dan q_1=p_1. 4. Jika r ≥ 2, p_1 | (q_1…q_s); oleh Lema Euclid p_1 | q_j untuk suatu j; karena keduanya prima, p_1 = q_j. 5. Bagi kedua ruas dengan p_1 menghasilkan m/p_1 ∈ [2, k], terapkan HIK.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 60 = 2·2·3·5 = q_1…q_s, karena 2 | 60 maka salah satu q_j harus 2; membagi dengan 2 menyisakan 30 = 2·3·5 ∈ [2, 59] yang faktorisasinya tunggal menurut HIK. Latihan: Tunjukkan bahwa ketunggalan faktorisasi gagal pada himpunan bilangan genap E = {2, 4, 6, …} dengan mengambil 36. Kunci: Di E, bilangan 'prima-E' adalah kelipatan 2 yang tak bisa dipecah dua bilangan genap (2, 6, 10, 18, …), sehingga 36 = 6×6 = 2×18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perluasan faktorisasi tunggal ke gelanggang bilangan bulat Gauss ℤ[i] (cakupan cabang Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan Teorema Dasar Aritmetika setelah Subbab 4.B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.3 &amp; §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa membagi m dengan p_1 pasti memberi m/p_1 ≥ 2 tanpa memisahkan kasus r = 1 (saat m/p_1 = 1).</p>
  </details>

  <details>
  <summary><h3>D. Ketaksamaan pembagi terkecil d ≤ akar(n) pada bilangan komposit</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan hasil faktorisasi dengan algoritma uji keprimaan dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan batas atas √n bagi pembagi prima terkecil dari setiap bilangan komposit n serta menggunakannya untuk menyaring prima.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti langsung/kontradiksi bahwa jika n = ab, mustahil keduanya &gt; √n.</li>
    <li>Penggabungan dengan Subbab 4.A: terdapat pembagi prima p ≤ √n.</li>
    <li>Pengurangan jumlah uji pembagian dari n−2 menjadi ⌊√n⌋−1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi lantai ⌊√n⌋ menyatakan bilangan bulat terbesar yang kurang dari atau sama dengan √n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis n komposit sebagai n = a·b dengan 1 &lt; a ≤ b &lt; n. 2. Maka a² ≤ a·b = n, sehingga a ≤ √n. 3. Ambil pembagi prima p dari a (dijamin Subbab 4.A); berlaku p ≤ a ≤ √n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menguji apakah 137 prima, cukup cek pembagi prima p ≤ ⌊√137⌋ = 11, yaitu {2, 3, 5, 7, 11}. Tak satu pun membagi habis 137, jadi 137 prima. Latihan: Cari pembagi prima terkecil dari 221 dengan batas √221. Kunci: ⌊√221⌋ = 14; cek {2, 3, 5, 7, 11, 13}; ditemukan 13 | 221 (221 = 13 × 17).</p>
  <h4>Batas Cakupan</h4>
  <p>Uji pembagian hanya efisien untuk bilangan kecil; algoritma keprimaan kriptografi (Miller-Rabin) dibahas di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan eksistensi pembagi prima (4.A) ke estimasi komputasi dasar. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menguji di p &lt; √n pada bilangan kuadrat sempurna seperti 49 = 7² dan keliru menyatakan 49 prima.</p>
  </details>

  <details>
  <summary><h3>E. Pembuktian representasi basis-b (desimal, biner, dan heksadesimal)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas bukti biner Bab 2 menjadi teorema representasi basis umum b ≥ 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat dan Algoritma Pembagian bahwa setiap n ∈ ℤ^+ memiliki representasi basis-b yang tunggal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerapan Algoritma Pembagian: m = b·q + r dengan 0 ≤ r &lt; b.</li>
    <li>Verifikasi 0 ≤ q &lt; m sehingga HIK sah dipakai pada q.</li>
    <li>Penjaminan ketunggalan digit paling kanan r melalui kongruensi modulo b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk basis tetap b ∈ ℤ_{≥ 2}, ekspansi basis-b dari n adalah ∑_{i=0}^{t} d_i b^i dengan d_i ∈ {0, 1, …, b−1} dan d_t ≠ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis 1 ≤ n &lt; b: ekspansi tunggal satu digit d_0 = n. 2. HIK: setiap 1 ≤ j ≤ k memiliki ekspansi basis-b tunggal. 3. Ambil m = k+1 ≥ b; bagi m dengan b: m = bq + r (0 ≤ r &lt; b). Karena m ≥ b ≥ 2, maka 1 ≤ q ≤ k. 4. Kalikan ekspansi q dengan b dan tambahkan digit satuan r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 157 dalam basis b = 16: 157 = 16×9 + 13 (digit D), dan 9 ∈ [1, 156] langsung menjadi satu digit 9, sehingga (157)_{10} = (9D)_{16}. Latihan: Tunjukkan langkah pembagian untuk mengonversi 53 ke basis 3 dan buktikan ketunggalan digit satuan. Kunci: 53 = 3×17+2; 17 = 3×5+2; 5 = 3×1+2; 1 &lt; 3 ⇒ (1222)_3. Digit satuan tunggal sebab r = 53 mod 3 = 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk basis bulat b ≥ 2 dan bilangan bulat positif; pecahan berulang basis-b berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi Subbab 2.E sekaligus menutup Bab 4 dengan teorema eksistensi dan ketunggalan. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membolehkan digit terdepan bernilai nol dalam pernyataan ketunggalan sehingga 05 dan 5 tampak sebagai dua ekspansi berbeda.</p>
  </details>

  <details>
  <summary><h3>F. Bukti Algoritma Pembagian a = bq + r memakai WOP</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan eksistensi dan ketunggalan hasil bagi q serta sisa r menggunakan Prinsip Terurut Baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan WOP bahwa untuk setiap a ∈ ℤ dan b ∈ ℤ^+, terdapat pasangan tunggal (q, r) ∈ ℤ × ℤ sehingga a = bq + r dan 0 ≤ r &lt; b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan himpunan sisa tak negatif S = {a − bt : t ∈ ℤ, a − bt ≥ 0}.</li>
    <li>Pembuktian S ≠ ∅ dengan memilih t = −|a| dan b ≥ 1.</li>
    <li>Bukti ketunggalan melalui selisih b(q_1 − q_2) = r_2 − r_1 dengan |r_2 − r_1| &lt; b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan bulat q disebut hasil bagi (quotient) dan r disebut sisa (remainder) dari pembagian a oleh pembagi positif b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan S ≠ ∅: jika a ≥ 0 ambil t = 0; jika a &lt; 0 ambil t = a sehingga a − ba = a(1−b) ≥ 0. 2. Oleh WOP, S punya minimum r = a − bq ≥ 0. 3. Jika r ≥ b, maka r − b = a − b(q+1) ∈ S dengan r − b &lt; r, kontradiksi; jadi 0 ≤ r &lt; b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a = −17 dan b = 5: himpunan S memuat …, 8, 3, di mana minimumnya r = 3 dan q = −4 (sebab −17 = 5(−4) + 3). Latihan: Tentukan pasangan (q, r) untuk a = −29 dan b = 6 sesuai aturan 0 ≤ r &lt; 6. Kunci: −29 = 6(−5) + 1 ⇒ q = −5, r = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau pembagi positif b &gt; 0; konvensi pembagi negatif b &lt; 0 memakai 0 ≤ r &lt; |b|.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan landasan formal bagi operasi div dan mod yang dipakai pada representasi basis-b (4.E) dan Euclid (10.C). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §4.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih r = −2 sebagai sisa dari −17 dibagi 5, melanggar syarat 0 ≤ r &lt; b.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Induksi Kuat pada Barisan Fibonacci dan Rekurensi Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan induksi kuat untuk menurunkan batas pertumbuhan, identitas aljabar, serta rumus tertutup pada barisan Fibonacci dan rekurensi linear homogen orde dua.</p>

  <details>
  <summary><h3>A. Definisi barisan Fibonacci dengan dua suku awal dan syarat batas</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi indeks baku agar semua identitas di bab ini konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi rekursif barisan Fibonacci beserta konvensi indeks F_0 = 0, F_1 = 1 dan menghitung delapan suku pertama tanpa selisih indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan konvensi (F_0=0, F_1=1) melawan (f_1=1, f_2=1).</li>
    <li>Persamaan transisi F_n = F_{n-1} + F_{n-2} berlaku mulai n ≥ 2.</li>
    <li>Verifikasi konsistensi nilai awal terhadap pergeseran indeks.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Barisan Fibonacci didefinisikan oleh F_0 = 0, F_1 = 1, dan F_n = F_{n-1} + F_{n-2} untuk setiap bilangan bulat n ≥ 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan dua nilai dasar F_0 dan F_1. 2. Hitung F_2 = F_1 + F_0, lalu iterasi berurutan. 3. Setiap klaim berbasis indeks wajib mencantumkan konvensi awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai F_0 s.d. F_8 berturut-turut: 0, 1, 1, 2, 3, 5, 8, 13, 21. Latihan: Jika buku lain menetapkan f_1=1, f_2=1, berapa nilai f_7 dibandingkan F_7? Kunci: Sama-sama 13 karena f_n = F_n untuk seluruh n ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan indeks nonnegatif n ≥ 0; perluasan negafibonacci F_{-n} = (-1)^{n+1} F_n dibahas seperlunya sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan definisi presisi yang menjadi objek bukti Subbab 5.B hingga 5.E. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan rumus Binet berbasis F_0 = 0 dengan konvensi F_1 = 1, F_2 = 2 yang membuat semua nilai bergeser satu langkah.</p>
  </details>

  <details>
  <summary><h3>B. Ketaksamaan pertumbuhan eksponensial F_n &lt; 2^n dan batas bawah phi^(n-2)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rasio emas φ = (1+√5)/2 untuk menjepit pertumbuhan Fibonacci dari bawah dan atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat batas atas F_n &lt; 2^n (n ≥ 0) serta batas bawah F_n ≥ φ^{n-2} (n ≥ 3).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan sifat kuadrat rasio emas: φ² = φ + 1.</li>
    <li>Langkah basis ganda n = 3 dan n = 4 untuk batas bawah.</li>
    <li>Penerapan HIK pada dua indeks sekaligus (k dan k−1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio emas φ = (1+√5)/2 ≈ 1,6180339887 adalah akar positif persamaan x² − x − 1 = 0 sehingga berlaku identitas φ² = φ + 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis bawah: n=3: F_3 = 2 ≥ φ^1 ≈ 1,618; n=4: F_4 = 3 ≥ φ^2 = φ+1 ≈ 2,618. 2. HIK: asumsikan F_j ≥ φ^{j-2} untuk 3 ≤ j ≤ k (k ≥ 4). 3. Langkah induksi: F_{k+1} = F_k + F_{k-1} ≥ φ^{k-2} + φ^{k-3} = φ^{k-3}(φ + 1) = φ^{k-3}·φ² = φ^{k-1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 6, F_6 = 8 sedangkan φ^4 = (φ+1)^2 = 3φ+2 ≈ 6,854, dan 8 ≥ 6,854; sementara 2^6 = 64 &gt; 8. Latihan: Buktikan F_n ≥ φ^{n-2} juga berlaku pada n = 1 dan n = 2. Kunci: n=1: F_1=1 ≥ φ^{-1} ≈ 0,618; n=2: F_2=1 ≥ φ^0 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas bawah dipakai kembali pada Teorema Lamé di Bab 17; analisis notasi asimtotik Big-O penuh merupakan cakupan Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung definisi 5.A dan melandasi analisis jumlah langkah Euclid di Bab 17. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu basis n = 3 sehingga tidak sadar bahwa saat m = 4 argumen memerlukan F_2.</p>
  </details>

  <details>
  <summary><h3>C. Penurunan dan bukti rumus Binet memakai akar persamaan karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan rumus eksplisit tertutup bagi suku ke-n barisan Fibonacci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi kebenaran rumus Binet F_n = (φ^n − ψ^n)/√5 untuk seluruh n ≥ 0 menggunakan induksi kuat dua langkah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dua akar persamaan karakteristik r² − r − 1 = 0: φ = (1+√5)/2 dan ψ = (1−√5)/2.</li>
    <li>Penggunaan identitas φ² = φ + 1 dan ψ² = ψ + 1 secara paralel.</li>
    <li>Pembuktian basis n = 0 dan n = 1 yang tepat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konjugat rasio emas ψ = (1−√5)/2 ≈ −0,6180339887 memenuhi φ + ψ = 1, φ − ψ = √5, dan φ·ψ = −1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=0: (φ^0−ψ^0)/√5 = 0 = F_0. 2. Basis n=1: (φ−ψ)/√5 = √5/√5 = 1 = F_1. 3. HIK: untuk 0 ≤ j ≤ k (k ≥ 1), F_j = (φ^j−ψ^j)/√5. 4. F_{k+1} = F_k + F_{k-1} = [(φ^k+φ^{k-1}) − (ψ^k+ψ^{k-1})]/√5 = [φ^{k-1}(φ+1) − ψ^{k-1}(ψ+1)]/√5 = (φ^{k+1}−ψ^{k+1})/√5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 5, φ^5 = 5φ+3 dan ψ^5 = 5ψ+3, sehingga F_5 = 5(φ−ψ)/√5 = 5. Latihan: Tunjukkan bahwa karena |ψ/√5| &lt; 1/2, F_n merupakan bilangan bulat terdekat ke φ^n/√5 untuk semua n ≥ 0. Kunci: |F_n − φ^n/√5| = |ψ|^n/√5 ≤ 1/√5 ≈ 0,447 &lt; 0,5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi pembangkit (generating functions) sebagai metode alternatif penurunan Binet.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat aljabar φ (5.B) ke generalisasi rekurensi linear (5.E). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperkirakan F_n menggunakan pembulatan numerik kalkulator tanpa menyadari galat titik-kambang pada n besar.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian identitas Cassini melalui rekurensi dua langkah</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana manipulasi determinan atau substitusi rekursif membuktikan identitas non-linear barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan identitas Cassini F_{n-1}F_{n+1} − F_n² = (−1)^n untuk semua n ≥ 1 dengan memanfaatkan relasi Fibonacci.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi basis n = 1: F_0 F_2 − F_1² = 0·1 − 1² = −1 = (−1)^1.</li>
    <li>Langkah substitusi F_{k+2} = F_{k+1} + F_k dan F_{k+1} = F_k + F_{k-1}.</li>
    <li>Tafsir geometris pada teka-teki 'persegi 64 = 65' dari potongan persegi 8×8.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas Cassini menyatakan determinan matriks [[F_{n+1}, F_n], [F_n, F_{n-1}]] bernilai (−1)^n untuk seluruh n ∈ ℤ^+.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=1: 0·1 − 1 = −1. 2. HIK: untuk n=k (k≥1), F_{k-1}F_{k+1} − F_k² = (−1)^k. 3. Langkah k+1: F_k F_{k+2} − F_{k+1}² = F_k(F_{k+1}+F_k) − F_{k+1}(F_k+F_{k-1}) = F_k² − F_{k-1}F_{k+1} = −(F_{k-1}F_{k+1} − F_k²) = (−1)^{k+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada n = 6, F_5 = 5, F_6 = 8, F_7 = 13: 5·13 − 8² = 65 − 64 = +1 = (−1)^6, menjelaskan mengapa celah tipis seluas 1 muncul saat persegi 8×8 disusun menjadi 5×13. Latihan: Buktikan bahwa untuk setiap n ≥ 1, FPB(F_n, F_{n+1}) = 1 menggunakan identitas Cassini. Kunci: Bila d membagi F_n dan F_{n+1}, maka d membagi F_{n-1}F_{n+1}−F_n²=(−1)^n=±1 sehingga d=1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas identitas d'Ocagne maupun Catalan yang lebih umum untuk Fibonacci.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan ragam identitas non-linear setelah batas (5.B) dan rumus tertutup (5.C). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tanda ruas kanan adalah (−1)^{n-1} karena menggeser indeks menjadi F_n F_{n+2} − F_{n+1}² tanpa memperbarui pangkatnya.</p>
  </details>

  <details>
  <summary><h3>E. Rekurensi linear homogen orde dua umum dan verifikasi solusi tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memperluas kerangka bukti Binet ke sebarang persamaan karakteristik dengan akar riil berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan solusi umum a_n = α r_1^n + β r_2^n untuk rekurensi a_n = c_1 a_{n-1} + c_2 a_{n-2} lalu memverifikasinya dengan induksi kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan persamaan karakteristik r² − c_1 r − c_2 = 0.</li>
    <li>Penentuan konstanta α, β dari sistem linear dua persamaan pada a_0 dan a_1.</li>
    <li>Verifikasi ketunggalan solusi terhadap kondisi awal lewat induksi kuat.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi linear homogen berkoefisien konstan orde dua berbentuk a_n = c_1 a_{n-1} + c_2 a_{n-2} (c_2 ≠ 0) dengan dua nilai awal a_0, a_1 ∈ ℝ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Selesaikan r² − c_1 r − c_2 = 0 untuk mendapat r_1 ≠ r_2. 2. Pecahkan α + β = a_0 dan α r_1 + β r_2 = a_1. 3. Buktikan dengan induksi kuat dua basis (n=0, n=1): a_{k+1} = c_1(α r_1^k + β r_2^k) + c_2(α r_1^{k-1} + β r_2^{k-1}) = α r_1^{k-1}(c_1 r_1 + c_2) + β r_2^{k-1}(c_1 r_2 + c_2) = α r_1^{k+1} + β r_2^{k+1}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a_n = 5a_{n-1} − 6a_{n-2} dengan a_0 = 2, a_1 = 5: r²−5r+6=0 ⇒ r_1=2, r_2=3. Didapat α=1, β=1 sehingga a_n = 2^n + 3^n. Uji n=2: 5(5)−6(2)=13 = 4+9. Latihan: Tentukan rumus tertutup bagi b_n = 3b_{n-1} + 4b_{n-2} dengan b_0=0, b_1=5. Kunci: Akar r_1=4, r_2=−1; α+β=0 dan 4α−β=5 ⇒ α=1, β=−1; jadi b_n = 4^n − (−1)^n.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus akar kembar (r_1 = r_2) dan akar kompleks tidak dibahas mendalam di sini; hanya dicatat sebagai bentuk (α + βn)r^n.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dengan menyatukan pola Binet (5.C) menjadi metode umum; berlanjut ke barisan rekursif Bab 8. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §8.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba langsung menebak α r_1^n + β r_2^n pada kasus akar kembar r_1 = r_2 sehingga sistem linear untuk a_0, a_1 gagal punya solusi tunggal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Induksi Kuat pada Permainan Kombinatorik dan Invarian</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas induksi kuat untuk membuktikan keberadaan dan ketunggalan strategi menang pada permainan dua pemain yang bergantung pada banyak keadaan lebih kecil.</p>

  <details>
  <summary><h3>A. Analisis posisi menang dan kalah pada permainan pengurangan batu satu tumpukan</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara ketat pola posisi kalah kelipatan (M+1) untuk permainan ambil 1 sampai M batu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat bahwa dalam permainan ambil 1..M batu (pengambil terakhir menang), pemain pertama menang jika dan hanya jika (M+1) ∤ n.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Formalisasi P(n): 'Jika (M+1) | n maka pemain giliran kalah; bila tidak, pemain giliran menang.'</li>
    <li>Basis n = 0 (tidak ada langkah tersisa, pemain giliran kalah).</li>
    <li>Langkah induktif k+1 yang merujuk himpunan posisi lebih kecil {k+1−1, …, k+1−M}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permainan tak memihak (impartial game) memberikan pilihan langkah sah yang identik bagi kedua pemain pada posisi yang sama, tanpa unsur peluang, dengan informasi sempurna.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=0: (M+1)|0 dan posisi kalah. 2. HIK: P(j) benar untuk 0 ≤ j ≤ k. 3. Ambil n=k+1: jika (M+1)|(k+1), setiap d ∈ {1,…,M} memberi sisa n−d yang tak habis dibagi (M+1), jadi oleh HIK lawan selalu menerima posisi menang (artinya kita kalah). 4. Jika n = q(M+1)+r (1 ≤ r ≤ M), ambil r batu agar lawan menerima q(M+1) ∈ [0, k] yang berstatus kalah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk ambil 1..4 batu (M=4, pembagi 5) dari tumpukan n = 23: ambil 3 batu agar tersisa 20 (kelipatan 5). Setiap balasan lawan d batu dapat dibalas 5−d batu. Latihan: Jika n = 35 dan aturan berubah menjadi 'pengambil terakhir KALAH' (misère) dengan ambil 1..3 batu, tentukan strategi menang pemain pertama. Kunci: Posisi kalah bergeser menjadi n ≡ 1 (mod 4). Karena 35 ≡ 3 (mod 4), ambil 2 batu menjadi 33.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk satu tumpukan dengan batas pengambilan konstan M; varian lebih dari satu tumpukan dibahas pada Subbab 6.B dan 6.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menuntaskan secara formal motivasi permainan Subbab 1.D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi kasus 0 &lt; n ≤ M pada langkah induktif di mana r = n sehingga lawan langsung mendapat tumpukan 0 batu.</p>
  </details>

  <details>
  <summary><h3>B. Strategi peniru simetris pada permainan dua tumpukan identik</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan strategi peniruan (copycat/mirror strategy) dengan induksi kuat terhadap jumlah total batu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pada permainan dua tumpukan (a, b) di mana pemain mengambil ≥ 1 batu dari satu tumpukan, posisi kalah terjadi tepat saat a = b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induksi kuat dijalankan pada variabel ukuran total s = a + b.</li>
    <li>Kasus a = b: setiap pengurangan d dari satu tumpukan selalu dapat dibalas d dari tumpukan lawan.</li>
    <li>Kasus a ≠ b: langkah tunggal menyamakan ukuran ke min(a, b).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Strategi simetris memetakan setiap langkah valid lawan ke langkah cermin yang mengembalikan invarian a = b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis s=0: (0,0) kalah. 2. HIK: untuk semua pasangan dengan jumlah total &lt; s, posisi menang ⇔ a ≠ b. 3. Ambil (a, b) dengan a+b=s: jika a ≠ b (mis. a &gt; b), ambil a−b dari tumpukan pertama sehingga tersisa (b, b) dengan total 2b &lt; s (kalah bagi lawan). Jika a = b, langkah apa pun merusak kesamaan menjadi (a−d, a) dengan jumlah lebih kecil sehingga lawan menang lewat HIK.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari posisi (9, 4), pemain pertama mengambil 5 batu dari tumpukan pertama untuk menyerahkan (4, 4). Jika lawan mengambil 2 batu dari tumpukan mana pun → (2, 4), kita balas 2 → (2, 2). Latihan: Mengapa argumen ini gagal bila pemain diizinkan mengambil batu dari kedua tumpukan sekaligus dalam jumlah sama? Kunci: Dari (4, 4), lawan dapat langsung mengambil 4 dari kedua tumpukan menuju (0, 0) dan menang.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan melarang pengambilan serentak dari kedua tumpukan; varian pengambilan serentak dibahas di Subbab 6.E (Wythoff).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung satu tumpukan (6.A) ke dua tumpukan dengan strategi invarian. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba melakukan induksi pada max(a, b) tanpa menjaga kemungkinan langkah mengecilkan tumpukan lebih kecil terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Permainan pemecahan cokelat berbentuk persegi panjang m × n</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan permainan yang jumlah langkahnya invarian terhadap pilihan strategi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat bahwa mematahkan batang cokelat m × n menjadi petak satuan selalu membutuhkan tepat mn − 1 patahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Setiap patahan sepanjang garis kisi memecah satu potongan berukuran k menjadi dua potongan k_1 dan k_2 dengan k_1 + k_2 = k.</li>
    <li>Penggunaan induksi kuat atas luas k = m·n.</li>
    <li>Penentuan pemenang hanya dari paritas bilangan mn − 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran potongan cokelat k ∈ ℤ^+ adalah jumlah petak satuan di dalamnya; satu patahan memetakan satu potongan k menjadi dua potongan positif (k_1, k_2) dengan 1 ≤ k_1, k_2 ≤ k−1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis k=1: tidak ada patahan yang mungkin, jumlah patahan = 0 = 1−1. 2. HIK: mematahkan potongan berluas j ∈ [1, k] selalu memerlukan tepat j−1 patahan. 3. Untuk potongan k+1: patahan pertama menghasilkan potongan berukuran a dan b dengan a+b = k+1 (1 ≤ a, b ≤ k). Total patahan = 1 + (a−1) + (b−1) = a + b − 1 = (k+1) − 1 = k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batang cokelat 4 × 5 (mn = 20), setiap pemain selalu menyelesaikan tepat 19 patahan. Karena 19 ganjil, pemain pertama selalu menang terlepas dari lokasi patahan. Latihan: Untuk cokelat 6 × 7, siapa yang pasti menang bila setiap pemain bergantian mematahkan tepat satu potongan? Kunci: mn − 1 = 42 − 1 = 41 (ganjil), sehingga pemain pertama pasti menang.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengizinkan pematahan satu potong per giliran sepanjang garis lurus antar-petak (tidak boleh menumpuk beberapa potong sekaligus).</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan kasus induksi kuat terhadap jumlah k = a + b yang tidak bergantung pada bentuk geometris. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung induksi hanya untuk pemotongan vertikal lalu lupa bahwa potongan dapat dipatahkan secara horizontal maupun acak.</p>
  </details>

  <details>
  <summary><h3>D. Teorema Sprague-Grundy dasar untuk penyatuan permainan tak memihak sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan fungsi Grundy (nimber) dan operasi XOR sebagai generalisasi rekursif permainan tumpukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nilai Grundy g(n) = mex{g(n') : n → n'} untuk permainan pengurangan kecil dan memverifikasi posisi kalah saat jumlah XOR bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi mex (minimum excluded nonnegative integer).</li>
    <li>Komputasi nilai Grundy secara induksi kuat dari posisi terminal.</li>
    <li>Penyatuan dua permainan independen G_1 + G_2 memakai XOR biner (⊕).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk himpunan berhingga H ⊆ ℕ, mex(H) adalah bilangan bulat nonnegatif terkecil yang tidak termasuk dalam H. Nilai Grundy suatu posisi terminal adalah 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan g(terminal) = 0. 2. Hitung secara induktif g(u) = mex{g(v) : langkah u → v sah}. 3. Posisi gabungan (u_1, u_2) kalah jika dan hanya jika g(u_1) ⊕ g(u_2) = 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada permainan ambil 1 atau 3 batu: g(0)=0, g(1)=mex{0}=1, g(2)=mex{1}=0, g(3)=mex{0,0}=1, g(4)=mex{1,1}=0. Posisi kalah tepat saat n genap. Latihan: Jika dua tumpukan dimainkan bersamaan dengan aturan ambil 1..3 batu (g(n) = n mod 4), apakah posisi (5, 7) menang atau kalah? Kunci: g(5)=1, g(7)=3; 1 ⊕ 3 = 2 ≠ 0, jadi menang. Ambil 2 batu dari tumpukan 7 → (5, 5) memberi 1 ⊕ 1 = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas contoh kecil permainan normal play tanpa siklus; bukti penuh Teorema Sprague-Grundy umum dibahas pada teori permainan kombinatorik lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 6.A dan 6.B dalam satu kerangka numerik berbasis XOR. Sumber: Berlekamp, E. R., Conway, J. H., &amp; Guy, R. K. (2001), Winning Ways for Your Mathematical Plays, Vol. 1, A K Peters, Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai Grundy dengan penjumlahan biasa alih-alih operasi XOR biner (misal menyangka 1 + 1 ≠ 0).</p>
  </details>

  <details>
  <summary><h3>E. Penentuan langkah optimal pada permainan Wythoff awal dan pembuktian klaim</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan aturan dua tumpukan dengan pengambilan serentak untuk menghasilkan pasangan dingin (cold positions).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan enam pasangan posisi kalah pertama pada permainan Wythoff dan menguji klaim perpindahan ke pasangan kalah lebih kecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan Wythoff: ambil ≥ 1 dari satu tumpukan ATAU ambil sama banyak dari kedua tumpukan.</li>
    <li>Daftar pasangan kalah awal: (0,0), (1,2), (3,5), (4,7), (6,10), (8,13).</li>
    <li>Pola selisih b_k − a_k = k dan penggunaan induksi kuat pada ukuran pasangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan dingin Wythoff (a_k, b_k) untuk k ∈ ℕ didefinisikan oleh a_k = ⌊k·φ⌋ dan b_k = a_k + k = ⌊k·φ²⌋ dengan φ = (1+√5)/2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek tiga jenis langkah keluar dari (a, b): kurangi a, kurangi b, atau kurangi keduanya sebesar d. 2. Buktikan secara rekursif bahwa tak ada dua pasangan dingin yang terhubung satu langkah. 3. Setiap posisi lain pasti memiliki tepat satu langkah ke pasangan dingin lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 3, a_3 = ⌊3×1,618⌋ = 4 dan b_3 = 4 + 3 = 7, memberi pasangan dingin (4, 7). Dari (5, 7) pemain cukup mengambil 1 dari tumpukan pertama → (4, 7). Latihan: Tentukan langkah kemenangan dari posisi (9, 10). Kunci: Ambil 3 batu dari tumpukan pertama untuk menyerahkan pasangan dingin (6, 10) (k = 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian Teorema Beatty untuk mempartisi ℤ^+ menjadi {a_k} dan {b_k} diringkas tanpa pembuktian bilangan irasional penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan rasio emas φ dari Bab 5 dengan strategi permainan dua tumpukan Bab 6. Sumber: Wythoff, W. A. (1907), 'A modification of the game of Nim', Nieuw Archief voor Wiskunde, 7, 199–202.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap (1, 2) sama dengan posisi (2, 1) sebagai dua pasangan berbeda padahal urutan tumpukan tidak memengaruhi status menang-kalah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Fondasi Definisi Rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur tiga klausul baku dalam definisi rekursif (basis, rekursif, ekstremal) agar setiap objek yang dibangun sah, tunggal, dan terbebas dari definisi melingkar.</p>

  <details>
  <summary><h3>A. Struktur wajib: klausul basis, klausul rekursif, dan klausul ekstremal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan tiga komponen pembentuk definisi induktif/rekursif yang sah untuk bilangan, himpunan, maupun struktur diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi ketiga klausul wajib dalam suatu definisi rekursif dan menjelaskan akibat logis apabila klausul ekstremal dihilangkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Klausul basis menetapkan objek atau nilai awal secara langsung tanpa merujuk dirinya sendiri.</li>
    <li>Klausul rekursif membangun elemen baru dari elemen yang sudah masuk himpunan atau berindeks lebih kecil.</li>
    <li>Klausul ekstremal menutup himpunan agar tidak ada elemen asing di luar hasil dua klausul pertama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Definisi rekursif (induktif) atas himpunan S terdiri dari: (1) S_0 ⊆ S tak kosong, (2) aturan konstruksi f(x_1,…,x_r) ∈ S bila x_i ∈ S, dan (3) klausul penutup: 'tidak ada elemen lain di S kecuali yang diperoleh lewat langkah berhingga dari (1) dan (2).'</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan kalimat definisi menjadi tiga blok berlabel Basis, Rekursif, dan Ekstremal. 2. Pastikan klausul basis memuat minimal satu elemen dasar. 3. Uji apakah setiap elemen baru benar-benar dapat ditelusuri mundur ke basis dalam langkah berhingga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bilangan ganjil positif G didefinisikan oleh Basis: 1 ∈ G; Rekursif: jika x ∈ G maka x+2 ∈ G; Ekstremal: tidak ada anggota lain. Tanpa klausul ekstremal, himpunan ℤ^+ juga memenuhi dua klausul pertama! Latihan: Tunjukkan himpunan berlebih yang lolos jika klausul ekstremal dibuang dari definisi kelipatan 3 (basis 3, aturan x ↦ x+3). Kunci: Seluruh bilangan asli ≥ 3 atau {3, 4, 5, …} juga tertutup terhadap +3 dan memuat 3.</p>
  <h4>Batas Cakupan</h4>
  <p>Klausul ekstremal sering dihilangkan secara implisit di buku teks tingkat lanjut, namun wajib ditulis eksplisit pada pengantar pembuktian ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menandai transisi dari pembuktian induksi kuat (Bab 1–6) menuju pembangunan objek (Bab 7–11). Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap dua klausul pertama saja sudah cukup menentukan himpunan terkecil secara otomatis.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan keterdefinisian baik (well-definedness) tanpa ambiguitas</h3></summary>
  <p><strong>Catatan:</strong> Memastikan satu nilai masukan selalu menghasilkan tepat satu keluaran tunggal dalam definisi rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi konflik nilai ketika sebuah objek memiliki lebih dari satu jalur penurunan rekursif serta menguji konsistensi keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat ketunggalan: setiap elemen domain hanya terkena tepat satu cabang aturan, atau dua jalur menghasilkan nilai sama.</li>
    <li>Pemeriksaan tumpang tindih antara kondisi basis dan kondisi rekursif.</li>
    <li>Deteksi konflik cabang pada rekursi atas bilangan genap/ganjil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi rekursif f : D → K terdefinisi baik (well-defined) bila untuk setiap x ∈ D, evaluasi f(x) selalu berhenti dan memberikan nilai tunggal di K yang tidak bergantung pada urutan evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah domain basis dan domain aturan rekursif saling lepas (disjoint). 2. Bila ada dua aturan rekursif, periksa irisan domain keduanya. 3. Jika irisan tak kosong, buktikan nilai keluaran dari kedua aturan identik pada setiap titik irisan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aturan f(1)=1, f(2n)=2f(n), dan f(3n)=f(n)+5 (untuk n ≥ 1) gagal terdefinisi baik pada n=6: jalur 2·3 memberi f(6)=2f(3)=2(1+5)=12, sedangkan jalur 3·2 memberi f(6)=f(2)+5=2(1)+5=7 ≠ 12. Selain itu, jika ada basis f(0)=1, indeks n=0 wajib dikecualikan dari aturan rekursif agar tidak bertabrakan dengan basis. Latihan: Periksa apakah g(1)=1, g(n)=g(n−1)+2 untuk n genap dan g(n)=g(n−2)+4 untuk n ≥ 3 terdefinisi baik pada n = 4. Kunci: Untuk n = 4 (genap dan ≥ 3), g(4)=g(3)+2 dan g(4)=g(2)+4; harus diuji: g(2)=3, g(3)=g(1)+4=5, keduanya memberi 7 (sebenarnya perlu dicek untuk seluruh n genap ≥ 4).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian umum ketunggalan menggunakan Teorema Rekursi diulas lebih dalam pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung struktur klausul (7.A) dengan pencegahan cacat logis (7.C). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kondisi n = 0 masuk ke aturan rekursif f(2n) sehingga basis f(0) bertabrakan dengan nilai rekursifnya sendiri.</p>
  </details>

  <details>
  <summary><h3>C. Perbedaan definisi rekursif dengan definisi sirkular yang cacat</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rujukan diri yang produktif (mengecil menuju basis) dari rujukan melingkar yang hampa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan secara tegas definisi rekursif yang valid dari definisi sirkular berdasarkan keberadaan penurunan ketat menuju kasus basis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rekursif selalu mengarah ke argumen yang secara ketat lebih kecil menurut urutan terurut baik.</li>
    <li>Definisi sirkular memanggil kembali argumen berukuran sama atau lebih besar tanpa titik berhenti.</li>
    <li>Tiga gejala definisi cacat: basis hilang, langkah tidak mengecil, atau siklus saling merujuk tanpa basis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Graf ketergantungan definisi f berarah dari x ke y bila evaluasi f(x) memanggil f(y). Definisi valid bila graf tersebut asiklik dan tak memuat jalur turun tak hingga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar panah dari f(x) ke setiap panggilan f(y) di ruas kanan. 2. Cari apakah ada siklus (seperti f(x) → f(x) atau f(x) → f(y) → f(x)). 3. Periksa keberadaan ukuran μ(x) ∈ ℕ dengan μ(y) &lt; μ(x) untuk setiap panah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: h(n) = h(n+1) − 1 dengan h(0) = 0 adalah sirkular/tak berhingga karena panah mengarah ke indeks makin besar (h(1) → h(2) → h(3) → …). Latihan: Tentukan apakah f(n) = f(n/2) untuk n genap dan f(n) = f(3n+1) untuk n ganjil (n ≥ 1) dengan f(1)=1 terjamin valid oleh penurunan ukuran sederhana. Kunci: Belum terjamin karena langkah 3n+1 memperbesar argumen (masalah Collatz masih terbuka secara global).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema titik tetap Knaster-Tarski untuk rekursi domain komputasional lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeriksaan keterdefinisian (7.B) sebelum praktik faktorial (7.D). Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut setiap kalimat yang memuat kata 'dirinya sendiri' sebagai definisi melingkar yang keliru.</p>
  </details>

  <details>
  <summary><h3>D. Dekonstruksi faktorial n! sebagai prototipe rekursi bilangan bulat</h3></summary>
  <p><strong>Catatan:</strong> Membedah fungsi faktorial dari definisi perkalian berulang menjadi definisi rekursif baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan penetapan basis 0! = 1 agar relasi rekursif n! = n · (n−1)! tetap konsisten pada n = 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rekursif: 0! = 1 dan n! = n · (n−1)! untuk n ≥ 1.</li>
    <li>Penelusuran evaluasi turun (unfolding) dan perkalian balik (folding) untuk n = 5.</li>
    <li>Alasan kombinatorik dan aljabar mengapa 0! harus bernilai 1, bukan 0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktorial adalah fungsi fac : ℕ → ℤ^+ dengan fac(0) = 1 dan fac(n) = n · fac(n−1) untuk seluruh n ∈ ℤ^+.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan definisi berulang kali sampai mencapai fac(0). 2. Ganti fac(0) dengan 1. 3. Kalikan kembali seluruh koefisien dari dalam ke luar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: fac(4) = 4·fac(3) = 4·3·fac(2) = 4·3·2·fac(1) = 4·3·2·1·fac(0) = 24. Bila 0! didefinisikan 0, maka 1! = 1·0! = 0, sehingga semua n! ikut runtuh menjadi 0. Latihan: Hitung nilai rasio fac(7)/fac(4) hanya dengan tiga langkah unfolding tanpa menghitung 7!. Kunci: fac(7)/fac(4) = 7·6·5·fac(4)/fac(4) = 210.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk domain bilangan cacah ℕ; perluasan fungsi Gamma Γ(z) ke bilangan real/kompleks berada di cabang Kalkulus/Analisis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi contoh konkret pertama sebelum barisan (Bab 8) dan fungsi bertingkat (Bab 10). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis aturan n! = n·(n−1)! tanpa menyertakan syarat batas n ≥ 1 sehingga pembaca keliru mencoba 0! = 0·(−1)!.</p>
  </details>

  <details>
  <summary><h3>E. Aturan penulisan fungsi rekursif dengan prasyarat domain ketat</h3></summary>
  <p><strong>Catatan:</strong> Menyusun standar notasi matematika bagi fungsi rekursif satu atau dua peubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menuliskan definisi fungsi rekursif dengan notasi kurung kurawal bercabang (piecewise) yang mencantumkan domain dan kodomain eksplisit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan tanda tangan fungsi f : A → B sebelum cabang rumus.</li>
    <li>Penjaminan partisi domain yang lengkap dan saling lepas antar-cabang.</li>
    <li>Contoh fungsi berpangkat a^n untuk a ∈ ℝ, n ∈ ℕ dengan konvensi 0^0 pada kombinatorika.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi fungsi rekursif lengkap memuat tanda tangan domain-kodomain, klausul basis pada subdomain awal, dan klausul rekursif pada komplemennya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis f : D → K. 2. Definisikan cabang basis pada D_0 ⊂ D. 3. Definisikan cabang rekursif pada D \ D_0 dengan prasyarat domain tertulis jelas di sebelah kanan tiap baris.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk a ∈ ℝ \ {0}, p : ℕ → ℝ didefinisikan p(0) = 1 dan p(n) = a · p(n−1) untuk n ≥ 1. Latihan: Tulis ulang definisi rekursif jumlah kuadrat S(n) = 1² + 2² + … + n² lengkap dengan tanda tangan fungsi. Kunci: S : ℕ → ℕ dengan S(0) = 0 dan S(n) = S(n−1) + n² untuk n ≥ 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi bahasa pemrograman rekursif atau batas kedalaman stack memori (cakupan Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi pedoman notasi untuk Bab 8, 9, dan 10. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai input negatif ke dalam fungsi faktorial atau pangkat rekursif yang hanya berdomain ℕ.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Barisan Bilangan yang Didefinisikan Rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengklasifikasikan barisan numerik rekursif dari orde satu hingga orde tiga serta melatih perhitungan maju bawah-ke-atas yang minim kesalahan.</p>

  <details>
  <summary><h3>A. Konstruksi suku awal dan verifikasi kompatibilitas aturan transisi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan banyaknya syarat awal cocok dengan orde rekurensi yang diberikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memeriksa apakah daftar suku awal dan indeks mulai pada suatu relasi rekurensi cukup dan bebas konflik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi orde rekurensi r sebagai jarak maksimum indeks pendahulu.</li>
    <li>Kesesuaian r suku awal berturut-turut dengan aturan yang berlaku mulai n ≥ n0 + r.</li>
    <li>Deteksi kelebihan (over-specification) atau kekurangan (under-specification) suku awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Relasi rekurensi a_n = G(n, a_{n-1}, …, a_{n-r}) berorde r membutuhkan tepat r nilai awal (a_{n0}, …, a_{n0+r-1}) agar barisan unik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari indeks terkecil n−r di ruas kanan. 2. Hitung jumlah syarat awal yang diberikan. 3. Jika lebih sedikit dari r, nyatakan kurang; jika lebih banyak, uji apakah nilai ekstra cocok dengan aturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relasi a_n = 2a_{n-1} − a_{n-3} berorde 3 karena jarak terbesarnya 3 (n ke n−3). Ia menuntut tepat 3 suku awal seperti a_0, a_1, a_2. Latihan: Jika diberi b_0=1, b_1=2, b_2=5 dan b_n = 2b_{n-1} + b_{n-2} untuk n ≥ 2, apakah konsisten? Kunci: Uji n=2: 2(2)+1 = 5 cocok dengan b_2=5; konsisten (b_2 berlebih namun cocok).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau rekurensi berorde tetap r yang terhingga; rekurensi riwayat penuh (seperti Catalan) dibahas di Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan aturan keterdefinisian (7.B) ke konteks barisan numerik. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira orde rekurensi adalah banyaknya suku di ruas kanan sehingga menyangka a_n = a_{n-3} berorde 1.</p>
  </details>

  <details>
  <summary><h3>B. Barisan aritmetika, geometri, dan rekurensi nonhomogen orde satu</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan barisan sekolah dasar ke dalam bentuk rekursif orde satu plus suku pemaksa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan dan mengevaluasi bentuk rekursif barisan aritmetika, geometri, serta bentuk gabungan affine a_n = r·a_{n-1} + d.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aritmetika: a_n = a_{n-1} + d dengan suku awal a_0.</li>
    <li>Geometri: g_n = r·g_{n-1} dengan suku awal g_0.</li>
    <li>Bentuk affine nonhomogen u_n = r·u_{n-1} + d dan rumus tertutupnya untuk r ≠ 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi affine orde satu adalah u_n = r·u_{n-1} + d dengan konstanta r, d ∈ ℝ dan n ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk r ≠ 1, cari titik tetap c = d/(1−r). 2. Bentuk selisih v_n = u_n − c yang memenuhi v_n = r·v_{n-1}. 3. Simpulkan u_n = r^n(u_0 − c) + c, atau ekivalen u_n = r^n u_0 + d(r^n − 1)/(r − 1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: u_0 = 3, u_n = 2u_{n-1} + 5 ⇒ titik tetap c = 5/(1−2) = −5. Maka u_n = 2^n(3−(−5)) + (−5) = 8·2^n − 5. Uji n=2: u_1=11, u_2=27 = 8·4 − 5. Latihan: Tentukan rumus tertutup bagi w_0 = 10, w_n = 0,5·w_{n-1} + 4. Kunci: c = 4/0,5 = 8; jadi w_n = (0,5)^n(10−8) + 8 = 2^{1-n} + 8.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk koefisien konstan r dan d; jika d bergantung pada n, metode diuraikan di cabang Matematika Diskrit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung rekurensi linear homogen (5.E) dengan bentuk nonhomogen orde satu. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus titik tetap d/(1−r) pada kasus r = 1 yang menyebabkan pembagian oleh nol.</p>
  </details>

  <details>
  <summary><h3>C. Pembentukan barisan Lucas, Pell, dan Tribonacci beserta suku kelima</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan tiga keluarga barisan rekursif klasik di luar Fibonacci untuk melatih perhitungan presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung enam suku pertama barisan Lucas, Pell, dan Tribonacci dari aturan rekursifnya serta membedakan ciri koefisien tiap barisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lucas: L_0=2, L_1=1, L_n = L_{n-1} + L_{n-2}.</li>
    <li>Pell: P_0=0, P_1=1, P_n = 2P_{n-1} + P_{n-2}.</li>
    <li>Tribonacci: T_0=0, T_1=0, T_2=1, T_n = T_{n-1} + T_{n-2} + T_{n-3}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga barisan merupakan rekurensi linear homogen berkoefisien bulat dengan orde masing-masing 2, 2, dan 3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel nilai berkolom indeks n. 2. Gunakan nilai pada baris sebelumnya sesuai koefisien tiap aturan. 3. Cocokkan suku ke-5 (L_5, P_5, T_5) dengan identitas pemeriksaan silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lucas: 2, 1, 3, 4, 7, 11 (L_5=11). Pell: 0, 1, 2, 5, 12, 29 (P_5=29). Tribonacci: 0, 0, 1, 1, 2, 4 (T_5=4). Latihan: Verifikasi identitas L_n = F_{n-1} + F_{n+1} pada n = 5. Kunci: F_4 + F_6 = 3 + 8 = 11 = L_5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus tertutup berbasis akar kubik untuk Tribonacci (melibatkan rumus Cardano di cabang Aljabar).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas contoh Fibonacci Bab 5 ke keluarga rekurensi serupa. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis T_5 = 7 karena keliru memakai indeks awal T_0=0, T_1=1, T_2=1 tanpa memperhatikan pergeseran.</p>
  </details>

  <details>
  <summary><h3>D. Barisan Menara Hanoi M_n = 2M_{n-1} + 1 dan perhitungan nilai</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan jumlah perpindahan cakram minimum pada teka-teki Menara Hanoi sebagai barisan rekursif klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan relasi M_n = 2M_{n-1} + 1, menghitung nilainya untuk n = 1..6, dan membuktikan rumus tertutup M_n = 2^n − 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi optimal tiga fase: pindah n−1 cakram ke pasak bantu, pindah cakram terbesar, pindah n−1 cakram ke tujuan.</li>
    <li>Syarat minimalitas bahwa cakram terbesar tak bisa bergerak sebelum n−1 cakram menumpuk rapi di pasak bantu.</li>
    <li>Bukti induksi rumus M_n = 2^n − 1 dengan basis M_1 = 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>M_n adalah jumlah perpindahan cakram minimum untuk memindahkan n cakram berbeda ukuran dari satu pasak ke pasak lain dengan aturan cakram besar tak boleh di atas yang lebih kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=1: M_1 = 1 = 2^1 − 1. 2. Relasi: M_n = 2M_{n-1} + 1 untuk n ≥ 2. 3. Langkah induksi: M_{k+1} = 2(2^k − 1) + 1 = 2^{k+1} − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk n = 5 cakram, M_5 = 2^5 − 1 = 31 langkah. Untuk teka-teki legenda 64 cakram, M_64 = 18.446.744.073.709.551.615 langkah (≈ 584,9 miliar tahun bila 1 langkah/detik). Latihan: Berapa tambahan langkah yang muncul saat menambah cakram dari 6 menjadi 7? Kunci: M_7 − M_6 = 127 − 63 = 64 = 2^6 langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk 3 pasak klasik; masalah Frame-Stewart untuk 4 pasak atau lebih tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung rekurensi affine (8.B) dengan contoh pemodelan klasik yang disitasi kembali di Bab 17. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rumus tertutup M_n = 2^{n-1} karena keliru menebak dari M_1=1 dan M_2=2.</p>
  </details>

  <details>
  <summary><h3>E. Perhitungan mundur vs maju (evaluasi bawah-ke-atas) pada rekurensi bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi penghitungan manual dari basis ke target dibandingkan ekspansi dari atas ke bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan alasan evaluasi bawah-ke-atas (tabulasi) menghindari duplikasi perhitungan sub-masalah dibandingkan unfolding pohon rekursi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah panggilan saat mengevaluasi F_6 mundur tanpa simpanan (25 pemanggilan).</li>
    <li>Evaluasi maju memakai tabel 1-baris hanya membutuhkan 5 penjumlahan.</li>
    <li>Pengenalan gagasan memoization secara konseptual tanpa bahasa pemrograman.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi maju (bottom-up) menghitung a_n secara berurutan dari indeks basis naik ke n; evaluasi mundur (top-down) menguraikan a_n ke sub-masalah kecil secara berulang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis tabel nilai a_{n0}, a_{n0+1}, …, a_n. 2. Hitung tiap sel tepat satu kali dari sel sebelumnya. 3. Hitung banyaknya operasi penjumlahan dibandingkan pohon pemanggilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghitung F_5 secara mundur: F_5 memanggil F_4 dan F_3; F_3 terhitung 2 kali, F_2 terhitung 3 kali, F_1 terhitung 5 kali (total 15 panggilan). Secara maju cukup isi [0, 1, 1, 2, 3, 5]. Latihan: Berapa kali F_1 dievaluasi saat menghitung F_6 dengan pohon mundur polos? Kunci: Tepat F_6 = 8 kali (karena jumlah daun 1 berbanding lurus dengan F_n).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman dinamis penuh maupun analisis memori komputer (cakupan Ilmu Komputer).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8 dan menyiapkan intuisi kompleksitas pemanggilan rekursif untuk Bab 10. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung F_10 secara manual lewat pohon ekspansi penuh sehingga rawan salah hitung akibat duplikasi cabang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Himpunan yang Didefinisikan Rekursif dan Bahasa Formal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggeser rekursi dari barisan angka ke pembangunan himpunan titik, string biner, tanda kurung seimbang, serta formula proposisional ringkas tanpa mengulang logika proposisi Buku 07.</p>

  <details>
  <summary><h3>A. Penetapan himpunan benih (basis anggota) dan operator penutup</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan bahasa umum penutupan rekursif pada semesta sembarang U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan himpunan rekursif S ⊆ U sebagai himpunan terkecil yang memuat benih S_0 dan tertutup terhadap sekumpulan operator f_i.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi sifat ketertutupan (closure) terhadap operasi unary atau binary.</li>
    <li>Penafsiran S = ⋃_{k=0}^{∞} S_k sebagai generasi berlevel.</li>
    <li>Kaitan langsung tingkat pembentukan k dengan ukuran pohon penurunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Generasi ke-k didefinisikan: S_0 = himpunan basis; S_{k+1} = S_k ∪ {hasil penerapan satu operator f_i pada anggota S_k}. Maka S = ⋃_{k=0}^∞ S_k.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis semesta U dan benih S_0. 2. Daftarkan setiap operator beserta aritasnya (1 argumen, 2 argumen, dll.). 3. Bangun daftar bertahap S_0, S_1, S_2 untuk memantau pola keanggotaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika S_0 = {2, 3} dan operator f(x, y) = x + y, maka S_1 = {2, 3, 4, 5, 6}, S_2 = {2, 3, …, 12}, dan pada akhirnya S = ℤ_{≥ 2} karena setiap bilangan bulat ≥ 2 dapat dibentuk sebagai penjumlahan angka 2 dan 3. Latihan: Tentukan S_0, S_1, S_2 untuk benih {1} dan operator tunggal f(x) = 2x + 1. Kunci: S_0={1}, S_1={1, 3}, S_2={1, 3, 7} (pola 2^k − 1).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penutupan transitif relasi umum pada teori graf/himpunan lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung tiga klausul Bab 7 ke teori himpunan konstruktif Bab 9. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan kembali S_k ketika menulis S_{k+1} sehingga anggota generasi awal hilang di tingkat berikutnya.</p>
  </details>

  <details>
  <summary><h3>B. Himpunan kelipatan bilangan bulat dan titik kisi pada bidang Cartesius</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana kombinasi linear terbatas pada ℤ² menghasilkan subkisi rekursif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan suatu pasangan titik kisi (x, y) ∈ ℤ² termasuk atau tidak termasuk dalam himpunan yang dibentuk oleh vektor langkah tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis titik awal (0, 0) dengan dua langkah pembentuk (a, b) dan (c, d).</li>
    <li>Ciri invarian modular (misal x + y habis dibagi 3) sebagai saringan nonkeanggotaan.</li>
    <li>Pembuktian kesamaan himpunan rekursif dengan deskripsi eksplisit pembangun himpunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik kisi (lattice point) adalah elemen pasangan terurut (x, y) ∈ ℤ × ℤ. Sifat I(x, y) disebut invarian bila benar di basis dan tetap benar setelah tiap operator diterapkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji I pada titik benih. 2. Buktikan jika I(x, y) benar, maka I(x+a, y+b) dan I(x+c, y+d) juga benar. 3. Untuk menyangkal keanggotaan titik (p, q), cukup tunjukkan ¬I(p, q).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal S dimulai dari (0, 0) dengan aturan (x, y) ↦ (x+2, y+1) dan (x, y) ↦ (x+1, y+2). Perhatikan invarian 3 | (x + y). Maka titik (4, 3) ∉ S sebab 4+3 = 7 tak habis dibagi 3. Latihan: Tunjukkan bahwa titik (5, 4) ∈ S pada aturan yang sama dengan menyusun urutan langkahnya. Kunci: (0,0) → (2,1) → (4,2) → (5,4) (dua kali (+2,+1) dan sekali (+1,+2)).</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada kisi berdimensi dua dengan operator translasi tetap; teori basis Gröbner dan kisi kriptografi di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan contoh geometris dari operator penutup (9.A). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira invarian saja sudah membuktikan seluruh titik memenuhi I pasti masuk S (invarian hanya syarat perlu, bukan selalu cukup).</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi himpunan string biner dan string tanda kurung seimbang</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konkatenasi string dan bahasa formal dasar seperti himpunan Dyck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan Σ* dan himpunan string tanda kurung seimbang secara rekursif serta membedakan konstruksi yang ambigu dan tak ambigu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Σ* dari basis string kosong λ dan aturan append w ↦ w·a.</li>
    <li>Aturan pembentukan string kurung seimbang: basis λ; aturan (w) dan w_1 w_2.</li>
    <li>Contoh perbandingan panjang string dan jumlah pasangan kurung.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Alfabet Σ adalah himpunan simbol berhingga (misal {0,1} atau {(,)}). Konkatenasi menyambung dua string u dan v menjadi uv dengan panjang |uv| = |u| + |v| dan |λ| = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Himpunan kurung seimbang B: Basis λ ∈ B. 2. Rekursif: jika x, y ∈ B maka (x) ∈ B dan xy ∈ B. 3. Konstruksi non-ambigu alternatif: jika x, y ∈ B maka (x)y ∈ B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: String (())() masuk B melalui λ → () → (()) dan λ → (), lalu disambung menjadi (())(). Latihan: Tunjukkan bahwa string )(() tidak dapat dibentuk oleh aturan B mana pun (identifikasi posisi kegagalan). Kunci: Karakter pertama adalah ')', sedangkan seluruh konstruksi B yang tak kosong dimulai dengan '('.</p>
  <h4>Batas Cakupan</h4>
  <p>Teori tata bahasa bebas konteks (CFG) lengkap dan otomata pushdown dibahas pada cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan objek formal yang sifatnya akan dibuktikan dengan induksi struktural di Bab 11. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan string kosong λ pada basis sehingga aturan pembentuk tidak bisa menghasilkan kurung sederhana '()'.</p>
  </details>

  <details>
  <summary><h3>D. Himpunan formula proposisional terbentuk baik (WFF) secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Meninjau sintaksis formula proposisional semata sebagai contoh klasik definisi rekursif tanpa mengulang semantik tabel kebenaran Buku 07.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara aturan pembentuk formula WFF mencegah rangkaian simbol liar seperti ∧p→q menjadi proposisi sah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis: variabel proposisional p, q, r, … dan konstanta T, F.</li>
    <li>Operator unary (¬A) dan binary (A∧B), (A∨B), (A→B), (A↔B) ber-kurung penuh.</li>
    <li>Pencegahan ambiguitas pembacaan prioritas operator melalui tanda kurung eksplisit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>WFF (well-formed formula) adalah string atas alfabet variabel, konektor logika, dan tanda kurung yang diturunkan dalam langkah berhingga dari klausul basis dan operator logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis: setiap atom p ∈ WFF. 2. Rekursif: jika A, B ∈ WFF maka (¬A), (A∧B), (A∨B), (A→B), (A↔B) ∈ WFF. 3. Ekstremal: tidak ada string lain yang termasuk WFF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: ((¬p)→(q∧r)) adalah WFF yang sah. Sebaliknya, (p∧¬q) tanpa kurung pada ¬q melanggar aturan kurung penuh ketat. Latihan: Gambarkan urutan penurunan tiga tingkat bagi ((p∨q)∧(¬r)). Kunci: Atom p, q, r → (p∨q) dan (¬r) → ((p∨q)∧(¬r)).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau contoh struktur sintaksis rekursif; tabel kebenaran, ekuivalensi, dan semantik proposisi sepenuhnya menjadi milik Buku 07.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung string formal (9.C) ke pohon penurunan (9.E) dengan batas tegas terhadap Buku 07. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membolehkan penghapusan tanda kurung sembarangan di definisi formal sehingga string p∧q∨r memiliki dua pohon urai berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Pembuktian keanggotaan dan nonkeanggotaan menggunakan pohon penurunan</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan teknik pembuktian ganda: konstruksi pohon untuk anggota dan invarian untuk bukan anggota.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan suatu objek w ∈ S melalui pohon derivasi berhingga dan membuktikan w ∉ S dengan menemukan invarian yang dilanggar w.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pohon penurunan (parse tree): daun adalah anggota basis, simpul dalam adalah hasil operator.</li>
    <li>Penggunaan invarian struktur (jumlah karakter, paritas, atau awalan) untuk menyangkal keanggotaan.</li>
    <li>Pembedaan tegas bukti konstruktif (∈) dari bukti penyangkalan (∉).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon penurunan suatu objek w ∈ S adalah pohon berakar berhingga yang akarnya w, daun-daunnya di S_0, dan setiap simpul induk dihasilkan dari anak-anaknya oleh satu aturan rekursif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk w ∈ S: bangun urutan S_0 → … → w tanpa melompati aturan. 2. Untuk w ∉ S: rumuskan sifat I yang berlaku pada seluruh S_0 dan lestari di bawah tiap operator, lalu tunjukkan I(w) salah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misalkan S dibentuk oleh λ ∈ S dan aturan w ↦ awb atau w ↦ ba. Setiap string di S pasti memiliki selisih |#a − #b| yang selalu 0 (karena basis 0, +1−1=0, +1−1=0). Maka 'aab' ∉ S karena #a−#b = 1 ≠ 0. Latihan: Buktikan apakah 'abba' ∈ S dari aturan di atas. Kunci: Tidak; satu-satunya string berpanjang 2 adalah 'ba' (dari λ ↦ ba), dan aturan w ↦ awb mengubahnya menjadi 'abab'. Setiap string berpanjang ≥ 4 di S hanya dapat dibentuk melalui pembungkusan a(w)b sehingga wajib diakhiri huruf 'b', padahal 'abba' diakhiri 'a'. Jadi 'abba' ∉ S.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma parsing CYK atau Earley untuk pohon derivasi otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan langsung menjadi bahan pembuktian induksi struktural di Bab 11. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangkal w ∈ S hanya dengan mengatakan 'sudah dicoba beberapa kali tetapi gagal terbentuk'.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Fungsi Rekursif dan Evaluasi Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fungsi rekursif tingkat lanjut secara matematis: fungsi Euclid, fungsi Ackermann yang melampaui rekursi primitif, serta bilangan Catalan.</p>

  <details>
  <summary><h3>A. Notasi fungsi bertingkat pada domain bilangan cacah</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pemanggilan bersarang (nested recursion) dengan evaluasi substitusional murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak nilai fungsi rekursif bertingkat dan bercabang dua menggunakan substitusi langkah demi langkah tanpa menebak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan rekursi linear (satu panggilan diri) dan rekursi bercabang/bersarang.</li>
    <li>Fungsi McCarthy 91 sebagai ilustrasi rekursi bersarang f(f(n+11)).</li>
    <li>Disiplin evaluasi dari ekspresi terdalam keluar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi bersarang (nested recursion) terjadi ketika argumen dari pemanggilan fungsi rekursif memuat pemanggilan terhadap fungsi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat cabang untuk argumen terdalam. 2. Substitusikan tepat satu langkah per baris. 3. Jangan menggabungkan dua pemanggilan bersarang secara terburu-buru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi McCarthy 91: M(n) = n−10 jika n &gt; 100, dan M(n) = M(M(n+11)) jika n ≤ 100. Untuk n = 99: M(99) = M(M(110)) = M(100) = M(M(111)) = M(101) = 91. Latihan: Evaluasi M(97) memakai fakta M(100) = 91 dan M(99) = 91. Kunci: M(97) = M(M(108)) = M(98) = M(M(109)) = M(99) = 91.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya fokus pada evaluasi matematis; optimasi compiler tail-call berada di cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung fondasi Bab 7 dan barisan Bab 8 ke fungsi kompleks Bab 10. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi cabang luar lebih dulu pada ekspresi f(f(x)) sebelum nilai argumen dalamnya selesai menjadi bilangan.</p>
  </details>

  <details>
  <summary><h3>B. Fungsi faktorial, pangkat bulat nonnegatif, dan jumlah parsial</h3></summary>
  <p><strong>Catatan:</strong> Merangkum fungsi rekursif primitif paling dasar yang membangun perpangkatan cepat dan agregasi deret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi rekursi linier pangkat a^n dengan rekursi pembagian dua (exponentiation by squaring).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi linier: a^0 = 1, a^n = a · a^{n-1} (n perkalian).</li>
    <li>Definisi biner: a^{2k} = (a^k)² dan a^{2k+1} = a · (a^k)².</li>
    <li>Jumlah parsial rekursif S(n) = S(n−1) + f(n) untuk verifikasi rumus tertutup.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Eksponensiasi biner mendefinisikan p(a, 0) = 1, p(a, n) = [p(a, n/2)]² untuk n genap ≥ 2, dan p(a, n) = a · [p(a, (n−1)/2)]² untuk n ganjil ≥ 1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang pangkat n dalam bentuk biner. 2. Panggil eksponensiasi biner dari n menuju 0. 3. Hitung banyaknya operasi perkalian yang dijalankan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung 3^{13} lewat pangkat biner: p(3,13) = 3·p(3,6)², p(3,6) = p(3,3)², p(3,3) = 3·p(3,1)², p(3,1) = 3·1². Hanya 5 perkalian dibanding 12 perkalian linier. Latihan: Berapa banyak pemanggilan rekursif yang terjadi untuk menghitung p(2, 16) dengan definisi biner? Kunci: 16 → 8 → 4 → 2 → 1 → 0 (5 langkah penurunan, 5 perkalian).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika modular kriptografi RSA secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti dekonstruksi faktorial (7.D) ke skema pembagian indeks logaritmik. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memanggil p(a, n/2) * p(a, n/2) secara terpisah dua kali tanpa mengkuadratkan hasilnya sehingga membuang keunggulan logaritmiknya.</p>
  </details>

  <details>
  <summary><h3>C. Fungsi Euclid untuk FPB(a, b) dan penelusuran panggilan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Memformulasikan algoritma Euclid klasik sebagai fungsi rekursif dua variabel yang bergantung pada operasi modulo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Melacak urutan panggilan rekursif fungsi Euclid gcd(a, b) dan membuktikan ketunggalan hasilnya berdasarkan lema pembagian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi: gcd(a, 0) = a untuk a &gt; 0; gcd(a, b) = gcd(b, a mod b) untuk b &gt; 0.</li>
    <li>Penggunaan identitas pembagi bersama: FPB(a, b) = FPB(b, r) jika a = bq + r.</li>
    <li>Penelusuran panggilan bertingkat untuk pasangan bilangan bulat positif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk a, b ∈ ℕ dengan a ≥ b dan tak keduanya 0, a mod b adalah sisa r tunggal dari pembagian a oleh b sehingga 0 ≤ r &lt; b.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah b = 0; bila ya, kembalikan a. 2. Bila b &gt; 0, hitung r = a mod b. 3. Panggil ulang gcd(b, r). Perhatikan b strictly decreases ke r &lt; b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: gcd(252, 105) = gcd(105, 42) = gcd(42, 21) = gcd(21, 0) = 21 (3 langkah pembagian). Latihan: Lacak nilai gcd(144, 89) dan catat banyaknya langkah modulo yang diperlukan. Kunci: (144,89) → (89,55) → (55,34) → (34,21) → (21,13) → (13,8) → (8,5) → (5,3) → (3,2) → (2,1) → (1,0); 10 langkah, FPB = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau bilangan bulat nonnegatif; algoritma Euclid diperluas (Bézout) digunakan sekilas sebagai catatan dan analisis batas langkahnya dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi studi kasus bukti kebenaran parsial dan terminasi pada Subbab 12.C serta Teorema Lamé di Bab 17. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan pasangan (0, 0) ke dalam aturan tanpa memeriksa pembagian oleh nol.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi Ackermann sebagai contoh rekursi non-primitif yang tumbuh cepat</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan batas daya komputasi rekursi primitif melalui fungsi total rekursif dua variabel Peter-Ackermann.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengevaluasi nilai fungsi Ackermann A(m, n) untuk indeks kecil (m ≤ 3) dan mengidentifikasi pola hierarki operasinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Péter-Ackermann: A(0, n) = n+1; A(m, 0) = A(m−1, 1); A(m, n) = A(m−1, A(m, n−1)).</li>
    <li>Pola tertutup kecil: A(1, n) = n+2, A(2, n) = 2n+3, A(3, n) = 2^{n+3} − 3.</li>
    <li>Penjelasan mengapa A(4, 2) sudah melampaui kapasitas notasi pangkat biasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi Ackermann A : ℕ × ℕ → ℕ terdefinisi total dengan penurunan leksikografis pada pasangan terurut (m, n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jika m = 0, hasilkan n+1. 2. Jika m &gt; 0 dan n = 0, turunkan m ke m−1 dengan n=1. 3. Jika m &gt; 0 dan n &gt; 0, evaluasi dalam dulu A(m, n−1), lalu masukkan ke A(m−1, ·).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A(1, 2) = A(0, A(1, 1)) = A(0, A(0, A(1, 0))) = A(0, A(0, A(0, 1))) = 4. Untuk m=3, n=2: A(3, 2) = 2^{5} − 3 = 29. Latihan: Hitung nilai A(2, 4) menggunakan rumus pola dan verifikasi untuk A(2, 1). Kunci: A(2, 1) = 2(1)+3 = 5; A(2, 4) = 2(4)+3 = 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan secara formal bahwa A bukan fungsi rekursif primitif (cakupan teori komputabilitas lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung rekursi bersarang (10.A) ke gagasan urutan leksikografis pada induksi kuat. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menghitung A(4, 2) secara manual atau menyamakan A(m, n) dengan eksponen sederhana m^n.</p>
  </details>

  <details>
  <summary><h3>E. Fungsi Catalan untuk penghitungan pemasangan kurung dan jalur kisi</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan rekurensi riwayat penuh (convolution recurrence) pada kombinatorika klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung bilangan Catalan C_0 hingga C_6 melalui relasi konvolusi dan mencocokkannya dengan rumus tertutup binomial.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rekursif: C_0 = 1 dan C_{n+1} = ∑_{i=0}^{n} C_i C_{n-i}.</li>
    <li>Makna kombinatorik: jumlah string kurung seimbang sepanjang 2n dan pohon biner penuh berdaun n+1.</li>
    <li>Kecocokan dengan rumus tertutup C_n = (1/(n+1))·C(2n, n).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Catalan C_n (n ∈ ℕ) menghitung struktur dekomposisi biner yang memenuhi konvolusi Cauchy atas seluruh indeks lebih kecil 0 ≤ i ≤ n−1.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan C_0 = 1. 2. Untuk setiap n ≥ 0, jumlahkan produk C_i · C_{n-i} dari i = 0 hingga n. 3. Uji nilai terhadap [1/(n+1)]·(2n)!/(n!·n!).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: C_1 = C_0C_0 = 1; C_2 = C_0C_1 + C_1C_0 = 2; C_3 = 1·2 + 1·1 + 2·1 = 5; C_4 = 1·5 + 1·2 + 2·1 + 5·1 = 14. Latihan: Hitung C_5 lewat konvolusi dan cocokkan dengan rumus binomial. Kunci: C_5 = 1·14 + 1·5 + 2·2 + 5·1 + 14·1 = 42; binomial: (1/6)·C(10,5) = 252/6 = 42.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus tertutup Catalan melalui metode refleksi lintasan atau fungsi pembangkit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung string kurung (9.C) ke pohon biner penuh yang akan dibuktikan di Bab 11 dan triangulasi Bab 14. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan suku i = 0 dan i = n (yaitu C_0·C_n) saat mengevaluasi jumlah konvolusi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Induksi Struktural pada Objek Rekursif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan properti struktural langsung di atas definisi rekursif (string, pohon biner, ekspresi aritmetika) tanpa memaksakan konversi indeks numerik.</p>

  <details>
  <summary><h3>A. Kerangka induksi struktural: basis, langkah konstruksi, dan simpulan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan prinsip induksi yang mencerminkan aturan pembentuk himpunan rekursif S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun kerangka bukti induksi struktural yang berpadanan satu-ke-satu dengan setiap klausul basis dan operator pembentuk suatu himpunan S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis: buktikan P(s) untuk setiap anggota benih s ∈ S_0.</li>
    <li>Langkah induksi: untuk tiap operator f ber-aritas r, asumsikan P(x_1),…,P(x_r) lalu buktikan P(f(x_1,…,x_r)).</li>
    <li>Simpulan: P(x) berlaku untuk setiap x ∈ S berkat klausul ekstremal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi struktural adalah metode pembuktian ∀x ∈ S, P(x) dengan membuktikan P bertahan di seluruh elemen dasar S_0 dan terpelihara oleh setiap aturan konstruksi S.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftarkan seluruh klausul pembentuk S. 2. Tulis satu sub-bukti basis per elemen/tipe benih. 3. Tulis satu sub-bukti langkah induktif per operator f_i. 4. Tutup dengan merujuk Prinsip Induksi Struktural.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika S didefinisikan dari benih {a} dan dua aturan w ↦ aw serta w ↦ wb, bukti struktural wajib punya 1 kasus basis (a) dan 2 kasus induktif (aw dan wb). Latihan: Mengapa klausul ekstremal wajib ada agar induksi struktural sah? Kunci: Karena tanpa klausul ekstremal, mungkin ada elemen asing di luar hasil konstruksi yang tidak tercakup basis maupun operator.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koinduksi pada struktur data tak berhingga (streams/bisimulation).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung himpunan rekursif (Bab 9) menuju bukti-bukti spesifik pada Subbab 11.B–11.E. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan satu operator pembentuk pada langkah induktif sehingga sifat tersebut belum terjamin bagi objek yang memakai operator itu.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian sifat string seimbang: jumlah kurung buka sama dengan kurung tutup</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan induksi struktural pertama pada himpunan string tanda kurung seimbang B dari Bab 9.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi struktural bahwa untuk setiap string w ∈ B, berlaku L(w) = R(w) di mana L adalah cacah '(' dan R adalah cacah ')'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis λ: L(λ) = 0 = R(λ).</li>
    <li>Langkah operator bungkus w ↦ (w): L((w)) = L(w)+1 = R(w)+1 = R((w)).</li>
    <li>Langkah konkatenasi w_1 w_2: sifat aditif L(w_1 w_2) = L(w_1)+L(w_2).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi hitung L, R : Σ* → ℕ menghitung banyaknya kemunculan karakter '(' dan ')' dalam sebuah string.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek basis L(λ)=R(λ)=0. 2. Asumsikan L(x)=R(x) dan L(y)=R(y). 3. Buktikan L((x)) = R((x)) dan L(xy) = L(x)+L(y) = R(x)+R(y) = R(xy).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada w = (()()), baik '(' maupun ')' muncul tepat 3 kali. Namun perhatikan ')(' juga memenuhi L=R=1 tetapi tidak berada di B. Latihan: Tunjukkan sifat bahwa setiap string tak kosong di B berpanjang genap dengan induksi struktural. Kunci: Basis |λ|=0 genap; |(x)|=|x|+2 genap; |xy|=|x|+|y| genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Kesamaan L(w)=R(w) hanya syarat perlu bagi w ∈ B; syarat cukup membutuhkan pemeriksaan awalan di Subbab 11.C.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan definisi himpunan B (9.C) menuju sifat awalan (11.C). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa setiap string dengan jumlah '(' dan ')' sama pasti merupakan anggota B.</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian ketidaknegatifan selisih awalan pada string kurung</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan karakterisasi penuh string tanda kurung seimbang melalui sifat prefix balance.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi struktural bahwa untuk setiap awalan (prefix) p dari w ∈ B, selalu berlaku L(p) ≥ R(p).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi awalan p dari string w (∃q ∈ Σ* sehingga w = pq).</li>
    <li>Analisis seluruh kemungkinan bentuk awalan p dari string (x) dan dari string xy.</li>
    <li>Penggabungan L(w)=R(w) dan syarat awalan L(p)≥R(p) sebagai karakterisasi penuh B.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi keseimbangan b(s) = L(s) − R(s). String w memenuhi syarat awalan tak negatif bila ∀p prefix(w), b(p) ≥ 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis λ: satu-satunya awalan adalah λ, b(λ) = 0 ≥ 0. 2. Operator (x): awalan berupa λ (b=0), '(' diikuti awalan x (b=1+b(p_x)≥1), atau (x) penuh (b=0). 3. Operator xy: awalan berupa awalan x (b≥0), atau x penuh diikuti awalan y (b=b(x)+b(p_y)=0+b(p_y)≥0).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada '())(', awalan '())' memberi L=1, R=2 sehingga b = −1 &lt; 0; gagal memenuhi syarat awalan sehingga bukan anggota B. Latihan: Periksa nilai b pada seluruh awalan dari '(())()' untuk memastikan tak pernah turun di bawah nol. Kunci: Barisan b: 0, 1, 2, 1, 0, 1, 0 (semuanya ≥ 0 dan berakhir di 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Arah kebalikan (jika b(w)=0 dan ∀p, b(p)≥0 maka w ∈ B) cukup dinyatakan atau disarankan memakai induksi kuat atas panjang |w|.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Subbab 11.B untuk karakterisasi lengkap bahasa Dyck. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memanfaatkan fakta b(x) = 0 (dari Subbab 11.B) saat mengevaluasi awalan berbentuk x·p_y.</p>
  </details>

  <details>
  <summary><h3>D. Pembuktian sifat pohon biner penuh: daun L sama dengan simpul dalam I + 1</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan induksi struktural pada tipe data graf asiklik berakar klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dua identitas dasar pohon biner penuh (extended binary tree): L(T) = I(T) + 1 dan total simpul n(T) = 2I(T) + 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rekursif pohon biner penuh: basis satu simpul akar; aturan T = (T_1 • T_2).</li>
    <li>Penghitungan daun L(T) dan simpul dalam I(T) secara rekursif.</li>
    <li>Penggabungan dua subpohon T_1 dan T_2 pada langkah induksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pohon biner penuh T: (1) satu simpul tunggal adalah pohon biner penuh (L=1, I=0); (2) bila T_1, T_2 pohon biner penuh, maka menyambungkan keduanya sebagai anak kiri dan kanan dari akar baru r membentuk pohon biner penuh T.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis T=•: L(T)=1, I(T)=0 ⇒ 1 = 0+1. 2. HIK struktural: L(T_1)=I(T_1)+1 dan L(T_2)=I(T_2)+1. 3. Langkah gabung: I(T) = I(T_1)+I(T_2)+1 dan L(T) = L(T_1)+L(T_2) = (I(T_1)+1)+(I(T_2)+1) = (I(T_1)+I(T_2)+1)+1 = I(T)+1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon dengan 1 akar, 2 anak kiri-kanan, dan anak kiri bercabang 2 memiliki I = 2 simpul dalam dan L = 3 daun (3 = 2+1; total n = 5). Latihan: Jika suatu pohon biner penuh memiliki tepat 17 daun, berapa jumlah simpul dalam dan total simpulnya? Kunci: I = L − 1 = 16; total simpul n = 17 + 16 = 33.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pohon biner penuh (tiap simpul punya tepat 0 atau 2 anak); tidak berlaku bagi pohon biner umum yang memiliki simpul beranak 1.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prasyarat untuk latihan kedalaman pohon pada Bab 15. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3 &amp; §11.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah mengira akar baru pada penggabungan T_1 dan T_2 ikut dihitung sebagai daun.</p>
  </details>

  <details>
  <summary><h3>E. Induksi struktural pada ekspresi aritmetika bertanda kurung</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan induksi struktural untuk membuktikan sifat sintaksis ekspresi aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi struktural bahwa dalam setiap ekspresi aritmetika biner ber-kurung penuh, jumlah operator sama dengan jumlah operand dikurangi satu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi himpunan ekspresi E: basis konstanta/variabel; aturan (e_1 ⊕ e_2) untuk ⊕ ∈ {+, −, ×, ÷}.</li>
    <li>Fungsi hitung op(e) (jumlah operator) dan num(e) (jumlah operand).</li>
    <li>Analogi langsung dengan identitas daun dan simpul dalam pohon biner penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Operand adalah elemen basis (angka atau variabel); operator adalah simbol biner ⊕ yang menggabungkan tepat dua sub-ekspresi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis e ∈ Basis: op(e)=0, num(e)=1 ⇒ op(e) = num(e)−1. 2. Langkah (e_1 ⊕ e_2): op(e) = op(e_1)+op(e_2)+1 = (num(e_1)−1)+(num(e_2)−1)+1 = num(e_1)+num(e_2)−1 = num(e)−1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada (((3+5)×2)−4), terdapat 4 operand {3,5,2,4} dan 3 operator {+,×,−}; tepat 3 = 4−1. Latihan: Mengapa operator unary seperti negasi (−x) melanggar identitas op = num − 1? Kunci: Karena operator unary menambah 1 operator tanpa menambah operand baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas evaluasi nilai numerik atau penanganan pembagian nol pada saat runtime ekspresi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan menghubungkan ekspresi aritmetika ke pohon biner penuh (11.D). Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung tanda minus sebagai bilangan negatif sekaligus operator biner sehingga perhitungan op dan num tidak sinkron.</p>
  </details>

  <details>
  <summary><h3>F. Ketunggalan pohon urai (unique readability) pada ekspresi berkurung penuh</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan alasan tanda kurung penuh menjamin setiap ekspresi aritmetika hanya dapat diuraikan dengan tepat satu cara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan bukti bahwa setiap operator utama dalam ekspresi aritmetika berkurung penuh berada tepat pada kedalaman kurung bernilai 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi kedalaman kurung d(s) = L(s) − R(s) sepanjang karakter string dari kiri ke kanan.</li>
    <li>Sifat: setiap sub-ekspresi e_1 dan e_2 memenuhi d ≥ 0 dan berakhir di d = 0.</li>
    <li>Posisi operator biner utama sebagai satu-satunya titik di luar kurung dalam.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbacaan tunggal (unique readability) berarti tidak ada string ekspresi sah yang memiliki dua pohon penurunan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan tiap awalan sejati tak kosong dari ekspresi majemuk (e_1 ⊕ e_2) memiliki kedalaman kurung ≥ 1. 2. Di dalam (e_1 ⊕ e_2), operator utama ⊕ muncul tepat setelah karakter terakhir e_1 di mana selisih kurung turun kembali ke tepat 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ((2+3)×(4−1)), kedalaman kurung saat membaca '(' pembuka adalah 1, masuk '(2+3)' naik ke 2 lalu kembali ke 1 tepat sebelum '×'; sehingga '×' tunggal sebagai operator utama. Latihan: Tunjukkan mengapa '2+3×4' tanpa kurung gagal memiliki keterbacaan tunggal secara struktural. Kunci: Tanpa konvensi prioritas eksternal, string dapat diurai sebagai ((2+3)×4) = 20 atau (2+(3×4)) = 14.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma shunting-yard Dijkstra untuk mengonversi infix ke notasi postfix.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung sifat ekspresi aritmetika (11.E) dengan syarat anti-ambiguitas sintaksis (9.D). Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pencabutan kurung terluar saja merusak ketunggalan; yang merusak adalah penghapusan kurung dalam di sekitar sub-ekspresi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Relasi Timbal Balik antara Induksi Kuat dan Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan dua paruh buku: memperlihatkan bagaimana definisi rekursif merancang struktur pembuktian induksi kuat, dan sebaliknya bagaimana induksi kuat menjamin terminasi serta ketunggalan rekursi.</p>

  <details>
  <summary><h3>A. Bagaimana klausul rekursif menentukan banyaknya kasus basis induksi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cermin struktural antara cabang-cabang definisi fungsi dan kasus-kasus pembuktian sifatnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan setiap klausul basis dalam suatu definisi rekursif secara otomatis menjadi daftar kasus basis wajib dalam bukti induksi sifat fungsi tersebut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Satu-ke-satu cabang basis definisi ↔ kasus basis bukti.</li>
    <li>Penggunaan rentang basis pada fungsi seperti f(0), f(1), f(2).</li>
    <li>Pemisahan indeks langkah induktif tepat di atas elemen basis terbesar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip korespondensi rekursi-induksi menyatakan bahwa bentuk pembuktian sifat S(f(x)) mengikuti pola cabang definisi f(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Daftar semua cabang basis f. 2. Jadikan setiap cabang basis sebagai satu uji langsung S(f(b)). 3. Jadikan setiap cabang rekursif f(x) = G(f(y_1),…,f(y_r)) sebagai langkah induktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena definisi F_n punya dua basis (F_0=0, F_1=1) dan satu aturan rekursif (n≥2), maka bukti identitas linear F_n otomatis butuh dua basis dan satu langkah induktif mulai n=2. Latihan: Jika suatu fungsi didefinisikan untuk n=0, n=1, n=2 secara eksplisit dan f(n)=f(n−3)+f(n−1) untuk n≥3, rancang kerangka bukti induksinya. Kunci: Tiga kasus basis (n=0, 1, 2) dan langkah induktif n≥3 dengan HIK 0 ≤ j ≤ n−1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prinsip Curry-Howard dalam teori tipe formal (cakupan logika komputer lanjut).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung Bab 7–11 kembali ke teknik penulisan bukti Bab 3. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuat hanya satu basis dalam bukti padahal fungsi rekursif yang dibuktikan memiliki dua cabang basis terpisah.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan hipotesis induksi langsung dari parameter pemanggilan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Membantu pembaca menentukan indeks j* apa yang harus dipakai di dalam HIK tanpa menebak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membaca daftar panggilan rekursif pada suatu definisi untuk menyusun penerapan HIK yang sah dan lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekstraksi himpunan parameter {y_1, …, y_r} dari ruas kanan aturan rekursif.</li>
    <li>Pembuktian syarat ketat y_i &lt; x dan y_i ∈ domain untuk tiap panggilan.</li>
    <li>Penyatuan kembali hasil HIK S(f(y_i)) melalui fungsi penggabung G.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pengukur penurunan (variant/measure) μ : D → ℕ menjamin setiap parameter rekursif y_i memenuhi μ(y_i) &lt; μ(x).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis ulang definisi f(x) = G(f(y_1),…,f(y_r)). 2. Terapkan HIK pada setiap y_i setelah membuktikan n0 ≤ y_i &lt; x. 3. Buktikan bahwa sifat S terjaga oleh operasi G.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk fungsi merge-count C(1)=0 dan C(n) = C(⌊n/2⌋) + C(⌈n/2⌉) + n (n≥2), parameter rekursifnya adalah ⌊n/2⌋ dan ⌈n/2⌉; keduanya berada di [1, n−1] untuk n≥2. Latihan: Tunjukkan alasan bahwa saat membuktikan C(n) ≤ n·⌈log_2 n⌉ untuk n ≥ 1, kita cukup memanggil HIK pada kedua nilai lantai dan atap tersebut. Kunci: Untuk n ≥ 2 berlaku 1 ≤ ⌊n/2⌋ ≤ ⌈n/2⌉ &lt; n, sehingga keduanya tercakup HIK.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Master untuk penyelesaian asimtotik rekurensi divide-and-conquer penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Subbab 12.A ke argumen pembagian tak tetap. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kasus ⌈n/2⌉ &lt; n saat n = 1 (di mana ⌈1/2⌉ = 1 tidak mengecil, untungnya n=1 sudah jadi basis).</p>
  </details>

  <details>
  <summary><h3>C. Pembuktian kebenaran parsial dan terminasi fungsi Euclid</h3></summary>
  <p><strong>Catatan:</strong> Membedakan bukti 'jika berhenti maka benar' dari bukti 'pasti berhenti dalam langkah berhingga'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan terminasi sekaligus kebenaran total fungsi Euclid gcd(a, b) melalui induksi kuat pada argumen kedua b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kebenaran parsial (hasil sesuai spesifikasi bila berhenti) vs kebenaran total (ditambah terminasi).</li>
    <li>Invarian pembagi bersama FPB(a, b) = FPB(b, a mod b).</li>
    <li>Induksi kuat atas b ∈ ℕ: sisa r = a mod b selalu memenuhi 0 ≤ r &lt; b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kebenaran total suatu prosedur rekursif terdiri atas: (1) terminasi pada setiap masukan sah, dan (2) keluaran sama dengan spesifikasi matematis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis b = 0: gcd(a, 0) langsung berhenti dan mengembalikan a = FPB(a, 0) (untuk a &gt; 0). 2. HIK: untuk semua 0 ≤ j &lt; b, gcd(x, j) berhenti dan mengembalikan FPB(x, j). 3. Untuk b &gt; 0: hitung r = a mod b. Karena 0 ≤ r &lt; b, oleh HIK gcd(b, r) berhenti dan mengembalikan FPB(b, r) = FPB(a, b).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada gcd(35, 14), r = 35 mod 14 = 7 &lt; 14, sehingga panggilan bergeser ke (14, 7); lalu r = 0 &lt; 7 menghasilkan (7, 0) → 7. Latihan: Mengapa invarian pembagi bersama FPB(a, b) = FPB(b, r) tetap benar untuk r = a − bq? Kunci: Jika d | a dan d | b maka d | (a−bq)=r; sebaliknya jika d | b dan d | r maka d | (bq+r)=a. Jadi himpunan pembagi bersama keduanya identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi formal perangkat lunak menggunakan logika Hoare penuh dibahas pada cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan secara tuntas fungsi Euclid yang diperkenalkan di Subbab 10.C. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuktikan invarian FPB(a, b) = FPB(b, r) lalu mengklaim kebenaran total tanpa membuktikan r &lt; b untuk menjamin terminasi.</p>
  </details>

  <details>
  <summary><h3>D. Teorema rekursi sederhana: ketunggalan fungsi yang didefinisikan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Menjamin secara matematis bahwa tidak mungkin ada dua fungsi berbeda yang memenuhi spesifikasi rekursif identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat bahwa jika f, g : ℕ → Y memenuhi basis yang sama dan aturan rekursif yang sama, maka f = g.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan teorema ketunggalan fungsi untuk relasi yang hanya merujuk pendahulu lebih kecil.</li>
    <li>Penggunaan induksi kuat atas n dengan predikat P(n): f(n) = g(n).</li>
    <li>Pembedaan antara definisi eksistensi fungsi dan bukti ketunggalannya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua fungsi f, g : D → Y dikatakan sama (f = g) jika dan hanya jika ∀n ∈ D berlaku f(n) = g(n).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n = 0: f(0) = c_0 = g(0). 2. HIK: untuk semua 0 ≤ j ≤ k, f(j) = g(j). 3. Langkah k+1: karena f(k+1) dan g(k+1) dihitung dari aturan sama G terhadap nilai-nilai j ≤ k yang semuanya sama menurut HIK, maka f(k+1) = g(k+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua cara mendefinisikan Fibonacci—satu dengan rumus rekursif dan satu dengan rumus Binet—harus menghasilkan barisan identik karena keduanya cocok pada n=0, n=1 dan memenuhi a_n = a_{n-1}+a_{n-2}. Latihan: Gunakan argumen ketunggalan untuk membuktikan dua barisan x_n dan y_n dengan x_0=y_0=1, x_1=y_1=2, dan aturan sama a_n=3a_{n-1}−a_{n-2} pasti sama di n=100. Kunci: Induksi kuat dua basis (0 dan 1) membuktikan ∀n ≥ 0, x_n = y_n, khususnya n = 100.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian eksistensi formal dalam teori himpunan ZFC (melalui graf himpunan terhingga) berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pemeriksaan well-definedness (7.B) ke landasan teoritis yang ketat. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua fungsi yang punya rumus berbeda tidak mungkin sama secara ekstensional pada domain ℕ.</p>
  </details>

  <details>
  <summary><h3>E. Pemetaan ukuran objek struktural ke induksi kuat pada bilangan asli</h3></summary>
  <p><strong>Catatan:</strong> Memperlihatkan bagaimana setiap bukti induksi struktural secara prinsip dapat diterjemahkan menjadi induksi kuat pada ukuran objek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih fungsi ukuran μ : S → ℕ (panjang string, tinggi pohon, atau jumlah simpul) yang turun ketat pada setiap aturan konstruksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilihan ukuran: |w| untuk string, jumlah simpul n(T) untuk pohon, jumlah operator op(e) untuk ekspresi.</li>
    <li>Penurunan ketat μ(sub-objek) &lt; μ(objek induk) sebagai syarat wajib.</li>
    <li>Perbandingan keringkasan bukti induksi struktural langsung vs induksi kuat atas μ.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Homomorfisme ukuran μ : S → ℕ memetakan objek rekursif ke bilangan cacah sehingga untuk setiap aturan x = f(x_1,…,x_r) berlaku μ(x_i) &lt; μ(x) untuk semua i.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan fungsi ukuran μ yang bernilai di ℕ. 2. Definisikan predikat Q(n): ∀x ∈ S dengan μ(x) = n berlaku P(x). 3. Jalankan induksi kuat atas n.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pohon biner penuh, setiap penggabungan T = (T_1 • T_2) memberi n(T) = n(T_1)+n(T_2)+1, sehingga n(T_1) &lt; n(T) dan n(T_2) &lt; n(T) selalu terpenuhi. Latihan: Tunjukkan bahwa tinggi pohon h(T) tidak cukup untuk mengukur langkah pada string konkatenasi xy (jika pakai |x|+|y|, mengapa panjang lebih tepat?). Kunci: Bila x = λ maka |xy| = |y| tidak mengecil; harus dipastikan hanya sub-komponen sejati yang dipakai atau memakai aturan non-ambigu.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau objek diskrit berhingga; tidak mencakup ordinal transfinit.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 11 (induksi struktural) dan Bab 2–6 (induksi kuat numerik) dalam satu perspektif. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ukuran yang tidak turun ketat (hanya ≤) ketika mengonversi rekursi menjadi induksi kuat atas bilangan asli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Diagnosis Kesalahan Umum dalam Induksi Kuat dan Rekursi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima pola cacat logis tersering pada bukti induksi kuat dan definisi rekursif beserta cara memperbaikinya secara formal.</p>

  <details>
  <summary><h3>A. Celah basis tersembunyi ketika langkah induktif memakai k - 2 atau lebih jauh</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana lubang satu nilai awal membuat seluruh rantai induksi runtuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendeteksi indeks keluar domain (out-of-bounds) pada langkah induktif yang merujuk j = k − r dan memperbaiki banyaknya kasus basis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan jarak mundur maksimum pada langkah k+1.</li>
    <li>Ilustrasi 'semua bilangan ≥ 1 kelipatan 3' palsu akibat basis tunggal.</li>
    <li>Koreksi jumlah basis dan batas bawah nilai k.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Celah basis (base-case gap) adalah satu atau lebih nilai m ∈ ℤ_{≥ n0} yang tidak diuji di Langkah Basis maupun tidak dapat diturunkan dari nilai ≥ n0 di Langkah Induktif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Substitusikan k = nilai terkecil di Langkah Induktif. 2. Evaluasi seluruh indeks yang dipanggil oleh HIK. 3. Jika ada indeks &lt; n0, tambahkan kasus m = k+1 tersebut ke Langkah Basis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim palsu a_n = 0 untuk semua n ≥ 0 bila a_0=0, a_1=1, a_n = a_{n-2} (n≥2). Langkah induktif 'a_{k+1} = a_{k-1} = 0' tampak benar, tetapi karena a_1 tak diuji, seluruh suku ganjil bernilai 1! Latihan: Jika suatu bukti memakai P(m−5) untuk membuktikan P(m) dengan n0 = 4, nilai mana saja yang wajib masuk Langkah Basis? Kunci: {4, 5, 6, 7, 8} agar untuk m ≥ 9 diperoleh m−5 ≥ 4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kesalahan indeks batas bawah; kesalahan aljabar biasa di dalam manipulasi rumus dibahas di Buku 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali aturan lebar basis dari Subbab 2.B dengan contoh bukti gagal. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kalimat 'serupa dengan kasus sebelumnya' menutupi fakta bahwa indeks mundur telah melewati n0.</p>
  </details>

  <details>
  <summary><h3>B. Kesalahan melompati syarat 1 &lt; d &lt; n pada bukti faktorisasi</h3></summary>
  <p><strong>Catatan:</strong> Membongkar cacat penalaran saat menulis pemecahan bilangan m = a·b tanpa mengecualikan faktor trivial 1 dan m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan mengapa mengabaikan syarat faktor sejati 1 &lt; a, b &lt; m membuat bukti eksistensi faktorisasi prima menjadi sirkular.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan trivial m = 1 · m melanggar batas atas a, b &lt; m dan batas bawah a, b &gt; 1.</li>
    <li>Perbedaan bilangan prima (tidak punya faktor sejati) dan komposit (wajib punya faktor sejati).</li>
    <li>Pemisahan kasus eksplisit sebelum memanggil HIK.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor sejati (proper nontrivial divisor) dari m &gt; 1 adalah bilangan bulat d dengan d | m dan 1 &lt; d &lt; m.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sebelum menulis m = a·b, pastikan asumsi 'm komposit' sudah dinyatakan. 2. Segera tulis ketaksamaan 2 ≤ a ≤ m−1 dan 2 ≤ b ≤ m−1. 3. Baru panggil HIK pada a dan b.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang pembaca langsung menulis 'ambil m = a·b, oleh HIK a dan b produk prima', maka untuk m = 7 satu-satunya pemecahan adalah 1×7: baik 1 (di luar domain) maupun 7 (belum terbukti!) gagal memenuhi HIK. Latihan: Mengapa bilangan 2 sendiri harus ditangani terpisah pada basis eksistensi prima? Kunci: Karena tidak ada bilangan bulat di antara 1 dan 2, sehingga 2 tidak punya faktor sejati dan langsung prima.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian ulang Teorema Dasar Aritmetika penuh sudah dituntaskan di Bab 4.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung peringatan batas domain (3.C) ke aplikasi teori bilangan (4.B). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis 'karena m habis dibagi a maka a &lt; m' tanpa mengecek bahwa a ≠ 1 dan a ≠ m.</p>
  </details>

  <details>
  <summary><h3>C. Paradoks semua kuda berwarna sama akibat transisi k=1 ke k=2 gagal</h3></summary>
  <p><strong>Catatan:</strong> Membedah paradoks klasik Pólya untuk menunjukkan keharusan irisan tak kosong dalam argumen pergeseran himpunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi titik putus eksak pada bukti palsu 'semua kuda berwarna sama' (transisi dari n=1 ke n=2) dan membandingkannya dengan kondisi celah basis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis n = 1: satu kuda pasti berwarna sama dengan dirinya sendiri.</li>
    <li>Argumen langkah induktif: buang kuda pertama (sisa k), buang kuda terakhir (sisa k), pakai kuda perantara di irisan.</li>
    <li>Kegagalan irisan pada transisi k = 1 → k+1 = 2 karena kedua himpunan berukuran 1 saling lepas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika H = {h_1, …, h_{k+1}}, dua subhimpunan A = {h_1,…,h_k} dan B = {h_2,…,h_{k+1}} mempunyai irisan A ∩ B = {h_2,…,h_k} beranggotakan k − 1 elemen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kardinalitas irisan |A ∩ B| = (k+1) − 2 = k − 1. 2. Agar argumen transitivitas warna sah, wajib |A ∩ B| ≥ 1, yakni k ≥ 2. 3. Periksa kebenaran pada basis n = 2 (dua kuda sembarang tak harus sama warna).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk k = 1, H = {h_1, h_2}, A = {h_1}, dan B = {h_2}; irisannya A ∩ B = ∅! Jadi tidak ada kuda penghubung untuk menyamakan warna h_1 dengan h_2. Latihan: Jika ada fakta tambahan bahwa dua kuda sembarang selalu sama warna (basis n = 2 benar), apakah seluruh bukti langsung sah untuk semua n ≥ 1? Kunci: Ya, karena langkah k ≥ 2 menjamin |A ∩ B| ≥ 1 sehingga transitivitas berjalan.</p>
  <h4>Batas Cakupan</h4>
  <p>Paradoks serupa pada graf/turnamen (seperti 'semua titik berderajat sama') tidak dibahas berulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyajikan contoh klasik paling terkenal tentang kegagalan tersembunyi langkah transisi pertama. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka langkah induktif palsu hanya karena memakai dua subhimpunan; sesungguhnya letak cacatnya tepat pada ketiadaan irisan saat k = 1.</p>
  </details>

  <details>
  <summary><h3>D. Rekursi tak berakhir karena argumen gagal mengecil menuju basis</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis definisi fungsi rekursif yang tampak benar secara aljabar tetapi gagal mencapai kasus basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan input spesifik yang memicu loop tak hingga atau lompatan melewati basis pada suatu definisi rekursif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola 1: melompati basis (contoh f(0)=1, f(n)=f(n−2) dipanggil pada n=3 → f(1) → f(−1)).</li>
    <li>Pola 2: argumen tetap (contoh g(n) = g(⌊n/2⌋ + 1) dipanggil pada n=2 → g(2)).</li>
    <li>Pola 3: kesalahan tanda pada pembagian atau pengurangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekursi divergen (non-terminating) terjadi bila terdapat minimal satu x ∈ D yang menghasilkan barisan panggilan tak berhingga x → x_1 → x_2 → … tanpa pernah mencapai basis D_0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji input batas tepat di atas basis (n0+1, n0+2). 2. Cek titik tetap g(x) = x pada fungsi penurun argumen. 3. Pastikan semua nilai transisi tetap berada di dalam domain D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi h(n) = h(n−2) + 1 dengan basis h(0)=0 bila dipanggil pada n=5 meluncur ke 3 → 1 → −1 → −3 → …, melompati basis 0! Latihan: Cari titik tetap yang membuat rekursi f(n) = f(⌈n/2⌉) (basis f(0)=0) tak pernah berhenti. Kunci: Untuk n = 1, ⌈1/2⌉ = 1, sehingga f(1) terus memanggil f(1) selamanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Halting Turing secara formal (cakupan Ilmu Komputer Teoritis).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung syarat penurunan ukuran μ(y) lebih kecil secara ketat dari μ(x) pada Subbab 7.C dan 12.B. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji fungsi rekursif pada nilai genap atau kelipatan tertentu sehingga melewatkan loop pada input ganjil.</p>
  </details>

  <details>
  <summary><h3>E. Audit perbaikan naskah bukti cacat beserta koreksi formalnya</h3></summary>
  <p><strong>Catatan:</strong> Melatih keterampilan menyunting draf bukti nyata yang mengandung beberapa cacat kecil sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan memperbaiki minimal tiga cacat berbeda (rentang HIK, basis kurang, dan lompatan pembenaran) dalam satu paragraf bukti induksi kuat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Protokol audit empat lapis: domain &amp; P(n), jumlah basis, legalitas setiap pemanggilan HIK, dan kalimat penutup.</li>
    <li>Penggunaan tanda koreksi marginal untuk memisahkan klaim sah dari celah.</li>
    <li>Penulisan ulang versi bersih yang lulus seluruh uji deduktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Audit bukti adalah pemeriksaan langkah demi langkah setiap inferensi logis untuk memastikan tidak ada premis tak tertulis atau pelanggaran batas domain.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tandai setiap kemunculan kata 'oleh hipotesis induksi'. 2. Cek apakah indeks argumennya benar-benar di [n0, k]. 3. Uji langkah induksi pada nilai k terkecil yang diizinkan. 4. Tulis ulang bagian yang bocor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Draf cacat mengklaim '∀n ≥ 1, n = 2^a·b dengan b ganjil'. Draf lupa memeriksa b ≥ 1 dan tidak memisahkan kasus m genap vs ganjil saat memanggil HIK pada m/2. Perbaikan: pastikan untuk m genap ≥ 2, 1 ≤ m/2 ≤ m−1 sehingga HIK sah dipakai; untuk m ganjil pilih a=0, b=m. Latihan: Temukan cacat pada bukti 'semua n ≥ 12 dapat ditulis 4x + 5y': basis n=12,13,14, lalu m = (m−4)+4. Kunci: Basis kurang satu nilai! Untuk m = 15, m−4 = 11 &lt; 12; tambahkan basis n = 15 = 3·5.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti induksi kuat dan rekursi; penyuntingan gaya kalimat umum merujuk Buku 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan langsung dipakai sebagai standar koreksi mandiri di Bab 14–15. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperbaiki satu kesalahan permukaan (misal salah hitung) tanpa memeriksa ulang apakah basis sudah mencukupi untuk langkah yang diubah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Workshop Pembuktian Induksi Kuat Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab ini merupakan bengkel kerja pemecahan masalah nyata menggunakan induksi kuat di lintas topik: teori bilangan, barisan, geometri diskrit, dan kombinatorika.</p>

  <details>
  <summary><h3>A. Latihan faktorisasi dan representasi bilangan dalam jumlah pangkat dua</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan dekomposisi bilangan dengan manipulasi eksponen pangkat dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan klaim dekomposisi bilangan bulat seperti representasi Zeckendorf (jumlah Fibonacci tak berurutan) dan faktorisasi 2^a·b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Strategi tamak (greedy): kurangkan bilangan Fibonacci terbesar F_t ≤ n.</li>
    <li>Verifikasi bahwa sisa n − F_t selalu memenuhi n − F_t &lt; F_{t-1} sehingga tak ada dua Fibonacci berurutan.</li>
    <li>Penerapan HIK pada sisa r = n − F_t ∈ [1, n−1].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Zeckendorf menyatakan setiap bilangan bulat positif n dapat ditulis secara tunggal sebagai jumlah satu atau lebih bilangan Fibonacci berbeda yang tidak berurutan (F_i dengan indeks berjarak ≥ 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n = 1 = F_2. 2. HIK: berlaku untuk semua 1 ≤ j ≤ k. 3. Ambil m = k+1; pilih F_t terbesar ≤ m. 4. Jika m = F_t selesai; bila r = m − F_t &gt; 0, tunjukkan r &lt; F_{t-1} (sebab F_t + F_{t-1} = F_{t+1} &gt; m), lalu pakai HIK pada r.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk m = 20, F_t = 13 (F_7); sisa 20−13 = 7 &lt; 8 (F_6); dari 7 ambil 5 (F_5); sisa 2 = F_3. Maka 20 = 13 + 5 + 2 = F_7 + F_5 + F_3. Latihan: Tentukan representasi Zeckendorf dari n = 50. Kunci: 50 = 34 + 13 + 3 = F_9 + F_7 + F_4.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membuktikan bagian eksistensi; ketunggalan representasi Zeckendorf diberikan sebagai tantangan pengayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis representasi biner (2.E) dan barisan Fibonacci (Bab 5). Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan F_1 = 1 dan F_2 = 1 secara ganda dalam penulisan representasi sehingga melanggar aturan indeks tidak berurutan.</p>
  </details>

  <details>
  <summary><h3>B. Latihan ketaksamaan barisan Fibonacci dan Lucas</h3></summary>
  <p><strong>Catatan:</strong> Melatih manipulasi aljabar dua suku pendahulu untuk membuktikan batas ketat barisan orde dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan ketaksamaan gabungan seperti F_n ≤ (7/4)^{n-1} dan L_n &lt; 2^n serta menguji ketepatan batas konstanta.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan basis ganda (n=1, n=2) atau basis mulai n=0.</li>
    <li>Verifikasi ketaksamaan kuadrat r² ≥ r + 1 pada basis pertumbuhan r.</li>
    <li>Penyelesaian latihan ketaksamaan silang antara F_n dan L_n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta basis r &gt; 1 mencukupi langkah induksi Fibonacci apabila r² ≥ r + 1, yaitu r ≥ φ = (1+√5)/2 ≈ 1,618.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek syarat r² ≥ r + 1 terlebih dahulu (misal untuk r = 7/4: 49/16 = 3,0625 ≥ 11/4 = 44/16). 2. Uji dua basis awal (n=1: F_1=1 ≤ 1; n=2: F_2=1 ≤ 7/4). 3. F_{k+1} = F_k + F_{k-1} ≤ r^{k-1} + r^{k-2} = r^{k-2}(r+1) ≤ r^{k-2}·r² = r^k.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan L_n ≤ (7/4)^n (L_0=2, L_1=1): pada n=0, 2 ≤ 1 gagal! Maka geser ke r = 2: L_0=2 ≤ 2^0=1 tetap gagal; uji L_n &lt; 2^n mulai n=1 (L_1=1 &lt; 2, L_2=3 &lt; 4). Latihan: Buktikan dengan induksi kuat bahwa F_{n+1} ≤ (5/3)^n untuk semua n ≥ 0. Kunci: (5/3)² = 25/9 = 2,777 ≥ 8/3 = 24/9; basis n=0: F_1=1 ≤ 1; n=1: F_2=1 ≤ 5/3; langkah induktif identik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penentuan konstanta terbaik memakai teori spektral matriks.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam ketaksamaan Bab 5 dengan pemilihan konstanta fleksibel. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba membuktikan F_n ≤ (3/2)^{n-1} padahal (3/2)² = 2,25 &lt; 1 + 1,5 = 2,5 sehingga langkah induksi gagal.</p>
  </details>

  <details>
  <summary><h3>C. Latihan pemecahan poligon cembung menjadi segitiga (triangulasi)</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan aplikasi klasik induksi kuat pada geometri kombinatorik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat bahwa setiap poligon cembung ber-sisi n (n ≥ 3) dapat dipecah menjadi tepat n − 2 segitiga dengan n − 3 diagonal tak berpotongan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis n = 3 (segitiga tunggal: 1 segitiga, 0 diagonal).</li>
    <li>Pemilihan satu diagonal yang membelah n-gon menjadi dua sub-poligon k_1-gon dan k_2-gon.</li>
    <li>Hubungan jumlah sisi k_1 + k_2 = n + 2 (karena diagonal dihitung di kedua sisi).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Triangulasi poligon cembung n-sisi adalah himpunan diagonal internal yang saling tak berpotongan di interior dan membagi poligon seluruhnya menjadi segitiga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=3: 3−2 = 1 segitiga, 3−3 = 0 diagonal. 2. HIK: berlaku untuk semua 3 ≤ j ≤ k. 3. Untuk (k+1)-gon: gambar satu diagonal yang membelahnya menjadi poligon berukuran a dan b dengan 3 ≤ a, b ≤ k dan a+b = k+3. 4. Total segitiga = (a−2)+(b−2) = a+b−4 = (k+1)−2; total diagonal = 1+(a−3)+(b−3) = a+b−5 = (k+1)−3.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada heksagon (n=6), satu diagonal dari titik 1 ke titik 4 membelahnya menjadi dua segiempat (a=4, b=4; 4+4=8=6+2). Tiap segiempat memberi 2 segitiga dan 1 diagonal; total = 4 segitiga dan 3 diagonal. Latihan: Gunakan hasil triangulasi untuk membuktikan jumlah sudut dalam poligon cembung n-sisi adalah (n−2)·180°. Kunci: Karena tiap segitiga berjumlah sudut 180° dan tak saling tumpang tindih, totalnya (n−2)·180°.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dibuktikan untuk poligon cembung (setiap diagonal seluruhnya di interior); pembuktian poligon sederhana tak cembung (Two Ears Theorem) di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pola pemecahan dua bagian dari cokelat (6.C) ke geometri. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis jumlah sisi sub-poligon sebagai a + b = n (lupa menambahkan 2 karena sisi diagonal dipakai bersama).</p>
  </details>

  <details>
  <summary><h3>D. Latihan kombinasi permainan dan batas operasi pemotongan kertas</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan analisis posisi menang-kalah dengan penghitungan invarian jumlah langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat bahwa jumlah seluruh hasil kali x_i · y_i pada setiap pemisahan tumpukan n batu menjadi n tumpukan satuan selalu sama dengan n(n−1)/2.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan tumpukan k menjadi dua tumpukan a dan b (a+b=k) mencatat skor a·b.</li>
    <li>Penggunaan identitas aljabar (a+b)(a+b−1)/2 = a·b + a(a−1)/2 + b(b−1)/2.</li>
    <li>Perbandingan langsung dengan jumlah rusuk graf lengkap K_n.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah jumlah produk pemisahan (splitting-product invariant): pada setiap langkah satu tumpukan berukuran x+y dipecah menjadi x dan y sambil menjumlahkan skor x·y.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis n=1: 0 langkah, skor = 0 = 1(0)/2. 2. HIK: untuk 1 ≤ j ≤ k, skor total selalu j(j−1)/2. 3. Untuk n = k+1: pecah menjadi a, b ∈ [1, k] dengan a+b=k+1. Total skor = ab + a(a−1)/2 + b(b−1)/2 = [2ab + a² − a + b² − b]/2 = [(a+b)² − (a+b)]/2 = (k+1)k/2.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memecah tumpukan 5 menjadi (2,3) skor 6; lalu 2→(1,1) skor 1; 3→(1,2) skor 2; 2→(1,1) skor 1. Total = 6+1+2+1 = 10 = 5·4/2. Latihan: Jika tumpukan awal berukuran 8 batu, berapa total skor hasil kali terlepas dari urutan pemecahannya? Kunci: 8·7/2 = 28.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan hanya mengizinkan satu pemecahan menjadi dua tumpukan tak kosong per langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung invarian pematahan cokelat (6.C) ke bentuk kuadratik. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menyangka bahwa memecah tumpukan selalu di tengah-tengah akan memaksimalkan total skor.</p>
  </details>

  <details>
  <summary><h3>E. Rubrik pemeriksaan mandiri kelengkapan basis, rentang hipotesis, dan penutup</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat evaluasi diri terstruktur bagi mahasiswa setelah mengerjakan workshop induksi kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai satu bukti induksi kuat buatan sendiri menggunakan lima kriteria biner (Lolos/Perlu Revisi) beserta skor diagnostik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria 1: Predikat P(n) dan batas bawah n0 dideklarasikan jelas.</li>
    <li>Kriteria 2: Jumlah dan isi kasus basis mencukupi langkah mundur terjauh.</li>
    <li>Kriteria 3–5: Rentang HIK n0 ≤ j ≤ k, justifikasi tiap pemanggilan HIK, dan simpulan universal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rubrik penilaian mandiri merupakan matriks indikator terukur untuk memverifikasi validitas argumen matematis tanpa bergantung pada perasaan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Beri skor 1 untuk tiap kriteria yang terpenuhi penuh dan 0 bila ada celah. 2. Bukti dianggap sah hanya jika memperoleh skor 5/5 (tidak ada kompensasi antar-kriteria).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah bukti triangulasi yang memperoleh 4/5 karena lupa mengecek syarat 3 ≤ a, b ≤ k wajib diperbaiki sebelum dinyatakan selesai. Latihan: Tinjau ulang bukti Teorema Zeckendorf Anda di Subbab 14.A dan verifikasi apakah syarat r ≥ 1 sudah dipisahkan dari r = 0. Kunci: Jika r = 0 (yaitu m tepat bilangan Fibonacci), HIK tak boleh dipanggil pada r karena 0 &lt; n0 = 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Rubrik menilai ketepatan logis dan kelengkapan struktur; tidak menggantikan verifikasi keaslian ide atau keanggunan penulisan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Workshop Bab 14 dan sejajar dengan evaluasi workshop Bab 15. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap skor 4/5 sudah cukup 'hampir benar', padahal satu celah logika di basis atau rentang HIK membatalkan seluruh bukti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Workshop Definisi Rekursif dan Induksi Struktural</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengasah keterampilan merancang definisi rekursif dari nol serta membuktikan properti pentingnya pada bilangan Peano, string palindrom, dan pohon biner.</p>

  <details>
  <summary><h3>A. Penyusunan definisi rekursif untuk fungsi penjumlahan dan perkalian Peano</h3></summary>
  <p><strong>Catatan:</strong> Membangun ulang aritmetika dasar dari fungsi suksesor S(n) = n + 1 secara formal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan penjumlahan dan perkalian pada ℕ secara rekursif lalu membuktikan sifat asosiatif/komutatif sederhana dengan induksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan Peano: a + 0 = a dan a + S(b) = S(a + b).</li>
    <li>Perkalian Peano: a · 0 = 0 dan a · S(b) = (a · b) + a.</li>
    <li>Pembuktian 0 + b = b dengan induksi atas b.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi suksesor S : ℕ → ℕ memetakan n ↦ n+1; dalam aksioma Peano, seluruh operasi aritmetika dibangun berjenjang dari S dan konstanta 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan a sembarang. 2. Definisikan basis b = 0. 3. Definisikan langkah b = S(k) memakai hasil di k. 4. Untuk membuktikan 0+b=b: basis 0+0=0; langkah 0+S(k) = S(0+k) = S(k).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi 2 + 2 = 2 + S(1) = S(2 + 1) = S(2 + S(0)) = S(S(2 + 0)) = S(S(2)) = 4. Latihan: Evaluasi 3 · 2 memakai definisi perkalian Peano langkah demi langkah. Kunci: 3·S(1) = (3·1)+3 = ((3·0)+3)+3 = (0+3)+3 = 6.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas konstruksi bilangan bulat negatif ℤ atau bilangan rasional ℚ dari ℕ.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti formalisme fungsi bertingkat Bab 7 dan Bab 10 ke akar aksioma aritmetika. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sifat komutatif a + b = b + a saat baru membuktikan identitas dasar 0 + b = b.</p>
  </details>

  <details>
  <summary><h3>B. Konstruksi himpunan string palindrom dan bukti sifat simetrinya</h3></summary>
  <p><strong>Catatan:</strong> Merancang himpunan string yang sama bila dibaca dari kiri maupun kanan menggunakan tiga jenis basis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun definisi rekursif lengkap bagi himpunan palindrom PAL atas alfabet Σ dan membuktikan setiap anggota PAL memenuhi w = rev(w).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis: string kosong λ dan seluruh string satu karakter a ∈ Σ.</li>
    <li>Aturan rekursif: jika w ∈ PAL dan a ∈ Σ, maka awa ∈ PAL.</li>
    <li>Klausul ekstremal untuk membuang string asimetris.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Palindrom atas alfabet Σ adalah string yang identik dengan kebalikannya. Fungsi rev didefinisikan oleh rev(λ)=λ dan rev(wa) = a·rev(w).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis: λ ∈ PAL (rev(λ)=λ) dan ∀a∈Σ, a ∈ PAL (rev(a)=a). 2. Langkah: asumsikan rev(w) = w. Maka rev(awa) = a·rev(aw) = a·rev(w)·a = awa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Σ = {0, 1}, string '10101' terbentuk dari 1 → 010 → 10101. Latihan: Mengapa himpunan basis tidak cukup hanya berisi λ saja bila kita ingin membangun '101'? Kunci: Karena aturan w ↦ awa selalu menambah 2 karakter sehingga hanya bisa menghasilkan palindrom berpanjang genap.</p>
  <h4>Batas Cakupan</h4>
  <p>Arah kebalikan (semua string w dengan w = rev(w) berada di PAL) dibuktikan memakai induksi kuat atas panjang |w|.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prasyarat untuk sifat fungsi rev pada Subbab 15.D. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan aturan w ↦ awb untuk dua karakter a, b ∈ Σ tanpa mewajibkan a = b.</p>
  </details>

  <details>
  <summary><h3>C. Definisi rekursif kedalaman dan jumlah simpul pohon biner</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tinggi pohon h(T) dengan batas maksimum jumlah simpul n(T).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendefinisikan fungsi tinggi h(T) dan cacah simpul n(T) secara rekursif lalu membuktikan ketaksamaan n(T) ≤ 2^{h(T)+1} − 1 melalui induksi struktural.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis pohon tunggal •: h(•) = 0 dan n(•) = 1.</li>
    <li>Langkah T = (T_1 • T_2): h(T) = 1 + max(h(T_1), h(T_2)) dan n(T) = 1 + n(T_1) + n(T_2).</li>
    <li>Pembuktian batas atas eksponensial menggunakan monotonisitas 2^x.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi (kedalaman) h(T) adalah panjang lintasan terpanjang (dalam jumlah rusuk) dari akar ke daun. Untuk satu simpul tunggal, h(•) = 0.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis: n(•) = 1 ≤ 2^{0+1} − 1 = 1. 2. HIK struktural: n(T_i) ≤ 2^{h(T_i)+1} − 1 untuk i = 1, 2. 3. Misalkan h = max(h(T_1), h(T_2)); maka h(T) = h+1 dan n(T) = 1 + n(T_1) + n(T_2) ≤ 1 + (2^{h+1}−1) + (2^{h+1}−1) = 2^{h+2} − 1 = 2^{h(T)+1} − 1.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pohon biner penuh seimbang ber-tinggi h = 3 dapat memuat paling banyak 2^4 − 1 = 15 simpul (1 + 2 + 4 + 8 = 15). Latihan: Tentukan batas bawah jumlah daun dan simpul jika tinggi pohon biner penuh adalah h = 4 (pohon condong). Kunci: Pohon condong minimal memiliki 1 akar + 4 pasang cabang = 9 simpul total (5 daun, 4 simpul dalam).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan konvensi tinggi tidak tertukar dengan konvensi buku lain yang memberi nilai h(•) = 1 (yang mengubah rumus menjadi 2^{h} − 1).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung identitas daun-simpul dalam (11.D) ke batas ukuran pohon. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur definisi tinggi berbasis rusuk h(•)=0 dengan rumus batas simpul 2^h − 1 yang dirancang untuk tinggi berbasis simpul.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi dan pembuktian sifat urutan terbalik string (rev)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan identitas anti-homomorfisme rev(uv) = rev(v)·rev(u) dan involusi rev(rev(w)) = w.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kedua sifat aljabar dasar pembalikan string secara ketat memakai induksi struktural atas pembentukan string Σ*.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rekursif Σ* dengan append kanan: λ ∈ Σ*, dan jika w ∈ Σ*, a ∈ Σ maka wa ∈ Σ*.</li>
    <li>Bukti rev(uv) = rev(v)·rev(u) dengan induksi atas struktur v (bukan u).</li>
    <li>Bukti rev(rev(w)) = w memanfaatkan identitas pertama.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi pembalik rev : Σ* → Σ* didefinisikan oleh rev(λ) = λ dan rev(wa) = a · rev(w) untuk w ∈ Σ*, a ∈ Σ.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sifat 1 (induksi pada v): Basis v=λ: rev(uλ)=rev(u)=λ·rev(u)=rev(λ)rev(u). Langkah v=wa: rev(u(wa)) = rev((uw)a) = a·rev(uw) = a·rev(w)·rev(u) = rev(wa)·rev(u). 2. Sifat 2: Basis λ benar. Langkah rev(rev(wa)) = rev(a·rev(w)) = rev(rev(w))·rev(a) = wa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk u = 'ab' dan v = 'cd', rev('abcd') = 'dcba' = 'dc'·'ba' = rev('cd')·rev('ab'). Latihan: Tunjukkan bahwa |rev(w)| = |w| untuk semua w ∈ Σ* dengan induksi struktural. Kunci: Basis |rev(λ)|=|λ|=0; langkah |rev(wa)| = |a·rev(w)| = 1 + |rev(w)| = 1 + |w| = |wa|.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi pembalikan string in-place pada bahasa pemrograman tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi konstruksi palindrom (15.B) dengan pembuktian formal fungsi rev. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menuliskan identitas rev(uv) = rev(u)·rev(v) tanpa membalik urutan dua faktor stringnya.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi klausa ekstremal untuk mencegah elemen penyusup</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah suatu definisi himpunan rekursif yang dibuat oleh pembaca bebas dari elemen asing tak diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji ketepatan batas himpunan rekursif S terhadap himpunan target T dengan membuktikan dua arah inklusi S ⊆ T dan T ⊆ S.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arah S ⊆ T menggunakan induksi struktural (setiap basis dan operator menjaga sifat anggota T).</li>
    <li>Arah T ⊆ S menggunakan induksi kuat atau konstruksi eksplisit dari anggota T.</li>
    <li>Peran klausul ekstremal sebagai pembenar eksklusif arah S ⊆ T.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua himpunan S dan T sama (S = T) jika dan hanya jika berlaku dua inklusi S ⊆ T (tidak ada elemen berlebih) dan T ⊆ S (tidak ada elemen kurang).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tunjukkan S_0 ⊆ T. 2. Tunjukkan setiap operator f_i membawa anggota T kembali ke T (bukti S ⊆ T). 3. Untuk sembarang t ∈ T, susun langkah konstruksi atau induksi kuat yang memasukkannya ke S (bukti T ⊆ S).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Misal T = {3k + 1 : k ∈ ℕ} dan S didefinisikan dari benih {1} dengan operator x ↦ x + 3. S ⊆ T karena 1 = 3(0)+1 dan (3k+1)+3 = 3(k+1)+1. T ⊆ S dibuktikan lewat induksi atas k. Latihan: Jika operator ditambah x ↦ 2x − 1, apakah S ⊆ T tetap berlaku? Kunci: Cek 2(3k+1)−1 = 6k+1 = 3(2k)+1 ∈ T! Ya, himpunan S tetap sama dengan T.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada kesamaan himpunan terhitung (countable); kardinalitas tak terhitung dibahas di rumpun Teori Himpunan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Workshop Bab 15 dengan menegaskan kembali makna klausul ekstremal Bab 7. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membuktikan T ⊆ S lalu langsung mengklaim S = T tanpa memeriksa kemungkinan elemen liar di dalam S.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan Strategis Induksi Biasa, Induksi Kuat, dan WOP</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara menyeluruh ketiga pilar pembuktian pada ℕ: kekuatan asumsi, keringkasan bukti, ekuivalensi penuh dalam siklus logis, serta pengenalan induksi mundur.</p>

  <details>
  <summary><h3>A. Perbandingan kekuatan asumsi dan ruang lingkup pemakaian ketiga metode</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks perbandingan praktis tanpa membuat klaim keliru tentang 'metode mana yang lebih benar'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan format premis, bentuk kontradiksi/deduksi, dan domain alami antara induksi lemah, induksi kuat, dan WOP.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induksi lemah: paling cocok untuk relasi rantai k ↦ k+1 (deret, keterbagian sederhana, ketaksamaan satu-langkah).</li>
    <li>Induksi kuat: paling alami untuk lompatan &gt; 1, faktorisasi, pohon, dan permainan.</li>
    <li>WOP: paling ringkas untuk bukti keberadaan elemen terkecil (algoritma pembagian, irasionalitas).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya ekspresif logis (logical strength) ketiga prinsip adalah identik; perbedaannya murni terletak pada kejelasan ergonomis saat menyusun argumen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek apakah langkah m hanya butuh m−1 → pilih induksi lemah. 2. Cek apakah langkah m butuh beberapa nilai &lt; m → pilih induksi kuat. 3. Cek apakah objek paling alami dibuktikan lewat 'penyangkalan minimum' → pilih WOP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuktikan eksistensi hasil bagi dan sisa pada Algoritma Pembagian (a = bq + r, 0 ≤ r &lt; b) sangat ringkas lewat WOP pada himpunan S = {a − bq ≥ 0 : q ∈ ℤ}. Latihan: Pilih metode paling tepat untuk membuktikan Σ_{i=1}^n i³ = [n(n+1)/2]². Kunci: Induksi lemah, sebab langkah k+1 hanya menambahkan (k+1)³ pada hasil k.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan induksi transfinit pada ordinal maupun induksi koinduktif.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis pengalaman dari Bab 1–6 dan Bab 14 menjadi kerangka keputusan. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis bahwa induksi kuat dapat membuktikan teorema yang mustahil dibuktikan oleh induksi biasa.</p>
  </details>

  <details>
  <summary><h3>B. Bukti ganda: ketaksamaan atau jumlah deret dengan induksi biasa vs kuat</h3></summary>
  <p><strong>Catatan:</strong> Memperagakan satu teorema sama yang dibuktikan dengan dua cara untuk membandingkan kelancaran alurnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi satu bukti induksi kuat menjadi bukti induksi biasa dengan memperkuat predikat Q(n) ≡ ∀j ∈ [n0, n], P(j).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Teknik penguatan predikat (strengthening the induction hypothesis).</li>
    <li>Bukti ganda untuk deret jumlah kuadrat dan ketaksamaan 2^n &gt; n² (n ≥ 5).</li>
    <li>Biaya notasi tambahan ketika memaksa masalah faktorisasi ke dalam induksi biasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konversi SPI ke WPI membungkus konjungsi seluruh pendahulu ke dalam satu predikat baru Q(n) = (P(n0) ∧ P(n0+1) ∧ … ∧ P(n)).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis Q(k): P(n0) ∧ … ∧ P(k). 2. Buktikan Q(k) → Q(k+1): karena Q(k) sudah memberi seluruh P(n0)..P(k), cukup buktikan P(k+1) lalu gabungkan kembali menjadi Q(k+1).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk membuktikan eksistensi faktorisasi prima dengan induksi biasa, definisikan Q(n): 'setiap bilangan bulat di [2, n] adalah prima atau produk prima'. Maka Q(k) langsung menyediakan faktorisasi bagi semua faktor sejati a, b ∈ [2, k] dari k+1. Latihan: Tunjukkan cara mengubah bukti Fibonacci dua-basis (F_n &lt; 2^n) menjadi bukti induksi biasa tunggal. Kunci: Definisikan Q(n): 'F_n &lt; 2^n dan F_{n+1} &lt; 2^{n+1}'.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memberi satu konversi kanonik Q(n); teknik penguatan predikat umum pada teorema geometri berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan kunci bukti arah WPI ⇒ SPI yang dirangkai penuh pada Subbab 16.C. Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penguatan predikat Q(n) selalu membuat bukti lebih pendek; untuk masalah seperti F_n, induksi kuat tetap jauh lebih bersih.</p>
  </details>

  <details>
  <summary><h3>C. Bukti ekuivalensi penuh ketiga prinsip dalam siklus implikasi logis</h3></summary>
  <p><strong>Catatan:</strong> Menuntaskan bukti segitiga emas fondasi bilangan asli: WPI ⇒ SPI ⇒ WOP ⇒ WPI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun rantai bukti lengkap tiga implikasi melingkar untuk menegakkan ekuivalensi logis ketiga prinsip sekaligus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Panah 1 (WPI ⇒ SPI): menggunakan predikat bungkus Q(n) = ∀j ≤ n, P(j).</li>
    <li>Panah 2 (SPI ⇒ WOP): mengasumsikan S ⊆ ℕ tanpa minimum, lalu membuktikan ∀n, n ∉ S.</li>
    <li>Panah 3 (WOP ⇒ WPI): mengambil elemen terkecil m dari himpunan penyangkal S = {n : ¬P(n)}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus implikasi (cycle of implications) A ⇒ B ⇒ C ⇒ A membuktikan keenam arah A ⇔ B, B ⇔ C, dan A ⇔ C hanya dengan tiga bukti terpisah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. WPI ⇒ SPI: sudah disiapkan di 16.B. 2. SPI ⇒ WOP: sudah dibuktikan di 2.D. 3. WOP ⇒ WPI: misalkan P(0) benar dan ∀k (P(k)→P(k+1)). Andaikan S={n:¬P(n)}≠∅ dan m=min(S). Karena P(0) benar, m ≥ 1 sehingga m−1 ∈ ℕ dan m−1 ∉ S (P(m−1) benar), maka P(m) benar, kontradiksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kita hanya menerima satu dari tiga prinsip sebagai aksioma pada ℕ, dua lainnya otomatis menjadi teorema yang terbukti. Latihan: Mengapa tiga implikasi searah saja sudah membuktikan SPI ⇒ WPI tanpa perlu bukti keempat? Kunci: Karena SPI ⇒ WOP dan WOP ⇒ WPI secara transitif langsung menghasilkan SPI ⇒ WPI.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian berada di atas sistem bilangan asli ℕ dengan urutan biasa; ekuivalensi ini terpisah dari Aksioma Pilihan pada himpunan umum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 2.D dan 16.B ke dalam satu teorema besar. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan WOP di dalam bukti WPI ⇒ SPI sehingga memutus kemandirian siklus implikasi.</p>
  </details>

  <details>
  <summary><h3>D. Kriteria pemilihan metode terpendek dan paling transparan bagi pembaca</h3></summary>
  <p><strong>Catatan:</strong> Merangkum heuristik pemilihan metode agar pembaca menulis bukti seefisien mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode pembuktian terbaik untuk lima masalah berbeda dan membenarkan pilihan berdasarkan struktur lompatan indeks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Heuristik 1: ketergantungan indeks tunggal k−1 → Induksi Biasa.</li>
    <li>Heuristik 2: ketergantungan rantai r langkah atau pembagi → Induksi Kuat.</li>
    <li>Heuristik 3: pernyataan negatif ('tidak ada x sehingga…') atau penurunan tak terbatas → WOP (Infinite Descent).</li>
    <li>Heuristik 4: objek terdefinisi oleh operator pohon/string → Induksi Struktural.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keterbacaan bukti diukur dari minimnya notasi bantu, kejelasan setiap lompatan batas, dan tidak adanya duplikasi kasus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi struktur objek (integer vs string/pohon). 2. Petakan ketergantungan langkah. 3. Pilih metode yang paling langsung mencerminkan definisi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembuktian irasionalitas √2 memakai Fermat's infinite descent (WOP pada penyebut positif b terkecil) menghindari langkah induksi eksplisit yang kaku. Latihan: Tentukan metode paling alami untuk membuktikan 'jumlah sudut dalam pohon ekspresi' vs 'setiap graf pohon ber-n simpul punya n−1 rusuk'. Kunci: Pohon ekspresi → Induksi Struktural; pohon n-simpul (lepas satu daun) → Induksi Biasa (atau kuat bila hapus satu rusuk membelah menjadi dua subpohon).</p>
  <h4>Batas Cakupan</h4>
  <p>Heuristik bersifat panduan penulisan; bukti yang sah dengan metode lain tetap diterima secara matematis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung perbandingan Bab 16 dengan pemilihan teknik di Bab 17–18. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih metode tersulit hanya karena merasa induksi kuat selalu 'lebih hebat' daripada induksi biasa.</p>
  </details>

  <details>
  <summary><h3>E. Kapan induksi mundur (Cauchy) lebih efektif daripada induksi maju</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan varian induksi maju-mundur Cauchy (Forward-Backward Induction) sebagai pelengkap strategi induksi kuat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami mekanisme induksi maju-mundur (buktikan pada pangkat dua 2^k, lalu turun dari n ke n−1) lewat sketsa bukti ketaksamaan AM-GM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap maju: buktikan P(2), lalu P(n) ⇒ P(2n) untuk mencakup seluruh n = 2^k.</li>
    <li>Tahap mundur: buktikan P(n) ⇒ P(n−1) untuk mengisi semua celah di antara dua pangkat dua.</li>
    <li>Alasan kombinasi kedua tahap mencakup seluruh n ∈ ℤ_{≥ 2}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induksi Cauchy (maju-mundur) membuktikan ∀n ≥ 1 P(n) dengan tiga syarat: (1) P(2) benar, (2) ∀k ≥ 1, P(2^k) ⇒ P(2^{k+1}), dan (3) ∀n ≥ 2, P(n) ⇒ P(n−1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sembarang target m ≥ 1. 2. Pilih pangkat dua 2^t ≥ m. 3. Buktikan P(2^t) dengan langkah maju, lalu turunkan m langkah satu per satu memakai langkah mundur hingga mencapai P(m).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada ketaksamaan AM-GM (x_1+…+x_n)/n ≥ (x_1…x_n)^{1/n}, langkah mundur mengisi x_n = rata-rata (x_1+…+x_{n-1})/(n−1) ke dalam ketaksamaan n variabel lalu menyederhanakannya menjadi n−1 variabel. Latihan: Jika P(2) benar, P(k) ⇒ P(3k), dan P(n) ⇒ P(n−1) untuk semua n ≥ 2, apakah P(n) terbukti untuk semua n ≥ 1? Kunci: Ya! Karena 2·3^t tumbuh tanpa batas melampaui setiap target m ≥ 1, lalu langkah mundur turun menjangkau m.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas struktur induksi Cauchy secara konseptual dan sketsa AM-GM; ketaksamaan kalkulus multivariabel di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 sebagai wawasan varian lanjutan sebelum pemodelan Bab 17. Sumber: Steele, J. M. (2004), The Cauchy-Schwarz Master Class, Cambridge University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa langkah mundur membutuhkan barisan tujuan maju (2^t) yang tak terbatas ke atas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Pemodelan Masalah Rekursif dan Pengukuran Kompleksitas Awal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan masalah dunia nyata dan kombinatorika (pengubinan papan, pertumbuhan, batas langkah Euclid) menjadi relasi rekurensi yang dapat diuji dengan induksi kuat.</p>

  <details>
  <summary><h3>A. Pemodelan pertumbuhan koloni dan bunga majemuk ke dalam rekurensi</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani soal cerita kuantitatif ke persamaan rekurensi orde satu dan dua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan relasi rekurensi lengkap beserta syarat awalnya dari deskripsi verbal masalah populasi dan tabungan berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model kelinci Fibonacci klasik: dewasa menghasilkan pasang baru setiap bulan setelah usia 2 bulan.</li>
    <li>Model tabungan dengan bunga majemuk r dan setoran tetap d tiap akhir periode.</li>
    <li>Identifikasi perbedaan kondisi awal pada t = 0 (awal) vs t = 1 (akhir periode pertama).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Variabel keadaan (state variable) A_t menyatakan kuantitas pada titik waktu diskrit ke-t; persamaan transisi menghubungkan A_t dengan A_{t-1}, A_{t-2}, ….</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan arti tepat A_t dan satuan waktu t. 2. Tulis semua aliran masuk/keluar antara waktu t−1 dan t menjadi persamaan. 3. Periksa konsistensi nilai awal t=0 terhadap bunyi soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabungan awal Rp10.000.000 berbunga 5%/tahun dengan setoran tambahan Rp2.000.000 tiap akhir tahun dimodelkan oleh A_0 = 10.000.000 dan A_t = 1,05·A_{t-1} + 2.000.000. Di tahun ke-2: A_1 = 12.500.000, A_2 = 15.125.000. Latihan: Suatu koloni bakteri membelah dua tiap jam, tetapi 100 bakteri mati di akhir tiap jam sebelum pembelahan berikutnya. Tulis rekurensi untuk P_0 = 500 dan hitung P_2. Kunci: P_t = 2P_{t-1} − 100; P_1 = 900; P_2 = 1.700.</p>
  <h4>Batas Cakupan</h4>
  <p>Model diskrit murni mengasumsikan laju konstan; pemodelan kontinu diferensial dibahas di cabang Persamaan Diferensial.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan bentuk rekurensi affine (8.B) ke konteks pemodelan nyata. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §8.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar antara urutan 'setor lalu bunga' dan 'bunga lalu setor' yang mengubah suku konstanta menjadi 1,05·d.</p>
  </details>

  <details>
  <summary><h3>B. Masalah pengubinan papan 2 × n dengan domino 2 × 1</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan dekomposisi kasus ujung kanan untuk membangun rekurensi Fibonacci secara visual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa banyaknya cara mengubin papan 2 × n dengan domino 2 × 1 memenuhi T_n = T_{n-1} + T_{n-2} (yaitu T_n = F_{n+1}).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Basis: papan 2 × 1 (1 cara vertikal), papan 2 × 2 (2 cara: dua vertikal atau dua horizontal).</li>
    <li>Analisis saling lepas di kolom paling kanan: 1 domino vertikal (sisa 2×(n−1)) atau 2 domino horizontal (sisa 2×(n−2)).</li>
    <li>Varian dengan ubin 1×1, 2×1, atau ubin L kecil.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengubinan (tiling) adalah penutupan sempurna papan tanpa celah kosong dan tanpa domino yang tumpang tindih atau keluar batas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. T_1 = 1, T_2 = 2. 2. Bagi himpunan seluruh pengubinan 2×n menjadi dua himpunan saling lepas berdasarkan orientasi domino di sudut kanan atas. 3. Simpulkan T_n = T_{n-1} + T_{n-2}.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk papan 2 × 5, T_5 = T_4 + T_3 = 5 + 3 = 8 cara (sama dengan F_6 = 8). Latihan: Jika selain domino 2×1 tersedia pula ubin persegi 2×2, tulis rekurensi U_n baru dan hitung U_4. Kunci: Di kolom kanan ada 3 opsi (1 vertikal, 2 horizontal, atau 1 persegi 2×2) ⇒ U_n = U_{n-1} + 2U_{n-2}; U_1=1, U_2=3, U_3=5, U_4=11.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada pengubinan satu baris ganda 2 × n; papan m × n umum melibatkan formula Kasteleyn di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan interpretasi kombinatorik langsung bagi barisan Fibonacci Bab 5. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung dua domino horizontal sebagai dua kasus berbeda sehingga salah mendapat T_n = T_{n-1} + 2T_{n-2}.</p>
  </details>

  <details>
  <summary><h3>C. Pengubinan papan 3 × n dan analisis keterkaitan dua barisan rekursif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan sistem rekurensi saling terikat (coupled recurrences) untuk masalah yang tak dapat dipecah langsung oleh satu barisan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan sistem dua persamaan rekursif (A_n untuk papan 3×n penuh dan B_n untuk papan 3×n kurang satu petak sudut) serta menghitung nilai hingga n = 6.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan A_n = 0 untuk setiap n ganjil (karena luas 3n ganjil sementara luas domino 2).</li>
    <li>Definisi B_n: papan 3×n dengan satu petak sudut dihilangkan.</li>
    <li>Penurunan sistem: A_n = A_{n-2} + 2B_{n-1} dan B_n = A_{n-1} + B_{n-2}.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekurensi saling terikat menghubungkan dua barisan atau lebih secara silang sehingga satu langkah membutuhkan informasi dari barisan pendamping.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan A_0 = 1, A_1 = 0, B_0 = 0, B_1 = 1. 2. Gunakan relasi A_n = A_{n-2} + 2B_{n-1} (n≥2) dan B_n = A_{n-1} + B_{n-2} (n≥2). 3. Eliminasi B untuk memperoleh relasi tunggal A_n = 4A_{n-2} − A_{n-4} (n≥4).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A_0=1, A_2=3, A_4 = 4(3)−1 = 11, A_6 = 4(11)−3 = 41 cara mengubin papan 3×6. Latihan: Verifikasi nilai A_4 = 11 secara langsung dari sistem dua barisan menggunakan B_1=1 dan B_3. Kunci: A_2 = A_0+2B_1 = 1+2 = 3; B_3 = A_2+B_1 = 3+1 = 4; A_4 = A_2+2B_3 = 3+8 = 11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagonalisasi matriks transfer untuk papan berukuran k × n dengan k ≥ 4.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas dekomposisi satu-variabel (17.B) ke sistem dua-variabel. Sumber: Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994), Concrete Mathematics, ed. 2, Addison-Wesley, §7.1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis A_n = 3A_{n-2} dengan mengasumsikan potongan papan selalu terbelah rapi tiap 2 kolom (melewatkan potongan ber-ekor yang masuk lewat B_{n-1}).</p>
  </details>

  <details>
  <summary><h3>D. Teorema Lamé: batas atas jumlah langkah algoritma Euclid lewat Fibonacci</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan salah satu teorema batas kompleksitas tertua dalam matematika terapan menggunakan induksi kuat dan batas bawah Fibonacci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan bahwa jumlah pembagian dalam algoritma Euclid untuk dua bilangan positif a ≥ b dibatasi paling banyak 5 kali banyaknya digit desimal b.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus terburuk terjadi pada pasangan dua bilangan Fibonacci berurutan (F_{n+2}, F_{n+1}).</li>
    <li>Lema kunci (induksi): jika Euclid(a, b) butuh tepat n langkah pembagian (n ≥ 1), maka a ≥ F_{n+2} dan b ≥ F_{n+1}.</li>
    <li>Penggunaan batas bawah F_n ≥ φ^{n-2} dan log_10(φ) ≈ 0,20898 &gt; 1/5.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema Lamé (1844): untuk 1 ≤ b ≤ a, jika b mempunyai d digit desimal (yakni b &lt; 10^d), maka banyaknya pembagian modulo pada gcd(a, b) ≤ 5d.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Misal gcd(a, b) butuh n langkah (r_0=a, r_1=b, …, r_n≠0, r_{n+1}=0). 2. Induksi mundur: r_n ≥ 1 = F_2, r_{n-1} ≥ 2 = F_3, dan r_i = q_{i+1}r_{i+1}+r_{i+2} ≥ r_{i+1}+r_{i+2} ≥ F_{n-i+1}+F_{n-i} = F_{n-i+2}. 3. Di ujung: b = r_1 ≥ F_{n+1} ≥ φ^{n-1}. 4. Karena b &lt; 10^d, ambil log_10: (n−1)·log_10(φ) &lt; d ⇒ n−1 &lt; d / 0,20898 &lt; 5d ⇒ n ≤ 5d.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pasangan Fibonacci (89, 55), b = 55 punya d = 2 digit; batas atas Teorema Lamé adalah 5×2 = 10 langkah, dan eksekusi aktual butuh tepat 9 langkah pembagian modulo (9 ≤ 10): (89,55) → (55,34) → (34,21) → (21,13) → (13,8) → (8,5) → (5,3) → (3,2) → (2,1) → (1,0). Latihan: Tentukan batas atas langkah algoritma Euclid untuk pasangan (1000000, 999999) memakai Teorema Lamé. Kunci: b memiliki d = 6 digit; batas atas = 5 × 6 = 30 langkah (aktualnya tepat 2 langkah pembagian modulo: 1000000 mod 999999 = 1, lalu 999999 mod 1 = 0).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas batas kasus terburuk; analisis rata-rata konstanta Porter/Lochs berada di cabang Teori Bilangan Analitik.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan batas Fibonacci (5.B) dan fungsi Euclid (10.C &amp; 12.C) dalam satu puncak teorema. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §4.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis batas bawah b ≥ F_n sehingga meleset satu indeks dari bukti logaritmik.</p>
  </details>

  <details>
  <summary><h3>E. Validasi model rekursif terhadap nilai terhitung dan kasus batas</h3></summary>
  <p><strong>Catatan:</strong> Menutup bab pemodelan dengan protokol verifikasi numerik terhadap model hasil penerjemahan verbal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menguji kecocokan suatu model rekurensi terhadap tiga titik uji manual independen (kasus nol/satu, kasus tengah, dan kasus degenerasi).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencacahan manual eksplisit (brute force) untuk n kecil guna memverifikasi rumus.</li>
    <li>Uji konsistensi satuan dan dimensi di ruas kiri maupun kanan.</li>
    <li>Pengecekan batas ekstrem (contoh parameter d = 0 atau r = 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji kewajaran model (sanity check) adalah pemeriksaan apakah model rekursif mengembalikan nilai benar pada kasus khusus yang jawabannya diketahui tanpa rekursi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung manual dua atau tiga kasus terkecil dari deskripsi asli soal. 2. Bandingkan dengan keluaran relasi rekurensi. 3. Bila ada selisih, periksa kembali apakah terdapat kasus beririsan atau terlewat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada model pengubinan 2×n, bila dihitung manual n=3 menghasilkan 3 susunan (VVV, VHH, HHV), cocok dengan T_3 = T_2 + T_1 = 2 + 1 = 3. Latihan: Seorang mahasiswa memodelkan banyak cara naik tangga n anak tangga (langkah 1 atau 2) sebagai a_n = a_{n-1} + a_{n-2} dengan a_1=1, a_2=1. Uji dengan kasus manual n=2 dan perbaiki basisnya. Kunci: Untuk n=2 ada 2 cara (1+1 atau 2), sehingga basis yang benar a_2 = 2 (atau mulai dari a_0=1, a_1=1).</p>
  <h4>Batas Cakupan</h4>
  <p>Verifikasi titik kecil hanya mendeteksi kesalahan awal dan belum menggantikan pembuktian induksi formal untuk semua n.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung seluruh model Bab 17 sebelum masuk ke kajian kasus penutup Bab 18. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §6.3.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempercayai persamaan rekurensi tanpa mencocokkan minimal dua nilai kecil terhadap enumerasi manual.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian Kasus Menyeluruh — Masalah Tukar Uang Koin dan Frobenius</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh teknik buku dalam satu kajian klasik: representasi nominal uang dengan koin terbatas, contoh tandingan, Teorema Chicken McNugget, serta perbandingan metode induksi kuat lawan WOP.</p>

  <details>
  <summary><h3>A. Perumusan masalah denominasi koin 3 sen dan 5 sen (batas bawah n ≥ 8)</h3></summary>
  <p><strong>Catatan:</strong> Mencari nilai nominal yang mustahil dan mungkin dibentuk sebelum menulis satu baris bukti pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan seluruh nominal n ∈ [1, 15] ke status terwakili atau tak terwakili oleh kombinasi 3x + 5y (x, y ∈ ℕ) guna menemukan batas ambang n0 = 8.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar nominal gagal: 1, 2, 4, 7.</li>
    <li>Munculnya tiga nilai sukses berturut-turut: 8 = 3+5, 9 = 3+3+3, 10 = 5+5.</li>
    <li>Alasan tiga nilai berurutan cukup untuk mengunci seluruh bilangan bulat selanjutnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Masalah koin Frobenius untuk denominasi positif (a, b) menanyakan himpunan nominal {ax + by : x, y ∈ ℕ} serta bilangan terbesar yang TIDAK dapat dibentuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tabel nilai n dari 1 sampai 15. 2. Cari x, y ∈ ℕ sehingga 3x + 5y = n. 3. Hentikan pencarian segera setelah menemukan 3 nominal sukses berturut-turut (karena langkah +3 dapat melompat dari ketiga blok tersebut).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel [1:✗, 2:✗, 3:✓, 4:✗, 5:✓, 6:✓, 7:✗, 8:✓, 9:✓, 10:✓]. Begitu 8, 9, 10 terpenuhi, 11=8+3, 12=9+3, 13=10+3 otomatis terbentuk. Latihan: Tunjukkan secara langsung bahwa n = 7 tidak dapat dibentuk dari koin 3 sen dan 5 sen. Kunci: Nilai y hanya mungkin 0 atau 1 (sebab 5·2=10&gt;7). Jika y=0, 3x=7 tak punya solusi bulat; jika y=1, 3x=2 tak punya solusi bulat.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya meninjau kombinasi tak negatif (tanpa kembalian atau pengurangan koin).</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung motivasi lebar basis (2.B) menuju bukti lengkap di Subbab 18.B. Sumber: Rosen, K. H. (2019), Discrete Mathematics and Its Applications, ed. 8, McGraw-Hill, §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan n0 = 5 hanya karena n=5 dan n=6 bisa dibentuk, melupakan bahwa n = 7 masih gagal.</p>
  </details>

  <details>
  <summary><h3>B. Pembuktian induksi kuat dengan basis tiga kasus berturut-turut (8, 9, 10)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua bentuk bukti lengkap bagi koin 3 dan 5: memakai langkah +3 serta memakai penukaran 5 ↔ 3+3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menulis bukti induksi kuat utuh yang sah tanpa celah untuk ∀n ≥ 8, ∃x, y ∈ ℕ sehingga n = 3x + 5y.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti Cara 1 (tiga basis): basis 8, 9, 10; untuk m ≥ 11, m−3 ∈ [8, m−1] ditambah satu koin 3 sen.</li>
    <li>Bukti Cara 2 (induksi lemah satu basis): dari n = 8 (3+5), bila ada koin 5 tukar jadi dua koin 3 (+1); bila tidak ada koin 5, tukar tiga koin 3 menjadi dua koin 5 (+1).</li>
    <li>Perbandingan keringkasan dan verifikasi syarat rentang pada Cara 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Predikat P(n) menyatakan ∃x, y ∈ ℕ sehingga n = 3x + 5y. Rentang HIK pada Cara 1 adalah 8 ≤ j ≤ k dengan k ≥ 10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Basis: n=8 (3·1+5·1), n=9 (3·3+5·0), n=10 (3·0+5·2). 2. HIK: untuk semua 8 ≤ j ≤ k (k ≥ 10), P(j) benar. 3. Langkah k+1: karena k ≥ 10, maka 8 ≤ (k+1)−3 = k−2 ≤ k. Menurut HIK, ∃x, y ∈ ℕ dengan k−2 = 3x+5y. Tambahkan 3: k+1 = 3(x+1)+5y dengan x+1, y ∈ ℕ.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membentuk 26 sen dari alur induktif Cara 1: 26 → 23 → 20 → 17 → 14 → 11 → 8 (3+5), sehingga 26 = 3(1+6) + 5(1) = 21 + 5. Latihan: Tunjukkan bahwa untuk Cara 2, saat n = 3x + 5·0 ≥ 8, pasti tersedia minimal tiga koin 3 sen untuk ditukar dua koin 5 sen. Kunci: Jika 3x ≥ 8 dan x ∈ ℕ, maka x ≥ ⌈8/3⌉ = 3, sehingga 3x ≥ 9 dan dapat diganti 3(x−3) + 5·2 = 3x + 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian berlaku untuk pasangan tetap (3, 5); perumuman ke pasangan koprima (a, b) sembarang diselesaikan pada Subbab 18.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan secara formal masalah Subbab 18.A dan membandingkan induksi kuat vs biasa (16.B). Sumber: Velleman, D. J. (2019), How to Prove It: A Structured Approach, ed. 3, Cambridge University Press, §6.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji dua basis (8 dan 9) saat memakai langkah mundur m−3 sehingga kasus m=10 jatuh ke 7.</p>
  </details>

  <details>
  <summary><h3>C. Perluasan ke koin 4 sen dan 5 sen beserta pencarian contoh tandingan n = 11</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketajaman intuisi batas ambang ketika denominasi naik satu langkah menjadi (4, 5).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan contoh tandingan terbesar n = 11 bagi pasangan koin (4, 5) dan membuktikan seluruh n ≥ 12 terwakili dengan empat basis berturut-turut.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti langsung 4x + 5y = 11 tak punya solusi di ℕ.</li>
    <li>Empat basis berturut-turut: 12=3·4, 13=2·4+5, 14=4+2·5, 15=3·5.</li>
    <li>Kasus khusus ketika FPB(a, b) &gt; 1 (misal koin 4 dan 6): tidak ada ambang batas akhir karena semua bilangan ganjil gagal!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pasangan bilangan bulat positif (a, b) disebut relatif prima (koprima) apabila FPB(a, b) = 1. Bila FPB(a, b) = d &gt; 1, seluruh kelipatan tak-habis-dibagi d gagal terwakili.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji FPB(a, b) sebelum mencari ambang n0. 2. Untuk (4, 5), FPB = 1 sehingga ambang pasti ada. 3. Buktikan 11 mustahil lewat uji y ∈ {0, 1, 2}. 4. Jalankan induksi kuat dari basis [12, 15] dengan langkah +4.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada koin (4, 5), nilai 11 tak terwakili (y=0→4x=11, y=1→4x=6, y=2→4x=1). Mulai n=12 semuanya berhasil: 16=12+4, 17=13+4, dst. Latihan: Tentukan bilangan terbesar yang tidak dapat dibentuk oleh koin 6 sen dan 9 sen, bila ada. Kunci: Tidak ada bilangan terbesar karena FPB(6, 9) = 3 &gt; 1; seluruh bilangan tak habis dibagi 3 (seperti 3k+1 dan 3k+2 sebanyak tak berhingga) mustahil dibentuk.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji dua denominasi; kasus tiga denominasi (seperti 6, 9, 20 paket McNugget) dibahas sebagai catatan sejarah di 18.D.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung pasangan (3, 5) ke uji syarat koprima yang wajib bagi Teorema Frobenius. Sumber: Epp, S. S. (2020), Discrete Mathematics with Applications, ed. 5, Cengage Learning, §5.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mencari ambang n0 pada pasangan koin tak koprima seperti (4, 6) tanpa memeriksa FPB terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Teorema Chicken McNugget (Frobenius dua bilangan koprima): g(a,b) = ab - a - b</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan dan membuktikan teorema umum Sylvester (1884) untuk dua denominasi koprima sembarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan rumus bilangan Frobenius g(a, b) = ab − a − b untuk setiap pasangan koprima a, b ≥ 2 serta memverifikasi bahwa semua n &gt; ab − a − b dapat dibentuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pernyataan g(a, b) = ab − a − b (cocok dengan (3,5): 15−3−5=7 dan (4,5): 20−4−5=11).</li>
    <li>Bukti bagian 1: ab − a − b tak dapat dibentuk memakai kontradiksi ax + by = ab − a − b ⇒ a(x+1) + b(y+1) = ab.</li>
    <li>Bukti bagian 2: untuk n ≥ (a−1)(b−1), kelas residu modulo a menjamin ∃y ∈ {0,…,a−1} sehingga n − by ≥ 0 dan habis dibagi a.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Frobenius g(a, b) adalah bilangan bulat terbesar yang tidak dapat dinyatakan sebagai ax + by dengan x, y ∈ ℕ. Ambang suksesnya adalah c(a, b) = g(a, b) + 1 = (a−1)(b−1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bukti g gagal: Andaikan ax+by = ab−a−b dengan x,y≥0. Tulis a(x+1)+b(y+1)=ab. Maka a | b(y+1); karena FPB(a,b)=1, a | (y+1). Karena y+1 ≥ 1, wajib y+1 ≥ a ⇒ b(y+1) ≥ ab ⇒ a(x+1) ≤ 0, kontradiksi dengan x ≥ 0. 2. Bukti n &gt; g berhasil: Pilih y ∈ {0,…,a−1} sehingga by ≡ n (mod a) (unik karena FPB(a,b)=1). Maka n − by = ax dengan x bulat; cek ax = n − by ≥ (ab−a−b+1) − b(a−1) = 1 − a &gt; −a, sehingga x &gt; −1 ⇒ x ≥ 0.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk koin (5, 7) (koprima): g(5,7) = 35−5−7 = 23; semua nominal ≥ 24 pasti dapat dibentuk (24=2·5+2·7, 25=5·5, 26=5+3·7, 27=4·5+7, 28=4·7). Latihan: Hitung bilangan Frobenius untuk pasangan koprima (6, 11) dan tunjukkan representasi 6 nominal mulai ambang suksesnya. Kunci: g(6,11) = 66−6−11 = 49; ambang sukses = 50. 50=1·6+4·11, 51=3·6+3·11, 52=5·6+2·11, 53=7·6+1·11, 54=9·6, 55=5·11.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus tertutup Frobenius untuk tiga denominasi atau lebih (masalah NP-hard umum); kasus klasik paket Chicken McNugget (6, 9, 20) memberi g = 43 sebagai catatan sejarah.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesis kongruensi modulo, lema Euclid, dan induksi kuat dalam satu puncak teori buku ini. Sumber: Ramírez Alfonsín, J. L. (2005), The Diophantine Frobenius Problem, Oxford University Press, Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rumus g(a, b) = (a−1)(b−1) padahal (a−1)(b−1) = ab − a − b + 1 adalah bilangan terkecil yang BISA dibentuk, bukan yang terbesar gagal.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan metode loncatan koin terhadap pembuktian WOP dan keterbatasan praktis</h3></summary>
  <p><strong>Catatan:</strong> Menutup seluruh buku dengan membandingkan bukti induksi kuat vs WOP vs aritmetika modular pada masalah koin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kelebihan dan batas praktis tiga pendekatan pembuktian masalah koin (loncatan induksi kuat, penyangkalan minimum WOP, dan residu modulo).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induksi kuat + basis a kasus: paling konstruktif untuk menghasilkan kombinasi koin nyata.</li>
    <li>WOP: ambil nominal m ≥ (a−1)(b−1) terkecil yang gagal; menunjukkan m−a gagal memberi kontradiksi ringkas.</li>
    <li>Aritmetika modular: paling cepat menghasilkan rumus tertutup g(a, b) tanpa menghitung daftar basis panjang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi algoritmik vs keringkasan pembuktian: bukti eksistensi memberi jaminan ada, sedangkan prosedur loncatan induksi memberikan langkah nyata membangun solusi (x, y).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Untuk a kecil (≤ 5): pakai induksi kuat langsung dengan basis berturut-turut. 2. Untuk pembuktian umum (a, b) koprima: pakai kelas residu modulo a. 3. Perhatikan bahwa rumus Frobenius hanya menyatakan keberadaan, belum meminimalkan jumlah koin (greedy problem).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada denominasi (1, 3, 4), target 6 sen dipecahkan oleh algoritma tamak (greedy) sebagai 4+1+1 (3 koin), padahal solusi optimal adalah 3+3 (2 koin). Ini menegaskan batas praktis: bukti representasi tidak menjamin optimalitas jumlah koin! Latihan: Tulis sketsa 4 baris pembuktian ulang 'n ≥ 8 dapat dibentuk dari 3 dan 5' menggunakan WOP. Kunci: Misalkan S={n≥8 : n gagal} ≠ ∅ dan m=min(S). Cek manual m ∉ {8,9,10} sehingga m ≥ 11. Maka m−3 ≥ 8 dan m−3 ∉ S, sehingga m−3 = 3x+5y ⇒ m = 3(x+1)+5y ∉ S, kontradiksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Algoritma optimasi jumlah koin minimum (dynamic programming coin-change) dibahas pada cabang Ilmu Komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan 18 bab buku 'Induksi Kuat dan Definisi Rekursif' dengan menyatukan seluruh metode dari Bab 1 hingga Bab 18. Sumber: Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015), Mathematics for Computer Science, MIT OpenCourseWare, §2.2 &amp; §5.2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena suatu himpunan denominasi koprima pasti membentuk semua nominal besar, algoritma mengambil koin terbesar terlebih dahulu selalu memberi jumlah koin paling sedikit.</p>
  </details>

  <details>
  <summary><h3>F. Kajian tiga denominasi: masalah paket Chicken McNugget (6, 9, 20)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas intuisi koin dua denominasi ke masalah sejarah nyata tiga denominasi (6, 9, 20) dengan batas ambang n ≥ 44.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dengan induksi kuat dan enam basis berturut-turut bahwa setiap bilangan bulat n ≥ 44 dapat dinyatakan sebagai 6x + 9y + 20z (x, y, z ∈ ℕ), sementara n = 43 tidak dapat dibentuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan syarat FPB(6, 9, 20) = 1 tetap cukup walau FPB(6, 9) = 3.</li>
    <li>Enam basis berturut-turut: 44=4·6+20, 45=5·9, 46=6+2·20, 47=3·9+20, 48=8·6, 49=9+2·20.</li>
    <li>Bukti cepat bahwa 43 gagal: uji nilai z ∈ {0, 1, 2} terhadap kelipatan 3.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Frobenius tiga variabel g(6, 9, 20) = 43 adalah nominal terbesar yang tidak memiliki solusi bulat nonnegatif pada persamaan 6x + 9y + 20z = n.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bukti 43 gagal: 6x+9y selalu habis dibagi 3, sehingga 43 − 20z harus habis dibagi 3. Cek z=0→43 (sisa 1), z=1→23 (sisa 2), z=2→3 (sisa 0, tetapi 6x+9y=3 mustahil sebab min&gt;0 adalah 6). Untuk z≥3, 20z≥60&gt;43. 2. Basis: 44=4(6)+20, 45=5(9), 46=6+2(20), 47=3(9)+20, 48=8(6), 49=9+2(20). 3. Langkah induktif m≥50: gunakan m−6 ∈ [44, m−1] ditambah satu paket 6.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membentuk 61 potong: 61 = 49 + 2(6) = 2(6) + 9 + 2(20) = 12 + 9 + 40. Latihan: Buktikan apakah n = 42 dapat dibentuk dari paket (6, 9, 20) dan bandingkan dengan n = 43. Kunci: 42 = 7·6 = 4·6+2·9 dapat dibentuk; sedangkan 43 mustahil sehingga 43 adalah bilangan Frobeniusnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma umum komputasi g(a, b, c) untuk tiga bilangan sembarang karena tidak ada rumus polinomial sederhana yang berlaku universal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian kajian kasus koin Bab 18 dan menghubungkan kembali ke aritmetika modular Subbab 18.D. Sumber: Ramírez Alfonsín, J. L. (2005), The Diophantine Frobenius Problem, Oxford University Press, Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menulis kombinasi basis 44 dengan mengira 6 dan 9 sendiri bisa membentuk bilangan bukan kelipatan 3 tanpa memakai paket 20.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Berlekamp, E. R., Conway, J. H., &amp; Guy, R. K. (2001). <em>Winning Ways for Your Mathematical Plays</em>, Vol. 1. A K Peters.</li>
  <li>Brilliant Math &amp; Science Wiki. <em>The Well-ordering Principle</em>. https://brilliant.org/wiki/the-well-ordering-principle/</li>
  <li>Epp, S. S. (2020). <em>Discrete Mathematics with Applications</em>, ed. 5. Cengage Learning. ISBN 978-93-5573-102-9.</li>
  <li>Graham, R. L., Knuth, D. E., &amp; Patashnik, O. (1994). <em>Concrete Mathematics</em>, ed. 2. Addison-Wesley.</li>
  <li>Lehman, E., Leighton, F. T., &amp; Meyer, A. R. (2015). <em>Mathematics for Computer Science</em>. MIT OpenCourseWare (CC BY-NC-SA 3.0). https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf</li>
  <li>Ramírez Alfonsín, J. L. (2005). <em>The Diophantine Frobenius Problem</em>. Oxford University Press.</li>
  <li>Rosen, K. H. (2019). <em>Discrete Mathematics and Its Applications</em>, ed. 8. McGraw-Hill Education.</li>
  <li>Steele, J. M. (2004). <em>The Cauchy-Schwarz Master Class</em>. Cambridge University Press.</li>
  <li>Velleman, D. J. (2019). <em>How to Prove It: A Structured Approach</em>, ed. 3. Cambridge University Press. ISBN 978-1-108-42418-9.</li>
  <li>Wythoff, W. A. (1907). A modification of the game of Nim. <em>Nieuw Archief voor Wiskunde</em>, 7, 199–202.</li>
</ul>
