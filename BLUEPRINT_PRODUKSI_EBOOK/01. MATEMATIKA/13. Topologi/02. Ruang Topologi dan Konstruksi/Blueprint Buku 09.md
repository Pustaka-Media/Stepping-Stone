<h1>Fungsi Kontinu: Kriteria dan Sifat</h1>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> himpunan tertutup, titik limit, penutup, interior, eksterior, dan titik batas pada ruang topologi umum; kriteria kontinuitas lewat himpunan terbuka, tertutup, penutup, interior, batas, basis, subbasis, dan lingkungan; komposisi, pembatasan, Lema Penempelan, sifat universal produk dan kuosien, peta terbuka/tertutup, keterpisahan Hausdorff dasar, serta contoh tandingan klasik fungsi tak kontinu. Homeomorfisma, penyematan, dan topologi induksi menjadi milik Buku 10; konstruksi ruang subruang, produk, dan kuosien umum berada di Buku 08; kekontinuan ε-δ pada selang real menjadi milik cabang Calculus Buku 03.</p>

<p><strong>Daftar Pustaka Terverifikasi:</strong> (1) Munkres, J. R. (2000). <em>Topology</em> (ed. ke-2). Prentice Hall. ISBN 978-0-13-181629-2. (2) Willard, S. (2004). <em>General Topology</em>. Dover Publications (cetak ulang ed. Addison-Wesley 1970). ISBN 978-0-486-43479-7. (3) Kelley, J. L. (1975). <em>General Topology</em> (Graduate Texts in Mathematics 27). Springer-Verlag New York. ISBN 978-0-387-90125-1. (4) Jänich, K. (1984). <em>Topology</em> (Undergraduate Texts in Mathematics). Springer-Verlag New York. ISBN 978-0-387-90892-2.</p>

<details>
<summary><h2>Bab 1: Himpunan Tertutup, Titik Limit, dan Penutup</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan konsep himpunan tertutup, titik limit, dan penutup (closure) dalam ruang topologi umum sebagai fondasi kriteria kekontinuan.</p>

  <details>
  <summary><h3>A. Himpunan tertutup sebagai komplemen himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan himpunan tertutup di ruang topologi (X, τ) lewat komplemennya dan menurunkan ketiga aksioma tertutup secara dual.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa suatu subhimpunan tertutup atau bukan tertutup pada topologi standar maupun non-standar.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi tertutup (X \ F ∈ τ); hukum De Morgan; aksioma ∅ dan X tertutup, irisan sebarang tertutup, gabungan hingga tertutup; himpunan klopen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam ruang topologi (X, τ), F ⊆ X disebut tertutup bila X \ F ∈ τ. Notasi Fᶜ = X \ F; irisan ⋂_{α} F_α dan gabungan ⋃_{i=1}^{n} F_i.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung komplemen Fᶜ = X \ F; (2) Periksa apakah Fᶜ termasuk dalam τ (atau dapat ditulis sebagai gabungan elemen basis); (3) Untuk membuktikan sifat umum keluarga tertutup, terapkan hukum De Morgan pada aksioma himpunan terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan topologi standar, F = [0, 1] tertutup karena Fᶜ = (−∞, 0) ∪ (1, ∞) adalah gabungan dua selang terbuka. Sebaliknya, pada topologi kofinit di R, himpunan Z bukan tertutup karena tak hingga dan tidak sama dengan R. Latihan: buktikan irisan tak hingga ⋂_{n=1}^{∞} (−1/n, 1/n) = {0} tertutup meski setiap (−1/n, 1/n) terbuka (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang konstruksi aksioma ruang terbuka yang sudah dibahas di Buku 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi definisi titik limit di Subbab 1B dan kriteria kekontinuan tertutup di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa 'tidak terbuka' otomatis berarti 'tertutup', padahal [0, 1) di R tidak terbuka dan tidak tertutup.</p>

  </details>

  <details>
  <summary><h3>B. Titik limit (titik kumpul) dan himpunan turunan</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan titik limit suatu subhimpunan A dalam ruang topologi (X, τ) dan mengkarakterisasi himpunan tertutup lewat titik limitnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan himpunan turunan A' dari berbagai subhimpunan di ruang topologi standar, diskrit, dan tak diskrit.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi titik limit x ∈ A'; syarat U \ {x} beririsan dengan A; karakterisasi F tertutup ⇔ F' ⊆ F; perilaku titik terpencil (isolated point).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x ∈ X adalah titik limit dari A ⊆ X bila untuk setiap himpunan terbuka U yang memuat x berlaku (U \ {x}) ∩ A ≠ ∅. Himpunan semua titik limit A dilambangkan A'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uji sebarang x ∈ X dengan mengambil terbuka dasar B yang memuat x; (2) Periksa apakah B selalu memuat anggota A selain x; (3) Kumpulkan seluruh x yang lolos ke dalam A'; (4) Bandingkan A' dengan A untuk menguji ketertutupan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R standar, jika A = (0, 1) ∪ {2}, maka A' = [0, 1] dan titik 2 adalah titik terpencil karena (3/2, 5/2) ∩ A = {2}. Pada topologi tak diskrit {∅, X} dengan |X| ≥ 2, setiap x ∈ X adalah titik limit dari {a} untuk x ≠ a. Latihan: tentukan A' untuk A = {1/n : n ∈ N} di R standar (jawaban: A' = {0}) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada definisi titik limit topologis; tidak membahas titik kumpul barisan metrik secara terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan himpunan tertutup (Subbab 1A) dengan penutup Ā = A ∪ A' (Subbab 1C).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan titik x sendiri dalam syarat (U \ {x}) ∩ A ≠ ∅, sehingga keliru menganggap setiap anggota A adalah titik limit.</p>

  </details>

  <details>
  <summary><h3>C. Penutup (closure) dan sifat-sifat Kuratowski</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan penutup Ā sebagai irisan semua himpunan tertutup yang memuat A serta membuktikan identitas Ā = A ∪ A'.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung Ā secara tepat dan membuktikan sifat idempoten, monoton, serta preservasi gabungan hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi penutup Ā; kesetaraan Ā = A ∪ A'; kriteria x ∈ Ā ⇔ ∀ U ∈ τ dengan x ∈ U, U ∩ A ≠ ∅; aksioma penutup Kuratowski.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ā = ⋂ {F ⊆ X : F tertutup dan A ⊆ F}. Sifat: (i) ∅̄ = ∅; (ii) A ⊆ Ā; (iii) (Ā)̄ = Ā; (iv) (A ∪ B)̄ = Ā ∪ B̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk menentukan Ā, cari himpunan tertutup terkecil yang memuat A atau hitung A ∪ A'; (2) Untuk membuktikan inklusi Ā ⊆ B, cukup tunjukkan B tertutup dan A ⊆ B; (3) Untuk inklusi sebaliknya, uji setiap x ∈ B lewat kriteria irisan terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R standar, penutup dari Q adalah R, dan penutup dari (0, 1) adalah [0, 1]. Perhatikan bahwa untuk irisan, Q̄ ∩ (R\Q)̄ = R ∩ R = R sedangkan (Q ∩ (R\Q))̄ = ∅̄ = ∅, sehingga (A ∩ B)̄ ⊆ Ā ∩ B̄ bisa tegas. Latihan: hitung penutup {1} pada ruang Sierpiński X = {0, 1}, τ = {∅, {1}, {0, 1}} (jawaban: {0, 1}) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi lengkap ruang topologi lewat aksioma Kuratowski sebagai bab tersendiri.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat utama bagi kriteria kontinuitas f(Ā) ⊆ f(A)̄ di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa (A ∩ B)̄ selalu sama dengan Ā ∩ B̄ atau bahwa (⋃ A_α)̄ selalu sama dengan ⋃ Ā_α untuk gabungan tak hingga.</p>

  </details>

  <details>
  <summary><h3>D. Himpunan rapat (dense) dan keterpisahan awal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan konsep subhimpunan rapat (Ā = X) dan melihat bagaimana keberadaan subhimpunan rapat mengendalikan perilaku pemetaan kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji kerapatan suatu subhimpunan terhadap topologi tertentu, termasuk pada topologi kofinit dan Sorgenfrey.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi rapat (dense); kriteria A ∩ U ≠ ∅ untuk setiap terbuka tak kosong U; contoh Q di R dan subhimpunan tak hingga pada topologi kofinit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X disebut rapat di X jika Ā = X, setara dengan: untuk setiap U ∈ τ \ {∅}, berlaku A ∩ U ≠ ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil sebarang elemen basis tak kosong B ≠ ∅; (2) Tunjukkan terdapat elemen a ∈ A ∩ B; (3) Jika ada satu elemen basis tak kosong yang lepas dari A, maka A tidak rapat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Q rapat di garis Sorgenfrey R_l karena setiap selang [a, b) dengan a &lt; b memuat bilangan rasional. Namun pada topologi diskrit, satu-satunya himpunan rapat adalah X itu sendiri karena {x} terbuka. Latihan: buktikan setiap himpunan tak hingga rapat pada R dengan topologi kofinit (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Konsep separabilitas (himpunan rapat terhitung) dan akibat lanjut pada kardinalitas hanya disinggung ringan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi teorema ketunggalan perluasan fungsi kontinu ke ruang Hausdorff di Bab 13 (Munkres, 2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Q tetap rapat pada semua topologi di R, padahal di topologi diskrit Q tidak rapat.</p>

  </details>

  <details>
  <summary><h3>E. Penutup dalam ruang subruang</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan rumus penutup relatif Cl_Y(A) = Cl_X(A) ∩ Y untuk A ⊆ Y ⊆ X dan menghindari jebakan batas subruang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan penutup relatif di subruang Y dari penutup di ruang induk X.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema himpunan tertutup di subruang Y; rumus Cl_Y(A) = Cl_X(A) ∩ Y; kasus khusus saat Y tertutup di X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang Y ⊆ X dan A ⊆ Y, F tertutup di Y ⇔ F = E ∩ Y untuk suatu E tertutup di X. Penutup relatif: Cl_Y(A) = Cl_X(A) ∩ Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung Cl_X(A) di ruang induk terlebih dahulu; (2) Iris hasilnya dengan Y untuk memperoleh Cl_Y(A); (3) Catat bahwa Cl_Y(A) = Cl_X(A) jika dan hanya jika Cl_X(A) ⊆ Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = R standar, Y = [0, 1), dan A = (0, 1). Di X, Cl_X(A) = [0, 1], sedangkan di Y, Cl_Y(A) = [0, 1] ∩ [0, 1) = [0, 1). Akibatnya A tidak tertutup di Y karena 0 ∈ Cl_Y(A) tetapi 0 ∉ A. Latihan: tentukan Cl_Y((0, 1)) untuk Y = (0, 2) (jawaban: (0, 1]) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi umum topologi subruang tetap menjadi bagian Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Diperlukan saat menganalisis pembatasan fungsi kontinu f|_Y pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memakai Cl_X(A) sebagai penutup di Y tanpa mengirisnya dengan Y.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Interior, Eksterior, dan Titik Batas</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi pasangan dual penutup dengan membahas interior, eksterior, dan titik batas serta mengaitkannya dengan dekomposisi ruang.</p>

  <details>
  <summary><h3>A. Interior suatu subhimpunan dan sifat dualnya</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan interior Int(A) sebagai gabungan semua himpunan terbuka yang termuat dalam A dan mengaitkannya dengan penutup komplemen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung Int(A) pada berbagai topologi dan membuktikan identitas dualitas Int(A) = X \ Cl(X \ A).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Int(A); sifat dual Int(A) = X \ Cl(X \ A); sifat monoton, idempoten, dan preservasi irisan hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Int(A) = ⋃ {U ∈ τ : U ⊆ A}. Dualitas: Int(A) = (Cl(Aᶜ))ᶜ dan Cl(A) = (Int(Aᶜ))ᶜ. Untuk irisan hingga: Int(A ∩ B) = Int(A) ∩ Int(B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cari semua himpunan terbuka dasar B yang termuat utuh dalam A; (2) Gabungkan seluruh B tersebut untuk memperoleh Int(A); (3) Alternatif: hitung komplemen Aᶜ, cari penutupnya, lalu ambil komplemennya lagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R standar, Int([0, 1]) = (0, 1) dan Int(Q) = ∅ karena setiap selang (a, b) memuat bilangan irasional. Perhatikan gabungan: Int((−∞, 0]) ∪ Int([0, ∞)) = (−∞, 0) ∪ (0, ∞) = R \ {0}, sedangkan Int((−∞, 0] ∪ [0, ∞)) = Int(R) = R. Latihan: buktikan A terbuka ⇔ A = Int(A) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator interior aljabar Boolean secara abstrak.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada rumusan batas ∂A di Subbab 2C dan peta terbuka di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Int(A ∪ B) selalu sama dengan Int(A) ∪ Int(B) padahal hanya berlaku inklusi Int(A) ∪ Int(B) ⊆ Int(A ∪ B).</p>

  </details>

  <details>
  <summary><h3>B. Eksterior suatu subhimpunan</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan eksterior Ext(A) = Int(X \ A) = X \ Cl(A) dan menunjukkan perannya dalam memisahkan bagian dalam dan luar himpunan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menentukan eksterior suatu himpunan serta membuktikan partisi ruang melalui interior, eksterior, dan batas.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi Ext(A); identitas Ext(A) = X \ Cl(A); sifat anti-monoton A ⊆ B ⇒ Ext(B) ⊆ Ext(A); relasi Ext(A) selalu terbuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ext(A) = Int(X \ A) = X \ Cl(A). Akibatnya, x ∈ Ext(A) ⇔ terdapat U ∈ τ dengan x ∈ U dan U ∩ A = ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung Cl(A); (2) Ambil komplemennya X \ Cl(A); (3) Verifikasi bahwa setiap titik di sana memiliki lingkungan terbuka yang lepas dari A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R standar, untuk A = [0, 1), Cl(A) = [0, 1] sehingga Ext(A) = (−∞, 0) ∪ (1, ∞). Untuk A = Q, Ext(Q) = R \ R = ∅. Latihan: tentukan Ext({0}) pada garis Sorgenfrey R_l (jawaban: (−∞, 0) ∪ (0, ∞)) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas geometri bidang Euclidean secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi triplet Int(A), Ext(A), ∂A di Subbab 2C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan Ext(A) dengan komplemen biasa X \ A padahal titik batas di X \ A bukan termasuk eksterior.</p>

  </details>

  <details>
  <summary><h3>C. Titik batas (boundary) dan karakterisasinya</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan batas ∂A = Cl(A) ∩ Cl(X \ A) = Cl(A) \ Int(A) dan menunjukkan partisi saling lepas X = Int(A) ⊔ ∂A ⊔ Ext(A).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung ∂A pada topologi standar maupun non-standar serta membuktikan sifat ∂A = ∂(X \ A).</p>

  <h4>Poin bahasan</h4>
  <p>Definisi batas ∂A; karakterisasi lingkungan terbuka; partisi X = Int(A) ⊔ ∂A ⊔ Ext(A); kriteria klopen ∂A = ∅.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>∂A = Cl(A) ∩ Cl(X \ A) = Cl(A) \ Int(A). Titik x ∈ ∂A ⇔ setiap U ∈ τ yang memuat x memenuhi U ∩ A ≠ ∅ dan U ∩ (X \ A) ≠ ∅.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Hitung Cl(A) dan Int(A); (2) Ambil selisih ∂A = Cl(A) \ Int(A); (3) Periksa bahwa ∂A selalu tertutup sebagai irisan dua himpunan tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R standar, ∂[0, 1) = {0, 1}, dan ∂Q = R \ ∅ = R. Pada topologi diskrit, ∂A = ∅ untuk setiap A ⊆ X karena setiap himpunan bersifat klopen. Latihan: buktikan bahwa A tertutup ⇔ ∂A ⊆ A dan A terbuka ⇔ A ∩ ∂A = ∅ (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema batas Jordan atau topik topologi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat analisis titik diskontinuitas pada fungsi tangga dan indikator di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa batas suatu himpunan selalu tipis atau 'berdimensi lebih rendah', padahal ∂Q = R di R standar.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan interior, penutup, dan himpunan terbuka/tertutup</h3></summary>

  <p><strong>Catatan:</strong> Merangkum ekuivalensi operasional antara Int(A), Cl(A), dan ∂A serta menelaah kasus batas ganda pada topologi bukan metrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan identitas Cl(A) = Int(A) ∪ ∂A dan menerapkannya untuk menguji sifat klopen suatu himpunan.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel sifat Int, Cl, ∂ untuk terbuka, tertutup, klopen; rumus ∂(A ∪ B) ⊆ ∂A ∪ ∂B; contoh ketegasan inklusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cl(A) = A ∪ ∂A = Int(A) ∪ ∂A. A klopen ⇔ ∂A = ∅ ⇔ Int(A) = A = Cl(A).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Daftarkan ketiga besaran Int(A), Cl(A), ∂A; (2) Gunakan ∂A = ∅ untuk membuktikan himpunan klopen; (3) Gunakan contoh tandingan A = Q, B = R \ Q untuk menguji kesamaan ∂(A ∪ B) vs ∂A ∪ ∂B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan A = Q dan B = R \ Q di R standar, ∂A ∪ ∂B = R ∪ R = R, sedangkan ∂(A ∪ B) = ∂R = ∅, membuktikan bahwa inklusi ∂(A ∪ B) ⊆ ∂A ∪ ∂B dapat tegas. Latihan: buktikan ∂(A ∩ B) ⊆ ∂A ∪ ∂B (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan teorema 14 himpunan Kuratowski tidak dijadikan syarat wajib, hanya contoh pengayaan singkat.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi alat ringkas saat menganalisis kriteria kontinuitas pada Bab 3 dan Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ∂(Int(A)) selalu sama dengan ∂A, padahal untuk A = Q berlaku ∂(Int(Q)) = ∂∅ = ∅ ≠ R = ∂Q.</p>

  </details>

  <details>
  <summary><h3>E. Interior dan batas relatif dalam subruang</h3></summary>

  <p><strong>Catatan:</strong> Memperlihatkan mengapa interior dan batas relatif bergantung tajam pada ruang induknya melalui contoh konkret di R dan R².</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghitung Int_Y(A) dan ∂_Y(A) tanpa mencampurkannya dengan Int_X(A) dan ∂_X(A).</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan inklusi Int_X(A) ⊆ Int_Y(A); contoh ketegasan inklusi; rumus batas relatif ∂_Y(A) = Cl_Y(A) \ Int_Y(A).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk A ⊆ Y ⊆ X: Int_X(A) ∩ Y ⊆ Int_Y(A) dan ∂_Y(A) ⊆ ∂_X(A) ∩ Y (keduanya tidak selalu berupa kesamaan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan basis terbuka subruang Y terlebih dahulu; (2) Hitung Int_Y(A) menggunakan terbuka relatif di Y; (3) Hitung Cl_Y(A) = Cl_X(A) ∩ Y; (4) Ambil selisih ∂_Y(A) = Cl_Y(A) \ Int_Y(A).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = R², Y = {(x, 0) : x ∈ R}, dan A = {(x, 0) : 0 ≤ x ≤ 1}. Di R², Int_X(A) = ∅ dan ∂_X(A) = A. Di Y, Int_Y(A) = {(x, 0) : 0 &lt; x &lt; 1} dan ∂_Y(A) = {(0,0), (1,0)}. Latihan: hitung Int_Y(A) dan ∂_Y(A) untuk Y = [0, 1], A = [0, 1/2) di R standar (jawaban: Int_Y(A) = [0, 1/2), ∂_Y(A) = {1/2}) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketidaksamaan inklusi relatif; tidak membahas teori manifold berbatas.</p>

  <h4>Keterkaitan</h4>
  <p>Kunci untuk memahami kontinuitas pembatasan fungsi di Bab 8 (Munkres, 2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan Int_Y(A) = Int_X(A) ∩ Y seperti halnya rumus penutup Cl_Y(A) = Cl_X(A) ∩ Y — ini salah!</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Definisi Kontinuitas lewat Himpunan Terbuka dan Prapeta</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan definisi sentral fungsi kontinu f: X → Y melalui prapeta himpunan terbuka serta sifat aljabar dasar prapeta.</p>

  <details>
  <summary><h3>A. Definisi topologis fungsi kontinu</h3></summary>

  <p><strong>Catatan:</strong> Merumuskan definisi fungsi kontinu global f: (X, τ_X) → (Y, τ_Y) dengan syarat ∀ V ∈ τ_Y, f⁻¹(V) ∈ τ_X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyatakan dan memeriksa definisi kontinuitas global secara langsung dari koleksi himpunan terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi kontinu f⁻¹(V) ∈ τ_X untuk setiap V ∈ τ_Y; alasan penggunaan prapeta alih-alih peta maju f(U); kasus topologi diskrit dan tak diskrit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: (X, τ_X) → (Y, τ_Y) kontinu jika ∀ V ∈ τ_Y, f⁻¹(V) = {x ∈ X : f(x) ∈ V} ∈ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil sebarang himpunan terbuka V ∈ τ_Y; (2) Hitung prapeta f⁻¹(V) = {x ∈ X : f(x) ∈ V}; (3) Buktikan f⁻¹(V) ∈ τ_X; (4) Untuk membuktikan tidak kontinu, cukup temukan satu V ∈ τ_Y dengan f⁻¹(V) ∉ τ_X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika τ_X diskrit, maka setiap fungsi f: X → Y kontinu karena semua himpunan bagian X terbuka. Jika τ_Y tak diskrit, maka setiap fungsi f: X → Y kontinu karena f⁻¹(∅) = ∅ dan f⁻¹(Y) = X. Latihan: periksa apakah identitas id: (R, τ_std) → (R, τ_kofinit) kontinu (jawaban: ya, karena setiap komplemen hingga tertutup di τ_std) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas definisi ε-δ kalkulus sebagai definisi utama; itu milik cabang Calculus Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi patokan utama yang dibandingkan dengan seluruh kriteria setara pada Bab 4, 5, dan 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik arah syarat menjadi 'untuk setiap U ∈ τ_X berlaku f(U) ∈ τ_Y', yang sebenarnya adalah definisi peta terbuka (Bab 12).</p>

  </details>

  <details>
  <summary><h3>B. Sifat aljabar prapeta terhadap operasi himpunan</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa prapeta f⁻¹ melestarikan gabungan sebarang, irisan sebarang, dan komplemen — alasan teknis di balik definisi kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memanfaatkan identitas prapeta untuk menyederhanakan pembuktian kontinuitas pada berbagai ruang.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas f⁻¹(⋃ V_α) = ⋃ f⁻¹(V_α); f⁻¹(⋂ V_α) = ⋂ f⁻¹(V_α); f⁻¹(Y \ V) = X \ f⁻¹(V); kontras dengan peta maju f(A ∩ B) ⊆ f(A) ∩ f(B).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebarang fungsi f: X → Y: f⁻¹(⋃ V_α) = ⋃ f⁻¹(V_α), f⁻¹(⋂ V_α) = ⋂ f⁻¹(V_α), dan f⁻¹(Vᶜ) = (f⁻¹(V))ᶜ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis x ∈ f⁻¹(operasi V_α) ⇔ f(x) ∈ operasi V_α; (2) Uraikan keanggotaan terhadap masing-masing V_α; (3) Kembali ke bentuk x ∈ operasi f⁻¹(V_α).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x² pada R, ambil A = {−1} dan B = {1}: f(A ∩ B) = f(∅) = ∅, tetapi f(A) ∩ f(B) = {1} ≠ ∅. Sebaliknya, f⁻¹({1} ∩ {4}) = ∅ = {−1, 1} ∩ {−2, 2}. Latihan: buktikan bahwa f(A) = B tidak selalu berimplikasi f⁻¹(B) = A dengan contoh f(x) = x² (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identitas prapeta yang dipakai langsung dalam pembuktian topologi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin pembuktian bagi Bab 4 (kriteria tertutup) dan Bab 5 (kriteria basis/subbasis).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan f(f⁻¹(B)) = B atau f⁻¹(f(A)) = A untuk fungsi yang tidak surjektif atau tidak injektif.</p>

  </details>

  <details>
  <summary><h3>C. Kesetaraan dengan definisi ε-δ pada ruang metrik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa pada ruang metrik (X, d_X) dan (Y, d_Y), definisi prapeta terbuka ekuivalen dengan definisi ε-δ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerjemahkan argumen ε-δ ke dalam bahasa bola terbuka dan prapeta, serta sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Bola terbuka B_d(x, r); terjemahan f(B(x, δ)) ⊆ B(f(x), ε) ⇔ B(x, δ) ⊆ f⁻¹(B(f(x), ε)); jembatan antara analisis dan topologi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: (X, d_X) → (Y, d_Y) kontinu secara metrik ⇔ ∀ x ∈ X, ∀ ε &gt; 0, ∃ δ &gt; 0 sehingga B_{d_X}(x, δ) ⊆ f⁻¹(B_{d_Y}(f(x), ε)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇒): ambil terbuka V ∈ τ_Y dan x ∈ f⁻¹(V), pilih ε &gt; 0 sehingga B(f(x), ε) ⊆ V, lalu pilih δ &gt; 0; (2) Arah (⇐): terapkan definisi topologis pada V = B(f(x), ε).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = 3x + 2 dari (R, d_std) ke (R, d_std), untuk setiap ε &gt; 0 ambil δ = ε/3; maka |x − a| &lt; δ ⇒ |f(x) − f(a)| = 3|x − a| &lt; ε, sehingga f⁻¹((b−ε, b+ε)) terbuka. Latihan: tunjukkan bahwa pada metrik diskrit di X, setiap δ = 1/2 menjamin kekontinuan f (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas ulang teknik kalkulus ε-δ limit atau aturan L'Hôpital (milik cabang Calculus Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pemahaman awal mahasiswa dari Buku 01–05 (Ruang Metrik) ke topologi umum (Munkres, 2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa δ hanya bergantung pada ε (itu kekontinuan seragam), padahal secara umum δ bergantung pada x dan ε.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh mengubah topologi domain dan kodomain</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis efek memperhalus (finer) atau memperkasar (coarser) topologi τ_X dan τ_Y terhadap status kekontinuan suatu fungsi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memprediksi secara langsung apakah f tetap kontinu bila τ_X diperhalus atau τ_Y diperkasar.</p>

  <h4>Poin bahasan</h4>
  <p>Relasi τ₁ ⊆ τ₂ (τ₂ lebih halus dari τ₁); aturan: perhalus domain atau perkasar kodomain menjaga kontinuitas; uji identitas id: (X, τ₁) → (X, τ₂).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: (X, τ_X) → (Y, τ_Y) kontinu dan τ_X ⊆ τ_X', τ_Y' ⊆ τ_Y ⇒ f: (X, τ_X') → (Y, τ_Y') kontinu. Khususnya, id: (X, τ₁) → (X, τ₂) kontinu ⇔ τ₂ ⊆ τ₁.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Bandingkan keanggotaan τ₁ dan τ₂; (2) Untuk memeriksa id: (X, τ₁) → (X, τ₂), periksa apakah setiap V ∈ τ₂ juga merupakan anggota τ₁; (3) Gunakan contoh tandingan jika inklusi gagal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan garis Sorgenfrey (R, τ_l) dan standar (R, τ_std): karena τ_std ⊂ τ_l, identitas id: (R, τ_l) → (R, τ_std) kontinu, sedangkan id: (R, τ_std) → (R, τ_l) tidak kontinu karena prapeta [0, 1) tidak terbuka di τ_std. Latihan: tentukan apakah id: (R, τ_kofinit) → (R, τ_std) kontinu (jawaban: tidak, sebab (0, 1) terbuka di τ_std tetapi bukan di τ_kofinit) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kisi lengkap semua topologi pada suatu himpunan X.</p>

  <h4>Keterkaitan</h4>
  <p>Dasar pemikiran bagi topologi induksi di Buku 10 dan sifat universal di Bab 10–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa 'domain diperkasar' menjaga kontinuitas — justru sebaliknya, memperhalus domain menjaga kontinuitas.</p>

  </details>

  <details>
  <summary><h3>E. Fungsi kontinu sebagai morfisma dasar kategori Top</h3></summary>

  <p><strong>Catatan:</strong> Menempatkan definisi kontinu dalam perspektif struktural singkat sebagai pemetaan yang melestarikan struktur topologi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami secara intuitif mengapa prapeta terbuka adalah pilihan alami untuk menghubungkan dua ruang topologi.</p>

  <h4>Poin bahasan</h4>
  <p>Analogi dengan homomorfisma grup dan pemetaan linear; syarat identitas dan komposisi tertutup (ringkas, tanpa teori kategori formal).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Objek: ruang topologi (X, τ); peta struktur: fungsi kontinu f: (X, τ_X) → (Y, τ_Y).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cek apakah peta identitas selalu memenuhi syarat (ya, id⁻¹(V) = V); (2) Cek apakah komposisi dua peta kontinu tetap kontinu (akan dibuktikan di Bab 7); (3) Catat bahwa sifat struktural hanya bergantung pada koleksi terbuka τ.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagaimana homomorfisma grup melestarikan operasi perkalian, fungsi kontinu melestarikan relasi keterbukaan melalui prapeta: jika f: R → R kontinu dan f(x) = x², maka prapeta daerah terbuka (1, 4) adalah gabungan dua selang terbuka (−2, −1) ∪ (1, 2). Latihan: berikan satu contoh fungsi bijektif kontinu yang inversnya tidak kontinu pada {a, b} (petunjuk: dari diskrit ke tak diskrit) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas funktor, transformasi natural, atau teori kategori formal.</p>

  <h4>Keterkaitan</h4>
  <p>Pengantar konseptual menuju Bab 7 (komposisi) dan Buku 10 (homeomorfisma sebagai isomorfisma).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa dua ruang dengan fungsi kontinu bijektif otomatis sama secara topologis (homeomorfik).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Kriteria Kontinuitas lewat Himpunan Tertutup dan Penutup</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan kesetaraan kriteria prapeta tertutup, inklusi penutup f(Ā) ⊆ f(A)̄, serta kriteria dual pada interior.</p>

  <details>
  <summary><h3>A. Kriteria kontinuitas lewat prapeta himpunan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa f: X → Y kontinu jika dan hanya jika f⁻¹(F) tertutup di X untuk setiap himpunan tertutup F di Y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas maupun diskontinuitas suatu peta menggunakan himpunan tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Ekuivalensi ∀ V ∈ τ_Y, f⁻¹(V) ∈ τ_X ⇔ ∀ F tertutup di Y, f⁻¹(F) tertutup di X; bukti memakai komplemen f⁻¹(Y \ F) = X \ f⁻¹(F).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu ⇔ ∀ F ⊆ Y, (F tertutup di Y ⇒ f⁻¹(F) tertutup di X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil sebarang himpunan tertutup F di Y; (2) Gunakan fakta Y \ F terbuka di Y; (3) Terapkan identitas f⁻¹(Y \ F) = X \ f⁻¹(F) untuk menyimpulkan f⁻¹(F) tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: R → R kontinu (misal f(x) = x² − 1), himpunan nol Z(f) = f⁻¹({0}) = {−1, 1} otomatis tertutup karena {0} tertutup di R. Demikian pula untuk dua fungsi kontinu f, g: X → R, himpunan {x : f(x) = g(x)} = (f − g)⁻¹({0}) tertutup. Latihan: gunakan kriteria tertutup untuk membuktikan fungsi lantai ⌊x⌋: R → R tidak kontinu (petunjuk: ⌊·⌋⁻¹({0}) = [0, 1) tidak tertutup) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas himpunan nol pada fungsi halus atau geometri aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam bukti Lema Penempelan (Bab 9) dan pemisahan Hausdorff (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan kriteria pada peta maju f(F) alih-alih prapeta f⁻¹(F).</p>

  </details>

  <details>
  <summary><h3>B. Kriteria penutup Kuratowski: f(Cl(A)) ⊆ Cl(f(A))</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa f: X → Y kontinu jika dan hanya jika f(Cl_X(A)) ⊆ Cl_Y(f(A)) untuk setiap subhimpunan A ⊆ X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kedua arah ekuivalensi serta memakai ketidaksamaan ini untuk mendeteksi titik diskontinuitas.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti arah (⇒) memakai F = Cl_Y(f(A)) tertutup; bukti arah (⇐) memakai A = f⁻¹(F); contoh di mana inklusi bersifat tegas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu ⇔ ∀ A ⊆ X, f(Cl_X(A)) ⊆ Cl_Y(f(A)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇒): tetapkan F = Cl_Y(f(A)), maka f⁻¹(F) tertutup dan memuat A, sehingga Cl_X(A) ⊆ f⁻¹(F), yakni f(Cl_X(A)) ⊆ F; (2) Arah (⇐): untuk F tertutup di Y, ambil A = f⁻¹(F) maka f(Cl_X(A)) ⊆ Cl_Y(f(A)) ⊆ Cl_Y(F) = F sehingga Cl_X(A) ⊆ A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f: R → R dengan f(x) = 1/(1+x²) dan A = R. Maka Cl(A) = R sehingga f(Cl(A)) = (0, 1], sedangkan Cl(f(A)) = [0, 1] — menunjukkan inklusi f(Cl(A)) ⊆ Cl(f(A)) bisa tegas! Latihan: gunakan kriteria penutup pada A = (0, 1) untuk membuktikan fungsi g(x) = 0 (x ≤ 0) dan 1 (x &gt; 0) tidak kontinu (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria penutup pada ruang seragam (uniform spaces).</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan inti teknis untuk membuktikan bahwa dua fungsi kontinu yang sama pada himpunan rapat harus sama di seluruh ruang Hausdorff (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kesamaan f(Cl(A)) = Cl(f(A)) sebagai syarat kontinuitas, padahal kesamaan hanya terjadi untuk kasus khusus seperti homeomorfisma atau peta tertutup.</p>

  </details>

  <details>
  <summary><h3>C. Kriteria dual interior: f⁻¹(Int(B)) ⊆ Int(f⁻¹(B))</h3></summary>

  <p><strong>Catatan:</strong> Menurunkan karakterisasi dual kekontinuan melalui operator interior dan memeriksa kapan inklusi menjadi kesamaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan dan menerapkan kriteria f⁻¹(Int_Y(B)) ⊆ Int_X(f⁻¹(B)) untuk semua B ⊆ Y.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti dualitas dari kriteria penutup atau langsung dari sifat Int(B) terbuka; contoh ketegasan inklusi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu ⇔ ∀ B ⊆ Y, f⁻¹(Int_Y(B)) ⊆ Int_X(f⁻¹(B)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇒): karena Int(B) terbuka di Y, f⁻¹(Int(B)) terbuka di X dan termuat di f⁻¹(B), maka termuat di Int(f⁻¹(B)); (2) Arah (⇐): jika B terbuka di Y, maka B = Int(B) sehingga f⁻¹(B) ⊆ Int(f⁻¹(B)), berarti f⁻¹(B) terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f: R → R konstan f(x) = 0 dan B = {0}. Maka Int_Y(B) = ∅ sehingga f⁻¹(Int_Y(B)) = ∅, tetapi Int_X(f⁻¹(B)) = Int_X(R) = R! Inklusi bersifat tegas. Latihan: buktikan bahwa f kontinu ⇔ ∀ B ⊆ Y, Cl_X(f⁻¹(B)) ⊆ f⁻¹(Cl_Y(B)) (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator interior pada ruang topologi kabur (fuzzy).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi simetri kriteria terbuka-tertutup-penutup-interior pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membalik arah inklusi menjadi Int(f⁻¹(B)) ⊆ f⁻¹(Int(B)).</p>

  </details>

  <details>
  <summary><h3>D. Kriteria prapeta batas dan analisis lompatan</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis hubungan antara kekontinuan f dan batas ∂(f⁻¹(B)) ⊆ f⁻¹(∂B) untuk setiap B ⊆ Y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan inklusi batas dan menggunakannya untuk menunjukkan kapan suatu peta tidak kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti ∂(f⁻¹(B)) = Cl(f⁻¹(B)) \ Int(f⁻¹(B)) ⊆ f⁻¹(Cl(B)) \ f⁻¹(Int(B)) = f⁻¹(∂B); ekuivalensi dengan kontinuitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu ⇔ ∀ B ⊆ Y, ∂(f⁻¹(B)) ⊆ f⁻¹(∂B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan ketidaksamaan Cl(f⁻¹(B)) ⊆ f⁻¹(Cl(B)) dan f⁻¹(Int(B)) ⊆ Int(f⁻¹(B)); (2) Kurangkan keduanya untuk memperoleh ∂(f⁻¹(B)) ⊆ f⁻¹(∂B); (3) Untuk arah balik, uji pada B tertutup sehingga ∂B ⊆ B.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk fungsi tanda sgn(x) di R, ambil B = {1}: maka f⁻¹(B) = (0, ∞) sehingga ∂(f⁻¹(B)) = {0}. Di sisi lain, ∂B = {1} sehingga f⁻¹(∂B) = (0, ∞). Karena 0 ∉ (0, ∞), kriteria gagal dan sgn tidak kontinu! Latihan: terapkan uji batas yang sama pada fungsi karakteristik χ_Q: R → R (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembuktian dasar dan uji diskontinuitas; tidak membahas teori ukuran batas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung materi Bab 2 (titik batas) ke uji diskontinuitas di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ∂(f(A)) ⊆ f(∂A) berlaku untuk semua fungsi kontinu; contoh tandingan: f(x) = x², A = [−1, 1] ⇒ ∂f(A) = {0, 1}, sedangkan f(∂A) = {1}.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan pembuktian lingkaran ekuivalensi global</h3></summary>

  <p><strong>Catatan:</strong> Menyusun satu rantai implikasi siklus (1) ⇒ (2) ⇒ (3) ⇒ (4) ⇒ (1) yang mengikat kriteria terbuka, tertutup, penutup, dan interior.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu merangkai bukti ekuivalensi penuh empat kriteria kontinuitas global secara efisien tanpa langkah berulang.</p>

  <h4>Poin bahasan</h4>
  <p>Siklus pembuktian (1) Terbuka ⇒ (2) Tertutup ⇒ (3) Penutup ⇒ (4) Interior ⇒ (1) Terbuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(1) ∀ V ∈ τ_Y, f⁻¹(V) ∈ τ_X ⇔ (2) ∀ F tertutup, f⁻¹(F) tertutup ⇔ (3) ∀ A, f(Cl(A)) ⊆ Cl(f(A)) ⇔ (4) ∀ B, f⁻¹(Int(B)) ⊆ Int(f⁻¹(B)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Susun implikasi searah jarum jam; (2) Periksa bahwa setiap panah hanya memakai satu identitas himpunan; (3) Pastikan tidak ada asumsi ruang metrik atau Hausdorff yang menyelinap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai latihan sintesis: pada ruang tak diskrit (Y, {∅, Y}), keempat pernyataan sama-sama terpenuhi secara trivial karena satu-satunya himpunan tertutup dan terbuka adalah ∅ dan Y. Latihan: tuliskan versi siklus ekuivalensi dengan menyisipkan pernyataan (5) ∀ B, Cl(f⁻¹(B)) ⊆ f⁻¹(Cl(B)) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Kriteria basis, subbasis, dan lingkungan dibahas terpisah pada Bab 5 dan Bab 6.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi matriks kriteria lengkap pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuktikan tiap pasangan secara terpisah dua arah sehingga menjadi 12 bukti alih-alih 4 implikasi siklus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Kriteria Kontinuitas lewat Basis dan Subbasis</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyederhanakan pemeriksaan kontinuitas di kodomain dengan cukup menguji prapeta anggota basis atau subbasis dari τ_Y.</p>

  <details>
  <summary><h3>A. Kriteria kontinuitas lewat basis kodomain</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika ℬ adalah basis bagi τ_Y, maka f: X → Y kontinu ⇔ f⁻¹(B) ∈ τ_X untuk setiap B ∈ ℬ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menghemat kerja pembuktian kontinuitas dengan mereduksi uji dari seluruh τ_Y ke basis ℬ.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi basis kodomain; bukti memakai gabungan sebarang V = ⋃ B_α dan sifat f⁻¹(⋃ B_α) = ⋃ f⁻¹(B_α).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika τ_Y dibangkitkan oleh basis ℬ, maka f: X → Y kontinu ⇔ ∀ B ∈ ℬ, f⁻¹(B) ∈ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pilih basis paling sederhana untuk τ_Y (misal selang (a, b) di R); (2) Hitung prapeta f⁻¹(B) untuk sebarang B ∈ ℬ; (3) Tunjukkan f⁻¹(B) terbuka di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan proyeksi π_1: X × Y → X kontinu, cukup cek basis U ∈ τ_X: π_1⁻¹(U) = U × Y yang jelas merupakan elemen basis topologi produk! Untuk f: R → R, f(x) = x², prapeta (a, b) adalah gabungan selang terbuka atau ∅. Latihan: buktikan kontinuitas f(x) = |x| di R dengan basis selang terbuka (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas syarat suatu koleksi ℬ menjadi basis (sudah di Buku 06).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi kriteria subbasis (Subbab 5B) dan sifat universal produk (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan cukup memeriksa basis pada domain X alih-alih basis pada kodomain Y.</p>

  </details>

  <details>
  <summary><h3>B. Kriteria kontinuitas lewat subbasis kodomain</h3></summary>

  <p><strong>Catatan:</strong> Memperkuat reduksi pada Subbab 5A: bila 𝒮 adalah subbasis bagi τ_Y, cukup menguji prapeta setiap S ∈ 𝒮.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memanfaatkan subbasis terkecil seperti sinar terbuka (−∞, b) dan (a, ∞) untuk membuktikan kontinuitas di R.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti memakai fakta bahwa setiap elemen basis B adalah irisan hingga S_1 ∩ … ∩ S_n dan f⁻¹ melestarikan irisan hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika 𝒮 adalah subbasis bagi τ_Y, maka f: X → Y kontinu ⇔ ∀ S ∈ 𝒮, f⁻¹(S) ∈ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Identifikasi subbasis 𝒮 bagi τ_Y; (2) Untuk tiap S ∈ 𝒮, buktikan f⁻¹(S) ∈ τ_X; (3) Karena irisan hingga himpunan terbuka di X terbuka dan gabungan sebarang terbuka, otomatis f kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R dengan topologi standar, subbasisnya adalah 𝒮 = {(−∞, b) : b ∈ R} ∪ {(a, ∞) : a ∈ R}. Jadi f: X → R kontinu ⇔ {x : f(x) &lt; b} dan {x : f(x) &gt; a} terbuka di X untuk semua a, b ∈ R (definisi semikontinu bawah + semikontinu atas!). Latihan: buktikan f(x) = min(g(x), h(x)) kontinu bila g, h: X → R kontinu memakai subbasis sinar (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvergensi subbasis atau Teorema Subbasis Alexander (milik Rumpun Kekompakan).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai secara langsung dalam bukti sifat universal topologi produk (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa prapeta harus diuji pada irisan tak hingga anggota subbasis, padahal cukup anggota tunggal S ∈ 𝒮.</p>

  </details>

  <details>
  <summary><h3>C. Aplikasi pada fungsi bernilai real: maks, min, dan nilai mutlak</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kriteria subbasis sinar pada R untuk membuktikan kontinuitas f + g, max(f, g), min(f, g), dan |f|.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan aturan aljabar dasar bagi fungsi kontinu bernilai real pada domain topologi umum X.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas {max(f, g) &lt; b} = {f &lt; b} ∩ {g &lt; b} dan {max(f, g) &gt; a} = {f &gt; a} ∪ {g &gt; a}; simetri untuk min dan nilai mutlak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f, g: X → R kontinu, maka max(f, g) dan min(f, g) kontinu; |f| = max(f, −f) kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis prapeta sinar (a, ∞) dan (−∞, b) sebagai gabungan atau irisan himpunan prapeta f dan g; (2) Gunakan aksioma terbuka (gabungan sebarang dan irisan hingga) untuk menyimpulkan keterbukaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>{x : max(f(x), g(x)) &gt; a} = {x : f(x) &gt; a} ∪ {x : g(x) &gt; a} (terbuka) dan {x : max(f(x), g(x)) &lt; b} = {x : f(x) &lt; b} ∩ {x : g(x) &lt; b} (terbuka). Jadi max(f, g) kontinu pada ruang topologi X sebarang! Latihan: buktikan bahwa jika f: X → R kontinu, maka f⁺ = max(f, 0) dan f⁻ = max(−f, 0) kontinu (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas kalkulus diferensial fungsi sepotong-sepotong.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan kriteria subbasis dibanding metode ε-δ untuk domain non-metrik (Munkres, 2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kedua jenis sinar ((−∞, b) dan (a, ∞)); memeriksa satu saja hanya membuktikan semikontinuitas.</p>

  </details>

  <details>
  <summary><h3>D. Kontinuitas pada topologi urutan dengan subbasis sinar</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan kriteria subbasis sinar terbuka untuk fungsi bernilai pada ruang urutan total (Y, &lt;).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji kekontinuan fungsi ke ruang urutan seperti R dengan topologi urutan atau [0, 1]² dengan urutan leksikografis.</p>

  <h4>Poin bahasan</h4>
  <p>Subbasis sinar terbuka {y : y &lt; b} dan {y : y &gt; a} di ruang urutan; kasus khusus titik minimum/maksimum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika (Y, &lt;) diberi topologi urutan, f: X → Y kontinu ⇔ ∀ a, b ∈ Y, f⁻¹({y &lt; b}) ∈ τ_X dan f⁻¹({y &gt; a}) ∈ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tuliskan kedua keluarga sinar terbuka di Y; (2) Hitung prapeta kedua sinar tersebut di X; (3) Periksa keterbukaannya terhadap τ_X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = R standar dan Y = R × [0, 1] dengan urutan leksikografis; tinjau f(t) = (t, 0). Prapeta sinar {(x, y) : (x, y) &lt; (a, b)} adalah (−∞, a] jika b &gt; 0 dan (−∞, a) jika b = 0. Karena (−∞, a] tidak terbuka di R standar, f tidak kontinu! Latihan: periksa apakah g(t) = (0, t) dari (0, 1) ke [0, 1]² leksikografis kontinu (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi detail topologi urutan berada di Buku 07.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 07 (topologi urutan) dengan kriteria subbasis Buku 09.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira fungsi monoton naik dari R ke ruang urutan selalu kontinu padahal masih bisa melompat di titik batas.</p>

  </details>

  <details>
  <summary><h3>E. Kontinuitas ke ruang dengan topologi awal dari keluarga basis</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bahwa jika τ_Y adalah topologi terkecil yang membuat setiap peta g_α: Y → Z_α kontinu, cukup uji komposisi g_α ∘ f.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami benih sifat universal topologi awal tanpa masuk penuh ke topik topologi induksi di Buku 10.</p>

  <h4>Poin bahasan</h4>
  <p>Subbasis 𝒮 = {g_α⁻¹(W) : W ∈ τ_{Z_α}}; uji (g_α ∘ f)⁻¹(W) = f⁻¹(g_α⁻¹(W)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika 𝒮 = ⋃_α {g_α⁻¹(W) : W ∈ τ_{Z_α}} adalah subbasis τ_Y, maka f: X → Y kontinu ⇔ ∀ α, g_α ∘ f: X → Z_α kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis anggota subbasis Y sebagai g_α⁻¹(W); (2) Gunakan sifat komposisi prapeta f⁻¹(g_α⁻¹(W)) = (g_α ∘ f)⁻¹(W); (3) Terapkan kriteria subbasis (Subbab 5B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada produk Y = Z_1 × Z_2 dengan proyeksi π_1, π_2, subbasisnya adalah π_1⁻¹(W_1) dan π_2⁻¹(W_2), sehingga f: X → Z_1 × Z_2 kontinu ⇔ π_1 ∘ f dan π_2 ∘ f keduanya kontinu! Latihan: verifikasi identitas prapeta untuk fungsi tiga komponen f(t) = (f_1(t), f_2(t), f_3(t)) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi mendalam topologi awal/induksi secara umum menjadi bagian Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan langsung menuju Bab 10 (Sifat Universal Produk).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan hal yang sama berlaku secara dual untuk topologi akhir tanpa membalik arah panah fungsi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kontinuitas Titik demi Titik dan Kriteria Lingkungan</h2></summary>

<p><strong>Catatan:</strong> Bab ini beralih dari definisi global ke definisi lokal di satu titik x_0 ∈ X serta membuktikan bahwa kontinuitas global ekuivalen dengan kontinuitas di setiap titik.</p>

  <details>
  <summary><h3>A. Definisi lingkungan (neighborhood) dan kontinuitas di satu titik</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan lingkungan suatu titik x_0 dan kekontinuan f di x_0 dalam ruang topologi umum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan f kontinu di satu titik x_0 tertentu maupun mendeteksi ketidakkontinuan lokal di x_0.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan lingkungan terbuka vs lingkungan umum (memuat terbuka); syarat ∀ V ∈ 𝒩(f(x_0)), f⁻¹(V) ∈ 𝒩(x_0) atau ∃ U ∈ τ_X dengan x_0 ∈ U dan f(U) ⊆ V.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu di x_0 ∈ X ⇔ ∀ V ∈ τ_Y dengan f(x_0) ∈ V, ∃ U ∈ τ_X dengan x_0 ∈ U dan f(U) ⊆ V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil sebarang terbuka V yang memuat f(x_0); (2) Cari terbuka U yang memuat x_0 sedemikian sehingga f(U) ⊆ V; (3) Untuk gagal di x_0, cukup satu V yang membuat tidak ada U seperti itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f: R → R dengan f(x) = 0 (x ≠ 0) dan f(0) = 1 tidak kontinu di x_0 = 0: ambil V = (1/2, 3/2) yang memuat f(0) = 1; setiap terbuka U memuat 0 mengandung titik x ≠ 0 dengan f(x) = 0 ∉ V. Namun f kontinu di setiap x_0 ≠ 0 karena kita bisa memilih U = (x_0 − |x_0|/2, x_0 + |x_0|/2). Latihan: uji kekontinuan di x_0 = 0 untuk fungsi g(x) = x jika x ∈ Q dan g(x) = 0 jika x ∉ Q (jawaban: kontinu hanya di x_0 = 0!) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Menyelaraskan konvensi lingkungan: di Buku 09 ini kita selalu menyatakan apakah lingkungan itu terbuka atau umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan sudut pandang lokal ke kriteria global di Subbab 6B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa fungsi yang terdefinisi secara bercabang pasti tak kontinu di titik sambungnya.</p>

  </details>

  <details>
  <summary><h3>B. Ekuivalensi kontinu di setiap titik dengan kontinu global</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan teorema fundamental bahwa f kontinu global ⇔ f kontinu di setiap x ∈ X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memanfaatkan ekuivalensi lokal-global untuk memilih strategi pembuktian terpendek pada tiap soal.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti arah (⇒) memilih U = f⁻¹(V); bukti arah (⇐) menulis f⁻¹(V) = ⋃_{x ∈ f⁻¹(V)} U_x yang merupakan gabungan terbuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu global ⇔ ∀ x ∈ X, f kontinu di x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk (⇒), ambil U = f⁻¹(V) yang sudah terbuka dan memuat x; (2) Untuk (⇐), untuk tiap x ∈ f⁻¹(V) pilih U_x terbuka memuat x dengan U_x ⊆ f⁻¹(V), sehingga f⁻¹(V) = ⋃_x U_x terbuka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika f: R → R didefinisikan sebagai f(x) = 1/x untuk x ≠ 0 pada domain X = R \ {0}, di tiap x_0 ≠ 0 kita dapat mengambil δ = min(|x_0|/2, ε x_0²/2) sehingga f kontinu di setiap titik X, maka kontinu global pada X. Latihan: buktikan bahwa pada ruang X dengan topologi diskrit, setiap fungsi kontinu di setiap titiknya (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontinuitas seragam (karena memerlukan metrik/struktur seragam).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar teoretis bagi kontinuitas lokal (Bab 8) dan pembuktian lokal pada produk/kuosien.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan verifikasi bahwa gabungan U_x benar-benar sama dengan f⁻¹(V) (bukan hanya superset).</p>

  </details>

  <details>
  <summary><h3>C. Basis lingkungan lokal dan penyederhanaan uji lokal</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa untuk menguji kontinuitas di x_0, cukup memakai basis lingkungan lokal ℬ_{f(x_0)} di Y dan ℬ_{x_0} di X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mereduksi bukti lokal di titik x_0 ke bola terbuka, selang setengah terbuka, atau lingkungan dasar terkecil.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi basis lingkungan lokal ℬ_x; kriteria ∀ B ∈ ℬ_{f(x_0)}, ∃ A ∈ ℬ_{x_0} sehingga f(A) ⊆ B.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu di x_0 ⇔ ∀ B ∈ ℬ_{f(x_0)}, ∃ A ∈ ℬ_{x_0} dengan f(A) ⊆ B.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan basis lingkungan lokal sederhana di x_0 dan f(x_0); (2) Untuk tiap B ∈ ℬ_{f(x_0)}, konstruksi A ∈ ℬ_{x_0} yang dipetakan ke dalam B; (3) Simpulkan kontinuitas di x_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: (R, τ_l) → (R, τ_l) dengan f(x) = −x, ambil x_0 = 0 dan B = [0, 1) ∈ ℬ_0. Setiap basis lingkungan lokal di 0 adalah [0, δ) untuk δ &gt; 0; pilih x = δ/2 ∈ [0, δ) maka f(x) = −δ/2 ∉ [0, 1)! Jadi f(x) = −x tidak kontinu pada garis Sorgenfrey! Latihan: periksa apakah g(x) = 2x kontinu pada (R, τ_l) → (R, τ_l) (jawaban: ya) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aksioma keterbilangan pertama secara mendalam (milik Rumpun Keterbilangan).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kepekaan kontinuitas terhadap bentuk basis lokal di ruang non-metrik.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek f(x) = x² di titik positif lalu lupa bahwa pada garis Sorgenfrey ia tidak kontinu di x_0 &lt; 0.</p>

  </details>

  <details>
  <summary><h3>D. Kriteria lingkungan dalam bahasa penutup lokal</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan kondisi x_0 ∈ Cl(A) ⇒ f(x_0) ∈ Cl(f(A)) sebagai bentuk lokal dari kriteria penutup Kuratowski.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas di satu titik x_0 memakai argumen titik sentuh x_0 ∈ Cl(A).</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan: f kontinu di x_0 ⇔ (∀ A ⊆ X, x_0 ∈ Cl(A) ⇒ f(x_0) ∈ Cl(f(A))); bukti dua arah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f kontinu di x_0 ⇔ ∀ A ⊆ X, (x_0 ∈ Cl_X(A) ⇒ f(x_0) ∈ Cl_Y(f(A))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇒): ambil terbuka V memuat f(x_0), pilih U memuat x_0 dengan f(U) ⊆ V; karena x_0 ∈ Cl(A), U ∩ A ≠ ∅ ⇒ V ∩ f(A) ≠ ∅; (2) Arah (⇐): kontraposisi dengan A = X \ f⁻¹(V).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R standar, fungsi sgn(x) gagal kontinu di 0 karena untuk A = (0, 1), 0 ∈ Cl(A) = [0, 1], namun sgn(0) = 0 ∉ Cl(sgn(A)) = Cl({1}) = {1}. Latihan: buktikan bahwa jika f kontinu di x_0 dan x_0 ∈ Cl(A), maka f(x_0) ∈ Cl(f(A)) tanpa menyebut bola terbuka (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas limit filter atau jaring umum di subbab ini (diulas ringkas di Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan langsung Bab 4B (penutup global) ke perilaku titik tunggal.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira f(x_0) harus berada di f(A) sendiri, bukan cukup di Cl(f(A)).</p>

  </details>

  <details>
  <summary><h3>E. Kontinuitas barisan: kapan cukup dan kapan gagal?</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa kontinu ⇒ kontinu secara barisan selalu berlaku, tetapi konversinya gagal pada ruang umum yang tidak terbilang pertama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan arah maju kontinuitas barisan dan memberi contoh tandingan arah baliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi kontinu secara barisan (x_n → x ⇒ f(x_n) → f(x)); bukti arah maju berlaku di semua ruang topologi; contoh tandingan topologi kokountabel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontinu ⇒ kontinu barisan di semua ruang topologi; konversi berlaku di ruang terbilang pertama (khususnya ruang metrik).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah maju: ambil terbuka V memuat f(x), pilih U memuat x dengan f(U) ⊆ V; karena x_n → x, ∃ N sehingga x_n ∈ U untuk n ≥ N, maka f(x_n) ∈ V; (2) Contoh tandingan: gunakan ruang di mana barisan konvergen hanya yang akhirnya konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil X = R dengan topologi kokountabel (komplemen terhitung) dan Y = R diskrit. Setiap barisan konvergen di X harus akhirnya konstan (sebab jika x_n ≠ x untuk tak hingga n, komplemen himpunan nilai {x_n : x_n ≠ x} adalah terbuka yang memuat x!). Akibatnya, identitas id: (R, τ_kokountabel) → (R, τ_diskrit) kontinu secara barisan, namun tidak kontinu karena prapeta {0} tidak terbuka di τ_kokountabel! Latihan: periksa apakah ada barisan tak konstan yang konvergen pada R kokountabel (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvergensi jaring (nets) dan filter secara penuh berada di jenjang lanjut / Bab 18 sebagai penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan mahasiswa dari kebiasaan metrik yang berbahaya saat bekerja di ruang topologi umum.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan 'x_n → x ⇒ f(x_n) → f(x)' untuk membuktikan kontinuitas pada ruang non-metrik seperti topologi kokountabel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Fungsi Konstan, Identitas, Inklusi, dan Komposisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membangun perangkat pembangun dasar (building blocks) fungsi kontinu sehingga kontinuitas fungsi kompleks dapat dirakit dari komponen sederhana.</p>

  <details>
  <summary><h3>A. Fungsi konstan selalu kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa untuk sebarang ruang topologi (X, τ_X) dan (Y, τ_Y) serta titik tetap y_0 ∈ Y, peta konstan f(x) = y_0 selalu kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas peta konstan dengan menguji kedua kasus prapeta: y_0 ∈ V dan y_0 ∉ V.</p>

  <h4>Poin bahasan</h4>
  <p>Prapeta f⁻¹(V) = X jika y_0 ∈ V, dan f⁻¹(V) = ∅ jika y_0 ∉ V; keduanya selalu anggota τ_X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f(x) = y_0 untuk semua x ∈ X, maka ∀ V ∈ τ_Y, f⁻¹(V) ∈ {∅, X} ⊆ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil V ∈ τ_Y; (2) Kasus 1: y_0 ∈ V ⇒ f⁻¹(V) = X ∈ τ_X; (3) Kasus 2: y_0 ∉ V ⇒ f⁻¹(V) = ∅ ∈ τ_X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bahkan ketika X ber-topologi tak diskrit dan Y ber-topologi diskrit (kombinasi paling 'sulit' bagi kontinuitas), fungsi konstan f(x) = 42 tetap kontinu! Latihan: tentukan semua fungsi kontinu dari R tak diskrit ke R standar (jawaban: hanya fungsi konstan) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi peta homotopik konstan (nullhomotopic).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kasus dasar dalam pembuktian lema penempelan dan peta produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa peta konstan menjadi tidak kontinu jika kodomain diberi topologi diskrit.</p>

  </details>

  <details>
  <summary><h3>B. Peta identitas dan peta inklusi subruang</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan kontinuitas peta identitas id_X: X → X dan peta inklusi i: A ↪ X untuk setiap subruang A ⊆ X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memakai peta inklusi untuk menyimpulkan kontinuitas pembatasan fungsi f|_A = f ∘ i.</p>

  <h4>Poin bahasan</h4>
  <p>Prapeta id_X⁻¹(V) = V; prapeta i⁻¹(V) = V ∩ A ∈ τ_A; perbedaan dengan identitas antara dua topologi berbeda pada himpunan yang sama.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang (A, τ_A) dari (X, τ_X), i: A → X dengan i(a) = a memenuhi i⁻¹(V) = V ∩ A ∈ τ_A untuk setiap V ∈ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil V ∈ τ_X; (2) Tulis i⁻¹(V) = {a ∈ A : a ∈ V} = A ∩ V; (3) Menurut definisi topologi subruang, A ∩ V ∈ τ_A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil A = [0, 1] sebagai subruang R standar, maka i: [0, 1] ↪ R kontinu. Namun bila A diberi topologi diskrit yang lebih halus, inklusi tetap kontinu; jika A diberi topologi tak diskrit, inklusi tidak lagi kontinu (sebab i⁻¹((−1/2, 1/2)) = [0, 1/2) bukan tak diskrit). Latihan: verifikasi kontinuitas inklusi i: S¹ ↪ R² (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyematan (embedding) sebagai topik penuh (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi pembatasan fungsi kontinu di Bab 8A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan peta inklusi subruang dengan fungsi yang selalu terbuka (pada [0, 1] ↪ R, i([0, 1]) = [0, 1] tidak terbuka di R).</p>

  </details>

  <details>
  <summary><h3>C. Teorema komposisi fungsi kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika f: X → Y dan g: Y → Z keduanya kontinu, maka komposisi g ∘ f: X → Z kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan teorema komposisi memakai kriteria terbuka maupun kriteria tertutup dan menggunakannya untuk fungsi majemuk.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas (g ∘ f)⁻¹(W) = f⁻¹(g⁻¹(W)); aplikasi berantai pada 3 atau lebih fungsi kontinu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y dan g: Y → Z kontinu, maka ∀ W ∈ τ_Z, (g ∘ f)⁻¹(W) = f⁻¹(g⁻¹(W)) ∈ τ_X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil terbuka W ∈ τ_Z; (2) Karena g kontinu, g⁻¹(W) ∈ τ_Y; (3) Karena f kontinu, f⁻¹(g⁻¹(W)) ∈ τ_X; (4) Gunakan identitas (g ∘ f)⁻¹(W) = f⁻¹(g⁻¹(W)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan h(x) = sin(x² + 1) kontinu dari R ke R, uraikan menjadi h = g ∘ f dengan f(x) = x² + 1 dan g(u) = sin(u); keduanya kontinu sehingga h kontinu tanpa perlu ε-δ ulang! Latihan: buktikan teorema komposisi dalam versi lokal: jika f kontinu di x_0 dan g kontinu di f(x_0), maka g ∘ f kontinu di x_0 (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas komposisi fungsi multivariabel terdiferensialkan (aturan rantai kalkulus).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung semua pembuktian konstruktif di Bab 8, 9, 10, dan 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis urutan prapeta komposisi secara terbalik menjadi g⁻¹(f⁻¹(W)) alih-alih f⁻¹(g⁻¹(W)).</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dengan satu faktor tidak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Menelaah apakah g ∘ f dapat kontinu meskipun f atau g tidak kontinu, untuk mencegah kesalahan deduksi balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memberikan contoh tandingan bahwa kekontinuan g ∘ f tidak menjamin kekontinuan f maupun g.</p>

  <h4>Poin bahasan</h4>
  <p>Tiga kasus: (1) f tak kontinu, g kontinu; (2) f kontinu, g tak kontinu; (3) keduanya tak kontinu namun g ∘ f kontinu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum: (g ∘ f kontinu) ⇏ (f kontinu ∧ g kontinu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan fungsi konstan atau fungsi periodik/nilai mutlak untuk menyerap lompatan; (2) Tunjukkan secara eksplisit di titik mana faktornya gagal kontinu sedangkan komposisinya tetap kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f(x) = 1 (x ≥ 0) dan f(x) = −1 (x &lt; 0) (tidak kontinu di 0), serta g(u) = |u| (kontinu). Maka (g ∘ f)(x) = 1 konstan (kontinu di mana-mana!). Untuk kasus sebaliknya, ambil f(x) = 0 konstan dan g tak kontinu di 1: g ∘ f konstan sehingga kontinu. Latihan: cari f, g keduanya tak kontinu di 0 dengan g ∘ f = id_R (petunjuk: f(x) = g(x) = x untuk x ≠ 0, dan tukar nilai di 0 dan 1) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas klasifikasi semua pembatalan kiri/kanan pada kategori Top.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih ketajaman logika kontraposisi pada latihan Bab 14 dan Bab 18 (Munkres, 2000).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'karena g ∘ f dan g kontinu, pasti f kontinu' — ini salah kecuali g adalah penyematan (Buku 10).</p>

  </details>

  <details>
  <summary><h3>E. Kontinuitas koordinat, jumlah, dan hasil kali pada R</h3></summary>

  <p><strong>Catatan:</strong> Merangkai sifat kontinu fungsi ke R (f, g: X → R) menggunakan komposisi dengan peta (x) ↦ (f(x), g(x)) dan operasi aljabar di R² → R.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas f + g, f · g, dan f / g (untuk g ≠ 0) pada domain ruang topologi umum X.</p>

  <h4>Poin bahasan</h4>
  <p>Peta dasar s(u, v) = u + v, p(u, v) = uv dari R² → R kontinu; skema komposisi f + g = s ∘ (f, g).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f, g: X → R kontinu, maka f + g, c·f, f·g kontinu, dan f/g kontinu pada {x ∈ X : g(x) ≠ 0}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Rakit peta F(x) = (f(x), g(x)): X → R² (kontinu lewat Bab 10); (2) Komposisikan dengan operasi kontinu s, p, atau d: R × (R \ {0}) → R; (3) Gunakan teorema komposisi (Subbab 7C).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap fungsi polinomial p(x) = a_n x^n + … + a_0 kontinu di R karena disusun dari fungsi konstan, identitas, penjumlahan, dan perkalian. Fungsi rasional p(x)/q(x) kontinu pada R \ {x : q(x) = 0}. Latihan: buktikan bahwa jika f: X → R kontinu, maka {x ∈ X : f(x) ≠ 0} terbuka di X (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti penuh kontinuitas s(u, v) = u + v dan p(u, v) = uv di R² merujuk ke hasil standar analisis/kalkulus.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keterpaduan Bab 7 (komposisi) dengan Bab 10 (peta ke produk).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecualikan titik nol penyebut {x : g(x) = 0} saat menyatakan kontinuitas f/g.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pembatasan Domain, Perluasan Kodomain, dan Kontinuitas Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perilaku kontinuitas ketika domain dipersempit ke subruang, kodomain diperluas atau dipersempit, dan ketika domain ditutupi oleh himpunan terbuka.</p>

  <details>
  <summary><h3>A. Pembatasan domain (restriction) ke subruang</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika f: X → Y kontinu dan A ⊆ X adalah subruang, maka pembatasan f|_A: A → Y selalu kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas f|_A sebagai komposisi f ∘ i dan memberi contoh saat f|_A kontinu tetapi f tidak kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Notasi f|_A = f ∘ i; bukti langsung (f|_A)⁻¹(V) = A ∩ f⁻¹(V); ketidakberlakuan arah balik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y kontinu dan A ⊆ X dengan topologi subruang, maka f|_A: A → Y kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis f|_A = f ∘ i di mana i: A ↪ X adalah inklusi; (2) Karena i kontinu (Bab 7B) dan f kontinu, komposisinya kontinu; (3) Untuk arah balik, uji contoh di mana A terlalu kasar atau terlalu tipis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil fungsi Dirichlet f: R → R (f(x) = 1 untuk x ∈ Q, 0 untuk x ∉ Q) yang tak kontinu di mana pun di R. Namun pembatasannya f|_Q: Q → R konstan 1 (kontinu!) dan f|_{R\Q}: R\Q → R konstan 0 (kontinu!). Latihan: buktikan bahwa jika f: R → R kontinu pada A = [0, 1] dan B = (1, 2], f belum tentu kontinu di R (contoh: fungsi lompat di 1) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema perluasan Tietze (memerlukan ruang normal).</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi Lema Penempelan (Bab 9) dan pembatasan kodomain (Subbab 8B).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan f kontinu di X hanya karena f|_A kontinu untuk beberapa subruang A yang menutupi X.</p>

  </details>

  <details>
  <summary><h3>B. Pembatasan dan perluasan kodomain (range)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa bila f: X → Y kontinu dan f(X) ⊆ Z ⊆ Y (subruang), maka f sebagai peta X → Z kontinu, begitu pula perluasan ke ruang induk Y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengganti kodomain menjadi citra f(X) atau superset Y tanpa kehilangan kontinuitas.</p>

  <h4>Poin bahasan</h4>
  <p>Peta tercoret f': X → Z dengan Z ⊆ Y subruang; rumus (f')⁻¹(V ∩ Z) = f⁻¹(V); hubungan dengan inklusi j: Z ↪ Y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk subruang Z ⊆ Y dengan f(X) ⊆ Z: f: X → Y kontinu ⇔ f: X → Z kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇐): komposisikan f: X → Z dengan inklusi j: Z ↪ Y; (2) Arah (⇒): ambil terbuka relatif W = V ∩ Z di Z, maka prapeta oleh f: X → Z adalah f⁻¹(V) karena f(X) ⊆ Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta f: R → R² dengan f(t) = (cos t, sin t) memiliki citra S¹ ⊂ R². Karena f: R → R² kontinu, kita langsung memperoleh peta f: R → S¹ kontinu dengan kodomain subruang S¹. Latihan: jelaskan mengapa hal ini penting sebelum mendefinisikan peta penutup p: R → S¹ di Bab 17 (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat penyematan atau topologi induksi di kodomain (Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Sering dipakai pada kajian kasus lingkaran S¹ di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyimpulkan hal yang sama bila Z tidak diberi topologi subruang dari Y.</p>

  </details>

  <details>
  <summary><h3>C. Formulasi lokal kontinuitas dengan liputan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika X = ⋃_α U_α dengan setiap U_α terbuka di X dan setiap pembatasan f|_{U_α}: U_α → Y kontinu, maka f: X → Y kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas global dengan memecah domain menjadi liputan terbuka yang lebih sederhana.</p>

  <h4>Poin bahasan</h4>
  <p>Liputan terbuka {U_α}; identitas f⁻¹(V) = ⋃_α (f|_{U_α})⁻¹(V); fakta himpunan terbuka di terbuka tetap terbuka di X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika {U_α} liputan terbuka X dan ∀ α, f|_{U_α}: U_α → Y kontinu, maka f: X → Y kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil terbuka V ∈ τ_Y; (2) Untuk tiap α, (f|_{U_α})⁻¹(V) = U_α ∩ f⁻¹(V) terbuka di U_α, dan karena U_α terbuka di X maka ia juga terbuka di X; (3) Gabungkan atas semua α untuk memperoleh f⁻¹(V) ∈ τ_X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = 1/x pada X = R \ {0} kontinu karena X = (−∞, 0) ∪ (0, ∞) adalah gabungan dua terbuka, dan pada masing-masing selang terbuka f kontinu. Perhatikan liputan ini boleh tak hingga! Latihan: berikan contoh liputan tertutup tak hingga {F_n} di mana f|_{F_n} kontinu semua tetapi f tidak kontinu (petunjuk: {x} tertutup di R, dan setiap f|_{{x}} kontinu!) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas partisi kesatuan (partition of unity).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kontras langsung terhadap Lema Penempelan (liputan tertutup hingga) di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa syarat liputan terbuka ini membutuhkan sifat transitif 'terbuka dalam terbuka adalah terbuka', sehingga gagal jika diganti dengan liputan tertutup tak hingga.</p>

  </details>

  <details>
  <summary><h3>D. Masalah perluasan fungsi kontinu dari subruang rapat</h3></summary>

  <p><strong>Catatan:</strong> Menjelaskan secara awal mengapa suatu fungsi kontinu pada subruang A ⊂ X belum tentu dapat diperluas ke X, dan syarat apa yang diperlukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan kasus yang dapat diperluas dari kasus yang meledak atau berosilasi di batas.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi perluasan f̃ dengan f̃|_A = f; contoh g(x) = 1/x pada (0, 1] dan h(x) = sin(1/x) pada (0, 1] yang gagal diperluas ke [0, 1].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perluasan kontinu f̃: X → Y memenuhi f̃|_A = f dan f̃ kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uji limit saat mendekati titik batas x_0 ∈ Cl(A) \ A; (2) Jika ada dua barisan atau arah mendekat dengan limit berbeda, perluasan tidak ada; (3) Bila ada, periksa apakah nilai batas cocok dengan topologi Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi h(x) = sin(1/x) kontinu pada (0, 1], tetapi tidak memiliki perluasan kontinu ke [0, 1] karena barisan x_n = 1/(2nπ + π/2) → 0 memberi h(x_n) = 1 sementara y_n = 1/(2nπ) → 0 memberi h(y_n) = 0. Latihan: tunjukkan f(x) = x sin(1/x) pada (0, 1] dapat diperluas secara kontinu ke [0, 1] dengan f̃(0) = 0 (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema perluasan Tietze atau Lavrentiev.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari teorema ketunggalan perluasan pada ruang Hausdorff di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap fungsi kontinu terbatas pada (0, 1] pasti dapat diperluas ke [0, 1].</p>

  </details>

  <details>
  <summary><h3>E. Kriteria liputan tertutup lokal hingga (pengantar)</h3></summary>

  <p><strong>Catatan:</strong> Menunjukkan bahwa syarat liputan tertutup pada Subbab 8C dapat diperluas dari jumlah hingga menjadi keluarga tertutup lokal hingga (locally finite).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengenali definisi keluarga lokal hingga dan menguji syaratnya pada garis real.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi keluarga lokal hingga; bukti memakai sifat bahwa gabungan keluarga tertutup lokal hingga selalu tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika {F_α} keluarga tertutup lokal hingga dengan X = ⋃_α F_α dan tiap f|_{F_α} kontinu, maka f kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil tertutup C ⊆ Y; (2) Tulis f⁻¹(C) = ⋃_α (F_α ∩ f⁻¹(C)); (3) Karena F_α ∩ f⁻¹(C) ⊆ F_α dan {F_α} lokal hingga, keluarga ini juga lokal hingga; (4) Gabungan keluarga tertutup lokal hingga bersifat tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R standar, keluarga F_n = [n, n+1] untuk n ∈ Z adalah liputan tertutup lokal hingga (setiap x ∈ R punya lingkungan (x − 1/2, x + 1/2) yang memotong paling banyak dua selang). Karena fungsi gergaji kontinu di setiap [n, n+1] dan cocok di tiap bilangan bulat, ia kontinu di seluruh R! Latihan: tunjukkan bahwa keluarga {{x} : x ∈ R} bukan lokal hingga di R standar (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi penuh parakompakan dan lemma penyempurnaan berada di tingkat lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8C dengan Lema Penempelan hingga di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap liputan tertutup terhitung bersifat lokal hingga (contoh tandingan: {0} ∪ {1/n : n ∈ N} di R).</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Lema Penempelan (Pasting Lemma) dan Konstruksi Sepotong-Sepotong</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Lema Penempelan secara lengkap: bukti, syarat kecocokan pada irisan, perluasan ke n himpunan, serta aplikasi fungsi sepotong-sepotong.</p>

  <details>
  <summary><h3>A. Pernyataan dan bukti Lema Penempelan untuk dua tertutup</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan Lema Penempelan: bila X = A ∪ B dengan A, B tertutup, f: A → Y dan g: B → Y kontinu, serta f(x) = g(x) pada A ∩ B, maka h kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menuliskan bukti lengkap Lema Penempelan memakai kriteria himpunan tertutup.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi fungsi tempelan h; kecocokan well-defined pada A ∩ B; bukti h⁻¹(F) = f⁻¹(F) ∪ g⁻¹(F) tertutup di X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X = A ∪ B (A, B tertutup di X), f|_A dan g|_B kontinu, ∀ x ∈ A ∩ B berlaku f(x) = g(x) ⇒ h: X → Y kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa A dan B tertutup di X serta A ∪ B = X; (2) Periksa f(x) = g(x) untuk setiap x ∈ A ∩ B; (3) Ambil sebarang tertutup F di Y; (4) Tunjukkan h⁻¹(F) = f⁻¹(F) ∪ g⁻¹(F), masing-masing tertutup di A/B lalu tertutup di X karena A, B tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada X = R, ambil A = (−∞, 0] dan B = [0, ∞), keduanya tertutup. Fungsi nilai mutlak |x| dibentuk dari f(x) = −x di A dan g(x) = x di B; di A ∩ B = {0}, f(0) = 0 = g(0). Menurut Lema Penempelan, |x| kontinu! Latihan: buktikan kontinuitas h(x) = x² untuk x ≤ 1 dan h(x) = 2x − 1 untuk x ≥ 1 (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penempelan ruang kuosien (itu wilayah Bab 11 dan Buku 08).</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama untuk mengonstruksi lintasan (paths) di topologi aljabar dan kajian kasus S¹ di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai lema pada A = (−∞, 0) dan B = [0, ∞) padahal A tidak tertutup (dan akibatnya fungsi lompat lolos jika lupa cek).</p>

  </details>

  <details>
  <summary><h3>B. Versi dua himpunan terbuka dan perbandingannya</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan versi terbuka Lema Penempelan (A, B terbuka di X) dan membandingkannya secara tajam dengan versi tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memilih versi terbuka atau tertutup sesuai bentuk domain potongan yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <p>Kontras A ∩ B tertutup vs terbuka; kapan versi terbuka lebih praktis (misal domain terpecah tanpa titik batas bersama).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika X = A ∪ B dengan A, B terbuka di X, f: A → Y dan g: B → Y kontinu serta cocok di A ∩ B, maka h: X → Y kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cek A, B terbuka di X; (2) Cek kecocokan f = g di A ∩ B (sering kali A ∩ B = ∅ pada ruang tak terhubung); (3) Ambil terbuka V ∈ τ_Y, tulis h⁻¹(V) = f⁻¹(V) ∪ g⁻¹(V) sebagai gabungan dua himpunan terbuka di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X = (−∞, 0) ∪ (0, ∞), maka A dan B terbuka serta saling lepas (A ∩ B = ∅). Fungsi h(x) = 0 untuk x &lt; 0 dan h(x) = 1 untuk x &gt; 0 kontinu di X meski nilainya 'meloncat'! Latihan: mengapa versi terbuka tidak langsung membuktikan kontinuitas |x| di R? (Sebab (−∞, 0) dan (0, ∞) tidak mencakup 0.) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori konektivitas penuh (milik Rumpun Keterhubungan).</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan Bab 8C (liputan terbuka) dengan Bab 9A (liputan tertutup).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jika f cocok dengan g di satu titik batas saja pada dua himpunan yang bukan keduanya tertutup dan bukan keduanya terbuka, lema tetap berlaku.</p>

  </details>

  <details>
  <summary><h3>C. Induksi Lema Penempelan untuk n himpunan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Memperluas Lema Penempelan dengan induksi matematika untuk X = A_1 ∪ A_2 ∪ … ∪ A_n dengan setiap A_i tertutup di X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan Lema Penempelan hingga pada fungsi sepotong-sepotong dengan 3 atau lebih cabang.</p>

  <h4>Poin bahasan</h4>
  <p>Basis n = 2; langkah induksi B = A_1 ∪ … ∪ A_{n-1} tertutup; syarat kecocokan berpasangan pada setiap irisan A_i ∩ A_j.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X = ⋃_{i=1}^{n} A_i (A_i tertutup), f_i: A_i → Y kontinu, ∀ i, j dan x ∈ A_i ∩ A_j berlaku f_i(x) = f_j(x) ⇒ h kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa jumlah potongan n berhingga dan setiap A_i tertutup di X; (2) Periksa kecocokan f_i = f_j pada semua irisan tak kosong A_i ∩ A_j; (3) Terapkan Lema Penempelan n − 1 kali.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi trapesium pada [0, 3]: h(t) = t untuk [0, 1], h(t) = 1 untuk [1, 2], h(t) = 3 − t untuk [2, 3]. Ketiga selang tertutup, kecocokan di t = 1 (1 = 1) dan t = 2 (1 = 1), maka h kontinu! Latihan: rancang fungsi kontinu segitiga pada [0, 4] dengan puncak 2 di t = 2 dan buktikan kontinuitasnya dengan induksi (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada jumlah berhingga n; versi tak hingga lokal hingga sudah di Bab 8E.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk membangun peta melingkar dari gabungan busur tertutup pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan pengecekan irisan A_1 ∩ A_3 ketika ada 3 potongan yang tidak berurutan linear.</p>

  </details>

  <details>
  <summary><h3>D. Contoh tandingan saat syarat tertutup atau kecocokan dilanggar</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan koleksi contoh tandingan tajam yang memperlihatkan mengapa setiap hipotesis dalam Lema Penempelan mutlak diperlukan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mendiagnosis dengan cepat hipotesis mana yang gagal pada suatu fungsi sepotong-sepotong.</p>

  <h4>Poin bahasan</h4>
  <p>Pelanggaran (1) satu tertutup, satu terbuka; (2) tak terhingga tertutup; (3) tidak cocok di titik irisan; (4) satu titik tak terliput.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat syarat Lema Penempelan (liputan, tertutup, kontinu di potongan, cocok di irisan) tidak boleh dihilangkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa keempat syarat secara berurutan sebagai checklist; (2) Untuk tiap pelanggaran, bangun contoh tandingan sederhana di R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (1): A = (−∞, 0) (terbuka) dan B = [0, ∞) (tertutup) dengan f(x) = 0, g(x) = 1; keduanya kontinu di domain masing-masing tetapi h gagal kontinu di 0. Contoh (2): A_n = [1/(n+1), 1/n] dan A_0 = {0} (tak hingga tertutup, tidak lokal hingga); h(x) = 1 pada x &gt; 0 dan h(0) = 0 gagal kontinu di 0. Latihan: cari contoh tandingan bila A dan B keduanya tidak tertutup dan tidak terbuka di R (petunjuk: A = Q, B = R \ Q) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi Weierstrass atau patologi analisis real.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kepekaan deduktif mahasiswa sebelum masuk ke produk dan kuosien.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima bukti 'kontinu di kiri dan kanan' tanpa mengecek apakah batas kiri = batas kanan = nilai di titik sambung.</p>

  </details>

  <details>
  <summary><h3>E. Lema Penempelan pada lintasan dan loop di ruang produk/bidang</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan Lema Penempelan untuk menggabungkan dua lintasan kontinu α, β: [0, 1] → X menjadi lintasan konkatenasi α * β.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mendefinisikan konkatenasi lintasan α * β dan membuktikan kontinuitasnya di ruang topologi X sebarang.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi α * β dengan α(1) = β(0); domain [0, 1/2] ∪ [1/2, 1]; komposisi dengan peta skala linear t ↦ 2t dan t ↦ 2t − 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>(α * β)(t) = α(2t) untuk t ∈ [0, 1/2], dan β(2t − 1) untuk t ∈ [1/2, 1] (syarat α(1) = β(0)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Verifikasi kedua fungsi komponen kontinu melalui komposisi dengan penskalaan linear; (2) Cek kecocokan di t = 1/2: α(2·1/2) = α(1) = β(0) = β(2·1/2 − 1); (3) Terapkan Lema Penempelan karena [0, 1/2] dan [1/2, 1] tertutup di [0, 1].</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R², ambil α(t) = (t, 0) dan β(t) = (1, t). Di t = 1/2, α(1) = (1, 0) = β(0), sehingga konkatenasi (α * β): [0, 1] → R² adalah lintasan kontinu berbentuk sudut L! Latihan: buktikan bahwa lintasan terbalik ᾱ(t) = α(1 − t) kontinu di X sebarang (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas homotopi lintasan atau grup fundamental π_1 (milik Rumpun Homotopi).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung yang menunjukkan kegunaan praktis Lema Penempelan dalam topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mensyaratkan titik akhir lintasan pertama sama dengan titik awal lintasan kedua (α(1) = β(0)).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Kontinuitas ke Ruang Produk dan Sifat Universal Produk</h2></summary>

<p><strong>Catatan:</strong> Bab ini membuktikan sifat universal topologi produk dan mengontraskannya dengan kegagalan sifat serupa pada topologi kotak (box topology) untuk produk tak hingga.</p>

  <details>
  <summary><h3>A. Kontinuitas peta proyeksi π_α: ∏ X_α → X_α</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap peta proyeksi koordinat π_α selalu kontinu terhadap topologi produk maupun topologi kotak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas proyeksi π_α dan menjelaskan mengapa proyeksi selalu merupakan peta terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi proyeksi π_α; prapeta π_α⁻¹(U_α) sebagai elemen subbasis topologi produk; keterbukaan π_α(∏ U_β) = U_α.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>π_α: ∏_{β ∈ J} X_β → X_α, π_α((x_β)) = x_α. Untuk U_α ∈ τ_{X_α}, π_α⁻¹(U_α) = ∏_{β} W_β dengan W_α = U_α dan W_β = X_β (β ≠ α).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil terbuka U_α ∈ τ_{X_α}; (2) Tuliskan π_α⁻¹(U_α) sebagai hasil kali semua X_β kecuali faktor ke-α diganti U_α; (3) Karena hanya satu faktor yang bukan seluruh ruang, π_α⁻¹(U_α) terbuka di topologi produk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R × R = R², π_1⁻¹((a, b)) = (a, b) × R berupa pita vertikal terbuka, dan π_2⁻¹((c, d)) = R × (c, d) berupa pita horizontal terbuka. Namun proyeksi π_1 tidak selalu tertutup: untuk himpunan tertutup F = {(x, y) ∈ R² : xy = 1}, π_1(F) = R \ {0} tidak tertutup! Latihan: tunjukkan bahwa π_1: R² → R adalah peta terbuka (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi dasar topologi produk berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi sifat universal produk pada Subbab 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa peta proyeksi π_1 selalu merupakan peta tertutup seperti halnya peta terbuka.</p>

  </details>

  <details>
  <summary><h3>B. Sifat universal produk hingga: f = (f_1, …, f_n)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa peta f: Z → X_1 × … × X_n kontinu jika dan hanya jika setiap fungsi komponen f_i = π_i ∘ f: Z → X_i kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji kontinuitas peta bernilai vektor/pasangan berurutan hanya dengan memeriksa komponennya satu per satu.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti arah (⇒) memakai komposisi π_i ∘ f; bukti arah (⇐) memakai basis kotak U_1 × … × U_n dan f⁻¹(U_1 × … × U_n) = ⋂ f_i⁻¹(U_i).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f = (f_1, …, f_n): Z → ∏_{i=1}^{n} X_i kontinu ⇔ ∀ i ∈ {1, …, n}, f_i: Z → X_i kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇒): f_i = π_i ∘ f adalah komposisi dua peta kontinu; (2) Arah (⇐): untuk sebarang elemen basis B = U_1 × … × U_n, hitung f⁻¹(B) = f_1⁻¹(U_1) ∩ … ∩ f_n⁻¹(U_n), yang merupakan irisan hingga himpunan terbuka di Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta heliks h: R → R³ dengan h(t) = (cos t, sin t, t) langsung terbukti kontinu karena cos t, sin t, dan t masing-masing kontinu dari R ke R. Demikian pula peta diagonal Δ: X → X × X dengan Δ(x) = (x, x) kontinu di setiap ruang topologi X. Latihan: buktikan bahwa f(x) = (x², 1/(1+x²)) dari R ke R² kontinu (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas hasil kali kategori umum di luar kategori Top.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk membuktikan kontinuitas peta penjumlahan/perkalian (Bab 7E) dan kajian S¹ × S¹ (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa bukti ini bergantung pada irisan *hingga* untuk topologi kotak.</p>

  </details>

  <details>
  <summary><h3>C. Sifat universal produk tak hingga vs kegagalan topologi kotak</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sifat universal tetap berlaku untuk produk tak hingga ber-topologi produk, namun gagal pada topologi kotak melalui contoh diagonal f(t) = (t, t, t, …).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan mengapa topologi produk (bukan kotak) adalah pilihan baku untuk produk tak hingga.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti topologi produk memakai subbasis π_α⁻¹(U_α); contoh tandingan topologi kotak f: R → R^ω, f(t) = (t, t, …).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam topologi produk: f: Z → ∏_{α ∈ J} X_α kontinu ⇔ ∀ α ∈ J, f_α = π_α ∘ f kontinu. Dalam topologi kotak, implikasi (⇐) gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk topologi produk, terapkan kriteria subbasis (Bab 5B) pada 𝒮 = {π_α⁻¹(U_α)}; (2) Untuk topologi kotak, ambil U = ∏_{n=1}^{∞} (−1/n, 1/n) yang terbuka di kotak, lalu hitung f⁻¹(U) = ⋂ (−1/n, 1/n) = {0} yang tidak terbuka di R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: R → R^ω dengan f(t) = (t, t, t, …), setiap komponen f_n(t) = t kontinu. Di topologi produk, f kontinu. Namun di topologi kotak, B = ∏_{n=1}^{∞} (−1/n, 1/n) terbuka memuat f(0), tetapi f⁻¹(B) = {0} tidak terbuka di R standar! Latihan: uji juga kontinuitas g(t) = (t, 2t, 3t, …) pada kedua topologi (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Tychonoff (milik Rumpun Kekompakan).</p>

  <h4>Keterkaitan</h4>
  <p>Alasan utama mengapa sifat universal dipelajari bersama kriteria subbasis Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan irisan tak hingga himpunan terbuka tetap terbuka saat bekerja di topologi kotak.</p>

  </details>

  <details>
  <summary><h3>D. Kontinuitas hasil kali peta f × g: X × Y → Z × W</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika f: X → Z dan g: Y → W kontinu, maka peta produk (f × g)(x, y) = (f(x), g(y)) kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menggunakan sifat universal produk untuk membuktikan kontinuitas peta produk dan mengaitkannya dengan irisan koordinat.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi f × g; uraian komponen π_1 ∘ (f × g) = f ∘ π_1^X dan π_2 ∘ (f × g) = g ∘ π_2^Y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Z, g: Y → W kontinu ⇒ (f × g): X × Y → Z × W kontinu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis komponen pertama sebagai f ∘ π_X (komposisi dua peta kontinu); (2) Tulis komponen kedua sebagai g ∘ π_Y (komposisi dua peta kontinu); (3) Terapkan sifat universal produk (Subbab 10B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil f: R → S¹, f(t) = (cos t, sin t) dan g: R → S¹, g(s) = (cos s, sin s). Maka peta produk (f × g): R × R → S¹ × S¹ kontinu, membungkus bidang R² ke permukaan torus! Latihan: buktikan bahwa jika f × g kontinu dan Y ≠ ∅, maka f kontinu (petunjuk: batasi ke irisan X × {y_0}) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat homeomorfik hasil kali peta (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 10 ke kajian kasus torus pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa jika f × g kontinu pada X × ∅, maka f tetap dapat disimpulkan kontinu (padahal X × ∅ = ∅!).</p>

  </details>

  <details>
  <summary><h3>E. Kontinuitas terpisah vs kontinuitas bersama pada X × Y</h3></summary>

  <p><strong>Catatan:</strong> Membedakan kontinuitas bersama f: X × Y → Z dari kontinuitas terpisah (x ↦ f(x, y_0) dan y ↦ f(x_0, y) kontinu untuk tiap titik tetap).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa kontinuitas bersama ⇒ kontinuitas terpisah, serta menyusun contoh tandingan arah sebaliknya.</p>

  <h4>Poin bahasan</h4>
  <p>Peta irisan i_{y_0}(x) = (x, y_0); bukti arah maju via komposisi; contoh tandingan f(x, y) = xy/(x² + y²) (0 di asal).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontinu bersama ⇒ kontinu terpisah; konversi (kontinu terpisah ⇒ kontinu bersama) tidak berlaku secara umum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah maju: x ↦ f(x, y_0) adalah komposisi f ∘ i_{y_0} di mana i_{y_0}(x) = (x, y_0) kontinu oleh sifat universal produk; (2) Arah balik: uji di sepanjang garis y = mx yang menuju titik (0, 0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f: R² → R dengan f(x, y) = xy/(x² + y²) untuk (x, y) ≠ (0, 0) dan f(0, 0) = 0 kontinu terhadap x saja (untuk y tetap) dan terhadap y saja (untuk x tetap). Namun di sepanjang garis y = x, f(x, x) = 1/2 ≠ 0, sehingga f tidak kontinu bersama di (0, 0)! Latihan: buktikan kontinuitas terpisah dan ketidakkontinuan bersama untuk g(x, y) = x²y/(x⁴ + y²) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Kontinuitas Bersama Namioka.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman tajam tentang topologi produk di R² dan X × Y.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengecek f(x, 0) dan f(0, y) lalu langsung menyimpulkan f(x, y) kontinu di (0, 0).</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kontinuitas dari Ruang Kuosien dan Sifat Universal Kuosien</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas dualitas topologi kuosien: bagaimana kontinuitas suatu peta turun (descends) ke ruang kuosien melalui peta proyeksi kanonik q: X → X/~.</p>

  <details>
  <summary><h3>A. Peta kuosien q: X → Y dan karakterisasi himpunan terbuka</h3></summary>

  <p><strong>Catatan:</strong> Mengingat kembali definisi peta kuosien surjektif q: X → Y (U terbuka di Y ⇔ q⁻¹(U) terbuka di X) dan membedakannya dari peta surjektif kontinu biasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah suatu peta surjektif kontinu merupakan peta kuosien dengan memeriksa syarat saturasi terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi peta kuosien; syarat U ∈ τ_Y ⇔ q⁻¹(U) ∈ τ_X; syarat tertutup F tertutup di Y ⇔ q⁻¹(F) tertutup di X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>q: X → Y surjektif adalah peta kuosien ⇔ (∀ U ⊆ Y, U ∈ τ_Y ⇔ q⁻¹(U) ∈ τ_X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan q surjektif dan kontinu (U ∈ τ_Y ⇒ q⁻¹(U) ∈ τ_X); (2) Uji arah balik: ambil U ⊆ Y dengan q⁻¹(U) terbuka di X, lalu buktikan U terbuka di Y (sering kali cukup tunjukkan q peta terbuka atau tertutup).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta q: [0, 1] → S¹ dengan q(t) = (cos 2πt, sin 2πt) adalah peta kuosien (surjektif, kontinu, tertutup). Sebaliknya, peta q': [0, 1) → S¹ dengan rumus yang sama surjektif dan kontinu, namun BUKAN peta kuosien karena q'⁻¹(q'([0, 1/2))) = [0, 1/2) terbuka di [0, 1), padahal q'([0, 1/2)) tidak terbuka di S¹! Latihan: periksa apakah proyeksi π_1: R² → R adalah peta kuosien (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstruksi relasi ekuivalensi dan topologi kuosien umum berada di Buku 08.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar sifat universal kuosien di Subbab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa setiap peta kontinu surjektif otomatis adalah peta kuosien.</p>

  </details>

  <details>
  <summary><h3>B. Sifat universal ruang kuosien (passing to the quotient)</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan sifat universal: bila q: X → Y adalah peta kuosien dan f: X → Z kontinu serta konstan pada setiap serat q⁻¹(y), maka peta terinduksi f̃: Y → Z tunggal dan kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas peta dari ruang kuosien f̃: X/~ → Z cukup dengan memeriksa kontinuitas f: X → Z dan kecocokan pada kelas ekuivalensi.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi serat q⁻¹(y); ketunggalan f̃ dengan f̃ ∘ q = f; bukti kontinuitas f̃⁻¹(W) terbuka ⇔ q⁻¹(f̃⁻¹(W)) = f⁻¹(W) terbuka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>q: X → Y kuosien, f: X → Z kontinu, (q(x_1) = q(x_2) ⇒ f(x_1) = f(x_2)) ⇒ ∃! f̃: Y → Z kontinu dengan f̃ ∘ q = f.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Definisikan f̃(y) = f(x) untuk suatu x ∈ q⁻¹(y); (2) Buktikan f̃ well-defined (memakai syarat konstan pada serat); (3) Ambil terbuka W ∈ τ_Z; (4) Gunakan q⁻¹(f̃⁻¹(W)) = f⁻¹(W) ∈ τ_X dan sifat kuosien q untuk menyimpulkan f̃⁻¹(W) ∈ τ_Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tinjau q: [0, 1] → S¹ dengan q(0) = q(1) = (1, 0) dan f: [0, 1] → R kontinu dengan f(0) = f(1) (misal f(t) = t(1 − t)). Karena f cocok di serat {0, 1}, f turun menjadi fungsi kontinu tunggal f̃: S¹ → R! Latihan: buktikan bahwa f(t) = cos(2πt) + sin(2πt) menginduksi peta kontinu dari [0, 1]/~ ke R (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi permukaan kuosien (milik Buku 29).</p>

  <h4>Keterkaitan</h4>
  <p>Duality penuh terhadap sifat universal produk (Bab 10B).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memverifikasi syarat well-defined (f(x_1) = f(x_2) bila x_1 ~ x_2) sebelum menyimpulkan kontinuitas f̃.</p>

  </details>

  <details>
  <summary><h3>C. Himpunan tersaturasi (saturated sets) dan uji kuosien</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan himpunan tersaturasi A = q⁻¹(q(A)) dan menggunakannya untuk mengidentifikasi keterbukaan/ketertutupan citra di ruang kuosien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji apakah suatu subhimpunan A ⊆ X tersaturasi terhadap relasi ekuivalensi ~.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi tersaturasi q⁻¹(q(A)) = A; kaitan dengan peta kuosien q: X → X/~; contoh himpunan terbuka tak tersaturasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>A ⊆ X tersaturasi terhadap q jika A = q⁻¹(B) untuk suatu B ⊆ Y (setara dengan A = q⁻¹(q(A))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk himpunan A ⊆ X, hitung seluruh kelas ekuivalensi yang menyentuh A; (2) Jika ada anggota kelas yang di luar A, maka A tidak tersaturasi; (3) Untuk membuktikan U terbuka di X/~, cukup tunjukkan q⁻¹(U) terbuka di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada q: [0, 1] → [0, 1]/{0, 1} ≅ S¹, selang [0, 1/4) terbuka di [0, 1], namun TIDAK tersaturasi karena memuat 0 tetapi tidak memuat 1! Sebaliknya, [0, 1/4) ∪ (3/4, 1] terbuka dan tersaturasi, sehingga citranya terbuka di S¹. Latihan: tentukan apakah (0, 1) tersaturasi terhadap q (jawaban: ya, sebab tidak memuat 0 maupun 1) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori saturasi peta tertutup secara penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara geometris mengapa peta kuosien kadang gagal melestarikan keterbukaan himpunan tak tersaturasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan q(U) terbuka di Y hanya karena U terbuka di X, tanpa memeriksa apakah U tersaturasi atau q peta terbuka.</p>

  </details>

  <details>
  <summary><h3>D. Komposisi dua peta kuosien dan peta kuosien hasil kali</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa komposisi dua peta kuosien adalah peta kuosien, sambil menyinggung singkat bahaya hasil kali q_1 × q_2 yang belum tentu kuosien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan q_2 ∘ q_1 adalah peta kuosien dan menghindari asumsi palsu tentang hasil kali dua peta kuosien.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti (q_2 ∘ q_1)⁻¹(W) terbuka ⇔ q_1⁻¹(q_2⁻¹(W)) terbuka ⇔ q_2⁻¹(W) terbuka ⇔ W terbuka; catatan peringatan tentang q_1 × q_2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika q_1: X → Y dan q_2: Y → Z peta kuosien, maka q_2 ∘ q_1: X → Z adalah peta kuosien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Pastikan q_2 ∘ q_1 surjektif dan kontinu; (2) Ambil W ⊆ Z dengan (q_2 ∘ q_1)⁻¹(W) terbuka di X; (3) Gunakan sifat kuosien q_1 lalu q_2 untuk menyimpulkan W terbuka di Z.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika q_1: R → R/Z ≅ S¹ dan q_2: S¹ → S¹/{±1} ≅ RP¹ keduanya peta kuosien, maka komposisi q_2 ∘ q_1: R → RP¹ adalah peta kuosien. Sebaliknya, hasil kali peta kuosien contoh terkenal yang gagal adalah id_Q × q: Q × R → Q × (R/Z) di mana Q tidak kompak lokal (cukup disebut sebagai peringatan!). Latihan: buktikan bahwa jika q_2 ∘ q_1 adalah peta kuosien dan q_1 kontinu surjektif, maka q_2 adalah peta kuosien (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti rinci contoh tandingan Whitehead (Q × R → Q × R/Z) diserahkan ke tingkat lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aljabar dasar peta kuosien di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa hasil kali dua peta kuosien q_1 × q_2 selalu merupakan peta kuosien.</p>

  </details>

  <details>
  <summary><h3>E. Peta penjelmaan dari ruang kontinu ke kuosien R/Z</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan sifat universal kuosien pada relasi x ~ y ⇔ x − y ∈ Z untuk membangun fungsi periodik kontinu dari lingkaran S¹.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengonstruksi dan membuktikan kontinuitas peta dari R/Z ke ruang lain menggunakan sifat periodisitas f(x + 1) = f(x).</p>

  <h4>Poin bahasan</h4>
  <p>Relasi x ~ y ⇔ x − y ∈ Z; korespondensi fungsi kontinu 1-periodik di R dengan fungsi kontinu di R/Z.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi kontinu f: R → Z memenuhi f(x + 1) = f(x) ∀ x ∈ R ⇔ ∃! f̃: R/Z → Z kontinu dengan f̃([x]) = f(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cek f kontinu di R; (2) Cek f(x + n) = f(x) untuk setiap n ∈ Z (cukup f(x + 1) = f(x) lewat induksi); (3) Terapkan sifat universal kuosien (Subbab 11B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = (cos 2πx, sin 2πx) kontinu dan 1-periodik, sehingga menginduksi peta kontinu bijektif f̃: R/Z → S¹. (Homeomorfisma penuhnya akan dibuktikan di Buku 10 dengan kekompakan &amp; Hausdorff.) Latihan: tunjukkan bahwa fungsi g(x) = {x} (bagian pecahan) tidak menginduksi fungsi kontinu dari R/Z ke R meskipun 1-periodik (petunjuk: g tidak kontinu di R) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan bahwa f̃ adalah homeomorfisma penuh di sini (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 dengan kajian kasus S¹ di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa sifat periodik saja sudah cukup tanpa mengecek kekontinuan f di titik sambung bilangan bulat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Peta Terbuka, Peta Tertutup, dan Perbedaannya dengan Kontinuitas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan secara tegas tiga sifat yang kerap tertukar: kontinu (prapeta terbuka/tertutup), peta terbuka (peta maju terbuka), dan peta tertutup (peta maju tertutup).</p>

  <details>
  <summary><h3>A. Definisi peta terbuka dan peta tertutup</h3></summary>

  <p><strong>Catatan:</strong> Mendefinisikan peta terbuka (∀ U ∈ τ_X, f(U) ∈ τ_Y) dan peta tertutup (∀ F tertutup di X, f(F) tertutup di Y) tanpa syarat kontinuitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji secara terpisah apakah suatu fungsi bersifat terbuka, tertutup, atau keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi f peta terbuka dan f peta tertutup; uji pada basis untuk peta terbuka; independensi dari kontinuitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f terbuka ⇔ ∀ U ∈ τ_X, f(U) ∈ τ_Y (setara: ∀ B ∈ ℬ_X, f(B) ∈ τ_Y). f tertutup ⇔ ∀ F tertutup di X, f(F) tertutup di Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk peta terbuka, cukup periksa f(B) terbuka di Y untuk setiap elemen basis B ∈ ℬ_X; (2) Untuk peta tertutup, ambil F tertutup di X dan buktikan f(F) tertutup di Y (basis tidak cukup untuk peta tertutup!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta proyeksi π_1: R² → R terbuka (sebab π_1((a, b) × (c, d)) = (a, b) terbuka), tetapi TIDAK tertutup (π_1({xy = 1}) = R \ {0} tidak tertutup). Sebaliknya, peta konstan f: R → R, f(x) = 0 tertutup (f(F) = {0} atau ∅ tertutup), tetapi TIDAK terbuka (f(R) = {0} tidak terbuka di R)! Latihan: buktikan bahwa f(x) = x² dari R ke R tertutup tetapi tidak terbuka (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Peta Terbuka analisis fungsional (Banach).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindarkan kerancuan paling umum saat mahasiswa membaca definisi kontinuitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa untuk menguji peta tertutup cukup memeriksa citra anggota basis yang tertutup.</p>

  </details>

  <details>
  <summary><h3>B. Empat kombinasi antara kontinu, terbuka, dan tertutup</h3></summary>

  <p><strong>Catatan:</strong> Menyusun contoh eksplisit pada R atau himpunan hingga untuk keempat kombinasi: kontinu-saja, terbuka-saja, tertutup-saja, dan ketiganya gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memberi contoh konkret yang membuktikan bahwa ketiga sifat tersebut saling bebas secara logis.</p>

  <h4>Poin bahasan</h4>
  <p>Tabel kebenaran 2 × 2 × 2 contoh utama; peran topologi diskrit dan tak diskrit sebagai laboratorium contoh cepat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada implikasi umum antara 'kontinu', 'terbuka', dan 'tertutup' tanpa hipotesis tambahan (seperti bijektif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan f: R → R atau ruang 2 titik {0, 1}; (2) Verifikasi masing-masing sifat langsung dari definisinya; (3) Susun dalam satu tabel kontras.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kontinu namun tidak terbuka &amp; tidak tertutup: f(x) = sin x dari R ke R (f(R) = [−1, 1] tidak terbuka, dan citra himpunan tertutup {2πn + 1/(n+1) : n ≥ 1} tidak tertutup!). Sementara f(x) = arctan(x) dari R ke R kontinu dan terbuka (memetakan (a, b) ke (arctan a, arctan b)), namun tidak tertutup (citra [0, ∞) adalah [0, π/2)). Contoh terbuka namun tidak kontinu: ambil X = {0, 1} tak diskrit dan Y = {0, 1} diskrit: f = id, f(∅) = ∅, f(X) = Y terbuka, jadi terbuka &amp; tertutup tetapi tidak kontinu! Latihan: cari f: R → R yang kontinu, terbuka, tetapi tidak tertutup (jawaban: π_1: R² → R atau f(x) = e^x dari R ke R) (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada independensi logis ketiga sifat; tidak membahas klasifikasi peta proper.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat penalaran contoh tandingan sebelum Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'bukan terbuka berarti tertutup' atau 'kontinu berarti terbuka'.</p>

  </details>

  <details>
  <summary><h3>C. Karakterisasi peta terbuka dan tertutup lewat Int dan Cl</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan karakterisasi operator untuk peta terbuka (f(Int(A)) ⊆ Int(f(A))) dan peta tertutup (Cl(f(A)) ⊆ f(Cl(A))).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kedua karakterisasi dan membandingkannya dengan kriteria penutup/interior fungsi kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Kontras arah inklusi: kontinu memakai f(Cl(A)) ⊆ Cl(f(A)) sedangkan tertutup memakai Cl(f(A)) ⊆ f(Cl(A)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f terbuka ⇔ ∀ A ⊆ X, f(Int(A)) ⊆ Int(f(A)). f tertutup ⇔ ∀ A ⊆ X, Cl(f(A)) ⊆ f(Cl(A)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk peta terbuka (⇒): Int(A) terbuka ⇒ f(Int(A)) terbuka dan termuat di f(A) ⇒ termuat di Int(f(A)); (2) Untuk peta tertutup (⇒): Cl(A) tertutup ⇒ f(Cl(A)) tertutup dan memuat f(A) ⇒ memuat Cl(f(A)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi kontinu DAN tertutup sekaligus memenuhi kesamaan eksak f(Cl(A)) = Cl(f(A)) untuk setiap A ⊆ X! Latihan: tunjukkan bahwa f(x) = x² pada R memenuhi Cl(f(A)) ⊆ f(Cl(A)) untuk A = (0, 1), yaitu [0, 1] ⊆ [0, 1] (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operator penutup aljabar modal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris dari Bab 4B–4C pada matriks kriteria Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Tertukar arah inklusi antara kriteria kontinu f(Cl(A)) ⊆ Cl(f(A)) dan kriteria tertutup Cl(f(A)) ⊆ f(Cl(A)).</p>

  </details>

  <details>
  <summary><h3>D. Kaitan bijeksi kontinu terbuka/tertutup dengan invers kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika f: X → Y bijektif, maka f terbuka ⇔ f tertutup ⇔ f⁻¹ kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menjelaskan hubungan langsung antara peta terbuka/tertutup dan kekontinuan invers untuk fungsi bijektif.</p>

  <h4>Poin bahasan</h4>
  <p>Identitas (f⁻¹)⁻¹(A) = f(A) untuk bijeksi f; akibatnya (f kontinu &amp; bijektif &amp; terbuka) ⇔ (f kontinu &amp; bijektif &amp; tertutup) ⇔ f⁻¹ kontinu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk f: X → Y bijektif: (f terbuka) ⇔ (f tertutup) ⇔ (f⁻¹ kontinu).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan identitas prapeta invers (f⁻¹)⁻¹(U) = f(U); (2) Maka f⁻¹ kontinu ⇔ ∀ U ∈ τ_X, f(U) ∈ τ_Y ⇔ f terbuka; (3) Demikian pula lewat himpunan tertutup, f⁻¹ kontinu ⇔ f tertutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f(x) = x³ pada R, f bijektif, kontinu, dan terbuka (mengirim (a, b) ke (a³, b³)), maka inversnya f⁻¹(y) = ∛y otomatis kontinu! (Catatan: istilah dan teori mendalam homeomorfisma menjadi fokus Buku 10.) Latihan: buktikan bahwa f(x) = e^x dari R ke (0, ∞) adalah bijeksi kontinu dan terbuka (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teori penyematan, invarian topologis, atau klasifikasi homeomorfisma (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Jembatan ringkas menuju Buku 10 (Homeomorfisma).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ekuivalensi 'terbuka ⇔ tertutup' pada fungsi yang tidak bijektif.</p>

  </details>

  <details>
  <summary><h3>E. Peta terbuka/tertutup surjektif selalu merupakan peta kuosien</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa setiap peta kontinu surjektif yang terbuka atau tertutup secara otomatis adalah peta kuosien.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memakai kriteria terbuka atau tertutup sebagai jalan pintas untuk membuktikan suatu peta adalah kuosien.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti menggunakan f(f⁻¹(U)) = U karena f surjektif; aplikasi pada proyeksi produk dan q: [0, 1] → S¹.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y kontinu, surjektif, dan (terbuka atau tertutup), maka f adalah peta kuosien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil U ⊆ Y dengan f⁻¹(U) terbuka di X; (2) Karena f terbuka, f(f⁻¹(U)) terbuka di Y; (3) Karena f surjektif, f(f⁻¹(U)) = U, jadi U terbuka di Y! (Untuk peta tertutup, lakukan persis sama dengan F tertutup di Y.)</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena π_1: X × Y → X kontinu, surjektif (untuk Y ≠ ∅), dan terbuka, maka π_1 otomatis peta kuosien! Contoh konversinya gagal: q: [0, 1] → S¹ (tertutup sehingga kuosien), sedangkan q': [0, 1] → [0, 1]/{0, 1} tidak terbuka karena citra [0, 1/2) bukan terbuka. Latihan: berikan contoh peta kuosien yang tidak terbuka dan tidak tertutup (petunjuk: R dengan menyatukan Z menjadi satu titik, atau identifikasi pada himpunan tertutup tak kompak) (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teorema peta tertutup pada ruang kompak Hausdorff secara penuh (hanya pengantar singkat di Bab 14).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 11 (peta kuosien) dengan Bab 12 (peta terbuka/tertutup).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mensyaratkan sifat surjektif saat memakai f(f⁻¹(U)) = U.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Kekontinuan, Keterpisahan Hausdorff, dan Ketunggalan Perluasan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan interaksi langsung antara fungsi kontinu dan aksioma keterpisahan (terutama T_1 dan Hausdorff T_2), termasuk himpunan penyama dan ketunggalan perluasan.</p>

  <details>
  <summary><h3>A. Himpunan titik tetap dan penyama (equalizer) di ruang Hausdorff</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika f, g: X → Y kontinu dan Y Hausdorff (T_2), maka himpunan penyama E = {x ∈ X : f(x) = g(x)} tertutup di X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan ketertutupan {f = g} dan himpunan titik tetap Fix(f) = {x : f(x) = x} ketika kodomain Hausdorff.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi T_2; bukti X \ E terbuka lewat dua terbuka lepas U, V memuat f(x), g(x); kasus khusus g = id_X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f, g: X → Y kontinu, Y Hausdorff ⇒ E = {x ∈ X : f(x) = g(x)} tertutup di X. Akibatnya Fix(f) tertutup bila X Hausdorff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil x ∈ X \ E, maka f(x) ≠ g(x); (2) Karena Y Hausdorff, pilih terbuka lepas U ∋ f(x) dan V ∋ g(x); (3) Tetapkan W = f⁻¹(U) ∩ g⁻¹(V) yang terbuka, memuat x, dan lepas dari E.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f, g: R → R kontinu (misal f(x) = cos x dan g(x) = x), himpunan {x ∈ R : cos x = x} tertutup di R. Sebaliknya, bila Y tidak Hausdorff (misal Y = {0, 1} tak diskrit), f(x) = 0 dan g(x) = 0 (x ≤ 0), 1 (x &gt; 0) keduanya kontinu tetapi {f = g} = (−∞, 0] tidak tertutup! Latihan: buktikan bahwa jika Y Hausdorff, maka diagonal Δ_Y = {(y, y) : y ∈ Y} tertutup di Y × Y (Jänich, 1984).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan lengkap seluruh hierarki aksioma separasi (T_0 hingga T_6) berada di Rumpun 04.</p>

  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung bagi teorema ketunggalan perluasan di Subbab 13B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan sifat tertutup {f = g} ketika hanya domain X yang Hausdorff padahal syaratnya kodomain Y harus Hausdorff.</p>

  </details>

  <details>
  <summary><h3>B. Ketunggalan perluasan dari subruang rapat ke ruang Hausdorff</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa jika f, g: X → Y kontinu, Y Hausdorff, dan f|_D = g|_D pada subruang rapat D ⊆ X, maka f = g di seluruh X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu memakai nilai suatu fungsi kontinu pada Q untuk menentukan nilainya secara tunggal di seluruh R.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti 2 baris dari Subbab 13A: D ⊆ E dan E tertutup ⇒ X = Cl(D) ⊆ E ⇒ E = X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f, g: X → Y kontinu, Y Hausdorff, Cl(D) = X, f|_D = g|_D ⇒ f = g.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tentukan himpunan penyama E = {x ∈ X : f(x) = g(x)}; (2) E tertutup karena Y Hausdorff (Subbab 13A); (3) Karena D ⊆ E, berlaku X = Cl(D) ⊆ Cl(E) = E, sehingga E = X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika f: R → R kontinu memenuhi persamaan f(x + y) = f(x) + f(y) dan f(1) = c, maka f(q) = cq untuk semua q ∈ Q; karena Q rapat di R dan R Hausdorff, f(x) = cx untuk semua x ∈ R! Latihan: jelaskan mengapa teorema ini gagal jika Y adalah garis dengan dua titik asal (ruang non-Hausdorff) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksistensi perluasan (itu Tietze/Lavrentiev); hanya ketunggalan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 1D (himpunan rapat) dan Bab 13A (penyama).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan syarat Y Hausdorff ketika memakai kerapatan Q untuk menyamakan dua fungsi.</p>

  </details>

  <details>
  <summary><h3>C. Grafik tertutup untuk fungsi kontinu ke ruang Hausdorff</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa bila f: X → Y kontinu dan Y Hausdorff, maka grafik Γ_f = {(x, f(x)) : x ∈ X} merupakan subhimpunan tertutup di X × Y.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan ketertutupan grafik Γ_f dan membedakannya dari Teorema Grafik Tertutup analisis fungsional.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti memakai penyama dari (x, y) ↦ f(x) dan (x, y) ↦ y; contoh tandingan f kontinu ke non-Hausdorff.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu, Y Hausdorff ⇒ Γ_f = {(x, f(x)) : x ∈ X} tertutup di X × Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Definisikan F, G: X × Y → Y dengan F(x, y) = f(x) = (f ∘ π_1)(x, y) dan G(x, y) = y = π_2(x, y); (2) Keduanya kontinu dan Y Hausdorff; (3) Karena Γ_f = {(x, y) : F(x, y) = G(x, y)}, Γ_f tertutup oleh Subbab 13A.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Grafik fungsi f(x) = 1/x pada R \ {0} tertutup di (R \ {0}) × R. Namun konversinya salah: fungsi g: R → R dengan g(x) = 1/x (x ≠ 0) dan g(0) = 0 memiliki grafik tertutup di R² (karena (0, 0) terpencil dari cabang hiperbola), padahal g TIDAK kontinu di 0! Latihan: periksa apakah grafik fungsi f(x) = sin(1/x) (x ≠ 0), f(0) = 0 tertutup di R² (Jänich, 1984).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas Teorema Grafik Tertutup Banach (memerlukan linearitas dan kelengkapan).</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi elegan dari Bab 10 (proyeksi) dan Bab 13A (penyama).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap 'grafik tertutup di R²' otomatis menjamin fungsi kontinu.</p>

  </details>

  <details>
  <summary><h3>D. Prapeta titik tunggal pada ruang T_1 dan pemisahan titik</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa pada kodomain T_1 (setiap singleton {y} tertutup), serat f⁻¹({y}) selalu tertutup di X untuk setiap f kontinu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menguji ketertutupan himpunan level {x : f(x) = c} menggunakan sifat T_1 kodomain.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi T_1; ekuivalensi {y} tertutup ∀ y ∈ Y; akibat langsung serat f⁻¹({y}) tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu, Y ruang T_1 ⇒ ∀ y ∈ Y, serat f⁻¹({y}) tertutup di X.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan sifat T_1 untuk memastikan {y} tertutup di Y; (2) Terapkan kriteria tertutup (Bab 4A) pada F = {y}; (3) Simpulkan f⁻¹({y}) tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada R standar (yang T_1 sekaligus Hausdorff), himpunan solusi persamaan f(x) = c untuk sebarang fungsi kontinu f: X → R selalu tertutup di X. Pada ruang Sierpiński Y = {0, 1} (τ = {∅, {1}, Y}) yang hanya T_0, singleton {1} tidak tertutup, sehingga f⁻¹({1}) tidak wajib tertutup! Latihan: tunjukkan bahwa untuk f: X → Y kontinu dengan Y T_1, jika f injektif dan peta tertutup maka X pasti T_1 (Jänich, 1984).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas secara luas sifat T_0, T_3, T_4 (milik Rumpun 04 Topologi).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan syarat paling lemah agar himpunan level {f = c} selalu tertutup.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuntut Y harus Hausdorff hanya untuk menyimpulkan f⁻¹({y}) tertutup, padahal T_1 sudah cukup.</p>

  </details>

  <details>
  <summary><h3>E. Pemisahan dua titik oleh fungsi kontinu (pratinjau)</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas peran fungsi kontinu bernilai real f: X → [0, 1] dalam memisahkan titik dari titik atau dari himpunan tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mengenali makna intuitif 'ruang memiliki cukup banyak fungsi kontinu' sebagai motivasi ruang Urysohn/Tychonoff.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep pemisahan titik x ≠ y oleh f(x) ≠ f(y); fakta jika ada fungsi kontinu injektif ke ruang Hausdorff maka X Hausdorff.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika f: X → Y kontinu dan injektif serta Y Hausdorff, maka X wajib Hausdorff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil x_1 ≠ x_2 di X; (2) Karena f injektif, f(x_1) ≠ f(x_2) di Y; (3) Pisahkan keduanya dengan terbuka lepas U, V di Y; (4) Tarik kembali f⁻¹(U) dan f⁻¹(V) yang terbuka dan saling lepas di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Setiap ruang metrik memisahkan titik lewat f(x) = d(x, x_0) kontinu. Untuk contoh sebaliknya: bila suatu ruang X tak Hausdorff (misal R tak diskrit), tidak mungkin ada fungsi kontinu injektif f: X → R standar! Latihan: buktikan bahwa jika f: X → Y kontinu injektif dan Y T_1, maka X T_1 (Jänich, 1984).</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti Lema Urysohn dan Teorema Tietze menjadi milik Rumpun 04 (Separasi &amp; Metrisasi).</p>

  <h4>Keterkaitan</h4>
  <p>Mengakhiri Bab 13 dengan jembatan konseptual ke Rumpun 03 dan Rumpun 04.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa bila X Hausdorff dan f: X → Y kontinu surjektif maka Y otomatis Hausdorff (salah — lihat ruang kuosien!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pelestarian Keterhubungan dan Kekompakan secara Ringkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini hanya menyajikan gambaran fungsional ringkas bagaimana fungsi kontinu melestarikan keterhubungan dan kekompakan sebagai motivasi utama kriteria prapeta terbuka, tanpa mengambil alih materi penuh Rumpun 03.</p>

  <details>
  <summary><h3>A. Citra kontinu ruang terhubung tetap terhubung</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan teorema singkat bahwa bila X terhubung dan f: X → Y kontinu, maka f(X) terhubung di Y (dan akibatnya Teorema Nilai Antara).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan pelestarian keterhubungan dan mengenali mengapa definisi prapeta terbuka membuat bukti menjadi sangat bersih.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi pemisahan ruang U ∪ V = f(X); tarik kembali f⁻¹(U) dan f⁻¹(V) menjadi pemisahan X.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X terhubung dan f: X → Y kontinu ⇒ f(X) terhubung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Andaikan f(X) = U ∪ V dengan U, V terbuka relatif di f(X), tak kosong, saling lepas; (2) Maka f⁻¹(U), f⁻¹(V) terbuka di X, tak kosong, saling lepas, dan gabungannya X — kontradiksi!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena [0, 1] terhubung di R dan f: [0, 1] → R kontinu, citranya f([0, 1]) terhubung di R sehingga memuat seluruh nilai di antara f(0) dan f(1) (Teorema Nilai Antara!). Latihan: buktikan tidak ada fungsi kontinu surjektif dari [0, 1] ke {0, 1} diskrit (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lengkap keterhubungan dan keterhubungan lintasan menjadi bagian Rumpun 03 (Buku 11–12).</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan kegunaan langsung definisi prapeta terbuka Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa prapeta f⁻¹(C) dari himpunan terhubung C selalu terhubung (contoh tandingan: f(x) = x², f⁻¹([1, 4]) = [−2, −1] ∪ [1, 2]).</p>

  </details>

  <details>
  <summary><h3>B. Citra kontinu ruang kompak tetap kompak</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan secara ringkas bahwa jika X kompak dan f: X → Y kontinu, maka f(X) kompak (dan akibatnya Teorema Nilai Ekstrem).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan pelestarian kekompakan memakai liputan terbuka dan prapeta.</p>

  <h4>Poin bahasan</h4>
  <p>Liputan terbuka {V_α} dari f(X); tarik kembali menjadi liputan terbuka {f⁻¹(V_α)} dari X; ambil subliputan hingga.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>X kompak dan f: X → Y kontinu ⇒ f(X) kompak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil liputan terbuka {V_α} bagi f(X); (2) Maka {f⁻¹(V_α)} adalah liputan terbuka bagi X; (3) Karena X kompak, ada subliputan hingga f⁻¹(V_{α_1}), …, f⁻¹(V_{α_n}); (4) Maka V_{α_1}, …, V_{α_n} meliputi f(X).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika X kompak dan f: X → R kontinu, maka f(X) kompak di R (tertutup dan terbatas), sehingga f mencapai nilai maksimum dan minimum global (Teorema Nilai Ekstrem). Latihan: berikan contoh fungsi kontinu f: R → R yang memetakan himpunan tertutup tak kompak ke himpunan tak tertutup (petunjuk: f(x) = arctan x) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Teori lengkap kekompakan, Heine–Borel, dan Tychonoff menjadi bagian Rumpun 03 (Buku 13–14).</p>

  <h4>Keterkaitan</h4>
  <p>Memberi konteks mengapa fungsi kontinu adalah morfisma pusat topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa prapeta himpunan kompak oleh fungsi kontinu selalu kompak (contoh tandingan: f(x) = 0, f⁻¹({0}) = R).</p>

  </details>

  <details>
  <summary><h3>C. Teorema peta tertutup pada kompak ke Hausdorff (ringkas)</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan satu akibat gabungan dari Bab 14B dan Bab 12D: setiap fungsi kontinu dari ruang kompak ke ruang Hausdorff adalah peta tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan teorema ini untuk menyimpulkan suatu bijeksi kontinu kompak→Hausdorff memiliki invers kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Rantai: F tertutup di kompak X ⇒ F kompak ⇒ f(F) kompak di Hausdorff Y ⇒ f(F) tertutup di Y.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu, X kompak, Y Hausdorff ⇒ f adalah peta tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil F tertutup di X; (2) F kompak (subruang tertutup dari ruang kompak); (3) f(F) kompak (Subbab 14B); (4) f(F) tertutup di Y karena Y Hausdorff.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta q: [0, 1] → S¹ dengan q(t) = (cos 2πt, sin 2πt) kontinu dari kompak [0, 1] ke Hausdorff S¹, sehingga q otomatis peta tertutup (dan karena surjektif, otomatis peta kuosien!). Latihan: tunjukkan mengapa hipotesis 'Y Hausdorff' perlu dengan contoh id: (X, diskrit hingga) → (X, tak diskrit) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian penuh homeomorfisma tetap berada di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersatukan konsep Bab 11, Bab 12, Bab 13, dan Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat X kompak dan mengklaim setiap fungsi kontinu ke Hausdorff tertutup.</p>

  </details>

  <details>
  <summary><h3>D. Kontinuitas dan pelestarian densitas serta separabilitas</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa citra kontinu surjektif dari subhimpunan rapat tetap rapat di kodomain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa jika D rapat di X dan f: X → Y kontinu surjektif, maka f(D) rapat di Y.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti 2 baris memakai f(Cl(D)) ⊆ Cl(f(D)) ⇒ Y = f(X) = f(Cl(D)) ⊆ Cl(f(D)).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu surjektif, Cl(D) = X ⇒ Cl(f(D)) = Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan kriteria penutup Kuratowski (Bab 4B): f(Cl(D)) ⊆ Cl(f(D)); (2) Karena Cl(D) = X dan f surjektif, f(Cl(D)) = f(X) = Y; (3) Jadi Y ⊆ Cl(f(D)) ⊆ Y.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena R memiliki Q yang rapat dan terhitung (separabel), setiap ruang kuosien Y dari R (seperti lingkaran S¹) otomatis separabel melalui citra q(Q) yang rapat dan terhitung di Y! Latihan: buktikan bahwa jika f tidak surjektif, f(D) rapat di subruang f(X) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kardinalitas fungsi kontinu |C(X, R)|.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung kriteria penutup Kuratowski Bab 4B.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa syarat surjektif saat menulis Cl(f(D)) = Y.</p>

  </details>

  <details>
  <summary><h3>E. Sifat yang tidak dilestarikan fungsi kontinu</h3></summary>

  <p><strong>Catatan:</strong> Merangkum daftar singkat sifat topologis penting yang GAGAL dilestarikan oleh fungsi kontinu surjektif (seperti Hausdorff, T_1, metrisabilitas, kelengkapan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami batas kekuatan fungsi kontinu dibandingkan dengan homeomorfisma (Buku 10).</p>

  <h4>Poin bahasan</h4>
  <p>Contoh tandingan masing-masing sifat memakai peta ke ruang tak diskrit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Surjektif kontinu tidak melestarikan T_0, T_1, Hausdorff, atau keterbukaan basis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Ambil X = {0, 1} diskrit (memiliki hampir semua sifat bagus); (2) Ambil Y = {0, 1} tak diskrit (gagal T_0, T_1, Hausdorff); (3) Peta f = id selalu kontinu dan surjektif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Meskipun R standar bersifat Hausdorff, metrisable, dan T_4, peta konstan atau peta identitas ke (R, τ_tak_diskrit) kontinu dan surjektif tetapi seluruh sifat pemisahan hilang! Latihan: berikan contoh kontinu surjektif dari ruang metrik ke ruang non-metrik (petunjuk: dari R diskrit ke R kofinit) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi invarian topologis secara penuh berada di Buku 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah overgeneralisasi setelah Bab 14A–D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa citra kontinu ruang Hausdorff tetap Hausdorff.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Contoh Tandingan Klasik Fungsi Tak Kontinu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun laboratorium contoh tandingan klasik untuk mengasah naluri uji diskontinuitas di berbagai ruang topologi.</p>

  <details>
  <summary><h3>A. Fungsi indikator dan fungsi Dirichlet χ_Q</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis ketidakkontinuan fungsi indikator χ_A: X → {0, 1} (diskrit) dan membuktikan bahwa χ_A kontinu ⇔ A klopen di X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengkarakterisasi kekontinuan fungsi indikator secara eksak memakai konsep klopen.</p>

  <h4>Poin bahasan</h4>
  <p>Teorema χ_A kontinu ⇔ A klopen; kasus khusus χ_Q di R standar dan χ_A pada topologi diskrit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>χ_A: X → {0, 1} (diskrit) kontinu ⇔ χ_A⁻¹({1}) = A dan χ_A⁻¹({0}) = X \ A keduanya terbuka ⇔ A klopen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan {0} dan {1} sebagai basis ruang diskrit {0, 1}; (2) Hitung prapeta keduanya; (3) Periksa apakah A sekaligus terbuka dan tertutup di X.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di R standar yang terhubung, satu-satunya himpunan klopen adalah ∅ dan R, sehingga χ_Q tidak kontinu (bahkan gagal di setiap titik karena ∂Q = R). Sebaliknya, pada garis Sorgenfrey R_l, A = [0, 1) bersifat klopen sehingga χ_{[0, 1)}: R_l → {0, 1} KONTINU! Latihan: buktikan bahwa jika χ_Q dipandang sebagai peta R → {0, 1} dengan kodomain Sierpiński {∅, {1}, {0, 1}}, ia tetap tidak kontinu (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fungsi indikator terukur Lebesgue.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 2C (batas/klopen) langsung ke karakterisasi fungsi kontinu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap fungsi indikator χ_A tidak pernah bisa kontinu pada ruang mana pun.</p>

  </details>

  <details>
  <summary><h3>B. Fungsi Thomae (popcorn function)</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis fungsi Thomae f: R → R yang kontinu di setiap bilangan irasional namun tak kontinu di setiap bilangan rasional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kekontinuan f di x_0 ∉ Q dan ketidakkontinuan di x_0 ∈ Q menggunakan lingkungan terbuka.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi f(p/q) = 1/q (pecahan sederhana, q ≥ 1), f(0) = 1, dan f(x) = 0 untuk x ∉ Q; fakta hingga pecahan berpenyebut kecil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(x) = 1/q bila x = p/q ∈ Q (gcd(p, q) = 1, q ≥ 1); f(x) = 0 bila x ∉ Q.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Di x_0 ∈ Q: ambil ε = 1/(2q); karena R \ Q rapat, di setiap (x_0 − δ, x_0 + δ) ada irasional dengan f(x) = 0; (2) Di x_0 ∉ Q: untuk ε &gt; 0, hanya ada hingga titik rasional p/q di [x_0 − 1, x_0 + 1] dengan 1/q ≥ ε; pilih δ lebih kecil dari jarak terdekat ke semua titik itu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ε = 1/3 di sekitar x_0 = √2, dalam selang [0, 2] hanya ada hingga pecahan berpenyebut q ≤ 3 (yaitu 0, 1/3, 1/2, 2/3, 1, 4/3, 3/2, 5/3, 2). Jarak terkecil ke √2 adalah |√2 − 4/3| ≈ 0,0809; ambil δ = 0,08 sehingga untuk |x − √2| &lt; 0,08 berlaku 0 ≤ f(x) &lt; 1/3! Latihan: tunjukkan bahwa himpunan titik kontinu fungsi Thomae adalah R \ Q (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klasifikasi titik kontinu G_δ secara umum (milik Rumpun Baire).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kontras tajam antara fungsi Dirichlet dan fungsi yang kontinu pada himpunan rapat (Willard, 2004).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa suatu fungsi tidak mungkin kontinu di semua titik irasional namun diskontinu di semua titik rasional.</p>

  </details>

  <details>
  <summary><h3>C. Fungsi sinus topolog f(x) = sin(1/x)</h3></summary>

  <p><strong>Catatan:</strong> Menelaah perilaku osilasi f(x) = sin(1/x) untuk x ≠ 0 dan f(0) = 0 sebagai contoh klasik kontinu di mana-mana kecuali satu titik tanpa limit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan diskontinuitas di 0 dengan kriteria penutup f(Cl(A)) ⊆ Cl(f(A)) maupun dua barisan konvergen.</p>

  <h4>Poin bahasan</h4>
  <p>Barisan x_n = 1/(2nπ + π/2) → 0 dan y_n = 1/(2nπ) → 0; kontras dengan x sin(1/x).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f(x) = sin(1/x) untuk x ≠ 0, f(0) = 0; grafik {(x, sin(1/x)) : x &gt; 0} dengan penutup memuat segmen {0} × [−1, 1].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Untuk x_0 ≠ 0, gunakan teorema komposisi (Bab 7C); (2) Untuk x_0 = 0, ambil V = (−1/2, 1/2) memuat f(0) = 0; setiap (−δ, δ) memuat x_n = 1/(2nπ + π/2) dengan f(x_n) = 1 ∉ V.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada domain X = R, penutup grafik f untuk x &gt; 0 memuat seluruh ruas vertikal {0} × [−1, 1]. Itulah sebabnya f gagal kontinu di 0 sekaligus menjadi ruang contoh terkenal yang terhubung tetapi tidak terhubung lintasan! Latihan: buktikan bahwa g(x) = x sin(1/x) (g(0) = 0) kontinu di 0 dengan memilih δ = ε (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis keterhubungan lintasan kurva sinus topolog berada di Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8D (masalah perluasan) dengan contoh klasik topologi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira karena nilai f terbatas di [−1, 1] maka osilasi dapat ditutup di 0.</p>

  </details>

  <details>
  <summary><h3>D. Fungsi lantai ⌊x⌋ dan gergaji tak kontinu</h3></summary>

  <p><strong>Catatan:</strong> Menggunakan kriteria prapeta terbuka, tertutup, dan titik batas pada fungsi tangga ⌊x⌋: R → R.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menganalisis titik diskontinuitas fungsi tangga dengan tiga kriteria topologi yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Prapeta ⌊·⌋⁻¹((−1/2, 1/2)) = [0, 1); prapeta ⌊·⌋⁻¹({0}) = [0, 1); lokasi batas pada himpunan bilangan bulat Z.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>⌊x⌋ = max {n ∈ Z : n ≤ x}. Kontinu pada R \ Z, tak kontinu pada Z.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uji terbuka: ambil V = (n − 1/2, n + 1/2) memuat n, maka prapetanya [n, n+1) tidak terbuka di R standar; (2) Uji tertutup: F = {n} tertutup tetapi [n, n+1) tidak tertutup; (3) Bandingkan di garis Sorgenfrey R_l.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fakta mengejutkan: pada garis Sorgenfrey R_l, fungsi lantai ⌊·⌋: (R, τ_l) → (R, τ_std) JUSTRU KONTINU! Sebab setiap [n, n+1) terbuka di τ_l! Latihan: periksa apakah ⌊·⌋: (R, τ_l) → (R, τ_l) juga kontinu (jawaban: ya, karena [n, n+1) terbuka di τ_l) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat aritmetika fungsi lantai di teori bilangan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan bahwa kontinuitas adalah sifat pasangan (τ_domain, τ_kodomain), bukan sifat rumus f(x) semata.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatakan 'fungsi lantai tidak kontinu' tanpa menyebutkan topologi apa yang dipakai pada domain dan kodomain.</p>

  </details>

  <details>
  <summary><h3>E. Contoh tandingan pada ruang hingga dan kofinit</h3></summary>

  <p><strong>Catatan:</strong> Membangun contoh diskontinuitas pada ruang non-metrik sederhana: ruang Sierpiński, topologi kofinit, dan topologi sinar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mendeteksi diskontinuitas di ruang non-standar murni dari definisi himpunan terbuka tanpa mengandalkan grafik di R.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi f(x) = x² pada topologi kofinit; pemetaan antar ruang Sierpiński; fungsi bijektif tak kontinu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada (R, τ_kofinit), f kontinu ⇔ ∀ y ∈ R, f⁻¹({y}) hingga (atau f konstan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Tulis himpunan tertutup sejati di τ_kofinit sebagai himpunan hingga; (2) Untuk menguji f: (R, τ_kofinit) → (R, τ_kofinit), periksa prapeta setiap singleton {y}; (3) Jika ada {y} dengan prapeta tak hingga ≠ R, maka f tidak kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = sin(x) dari (R, τ_kofinit) ke (R, τ_kofinit) TIDAK kontinu karena f⁻¹({0}) = {nπ : n ∈ Z} adalah himpunan tak hingga yang bukan R, sehingga tidak tertutup di τ_kofinit! Sebaliknya, setiap polinomial tak konstan p(x) kontinu di τ_kofinit karena prapeta tiap titik berhingga. Latihan: tentukan semua fungsi kontinu dari ruang Sierpiński {0, 1} (τ = {∅, {1}, {0, 1}}) ke dirinya sendiri (jawaban: 3 fungsi dari 4 yang mungkin; hanya penukaran 0 ↔ 1 yang tidak kontinu) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ruang skema Zariski secara umum (milik geometri aljabar).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat penguasaan definisi abstrak Bab 3–4 di luar intuisi R.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap sin(x) kontinu pada semua topologi di R.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Matriks Kriteria Kontinuitas dan Strategi Pembuktian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyusun panduan taktis memilih kriteria kontinuitas paling singkat dan membandingkan seluruh 10 kriteria yang telah dibuktikan di Bab 3–12.</p>

  <details>
  <summary><h3>A. Tabel perbandingan 10 kriteria kontinuitas global dan lokal</h3></summary>

  <p><strong>Catatan:</strong> Menyusun matriks lengkap yang membandingkan seluruh kriteria (terbuka, tertutup, penutup, interior, batas, basis, subbasis, lingkungan, basis lokal, produk/kuosien).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyebutkan formulasi eksak tiap kriteria beserta kelebihan operasionalnya dalam 1–2 baris.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan 10 kriteria; penandaan mana yang global, mana yang lokal, dan mana yang memerlukan struktur khusus pada kodomain/domain.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kumpulan pernyataan ekuivalen: (1) prapeta terbuka; (2) prapeta tertutup; (3) f(Cl(A)) ⊆ Cl(f(A)); (4) f⁻¹(Int(B)) ⊆ Int(f⁻¹(B)); (5) ∂(f⁻¹(B)) ⊆ f⁻¹(∂B); (6) prapeta basis; (7) prapeta subbasis; (8) lingkungan lokal; (9) basis lokal; (10) komponen produk/kuosien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Identifikasi struktur topologi domain dan kodomain; (2) Pilih kriteria yang menghindari penggabungan atau pengirisan tak perlu; (3) Pastikan tidak membalik arah inklusi atau mengganti prapeta dengan peta maju.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk f: X → R, kriteria subbasis sinar ((−∞, b), (a, ∞)) jauh lebih singkat daripada prapeta terbuka umum. Untuk f: X → Y dengan f(x) = g(x) pada dua potongan tertutup, Lema Penempelan langsung menuntaskan masalah. Latihan: pilih kriteria terpendek untuk membuktikan f(x) = x³ kontinu dari R_kofinit ke R_kofinit (jawaban: prapeta tertutup) (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan kriteria berbasis jaring/filter di tabel utama (diulas di Bab 18).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi inti dari Bab 3 sampai Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Terpaku hanya pada definisi ε-δ atau terbuka umum padahal tersedia kriteria subbasis atau produk yang jauh lebih ringkas.</p>

  </details>

  <details>
  <summary><h3>B. Pohon keputusan memilih kriteria untuk membuktikan kontinu</h3></summary>

  <p><strong>Catatan:</strong> Membangun alur langkah demi langkah (decision tree) untuk memutuskan jalur pembuktian tercepat pada soal kontinuitas baru.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu secara sistematis memilih alat pembuktian yang tepat dalam 10–15 detik pertama saat menghadapi soal.</p>

  <h4>Poin bahasan</h4>
  <p>Urutan prioritas: (1) Komposisi fungsi dasar? (2) Kodomain produk? (3) Domain kuosien? (4) Domain potongan? (5) Kodomain punya subbasis/basis mudah? (6) Terbuka/tertutup/penutup? (7) Lokal/lingkungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Alur keputusan berjenjang berdasarkan bentuk fungsi f, domain X, dan kodomain Y.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa apakah f tersusun dari fungsi dasar/komposisi; (2) Periksa apakah kodomain adalah produk atau domain adalah kuosien; (3) Periksa apakah definisi f bercabang; (4) Jika masih umum, jatuh ke kriteria subbasis/basis atau tertutup/penutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan h: [0, 1]/~ → R × S¹ dengan h([t]) = (t(1−t), (cos 2πt, sin 2πt)) kontinu: (i) domain kuosien → cukup uji H: [0, 1] → R × S¹; (ii) kodomain produk → cukup uji komponen H_1(t) = t(1−t) dan H_2(t) = (cos 2πt, sin 2πt), keduanya jelas kontinu dan cocok di 0 dan 1! Latihan: susun jalur terpendek untuk membuktikan g(x, y) = max(|x|, |y|) kontinu pada R² (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup strategi pembuktian topologi umum.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan teori Bab 3–12 menjadi keterampilan pemecahan masalah nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membedah ε-δ untuk peta ke ruang produk atau kuosien.</p>

  </details>

  <details>
  <summary><h3>C. Pohon keputusan membuktikan fungsi TIDAK kontinu</h3></summary>

  <p><strong>Catatan:</strong> Menyusun panduan taktis khusus untuk membuktikan diskontinuitas seefisien mungkin menggunakan satu contoh gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mematahkan klaim kontinuitas dengan cepat memakai satu himpunan terbuka, tertutup, penutup, atau barisan.</p>

  <h4>Poin bahasan</h4>
  <p>Empat senjata utama: (1) satu terbuka V dengan f⁻¹(V) gagal; (2) satu tertutup F dengan f⁻¹(F) gagal; (3) satu A dengan f(Cl(A)) ⊄ Cl(f(A)); (4) satu barisan x_n → x dengan f(x_n) ↛ f(x).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>¬(f kontinu) ⇔ ∃ V ∈ τ_Y, f⁻¹(V) ∉ τ_X (setara ∃ x_0 ∈ X, ∃ V ∈ τ_Y, f(x_0) ∈ V, ∀ U ∈ τ_X memuat x_0, f(U) ⊄ V).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Cari titik dugaan lompatan x_0 atau titik dengan prapeta aneh; (2) Pilih terbuka dasar V kecil di sekitar f(x_0) yang menyingkirkan nilai tetangga; (3) Buktikan f⁻¹(V) tidak terbuka (atau gunakan barisan bila X metrik).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk membuktikan id: (R, τ_std) → (R, τ_l) tidak kontinu, ambil V = [0, 1) ∈ τ_l; maka f⁻¹(V) = [0, 1) bukan anggota τ_std karena 0 tidak memiliki selang terbuka (−δ, δ) ⊆ [0, 1). Bukti selesai dalam dua kalimat! Latihan: patahkan klaim bahwa f: R → R dengan f(x) = x (x ≤ 1) dan f(x) = x + 1 (x &gt; 1) kontinu memakai kriteria tertutup (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada bukti penyanggahan (disproof).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pendamping Subbab 16B untuk melengkapi strategi soal benar/salah.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menyanggah kontinuitas dengan mengatakan 'f tidak kontinu secara seragam' (itu terlalu lemah — tidak kontinu seragam tetap bisa kontinu!).</p>

  </details>

  <details>
  <summary><h3>D. Menghindari jebakan pembuktian melingkar</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis beberapa bukti mahasiswa yang tampak rapi namun sebenarnya mengasumsikan hal yang hendak dibuktikan (circular reasoning).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengaudit bukti kontinuitasnya sendiri agar tidak mengandung asumsi tersembunyi.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh bukti melingkar: memakai Cl(f(A)) = f(Cl(A)) tanpa alasan, memakai 'f⁻¹(V) terbuka karena f kontinu', atau memakai kontinuitas invers sebelum dibuktikan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit validitas: setiap langkah implikasi harus merujuk pada aksioma atau teorema yang telah dibuktikan sebelumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Garis bawahi setiap kalimat 'karena ...' dalam draf bukti; (2) Verifikasi bahwa pernyataan di belakang 'karena' bukan simpulan yang sedang dibuktikan; (3) Cek apakah ada syarat tambahan (Hausdorff, kompak, metrik, surjektif) yang diam-diam dipakai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jebakan umum: membuktikan f(x) = 1/x kontinu di R \ {0} dengan menyatakan 'karena lim_{x→a} 1/x = 1/a' tanpa terlebih dahulu membuktikan aturan hasil bagi limit! Jebakan lain: membuktikan q: [0, 1] → S¹ peta kuosien dengan mengasumsikan q⁻¹ kontinu sebelum waktunya. Latihan: temukan celah logika pada argumen 'karena f(Cl(A)) = Cl(f(A)) berlaku untuk semua himpunan tertutup A, maka f kontinu' (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas logika formal sistem aksioma ZFC.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketelitian penulisan bukti pada Bab 17 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan notasi '⇔' pada baris yang sebenarnya hanya berlaku satu arah '⇒'.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat pencocokan skenario dengan kriteria</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan 6 skenario masalah ringkas beserta kunci pilihan kriteria paling efisien dan sketsa pembuktiannya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menerapkan pohon keputusan Bab 16B–C secara langsung pada enam situasi topologi berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Skenario mencakup: ruang diskrit, tak diskrit, produk, kuosien, fungsi bercabang, dan topologi non-metrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi formatif pencocokan skenario (X, Y, f) → kriteria terbaik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Baca definisi (X, τ_X), (Y, τ_Y), dan rumus f; (2) Tentukan apakah klaim benar atau salah; (3) Pilih kriteria paling ringkas dan tulis bukti 2–4 baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skenario: (1) f: (X, diskrit) → Y → kriteria terbuka (selesai 1 baris); (2) f: R → R² → sifat universal produk; (3) f: [0, 1] → R, bercabang di 1/2 → Lema Penempelan; (4) f: R → R, f(x) = ⌊x⌋ → prapeta tertutup {0}; (5) f: R/Z → R → sifat universal kuosien; (6) f: R_std → R_l → prapeta basis [0, 1). Latihan: tulis bukti penuh 3–5 baris untuk setiap skenario (Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi ringkas; pendalaman soal cerita penuh berada di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Pemanasan langsung menuju kajian kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis satu halaman argumen ε-δ untuk skenario yang selesai dalam dua baris dengan topologi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kajian Kasus: Pemetaan pada Lingkaran S¹, Garis Sorgenfrey, dan Torus</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh materi Buku 09 pada tiga ruang contoh ikonik topologi: lingkaran S¹, garis Sorgenfrey R_l, dan torus T² = S¹ × S¹.</p>

  <details>
  <summary><h3>A. Peta penutup eksponensial p: R → S¹</h3></summary>

  <p><strong>Catatan:</strong> Membuktikan bahwa peta p(t) = (cos 2πt, sin 2πt) dari R ke S¹ kontinu, surjektif, dan terbuka (sehingga peta kuosien), namun bukan peta tertutup.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan setiap sifat topologis peta p: R → S¹ dengan alat dari Bab 7, 8, 10, dan 12.</p>

  <h4>Poin bahasan</h4>
  <p>Kontinuitas via sifat universal produk + pembatasan kodomain S¹; keterbukaan citra selang (a, b); contoh himpunan tertutup F di R dengan p(F) tak tertutup.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>p: R → S¹ ⊂ R², p(t) = (cos 2πt, sin 2πt). Untuk selang (a, b), p((a, b)) adalah busur terbuka di S¹ (atau seluruh S¹ jika b − a &gt; 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Buktikan kontinu: t ↦ (cos 2πt, sin 2πt) kontinu ke R² lalu batasi kodomain ke S¹ (Bab 8B); (2) Buktikan terbuka: citra tiap selang terbuka dasar adalah busur terbuka di S¹; (3) Buktikan tidak tertutup: bangun barisan titik yang makin dekat ke 0 mod 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ambil F = {n + 1/(n+2) : n ∈ Z, n ≥ 1} ⊂ R. F tertutup di R karena jarak antar titiknya &gt; 1/2 (tidak punya titik limit). Namun p(F) = {(cos 2π/(n+2), sin 2π/(n+2)) : n ≥ 1} memiliki titik limit (1, 0) ∉ p(F), sehingga p(F) TIDAK tertutup di S¹! Latihan: buktikan bahwa pembatasan p|_{[0, 1]}: [0, 1] → S¹ justru merupakan peta tertutup (pakai Bab 14C) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Sifat pengangkatan lintasan (path lifting) peta penutup dibahas di Rumpun 06.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan sifat universal produk, pembatasan kodomain, peta terbuka, dan peta kuosien dalam satu contoh.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa karena p periodik maka p pasti merupakan peta tertutup.</p>

  </details>

  <details>
  <summary><h3>B. Konstruksi fungsi kontinu pada S¹ dari [0, 1] dan Lema Penempelan</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan sifat universal kuosien pada S¹ ≅ [0, 1]/(0 ~ 1) untuk membangun peta kontinu keluar dari S¹ dan menguji titik batas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengonstruksi fungsi kontinu S¹ → Y dengan mendefinisikannya pada [0, 1] lalu mengecek syarat f(0) = f(1).</p>

  <h4>Poin bahasan</h4>
  <p>Peta penempelan di titik (1, 0); aplikasi pada peta lipat ganda z ↦ z^n dan peta proyeksi ke R.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>g: S¹ → Y kontinu ⇔ g ∘ q: [0, 1] → Y kontinu (di mana q(t) = (cos 2πt, sin 2πt)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Definisikan f: [0, 1] → Y; (2) Buktikan f kontinu (biasanya via komposisi atau Lema Penempelan); (3) Pastikan f(0) = f(1); (4) Tarik ke bawah lewat sifat universal kuosien (Bab 11B).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta p_n: S¹ → S¹ yang mengirim (cos θ, sin θ) ↦ (cos nθ, sin nθ) (untuk n ∈ Z) diturunkan dari f(t) = (cos 2πnt, sin 2πnt) pada [0, 1]. Karena f kontinu dan f(0) = (1, 0) = f(1), peta p_n kontinu di S¹! Latihan: bangun fungsi kontinu dari S¹ ke R yang bernilai 1 di kutub utara (0, 1) dan 0 di belahan bawah y ≤ 0 memakai Lema Penempelan pada [0, 1] (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan derajat pemetaan (degree) secara aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Bab 9 (Lema Penempelan) dan Bab 11 (Kuosien).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah sudut θ = 0 dan θ = 2π menghasilkan nilai yang persis sama.</p>

  </details>

  <details>
  <summary><h3>C. Pemetaan kontinu pada garis Sorgenfrey R_l</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis kelas fungsi f: R_l → R_l dan f: R_l → R_std (termasuk fungsi naik, turun, dan kontinu kanan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa fungsi kontinu kanan pada R standar adalah kontinu sebagai peta R_l → R_std.</p>

  <h4>Poin bahasan</h4>
  <p>Basis [a, b) pada R_l; karakterisasi f: R_l → R_std kontinu ⇔ f kontinu dari kanan di setiap titik x ∈ R.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: (R, τ_l) → (R, τ_std) kontinu ⇔ ∀ x ∈ R, lim_{t → x⁺} f(t) = f(x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Gunakan basis lingkungan lokal [x, x + δ) di R_l dan (f(x) − ε, f(x) + ε) di R_std; (2) Terjemahkan syarat f([x, x + δ)) ⊆ (f(x) − ε, f(x) + ε) menjadi definisi kontinu kanan!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi f(x) = ⌊x⌋ kontinu dari kanan di setiap titik, sehingga f: R_l → R_std KONTINU! Sebaliknya, fungsi langit-langit g(x) = ⌈x⌉ kontinu dari kiri (bukan kanan), sehingga g: R_l → R_std tidak kontinu di Z. Untuk f(x) = −x: kontinu dari R_l → R_std, namun gagal kontinu dari R_l → R_l! Latihan: buktikan bahwa f: R_std → R_l kontinu ⇔ f konstan (sebab R_std terhubung sedangkan R_l totally disconnected) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sifat non-normalitas bidang Sorgenfrey R_l² (milik Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan interaksi mendalam antara bentuk basis lokal (Bab 6C) dan kriteria kekontinuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan f(x) = −x selalu kontinu pada setiap varian topologi di garis real.</p>

  </details>

  <details>
  <summary><h3>D. Peta proyeksi dan penyusunan fungsi pada torus T² = S¹ × S¹</h3></summary>

  <p><strong>Catatan:</strong> Menganalisis peta kontinu R² → T² dan sifat komponen serta peta lipat (m, n) pada torus T² = S¹ × S¹.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas pemetaan ke dan dari T² menggunakan sifat universal produk dan kuosien.</p>

  <h4>Poin bahasan</h4>
  <p>Peta q_T = p × p: R² → S¹ × S¹; peta terinduksi dari [0, 1]² dengan identifikasi sisi berlawanan; fungsi g(u, v) = (u^m, v^n) di notasi kompleks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>q_T(s, t) = ((cos 2πs, sin 2πs), (cos 2πt, sin 2πt)): R² → T² adalah peta kuosien terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Buktikan q_T kontinu memakai Bab 10D (f × g kontinu); (2) Buktikan q_T terbuka karena p terbuka; (3) Karena surjektif dan terbuka, q_T otomatis peta kuosien (Bab 12E); (4) Untuk membangun peta T² → Z, cukup bangun f: [0, 1]² → Z yang cocok di sisi kiri-kanan dan atas-bawah!</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Peta kurva torus γ_{m,n}: S¹ → T² didefinisikan dari f(t) = (p(mt), p(nt)) pada [0, 1] untuk m, n ∈ Z. Karena kedua komponen kontinu dan periodik-1, γ_{m,n} kontinu di S¹! Latihan: tunjukkan bahwa proyeksi T² → S¹ adalah peta terbuka dan kuosien (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas topologi aljabar simpul torus atau π_1(T²) = Z × Z.</p>

  <h4>Keterkaitan</h4>
  <p>Integrasi puncak Bab 10 (Produk), Bab 11 (Kuosien), dan Bab 12 (Peta Terbuka).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa satu fungsi f: [0, 1]² → R kontinu dengan f(0, 0) = f(1, 1) sudah cukup turun ke T², padahal harus f(0, t) = f(1, t) dan f(s, 0) = f(s, 1) untuk *semua* s, t ∈ [0, 1].</p>

  </details>

  <details>
  <summary><h3>E. Peta antipodal dan ruang proyektif real RP¹</h3></summary>

  <p><strong>Catatan:</strong> Menerapkan sifat universal kuosien pada relasi antipodal z ~ −z di S¹ untuk mempelajari peta kontinu p: S¹ → S¹/{~}.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan bahwa peta kuadrat z ↦ z² di bilangan kompleks turun menjadi peta kontinu bijektif dari S¹/{~} ke S¹.</p>

  <h4>Poin bahasan</h4>
  <p>Identifikasi z ~ −z pada S¹ ⊂ C; pengecekan well-defined (−z)² = z²; sifat kontinu dan tertutup (kompak ke Hausdorff).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: S¹ → S¹, f(z) = z² memenuhi f(z) = f(−z) ⇒ ∃! f̃: RP¹ → S¹ kontinu dan bijektif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Buktikan f(z) = z² kontinu di S¹; (2) Periksa kesamaan pada kelas ekuivalensi: f(−z) = (−z)² = z² = f(z); (3) Periksa injektivitas: z_1² = z_2² ⇔ z_1 = ±z_2; (4) Gunakan sifat universal kuosien (Bab 11B) dan Bab 14C untuk menutup.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam koordinat sudut, f((cos θ, sin θ)) = (cos 2θ, sin 2θ), sehingga titik (1, 0) dan (−1, 0) keduanya jatuh ke (1, 0). Ini adalah konstruksi nyata pertama bahwa ruang kuosien abstrak RP¹ setara kontinu dua arah dengan lingkaran S¹. Latihan: periksa apakah f(z) = z³ cocok pada relasi antipodal z ~ −z (jawaban: tidak, sebab (−z)³ = −z³ ≠ z³!) (Munkres, 2000).</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian RP^n untuk n ≥ 2 menjadi bagian Rumpun Permukaan/Manifold.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan contoh paling elegan dari sifat universal kuosien sebelum mahasiswa melangkah ke Buku 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek bahwa f(−z) = f(z) hanya berlaku untuk pangkat genap z^{2k}.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kesalahan Umum, Konvergensi Jaring/Barisan, dan Latihan Sintesis</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum daftar kesalahan paling sering terjadi dalam pembuktian kontinuitas, memperkenalkan secara ringkas jaring (nets) sebagai alat pengganti barisan di ruang umum, dan menyajikan latihan sintesis lintas bab.</p>

  <details>
  <summary><h3>A. Sepuluh kesalahan klasik terkait himpunan terbuka, tertutup, dan prapeta</h3></summary>

  <p><strong>Catatan:</strong> Mengaudit sepuluh kekeliruan logika dan notasi yang paling kerap muncul pada ujian topologi umum beserta contoh penyanggahnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu mengidentifikasi dan memperbaiki setiap kekeliruan klasik secara instan.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar cek kesalahan: tertukar f vs f⁻¹, salah memakai 'tak terbuka ⇒ tertutup', salah arah inklusi Int/Cl, mengira barisan cukup di non-metrik, salah memakai Lema Penempelan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist audit bukti kontinuitas berbasis 10 pasangan 'klaim keliru vs contoh tandingan'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Baca kembali setiap klaim tentang prapeta dan peta maju; (2) Uji dengan contoh mini (R standar, diskrit, tak diskrit, atau f(x) = x²); (3) Perbaiki arah implikasi atau tambahkan hipotesis yang hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh (1): mengira 'f kontinu ⇒ f(terbuka) terbuka' — dibantah oleh f(x) = x², f((−1, 1)) = [0, 1). Contoh (2): mengira 'f kontinu ⇒ f(Cl(A)) = Cl(f(A))' — dibantah oleh f(x) = 1/(1+x²), A = R. Contoh (3): mengira 'f⁻¹(f(A)) = A' — dibantah oleh f(x) = x², A = {1}. Latihan: temukan kesalahan pada pembuktian bahwa 'semua fungsi kontinu dari R ke R mengirim barisan Cauchy ke barisan Cauchy' (petunjuk: f(x) = 1/x pada (0, 1)) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya merangkum kesalahan pada ruang lingkup Buku 09.</p>

  <h4>Keterkaitan</h4>
  <p>Berfungsi sebagai pengaman kualitas (quality check) sebelum ujian dan sebelum masuk ke Buku 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan contoh tandingan 2-titik (diskrit/tak diskrit) padahal sering kali paling cepat mematahkan klaim palsu.</p>

  </details>

  <details>
  <summary><h3>B. Konvergensi jaring (nets) sebagai pengantar singkat</h3></summary>

  <p><strong>Catatan:</strong> Memperkenalkan himpunan berarah (directed set), jaring (net), dan karakterisasi kontinuitas: f kontinu di x_0 ⇔ (x_λ → x_0 ⇒ f(x_λ) → f(x_0)).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa memahami mengapa jaring memperbaiki kegagalan barisan (Bab 6E) pada ruang topologi non-terbilang pertama.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi himpunan berarah (Λ, ≤); jaring (x_λ)_{λ ∈ Λ}; bukti singkat ekuivalensi kontinu dengan pelestarian limit jaring.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>f: X → Y kontinu di x_0 ⇔ untuk setiap jaring (x_λ) di X dengan x_λ → x_0, berlaku f(x_λ) → f(x_0).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Arah (⇒): tiru persis bukti barisan (Bab 6E) dengan mengganti N oleh indeks λ_0 ∈ Λ; (2) Arah (⇐): gunakan himpunan berarah 𝒩(x_0) (lingkungan terbuka x_0 terurut oleh ⊇) untuk memilih jaring penyanggah x_U ∈ U \ f⁻¹(V).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika f gagal kontinu di x_0, ada terbuka V memuat f(x_0) sehingga untuk setiap lingkungan terbuka U ∋ x_0 terdapat titik x_U ∈ U dengan f(x_U) ∉ V. Jaring (x_U)_{U ∈ 𝒩(x_0)} jelas konvergen ke x_0 (karena untuk tiap W ∋ x_0 dan U ⊆ W berlaku x_U ∈ U ⊆ W), tetapi f(x_U) tidak pernah masuk V! Latihan: verifikasi bahwa (𝒩(x_0), ⊇) adalah himpunan berarah (Willard, 2004; Kelley, 1975).</p>

  <h4>Batas Cakupan</h4>
  <p>Studi mendalam tentang subnet, filter, dan kekompakan via jaring berada di jenjang lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pertanyaan terbuka yang ditinggalkan Bab 6E tentang kegagalan barisan.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa himpunan berarah harus terurut total (padahal (𝒩(x_0), ⊇) hanya terurut parsial dengan batas atas U_1 ∩ U_2).</p>

  </details>

  <details>
  <summary><h3>C. Keterkaitan konseptual Buku 09 dengan Buku 10 (Homeomorfisma)</h3></summary>

  <p><strong>Catatan:</strong> Menyusun peta transisi dari kriteria fungsi kontinu (Buku 09) menuju homeomorfisma, penyematan, dan topologi induksi (Buku 10).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa melihat dengan jelas bagaimana seluruh alat Buku 09 menjadi prasyarat langsung bagi Buku 10.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan peta kontinu vs homeomorfisma; pratinjau penyematan (kontinu + injektif + peta terbuka ke citra); pratinjau topologi awal/induksi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Homeomorfisma = bijeksi kontinu + invers kontinu (setara bijeksi kontinu + peta terbuka/tertutup, Bab 12D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Periksa daftar konsep Buku 09 yang telah tuntas; (2) Tandai tiga konsep yang diserahkan ke Buku 10 (kesetaraan homeomorfik, penyematan, topologi induksi); (3) Catat bahwa batas cakupan tidak saling menimpa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kita telah membuktikan di Bab 12D bahwa f(x) = e^x dari R ke (0, ∞) adalah bijeksi kontinu terbuka, sehingga f⁻¹(y) = ln(y) kontinu. Di Buku 10, hubungan semacam ini diangkat menjadi definisi formal homeomorfisma R ≅ (0, ∞) dan dipakai mengklasifikasikan ruang! Latihan: daftarkan dua sifat topologi yang gagal pada bijeksi kontinu q': [0, 1) → S¹ sehingga ia bukan homeomorfisma (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membuktikan klasifikasi ruang homeomorfik di sini (milik Buku 10).</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kebersihan batas cakupan dalam Rumpun 02 (Buku 06–10).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan dua ruang homeomorfik hanya karena ada fungsi kontinu bijektif dari satu ke lainnya.</p>

  </details>

  <details>
  <summary><h3>D. Latihan sintesis bagian 1: kriteria terbuka, tertutup, penutup, dan basis</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan paket soal pembuktian terstruktur yang memadukan konsep Bab 1–6.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu menyelesaikan pembuktian penuh tanpa petunjuk langkah pada topik inti kriteria kontinuitas.</p>

  <h4>Poin bahasan</h4>
  <p>Soal mencakup: f(x) = ax + b di R_l, pembuktian ulang f(Cl(A)) ⊆ Cl(f(A)) ⇒ kontinu, dan karakterisasi kontinuitas ke topologi kofinit.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set soal 4 butir pembuktian murni (level pengantar hingga menengah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Identifikasi kriteria terpendek memakai Bab 16B; (2) Tulis definisi formal di awal bukti; (3) Pastikan tidak ada langkah yang melompat atau memakai sifat belum terbukti.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: buktikan bahwa f: (X, τ_X) → (Y, τ_Y) kontinu ⇔ untuk setiap subhimpunan A ⊆ X dan setiap subhimpunan B ⊆ Y berlaku f⁻¹(Int(B)) ⊆ Int(f⁻¹(B)) DAN Cl(f⁻¹(B)) ⊆ f⁻¹(Cl(B)). Jawaban: arah (⇒) memakai Bab 4C dan dual komplemennya; arah (⇐) mengambil B terbuka (Int(B) = B). Latihan: selesaikan 3 soal tersisa pada modul latihan Bab 18D (termasuk bukti karakterisasi f: R → R_kofinit kontinu) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Solusi lengkap tersedia dalam kerangka poin utama agar tidak menyerupai buku kunci jawaban terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi tengah sintesis untuk Bab 1–6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kalimat 'jelas' atau 'mudah dilihat' untuk menggantikan langkah kunci inklusi himpunan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan sintesis bagian 2: penempelan, produk, dan kuosien</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan paket soal konstruktif yang memadukan konsep Bab 7–12 dan Bab 17.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membuktikan kontinuitas peta kompleks pada produk, kuosien, dan fungsi sepotong-sepotong.</p>

  <h4>Poin bahasan</h4>
  <p>Soal mencakup: peta dari kerucut/silinder kuosien, produk dua peta, pembuktian sifat peta terbuka pada π_1, dan diagnosis kegagalan penempelan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set soal 4 butir konstruktif (produk, kuosien, pasting lemma, peta terbuka/tertutup).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uraikan peta menjadi komposisi dengan proyeksi atau kuosien; (2) Verifikasi sifat well-defined sebelum kontinuitas; (3) Tutup dengan kesimpulan eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Soal contoh: misalkan X adalah ruang kuosien [0, 1] × [0, 1] dengan identifikasi (0, t) ~ (1, t) (silinder). Buktikan bahwa fungsi f(s, t) = t(cos 2πs, sin 2πs) menginduksi peta kontinu dari silinder X ke bidang R². Jawaban: f kontinu sebagai peta produk ke R² dan memenuhi f(0, t) = f(1, t) untuk semua t ∈ [0, 1], sehingga turun kontinu oleh sifat universal kuosien (Bab 11B). Latihan: buktikan peta dari kerucut (s = 0 juga dikecilkan ke satu titik) tetap kontinu (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan perhitungan grup fundamental atau homologi silinder/kerucut.</p>

  <h4>Keterkaitan</h4>
  <p>Evaluasi akhir sintesis untuk Bab 7–12 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek syarat kecocokan pada seluruh garis batas (0, t) ~ (1, t) dan hanya mengecek sudut-sudutnya.</p>

  </details>

  <details>
  <summary><h3>F. Latihan sintesis bagian 3: Hausdorff, contoh tandingan, dan refleksi</h3></summary>

  <p><strong>Catatan:</strong> Menyajikan paket soal diagnostik (benar/salah dengan bukti atau contoh tandingan) yang memadukan Bab 13–15.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mahasiswa mampu membedakan pernyataan benar dan salah secara presisi serta memberi contoh tandingan ringkas yang akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan uji mencakup: ketunggalan perluasan, grafik tertutup, independensi terbuka/tertutup, serta pelestarian keterhubungan/kekompakan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Set 5 pernyataan benar/salah dengan syarat wajib 'bukti jika benar, contoh tandingan jika salah'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) Uji pernyataan pada R standar, fungsi konstan, f(x) = x², dan ruang 2 titik; (2) Bila gagal satu saja, tulis contoh tandingan eksplisit; (3) Bila benar, tulis bukti lengkap 3–5 baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pernyataan: (1) 'Jika f: X → Y kontinu, maka f⁻¹(Cl(B)) = Cl(f⁻¹(B))' — SALAH (ambil f konstan f(x) = 0, B = (0, 1)); (2) 'Jika f, g: R → R kontinu dan f(q) = g(q) ∀ q ∈ Q, maka f = g' — BENAR (Bab 13B); (3) 'Setiap peta kontinu dari ruang kompak ke ruang Hausdorff adalah tertutup' — BENAR (Bab 14C). Latihan: tentukan benar/salah beserta bukti untuk (4) 'Citra kontinu ruang diskrit adalah diskrit' (salah!) dan (5) 'Jika f kontinu surjektif dan X terhubung maka f(X) terhubung' (benar!) (Willard, 2004).</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku; tidak memperluas ke materi topologi aljabar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengakhiri seluruh alur Buku 09 dengan sintesis menyeluruh dan kesiapan menuju Buku 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjawab 'salah' tanpa memberikan contoh tandingan yang sahih atau hanya menyebut 'belum tentu'.</p>

  </details>

</details>
